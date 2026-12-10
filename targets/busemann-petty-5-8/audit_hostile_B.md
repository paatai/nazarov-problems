# Hostile audit B (second pass) — busemann-petty-5-8, `constructor_B.md`

Curated by Paata Ivanisvili

Date: 2026-12-10. Role: hostile auditor (`targets/ROLES.md`). No git writes were made. Nothing outside this file and
`code_hostile_B/` was edited. `blind_reconstruction_B.md` and `code_blind_B/` were not read. Third-party sources used for
the novelty and citation checks were read from `/tmp` only and are not stored in the repository.

## Files audited (md5)

| file | md5 |
|---|---|
| `constructor_B.md` (414 lines) | `37ccde3defcd05c975cd1e2879c9eec7` |
| `code_B/check_basic.py` | `c82f2197eca4825e2fe8e2ba84c8c20f` |
| `code_B/check_basic.txt` | `7aa84b23d04567cbcb01f070d321c05c` |
| `code_B/check_endpoints.py` | `08ace55c51ec8feeaa6e161fcdc324e3` |
| `code_B/check_endpoints.txt` | `bd3878cb487a3e6902e8b8de16f87972` |
| `code_B/check_linear.py` | `ca21bd10d7bb53c88108bac0c15c4855` |
| `code_B/check_linear.txt` | `3c37dea96db3448b9b0fdb190f71df65` |
| `code_B/jets_even.py` | `caedd13f04adb805c45aa87f0bc54fff` |
| `code_B/jets_even.txt` | `262b1b728314dae0969f0c01241e752d` |
| `code_B/radon_roots.py` | `15f86aaf924fc04d216418b11682bd18` |
| `code_B/radon_roots.txt` | `ac1c99a2a23482f8182a3e031b4e20be` |
| context: `AUDIT.md` | `4f6469a2a9071f65de38b4040c7db6f3` |
| context: `NOTE.md` | `fdcdd2f4bca637c4288fe391d94a4723` |
| context: `constructor_A.md` | `a8cf70e6205359e1eedd20ff713304a2` |
| context: `paper/busemann-petty-5/main.tex` (Paper 95) | `471cf8a6421ac0978aec0d906917375f` |

Files produced (`code_hostile_B/`, md5 in §8): `roots_check.py`/`.txt`/`.time`, `jets_graph.py`/`.txt`/`.time`,
`misc_checks.py`/`.txt`/`.time`.

STATUS: complete.

## 1. Overall verdict

**VALID WITH FIXES.** I found no fatal error and no mathematical error of serious severity. Every claim tagged [proved] in
`constructor_B.md` is correct once the fixes below are made. The serious finding concerns attribution, not mathematics.

- **SERIOUS (attribution only): Prop. 2.1.** The exact equatorial coefficient r_e = (n−4)R(μ′/μ−1), and with it "no ridge,
  strict convexity for n ≥ 5", are known in substance. Alfonseca–Kim (AK15) Lemma 5.2 computes exactly this second
  derivative for every star body of revolution with n ≥ 5, and AK15 Theorem 5.4 proves that IK is strictly convex at the
  equator. Under (BP5), IK = C·K°. The constructor's claims "the exact second-order coefficient r_e is new" and
  "independent of Alfonseca–Kim" must be withdrawn. The proof given is correct and self-contained.
- **MODERATE (citation and hypothesis): Theorem 5.7.** The statement quoted as "Perron's theorem as stated in
  Coddington–Levinson Ch. 13 §4" is not what that section states. Theorem 4.3 there *assumes* limsup τ⁻¹log|x(τ)| < 0,
  and the proof of T5.7 never checks this. The missing step follows from T5.7's own hypothesis: with no purely imaginary
  root the equilibrium is hyperbolic, and Theorem 4.1 there (the stable manifold theorem) then gives exponential decay.
  Theorem 4.5 there then gives exactly the expansion used. With this one-paragraph repair T5.7 is proved.
- **MODERATE (attribution): Lemma 1.1 and Prop. 1.2.** The inversion D_k I_k = (k−1)! g is the even-n case of the classical
  inversion formula for the section function of a body of revolution (Gardner, *Geometric Tomography*, 2nd ed., Cor.
  C.2.11, reproduced as eq. (8) of Alfonseca 2010). The regularity H ∈ C^k(0,1] is in substance Alfonseca 2010 Prop. 8.
  Lemma 1.1 is a classical identity for the Euler operator. The Euler form (1.1) is a correct and useful reformulation,
  not a new result of substance.
- **MINOR:** a wrong factor in the converse of Prop. 1.2; notation in (3.1); the real-root sentence of Prop. 5.5; an
  unproved sentence in Remark 4.2; Jordan blocks in T5.7; three optional clarifications.

All independent checks confirm the constructor's numerics:

- RC_k holds exactly for k ≤ 11 and fails at k = 12. This uses an exact count and certified root inclusion, for every k ≤ 60.
- No Q_k with k ≤ 60 has a purely imaginary root (exact gcd test), and all roots are simple.
- The jet structure of Theorem 3.2 is reproduced exactly in a different parametrization: k − 1 free parameters, non-elliptic
  formal pairs, and r_e r_p = RZ. The constructor's rational coefficients agree digit for digit.

## 2. Per-claim verdicts

