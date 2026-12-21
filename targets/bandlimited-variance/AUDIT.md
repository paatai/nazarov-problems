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

## Blind reconstruction A (bc-00302033; level 1; final 2026-12-21 09:24 PT)
`blind_reconstruction_A.md` (md5 6b0e23c8…, 580 lines) and `code_blind_A/check_sphere.py` (round 𝕊², evidence only). Reading record:
the brief, ROLES.md, the N094 and N095 sheets, `trig-variance-lower/AUDIT.md`, its brief and §§0–4 of its constructor file (Theorem C),
and literature in /tmp; not `kostlan-variance-lower/` (which Theorem C's proof cites), no other target folder, no STATE/PROGRESS, no git.

**Verdicts:** V1, V2, V3, V4 VALID; V5 VALID as worded, with one caveat.
- V1 (Var N ≥ cT^m): Theorem C on (M, s²T²g), with every hypothesis (H0)–(H5) proved. Its route differs from the constructor's
  Proposition 4.3: every lower bound ((H1), (H3), (H4), and the 2-jet condition for E N² < ∞) is proved for an auxiliary field with a
  smooth spectral cutoff inside the band and transferred to f_T by the exact order Cov f_T ≥ Cov g_T. The smoothed kernel decays like
  (1 + Td)^{−N} at every distance, antipodal and conjugate points included, by finite propagation speed; its local limit comes from the
  heat kernel expansion and Weierstrass approximation. (H2) from heat kernel bounds; the (H5) bumps are smooth spectral projections of
  deltas; E N² < ∞ by Gass–Stecconi Theorem 1.6 (p = 2) with N ≤ #Crit + b₁. No sharp local Weyl law and no off-diagonal information
  on the sharp band kernel are used.
- V2 (Ω − 1 ≤ N ≤ Ω − 1 + b₁): Mayer–Vietoris with 𝔽₂ coefficients. V3 (Var Ω ≥ c′T^m): Bulinskaya, V1 and V2,
  √Var Ω ≥ √Var N − b₁/2. V4 (the antipodal value on the round 𝕊²): the addition theorem and an alternating sum.
- V5 caveat: Nazarov–Sodin's 2020 theorem (regular isotropic ensembles on 𝕊²) does apply to the band-limited ensembles on the round
  𝕊² with constant V (its decay hypothesis holds with γ = 1 by Szegő's bounds for Jacobi polynomials), so Var N ≥ T^σ there with a small
  σ > 0, although NS20 does not state it. No bound for general (M, g, V), and none of order T^m anywhere, was found (OpenAlex refused).
- Weakest link (its own): V1 and the variance part of V3 rest on Theorem C as a black box. Theorem C had a hostile audit (VALID WITH
  FIXES, version 2 confirmed) but no blind reconstruction of its own: the torus blind proved the torus result by a different route.
  Every hypothesis of Theorem C is proved here in full.

**Scope note sent 09:25 PT** to the hostile auditor (bc-d68cbe29): give Theorem C its own row and check its proof line by line at the
points where a closed manifold with a potential and tailed bumps differs from the torus (chart bookkeeping of Lemma 3.8, uniformity
of local constants in T and the base point, the Gershgorin/Hoeffding reduction under (H5), any use of flatness or exact Gram
matrices, the hypotheses of the imported `kostlan-variance-lower` lemmas).

## Hostile audit A (bc-d68cbe29; final 2026-12-21 09:39 PT)
`audit_hostile_A.md` (md5 8e32f75a…, 418 lines) and `code_audit_A/` (`torus_checks.py`, `s2_checks.py`, `lemma61_counts.py` and outputs).
`constructor_A.md` unchanged during the audit (md5 54d47c94…).

**Verdict: VALID WITH FIXES.** No mathematical gap. Theorem 2(a), Lemma 6.1 and Theorem 2(b) are correct as proved.
- Row TC (scope note of 09:25 PT): the proof of Theorem C of `trig-variance-lower` (version 2), read line by line, holds on a general
  closed manifold with tailed bumps. It uses only the chart hypotheses (H0)–(H5): no flatness, translation invariance, curvature or
  injectivity-radius bound, and no exact Gram matrix (only ‖G‖ ≤ C_G). The imported `kostlan-variance-lower` lemmas are Euclidean,
  abstract, or proved for any closed manifold (the non-symmetric clause of Lemma 5.2 checked at its source, Lemma 3.5′ of
  `kostlan-variance`). Presentational remarks R4 (domain of Lemma 1.1(a) in (E2)) and R5 (measurability of ‖·‖_[x], used only as a
  pointwise majorant).
- Required fixes, all in the sheet text: F1 band convention by μ_j (negative eigenvalues excluded); F2 the first-order law is [SW, (1.4)]
  on (𝕊^n, g) with any metric, from NS16 Theorem 3, extended to closed manifolds by [SW, Remark 1.3]; F3 bibliography [SW], [BGV], [GS]
  checked against the sources; F4 credit: for V = 0 the kernel inputs are of local Weyl law type ([SW, §2.1], no geodesic-flow
  condition; derivatives by Canzani–Hanin), so the far two-point non-degeneracy is not new by itself.
- Optional: R1 Lemma 6.1 holds with b_1(M; ℚ) (the cycle space of the graph of nodal domains and components); R2 (7) contains the
  ball case of item (4); R3 keep the hedge on NS20 for the round 𝕊²; R6 the D^10 small-distance scaling confirmed; R7.
- Numerics (evidence only): flat non-square torus by FFT (local limit, far decorrelation over all pairs, determinants against the
  limit field to 50 digits), round 𝕊² (Remark 7.2 exact for l_0 ≤ l_1 ≤ 300), negative controls (monochromatic bands: kernel ±1 at
  the half-period or antipodal point), Lemma 6.1 counts on the torus and the Klein bottle; `code_A/` rerun identical.
- Literature: NEW AS FAR AS WE CAN TELL for the volume order on a general closed (M, g, V), all m ≥ 2, and for any power of T outside
  the round 𝕊² with V = 0.
- Sheet text: §7, constructor §11 with F1–F4, R1 and R2 applied, numbered item (7).

## Coordinator verdict (09:45 PT)
**VERIFIED.** The hostile audit found no mathematical gap (fixes F1–F4 concern the sheet text only) and checked the proof of Theorem C
line by line in the manifold setting; blind A proved V1–V5 (V1 with its own verification of (H0)–(H5), by a smooth cutoff inside the
band and the order of covariances, not by the constructor's Proposition 4.3). Theorem C itself is the engine of the verified N094 item
(4); it has now had two hostile audits (that of `trig-variance-lower` and row TC here), and its hypotheses on a closed manifold were
proved twice independently. Recorded on the N094 sheet as item (7) with the audit's §7 text (F1–F4, R1, R2), plus a sentence on the
blind's route in the proof notes and, in the credit, the blind's check of the decay hypothesis of NS20 on the round 𝕊² (Szegő's
bounds; the hedge "appears to apply" stays). The disk of N094 stays half. TARGET CLOSED.
