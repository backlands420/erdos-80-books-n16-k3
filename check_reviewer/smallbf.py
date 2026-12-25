# brute force M_3(n) over all non-isomorphic graphs (geng) for small n
import subprocess, os, sys, networkx as nx
G = os.path.expanduser('~/w/80/tools/nautysrc/pynauty-2.8.8.1/src/nauty2_8_8/geng')
for n in map(int, sys.argv[1:]):
    best = 0
    p = subprocess.Popen([G, '-q', str(n)], stdout=subprocess.PIPE, text=True)
    for l in p.stdout:
        g = nx.from_graph6_bytes(l.strip().encode())
        m = g.number_of_edges()
        if m <= best: continue
        A = {v: set(g[v]) for v in g}
        if all(1 <= len(A[a] & A[b]) <= 3 for a, b in g.edges()): best = m
    print('n', n, 'M3 brute', best, flush=True)
