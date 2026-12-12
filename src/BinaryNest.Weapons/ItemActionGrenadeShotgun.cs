using UnityEngine;

namespace BinaryNest.Weapons
{
    // A shotgun that can also fire grenades. Normal shells work as in any shotgun. A shell whose Action1 is a
    // Projectile is launched instead, and falls and explodes like a rocket with gravity.
    // In XML: Class="BinaryNest.Weapons.GrenadeShotgun, BinaryNest.Weapons".
    //
    // It isn't based on the launcher action, because that expects every ammo type to be a projectile.
    //
    // ItemActionEffects runs for every player nearby, so everyone sees the grenade. Only the shooter's copy
    // hits anything, as with rockets.
    public class ItemActionGrenadeShotgun : ItemActionRanged
    {
        // Sent with each shot. The index of the grenade shell in Magazine_items, plus one.
        private const int NoGrenade = 0;

        public override ItemActionData CreateModifierData(ItemInventoryData _invData, int _indexInEntityOfAction)
        {
            // ProjectileMoveScript needs the launcher's action data. It only adds fields to the normal data.
            return new ItemActionLauncher.ItemActionDataLauncher(_invData, _indexInEntityOfAction);
        }

        private ItemClass GetGrenade(int _ammoIndex)
        {
            if (MagazineItemNames == null || _ammoIndex < 0 || _ammoIndex >= MagazineItemNames.Length)
            {
                return null;
            }

            var ammo = ItemClass.GetItemClass(MagazineItemNames[_ammoIndex]);
            return ammo != null && ammo.Actions.Length > 1 && ammo.Actions[1] is ItemActionProjectile ? ammo : null;
        }

        private bool IsGrenadeLoaded(ItemActionData _actionData)
        {
            return GetGrenade(_actionData.invData.itemValue.SelectedAmmoTypeIndex) != null;
        }

        public override Vector3 fireShot(int _shotIdx, ItemActionDataRanged _actionData, ref bool hitEntityFound)
        {
            if (!IsGrenadeLoaded(_actionData))
            {
                return base.fireShot(_shotIdx, _actionData, ref hitEntityFound);
            }

            hitEntityFound = true; // the grenade reports its own hit or miss when it lands
            return _actionData.invData.holdingEntity.GetLookRay().direction;
        }

        public override int GetActionEffectsValues(ItemActionData _actionData, out Vector3 _startPos, out Vector3 _direction)
        {
            if (!IsGrenadeLoaded(_actionData))
            {
                return base.GetActionEffectsValues(_actionData, out _startPos, out _direction);
            }

            var lookRay = _actionData.invData.holdingEntity.GetLookRay();
            _startPos = lookRay.origin;
            _direction = getDirectionOffset((ItemActionDataRanged)_actionData, lookRay.direction);
            return 0;
        }

        public override int getUserData(ItemActionData _actionData)
        {
            return IsGrenadeLoaded(_actionData) ? _actionData.invData.itemValue.SelectedAmmoTypeIndex + 1 : NoGrenade;
        }

        public override void ItemActionEffects(GameManager _gameManager, ItemActionData _actionData, int _firingState,
            Vector3 _startPos, Vector3 _direction, int _userData = 0)
        {
            base.ItemActionEffects(_gameManager, _actionData, _firingState, _startPos, _direction, _userData);
            if (_firingState == 0 || _userData == NoGrenade)
            {
                return;
            }

            var grenade = GetGrenade(_userData - 1);
            if (grenade != null)
            {
                Launch(grenade, (ItemActionLauncher.ItemActionDataLauncher)_actionData, _startPos, _direction);
            }
        }

        private void Launch(ItemClass _grenade, ItemActionLauncher.ItemActionDataLauncher _actionData, Vector3 _startPos,
            Vector3 _direction)
        {
            var holder = _actionData.invData.holdingEntity;
            var grenadeValue = new ItemValue(_grenade.Id);
            var handle = _grenade.CloneModel(grenadeValue, null);
            if (handle.Instance == null)
            {
                return;
            }

            // It starts at the muzzle, then moves onto the line from the eyes to the crosshair as it flies.
            var model = handle.Instance.transform;
            var muzzle = _actionData.muzzle ? _actionData.muzzle : holder.emodel.GetRightHandTransform();
            model.SetParent(muzzle, false);
            model.SetLocalPositionAndRotation(Vector3.zero, Quaternion.identity);
            model.localScale = Vector3.one;

            var projectile = model.gameObject.AddComponent<ProjectileMoveScript>();
            projectile.itemProjectile = _grenade;
            projectile.itemValueProjectile = grenadeValue;
            projectile.itemValueLauncher = holder.inventory.holdingItemItemValue;
            projectile.itemActionProjectile = (ItemActionProjectile)_grenade.Actions[1];
            projectile.ProjectileOwnerID = holder.entityId;
            projectile.actionData = _actionData;
            projectile.assetHandle = handle;
            model.gameObject.SetActive(true);
            projectile.Fire(_startPos, _direction, holder, hitmaskOverride);
        }
    }
}
