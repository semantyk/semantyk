prev=$1; shift
for L in "$@"; do
  timeout 170 python3 eds.py $L cadical195 sol_${prev}_cadical195.txt > c$L.log 2>&1
  tail -n1 c$L.log
  if [ -f sol_${L}_cadical195.txt ]; then prev=$L; else echo fail $L; break; fi
done
