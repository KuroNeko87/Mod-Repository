# Compatibility database

The data is in `08-compatibility.json`. It covers 2791 releases and 6307 potential conflicts. Everything here comes from reading the files, and nothing was confirmed by running them. IDs are defaults that a config file can change.

| Kind of finding | Count |
| --- | --- |
| block-id | 4371 |
| class-replacement | 1078 |
| item-id | 573 |
| on-top-of-forge | 229 |
| vanilla-block-replaced | 30 |
| entity-id | 22 |
| block-id-vanilla | 4 |

## Reported at the time

| Release | With | Report |
| --- | --- | --- |
| Mine & Blade: Battlegear 2.7.5 | Portal Gun | Crashes the game |
| Mine & Blade: Battlegear 2.7.5 | Keep Items | Crashes the game |
| Mine & Blade: Battlegear 2.7.5 | Dynamic Lights, More Enchanting, Tropicraft, Armor Stand, Aether | Minor issues |
| skinpatch no version | Player API client | Both include class vq, so only one can work |
| The Aether 1.9 Pre-Release | Mine & Blade: Battlegear | Minor issues, per the Battlegear author |
| The Better Animations Collection V1 | Smart Moving | The optional "Bending Knees, Please" part does not work with it |
| The Better Animations Collection V1 | Improved First Person | The optional "Bending Knees, Please" part does not work with it |

## Potential

| Releases | Finding |
| --- | --- |
| Allwillfall 2-2 | Appears to replace Minecraft block 4 on purpose (BlockCobble) |
| Block Physics Mod unversioned | Appears to replace Minecraft block 4, 45, 48 on purpose (BlockBrick, BlockCobble) |
| CraftBukkit with Forge (MCPC) r4.1 | Appears to replace Minecraft block 1-34, 36-124 on purpose (Block, BlockBed, BlockBloodStone, BlockBookshelf, BlockBrewingStand, BlockButton, BlockCactus, BlockCake, BlockCauldron, BlockChest, BlockClay, BlockCrops, BlockDeadBush, BlockDiode, BlockDirt, BlockDispenser, BlockDoor, BlockDragonEgg, BlockEnchantmentTable, BlockEnderPortal, BlockEnderPortalFrame, BlockFence, BlockFenceGate, BlockFire, BlockFlower, BlockFlowing, BlockFurnace, BlockGlass, BlockGrass, BlockGravel, BlockHugeMushroom, BlockIce, BlockJukeBox, BlockLadder, BlockLeaves, BlockLever, BlockLightStone, BlockLockedChest, BlockLog, BlockLongGrass, BlockMelon, BlockMinecartDetector, BlockMinecartTrack, BlockMobSpawner, BlockMonsterEggs, BlockMushroom, BlockMycel, BlockNetherWart, BlockNote, BlockObsidian, BlockOre, BlockOreBlock, BlockPiston, BlockPistonExtension, BlockPistonMoving, BlockPortal, BlockPressurePlate, BlockPumpkin, BlockRedstoneLamp, BlockRedstoneOre, BlockRedstoneTorch, BlockRedstoneWire, BlockReed, BlockSand, BlockSandStone, BlockSapling, BlockSign, BlockSlowSand, BlockSmoothBrick, BlockSnow, BlockSnowBlock, BlockSoil, BlockSponge, BlockStairs, BlockStationary, BlockStem, BlockStep, BlockStone, BlockTNT, BlockThinFence, BlockTorch, BlockTrapdoor, BlockVine, BlockWaterLily, BlockWeb, BlockWood, BlockWorkbench) |
| CraftBukkit r5.0 | Appears to replace Minecraft block 1-34, 36-124 on purpose (Block, BlockBed, BlockBloodStone, BlockBookshelf, BlockBrewingStand, BlockButton, BlockCactus, BlockCake, BlockCauldron, BlockChest, BlockClay, BlockCrops, BlockDeadBush, BlockDiode, BlockDirt, BlockDispenser, BlockDoor, BlockDragonEgg, BlockEnchantmentTable, BlockEnderPortal, BlockEnderPortalFrame, BlockFence, BlockFenceGate, BlockFire, BlockFlower, BlockFlowing, BlockFurnace, BlockGlass, BlockGrass, BlockGravel, BlockHugeMushroom, BlockIce, BlockJukeBox, BlockLadder, BlockLeaves, BlockLever, BlockLightStone, BlockLockedChest, BlockLog, BlockLongGrass, BlockMelon, BlockMinecartDetector, BlockMinecartTrack, BlockMobSpawner, BlockMonsterEggs, BlockMushroom, BlockMycel, BlockNetherWart, BlockNote, BlockObsidian, BlockOre, BlockOreBlock, BlockPiston, BlockPistonExtension, BlockPistonMoving, BlockPortal, BlockPressurePlate, BlockPumpkin, BlockRedstoneLamp, BlockRedstoneOre, BlockRedstoneTorch, BlockRedstoneWire, BlockReed, BlockSand, BlockSandStone, BlockSapling, BlockSign, BlockSlowSand, BlockSmoothBrick, BlockSnow, BlockSnowBlock, BlockSoil, BlockSponge, BlockStairs, BlockStationary, BlockStem, BlockStep, BlockStone, BlockTNT, BlockThinFence, BlockTorch, BlockTrapdoor, BlockVine, BlockWaterLily, BlockWeb, BlockWood, BlockWorkbench) |
| CraftBukkit r5.1 | Appears to replace Minecraft block 1-34, 36-124 on purpose (Block, BlockBed, BlockBloodStone, BlockBookshelf, BlockBrewingStand, BlockButton, BlockCactus, BlockCake, BlockCauldron, BlockChest, BlockClay, BlockCrops, BlockDeadBush, BlockDiode, BlockDirt, BlockDispenser, BlockDoor, BlockDragonEgg, BlockEnchantmentTable, BlockEnderPortal, BlockEnderPortalFrame, BlockFence, BlockFenceGate, BlockFire, BlockFlower, BlockFlowing, BlockFurnace, BlockGlass, BlockGrass, BlockGravel, BlockHugeMushroom, BlockIce, BlockJukeBox, BlockLadder, BlockLeaves, BlockLever, BlockLightStone, BlockLockedChest, BlockLog, BlockLongGrass, BlockMelon, BlockMinecartDetector, BlockMinecartTrack, BlockMobSpawner, BlockMonsterEggs, BlockMushroom, BlockMycel, BlockNetherWart, BlockNote, BlockObsidian, BlockOre, BlockOreBlock, BlockPiston, BlockPistonExtension, BlockPistonMoving, BlockPortal, BlockPressurePlate, BlockPumpkin, BlockRedstoneLamp, BlockRedstoneOre, BlockRedstoneTorch, BlockRedstoneWire, BlockReed, BlockSand, BlockSandStone, BlockSapling, BlockSign, BlockSlowSand, BlockSmoothBrick, BlockSnow, BlockSnowBlock, BlockSoil, BlockSponge, BlockStairs, BlockStationary, BlockStem, BlockStep, BlockStone, BlockTNT, BlockThinFence, BlockTorch, BlockTrapdoor, BlockVine, BlockWaterLily, BlockWeb, BlockWood, BlockWorkbench) |
| Editable Signs 41 | Appears to replace Minecraft block 63, 68 on purpose (BlockEditableSign) |
| Editable Signs 42 | Appears to replace Minecraft block 63, 68 on purpose (BlockEditableSign) |
| Editable Signs 43 | Appears to replace Minecraft block 63, 68 on purpose (BlockEditableSign) |
| Editable Signs 44 | Appears to replace Minecraft block 63, 68 on purpose (BlockEditableSign) |
| Editable Signs 45 | Appears to replace Minecraft block 63, 68 on purpose (BlockEditableSign) |
| Editable Signs unversioned | Appears to replace Minecraft block 63, 68 on purpose (BlockEditableSign) |
| Editable Signs unversioned-mc1.2.5 | Appears to replace Minecraft block 63, 68 on purpose (BlockEditableSign) |
| Enchanting Plus 1.0b | Appears to replace Minecraft block 116 on purpose (BlockEnchantmentTablePlus) |
| Evilminecraft 0.666-b547 | Appears to replace Minecraft block 4, 48 on purpose (BlockCobblestone, BlockMossy) |
| FarmCraftory 1.6.6 | Appears to replace Minecraft block 60 on purpose (BlockRuneFarmland) |
| MineColony rc20 | Default block IDs 97-103, 105-110 are already used by Minecraft 1.2.5 |
| MineColony rc19 | Default block IDs 97-103, 105-109 are already used by Minecraft 1.2.5 |
| MineFactory Reloaded 1.5.3 | Default block IDs 124 are already used by Minecraft 1.2.5 |
| MineFactory Reloaded 1.5.3-mc1.2.5 | Default block IDs 124 are already used by Minecraft 1.2.5 |
| Mo' Zombies 2.0.2 | Appears to replace Minecraft block 12-13 on purpose (pb) |
| Railcraft 5.4.7b | Appears to replace Minecraft block 85 on purpose (BlockFenceReplacement) |
| Railcraft 6.0.0pre25 | Appears to replace Minecraft block 85 on purpose (BlockFenceReplacement) |
| Railcraft 5.3.3 | Appears to replace Minecraft block 85 on purpose (BlockFenceReplacement) |
| Railcraft 5.4.7 | Appears to replace Minecraft block 85 on purpose (BlockFenceReplacement) |
| SeasonCraftory 0.8.5 | Appears to replace Minecraft block 2, 18, 78-79 on purpose (BlockRemoveIce, BlockRemoveSnow, BlockSnowLeaves, BlockSpringGrass) |
| Single Player Commands 3.2.2 | Appears to replace Minecraft block 51 on purpose (BlockTypeMask) |
| TerraFirmaCraft b2-build48g | Appears to replace Minecraft block 5-6, 17-18, 31, 37-40, 53-54, 58-59, 78-79, 83, 106 on purpose (BlockChestTFC, BlockCrop, BlockCustomFlower, BlockCustomIce, BlockCustomLeaves, BlockCustomMushroom, BlockCustomReed, BlockCustomSapling, BlockCustomSnow, BlockCustomStairs, BlockCustomTallGrass, BlockCustomVine, BlockTerraPlanks, BlockTerraWood, BlockTerraWorkbench) |
| Treecapitator 1.2.5.e | Appears to replace Minecraft block 17 on purpose (BlockTree) |
| Treecapitator 1.2.5.h | Appears to replace Minecraft block 17 on purpose (BlockTree) |
| Treecapitator unversioned | Appears to replace Minecraft block 17 on purpose (BlockTree) |
| TreeFeller 1.3 | Appears to replace Minecraft block 17 on purpose (BlockTreeFeller) |
| WorldEditCUI unversioned | Appears to replace Minecraft block 51 on purpose (BlockTypeMask) |
| Zeppelin 0.30 | Appears to replace Minecraft block 7 on purpose (BlockMetaPair) |
| Zeppelin 0.31 | Appears to replace Minecraft block 7 on purpose (BlockMetaPair) |
| 2D Craft 1.3.1 / Better World Generation 102 | Both contain Minecraft class alb, vx; whichever is installed last wins |
| 2D Craft 1.3.1 / Better World Generation 3-103 | Both contain Minecraft class alb, vx, xd; whichever is installed last wins |
| 2D Craft 1.3.1 / Candy Land Mod 1.1.01.2.5 | Both contain Minecraft class aiy, alb; whichever is installed last wins |
| 2D Craft 1.3.1 / CleanWeather unversioned | Both contain Minecraft class aiy, alb, lr; whichever is installed last wins |
| 2D Craft 1.3.1 / Damage mod v3.8 | Both contain Minecraft class acq; whichever is installed last wins |
| 2D Craft 1.3.1 / DimensionAPI 1.5.1 | Both contain Minecraft class aiy, alb; whichever is installed last wins |
| 2D Craft 1.3.1 / FM DebugMod 1 | Both contain Minecraft class aiy, net/minecraft/client/Minecraft; whichever is installed last wins |
| 2D Craft 1.3.1 / Generator Ports , 1.1.4 | Both contain Minecraft class vx; whichever is installed last wins |
| 2D Craft 1.3.1 / GravityCraft beta3 | Both contain Minecraft class acq, aiy, alb, lr, net/minecraft/client/Minecraft, nn, xd, xh; whichever is installed last wins |
| 2D Craft 1.3.1 / Gulliver 0.8.1 | Both contain Minecraft class acq, lr, nn, xd; whichever is installed last wins |
| 2D Craft 1.3.1 / Infinite Map Visualizer unversioned | Both contain Minecraft class net/minecraft/client/Minecraft; whichever is installed last wins |
| 2D Craft 1.3.1 / LOTR MOD unversioned | Both contain Minecraft class acq, aiy, ij, net/minecraft/client/Minecraft, nn, xd; whichever is installed last wins |
| 2D Craft 1.3.1 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class acq, aiy, akf, alb, ii, lr, net/minecraft/client/Minecraft, nn, vx, xd, xh, so it goes in after Forge and may undo part of it |
| 2D Craft 1.3.1 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class acq, aiy, akf, alb, ii, lr, net/minecraft/client/Minecraft, nn, vx, xd, xh, so it goes in after Forge and may undo part of it |
| 2D Craft 1.3.1 / Risugami's ModLoader unversioned | Both contain Minecraft class alb, vx; whichever is installed last wins |
| 2D Craft 1.3.1 / MoreCreative 2.5 | Both contain Minecraft class net/minecraft/client/Minecraft; whichever is installed last wins |
| 2D Craft 1.3.1 / Mystcraft 0.8.6b-forge-3.3.7.135 | Both contain Minecraft class alb, xd; whichever is installed last wins |
| 2D Craft 1.3.1 / Mystcraft 0.8.6b-other-build | Both contain Minecraft class alb, xd; whichever is installed last wins |
| 2D Craft 1.3.1 / Mystcraft 0.9.1.02 | Both contain Minecraft class alb, xd; whichever is installed last wins |
| 2D Craft 1.3.1 / OptiFine 1.2.5-hd-c6 | Both contain Minecraft class acq, lr; whichever is installed last wins |
| 2D Craft 1.3.1 / OptiFine 6 | Both contain Minecraft class acq, lr; whichever is installed last wins |
| 2D Craft 1.3.1 / OptiFine unversioned | Both contain Minecraft class acq, lr; whichever is installed last wins |
| 2D Craft 1.3.1 / PanoramaKit 2.2.1 | Both contain Minecraft class aka; whichever is installed last wins |
| 2D Craft 1.3.1 / Rei's Minimap 3.0-04 | Both contain Minecraft class aiy; whichever is installed last wins |
| 2D Craft 1.3.1 / Rei's Minimap 3.2-04 | Both contain Minecraft class aiy; whichever is installed last wins |
| 2D Craft 1.3.1 / Rei's Minimap 3.2-05 | Both contain Minecraft class aiy; whichever is installed last wins |
| 2D Craft 1.3.1 / SimpleGuns 7.0 | Both contain Minecraft class lr; whichever is installed last wins |
| 2D Craft 1.3.1 / Smart Moving 9.5 | Both contain Minecraft class net/minecraft/client/Minecraft; whichever is installed last wins |
| 2D Craft 1.3.1 / Stepup unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| 2D Craft 1.3.1 / Telescope v5.3 | Both contain Minecraft class lr; whichever is installed last wins |
| 2D Craft 1.3.1 / TerraFirmaCraft b2-build48g | Both contain Minecraft class alb, vx; whichever is installed last wins |
| 2D Craft 1.3.1 / ThrowableSlimeballs unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| 2D Craft 1.3.1 / Tropicraft 3.0.5 | Both contain Minecraft class lr; whichever is installed last wins |
| 2D Craft 1.3.1 / UsefulPlus unversioned | Both contain Minecraft class aiy; whichever is installed last wins |
| 2D Craft 1.3.1 / VillageInfo unversioned | Both contain Minecraft class aiy; whichever is installed last wins |
| 2D Craft 1.3.1 / WASTELAND MOD unversioned | Both contain Minecraft class alb; whichever is installed last wins |
| 2D Craft 1.3.1 / WMLLStable 21125 | Both contain Minecraft class aiy; whichever is installed last wins |
| 2D Craft 1.3.1 / ZombieCraft unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| 3D Items 1.3 / 4096 Fix 4096-fix-v4 | Both contain Minecraft class tw; whichever is installed last wins |
| 3D Items 1.3 / Gulliver 0.8.1 | Both contain Minecraft class tw; whichever is installed last wins |
| 3D Items 1.3 / LOTR MOD unversioned | Both contain Minecraft class tw; whichever is installed last wins |
| 3D Items 1.3 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class tw, so it goes in after Forge and may undo part of it |
| 3D Items 1.3 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class tw, so it goes in after Forge and may undo part of it |
| 3D Items 1.3 / Mystcraft 0.9.1.02 | Both contain Minecraft class tw; whichever is installed last wins |
| 3D Items 1.3 / UseCount unversioned | Both contain Minecraft class tw; whichever is installed last wins |
| 3D Items 3d / 4096 Fix 4096-fix-v4 | Both contain Minecraft class tw; whichever is installed last wins |
| 3D Items 3d / Gulliver 0.8.1 | Both contain Minecraft class tw; whichever is installed last wins |
| 3D Items 3d / LOTR MOD unversioned | Both contain Minecraft class tw; whichever is installed last wins |
| 3D Items 3d / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class tw, so it goes in after Forge and may undo part of it |
| 3D Items 3d / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class tw, so it goes in after Forge and may undo part of it |
| 3D Items 3d / Mystcraft 0.9.1.02 | Both contain Minecraft class tw; whichever is installed last wins |
| 3D Items 3d / UseCount unversioned | Both contain Minecraft class tw; whichever is installed last wins |
| 4096 Fix 4096-fix-v4 / AdvancedMobs 1.9 | Both contain Minecraft class jg, yy; whichever is installed last wins |
| 4096 Fix 4096-fix-v4 / CleanWeather unversioned | Both contain Minecraft class pb; whichever is installed last wins |
| 4096 Fix 4096-fix-v4 / Colouredligths 1.0 | Both contain Minecraft class pb; whichever is installed last wins |
| 4096 Fix 4096-fix-v4 / DumbMobs unversioned | Both contain Minecraft class jg; whichever is installed last wins |
| 4096 Fix 4096-fix-v4 / Enderman Dont Pickup Blocks Mod 12.1 | Both contain Minecraft class jg; whichever is installed last wins |
| 4096 Fix 4096-fix-v4 / Faster Obsidian unversioned | Both contain Minecraft class pb; whichever is installed last wins |
| 4096 Fix 4096-fix-v4 / GlowingOres unversioned | Both contain Minecraft class pb; whichever is installed last wins |
| 4096 Fix 4096-fix-v4 / GoldGamerModPack 1.2 | Both contain Minecraft class pb, yy; whichever is installed last wins |
| 4096 Fix 4096-fix-v4 / GravityCraft beta3 | Both contain Minecraft class pb; whichever is installed last wins |
| 4096 Fix 4096-fix-v4 / Gulliver 0.8.1 | Both contain Minecraft class jg, mn, pb, tw, yy; whichever is installed last wins |
| 4096 Fix 4096-fix-v4 / HarderDays 2.6 | Both contain Minecraft class jg; whichever is installed last wins |
| 4096 Fix 4096-fix-v4 / ID Resolver patch for Forge 3.3.8.152 forge-3.3.8.152 | Both contain Minecraft class pb; whichever is installed last wins |
| 4096 Fix 4096-fix-v4 / LOTR MOD unversioned | Both contain Minecraft class pb, tw, vf; whichever is installed last wins |
| 4096 Fix 4096-fix-v4 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class gv, jg, mn, ol, pb, ra, tw, vf, so it goes in after Forge and may undo part of it |
| 4096 Fix 4096-fix-v4 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class gv, jg, mn, ol, pb, ra, tw, vf, so it goes in after Forge and may undo part of it |
| 4096 Fix 4096-fix-v4 / Mo' Zombies 2.0.2 | Both contain Minecraft class yy; whichever is installed last wins |
| 4096 Fix 4096-fix-v4 / Museraes Tweaks unversioned | Both contain Minecraft class jg; whichever is installed last wins |
| 4096 Fix 4096-fix-v4 / Mystcraft 0.8.6b-forge-3.3.7.135 | Both contain Minecraft class ra; whichever is installed last wins |
| 4096 Fix 4096-fix-v4 / Mystcraft 0.8.6b-other-build | Both contain Minecraft class ra; whichever is installed last wins |
| 4096 Fix 4096-fix-v4 / Mystcraft 0.9.1.02 | Both contain Minecraft class jg, mn, ra, tw, yy; whichever is installed last wins |
| 4096 Fix 4096-fix-v4 / UseCount unversioned | Both contain Minecraft class tw; whichever is installed last wins |
| 4096 Fix 4096-fix-v4 / UsefulPlus unversioned | Both contain Minecraft class pb; whichever is installed last wins |
| AbsorbingChestsEtc 2 / Better World Generation 3-103 | Both contain Minecraft class zz; whichever is installed last wins |
| AbsorbingChestsEtc 2 / Green Stone Wire Mod 0.2.4 | Both contain Minecraft class alj; whichever is installed last wins |
| AbsorbingChestsEtc 2 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class alj, sn, uf, so it goes in after Forge and may undo part of it |
| AbsorbingChestsEtc 2 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class alj, sn, uf, so it goes in after Forge and may undo part of it |
| AbsorbingChestsEtc 2 / ModernLeafDecay unversioned | Both contain Minecraft class uf; whichever is installed last wins |
| AbsorbingChestsEtc 2 / Risugami's ModLoader unversioned | Both contain Minecraft class alj; whichever is installed last wins |
| AbsorbingChestsEtc 2 / ModLoaderMP 1 | Both contain Minecraft class zz; whichever is installed last wins |
| AbsorbingChestsEtc 2 / Museraes Tweaks unversioned | Both contain Minecraft class uf; whichever is installed last wins |
| AbsorbingChestsEtc 2 / Original Chests Mod unversioned | Both contain Minecraft class sn; whichever is installed last wins |
| AbsorbingChestsEtc 2 / RanaCraft 11 | Both contain Minecraft class uf; whichever is installed last wins |
| AbsorbingChestsEtc 2 / SeasonCraftory 0.8.5 | Both contain Minecraft class gu; whichever is installed last wins |
| AbsorbingChestsEtc 2 / ThiccChests unversioned | Both contain Minecraft class sn; whichever is installed last wins |
| AbsorbingChestsEtc 2 / UsefulCrafts 1.4 | Both contain Minecraft class alj; whichever is installed last wins |
| AbsorbingChestsEtc 2 / WASTELAND MOD unversioned | Both contain Minecraft class zz; whichever is installed last wins |
| AbsorbingChestsEtc 2 / You Did This To Yourself 2 | Both contain Minecraft class gd; whichever is installed last wins |
| Additional Buildcraft Objects 3.1.6-0.9.1 / The Aether 1.0.0 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / The Aether 1.9-pre | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / The Aether 1.9-pre1 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / Candy Land Mod 1.1.01.2.5 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / CarpenterCraft 13-2409397 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / Conveyor 1.1.0 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / Enderbro Updated unversioned | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / Glorite 1.1 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / Goblins Mod 3.8.7 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / GRAVITY SCIENCE 0.4 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / Grenades Plus 15-2845948 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / Grim3212's Mods 3212 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / Jammy Furniture Mod 3.6 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / Jammy Furniture Mod 780 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / Lego Mod 1 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / MoCobblestone 0.1 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / MoMobsOres unversioned | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / MoreOres 2 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / MoreThenEnough 0.5 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / Ore Creepers 1.0.1 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / Pokemobs 5 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / RingMod 2.0 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / Seeds 1.1 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / SimpleGuns 7.0 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / Special Cakes unversioned | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / SpellCraft unversioned | Both default to item ID 10300-10305 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / The Eternal Frost Mod 1.2 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / Transformers 1.3 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / Wildcaves 3.0 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / Xtra Food 1.0.5 | Both default to block ID 200 |
| Additional Buildcraft Objects 3.1.6-0.9.1 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / The Aether 1.0.0 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / The Aether 1.9-pre | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / The Aether 1.9-pre1 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / Candy Land Mod 1.1.01.2.5 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / CarpenterCraft 13-2409397 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / Conveyor 1.1.0 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / Enderbro Updated unversioned | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / Glorite 1.1 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / Goblins Mod 3.8.7 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / GRAVITY SCIENCE 0.4 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / Grenades Plus 15-2845948 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / Grim3212's Mods 3212 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / Jammy Furniture Mod 3.6 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / Jammy Furniture Mod 780 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / Lego Mod 1 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / MoCobblestone 0.1 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / MoMobsOres unversioned | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / MoreOres 2 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / MoreThenEnough 0.5 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / Ore Creepers 1.0.1 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / Pokemobs 5 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / RingMod 2.0 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / Seeds 1.1 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / SimpleGuns 7.0 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / Special Cakes unversioned | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / SpellCraft unversioned | Both default to item ID 10300-10305 |
| Additional Buildcraft Objects build-100 / The Eternal Frost Mod 1.2 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / Transformers 1.3 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / Wildcaves 3.0 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / Xtra Food 1.0.5 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / The Aether 1.0.0 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / The Aether 1.9-pre | Both default to block ID 200 |
| Additional Buildcraft Objects latest / The Aether 1.9-pre1 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / Candy Land Mod 1.1.01.2.5 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / CarpenterCraft 13-2409397 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / Conveyor 1.1.0 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / Enderbro Updated unversioned | Both default to block ID 200 |
| Additional Buildcraft Objects latest / Glorite 1.1 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / Goblins Mod 3.8.7 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / GRAVITY SCIENCE 0.4 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / Grenades Plus 15-2845948 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / Grim3212's Mods 3212 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / Jammy Furniture Mod 3.6 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / Jammy Furniture Mod 780 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / Lego Mod 1 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / MoCobblestone 0.1 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / MoMobsOres unversioned | Both default to block ID 200 |
| Additional Buildcraft Objects latest / MoreOres 2 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / MoreThenEnough 0.5 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / Ore Creepers 1.0.1 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / Pokemobs 5 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / RingMod 2.0 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / Seeds 1.1 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / SimpleGuns 7.0 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / Special Cakes unversioned | Both default to block ID 200 |
| Additional Buildcraft Objects latest / SpellCraft unversioned | Both default to item ID 10300-10305 |
| Additional Buildcraft Objects latest / The Eternal Frost Mod 1.2 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / Transformers 1.3 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / Wildcaves 3.0 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / Xtra Food 1.0.5 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| Additional Pipes 3.1.0 / Additional Pipes for BuildCraft 3.2.0.3 | Both default to item ID 4047 |
| Additional Pipes 3.1.0 / BuildCraft 2.1.3 | Both default to item ID 4047 |
| Additional Pipes for BuildCraft 3.2.0.3 / BuildCraft 2.1.3 | Both default to item ID 4047 |
| AdminiumTools 0.1 / CraftBukkit r5.0 | Both default to item ID 2256-2262 |
| AdminiumTools 0.1 / CraftBukkit r5.1 | Both default to item ID 2256-2262 |
| AdminiumTools 0.1 / CraftBukkit with Forge (MCPC) r4.1 | Both default to item ID 2256-2262 |
| AdminiumTools 0.1 / Ender Gem unversioned | Both default to item ID 2259 |
| AdminiumTools 0.1 / Glorite 1.1 | Both default to item ID 2256-2260 |
| AdminiumTools 0.1 / Lego Mod 1 | Both default to item ID 2256-2257 |
| AdminiumTools 0.1 / Mini Tools unversioned | Both default to item ID 2261-2262 |
| AdminiumTools 0.1 / Spooncraft Mod 1.0 | Both default to item ID 2256-2260 |
| AdminiumTools 0.1 / Tools Plus 1.0 | Both default to item ID 2256-2262 |
| Backpack (FML port) 2.3.5 / Backpacks (MightyPork) unversioned | Both default to item ID 18586 |
| Advanced Machines 1.5 / The Aether 1.0.0 | Both default to block ID 188 |
| Advanced Machines 1.5 / The Aether 1.9-pre | Both default to block ID 188 |
| Advanced Machines 1.5 / The Aether 1.9-pre1 | Both default to block ID 188 |
| Advanced Machines 1.5 / CarpenterCraft 13-2409397 | Both default to block ID 188 |
| Advanced Machines 1.5 / Grim3212's Mods 3212 | Both default to block ID 188 |
| Advanced Machines 1.5 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 188 |
| Advanced Machines 1.5 / The Eternal Frost Mod 1.2 | Both default to block ID 188 |
| Advanced Machines 1.5 / TrapCraft 1.03 | Both default to block ID 188 |
| Advanced Machines 1.5 / Weaponizer rv4.1 | Both default to block ID 188 |
| AdvancedItemsMod unversioned / Better World Generation 102 | Both contain Minecraft class ql; whichever is installed last wins |
| AdvancedItemsMod unversioned / Enderbro Updated unversioned | Both contain Minecraft class yw; whichever is installed last wins |
| AdvancedItemsMod unversioned / Evilminecraft 0.666-b547 | Both default to item ID 6283 |
| AdvancedItemsMod unversioned / GravityCraft beta3 | Both contain Minecraft class yw; whichever is installed last wins |
| AdvancedItemsMod unversioned / Grenades Plus 15-2845948 | Both default to item ID 7266 |
| AdvancedItemsMod unversioned / Gulliver 0.8.1 | Both contain Minecraft class yw; whichever is installed last wins |
| AdvancedItemsMod unversioned / Hunger Tweaks unversioned | Both contain Minecraft class yw; whichever is installed last wins |
| AdvancedItemsMod unversioned / LegendarySword unversioned | Both contain Minecraft class uk; whichever is installed last wins |
| AdvancedItemsMod unversioned / Lightsabers 9 | Both contain Minecraft class uk; whichever is installed last wins |
| AdvancedItemsMod unversioned / LOTR MOD unversioned | Both contain Minecraft class cg, lx, ql, yw; whichever is installed last wins |
| AdvancedItemsMod unversioned / ManyMoreTools unversioned | Both contain Minecraft class uk; whichever is installed last wins |
| AdvancedItemsMod unversioned / Melon Equipment Mod 1.0 | Both contain Minecraft class cg, uk; whichever is installed last wins |
| AdvancedItemsMod unversioned / MiddleAgesMod 1.2.2 | Both contain Minecraft class cg, uk; whichever is installed last wins |
| AdvancedItemsMod unversioned / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class yw, so it goes in after Forge and may undo part of it |
| AdvancedItemsMod unversioned / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class yw, so it goes in after Forge and may undo part of it |
| AdvancedItemsMod unversioned / Mo' Zombies 2.0.2 | Both contain Minecraft class yw; whichever is installed last wins |
| AdvancedItemsMod unversioned / MoMobsOres unversioned | Both contain Minecraft class cg, uk; whichever is installed last wins |
| AdvancedItemsMod unversioned / MoreOres 2 | Both contain Minecraft class cg, uk; whichever is installed last wins |
| AdvancedItemsMod unversioned / Museraes Tweaks unversioned | Both contain Minecraft class yw; whichever is installed last wins |
| AdvancedItemsMod unversioned / Newbie Items 4.0 | Both contain Minecraft class cg, uk; whichever is installed last wins |
| AdvancedItemsMod unversioned / Pam's HarvestCraft 5.3.8.2 | Both default to item ID 6283 |
| AdvancedItemsMod unversioned / Simpleores 2 | Both contain Minecraft class cg, uk; whichever is installed last wins |
| AdvancedItemsMod unversioned / Skyrim Swords 0.0.1 | Both contain Minecraft class uk; whichever is installed last wins |
| AdvancedItemsMod unversioned / Steel Mod unversioned | Both contain Minecraft class cg, uk; whichever is installed last wins |
| AdvancedItemsMod unversioned / ZombieCraft unversioned | Both contain Minecraft class yw; whichever is installed last wins |
| AdvancedMobs 1.9 / All my pets unversioned | Both contain Minecraft class cu, qr, rd, un; whichever is installed last wins |
| AdvancedMobs 1.9 / Arrows Mod unversioned | Both contain Minecraft class nm; whichever is installed last wins |
| AdvancedMobs 1.9 / BetterMobs 051.2.5 | Both contain Minecraft class ajg, xr, yd; whichever is installed last wins |
| AdvancedMobs 1.9 / CleanWeather unversioned | Both contain Minecraft class akr; whichever is installed last wins |
| AdvancedMobs 1.9 / Dr O's Modpack 2 | Both contain Minecraft class cu; whichever is installed last wins |
| AdvancedMobs 1.9 / DumbMobs unversioned | Both contain Minecraft class ajg, cu, ed, jg, qr, rd, un, xr; whichever is installed last wins |
| AdvancedMobs 1.9 / Enderman Dont Pickup Blocks Mod 12.1 | Both contain Minecraft class jg; whichever is installed last wins |
| AdvancedMobs 1.9 / GeneticsMod unversioned | Both contain Minecraft class ajg, cb, qr, rd, un, yd; whichever is installed last wins |
| AdvancedMobs 1.9 / GoldGamerModPack 1.2 | Both contain Minecraft class rd, yy; whichever is installed last wins |
| AdvancedMobs 1.9 / GravityCraft beta3 | Both contain Minecraft class rh; whichever is installed last wins |
| AdvancedMobs 1.9 / Gulliver 0.8.1 | Both contain Minecraft class adg, aic, aja, ax, cb, cu, ed, is, jg, nm, qn, qr, rd, sf, tg, ue, un, yd, yy; whichever is installed last wins |
| AdvancedMobs 1.9 / HarderDays 2.6 | Both contain Minecraft class aja, ajg, cb, jg, xr, yd; whichever is installed last wins |
| AdvancedMobs 1.9 / Human Villagers 1.5 | Both contain Minecraft class ed; whichever is installed last wins |
| AdvancedMobs 1.9 / LOTR MOD unversioned | Both contain Minecraft class ax, cb, ed, sf, yd; whichever is installed last wins |
| AdvancedMobs 1.9 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class cu, jg, tg, so it goes in after Forge and may undo part of it |
| AdvancedMobs 1.9 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class cu, jg, tg, so it goes in after Forge and may undo part of it |
| AdvancedMobs 1.9 / Mo' Zombies 2.0.2 | Both contain Minecraft class un, yy, zb; whichever is installed last wins |
| AdvancedMobs 1.9 / Museraes Tweaks unversioned | Both contain Minecraft class cu, jg, qr, rd, un, yd; whichever is installed last wins |
| AdvancedMobs 1.9 / Mystcraft 0.9.1.02 | Both contain Minecraft class jg, un, yy; whichever is installed last wins |
| AdvancedMobs 1.9 / No More Silverfish Griefing 01 | Both contain Minecraft class qn; whichever is installed last wins |
| AdvancedMobs 1.9 / Project guns 2331396 | Both contain Minecraft class nm; whichever is installed last wins |
| AdvancedMobs 1.9 / RanaCraft 11 | Both contain Minecraft class ajg; whichever is installed last wins |
| AdvancedMobs 1.9 / Skyrim Swords 0.0.1 | Both contain Minecraft class adg; whichever is installed last wins |
| AdvancedMobs 1.9 / UsefulCrafts 1.4 | Both contain Minecraft class qr; whichever is installed last wins |
| AdvancedMobs 1.9 / World Tweaks 2 | Both contain Minecraft class fn, qr, rd, un; whichever is installed last wins |
| AdvancedMobs 1.9 / World Tweaks unversioned | Both contain Minecraft class fn, qr, rd, un; whichever is installed last wins |
| AdvancedMobs 1.9 / XXL Slimes unversioned | Both contain Minecraft class aja; whichever is installed last wins |
| AdvancedMobs 1.9 / ZombieCraft unversioned | Both contain Minecraft class ajg, cb, ed, xr, yd; whichever is installed last wins |
| AdvancedMobs 1.9 / Zombires unversioned | Both contain Minecraft class ajg, ax; whichever is installed last wins |
| Adventure Apples unversioned / SpellCraft unversioned | Both default to item ID 10264-10265 |
| The Aether 1.0.0 / Amethyst 1.0 | Both default to block ID 179, 181 |
| The Aether 1.0.0 / BuildCraft-IndustrialCraft Crossover ib-0.08 | Both default to block ID 210-212 |
| The Aether 1.0.0 / Better Foods Mod 0.6 | Both default to block ID 182, 202 |
| The Aether 1.0.0 / Better Than Wolves 59 | Both default to block ID 209-210, 212-220 |
| The Aether 1.0.0 / BrainStone 1.8.2-beta | Both default to block ID 210-215 |
| The Aether 1.0.0 / Campcraft 3 | Both default to block ID 170-171, 175, 205-220 |
| The Aether 1.0.0 / Candy Land Mod 1.1.01.2.5 | Both default to block ID 200-209 |
| The Aether 1.0.0 / CarpenterCraft 13-2409397 | Both default to block ID 165-198, 200-210, 212-213 |
| The Aether 1.0.0 / ChefCraftory pre1.3.4 | Both default to block ID 167-169 |
| The Aether 1.0.0 / Coffee 1.2.3 | Both default to block ID 214-217 |
| The Aether 1.0.0 / Colouredligths 1.0 | Both default to block ID 210-216 |
| The Aether 1.0.0 / Compact Solar Arrays 2.3.2.10 | Both default to block ID 183 |
| The Aether 1.0.0 / Compact Solar Arrays 2.3.2.10-mc1.2.5 | Both default to block ID 183 |
| The Aether 1.0.0 / ComputerCraft 1.4 | Both default to block ID 207-210 |
| The Aether 1.0.0 / ComputerCraft 1.41 | Both default to block ID 207-210 |
| The Aether 1.0.0 / ComputerCraft 1.41-mc1.2.5 | Both default to block ID 207-210 |
| The Aether 1.0.0 / Conveyor 1.1.0 | Both default to block ID 200-202, 205-206 |
| The Aether 1.0.0 / Coral Reef 1.2.5-f | Both default to block ID 176-180 |
| The Aether 1.0.0 / Coral Reef r2 | Both default to block ID 176-180 |
| The Aether 1.0.0 / DarkShadows v2.1 | Both default to block ID 165-168 |
| The Aether 1.0.0 / Decoratives Mod 1.4.0 | Both default to block ID 165-172 |
| The Aether 1.0.0 / Dexmark 5 | Both default to block ID 198 |
| The Aether 1.0.0 / Dexmark unversioned | Both default to block ID 198 |
| The Aether 1.0.0 / Dr O's Modpack 2 | Both default to block ID 207-220 |
| The Aether 1.0.0 / Dustmod 0.6.1c | Both default to block ID 220 |
| The Aether 1.0.0 / Enderbro Updated unversioned | Both default to block ID 200 |
| The Aether 1.0.0 / EnergyCraft 0.1 | Both default to block ID 165 |
| The Aether 1.0.0 / Equivalent Exchange 2 1.4.3.1 | Both default to block ID 175-179 |
| The Aether 1.0.0 / Equivalent Exchange 2 1.4.6.7 | Both default to block ID 175-179 |
| The Aether 1.0.0 / Equivalent Exchange 2 5 | Both default to block ID 175-179 |
| The Aether 1.0.0 / Explosives 3.4 | Both default to block ID 201-206 |
| The Aether 1.0.0 / ExtraBiomesXL 1.18 | Both default to block ID 165-178 |
| The Aether 1.0.0 / Fire Block unversioned | Both default to block ID 220 |
| The Aether 1.0.0 / Forbidden Forest 1.02 | Both default to block ID 210-217, 219-220 |
| The Aether 1.0.0 / Forbidden Forest 1.02 | Both default to item ID 17256-17257, 17259-17271, 17279 |
| The Aether 1.0.0 / FruitCraftory 1.0.4 | Both default to block ID 170-172 |
| The Aether 1.0.0 / GlassCraft 2.95 | Both default to block ID 202-204 |
| The Aether 1.0.0 / Glorite 1.1 | Both default to block ID 200-201 |
| The Aether 1.0.0 / Goblins Mod 3.8.7 | Both default to block ID 200-212, 214 |
| The Aether 1.0.0 / Goblins Mod 3.9.1 | Both default to block ID 201-213 |
| The Aether 1.0.0 / GRAVITY SCIENCE 0.4 | Both default to block ID 200-213 |
| The Aether 1.0.0 / Grenades Plus 15-2845948 | Both default to block ID 200-201 |
| The Aether 1.0.0 / Grim3212's Mods 3212 | Both default to block ID 167, 180-192, 200-220 |
| The Aether 1.0.0 / HeadTrophy unversioned | Both default to block ID 165-166 |
| The Aether 1.0.0 / Immibis Core 49.1.1 | Both default to block ID 194 |
| The Aether 1.0.0 / Immibis Core 49.1.1-mc1.2.5 | Both default to block ID 194 |
| The Aether 1.0.0 / Immibis Core 49.2.1 | Both default to block ID 194 |
| The Aether 1.0.0 / Immibis Core 49.2.2 | Both default to block ID 194 |
| The Aether 1.0.0 / InfusementCraft unversioned | Both default to block ID 180-185 |
| The Aether 1.0.0 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 170-198, 200-203 |
| The Aether 1.0.0 / Invasion Mod 0.9.4 | Both default to entity ID 109-113 |
| The Aether 1.0.0 / Iron Chests 3.3.1.21 | Both default to block ID 181 |
| The Aether 1.0.0 / Iron Chests 3.3.1.22 | Both default to block ID 181 |
| The Aether 1.0.0 / Iron Chests 3.4.2.28 | Both default to block ID 181 |
| The Aether 1.0.0 / Iron Chests 3.4.2.28-mc1.2.5 | Both default to block ID 181 |
| The Aether 1.0.0 / Iron Chests 3.7.2.39 | Both default to block ID 181 |
| The Aether 1.0.0 / Iron Chests 3.8.0.40 | Both default to block ID 181 |
| The Aether 1.0.0 / Iron Chests 3.8.0.40-mc1.2.5 | Both default to block ID 181 |
| The Aether 1.0.0 / Italian Food 2.1.2 | Both default to block ID 217-220 |
| The Aether 1.0.0 / Jammy Furniture Mod 3.6 | Both default to block ID 200-220 |
| The Aether 1.0.0 / Jammy Furniture Mod 780 | Both default to block ID 200-220 |
| The Aether 1.0.0 / Lego Mod 1 | Both default to block ID 200 |
| The Aether 1.0.0 / LightMod 1.0 | Both default to block ID 210-216 |
| The Aether 1.0.0 / Lightsaber 0.4 | Both default to entity ID 110-111 |
| The Aether 1.0.0 / Logistics Pipes 0.4.5.67 | Both default to block ID 201 |
| The Aether 1.0.0 / Logistics Pipes 0.5.0.101 | Both default to block ID 201 |
| The Aether 1.0.0 / Logistics Pipes 0.5.0.8 | Both default to block ID 201 |
| The Aether 1.0.0 / Lost Miner 1.0.2 | Both default to block ID 170, 178 |
| The Aether 1.0.0 / MiddleAgesMod 1.2.2 | Both default to block ID 201-212 |
| The Aether 1.0.0 / Millénaire 2.5.1 | Both default to block ID 180-186 |
| The Aether 1.0.0 / Millénaire 2.5.2 | Both default to block ID 180-186 |
| The Aether 1.0.0 / Millénaire 2.5.3 | Both default to block ID 180-186 |
| The Aether 1.0.0 / Millénaire 2.5.4 | Both default to block ID 180-186 |
| The Aether 1.0.0 / Millénaire 2.5.5 | Both default to block ID 180-186 |
| The Aether 1.0.0 / Millénaire 2.5.7 | Both default to block ID 180-186 |
| The Aether 1.0.0 / Millénaire 2.5.8 | Both default to block ID 180-186 |
| The Aether 1.0.0 / Millénaire 2.5.9 | Both default to block ID 180-186 |
| The Aether 1.0.0 / Millénaire 2.6 | Both default to block ID 180-186 |
| The Aether 1.0.0 / Millénaire 2.6.1 | Both default to block ID 180-186 |
| The Aether 1.0.0 / Millénaire 2.7 | Both default to block ID 180-186 |
| The Aether 1.0.0 / Millénaire 2.7.1 | Both default to block ID 180-186 |
| The Aether 1.0.0 / Millénaire 2.7.2 | Both default to block ID 180-186 |
| The Aether 1.0.0 / Millénaire 2.7.3 | Both default to block ID 180-186 |
| The Aether 1.0.0 / Millénaire 2.7.4 | Both default to block ID 180-186 |
| The Aether 1.0.0 / Millénaire 2.7.5 | Both default to block ID 180-186 |
| The Aether 1.0.0 / Millénaire 2.7.6 | Both default to block ID 180-186 |
| The Aether 1.0.0 / Millénaire 2.7.7 | Both default to block ID 180-186 |
| The Aether 1.0.0 / Millénaire 2.7.8 | Both default to block ID 180-186 |
| The Aether 1.0.0 / MoCobblestone 0.1 | Both default to block ID 200-202 |
| The Aether 1.0.0 / MoMobsOres unversioned | Both default to block ID 200-206 |
| The Aether 1.0.0 / More Ores Mod 2267359 | Both default to block ID 165-169 |
| The Aether 1.0.0 / More Pistons 0.9.6 | Both default to block ID 210-218 |
| The Aether 1.0.0 / More Pistons 0.9.9 | Both default to block ID 210-218 |
| The Aether 1.0.0 / More Pistons 1.0 | Both default to block ID 210-220 |
| The Aether 1.0.0 / More Pistons 1.0-mc1.2.5 | Both default to block ID 210-220 |
| The Aether 1.0.0 / More Stairs and Hidden Lights unversioned | Both default to block ID 217-220 |
| The Aether 1.0.0 / MoreBlocksMod unversioned | Both default to block ID 165-169 |
| The Aether 1.0.0 / MoreOres 2 | Both default to block ID 200-209 |
| The Aether 1.0.0 / MoreThenEnough 0.5 | Both default to block ID 200, 205-206 |
| The Aether 1.0.0 / ObsidianIngots 3.1.5 | Both default to block ID 211-213, 219 |
| The Aether 1.0.0 / Ore Creepers 1.0.1 | Both default to block ID 200-205 |
| The Aether 1.0.0 / Pam's EarthCraft 1.6.5 | Both default to block ID 167, 206-212 |
| The Aether 1.0.0 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 165-166, 168-170, 189-191, 215-217 |
| The Aether 1.0.0 / Peacefulrecipes 1.4 | Both default to block ID 176 |
| The Aether 1.0.0 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| The Aether 1.0.0 / Pokemobs 0.6 | Both default to block ID 201-202 |
| The Aether 1.0.0 / Pokemobs 5 | Both default to block ID 200-202 |
| The Aether 1.0.0 / Power Converters 1.3.4 | Both default to block ID 190 |
| The Aether 1.0.0 / Power Converters 1.3.4-mc1.2.5 | Both default to block ID 190 |
| The Aether 1.0.0 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| The Aether 1.0.0 / Railcraft 5.3.3 | Both default to block ID 202, 204-205, 207-209 |
| The Aether 1.0.0 / Railcraft 5.4.7 | Both default to block ID 202, 204-205, 207-209 |
| The Aether 1.0.0 / Railcraft 5.4.7b | Both default to block ID 202, 204-205, 207-209 |
| The Aether 1.0.0 / Railcraft 6.0.0pre25 | Both default to block ID 202, 204-205, 207-211 |
| The Aether 1.0.0 / Ramsbeckite 1.0 | Both default to block ID 190-192 |
| The Aether 1.0.0 / RanaCraft 11 | Both default to block ID 165 |
| The Aether 1.0.0 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| The Aether 1.0.0 / RingMod 2.0 | Both default to block ID 200 |
| The Aether 1.0.0 / Seeds 1.1 | Both default to block ID 200-202 |
| The Aether 1.0.0 / Shelf r1 | Both default to block ID 180 |
| The Aether 1.0.0 / Shelf r2 | Both default to block ID 180 |
| The Aether 1.0.0 / SimpleGuns 7.0 | Both default to block ID 200-214 |
| The Aether 1.0.0 / Simpleores 2 | Both default to block ID 180-184, 190-194 |
| The Aether 1.0.0 / Special Cakes unversioned | Both default to block ID 200-202 |
| The Aether 1.0.0 / Spooncraft Mod 1.0 | Both default to block ID 179-180 |
| The Aether 1.0.0 / Steve's Carts 1.4.4 | Both default to block ID 168-174 |
| The Aether 1.0.0 / Steve's Carts 1.5.0 | Both default to block ID 168-174 |
| The Aether 1.0.0 / Steve's Carts 1.5.1 | Both default to block ID 168-174 |
| The Aether 1.0.0 / The Eternal Frost Mod 1.2 | Both default to block ID 178-198, 200-208, 210-219 |
| The Aether 1.0.0 / The Legend of Notch beta1031 | Both default to block ID 205-207 |
| The Aether 1.0.0 / The Spider Queen 5.4 | Both default to block ID 173-176, 178-186, 189 |
| The Aether 1.0.0 / Thirstmod 0.6.3 | Both default to block ID 195-197 |
| The Aether 1.0.0 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-210 |
| The Aether 1.0.0 / Toomuchtnt 1.1 | Both default to block ID 165-166 |
| The Aether 1.0.0 / Tornadoes 1.0 | Both default to block ID 210 |
| The Aether 1.0.0 / Tornadoes 1.1 | Both default to block ID 210 |
| The Aether 1.0.0 / Transformers 1.3 | Both default to block ID 200-201 |
| The Aether 1.0.0 / TrapCraft 1.03 | Both default to block ID 184-191 |
| The Aether 1.0.0 / Trinia unversioned | Both default to block ID 210-211, 214-215 |
| The Aether 1.0.0 / Tropicraft 3.0.5 | Both default to block ID 210-211, 213-219 |
| The Aether 1.0.0 / UgoCraft unversioned | Both default to block ID 170-171, 175 |
| The Aether 1.0.0 / Undead 0.4 | Both default to block ID 175-177, 179-180 |
| The Aether 1.0.0 / Undead 0.5 | Both default to block ID 175-176, 179-180, 182 |
| The Aether 1.0.0 / Undead 02 | Both default to block ID 175 |
| The Aether 1.0.0 / Undead 03 | Both default to block ID 175-177, 179 |
| The Aether 1.0.0 / Undead 04 | Both default to block ID 175-177, 179-180 |
| The Aether 1.0.0 / UndeadPlus 0.6 | Both default to block ID 175-176, 179-180, 182-184 |
| The Aether 1.0.0 / Useful Storage 1.0 | Both default to block ID 167-170 |
| The Aether 1.0.0 / UsefulChest 1.3.8 | Both default to block ID 201 |
| The Aether 1.0.0 / UsefulCrafts 1.4 | Both default to block ID 185 |
| The Aether 1.0.0 / VariableDispenser 1.0.1 | Both default to block ID 216 |
| The Aether 1.0.0 / VariationTorch 1.0.0 | Both default to block ID 211-215 |
| The Aether 1.0.0 / Weaponizer rv4.1 | Both default to block ID 180-191 |
| The Aether 1.0.0 / Wildcaves 3.0 | Both default to block ID 200 |
| The Aether 1.0.0 / Xtra Food 1.0.5 | Both default to block ID 200-205 |
| The Aether 1.0.0 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| The Aether 1.9-pre / Amethyst 1.0 | Both default to block ID 179, 181 |
| The Aether 1.9-pre / BuildCraft-IndustrialCraft Crossover ib-0.08 | Both default to block ID 210-212 |
| The Aether 1.9-pre / Better Foods Mod 0.6 | Both default to block ID 182, 202 |
| The Aether 1.9-pre / Better Than Wolves 59 | Both default to block ID 209-210, 212-220 |
| The Aether 1.9-pre / BrainStone 1.8.2-beta | Both default to block ID 210-215 |
| The Aether 1.9-pre / Campcraft 3 | Both default to block ID 170-171, 175, 205-220 |
| The Aether 1.9-pre / Candy Land Mod 1.1.01.2.5 | Both default to block ID 200-209 |
| The Aether 1.9-pre / CarpenterCraft 13-2409397 | Both default to block ID 165-210, 212-213 |
| The Aether 1.9-pre / ChefCraftory pre1.3.4 | Both default to block ID 167-169 |
| The Aether 1.9-pre / Coffee 1.2.3 | Both default to block ID 214-217 |
| The Aether 1.9-pre / Colouredligths 1.0 | Both default to block ID 210-216 |
| The Aether 1.9-pre / Compact Solar Arrays 2.3.2.10 | Both default to block ID 183 |
| The Aether 1.9-pre / Compact Solar Arrays 2.3.2.10-mc1.2.5 | Both default to block ID 183 |
| The Aether 1.9-pre / ComputerCraft 1.4 | Both default to block ID 207-210 |
| The Aether 1.9-pre / ComputerCraft 1.41 | Both default to block ID 207-210 |
| The Aether 1.9-pre / ComputerCraft 1.41-mc1.2.5 | Both default to block ID 207-210 |
| The Aether 1.9-pre / Conveyor 1.1.0 | Both default to block ID 200-202, 205-206 |
| The Aether 1.9-pre / Coral Reef 1.2.5-f | Both default to block ID 176-180 |
| The Aether 1.9-pre / Coral Reef r2 | Both default to block ID 176-180 |
| The Aether 1.9-pre / DarkShadows v2.1 | Both default to block ID 165-168 |
| The Aether 1.9-pre / Decoratives Mod 1.4.0 | Both default to block ID 165-172 |
| The Aether 1.9-pre / Dexmark 5 | Both default to block ID 198-199 |
| The Aether 1.9-pre / Dexmark unversioned | Both default to block ID 198-199 |
| The Aether 1.9-pre / Dr O's Modpack 2 | Both default to block ID 207-220 |
| The Aether 1.9-pre / Dustmod 0.6.1c | Both default to block ID 220 |
| The Aether 1.9-pre / Enderbro Updated unversioned | Both default to block ID 200 |
| The Aether 1.9-pre / EnergyCraft 0.1 | Both default to block ID 165 |
| The Aether 1.9-pre / Equivalent Exchange 2 1.4.3.1 | Both default to block ID 175-179 |
| The Aether 1.9-pre / Equivalent Exchange 2 1.4.6.7 | Both default to block ID 175-179 |
| The Aether 1.9-pre / Equivalent Exchange 2 5 | Both default to block ID 175-179 |
| The Aether 1.9-pre / Explosives 3.4 | Both default to block ID 201-206 |
| The Aether 1.9-pre / ExtraBiomesXL 1.18 | Both default to block ID 165-178 |
| The Aether 1.9-pre / Fire Block unversioned | Both default to block ID 220 |
| The Aether 1.9-pre / Forbidden Forest 1.02 | Both default to block ID 210-217, 219-220 |
| The Aether 1.9-pre / Forbidden Forest 1.02 | Both default to item ID 17256-17271, 17279 |
| The Aether 1.9-pre / FruitCraftory 1.0.4 | Both default to block ID 170-172 |
| The Aether 1.9-pre / GlassCraft 2.95 | Both default to block ID 202-204 |
| The Aether 1.9-pre / Glorite 1.1 | Both default to block ID 200-201 |
| The Aether 1.9-pre / Goblins Mod 3.8.7 | Both default to block ID 200-212, 214 |
| The Aether 1.9-pre / Goblins Mod 3.9.1 | Both default to block ID 201-213 |
| The Aether 1.9-pre / GRAVITY SCIENCE 0.4 | Both default to block ID 200-213 |
| The Aether 1.9-pre / Grenades Plus 15-2845948 | Both default to block ID 200-201 |
| The Aether 1.9-pre / Grim3212's Mods 3212 | Both default to block ID 167, 180-192, 200-220 |
| The Aether 1.9-pre / HeadTrophy unversioned | Both default to block ID 165-166 |
| The Aether 1.9-pre / Immibis Core 49.1.1 | Both default to block ID 194 |
| The Aether 1.9-pre / Immibis Core 49.1.1-mc1.2.5 | Both default to block ID 194 |
| The Aether 1.9-pre / Immibis Core 49.2.1 | Both default to block ID 194 |
| The Aether 1.9-pre / Immibis Core 49.2.2 | Both default to block ID 194 |
| The Aether 1.9-pre / InfusementCraft unversioned | Both default to block ID 180-185 |
| The Aether 1.9-pre / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 170-203 |
| The Aether 1.9-pre / Invasion Mod 0.9.4 | Both default to entity ID 109-113 |
| The Aether 1.9-pre / Iron Chests 3.3.1.21 | Both default to block ID 181 |
| The Aether 1.9-pre / Iron Chests 3.3.1.22 | Both default to block ID 181 |
| The Aether 1.9-pre / Iron Chests 3.4.2.28 | Both default to block ID 181 |
| The Aether 1.9-pre / Iron Chests 3.4.2.28-mc1.2.5 | Both default to block ID 181 |
| The Aether 1.9-pre / Iron Chests 3.7.2.39 | Both default to block ID 181 |
| The Aether 1.9-pre / Iron Chests 3.8.0.40 | Both default to block ID 181 |
| The Aether 1.9-pre / Iron Chests 3.8.0.40-mc1.2.5 | Both default to block ID 181 |
| The Aether 1.9-pre / Italian Food 2.1.2 | Both default to block ID 217-220 |
| The Aether 1.9-pre / Jammy Furniture Mod 3.6 | Both default to block ID 200-220 |
| The Aether 1.9-pre / Jammy Furniture Mod 780 | Both default to block ID 200-220 |
| The Aether 1.9-pre / Lego Mod 1 | Both default to block ID 200 |
| The Aether 1.9-pre / LightMod 1.0 | Both default to block ID 210-216 |
| The Aether 1.9-pre / Lightsaber 0.4 | Both default to entity ID 110-111 |
| The Aether 1.9-pre / Logistics Pipes 0.4.5.67 | Both default to block ID 201 |
| The Aether 1.9-pre / Logistics Pipes 0.5.0.101 | Both default to block ID 201 |
| The Aether 1.9-pre / Logistics Pipes 0.5.0.8 | Both default to block ID 201 |
| The Aether 1.9-pre / Lost Miner 1.0.2 | Both default to block ID 170, 178 |
| The Aether 1.9-pre / MiddleAgesMod 1.2.2 | Both default to block ID 201-212 |
| The Aether 1.9-pre / Millénaire 2.5.1 | Both default to block ID 180-186 |
| The Aether 1.9-pre / Millénaire 2.5.2 | Both default to block ID 180-186 |
| The Aether 1.9-pre / Millénaire 2.5.3 | Both default to block ID 180-186 |
| The Aether 1.9-pre / Millénaire 2.5.4 | Both default to block ID 180-186 |
| The Aether 1.9-pre / Millénaire 2.5.5 | Both default to block ID 180-186 |
| The Aether 1.9-pre / Millénaire 2.5.7 | Both default to block ID 180-186 |
| The Aether 1.9-pre / Millénaire 2.5.8 | Both default to block ID 180-186 |
| The Aether 1.9-pre / Millénaire 2.5.9 | Both default to block ID 180-186 |
| The Aether 1.9-pre / Millénaire 2.6 | Both default to block ID 180-186 |
| The Aether 1.9-pre / Millénaire 2.6.1 | Both default to block ID 180-186 |
| The Aether 1.9-pre / Millénaire 2.7 | Both default to block ID 180-186 |
| The Aether 1.9-pre / Millénaire 2.7.1 | Both default to block ID 180-186 |
| The Aether 1.9-pre / Millénaire 2.7.2 | Both default to block ID 180-186 |
| The Aether 1.9-pre / Millénaire 2.7.3 | Both default to block ID 180-186 |
| The Aether 1.9-pre / Millénaire 2.7.4 | Both default to block ID 180-186 |
| The Aether 1.9-pre / Millénaire 2.7.5 | Both default to block ID 180-186 |
| The Aether 1.9-pre / Millénaire 2.7.6 | Both default to block ID 180-186 |
| The Aether 1.9-pre / Millénaire 2.7.7 | Both default to block ID 180-186 |
| The Aether 1.9-pre / Millénaire 2.7.8 | Both default to block ID 180-186 |
| The Aether 1.9-pre / MoCobblestone 0.1 | Both default to block ID 200-202 |
| The Aether 1.9-pre / MoMobsOres unversioned | Both default to block ID 200-206 |
| The Aether 1.9-pre / More Ores Mod 2267359 | Both default to block ID 165-169 |
| The Aether 1.9-pre / More Pistons 0.9.6 | Both default to block ID 210-218 |
| The Aether 1.9-pre / More Pistons 0.9.9 | Both default to block ID 210-218 |
| The Aether 1.9-pre / More Pistons 1.0 | Both default to block ID 210-220 |
| The Aether 1.9-pre / More Pistons 1.0-mc1.2.5 | Both default to block ID 210-220 |
| The Aether 1.9-pre / More Stairs and Hidden Lights unversioned | Both default to block ID 217-220 |
| The Aether 1.9-pre / MoreBlocksMod unversioned | Both default to block ID 165-169 |
| The Aether 1.9-pre / MoreOres 2 | Both default to block ID 200-209 |
| The Aether 1.9-pre / MoreThenEnough 0.5 | Both default to block ID 200, 205-206 |
| The Aether 1.9-pre / ObsidianIngots 3.1.5 | Both default to block ID 211-213, 219 |
| The Aether 1.9-pre / Ore Creepers 1.0.1 | Both default to block ID 200-205 |
| The Aether 1.9-pre / Pam's EarthCraft 1.6.5 | Both default to block ID 167, 206-212 |
| The Aether 1.9-pre / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 165-166, 168-170, 189-191, 215-217 |
| The Aether 1.9-pre / Peacefulrecipes 1.4 | Both default to block ID 176 |
| The Aether 1.9-pre / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| The Aether 1.9-pre / Pokemobs 0.6 | Both default to block ID 201-202 |
| The Aether 1.9-pre / Pokemobs 5 | Both default to block ID 200-202 |
| The Aether 1.9-pre / Power Converters 1.3.4 | Both default to block ID 190 |
| The Aether 1.9-pre / Power Converters 1.3.4-mc1.2.5 | Both default to block ID 190 |
| The Aether 1.9-pre / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| The Aether 1.9-pre / Railcraft 5.3.3 | Both default to block ID 202, 204-205, 207-209 |
| The Aether 1.9-pre / Railcraft 5.4.7 | Both default to block ID 202, 204-205, 207-209 |
| The Aether 1.9-pre / Railcraft 5.4.7b | Both default to block ID 202, 204-205, 207-209 |
| The Aether 1.9-pre / Railcraft 6.0.0pre25 | Both default to block ID 202, 204-205, 207-211 |
| The Aether 1.9-pre / Ramsbeckite 1.0 | Both default to block ID 190-192 |
| The Aether 1.9-pre / RanaCraft 11 | Both default to block ID 165 |
| The Aether 1.9-pre / ReverseEgg 1.0.1 | Both default to block ID 210 |
| The Aether 1.9-pre / RingMod 2.0 | Both default to block ID 200 |
| The Aether 1.9-pre / Seeds 1.1 | Both default to block ID 200-202 |
| The Aether 1.9-pre / Shelf r1 | Both default to block ID 180 |
| The Aether 1.9-pre / Shelf r2 | Both default to block ID 180 |
| The Aether 1.9-pre / SimpleGuns 7.0 | Both default to block ID 200-214 |
| The Aether 1.9-pre / Simpleores 2 | Both default to block ID 180-184, 190-194 |
| The Aether 1.9-pre / Special Cakes unversioned | Both default to block ID 200-202 |
| The Aether 1.9-pre / Spooncraft Mod 1.0 | Both default to block ID 179-180 |
| The Aether 1.9-pre / Steve's Carts 1.4.4 | Both default to block ID 168-174 |
| The Aether 1.9-pre / Steve's Carts 1.5.0 | Both default to block ID 168-174 |
| The Aether 1.9-pre / Steve's Carts 1.5.1 | Both default to block ID 168-174 |
| The Aether 1.9-pre / The Eternal Frost Mod 1.2 | Both default to block ID 178-208, 210-219 |
| The Aether 1.9-pre / The Legend of Notch beta1031 | Both default to block ID 205-207 |
| The Aether 1.9-pre / The Spider Queen 5.4 | Both default to block ID 173-176, 178-186, 189 |
| The Aether 1.9-pre / Thirstmod 0.6.3 | Both default to block ID 195-197 |
| The Aether 1.9-pre / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-210 |
| The Aether 1.9-pre / Toomuchtnt 1.1 | Both default to block ID 165-166 |
| The Aether 1.9-pre / Tornadoes 1.0 | Both default to block ID 210 |
| The Aether 1.9-pre / Tornadoes 1.1 | Both default to block ID 210 |
| The Aether 1.9-pre / Transformers 1.3 | Both default to block ID 200-201 |
| The Aether 1.9-pre / TrapCraft 1.03 | Both default to block ID 184-191 |
| The Aether 1.9-pre / Trinia unversioned | Both default to block ID 210-211, 214-215 |
| The Aether 1.9-pre / Tropicraft 3.0.5 | Both default to block ID 210-211, 213-219 |
| The Aether 1.9-pre / UgoCraft unversioned | Both default to block ID 170-171, 175 |
| The Aether 1.9-pre / Undead 0.4 | Both default to block ID 175-177, 179-180 |
| The Aether 1.9-pre / Undead 0.5 | Both default to block ID 175-176, 179-180, 182 |
| The Aether 1.9-pre / Undead 02 | Both default to block ID 175 |
| The Aether 1.9-pre / Undead 03 | Both default to block ID 175-177, 179 |
| The Aether 1.9-pre / Undead 04 | Both default to block ID 175-177, 179-180 |
| The Aether 1.9-pre / UndeadPlus 0.6 | Both default to block ID 175-176, 179-180, 182-184 |
| The Aether 1.9-pre / Useful Storage 1.0 | Both default to block ID 167-170 |
| The Aether 1.9-pre / UsefulChest 1.3.8 | Both default to block ID 201 |
| The Aether 1.9-pre / UsefulCrafts 1.4 | Both default to block ID 185 |
| The Aether 1.9-pre / VariableDispenser 1.0.1 | Both default to block ID 216 |
| The Aether 1.9-pre / VariationTorch 1.0.0 | Both default to block ID 211-215 |
| The Aether 1.9-pre / Weaponizer rv4.1 | Both default to block ID 180-191 |
| The Aether 1.9-pre / Wildcaves 3.0 | Both default to block ID 200 |
| The Aether 1.9-pre / Xtra Food 1.0.5 | Both default to block ID 200-205 |
| The Aether 1.9-pre / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| The Aether 1.9-pre1 / Amethyst 1.0 | Both default to block ID 179, 181 |
| The Aether 1.9-pre1 / BuildCraft-IndustrialCraft Crossover ib-0.08 | Both default to block ID 210-212 |
| The Aether 1.9-pre1 / Better Foods Mod 0.6 | Both default to block ID 182, 202 |
| The Aether 1.9-pre1 / Better Than Wolves 59 | Both default to block ID 209-210, 212-219 |
| The Aether 1.9-pre1 / BrainStone 1.8.2-beta | Both default to block ID 210-215 |
| The Aether 1.9-pre1 / Campcraft 3 | Both default to block ID 170-171, 175, 205-219 |
| The Aether 1.9-pre1 / Candy Land Mod 1.1.01.2.5 | Both default to block ID 200-209 |
| The Aether 1.9-pre1 / CarpenterCraft 13-2409397 | Both default to block ID 165-210, 212-213 |
| The Aether 1.9-pre1 / ChefCraftory pre1.3.4 | Both default to block ID 167-169 |
| The Aether 1.9-pre1 / Coffee 1.2.3 | Both default to block ID 214-217 |
| The Aether 1.9-pre1 / Colouredligths 1.0 | Both default to block ID 210-216 |
| The Aether 1.9-pre1 / Compact Solar Arrays 2.3.2.10 | Both default to block ID 183 |
| The Aether 1.9-pre1 / Compact Solar Arrays 2.3.2.10-mc1.2.5 | Both default to block ID 183 |
| The Aether 1.9-pre1 / ComputerCraft 1.4 | Both default to block ID 207-210 |
| The Aether 1.9-pre1 / ComputerCraft 1.41 | Both default to block ID 207-210 |
| The Aether 1.9-pre1 / ComputerCraft 1.41-mc1.2.5 | Both default to block ID 207-210 |
| The Aether 1.9-pre1 / Confectioner 1.0 | Both contain Minecraft class xt; whichever is installed last wins |
| The Aether 1.9-pre1 / Conveyor 1.1.0 | Both default to block ID 200-202, 205-206 |
| The Aether 1.9-pre1 / Coral Reef 1.2.5-f | Both default to block ID 176-180 |
| The Aether 1.9-pre1 / Coral Reef r2 | Both default to block ID 176-180 |
| The Aether 1.9-pre1 / DarkShadows v2.1 | Both default to block ID 165-168 |
| The Aether 1.9-pre1 / Decoratives Mod 1.4.0 | Both default to block ID 165-172 |
| The Aether 1.9-pre1 / Dexmark 5 | Both default to block ID 198-199 |
| The Aether 1.9-pre1 / Dexmark unversioned | Both default to block ID 198-199 |
| The Aether 1.9-pre1 / Dr O's Modpack 2 | Both default to block ID 207-219 |
| The Aether 1.9-pre1 / Enderbro Updated unversioned | Both default to block ID 200 |
| The Aether 1.9-pre1 / EnergyCraft 0.1 | Both default to block ID 165 |
| The Aether 1.9-pre1 / Equivalent Exchange 2 1.4.3.1 | Both default to block ID 175-179 |
| The Aether 1.9-pre1 / Equivalent Exchange 2 1.4.6.7 | Both default to block ID 175-179 |
| The Aether 1.9-pre1 / Equivalent Exchange 2 5 | Both default to block ID 175-179 |
| The Aether 1.9-pre1 / Explosives 3.4 | Both default to block ID 201-206 |
| The Aether 1.9-pre1 / ExtraBiomesXL 1.18 | Both default to block ID 165-178 |
| The Aether 1.9-pre1 / Forbidden Forest 1.02 | Both default to block ID 210-217, 219 |
| The Aether 1.9-pre1 / Forbidden Forest 1.02 | Both default to item ID 17256-17271, 17279 |
| The Aether 1.9-pre1 / FruitCraftory 1.0.4 | Both default to block ID 170-172 |
| The Aether 1.9-pre1 / GlassCraft 2.95 | Both default to block ID 202-204 |
| The Aether 1.9-pre1 / Glorite 1.1 | Both default to block ID 200-201 |
| The Aether 1.9-pre1 / Goblins Mod 3.8.7 | Both default to block ID 200-212, 214 |
| The Aether 1.9-pre1 / Goblins Mod 3.9.1 | Both default to block ID 201-213 |
| The Aether 1.9-pre1 / GRAVITY SCIENCE 0.4 | Both default to block ID 200-213 |
| The Aether 1.9-pre1 / Grenades Plus 15-2845948 | Both default to block ID 200-201 |
| The Aether 1.9-pre1 / Grim3212's Mods 3212 | Both default to block ID 167, 180-192, 200-219 |
| The Aether 1.9-pre1 / HeadTrophy unversioned | Both default to block ID 165-166 |
| The Aether 1.9-pre1 / Immibis Core 49.1.1 | Both default to block ID 194 |
| The Aether 1.9-pre1 / Immibis Core 49.1.1-mc1.2.5 | Both default to block ID 194 |
| The Aether 1.9-pre1 / Immibis Core 49.2.1 | Both default to block ID 194 |
| The Aether 1.9-pre1 / Immibis Core 49.2.2 | Both default to block ID 194 |
| The Aether 1.9-pre1 / InfusementCraft unversioned | Both default to block ID 180-185 |
| The Aether 1.9-pre1 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 170-203 |
| The Aether 1.9-pre1 / Invasion Mod 0.9.4 | Both default to entity ID 109-113 |
| The Aether 1.9-pre1 / Iron Chests 3.3.1.21 | Both default to block ID 181 |
| The Aether 1.9-pre1 / Iron Chests 3.3.1.22 | Both default to block ID 181 |
| The Aether 1.9-pre1 / Iron Chests 3.4.2.28 | Both default to block ID 181 |
| The Aether 1.9-pre1 / Iron Chests 3.4.2.28-mc1.2.5 | Both default to block ID 181 |
| The Aether 1.9-pre1 / Iron Chests 3.7.2.39 | Both default to block ID 181 |
| The Aether 1.9-pre1 / Iron Chests 3.8.0.40 | Both default to block ID 181 |
| The Aether 1.9-pre1 / Iron Chests 3.8.0.40-mc1.2.5 | Both default to block ID 181 |
| The Aether 1.9-pre1 / Italian Food 2.1.2 | Both default to block ID 217-219 |
| The Aether 1.9-pre1 / Jammy Furniture Mod 3.6 | Both default to block ID 200-219 |
| The Aether 1.9-pre1 / Jammy Furniture Mod 780 | Both default to block ID 200-219 |
| The Aether 1.9-pre1 / Lego Mod 1 | Both default to block ID 200 |
| The Aether 1.9-pre1 / LightMod 1.0 | Both default to block ID 210-216 |
| The Aether 1.9-pre1 / Lightsaber 0.4 | Both default to entity ID 110-111 |
| The Aether 1.9-pre1 / Logistics Pipes 0.4.5.67 | Both default to block ID 201 |
| The Aether 1.9-pre1 / Logistics Pipes 0.5.0.101 | Both default to block ID 201 |
| The Aether 1.9-pre1 / Logistics Pipes 0.5.0.8 | Both default to block ID 201 |
| The Aether 1.9-pre1 / Lost Miner 1.0.2 | Both default to block ID 170, 178 |
| The Aether 1.9-pre1 / MiddleAgesMod 1.2.2 | Both default to block ID 201-212 |
| The Aether 1.9-pre1 / Millénaire 2.5.1 | Both default to block ID 180-186 |
| The Aether 1.9-pre1 / Millénaire 2.5.2 | Both default to block ID 180-186 |
| The Aether 1.9-pre1 / Millénaire 2.5.3 | Both default to block ID 180-186 |
| The Aether 1.9-pre1 / Millénaire 2.5.4 | Both default to block ID 180-186 |
| The Aether 1.9-pre1 / Millénaire 2.5.5 | Both default to block ID 180-186 |
| The Aether 1.9-pre1 / Millénaire 2.5.7 | Both default to block ID 180-186 |
| The Aether 1.9-pre1 / Millénaire 2.5.8 | Both default to block ID 180-186 |
| The Aether 1.9-pre1 / Millénaire 2.5.9 | Both default to block ID 180-186 |
| The Aether 1.9-pre1 / Millénaire 2.6 | Both default to block ID 180-186 |
| The Aether 1.9-pre1 / Millénaire 2.6.1 | Both default to block ID 180-186 |
| The Aether 1.9-pre1 / Millénaire 2.7 | Both default to block ID 180-186 |
| The Aether 1.9-pre1 / Millénaire 2.7.1 | Both default to block ID 180-186 |
| The Aether 1.9-pre1 / Millénaire 2.7.2 | Both default to block ID 180-186 |
| The Aether 1.9-pre1 / Millénaire 2.7.3 | Both default to block ID 180-186 |
| The Aether 1.9-pre1 / Millénaire 2.7.4 | Both default to block ID 180-186 |
| The Aether 1.9-pre1 / Millénaire 2.7.5 | Both default to block ID 180-186 |
| The Aether 1.9-pre1 / Millénaire 2.7.6 | Both default to block ID 180-186 |
| The Aether 1.9-pre1 / Millénaire 2.7.7 | Both default to block ID 180-186 |
| The Aether 1.9-pre1 / Millénaire 2.7.8 | Both default to block ID 180-186 |
| The Aether 1.9-pre1 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class xt, so it goes in after Forge and may undo part of it |
| The Aether 1.9-pre1 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class xt, so it goes in after Forge and may undo part of it |
| The Aether 1.9-pre1 / MoCobblestone 0.1 | Both default to block ID 200-202 |
| The Aether 1.9-pre1 / MoMobsOres unversioned | Both default to block ID 200-206 |
| The Aether 1.9-pre1 / More Ores Mod 2267359 | Both default to block ID 165-169 |
| The Aether 1.9-pre1 / More Pistons 0.9.6 | Both default to block ID 210-218 |
| The Aether 1.9-pre1 / More Pistons 0.9.9 | Both default to block ID 210-218 |
| The Aether 1.9-pre1 / More Pistons 1.0 | Both default to block ID 210-219 |
| The Aether 1.9-pre1 / More Pistons 1.0-mc1.2.5 | Both default to block ID 210-219 |
| The Aether 1.9-pre1 / More Stairs and Hidden Lights unversioned | Both default to block ID 217-219 |
| The Aether 1.9-pre1 / MoreBlocksMod unversioned | Both default to block ID 165-169 |
| The Aether 1.9-pre1 / MoreOres 2 | Both default to block ID 200-209 |
| The Aether 1.9-pre1 / MoreThenEnough 0.5 | Both default to block ID 200, 205-206 |
| The Aether 1.9-pre1 / NiceGUI Latest unversioned | Both contain Minecraft class xt; whichever is installed last wins |
| The Aether 1.9-pre1 / ObsidianIngots 3.1.5 | Both default to block ID 211-213, 219 |
| The Aether 1.9-pre1 / Ore Creepers 1.0.1 | Both default to block ID 200-205 |
| The Aether 1.9-pre1 / Original Main Menu Background Mod unversioned | Both contain Minecraft class xt; whichever is installed last wins |
| The Aether 1.9-pre1 / Pam's EarthCraft 1.6.5 | Both default to block ID 167, 206-212 |
| The Aether 1.9-pre1 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 165-166, 168-170, 189-191, 215-217 |
| The Aether 1.9-pre1 / Peacefulrecipes 1.4 | Both default to block ID 176 |
| The Aether 1.9-pre1 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| The Aether 1.9-pre1 / Pokemobs 0.6 | Both default to block ID 201-202 |
| The Aether 1.9-pre1 / Pokemobs 5 | Both default to block ID 200-202 |
| The Aether 1.9-pre1 / Power Converters 1.3.4 | Both default to block ID 190 |
| The Aether 1.9-pre1 / Power Converters 1.3.4-mc1.2.5 | Both default to block ID 190 |
| The Aether 1.9-pre1 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| The Aether 1.9-pre1 / Railcraft 5.3.3 | Both default to block ID 202, 204-205, 207-209 |
| The Aether 1.9-pre1 / Railcraft 5.4.7 | Both default to block ID 202, 204-205, 207-209 |
| The Aether 1.9-pre1 / Railcraft 5.4.7b | Both default to block ID 202, 204-205, 207-209 |
| The Aether 1.9-pre1 / Railcraft 6.0.0pre25 | Both default to block ID 202, 204-205, 207-211 |
| The Aether 1.9-pre1 / Ramsbeckite 1.0 | Both default to block ID 190-192 |
| The Aether 1.9-pre1 / RanaCraft 11 | Both default to block ID 165 |
| The Aether 1.9-pre1 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| The Aether 1.9-pre1 / RingMod 2.0 | Both default to block ID 200 |
| The Aether 1.9-pre1 / Seeds 1.1 | Both default to block ID 200-202 |
| The Aether 1.9-pre1 / Shelf r1 | Both default to block ID 180 |
| The Aether 1.9-pre1 / Shelf r2 | Both default to block ID 180 |
| The Aether 1.9-pre1 / SimpleGuns 7.0 | Both default to block ID 200-214 |
| The Aether 1.9-pre1 / Simpleores 2 | Both default to block ID 180-184, 190-194 |
| The Aether 1.9-pre1 / Special Cakes unversioned | Both default to block ID 200-202 |
| The Aether 1.9-pre1 / Spooncraft Mod 1.0 | Both default to block ID 179-180 |
| The Aether 1.9-pre1 / Steve's Carts 1.4.4 | Both default to block ID 168-174 |
| The Aether 1.9-pre1 / Steve's Carts 1.5.0 | Both default to block ID 168-174 |
| The Aether 1.9-pre1 / Steve's Carts 1.5.1 | Both default to block ID 168-174 |
| The Aether 1.9-pre1 / The Eternal Frost Mod 1.2 | Both default to block ID 178-208, 210-219 |
| The Aether 1.9-pre1 / The Legend of Notch beta1031 | Both default to block ID 205-207 |
| The Aether 1.9-pre1 / The Spider Queen 5.4 | Both default to block ID 173-176, 178-186, 189 |
| The Aether 1.9-pre1 / Thirstmod 0.6.3 | Both default to block ID 195-197 |
| The Aether 1.9-pre1 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-210 |
| The Aether 1.9-pre1 / Toomuchtnt 1.1 | Both default to block ID 165-166 |
| The Aether 1.9-pre1 / Tornadoes 1.0 | Both default to block ID 210 |
| The Aether 1.9-pre1 / Tornadoes 1.1 | Both default to block ID 210 |
| The Aether 1.9-pre1 / Transformers 1.3 | Both default to block ID 200-201 |
| The Aether 1.9-pre1 / TrapCraft 1.03 | Both default to block ID 184-191 |
| The Aether 1.9-pre1 / Trinia unversioned | Both default to block ID 210-211, 214-215 |
| The Aether 1.9-pre1 / Tropicraft 3.0.5 | Both default to block ID 210-211, 213-219 |
| The Aether 1.9-pre1 / UgoCraft unversioned | Both default to block ID 170-171, 175 |
| The Aether 1.9-pre1 / Undead 0.4 | Both default to block ID 175-177, 179-180 |
| The Aether 1.9-pre1 / Undead 0.5 | Both default to block ID 175-176, 179-180, 182 |
| The Aether 1.9-pre1 / Undead 02 | Both default to block ID 175 |
| The Aether 1.9-pre1 / Undead 03 | Both default to block ID 175-177, 179 |
| The Aether 1.9-pre1 / Undead 04 | Both default to block ID 175-177, 179-180 |
| The Aether 1.9-pre1 / UndeadPlus 0.6 | Both default to block ID 175-176, 179-180, 182-184 |
| The Aether 1.9-pre1 / Useful Storage 1.0 | Both default to block ID 167-170 |
| The Aether 1.9-pre1 / UsefulChest 1.3.8 | Both default to block ID 201 |
| The Aether 1.9-pre1 / UsefulCrafts 1.4 | Both default to block ID 185 |
| The Aether 1.9-pre1 / VariableDispenser 1.0.1 | Both default to block ID 216 |
| The Aether 1.9-pre1 / VariationTorch 1.0.0 | Both default to block ID 211-215 |
| The Aether 1.9-pre1 / Weaponizer rv4.1 | Both default to block ID 180-191 |
| The Aether 1.9-pre1 / Wildcaves 3.0 | Both default to block ID 200 |
| The Aether 1.9-pre1 / Xtra Food 1.0.5 | Both default to block ID 200-205 |
| The Aether 1.9-pre1 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| All my pets unversioned / Dr O's Modpack 2 | Both contain Minecraft class cu; whichever is installed last wins |
| All my pets unversioned / DumbMobs unversioned | Both contain Minecraft class cu, qr, rd, un; whichever is installed last wins |
| All my pets unversioned / GeneticsMod unversioned | Both contain Minecraft class qr, rd, un; whichever is installed last wins |
| All my pets unversioned / GoldGamerModPack 1.2 | Both contain Minecraft class rd; whichever is installed last wins |
| All my pets unversioned / Gulliver 0.8.1 | Both contain Minecraft class cu, qr, rd, un; whichever is installed last wins |
| All my pets unversioned / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class cu, so it goes in after Forge and may undo part of it |
| All my pets unversioned / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class cu, so it goes in after Forge and may undo part of it |
| All my pets unversioned / Mo' Zombies 2.0.2 | Both contain Minecraft class un; whichever is installed last wins |
| All my pets unversioned / Museraes Tweaks unversioned | Both contain Minecraft class cu, qr, rd, un; whichever is installed last wins |
| All my pets unversioned / Mystcraft 0.9.1.02 | Both contain Minecraft class un; whichever is installed last wins |
| All my pets unversioned / UsefulCrafts 1.4 | Both contain Minecraft class qr; whichever is installed last wins |
| All my pets unversioned / World Tweaks 2 | Both contain Minecraft class qr, rd, un; whichever is installed last wins |
| All my pets unversioned / World Tweaks unversioned | Both contain Minecraft class qr, rd, un; whichever is installed last wins |
| Allwillfall 2-2 / Block Physics Mod unversioned | Both default to block ID 4 |
| Allwillfall 2-2 / CraftBukkit r5.0 | Both default to block ID 4 |
| Allwillfall 2-2 / CraftBukkit r5.1 | Both default to block ID 4 |
| Allwillfall 2-2 / CraftBukkit with Forge (MCPC) r4.1 | Both default to block ID 4 |
| Allwillfall 2-2 / Evilminecraft 0.666-b547 | Both default to block ID 4 |
| Amethyst 1.0 / CarpenterCraft 13-2409397 | Both default to block ID 179, 181 |
| Amethyst 1.0 / Coral Reef 1.2.5-f | Both default to block ID 179 |
| Amethyst 1.0 / Coral Reef r2 | Both default to block ID 179 |
| Amethyst 1.0 / Equivalent Exchange 2 1.4.3.1 | Both default to block ID 179 |
| Amethyst 1.0 / Equivalent Exchange 2 1.4.6.7 | Both default to block ID 179 |
| Amethyst 1.0 / Equivalent Exchange 2 5 | Both default to block ID 179 |
| Amethyst 1.0 / Grim3212's Mods 3212 | Both default to block ID 181 |
| Amethyst 1.0 / InfusementCraft unversioned | Both default to block ID 181 |
| Amethyst 1.0 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 179, 181 |
| Amethyst 1.0 / Iron Chests 3.3.1.21 | Both default to block ID 181 |
| Amethyst 1.0 / Iron Chests 3.3.1.22 | Both default to block ID 181 |
| Amethyst 1.0 / Iron Chests 3.4.2.28 | Both default to block ID 181 |
| Amethyst 1.0 / Iron Chests 3.4.2.28-mc1.2.5 | Both default to block ID 181 |
| Amethyst 1.0 / Iron Chests 3.7.2.39 | Both default to block ID 181 |
| Amethyst 1.0 / Iron Chests 3.8.0.40 | Both default to block ID 181 |
| Amethyst 1.0 / Iron Chests 3.8.0.40-mc1.2.5 | Both default to block ID 181 |
| Amethyst 1.0 / Lost Miner 1.0.2 | Both default to item ID 436 |
| Amethyst 1.0 / Millénaire 2.5.1 | Both default to block ID 181 |
| Amethyst 1.0 / Millénaire 2.5.2 | Both default to block ID 181 |
| Amethyst 1.0 / Millénaire 2.5.3 | Both default to block ID 181 |
| Amethyst 1.0 / Millénaire 2.5.4 | Both default to block ID 181 |
| Amethyst 1.0 / Millénaire 2.5.5 | Both default to block ID 181 |
| Amethyst 1.0 / Millénaire 2.5.7 | Both default to block ID 181 |
| Amethyst 1.0 / Millénaire 2.5.8 | Both default to block ID 181 |
| Amethyst 1.0 / Millénaire 2.5.9 | Both default to block ID 181 |
| Amethyst 1.0 / Millénaire 2.6 | Both default to block ID 181 |
| Amethyst 1.0 / Millénaire 2.6.1 | Both default to block ID 181 |
| Amethyst 1.0 / Millénaire 2.7 | Both default to block ID 181 |
| Amethyst 1.0 / Millénaire 2.7.1 | Both default to block ID 181 |
| Amethyst 1.0 / Millénaire 2.7.2 | Both default to block ID 181 |
| Amethyst 1.0 / Millénaire 2.7.3 | Both default to block ID 181 |
| Amethyst 1.0 / Millénaire 2.7.4 | Both default to block ID 181 |
| Amethyst 1.0 / Millénaire 2.7.5 | Both default to block ID 181 |
| Amethyst 1.0 / Millénaire 2.7.6 | Both default to block ID 181 |
| Amethyst 1.0 / Millénaire 2.7.7 | Both default to block ID 181 |
| Amethyst 1.0 / Millénaire 2.7.8 | Both default to block ID 181 |
| Amethyst 1.0 / PlantOres Mod 1.7 | Both default to block ID 181 |
| Amethyst 1.0 / Quidcraft 1.2.5-q | Both default to block ID 181 |
| Amethyst 1.0 / Simpleores 2 | Both default to block ID 181 |
| Amethyst 1.0 / Spooncraft Mod 1.0 | Both default to block ID 179 |
| Amethyst 1.0 / The Eternal Frost Mod 1.2 | Both default to block ID 179, 181 |
| Amethyst 1.0 / The Spider Queen 5.4 | Both default to block ID 179, 181 |
| Amethyst 1.0 / Undead 0.4 | Both default to block ID 179 |
| Amethyst 1.0 / Undead 0.5 | Both default to block ID 179 |
| Amethyst 1.0 / Undead 03 | Both default to block ID 179 |
| Amethyst 1.0 / Undead 04 | Both default to block ID 179 |
| Amethyst 1.0 / UndeadPlus 0.6 | Both default to block ID 179 |
| Amethyst 1.0 / Weaponizer rv4.1 | Both default to block ID 181 |
| Anatoxin unversioned / Doggy Talents 2.2.1 | Both default to item ID 5256 |
| Anatoxin unversioned / Doggy Talents 223 | Both default to item ID 5256 |
| Anatoxin unversioned / Ender Gem unversioned | Both default to item ID 5256 |
| Anatoxin unversioned / Insta House 1.0 | Both default to item ID 5256 |
| Anatoxin unversioned / More Ores Mod 2267359 | Both default to item ID 5256 |
| Anatoxin unversioned / Newbie Items 4.0 | Both default to item ID 5256 |
| Anatoxin unversioned / Project guns 2331396 | Both default to item ID 5256 |
| Anatoxin unversioned / SimpleGuns 7.0 | Both default to item ID 5256 |
| Anatoxin unversioned / Wands Mod unversioned | Both default to item ID 5256 |
| AnimalBikes unversioned / CraftBukkit r5.0 | Both default to item ID 259 |
| AnimalBikes unversioned / CraftBukkit r5.1 | Both default to item ID 259 |
| AnimalBikes unversioned / CraftBukkit with Forge (MCPC) r4.1 | Both default to item ID 259 |
| AnimalBikes unversioned / CraftGuide 1.5.0 | Both default to item ID 259 |
| AnimalBikes unversioned / MoreCreative 2.5 | Both default to item ID 259 |
| Applepietree 1.0 / AstroCraft 1.1 | Both default to block ID 231-232 |
| Applepietree 1.0 / Better Than Wolves 59 | Both default to block ID 231-233 |
| Applepietree 1.0 / Campcraft 3 | Both default to block ID 231-233 |
| Applepietree 1.0 / Castle Defenders 2.4 | Both default to block ID 231-233 |
| Applepietree 1.0 / CastleDefense 2.4 | Both default to block ID 231-233 |
| Applepietree 1.0 / ClientSportsMod 0.7 | Both default to block ID 129 |
| Applepietree 1.0 / Colored Wood Mod 1.2 | Both default to block ID 231-233 |
| Applepietree 1.0 / Fieldviewer unversioned | Both default to block ID 233 |
| Applepietree 1.0 / IceAge Dimension Mod 2.0-by | Both default to block ID 231-233 |
| Applepietree 1.0 / Jammy Furniture Mod 3.6 | Both default to block ID 231-233 |
| Applepietree 1.0 / Jammy Furniture Mod 780 | Both default to block ID 231-232 |
| Applepietree 1.0 / MineFactory Reloaded 1.5.3 | Both default to block ID 129 |
| Applepietree 1.0 / MineFactory Reloaded 1.5.3-mc1.2.5 | Both default to block ID 129 |
| Applepietree 1.0 / More Blocks 1.0.0 | Both default to block ID 129 |
| Applepietree 1.0 / More Stairs and Hidden Lights unversioned | Both default to block ID 231-232 |
| Applepietree 1.0 / Real Life unversioned | Both default to block ID 129 |
| Applepietree 1.0 / SecretRoomsMod 4.0 | Both default to block ID 129 |
| Applepietree 1.0 / SecretRoomsMod 4.0.2 | Both default to block ID 129 |
| Applepietree 1.0 / ServerSportsMod 0.7 | Both default to block ID 129 |
| Applepietree 1.0 / Skyhouse 1.0 | Both default to block ID 129 |
| Applepietree 1.0 / The Eternal Frost Mod 1.2 | Both default to block ID 231-233 |
| Applepietree 1.0 / Tropicraft 3.0.5 | Both default to block ID 231-233 |
| Armor Stand 1.2.5 / Beer 1.2-01 | Both default to block ID 135 |
| Armor Stand 1.2.5 / Plugins for Forestry 1.2d | Both default to block ID 135 |
| Armor Stand 1.2.5 / SDKs Mods 1 | Both default to block ID 135 |
| Armor Stand 1.2.5 / SecretRoomsMod 4.0 | Both default to block ID 135 |
| Armor Stand 1.2.5 / SecretRoomsMod 4.0.2 | Both default to block ID 135 |
| Armor Stand 1.2.5 / The Twilight Forest 1.10.1 | Both default to block ID 135 |
| Armor Stand 1.2.5 / The Twilight Forest 1.8.0 | Both default to block ID 135 |
| Armor Stand 1.2.5 / The Twilight Forest 1.9.0 | Both default to block ID 135 |
| Arrows Mod unversioned / Elemental Arrows unversioned | Both default to item ID 10540-10544, 10552 |
| Arrows Mod unversioned / Gulliver 0.8.1 | Both contain Minecraft class nm; whichever is installed last wins |
| Arrows Mod unversioned / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class mm, so it goes in after Forge and may undo part of it |
| Arrows Mod unversioned / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class mm, so it goes in after Forge and may undo part of it |
| Arrows Mod unversioned / ModLoaderMP 1 | Both contain Minecraft class mm; whichever is installed last wins |
| Arrows Mod unversioned / Mystcraft 0.9.1.02 | Both contain Minecraft class mm; whichever is installed last wins |
| Arrows Mod unversioned / Project guns 2331396 | Both contain Minecraft class nm; whichever is installed last wins |
| AstroCraft 1.1 / Better Than Wolves 59 | Both default to block ID 231-232 |
| AstroCraft 1.1 / Campcraft 3 | Both default to block ID 231-232 |
| AstroCraft 1.1 / Candy Land Mod 1.1.01.2.5 | Both contain Minecraft class ame; whichever is installed last wins |
| AstroCraft 1.1 / Castle Defenders 2.4 | Both default to block ID 231-232 |
| AstroCraft 1.1 / CastleDefense 2.4 | Both default to block ID 231-232 |
| AstroCraft 1.1 / Colored Wood Mod 1.2 | Both default to block ID 231-232 |
| AstroCraft 1.1 / IceAge Dimension Mod 2.0-by | Both default to block ID 231-232 |
| AstroCraft 1.1 / Jammy Furniture Mod 3.6 | Both default to block ID 231-232 |
| AstroCraft 1.1 / Jammy Furniture Mod 780 | Both default to block ID 231-232 |
| AstroCraft 1.1 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class ame, so it goes in after Forge and may undo part of it |
| AstroCraft 1.1 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class ame, so it goes in after Forge and may undo part of it |
| AstroCraft 1.1 / More Stairs and Hidden Lights unversioned | Both default to block ID 231-232 |
| AstroCraft 1.1 / Museraes Tweaks unversioned | Both contain Minecraft class ame; whichever is installed last wins |
| AstroCraft 1.1 / The Eternal Frost Mod 1.2 | Both default to block ID 231-232 |
| AstroCraft 1.1 / Tropicraft 3.0.5 | Both default to block ID 231-232 |
| AtmosMobs 1.1 / ClientSportsMod 0.7 | Both default to item ID 1166, 1171, 1176, 1186-1187 |
| AtmosMobs 1.1 / MoMobsOres unversioned | Both default to item ID 1158-1163, 1165-1167 |
| AtmosMobs 1.1 / More Sweets unversioned | Both default to item ID 1176, 1184 |
| AtmosMobs 1.1 / ServerSportsMod 0.7 | Both default to item ID 1166, 1171, 1176, 1186-1187 |
| AudioMod unversioned / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class sd, so it goes in after Forge and may undo part of it |
| AudioMod unversioned / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class sd, so it goes in after Forge and may undo part of it |
| AudioMod unversioned / Mo' Zombies 2.0.2 | Both contain Minecraft class sd; whichever is installed last wins |
| AudioMod unversioned / Tornadoes 1.0 | Both contain Minecraft class sd; whichever is installed last wins |
| BaroqueBone 1.2.1 / InfiCraft 1.2.5 | Both default to item ID 20261, 20271 |
| BaroqueBone 1.2.1 / InfiTools 3.0 | Both default to item ID 20261, 20271 |
| Basic Components 1.2.6.339 / MiscPeripherals 3.1c | Both default to block ID 1 |
| Battle Towers (AtomicStryker edition) unversioned / Star Wars mod (Alpha) alpha-0.2.21.2.5 | Both default to entity ID 27-28 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / Better Than Wolves 59 | Both default to block ID 210, 212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / BrainStone 1.8.2-beta | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / Campcraft 3 | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / CarpenterCraft 13-2409397 | Both default to block ID 210, 212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / Colouredligths 1.0 | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / ComputerCraft 1.4 | Both default to block ID 210 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / ComputerCraft 1.41 | Both default to block ID 210 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / ComputerCraft 1.41-mc1.2.5 | Both default to block ID 210 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / Dr O's Modpack 2 | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / Forbidden Forest 1.02 | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / Goblins Mod 3.8.7 | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / Goblins Mod 3.9.1 | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / GRAVITY SCIENCE 0.4 | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / Grim3212's Mods 3212 | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / Jammy Furniture Mod 3.6 | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / Jammy Furniture Mod 780 | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / LightMod 1.0 | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / MiddleAgesMod 1.2.2 | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / More Pistons 0.9.6 | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / More Pistons 0.9.9 | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / More Pistons 1.0 | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / More Pistons 1.0-mc1.2.5 | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / ObsidianIngots 3.1.5 | Both default to block ID 211-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / Pam's EarthCraft 1.6.5 | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / Railcraft 6.0.0pre25 | Both default to block ID 210-211 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / SimpleGuns 7.0 | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / The Eternal Frost Mod 1.2 | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / Toms Mods BlockExpansion 1.2 | Both default to block ID 210 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / Tornadoes 1.0 | Both default to block ID 210 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / Tornadoes 1.1 | Both default to block ID 210 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / Trinia unversioned | Both default to block ID 210-211 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / Tropicraft 3.0.5 | Both default to block ID 210-211 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / VariationTorch 1.0.0 | Both default to block ID 211-212 |
| Beer 1.2-01 / Cakeisalie unversioned | Both default to block ID 136 |
| Beer 1.2-01 / Elemental Crystals 0.1 | Both default to block ID 137 |
| Beer 1.2-01 / Gemscraft unversioned | Both default to block ID 140 |
| Beer 1.2-01 / Grim3212's Mods 3212 | Both default to block ID 136 |
| Beer 1.2-01 / LittleBlocksMod 1.12 | Both default to block ID 140 |
| Beer 1.2-01 / Mo Gems unversioned | Both default to block ID 138-140 |
| Beer 1.2-01 / Nether Ores 1.2.1 | Both default to block ID 140 |
| Beer 1.2-01 / Nether Ores 1.2.3 | Both default to block ID 140 |
| Beer 1.2-01 / Plugins for Forestry 1.2d | Both default to block ID 135 |
| Beer 1.2-01 / RedPower 2 2.0p | Both default to block ID 136-140 |
| Beer 1.2-01 / RedPower 2 2.0pr5b2 | Both default to block ID 136-140 |
| Beer 1.2-01 / RedPower 2 r5b2 | Both default to block ID 136-140 |
| Beer 1.2-01 / SDKs Mods 1 | Both default to block ID 135 |
| Beer 1.2-01 / SecretRoomsMod 4.0 | Both default to block ID 135-140 |
| Beer 1.2-01 / SecretRoomsMod 4.0.2 | Both default to block ID 135-140 |
| Beer 1.2-01 / Toomuchtnt 1.1 | Both default to block ID 140 |
| Beer 1.2-01 / The Twilight Forest 1.10.1 | Both default to block ID 135-139 |
| Beer 1.2-01 / The Twilight Forest 1.8.0 | Both default to block ID 135-138 |
| Beer 1.2-01 / The Twilight Forest 1.9.0 | Both default to block ID 135-138 |
| The Better Animations Collection 1 / GrooveMonster rv1.1 | Both contain Minecraft class xg; whichever is installed last wins |
| The Better Animations Collection 1 / Gulliver 0.8.1 | Both contain Minecraft class xg; whichever is installed last wins |
| The Better Animations Collection 1 / ImprovedFirstPersonMod r3 | Both contain Minecraft class xg; whichever is installed last wins |
| The Better Animations Collection 1 / LOTR MOD unversioned | Both contain Minecraft class xg; whichever is installed last wins |
| The Better Animations Collection 1 / ZombieCraft unversioned | Both contain Minecraft class xg; whichever is installed last wins |
| The Better Animations Collection v1 / GrooveMonster rv1.1 | Both contain Minecraft class ahp, mu, nf, sx, sy, te, vb; whichever is installed last wins |
| The Better Animations Collection v1 / Human Villagers 1.5 | Both contain Minecraft class vb; whichever is installed last wins |
| The Better Animations Collection v1 / SquigglyTentacledGhasts unversioned | Both contain Minecraft class acm; whichever is installed last wins |
| Better Dungeons 0.94 / Better Than Wolves 59 | Both default to block ID 241 |
| Better Dungeons 0.94 / Black Diamond 1 | Both default to block ID 241 |
| Better Dungeons 0.94 / Campcraft 3 | Both default to block ID 241 |
| Better Dungeons 0.94 / Grim3212's Mods 3212 | Both default to block ID 241 |
| Better Dungeons 0.94 / IceAge Dimension Mod 2.0-by | Both default to block ID 241 |
| Better Dungeons 0.94 / Jammy Furniture Mod 3.6 | Both default to block ID 241 |
| Better Dungeons 0.94 / Jammy Furniture Mod 780 | Both default to block ID 241 |
| Better Dungeons 0.94 / Pam's EarthCraft 1.6.5 | Both default to block ID 241 |
| Better Dungeons 0.94 / TF2 Teleporter, Dispenser and Sentry 1.2.5a | Both default to block ID 241 |
| Better Dungeons 0.94 / The Eternal Frost Mod 1.2 | Both default to block ID 241 |
| Better Dungeons 0.94 / Tropicraft 3.0.5 | Both default to block ID 241 |
| Better Foods Mod 0.6 / Candy Land Mod 1.1.01.2.5 | Both default to block ID 202 |
| Better Foods Mod 0.6 / CarpenterCraft 13-2409397 | Both default to block ID 182, 202 |
| Better Foods Mod 0.6 / Conveyor 1.1.0 | Both default to block ID 202 |
| Better Foods Mod 0.6 / Doggy Talents 2.2.1 | Both default to item ID 5263 |
| Better Foods Mod 0.6 / Doggy Talents 223 | Both default to item ID 5263 |
| Better Foods Mod 0.6 / Explosives 3.4 | Both default to block ID 202 |
| Better Foods Mod 0.6 / GlassCraft 2.95 | Both default to block ID 202 |
| Better Foods Mod 0.6 / Goblins Mod 3.8.7 | Both default to block ID 202 |
| Better Foods Mod 0.6 / Goblins Mod 3.9.1 | Both default to block ID 202 |
| Better Foods Mod 0.6 / GRAVITY SCIENCE 0.4 | Both default to block ID 202 |
| Better Foods Mod 0.6 / Grim3212's Mods 3212 | Both default to block ID 182, 202 |
| Better Foods Mod 0.6 / InfusementCraft unversioned | Both default to block ID 182 |
| Better Foods Mod 0.6 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 182, 202 |
| Better Foods Mod 0.6 / Jammy Furniture Mod 3.6 | Both default to block ID 202 |
| Better Foods Mod 0.6 / Jammy Furniture Mod 780 | Both default to block ID 202 |
| Better Foods Mod 0.6 / MiddleAgesMod 1.2.2 | Both default to block ID 202 |
| Better Foods Mod 0.6 / Millénaire 2.5.1 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Millénaire 2.5.2 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Millénaire 2.5.3 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Millénaire 2.5.4 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Millénaire 2.5.5 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Millénaire 2.5.7 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Millénaire 2.5.8 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Millénaire 2.5.9 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Millénaire 2.6 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Millénaire 2.6.1 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Millénaire 2.7 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Millénaire 2.7.1 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Millénaire 2.7.2 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Millénaire 2.7.3 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Millénaire 2.7.4 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Millénaire 2.7.5 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Millénaire 2.7.6 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Millénaire 2.7.7 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Millénaire 2.7.8 | Both default to block ID 182 |
| Better Foods Mod 0.6 / MoCobblestone 0.1 | Both default to block ID 202 |
| Better Foods Mod 0.6 / MoMobsOres unversioned | Both default to block ID 202 |
| Better Foods Mod 0.6 / More Ores Mod 2267359 | Both default to item ID 5263 |
| Better Foods Mod 0.6 / MoreOres 2 | Both default to block ID 202 |
| Better Foods Mod 0.6 / Ore Creepers 1.0.1 | Both default to block ID 202 |
| Better Foods Mod 0.6 / Pam's HarvestCraft 5.3.8.2 | Both default to item ID 5263, 5271-5272, 5274, 5277, 5286-5288, 5290, 5296-5299 |
| Better Foods Mod 0.6 / PlantOres Mod 1.7 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Pokemobs 0.6 | Both default to block ID 202 |
| Better Foods Mod 0.6 / Pokemobs 5 | Both default to block ID 202 |
| Better Foods Mod 0.6 / Quidcraft 1.2.5-q | Both default to block ID 182 |
| Better Foods Mod 0.6 / Railcraft 5.3.3 | Both default to block ID 202 |
| Better Foods Mod 0.6 / Railcraft 5.4.7 | Both default to block ID 202 |
| Better Foods Mod 0.6 / Railcraft 5.4.7b | Both default to block ID 202 |
| Better Foods Mod 0.6 / Railcraft 6.0.0pre25 | Both default to block ID 202 |
| Better Foods Mod 0.6 / Seeds 1.1 | Both default to block ID 202 |
| Better Foods Mod 0.6 / SimpleGuns 7.0 | Both default to block ID 202 |
| Better Foods Mod 0.6 / SimpleGuns 7.0 | Both default to item ID 5263, 5271-5272, 5274, 5277, 5286-5288, 5290 |
| Better Foods Mod 0.6 / Simpleores 2 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Special Cakes unversioned | Both default to block ID 202 |
| Better Foods Mod 0.6 / The Eternal Frost Mod 1.2 | Both default to block ID 182, 202 |
| Better Foods Mod 0.6 / The Legend of Notch beta1031 | Both default to item ID 5271 |
| Better Foods Mod 0.6 / The Spider Queen 5.4 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Toms Mods BlockExpansion 1.2 | Both default to block ID 202 |
| Better Foods Mod 0.6 / Undead 0.5 | Both default to block ID 182 |
| Better Foods Mod 0.6 / UndeadPlus 0.6 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Wands Mod unversioned | Both default to item ID 5263 |
| Better Foods Mod 0.6 / Weaponizer rv4.1 | Both default to block ID 182 |
| Better Foods Mod 0.6 / Xtra Food 1.0.5 | Both default to block ID 202 |
| Better Pistons unversioned / Green Stone Wire Mod 0.2.4 | Both contain Minecraft class abc; whichever is installed last wins |
| Better Pistons unversioned / LittleBlocksMod 1.12 | Both contain Minecraft class abc; whichever is installed last wins |
| Better Pistons unversioned / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class abc, so it goes in after Forge and may undo part of it |
| Better Pistons unversioned / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class abc, so it goes in after Forge and may undo part of it |
| Better Pistons unversioned / More Pistons 0.9.6 | Both contain Minecraft class abc; whichever is installed last wins |
| Better Pistons unversioned / More Pistons 0.9.9 | Both contain Minecraft class abc; whichever is installed last wins |
| Better Pistons unversioned / More Pistons 1.0 | Both contain Minecraft class abc; whichever is installed last wins |
| Better Than Wolves 59 / Black Diamond 1 | Both default to block ID 240-241 |
| Better Than Wolves 59 / BlocksPlus 1 | Both default to block ID 242, 248, 250 |
| Better Than Wolves 59 / BlocksPlus 1 | Both default to item ID 498, 500, 502-503, 505 |
| Better Than Wolves 59 / BrainStone 1.8.2-beta | Both default to block ID 210, 212-215 |
| Better Than Wolves 59 / Campcraft 3 | Both default to block ID 209-210, 212-221, 226-227, 231-233, 235-239, 241-242, 244-248, 251-252, 254 |
| Better Than Wolves 59 / Candy Land Mod 1.1.01.2.5 | Both default to block ID 209 |
| Better Than Wolves 59 / CarpenterCraft 13-2409397 | Both default to block ID 209-210, 212-213 |
| Better Than Wolves 59 / Castle Defenders 2.4 | Both default to block ID 231-233, 235-236, 238-239 |
| Better Than Wolves 59 / CastleDefense 2.4 | Both default to block ID 231-233, 235-236, 238-239 |
| Better Than Wolves 59 / Christmas Mod 2 | Both default to block ID 223 |
| Better Than Wolves 59 / Coffee 1.2.3 | Both default to block ID 214-217 |
| Better Than Wolves 59 / Colored Wood Mod 1.2 | Both default to block ID 222-224, 226-227, 231-233, 235-237 |
| Better Than Wolves 59 / Colouredligths 1.0 | Both default to block ID 210, 212-216 |
| Better Than Wolves 59 / ComputerCraft 1.4 | Both default to block ID 209-210 |
| Better Than Wolves 59 / ComputerCraft 1.41 | Both default to block ID 209-210 |
| Better Than Wolves 59 / ComputerCraft 1.41-mc1.2.5 | Both default to block ID 209-210 |
| Better Than Wolves 59 / CraftBukkit r5.0 | Both default to item ID 325-327 |
| Better Than Wolves 59 / CraftBukkit r5.1 | Both default to item ID 325-327 |
| Better Than Wolves 59 / CraftBukkit with Forge (MCPC) r4.1 | Both default to item ID 325-327 |
| Better Than Wolves 59 / Crafting Table II 1 | Both default to block ID 235 |
| Better Than Wolves 59 / CustomNPCs 0.13.3 | Both default to block ID 250-251 |
| Better Than Wolves 59 / Dr O's Modpack 2 | Both default to block ID 209-210, 212-220, 222-223 |
| Better Than Wolves 59 / Dustmod 0.6.1c | Both default to block ID 220-222 |
| Better Than Wolves 59 / Factorization 0.4.0 | Both default to block ID 252, 254 |
| Better Than Wolves 59 / Factorization 0.5.0 | Both default to block ID 252, 254 |
| Better Than Wolves 59 / Factorization unversioned | Both default to block ID 252, 254 |
| Better Than Wolves 59 / Fieldviewer unversioned | Both default to block ID 233 |
| Better Than Wolves 59 / Fire Block unversioned | Both default to block ID 220 |
| Better Than Wolves 59 / Flans Mod 1.4.1 | Both default to block ID 254 |
| Better Than Wolves 59 / Forbidden Forest 1.02 | Both default to block ID 210, 212-217, 219-224, 226-227 |
| Better Than Wolves 59 / Goblins Mod 3.8.7 | Both default to block ID 209-210, 212, 214 |
| Better Than Wolves 59 / Goblins Mod 3.9.1 | Both default to block ID 209-210, 212-213 |
| Better Than Wolves 59 / GRAVITY SCIENCE 0.4 | Both default to block ID 209-210, 212-213 |
| Better Than Wolves 59 / Greg's Lighting 1.3.1 | Both default to block ID 252, 254 |
| Better Than Wolves 59 / Grim3212's Mods 3212 | Both default to block ID 209-210, 212-222, 240-241 |
| Better Than Wolves 59 / Grimoire of Gaia 1.0.8 | Both default to block ID 254 |
| Better Than Wolves 59 / IceAge Dimension Mod 2.0-by | Both default to block ID 227, 231-233, 235-241 |
| Better Than Wolves 59 / InfiBase 1.0.9 | Both default to block ID 252 |
| Better Than Wolves 59 / InfiCraft 1.2.5 | Both default to block ID 252 |
| Better Than Wolves 59 / InfiTools 3.0 | Both default to block ID 252 |
| Better Than Wolves 59 / Italian Food 2.1.2 | Both default to block ID 217-224 |
| Better Than Wolves 59 / Jammy Furniture Mod 3.6 | Both default to block ID 209-210, 212-224, 226-227, 231-233, 235-242, 244-248, 250-252 |
| Better Than Wolves 59 / Jammy Furniture Mod 780 | Both default to block ID 209-210, 212-224, 226-227, 231-232, 240-242, 244-248, 250-251 |
| Better Than Wolves 59 / LightMod 1.0 | Both default to block ID 210, 212-216 |
| Better Than Wolves 59 / Lightsabers 9 | Both default to item ID 492-500, 502-506, 509 |
| Better Than Wolves 59 / LOTR MOD unversioned | Both default to item ID 481 |
| Better Than Wolves 59 / MiddleAgesMod 1.2.2 | Both default to block ID 209-210, 212 |
| Better Than Wolves 59 / MineChem 1 | Both default to item ID 509 |
| Better Than Wolves 59 / MineChem 1.6 | Both default to item ID 509 |
| Better Than Wolves 59 / More Pistons 0.9.6 | Both default to block ID 210, 212-218 |
| Better Than Wolves 59 / More Pistons 0.9.9 | Both default to block ID 210, 212-218 |
| Better Than Wolves 59 / More Pistons 1.0 | Both default to block ID 210, 212-220 |
| Better Than Wolves 59 / More Pistons 1.0-mc1.2.5 | Both default to block ID 210, 212-220 |
| Better Than Wolves 59 / More Stairs and Hidden Lights unversioned | Both default to block ID 217-224, 226-227, 231-232 |
| Better Than Wolves 59 / MoreCreative 2.5 | Both default to item ID 325-326, 512-515, 521-528, 530-532, 537-539, 542-543 |
| Better Than Wolves 59 / MoreOres 2 | Both default to block ID 209 |
| Better Than Wolves 59 / Null Blocks 1.0-alpha | Both default to block ID 245-246 |
| Better Than Wolves 59 / ObsidianIngots 3.1.5 | Both default to block ID 212-213, 219 |
| Better Than Wolves 59 / Pam's EarthCraft 1.6.5 | Both default to block ID 209-210, 212, 240-241 |
| Better Than Wolves 59 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 215-217 |
| Better Than Wolves 59 / Quicksand Mod 2.0 | Both default to block ID 250 |
| Better Than Wolves 59 / Railcraft 5.3.3 | Both default to block ID 209 |
| Better Than Wolves 59 / Railcraft 5.4.7 | Both default to block ID 209 |
| Better Than Wolves 59 / Railcraft 5.4.7b | Both default to block ID 209 |
| Better Than Wolves 59 / Railcraft 6.0.0pre25 | Both default to block ID 209-210 |
| Better Than Wolves 59 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| Better Than Wolves 59 / RopePlus unversioned | Both default to block ID 244 |
| Better Than Wolves 59 / SecretRoomsMod 4.0 | Both default to item ID 500, 502 |
| Better Than Wolves 59 / SecretRoomsMod 4.0.2 | Both default to item ID 500, 502 |
| Better Than Wolves 59 / SimpleGuns 7.0 | Both default to block ID 209-210, 212-214 |
| Better Than Wolves 59 / Solar Apocalypse 3.5 | Both default to block ID 251-252 |
| Better Than Wolves 59 / Star Wars mod (Alpha) alpha-0.2.21.2.5 | Both default to block ID 254 |
| Better Than Wolves 59 / TF2 Teleporter, Dispenser and Sentry 1.2.5a | Both default to block ID 240-241 |
| Better Than Wolves 59 / The Eternal Frost Mod 1.2 | Both default to block ID 210, 212-219, 221-224, 226-227, 231-233, 235-242, 244-248 |
| Better Than Wolves 59 / Toms Mods BlockExpansion 1.2 | Both default to block ID 209-210 |
| Better Than Wolves 59 / Tornadoes 1.0 | Both default to block ID 210 |
| Better Than Wolves 59 / Tornadoes 1.1 | Both default to block ID 210 |
| Better Than Wolves 59 / Trinia unversioned | Both default to block ID 210, 214-215, 252, 254 |
| Better Than Wolves 59 / Tropicraft 3.0.5 | Both default to block ID 210, 213-219, 221-224, 226-227, 231-233, 235-242, 244-248 |
| Better Than Wolves 59 / Vacuum unversioned | Both default to block ID 250 |
| Better Than Wolves 59 / VariableDispenser 1.0.1 | Both default to block ID 216 |
| Better Than Wolves 59 / VariationTorch 1.0.0 | Both default to block ID 212-215 |
| Better Than Wolves 59 / Weaponizer rv4.1 | Both default to item ID 500, 502-506, 509, 512-513 |
| Better Than Wolves 59 / Wildgrass 1.1 | Both default to block ID 251 |
| Better World Generation 102 / Candy Land Mod 1.1.01.2.5 | Both contain Minecraft class abn, alb; whichever is installed last wins |
| Better World Generation 102 / CleanWeather unversioned | Both contain Minecraft class alb; whichever is installed last wins |
| Better World Generation 102 / DimensionAPI 1.5.1 | Both contain Minecraft class alb; whichever is installed last wins |
| Better World Generation 102 / Extra Big Ass Villages unversioned | Both contain Minecraft class an, au; whichever is installed last wins |
| Better World Generation 102 / Flatlands Extension 1.3 | Both contain Minecraft class an; whichever is installed last wins |
| Better World Generation 102 / Generator Ports , 1.1.4 | Both contain Minecraft class vx; whichever is installed last wins |
| Better World Generation 102 / GravityCraft beta3 | Both contain Minecraft class alb, yr; whichever is installed last wins |
| Better World Generation 102 / Gulliver 0.8.1 | Both contain Minecraft class yr; whichever is installed last wins |
| Better World Generation 102 / ID Resolver patch for Forge 3.3.8.152 forge-3.3.8.152 | Both contain Minecraft class yr; whichever is installed last wins |
| Better World Generation 102 / ImprovedFirstPersonMod r3 | Both contain Minecraft class lv; whichever is installed last wins |
| Better World Generation 102 / Large Structures unversioned | Both contain Minecraft class an; whichever is installed last wins |
| Better World Generation 102 / LOTR MOD unversioned | Both contain Minecraft class abn, ql, yr; whichever is installed last wins |
| Better World Generation 102 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class ahy, alb, vx, yr, so it goes in after Forge and may undo part of it |
| Better World Generation 102 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class ahy, alb, vx, yr, so it goes in after Forge and may undo part of it |
| Better World Generation 102 / Mo' Zombies 2.0.2 | Both contain Minecraft class abn, lt, lv, yr; whichever is installed last wins |
| Better World Generation 102 / Risugami's ModLoader unversioned | Both contain Minecraft class ahy, alb, vx; whichever is installed last wins |
| Better World Generation 102 / ModLoaderMP 1 | Both contain Minecraft class tr; whichever is installed last wins |
| Better World Generation 102 / moreFuel 1.2.5 | Both contain Minecraft class tr; whichever is installed last wins |
| Better World Generation 102 / MoreOres 2 | Both contain Minecraft class yr; whichever is installed last wins |
| Better World Generation 102 / Mystcraft 0.8.6b-forge-3.3.7.135 | Both contain Minecraft class alb; whichever is installed last wins |
| Better World Generation 102 / Mystcraft 0.8.6b-other-build | Both contain Minecraft class alb; whichever is installed last wins |
| Better World Generation 102 / Mystcraft 0.9.1.02 | Both contain Minecraft class alb, zl; whichever is installed last wins |
| Better World Generation 102 / OptiFine 1.2.5-hd-c6 | Both contain Minecraft class lv; whichever is installed last wins |
| Better World Generation 102 / OptiFine 6 | Both contain Minecraft class lv; whichever is installed last wins |
| Better World Generation 102 / OptiFine unversioned | Both contain Minecraft class lv; whichever is installed last wins |
| Better World Generation 102 / Pigman Mod unversioned | Both contain Minecraft class abn; whichever is installed last wins |
| Better World Generation 102 / SeasonCraftory 0.8.5 | Both contain Minecraft class abn; whichever is installed last wins |
| Better World Generation 102 / Tall N Deep Mod unversioned | Both contain Minecraft class abn; whichever is installed last wins |
| Better World Generation 102 / TerraFirmaCraft b2-build48g | Both contain Minecraft class abn, alb, vx, wp; whichever is installed last wins |
| Better World Generation 102 / ThrowableSlimeballs unversioned | Both contain Minecraft class yr; whichever is installed last wins |
| Better World Generation 102 / VillageBiomes 1.0 | Both contain Minecraft class an; whichever is installed last wins |
| Better World Generation 102 / WASTELAND MOD unversioned | Both contain Minecraft class abn, ahy, akl, alb, ao, tr, wp; whichever is installed last wins |
| Better World Generation 102 / You Did This To Yourself 2 | Both contain Minecraft class fh; whichever is installed last wins |
| Better World Generation 102 / ZombieCraft unversioned | Both contain Minecraft class yr; whichever is installed last wins |
| Better World Generation 102 / Zombies unversioned | Both contain Minecraft class lt; whichever is installed last wins |
| Better World Generation 102 / Zombires unversioned | Both contain Minecraft class abn; whichever is installed last wins |
| Better World Generation 118b / Minecraft Forge 6.6.2.534-mc1.4.7 | Replaces Forge's copy of Minecraft class aaq, abb, abe, afe, agw, in, yc, yn, yy, zc, zd, so it goes in after Forge and may undo part of it |
| Better World Generation 3-103 / Candy Land Mod 1.1.01.2.5 | Both contain Minecraft class abn, alb, aly; whichever is installed last wins |
| Better World Generation 3-103 / CleanWeather unversioned | Both contain Minecraft class alb; whichever is installed last wins |
| Better World Generation 3-103 / DimensionAPI 1.5.1 | Both contain Minecraft class alb; whichever is installed last wins |
| Better World Generation 3-103 / Extra Big Ass Villages unversioned | Both contain Minecraft class an; whichever is installed last wins |
| Better World Generation 3-103 / Flatlands Extension 1.3 | Both contain Minecraft class aly, an, rs, yg; whichever is installed last wins |
| Better World Generation 3-103 / Generator Ports , 1.1.4 | Both contain Minecraft class vx; whichever is installed last wins |
| Better World Generation 3-103 / GravityCraft beta3 | Both contain Minecraft class alb, aly, xd; whichever is installed last wins |
| Better World Generation 3-103 / Gulliver 0.8.1 | Both contain Minecraft class xd; whichever is installed last wins |
| Better World Generation 3-103 / Large Structures unversioned | Both contain Minecraft class an, rz; whichever is installed last wins |
| Better World Generation 3-103 / LOTR MOD unversioned | Both contain Minecraft class abn, aly, xd, yg; whichever is installed last wins |
| Better World Generation 3-103 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class alb, vx, xd, so it goes in after Forge and may undo part of it |
| Better World Generation 3-103 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class alb, vx, xd, so it goes in after Forge and may undo part of it |
| Better World Generation 3-103 / Mo' Zombies 2.0.2 | Both contain Minecraft class abn; whichever is installed last wins |
| Better World Generation 3-103 / Risugami's ModLoader unversioned | Both contain Minecraft class alb, vx; whichever is installed last wins |
| Better World Generation 3-103 / ModLoaderMP 1 | Both contain Minecraft class zz; whichever is installed last wins |
| Better World Generation 3-103 / Mystcraft 0.8.6b-forge-3.3.7.135 | Both contain Minecraft class alb, xd; whichever is installed last wins |
| Better World Generation 3-103 / Mystcraft 0.8.6b-other-build | Both contain Minecraft class alb, xd; whichever is installed last wins |
| Better World Generation 3-103 / Mystcraft 0.9.1.02 | Both contain Minecraft class alb, xd; whichever is installed last wins |
| Better World Generation 3-103 / Pigman Mod unversioned | Both contain Minecraft class abn; whichever is installed last wins |
| Better World Generation 3-103 / SeasonCraftory 0.8.5 | Both contain Minecraft class abn; whichever is installed last wins |
| Better World Generation 3-103 / Tall N Deep Mod unversioned | Both contain Minecraft class abn; whichever is installed last wins |
| Better World Generation 3-103 / TerraFirmaCraft b2-build48g | Both contain Minecraft class abn, alb, aly, rs, vx, wp; whichever is installed last wins |
| Better World Generation 3-103 / VillageBiomes 1.0 | Both contain Minecraft class an; whichever is installed last wins |
| Better World Generation 3-103 / WASTELAND MOD unversioned | Both contain Minecraft class abn, alb, aly, rs, wp, yg, zz; whichever is installed last wins |
| Better World Generation 3-103 / World Tweaks 2 | Both contain Minecraft class aly; whichever is installed last wins |
| Better World Generation 3-103 / World Tweaks unversioned | Both contain Minecraft class aly; whichever is installed last wins |
| Better World Generation 3-103 / Zombires unversioned | Both contain Minecraft class abn; whichever is installed last wins |
| BetterChests 1.1.0.3 / Flora & Soma 2.1.14-mc1.6.4 | Both default to item ID 12456-12458 |
| BetterFonts 3 / MineColony rc20 | Both contain Minecraft class nl; whichever is installed last wins |
| BetterFonts 3 / OptiFine 1.2.5-hd-c6 | Both contain Minecraft class nl; whichever is installed last wins |
| BetterFonts 3 / OptiFine 6 | Both contain Minecraft class nl; whichever is installed last wins |
| BetterFonts 3 / OptiFine unversioned | Both contain Minecraft class nl; whichever is installed last wins |
| BetterMobs 051.2.5 / DumbMobs unversioned | Both contain Minecraft class ajg, xr; whichever is installed last wins |
| BetterMobs 051.2.5 / GeneticsMod unversioned | Both contain Minecraft class ajg, yd; whichever is installed last wins |
| BetterMobs 051.2.5 / Gulliver 0.8.1 | Both contain Minecraft class ne, yd; whichever is installed last wins |
| BetterMobs 051.2.5 / HarderDays 2.6 | Both contain Minecraft class ajg, xr, yd; whichever is installed last wins |
| BetterMobs 051.2.5 / Hunger Tweaks unversioned | Both contain Minecraft class ne; whichever is installed last wins |
| BetterMobs 051.2.5 / LOTR MOD unversioned | Both contain Minecraft class yd; whichever is installed last wins |
| BetterMobs 051.2.5 / Museraes Tweaks unversioned | Both contain Minecraft class yd; whichever is installed last wins |
| BetterMobs 051.2.5 / RanaCraft 11 | Both contain Minecraft class ajg; whichever is installed last wins |
| BetterMobs 051.2.5 / ZombieCraft unversioned | Both contain Minecraft class ajg, xr, yd; whichever is installed last wins |
| BetterMobs 051.2.5 / Zombires unversioned | Both contain Minecraft class ajg; whichever is installed last wins |
| BetterSMP r1 / GravityCraft beta3 | Both contain Minecraft class adl; whichever is installed last wins |
| BetterSMP r1 / Gulliver 0.8.1 | Both contain Minecraft class adl; whichever is installed last wins |
| BetterSMP r1 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class adl, so it goes in after Forge and may undo part of it |
| BetterSMP r1 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class adl, so it goes in after Forge and may undo part of it |
| BetterSMP r1 / Risugami's ModLoader unversioned | Both contain Minecraft class adl; whichever is installed last wins |
| BetterSMP r1 / ModLoaderMP 1 | Both contain Minecraft class adl; whichever is installed last wins |
| BetterSMP r1 / Smart Moving 9.5 | Both contain Minecraft class adl; whichever is installed last wins |
| BiblioCraft 1.5.5 / ExtraTiC 0.8.4 | Both default to block ID 2290-2291 |
| BiblioWoods 1.1 / EnderNet 0.2.0 | Both default to block ID 2350-2353 |
| BiblioWoods 1.1 / qCraft 1.1 | Both default to block ID 2335, 2338-2340 |
| BiblioWoods 1.3 / ExtraTiC 0.8.4 | Both default to block ID 2301-2312 |
| BiblioWoods 1.3 / qCraft 1.1 | Both default to block ID 2330-2331 |
| BiblioWoods 1.3 / TF2 Teleporter, Dispenser and Sentry 2 | Both default to block ID 2330-2331 |
| Big Reactors 0.3.3a / Magic Bees 2.1.12 | Both default to block ID 1750 |
| Big Reactors 0.3.4a2 / Magic Bees 2.1.12 | Both default to block ID 1750 |
| Biomes O' Plenty 0.4.6 / Traincraft 3.1.13-030 | Both default to block ID 350-361 |
| Biomes O' Plenty 0.5.5 / GregTech 311 | Both default to item ID 21001-21003, 21013, 21060-21079 |
| Biomes O' Plenty 1.2.1.416 / GregTech 408s | Both default to item ID 21003-21010, 21015-21018, 21030-21044 |
| Biomes O' Plenty 1.2.1.416 / kris91268's Light Bridges and Doors 1.7 | Both default to block ID 2000-2001, 2006, 2008-2009 |
| Biomes O' Plenty 1.2.1.416 / QuarryPlus 1.0.3 | Both default to block ID 1970-1979 |
| Biomes O' Plenty 1.2.1.416 / QuarryPlus 1.5.7.6 | Both default to block ID 1970-1979 |
| Biomes O' Plenty 1.2.1.416 / SecretRoomsMod 4.6.2.323 | Both default to block ID 2025-2027, 2034 |
| Biomes O' Plenty 1.2.1.416 / The Lord of the Rings Mod beta-15 | Both default to block ID 1920-1928 |
| Biomes O' Plenty 1.2.1.416 / Underground Biomes 0.4d | Both default to block ID 2000-2001, 2006, 2008-2009, 2013-2018 |
| Biomes O' Plenty 1.2.1.416 / Witchery 0.20.5 | Both default to block ID 1920-1928 |
| Biomes O' Plenty 1.2.1.434 / GregTech 408s | Both default to item ID 21003-21010, 21015-21018, 21030-21044 |
| Biomes O' Plenty 1.2.1.434 / kris91268's Light Bridges and Doors 1.7 | Both default to block ID 2000-2001, 2006, 2008-2009 |
| Biomes O' Plenty 1.2.1.434 / QuarryPlus 1.0.3 | Both default to block ID 1970-1979 |
| Biomes O' Plenty 1.2.1.434 / QuarryPlus 1.5.7.6 | Both default to block ID 1970-1979 |
| Biomes O' Plenty 1.2.1.434 / SecretRoomsMod 4.6.2.323 | Both default to block ID 2025-2027, 2034 |
| Biomes O' Plenty 1.2.1.434 / The Lord of the Rings Mod beta-15 | Both default to block ID 1920-1928 |
| Biomes O' Plenty 1.2.1.434 / Underground Biomes 0.4d | Both default to block ID 2000-2001, 2006, 2008-2009, 2013-2018 |
| Biomes O' Plenty 1.2.1.434 / Witchery 0.20.5 | Both default to block ID 1920-1928 |
| Birds Mod Alpha 0.6 / InfusementCraft unversioned | Both default to item ID 3256-3259, 3261, 3263 |
| Birds Mod Alpha 0.6 / MineChem 1 | Both default to item ID 3256-3259 |
| Birds Mod Alpha 0.6 / MineChem 1.6 | Both default to item ID 3256-3259 |
| Birds Mod Alpha 0.6 / MinecraftExtra unversioned | Both default to item ID 3257 |
| Birds Mod Alpha 0.6 / Pokemobs 0.3.1 | Both default to item ID 3258-3259 |
| Birds Mod Alpha 0.6 / Pokemobs 0.3.2 | Both default to item ID 3258-3259 |
| Birds Mod Alpha 0.6 / Pokemobs 0.6 | Both default to item ID 3256-3258, 3261, 3263-3264 |
| Birds Mod Alpha 0.6 / Pokemobs 5 | Both default to item ID 3258, 3261, 3263-3264 |
| Birds Mod Alpha 0.6 / Triassicraft 6 | Both default to item ID 3256-3259 |
| Black Diamond 1 / Campcraft 3 | Both default to block ID 241 |
| Black Diamond 1 / EnderBLock 0.10 | Both default to item ID 1257 |
| Black Diamond 1 / Glorite 1.1 | Both default to item ID 1256-1261 |
| Black Diamond 1 / GoldGamerModPack 1.2 | Both default to item ID 1258 |
| Black Diamond 1 / Grim3212's Mods 3212 | Both default to block ID 240-241 |
| Black Diamond 1 / Grim3212's Mods 3212 | Both default to item ID 1256-1261, 2255 |
| Black Diamond 1 / IceAge Dimension Mod 2.0-by | Both default to block ID 240-241 |
| Black Diamond 1 / Jammy Furniture Mod 3.6 | Both default to block ID 240-241 |
| Black Diamond 1 / Jammy Furniture Mod 780 | Both default to block ID 240-241 |
| Black Diamond 1 / Pacman v0.1 | Both default to item ID 1257 |
| Black Diamond 1 / Pam's EarthCraft 1.6.5 | Both default to block ID 240-241 |
| Black Diamond 1 / RingMod 2.0 | Both default to item ID 1256-1261 |
| Black Diamond 1 / Spooncraft Mod 1.0 | Both default to item ID 2255 |
| Black Diamond 1 / TF2 Teleporter, Dispenser and Sentry 1.2.5a | Both default to block ID 240-241 |
| Black Diamond 1 / The Eternal Frost Mod 1.2 | Both default to block ID 240-241 |
| Black Diamond 1 / Trinia unversioned | Both default to item ID 1256-1257 |
| Black Diamond 1 / Tropicraft 3.0.5 | Both default to block ID 240-241 |
| Black Diamond 1 / Weaponizer rv4.1 | Both default to item ID 1256-1261 |
| Block Distortion unversioned / GravityCraft beta3 | Both contain Minecraft class adz; whichever is installed last wins |
| Block Distortion unversioned / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class adz, so it goes in after Forge and may undo part of it |
| Block Distortion unversioned / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class adz, so it goes in after Forge and may undo part of it |
| Block Distortion unversioned / OptiFine 1.2.5-hd-c6 | Both contain Minecraft class adz; whichever is installed last wins |
| Block Distortion unversioned / OptiFine 6 | Both contain Minecraft class adz; whichever is installed last wins |
| Block Distortion unversioned / OptiFine unversioned | Both contain Minecraft class adz; whichever is installed last wins |
| Block Outlines unversioned / CleanWeather unversioned | Both contain Minecraft class l; whichever is installed last wins |
| Block Outlines unversioned / Color Outlines 3 | Both contain Minecraft class cd, hu, jy, l, zq; whichever is installed last wins |
| Block Outlines unversioned / GravityCraft beta3 | Both contain Minecraft class l; whichever is installed last wins |
| Block Outlines unversioned / GuiAPI 0.14.3 | Both contain Minecraft class cd; whichever is installed last wins |
| Block Outlines unversioned / GuiAPI 0.14.4 | Both contain Minecraft class cd; whichever is installed last wins |
| Block Outlines unversioned / Gulliver 0.8.1 | Both contain Minecraft class l; whichever is installed last wins |
| Block Outlines unversioned / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class l, so it goes in after Forge and may undo part of it |
| Block Outlines unversioned / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class l, so it goes in after Forge and may undo part of it |
| Block Outlines unversioned / MoAPI 9 | Both contain Minecraft class cd; whichever is installed last wins |
| Block Outlines unversioned / ModLoaderMP 1 | Both contain Minecraft class hu; whichever is installed last wins |
| Block Outlines unversioned / OptiFine 1.2.5-hd-c6 | Both contain Minecraft class hu, jy, l, zq; whichever is installed last wins |
| Block Outlines unversioned / OptiFine 6 | Both contain Minecraft class hu, jy, l, zq; whichever is installed last wins |
| Block Outlines unversioned / OptiFine unversioned | Both contain Minecraft class hu, jy, l, zq; whichever is installed last wins |
| Block Outlines unversioned / robotobloks' Realistic Sky Mod unversioned-1.2.5 | Both contain Minecraft class l; whichever is installed last wins |
| Block Outlines unversioned / Smart Moving 9.5 | Both contain Minecraft class hu; whichever is installed last wins |
| Block Physics Mod unversioned / CraftBukkit r5.0 | Both default to block ID 4, 45, 48 |
| Block Physics Mod unversioned / CraftBukkit r5.1 | Both default to block ID 4, 45, 48 |
| Block Physics Mod unversioned / CraftBukkit with Forge (MCPC) r4.1 | Both default to block ID 4, 45, 48 |
| Block Physics Mod unversioned / Evilminecraft 0.666-b547 | Both default to block ID 4, 48 |
| BlocksPlus 1 / Campcraft 3 | Both default to block ID 242-243, 248 |
| BlocksPlus 1 / CustomNPCs 0.13.3 | Both default to block ID 250 |
| BlocksPlus 1 / Grim3212's Mods 3212 | Both default to item ID 759-760 |
| BlocksPlus 1 / Jammy Furniture Mod 3.6 | Both default to block ID 242-243, 248, 250 |
| BlocksPlus 1 / Jammy Furniture Mod 780 | Both default to block ID 242-243, 248, 250 |
| BlocksPlus 1 / Lightsabers 9 | Both default to item ID 498, 500-503, 505 |
| BlocksPlus 1 / Mo Gems unversioned | Both default to item ID 755, 757-760, 762 |
| BlocksPlus 1 / MoreBows 2 | Both default to item ID 755, 757-758 |
| BlocksPlus 1 / Obsidian++ v7 1.3 | Both default to item ID 755, 757-759 |
| BlocksPlus 1 / Quicksand Mod 2.0 | Both default to block ID 250 |
| BlocksPlus 1 / SecretRoomsMod 4.0 | Both default to item ID 500-502 |
| BlocksPlus 1 / SecretRoomsMod 4.0.2 | Both default to item ID 500-502 |
| BlocksPlus 1 / The Eternal Frost Mod 1.2 | Both default to block ID 242-243, 248 |
| BlocksPlus 1 / Toms Mods BlockExpansion 1.2 | Both default to item ID 757-759 |
| BlocksPlus 1 / Tropicraft 3.0.5 | Both default to block ID 242-243, 248 |
| BlocksPlus 1 / Vacuum unversioned | Both default to block ID 250 |
| BlocksPlus 1 / Weaponizer rv4.1 | Both default to item ID 500-503, 505 |
| BrainStone 1.8.2-beta / Campcraft 3 | Both default to block ID 210-215 |
| BrainStone 1.8.2-beta / CarpenterCraft 13-2409397 | Both default to block ID 210, 212-213 |
| BrainStone 1.8.2-beta / Coffee 1.2.3 | Both default to block ID 214-215 |
| BrainStone 1.8.2-beta / Colouredligths 1.0 | Both default to block ID 210-215 |
| BrainStone 1.8.2-beta / ComputerCraft 1.4 | Both default to block ID 210 |
| BrainStone 1.8.2-beta / ComputerCraft 1.41 | Both default to block ID 210 |
| BrainStone 1.8.2-beta / ComputerCraft 1.41-mc1.2.5 | Both default to block ID 210 |
| BrainStone 1.8.2-beta / Dr O's Modpack 2 | Both default to block ID 210-215 |
| BrainStone 1.8.2-beta / Forbidden Forest 1.02 | Both default to block ID 210-215 |
| BrainStone 1.8.2-beta / Goblins Mod 3.8.7 | Both default to block ID 210-212, 214 |
| BrainStone 1.8.2-beta / Goblins Mod 3.9.1 | Both default to block ID 210-213 |
| BrainStone 1.8.2-beta / GRAVITY SCIENCE 0.4 | Both default to block ID 210-213 |
| BrainStone 1.8.2-beta / Grim3212's Mods 3212 | Both default to block ID 210-215 |
| BrainStone 1.8.2-beta / Jammy Furniture Mod 3.6 | Both default to block ID 210-215 |
| BrainStone 1.8.2-beta / Jammy Furniture Mod 780 | Both default to block ID 210-215 |
| BrainStone 1.8.2-beta / LightMod 1.0 | Both default to block ID 210-215 |
| BrainStone 1.8.2-beta / MiddleAgesMod 1.2.2 | Both default to block ID 210-212 |
| BrainStone 1.8.2-beta / More Pistons 0.9.6 | Both default to block ID 210-215 |
| BrainStone 1.8.2-beta / More Pistons 0.9.9 | Both default to block ID 210-215 |
| BrainStone 1.8.2-beta / More Pistons 1.0 | Both default to block ID 210-215 |
| BrainStone 1.8.2-beta / More Pistons 1.0-mc1.2.5 | Both default to block ID 210-215 |
| BrainStone 1.8.2-beta / ObsidianIngots 3.1.5 | Both default to block ID 211-213 |
| BrainStone 1.8.2-beta / Pam's EarthCraft 1.6.5 | Both default to block ID 210-212 |
| BrainStone 1.8.2-beta / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 215 |
| BrainStone 1.8.2-beta / Railcraft 6.0.0pre25 | Both default to block ID 210-211 |
| BrainStone 1.8.2-beta / ReverseEgg 1.0.1 | Both default to block ID 210 |
| BrainStone 1.8.2-beta / SimpleGuns 7.0 | Both default to block ID 210-214 |
| BrainStone 1.8.2-beta / The Eternal Frost Mod 1.2 | Both default to block ID 210-215 |
| BrainStone 1.8.2-beta / Toms Mods BlockExpansion 1.2 | Both default to block ID 210 |
| BrainStone 1.8.2-beta / Tornadoes 1.0 | Both default to block ID 210 |
| BrainStone 1.8.2-beta / Tornadoes 1.1 | Both default to block ID 210 |
| BrainStone 1.8.2-beta / Trinia unversioned | Both default to block ID 210-211, 214-215 |
| BrainStone 1.8.2-beta / Tropicraft 3.0.5 | Both default to block ID 210-211, 213-215 |
| BrainStone 1.8.2-beta / VariationTorch 1.0.0 | Both default to block ID 211-215 |
| BuildCraft 2.2.14 / DrZhark's Mo' Creatures 3.6.2 | Both default to item ID 4051-4056 |
| BuildCraft 3.1.5 / DrZhark's Mo' Creatures 3.6.2 | Both default to item ID 4051-4056 |
| BuildCraft 3.1.6.102 / DrZhark's Mo' Creatures 3.6.2 | Both default to item ID 4051-4056 |
| BuildCraft 3.1.6.102-mc1.2.5 / DrZhark's Mo' Creatures 3.6.2 | Both default to item ID 4051-4056 |
| BuildCraft 3.1.6.25 / DrZhark's Mo' Creatures 3.6.2 | Both default to item ID 4051-4056 |
| BuildCraft 3.1.6.51 / DrZhark's Mo' Creatures 3.6.2 | Both default to item ID 4051-4056 |
| burn 1.2.5c / Campcraft 3 | Both default to block ID 234 |
| burn 1.2.5c / Castle Defenders 2.4 | Both default to block ID 234 |
| burn 1.2.5c / CastleDefense 2.4 | Both default to block ID 234 |
| burn 1.2.5c / Colored Wood Mod 1.2 | Both default to block ID 234 |
| burn 1.2.5c / IceAge Dimension Mod 2.0-by | Both default to block ID 234 |
| burn 1.2.5c / Jammy Furniture Mod 3.6 | Both default to block ID 234 |
| burn 1.2.5c / The Eternal Frost Mod 1.2 | Both default to block ID 234 |
| burn 1.2.5c / Tropicraft 3.0.5 | Both default to block ID 234 |
| Cakeisalie unversioned / Grim3212's Mods 3212 | Both default to block ID 136 |
| Cakeisalie unversioned / RedPower 2 2.0p | Both default to block ID 136 |
| Cakeisalie unversioned / RedPower 2 2.0pr5b2 | Both default to block ID 136 |
| Cakeisalie unversioned / RedPower 2 r5b2 | Both default to block ID 136 |
| Cakeisalie unversioned / SecretRoomsMod 4.0 | Both default to block ID 136 |
| Cakeisalie unversioned / SecretRoomsMod 4.0.2 | Both default to block ID 136 |
| Cakeisalie unversioned / The Twilight Forest 1.10.1 | Both default to block ID 136 |
| Cakeisalie unversioned / The Twilight Forest 1.8.0 | Both default to block ID 136 |
| Cakeisalie unversioned / The Twilight Forest 1.9.0 | Both default to block ID 136 |
| Campcraft 3 / Candy Land Mod 1.1.01.2.5 | Both default to block ID 205-209 |
| Campcraft 3 / CarpenterCraft 13-2409397 | Both default to block ID 170-171, 175, 205-210, 212-213 |
| Campcraft 3 / Castle Defenders 2.4 | Both default to block ID 230-236, 238-239 |
| Campcraft 3 / CastleDefense 2.4 | Both default to block ID 230-236, 238-239 |
| Campcraft 3 / Coffee 1.2.3 | Both default to block ID 214-217 |
| Campcraft 3 / Colored Wood Mod 1.2 | Both default to block ID 225-228, 230-237 |
| Campcraft 3 / Colouredligths 1.0 | Both default to block ID 210-216 |
| Campcraft 3 / ComputerCraft 1.4 | Both default to block ID 207-210 |
| Campcraft 3 / ComputerCraft 1.41 | Both default to block ID 207-210 |
| Campcraft 3 / ComputerCraft 1.41-mc1.2.5 | Both default to block ID 207-210 |
| Campcraft 3 / Conveyor 1.1.0 | Both default to block ID 205-206 |
| Campcraft 3 / Crafting Table II 1 | Both default to block ID 235 |
| Campcraft 3 / CustomNPCs 0.13.3 | Both default to block ID 251 |
| Campcraft 3 / Decoratives Mod 1.4.0 | Both default to block ID 170-171 |
| Campcraft 3 / Dr O's Modpack 2 | Both default to block ID 207-220 |
| Campcraft 3 / Dustmod 0.6.1c | Both default to block ID 220-221 |
| Campcraft 3 / Equivalent Exchange 2 1.4.3.1 | Both default to block ID 175 |
| Campcraft 3 / Equivalent Exchange 2 1.4.6.7 | Both default to block ID 175 |
| Campcraft 3 / Equivalent Exchange 2 5 | Both default to block ID 175 |
| Campcraft 3 / Explosives 3.4 | Both default to block ID 205-206 |
| Campcraft 3 / ExtraBiomesXL 1.18 | Both default to block ID 170-171, 175 |
| Campcraft 3 / Factorization 0.4.0 | Both default to block ID 252, 254 |
| Campcraft 3 / Factorization 0.5.0 | Both default to block ID 252, 254 |
| Campcraft 3 / Factorization unversioned | Both default to block ID 252, 254 |
| Campcraft 3 / Fieldviewer unversioned | Both default to block ID 233 |
| Campcraft 3 / Fire Block unversioned | Both default to block ID 220 |
| Campcraft 3 / Flans Mod 1.4.1 | Both default to block ID 254 |
| Campcraft 3 / Forbidden Forest 1.02 | Both default to block ID 210-217, 219-221, 225-228, 230 |
| Campcraft 3 / FruitCraftory 1.0.4 | Both default to block ID 170-171 |
| Campcraft 3 / Goblins Mod 3.8.7 | Both default to block ID 205-212, 214 |
| Campcraft 3 / Goblins Mod 3.9.1 | Both default to block ID 205-213 |
| Campcraft 3 / GRAVITY SCIENCE 0.4 | Both default to block ID 205-213 |
| Campcraft 3 / Greg's Lighting 1.3.1 | Both default to block ID 252, 254 |
| Campcraft 3 / Grim3212's Mods 3212 | Both default to block ID 205-221, 241 |
| Campcraft 3 / Grimoire of Gaia 1.0.8 | Both default to block ID 254 |
| Campcraft 3 / IceAge Dimension Mod 2.0-by | Both default to block ID 225, 227-228, 230-239, 241 |
| Campcraft 3 / InfiBase 1.0.9 | Both default to block ID 252 |
| Campcraft 3 / InfiCraft 1.2.5 | Both default to block ID 252 |
| Campcraft 3 / InfiTools 3.0 | Both default to block ID 252 |
| Campcraft 3 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 170-171, 175 |
| Campcraft 3 / Italian Food 2.1.2 | Both default to block ID 217-221 |
| Campcraft 3 / Jammy Furniture Mod 3.6 | Both default to block ID 205-221, 225-228, 230-239, 241-249, 251-252 |
| Campcraft 3 / Jammy Furniture Mod 780 | Both default to block ID 205-221, 225-228, 230-232, 241-249, 251 |
| Campcraft 3 / LightMod 1.0 | Both default to block ID 210-216 |
| Campcraft 3 / Lost Miner 1.0.2 | Both default to block ID 170 |
| Campcraft 3 / MiddleAgesMod 1.2.2 | Both default to block ID 205-212 |
| Campcraft 3 / MoMobsOres unversioned | Both default to block ID 205-206 |
| Campcraft 3 / More Pistons 0.9.6 | Both default to block ID 210-218 |
| Campcraft 3 / More Pistons 0.9.9 | Both default to block ID 210-218 |
| Campcraft 3 / More Pistons 1.0 | Both default to block ID 210-220 |
| Campcraft 3 / More Pistons 1.0-mc1.2.5 | Both default to block ID 210-220 |
| Campcraft 3 / More Stairs and Hidden Lights unversioned | Both default to block ID 217-221, 225-228, 230-232 |
| Campcraft 3 / MoreOres 2 | Both default to block ID 205-209 |
| Campcraft 3 / MoreThenEnough 0.5 | Both default to block ID 205-206 |
| Campcraft 3 / Null Blocks 1.0-alpha | Both default to block ID 245-246 |
| Campcraft 3 / ObsidianIngots 3.1.5 | Both default to block ID 211-213, 219 |
| Campcraft 3 / Ore Creepers 1.0.1 | Both default to block ID 205 |
| Campcraft 3 / Pam's EarthCraft 1.6.5 | Both default to block ID 206-212, 241 |
| Campcraft 3 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 170, 215-217 |
| Campcraft 3 / Railcraft 5.3.3 | Both default to block ID 205, 207-209 |
| Campcraft 3 / Railcraft 5.4.7 | Both default to block ID 205, 207-209 |
| Campcraft 3 / Railcraft 5.4.7b | Both default to block ID 205, 207-209 |
| Campcraft 3 / Railcraft 6.0.0pre25 | Both default to block ID 205, 207-211 |
| Campcraft 3 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| Campcraft 3 / RopePlus unversioned | Both default to block ID 244 |
| Campcraft 3 / SimpleGuns 7.0 | Both default to block ID 205-214 |
| Campcraft 3 / Solar Apocalypse 3.5 | Both default to block ID 251-252 |
| Campcraft 3 / Star Wars mod (Alpha) alpha-0.2.21.2.5 | Both default to block ID 254 |
| Campcraft 3 / Steve's Carts 1.4.4 | Both default to block ID 170-171 |
| Campcraft 3 / Steve's Carts 1.5.0 | Both default to block ID 170-171 |
| Campcraft 3 / Steve's Carts 1.5.1 | Both default to block ID 170-171 |
| Campcraft 3 / TF2 Teleporter, Dispenser and Sentry 1.2.5a | Both default to block ID 241 |
| Campcraft 3 / The Eternal Frost Mod 1.2 | Both default to block ID 205-208, 210-219, 221, 225-228, 230-239, 241-249 |
| Campcraft 3 / The Legend of Notch beta1031 | Both default to block ID 205-207 |
| Campcraft 3 / The Spider Queen 5.4 | Both default to block ID 175 |
| Campcraft 3 / Toms Mods BlockExpansion 1.2 | Both default to block ID 205-210 |
| Campcraft 3 / Tornadoes 1.0 | Both default to block ID 210 |
| Campcraft 3 / Tornadoes 1.1 | Both default to block ID 210 |
| Campcraft 3 / Trinia unversioned | Both default to block ID 210-211, 214-215, 225, 252, 254 |
| Campcraft 3 / Tropicraft 3.0.5 | Both default to block ID 210-211, 213-219, 221, 225-228, 230-239, 241-248 |
| Campcraft 3 / UgoCraft unversioned | Both default to block ID 170-171, 175 |
| Campcraft 3 / Undead 0.4 | Both default to block ID 175 |
| Campcraft 3 / Undead 0.5 | Both default to block ID 175 |
| Campcraft 3 / Undead 02 | Both default to block ID 175 |
| Campcraft 3 / Undead 03 | Both default to block ID 175 |
| Campcraft 3 / Undead 04 | Both default to block ID 175 |
| Campcraft 3 / UndeadPlus 0.6 | Both default to block ID 175 |
| Campcraft 3 / Useful Storage 1.0 | Both default to block ID 170 |
| Campcraft 3 / VariableDispenser 1.0.1 | Both default to block ID 216 |
| Campcraft 3 / VariationTorch 1.0.0 | Both default to block ID 211-215 |
| Campcraft 3 / Wildgrass 1.1 | Both default to block ID 251 |
| Campcraft 3 / Xtra Food 1.0.5 | Both default to block ID 205 |
| Candy Land Mod 1.1.01.2.5 / CarpenterCraft 13-2409397 | Both default to block ID 200-209 |
| Candy Land Mod 1.1.01.2.5 / Checkpoints unversioned | Both contain Minecraft class uy; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / CleanWeather unversioned | Both contain Minecraft class aiy, alb; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / ComputerCraft 1.4 | Both default to block ID 207-209 |
| Candy Land Mod 1.1.01.2.5 / ComputerCraft 1.41 | Both default to block ID 207-209 |
| Candy Land Mod 1.1.01.2.5 / ComputerCraft 1.41-mc1.2.5 | Both default to block ID 207-209 |
| Candy Land Mod 1.1.01.2.5 / Conveyor 1.1.0 | Both default to block ID 200-202, 205-206 |
| Candy Land Mod 1.1.01.2.5 / DimensionAPI 1.5.1 | Both contain Minecraft class aan, ack, aia, aiy, alb, uy; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / Dr O's Modpack 2 | Both default to block ID 207-209 |
| Candy Land Mod 1.1.01.2.5 / Enderbro Updated unversioned | Both default to block ID 200 |
| Candy Land Mod 1.1.01.2.5 / Explosives 3.4 | Both default to block ID 201-206 |
| Candy Land Mod 1.1.01.2.5 / Fire Block unversioned | Both contain Minecraft class os; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / Flatlands Extension 1.3 | Both contain Minecraft class aly; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / FM DebugMod 1 | Both contain Minecraft class aiy; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / GlassCraft 2.95 | Both default to block ID 202-204 |
| Candy Land Mod 1.1.01.2.5 / Glorite 1.1 | Both default to block ID 200-201 |
| Candy Land Mod 1.1.01.2.5 / Goblins Mod 3.8.7 | Both default to block ID 200-209 |
| Candy Land Mod 1.1.01.2.5 / Goblins Mod 3.9.1 | Both default to block ID 201-209 |
| Candy Land Mod 1.1.01.2.5 / GRAVITY SCIENCE 0.4 | Both default to block ID 200-209 |
| Candy Land Mod 1.1.01.2.5 / GravityCraft beta3 | Both contain Minecraft class ack, aia, aiy, alb, aly; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / Grenades Plus 15-2845948 | Both default to block ID 200-201 |
| Candy Land Mod 1.1.01.2.5 / Grim3212's Mods 3212 | Both default to block ID 200-209 |
| Candy Land Mod 1.1.01.2.5 / Gulliver 0.8.1 | Both contain Minecraft class aan; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / HCR Mod unversioned | Both contain Minecraft class uy; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 200-203 |
| Candy Land Mod 1.1.01.2.5 / Jammy Furniture Mod 3.6 | Both default to block ID 200-209 |
| Candy Land Mod 1.1.01.2.5 / Jammy Furniture Mod 780 | Both default to block ID 200-209 |
| Candy Land Mod 1.1.01.2.5 / Lego Mod 1 | Both default to block ID 200 |
| Candy Land Mod 1.1.01.2.5 / Logistics Pipes 0.4.5.67 | Both default to block ID 201 |
| Candy Land Mod 1.1.01.2.5 / Logistics Pipes 0.5.0.101 | Both default to block ID 201 |
| Candy Land Mod 1.1.01.2.5 / Logistics Pipes 0.5.0.8 | Both default to block ID 201 |
| Candy Land Mod 1.1.01.2.5 / LOTR MOD unversioned | Both contain Minecraft class aan, abn, aiy, aly; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / MiddleAgesMod 1.2.2 | Both default to block ID 201-209 |
| Candy Land Mod 1.1.01.2.5 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class ack, aia, aiy, alb, ame, os, so it goes in after Forge and may undo part of it |
| Candy Land Mod 1.1.01.2.5 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class ack, aia, aiy, alb, ame, os, so it goes in after Forge and may undo part of it |
| Candy Land Mod 1.1.01.2.5 / MinecraftExtra unversioned | Both default to item ID 2342 |
| Candy Land Mod 1.1.01.2.5 / Mo' Zombies 2.0.2 | Both contain Minecraft class abn; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / MoCobblestone 0.1 | Both default to block ID 200-202 |
| Candy Land Mod 1.1.01.2.5 / Risugami's ModLoader unversioned | Both contain Minecraft class alb; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / MoMobsOres unversioned | Both default to block ID 200-206 |
| Candy Land Mod 1.1.01.2.5 / More Craft unversioned | Both default to item ID 2356 |
| Candy Land Mod 1.1.01.2.5 / MoreCreative 2.5 | Both contain Minecraft class os; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / MoreOres 2 | Both default to block ID 200-209 |
| Candy Land Mod 1.1.01.2.5 / MoreThenEnough 0.5 | Both default to block ID 200, 205-206 |
| Candy Land Mod 1.1.01.2.5 / MoreThenEnough 0.5 | Both default to item ID 2342 |
| Candy Land Mod 1.1.01.2.5 / Museraes Tweaks unversioned | Both contain Minecraft class ame; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / Mystcraft 0.8.6b-forge-3.3.7.135 | Both contain Minecraft class alb, os; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / Mystcraft 0.8.6b-other-build | Both contain Minecraft class alb, os; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / Mystcraft 0.9.1.02 | Both contain Minecraft class aia, alb, os; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / NiceGUI Latest unversioned | Both contain Minecraft class uy; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / Ore Creepers 1.0.1 | Both default to block ID 200-205 |
| Candy Land Mod 1.1.01.2.5 / Pam's EarthCraft 1.6.5 | Both default to block ID 206-209 |
| Candy Land Mod 1.1.01.2.5 / Pigman Mod unversioned | Both contain Minecraft class abn, os; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / Pokemobs 0.6 | Both default to block ID 201-202 |
| Candy Land Mod 1.1.01.2.5 / Pokemobs 5 | Both default to block ID 200-202 |
| Candy Land Mod 1.1.01.2.5 / Railcraft 5.3.3 | Both default to block ID 202, 204-205, 207-209 |
| Candy Land Mod 1.1.01.2.5 / Railcraft 5.4.7 | Both default to block ID 202, 204-205, 207-209 |
| Candy Land Mod 1.1.01.2.5 / Railcraft 5.4.7b | Both default to block ID 202, 204-205, 207-209 |
| Candy Land Mod 1.1.01.2.5 / Railcraft 6.0.0pre25 | Both default to block ID 202, 204-205, 207-209 |
| Candy Land Mod 1.1.01.2.5 / Rei's Minimap 3.0-04 | Both contain Minecraft class aiy; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / Rei's Minimap 3.2-04 | Both contain Minecraft class aiy; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / Rei's Minimap 3.2-05 | Both contain Minecraft class aiy; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / RingMod 2.0 | Both default to block ID 200 |
| Candy Land Mod 1.1.01.2.5 / SeasonCraftory 0.8.5 | Both contain Minecraft class abn; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / Seeds 1.1 | Both default to block ID 200-202 |
| Candy Land Mod 1.1.01.2.5 / SimpleGuns 7.0 | Both default to block ID 200-209 |
| Candy Land Mod 1.1.01.2.5 / Special Cakes unversioned | Both default to block ID 200-202 |
| Candy Land Mod 1.1.01.2.5 / Tall N Deep Mod unversioned | Both contain Minecraft class abn; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / TerraFirmaCraft b2-build48g | Both contain Minecraft class abn, alb, aly; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / The Eternal Frost Mod 1.2 | Both default to block ID 200-208 |
| Candy Land Mod 1.1.01.2.5 / The Legend of Notch beta1031 | Both default to block ID 205-207 |
| Candy Land Mod 1.1.01.2.5 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-209 |
| Candy Land Mod 1.1.01.2.5 / Transformers 1.3 | Both default to block ID 200-201 |
| Candy Land Mod 1.1.01.2.5 / UsefulChest 1.3.8 | Both default to block ID 201 |
| Candy Land Mod 1.1.01.2.5 / UsefulPlus unversioned | Both contain Minecraft class aiy; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / VillageInfo unversioned | Both contain Minecraft class aiy; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / WASTELAND MOD unversioned | Both contain Minecraft class abn, alb, aly; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / Wildcaves 3.0 | Both default to block ID 200 |
| Candy Land Mod 1.1.01.2.5 / WMLLStable 21125 | Both contain Minecraft class aiy; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / World Downloader Mod by Nairol unversioned | Both contain Minecraft class ack; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / World Tweaks 2 | Both contain Minecraft class aly; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / World Tweaks unversioned | Both contain Minecraft class aly; whichever is installed last wins |
| Candy Land Mod 1.1.01.2.5 / Xtra Food 1.0.5 | Both default to block ID 200-205 |
| Candy Land Mod 1.1.01.2.5 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| Candy Land Mod 1.1.01.2.5 / Zombires unversioned | Both contain Minecraft class abn; whichever is installed last wins |
| Captain America Mod 1.0 / ClientSportsMod 0.7 | Both default to block ID 130 |
| Captain America Mod 1.0 / FallingWool 3.3 | Both default to block ID 130 |
| Captain America Mod 1.0 / InfiCraft 1.2.5 | Both default to block ID 130 |
| Captain America Mod 1.0 / LavaLamp Mod unversioned | Both default to block ID 132 |
| Captain America Mod 1.0 / Lightsensor unversioned | Both default to block ID 131 |
| Captain America Mod 1.0 / MineFactory Reloaded 1.5.3 | Both default to block ID 130-132 |
| Captain America Mod 1.0 / MineFactory Reloaded 1.5.3-mc1.2.5 | Both default to block ID 130-132 |
| Captain America Mod 1.0 / Ore Processing Prototype 1.0.6 | Both default to block ID 130 |
| Captain America Mod 1.0 / Real Life unversioned | Both default to block ID 130-132 |
| Captain America Mod 1.0 / SDKs Mods 1 | Both default to block ID 130-133 |
| Captain America Mod 1.0 / SecretRoomsMod 4.0 | Both default to block ID 130-133 |
| Captain America Mod 1.0 / SecretRoomsMod 4.0.2 | Both default to block ID 130-133 |
| Captain America Mod 1.0 / ServerSportsMod 0.7 | Both default to block ID 130 |
| Captain America Mod 1.0 / Shelf unversioned | Both default to block ID 132 |
| Captain America Mod 1.0 / TheFLabsGel 3.1 | Both default to block ID 131-132 |
| Captain America Mod 1.0 / The Twilight Forest 1.10.1 | Both default to block ID 130, 132-133 |
| Captain America Mod 1.0 / The Twilight Forest 1.8.0 | Both default to block ID 130-133 |
| Captain America Mod 1.0 / The Twilight Forest 1.9.0 | Both default to block ID 130-133 |
| Captain America Mod 10 / ClientSportsMod 0.7 | Both default to block ID 130 |
| Captain America Mod 10 / FallingWool 3.3 | Both default to block ID 130 |
| Captain America Mod 10 / InfiCraft 1.2.5 | Both default to block ID 130 |
| Captain America Mod 10 / LavaLamp Mod unversioned | Both default to block ID 132 |
| Captain America Mod 10 / Lightsensor unversioned | Both default to block ID 131 |
| Captain America Mod 10 / MineFactory Reloaded 1.5.3 | Both default to block ID 130-132 |
| Captain America Mod 10 / MineFactory Reloaded 1.5.3-mc1.2.5 | Both default to block ID 130-132 |
| Captain America Mod 10 / Ore Processing Prototype 1.0.6 | Both default to block ID 130 |
| Captain America Mod 10 / Real Life unversioned | Both default to block ID 130-132 |
| Captain America Mod 10 / SDKs Mods 1 | Both default to block ID 130-133 |
| Captain America Mod 10 / SecretRoomsMod 4.0 | Both default to block ID 130-133 |
| Captain America Mod 10 / SecretRoomsMod 4.0.2 | Both default to block ID 130-133 |
| Captain America Mod 10 / ServerSportsMod 0.7 | Both default to block ID 130 |
| Captain America Mod 10 / Shelf unversioned | Both default to block ID 132 |
| Captain America Mod 10 / TheFLabsGel 3.1 | Both default to block ID 131-132 |
| Captain America Mod 10 / The Twilight Forest 1.10.1 | Both default to block ID 130, 132-133 |
| Captain America Mod 10 / The Twilight Forest 1.8.0 | Both default to block ID 130-133 |
| Captain America Mod 10 / The Twilight Forest 1.9.0 | Both default to block ID 130-133 |
| CarpenterCraft 13-2409397 / ChefCraftory pre1.3.4 | Both default to block ID 167-169 |
| CarpenterCraft 13-2409397 / Colored Screens unversioned | Both default to block ID 152-153 |
| CarpenterCraft 13-2409397 / Colors unversioned | Both default to block ID 160-164 |
| CarpenterCraft 13-2409397 / Colouredligths 1.0 | Both default to block ID 210, 212-213 |
| CarpenterCraft 13-2409397 / Compact Solar Arrays 2.3.2.10 | Both default to block ID 183 |
| CarpenterCraft 13-2409397 / Compact Solar Arrays 2.3.2.10-mc1.2.5 | Both default to block ID 183 |
| CarpenterCraft 13-2409397 / ComputerCraft 1.4 | Both default to block ID 207-210 |
| CarpenterCraft 13-2409397 / ComputerCraft 1.41 | Both default to block ID 207-210 |
| CarpenterCraft 13-2409397 / ComputerCraft 1.41-mc1.2.5 | Both default to block ID 207-210 |
| CarpenterCraft 13-2409397 / Conveyor 1.1.0 | Both default to block ID 200-202, 205-206 |
| CarpenterCraft 13-2409397 / Coral Reef 1.2.5-f | Both default to block ID 176-180 |
| CarpenterCraft 13-2409397 / Coral Reef r2 | Both default to block ID 176-180 |
| CarpenterCraft 13-2409397 / CraftBots Mod 1.0 | Both default to item ID 6257 |
| CarpenterCraft 13-2409397 / DarkShadows v2.1 | Both default to block ID 152-156, 160-168 |
| CarpenterCraft 13-2409397 / Decoratives Mod 1.4.0 | Both default to block ID 160-172 |
| CarpenterCraft 13-2409397 / Dexmark 5 | Both default to block ID 198-199 |
| CarpenterCraft 13-2409397 / Dexmark unversioned | Both default to block ID 198-199 |
| CarpenterCraft 13-2409397 / Dr O's Modpack 2 | Both default to block ID 207-210, 212-213 |
| CarpenterCraft 13-2409397 / Dustmod 0.6.1c | Both default to block ID 150 |
| CarpenterCraft 13-2409397 / Empire unversioned | Both default to block ID 160 |
| CarpenterCraft 13-2409397 / EnderBLock 0.10 | Both default to block ID 151 |
| CarpenterCraft 13-2409397 / Enderbro Updated unversioned | Both default to block ID 200 |
| CarpenterCraft 13-2409397 / EnergyCraft 0.1 | Both default to block ID 165 |
| CarpenterCraft 13-2409397 / Equivalent Exchange 2 1.4.3.1 | Both default to block ID 175-179 |
| CarpenterCraft 13-2409397 / Equivalent Exchange 2 1.4.6.7 | Both default to block ID 175-179 |
| CarpenterCraft 13-2409397 / Equivalent Exchange 2 5 | Both default to block ID 175-179 |
| CarpenterCraft 13-2409397 / Evilminecraft 0.666-b547 | Both default to item ID 6256 |
| CarpenterCraft 13-2409397 / Explosives 3.4 | Both default to block ID 201-206 |
| CarpenterCraft 13-2409397 / ExtraBiomesXL 1.18 | Both default to block ID 150-178 |
| CarpenterCraft 13-2409397 / FishCraftory 2.0.1 | Both default to block ID 150 |
| CarpenterCraft 13-2409397 / Fishing Block unversioned | Both default to block ID 160 |
| CarpenterCraft 13-2409397 / Fishing Block v3 | Both default to block ID 160 |
| CarpenterCraft 13-2409397 / Forbidden Forest 1.02 | Both default to block ID 210, 212-213 |
| CarpenterCraft 13-2409397 / FruitCraftory 1.0.4 | Both default to block ID 170-172 |
| CarpenterCraft 13-2409397 / Gemscraft unversioned | Both default to block ID 149 |
| CarpenterCraft 13-2409397 / Glacier Ice 3.0 | Both default to block ID 160 |
| CarpenterCraft 13-2409397 / GlassCraft 2.95 | Both default to block ID 202-204 |
| CarpenterCraft 13-2409397 / Glorite 1.1 | Both default to block ID 200-201 |
| CarpenterCraft 13-2409397 / Goblins Mod 3.8.7 | Both default to block ID 200-210, 212 |
| CarpenterCraft 13-2409397 / Goblins Mod 3.9.1 | Both default to block ID 201-210, 212-213 |
| CarpenterCraft 13-2409397 / Goblins Mod 3.9.1 | Both default to item ID 405-410 |
| CarpenterCraft 13-2409397 / GRAVITY SCIENCE 0.4 | Both default to block ID 200-210, 212-213 |
| CarpenterCraft 13-2409397 / Grenades Plus 15-2845948 | Both default to block ID 200-201 |
| CarpenterCraft 13-2409397 / Grim3212's Mods 3212 | Both default to block ID 167, 180-192, 200-210, 212-213 |
| CarpenterCraft 13-2409397 / HappyCampers 2.7 | Both default to block ID 159-161, 163 |
| CarpenterCraft 13-2409397 / HeadTrophy unversioned | Both default to block ID 150-166 |
| CarpenterCraft 13-2409397 / Immibis Core 49.1.1 | Both default to block ID 194 |
| CarpenterCraft 13-2409397 / Immibis Core 49.1.1-mc1.2.5 | Both default to block ID 194 |
| CarpenterCraft 13-2409397 / Immibis Core 49.2.1 | Both default to block ID 194 |
| CarpenterCraft 13-2409397 / Immibis Core 49.2.2 | Both default to block ID 194 |
| CarpenterCraft 13-2409397 / InfusementCraft unversioned | Both default to block ID 180-185 |
| CarpenterCraft 13-2409397 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 170-203 |
| CarpenterCraft 13-2409397 / Iron Chests 3.3.1.21 | Both default to block ID 181 |
| CarpenterCraft 13-2409397 / Iron Chests 3.3.1.22 | Both default to block ID 181 |
| CarpenterCraft 13-2409397 / Iron Chests 3.4.2.28 | Both default to block ID 181 |
| CarpenterCraft 13-2409397 / Iron Chests 3.4.2.28-mc1.2.5 | Both default to block ID 181 |
| CarpenterCraft 13-2409397 / Iron Chests 3.7.2.39 | Both default to block ID 181 |
| CarpenterCraft 13-2409397 / Iron Chests 3.8.0.40 | Both default to block ID 181 |
| CarpenterCraft 13-2409397 / Iron Chests 3.8.0.40-mc1.2.5 | Both default to block ID 181 |
| CarpenterCraft 13-2409397 / Jammy Furniture Mod 3.6 | Both default to block ID 200-210, 212-213 |
| CarpenterCraft 13-2409397 / Jammy Furniture Mod 780 | Both default to block ID 200-210, 212-213 |
| CarpenterCraft 13-2409397 / Lego Mod 1 | Both default to block ID 200 |
| CarpenterCraft 13-2409397 / LightMod 1.0 | Both default to block ID 210, 212-213 |
| CarpenterCraft 13-2409397 / Lightsaber 0.4 | Both default to block ID 150 |
| CarpenterCraft 13-2409397 / Logistics Pipes 0.4.5.67 | Both default to block ID 201 |
| CarpenterCraft 13-2409397 / Logistics Pipes 0.5.0.101 | Both default to block ID 201 |
| CarpenterCraft 13-2409397 / Logistics Pipes 0.5.0.8 | Both default to block ID 201 |
| CarpenterCraft 13-2409397 / Lost Miner 1.0.2 | Both default to block ID 170, 178 |
| CarpenterCraft 13-2409397 / Magma New 11 | Both default to block ID 160 |
| CarpenterCraft 13-2409397 / Magma New 11 | Both default to item ID 407 |
| CarpenterCraft 13-2409397 / MiddleAgesMod 1.2.2 | Both default to block ID 201-210, 212 |
| CarpenterCraft 13-2409397 / Millénaire 2.5.1 | Both default to block ID 180-186 |
| CarpenterCraft 13-2409397 / Millénaire 2.5.2 | Both default to block ID 180-186 |
| CarpenterCraft 13-2409397 / Millénaire 2.5.3 | Both default to block ID 180-186 |
| CarpenterCraft 13-2409397 / Millénaire 2.5.4 | Both default to block ID 180-186 |
| CarpenterCraft 13-2409397 / Millénaire 2.5.5 | Both default to block ID 180-186 |
| CarpenterCraft 13-2409397 / Millénaire 2.5.7 | Both default to block ID 180-186 |
| CarpenterCraft 13-2409397 / Millénaire 2.5.8 | Both default to block ID 180-186 |
| CarpenterCraft 13-2409397 / Millénaire 2.5.9 | Both default to block ID 180-186 |
| CarpenterCraft 13-2409397 / Millénaire 2.6 | Both default to block ID 180-186 |
| CarpenterCraft 13-2409397 / Millénaire 2.6.1 | Both default to block ID 180-186 |
| CarpenterCraft 13-2409397 / Millénaire 2.7 | Both default to block ID 180-186 |
| CarpenterCraft 13-2409397 / Millénaire 2.7.1 | Both default to block ID 180-186 |
| CarpenterCraft 13-2409397 / Millénaire 2.7.2 | Both default to block ID 180-186 |
| CarpenterCraft 13-2409397 / Millénaire 2.7.3 | Both default to block ID 180-186 |
| CarpenterCraft 13-2409397 / Millénaire 2.7.4 | Both default to block ID 180-186 |
| CarpenterCraft 13-2409397 / Millénaire 2.7.5 | Both default to block ID 180-186 |
| CarpenterCraft 13-2409397 / Millénaire 2.7.6 | Both default to block ID 180-186 |
| CarpenterCraft 13-2409397 / Millénaire 2.7.7 | Both default to block ID 180-186 |
| CarpenterCraft 13-2409397 / Millénaire 2.7.8 | Both default to block ID 180-186 |
| CarpenterCraft 13-2409397 / MinecraftExtra unversioned | Both default to block ID 160 |
| CarpenterCraft 13-2409397 / Mo Gems unversioned | Both default to block ID 149 |
| CarpenterCraft 13-2409397 / MoCobblestone 0.1 | Both default to block ID 200-202 |
| CarpenterCraft 13-2409397 / MoMobsOres unversioned | Both default to block ID 200-206 |
| CarpenterCraft 13-2409397 / More Ores Mod 2267359 | Both default to block ID 161-169 |
| CarpenterCraft 13-2409397 / More Pistons 0.9.6 | Both default to block ID 210, 212-213 |
| CarpenterCraft 13-2409397 / More Pistons 0.9.9 | Both default to block ID 210, 212-213 |
| CarpenterCraft 13-2409397 / More Pistons 1.0 | Both default to block ID 210, 212-213 |
| CarpenterCraft 13-2409397 / More Pistons 1.0-mc1.2.5 | Both default to block ID 210, 212-213 |
| CarpenterCraft 13-2409397 / MoreBlocksMod unversioned | Both default to block ID 159-169 |
| CarpenterCraft 13-2409397 / MoreOres 2 | Both default to block ID 200-209 |
| CarpenterCraft 13-2409397 / MoreThenEnough 0.5 | Both default to block ID 200, 205-206 |
| CarpenterCraft 13-2409397 / Obsidian items unversioned | Both default to block ID 151 |
| CarpenterCraft 13-2409397 / ObsidianIngots 3.1.5 | Both default to block ID 212-213 |
| CarpenterCraft 13-2409397 / Ore Creepers 1.0.1 | Both default to block ID 200-205 |
| CarpenterCraft 13-2409397 / Pam's EarthCraft 1.6.5 | Both default to block ID 167, 206-210, 212 |
| CarpenterCraft 13-2409397 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 165-166, 168-170, 189-191 |
| CarpenterCraft 13-2409397 / Pam's HarvestCraft 5.3.8.2 | Both default to item ID 6256-6257 |
| CarpenterCraft 13-2409397 / Particleman 1.4 | Both default to block ID 160 |
| CarpenterCraft 13-2409397 / Peacefulrecipes 1.4 | Both default to block ID 176 |
| CarpenterCraft 13-2409397 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| CarpenterCraft 13-2409397 / Pokemobs 0.6 | Both default to block ID 201-202 |
| CarpenterCraft 13-2409397 / Pokemobs 5 | Both default to block ID 200-202 |
| CarpenterCraft 13-2409397 / Power Converters 1.3.4 | Both default to block ID 190 |
| CarpenterCraft 13-2409397 / Power Converters 1.3.4-mc1.2.5 | Both default to block ID 190 |
| CarpenterCraft 13-2409397 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| CarpenterCraft 13-2409397 / Railcraft 5.3.3 | Both default to block ID 202, 204-205, 207-209 |
| CarpenterCraft 13-2409397 / Railcraft 5.4.7 | Both default to block ID 202, 204-205, 207-209 |
| CarpenterCraft 13-2409397 / Railcraft 5.4.7b | Both default to block ID 202, 204-205, 207-209 |
| CarpenterCraft 13-2409397 / Railcraft 6.0.0pre25 | Both default to block ID 202, 204-205, 207-210 |
| CarpenterCraft 13-2409397 / Rainbow Items unversioned | Both default to block ID 151 |
| CarpenterCraft 13-2409397 / Ramsbeckite 1.0 | Both default to block ID 190-192 |
| CarpenterCraft 13-2409397 / RanaCraft 11 | Both default to block ID 165 |
| CarpenterCraft 13-2409397 / RedPower 2 2.0p | Both default to block ID 149-152, 155 |
| CarpenterCraft 13-2409397 / RedPower 2 2.0pr5b2 | Both default to block ID 149-152, 155 |
| CarpenterCraft 13-2409397 / RedPower 2 r5b2 | Both default to block ID 149-152, 155 |
| CarpenterCraft 13-2409397 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| CarpenterCraft 13-2409397 / RingMod 2.0 | Both default to block ID 200 |
| CarpenterCraft 13-2409397 / RunningPad unversioned | Both default to block ID 160 |
| CarpenterCraft 13-2409397 / SeasonCraftory 0.8.5 | Both default to block ID 164 |
| CarpenterCraft 13-2409397 / Seeds 1.1 | Both default to block ID 200-202 |
| CarpenterCraft 13-2409397 / Shelf r1 | Both default to block ID 180 |
| CarpenterCraft 13-2409397 / Shelf r2 | Both default to block ID 180 |
| CarpenterCraft 13-2409397 / SimpleGuns 7.0 | Both default to block ID 200-210, 212-213 |
| CarpenterCraft 13-2409397 / Simpleores 2 | Both default to block ID 180-184, 190-194 |
| CarpenterCraft 13-2409397 / Special Cakes unversioned | Both default to block ID 200-202 |
| CarpenterCraft 13-2409397 / Spooncraft Mod 1.0 | Both default to block ID 179-180 |
| CarpenterCraft 13-2409397 / SpringCoins 1.0.0 | Both default to block ID 155 |
| CarpenterCraft 13-2409397 / Steve's Carts 1.4.4 | Both default to block ID 168-174 |
| CarpenterCraft 13-2409397 / Steve's Carts 1.5.0 | Both default to block ID 168-174 |
| CarpenterCraft 13-2409397 / Steve's Carts 1.5.1 | Both default to block ID 168-174 |
| CarpenterCraft 13-2409397 / The Eternal Frost Mod 1.2 | Both default to block ID 178-208, 210, 212-213 |
| CarpenterCraft 13-2409397 / The Legend of Notch beta1031 | Both default to block ID 205-207 |
| CarpenterCraft 13-2409397 / The Legend of Notch beta1031 | Both default to item ID 6256-6257 |
| CarpenterCraft 13-2409397 / The Spider Queen 5.4 | Both default to block ID 173-176, 178-186, 189 |
| CarpenterCraft 13-2409397 / Thirstmod 0.6.3 | Both default to block ID 195-197 |
| CarpenterCraft 13-2409397 / Thirstmod 0.6.3 | Both default to item ID 405-410 |
| CarpenterCraft 13-2409397 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-210 |
| CarpenterCraft 13-2409397 / Toomuchtnt 1.1 | Both default to block ID 149-166 |
| CarpenterCraft 13-2409397 / Tornadoes 1.0 | Both default to block ID 210 |
| CarpenterCraft 13-2409397 / Tornadoes 1.1 | Both default to block ID 210 |
| CarpenterCraft 13-2409397 / Trampoline Mod 1.8-by | Both default to block ID 160-161 |
| CarpenterCraft 13-2409397 / Transformers 1.3 | Both default to block ID 200-201 |
| CarpenterCraft 13-2409397 / TrapCraft 1.03 | Both default to block ID 184-191 |
| CarpenterCraft 13-2409397 / Trinia unversioned | Both default to block ID 210 |
| CarpenterCraft 13-2409397 / Tropicraft 3.0.5 | Both default to block ID 210, 213 |
| CarpenterCraft 13-2409397 / UgoCraft unversioned | Both default to block ID 170-171, 175 |
| CarpenterCraft 13-2409397 / Undead 0.4 | Both default to block ID 175-177, 179-180 |
| CarpenterCraft 13-2409397 / Undead 0.5 | Both default to block ID 175-176, 179-180, 182 |
| CarpenterCraft 13-2409397 / Undead 02 | Both default to block ID 175 |
| CarpenterCraft 13-2409397 / Undead 03 | Both default to block ID 175-177, 179 |
| CarpenterCraft 13-2409397 / Undead 04 | Both default to block ID 175-177, 179-180 |
| CarpenterCraft 13-2409397 / UndeadPlus 0.6 | Both default to block ID 175-176, 179-180, 182-184 |
| CarpenterCraft 13-2409397 / Useful Storage 1.0 | Both default to block ID 167-170 |
| CarpenterCraft 13-2409397 / UsefulChest 1.3.8 | Both default to block ID 201 |
| CarpenterCraft 13-2409397 / UsefulCrafts 1.4 | Both default to block ID 185 |
| CarpenterCraft 13-2409397 / VariationTorch 1.0.0 | Both default to block ID 212-213 |
| CarpenterCraft 13-2409397 / Weaponizer rv4.1 | Both default to block ID 180-191 |
| CarpenterCraft 13-2409397 / Wildcaves 3.0 | Both default to block ID 200 |
| CarpenterCraft 13-2409397 / Xtra Food 1.0.5 | Both default to block ID 200-205 |
| CarpenterCraft 13-2409397 / YouAreHerobrine mod 1.3 | Both default to block ID 160-161, 200 |
| CarpenterCraft 13-2409397 / Zombie Hunt 2.02 | Both default to block ID 150-154 |
| Castle Defenders 2.4 / CastleDefense 2.4 | Both default to block ID 230-236, 238-239 |
| Castle Defenders 2.4 / CastleDefense 2.4 | Both default to item ID 1856 |
| Castle Defenders 2.4 / Colored Wood Mod 1.2 | Both default to block ID 230-236 |
| Castle Defenders 2.4 / Crafting Table II 1 | Both default to block ID 235 |
| Castle Defenders 2.4 / Fieldviewer unversioned | Both default to block ID 233 |
| Castle Defenders 2.4 / Forbidden Forest 1.02 | Both default to block ID 230 |
| Castle Defenders 2.4 / IceAge Dimension Mod 2.0-by | Both default to block ID 230-236, 238-239 |
| Castle Defenders 2.4 / Jammy Furniture Mod 3.6 | Both default to block ID 230-236, 238-239 |
| Castle Defenders 2.4 / Jammy Furniture Mod 780 | Both default to block ID 230-232 |
| Castle Defenders 2.4 / More Stairs and Hidden Lights unversioned | Both default to block ID 230-232 |
| Castle Defenders 2.4 / Ore Creepers 1.0.1 | Both default to entity ID 64 |
| Castle Defenders 2.4 / The Eternal Frost Mod 1.2 | Both default to block ID 230-236, 238-239 |
| Castle Defenders 2.4 / Tropicraft 3.0.5 | Both default to block ID 230-236, 238-239 |
| CastleDefense 2.4 / Colored Wood Mod 1.2 | Both default to block ID 230-236 |
| CastleDefense 2.4 / Crafting Table II 1 | Both default to block ID 235 |
| CastleDefense 2.4 / Fieldviewer unversioned | Both default to block ID 233 |
| CastleDefense 2.4 / Forbidden Forest 1.02 | Both default to block ID 230 |
| CastleDefense 2.4 / IceAge Dimension Mod 2.0-by | Both default to block ID 230-236, 238-239 |
| CastleDefense 2.4 / Jammy Furniture Mod 3.6 | Both default to block ID 230-236, 238-239 |
| CastleDefense 2.4 / Jammy Furniture Mod 780 | Both default to block ID 230-232 |
| CastleDefense 2.4 / More Stairs and Hidden Lights unversioned | Both default to block ID 230-232 |
| CastleDefense 2.4 / The Eternal Frost Mod 1.2 | Both default to block ID 230-236, 238-239 |
| CastleDefense 2.4 / Tropicraft 3.0.5 | Both default to block ID 230-236, 238-239 |
| Checkpoints unversioned / DimensionAPI 1.5.1 | Both contain Minecraft class uy; whichever is installed last wins |
| Checkpoints unversioned / HCR Mod unversioned | Both contain Minecraft class uy; whichever is installed last wins |
| Checkpoints unversioned / MoAPI 9 | Both contain Minecraft class lb; whichever is installed last wins |
| Checkpoints unversioned / NiceGUI Latest unversioned | Both contain Minecraft class lb, uy; whichever is installed last wins |
| Checkpoints unversioned / World Downloader Mod by Nairol unversioned | Both contain Minecraft class lb; whichever is installed last wins |
| ChefCraftory pre1.3.4 / DarkShadows v2.1 | Both default to block ID 167-168 |
| ChefCraftory pre1.3.4 / Decoratives Mod 1.4.0 | Both default to block ID 167-169 |
| ChefCraftory pre1.3.4 / ExtraBiomesXL 1.18 | Both default to block ID 167-169 |
| ChefCraftory pre1.3.4 / Grim3212's Mods 3212 | Both default to block ID 167 |
| ChefCraftory pre1.3.4 / More Ores Mod 2267359 | Both default to block ID 167-169 |
| ChefCraftory pre1.3.4 / MoreBlocksMod unversioned | Both default to block ID 167-169 |
| ChefCraftory pre1.3.4 / Pam's EarthCraft 1.6.5 | Both default to block ID 167 |
| ChefCraftory pre1.3.4 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 168-169 |
| ChefCraftory pre1.3.4 / Steve's Carts 1.4.4 | Both default to block ID 168-169 |
| ChefCraftory pre1.3.4 / Steve's Carts 1.5.0 | Both default to block ID 168-169 |
| ChefCraftory pre1.3.4 / Steve's Carts 1.5.1 | Both default to block ID 168-169 |
| ChefCraftory pre1.3.4 / Useful Storage 1.0 | Both default to block ID 167-169 |
| Christmas Mod 2 / Colored Wood Mod 1.2 | Both default to block ID 223 |
| Christmas Mod 2 / CraftBukkit r5.0 | Both default to item ID 344 |
| Christmas Mod 2 / CraftBukkit r5.1 | Both default to item ID 344 |
| Christmas Mod 2 / CraftBukkit with Forge (MCPC) r4.1 | Both default to item ID 344 |
| Christmas Mod 2 / Dr O's Modpack 2 | Both default to block ID 223 |
| Christmas Mod 2 / Dr O's Modpack 2 | Both default to item ID 344, 696, 703 |
| Christmas Mod 2 / Forbidden Forest 1.02 | Both default to block ID 223 |
| Christmas Mod 2 / Italian Food 2.1.2 | Both default to block ID 223 |
| Christmas Mod 2 / Jammy Furniture Mod 3.6 | Both default to block ID 223 |
| Christmas Mod 2 / Jammy Furniture Mod 780 | Both default to block ID 223 |
| Christmas Mod 2 / More Stairs and Hidden Lights unversioned | Both default to block ID 223 |
| Christmas Mod 2 / MoreCreative 2.5 | Both default to item ID 344 |
| Christmas Mod 2 / TerraFirmaCraft b2-build48g | Both default to item ID 344 |
| Christmas Mod 2 / The Eternal Frost Mod 1.2 | Both default to block ID 223 |
| Christmas Mod 2 / Tropicraft 3.0.5 | Both default to block ID 223 |
| CI 2.5.1 2.5.1 / MoreCreative 2.5 | Both contain Minecraft class gb; whichever is installed last wins |
| CI 2.5.1 2.5.1 / Not Enough Items 1.2.2.4 | Both contain Minecraft class gb; whichever is installed last wins |
| CI 2.5.1 2.5.1 / Not Enough Items 1.3 | Both contain Minecraft class gb; whichever is installed last wins |
| CI 2.5.1 2.5.1 / Not Enough Items 1.3.0.1 | Both contain Minecraft class gb; whichever is installed last wins |
| CI 2.5.1 2.5.1 / TooManyItems 2012-04-13 | Both contain Minecraft class gb; whichever is installed last wins |
| CleanWeather unversioned / Color Outlines 3 | Both contain Minecraft class l; whichever is installed last wins |
| CleanWeather unversioned / Colouredligths 1.0 | Both contain Minecraft class pb; whichever is installed last wins |
| CleanWeather unversioned / DimensionAPI 1.5.1 | Both contain Minecraft class aiy, alb; whichever is installed last wins |
| CleanWeather unversioned / Faster Obsidian unversioned | Both contain Minecraft class pb; whichever is installed last wins |
| CleanWeather unversioned / FM DebugMod 1 | Both contain Minecraft class aiy; whichever is installed last wins |
| CleanWeather unversioned / GlowingOres unversioned | Both contain Minecraft class pb; whichever is installed last wins |
| CleanWeather unversioned / GoldGamerModPack 1.2 | Both contain Minecraft class pb; whichever is installed last wins |
| CleanWeather unversioned / GravityCraft beta3 | Both contain Minecraft class agp, aiy, alb, l, lr, pb; whichever is installed last wins |
| CleanWeather unversioned / Gulliver 0.8.1 | Both contain Minecraft class l, lr, pb; whichever is installed last wins |
| CleanWeather unversioned / ID Resolver patch for Forge 3.3.8.152 forge-3.3.8.152 | Both contain Minecraft class pb; whichever is installed last wins |
| CleanWeather unversioned / LOTR MOD unversioned | Both contain Minecraft class adq, aiy, pb; whichever is installed last wins |
| CleanWeather unversioned / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class aiy, alb, l, lr, pb, so it goes in after Forge and may undo part of it |
| CleanWeather unversioned / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class aiy, alb, l, lr, pb, so it goes in after Forge and may undo part of it |
| CleanWeather unversioned / Risugami's ModLoader unversioned | Both contain Minecraft class alb; whichever is installed last wins |
| CleanWeather unversioned / Mystcraft 0.8.6b-forge-3.3.7.135 | Both contain Minecraft class alb; whichever is installed last wins |
| CleanWeather unversioned / Mystcraft 0.8.6b-other-build | Both contain Minecraft class alb; whichever is installed last wins |
| CleanWeather unversioned / Mystcraft 0.9.1.02 | Both contain Minecraft class alb; whichever is installed last wins |
| CleanWeather unversioned / OptiFine 1.2.5-hd-c6 | Both contain Minecraft class l, lr; whichever is installed last wins |
| CleanWeather unversioned / OptiFine 6 | Both contain Minecraft class l, lr; whichever is installed last wins |
| CleanWeather unversioned / OptiFine unversioned | Both contain Minecraft class l, lr; whichever is installed last wins |
| CleanWeather unversioned / Rei's Minimap 3.0-04 | Both contain Minecraft class aiy; whichever is installed last wins |
| CleanWeather unversioned / Rei's Minimap 3.2-04 | Both contain Minecraft class aiy; whichever is installed last wins |
| CleanWeather unversioned / Rei's Minimap 3.2-05 | Both contain Minecraft class aiy; whichever is installed last wins |
| CleanWeather unversioned / robotobloks' Realistic Sky Mod unversioned-1.2.5 | Both contain Minecraft class l; whichever is installed last wins |
| CleanWeather unversioned / SimpleGuns 7.0 | Both contain Minecraft class lr; whichever is installed last wins |
| CleanWeather unversioned / Solid Water unversioned | Both contain Minecraft class agv; whichever is installed last wins |
| CleanWeather unversioned / Telescope v5.3 | Both contain Minecraft class lr; whichever is installed last wins |
| CleanWeather unversioned / TerraFirmaCraft b2-build48g | Both contain Minecraft class alb; whichever is installed last wins |
| CleanWeather unversioned / Tropicraft 3.0.5 | Both contain Minecraft class lr; whichever is installed last wins |
| CleanWeather unversioned / UsefulPlus unversioned | Both contain Minecraft class aiy, pb; whichever is installed last wins |
| CleanWeather unversioned / VillageInfo unversioned | Both contain Minecraft class aiy; whichever is installed last wins |
| CleanWeather unversioned / WASTELAND MOD unversioned | Both contain Minecraft class agp, alb, ew, lz; whichever is installed last wins |
| CleanWeather unversioned / WMLLStable 21125 | Both contain Minecraft class aiy; whichever is installed last wins |
| ClientSportsMod 0.7 / FallingWool 3.3 | Both default to block ID 130 |
| ClientSportsMod 0.7 / InfiCraft 1.2.5 | Both default to block ID 130 |
| ClientSportsMod 0.7 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class oz, so it goes in after Forge and may undo part of it |
| ClientSportsMod 0.7 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class oz, so it goes in after Forge and may undo part of it |
| ClientSportsMod 0.7 / MineFactory Reloaded 1.5.3 | Both default to block ID 129-130 |
| ClientSportsMod 0.7 / MineFactory Reloaded 1.5.3-mc1.2.5 | Both default to block ID 129-130 |
| ClientSportsMod 0.7 / MoMobsOres unversioned | Both default to item ID 1166 |
| ClientSportsMod 0.7 / More Blocks 1.0.0 | Both default to block ID 129 |
| ClientSportsMod 0.7 / More Sweets unversioned | Both default to item ID 1176 |
| ClientSportsMod 0.7 / Ore Processing Prototype 1.0.6 | Both default to block ID 130 |
| ClientSportsMod 0.7 / Real Life unversioned | Both default to block ID 129-130 |
| ClientSportsMod 0.7 / SDKs Mods 1 | Both default to block ID 130 |
| ClientSportsMod 0.7 / SecretRoomsMod 4.0 | Both default to block ID 129-130 |
| ClientSportsMod 0.7 / SecretRoomsMod 4.0.2 | Both default to block ID 129-130 |
| ClientSportsMod 0.7 / ServerSportsMod 0.7 | Both default to block ID 129-130 |
| ClientSportsMod 0.7 / ServerSportsMod 0.7 | Both default to item ID 1166, 1171, 1176, 1186-1187 |
| ClientSportsMod 0.7 / Skyhouse 1.0 | Both default to block ID 129 |
| ClientSportsMod 0.7 / The Twilight Forest 1.10.1 | Both default to block ID 130 |
| ClientSportsMod 0.7 / The Twilight Forest 1.8.0 | Both default to block ID 130 |
| ClientSportsMod 0.7 / The Twilight Forest 1.9.0 | Both default to block ID 130 |
| ClientSportsMod 0.7 / Zeppelin 0.31 | Both contain Minecraft class oz; whichever is installed last wins |
| Climbing Glove 0.1 / Undead 0.4 | Both default to item ID 4756-4757 |
| Climbing Glove 0.1 / Undead 0.5 | Both default to item ID 4757 |
| Climbing Glove 0.1 / Undead 04 | Both default to item ID 4756-4757 |
| Climbing Glove 0.1 / UndeadPlus 0.6 | Both default to item ID 4757 |
| CodeChickenCore 0.5.3-mc1.2.5 / EnderStorage 1.1.3-mc1.2.5 | Both contain Minecraft class net/minecraft/server/Packager; whichever is installed last wins |
| CodeChickenCore 0.5.3-mc1.2.5 / Not Enough Items 1.2.2.3 | Both contain Minecraft class net/minecraft/server/Packager; whichever is installed last wins |
| CodeChickenCore 0.5.3-mc1.2.5 / Wireless Redstone (ChickenBones Edition) 1.2.2.1 | Both contain Minecraft class net/minecraft/server/Packager; whichever is installed last wins |
| CodeChickenCore 0.5.3-mc1.2.5 / Wireless Redstone (ChickenBones Edition) 1.2.2.3 | Both contain Minecraft class net/minecraft/server/Packager; whichever is installed last wins |
| CodeChickenCore 0.5.3-mc1.2.5 / Wireless Redstone (ChickenBones Edition) 1.2.2.3r2 | Both contain Minecraft class net/minecraft/server/Packager; whichever is installed last wins |
| Coffee 1.2.3 / Colouredligths 1.0 | Both default to block ID 214-216 |
| Coffee 1.2.3 / Dr O's Modpack 2 | Both default to block ID 214-217 |
| Coffee 1.2.3 / Forbidden Forest 1.02 | Both default to block ID 214-217 |
| Coffee 1.2.3 / Goblins Mod 3.8.7 | Both default to block ID 214 |
| Coffee 1.2.3 / Grim3212's Mods 3212 | Both default to block ID 214-217 |
| Coffee 1.2.3 / Italian Food 2.1.2 | Both default to block ID 217 |
| Coffee 1.2.3 / Jammy Furniture Mod 3.6 | Both default to block ID 214-217 |
| Coffee 1.2.3 / Jammy Furniture Mod 780 | Both default to block ID 214-217 |
| Coffee 1.2.3 / LightMod 1.0 | Both default to block ID 214-216 |
| Coffee 1.2.3 / More Pistons 0.9.6 | Both default to block ID 214-217 |
| Coffee 1.2.3 / More Pistons 0.9.9 | Both default to block ID 214-217 |
| Coffee 1.2.3 / More Pistons 1.0 | Both default to block ID 214-217 |
| Coffee 1.2.3 / More Pistons 1.0-mc1.2.5 | Both default to block ID 214-217 |
| Coffee 1.2.3 / More Stairs and Hidden Lights unversioned | Both default to block ID 217 |
| Coffee 1.2.3 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 215-217 |
| Coffee 1.2.3 / SimpleGuns 7.0 | Both default to block ID 214 |
| Coffee 1.2.3 / The Eternal Frost Mod 1.2 | Both default to block ID 214-217 |
| Coffee 1.2.3 / Trinia unversioned | Both default to block ID 214-215 |
| Coffee 1.2.3 / Tropicraft 3.0.5 | Both default to block ID 214-217 |
| Coffee 1.2.3 / VariableDispenser 1.0.1 | Both default to block ID 216 |
| Coffee 1.2.3 / VariationTorch 1.0.0 | Both default to block ID 214-215 |
| Color Outlines 3 / GravityCraft beta3 | Both contain Minecraft class l; whichever is installed last wins |
| Color Outlines 3 / GuiAPI 0.14.3 | Both contain Minecraft class cd; whichever is installed last wins |
| Color Outlines 3 / GuiAPI 0.14.4 | Both contain Minecraft class cd; whichever is installed last wins |
| Color Outlines 3 / Gulliver 0.8.1 | Both contain Minecraft class l; whichever is installed last wins |
| Color Outlines 3 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class l, so it goes in after Forge and may undo part of it |
| Color Outlines 3 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class l, so it goes in after Forge and may undo part of it |
| Color Outlines 3 / MoAPI 9 | Both contain Minecraft class cd; whichever is installed last wins |
| Color Outlines 3 / ModLoaderMP 1 | Both contain Minecraft class hu; whichever is installed last wins |
| Color Outlines 3 / OptiFine 1.2.5-hd-c6 | Both contain Minecraft class hu, jy, l, zq; whichever is installed last wins |
| Color Outlines 3 / OptiFine 6 | Both contain Minecraft class hu, jy, l, zq; whichever is installed last wins |
| Color Outlines 3 / OptiFine unversioned | Both contain Minecraft class hu, jy, l, zq; whichever is installed last wins |
| Color Outlines 3 / robotobloks' Realistic Sky Mod unversioned-1.2.5 | Both contain Minecraft class l; whichever is installed last wins |
| Color Outlines 3 / Smart Moving 9.5 | Both contain Minecraft class hu; whichever is installed last wins |
| Colored Screens unversioned / DarkShadows v2.1 | Both default to block ID 152-153 |
| Colored Screens unversioned / ExtraBiomesXL 1.18 | Both default to block ID 152-153 |
| Colored Screens unversioned / HeadTrophy unversioned | Both default to block ID 152-153 |
| Colored Screens unversioned / RedPower 2 2.0p | Both default to block ID 152 |
| Colored Screens unversioned / RedPower 2 2.0pr5b2 | Both default to block ID 152 |
| Colored Screens unversioned / RedPower 2 r5b2 | Both default to block ID 152 |
| Colored Screens unversioned / Toomuchtnt 1.1 | Both default to block ID 152-153 |
| Colored Screens unversioned / Zombie Hunt 2.02 | Both default to block ID 152-153 |
| Colored Wood Mod 1.2 / Crafting Table II 1 | Both default to block ID 235 |
| Colored Wood Mod 1.2 / Dr O's Modpack 2 | Both default to block ID 222-223 |
| Colored Wood Mod 1.2 / Dustmod 0.6.1c | Both default to block ID 222 |
| Colored Wood Mod 1.2 / Fieldviewer unversioned | Both default to block ID 233 |
| Colored Wood Mod 1.2 / Forbidden Forest 1.02 | Both default to block ID 222-230 |
| Colored Wood Mod 1.2 / Grim3212's Mods 3212 | Both default to block ID 222 |
| Colored Wood Mod 1.2 / IceAge Dimension Mod 2.0-by | Both default to block ID 225, 227-237 |
| Colored Wood Mod 1.2 / Italian Food 2.1.2 | Both default to block ID 222-224 |
| Colored Wood Mod 1.2 / Jammy Furniture Mod 3.6 | Both default to block ID 222-237 |
| Colored Wood Mod 1.2 / Jammy Furniture Mod 780 | Both default to block ID 222-232 |
| Colored Wood Mod 1.2 / More Stairs and Hidden Lights unversioned | Both default to block ID 222-232 |
| Colored Wood Mod 1.2 / The Eternal Frost Mod 1.2 | Both default to block ID 222-237 |
| Colored Wood Mod 1.2 / Trinia unversioned | Both default to block ID 225 |
| Colored Wood Mod 1.2 / Tropicraft 3.0.5 | Both default to block ID 222-237 |
| Colors unversioned / DarkShadows v2.1 | Both default to block ID 160-164 |
| Colors unversioned / Decoratives Mod 1.4.0 | Both default to block ID 160-164 |
| Colors unversioned / Empire unversioned | Both default to block ID 160 |
| Colors unversioned / ExtraBiomesXL 1.18 | Both default to block ID 160-164 |
| Colors unversioned / Fishing Block unversioned | Both default to block ID 160 |
| Colors unversioned / Fishing Block v3 | Both default to block ID 160 |
| Colors unversioned / Glacier Ice 3.0 | Both default to block ID 160 |
| Colors unversioned / HappyCampers 2.7 | Both default to block ID 160-161, 163 |
| Colors unversioned / HeadTrophy unversioned | Both default to block ID 160-164 |
| Colors unversioned / Magma New 11 | Both default to block ID 160 |
| Colors unversioned / MinecraftExtra unversioned | Both default to block ID 160 |
| Colors unversioned / More Ores Mod 2267359 | Both default to block ID 161-164 |
| Colors unversioned / MoreBlocksMod unversioned | Both default to block ID 160-164 |
| Colors unversioned / Particleman 1.4 | Both default to block ID 160 |
| Colors unversioned / RunningPad unversioned | Both default to block ID 160 |
| Colors unversioned / SeasonCraftory 0.8.5 | Both default to block ID 164 |
| Colors unversioned / Toomuchtnt 1.1 | Both default to block ID 160-164 |
| Colors unversioned / Trampoline Mod 1.8-by | Both default to block ID 160-161 |
| Colors unversioned / YouAreHerobrine mod 1.3 | Both default to block ID 160-161 |
| Colouredligths 1.0 / ComputerCraft 1.4 | Both default to block ID 210 |
| Colouredligths 1.0 / ComputerCraft 1.41 | Both default to block ID 210 |
| Colouredligths 1.0 / ComputerCraft 1.41-mc1.2.5 | Both default to block ID 210 |
| Colouredligths 1.0 / Dr O's Modpack 2 | Both default to block ID 210-216 |
| Colouredligths 1.0 / Faster Obsidian unversioned | Both contain Minecraft class pb; whichever is installed last wins |
| Colouredligths 1.0 / Forbidden Forest 1.02 | Both default to block ID 210-216 |
| Colouredligths 1.0 / GlowingOres unversioned | Both contain Minecraft class pb; whichever is installed last wins |
| Colouredligths 1.0 / Goblins Mod 3.8.7 | Both default to block ID 210-212, 214 |
| Colouredligths 1.0 / Goblins Mod 3.9.1 | Both default to block ID 210-213 |
| Colouredligths 1.0 / GoldGamerModPack 1.2 | Both contain Minecraft class pb; whichever is installed last wins |
| Colouredligths 1.0 / GRAVITY SCIENCE 0.4 | Both default to block ID 210-213 |
| Colouredligths 1.0 / GravityCraft beta3 | Both contain Minecraft class pb; whichever is installed last wins |
| Colouredligths 1.0 / Grim3212's Mods 3212 | Both default to block ID 210-216 |
| Colouredligths 1.0 / Gulliver 0.8.1 | Both contain Minecraft class pb; whichever is installed last wins |
| Colouredligths 1.0 / ID Resolver patch for Forge 3.3.8.152 forge-3.3.8.152 | Both contain Minecraft class pb; whichever is installed last wins |
| Colouredligths 1.0 / Jammy Furniture Mod 3.6 | Both default to block ID 210-216 |
| Colouredligths 1.0 / Jammy Furniture Mod 780 | Both default to block ID 210-216 |
| Colouredligths 1.0 / LightMod 1.0 | Both default to block ID 210-216 |
| Colouredligths 1.0 / LOTR MOD unversioned | Both contain Minecraft class pb; whichever is installed last wins |
| Colouredligths 1.0 / MiddleAgesMod 1.2.2 | Both default to block ID 210-212 |
| Colouredligths 1.0 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class pb, vl, so it goes in after Forge and may undo part of it |
| Colouredligths 1.0 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class pb, vl, so it goes in after Forge and may undo part of it |
| Colouredligths 1.0 / Risugami's ModLoader unversioned | Both contain Minecraft class vl; whichever is installed last wins |
| Colouredligths 1.0 / More Pistons 0.9.6 | Both default to block ID 210-216 |
| Colouredligths 1.0 / More Pistons 0.9.9 | Both default to block ID 210-216 |
| Colouredligths 1.0 / More Pistons 1.0 | Both default to block ID 210-216 |
| Colouredligths 1.0 / More Pistons 1.0-mc1.2.5 | Both default to block ID 210-216 |
| Colouredligths 1.0 / ObsidianIngots 3.1.5 | Both default to block ID 211-213 |
| Colouredligths 1.0 / OptiFine 1.2.5-hd-c6 | Both contain Minecraft class vl; whichever is installed last wins |
| Colouredligths 1.0 / OptiFine 6 | Both contain Minecraft class vl; whichever is installed last wins |
| Colouredligths 1.0 / OptiFine unversioned | Both contain Minecraft class vl; whichever is installed last wins |
| Colouredligths 1.0 / Pam's EarthCraft 1.6.5 | Both default to block ID 210-212 |
| Colouredligths 1.0 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 215-216 |
| Colouredligths 1.0 / Railcraft 6.0.0pre25 | Both default to block ID 210-211 |
| Colouredligths 1.0 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| Colouredligths 1.0 / SimpleGuns 7.0 | Both default to block ID 210-214 |
| Colouredligths 1.0 / The Eternal Frost Mod 1.2 | Both default to block ID 210-216 |
| Colouredligths 1.0 / Toms Mods BlockExpansion 1.2 | Both default to block ID 210 |
| Colouredligths 1.0 / Tornadoes 1.0 | Both default to block ID 210 |
| Colouredligths 1.0 / Tornadoes 1.1 | Both default to block ID 210 |
| Colouredligths 1.0 / Trinia unversioned | Both default to block ID 210-211, 214-215 |
| Colouredligths 1.0 / Tropicraft 3.0.5 | Both default to block ID 210-211, 213-216 |
| Colouredligths 1.0 / UsefulPlus unversioned | Both contain Minecraft class pb; whichever is installed last wins |
| Colouredligths 1.0 / VariableDispenser 1.0.1 | Both default to block ID 216 |
| Colouredligths 1.0 / VariationTorch 1.0.0 | Both default to block ID 211-215 |
| Compact Solar Arrays 2.3.2.10 / Grim3212's Mods 3212 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / InfusementCraft unversioned | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / Millénaire 2.5.1 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / Millénaire 2.5.2 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / Millénaire 2.5.3 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / Millénaire 2.5.4 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / Millénaire 2.5.5 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / Millénaire 2.5.7 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / Millénaire 2.5.8 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / Millénaire 2.5.9 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / Millénaire 2.6 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / Millénaire 2.6.1 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / Millénaire 2.7 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / Millénaire 2.7.1 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / Millénaire 2.7.2 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / Millénaire 2.7.3 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / Millénaire 2.7.4 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / Millénaire 2.7.5 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / Millénaire 2.7.6 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / Millénaire 2.7.7 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / Millénaire 2.7.8 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / PlantOres Mod 1.7 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / Quidcraft 1.2.5-q | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / Simpleores 2 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / The Eternal Frost Mod 1.2 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / The Spider Queen 5.4 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / UndeadPlus 0.6 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10 / Weaponizer rv4.1 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Grim3212's Mods 3212 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / InfusementCraft unversioned | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Millénaire 2.5.1 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Millénaire 2.5.2 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Millénaire 2.5.3 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Millénaire 2.5.4 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Millénaire 2.5.5 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Millénaire 2.5.7 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Millénaire 2.5.8 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Millénaire 2.5.9 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Millénaire 2.6 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Millénaire 2.6.1 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Millénaire 2.7 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Millénaire 2.7.1 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Millénaire 2.7.2 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Millénaire 2.7.3 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Millénaire 2.7.4 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Millénaire 2.7.5 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Millénaire 2.7.6 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Millénaire 2.7.7 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Millénaire 2.7.8 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / PlantOres Mod 1.7 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Quidcraft 1.2.5-q | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Simpleores 2 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / The Eternal Frost Mod 1.2 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / The Spider Queen 5.4 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / UndeadPlus 0.6 | Both default to block ID 183 |
| Compact Solar Arrays 2.3.2.10-mc1.2.5 / Weaponizer rv4.1 | Both default to block ID 183 |
| ComputerCraft 1.4 / Dr O's Modpack 2 | Both default to block ID 207-210 |
| ComputerCraft 1.4 / Forbidden Forest 1.02 | Both default to block ID 210 |
| ComputerCraft 1.4 / Goblins Mod 3.8.7 | Both default to block ID 207-210 |
| ComputerCraft 1.4 / Goblins Mod 3.9.1 | Both default to block ID 207-210 |
| ComputerCraft 1.4 / GRAVITY SCIENCE 0.4 | Both default to block ID 207-210 |
| ComputerCraft 1.4 / Grim3212's Mods 3212 | Both default to block ID 207-210 |
| ComputerCraft 1.4 / Jammy Furniture Mod 3.6 | Both default to block ID 207-210 |
| ComputerCraft 1.4 / Jammy Furniture Mod 780 | Both default to block ID 207-210 |
| ComputerCraft 1.4 / LightMod 1.0 | Both default to block ID 210 |
| ComputerCraft 1.4 / MiddleAgesMod 1.2.2 | Both default to block ID 207-210 |
| ComputerCraft 1.4 / More Pistons 0.9.6 | Both default to block ID 210 |
| ComputerCraft 1.4 / More Pistons 0.9.9 | Both default to block ID 210 |
| ComputerCraft 1.4 / More Pistons 1.0 | Both default to block ID 210 |
| ComputerCraft 1.4 / More Pistons 1.0-mc1.2.5 | Both default to block ID 210 |
| ComputerCraft 1.4 / MoreOres 2 | Both default to block ID 207-209 |
| ComputerCraft 1.4 / Obsidian items unversioned | Both default to item ID 4256 |
| ComputerCraft 1.4 / Pam's EarthCraft 1.6.5 | Both default to block ID 207-210 |
| ComputerCraft 1.4 / Railcraft 5.3.3 | Both default to block ID 207-209 |
| ComputerCraft 1.4 / Railcraft 5.4.7 | Both default to block ID 207-209 |
| ComputerCraft 1.4 / Railcraft 5.4.7b | Both default to block ID 207-209 |
| ComputerCraft 1.4 / Railcraft 6.0.0pre25 | Both default to block ID 207-210 |
| ComputerCraft 1.4 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| ComputerCraft 1.4 / SimpleGuns 7.0 | Both default to block ID 207-210 |
| ComputerCraft 1.4 / The Eternal Frost Mod 1.2 | Both default to block ID 207-208, 210 |
| ComputerCraft 1.4 / The Legend of Notch beta1031 | Both default to block ID 207 |
| ComputerCraft 1.4 / Toms Mods BlockExpansion 1.2 | Both default to block ID 207-210 |
| ComputerCraft 1.4 / Tornadoes 1.0 | Both default to block ID 210 |
| ComputerCraft 1.4 / Tornadoes 1.1 | Both default to block ID 210 |
| ComputerCraft 1.4 / Trinia unversioned | Both default to block ID 210 |
| ComputerCraft 1.4 / Tropicraft 3.0.5 | Both default to block ID 210 |
| ComputerCraft 1.41 / Dr O's Modpack 2 | Both default to block ID 207-210 |
| ComputerCraft 1.41 / Forbidden Forest 1.02 | Both default to block ID 210 |
| ComputerCraft 1.41 / Goblins Mod 3.8.7 | Both default to block ID 207-210 |
| ComputerCraft 1.41 / Goblins Mod 3.9.1 | Both default to block ID 207-210 |
| ComputerCraft 1.41 / GRAVITY SCIENCE 0.4 | Both default to block ID 207-210 |
| ComputerCraft 1.41 / Grim3212's Mods 3212 | Both default to block ID 207-210 |
| ComputerCraft 1.41 / Jammy Furniture Mod 3.6 | Both default to block ID 207-210 |
| ComputerCraft 1.41 / Jammy Furniture Mod 780 | Both default to block ID 207-210 |
| ComputerCraft 1.41 / LightMod 1.0 | Both default to block ID 210 |
| ComputerCraft 1.41 / MiddleAgesMod 1.2.2 | Both default to block ID 207-210 |
| ComputerCraft 1.41 / More Pistons 0.9.6 | Both default to block ID 210 |
| ComputerCraft 1.41 / More Pistons 0.9.9 | Both default to block ID 210 |
| ComputerCraft 1.41 / More Pistons 1.0 | Both default to block ID 210 |
| ComputerCraft 1.41 / More Pistons 1.0-mc1.2.5 | Both default to block ID 210 |
| ComputerCraft 1.41 / MoreOres 2 | Both default to block ID 207-209 |
| ComputerCraft 1.41 / Obsidian items unversioned | Both default to item ID 4256 |
| ComputerCraft 1.41 / Pam's EarthCraft 1.6.5 | Both default to block ID 207-210 |
| ComputerCraft 1.41 / Railcraft 5.3.3 | Both default to block ID 207-209 |
| ComputerCraft 1.41 / Railcraft 5.4.7 | Both default to block ID 207-209 |
| ComputerCraft 1.41 / Railcraft 5.4.7b | Both default to block ID 207-209 |
| ComputerCraft 1.41 / Railcraft 6.0.0pre25 | Both default to block ID 207-210 |
| ComputerCraft 1.41 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| ComputerCraft 1.41 / SimpleGuns 7.0 | Both default to block ID 207-210 |
| ComputerCraft 1.41 / The Eternal Frost Mod 1.2 | Both default to block ID 207-208, 210 |
| ComputerCraft 1.41 / The Legend of Notch beta1031 | Both default to block ID 207 |
| ComputerCraft 1.41 / Toms Mods BlockExpansion 1.2 | Both default to block ID 207-210 |
| ComputerCraft 1.41 / Tornadoes 1.0 | Both default to block ID 210 |
| ComputerCraft 1.41 / Tornadoes 1.1 | Both default to block ID 210 |
| ComputerCraft 1.41 / Trinia unversioned | Both default to block ID 210 |
| ComputerCraft 1.41 / Tropicraft 3.0.5 | Both default to block ID 210 |
| ComputerCraft 1.41-mc1.2.5 / Dr O's Modpack 2 | Both default to block ID 207-210 |
| ComputerCraft 1.41-mc1.2.5 / Forbidden Forest 1.02 | Both default to block ID 210 |
| ComputerCraft 1.41-mc1.2.5 / Goblins Mod 3.8.7 | Both default to block ID 207-210 |
| ComputerCraft 1.41-mc1.2.5 / Goblins Mod 3.9.1 | Both default to block ID 207-210 |
| ComputerCraft 1.41-mc1.2.5 / GRAVITY SCIENCE 0.4 | Both default to block ID 207-210 |
| ComputerCraft 1.41-mc1.2.5 / Grim3212's Mods 3212 | Both default to block ID 207-210 |
| ComputerCraft 1.41-mc1.2.5 / Jammy Furniture Mod 3.6 | Both default to block ID 207-210 |
| ComputerCraft 1.41-mc1.2.5 / Jammy Furniture Mod 780 | Both default to block ID 207-210 |
| ComputerCraft 1.41-mc1.2.5 / LightMod 1.0 | Both default to block ID 210 |
| ComputerCraft 1.41-mc1.2.5 / MiddleAgesMod 1.2.2 | Both default to block ID 207-210 |
| ComputerCraft 1.41-mc1.2.5 / More Pistons 0.9.6 | Both default to block ID 210 |
| ComputerCraft 1.41-mc1.2.5 / More Pistons 0.9.9 | Both default to block ID 210 |
| ComputerCraft 1.41-mc1.2.5 / More Pistons 1.0 | Both default to block ID 210 |
| ComputerCraft 1.41-mc1.2.5 / More Pistons 1.0-mc1.2.5 | Both default to block ID 210 |
| ComputerCraft 1.41-mc1.2.5 / MoreOres 2 | Both default to block ID 207-209 |
| ComputerCraft 1.41-mc1.2.5 / Obsidian items unversioned | Both default to item ID 4256 |
| ComputerCraft 1.41-mc1.2.5 / Pam's EarthCraft 1.6.5 | Both default to block ID 207-210 |
| ComputerCraft 1.41-mc1.2.5 / Railcraft 5.3.3 | Both default to block ID 207-209 |
| ComputerCraft 1.41-mc1.2.5 / Railcraft 5.4.7 | Both default to block ID 207-209 |
| ComputerCraft 1.41-mc1.2.5 / Railcraft 5.4.7b | Both default to block ID 207-209 |
| ComputerCraft 1.41-mc1.2.5 / Railcraft 6.0.0pre25 | Both default to block ID 207-210 |
| ComputerCraft 1.41-mc1.2.5 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| ComputerCraft 1.41-mc1.2.5 / SimpleGuns 7.0 | Both default to block ID 207-210 |
| ComputerCraft 1.41-mc1.2.5 / The Eternal Frost Mod 1.2 | Both default to block ID 207-208, 210 |
| ComputerCraft 1.41-mc1.2.5 / The Legend of Notch beta1031 | Both default to block ID 207 |
| ComputerCraft 1.41-mc1.2.5 / Toms Mods BlockExpansion 1.2 | Both default to block ID 207-210 |
| ComputerCraft 1.41-mc1.2.5 / Tornadoes 1.0 | Both default to block ID 210 |
| ComputerCraft 1.41-mc1.2.5 / Tornadoes 1.1 | Both default to block ID 210 |
| ComputerCraft 1.41-mc1.2.5 / Trinia unversioned | Both default to block ID 210 |
| ComputerCraft 1.41-mc1.2.5 / Tropicraft 3.0.5 | Both default to block ID 210 |
| ComputerCraft 1.5-mc1.4.7 / More Pistons unversioned-mc1.4.7 | Both default to block ID 210 |
| ComputerCraft 1.5-mc1.4.7 / SecretRoomsMod 4.5.1 | Both default to block ID 207-210 |
| Confectioner 1.0 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class xt, so it goes in after Forge and may undo part of it |
| Confectioner 1.0 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class xt, so it goes in after Forge and may undo part of it |
| Confectioner 1.0 / NiceGUI Latest unversioned | Both contain Minecraft class xt; whichever is installed last wins |
| Confectioner 1.0 / Original Main Menu Background Mod unversioned | Both contain Minecraft class xt; whichever is installed last wins |
| Conveyor 1.1.0 / Enderbro Updated unversioned | Both default to block ID 200 |
| Conveyor 1.1.0 / Explosives 3.4 | Both default to block ID 201-202, 205-206 |
| Conveyor 1.1.0 / GlassCraft 2.95 | Both default to block ID 202 |
| Conveyor 1.1.0 / Glorite 1.1 | Both default to block ID 200-201 |
| Conveyor 1.1.0 / Goblins Mod 3.8.7 | Both default to block ID 200-202, 205-206 |
| Conveyor 1.1.0 / Goblins Mod 3.9.1 | Both default to block ID 201-202, 205-206 |
| Conveyor 1.1.0 / GRAVITY SCIENCE 0.4 | Both default to block ID 200-202, 205-206 |
| Conveyor 1.1.0 / Grenades Plus 15-2845948 | Both default to block ID 200-201 |
| Conveyor 1.1.0 / Grim3212's Mods 3212 | Both default to block ID 200-202, 205-206 |
| Conveyor 1.1.0 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 200-202 |
| Conveyor 1.1.0 / Jammy Furniture Mod 3.6 | Both default to block ID 200-202, 205-206 |
| Conveyor 1.1.0 / Jammy Furniture Mod 780 | Both default to block ID 200-202, 205-206 |
| Conveyor 1.1.0 / Lego Mod 1 | Both default to block ID 200 |
| Conveyor 1.1.0 / Logistics Pipes 0.4.5.67 | Both default to block ID 201 |
| Conveyor 1.1.0 / Logistics Pipes 0.5.0.101 | Both default to block ID 201 |
| Conveyor 1.1.0 / Logistics Pipes 0.5.0.8 | Both default to block ID 201 |
| Conveyor 1.1.0 / MiddleAgesMod 1.2.2 | Both default to block ID 201-202, 205-206 |
| Conveyor 1.1.0 / MoCobblestone 0.1 | Both default to block ID 200-202 |
| Conveyor 1.1.0 / MoMobsOres unversioned | Both default to block ID 200-202, 205-206 |
| Conveyor 1.1.0 / MoreOres 2 | Both default to block ID 200-202, 205-206 |
| Conveyor 1.1.0 / MoreThenEnough 0.5 | Both default to block ID 200, 205-206 |
| Conveyor 1.1.0 / Ore Creepers 1.0.1 | Both default to block ID 200-202, 205 |
| Conveyor 1.1.0 / Pam's EarthCraft 1.6.5 | Both default to block ID 206 |
| Conveyor 1.1.0 / Pokemobs 0.6 | Both default to block ID 201-202 |
| Conveyor 1.1.0 / Pokemobs 5 | Both default to block ID 200-202 |
| Conveyor 1.1.0 / Railcraft 5.3.3 | Both default to block ID 202, 205 |
| Conveyor 1.1.0 / Railcraft 5.4.7 | Both default to block ID 202, 205 |
| Conveyor 1.1.0 / Railcraft 5.4.7b | Both default to block ID 202, 205 |
| Conveyor 1.1.0 / Railcraft 6.0.0pre25 | Both default to block ID 202, 205 |
| Conveyor 1.1.0 / RingMod 2.0 | Both default to block ID 200 |
| Conveyor 1.1.0 / Seeds 1.1 | Both default to block ID 200-202 |
| Conveyor 1.1.0 / SimpleGuns 7.0 | Both default to block ID 200-202, 205-206 |
| Conveyor 1.1.0 / Special Cakes unversioned | Both default to block ID 200-202 |
| Conveyor 1.1.0 / The Eternal Frost Mod 1.2 | Both default to block ID 200-202, 205-206 |
| Conveyor 1.1.0 / The Legend of Notch beta1031 | Both default to block ID 205-206 |
| Conveyor 1.1.0 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-202, 205-206 |
| Conveyor 1.1.0 / Transformers 1.3 | Both default to block ID 200-201 |
| Conveyor 1.1.0 / UsefulChest 1.3.8 | Both default to block ID 201 |
| Conveyor 1.1.0 / Wildcaves 3.0 | Both default to block ID 200 |
| Conveyor 1.1.0 / Xtra Food 1.0.5 | Both default to block ID 200-202, 205 |
| Conveyor 1.1.0 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| Coral Reef 1.2.5-f / Equivalent Exchange 2 1.4.3.1 | Both default to block ID 176-179 |
| Coral Reef 1.2.5-f / Equivalent Exchange 2 1.4.6.7 | Both default to block ID 176-179 |
| Coral Reef 1.2.5-f / Equivalent Exchange 2 5 | Both default to block ID 176-179 |
| Coral Reef 1.2.5-f / ExtraBiomesXL 1.18 | Both default to block ID 176-178 |
| Coral Reef 1.2.5-f / Grim3212's Mods 3212 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / InfusementCraft unversioned | Both default to block ID 180 |
| Coral Reef 1.2.5-f / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 176-180 |
| Coral Reef 1.2.5-f / Lost Miner 1.0.2 | Both default to block ID 178 |
| Coral Reef 1.2.5-f / Millénaire 2.5.1 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Millénaire 2.5.2 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Millénaire 2.5.3 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Millénaire 2.5.4 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Millénaire 2.5.5 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Millénaire 2.5.7 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Millénaire 2.5.8 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Millénaire 2.5.9 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Millénaire 2.6 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Millénaire 2.6.1 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Millénaire 2.7 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Millénaire 2.7.1 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Millénaire 2.7.2 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Millénaire 2.7.3 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Millénaire 2.7.4 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Millénaire 2.7.5 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Millénaire 2.7.6 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Millénaire 2.7.7 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Millénaire 2.7.8 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Peacefulrecipes 1.4 | Both default to block ID 176 |
| Coral Reef 1.2.5-f / PlantOres Mod 1.7 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Quidcraft 1.2.5-q | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Shelf r1 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Shelf r2 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Simpleores 2 | Both default to block ID 180 |
| Coral Reef 1.2.5-f / Spooncraft Mod 1.0 | Both default to block ID 179-180 |
| Coral Reef 1.2.5-f / The Eternal Frost Mod 1.2 | Both default to block ID 178-180 |
| Coral Reef 1.2.5-f / The Spider Queen 5.4 | Both default to block ID 176, 178-180 |
| Coral Reef 1.2.5-f / Undead 0.4 | Both default to block ID 176-177, 179-180 |
| Coral Reef 1.2.5-f / Undead 0.5 | Both default to block ID 176, 179-180 |
| Coral Reef 1.2.5-f / Undead 03 | Both default to block ID 176-177, 179 |
| Coral Reef 1.2.5-f / Undead 04 | Both default to block ID 176-177, 179-180 |
| Coral Reef 1.2.5-f / UndeadPlus 0.6 | Both default to block ID 176, 179-180 |
| Coral Reef 1.2.5-f / Weaponizer rv4.1 | Both default to block ID 180 |
| Coral Reef r2 / Equivalent Exchange 2 1.4.3.1 | Both default to block ID 176-179 |
| Coral Reef r2 / Equivalent Exchange 2 1.4.6.7 | Both default to block ID 176-179 |
| Coral Reef r2 / Equivalent Exchange 2 5 | Both default to block ID 176-179 |
| Coral Reef r2 / ExtraBiomesXL 1.18 | Both default to block ID 176-178 |
| Coral Reef r2 / Grim3212's Mods 3212 | Both default to block ID 180 |
| Coral Reef r2 / InfusementCraft unversioned | Both default to block ID 180 |
| Coral Reef r2 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 176-180 |
| Coral Reef r2 / Lost Miner 1.0.2 | Both default to block ID 178 |
| Coral Reef r2 / Millénaire 2.5.1 | Both default to block ID 180 |
| Coral Reef r2 / Millénaire 2.5.2 | Both default to block ID 180 |
| Coral Reef r2 / Millénaire 2.5.3 | Both default to block ID 180 |
| Coral Reef r2 / Millénaire 2.5.4 | Both default to block ID 180 |
| Coral Reef r2 / Millénaire 2.5.5 | Both default to block ID 180 |
| Coral Reef r2 / Millénaire 2.5.7 | Both default to block ID 180 |
| Coral Reef r2 / Millénaire 2.5.8 | Both default to block ID 180 |
| Coral Reef r2 / Millénaire 2.5.9 | Both default to block ID 180 |
| Coral Reef r2 / Millénaire 2.6 | Both default to block ID 180 |
| Coral Reef r2 / Millénaire 2.6.1 | Both default to block ID 180 |
| Coral Reef r2 / Millénaire 2.7 | Both default to block ID 180 |
| Coral Reef r2 / Millénaire 2.7.1 | Both default to block ID 180 |
| Coral Reef r2 / Millénaire 2.7.2 | Both default to block ID 180 |
| Coral Reef r2 / Millénaire 2.7.3 | Both default to block ID 180 |
| Coral Reef r2 / Millénaire 2.7.4 | Both default to block ID 180 |
| Coral Reef r2 / Millénaire 2.7.5 | Both default to block ID 180 |
| Coral Reef r2 / Millénaire 2.7.6 | Both default to block ID 180 |
| Coral Reef r2 / Millénaire 2.7.7 | Both default to block ID 180 |
| Coral Reef r2 / Millénaire 2.7.8 | Both default to block ID 180 |
| Coral Reef r2 / Peacefulrecipes 1.4 | Both default to block ID 176 |
| Coral Reef r2 / PlantOres Mod 1.7 | Both default to block ID 180 |
| Coral Reef r2 / Quidcraft 1.2.5-q | Both default to block ID 180 |
| Coral Reef r2 / Shelf r1 | Both default to block ID 180 |
| Coral Reef r2 / Shelf r2 | Both default to block ID 180 |
| Coral Reef r2 / Simpleores 2 | Both default to block ID 180 |
| Coral Reef r2 / Spooncraft Mod 1.0 | Both default to block ID 179-180 |
| Coral Reef r2 / The Eternal Frost Mod 1.2 | Both default to block ID 178-180 |
| Coral Reef r2 / The Spider Queen 5.4 | Both default to block ID 176, 178-180 |
| Coral Reef r2 / Undead 0.4 | Both default to block ID 176-177, 179-180 |
| Coral Reef r2 / Undead 0.5 | Both default to block ID 176, 179-180 |
| Coral Reef r2 / Undead 03 | Both default to block ID 176-177, 179 |
| Coral Reef r2 / Undead 04 | Both default to block ID 176-177, 179-180 |
| Coral Reef r2 / UndeadPlus 0.6 | Both default to block ID 176, 179-180 |
| Coral Reef r2 / Weaponizer rv4.1 | Both default to block ID 180 |
| CraftBots Mod 1.0 / Evilminecraft 0.666-b547 | Both default to item ID 6265, 6267, 6269, 6278-6280 |
| CraftBots Mod 1.0 / Pam's HarvestCraft 5.3.8.2 | Both default to item ID 6257-6280 |
| CraftBots Mod 1.0 / The Legend of Notch beta1031 | Both default to item ID 6257-6270, 6272 |
| CraftBukkit r5.0 / CraftBukkit with Forge (MCPC) r4.1 | Both default to block ID 1-34, 36-124 |
| CraftBukkit r5.0 / CraftBukkit with Forge (MCPC) r4.1 | Both default to item ID 256-385, 2256-2266 |
| CraftBukkit r5.0 / CraftBukkit with Forge (MCPC) r4.1 | Both contain Minecraft class net/minecraft/server/Achievement, net/minecraft/server/AchievementList, net/minecraft/server/AchievementMap, net/minecraft/server/AxisAlignedBB, net/minecraft/server/BaseMod, net/minecraft/server/BiomeBase, net/minecraft/server/BiomeBeach, net/minecraft/server/BiomeBigHills, net/minecraft/server/BiomeCache, net/minecraft/server/BiomeCacheBlock, net/minecraft/server/BiomeDecorator, net/minecraft/server/BiomeDesert, net/minecraft/server/BiomeForest, net/minecraft/server/BiomeHell, net/minecraft/server/BiomeIcePlains, net/minecraft/server/BiomeJungle, net/minecraft/server/BiomeMeta, net/minecraft/server/BiomeMushrooms, net/minecraft/server/BiomeOcean, net/minecraft/server/BiomePlains, net/minecraft/server/BiomeRiver, net/minecraft/server/BiomeSwamp, net/minecraft/server/BiomeTaiga, net/minecraft/server/BiomeTheEnd, net/minecraft/server/BiomeTheEndDecorator, net/minecraft/server/Block, net/minecraft/server/BlockBed, net/minecraft/server/BlockBloodStone, net/minecraft/server/BlockBookshelf, net/minecraft/server/BlockBrewingStand, net/minecraft/server/BlockButton, net/minecraft/server/BlockCactus, net/minecraft/server/BlockCake, net/minecraft/server/BlockCauldron, net/minecraft/server/BlockChest, net/minecraft/server/BlockClay, net/minecraft/server/BlockCloth, net/minecraft/server/BlockContainer, net/minecraft/server/BlockCrops, net/minecraft/server/BlockDeadBush, net/minecraft/server/BlockDiode, net/minecraft/server/BlockDirectional, net/minecraft/server/BlockDirt, net/minecraft/server/BlockDispenser, net/minecraft/server/BlockDoor, net/minecraft/server/BlockDragonEgg, net/minecraft/server/BlockEnchantmentTable, net/minecraft/server/BlockEnderPortal, net/minecraft/server/BlockEnderPortalFrame, net/minecraft/server/BlockFence, net/minecraft/server/BlockFenceGate, net/minecraft/server/BlockFire, net/minecraft/server/BlockFlower, net/minecraft/server/BlockFlowing, net/minecraft/server/BlockFluids, net/minecraft/server/BlockFurnace, net/minecraft/server/BlockGlass, net/minecraft/server/BlockGrass, net/minecraft/server/BlockGravel, net/minecraft/server/BlockHalfTransparant, net/minecraft/server/BlockHugeMushroom, net/minecraft/server/BlockIce, net/minecraft/server/BlockJukeBox, net/minecraft/server/BlockLadder, net/minecraft/server/BlockLeaves, net/minecraft/server/BlockLever, net/minecraft/server/BlockLightStone, net/minecraft/server/BlockLockedChest, net/minecraft/server/BlockLog, net/minecraft/server/BlockLongGrass, net/minecraft/server/BlockMelon, net/minecraft/server/BlockMinecartDetector, net/minecraft/server/BlockMinecartTrack, net/minecraft/server/BlockMobSpawner, net/minecraft/server/BlockMonsterEggs, net/minecraft/server/BlockMushroom, net/minecraft/server/BlockMycel, net/minecraft/server/BlockNetherWart, net/minecraft/server/BlockNote, net/minecraft/server/BlockObsidian, net/minecraft/server/BlockOre, net/minecraft/server/BlockOreBlock, net/minecraft/server/BlockPiston, net/minecraft/server/BlockPistonExtension, net/minecraft/server/BlockPistonMoving, net/minecraft/server/BlockPortal, net/minecraft/server/BlockPressurePlate, net/minecraft/server/BlockPumpkin, net/minecraft/server/BlockRedstoneLamp, net/minecraft/server/BlockRedstoneOre, net/minecraft/server/BlockRedstoneTorch, net/minecraft/server/BlockRedstoneWire, net/minecraft/server/BlockReed, net/minecraft/server/BlockSand, net/minecraft/server/BlockSandStone, net/minecraft/server/BlockSapling, net/minecraft/server/BlockSapling$TreeGenerator, net/minecraft/server/BlockSign, net/minecraft/server/BlockSlowSand, net/minecraft/server/BlockSmoothBrick, net/minecraft/server/BlockSnow, net/minecraft/server/BlockSnowBlock, net/minecraft/server/BlockSoil, net/minecraft/server/BlockSponge, net/minecraft/server/BlockStairs, net/minecraft/server/BlockStationary, net/minecraft/server/BlockStem, net/minecraft/server/BlockStep, net/minecraft/server/BlockStone, net/minecraft/server/BlockTNT, net/minecraft/server/BlockThinFence, net/minecraft/server/BlockTorch, net/minecraft/server/BlockTransparant, net/minecraft/server/BlockTrapdoor, net/minecraft/server/BlockVine, net/minecraft/server/BlockWaterLily, net/minecraft/server/BlockWeb, net/minecraft/server/BlockWood, net/minecraft/server/BlockWorkbench, net/minecraft/server/BukkitRegistry, net/minecraft/server/Chunk, net/minecraft/server/ChunkBuffer, net/minecraft/server/ChunkCache, net/minecraft/server/ChunkCoordIntPair, net/minecraft/server/ChunkCoordinates, net/minecraft/server/ChunkFilenameFilter, net/minecraft/server/ChunkPosition, net/minecraft/server/ChunkProviderFlat, net/minecraft/server/ChunkProviderGenerate, net/minecraft/server/ChunkProviderHell, net/minecraft/server/ChunkProviderLoadOrGenerate, net/minecraft/server/ChunkProviderServer, net/minecraft/server/ChunkProviderTheEnd, net/minecraft/server/ChunkRegionLoader, net/minecraft/server/ChunkSection, net/minecraft/server/ConsoleCommandHandler, net/minecraft/server/ConsoleLogFormatter, net/minecraft/server/ConsoleLogManager, net/minecraft/server/Container, net/minecraft/server/ContainerBrewingStand, net/minecraft/server/ContainerChest, net/minecraft/server/ContainerDispenser, net/minecraft/server/ContainerEnchantTable, net/minecraft/server/ContainerEnchantTableInventory, net/minecraft/server/ContainerEnchantTableSubcontainer, net/minecraft/server/ContainerFurnace, net/minecraft/server/ContainerPlayer, net/minecraft/server/ContainerWorkbench, net/minecraft/server/ControllerJump, net/minecraft/server/ControllerLook, net/minecraft/server/ControllerMove, net/minecraft/server/ConvertProgressUpdater, net/minecraft/server/Convertable, net/minecraft/server/Counter, net/minecraft/server/CounterStatistic, net/minecraft/server/CraftingManager, net/minecraft/server/CraftingRecipe, net/minecraft/server/CraftingStatistic, net/minecraft/server/DamageSource, net/minecraft/server/DataWatcher, net/minecraft/server/Direction, net/minecraft/server/DistanceComparator, net/minecraft/server/DistancesCounter, net/minecraft/server/EmptyChunk, net/minecraft/server/EmptyClass3, net/minecraft/server/Enchantment, net/minecraft/server/EnchantmentArrowDamage, net/minecraft/server/EnchantmentArrowKnockback, net/minecraft/server/EnchantmentDigging, net/minecraft/server/EnchantmentDurability, net/minecraft/server/EnchantmentFire, net/minecraft/server/EnchantmentFlameArrows, net/minecraft/server/EnchantmentInfiniteArrows, net/minecraft/server/EnchantmentInstance, net/minecraft/server/EnchantmentKnockback, net/minecraft/server/EnchantmentLootBonus, net/minecraft/server/EnchantmentManager, net/minecraft/server/EnchantmentModifier, net/minecraft/server/EnchantmentModifierDamage, net/minecraft/server/EnchantmentModifierProtection, net/minecraft/server/EnchantmentOxygen, net/minecraft/server/EnchantmentProtection, net/minecraft/server/EnchantmentSilkTouch, net/minecraft/server/EnchantmentSlotType, net/minecraft/server/EnchantmentWaterWorker, net/minecraft/server/EnchantmentWeaponDamage, net/minecraft/server/Entity, net/minecraft/server/Entity$1, net/minecraft/server/Entity$EntitySize, net/minecraft/server/EntityAIBodyControl, net/minecraft/server/EntityAgeable, net/minecraft/server/EntityAnimal, net/minecraft/server/EntityArrow, net/minecraft/server/EntityBlaze, net/minecraft/server/EntityBoat, net/minecraft/server/EntityCaveSpider, net/minecraft/server/EntityChicken, net/minecraft/server/EntityComplex, net/minecraft/server/EntityComplexPart, net/minecraft/server/EntityCow, net/minecraft/server/EntityCreature, net/minecraft/server/EntityCreeper, net/minecraft/server/EntityDamageSource, net/minecraft/server/EntityDamageSourceIndirect, net/minecraft/server/EntityEgg, net/minecraft/server/EntityEnderCrystal, net/minecraft/server/EntityEnderDragon, net/minecraft/server/EntityEnderPearl, net/minecraft/server/EntityEnderSignal, net/minecraft/server/EntityEnderman, net/minecraft/server/EntityExperienceOrb, net/minecraft/server/EntityFallingBlock, net/minecraft/server/EntityFireball, net/minecraft/server/EntityFishingHook, net/minecraft/server/EntityFlying, net/minecraft/server/EntityGhast, net/minecraft/server/EntityGiantZombie, net/minecraft/server/EntityGolem, net/minecraft/server/EntityHuman, net/minecraft/server/EntityIronGolem, net/minecraft/server/EntityItem, net/minecraft/server/EntityLiving, net/minecraft/server/EntityMagmaCube, net/minecraft/server/EntityMinecart, net/minecraft/server/EntityMonster, net/minecraft/server/EntityMushroomCow, net/minecraft/server/EntityOcelot, net/minecraft/server/EntityPainting, net/minecraft/server/EntityPig, net/minecraft/server/EntityPigZombie, net/minecraft/server/EntityPlayer, net/minecraft/server/EntityPotion, net/minecraft/server/EntityProjectile, net/minecraft/server/EntitySenses, net/minecraft/server/EntitySheep, net/minecraft/server/EntitySilverfish, net/minecraft/server/EntitySkeleton, net/minecraft/server/EntitySlime, net/minecraft/server/EntitySmallFireball, net/minecraft/server/EntitySnowball, net/minecraft/server/EntitySnowman, net/minecraft/server/EntitySpider, net/minecraft/server/EntitySquid, net/minecraft/server/EntityTNTPrimed, net/minecraft/server/EntityTameableAnimal, net/minecraft/server/EntityThrownExpBottle, net/minecraft/server/EntityTracker, net/minecraft/server/EntityTrackerEntry, net/minecraft/server/EntityTypes, net/minecraft/server/EntityVillager, net/minecraft/server/EntityWaterAnimal, net/minecraft/server/EntityWeather, net/minecraft/server/EntityWeatherLighting, net/minecraft/server/EntityWolf, net/minecraft/server/EntityZombie, net/minecraft/server/EnumAnimation, net/minecraft/server/EnumArmorMaterial, net/minecraft/server/EnumArt, net/minecraft/server/EnumBedResult, net/minecraft/server/EnumCreatureType, net/minecraft/server/EnumMobType, net/minecraft/server/EnumMovingObjectType, net/minecraft/server/EnumSkyBlock, net/minecraft/server/EnumToolMaterial, net/minecraft/server/Explosion, net/minecraft/server/Facing, net/minecraft/server/FileIOThread, net/minecraft/server/FoodMetaData, net/minecraft/server/FurnaceRecipes, net/minecraft/server/GenLayer, net/minecraft/server/GenLayerBiome, net/minecraft/server/GenLayerIcePlains, net/minecraft/server/GenLayerIsland, net/minecraft/server/GenLayerMushroomIsland, net/minecraft/server/GenLayerMushroomShore, net/minecraft/server/GenLayerRegionHills, net/minecraft/server/GenLayerRiver, net/minecraft/server/GenLayerRiverInit, net/minecraft/server/GenLayerRiverMix, net/minecraft/server/GenLayerSmooth, net/minecraft/server/GenLayerSwampRivers, net/minecraft/server/GenLayerZoom, net/minecraft/server/GenLayerZoomFuzzy, net/minecraft/server/GenLayerZoomVoronoi, net/minecraft/server/GuiLogFormatter, net/minecraft/server/GuiLogOutputHandler, net/minecraft/server/GuiStatsComponent, net/minecraft/server/GuiStatsListener, net/minecraft/server/HttpUtilities, net/minecraft/server/IAnimal, net/minecraft/server/IAsyncChunkSaver, net/minecraft/server/IBlockAccess, net/minecraft/server/IChunkLoader, net/minecraft/server/IChunkProvider, net/minecraft/server/ICommandListener, net/minecraft/server/ICrafting, net/minecraft/server/IDataManager, net/minecraft/server/IInventory, net/minecraft/server/IInventoryListener, net/minecraft/server/IMinecraftServer, net/minecraft/server/IMonster, net/minecraft/server/IProgressUpdate, net/minecraft/server/IUpdatePlayerListBox, net/minecraft/server/IWorldAccess, net/minecraft/server/InstantMobEffect, net/minecraft/server/IntCache, net/minecraft/server/IntHashMap, net/minecraft/server/IntHashMapEntry, net/minecraft/server/InventoryCraftResult, net/minecraft/server/InventoryCrafting, net/minecraft/server/InventoryLargeChest, net/minecraft/server/Item, net/minecraft/server/ItemArmor, net/minecraft/server/ItemAxe, net/minecraft/server/ItemBed, net/minecraft/server/ItemBlock, net/minecraft/server/ItemBoat, net/minecraft/server/ItemBow, net/minecraft/server/ItemBucket, net/minecraft/server/ItemCloth, net/minecraft/server/ItemCoal, net/minecraft/server/ItemColoredBlock, net/minecraft/server/ItemDoor, net/minecraft/server/ItemDye, net/minecraft/server/ItemEgg, net/minecraft/server/ItemEnderEye, net/minecraft/server/ItemEnderPearl, net/minecraft/server/ItemExpBottle, net/minecraft/server/ItemFireball, net/minecraft/server/ItemFishingRod, net/minecraft/server/ItemFlintAndSteel, net/minecraft/server/ItemFood, net/minecraft/server/ItemGlassBottle, net/minecraft/server/ItemGoldenApple, net/minecraft/server/ItemHoe, net/minecraft/server/ItemInWorldManager, net/minecraft/server/ItemLeaves, net/minecraft/server/ItemMilkBucket, net/minecraft/server/ItemMinecart, net/minecraft/server/ItemMonsterEgg, net/minecraft/server/ItemPainting, net/minecraft/server/ItemPickaxe, net/minecraft/server/ItemPiston, net/minecraft/server/ItemPotion, net/minecraft/server/ItemRecord, net/minecraft/server/ItemRedstone, net/minecraft/server/ItemReed, net/minecraft/server/ItemSaddle, net/minecraft/server/ItemSapling, net/minecraft/server/ItemSeeds, net/minecraft/server/ItemShears, net/minecraft/server/ItemSign, net/minecraft/server/ItemSnowball, net/minecraft/server/ItemSoup, net/minecraft/server/ItemSpade, net/minecraft/server/ItemStack, net/minecraft/server/ItemStep, net/minecraft/server/ItemSword, net/minecraft/server/ItemTool, net/minecraft/server/ItemWaterLily, net/minecraft/server/ItemWithAuxData, net/minecraft/server/ItemWorldMap, net/minecraft/server/ItemWorldMapBase, net/minecraft/server/LayerIsland, net/minecraft/server/LocaleI18n, net/minecraft/server/LocaleLanguage, net/minecraft/server/LongHashMap, net/minecraft/server/LongHashMapEntry, net/minecraft/server/MLProp, net/minecraft/server/Material, net/minecraft/server/MaterialDecoration, net/minecraft/server/MaterialGas, net/minecraft/server/MaterialLiquid, net/minecraft/server/MaterialMapColor, net/minecraft/server/MaterialPortal, net/minecraft/server/MaterialWeb, net/minecraft/server/MathHelper, net/minecraft/server/MethodProfiler, net/minecraft/server/MinecartTrackLogic, net/minecraft/server/MinecraftServer, net/minecraft/server/MinecraftServer$1, net/minecraft/server/MobEffect, net/minecraft/server/MobEffectList, net/minecraft/server/ModLoader, net/minecraft/server/MojangStatisticsGenerator, net/minecraft/server/MojangStatisticsThread, net/minecraft/server/MonsterEggInfo, net/minecraft/server/MonsterType, net/minecraft/server/MovingObjectPosition, net/minecraft/server/NBTBase, net/minecraft/server/NBTCompressedStreamTools, net/minecraft/server/NBTTagByte, net/minecraft/server/NBTTagByteArray, net/minecraft/server/NBTTagCompound, net/minecraft/server/NBTTagDouble, net/minecraft/server/NBTTagEnd, net/minecraft/server/NBTTagFloat, net/minecraft/server/NBTTagInt, net/minecraft/server/NBTTagIntArray, net/minecraft/server/NBTTagList, net/minecraft/server/NBTTagLong, net/minecraft/server/NBTTagShort, net/minecraft/server/NBTTagString, net/minecraft/server/NPC, net/minecraft/server/Navigation, net/minecraft/server/NetHandler, net/minecraft/server/NetLoginHandler, net/minecraft/server/NetServerHandler, net/minecraft/server/NetServerHandler$1, net/minecraft/server/NetworkAcceptThread, net/minecraft/server/NetworkListenThread, net/minecraft/server/NetworkManager, net/minecraft/server/NetworkMasterThread, net/minecraft/server/NetworkMonitorThread, net/minecraft/server/NetworkReaderThread, net/minecraft/server/NetworkWriterThread, net/minecraft/server/NextTickListEntry, net/minecraft/server/NibbleArray, net/minecraft/server/NoiseGenerator, net/minecraft/server/NoiseGeneratorOctaves, net/minecraft/server/NoiseGeneratorPerlin, net/minecraft/server/OldChunk, net/minecraft/server/OldChunkLoader, net/minecraft/server/OldNibbleArray, net/minecraft/server/Packet, net/minecraft/server/Packet0KeepAlive, net/minecraft/server/Packet100OpenWindow, net/minecraft/server/Packet101CloseWindow, net/minecraft/server/Packet102WindowClick, net/minecraft/server/Packet103SetSlot, net/minecraft/server/Packet104WindowItems, net/minecraft/server/Packet105CraftProgressBar, net/minecraft/server/Packet106Transaction, net/minecraft/server/Packet107SetCreativeSlot, net/minecraft/server/Packet108ButtonClick, net/minecraft/server/Packet10Flying, net/minecraft/server/Packet11PlayerPosition, net/minecraft/server/Packet12PlayerLook, net/minecraft/server/Packet130UpdateSign, net/minecraft/server/Packet131ItemData, net/minecraft/server/Packet132TileEntityData, net/minecraft/server/Packet13PlayerLookMove, net/minecraft/server/Packet14BlockDig, net/minecraft/server/Packet15Place, net/minecraft/server/Packet16BlockItemSwitch, net/minecraft/server/Packet17EntityLocationAction, net/minecraft/server/Packet18ArmAnimation, net/minecraft/server/Packet19EntityAction, net/minecraft/server/Packet1Login, net/minecraft/server/Packet200Statistic, net/minecraft/server/Packet201PlayerInfo, net/minecraft/server/Packet202Abilities, net/minecraft/server/Packet20NamedEntitySpawn, net/minecraft/server/Packet21PickupSpawn, net/minecraft/server/Packet22Collect, net/minecraft/server/Packet23VehicleSpawn, net/minecraft/server/Packet24MobSpawn, net/minecraft/server/Packet250CustomPayload, net/minecraft/server/Packet254GetInfo, net/minecraft/server/Packet255KickDisconnect, net/minecraft/server/Packet25EntityPainting, net/minecraft/server/Packet26AddExpOrb, net/minecraft/server/Packet28EntityVelocity, net/minecraft/server/Packet29DestroyEntity, net/minecraft/server/Packet2Handshake, net/minecraft/server/Packet30Entity, net/minecraft/server/Packet31RelEntityMove, net/minecraft/server/Packet32EntityLook, net/minecraft/server/Packet33RelEntityMoveLook, net/minecraft/server/Packet34EntityTeleport, net/minecraft/server/Packet35EntityHeadRotation, net/minecraft/server/Packet38EntityStatus, net/minecraft/server/Packet39AttachEntity, net/minecraft/server/Packet3Chat, net/minecraft/server/Packet40EntityMetadata, net/minecraft/server/Packet41MobEffect, net/minecraft/server/Packet42RemoveMobEffect, net/minecraft/server/Packet43SetExperience, net/minecraft/server/Packet4UpdateTime, net/minecraft/server/Packet50PreChunk, net/minecraft/server/Packet51MapChunk, net/minecraft/server/Packet52MultiBlockChange, net/minecraft/server/Packet53BlockChange, net/minecraft/server/Packet54PlayNoteBlock, net/minecraft/server/Packet5EntityEquipment, net/minecraft/server/Packet60Explosion, net/minecraft/server/Packet61WorldEvent, net/minecraft/server/Packet6SpawnPosition, net/minecraft/server/Packet70Bed, net/minecraft/server/Packet71Weather, net/minecraft/server/Packet7UseEntity, net/minecraft/server/Packet8UpdateHealth, net/minecraft/server/Packet9Respawn, net/minecraft/server/PacketCounter, net/minecraft/server/Path, net/minecraft/server/PathEntity, net/minecraft/server/PathPoint, net/minecraft/server/Pathfinder, net/minecraft/server/PathfinderGoal, net/minecraft/server/PathfinderGoalArrowAttack, net/minecraft/server/PathfinderGoalAvoidPlayer, net/minecraft/server/PathfinderGoalBeg, net/minecraft/server/PathfinderGoalBreakDoor, net/minecraft/server/PathfinderGoalBreed, net/minecraft/server/PathfinderGoalDefendVillage, net/minecraft/server/PathfinderGoalDoorInteract, net/minecraft/server/PathfinderGoalEatTile, net/minecraft/server/PathfinderGoalFleeSun, net/minecraft/server/PathfinderGoalFloat, net/minecraft/server/PathfinderGoalFollowOwner, net/minecraft/server/PathfinderGoalFollowParent, net/minecraft/server/PathfinderGoalHurtByTarget, net/minecraft/server/PathfinderGoalInteract, net/minecraft/server/PathfinderGoalJumpOnBlock, net/minecraft/server/PathfinderGoalLeapAtTarget, net/minecraft/server/PathfinderGoalLookAtPlayer, net/minecraft/server/PathfinderGoalMakeLove, net/minecraft/server/PathfinderGoalMeleeAttack, net/minecraft/server/PathfinderGoalMoveIndoors, net/minecraft/server/PathfinderGoalMoveThroughVillage, net/minecraft/server/PathfinderGoalMoveTowardsRestriction, net/minecraft/server/PathfinderGoalMoveTowardsTarget, net/minecraft/server/PathfinderGoalNearestAttackableTarget, net/minecraft/server/PathfinderGoalOfferFlower, net/minecraft/server/PathfinderGoalOpenDoor, net/minecraft/server/PathfinderGoalOwnerHurtByTarget, net/minecraft/server/PathfinderGoalOwnerHurtTarget, net/minecraft/server/PathfinderGoalOzelotAttack, net/minecraft/server/PathfinderGoalPanic, net/minecraft/server/PathfinderGoalPlay, net/minecraft/server/PathfinderGoalRandomLookaround, net/minecraft/server/PathfinderGoalRandomStroll, net/minecraft/server/PathfinderGoalRandomTargetNonTamed, net/minecraft/server/PathfinderGoalRestrictOpenDoor, net/minecraft/server/PathfinderGoalRestrictSun, net/minecraft/server/PathfinderGoalSelector, net/minecraft/server/PathfinderGoalSelectorItem, net/minecraft/server/PathfinderGoalSit, net/minecraft/server/PathfinderGoalSwell, net/minecraft/server/PathfinderGoalTakeFlower, net/minecraft/server/PathfinderGoalTarget, net/minecraft/server/PathfinderGoalTempt, net/minecraft/server/PendingChunkToSave, net/minecraft/server/PlayerAbilities, net/minecraft/server/PlayerFileData, net/minecraft/server/PlayerInstance, net/minecraft/server/PlayerInventory, net/minecraft/server/PlayerListBox, net/minecraft/server/PlayerManager, net/minecraft/server/PlayerManager$1, net/minecraft/server/PortalTravelAgent, net/minecraft/server/PotionBrewer, net/minecraft/server/PropertyManager, net/minecraft/server/RandomPositionGenerator, net/minecraft/server/RecipeIngots, net/minecraft/server/RecipeSorter, net/minecraft/server/RecipesArmor, net/minecraft/server/RecipesCrafting, net/minecraft/server/RecipesDyes, net/minecraft/server/RecipesFood, net/minecraft/server/RecipesTools, net/minecraft/server/RecipesWeapons, net/minecraft/server/RedstoneUpdateInfo, net/minecraft/server/RegionFile, net/minecraft/server/RegionFileCache, net/minecraft/server/RemoteConnectionThread, net/minecraft/server/RemoteControlCommandListener, net/minecraft/server/RemoteControlListener, net/minecraft/server/RemoteControlSession, net/minecraft/server/RemoteStatusChallenge, net/minecraft/server/RemoteStatusListener, net/minecraft/server/RemoteStatusReply, net/minecraft/server/SecondaryWorldServer, net/minecraft/server/ServerCommand, net/minecraft/server/ServerConfigurationManager, net/minecraft/server/ServerGUI, net/minecraft/server/ServerGuiCommandListener, net/minecraft/server/ServerGuiFocusAdapter, net/minecraft/server/ServerNBTManager, net/minecraft/server/ServerWindowAdapter, net/minecraft/server/ShapedRecipes, net/minecraft/server/ShapelessRecipes, net/minecraft/server/SharedConstants, net/minecraft/server/SidedProxy, net/minecraft/server/Slot, net/minecraft/server/SlotArmor, net/minecraft/server/SlotBrewing, net/minecraft/server/SlotEnchant, net/minecraft/server/SlotPotionBottle, net/minecraft/server/SlotResult, net/minecraft/server/SlotResult2, net/minecraft/server/SpawnerCreature, net/minecraft/server/SpawnerCreature$1, net/minecraft/server/SpawnerCreature$ChunkEntry, net/minecraft/server/Statistic, net/minecraft/server/StatisticList, net/minecraft/server/StatusChallengeUtils, net/minecraft/server/StepSound, net/minecraft/server/StepSoundSand, net/minecraft/server/StepSoundStone, net/minecraft/server/StructureBoundingBox, net/minecraft/server/StructureGenerator, net/minecraft/server/StructurePiece, net/minecraft/server/StructurePieceBlockSelector, net/minecraft/server/StructurePieceTreasure, net/minecraft/server/StructureStart, net/minecraft/server/ThreadCommandReader, net/minecraft/server/ThreadLoginVerifier, net/minecraft/server/ThreadServerApplication, net/minecraft/server/ThreadSleepForever, net/minecraft/server/TileEntity, net/minecraft/server/TileEntityBrewingStand, net/minecraft/server/TileEntityChest, net/minecraft/server/TileEntityDispenser, net/minecraft/server/TileEntityEnchantTable, net/minecraft/server/TileEntityEnderPortal, net/minecraft/server/TileEntityFurnace, net/minecraft/server/TileEntityMobSpawner, net/minecraft/server/TileEntityNote, net/minecraft/server/TileEntityPiston, net/minecraft/server/TileEntityRecordPlayer, net/minecraft/server/TileEntitySign, net/minecraft/server/TimeCounter, net/minecraft/server/UnknownCounter, net/minecraft/server/Vec3D, net/minecraft/server/Village, net/minecraft/server/VillageAgressor, net/minecraft/server/VillageCollection, net/minecraft/server/VillageDoor, net/minecraft/server/VillageSiege, net/minecraft/server/WatchableObject, net/minecraft/server/WeightedRandom, net/minecraft/server/WeightedRandomChoice, net/minecraft/server/World, net/minecraft/server/WorldChunkManager, net/minecraft/server/WorldChunkManagerHell, net/minecraft/server/WorldConlictException, net/minecraft/server/WorldData, net/minecraft/server/WorldGenBase, net/minecraft/server/WorldGenBigTree, net/minecraft/server/WorldGenCactus, net/minecraft/server/WorldGenCanyon, net/minecraft/server/WorldGenCaves, net/minecraft/server/WorldGenCavesHell, net/minecraft/server/WorldGenClay, net/minecraft/server/WorldGenDeadBush, net/minecraft/server/WorldGenDesertWell, net/minecraft/server/WorldGenDungeons, net/minecraft/server/WorldGenEnder, net/minecraft/server/WorldGenFire, net/minecraft/server/WorldGenFlowers, net/minecraft/server/WorldGenForest, net/minecraft/server/WorldGenGrass, net/minecraft/server/WorldGenGroundBush, net/minecraft/server/WorldGenHellLava, net/minecraft/server/WorldGenHugeMushroom, net/minecraft/server/WorldGenLakes, net/minecraft/server/WorldGenLightStone1, net/minecraft/server/WorldGenLightStone2, net/minecraft/server/WorldGenLiquids, net/minecraft/server/WorldGenMegaTree, net/minecraft/server/WorldGenMinable, net/minecraft/server/WorldGenMineshaft, net/minecraft/server/WorldGenMineshaftCorridor, net/minecraft/server/WorldGenMineshaftCross, net/minecraft/server/WorldGenMineshaftPieces, net/minecraft/server/WorldGenMineshaftRoom, net/minecraft/server/WorldGenMineshaftStairs, net/minecraft/server/WorldGenMineshaftStart, net/minecraft/server/WorldGenNether, net/minecraft/server/WorldGenNetherPiece, net/minecraft/server/WorldGenNetherPiece1, net/minecraft/server/WorldGenNetherPiece10, net/minecraft/server/WorldGenNetherPiece11, net/minecraft/server/WorldGenNetherPiece12, net/minecraft/server/WorldGenNetherPiece13, net/minecraft/server/WorldGenNetherPiece14, net/minecraft/server/WorldGenNetherPiece15, net/minecraft/server/WorldGenNetherPiece2, net/minecraft/server/WorldGenNetherPiece3, net/minecraft/server/WorldGenNetherPiece4, net/minecraft/server/WorldGenNetherPiece5, net/minecraft/server/WorldGenNetherPiece6, net/minecraft/server/WorldGenNetherPiece7, net/minecraft/server/WorldGenNetherPiece8, net/minecraft/server/WorldGenNetherPiece9, net/minecraft/server/WorldGenNetherPieceWeight, net/minecraft/server/WorldGenNetherPieces, net/minecraft/server/WorldGenNetherStart, net/minecraft/server/WorldGenPumpkin, net/minecraft/server/WorldGenReed, net/minecraft/server/WorldGenSand, net/minecraft/server/WorldGenStronghold, net/minecraft/server/WorldGenStrongholdCorridor, net/minecraft/server/WorldGenStrongholdCrossing, net/minecraft/server/WorldGenStrongholdDoorType, net/minecraft/server/WorldGenStrongholdLeftTurn, net/minecraft/server/WorldGenStrongholdLibrary, net/minecraft/server/WorldGenStrongholdPiece, net/minecraft/server/WorldGenStrongholdPiece2, net/minecraft/server/WorldGenStrongholdPieceWeight, net/minecraft/server/WorldGenStrongholdPieceWeight2, net/minecraft/server/WorldGenStrongholdPieceWeight3, net/minecraft/server/WorldGenStrongholdPieces, net/minecraft/server/WorldGenStrongholdPortalRoom, net/minecraft/server/WorldGenStrongholdPrison, net/minecraft/server/WorldGenStrongholdRightTurn, net/minecraft/server/WorldGenStrongholdRoomCrossing, net/minecraft/server/WorldGenStrongholdStairs, net/minecraft/server/WorldGenStrongholdStairs2, net/minecraft/server/WorldGenStrongholdStairsStraight, net/minecraft/server/WorldGenStrongholdStart, net/minecraft/server/WorldGenStrongholdStones, net/minecraft/server/WorldGenStrongholdStraight, net/minecraft/server/WorldGenStrongholdUnknown, net/minecraft/server/WorldGenSwampTree, net/minecraft/server/WorldGenTaiga1, net/minecraft/server/WorldGenTaiga2, net/minecraft/server/WorldGenTrees, net/minecraft/server/WorldGenVillage, net/minecraft/server/WorldGenVillageBigFarm, net/minecraft/server/WorldGenVillageBlacksmith, net/minecraft/server/WorldGenVillageButcher, net/minecraft/server/WorldGenVillageFarm, net/minecraft/server/WorldGenVillageHouse, net/minecraft/server/WorldGenVillageHouse2, net/minecraft/server/WorldGenVillageHut, net/minecraft/server/WorldGenVillageLibrary, net/minecraft/server/WorldGenVillageLight, net/minecraft/server/WorldGenVillagePiece, net/minecraft/server/WorldGenVillagePieceWeight, net/minecraft/server/WorldGenVillagePieces, net/minecraft/server/WorldGenVillageRoad, net/minecraft/server/WorldGenVillageRoadPiece, net/minecraft/server/WorldGenVillageStart, net/minecraft/server/WorldGenVillageStartPiece, net/minecraft/server/WorldGenVillageTemple, net/minecraft/server/WorldGenVillageWell, net/minecraft/server/WorldGenVines, net/minecraft/server/WorldGenWaterLily, net/minecraft/server/WorldGenerator, net/minecraft/server/WorldLoader, net/minecraft/server/WorldLoaderServer, net/minecraft/server/WorldManager, net/minecraft/server/WorldMap, net/minecraft/server/WorldMapBase, net/minecraft/server/WorldMapCollection, net/minecraft/server/WorldMapDecoration, net/minecraft/server/WorldMapHumanTracker, net/minecraft/server/WorldNBTStorage, net/minecraft/server/WorldProvider, net/minecraft/server/WorldProviderHell, net/minecraft/server/WorldProviderNormal, net/minecraft/server/WorldProviderTheEnd, net/minecraft/server/WorldServer, net/minecraft/server/WorldSettings, net/minecraft/server/WorldType, net/minecraft/server/mod_MinecraftForge, net/minecraft/src/BiomeGenBase, net/minecraft/src/Block, net/minecraft/src/Entity, net/minecraft/src/EntityLiving, net/minecraft/src/EnumCreatureType, net/minecraft/src/IRecipe, net/minecraft/src/ItemBlock, net/minecraft/src/ItemStack, net/minecraft/src/TileEntity; whichever is installed last wins |
| CraftBukkit r5.0 / CraftGuide 1.5.0 | Both default to item ID 259, 268-269, 277, 286, 295, 306, 315 |
| CraftBukkit r5.0 / Crafting Table III b1.2 | Both default to item ID 356 |
| CraftBukkit r5.0 / Dr O's Modpack 2 | Both default to item ID 344 |
| CraftBukkit r5.0 / Editable Signs 41 | Both default to block ID 63, 68 |
| CraftBukkit r5.0 / Editable Signs 42 | Both default to block ID 63, 68 |
| CraftBukkit r5.0 / Editable Signs 43 | Both default to block ID 63, 68 |
| CraftBukkit r5.0 / Editable Signs 44 | Both default to block ID 63, 68 |
| CraftBukkit r5.0 / Editable Signs 45 | Both default to block ID 63, 68 |
| CraftBukkit r5.0 / Editable Signs unversioned | Both default to block ID 63, 68 |
| CraftBukkit r5.0 / Editable Signs unversioned-mc1.2.5 | Both default to block ID 63, 68 |
| CraftBukkit r5.0 / Elemental Crystals 0.1 | Both default to item ID 385 |
| CraftBukkit r5.0 / Enchanting Plus 1.0b | Both default to block ID 116 |
| CraftBukkit r5.0 / Ender Gem unversioned | Both default to item ID 2259 |
| CraftBukkit r5.0 / Evilminecraft 0.666-b547 | Both default to block ID 4, 48 |
| CraftBukkit r5.0 / Evilminecraft 0.666-b547 | Both default to item ID 347 |
| CraftBukkit r5.0 / FarmCraftory 1.6.6 | Both default to block ID 60 |
| CraftBukkit r5.0 / FishCraftory 2.0.1 | Both default to item ID 290-294 |
| CraftBukkit r5.0 / Forestry 1 | Both default to item ID 271, 301, 381 |
| CraftBukkit r5.0 / Forestry 1.4.8.0 | Both default to item ID 271, 301, 381 |
| CraftBukkit r5.0 / Forestry 1.4.8.4 | Both default to item ID 271, 301, 381 |
| CraftBukkit r5.0 / Forestry 1.4.8.6 | Both default to item ID 271, 301, 381 |
| CraftBukkit r5.0 / Forestry 1.4.8.6-bc2 | Both default to item ID 271, 301, 381 |
| CraftBukkit r5.0 / Forestry 1.4.8.6-mc1.2.5 | Both default to item ID 271, 301, 381 |
| CraftBukkit r5.0 / Forestry 1.4.8.7-bc2 | Both default to item ID 271, 301, 381 |
| CraftBukkit r5.0 / Forestry 1.4.9.13 | Both default to item ID 271, 301, 381 |
| CraftBukkit r5.0 / Glorite 1.1 | Both default to item ID 2256-2260 |
| CraftBukkit r5.0 / Goblins Mod 3.9.1 | Both default to item ID 348-369 |
| CraftBukkit r5.0 / Lego Mod 1 | Both default to item ID 2256-2257 |
| CraftBukkit r5.0 / LOTR MOD unversioned | Both default to item ID 297 |
| CraftBukkit r5.0 / MineColony rc19 | Both default to block ID 97-103, 105-109 |
| CraftBukkit r5.0 / MineColony rc20 | Both default to block ID 97-103, 105-110 |
| CraftBukkit r5.0 / MineFactory Reloaded 1.5.3 | Both default to block ID 124 |
| CraftBukkit r5.0 / MineFactory Reloaded 1.5.3-mc1.2.5 | Both default to block ID 124 |
| CraftBukkit r5.0 / Mini Tools unversioned | Both default to item ID 2261-2266 |
| CraftBukkit r5.0 / Mo' Zombies 2.0.2 | Both default to block ID 12-13 |
| CraftBukkit r5.0 / Mo' Zombies 2.0.2 | Both contain Minecraft class net/minecraft/server/MinecraftServer; whichever is installed last wins |
| CraftBukkit r5.0 / ModLoaderMP 1 | Both contain Minecraft class net/minecraft/server/MinecraftServer; whichever is installed last wins |
| CraftBukkit r5.0 / More Pistons 1.0-mc1.2.5 | Both contain Minecraft class net/minecraft/server/BlockPiston; whichever is installed last wins |
| CraftBukkit r5.0 / MoreCreative 2.5 | Both default to item ID 257-281, 283-289, 291, 293-310, 312-314, 316-317, 321-323, 325-326, 328-329, 332-338, 340-347, 351-359, 362-370, 372, 375-379 |
| CraftBukkit r5.0 / MorePaintingsXtremeEdition 1.2.4 | Both default to item ID 321 |
| CraftBukkit r5.0 / MorePaintingsXtremeEdition 1.2.5 | Both default to item ID 321 |
| CraftBukkit r5.0 / Mystcraft 0.9.1.02 | Both contain Minecraft class net/minecraft/server/ChunkProviderServer, net/minecraft/server/EntityItem, net/minecraft/server/EntityPlayer, net/minecraft/server/ItemWorldMap, net/minecraft/server/MinecraftServer, net/minecraft/server/MinecraftServer$1, net/minecraft/server/NetServerHandler, net/minecraft/server/World, net/minecraft/server/WorldMap, net/minecraft/server/WorldProvider; whichever is installed last wins |
| CraftBukkit r5.0 / Railcraft 5.3.3 | Both default to block ID 85 |
| CraftBukkit r5.0 / Railcraft 5.4.7 | Both default to block ID 85 |
| CraftBukkit r5.0 / Railcraft 5.4.7b | Both default to block ID 85 |
| CraftBukkit r5.0 / Railcraft 6.0.0pre25 | Both default to block ID 85 |
| CraftBukkit r5.0 / SeasonCraftory 0.8.5 | Both default to block ID 2, 18, 78-79 |
| CraftBukkit r5.0 / Single Player Commands 3.2.2 | Both default to block ID 51 |
| CraftBukkit r5.0 / Spooncraft Mod 1.0 | Both default to item ID 2256-2260 |
| CraftBukkit r5.0 / TerraFirmaCraft b2-build48g | Both default to block ID 5-6, 17-18, 31, 37-40, 53-54, 58-59, 78-79, 83, 106 |
| CraftBukkit r5.0 / TerraFirmaCraft b2-build48g | Both default to item ID 280, 297, 319-320, 344, 349-351, 363-366 |
| CraftBukkit r5.0 / TerraFirmaCraft b2-build48g | Both contain Minecraft class net/minecraft/server/MinecraftServer; whichever is installed last wins |
| CraftBukkit r5.0 / The Legend of Notch beta1031 | Both default to item ID 267-268, 272, 276, 283 |
| CraftBukkit r5.0 / ThrowableSlimeballs unversioned | Both default to item ID 341 |
| CraftBukkit r5.0 / Throwing Bricks Mod 1.0 | Both default to item ID 336 |
| CraftBukkit r5.0 / Tools Plus 1.0 | Both default to item ID 2256-2262 |
| CraftBukkit r5.0 / Treecapitator 1.2.5.e | Both default to block ID 17 |
| CraftBukkit r5.0 / Treecapitator 1.2.5.h | Both default to block ID 17 |
| CraftBukkit r5.0 / Treecapitator unversioned | Both default to block ID 17 |
| CraftBukkit r5.0 / TreeFeller 1.3 | Both default to block ID 17 |
| CraftBukkit r5.0 / VisBees 1.4.8.3.r1 | Both default to item ID 256 |
| CraftBukkit r5.0 / WorldEditCUI unversioned | Both default to block ID 51 |
| CraftBukkit r5.0 / Zeppelin 0.30 | Both default to block ID 7 |
| CraftBukkit r5.0 / Zeppelin 0.31 | Both default to block ID 7 |
| CraftBukkit r5.1 / CraftBukkit with Forge (MCPC) r4.1 | Both default to block ID 1-34, 36-124 |
| CraftBukkit r5.1 / CraftBukkit with Forge (MCPC) r4.1 | Both default to item ID 256-385, 2256-2266 |
| CraftBukkit r5.1 / CraftBukkit with Forge (MCPC) r4.1 | Both contain Minecraft class net/minecraft/server/Achievement, net/minecraft/server/AchievementList, net/minecraft/server/AchievementMap, net/minecraft/server/AxisAlignedBB, net/minecraft/server/BiomeBase, net/minecraft/server/BiomeBeach, net/minecraft/server/BiomeBigHills, net/minecraft/server/BiomeCache, net/minecraft/server/BiomeCacheBlock, net/minecraft/server/BiomeDecorator, net/minecraft/server/BiomeDesert, net/minecraft/server/BiomeForest, net/minecraft/server/BiomeHell, net/minecraft/server/BiomeIcePlains, net/minecraft/server/BiomeJungle, net/minecraft/server/BiomeMeta, net/minecraft/server/BiomeMushrooms, net/minecraft/server/BiomeOcean, net/minecraft/server/BiomePlains, net/minecraft/server/BiomeRiver, net/minecraft/server/BiomeSwamp, net/minecraft/server/BiomeTaiga, net/minecraft/server/BiomeTheEnd, net/minecraft/server/BiomeTheEndDecorator, net/minecraft/server/Block, net/minecraft/server/BlockBed, net/minecraft/server/BlockBloodStone, net/minecraft/server/BlockBookshelf, net/minecraft/server/BlockBrewingStand, net/minecraft/server/BlockButton, net/minecraft/server/BlockCactus, net/minecraft/server/BlockCake, net/minecraft/server/BlockCauldron, net/minecraft/server/BlockChest, net/minecraft/server/BlockClay, net/minecraft/server/BlockCloth, net/minecraft/server/BlockContainer, net/minecraft/server/BlockCrops, net/minecraft/server/BlockDeadBush, net/minecraft/server/BlockDiode, net/minecraft/server/BlockDirectional, net/minecraft/server/BlockDirt, net/minecraft/server/BlockDispenser, net/minecraft/server/BlockDoor, net/minecraft/server/BlockDragonEgg, net/minecraft/server/BlockEnchantmentTable, net/minecraft/server/BlockEnderPortal, net/minecraft/server/BlockEnderPortalFrame, net/minecraft/server/BlockFence, net/minecraft/server/BlockFenceGate, net/minecraft/server/BlockFire, net/minecraft/server/BlockFlower, net/minecraft/server/BlockFlowing, net/minecraft/server/BlockFluids, net/minecraft/server/BlockFurnace, net/minecraft/server/BlockGlass, net/minecraft/server/BlockGrass, net/minecraft/server/BlockGravel, net/minecraft/server/BlockHalfTransparant, net/minecraft/server/BlockHugeMushroom, net/minecraft/server/BlockIce, net/minecraft/server/BlockJukeBox, net/minecraft/server/BlockLadder, net/minecraft/server/BlockLeaves, net/minecraft/server/BlockLever, net/minecraft/server/BlockLightStone, net/minecraft/server/BlockLockedChest, net/minecraft/server/BlockLog, net/minecraft/server/BlockLongGrass, net/minecraft/server/BlockMelon, net/minecraft/server/BlockMinecartDetector, net/minecraft/server/BlockMinecartTrack, net/minecraft/server/BlockMobSpawner, net/minecraft/server/BlockMonsterEggs, net/minecraft/server/BlockMushroom, net/minecraft/server/BlockMycel, net/minecraft/server/BlockNetherWart, net/minecraft/server/BlockNote, net/minecraft/server/BlockObsidian, net/minecraft/server/BlockOre, net/minecraft/server/BlockOreBlock, net/minecraft/server/BlockPiston, net/minecraft/server/BlockPistonExtension, net/minecraft/server/BlockPistonMoving, net/minecraft/server/BlockPortal, net/minecraft/server/BlockPressurePlate, net/minecraft/server/BlockPumpkin, net/minecraft/server/BlockRedstoneLamp, net/minecraft/server/BlockRedstoneOre, net/minecraft/server/BlockRedstoneTorch, net/minecraft/server/BlockRedstoneWire, net/minecraft/server/BlockReed, net/minecraft/server/BlockSand, net/minecraft/server/BlockSandStone, net/minecraft/server/BlockSapling, net/minecraft/server/BlockSapling$TreeGenerator, net/minecraft/server/BlockSign, net/minecraft/server/BlockSlowSand, net/minecraft/server/BlockSmoothBrick, net/minecraft/server/BlockSnow, net/minecraft/server/BlockSnowBlock, net/minecraft/server/BlockSoil, net/minecraft/server/BlockSponge, net/minecraft/server/BlockStairs, net/minecraft/server/BlockStationary, net/minecraft/server/BlockStem, net/minecraft/server/BlockStep, net/minecraft/server/BlockStone, net/minecraft/server/BlockTNT, net/minecraft/server/BlockThinFence, net/minecraft/server/BlockTorch, net/minecraft/server/BlockTransparant, net/minecraft/server/BlockTrapdoor, net/minecraft/server/BlockVine, net/minecraft/server/BlockWaterLily, net/minecraft/server/BlockWeb, net/minecraft/server/BlockWood, net/minecraft/server/BlockWorkbench, net/minecraft/server/Chunk, net/minecraft/server/ChunkBuffer, net/minecraft/server/ChunkCache, net/minecraft/server/ChunkCoordIntPair, net/minecraft/server/ChunkCoordinates, net/minecraft/server/ChunkFilenameFilter, net/minecraft/server/ChunkPosition, net/minecraft/server/ChunkProviderFlat, net/minecraft/server/ChunkProviderGenerate, net/minecraft/server/ChunkProviderHell, net/minecraft/server/ChunkProviderLoadOrGenerate, net/minecraft/server/ChunkProviderServer, net/minecraft/server/ChunkProviderTheEnd, net/minecraft/server/ChunkRegionLoader, net/minecraft/server/ChunkSection, net/minecraft/server/ConsoleCommandHandler, net/minecraft/server/ConsoleLogFormatter, net/minecraft/server/ConsoleLogManager, net/minecraft/server/Container, net/minecraft/server/ContainerBrewingStand, net/minecraft/server/ContainerChest, net/minecraft/server/ContainerDispenser, net/minecraft/server/ContainerEnchantTable, net/minecraft/server/ContainerEnchantTableInventory, net/minecraft/server/ContainerEnchantTableSubcontainer, net/minecraft/server/ContainerFurnace, net/minecraft/server/ContainerPlayer, net/minecraft/server/ContainerWorkbench, net/minecraft/server/ControllerJump, net/minecraft/server/ControllerLook, net/minecraft/server/ControllerMove, net/minecraft/server/ConvertProgressUpdater, net/minecraft/server/Convertable, net/minecraft/server/Counter, net/minecraft/server/CounterStatistic, net/minecraft/server/CraftingManager, net/minecraft/server/CraftingRecipe, net/minecraft/server/CraftingStatistic, net/minecraft/server/DamageSource, net/minecraft/server/DataWatcher, net/minecraft/server/Direction, net/minecraft/server/DistanceComparator, net/minecraft/server/DistancesCounter, net/minecraft/server/EmptyChunk, net/minecraft/server/EmptyClass3, net/minecraft/server/Enchantment, net/minecraft/server/EnchantmentArrowDamage, net/minecraft/server/EnchantmentArrowKnockback, net/minecraft/server/EnchantmentDigging, net/minecraft/server/EnchantmentDurability, net/minecraft/server/EnchantmentFire, net/minecraft/server/EnchantmentFlameArrows, net/minecraft/server/EnchantmentInfiniteArrows, net/minecraft/server/EnchantmentInstance, net/minecraft/server/EnchantmentKnockback, net/minecraft/server/EnchantmentLootBonus, net/minecraft/server/EnchantmentManager, net/minecraft/server/EnchantmentModifier, net/minecraft/server/EnchantmentModifierDamage, net/minecraft/server/EnchantmentModifierProtection, net/minecraft/server/EnchantmentOxygen, net/minecraft/server/EnchantmentProtection, net/minecraft/server/EnchantmentSilkTouch, net/minecraft/server/EnchantmentSlotType, net/minecraft/server/EnchantmentWaterWorker, net/minecraft/server/EnchantmentWeaponDamage, net/minecraft/server/Entity, net/minecraft/server/Entity$1, net/minecraft/server/Entity$EntitySize, net/minecraft/server/EntityAIBodyControl, net/minecraft/server/EntityAgeable, net/minecraft/server/EntityAnimal, net/minecraft/server/EntityArrow, net/minecraft/server/EntityBlaze, net/minecraft/server/EntityBoat, net/minecraft/server/EntityCaveSpider, net/minecraft/server/EntityChicken, net/minecraft/server/EntityComplex, net/minecraft/server/EntityComplexPart, net/minecraft/server/EntityCow, net/minecraft/server/EntityCreature, net/minecraft/server/EntityCreeper, net/minecraft/server/EntityDamageSource, net/minecraft/server/EntityDamageSourceIndirect, net/minecraft/server/EntityEgg, net/minecraft/server/EntityEnderCrystal, net/minecraft/server/EntityEnderDragon, net/minecraft/server/EntityEnderPearl, net/minecraft/server/EntityEnderSignal, net/minecraft/server/EntityEnderman, net/minecraft/server/EntityExperienceOrb, net/minecraft/server/EntityFallingBlock, net/minecraft/server/EntityFireball, net/minecraft/server/EntityFishingHook, net/minecraft/server/EntityFlying, net/minecraft/server/EntityGhast, net/minecraft/server/EntityGiantZombie, net/minecraft/server/EntityGolem, net/minecraft/server/EntityHuman, net/minecraft/server/EntityIronGolem, net/minecraft/server/EntityItem, net/minecraft/server/EntityLiving, net/minecraft/server/EntityMagmaCube, net/minecraft/server/EntityMinecart, net/minecraft/server/EntityMonster, net/minecraft/server/EntityMushroomCow, net/minecraft/server/EntityOcelot, net/minecraft/server/EntityPainting, net/minecraft/server/EntityPig, net/minecraft/server/EntityPigZombie, net/minecraft/server/EntityPlayer, net/minecraft/server/EntityPotion, net/minecraft/server/EntityProjectile, net/minecraft/server/EntitySenses, net/minecraft/server/EntitySheep, net/minecraft/server/EntitySilverfish, net/minecraft/server/EntitySkeleton, net/minecraft/server/EntitySlime, net/minecraft/server/EntitySmallFireball, net/minecraft/server/EntitySnowball, net/minecraft/server/EntitySnowman, net/minecraft/server/EntitySpider, net/minecraft/server/EntitySquid, net/minecraft/server/EntityTNTPrimed, net/minecraft/server/EntityTameableAnimal, net/minecraft/server/EntityThrownExpBottle, net/minecraft/server/EntityTracker, net/minecraft/server/EntityTrackerEntry, net/minecraft/server/EntityTypes, net/minecraft/server/EntityVillager, net/minecraft/server/EntityWaterAnimal, net/minecraft/server/EntityWeather, net/minecraft/server/EntityWeatherLighting, net/minecraft/server/EntityWolf, net/minecraft/server/EntityZombie, net/minecraft/server/EnumAnimation, net/minecraft/server/EnumArmorMaterial, net/minecraft/server/EnumArt, net/minecraft/server/EnumBedResult, net/minecraft/server/EnumCreatureType, net/minecraft/server/EnumMobType, net/minecraft/server/EnumMovingObjectType, net/minecraft/server/EnumSkyBlock, net/minecraft/server/EnumToolMaterial, net/minecraft/server/Explosion, net/minecraft/server/Facing, net/minecraft/server/FileIOThread, net/minecraft/server/FoodMetaData, net/minecraft/server/FurnaceRecipes, net/minecraft/server/GenLayer, net/minecraft/server/GenLayerBiome, net/minecraft/server/GenLayerIcePlains, net/minecraft/server/GenLayerIsland, net/minecraft/server/GenLayerMushroomIsland, net/minecraft/server/GenLayerMushroomShore, net/minecraft/server/GenLayerRegionHills, net/minecraft/server/GenLayerRiver, net/minecraft/server/GenLayerRiverInit, net/minecraft/server/GenLayerRiverMix, net/minecraft/server/GenLayerSmooth, net/minecraft/server/GenLayerSwampRivers, net/minecraft/server/GenLayerZoom, net/minecraft/server/GenLayerZoomFuzzy, net/minecraft/server/GenLayerZoomVoronoi, net/minecraft/server/GuiLogFormatter, net/minecraft/server/GuiLogOutputHandler, net/minecraft/server/GuiStatsComponent, net/minecraft/server/GuiStatsListener, net/minecraft/server/HttpUtilities, net/minecraft/server/IAnimal, net/minecraft/server/IAsyncChunkSaver, net/minecraft/server/IBlockAccess, net/minecraft/server/IChunkLoader, net/minecraft/server/IChunkProvider, net/minecraft/server/ICommandListener, net/minecraft/server/ICrafting, net/minecraft/server/IDataManager, net/minecraft/server/IInventory, net/minecraft/server/IInventoryListener, net/minecraft/server/IMinecraftServer, net/minecraft/server/IMonster, net/minecraft/server/IProgressUpdate, net/minecraft/server/IUpdatePlayerListBox, net/minecraft/server/IWorldAccess, net/minecraft/server/InstantMobEffect, net/minecraft/server/IntCache, net/minecraft/server/IntHashMap, net/minecraft/server/IntHashMapEntry, net/minecraft/server/InventoryCraftResult, net/minecraft/server/InventoryCrafting, net/minecraft/server/InventoryLargeChest, net/minecraft/server/Item, net/minecraft/server/ItemArmor, net/minecraft/server/ItemAxe, net/minecraft/server/ItemBed, net/minecraft/server/ItemBlock, net/minecraft/server/ItemBoat, net/minecraft/server/ItemBow, net/minecraft/server/ItemBucket, net/minecraft/server/ItemCloth, net/minecraft/server/ItemCoal, net/minecraft/server/ItemColoredBlock, net/minecraft/server/ItemDoor, net/minecraft/server/ItemDye, net/minecraft/server/ItemEgg, net/minecraft/server/ItemEnderEye, net/minecraft/server/ItemEnderPearl, net/minecraft/server/ItemExpBottle, net/minecraft/server/ItemFireball, net/minecraft/server/ItemFishingRod, net/minecraft/server/ItemFlintAndSteel, net/minecraft/server/ItemFood, net/minecraft/server/ItemGlassBottle, net/minecraft/server/ItemGoldenApple, net/minecraft/server/ItemHoe, net/minecraft/server/ItemInWorldManager, net/minecraft/server/ItemLeaves, net/minecraft/server/ItemMilkBucket, net/minecraft/server/ItemMinecart, net/minecraft/server/ItemMonsterEgg, net/minecraft/server/ItemPainting, net/minecraft/server/ItemPickaxe, net/minecraft/server/ItemPiston, net/minecraft/server/ItemPotion, net/minecraft/server/ItemRecord, net/minecraft/server/ItemRedstone, net/minecraft/server/ItemReed, net/minecraft/server/ItemSaddle, net/minecraft/server/ItemSapling, net/minecraft/server/ItemSeeds, net/minecraft/server/ItemShears, net/minecraft/server/ItemSign, net/minecraft/server/ItemSnowball, net/minecraft/server/ItemSoup, net/minecraft/server/ItemSpade, net/minecraft/server/ItemStack, net/minecraft/server/ItemStep, net/minecraft/server/ItemSword, net/minecraft/server/ItemTool, net/minecraft/server/ItemWaterLily, net/minecraft/server/ItemWithAuxData, net/minecraft/server/ItemWorldMap, net/minecraft/server/ItemWorldMapBase, net/minecraft/server/LayerIsland, net/minecraft/server/LocaleI18n, net/minecraft/server/LocaleLanguage, net/minecraft/server/LongHashMap, net/minecraft/server/LongHashMapEntry, net/minecraft/server/Material, net/minecraft/server/MaterialDecoration, net/minecraft/server/MaterialGas, net/minecraft/server/MaterialLiquid, net/minecraft/server/MaterialMapColor, net/minecraft/server/MaterialPortal, net/minecraft/server/MaterialWeb, net/minecraft/server/MathHelper, net/minecraft/server/MethodProfiler, net/minecraft/server/MinecartTrackLogic, net/minecraft/server/MinecraftServer, net/minecraft/server/MobEffect, net/minecraft/server/MobEffectList, net/minecraft/server/MojangStatisticsGenerator, net/minecraft/server/MojangStatisticsThread, net/minecraft/server/MonsterEggInfo, net/minecraft/server/MonsterType, net/minecraft/server/MovingObjectPosition, net/minecraft/server/NBTBase, net/minecraft/server/NBTCompressedStreamTools, net/minecraft/server/NBTTagByte, net/minecraft/server/NBTTagByteArray, net/minecraft/server/NBTTagCompound, net/minecraft/server/NBTTagDouble, net/minecraft/server/NBTTagEnd, net/minecraft/server/NBTTagFloat, net/minecraft/server/NBTTagInt, net/minecraft/server/NBTTagIntArray, net/minecraft/server/NBTTagList, net/minecraft/server/NBTTagLong, net/minecraft/server/NBTTagShort, net/minecraft/server/NBTTagString, net/minecraft/server/NPC, net/minecraft/server/Navigation, net/minecraft/server/NetHandler, net/minecraft/server/NetLoginHandler, net/minecraft/server/NetServerHandler, net/minecraft/server/NetServerHandler$1, net/minecraft/server/NetworkAcceptThread, net/minecraft/server/NetworkListenThread, net/minecraft/server/NetworkManager, net/minecraft/server/NetworkMasterThread, net/minecraft/server/NetworkMonitorThread, net/minecraft/server/NetworkReaderThread, net/minecraft/server/NetworkWriterThread, net/minecraft/server/NextTickListEntry, net/minecraft/server/NibbleArray, net/minecraft/server/NoiseGenerator, net/minecraft/server/NoiseGeneratorOctaves, net/minecraft/server/NoiseGeneratorPerlin, net/minecraft/server/OldChunk, net/minecraft/server/OldChunkLoader, net/minecraft/server/OldNibbleArray, net/minecraft/server/Packet, net/minecraft/server/Packet0KeepAlive, net/minecraft/server/Packet100OpenWindow, net/minecraft/server/Packet101CloseWindow, net/minecraft/server/Packet102WindowClick, net/minecraft/server/Packet103SetSlot, net/minecraft/server/Packet104WindowItems, net/minecraft/server/Packet105CraftProgressBar, net/minecraft/server/Packet106Transaction, net/minecraft/server/Packet107SetCreativeSlot, net/minecraft/server/Packet108ButtonClick, net/minecraft/server/Packet10Flying, net/minecraft/server/Packet11PlayerPosition, net/minecraft/server/Packet12PlayerLook, net/minecraft/server/Packet130UpdateSign, net/minecraft/server/Packet131ItemData, net/minecraft/server/Packet132TileEntityData, net/minecraft/server/Packet13PlayerLookMove, net/minecraft/server/Packet14BlockDig, net/minecraft/server/Packet15Place, net/minecraft/server/Packet16BlockItemSwitch, net/minecraft/server/Packet17EntityLocationAction, net/minecraft/server/Packet18ArmAnimation, net/minecraft/server/Packet19EntityAction, net/minecraft/server/Packet1Login, net/minecraft/server/Packet200Statistic, net/minecraft/server/Packet201PlayerInfo, net/minecraft/server/Packet202Abilities, net/minecraft/server/Packet20NamedEntitySpawn, net/minecraft/server/Packet21PickupSpawn, net/minecraft/server/Packet22Collect, net/minecraft/server/Packet23VehicleSpawn, net/minecraft/server/Packet24MobSpawn, net/minecraft/server/Packet250CustomPayload, net/minecraft/server/Packet254GetInfo, net/minecraft/server/Packet255KickDisconnect, net/minecraft/server/Packet25EntityPainting, net/minecraft/server/Packet26AddExpOrb, net/minecraft/server/Packet28EntityVelocity, net/minecraft/server/Packet29DestroyEntity, net/minecraft/server/Packet2Handshake, net/minecraft/server/Packet30Entity, net/minecraft/server/Packet31RelEntityMove, net/minecraft/server/Packet32EntityLook, net/minecraft/server/Packet33RelEntityMoveLook, net/minecraft/server/Packet34EntityTeleport, net/minecraft/server/Packet35EntityHeadRotation, net/minecraft/server/Packet38EntityStatus, net/minecraft/server/Packet39AttachEntity, net/minecraft/server/Packet3Chat, net/minecraft/server/Packet40EntityMetadata, net/minecraft/server/Packet41MobEffect, net/minecraft/server/Packet42RemoveMobEffect, net/minecraft/server/Packet43SetExperience, net/minecraft/server/Packet4UpdateTime, net/minecraft/server/Packet50PreChunk, net/minecraft/server/Packet51MapChunk, net/minecraft/server/Packet52MultiBlockChange, net/minecraft/server/Packet53BlockChange, net/minecraft/server/Packet54PlayNoteBlock, net/minecraft/server/Packet5EntityEquipment, net/minecraft/server/Packet60Explosion, net/minecraft/server/Packet61WorldEvent, net/minecraft/server/Packet6SpawnPosition, net/minecraft/server/Packet70Bed, net/minecraft/server/Packet71Weather, net/minecraft/server/Packet7UseEntity, net/minecraft/server/Packet8UpdateHealth, net/minecraft/server/Packet9Respawn, net/minecraft/server/PacketCounter, net/minecraft/server/Path, net/minecraft/server/PathEntity, net/minecraft/server/PathPoint, net/minecraft/server/Pathfinder, net/minecraft/server/PathfinderGoal, net/minecraft/server/PathfinderGoalArrowAttack, net/minecraft/server/PathfinderGoalAvoidPlayer, net/minecraft/server/PathfinderGoalBeg, net/minecraft/server/PathfinderGoalBreakDoor, net/minecraft/server/PathfinderGoalBreed, net/minecraft/server/PathfinderGoalDefendVillage, net/minecraft/server/PathfinderGoalDoorInteract, net/minecraft/server/PathfinderGoalEatTile, net/minecraft/server/PathfinderGoalFleeSun, net/minecraft/server/PathfinderGoalFloat, net/minecraft/server/PathfinderGoalFollowOwner, net/minecraft/server/PathfinderGoalFollowParent, net/minecraft/server/PathfinderGoalHurtByTarget, net/minecraft/server/PathfinderGoalInteract, net/minecraft/server/PathfinderGoalJumpOnBlock, net/minecraft/server/PathfinderGoalLeapAtTarget, net/minecraft/server/PathfinderGoalLookAtPlayer, net/minecraft/server/PathfinderGoalMakeLove, net/minecraft/server/PathfinderGoalMeleeAttack, net/minecraft/server/PathfinderGoalMoveIndoors, net/minecraft/server/PathfinderGoalMoveThroughVillage, net/minecraft/server/PathfinderGoalMoveTowardsRestriction, net/minecraft/server/PathfinderGoalMoveTowardsTarget, net/minecraft/server/PathfinderGoalNearestAttackableTarget, net/minecraft/server/PathfinderGoalOfferFlower, net/minecraft/server/PathfinderGoalOpenDoor, net/minecraft/server/PathfinderGoalOwnerHurtByTarget, net/minecraft/server/PathfinderGoalOwnerHurtTarget, net/minecraft/server/PathfinderGoalOzelotAttack, net/minecraft/server/PathfinderGoalPanic, net/minecraft/server/PathfinderGoalPlay, net/minecraft/server/PathfinderGoalRandomLookaround, net/minecraft/server/PathfinderGoalRandomStroll, net/minecraft/server/PathfinderGoalRandomTargetNonTamed, net/minecraft/server/PathfinderGoalRestrictOpenDoor, net/minecraft/server/PathfinderGoalRestrictSun, net/minecraft/server/PathfinderGoalSelector, net/minecraft/server/PathfinderGoalSelectorItem, net/minecraft/server/PathfinderGoalSit, net/minecraft/server/PathfinderGoalSwell, net/minecraft/server/PathfinderGoalTakeFlower, net/minecraft/server/PathfinderGoalTarget, net/minecraft/server/PathfinderGoalTempt, net/minecraft/server/PendingChunkToSave, net/minecraft/server/PlayerAbilities, net/minecraft/server/PlayerFileData, net/minecraft/server/PlayerInstance, net/minecraft/server/PlayerInventory, net/minecraft/server/PlayerListBox, net/minecraft/server/PlayerManager, net/minecraft/server/PlayerManager$1, net/minecraft/server/PortalTravelAgent, net/minecraft/server/PotionBrewer, net/minecraft/server/PropertyManager, net/minecraft/server/RandomPositionGenerator, net/minecraft/server/RecipeIngots, net/minecraft/server/RecipeSorter, net/minecraft/server/RecipesArmor, net/minecraft/server/RecipesCrafting, net/minecraft/server/RecipesDyes, net/minecraft/server/RecipesFood, net/minecraft/server/RecipesTools, net/minecraft/server/RecipesWeapons, net/minecraft/server/RedstoneUpdateInfo, net/minecraft/server/RegionFile, net/minecraft/server/RegionFileCache, net/minecraft/server/RemoteConnectionThread, net/minecraft/server/RemoteControlCommandListener, net/minecraft/server/RemoteControlListener, net/minecraft/server/RemoteControlSession, net/minecraft/server/RemoteStatusChallenge, net/minecraft/server/RemoteStatusListener, net/minecraft/server/RemoteStatusReply, net/minecraft/server/SecondaryWorldServer, net/minecraft/server/ServerCommand, net/minecraft/server/ServerConfigurationManager, net/minecraft/server/ServerGUI, net/minecraft/server/ServerGuiCommandListener, net/minecraft/server/ServerGuiFocusAdapter, net/minecraft/server/ServerNBTManager, net/minecraft/server/ServerWindowAdapter, net/minecraft/server/ShapedRecipes, net/minecraft/server/ShapelessRecipes, net/minecraft/server/SharedConstants, net/minecraft/server/Slot, net/minecraft/server/SlotArmor, net/minecraft/server/SlotBrewing, net/minecraft/server/SlotEnchant, net/minecraft/server/SlotPotionBottle, net/minecraft/server/SlotResult, net/minecraft/server/SlotResult2, net/minecraft/server/SpawnerCreature, net/minecraft/server/SpawnerCreature$1, net/minecraft/server/SpawnerCreature$ChunkEntry, net/minecraft/server/Statistic, net/minecraft/server/StatisticList, net/minecraft/server/StatusChallengeUtils, net/minecraft/server/StepSound, net/minecraft/server/StepSoundSand, net/minecraft/server/StepSoundStone, net/minecraft/server/StructureBoundingBox, net/minecraft/server/StructureGenerator, net/minecraft/server/StructurePiece, net/minecraft/server/StructurePieceBlockSelector, net/minecraft/server/StructurePieceTreasure, net/minecraft/server/StructureStart, net/minecraft/server/ThreadCommandReader, net/minecraft/server/ThreadLoginVerifier, net/minecraft/server/ThreadServerApplication, net/minecraft/server/ThreadSleepForever, net/minecraft/server/TileEntity, net/minecraft/server/TileEntityBrewingStand, net/minecraft/server/TileEntityChest, net/minecraft/server/TileEntityDispenser, net/minecraft/server/TileEntityEnchantTable, net/minecraft/server/TileEntityEnderPortal, net/minecraft/server/TileEntityFurnace, net/minecraft/server/TileEntityMobSpawner, net/minecraft/server/TileEntityNote, net/minecraft/server/TileEntityPiston, net/minecraft/server/TileEntityRecordPlayer, net/minecraft/server/TileEntitySign, net/minecraft/server/TimeCounter, net/minecraft/server/UnknownCounter, net/minecraft/server/Vec3D, net/minecraft/server/Village, net/minecraft/server/VillageAgressor, net/minecraft/server/VillageCollection, net/minecraft/server/VillageDoor, net/minecraft/server/VillageSiege, net/minecraft/server/WatchableObject, net/minecraft/server/WeightedRandom, net/minecraft/server/WeightedRandomChoice, net/minecraft/server/World, net/minecraft/server/WorldChunkManager, net/minecraft/server/WorldChunkManagerHell, net/minecraft/server/WorldConlictException, net/minecraft/server/WorldData, net/minecraft/server/WorldGenBase, net/minecraft/server/WorldGenBigTree, net/minecraft/server/WorldGenCactus, net/minecraft/server/WorldGenCanyon, net/minecraft/server/WorldGenCaves, net/minecraft/server/WorldGenCavesHell, net/minecraft/server/WorldGenClay, net/minecraft/server/WorldGenDeadBush, net/minecraft/server/WorldGenDesertWell, net/minecraft/server/WorldGenDungeons, net/minecraft/server/WorldGenEnder, net/minecraft/server/WorldGenFire, net/minecraft/server/WorldGenFlowers, net/minecraft/server/WorldGenForest, net/minecraft/server/WorldGenGrass, net/minecraft/server/WorldGenGroundBush, net/minecraft/server/WorldGenHellLava, net/minecraft/server/WorldGenHugeMushroom, net/minecraft/server/WorldGenLakes, net/minecraft/server/WorldGenLightStone1, net/minecraft/server/WorldGenLightStone2, net/minecraft/server/WorldGenLiquids, net/minecraft/server/WorldGenMegaTree, net/minecraft/server/WorldGenMinable, net/minecraft/server/WorldGenMineshaft, net/minecraft/server/WorldGenMineshaftCorridor, net/minecraft/server/WorldGenMineshaftCross, net/minecraft/server/WorldGenMineshaftPieces, net/minecraft/server/WorldGenMineshaftRoom, net/minecraft/server/WorldGenMineshaftStairs, net/minecraft/server/WorldGenMineshaftStart, net/minecraft/server/WorldGenNether, net/minecraft/server/WorldGenNetherPiece, net/minecraft/server/WorldGenNetherPiece1, net/minecraft/server/WorldGenNetherPiece10, net/minecraft/server/WorldGenNetherPiece11, net/minecraft/server/WorldGenNetherPiece12, net/minecraft/server/WorldGenNetherPiece13, net/minecraft/server/WorldGenNetherPiece14, net/minecraft/server/WorldGenNetherPiece15, net/minecraft/server/WorldGenNetherPiece2, net/minecraft/server/WorldGenNetherPiece3, net/minecraft/server/WorldGenNetherPiece4, net/minecraft/server/WorldGenNetherPiece5, net/minecraft/server/WorldGenNetherPiece6, net/minecraft/server/WorldGenNetherPiece7, net/minecraft/server/WorldGenNetherPiece8, net/minecraft/server/WorldGenNetherPiece9, net/minecraft/server/WorldGenNetherPieceWeight, net/minecraft/server/WorldGenNetherPieces, net/minecraft/server/WorldGenNetherStart, net/minecraft/server/WorldGenPumpkin, net/minecraft/server/WorldGenReed, net/minecraft/server/WorldGenSand, net/minecraft/server/WorldGenStronghold, net/minecraft/server/WorldGenStrongholdCorridor, net/minecraft/server/WorldGenStrongholdCrossing, net/minecraft/server/WorldGenStrongholdDoorType, net/minecraft/server/WorldGenStrongholdLeftTurn, net/minecraft/server/WorldGenStrongholdLibrary, net/minecraft/server/WorldGenStrongholdPiece, net/minecraft/server/WorldGenStrongholdPiece2, net/minecraft/server/WorldGenStrongholdPieceWeight, net/minecraft/server/WorldGenStrongholdPieceWeight2, net/minecraft/server/WorldGenStrongholdPieceWeight3, net/minecraft/server/WorldGenStrongholdPieces, net/minecraft/server/WorldGenStrongholdPortalRoom, net/minecraft/server/WorldGenStrongholdPrison, net/minecraft/server/WorldGenStrongholdRightTurn, net/minecraft/server/WorldGenStrongholdRoomCrossing, net/minecraft/server/WorldGenStrongholdStairs, net/minecraft/server/WorldGenStrongholdStairs2, net/minecraft/server/WorldGenStrongholdStairsStraight, net/minecraft/server/WorldGenStrongholdStart, net/minecraft/server/WorldGenStrongholdStones, net/minecraft/server/WorldGenStrongholdStraight, net/minecraft/server/WorldGenStrongholdUnknown, net/minecraft/server/WorldGenSwampTree, net/minecraft/server/WorldGenTaiga1, net/minecraft/server/WorldGenTaiga2, net/minecraft/server/WorldGenTrees, net/minecraft/server/WorldGenVillage, net/minecraft/server/WorldGenVillageBigFarm, net/minecraft/server/WorldGenVillageBlacksmith, net/minecraft/server/WorldGenVillageButcher, net/minecraft/server/WorldGenVillageFarm, net/minecraft/server/WorldGenVillageHouse, net/minecraft/server/WorldGenVillageHouse2, net/minecraft/server/WorldGenVillageHut, net/minecraft/server/WorldGenVillageLibrary, net/minecraft/server/WorldGenVillageLight, net/minecraft/server/WorldGenVillagePiece, net/minecraft/server/WorldGenVillagePieceWeight, net/minecraft/server/WorldGenVillagePieces, net/minecraft/server/WorldGenVillageRoad, net/minecraft/server/WorldGenVillageRoadPiece, net/minecraft/server/WorldGenVillageStart, net/minecraft/server/WorldGenVillageStartPiece, net/minecraft/server/WorldGenVillageTemple, net/minecraft/server/WorldGenVillageWell, net/minecraft/server/WorldGenVines, net/minecraft/server/WorldGenWaterLily, net/minecraft/server/WorldGenerator, net/minecraft/server/WorldLoader, net/minecraft/server/WorldLoaderServer, net/minecraft/server/WorldManager, net/minecraft/server/WorldMap, net/minecraft/server/WorldMapBase, net/minecraft/server/WorldMapCollection, net/minecraft/server/WorldMapDecoration, net/minecraft/server/WorldMapHumanTracker, net/minecraft/server/WorldNBTStorage, net/minecraft/server/WorldProvider, net/minecraft/server/WorldProviderHell, net/minecraft/server/WorldProviderNormal, net/minecraft/server/WorldProviderTheEnd, net/minecraft/server/WorldServer, net/minecraft/server/WorldSettings, net/minecraft/server/WorldType; whichever is installed last wins |
| CraftBukkit r5.1 / CraftGuide 1.5.0 | Both default to item ID 259, 268-269, 277, 286, 295, 306, 315 |
| CraftBukkit r5.1 / Crafting Table III b1.2 | Both default to item ID 356 |
| CraftBukkit r5.1 / Dr O's Modpack 2 | Both default to item ID 344 |
| CraftBukkit r5.1 / Editable Signs 41 | Both default to block ID 63, 68 |
| CraftBukkit r5.1 / Editable Signs 42 | Both default to block ID 63, 68 |
| CraftBukkit r5.1 / Editable Signs 43 | Both default to block ID 63, 68 |
| CraftBukkit r5.1 / Editable Signs 44 | Both default to block ID 63, 68 |
| CraftBukkit r5.1 / Editable Signs 45 | Both default to block ID 63, 68 |
| CraftBukkit r5.1 / Editable Signs unversioned | Both default to block ID 63, 68 |
| CraftBukkit r5.1 / Editable Signs unversioned-mc1.2.5 | Both default to block ID 63, 68 |
| CraftBukkit r5.1 / Elemental Crystals 0.1 | Both default to item ID 385 |
| CraftBukkit r5.1 / Enchanting Plus 1.0b | Both default to block ID 116 |
| CraftBukkit r5.1 / Ender Gem unversioned | Both default to item ID 2259 |
| CraftBukkit r5.1 / Evilminecraft 0.666-b547 | Both default to block ID 4, 48 |
| CraftBukkit r5.1 / Evilminecraft 0.666-b547 | Both default to item ID 347 |
| CraftBukkit r5.1 / FarmCraftory 1.6.6 | Both default to block ID 60 |
| CraftBukkit r5.1 / FishCraftory 2.0.1 | Both default to item ID 290-294 |
| CraftBukkit r5.1 / Forestry 1 | Both default to item ID 271, 301, 381 |
| CraftBukkit r5.1 / Forestry 1.4.8.0 | Both default to item ID 271, 301, 381 |
| CraftBukkit r5.1 / Forestry 1.4.8.4 | Both default to item ID 271, 301, 381 |
| CraftBukkit r5.1 / Forestry 1.4.8.6 | Both default to item ID 271, 301, 381 |
| CraftBukkit r5.1 / Forestry 1.4.8.6-bc2 | Both default to item ID 271, 301, 381 |
| CraftBukkit r5.1 / Forestry 1.4.8.6-mc1.2.5 | Both default to item ID 271, 301, 381 |
| CraftBukkit r5.1 / Forestry 1.4.8.7-bc2 | Both default to item ID 271, 301, 381 |
| CraftBukkit r5.1 / Forestry 1.4.9.13 | Both default to item ID 271, 301, 381 |
| CraftBukkit r5.1 / Glorite 1.1 | Both default to item ID 2256-2260 |
| CraftBukkit r5.1 / Goblins Mod 3.9.1 | Both default to item ID 348-369 |
| CraftBukkit r5.1 / Lego Mod 1 | Both default to item ID 2256-2257 |
| CraftBukkit r5.1 / LOTR MOD unversioned | Both default to item ID 297 |
| CraftBukkit r5.1 / MineColony rc19 | Both default to block ID 97-103, 105-109 |
| CraftBukkit r5.1 / MineColony rc20 | Both default to block ID 97-103, 105-110 |
| CraftBukkit r5.1 / MineFactory Reloaded 1.5.3 | Both default to block ID 124 |
| CraftBukkit r5.1 / MineFactory Reloaded 1.5.3-mc1.2.5 | Both default to block ID 124 |
| CraftBukkit r5.1 / Mini Tools unversioned | Both default to item ID 2261-2266 |
| CraftBukkit r5.1 / Mo' Zombies 2.0.2 | Both default to block ID 12-13 |
| CraftBukkit r5.1 / Mo' Zombies 2.0.2 | Both contain Minecraft class net/minecraft/server/MinecraftServer; whichever is installed last wins |
| CraftBukkit r5.1 / ModLoaderMP 1 | Both contain Minecraft class net/minecraft/server/MinecraftServer; whichever is installed last wins |
| CraftBukkit r5.1 / More Pistons 1.0-mc1.2.5 | Both contain Minecraft class net/minecraft/server/BlockPiston; whichever is installed last wins |
| CraftBukkit r5.1 / MoreCreative 2.5 | Both default to item ID 257-281, 283-289, 291, 293-310, 312-314, 316-317, 321-323, 325-326, 328-329, 332-338, 340-347, 351-359, 362-370, 372, 375-379 |
| CraftBukkit r5.1 / MorePaintingsXtremeEdition 1.2.4 | Both default to item ID 321 |
| CraftBukkit r5.1 / MorePaintingsXtremeEdition 1.2.5 | Both default to item ID 321 |
| CraftBukkit r5.1 / Mystcraft 0.9.1.02 | Both contain Minecraft class net/minecraft/server/ChunkProviderServer, net/minecraft/server/EntityItem, net/minecraft/server/EntityPlayer, net/minecraft/server/ItemWorldMap, net/minecraft/server/MinecraftServer, net/minecraft/server/NetServerHandler, net/minecraft/server/World, net/minecraft/server/WorldMap, net/minecraft/server/WorldProvider; whichever is installed last wins |
| CraftBukkit r5.1 / Railcraft 5.3.3 | Both default to block ID 85 |
| CraftBukkit r5.1 / Railcraft 5.4.7 | Both default to block ID 85 |
| CraftBukkit r5.1 / Railcraft 5.4.7b | Both default to block ID 85 |
| CraftBukkit r5.1 / Railcraft 6.0.0pre25 | Both default to block ID 85 |
| CraftBukkit r5.1 / SeasonCraftory 0.8.5 | Both default to block ID 2, 18, 78-79 |
| CraftBukkit r5.1 / Single Player Commands 3.2.2 | Both default to block ID 51 |
| CraftBukkit r5.1 / Spooncraft Mod 1.0 | Both default to item ID 2256-2260 |
| CraftBukkit r5.1 / TerraFirmaCraft b2-build48g | Both default to block ID 5-6, 17-18, 31, 37-40, 53-54, 58-59, 78-79, 83, 106 |
| CraftBukkit r5.1 / TerraFirmaCraft b2-build48g | Both default to item ID 280, 297, 319-320, 344, 349-351, 363-366 |
| CraftBukkit r5.1 / TerraFirmaCraft b2-build48g | Both contain Minecraft class net/minecraft/server/MinecraftServer; whichever is installed last wins |
| CraftBukkit r5.1 / The Legend of Notch beta1031 | Both default to item ID 267-268, 272, 276, 283 |
| CraftBukkit r5.1 / ThrowableSlimeballs unversioned | Both default to item ID 341 |
| CraftBukkit r5.1 / Throwing Bricks Mod 1.0 | Both default to item ID 336 |
| CraftBukkit r5.1 / Tools Plus 1.0 | Both default to item ID 2256-2262 |
| CraftBukkit r5.1 / Treecapitator 1.2.5.e | Both default to block ID 17 |
| CraftBukkit r5.1 / Treecapitator 1.2.5.h | Both default to block ID 17 |
| CraftBukkit r5.1 / Treecapitator unversioned | Both default to block ID 17 |
| CraftBukkit r5.1 / TreeFeller 1.3 | Both default to block ID 17 |
| CraftBukkit r5.1 / VisBees 1.4.8.3.r1 | Both default to item ID 256 |
| CraftBukkit r5.1 / WorldEditCUI unversioned | Both default to block ID 51 |
| CraftBukkit r5.1 / Zeppelin 0.30 | Both default to block ID 7 |
| CraftBukkit r5.1 / Zeppelin 0.31 | Both default to block ID 7 |
| CraftBukkit with Forge (MCPC) r4.1 / CraftGuide 1.5.0 | Both default to item ID 259, 268-269, 277, 286, 295, 306, 315 |
| CraftBukkit with Forge (MCPC) r4.1 / Crafting Table III b1.2 | Both default to item ID 356 |
| CraftBukkit with Forge (MCPC) r4.1 / Dr O's Modpack 2 | Both default to item ID 344 |
| CraftBukkit with Forge (MCPC) r4.1 / Editable Signs 41 | Both default to block ID 63, 68 |
| CraftBukkit with Forge (MCPC) r4.1 / Editable Signs 42 | Both default to block ID 63, 68 |
| CraftBukkit with Forge (MCPC) r4.1 / Editable Signs 43 | Both default to block ID 63, 68 |
| CraftBukkit with Forge (MCPC) r4.1 / Editable Signs 44 | Both default to block ID 63, 68 |
| CraftBukkit with Forge (MCPC) r4.1 / Editable Signs 45 | Both default to block ID 63, 68 |
| CraftBukkit with Forge (MCPC) r4.1 / Editable Signs unversioned | Both default to block ID 63, 68 |
| CraftBukkit with Forge (MCPC) r4.1 / Editable Signs unversioned-mc1.2.5 | Both default to block ID 63, 68 |
| CraftBukkit with Forge (MCPC) r4.1 / Elemental Crystals 0.1 | Both default to item ID 385 |
| CraftBukkit with Forge (MCPC) r4.1 / Enchanting Plus 1.0b | Both default to block ID 116 |
| CraftBukkit with Forge (MCPC) r4.1 / Ender Gem unversioned | Both default to item ID 2259 |
| CraftBukkit with Forge (MCPC) r4.1 / Evilminecraft 0.666-b547 | Both default to block ID 4, 48 |
| CraftBukkit with Forge (MCPC) r4.1 / Evilminecraft 0.666-b547 | Both default to item ID 347 |
| CraftBukkit with Forge (MCPC) r4.1 / FarmCraftory 1.6.6 | Both default to block ID 60 |
| CraftBukkit with Forge (MCPC) r4.1 / FishCraftory 2.0.1 | Both default to item ID 290-294 |
| CraftBukkit with Forge (MCPC) r4.1 / Forestry 1 | Both default to item ID 271, 301, 381 |
| CraftBukkit with Forge (MCPC) r4.1 / Forestry 1.4.8.0 | Both default to item ID 271, 301, 381 |
| CraftBukkit with Forge (MCPC) r4.1 / Forestry 1.4.8.4 | Both default to item ID 271, 301, 381 |
| CraftBukkit with Forge (MCPC) r4.1 / Forestry 1.4.8.6 | Both default to item ID 271, 301, 381 |
| CraftBukkit with Forge (MCPC) r4.1 / Forestry 1.4.8.6-bc2 | Both default to item ID 271, 301, 381 |
| CraftBukkit with Forge (MCPC) r4.1 / Forestry 1.4.8.6-mc1.2.5 | Both default to item ID 271, 301, 381 |
| CraftBukkit with Forge (MCPC) r4.1 / Forestry 1.4.8.7-bc2 | Both default to item ID 271, 301, 381 |
| CraftBukkit with Forge (MCPC) r4.1 / Forestry 1.4.9.13 | Both default to item ID 271, 301, 381 |
| CraftBukkit with Forge (MCPC) r4.1 / Glorite 1.1 | Both default to item ID 2256-2260 |
| CraftBukkit with Forge (MCPC) r4.1 / Goblins Mod 3.9.1 | Both default to item ID 348-369 |
| CraftBukkit with Forge (MCPC) r4.1 / Lego Mod 1 | Both default to item ID 2256-2257 |
| CraftBukkit with Forge (MCPC) r4.1 / LOTR MOD unversioned | Both default to item ID 297 |
| CraftBukkit with Forge (MCPC) r4.1 / MineColony rc19 | Both default to block ID 97-103, 105-109 |
| CraftBukkit with Forge (MCPC) r4.1 / MineColony rc20 | Both default to block ID 97-103, 105-110 |
| CraftBukkit with Forge (MCPC) r4.1 / MineFactory Reloaded 1.5.3 | Both default to block ID 124 |
| CraftBukkit with Forge (MCPC) r4.1 / MineFactory Reloaded 1.5.3-mc1.2.5 | Both default to block ID 124 |
| CraftBukkit with Forge (MCPC) r4.1 / Mini Tools unversioned | Both default to item ID 2261-2266 |
| CraftBukkit with Forge (MCPC) r4.1 / Mo' Zombies 2.0.2 | Both default to block ID 12-13 |
| CraftBukkit with Forge (MCPC) r4.1 / Mo' Zombies 2.0.2 | Both contain Minecraft class net/minecraft/server/MinecraftServer; whichever is installed last wins |
| CraftBukkit with Forge (MCPC) r4.1 / ModLoaderMP 1 | Both contain Minecraft class net/minecraft/server/MinecraftServer; whichever is installed last wins |
| CraftBukkit with Forge (MCPC) r4.1 / More Pistons 1.0-mc1.2.5 | Both contain Minecraft class net/minecraft/server/BlockPiston; whichever is installed last wins |
| CraftBukkit with Forge (MCPC) r4.1 / MoreCreative 2.5 | Both default to item ID 257-281, 283-289, 291, 293-310, 312-314, 316-317, 321-323, 325-326, 328-329, 332-338, 340-347, 351-359, 362-370, 372, 375-379 |
| CraftBukkit with Forge (MCPC) r4.1 / MorePaintingsXtremeEdition 1.2.4 | Both default to item ID 321 |
| CraftBukkit with Forge (MCPC) r4.1 / MorePaintingsXtremeEdition 1.2.5 | Both default to item ID 321 |
| CraftBukkit with Forge (MCPC) r4.1 / Mystcraft 0.9.1.02 | Both contain Minecraft class net/minecraft/server/ChunkProviderServer, net/minecraft/server/EntityItem, net/minecraft/server/EntityPlayer, net/minecraft/server/ItemWorldMap, net/minecraft/server/MinecraftServer, net/minecraft/server/MinecraftServer$1, net/minecraft/server/NetServerHandler, net/minecraft/server/World, net/minecraft/server/WorldMap, net/minecraft/server/WorldProvider; whichever is installed last wins |
| CraftBukkit with Forge (MCPC) r4.1 / Railcraft 5.3.3 | Both default to block ID 85 |
| CraftBukkit with Forge (MCPC) r4.1 / Railcraft 5.4.7 | Both default to block ID 85 |
| CraftBukkit with Forge (MCPC) r4.1 / Railcraft 5.4.7b | Both default to block ID 85 |
| CraftBukkit with Forge (MCPC) r4.1 / Railcraft 6.0.0pre25 | Both default to block ID 85 |
| CraftBukkit with Forge (MCPC) r4.1 / SeasonCraftory 0.8.5 | Both default to block ID 2, 18, 78-79 |
| CraftBukkit with Forge (MCPC) r4.1 / Single Player Commands 3.2.2 | Both default to block ID 51 |
| CraftBukkit with Forge (MCPC) r4.1 / Spooncraft Mod 1.0 | Both default to item ID 2256-2260 |
| CraftBukkit with Forge (MCPC) r4.1 / TerraFirmaCraft b2-build48g | Both default to block ID 5-6, 17-18, 31, 37-40, 53-54, 58-59, 78-79, 83, 106 |
| CraftBukkit with Forge (MCPC) r4.1 / TerraFirmaCraft b2-build48g | Both default to item ID 280, 297, 319-320, 344, 349-351, 363-366 |
| CraftBukkit with Forge (MCPC) r4.1 / TerraFirmaCraft b2-build48g | Both contain Minecraft class net/minecraft/server/MinecraftServer; whichever is installed last wins |
| CraftBukkit with Forge (MCPC) r4.1 / The Legend of Notch beta1031 | Both default to item ID 267-268, 272, 276, 283 |
| CraftBukkit with Forge (MCPC) r4.1 / ThrowableSlimeballs unversioned | Both default to item ID 341 |
| CraftBukkit with Forge (MCPC) r4.1 / Throwing Bricks Mod 1.0 | Both default to item ID 336 |
| CraftBukkit with Forge (MCPC) r4.1 / Tools Plus 1.0 | Both default to item ID 2256-2262 |
| CraftBukkit with Forge (MCPC) r4.1 / Treecapitator 1.2.5.e | Both default to block ID 17 |
| CraftBukkit with Forge (MCPC) r4.1 / Treecapitator 1.2.5.h | Both default to block ID 17 |
| CraftBukkit with Forge (MCPC) r4.1 / Treecapitator unversioned | Both default to block ID 17 |
| CraftBukkit with Forge (MCPC) r4.1 / TreeFeller 1.3 | Both default to block ID 17 |
| CraftBukkit with Forge (MCPC) r4.1 / VisBees 1.4.8.3.r1 | Both default to item ID 256 |
| CraftBukkit with Forge (MCPC) r4.1 / WorldEditCUI unversioned | Both default to block ID 51 |
| CraftBukkit with Forge (MCPC) r4.1 / Zeppelin 0.30 | Both default to block ID 7 |
| CraftBukkit with Forge (MCPC) r4.1 / Zeppelin 0.31 | Both default to block ID 7 |
| CraftCreation 1.0.3 / ProjectRed 4.3.5.30 | Both default to item ID 9121 |
| CraftCreation 1.0.3 / ProjectRed 4.3.7.32 | Both default to item ID 9121 |
| CraftGuide 1.5.0 / MoreCreative 2.5 | Both default to item ID 259, 268-269, 277, 286, 295, 306 |
| CraftGuide 1.5.0 / The Legend of Notch beta1031 | Both default to item ID 268 |
| Crafting Table II 1 / IceAge Dimension Mod 2.0-by | Both default to block ID 235 |
| Crafting Table II 1 / Jammy Furniture Mod 3.6 | Both default to block ID 235 |
| Crafting Table II 1 / The Eternal Frost Mod 1.2 | Both default to block ID 235 |
| Crafting Table II 1 / Tropicraft 3.0.5 | Both default to block ID 235 |
| Crafting Table III 1.8 / Drinks mod unversioned | Both default to block ID 126 |
| Crafting Table III 1.8 / Insta House 1.0 | Both default to block ID 126 |
| Crafting Table III 1.8 / More Blocks 1.0.0 | Both default to block ID 126 |
| Crafting Table III 1.8 / Real Life unversioned | Both default to block ID 126 |
| Crafting Table III 1.8 / SecretRoomsMod 4.0 | Both default to block ID 126 |
| Crafting Table III 1.8 / SecretRoomsMod 4.0.2 | Both default to block ID 126 |
| Crafting Table III 1.8 / Skyhouse 1.0 | Both default to block ID 126 |
| Crafting Table III b1.2 / Drinks mod unversioned | Both default to block ID 126 |
| Crafting Table III b1.2 / Goblins Mod 3.9.1 | Both default to item ID 356 |
| Crafting Table III b1.2 / Insta House 1.0 | Both default to block ID 126 |
| Crafting Table III b1.2 / More Blocks 1.0.0 | Both default to block ID 126 |
| Crafting Table III b1.2 / MoreCreative 2.5 | Both default to item ID 356 |
| Crafting Table III b1.2 / Real Life unversioned | Both default to block ID 126 |
| Crafting Table III b1.2 / SecretRoomsMod 4.0 | Both default to block ID 126 |
| Crafting Table III b1.2 / SecretRoomsMod 4.0.2 | Both default to block ID 126 |
| Crafting Table III b1.2 / Skyhouse 1.0 | Both default to block ID 126 |
| Creative Mode registeredBlocksList Removed unversioned / GravityCraft beta3 | Both contain Minecraft class aff; whichever is installed last wins |
| Creative Mode registeredBlocksList Removed unversioned / Green Stone Wire Mod 0.2.4 | Both contain Minecraft class aff; whichever is installed last wins |
| Creative Mode registeredBlocksList Removed unversioned / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class aff, so it goes in after Forge and may undo part of it |
| Creative Mode registeredBlocksList Removed unversioned / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class aff, so it goes in after Forge and may undo part of it |
| Creative Mode registeredBlocksList Removed unversioned / MoreCreative 2.5 | Both contain Minecraft class aff; whichever is installed last wins |
| CustomNPCs 0.11.10 / MoreCreative 2.5 | Both default to item ID 570 |
| CustomNPCs 0.11.10 / SDKs Mods 1 | Both default to entity ID 135-142 |
| CustomNPCs 0.13.3 / Jammy Furniture Mod 3.6 | Both default to block ID 250-251 |
| CustomNPCs 0.13.3 / Jammy Furniture Mod 780 | Both default to block ID 250-251 |
| CustomNPCs 0.13.3 / Quicksand Mod 2.0 | Both default to block ID 250 |
| CustomNPCs 0.13.3 / SDKs Mods 1 | Both default to entity ID 135-145 |
| CustomNPCs 0.13.3 / Solar Apocalypse 3.5 | Both default to block ID 251 |
| CustomNPCs 0.13.3 / Vacuum unversioned | Both default to block ID 250 |
| CustomNPCs 0.13.3 / Wildgrass 1.1 | Both default to block ID 251 |
| Damage mod v3.8 / GravityCraft beta3 | Both contain Minecraft class acq; whichever is installed last wins |
| Damage mod v3.8 / Gulliver 0.8.1 | Both contain Minecraft class acq; whichever is installed last wins |
| Damage mod v3.8 / LOTR MOD unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| Damage mod v3.8 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class acq, so it goes in after Forge and may undo part of it |
| Damage mod v3.8 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class acq, so it goes in after Forge and may undo part of it |
| Damage mod v3.8 / OptiFine 1.2.5-hd-c6 | Both contain Minecraft class acq; whichever is installed last wins |
| Damage mod v3.8 / OptiFine 6 | Both contain Minecraft class acq; whichever is installed last wins |
| Damage mod v3.8 / OptiFine unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| Damage mod v3.8 / Stepup unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| Damage mod v3.8 / ThrowableSlimeballs unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| Damage mod v3.8 / ZombieCraft unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| DarkShadows v2.1 / Death Chest unversioned | Both contain Minecraft class aak; whichever is installed last wins |
| DarkShadows v2.1 / Decoratives Mod 1.4.0 | Both default to block ID 160-168 |
| DarkShadows v2.1 / Empire unversioned | Both default to block ID 160 |
| DarkShadows v2.1 / EnergyCraft 0.1 | Both default to block ID 165 |
| DarkShadows v2.1 / ExtraBiomesXL 1.18 | Both default to block ID 152-156, 160-168 |
| DarkShadows v2.1 / Fishing Block unversioned | Both default to block ID 160 |
| DarkShadows v2.1 / Fishing Block v3 | Both default to block ID 160 |
| DarkShadows v2.1 / Glacier Ice 3.0 | Both default to block ID 160 |
| DarkShadows v2.1 / Grim3212's Mods 3212 | Both default to block ID 167 |
| DarkShadows v2.1 / HappyCampers 2.7 | Both default to block ID 160-161, 163 |
| DarkShadows v2.1 / HeadTrophy unversioned | Both default to block ID 152-156, 160-166 |
| DarkShadows v2.1 / LOTR MOD unversioned | Both contain Minecraft class aak; whichever is installed last wins |
| DarkShadows v2.1 / Magma New 11 | Both default to block ID 160 |
| DarkShadows v2.1 / MinecraftExtra unversioned | Both default to block ID 160 |
| DarkShadows v2.1 / More Ores Mod 2267359 | Both default to block ID 161-168 |
| DarkShadows v2.1 / MoreBlocksMod unversioned | Both default to block ID 160-168 |
| DarkShadows v2.1 / Pam's EarthCraft 1.6.5 | Both default to block ID 167 |
| DarkShadows v2.1 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 165-166, 168 |
| DarkShadows v2.1 / Particleman 1.4 | Both default to block ID 160 |
| DarkShadows v2.1 / RanaCraft 11 | Both default to block ID 165 |
| DarkShadows v2.1 / RedPower 2 2.0p | Both default to block ID 152, 155 |
| DarkShadows v2.1 / RedPower 2 2.0pr5b2 | Both default to block ID 152, 155 |
| DarkShadows v2.1 / RedPower 2 r5b2 | Both default to block ID 152, 155 |
| DarkShadows v2.1 / RunningPad unversioned | Both default to block ID 160 |
| DarkShadows v2.1 / SDKs Mods 1 | Both default to item ID 2756-2758 |
| DarkShadows v2.1 / SeasonCraftory 0.8.5 | Both default to block ID 164 |
| DarkShadows v2.1 / SpringCoins 1.0.0 | Both default to block ID 155 |
| DarkShadows v2.1 / Steve's Carts 1.4.4 | Both default to block ID 168 |
| DarkShadows v2.1 / Steve's Carts 1.5.0 | Both default to block ID 168 |
| DarkShadows v2.1 / Steve's Carts 1.5.1 | Both default to block ID 168 |
| DarkShadows v2.1 / Toomuchtnt 1.1 | Both default to block ID 152-156, 160-166 |
| DarkShadows v2.1 / Trampoline Mod 1.8-by | Both default to block ID 160-161 |
| DarkShadows v2.1 / Useful Storage 1.0 | Both default to block ID 167-168 |
| DarkShadows v2.1 / YouAreHerobrine mod 1.3 | Both default to block ID 160-161 |
| DarkShadows v2.1 / Zombie Hunt 2.02 | Both default to block ID 152-154 |
| Death Chest unversioned / LOTR MOD unversioned | Both contain Minecraft class aak; whichever is installed last wins |
| Decoratives Mod 1.4.0 / Empire unversioned | Both default to block ID 160 |
| Decoratives Mod 1.4.0 / EnergyCraft 0.1 | Both default to block ID 165 |
| Decoratives Mod 1.4.0 / ExtraBiomesXL 1.18 | Both default to block ID 160-172 |
| Decoratives Mod 1.4.0 / Fishing Block unversioned | Both default to block ID 160 |
| Decoratives Mod 1.4.0 / Fishing Block v3 | Both default to block ID 160 |
| Decoratives Mod 1.4.0 / FruitCraftory 1.0.4 | Both default to block ID 170-172 |
| Decoratives Mod 1.4.0 / Glacier Ice 3.0 | Both default to block ID 160 |
| Decoratives Mod 1.4.0 / Grim3212's Mods 3212 | Both default to block ID 167 |
| Decoratives Mod 1.4.0 / HappyCampers 2.7 | Both default to block ID 160-161, 163 |
| Decoratives Mod 1.4.0 / HeadTrophy unversioned | Both default to block ID 160-166 |
| Decoratives Mod 1.4.0 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 170-172 |
| Decoratives Mod 1.4.0 / Lost Miner 1.0.2 | Both default to block ID 170 |
| Decoratives Mod 1.4.0 / Magma New 11 | Both default to block ID 160 |
| Decoratives Mod 1.4.0 / MinecraftExtra unversioned | Both default to block ID 160 |
| Decoratives Mod 1.4.0 / More Ores Mod 2267359 | Both default to block ID 161-169 |
| Decoratives Mod 1.4.0 / MoreBlocksMod unversioned | Both default to block ID 160-169 |
| Decoratives Mod 1.4.0 / Pam's EarthCraft 1.6.5 | Both default to block ID 167 |
| Decoratives Mod 1.4.0 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 165-166, 168-170 |
| Decoratives Mod 1.4.0 / Particleman 1.4 | Both default to block ID 160 |
| Decoratives Mod 1.4.0 / RanaCraft 11 | Both default to block ID 165 |
| Decoratives Mod 1.4.0 / RunningPad unversioned | Both default to block ID 160 |
| Decoratives Mod 1.4.0 / SeasonCraftory 0.8.5 | Both default to block ID 164 |
| Decoratives Mod 1.4.0 / Steve's Carts 1.4.4 | Both default to block ID 168-172 |
| Decoratives Mod 1.4.0 / Steve's Carts 1.5.0 | Both default to block ID 168-172 |
| Decoratives Mod 1.4.0 / Steve's Carts 1.5.1 | Both default to block ID 168-172 |
| Decoratives Mod 1.4.0 / Toomuchtnt 1.1 | Both default to block ID 160-166 |
| Decoratives Mod 1.4.0 / Trampoline Mod 1.8-by | Both default to block ID 160-161 |
| Decoratives Mod 1.4.0 / UgoCraft unversioned | Both default to block ID 170-171 |
| Decoratives Mod 1.4.0 / Useful Storage 1.0 | Both default to block ID 167-170 |
| Decoratives Mod 1.4.0 / YouAreHerobrine mod 1.3 | Both default to block ID 160-161 |
| Dexmark 5 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 198-199 |
| Dexmark 5 / The Eternal Frost Mod 1.2 | Both default to block ID 198-199 |
| Dexmark unversioned / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 198-199 |
| Dexmark unversioned / The Eternal Frost Mod 1.2 | Both default to block ID 198-199 |
| DiamondRush unversioned / Gemscraft unversioned | Both default to block ID 143-144 |
| DiamondRush unversioned / Mo Gems unversioned | Both default to block ID 143-144 |
| DiamondRush unversioned / NeoMelaphyre unversioned | Both default to block ID 143 |
| DiamondRush unversioned / RedPower 2 2.0p | Both default to block ID 143-144 |
| DiamondRush unversioned / RedPower 2 2.0pr5b2 | Both default to block ID 143-144 |
| DiamondRush unversioned / RedPower 2 r5b2 | Both default to block ID 143-144 |
| DiamondRush unversioned / Toomuchtnt 1.1 | Both default to block ID 143-144 |
| Dimensional Orizon 0.20 / InfiCraft 1.2.5 | Both default to block ID 3211-3240 |
| Dimensional Orizon 0.20 / InfiCraft 1.2.5 | Both default to item ID 10998-11035 |
| Dimensional Orizon 1.0.14 / InfiCraft 1.2.5 | Both default to block ID 3211-3240 |
| Dimensional Orizon 1.0.14 / InfiCraft 1.2.5 | Both default to item ID 10998-11035 |
| Dimensional Orizon 1.0.8 / InfiCraft 1.2.5 | Both default to block ID 3211-3240 |
| Dimensional Orizon 1.0.8 / InfiCraft 1.2.5 | Both default to item ID 10998-11035 |
| DimensionAPI 1.5.1 / FM DebugMod 1 | Both contain Minecraft class aiy; whichever is installed last wins |
| DimensionAPI 1.5.1 / GravityCraft beta3 | Both contain Minecraft class ack, aia, aiy, alb; whichever is installed last wins |
| DimensionAPI 1.5.1 / Gulliver 0.8.1 | Both contain Minecraft class aan; whichever is installed last wins |
| DimensionAPI 1.5.1 / HCR Mod unversioned | Both contain Minecraft class uy; whichever is installed last wins |
| DimensionAPI 1.5.1 / LOTR MOD unversioned | Both contain Minecraft class aan, aiy; whichever is installed last wins |
| DimensionAPI 1.5.1 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class ack, aia, aiy, alb, so it goes in after Forge and may undo part of it |
| DimensionAPI 1.5.1 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class ack, aia, aiy, alb, so it goes in after Forge and may undo part of it |
| DimensionAPI 1.5.1 / Risugami's ModLoader unversioned | Both contain Minecraft class alb; whichever is installed last wins |
| DimensionAPI 1.5.1 / Mystcraft 0.8.6b-forge-3.3.7.135 | Both contain Minecraft class alb; whichever is installed last wins |
| DimensionAPI 1.5.1 / Mystcraft 0.8.6b-other-build | Both contain Minecraft class alb; whichever is installed last wins |
| DimensionAPI 1.5.1 / Mystcraft 0.9.1.02 | Both contain Minecraft class aia, alb; whichever is installed last wins |
| DimensionAPI 1.5.1 / NiceGUI Latest unversioned | Both contain Minecraft class uy; whichever is installed last wins |
| DimensionAPI 1.5.1 / Rei's Minimap 3.0-04 | Both contain Minecraft class aiy; whichever is installed last wins |
| DimensionAPI 1.5.1 / Rei's Minimap 3.2-04 | Both contain Minecraft class aiy; whichever is installed last wins |
| DimensionAPI 1.5.1 / Rei's Minimap 3.2-05 | Both contain Minecraft class aiy; whichever is installed last wins |
| DimensionAPI 1.5.1 / TerraFirmaCraft b2-build48g | Both contain Minecraft class alb; whichever is installed last wins |
| DimensionAPI 1.5.1 / UsefulPlus unversioned | Both contain Minecraft class aiy; whichever is installed last wins |
| DimensionAPI 1.5.1 / VillageInfo unversioned | Both contain Minecraft class aiy; whichever is installed last wins |
| DimensionAPI 1.5.1 / WASTELAND MOD unversioned | Both contain Minecraft class alb; whichever is installed last wins |
| DimensionAPI 1.5.1 / WMLLStable 21125 | Both contain Minecraft class aiy; whichever is installed last wins |
| DimensionAPI 1.5.1 / World Downloader Mod by Nairol unversioned | Both contain Minecraft class ack; whichever is installed last wins |
| Doggy Talents 2.2.1 / Ender Gem unversioned | Both default to item ID 5256 |
| Doggy Talents 2.2.1 / Evil Boy unversioned | Both default to item ID 5267 |
| Doggy Talents 2.2.1 / Insta House 1.0 | Both default to item ID 5256 |
| Doggy Talents 2.2.1 / More Ores Mod 2267359 | Both default to item ID 5256, 5263-5265 |
| Doggy Talents 2.2.1 / Nap 1.0 | Both default to item ID 5257 |
| Doggy Talents 2.2.1 / Newbie Items 4.0 | Both default to item ID 5256, 5258 |
| Doggy Talents 2.2.1 / Pam's HarvestCraft 5.3.8.2 | Both default to item ID 5257-5258, 5262-5268 |
| Doggy Talents 2.2.1 / Project guns 2331396 | Both default to item ID 5256-5258 |
| Doggy Talents 2.2.1 / SimpleGuns 7.0 | Both default to item ID 5256-5258, 5262-5268 |
| Doggy Talents 2.2.1 / Wands Mod unversioned | Both default to item ID 5256-5258, 5262-5264 |
| Doggy Talents 223 / Ender Gem unversioned | Both default to item ID 5256 |
| Doggy Talents 223 / Evil Boy unversioned | Both default to item ID 5267 |
| Doggy Talents 223 / Insta House 1.0 | Both default to item ID 5256 |
| Doggy Talents 223 / More Ores Mod 2267359 | Both default to item ID 5256, 5263-5265 |
| Doggy Talents 223 / Nap 1.0 | Both default to item ID 5257 |
| Doggy Talents 223 / Newbie Items 4.0 | Both default to item ID 5256, 5258 |
| Doggy Talents 223 / Pam's HarvestCraft 5.3.8.2 | Both default to item ID 5257-5258, 5262-5268 |
| Doggy Talents 223 / Project guns 2331396 | Both default to item ID 5256-5258 |
| Doggy Talents 223 / SimpleGuns 7.0 | Both default to item ID 5256-5258, 5262-5268 |
| Doggy Talents 223 / Wands Mod unversioned | Both default to item ID 5256-5258, 5262-5264 |
| Dr O's Modpack 2 / DumbMobs unversioned | Both contain Minecraft class cu; whichever is installed last wins |
| Dr O's Modpack 2 / Dustmod 0.6.1c | Both default to block ID 220, 222 |
| Dr O's Modpack 2 / Fire Block unversioned | Both default to block ID 220 |
| Dr O's Modpack 2 / Forbidden Forest 1.02 | Both default to block ID 210-217, 219-220, 222-223 |
| Dr O's Modpack 2 / Gemscraft unversioned | Both default to item ID 656-659 |
| Dr O's Modpack 2 / Goblins Mod 3.8.7 | Both default to block ID 207-212, 214 |
| Dr O's Modpack 2 / Goblins Mod 3.9.1 | Both default to block ID 207-213 |
| Dr O's Modpack 2 / GRAVITY SCIENCE 0.4 | Both default to block ID 207-213 |
| Dr O's Modpack 2 / GravityCraft beta3 | Both contain Minecraft class we; whichever is installed last wins |
| Dr O's Modpack 2 / Grim3212's Mods 3212 | Both default to block ID 207-220, 222 |
| Dr O's Modpack 2 / Gulliver 0.8.1 | Both contain Minecraft class cu, we; whichever is installed last wins |
| Dr O's Modpack 2 / ImprovedFirstPersonMod r3 | Both contain Minecraft class we; whichever is installed last wins |
| Dr O's Modpack 2 / Italian Food 2.1.2 | Both default to block ID 217-220, 222-223 |
| Dr O's Modpack 2 / Jammy Furniture Mod 3.6 | Both default to block ID 207-220, 222-223 |
| Dr O's Modpack 2 / Jammy Furniture Mod 780 | Both default to block ID 207-220, 222-223 |
| Dr O's Modpack 2 / LightMod 1.0 | Both default to block ID 210-216 |
| Dr O's Modpack 2 / LOTR MOD unversioned | Both contain Minecraft class we; whichever is installed last wins |
| Dr O's Modpack 2 / Melon Equipment Mod 1.0 | Both contain Minecraft class we; whichever is installed last wins |
| Dr O's Modpack 2 / MiddleAgesMod 1.2.2 | Both default to block ID 207-212 |
| Dr O's Modpack 2 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class cu, we, so it goes in after Forge and may undo part of it |
| Dr O's Modpack 2 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class cu, we, so it goes in after Forge and may undo part of it |
| Dr O's Modpack 2 / Mo Gems unversioned | Both default to item ID 656-659 |
| Dr O's Modpack 2 / ModLoaderMP 1 | Both contain Minecraft class jj; whichever is installed last wins |
| Dr O's Modpack 2 / More Pistons 0.9.6 | Both default to block ID 210-218 |
| Dr O's Modpack 2 / More Pistons 0.9.9 | Both default to block ID 210-218 |
| Dr O's Modpack 2 / More Pistons 1.0 | Both default to block ID 210-220 |
| Dr O's Modpack 2 / More Pistons 1.0-mc1.2.5 | Both default to block ID 210-220 |
| Dr O's Modpack 2 / More Stairs and Hidden Lights unversioned | Both default to block ID 217-220, 222-223 |
| Dr O's Modpack 2 / MoreCreative 2.5 | Both default to item ID 344 |
| Dr O's Modpack 2 / MoreOres 2 | Both default to block ID 207-209 |
| Dr O's Modpack 2 / Museraes Tweaks unversioned | Both contain Minecraft class cu, jj, uj; whichever is installed last wins |
| Dr O's Modpack 2 / Mystcraft 0.9.1.02 | Both contain Minecraft class jj; whichever is installed last wins |
| Dr O's Modpack 2 / ObsidianIngots 3.1.5 | Both default to block ID 211-213, 219 |
| Dr O's Modpack 2 / Old Bow Mod 1.2 | Both default to item ID 656 |
| Dr O's Modpack 2 / Pam's EarthCraft 1.6.5 | Both default to block ID 207-212 |
| Dr O's Modpack 2 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 215-217 |
| Dr O's Modpack 2 / Player API render-1.4 | Both contain Minecraft class we; whichever is installed last wins |
| Dr O's Modpack 2 / Railcraft 5.3.3 | Both default to block ID 207-209 |
| Dr O's Modpack 2 / Railcraft 5.4.7 | Both default to block ID 207-209 |
| Dr O's Modpack 2 / Railcraft 5.4.7b | Both default to block ID 207-209 |
| Dr O's Modpack 2 / Railcraft 6.0.0pre25 | Both default to block ID 207-211 |
| Dr O's Modpack 2 / Ramsbeckite 1.0 | Both default to item ID 656-659 |
| Dr O's Modpack 2 / RanaCraft 11 | Both contain Minecraft class we; whichever is installed last wins |
| Dr O's Modpack 2 / Render Player API 1.3 | Both contain Minecraft class we; whichever is installed last wins |
| Dr O's Modpack 2 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| Dr O's Modpack 2 / SimpleGuns 7.0 | Both default to block ID 207-214 |
| Dr O's Modpack 2 / Staff of Lightning unversioned | Both default to item ID 656 |
| Dr O's Modpack 2 / TerraFirmaCraft b2-build48g | Both default to item ID 344 |
| Dr O's Modpack 2 / The Eternal Frost Mod 1.2 | Both default to block ID 207-208, 210-219, 222-223 |
| Dr O's Modpack 2 / The Legend of Notch beta1031 | Both default to block ID 207 |
| Dr O's Modpack 2 / Toms Mods BlockExpansion 1.2 | Both default to block ID 207-210 |
| Dr O's Modpack 2 / Tornadoes 1.0 | Both default to block ID 210 |
| Dr O's Modpack 2 / Tornadoes 1.1 | Both default to block ID 210 |
| Dr O's Modpack 2 / Trinia unversioned | Both default to block ID 210-211, 214-215 |
| Dr O's Modpack 2 / Tropicraft 3.0.5 | Both default to block ID 210-211, 213-219, 222-223 |
| Dr O's Modpack 2 / UsefulPlus unversioned | Both contain Minecraft class jj; whichever is installed last wins |
| Dr O's Modpack 2 / VariableDispenser 1.0.1 | Both default to block ID 216 |
| Dr O's Modpack 2 / VariationTorch 1.0.0 | Both default to block ID 211-215 |
| Drinks mod unversioned / Experience Bottler r1.0 | Both default to block ID 125 |
| Drinks mod unversioned / Insta House 1.0 | Both default to block ID 126 |
| Drinks mod unversioned / MiddleAgesMod 1.2.2 | Both default to item ID 2282 |
| Drinks mod unversioned / MineFactory Reloaded 1.5.3 | Both default to block ID 125 |
| Drinks mod unversioned / MineFactory Reloaded 1.5.3-mc1.2.5 | Both default to block ID 125 |
| Drinks mod unversioned / Mini Tools unversioned | Both default to item ID 2267-2275, 2277-2279, 2281-2285 |
| Drinks mod unversioned / More Blocks 1.0.0 | Both default to block ID 125-126 |
| Drinks mod unversioned / More Craft unversioned | Both default to item ID 2267-2269, 2271-2272 |
| Drinks mod unversioned / Real Life unversioned | Both default to block ID 125-126 |
| Drinks mod unversioned / SecretRoomsMod 4.0 | Both default to block ID 125-126 |
| Drinks mod unversioned / SecretRoomsMod 4.0.2 | Both default to block ID 125-126 |
| Drinks mod unversioned / Skyhouse 1.0 | Both default to block ID 125-126 |
| Drinks mod unversioned / Snail Mod 1.2.0 | Both default to block ID 125 |
| DumbMobs unversioned / Enderman Dont Pickup Blocks Mod 12.1 | Both contain Minecraft class jg; whichever is installed last wins |
| DumbMobs unversioned / GeneticsMod unversioned | Both contain Minecraft class ajg, qr, rd, un; whichever is installed last wins |
| DumbMobs unversioned / GoldGamerModPack 1.2 | Both contain Minecraft class rd; whichever is installed last wins |
| DumbMobs unversioned / Gulliver 0.8.1 | Both contain Minecraft class akz, cu, ed, jg, qr, rd, tl, un, uo; whichever is installed last wins |
| DumbMobs unversioned / HarderDays 2.6 | Both contain Minecraft class ajg, jg, xr; whichever is installed last wins |
| DumbMobs unversioned / Human Villagers 1.5 | Both contain Minecraft class ed; whichever is installed last wins |
| DumbMobs unversioned / LOTR MOD unversioned | Both contain Minecraft class ed; whichever is installed last wins |
| DumbMobs unversioned / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class cu, jg, uo, so it goes in after Forge and may undo part of it |
| DumbMobs unversioned / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class cu, jg, uo, so it goes in after Forge and may undo part of it |
| DumbMobs unversioned / Mo' Zombies 2.0.2 | Both contain Minecraft class un; whichever is installed last wins |
| DumbMobs unversioned / Museraes Tweaks unversioned | Both contain Minecraft class cu, jg, qr, rd, un; whichever is installed last wins |
| DumbMobs unversioned / Mystcraft 0.9.1.02 | Both contain Minecraft class jg, un; whichever is installed last wins |
| DumbMobs unversioned / RanaCraft 11 | Both contain Minecraft class ajg; whichever is installed last wins |
| DumbMobs unversioned / UsefulCrafts 1.4 | Both contain Minecraft class qr; whichever is installed last wins |
| DumbMobs unversioned / World Tweaks 2 | Both contain Minecraft class qr, rd, un; whichever is installed last wins |
| DumbMobs unversioned / World Tweaks unversioned | Both contain Minecraft class qr, rd, un; whichever is installed last wins |
| DumbMobs unversioned / ZombieCraft unversioned | Both contain Minecraft class ajg, ed, tl, xr; whichever is installed last wins |
| DumbMobs unversioned / Zombires unversioned | Both contain Minecraft class ajg; whichever is installed last wins |
| Dustmod 0.6.1c / ExtraBiomesXL 1.18 | Both default to block ID 150 |
| Dustmod 0.6.1c / Fire Block unversioned | Both default to block ID 220 |
| Dustmod 0.6.1c / FishCraftory 2.0.1 | Both default to block ID 150 |
| Dustmod 0.6.1c / Forbidden Forest 1.02 | Both default to block ID 220-222 |
| Dustmod 0.6.1c / Grim3212's Mods 3212 | Both default to block ID 220-222 |
| Dustmod 0.6.1c / HeadTrophy unversioned | Both default to block ID 150 |
| Dustmod 0.6.1c / Italian Food 2.1.2 | Both default to block ID 220-222 |
| Dustmod 0.6.1c / Jammy Furniture Mod 3.6 | Both default to block ID 220-222 |
| Dustmod 0.6.1c / Jammy Furniture Mod 780 | Both default to block ID 220-222 |
| Dustmod 0.6.1c / Lightsaber 0.4 | Both default to block ID 150 |
| Dustmod 0.6.1c / More Pistons 1.0 | Both default to block ID 220 |
| Dustmod 0.6.1c / More Pistons 1.0-mc1.2.5 | Both default to block ID 220 |
| Dustmod 0.6.1c / More Stairs and Hidden Lights unversioned | Both default to block ID 220-222 |
| Dustmod 0.6.1c / RedPower 2 2.0p | Both default to block ID 150 |
| Dustmod 0.6.1c / RedPower 2 2.0pr5b2 | Both default to block ID 150 |
| Dustmod 0.6.1c / RedPower 2 r5b2 | Both default to block ID 150 |
| Dustmod 0.6.1c / The Eternal Frost Mod 1.2 | Both default to block ID 221-222 |
| Dustmod 0.6.1c / The Eternal Frost Mod 1.2 | Both default to item ID 1486-1490, 1496 |
| Dustmod 0.6.1c / Toomuchtnt 1.1 | Both default to block ID 150 |
| Dustmod 0.6.1c / Tropicraft 3.0.5 | Both default to block ID 221-222 |
| Dustmod 0.6.1c / Zombie Hunt 2.02 | Both default to block ID 150 |
| Eat the animals 1.2.5 / Hunger Tweaks 1.2.5 | Both contain Minecraft class ih; whichever is installed last wins |
| Eat the animals 1.2.5 / Xtra Food 1.0.5 | Both default to item ID 956 |
| Eat the animals 1.2.5 / You Did This To Yourself 2 | Both contain Minecraft class kp; whichever is installed last wins |
| Eat the animals unversioned / Xtra Food 1.0.5 | Both default to item ID 956 |
| Eggs unversioned / GeneticsMod unversioned | Both contain Minecraft class aao; whichever is installed last wins |
| Eggs unversioned / Human Mod unversioned | Both contain Minecraft class aao; whichever is installed last wins |
| Eggs unversioned / LOTR MOD unversioned | Both contain Minecraft class aao; whichever is installed last wins |
| Eggs unversioned / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class aao, so it goes in after Forge and may undo part of it |
| Eggs unversioned / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class aao, so it goes in after Forge and may undo part of it |
| Eggs unversioned / Mo' Zombies 2.0.2 | Both contain Minecraft class aao; whichever is installed last wins |
| Eggs unversioned / More Spawn Eggs unversioned | Both contain Minecraft class aao; whichever is installed last wins |
| Eggs unversioned / Pigman Mod unversioned | Both contain Minecraft class aao; whichever is installed last wins |
| Eggs unversioned / ThrowableSlimeballs unversioned | Both contain Minecraft class aao; whichever is installed last wins |
| Eggs unversioned / UsefulCrafts 1.4 | Both contain Minecraft class aao; whichever is installed last wins |
| Elemental Crystals 0.1 / RedPower 2 2.0p | Both default to block ID 137 |
| Elemental Crystals 0.1 / RedPower 2 2.0pr5b2 | Both default to block ID 137 |
| Elemental Crystals 0.1 / RedPower 2 r5b2 | Both default to block ID 137 |
| Elemental Crystals 0.1 / SecretRoomsMod 4.0 | Both default to block ID 137 |
| Elemental Crystals 0.1 / SecretRoomsMod 4.0.2 | Both default to block ID 137 |
| Elemental Crystals 0.1 / The Twilight Forest 1.10.1 | Both default to block ID 137 |
| Elemental Crystals 0.1 / The Twilight Forest 1.8.0 | Both default to block ID 137 |
| Elemental Crystals 0.1 / The Twilight Forest 1.9.0 | Both default to block ID 137 |
| ElementalCreepers 2.3 / Minecraftminions unversioned | Both default to entity ID 17 |
| ElementalCreepers 2.3 / Minions unversioned | Both default to entity ID 17 |
| ElementalCreepers 2.3 / Star Wars mod (Alpha) alpha-0.2.21.2.5 | Both default to entity ID 12-26 |
| Empire unversioned / ExtraBiomesXL 1.18 | Both default to block ID 160 |
| Empire unversioned / Fishing Block unversioned | Both default to block ID 160 |
| Empire unversioned / Fishing Block v3 | Both default to block ID 160 |
| Empire unversioned / Glacier Ice 3.0 | Both default to block ID 160 |
| Empire unversioned / Goblins Mod 3.9.1 | Both default to item ID 418 |
| Empire unversioned / HappyCampers 2.7 | Both default to block ID 160 |
| Empire unversioned / HeadTrophy unversioned | Both default to block ID 160 |
| Empire unversioned / Magma New 11 | Both default to block ID 160 |
| Empire unversioned / MinecraftExtra unversioned | Both default to block ID 160 |
| Empire unversioned / MoreBlocksMod unversioned | Both default to block ID 160 |
| Empire unversioned / Particleman 1.4 | Both default to block ID 160 |
| Empire unversioned / Quidcraft 1.2.5-q | Both default to item ID 418, 424, 426 |
| Empire unversioned / RunningPad unversioned | Both default to block ID 160 |
| Empire unversioned / Thirstmod 0.6.3 | Both default to item ID 418 |
| Empire unversioned / Toomuchtnt 1.1 | Both default to block ID 160 |
| Empire unversioned / Trampoline Mod 1.8-by | Both default to block ID 160 |
| Empire unversioned / YouAreHerobrine mod 1.3 | Both default to block ID 160 |
| Endangered Mobs 1.1 / GeneticsMod unversioned | Both default to item ID 9317-9322 |
| Ender Gem unversioned / Glorite 1.1 | Both default to item ID 2259 |
| Ender Gem unversioned / Insta House 1.0 | Both default to item ID 5256 |
| Ender Gem unversioned / More Ores Mod 2267359 | Both default to item ID 5256 |
| Ender Gem unversioned / Newbie Items 4.0 | Both default to item ID 5256 |
| Ender Gem unversioned / Project guns 2331396 | Both default to item ID 5256 |
| Ender Gem unversioned / SimpleGuns 7.0 | Both default to item ID 5256 |
| Ender Gem unversioned / Spooncraft Mod 1.0 | Both default to item ID 2259 |
| Ender Gem unversioned / Tools Plus 1.0 | Both default to item ID 2259 |
| Ender Gem unversioned / Wands Mod unversioned | Both default to item ID 5256 |
| EnderBLock 0.10 / ExtraBiomesXL 1.18 | Both default to block ID 151 |
| EnderBLock 0.10 / Glorite 1.1 | Both default to item ID 1257 |
| EnderBLock 0.10 / Grim3212's Mods 3212 | Both default to item ID 1257 |
| EnderBLock 0.10 / HeadTrophy unversioned | Both default to block ID 151 |
| EnderBLock 0.10 / Obsidian items unversioned | Both default to block ID 151 |
| EnderBLock 0.10 / Pacman v0.1 | Both default to item ID 1257 |
| EnderBLock 0.10 / Rainbow Items unversioned | Both default to block ID 151 |
| EnderBLock 0.10 / RedPower 2 2.0p | Both default to block ID 151 |
| EnderBLock 0.10 / RedPower 2 2.0pr5b2 | Both default to block ID 151 |
| EnderBLock 0.10 / RedPower 2 r5b2 | Both default to block ID 151 |
| EnderBLock 0.10 / RingMod 2.0 | Both default to item ID 1257 |
| EnderBLock 0.10 / Toomuchtnt 1.1 | Both default to block ID 151 |
| EnderBLock 0.10 / Trinia unversioned | Both default to item ID 1257 |
| EnderBLock 0.10 / Weaponizer rv4.1 | Both default to item ID 1257 |
| EnderBLock 0.10 / Zombie Hunt 2.02 | Both default to block ID 151 |
| Enderbro Updated unversioned / Glorite 1.1 | Both default to block ID 200 |
| Enderbro Updated unversioned / Goblins Mod 3.8.7 | Both default to block ID 200 |
| Enderbro Updated unversioned / GoldGamerModPack 1.2 | Both contain Minecraft class aad; whichever is installed last wins |
| Enderbro Updated unversioned / GRAVITY SCIENCE 0.4 | Both default to block ID 200 |
| Enderbro Updated unversioned / GravityCraft beta3 | Both contain Minecraft class yw; whichever is installed last wins |
| Enderbro Updated unversioned / Grenades Plus 15-2845948 | Both default to block ID 200 |
| Enderbro Updated unversioned / Grim3212's Mods 3212 | Both default to block ID 200 |
| Enderbro Updated unversioned / Gulliver 0.8.1 | Both contain Minecraft class aad, yw; whichever is installed last wins |
| Enderbro Updated unversioned / Huge Trees are Huge 2.1 | Both contain Minecraft class qk; whichever is installed last wins |
| Enderbro Updated unversioned / Hunger Tweaks unversioned | Both contain Minecraft class yw; whichever is installed last wins |
| Enderbro Updated unversioned / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 200 |
| Enderbro Updated unversioned / Jammy Furniture Mod 3.6 | Both default to block ID 200 |
| Enderbro Updated unversioned / Jammy Furniture Mod 780 | Both default to block ID 200 |
| Enderbro Updated unversioned / Lego Mod 1 | Both default to block ID 200 |
| Enderbro Updated unversioned / LOTR MOD unversioned | Both contain Minecraft class yw; whichever is installed last wins |
| Enderbro Updated unversioned / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class yw, so it goes in after Forge and may undo part of it |
| Enderbro Updated unversioned / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class yw, so it goes in after Forge and may undo part of it |
| Enderbro Updated unversioned / Mo' Zombies 2.0.2 | Both contain Minecraft class yw; whichever is installed last wins |
| Enderbro Updated unversioned / MoCobblestone 0.1 | Both default to block ID 200 |
| Enderbro Updated unversioned / MoMobsOres unversioned | Both default to block ID 200 |
| Enderbro Updated unversioned / MoreOres 2 | Both default to block ID 200 |
| Enderbro Updated unversioned / MoreThenEnough 0.5 | Both default to block ID 200 |
| Enderbro Updated unversioned / Museraes Tweaks unversioned | Both contain Minecraft class yw; whichever is installed last wins |
| Enderbro Updated unversioned / Ore Creepers 1.0.1 | Both default to block ID 200 |
| Enderbro Updated unversioned / Pokemobs 5 | Both default to block ID 200 |
| Enderbro Updated unversioned / RingMod 2.0 | Both default to block ID 200 |
| Enderbro Updated unversioned / Seeds 1.1 | Both default to block ID 200 |
| Enderbro Updated unversioned / SimpleGuns 7.0 | Both default to block ID 200 |
| Enderbro Updated unversioned / Special Cakes unversioned | Both default to block ID 200 |
| Enderbro Updated unversioned / The Eternal Frost Mod 1.2 | Both default to block ID 200 |
| Enderbro Updated unversioned / Transformers 1.3 | Both default to block ID 200 |
| Enderbro Updated unversioned / Wildcaves 3.0 | Both default to block ID 200 |
| Enderbro Updated unversioned / Xtra Food 1.0.5 | Both default to block ID 200 |
| Enderbro Updated unversioned / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| Enderbro Updated unversioned / ZombieCraft unversioned | Both contain Minecraft class yw; whichever is installed last wins |
| Enderman Dont Pickup Blocks Mod 12.1 / Gulliver 0.8.1 | Both contain Minecraft class jg; whichever is installed last wins |
| Enderman Dont Pickup Blocks Mod 12.1 / HarderDays 2.6 | Both contain Minecraft class jg; whichever is installed last wins |
| Enderman Dont Pickup Blocks Mod 12.1 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class jg, so it goes in after Forge and may undo part of it |
| Enderman Dont Pickup Blocks Mod 12.1 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class jg, so it goes in after Forge and may undo part of it |
| Enderman Dont Pickup Blocks Mod 12.1 / Museraes Tweaks unversioned | Both contain Minecraft class jg; whichever is installed last wins |
| Enderman Dont Pickup Blocks Mod 12.1 / Mystcraft 0.9.1.02 | Both contain Minecraft class jg; whichever is installed last wins |
| Enderpearls in creative unversioned / UsefulCrafts 1.4 | Both contain Minecraft class abr; whichever is installed last wins |
| EnderStorage 1.1.3-mc1.2.5 / Not Enough Items 1.2.2.3 | Both contain Minecraft class net/minecraft/server/Packager; whichever is installed last wins |
| EnderStorage 1.1.3-mc1.2.5 / Wireless Redstone (ChickenBones Edition) 1.2.2.1 | Both contain Minecraft class net/minecraft/server/Packager; whichever is installed last wins |
| EnderStorage 1.1.3-mc1.2.5 / Wireless Redstone (ChickenBones Edition) 1.2.2.3 | Both contain Minecraft class net/minecraft/server/Packager; whichever is installed last wins |
| EnderStorage 1.1.3-mc1.2.5 / Wireless Redstone (ChickenBones Edition) 1.2.2.3r2 | Both contain Minecraft class net/minecraft/server/Packager; whichever is installed last wins |
| EnergyCraft 0.1 / ExtraBiomesXL 1.18 | Both default to block ID 165 |
| EnergyCraft 0.1 / HeadTrophy unversioned | Both default to block ID 165 |
| EnergyCraft 0.1 / More Ores Mod 2267359 | Both default to block ID 165 |
| EnergyCraft 0.1 / MoreBlocksMod unversioned | Both default to block ID 165 |
| EnergyCraft 0.1 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 165 |
| EnergyCraft 0.1 / RanaCraft 11 | Both default to block ID 165 |
| EnergyCraft 0.1 / Toomuchtnt 1.1 | Both default to block ID 165 |
| EnhancedPortals 1.2 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class zp, so it goes in after Forge and may undo part of it |
| EnhancedPortals 1.2 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class zp, so it goes in after Forge and may undo part of it |
| EnhancedPortals 1.2 / Mo' Zombies 2.0.2 | Both contain Minecraft class zp; whichever is installed last wins |
| EntityListPatchMC 489 / Minecraft Forge 6.6.2.534-mc1.4.7 | Replaces Forge's copy of Minecraft class lv, so it goes in after Forge and may undo part of it |
| Equivalent Exchange 2 1.4.3.1 / ExtraBiomesXL 1.18 | Both default to block ID 175-178 |
| Equivalent Exchange 2 1.4.3.1 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 175-179 |
| Equivalent Exchange 2 1.4.3.1 / Lost Miner 1.0.2 | Both default to block ID 178 |
| Equivalent Exchange 2 1.4.3.1 / Peacefulrecipes 1.4 | Both default to block ID 176 |
| Equivalent Exchange 2 1.4.3.1 / Spooncraft Mod 1.0 | Both default to block ID 179 |
| Equivalent Exchange 2 1.4.3.1 / The Eternal Frost Mod 1.2 | Both default to block ID 178-179 |
| Equivalent Exchange 2 1.4.3.1 / The Spider Queen 5.4 | Both default to block ID 175-176, 178-179 |
| Equivalent Exchange 2 1.4.3.1 / UgoCraft unversioned | Both default to block ID 175 |
| Equivalent Exchange 2 1.4.3.1 / Undead 0.4 | Both default to block ID 175-177, 179 |
| Equivalent Exchange 2 1.4.3.1 / Undead 0.5 | Both default to block ID 175-176, 179 |
| Equivalent Exchange 2 1.4.3.1 / Undead 02 | Both default to block ID 175 |
| Equivalent Exchange 2 1.4.3.1 / Undead 03 | Both default to block ID 175-177, 179 |
| Equivalent Exchange 2 1.4.3.1 / Undead 04 | Both default to block ID 175-177, 179 |
| Equivalent Exchange 2 1.4.3.1 / UndeadPlus 0.6 | Both default to block ID 175-176, 179 |
| Equivalent Exchange 2 1.4.6.7 / ExtraBiomesXL 1.18 | Both default to block ID 175-178 |
| Equivalent Exchange 2 1.4.6.7 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 175-179 |
| Equivalent Exchange 2 1.4.6.7 / Lost Miner 1.0.2 | Both default to block ID 178 |
| Equivalent Exchange 2 1.4.6.7 / Peacefulrecipes 1.4 | Both default to block ID 176 |
| Equivalent Exchange 2 1.4.6.7 / Spooncraft Mod 1.0 | Both default to block ID 179 |
| Equivalent Exchange 2 1.4.6.7 / The Eternal Frost Mod 1.2 | Both default to block ID 178-179 |
| Equivalent Exchange 2 1.4.6.7 / The Spider Queen 5.4 | Both default to block ID 175-176, 178-179 |
| Equivalent Exchange 2 1.4.6.7 / UgoCraft unversioned | Both default to block ID 175 |
| Equivalent Exchange 2 1.4.6.7 / Undead 0.4 | Both default to block ID 175-177, 179 |
| Equivalent Exchange 2 1.4.6.7 / Undead 0.5 | Both default to block ID 175-176, 179 |
| Equivalent Exchange 2 1.4.6.7 / Undead 02 | Both default to block ID 175 |
| Equivalent Exchange 2 1.4.6.7 / Undead 03 | Both default to block ID 175-177, 179 |
| Equivalent Exchange 2 1.4.6.7 / Undead 04 | Both default to block ID 175-177, 179 |
| Equivalent Exchange 2 1.4.6.7 / UndeadPlus 0.6 | Both default to block ID 175-176, 179 |
| Equivalent Exchange 2 5 / ExtraBiomesXL 1.18 | Both default to block ID 175-178 |
| Equivalent Exchange 2 5 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 175-179 |
| Equivalent Exchange 2 5 / Lost Miner 1.0.2 | Both default to block ID 178 |
| Equivalent Exchange 2 5 / Peacefulrecipes 1.4 | Both default to block ID 176 |
| Equivalent Exchange 2 5 / Spooncraft Mod 1.0 | Both default to block ID 179 |
| Equivalent Exchange 2 5 / The Eternal Frost Mod 1.2 | Both default to block ID 178-179 |
| Equivalent Exchange 2 5 / The Spider Queen 5.4 | Both default to block ID 175-176, 178-179 |
| Equivalent Exchange 2 5 / UgoCraft unversioned | Both default to block ID 175 |
| Equivalent Exchange 2 5 / Undead 0.4 | Both default to block ID 175-177, 179 |
| Equivalent Exchange 2 5 / Undead 0.5 | Both default to block ID 175-176, 179 |
| Equivalent Exchange 2 5 / Undead 02 | Both default to block ID 175 |
| Equivalent Exchange 2 5 / Undead 03 | Both default to block ID 175-177, 179 |
| Equivalent Exchange 2 5 / Undead 04 | Both default to block ID 175-177, 179 |
| Equivalent Exchange 2 5 / UndeadPlus 0.6 | Both default to block ID 175-176, 179 |
| Evil Boy unversioned / Pam's HarvestCraft 5.3.8.2 | Both default to item ID 5267 |
| Evil Boy unversioned / SimpleGuns 7.0 | Both default to item ID 5267 |
| Evilminecraft 0.666-b547 / FarmCraftory 1.6.6 | Both default to item ID 6356-6360 |
| Evilminecraft 0.666-b547 / InfiCraft 1.2.5 | Both default to block ID 1000 |
| Evilminecraft 0.666-b547 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 1000 |
| Evilminecraft 0.666-b547 / Risugami's ModLoader unversioned | Both default to block ID 1000 |
| Evilminecraft 0.666-b547 / ModLoaderMP 1 | Both default to block ID 1000 |
| Evilminecraft 0.666-b547 / ModLoaderMP unversioned | Both default to block ID 1000 |
| Evilminecraft 0.666-b547 / More Sweets unversioned | Both default to block ID 1000 |
| Evilminecraft 0.666-b547 / MoreCreative 2.5 | Both default to item ID 347 |
| Evilminecraft 0.666-b547 / MoreThenEnough 0.5 | Both default to item ID 2456-2459 |
| Evilminecraft 0.666-b547 / Pam's HarvestCraft 5.3.8.2 | Both default to item ID 6256, 6265, 6267, 6269, 6278-6283, 6306-6309 |
| Evilminecraft 0.666-b547 / The Legend of Notch beta1031 | Both default to item ID 6256, 6265, 6267, 6269, 6357-6360, 6456 |
| Evilminecraft 0.666-b547 / Zombie Hunt 2.02 | Both default to item ID 6456 |
| Ex Nihilo 1.29d / Magic Bees 2.1.12 | Both default to item ID 256 |
| Ex Nihilo 1.29d / Mine & Blade: Battlegear 1.0.5.3-mc1.6.4 | Both default to item ID 3 |
| Experience Bottler r1.0 / MineFactory Reloaded 1.5.3 | Both default to block ID 125 |
| Experience Bottler r1.0 / MineFactory Reloaded 1.5.3-mc1.2.5 | Both default to block ID 125 |
| Experience Bottler r1.0 / More Blocks 1.0.0 | Both default to block ID 125 |
| Experience Bottler r1.0 / Real Life unversioned | Both default to block ID 125 |
| Experience Bottler r1.0 / SecretRoomsMod 4.0 | Both default to block ID 125 |
| Experience Bottler r1.0 / SecretRoomsMod 4.0.2 | Both default to block ID 125 |
| Experience Bottler r1.0 / Skyhouse 1.0 | Both default to block ID 125 |
| Experience Bottler r1.0 / Snail Mod 1.2.0 | Both default to block ID 125 |
| Exploding Snowball unversioned / ModLoaderMP 1 | Both contain Minecraft class uq; whichever is installed last wins |
| Explosives 3.4 / GlassCraft 2.95 | Both default to block ID 202-204 |
| Explosives 3.4 / Glorite 1.1 | Both default to block ID 201 |
| Explosives 3.4 / Goblins Mod 3.8.7 | Both default to block ID 201-206 |
| Explosives 3.4 / Goblins Mod 3.9.1 | Both default to block ID 201-206 |
| Explosives 3.4 / GRAVITY SCIENCE 0.4 | Both default to block ID 201-206 |
| Explosives 3.4 / Grenades Plus 15-2845948 | Both default to block ID 201 |
| Explosives 3.4 / Grim3212's Mods 3212 | Both default to block ID 201-206 |
| Explosives 3.4 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 201-203 |
| Explosives 3.4 / Jammy Furniture Mod 3.6 | Both default to block ID 201-206 |
| Explosives 3.4 / Jammy Furniture Mod 780 | Both default to block ID 201-206 |
| Explosives 3.4 / Logistics Pipes 0.4.5.67 | Both default to block ID 201 |
| Explosives 3.4 / Logistics Pipes 0.5.0.101 | Both default to block ID 201 |
| Explosives 3.4 / Logistics Pipes 0.5.0.8 | Both default to block ID 201 |
| Explosives 3.4 / MiddleAgesMod 1.2.2 | Both default to block ID 201-206 |
| Explosives 3.4 / MoCobblestone 0.1 | Both default to block ID 201-202 |
| Explosives 3.4 / MoMobsOres unversioned | Both default to block ID 201-206 |
| Explosives 3.4 / MoreOres 2 | Both default to block ID 201-206 |
| Explosives 3.4 / MoreThenEnough 0.5 | Both default to block ID 205-206 |
| Explosives 3.4 / Ore Creepers 1.0.1 | Both default to block ID 201-205 |
| Explosives 3.4 / Pam's EarthCraft 1.6.5 | Both default to block ID 206 |
| Explosives 3.4 / Pokemobs 0.6 | Both default to block ID 201-202 |
| Explosives 3.4 / Pokemobs 5 | Both default to block ID 201-202 |
| Explosives 3.4 / Portal Gun 3 | Both default to entity ID 1-2 |
| Explosives 3.4 / Railcraft 5.3.3 | Both default to block ID 202, 204-205 |
| Explosives 3.4 / Railcraft 5.4.7 | Both default to block ID 202, 204-205 |
| Explosives 3.4 / Railcraft 5.4.7b | Both default to block ID 202, 204-205 |
| Explosives 3.4 / Railcraft 6.0.0pre25 | Both default to block ID 202, 204-205 |
| Explosives 3.4 / RedPower 2 2.0p | Both default to item ID 1000-1018 |
| Explosives 3.4 / RedPower 2 2.0pr5b2 | Both default to item ID 1000-1018 |
| Explosives 3.4 / RedPower 2 r5b2 | Both default to item ID 1000-1018 |
| Explosives 3.4 / Seeds 1.1 | Both default to block ID 201-202 |
| Explosives 3.4 / SimpleGuns 7.0 | Both default to block ID 201-206 |
| Explosives 3.4 / Special Cakes unversioned | Both default to block ID 201-202 |
| Explosives 3.4 / The Eternal Frost Mod 1.2 | Both default to block ID 201-206 |
| Explosives 3.4 / The Legend of Notch beta1031 | Both default to block ID 205-206 |
| Explosives 3.4 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-206 |
| Explosives 3.4 / Transformers 1.3 | Both default to block ID 201 |
| Explosives 3.4 / UsefulChest 1.3.8 | Both default to block ID 201 |
| Explosives 3.4 / Xtra Food 1.0.5 | Both default to block ID 201-205 |
| Extra Big Ass Villages unversioned / Flatlands Extension 1.3 | Both contain Minecraft class an; whichever is installed last wins |
| Extra Big Ass Villages unversioned / Large Structures unversioned | Both contain Minecraft class an; whichever is installed last wins |
| Extra Big Ass Villages unversioned / VillageBiomes 1.0 | Both contain Minecraft class an; whichever is installed last wins |
| ExtraBiomesXL 1.18 / FishCraftory 2.0.1 | Both default to block ID 150 |
| ExtraBiomesXL 1.18 / Fishing Block unversioned | Both default to block ID 160 |
| ExtraBiomesXL 1.18 / Fishing Block v3 | Both default to block ID 160 |
| ExtraBiomesXL 1.18 / FruitCraftory 1.0.4 | Both default to block ID 170-172 |
| ExtraBiomesXL 1.18 / Glacier Ice 3.0 | Both default to block ID 160 |
| ExtraBiomesXL 1.18 / Grim3212's Mods 3212 | Both default to block ID 167 |
| ExtraBiomesXL 1.18 / HappyCampers 2.7 | Both default to block ID 159-161, 163 |
| ExtraBiomesXL 1.18 / HeadTrophy unversioned | Both default to block ID 150-166 |
| ExtraBiomesXL 1.18 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 170-178 |
| ExtraBiomesXL 1.18 / Lightsaber 0.4 | Both default to block ID 150 |
| ExtraBiomesXL 1.18 / Lost Miner 1.0.2 | Both default to block ID 170, 178 |
| ExtraBiomesXL 1.18 / Magma New 11 | Both default to block ID 160 |
| ExtraBiomesXL 1.18 / MinecraftExtra unversioned | Both default to block ID 160 |
| ExtraBiomesXL 1.18 / More Ores Mod 2267359 | Both default to block ID 161-169 |
| ExtraBiomesXL 1.18 / MoreBlocksMod unversioned | Both default to block ID 159-169 |
| ExtraBiomesXL 1.18 / Obsidian items unversioned | Both default to block ID 151 |
| ExtraBiomesXL 1.18 / Pam's EarthCraft 1.6.5 | Both default to block ID 167 |
| ExtraBiomesXL 1.18 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 165-166, 168-170 |
| ExtraBiomesXL 1.18 / Particleman 1.4 | Both default to block ID 160 |
| ExtraBiomesXL 1.18 / Peacefulrecipes 1.4 | Both default to block ID 176 |
| ExtraBiomesXL 1.18 / Rainbow Items unversioned | Both default to block ID 151 |
| ExtraBiomesXL 1.18 / RanaCraft 11 | Both default to block ID 165 |
| ExtraBiomesXL 1.18 / RedPower 2 2.0p | Both default to block ID 150-152, 155 |
| ExtraBiomesXL 1.18 / RedPower 2 2.0pr5b2 | Both default to block ID 150-152, 155 |
| ExtraBiomesXL 1.18 / RedPower 2 r5b2 | Both default to block ID 150-152, 155 |
| ExtraBiomesXL 1.18 / RunningPad unversioned | Both default to block ID 160 |
| ExtraBiomesXL 1.18 / SeasonCraftory 0.8.5 | Both default to block ID 164 |
| ExtraBiomesXL 1.18 / SpringCoins 1.0.0 | Both default to block ID 155 |
| ExtraBiomesXL 1.18 / Steve's Carts 1.4.4 | Both default to block ID 168-174 |
| ExtraBiomesXL 1.18 / Steve's Carts 1.5.0 | Both default to block ID 168-174 |
| ExtraBiomesXL 1.18 / Steve's Carts 1.5.1 | Both default to block ID 168-174 |
| ExtraBiomesXL 1.18 / The Eternal Frost Mod 1.2 | Both default to block ID 178 |
| ExtraBiomesXL 1.18 / The Spider Queen 5.4 | Both default to block ID 173-176, 178 |
| ExtraBiomesXL 1.18 / Toomuchtnt 1.1 | Both default to block ID 150-166 |
| ExtraBiomesXL 1.18 / Trampoline Mod 1.8-by | Both default to block ID 160-161 |
| ExtraBiomesXL 1.18 / UgoCraft unversioned | Both default to block ID 170-171, 175 |
| ExtraBiomesXL 1.18 / Undead 0.4 | Both default to block ID 175-177 |
| ExtraBiomesXL 1.18 / Undead 0.5 | Both default to block ID 175-176 |
| ExtraBiomesXL 1.18 / Undead 02 | Both default to block ID 175 |
| ExtraBiomesXL 1.18 / Undead 03 | Both default to block ID 175-177 |
| ExtraBiomesXL 1.18 / Undead 04 | Both default to block ID 175-177 |
| ExtraBiomesXL 1.18 / UndeadPlus 0.6 | Both default to block ID 175-176 |
| ExtraBiomesXL 1.18 / Useful Storage 1.0 | Both default to block ID 167-170 |
| ExtraBiomesXL 1.18 / YouAreHerobrine mod 1.3 | Both default to block ID 160-161 |
| ExtraBiomesXL 1.18 / Zombie Hunt 2.02 | Both default to block ID 150-154 |
| ExtraTiC 0.8.4 / GregTech 408s | Both default to item ID 21000 |
| Factorization 0.4.0 / Flans Mod 1.4.1 | Both default to block ID 253-254 |
| Factorization 0.4.0 / Greg's Lighting 1.3.1 | Both default to block ID 252-254 |
| Factorization 0.4.0 / Grimoire of Gaia 1.0.8 | Both default to block ID 253-254 |
| Factorization 0.4.0 / InfiBase 1.0.9 | Both default to block ID 252-253 |
| Factorization 0.4.0 / InfiCraft 1.2.5 | Both default to block ID 252-253 |
| Factorization 0.4.0 / InfiTools 3.0 | Both default to block ID 252-253 |
| Factorization 0.4.0 / Jammy Furniture Mod 3.6 | Both default to block ID 252-253 |
| Factorization 0.4.0 / MineChem 1 | Both default to block ID 253 |
| Factorization 0.4.0 / MineChem 1.6 | Both default to block ID 253 |
| Factorization 0.4.0 / Solar Apocalypse 3.5 | Both default to block ID 252-253 |
| Factorization 0.4.0 / Star Wars mod (Alpha) alpha-0.2.21.2.5 | Both default to block ID 254 |
| Factorization 0.4.0 / Trinia unversioned | Both default to block ID 252-254 |
| Factorization 0.5.0 / Flans Mod 1.4.1 | Both default to block ID 253-254 |
| Factorization 0.5.0 / Greg's Lighting 1.3.1 | Both default to block ID 252-254 |
| Factorization 0.5.0 / Grimoire of Gaia 1.0.8 | Both default to block ID 253-254 |
| Factorization 0.5.0 / InfiBase 1.0.9 | Both default to block ID 252-253 |
| Factorization 0.5.0 / InfiCraft 1.2.5 | Both default to block ID 252-253 |
| Factorization 0.5.0 / InfiTools 3.0 | Both default to block ID 252-253 |
| Factorization 0.5.0 / Jammy Furniture Mod 3.6 | Both default to block ID 252-253 |
| Factorization 0.5.0 / MineChem 1 | Both default to block ID 253 |
| Factorization 0.5.0 / MineChem 1.6 | Both default to block ID 253 |
| Factorization 0.5.0 / Solar Apocalypse 3.5 | Both default to block ID 252-253 |
| Factorization 0.5.0 / Star Wars mod (Alpha) alpha-0.2.21.2.5 | Both default to block ID 254 |
| Factorization 0.5.0 / Trinia unversioned | Both default to block ID 252-254 |
| Factorization unversioned / Flans Mod 1.4.1 | Both default to block ID 253-254 |
| Factorization unversioned / Greg's Lighting 1.3.1 | Both default to block ID 252-254 |
| Factorization unversioned / Grimoire of Gaia 1.0.8 | Both default to block ID 253-254 |
| Factorization unversioned / InfiBase 1.0.9 | Both default to block ID 252-253 |
| Factorization unversioned / InfiCraft 1.2.5 | Both default to block ID 252-253 |
| Factorization unversioned / InfiTools 3.0 | Both default to block ID 252-253 |
| Factorization unversioned / Jammy Furniture Mod 3.6 | Both default to block ID 252-253 |
| Factorization unversioned / MineChem 1 | Both default to block ID 253 |
| Factorization unversioned / MineChem 1.6 | Both default to block ID 253 |
| Factorization unversioned / Solar Apocalypse 3.5 | Both default to block ID 252-253 |
| Factorization unversioned / Star Wars mod (Alpha) alpha-0.2.21.2.5 | Both default to block ID 254 |
| Factorization unversioned / Trinia unversioned | Both default to block ID 252-254 |
| FallingWool 3.3 / GravityCraft beta3 | Both contain Minecraft class yp; whichever is installed last wins |
| FallingWool 3.3 / InfiCraft 1.2.5 | Both default to block ID 130 |
| FallingWool 3.3 / MineFactory Reloaded 1.5.3 | Both default to block ID 130 |
| FallingWool 3.3 / MineFactory Reloaded 1.5.3-mc1.2.5 | Both default to block ID 130 |
| FallingWool 3.3 / Ore Processing Prototype 1.0.6 | Both default to block ID 130 |
| FallingWool 3.3 / Real Life unversioned | Both default to block ID 130 |
| FallingWool 3.3 / SDKs Mods 1 | Both default to block ID 130 |
| FallingWool 3.3 / SecretRoomsMod 4.0 | Both default to block ID 130 |
| FallingWool 3.3 / SecretRoomsMod 4.0.2 | Both default to block ID 130 |
| FallingWool 3.3 / ServerSportsMod 0.7 | Both default to block ID 130 |
| FallingWool 3.3 / Stop Gravity unversioned | Both contain Minecraft class yp; whichever is installed last wins |
| FallingWool 3.3 / The Twilight Forest 1.10.1 | Both default to block ID 130 |
| FallingWool 3.3 / The Twilight Forest 1.8.0 | Both default to block ID 130 |
| FallingWool 3.3 / The Twilight Forest 1.9.0 | Both default to block ID 130 |
| FarmCraftory 1.6.6 / Gemscraft unversioned | Both default to block ID 145 |
| FarmCraftory 1.6.6 / Grim3212's Mods 3212 | Both default to block ID 145 |
| FarmCraftory 1.6.6 / Mo Gems unversioned | Both default to block ID 145 |
| FarmCraftory 1.6.6 / RedPower 2 2.0p | Both default to block ID 145 |
| FarmCraftory 1.6.6 / RedPower 2 2.0pr5b2 | Both default to block ID 145 |
| FarmCraftory 1.6.6 / RedPower 2 r5b2 | Both default to block ID 145 |
| FarmCraftory 1.6.6 / The Legend of Notch beta1031 | Both default to item ID 6357-6374 |
| FarmCraftory 1.6.6 / Toomuchtnt 1.1 | Both default to block ID 145 |
| Faster Obsidian unversioned / GlowingOres unversioned | Both contain Minecraft class pb; whichever is installed last wins |
| Faster Obsidian unversioned / GoldGamerModPack 1.2 | Both contain Minecraft class pb; whichever is installed last wins |
| Faster Obsidian unversioned / GravityCraft beta3 | Both contain Minecraft class pb; whichever is installed last wins |
| Faster Obsidian unversioned / Gulliver 0.8.1 | Both contain Minecraft class pb; whichever is installed last wins |
| Faster Obsidian unversioned / ID Resolver patch for Forge 3.3.8.152 forge-3.3.8.152 | Both contain Minecraft class pb; whichever is installed last wins |
| Faster Obsidian unversioned / LOTR MOD unversioned | Both contain Minecraft class pb; whichever is installed last wins |
| Faster Obsidian unversioned / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class pb, so it goes in after Forge and may undo part of it |
| Faster Obsidian unversioned / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class pb, so it goes in after Forge and may undo part of it |
| Faster Obsidian unversioned / UsefulPlus unversioned | Both contain Minecraft class pb; whichever is installed last wins |
| Fieldviewer unversioned / IceAge Dimension Mod 2.0-by | Both default to block ID 233 |
| Fieldviewer unversioned / Jammy Furniture Mod 3.6 | Both default to block ID 233 |
| Fieldviewer unversioned / The Eternal Frost Mod 1.2 | Both default to block ID 233 |
| Fieldviewer unversioned / Tropicraft 3.0.5 | Both default to block ID 233 |
| Fire Block unversioned / Forbidden Forest 1.02 | Both default to block ID 220 |
| Fire Block unversioned / Grim3212's Mods 3212 | Both default to block ID 220 |
| Fire Block unversioned / Italian Food 2.1.2 | Both default to block ID 220 |
| Fire Block unversioned / Jammy Furniture Mod 3.6 | Both default to block ID 220 |
| Fire Block unversioned / Jammy Furniture Mod 780 | Both default to block ID 220 |
| Fire Block unversioned / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class os, so it goes in after Forge and may undo part of it |
| Fire Block unversioned / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class os, so it goes in after Forge and may undo part of it |
| Fire Block unversioned / More Pistons 1.0 | Both default to block ID 220 |
| Fire Block unversioned / More Pistons 1.0-mc1.2.5 | Both default to block ID 220 |
| Fire Block unversioned / More Stairs and Hidden Lights unversioned | Both default to block ID 220 |
| Fire Block unversioned / MoreCreative 2.5 | Both contain Minecraft class os; whichever is installed last wins |
| Fire Block unversioned / Mystcraft 0.8.6b-forge-3.3.7.135 | Both contain Minecraft class os; whichever is installed last wins |
| Fire Block unversioned / Mystcraft 0.8.6b-other-build | Both contain Minecraft class os; whichever is installed last wins |
| Fire Block unversioned / Mystcraft 0.9.1.02 | Both contain Minecraft class os; whichever is installed last wins |
| Fire Block unversioned / Pigman Mod unversioned | Both contain Minecraft class os; whichever is installed last wins |
| FishCraftory 2.0.1 / HeadTrophy unversioned | Both default to block ID 150 |
| FishCraftory 2.0.1 / Lightsaber 0.4 | Both default to block ID 150 |
| FishCraftory 2.0.1 / MoreCreative 2.5 | Both default to item ID 291, 293-294 |
| FishCraftory 2.0.1 / RedPower 2 2.0p | Both default to block ID 150 |
| FishCraftory 2.0.1 / RedPower 2 2.0pr5b2 | Both default to block ID 150 |
| FishCraftory 2.0.1 / RedPower 2 r5b2 | Both default to block ID 150 |
| FishCraftory 2.0.1 / The Legend of Notch beta1031 | Both default to item ID 6656-6668, 6671-6672, 6756-6761 |
| FishCraftory 2.0.1 / Toomuchtnt 1.1 | Both default to block ID 150 |
| FishCraftory 2.0.1 / Zombie Hunt 2.02 | Both default to block ID 150 |
| Fishing Block unversioned / Glacier Ice 3.0 | Both default to block ID 160 |
| Fishing Block unversioned / HappyCampers 2.7 | Both default to block ID 160 |
| Fishing Block unversioned / HeadTrophy unversioned | Both default to block ID 160 |
| Fishing Block unversioned / Magma New 11 | Both default to block ID 160 |
| Fishing Block unversioned / MinecraftExtra unversioned | Both default to block ID 160 |
| Fishing Block unversioned / MoreBlocksMod unversioned | Both default to block ID 160 |
| Fishing Block unversioned / Particleman 1.4 | Both default to block ID 160 |
| Fishing Block unversioned / RunningPad unversioned | Both default to block ID 160 |
| Fishing Block unversioned / Toomuchtnt 1.1 | Both default to block ID 160 |
| Fishing Block unversioned / Trampoline Mod 1.8-by | Both default to block ID 160 |
| Fishing Block unversioned / YouAreHerobrine mod 1.3 | Both default to block ID 160 |
| Fishing Block v3 / Glacier Ice 3.0 | Both default to block ID 160 |
| Fishing Block v3 / HappyCampers 2.7 | Both default to block ID 160 |
| Fishing Block v3 / HeadTrophy unversioned | Both default to block ID 160 |
| Fishing Block v3 / Magma New 11 | Both default to block ID 160 |
| Fishing Block v3 / MinecraftExtra unversioned | Both default to block ID 160 |
| Fishing Block v3 / MoreBlocksMod unversioned | Both default to block ID 160 |
| Fishing Block v3 / Particleman 1.4 | Both default to block ID 160 |
| Fishing Block v3 / RunningPad unversioned | Both default to block ID 160 |
| Fishing Block v3 / Toomuchtnt 1.1 | Both default to block ID 160 |
| Fishing Block v3 / Trampoline Mod 1.8-by | Both default to block ID 160 |
| Fishing Block v3 / YouAreHerobrine mod 1.3 | Both default to block ID 160 |
| Flans Mod 1.4.1 / Greg's Lighting 1.3.1 | Both default to block ID 253-255 |
| Flans Mod 1.4.1 / Grimoire of Gaia 1.0.8 | Both default to block ID 253-255 |
| Flans Mod 1.4.1 / InfiBase 1.0.9 | Both default to block ID 253 |
| Flans Mod 1.4.1 / InfiCraft 1.2.5 | Both default to block ID 253 |
| Flans Mod 1.4.1 / InfiTools 3.0 | Both default to block ID 253 |
| Flans Mod 1.4.1 / Jammy Furniture Mod 3.6 | Both default to block ID 253 |
| Flans Mod 1.4.1 / MineChem 1 | Both default to block ID 253 |
| Flans Mod 1.4.1 / MineChem 1.6 | Both default to block ID 253 |
| Flans Mod 1.4.1 / Solar Apocalypse 3.5 | Both default to block ID 253 |
| Flans Mod 1.4.1 / Star Wars mod (Alpha) alpha-0.2.21.2.5 | Both default to block ID 254 |
| Flans Mod 1.4.1 / Trinia unversioned | Both default to block ID 253-255 |
| Flatlands Extension 1.3 / GravityCraft beta3 | Both contain Minecraft class agb, aly; whichever is installed last wins |
| Flatlands Extension 1.3 / Large Structures unversioned | Both contain Minecraft class an; whichever is installed last wins |
| Flatlands Extension 1.3 / LOTR MOD unversioned | Both contain Minecraft class aly, yg; whichever is installed last wins |
| Flatlands Extension 1.3 / TerraFirmaCraft b2-build48g | Both contain Minecraft class aly, rs; whichever is installed last wins |
| Flatlands Extension 1.3 / VillageBiomes 1.0 | Both contain Minecraft class an; whichever is installed last wins |
| Flatlands Extension 1.3 / WASTELAND MOD unversioned | Both contain Minecraft class aly, rs, yg; whichever is installed last wins |
| Flatlands Extension 1.3 / World Tweaks 2 | Both contain Minecraft class aly; whichever is installed last wins |
| Flatlands Extension 1.3 / World Tweaks unversioned | Both contain Minecraft class aly; whichever is installed last wins |
| FloatyItems unversioned / GravityCraft beta3 | Both contain Minecraft class fq; whichever is installed last wins |
| FloatyItems unversioned / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class fq, so it goes in after Forge and may undo part of it |
| FloatyItems unversioned / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class fq, so it goes in after Forge and may undo part of it |
| FloatyItems unversioned / Risugami's ModLoader unversioned | Both contain Minecraft class fq; whichever is installed last wins |
| FloatyItems unversioned / Museraes Tweaks unversioned | Both contain Minecraft class fq; whichever is installed last wins |
| FloatyItems unversioned / Mystcraft 0.8.6b-forge-3.3.7.135 | Both contain Minecraft class fq; whichever is installed last wins |
| FloatyItems unversioned / Mystcraft 0.8.6b-other-build | Both contain Minecraft class fq; whichever is installed last wins |
| FloatyItems unversioned / Mystcraft 0.9.1.02 | Both contain Minecraft class fq; whichever is installed last wins |
| Flora & Soma 0.3.11 / Flora Clouds 0.2 | Both default to block ID 3253 |
| Flora & Soma 0.3.11 / InfiCraft 1.2.5 | Both default to block ID 3251-3260 |
| Flora & Soma 0.3.11 / InfiCraft 1.2.5 | Both default to item ID 12401-12407 |
| Flora & Soma 0.3.11-mc1.2.5 / Flora Clouds 0.2 | Both default to block ID 3253 |
| Flora & Soma 0.3.11-mc1.2.5 / InfiCraft 1.2.5 | Both default to block ID 3251-3260 |
| Flora & Soma 0.3.11-mc1.2.5 / InfiCraft 1.2.5 | Both default to item ID 12401-12407 |
| Flora & Soma 0.3.12 / Flora Clouds 0.2 | Both default to block ID 3253 |
| Flora & Soma 0.3.12 / InfiCraft 1.2.5 | Both default to block ID 3251-3260 |
| Flora & Soma 0.3.12 / InfiCraft 1.2.5 | Both default to item ID 12401-12407 |
| Flora & Soma 2.1.14-mc1.6.4 / Mine & Blade: Battlegear 1.0.5.3-mc1.6.4 | Both default to block ID 3336 |
| Flora Clouds 0.2 / InfiCraft 1.2.5 | Both default to block ID 3253 |
| Flying Squids 1.5 / Gulliver 0.8.1 | Both contain Minecraft class all; whichever is installed last wins |
| FM DebugMod 1 / GravityCraft beta3 | Both contain Minecraft class aiy, net/minecraft/client/Minecraft; whichever is installed last wins |
| FM DebugMod 1 / Gulliver 0.8.1 | Both contain Minecraft class fe; whichever is installed last wins |
| FM DebugMod 1 / Infinite Map Visualizer unversioned | Both contain Minecraft class net/minecraft/client/Minecraft; whichever is installed last wins |
| FM DebugMod 1 / LOTR MOD unversioned | Both contain Minecraft class aiy, net/minecraft/client/Minecraft; whichever is installed last wins |
| FM DebugMod 1 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class aiy, net/minecraft/client/Minecraft, so it goes in after Forge and may undo part of it |
| FM DebugMod 1 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class aiy, net/minecraft/client/Minecraft, so it goes in after Forge and may undo part of it |
| FM DebugMod 1 / MoreCreative 2.5 | Both contain Minecraft class net/minecraft/client/Minecraft; whichever is installed last wins |
| FM DebugMod 1 / Rei's Minimap 3.0-04 | Both contain Minecraft class aiy; whichever is installed last wins |
| FM DebugMod 1 / Rei's Minimap 3.2-04 | Both contain Minecraft class aiy; whichever is installed last wins |
| FM DebugMod 1 / Rei's Minimap 3.2-05 | Both contain Minecraft class aiy; whichever is installed last wins |
| FM DebugMod 1 / Showhealth unversioned | Both contain Minecraft class fe; whichever is installed last wins |
| FM DebugMod 1 / Smart Moving 9.5 | Both contain Minecraft class net/minecraft/client/Minecraft; whichever is installed last wins |
| FM DebugMod 1 / UsefulPlus unversioned | Both contain Minecraft class aiy; whichever is installed last wins |
| FM DebugMod 1 / VillageInfo unversioned | Both contain Minecraft class aiy; whichever is installed last wins |
| FM DebugMod 1 / WMLLStable 21125 | Both contain Minecraft class aiy; whichever is installed last wins |
| Forbidden Forest 1.02 / Goblins Mod 3.8.7 | Both default to block ID 210-212, 214 |
| Forbidden Forest 1.02 / Goblins Mod 3.9.1 | Both default to block ID 210-213 |
| Forbidden Forest 1.02 / GRAVITY SCIENCE 0.4 | Both default to block ID 210-213 |
| Forbidden Forest 1.02 / Grim3212's Mods 3212 | Both default to block ID 210-217, 219-222 |
| Forbidden Forest 1.02 / IceAge Dimension Mod 2.0-by | Both default to block ID 225, 227-230 |
| Forbidden Forest 1.02 / Italian Food 2.1.2 | Both default to block ID 217, 219-224 |
| Forbidden Forest 1.02 / Jammy Furniture Mod 3.6 | Both default to block ID 210-217, 219-230 |
| Forbidden Forest 1.02 / Jammy Furniture Mod 780 | Both default to block ID 210-217, 219-230 |
| Forbidden Forest 1.02 / LightMod 1.0 | Both default to block ID 210-216 |
| Forbidden Forest 1.02 / MiddleAgesMod 1.2.2 | Both default to block ID 210-212 |
| Forbidden Forest 1.02 / More Pistons 0.9.6 | Both default to block ID 210-217 |
| Forbidden Forest 1.02 / More Pistons 0.9.9 | Both default to block ID 210-217 |
| Forbidden Forest 1.02 / More Pistons 1.0 | Both default to block ID 210-217, 219-220 |
| Forbidden Forest 1.02 / More Pistons 1.0-mc1.2.5 | Both default to block ID 210-217, 219-220 |
| Forbidden Forest 1.02 / More Stairs and Hidden Lights unversioned | Both default to block ID 217, 219-230 |
| Forbidden Forest 1.02 / ObsidianIngots 3.1.5 | Both default to block ID 211-213, 219 |
| Forbidden Forest 1.02 / Pam's EarthCraft 1.6.5 | Both default to block ID 210-212 |
| Forbidden Forest 1.02 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 215-217 |
| Forbidden Forest 1.02 / Railcraft 6.0.0pre25 | Both default to block ID 210-211 |
| Forbidden Forest 1.02 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| Forbidden Forest 1.02 / SimpleGuns 7.0 | Both default to block ID 210-214 |
| Forbidden Forest 1.02 / The Eternal Frost Mod 1.2 | Both default to block ID 210-217, 219, 221-230 |
| Forbidden Forest 1.02 / Toms Mods BlockExpansion 1.2 | Both default to block ID 210 |
| Forbidden Forest 1.02 / Tornadoes 1.0 | Both default to block ID 210 |
| Forbidden Forest 1.02 / Tornadoes 1.1 | Both default to block ID 210 |
| Forbidden Forest 1.02 / Trinia unversioned | Both default to block ID 210-211, 214-215, 225 |
| Forbidden Forest 1.02 / Tropicraft 3.0.5 | Both default to block ID 210-211, 213-217, 219, 221-230 |
| Forbidden Forest 1.02 / VariableDispenser 1.0.1 | Both default to block ID 216 |
| Forbidden Forest 1.02 / VariationTorch 1.0.0 | Both default to block ID 211-215 |
| Forestry 1 / InfiBase 1.0.9 | Both default to item ID 14000 |
| Forestry 1 / InfiCraft 1.2.5 | Both default to item ID 14000 |
| Forestry 1 / InfiTools 3.0 | Both default to item ID 14000 |
| Forestry 1 / MoreCreative 2.5 | Both default to item ID 271, 301 |
| Forestry 1.4.8.0 / InfiBase 1.0.9 | Both default to item ID 14000 |
| Forestry 1.4.8.0 / InfiCraft 1.2.5 | Both default to item ID 14000 |
| Forestry 1.4.8.0 / InfiTools 3.0 | Both default to item ID 14000 |
| Forestry 1.4.8.0 / MoreCreative 2.5 | Both default to item ID 271, 301 |
| Forestry 1.4.8.4 / InfiBase 1.0.9 | Both default to item ID 14000 |
| Forestry 1.4.8.4 / InfiCraft 1.2.5 | Both default to item ID 14000 |
| Forestry 1.4.8.4 / InfiTools 3.0 | Both default to item ID 14000 |
| Forestry 1.4.8.4 / MoreCreative 2.5 | Both default to item ID 271, 301 |
| Forestry 1.4.8.6 / InfiBase 1.0.9 | Both default to item ID 14000 |
| Forestry 1.4.8.6 / InfiCraft 1.2.5 | Both default to item ID 14000 |
| Forestry 1.4.8.6 / InfiTools 3.0 | Both default to item ID 14000 |
| Forestry 1.4.8.6 / MoreCreative 2.5 | Both default to item ID 271, 301 |
| Forestry 1.4.8.6-bc2 / MoreCreative 2.5 | Both default to item ID 271, 301 |
| Forestry 1.4.8.6-mc1.2.5 / MoreCreative 2.5 | Both default to item ID 271, 301 |
| Forestry 1.4.8.7-bc2 / MoreCreative 2.5 | Both default to item ID 271, 301 |
| Forestry 1.4.9.13 / InfiBase 1.0.9 | Both default to item ID 14000 |
| Forestry 1.4.9.13 / InfiCraft 1.2.5 | Both default to item ID 14000 |
| Forestry 1.4.9.13 / InfiTools 3.0 | Both default to item ID 14000 |
| Forestry 1.4.9.13 / MoreCreative 2.5 | Both default to item ID 271, 301 |
| Fossils and Archeology Revival build-6.4.1 / Mekanism 6.0.5.46 | Both default to block ID 3010 |
| Fossils and Archeology Revival build-6.4.1 / NEI Addons 1.10.4.64 | Both default to item ID 10050 |
| Fossils and Archeology Revival build-6.4.1 / NEI Addons 1.10.5.70 | Both default to item ID 10050 |
| Fossils and Archeology Revival build-6.4.1 / Random Things 1.9 | Both default to block ID 3000-3010, 3012-3014 |
| FruitCraftory 1.0.4 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 170-172 |
| FruitCraftory 1.0.4 / Lost Miner 1.0.2 | Both default to block ID 170 |
| FruitCraftory 1.0.4 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 170 |
| FruitCraftory 1.0.4 / Steve's Carts 1.4.4 | Both default to block ID 170-172 |
| FruitCraftory 1.0.4 / Steve's Carts 1.5.0 | Both default to block ID 170-172 |
| FruitCraftory 1.0.4 / Steve's Carts 1.5.1 | Both default to block ID 170-172 |
| FruitCraftory 1.0.4 / UgoCraft unversioned | Both default to block ID 170-171 |
| FruitCraftory 1.0.4 / Useful Storage 1.0 | Both default to block ID 170 |
| FunctionlessBeds unversioned / GravityCraft beta3 | Both contain Minecraft class pm; whichever is installed last wins |
| FunctionlessBeds unversioned / Gulliver 0.8.1 | Both contain Minecraft class pm; whichever is installed last wins |
| FunctionlessBeds unversioned / LOTR MOD unversioned | Both contain Minecraft class pm; whichever is installed last wins |
| FunctionlessBeds unversioned / Somnia v24 | Both contain Minecraft class pm; whichever is installed last wins |
| Gemscraft unversioned / Grim3212's Mods 3212 | Both default to block ID 145-148 |
| Gemscraft unversioned / LittleBlocksMod 1.12 | Both default to block ID 140 |
| Gemscraft unversioned / Mo Gems unversioned | Both default to block ID 140-149 |
| Gemscraft unversioned / Mo Gems unversioned | Both default to item ID 656-660, 706-750 |
| Gemscraft unversioned / More Sweets unversioned | Both default to item ID 736 |
| Gemscraft unversioned / MoreOres 2 | Both default to item ID 706-711, 739-740 |
| Gemscraft unversioned / NeoMelaphyre unversioned | Both default to block ID 143 |
| Gemscraft unversioned / Nether Ores 1.2.1 | Both default to block ID 140 |
| Gemscraft unversioned / Nether Ores 1.2.3 | Both default to block ID 140 |
| Gemscraft unversioned / Obsidian++ v7 1.3 | Both default to item ID 750 |
| Gemscraft unversioned / Old Bow Mod 1.2 | Both default to item ID 656 |
| Gemscraft unversioned / Ramsbeckite 1.0 | Both default to item ID 656-660 |
| Gemscraft unversioned / RanaCraft 11 | Both default to item ID 660 |
| Gemscraft unversioned / RedPower 2 2.0p | Both default to block ID 140-149 |
| Gemscraft unversioned / RedPower 2 2.0pr5b2 | Both default to block ID 140-149 |
| Gemscraft unversioned / RedPower 2 r5b2 | Both default to block ID 140-149 |
| Gemscraft unversioned / SecretRoomsMod 4.0 | Both default to block ID 140 |
| Gemscraft unversioned / SecretRoomsMod 4.0.2 | Both default to block ID 140 |
| Gemscraft unversioned / Simpleores 2 | Both default to item ID 736-737 |
| Gemscraft unversioned / SpringCoins 1.0.0 | Both default to item ID 711-713 |
| Gemscraft unversioned / Staff of Lightning unversioned | Both default to item ID 656 |
| Gemscraft unversioned / Toomuchtnt 1.1 | Both default to block ID 140-149 |
| Gemscraft unversioned / UsefulCrafts 1.4 | Both default to item ID 725-732 |
| Generator Ports , 1.1.4 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class ms, vx, so it goes in after Forge and may undo part of it |
| Generator Ports , 1.1.4 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class ms, vx, so it goes in after Forge and may undo part of it |
| Generator Ports , 1.1.4 / Risugami's ModLoader unversioned | Both contain Minecraft class vx; whichever is installed last wins |
| Generator Ports , 1.1.4 / TerraFirmaCraft b2-build48g | Both contain Minecraft class vx; whichever is installed last wins |
| Generator Ports , 1.1.4 / Wedge 0.3.0 | Both contain Minecraft class ms; whichever is installed last wins |
| GeneticsMod unversioned / GoldGamerModPack 1.2 | Both contain Minecraft class rd; whichever is installed last wins |
| GeneticsMod unversioned / GravityCraft beta3 | Both contain Minecraft class ahu; whichever is installed last wins |
| GeneticsMod unversioned / Gulliver 0.8.1 | Both contain Minecraft class bc, cb, qr, rd, un, yd; whichever is installed last wins |
| GeneticsMod unversioned / HarderDays 2.6 | Both contain Minecraft class ajg, cb, yd; whichever is installed last wins |
| GeneticsMod unversioned / Human Mod unversioned | Both contain Minecraft class aao; whichever is installed last wins |
| GeneticsMod unversioned / LOTR MOD unversioned | Both contain Minecraft class aao, ahu, cb, yd; whichever is installed last wins |
| GeneticsMod unversioned / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class aao, ahu, so it goes in after Forge and may undo part of it |
| GeneticsMod unversioned / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class aao, ahu, so it goes in after Forge and may undo part of it |
| GeneticsMod unversioned / Mo' Zombies 2.0.2 | Both contain Minecraft class aao, un; whichever is installed last wins |
| GeneticsMod unversioned / Risugami's ModLoader unversioned | Both contain Minecraft class ahu; whichever is installed last wins |
| GeneticsMod unversioned / More Spawn Eggs unversioned | Both contain Minecraft class aao; whichever is installed last wins |
| GeneticsMod unversioned / Museraes Tweaks unversioned | Both contain Minecraft class qr, rd, un, yd; whichever is installed last wins |
| GeneticsMod unversioned / Mystcraft 0.9.1.02 | Both contain Minecraft class un; whichever is installed last wins |
| GeneticsMod unversioned / Pigman Mod unversioned | Both contain Minecraft class aao; whichever is installed last wins |
| GeneticsMod unversioned / RanaCraft 11 | Both contain Minecraft class ajg; whichever is installed last wins |
| GeneticsMod unversioned / ThrowableSlimeballs unversioned | Both contain Minecraft class aao, ahu; whichever is installed last wins |
| GeneticsMod unversioned / Useful Storage 1.0 | Both contain Minecraft class bc; whichever is installed last wins |
| GeneticsMod unversioned / UsefulCrafts 1.4 | Both contain Minecraft class aao, qr; whichever is installed last wins |
| GeneticsMod unversioned / World Tweaks 2 | Both contain Minecraft class qr, rd, un; whichever is installed last wins |
| GeneticsMod unversioned / World Tweaks unversioned | Both contain Minecraft class qr, rd, un; whichever is installed last wins |
| GeneticsMod unversioned / ZombieCraft unversioned | Both contain Minecraft class ajg, cb, yd; whichever is installed last wins |
| GeneticsMod unversioned / Zombires unversioned | Both contain Minecraft class ajg; whichever is installed last wins |
| Glacier Ice 3.0 / HappyCampers 2.7 | Both default to block ID 160 |
| Glacier Ice 3.0 / HeadTrophy unversioned | Both default to block ID 160 |
| Glacier Ice 3.0 / Magma New 11 | Both default to block ID 160 |
| Glacier Ice 3.0 / MinecraftExtra unversioned | Both default to block ID 160 |
| Glacier Ice 3.0 / MoreBlocksMod unversioned | Both default to block ID 160 |
| Glacier Ice 3.0 / Particleman 1.4 | Both default to block ID 160 |
| Glacier Ice 3.0 / RunningPad unversioned | Both default to block ID 160 |
| Glacier Ice 3.0 / Toomuchtnt 1.1 | Both default to block ID 160 |
| Glacier Ice 3.0 / Trampoline Mod 1.8-by | Both default to block ID 160 |
| Glacier Ice 3.0 / YouAreHerobrine mod 1.3 | Both default to block ID 160 |
| GlassCraft 2.95 / Goblins Mod 3.8.7 | Both default to block ID 202-204 |
| GlassCraft 2.95 / Goblins Mod 3.9.1 | Both default to block ID 202-204 |
| GlassCraft 2.95 / GRAVITY SCIENCE 0.4 | Both default to block ID 202-204 |
| GlassCraft 2.95 / Grim3212's Mods 3212 | Both default to block ID 202-204 |
| GlassCraft 2.95 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 202-203 |
| GlassCraft 2.95 / Jammy Furniture Mod 3.6 | Both default to block ID 202-204 |
| GlassCraft 2.95 / Jammy Furniture Mod 780 | Both default to block ID 202-204 |
| GlassCraft 2.95 / MiddleAgesMod 1.2.2 | Both default to block ID 202-204 |
| GlassCraft 2.95 / MoCobblestone 0.1 | Both default to block ID 202 |
| GlassCraft 2.95 / MoMobsOres unversioned | Both default to block ID 202-204 |
| GlassCraft 2.95 / MoreOres 2 | Both default to block ID 202-204 |
| GlassCraft 2.95 / Ore Creepers 1.0.1 | Both default to block ID 202-204 |
| GlassCraft 2.95 / Pokemobs 0.6 | Both default to block ID 202 |
| GlassCraft 2.95 / Pokemobs 5 | Both default to block ID 202 |
| GlassCraft 2.95 / Railcraft 5.3.3 | Both default to block ID 202, 204 |
| GlassCraft 2.95 / Railcraft 5.4.7 | Both default to block ID 202, 204 |
| GlassCraft 2.95 / Railcraft 5.4.7b | Both default to block ID 202, 204 |
| GlassCraft 2.95 / Railcraft 6.0.0pre25 | Both default to block ID 202, 204 |
| GlassCraft 2.95 / Seeds 1.1 | Both default to block ID 202 |
| GlassCraft 2.95 / SimpleGuns 7.0 | Both default to block ID 202-204 |
| GlassCraft 2.95 / Special Cakes unversioned | Both default to block ID 202 |
| GlassCraft 2.95 / The Eternal Frost Mod 1.2 | Both default to block ID 202-204 |
| GlassCraft 2.95 / Toms Mods BlockExpansion 1.2 | Both default to block ID 202-204 |
| GlassCraft 2.95 / Xtra Food 1.0.5 | Both default to block ID 202-204 |
| Glorite 1.1 / Goblins Mod 3.8.7 | Both default to block ID 200-201 |
| Glorite 1.1 / Goblins Mod 3.9.1 | Both default to block ID 201 |
| Glorite 1.1 / GoldGamerModPack 1.2 | Both default to item ID 1258 |
| Glorite 1.1 / GRAVITY SCIENCE 0.4 | Both default to block ID 200-201 |
| Glorite 1.1 / Grenades Plus 15-2845948 | Both default to block ID 200-201 |
| Glorite 1.1 / Grim3212's Mods 3212 | Both default to block ID 200-201 |
| Glorite 1.1 / Grim3212's Mods 3212 | Both default to item ID 1256-1261 |
| Glorite 1.1 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 200-201 |
| Glorite 1.1 / Jammy Furniture Mod 3.6 | Both default to block ID 200-201 |
| Glorite 1.1 / Jammy Furniture Mod 780 | Both default to block ID 200-201 |
| Glorite 1.1 / Lego Mod 1 | Both default to block ID 200 |
| Glorite 1.1 / Lego Mod 1 | Both default to item ID 2256-2257 |
| Glorite 1.1 / Logistics Pipes 0.4.5.67 | Both default to block ID 201 |
| Glorite 1.1 / Logistics Pipes 0.5.0.101 | Both default to block ID 201 |
| Glorite 1.1 / Logistics Pipes 0.5.0.8 | Both default to block ID 201 |
| Glorite 1.1 / MiddleAgesMod 1.2.2 | Both default to block ID 201 |
| Glorite 1.1 / MoCobblestone 0.1 | Both default to block ID 200-201 |
| Glorite 1.1 / MoMobsOres unversioned | Both default to block ID 200-201 |
| Glorite 1.1 / MoreOres 2 | Both default to block ID 200-201 |
| Glorite 1.1 / MoreThenEnough 0.5 | Both default to block ID 200 |
| Glorite 1.1 / Ore Creepers 1.0.1 | Both default to block ID 200-201 |
| Glorite 1.1 / Pacman v0.1 | Both default to item ID 1257 |
| Glorite 1.1 / Pokemobs 0.6 | Both default to block ID 201 |
| Glorite 1.1 / Pokemobs 5 | Both default to block ID 200-201 |
| Glorite 1.1 / RingMod 2.0 | Both default to block ID 200 |
| Glorite 1.1 / RingMod 2.0 | Both default to item ID 1256-1261, 1263-1264 |
| Glorite 1.1 / Seeds 1.1 | Both default to block ID 200-201 |
| Glorite 1.1 / SimpleGuns 7.0 | Both default to block ID 200-201 |
| Glorite 1.1 / Special Cakes unversioned | Both default to block ID 200-201 |
| Glorite 1.1 / Spooncraft Mod 1.0 | Both default to item ID 2256-2260 |
| Glorite 1.1 / The Eternal Frost Mod 1.2 | Both default to block ID 200-201 |
| Glorite 1.1 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201 |
| Glorite 1.1 / Tools Plus 1.0 | Both default to item ID 2256-2260 |
| Glorite 1.1 / Transformers 1.3 | Both default to block ID 200-201 |
| Glorite 1.1 / Trinia unversioned | Both default to item ID 1256-1257, 1273-1275 |
| Glorite 1.1 / UsefulChest 1.3.8 | Both default to block ID 201 |
| Glorite 1.1 / Weaponizer rv4.1 | Both default to item ID 1256-1261, 1263 |
| Glorite 1.1 / Wildcaves 3.0 | Both default to block ID 200 |
| Glorite 1.1 / Xtra Food 1.0.5 | Both default to block ID 200-201 |
| Glorite 1.1 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| GlowingOres unversioned / GoldGamerModPack 1.2 | Both contain Minecraft class pb; whichever is installed last wins |
| GlowingOres unversioned / GravityCraft beta3 | Both contain Minecraft class pb; whichever is installed last wins |
| GlowingOres unversioned / Gulliver 0.8.1 | Both contain Minecraft class pb; whichever is installed last wins |
| GlowingOres unversioned / ID Resolver patch for Forge 3.3.8.152 forge-3.3.8.152 | Both contain Minecraft class pb; whichever is installed last wins |
| GlowingOres unversioned / LOTR MOD unversioned | Both contain Minecraft class pb; whichever is installed last wins |
| GlowingOres unversioned / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class pb, so it goes in after Forge and may undo part of it |
| GlowingOres unversioned / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class pb, so it goes in after Forge and may undo part of it |
| GlowingOres unversioned / UsefulPlus unversioned | Both contain Minecraft class pb; whichever is installed last wins |
| GLSL Shaders Mod unversioned-mc1.4.7 / Minecraft Forge 6.6.2.534-mc1.4.7 | Replaces Forge's copy of Minecraft class ast, ban, bav, baz, bbb, so it goes in after Forge and may undo part of it |
| Goblins Mod 3.8.7 / GRAVITY SCIENCE 0.4 | Both default to block ID 200-212 |
| Goblins Mod 3.8.7 / Grenades Plus 15-2845948 | Both default to block ID 200-201 |
| Goblins Mod 3.8.7 / Grim3212's Mods 3212 | Both default to block ID 200-212, 214 |
| Goblins Mod 3.8.7 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 200-203 |
| Goblins Mod 3.8.7 / Jammy Furniture Mod 3.6 | Both default to block ID 200-212, 214 |
| Goblins Mod 3.8.7 / Jammy Furniture Mod 780 | Both default to block ID 200-212, 214 |
| Goblins Mod 3.8.7 / Lego Mod 1 | Both default to block ID 200 |
| Goblins Mod 3.8.7 / LightMod 1.0 | Both default to block ID 210-212, 214 |
| Goblins Mod 3.8.7 / Logistics Pipes 0.4.5.67 | Both default to block ID 201 |
| Goblins Mod 3.8.7 / Logistics Pipes 0.5.0.101 | Both default to block ID 201 |
| Goblins Mod 3.8.7 / Logistics Pipes 0.5.0.8 | Both default to block ID 201 |
| Goblins Mod 3.8.7 / MiddleAgesMod 1.2.2 | Both default to block ID 201-212 |
| Goblins Mod 3.8.7 / MoCobblestone 0.1 | Both default to block ID 200-202 |
| Goblins Mod 3.8.7 / MoMobsOres unversioned | Both default to block ID 200-206 |
| Goblins Mod 3.8.7 / More Pistons 0.9.6 | Both default to block ID 210-212, 214 |
| Goblins Mod 3.8.7 / More Pistons 0.9.9 | Both default to block ID 210-212, 214 |
| Goblins Mod 3.8.7 / More Pistons 1.0 | Both default to block ID 210-212, 214 |
| Goblins Mod 3.8.7 / More Pistons 1.0-mc1.2.5 | Both default to block ID 210-212, 214 |
| Goblins Mod 3.8.7 / MoreCreative 2.5 | Both default to item ID 604, 606-612, 614-615, 617-620, 622-627 |
| Goblins Mod 3.8.7 / MoreOres 2 | Both default to block ID 200-209 |
| Goblins Mod 3.8.7 / MoreThenEnough 0.5 | Both default to block ID 200, 205-206 |
| Goblins Mod 3.8.7 / ObsidianIngots 3.1.5 | Both default to block ID 211-212 |
| Goblins Mod 3.8.7 / Ore Creepers 1.0.1 | Both default to block ID 200-205 |
| Goblins Mod 3.8.7 / Pam's EarthCraft 1.6.5 | Both default to block ID 206-212 |
| Goblins Mod 3.8.7 / Pokemobs 0.6 | Both default to block ID 201-202 |
| Goblins Mod 3.8.7 / Pokemobs 5 | Both default to block ID 200-202 |
| Goblins Mod 3.8.7 / Railcraft 5.3.3 | Both default to block ID 202, 204-205, 207-209 |
| Goblins Mod 3.8.7 / Railcraft 5.4.7 | Both default to block ID 202, 204-205, 207-209 |
| Goblins Mod 3.8.7 / Railcraft 5.4.7b | Both default to block ID 202, 204-205, 207-209 |
| Goblins Mod 3.8.7 / Railcraft 6.0.0pre25 | Both default to block ID 202, 204-205, 207-211 |
| Goblins Mod 3.8.7 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| Goblins Mod 3.8.7 / RingMod 2.0 | Both default to block ID 200 |
| Goblins Mod 3.8.7 / Seeds 1.1 | Both default to block ID 200-202 |
| Goblins Mod 3.8.7 / SimpleGuns 7.0 | Both default to block ID 200-212, 214 |
| Goblins Mod 3.8.7 / Special Cakes unversioned | Both default to block ID 200-202 |
| Goblins Mod 3.8.7 / The Eternal Frost Mod 1.2 | Both default to block ID 200-208, 210-212, 214 |
| Goblins Mod 3.8.7 / The Legend of Notch beta1031 | Both default to block ID 205-207 |
| Goblins Mod 3.8.7 / The Spider Queen 5.4 | Both default to item ID 604, 607-608, 610, 614, 617-618 |
| Goblins Mod 3.8.7 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-210 |
| Goblins Mod 3.8.7 / Tornadoes 1.0 | Both default to block ID 210 |
| Goblins Mod 3.8.7 / Tornadoes 1.1 | Both default to block ID 210 |
| Goblins Mod 3.8.7 / Transformers 1.3 | Both default to block ID 200-201 |
| Goblins Mod 3.8.7 / Trinia unversioned | Both default to block ID 210-211, 214 |
| Goblins Mod 3.8.7 / Tropicraft 3.0.5 | Both default to block ID 210-211, 214 |
| Goblins Mod 3.8.7 / UsefulChest 1.3.8 | Both default to block ID 201 |
| Goblins Mod 3.8.7 / VariationTorch 1.0.0 | Both default to block ID 211-212, 214 |
| Goblins Mod 3.8.7 / Wildcaves 3.0 | Both default to block ID 200 |
| Goblins Mod 3.8.7 / Xtra Food 1.0.5 | Both default to block ID 200-205 |
| Goblins Mod 3.8.7 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| Goblins Mod 3.9.1 / GRAVITY SCIENCE 0.4 | Both default to block ID 201-213 |
| Goblins Mod 3.9.1 / GRAVITY SCIENCE 0.4 | Both default to item ID 401 |
| Goblins Mod 3.9.1 / Grenades Plus 15-2845948 | Both default to block ID 201 |
| Goblins Mod 3.9.1 / Grim3212's Mods 3212 | Both default to block ID 201-213 |
| Goblins Mod 3.9.1 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 201-203 |
| Goblins Mod 3.9.1 / Jammy Furniture Mod 3.6 | Both default to block ID 201-213 |
| Goblins Mod 3.9.1 / Jammy Furniture Mod 780 | Both default to block ID 201-213 |
| Goblins Mod 3.9.1 / LightMod 1.0 | Both default to block ID 210-213 |
| Goblins Mod 3.9.1 / Logistics Pipes 0.4.5.67 | Both default to block ID 201 |
| Goblins Mod 3.9.1 / Logistics Pipes 0.5.0.101 | Both default to block ID 201 |
| Goblins Mod 3.9.1 / Logistics Pipes 0.5.0.8 | Both default to block ID 201 |
| Goblins Mod 3.9.1 / Magma New 11 | Both default to item ID 407, 420 |
| Goblins Mod 3.9.1 / MiddleAgesMod 1.2.2 | Both default to block ID 201-212 |
| Goblins Mod 3.9.1 / MoCobblestone 0.1 | Both default to block ID 201-202 |
| Goblins Mod 3.9.1 / MoMobsOres unversioned | Both default to block ID 201-206 |
| Goblins Mod 3.9.1 / More Pistons 0.9.6 | Both default to block ID 210-213 |
| Goblins Mod 3.9.1 / More Pistons 0.9.9 | Both default to block ID 210-213 |
| Goblins Mod 3.9.1 / More Pistons 1.0 | Both default to block ID 210-213 |
| Goblins Mod 3.9.1 / More Pistons 1.0-mc1.2.5 | Both default to block ID 210-213 |
| Goblins Mod 3.9.1 / MoreCreative 2.5 | Both default to item ID 351-359, 362-369 |
| Goblins Mod 3.9.1 / MoreOres 2 | Both default to block ID 201-209 |
| Goblins Mod 3.9.1 / MoreThenEnough 0.5 | Both default to block ID 205-206 |
| Goblins Mod 3.9.1 / ObsidianIngots 3.1.5 | Both default to block ID 211-213 |
| Goblins Mod 3.9.1 / Ore Creepers 1.0.1 | Both default to block ID 201-205 |
| Goblins Mod 3.9.1 / Pam's EarthCraft 1.6.5 | Both default to block ID 206-212 |
| Goblins Mod 3.9.1 / Pokemobs 0.6 | Both default to block ID 201-202 |
| Goblins Mod 3.9.1 / Pokemobs 5 | Both default to block ID 201-202 |
| Goblins Mod 3.9.1 / Quidcraft 1.2.5-q | Both default to item ID 416-419, 421-422 |
| Goblins Mod 3.9.1 / Railcraft 5.3.3 | Both default to block ID 202, 204-205, 207-209 |
| Goblins Mod 3.9.1 / Railcraft 5.4.7 | Both default to block ID 202, 204-205, 207-209 |
| Goblins Mod 3.9.1 / Railcraft 5.4.7b | Both default to block ID 202, 204-205, 207-209 |
| Goblins Mod 3.9.1 / Railcraft 6.0.0pre25 | Both default to block ID 202, 204-205, 207-211 |
| Goblins Mod 3.9.1 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| Goblins Mod 3.9.1 / Seeds 1.1 | Both default to block ID 201-202 |
| Goblins Mod 3.9.1 / SimpleGuns 7.0 | Both default to block ID 201-213 |
| Goblins Mod 3.9.1 / Special Cakes unversioned | Both default to block ID 201-202 |
| Goblins Mod 3.9.1 / Steve's Carts 1.4.4 | Both default to item ID 400-401 |
| Goblins Mod 3.9.1 / Steve's Carts 1.5.0 | Both default to item ID 400-401 |
| Goblins Mod 3.9.1 / Steve's Carts 1.5.1 | Both default to item ID 400-401 |
| Goblins Mod 3.9.1 / TerraFirmaCraft b2-build48g | Both default to item ID 349-351, 363-366 |
| Goblins Mod 3.9.1 / The Eternal Frost Mod 1.2 | Both default to block ID 201-208, 210-213 |
| Goblins Mod 3.9.1 / The Legend of Notch beta1031 | Both default to block ID 205-207 |
| Goblins Mod 3.9.1 / Thirstmod 0.6.3 | Both default to item ID 400-420 |
| Goblins Mod 3.9.1 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-210 |
| Goblins Mod 3.9.1 / Tornadoes 1.0 | Both default to block ID 210 |
| Goblins Mod 3.9.1 / Tornadoes 1.1 | Both default to block ID 210 |
| Goblins Mod 3.9.1 / Transformers 1.3 | Both default to block ID 201 |
| Goblins Mod 3.9.1 / Trinia unversioned | Both default to block ID 210-211 |
| Goblins Mod 3.9.1 / Tropicraft 3.0.5 | Both default to block ID 210-211, 213 |
| Goblins Mod 3.9.1 / UsefulChest 1.3.8 | Both default to block ID 201 |
| Goblins Mod 3.9.1 / VariationTorch 1.0.0 | Both default to block ID 211-213 |
| Goblins Mod 3.9.1 / Xtra Food 1.0.5 | Both default to block ID 201-205 |
| GoldGamerModPack 1.2 / GravityCraft beta3 | Both contain Minecraft class pb; whichever is installed last wins |
| GoldGamerModPack 1.2 / Grim3212's Mods 3212 | Both default to item ID 1258 |
| GoldGamerModPack 1.2 / Gulliver 0.8.1 | Both contain Minecraft class aad, pb, rd, yo, yy; whichever is installed last wins |
| GoldGamerModPack 1.2 / ID Resolver patch for Forge 3.3.8.152 forge-3.3.8.152 | Both contain Minecraft class pb; whichever is installed last wins |
| GoldGamerModPack 1.2 / LOTR MOD unversioned | Both contain Minecraft class pb, yo; whichever is installed last wins |
| GoldGamerModPack 1.2 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class pb, so it goes in after Forge and may undo part of it |
| GoldGamerModPack 1.2 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class pb, so it goes in after Forge and may undo part of it |
| GoldGamerModPack 1.2 / Mo' Zombies 2.0.2 | Both contain Minecraft class yy; whichever is installed last wins |
| GoldGamerModPack 1.2 / Museraes Tweaks unversioned | Both contain Minecraft class rd; whichever is installed last wins |
| GoldGamerModPack 1.2 / Mystcraft 0.9.1.02 | Both contain Minecraft class yy; whichever is installed last wins |
| GoldGamerModPack 1.2 / RingMod 2.0 | Both default to item ID 1258 |
| GoldGamerModPack 1.2 / The Eternal Frost Mod 1.2 | Both default to item ID 1504, 1506 |
| GoldGamerModPack 1.2 / UsefulPlus unversioned | Both contain Minecraft class pb; whichever is installed last wins |
| GoldGamerModPack 1.2 / Weaponizer rv4.1 | Both default to item ID 1258, 1504, 1506 |
| GoldGamerModPack 1.2 / World Tweaks 2 | Both contain Minecraft class rd; whichever is installed last wins |
| GoldGamerModPack 1.2 / World Tweaks unversioned | Both contain Minecraft class rd; whichever is installed last wins |
| GRAVITY SCIENCE 0.4 / Grenades Plus 15-2845948 | Both default to block ID 200-201 |
| GRAVITY SCIENCE 0.4 / Grim3212's Mods 3212 | Both default to block ID 200-213 |
| GRAVITY SCIENCE 0.4 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 200-203 |
| GRAVITY SCIENCE 0.4 / Jammy Furniture Mod 3.6 | Both default to block ID 200-213 |
| GRAVITY SCIENCE 0.4 / Jammy Furniture Mod 780 | Both default to block ID 200-213 |
| GRAVITY SCIENCE 0.4 / Lego Mod 1 | Both default to block ID 200 |
| GRAVITY SCIENCE 0.4 / LightMod 1.0 | Both default to block ID 210-213 |
| GRAVITY SCIENCE 0.4 / Logistics Pipes 0.4.5.67 | Both default to block ID 201 |
| GRAVITY SCIENCE 0.4 / Logistics Pipes 0.5.0.101 | Both default to block ID 201 |
| GRAVITY SCIENCE 0.4 / Logistics Pipes 0.5.0.8 | Both default to block ID 201 |
| GRAVITY SCIENCE 0.4 / MiddleAgesMod 1.2.2 | Both default to block ID 201-212 |
| GRAVITY SCIENCE 0.4 / MoCobblestone 0.1 | Both default to block ID 200-202 |
| GRAVITY SCIENCE 0.4 / MoMobsOres unversioned | Both default to block ID 200-206 |
| GRAVITY SCIENCE 0.4 / More Pistons 0.9.6 | Both default to block ID 210-213 |
| GRAVITY SCIENCE 0.4 / More Pistons 0.9.9 | Both default to block ID 210-213 |
| GRAVITY SCIENCE 0.4 / More Pistons 1.0 | Both default to block ID 210-213 |
| GRAVITY SCIENCE 0.4 / More Pistons 1.0-mc1.2.5 | Both default to block ID 210-213 |
| GRAVITY SCIENCE 0.4 / MoreOres 2 | Both default to block ID 200-209 |
| GRAVITY SCIENCE 0.4 / MoreThenEnough 0.5 | Both default to block ID 200, 205-206 |
| GRAVITY SCIENCE 0.4 / ObsidianIngots 3.1.5 | Both default to block ID 211-213 |
| GRAVITY SCIENCE 0.4 / Ore Creepers 1.0.1 | Both default to block ID 200-205 |
| GRAVITY SCIENCE 0.4 / Pam's EarthCraft 1.6.5 | Both default to block ID 206-212 |
| GRAVITY SCIENCE 0.4 / Pokemobs 0.6 | Both default to block ID 201-202 |
| GRAVITY SCIENCE 0.4 / Pokemobs 5 | Both default to block ID 200-202 |
| GRAVITY SCIENCE 0.4 / Railcraft 5.3.3 | Both default to block ID 202, 204-205, 207-209 |
| GRAVITY SCIENCE 0.4 / Railcraft 5.4.7 | Both default to block ID 202, 204-205, 207-209 |
| GRAVITY SCIENCE 0.4 / Railcraft 5.4.7b | Both default to block ID 202, 204-205, 207-209 |
| GRAVITY SCIENCE 0.4 / Railcraft 6.0.0pre25 | Both default to block ID 202, 204-205, 207-211 |
| GRAVITY SCIENCE 0.4 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| GRAVITY SCIENCE 0.4 / RingMod 2.0 | Both default to block ID 200 |
| GRAVITY SCIENCE 0.4 / Seeds 1.1 | Both default to block ID 200-202 |
| GRAVITY SCIENCE 0.4 / SimpleGuns 7.0 | Both default to block ID 200-213 |
| GRAVITY SCIENCE 0.4 / Special Cakes unversioned | Both default to block ID 200-202 |
| GRAVITY SCIENCE 0.4 / Steve's Carts 1.4.4 | Both default to item ID 401 |
| GRAVITY SCIENCE 0.4 / Steve's Carts 1.5.0 | Both default to item ID 401 |
| GRAVITY SCIENCE 0.4 / Steve's Carts 1.5.1 | Both default to item ID 401 |
| GRAVITY SCIENCE 0.4 / The Eternal Frost Mod 1.2 | Both default to block ID 200-208, 210-213 |
| GRAVITY SCIENCE 0.4 / The Legend of Notch beta1031 | Both default to block ID 205-207 |
| GRAVITY SCIENCE 0.4 / Thirstmod 0.6.3 | Both default to item ID 401 |
| GRAVITY SCIENCE 0.4 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-210 |
| GRAVITY SCIENCE 0.4 / Tornadoes 1.0 | Both default to block ID 210 |
| GRAVITY SCIENCE 0.4 / Tornadoes 1.1 | Both default to block ID 210 |
| GRAVITY SCIENCE 0.4 / Transformers 1.3 | Both default to block ID 200-201 |
| GRAVITY SCIENCE 0.4 / Trinia unversioned | Both default to block ID 210-211 |
| GRAVITY SCIENCE 0.4 / Tropicraft 3.0.5 | Both default to block ID 210-211, 213 |
| GRAVITY SCIENCE 0.4 / UsefulChest 1.3.8 | Both default to block ID 201 |
| GRAVITY SCIENCE 0.4 / VariationTorch 1.0.0 | Both default to block ID 211-213 |
| GRAVITY SCIENCE 0.4 / Wildcaves 3.0 | Both default to block ID 200 |
| GRAVITY SCIENCE 0.4 / Xtra Food 1.0.5 | Both default to block ID 200-205 |
| GRAVITY SCIENCE 0.4 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| GravityCraft beta3 / Green Stone Wire Mod 0.2.4 | Both contain Minecraft class aes, aff; whichever is installed last wins |
| GravityCraft beta3 / Gulliver 0.8.1 | Both contain Minecraft class aah, acq, adl, aes, ain, ki, l, lr, nn, pb, pm, we, xd, yr, yw; whichever is installed last wins |
| GravityCraft beta3 / Hunger Tweaks unversioned | Both contain Minecraft class yw; whichever is installed last wins |
| GravityCraft beta3 / ID Resolver patch for Forge 3.3.8.152 forge-3.3.8.152 | Both contain Minecraft class pb, yr; whichever is installed last wins |
| GravityCraft beta3 / ImprovedFirstPersonMod r3 | Both contain Minecraft class we; whichever is installed last wins |
| GravityCraft beta3 / Infinite Map Visualizer unversioned | Both contain Minecraft class net/minecraft/client/Minecraft; whichever is installed last wins |
| GravityCraft beta3 / LOTR MOD unversioned | Both contain Minecraft class acq, ahu, ain, aiy, aly, net/minecraft/client/Minecraft, nn, pb, pm, we, xd, yr, yw; whichever is installed last wins |
| GravityCraft beta3 / Melon Equipment Mod 1.0 | Both contain Minecraft class we; whichever is installed last wins |
| GravityCraft beta3 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class ach, ack, acq, adl, adz, aes, aff, ahu, aia, aiv, aiy, alb, ct, cw, fq, ki, ko, kw, l, lr, net/minecraft/client/Minecraft, nn, pb, we, xd, xh, yr, yw, so it goes in after Forge and may undo part of it |
| GravityCraft beta3 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class ach, ack, acq, adl, adz, aes, aff, ahu, aia, aiv, aiy, alb, ct, cw, fq, ki, ko, kw, l, lr, net/minecraft/client/Minecraft, nn, pb, vd, we, xd, xh, yr, yw, so it goes in after Forge and may undo part of it |
| GravityCraft beta3 / Mo' Zombies 2.0.2 | Both contain Minecraft class um, yr, yw; whichever is installed last wins |
| GravityCraft beta3 / Risugami's ModLoader unversioned | Both contain Minecraft class adl, ahu, alb, fq, ko; whichever is installed last wins |
| GravityCraft beta3 / ModLoaderMP 1 | Both contain Minecraft class adl; whichever is installed last wins |
| GravityCraft beta3 / MoreCreative 2.5 | Both contain Minecraft class aff, ain, net/minecraft/client/Minecraft; whichever is installed last wins |
| GravityCraft beta3 / MoreOres 2 | Both contain Minecraft class yr; whichever is installed last wins |
| GravityCraft beta3 / Museraes Tweaks unversioned | Both contain Minecraft class fq, yw; whichever is installed last wins |
| GravityCraft beta3 / Mystcraft 0.8.6b-forge-3.3.7.135 | Both contain Minecraft class alb, fq, je, xd; whichever is installed last wins |
| GravityCraft beta3 / Mystcraft 0.8.6b-other-build | Both contain Minecraft class alb, fq, je, xd; whichever is installed last wins |
| GravityCraft beta3 / Mystcraft 0.9.1.02 | Both contain Minecraft class aia, alb, fq, je, xd; whichever is installed last wins |
| GravityCraft beta3 / NiceGUI Latest unversioned | Both contain Minecraft class ain; whichever is installed last wins |
| GravityCraft beta3 / OptiFine 1.2.5-hd-c6 | Both contain Minecraft class acq, adz, ct, l, lr; whichever is installed last wins |
| GravityCraft beta3 / OptiFine 6 | Both contain Minecraft class acq, adz, ct, l, lr; whichever is installed last wins |
| GravityCraft beta3 / OptiFine unversioned | Both contain Minecraft class acq, adz, ct, l, lr; whichever is installed last wins |
| GravityCraft beta3 / Original Chests Mod unversioned | Both contain Minecraft class ach, ahm; whichever is installed last wins |
| GravityCraft beta3 / Player API render-1.4 | Both contain Minecraft class we; whichever is installed last wins |
| GravityCraft beta3 / RanaCraft 11 | Both contain Minecraft class we; whichever is installed last wins |
| GravityCraft beta3 / Rei's Minimap 3.0-04 | Both contain Minecraft class aiy; whichever is installed last wins |
| GravityCraft beta3 / Rei's Minimap 3.2-04 | Both contain Minecraft class aiy; whichever is installed last wins |
| GravityCraft beta3 / Rei's Minimap 3.2-05 | Both contain Minecraft class aiy; whichever is installed last wins |
| GravityCraft beta3 / Render Player API 1.3 | Both contain Minecraft class we; whichever is installed last wins |
| GravityCraft beta3 / robotobloks' Realistic Sky Mod unversioned-1.2.5 | Both contain Minecraft class l; whichever is installed last wins |
| GravityCraft beta3 / Sandbox 3.2 | Both contain Minecraft class ko; whichever is installed last wins |
| GravityCraft beta3 / SimpleGuns 7.0 | Both contain Minecraft class lr; whichever is installed last wins |
| GravityCraft beta3 / Smart Moving 9.5 | Both contain Minecraft class adl, ki, net/minecraft/client/Minecraft; whichever is installed last wins |
| GravityCraft beta3 / Somnia v24 | Both contain Minecraft class pm; whichever is installed last wins |
| GravityCraft beta3 / Stepup unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| GravityCraft beta3 / Stop Gravity unversioned | Both contain Minecraft class yp; whichever is installed last wins |
| GravityCraft beta3 / Telescope v5.3 | Both contain Minecraft class lr; whichever is installed last wins |
| GravityCraft beta3 / TerraFirmaCraft b2-build48g | Both contain Minecraft class alb, aly; whichever is installed last wins |
| GravityCraft beta3 / ThrowableSlimeballs unversioned | Both contain Minecraft class acq, ahu, yr; whichever is installed last wins |
| GravityCraft beta3 / Tropicraft 3.0.5 | Both contain Minecraft class lr; whichever is installed last wins |
| GravityCraft beta3 / UsefulPlus unversioned | Both contain Minecraft class aiy, pb; whichever is installed last wins |
| GravityCraft beta3 / VillageInfo unversioned | Both contain Minecraft class aiy; whichever is installed last wins |
| GravityCraft beta3 / WASTELAND MOD unversioned | Both contain Minecraft class agp, alb, aly; whichever is installed last wins |
| GravityCraft beta3 / WMLLStable 21125 | Both contain Minecraft class aiy; whichever is installed last wins |
| GravityCraft beta3 / World Downloader Mod by Nairol unversioned | Both contain Minecraft class ack, je, wq; whichever is installed last wins |
| GravityCraft beta3 / World Tweaks 1.2.5 | Both contain Minecraft class ki; whichever is installed last wins |
| GravityCraft beta3 / World Tweaks 2 | Both contain Minecraft class aly, ki; whichever is installed last wins |
| GravityCraft beta3 / World Tweaks unversioned | Both contain Minecraft class aly; whichever is installed last wins |
| GravityCraft beta3 / ZombieCraft unversioned | Both contain Minecraft class acq, yr, yw; whichever is installed last wins |
| Green Stone Wire Mod 0.2.4 / Gulliver 0.8.1 | Both contain Minecraft class acb, aes, ajf, az, kt, ul; whichever is installed last wins |
| Green Stone Wire Mod 0.2.4 / LittleBlocksMod 1.12 | Both contain Minecraft class abc, az; whichever is installed last wins |
| Green Stone Wire Mod 0.2.4 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class abc, acb, aes, aff, ahi, alj, alk, km, kt, pt, qx, ul, so it goes in after Forge and may undo part of it |
| Green Stone Wire Mod 0.2.4 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class abc, acb, aes, aff, ahi, alj, alk, km, kt, pt, qx, ul, so it goes in after Forge and may undo part of it |
| Green Stone Wire Mod 0.2.4 / Mo' Zombies 2.0.2 | Both contain Minecraft class km; whichever is installed last wins |
| Green Stone Wire Mod 0.2.4 / Risugami's ModLoader unversioned | Both contain Minecraft class alj; whichever is installed last wins |
| Green Stone Wire Mod 0.2.4 / ModLoaderMP 1 | Both contain Minecraft class dw; whichever is installed last wins |
| Green Stone Wire Mod 0.2.4 / More Pistons 0.9.6 | Both contain Minecraft class abc; whichever is installed last wins |
| Green Stone Wire Mod 0.2.4 / More Pistons 0.9.9 | Both contain Minecraft class abc; whichever is installed last wins |
| Green Stone Wire Mod 0.2.4 / More Pistons 1.0 | Both contain Minecraft class abc; whichever is installed last wins |
| Green Stone Wire Mod 0.2.4 / MoreCreative 2.5 | Both contain Minecraft class aff; whichever is installed last wins |
| Green Stone Wire Mod 0.2.4 / Mystcraft 0.9.1.02 | Both contain Minecraft class km; whichever is installed last wins |
| Green Stone Wire Mod 0.2.4 / Torches Everywhere unversioned | Both contain Minecraft class pt; whichever is installed last wins |
| Green Stone Wire Mod 0.2.4 / UsefulCrafts 1.4 | Both contain Minecraft class alj; whichever is installed last wins |
| Green Stone Wire Mod 0.2.4 / Well Dungeons unversioned | Both contain Minecraft class qx; whichever is installed last wins |
| Greg's Lighting 1.3.1 / Grimoire of Gaia 1.0.8 | Both default to block ID 253-255 |
| Greg's Lighting 1.3.1 / InfiBase 1.0.9 | Both default to block ID 252-253 |
| Greg's Lighting 1.3.1 / InfiCraft 1.2.5 | Both default to block ID 252-253 |
| Greg's Lighting 1.3.1 / InfiTools 3.0 | Both default to block ID 252-253 |
| Greg's Lighting 1.3.1 / Jammy Furniture Mod 3.6 | Both default to block ID 252-253 |
| Greg's Lighting 1.3.1 / MineChem 1 | Both default to block ID 253 |
| Greg's Lighting 1.3.1 / MineChem 1.6 | Both default to block ID 253 |
| Greg's Lighting 1.3.1 / Solar Apocalypse 3.5 | Both default to block ID 252-253 |
| Greg's Lighting 1.3.1 / Star Wars mod (Alpha) alpha-0.2.21.2.5 | Both default to block ID 254 |
| Greg's Lighting 1.3.1 / Trinia unversioned | Both default to block ID 252-255 |
| Greg's Lighting 1.9.1 / SG Craft 0.7.3 | Both default to block ID 4095 |
| Greg's Lighting 1.9.1 / SG Craft 0.7.3 | Both default to item ID 31743 |
| Grenades Plus 14 / The Legend of Notch beta1031 | Both default to item ID 7256-7265 |
| Grenades Plus 15-2845948 / Grim3212's Mods 3212 | Both default to block ID 200-201 |
| Grenades Plus 15-2845948 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 200-201 |
| Grenades Plus 15-2845948 / Jammy Furniture Mod 3.6 | Both default to block ID 200-201 |
| Grenades Plus 15-2845948 / Jammy Furniture Mod 780 | Both default to block ID 200-201 |
| Grenades Plus 15-2845948 / Lego Mod 1 | Both default to block ID 200 |
| Grenades Plus 15-2845948 / Logistics Pipes 0.4.5.67 | Both default to block ID 201 |
| Grenades Plus 15-2845948 / Logistics Pipes 0.5.0.101 | Both default to block ID 201 |
| Grenades Plus 15-2845948 / Logistics Pipes 0.5.0.8 | Both default to block ID 201 |
| Grenades Plus 15-2845948 / MiddleAgesMod 1.2.2 | Both default to block ID 201 |
| Grenades Plus 15-2845948 / MoCobblestone 0.1 | Both default to block ID 200-201 |
| Grenades Plus 15-2845948 / MoMobsOres unversioned | Both default to block ID 200-201 |
| Grenades Plus 15-2845948 / MoreOres 2 | Both default to block ID 200-201 |
| Grenades Plus 15-2845948 / MoreThenEnough 0.5 | Both default to block ID 200 |
| Grenades Plus 15-2845948 / Ore Creepers 1.0.1 | Both default to block ID 200-201 |
| Grenades Plus 15-2845948 / Pokemobs 0.6 | Both default to block ID 201 |
| Grenades Plus 15-2845948 / Pokemobs 5 | Both default to block ID 200-201 |
| Grenades Plus 15-2845948 / RingMod 2.0 | Both default to block ID 200 |
| Grenades Plus 15-2845948 / Seeds 1.1 | Both default to block ID 200-201 |
| Grenades Plus 15-2845948 / SimpleGuns 7.0 | Both default to block ID 200-201 |
| Grenades Plus 15-2845948 / Special Cakes unversioned | Both default to block ID 200-201 |
| Grenades Plus 15-2845948 / The Eternal Frost Mod 1.2 | Both default to block ID 200-201 |
| Grenades Plus 15-2845948 / The Legend of Notch beta1031 | Both default to item ID 7256-7265 |
| Grenades Plus 15-2845948 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201 |
| Grenades Plus 15-2845948 / Transformers 1.3 | Both default to block ID 200-201 |
| Grenades Plus 15-2845948 / UsefulChest 1.3.8 | Both default to block ID 201 |
| Grenades Plus 15-2845948 / Wildcaves 3.0 | Both default to block ID 200 |
| Grenades Plus 15-2845948 / Xtra Food 1.0.5 | Both default to block ID 200-201 |
| Grenades Plus 15-2845948 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| Grim3212's Mods 3212 / IceAge Dimension Mod 2.0-by | Both default to block ID 240-241 |
| Grim3212's Mods 3212 / InfusementCraft unversioned | Both default to block ID 180-185 |
| Grim3212's Mods 3212 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 180-192, 200-203 |
| Grim3212's Mods 3212 / Iron Chests 3.3.1.21 | Both default to block ID 181 |
| Grim3212's Mods 3212 / Iron Chests 3.3.1.22 | Both default to block ID 181 |
| Grim3212's Mods 3212 / Iron Chests 3.4.2.28 | Both default to block ID 181 |
| Grim3212's Mods 3212 / Iron Chests 3.4.2.28-mc1.2.5 | Both default to block ID 181 |
| Grim3212's Mods 3212 / Iron Chests 3.7.2.39 | Both default to block ID 181 |
| Grim3212's Mods 3212 / Iron Chests 3.8.0.40 | Both default to block ID 181 |
| Grim3212's Mods 3212 / Iron Chests 3.8.0.40-mc1.2.5 | Both default to block ID 181 |
| Grim3212's Mods 3212 / Italian Food 2.1.2 | Both default to block ID 217-222 |
| Grim3212's Mods 3212 / Jammy Furniture Mod 3.6 | Both default to block ID 200-222, 240-241 |
| Grim3212's Mods 3212 / Jammy Furniture Mod 3.6 | Both default to item ID 6020-6026 |
| Grim3212's Mods 3212 / Jammy Furniture Mod 780 | Both default to block ID 200-222, 240-241 |
| Grim3212's Mods 3212 / Lava Decay unversioned | Both contain Minecraft class kr; whichever is installed last wins |
| Grim3212's Mods 3212 / Lego Mod 1 | Both default to block ID 200 |
| Grim3212's Mods 3212 / LightMod 1.0 | Both default to block ID 210-216 |
| Grim3212's Mods 3212 / Logistics Pipes 0.4.5.67 | Both default to block ID 201 |
| Grim3212's Mods 3212 / Logistics Pipes 0.5.0.101 | Both default to block ID 201 |
| Grim3212's Mods 3212 / Logistics Pipes 0.5.0.8 | Both default to block ID 201 |
| Grim3212's Mods 3212 / MiddleAgesMod 1.2.2 | Both default to block ID 201-212 |
| Grim3212's Mods 3212 / Millénaire 2.5.1 | Both default to block ID 180-186 |
| Grim3212's Mods 3212 / Millénaire 2.5.2 | Both default to block ID 180-186 |
| Grim3212's Mods 3212 / Millénaire 2.5.3 | Both default to block ID 180-186 |
| Grim3212's Mods 3212 / Millénaire 2.5.4 | Both default to block ID 180-186 |
| Grim3212's Mods 3212 / Millénaire 2.5.5 | Both default to block ID 180-186 |
| Grim3212's Mods 3212 / Millénaire 2.5.7 | Both default to block ID 180-186 |
| Grim3212's Mods 3212 / Millénaire 2.5.8 | Both default to block ID 180-186 |
| Grim3212's Mods 3212 / Millénaire 2.5.9 | Both default to block ID 180-186 |
| Grim3212's Mods 3212 / Millénaire 2.6 | Both default to block ID 180-186 |
| Grim3212's Mods 3212 / Millénaire 2.6.1 | Both default to block ID 180-186 |
| Grim3212's Mods 3212 / Millénaire 2.7 | Both default to block ID 180-186 |
| Grim3212's Mods 3212 / Millénaire 2.7.1 | Both default to block ID 180-186 |
| Grim3212's Mods 3212 / Millénaire 2.7.2 | Both default to block ID 180-186 |
| Grim3212's Mods 3212 / Millénaire 2.7.3 | Both default to block ID 180-186 |
| Grim3212's Mods 3212 / Millénaire 2.7.4 | Both default to block ID 180-186 |
| Grim3212's Mods 3212 / Millénaire 2.7.5 | Both default to block ID 180-186 |
| Grim3212's Mods 3212 / Millénaire 2.7.6 | Both default to block ID 180-186 |
| Grim3212's Mods 3212 / Millénaire 2.7.7 | Both default to block ID 180-186 |
| Grim3212's Mods 3212 / Millénaire 2.7.8 | Both default to block ID 180-186 |
| Grim3212's Mods 3212 / Mo Gems unversioned | Both default to block ID 145-148 |
| Grim3212's Mods 3212 / Mo Gems unversioned | Both default to item ID 759-760 |
| Grim3212's Mods 3212 / Mo' Zombies 2.0.2 | Both contain Minecraft class kr; whichever is installed last wins |
| Grim3212's Mods 3212 / MoCobblestone 0.1 | Both default to block ID 200-202 |
| Grim3212's Mods 3212 / MoMobsOres unversioned | Both default to block ID 200-206 |
| Grim3212's Mods 3212 / More Ores Mod 2267359 | Both default to block ID 167 |
| Grim3212's Mods 3212 / More Pistons 0.9.6 | Both default to block ID 210-218 |
| Grim3212's Mods 3212 / More Pistons 0.9.9 | Both default to block ID 210-218 |
| Grim3212's Mods 3212 / More Pistons 1.0 | Both default to block ID 210-220 |
| Grim3212's Mods 3212 / More Pistons 1.0-mc1.2.5 | Both default to block ID 210-220 |
| Grim3212's Mods 3212 / More Stairs and Hidden Lights unversioned | Both default to block ID 217-222 |
| Grim3212's Mods 3212 / MoreBlocksMod unversioned | Both default to block ID 167 |
| Grim3212's Mods 3212 / MoreOres 2 | Both default to block ID 200-209 |
| Grim3212's Mods 3212 / MoreThenEnough 0.5 | Both default to block ID 200, 205-206 |
| Grim3212's Mods 3212 / Museraes Tweaks unversioned | Both contain Minecraft class kr; whichever is installed last wins |
| Grim3212's Mods 3212 / No Infinite Water (WaterNoJoin) unversioned | Both contain Minecraft class kr; whichever is installed last wins |
| Grim3212's Mods 3212 / Obsidian++ v7 1.3 | Both default to item ID 759 |
| Grim3212's Mods 3212 / ObsidianIngots 3.1.5 | Both default to block ID 211-213, 219 |
| Grim3212's Mods 3212 / Ore Creepers 1.0.1 | Both default to block ID 200-205 |
| Grim3212's Mods 3212 / Pacman v0.1 | Both default to item ID 1257 |
| Grim3212's Mods 3212 / Pam's EarthCraft 1.6.5 | Both default to block ID 167, 206-212, 240-241 |
| Grim3212's Mods 3212 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 189-191, 215-217 |
| Grim3212's Mods 3212 / Pam's HarvestCraft 5.3.8.2 | Both default to item ID 5688-5695, 5697-5701 |
| Grim3212's Mods 3212 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| Grim3212's Mods 3212 / Pokemobs 0.6 | Both default to block ID 201-202 |
| Grim3212's Mods 3212 / Pokemobs 5 | Both default to block ID 200-202 |
| Grim3212's Mods 3212 / Power Converters 1.3.4 | Both default to block ID 190 |
| Grim3212's Mods 3212 / Power Converters 1.3.4-mc1.2.5 | Both default to block ID 190 |
| Grim3212's Mods 3212 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| Grim3212's Mods 3212 / Railcraft 5.3.3 | Both default to block ID 202, 204-205, 207-209 |
| Grim3212's Mods 3212 / Railcraft 5.4.7 | Both default to block ID 202, 204-205, 207-209 |
| Grim3212's Mods 3212 / Railcraft 5.4.7b | Both default to block ID 202, 204-205, 207-209 |
| Grim3212's Mods 3212 / Railcraft 6.0.0pre25 | Both default to block ID 202, 204-205, 207-211 |
| Grim3212's Mods 3212 / Ramsbeckite 1.0 | Both default to block ID 190-192 |
| Grim3212's Mods 3212 / RedPower 2 2.0p | Both default to block ID 136, 145-148 |
| Grim3212's Mods 3212 / RedPower 2 2.0pr5b2 | Both default to block ID 136, 145-148 |
| Grim3212's Mods 3212 / RedPower 2 r5b2 | Both default to block ID 136, 145-148 |
| Grim3212's Mods 3212 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| Grim3212's Mods 3212 / RingMod 2.0 | Both default to block ID 200 |
| Grim3212's Mods 3212 / RingMod 2.0 | Both default to item ID 1256-1261 |
| Grim3212's Mods 3212 / SecretRoomsMod 4.0 | Both default to block ID 136 |
| Grim3212's Mods 3212 / SecretRoomsMod 4.0.2 | Both default to block ID 136 |
| Grim3212's Mods 3212 / Seeds 1.1 | Both default to block ID 200-202 |
| Grim3212's Mods 3212 / Shelf r1 | Both default to block ID 180 |
| Grim3212's Mods 3212 / Shelf r2 | Both default to block ID 180 |
| Grim3212's Mods 3212 / SimpleGuns 7.0 | Both default to block ID 200-214 |
| Grim3212's Mods 3212 / Simpleores 2 | Both default to block ID 180-184, 190-192 |
| Grim3212's Mods 3212 / Special Cakes unversioned | Both default to block ID 200-202 |
| Grim3212's Mods 3212 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Grim3212's Mods 3212 / Spooncraft Mod 1.0 | Both default to item ID 2255 |
| Grim3212's Mods 3212 / TerraFirmaCraft b2-build48g | Both contain Minecraft class kr; whichever is installed last wins |
| Grim3212's Mods 3212 / TF2 Teleporter, Dispenser and Sentry 1.2.5a | Both default to block ID 240-241 |
| Grim3212's Mods 3212 / The Eternal Frost Mod 1.2 | Both default to block ID 180-192, 200-208, 210-219, 221-222, 240-241 |
| Grim3212's Mods 3212 / The Legend of Notch beta1031 | Both default to block ID 205-207 |
| Grim3212's Mods 3212 / The Spider Queen 5.4 | Both default to block ID 180-186, 189 |
| Grim3212's Mods 3212 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-210 |
| Grim3212's Mods 3212 / Toms Mods BlockExpansion 1.2 | Both default to item ID 759 |
| Grim3212's Mods 3212 / Toomuchtnt 1.1 | Both default to block ID 145-148 |
| Grim3212's Mods 3212 / Tornadoes 1.0 | Both default to block ID 210 |
| Grim3212's Mods 3212 / Tornadoes 1.1 | Both default to block ID 210 |
| Grim3212's Mods 3212 / Transformers 1.3 | Both default to block ID 200-201 |
| Grim3212's Mods 3212 / TrapCraft 1.03 | Both default to block ID 184-191 |
| Grim3212's Mods 3212 / Trinia unversioned | Both default to block ID 210-211, 214-215 |
| Grim3212's Mods 3212 / Trinia unversioned | Both default to item ID 1256-1257 |
| Grim3212's Mods 3212 / Tropicraft 3.0.5 | Both default to block ID 210-211, 213-219, 221-222, 240-241 |
| Grim3212's Mods 3212 / The Twilight Forest 1.10.1 | Both default to block ID 136 |
| Grim3212's Mods 3212 / The Twilight Forest 1.8.0 | Both default to block ID 136 |
| Grim3212's Mods 3212 / The Twilight Forest 1.9.0 | Both default to block ID 136 |
| Grim3212's Mods 3212 / Ultimate Fist 1.2.5-u | Both default to item ID 7864 |
| Grim3212's Mods 3212 / Undead 0.4 | Both default to block ID 180 |
| Grim3212's Mods 3212 / Undead 0.5 | Both default to block ID 180, 182 |
| Grim3212's Mods 3212 / Undead 04 | Both default to block ID 180 |
| Grim3212's Mods 3212 / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| Grim3212's Mods 3212 / Useful Storage 1.0 | Both default to block ID 167 |
| Grim3212's Mods 3212 / UsefulChest 1.3.8 | Both default to block ID 201 |
| Grim3212's Mods 3212 / UsefulCrafts 1.4 | Both default to block ID 185 |
| Grim3212's Mods 3212 / VariableDispenser 1.0.1 | Both default to block ID 216 |
| Grim3212's Mods 3212 / VariationTorch 1.0.0 | Both default to block ID 211-215 |
| Grim3212's Mods 3212 / Weaponizer rv4.1 | Both default to block ID 180-191 |
| Grim3212's Mods 3212 / Weaponizer rv4.1 | Both default to item ID 1256-1261 |
| Grim3212's Mods 3212 / Wildcaves 3.0 | Both default to block ID 200 |
| Grim3212's Mods 3212 / World Tweaks 2 | Both contain Minecraft class aer; whichever is installed last wins |
| Grim3212's Mods 3212 / Xtra Food 1.0.5 | Both default to block ID 200-205 |
| Grim3212's Mods 3212 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| Grimoire of Gaia 1.0.8 / InfiBase 1.0.9 | Both default to block ID 253 |
| Grimoire of Gaia 1.0.8 / InfiCraft 1.2.5 | Both default to block ID 253 |
| Grimoire of Gaia 1.0.8 / InfiTools 3.0 | Both default to block ID 253 |
| Grimoire of Gaia 1.0.8 / Jammy Furniture Mod 3.6 | Both default to block ID 253 |
| Grimoire of Gaia 1.0.8 / MineChem 1 | Both default to block ID 253 |
| Grimoire of Gaia 1.0.8 / MineChem 1.6 | Both default to block ID 253 |
| Grimoire of Gaia 1.0.8 / Solar Apocalypse 3.5 | Both default to block ID 253 |
| Grimoire of Gaia 1.0.8 / Star Wars mod (Alpha) alpha-0.2.21.2.5 | Both default to block ID 254 |
| Grimoire of Gaia 1.0.8 / TrapCraft 1.03 | Both default to item ID 2061 |
| Grimoire of Gaia 1.0.8 / Trinia unversioned | Both default to block ID 253-255 |
| GrooveMonster rv1.1 / Gulliver 0.8.1 | Both contain Minecraft class xg; whichever is installed last wins |
| GrooveMonster rv1.1 / Human Villagers 1.5 | Both contain Minecraft class vb; whichever is installed last wins |
| GrooveMonster rv1.1 / ImprovedFirstPersonMod r3 | Both contain Minecraft class xg; whichever is installed last wins |
| GrooveMonster rv1.1 / LOTR MOD unversioned | Both contain Minecraft class xg; whichever is installed last wins |
| GrooveMonster rv1.1 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class afm, so it goes in after Forge and may undo part of it |
| GrooveMonster rv1.1 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class afm, so it goes in after Forge and may undo part of it |
| GrooveMonster rv1.1 / Snow Golem 1.0 | Both contain Minecraft class afm; whichever is installed last wins |
| GrooveMonster rv1.1 / ZombieCraft unversioned | Both contain Minecraft class xg; whichever is installed last wins |
| GuiAPI 0.14.3 / MoAPI 9 | Both contain Minecraft class cd; whichever is installed last wins |
| GuiAPI 0.14.4 / MoAPI 9 | Both contain Minecraft class cd; whichever is installed last wins |
| Gulliver 0.8.1 / HarderDays 2.6 | Both contain Minecraft class aja, cb, jg, yd; whichever is installed last wins |
| Gulliver 0.8.1 / Human Villagers 1.5 | Both contain Minecraft class ed; whichever is installed last wins |
| Gulliver 0.8.1 / Hunger Tweaks unversioned | Both contain Minecraft class ne, yw; whichever is installed last wins |
| Gulliver 0.8.1 / ID Resolver patch for Forge 3.3.8.152 forge-3.3.8.152 | Both contain Minecraft class pb, yr; whichever is installed last wins |
| Gulliver 0.8.1 / ImprovedFirstPersonMod r3 | Both contain Minecraft class we, xg; whichever is installed last wins |
| Gulliver 0.8.1 / LittleBlocksMod 1.12 | Both contain Minecraft class az, hb; whichever is installed last wins |
| Gulliver 0.8.1 / LOTR MOD unversioned | Both contain Minecraft class aan, acq, ain, amm, ax, cb, ed, nn, pb, pm, rv, sf, tw, we, xd, xg, yd, yo, yr, yw; whichever is installed last wins |
| Gulliver 0.8.1 / Melon Equipment Mod 1.0 | Both contain Minecraft class we; whichever is installed last wins |
| Gulliver 0.8.1 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class acb, acq, adl, aes, ahg, ama, amc, bb, cu, ic, jg, ki, kt, l, lr, mn, nn, of, pb, rk, tg, tw, ul, uo, we, xd, yr, yw, so it goes in after Forge and may undo part of it |
| Gulliver 0.8.1 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class acb, acq, adl, aes, ahg, ama, amc, bb, cu, ic, jg, ki, kt, l, lr, mn, nn, of, pb, rk, tg, tw, ul, uo, we, xd, yr, yw, so it goes in after Forge and may undo part of it |
| Gulliver 0.8.1 / Mo' Zombies 2.0.2 | Both contain Minecraft class av, q, un, yr, yw, yy, zi; whichever is installed last wins |
| Gulliver 0.8.1 / Risugami's ModLoader unversioned | Both contain Minecraft class adl, ahg; whichever is installed last wins |
| Gulliver 0.8.1 / ModLoaderMP 1 | Both contain Minecraft class adl; whichever is installed last wins |
| Gulliver 0.8.1 / MoreCreative 2.5 | Both contain Minecraft class ain, rk; whichever is installed last wins |
| Gulliver 0.8.1 / MoreOres 2 | Both contain Minecraft class yr; whichever is installed last wins |
| Gulliver 0.8.1 / Museraes Tweaks unversioned | Both contain Minecraft class ajp, cu, ep, jg, qr, qy, rd, un, yd, yw; whichever is installed last wins |
| Gulliver 0.8.1 / Mystcraft 0.8.6b-forge-3.3.7.135 | Both contain Minecraft class xd; whichever is installed last wins |
| Gulliver 0.8.1 / Mystcraft 0.8.6b-other-build | Both contain Minecraft class xd; whichever is installed last wins |
| Gulliver 0.8.1 / Mystcraft 0.9.1.02 | Both contain Minecraft class jg, mn, tw, un, xd, yy; whichever is installed last wins |
| Gulliver 0.8.1 / NiceGUI Latest unversioned | Both contain Minecraft class ain; whichever is installed last wins |
| Gulliver 0.8.1 / No More Silverfish Griefing 01 | Both contain Minecraft class qn; whichever is installed last wins |
| Gulliver 0.8.1 / OptiFine 1.2.5-hd-c6 | Both contain Minecraft class acq, l, lr; whichever is installed last wins |
| Gulliver 0.8.1 / OptiFine 6 | Both contain Minecraft class acq, l, lr; whichever is installed last wins |
| Gulliver 0.8.1 / OptiFine unversioned | Both contain Minecraft class acq, l, lr; whichever is installed last wins |
| Gulliver 0.8.1 / Original Chests Mod unversioned | Both contain Minecraft class hb; whichever is installed last wins |
| Gulliver 0.8.1 / HarvestCraft fishing patch (pamfish) unversioned | Both contain Minecraft class act; whichever is installed last wins |
| Gulliver 0.8.1 / Player API render-1.4 | Both contain Minecraft class we; whichever is installed last wins |
| Gulliver 0.8.1 / Project guns 2331396 | Both contain Minecraft class nm; whichever is installed last wins |
| Gulliver 0.8.1 / RanaCraft 11 | Both contain Minecraft class we; whichever is installed last wins |
| Gulliver 0.8.1 / Render Player API 1.3 | Both contain Minecraft class we; whichever is installed last wins |
| Gulliver 0.8.1 / RepairMyItems 1.3 | Both contain Minecraft class ahg; whichever is installed last wins |
| Gulliver 0.8.1 / robotobloks' Realistic Sky Mod unversioned-1.2.5 | Both contain Minecraft class l; whichever is installed last wins |
| Gulliver 0.8.1 / SensibleEnchanting 4.9 | Both contain Minecraft class yl; whichever is installed last wins |
| Gulliver 0.8.1 / Showhealth unversioned | Both contain Minecraft class fe; whichever is installed last wins |
| Gulliver 0.8.1 / SimpleGuns 7.0 | Both contain Minecraft class lr; whichever is installed last wins |
| Gulliver 0.8.1 / SkinFixer unversioned | Both contain Minecraft class rv; whichever is installed last wins |
| Gulliver 0.8.1 / skinpatch unversioned | Both contain Minecraft class rv; whichever is installed last wins |
| Gulliver 0.8.1 / Skyrim Swords 0.0.1 | Both contain Minecraft class adg; whichever is installed last wins |
| Gulliver 0.8.1 / Smart Moving 9.5 | Both contain Minecraft class adl, ki, oe, rk; whichever is installed last wins |
| Gulliver 0.8.1 / Somnia v24 | Both contain Minecraft class pm; whichever is installed last wins |
| Gulliver 0.8.1 / Stepup unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| Gulliver 0.8.1 / Telescope v5.3 | Both contain Minecraft class lr; whichever is installed last wins |
| Gulliver 0.8.1 / TerraFirmaCraft b2-build48g | Both contain Minecraft class abs, ama; whichever is installed last wins |
| Gulliver 0.8.1 / ThrowableSlimeballs unversioned | Both contain Minecraft class acq, yr; whichever is installed last wins |
| Gulliver 0.8.1 / Tropicraft 3.0.5 | Both contain Minecraft class lr; whichever is installed last wins |
| Gulliver 0.8.1 / UseCount unversioned | Both contain Minecraft class tw; whichever is installed last wins |
| Gulliver 0.8.1 / Useful Storage 1.0 | Both contain Minecraft class bc; whichever is installed last wins |
| Gulliver 0.8.1 / UsefulCrafts 1.4 | Both contain Minecraft class qr; whichever is installed last wins |
| Gulliver 0.8.1 / UsefulPlus unversioned | Both contain Minecraft class pb, qy; whichever is installed last wins |
| Gulliver 0.8.1 / World Tweaks 1.2.5 | Both contain Minecraft class ki, yl; whichever is installed last wins |
| Gulliver 0.8.1 / World Tweaks 2 | Both contain Minecraft class ki, qr, rd, un, yl; whichever is installed last wins |
| Gulliver 0.8.1 / World Tweaks unversioned | Both contain Minecraft class qr, rd, un; whichever is installed last wins |
| Gulliver 0.8.1 / XXL Slimes unversioned | Both contain Minecraft class aja; whichever is installed last wins |
| Gulliver 0.8.1 / ZombieCraft unversioned | Both contain Minecraft class acq, cb, ed, tl, xg, yd, yr, yw; whichever is installed last wins |
| Gulliver 0.8.1 / Zombires unversioned | Both contain Minecraft class ax; whichever is installed last wins |
| HappyCampers 2.7 / HeadTrophy unversioned | Both default to block ID 159-161, 163 |
| HappyCampers 2.7 / Magma New 11 | Both default to block ID 160 |
| HappyCampers 2.7 / MinecraftExtra unversioned | Both default to block ID 160 |
| HappyCampers 2.7 / More Ores Mod 2267359 | Both default to block ID 161, 163 |
| HappyCampers 2.7 / MoreBlocksMod unversioned | Both default to block ID 159-161, 163 |
| HappyCampers 2.7 / Particleman 1.4 | Both default to block ID 160 |
| HappyCampers 2.7 / RunningPad unversioned | Both default to block ID 160 |
| HappyCampers 2.7 / Toomuchtnt 1.1 | Both default to block ID 159-161, 163 |
| HappyCampers 2.7 / Trampoline Mod 1.8-by | Both default to block ID 160-161 |
| HappyCampers 2.7 / YouAreHerobrine mod 1.3 | Both default to block ID 160-161 |
| HarderDays 2.6 / LOTR MOD unversioned | Both contain Minecraft class cb, yd; whichever is installed last wins |
| HarderDays 2.6 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class jg, so it goes in after Forge and may undo part of it |
| HarderDays 2.6 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class jg, so it goes in after Forge and may undo part of it |
| HarderDays 2.6 / Museraes Tweaks unversioned | Both contain Minecraft class jg, yd; whichever is installed last wins |
| HarderDays 2.6 / Mystcraft 0.9.1.02 | Both contain Minecraft class jg; whichever is installed last wins |
| HarderDays 2.6 / RanaCraft 11 | Both contain Minecraft class ajg; whichever is installed last wins |
| HarderDays 2.6 / XXL Slimes unversioned | Both contain Minecraft class aja; whichever is installed last wins |
| HarderDays 2.6 / ZombieCraft unversioned | Both contain Minecraft class ajg, cb, xr, yd; whichever is installed last wins |
| HarderDays 2.6 / Zombires unversioned | Both contain Minecraft class ajg; whichever is installed last wins |
| HCR Mod unversioned / NiceGUI Latest unversioned | Both contain Minecraft class uy; whichever is installed last wins |
| HeadTrophy unversioned / Lightsaber 0.4 | Both default to block ID 150 |
| HeadTrophy unversioned / Magma New 11 | Both default to block ID 160 |
| HeadTrophy unversioned / MinecraftExtra unversioned | Both default to block ID 160 |
| HeadTrophy unversioned / More Ores Mod 2267359 | Both default to block ID 161-166 |
| HeadTrophy unversioned / MoreBlocksMod unversioned | Both default to block ID 159-166 |
| HeadTrophy unversioned / Obsidian items unversioned | Both default to block ID 151 |
| HeadTrophy unversioned / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 165-166 |
| HeadTrophy unversioned / Particleman 1.4 | Both default to block ID 160 |
| HeadTrophy unversioned / Rainbow Items unversioned | Both default to block ID 151 |
| HeadTrophy unversioned / RanaCraft 11 | Both default to block ID 165 |
| HeadTrophy unversioned / RedPower 2 2.0p | Both default to block ID 150-152, 155 |
| HeadTrophy unversioned / RedPower 2 2.0pr5b2 | Both default to block ID 150-152, 155 |
| HeadTrophy unversioned / RedPower 2 r5b2 | Both default to block ID 150-152, 155 |
| HeadTrophy unversioned / RunningPad unversioned | Both default to block ID 160 |
| HeadTrophy unversioned / SeasonCraftory 0.8.5 | Both default to block ID 164 |
| HeadTrophy unversioned / SpringCoins 1.0.0 | Both default to block ID 155 |
| HeadTrophy unversioned / Toomuchtnt 1.1 | Both default to block ID 150-166 |
| HeadTrophy unversioned / Trampoline Mod 1.8-by | Both default to block ID 160-161 |
| HeadTrophy unversioned / YouAreHerobrine mod 1.3 | Both default to block ID 160-161 |
| HeadTrophy unversioned / Zombie Hunt 2.02 | Both default to block ID 150-154 |
| Hexxit Gear 1.0 / Thaumcraft 3.0.5e-mc1.5.2 | Both default to block ID 2400 |
| Highlands 2.1.7a / Magical Crops 3.2.0-beta-15a | Both default to block ID 717-752, 754 |
| Highlands 2.1.7a / Mariculture 1.2.2c | Both default to block ID 750-759, 762-766 |
| Highlands 2.1.7a / Mariculture 1.2.2f | Both default to block ID 750-759, 762-766 |
| Huge Trees are Huge 2.1 / World Tweaks 2 | Both contain Minecraft class zc; whichever is installed last wins |
| Huge Trees are Huge 2.1 / World Tweaks unversioned | Both contain Minecraft class zc; whichever is installed last wins |
| Huge Trees are Huge 2.1-mc1.2.5 / World Tweaks 1.2.5 | Both contain Minecraft class it; whichever is installed last wins |
| Huge Trees are Huge 2.1-mc1.2.5 / World Tweaks 2 | Both contain Minecraft class it; whichever is installed last wins |
| Human Mod unversioned / LOTR MOD unversioned | Both contain Minecraft class aao; whichever is installed last wins |
| Human Mod unversioned / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class aao, so it goes in after Forge and may undo part of it |
| Human Mod unversioned / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class aao, so it goes in after Forge and may undo part of it |
| Human Mod unversioned / Mo' Zombies 2.0.2 | Both contain Minecraft class aao; whichever is installed last wins |
| Human Mod unversioned / More Spawn Eggs unversioned | Both contain Minecraft class aao; whichever is installed last wins |
| Human Mod unversioned / Pigman Mod unversioned | Both contain Minecraft class aao; whichever is installed last wins |
| Human Mod unversioned / ThrowableSlimeballs unversioned | Both contain Minecraft class aao; whichever is installed last wins |
| Human Mod unversioned / UsefulCrafts 1.4 | Both contain Minecraft class aao; whichever is installed last wins |
| Human Villagers 1.5 / LOTR MOD unversioned | Both contain Minecraft class ed; whichever is installed last wins |
| Human Villagers 1.5 / ZombieCraft unversioned | Both contain Minecraft class ed; whichever is installed last wins |
| Hunger Tweaks unversioned / LOTR MOD unversioned | Both contain Minecraft class yw; whichever is installed last wins |
| Hunger Tweaks unversioned / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class yw, so it goes in after Forge and may undo part of it |
| Hunger Tweaks unversioned / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class yw, so it goes in after Forge and may undo part of it |
| Hunger Tweaks unversioned / Mo' Zombies 2.0.2 | Both contain Minecraft class yw; whichever is installed last wins |
| Hunger Tweaks unversioned / Museraes Tweaks unversioned | Both contain Minecraft class yw; whichever is installed last wins |
| Hunger Tweaks unversioned / ZombieCraft unversioned | Both contain Minecraft class yw; whichever is installed last wins |
| IceAge Dimension Mod 2.0-by / InfiCraft 1.2.5 | Both default to item ID 14834 |
| IceAge Dimension Mod 2.0-by / InfiTools 3.0 | Both default to item ID 14834 |
| IceAge Dimension Mod 2.0-by / Jammy Furniture Mod 3.6 | Both default to block ID 225, 227-241 |
| IceAge Dimension Mod 2.0-by / Jammy Furniture Mod 780 | Both default to block ID 225, 227-232, 240-241 |
| IceAge Dimension Mod 2.0-by / More Stairs and Hidden Lights unversioned | Both default to block ID 225, 227-232 |
| IceAge Dimension Mod 2.0-by / Pam's EarthCraft 1.6.5 | Both default to block ID 240-241 |
| IceAge Dimension Mod 2.0-by / TF2 Teleporter, Dispenser and Sentry 1.2.5a | Both default to block ID 240-241 |
| IceAge Dimension Mod 2.0-by / The Eternal Frost Mod 1.2 | Both default to block ID 225, 227-241 |
| IceAge Dimension Mod 2.0-by / Trinia unversioned | Both default to block ID 225 |
| IceAge Dimension Mod 2.0-by / Tropicraft 3.0.5 | Both default to block ID 225, 227-241 |
| ID Resolver patch for Forge 3.3.8.152 forge-3.3.8.152 / LOTR MOD unversioned | Both contain Minecraft class pb, yr; whichever is installed last wins |
| ID Resolver patch for Forge 3.3.8.152 forge-3.3.8.152 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class pb, yr, so it goes in after Forge and may undo part of it |
| ID Resolver patch for Forge 3.3.8.152 forge-3.3.8.152 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class pb, yr, so it goes in after Forge and may undo part of it |
| ID Resolver patch for Forge 3.3.8.152 forge-3.3.8.152 / Mo' Zombies 2.0.2 | Both contain Minecraft class yr; whichever is installed last wins |
| ID Resolver patch for Forge 3.3.8.152 forge-3.3.8.152 / MoreOres 2 | Both contain Minecraft class yr; whichever is installed last wins |
| ID Resolver patch for Forge 3.3.8.152 forge-3.3.8.152 / ThrowableSlimeballs unversioned | Both contain Minecraft class yr; whichever is installed last wins |
| ID Resolver patch for Forge 3.3.8.152 forge-3.3.8.152 / UsefulPlus unversioned | Both contain Minecraft class pb; whichever is installed last wins |
| ID Resolver patch for Forge 3.3.8.152 forge-3.3.8.152 / ZombieCraft unversioned | Both contain Minecraft class yr; whichever is installed last wins |
| Immibis Core 49.1.1 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 194 |
| Immibis Core 49.1.1 / Simpleores 2 | Both default to block ID 194 |
| Immibis Core 49.1.1 / The Eternal Frost Mod 1.2 | Both default to block ID 194 |
| Immibis Core 49.1.1-mc1.2.5 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 194 |
| Immibis Core 49.1.1-mc1.2.5 / Simpleores 2 | Both default to block ID 194 |
| Immibis Core 49.1.1-mc1.2.5 / The Eternal Frost Mod 1.2 | Both default to block ID 194 |
| Immibis Core 49.2.1 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 194 |
| Immibis Core 49.2.1 / Simpleores 2 | Both default to block ID 194 |
| Immibis Core 49.2.1 / The Eternal Frost Mod 1.2 | Both default to block ID 194 |
| Immibis Core 49.2.2 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 194 |
| Immibis Core 49.2.2 / Simpleores 2 | Both default to block ID 194 |
| Immibis Core 49.2.2 / The Eternal Frost Mod 1.2 | Both default to block ID 194 |
| ImprovedFirstPersonMod r3 / LOTR MOD unversioned | Both contain Minecraft class we, xg; whichever is installed last wins |
| ImprovedFirstPersonMod r3 / Melon Equipment Mod 1.0 | Both contain Minecraft class we; whichever is installed last wins |
| ImprovedFirstPersonMod r3 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class we, so it goes in after Forge and may undo part of it |
| ImprovedFirstPersonMod r3 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class we, so it goes in after Forge and may undo part of it |
| ImprovedFirstPersonMod r3 / Mo' Zombies 2.0.2 | Both contain Minecraft class lv; whichever is installed last wins |
| ImprovedFirstPersonMod r3 / OptiFine 1.2.5-hd-c6 | Both contain Minecraft class lv; whichever is installed last wins |
| ImprovedFirstPersonMod r3 / OptiFine 6 | Both contain Minecraft class lv; whichever is installed last wins |
| ImprovedFirstPersonMod r3 / OptiFine unversioned | Both contain Minecraft class lv; whichever is installed last wins |
| ImprovedFirstPersonMod r3 / Player API render-1.4 | Both contain Minecraft class we; whichever is installed last wins |
| ImprovedFirstPersonMod r3 / RanaCraft 11 | Both contain Minecraft class we; whichever is installed last wins |
| ImprovedFirstPersonMod r3 / Render Player API 1.3 | Both contain Minecraft class we; whichever is installed last wins |
| ImprovedFirstPersonMod r3 / ZombieCraft unversioned | Both contain Minecraft class xg; whichever is installed last wins |
| InfiBase 1.0.9 / InfiCraft 1.2.5 | Both default to block ID 252-253 |
| InfiBase 1.0.9 / InfiCraft 1.2.5 | Both default to item ID 13881-13888, 13890-13893, 13895-13907, 13917-13943, 13945-13953, 14000 |
| InfiBase 1.0.9 / InfiTools 3.0 | Both default to block ID 252-253 |
| InfiBase 1.0.9 / InfiTools 3.0 | Both default to item ID 13881-13888, 13890-13893, 13895-13907, 13917-13943, 13945-13953, 14000 |
| InfiBase 1.0.9 / Jammy Furniture Mod 3.6 | Both default to block ID 252-253 |
| InfiBase 1.0.9 / MineChem 1 | Both default to block ID 253 |
| InfiBase 1.0.9 / MineChem 1.6 | Both default to block ID 253 |
| InfiBase 1.0.9 / Solar Apocalypse 3.5 | Both default to block ID 252-253 |
| InfiBase 1.0.9 / Trinia unversioned | Both default to block ID 252-253 |
| InfiBlocks 0.7.13 / InfiCraft 1.2.5 | Both default to block ID 3271-3288, 3291-3297 |
| InfiBlocks 0.7.13 / InfiCraft 1.2.5 | Both default to item ID 12101-12102 |
| InfiCraft 1.2.5 / InfiTools 3.0 | Both default to block ID 252-253 |
| InfiCraft 1.2.5 / InfiTools 3.0 | Both default to item ID 13881-13888, 13890-13893, 13895-13907, 13917-13943, 13945-13954, 13959, 13964, 13970, 13975, 13979, 13984, 13986, 13992-13993, 14000-14001, 14008, 14017, 14026, 14048, 14068, 14078, 14086, 14095, 14100, 14112, 14125, 14134, 14140, 14148, 14154, 14161, 14171, 14179, 14187, 14196, 14214, 14234, 14252, 14270, 14288, 14301, 14308, 14317, 14326, 14348, 14368, 14378, 14386, 14395, 14400, 14412, 14425, 14434, 14440, 14448, 14454, 14461, 14471, 14479, 14487, 14496, 14514, 14534, 14552, 14570, 14588, 14601, 14608, 14617, 14626, 14648, 14668, 14678, 14686, 14695, 14700, 14712, 14725, 14734, 14740, 14748, 14754, 14761, 14771, 14779, 14787, 14796, 14814, 14834, 14852, 14870, 14888, 14901, 14908, 14917, 14926, 14948, 14968, 14978, 14986, 14995, 15000, 15012, 15025, 15034, 15040, 15048, 15054, 15061, 15071, 15079, 15087, 15096, 15114, 15134, 15152, 15170, 15188, 15201, 15208, 15217, 15226, 15248, 15268, 15278, 15286, 15295, 15300, 15312, 15325, 15334, 15340, 15348, 15354, 15361, 15371, 15379, 15387, 15396, 15414, 15434, 15452, 15470, 15488, 19501, 19508, 19517, 19526, 19548, 19568, 19578, 19586, 19595, 19600, 19612, 19625, 19634, 19640, 19648, 19654, 19661, 19671, 19679, 19687, 19696, 19714, 19734, 19752, 19770, 19788, 19801, 19808, 19817, 19826, 19848, 19868, 19878, 19886, 19895, 19900, 19912, 19925, 19934, 19940, 19948, 19954, 19961, 19971, 19979, 19987, 19996, 20014, 20034, 20052, 20070, 20088, 20101, 20108, 20117, 20126, 20148, 20168, 20178, 20186, 20195, 20200, 20212, 20225, 20234, 20240, 20248, 20254, 20261, 20271, 20279, 20287, 20296, 20314, 20334, 20352, 20370, 20388, 20401, 20408, 20417, 20426, 20448, 20468, 20478, 20486, 20495, 20500, 20512, 20525, 20534, 20540, 20548, 20554, 20561, 20571, 20579, 20587, 20596, 20614, 20634, 20652, 20670, 20688, 20701, 20708, 20717, 20726, 20748, 20768, 20778, 20786, 20795, 20800, 20812, 20825, 20834, 20840, 20848, 20854, 20861, 20871, 20879, 20887, 20896, 20914, 20934, 20952, 20970, 20988, 21001, 21008, 21017, 21026, 21048, 21068, 21078, 21086, 21095, 21100, 21112, 21125, 21134, 21140, 21148, 21154, 21161, 21171, 21179, 21187, 21196, 21214, 21234, 21252, 21270, 21288, 21301, 21308, 21317, 21326, 21348, 21368, 21378, 21386, 21395, 21400, 21412, 21425, 21434, 21440, 21448, 21454, 21461, 21471, 21479, 21487, 21496, 21514, 21534, 21552, 21570, 21588, 21601, 21608, 21617, 21626, 21648, 21668, 21678, 21686, 21695, 21700, 21712, 21725, 21734, 21740, 21748, 21754, 21761, 21771, 21779, 21787, 21796, 21814, 21834, 21852, 21870, 21888, 21901, 21908, 21917, 21926, 21948, 21968, 21978, 21986, 21995, 22000, 22012, 22025, 22034, 22040, 22048, 22054, 22061, 22071, 22079, 22087, 22096, 22114, 22134, 22152, 22170, 22188 |
| InfiCraft 1.2.5 / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 1000 |
| InfiCraft 1.2.5 / Jammy Furniture Mod 3.6 | Both default to block ID 252-253 |
| InfiCraft 1.2.5 / MineChem 1 | Both default to block ID 253 |
| InfiCraft 1.2.5 / MineChem 1.6 | Both default to block ID 253 |
| InfiCraft 1.2.5 / MineFactory Reloaded 1.5.3 | Both default to block ID 130 |
| InfiCraft 1.2.5 / MineFactory Reloaded 1.5.3-mc1.2.5 | Both default to block ID 130 |
| InfiCraft 1.2.5 / Risugami's ModLoader unversioned | Both default to block ID 1000 |
| InfiCraft 1.2.5 / ModLoaderMP 1 | Both default to block ID 1000 |
| InfiCraft 1.2.5 / ModLoaderMP unversioned | Both default to block ID 1000 |
| InfiCraft 1.2.5 / More Sweets unversioned | Both default to block ID 1000 |
| InfiCraft 1.2.5 / ObsidianHilt unversioned | Both default to item ID 14588 |
| InfiCraft 1.2.5 / Ore Processing Prototype 1.0.6 | Both default to block ID 130 |
| InfiCraft 1.2.5 / Ore Processing Prototype 1.0.6 | Both default to item ID 7341-7346 |
| InfiCraft 1.2.5 / Real Life unversioned | Both default to block ID 130 |
| InfiCraft 1.2.5 / SDKs Mods 1 | Both default to block ID 130 |
| InfiCraft 1.2.5 / SecretRoomsMod 4.0 | Both default to block ID 130 |
| InfiCraft 1.2.5 / SecretRoomsMod 4.0.2 | Both default to block ID 130 |
| InfiCraft 1.2.5 / ServerSportsMod 0.7 | Both default to block ID 130 |
| InfiCraft 1.2.5 / Solar Apocalypse 3.5 | Both default to block ID 252-253 |
| InfiCraft 1.2.5 / Trinia unversioned | Both default to block ID 252-253 |
| InfiCraft 1.2.5 / Tropicraft 3.0.5 | Both default to item ID 14514, 14552, 15268, 15286 |
| InfiCraft 1.2.5 / The Twilight Forest 1.10.1 | Both default to block ID 130 |
| InfiCraft 1.2.5 / The Twilight Forest 1.8.0 | Both default to block ID 130 |
| InfiCraft 1.2.5 / The Twilight Forest 1.9.0 | Both default to block ID 130 |
| Infinite Map Visualizer unversioned / LOTR MOD unversioned | Both contain Minecraft class net/minecraft/client/Minecraft; whichever is installed last wins |
| Infinite Map Visualizer unversioned / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class net/minecraft/client/Minecraft, so it goes in after Forge and may undo part of it |
| Infinite Map Visualizer unversioned / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class net/minecraft/client/Minecraft, so it goes in after Forge and may undo part of it |
| Infinite Map Visualizer unversioned / MoreCreative 2.5 | Both contain Minecraft class net/minecraft/client/Minecraft; whichever is installed last wins |
| Infinite Map Visualizer unversioned / Smart Moving 9.5 | Both contain Minecraft class net/minecraft/client/Minecraft; whichever is installed last wins |
| InfiTools 3.0 / Jammy Furniture Mod 3.6 | Both default to block ID 252-253 |
| InfiTools 3.0 / MineChem 1 | Both default to block ID 253 |
| InfiTools 3.0 / MineChem 1.6 | Both default to block ID 253 |
| InfiTools 3.0 / ObsidianHilt unversioned | Both default to item ID 14588 |
| InfiTools 3.0 / Solar Apocalypse 3.5 | Both default to block ID 252-253 |
| InfiTools 3.0 / Trinia unversioned | Both default to block ID 252-253 |
| InfiTools 3.0 / Tropicraft 3.0.5 | Both default to item ID 14514, 14552, 15268, 15286 |
| InfusementCraft unversioned / InstantMassiveStructuresMod 1.1.4 | Both default to block ID 180-185 |
| InfusementCraft unversioned / Iron Chests 3.3.1.21 | Both default to block ID 181 |
| InfusementCraft unversioned / Iron Chests 3.3.1.22 | Both default to block ID 181 |
| InfusementCraft unversioned / Iron Chests 3.4.2.28 | Both default to block ID 181 |
| InfusementCraft unversioned / Iron Chests 3.4.2.28-mc1.2.5 | Both default to block ID 181 |
| InfusementCraft unversioned / Iron Chests 3.7.2.39 | Both default to block ID 181 |
| InfusementCraft unversioned / Iron Chests 3.8.0.40 | Both default to block ID 181 |
| InfusementCraft unversioned / Iron Chests 3.8.0.40-mc1.2.5 | Both default to block ID 181 |
| InfusementCraft unversioned / Millénaire 2.5.1 | Both default to block ID 180-185 |
| InfusementCraft unversioned / Millénaire 2.5.2 | Both default to block ID 180-185 |
| InfusementCraft unversioned / Millénaire 2.5.3 | Both default to block ID 180-185 |
| InfusementCraft unversioned / Millénaire 2.5.4 | Both default to block ID 180-185 |
| InfusementCraft unversioned / Millénaire 2.5.5 | Both default to block ID 180-185 |
| InfusementCraft unversioned / Millénaire 2.5.7 | Both default to block ID 180-185 |
| InfusementCraft unversioned / Millénaire 2.5.8 | Both default to block ID 180-185 |
| InfusementCraft unversioned / Millénaire 2.5.9 | Both default to block ID 180-185 |
| InfusementCraft unversioned / Millénaire 2.6 | Both default to block ID 180-185 |
| InfusementCraft unversioned / Millénaire 2.6.1 | Both default to block ID 180-185 |
| InfusementCraft unversioned / Millénaire 2.7 | Both default to block ID 180-185 |
| InfusementCraft unversioned / Millénaire 2.7.1 | Both default to block ID 180-185 |
| InfusementCraft unversioned / Millénaire 2.7.2 | Both default to block ID 180-185 |
| InfusementCraft unversioned / Millénaire 2.7.3 | Both default to block ID 180-185 |
| InfusementCraft unversioned / Millénaire 2.7.4 | Both default to block ID 180-185 |
| InfusementCraft unversioned / Millénaire 2.7.5 | Both default to block ID 180-185 |
| InfusementCraft unversioned / Millénaire 2.7.6 | Both default to block ID 180-185 |
| InfusementCraft unversioned / Millénaire 2.7.7 | Both default to block ID 180-185 |
| InfusementCraft unversioned / Millénaire 2.7.8 | Both default to block ID 180-185 |
| InfusementCraft unversioned / MineChem 1 | Both default to item ID 3256-3260 |
| InfusementCraft unversioned / MineChem 1.6 | Both default to item ID 3256-3260 |
| InfusementCraft unversioned / MinecraftExtra unversioned | Both default to item ID 3257 |
| InfusementCraft unversioned / PlantOres Mod 1.7 | Both default to block ID 180-185 |
| InfusementCraft unversioned / Pokemobs 0.3.1 | Both default to item ID 3258-3260 |
| InfusementCraft unversioned / Pokemobs 0.3.2 | Both default to item ID 3258-3260 |
| InfusementCraft unversioned / Pokemobs 0.6 | Both default to item ID 3256-3258, 3261-3263 |
| InfusementCraft unversioned / Pokemobs 5 | Both default to item ID 3258, 3261-3263 |
| InfusementCraft unversioned / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| InfusementCraft unversioned / Shelf r1 | Both default to block ID 180 |
| InfusementCraft unversioned / Shelf r2 | Both default to block ID 180 |
| InfusementCraft unversioned / Simpleores 2 | Both default to block ID 180-184 |
| InfusementCraft unversioned / Spooncraft Mod 1.0 | Both default to block ID 180 |
| InfusementCraft unversioned / The Eternal Frost Mod 1.2 | Both default to block ID 180-185 |
| InfusementCraft unversioned / The Spider Queen 5.4 | Both default to block ID 180-185 |
| InfusementCraft unversioned / TrapCraft 1.03 | Both default to block ID 184-185 |
| InfusementCraft unversioned / Triassicraft 6 | Both default to item ID 3256-3260 |
| InfusementCraft unversioned / Undead 0.4 | Both default to block ID 180 |
| InfusementCraft unversioned / Undead 0.5 | Both default to block ID 180, 182 |
| InfusementCraft unversioned / Undead 04 | Both default to block ID 180 |
| InfusementCraft unversioned / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| InfusementCraft unversioned / UsefulCrafts 1.4 | Both default to block ID 185 |
| InfusementCraft unversioned / Weaponizer rv4.1 | Both default to block ID 180-185 |
| Insta House 1.0 / More Blocks 1.0.0 | Both default to block ID 126-128 |
| Insta House 1.0 / More Ores Mod 2267359 | Both default to item ID 5256 |
| Insta House 1.0 / MoreThenEnough 0.5 | Both default to block ID 127 |
| Insta House 1.0 / Newbie Items 4.0 | Both default to item ID 5256 |
| Insta House 1.0 / Project guns 2331396 | Both default to item ID 5256 |
| Insta House 1.0 / Real Life unversioned | Both default to block ID 126-128 |
| Insta House 1.0 / SecretRoomsMod 4.0 | Both default to block ID 126-128 |
| Insta House 1.0 / SecretRoomsMod 4.0.2 | Both default to block ID 126-128 |
| Insta House 1.0 / SimpleGuns 7.0 | Both default to item ID 5256 |
| Insta House 1.0 / Skyhouse 1.0 | Both default to block ID 126-128 |
| Insta House 1.0 / Wands Mod unversioned | Both default to item ID 5256 |
| InstantMassiveStructuresMod 1.1.4 / Iron Chests 3.3.1.21 | Both default to block ID 181 |
| InstantMassiveStructuresMod 1.1.4 / Iron Chests 3.3.1.22 | Both default to block ID 181 |
| InstantMassiveStructuresMod 1.1.4 / Iron Chests 3.4.2.28 | Both default to block ID 181 |
| InstantMassiveStructuresMod 1.1.4 / Iron Chests 3.4.2.28-mc1.2.5 | Both default to block ID 181 |
| InstantMassiveStructuresMod 1.1.4 / Iron Chests 3.7.2.39 | Both default to block ID 181 |
| InstantMassiveStructuresMod 1.1.4 / Iron Chests 3.8.0.40 | Both default to block ID 181 |
| InstantMassiveStructuresMod 1.1.4 / Iron Chests 3.8.0.40-mc1.2.5 | Both default to block ID 181 |
| InstantMassiveStructuresMod 1.1.4 / Jammy Furniture Mod 3.6 | Both default to block ID 200-203 |
| InstantMassiveStructuresMod 1.1.4 / Jammy Furniture Mod 780 | Both default to block ID 200-203 |
| InstantMassiveStructuresMod 1.1.4 / Lego Mod 1 | Both default to block ID 200 |
| InstantMassiveStructuresMod 1.1.4 / Logistics Pipes 0.4.5.67 | Both default to block ID 201 |
| InstantMassiveStructuresMod 1.1.4 / Logistics Pipes 0.5.0.101 | Both default to block ID 201 |
| InstantMassiveStructuresMod 1.1.4 / Logistics Pipes 0.5.0.8 | Both default to block ID 201 |
| InstantMassiveStructuresMod 1.1.4 / Lost Miner 1.0.2 | Both default to block ID 170, 178 |
| InstantMassiveStructuresMod 1.1.4 / MiddleAgesMod 1.2.2 | Both default to block ID 201-203 |
| InstantMassiveStructuresMod 1.1.4 / Millénaire 2.5.1 | Both default to block ID 180-186 |
| InstantMassiveStructuresMod 1.1.4 / Millénaire 2.5.2 | Both default to block ID 180-186 |
| InstantMassiveStructuresMod 1.1.4 / Millénaire 2.5.3 | Both default to block ID 180-186 |
| InstantMassiveStructuresMod 1.1.4 / Millénaire 2.5.4 | Both default to block ID 180-186 |
| InstantMassiveStructuresMod 1.1.4 / Millénaire 2.5.5 | Both default to block ID 180-186 |
| InstantMassiveStructuresMod 1.1.4 / Millénaire 2.5.7 | Both default to block ID 180-186 |
| InstantMassiveStructuresMod 1.1.4 / Millénaire 2.5.8 | Both default to block ID 180-186 |
| InstantMassiveStructuresMod 1.1.4 / Millénaire 2.5.9 | Both default to block ID 180-186 |
| InstantMassiveStructuresMod 1.1.4 / Millénaire 2.6 | Both default to block ID 180-186 |
| InstantMassiveStructuresMod 1.1.4 / Millénaire 2.6.1 | Both default to block ID 180-186 |
| InstantMassiveStructuresMod 1.1.4 / Millénaire 2.7 | Both default to block ID 180-186 |
| InstantMassiveStructuresMod 1.1.4 / Millénaire 2.7.1 | Both default to block ID 180-186 |
| InstantMassiveStructuresMod 1.1.4 / Millénaire 2.7.2 | Both default to block ID 180-186 |
| InstantMassiveStructuresMod 1.1.4 / Millénaire 2.7.3 | Both default to block ID 180-186 |
| InstantMassiveStructuresMod 1.1.4 / Millénaire 2.7.4 | Both default to block ID 180-186 |
| InstantMassiveStructuresMod 1.1.4 / Millénaire 2.7.5 | Both default to block ID 180-186 |
| InstantMassiveStructuresMod 1.1.4 / Millénaire 2.7.6 | Both default to block ID 180-186 |
| InstantMassiveStructuresMod 1.1.4 / Millénaire 2.7.7 | Both default to block ID 180-186 |
| InstantMassiveStructuresMod 1.1.4 / Millénaire 2.7.8 | Both default to block ID 180-186 |
| InstantMassiveStructuresMod 1.1.4 / MoCobblestone 0.1 | Both default to block ID 200-202 |
| InstantMassiveStructuresMod 1.1.4 / Risugami's ModLoader unversioned | Both default to block ID 1000 |
| InstantMassiveStructuresMod 1.1.4 / ModLoaderMP 1 | Both default to block ID 1000 |
| InstantMassiveStructuresMod 1.1.4 / ModLoaderMP unversioned | Both default to block ID 1000 |
| InstantMassiveStructuresMod 1.1.4 / MoMobsOres unversioned | Both default to block ID 200-203 |
| InstantMassiveStructuresMod 1.1.4 / More Sweets unversioned | Both default to block ID 1000 |
| InstantMassiveStructuresMod 1.1.4 / MoreOres 2 | Both default to block ID 200-203 |
| InstantMassiveStructuresMod 1.1.4 / MoreThenEnough 0.5 | Both default to block ID 200 |
| InstantMassiveStructuresMod 1.1.4 / Ore Creepers 1.0.1 | Both default to block ID 200-203 |
| InstantMassiveStructuresMod 1.1.4 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 170, 189-191 |
| InstantMassiveStructuresMod 1.1.4 / Peacefulrecipes 1.4 | Both default to block ID 176 |
| InstantMassiveStructuresMod 1.1.4 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| InstantMassiveStructuresMod 1.1.4 / Pokemobs 0.6 | Both default to block ID 201-202 |
| InstantMassiveStructuresMod 1.1.4 / Pokemobs 5 | Both default to block ID 200-202 |
| InstantMassiveStructuresMod 1.1.4 / Power Converters 1.3.4 | Both default to block ID 190 |
| InstantMassiveStructuresMod 1.1.4 / Power Converters 1.3.4-mc1.2.5 | Both default to block ID 190 |
| InstantMassiveStructuresMod 1.1.4 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| InstantMassiveStructuresMod 1.1.4 / Railcraft 5.3.3 | Both default to block ID 202 |
| InstantMassiveStructuresMod 1.1.4 / Railcraft 5.4.7 | Both default to block ID 202 |
| InstantMassiveStructuresMod 1.1.4 / Railcraft 5.4.7b | Both default to block ID 202 |
| InstantMassiveStructuresMod 1.1.4 / Railcraft 6.0.0pre25 | Both default to block ID 202 |
| InstantMassiveStructuresMod 1.1.4 / Ramsbeckite 1.0 | Both default to block ID 190-192 |
| InstantMassiveStructuresMod 1.1.4 / RingMod 2.0 | Both default to block ID 200 |
| InstantMassiveStructuresMod 1.1.4 / Seeds 1.1 | Both default to block ID 200-202 |
| InstantMassiveStructuresMod 1.1.4 / Shelf r1 | Both default to block ID 180 |
| InstantMassiveStructuresMod 1.1.4 / Shelf r2 | Both default to block ID 180 |
| InstantMassiveStructuresMod 1.1.4 / SimpleGuns 7.0 | Both default to block ID 200-203 |
| InstantMassiveStructuresMod 1.1.4 / Simpleores 2 | Both default to block ID 180-184, 190-194 |
| InstantMassiveStructuresMod 1.1.4 / Special Cakes unversioned | Both default to block ID 200-202 |
| InstantMassiveStructuresMod 1.1.4 / Spooncraft Mod 1.0 | Both default to block ID 179-180 |
| InstantMassiveStructuresMod 1.1.4 / Steve's Carts 1.4.4 | Both default to block ID 170-174 |
| InstantMassiveStructuresMod 1.1.4 / Steve's Carts 1.5.0 | Both default to block ID 170-174 |
| InstantMassiveStructuresMod 1.1.4 / Steve's Carts 1.5.1 | Both default to block ID 170-174 |
| InstantMassiveStructuresMod 1.1.4 / The Eternal Frost Mod 1.2 | Both default to block ID 178-203 |
| InstantMassiveStructuresMod 1.1.4 / The Spider Queen 5.4 | Both default to block ID 173-176, 178-186, 189 |
| InstantMassiveStructuresMod 1.1.4 / Thirstmod 0.6.3 | Both default to block ID 195-197 |
| InstantMassiveStructuresMod 1.1.4 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-203 |
| InstantMassiveStructuresMod 1.1.4 / Transformers 1.3 | Both default to block ID 200-201 |
| InstantMassiveStructuresMod 1.1.4 / TrapCraft 1.03 | Both default to block ID 184-191 |
| InstantMassiveStructuresMod 1.1.4 / UgoCraft unversioned | Both default to block ID 170-171, 175 |
| InstantMassiveStructuresMod 1.1.4 / Undead 0.4 | Both default to block ID 175-177, 179-180 |
| InstantMassiveStructuresMod 1.1.4 / Undead 0.5 | Both default to block ID 175-176, 179-180, 182 |
| InstantMassiveStructuresMod 1.1.4 / Undead 02 | Both default to block ID 175 |
| InstantMassiveStructuresMod 1.1.4 / Undead 03 | Both default to block ID 175-177, 179 |
| InstantMassiveStructuresMod 1.1.4 / Undead 04 | Both default to block ID 175-177, 179-180 |
| InstantMassiveStructuresMod 1.1.4 / UndeadPlus 0.6 | Both default to block ID 175-176, 179-180, 182-184 |
| InstantMassiveStructuresMod 1.1.4 / Useful Storage 1.0 | Both default to block ID 170 |
| InstantMassiveStructuresMod 1.1.4 / UsefulChest 1.3.8 | Both default to block ID 201 |
| InstantMassiveStructuresMod 1.1.4 / UsefulCrafts 1.4 | Both default to block ID 185 |
| InstantMassiveStructuresMod 1.1.4 / Weaponizer rv4.1 | Both default to block ID 180-191 |
| InstantMassiveStructuresMod 1.1.4 / Wildcaves 3.0 | Both default to block ID 200 |
| InstantMassiveStructuresMod 1.1.4 / Xtra Food 1.0.5 | Both default to block ID 200-203 |
| InstantMassiveStructuresMod 1.1.4 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| Invasion Mod 0.9.4 / Lightsaber 0.4 | Both default to entity ID 110-111 |
| Iron Chests 3.3.1.21 / Millénaire 2.5.1 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / Millénaire 2.5.2 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / Millénaire 2.5.3 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / Millénaire 2.5.4 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / Millénaire 2.5.5 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / Millénaire 2.5.7 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / Millénaire 2.5.8 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / Millénaire 2.5.9 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / Millénaire 2.6 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / Millénaire 2.6.1 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / Millénaire 2.7 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / Millénaire 2.7.1 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / Millénaire 2.7.2 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / Millénaire 2.7.3 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / Millénaire 2.7.4 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / Millénaire 2.7.5 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / Millénaire 2.7.6 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / Millénaire 2.7.7 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / Millénaire 2.7.8 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / PlantOres Mod 1.7 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / Quidcraft 1.2.5-q | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / Simpleores 2 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / The Eternal Frost Mod 1.2 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / The Spider Queen 5.4 | Both default to block ID 181 |
| Iron Chests 3.3.1.21 / Weaponizer rv4.1 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / Millénaire 2.5.1 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / Millénaire 2.5.2 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / Millénaire 2.5.3 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / Millénaire 2.5.4 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / Millénaire 2.5.5 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / Millénaire 2.5.7 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / Millénaire 2.5.8 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / Millénaire 2.5.9 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / Millénaire 2.6 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / Millénaire 2.6.1 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / Millénaire 2.7 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / Millénaire 2.7.1 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / Millénaire 2.7.2 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / Millénaire 2.7.3 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / Millénaire 2.7.4 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / Millénaire 2.7.5 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / Millénaire 2.7.6 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / Millénaire 2.7.7 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / Millénaire 2.7.8 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / PlantOres Mod 1.7 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / Quidcraft 1.2.5-q | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / Simpleores 2 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / The Eternal Frost Mod 1.2 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / The Spider Queen 5.4 | Both default to block ID 181 |
| Iron Chests 3.3.1.22 / Weaponizer rv4.1 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / Millénaire 2.5.1 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / Millénaire 2.5.2 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / Millénaire 2.5.3 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / Millénaire 2.5.4 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / Millénaire 2.5.5 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / Millénaire 2.5.7 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / Millénaire 2.5.8 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / Millénaire 2.5.9 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / Millénaire 2.6 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / Millénaire 2.6.1 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / Millénaire 2.7 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / Millénaire 2.7.1 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / Millénaire 2.7.2 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / Millénaire 2.7.3 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / Millénaire 2.7.4 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / Millénaire 2.7.5 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / Millénaire 2.7.6 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / Millénaire 2.7.7 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / Millénaire 2.7.8 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / PlantOres Mod 1.7 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / Quidcraft 1.2.5-q | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / Simpleores 2 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / The Eternal Frost Mod 1.2 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / The Spider Queen 5.4 | Both default to block ID 181 |
| Iron Chests 3.4.2.28 / Weaponizer rv4.1 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / Millénaire 2.5.1 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / Millénaire 2.5.2 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / Millénaire 2.5.3 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / Millénaire 2.5.4 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / Millénaire 2.5.5 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / Millénaire 2.5.7 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / Millénaire 2.5.8 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / Millénaire 2.5.9 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / Millénaire 2.6 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / Millénaire 2.6.1 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / Millénaire 2.7 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / Millénaire 2.7.1 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / Millénaire 2.7.2 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / Millénaire 2.7.3 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / Millénaire 2.7.4 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / Millénaire 2.7.5 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / Millénaire 2.7.6 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / Millénaire 2.7.7 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / Millénaire 2.7.8 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / PlantOres Mod 1.7 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / Quidcraft 1.2.5-q | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / Simpleores 2 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / The Eternal Frost Mod 1.2 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / The Spider Queen 5.4 | Both default to block ID 181 |
| Iron Chests 3.4.2.28-mc1.2.5 / Weaponizer rv4.1 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / Millénaire 2.5.1 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / Millénaire 2.5.2 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / Millénaire 2.5.3 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / Millénaire 2.5.4 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / Millénaire 2.5.5 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / Millénaire 2.5.7 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / Millénaire 2.5.8 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / Millénaire 2.5.9 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / Millénaire 2.6 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / Millénaire 2.6.1 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / Millénaire 2.7 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / Millénaire 2.7.1 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / Millénaire 2.7.2 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / Millénaire 2.7.3 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / Millénaire 2.7.4 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / Millénaire 2.7.5 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / Millénaire 2.7.6 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / Millénaire 2.7.7 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / Millénaire 2.7.8 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / PlantOres Mod 1.7 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / Quidcraft 1.2.5-q | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / Simpleores 2 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / The Eternal Frost Mod 1.2 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / The Spider Queen 5.4 | Both default to block ID 181 |
| Iron Chests 3.7.2.39 / Weaponizer rv4.1 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / Millénaire 2.5.1 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / Millénaire 2.5.2 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / Millénaire 2.5.3 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / Millénaire 2.5.4 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / Millénaire 2.5.5 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / Millénaire 2.5.7 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / Millénaire 2.5.8 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / Millénaire 2.5.9 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / Millénaire 2.6 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / Millénaire 2.6.1 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / Millénaire 2.7 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / Millénaire 2.7.1 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / Millénaire 2.7.2 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / Millénaire 2.7.3 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / Millénaire 2.7.4 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / Millénaire 2.7.5 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / Millénaire 2.7.6 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / Millénaire 2.7.7 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / Millénaire 2.7.8 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / PlantOres Mod 1.7 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / Quidcraft 1.2.5-q | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / Simpleores 2 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / The Eternal Frost Mod 1.2 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / The Spider Queen 5.4 | Both default to block ID 181 |
| Iron Chests 3.8.0.40 / Weaponizer rv4.1 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / Millénaire 2.5.1 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / Millénaire 2.5.2 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / Millénaire 2.5.3 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / Millénaire 2.5.4 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / Millénaire 2.5.5 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / Millénaire 2.5.7 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / Millénaire 2.5.8 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / Millénaire 2.5.9 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / Millénaire 2.6 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / Millénaire 2.6.1 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / Millénaire 2.7 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / Millénaire 2.7.1 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / Millénaire 2.7.2 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / Millénaire 2.7.3 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / Millénaire 2.7.4 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / Millénaire 2.7.5 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / Millénaire 2.7.6 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / Millénaire 2.7.7 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / Millénaire 2.7.8 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / PlantOres Mod 1.7 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / Quidcraft 1.2.5-q | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / Simpleores 2 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / The Eternal Frost Mod 1.2 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / The Spider Queen 5.4 | Both default to block ID 181 |
| Iron Chests 3.8.0.40-mc1.2.5 / Weaponizer rv4.1 | Both default to block ID 181 |
| Italian Food 2.1.2 / Jammy Furniture Mod 3.6 | Both default to block ID 217-224 |
| Italian Food 2.1.2 / Jammy Furniture Mod 780 | Both default to block ID 217-224 |
| Italian Food 2.1.2 / More Pistons 0.9.6 | Both default to block ID 217-218 |
| Italian Food 2.1.2 / More Pistons 0.9.9 | Both default to block ID 217-218 |
| Italian Food 2.1.2 / More Pistons 1.0 | Both default to block ID 217-220 |
| Italian Food 2.1.2 / More Pistons 1.0-mc1.2.5 | Both default to block ID 217-220 |
| Italian Food 2.1.2 / More Stairs and Hidden Lights unversioned | Both default to block ID 217-224 |
| Italian Food 2.1.2 / ObsidianIngots 3.1.5 | Both default to block ID 219 |
| Italian Food 2.1.2 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 217 |
| Italian Food 2.1.2 / The Eternal Frost Mod 1.2 | Both default to block ID 217-219, 221-224 |
| Italian Food 2.1.2 / Tropicraft 3.0.5 | Both default to block ID 217-219, 221-224 |
| Jammy Furniture Mod 3.6 / Lego Mod 1 | Both default to block ID 200 |
| Jammy Furniture Mod 3.6 / LightMod 1.0 | Both default to block ID 210-216 |
| Jammy Furniture Mod 3.6 / Logistics Pipes 0.4.5.67 | Both default to block ID 201 |
| Jammy Furniture Mod 3.6 / Logistics Pipes 0.5.0.101 | Both default to block ID 201 |
| Jammy Furniture Mod 3.6 / Logistics Pipes 0.5.0.8 | Both default to block ID 201 |
| Jammy Furniture Mod 3.6 / MiddleAgesMod 1.2.2 | Both default to block ID 201-212 |
| Jammy Furniture Mod 3.6 / MineChem 1 | Both default to block ID 253 |
| Jammy Furniture Mod 3.6 / MineChem 1.6 | Both default to block ID 253 |
| Jammy Furniture Mod 3.6 / MoCobblestone 0.1 | Both default to block ID 200-202 |
| Jammy Furniture Mod 3.6 / MoMobsOres unversioned | Both default to block ID 200-206 |
| Jammy Furniture Mod 3.6 / More Pistons 0.9.6 | Both default to block ID 210-218 |
| Jammy Furniture Mod 3.6 / More Pistons 0.9.9 | Both default to block ID 210-218 |
| Jammy Furniture Mod 3.6 / More Pistons 1.0 | Both default to block ID 210-220 |
| Jammy Furniture Mod 3.6 / More Pistons 1.0-mc1.2.5 | Both default to block ID 210-220 |
| Jammy Furniture Mod 3.6 / More Stairs and Hidden Lights unversioned | Both default to block ID 217-232 |
| Jammy Furniture Mod 3.6 / MoreOres 2 | Both default to block ID 200-209 |
| Jammy Furniture Mod 3.6 / MoreThenEnough 0.5 | Both default to block ID 200, 205-206 |
| Jammy Furniture Mod 3.6 / Null Blocks 1.0-alpha | Both default to block ID 245-246 |
| Jammy Furniture Mod 3.6 / ObsidianIngots 3.1.5 | Both default to block ID 211-213, 219 |
| Jammy Furniture Mod 3.6 / Ore Creepers 1.0.1 | Both default to block ID 200-205 |
| Jammy Furniture Mod 3.6 / Pam's EarthCraft 1.6.5 | Both default to block ID 206-212, 240-241 |
| Jammy Furniture Mod 3.6 / Pam's EarthCraft 1.6.5 | Both default to item ID 6000-6005 |
| Jammy Furniture Mod 3.6 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 215-217 |
| Jammy Furniture Mod 3.6 / Pokemobs 0.6 | Both default to block ID 201-202 |
| Jammy Furniture Mod 3.6 / Pokemobs 5 | Both default to block ID 200-202 |
| Jammy Furniture Mod 3.6 / Quicksand Mod 2.0 | Both default to block ID 250 |
| Jammy Furniture Mod 3.6 / Railcraft 5.3.3 | Both default to block ID 202, 204-205, 207-209 |
| Jammy Furniture Mod 3.6 / Railcraft 5.4.7 | Both default to block ID 202, 204-205, 207-209 |
| Jammy Furniture Mod 3.6 / Railcraft 5.4.7b | Both default to block ID 202, 204-205, 207-209 |
| Jammy Furniture Mod 3.6 / Railcraft 6.0.0pre25 | Both default to block ID 202, 204-205, 207-211 |
| Jammy Furniture Mod 3.6 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| Jammy Furniture Mod 3.6 / RingMod 2.0 | Both default to block ID 200 |
| Jammy Furniture Mod 3.6 / RopePlus unversioned | Both default to block ID 244 |
| Jammy Furniture Mod 3.6 / Seeds 1.1 | Both default to block ID 200-202 |
| Jammy Furniture Mod 3.6 / SimpleGuns 7.0 | Both default to block ID 200-214 |
| Jammy Furniture Mod 3.6 / Solar Apocalypse 3.5 | Both default to block ID 251-253 |
| Jammy Furniture Mod 3.6 / Special Cakes unversioned | Both default to block ID 200-202 |
| Jammy Furniture Mod 3.6 / TF2 Teleporter, Dispenser and Sentry 1.2.5a | Both default to block ID 240-241 |
| Jammy Furniture Mod 3.6 / The Eternal Frost Mod 1.2 | Both default to block ID 200-208, 210-219, 221-249 |
| Jammy Furniture Mod 3.6 / The Legend of Notch beta1031 | Both default to block ID 205-207 |
| Jammy Furniture Mod 3.6 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-210 |
| Jammy Furniture Mod 3.6 / Tornadoes 1.0 | Both default to block ID 210 |
| Jammy Furniture Mod 3.6 / Tornadoes 1.1 | Both default to block ID 210 |
| Jammy Furniture Mod 3.6 / Transformers 1.3 | Both default to block ID 200-201 |
| Jammy Furniture Mod 3.6 / Trinia unversioned | Both default to block ID 210-211, 214-215, 225, 252-253 |
| Jammy Furniture Mod 3.6 / Tropicraft 3.0.5 | Both default to block ID 210-211, 213-219, 221-248 |
| Jammy Furniture Mod 3.6 / UsefulChest 1.3.8 | Both default to block ID 201 |
| Jammy Furniture Mod 3.6 / Vacuum unversioned | Both default to block ID 250 |
| Jammy Furniture Mod 3.6 / VariableDispenser 1.0.1 | Both default to block ID 216 |
| Jammy Furniture Mod 3.6 / VariationTorch 1.0.0 | Both default to block ID 211-215 |
| Jammy Furniture Mod 3.6 / VisBees 1.4.8.3.r1 | Both default to item ID 6000-6006, 6050 |
| Jammy Furniture Mod 3.6 / Wildcaves 3.0 | Both default to block ID 200 |
| Jammy Furniture Mod 3.6 / Wildgrass 1.1 | Both default to block ID 251 |
| Jammy Furniture Mod 3.6 / Xtra Food 1.0.5 | Both default to block ID 200-205 |
| Jammy Furniture Mod 3.6 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| Jammy Furniture Mod 780 / Lego Mod 1 | Both default to block ID 200 |
| Jammy Furniture Mod 780 / LightMod 1.0 | Both default to block ID 210-216 |
| Jammy Furniture Mod 780 / Logistics Pipes 0.4.5.67 | Both default to block ID 201 |
| Jammy Furniture Mod 780 / Logistics Pipes 0.5.0.101 | Both default to block ID 201 |
| Jammy Furniture Mod 780 / Logistics Pipes 0.5.0.8 | Both default to block ID 201 |
| Jammy Furniture Mod 780 / MiddleAgesMod 1.2.2 | Both default to block ID 201-212 |
| Jammy Furniture Mod 780 / MoCobblestone 0.1 | Both default to block ID 200-202 |
| Jammy Furniture Mod 780 / MoMobsOres unversioned | Both default to block ID 200-206 |
| Jammy Furniture Mod 780 / More Pistons 0.9.6 | Both default to block ID 210-218 |
| Jammy Furniture Mod 780 / More Pistons 0.9.9 | Both default to block ID 210-218 |
| Jammy Furniture Mod 780 / More Pistons 1.0 | Both default to block ID 210-220 |
| Jammy Furniture Mod 780 / More Pistons 1.0-mc1.2.5 | Both default to block ID 210-220 |
| Jammy Furniture Mod 780 / More Stairs and Hidden Lights unversioned | Both default to block ID 217-232 |
| Jammy Furniture Mod 780 / MoreOres 2 | Both default to block ID 200-209 |
| Jammy Furniture Mod 780 / MoreThenEnough 0.5 | Both default to block ID 200, 205-206 |
| Jammy Furniture Mod 780 / Null Blocks 1.0-alpha | Both default to block ID 245-246 |
| Jammy Furniture Mod 780 / ObsidianIngots 3.1.5 | Both default to block ID 211-213, 219 |
| Jammy Furniture Mod 780 / Ore Creepers 1.0.1 | Both default to block ID 200-205 |
| Jammy Furniture Mod 780 / Pam's EarthCraft 1.6.5 | Both default to block ID 206-212, 240-241 |
| Jammy Furniture Mod 780 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 215-217 |
| Jammy Furniture Mod 780 / Pokemobs 0.6 | Both default to block ID 201-202 |
| Jammy Furniture Mod 780 / Pokemobs 5 | Both default to block ID 200-202 |
| Jammy Furniture Mod 780 / Quicksand Mod 2.0 | Both default to block ID 250 |
| Jammy Furniture Mod 780 / Railcraft 5.3.3 | Both default to block ID 202, 204-205, 207-209 |
| Jammy Furniture Mod 780 / Railcraft 5.4.7 | Both default to block ID 202, 204-205, 207-209 |
| Jammy Furniture Mod 780 / Railcraft 5.4.7b | Both default to block ID 202, 204-205, 207-209 |
| Jammy Furniture Mod 780 / Railcraft 6.0.0pre25 | Both default to block ID 202, 204-205, 207-211 |
| Jammy Furniture Mod 780 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| Jammy Furniture Mod 780 / RingMod 2.0 | Both default to block ID 200 |
| Jammy Furniture Mod 780 / RopePlus unversioned | Both default to block ID 244 |
| Jammy Furniture Mod 780 / Seeds 1.1 | Both default to block ID 200-202 |
| Jammy Furniture Mod 780 / SimpleGuns 7.0 | Both default to block ID 200-214 |
| Jammy Furniture Mod 780 / Solar Apocalypse 3.5 | Both default to block ID 251 |
| Jammy Furniture Mod 780 / Special Cakes unversioned | Both default to block ID 200-202 |
| Jammy Furniture Mod 780 / TF2 Teleporter, Dispenser and Sentry 1.2.5a | Both default to block ID 240-241 |
| Jammy Furniture Mod 780 / The Eternal Frost Mod 1.2 | Both default to block ID 200-208, 210-219, 221-232, 240-249 |
| Jammy Furniture Mod 780 / The Legend of Notch beta1031 | Both default to block ID 205-207 |
| Jammy Furniture Mod 780 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-210 |
| Jammy Furniture Mod 780 / Tornadoes 1.0 | Both default to block ID 210 |
| Jammy Furniture Mod 780 / Tornadoes 1.1 | Both default to block ID 210 |
| Jammy Furniture Mod 780 / Transformers 1.3 | Both default to block ID 200-201 |
| Jammy Furniture Mod 780 / Trinia unversioned | Both default to block ID 210-211, 214-215, 225 |
| Jammy Furniture Mod 780 / Tropicraft 3.0.5 | Both default to block ID 210-211, 213-219, 221-232, 240-248 |
| Jammy Furniture Mod 780 / UsefulChest 1.3.8 | Both default to block ID 201 |
| Jammy Furniture Mod 780 / Vacuum unversioned | Both default to block ID 250 |
| Jammy Furniture Mod 780 / VariableDispenser 1.0.1 | Both default to block ID 216 |
| Jammy Furniture Mod 780 / VariationTorch 1.0.0 | Both default to block ID 211-215 |
| Jammy Furniture Mod 780 / Wildcaves 3.0 | Both default to block ID 200 |
| Jammy Furniture Mod 780 / Wildgrass 1.1 | Both default to block ID 251 |
| Jammy Furniture Mod 780 / Xtra Food 1.0.5 | Both default to block ID 200-205 |
| Jammy Furniture Mod 780 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| KeySprint unversioned / LOTR MOD unversioned | Both contain Minecraft class vq; whichever is installed last wins |
| KeySprint unversioned / Player API client-1.5 | Both contain Minecraft class vq; whichever is installed last wins |
| KeySprint unversioned / Player API render-1.4 | Both contain Minecraft class vq; whichever is installed last wins |
| KeySprint unversioned / Single Player Commands 3.2.2 | Both contain Minecraft class vq; whichever is installed last wins |
| KeySprint unversioned / SkinFixer unversioned | Both contain Minecraft class vq; whichever is installed last wins |
| KeySprint unversioned / skinpatch unversioned | Both contain Minecraft class vq; whichever is installed last wins |
| KeySprint unversioned / Smart Moving 9.5 | Both contain Minecraft class vq; whichever is installed last wins |
| kris91268's Light Bridges and Doors 1.7 / Underground Biomes 0.4d | Both default to block ID 2000-2003, 2005-2012 |
| Large Structures unversioned / LOTR MOD unversioned | Both contain Minecraft class ahn; whichever is installed last wins |
| Large Structures unversioned / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class dq, so it goes in after Forge and may undo part of it |
| Large Structures unversioned / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class dq, so it goes in after Forge and may undo part of it |
| Large Structures unversioned / Mo Books 1.00 | Both contain Minecraft class dq; whichever is installed last wins |
| Large Structures unversioned / ModLoaderMP 1 | Both contain Minecraft class abb; whichever is installed last wins |
| Large Structures unversioned / VillageBiomes 1.0 | Both contain Minecraft class an; whichever is installed last wins |
| Large Structures unversioned / WASTELAND MOD unversioned | Both contain Minecraft class ahn, dq, xq; whichever is installed last wins |
| Large Structures unversioned / World Tweaks 1.2.5 | Both contain Minecraft class iu; whichever is installed last wins |
| Large Structures unversioned / World Tweaks 2 | Both contain Minecraft class iu; whichever is installed last wins |
| Large Structures unversioned / You Did This To Yourself 2 | Both contain Minecraft class ajo, akg, alo, xq; whichever is installed last wins |
| Lava Decay unversioned / Mo' Zombies 2.0.2 | Both contain Minecraft class kr; whichever is installed last wins |
| Lava Decay unversioned / Museraes Tweaks unversioned | Both contain Minecraft class kr; whichever is installed last wins |
| Lava Decay unversioned / No Infinite Water (WaterNoJoin) unversioned | Both contain Minecraft class kr; whichever is installed last wins |
| Lava Decay unversioned / TerraFirmaCraft b2-build48g | Both contain Minecraft class kr; whichever is installed last wins |
| Lava Decay unversioned-mc1.2.5 / No Infinite Water (WaterNoJoin) unversioned-mc1.2.5 | Both contain Minecraft class pz; whichever is installed last wins |
| LavaLamp Mod unversioned / MineFactory Reloaded 1.5.3 | Both default to block ID 132 |
| LavaLamp Mod unversioned / MineFactory Reloaded 1.5.3-mc1.2.5 | Both default to block ID 132 |
| LavaLamp Mod unversioned / Real Life unversioned | Both default to block ID 132 |
| LavaLamp Mod unversioned / SDKs Mods 1 | Both default to block ID 132 |
| LavaLamp Mod unversioned / SecretRoomsMod 4.0 | Both default to block ID 132 |
| LavaLamp Mod unversioned / SecretRoomsMod 4.0.2 | Both default to block ID 132 |
| LavaLamp Mod unversioned / Shelf unversioned | Both default to block ID 132 |
| LavaLamp Mod unversioned / TheFLabsGel 3.1 | Both default to block ID 132 |
| LavaLamp Mod unversioned / The Twilight Forest 1.10.1 | Both default to block ID 132 |
| LavaLamp Mod unversioned / The Twilight Forest 1.8.0 | Both default to block ID 132 |
| LavaLamp Mod unversioned / The Twilight Forest 1.9.0 | Both default to block ID 132 |
| Leather 1.0.1 / Mo Gems unversioned | Both default to item ID 756 |
| Leather 1.0.1 / MoreBows 2 | Both default to item ID 756 |
| Leather 1.0.1 / Obsidian++ v7 1.3 | Both default to item ID 756 |
| Leather 1.0.1 / Slenderman 1.4 | Both default to item ID 756 |
| LegendarySword unversioned / Lightsabers 9 | Both contain Minecraft class uk; whichever is installed last wins |
| LegendarySword unversioned / ManyMoreTools unversioned | Both contain Minecraft class uk; whichever is installed last wins |
| LegendarySword unversioned / Melon Equipment Mod 1.0 | Both contain Minecraft class uk; whichever is installed last wins |
| LegendarySword unversioned / MiddleAgesMod 1.2.2 | Both contain Minecraft class uk; whichever is installed last wins |
| LegendarySword unversioned / MoMobsOres unversioned | Both contain Minecraft class uk; whichever is installed last wins |
| LegendarySword unversioned / MoreOres 2 | Both contain Minecraft class uk; whichever is installed last wins |
| LegendarySword unversioned / Newbie Items 4.0 | Both contain Minecraft class uk; whichever is installed last wins |
| LegendarySword unversioned / Simpleores 2 | Both contain Minecraft class uk; whichever is installed last wins |
| LegendarySword unversioned / Skyrim Swords 0.0.1 | Both contain Minecraft class uk; whichever is installed last wins |
| LegendarySword unversioned / Steel Mod unversioned | Both contain Minecraft class uk; whichever is installed last wins |
| Lego Mod 1 / MoCobblestone 0.1 | Both default to block ID 200 |
| Lego Mod 1 / MoMobsOres unversioned | Both default to block ID 200 |
| Lego Mod 1 / MoreOres 2 | Both default to block ID 200 |
| Lego Mod 1 / MoreThenEnough 0.5 | Both default to block ID 200 |
| Lego Mod 1 / Ore Creepers 1.0.1 | Both default to block ID 200 |
| Lego Mod 1 / Pokemobs 5 | Both default to block ID 200 |
| Lego Mod 1 / RingMod 2.0 | Both default to block ID 200 |
| Lego Mod 1 / Seeds 1.1 | Both default to block ID 200 |
| Lego Mod 1 / SimpleGuns 7.0 | Both default to block ID 200 |
| Lego Mod 1 / Special Cakes unversioned | Both default to block ID 200 |
| Lego Mod 1 / Spooncraft Mod 1.0 | Both default to item ID 2256-2257 |
| Lego Mod 1 / The Eternal Frost Mod 1.2 | Both default to block ID 200 |
| Lego Mod 1 / Tools Plus 1.0 | Both default to item ID 2256-2257 |
| Lego Mod 1 / Transformers 1.3 | Both default to block ID 200 |
| Lego Mod 1 / Wildcaves 3.0 | Both default to block ID 200 |
| Lego Mod 1 / Xtra Food 1.0.5 | Both default to block ID 200 |
| Lego Mod 1 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| LightMod 1.0 / MiddleAgesMod 1.2.2 | Both default to block ID 210-212 |
| LightMod 1.0 / More Pistons 0.9.6 | Both default to block ID 210-216 |
| LightMod 1.0 / More Pistons 0.9.9 | Both default to block ID 210-216 |
| LightMod 1.0 / More Pistons 1.0 | Both default to block ID 210-216 |
| LightMod 1.0 / More Pistons 1.0-mc1.2.5 | Both default to block ID 210-216 |
| LightMod 1.0 / ObsidianIngots 3.1.5 | Both default to block ID 211-213 |
| LightMod 1.0 / Pam's EarthCraft 1.6.5 | Both default to block ID 210-212 |
| LightMod 1.0 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 215-216 |
| LightMod 1.0 / Railcraft 6.0.0pre25 | Both default to block ID 210-211 |
| LightMod 1.0 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| LightMod 1.0 / SimpleGuns 7.0 | Both default to block ID 210-214 |
| LightMod 1.0 / The Eternal Frost Mod 1.2 | Both default to block ID 210-216 |
| LightMod 1.0 / Toms Mods BlockExpansion 1.2 | Both default to block ID 210 |
| LightMod 1.0 / Tornadoes 1.0 | Both default to block ID 210 |
| LightMod 1.0 / Tornadoes 1.1 | Both default to block ID 210 |
| LightMod 1.0 / Trinia unversioned | Both default to block ID 210-211, 214-215 |
| LightMod 1.0 / Tropicraft 3.0.5 | Both default to block ID 210-211, 213-216 |
| LightMod 1.0 / VariableDispenser 1.0.1 | Both default to block ID 216 |
| LightMod 1.0 / VariationTorch 1.0.0 | Both default to block ID 211-215 |
| Lightsaber 0.4 / RedPower 2 2.0p | Both default to block ID 150 |
| Lightsaber 0.4 / RedPower 2 2.0pr5b2 | Both default to block ID 150 |
| Lightsaber 0.4 / RedPower 2 r5b2 | Both default to block ID 150 |
| Lightsaber 0.4 / Toomuchtnt 1.1 | Both default to block ID 150 |
| Lightsaber 0.4 / Zombie Hunt 2.02 | Both default to block ID 150 |
| Lightsabers 9 / ManyMoreTools unversioned | Both contain Minecraft class uk; whichever is installed last wins |
| Lightsabers 9 / Melon Equipment Mod 1.0 | Both contain Minecraft class uk; whichever is installed last wins |
| Lightsabers 9 / MiddleAgesMod 1.2.2 | Both contain Minecraft class uk; whichever is installed last wins |
| Lightsabers 9 / MineChem 1 | Both default to item ID 509 |
| Lightsabers 9 / MineChem 1.6 | Both default to item ID 509 |
| Lightsabers 9 / MoMobsOres unversioned | Both contain Minecraft class uk; whichever is installed last wins |
| Lightsabers 9 / MoreOres 2 | Both contain Minecraft class uk; whichever is installed last wins |
| Lightsabers 9 / Newbie Items 4.0 | Both contain Minecraft class uk; whichever is installed last wins |
| Lightsabers 9 / SecretRoomsMod 4.0 | Both default to item ID 500-502 |
| Lightsabers 9 / SecretRoomsMod 4.0.2 | Both default to item ID 500-502 |
| Lightsabers 9 / Simpleores 2 | Both contain Minecraft class uk; whichever is installed last wins |
| Lightsabers 9 / Skyrim Swords 0.0.1 | Both contain Minecraft class uk; whichever is installed last wins |
| Lightsabers 9 / Steel Mod unversioned | Both contain Minecraft class uk; whichever is installed last wins |
| Lightsabers 9 / Weaponizer rv4.1 | Both default to item ID 500-511 |
| Lightsensor unversioned / MineFactory Reloaded 1.5.3 | Both default to block ID 131 |
| Lightsensor unversioned / MineFactory Reloaded 1.5.3-mc1.2.5 | Both default to block ID 131 |
| Lightsensor unversioned / Real Life unversioned | Both default to block ID 131 |
| Lightsensor unversioned / SDKs Mods 1 | Both default to block ID 131 |
| Lightsensor unversioned / SecretRoomsMod 4.0 | Both default to block ID 131 |
| Lightsensor unversioned / SecretRoomsMod 4.0.2 | Both default to block ID 131 |
| Lightsensor unversioned / TheFLabsGel 3.1 | Both default to block ID 131 |
| Lightsensor unversioned / The Twilight Forest 1.8.0 | Both default to block ID 131 |
| Lightsensor unversioned / The Twilight Forest 1.9.0 | Both default to block ID 131 |
| LittleBlocksMod 1.12 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class abc, fv, so it goes in after Forge and may undo part of it |
| LittleBlocksMod 1.12 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class abc, fv, so it goes in after Forge and may undo part of it |
| LittleBlocksMod 1.12 / Mo Gems unversioned | Both default to block ID 140 |
| LittleBlocksMod 1.12 / More Pistons 0.9.6 | Both contain Minecraft class abc; whichever is installed last wins |
| LittleBlocksMod 1.12 / More Pistons 0.9.9 | Both contain Minecraft class abc; whichever is installed last wins |
| LittleBlocksMod 1.12 / More Pistons 1.0 | Both contain Minecraft class abc; whichever is installed last wins |
| LittleBlocksMod 1.12 / Nether Ores 1.2.1 | Both default to block ID 140 |
| LittleBlocksMod 1.12 / Nether Ores 1.2.3 | Both default to block ID 140 |
| LittleBlocksMod 1.12 / Original Chests Mod unversioned | Both contain Minecraft class hb; whichever is installed last wins |
| LittleBlocksMod 1.12 / RedPower 2 2.0p | Both default to block ID 140 |
| LittleBlocksMod 1.12 / RedPower 2 2.0pr5b2 | Both default to block ID 140 |
| LittleBlocksMod 1.12 / RedPower 2 r5b2 | Both default to block ID 140 |
| LittleBlocksMod 1.12 / SecretRoomsMod 4.0 | Both default to block ID 140 |
| LittleBlocksMod 1.12 / SecretRoomsMod 4.0.2 | Both default to block ID 140 |
| LittleBlocksMod 1.12 / Toomuchtnt 1.1 | Both default to block ID 140 |
| Logistics Pipes 0.4.5.67 / MiddleAgesMod 1.2.2 | Both default to block ID 201 |
| Logistics Pipes 0.4.5.67 / MoCobblestone 0.1 | Both default to block ID 201 |
| Logistics Pipes 0.4.5.67 / MoMobsOres unversioned | Both default to block ID 201 |
| Logistics Pipes 0.4.5.67 / MoreOres 2 | Both default to block ID 201 |
| Logistics Pipes 0.4.5.67 / Ore Creepers 1.0.1 | Both default to block ID 201 |
| Logistics Pipes 0.4.5.67 / Pokemobs 0.6 | Both default to block ID 201 |
| Logistics Pipes 0.4.5.67 / Pokemobs 5 | Both default to block ID 201 |
| Logistics Pipes 0.4.5.67 / Seeds 1.1 | Both default to block ID 201 |
| Logistics Pipes 0.4.5.67 / SimpleGuns 7.0 | Both default to block ID 201 |
| Logistics Pipes 0.4.5.67 / Special Cakes unversioned | Both default to block ID 201 |
| Logistics Pipes 0.4.5.67 / The Eternal Frost Mod 1.2 | Both default to block ID 201 |
| Logistics Pipes 0.4.5.67 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201 |
| Logistics Pipes 0.4.5.67 / Transformers 1.3 | Both default to block ID 201 |
| Logistics Pipes 0.4.5.67 / UsefulChest 1.3.8 | Both default to block ID 201 |
| Logistics Pipes 0.4.5.67 / Xtra Food 1.0.5 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.101 / MiddleAgesMod 1.2.2 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.101 / MoCobblestone 0.1 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.101 / MoMobsOres unversioned | Both default to block ID 201 |
| Logistics Pipes 0.5.0.101 / MoreOres 2 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.101 / Ore Creepers 1.0.1 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.101 / Pokemobs 0.6 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.101 / Pokemobs 5 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.101 / Seeds 1.1 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.101 / SimpleGuns 7.0 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.101 / Special Cakes unversioned | Both default to block ID 201 |
| Logistics Pipes 0.5.0.101 / The Eternal Frost Mod 1.2 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.101 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.101 / Transformers 1.3 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.101 / UsefulChest 1.3.8 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.101 / Xtra Food 1.0.5 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.8 / MiddleAgesMod 1.2.2 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.8 / MoCobblestone 0.1 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.8 / MoMobsOres unversioned | Both default to block ID 201 |
| Logistics Pipes 0.5.0.8 / MoreOres 2 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.8 / Ore Creepers 1.0.1 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.8 / Pokemobs 0.6 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.8 / Pokemobs 5 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.8 / Seeds 1.1 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.8 / SimpleGuns 7.0 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.8 / Special Cakes unversioned | Both default to block ID 201 |
| Logistics Pipes 0.5.0.8 / The Eternal Frost Mod 1.2 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.8 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.8 / Transformers 1.3 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.8 / UsefulChest 1.3.8 | Both default to block ID 201 |
| Logistics Pipes 0.5.0.8 / Xtra Food 1.0.5 | Both default to block ID 201 |
| Lost Miner 1.0.2 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 170 |
| Lost Miner 1.0.2 / Quidcraft 1.2.5-q | Both default to item ID 428, 435 |
| Lost Miner 1.0.2 / Steve's Carts 1.4.4 | Both default to block ID 170 |
| Lost Miner 1.0.2 / Steve's Carts 1.5.0 | Both default to block ID 170 |
| Lost Miner 1.0.2 / Steve's Carts 1.5.1 | Both default to block ID 170 |
| Lost Miner 1.0.2 / The Eternal Frost Mod 1.2 | Both default to block ID 178 |
| Lost Miner 1.0.2 / The Spider Queen 5.4 | Both default to block ID 178 |
| Lost Miner 1.0.2 / UgoCraft unversioned | Both default to block ID 170 |
| Lost Miner 1.0.2 / Useful Storage 1.0 | Both default to block ID 170 |
| LOTR MOD unversioned / Melon Equipment Mod 1.0 | Both contain Minecraft class cg, we; whichever is installed last wins |
| LOTR MOD unversioned / MiddleAgesMod 1.2.2 | Both contain Minecraft class cg; whichever is installed last wins |
| LOTR MOD unversioned / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class aao, acq, ahu, aiy, fr, net/minecraft/client/Minecraft, nn, pb, tw, vf, we, xd, yr, yw, so it goes in after Forge and may undo part of it |
| LOTR MOD unversioned / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class aao, acq, ahu, aiy, fr, net/minecraft/client/Minecraft, nn, pb, tw, vf, we, xd, yr, yw, so it goes in after Forge and may undo part of it |
| LOTR MOD unversioned / Mini Tools unversioned | Both default to item ID 480 |
| LOTR MOD unversioned / Mo' Zombies 2.0.2 | Both contain Minecraft class aao, abn, yr, yw; whichever is installed last wins |
| LOTR MOD unversioned / Risugami's ModLoader unversioned | Both contain Minecraft class ahu; whichever is installed last wins |
| LOTR MOD unversioned / MoMobsOres unversioned | Both contain Minecraft class cg; whichever is installed last wins |
| LOTR MOD unversioned / More Spawn Eggs unversioned | Both contain Minecraft class aao; whichever is installed last wins |
| LOTR MOD unversioned / MoreCreative 2.5 | Both default to item ID 297 |
| LOTR MOD unversioned / MoreCreative 2.5 | Both contain Minecraft class ain, net/minecraft/client/Minecraft; whichever is installed last wins |
| LOTR MOD unversioned / MoreOres 2 | Both contain Minecraft class cg, yr; whichever is installed last wins |
| LOTR MOD unversioned / Museraes Tweaks unversioned | Both contain Minecraft class yd, yw; whichever is installed last wins |
| LOTR MOD unversioned / Mystcraft 0.8.6b-forge-3.3.7.135 | Both contain Minecraft class fr, xd; whichever is installed last wins |
| LOTR MOD unversioned / Mystcraft 0.8.6b-other-build | Both contain Minecraft class fr, xd; whichever is installed last wins |
| LOTR MOD unversioned / Mystcraft 0.9.1.02 | Both contain Minecraft class fr, tw, xd; whichever is installed last wins |
| LOTR MOD unversioned / Newbie Items 4.0 | Both contain Minecraft class cg; whichever is installed last wins |
| LOTR MOD unversioned / NiceGUI Latest unversioned | Both contain Minecraft class ain; whichever is installed last wins |
| LOTR MOD unversioned / OptiFine 1.2.5-hd-c6 | Both contain Minecraft class acq; whichever is installed last wins |
| LOTR MOD unversioned / OptiFine 6 | Both contain Minecraft class acq; whichever is installed last wins |
| LOTR MOD unversioned / OptiFine unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| LOTR MOD unversioned / Pigman Mod unversioned | Both contain Minecraft class aao, abn; whichever is installed last wins |
| LOTR MOD unversioned / Player API client-1.5 | Both contain Minecraft class vq; whichever is installed last wins |
| LOTR MOD unversioned / Player API render-1.4 | Both contain Minecraft class vq, we; whichever is installed last wins |
| LOTR MOD unversioned / RanaCraft 11 | Both contain Minecraft class we; whichever is installed last wins |
| LOTR MOD unversioned / Rei's Minimap 3.0-04 | Both contain Minecraft class aiy; whichever is installed last wins |
| LOTR MOD unversioned / Rei's Minimap 3.2-04 | Both contain Minecraft class aiy; whichever is installed last wins |
| LOTR MOD unversioned / Rei's Minimap 3.2-05 | Both contain Minecraft class aiy; whichever is installed last wins |
| LOTR MOD unversioned / Render Player API 1.3 | Both contain Minecraft class we; whichever is installed last wins |
| LOTR MOD unversioned / SeasonCraftory 0.8.5 | Both contain Minecraft class abn; whichever is installed last wins |
| LOTR MOD unversioned / Simpleores 2 | Both contain Minecraft class cg; whichever is installed last wins |
| LOTR MOD unversioned / Single Player Commands 3.2.2 | Both contain Minecraft class vq; whichever is installed last wins |
| LOTR MOD unversioned / SkinFixer unversioned | Both contain Minecraft class rv, vq; whichever is installed last wins |
| LOTR MOD unversioned / skinpatch unversioned | Both contain Minecraft class rv, vq; whichever is installed last wins |
| LOTR MOD unversioned / Smart Moving 9.5 | Both contain Minecraft class net/minecraft/client/Minecraft, vq; whichever is installed last wins |
| LOTR MOD unversioned / Somnia v24 | Both contain Minecraft class pm; whichever is installed last wins |
| LOTR MOD unversioned / Steel Mod unversioned | Both contain Minecraft class cg; whichever is installed last wins |
| LOTR MOD unversioned / Stepup unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| LOTR MOD unversioned / Tall N Deep Mod unversioned | Both contain Minecraft class abn; whichever is installed last wins |
| LOTR MOD unversioned / TerraFirmaCraft b2-build48g | Both default to item ID 297 |
| LOTR MOD unversioned / TerraFirmaCraft b2-build48g | Both contain Minecraft class abn, aly; whichever is installed last wins |
| LOTR MOD unversioned / ThrowableSlimeballs unversioned | Both contain Minecraft class aao, acq, ahu, yr; whichever is installed last wins |
| LOTR MOD unversioned / UseCount unversioned | Both contain Minecraft class tw; whichever is installed last wins |
| LOTR MOD unversioned / UsefulCrafts 1.4 | Both contain Minecraft class aao; whichever is installed last wins |
| LOTR MOD unversioned / UsefulPlus unversioned | Both contain Minecraft class aiy, pb; whichever is installed last wins |
| LOTR MOD unversioned / VillageInfo unversioned | Both contain Minecraft class aiy; whichever is installed last wins |
| LOTR MOD unversioned / WASTELAND MOD unversioned | Both contain Minecraft class abn, ahn, ahs, aly, jw, yg; whichever is installed last wins |
| LOTR MOD unversioned / WMLLStable 21125 | Both contain Minecraft class aiy; whichever is installed last wins |
| LOTR MOD unversioned / World Tweaks 2 | Both contain Minecraft class aly, bn; whichever is installed last wins |
| LOTR MOD unversioned / World Tweaks unversioned | Both contain Minecraft class aly, bn; whichever is installed last wins |
| LOTR MOD unversioned / ZombieCraft unversioned | Both contain Minecraft class acq, cb, ed, xg, yd, yr, yw; whichever is installed last wins |
| LOTR MOD unversioned / Zombires unversioned | Both contain Minecraft class abn, ax; whichever is installed last wins |
| Magic Yarn 1.1 / SDKs Mods 1 | Both default to item ID 2782 |
| Magical Crops 3.2.0-beta-15a / Mariculture 1.2.2c | Both default to block ID 750-752, 754 |
| Magical Crops 3.2.0-beta-15a / Mariculture 1.2.2f | Both default to block ID 750-752, 754 |
| Magical Crops 3.2.0-beta-15a / Thaumic Exploration 0.5.1 | Both default to block ID 700-709 |
| Magma New 11 / MinecraftExtra unversioned | Both default to block ID 160 |
| Magma New 11 / MoreBlocksMod unversioned | Both default to block ID 160 |
| Magma New 11 / Particleman 1.4 | Both default to block ID 160 |
| Magma New 11 / RunningPad unversioned | Both default to block ID 160 |
| Magma New 11 / Thirstmod 0.6.3 | Both default to item ID 407, 420 |
| Magma New 11 / Toomuchtnt 1.1 | Both default to block ID 160 |
| Magma New 11 / Trampoline Mod 1.8-by | Both default to block ID 160 |
| Magma New 11 / YouAreHerobrine mod 1.3 | Both default to block ID 160 |
| ManyMoreTools unversioned / Melon Equipment Mod 1.0 | Both contain Minecraft class uk; whichever is installed last wins |
| ManyMoreTools unversioned / MiddleAgesMod 1.2.2 | Both contain Minecraft class uk; whichever is installed last wins |
| ManyMoreTools unversioned / MoMobsOres unversioned | Both contain Minecraft class uk; whichever is installed last wins |
| ManyMoreTools unversioned / MoreOres 2 | Both contain Minecraft class uk; whichever is installed last wins |
| ManyMoreTools unversioned / Newbie Items 4.0 | Both contain Minecraft class uk; whichever is installed last wins |
| ManyMoreTools unversioned / Simpleores 2 | Both contain Minecraft class uk; whichever is installed last wins |
| ManyMoreTools unversioned / Skyrim Swords 0.0.1 | Both contain Minecraft class uk; whichever is installed last wins |
| ManyMoreTools unversioned / Steel Mod unversioned | Both contain Minecraft class uk; whichever is installed last wins |
| Mariculture 1.2.2c / Metallurgy 3.4.0.29 | Both default to item ID 29007-29010 |
| Mariculture 1.2.2c / Metallurgy 3.4.1.32 | Both default to item ID 29007-29010 |
| Mariculture 1.2.2f / Metallurgy 3.4.0.29 | Both default to item ID 29007-29010 |
| Mariculture 1.2.2f / Metallurgy 3.4.1.32 | Both default to item ID 29007-29010 |
| Mekanism 5.4.1 / Metallurgy 2.4 | Both default to block ID 3000-3001 |
| Mekanism 5.5.6 / Millénaire 5.0.0-mc1.5.2 | Both contain Minecraft class net/minecraft/client/multiplayer/NetClientHandler; whichever is installed last wins |
| Mekanism 6.0.5.46 / Random Things 1.9 | Both default to block ID 3010 |
| Melon Equipment Mod 1.0 / MiddleAgesMod 1.2.2 | Both contain Minecraft class cg, uk; whichever is installed last wins |
| Melon Equipment Mod 1.0 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class we, so it goes in after Forge and may undo part of it |
| Melon Equipment Mod 1.0 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class we, so it goes in after Forge and may undo part of it |
| Melon Equipment Mod 1.0 / MoMobsOres unversioned | Both contain Minecraft class cg, uk; whichever is installed last wins |
| Melon Equipment Mod 1.0 / MoreOres 2 | Both contain Minecraft class cg, uk; whichever is installed last wins |
| Melon Equipment Mod 1.0 / Newbie Items 4.0 | Both contain Minecraft class cg, uk; whichever is installed last wins |
| Melon Equipment Mod 1.0 / Player API render-1.4 | Both contain Minecraft class we; whichever is installed last wins |
| Melon Equipment Mod 1.0 / RanaCraft 11 | Both contain Minecraft class we; whichever is installed last wins |
| Melon Equipment Mod 1.0 / Render Player API 1.3 | Both contain Minecraft class we; whichever is installed last wins |
| Melon Equipment Mod 1.0 / Simpleores 2 | Both contain Minecraft class cg, uk; whichever is installed last wins |
| Melon Equipment Mod 1.0 / Skyrim Swords 0.0.1 | Both contain Minecraft class uk; whichever is installed last wins |
| Melon Equipment Mod 1.0 / Steel Mod unversioned | Both contain Minecraft class cg, uk; whichever is installed last wins |
| MiddleAgesMod 1.2.2 / Mini Tools unversioned | Both default to item ID 2282 |
| MiddleAgesMod 1.2.2 / MoCobblestone 0.1 | Both default to block ID 201-202 |
| MiddleAgesMod 1.2.2 / MoMobsOres unversioned | Both default to block ID 201-206 |
| MiddleAgesMod 1.2.2 / MoMobsOres unversioned | Both contain Minecraft class cg, uk; whichever is installed last wins |
| MiddleAgesMod 1.2.2 / More Pistons 0.9.6 | Both default to block ID 210-212 |
| MiddleAgesMod 1.2.2 / More Pistons 0.9.9 | Both default to block ID 210-212 |
| MiddleAgesMod 1.2.2 / More Pistons 1.0 | Both default to block ID 210-212 |
| MiddleAgesMod 1.2.2 / More Pistons 1.0-mc1.2.5 | Both default to block ID 210-212 |
| MiddleAgesMod 1.2.2 / MoreOres 2 | Both default to block ID 201-209 |
| MiddleAgesMod 1.2.2 / MoreOres 2 | Both contain Minecraft class cg, uk; whichever is installed last wins |
| MiddleAgesMod 1.2.2 / MoreThenEnough 0.5 | Both default to block ID 205-206 |
| MiddleAgesMod 1.2.2 / MoreToolsArmor unversioned | Both default to item ID 2287, 2292-2299 |
| MiddleAgesMod 1.2.2 / Newbie Items 4.0 | Both contain Minecraft class cg, uk; whichever is installed last wins |
| MiddleAgesMod 1.2.2 / ObsidianIngots 3.1.5 | Both default to block ID 211-212 |
| MiddleAgesMod 1.2.2 / Ore Creepers 1.0.1 | Both default to block ID 201-205 |
| MiddleAgesMod 1.2.2 / Pam's EarthCraft 1.6.5 | Both default to block ID 206-212 |
| MiddleAgesMod 1.2.2 / Pokemobs 0.6 | Both default to block ID 201-202 |
| MiddleAgesMod 1.2.2 / Pokemobs 5 | Both default to block ID 201-202 |
| MiddleAgesMod 1.2.2 / Railcraft 5.3.3 | Both default to block ID 202, 204-205, 207-209 |
| MiddleAgesMod 1.2.2 / Railcraft 5.4.7 | Both default to block ID 202, 204-205, 207-209 |
| MiddleAgesMod 1.2.2 / Railcraft 5.4.7b | Both default to block ID 202, 204-205, 207-209 |
| MiddleAgesMod 1.2.2 / Railcraft 6.0.0pre25 | Both default to block ID 202, 204-205, 207-211 |
| MiddleAgesMod 1.2.2 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| MiddleAgesMod 1.2.2 / Seeds 1.1 | Both default to block ID 201-202 |
| MiddleAgesMod 1.2.2 / SimpleGuns 7.0 | Both default to block ID 201-212 |
| MiddleAgesMod 1.2.2 / Simpleores 2 | Both contain Minecraft class cg, uk; whichever is installed last wins |
| MiddleAgesMod 1.2.2 / Skyrim Swords 0.0.1 | Both contain Minecraft class uk; whichever is installed last wins |
| MiddleAgesMod 1.2.2 / Special Cakes unversioned | Both default to block ID 201-202 |
| MiddleAgesMod 1.2.2 / Steel Mod unversioned | Both contain Minecraft class cg, uk; whichever is installed last wins |
| MiddleAgesMod 1.2.2 / The Eternal Frost Mod 1.2 | Both default to block ID 201-208, 210-212 |
| MiddleAgesMod 1.2.2 / The Legend of Notch beta1031 | Both default to block ID 205-207 |
| MiddleAgesMod 1.2.2 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-210 |
| MiddleAgesMod 1.2.2 / Tornadoes 1.0 | Both default to block ID 210 |
| MiddleAgesMod 1.2.2 / Tornadoes 1.1 | Both default to block ID 210 |
| MiddleAgesMod 1.2.2 / Transformers 1.3 | Both default to block ID 201 |
| MiddleAgesMod 1.2.2 / Trinia unversioned | Both default to block ID 210-211 |
| MiddleAgesMod 1.2.2 / Tropicraft 3.0.5 | Both default to block ID 210-211 |
| MiddleAgesMod 1.2.2 / UsefulChest 1.3.8 | Both default to block ID 201 |
| MiddleAgesMod 1.2.2 / VariationTorch 1.0.0 | Both default to block ID 211-212 |
| MiddleAgesMod 1.2.2 / Xtra Food 1.0.5 | Both default to block ID 201-205 |
| Millénaire 2.5.1 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| Millénaire 2.5.1 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| Millénaire 2.5.1 / Shelf r1 | Both default to block ID 180 |
| Millénaire 2.5.1 / Shelf r2 | Both default to block ID 180 |
| Millénaire 2.5.1 / Simpleores 2 | Both default to block ID 180-184 |
| Millénaire 2.5.1 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Millénaire 2.5.1 / The Eternal Frost Mod 1.2 | Both default to block ID 180-186 |
| Millénaire 2.5.1 / The Spider Queen 5.4 | Both default to block ID 180-186 |
| Millénaire 2.5.1 / TrapCraft 1.03 | Both default to block ID 184-186 |
| Millénaire 2.5.1 / Undead 0.4 | Both default to block ID 180 |
| Millénaire 2.5.1 / Undead 0.5 | Both default to block ID 180, 182 |
| Millénaire 2.5.1 / Undead 04 | Both default to block ID 180 |
| Millénaire 2.5.1 / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| Millénaire 2.5.1 / UsefulCrafts 1.4 | Both default to block ID 185 |
| Millénaire 2.5.1 / Weaponizer rv4.1 | Both default to block ID 180-186 |
| Millénaire 2.5.2 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| Millénaire 2.5.2 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| Millénaire 2.5.2 / Shelf r1 | Both default to block ID 180 |
| Millénaire 2.5.2 / Shelf r2 | Both default to block ID 180 |
| Millénaire 2.5.2 / Simpleores 2 | Both default to block ID 180-184 |
| Millénaire 2.5.2 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Millénaire 2.5.2 / The Eternal Frost Mod 1.2 | Both default to block ID 180-186 |
| Millénaire 2.5.2 / The Spider Queen 5.4 | Both default to block ID 180-186 |
| Millénaire 2.5.2 / TrapCraft 1.03 | Both default to block ID 184-186 |
| Millénaire 2.5.2 / Undead 0.4 | Both default to block ID 180 |
| Millénaire 2.5.2 / Undead 0.5 | Both default to block ID 180, 182 |
| Millénaire 2.5.2 / Undead 04 | Both default to block ID 180 |
| Millénaire 2.5.2 / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| Millénaire 2.5.2 / UsefulCrafts 1.4 | Both default to block ID 185 |
| Millénaire 2.5.2 / Weaponizer rv4.1 | Both default to block ID 180-186 |
| Millénaire 2.5.3 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| Millénaire 2.5.3 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| Millénaire 2.5.3 / Shelf r1 | Both default to block ID 180 |
| Millénaire 2.5.3 / Shelf r2 | Both default to block ID 180 |
| Millénaire 2.5.3 / Simpleores 2 | Both default to block ID 180-184 |
| Millénaire 2.5.3 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Millénaire 2.5.3 / The Eternal Frost Mod 1.2 | Both default to block ID 180-186 |
| Millénaire 2.5.3 / The Spider Queen 5.4 | Both default to block ID 180-186 |
| Millénaire 2.5.3 / TrapCraft 1.03 | Both default to block ID 184-186 |
| Millénaire 2.5.3 / Undead 0.4 | Both default to block ID 180 |
| Millénaire 2.5.3 / Undead 0.5 | Both default to block ID 180, 182 |
| Millénaire 2.5.3 / Undead 04 | Both default to block ID 180 |
| Millénaire 2.5.3 / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| Millénaire 2.5.3 / UsefulCrafts 1.4 | Both default to block ID 185 |
| Millénaire 2.5.3 / Weaponizer rv4.1 | Both default to block ID 180-186 |
| Millénaire 2.5.4 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| Millénaire 2.5.4 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| Millénaire 2.5.4 / Shelf r1 | Both default to block ID 180 |
| Millénaire 2.5.4 / Shelf r2 | Both default to block ID 180 |
| Millénaire 2.5.4 / Simpleores 2 | Both default to block ID 180-184 |
| Millénaire 2.5.4 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Millénaire 2.5.4 / The Eternal Frost Mod 1.2 | Both default to block ID 180-186 |
| Millénaire 2.5.4 / The Spider Queen 5.4 | Both default to block ID 180-186 |
| Millénaire 2.5.4 / TrapCraft 1.03 | Both default to block ID 184-186 |
| Millénaire 2.5.4 / Undead 0.4 | Both default to block ID 180 |
| Millénaire 2.5.4 / Undead 0.5 | Both default to block ID 180, 182 |
| Millénaire 2.5.4 / Undead 04 | Both default to block ID 180 |
| Millénaire 2.5.4 / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| Millénaire 2.5.4 / UsefulCrafts 1.4 | Both default to block ID 185 |
| Millénaire 2.5.4 / Weaponizer rv4.1 | Both default to block ID 180-186 |
| Millénaire 2.5.5 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| Millénaire 2.5.5 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| Millénaire 2.5.5 / Shelf r1 | Both default to block ID 180 |
| Millénaire 2.5.5 / Shelf r2 | Both default to block ID 180 |
| Millénaire 2.5.5 / Simpleores 2 | Both default to block ID 180-184 |
| Millénaire 2.5.5 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Millénaire 2.5.5 / The Eternal Frost Mod 1.2 | Both default to block ID 180-186 |
| Millénaire 2.5.5 / The Spider Queen 5.4 | Both default to block ID 180-186 |
| Millénaire 2.5.5 / TrapCraft 1.03 | Both default to block ID 184-186 |
| Millénaire 2.5.5 / Undead 0.4 | Both default to block ID 180 |
| Millénaire 2.5.5 / Undead 0.5 | Both default to block ID 180, 182 |
| Millénaire 2.5.5 / Undead 04 | Both default to block ID 180 |
| Millénaire 2.5.5 / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| Millénaire 2.5.5 / UsefulCrafts 1.4 | Both default to block ID 185 |
| Millénaire 2.5.5 / Weaponizer rv4.1 | Both default to block ID 180-186 |
| Millénaire 2.5.7 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| Millénaire 2.5.7 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| Millénaire 2.5.7 / Shelf r1 | Both default to block ID 180 |
| Millénaire 2.5.7 / Shelf r2 | Both default to block ID 180 |
| Millénaire 2.5.7 / Simpleores 2 | Both default to block ID 180-184 |
| Millénaire 2.5.7 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Millénaire 2.5.7 / The Eternal Frost Mod 1.2 | Both default to block ID 180-186 |
| Millénaire 2.5.7 / The Spider Queen 5.4 | Both default to block ID 180-186 |
| Millénaire 2.5.7 / TrapCraft 1.03 | Both default to block ID 184-186 |
| Millénaire 2.5.7 / Undead 0.4 | Both default to block ID 180 |
| Millénaire 2.5.7 / Undead 0.5 | Both default to block ID 180, 182 |
| Millénaire 2.5.7 / Undead 04 | Both default to block ID 180 |
| Millénaire 2.5.7 / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| Millénaire 2.5.7 / UsefulCrafts 1.4 | Both default to block ID 185 |
| Millénaire 2.5.7 / Weaponizer rv4.1 | Both default to block ID 180-186 |
| Millénaire 2.5.8 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| Millénaire 2.5.8 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| Millénaire 2.5.8 / Shelf r1 | Both default to block ID 180 |
| Millénaire 2.5.8 / Shelf r2 | Both default to block ID 180 |
| Millénaire 2.5.8 / Simpleores 2 | Both default to block ID 180-184 |
| Millénaire 2.5.8 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Millénaire 2.5.8 / The Eternal Frost Mod 1.2 | Both default to block ID 180-186 |
| Millénaire 2.5.8 / The Spider Queen 5.4 | Both default to block ID 180-186 |
| Millénaire 2.5.8 / TrapCraft 1.03 | Both default to block ID 184-186 |
| Millénaire 2.5.8 / Undead 0.4 | Both default to block ID 180 |
| Millénaire 2.5.8 / Undead 0.5 | Both default to block ID 180, 182 |
| Millénaire 2.5.8 / Undead 04 | Both default to block ID 180 |
| Millénaire 2.5.8 / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| Millénaire 2.5.8 / UsefulCrafts 1.4 | Both default to block ID 185 |
| Millénaire 2.5.8 / Weaponizer rv4.1 | Both default to block ID 180-186 |
| Millénaire 2.5.9 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| Millénaire 2.5.9 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| Millénaire 2.5.9 / Shelf r1 | Both default to block ID 180 |
| Millénaire 2.5.9 / Shelf r2 | Both default to block ID 180 |
| Millénaire 2.5.9 / Simpleores 2 | Both default to block ID 180-184 |
| Millénaire 2.5.9 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Millénaire 2.5.9 / The Eternal Frost Mod 1.2 | Both default to block ID 180-186 |
| Millénaire 2.5.9 / The Spider Queen 5.4 | Both default to block ID 180-186 |
| Millénaire 2.5.9 / TrapCraft 1.03 | Both default to block ID 184-186 |
| Millénaire 2.5.9 / Undead 0.4 | Both default to block ID 180 |
| Millénaire 2.5.9 / Undead 0.5 | Both default to block ID 180, 182 |
| Millénaire 2.5.9 / Undead 04 | Both default to block ID 180 |
| Millénaire 2.5.9 / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| Millénaire 2.5.9 / UsefulCrafts 1.4 | Both default to block ID 185 |
| Millénaire 2.5.9 / Weaponizer rv4.1 | Both default to block ID 180-186 |
| Millénaire 2.6 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| Millénaire 2.6 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| Millénaire 2.6 / Shelf r1 | Both default to block ID 180 |
| Millénaire 2.6 / Shelf r2 | Both default to block ID 180 |
| Millénaire 2.6 / Simpleores 2 | Both default to block ID 180-184 |
| Millénaire 2.6 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Millénaire 2.6 / The Eternal Frost Mod 1.2 | Both default to block ID 180-186 |
| Millénaire 2.6 / The Spider Queen 5.4 | Both default to block ID 180-186 |
| Millénaire 2.6 / TrapCraft 1.03 | Both default to block ID 184-186 |
| Millénaire 2.6 / Undead 0.4 | Both default to block ID 180 |
| Millénaire 2.6 / Undead 0.5 | Both default to block ID 180, 182 |
| Millénaire 2.6 / Undead 04 | Both default to block ID 180 |
| Millénaire 2.6 / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| Millénaire 2.6 / UsefulCrafts 1.4 | Both default to block ID 185 |
| Millénaire 2.6 / Weaponizer rv4.1 | Both default to block ID 180-186 |
| Millénaire 2.6.1 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| Millénaire 2.6.1 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| Millénaire 2.6.1 / Shelf r1 | Both default to block ID 180 |
| Millénaire 2.6.1 / Shelf r2 | Both default to block ID 180 |
| Millénaire 2.6.1 / Simpleores 2 | Both default to block ID 180-184 |
| Millénaire 2.6.1 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Millénaire 2.6.1 / The Eternal Frost Mod 1.2 | Both default to block ID 180-186 |
| Millénaire 2.6.1 / The Spider Queen 5.4 | Both default to block ID 180-186 |
| Millénaire 2.6.1 / TrapCraft 1.03 | Both default to block ID 184-186 |
| Millénaire 2.6.1 / Undead 0.4 | Both default to block ID 180 |
| Millénaire 2.6.1 / Undead 0.5 | Both default to block ID 180, 182 |
| Millénaire 2.6.1 / Undead 04 | Both default to block ID 180 |
| Millénaire 2.6.1 / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| Millénaire 2.6.1 / UsefulCrafts 1.4 | Both default to block ID 185 |
| Millénaire 2.6.1 / Weaponizer rv4.1 | Both default to block ID 180-186 |
| Millénaire 2.7 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| Millénaire 2.7 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| Millénaire 2.7 / Shelf r1 | Both default to block ID 180 |
| Millénaire 2.7 / Shelf r2 | Both default to block ID 180 |
| Millénaire 2.7 / Simpleores 2 | Both default to block ID 180-184 |
| Millénaire 2.7 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Millénaire 2.7 / The Eternal Frost Mod 1.2 | Both default to block ID 180-186 |
| Millénaire 2.7 / The Spider Queen 5.4 | Both default to block ID 180-186 |
| Millénaire 2.7 / TrapCraft 1.03 | Both default to block ID 184-186 |
| Millénaire 2.7 / Undead 0.4 | Both default to block ID 180 |
| Millénaire 2.7 / Undead 0.5 | Both default to block ID 180, 182 |
| Millénaire 2.7 / Undead 04 | Both default to block ID 180 |
| Millénaire 2.7 / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| Millénaire 2.7 / UsefulCrafts 1.4 | Both default to block ID 185 |
| Millénaire 2.7 / Weaponizer rv4.1 | Both default to block ID 180-186 |
| Millénaire 2.7.1 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| Millénaire 2.7.1 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| Millénaire 2.7.1 / Shelf r1 | Both default to block ID 180 |
| Millénaire 2.7.1 / Shelf r2 | Both default to block ID 180 |
| Millénaire 2.7.1 / Simpleores 2 | Both default to block ID 180-184 |
| Millénaire 2.7.1 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Millénaire 2.7.1 / The Eternal Frost Mod 1.2 | Both default to block ID 180-186 |
| Millénaire 2.7.1 / The Spider Queen 5.4 | Both default to block ID 180-186 |
| Millénaire 2.7.1 / TrapCraft 1.03 | Both default to block ID 184-186 |
| Millénaire 2.7.1 / Undead 0.4 | Both default to block ID 180 |
| Millénaire 2.7.1 / Undead 0.5 | Both default to block ID 180, 182 |
| Millénaire 2.7.1 / Undead 04 | Both default to block ID 180 |
| Millénaire 2.7.1 / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| Millénaire 2.7.1 / UsefulCrafts 1.4 | Both default to block ID 185 |
| Millénaire 2.7.1 / Weaponizer rv4.1 | Both default to block ID 180-186 |
| Millénaire 2.7.2 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| Millénaire 2.7.2 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| Millénaire 2.7.2 / Shelf r1 | Both default to block ID 180 |
| Millénaire 2.7.2 / Shelf r2 | Both default to block ID 180 |
| Millénaire 2.7.2 / Simpleores 2 | Both default to block ID 180-184 |
| Millénaire 2.7.2 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Millénaire 2.7.2 / The Eternal Frost Mod 1.2 | Both default to block ID 180-186 |
| Millénaire 2.7.2 / The Spider Queen 5.4 | Both default to block ID 180-186 |
| Millénaire 2.7.2 / TrapCraft 1.03 | Both default to block ID 184-186 |
| Millénaire 2.7.2 / Undead 0.4 | Both default to block ID 180 |
| Millénaire 2.7.2 / Undead 0.5 | Both default to block ID 180, 182 |
| Millénaire 2.7.2 / Undead 04 | Both default to block ID 180 |
| Millénaire 2.7.2 / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| Millénaire 2.7.2 / UsefulCrafts 1.4 | Both default to block ID 185 |
| Millénaire 2.7.2 / Weaponizer rv4.1 | Both default to block ID 180-186 |
| Millénaire 2.7.3 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| Millénaire 2.7.3 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| Millénaire 2.7.3 / Shelf r1 | Both default to block ID 180 |
| Millénaire 2.7.3 / Shelf r2 | Both default to block ID 180 |
| Millénaire 2.7.3 / Simpleores 2 | Both default to block ID 180-184 |
| Millénaire 2.7.3 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Millénaire 2.7.3 / The Eternal Frost Mod 1.2 | Both default to block ID 180-186 |
| Millénaire 2.7.3 / The Spider Queen 5.4 | Both default to block ID 180-186 |
| Millénaire 2.7.3 / TrapCraft 1.03 | Both default to block ID 184-186 |
| Millénaire 2.7.3 / Undead 0.4 | Both default to block ID 180 |
| Millénaire 2.7.3 / Undead 0.5 | Both default to block ID 180, 182 |
| Millénaire 2.7.3 / Undead 04 | Both default to block ID 180 |
| Millénaire 2.7.3 / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| Millénaire 2.7.3 / UsefulCrafts 1.4 | Both default to block ID 185 |
| Millénaire 2.7.3 / Weaponizer rv4.1 | Both default to block ID 180-186 |
| Millénaire 2.7.4 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| Millénaire 2.7.4 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| Millénaire 2.7.4 / Shelf r1 | Both default to block ID 180 |
| Millénaire 2.7.4 / Shelf r2 | Both default to block ID 180 |
| Millénaire 2.7.4 / Simpleores 2 | Both default to block ID 180-184 |
| Millénaire 2.7.4 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Millénaire 2.7.4 / The Eternal Frost Mod 1.2 | Both default to block ID 180-186 |
| Millénaire 2.7.4 / The Spider Queen 5.4 | Both default to block ID 180-186 |
| Millénaire 2.7.4 / TrapCraft 1.03 | Both default to block ID 184-186 |
| Millénaire 2.7.4 / Undead 0.4 | Both default to block ID 180 |
| Millénaire 2.7.4 / Undead 0.5 | Both default to block ID 180, 182 |
| Millénaire 2.7.4 / Undead 04 | Both default to block ID 180 |
| Millénaire 2.7.4 / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| Millénaire 2.7.4 / UsefulCrafts 1.4 | Both default to block ID 185 |
| Millénaire 2.7.4 / Weaponizer rv4.1 | Both default to block ID 180-186 |
| Millénaire 2.7.5 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| Millénaire 2.7.5 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| Millénaire 2.7.5 / Shelf r1 | Both default to block ID 180 |
| Millénaire 2.7.5 / Shelf r2 | Both default to block ID 180 |
| Millénaire 2.7.5 / Simpleores 2 | Both default to block ID 180-184 |
| Millénaire 2.7.5 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Millénaire 2.7.5 / The Eternal Frost Mod 1.2 | Both default to block ID 180-186 |
| Millénaire 2.7.5 / The Spider Queen 5.4 | Both default to block ID 180-186 |
| Millénaire 2.7.5 / TrapCraft 1.03 | Both default to block ID 184-186 |
| Millénaire 2.7.5 / Undead 0.4 | Both default to block ID 180 |
| Millénaire 2.7.5 / Undead 0.5 | Both default to block ID 180, 182 |
| Millénaire 2.7.5 / Undead 04 | Both default to block ID 180 |
| Millénaire 2.7.5 / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| Millénaire 2.7.5 / UsefulCrafts 1.4 | Both default to block ID 185 |
| Millénaire 2.7.5 / Weaponizer rv4.1 | Both default to block ID 180-186 |
| Millénaire 2.7.6 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| Millénaire 2.7.6 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| Millénaire 2.7.6 / Shelf r1 | Both default to block ID 180 |
| Millénaire 2.7.6 / Shelf r2 | Both default to block ID 180 |
| Millénaire 2.7.6 / Simpleores 2 | Both default to block ID 180-184 |
| Millénaire 2.7.6 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Millénaire 2.7.6 / The Eternal Frost Mod 1.2 | Both default to block ID 180-186 |
| Millénaire 2.7.6 / The Spider Queen 5.4 | Both default to block ID 180-186 |
| Millénaire 2.7.6 / TrapCraft 1.03 | Both default to block ID 184-186 |
| Millénaire 2.7.6 / Undead 0.4 | Both default to block ID 180 |
| Millénaire 2.7.6 / Undead 0.5 | Both default to block ID 180, 182 |
| Millénaire 2.7.6 / Undead 04 | Both default to block ID 180 |
| Millénaire 2.7.6 / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| Millénaire 2.7.6 / UsefulCrafts 1.4 | Both default to block ID 185 |
| Millénaire 2.7.6 / Weaponizer rv4.1 | Both default to block ID 180-186 |
| Millénaire 2.7.7 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| Millénaire 2.7.7 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| Millénaire 2.7.7 / Shelf r1 | Both default to block ID 180 |
| Millénaire 2.7.7 / Shelf r2 | Both default to block ID 180 |
| Millénaire 2.7.7 / Simpleores 2 | Both default to block ID 180-184 |
| Millénaire 2.7.7 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Millénaire 2.7.7 / The Eternal Frost Mod 1.2 | Both default to block ID 180-186 |
| Millénaire 2.7.7 / The Spider Queen 5.4 | Both default to block ID 180-186 |
| Millénaire 2.7.7 / TrapCraft 1.03 | Both default to block ID 184-186 |
| Millénaire 2.7.7 / Undead 0.4 | Both default to block ID 180 |
| Millénaire 2.7.7 / Undead 0.5 | Both default to block ID 180, 182 |
| Millénaire 2.7.7 / Undead 04 | Both default to block ID 180 |
| Millénaire 2.7.7 / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| Millénaire 2.7.7 / UsefulCrafts 1.4 | Both default to block ID 185 |
| Millénaire 2.7.7 / Weaponizer rv4.1 | Both default to block ID 180-186 |
| Millénaire 2.7.8 / PlantOres Mod 1.7 | Both default to block ID 180-186 |
| Millénaire 2.7.8 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| Millénaire 2.7.8 / Shelf r1 | Both default to block ID 180 |
| Millénaire 2.7.8 / Shelf r2 | Both default to block ID 180 |
| Millénaire 2.7.8 / Simpleores 2 | Both default to block ID 180-184 |
| Millénaire 2.7.8 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Millénaire 2.7.8 / The Eternal Frost Mod 1.2 | Both default to block ID 180-186 |
| Millénaire 2.7.8 / The Spider Queen 5.4 | Both default to block ID 180-186 |
| Millénaire 2.7.8 / TrapCraft 1.03 | Both default to block ID 184-186 |
| Millénaire 2.7.8 / Undead 0.4 | Both default to block ID 180 |
| Millénaire 2.7.8 / Undead 0.5 | Both default to block ID 180, 182 |
| Millénaire 2.7.8 / Undead 04 | Both default to block ID 180 |
| Millénaire 2.7.8 / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| Millénaire 2.7.8 / UsefulCrafts 1.4 | Both default to block ID 185 |
| Millénaire 2.7.8 / Weaponizer rv4.1 | Both default to block ID 180-186 |
| Mine & Blade: Battlegear 1.0.5.3-mc1.6.4 / Small Boats 0.10.6 | Both default to item ID 26201, 26203 |
| MineChem 1 / MinecraftExtra unversioned | Both default to item ID 3257 |
| MineChem 1 / Pokemobs 0.3.1 | Both default to item ID 3258-3260 |
| MineChem 1 / Pokemobs 0.3.2 | Both default to item ID 3258-3260 |
| MineChem 1 / Pokemobs 0.6 | Both default to item ID 3256-3258 |
| MineChem 1 / Pokemobs 5 | Both default to item ID 3258 |
| MineChem 1 / Solar Apocalypse 3.5 | Both default to block ID 253 |
| MineChem 1 / Triassicraft 6 | Both default to item ID 3256-3260 |
| MineChem 1 / Trinia unversioned | Both default to block ID 253 |
| MineChem 1 / Weaponizer rv4.1 | Both default to item ID 509 |
| MineChem 1.6 / MinecraftExtra unversioned | Both default to item ID 3257 |
| MineChem 1.6 / Pokemobs 0.3.1 | Both default to item ID 3258-3260 |
| MineChem 1.6 / Pokemobs 0.3.2 | Both default to item ID 3258-3260 |
| MineChem 1.6 / Pokemobs 0.6 | Both default to item ID 3256-3258 |
| MineChem 1.6 / Pokemobs 5 | Both default to item ID 3258 |
| MineChem 1.6 / Solar Apocalypse 3.5 | Both default to block ID 253 |
| MineChem 1.6 / Triassicraft 6 | Both default to item ID 3256-3260 |
| MineChem 1.6 / Trinia unversioned | Both default to block ID 253 |
| MineChem 1.6 / Weaponizer rv4.1 | Both default to item ID 509 |
| MineColony rc19 / TerraFirmaCraft b2-build48g | Both default to block ID 106 |
| MineColony rc20 / OptiFine 1.2.5-hd-c6 | Both contain Minecraft class nl; whichever is installed last wins |
| MineColony rc20 / OptiFine 6 | Both contain Minecraft class nl; whichever is installed last wins |
| MineColony rc20 / OptiFine unversioned | Both contain Minecraft class nl; whichever is installed last wins |
| MineColony rc20 / TerraFirmaCraft b2-build48g | Both default to block ID 106 |
| Minecraft Forge 3.3.8.152 / Mo Books 1.00 | Replaces Forge's copy of Minecraft class dq, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Mo' Zombies 2.0.2 | Replaces Forge's copy of Minecraft class aao, km, sd, yr, yw, zp, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / ModernLeafDecay unversioned | Replaces Forge's copy of Minecraft class uf, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Risugami's ModLoader unversioned | Replaces Forge's copy of Minecraft class adl, ahg, ahu, ahy, ajv, alb, alj, amn, fq, ko, uu, vl, vx, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / ModLoaderMP 1 | Replaces Forge's copy of Minecraft class adl, mm, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / More Pistons 0.9.6 | Replaces Forge's copy of Minecraft class abc, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / More Pistons 0.9.9 | Replaces Forge's copy of Minecraft class abc, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / More Pistons 1.0 | Replaces Forge's copy of Minecraft class abc, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / More Spawn Eggs unversioned | Replaces Forge's copy of Minecraft class aao, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / MoreCreative 2.5 | Replaces Forge's copy of Minecraft class aff, net/minecraft/client/Minecraft, os, rk, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / MoreOres 2 | Replaces Forge's copy of Minecraft class yr, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Museraes Tweaks unversioned | Replaces Forge's copy of Minecraft class ame, cu, fq, jg, rr, uf, yw, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Mystcraft 0.8.6b-forge-3.3.7.135 | Replaces Forge's copy of Minecraft class alb, fq, fr, os, ra, xd, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Mystcraft 0.8.6b-other-build | Replaces Forge's copy of Minecraft class alb, fq, fr, os, ra, xd, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Mystcraft 0.9.1.02 | Replaces Forge's copy of Minecraft class aia, alb, fq, fr, gi, jg, km, mm, mn, os, ra, tw, xd, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / NiceGUI Latest unversioned | Replaces Forge's copy of Minecraft class xt, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / OptiFine 1.2.5-hd-c6 | Replaces Forge's copy of Minecraft class aaw, acq, adz, ct, l, lr, vl, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / OptiFine 6 | Replaces Forge's copy of Minecraft class aaw, acq, adz, ct, l, lr, vl, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / OptiFine unversioned | Replaces Forge's copy of Minecraft class aaw, acq, adz, ct, l, lr, vl, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Original Chests Mod unversioned | Replaces Forge's copy of Minecraft class ach, sn, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Original Main Menu Background Mod unversioned | Replaces Forge's copy of Minecraft class xt, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Pigman Mod unversioned | Replaces Forge's copy of Minecraft class aao, os, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Player API render-1.4 | Replaces Forge's copy of Minecraft class we, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / RanaCraft 11 | Replaces Forge's copy of Minecraft class uf, we, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Rei's Minimap 3.0-04 | Replaces Forge's copy of Minecraft class aiy, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Rei's Minimap 3.2-04 | Replaces Forge's copy of Minecraft class aiy, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Rei's Minimap 3.2-05 | Replaces Forge's copy of Minecraft class aiy, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Render Player API 1.3 | Replaces Forge's copy of Minecraft class we, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / RepairMyItems 1.3 | Replaces Forge's copy of Minecraft class ahg, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / robotobloks' Realistic Sky Mod unversioned-1.2.5 | Replaces Forge's copy of Minecraft class l, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Sandbox 3.2 | Replaces Forge's copy of Minecraft class ko, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / SimpleGuns 7.0 | Replaces Forge's copy of Minecraft class lr, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Smart Moving 9.5 | Replaces Forge's copy of Minecraft class adl, ki, net/minecraft/client/Minecraft, rk, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Snow Golem 1.0 | Replaces Forge's copy of Minecraft class afm, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Stepup unversioned | Replaces Forge's copy of Minecraft class acq, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Telescope v5.3 | Replaces Forge's copy of Minecraft class lr, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / TerraFirmaCraft b2-build48g | Replaces Forge's copy of Minecraft class alb, ama, vx, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / ThiccChests unversioned | Replaces Forge's copy of Minecraft class sn, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / ThrowableSlimeballs unversioned | Replaces Forge's copy of Minecraft class aao, acq, ahu, yr, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Torches Everywhere unversioned | Replaces Forge's copy of Minecraft class pt, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Tornadoes 1.0 | Replaces Forge's copy of Minecraft class sd, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Tree Harvest Tweaks unversioned | Replaces Forge's copy of Minecraft class pp, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Tropicraft 3.0.5 | Replaces Forge's copy of Minecraft class lr, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / UseCount unversioned | Replaces Forge's copy of Minecraft class tw, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / UsefulCrafts 1.4 | Replaces Forge's copy of Minecraft class aao, alj, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / UsefulPlus unversioned | Replaces Forge's copy of Minecraft class aiy, pb, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / VillageInfo unversioned | Replaces Forge's copy of Minecraft class aiy, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / WASTELAND MOD unversioned | Replaces Forge's copy of Minecraft class ahy, alb, dq, sb, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Wedge 0.3.0 | Replaces Forge's copy of Minecraft class ms, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Well Dungeons unversioned | Replaces Forge's copy of Minecraft class qx, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / WMLLStable 21125 | Replaces Forge's copy of Minecraft class aiy, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / World Downloader Mod by Nairol unversioned | Replaces Forge's copy of Minecraft class ack, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / World Tweaks 1.2.5 | Replaces Forge's copy of Minecraft class ki, lg, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / World Tweaks 2 | Replaces Forge's copy of Minecraft class agh, ha, ki, lg, sb, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / World Tweaks unversioned | Replaces Forge's copy of Minecraft class ha, sb, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Zeppelin 0.31 | Replaces Forge's copy of Minecraft class oz, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / ZombieCraft unversioned | Replaces Forge's copy of Minecraft class acq, yr, yw, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Mo Books 1.00 | Replaces Forge's copy of Minecraft class dq, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Mo' Zombies 2.0.2 | Replaces Forge's copy of Minecraft class aao, km, sd, yr, yw, zp, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / ModernLeafDecay unversioned | Replaces Forge's copy of Minecraft class uf, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Risugami's ModLoader unversioned | Replaces Forge's copy of Minecraft class adl, ahg, ahu, ahy, ajv, alb, alj, amn, fq, ko, uu, vl, vx, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / ModLoaderMP 1 | Replaces Forge's copy of Minecraft class adl, mm, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / More Pistons 0.9.6 | Replaces Forge's copy of Minecraft class abc, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / More Pistons 0.9.9 | Replaces Forge's copy of Minecraft class abc, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / More Pistons 1.0 | Replaces Forge's copy of Minecraft class abc, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / More Spawn Eggs unversioned | Replaces Forge's copy of Minecraft class aao, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / MoreCreative 2.5 | Replaces Forge's copy of Minecraft class aff, net/minecraft/client/Minecraft, os, rk, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / MoreOres 2 | Replaces Forge's copy of Minecraft class yr, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Museraes Tweaks unversioned | Replaces Forge's copy of Minecraft class ame, cu, fq, jg, rr, uf, yw, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Mystcraft 0.8.6b-forge-3.3.7.135 | Replaces Forge's copy of Minecraft class alb, fq, fr, os, ra, xd, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Mystcraft 0.8.6b-other-build | Replaces Forge's copy of Minecraft class alb, fq, fr, os, ra, xd, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Mystcraft 0.9.1.02 | Replaces Forge's copy of Minecraft class aia, alb, fq, fr, gi, jg, km, mm, mn, os, ra, tw, xd, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / NiceGUI Latest unversioned | Replaces Forge's copy of Minecraft class xt, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / OptiFine 1.2.5-hd-c6 | Replaces Forge's copy of Minecraft class aaw, acq, adz, ct, l, lr, vl, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / OptiFine 6 | Replaces Forge's copy of Minecraft class aaw, acq, adz, ct, l, lr, vl, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / OptiFine unversioned | Replaces Forge's copy of Minecraft class aaw, acq, adz, ct, l, lr, vl, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Original Chests Mod unversioned | Replaces Forge's copy of Minecraft class ach, sn, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Original Main Menu Background Mod unversioned | Replaces Forge's copy of Minecraft class xt, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Pigman Mod unversioned | Replaces Forge's copy of Minecraft class aao, os, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Player API render-1.4 | Replaces Forge's copy of Minecraft class we, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / RanaCraft 11 | Replaces Forge's copy of Minecraft class uf, we, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Rei's Minimap 3.0-04 | Replaces Forge's copy of Minecraft class aiy, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Rei's Minimap 3.2-04 | Replaces Forge's copy of Minecraft class aiy, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Rei's Minimap 3.2-05 | Replaces Forge's copy of Minecraft class aiy, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Render Player API 1.3 | Replaces Forge's copy of Minecraft class we, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / RepairMyItems 1.3 | Replaces Forge's copy of Minecraft class ahg, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / robotobloks' Realistic Sky Mod unversioned-1.2.5 | Replaces Forge's copy of Minecraft class l, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Sandbox 3.2 | Replaces Forge's copy of Minecraft class ko, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / SimpleGuns 7.0 | Replaces Forge's copy of Minecraft class lr, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Smart Moving 9.5 | Replaces Forge's copy of Minecraft class adl, ki, net/minecraft/client/Minecraft, rk, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Snow Golem 1.0 | Replaces Forge's copy of Minecraft class afm, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Stepup unversioned | Replaces Forge's copy of Minecraft class acq, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Telescope v5.3 | Replaces Forge's copy of Minecraft class lr, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / TerraFirmaCraft b2-build48g | Replaces Forge's copy of Minecraft class alb, ama, vx, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / ThiccChests unversioned | Replaces Forge's copy of Minecraft class sn, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / ThrowableSlimeballs unversioned | Replaces Forge's copy of Minecraft class aao, acq, ahu, yr, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Torches Everywhere unversioned | Replaces Forge's copy of Minecraft class pt, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Tornadoes 1.0 | Replaces Forge's copy of Minecraft class sd, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Tree Harvest Tweaks unversioned | Replaces Forge's copy of Minecraft class pp, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Tropicraft 3.0.5 | Replaces Forge's copy of Minecraft class lr, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / UseCount unversioned | Replaces Forge's copy of Minecraft class tw, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / UsefulCrafts 1.4 | Replaces Forge's copy of Minecraft class aao, alj, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / UsefulPlus unversioned | Replaces Forge's copy of Minecraft class aiy, pb, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / VillageInfo unversioned | Replaces Forge's copy of Minecraft class aiy, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / WASTELAND MOD unversioned | Replaces Forge's copy of Minecraft class ahy, alb, dq, sb, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Wedge 0.3.0 | Replaces Forge's copy of Minecraft class ms, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Well Dungeons unversioned | Replaces Forge's copy of Minecraft class qx, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / WMLLStable 21125 | Replaces Forge's copy of Minecraft class aiy, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / World Downloader Mod by Nairol unversioned | Replaces Forge's copy of Minecraft class ack, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / World Tweaks 1.2.5 | Replaces Forge's copy of Minecraft class ki, lg, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / World Tweaks 2 | Replaces Forge's copy of Minecraft class agh, ha, ki, lg, sb, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / World Tweaks unversioned | Replaces Forge's copy of Minecraft class ha, sb, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Zeppelin 0.31 | Replaces Forge's copy of Minecraft class oz, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / ZombieCraft unversioned | Replaces Forge's copy of Minecraft class acq, yr, yw, so it goes in after Forge and may undo part of it |
| Minecraft Forge 6.6.2.534-mc1.4.7 / More Pistons unversioned-mc1.4.7 | Replaces Forge's copy of Minecraft class alr, amx, aoa, so it goes in after Forge and may undo part of it |
| Minecraft Forge 6.6.2.534-mc1.4.7 / Not Enough Items 1.4.7.4-mc1.4.7 | Replaces Forge's copy of Minecraft class avf, so it goes in after Forge and may undo part of it |
| MinecraftExtra unversioned / MoreBlocksMod unversioned | Both default to block ID 160 |
| MinecraftExtra unversioned / MoreThenEnough 0.5 | Both default to item ID 2341-2342, 2345 |
| MinecraftExtra unversioned / Obsidian items unversioned | Both default to item ID 2341 |
| MinecraftExtra unversioned / Particleman 1.4 | Both default to block ID 160 |
| MinecraftExtra unversioned / Pokemobs 0.6 | Both default to item ID 3257, 3266 |
| MinecraftExtra unversioned / Pokemobs 5 | Both default to item ID 3266 |
| MinecraftExtra unversioned / Rainbow Items unversioned | Both default to item ID 2341 |
| MinecraftExtra unversioned / RunningPad unversioned | Both default to block ID 160 |
| MinecraftExtra unversioned / Steel Mod unversioned | Both default to item ID 2341 |
| MinecraftExtra unversioned / Toomuchtnt 1.1 | Both default to block ID 160 |
| MinecraftExtra unversioned / Trampoline Mod 1.8-by | Both default to block ID 160 |
| MinecraftExtra unversioned / Triassicraft 6 | Both default to item ID 3257 |
| MinecraftExtra unversioned / YouAreHerobrine mod 1.3 | Both default to block ID 160 |
| Minecraftminions unversioned / Minions unversioned | Both default to item ID 2783 |
| Minecraftminions unversioned / Minions unversioned | Both default to entity ID 17 |
| Minecraftminions unversioned / SDKs Mods 1 | Both default to item ID 2783 |
| Minecraftminions unversioned / Star Wars mod (Alpha) alpha-0.2.21.2.5 | Both default to entity ID 17 |
| MineFactory Reloaded 1.5.3 / More Blocks 1.0.0 | Both default to block ID 125, 129 |
| MineFactory Reloaded 1.5.3 / Ore Processing Prototype 1.0.6 | Both default to block ID 130 |
| MineFactory Reloaded 1.5.3 / Real Life unversioned | Both default to block ID 125, 129-132 |
| MineFactory Reloaded 1.5.3 / SDKs Mods 1 | Both default to block ID 130-132 |
| MineFactory Reloaded 1.5.3 / SecretRoomsMod 4.0 | Both default to block ID 125, 129-132 |
| MineFactory Reloaded 1.5.3 / SecretRoomsMod 4.0.2 | Both default to block ID 125, 129-132 |
| MineFactory Reloaded 1.5.3 / ServerSportsMod 0.7 | Both default to block ID 129-130 |
| MineFactory Reloaded 1.5.3 / Shelf unversioned | Both default to block ID 132 |
| MineFactory Reloaded 1.5.3 / Skyhouse 1.0 | Both default to block ID 125, 129 |
| MineFactory Reloaded 1.5.3 / Snail Mod 1.2.0 | Both default to block ID 125 |
| MineFactory Reloaded 1.5.3 / TheFLabsGel 3.1 | Both default to block ID 131-132 |
| MineFactory Reloaded 1.5.3 / The Twilight Forest 1.10.1 | Both default to block ID 130, 132 |
| MineFactory Reloaded 1.5.3 / The Twilight Forest 1.8.0 | Both default to block ID 130-132 |
| MineFactory Reloaded 1.5.3 / The Twilight Forest 1.9.0 | Both default to block ID 130-132 |
| MineFactory Reloaded 1.5.3-mc1.2.5 / More Blocks 1.0.0 | Both default to block ID 125, 129 |
| MineFactory Reloaded 1.5.3-mc1.2.5 / Ore Processing Prototype 1.0.6 | Both default to block ID 130 |
| MineFactory Reloaded 1.5.3-mc1.2.5 / Real Life unversioned | Both default to block ID 125, 129-132 |
| MineFactory Reloaded 1.5.3-mc1.2.5 / SDKs Mods 1 | Both default to block ID 130-132 |
| MineFactory Reloaded 1.5.3-mc1.2.5 / SecretRoomsMod 4.0 | Both default to block ID 125, 129-132 |
| MineFactory Reloaded 1.5.3-mc1.2.5 / SecretRoomsMod 4.0.2 | Both default to block ID 125, 129-132 |
| MineFactory Reloaded 1.5.3-mc1.2.5 / ServerSportsMod 0.7 | Both default to block ID 129-130 |
| MineFactory Reloaded 1.5.3-mc1.2.5 / Shelf unversioned | Both default to block ID 132 |
| MineFactory Reloaded 1.5.3-mc1.2.5 / Skyhouse 1.0 | Both default to block ID 125, 129 |
| MineFactory Reloaded 1.5.3-mc1.2.5 / Snail Mod 1.2.0 | Both default to block ID 125 |
| MineFactory Reloaded 1.5.3-mc1.2.5 / TheFLabsGel 3.1 | Both default to block ID 131-132 |
| MineFactory Reloaded 1.5.3-mc1.2.5 / The Twilight Forest 1.10.1 | Both default to block ID 130, 132 |
| MineFactory Reloaded 1.5.3-mc1.2.5 / The Twilight Forest 1.8.0 | Both default to block ID 130-132 |
| MineFactory Reloaded 1.5.3-mc1.2.5 / The Twilight Forest 1.9.0 | Both default to block ID 130-132 |
| MineFactory Reloaded 2.6.4-mc1.5.2 / The Lord of the Rings Mod beta-6.2 | Both default to item ID 12000-12035 |
| Mini Tools unversioned / More Craft unversioned | Both default to item ID 2267-2269, 2271-2272 |
| Mini Tools unversioned / Tools Plus 1.0 | Both default to item ID 2261-2262 |
| Minions unversioned / SDKs Mods 1 | Both default to item ID 2783 |
| Minions unversioned / Star Wars mod (Alpha) alpha-0.2.21.2.5 | Both default to entity ID 17 |
| Mo Books 1.00 / WASTELAND MOD unversioned | Both contain Minecraft class dq; whichever is installed last wins |
| DrZhark's Mo' Creatures 4.7.0-mc1.4.7 / SecretRoomsMod 4.5.1 | Both default to block ID 200-202 |
| DrZhark's Mo' Creatures 5.2.3-mc1.5.2 / Project Bench 1.7.5 | Both default to block ID 700 |
| Mo Gems unversioned / More Sweets unversioned | Both default to item ID 736 |
| Mo Gems unversioned / MoreBows 2 | Both default to item ID 753-758 |
| Mo Gems unversioned / MoreOres 2 | Both default to item ID 706-711, 739-740 |
| Mo Gems unversioned / NeoMelaphyre unversioned | Both default to block ID 143 |
| Mo Gems unversioned / Nether Ores 1.2.1 | Both default to block ID 140 |
| Mo Gems unversioned / Nether Ores 1.2.3 | Both default to block ID 140 |
| Mo Gems unversioned / Obsidian++ v7 1.3 | Both default to item ID 750, 753-759 |
| Mo Gems unversioned / Old Bow Mod 1.2 | Both default to item ID 656 |
| Mo Gems unversioned / Ramsbeckite 1.0 | Both default to item ID 656-660 |
| Mo Gems unversioned / RanaCraft 11 | Both default to item ID 660 |
| Mo Gems unversioned / RedPower 2 2.0p | Both default to block ID 138-149 |
| Mo Gems unversioned / RedPower 2 2.0pr5b2 | Both default to block ID 138-149 |
| Mo Gems unversioned / RedPower 2 r5b2 | Both default to block ID 138-149 |
| Mo Gems unversioned / SecretRoomsMod 4.0 | Both default to block ID 138-140 |
| Mo Gems unversioned / SecretRoomsMod 4.0.2 | Both default to block ID 138-140 |
| Mo Gems unversioned / Simpleores 2 | Both default to item ID 736-737 |
| Mo Gems unversioned / Slenderman 1.4 | Both default to item ID 756 |
| Mo Gems unversioned / SpringCoins 1.0.0 | Both default to item ID 711-713 |
| Mo Gems unversioned / Staff of Lightning unversioned | Both default to item ID 656 |
| Mo Gems unversioned / Toms Mods BlockExpansion 1.2 | Both default to item ID 757-759 |
| Mo Gems unversioned / Toomuchtnt 1.1 | Both default to block ID 140-149 |
| Mo Gems unversioned / The Twilight Forest 1.10.1 | Both default to block ID 138-139 |
| Mo Gems unversioned / The Twilight Forest 1.8.0 | Both default to block ID 138 |
| Mo Gems unversioned / The Twilight Forest 1.9.0 | Both default to block ID 138 |
| Mo Gems unversioned / UsefulCrafts 1.4 | Both default to item ID 725-732 |
| Mo Gems unversioned / Xtra Food 1.0.5 | Both default to item ID 753 |
| Mo' Zombies 2.0.2 / ModLoaderMP 1 | Both contain Minecraft class net/minecraft/server/MinecraftServer; whichever is installed last wins |
| Mo' Zombies 2.0.2 / More Spawn Eggs unversioned | Both contain Minecraft class aao; whichever is installed last wins |
| Mo' Zombies 2.0.2 / MoreCreative 2.5 | Both contain Minecraft class sr; whichever is installed last wins |
| Mo' Zombies 2.0.2 / MoreOres 2 | Both contain Minecraft class yr; whichever is installed last wins |
| Mo' Zombies 2.0.2 / Museraes Tweaks unversioned | Both contain Minecraft class kr, un, yw; whichever is installed last wins |
| Mo' Zombies 2.0.2 / Mystcraft 0.9.1.02 | Both contain Minecraft class km, net/minecraft/server/MinecraftServer, un, yy; whichever is installed last wins |
| Mo' Zombies 2.0.2 / NiceGUI Latest unversioned | Both contain Minecraft class jc; whichever is installed last wins |
| Mo' Zombies 2.0.2 / No Infinite Water (WaterNoJoin) unversioned | Both contain Minecraft class kr; whichever is installed last wins |
| Mo' Zombies 2.0.2 / OptiFine 1.2.5-hd-c6 | Both contain Minecraft class lv; whichever is installed last wins |
| Mo' Zombies 2.0.2 / OptiFine 6 | Both contain Minecraft class lv; whichever is installed last wins |
| Mo' Zombies 2.0.2 / OptiFine unversioned | Both contain Minecraft class lv; whichever is installed last wins |
| Mo' Zombies 2.0.2 / PeacefulHelper 1.0.2 | Both contain Minecraft class td; whichever is installed last wins |
| Mo' Zombies 2.0.2 / Pigman Mod unversioned | Both contain Minecraft class aao, abn; whichever is installed last wins |
| Mo' Zombies 2.0.2 / SeasonCraftory 0.8.5 | Both contain Minecraft class abn; whichever is installed last wins |
| Mo' Zombies 2.0.2 / Sign Tags unversioned | Both contain Minecraft class sc; whichever is installed last wins |
| Mo' Zombies 2.0.2 / Tall N Deep Mod unversioned | Both contain Minecraft class abn; whichever is installed last wins |
| Mo' Zombies 2.0.2 / TerraFirmaCraft b2-build48g | Both contain Minecraft class abn, kr, net/minecraft/server/MinecraftServer; whichever is installed last wins |
| Mo' Zombies 2.0.2 / ThrowableSlimeballs unversioned | Both contain Minecraft class aao, yr; whichever is installed last wins |
| Mo' Zombies 2.0.2 / TNT Cake 1.2.5 | Both contain Minecraft class ov; whichever is installed last wins |
| Mo' Zombies 2.0.2 / Tornadoes 1.0 | Both contain Minecraft class sd; whichever is installed last wins |
| Mo' Zombies 2.0.2 / UsefulCrafts 1.4 | Both contain Minecraft class aao; whichever is installed last wins |
| Mo' Zombies 2.0.2 / WASTELAND MOD unversioned | Both contain Minecraft class abn; whichever is installed last wins |
| Mo' Zombies 2.0.2 / World Downloader Mod by Nairol unversioned | Both contain Minecraft class pc; whichever is installed last wins |
| Mo' Zombies 2.0.2 / World Tweaks 2 | Both contain Minecraft class un; whichever is installed last wins |
| Mo' Zombies 2.0.2 / World Tweaks unversioned | Both contain Minecraft class un; whichever is installed last wins |
| Mo' Zombies 2.0.2 / ZombieCraft unversioned | Both contain Minecraft class yr, yw; whichever is installed last wins |
| Mo' Zombies 2.0.2 / Zombies unversioned | Both contain Minecraft class lt; whichever is installed last wins |
| Mo' Zombies 2.0.2 / Zombires unversioned | Both contain Minecraft class abn; whichever is installed last wins |
| MoAPI 9 / NiceGUI Latest unversioned | Both contain Minecraft class lb, mw; whichever is installed last wins |
| MoAPI 9 / No More Minecraft Mod 1.0.0 | Both contain Minecraft class mw; whichever is installed last wins |
| MoAPI 9 / World Downloader Mod by Nairol unversioned | Both contain Minecraft class lb; whichever is installed last wins |
| MoCobblestone 0.1 / MoMobsOres unversioned | Both default to block ID 200-202 |
| MoCobblestone 0.1 / MoreOres 2 | Both default to block ID 200-202 |
| MoCobblestone 0.1 / MoreThenEnough 0.5 | Both default to block ID 200 |
| MoCobblestone 0.1 / Ore Creepers 1.0.1 | Both default to block ID 200-202 |
| MoCobblestone 0.1 / Pokemobs 0.6 | Both default to block ID 201-202 |
| MoCobblestone 0.1 / Pokemobs 5 | Both default to block ID 200-202 |
| MoCobblestone 0.1 / Railcraft 5.3.3 | Both default to block ID 202 |
| MoCobblestone 0.1 / Railcraft 5.4.7 | Both default to block ID 202 |
| MoCobblestone 0.1 / Railcraft 5.4.7b | Both default to block ID 202 |
| MoCobblestone 0.1 / Railcraft 6.0.0pre25 | Both default to block ID 202 |
| MoCobblestone 0.1 / RingMod 2.0 | Both default to block ID 200 |
| MoCobblestone 0.1 / Seeds 1.1 | Both default to block ID 200-202 |
| MoCobblestone 0.1 / SimpleGuns 7.0 | Both default to block ID 200-202 |
| MoCobblestone 0.1 / Special Cakes unversioned | Both default to block ID 200-202 |
| MoCobblestone 0.1 / The Eternal Frost Mod 1.2 | Both default to block ID 200-202 |
| MoCobblestone 0.1 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-202 |
| MoCobblestone 0.1 / Transformers 1.3 | Both default to block ID 200-201 |
| MoCobblestone 0.1 / UsefulChest 1.3.8 | Both default to block ID 201 |
| MoCobblestone 0.1 / Wildcaves 3.0 | Both default to block ID 200 |
| MoCobblestone 0.1 / Xtra Food 1.0.5 | Both default to block ID 200-202 |
| MoCobblestone 0.1 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| ModernLeafDecay unversioned / Museraes Tweaks unversioned | Both contain Minecraft class uf; whichever is installed last wins |
| ModernLeafDecay unversioned / RanaCraft 11 | Both contain Minecraft class uf; whichever is installed last wins |
| Risugami's ModLoader unversioned / ModLoaderMP 1 | Both default to block ID 1000 |
| Risugami's ModLoader unversioned / ModLoaderMP 1 | Both contain Minecraft class adl; whichever is installed last wins |
| Risugami's ModLoader unversioned / ModLoaderMP unversioned | Both default to block ID 1000 |
| Risugami's ModLoader unversioned / More Sweets unversioned | Both default to block ID 1000 |
| Risugami's ModLoader unversioned / Museraes Tweaks unversioned | Both contain Minecraft class fq; whichever is installed last wins |
| Risugami's ModLoader unversioned / Mystcraft 0.8.6b-forge-3.3.7.135 | Both contain Minecraft class alb, fq; whichever is installed last wins |
| Risugami's ModLoader unversioned / Mystcraft 0.8.6b-other-build | Both contain Minecraft class alb, fq; whichever is installed last wins |
| Risugami's ModLoader unversioned / Mystcraft 0.9.1.02 | Both contain Minecraft class alb, fq; whichever is installed last wins |
| Risugami's ModLoader unversioned / OptiFine 1.2.5-hd-c6 | Both contain Minecraft class vl; whichever is installed last wins |
| Risugami's ModLoader unversioned / OptiFine 6 | Both contain Minecraft class vl; whichever is installed last wins |
| Risugami's ModLoader unversioned / OptiFine unversioned | Both contain Minecraft class vl; whichever is installed last wins |
| Risugami's ModLoader unversioned / RepairMyItems 1.3 | Both contain Minecraft class ahg; whichever is installed last wins |
| Risugami's ModLoader unversioned / Sandbox 3.2 | Both contain Minecraft class ko; whichever is installed last wins |
| Risugami's ModLoader unversioned / Smart Moving 9.5 | Both contain Minecraft class adl; whichever is installed last wins |
| Risugami's ModLoader unversioned / TerraFirmaCraft b2-build48g | Both contain Minecraft class alb, vx; whichever is installed last wins |
| Risugami's ModLoader unversioned / ThrowableSlimeballs unversioned | Both contain Minecraft class ahu; whichever is installed last wins |
| Risugami's ModLoader unversioned / UsefulCrafts 1.4 | Both contain Minecraft class alj; whichever is installed last wins |
| Risugami's ModLoader unversioned / WASTELAND MOD unversioned | Both contain Minecraft class ahy, alb; whichever is installed last wins |
| ModLoaderMP 1 / More Sweets unversioned | Both default to block ID 1000 |
| ModLoaderMP 1 / moreFuel 1.2.5 | Both contain Minecraft class tr; whichever is installed last wins |
| ModLoaderMP 1 / Museraes Tweaks unversioned | Both contain Minecraft class jj; whichever is installed last wins |
| ModLoaderMP 1 / Mystcraft 0.9.1.02 | Both contain Minecraft class jj, mm, mp, net/minecraft/server/MinecraftServer, xa; whichever is installed last wins |
| ModLoaderMP 1 / OptiFine 1.2.5-hd-c6 | Both contain Minecraft class hu; whichever is installed last wins |
| ModLoaderMP 1 / OptiFine 6 | Both contain Minecraft class hu; whichever is installed last wins |
| ModLoaderMP 1 / OptiFine unversioned | Both contain Minecraft class hu; whichever is installed last wins |
| ModLoaderMP 1 / Pistonable Pumpkins unversioned | Both contain Minecraft class xa; whichever is installed last wins |
| ModLoaderMP 1 / Smart Moving 9.5 | Both contain Minecraft class adl, hu; whichever is installed last wins |
| ModLoaderMP 1 / TerraFirmaCraft b2-build48g | Both contain Minecraft class net/minecraft/server/MinecraftServer; whichever is installed last wins |
| ModLoaderMP 1 / Useful Storage 1.0 | Both contain Minecraft class xa; whichever is installed last wins |
| ModLoaderMP 1 / UsefulPlus unversioned | Both contain Minecraft class jj; whichever is installed last wins |
| ModLoaderMP 1 / WASTELAND MOD unversioned | Both contain Minecraft class tr, zz; whichever is installed last wins |
| ModLoaderMP unversioned / More Sweets unversioned | Both default to block ID 1000 |
| MoMobsOres unversioned / MoreOres 2 | Both default to block ID 200-206 |
| MoMobsOres unversioned / MoreOres 2 | Both contain Minecraft class cg, uk; whichever is installed last wins |
| MoMobsOres unversioned / MoreThenEnough 0.5 | Both default to block ID 200, 205-206 |
| MoMobsOres unversioned / Newbie Items 4.0 | Both contain Minecraft class cg, uk; whichever is installed last wins |
| MoMobsOres unversioned / Ore Creepers 1.0.1 | Both default to block ID 200-205 |
| MoMobsOres unversioned / Pam's EarthCraft 1.6.5 | Both default to block ID 206 |
| MoMobsOres unversioned / Pokemobs 0.6 | Both default to block ID 201-202 |
| MoMobsOres unversioned / Pokemobs 5 | Both default to block ID 200-202 |
| MoMobsOres unversioned / Railcraft 5.3.3 | Both default to block ID 202, 204-205 |
| MoMobsOres unversioned / Railcraft 5.4.7 | Both default to block ID 202, 204-205 |
| MoMobsOres unversioned / Railcraft 5.4.7b | Both default to block ID 202, 204-205 |
| MoMobsOres unversioned / Railcraft 6.0.0pre25 | Both default to block ID 202, 204-205 |
| MoMobsOres unversioned / RedPower 2 2.0p | Both default to item ID 1022, 1032, 1042, 1052, 1062, 1072 |
| MoMobsOres unversioned / RedPower 2 2.0pr5b2 | Both default to item ID 1022, 1032, 1042, 1052, 1062, 1072 |
| MoMobsOres unversioned / RedPower 2 r5b2 | Both default to item ID 1022, 1032, 1042, 1052, 1062, 1072 |
| MoMobsOres unversioned / RingMod 2.0 | Both default to block ID 200 |
| MoMobsOres unversioned / Seeds 1.1 | Both default to block ID 200-202 |
| MoMobsOres unversioned / ServerSportsMod 0.7 | Both default to item ID 1166 |
| MoMobsOres unversioned / SimpleGuns 7.0 | Both default to block ID 200-206 |
| MoMobsOres unversioned / Simpleores 2 | Both contain Minecraft class cg, uk; whichever is installed last wins |
| MoMobsOres unversioned / Skyrim Swords 0.0.1 | Both contain Minecraft class uk; whichever is installed last wins |
| MoMobsOres unversioned / Special Cakes unversioned | Both default to block ID 200-202 |
| MoMobsOres unversioned / Steel Mod unversioned | Both contain Minecraft class cg, uk; whichever is installed last wins |
| MoMobsOres unversioned / The Eternal Frost Mod 1.2 | Both default to block ID 200-206 |
| MoMobsOres unversioned / The Legend of Notch beta1031 | Both default to block ID 205-206 |
| MoMobsOres unversioned / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-206 |
| MoMobsOres unversioned / Transformers 1.3 | Both default to block ID 200-201 |
| MoMobsOres unversioned / UsefulChest 1.3.8 | Both default to block ID 201 |
| MoMobsOres unversioned / Wildcaves 3.0 | Both default to block ID 200 |
| MoMobsOres unversioned / Xtra Food 1.0.5 | Both default to block ID 200-205 |
| MoMobsOres unversioned / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| More Blocks 1.0.0 / MoreThenEnough 0.5 | Both default to block ID 127 |
| More Blocks 1.0.0 / Real Life unversioned | Both default to block ID 125-129 |
| More Blocks 1.0.0 / SecretRoomsMod 4.0 | Both default to block ID 125-129 |
| More Blocks 1.0.0 / SecretRoomsMod 4.0.2 | Both default to block ID 125-129 |
| More Blocks 1.0.0 / ServerSportsMod 0.7 | Both default to block ID 129 |
| More Blocks 1.0.0 / Skyhouse 1.0 | Both default to block ID 125-129 |
| More Blocks 1.0.0 / Snail Mod 1.2.0 | Both default to block ID 125 |
| More Creeps and Weirdos 2.57 / Pixelmon 0.01 | Both default to item ID 10256 |
| More Creeps and Weirdos 2.62a / Pixelmon 0.01 | Both default to item ID 10256 |
| More Ores Mod 2267359 / MoreBlocksMod unversioned | Both default to block ID 161-169 |
| More Ores Mod 2267359 / Newbie Items 4.0 | Both default to item ID 5256 |
| More Ores Mod 2267359 / Pam's EarthCraft 1.6.5 | Both default to block ID 167 |
| More Ores Mod 2267359 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 165-166, 168-169 |
| More Ores Mod 2267359 / Pam's HarvestCraft 5.3.8.2 | Both default to item ID 5260-5261, 5263-5265 |
| More Ores Mod 2267359 / Project guns 2331396 | Both default to item ID 5256, 5260 |
| More Ores Mod 2267359 / RanaCraft 11 | Both default to block ID 165 |
| More Ores Mod 2267359 / SeasonCraftory 0.8.5 | Both default to block ID 164 |
| More Ores Mod 2267359 / SimpleGuns 7.0 | Both default to item ID 5256, 5260-5261, 5263-5265 |
| More Ores Mod 2267359 / Steve's Carts 1.4.4 | Both default to block ID 168-169 |
| More Ores Mod 2267359 / Steve's Carts 1.5.0 | Both default to block ID 168-169 |
| More Ores Mod 2267359 / Steve's Carts 1.5.1 | Both default to block ID 168-169 |
| More Ores Mod 2267359 / Toomuchtnt 1.1 | Both default to block ID 161-166 |
| More Ores Mod 2267359 / Trampoline Mod 1.8-by | Both default to block ID 161 |
| More Ores Mod 2267359 / Useful Storage 1.0 | Both default to block ID 167-169 |
| More Ores Mod 2267359 / Wands Mod unversioned | Both default to item ID 5256, 5260-5261, 5263-5264 |
| More Ores Mod 2267359 / YouAreHerobrine mod 1.3 | Both default to block ID 161 |
| More Pistons 0.9.6 / More Stairs and Hidden Lights unversioned | Both default to block ID 217-218 |
| More Pistons 0.9.6 / ObsidianIngots 3.1.5 | Both default to block ID 211-213 |
| More Pistons 0.9.6 / Pam's EarthCraft 1.6.5 | Both default to block ID 210-212 |
| More Pistons 0.9.6 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 215-217 |
| More Pistons 0.9.6 / Railcraft 6.0.0pre25 | Both default to block ID 210-211 |
| More Pistons 0.9.6 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| More Pistons 0.9.6 / SimpleGuns 7.0 | Both default to block ID 210-214 |
| More Pistons 0.9.6 / The Eternal Frost Mod 1.2 | Both default to block ID 210-218 |
| More Pistons 0.9.6 / Toms Mods BlockExpansion 1.2 | Both default to block ID 210 |
| More Pistons 0.9.6 / Tornadoes 1.0 | Both default to block ID 210 |
| More Pistons 0.9.6 / Tornadoes 1.1 | Both default to block ID 210 |
| More Pistons 0.9.6 / Trinia unversioned | Both default to block ID 210-211, 214-215 |
| More Pistons 0.9.6 / Tropicraft 3.0.5 | Both default to block ID 210-211, 213-218 |
| More Pistons 0.9.6 / VariableDispenser 1.0.1 | Both default to block ID 216 |
| More Pistons 0.9.6 / VariationTorch 1.0.0 | Both default to block ID 211-215 |
| More Pistons 0.9.9 / More Stairs and Hidden Lights unversioned | Both default to block ID 217-218 |
| More Pistons 0.9.9 / ObsidianIngots 3.1.5 | Both default to block ID 211-213 |
| More Pistons 0.9.9 / Pam's EarthCraft 1.6.5 | Both default to block ID 210-212 |
| More Pistons 0.9.9 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 215-217 |
| More Pistons 0.9.9 / Railcraft 6.0.0pre25 | Both default to block ID 210-211 |
| More Pistons 0.9.9 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| More Pistons 0.9.9 / SimpleGuns 7.0 | Both default to block ID 210-214 |
| More Pistons 0.9.9 / The Eternal Frost Mod 1.2 | Both default to block ID 210-218 |
| More Pistons 0.9.9 / Toms Mods BlockExpansion 1.2 | Both default to block ID 210 |
| More Pistons 0.9.9 / Tornadoes 1.0 | Both default to block ID 210 |
| More Pistons 0.9.9 / Tornadoes 1.1 | Both default to block ID 210 |
| More Pistons 0.9.9 / Trinia unversioned | Both default to block ID 210-211, 214-215 |
| More Pistons 0.9.9 / Tropicraft 3.0.5 | Both default to block ID 210-211, 213-218 |
| More Pistons 0.9.9 / VariableDispenser 1.0.1 | Both default to block ID 216 |
| More Pistons 0.9.9 / VariationTorch 1.0.0 | Both default to block ID 211-215 |
| More Pistons 1.0 / More Stairs and Hidden Lights unversioned | Both default to block ID 217-220 |
| More Pistons 1.0 / ObsidianIngots 3.1.5 | Both default to block ID 211-213, 219 |
| More Pistons 1.0 / Pam's EarthCraft 1.6.5 | Both default to block ID 210-212 |
| More Pistons 1.0 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 215-217 |
| More Pistons 1.0 / Railcraft 6.0.0pre25 | Both default to block ID 210-211 |
| More Pistons 1.0 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| More Pistons 1.0 / SimpleGuns 7.0 | Both default to block ID 210-214 |
| More Pistons 1.0 / The Eternal Frost Mod 1.2 | Both default to block ID 210-219 |
| More Pistons 1.0 / Toms Mods BlockExpansion 1.2 | Both default to block ID 210 |
| More Pistons 1.0 / Tornadoes 1.0 | Both default to block ID 210 |
| More Pistons 1.0 / Tornadoes 1.1 | Both default to block ID 210 |
| More Pistons 1.0 / Trinia unversioned | Both default to block ID 210-211, 214-215 |
| More Pistons 1.0 / Tropicraft 3.0.5 | Both default to block ID 210-211, 213-219 |
| More Pistons 1.0 / VariableDispenser 1.0.1 | Both default to block ID 216 |
| More Pistons 1.0 / VariationTorch 1.0.0 | Both default to block ID 211-215 |
| More Pistons 1.0-mc1.2.5 / More Stairs and Hidden Lights unversioned | Both default to block ID 217-220 |
| More Pistons 1.0-mc1.2.5 / ObsidianIngots 3.1.5 | Both default to block ID 211-213, 219 |
| More Pistons 1.0-mc1.2.5 / Pam's EarthCraft 1.6.5 | Both default to block ID 210-212 |
| More Pistons 1.0-mc1.2.5 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 215-217 |
| More Pistons 1.0-mc1.2.5 / Railcraft 6.0.0pre25 | Both default to block ID 210-211 |
| More Pistons 1.0-mc1.2.5 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| More Pistons 1.0-mc1.2.5 / SimpleGuns 7.0 | Both default to block ID 210-214 |
| More Pistons 1.0-mc1.2.5 / The Eternal Frost Mod 1.2 | Both default to block ID 210-219 |
| More Pistons 1.0-mc1.2.5 / Toms Mods BlockExpansion 1.2 | Both default to block ID 210 |
| More Pistons 1.0-mc1.2.5 / Tornadoes 1.0 | Both default to block ID 210 |
| More Pistons 1.0-mc1.2.5 / Tornadoes 1.1 | Both default to block ID 210 |
| More Pistons 1.0-mc1.2.5 / Trinia unversioned | Both default to block ID 210-211, 214-215 |
| More Pistons 1.0-mc1.2.5 / Tropicraft 3.0.5 | Both default to block ID 210-211, 213-219 |
| More Pistons 1.0-mc1.2.5 / VariableDispenser 1.0.1 | Both default to block ID 216 |
| More Pistons 1.0-mc1.2.5 / VariationTorch 1.0.0 | Both default to block ID 211-215 |
| More Pistons unversioned-mc1.4.7 / SecretRoomsMod 4.5.1 | Both default to block ID 210-214 |
| More Spawn Eggs unversioned / Pigman Mod unversioned | Both contain Minecraft class aao; whichever is installed last wins |
| More Spawn Eggs unversioned / TerraFirmaCraft b2-build48g | Both contain Minecraft class acv; whichever is installed last wins |
| More Spawn Eggs unversioned / ThrowableSlimeballs unversioned | Both contain Minecraft class aao; whichever is installed last wins |
| More Spawn Eggs unversioned / UsefulCrafts 1.4 | Both contain Minecraft class aao; whichever is installed last wins |
| More Stairs and Hidden Lights unversioned / ObsidianIngots 3.1.5 | Both default to block ID 219 |
| More Stairs and Hidden Lights unversioned / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 217 |
| More Stairs and Hidden Lights unversioned / The Eternal Frost Mod 1.2 | Both default to block ID 217-219, 221-232 |
| More Stairs and Hidden Lights unversioned / Trinia unversioned | Both default to block ID 225 |
| More Stairs and Hidden Lights unversioned / Tropicraft 3.0.5 | Both default to block ID 217-219, 221-232 |
| More Sweets unversioned / ServerSportsMod 0.7 | Both default to item ID 1176 |
| More Sweets unversioned / Simpleores 2 | Both default to item ID 736 |
| MoreBlocksMod unversioned / Pam's EarthCraft 1.6.5 | Both default to block ID 167 |
| MoreBlocksMod unversioned / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 165-166, 168-169 |
| MoreBlocksMod unversioned / Particleman 1.4 | Both default to block ID 160 |
| MoreBlocksMod unversioned / RanaCraft 11 | Both default to block ID 165 |
| MoreBlocksMod unversioned / RunningPad unversioned | Both default to block ID 160 |
| MoreBlocksMod unversioned / SeasonCraftory 0.8.5 | Both default to block ID 164 |
| MoreBlocksMod unversioned / Steve's Carts 1.4.4 | Both default to block ID 168-169 |
| MoreBlocksMod unversioned / Steve's Carts 1.5.0 | Both default to block ID 168-169 |
| MoreBlocksMod unversioned / Steve's Carts 1.5.1 | Both default to block ID 168-169 |
| MoreBlocksMod unversioned / Toomuchtnt 1.1 | Both default to block ID 159-166 |
| MoreBlocksMod unversioned / Trampoline Mod 1.8-by | Both default to block ID 160-161 |
| MoreBlocksMod unversioned / Useful Storage 1.0 | Both default to block ID 167-169 |
| MoreBlocksMod unversioned / YouAreHerobrine mod 1.3 | Both default to block ID 160-161 |
| MoreBows 2 / Obsidian++ v7 1.3 | Both default to item ID 752-758 |
| MoreBows 2 / Slenderman 1.4 | Both default to item ID 756 |
| MoreBows 2 / Toms Mods BlockExpansion 1.2 | Both default to item ID 757-758 |
| MoreBows 2 / Xtra Food 1.0.5 | Both default to item ID 752-753 |
| MoreCreative 2.5 / MorePaintingsXtremeEdition 1.2.4 | Both default to item ID 321 |
| MoreCreative 2.5 / MorePaintingsXtremeEdition 1.2.5 | Both default to item ID 321 |
| MoreCreative 2.5 / Mystcraft 0.8.6b-forge-3.3.7.135 | Both contain Minecraft class os; whichever is installed last wins |
| MoreCreative 2.5 / Mystcraft 0.8.6b-other-build | Both contain Minecraft class os; whichever is installed last wins |
| MoreCreative 2.5 / Mystcraft 0.9.1.02 | Both contain Minecraft class os; whichever is installed last wins |
| MoreCreative 2.5 / NiceGUI Latest unversioned | Both contain Minecraft class ain; whichever is installed last wins |
| MoreCreative 2.5 / Not Enough Items 1.2.2.4 | Both contain Minecraft class gb; whichever is installed last wins |
| MoreCreative 2.5 / Not Enough Items 1.3 | Both contain Minecraft class gb; whichever is installed last wins |
| MoreCreative 2.5 / Not Enough Items 1.3.0.1 | Both contain Minecraft class gb; whichever is installed last wins |
| MoreCreative 2.5 / Pigman Mod unversioned | Both contain Minecraft class os; whichever is installed last wins |
| MoreCreative 2.5 / Smart Moving 9.5 | Both contain Minecraft class net/minecraft/client/Minecraft, rk; whichever is installed last wins |
| MoreCreative 2.5 / Special Cakes unversioned | Both default to item ID 556, 558-560, 562-564 |
| MoreCreative 2.5 / TerraFirmaCraft b2-build48g | Both default to item ID 280, 297, 344, 351, 363-366 |
| MoreCreative 2.5 / The Legend of Notch beta1031 | Both default to item ID 267-268, 272, 276, 283 |
| MoreCreative 2.5 / The Spider Queen 5.4 | Both default to item ID 588, 591-605, 607-608, 610, 614, 617-618 |
| MoreCreative 2.5 / ThrowableSlimeballs unversioned | Both default to item ID 341 |
| MoreCreative 2.5 / Throwing Bricks Mod 1.0 | Both default to item ID 336 |
| MoreCreative 2.5 / TooManyItems 2012-04-13 | Both contain Minecraft class gb; whichever is installed last wins |
| MoreCreative 2.5 / Weaponizer rv4.1 | Both default to item ID 512-513, 2512-2522 |
| moreFuel 1.2.5 / WASTELAND MOD unversioned | Both contain Minecraft class tr; whichever is installed last wins |
| MoreOres 2 / MoreThenEnough 0.5 | Both default to block ID 200, 205-206 |
| MoreOres 2 / Newbie Items 4.0 | Both contain Minecraft class cg, uk; whichever is installed last wins |
| MoreOres 2 / Ore Creepers 1.0.1 | Both default to block ID 200-205 |
| MoreOres 2 / Pam's EarthCraft 1.6.5 | Both default to block ID 206-209 |
| MoreOres 2 / Pokemobs 0.6 | Both default to block ID 201-202 |
| MoreOres 2 / Pokemobs 5 | Both default to block ID 200-202 |
| MoreOres 2 / Railcraft 5.3.3 | Both default to block ID 202, 204-205, 207-209 |
| MoreOres 2 / Railcraft 5.4.7 | Both default to block ID 202, 204-205, 207-209 |
| MoreOres 2 / Railcraft 5.4.7b | Both default to block ID 202, 204-205, 207-209 |
| MoreOres 2 / Railcraft 6.0.0pre25 | Both default to block ID 202, 204-205, 207-209 |
| MoreOres 2 / RingMod 2.0 | Both default to block ID 200 |
| MoreOres 2 / Seeds 1.1 | Both default to block ID 200-202 |
| MoreOres 2 / SimpleGuns 7.0 | Both default to block ID 200-209 |
| MoreOres 2 / Simpleores 2 | Both contain Minecraft class cg, uk; whichever is installed last wins |
| MoreOres 2 / Skyrim Swords 0.0.1 | Both contain Minecraft class uk; whichever is installed last wins |
| MoreOres 2 / Special Cakes unversioned | Both default to block ID 200-202 |
| MoreOres 2 / SpringCoins 1.0.0 | Both default to item ID 711 |
| MoreOres 2 / Steel Mod unversioned | Both contain Minecraft class cg, uk; whichever is installed last wins |
| MoreOres 2 / The Eternal Frost Mod 1.2 | Both default to block ID 200-208 |
| MoreOres 2 / The Legend of Notch beta1031 | Both default to block ID 205-207 |
| MoreOres 2 / ThrowableSlimeballs unversioned | Both contain Minecraft class yr; whichever is installed last wins |
| MoreOres 2 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-209 |
| MoreOres 2 / Transformers 1.3 | Both default to block ID 200-201 |
| MoreOres 2 / UsefulChest 1.3.8 | Both default to block ID 201 |
| MoreOres 2 / Wildcaves 3.0 | Both default to block ID 200 |
| MoreOres 2 / Xtra Food 1.0.5 | Both default to block ID 200-205 |
| MoreOres 2 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| MoreOres 2 / ZombieCraft unversioned | Both contain Minecraft class yr; whichever is installed last wins |
| MorePaintingsXtremeEdition 1.2.4 / Star Wars mod (Alpha) alpha-0.2.21.2.5 | Both default to entity ID 9 |
| MorePaintingsXtremeEdition 1.2.5 / Star Wars mod (Alpha) alpha-0.2.21.2.5 | Both default to entity ID 9 |
| MoreThenEnough 0.5 / Obsidian items unversioned | Both default to item ID 2341 |
| MoreThenEnough 0.5 / Ore Creepers 1.0.1 | Both default to block ID 200, 205 |
| MoreThenEnough 0.5 / Pam's EarthCraft 1.6.5 | Both default to block ID 206 |
| MoreThenEnough 0.5 / Pokemobs 5 | Both default to block ID 200 |
| MoreThenEnough 0.5 / Railcraft 5.3.3 | Both default to block ID 205 |
| MoreThenEnough 0.5 / Railcraft 5.4.7 | Both default to block ID 205 |
| MoreThenEnough 0.5 / Railcraft 5.4.7b | Both default to block ID 205 |
| MoreThenEnough 0.5 / Railcraft 6.0.0pre25 | Both default to block ID 205 |
| MoreThenEnough 0.5 / Rainbow Items unversioned | Both default to item ID 2341 |
| MoreThenEnough 0.5 / Real Life unversioned | Both default to block ID 127 |
| MoreThenEnough 0.5 / RingMod 2.0 | Both default to block ID 200 |
| MoreThenEnough 0.5 / SecretRoomsMod 4.0 | Both default to block ID 127 |
| MoreThenEnough 0.5 / SecretRoomsMod 4.0.2 | Both default to block ID 127 |
| MoreThenEnough 0.5 / Seeds 1.1 | Both default to block ID 200 |
| MoreThenEnough 0.5 / SimpleGuns 7.0 | Both default to block ID 200, 205-206 |
| MoreThenEnough 0.5 / Skyhouse 1.0 | Both default to block ID 127 |
| MoreThenEnough 0.5 / Special Cakes unversioned | Both default to block ID 200 |
| MoreThenEnough 0.5 / Steel Mod unversioned | Both default to item ID 2341 |
| MoreThenEnough 0.5 / The Eternal Frost Mod 1.2 | Both default to block ID 200, 205-206 |
| MoreThenEnough 0.5 / The Legend of Notch beta1031 | Both default to block ID 205-206 |
| MoreThenEnough 0.5 / Toms Mods BlockExpansion 1.2 | Both default to block ID 205-206 |
| MoreThenEnough 0.5 / Transformers 1.3 | Both default to block ID 200 |
| MoreThenEnough 0.5 / Wildcaves 3.0 | Both default to block ID 200 |
| MoreThenEnough 0.5 / Xtra Food 1.0.5 | Both default to block ID 200, 205 |
| MoreThenEnough 0.5 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| Museraes Tweaks unversioned / Mystcraft 0.8.6b-forge-3.3.7.135 | Both contain Minecraft class fq; whichever is installed last wins |
| Museraes Tweaks unversioned / Mystcraft 0.8.6b-other-build | Both contain Minecraft class fq; whichever is installed last wins |
| Museraes Tweaks unversioned / Mystcraft 0.9.1.02 | Both contain Minecraft class fq, jg, jj, un; whichever is installed last wins |
| Museraes Tweaks unversioned / No Infinite Water (WaterNoJoin) unversioned | Both contain Minecraft class kr; whichever is installed last wins |
| Museraes Tweaks unversioned / Peacefulrecipes 1.4 | Both contain Minecraft class mv; whichever is installed last wins |
| Museraes Tweaks unversioned / RanaCraft 11 | Both contain Minecraft class uf; whichever is installed last wins |
| Museraes Tweaks unversioned / TerraFirmaCraft b2-build48g | Both contain Minecraft class kr; whichever is installed last wins |
| Museraes Tweaks unversioned / UsefulCrafts 1.4 | Both contain Minecraft class qr; whichever is installed last wins |
| Museraes Tweaks unversioned / UsefulPlus unversioned | Both contain Minecraft class jj, qy; whichever is installed last wins |
| Museraes Tweaks unversioned / World Tweaks 2 | Both contain Minecraft class qr, rd, un; whichever is installed last wins |
| Museraes Tweaks unversioned / World Tweaks unversioned | Both contain Minecraft class qr, rd, un; whichever is installed last wins |
| Museraes Tweaks unversioned / ZombieCraft unversioned | Both contain Minecraft class yd, yw; whichever is installed last wins |
| Mystcraft 0.8.6b-forge-3.3.7.135 / Pigman Mod unversioned | Both contain Minecraft class os; whichever is installed last wins |
| Mystcraft 0.8.6b-forge-3.3.7.135 / TerraFirmaCraft b2-build48g | Both contain Minecraft class alb; whichever is installed last wins |
| Mystcraft 0.8.6b-forge-3.3.7.135 / WASTELAND MOD unversioned | Both contain Minecraft class alb; whichever is installed last wins |
| Mystcraft 0.8.6b-forge-3.3.7.135 / World Downloader Mod by Nairol unversioned | Both contain Minecraft class je; whichever is installed last wins |
| Mystcraft 0.8.6b-other-build / Pigman Mod unversioned | Both contain Minecraft class os; whichever is installed last wins |
| Mystcraft 0.8.6b-other-build / TerraFirmaCraft b2-build48g | Both contain Minecraft class alb; whichever is installed last wins |
| Mystcraft 0.8.6b-other-build / WASTELAND MOD unversioned | Both contain Minecraft class alb; whichever is installed last wins |
| Mystcraft 0.8.6b-other-build / World Downloader Mod by Nairol unversioned | Both contain Minecraft class je; whichever is installed last wins |
| Mystcraft 0.9.1.02 / Pigman Mod unversioned | Both contain Minecraft class os; whichever is installed last wins |
| Mystcraft 0.9.1.02 / Pistonable Pumpkins unversioned | Both contain Minecraft class xa; whichever is installed last wins |
| Mystcraft 0.9.1.02 / TerraFirmaCraft b2-build48g | Both contain Minecraft class alb, net/minecraft/server/MinecraftServer; whichever is installed last wins |
| Mystcraft 0.9.1.02 / UseCount unversioned | Both contain Minecraft class tw; whichever is installed last wins |
| Mystcraft 0.9.1.02 / Useful Storage 1.0 | Both contain Minecraft class xa; whichever is installed last wins |
| Mystcraft 0.9.1.02 / UsefulPlus unversioned | Both contain Minecraft class jj; whichever is installed last wins |
| Mystcraft 0.9.1.02 / WASTELAND MOD unversioned | Both contain Minecraft class alb; whichever is installed last wins |
| Mystcraft 0.9.1.02 / World Downloader Mod by Nairol unversioned | Both contain Minecraft class je; whichever is installed last wins |
| Mystcraft 0.9.1.02 / World Tweaks 2 | Both contain Minecraft class un; whichever is installed last wins |
| Mystcraft 0.9.1.02 / World Tweaks unversioned | Both contain Minecraft class un; whichever is installed last wins |
| Nap 1.0 / Pam's HarvestCraft 5.3.8.2 | Both default to item ID 5257 |
| Nap 1.0 / Project guns 2331396 | Both default to item ID 5257 |
| Nap 1.0 / SimpleGuns 7.0 | Both default to item ID 5257 |
| Nap 1.0 / Wands Mod unversioned | Both default to item ID 5257 |
| NaturalDisasters 1.2-1 / Quidcraft 1.2.5-q | Both default to entity ID 201 |
| NeoMelaphyre unversioned / RedPower 2 2.0p | Both default to block ID 143 |
| NeoMelaphyre unversioned / RedPower 2 2.0pr5b2 | Both default to block ID 143 |
| NeoMelaphyre unversioned / RedPower 2 r5b2 | Both default to block ID 143 |
| NeoMelaphyre unversioned / Toomuchtnt 1.1 | Both default to block ID 143 |
| Nether Ores 1.2.1 / RedPower 2 2.0p | Both default to block ID 140 |
| Nether Ores 1.2.1 / RedPower 2 2.0pr5b2 | Both default to block ID 140 |
| Nether Ores 1.2.1 / RedPower 2 r5b2 | Both default to block ID 140 |
| Nether Ores 1.2.1 / SecretRoomsMod 4.0 | Both default to block ID 140 |
| Nether Ores 1.2.1 / SecretRoomsMod 4.0.2 | Both default to block ID 140 |
| Nether Ores 1.2.1 / Toomuchtnt 1.1 | Both default to block ID 140 |
| Nether Ores 1.2.3 / RedPower 2 2.0p | Both default to block ID 140 |
| Nether Ores 1.2.3 / RedPower 2 2.0pr5b2 | Both default to block ID 140 |
| Nether Ores 1.2.3 / RedPower 2 r5b2 | Both default to block ID 140 |
| Nether Ores 1.2.3 / SecretRoomsMod 4.0 | Both default to block ID 140 |
| Nether Ores 1.2.3 / SecretRoomsMod 4.0.2 | Both default to block ID 140 |
| Nether Ores 1.2.3 / Toomuchtnt 1.1 | Both default to block ID 140 |
| Newbie Items 4.0 / Pam's HarvestCraft 5.3.8.2 | Both default to item ID 5258 |
| Newbie Items 4.0 / Project guns 2331396 | Both default to item ID 5256, 5258 |
| Newbie Items 4.0 / SimpleGuns 7.0 | Both default to item ID 5256, 5258 |
| Newbie Items 4.0 / Simpleores 2 | Both contain Minecraft class cg, uk; whichever is installed last wins |
| Newbie Items 4.0 / Skyrim Swords 0.0.1 | Both contain Minecraft class uk; whichever is installed last wins |
| Newbie Items 4.0 / Steel Mod unversioned | Both contain Minecraft class cg, uk; whichever is installed last wins |
| Newbie Items 4.0 / Wands Mod unversioned | Both default to item ID 5256, 5258 |
| NiceGUI Latest unversioned / No More Minecraft Mod 1.0.0 | Both contain Minecraft class acp, iz, mw, qh; whichever is installed last wins |
| NiceGUI Latest unversioned / Original Main Menu Background Mod unversioned | Both contain Minecraft class xt; whichever is installed last wins |
| NiceGUI Latest unversioned / World Downloader Mod by Nairol unversioned | Both contain Minecraft class lb; whichever is installed last wins |
| No Infinite Water (WaterNoJoin) unversioned / TerraFirmaCraft b2-build48g | Both contain Minecraft class kr; whichever is installed last wins |
| Not Enough Items 1.2.2.3 / Wireless Redstone (ChickenBones Edition) 1.2.2.1 | Both contain Minecraft class net/minecraft/server/Packager; whichever is installed last wins |
| Not Enough Items 1.2.2.3 / Wireless Redstone (ChickenBones Edition) 1.2.2.3 | Both contain Minecraft class net/minecraft/server/Packager; whichever is installed last wins |
| Not Enough Items 1.2.2.3 / Wireless Redstone (ChickenBones Edition) 1.2.2.3r2 | Both contain Minecraft class net/minecraft/server/Packager; whichever is installed last wins |
| Not Enough Items 1.2.2.4 / TooManyItems 2012-04-13 | Both contain Minecraft class gb; whichever is installed last wins |
| Not Enough Items 1.3 / TooManyItems 2012-04-13 | Both contain Minecraft class gb; whichever is installed last wins |
| Not Enough Items 1.3.0.1 / TooManyItems 2012-04-13 | Both contain Minecraft class gb; whichever is installed last wins |
| Null Blocks 1.0-alpha / The Eternal Frost Mod 1.2 | Both default to block ID 245-246 |
| Null Blocks 1.0-alpha / Tropicraft 3.0.5 | Both default to block ID 245-246 |
| Obsidian items unversioned / Rainbow Items unversioned | Both default to block ID 151 |
| Obsidian items unversioned / Rainbow Items unversioned | Both default to item ID 2341 |
| Obsidian items unversioned / RedPower 2 2.0p | Both default to block ID 151 |
| Obsidian items unversioned / RedPower 2 2.0pr5b2 | Both default to block ID 151 |
| Obsidian items unversioned / RedPower 2 r5b2 | Both default to block ID 151 |
| Obsidian items unversioned / Steel Mod unversioned | Both default to item ID 2341 |
| Obsidian items unversioned / Toomuchtnt 1.1 | Both default to block ID 151 |
| Obsidian items unversioned / Zombie Hunt 2.02 | Both default to block ID 151 |
| Obsidian++ v7 1.3 / Slenderman 1.4 | Both default to item ID 756 |
| Obsidian++ v7 1.3 / Toms Mods BlockExpansion 1.2 | Both default to item ID 757-759 |
| Obsidian++ v7 1.3 / Xtra Food 1.0.5 | Both default to item ID 752-753 |
| ObsidianIngots 3.1.5 / Pam's EarthCraft 1.6.5 | Both default to block ID 211-212 |
| ObsidianIngots 3.1.5 / Railcraft 6.0.0pre25 | Both default to block ID 211 |
| ObsidianIngots 3.1.5 / SimpleGuns 7.0 | Both default to block ID 211-213 |
| ObsidianIngots 3.1.5 / The Eternal Frost Mod 1.2 | Both default to block ID 211-213, 219 |
| ObsidianIngots 3.1.5 / Trinia unversioned | Both default to block ID 211 |
| ObsidianIngots 3.1.5 / Tropicraft 3.0.5 | Both default to block ID 211, 213, 219 |
| ObsidianIngots 3.1.5 / VariationTorch 1.0.0 | Both default to block ID 211-213 |
| Old Bow Mod 1.2 / Ramsbeckite 1.0 | Both default to item ID 656 |
| Old Bow Mod 1.2 / Staff of Lightning unversioned | Both default to item ID 656 |
| Old Bow Mod 1.2 / World Tweaks 1.2.5 | Both contain Minecraft class aaq; whichever is installed last wins |
| Old Bow Mod 1.2 / World Tweaks 2 | Both contain Minecraft class aaq; whichever is installed last wins |
| OmniWrench pr2 / Thermal Expansion 1.0.4.3-mc1.2.5 | Both default to item ID 28100 |
| OptiFine 1.2.5-hd-c6 / robotobloks' Realistic Sky Mod unversioned-1.2.5 | Both contain Minecraft class l; whichever is installed last wins |
| OptiFine 1.2.5-hd-c6 / SimpleGuns 7.0 | Both contain Minecraft class lr; whichever is installed last wins |
| OptiFine 1.2.5-hd-c6 / Smart Moving 9.5 | Both contain Minecraft class hu; whichever is installed last wins |
| OptiFine 1.2.5-hd-c6 / Stepup unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| OptiFine 1.2.5-hd-c6 / Telescope v5.3 | Both contain Minecraft class lr; whichever is installed last wins |
| OptiFine 1.2.5-hd-c6 / ThrowableSlimeballs unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| OptiFine 1.2.5-hd-c6 / Tropicraft 3.0.5 | Both contain Minecraft class lr; whichever is installed last wins |
| OptiFine 1.2.5-hd-c6 / ZombieCraft unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| OptiFine 6 / robotobloks' Realistic Sky Mod unversioned-1.2.5 | Both contain Minecraft class l; whichever is installed last wins |
| OptiFine 6 / SimpleGuns 7.0 | Both contain Minecraft class lr; whichever is installed last wins |
| OptiFine 6 / Smart Moving 9.5 | Both contain Minecraft class hu; whichever is installed last wins |
| OptiFine 6 / Stepup unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| OptiFine 6 / Telescope v5.3 | Both contain Minecraft class lr; whichever is installed last wins |
| OptiFine 6 / ThrowableSlimeballs unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| OptiFine 6 / Tropicraft 3.0.5 | Both contain Minecraft class lr; whichever is installed last wins |
| OptiFine 6 / ZombieCraft unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| OptiFine unversioned / robotobloks' Realistic Sky Mod unversioned-1.2.5 | Both contain Minecraft class l; whichever is installed last wins |
| OptiFine unversioned / SimpleGuns 7.0 | Both contain Minecraft class lr; whichever is installed last wins |
| OptiFine unversioned / Smart Moving 9.5 | Both contain Minecraft class hu; whichever is installed last wins |
| OptiFine unversioned / Stepup unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| OptiFine unversioned / Telescope v5.3 | Both contain Minecraft class lr; whichever is installed last wins |
| OptiFine unversioned / ThrowableSlimeballs unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| OptiFine unversioned / Tropicraft 3.0.5 | Both contain Minecraft class lr; whichever is installed last wins |
| OptiFine unversioned / ZombieCraft unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| Ore Creepers 1.0.1 / Pokemobs 0.6 | Both default to block ID 201-202 |
| Ore Creepers 1.0.1 / Pokemobs 5 | Both default to block ID 200-202 |
| Ore Creepers 1.0.1 / Railcraft 5.3.3 | Both default to block ID 202, 204-205 |
| Ore Creepers 1.0.1 / Railcraft 5.4.7 | Both default to block ID 202, 204-205 |
| Ore Creepers 1.0.1 / Railcraft 5.4.7b | Both default to block ID 202, 204-205 |
| Ore Creepers 1.0.1 / Railcraft 6.0.0pre25 | Both default to block ID 202, 204-205 |
| Ore Creepers 1.0.1 / RingMod 2.0 | Both default to block ID 200 |
| Ore Creepers 1.0.1 / Seeds 1.1 | Both default to block ID 200-202 |
| Ore Creepers 1.0.1 / SimpleGuns 7.0 | Both default to block ID 200-205 |
| Ore Creepers 1.0.1 / Special Cakes unversioned | Both default to block ID 200-202 |
| Ore Creepers 1.0.1 / The Eternal Frost Mod 1.2 | Both default to block ID 200-205 |
| Ore Creepers 1.0.1 / The Legend of Notch beta1031 | Both default to block ID 205 |
| Ore Creepers 1.0.1 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-205 |
| Ore Creepers 1.0.1 / Transformers 1.3 | Both default to block ID 200-201 |
| Ore Creepers 1.0.1 / UsefulChest 1.3.8 | Both default to block ID 201 |
| Ore Creepers 1.0.1 / Wildcaves 3.0 | Both default to block ID 200 |
| Ore Creepers 1.0.1 / Xtra Food 1.0.5 | Both default to block ID 200-205 |
| Ore Creepers 1.0.1 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| Ore Processing Prototype 1.0.6 / Real Life unversioned | Both default to block ID 130 |
| Ore Processing Prototype 1.0.6 / SDKs Mods 1 | Both default to block ID 130 |
| Ore Processing Prototype 1.0.6 / SecretRoomsMod 4.0 | Both default to block ID 130 |
| Ore Processing Prototype 1.0.6 / SecretRoomsMod 4.0.2 | Both default to block ID 130 |
| Ore Processing Prototype 1.0.6 / ServerSportsMod 0.7 | Both default to block ID 130 |
| Ore Processing Prototype 1.0.6 / The Twilight Forest 1.10.1 | Both default to block ID 130 |
| Ore Processing Prototype 1.0.6 / The Twilight Forest 1.8.0 | Both default to block ID 130 |
| Ore Processing Prototype 1.0.6 / The Twilight Forest 1.9.0 | Both default to block ID 130 |
| Original Chests Mod unversioned / ThiccChests unversioned | Both contain Minecraft class sn; whichever is installed last wins |
| Pacman v0.1 / RingMod 2.0 | Both default to item ID 1257 |
| Pacman v0.1 / Trinia unversioned | Both default to item ID 1257 |
| Pacman v0.1 / Weaponizer rv4.1 | Both default to item ID 1257 |
| Pam's EarthCraft 1.6.5 / Railcraft 5.3.3 | Both default to block ID 207-209 |
| Pam's EarthCraft 1.6.5 / Railcraft 5.4.7 | Both default to block ID 207-209 |
| Pam's EarthCraft 1.6.5 / Railcraft 5.4.7b | Both default to block ID 207-209 |
| Pam's EarthCraft 1.6.5 / Railcraft 6.0.0pre25 | Both default to block ID 207-211 |
| Pam's EarthCraft 1.6.5 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| Pam's EarthCraft 1.6.5 / SimpleGuns 7.0 | Both default to block ID 206-212 |
| Pam's EarthCraft 1.6.5 / TF2 Teleporter, Dispenser and Sentry 1.2.5a | Both default to block ID 240-241 |
| Pam's EarthCraft 1.6.5 / The Eternal Frost Mod 1.2 | Both default to block ID 206-208, 210-212, 240-241 |
| Pam's EarthCraft 1.6.5 / The Legend of Notch beta1031 | Both default to block ID 206-207 |
| Pam's EarthCraft 1.6.5 / The Legend of Notch beta1031 | Both default to item ID 5756-5757 |
| Pam's EarthCraft 1.6.5 / Toms Mods BlockExpansion 1.2 | Both default to block ID 206-210 |
| Pam's EarthCraft 1.6.5 / Tornadoes 1.0 | Both default to block ID 210 |
| Pam's EarthCraft 1.6.5 / Tornadoes 1.1 | Both default to block ID 210 |
| Pam's EarthCraft 1.6.5 / Trinia unversioned | Both default to block ID 210-211 |
| Pam's EarthCraft 1.6.5 / Tropicraft 3.0.5 | Both default to block ID 210-211, 240-241 |
| Pam's EarthCraft 1.6.5 / Useful Storage 1.0 | Both default to block ID 167 |
| Pam's EarthCraft 1.6.5 / VariationTorch 1.0.0 | Both default to block ID 211-212 |
| Pam's EarthCraft 1.6.5 / VisBees 1.4.8.3.r1 | Both default to item ID 6000-6005 |
| Pam's EarthCraft 1.6.5 / YouAreHerobrine mod 1.3 | Both default to item ID 5947-5956 |
| Pam's HarvestCraft 5.3.8.2 / Power Converters 1.3.4 | Both default to block ID 190 |
| Pam's HarvestCraft 5.3.8.2 / Power Converters 1.3.4-mc1.2.5 | Both default to block ID 190 |
| Pam's HarvestCraft 5.3.8.2 / Project guns 2331396 | Both default to item ID 5257-5258, 5260 |
| Pam's HarvestCraft 5.3.8.2 / Ramsbeckite 1.0 | Both default to block ID 190-191 |
| Pam's HarvestCraft 5.3.8.2 / RanaCraft 11 | Both default to block ID 165 |
| Pam's HarvestCraft 5.3.8.2 / SimpleGuns 7.0 | Both default to item ID 5257-5269, 5271-5293 |
| Pam's HarvestCraft 5.3.8.2 / Simpleores 2 | Both default to block ID 190-191 |
| Pam's HarvestCraft 5.3.8.2 / Steve's Carts 1.4.4 | Both default to block ID 168-170 |
| Pam's HarvestCraft 5.3.8.2 / Steve's Carts 1.5.0 | Both default to block ID 168-170 |
| Pam's HarvestCraft 5.3.8.2 / Steve's Carts 1.5.1 | Both default to block ID 168-170 |
| Pam's HarvestCraft 5.3.8.2 / The Eternal Frost Mod 1.2 | Both default to block ID 189-191, 215-217 |
| Pam's HarvestCraft 5.3.8.2 / The Legend of Notch beta1031 | Both default to item ID 5269-5271, 6256-6270, 6272 |
| Pam's HarvestCraft 5.3.8.2 / The Spider Queen 5.4 | Both default to block ID 189 |
| Pam's HarvestCraft 5.3.8.2 / Toomuchtnt 1.1 | Both default to block ID 165-166 |
| Pam's HarvestCraft 5.3.8.2 / TrapCraft 1.03 | Both default to block ID 189-191 |
| Pam's HarvestCraft 5.3.8.2 / Trinia unversioned | Both default to block ID 215 |
| Pam's HarvestCraft 5.3.8.2 / Tropicraft 3.0.5 | Both default to block ID 215-217 |
| Pam's HarvestCraft 5.3.8.2 / UgoCraft unversioned | Both default to block ID 170 |
| Pam's HarvestCraft 5.3.8.2 / Useful Storage 1.0 | Both default to block ID 168-170 |
| Pam's HarvestCraft 5.3.8.2 / VariableDispenser 1.0.1 | Both default to block ID 216 |
| Pam's HarvestCraft 5.3.8.2 / VariationTorch 1.0.0 | Both default to block ID 215 |
| Pam's HarvestCraft 5.3.8.2 / Wands Mod unversioned | Both default to item ID 5257-5264 |
| Pam's HarvestCraft 5.3.8.2 / Weaponizer rv4.1 | Both default to block ID 189-191 |
| Particleman 1.4 / RunningPad unversioned | Both default to block ID 160 |
| Particleman 1.4 / Toomuchtnt 1.1 | Both default to block ID 160 |
| Particleman 1.4 / Trampoline Mod 1.8-by | Both default to block ID 160 |
| Particleman 1.4 / Tropicraft 3.0.5 | Both default to item ID 22762 |
| Particleman 1.4 / YouAreHerobrine mod 1.3 | Both default to block ID 160 |
| Peacefulrecipes 1.4 / The Spider Queen 5.4 | Both default to block ID 176 |
| Peacefulrecipes 1.4 / Undead 0.4 | Both default to block ID 176 |
| Peacefulrecipes 1.4 / Undead 0.5 | Both default to block ID 176 |
| Peacefulrecipes 1.4 / Undead 03 | Both default to block ID 176 |
| Peacefulrecipes 1.4 / Undead 04 | Both default to block ID 176 |
| Peacefulrecipes 1.4 / UndeadPlus 0.6 | Both default to block ID 176 |
| Pigman Mod unversioned / SeasonCraftory 0.8.5 | Both contain Minecraft class abn; whichever is installed last wins |
| Pigman Mod unversioned / Tall N Deep Mod unversioned | Both contain Minecraft class abn; whichever is installed last wins |
| Pigman Mod unversioned / TerraFirmaCraft b2-build48g | Both contain Minecraft class abn; whichever is installed last wins |
| Pigman Mod unversioned / ThrowableSlimeballs unversioned | Both contain Minecraft class aao; whichever is installed last wins |
| Pigman Mod unversioned / UsefulCrafts 1.4 | Both contain Minecraft class aao; whichever is installed last wins |
| Pigman Mod unversioned / WASTELAND MOD unversioned | Both contain Minecraft class abn; whichever is installed last wins |
| Pigman Mod unversioned / Zombires unversioned | Both contain Minecraft class abn; whichever is installed last wins |
| Pistonable Pumpkins unversioned / Useful Storage 1.0 | Both contain Minecraft class xa; whichever is installed last wins |
| Pixelmon 0.01 / SpellCraft unversioned | Both default to item ID 10257-10263 |
| PK Boombox 1.2 / Tropicraft 3.0.5 | Both default to item ID 15256 |
| PlantOres Mod 1.7 / Quidcraft 1.2.5-q | Both default to block ID 180-183 |
| PlantOres Mod 1.7 / Shelf r1 | Both default to block ID 180 |
| PlantOres Mod 1.7 / Shelf r2 | Both default to block ID 180 |
| PlantOres Mod 1.7 / Simpleores 2 | Both default to block ID 180-184 |
| PlantOres Mod 1.7 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| PlantOres Mod 1.7 / The Eternal Frost Mod 1.2 | Both default to block ID 180-186 |
| PlantOres Mod 1.7 / The Spider Queen 5.4 | Both default to block ID 180-186 |
| PlantOres Mod 1.7 / TrapCraft 1.03 | Both default to block ID 184-186 |
| PlantOres Mod 1.7 / Undead 0.4 | Both default to block ID 180 |
| PlantOres Mod 1.7 / Undead 0.5 | Both default to block ID 180, 182 |
| PlantOres Mod 1.7 / Undead 04 | Both default to block ID 180 |
| PlantOres Mod 1.7 / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| PlantOres Mod 1.7 / UsefulCrafts 1.4 | Both default to block ID 185 |
| PlantOres Mod 1.7 / Weaponizer rv4.1 | Both default to block ID 180-186 |
| Player API client-1.5 / Single Player Commands 3.2.2 | Both contain Minecraft class vq; whichever is installed last wins |
| Player API client-1.5 / SkinFixer unversioned | Both contain Minecraft class vq; whichever is installed last wins |
| Player API client-1.5 / skinpatch unversioned | Both contain Minecraft class vq; whichever is installed last wins |
| Player API client-1.5 / Smart Moving 9.5 | Both contain Minecraft class vq; whichever is installed last wins |
| Player API render-1.4 / RanaCraft 11 | Both contain Minecraft class we; whichever is installed last wins |
| Player API render-1.4 / Render Player API 1.3 | Both contain Minecraft class we; whichever is installed last wins |
| Player API render-1.4 / Single Player Commands 3.2.2 | Both contain Minecraft class vq; whichever is installed last wins |
| Player API render-1.4 / SkinFixer unversioned | Both contain Minecraft class vq; whichever is installed last wins |
| Player API render-1.4 / skinpatch unversioned | Both contain Minecraft class vq; whichever is installed last wins |
| Player API render-1.4 / Smart Moving 9.5 | Both contain Minecraft class vq; whichever is installed last wins |
| Plugins for Forestry 1.2d / SDKs Mods 1 | Both default to block ID 135 |
| Plugins for Forestry 1.2d / SecretRoomsMod 4.0 | Both default to block ID 135 |
| Plugins for Forestry 1.2d / SecretRoomsMod 4.0.2 | Both default to block ID 135 |
| Plugins for Forestry 1.2d / The Twilight Forest 1.10.1 | Both default to block ID 135 |
| Plugins for Forestry 1.2d / The Twilight Forest 1.8.0 | Both default to block ID 135 |
| Plugins for Forestry 1.2d / The Twilight Forest 1.9.0 | Both default to block ID 135 |
| Pokemobs 0.3.1 / Triassicraft 6 | Both default to item ID 3258-3260 |
| Pokemobs 0.3.2 / Triassicraft 6 | Both default to item ID 3258-3260 |
| Pokemobs 0.6 / Railcraft 5.3.3 | Both default to block ID 202 |
| Pokemobs 0.6 / Railcraft 5.4.7 | Both default to block ID 202 |
| Pokemobs 0.6 / Railcraft 5.4.7b | Both default to block ID 202 |
| Pokemobs 0.6 / Railcraft 6.0.0pre25 | Both default to block ID 202 |
| Pokemobs 0.6 / Seeds 1.1 | Both default to block ID 201-202 |
| Pokemobs 0.6 / SimpleGuns 7.0 | Both default to block ID 201-202 |
| Pokemobs 0.6 / Special Cakes unversioned | Both default to block ID 201-202 |
| Pokemobs 0.6 / The Eternal Frost Mod 1.2 | Both default to block ID 201-202 |
| Pokemobs 0.6 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-202 |
| Pokemobs 0.6 / Transformers 1.3 | Both default to block ID 201 |
| Pokemobs 0.6 / Triassicraft 6 | Both default to item ID 3256-3258 |
| Pokemobs 0.6 / UsefulChest 1.3.8 | Both default to block ID 201 |
| Pokemobs 0.6 / Xtra Food 1.0.5 | Both default to block ID 201-202 |
| Pokemobs 5 / Railcraft 5.3.3 | Both default to block ID 202 |
| Pokemobs 5 / Railcraft 5.4.7 | Both default to block ID 202 |
| Pokemobs 5 / Railcraft 5.4.7b | Both default to block ID 202 |
| Pokemobs 5 / Railcraft 6.0.0pre25 | Both default to block ID 202 |
| Pokemobs 5 / RingMod 2.0 | Both default to block ID 200 |
| Pokemobs 5 / Seeds 1.1 | Both default to block ID 200-202 |
| Pokemobs 5 / SimpleGuns 7.0 | Both default to block ID 200-202 |
| Pokemobs 5 / Special Cakes unversioned | Both default to block ID 200-202 |
| Pokemobs 5 / The Eternal Frost Mod 1.2 | Both default to block ID 200-202 |
| Pokemobs 5 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-202 |
| Pokemobs 5 / Transformers 1.3 | Both default to block ID 200-201 |
| Pokemobs 5 / Triassicraft 6 | Both default to item ID 3258 |
| Pokemobs 5 / UsefulChest 1.3.8 | Both default to block ID 201 |
| Pokemobs 5 / Wildcaves 3.0 | Both default to block ID 200 |
| Pokemobs 5 / Xtra Food 1.0.5 | Both default to block ID 200-202 |
| Pokemobs 5 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| Portal Gun 3 / Star Wars mod (Alpha) alpha-0.2.21.2.5 | Both default to entity ID 3-5 |
| Power Converters 1.3.4 / Ramsbeckite 1.0 | Both default to block ID 190 |
| Power Converters 1.3.4 / Simpleores 2 | Both default to block ID 190 |
| Power Converters 1.3.4 / The Eternal Frost Mod 1.2 | Both default to block ID 190 |
| Power Converters 1.3.4 / TrapCraft 1.03 | Both default to block ID 190 |
| Power Converters 1.3.4 / Weaponizer rv4.1 | Both default to block ID 190 |
| Power Converters 1.3.4-mc1.2.5 / Ramsbeckite 1.0 | Both default to block ID 190 |
| Power Converters 1.3.4-mc1.2.5 / Simpleores 2 | Both default to block ID 190 |
| Power Converters 1.3.4-mc1.2.5 / The Eternal Frost Mod 1.2 | Both default to block ID 190 |
| Power Converters 1.3.4-mc1.2.5 / TrapCraft 1.03 | Both default to block ID 190 |
| Power Converters 1.3.4-mc1.2.5 / Weaponizer rv4.1 | Both default to block ID 190 |
| Project guns 2331396 / SimpleGuns 7.0 | Both default to item ID 5256-5258, 5260 |
| Project guns 2331396 / Wands Mod unversioned | Both default to item ID 5256-5258, 5260 |
| qCraft 1.1 / TF2 Teleporter, Dispenser and Sentry 2 | Both default to block ID 2330-2331 |
| Quicksand Mod 2.0 / Vacuum unversioned | Both default to block ID 250 |
| Quidcraft 1.2.5-q / Shelf r1 | Both default to block ID 180 |
| Quidcraft 1.2.5-q / Shelf r2 | Both default to block ID 180 |
| Quidcraft 1.2.5-q / Simpleores 2 | Both default to block ID 180-183 |
| Quidcraft 1.2.5-q / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Quidcraft 1.2.5-q / The Eternal Frost Mod 1.2 | Both default to block ID 180-183 |
| Quidcraft 1.2.5-q / The Spider Queen 5.4 | Both default to block ID 180-183 |
| Quidcraft 1.2.5-q / Thirstmod 0.6.3 | Both default to item ID 416-419 |
| Quidcraft 1.2.5-q / Undead 0.4 | Both default to block ID 180 |
| Quidcraft 1.2.5-q / Undead 0.5 | Both default to block ID 180, 182 |
| Quidcraft 1.2.5-q / Undead 04 | Both default to block ID 180 |
| Quidcraft 1.2.5-q / UndeadPlus 0.6 | Both default to block ID 180, 182-183 |
| Quidcraft 1.2.5-q / Weaponizer rv4.1 | Both default to block ID 180-183 |
| Railcraft 5.3.3 / Seeds 1.1 | Both default to block ID 202 |
| Railcraft 5.3.3 / SimpleGuns 7.0 | Both default to block ID 202, 204-205, 207-209 |
| Railcraft 5.3.3 / Special Cakes unversioned | Both default to block ID 202 |
| Railcraft 5.3.3 / The Eternal Frost Mod 1.2 | Both default to block ID 202, 204-205, 207-208 |
| Railcraft 5.3.3 / The Legend of Notch beta1031 | Both default to block ID 205, 207 |
| Railcraft 5.3.3 / Toms Mods BlockExpansion 1.2 | Both default to block ID 202, 204-205, 207-209 |
| Railcraft 5.3.3 / Xtra Food 1.0.5 | Both default to block ID 202, 204-205 |
| Railcraft 5.4.7 / Seeds 1.1 | Both default to block ID 202 |
| Railcraft 5.4.7 / SimpleGuns 7.0 | Both default to block ID 202, 204-205, 207-209 |
| Railcraft 5.4.7 / Special Cakes unversioned | Both default to block ID 202 |
| Railcraft 5.4.7 / The Eternal Frost Mod 1.2 | Both default to block ID 202, 204-205, 207-208 |
| Railcraft 5.4.7 / The Legend of Notch beta1031 | Both default to block ID 205, 207 |
| Railcraft 5.4.7 / Toms Mods BlockExpansion 1.2 | Both default to block ID 202, 204-205, 207-209 |
| Railcraft 5.4.7 / Xtra Food 1.0.5 | Both default to block ID 202, 204-205 |
| Railcraft 5.4.7b / Seeds 1.1 | Both default to block ID 202 |
| Railcraft 5.4.7b / SimpleGuns 7.0 | Both default to block ID 202, 204-205, 207-209 |
| Railcraft 5.4.7b / Special Cakes unversioned | Both default to block ID 202 |
| Railcraft 5.4.7b / The Eternal Frost Mod 1.2 | Both default to block ID 202, 204-205, 207-208 |
| Railcraft 5.4.7b / The Legend of Notch beta1031 | Both default to block ID 205, 207 |
| Railcraft 5.4.7b / Toms Mods BlockExpansion 1.2 | Both default to block ID 202, 204-205, 207-209 |
| Railcraft 5.4.7b / Xtra Food 1.0.5 | Both default to block ID 202, 204-205 |
| Railcraft 6.0.0pre25 / ReverseEgg 1.0.1 | Both default to block ID 210 |
| Railcraft 6.0.0pre25 / Seeds 1.1 | Both default to block ID 202 |
| Railcraft 6.0.0pre25 / SimpleGuns 7.0 | Both default to block ID 202, 204-205, 207-211 |
| Railcraft 6.0.0pre25 / Special Cakes unversioned | Both default to block ID 202 |
| Railcraft 6.0.0pre25 / The Eternal Frost Mod 1.2 | Both default to block ID 202, 204-205, 207-208, 210-211 |
| Railcraft 6.0.0pre25 / The Legend of Notch beta1031 | Both default to block ID 205, 207 |
| Railcraft 6.0.0pre25 / Toms Mods BlockExpansion 1.2 | Both default to block ID 202, 204-205, 207-210 |
| Railcraft 6.0.0pre25 / Tornadoes 1.0 | Both default to block ID 210 |
| Railcraft 6.0.0pre25 / Tornadoes 1.1 | Both default to block ID 210 |
| Railcraft 6.0.0pre25 / Trinia unversioned | Both default to block ID 210-211 |
| Railcraft 6.0.0pre25 / Tropicraft 3.0.5 | Both default to block ID 210-211 |
| Railcraft 6.0.0pre25 / VariationTorch 1.0.0 | Both default to block ID 211 |
| Railcraft 6.0.0pre25 / Xtra Food 1.0.5 | Both default to block ID 202, 204-205 |
| Rainbow Items unversioned / RedPower 2 2.0p | Both default to block ID 151 |
| Rainbow Items unversioned / RedPower 2 2.0pr5b2 | Both default to block ID 151 |
| Rainbow Items unversioned / RedPower 2 r5b2 | Both default to block ID 151 |
| Rainbow Items unversioned / Steel Mod unversioned | Both default to item ID 2341 |
| Rainbow Items unversioned / Toomuchtnt 1.1 | Both default to block ID 151 |
| Rainbow Items unversioned / Zombie Hunt 2.02 | Both default to block ID 151 |
| Ramsbeckite 1.0 / RanaCraft 11 | Both default to item ID 660 |
| Ramsbeckite 1.0 / Simpleores 2 | Both default to block ID 190-192 |
| Ramsbeckite 1.0 / Staff of Lightning unversioned | Both default to item ID 656 |
| Ramsbeckite 1.0 / The Eternal Frost Mod 1.2 | Both default to block ID 190-192 |
| Ramsbeckite 1.0 / TrapCraft 1.03 | Both default to block ID 190-191 |
| Ramsbeckite 1.0 / Weaponizer rv4.1 | Both default to block ID 190-191 |
| RanaCraft 11 / Recipe Book unversioned | Both default to item ID 653 |
| RanaCraft 11 / Render Player API 1.3 | Both contain Minecraft class we; whichever is installed last wins |
| RanaCraft 11 / Toomuchtnt 1.1 | Both default to block ID 165 |
| RanaCraft 11 / ZombieCraft unversioned | Both contain Minecraft class ajg; whichever is installed last wins |
| RanaCraft 11 / Zombires unversioned | Both contain Minecraft class ajg; whichever is installed last wins |
| Rapidfirebowmod 1.0 / Xtra Food 1.0.5 | Both default to item ID 811 |
| Real Life unversioned / SDKs Mods 1 | Both default to block ID 130-132 |
| Real Life unversioned / SecretRoomsMod 4.0 | Both default to block ID 125-132 |
| Real Life unversioned / SecretRoomsMod 4.0.2 | Both default to block ID 125-132 |
| Real Life unversioned / ServerSportsMod 0.7 | Both default to block ID 129-130 |
| Real Life unversioned / Shelf unversioned | Both default to block ID 132 |
| Real Life unversioned / Skyhouse 1.0 | Both default to block ID 125-129 |
| Real Life unversioned / Snail Mod 1.2.0 | Both default to block ID 125 |
| Real Life unversioned / TheFLabsGel 3.1 | Both default to block ID 131-132 |
| Real Life unversioned / The Twilight Forest 1.10.1 | Both default to block ID 130, 132 |
| Real Life unversioned / The Twilight Forest 1.8.0 | Both default to block ID 130-132 |
| Real Life unversioned / The Twilight Forest 1.9.0 | Both default to block ID 130-132 |
| RedPower 2 2.0p / SecretRoomsMod 4.0 | Both default to block ID 136-140 |
| RedPower 2 2.0p / SecretRoomsMod 4.0.2 | Both default to block ID 136-140 |
| RedPower 2 2.0p / Skyrim Swords 0.0.1 | Both default to item ID 1060 |
| RedPower 2 2.0p / SpringCoins 1.0.0 | Both default to block ID 155 |
| RedPower 2 2.0p / Toomuchtnt 1.1 | Both default to block ID 140-152, 155 |
| RedPower 2 2.0p / The Twilight Forest 1.10.1 | Both default to block ID 136-139 |
| RedPower 2 2.0p / The Twilight Forest 1.8.0 | Both default to block ID 136-138 |
| RedPower 2 2.0p / The Twilight Forest 1.9.0 | Both default to block ID 136-138 |
| RedPower 2 2.0p / Zombie Hunt 2.02 | Both default to block ID 150-152 |
| RedPower 2 2.0pr5b2 / SecretRoomsMod 4.0 | Both default to block ID 136-140 |
| RedPower 2 2.0pr5b2 / SecretRoomsMod 4.0.2 | Both default to block ID 136-140 |
| RedPower 2 2.0pr5b2 / Skyrim Swords 0.0.1 | Both default to item ID 1060 |
| RedPower 2 2.0pr5b2 / SpringCoins 1.0.0 | Both default to block ID 155 |
| RedPower 2 2.0pr5b2 / Toomuchtnt 1.1 | Both default to block ID 140-152, 155 |
| RedPower 2 2.0pr5b2 / The Twilight Forest 1.10.1 | Both default to block ID 136-139 |
| RedPower 2 2.0pr5b2 / The Twilight Forest 1.8.0 | Both default to block ID 136-138 |
| RedPower 2 2.0pr5b2 / The Twilight Forest 1.9.0 | Both default to block ID 136-138 |
| RedPower 2 2.0pr5b2 / Zombie Hunt 2.02 | Both default to block ID 150-152 |
| RedPower 2 r5b2 / SecretRoomsMod 4.0 | Both default to block ID 136-140 |
| RedPower 2 r5b2 / SecretRoomsMod 4.0.2 | Both default to block ID 136-140 |
| RedPower 2 r5b2 / Skyrim Swords 0.0.1 | Both default to item ID 1060 |
| RedPower 2 r5b2 / SpringCoins 1.0.0 | Both default to block ID 155 |
| RedPower 2 r5b2 / Toomuchtnt 1.1 | Both default to block ID 140-152, 155 |
| RedPower 2 r5b2 / The Twilight Forest 1.10.1 | Both default to block ID 136-139 |
| RedPower 2 r5b2 / The Twilight Forest 1.8.0 | Both default to block ID 136-138 |
| RedPower 2 r5b2 / The Twilight Forest 1.9.0 | Both default to block ID 136-138 |
| RedPower 2 r5b2 / Zombie Hunt 2.02 | Both default to block ID 150-152 |
| Rei's Minimap 3.0-04 / UsefulPlus unversioned | Both contain Minecraft class aiy; whichever is installed last wins |
| Rei's Minimap 3.0-04 / VillageInfo unversioned | Both contain Minecraft class aiy; whichever is installed last wins |
| Rei's Minimap 3.0-04 / WMLLStable 21125 | Both contain Minecraft class aiy; whichever is installed last wins |
| Rei's Minimap 3.2-04 / UsefulPlus unversioned | Both contain Minecraft class aiy; whichever is installed last wins |
| Rei's Minimap 3.2-04 / VillageInfo unversioned | Both contain Minecraft class aiy; whichever is installed last wins |
| Rei's Minimap 3.2-04 / WMLLStable 21125 | Both contain Minecraft class aiy; whichever is installed last wins |
| Rei's Minimap 3.2-05 / UsefulPlus unversioned | Both contain Minecraft class aiy; whichever is installed last wins |
| Rei's Minimap 3.2-05 / VillageInfo unversioned | Both contain Minecraft class aiy; whichever is installed last wins |
| Rei's Minimap 3.2-05 / WMLLStable 21125 | Both contain Minecraft class aiy; whichever is installed last wins |
| Remote IO 1.11 / Torch Levers 1.3.2 | Both default to block ID 501-502, 504-506 |
| Remote IO 1.9.3a / Torch Levers 1.3.2 | Both default to block ID 501-502, 504-505 |
| ReverseEgg 1.0.1 / SimpleGuns 7.0 | Both default to block ID 210 |
| ReverseEgg 1.0.1 / The Eternal Frost Mod 1.2 | Both default to block ID 210 |
| ReverseEgg 1.0.1 / Toms Mods BlockExpansion 1.2 | Both default to block ID 210 |
| ReverseEgg 1.0.1 / Tornadoes 1.0 | Both default to block ID 210 |
| ReverseEgg 1.0.1 / Tornadoes 1.1 | Both default to block ID 210 |
| ReverseEgg 1.0.1 / Trinia unversioned | Both default to block ID 210 |
| ReverseEgg 1.0.1 / Tropicraft 3.0.5 | Both default to block ID 210 |
| Revolver 1.10.1 / Slenderman 1.4 | Both default to item ID 856 |
| Revolver 1.10.1 / Trading Mod 1.1 | Both default to item ID 856 |
| RingMod 2.0 / Seeds 1.1 | Both default to block ID 200 |
| RingMod 2.0 / SimpleGuns 7.0 | Both default to block ID 200 |
| RingMod 2.0 / Special Cakes unversioned | Both default to block ID 200 |
| RingMod 2.0 / The Eternal Frost Mod 1.2 | Both default to block ID 200 |
| RingMod 2.0 / Transformers 1.3 | Both default to block ID 200 |
| RingMod 2.0 / Trinia unversioned | Both default to item ID 1256-1257 |
| RingMod 2.0 / Weaponizer rv4.1 | Both default to item ID 1256-1263 |
| RingMod 2.0 / Wildcaves 3.0 | Both default to block ID 200 |
| RingMod 2.0 / Xtra Food 1.0.5 | Both default to block ID 200 |
| RingMod 2.0 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| RopePlus unversioned / SDKs Mods 1 | Both default to item ID 2767-2768 |
| RopePlus unversioned / The Eternal Frost Mod 1.2 | Both default to block ID 244 |
| RopePlus unversioned / Tropicraft 3.0.5 | Both default to block ID 244 |
| RunningPad unversioned / Toomuchtnt 1.1 | Both default to block ID 160 |
| RunningPad unversioned / Trampoline Mod 1.8-by | Both default to block ID 160 |
| RunningPad unversioned / YouAreHerobrine mod 1.3 | Both default to block ID 160 |
| SDKs Mods 1 / SecretRoomsMod 4.0 | Both default to block ID 130-133, 135 |
| SDKs Mods 1 / SecretRoomsMod 4.0.2 | Both default to block ID 130-133, 135 |
| SDKs Mods 1 / ServerSportsMod 0.7 | Both default to block ID 130 |
| SDKs Mods 1 / Shelf unversioned | Both default to block ID 132 |
| SDKs Mods 1 / TheFLabsGel 3.1 | Both default to block ID 131-132 |
| SDKs Mods 1 / The Twilight Forest 1.10.1 | Both default to block ID 130, 132-133, 135 |
| SDKs Mods 1 / The Twilight Forest 1.8.0 | Both default to block ID 130-133, 135 |
| SDKs Mods 1 / The Twilight Forest 1.9.0 | Both default to block ID 130-133, 135 |
| SeasonCraftory 0.8.5 / Tall N Deep Mod unversioned | Both contain Minecraft class abn; whichever is installed last wins |
| SeasonCraftory 0.8.5 / TerraFirmaCraft b2-build48g | Both default to block ID 18, 78-79 |
| SeasonCraftory 0.8.5 / TerraFirmaCraft b2-build48g | Both contain Minecraft class abn; whichever is installed last wins |
| SeasonCraftory 0.8.5 / Toomuchtnt 1.1 | Both default to block ID 164 |
| SeasonCraftory 0.8.5 / WASTELAND MOD unversioned | Both contain Minecraft class abn; whichever is installed last wins |
| SeasonCraftory 0.8.5 / Zombires unversioned | Both contain Minecraft class abn; whichever is installed last wins |
| SecretRoomsMod 4.0 / ServerSportsMod 0.7 | Both default to block ID 129-130 |
| SecretRoomsMod 4.0 / Shelf unversioned | Both default to block ID 132 |
| SecretRoomsMod 4.0 / Skyhouse 1.0 | Both default to block ID 125-129 |
| SecretRoomsMod 4.0 / Snail Mod 1.2.0 | Both default to block ID 125 |
| SecretRoomsMod 4.0 / TheFLabsGel 3.1 | Both default to block ID 131-132 |
| SecretRoomsMod 4.0 / Toomuchtnt 1.1 | Both default to block ID 140 |
| SecretRoomsMod 4.0 / The Twilight Forest 1.10.1 | Both default to block ID 130, 132-139 |
| SecretRoomsMod 4.0 / The Twilight Forest 1.8.0 | Both default to block ID 130-138 |
| SecretRoomsMod 4.0 / The Twilight Forest 1.9.0 | Both default to block ID 130-138 |
| SecretRoomsMod 4.0 / Weaponizer rv4.1 | Both default to item ID 500-502 |
| SecretRoomsMod 4.0.2 / ServerSportsMod 0.7 | Both default to block ID 129-130 |
| SecretRoomsMod 4.0.2 / Shelf unversioned | Both default to block ID 132 |
| SecretRoomsMod 4.0.2 / Skyhouse 1.0 | Both default to block ID 125-129 |
| SecretRoomsMod 4.0.2 / Snail Mod 1.2.0 | Both default to block ID 125 |
| SecretRoomsMod 4.0.2 / TheFLabsGel 3.1 | Both default to block ID 131-132 |
| SecretRoomsMod 4.0.2 / Toomuchtnt 1.1 | Both default to block ID 140 |
| SecretRoomsMod 4.0.2 / The Twilight Forest 1.10.1 | Both default to block ID 130, 132-139 |
| SecretRoomsMod 4.0.2 / The Twilight Forest 1.8.0 | Both default to block ID 130-138 |
| SecretRoomsMod 4.0.2 / The Twilight Forest 1.9.0 | Both default to block ID 130-138 |
| SecretRoomsMod 4.0.2 / Weaponizer rv4.1 | Both default to item ID 500-502 |
| SecretRoomsMod 4.6.2.323 / Underground Biomes 0.4d | Both default to block ID 2020-2024 |
| Seeds 1.1 / SimpleGuns 7.0 | Both default to block ID 200-202 |
| Seeds 1.1 / Special Cakes unversioned | Both default to block ID 200-202 |
| Seeds 1.1 / The Eternal Frost Mod 1.2 | Both default to block ID 200-202 |
| Seeds 1.1 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-202 |
| Seeds 1.1 / Transformers 1.3 | Both default to block ID 200-201 |
| Seeds 1.1 / UsefulChest 1.3.8 | Both default to block ID 201 |
| Seeds 1.1 / Wildcaves 3.0 | Both default to block ID 200 |
| Seeds 1.1 / Xtra Food 1.0.5 | Both default to block ID 200-202 |
| Seeds 1.1 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| SensibleEnchanting 4.9 / World Tweaks 1.2.5 | Both contain Minecraft class yl; whichever is installed last wins |
| SensibleEnchanting 4.9 / World Tweaks 2 | Both contain Minecraft class yl; whichever is installed last wins |
| ServerSportsMod 0.7 / Skyhouse 1.0 | Both default to block ID 129 |
| ServerSportsMod 0.7 / The Twilight Forest 1.10.1 | Both default to block ID 130 |
| ServerSportsMod 0.7 / The Twilight Forest 1.8.0 | Both default to block ID 130 |
| ServerSportsMod 0.7 / The Twilight Forest 1.9.0 | Both default to block ID 130 |
| Shelf r1 / Simpleores 2 | Both default to block ID 180 |
| Shelf r1 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Shelf r1 / The Eternal Frost Mod 1.2 | Both default to block ID 180 |
| Shelf r1 / The Spider Queen 5.4 | Both default to block ID 180 |
| Shelf r1 / Undead 0.4 | Both default to block ID 180 |
| Shelf r1 / Undead 0.5 | Both default to block ID 180 |
| Shelf r1 / Undead 04 | Both default to block ID 180 |
| Shelf r1 / UndeadPlus 0.6 | Both default to block ID 180 |
| Shelf r1 / Weaponizer rv4.1 | Both default to block ID 180 |
| Shelf r2 / Simpleores 2 | Both default to block ID 180 |
| Shelf r2 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Shelf r2 / The Eternal Frost Mod 1.2 | Both default to block ID 180 |
| Shelf r2 / The Spider Queen 5.4 | Both default to block ID 180 |
| Shelf r2 / Undead 0.4 | Both default to block ID 180 |
| Shelf r2 / Undead 0.5 | Both default to block ID 180 |
| Shelf r2 / Undead 04 | Both default to block ID 180 |
| Shelf r2 / UndeadPlus 0.6 | Both default to block ID 180 |
| Shelf r2 / Weaponizer rv4.1 | Both default to block ID 180 |
| Shelf unversioned / TheFLabsGel 3.1 | Both default to block ID 132 |
| Shelf unversioned / The Twilight Forest 1.10.1 | Both default to block ID 132 |
| Shelf unversioned / The Twilight Forest 1.8.0 | Both default to block ID 132 |
| Shelf unversioned / The Twilight Forest 1.9.0 | Both default to block ID 132 |
| SimpleGuns 7.0 / Special Cakes unversioned | Both default to block ID 200-202 |
| SimpleGuns 7.0 / Telescope v5.3 | Both contain Minecraft class lr; whichever is installed last wins |
| SimpleGuns 7.0 / The Eternal Frost Mod 1.2 | Both default to block ID 200-208, 210-214 |
| SimpleGuns 7.0 / The Legend of Notch beta1031 | Both default to block ID 205-207 |
| SimpleGuns 7.0 / The Legend of Notch beta1031 | Both default to item ID 5269, 5271 |
| SimpleGuns 7.0 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-210 |
| SimpleGuns 7.0 / Tornadoes 1.0 | Both default to block ID 210 |
| SimpleGuns 7.0 / Tornadoes 1.1 | Both default to block ID 210 |
| SimpleGuns 7.0 / Transformers 1.3 | Both default to block ID 200-201 |
| SimpleGuns 7.0 / Trinia unversioned | Both default to block ID 210-211, 214 |
| SimpleGuns 7.0 / Tropicraft 3.0.5 | Both default to block ID 210-211, 213-214 |
| SimpleGuns 7.0 / Tropicraft 3.0.5 | Both contain Minecraft class lr; whichever is installed last wins |
| SimpleGuns 7.0 / UsefulChest 1.3.8 | Both default to block ID 201 |
| SimpleGuns 7.0 / VariationTorch 1.0.0 | Both default to block ID 211-214 |
| SimpleGuns 7.0 / Wands Mod unversioned | Both default to item ID 5256-5264 |
| SimpleGuns 7.0 / Wildcaves 3.0 | Both default to block ID 200 |
| SimpleGuns 7.0 / Xtra Food 1.0.5 | Both default to block ID 200-205 |
| SimpleGuns 7.0 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| Simpleores 2 / Skyrim Swords 0.0.1 | Both contain Minecraft class uk; whichever is installed last wins |
| Simpleores 2 / Spooncraft Mod 1.0 | Both default to block ID 180 |
| Simpleores 2 / Steel Mod unversioned | Both contain Minecraft class cg, uk; whichever is installed last wins |
| Simpleores 2 / The Eternal Frost Mod 1.2 | Both default to block ID 180-184, 190-194 |
| Simpleores 2 / The Spider Queen 5.4 | Both default to block ID 180-184 |
| Simpleores 2 / TrapCraft 1.03 | Both default to block ID 184, 190-191 |
| Simpleores 2 / Undead 0.4 | Both default to block ID 180 |
| Simpleores 2 / Undead 0.5 | Both default to block ID 180, 182 |
| Simpleores 2 / Undead 04 | Both default to block ID 180 |
| Simpleores 2 / UndeadPlus 0.6 | Both default to block ID 180, 182-184 |
| Simpleores 2 / Weaponizer rv4.1 | Both default to block ID 180-184, 190-191 |
| Single Player Commands 3.2.2 / SkinFixer unversioned | Both contain Minecraft class vq; whichever is installed last wins |
| Single Player Commands 3.2.2 / skinpatch unversioned | Both contain Minecraft class vq; whichever is installed last wins |
| Single Player Commands 3.2.2 / Smart Moving 9.5 | Both contain Minecraft class vq; whichever is installed last wins |
| Single Player Commands 3.2.2 / WorldEditCUI unversioned | Both default to block ID 51 |
| SkinFixer unversioned / skinpatch unversioned | Both contain Minecraft class rv, vq; whichever is installed last wins |
| SkinFixer unversioned / Smart Moving 9.5 | Both contain Minecraft class vq; whichever is installed last wins |
| skinpatch unversioned / Smart Moving 9.5 | Both contain Minecraft class vq; whichever is installed last wins |
| Skyhouse 1.0 / Snail Mod 1.2.0 | Both default to block ID 125 |
| Skyrim Swords 0.0.1 / Steel Mod unversioned | Both contain Minecraft class uk; whichever is installed last wins |
| Slenderman 1.4 / Trading Mod 1.1 | Both default to item ID 856 |
| Smart Moving 9.5 / World Tweaks 1.2.5 | Both contain Minecraft class ki; whichever is installed last wins |
| Smart Moving 9.5 / World Tweaks 2 | Both contain Minecraft class ki; whichever is installed last wins |
| Solar Apocalypse 3.5 / Trinia unversioned | Both default to block ID 252-253 |
| Solar Apocalypse 3.5 / Wildgrass 1.1 | Both default to block ID 251 |
| Soul Shards 1.0.29 / Tinkers' Construct 1.3.4.5 | Both default to block ID 1475 |
| Special Cakes unversioned / The Eternal Frost Mod 1.2 | Both default to block ID 200-202 |
| Special Cakes unversioned / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-202 |
| Special Cakes unversioned / Transformers 1.3 | Both default to block ID 200-201 |
| Special Cakes unversioned / UsefulChest 1.3.8 | Both default to block ID 201 |
| Special Cakes unversioned / Wildcaves 3.0 | Both default to block ID 200 |
| Special Cakes unversioned / Xtra Food 1.0.5 | Both default to block ID 200-202 |
| Special Cakes unversioned / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| Spooncraft Mod 1.0 / The Eternal Frost Mod 1.2 | Both default to block ID 179-180 |
| Spooncraft Mod 1.0 / The Spider Queen 5.4 | Both default to block ID 179-180 |
| Spooncraft Mod 1.0 / Tools Plus 1.0 | Both default to item ID 2256-2260 |
| Spooncraft Mod 1.0 / Undead 0.4 | Both default to block ID 179-180 |
| Spooncraft Mod 1.0 / Undead 0.5 | Both default to block ID 179-180 |
| Spooncraft Mod 1.0 / Undead 03 | Both default to block ID 179 |
| Spooncraft Mod 1.0 / Undead 04 | Both default to block ID 179-180 |
| Spooncraft Mod 1.0 / UndeadPlus 0.6 | Both default to block ID 179-180 |
| Spooncraft Mod 1.0 / Weaponizer rv4.1 | Both default to block ID 180 |
| SpringCoins 1.0.0 / Toomuchtnt 1.1 | Both default to block ID 155 |
| Star Wars mod (Alpha) alpha-0.2.21.2.5 / Trinia unversioned | Both default to block ID 254 |
| Stepup unversioned / ThrowableSlimeballs unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| Stepup unversioned / ZombieCraft unversioned | Both contain Minecraft class acq; whichever is installed last wins |
| Steve's Carts 1.4.4 / The Spider Queen 5.4 | Both default to block ID 173-174 |
| Steve's Carts 1.4.4 / Thirstmod 0.6.3 | Both default to item ID 400-401 |
| Steve's Carts 1.4.4 / UgoCraft unversioned | Both default to block ID 170-171 |
| Steve's Carts 1.4.4 / Useful Storage 1.0 | Both default to block ID 168-170 |
| Steve's Carts 1.5.0 / The Spider Queen 5.4 | Both default to block ID 173-174 |
| Steve's Carts 1.5.0 / Thirstmod 0.6.3 | Both default to item ID 400-401 |
| Steve's Carts 1.5.0 / UgoCraft unversioned | Both default to block ID 170-171 |
| Steve's Carts 1.5.0 / Useful Storage 1.0 | Both default to block ID 168-170 |
| Steve's Carts 1.5.1 / The Spider Queen 5.4 | Both default to block ID 173-174 |
| Steve's Carts 1.5.1 / Thirstmod 0.6.3 | Both default to item ID 400-401 |
| Steve's Carts 1.5.1 / UgoCraft unversioned | Both default to block ID 170-171 |
| Steve's Carts 1.5.1 / Useful Storage 1.0 | Both default to block ID 168-170 |
| Tall N Deep Mod unversioned / TerraFirmaCraft b2-build48g | Both contain Minecraft class abn; whichever is installed last wins |
| Tall N Deep Mod unversioned / WASTELAND MOD unversioned | Both contain Minecraft class abn; whichever is installed last wins |
| Tall N Deep Mod unversioned / Zombires unversioned | Both contain Minecraft class abn; whichever is installed last wins |
| Telescope v5.3 / Tropicraft 3.0.5 | Both contain Minecraft class lr; whichever is installed last wins |
| TerraFirmaCraft b2-build48g / Treecapitator 1.2.5.e | Both default to block ID 17 |
| TerraFirmaCraft b2-build48g / Treecapitator 1.2.5.h | Both default to block ID 17 |
| TerraFirmaCraft b2-build48g / Treecapitator unversioned | Both default to block ID 17 |
| TerraFirmaCraft b2-build48g / TreeFeller 1.3 | Both default to block ID 17 |
| TerraFirmaCraft b2-build48g / WASTELAND MOD unversioned | Both contain Minecraft class abn, alb, aly, rs, wp; whichever is installed last wins |
| TerraFirmaCraft b2-build48g / World Tweaks 2 | Both contain Minecraft class aly; whichever is installed last wins |
| TerraFirmaCraft b2-build48g / World Tweaks unversioned | Both contain Minecraft class aly; whichever is installed last wins |
| TerraFirmaCraft b2-build48g / Zombires unversioned | Both contain Minecraft class abn; whichever is installed last wins |
| TF2 Teleporter, Dispenser and Sentry 1.2.5a / The Eternal Frost Mod 1.2 | Both default to block ID 240-241 |
| TF2 Teleporter, Dispenser and Sentry 1.2.5a / Tropicraft 3.0.5 | Both default to block ID 240-241 |
| Thaumcraft 1.1.2-mc1.6.4 / The Lord of the Rings Mod beta-15 | Both default to item ID 12225-12245 |
| The Eternal Frost Mod 1.2 / The Legend of Notch beta1031 | Both default to block ID 205-207 |
| The Eternal Frost Mod 1.2 / The Spider Queen 5.4 | Both default to block ID 178-186, 189 |
| The Eternal Frost Mod 1.2 / Thirstmod 0.6.3 | Both default to block ID 195-197 |
| The Eternal Frost Mod 1.2 / Toms Mods BlockExpansion 1.2 | Both default to block ID 201-208, 210 |
| The Eternal Frost Mod 1.2 / Tornadoes 1.0 | Both default to block ID 210 |
| The Eternal Frost Mod 1.2 / Tornadoes 1.1 | Both default to block ID 210 |
| The Eternal Frost Mod 1.2 / Transformers 1.3 | Both default to block ID 200-201 |
| The Eternal Frost Mod 1.2 / TrapCraft 1.03 | Both default to block ID 184-191 |
| The Eternal Frost Mod 1.2 / Trinia unversioned | Both default to block ID 210-211, 214-215, 225 |
| The Eternal Frost Mod 1.2 / Tropicraft 3.0.5 | Both default to block ID 210-211, 213-219, 221-248 |
| The Eternal Frost Mod 1.2 / Undead 0.4 | Both default to block ID 179-180 |
| The Eternal Frost Mod 1.2 / Undead 0.5 | Both default to block ID 179-180, 182 |
| The Eternal Frost Mod 1.2 / Undead 03 | Both default to block ID 179 |
| The Eternal Frost Mod 1.2 / Undead 04 | Both default to block ID 179-180 |
| The Eternal Frost Mod 1.2 / UndeadPlus 0.6 | Both default to block ID 179-180, 182-184 |
| The Eternal Frost Mod 1.2 / UsefulChest 1.3.8 | Both default to block ID 201 |
| The Eternal Frost Mod 1.2 / UsefulCrafts 1.4 | Both default to block ID 185 |
| The Eternal Frost Mod 1.2 / VariableDispenser 1.0.1 | Both default to block ID 216 |
| The Eternal Frost Mod 1.2 / VariationTorch 1.0.0 | Both default to block ID 211-215 |
| The Eternal Frost Mod 1.2 / Weaponizer rv4.1 | Both default to block ID 180-191 |
| The Eternal Frost Mod 1.2 / Weaponizer rv4.1 | Both default to item ID 1500-1511, 1515-1528 |
| The Eternal Frost Mod 1.2 / Wildcaves 3.0 | Both default to block ID 200 |
| The Eternal Frost Mod 1.2 / Xtra Food 1.0.5 | Both default to block ID 200-205 |
| The Eternal Frost Mod 1.2 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| The Legend of Notch beta1031 / Toms Mods BlockExpansion 1.2 | Both default to block ID 205-207 |
| The Legend of Notch beta1031 / Xtra Food 1.0.5 | Both default to block ID 205 |
| The Legend of Notch beta1031 / Zombie Hunt 2.02 | Both default to item ID 6456-6462, 6464-6467 |
| The Lord of the Rings Mod beta-15 / Witchery 0.16.3 | Both default to block ID 1860-1913 |
| The Lord of the Rings Mod beta-15 / Witchery 0.20.5 | Both default to block ID 1860-1930 |
| The Spider Queen 5.4 / TrapCraft 1.03 | Both default to block ID 184-186, 189 |
| The Spider Queen 5.4 / UgoCraft unversioned | Both default to block ID 175 |
| The Spider Queen 5.4 / Undead 0.4 | Both default to block ID 175-176, 179-180 |
| The Spider Queen 5.4 / Undead 0.5 | Both default to block ID 175-176, 179-180, 182 |
| The Spider Queen 5.4 / Undead 02 | Both default to block ID 175 |
| The Spider Queen 5.4 / Undead 03 | Both default to block ID 175-176, 179 |
| The Spider Queen 5.4 / Undead 04 | Both default to block ID 175-176, 179-180 |
| The Spider Queen 5.4 / UndeadPlus 0.6 | Both default to block ID 175-176, 179-180, 182-184 |
| The Spider Queen 5.4 / UsefulCrafts 1.4 | Both default to block ID 185 |
| The Spider Queen 5.4 / Weaponizer rv4.1 | Both default to block ID 180-186, 189 |
| TheFLabsGel 3.1 / The Twilight Forest 1.10.1 | Both default to block ID 132 |
| TheFLabsGel 3.1 / The Twilight Forest 1.8.0 | Both default to block ID 131-132 |
| TheFLabsGel 3.1 / The Twilight Forest 1.9.0 | Both default to block ID 131-132 |
| ThrowableSlimeballs unversioned / UsefulCrafts 1.4 | Both contain Minecraft class aao; whichever is installed last wins |
| ThrowableSlimeballs unversioned / ZombieCraft unversioned | Both contain Minecraft class acq, yr; whichever is installed last wins |
| Throwing Bricks Mod 1.0 / Xtra Food 1.0.5 | Both default to item ID 807 |
| Tiny Mythology Mod 4880293 / Weaponizer rv4.1 | Both default to item ID 1254-1255 |
| Toms Mods BlockExpansion 1.2 / Tornadoes 1.0 | Both default to block ID 210 |
| Toms Mods BlockExpansion 1.2 / Tornadoes 1.1 | Both default to block ID 210 |
| Toms Mods BlockExpansion 1.2 / Transformers 1.3 | Both default to block ID 201 |
| Toms Mods BlockExpansion 1.2 / Trinia unversioned | Both default to block ID 210 |
| Toms Mods BlockExpansion 1.2 / Tropicraft 3.0.5 | Both default to block ID 210 |
| Toms Mods BlockExpansion 1.2 / UsefulChest 1.3.8 | Both default to block ID 201 |
| Toms Mods BlockExpansion 1.2 / Xtra Food 1.0.5 | Both default to block ID 201-205 |
| Toomuchtnt 1.1 / Trampoline Mod 1.8-by | Both default to block ID 160-161 |
| Toomuchtnt 1.1 / YouAreHerobrine mod 1.3 | Both default to block ID 160-161 |
| Toomuchtnt 1.1 / Zombie Hunt 2.02 | Both default to block ID 150-154 |
| Tornadoes 1.0 / Trinia unversioned | Both default to block ID 210 |
| Tornadoes 1.0 / Tropicraft 3.0.5 | Both default to block ID 210 |
| Tornadoes 1.1 / Trinia unversioned | Both default to block ID 210 |
| Tornadoes 1.1 / Tropicraft 3.0.5 | Both default to block ID 210 |
| Trampoline Mod 1.8-by / YouAreHerobrine mod 1.3 | Both default to block ID 160-161 |
| Transformers 1.3 / UsefulChest 1.3.8 | Both default to block ID 201 |
| Transformers 1.3 / Wildcaves 3.0 | Both default to block ID 200 |
| Transformers 1.3 / Xtra Food 1.0.5 | Both default to block ID 200-201 |
| Transformers 1.3 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| TrapCraft 1.03 / UndeadPlus 0.6 | Both default to block ID 184 |
| TrapCraft 1.03 / UsefulCrafts 1.4 | Both default to block ID 185 |
| TrapCraft 1.03 / Weaponizer rv4.1 | Both default to block ID 184-191 |
| Treecapitator 1.2.5.e / TreeFeller 1.3 | Both default to block ID 17 |
| Treecapitator 1.2.5.h / TreeFeller 1.3 | Both default to block ID 17 |
| Treecapitator unversioned / TreeFeller 1.3 | Both default to block ID 17 |
| Trinia unversioned / Tropicraft 3.0.5 | Both default to block ID 210-211, 214-215, 225 |
| Trinia unversioned / VariationTorch 1.0.0 | Both default to block ID 211, 214-215 |
| Trinia unversioned / Weaponizer rv4.1 | Both default to item ID 1256-1257 |
| Tropicraft 3.0.5 / VariableDispenser 1.0.1 | Both default to block ID 216 |
| Tropicraft 3.0.5 / VariationTorch 1.0.0 | Both default to block ID 211, 213-215 |
| Tropicraft 3.0.5 / World Tweaks 1.2.5 | Both contain Minecraft class zg; whichever is installed last wins |
| Tropicraft 3.0.5 / World Tweaks 2 | Both contain Minecraft class zg; whichever is installed last wins |
| UgoCraft unversioned / Undead 0.4 | Both default to block ID 175 |
| UgoCraft unversioned / Undead 0.5 | Both default to block ID 175 |
| UgoCraft unversioned / Undead 02 | Both default to block ID 175 |
| UgoCraft unversioned / Undead 03 | Both default to block ID 175 |
| UgoCraft unversioned / Undead 04 | Both default to block ID 175 |
| UgoCraft unversioned / UndeadPlus 0.6 | Both default to block ID 175 |
| UgoCraft unversioned / Useful Storage 1.0 | Both default to block ID 170 |
| Undead 0.4 / UndeadPlus 0.6 | Both default to block ID 175-176, 179-180 |
| Undead 0.4 / UndeadPlus 0.6 | Both default to item ID 4757, 4759 |
| Undead 0.4 / Weaponizer rv4.1 | Both default to block ID 180 |
| Undead 0.5 / UndeadPlus 0.6 | Both default to block ID 175-176, 179-180, 182 |
| Undead 0.5 / UndeadPlus 0.6 | Both default to item ID 4757, 4759, 4762-4763 |
| Undead 0.5 / Weaponizer rv4.1 | Both default to block ID 180, 182 |
| Undead 02 / UndeadPlus 0.6 | Both default to block ID 175 |
| Undead 03 / UndeadPlus 0.6 | Both default to block ID 175-176, 179 |
| Undead 04 / UndeadPlus 0.6 | Both default to block ID 175-176, 179-180 |
| Undead 04 / UndeadPlus 0.6 | Both default to item ID 4757, 4759 |
| Undead 04 / Weaponizer rv4.1 | Both default to block ID 180 |
| UndeadPlus 0.6 / Weaponizer rv4.1 | Both default to block ID 180, 182-184 |
| UsefulChest 1.3.8 / Xtra Food 1.0.5 | Both default to block ID 201 |
| UsefulCrafts 1.4 / Weaponizer rv4.1 | Both default to block ID 185 |
| UsefulCrafts 1.4 / World Tweaks 2 | Both contain Minecraft class qr; whichever is installed last wins |
| UsefulCrafts 1.4 / World Tweaks unversioned | Both contain Minecraft class qr; whichever is installed last wins |
| UsefulPlus unversioned / VillageInfo unversioned | Both contain Minecraft class aiy; whichever is installed last wins |
| UsefulPlus unversioned / WMLLStable 21125 | Both contain Minecraft class aiy; whichever is installed last wins |
| VillageInfo unversioned / WMLLStable 21125 | Both contain Minecraft class aiy; whichever is installed last wins |
| WASTELAND MOD unversioned / World Tweaks 2 | Both contain Minecraft class aly, sb; whichever is installed last wins |
| WASTELAND MOD unversioned / World Tweaks unversioned | Both contain Minecraft class aly, sb; whichever is installed last wins |
| WASTELAND MOD unversioned / You Did This To Yourself 2 | Both contain Minecraft class xq; whichever is installed last wins |
| WASTELAND MOD unversioned / Zombires unversioned | Both contain Minecraft class abn; whichever is installed last wins |
| Wildcaves 3.0 / Xtra Food 1.0.5 | Both default to block ID 200 |
| Wildcaves 3.0 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| Xtra Food 1.0.5 / YouAreHerobrine mod 1.3 | Both default to block ID 200 |
| ZombieCraft unversioned / Zombires unversioned | Both contain Minecraft class ajg; whichever is installed last wins |

## Limits

- Only numbers written in the code or in a bundled config are found. No finding does not prove two mods work together.
- Item numbers include Minecraft's +256 offset when read from code. RedPower's come from its config file as written.
- Biome and entity IDs are only partly covered.
- A short class name usually means a replaced Minecraft class. The game's own jar was not available to compare with.
