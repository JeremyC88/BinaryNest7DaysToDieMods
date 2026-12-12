using UnityEngine;

namespace BinaryNest.Weapons
{
    // Lightning inside the Stasis Grenade's dome. It's only for show: it does no damage.
    //
    // The prefab holds pairs of lines, a bolt and its branch. Each pair waits a moment, strikes between two
    // random places on the dome or the ground, jitters for a fraction of a second and fades. Positions are in the
    // dome's own space, where its radius is 1.
    public class Lightning
    {
        private const int BoltPoints = 18;
        private const int BranchPoints = 8;
        private const float JitterInterval = 0.045f;

        private class Bolt
        {
            public LineRenderer Main;
            public LineRenderer Branch;
            public Vector3 From;
            public Vector3 To;
            public Vector3 Bend;
            public Vector3 BranchDirection;
            public int BranchStart;
            public float StrikeTime;
            public float EndTime;
            public float NextJitter;
            public bool Struck;
        }

        private readonly Bolt[] bolts;
        private readonly Vector3[] mainPoints = new Vector3[BoltPoints];
        private readonly Vector3[] branchPoints = new Vector3[BranchPoints];
        private bool started;

        public Lightning(Transform _lines)
        {
            var lines = _lines.GetComponentsInChildren<LineRenderer>(true);
            bolts = new Bolt[lines.Length / 2];
            for (var i = 0; i < bolts.Length; i++)
            {
                bolts[i] = new Bolt { Main = lines[i * 2], Branch = lines[i * 2 + 1] };
                bolts[i].Main.positionCount = BoltPoints;
                bolts[i].Branch.positionCount = BranchPoints;
            }
        }

        // Returns how bright the lightning is now, from 0 to 1.
        public float Update(float _time, float _fade)
        {
            var brightest = 0f;
            for (var i = 0; i < bolts.Length; i++)
            {
                var bolt = bolts[i];
                if (!started)
                {
                    bolt.StrikeTime = _time + i * 0.12f;
                }

                if (_time < bolt.StrikeTime)
                {
                    continue;
                }

                if (!bolt.Struck)
                {
                    Strike(bolt, _time);
                }

                if (_time >= bolt.EndTime)
                {
                    bolt.Struck = false;
                    bolt.StrikeTime = _time + Random.Range(0.15f, 0.8f);
                    bolt.Main.enabled = bolt.Branch.enabled = false;
                    continue;
                }

                if (_time >= bolt.NextJitter)
                {
                    bolt.NextJitter = _time + JitterInterval;
                    Shape(bolt);
                }

                var left = (bolt.EndTime - _time) / (bolt.EndTime - bolt.StrikeTime);
                var alpha = Mathf.Clamp01(left * 2f) * _fade;
                SetAlpha(bolt.Main, alpha);
                SetAlpha(bolt.Branch, alpha * 0.8f);
                brightest = Mathf.Max(brightest, alpha);
            }

            started = true;
            return brightest;
        }

        private static void Strike(Bolt _bolt, float _time)
        {
            _bolt.Struck = true;
            _bolt.StrikeTime = _time;
            _bolt.EndTime = _time + Random.Range(0.2f, 0.42f);
            _bolt.NextJitter = _time;

            _bolt.From = OnDome(Random.Range(0.35f, 0.95f));
            if (Random.value < 0.45f)
            {
                // Crawls along the inside of the dome.
                _bolt.To = (_bolt.From + Random.onUnitSphere * 0.95f).normalized * 0.96f;
                _bolt.To.y = Mathf.Abs(_bolt.To.y);
                var middle = (_bolt.From + _bolt.To) * 0.5f;
                _bolt.Bend = middle.normalized * 0.96f - middle;
            }
            else
            {
                // Strikes the ground.
                var ground = Random.insideUnitCircle * 0.85f;
                _bolt.To = new Vector3(ground.x, 0f, ground.y);
                _bolt.Bend = Random.insideUnitSphere * 0.15f;
            }

            _bolt.BranchStart = Random.Range(5, 11);
            _bolt.BranchDirection = (_bolt.To - _bolt.From).normalized * 0.25f + Random.insideUnitSphere * 0.3f;
            _bolt.Main.enabled = _bolt.Branch.enabled = true;
        }

        private static Vector3 OnDome(float _height)
        {
            var angle = Random.Range(0f, Mathf.PI * 2f);
            var across = Mathf.Sqrt(1f - _height * _height);
            return new Vector3(Mathf.Cos(angle) * across, _height, Mathf.Sin(angle) * across) * 0.96f;
        }

        private void Shape(Bolt _bolt)
        {
            var size = (_bolt.To - _bolt.From).magnitude;
            Jagged(mainPoints, _bolt.From, _bolt.To, _bolt.Bend, size * 0.055f);
            _bolt.Main.SetPositions(mainPoints);

            var start = mainPoints[_bolt.BranchStart];
            Jagged(branchPoints, start, start + _bolt.BranchDirection, Vector3.zero, 0.025f);
            _bolt.Branch.SetPositions(branchPoints);
        }

        private static void Jagged(Vector3[] _points, Vector3 _from, Vector3 _to, Vector3 _bend, float _jitter)
        {
            var last = _points.Length - 1;
            var wander = Vector3.zero;
            for (var i = 0; i <= last; i++)
            {
                var t = i / (float)last;
                var bow = 4f * t * (1f - t);
                wander = wander * 0.7f + Random.insideUnitSphere * _jitter;
                var point = Vector3.Lerp(_from, _to, t) + _bend * bow + wander * Mathf.Clamp01(bow * 2f);
                _points[i] = point.sqrMagnitude > 0.95f ? point.normalized * 0.975f : point; // stays inside the dome
            }
        }

        private static void SetAlpha(LineRenderer _line, float _alpha)
        {
            var colour = _line.startColor;
            colour.a = _alpha;
            _line.startColor = _line.endColor = colour;
        }
    }
}
