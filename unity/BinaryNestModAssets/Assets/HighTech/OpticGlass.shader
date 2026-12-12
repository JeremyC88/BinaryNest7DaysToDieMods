Shader "BinaryNest/OpticGlass"
{
    // See-through sight glass with a red dot in the middle. The baked prop shader is always opaque.
    Properties
    {
        _GlassTint ("Glass tint, alpha at the rim", Color) = (0.05,0.16,0.24,0.45)
        _CentreAlpha ("Alpha in the middle", Range(0,1)) = 0.06
        _DotColor ("Dot color", Color) = (1,0.12,0.05,1)
        _DotSize ("Dot size, as part of the radius", Range(0,0.5)) = 0.05
    }
    SubShader
    {
        Tags { "RenderType"="Transparent" "Queue"="Transparent" "IgnoreProjector"="True" }
        Cull Off
        ZWrite Off
        Blend SrcAlpha OneMinusSrcAlpha
        Pass
        {
            CGPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            #pragma target 3.0
            #include "UnityCG.cginc"

            fixed4 _GlassTint;
            fixed4 _DotColor;
            half _CentreAlpha;
            half _DotSize;

            struct v2f { float4 pos : SV_POSITION; float2 disc : TEXCOORD0; };

            v2f vert(appdata_base input)
            {
                v2f output;
                output.pos = UnityObjectToClipPos(input.vertex);
                output.disc = input.vertex.xy; // the lens mesh has a radius of 1
                return output;
            }

            fixed4 frag(v2f input) : SV_Target
            {
                float r = length(input.disc);
                float soft = max(fwidth(r), 0.001);
                fixed4 glass = fixed4(_GlassTint.rgb, lerp(_CentreAlpha, _GlassTint.a, pow(saturate(r), 4)));
                float dotMask = 1 - smoothstep(_DotSize - soft, _DotSize + soft, r);
                return lerp(glass, _DotColor, dotMask);
            }
            ENDCG
        }
    }
}
