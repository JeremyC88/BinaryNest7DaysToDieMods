using UnityEngine.Scripting;

// The storage type of one box: a tile entity feature, added to every storage block's CompositeFeatures
// by Config/blocks.xml. The game finds feature classes in mod DLLs by their short class name.
//
// NEVER rename this class or move it into a namespace with a clashing name: saves store each feature
// under a hash of its class name, so a rename would make every saved box lose its type.
//
// It's in the global namespace on purpose, like the vanilla TEFeature classes, so the name in the XML
// is just "TEFeatureBNStorageType".
[Preserve]
public class TEFeatureBNStorageType : TEFeatureAbs
{
    // Bumped if the saved data changes. Written in every stream mode.
    private const ushort SaveVersion = 1;

    // The type id, as in typedstorage.xml. Empty for No type. Kept even if the id is no longer in the
    // types file, so the type comes back if the file is fixed.
    private string typeId = string.Empty;

    public string TypeId => typeId;

    // A box only offers a type if a player placed it. POI loot containers have no owner.
    public bool IsTypeable => Parent != null && Parent.PlayerPlaced;

    // The type to use for highlights, the title and Deposit: null for No type, an unknown id, or a box
    // that can't have a type.
    public BinaryNest.TypedStorage.StorageType ActiveType
    {
        get
        {
            if (string.IsNullOrEmpty(typeId) || !IsTypeable)
            {
                return null;
            }
            return BinaryNest.TypedStorage.StorageTypes.GetType(typeId);
        }
    }

    // Sets the type and sends the box to the server (or, on the server, to nearby clients), the same
    // way vanilla does when an item moves in the box.
    public void SetType(string _typeId)
    {
        _typeId ??= string.Empty;
        if (_typeId == typeId)
        {
            return;
        }
        typeId = _typeId;
        SetModified();
    }

    public override void CopyFromInternal(TileEntityComposite _other)
    {
        CopyTypeFrom(_other);
    }

    // Upgrading a wood crate to iron, or a lock being broken, replaces the tile entity.
    public override void UpgradeDowngradeFrom(TileEntityComposite _other)
    {
        base.UpgradeDowngradeFrom(_other);
        CopyTypeFrom(_other);
    }

    private void CopyTypeFrom(TileEntityComposite _other)
    {
        var other = _other?.GetFeature<TEFeatureBNStorageType>();
        if (other != null)
        {
            typeId = other.typeId;
        }
    }

    public override void Read(PooledBinaryReader _br, StreamModeRead _eStreamMode)
    {
        base.Read(_br, _eStreamMode);
        ushort version = _br.ReadUInt16();
        typeId = version >= 1 ? _br.ReadString() ?? string.Empty : string.Empty;
    }

    public override void Write(PooledBinaryWriter _bw, StreamModeWrite _eStreamMode)
    {
        base.Write(_bw, _eStreamMode);
        // Through BinaryWriter, because PooledBinaryWriter also has Span overloads that net48 can't see.
        var writer = (System.IO.BinaryWriter)_bw;
        writer.Write(SaveVersion);
        writer.Write(typeId ?? string.Empty);
    }
}
