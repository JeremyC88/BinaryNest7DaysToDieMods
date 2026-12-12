using UnityEngine;

namespace BinaryNest.Weapons
{
    // The Spool Gun's attack: hold fire to spin up, then it shoots like any automatic gun.
    // In XML: Class="BinaryNest.Weapons.SpoolGun, BinaryNest.Weapons".
    //
    // SpinUpTime: seconds to hold before the first shot.
    // SpinDownTime: after the last shot, seconds in which it can fire again without spinning up.
    // Sound_spin_up: played when the spin-up starts.
    //
    // Only the player holding the gun runs this. Other players see and hear the shots as normal.
    public class ItemActionSpoolGun : ItemActionRanged
    {
        public class SpoolData : ItemActionDataRanged
        {
            public bool IsSpinning;
            public bool IsBarShown;
            public float SpinStartTime;
            public float LastFiredTime = float.MinValue;

            public SpoolData(ItemInventoryData _invData, int _indexInEntityOfAction)
                : base(_invData, _indexInEntityOfAction)
            {
            }
        }

        private float spinUpTime = 1f;
        private float spinDownTime = 0.6f;
        private string spinUpSound;

        public override ItemActionData CreateModifierData(ItemInventoryData _invData, int _indexInEntityOfAction)
        {
            return new SpoolData(_invData, _indexInEntityOfAction);
        }

        public override void ReadFrom(DynamicProperties _props)
        {
            base.ReadFrom(_props);
            _props.ParseFloat("SpinUpTime", ref spinUpTime);
            _props.ParseFloat("SpinDownTime", ref spinDownTime);
            _props.ParseString("Sound_spin_up", ref spinUpSound);
        }

        // The game calls this every frame while fire is held, and once when it's let go.
        public override void ExecuteAction(ItemActionData _actionData, bool _bReleased)
        {
            var data = (SpoolData)_actionData;
            if (!_bReleased && NeedsSpinUp(data))
            {
                SpinUp(data);
                return;
            }

            StopSpinning(data, _bReleased);
            var ammoBefore = data.invData.itemValue.Meta;
            base.ExecuteAction(_actionData, _bReleased);
            if (data.invData.itemValue.Meta < ammoBefore)
            {
                data.LastFiredTime = Time.time;
            }
        }

        // An empty, broken or reloading gun goes straight to the normal code, which clicks, jams or waits.
        private bool NeedsSpinUp(SpoolData _data)
        {
            if (Reloading(_data) || !checkAmmo(_data) || _data.invData.itemValue.PercentUsesLeft <= 0f)
            {
                return false;
            }

            if (_data.IsSpinning)
            {
                return Time.time - _data.SpinStartTime < spinUpTime;
            }

            return Time.time - _data.LastFiredTime > spinDownTime;
        }

        private void SpinUp(SpoolData _data)
        {
            var holder = _data.invData.holdingEntity;
            if (!_data.IsSpinning)
            {
                _data.IsSpinning = true;
                _data.SpinStartTime = Time.time;
                if (!string.IsNullOrEmpty(spinUpSound))
                {
                    holder.PlayOneShot(spinUpSound);
                }
            }

            // In third person, keep the character facing the crosshair, as shooting does.
            if (holder is EntityPlayerLocal player)
            {
                player.StartTPCameraLockTimer();
            }
        }

        private void StopSpinning(SpoolData _data, bool _stopSound)
        {
            if (!_data.IsSpinning)
            {
                return;
            }

            _data.IsSpinning = false;
            if (_stopSound && !string.IsNullOrEmpty(spinUpSound))
            {
                _data.invData.holdingEntity.StopOneShot(spinUpSound);
            }
        }

        public override void StopHolding(ItemActionData _data)
        {
            var data = (SpoolData)_data;
            StopSpinning(data, true);
            data.LastFiredTime = float.MinValue;
            ShowBar(data);
            base.StopHolding(_data);
        }

        public override void OnScreenOverlay(ItemActionData _data)
        {
            base.OnScreenOverlay(_data);
            ShowBar((SpoolData)_data);
        }

        // Reuses the bar for charging a throw. It's only touched while spinning, and once more to hide it.
        private void ShowBar(SpoolData _data)
        {
            if ((!_data.IsSpinning && !_data.IsBarShown) || !(_data.invData.holdingEntity is EntityPlayerLocal player))
            {
                return;
            }

            _data.IsBarShown = _data.IsSpinning;
            if (_data.IsSpinning)
            {
                XUiC_ThrowPower.Status(player.PlayerUI, Mathf.Clamp01((Time.time - _data.SpinStartTime) / spinUpTime));
            }
            else
            {
                XUiC_ThrowPower.Status(player.PlayerUI);
            }
        }
    }
}
