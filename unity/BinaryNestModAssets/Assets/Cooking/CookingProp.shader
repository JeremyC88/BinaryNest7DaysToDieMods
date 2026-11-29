Shader "BinaryNest/CookingProp"
{
    Properties
    {
        _Color ("Tint", Color) = (1,1,1,1)
        _MainTex ("Base color", 2D) = "white" {}
        [NoScaleOffset] _MetallicGlossMap ("Metallic (R), smoothness (A)", 2D) = "black" {}
        [NoScaleOffset] [Normal] _BumpMap ("Normal map", 2D) = "bump" {}
    }
    SubShader
    {
        Tags { "RenderType"="Opaque" "Queue"="Geometry" }
        LOD 250
        CGPROGRAM
        #pragma surface surf Standard fullforwardshadows addshadow
        #pragma target 3.0

        sampler2D _MainTex;
        sampler2D _MetallicGlossMap;
        sampler2D _BumpMap;
        fixed4 _Color;

        struct Input { float2 uv_MainTex; };

        void surf(Input input, inout SurfaceOutputStandard output)
        {
            fixed4 properties = tex2D(_MetallicGlossMap, input.uv_MainTex);
            output.Albedo = tex2D(_MainTex, input.uv_MainTex).rgb * _Color.rgb;
            output.Metallic = properties.r;
            output.Smoothness = properties.a;
            output.Normal = UnpackNormal(tex2D(_BumpMap, input.uv_MainTex));
            output.Alpha = 1;
        }
        ENDCG
    }
    FallBack "Diffuse"
}
