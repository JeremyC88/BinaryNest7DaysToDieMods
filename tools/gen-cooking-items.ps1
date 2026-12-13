# Generates Mods/BinaryNest_Farming_Cooking/Config/items.xml from the tables below.
# Run from the repo root:  powershell -NoProfile -File tools/gen-cooking-items.ps1
#
# Each food or drink Extends a vanilla item for its model, sounds and stack size
# (Extends copies properties but NOT effect groups), then gets its own effect group.
# Inventory icons are PNGs named after each item in UIAtlases/ItemIconAtlas/.

$ErrorActionPreference = 'Stop'
$out = Join-Path $PSScriptRoot '..\Mods\BinaryNest_Farming_Cooking\Config\items.xml'

# ---------------------------------------------------------------------------
# Foods and drinks.
#   Base   vanilla item to Extends (model, sounds, stack size, eat action)
#   Food   $foodAmountAdd     Health  foodHealthAmount
#   Water  $waterAmountAdd    Stam    .foodStaminaBonusAdd
#   Unlock "craftingExpandedCooking" for skill unlocks, a book name, or "" for always known
#   Thirst optional: water taken away straight away (a salty snack), shown on the item as negative water
#   StorageType  optional: the Typed Storage Boxes type, for edible items that belong with ingredients.
#                Without it, Typed Storage sorts every food... item into Food
# ---------------------------------------------------------------------------
$foods = @(
  # --- edible ingredients ---
  @{ Name='foodBread';            Base='foodCornBread';          Food=10; Health=0;  Water=0;  Stam=0; Unlock='craftingExpandedCooking' }
  @{ Name='foodCheese';           Base='foodCornBread';          Food=8;  Health=0;  Water=0;  Stam=0; Unlock='craftingExpandedCooking'; StorageType='ingredients' }
  @{ Name='foodChickenMeat';      Base='foodGrilledMeat';        Food=15; Health=5;  Water=0;  Stam=0; Unlock='craftingExpandedCooking' }
  @{ Name='foodMilk';             Base='drinkJarPureMineralWater'; Food=5; Health=0; Water=15; Stam=0; Unlock='cookPlantBasedDairyBook'; NoJar=$true; StorageType='ingredients' }
  # Baked Beans: a tin, looted or bought only. Slightly better than vanilla Can of Peas (10 food, 5 health, 5 water).
  @{ Name='foodCanBakedBeans';    Base='foodCanPeas';            Food=12; Health=5;  Water=5;  Stam=0; Unlock='' }
  # --- snacks ---
  @{ Name='foodTrailMix';         Base='foodCornOnTheCob';       Food=12; Health=5;  Water=0;  Stam=5; Unlock='craftingExpandedCooking'; Thirst=5 }
  @{ Name='foodBeansOnToast';     Base='foodTunaFishGravyToast'; Food=20; Health=5;  Water=0;  Stam=0; Unlock='craftingExpandedCooking' }
  # --- burgers and sandwiches ---
  @{ Name='foodMeatBurger';       Base='foodChiliDog';           Food=40; Health=15; Water=0;  Stam=5; Unlock='craftingExpandedCooking' }
  @{ Name='foodVeggieBurger';     Base='foodChiliDog';           Food=35; Health=15; Water=0;  Stam=5; Unlock='craftingExpandedCooking' }
  @{ Name='foodMeatballSub';      Base='foodChiliDog';           Food=40; Health=15; Water=0;  Stam=5; Unlock='craftingExpandedCooking' }
  @{ Name='foodEggMayoSandwich';  Base='foodShamSandwich';       Food=30; Health=10; Water=0;  Stam=0; Unlock='craftingExpandedCooking' }
  @{ Name='foodChickenMayoSandwich'; Base='foodShamSandwich';    Food=30; Health=10; Water=0;  Stam=0; Unlock='craftingExpandedCooking' }
  @{ Name='foodTunaMelt';         Base='foodTunaFishGravyToast'; Food=30; Health=10; Water=0;  Stam=0; Unlock='craftingExpandedCooking' }
  # --- pizza ---
  @{ Name='foodMargheritaPizza';  Base='foodPumpkinPie';         Food=40; Health=15; Water=0;  Stam=0; Unlock='craftingExpandedCooking' }
  @{ Name='foodMeatFeastPizza';   Base='foodPumpkinPie';         Food=55; Health=20; Water=0;  Stam=10; Unlock='craftingExpandedCooking' }
  @{ Name='foodVeggiePizza';      Base='foodPumpkinPie';         Food=40; Health=15; Water=0;  Stam=0; Unlock='craftingExpandedCooking' }
  @{ Name='foodCalzone';          Base='foodPumpkinPie';         Food=45; Health=15; Water=0;  Stam=5; Unlock='craftingExpandedCooking' }
  # --- pasta ---
  @{ Name='foodTunaPastaBake';    Base='foodSpaghetti';          Food=45; Health=15; Water=0;  Stam=5; Unlock='craftingExpandedCooking' }
  @{ Name='foodChickenMushroomPasta'; Base='foodSpaghetti';      Food=40; Health=15; Water=0;  Stam=5; Unlock='craftingExpandedCooking' }
  @{ Name='foodMacAndCheese';     Base='foodSpaghetti';          Food=40; Health=15; Water=0;  Stam=0; Unlock='craftingExpandedCooking' }
  @{ Name='foodLasagne';          Base='foodShepardsPie';        Food=60; Health=25; Water=0;  Stam=15; Unlock='craftingExpandedCooking' }
  @{ Name='foodPumpkinRavioli';   Base='foodSpaghetti';          Food=40; Health=15; Water=0;  Stam=5; Unlock='craftingExpandedCooking' }
  # --- pastry ---
  @{ Name='foodSausageRoll';      Base='foodCornBread';          Food=20; Health=5;  Water=0;  Stam=0; Unlock='craftingExpandedCooking' }
  @{ Name='foodPasty';            Base='foodShepardsPie';        Food=40; Health=15; Water=0;  Stam=5; Unlock='craftingExpandedCooking' }
  # --- desserts ---
  @{ Name='foodApplePie';         Base='foodBlueberryPie';       Food=50; Health=20; Water=0;  Stam=10; Unlock='craftingExpandedCooking' }
  @{ Name='foodAppleCrumble';     Base='foodBlueberryPie';       Food=50; Health=20; Water=0;  Stam=10; Unlock='craftingExpandedCooking' }
  @{ Name='foodCarrotCake';       Base='foodPumpkinCheesecake';  Food=50; Health=20; Water=0;  Stam=10; Unlock='craftingExpandedCooking' }
  @{ Name='foodCoconutMacaroons'; Base='foodCornBread';          Food=15; Health=5;  Water=0;  Stam=5; Unlock='craftingExpandedCooking' }
  # --- drinks (Base is a jar drink, so the empty jar is given back) ---
  @{ Name='drinkJarAppleJuice';   Base='drinkJarYuccaJuice';     Food=3;  Health=0;  Water=30; Stam=0; Unlock='craftingExpandedCooking'; Drink=$true }
  @{ Name='drinkJarCarrotJuice';  Base='drinkJarYuccaJuice';     Food=3;  Health=0;  Water=30; Stam=0; Unlock='craftingExpandedCooking'; Drink=$true }
  @{ Name='drinkJarTomatoJuice';  Base='drinkJarYuccaJuice';     Food=3;  Health=0;  Water=30; Stam=0; Unlock='craftingExpandedCooking'; Drink=$true }
  @{ Name='drinkCoconutWater';    Base='drinkJarPureMineralWater'; Food=0; Health=0; Water=35; Stam=0; Unlock='craftingExpandedCooking'; Drink=$true; NoJar=$true }
  @{ Name='drinkCoconutSmoothie'; Base='drinkYuccaJuiceSmoothie'; Food=15; Health=5; Water=40; Stam=10; Unlock='craftingExpandedCooking'; Drink=$true }
)

