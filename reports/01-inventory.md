# Complete inventory

235 files, 103,257,259 bytes. 234 are archives and all but `Mods.txt`, an old file list, are cataloged. The full table is in `01-inventory.csv`; the scan data is in `inventory/collection.json`.

- Archives that could not be read: none
- Bundled programs, scripts or unsafe paths: none
- Archives packed inside another archive: `MineFactoryReloadedBC3.zip`, `Minechem V1.6 - 1.2.5.zip`, `The RC Mod v2.1[1.2.5].zip`

## Two batches

The files' own dates show two arrivals: 190 on 2017-07-16, 45 on 2025-10-13. The October 2025 batch is a matching set that includes `Mods.txt` and the launcher-named jars.

## Behavior worth knowing about

Descriptions, not verdicts. No file was run, and a scan cannot prove a file safe.

| File | Behavior | Where |
| --- | --- | --- |
| ComputerCraft1.4.zip | opens a web address | dan200/computer/core/HTTPRequest$1 |
| ComputerCraft1.4.zip | starts another program | org/luaj/vm2/lib/jse/JseIoLib, org/luaj/vm2/lib/jse/JseOsLib |
| ComputerCraft1.41.zip | opens a web address | dan200/computer/core/HTTPRequest$1 |
| ComputerCraft1.41.zip | starts another program | org/luaj/vm2/lib/jse/JseIoLib, org/luaj/vm2/lib/jse/JseOsLib |
| CraftingTableIIIB1.8.zip | opens a web address | mod_CraftingTableIII |
| InvTweaks-1.41b-1.2.4.zip | opens a web page | InvTweaksGuiSettings |
| MAtmos_packaged.zip | opens a web address | MAtExpansionFetcher, MAtUpdateNotifier |
| PowerCraft_v3-4-5_mc1-2-5.zip | opens a web address | PCco_ThreadCheckUpdates, PCco_ThreadDownloadTranslations |
| PowerCraft_v3-4-5_mc1-2-5.zip | opens a web page | PCco_GuiUpdateNotification |
| PowerCraft_v3-4-9_mc1-2-5.zip | opens a web address | PCco_ThreadCheckUpdates, PCco_ThreadDownloadTranslations |
| PowerCraft_v3-4-9_mc1-2-5.zip | opens a web page | PCco_GuiUpdateNotification |
| Treecapitator 1.2.5.h.zip | opens a web address | mod_treecapitator |
| [1.2.5] Mine & Blade - Battlegear - 2.7.5.zip | opens a web address | mod_UpdateManager, vazkii/updatemanager/ChangelogGui, vazkii/updatemanager/ModListGui |
| [1.2.5] Mine & Blade - Battlegear - 2.7.5.zip | starts another program | vazkii/updatemanager/ChangelogGui, vazkii/updatemanager/ModListGui |
| [1.2.5]ArmorStatusHUDv1.2.zip | opens a web address | bspkrs/util/ModVersionChecker |
| [1.2.5]ReiMinimap_v3.2_04.zip | opens a web address | reifnsk/minimap/ReiMinimap$1 |
| [1.2.5]ReiMinimap_v3.2_04.zip | opens a web page | reifnsk/minimap/ReiMinimap |
| [1.2.5]ReiMinimap_v3.2_05.zip | opens a web address | reifnsk/minimap/ReiMinimap$1 |
| [1.2.5]ReiMinimap_v3.2_05.zip | opens a web page | reifnsk/minimap/ReiMinimap |
| [1.2.5]Treecapitator.ML.1.2.5.r01.zip | opens a web address | bspkrs/util/ModVersionChecker |
| forestry-client-A-1.4.8.0.jar | opens a web address | forestry/core/config/Version |
| forestry-client-A-1.4.8.6.jar | opens a web address | forestry/core/config/Version |
| forestry-client-A-1.4.9.13.jar | opens a web address | forestry/core/config/Version |
| Jar Mods/9fdb49e5-f2ff-42eb-b6dc-fb5e09891665.jar | loads code from another location | cpw/mods/fml/common/ModClassLoader |
| Jar Mods/9fdb49e5-f2ff-42eb-b6dc-fb5e09891665.jar | opens a network connection | adl |
| Jar Mods/9fdb49e5-f2ff-42eb-b6dc-fb5e09891665.jar | opens a web address | adl, paulscode/sound/codecs/CodecIBXM |
| Jar Mods/GuiAPI-0.14.4-1.2.5.zip | opens a web address | GuiWidgetScreen$1, de/matthiasmann/twl/renderer/lwjgl/BitmapFont, de/matthiasmann/twl/renderer/lwjgl/LWJGLCacheContext |
| Jar Mods/NotEnoughItems-Client 1.3.0.1.zip | starts another program | codechicken/nei/TMIUninstaller |
| Jar Mods/OptiFine_1.2.5_HD_C6.zip | opens a web address | VersionCheckThread |
| Jar Mods/Sound Enabler.zip | opens a web address | ck |
| Jar Mods/forge-1.2.5-3.4.9.171-client.zip | loads code from another location | cpw/mods/fml/common/ModClassLoader |
| Jar Mods/forge-1.2.5-3.4.9.171-client.zip | opens a network connection | adl |
| Jar Mods/forge-1.2.5-3.4.9.171-client.zip | opens a web address | adl, paulscode/sound/codecs/CodecIBXM |
