"""Closed forms of proof.md: zero modes D_s(N) (Section 6) and total components C_s(N) (Theorem 8).
C_s(N) is computed twice: with F_s(n) = tr T^n (integer matrix powers, gcd sums) and with the closed form
F_s(n) = mu_+^n + mu_-^n via its recurrence and the phi-sums of Theorem 8.  The script then compares the formulas
with the exhaustive counts written in the same run by label.py (counts_py.txt) and brute.c (brute_c_large.txt)."""
import re
import sys
from math import gcd


def phi(n):
    r, m, p = n, n, 2
    while p * p <= m:
        if m % p == 0:
            while m % p == 0:
                m //= p
            r -= r // p
        p += 1
    if m > 1:
        r -= r // m
    return r


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def neck(q, n):
    return sum(phi(d) * q ** (n // d) for d in divisors(n)) // n


def D(s, N):
    if N % 2:
        return 2 * s ** N + 2 * sum(neck(s, 2 * j + 1) for j in range((N - 1) // 2))
    return 2 * s ** N + 2 + 2 * sum(neck(s * s, j) for j in range(1, N // 2))


def trT(s, n):
    """tr T^n by integer matrix powers; T[x][y] = 0 iff (x, y) = (u_a, d_a)."""
    L = 2 * s
    T = [[1] * L for _ in range(L)]
    for a in range(s):
        T[a][a + s] = 0

    def mul(A, B):
        return [[sum(A[i][k] * B[k][j] for k in range(L)) for j in range(L)] for i in range(L)]
    R = [[int(i == j) for j in range(L)] for i in range(L)]
    P, e = T, n
    while e:
        if e & 1:
            R = mul(R, P)
        P = mul(P, P)
        e >>= 1
    return sum(R[i][i] for i in range(L))


def F_closed(s, n):
    """F_s(n) = mu_+^n + mu_-^n, mu = s +- sqrt(s^2 - s), via F(n) = 2s F(n-1) - s F(n-2), F(0) = 2, F(1) = 2s."""
    a, b = 2, 2 * s
    if n == 0:
        return a
    for _ in range(n - 1):
        a, b = b, 2 * s * b - s * a
    return b


def C_trace(s, N):
    tot = trT(s, N)
    if N % 2:
        for l in range(1, N - 1, 2):
            tot += sum(trT(s, gcd(k, l)) for k in range(l)) // l
    else:
        tot += 2
        for l in range(2, N - 1, 2):
            tot += sum(trT(s, gcd(k, l)) for k in range(0, l, 2)) // (l // 2)
    return tot


def C_closed(s, N):
    """Theorem 8 as printed: F_s(N) + sum_l G_N(l) + 2[N even], G via phi-sums of F_s."""
    tot = F_closed(s, N)
    if N % 2:
        for l in range(1, N - 1, 2):
            tot += sum(phi(l // d) * F_closed(s, d) for d in divisors(l)) // l
    else:
        tot += 2
        for l in range(2, N - 1, 2):
            j = l // 2
            tot += sum(phi(j // d) * F_closed(s, 2 * d) for d in divisors(j)) // j
    return tot


def C(s, N):
    return C_closed(s, N)


if __name__ == '__main__':
    ok = True
    # the two forms of Theorem 8 agree, and tr T^n equals the closed form
    for s in range(1, 8):
        for n in range(1, 25):
            ok &= trT(s, n) == F_closed(s, n)
        for N in range(3, 23):
            ok &= C_trace(s, N) == C_closed(s, N)
    print('Theorem 8: tr T^n = closed form (s<=7, n<=24) and both forms of C_s(N) agree (s<=7, N<=22):',
          'OK' if ok else 'MISMATCH')
    files = sys.argv[1:] or ['counts_py.txt', 'brute_c_large.txt']
    npairs = 0
    for fn in files:
        for line in open(fn):
            m = re.match(r's=(\d+) N=(\d+) components=(\d+) zero_modes=(\d+)', line)
            if not m:
                continue
            s, N, c, z = map(int, m.groups())
            good = (C(s, N) == c and D(s, N) == z)
            ok &= good
            npairs += 1
            print(f'{fn}: s={s} N={N}: C formula {C(s, N)} vs brute {c}; D formula {D(s, N)} vs brute {z} ->',
                  'OK' if good else 'MISMATCH')
    print(f'{npairs} (s,N) pairs compared;', 'ALL FORMULA CHECKS OK' if ok else 'MISMATCH FOUND')
    print('Problem-table values: D_2(3..8) =', [D(2, N) for N in range(3, 9)], ' D_3(3..6) =', [D(3, N) for N in range(3, 7)])
    print('Selected D_s(N), N=3..16:')
    for s in (2, 3, 4):
        print(f'  s={s}:', [D(s, N) for N in range(3, 17)])
    sys.exit(0 if ok else 1)
