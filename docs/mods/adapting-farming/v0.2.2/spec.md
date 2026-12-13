# Adapting Farming v0.2.2: Spec

Exact requirements for v0.2.2 of [Adapting Farming](../idea.md), a small compatibility patch on [v0.2.1](../v0.2.1/spec.md). The [roadmap](../roadmap.md) has the version's status and task checklist, and the [testing doc](testing.md) has the tests.

**Status:** testing. It's released, but the test checklist isn't finished.

**Goal:** sort the mod's forest forage into the right type for [Typed Storage Boxes](../../typed-storage/idea.md). Anything not listed here stays as it is in v0.2.1.

## 1. Storage types

Typed Storage Boxes sorts items by name. Four items start with `resource` but not `resourceCrop`, so they'd land in **Resources**, while the vanilla items like them (coffee beans, cotton) are in **Ingredients**. Each gets the `StorageType` property from the [Typed Storage spec](../../typed-storage/v0.1/spec.md#for-other-mods):

```xml
<property name="StorageType" value="ingredients"/>
```

| Item | Internal name | Typed Storage type |
| --- | --- | --- |
| Sunflower Seeds | `resourceSunflowerSeeds` | Ingredients |
| Flax Seeds | `resourceFlaxSeeds` | Ingredients |
| Sesame Seeds | `resourceSesameSeeds` | Ingredients |
| Cocoa Beans | `resourceCocoaBeans` | Ingredients |

Every other item already sorts correctly by name: the crops go to Ingredients, and the seeds and saplings (blocks starting `planted`) go to Ingredients too.

- **No dependency:** Adapting Farming doesn't need Typed Storage Boxes. Without it, the game keeps the property and ignores it.
- **Nothing else changes:** no recipes, loot, unlocks or values.

## 2. Files touched

| File | Changes |
| --- | --- |
| `ModInfo.xml` | Version `0.2.2` |
| `Config/items.xml` | The property on the four items |
| `README.md` in the mod folder | Version and what's new |

No new models, icons or C#.
