// Builds the posters from posters.js (weapons) and zombies.js (zombies). Open
// index.html to see them all, or index.html?poster=shotguns to see one at
// full size.

const ART_TYPES = ["png", "jpg", "webp"];

// Weapon art is wide and goes in art/. Zombie art is portrait and goes in
// art/zombies/. A zombie card that has a row to itself puts the art beside the
// text instead of above it, so tall figures aren't shrunk.
const KINDS = [
  { posters: POSTERS, artDir: "art", portrait: false },
  { posters: ZOMBIE_POSTERS, artDir: "art/zombies", portrait: true },
];
const ALL_POSTERS = KINDS.flatMap((kind) => kind.posters.map((poster) => ({ poster, kind })));

function slugOf(name) {
  return name.toLowerCase().replace(/['’]/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
}

function el(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text) node.textContent = text;
  return node;
}

function titleOf(poster) {
  return `${poster.accentWord || "New"} ${poster.heading || `High Tech ${poster.title}`}`;
}

// Shows the card's art, trying each file type in turn. If none exists, the
// box says which file to add.
function artBox(card, artDir) {
  const base = card.art ? card.art.replace(/\.(png|jpe?g|webp)$/i, "") : slugOf(card.name);
  const box = el("div", "art missing");
  const blur = el("img", "art-blur");
  const img = el("img", "art-img");
  const hint = el("div", "art-hint", `Add ${artDir}/${base}.png`);
  blur.alt = "";
  img.alt = card.name;
  let i = 0;
  img.onerror = () => {
    i += 1;
    if (i < ART_TYPES.length) img.src = `${artDir}/${base}.${ART_TYPES[i]}`;
  };
  img.onload = () => {
    blur.src = img.src;
    box.classList.remove("missing");
  };
  img.src = `${artDir}/${base}.${ART_TYPES[0]}`;
  box.append(blur, img, hint);
  return box;
}

function cardView(card, poster, kind, side) {
  const classes = ["card"];
  if (card.relic) classes.push("relic");
  if (card.boss) classes.push("boss");
  if (side) classes.push("side");
  const node = el("article", classes.join(" "));
  if (!card.relic && !card.boss && card.accent) node.style.setProperty("--accent", card.accent);

  const tags = el("div", "tags");
  const tag = card.relic ? "★ Wasteland Relic" : card.boss ? "☠ Boss" : card.tag || poster.tag || "High Tech";
  tags.append(el("span", "tag", tag));
  if (card.core) tags.append(el("span", "tag core", "⚡ Power Core"));

  const text = el("div", "text");
  text.append(el("p", "desc", card.desc));
  if (card.drawback) {
    const drawback = el("p", "drawback");
    drawback.append(el("b", "", "Trade-off "), document.createTextNode(card.drawback));
    text.append(drawback);
  }
  if (card.relic && RELIC_NOTE) text.append(el("p", "note", RELIC_NOTE));

  const name = el("h2", "name", card.name);
  const art = artBox(card, kind.artDir);
  if (side) {
    const words = el("div", "side-text");
    words.append(tags, name, text);
    node.append(art, words);
  } else {
    node.append(tags, name, art, text);
  }
  return node;
}

function posterView(poster, kind) {
  const cards = poster.rows.flat();
  const relics = cards.filter((c) => c.relic).length;
  const node = el("section", kind.portrait ? "poster portrait" : "poster");
  node.dataset.poster = poster.id;

  const header = el("header", "head");
  header.append(el("div", "kicker", "BinaryNest mods  /  7 Days to Die"));
  const title = el("h1", "title");
  title.append(el("span", "new", `${poster.accentWord || "New"} `),
    document.createTextNode(poster.heading || `High Tech ${poster.title}`));
  header.append(title);
  const ht = cards.length - relics;
  const subtitle = poster.subtitle ||
    `${ht === 2 ? "Two" : ht} High Tech prototypes  ·  ${relics === 1 ? "One Wasteland Relic" : `${relics === 2 ? "Two" : relics} Wasteland Relics`}`;
  header.append(el("p", "subtitle", subtitle));
  node.append(header);

  const rows = el("main", "rows");
  for (const row of poster.rows) {
    const side = kind.portrait && row.length === 1;
    const rowNode = el("div", `row row-${row.length}${row.every((c) => c.relic) ? " row-relic" : ""}`);
    row.forEach((card) => rowNode.append(cardView(card, poster, kind, side)));
    rows.append(rowNode);
  }
  node.append(rows);

  const footer = el("footer", "foot");
  const lines = poster.footer ||
    ["Craft High Tech weapons at the Prototype Bench", relics ? "Wasteland Relics are built from relic fragments" : ""];
  lines.filter(Boolean).forEach((line) => footer.append(el("span", "", line)));
  node.append(footer);
  return node;
}

function gallery() {
  document.body.classList.add("gallery-page");
  const root = document.getElementById("root");
  root.append(el("h1", "gallery-title", "BinaryNest posters"));
  root.append(el("p", "gallery-help",
    "Click a poster to open it at full size (1600 × 2000). Put weapon art in art/ and zombie art in art/zombies/, then run export-posters.ps1 to save them as PNGs."));
  for (const [heading, kind] of [["Weapons", KINDS[0]], ["Zombies", KINDS[1]]]) {
    root.append(el("h2", "gallery-section", heading));
    const grid = el("div", "gallery");
    for (const poster of kind.posters) {
      const link = el("a", "thumb");
      link.href = `?poster=${poster.id}`;
      const frame = el("div", "thumb-frame");
      frame.append(posterView(poster, kind));
      link.append(frame, el("span", "thumb-label", titleOf(poster)));
      grid.append(link);
    }
    root.append(grid);
  }
}

// Shrinks any title that doesn't fit on one line, such as "Bows & Crossbows".
function fitTitles() {
  for (const title of document.querySelectorAll(".title")) {
    title.style.fontSize = "";
    let size = parseFloat(getComputedStyle(title).fontSize);
    while (title.scrollWidth > title.clientWidth && size > 60) {
      size -= 2;
      title.style.fontSize = `${size}px`;
    }
  }
}

const wanted = new URLSearchParams(location.search).get("poster");
if (wanted) {
  const found = ALL_POSTERS.find(({ poster }) => poster.id === wanted);
  document.getElementById("root").append(
    found ? posterView(found.poster, found.kind) : el("p", "gallery-help", `There's no poster called "${wanted}".`));
} else {
  gallery();
}
fitTitles();
document.fonts.ready.then(fitTitles);
