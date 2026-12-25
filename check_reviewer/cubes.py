#!/usr/bin/env python3
# cubes.py D W out.jsonl [solver] [idx_list_file] : E=65,n=16,k=3; cube per geng type (-d1 -D3 D)
import sys, subprocess, os, json, time
from multiprocessing import Pool
D, W = int(sys.argv[1]), int(sys.argv[2]); out = sys.argv[3]
solver = sys.argv[4] if len(sys.argv) > 4 else 'kissat'
G = os.path.expanduser('~/w/80/tools/nautysrc/pynauty-2.8.8.1/src/nauty2_8_8/geng')
T = subprocess.run([G, '-q', '-d1', '-D3', str(D)], capture_output=True, text=True, check=True).stdout.split()
idx = list(range(len(T)))
if len(sys.argv) > 5: idx = [int(x) for x in open(sys.argv[5]).read().split()]
done = set()
if os.path.exists(out):
    for l in open(out):
        r = json.loads(l)
        if r['rc'] == 20: done.add(r['g6'])
def job(i):
    g = T[i]; f = '/tmp/rev80k3/cnf/cube_D%d_%d.cnf' % (D, i)
    subprocess.run(['python3', '/tmp/rev80k3/myenc.py', '16', '3', '65', str(D), f, g], check=True)
    s = time.time()
    if solver == 'kissat':
        p = subprocess.run([os.path.expanduser('~/w/80/tools/kissat'), '-q', f], capture_output=True, text=True)
    else:
        p = subprocess.run([os.path.expanduser('~/w/80/tools/cadical'), '-q', f], capture_output=True, text=True)
    r = dict(D=D, i=i, g6=g, rc=p.returncode, sec=round(time.time() - s, 2), solver=solver)
    if p.returncode == 10: open(f + '.sol', 'w').write(p.stdout)
    else: os.unlink(f); os.unlink(f + '.map')
    return r
todo = [i for i in idx if T[i] not in done]
with Pool(W) as P, open(out, 'a') as fo:
    for r in P.imap_unordered(job, todo):
        fo.write(json.dumps(r) + '\n'); fo.flush()
print('D', D, 'types', len(T), 'run', len(todo))
