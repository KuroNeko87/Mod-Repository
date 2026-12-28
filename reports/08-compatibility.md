# Compatibility database

The data is in `08-compatibility.json`. It covers 222 releases and 141 potential conflicts. Everything here comes from reading the files, and nothing was confirmed by running them. IDs are defaults that a config file can change.

| Kind of finding | Count |
| --- | --- |
| block-id | 99 |
| on-top-of-forge | 24 |
| vanilla-block-replaced | 6 |
| class-replacement | 6 |
| item-id | 4 |
| block-id-vanilla | 2 |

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
| FarmCraftory 1.6.6 | Appears to replace Minecraft block 60 on purpose (BlockRuneFarmland) |
| MineColony rc20 | Default block IDs 97-103, 105-110 are already used by Minecraft 1.2.5 |
| MineFactory Reloaded 1.5.3 | Default block IDs 124 are already used by Minecraft 1.2.5 |
| Railcraft 5.4.7b | Appears to replace Minecraft block 85 on purpose (BlockFenceReplacement) |
| Railcraft 6.0.0pre25 | Appears to replace Minecraft block 85 on purpose (BlockFenceReplacement) |
| SeasonCraftory 0.8.5 | Appears to replace Minecraft block 2, 18, 78-79 on purpose (BlockRemoveIce, BlockRemoveSnow, BlockSnowLeaves, BlockSpringGrass) |
| Treecapitator 1.2.5.e | Appears to replace Minecraft block 17 on purpose (BlockTree) |
| Treecapitator 1.2.5.h | Appears to replace Minecraft block 17 on purpose (BlockTree) |
| Additional Buildcraft Objects build-100 / The Aether 1.9-pre1 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / Jammy Furniture Mod 3.6 | Both default to block ID 200 |
| Additional Buildcraft Objects build-100 / Transformers 1.3 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / The Aether 1.9-pre1 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / Jammy Furniture Mod 3.6 | Both default to block ID 200 |
| Additional Buildcraft Objects latest / Transformers 1.3 | Both default to block ID 200 |
| Advanced Machines 1.5 / The Aether 1.9-pre1 | Both default to block ID 188 |
| The Aether 1.9-pre1 / BuildCraft-IndustrialCraft Crossover ib-0.08 | Both default to block ID 210-212 |
| The Aether 1.9-pre1 / ChefCraftory pre1.3.4 | Both default to block ID 167-169 |
| The Aether 1.9-pre1 / Compact Solar Arrays 2.3.2.10 | Both default to block ID 183 |
| The Aether 1.9-pre1 / ComputerCraft 1.4 | Both default to block ID 207-210 |
| The Aether 1.9-pre1 / ComputerCraft 1.41 | Both default to block ID 207-210 |
| The Aether 1.9-pre1 / Equivalent Exchange 2 1.4.6.7 | Both default to block ID 175-179 |
| The Aether 1.9-pre1 / FruitCraftory 1.0.4 | Both default to block ID 170-172 |
| The Aether 1.9-pre1 / Immibis Core 49.1.1 | Both default to block ID 194 |
| The Aether 1.9-pre1 / Immibis Core 49.2.1 | Both default to block ID 194 |
| The Aether 1.9-pre1 / Iron Chests 3.4.2.28 | Both default to block ID 181 |
| The Aether 1.9-pre1 / Iron Chests 3.8.0.40 | Both default to block ID 181 |
| The Aether 1.9-pre1 / Jammy Furniture Mod 3.6 | Both default to block ID 200-219 |
| The Aether 1.9-pre1 / Logistics Pipes 0.5.0.8 | Both default to block ID 201 |
| The Aether 1.9-pre1 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class xt, so it goes in after Forge and may undo part of it |
| The Aether 1.9-pre1 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class xt, so it goes in after Forge and may undo part of it |
| The Aether 1.9-pre1 / More Pistons 1.0 | Both default to block ID 210-219 |
| The Aether 1.9-pre1 / Pam's DesertCraft 1.7 | Both default to block ID 192, 203-204 |
| The Aether 1.9-pre1 / Pam's EarthCraft 1.6.5 | Both default to block ID 167, 206-212 |
| The Aether 1.9-pre1 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 165-166, 168-170, 189-191, 215-217 |
| The Aether 1.9-pre1 / Power Converters 1.3.4 | Both default to block ID 190 |
| The Aether 1.9-pre1 / Railcraft 5.4.7b | Both default to block ID 202, 204-205, 207-209 |
| The Aether 1.9-pre1 / Railcraft 6.0.0pre25 | Both default to block ID 202, 204-205, 207-211 |
| The Aether 1.9-pre1 / Steve's Carts 1.4.4 | Both default to block ID 168-174 |
| The Aether 1.9-pre1 / Steve's Carts 1.5.1 | Both default to block ID 168-174 |
| The Aether 1.9-pre1 / Transformers 1.3 | Both default to block ID 200-201 |
| The Aether 1.9-pre1 / Tropicraft 3.0.5 | Both default to block ID 210-211, 213-219 |
| Armor Stand 1.2.5 / The Twilight Forest 1.10.1 | Both default to block ID 135 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / ComputerCraft 1.4 | Both default to block ID 210 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / ComputerCraft 1.41 | Both default to block ID 210 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / Jammy Furniture Mod 3.6 | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / More Pistons 1.0 | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / Pam's EarthCraft 1.6.5 | Both default to block ID 210-212 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / Railcraft 6.0.0pre25 | Both default to block ID 210-211 |
| BuildCraft-IndustrialCraft Crossover ib-0.08 / Tropicraft 3.0.5 | Both default to block ID 210-211 |
| Better Dungeons 0.94 / Jammy Furniture Mod 3.6 | Both default to block ID 241 |
| Better Dungeons 0.94 / Pam's EarthCraft 1.6.5 | Both default to block ID 241 |
| Better Dungeons 0.94 / Tropicraft 3.0.5 | Both default to block ID 241 |
| burn 1.2.5c / Jammy Furniture Mod 3.6 | Both default to block ID 234 |
| burn 1.2.5c / Tropicraft 3.0.5 | Both default to block ID 234 |
| ChefCraftory pre1.3.4 / Pam's EarthCraft 1.6.5 | Both default to block ID 167 |
| ChefCraftory pre1.3.4 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 168-169 |
| ChefCraftory pre1.3.4 / Steve's Carts 1.4.4 | Both default to block ID 168-169 |
| ChefCraftory pre1.3.4 / Steve's Carts 1.5.1 | Both default to block ID 168-169 |
| ComputerCraft 1.4 / Jammy Furniture Mod 3.6 | Both default to block ID 207-210 |
| ComputerCraft 1.4 / More Pistons 1.0 | Both default to block ID 210 |
| ComputerCraft 1.4 / Pam's EarthCraft 1.6.5 | Both default to block ID 207-210 |
| ComputerCraft 1.4 / Railcraft 5.4.7b | Both default to block ID 207-209 |
| ComputerCraft 1.4 / Railcraft 6.0.0pre25 | Both default to block ID 207-210 |
| ComputerCraft 1.4 / Tropicraft 3.0.5 | Both default to block ID 210 |
| ComputerCraft 1.41 / Jammy Furniture Mod 3.6 | Both default to block ID 207-210 |
| ComputerCraft 1.41 / More Pistons 1.0 | Both default to block ID 210 |
| ComputerCraft 1.41 / Pam's EarthCraft 1.6.5 | Both default to block ID 207-210 |
| ComputerCraft 1.41 / Railcraft 5.4.7b | Both default to block ID 207-209 |
| ComputerCraft 1.41 / Railcraft 6.0.0pre25 | Both default to block ID 207-210 |
| ComputerCraft 1.41 / Tropicraft 3.0.5 | Both default to block ID 210 |
| Doggy Talents 2.2.1 / Pam's HarvestCraft 5.3.8.2 | Both default to item ID 5257-5258, 5262-5268 |
| Factorization unversioned / Grimoire of Gaia 1.0.8 | Both default to block ID 253-254 |
| Factorization unversioned / Jammy Furniture Mod 3.6 | Both default to block ID 252-253 |
| Factorization unversioned / MineChem 1.6 | Both default to block ID 253 |
| FarmCraftory 1.6.6 / RedPower 2 2.0pr5b2 | Both default to block ID 145 |
| FishCraftory 2.0.1 / RedPower 2 2.0pr5b2 | Both default to block ID 150 |
| Fishing Block v3 / HappyCampers 2.7 | Both default to block ID 160 |
| FruitCraftory 1.0.4 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 170 |
| FruitCraftory 1.0.4 / Steve's Carts 1.4.4 | Both default to block ID 170-172 |
| FruitCraftory 1.0.4 / Steve's Carts 1.5.1 | Both default to block ID 170-172 |
| Grimoire of Gaia 1.0.8 / Jammy Furniture Mod 3.6 | Both default to block ID 253 |
| Grimoire of Gaia 1.0.8 / MineChem 1.6 | Both default to block ID 253 |
| ID Resolver patch for Forge 3.3.8.152 forge-3.3.8.152 / Minecraft Forge 3.3.8.152 | Replaces Forge's copy of Minecraft class pb, yr, so it goes in after Forge and may undo part of it |
| ID Resolver patch for Forge 3.3.8.152 forge-3.3.8.152 / Minecraft Forge 3.4.9.171 | Replaces Forge's copy of Minecraft class pb, yr, so it goes in after Forge and may undo part of it |
| Jammy Furniture Mod 3.6 / Logistics Pipes 0.5.0.8 | Both default to block ID 201 |
| Jammy Furniture Mod 3.6 / MineChem 1.6 | Both default to block ID 253 |
| Jammy Furniture Mod 3.6 / More Pistons 1.0 | Both default to block ID 210-220 |
| Jammy Furniture Mod 3.6 / Pam's DesertCraft 1.7 | Both default to block ID 203-204 |
| Jammy Furniture Mod 3.6 / Pam's EarthCraft 1.6.5 | Both default to block ID 206-212, 240-241 |
| Jammy Furniture Mod 3.6 / Pam's EarthCraft 1.6.5 | Both default to item ID 6000-6005 |
| Jammy Furniture Mod 3.6 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 215-217 |
| Jammy Furniture Mod 3.6 / Railcraft 5.4.7b | Both default to block ID 202, 204-205, 207-209 |
| Jammy Furniture Mod 3.6 / Railcraft 6.0.0pre25 | Both default to block ID 202, 204-205, 207-211 |
| Jammy Furniture Mod 3.6 / Transformers 1.3 | Both default to block ID 200-201 |
| Jammy Furniture Mod 3.6 / Tropicraft 3.0.5 | Both default to block ID 210-211, 213-219, 221-248 |
| Jammy Furniture Mod 3.6 / VisBees 1.4.8.3.r1 | Both default to item ID 6000-6006, 6050 |
| Logistics Pipes 0.5.0.8 / Transformers 1.3 | Both default to block ID 201 |
| MineColony rc20 / OptiFine 1.2.5-hd-c6 | Both contain Minecraft class nl; whichever is installed last wins |
| Minecraft Forge 3.3.8.152 / More Pistons 1.0 | Replaces Forge's copy of Minecraft class abc, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Mystcraft 0.8.6b-forge-3.3.7.135 | Replaces Forge's copy of Minecraft class alb, fq, fr, os, ra, xd, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Mystcraft 0.8.6b-other-build | Replaces Forge's copy of Minecraft class alb, fq, fr, os, ra, xd, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / OptiFine 1.2.5-hd-c6 | Replaces Forge's copy of Minecraft class aaw, acq, adz, ct, l, lr, vl, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Player API render-1.4 | Replaces Forge's copy of Minecraft class we, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Rei's Minimap 3.2-04 | Replaces Forge's copy of Minecraft class aiy, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Rei's Minimap 3.2-05 | Replaces Forge's copy of Minecraft class aiy, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Render Player API 1.3 | Replaces Forge's copy of Minecraft class we, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / robotobloks' Realistic Sky Mod unversioned-1.2.5 | Replaces Forge's copy of Minecraft class l, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.3.8.152 / Tropicraft 3.0.5 | Replaces Forge's copy of Minecraft class lr, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / More Pistons 1.0 | Replaces Forge's copy of Minecraft class abc, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Mystcraft 0.8.6b-forge-3.3.7.135 | Replaces Forge's copy of Minecraft class alb, fq, fr, os, ra, xd, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Mystcraft 0.8.6b-other-build | Replaces Forge's copy of Minecraft class alb, fq, fr, os, ra, xd, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / OptiFine 1.2.5-hd-c6 | Replaces Forge's copy of Minecraft class aaw, acq, adz, ct, l, lr, vl, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Player API render-1.4 | Replaces Forge's copy of Minecraft class we, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Rei's Minimap 3.2-04 | Replaces Forge's copy of Minecraft class aiy, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Rei's Minimap 3.2-05 | Replaces Forge's copy of Minecraft class aiy, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Render Player API 1.3 | Replaces Forge's copy of Minecraft class we, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / robotobloks' Realistic Sky Mod unversioned-1.2.5 | Replaces Forge's copy of Minecraft class l, so it goes in after Forge and may undo part of it |
| Minecraft Forge 3.4.9.171 / Tropicraft 3.0.5 | Replaces Forge's copy of Minecraft class lr, so it goes in after Forge and may undo part of it |
| MineFactory Reloaded 1.5.3 / The Twilight Forest 1.10.1 | Both default to block ID 130, 132 |
| More Pistons 1.0 / Pam's EarthCraft 1.6.5 | Both default to block ID 210-212 |
| More Pistons 1.0 / Pam's HarvestCraft 5.3.8.2 | Both default to block ID 215-217 |
| More Pistons 1.0 / Railcraft 6.0.0pre25 | Both default to block ID 210-211 |
| More Pistons 1.0 / Tropicraft 3.0.5 | Both default to block ID 210-211, 213-219 |
| Nether Ores 1.2.3 / RedPower 2 2.0pr5b2 | Both default to block ID 140 |
| OptiFine 1.2.5-hd-c6 / robotobloks' Realistic Sky Mod unversioned-1.2.5 | Both contain Minecraft class l; whichever is installed last wins |
| OptiFine 1.2.5-hd-c6 / Tropicraft 3.0.5 | Both contain Minecraft class lr; whichever is installed last wins |
| Pam's DesertCraft 1.7 / Railcraft 5.4.7b | Both default to block ID 204 |
| Pam's DesertCraft 1.7 / Railcraft 6.0.0pre25 | Both default to block ID 204 |
| Pam's EarthCraft 1.6.5 / Railcraft 5.4.7b | Both default to block ID 207-209 |
| Pam's EarthCraft 1.6.5 / Railcraft 6.0.0pre25 | Both default to block ID 207-211 |
| Pam's EarthCraft 1.6.5 / Tropicraft 3.0.5 | Both default to block ID 210-211, 240-241 |
| Pam's EarthCraft 1.6.5 / VisBees 1.4.8.3.r1 | Both default to item ID 6000-6005 |
| Pam's HarvestCraft 5.3.8.2 / Power Converters 1.3.4 | Both default to block ID 190 |
| Pam's HarvestCraft 5.3.8.2 / Steve's Carts 1.4.4 | Both default to block ID 168-170 |
| Pam's HarvestCraft 5.3.8.2 / Steve's Carts 1.5.1 | Both default to block ID 168-170 |
| Pam's HarvestCraft 5.3.8.2 / Tropicraft 3.0.5 | Both default to block ID 215-217 |
| Player API client-1.5 / skinpatch unversioned | Both contain Minecraft class vq; whichever is installed last wins |
| Player API render-1.4 / Render Player API 1.3 | Both contain Minecraft class we; whichever is installed last wins |
| Player API render-1.4 / skinpatch unversioned | Both contain Minecraft class vq; whichever is installed last wins |
| Railcraft 6.0.0pre25 / Tropicraft 3.0.5 | Both default to block ID 210-211 |
| RedPower 2 2.0pr5b2 / The Twilight Forest 1.10.1 | Both default to block ID 136-139 |

## Limits

- Only numbers written in the code or in a bundled config are found. No finding does not prove two mods work together.
- Item numbers include Minecraft's +256 offset when read from code. RedPower's come from its config file as written.
- Biome and entity IDs are only partly covered.
- A short class name usually means a replaced Minecraft class. The game's own jar was not available to compare with.
