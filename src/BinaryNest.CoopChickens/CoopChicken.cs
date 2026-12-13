using UnityEngine;

namespace BinaryNest.CoopChickens
{
    /// <summary>
    /// One chicken at a coop: a stripped copy of the vanilla chicken that pecks, shuffles, turns
    /// and flaps around its spot, or sits on a roof. Purely visual, and local to each player.
    /// </summary>
    public class CoopChicken : MonoBehaviour
    {
        static readonly int ForwardId = Animator.StringToHash("Forward");
        static readonly int IsMovingId = Animator.StringToHash("IsMoving");
        static readonly int IsAliveId = Animator.StringToHash("IsAlive");
        static readonly int IsOnGroundId = Animator.StringToHash("IsOnGround");
        static readonly int AttackId = Animator.StringToHash("AttackTrigger");
        static readonly int PainId = Animator.StringToHash("PainTrigger");

        const float ShuffleRadius = 0.12f;
        const float WalkSpeed = 0.25f;
        const float TurnTime = 0.6f;
        const float WalkForward = 0.35f;
        // The sitting chicken's belly is this far above its feet, at the coop chickens' size.
        public const float SitDrop = 0.108f;

        enum Act { Idle, Walk, Turn }

        public bool Stressed;

        Animator animator;
        Transform legLeft, legRight;
        bool sitting;
        Vector3 home;
        float homeYaw;

        Act act;
        float nextAction;
        Vector3 walkTo;
        float turnFrom, turnTo, turnStart;

        public void Init(CoopSpot spot)
        {
            sitting = spot.Sitting;
            home = spot.Position;
            homeYaw = spot.Yaw;
            transform.localPosition = home - (sitting ? new Vector3(0, SitDrop, 0) : Vector3.zero);
            transform.localRotation = Quaternion.Euler(0, homeYaw, 0);

            animator = GetComponentInChildren<Animator>(true);
            if (animator)
            {
                animator.SetBool(IsAliveId, true);
                animator.SetBool(IsOnGroundId, true);
            }
            legLeft = FindDeep(transform, "LeftLeg1");
            legRight = FindDeep(transform, "RightLeg1");
            // Start at different moments, so a coop's chickens don't move in step.
            nextAction = Time.time + Random.Range(0.5f, 4f);
        }

        void Update()
        {
            switch (act)
            {
                case Act.Walk:
                    StepWalk();
                    break;
                case Act.Turn:
                    StepTurn();
                    break;
                default:
                    if (Time.time >= nextAction)
                        PickAction();
                    break;
            }
        }

        void LateUpdate()
        {
            // Sitting: hide the legs inside the body after the animation has posed them.
            if (sitting)
            {
                if (legLeft) legLeft.localScale = Vector3.one * 0.05f;
                if (legRight) legRight.localScale = Vector3.one * 0.05f;
            }
        }

        void PickAction()
        {
            float roll = Random.value;
            if (sitting)
            {
                if (Stressed && roll < 0.4f) Flap();
                else StartTurn(25f);
                nextAction = Time.time + (Stressed ? Random.Range(3f, 6f) : Random.Range(5f, 12f));
                return;
            }

            if (Stressed)
            {
                if (roll < 0.4f) StartWalk();
                else if (roll < 0.8f) StartTurn(45f);
                else Flap();
                nextAction = Time.time + Random.Range(1f, 3f);
            }
            else
            {
                if (roll < 0.5f) Peck();
                else if (roll < 0.75f) StartWalk();
                else StartTurn(45f);
                nextAction = Time.time + Random.Range(2f, 6f);
            }
        }

        void Peck()
        {
            if (animator) animator.SetTrigger(AttackId);
        }

        void Flap()
        {
            if (animator) animator.SetTrigger(PainId);
        }

        void StartWalk()
        {
            Vector2 offset = Random.insideUnitCircle * ShuffleRadius;
            walkTo = home + new Vector3(offset.x, 0, offset.y);
            if ((walkTo - transform.localPosition).sqrMagnitude < 0.0009f)
                return;
            act = Act.Walk;
            SetWalking(true);
        }

        void StepWalk()
        {
            Vector3 pos = transform.localPosition;
            Vector3 to = walkTo - pos;
            to.y = 0;
            float step = WalkSpeed * Time.deltaTime;
            if (to.magnitude <= step)
            {
                transform.localPosition = new Vector3(walkTo.x, pos.y, walkTo.z);
                SetWalking(false);
                // Settle back towards the spot's own direction.
                StartTurn(45f);
                return;
            }
            transform.localPosition = pos + to.normalized * step;
            var face = Quaternion.LookRotation(to, Vector3.up);
            transform.localRotation = Quaternion.RotateTowards(transform.localRotation, face, 360f * Time.deltaTime);
        }

        void StartTurn(float range)
        {
            act = Act.Turn;
            turnFrom = transform.localEulerAngles.y;
            turnTo = homeYaw + Random.Range(-range, range);
            turnStart = Time.time;
            if (animator && !sitting) animator.SetFloat(ForwardId, 0.1f);
        }

        void StepTurn()
        {
            float t = Mathf.Clamp01((Time.time - turnStart) / TurnTime);
            float yaw = Mathf.LerpAngle(turnFrom, turnTo, Mathf.SmoothStep(0, 1, t));
            transform.localRotation = Quaternion.Euler(0, yaw, 0);
            if (t >= 1f)
            {
                act = Act.Idle;
                if (animator && !sitting) animator.SetFloat(ForwardId, 0f);
            }
        }

        void SetWalking(bool on)
        {
            if (!animator) return;
            animator.SetBool(IsMovingId, on);
            animator.SetFloat(ForwardId, on ? WalkForward : 0f);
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