# ---------------------------------------------------------------------------
# Ingredients that can't be eaten. They Extends the vanilla cotton resource, like Wheat.
# They're Ingredients for Typed Storage Boxes, which would otherwise put them in Food by name.
# ---------------------------------------------------------------------------
$resources = @(
  'foodWheatFlour'
  'foodDough'
  'foodPastry'
  'foodPasta'
  'foodTomatoSauce'
  'foodVinegar'
  'foodMayonnaise'
  'foodCoconutOil'
)

# ---------------------------------------------------------------------------
# Station tool add-ons. They Extends the vanilla Cooking Pot (stack of 1, campfire
# tool slot behaviour) without its quality, and each has its own tag.
# ---------------------------------------------------------------------------
$tools = @(
  @{ Name='toolMortarAndPestle'; Value=60 }
  @{ Name='toolPastaMaker'; Value=300 }
  @{ Name='toolFruitPress'; Value='333.34'; Note='Traders sell it for 1000 (x3 markup). The sell price keeps the Cooking Pot''s 0.5 sell scale.' }
  @{ Name='toolFermentingCrock'; Value=1000; Note='Traders sell it for 3000 (x3 markup). The sell price keeps the Cooking Pot''s 0.5 sell scale.' }
  @{ Name='toolBakingTray'; Value=80 }
  @{ Name='toolPizzaStone'; Value=120 }
)

