#!/usr/bin/env bash
set -euo pipefail
lab=$(cd -- "$(dirname -- "$0")" && pwd)
build=$(realpath "${UPLINK_BUILD_DIR:?set UPLINK_BUILD_DIR}")
if [[ ${1:-} != --inside ]]; then
    mode=${1:?mode required}
    case "$mode" in arc|aru|arc-idle|aru-idle|control|stock) ;; *) echo "Unknown mode" >&2; exit 2 ;; esac
    input=$(realpath "${2:?path to source save required}")
    out="$lab"
    if [[ ${3:-} == gui ]]; then
        out="$lab/gui"
    fi
    mkdir -p "$out"
    rundir=$(mktemp -d "$out/$mode.XXXXXX")
    printf '%s\n' "$rundir"
    mkdir -p "$rundir/home/.uplink" "$rundir/saves" "$rundir/tmp"
    cp "$input" "$rundir/home/.uplink/WideTest.usr"
    sha256sum "$input" >"$rundir/run.log"
    binary="$lab/uplink-lab"
    [[ "$mode" != stock ]] || binary="$build/release/uplink"
    cp "$binary" "$rundir/uplink"
    for resource in "$build/release/"*.dat; do ln -s "$resource" "$rundir/"; done
    cd "$rundir"
    unset DISPLAY XAUTHORITY
    export __GLX_VENDOR_LIBRARY_NAME=mesa
    export __EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/50_mesa.json
    export HOME="$rundir/home" XDG_CONFIG_HOME="$rundir/home/.config" XDG_DATA_HOME="$rundir/home/.local/share" XDG_CACHE_HOME="$rundir/home/.cache" TMPDIR="$rundir/tmp"
    export LAB_RUN="$rundir" LAB_MODE="$mode" SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy LIBGL_ALWAYS_SOFTWARE=1
    export PATH="$build/deps/usr/bin:$PATH" LD_LIBRARY_PATH="$build/deps/usr/lib/x86_64-linux-gnu"
    exec bwrap --unshare-net --ro-bind / / --dev /dev --tmpfs /dev/shm --bind "$rundir" "$rundir" --tmpfs /tmp --dir /tmp/.X11-unix --chdir "$rundir" xvfb-run -a -n 117 -e /dev/stderr -s '-screen 0 1920x1080x24 -nolisten tcp' bash "$lab/run.sh" --inside >>"$rundir/run.log" 2>&1
fi
printf 'Xvfb DISPLAY=%s HOME=%s mode=%s\n' "$DISPLAY" "$HOME" "$LAB_MODE"
ulimit -c 0
binary="$LAB_RUN/uplink"
stdbuf -oL -eL "$binary" -game_firsttime '!graphics_uiscale' 200 &
pid=$!
trap 'kill "$pid" 2>/dev/null || true; if [[ -f "$HOME/.uplink/debug.log" ]]; then cat "$HOME/.uplink/debug.log"; fi' EXIT
wid=$(timeout 15 xdotool search --onlyvisible --sync --name '^uplink$' | head -1)
xdotool windowfocus "$wid"
sleep 1.1
xdotool mousemove 177 689 sleep .08 click 1
sleep .55
xdotool mousemove 1095 860 sleep .08 click 1
if [[ "$LAB_MODE" == stock ]]; then
    sleep 2
    import -window root -resize 960x540 "$LAB_RUN/loaded.png"
    xdotool key F12
fi
for ((i=0;i<900;i++)); do
    if ! kill -0 "$pid" 2>/dev/null; then
        wait "$pid"
        if [[ "$LAB_MODE" == stock ]]; then
            grep -q '^Loading profile from .*WideTest\.usr\.\.\.success' "$HOME/.uplink/debug.log"
            grep -q '^Saving profile to .*Moving profile to .*WideTest\.usr\.\.\.success' "$HOME/.uplink/debug.log"
            printf 'STOCK LOAD AND SAVE OK\n'
        fi
        exit 0
    fi
    sleep .1
done
printf 'Timed out waiting for game\n' >&2
exit 124
