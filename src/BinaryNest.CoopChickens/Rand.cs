namespace BinaryNest.CoopChickens
{
    /// <summary>
    /// The mod's own random numbers. The game reseeds Unity's shared Random, so chickens that
    /// drew their timings from it all pecked at once.
    /// </summary>
    public static class Rand
    {
        static readonly System.Random random = new System.Random();

        /// <summary>A float from min to max.</summary>
        public static float Range(float min, float max) => min + (float)random.NextDouble() * (max - min);

        /// <summary>An int from min up to, but not including, max.</summary>
        public static int Range(int min, int max) => random.Next(min, max);
    }
}
