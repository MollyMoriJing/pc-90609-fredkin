"""Referee checks for PC-90609 (independent of code/).  Letters are pairs (t, a): t in 'ud', a in 0..s-1.
Sections:
  A  BFS brute force of the move graph (different method from rb.c: explicit BFS over tuples)
  B  formulas of proof.md (Neck, D, F via closed form and recurrence, G, C) and trace check of T^n
  C  Lemma 1: random cancellation orders give the same survivors and arcs; stack method agrees
  D  Lemma 3 (arc bookkeeping under hops/recolors) and the exact W-changes claimed in the proof of (I3)
  E  Proposition 5 (iv),(v): the explicit hop sequences; (i)-(iii): the constructive normal form
"""
import itertools, random, sys
from math import gcd
from collections import deque
import sympy as sp

def U(a): return ('u', a)
def Dn(a): return ('d', a)
def isup(x): return x[0] == 'u'

def letters(s): return [U(a) for a in range(s)] + [Dn(a) for a in range(s)]

def is_peak(x, y): return x[0] == 'u' and y[0] == 'd' and x[1] == y[1]
def is_mark(x, y): return x[0] == 'u' and y[0] == 'd' and x[1] != y[1]

def moves(w, s):
    """All neighbours of word w (tuple) in the move graph, as (kind, i, w')."""
    N = len(w); out = []
    for i in range(N):
        j, k = (i+1) % N, (i+2) % N
        if is_peak(w[i], w[j]):
            for b in range(s):
                if b != w[i][1]:
                    v = list(w); v[i] = U(b); v[j] = Dn(b); out.append(('rec', i, tuple(v)))
            v = list(w); v[i], v[j], v[k] = w[k], w[i], w[j]; out.append(('hopR', i, tuple(v)))
        if is_peak(w[j], w[k]):
            v = list(w); v[i], v[j], v[k] = w[j], w[k], w[i]; out.append(('hopL', i, tuple(v)))
    return out

def marked(w):
    N = len(w); return any(is_mark(w[i], w[(i+1) % N]) for i in range(N))

def bfs_components(s, N):
    seen = {}; comps = []
    for w in itertools.product(letters(s), repeat=N):
        if w in seen: continue
        cid = len(comps); seen[w] = cid; q = deque([w]); mem = [w]
        while q:
            x = q.popleft()
            for _, _, y in moves(x, s):
                if y not in seen:
                    seen[y] = cid; q.append(y); mem.append(y)
        comps.append(mem)
    return comps

