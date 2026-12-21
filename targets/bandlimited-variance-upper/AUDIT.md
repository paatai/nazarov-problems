Curated by Paata Ivanisvili

# Audit record — target `bandlimited-variance-upper` (N094, twelfth pass, rank 2)

## Constructor A (bc-e521c3b0; twelfth pass, rank 2; final 2026-12-21 10:58 PT)
`constructor_A.md` (md5 86deabbe…, 801 lines); `code_A/sphere_checks.py` (md5 92532e2b…, 172 lines) with
`code_A/sphere_checks_output.txt` (md5 fa9a6cdd…, 26 lines).
STATUS: PROVED (constructor's claim) for all of Theorem V: (V1), (V2), (V3) with both examples, and the same bounds for nodal
domains. No fallback was needed. Constants not effective.

**Setting:** as in N094 item (7): (M, g) closed and connected, m ≥ 2, V ∈ C^∞ real, 0 ≤ α < 1 (both conventions for negative
eigenvalues when α = 0); f_T the Gaussian combination of the eigenfunctions of −Δ_g + V with α²T² ≤ λ_j ≤ T²; N(f_T) the number of
nodal components, Ω(f_T) the number of nodal domains; K̃_T the normalised covariance kernel.

**Claims (ledger C1–C10):**
- C1: discriminant structure on coefficient space for T ≥ T_1; area formula with Jacobian |det Hess f(p)|(K(p,p)/det A(p))^{1/2}.
- C2: the jump across the regular discriminant is at most 1 on a general closed manifold (TV Lemma 6.5 transplanted, with the
  manifold checks listed).
- C3: full two-point rank of (f, ∇f) at every pair p ≠ q for T ≥ T_0 (near the diagonal by third-order jets converging to the jet
  of the annulus limit field; far away by (H4) of [BV]); hence the singular discriminant is H^{D−1}-null.
- C4: Var N ≤ ∬|K̃_T| ∫_0^1 p_t dt (the N096 pivotal identity applied to N_K = min(N, K), then K → ∞ by monotone convergence using
  E N² < ∞).
- C5: ∫_0^1 p_t dt ≤ C max(1, d_T^{1−m}) uniformly in T and the base point, via frame-free canonical correlations and
  σ̃_2 ≥ c min(d_T, 1)².
- C6, (V1): Var N(f_T) ≤ C T^m(1 + T^m ∬|K̃_T|).
- C7, (V2): ∬|K̃_T| ≤ C T^{−m/2}, by Cauchy–Schwarz and only the zeroth-order local Weyl law K_T(x,x) ≍ T^m ([BV] Lemma 2.4(d);
  any smooth V, any 0 ≤ α < 1, both conventions); hence Var N, Var Ω ≤ C T^{3m/2}.
- C8, (V3): ∬|K̃_T| ≤ C T^{−(m+1)/2} gives T^{(3m−1)/2}; the hypothesis holds on the flat torus (annular cutoffs, constant V;
  Yudin's Lebesgue-constant argument for real radii) and on the round S^m (constant V, every α < 1; spherical Lebesgue constants via
  Szegő (4.5.3) and Theorem 7.32.2).
- C9 (literature, §8): the Euclidean (V1) is KNOWN (Beliaev–McAuley–Muirhead, arXiv:2303.07823, Theorem 4 and the remark after it);
  (V2), and (V3) on S^m and annular tori, NEW AS FAR AS WE CAN TELL. Nazarov–Sodin 2016 §1.5.2 call a "decent estimate" of this
  variance open; McAuley (arXiv:2601.04002) lists manifold ensembles as a future direction. A bound o(T^{2m}) without rate is
  derivable on S^m and T^m with V = 0 (NS16 Theorem 3 plus an almost-sure Bézout bound) but is not stated.
- C10 (numerics, evidence only): Szegő's identity, spherical Lebesgue constants, band-kernel L¹ norms on S², S³, T², and canonical
  correlations on S².

**New inputs beyond the verified files (constructor's list):** the truncation N_K = min(N, K) in place of an almost-sure bound on N;
the canonical-correlation form of the two-point density; third-order jets for full two-point rank near the diagonal, uniform in T
and in the base point.

**Other notes:** the attack list is §9; the proposed sheet text is §10 (N094 item (N), a replacement for the sentence "No upper bound
of order T^m is known ...", proof in brief, credit, a new "What remains" bullet, header and audit-record edits, one new bibitem
(Szegő)). With item (7): T^m ≲ Var N(f_T) ≲ T^{3m/2} on every closed manifold.

**Launched 11:01 PT:** hostile audit A (bc-52b8030f) → `audit_hostile_A.md`, `code_audit_A/`; blind reconstruction A, level 1
(bc-6f47321a), brief `blind_statements_A.md` (claims P1–P6) → `blind_reconstruction_A.md`, `code_blind_A/`. Both due about 12:45 PT.

**Open:** hostile audit A (bc-52b8030f); blind A (bc-6f47321a).
