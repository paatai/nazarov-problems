# AUDIT — projection-body-fixed-points (P068-Q2 / P076-Q2 / N108, fixed points of the projection body operator)

Curated by Paata Ivanisvili.

## Claims under audit (constructor A, finished 2026-12-09 14:06 PT; `constructor_A.md`, 483 lines)
[proved]: Prop. 1.5 ((FP) ΠK = TK ⟹ (P2) Π²K = (|ΠK|/|K|)K, by Schneider's class reduction); Props 1.1–1.4 (product formula Π(K₁×K₂) = |K₂|ΠK₁ × |K₁|ΠK₂; linear
images of products of segments, planar symmetric bodies and balls solve (FP); prism constant 4); Lemma 2.1, Thm 2.2 (Weil's theorem for zonotopes and polytopes in
every dimension via matroid hyperplane counting — Greene's theorem and Sylvester–Gallai); Lemmas 3.1–3.2, Thm 3.3 (ℝ³ trichotomy for fixed points whose generating
measure has finitely many atoms: strictly convex / linear image of a prism / mixed types); Thm 3.5, Cor. 3.6 (no solution of the form Z+C, Z+I, Z+C+I with Z a
strictly convex zonoid, C a strictly convex planar body, I a segment); Thm 4.1 (bodies of revolution solving (P2) or (FP) are cylinders or strictly convex; normal
form of T); Prop. 4.2 (linearization at the cylinder: √2 ≤ r(L) ≤ π/2, so the cylinder repels small strictly convex summands); §5 cube first variation.
[numerical]: strictly convex bodies of revolution — only ellipsoids found. Missing: Lemma S (a strictly convex zonoid of revolution with ΠZ = diag(a,a,b)Z is an
ellipsoid) and Lemma M (mixed configurations with n ≥ 2 atoms).

## Launched (2026-12-09 14:08 PT)
- Hostile audit A: bc-a9955fa6… → `audit_hostile_A.md`.
- Blind reconstruction A, level 1 (R1 = Prop. 1.5, R2 = products, R3 = Weil for zonotopes, R4 = Thm 3.5, R5 = Thm 4.1, R6 = Thm 3.3, R7 = Prop. 4.2):
  bc-7c7c913a… → `blind_reconstruction_A.md`.

## Hostile audit A (bc-a9955fa6…), finished 2026-12-09 14:38 PT — recorded by the coordinator
Every [proved] claim VALID or VALID WITH FIXES; no fatal or serious mathematical error. Serious (novelty only): the proof of Thm 2.2 is not new — Weil 1971
already counts zonotope facets and settles the equality case with real projective incidence theorems, so the matroid version is KNOWN IN SUBSTANCE. Moderate:
the §5 tag "[proved, formal]" must read [formal]; one first-variation sub-claim fails for a general perturbation. Minor: degenerate cases in Lemma 3.1 and Cor. 1.4,
citations, two misreported numbers. Numerics reproduce; an independent computation supports r(L) ≈ √2. Novelty: Thms 3.3, 3.5, 4.1, Cor. 3.6 and Prop. 4.2 NEW AS FAR
AS WE CAN TELL; Prop. 1.5 KNOWN IN SUBSTANCE (equality case of the class reduction); products KNOWN IN SUBSTANCE (Weil bodies; Saroglou 2015).

## Blind reconstruction A (bc-7c7c913a…), finished 2026-12-09 14:40 PT — recorded by the coordinator
R1–R7 reconstructed independently; no counterexample or fatal gap. R1, R2 proved, constants confirmed; R3 proved by counting matroid hyperplanes (Greene's theorem,
Sylvester–Gallai); R4, R5 proved by comparing Π²K's face and support value at the normal of the planar face; in R5 every valid T is diag(aU, b); R6 proved and
sharpened (R4 rules out the one-atom/one-circle case); R7 proved for the explicit operator L; numerically r(L) = √2, so π/2 is not sharp.

## Coordinator's verdict (2026-12-09 14:40 PT)
**VERIFIED (hostile audit + blind reconstruction, level 1):**
- every solution of ΠK = TK satisfies Π²K = (|ΠK|/|K|)K (known in substance);
- linear images of products of segments, planar centrally symmetric convex bodies and Euclidean balls are fixed points, e.g. Π(C×[−h,h]) = (4hR₉₀C)×[−|C|,|C|]
  (known in substance); Weil's polytope theorem holds in every dimension (known; the matroid proof is known in substance);
- in ℝ³, a fixed point whose generating measure has finitely many atoms is strictly convex, a linear image of a prism C×I, or of an explicit mixed type with n atoms
  and n great circles carrying continuous mass, n ≥ 2 after the exclusions; no fixed point has the form Z+C, Z+I or Z+C+I (Z strictly convex zonoid, C strictly convex
  planar body, I a segment) — NEW AS FAR AS WE CAN TELL;
- every body of revolution in ℝ³ solving Π²K = cK (in particular every fixed point) is a linear image of the cylinder B²×[−1,1] or strictly convex, and then
  T = diag(aU, b) — NEW AS FAR AS WE CAN TELL;
- the cylinder repels small strictly convex summands: the linearized normalized map has spectral radius in [√2, π/2] (numerically √2) — NEW AS FAR AS WE CAN TELL.
Apply the hostile's fixes (§5 tag; first-variation sub-claim; degenerate cases; citations; numbers). **N108 → PARTIAL (modest).** Open: Lemma S (strictly convex
zonoids of revolution), Lemma M (mixed configurations), fixed points with infinitely many atoms, and the full classification. Paper:
`paper/projection-body-fixed-points/` (version 1).