| claim | verdict | severity | finding |
|---|---|---|---|
| L1.1 (D_k[s^{2k−1}W] = 2P_k(δ)W) | VALID | — | classical identity; drop the novelty claim (F3) |
| P1.2 (Euler form, regularity, converse) | VALID WITH FIXES | MODERATE (attribution), MINOR (factor) | F3, F4 |
| L2.0 (J_p′ = 2psJ_{p−1}) | VALID | — | — |
| P2.1 (r_e formula, H′(1) = R − r_e, (a) no ridge and strict convexity, (b), (c), (2.1)) | VALID WITH FIXES | SERIOUS (attribution only) | F1 |
| P2.2 (polar expansion, r_e r_p = RZ, n ≥ 3) | VALID | MINOR (optional wording) | F10 |
| C2.3 | VALID | — | — |
| L3.1 (relations (i)_j, (ii)_m) | VALID | — | — |
| T3.2 (triangularity, pivots, jet space ≅ ℝ^{k−1}, non-ellipse formal pairs, r_p = RZ/r_e) | VALID | — | recomputed independently (§4.3) |
| C3.3 | VALID | — | — |
| R3.4 (free data ↔ moments) | VALID WITH FIXES | MINOR | F5 |
| R3.5 | VALID | — | — |
| R3.6 (linear rigidity) | VALID | — | known in substance (ANRY21 multipliers) |
| T4.1 ((a), (b) proved, (c) conditional) | VALID | — | tags correct |
| R4.2 (Fuchsian linear analysis) | VALID WITH FIXES | MINOR | F7 |
| L5.1 | VALID | — | — |
| L5.2 (ellipse family incl. b < −R⁻²) | VALID | — | closed form also holds (§4.4) |
| L5.3 (no interior running extremum; b ≥ −R⁻²) | VALID | — | — |
| T5.4 (Radon + lim b exists ⇒ ellipsoid, n ≥ 3) | VALID | MINOR (optional) | F9 |
| P5.5 (Radon ODE, Q_k, roots, convergence) | VALID WITH FIXES | MINOR | F6 |
| T5.6 (RC_k ⇒ ellipsoid, n ≤ 24) | VALID | — | RC_k confirmed (§4.2) |
| T5.7 (even n ≤ 122) | VALID WITH FIXES | MODERATE (citation), MINOR (Jordan blocks) | F2, F8 |
| T5.7′ (all even n, conditional) | VALID (as a conditional) | — | — |
| n = 5 secondary results | VALID | attribution of r_e as in F1 | F1 |
| §6 computations | VALID | — | reruns byte-identical (§4.1) |
| §9 Lemma M₆ (open statement; its equivalences) | equivalences VALID | MINOR (optional) | F11 |

## 3. Findings and exact fixes

### F1 (SERIOUS, attribution only): Prop. 2.1, §2 Remark (1), §7, §8 ledger row P2.1, §8 "Secondary results"

AK15 = M. A. Alfonseca, J. Kim, *On the local convexity of intersection bodies of revolution*, Canad. J. Math. 67 (2015)
3–27, §5 (published numbering; in arXiv:1304.3359v1 the same results are Lemma 6 and Theorem 3).

- **What AK15 proves.** Take the axis e₁ and let θ be the angle from the axis. Put ψ_K(x) = ρ_K(θ) sin θ with x = cot θ,
  so that ψ_IK(x) = ∫₀^{1/x} ψ_K(t)^{n−1}(1−x²t²)^{(n−4)/2} dt up to a constant.
  - **Lemma 5.2.** Let n ≥ 5, and let ρ_K have finite one-sided derivatives on (0, π/2); this holds for every convex K.
    Then ρ_IK ∈ C²(0, π) and ψ_IK″(0) = −(n−4) ∫₀^∞ ψ_K(t)^{n−1} t² dt. The case n = 5 is treated separately there
    with the same formula.
  - **Theorem 5.4.** For n ≥ 5, IK is strictly convex at the equator with equatorial power type 2.
- **Conversion to the constructor's notation.** With t = z/√(1−z²), z the cosine of the angle with the axis and
  g(z) = ρ^{n−1} as in §0, one has ψ_K(t)^{n−1}dt = g(z)(1−z²)^{(n−4)/2}dz. Hence ψ_IK(0) = μ and
  ∫ψ_K^{n−1}t² dt = ∫g z²(1−z²)^{(n−6)/2}dz = μ′ − μ, so ψ_IK(x) = μ[1 − ½(n−4)(μ′/μ−1)x² + o(x²)].
- **Applying (BP5).** h_K = C/ρ_IK. With β = π/2 − θ, x = tan β, ρ_IK = ψ_IK(tan β)/cos β and C/μ = R:
  h_K = R cos β + ½(n−4)R(μ′/μ−1)β² + o(β²). This is Prop. 2.1's expansion with the same r_e.
- **Strict convexity.** Theorem 5.4 under (BP5) says that K° has no flat piece at the equator, i.e. K has no ridge there.
  The first-pass audit had already noted that the qualitative statement is known in substance (through AK15 Thm 3.5).
- **AK15 gives more than Prop. 2.1.** For n ≥ 5 a (BP5) body of revolution has h_K ∈ C²(0, π), not only the second-order
  Peano expansion at the equatorial normal.

The mathematics of Prop. 2.1 is right. I re-derived A′(1)/A(1) = (3−n) + (n−4)μ′/μ and checked the steps from the
expansion to "no ridge" (Paper 95 §3.2) and to strict convexity (`cor:rev`) and the use of `lem:curv` in (b). The
identity was also checked numerically on non-ellipsoidal profiles (§4.4).

**Fix.**

- §2 Remark (1): replace it by the following. "(1) Prop. 2.1 is known in substance. For n ≥ 5, AK15 Lemma 5.2 computes
  ψ_IK″(0) = −(n−4)∫₀^∞ψ_K^{n−1}t²dt; under (BP5) (IK = C K°, h_K = C/ρ_IK) this is exactly the coefficient r_e, and AK15
  Lemma 5.2 even gives h_K ∈ C²(0, π). AK15 Theorem 5.4 (IK strictly convex at the equator) gives (a). The proof here is a
  short self-contained derivation from Paper 95 Lemma 3.1; it avoids AK15 Theorem 3.5, which is the result Paper 95 uses."
