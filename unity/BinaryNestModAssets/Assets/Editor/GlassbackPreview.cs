using System.IO;
using BinaryNest.NewZombies;
using UnityEngine;

namespace BinaryNest.Editor
{
    // Visual check on the actual exported shell. The editor doesn't have the
    // game's character shader, so preview the dyed body on Standard.
    public static class GlassbackPreview
    {
        public static void Render(string dir,GlassbackSkin skin,Transform model,
                                  SkinnedMeshRenderer body,SkinnedMeshRenderer shell,Transform spine)
        {
            Directory.CreateDirectory(dir);
            var prior=RenderTexture.active;
            var target=new RenderTexture(720,720,24) {antiAliasing=4};
            var camera=new GameObject("Preview camera").AddComponent<Camera>();
            var key=new GameObject("Preview light").AddComponent<Light>();
            var image=new Texture2D(720,720,TextureFormat.RGB24,false);
            var suit=new Material(Shader.Find("Standard"));
            var intact=shell.sharedMaterial;
            var group=model.GetComponentInChildren<LODGroup>();
            int bodyLayer=body.gameObject.layer, shellLayer=shell.gameObject.layer;
            using var workwear=skin.Dress(model,body);
            var source=body.sharedMaterial;
            try
            {
                if (group) group.ForceLOD(0);
                body.gameObject.layer=shell.gameObject.layer=30;
                camera.cullingMask=1<<30;
                camera.targetTexture=target;
                camera.backgroundColor=new Color(.085f,.096f,.11f);
                camera.clearFlags=CameraClearFlags.SolidColor;
                camera.orthographic=true;
                camera.orthographicSize=.53f;
                Vector3 center=spine.position+model.up*.035f;
                camera.transform.position=center+model.TransformDirection(new Vector3(.36f,.42f,-2f));
                camera.transform.LookAt(center);
                key.type=LightType.Directional;
                key.transform.rotation=Quaternion.LookRotation(model.TransformDirection(new Vector3(-.5f,-.7f,1)));
                key.intensity=1.35f;
                suit.mainTexture=source.GetTexture("_Albedo");
                suit.SetFloat("_Glossiness",.15f);
                body.sharedMaterial=suit;
                var state=skin.CreateShell(shell);
                foreach (string stage in new[]{"intact","strike","cracked"})
                {
                    if (stage=="strike") state.Impact(1);
                    if (stage=="cracked") state.Update(true,false,2);
                    camera.Render();
                    RenderTexture.active=target;
                    image.ReadPixels(new Rect(0,0,720,720),0,0);
                    image.Apply();
                    File.WriteAllBytes(Path.Combine(dir,"shell-"+stage+".png"),image.EncodeToPNG());
                }
            }
            finally
            {
                body.gameObject.layer=bodyLayer;
                shell.gameObject.layer=shellLayer;
                if (group) group.ForceLOD(-1);
                shell.sharedMaterial=intact;
                body.sharedMaterial=source;
                RenderTexture.active=prior;
                Object.DestroyImmediate(camera.gameObject);
                Object.DestroyImmediate(key.gameObject);
                Object.DestroyImmediate(target);
                Object.DestroyImmediate(image);
                Object.DestroyImmediate(suit);
            }
        }
    }
}
