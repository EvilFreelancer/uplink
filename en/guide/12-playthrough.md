# 12. The WideTest Playthrough. A Spoiler Diary

**How to read this.** I first played through the interface in a normal Linux build. From the 18 April checkpoint, I separately tested the branches in the engine. The endings section distinguishes between the two methods. [Back to contents](README.md).

I sent the client an email that already said the job was done. At that point I hadn't even opened the training server. The game let me press Send and sent a rejection a second later.

> You don't appear to have attached the file.

That was a deliberate test. My second mistake was accidental. I mistook the end of the transfer for the end of the copy operation. In Uplink, those are two different events.

## 24 March. Two replies to the first mission

**Ordinary play.** I loaded a copy of the WideTest profile immediately after registration, before completing the first mission. I had 3,000 credits, an ALPHA gateway and an email recommending that I take the test. This starting point can be reproduced without following my later decisions. The first save copy was made before any purchases.

[![The Uplink store on the left, the reply to an empty email on the right](../../guide/journey/order.png)](../../guide/journey/order.png)

*The Uplink store on the left, the reply to an empty email on the right. The client wrote "Mission NOT completed", but the mission icon remained at the right edge of the screen.*

My second attempt to submit the job required spending half my money on an in-game program costing 1,500. The job itself paid exactly zero. The training machine terminated the first direct connection, but let me return. There was no penalty or loss screen.

[![The first attempt ended with "Connection terminated by remote host"](../../guide/journey/access.png)](../../guide/journey/access.png)

*The first attempt ended with "Connection terminated by remote host". In this exercise, returning to the gateway is enough.*

On the second attempt I rushed to press Proceed. First I saw "Invalid Name or Code", then the in-game program finished filling in the field. The old error remained on the screen. Clicking the same button again opened the menu. If you look only at the conspicuous message, it's easy to start over unnecessarily.

[![Uplink test data is being transferred on the left](../../guide/journey/target.png)](../../guide/journey/target.png)

*Uplink test data is being transferred on the left. On the right, the file is not yet in Memory Banks.*