- §7: in the AK15 bullet, replace "It does not treat (BP5) … through the explicit coefficient r_e." by "It does not treat
  (BP5), but its Lemma 5.2 and Theorem 5.4 contain Prop. 2.1 in substance (see §2 Remark (1))". In the list "the
  following are new", delete "the equatorial coefficient r_e as a moment ratio (n ≥ 5)".
- §8 ledger, row P2.1: replace "strict convexity without AK15" by "strict convexity; known in substance (AK15 Lemma 5.2,
  Thm 5.4); self-contained proof".
- §8 "Secondary results": replace "With Theorem B (strict convexity, here without AK15)" by "With Theorem B (strict
  convexity; for n = 5 also AK15 Thm 5.4)", and credit r_e for n = 5 to AK15 Lemma 5.2.

### F2 (MODERATE, citation and hypothesis): Theorem 5.7

I checked Coddington–Levinson, *Theory of Ordinary Differential Equations*, Ch. 13 §4 "Conditional stability", book
pp. 329–339.

- **Theorem 4.1 (p. 330), the stable manifold theorem.**
  - Hypotheses: f is continuous with f(t,0) = 0, and |f(t,x) − f(t,x̃)| ≤ ε|x − x̃| near 0 for large t (condition (4.2)).
    A is real with k eigenvalues of negative real part and n − k of positive real part.
  - Conclusions: there is a k-dimensional manifold S whose solutions tend to 0, with the bound
    |x(t)| < 2K|a|e^{−α(t−t₀)} ((4.12)). There is an η > 0 such that a solution not on S at t₀ cannot stay in |x| ≤ η.
    Theorem 4.2 adds that S is C¹ when f is C¹.
- **Theorem 4.3 (p. 335).**
  - Hypotheses: φ is a solution with **limsup_{t→∞} t⁻¹ log|φ(t)| = b < 0**, and |f(t,x)| ≤ ε|x| near 0 for every ε.
  - Conclusion: b equals the real part of a stable eigenvalue, or φ ≡ 0.
- **Theorem 4.5 (p. 338).**
  - Hypotheses: those of Theorem 4.3, plus f = O(|x|^{1+Δ}).
  - Conclusion: φ(t) = ψ(t) + O(e^{(b−δ)t}) with ψ = Σ_{Re λ_j = b} Q_j(t)e^{λ_j t}, where the Q_j are polynomial vectors,
    not all zero.

T5.7 quotes "x(τ) → 0 ⇒ lim τ⁻¹log|x| = Re λ" as if it were in C–L §4, and its proof never checks that the decay is
exponential.

**Fix** (all hypotheses hold here):

- Statement bracket: replace it by "[proved, using Coddington–Levinson, Theory of ODEs, Ch. 13, Theorems 4.1, 4.3 and
  4.5; hypotheses checked in the proof]".
- Proof: replace "Otherwise Perron gives … (Levels slower than μ must have zero coefficient. Faster levels and the
  unstable part are O(e^{(μ−η)τ}).)" by the following. "Otherwise: the phase-space system x′ = Ax + f(x) is polynomial,
  with f(0) = 0 and Df(0) = 0. The eigenvalues of A are −ν/2 over the roots ν of Q_k, and none is purely imaginary by
  hypothesis. So by C–L Thm 4.1, the orbit, which converges to 0 (Prop. 5.5), lies on the stable manifold for large τ
  and decays exponentially (C–L (4.12)). Hence b := limsup τ⁻¹log|x(τ)| < 0. By C–L Thm 4.3, b = μ := Re λ for an
  eigenvalue λ with Re λ < 0. By C–L Thm 4.5 (f = O(|x|²)), x(τ) = ψ(τ) + O(e^{(μ−η)τ}) for some η > 0, where
  ψ = Σ_{Re λ_j = μ} Q_j(τ)e^{λ_jτ} ≢ 0 solves x′ = Ax. By Prop. 5.5, μ ≥ −1."
- §8 ledger, row T5.7: replace the tag by "[proved] (C–L Ch. 13 Thms 4.1, 4.3, 4.5, hypotheses checked)".

The rest of the proof is correct as written; I checked the case split and the trigonometric-polynomial argument.

- **μ = −1.** Re ν = 2 only at the simple root 2, so ψ lies on the ellipse line, b(s) has a limit, and T5.4 applies.
- **μ > −1.** The real roots other than 2 are < −1, so the eigenvalues with real part μ ∈ (−1, 0) are non-real. The
  u-component of ψ is e^{μτ} times a nonzero mean-zero trigonometric polynomial, which is ≥ ε₀ > 0 on a set of positive
  density. That gives b → −∞ along a sequence, contradicting b ≥ −R⁻².

### F3 (MODERATE, attribution): Lemma 1.1, Prop. 1.2, §7

- **The inversion is classical.** Alfonseca 2010 (M. A. Alfonseca, *An extension of a result by Lonke to intersection
  bodies*, J. Math. Anal. Appl. 371 (2010) 146–157), eq. (8), credited there to Gardner, *Geometric Tomography* (2nd ed.,
  2006), Cor. C.2.11, inverts the section function of a body of revolution in every dimension:
  ρ_L(arccos t)^{n−1} = c·t((1/t)d/dt)^{n−2}∫₀^t ρ_IL(arcsin x)x^{n−2}(t²−x²)^{(n−4)/2}dx.
- **Its even-n case is the constructor's.** For n = 2k+2, (n−4)/2 = k−1 is an integer. Applying (1/t)d/dt k times
  collapses the integral to 2^{k−1}(k−1)! t^{n−3}ρ_IL(arcsin t). The formula becomes ρ_L^{n−1} = c′·t((1/t)d/dt)^k[t^{n−3}A],
  i.e. Paper 95 Lemma `lem:even` and the constructor's D_kI_k = (k−1)!g, since D_k = 2^{1−k}s((1/s)d/ds)^k.
