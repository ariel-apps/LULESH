#!/usr/bin/env bash
set -euo pipefail

for th in 1 2 3 4 5 6 7 8;
do
    OMP_NUM_THREADS=$th mpirun -np 1 ./build/lulesh2.0 -i 200 | grep "Elapsed"
done