My first click on an empty space came while the transfer was still underway. After it finished, I clicked the memory again. A green bar appeared across six blocks. Only then did the name become available in the attachment list. Leaving the server before that point is risky. [The copier changes state rather than writing a file](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/interface/taskmanager/filecopier.cpp#L354-L366).

[![The same data is now visible on both the training machine and my gateway](../../guide/journey/file.png)](../../guide/journey/file.png)

*The same data is now visible on both the training machine and my gateway. The green bar on the right starts at address 002.*

[![In the second reply, the file name replaces None attached at the bottom of the email](../../guide/journey/filled.png)](../../guide/journey/filled.png)

*In the second reply, the file name replaces None attached at the bottom of the email. That line matters, not the prewritten text above it.*

I sent the file without carrying out the instruction to remove my traces. The mission disappeared, and after restarting I still had the Beginner rank. This check has a clear limit. [Acceptance of a single file](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/missiongenerator.cpp#L2853-L2875) checks the attachment name and whether it is unencrypted. It does not read logs. That says nothing about the consequences of a separate investigation on another machine.

[![After loading the 24 March save, a readable entry appeared among the locked ones on the mission list](../../guide/journey/bbs.png)](../../guide/journey/bbs.png)

*After loading the 24 March save, a readable entry appeared among the locked ones on the mission list. Beginner and Neutral are visible on the right. I selected a locked entry, so the bottom still says my rank is insufficient.*

## 15 April. How to get a job without getting in

**Ordinary play, a check from one save.** After the tutorial, the mission list let me inspect the terms of the first paid job and talk to the client. I decided not to take it and sped up time. The story continued without my having to work up to a high rank. A posthumous email from Moondawgy, dated 13 April, 19:00, appeared in my inbox. I read it on the 15th. The address of the ARC Central Mainframe appeared on the gateway.

At point `03` I split the game in two. In the first copy I clicked the new address once. I didn't even reach the login screen.

[![15 April](../../guide/journey/visit.png)](../../guide/journey/visit.png)

*15 April. "Failed to establish connection" looks like a dead end. I hadn't received a mission from ARC yet.*

[![The invitation "An offer you can't refuse" arrived at 00:00 on 17 April](../../guide/journey/offer.png)](../../guide/journey/offer.png)

*The invitation "An offer you can't refuse" arrived at 00:00 on 17 April. I opened it the next day. ARC was already talking about my interest in its system.*

[![Control from the same save](../../guide/journey/ctrl2.png)](../../guide/journey/ctrl2.png)

*Control from the same save. I did not click the ARC address. At 23:15 on 19 April, the most recent email was still Moondawgy's warning from the 13th.*

The [address selection handler](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/interface/remoteinterface/linksscreen_interface.cpp#L134-L141) first calls Connect and only then opens the destination screen. [At connection time](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/connection.cpp#L209-L219), the game already records interest in ARC. [Refusal of the external connection](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/interface/remoteinterface/remoteinterface.cpp#L168-L185) follows later. It resets the route, but not the flag. In the [recruitment scene](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L1724-L1758), the flag is enough to trigger the invitation. This is a mismatch between feedback and story. I wouldn't call it a writing error. The company could well have noticed even a failed attempt. But after such a refusal, the player has no reason to think they've already made progress.

## 18 April. Two employers, one file

**Ordinary play.** I replied to ARC's offer, leaving the prewritten email text unchanged. Revelation 1.0, a mission to test it and a 10,000 advance appeared on my gateway. My balance rose to 11,200. The arithmetic worked out to the credit. Of the original 3,000, I spent 1,500 on the purchase and another 300 went on charges during April. Only a few in-game minutes passed before Arunmor wrote to me.

[![A counteroffer](../../guide/journey/counter.png)](../../guide/journey/counter.png)

*A counteroffer. It arrives only after ARC has issued the mission and transferred the money. The next scene is scheduled for two in-game minutes after the reply to ARC.*

**Common fork `05-fork`.** I exited the game normally, saved a copy of the profile and loaded it again. The clock read 08:54:19 on 18 April. Both emails were present, Revelation was in memory, and the MaidenFlight mission could still be completed. This is the last common point for the four test runs below. [How the game schedules the next scene](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L623-L646).

[![After reloading, I opened my reply to Arunmor](../../guide/journey/sendfile.png)](../../guide/journey/sendfile.png)

*After reloading, I opened my reply to Arunmor. The list above the attachment button contains both Revelation and the training data. An extra mission can be completed, while a forgotten file can occupy memory for a long time.*

[![Backfire](../../guide/journey/submitted.png)](../../guide/journey/submitted.png)

*Backfire. I selected Revelation and checked the recipient. I did not run the program on my own gateway.*

[![18 April, 08:54](../../guide/journey/answerfaith.png)](../../guide/journey/answerfaith.png)

*18 April, 08:54. Arunmor confirms receipt. The account already holds 26,200, the new Uplink rank is Novice, and the unofficial rating is Neutral.*

The most unsettling thing here is the lack of immediate confirmation that I'd broken with the first client. I received 15,000 credits from the second employer, but the first employer's mission remained in the interface. Judging by the icons, you might try to complete both. In fact, [loyalty has already changed](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L728-L747). The old mission is [removed by the next scene](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L1844-L1865), whose delay is chosen from 0 to 11 in-game hours.

[![ARC sent Warning at 13:54 the same day](../../guide/journey/chapter4.png)](../../guide/journey/chapter4.png)

*ARC sent Warning at 13:54 the same day. Exactly five in-game hours passed between the emails. By 25 April the MaidenFlight icon was gone. The date at the top of the screenshot shows when it was read.*

## May. Missions disappear all at once

**Ordinary play, the same Arunmor game.** I left three contracts outstanding to find out whether the story would reach its conclusion without them. The first paid 10,000, the second and third 30,000 each. That's 70,000 in potential earnings, not a penalty. By the second half of May I was used to the missions waiting in the bottom-right corner. I submitted none of them.

[![19 May](../../guide/journey/orders.png)](../../guide/journey/orders.png)

*19 May. Three cards from one game, left to right: Tracer, TakeMeToYourLeader and ARCInfiltration. I placed the excerpts side by side for comparison. Each full screenshot is available below.*

Open separately: [first mission](../../guide/journey/firstact.png), [second](../../guide/journey/secondact.png), [third](../../guide/journey/thirdact.png).

After loading `10-may` from 25 May, I opened the last of the three missions and sped up time again. On 27 May the old window disappeared and the clock returned to normal speed. Only one of the three icons remained on the panel. Inside was an entirely different job.

[![CounterAttack, 50,000 credits](../../guide/journey/alert.png)](../../guide/journey/alert.png)

*CounterAttack, 50,000 credits. The beginning of the outbreak is more noticeable in the new red dots on the map than in the changed icons. The clock at the top shows 27 May.*

This is not a loading error. The [scenario first removes the previous contracts](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L2580-L2593), then [issues the final one and restores normal speed](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L2675-L2700). The [removal itself](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L542-L564) does not impose a 70,000 penalty. An open card grants no reprieve.

### What speeding up cost me

I exited with F12, copied `11-crisis` and continued from the copy. The mission briefing says the disease is spreading. An open card does not pause the world. I skipped the defence, let the clock run on and watched the world map change.

[![27 May](../../guide/journey/redmap.png)](../../guide/journey/redmap.png)

*27 May. The same continents and the same addresses. Now some nodes have turned red, others black. The connection buttons and local tools are still available.*

[![The interface disappeared](../../guide/journey/aftermath.png)](../../guide/journey/aftermath.png)

*The interface disappeared. The message about problems at network providers starts breaking apart as it is being typed. This is an in-game scene, not a Linux freeze.*

[![Logging in again as WideTest](../../guide/journey/reobit.png)](../../guide/journey/reobit.png)

*Logging in again as WideTest. I had one special award, 25,900 credits in the final statistics and 48,600 points. There is no way back to the map from this profile.*

**The costliest mistake is leaving the only copy of the profile in the working folder.** Before the ending, the file was 1,310,809 bytes. After the loss, the same WideTest.usr was 239 bytes. Two repeated exits produced the same SHA-256. After restoring a separate copy of `11-crisis`, I saw the map again with CounterAttack active. When [writing Game Over](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/game/game.cpp#L389-L409), the game saves an obituary instead of the world. [Loading reads it back](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/game/game.cpp#L336-L354). These sizes apply to this particular game. A different cause of termination produced a different size.

## The same fork. Four outcomes and a control without an employer

**Engine experiment.** In ordinary play I reached defeat on Arunmor's side. To compare endings, I returned to `05-fork`. In four independent copies, a temporary program called game handlers in place of some mouse actions. The engine determined the side, new missions and their completion. I do not present either victory as an uninterrupted manual playthrough. The final screenshots below show the normal build running these loaded copies.

|Side and log|Credited|What happened on 27 May|
|---|---|---|
|[Arunmor, active](../../guide/journey/arunmor.txt)|Backfire, Tracer, CounterAttack|12:59. The list of infection sites is empty; a victory email arrived. The career can continue.|
|[Arunmor, without defence](../../guide/journey/arunmor-idle.txt)|Backfire only|23:05. There are 20 infection sites on the list. Uplink closed; CounterAttack was not credited.|
|[ARC, active](../../guide/journey/arc.txt)|MaidenFlight, Darwin, GrandTour|14:56. The last measurement recorded 23 infection sites. Uplink closed; the contract was paid.|
|[ARC, no action in the finale](../../guide/journey/arc-idle.txt)|MaidenFlight only|15:07. A raid; the contract was not credited, and the agent lost the job for collaborating with ARC.|

**The neutral control** began earlier, from my `08-without-visit` save. In it the agent had not received an invitation. I let the [engine continue this game](../../guide/journey/neutral.txt) without player action. On 5 June it reached act 6, scene 1; loyalty remained zero and no special missions had been credited. This checks that the epilogue is reached. It does not prove that a second player acted independently in the world and completed the entire campaign in my place.

The active act-four runs checked completion of Darwin and Tracer. SaveItForTheJury, ShinyHammer, TakeMeToYourLeader and ARCInfiltration were checked only for issuance. Each has a separate save. In the passive runs, after choosing a side I skipped all three jobs and still received the final mission. The comparison does not measure the effect of skipping one mission. By the finale, program versions and event timing also differed.

### Arunmor. Who was actually arrested?

[![I opened the victorious Arunmor save](../../guide/journey/a4.png)](../../guide/journey/a4.png)

*I opened the victorious Arunmor save. The email subject says "Arunmor has been busted". Inside, the author writes about a raid on ARC headquarters.*

This is a confirmed text error. The [subject and body are created in the same place](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L2902-L2919). The player has little time, and the subject of an unread email reverses the meaning of the news. To fix it, I would change it to "ARC has been busted". The real danger is in the next sentence of the email. There will be no new launches after the raid, but the remaining infection sites can still destroy the network.

[![The next email, sent in the same minute](../../guide/journey/a3.png)](../../guide/journey/a3.png)

*The next email, sent in the same minute. "Revelation has been destroyed" confirms victory, and the interface remains available.*

The harness invoked the in-game Faith from the first minute. It left the last infection site until the raid, then removed it. This allowed the completion check itself to be tested. There is a potential trap. The [victory check](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L4605-L4638) runs when the game removes an address from the list. It requires the raid to have already happened. If the list is empty by the time of the raid and no such call occurs again, changing the flag in the arrest scene alone will not award victory. This is a conclusion from the code. I did not reproduce a stall caused by clearing the list too early in ordinary play.

### ARC. A successful job sends the player to the obituary too

[![GrandTour](../../guide/journey/gta.png)](../../guide/journey/gta.png)

*GrandTour. From a copy prepared by the engine, I opened the ARC mission card. The final job promises 50,000 credits.*

[![The starting ALPHA still held the training data and two versions of Revelation](../../guide/journey/memory24.png)](../../guide/journey/memory24.png)

*The starting ALPHA still held the training data and two versions of Revelation. In total, 23 of 24 Gq are occupied. This game did not require a memory upgrade.*

Two emails with attachments accompany [issuance of the mission](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L2600-L2640). Don't rely on the mere presence of an email. The [player attempts to write the data to memory](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/player.cpp#L57-L68), but does not check the [storage response](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/computer/databank.cpp#L62-L73) here. This is a risk if there is not enough contiguous space. In the first version of the harness, I mistakenly copied attachments that had already been delivered a second time. I removed the duplication and repeated the experiment with the original 24 Gq. That repeat is the one included in the table and save set.

**Two outcomes after Darwin.** For the first screenshot, I opened `engine/arc/06-grand-tour` and let the deadline pass in ordinary play. For the second, the harness continued this variant until the outbreak became irreversible. I opened `08-threshold` in the normal client and waited for the ending. The first of these two attempts differs from the passive run in the table. Here Darwin had already been completed. The second screenshot shows the outcome after the specified threshold, not my ability to reach it in 15 minutes.

[![The deadline passed](../../guide/journey/timeoutobit.png)](../../guide/journey/timeoutobit.png)

*The deadline passed. The stated reason is working for Andromeda during the crisis. Two awards, 35,900 credits, 79,200 points.*

[![ARC victory](../../guide/journey/victoryobit.png)](../../guide/journey/victoryobit.png)

*ARC victory. Three awards, 85,900 credits, 151,200 points. The notification of the network collapse matches the one from my defeat on Arunmor's side.*

**The 72,000-point difference can be accounted for exactly.** GrandTour pays the agent 50,000 credits, the third special award gives another 20,000 points, and 20 difficulty points add 2,000. This is visible in the [mission card](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L3792-L3800), [payment handler](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L505-L538) and [obituary formula](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/game/gameobituary.cpp#L92-L111). It's just a pity there's nothing left to buy with the money.

**What I initially mistook for an error.** The [shared outbreak scene](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L2925-L2937) contains a call to credit GrandTour even when Arunmor loses. However, the mission must be on the player's list, or the handler awards neither payment nor the award. The victory message via WinCode in [this version of the obituary](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/mainmenu/obituary_interface.cpp#L118-L140) is hidden by conditional compilation. On the losing side's screen I saw only one award, for Backfire. I found no false credit for GrandTour.

## What to check before your own attempt

1. Make a separate copy of the profile before replying to Arunmor. In my experiment this is point `05-fork`. The profiles themselves are not published;
2. after receiving an email with an attachment, check memory. Before sending, look at the File line. A filled-in email body proves nothing;
3. don't take a refusal to connect to ARC as a reason to start over. For me, the visit itself was enough;
4. save a separate checkpoint before the end of May. During the crisis, don't speed up the clock while reading mail. [Fifteen and ten in-game minutes](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/game/data/data.h#L383-L384) refer to the raid, not a guaranteed time before the network is lost;
5. after Game Over, compare the cause, payment and awards. The same outbreak message does not answer whether the job was completed.

## How the material was obtained

Linux x86-64, full Developer CD 10.0 build, revision `0a2dca9`, interface at 200% at 1920 × 1080. The ordinary game ran through SDL in a separate Xvfb. I controlled the mouse and keyboard with xdotool, with artificial waits between actions. My delays are therefore unsuitable for estimating human reaction time. Sound was not tested in this run. All game dates refer to the WideTest world. Names, exact times and the order of some events change in another world.

For the test, a [temporary wrapper](../../guide/journey/engine/story.cpp) loaded a copy of the profile and updated the world with a fixed initial seed of 117. The step size before the finale was five in-game minutes, and one minute when checking reports and during the finale. The harness called methods of in-game programs, sent messages and simulated delivery of nine Darwin files with the in-game encryption flag already cleared. In GrandTour it processed up to two in-game machines per step; for Faith it allowed up to three attempts per infection site. This is not a measure of manual difficulty. It did not set act numbers, the side or the victory flag. The logs retain experiment events without operational startup output. The outbreak threshold is [20 entries](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/game/data/data.h#L568), but the [ending is scheduled after a delay](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp#L4558-L4576). Thus, 23 in the last measurement does not mean the threshold is 23.

[Conditions for reproducing the experiment](journey/README.md) · [Run script](../../guide/journey/engine/gui/reproduce.sh) · [Building the harness](../../guide/journey/engine/build.py) · [Gameplay isolation](../../guide/journey/engine/run.sh).
