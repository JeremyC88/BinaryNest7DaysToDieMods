Shader "BinaryNest/Bubble"
{
    // A see-through energy dome or gas bubble: brightest at its edge and where it meets the world,
    // with slow moving bands. Both sides are drawn, so it also shows from inside.
    Properties
    {
        _Color ("Color", Color) = (0.5,0.3,1,1)
        _RimColor ("Rim color", Color) = (0.8,0.65,1,1)
        _FillAlpha ("Alpha in the middle", Range(0,1)) = 0.08
        _RimAlpha ("Alpha at the rim", Range(0,1)) = 0.6
        _RimPower ("Rim tightness", Range(0.5,8)) = 3
        _BandAlpha ("Alpha of the bands", Range(0,1)) = 0.12
        _BandScale ("Band scale", Float) = 7
        _BandSpeed ("Band speed", Float) = 1
        _EdgeWidth ("Glow where it meets the world, in metres", Float) = 0.35
        _Fade ("Fade", Range(0,1)) = 1
    }
    SubShader
    {
        Tags { "RenderType"="Transparent" "Queue"="Transparent" "IgnoreProjector"="True" }
        ZWrite Off
        Blend SrcAlpha OneMinusSrcAlpha

        CGINCLUDE
        #pragma target 3.0
        #include "UnityCG.cginc"

        fixed4 _Color, _RimColor;
        half _FillAlpha, _RimAlpha, _RimPower, _BandAlpha, _Fade;
        float _BandScale, _BandSpeed, _EdgeWidth;
        UNITY_DECLARE_DEPTH_TEXTURE(_CameraDepthTexture);

        struct v2f
        {
            float4 pos : SV_POSITION;
            float3 local : TEXCOORD0;
            float3 normal : TEXCOORD1;
            float3 view : TEXCOORD2;
            float4 screen : TEXCOORD3;
        };

        v2f vert(appdata_base input)
        {
            v2f output;
            output.pos = UnityObjectToClipPos(input.vertex);
            output.local = input.vertex.xyz;
            output.normal = UnityObjectToWorldNormal(input.normal);
            output.view = WorldSpaceViewDir(input.vertex);
            output.screen = ComputeScreenPos(output.pos);
            output.screen.z = -UnityObjectToViewPos(input.vertex).z;
            return output;
        }

        // Cheap flowing bands: sine waves bent by other sine waves.
        float bands(float3 p)
        {
            float t = _Time.y * _BandSpeed;
            p *= _BandScale;
            p += 0.9 * sin(p.yzx * 0.63 + t * float3(0.7, 0.9, 0.5));
            p += 0.6 * sin(p.zxy * 1.31 - t * float3(0.4, 0.6, 0.8));
            return pow(saturate(1 - abs(sin(p.x + p.y * 0.6 + p.z * 0.8))), 4);
        }

        fixed4 shade(v2f input, half side)
        {
            half facing = abs(dot(normalize(input.normal), normalize(input.view)));
            half rim = pow(1 - facing, _RimPower);
            float behind = LinearEyeDepth(SAMPLE_DEPTH_TEXTURE_PROJ(_CameraDepthTexture, UNITY_PROJ_COORD(input.screen)));
            half edge = 1 - saturate((behind - input.screen.z) / _EdgeWidth);
            edge *= edge;
            half glow = saturate(rim + edge);
            half alpha = _FillAlpha + bands(input.local) * _BandAlpha + glow * _RimAlpha;
            return fixed4(lerp(_Color.rgb, _RimColor.rgb, glow), saturate(alpha * side) * _Fade);
        }
        ENDCG

        // The far side first, fainter, then the near side.
        Pass
        {
            Cull Front
            CGPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            fixed4 frag(v2f input) : SV_Target { return shade(input, 0.7); }
            ENDCG
        }
        Pass
        {
            Cull Back
            CGPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            fixed4 frag(v2f input) : SV_Target { return shade(input, 1); }
            ENDCG
        }
    }
}
