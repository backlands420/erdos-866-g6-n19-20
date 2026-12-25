# Erdős #866: g_6(19) = g_6(20) = 8

For N >= 1 let g_k(N) be the least t >= 0 such that every A in {1..2N} with |A| >= N+t contains all
pairwise sums b_i+b_j of some k **distinct integers** b_1..b_k (zero and negatives allowed; the b_i need
not be in A). Problem 866 asks to estimate g_k(N). The problem stays open.

**Result (finite, computational):** g_6(19) = g_6(20) = 8.

## Prior work (most of what we computed is not new)
- J. Erlbacher, release of July 2026 (Zenodo 10.5281/zenodo.21269439) already gives g_6(n) for n = 1..18
  (2,3,4,5,5,6,7,7,7,8,...,8) and g_5(n) for n = 1..23. We recomputed g_6(1..19) and g_5(1..19)
  independently and they agree with it where it overlaps. We claim only the two new cells n = 19, 20.
- B. L. Koch (Zenodo 24543678): g_5(n)=4 for 24<=n<=36 and n>=94000. van Doorn, arXiv:2605.00040.
- Choi, Erdős, Szemerédi (1975): g_6(N) has order sqrt(N).
- F. AfwAllah, github.com/srfahd/erdos-866 (erdosproblemaday.com submission j4dhvm, verdict PARTIAL): bounds for M(N) = g_6(N) - 1 in terms of generalized Sidon sets for large N, with an exact experiment for N <= 10 only. No values at N = 19, 20.

## Evidence
- Lower bounds: explicit sets of size N+7; `src/verify.py` checks them from the definition.
- Upper bounds (no avoiding set of size N+8), three runs:
  1. `src/certify.py`: CaDiCaL, clauses added lazily for each violating 6-tuple (each clause is sound by itself);
  2. the final clause set re-solved from scratch by Glucose4 with another cardinality encoding
     (`results/certify.log`). It shares the clause list and the window constraints of run 1;
  3. a separate exhaustive branch and bound in C++, written blind by a second AI instance
     (`src/bb.cpp` for n<=19, `src/bb20.cpp` = same program for n=20; `results/bb_*.txt`).
- Window constraints used in 1-2: translating all b_i by s shifts the sums by 2s, so |A ∩ (2s, 2s+2n]|
  is at most the maximum for size n (n<N, proven first).

No DRAT certificate, no Lean, no human referee.

## Second session (independent recheck, 25 Dec 2026)
Before publication a second Claude session, with its own script (not the programs above): checked that the two sets of size N+7 lie in [1,2N] and contain the pairwise sums of no six distinct integers; checked every optimal set listed in `results/bb_*.txt` the same way (k = 5, 6); and recomputed by brute force over all subsets g_6(1..9) = 2,3,4,5,5,6,7,7,7 and g_5(1..9) = 2,3,4,4,5,5,5,5,5, equal to the table. It did not re-run the upper-bound proofs for N = 19, 20.