## Second pass (constructor B, finished 2026-12-09 17:25 PT; `constructor_B.md`, 435 lines)
Target: Lemma S (a strictly convex zonoid of revolution with ΠZ = diag(a,a,b)Z is an ellipsoid) and Lemma M (mixed configurations). Lemma S is NOT proved.
Claims: Prop. 1.1 (reduction to ΠK = cK; known); Lemma 2.1, Cor. 2.2 (curvature tensor of a zonoid; known in substance); **Thm 2.3** (Jensen inequality: a solution
of ΠK = πK with continuous positive curvature function f has log f ≥ (1/π)R(log f) pointwise, so ∫ log f ≤ 0 with equality iff K is the ball; no symmetry needed);
Rem. 2.4 (⟨f^(3/4)⟩ ≤ 1 ≤ ⟨f⟩ for solutions of revolution, from known inequalities); **Thm 3.2, Prop. 3.3** (for K = Z(ψ(v₃²)σ), ΠK = 2π²K iff
ψ(1−s) = U(s)W(s), equivalently sW(s)² = ∫_(1−s)^1 ψ: shadow of every polar cap = 2π × its generating flux); **Thm 4.1** (ψ ∈ L^p, p > 2 ⟹ ψ ∈ C^∞[0,1], ψ > 0,
K ∈ C^∞_+); **Cor. 4.2** (with Ivaki's C² local uniqueness: L^p-bounded solutions Hausdorff-close to the ball are the ball; Banach–Mazur version [sketch]);
**Thm 5.1, Cor. 5.2** (monotone running mean ⟹ ball); **Thm 6.1** (polynomial ψ ⟹ ψ ≡ 1, no positivity); Prop. 6.2, Cor. 6.3 (pole–equator jet recursion);
[numerical] ~600 searches find no positive nonconstant solution, three real-analytic sign-changing solutions S₁–S₃ (e.g. ψ(0) = 5.070034786528, negative exactly
on (0.129, 0.793)); failed routes (analytic continuation, contraction, variational — the ball is a saddle of |Z(μ)|/⟨Cμ,μ⟩^(3/2) —, jets, Jensen pair); **Thm 9.1**
(type (C_n) of Paper 94, Thm A, is impossible for every n ≥ 2), Cor. 9.2; Prop. 9.3 (type (P_n), n ≥ 3: necessary area conditions only). Missing: Lemma S*
(reverse Jensen ∫₀¹ log ψ t^(−1/2) dt ≥ 0 for positive smooth solutions), and the exclusion of (P_n), n ≥ 3.

## Launched (17:29 PT)
- Hostile audit B (bc-431171d8…) → `audit_hostile_B.md` (code in `code_hostile_B/`).
- Blind reconstruction B, level 1 (`blind_statements_B.md`: R1 scalar equation, R2 Jensen, R3 regularity, R4 near-ball, R5 monotone, R6 polynomial and jets,
  R7 (C_n) excluded, R8 sign-changing solution; bc-ba140adb…) → `blind_reconstruction_B.md` (code in `code_blind_B/`).

## Hostile audit B (bc-431171d8…, `audit_hostile_B.md`), finished 2026-12-09 18:25 PT — recorded by the coordinator
**VALID WITH FIXES; no fatal or serious error.** VALID: Prop. 1.1, Lemma 2.1, **Thm 2.3**, Prop. 3.1, **Thm 3.2** (independently confirmed from projection
areas to 2·10⁻⁸), **Thm 4.1**, **Cor. 4.2** (Ivaki 2018 quoted correctly), **Thm 5.1**, Rem. 5.3, **Thm 6.1**, Cor. 6.3, §7.1, **Thm 9.1** (re-derived line by line;
numerically confirmed on non-round n = 3 bodies to 10⁻⁹), Cor. 9.2, **Prop. 9.3** (to 4·10⁻¹¹). VALID WITH FIXES (minor): Cor. 2.2 (converse needs h_K ∈ C² or
distributions; determinant formula Weil 1976); Rem. 2.4 (∫h_K dσ = S(K)); Prop. 3.3(d) (test functions vanish on the equator); Cor. 5.2 (needs (E′) for L¹ densities —
lemma supplied); Prop. 6.2 ("triangular bijection" only for orders ≥ 1); §7.2 reporting; §7.3 values (S₁: ∫ψ = 0.84104628; S₃: ψ(0) = −10.988483, ψ(1) = 120.746765;
S₂ rate ≈ 2.3; only U changes sign); §8 saddle coefficients exactly −3/20, 1/576, −3/1024; LaSalle needs "finite ω-limit set of fixed points is a point"; §9 check
(report both bodies); §11 (α₀ ∈ (0, 3/4)); Rem. 4.3 label "[sketch]". **Moderate:** §7.4 certificate INVALID (holds only at grid points; violates the pole condition
ℓ′(1)+ℓ′(0) = 0), conclusion VALID via a new smooth example (`code_hostile_B/jensen_pair_bump.py`, margins ≥ 4.1) — replace §7.4 by finding H1. Novelty: NEW AFAWCT —
Thm 2.3, (E)/(E′), Prop. 3.3(b),(d), Thm 4.1, Cor. 4.2, Thm 5.1, Cor. 5.2, Thm 6.1, Prop. 6.2, Cor. 6.3, S₁–S₃ and the §7.4 example (numerical), Thm 9.1, Cor. 9.2,
Prop. 9.3; KNOWN IN SUBSTANCE — Lemma 2.1, Cor. 2.2 (Weil 1976), Prop. 3.1, 3.3(a),(c) (Mielke–Sulz), linearization at the ball, Lyapunov/LaSalle; KNOWN — Prop. 1.1,
Rem. 2.4. Citations: Ivaki 2018 only; P(ΠK) ≤ P(K) is Schneider's. The September 2026 page exists (unrefereed preprint claiming Petty's inequality for n ≥ 4);
an unrefereed August 2026 preprint claims the ℝ³ case. Awaiting blind B.
Coordinator's provisional rulings: keep §7.4 with the replacement example (numerical); Banach–Mazur version of Cor. 4.2 stays a remark unless completed and
checked in the paper audits; unrefereed 2026 preprints are mentioned neutrally and nothing depends on them; Thm 5.1 / Cor. 5.2 for L¹ densities with the
hostile's lemma (paper audits to check it); include S₁–S₃ with corrected values; Thm 9.1 goes into Paper 94 version 2 if blind B confirms.

