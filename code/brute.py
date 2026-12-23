"""Brute-force move graph of the periodic colored Fredkin chain (PC-90609).
Letters: 0..s-1 = u_1..u_s ; s..2s-1 = d_1..d_s.  Words of length N on a ring (numbered sites).
Moves on consecutive sites (cyclic): (u_a d_a x) <-> (x u_a d_a);  (u_a d_a) <-> (u_b d_b).
Marked: some cyclic neighbouring pair (u_a, d_b) with a != b."""
import sys, itertools
from collections import defaultdict

def components(s, N):
    L = 2*s
    nw = L**N
    parent = list(range(nw))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb
    pw = [L**i for i in range(N)]  # letter at site i is digit i (site 0 least significant)
    def enc(w):
        return sum(c*pw[i] for i, c in enumerate(w))
    for code in range(nw):
        w = [(code//pw[i]) % L for i in range(N)]
        for i in range(N):
            a, b = w[i], w[(i+1) % N]
            if a < s and b == a + s:  # peak at (i, i+1)
                # recolor
                for c in range(s):
                    if c != a:
                        w2 = w[:]; w2[i] = c; w2[(i+1) % N] = c + s
                        union(code, enc(w2))
                # P x -> x P  using sites (i, i+1, i+2)
                if N >= 3:
                    x = w[(i+2) % N]
                    w2 = w[:]; w2[i] = x; w2[(i+1) % N] = a; w2[(i+2) % N] = a + s
                    union(code, enc(w2))
    comp = defaultdict(list)
    for code in range(nw):
        comp[find(code)].append(code)
    def marked(code):
        w = [(code//pw[i]) % L for i in range(N)]
        for i in range(N):
            a, b = w[i], w[(i+1) % N]
            if a < s and b >= s and b - s != a:
                return True
        return False
    zero = 0
    for r, mem in comp.items():
        if not any(marked(c) for c in mem):
            zero += 1
    return len(comp), zero, comp, pw

if __name__ == '__main__':
    for s, N in [(1, 3), (1, 4), (1, 5), (1, 6), (2, 3), (2, 4), (2, 5), (2, 6), (2, 7), (3, 3), (3, 4), (3, 5)]:
        nc, z, _, _ = components(s, N)
        print(f's={s} N={N}: components={nc} zero_modes={z}', flush=True)
