Curated by Paata Ivanisvili

# Audit record — target `bandlimited-variance` (N094: the variance for band-limited ensembles on closed manifolds)

## Constructor A (bc-cbfe66ff; tenth pass; final 2026-12-21 08:45 PT)
`constructor_A.md` (md5 54d47c94…, 747 lines); code in `code_A/` (`s2_band_checks.py` and its output). STATUS: PROVED.

**Setting:** (M, g) is a closed connected Riemannian manifold of dimension m ≥ 2, V ∈ C^∞(M) is real, P = −Δ_g + V with real
orthonormal eigenfunctions Pφ_j = μ_jφ_j, α ∈ [0, 1), and f_T = Σ_{α²T² ≤ μ_j ≤ T²} ξ_jφ_j (negative eigenvalues never in the band).
For V = 0 these are the band-limited ensembles of Sarnak–Wigman.

**Claims:**
- Theorem 2(a): Var N(f_T) ≥ cT^m for T ≥ T_0, with c, T_0 depending on (M, g, V, α), not effective. Route: Theorem C (the one-bump
  theorem) of the verified `targets/trig-variance-lower/` (N094 item (4)), applied to M_T = (M, (4T)²g) with bumps
  χ(√(P + c)/T)(·, p).
  - All spectral input comes from the small-time heat kernel expansion [BGV, Theorem 2.30] and finite propagation speed (proved).
  - The second moment E N² < ∞ is [GS, Theorem 1.6].
- Proposition 4.3 (the new step): two-point non-degeneracy (H4) at all large distances, including antipodal-type points where the
  kernel is of order T^{m−1}. The band indicator is split into a smooth multiplier (rapid decay by finite propagation speed) and two
  thin edge windows (small by Cauchy–Schwarz against the diagonal). No geodesic analysis is needed.
- Lemma 6.1 and Theorem 2(b): Ω − 1 ≤ N ≤ Ω − 1 + b_1(M; 𝔽_2) when 0 is a regular value, hence Var Ω(f_T) ≥ c′T^m.
- Remark 7.2: on the round 𝕊² the normalized band kernel at antipodal points equals (−1)^{l_1}/(l_1 + 1 ∓ l_0) (exact order 1/T).
- Numerics on 𝕊² (§8, evidence only).

**Other notes:**
- Literature, by the constructor: NEW AS FAR AS WE CAN TELL (volume order; general M; m ≥ 3). On the round 𝕊² a lower bound T^σ with a
  small σ may follow from NS20 for regular isotropic ensembles.
- The proposed sheet text is §11 ("item (N)"; it would be a new N094 item). The constructor's attack list is §10.

**Launched 08:53 PT:**
- hostile audit A: bc-d68cbe29;
- blind reconstruction A (level 1, brief `blind_statements_A.md`, claims V1–V5): bc-00302033.
