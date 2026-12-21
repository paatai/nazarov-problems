Curated by Paata Ivanisvili

# Audit record — target `bandlimited-lower-tail` (N095(b) and N092(i): the lower tail for band-limited and window ensembles)

## Constructor A (bc-7c70a74e; tenth pass, rank 3; final 2026-12-21 08:48 PT)
`constructor_A.md` (md5 ca16b0ca…, 988 lines); code in `code_A/` (`window_kernel_s2.py` and its output). STATUS: PROVED.

**Setting:** (M, g) is a closed connected Riemannian manifold of dimension m ≥ 2, V ∈ C^∞(M) is real, P = −Δ_g + V with eigenvalues
λ_j and real orthonormal eigenfunctions φ_j. The index set J_T is a band {α²T² ≤ λ_j ≤ T²} with α ∈ [0, 1) (for α = 0, all λ_j ≤ T²,
negative ones included), or a window {(T − η)² ≤ λ_j ≤ T²} with η → ∞, η = o(T). f_T = Σ_{j∈J_T} ξ_jφ_j, D_T = #J_T, and ν_α is the
Nazarov–Sodin constant of the limit field (spectral measure uniform on the annulus α ≤ |ξ| ≤ 1, or on the unit sphere for windows).

**Claims:**
- Theorem 3(a), (a′): P{N(f_T) < (ν_α Vol(M) − ε)T^m} ≤ exp(−c D_T) for T ≥ T_0, for every (M, g), every V, every α ∈ [0, 1) and every
  window (c independent of η). Route: the NS09 lower-deviation step, as in the verified item (13) (`targets/trig-lower-tail/`).
  - Kernel input: only the zeroth-order pointwise Weyl law of Hörmander [Hö68, Theorem 5.1] (Lemma W).
  - A Plancherel–Pólya inequality on 1_{(−∞,T²]}(P)L²(M), proved from interior elliptic estimates (Lemmas E, PP).
  - The restriction η = T^β, β < 1/2 of Sarnak–Wigman §2.1 is not needed.
- Theorem 3(b): P{N(f_T) = 0} ≥ exp(−C D_T) at α = 0 (Royen's inequality), so the speed is optimal there.
- Theorem 3(c): the same for the level sets {f_T = ℓ s_T}.
- Proposition I: E|N(f_T)/T^m − ν_α Vol(M)| → 0 (NS16 Theorem 3), and the constant of Sarnak–Wigman (1.4) is ν_α Vol(M).
- Corollary 12.2: the nodal lower concentration property of Beliaev–Muirhead–Wigman [BMW, Definition 1.7] holds for V = 0, hence
  [BMW, Theorem 1.8]; this answers the question left in [BMW, §2.1.3] for these ensembles.
- Corollary 12.3: on (𝕊², g) of area 4π, any V, windows with η → ∞, η = o(T): N(f_T)/T² → a in mean and
  P{N(f_T) < (a − ε)T²} ≤ exp(−cηT) (window reading of N092(i)).
- Not obtained: bounded windows (C11) and optimality of the speed for α > 0 and for windows (C12).

**Other notes:**
- Literature, by the constructor: NEW AS FAR AS WE CAN TELL (§13).
- The literature second check of N092 (`catalog/recheck/second_check_N092.md`, 08:45 PT) found reading (i) for long windows already
  known in probability (Sarnak–Wigman (1.4) with NS16); the exponential lower tail of Corollary 12.3 is not covered there.
- The proposed sheet texts are §16 (a new N095 item and one sentence for N092). The constructor's attack list is §15.

**Launched 08:53 PT:**
- hostile audit A: bc-a90cb948;
- blind reconstruction A (level 1, brief `blind_statements_A.md`, claims W1–W8): bc-56dfc015.

## Blind reconstruction A (bc-56dfc015; level 1; final 2026-12-21 09:31 PT)
`blind_reconstruction_A.md` (md5 7d388e6f…, 637 lines) and `code_blind_A/` (sphere_windows.py and output). Read only the brief,
ROLES.md, the N095/N092/N094 sheets and the verified `targets/trig-lower-tail/` audit and blind files.
- W1 VALID (own proof on the coefficient space: ≍ T^m disjoint exponential-map cells, stable sublevel counts, uniform local
  convergence in law in C¹ from the local Weyl law and interior elliptic estimates, a Plancherel–Pólya inequality on M, reverse
  Markov, Gaussian isoperimetry). W2 VALID (c independent of η; only the O(T^{m−1}) remainder is used, so every η → ∞, η = o(T)).
- W3 VALID (ground state with independent coefficient and Royen's Gaussian correlation inequality). W4 VALID (level version;
  ν_α(ℓ) exists and is finite). W5 VALID (NS16 Theorem 3; the constant of SW (1.4) is ν_α Vol(M)).
- W6 VALID, reading the printed N(F;R) in BMW Definition 1.7 as N(Φ_L) (a misprint; BMW §5 uses it so), for the normalized
  ensemble f_T/s_T. W7 VALID (window reading of N092(i) on the round sphere).
- W8 VALID as far as a search can tell: published manifold results are for eigenspace ensembles only (NS09 and Lakshmi Priya on
  the sphere; Rozenshein and Lakshmi Priya on flat tori); NS16 §1.6.3 and BMW §2.1.3 state the band-limited case as open. The
  scan of BMW's citers was rate-limited.
- Caveat (§12.1): for V ≠ 0 the blind used Hörmander's pointwise Weyl law in its general-operator form, quoted from memory (the
  1968 paper could not be downloaded); the V = 0 cases rest on the restatements in Canzani–Hanin. Sent to the auditor at 09:34 PT as a
  citation point to check (no proof content passed).
