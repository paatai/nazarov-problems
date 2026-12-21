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

**Open:** hostile audit A (bc-a90cb948).
