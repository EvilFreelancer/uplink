#!/usr/bin/env python3
import os
import pathlib
import shlex
import subprocess as sp

lab = pathlib.Path(__file__).resolve().parent
build = pathlib.Path(os.environ['UPLINK_BUILD_DIR']).resolve()
release = build / 'release'
ninja = build / 'deps/usr/bin/ninja'
commands = sp.check_output([ninja if ninja.exists() else 'ninja', '-t', 'commands', 'uplink'], cwd=release, text=True).splitlines()
compile_game, = (shlex.split(s) for s in commands if ' -c ' in s and s.endswith('/uplink/src/game/game.cpp'))
link, = (shlex.split(s) for s in commands if ' -o uplink ' in s)
obj = lab / 'story.o'
sp.run(compile_game[:compile_game.index('-MD')] + ['-c', str(lab/'story.cpp'), '-o', str(obj)], cwd=lab, check=True)
assert link[:2] == [':', '&&'] and link[-2:] == ['&&', ':']
link = [arg for arg in link[2:-2] if not arg.startswith('-Wl,--dependency-file=')]
pos = link.index('-o')
link[pos:pos+2] = [str(obj), '-Wl,--wrap=_ZN4Game9IsRunningEv', '-o', str(lab/'uplink-lab')]
sp.run(link, cwd=release, check=True)