## Blind reconstruction B (bc-ba140adb…, `blind_reconstruction_B.md`), finished 2026-12-09 18:53 PT — recorded by the coordinator
R1 (scalar equation, all constants; ellipsoids diag(a,a,b)B satisfy (E) only for a = b = 2π), R2 (Jensen inequality), R3 (regularity, ‖ψ‖_∞ ≤ C_p(‖ψ‖_p² + ‖ψ‖_p⁴)
then a Hölder bootstrap; ΠK = 2π²K ⟺ (E) a.e. ⟺ (E′) for ψ ∈ L^p, p > 2), R4 (near the ball, via R3 and Ivaki, Mathematika 64 (2018), Theorem of §1 — C² neighbourhood
after a linear normalisation, equation Π²K = cK), R5 (monotone running mean; ∫ψ t^(−1/2) < ∞ automatic for L¹ solutions of (E′)), R6 (polynomials; jets with b_k = C_k/4^k)
**proved, no extra hypothesis**; R7 **proved for type (C_n), every n ≥ 2** (in a more general form that also contains Paper 94's Theorem B; for (P_n) only necessary
conditions |C_k| < |I_p + I_(q_k)|); R8 confirmed numerically with a corrected constant: ψ(0) = 5.070034787029295497649… (not 5.070034786528), negative exactly on
(0.129406933566, 0.793386905013); further sign-changing solutions with ψ(0) = −1.5250987174916, −10.988483295059, 28.5801478930871 (1, 3, 4 sign changes); ~5000 deflated-Newton
and 6000 positivity-preserving runs found no positive nonconstant solution [numerical].

## Coordinator's verdict, second pass (2026-12-09 18:55 PT)
**VERIFIED (hostile audit B + blind reconstruction B, level 1):**
- for a zonoid of revolution K = Z(ψ(v₃²)σ), ΠK = 2π²K iff ψ(1−s) = U(s)W(s), equivalently sW(s)² = ∫_(1−s)^1 ψ: the shadow of every polar cap equals 2π times its
  generating flux (the curvature-tensor ingredients are known in substance: Weil 1976; Mielke–Sulz 2026) — NEW AS FAR AS WE CAN TELL;
- every solution of ΠK = πK with continuous positive curvature function f satisfies log f ≥ (1/π)R(log f) pointwise, hence ∫ log f ≤ 0 with equality only for the ball
  (no symmetry needed) — NEW AS FAR AS WE CAN TELL;
- solutions of revolution with generating density in L^p, p > 2, are C^∞ with positive curvature; with Ivaki's local uniqueness theorem, such solutions with ‖ψ‖_p ≤ M
  that are Hausdorff-close to the ball are the ball; the ball is the only solution of revolution whose density has monotone running mean (in particular monotone
  density), and the only one with polynomial density (no positivity needed) — NEW AS FAR AS WE CAN TELL;
- type (C_n) of Paper 94, Theorem A, is impossible for every n ≥ 2; so a fixed point in ℝ³ whose generating measure has finitely many atoms is strictly convex, a linear
  image of a prism, or of the near-pencil type (P_n) with n ≥ 3, for which necessary area conditions hold — NEW AS FAR AS WE CAN TELL;
- [numerical] the scalar equation has real-analytic sign-changing (non-convex) solutions, so positivity is essential; no positive nonconstant solution was found.
Apply the hostile's fixes (§7.4 replaced by its example; exact saddle coefficients −3/20, 1/576, −3/1024; corrected S₁–S₃ values, with the blind's ψ(0) for S₁; Cor. 2.2
converse; Rem. 2.4 wording; Prop. 3.3(d) scope; Cor. 5.2 for L¹ densities with the hostile's lemma; LaSalle lemma; α₀ ∈ (0, 3/4); cite Ivaki 2018 only; Schneider for
P(ΠK) ≤ P(K); the unrefereed 2026 preprints neutrally, nothing depending on them). **N108 stays PARTIAL; status upgraded to (stronger).** Open: Lemma S (reduced to
the reverse Jensen inequality S*: ∫₀¹ log ψ t^(−1/2) dt ≥ 0 for positive smooth solutions, or monotonicity of the running mean), the type (P_n), n ≥ 3, fixed points with
infinitely many atoms, and the full classification. Paper 94 needs version 2 (Theorem 9.1 removes (C_n) from Theorem A and Lemma M; new section on bodies of revolution).

