# 10. Building a review

## Open with a story you can't take at face value

At 21:55 on 16 June, the newspaper published a [retrospective on Revelation](../../guide/archive/run/events.tsv#L492). The reporter declared that the panic had been for nothing. ARC had ceased operations, Arunmor had brought its Faith antivirus to market, and its shares had hit a new high.

> At the time of writing, shares in Arunmor Corporation had risen to a new high.

That was the [article's closing sentence](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L3012-L3020). When the article appeared, Arunmor shares were trading at **44 credits** in the run we observed. On 1 May they had been at **61**. In July, ARC was still on the company list and got a new share price, even though readers had already been told it had shut down. Its shares went from 56 to 57. This check doesn't show which of its services, if any, were still available or whether you could buy its shares through the interface. It does show that the simulation continued to process the company.

![Share prices for the two companies in the control run](market.svg)

| Snapshot date | Arunmor | ARC | What was happening |
|---|---:|---:|---|
| [24 March](../../guide/archive/run/market.tsv#L2) | 54 | 46 | Start of observation |
| [1 April](../../guide/archive/run/market.tsv#L11) | 47 | 49 | The newspaper is already reporting on the agent's doubts |
| [1 May](../../guide/archive/run/market.tsv#L79) | 61 | 52 | Highest Arunmor price observed over the four months |
| [1 June](../../guide/archive/run/market.tsv#L142) | 44 | 56 | Before the report on the launch |
| [16 June](../../guide/archive/run/market.tsv#L178-L180) | 44 | 56 | Before the retrospective, when it was published, and the next morning |
| [1 July](../../guide/archive/run/market.tsv#L201-L203) | 44 | 57 | Next monthly update |
| [24 July](../../guide/archive/run/market.tsv#L243) | 44 | 57 | End of observation |

Both companies start with a size of 50 and a growth value of 10, but they have different business focuses. Once a month, the game goes through the companies and updates their size, share price, and growth. The retrospective's last sentence is hard-coded word for word. It doesn't check the stock's price history. Our run is a counterexample to the claim that the report of a record high **always** reflects the market. That doesn't rule out the price hitting a record by coincidence. [ARC](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L148-L159), [Arunmor](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L287-L299), [monthly update](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/scheduler/notificationevent.cpp#L127-L154), [formula](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/company/company.cpp#L95-L143).

In the third run of the same [experiment](09-observation.md), after every step the observer looked up each company with `World::GetCompany` and read its current price with `GetSharePrice`. The observer logged the initial state, each daily snapshot, and any change in share prices or in the top story to [market.tsv](../../guide/archive/run/market.tsv#L1-L243). `step` is the index of the five-minute step, `news_count` is the length of the news feed, and `latest` is the current top headline. The same headline in consecutive daily snapshots doesn't mean the story was republished. The daily table and the extended event log matched those from the previous run byte for byte. The first two runs measured only the owner's share price when particular stories appeared; this run lets us trace both stocks throughout the game.

## A second opening, without spoilers

Sign up, wait for the 300 credits to be deducted, and show the first paid mission. Then open the newspaper and ask who committed those first crimes while the new agent was still learning the terminal. The game has an answer. The simulation was already running before your career began, and other agents are still being hired. At the same time, the mission list is tailored to the player's rating. The game gives you something concrete to criticize once listings start repeating and the same mission goes to a different person.

Useful material includes the [first day](01-play.md), the [world before login](03-world.md), the [cost of doing a job](05-contracts.md), and the [first night's log](../../guide/archive/run/events.tsv#L1-L5). This is an outline for a scene in the review. In the test run, the player didn't take a mission after the fee was deducted.

## Three conversations worth putting side by side

**On anonymity.** First, the agent receives an email from a dead colleague: "If you are reading this email then it means I am dead." Later, the player is offered a chance to sell a list of people who are relying on a promise of anonymity. After the deal, the newspaper reminds readers how cautious Uplink is. It's a good opening for a discussion about a choice with a very specific price in credits. [Email](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L1491-L1505), [offer](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/game/scriptlibrary.cpp#L1682-L1697), [news story](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/game/scriptlibrary.cpp#L1750-L1759).

**On the right to rewrite someone else's life.** Andromeda's leader says through his lawyer, "Your entire life is on file, waiting for somebody to tamper with it." In the closing retrospective, an official scoffs at people's fear that someone might open their records and rewrite them. The quote ends, "Its total hysteria." The typo is in the game. If readers have already seen a mission to alter someone's personal history, they won't need the irony explained. [Statement](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L2943-L2954), [official response](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L3004-L3011), [what the client accepts](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/missiongenerator.cpp#L3309-L3358).

**On who came out ahead.** The leader asks, "Do you have any idea how much money Arunmor will make from recent events?" A few stories later, readers learn that Faith has been released as a commercial product. That's evidence that Arunmor had an interest in selling the product. The texts don't prove collusion between the two corporations or establish exactly how much profit Arunmor made. [Question](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L2948-L2953), [product announcement](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L3012-L3016).

## How far the evidence goes

| Strong claim to test | What holds up |
|---|---|
| Thirty rivals play by the same rules | [Agents](03-world.md) do compete for work, but only five mission types have their own code paths for an attempt. The agents don't need full copies of the interface |
| Nothing happens without the protagonist | In [one run](09-observation.md), the trial went ahead without player intervention. At certain points the script itself awards the outcome to the side the player isn't playing for |
| All the news is made up in advance | The wording is prepared in advance. In [two arrests](../../guide/archive/run/events.tsv#L262-L268), the times and names came from that particular game world. In other cases, as with the stock market, the entire conclusion is written in advance |
| The company went bankrupt after the attack | The newspaper's line about the damage, the disappearance of a service, and the [share price update](04-economy.md) each call for separate evidence |
| Reputation shows how well you play | [Uplink and Neuromancer](05-contracts.md) judge different aspects of what you do. Raising one rating can lower the other |
| The handwritten flowchart guarantees five different ending screens | [The document](08-design.md) labels five situations. [In the game](02-story.md), some of them let the player continue their career |

## Small details to illustrate the review

One spread in an [early notebook](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/game%20bible%201/page03-04.jpg) shows a prototype of the mission list. It can sit alongside an [actual mission](../../guide/archive/run/events.tsv#L44-L45) in which Introversion Software asks you to create part of a new identity. On the [obituary page](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/mainmenu/obituary_interface.cpp#L174-L204), the code loops through the awards and builds the string `(%d out of %d)` with 12 as the denominator. Just below it is a hidden team button. For a more personal ending, the review could close with the writer's last line after the newspaper retrospective.

> A tear is forming in my eye ;|

[A developer comment](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L3023-L3025). It never appears on screen.