$sb = New-Object System.Text.StringBuilder
[void]$sb.Append(@"
<configs>
	<!-- GENERATED by tools/gen-cooking-items.ps1. Edit the tables there, not this file. -->
	<append xpath="/items">

"@)

foreach ($f in $foods) {
  [void]$sb.Append("`t`t<item name=`"$($f.Name)`">`n")
  [void]$sb.Append("`t`t`t<property name=`"Extends`" value=`"$($f.Base)`"/>`n")
  [void]$sb.Append("`t`t`t<property name=`"CreativeMode`" value=`"Player`"/>`n")
  [void]$sb.Append("`t`t`t<property name=`"DescriptionKey`" value=`"$($f.Name)Desc`"/>`n")
  if ($f.Unlock) { [void]$sb.Append("`t`t`t<property name=`"UnlockedBy`" value=`"$($f.Unlock)`"/>`n") }
  else { [void]$sb.Append("`t`t`t<property name=`"UnlockedBy`" value=`"`"/>`n") }
  if ($f.StorageType) { [void]$sb.Append("`t`t`t<property name=`"StorageType`" value=`"$($f.StorageType)`"/>`n") }
  if ($f.NoJar) {
    # Drunk straight from the shell or carton: no empty jar back.
    [void]$sb.Append("`t`t`t<property class=`"Action0`">`n`t`t`t`t<property name=`"Create_item`" value=`"`"/>`n`t`t`t`t<property name=`"Use_jar_refund`" value=`"false`"/>`n`t`t`t</property>`n")
  }
    [void]$sb.Append("`t`t`t<effect_group tiered=`"false`" name=`"Food Tier 1`">`n")
    if ($f.Food)   { [void]$sb.Append("`t`t`t`t<triggered_effect trigger=`"onSelfPrimaryActionEnd`" action=`"ModifyCVar`" cvar=`"`$foodAmountAdd`" operation=`"add`" value=`"$($f.Food)`"/>`n") }
    if ($f.Water)  { [void]$sb.Append("`t`t`t`t<triggered_effect trigger=`"onSelfPrimaryActionEnd`" action=`"ModifyCVar`" cvar=`"`$waterAmountAdd`" operation=`"add`" value=`"$($f.Water)`"/>`n") }
    if ($f.Health) { [void]$sb.Append("`t`t`t`t<triggered_effect trigger=`"onSelfPrimaryActionEnd`" action=`"ModifyCVar`" cvar=`"foodHealthAmount`" operation=`"add`" value=`"$($f.Health)`"/>`n") }
    if ($f.Thirst) { [void]$sb.Append("`t`t`t`t<triggered_effect trigger=`"onSelfPrimaryActionEnd`" action=`"ModifyStats`" stat=`"water`" operation=`"add`" value=`"-$($f.Thirst)`"/>`n") }
    if ($f.Stam)   { [void]$sb.Append("`t`t`t`t<triggered_effect trigger=`"onSelfPrimaryActionEnd`" action=`"ModifyCVar`" cvar=`".foodStaminaBonusAdd`" operation=`"add`" value=`"$($f.Stam)`"/>`n") }
    [void]$sb.Append("`t`t`t`t<triggered_effect trigger=`"onSelfPrimaryActionEnd`" action=`"AddBuff`" buff=`"buffProcessConsumables`"/>`n")
    if ($f.Thirst) { [void]$sb.Append("`t`t`t`t<display_value name=`"`$waterAmountAdd`" value=`"-$($f.Thirst)`"/>`n") }
    [void]$sb.Append("`t`t`t</effect_group>`n")
  [void]$sb.Append("`t`t</item>`n`n")
}

foreach ($resourceName in $resources) {
  [void]$sb.Append("`t`t<item name=`"$($resourceName)`">`n")
  [void]$sb.Append("`t`t`t<property name=`"Extends`" value=`"resourceCropCottonPlant`" param1=`"CustomIcon`"/>`n")
  [void]$sb.Append("`t`t`t<property name=`"CreativeMode`" value=`"Player`"/>`n")
  [void]$sb.Append("`t`t`t<property name=`"DescriptionKey`" value=`"$($resourceName)Desc`"/>`n")
  [void]$sb.Append("`t`t`t<property name=`"UnlockedBy`" value=`"craftingExpandedCooking`"/>`n")
  [void]$sb.Append("`t`t`t<property name=`"Group`" value=`"Resources,Food/Cooking`"/>`n")
  [void]$sb.Append("`t`t`t<property name=`"Stacknumber`" value=`"100`"/>`n")
  [void]$sb.Append("`t`t`t<property name=`"StorageType`" value=`"ingredients`"/>`n")
  [void]$sb.Append("`t`t</item>`n`n")
}

foreach ($t in $tools) {
  [void]$sb.Append("`t`t<item name=`"$($t.Name)`">`n")
  [void]$sb.Append("`t`t`t<property name=`"Extends`" value=`"toolCookingPot`"/>`n")
  $mesh = "#@modfolder:Resources/binarynestcooking.unity3d?$($t.Name)"
  [void]$sb.Append("`t`t`t<property name=`"Meshfile`" value=`"$mesh`"/>`n")
  [void]$sb.Append("`t`t`t<property name=`"DropMeshfile`" value=`"$mesh`"/>`n")
  [void]$sb.Append("`t`t`t<property name=`"CreativeMode`" value=`"Player`"/>`n")
  [void]$sb.Append("`t`t`t<property name=`"DescriptionKey`" value=`"$($t.Name)Desc`"/>`n")
  [void]$sb.Append("`t`t`t<property name=`"Tags`" value=`"$($t.Name)`"/>`n")
  [void]$sb.Append("`t`t`t<property name=`"DisplayType`" value=`"`"/>`n")
  [void]$sb.Append("`t`t`t<property name=`"ShowQuality`" value=`"false`"/>`n")
  if ($t.Note) { [void]$sb.Append("`t`t`t<!-- $($t.Note) -->`n") }
  [void]$sb.Append("`t`t`t<property name=`"EconomicValue`" value=`"$($t.Value)`"/>`n")
  [void]$sb.Append("`t`t`t<property name=`"UnlockedBy`" value=`"craftingWorkstations`"/>`n")
  [void]$sb.Append("`t`t</item>`n`n")
}

# The coconut milk recipe book: a single-unlock schematic, like vanilla mod schematics.
# Reading it sets the cvar named after the recipe, which unlocks that recipe.
[void]$sb.Append(@"
		<item name="cookPlantBasedDairyBook">
			<property name="Extends" value="schematicNoQualityMaster" param1="CustomIcon"/>
			<property name="CreativeMode" value="Player"/>
			<property name="DescriptionKey" value="cookPlantBasedDairyBookDesc"/>
			<property name="Unlocks" value="foodMilk"/>
			<effect_group tiered="false">
				<triggered_effect trigger="onSelfPrimaryActionEnd" action="ModifyCVar" cvar="foodMilk" operation="set" value="1"/>
				<triggered_effect trigger="onSelfPrimaryActionEnd" action="GiveExp" exp="50"/>
			</effect_group>
		</item>

	</append>

	<!-- Home Cooking Weekly raises Expanded Cooking as well as Food. This matches both the normal
	     level and the Nerd outfit's bonus level. insertAfter keeps the bonus inside its own check. -->
	<insertAfter xpath="/items/item[@name='foodSkillMagazine']/effect_group/triggered_effect[@action='AddProgressionLevel'][@progression_name='craftingFood']">
		<triggered_effect trigger="onSelfPrimaryActionEnd" action="AddProgressionLevel" progression_name="craftingExpandedCooking" level="1"/>
	</insertAfter>
	<!-- The developer magazine that maxes every crafting skill. -->
	<insertAfter xpath="/items/item[@name='adminSkillMagazine']/effect_group/triggered_effect[@action='AddProgressionLevel'][@progression_name='craftingFood']">
		<triggered_effect trigger="onSelfPrimaryActionEnd" action="AddProgressionLevel" progression_name="craftingExpandedCooking" level="51" show_message="false"/>
	</insertAfter>
</configs>

"@)

$dir = Split-Path $out
if (-not (Test-Path $dir)) { New-Item -ItemType Directory -Force $dir | Out-Null }
[System.IO.File]::WriteAllText((Resolve-Path $dir).Path + '\items.xml', ($sb.ToString() -replace "`r`n", "`n"), (New-Object System.Text.UTF8Encoding $false))
"Wrote $out ($($foods.Count) foods/drinks, $($resources.Count) ingredients, $($tools.Count) tools, 1 book)"
