Curated by Paata Ivanisvili

# STATUS — paper/separated-bumps

**Status: draft 1, before the paper audits; some of the results are under check** (22 December 2026, 01:03 PT).

- Title: "The separated bump theorem: a short proof and extensions". 14 pages, `amsart`.
- Target: `targets/separated-bumps` (problems N020, N021; sources: Nazarov–Reznikov–Volberg, arXiv:1306.2653; Cruz-Uribe–Reznikov–Volberg, Adv. Math. 255 (2014), Conjectures 1 and 2).
- `main.tex` md5 b8968efc1a730bcd394b9ee5cbadf7c6; `main.pdf` md5 0ced3a4f08a64bfce2a1b500189cf635.
- Reports used: `constructor_A.md` c1b95b68a908ce6ef1d558b813627d87, `audit_hostile_A.md` becdc742b25967b380d0f49ee967856a, `blind_reconstruction_A.md` cb220607b2a994f38af3f341a006fb3d, `constructor_A2.md` 3ee03e490d83e73cba629ecc74571124.
- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes.

## Priority: read this first
The strong type theorem for all Young functions and all 1 < p < ∞ is **not** new. It is due to M. Pavlov (Zenodo, version 1.0, public since 20 December 2026, unrefereed, DOI 10.5281/zenodo.25449018), and so is the idea to use the entropy of ⌊log₂u⌋. The proof in Section 3 was written before that preprint was known here. The abstract and Sections 1.1, 1.2, 1.4, 1.5 and 3.4 give him the credit. His proof was read line by line once, no gap (`catalog/recheck/deep_check_N020_N021_A.md`); a second reading is pending. An auditor should judge whether what remains is enough for a paper.

## What has been checked, and how often
| Statement | Checks |
|---|---|
| Theorem 1.1(a), (b) if Φ_1, Φ_2 are Young functions (constants not explicit); Corollary 1.3 | two independent proofs and a third reading (sheet N020); (a) also in Pavlov's preprint |
| Section 2 (testing theorems, reduction) | both reports; the two theorems are published |
| Section 6 (Proposition 6.1) | proof of the sheet N020, in the notation of Section 3 |
| **Proposition 3.1 with Lemma 3.4** | **one reader (the writer)** |
| **Theorem 1.1 for general growth functions; the factor 1 + I_i; Corollary 1.2, weak type part, for general A_2** | **one reader** (strong type part of Corollary 1.2: Pavlov) |
| **Theorem 1.4 (optimality)** | **one reader**; a similar example is in 5.2 of the blind reconstruction |
| **Theorem 1.5** for p ≠ 2 and the weak type; **Theorem 1.6** | **one reader** (Theorem 1.5(a), p = 2: Zhou) |
| Section 7.1, loglog functions with σ ≤ 1 | one reader |

## What a referee should check first
1. Lemma 3.4: `(3.12)`, the partition of the cubes of 𝒫, the telescoping sum, and that Q is one of the parts of π(Q).
2. Properties (A)–(C) in Section 4.1, with the constants 2^{−7}, −r−5 and the normalization κ_Q = 2λ_Q/u_Q.
3. Lemma 3.2 for all 1 < p < ∞; the choice of the classes in 3.4 (r_*(F,j) and not r(F)).
4. (4.4) in the proof of Theorem 1.5; the example in Section 5 for non-convex Φ.
5. The statements on what is new (Section 1.4). **Search also Zenodo and DataCite**: the earlier searches of this project did not, and missed Pavlov's preprint.

## Deviations from the reports, fallback
Main proof: `constructor_A2.md`, not the two verified proofs. Those are represented by Section 6 (the shorter one). If Section 3.5 fails, the paper can be reduced to Sections 2 and 6 and Lemmas 3.2, 3.3 (Theorem 1.1 for Young functions, Corollary 1.3, weak type). The packing inequality (3.7) is proved by counting heights (Lemma 3.3), not with the maximal operator of the sheet. Proposition A and example 5.4 of the hostile audit are not in the paper.