## Third pass (constructor C, finished 2026-12-09 19:49 PT; `constructor_C.md`, 275 lines) — UNAUDITED
Target: exclude type (𝒫_n), n ≥ 3 (complete Lemma M). Not complete. Claims: Lemma 2.1 (structure of ΠK for (𝒫_3)), **Prop. 2.2** (Π²K = cK for a normalized
(𝒫_3) body implies 12 polynomial conditions (A_i), (L_ij), (D_i) on c, a_i = |C_i|, w^i_j = h_(C_i)(e_j), z_i = h_Z(e_i), d_i = |Y_i| + 2V(Y_i,C_i); constructor B's
Prop. 9.3 is a combination of them), realizability constraints (R1)–(R4), **Prop. 2.3** (no (𝒫_3) fixed point near the cube with comparable widths), **Prop. 2.4**
(none with S₃-symmetric data, any size; exact factorization), **Cor. 2.5** (cyclic symmetry), Lemma 4.1, matching equations and Lemma 4.2 (prisms over zonogons)
for general n [proved]; [numerical] no positive solution of the finite (𝒫_3) system in boxes up to e^(±9). Missing: **Lemma F3** (the 12 equations have no solution
with all variables positive ⟹ (𝒫_3) excluded); for n ≥ 4 the finite system does not close.
Coordinator (19:51 PT): no audit commissioned yet; constructor D launched on Lemma F3 (certificate search). If F3 is proved, the n = 3 exclusion (Prop. 2.2 + F3)
will be verified (hostile + blind) together with Props 2.3–2.4.

## Coordinator's note after the Paper 94 v2 audits (2026-12-09 20:50 PT)
The fourth sign-changing solution recorded above with ψ(0) = 28.5801478930871 (a double-precision value) is ψ(0) = 28.58014789312917 by the 40-digit
script (N = 320 and 384 agree to 7·10⁻¹⁷; paper audit 2 of version 2). Both paper audits also found that Remark 6.5(c) of the paper (constructor B's
Rem. 2.4 alternative with α₀ ∈ (0, 3/4)) used the conditional bound |K| ≤ |B³| in its last step; a convexity argument (F(0) = F(α₀) = F(3/4) = 0 for the
convex F ⟹ F′(0) = 0, then the equality case of the Jensen inequality) removes the dependence. The verdict is unchanged.