- **The regularity is in substance known.** Alfonseca 2010 Proposition 8 with m = 0 says that for even n, ρ_IL is
  C^{n/2−1} on (0, π/2) and C^{n−2} at π/2. With h_K = C/ρ_IK this is the regularity statement of Prop. 1.2, proved by the
  same derivative count as the constructor's Riemann–Liouville argument.
- **Lemma 1.1 is a classical identity.** It is the commutation rule (d/dt)(t^aF) = t^{a−1}(δ+a)F for the Euler operator,
  applied k times.

**Fix.**

- Add to Prop. 1.2: "The inversion D_kI_k = (k−1)!g is the even-n case of the classical inversion formula (Gardner,
  Geometric Tomography, Cor. C.2.11; Alfonseca 2010, eq. (8); Paper 95 Lemma 3.3). The regularity H ∈ C^k(0,1] is in
  substance Alfonseca 2010 Prop. 8 (m = 0) combined with h = C/ρ_IK."
- In §7, replace "the Euler factorization of D_k and the Euler form (1.1)" by "the Euler form (1.1) as a reformulation of
  the classical inversion formula".

### F4 (MINOR): Prop. 1.2, converse

The proof of the converse reads "D_k[(k−1)!I_k/C′ − s^{2k−1}/H] = 0". Since D_kI_k = (k−1)!g and
(k−1)!g = 2C′P_k(δ)[1/H] = C′D_k[s^{2k−1}/H], the correct bracket is **D_k[I_k/C′ − s^{2k−1}/H] = 0**; the factor (k−1)!
must be deleted. The rest of the argument is unchanged and correct: ker D_k on (0,1] is span{1, s², …, s^{2k−2}}, and
both terms are O(s^{2k−1}).

### F5 (MINOR): Remark 3.4, display (3.1)

§0 writes ρ as a function of the angle ψ with the axis, with g(z) = ρ(arccos z)^{n−1}. Display (3.1) writes
μ_j = ∫₀¹ρ(arcsin z)^{n−1}(1−z²)^{j−1}dz = ∫₀^{π/2}ρ(φ)^{n−1}cos^{2j−1}φ dφ, which is correct only if φ is read as the
elevation. **Fix:** write μ_j = ∫₀¹ρ(arccos z)^{n−1}(1−z²)^{j−1}dz = ∫₀^{π/2}ρ(ψ)^{n−1}sin^{2j−1}ψ dψ, with ψ the angle with
the axis as in §0. For j = 1 this is the ∫ρ⁵ sin ψ dψ of Prop. 2.1 and §9.

### F6 (MINOR): Prop. 5.5, last sentence of the statement

"The only other real root is < −1" is false as an existence claim for odd k. For example, Q₁ = ν − 2 has no other root,
and Q₃ has the roots 2 and (−11 ± i√59)/2.

**Fix:** "Every other real root is < −1 (proof as given). For even k there is at least one, since Q_k(−1) < 0 and
Q_k(−∞) = +∞. By exact Sturm counts, for k ≤ 60 there is exactly one when k is even and none when k is odd
(`code_hostile_B/roots_check.txt`, column (D))." Only "every other real root is < −1" is used later (in T5.7).

### F7 (MINOR): Remark 4.2, the sentence "So a linear free solution that is not elliptic continues … blows up at the polar normal."

This sentence is not proved, and it cannot be read off the indicial roots for two reasons:

1. At x = 1 the exponents 0, …, k−1 differ by integers, so the local solutions with these exponents may contain
   logarithms. "Not blowing up" therefore has to mean "bounded", not "analytic".
2. Suppose A is analytic at 0 and bounded at 1, and put C := −λ⁻¹P_k(−(1−x)∂)A. One still has to show that (A, C)
   satisfies the connection condition C(x) = A(1−x) before Remark 3.6 can be applied. The involution
   (A(x), C(x)) ↦ (C(1−x), A(1−x)) preserves the system, and the antisymmetric part needs a separate argument.

**Fix:** tag this sentence [heuristic], or add a proof along these lines. The numerical statements of Remark 4.2
(`check_linear.txt`) and the Fuchsian computations are correct.

### F8 (MINOR): Theorem 5.7, Jordan blocks

The μ > −1 case writes the u-component as e^{μτ}Σ_jRe(q_j(τ)e^{iω_jτ}). If some q_j is a polynomial of degree d ≥ 1, the
argument must divide by τ^d, where d is the maximal degree; the leading part is again a nonzero trigonometric polynomial
with no constant term, so nothing else changes. **Fix:** add this sentence, or note that for k ≤ 60 all roots of Q_k are
simple (exact gcd(Q_k, Q_k′) = 1, `roots_check.txt` column (C)), so that the q_j are constants.

### F9 (MINOR, optional): Theorem 5.4

The proof treats b₀ as finite. The statement also holds for limits in [−∞, ∞]: b₀ = −∞ is impossible since b ≥ −R⁻²,
and b₀ = +∞ is excluded by the infimum case of the same argument, since b then attains its minimum on (0, s₁].
**Fix (optional):** add "(b₀ ∈ [−∞, ∞]; both infinite values are impossible)".

### F10 (MINOR, optional): Prop. 2.2, wording

In Prop. 2.2, r_e denotes 1/κ_e. For n ≥ 5 this is the r_e of Prop. 2.1, by Prop. 2.1(b). **Fix (optional):** write "the
curvature radii r_e = 1/κ_e and r_p = 1/κ_p satisfy r_er_p = RZ".

### F11 (MINOR, optional): §9

