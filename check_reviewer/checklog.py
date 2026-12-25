import json,subprocess,collections,os
G=os.path.expanduser('~/w/80/tools/nautysrc/pynauty-2.8.8.1/src/nauty2_8_8/geng')
L=[json.loads(l) for l in open('orig/logs/cubes_D9_D11.jsonl')]
for D in (9,10,11):
    T=subprocess.run([G,'-q','-d1','-D3',str(D)],capture_output=True,text=True).stdout.split()
    R=[r for r in L if r['D']==D]
    c=collections.Counter(r['type'] for r in R)
    ok=all(r['g6']==T[r['type']] for r in R)
    print(D,len(T),len(R),len(c),set(c.values()),set(range(len(T)))==set(c),ok,collections.Counter(r['rc'] for r in R), {(r['k'],r['E']) for r in R}, round(sum(r['sec'] for r in R)), max(r['sec'] for r in R))
