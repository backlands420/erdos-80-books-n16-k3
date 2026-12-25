# Erdős #80 / #600: M_3(16) = 64, i.e. e(16,4) = 65

Partial, computer-assisted result. The asymptotic questions of #80 and #600 are untouched.

M_k(n) = maximum number of edges of a simple graph on n vertices in which every edge lies in at least one and at most k
triangles (notation of the erdosproblemaday.com working report on #80); for #600, e(n,r) = M_{r−1}(n) + 1.

**Result.** **M_3(16) = 64**, so **e(16,4) = 65**. This extends the k = 3 column (r = 4) from n = 15 (our verified
submissions wve4re on #80 and vk7buw on #600: M_3(14) = 52, M_3(15) = 60) to n = 16. Companion of our M_2(16) = 57
(repository erdos-80-books-n16-k2). As far as we found (erdosproblemaday.com #80 and #600 submissions, Alp Albayrak's
tables in alpalbayrak91-boop/erdos-kucuk-degerler, checked 25 Dec 2026), the value was not published.

## Lower bound
`witness_n16_k3.json`: a graph with 64 edges (degrees 7–9), every edge in 1, 2 or 3 triangles; `python3 check_witness.py`.

## Upper bound: no 16-vertex graph with 65 edges has every edge in 1..3 triangles

Case split: vertex 0 has maximum degree D and N(0) = {1, …, D}; the average degree is 130/16 > 8, so D = 9…15. For
v ∈ N(0) the number of triangles on edge 0v equals the degree of v inside N(0), so the graph induced on N(0) has all
degrees in 1..3. The encodings are symmetric under permutations of {1, …, D}, so for D = 9, 10, 11 one labelled
representative per isomorphism type suffices (nauty `geng -d1 -D3 D`: 741, 2382 and 7399 types).

1. **Our runs** (`code/enc80b.py`, kissat 4.0.5): D = 12…15 UNSAT directly (`logs/plainD12_15.txt`, at most 59 s);
   D = 9, 10, 11: every type UNSAT (`code/cuberun.py`, `logs/cubes_D9_D11.jsonl`; about 40 minutes on 4 cores in all).
2. **Blind reviewer's own encoding** (separate Claude instance, written from scratch: `check_reviewer/myenc.py`, "at most 3
   triangles" as a forbidden configuration, pysat cardinalities, sorted rows of the non-neighbours of vertex 0):
   D = 12…15 UNSAT directly with **DRAT proofs verified by drat-trim**; D = 9, 10, 11: all 741 + 2382 + 7399 cubes UNSAT
   (`check_reviewer/cubes9.jsonl`, `cubes10.jsonl`, `cubes11.jsonl`), with DRAT checks on a few of the hardest
   (`check_reviewer/drat.log`). It independently validated the geng type lists: for each D, Σ D!/|Aut| over the list equals
   its own count of labelled graphs with all degrees in 1..3 (`check_reviewer/typecheck.py`).
   Controls: its encoding reproduces brute-force M_3(n) = 3, 6, 10, 12, 16, 21, 27 for n = 3…9 and finds a 64-edge graph.

**Blind reviewer verdict: CORRECT** (witness; D range; N(0) lemma; symmetry argument; cube logs cover every type once;
enc80b read and judged correct; own independent upper bound for every case).

**Trust boundary:** two independent encodings agree on every case; DRAT certificates for D = 12…15 and a few cubes only.

Tools: Claude Opus wrote and ran the programs. No human check is claimed.

## Second session (independent recheck, 25 Dec 2026)
Before publication a second Claude session, with its own script (networkx, not the programs above): re-verified the 64-edge witness; checked that every line of our cube log and of the reviewer's three cube logs is UNSAT; that for D = 9, 10, 11 both runs cover exactly the same 741, 2382 and 7399 graphs; that each of these graphs has D vertices and all degrees in 1..3 and that no two are isomorphic; and computed the labelled totals Σ D!/|Aut| = 116,797,432, 3,912,076,929 and 150,190,759,240. It did not count the labelled graphs independently and did not re-run the solvers. On 25 Dec 2026 no #80 or #600 submission on erdosproblemaday.com gave n = 16 for k = 3.
