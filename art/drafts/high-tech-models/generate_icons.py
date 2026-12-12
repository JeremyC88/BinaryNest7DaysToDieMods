"""Generate High Tech icon candidates with Krea 2 Turbo through a running ComfyUI server.

Reads the prompts from icon-prompts.md, queues one image per weapon per seed, and saves them as
<out>/<itemName>_<seed>.png. Run with ComfyUI's own Python (it needs no extra packages):

    python generate_icons.py <out dir> [--seeds 4] [--names a,b] [--server http://127.0.0.1:8188]
"""
import argparse
import json
import os
import re
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))


def load_prompts(path):
    text = open(path, encoding="utf-8").read()
    blocks = re.findall(r"```text\n(.*?)\n```", text, re.S)
    shared = blocks[0].strip()
    sentences = shared.split(". ")
    # The second sentence holds the framing; the gauntlet and bow versions replace it.
    variants = {}
    for key in ("the gauntlets", "the Torsion Bow", "parts, add-ons and explosives", "ammo"):
        m = re.search(r"For %s, change (?:the second sentence|it) to: `(.*?)`" % key, text)
        variants[key] = m.group(1).rstrip(".")
    framing = sentences[1]

    def style(version):
        if version == "gauntlet":
            return shared.replace(framing, variants["the gauntlets"])
        if version == "bow":
            return shared.replace(framing, variants["the Torsion Bow"])
        if version == "plain":  # a round without the paint and labels
            return re.sub(r"It looks like a salvaged .*?labels\. ", "", style("round"))
        if version in ("object", "round"):
            key = "parts, add-ons and explosives" if version == "object" else "ammo"
            return shared.replace(framing, variants[key]).replace("a single weapon", "a single object")
        return shared

    prompts = {}
    for name, body in re.findall(r"^### .*?: `(\w+)`\n\n```text\n(.*?)\n```", text, re.S | re.M):
        m = re.match(r"\[shared style(?:, (\w+) version)?\]\s*(.*)", body.strip(), re.S)
        prompts[name] = style(m.group(1)) + " " + m.group(2)
    return prompts


def graph(prompt, seed, prefix):
    return {
        "10": {"class_type": "UNETLoader", "inputs": {"unet_name": "krea2_turbo_fp8_scaled.safetensors", "weight_dtype": "default"}},
        "11": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen3vl_4b_fp8_scaled.safetensors", "type": "krea2", "device": "default"}},
        "12": {"class_type": "VAELoader", "inputs": {"vae_name": "qwen_image_vae.safetensors"}},
        "6": {"class_type": "CLIPTextEncode", "inputs": {"text": prompt, "clip": ["11", 0]}},
        "13": {"class_type": "ConditioningZeroOut", "inputs": {"conditioning": ["6", 0]}},
        "5": {"class_type": "EmptyLatentImage", "inputs": {"width": 1024, "height": 1024, "batch_size": 1}},
        "3": {"class_type": "KSampler", "inputs": {"seed": seed, "steps": 8, "cfg": 1.0, "sampler_name": "euler", "scheduler": "simple",
                                                    "denoise": 1.0, "model": ["10", 0], "positive": ["6", 0], "negative": ["13", 0], "latent_image": ["5", 0]}},
        "8": {"class_type": "VAEDecode", "inputs": {"samples": ["3", 0], "vae": ["12", 0]}},
        "9": {"class_type": "SaveImage", "inputs": {"filename_prefix": prefix, "images": ["8", 0]}},
    }


def call(server, path, data=None):
    req = urllib.request.Request(server + path, data=json.dumps(data).encode() if data is not None else None,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as r:
        return r.read()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("out")
    p.add_argument("--seeds", type=int, default=4)
    p.add_argument("--first-seed", type=int, default=1001)
    p.add_argument("--names", default="")
    p.add_argument("--server", default="http://127.0.0.1:8188")
    p.add_argument("--prompts", default=os.path.join(HERE, "icon-prompts.md"))
    a = p.parse_args()

    prompts = load_prompts(a.prompts)
    names = [n for n in a.names.split(",") if n] or list(prompts)
    os.makedirs(a.out, exist_ok=True)
    json.dump({n: prompts[n] for n in names}, open(os.path.join(a.out, "prompts.json"), "w"), indent=1)

    jobs = []
    for name in names:
        for seed in range(a.first_seed, a.first_seed + a.seeds):
            target = os.path.join(a.out, "%s_%d.png" % (name, seed))
            if os.path.exists(target):
                continue
            r = json.loads(call(a.server, "/prompt", {"prompt": graph(prompts[name], seed, "HighTechIcons/" + name)}))
            jobs.append((r["prompt_id"], target))
    print("queued", len(jobs), flush=True)

    start = time.time()
    for i, (pid, target) in enumerate(jobs):
        while True:
            h = json.loads(call(a.server, "/history/" + pid))
            if pid in h and h[pid].get("status", {}).get("completed"):
                break
            if pid in h and h[pid].get("status", {}).get("status_str") == "error":
                raise SystemExit("failed: " + target + " " + json.dumps(h[pid]["status"])[:800])
            time.sleep(1)
        img = next(iter(h[pid]["outputs"].values()))["images"][0]
        q = urllib.parse.urlencode({"filename": img["filename"], "subfolder": img["subfolder"], "type": img["type"]})
        open(target, "wb").write(call(a.server, "/view?" + q))
        print("%d/%d %s (%.0fs)" % (i + 1, len(jobs), os.path.basename(target), time.time() - start), flush=True)


if __name__ == "__main__":
    main()
