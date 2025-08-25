#!/usr/bin/env python3
import re
import statistics as st
import argparse

parser = argparse.ArgumentParser(description="Parse LULESH output.")
parser.add_argument("filename", type=str, help="The name of the file to process.")
args = parser.parse_args()

with open(args.filename) as file:
    lines = file.readlines()

pattern = re.compile('^cycle')
ratios = []
print('cycles time dt TI_ms LLF_ms LLF_to_TI')
for l in lines:
    if pattern.match(l):
        l
        #cycle = 932, time = 1.000000e-02, dt=1.344665e-05, TI_ms=1.008000e-03, LLF_ms=1.975868e+01
        _, _, cycles, _, _, time, _, _, dt, _, _, TI_ms, _, _, LLF_ms = l.replace(",", "").split()
        LLF_to_TI = float(LLF_ms) / float(TI_ms)
        ratios.append(LLF_to_TI)
        print(cycles, time, dt, TI_ms, LLF_ms, f'{LLF_to_TI:.6e}')

print('Report on ratio of LLF to TI')
print(f'Mean:\t{st.mean(ratios):.2e}')
print(f'Median:\t{st.median(ratios):.2e}')
print(f'StdDev:\t{st.stdev(ratios):.2e}')


