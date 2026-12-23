#!/bin/bash
# all.sh rom steps album-dir : colour and mono checks, 8 jobs at a time
cd ~/gq; rm -f out/alb*.pkl out/tc?.txt out/tm?.txt; t=$SECONDS
for i in 0 1 2 3 4 5 6 7; do timeout 55 python3 test/t_color.py $1 $i 8 $2 a > out/tc$i.txt 2>&1 & done; wait
for i in 0 1 2 3 4 5 6 7; do timeout 55 python3 test/t_mono.py $1 $i 8 > out/tm$i.txt 2>&1 & done; wait
echo "colour:"; cat out/tc?.txt | sort | uniq -c | head -${N:-30}; echo "mono:"; cat out/tm?.txt | sort | uniq -c | head -12; [ -n "$3" ] && python3 test/album.py $3; echo $((SECONDS-t)) s
