# Getting started

## Requirements
- Mount & Blade II: Bannerlord **1.5.7**, with or without the War Sails expansion. Earlier versions of the game, 1.4.8 among them, are not supported.
- [Harmony](https://www.nexusmods.com/mountandblade2bannerlord/mods/2006), loaded first in the launcher, above the game's own modules (Native, SandBox Core, SandBox...).
- [UIExtenderEx](https://www.nexusmods.com/mountandblade2bannerlord/mods/2102), loaded right below Harmony, also above the game's own modules. Kingdoms Alive adds its tabs, pages and lines to the game's own screens through it instead of replacing those screens, so other mods that add to the same screens (the encyclopedia, the clan and kingdom screens) work beside it.

## Installing
1. Install Harmony and UIExtenderEx.
2. If an older version of the mod is in your **Modules** folder, **delete its CampaignImprovements folder first** (see [Updating](#updating)).
3. Download the main file and extract its **CampaignImprovements** folder into your game's **Modules** folder, for example:
   `C:\Program Files (x86)\Steam\steamapps\common\Mount & Blade II Bannerlord\Modules`
4. If Windows blocks the file: right-click `Modules\CampaignImprovements\bin\Win64_Shipping_Client\CampaignImprovements.dll`, choose **Properties** and tick **Unblock**.
5. Open the launcher, go to the **Mods** tab and enable **Kingdoms Alive - Campaign and Diplomacy Overhaul**. The order: Harmony first, UIExtenderEx right below it, both above the game's own modules (Native, SandBox Core, SandBox...). Kingdoms Alive below the game's modules.

!!! note "Why is the folder called CampaignImprovements?"
    That was the mod's first name. The folder and the settings file keep it so that updates and saves keep working.

## Translations { #translations }
Kingdoms Alive can be played in **Español (LA)**, **Português (BR)**, **Русский**, **Türkçe**, **简体中文**, **한국어**, **Polski** and **Français**. Each language is a small optional download of its own, in the files of the mod's Nexus page.

1. Download the file for your language, with **the same version as your Kingdoms Alive**.
2. Extract its folder (for example **KingdomsAliveSP**) into the same **Modules** folder, next to **CampaignImprovements**.
3. In the launcher, enable it (for example **Kingdoms Alive - Español (LA)**) **below** Kingdoms Alive.
4. Play with the game set to that language.

!!! note
    The translations were made by AI and reviewed by AI, and have not yet been read through by native speakers. The Chinese one builds on the Chinese community's own translation. The settings of the mod in Mod Configuration Menu are translated too, from the first start. Some numbers and a few phrases built by the code stay in English. A language file from an older version of the mod makes the launcher warn you, and the newer texts show in English: update it with the mod.

## Updating { #updating }
**Delete the old CampaignImprovements folder** in **Modules**, then extract the new one (and the same with your language folder, if you use one). Extracting over the old folder leaves files of the old version behind, and the game would show some of the mod's screens twice. If the mod finds such files, a red message on the game's main menu tells you so. Your campaign carries on, and your settings file is kept: it lives in your Documents folder, not in the mod's. New switches are added to your settings file with their default values (almost all on), and switches of features that are gone are dropped from it.

If you use **Arms of the Faithful**, the optional add-on that gives the warriors of the faiths their arms and colors, update it with Kingdoms Alive.

!!! note "Loading a 2.7.1 campaign"
    A campaign from 2.7.1 carries on in 2.8.0. Keep a copy of your save first. The counties are given out the first time you load it, each to the clan that holds its town, as in a new campaign. What 2.8.0 adds then starts from that day.

## New or existing campaign?

!!! warning "Start a new campaign with the mod, and keep it to the end"
    The mod is best played from the first day of a campaign, and it is **not meant to be removed halfway**. Taking it out of a campaign in progress can break that save.

- It can be added to a campaign in progress, and everything starts working from the day you load it, but a new campaign is the way it is meant to be played.
- Some features build up over time (tension between kingdoms, the grievances of the lords, plots, the courts of AI rulers, vassal kingdoms), so give them a few weeks of game time.
- One of the biggest changes is on from the start, and you will feel it from your first days: [Smarter warlords](features/command-your-armies.md#smarter-warlords-on-by-default), AI lords and armies who see as you do and wage war more wisely. It can be turned off in the game's options or in the [settings](settings.md).
- Another is **off by default** and yours to turn on: [recruitment by the land](features/recruitment.md), where men come from the villages, towns and castles of their lord and are missed there, and veterans are made, not bought. Turn it on in **Options > Mod Options > Kingdoms Alive > Troops and armies > Recruitment by the land**, or set `"RecruitmentEnabled": true` in the [settings file](settings.md).

## Removing the mod
Do not remove it from a campaign you want to keep playing. If you do, keep a copy of your save first: the campaign may no longer load, or may misbehave. Things the mod had under way (an envoy or companion away on an errand and its quest log entry, a feast or hunt, a civil war, a court, a vassal kingdom) stay as they were at that moment or are lost. Some of these are kept in your save as quests of the mod's own (your rival, your mercenary service and its tasks, anyone you sent away), and the Unsworn troops are the mod's own too: without the mod, a save that holds them may not load.

## Compatibility
- **Not compatible with the "Diplomacy" mod** or other mods that replace how AI kingdoms decide on war and peace. Despite the name, this is not an add-on for it.
- If a game update changes the game's war formula, the mod's war scoring switches itself off instead of breaking.
- The launcher may show a version warning on game versions other than 1.5.7. The mod has not been tested there.

## Story mode, sandbox, normal or fast mode
Everything works in all of them. Most testing was done in sandbox campaigns in fast mode. While a story quest is under way, you cannot raise a rebellion or ride with one: the option is grayed out and tells you why. Leaving your kingdom would break the quest.
