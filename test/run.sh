#!/bin/bash
# run.sh rom script.lua outdir [timeout]
mkdir -p "$3"; export OUT="$(realpath "$3")" GQ=$HOME/gq
H=$(mktemp -d); cp -r $GQ/home/. $H/
$GQ/test/mesenh $H "$1" "$2" ${4:-120} > "$OUT/emu.txt" 2>&1; rc=$?
rm -rf $H; tail -${TAILN:-15} "$OUT/log.txt"; [ $rc = 0 ] || { echo "rc $rc"; tail -5 "$OUT/emu.txt"; }
