#!/usr/bin/env python3
"""Independent reviewer encoding (written from scratch).
myenc.py n k E D out.cnf [cube_g6] [--nolex] [--free]
Graph on vertices 0..n-1, >= E edges, every edge in >= 1 triangle and NO edge in >= k+1 triangles,
the latter as a forbidden-subgraph encoding: for every pair ij and every (k+1)-set W of other vertices,
clause NOT(x_ij & x_iw & x_jw for all w in W)  (no aux vars; forbids the book B_{k+1}).
Case D: deg(0) = D, N(0) = {1..D}, every vertex degree <= D.
Symmetry breaking (sound): the non-neighbours D+1..n-1 of 0 can be permuted freely without changing
anything about 0 or N(0); we require their adjacency rows restricted to columns 1..D to be lex non-increasing.
Optional cube: g6 string of a graph on D vertices fixed as the induced graph on {1..D} (vertex i of g6 -> i+1).
--free: no case D at all (plain search, for small-n control runs).
"""
import sys, itertools
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

args = [a for a in sys.argv[1:] if not a.startswith('--')]
flags = [a for a in sys.argv[1:] if a.startswith('--')]
n, k, E, D = map(int, args[:4]); out = args[4]
cube = args[5] if len(args) > 5 else None
pool = IDPool()
X = {}
for i in range(n):
    for j in range(i + 1, n):
        X[(i, j)] = X[(j, i)] = pool.id(('x', i, j))
cls = []
# lower bound: x_ij -> OR_w c_ijw ; c_ijw -> x_iw, x_jw
for i in range(n):
    for j in range(i + 1, n):
        cs = []
        for w in range(n):
            if w in (i, j): continue
            c = pool.id(('c', i, j, w)); cs.append(c)
            cls.append([-c, X[(i, w)]]); cls.append([-c, X[(j, w)]])
        cls.append([-X[(i, j)]] + cs)
# upper bound: no book B_{k+1}
for i in range(n):
    for j in range(i + 1, n):
        others = [w for w in range(n) if w not in (i, j)]
        for W in itertools.combinations(others, k + 1):
            cl = [-X[(i, j)]]
            for w in W: cl += [-X[(i, w)], -X[(j, w)]]
            cls.append(cl)
allx = [X[(i, j)] for i in range(n) for j in range(i + 1, n)]
enc = CardEnc.atleast(lits=allx, bound=E, vpool=pool, encoding=EncType.kmtotalizer)
cls += enc.clauses
if '--free' not in flags:
    for j in range(1, n):
        cls.append([X[(0, j)]] if j <= D else [-X[(0, j)]])
    for i in range(1, n):
        if D < n - 1:
            enc = CardEnc.atmost(lits=[X[(i, j)] for j in range(n) if j != i], bound=D, vpool=pool,
                                 encoding=EncType.seqcounter)
            cls += enc.clauses
    if '--nolex' not in flags:
        rows = list(range(D + 1, n))
        for a, b in zip(rows, rows[1:]):
            prev = None  # None == true
            for j in range(1, D + 1):
                xa, xb = X[(a, j)], X[(b, j)]
                g = [] if prev is None else [-prev]
                cls.append(g + [xa, -xb])            # prefix equal -> x_a,j >= x_b,j
                if j < D:
                    e = pool.id(('lex', a, b, j))
                    cls.append(g + [-xa, -xb, e])    # prefix equal and equal here -> e
                    cls.append(g + [xa, xb, e])
                    prev = e
    if cube:
        m = ord(cube[0]) - 63; assert m == D
        bits = []
        for ch in cube[1:]:
            x = ord(ch) - 63; bits += [(x >> (5 - t)) & 1 for t in range(6)]
        p = 0; S = set()
        for j in range(1, m):
            for i in range(j):
                if bits[p]: S.add((i + 1, j + 1))
                p += 1
        for i in range(1, D + 1):
            for j in range(i + 1, D + 1):
                cls.append([X[(i, j)]] if (i, j) in S else [-X[(i, j)]])
with open(out, 'w') as f:
    f.write('p cnf %d %d\n' % (pool.top, len(cls)))
    f.write(''.join(' '.join(map(str, c)) + ' 0\n' for c in cls))
# map file for decoding
import json
json.dump({'%d,%d' % (i, j): X[(i, j)] for i in range(n) for j in range(i + 1, n)}, open(out + '.map', 'w'))
