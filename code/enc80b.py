#!/usr/bin/env python3
"""Second, independently written encoding.
enc80b.py n k E D out.cnf
Graph on n vertices, every edge lies in between 1 and k triangles, at least E edges,
and (case D) vertex 0 has maximum degree exactly D with N(0) = {1,...,D}.
Every graph with >= E edges is isomorphic to one satisfying case D for D = its maximum degree,
so the cases D = ceil(2E/n) .. n-1 together cover everything.
Cardinalities: per-edge "at most k common neighbours" by a totalizer;
"at least E edges" and "deg <= D" by sequential counters (Sinz).  No lexicographic constraints.
"""
import sys, itertools
n, k, E, D, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
cnt = [0]; C = []
def v():
    cnt[0] += 1; return cnt[0]
e = [[0] * n for _ in range(n)]
for i in range(n):
    for j in range(i + 1, n):
        e[i][j] = e[j][i] = v()

# common-neighbour indicators c[i][j][w] <-> e[i][w] & e[j][w]
cn = {}
for i in range(n):
    for j in range(i + 1, n):
        for w in range(n):
            if w in (i, j): continue
            z = v(); cn[(i, j, w)] = z
            C.append([-z, e[i][w]]); C.append([-z, e[j][w]]); C.append([z, -e[i][w], -e[j][w]])

def tot_upper(lits, kmax):
    """unary counter outputs o[t] with (at least t+1 lits true) -> o[t]; returns o (length <= kmax+1)."""
    if len(lits) == 1: return [lits[0]]
    m = len(lits) // 2
    a = tot_upper(lits[:m], kmax); b = tot_upper(lits[m:], kmax)
    L = min(len(a) + len(b), kmax + 1)
    o = [v() for _ in range(L)]
    for i in range(len(a) + 1):
        for j in range(len(b) + 1):
            s = i + j
            if s == 0: continue
            s = min(s, L)
            cl = [o[s - 1]]
            if i: cl.append(-a[i - 1])
            if j: cl.append(-b[j - 1])
            C.append(cl)
    return o

def atmost_if(guard, lits, m):
    """guard -> (at most m of lits true)"""
    o = tot_upper(lits, m)
    if len(o) > m: C.append([-guard, -o[m]])

for i in range(n):
    for j in range(i + 1, n):
        ws = [cn[(i, j, w)] for w in range(n) if w not in (i, j)]
        C.append([-e[i][j]] + ws)
        atmost_if(e[i][j], ws, k)   # only edges are limited to k triangles

def seq_atmost(lits, m):
    # Sinz sequential counter, written afresh
    nl = len(lits)
    if m >= nl: return
    if m == 0:
        for l in lits: C.append([-l])
        return
    R = [[v() for _ in range(m)] for _ in range(nl)]
    for i in range(nl):
        C.append([-lits[i], R[i][0]])
        if i > 0:
            for j in range(m):
                C.append([-R[i - 1][j], R[i][j]])
            for j in range(1, m):
                C.append([-lits[i], -R[i - 1][j - 1], R[i][j]])
            C.append([-lits[i], -R[i - 1][m - 1]])

alle = [e[i][j] for i in range(n) for j in range(i + 1, n)]
# at least E true  <=>  at most (N - E) false
seq_atmost([-l for l in alle], len(alle) - E)

# case D
for j in range(1, n):
    C.append([e[0][j]] if j <= D else [-e[0][j]])
for i in range(1, n):
    seq_atmost([e[i][j] for j in range(n) if j != i], D)

with open(out, "w") as f:
    f.write("p cnf %d %d\n" % (cnt[0], len(C)))
    for cl in C: f.write(" ".join(map(str, cl)) + " 0\n")