"the last form requires h ∈ C² at the equatorial normal". For n ≥ 5 this holds automatically, since AK15 Lemma 5.2 gives
ρ_IK ∈ C²(0, π) and h = C/ρ_IK. **Fix (optional):** say so.

### Points attacked and found correct (no fix needed)

- **P2.1.** A = c_n s^{3−n}J_p with p = (n−4)/2, and Lemma 2.0 gives A′(1)/A(1) = (3−n) + (n−4)μ′/μ. With H = C/A,
  H′(1) = R − r_e, and r_e > 0 because (1−z²)^{p−1} > (1−z²)^p on (0,1). The expansion follows from s = cos β.
  - A ridge would give h ≡ R cos β near β = 0, contradicting r_e > 0.
  - `cor:rev` then gives that all faces are points.
  - `lem:curv` applies in (b) because F(M, e₁) is a point; κ = 0 would make (h − R cos β)/β² → ∞.
  - For n = 6, μ₂ = (2/3)R⁴Z and (2.1) reads μ₁ = ⅓R²Z(2R²+Z²); both checked.
- **P2.2.** The hypotheses are used exactly where needed.
  - Twice differentiability at (R, 0) gives g(z) = R^{n−1}(1 + ((n−1)/2)(1−Rκ_e)z²) + o(z²), uniformly in the
    integral. The moment ratio is ∫x²w/∫w = B(3/2,(n−2)/2)/B(1/2,(n−2)/2) = 1/(n−1), also for n = 3.
  - The face argument is correct: a horizontal top segment of half-length r₀ > 0 gives h ≥ Z cos α + r₀ sin α.
  - Twice differentiability at (0, Z) is needed only for r_er_p = RZ, and `lem:curv` (rotated) excludes κ_p = 0.
- **L3.1, T3.2.**
  - In (ii), δ = −(1−q)d/dq lowers the q-degree by at most one, and δ^k q^{m+k} has q^m-coefficient (−1)^k(m+k)!/m!. So
    the E_{m+k}-coefficient of [P_k(δ)(1/H_eq)]_{2m} is −(−1)^k(m+k)!/(m!R²).
  - In (i), β_{k,j} = (k−1)!/(2P_k(j)) = ∫₀¹x^{2j}(1−x²)^{k−1}dx, and β_{k,1}/β_k = 1/(2k+1) = 1/(n−1).
  - The solving order uses each relation exactly once, so the free data are E₁..E_{k−1}.
  - (c): P₁ = −(Z/2)(1 − R/r_e), hence r_p = RZ/r_e.
- **L5.2.** The analytic-continuation argument is correct. An alternative that needs no continuation: substituting
  x = y/√(1+c−cy²) gives, for every c > −1, ∫₀¹(1−x²)^p(1+cx²)^{−p−3/2}dx = β_p(1+c)^{−1/2}. This is T[u_b] = u_b with
  c = bR²s², including b < −R⁻² (checked numerically, §4.4).
- **L5.3.** v = u_{b(s₁)} is defined on [0, s₁] because R⁻² + b(s₁)s² ≥ min(R⁻², u(s₁)⁻²) > 0.
  - Strictness: u ≥ v on [0, s₁] with u ≠ v on an open set, and w > 0 on (0,1), give T[u](s₁) > T[v](s₁).
  - The support-line bound: ρ cos φ ≤ R, so u²(1−s²) ≤ R², so b ≥ −R⁻², using h(e₁) = R by the symmetry in e_n^⊥.
- **T5.4.** The extension b(0) = b₀ makes b continuous on [0, s₁], and the maximum is not at 0 when b(s₁) > b₀.
  - The twice-differentiable case gives b₀ = −(1−Rκ_e)/R².
- **P5.5.**
  - (5.1) follows from (1.1) with β_k = (k−1)!/(2P_k(0)).
  - The recursion δĨ_j = (j−1)Ĩ_{j−1} − (j−½)Ĩ_j is used only for j ≥ 2.
  - The convergence argument (linear in G, zero on constants) is correct.
  - The root-location argument |∏(ν+2j+1)| ≥ ∏(Re ν+2j+1) for Re ν ≥ −1 is correct.
- **T5.6.** Hypotheses of C–L Thm 4.1 and 4.2:
  - Under RC_k the equilibrium is hyperbolic, with one τ-eigenvalue −1 and k−1 with positive real part.
  - The phase-space field is polynomial with zero linear part.
  - The two ellipse orbits (b > 0 and b < 0) are single orbits, because u_b(s) = u_{±1}(√|b|s) is a τ-shift. They have
    opposite signs of u − R, so they fill both branches of the one-dimensional stable manifold.

## 4. Numerics

### 4.1 Reruns of `code_B/` (copies in `/tmp/rerun_B`)

| script | output md5 (rerun = stored) | time |
|---|---|---|
| `check_basic.py` | `7aa84b23d04567cbcb01f070d321c05c` = stored | 0.9 s |
| `check_endpoints.py` | `bd3878cb487a3e6902e8b8de16f87972` = stored | 1.4 s |
| `check_linear.py` | `3c37dea96db3448b9b0fdb190f71df65` = stored | 1.0 s |
| `jets_even.py 28 1 2 3 4` | `262b1b728314dae0969f0c01241e752d` = stored | 34.3 s |
| `radon_roots.py` | `ac1c99a2a23482f8182a3e031b4e20be` = stored | 15.3 s |

All five outputs are byte-identical to the stored files. I also read the code. The Routh array in `radon_roots.py` returns
"undecided" on a zero pivot or zero row, and its count logic is correct.

### 4.2 Independent root check: `code_hostile_B/roots_check.py` → `roots_check.txt` (k ≤ 60, 5 min 51 s)

It shares no code with `radon_roots.py` and uses five methods:

- **(A)** The exact number of roots with Re ν > 0, by the Routh–Hurwitz theorem in Cauchy-index form. With
  Q_k(iy) = U(y) + iV(y), the count is n_R = (d + I(V/U))/2 for even d and (d − I(U/V))/2 for odd d, with the index
  computed from exact rational Sturm sequences. The last Sturm remainder is gcd(U, V), so the same run decides exactly
  whether Q_k has a root on the imaginary axis.
- **(B)** A rigorous inclusion of every root. Multiprecision approximations z_i are converted to exact Gaussian rationals,
  and W_i = Q(z_i)/∏_{j≠i}(z_i−z_j) is computed exactly. By Gerschgorin's theorem applied to diag(z_i) − W·1ᵀ, each root
  lies in a disc |z − z_i| ≤ d|W_i|, and disjoint discs contain one root each.
- **(C)** The exact degree of gcd(Q_k, Q_k′).
- **(D)** Exact Sturm counts of real roots on (−∞, −1] and (−1, ∞).
- **(E)** The number Θ_k of §5 Remark (2) to 50 digits, and its distance to 2πℤ.

Results for every k ≤ 60:

- **RC_k holds exactly for k = 1, …, 11 and fails for every 12 ≤ k ≤ 60.** The number of roots with Re ν > 0 is 1 for
  k ≤ 11, 3 for 12 ≤ k ≤ 55, and 5 for 56 ≤ k ≤ 60. (A) and (B) agree for every k.
- **No purely imaginary root for any k ≤ 60**: gcd(U, V) = 1 exactly. Independently, dist(Θ_k, 2πℤ) ≥ 0.0186, with the
  minimum at k = 12; the next smallest values are 0.0431 at k = 56 and 0.0462 at k = 55. Θ_k passes 2π between k = 11
  and 12 and 4π between k = 55 and 56, exactly where the first and second pairs cross.
- **All roots are simple** (gcd(Q_k, Q_k′) = 1).
- **Certified inclusions.** All discs are disjoint, no sign is undecided, and the largest radius is 8.6·10⁻⁷¹. The
  certified lower bound on min |Re ν| is 0.0113, at k = 12; the next smallest are 0.0126 at k = 56 and 0.0136 at k = 55.
- **Real roots.** Exactly one in (−1, ∞), namely ν = 2. In (−∞, −1], one for even k and none for odd k.

| k | n | #Re ν > 0 (exact) | gcd(U,V) | gcd(Q,Q′) | largest Re among roots ≠ 2 | certified min Re-distance to iℝ | dist(Θ_k, 2πℤ) | RC_k |
|---|---|---|---|---|---|---|---|---|
| 1 | 4 | 1 | 1 | 1 | — | 2 | 1.231 | yes |
| 2 | 6 | 1 | 1 | 1 | −6 | 2 | 2.096 | yes |
| 3 | 8 | 1 | 1 | 1 | −5.5 (pair (−11 ± i√59)/2) | 2 | 2.782 | yes |
| 4 | 10 | 1 | 1 | 1 | −4.0 | 2 | 2.925 | yes |
| 5 | 12 | 1 | 1 | 1 | −2.8506 | 2 | 2.425 | yes |
| 6 | 14 | 1 | 1 | 1 | −2.0321 | 2 | 1.980 | yes |
| 7 | 16 | 1 | 1 | 1 | −1.4388 | 1.4388 | 1.578 | yes |
| 8 | 18 | 1 | 1 | 1 | −0.9955 | 0.9955 | 1.211 | yes |
| 9 | 20 | 1 | 1 | 1 | −0.6544 | 0.6544 | 0.871 | yes |
| 10 | 22 | 1 | 1 | 1 | −0.3851 | 0.3851 | 0.555 | yes |
| 11 | 24 | 1 | 1 | 1 | −0.167638 (pair −0.167638 ± 4.946658i) | 0.1676 | 0.2598 | yes |
| 12 | 26 | 3 | 1 | 1 | +0.011265 (pair 0.0112647 ± 4.835913i) | 0.0113 | 0.0186 | no |
| 13 | 28 | 3 | 1 | 1 | +0.160854 | 0.1609 | 0.2818 | no |
| 14 | 30 | 3 | 1 | 1 | +0.287687 | 0.2877 | 0.5316 | no |
| 30 | 62 | 3 | 1 | 1 | +1.130510 | 1.1305 | 2.834 | no |
| 55 | 112 | 3 | 1 | 1 | +1.454418 (second pair at −0.013617 ± 6.587584i) | 0.0136 | 0.0462 | no |
| 56 | 114 | 5 | 1 | 1 | +1.461438 (second pair at +0.012591 ± 6.559800i) | 0.0126 | 0.0431 | no |
| 60 | 122 | 5 | 1 | 1 | +1.487264 | 0.1090 | 0.3887 | no |

The constructor's quoted values all agree:

- k = 2: roots {2, −6};
- k = 3: roots {2, (−11 ± i√59)/2};
- k = 11: second-largest real part −0.168;
- k = 12: the pair 0.0113 ± 4.836i;
- the second pair crosses at k = 56.

### 4.3 Independent jet check: `code_hostile_B/jets_graph.py` → `jets_graph.txt` (7 s)

The check is independent of `jets_even.py` in three ways:

- The unknowns are the coefficients of the two **meridian graphs**, X(y) = R + Σa_jy^{2j} at the equator and
  Y(x) = Z + Σb_jx^{2j} at the pole, instead of support coefficients.
- The Legendre maps are computed from the graphs by re-expansion, with no series reversion.
- Relation (ii) is used in the **D_k form**, (k−1)!p_m = [2C′(−1)^k√(1−q)(d/dq)^k((1−q)^{k−1/2}/H_eq(q))]_{q^m}, instead
  of through P_k(δ). Relation (i) is used as e_jB_j = C′[1/H_pole]_{2j} with B_j = ∫₀¹x^{2j}(1−x²)^{k−1}dx.

