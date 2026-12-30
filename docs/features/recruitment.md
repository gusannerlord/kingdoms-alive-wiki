# Recruitment by the land

In the base game, men are a resource that refills by itself: any lord, or you, can ride into any village, buy whoever is waiting and ride out again, and the village never notices. With Kingdoms Alive, soldiers come from the land and belong to it. A village's young men owe their service to the lord of that land, a thriving place sends more of them than a poor one, every man raised is missed at home, the best of them wait for their own lord, and a veteran is made on campaign, not bought at the well.

!!! note "Off by default"
    Since 2.9.0, recruitment by the land is **off** for a new install: recruitment, perks and garrisons are then the base game's, the castles have no muster masters, and conquered lands give their men as in the base game. If you played an earlier version, your setting is kept. To turn it on: **Options > Mod Options > Kingdoms Alive > Troops and armies > Recruitment by the land**, or set `"RecruitmentEnabled": true` in `CampaignImprovements.json` (see [Settings](../settings.md)). It applies the next time you start the game.

Turned on, the same rules hold for you, the lords of the AI and the garrisons alike.

## Where the men come from

You recruit as in the base game, from the notables of villages and towns, with the game's own recruit screen. What changes is how many men come forward, and who may take them.

- **A rich place sends more.** A crowded, thriving village finds new volunteers faster than a thinly peopled one. A prosperous town faster than a poor one. The recruit screen says so under its title, in words: *"The village has few people, and few young men are left to take up arms."*, *"The town thrives, and there is never a lack of men looking for a soldier's pay."*
- **War stops it.** A village being raided, or burnt and not yet rebuilt, gives no new men, and neither does a town under siege. Those already waiting stay. The screen tells you why: *"Raiders are in the fields. No man will leave his family to join now."*
- **No veterans wait at the well.** A man waiting with a notable grows a little more seasoned the longer he waits, as in the base game, but never into a veteran. The higher ranks are earned in your service.
- **Castles have men too.** Every castle now keeps a muster of its own (see [The castle's muster](#the-castles-muster)).

The priests of the [faiths](faiths.md) and the [sheriffs of the writ](kings-writ.md) keep their own rules for the men they give.

## Every man is missed at home

Each man you raise is a son taken from his family. A village loses a little of its hearths for every man raised there, and a town a little of its prosperity. It is not taken all at once: it is paid off over the next days, and it shows in the game's own breakdown of the village's growth as **"Men gone to war"**. A castle's men come from its villages, the bigger ones giving more.

Raise men in the same village again and again and it shrinks. Spread your recruiting over your lands, or let a village rest, and it grows back.

## The right of levy

The men of a land owe their service to its lord.

**Who is the lord of the land:**

- A village is its landed knight's, if one holds it (see [Landed knights](landed-knights.md)). Otherwise it is the land of the clan that holds its town or castle.
- A town or a castle is the land of the clan that holds it.

**On your own lands**, you may take every man the notables there offer. So may your garrisons, and the landed knights sworn to you, in your lands. Even the best of them are yours: the young nobles (see [Young nobles](#young-nobles)) are kept for you.

**On anyone else's lands** you are an outsider, and so is everyone else: a lord of another kingdom, a mercenary, a clan with no land there, and also the ruler and the great lords, outside their own fiefs. A duke's or a count's vassals hold their lands for him, but the men of those lands answer first to the vassal. An outsider:

- takes only the two cheapest of each notable's men, however much the notable likes him.
- never takes the young nobles waiting there: *"Nobles I keep for {lord}, their lord."*.
- pays a **fee for the right of levy** on top of the price, to the head of the lord's clan. It shows on the recruit screen as **"The right of levy"**, and you are told what you paid: *"You paid ... denars to ...'s steward for the right to recruit men in ...."*.

When others raise men on your lands, the fee comes to you: *"... recruited ... men on your lands and paid ... for the right."*

The notables say it in their own words when a man is closed to you: *"These men owe service to {lord}. Their lord's own retinue comes first."*

**At war with the place**, nobody there gives you a man: *"This place is at war with you. No one here will go with you."*

**A notable who dislikes you** gives even the lord of the land only part of his men: *"The custom owes you some of these men, and you shall have them. The rest will not march for you while there is bad blood between us."* Mend the relation and the rest will follow you.

**No skill opens more men.** The game's perks that opened more of a notable's men do something else now, for you and the lords of the AI alike, and their descriptions in the game say so:

- **Combat Tips**: each man raised from a notable of your culture comes with up to 75 experience of drill, never enough to rise at once.
- **Firebrand** and **Flexible Ethics**: as governor, more volunteers a day (+30%), in the villages of the town or castle governed for Firebrand, from the merchants, artisans and gang leaders of the town governed for Flexible Ethics.
- **Engineering Guilds**: as governor, +1 prosperity a day in the town or castle governed.
- **Artisan Community**: the fee for the right of levy you pay is cut by half.

**Serving for pay.** While your clan serves a kingdom as mercenaries, you may take one more of each notable's men than other outsiders, in the lands of the kingdom that pays you.

## Conquered lands { #conquered-lands }

A people does not take up arms for its conquerors overnight. When a town or castle passes to another kingdom, by siege or at the peace table, and its people differ from that kingdom in culture or in faith (the kingdom's culture, and its ruling clan's faith), it and its villages give that kingdom no men at all for a while:

| Its people differ in | No men for | Back up to the most it will give by |
|---|---|---|
| Culture or faith | 24 days | day 50 |
| Both | 48 days | day 100 |

After that the men come back one by one, a notable's first place opening first, up to a ceiling for as long as they still differ: four fifths of the men while one differs, three fifths while both do. Only once the place has taken up its rulers' [ways](faith-and-ways.md) does it give them all again (if fiefs are set never to change their ways, it gives all of them once its days of recovery are over). When what differs changes, the ceiling moves over 30 days.

- It binds whoever serves the kingdom that holds the place: its lords, its garrisons and you alike, the castle's muster too. The priests of the faiths and the sheriffs of the writ keep their own men.
- A kingdom retaking land of its own culture and faith pays nothing. A fief granted within a kingdom, or changing hands between the two sides of a civil war or a feud, starts nothing. A town that rises and takes itself back is its own people's again.
- The recruit screen says why, in the folk's words: *"The people of {place} still call your people foreigners and conquerors, and none of their sons will join you yet."* When you take such a place, and when the people of one of yours come round to your rule, you are told.

It has its own switch, but needs recruitment by the land on.

## The castle's muster

Every castle has a **keeper of its muster**, a notable of the castle's people with the title his people give the office: the **Castellan** in Vlandia, the **Kastrophylax** in the Empire, the **Voivode** in Sturgia, the **Penteulu** in Battania, the **Darughachi** among the Khuzait, the **Qa'id** among the Aserai and the **Lendmann** among the Nords. You can speak with him: *"What does the keeper of a castle's muster do?"*, *"Are there any men to recruit?"*

Use **"Recruit troops at the castle's muster"** in the castle's menu. The young men of the castle's villages come to his yard and he drills them:

- He gives **regular soldiers**, already past their first rank, and the longer a man waits in the yard, the better soldier he is when he is taken, though never a veteran.
- In his dearer places, now and then, a **young noble** comes to serve, more often the more prosperous the castle.
- His yard fills as fast as the castle's villages allow: thriving villages send more, burnt or raided ones send none until they recover.
- The right of levy holds here too: the castle's lord takes everyone, an outsider only the greenest, with the fee. A keeper who dies is replaced after a few days.

## Young nobles

The game's noble troops, the knights and well-born riders of each kingdom, come from fewer and truer places:

- **The knights' manors in the villages**, around castles and around towns alike: a rural notable now and then has a young noble among his men, never too many waiting in one village at a time.
- **The castles' musters**, in the keeper's dearer places.
- **A town's merchants and artisans**, now and then, in their dearest place, more often the more prosperous the town.

A young noble waits for the lord of the land: an outsider cannot take him (except with the perks above, once the rest are his). If you want knights, hold land, or ride with the lord who does.

## Garrisons

- A garrison raises its own men on its lord's lands with his right, and takes the young nobles waiting there before the common men.
- A garrison that raises men on another lord's lands pays him the fee. When yours do, you hear of it: *"Your garrisons paid ... denars to ... for the right to recruit men on his lands."*
- A lord taking men from his garrison takes its nobles first.
- A garrison's men who can rise one way or another go either way, so a town or castle ends up with a mix of troops, not all of one kind. Lords keep the base game's choice.
- A lord of the AI who comes to a town or castle of his own takes the knights of its garrison and leaves as many of his common soldiers in their place, so his army carries the best men and the walls keep their numbers. Your own garrisons are left to you: swap them yourself at the garrison screen.

## Wages and rising in rank

Every soldier who is not a hero is paid by his rank, and the higher the rank, the steeper the pay: hardly more than in the base game for the youngest, far more for veterans and elite troops. The same goes for rising in rank: every soldier needs more battles, and more gold, to rise, a little more at first and much more for the highest ranks. The gold shows in the upgrade's breakdown as **"Gear of a higher tier"**. Veterans and elite men stay few, and dear.

By kind of soldier:

- **Regulars, nobles, militia and the rest**: the pay of their rank.
- **Mercenaries for hire** (the taverns' mercenaries, caravan guards, the [Unsworn](mercenary-contracts.md#the-unsworn-troop-tree)) ask somewhat more than a regular of their rank, the same rate as the [companies for hire](free-companies.md#what-it-costs).
- **The warriors of a faith** ask less: they fight for their god, not for coin.
- **The writ's manhunters** ask what a regular of their rank asks.

Garrisons pay their full wages, as a party in the field does. The AI's clans keep their garrisons a little larger than in the base game, and pay them the new wages.

## Men going home

Men do not vanish when they leave the ranks.

- **Men you let go** in the party screen take the road home: *"The men you dismissed go home to their villages."* What they cost their villages in hearths comes back over the next days (**"Men home from war"**), and the village's notables think a little better of you.
- **An army of the AI breaking up** in the field sends its men home the same way. One that breaks up at a town or castle leaves them in the garrison instead.
- **Deserters** go home too, though nobody is thanked for them.

Each party remembers how many of its men came from each village or castle, and when men fall, are taken or rise into another troop, the count goes down evenly across those villages. Men only go home to a village that is not at war with whoever let them go, and that has not been burnt. Men raised in a town do not give its prosperity back.

## What the AI does

The lords of the AI live by the same rules: the same right of levy, the same fees, the same hearths lost and the same wages.

- **They prefer their own lands.** A lord short of men would rather raise them in his own villages and castles, where the best men are his, when they are not far out of his way, and above all at his own castles and their villages, where his knights wait. On his own lands he takes the young nobles first, if his purse allows.
- **Mercenary clans serving a kingdom** keep raising men of their own on the march, as they do when free, while under half strength, and, if they can pay them, hire tavern mercenaries up to four fifths. At any strength they raise villagers as any lord, and in the lands of the kingdom that pays them a little more of each notable's men than other outsiders, as your clan does while it serves for pay.
- **Garrisons and lords** swap knights and commons as described above.

## Turn it off

Recruitment by the land is off by default. With `RecruitmentEnabled` set to `false`, in the game's options or in the settings file, everything is the base game's: who may raise men where, how fast they come back, what they cost the land and what they are paid, the perks it changes (Combat Tips, Firebrand, Flexible Ethics, Engineering Guilds, Artisan Community), the garrisons' rise on every branch, the castles' muster masters and the men the conquered hold back. With it on, each part can also be turned off on its own. See [Settings](../settings.md).

[Conquered lands](#conquered-lands) has its own switch, `ConquestRecruitEnabled`, and needs `RecruitmentEnabled` on.

Turned off in a campaign under way, the castles' muster masters leave their castles when the campaign is next loaded, and the notables' men go back to the base game's as they are taken. Turned on again, every castle has its muster master once more at the next load.
