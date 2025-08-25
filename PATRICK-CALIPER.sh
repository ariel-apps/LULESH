CALI_CONFIG="runtime-report,exclude_regions=\"startswith(Comm)\"" OMP_NUM_THREADS=1 mpirun -np 8 ./lulesh2.0
CALI_CONFIG="runtime-report,output=s30t1i200.out,output.append=false,exclude_regions=\"startswith(Comm)\"" OMP_NUM_THREADS=1 mpirun -np 1 ./build/lulesh2.0 -i 200