Each unknown was found from two evaluations and checked to enter affinely with a third. All arithmetic is exact
rational. The cases were k = 1, 2, 3, 4 and (R, Z) ∈ {(1, 3/5), (2, 7/3)}, at orders up to 7 (k ≤ 3) and 6 (k = 4).

- **k = 1 (n = 4).** There are no free data, and the recursion closes to the graphs of E_{R,Z}. This is Paper 95 Thm C(c).
- **k = 2, 3, 4.** Ellipse free data reproduce the graphs of E_{R,Z} exactly. Changing E₁ by +1/10 gives a formal (BP5)
  pair with every relation satisfied to the order computed, nonzero pivots throughout, triangularity confirmed, and a
  meridian different from the ellipse. For k = 3, perturbing both free data (E₁ − 1/20, E₂ + 3/100) also gives a
  consistent pair, so the free data form a two-parameter family.
- **The constructor's exact numbers are reproduced digit for digit.**
  - k = 2, (1, 3/5), E₁ = −11/50: E₂..E₄ = 28/625, 13077/125000, 1292511/8750000.
  - k = 2, (2, 7/3): E₂..E₄ = 20543/129600, 17789939/46656000, 36955215163/67184640000.
  - k = 3, both pairs (R, Z): E₀..E₅ as in `jets_even.txt`.
- **r_e r_p = RZ holds exactly in the formal pairs.** For (1, 3/5): r_e = 14/25, r_p = 15/14. For (2, 7/3): r_e = 263/90,
  r_p = 420/263.

### 4.4 Further checks: `code_hostile_B/misc_checks.py` → `misc_checks.txt` (1.3 s, 40-digit tanh–sinh quadrature)

- **(a)** Closed form behind L5.2: ∫₀¹(1−x²)^p(1+cx²)^{−p−3/2}dx = β_p(1+c)^{−1/2}, for n = 3..12 and
  c ∈ {−0.99, −0.9, −0.5, 0.25, 1, 3, 20}. The maximum relative error is 6·10⁻²².
- **(b)** Lemma 2.0 / P2.1 identity A′(1)/A(1) = (3−n) + (n−4)μ′/μ, for n = 5..10, on the superellipse
  x⁴ + (y/0.7)⁴ = 1 and on g = 1 + |z|^{1/2} + 0.3z² (not from a body). Differences are 10⁻²² (n = 5, singular weight)
  to 10⁻⁴¹, using a one-sided numerical derivative.
- **(c)** P2.2: (A(s)/A(0) − 1)/s² tends to ½(1−Rκ_e) at rate s², for n = 3, 4, 5, 6, 8, on the ellipse
  (κ_e = R/Z²) and the superellipse (κ_e = 0).
- **(d)** R3.6: for n = 3..30 and m = 0..40, 1 + (n−1)λ_{2m} vanishes only at m = 1.

## 5. Novelty

**Search.** I looked at the following, and found nothing beyond the items below:

- AK15, both the published version and arXiv:1304.3359;
- Alfonseca 2010 (arXiv:1303.3880);
- ANRY21 (Adv. Math. 390, arXiv:2101.08384);
- the papers on "unit ball homothetic to its Busemann isoperimetrix", which is (BP5) in Minkowski-geometry language:
  Martini–Mustafaev, J. Inequal. Appl. 2010, and Colloq. Math. 127 (2012) 133–142, whose Theorem 8 excludes double cones;
  Mustafaev, Math. Inequal. Appl. 25 (2022) 903–911, which calls the Busemann-measure question open for d ≥ 3;
- recent preprints on Busemann–Petty-type problems (arXiv:2608.29505, arXiv:2608.05621), which are not relevant;
- searches for Radon curves as meridians of bodies of revolution, which found nothing.

None of these treats (BP5) for bodies of revolution in dimension ≥ 5, the formal jet count, or Radon meridians in
dimension ≥ 3.

| result | label | source / comment |
|---|---|---|
| L1.1 | KNOWN | classical Euler-operator identity |
| P1.2: inversion D_kI_k = (k−1)!g | KNOWN | Gardner, Geometric Tomography, Cor. C.2.11; Alfonseca 2010 eq. (8); = Paper 95 `lem:even` |
| P1.2: regularity H ∈ C^k(0,1] | KNOWN IN SUBSTANCE | Alfonseca 2010 Prop. 8 (m = 0) + h = C/ρ_IK |
| P1.2: Euler form (1.1), converse | NEW AS FAR AS WE CAN TELL | routine reformulation |
| L2.0 | KNOWN | elementary (also inside the proof of AK15 Lemma 5.2) |
| P2.1: r_e = (n−4)R(μ′/μ−1), n ≥ 5 (incl. n = 5) | KNOWN IN SUBSTANCE | AK15 Lemma 5.2 + (BP5) |
| P2.1(a): no ridge, strict convexity, n ≥ 5 | KNOWN IN SUBSTANCE | AK15 Thm 5.4 (and Thm 3.5) + (BP5); first-pass audit already said so |
| P2.1(b), (c), (2.1) | NEW AS FAR AS WE CAN TELL | immediate corollaries |
| P2.2: polar expansion | NEW AS FAR AS WE CAN TELL | elementary; the qualitative statement "IK at the axis behaves like K at the equator" is AK15 Remark 5.3 |
| r_e r_p = RZ (n ≥ 3) | NEW AS FAR AS WE CAN TELL | — |
| C2.3 | NEW AS FAR AS WE CAN TELL | — |
| T3.2 (formal jet space ≅ ℝ^{k−1}, pivots, non-ellipse formal pairs) | NEW AS FAR AS WE CAN TELL | proves the count predicted without proof in Paper 95 Remark `rem:stops`(2) |
| C3.3, R3.4, T4.1(a)(b) | NEW AS FAR AS WE CAN TELL | — |
| R3.5 | KNOWN | GL(n)-invariance |
| R3.6 | KNOWN IN SUBSTANCE | ANRY21 (same multipliers λ_{2m}) |
| R4.2 | NEW AS FAR AS WE CAN TELL | partly heuristic (F7) |
| L5.1–L5.3, P5.5 | NEW AS FAR AS WE CAN TELL | — |
| T5.4 (Radon + lim b ⇒ ellipsoid, every n ≥ 3, incl. n = 5) | NEW AS FAR AS WE CAN TELL | n = 2 is the classical Radon-curve case; n = 4 is Paper 95 Thm C(e) |
| T5.6, T5.7 (Radon ⇒ ellipsoid, even n ≤ 122, no regularity) | NEW AS FAR AS WE CAN TELL | — |

