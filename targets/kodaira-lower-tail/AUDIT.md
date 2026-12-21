Curated by Paata Ivanisvili

# Audit record — target `kodaira-lower-tail` (N095(b): the lower tail for real algebraic ensembles)

## Constructor A (bc-fed0662f; ninth pass, rank 3; final 2026-12-21 07:32 PT)
`constructor_A.md` (md5 c51623ec…, 1032 lines); code in `code_A/` (`toric_cp1.py`, `pitt_sign.py` and three outputs). STATUS: PROVED.

**Setting:** X is a smooth real projective manifold of complex dimension m ≥ 1 with ℝX ≠ ∅, and (L, h) is a real Hermitian line bundle
of positive curvature. s_d is the standard Gaussian vector of ℝH⁰(X, L^d) for the L² product of h^d and ω^m/m!, and N_d is the number
of components of Z(s_d) ∩ ℝX. Distances and volumes are taken in 𝐠 = π g_ω, the metric whose Kähler form is (i/2)R^h. For Kostlan's
ensemble 𝐠 restricts to the round metric of 𝕊^m/{±1}, consistent with item (8).

**Claims:**
- Theorem A′: P{N_d < (ν_BF − ε) vol_𝐠(ℝX) d^{m/2}} ≤ C e^{−c d^{m/2}} for all d, every (X, L, h), every m ≥ 1. The proof of item (8) is
  transplanted:
  - the real Bergman kernel represents s_d as white noise, and a cut-off at distance r/√d gives a field of finite range;
  - Ma–Marinescu's off-diagonal decay and Dai–Liu–Ma's near-diagonal expansion give the Bargmann–Fock local limit uniformly over ℝX;
  - cells of a finite atlas at scale d^{−1/2} replace the cube-sphere cells of (8).
- Corollary A″: E N_d = (ν_BF + o(1)) vol_𝐠(ℝX) d^{m/2}, with the upper bound from NS16 Theorem 3 on the double cover of ℝX by the
  unit vectors of ℝL; hence P{N_d < (1 − ε) E N_d} ≤ C e^{−c d^{m/2}}, the form asked for.
- Proposition B: the speed is optimal along every sequence of degrees. P{N_d = 0} ≥ e^{−C d^{m/2}} for even d, and Z(s_d) ∩ ℝX ≅ Z(τ)
  with probability ≥ e^{−C d^{m/2}} for odd d, by a Cameron–Martin shift and Royen's Gaussian correlation inequality, with no sign
  condition (the mechanism of `kostlan-lower-tail` for odd n, transplanted and credited).
- m = 1: the real zeros on a real curve, at speed √d, with E N_d ~ length_𝐠(ℝX) √d/π.
- Lemma 14.2: for each even d there are real metrics on O(1) → ℂP¹, C^∞-close to Fubini–Study, whose degree-d real covariance is
  negative somewhere. So positive association (Pitt), used for Kostlan, is not available in general; that route failed and is not
  needed.
- For Kostlan's ensemble, Theorem A′ is equivalent to the verified item (8).
- Numerics (toric metrics on ℂP¹, evidence only): the means match length_𝐠 √d/π, which is 6.7% off the Fubini–Study constant, within
  sampling error.

**Other notes:**
- Literature, by the constructor: NEW AS FAR AS WE CAN TELL for m ≥ 2, and for m = 1 outside Kostlan (only polynomial bounds are
  published for general real curves, Ancona 2021).
- The proposed sheet text is §16 ("item (N)"; it would be N095 item (15)). The constructor's attack list is §15.
- The constructor corrected one draft error itself: δ_d ≤ 1 is false for m ≥ 3, so the equivalence with (8) is argued through the
  components contained in cells.
- Credit question for the checks: whether the lower-deviation argument of NS09 (Gaussian concentration on the coefficient vector, used by
  the trig-lower-tail blind and credited in item (13)) gives Theorem A′ directly. The credit check `ns09-lower-tail` (bc-eef35e70) is
  still running.

**Checks launched 07:37 PT:**
- hostile audit A (bc-520cc4d7), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-7d4879ad), level 1, from `blind_statements_A.md` (claims L0–L6).

## Blind reconstruction A (bc-7d4879ad; level 1, claims L0–L6; final 2026-12-21 08:26 PT)
`blind_reconstruction_A.md` (md5 f06190fb…, 567 lines) and `code_blind_A/` (two scripts with their outputs; evidence only).

**Verdicts:** L0–L5 VALID, with its own proofs; L6 VALID as far as a literature search can establish it.
- L0 from Dai–Liu–Ma Theorem 3.18′ at leading order at real base points (the phase of the model kernel vanishes because ℝX is
  Lagrangian, and the radial frame is real because the Chern connection is real); error O(d^{−1/2}) in C^q, uniformly in x₀.
- L1 by the NS09 lower-deviation route, with no finite-range decomposition and no sign or decay condition on the covariance:
  stable tubes (components of {|f| < μ} with |∇f| > κ and a zero inside, which survive every perturbation of sup norm < μ); about
  d^{m/2} cells of size Kd^{−1/2}; the mean of the capped stable counts from NS16 Theorem 1 made uniform over the local limits; a
  sub-mean-value inequality for holomorphic sections, Σ_cells sup|h|² ≤ Cd^m‖h‖², so the admissible radius is ≍ d^{m/4}; Gaussian
  isoperimetry. The blind notes that a radius of order √D_d would claim speed d^m, which L3 shows is false.
- L2: the upper bound applies NS16 Theorem 2 chart by chart (no global frame is needed, which matters for odd d when ℝL is
  non-trivial). L3 for d ≥ d_*, with the zero set even isotopic to Σ (Bergman projection of a target section, Cameron–Martin for
  symmetric sets, Royen's inequality over about d^{m/2} caps). L4 with ν_BF = 1/π and a parity argument on Möbius circles. L5 for
  every even d, through h_t = h_FS e^{−tψ} with ψ = Re(z^d)χ(|z|²); numerics agree to 6–7 digits.
- L6: exponential or stretched-exponential lower tails are published only for Kostlan's ensemble; for general real algebraic
  ensembles only upper tails (Gayet–Welschinger, Ancona, Bayraktar–Karaca) and polynomial bounds (Letendre, Ancona, Ancona–Letendre,
  Ancona–Gass–Letendre–Stecconi). A 2019 remark of Ancona calls an exponential bound for real-analytic metrics on curves "work in
  progress"; no publication of it was found.

**Answer to the credit question:** the NS09 lower-deviation argument gives L1 directly, from the leading near-diagonal term of the
kernel alone (consistent with the credit check `ns09-lower-tail`).

**Weakest points (blind):** the semicontinuity of the stable-tube count (its Lemma 4.1(d)); the transfer of the uniformity of DLM
Theorem 3.18′ to arbitrary charts is sketched; small-ball positivity and Sobolev tightness are sketched; NS16 Theorem 2 as a black
box; L5 only for small |t| (correlation about −5·10^{−4} at d = 2).

**Process note (recorded in the blind's reading record):** to locate its own cached web pages in the shared tool-output folder outside
the repository, the blind printed the first 160 characters of every file there; two snippets came from other workers (a commit-log
line and a status line about the N094 Kostlan variance target). It opened none of those files and used nothing from them; nothing
concerns this target.

**Open:** hostile audit A (bc-520cc4d7).
