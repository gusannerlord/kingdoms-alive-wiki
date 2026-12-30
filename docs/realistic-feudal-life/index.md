# Realistic Feudal Life

Realistic Feudal Life (RFL) is a separate mod from the author of Kingdoms Alive. It has most of what Kingdoms Alive has, and it ties armies to the land: each town and castle keeps a levy, each lord brings the men his fief owes, and land passes from parent to child by the law of the kingdom.

These pages describe version **1.6.3**.

!!! warning "Do not use it together with Kingdoms Alive"
    The two mods change the same parts of the game. Turn on one or the other, never both. A Kingdoms Alive save does not work in RFL.

## How to get it

- **1.6.3** is a public test on the [Realistic Feudal Life Discord](https://discord.gg/QHscUYM9hv).
- **1.4.0** is the version on Nexus. [What is new since then](#new-since-nexus) is at the end of this page.

You need Bannerlord **1.5.7**, with or without War Sails.

1. Install [Harmony](https://www.nexusmods.com/mountandblade2bannerlord/mods/2006) and [UIExtenderEx](https://www.nexusmods.com/mountandblade2bannerlord/mods/2102). [Mod Configuration Menu](https://www.nexusmods.com/mountandblade2bannerlord/mods/612) is optional and adds the options screen.
2. Extract the mod into the "Modules" folder of the game.
3. In the launcher, place Harmony first, then UIExtenderEx, then the game's own modules, then Realistic Feudal Life. Turn Kingdoms Alive off.
4. Start a new campaign. If you already play RFL, your save keeps working when you update.

New to the mod? **Realistic Feudal Life: Tutorial** in the main menu teaches the seat, the levy and calling an army.

## What is its own

- [The levy](levy.md): the men each fief keeps, how to call them, what it costs the land, noble troops and training buildings.
- [Calling an army](armies.md): who you can call, how many men they owe, and how to answer a call.
- [Parties and wages](parties-and-wages.md): one party per fief, party size, war wages, garrisons, patrols, free companies and household lines.
- [Estates](estates.md): land you can buy in villages.
- [Inheritance and marriage](inheritance.md): who gets the land when a lord dies, regents, and who marries whom.
- [Settings](settings.md): the options players look for most.
- [Ultra Realism Mode](ultra-realism/index.md): a separate module with medieval prices and wages.

## Which Kingdoms Alive pages also hold

The rest of this wiki is written for Kingdoms Alive. RFL works the same way in these, apart from small differences in numbers:

- **War and politics:** [War and peace](../features/war-and-peace.md) (war goals, the war score, peace talks, advice to your ruler), [Win the council over](../features/council.md), [Laws of the crown](../features/crown-laws.md), [Vassal kingdoms](../features/vassal-realms.md), [Civil war](../features/civil-war.md), [Factions](../features/factions.md), [Rights to fiefs](../features/fief-rights.md), [Dukes, counts and barons](../features/titles.md), [The Empire's own ways](../features/empire.md), [Assembly](../features/assembly.md)
- **Life as a lord:** [Feasts](../features/feasts.md), [Hunts](../features/hunts.md), [Faiths](../features/faiths.md), [Faith and ways](../features/faith-and-ways.md), [Envoys](../features/envoys.md), [Your rival](../features/rival.md), [Duels](../features/duels.md), [Captives](../features/captives.md), [Retainers](../features/retainers.md)
- **Service:** [Mercenary contracts](../features/mercenary-contracts.md), [The King's Writ](../features/kings-writ.md)

These hold only in part:

| Page | What is different in RFL |
|---|---|
| [Recruitment by the land](../features/recruitment.md) | **On** by default. Each man you recruit costs his village 1 hearth or his town 1 prosperity, twice as much as in Kingdoms Alive. Young nobles come forward half as often. What the page says about wages does not apply: see [Parties and wages](parties-and-wages.md). |
| [Squire service](../features/squire.md) | Your lord pays you 33 denars a day as his squire, and then 66 as his knight, plus the wages of 10 or 20 soldiers. The Captain of the Guard of his seat gives you those soldiers. After your time as a squire you can go on as his knight. |
| [Royal court](../features/royal-court.md) | The Marshal gives the fiefs of the kingdom up to 5% more levy, not more militia. |
| [Command your armies](../features/command-your-armies.md) | The Marshal, his orders and the smarter warlords hold. Who comes to an army, and with how many men, follows [RFL's own rules](armies.md). |
| [Landed knights](../features/landed-knights.md) | They are called **manor lords**. You can ask a lord for land from clan tier 2, not 1. A lord takes the land back only when he truly hates the knight (relation −75, not −30). They marry, and their clan passes to their heir. An AI lord never gives one a second village, nor lets one go for lack of gold. A manor lord left without land, you included, has 100 days to find some. His village keeps a levy of its own. |
| [Traitors and the clans of a kingdom](../features/realm-houses.md) | RFL has **no** new clans raised by a ruler, no knights hired into a clan, and no landless clans let go for lack of land. New clans come from [inheritance](inheritance.md). |
| [The crown and its claim](../features/succession.md) | A child can inherit the crown, and a [regent](inheritance.md#regents) rules until the child comes of age. When you die, your heir is the one the law names, not one you choose freely. |
| [Dukes, counts and barons](../features/titles.md) | You do not pay to call your vassals to your banner. You [call an army](armies.md). |
| [Works in a village](../features/village-works.md) | Four more works: [three for the levy](levy.md#village-works) and a Barracks that makes a manor lord's men-at-arms cheaper. |
| [Companies for hire](../features/free-companies.md) | Fewer men and another price. See [Free companies](parties-and-wages.md#free-companies). |
| [Other changes](../features/other-changes.md) | Siege preparations take **twice** as long as in the base game, not half as long again. |

!!! note
    On those pages, read `RealisticFeudalLife.json` where they say `CampaignImprovements.json`, and **Realistic Feudal Life** where they say **Kingdoms Alive** in the Mod Options.

## Other differences

- **Swearing to a ruler.** To become a vassal you need clan tier 3 and 10 relation with the ruler. The base game asks for clan tier 2.
- **Council votes.** Only clans with a town or a castle vote and make proposals. The ruling clan always does.
- **Lord Needs Horses.** The lord pays by the price of the horses in the three nearest towns, or farther ones if those have too few. He asks for 1 to 5 horses. The base game asks for 3 to 13.
- **War horses** breed a third as fast as in the base game, so they are scarcer.
- **Looters and bandits** no longer grow as you progress. Looters come in bands of 5 to 20 men, bandits in bands of 5 to 30. Caravans, patrols, pirates and deserters are smaller too.
- **Income.** Town tariffs are half of the base game's. A town or castle pays 0.30 denars of tax for each point of prosperity, not 0.35.
- **Mercenary clans** ask 3,000 denars for each clan tier to sign with a kingdom, instead of 1,000 in Kingdoms Alive.
- **Ships** (War Sails). When a lord's party breaks up or loses on land, its ships stay with the clan. In a new campaign, clans with land start with ships.

## New since the Nexus version { #new-since-nexus }

| Version | What it added |
|---|---|
| 1.4.1 | Called lords explain why they do not come. Marriages by rank. |
| 1.4.2 | When voting on a white peace, clans count the places and prisoners given back. |
| 1.5.0 | A new war score. Veterans in the taverns. Seven base game policies fixed. AI lords who flee leave their baggage behind. |
| 1.6.0 | Clans vote on policies by what they gain or lose, and you can talk them round. Vassals give their ruler advice on peace. Relief armies set out sooner. The King's Writ can be carried out with any troops. |
| 1.6.1 | Clearer texts. Lord Needs Horses pays market prices. |
| 1.6.2 | When you answer a call, you can promise all your levy at home. Lord Needs Horses asks for fewer horses. |
| 1.6.3 | AI armies on their way to a siege buy their food first in towns of their own kingdom. |