# ---------------- B: formulas ----------------
def phi(n): return sum(1 for k in range(1, n+1) if gcd(k, n) == 1)
def divisors(n): return [d for d in range(1, n+1) if n % d == 0]
def neck(q, n):
    t = sum(phi(d) * q**(n//d) for d in divisors(n)); assert t % n == 0; return t // n

def D_formula(s, N):
    if N % 2: return 2*s**N + 2*sum(neck(s, 2*j+1) for j in range(0, (N-3)//2 + 1))
    return 2*s**N + 2 + 2*sum(neck(s*s, j) for j in range(1, N//2))

_Fcache = {}
def F(s, n):
    """F_s(n) = lambda_+^n + lambda_-^n via the recurrence x^2 = 2s x - s (F(0)=2, F(1)=2s)."""
    if (s, n) in _Fcache: return _Fcache[(s, n)]
    a, b = 2, 2*s
    for _ in range(n): a, b = b, 2*s*b - s*a
    _Fcache[(s, n)] = a; return a

def F_closed_sympy(s, n):
    r = sp.sqrt(s*s - s); return sp.simplify(sp.expand((s + r)**n + (s - r)**n))

def trT(s, n):
    L = 2*s; idx = {x: i for i, x in enumerate(letters(s))}
    T = [[0 if is_peak(x, y) else 1 for y in letters(s)] for x in letters(s)]
    R = [[int(i == j) for j in range(L)] for i in range(L)]
    for _ in range(n): R = [[sum(R[i][k]*T[k][j] for k in range(L)) for j in range(L)] for i in range(L)]
    return sum(R[i][i] for i in range(L))

def G(s, N, l):
    if N % 2:
        t = sum(phi(l//d) * F(s, d) for d in divisors(l)); assert t % l == 0; return t // l
    j = l // 2; t = sum(phi(j//d) * F(s, 2*d) for d in divisors(j)); assert t % j == 0; return t // j

def C_formula(s, N):
    return F(s, N) + sum(G(s, N, l) for l in range(1, N-1) if l % 2 == N % 2) + (2 if N % 2 == 0 else 0)

# ---------------- C: cancellation ----------------
def cancel_random(w, rng):
    N = len(w); rem = list(range(N)); arcs = []
    while True:
        n = len(rem); av = []
        if n >= 2:
            for k in range(n):
                p, q = rem[k], rem[(k+1) % n]
                if p != q and is_peak(w[p], w[q]): av.append((p, q))
        if not av: break
        p, q = rng.choice(av); arcs.append((p, q)); rem = [r for r in rem if r not in (p, q)]
    return tuple(rem), frozenset(arcs)

def cancel_stack(w):
    N = len(w); st = []; arcs = []
    for i in range(N):
        if st and is_peak(w[st[-1]], w[i]): arcs.append((st.pop(), i))
        else: st.append(i)
    lo, hi = 0, len(st) - 1; W = 0
    while hi - lo >= 1 and is_peak(w[st[hi]], w[st[lo]]):
        arcs.append((st[hi], st[lo])); hi -= 1; lo += 1; W += 1
    return tuple(st[lo:hi+1]), frozenset(arcs), W

def Wcount(arcs): return sum(1 for p, q in arcs if p > q)

def label(w):
    """proof.md Section 5 label, implemented from the text."""
    N = len(w); S, M, _ = cancel_stack(w); l = len(S); m = len(M)
    if m == 0: return ('frozen', w)
    sig = [w[p] for p in S]
    if N % 2: return ('odd', min(tuple(sig[r:] + sig[:r]) for r in range(l)))
    if l == 0: return ('bal', Wcount(M) % 2)
    k0 = next(k for k in range(l) if S[k] % 2 == 0)
    return ('even', min(tuple(sig[r:] + sig[:r]) for r in range(k0 % 2, l, 2)))

def block(c, t, N):
    l = len(c); m = (N - l) // 2; w = [None]*N
    for j in range(l): w[(t + j) % N] = c[j]
    for k in range(m): w[(t + l + 2*k) % N] = U(0); w[(t + l + 2*k + 1) % N] = Dn(0)
    return tuple(w)

def hop_right(w, i):
    """(u_a d_a x) at (i,i+1,i+2) -> (x u_a d_a); asserts validity."""
    N = len(w); j, k = (i+1) % N, (i+2) % N
    assert is_peak(w[i], w[j]), ('no peak to hop', w, i)
    v = list(w); v[i], v[j], v[k] = w[k], w[i], w[j]; return tuple(v)

def hop_left(w, i):
    """(x u_a d_a) at (i,i+1,i+2) -> (u_a d_a x)."""
    N = len(w); j, k = (i+1) % N, (i+2) % N
    assert is_peak(w[j], w[k]), ('no peak to hop', w, i)
    v = list(w); v[i], v[j], v[k] = w[j], w[k], w[i]; return tuple(v)

def is_neighbor(w, v, s): return any(y == v for _, _, y in moves(w, s))

def main():
    rng = random.Random(12345)
    out = []
    def say(*a):
        line = ' '.join(str(x) for x in a); print(line, flush=True); out.append(line)

    # ---- A + label check via BFS components (small cases) ----
    say('== A: BFS brute force (independent of rb.c) and label check')
    for s, N in [(1,3),(1,4),(1,5),(1,6),(1,7),(1,8),(2,3),(2,4),(2,5),(2,6),(2,7),(2,8),(3,3),(3,4),(3,5),(3,6),(4,3),(4,4),(4,5),(5,3),(5,4)]:
        comps = bfs_components(s, N)
        free = sum(1 for c in comps if not any(marked(w) for w in c))
        labs = []; const_ok = True
        for c in comps:
            ls = {label(w) for w in c}
            if len(ls) != 1: const_ok = False
            labs.append(next(iter(ls)))
        dist_ok = len(set(labs)) == len(comps)
        say(f's={s} N={N}: components={len(comps)} markfree={free}  C_formula={C_formula(s,N)} D_formula={D_formula(s,N)}  '
            f'label_const={const_ok} label_distinct={dist_ok}')

    # ---- B: closed form of F vs trace of T^n ----
    say('== B: F_s(n) recurrence vs sympy closed form vs tr T^n')
    okB = True
    for s in range(1, 7):
        for n in range(1, 21):
            f = F(s, n)
            if n <= 12 and s <= 4 and sp.Integer(f) != F_closed_sympy(s, n): okB = False; say('closed form mismatch', s, n)
            if n <= 14 and f != trT(s, n): okB = False; say('trace mismatch', s, n, f, trT(s, n))
    say('F checks ok' if okB else 'F CHECK FAILED')

    # ---- C: Lemma 1 ----
    say('== C: Lemma 1 random orders + stack method')
    okC = True; ntest = 0
    for _ in range(4000):
        s = rng.randint(1, 3); N = rng.randint(3, 16)
        w = tuple(rng.choice(letters(s)) for _ in range(N))
        # bias towards cancellable words: sometimes build from random Dyck-like insertions
        if rng.random() < 0.6:
            base = [rng.choice(letters(s)) for _ in range(rng.randint(0, 3))]
            while len(base) < N - 1:
                a = rng.randrange(s); pos = rng.randint(0, len(base)); base[pos:pos] = [U(a), Dn(a)]
            base = base[:N] + [rng.choice(letters(s)) for _ in range(N - len(base))]
            r = rng.randrange(N); w = tuple(base[r:] + base[:r])
        S0, M0, W0 = cancel_stack(w)
        for _ in range(6):
            S1, M1 = cancel_random(w, rng)
            ntest += 1
            if S1 != S0 or M1 != M0: okC = False; say('Lemma1 FAIL', w, S0, M0, S1, M1)
        if W0 != Wcount(M0): okC = False; say('stack W != #arcs p>q', w)
    say(f'Lemma 1: {ntest} random-order runs, ' + ('all agree' if okC else 'FAIL'))

    # ---- D: Lemma 3 bookkeeping and the (I3) case analysis ----
    say('== D: Lemma 3 and the (I3) W-change claims, exhaustive small cases')
    okD = True; cnt = 0; cases = {}
    for s, N in [(1,4),(1,6),(1,8),(2,4),(2,5),(2,6),(2,7),(3,4),(3,6),(2,8)]:
        for w in itertools.product(letters(s), repeat=N):
            S, M, _ = cancel_stack(w)
            for kind, i, v in moves(w, s):
                Sv, Mv, _ = cancel_stack(v); cnt += 1
                j, k = (i+1) % N, (i+2) % N
                if kind == 'rec':
                    if Sv != S or Mv != M: okD = False; say('recolor changed arcs', w, v)
                    continue
                if kind == 'hopR':   # peak (i,j) -> (j,k), x from k to i
                    old_peak, new_peak, xfrom, xto = (i, j), (j, k), k, i
                else:                # peak (j,k) -> (i,j), x from i to k
                    old_peak, new_peak, xfrom, xto = (j, k), (i, j), i, k
                if old_peak not in M or new_peak not in Mv: okD = False; say('peak arc missing', w, v)
                pred = set(M) - {old_peak}; pred.add(new_peak)
                xs = [a for a in M if xfrom in a]
                if xs:
                    (p, q), = xs; pred.discard((p, q)); pred.add((xto, q) if p == xfrom else (p, xto))
                    predS = S
                else:
                    predS = tuple(sorted((xto if r == xfrom else r) for r in S))
                if set(Mv) != pred: okD = False; say('Lemma3 arcs FAIL', w, v, sorted(M), sorted(Mv))
                if tuple(sorted(Sv)) != predS: okD = False; say('Lemma3 survivors FAIL', w, v)
                if [w[p] for p in S] and sorted([w[p] for p in S]) != sorted([v[p] for p in Sv]): okD = False
                # (I3) exact claims for l = 0, hopR direction
                if len(S) == 0 and kind == 'hopR':
                    dW = Wcount(Mv) - Wcount(M); xup = isup(w[k])
                    if N - 1 == i: pred_dW = 0 if xup else -2      # beta = b1 = (i|i+1)
                    elif N - 1 == j: pred_dW = 2 if xup else 0     # beta = b2 = (i+1|i+2)
                    else: pred_dW = 0
                    cases[(N-1 == i, N-1 == j, xup, dW)] = cases.get((N-1 == i, N-1 == j, xup, dW), 0) + 1
                    if dW != pred_dW: okD = False; say('I3 case FAIL', w, v, dW, pred_dW)
    say(f'Lemma 3 / I3: {cnt} (word, move) pairs, ' + ('all as claimed' if okD else 'FAIL'))
    say('  (beta=b1, beta=b2, x up, dW) -> count:', dict(sorted(cases.items())))

    # ---- E: Proposition 5 ----
    say('== E: Proposition 5 explicit hop sequences and constructive normal form')
    okE = True; ne = 0
    for N in range(3, 13):
        for s in (1, 2, 3):
            for l in range(N % 2, N - 1, 2):
                m = (N - l) // 2
                if m < 1: continue
                # all reduced c of length l (cap the number for speed)
                allc = [c for c in itertools.product(letters(s), repeat=l)
                        if all(not is_peak(c[r], c[(r+1) % l]) for r in range(l))] if l >= 1 else [()]
                if len(allc) > 200: allc = rng.sample(allc, 200)
                for c in allc:
                    for t in range(N):
                        B = block(c, t, N)
                        # (iv): the peak on (t-2,t-1) hops over c_1..c_l in turn
                        w = B
                        if l >= 1:
                            for jj in range(l):
                                w = hop_right(w, (t - 2 + jj) % N)
                        if w != block(c, (t - 2) % N, N): okE = False; say('(iv) FAIL', c, t, N)
                        # (v): the m peaks hop over c_1 one after another, starting with the one on (t-2,t-1)
                        if l >= 1:
                            w = B
                            for h in range(m):
                                w = hop_right(w, (t - 2 - 2*h) % N)
                            rc = tuple(c[1:]) + (c[0],)
                            if w != block(rc, (t + 1) % N, N): okE = False; say('(v) FAIL', c, t, N)
                        ne += 1
    say(f'Prop 5 (iv),(v): {ne} (c,t,N) cases, ' + ('hop sequences valid and land on the claimed block words' if okE else 'FAIL'))

    # constructive (i)-(iii) on random words
    okN = True; nn = 0
    for _ in range(3000):
        s = rng.randint(1, 3); N = rng.randint(3, 14)
        w = tuple(rng.choice(letters(s)) for _ in range(N))
        if rng.random() < 0.7:
            base = [rng.choice(letters(s)) for _ in range(rng.randint(0, 4))]
            while len(base) < N - 1:
                a = rng.randrange(s); pos = rng.randint(0, len(base)); base[pos:pos] = [U(a), Dn(a)]
            base = base[:N] + [rng.choice(letters(s)) for _ in range(N - len(base))]
            r = rng.randrange(N); w = tuple(base[r:] + base[:r])
        S, M, _ = cancel_stack(w)
        if len(M) == 0: continue
        nn += 1; cur = w; lam = lambda MM: sum((q - p) % N for p, q in MM)
        # (i) free all arcs
        while True:
            S1, M1, _ = cancel_stack(cur)
            long = [(p, q) for p, q in M1 if (q - p) % N > 1]
            if not long: break
            def inside(a, b):  # arc a strictly inside arc b
                (p, q), (P, Q) = a, b
                return a != b and 0 < (p - P) % N < (Q - P) % N and 0 < (q - P) % N < (Q - P) % N
            mins = [a for a in long if not any(inside(b, a) for b in long)]
            p, q = mins[0]
            # interior must be a run of peaks
            for r in range((p + 1) % N, (p + 1) % N + ((q - p) % N - 1), 2):
                if not is_peak(cur[r % N], cur[(r + 1) % N]): okN = False; say('(i) interior not peaks', cur, p, q)
            nxt = hop_right(cur, (q - 2) % N)
            S2, M2, _ = cancel_stack(nxt)
            if lam(M2) != lam(M1) - 2 or ((p, (q - 2) % N) not in M2): okN = False; say('(i) Lambda/arc FAIL', cur)
            if S2 != S1: okN = False; say('(i) survivors moved', cur)
            cur = nxt
        # (ii) recolor peaks to colour 0
        S1, M1, _ = cancel_stack(cur)
        for p, q in M1:
            if cur[p] != U(0):
                v = list(cur); v[p] = U(0); v[q] = Dn(0); v = tuple(v)
                assert is_neighbor(cur, v, s); cur = v
        # (iii) collect peaks into the gap before tracked survivor 0 (gap l-1), moving peaks left across survivors
        S1, M1, _ = cancel_stack(cur); l = len(S1)
        pos = list(S1)   # cyclic order of survivors, tracked by identity
        guard = 0
        while l >= 2:
            moved = False
            for k in range(l - 1):
                a, b = pos[k], pos[k + 1]
                if (b - a) % N > 1:
                    # gap k nonempty: its first peak is on (a+1, a+2); hop it left over the survivor at a
                    cur = hop_left(cur, a % N); pos[k] = (a + 2) % N; moved = True; break
            if not moved: break
            guard += 1
            if guard > 10 * N * N: okN = False; say('(iii) did not terminate', w); break
        S1, M1, _ = cancel_stack(cur); l = len(S1)
        # final word must be B(c,t) for c = sigma read from some survivor
        sig = [w[p] for p in S]
        found = False
        for t in range(N):
            for r in range(max(l, 1)):
                c = tuple(sig[r:] + sig[:r]) if l else ()
                if block(c, t, N) == cur: found = True; break
            if found: break
        if not found: okN = False; say('normal form not a block word', w, cur)
        if label(cur) != label(w): okN = False; say('label changed along normal form', w)
    say(f'Prop 5 (i)-(iii): {nn} random words reduced to a block word by valid moves: ' + ('ok' if okN else 'FAIL'))

    # Prop 7 corner: l = 2 and N even/odd, (u_a, d_b) reduced word -> adjacent in some block word
    say('== formulas: D and C for a grid (used later vs rb.c)')
    for s in range(1, 11):
        say(f's={s}: D=' + str([D_formula(s, N) for N in range(3, 17)]))
    for s in (2, 3):
        say(f's={s}: C=' + str([C_formula(s, N) for N in range(3, 17)]))

if __name__ == '__main__':
    main()
