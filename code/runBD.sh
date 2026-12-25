#!/bin/bash
# runBD.sh n k E D : one max-degree case, second encoding, kissat; appends result
n=$1;k=$2;E=$3;D=$4; d=runsB; mkdir -p $d; f=$d/n${n}_k${k}_E${E}_D$D.cnf
python3 enc80b.py $n $k $E $D $f; s=$(date +%s.%N); tools/kissat -q $f > $f.out; r=$?
echo "B n=$n k=$k E=$E D=$D rc=$r t=$(echo "$(date +%s.%N)-$s"|bc)" >> B16.txt
