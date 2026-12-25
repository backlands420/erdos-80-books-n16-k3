import json,itertools,sys
w=json.load(open(sys.argv[1])); E=[tuple(sorted(e)) for e in w['edges']]
assert len(E)==len(set(E)) and all(a!=b and 0<=a<16 and 0<=b<16 for a,b in E)
A={i:set() for i in range(16)}
for a,b in E: A[a].add(b);A[b].add(a)
t=[len(A[a]&A[b]) for a,b in E]
print(len(E), min(t), max(t), sorted(len(A[i]) for i in range(16)))
