Curated by Paata Ivanisvili

# Audit record — target `longrange-variance-order` (N225, eleventh pass, rank 3)

## Constructor A (bc-c6f7df72; eleventh pass, rank 3; final 2026-12-21 10:07 PT)
`constructor_A.md` (md5 9e79732f…, 1051 lines). No numerics; no `code_A/`.
STATUS: PROVED (constructor's claim) for Theorem S (a)–(d) in every dimension d ≥ 2.

**Setting:** F = q∗W on ℝ^d, d ≥ 2, under (H′): q ∈ C³, |∂^αq| ≤ A(1+|x|)^{−β} (|α| ≤ 3), β > d/2, so the covariance K = q∗q̃
need not be integrable. N_⋆(R, ℓ), ⋆ ∈ {LS, ES}: components of {F = ℓ} or {F ≥ ℓ} contained in the open box Λ(R)°.

**Claims:**
- C1–C3: the Cameron–Martin space of F and a Hammersley–Chapman–Robbins form of the Cameron–Martin bound,
  |EΦ(F + q∗φ) − EΦ(F)| ≤ √Var Φ(F)·√(e^{‖φ‖²} − 1), for Borel Φ ≥ 0 on C²(Ū).
- C4: a first-moment path sensitivity bound E|N_⋆(Λ; F + u_1) − N_⋆(Λ; F + u_0)| ≤ C(1+|ℓ|+M)^d(R+2)^d sup_Λ|u_1 − u_0| for C³
  perturbations (C²-norms ≤ M), using the published Morse lemmas of BMM25 through the verified `whitenoise-variance-lower`.
- C5–C9: ν_⋆ = lim = sup of R^{−d}E N_⋆, finite, locally Lipschitz, positive at every level (verified `whitenoise-longrange`
  Lemma 8.1′), Gaussian decay in ℓ, and the uniform sandwich R^dν_⋆ − C(1+|ℓ|)^{d−1}R^{d−1} ≤ E N_⋆ ≤ R^dν_⋆.
- C10, Theorem S(a): under a corrected low-frequency hypothesis (LF) — (LF1) σ_T² ≥ c_0T^{−α}L(T), (LF2) λ_* ≤ |m_T(0)| ≤ λ^*,
  (LF3) flatness of m_T = K∗ψ_T/σ_T² on |x|_∞ ≤ T/κ — Var N_⋆(R, ℓ) ≥ cR^{2d−α}L(R), α ∈ (0, 2), at every level where a one-sided
  Dini derivative of ν_⋆ is sign-definite (DC). Route: shift the level by an almost constant Cameron–Martin vector; first moments
  only (no second moments of critical points, no Chatterjee lemma). α < 2 enters only through R^{d−1} = o(R^dσ_{κR}).
- C11–C12, Theorem S(b): (DC) levels form sets of positive measure in every half-line (Dini–Zygmund lemma, proof given).
- C13–C14: regular variation (RV) implies (LF), anisotropic kernels included; the example q = (1+|x|²)^{−β/2}, d/2 < β < d/2 + 1,
  satisfies everything with α = 2β − d, L ≡ 1.
- C15, Theorem S(c): the matching upper bound Var N_⋆ ≤ CR^{2d−α}L(R) under (RV), q ∈ C⁴ and an open set in the spectral support
  (BMM25 Corollary 2(1) for radial K; Theorem 4 + Karamata otherwise). Hence Var ≍ R^{2d−α}L(R) at (DC) levels; ≍ R^{3d−2β} for
  the example.
- C16: d = 2 essentially BMM22 Theorem 2.7(2). C17 [failed]: the planner's literal (LF) is false for the example (d = 3, β = 2),
  hence the corrected (LF). C18 [failed]: α ≥ 2 by this method.
- C19, literature: d = 2 KNOWN (essentially); d ≥ 3 NEW AS FAR AS WE CAN TELL, but expected (BMM22 §2.3 say their method should
  work in higher dimensions; two 2026 papers of McAuley state the d-dimensional two-sided bound citing only the planar BMM22).

**Not reached:** α ≥ 2; levels where (DC) fails (presumably the nodal level of N_LS); explicit levels in d ≥ 3; balls.

**Other notes:** sensitivity bound stated for C³ rather than C¹ perturbations (deviation from the brief; all perturbations used
are constants or C^∞). Side note: the BMM25 restatement of the planar lower bound as "R^{2−β}L(R)" is a typo for R^{4−β}.
The proposed sheet text is §12 (N225 item (N)); the attack list is §11.

**Launched 10:10 PT:**
- hostile audit A: bc-a78b3958;
- blind reconstruction A (level 1, brief `blind_statements_A.md`, claims P1–P7): bc-51036594.

**Open:** hostile audit A (bc-a78b3958); blind A (bc-51036594).
