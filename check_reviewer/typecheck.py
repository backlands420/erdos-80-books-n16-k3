# independent completeness check of geng -d1 -D3 D lists: sum_D!/|Aut| == labelled count (own DP), and no duplicates
import subprocess, os, sys, networkx as nx
from functools import lru_cache
from math import comb, factorial
from itertools import product
from networkx.algorithms.isomorphism import GraphMatcher
@lru_cache(None)
def f(a):
    a = list(a)
    if sum(a) == 0: return 1
    d = min(i for i in range(4) if a[i]); a[d] -= 1
    tot = 0
    for b in product(*[range(min(a[i], 3) + 1) for i in range(3)]):
        s = sum(b)
        if d + s > 3 or d + s < 1: continue
        w = comb(a[0], b[0]) * comb(a[1], b[1]) * comb(a[2], b[2])
        na = [a[0] - b[0], a[1] - b[1] + b[0], a[2] - b[2] + b[1], a[3] + b[2]]
        tot += w * f(tuple(na))
    return tot
G = os.path.expanduser('~/w/80/tools/nautysrc/pynauty-2.8.8.1/src/nauty2_8_8/geng')
for D in map(int, sys.argv[1:]):
    T = subprocess.run([G, '-q', '-d1', '-D3', str(D)], capture_output=True, text=True).stdout.split()
    S = 0; buckets = {}; dup = 0; bad = 0
    for g6 in T:
        g = nx.from_graph6_bytes(g6.encode())
        if g.number_of_nodes() != D or any(not 1 <= dd <= 3 for _, dd in g.degree()): bad += 1
        aut = sum(1 for _ in GraphMatcher(g, g).isomorphisms_iter())
        S += factorial(D) // aut
        h = nx.weisfeiler_lehman_graph_hash(g, iterations=4)
        for o in buckets.get(h, []):
            if nx.is_isomorphic(o, g): dup += 1
        buckets.setdefault(h, []).append(g)
    print(D, 'types', len(T), 'sum D!/aut', S, 'labelled DP', f((D, 0, 0, 0)), 'dups', dup, 'bad', bad, flush=True)
