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
