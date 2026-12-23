"""Check Theorem 6 and Proposition 7 of proof.md against the exhaustive move graph (brute.py).

For every word: compute the label of Section 5 and assert that
  * it is constant on each component and different on different components (Theorem 6);
  * the mark status predicted by Proposition 7 equals the brute-force mark status of the component;
  * the O(N) stack cancellation gives the same survivors as repeated deletion, and W equals the number of
    arcs cancelled across the boundary (second phase of the stack method).
Writes the component and mark-free counts to counts_py.txt for formula_all.py."""
import sys
from brute import components


def reduce_naive(w, s):
    """Repeatedly delete a cyclically consecutive (u_a, d_a) among remaining sites.
    Returns (survivors as list of (site, letter) in increasing site order, arcs as list of (p_up, q_down))."""
    items = list(enumerate(w))
    arcs = []
    while True:
        n = len(items)
        hit = None
        for k in range(n):
            if n < 2:
                break
            (p1, a), (p2, b) = items[k], items[(k + 1) % n]
            if a < s and b == a + s:
                hit = k
                break
        if hit is None:
            break
        k = hit
        (p1, a), (p2, b) = items[k], items[(k + 1) % n]
        arcs.append((p1, p2))
        if k + 1 < n:
            items = items[:k] + items[k + 2:]
        else:
            items = items[1:k]
    return items, arcs


def reduce_stack(w, s):
    """O(N) method of proof.md Section 5: linear stack cancellation from site 0, then cancellation across the
    boundary while the last remaining letter is u_a and the first is d_a.  Returns (survivors, n_cross)."""
    st = []
    for p, x in enumerate(w):
        if st and st[-1][1] < s and x == st[-1][1] + s:
            st.pop()
        else:
            st.append((p, x))
    lo, hi, cross = 0, len(st) - 1, 0
    while hi > lo and st[hi][1] < s and st[lo][1] == st[hi][1] + s:
        lo += 1
        hi -= 1
        cross += 1
    return st[lo:hi + 1], cross


def label(w, s):
    N = len(w)
    R, arcs = reduce_naive(w, s)
    if not arcs:
        return ('frozen', tuple(w))
    seq = [x for _, x in R]
    l = len(seq)
    if N % 2 == 1:
        rots = [tuple(seq[i:] + seq[:i]) for i in range(l)] if l else [()]
        return ('neck', min(rots))
    if l == 0:
        return ('wrap', sum(1 for (pu, pd) in arcs if pu > pd) % 2)
    pos = [p for p, _ in R]
    k0 = next(i for i in range(l) if pos[i] % 2 == 0)
    anch = seq[k0:] + seq[:k0]
    return ('par', min(tuple(anch[i:] + anch[:i]) for i in range(0, l, 2)))


def markfree_predicted(lab, s):
    """Proposition 7: mark-free iff the reduced word (the frozen word itself if m = 0) has no cyclically
    consecutive (up, down) pair."""
    kind, data = lab
    if kind == 'wrap':
        return True
    seq = data
    l = len(seq)
    return not any(seq[i] < s and seq[(i + 1) % l] >= s for i in range(l))


def is_marked(w, s):
    N = len(w)
    return any(w[i] < s and w[(i + 1) % N] >= s and w[(i + 1) % N] - s != w[i] for i in range(N))


if __name__ == '__main__':
    ranges = {1: range(3, 13), 2: range(3, 11), 3: range(3, 8)}
    allok = True
    with open('counts_py.txt', 'w') as out:
        for s in (1, 2, 3):
            for N in ranges[s]:
                nc, z, comp, pw = components(s, N)
                L = 2 * s
                seen = {}
                ok = True
                zl = 0
                for r, mem in comp.items():
                    labs = set()
                    marked = False
                    for c in mem:
                        w = [(c // pw[i]) % L for i in range(N)]
                        labs.add(label(w, s))
                        marked |= is_marked(w, s)
                        R1, arcs = reduce_naive(w, s)
                        R2, cross = reduce_stack(w, s)
                        if R1 != R2 or (len(R1) == 0 and cross != sum(1 for (pu, pd) in arcs if pu > pd)):
                            ok = False
                    if len(labs) != 1:
                        ok = False
                        continue
                    lab = labs.pop()
                    if lab in seen:
                        ok = False
                    seen[lab] = r
                    if markfree_predicted(lab, s) != (not marked):
                        ok = False
                    zl += markfree_predicted(lab, s)
                ok &= (zl == z)
                allok &= ok
                out.write(f's={s} N={N} components={nc} zero_modes={z}\n')
                print(f's={s} N={N}: components={nc} mark-free={z}  Theorem 6, Prop. 7 and stack-method checks: '
                      f'{"OK" if ok else "FAIL"}', flush=True)
    print('ALL LABEL CHECKS OK' if allok else 'LABEL CHECK FAILURE')
    sys.exit(0 if allok else 1)
