Shader "BinaryNest/GasCloud"
{
    // Ragged, churning puffs for a gas cloud. They take the colour of the daylight, fade where they meet the world, and
    // thin out close to the camera, so you can still see from inside.
    Properties
    {
        _Noise ("Noise (R and G)", 2D) = "gray" {}
        _Dark ("Colour where it's thick", Color) = (0.2,0.26,0.04,1)
        _Light ("Colour where it's thin", Color) = (0.55,0.65,0.16,1)
        _MinLight ("Least brightness, at night", Range(0,1)) = 0.14
        _Ragged ("How ragged the edges are", Range(0,3)) = 1.7
        _SoftDepth ("Fade where it meets the world, in metres", Float) = 0.9
        _NearFade ("Fade near the camera, in metres", Float) = 2.2
    }
    SubShader
    {
        Tags { "RenderType"="Transparent" "Queue"="Transparent" "IgnoreProjector"="True" }
        Cull Off
        ZWrite Off
        Blend SrcAlpha OneMinusSrcAlpha
        Pass
        {
            Tags { "LightMode"="ForwardBase" }
            CGPROGRAM
            #pragma target 3.0
            #pragma vertex vert
            #pragma fragment frag
            #include "UnityCG.cginc"
            #include "UnityLightingCommon.cginc"

            sampler2D _Noise;
            fixed4 _Dark, _Light;
            half _MinLight, _Ragged;
            float _SoftDepth, _NearFade;
            UNITY_DECLARE_DEPTH_TEXTURE(_CameraDepthTexture);

            struct appdata { float4 vertex : POSITION; fixed4 color : COLOR; float4 uv : TEXCOORD0; }; // zw: random per puff
            struct v2f
            {
                float4 pos : SV_POSITION;
                fixed4 color : COLOR;
                float4 uv : TEXCOORD0;
                float4 screen : TEXCOORD1;
                half3 light : TEXCOORD2;
            };

            v2f vert(appdata input)
            {
                v2f output;
                output.pos = UnityObjectToClipPos(input.vertex);
                output.color = input.color;
                output.uv = input.uv;
                output.screen = ComputeScreenPos(output.pos);
                output.screen.z = -UnityObjectToViewPos(input.vertex).z;
                half3 light = ShadeSH9(half4(0, 1, 0, 1)) + _LightColor0.rgb * 0.45;
                output.light = clamp(light, _MinLight, 1.1);
                return output;
            }

            fixed4 frag(v2f input) : SV_Target
            {
                float t = _Time.y;
                float2 random = input.uv.zw * 7.3;
                half slow = tex2D(_Noise, input.uv.xy * 0.45 + random + t * float2(0.018, 0.027)).r;
                half fine = tex2D(_Noise, input.uv.xy * 0.95 + random.yx + (slow - 0.5) * 0.35 - t * float2(0.03, 0.016)).g;
                half noise = slow * 0.6 + fine * 0.4;

                half r = length(input.uv.xy * 2 - 1);
                half thick = saturate((1 - r) * 1.5 + (noise - 0.55) * _Ragged) * saturate((1 - r) * 4);
                thick = thick * thick * (3 - 2 * thick);

                float behind = LinearEyeDepth(SAMPLE_DEPTH_TEXTURE_PROJ(_CameraDepthTexture, UNITY_PROJ_COORD(input.screen)));
                half soft = saturate((behind - input.screen.z) / _SoftDepth) * saturate((input.screen.z - 0.3) / _NearFade);

                half3 colour = lerp(_Dark.rgb, _Light.rgb, saturate(fine * 1.5 - 0.25));
                return fixed4(colour * input.color.rgb * input.light, thick * soft * input.color.a);
            }
            ENDCG
        }
    }
}
