Curated by Paata Ivanisvili

# AUDIT — target `p-harmonic-relaxation-2` (problem N218; 21–22 December 2026, Pacific time)

Asynchronous ℓ^p-relaxation on graphs with boundary values: the conjecture of Amir, Nazarov and Peres (after Question 6.2 of arXiv:2508.19411) and the worst-case order of the approximation time for every 1 < p < ∞.

## Files
| file | md5 | content |
|---|---|---|
| `constructor_A.md` | d121718257e50b627bca130cbde1756e (with the errata; the audited version was 004eafcdafd86902dcff04953c4d1043) | Theorems 1–6 with proofs |
| `constructor_A2.md` | 71ae8a512cd76dc30a86b489b926ca4d | Theorems 7, 8 (lower bounds for every order of the updates) |
| `audit_hostile_A.md` | c8dcc6d980719e44c036487e2cc613ed | hostile audit of both files |
| `blind_reconstruction_A.md` | db0f280999e414471d73367a56ee0d54 | Theorems 1–6, level 1 |
| `blind_reconstruction_A2.md` | 0f8a28f6583881cdf8ffced14ceec7d7 | Theorems 7, 8, level 1 |
| `code_audit_A/`, `code_blind_A/` | – | numerical evidence, not used in any proof |

## Verdict: VERIFIED
- **Hostile audit A** (21 December 2026, 23:50 PT): Theorems 1, 1′, 2, 3, 4, 6, 7, 8 VALID; Theorem 5 VALID WITH FIXES (the range 0 < ε ≤ 1/2 was missing in the statement; the proof is correct). No error in any proof. Novelty: see below.
- **Blind reconstruction A** (level 1: definitions and claims only; 23:28 PT): Theorems 1–6 VALID, no correction. Different proofs: secant network and the potential of the top set for the elliptic estimate; exponential moments for the random order; dual random walk for p = 2; dyadic energy levels for consensus.
- **Blind reconstruction A2** (level 1; 23:25 PT): Theorems 7, 8 VALID, no correction, with a different proof (a lemma on m/6 consecutive updates in a clique).
- **Third reading** (recorder, 22 December 2026): both sets of proofs read; no error found.

## What has two independent checks
| statement | constructor + hostile audit | blind reconstruction |
|---|---|---|
| p ≥ 2: 𝐄τ ≤ C_p n³D^{θ_p} log(1/ε) ≤ C_p n^{β_p} log(1/ε), 0 < ε ≤ 1/2 (Theorems 1, 1′) | yes | yes |
| 1 < p < 2: 𝐄τ ≤ C_p n^{(2p−1)/(p−1)}D^{1/(p−1)} ε^{−(2−p)/(p−1)} ≤ C_p n^{2p/(p−1)} ε^{−(2−p)/(p−1)} (Theorem 2) | yes | yes |
| p ≥ 2: 𝐄τ ≥ c_p n^{β_p} log(1/ε) for one graph and all ε ∈ (0,1), random order (Theorem 3) | yes | yes |
| p = 2, every graph: upper bound C n(t_B log(1/ε) + log n), lower bound ¼ n(t_B + log n) (Theorem 4) | yes | yes |
| every order of updates, sweeps (Theorem 5, with 0 < ε ≤ 1/2) | yes | yes |
| consensus without log n (Theorem 6), also with the average degree: C_p n³D^{θ_p} log(1/ε) for p ≥ 2, C_p n^{(2p−1)/(p−1)}D^{1/(p−1)} log(1/ε) for p < 2 | yes (the form with D: hostile audit, Section 9C) | yes |
| 1 < p < 2, every order: τ ≥ c_p n^{2p/(p−1)} ε^{−(2−p)/(p−1)} (Theorem 7) | yes | yes |
| every p > 1, zero data, every order: τ ≥ c_p n^{2p/(p−1)} log(1/ε) (Theorem 8; for ε ∈ (1/2,1) the blind proof and the recorder) | yes | yes |
| 1 < p < 2, constant boundary data: 𝐄τ ≤ C_p n^{2p/(p−1)} log(1/ε) | hostile audit, Section 9B | yes (remark in A2, Section 4) |

**Only one check:** the lower bound c n³ log(1/ε) for *every* order of the updates on a path (hostile audit, Section 9A), which would make the bound of Theorem 1 sharp for every order also when p > 3. It is not part of the main statement.
**The proof on the sheet** combines the two proofs: the counting lemma of the blind reconstruction (ordering of the vertices; no special case p = 3), the descending chain and Doob's inequality of the constructor, and the exponential moments of the blind reconstruction. The recursion for the expectations is taken at every single update instead of blocks of Cn updates (a simplification made by the recorder).

## Fixes
All fixes of the hostile audit are listed as errata at the end of `constructor_A.md` and are applied on the sheet.

## Known and new
- *Known.* Gan, Peres and Zuo (arXiv:2512.05424v2, unrefereed), with N = number of all vertices: C_p N^{β_p} log(N/ε) for p ≥ 2; C_p N^{β_p} ε^{−(2−p)/(p−1)} for p < 2 with a matching lower bound; for p = 2: 4t_B n log(N/ε) and the lower bound of Theorem 4. Elboim, Peres and Peretz: consensus for p = 2 without log n. This project before: C_p n^{β_p} log(2n/ε) for p ≥ 2; no log n for p = 2 and for inner degrees ≤ 2.
- *New as far as we can tell.* The conjecture for p > 2 (log(1/ε), inner vertices only); the bound for p < 2 in terms of the inner vertices only; the lower bounds jointly in n and ε for p ≥ 2; the additive form in Theorem 4(a) and hence the exact order for every graph at p = 2 and fixed ε; the bound for every order of the updates; consensus without log n for p ≠ 2. The lower bound of Theorem 7 is known in form (with N); the proofs here are new.

## What stays open
Bounds in terms of the given graph for p ≠ 2 (Question 6.2 of Gan, Peres and Zuo); for p = 2 the joint dependence on the graph and ε; the dependence of the constants on p.

Recorded on the sheet N218 on 22 December 2026 (solved).

## Correction (22 December 2026, 02:52 PT): an earlier proof exists
Z. He, *Pinned p-mean relaxation on finite graphs*, version 1.0, first published on 21 December 2026 (preprint WRS-P011775, unrefereed), proves the conjecture for p > 2 and the worst-case order for every 1 < p < ∞ (large n, uniformly in 0 < ε ≤ 1/2; upper bounds for all n), with n the number of inner vertices, about one day before our proof. Two complete readings found no gap (`catalog/recheck/deep_check_N218_A.md`, `deep_check_N218_B.md`). Our proof was found independently and uses a different method.
So the list "New as far as we can tell" above is too long. Contained in his text: the conjecture for p > 2; the bound for p < 2 in terms of the inner vertices; the lower bounds for p ≥ 2 jointly in n and ε ≤ 1/2, for every order of the updates (this includes the bound c n³ log(1/ε) on a path, listed above under "Only one check"). Not in his text: the factors with D (they also follow from his method); the bound for halving the error, uniformly in its size; the additive form at p = 2 for every graph; the upper bounds for every order of the updates; consensus without log n for p ≠ 2. "What stays open": the bound with |I||E| diam(G) log(N/ε) is false for every p > 2 (his Section 4.3).
The sheet N218 and `paper/p-harmonic-relaxation-times` have the corrected credits.
