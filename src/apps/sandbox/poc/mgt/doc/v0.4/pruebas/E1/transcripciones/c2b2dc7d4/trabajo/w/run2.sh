#!/bin/bash
# usage: run2.sh N "rholist" k p mlo mhi c1 c2 vf  (fixed seeds, 4 parallel)
N=$1; R=$2; shift 2
i=0
for r in $R; do
  i=$((i+1))
  /tmp/e1/c2b2dc7d4/w/sim $r $N $((1000+i)) "$@" &
  if (( i % 4 == 0 )); then wait; fi
done
wait
