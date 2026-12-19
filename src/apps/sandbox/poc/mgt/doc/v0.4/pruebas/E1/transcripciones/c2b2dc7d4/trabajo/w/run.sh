#!/bin/bash
# usage: run.sh N k p mlo mhi c1 c2 vf  -> prints rho y for zona + regimes
N=$1; shift
for r in 0.15 0.3 0.35 0.4 0.45 0.5 0.55 0.6 0.65 0.7 0.75 0.8 0.9 0.92 0.94 0.95; do
  /tmp/e1/c2b2dc7d4/w/sim $r $N $((RANDOM+1)) "$@" &
done | sort -n
wait
