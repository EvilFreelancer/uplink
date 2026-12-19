# 08. What Remains of the 1999 Design

On the [first spread](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/game%20bible%201/page01-02.jpg), the person at the computer is called a "freelance businessman". On the same page, the author has already written down who will pay, what the fee will buy, and what the contractor stands to lose. Companies commission work, and credits buy equipment and software. Failure threatens the loss of the machine, prison, and damage to one's reputation. On the facing page, three titles stand apart - Frontier, Neuromancer, and Johnny Mnemonic. They offer a direct starting point for discussing cultural references. The note alone cannot establish which particular mechanic the author borrowed from each work.

At the bottom right, he tries out a plot. Two corporations struggle for power, a sentient virus emerges, and people lose the ability to leave the network. Higher up is a line about physical brain damage. For an overview, this makes a useful transition to [the obituary in the finished game](01-play.md). The loss most immediately understandable to the player concerns their workstation and their own career. There is nowhere to return to under the old name.

On [pages 3 and 4](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/game%20bible%201/page03-04.jpg), the future screen begins to emerge. On the left is a sketch with `STATUS`, `VIEW`, and `INVENTORY` fields. The author experiments with programming from connectable blocks and wonders about satellite images during a pursuit. On the right, the list of services already includes `News`, `Bulletin board`, `Trading`, and `Equipment`. He has drawn a box around the bulletin board. In the finished game, it is there that the player learns what is valuable today, whose records a client needs, and how much someone else's freedom costs.

[Menu sketch in the first notebook](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/game%20bible%201/page03-04.jpg)

*First notebook, page 4. The author boxed Bulletin board and drew an arrow to a description of the mission list.*

[![Uplink's internal services main menu, showing News Server and Mission list](../../guide/screenshots/detail/menu.png)](../../guide/screenshots/menu.png)

*In the game, News Server and Mission list also appear next to each other. Below them are three separate stores for software, hardware, and gateways.*

The four notebooks [in the developers' collection](11-archive.md) contain 195 images. That is a count of files, not sheets of paper. One scan may show an entire spread.

## How to Read Revelation's Five Acts

The Developer CD includes a Word document by Chris Delay. Its file properties give 22 October 2000 as the creation date and 8 July 2001 as the date last saved. These are document dates, not dates of events in the game. [The original script](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/revelation.doc) is in Word format. Page numbers below refer to an export made with LibreOffice. A different printing method may shift the page breaks.

| Act in the document | PDF pages | Points of comparison with the game |
|---|---|---|
| Arc formation | 1 and 2 | Warning the other agents, the leader's final job, an ambiguous suicide, and a delayed message |
| The Maiden Voyage | 3 and 4 | Maiden Flight and Backfire, passing a copy to a rival, early versions of Faith |
| Faith in chaos | 4 and 5 | The companies' public response, the price of working with ARC |
| Trust is a weakness | 5 and 6 | Missions come from both sides. Three ARC operations already have recognizable names |
| All good things | 6 and 7 | The destruction of the Internet, an arrest, two outcomes for work on Arunmor's side, and the outcome for an observer |

### Whose Property Will Disappear

In the first act, the author describes ARC's objective as "destroy all records of ownership." He goes on to call the corporation the technological wing of the Andromeda movement and explains its goal in terms of ending society's dependence on computing technology. [The first act of the script](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/revelation.doc).

In the final mission, the player hears almost the same phrase from the client himself. "Think about it - we can destroy all records of ownership, reset everyone back to square one, crash the whole damn system." [GrandTour's email](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L3778-L3789). By this point, the player has earned money dozens of times because a record matters more than human memory. Change someone's education data and they have a new qualification. Add a criminal record and a job offer may be withdrawn. Now the client proposes destroying the very system that gave those services their value. This is an interpretation of the story. The code does not separately simulate the redistribution of property after an ARC victory.

### Changes to Pay and Reputation

On [page five](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/revelation.doc), the script says "ARC missions offer no gain in Uplink Rating". It does, however, provide for large sums of money and a drop in Neuromancer. In the implementation, the common handler for closing a special mission awards money and Uplink points according to difficulty, then compares the contact with `internal@ARC.net`. The Neuromancer change is negative for ARC and positive for the others. Whether a particular mission reaches this handler must be checked. Backfire, for example, has its own calculation code. [Common path](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L513-L534), [Backfire](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L692-L737).

### When the Player Did Not Show Up

The most useful note on page six is "News stories should still be created." Just above it, the script says that other agents will attempt the missions and that the outcome will be mostly random. [Diagram on page six](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/revelation.doc).

On the shared mission list, specific people really do take missions. But if the player is not working for ARC, the story can mark Darwin as successful on its own, increase Revelation's version number, and later weaken Faith. For the neutral ending, a code comment says "Grand Tour and Counter attack are done by other people". The story controller then schedules the next scene with a delay of zero or one hour. It does not choose the best of thirty agents or play out a full contest. [ARC operations](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L2275-L2408), [neutral transition](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L2729-L2742), [live log](../../guide/archive/run/events.tsv#L413-L414).

The early diagram labels five endings. They are useful as a list of situations, but five boxes do not promise five separate ending screens. The game can end a career, cut the connection, or leave the agent working and reading about the consequences. See [endings and victory conditions](02-story.md).

## Four Notebooks and the Hunt for Them

[In the foreword to the first book](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/game%20bible%201/readme.txt#L5-L13), Chris dates the start of the notes to 20 May 1999. It covers roughly the first six months of work. For the second, he directs readers to the Bonus CD. [In the foreword to the second](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/game%20bible%202/readme.txt#L5-L17), he names November 1999, approximately a year of development, and several major reworks. Instead of an address for the next volume, he leaves a set of numbers. The third folder in this release contains photographs but no comparable `readme`. Dating the entire third volume from its neighboring folders would be guesswork.

In the first note, the author promised three books. In [the fourth](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/game%20bible%204/readme.txt#L5-L16), he explains why he added another. It covers the period from version 1.01 in October 2001 to July 2002. During those months, the developers worked on the Nakatomi patch, began work on Palm and Mac, and held a treasure hunt. Chris asks readers to distribute `JohnPhilips.dat` through Kazaa and other file-sharing services. A reader looking for the hidden developer diaries became a distributor of the next clue.

### Do Not Attribute Later Features to the Original Release

In the [1.2 changes](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/Installer/data/changes.txt#L518-L549), the developers introduced LANs as a new kind of game space and added tools for them, new gateways, and visual design. A few pages further through the version history, specific fixes can also be checked. For example, [1.3](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/Installer/data/changes.txt#L479-L501) separately mentions ShinyHammer and a bug that prevented readers from reaching the end of an article. In the [heading for this release](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/Installer/data/changes.txt#L1-L15), 10.0 appears above 1.55, with an explanation referring to the Dev CD. An overview should distinguish the original design, the boxed game, updates, the Developer CD, and the modern port. Interface scaling in this build proves nothing about what a player's monitor looked like in 2001.