## Fourth pass (constructor D, finished 2026-12-09 21:04 PT; `constructor_D.md`, 265 lines) — UNAUDITED
Claims: §1 cancellation-free form (κ_i as variables: 14 polynomial equations (C_ij), (K_i), (L_ij), (D″_i) in 18 positive unknowns; F3 equivalent to its positive
infeasibility; the d-free support evaluation (Ev_i)); **§4 Lemma F3 [proved]** by an exact Pólya-type certificate: S₃-symmetric polynomial multipliers of degree ≤ 2
combine the 14 equations into Q with 677 monomials, total degree 4, all coefficients positive integers (min 2) (`code_D/cert_F3.json`, `code_D/verify_F3.py` prints
VERIFIED; rerun by the coordinator: VERIFIED); stronger form: no solution with c, w^i_j > 0 and a, z, d ≥ 0; **§5 theorem: no body of type (𝒫₃) satisfies Π²K = cK**
(conditional on constructor C's Lemma 2.1 and Prop. 2.2); §6 for n ≥ 4 the matching system closes (5n − 3 equations in 6n − 2 unknowns; checks in `pn_check.py`),
contrary to C §4; [numerical] an n = 4 slice certificate in floating point only.

## Launched (2026-12-09 21:06 PT): verification of the third and fourth passes together
- Hostile audit CD (bc-227f0eca…) → `audit_hostile_CD.md` (code in `code_hostile_CD/`): constructor C's Lemma 2.1, Prop. 2.2, (R1)–(R4), Props 2.3–2.4, Cor. 2.5, §4; constructor D's
  §1, the certificate (independent exact verifier), §5, §6.
- Blind reconstruction CD, level 1 (`blind_statements_CD.md`: R1 structure of ΠK for (𝒫₃), R2 the finite system, R3 Lemma F3, R4 no (𝒫₃) fixed point, R5 the n ≥ 4
  matching system; bc-cf2114fe…) → `blind_reconstruction_CD.md` (code in `code_blind_CD/`).

## Hostile audit CD (bc-227f0eca…, `audit_hostile_CD.md`), finished 2026-12-09 22:02 PT — recorded by the coordinator
**VALID WITH FIXES; no fatal or serious error. Type (𝒫₃) is excluded.** VALID: C Lemma 2.1 (re-derived by hand, confirmed exactly in a discrete model), C Prop. 2.2
(every condition re-derived; decomposition canonical; conditions necessary; κ_i > 0, d_k > 0, (R1)–(R4)), C Props 2.3–2.4, Cor. 2.5 (superseded), C §4 Lemmas 4.1–4.2
(C's remark that the system does not close for n ≥ 4 INVALID, minor), D §1 (identities rerun and independently checked), **D §4 certificate** (independent
verifier written from scratch: 15 equations rebuilt from C's Prop. 2.2 with c = 4A_iσ_i; multipliers match; expansion equals Q exactly — 677 monomials, positive
integer coefficients 2..1536; Q is S₃-invariant and vanishes on the prism families; stronger form: c > 0, w > 0, a, z, d ≥ 0 ⟹ Q ≥ 1024 w¹₂w²₃ > 0), **D §5 Theorem 5.1**
(chain complete), D §6 (n ≥ 4 system closes; only coordinate support values; n = 4 slice numerical only). **Moderate:** the combined classification must be stated for
ΠK = TK (Paper 94 Theorem A is proved for (FP)); for Π²K = cK only the exclusions ((𝒫₃), (𝒞_n), one atom) hold. Novelty: C's structure lemmas and finite systems,
D's §6 system, Lemma F3 with Theorem 5.1 and the "at most three atoms" consequence NEW AS FAR AS WE CAN TELL (certificate technique known); Lemma 4.2 (prisms)
known in substance. Awaiting blind CD.

## Blind reconstruction CD (bc-cf2114fe…, `blind_reconstruction_CD.md`), finished 2026-12-09 22:36 PT — recorded by the coordinator
R1 (structure of ΠK, also for arbitrary s_i; numerical agreement 4·10⁻¹⁶), R2 (all twelve conditions; no formula differs; d_k > 0, κ_i > 0), **R3 (Lemma F3) proved by
an independent exact certificate** (c eliminated; degree ≤ 2 multipliers, four closed formulas plus permutations; Q with 677 terms, positive integer coefficients in
[4, 3072]; verified three ways; two further certificates (619 and 663 terms); degree-1 multipliers give none), **R4 proved** (no (𝒫₃) body satisfies Π²K = cK; every
solution of ΠK = TK in ℝ³ with at most three atoms is strictly convex or a linear image of a prism C × [−1,1]); R5 derived: the (𝒫_n) system closes with 5n − 3
equations in 6n − 2 unknowns (parameters s₀, s_i, δ_il = |det(p_i,p_l)|), but for n ≥ 4 non-coordinate quantities enter (support values of Z and C₀ at the poles
n_i = e₃ × p_i; areas of projections of Z + Σ_(l≠i) D_l onto the oblique planes p_i^⊥) — to be reconciled with the hostile's description in the (𝒫₄) work; prisms solve
it (n = 4, 5); n = 4 slice inconclusive.

## Coordinator's verdict, third and fourth passes (2026-12-09 22:38 PT)
**VERIFIED (hostile audit CD + blind reconstruction CD, level 1): no convex body of type (𝒫₃) satisfies Π²K = cK** (constructor C's reduction to twelve polynomial
conditions + constructor D's exact Pólya-type certificate, reproduced independently by both passes). Consequently (with Paper 94's Theorem A, proved for (FP), and the
exclusion of (𝒞_n)): **every fixed point ΠK = TK in ℝ³ whose generating measure has at most three atoms is strictly convex or a linear image of a prism C × [−1,1]**;
for (P2) Π²K = cK alone, the exclusions of (𝒫₃), (𝒞_n) and the one-atom case hold. NEW AS FAR AS WE CAN TELL (certificate technique known). Apply the hostile's fixes
(scope of the classification; citation numbering; wording). **N108 stays PARTIAL (stronger).** Open: type (𝒫_n), n ≥ 4 (a closed finite system exists; constructor E
running on n = 4), Lemma S, infinitely many atoms, the full classification. Paper 94 needs version 3 (after constructor E reports).

## Fifth pass (constructor E, finished 2026-12-10 00:14 PT; `constructor_E.md`, 316 lines) — UNAUDITED
Claims: §1 the (𝒫₄) system re-derived independently of D's builder (20 polynomial equations in 25 unknowns κ₀, κ_l, a₀, d₀, x_l, y_l, z₃, a_l, w_l, v_l, e_l and the 4
masses; all unknowns strictly positive; e_l uses the oblique projections N_l = (Z + Σ_(m≠l) D_m)|p_l^⊥ with |D_m|p_l^⊥| = θ_lm a_m), Lemma 1.1 (necessity; κ > 0),
Lemma 1.2 (any three lines rescale to θ ≡ 1); **Theorem 3.1: no convex body of type (𝒫₄) satisfies Π²K = cK** by an exact certificate with all four masses free
(`code_E/cert_P4.json`: 29 variables, 2463 multiplier terms, Q with 2229 monomials, integer coefficients 64..420864; `verify_cert.py` / `verify_all.py` print VERIFIED;
rerun by the coordinator: ALL VERIFIED); **Corollary 3.2:** a solution of ΠK = TK in ℝ³ with at most four atoms is strictly convex or a linear image of a prism;
§5 n = 5: Klein-symmetric normal form with one parameter u (cross-ratio); exact certificates on five slices u ∈ {1/10, 1/4, 1/2, 1, 4/3} with equal masses. Open: (𝒫₅) with
free masses and free u; (𝒫_n), n ≥ 6.

## Launched (2026-12-10 00:15 PT)
- Hostile audit E (bc-a5d79c2f…) → `audit_hostile_E.md` (code in `code_hostile_E/`).
- Blind reconstruction E, level 1 (`blind_statements_E.md`: R1 structure of ΠK for (𝒫₄), R2 the 20 equations, R3 no positive solution, R4 conclusion and corollary,
  R5 optional n = 5 slice; bc-2cb0c068…) → `blind_reconstruction_E.md` (code in `code_blind_E/`).

