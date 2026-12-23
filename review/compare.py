import re, sys
sys.path.insert(0, '.')
from rcheck import D_formula, C_formula
rows = {}
for fn in ['rb_label_out.txt', 'rb_mid_out.txt', 'rb_big_out.txt']:
    for line in open(fn):
        m = re.match(r's=(\d+) N=(\d+) words=\d+ components=(\d+) markfree=(\d+)(.*)', line)
        if m:
            s, N, c, z = map(int, m.groups()[:4]); rest = m.group(5)
            lab = None
            if 'labelcheck' in rest:
                lab = ('const_violations=0' in rest and '(=components? yes)' in rest and 'prop7_mismatch=0' in rest)
            rows[(s, N)] = (c, z, lab)
bad = 0
for (s, N), (c, z, lab) in sorted(rows.items()):
    okc, okz = C_formula(s, N) == c, D_formula(s, N) == z
    if not (okc and okz) or lab is False:
        bad += 1; print('MISMATCH', s, N, c, C_formula(s, N), z, D_formula(s, N), lab)
nl = sum(1 for v in rows.values() if v[2]); 
print(f'{len(rows)} (s,N) pairs compared with C_formula and D_formula; mismatches: {bad}; label-checked pairs: {nl}')
by_s = {}
for (s, N), (c, z, lab) in rows.items(): by_s.setdefault(s, []).append((N, lab))
for s in sorted(by_s):
    Ns = sorted(by_s[s]); print(f' s={s}: N={Ns[0][0]}..{Ns[-1][0]} (count), label check for N in', [N for N, lab in Ns if lab])
# problem table values
tab2 = [D_formula(2, N) for N in range(3, 9)]; tab3 = [D_formula(3, N) for N in range(3, 7)]
print('D_2(3..8)=', tab2, ' C_2(3..8)=', [rows[(2, N)][0] for N in range(3, 9)])
print('D_3(3..6)=', tab3, ' C_3(3..6)=', [rows[(3, N)][0] for N in range(3, 7)])