- Numerics: window ensembles on the round sphere (T up to 120): N/λ̄ ≈ 0.060–0.062 and shrinking lower deviations.

## Hostile audit A (bc-a90cb948; final 2026-12-21 09:38 PT)
`audit_hostile_A.md` (md5 4777d5c9…, 693 lines) and `code_audit_A/` (`s2_windows.py`, `torus_windows.py`, `s2_potential.py` and
outputs). `constructor_A.md` unchanged during the audit (md5 ca16b0ca…).

**Verdict: VALID WITH FIXES.** No gap in any proof: Theorem 3(a), (a′), (b), (c), Proposition I, Corollaries 12.2 and 12.3 correct as
stated.
- Hörmander: [Hö68, Theorem 5.1] (differential operators, diagonal remainder (5.3)) read on the journal pages, so the case V ≠ 0
  rests on text the auditor opened (this answers the blind's caveat). The window estimate holds for every η → ∞, η = o(T).
- Required fixes (scope and credit only): F1 BMW §2.1.3 says (1.11) is not known for the limit field F and believes it for both F
  and {Φ_T}; Corollary 12.2 proves the {Φ_T} half only. F2 for V = 0 the law of large numbers is in print ([SW, (1.4)] in
  probability on (S^n, g); [BW18, (1.6)] in mean on any compact M; BMW (1.17)) and a = 4πν_1 is [BW18, (1.2)]. F3 the N092
  sentence (growing windows only; SW19 and BW18 already on that sheet). F4 cite Muirhead–Wigman, sign-balance (arXiv:2604.22567,
  Theorem 1.6: Gaussian isoperimetry for window ensembles on closed manifolds, for the volume bias, not the count) and
  Eswarathasan–Greenleaf–Keeler §1.4.2 (exponential concentration beyond S² and the torus listed as open).
- Optional R1–R7 (Hörmander 4.4 vs 5.1; why β < 1/2 is not needed; BMW discrete index sets; C11 wording; a bookkeeping ε′;
  Plancherel–Pólya is standard; CH15 numbering).
- Numerics (evidence only): constructor's code rerun byte-identical; own checks on S² (Christoffel–Darboux), the flat torus, and S²
  with V = 40z² (Galerkin; non-uniformity ≈ 0.32/η, the size of the remainder), with negative controls (bounded windows, single
  circles).
- Literature: NEW AS FAR AS WE CAN TELL for the lower tail (any speed) of band-limited and growing-window ensembles on a general
  closed manifold, and for the optimality at α = 0 outside the flat torus. No new method (NS09's lower-deviation step).
- Sheet text: §7 (N095 item numbered (16) there; N092 sentence §7.8).

## Coordinator verdict (09:49 PT)
**VERIFIED.** Hostile audit A: no mathematical gap, fixes F1–F4 to scope and credit only. Blind A: W1–W7 VALID by its own proofs, W8
as far as a search can tell. Recorded with the audit's §7 text, with these coordinator changes:
- The item is numbered (19), since (16)–(18) were recorded at 09:41 PT from `ns09-lower-tail`.
- (16) proves BMW's nodal lower concentration property for the limit fields of the bands (spectral measure uniform on
  {a ≤ |λ| ≤ 1}, a < 1). So the credit of (19) says that (19) proves the half of BMW's belief about the ensembles and (16) the half
  about the limit fields of the bands, and the clause "the nodal lower concentration property of the limit fields themselves" is
  dropped from the still-open list (for windows, α = 1, nothing is claimed either way).
- The credit of (13) said that BMW state lower concentration is not known "for band-limited ensembles"; by F1's quotation it is
  the limit field, with the belief for both. Reworded accordingly.
- One sentence on the blind's route added to the proof notes; "as in (13) and (16)" in the credit.
- N092 (red → half): the audit's §7.8 sentence (W7: the window reading of question (i), any metric of area 4π, any V, η → ∞,
  η = o(T)), recorded from N095 item (19) with a short proof note and the audit record. Clusters (bounded windows), the reading of
  the question, stay open.
TARGET CLOSED.

