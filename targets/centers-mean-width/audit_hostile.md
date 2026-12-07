# Hostile audit (with literature check) — target centers-mean-width (N121 = P139-Q3), constructor_A.md

**Status: IN PROGRESS (started 2026-12-07 17:15 UTC; line-by-line reading of §§1–7 done, numerics and literature pending).**
Audited version: `constructor_A.md` as of 2026-12-07 17:09 (33408 bytes).

## Working notes (to be consolidated)
- MRTY identified: S. Myroshnychenko, D. Ryabogin, K. Tatarko, V. Yaskin, "The sharp bound on the distance between the centers of mass
  of a convex body and its boundary", arXiv:2611.11635, v1 only (submitted 8 Nov 2026), no journal reference (checked on the arXiv
  abstract page 2026-12-07): unrefereed. Thm 1.1 (source read): for every convex body K ⊂ ℝ^n, n ≥ 2, every u ∈ S^{n−1},
  |⟨c(∂K) − c(K), u⟩| ≤ D_n w_K(u); consequently |c(∂K) − c(K)| ≤ D_n diam K; D_n optimal in both. Matches NOTE §3.
- Line-by-line reading: no fatal error found in B1, B2, B5, B6, B8; B7 overstates "<" for the supremum (only "≤" follows).
