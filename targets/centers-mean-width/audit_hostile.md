# Hostile audit (with literature check) — target centers-mean-width (N121 = P139-Q3), constructor_A.md

**Status: IN PROGRESS (2026-12-07 ~17:55 UTC). Line-by-line reading done; numerics partly done; literature search in progress.
Provisional verdicts below; final section to be completed.**
Audited version: `constructor_A.md` as of 2026-12-07 17:09 (33408 bytes). Auditor's code: `code_audit/` (single-threaded).

## 0. Provisional verdicts
| item | verdict (provisional) | short reason |
|---|---|---|
| A1 | VALID | monotonicity of w̄ + segment; classical |
| A2 | VALID | lower bound unconditional (explicit MRTY family, computation self-contained); upper bound correctly tagged conditional on MRTY Thm 1.1 (diameter form); d = 2 unconditional by NRY |
| A3 | VALID | Minkowski–Radon + A1; limit correctly conditional |
| A4 | VALID WITH FIXES | "surface area^{1/(d−1)}: no bound" is false for d = 2 (perimeter, NRY constant 1/12); restrict to d ≥ 3 |
| A5 | VALID | all limits re-derived by hand |
| B1 | VALID | proof checked step by step; formula confirmed numerically to ~1e-11 by independent code |
| B2 | VALID | |
| B3 | VALID | |
| B4 | VALID | |
| B5 | VALID | |
| B6 | VALID | |
| B7 | VALID WITH FIXES | the proof gives B_d ≤ (d−1)/d + D_d, not "<" (pointwise strictness does not pass to the supremum) |
| B8 | VALID (as a reduction; MLB open) | |

## Working notes (to be consolidated)
- MRTY identified: S. Myroshnychenko, D. Ryabogin, K. Tatarko, V. Yaskin, "The sharp bound on the distance between the centers of mass
  of a convex body and its boundary", arXiv:2611.11635, v1 only (submitted 8 Nov 2026, 16 pp., math.MG), no journal reference
  (arXiv abstract page checked 2026-12-07): unrefereed. Thm 1.1 (source read): for every convex body K ⊂ ℝ^n, n ≥ 2, every
  u ∈ S^{n−1}, |⟨c(∂K) − c(K), u⟩| ≤ D_n w_K(u); consequently |c(∂K) − c(K)| ≤ D_n diam K; D_n optimal in both. Matches NOTE §3.
- Numerics so far: B1 formula vs exact Steiner point (normal-cone solid angles, itself checked against quadrature of 3∫h u dσ to
  7e-8) on 40 random multi-scale polytopes: max deviation 5.6e-7, typically 1e-11..1e-15. Random polytopes: refined B6 bounds hold
  with margins 0.058 / 0.13. Adversarial Nelder–Mead (N = 6 points, free log-scales): max s_x − c_x = 0.638 < 2/3; max
  s_x − (1+T)/2 = 0.000000 (tight in a degenerate limit, never exceeded). An apparent violation in a first run was traced to a bug
  in the auditor's own containment test (absolute tolerance on a body of aspect ratio 1e12); fixed by whitening (affine invariance).
