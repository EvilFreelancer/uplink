# Checking the story branches

The [diary](../12-playthrough.md) separates play through the interface from checks of conditions in the engine. The `engine` folder contains an experimental test harness for Linux x86-64, not the game. The harness is not part of the Uplink source code. The logs can be read without installing the game.

## Data

- [ARC](../../../guide/journey/arc.txt) and [ARC with no action in the finale](../../../guide/journey/arc-idle.txt);
- [Arunmor](../../../guide/journey/arunmor.txt) and [Arunmor without defence](../../../guide/journey/arunmor-idle.txt);
- [control without a visit](../../../guide/journey/neutral.txt).

Times are given according to the in-game clock. `completed` stores a bitmask of special missions, while `infected` gives the length of the scenario's list of infection sites. `gameover=1` does not in itself mean defeat for an ARC agent. The four branches start from one copy, the neutral control from another. Checksums in the logs refer to local saves.

## Experimental conditions

A full Developer CD 10.0 build from revision `0a2dca9`, CMake, GCC, GNU ld, Ninja and an already built `uplink` target in `$UPLINK_BUILD_DIR/release`. Bash, Python 3, bwrap with network isolation, Xvfb, xdotool and Mesa were used. ImageMagick is required to check `stock` mode. Paths and compilation commands are designed for the configuration described here. Before reproducing the experiment, copy `engine` to a separate working directory. All results are written alongside the scripts.

You need your own trusted WideTest profile from the same version. At the common fork, both companies have already made their offers, Revelation 1.0 is in memory, MaidenFlight is active and the player has not yet chosen a side. The run requires a suitable world state, not an arbitrary agent. The scripts do not create this starting point. The original profiles are not published, so a byte-for-byte reproduction using this repository alone is impossible.

```bash
export UPLINK_BUILD_DIR=/path/to/uplink-source-code/build
bash engine/gui/reproduce.sh /path/to/05-fork.usr
```

The harness runs four processes sequentially in separate environments. The neutral control requires an earlier copy made after missing the invitation. First build the wrapper and specify the corresponding file.

```bash
python3 engine/build.py
bash engine/run.sh control /path/to/08-without-visit.usr gui
```

These tests checked the story handlers. Direct method calls do not measure how long a human needs to operate the interface. The diary and logs list the operations performed.
