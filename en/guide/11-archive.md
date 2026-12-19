# 11. Where to find the original quote

To look up a line, start with the [localization file](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt). In version 10.0, some text comes from the [story](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp), [news](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/newsgenerator.cpp), and [contract](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/missiongenerator.cpp) generators. The surrounding code shows exactly when the player will see the line.

## The version 1.31 string table

The [original strings.txt](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt) is from version 1.31. It has 12,666 lines, including blank separators. The `en` tag occurs 3,005 times, `en*` 1,975 times, and `gr` 2,706 times. These mark English strings, fragments flagged as not needing translation, and German text, respectively. The developers name version 1.31 explicitly and explain the asterisk in the [localization guide](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/docs/language.html#L49-L67). A literal `\n` within a string marks a line break in the game.

| What to look for | Go to lines |
|---|---|
| Subscription renewal and the dead agent's email | [1035-1039](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt#L1035-L1039) |
| The list's buyer and the report on the killings | [1045-1066](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt#L1045-L1066) |
| Stock market screen | [2895-2901](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt#L2895-L2901) |
| Why the client hasn't paid yet | [4185](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt#L4185) |
| Invitation from ARC | [4666](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt#L4666) |
| Automatic send after seven days | [4794](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt#L4794) |
| Verdict and retrospective | [4991-5000](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt#L4991-L5000) |
| ARC's final mission | [5121](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt#L5121) |
| The Micro software joke | [5625](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt#L5625) |
| Rejection due to a criminal record | [8204](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt#L8204) |

## The game's text resources

All seven text files were extracted from a copy of `data.dat` using the game's own resource reader. The other three `.txt` files came from `patch.dat` and `loading.dat`, with their directory paths preserved. These files supply data to the generators. None of the ten files contains the complete script. See the [list of archives the game loads](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/uplink.cpp#L1022-L1039) and the [developers' note on the script](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/docs/quick%20source%20tour.html#L46-L53).

| Purpose | Files in the game resources |
|---|---|
| Aliases, first names, and surnames | `agentaliases.txt`, `fornames.txt`, `surnames.txt` |
| Company names | `companya.txt`, `companyb.txt` |
| Ten gateway models | `gatewaydefs.txt`, lines 1-25 for ALPHA, 87-98 for TRINITY |
| In-game word list | `wordlist.txt` |
| Sample LAN, theme, and loading screen | `sample.txt`, `theme.txt`, `filenames.txt` |

## Development, versions, and observations

Original documents from the developers include the [readme](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/Installer/data/readme.txt), the [license shipped with the game](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/Installer/data/license.txt), the [changelog](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/Installer/data/changes.txt), and the [modding documentation](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/Installer/data/mods.txt). The [credits](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/Installer/data/readme.txt#L279-L320) list the contributors.

See [Chris Delay's early script](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/revelation.doc) and the [comparison with the game](08-design.md). The developers' notebooks are available in a separate repository: [first](https://github.com/EvilFreelancer/uplink-source-code/tree/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/game%20bible%201), [second](https://github.com/EvilFreelancer/uplink-source-code/tree/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/game%20bible%202), [third](https://github.com/EvilFreelancer/uplink-source-code/tree/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/game%20bible%203), and [fourth](https://github.com/EvilFreelancer/uplink-source-code/tree/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/game%20bible%204). The original introductions survive for the [first](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/game%20bible%201/readme.txt), [second](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/game%20bible%202/readme.txt), and [fourth](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/game%20bible%204/readme.txt) notebooks.

For this analysis we logged [events](../../guide/archive/run/events.tsv), [daily snapshots](../../guide/archive/run/days.tsv), and [share prices and the top story](../../guide/archive/run/market.tsv). The [log](09-observation.md) and the [market check](10-review.md) describe the columns and the limits of the experiment. The game's source code and archives, complete copies of the notebooks, and player profiles are not included here.
