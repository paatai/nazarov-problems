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

## Hostile audit A (bc-52b8030f; final 2026-12-21 11:24 PT)
`audit_hostile_A.md` (md5 8b13927c…, 426 lines); code in `code_audit_A/` (`l1_band_kernels.py`, `jacobi_bounds.py`, `mc_var_s2.py`,
with outputs). `constructor_A.md` unchanged during the audit (md5 86deabbe… at start and end).

**Verdict: VALID WITH FIXES** (F1–F4, all in the proposed sheet text; no proof changes). C1–C8 hold as stated, checked line by line:
the discriminant structure and the area formula; the jump bound |J| ≤ 1 on a general closed manifold (every step local or
topological, any Morse index); full two-point rank (third-order jets near the diagonal, uniformly in the base point and the frame;
[BV] (H4) far away, with the quantifiers in the right order); the truncation N_K = min(N, K) (only N < ∞ a.s. and the K-uniform
bound are needed, R1); (V1) and (V2) uniformly in T and the base point under both α = 0 conventions; (V3) on round 𝕊^m (both band
ends, every α < 1, constant V) and on flat 𝕋^m (real radii; Yudin's argument never uses integrality). The constructor's numerics
reproduce identically.

**Required fixes:**
- F1: placement. The sheet gained item (8) at 11:10 PT; the new item goes after item (8) with its own lead-in, the last sentence of
  the paragraph after (7) ("No upper bound of order T^m is known ...") is deleted, and the bullets and the audit-record line follow
  those of (8). Exact LaTeX in audit §7.
- F2: the header edit of constructor §10(e) refers to a phrase no longer on the sheet; replacement in audit §7(e).
- F3: credit. The spherical Lebesgue-constant bound is classical (Gronwall 1914 for 𝕊²; Kushpel for compact rank-one symmetric
  spaces; Colzani–Travaglini 1991 for eigenfunction expansions on compact manifolds); delete it from the list of new ingredients.
- F4: "What remains" must not present the Lebesgue-constant bound on a general closed manifold as the missing step: by the zbMATH
  review of Colzani–Travaglini (J. Funct. Anal. 96 (1991)) and a 2008 survey quoting it, it is known (primary source not read; neutral
  wording in audit §7(f)).
Optional: R1 (integrability: the appeal to Gass–Stecconi is harmless), R2 (T^m∬|K̃_T| → ∞ for every (M, g, V, α), so (V1) never gives
T^m), R3 (follow-up, below), R4 (numerics line), R5 (no constant chasing).

**R3 (follow-up):** sup_x ∫|K_T(x, y)| dV(y) ≲ T^{(m−1)/2} on every closed manifold (smoothing with a Fourier transform supported in
|t| < ε, finite propagation speed, the Hadamard parametrix, and the sharp local Weyl bound for unit spectral windows of Hörmander
1968), so (V1) gives Var N, Var Ω ≲ T^{(3m−1)/2} on every closed manifold, for every smooth V and α < 1. Recommended as a short
follow-up target rather than an edit now.

**Literature (audit §5):** the Euclidean (V1) is KNOWN (BMM25 v2, Theorem 4 and the remark after it; the annulus field satisfies
its Assumption 1). (V1) on closed manifolds, (V2) and T^{(3m−1)/2} on 𝕊^m are NEW AS FAR AS WE CAN TELL: 40 arXiv API queries (558
results), all citing works of BMM25, NS16, SW, BMR20, NS20 and BMM24 in OpenAlex, web searches. Without a rate, o(T^{2m}) on 𝕊^m, 𝕋^m
with V = 0 follows from NS16 Theorem 3 and an a.s. bound N ≤ C_m T^m (not stated in print).

**Numerics (evidence only):** independent L¹ norms of band kernels on 𝕊², 𝕊³ give T^{(m+1)/2}∬|K̃_T| bounded for α = 0, 0.5, 0.9 and
constant V, while the monochromatic negative control grows like T; Monte Carlo on 𝕊² gives Var N/T² ≈ 0.029–0.032 for 8 ≤ T ≤ 96.

## Blind reconstruction A (bc-6f47321a; level 1; final 2026-12-21 11:28 PT)
`blind_reconstruction_A.md` (md5 89968f90…, 516 lines); code `code_blind_A/check_l1_and_rank.py` (md5 45413d18…, 138 lines). Reading
record checked: the brief, `ROLES.md`, the N094 sheet and the verified targets `bandlimited-variance` (including the Szegő and search
parts of its blind file), `trig-variance`, `kostlan-variance` and `nodal-variance`, all allowed by the brief.

**Verdicts:** P1–P5 VALID (own proofs); P6(a) no counter-source found; P6(b) the Euclidean counterpart of P1 is in print
(Beliaev–McAuley–Muirhead, AIHP 61 (2025), Theorem 4 with Remark 3 and Corollary 1).

**Routes:** P1 by its Theorem R, the pivotal-identity bound for one Gaussian field on a closed manifold: the truncation min(N, n)
(jump still ≤ 1) in place of an almost-sure bound, n → ∞ with E N² < ∞ (verified [BV] Prop. 4.2); the pointwise normalised field
f/K(x,x)^{1/2}, whose discriminant normals have inner product K̃; the area formula with the covariant Hessian; new Lemma N
(near-diagonal non-degeneracy), Lemma B (σ̃₂ ≥ c min(1, Td)²) and Lemma S (det Â ≍ T^{2m}); then
Var N ≤ CT^{2m}∬|K̃| max(1, (Td)^{1−m}) ≤ CT^m(1 + T^m∬|K̃|); Ω by Mayer–Vietoris. P2 by Cauchy–Schwarz and the reproducing identity.
P3 on 𝕋^m by Yudin's union-of-cubes comparison for real radii, and on 𝕊^m by proving Σ_{l≤n} d_l G_l = c_n P_n^{(m/2,(m−2)/2)} by
orthogonality and then Szegő's Theorem 7.32.2. P4 by divided differences converging to (F, ∇F, ∂_e∇F, ∂_e³F)(0) of the annulus field
(independent polynomials on the open annulus) and (H4) far away. P5 since K̃_T ≥ ½ on {d ≤ r*/T}. The route is the constructor's
in outline, with its own normalisation, lemmas and summation formula.

**Numerics (evidence only):** the Jacobi identity to 1e−16; Λ_n/n^{(m−1)/2} and T^{(m+1)/2}∬|K̃| bounded on 𝕊², 𝕊³ and 𝕋²; on 𝕋²,
σ̃₂/(T|w|)² ≥ 0.15 near the diagonal and σ̃₁ > 0 on the grid.

## Coordinator verdict (11:32 PT): VERIFIED
Hostile audit A: VALID WITH FIXES (F1–F4, sheet text only). Blind A (level 1): P1–P5 VALID with independent proofs, P6 consistent with
the audit (the Euclidean form of (V1) is known; the manifold statements are new as far as either check can tell). Theorem V (V1),
(V2), (V3) on 𝕊^m and 𝕋^m, and the bounds for nodal domains are verified. Recorded on the N094 sheet as item (9) from audit §7 (F1–F4
applied), with a sentence on the blind route. The upgrade of audit remark R3 (T^{(3m−1)/2} on every closed manifold) is the separate
follow-up target `targets/bandlimited-variance-lebesgue/`; until it is verified, the sheet keeps the neutral wording of F4. N094 stays
half.
TARGET CLOSED.
