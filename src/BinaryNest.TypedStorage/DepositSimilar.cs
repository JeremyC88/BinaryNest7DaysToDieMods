namespace BinaryNest.TypedStorage
{
    // Moves the backpack's items that belong to a type into a box.
    //
    // A short version of the vanilla stash loop (XUiM_LootContainer.StashItems), because that has no
    // way to filter which items it moves. Like vanilla it fills stacks already in the box first, then
    // empty slots, and skips locked backpack slots. It only looks at the backpack grid, never the
    // toolbelt.
    //
    // Only items of the box's type move, so the stacks it tops up are always of that type too: it never
    // tops up a stack of mismatched items.
    public static class DepositSimilar
    {
        // Returns true if anything moved.
        public static bool Deposit(XUiC_ItemStackGrid _backpackGrid, TEFeatureStorage _box, StorageType _type)
        {
            if (_backpackGrid == null || _box == null || _type == null)
            {
                return false;
            }

            bool anyMoved = false;
            XUiC_ItemStack[] slots = _backpackGrid.GetItemStackControllers();
            for (int i = 0; i < slots.Length; i++)
            {
                XUiC_ItemStack slot = slots[i];
                if (slot.StackLock || slot.UserLockedSlot)
                {
                    continue;
                }
                ItemStack stack = slot.ItemStack;
                if (stack == null || stack.IsEmpty() || !StorageTypes.Belongs(_type, stack.itemValue))
                {
                    continue;
                }

                // Work on a copy, and only write it back to the slot if something moved.
                ItemStack moving = stack.Clone();
                int before = moving.count;
                _box.TryStackItem(0, moving);
                if (moving.count > 0 && _box.AddItem(moving))
                {
                    moving = ItemStack.Empty;
                }
                if (moving.count == 0)
                {
                    moving = ItemStack.Empty;
                }

                if (moving.IsEmpty() || moving.count != before)
                {
                    slot.ForceSetItemStack(moving);
                    anyMoved = true;
                }

                if (!moving.IsEmpty())
                {
                    // The box is full. The rest stays in the backpack.
                    break;
                }
            }
            return anyMoved;
        }
    }
}
