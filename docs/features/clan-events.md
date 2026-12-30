# Events between clans

The clans of a kingdom do not just sit side by side. Now and then two of them share a hunt, lend each other gold, quarrel over a boundary or insult each other at table, and their leaders come to like or dislike each other a little more. Over time this decides who stands with whom when a [plot](civil-war.md) begins.

## How often

- In **every kingdom**, one event every **15 to 25 days**. In [fast mode](fast-mode.md), where a year passes much faster, every **7 to 13 days**.
- In a kingdom with fewer than 8 clans the wait is longer, so that each pair of clans sees events about as often as in a kingdom of 8. With 4 clans, for example, it is roughly 70 to 120 days. The wait is never more than 6 times the usual one.

## Who is involved

Any two vassal clans of the kingdom can be picked (mercenaries are not), including yours and the ruler's.

- Clans whose home settlements are within about **1.5 days' ride** of each other are **twice as likely** to be picked. Neighbors help each other and quarrel more.
- Pairs that include the **ruler's clan** are **half as likely**.

## Good or bad

About **55%** of events are bad. The chance shifts with the two clan leaders:

- each level of **Generosity**, **Mercy** or **Honor** in either leader makes a bad event 5% less likely.
- each level of **Calculating** makes it 5% more likely.
- leaders who already like each other have up to 10% fewer bad events, and leaders who dislike each other up to 10% more. Friends tend to stay friends, and enemies stay enemies.

Whatever the traits, the chance of a bad event stays between 20% and 80%.

## How big

| Kind | Usual change | Larger change |
|---|---|---|
| Good | +2 to +4 (85% of the time) | +6 to +10 (15%) |
| Bad | −2 to −5 (80% of the time) | −8 to −12 (20%) |

Good turns bring two clans a little closer. Quarrels are a little more frequent and hurt a little more, so over many events relations drift slowly downward unless something mends them.

**Cap:** an event never takes a relation above **+60** or below **−60**. A good event between leaders already at +60 or more changes nothing, and so does a bad one between leaders at −60 or less. Your Charm does not make these changes any larger or smaller.

## The twelve events

The window title is the event's name. Larger changes usually come with the more serious stories.

| Event | Kind |
|---|---|
| A hunt in the hills | good |
| A loan in a lean year | good |
| A ward taken in | good, larger |
| Help against brigands | good |
| A gift of horses | good, larger |
| A word in council | good |
| A boundary stone moved | bad |
| A caravan plundered | bad, larger |
| An insult at table | bad, larger |
| A share of the spoils | bad |
| A debt unpaid | bad |
| Whispers at court | bad |

## What you see

**Between two other clans of your kingdom:** a short message, for example *"In {Kingdom}: A debt unpaid. The {clan} and the {clan} think worse of each other."*

**When your clan is one of the two:** the game's event window opens, with the story and *"Your relation with {leader} of the {clan} has gone −5 and now stands at 12."* The change has already happened. Your choice can move it further. Hovering over each choice shows what your relation will be afterwards.

The window waits until you are free (not in a battle, a conversation or captivity). If it cannot open within 2 days, you just get a message with the change.

### After a bad event

| Choice | Effect |
|---|---|
| *"Demand amends of {leader}: a word of regret before witnesses, and silver for the wrong."* | The other head decides, by his character. He gives way **40%** of the time, **+15%** for each level of his Honor (less if dishonorable), **+0.5%** for each point of his relation with you, **+10%** for each tier your clan stands above his (less if below), between 5% and 95%. If he gives way, he pays **2,000 denars × his clan's tier**. If he has not got it, **20 of his clan's influence** passes to yours. With neither, what denars he has, or only words. And you get back **half** of what you lost (rounded up). If he refuses, you lose **3** more. The hint shows the chance, what he would pay and where your relation would stand either way. |
| *"Let it be. Words would only make it worse."* | The relation stays where the event left it. |
| *"Answer in kind, and make sure the whole realm hears of it."* | You lose **another half** of the loss, and the other clan loses **10 renown**. |

Example: an insult at table costs you −12 with a tier 4 clan, the same tier as yours, whose head is honorable (Honor 1) and now stands at −12 with you. He gives way 40 + 15 − 6 = 49% of the time: then 8,000 denars come to you and you are back to −6 overall. If he refuses, you stand at −15. Answering back takes you to −18, and they lose 10 renown.

**Between two clans of the AI** the wronged clan demands amends by the same rule, when the other is at least 50% likely to give way. You hear of it in your kingdom: *"The {clan} demanded compensation from the {clan}, and the {clan} agreed."* (or *"...and was refused."*).

### After a good event

| Choice | Cost | Effect |
|---|---|---|
| *"Take it in the spirit it was meant."* | Nothing | The relation stays where the event left it. |
| *"Return the kindness with a gift of {gold} denars."* | **1,000 denars × the other clan's tier**, paid to their leader. If you do not have it, the choice reads *"Return the kindness... but you cannot spare {gold} denars."* and does nothing. | Adds **another half** of the gain (rounded up). |

The +60 / −60 cap only limits the event itself, not your answer.

## Tips

- Your neighbors matter most: they are picked twice as often, for better or worse.
- A clan of higher tier than the offender's gets its amends more often, and an honorable head gives way more readily than a dishonorable one. A refused demand makes the quarrel a little worse.
- Answering back is free and hurts their renown, but it makes the quarrel half as bad again.

## Turn it off

In the settings file, set `ClanEventsEnabled` to `false`: no more events between clans. `ClanEventAiAmendsEnabled` to `false`: clans of the AI do not demand amends of each other. See [Settings](../settings.md).
