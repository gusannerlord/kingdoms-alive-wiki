# Retainers

The great houses of a kingdom no longer ride with their own blood alone. A baron takes an outrider into his service, a count a surgeon, a duke a siege engineer, a king a whole household of sworn swords: men of the lord's own people, dressed in the gear of his soldiers, who ride and fight in his party. You meet them on the road, and if one falls into your hands, you may talk him into serving you instead.

## Who hires

Only the **great houses of a kingdom**: not minor houses, not sellswords, and never your own. Each house is looked at once a week, on a day of its own, and hires **at most one retainer** at each look. Across the whole world, no more than **one** is hired a day.

How many a house may keep depends on its rank:

| Rank | Retainers |
|---|---|
| Landed knight | 0 |
| Baron | 1 |
| Count | 2 |
| Duke | 3 |
| The ruler's house | 4 |

A house never keeps more than its **companion limit** allows, less the companions it has besides. A house under its number hires again at a later look.

## Who they are

- **Never from a tavern.** A retainer is made for the house that hires him. The wanderers waiting in the taverns are the same as ever, in number and in kind: nothing is taken from you.
- **Of the lord's people.** A man or woman born in a village of the house's culture, with a name like *"{Name} the Outrider"*, *"the Leech"*, *"the Sapper"*, *"the Steward"* or *"the Blade"*, and a character of their own (honour, valour, mercy, generosity and calculation, each for or against or neither).
- **A story.** Ask any retainer *"Tell me about yourself."* and they tell it in three parts: where they come from, what they did before, and why they took service with this house. The same tale is on their page in the Encyclopedia.

### What a house hires for

A new retainer fills the post of the lord's party that is covered worst, if the best skill there is **under 80**:

| Post | Skill |
|---|---|
| Scout (the Outrider) | Scouting |
| Surgeon (the Leech) | Medicine |
| Engineer (the Sapper) | Engineering |
| Quartermaster (the Steward) | Steward |

His skill in it is the party's best plus **40**, never under **60** and never over **150**. If no post lacks, the house hires a **fighter** (the Blade), whose best weapon skill is at least **120**.

Once in the party, a retainer takes each post where he is better than the party's leader and than whoever holds it now. In battle they fight as any companion does. A retainer never leads a party: if the leader of his party falls, a lord of the house takes it, and if there is none the party breaks up.

## What it costs

A house hires, or pays for new gear, only while it is **not in money trouble**, and only if it still has at least **40,000 denars** after paying (more, when its daily costs are heavy). A house is in money trouble when it holds less gold than **7 days** of what it spends, or when its daily gold is falling and it holds less than it needs to keep back.

The price is the game's own for a companion: **half the cost of his gear in the nearest town, plus 10 for every level**. His wage is the game's wage for a companion, paid by the party he rides in.

## Their gear

A retainer wears the gear of a soldier of his lord's culture, of the tiers of the culture's soldiers, from its common and its noble lines. The best tier depends on the house's rank, and a new retainer starts **one tier below it**:

| Rank | Best tier | Starts at |
|---|---|---|
| Landed knight | 2 | 1 |
| Baron | 3 | 2 |
| Count | 4 | 3 |
| Duke | 5 | 4 |
| The ruler's house | 6 | 5 |

**Better gear:** at most **once every 60 days**, when the retainer is in a town and below his house's best tier, his lord buys him the next tier up. It costs the price of the new gear in that town, less **half** of what the old gear would fetch there, and the same gold rule applies. A retainer whose skill with horses is not enough for the next tier's mount gets foot gear of that tier.

## Their fate

- **Killed in battle.** They die as any companion does.
- **Taken prisoner.** If you hold him, see [Winning one over](#winning-one-over). **Freed** by anyone, he rides back to his lord's party at once, and is there within **7 days** at the latest. If his lord has no party to ride to, he goes to wait in a castle of the house, or the nearest castle of the kingdom.
- **The head of the house dies or gives way.** The retainers serve the next head, unless they are more than the new head's rank allows.
- **Let go.** A retainer is let go, and gone from the world, when:
    - the house holds more than its rank allows;
    - the house has been in money trouble for **30 days**: one is let go at each weekly look from then on;
    - the house is destroyed.

    The gold he carries goes back to the head of the house.
- **Switched off.** With *"Lords hire retainers"* off in the in-game options, every retainer of a lord leaves when a game is loaded.

## Winning one over {#winning-one-over}

A retainer you hold captive, in your party or in the dungeon of a town or castle of yours, can be talked into serving you. Talk to him: if you can try, you have the line *"The {house} has left you in my hands. Why go back to them? Serve me instead."* It is not there when:

- you have no room for another companion (you are at your clan's companion limit);
- he already refused you in the last **30 days**.

He answers in a voice that fits his character, and tells you what the house pays him a day against what you would pay. Then it is a persuasion, as with the [council](council.md): you choose among **four arguments**, each on a skill of yours (Charm twice, Leadership, Roguery) and each suiting him better or worse. Most need **2** to land; a man hard to move needs **3**.

How hard he is to move rests on what is true of him and his house:

- **His relation with his lord.** A good one holds him; a bad one frees him.
- **His honour.** An honourable man holds to his oath; a dishonourable one does not.
- **Renown.** If your house is more renowned than his, it helps; if less, it hurts.
- **His house's troubles.** Money trouble, or **two or more battles lost in the last 30 days**, loosen him. One of the arguments is built on whichever is true.
- **The wage.** If you would pay him more than his house does, it helps; if less, it hurts.

Each argument is tied to a trait of his (generosity, valour, honour, calculation) and sits better with a man who has it, worse with one who has its opposite. The argument about pay is stronger when you would pay more, and the one about his lord when the two are on bad terms.

- **He agrees.** He leaves his house, is freed, and joins your party as a companion of your house. You lose **10 relation** with the lord he served. His story is still his: ask *"What's your story again?"*.
- **He refuses.** He will not hear you again for **30 days**. If the talk went badly he says he will hear no more from you, and the wait is the same.
- **You leave** before arguing: *"Think on it. We will speak another time."* It costs nothing.

Only you can win a retainer over: lords do not try it with the companions they hold of yours.

## The switch

*Lords hire retainers* is on by default. Every number above can be changed in the settings file ([Settings](../settings.md)).
