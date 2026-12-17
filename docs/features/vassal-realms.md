# Vassal realms and annexation

A beaten kingdom no longer just pays and walks away. It can bend the knee: it keeps its ruler and its lands, pays tribute every day and marches in its overlord's wars. Over the years the two crowns may become one, or the vassal may rise and break free. AI kingdoms do this to each other too, and your own kingdom can end up on either side.

## How a realm becomes a vassal

### Fealty as the price of peace

A kingdom that is clearly winning a war can ask fealty instead of tribute. It can only ask when all of these hold:

- it is **575 or more** ahead in the war score (not needed to ask a vassal realm at war for its freedom to swear again: see [Rebellion](#rebellion));
- the loser holds at most **0.85 times** a kingdom's even share of the towns and castles (about 12 on the usual map);
- the winner is at least **1.2 times** as strong;
- the winner has fewer than **2** vassal realms, and a free alliance place (see [What the overlord owes](#what-the-overlord-owes));
- neither of them is a vassal already, and neither is in a [civil war](civil-war.md).

It takes a crushing defeat. The loser will not even listen until the winner has taken from it, in this war, at least **30% of the towns and castles it held when the war began** (at least one). A realm of 10 fiefs must lose 3, a realm of 3 must lose 1. When fealty is part of the terms of a peace, nothing taken in the war goes back: each side keeps the towns and castles it took (see [Towns and castles taken in the war](war-and-peace.md#what-was-taken-outside-the-goal)).

Then the loser decides by adding up points. It bows at **6 points** or more:

| What weighs | Points |
|---|---|
| War score beyond 300 | +1 for each 150 more, up to +2 |
| Towns and castles the winner has taken from it in this war (net) | +1 each, up to +3 |
| Strength | 1.5 times as strong: +1; twice as strong or more: +2 |
| Relation of the two rulers | +1 at 30 or more, −1 at −30 or worse, −2 at −70 or worse |
| It is also at war with another kingdom | +1 |
| Its ruler is valorous | −1 |
| The crown itself is asked, not fealty (it refused to be annexed and lost the war that followed) | −2 |

Between AI kingdoms, a peace that carries such terms says so in the council vote: *"The {loser} swear fealty to the {winner}: they keep their crown, pay tribute and march in its wars."* Each house of the loser votes against it more the worse its leader stands with the winner's ruler. An AI winner pays the same influence for a demand, once; without it, it makes none. If the loser refuses, the winner keeps its demand for **30 days**, then gives it up. The demand bars no other peace, if the winner will hear of one: at the peace table fealty counts 575 points of the war score, nearly as much as a town of one's own (600) (see [Fair terms](war-and-peace.md#fair-terms)). An AI winner only asks another AI kingdom when it would accept. Between AI kingdoms this is rare, an end-of-campaign event: it never happens before **day 500** of the campaign. A war of independence or of annexation between a vassal and its (former) overlord is the exception: there the beaten side bows at 5.5 points, with no share of fiefs needed and no day limit.

### Demanding it yourself

If you rule your kingdom, pick a war on the **Diplomacy** tab of the kingdom screen: among the war's actions, beside **Negotiate terms** (the only road to a peace between realms), stands **"Demand fealty"**, with the influence it costs, the way the game shows the cost of a peace. Above it you read their answer as it stands: *"They are ready to bend the knee, if you demand it."* or *"They will not bow yet: ..."* with the two things that weigh most against it (for example *"their ruler is too proud to kneel"*), and your odds in the field.

- **"Demand fealty"** is greyed out with the reason while you cannot ask (*"The war has not yet turned far enough your way: beaten kings kneel, and they are not beaten yet."*, *"Their realm is still too great to kneel to anyone: [...] Cut it down to size first."*, *"You already have as many vassal crowns as one overlord can keep in hand."*, too little influence...). While it is greyed, hold the pointer over it to read how the war stands, in words (*"You are at war with the {enemy}. The war has gone well enough for you that they could be made to listen. They still hold {N} towns and castles, and your hosts are stronger than theirs."*), and how many of their towns and castles you have taken: *"Of the {start} towns and castles they held when this war began, you have taken {lost}. [...] take some {more} more from them, and they may think otherwise."* If they would accept, you confirm, pay the influence, and the war ends with them as your vassal. If not, they refuse (*"The {enemy} refuse: ..."*), and the influence is spent all the same.
- Only the ruler may make it: anyone else sees the button greyed. It stands under every war of your realm with a kingdom that is neither your vassal nor your overlord, and that is not itself demanding your fealty.
- **Face to face.** Talk to the enemy ruler, choose *"There is something I'd like to discuss."* and then *"Bend the knee to the {your realm}, and this war ends."* (the line only appears when you could ask). With enough points they agree. A ruler who is close answers *"You ask a great deal. Convince me that it is wiser to kneel than to fight on."* and you argue with the game's persuasion: three arguments (your hosts broken, using Leadership; the count of spears, Tactics; their crown kept, Charm), two must land. How hard each one is depends on the war and on the ruler's character. Further off, they refuse in their own manner (for example *"Kneel? To you? Never, while I can still sit a horse."*), followed by their two strongest reasons (such as *"I still hold the better part of my realm; take it from me first, if you can."*).
- **By an envoy**, as ruler: from the enemy ruler's page in the encyclopedia, *"Demand that {ruler} bow to your crown"*. The ruler answers as face to face, and if they waver, your envoy argues it for you with their own skills and character (see [Envoys](envoys.md)). The envoy rides home under the ruler's safe-conduct.
- Face to face and by an envoy the demand costs no influence.
- After a refusal or a failed persuasion, that ruler will not hear of it again for a while (longer, and with some of their regard lost, if an argument went very badly). Leaving before a single argument costs nothing.


### Fealty in terms of peace { #fealty-in-terms-of-peace }

Fealty can also be one of the [terms of peace](war-and-peace.md#terms-of-peace) set on the Terms of Peace screen, by you or by an AI ruler. The same rules hold there: an AI realm only bends the knee in such terms when it would accept fealty by the points above (with the same 30% of its towns and castles taken, and never before day 500 between AI kingdoms; in a war of independence, 5.5 points and no share of fiefs), and only once it is beaten badly enough to give up a town (outside a war of independence). So kneeling is never easier than giving up a town.

### Offered out of fear

A small AI kingdom (at most 0.35 times the even share, about 5 towns and castles or fewer) may offer fealty to the strongest enemy that is at least **1.3 times** as strong and **150** ahead in the war score, if it is surrounded: at war with two or more kingdoms, or having lost two or more towns and castles in the last 60 days. It only offers itself to an enemy that has taken at least **30% of the towns and castles it held when that war began**, as above. It is checked every 3 days with a 2% chance while it stays in that state. Between AI kingdoms, never before day 500. Refused, it does not offer to the same kingdom again for 30 days.

If the offer is made to you, a window **"An offer of fealty"** opens: an envoy of their ruler comes under a flag of truce, in words that depend on the ruler's character (for example *"The {loser} are beaten, my lord, and there are wolves at every border. My king offers to swear fealty to you, if there is peace."*), and the window tells you they would keep their crown, pay you tribute every day and march in your wars: **"Accept fealty"** or **"Refuse"**.

### When you are the one losing

An AI winner asks it of your kingdom by the same rules: 6 points, and 30% of your towns and castles taken in that war. If it does, a window **"A demand of fealty"** opens, and again 15 days later: a herald of {ruler} of the {winner} rides into your camp: *"Your realm is beaten. Swear fealty to my king, and you keep your lands and your crown; you will pay {N} a day and march in our wars. Refuse, and the war goes on."* Answer **"Swear fealty"** or **"Fight on"** (**"Yield the crown"** if they demand your crown). The demand bars no other peace, if they will hear of one. In the Realm tab, under **Tributaries**, that enemy shows *"Demands your fealty"*, with the button **"Offer fealty"** to accept at any time. After 30 days of refusal they give it up.

## What a vassal owes

- **Relation:** the two rulers gain **10** relation when the vassal offered its fealty, and lose **10** when it was beaten into it.
- **Tribute every day**, for as long as it is a vassal: 3.5% of the combined prosperity of its towns and castles, between **200 and 2,500 denars a day**, worked out again every 6 days. It never runs out. In the Diplomacy tab it reads *"Vassal tribute: {N} per day, for as long as they are vassals."*
- **It marches in every one of its overlord's wars**, with no choice and no vote, a few hours after the war starts. If it is your kingdom: *"Word comes from {ruler}: the {overlord} are at war with the {enemy}, and by your oath your realm marches with them."* When the overlord makes peace, its peace covers the vassal in that war.
- **No wars, alliances or trade agreements of its own.** The buttons are greyed out with the reason: *"Your realm is a vassal of the {overlord} and cannot wage wars of its own."*, *"A vassal realm makes no alliances of its own..."*, *"A vassal realm makes no trade pacts of its own."* Alliances and trade agreements it had end when it bends the knee, and its wars where the overlord is at peace end too. It cannot make peace in its overlord's war either: *"Only the {overlord} can make this peace for your realm."*

If you attack someone on the map as a vassal, that war stands, but it is yours alone: your overlord's ruler likes you **10** less and does not come to help.

## What the overlord owes

- **Defending the vassal.** When someone attacks a vassal, its overlord is called. An AI overlord comes unless it already fights 2 or more kingdoms, the attacker is 1.5 times as strong, or the attacker is its own ally. If you are the overlord, you get the game's call to war (*"A rider of the {vassal} brings grim word: the {enemy} have fallen upon them, and they call on you as their overlord. Bring your realm to war on the {enemy} within 6 days. A vassal left to stand alone does not forget."*; in a realm with only your house: *"[...] Answer the courier before the day is out, or declare war on the {enemy} yourself within 6 days. [...]"*). Answering costs you nothing and your council backs it. Coming to its defence is a favour (**+10**); not coming is a grievance (**+25**): *"The {overlord} did not come to the defence of the {vassal} against the {enemy}. It will not be forgotten."*
- **No war on the vassal.** The war is greyed: release them or demand their annexation instead, under **Tributaries** in the Realm tab.
- **Giving back lost fiefs.** A town or castle the vassal lost to a third kingdom (in the last 120 days) and that the overlord retakes goes back to the house that held it: a favour (**+8**). If you are the overlord, a window **"A fief of your vassal"** asks: **"Return it"** or **"Keep it"**, which is a grievance (**+20**). If you took it as a lord of an AI overlord, you lose it: it goes back to the vassal, and you are told so.
- **Alliance places.** The tie rides on the game's own alliance, so the two show as allies. Each vassal takes one of the overlord's **two** alliance places.

Kingdoms that may not attack the overlord (a truce, an alliance) may not attack its vassal either: *"The {kingdom} are under the protection of the {overlord}."* An attacker counts the overlord's full strength against it, and the vassal's against whoever attacks the overlord. No [events between kingdoms](events-between-kingdoms.md) happen between an overlord and its vassal.

## Loyalty

Every vassal has a loyalty from 0 to 100. It starts at **55** if the vassal was beaten into it, **65** if it offered (10 less if it rebelled against the same overlord before). Each day it moves a little toward a target (about halfway in 17 days). The target starts at 60 and adds:

| Piece | Effect |
|---|---|
| Power of the overlord | 0 when the overlord is 1.25 times as strong; up to **+30** at 2.5 times; about −10 at equal strength, down to **−30** when the overlord is only 0.6 times as strong |
| Relation of the rulers | 0.3 per point (±30 at ±100) |
| Tribute | **−8** while it pays |
| Habit | +0.1 a day of fealty, up to **+15** after 150 days |
| Wear of the overlord's wars | grows while the vassal is dragged into its overlord's wars and fades in peace; about **−22** at most, after a long time always at war |
| Whispers of a rival | up to **−20** (see below) |
| Grievances and favours | from the defence, the fiefs and the rest; each halves every 60 days |

The **rival** is an AI kingdom on the vassal's border that is at war with the overlord, or whose ruler stands at −20 or worse with the overlord's. The stronger it is next to the overlord, the louder it whispers (nothing below 0.6 times, the full 20 at 1.2 times); half as loud if its ruler dislikes the vassal's, and half again if it is at war with the vassal itself. Other grievances: the overlord breaking with another of its vassals by force (**+15**), and a new ruler taking the overlord's throne while the old one lives, after a civil war (**+10**).

The loyalty reads as **Devoted** (80 or more), **Loyal** (60), **Restless** (40), **Defiant** (25) or **Rebellious** (below 25). Its page under **Tributaries** in the Realm tab shows the same breakdown and a history of what happened (*"Day 412: its overlord came to its defence against the Vlandians"*). If you rule a vassal's overlord, ask its ruler *"How stands your realm toward ours?"*: from *"We stand with you, in this war and the next..."* down to *"I will not lie to you: my realm would be free of you if it could."*, and *"And the {rival} whisper sweet things in my ear."* when a rival is at work.

## Rebellion

An AI vassal whose loyalty stays **below 25 for 6 days** may rise, with a 1 in 10 chance each day, but only if its strength (plus its rival's, if the rival would fight with it) reaches 60% of the overlord's strength, counting only half of what the overlord's other enemies tie down. The rival fights at its side if its ruler likes the vassal's (relation 0 or more): the two ally and the rival declares war on the overlord.

The rising is a war of independence: *"The {vassal} have renounced their fealty to the {overlord} and taken up arms, with the {rival} at their side."* The two rulers lose **30** relation, the tribute stops, and the vassal makes peace with the enemies it fought only for its overlord. A peace without terms leaves it free. The overlord can ask it to swear again with no crushing victory needed: whether it swears depends on how the war has gone, the land taken and its ruler's regard. An AI overlord asks it only when the vassal would swear, and keeps asking while it nearly would.

If you rule a vassal realm, you choose when: **"Renounce fealty"** on your overlord's page under **Tributaries** in the Realm tab, or tell the overlord's ruler *"I renounce my fealty."* (*"So. Say it plainly, and know what follows."*). A window tells you how your hosts compare with theirs and whether a rival would ride at your side, then **"Renounce"** or **"Not yet"**.

## Release

If you rule an overlord, **"Release"** on its page under **Tributaries** in the Realm tab frees a vassal: *"They will owe you nothing more, and think the better of you for it."* The rulers gain **10** relation and a normal 45-day truce starts. A vassal whose overlord is destroyed is free too.

## Annexation

There are four ways for a vassal to be joined to its overlord's realm for good. Between AI kingdoms all of them are rare.

**1. Years of loyalty.** Once the vassal's loyalty has stayed high for a long while, the realms may be joined. An AI overlord proposes it now and then. The vassal accepts if its ruler bears the overlord's no ill will; otherwise it refuses and the long wait starts again. If you rule the overlord, the button is **"Propose union"**: greyed while *"The {vassal} are not ready to give up their crown: they must first live content under you a good while yet. If their mood holds as it is, some {N} days more."*, then telling you *"They are ready: {ruler} would give the crown to you."* or *"They will refuse: {ruler} has no love for you. [...]"*.

**2. The vassal ruler's death.** When the vassal's ruler dies, the overlord's ruler stands in the game's own vote for the crown, always as a **fourth candidate** next to the usual three, once the vassal has been sworn for some time (at once with a marriage, below). Each house backs them more the higher the loyalty and the better its leader stands with them. If the council chooses them, the realm is joined: *"The council of the {kingdom} has chosen to bow to {ruler} of the {overlord}; the two crowns are one."* If you are that overlord, a window **"A crown offered"** lets you **"Accept"** or **"Let them choose their own"** (the next candidate takes the crown).

**3. A royal marriage.** A marriage between the two royal families (a ruler or a ruler's son or daughter, on each side) gives the overlord a strong claim: *"With the marriage of {A} and {B}, the {overlord} has a strong claim to the crown of the {vassal}: when {ruler} dies, its council will weigh it heavily."* It weighs heavily in that vote, lets them stand in it at once, and makes the houses far more willing to stay at the annexation.

**4. By force.** Once the vassal has been sworn for some time, an overlord can demand the crown. The vassal gives it up if it is loyal and the overlord far stronger; otherwise it refuses and there is war: *"The {vassal} refuse to give up their crown, and the {overlord} march on them."* **The demand itself costs the overlord's ruler influence when it is made, whatever the vassal answers**; an AI overlord without it makes none. If they refuse and it comes to war, each honourable lord of the overlord's own realm thinks less of its ruler, and every other vassal realm of theirs takes a grievance; the war itself costs no more influence. An AI overlord only does this at peace, overwhelmingly stronger, with a ruler without Honor, and rarely. If you rule the overlord, the button is **"Demand annexation"**, with their answer and its price in the hint (*"Demanding it costs you {N} influence, whatever they answer."*), greyed with the reason if you lack it. Win the war that follows and you can demand the crown itself (**"Demand their crown"**, on the Diplomacy tab under that war or face to face): it costs nothing, *"the demand of their crown was paid already, when this war began."* A peace without terms leaves them free.

**If you rule the vassal**, you get the windows: **"A union of crowns"** (**"Accept"** / **"Decline"**) and **"A crown demanded"** (**"Accept"** / **"Refuse: war"**). Your house keeps its fiefs and joins the overlord's realm as a house of it.

### How each house decides

Each house of the vassal joins if its leader likes the overlord's ruler well enough (less so by force, more with a royal marriage, less if it loved its old ruler). One that hates them and holds a fief breaks with the new realm and rises to win its freedom, as a [plot to break away](civil-war.md#plots-to-break-away) rises: if it wins, it stands as a realm of its own (see [A house that breaks with its realm](realm-houses.md#a-house-that-breaks-with-its-realm)); if the new realm is already torn by a civil war, it goes over to the rebels instead. The rest leave for another kingdom (never yours), of their own culture first. The old ruling house keeps its word if it agreed. Mercenaries leave. The news: *"The {vassal} are no more: their houses now serve {ruler} of the {overlord}, save {N} that would not."*

If your house belongs to the annexed realm but is not its crown, a window **"A new liege"** asks: **"Swear"** or **"Leave, and hold my fiefs by the sword"** (with fiefs: your house rises against the new realm to win its freedom, and the houses tied to you may ride with you) or, without fiefs, **"Leave the realm"**.

## Tributaries in the Realm tab {#tributaries-in-the-crown-tab}

The kingdom screen's **Realm** tab has a section, **Tributaries**, beside Fealty and Knights: a row for each of your vassal realms (*"Tributary: {mood}"*), your overlord, and any enemy that *"Demands your fealty"*, with what it owes, its loyalty piece by piece and its history, and your buttons: **Release**, **Demand annexation** and **Propose union** for a vassal; **Renounce fealty** for your overlord; **Offer fealty** (or **Yield the crown**) to an enemy that demands it. Only a ruler can use them; a vassal sees them greyed, with the reason. With none, its page tells you what a tributary is, and that whether a realm at war with yours would bend the knee is seen with that war on the Diplomacy tab.

The **Diplomacy** tab tells the ties of every realm: *"A tributary of the {overlord}"* under the name of a realm that is another's vassal, and between a vassal and its overlord the tribute a day, *"Your tributary"* or *"Pays tribute to the {overlord}"*.

The encyclopedia page of a kingdom also says *"Vassal realm of the {overlord} since day {N} ({mood})."* or *"Overlord of the {list}."*

## Civil wars and large kingdoms

- A vassal realm never has a plot or a [civil war](civil-war.md). A plot under way in a realm that becomes a vassal dies quietly.
- In the fear of a [kingdom that grows too much](war-and-peace.md#a-kingdom-that-grows-too-much), a vassal's towns and castles count **half** for its overlord.

!!! note
    While the main story's quest is open, kingdoms can become vassals, demand or offer fealty, renounce their fealty and annex, for you and for the AI alike: only what the game itself forbids in the quest's last phase still applies. One exception: while a quest of the main story runs, your own kingdom (as vassal or ruler) cannot be annexed by any road. The hint of **"Demand fealty"** gives the reason that really blocks it, with how many towns and castles you still need to take.

## Turn it off

In the settings file, set a switch to `false`. See [Settings](../settings.md).

- `VassalageEnabled`: the whole feature. Ties already in your save sleep and wake up if you switch it back on.
- `VassalRealmsEnabled`: no new vassal realms, by demand, by offer or from the Diplomacy tab; existing ones go on.
- `VassalDemandInfluenceCost`: the influence a demand of fealty or of a crown costs from the Diplomacy tab, and an AI ruler's demand; 0 makes it free. Demanding the crown at the end of a war over an annexation the vassal refused is always free: that demand was paid already.
- `VassalAiDemandsEnabled`: AI winners no longer ask fealty as the price of peace.
- `VassalFearOffersEnabled`: no offers of fealty out of fear.
- `VassalLoyaltyEnabled`: loyalty no longer moves.
- `VassalRebellionEnabled`: AI vassals never rise.
- `VassalFiefReturnEnabled`: lost fiefs are not given back.
- `VassalAnnexOnDeathEnabled`: the overlord's ruler no longer stands in the vote for the crown.
- `VassalAnnexLoyalEnabled`: no union after years of loyalty.
- `VassalAnnexForceEnabled`: AI overlords never demand annexation (you still can).
- `VassalAnnexMarriageEnabled`: a royal marriage gives no claim.
- `VassalDominanceHalfEnabled`: a vassal's fiefs count whole for its overlord's dominance.
