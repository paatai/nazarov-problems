# Blind reconstruction — large spaces (P014-Q3 / N141, P014-Q4 / N142)

Role: blind reconstructor, **level 2** (statements of the claims only, no proofs).
Read: `targets/ROLES.md`, `NOTE.md` §§1–3 only, `catalog/papers/P014.md`, `problems/N141-*/problem.tex`,
`problems/N142-*/problem.tex`. Not read: `constructor_A.md`, `audit_hostile.md`, `AUDIT.md`, NOTE.md §§4–6.
Status: IN PROGRESS (skeleton written first; sections are filled in as the reconstruction proceeds).

## 0. Conventions (from NOTE §2; additions marked "own")

- (T, μ) probability space, {ψ_j}_{j∈I} Bessel, X ⊂ L² normed with ‖f‖_2 ≤ ‖f‖_X, Φf = ((f,ψ_j))_j, K = Φ(B_X),
  K̄ its ℓ²(I)-closure. S_+(J), large, C-large, (D_c), finitely C-large, d(K), L(K) as in NOTE §2.
- own: for a finite-dimensional compact K and a ∈ S_+, λ_a(K) := inf{λ > 0 : ∃ v ∈ λK, |v_j| ≥ a_j ∀ j}, so
  L(K) = sup_a λ_a(K); h_K = support function, ‖·‖_K = gauge.

## Provisional verdicts (to be confirmed below)

| claim | provisional verdict |
|---|---|
| R1 | VALID |
| R2 | VALID |
| R3 | VALID (precise statements below) |
| R4 | VALID (with own definition of "lattice norm") |
| R5 | as stated (initial-segment sections): UNABLE TO DECIDE; with interval sections: VALID |
| R6 | VALID |
