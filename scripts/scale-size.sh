#!/usr/bin/env bash
set -euo pipefail

it=200
for sz in 30 40 50;
do
    for th in 1 2;
    do
        echo "sz=$sz th=$th it=$it"
        OMP_NUM_THREADS=$th mpirun -np 1 ./build/lulesh2.0 -i $it -s $sz | grep "Elapsed"
    done
done
