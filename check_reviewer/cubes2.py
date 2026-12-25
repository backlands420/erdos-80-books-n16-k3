#!/usr/bin/env python3
# cubes2.py D W out.jsonl : like cubes.py but encodes base (myenc.py, no cube) once and appends cube unit clauses
import sys, subprocess, os, json, time, tempfile
from multiprocessing import Pool
D, W = int(sys.argv[1]), int(sys.argv[2]); out = sys.argv[3]
G = os.path.expanduser('~/w/80/tools/nautysrc/pynauty-2.8.8.1/src/nauty2_8_8/geng')
T = subprocess.run([G, '-q', '-d1', '-D3', str(D)], capture_output=True, text=True, check=True).stdout.split()
base = '/tmp/rev80k3/cnf/base_E65_D%d.cnf' % D
subprocess.run(['python3', '/tmp/rev80k3/myenc.py', '16', '3', '65', str(D), base], check=True)
M = json.load(open(base + '.map'))
hdr, body = open(base).read().split('\n', 1); _, _, nv, nc = hdr.split()
def units(g6):
    m = ord(g6[0]) - 63; assert m == D
    bits = []
    for ch in g6[1:]:
        x = ord(ch) - 63; bits += [(x >> (5 - t)) & 1 for t in range(6)]
    p = 0; S = set()
    for j in range(1, m):
        for i in range(j):
            if bits[p]: S.add((i + 1, j + 1))
            p += 1
    return [M['%d,%d' % (i, j)] * (1 if (i, j) in S else -1) for i in range(1, D + 1) for j in range(i + 1, D + 1)]
done = set()
if os.path.exists(out):
    for l in open(out):
        r = json.loads(l)
        if r['rc'] == 20: done.add(r['g6'])
def job(i):
    g = T[i]; u = units(g)
    fd, fn = tempfile.mkstemp(suffix='.cnf', dir='/tmp/rev80k3/cnf')
    with os.fdopen(fd, 'w') as f: f.write('p cnf %s %d\n' % (nv, int(nc) + len(u)) + body + ''.join('%d 0\n' % x for x in u))
    s = time.time()
    p = subprocess.run([os.path.expanduser('~/w/80/tools/kissat'), '-q', fn], capture_output=True, text=True)
    r = dict(D=D, i=i, g6=g, rc=p.returncode, sec=round(time.time() - s, 2))
    if p.returncode == 10: open(fn + '.sol', 'w').write(p.stdout)
    os.unlink(fn)
    return r
todo = [i for i in range(len(T)) if T[i] not in done]
with Pool(W) as P, open(out, 'a') as fo:
    for r in P.imap_unordered(job, todo):
        fo.write(json.dumps(r) + '\n'); fo.flush()
print('D', D, 'types', len(T), 'run', len(todo))
