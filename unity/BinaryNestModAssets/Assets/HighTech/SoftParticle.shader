Shader "BinaryNest/SoftParticle"
{
    // Soft round sparks for the Stasis dome, and streaks for trails and lightning. It needs no texture.
    Properties
    {
        _Softness ("Softness", Range(0.5,6)) = 2
        [Toggle] _Trail ("Trail", Float) = 0
        _Core ("White-hot core", Range(0,1)) = 0
        [Enum(Alpha,10,Additive,1)] _DstBlend ("Blend", Float) = 10
    }
    SubShader
    {
        Tags { "RenderType"="Transparent" "Queue"="Transparent+1" "IgnoreProjector"="True" }
        Cull Off
        ZWrite Off
        Blend SrcAlpha [_DstBlend]
        Pass
        {
            CGPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            #include "UnityCG.cginc"

            half _Softness, _Trail, _Core;

            struct appdata { float4 vertex : POSITION; fixed4 color : COLOR; float2 uv : TEXCOORD0; };
            struct v2f { float4 pos : SV_POSITION; fixed4 color : COLOR; float2 uv : TEXCOORD0; };

            v2f vert(appdata input)
            {
                v2f output;
                output.pos = UnityObjectToClipPos(input.vertex);
                output.color = input.color;
                output.uv = input.uv * 2 - 1;
                return output;
            }

            fixed4 frag(v2f input) : SV_Target
            {
                half r = _Trail > 0.5 ? abs(input.uv.y) : length(input.uv);
                half core = saturate((1 - r) * 6 - 4.2) * _Core;
                input.color.rgb = lerp(input.color.rgb, half3(2, 2, 2), core);
                input.color.a *= pow(saturate(1 - r), _Softness);
                return input.color;
            }
            ENDCG
        }
    }
}
