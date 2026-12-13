using UnityEngine;

namespace BinaryNest.CoopChickens
{
    /// <summary>
    /// One chicken at a coop: a stripped copy of the vanilla chicken that stands in its idle animation
    /// and now and then pecks at the ground, or sits on a roof. Purely visual, and local to each player.
    /// The vanilla chicken has no peck animation (its attack is a flapping lunge), so the peck is made
    /// here by tipping the spine and neck down on top of the idle animation.
    /// </summary>
    public class CoopChicken : MonoBehaviour
    {
        static readonly int IsAliveId = Animator.StringToHash("IsAlive");
        static readonly int IsOnGroundId = Animator.StringToHash("IsOnGround");
        // The vanilla controller's locomotion state, which plays the idle while standing.
        static readonly int MoveState = Animator.StringToHash("Move");

        // The sitting chicken's belly is this far above its feet, at the coop chickens' size.
        public const float SitDrop = 0.108f;

        // How far a peck tips the spine and the neck, as in the Blender preview's peck pose.
        const float SpinePeck = 35f;
        const float NeckPeck = 45f;
        // One peck: down, a short hold, then back up, at an average chicken's speed.
        const float PeckDown = 0.15f, PeckHold = 0.08f, PeckUp = 0.2f;

        /// <summary>Set by the coop. A hungry chicken has nothing to peck at, so it just stands.</summary>
        public bool Stressed;

        Transform spine, neck, legLeft, legRight;
        CoopPose pose;
        bool sitting;
        // Each chicken pecks at its own speed, and each peck goes a little deeper or shallower.
        float speed;
        float depth;
        float peckTime;

        float nextBurst;
        float peckStart = -1f;
        int pecksLeft;

        public void Init(CoopSpot spot)
        {
            pose = spot.Pose;
            sitting = pose == CoopPose.Sit;
            speed = Rand.Range(0.8f, 1.25f);
            peckTime = (PeckDown + PeckHold + PeckUp) / speed;
            transform.localPosition = spot.Position - (sitting ? new Vector3(0, SitDrop, 0) : Vector3.zero);
            // A little variety, so a coop's chickens don't all face exactly the planned way.
            transform.localRotation = Quaternion.Euler(0, spot.Yaw + Rand.Range(-10f, 10f), 0);

            var animator = GetComponentInChildren<Animator>(true);
            if (animator)
            {
                animator.SetBool(IsAliveId, true);
                animator.SetBool(IsOnGroundId, true);
                // The idle animation has its own head movements, and a coop's chickens all appear in the
                // same frame, so start each at its own point in it and play it at its own speed, so they
                // never fall into step. Play applies on the Animator's first frame; Update didn't.
                animator.Play(MoveState, -1, Rand.Range(0f, 1f));
                animator.speed = Rand.Range(0.85f, 1.15f);
            }
            spine = FindDeep(transform, "Spine2");
            neck = FindDeep(transform, "Neck1");
            legLeft = FindDeep(transform, "LeftLeg1");
            legRight = FindDeep(transform, "RightLeg1");
            nextBurst = Time.time + Rand.Range(1f, 6f);
        }

        void Update()
        {
            if (pose != CoopPose.Peck || Stressed)
            {
                pecksLeft = 0;
                return;
            }

            if (peckStart >= 0f && Time.time - peckStart >= peckTime)
            {
                // That peck's done: start the next in this burst, or wait for the next burst.
                if (--pecksLeft > 0)
                    StartPeck(Time.time + Rand.Range(0.05f, 0.3f));
                else
                {
                    peckStart = -1f;
                    nextBurst = Time.time + Rand.Range(2.5f, 10f);
                }
            }
            else if (peckStart < 0f && Time.time >= nextBurst)
            {
                pecksLeft = Rand.Range(1, 4);
                StartPeck(Time.time);
            }
        }

        void StartPeck(float at)
        {
            peckStart = at;
            depth = Rand.Range(0.7f, 1.1f);
        }

        void LateUpdate()
        {
            // These run after the animation has posed the bones, so they add to it.
            if (sitting)
            {
                // Hide the legs inside the body.
                if (legLeft) legLeft.localScale = Vector3.one * 0.05f;
                if (legRight) legRight.localScale = Vector3.one * 0.05f;
                return;
            }

            float w = PeckWeight() * depth;
            if (w <= 0f)
                return;
            // Tip forward about the chicken's own right-hand axis: the spine first, then the neck on top.
            Vector3 right = transform.right;
            if (spine) spine.rotation = Quaternion.AngleAxis(SpinePeck * w, right) * spine.rotation;
            if (neck) neck.rotation = Quaternion.AngleAxis(NeckPeck * w, right) * neck.rotation;
        }

        float PeckWeight()
        {
            if (peckStart < 0f)
                return 0f;
            float t = (Time.time - peckStart) * speed;
            if (t < 0f) return 0f;
            if (t < PeckDown) return Mathf.SmoothStep(0f, 1f, t / PeckDown);
            if (t < PeckDown + PeckHold) return 1f;
            if (t < PeckDown + PeckHold + PeckUp) return Mathf.SmoothStep(1f, 0f, (t - PeckDown - PeckHold) / PeckUp);
            return 0f;
        }

        static Transform FindDeep(Transform t, string name)
        {
            if (t.name == name) return t;
            for (int i = 0; i < t.childCount; i++)
            {
                var found = FindDeep(t.GetChild(i), name);
                if (found) return found;
            }
            return null;
        }
    }
}
