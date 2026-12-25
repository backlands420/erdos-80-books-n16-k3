# Standard library only: checks the 64-edge witness (simple graph on 16 vertices, every edge in 1..3 triangles).
import json
W=json.load(open('witness_n16_k3.json')); n=W['n']; E=[tuple(e) for e in W['edges']]
assert len(set(map(frozenset,E)))==len(E)==64 and all(0<=u<n and 0<=v<n and u!=v for u,v in E)
A=[[0]*n for _ in range(n)]
for u,v in E: A[u][v]=A[v][u]=1
assert all(1<=sum(A[u][w] and A[v][w] for w in range(n))<=3 for u,v in E)
print('witness OK: 64 edges, every edge in 1..3 triangles, so M_3(16) >= 64')