## Hostile audit E (bc-a5d79c2f…, `audit_hostile_E.md`), finished 2026-12-10 00:52 PT — recorded by the coordinator
**VALID WITH MINOR FIXES; no fatal, serious or moderate error.** VALID: setting and normalization; positivity of all unknowns (κ > 0 also proved geometrically);
structure of ΠK; **the 20 equations as necessary consequences of Π²K = cK**; Lemma 1.1; Lemma 1.2 (rescaling, symbolic); slice certificate; **Theorem 3.1** (no
(𝒫₄) fixed point); **Corollary 3.2** (ΠK = TK with ≤ 4 atoms ⟹ strictly convex or a linear image of a prism; the Π²K = cK paragraph is correctly a list of
exclusions); Lemmas 5.0–5.1; Prop. 5.2 (five n = 5 slices, correctly labelled). Independent verifier `hv_cert.py` (no imports from code_E/code_D): two exact
expansions + 25 random rational points; cert_P4: Q 2229 monomials, coefficients 64..420864, VERIFIED; the slice certificates likewise. Residuals identical to E's
and (up to sign) to D's, and to the system transcribed from blind CD. Exact discrete model of (𝒫_n), n = 3..6: 64–157 exact identities per run hold.
**Reconciliation:** blind CD's support values at the poles are E's x_l, y_l; its oblique-projection areas μ_i are E's ζ_l = Σθ_lm a_m + e_l (e_l absorbs the mixed
areas, e_l ≥ |Z|p_l^⊥| > 0); the systems are identical ("coordinate directions" is a misnomer, F1). Observation: in all certificates the multipliers of the
D-equations are nonpositive (they are used only as inequalities h_(W′) ≤ c h_Z). Minor fixes F1–F8 (wording, [numerical] tags, count 7n − 3, status). Novelty: NEW
AS FAR AS WE CAN TELL. Awaiting blind E.

## Blind reconstruction E (bc-2cb0c068…, `blind_reconstruction_E.md`), finished 2026-12-10 00:56 PT — recorded by the coordinator
R1 proved (all 45 pairs of μ∧μ enumerated; G_l non-atomic; |D_m|p_l^⊥| = θ_lm a_m; ΠK again a normalized (𝒫₄) body) under (H): C₀, D_l strictly convex (no atoms) —
automatic for Theorem A's (𝒫₄), to be stated; R2 proved (all seven families match term by term; all unknowns positive: d₀ ≥ |Z|E₃|, e_l ≥ |Z|p_l^⊥|, κ via explicit
positive polynomials); **R3 proved**: the 20 polynomials rebuilt independently (29 unknowns; normal form θ ≡ 1 derived by a five-parameter rescaling), the multipliers of
`cert_P4.json` give Q with 2229 monomials, positive integer coefficients 64..420864, each of weight (4,2) under the two dilations; Q and all P_r vanish on the prism
solutions (boundary); **R4 proved** (no (𝒫₄) body satisfies Π²K = cK; with Theorem A and the (𝒫₃) exclusion, every solution of ΠK = TK with at most four atoms is
strictly convex or a linear image of a prism; for Π²K = cK alone only exclusions); R5: the (𝒫₅) slice certificate (u = 1) verifies against an independently built
(𝒫₅) system (Q with 4350 monomials) — one point of a four-dimensional family. Numerics on discretized zonoids (6–96 generators) agree.

## Coordinator's verdict, fifth pass (2026-12-10 00:58 PT)
**VERIFIED (hostile audit E + blind reconstruction E, level 1): no convex body of type (𝒫₄) satisfies Π²K = cK** (exact certificate with all four masses free, reproduced
against independently rebuilt systems by both passes). Consequently **every fixed point ΠK = TK in ℝ³ whose generating measure has at most four atoms is strictly
convex or a linear image of a prism C × [−1,1]**; for Π²K = cK alone, the exclusions of (𝒫₃), (𝒫₄), (𝒞_n) and the one-atom case hold. NEW AS FAR AS WE CAN TELL. The
(𝒫₅) slice certificates are evidence on slices only. Apply the hostile's minor fixes F1–F8 and state (H) (planar summands strictly convex). **N108 stays PARTIAL
(stronger).** Open: (𝒫_n), n ≥ 5 (a closed finite system; exact certificates on five slices for n = 5), Lemma S, infinitely many atoms, the full classification. Paper 94
version 3 (with the (𝒫₃) and (𝒫₄) exclusions).

## Sixth pass (constructor F, finished 2026-12-10 02:00 PT; `constructor_F.md`, 368 lines) — UNAUDITED
Claims: §1 the (𝒫_n) κ-system with the θ_lm = |p_l × p_m| treated as INDEPENDENT positive variables (Z^(2+N) grading; S_N symmetry; Ptolemy/normal form/u not used);
**Theorem 2.1/3.1: (𝒫₅) excluded for all masses and all configurations** (`code_F/cert_P5_free_homog.json`, masses variables; `cert_P5_free.json`, masses 1;
Q with 2208 monomials, nonnegative integer coefficients); §4 separate exact certificates for each n = 5..9 (`cert_P5_orbit.json` … `cert_P9_orbit.json`);
**§5 one uniform certificate for every n ≥ 3** (`cert_uniform.json`, 143 orbit multipliers, the same for all n): Lemma 5.1 (locality: deleting the index-N variables maps
the N-line residuals to the (N−1)-line residuals; every residual monomial has ≤ 4 indices; S_N symmetry), Lemma 5.2 (affine dependence: Q^(N)[M] = A_M + (N − k)B_M for a
monomial M with k distinct indices), **Theorem 5.3** (Q^(N) is a nonzero polynomial with nonnegative integer coefficients for every N ≥ 2: direct exact verification for
N = 2..8 (and 9), and for N ≥ 7 via Q^(7) ≥ 0, Q^(8) − Q^(7) ≥ 0 on monomials with ≤ 6 indices (`check_uniform.py`)), **Theorem 5.4: no convex body of type (𝒫_n), n ≥ 3,
satisfies Π²K = cK** (modulo the matching system for general n: C Lemma 4.1, D §6, E §1.2, derived uniformly in n; hostile E's exact model checked n ≤ 6, F reran it for
n = 7..17), **Corollary 5.5 (Lemma M): every solution of ΠK = TK in ℝ³ whose generating measure has finitely many atoms is strictly convex or a linear image of a prism**.
Coordinator's rerun of `verify_all_F.py`: all certificates VERIFIED (uniform instances N = 2..8), check_uniform ALL PASS, affine prediction for N = 9 confirmed; the two
cross-checks importing sibling code pass when run with the sibling folders present.

