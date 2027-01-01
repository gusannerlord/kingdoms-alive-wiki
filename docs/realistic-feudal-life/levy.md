# The levy

Every town and castle keeps a **levy**: men of its lands who stay at home until their lord calls them. The levy is separate from the garrison. You and the AI follow the same rules.

## How many men

The most a levy can hold depends on the land:

| Prosperity of the town or castle | Its own men | | Hearths of a village | Men it adds |
|---|---|---|---|---|
| 500 | 80 | | 100 | 32 |
| 1,000 | 114 | | 300 | 55 |
| 3,000 | 197 | | 500 | 70 |
| 5,000 | 255 | | 800 | 89 |

For example, a castle with 1,000 prosperity and two villages of 300 hearths has a levy of about 224 men.

Some things add more places:

- the **Guard House** of a castle: 5, 10 or 15% more of the castle's own men, by level
- the kingdom's **Marshal**: up to 5% more, by his skills
- each [estate](estates.md) another clan holds on your land: 3 men
- [works in the villages](#village-works)

A village held by a manor lord keeps its own levy for him.

## How it fills

- Each day, up to 3 volunteers join from the town or castle and 1 from each village, while there is room. They are real volunteers, so nobody else can recruit them.
- The castle project **Raise Troops** adds 2 men a day.
- Raided villages and besieged places send nobody.
- A fief just conquered from another culture or faith sends nobody at first, and fewer men later.
- In a new campaign, levies start full.

## Calling the levy

You can only call the levy of your **clan's seat**. To change your seat, go to the town or castle, choose **See to your lordship**, then **Make {town} the seat of your clan**.

1. Go to the keep of your seat and choose **Men of {fief}**.
2. Move the men you want from home to your party. You can take as many as you like.
3. Press Done. Your party limit grows by one for each man you take.

To give them back, use **Send the men of {fief} home** in the same place. You can only lead one levy at a time. Men cannot come or go while the fief is besieged or raided, or while you are in a battle or a siege.

**Men into your household** moves levy men into your own troops for good. They then use your normal party limit and can train to any tier.

AI lords leave a fifth of the levy at home. They only take men they can pay for 30 days.

## Who pays

- At home, the levy costs **nothing**.
- With you, you pay their wages, which are [double while your kingdom is at war](parties-and-wages.md#wages).
- When you answer another lord's call, you still pay your own levy. The caller only pays for [extra men](armies.md#extra-men) he asks for.

## What it costs the land

| | Villages | Town or castle |
|---|---|---|
| **While the levy is away** | up to 50% fewer goods | up to 25% less tax |
| **For each man lost for good** | −1 hearth | −1 prosperity |

The loss of goods and tax depends on how much of the levy is away. If half of it is away, the villages make 25% fewer goods. It ends one day after the men come home.

**The notables count the dead.** When the levy comes home, your relation with every notable of the fief falls by how much of the levy's full size you lost:

| Lost | Relation |
|---|---|
| Under 10% | no change |
| 10% or more | −1 |
| 25% or more | −2 |
| More than 50% | −3 |

This never takes a relation below −10.

## Defending the fief

When a siege begins, the levy at home goes into the walls to fight, and goes home when the siege ends.

## If you lose the fief

The levy with you has no home. You can settle it in the keep of another of your fiefs, or take men into your household. After 30 days, 2% of the rest leave each day.

When you **take** a town or castle by siege, you have 3 days to leave levy men there as its garrison. They stay for good, and count as lost to their old home.

## Noble troops { #noble-troops }

The land also owes noble troops, apart from the levy. They wait at home for free and are paid in the field.

- A town owes **2** and a castle **3**.
- An [estate](estates.md#gold-or-noble-troops) held for noble troops gives more.
- They come from the noble volunteers of the notables, so they take time to arrive.

## Militia { #militia }

The militia is apart from the levy and the garrison. Without any building, it grows to about this size:

| Prosperity of a town | Militia | | Prosperity of a castle | Militia |
|---|---|---|---|---|
| 3,000 | 185 | | 500 | 46 |
| 5,000 | 220 | | 900 | 65 |
| | | | 1,400 | 79 |

These figures are for RFL without Ultra Realism.

## Training { #training }

Men at home train on their own, for free. Each day every man has a small chance to rise one tier:

| Step | Days on average |
|---|---|
| Tier 1 to 2 | 20 |
| Tier 2 to 3 | 40 |
| Tier 3 to 4 | 80 |
| Tier 4 to 5 | 160 |
| Tier 5 to 6 | 320 |

Some governor perks make this faster. A recently conquered fief is slower.

Two buildings set the highest tier, both at home and when you upgrade levy men or the fief's noble troops in your party. Both are built like any other project, and also serve the villages of the fief.

| Level | **Levy Armoury**: levy | **Nobles' Training Yard**: noble troops | Cost in a castle | Cost in a town |
|---|---|---|---|---|
| Not built | Tier 2 | Tier 3 | | |
| 1 | Tier 3 | Tier 4 | 700 | 3,000 |
| 2 | Tier 4 | Tier 5 | 1,400 | 6,000 |
| 3 | Tier 5 | Tier 6 | 2,800 | 12,000 |

The cost is in building points, for each building. Most towns and castles start a new campaign with both at level 1, but only 40% of those in Vlandia and among the Khuzaits. If a building loses a level, nobody goes down a tier.

**What they become.** As men rise, the levy keeps a mix that fits the culture of the fief:

| Culture | Infantry | Ranged | Mounted |
|---|---|---|---|
| Aserai | 45% | 25% | 30% |
| Khuzait | 10% | 10% | 30% cavalry, 50% horse archers |
| All others | 65% | 30% | 5% |

## Village works { #village-works }

Besides the [works of Kingdoms Alive](../features/village-works.md), a village can have three works for the levy. Each has 3 levels, which add 2, 4 and 6 men in all.

| Work | Men |
|---|---|
| **Archery Butts** | archers and crossbowmen |
| **Pell Yard** | infantry |
| **Horse Paddock** | mounted men, for Khuzaits and Aserai. For other cultures it adds 1, 2 and 3 noble troops instead. |

The levels cost 8,000, 12,000 and 16,000 denars and take 20, 25 and 30 days.
