# cuberun.py n k E D W out.jsonl : case D of enc80b split by isomorphism type of the graph induced on N(0)
# (nauty geng -d1 -Dk D; min degree >= 1 and max degree <= k because edge 0v lies in 1..k triangles; one labelling per
# type suffices since the encoding is symmetric under permutations of 1..D). Each cube = base CNF + units on the edges
# among 1..D, solved by kissat in a fresh process (W in parallel). Stops at the first SAT and records its graph.
import sys, subprocess, os, json, time, tempfile
from multiprocessing import Pool
n,k,E,D,W=map(int,sys.argv[1:6]); out=sys.argv[6]
GENG=os.path.expanduser('~/w/80/tools/nautysrc/pynauty-2.8.8.1/src/nauty2_8_8/geng'); KIS=os.path.expanduser('~/w/80/tools/kissat')
eid={}; c=0
for i in range(n):
    for j in range(i+1,n): c+=1; eid[(i,j)]=c
def g6edges(s):
    m=ord(s[0])-63; bits=[]
    for ch in s[1:]:
        x=ord(ch)-63; bits+=[(x>>(5-t))&1 for t in range(6)]
    E_=[]; p=0
    for j in range(1,m):
        for i in range(j):
            if bits[p]: E_.append((i,j))
            p+=1
    return m,E_
types=subprocess.run([GENG,'-q','-d1','-D%d'%k,str(D)],capture_output=True,text=True,check=True).stdout.split()
base='/tmp/cr_base_n%d_k%d_E%d_D%d.cnf'%(n,k,E,D)
subprocess.run(['python3','enc80b.py',str(n),str(k),str(E),str(D),base],check=True)
hdr,body=open(base).read().split('\n',1); _,_,nv,nc=hdr.split()
done=set()
if os.path.exists(out):
    for l in open(out):
        r=json.loads(l)
        if r['D']==D and r['k']==k and r['E']==E: done.add(r['type'])
def job(ti):
    m,ed=g6edges(types[ti]); S=set((a+1,b+1) for a,b in ed)
    units=[eid[(i,j)] if (i,j) in S else -eid[(i,j)] for i in range(1,D+1) for j in range(i+1,D+1)]
    fd,fn=tempfile.mkstemp(suffix='.cnf',dir='/tmp')
    with os.fdopen(fd,'w') as f: f.write(f'p cnf {nv} {int(nc)+len(units)}\n'+body+''.join(f'{u} 0\n' for u in units))
    t=time.time(); p=subprocess.run([KIS,'-q',fn],capture_output=True,text=True); os.unlink(fn)
    r=dict(k=k,E=E,D=D,type=ti,g6=types[ti],rc=p.returncode,sec=round(time.time()-t,2))
    if p.returncode==10:
        M=set(int(x) for l in p.stdout.splitlines() if l.startswith('v') for x in l.split()[1:] if int(x)>0)
        r['edges']=[list(q) for q,v in eid.items() if v in M]
    return r
t0=time.time(); nsat=0; cnt=0
with Pool(W) as P, open(out,'a') as f:
    for r in P.imap_unordered(job,[t for t in range(len(types)) if t not in done]):
        f.write(json.dumps(r)+'\n'); f.flush(); cnt+=1
        assert r['rc'] in (10,20), r
        if r['rc']==10: nsat+=1; P.terminate(); break
print('n=%d k=%d E=%d D=%d types=%d newly_solved=%d SAT=%d time=%.0fs'%(n,k,E,D,len(types),cnt,nsat,time.time()-t0),flush=True)