## Launched (2026-12-10 02:03 PT)
- Hostile audit F (bc-a7e8e1c7…) → `audit_hostile_F.md` (code in `code_hostile_F/`).
- Blind reconstruction F, level 1 (`blind_statements_F.md`: R1 the general (𝒫_n) system for every n, R2 (𝒫₅) with θ free, R3 the uniform certificate and the
  affine/locality argument, R4 Lemma M; bc-f6bc9ffe…) → `blind_reconstruction_F.md` (code in `code_blind_F/`).

## Hostile audit F (bc-a7e8e1c7…, `audit_hostile_F.md`), finished 2026-12-10 02:36 PT — recorded by the coordinator
**VALID; no fatal, serious or moderate finding; seven minor (wording / text versus code), each with an exact fix in §9 of the report.** Lemma M holds: every
solution of ΠK = TK in ℝ³ whose generating measure has finitely many atoms is strictly convex or a linear image of a prism. The proof uses only Paper 94 v3
(Theorem A, Prop. FPP2, Lemma PiPn, Prop. Pnsystem) and `cert_uniform.json` (17 KB). Per claim: §1.2 / Lemma 1.1 (θ as free variables, grading, normalization
t_lm = s_l s_m θ_lm) VALID; §1.3 / F7 (slice LPs) not rerun, superseded by F1 and unused; Thm 2.1, Thm 3.1, Cor. 3.2 / F1, F2 ((𝒫₅) excluded; at most five
atoms) VALID, independently verified; §4 / F3 (certificates n = 5..9) VALID; Lemma 5.1 (locality: ≤ 4 indices per residual monomial; symmetry) VALID;
Lemma 5.2 (affine dependence on N) VALID; Thm 5.3 / F4 (Q^(N) ≥ 0 coefficientwise and ≠ 0 for every N ≥ 2) VALID; **Thm 5.4 / F5 (no (𝒫_n) body, n ≥ 3,
satisfies Π²K = cK) VALID** — Paper 94's Lemma M extended from n ≥ 5 to all n ≥ 3; **Cor. 5.5 / F6 (Lemma M) VALID** (classifies only ΠK = TK; for Π²K = cK
exclusions only); §5.5 / F8 (one-sided use of the diffuse equations; closed diffuse multipliers) VALID; §6 (general-n derivation) VALID, no step bounds N.
Independent verification (own residuals and arithmetic, second expansion in python-flint, exact checks at random rational points; imports nothing from code_F,
code_E, code_D): both (𝒫₅) files and the five per-n files verified with every stated count (Q: 2208 monomials, coefficients 20–30720, single multidegree
(8,2;1,1,1,1)); the uniform certificate verified for N = 2..10 (monomial counts 481 … 169105 for N = 2..8, 305814 for N = 9 as in F; N = 10 new: 523813);
negative controls rejected (6 of 60 ±1 perturbations accepted, each confirmed by a second expansion to be itself a valid certificate); residuals identical to
the hostile-E derivation (symbolic θ and masses, N = 2..11) and to F's printed residuals (N = 2..9); exact discrete model for n = 8, 10, 12, 16 (new seeds):
239, 337, 451, 727 checks, no failure. All-n argument: every summand carries its summation index (N = 3..11); residual monomials ≤ 4 indices, products and
monomials of Q ≤ 6, certificate entries ≤ 3, for every N; Lemma 5.2's proof sound line by line; Q^(7) ≥ 0 and Q^(8) ≥ Q^(7) on all 87,496 monomials
supported on {1..7}, which by symmetry covers every monomial for every N ≥ 7; beyond F: Q^(N) = Q^(7) + (N − 7)(Q^(8) − Q^(7)) on every monomial at N = 9, 10.
Minor: index bound 7 in check_uniform.py versus 6 in the text; loose index counts in the proof of Thm 5.4 (5 and 9; true 4 and 7); verify_F.py only N ≤ 9
(single-digit names); 'up to the sign convention' (§6) unnecessary; cite Lemma PiPn and Prop. Pnsystem directly instead of 'modulo the matching system' (then F5,
F6 tagged proved); list of model runs worded as a range; Lemma 5.1 symmetry checked exactly at N = 4 (the audit adds N = 7, 9). Novelty: Thm 5.4 and Cor. 5.5
NEW AS FAR AS WE CAN TELL (Weil 1971 covers polytopes only; the related works are local, inclusions, or other operators; Paper 94 v3 lists Lemma M as open);
the certificate method is classical, its uniformity in N elementary. Still open: infinitely many atoms, Lemma S, strictly convex solutions in general.
Awaiting blind F before the verdict.

