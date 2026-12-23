#!/bin/sh
# Reproduce every check of the PC-90609 solution. Needs python3 (standard library only) and a C compiler.
set -e
cd "$(dirname "$0")"
echo "== Theorem 6, Proposition 7 and the stack method, on every word (Python brute force; writes counts_py.txt)"
python3 label.py
echo "== Larger cases with the C transliteration of the brute force (writes brute_c_large.txt)"
cc -O2 -o brute_c brute.c
for a in "2 11" "2 12" "3 8" "3 9" "4 6" "4 7" "4 8" "5 6" "5 7" "6 6" "2 13"; do
  set -- $a; ./brute_c $1 $2
done > brute_c_large.txt
cat brute_c_large.txt
echo "== Formulas D_s(N) and C_s(N) against the counts produced above"
python3 formula_all.py counts_py.txt brute_c_large.txt
rm -f brute_c
