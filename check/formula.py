#!/usr/bin/env python3
"""Checks for: |S_n(32;1->3)| has generating function A(z) = H(z A(z)), H(x) = 1 + x + x^2 Cat(x).

1. Lagrange formula a_n = [x^n] H^(n+1) / (n+1) against the exhaustive counts (enum.cpp), n <= 13.
2. The recurrence of the proof (A_{n,M} = sum_s d_s F_{n-s}(M-s), F_n(q) = sum_{M>q} A_{n,M}) against the same.
3. The cubic (2A - 2 - 3zA)^2 = z^2 A^2 (1 - 4zA) as power series.
4. Brute force from the definition for n <= 8, including the first-block structure (interval ending in M-1)
   and the Catalan count of vincular 13-2 avoiders.
"""
from itertools import permutations
from math import comb
EXHAUSTIVE = [1, 2, 5, 15, 51, 190, 757, 3171, 13798, 61833, 283603, 1325280, 6288283]   # n = 1..13
N = 20
cat = [comb(2*m, m)//(m+1) for m in range(N+2)]
H = [0]*(N+1); H[0] = 1; H[1] = 1
for m in range(N-1): H[m+2] += cat[m]
def mul(p, q):
    r = [0]*(N+1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                if i+j > N: break
                r[i+j] += a*b
    return r
a = [1]; P = [1]+[0]*N
for n in range(0, N):
    P = mul(P, H)
    if n >= 1: a.append(P[n]//(n+1))
assert a[1:14] == EXHAUSTIVE; print("1. Lagrange formula = exhaustive counts for n <= 13:", True)
d = [0, 1] + [cat[s-2] for s in range(2, N+1)]
F = {(0, 0): 1}; A = {}; rec = [1]
for n in range(1, 16):
    for M in range(1, n+1):
        A[n, M] = sum(d[s]*F.get((n-s, M-s), 0) for s in range(1, M+1))
    for q in range(0, n+1):
        F[n, q] = sum(A[n, M] for M in range(q+1, n+1))
    rec.append(F[n, 0])
assert rec[:16] == a[:16]; print("2. recurrence of the proof = formula for n <= 15:", True)
Az = a[:N+1] + [0]*(N+1-len(a[:N+1]))
zA = [0]+Az[:N]
lhs = [2*x for x in Az]; lhs[0] -= 2
lhs = [u-3*v for u, v in zip(lhs, zA)]; lhs = mul(lhs, lhs)
one_minus = [-4*v for v in zA]; one_minus[0] += 1
rhs = mul(mul(zA, zA), one_minus)
assert lhs[:N-1] == rhs[:N-1]; print("3. cubic equation holds through z^%d:" % (N-2), True)
def blocks(pi):
    out = []; mx = 0
    for x in pi:
        if x > mx: out.append([x]); mx = x
        else: out[-1].append(x)
    return out
def avoids(pi):
    pos = {x: i for i, x in enumerate(pi)}; hat = {}
    for b in blocks(pi):
        for i, x in enumerate(b): hat[x] = b[(i+1) % len(b)]
    n = len(pi)
    return not any(hat[x1] == x3 and pos[x3] < pos[x2]
                   for x1 in range(1, n+1) for x2 in range(x1+1, n+1) for x3 in range(x2+1, n+1))
ok = True
for n in range(1, 9):
    c = 0
    for pi in permutations(range(1, n+1)):
        if avoids(pi):
            c += 1; b = blocks(pi)[0]; s = len(b); M = b[0]
            ok &= sorted(b) == list(range(M-s+1, M+1)) and (s == 1 or b[-1] == M-1)
    ok &= (c == EXHAUSTIVE[n-1])
print("4a. brute force n <= 8 equals the counts, first block is an interval ending in M-1:", ok)
def vinc(w):   # contains 13-2: adjacent ascent a c and a later b with a < b < c
    return any(w[i] < w[j] < w[i+1] for i in range(len(w)-1) for j in range(i+2, len(w)))
print("4b. vincular 13-2 avoiders are Catalan for m <= 8:",
      all(sum(not vinc(w) for w in permutations(range(m))) == cat[m] for m in range(0, 9)))
print("a_n for n = 1..19:", a[1:20])