## 6. Consolidated list of fixes

1. (F1, SERIOUS, attribution) §2 Remark (1), §7 AK15 bullet and novelty list, §8 ledger row P2.1, §8 "Secondary results":
   credit AK15 Lemma 5.2 and Theorem 5.4 for the r_e formula and for strict convexity when n ≥ 5. Exact replacement text
   is in F1.
2. (F2, MODERATE) T5.7: replace the Perron citation and the first part of the proof by the chain C–L Ch. 13
   Thm 4.1 → (4.12) → Thm 4.3 → Thm 4.5. Exact text is in F2; update ledger row T5.7.
3. (F3, MODERATE, attribution) Prop. 1.2 and §7: credit Gardner GT Cor. C.2.11 and Alfonseca 2010 eq. (8) for the
   inversion, Alfonseca 2010 Prop. 8 for the regularity, and call Lemma 1.1 classical.
4. (F4, MINOR) Prop. 1.2 converse: D_k[I_k/C′ − s^{2k−1}/H] = 0, without the factor (k−1)!.
5. (F5, MINOR) (3.1): μ_j = ∫₀¹ρ(arccos z)^{n−1}(1−z²)^{j−1}dz = ∫₀^{π/2}ρ(ψ)^{n−1}sin^{2j−1}ψ dψ.
6. (F6, MINOR) Prop. 5.5: "Every other real root is < −1 (for k ≤ 60: exactly one for even k, none for odd k)."
7. (F7, MINOR) Remark 4.2: tag the "blows up at the polar normal" sentence [heuristic], or prove it.
8. (F8, MINOR) T5.7, case μ > −1: divide by τ^d for Jordan blocks, or cite that the roots are simple for k ≤ 60.
9. (F9–F11, optional) T5.4: b₀ ∈ [−∞, ∞]. P2.2: r_e = 1/κ_e. §9: for n ≥ 5, h ∈ C² at the equator by AK15 Lemma 5.2.
10. (optional) T5.7: "the exact gcd test for k ≤ 30" can become "for k ≤ 60" (`code_hostile_B/roots_check.txt`).

## 7. For the coordinator

1. **Novelty downgrade of Prop. 2.1 (F1).** The r_e formula and "strict convexity for n ≥ 5" should be credited to AK15
   (Lemma 5.2, Theorem 5.4) wherever they are reported. The genuinely new content of `constructor_B.md` is r_er_p = RZ,
   Theorem 3.2, the §5 Radon results, and the reduction of the open case to the k−1 moment identities (3.1).
2. **Out of scope, but found here: Paper 95.** `main.tex` line 154 lists Lemma `lem:even` among the results that are "new
   as far as we can tell". It is the even-n case of the classical inversion formula (Gardner, Geometric Tomography,
   Cor. C.2.11; Alfonseca 2010 eq. (8)), so its label should become KNOWN IN SUBSTANCE, with these citations. Paper 95's
   Theorem B for n ≥ 5 could also cite AK15 Theorem 5.4, which is the star-body result proved directly at the equator,
   instead of or alongside Theorem 3.5. The coordinator must decide whether to correct Paper 95.
3. **Tag of T5.7.** With the corrected citation chain (F2), T5.7 is proved from classical theorems whose hypotheses I
   checked in the book. I recommend the tag [proved]. The coordinator decides whether to keep "modulo a cited theorem".
4. **Blind reconstruction.** Not read; the comparison is for the coordinator.

## 8. Produced files (md5)

| file | md5 |
|---|---|
| `code_hostile_B/roots_check.py` | `bfb6ce41b84bfa66810882df9717bbdc` |
| `code_hostile_B/roots_check.txt` (14 kB) | `d9ec055fd5b4a339b9d95f68d91eaa1a` |
| `code_hostile_B/roots_check.time` | `7c0e315b68e98cd922bc0cb4eefb0828` |
| `code_hostile_B/jets_graph.py` | `2b85fb28c805b23ad746bb2a7d53303b` |
| `code_hostile_B/jets_graph.txt` (6 kB) | `49b10927a7202f0f36fa6ca3a3d15cd5` |
| `code_hostile_B/jets_graph.time` | `e128c1c37ace0fb59b4b74c06d3c1867` |
| `code_hostile_B/misc_checks.py` | `c2bd30c50045161bb5d13e8f67020a03` |
| `code_hostile_B/misc_checks.txt` (3 kB) | `bfd706fe5ad0bdb29a3ee0631b67a847` |
| `code_hostile_B/misc_checks.time` | `6411231e080788085d7b6486dc9c1ce1` |

Run commands (from `code_hostile_B/`): `python3 roots_check.py 60 > roots_check.txt` (5 min 51 s),
`python3 jets_graph.py > jets_graph.txt` (7 s), `python3 misc_checks.py > misc_checks.txt` (1.3 s).
