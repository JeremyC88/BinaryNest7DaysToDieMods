using UnityEngine;

namespace BinaryNest.Weapons
{
    // Shows a placeable block, such as a mine, in the hand of whoever is holding it.
    // In XML, on the block: <property name="ShowInHand" value="true"/>. The positions suit a mine-sized block.
    //
    // The game never shows blocks in the hand: it scales them to a tenth and then doesn't make the model.
    // ItemInventoryData_BuildModel_Patch makes it, and this keeps it in the right place. First and third person hold
    // blocks differently, so each has its own grip, measured from the game's block-holding animations.
    public class HeldBlock : MonoBehaviour
    {
        public const string PropShowInHand = "ShowInHand";

        private static readonly Vector3 FirstPersonPosition = new Vector3(0.025f, 0.052f, -0.098f);
        private static readonly Quaternion FirstPersonRotation = Quaternion.Euler(-25f, 0f, 0f);
        private static readonly Vector3 ThirdPersonPosition = new Vector3(0.155f, 0f, -0.105f);
        private static readonly Quaternion ThirdPersonRotation = Quaternion.Euler(-37f, 0f, 0f);

        // Block models stand on the floor of their cell, half a metre down. This moves the middle of a mine to the grip.
        private static readonly Vector3 ModelOffset = new Vector3(0f, 0.45f, 0f);

        private EntityAlive holder;
        private Transform grip;
        private bool isFirstPerson;

        public static GameObject Create(ItemClassBlock _item, ItemValue _itemValue, EntityAlive _holder)
        {
            var showInHand = false;
            var block = _item.GetBlock();
            block.Properties.ParseBool(PropShowInHand, ref showInHand);
            if (!showInHand || !(block.shape is BlockShapeModelEntity shape))
            {
                return null;
            }

            var root = new GameObject("HeldBlock");
            root.transform.SetParent(_holder.InactiveItemTransform, false);

            // The game shrinks the root, so this makes up for it.
            var shrink = _item.GetCorrectionScale();
            var grip = new GameObject("Grip").transform;
            grip.SetParent(root.transform, false);
            grip.localScale = new Vector3(1f / shrink.x, 1f / shrink.y, 1f / shrink.z);

            var model = shape.CloneModel(_itemValue.ToBlockValue(), grip);
            model.localPosition = ModelOffset;
            model.localRotation = Quaternion.identity;
            model.localScale = Vector3.one;
            model.gameObject.SetActive(true);
            foreach (var part in model.GetComponentsInChildren<Transform>(true))
            {
                part.tag = "Untagged"; // or the game takes it for a placed block
            }

            foreach (var part in model.GetComponentsInChildren<Collider>(true))
            {
                part.enabled = false;
            }

            var held = root.AddComponent<HeldBlock>();
            held.holder = _holder;
            held.grip = grip;
            held.UpdateGrip();
            return root;
        }

        // Switching between first and third person keeps the same model, so check which one it is.
        private void LateUpdate()
        {
            if (holder != null && holder.emodel != null && holder.emodel.IsFPV != isFirstPerson)
            {
                UpdateGrip();
            }
        }

        private void UpdateGrip()
        {
            isFirstPerson = holder.emodel != null && holder.emodel.IsFPV;
            grip.localPosition = Vector3.Scale(isFirstPerson ? FirstPersonPosition : ThirdPersonPosition, grip.localScale);
            grip.localRotation = isFirstPerson ? FirstPersonRotation : ThirdPersonRotation;
        }
    }
}