## Blind reconstruction F (bc-f6bc9ffe…, `blind_reconstruction_F.md`), finished 2026-12-10 02:41 PT — recorded by the coordinator
**R1–R4 all PROVED; no discrepancy.** R1 (general (𝒫_n) system): proved for every N ≥ 2 under (H), which holds automatically for (𝒫_n); 6N+2 equations in 7N+4
strictly positive unknowns (κ-form); exact identities for N = 2..8; numerical tests on discretized bodies, n = 5, 6, 7 (generators of ΠK sort into atoms, line
parts and diffuse part as predicted; first-level readings agree to 9·10⁻¹⁶; second-level atoms exact; line and diffuse identities converge like 1/M). R2 ((𝒫₅),
θ and masses free): proved with its own builder (26 polynomials in 43 variables; matches the fifth blind pass's builder): Q with 2208 monomials, coefficients
20–30720, degrees 8–12, 2701 multiplier terms; (D₀) has multiplier 0 and each of the other 25 is needed; controls: 19/20 perturbations rejected (the 20th is
another valid certificate), 25/25 drops rejected, prisms zero every polynomial and Q. R3 (every n): proved for all N ≥ 2 when each orbit representative of
`cert_uniform.json` is read as 'each distinct S_N-image once' (the other reading gives negative coefficients already at N = 2 — the file must say so); own
orbit expansion: Q^(N), N = 2..8, has 481 … 169,105 monomials, all coefficients ≥ 8; by hand: residual monomials carry ≤ 4 line indices, multiplier monomials
≤ 3, monomials of Q^(N) ≤ 6; locality (every summation index occurs in every term; deleting the index-N variables maps the N-line system to the (N−1)-line one;
checked N = 3..8); affine law A + (N − k)B; exact checks Q^(2)..Q^(7): B = 0 for all 3054 index patterns and A ≥ 8, so every coefficient of Q^(N) is
independent of N and lies in [8, 12288]. Grading: every positive solution rescales to masses 1 with t′_lm = s_l s_m θ_lm > 0. R4 (Lemma M and the
classification): proved within its scope (finitely many atoms; classification for ΠK = TK only, exclusions only for Π²K = cK), using the verified structure
theorem, Prop. FPP2, Cor. Cn and Theorem B; also re-proves (𝒫₃), (𝒫₄). Diffuse multipliers ≤ 0 in both certificates (weakening to h_{W′} ≤ c·h_Z is allowed).
Disclosure (report header): while reading AUDIT.md the blind saw the ~15-line 'Sixth pass' summary (claims only, no proofs; the same claims are in its
statements file); it derived the index bound and the finite range of N itself.

## Coordinator's verdict, sixth pass (2026-12-10 02:45 PT)
**VERIFIED (hostile audit F: VALID; blind reconstruction F, level 1: R1–R4 proved).** The blind's sight of the claims-only summary does not affect the verdict
(no proofs were visible; the claims were already in its statements). Verified: the (𝒫_n) system for every n (R1); (𝒫₅) excluded with θ and masses free
(F Thm 2.1, Thm 3.1, Cor. 3.2); one uniform certificate excludes (𝒫_n) for every n ≥ 3 (F Thms 5.3, 5.4: locality, affine law, finite checks); **Lemma M
(F Cor. 5.5): every solution of ΠK = TK in ℝ³ whose generating measure has finitely many atoms is strictly convex or a linear image of a prism C × [−1, 1]**;
for Π²K = cK only exclusions (no zonoid of type (𝒫_n), n ≥ 3, or (𝒞_n), n ≥ 2, satisfies it). Novelty: NEW AS FAR AS WE CAN TELL (the certificate method is
classical; its uniformity in n is elementary). Required in the paper (version 4): state the orbit convention of `cert_uniform.json`; hostile F §9 minor fixes
(true index bounds 4 / 6 / 3; cite Lemma PiPn and Prop. Pnsystem directly; a verifier for N ≥ 10 or the all-n argument for N ≥ 9; wording). **N108 stays
PARTIAL (stronger).** Open: infinitely many atoms; Lemma S (strictly convex zonoids of revolution); strictly convex fixed points in general; dimensions d ≥ 4.
Paper 94 version 4 writer launched.

## Seventh pass (constructor G, finished 2026-12-10 06:13 PT; `constructor_G.md`, 446 lines, md5 6db06694c28daf51661b19527a797eee) — UNAUDITED; no audit commissioned
Task: Lemma S (strictly convex zonoids of revolution with ΠZ = diag(a,a,b)Z are ellipsoids), via the reverse Jensen inequality S* or monotonicity. **Lemma S is not
proved; no positive nonconstant solution found.** Claimed [proved]: G0 (differentiated equation); **G1 (reflection at the self-dual point: a C¹ solution of (E) on
[0, ½] with U(½), W(½) > 0 that is monotone on [0, ½] is ψ ≡ 1)** — localizes the earlier 'monotone ψ ⟹ ball' (Cor. 5.2) to [0, ½]; G1.1 (a positive nonconstant
solution has ψ′ of both signs in (0, ½)); G1.2 (geometric form, L^p density, p > 2); **G2 (non-nesting, every d ≥ 3: two solutions of ΠK = TK (same T) or of Π²K = cK
(same c) are never nested unless equal; also for sub/super-solutions)** with corollaries G2.1 (John/Löwner and prism volume bounds for Π²K = cK in ℝ³) and G2.2 (a
strictly convex solution crosses B³, the cylinder C*, the cube [−π/4, π/4]³; π/4 < ∫ψ < π/2); G3 (single-critical-point counterexamples: unimodal with peak in
(0, ½) and ψ(0) < 1, or U-shaped with bottom in (0, ½) and ψ(0) > 1); G4 (exact Minkowski identity, known in substance). [numerical] G1.3: the sign-changing solution
S₁ is decreasing on [0, ½] but U(½) < 0, so positivity is needed in G1. Failed routes listed (§5). Missing lemma: every positive solution of (E) is monotone on [0, ½]
(equivalent to Lemma S in the L^p class).
Coordinator's decision (2026-12-10 06:15 PT, owner directive: compute on main results): the results are modest and do not change the status of N108 (PARTIAL
(stronger)); recorded unaudited, no audit commissioned now (to be revisited only if capacity frees, G2 first).
