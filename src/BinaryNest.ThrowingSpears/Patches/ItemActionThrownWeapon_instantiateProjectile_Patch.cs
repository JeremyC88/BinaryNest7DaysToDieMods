using HarmonyLib;

namespace BinaryNest.ThrowingSpears.Patches
{
    // Patch: ItemActionThrownWeapon.instantiateProjectile
    //
    // Why: the thrown spear (ThrownWeaponMoveScript) keeps a reference to the ItemValue in the
    // player's hand. Straight after the throw, the game calls Inventory.DecHoldingItem, which
    // clears that same ItemValue in place (type 0, no quality, no mods). By the time the spear
    // lands, its item data is gone: it does no damage from the item's effects and gives back an
    // empty item when picked up. Grenades (ItemActionThrowAway) avoid this by cloning first;
    // the thrown weapon code doesn't.
    //
    // Fix: give the thrown spear its own copy. Quality, durability, mods and cosmetics then
    // survive the throw, and the durability used on impact comes off that copy.
    //
    // The spear also keeps the hand slot's action data. On impact, ItemAction.GetDismemberChance reads
    // the item from that slot, which is empty by then, and throws a NullReferenceException. That
    // happens before the spear is marked as landed, so it repeats every physics tick and the spear
    // never hits anything. So the spear also gets its own action data, holding the copied item.
    //
    // Runs once per throw, so it isn't a hot path.
    [HarmonyPatch(typeof(ItemActionThrownWeapon), nameof(ItemActionThrownWeapon.instantiateProjectile))]
    public static class ItemActionThrownWeapon_instantiateProjectile_Patch
    {
        public static void Postfix(ThrownWeaponMoveScript __result, ItemActionData _actionData)
        {
            if (__result == null || __result.itemValueWeapon == null)
            {
                return;
            }

            var thrownItem = __result.itemValueWeapon.Clone();
            __result.itemValueWeapon = thrownItem;

            var thrownInvData = ItemInventoryData.Create(
                _actionData.invData.holdingEntity, new ItemStack(thrownItem, 1), ItemInventoryData.NoSlot);
            __result.actionData = new ItemActionThrowAway.MyInventoryData(
                thrownInvData, _actionData.indexInEntityOfAction);
        }
    }
}
