# AUDIT — reflectionless-products (P111-Q2 / N060)

Framing (from NOTE §1): JNRT (TeX l. 514) list examples (m_d, one hyperplane, equally spaced hyperplanes with equal weights) and call a full description
"an interesting open problem"; they do not conjecture completeness. The "conjectural list" in `catalog/papers/P111.md` and `catalog/openness/B_riesz.md`
(P111-Q2) is the catalogue's inference, refuted below (to be corrected in the catalogue wording once verified).

## Claims under audit (constructor A, finished 2026-12-08 07:29 PT; `constructor_A.md`)
Theorem R (reduction of product measures m_{d−1} ⊗ ν to 1D reflectionless measures for k(t) = sign(t)|t|^{−β}, β = s−d+1); toolbox (pointwise criterion,
equilibrium equations for discrete ν, weak limits); Proposition 3.1 / Corollary 3.2 (two-weight lattices of hyperplanes are reflectionless); Theorem 3.3
(explicit non-equally-spaced 3-periodic family); Theorem 3.4 (N-periodic reflectionless configurations near the lattice form (N+1)-dimensional real-analytic
families: no finite list even among product measures); Proposition 4.1 (finite ν with ∫|t|^{1−β}dν < ∞ ⇒ single atom; product measures in a slab are a single
hyperplane); Proposition 5.1 (zero field on the support but not reflectionless); Proposition 6.3 (periodic with constant field a.e. ⇒ Lebesgue); numerical:
mixed slab + hyperplane configurations (Prop. 6.2). Open: one-sided support ⇒ single atom; full support ⇒ Lebesgue in general; gap structure.

## Launched (2026-12-08 07:31 PT)
- Hostile audit (all claims + framing + literature): bc-bedde563… → `audit_hostile.md`.
- Blind reconstruction, level 1 (H1 = Theorem R, H2 = Prop. 3.1/Cor. 3.2, H3 = Thm 3.3, H4 = Thm 3.4, H5 = Prop. 4.1, H6 = Prop. 5.1, H7 = Prop. 6.3):
  bc-9067f3a7… → `blind_reconstruction.md`.

## Blind reconstruction, level 1 (bc-9067f3a7…, `blind_reconstruction.md`), finished 2026-12-08 07:55 PT — recorded by the coordinator
All seven claims **VALID** with complete own proofs (numerics evidence only): H1 (Theorem R; c_{d,s} correct; the other components vanish, including
interactions within one hyperplane when ν has atoms); H2 (Prop. 3.1 / Cor. 3.2); H3 (Thm 3.3); H4 (Thm 3.4; the Jacobian in the position variables has full
rank N−1; for N ≥ 3 the equally spaced members form a subspace of dimension ≤ N−1); H5 (Prop. 4.1) VALID and stronger — the hypothesis ∫|t|^{1−β}dν < ∞ is not
needed (test with bounded clamps of t; the integrand has a fixed sign); H6 (Prop. 5.1; ℓ_ν(g) = Θg(0) for every admissible g); H7 (Prop. 6.3; the extra
integrability holds automatically). Nothing corrected.
Status: blind passed.

## Hostile audit (bc-bedde563…, `audit_hostile.md`), finished 2026-12-08 08:09 PT — recorded by the coordinator
Nothing invalid; **overall VALID WITH FIXES** (wording/citation only). VALID: Lemmas 1.0–1.1′, Prop. 1.2, **Theorem R**; Lemmas 2.0–2.5, Cor. 2.3; Prop. 3.1,
Cor. 3.2; **Theorems 3.3–3.4** and Lemma 3.5 (confirmed numerically); **Props. 4.1, 5.1** (Θ matched by brute force); Lemma 6.1. VALID WITH FIXES: Cor. 3.6
(state "no finite list" precisely), Lemma 6.4 (Getoor citation correct), Prop. 6.3. Prop. 6.2 numerical only (its open statement (P) follows from Dyda 2012).
Framing: accurate if it says the catalogue's list is incomplete (JNRT conjectured nothing). Novelty: the unequal-gap periodic families are new in this
literature but elementary (a Riesz-gas convexity argument even makes Theorem 3.4 global); two-weight lattices are folklore; Props. 4.1 and 5.1 need attribution
to Jaye–Nazarov II. Note: the auditor saw the coordinator's summary of the blind reconstruction in this file only after writing its verdicts (stated in its
report).

## Coordinator's verdict (2026-12-08 08:09 PT)
**VERIFIED (hostile audit + blind reconstruction):** Theorem R (reduction of product measures to 1D reflectionless measures for sign(t)|t|^{−β}), Prop. 3.1 /
Cor. 3.2 (two-weight lattices of hyperplanes — folklore), Theorem 3.3 (explicit non-equally-spaced 3-periodic family), Theorem 3.4 + Cor. 3.6 ((N+1)-parameter
families of N-periodic configurations; no finite list even among product measures), Prop. 4.1 (finite 1D-reflectionless ν is a single atom — by the blind
reconstruction even without the moment condition; attribute the mechanism to JN II), Prop. 5.1 (zero field on the support but not reflectionless), Prop. 6.3.
The catalogue wording ("conjectural list") corrected in `catalog/papers/P111.md` and `catalog/openness/B_riesz.md`. **N060 PARTIAL (modest).**

## Second pass (constructor B, finished 2026-12-08 22:34 PT; `constructor_B.md`, md5 d28618d92f3f1b4e0d7ad4d74e733811, commit 337d10e1)
Target: Problems `prob:halfline`, `prob:mixed`, `prob:full` of the final paper. Claims: **B1** — t_+^{β/2}dt is k-reflectionless, so
(x_d)_+^{(s−d+1)/2}dm_d is reflectionless for R^s and `prob:halfline` has a negative answer (B1u: β/2 is the only reflectionless exponent among
t_+^γ); **B2** — δ_{−1} + c_β t_+^{β/2}(1/(1+t) + (2−β)/(2β))dt (c_β = sin(πβ/2)/π) is reflectionless, so `prob:mixed` has a positive answer;
**B3** — a k-reflectionless ν ≠ 0 on [0, ∞) with ∫^∞ τ^{−β}dν < ∞ is a single atom; **B4** — for every λ > 1 some κ ∈ [β, 1+β) makes the atomic
measure Σ_j λ^{−jκ}δ_{λ^{−j}} reflectionless (in ℝ^d: parallel hyperplanes accumulating at a hyperplane); **B7** — a locally finite ν of restricted
growth whose field is constant Lebesgue-a.e. is c·m_1 (Fall 2016, Thm 1.1). Conjecture B6: half-line growth o(R^{1+β/2}) forces a single atom.
- Blind reconstruction B, level 2 (bc-159c4c59…, `blind_reconstruction_B.md`, md5 20d44a6dd85403d3a85a895ef3c3211d), finished 23:05 PT, from
  `blind_statements_B.md`: R1–R5 all proved analytically, none false. The field of t_+^{β/2} is −2/(2−β) on (0, ∞); β/2 is the only reflectionless
  exponent in (−1, β); the coefficient (2−β)/(2β) in B2 is the only one that works; B3 holds without (H1); in B4, κ ∈ (β, 1+β) (κ = β never works;
  at κ = β/2 the field is constant on the atoms but B3 excludes it); B7 by Fall's theorem and by a Fourier argument. Numerics agree to 20–30 digits.
- Hostile audit B (bc-9eae1533…, `audit_hostile_B.md`, md5 3593ec3520e5049f4a0c2917b94af08a), finished 23:13 PT: no fatal error. B1 VALID (the
  passage to ℝ^d via the paper's Theorem A holds for these growing measures); B2 VALID; B3 VALID WITH FIXES (the summary overclaims that it
  "contains Theorem F"); B4 VALID (intermediate value theorem, continuity and admissibility checked; the direct pairing ≈ 10⁻²³ at κ*); B7 VALID
  (Fall's Thm 1.1 within its hypotheses); B1u, Lemma 5.0, R7b, N4 minor fixes; Prop 5.1 correctly tagged as a sketch. **Serious, attribution
  only:** the identity behind B1 is the classical fact that x_+^σ is σ-harmonic on the half-line (Bucur–Valdinoci, §2.4; Abatangelo–Valdinoci,
  (2.15), with the blow-up proof); it must be credited; the reflectionless reading appears new. No conflict with JNRT (the examples violate
  s-growth), Theorem F or Proposition G.

## Coordinator's verdict, second pass (23:15 PT)
**VERIFIED (hostile audit + blind reconstruction):** **B1** — t_+^{β/2}dt is k-reflectionless; hence the half-space measure (x_d)_+^{(s−d+1)/2}dm_d is
reflectionless for R^s, s ∈ (d−1, d), and a reflectionless product measure supported in a half-space need not be a single hyperplane (the
underlying identity is the classical σ-harmonicity of x_+^σ, to be credited; its reading as a reflectionless measure is new as far as we can
tell); **B2** — an atom plus an explicit density is reflectionless (mixed measures exist); **B3** — half-line + ∫^∞τ^{−β}dν < ∞ ⇒ a single atom;
**B4** — purely atomic half-line examples, i.e. families of parallel hyperplanes with geometric weights accumulating at a hyperplane;
**B7** — a field that is constant Lebesgue-a.e. forces ν = c·m_1. Apply the hostile's fixes (B3 summary; minor items). NEW AS FAR AS WE CAN TELL
apart from the credited identity. **N060 stays PARTIAL (stronger):** the full description (e.g. growth between R^β and R^{1+β/2} on a half-line;
non-product measures) remains open. Paper: version 2 of `paper/reflectionless-products/`.

## Third pass (constructor C, finished 2026-12-09 10:21 PT; `constructor_C.md` version 2)
Target: Problem `prob:nonproduct` and Conjecture `conj:growth` of the final paper (version 2). Claims: **C1** — for every λ > 1 there is exactly one
κ* = κ*(λ) ∈ (κ_H, 1+β), κ_H = (s+2−2d)/2, such that μ_{λ,κ} = Σ_{j∈ℤ} λ^{jκ} σ_{λ^j} (surface measures of concentric spheres) is reflectionless for the
s-Riesz transform; it is rotation invariant, invariant under no non-zero translation, hence not a rigid image of a product measure (Corollary C2);
**C3** — λ ↦ κ*(λ) is continuous, κ* > 1, κ* → 1 (λ ↓ 1), κ* → 1+β (λ → ∞), so every growth exponent in (d, d+β) occurs; **C5** — the atomic
self-similar half-line measures ν_{λ,κ} of Theorem L are never k-reflectionless for κ ∈ (β, 1+β/2]; **C6** — a self-similar half-line measure
(ν(λE) = λ^κ ν(E), 0 < κ < 1+β, (H1) when κ ≥ β) that is k-reflectionless has κ ≥ 1+β/2, with equality only for c t_+^{β/2}dt.
- Hostile audit C (bc-e596f815…, `audit_hostile_C.md`), finished 2026-12-09 10:53 PT: no fatal, no serious issue. Items 1 (sphere field, D(ρ) > 0),
  2 (pointwise criterion ⟺ JNRT definition), 3 (C1, C2), 5 (C5) and 7 (conditional/numerical labels) VALID; 4 (C3) VALID WITH FIXES (m1: Lemma 4.1(b)
  must state |φ^{(m)}(u)| ≤ Cu^{−s−m}, m = 0, 1, 2 — the proof gives it); 6 (C6) VALID WITH FIXES (m3: the summary must carry the (H1) qualifier:
  cells with finitely many atoms, bounded density, or finite β-energy). m2: rename c_β (clash with the paper); m5: annotate the Mellin-quadrature offset
  and the truncated Poisson sums in `code_C/`; m6: credit Kelvin inversion (Lemma 1.3) and the paper's Beta difference / σ-harmonicity of x_+^σ.
  m4 (optional, proof sketch): for κ_D < κ ≤ κ_H the measure is not reflectionless (one-sphere test function and Lemma `lem:local`(a)), so for
  κ_D < κ < 1+β, μ_{λ,κ} is reflectionless iff κ = κ*(λ). Independent numerics reproduce κ*, (4.1), strip positivity and C6. Novelty: provisionally new.
- Blind reconstruction C, level 1 (bc-78cfaa5d…, `blind_reconstruction_C.md`), finished 2026-12-09 11:39 PT, from `blind_statements_C.md`: R1–R4 all
  **proved**, no extra hypothesis. R1: for κ ∈ (κ_H, 1+β), reflectionless ⟺ Σ_λ(κ) = 0 (sum of scaled sphere fields at radius 1), Σ_λ strictly
  decreasing, so the root is unique; Poisson summation gives Σ_λ(1) > 0, so κ* ∈ (1, 1+β); not a rigid image of a product. R2: both limits and every
  exponent a ∈ (d, d+β). R4: an energy identity on Fourier modes and Re M > 0 on (β, 1+β/2] give κ ≥ 1+β/2; at equality all non-zero modes vanish,
  forcing c t_+^{β/2}dt. R3: a corollary of R4. Numerics agree (identities to 10⁻¹⁴ or better); no proof step depends on them.

## Coordinator's verdict, third pass (2026-12-09 11:40 PT)
**VERIFIED (hostile audit + blind reconstruction, level 1):** **C1/C2** — for every λ > 1 there is exactly one κ*(λ) ∈ (κ_H, 1+β) for which the
concentric-sphere measure Σ_j λ^{jκ*} σ_{λ^j} is reflectionless; it is rotation invariant and not a rigid image of a product measure, so
**Problem `prob:nonproduct` has a negative answer: non-product reflectionless measures exist**; **C3** — κ* is continuous with range (1, 1+β), so
every growth exponent in (d, d+β) is that of a rotation-invariant reflectionless measure; **C5** — the exponents of Theorem L lie in (1+β/2, 1+β)
(this makes Remark `rem:L`(b) rigorous); **C6** — Conjecture `conj:growth` holds for self-similar half-line measures with (H1): κ ≥ 1+β/2, with
equality only for c t_+^{β/2}dt. Apply the hostile's fixes m1, m3 (statement), m2, m5 (presentation), m6 (credit). The hostile's m4 (non-reflectionless
for κ_D < κ ≤ κ_H) may be included as a remark with its proof written out (hostile sketch, not blind-checked). NEW AS FAR AS WE CAN TELL (the sphere
identity rests on Kelvin inversion; credited). **N060 stays PARTIAL (stronger):** the full description, Conjecture `conj:growth` beyond self-similar
measures and the full-support question remain open. Paper: version 3 of `paper/reflectionless-products/`.

## Fourth pass (constructor D, finished 2026-12-10 04:15 PT; `constructor_D.md`, 1137 lines, md5 cd82679ef51310d638fb6aa3fe2a0e02) — UNAUDITED
Claims (all [proved]): **Theorem HL′** (half-line Martin representation for measures σ-harmonic on (0,∞) with ν((−∞,0)) = 0: ν = (a t_+^{σ−1} + b t_+^σ)dt; via
Lemma P (mollification + Bucur's interval Poisson formula) and Choquet–Deny); **Theorem HL** (k-reflectionless, (H1), ν((−∞,0)) = 0, m₁|_(0,∞) ≪ ν ⟹ ν = b t_+^{β/2}dt);
**Theorem GAP** (under (H1) every bounded gap has an atom at an endpoint: **prob:gaps positive under (H1)**; W_ν(b−) = W_ν(b) ≥ c at non-atom right endpoints);
Corollary GAP2 (diffuse measures: support ℝ or a half-line; with m₁ ≪ ν the Lebesgue and half-space measures); Lemma D / Theorem F (Dirichlet problem under (H1));
**Theorem G** (finitely many bounded gaps: consecutive components not both nondegenerate; Poisson structure; ν([0,R]) ~ bR^{1+β/2}, conj:growth in this class);
Corollary G1 (one gap: only {0} ∪ [b,∞), the Theorem J family); **Theorem AH** (two atoms + half-line iff (q − p₀)/(q − p₁) > r_*(β), r_* > 2; every number of gaps
occurs); **Theorem IA** ([0,d] ∪ {p} ∪ [1,∞) occurs for every small d). [numerical] r_* ≈ 2.227, 2.404, 2.727 (β = 0.3, 0.5, 0.8). Missing: Lemma AC (σ-harmonicity on the
interior of the support), which would remove absolute continuity and answer prob:full under (H1).

## Launched (2026-12-10 04:20 PT)
- Hostile audit D (bc-ed27364a…) → `audit_hostile_D.md` (code in `code_hostile_D/`).
- Blind reconstruction D, level 1 (`blind_statements_D.md`: R1 Martin representation, R2 half-line classification, R3 gaps under (H1), R4 finitely many gaps,
  R5 atoms + half-line, R6 interval + atom + half-line; bc-50ca98dd…) → `blind_reconstruction_D.md` (code in `code_blind_D/`).

## Blind reconstruction D (bc-50ca98dd…, `blind_reconstruction_D.md`), finished 2026-12-10 04:36 PT — recorded by the coordinator
**R1–R6 reconstructed at level 1, no extra hypotheses, no discrepancy; R6 at outline level.** R2 (half-line classification): (H1) gives a constant field on the
support, m₁ ≪ ν makes ν σ-harmonic on (0,∞), R1 applies and (H1) removes t^{σ−1}. R1 (Martin representation for measures): the Riesz Poisson kernel of an
interval, Bucur 2016 Thm 2.10 (continuous weighted-L¹ data) and Deny's theorem on ℝ (positive Radon μ whose support generates ℝ, continuous h ≥ 0; theorem
number in the 1991 book not re-checked); no atom at 0 (interval Poisson kernels touching 0 blow up). R3 (gaps under (H1)): a short self-contained averaging
argument at the endpoint plus lem:gap. R4 (finitely many gaps): b > 0 from Theorem K. R5 (atoms + half-line): a positive solution exists iff Φ(r) > 0,
Φ(r) = r^{1−σ}K_β − (r−1)^{−β} − g(r,1), Φ strictly increasing, Φ(2) < 0 because K_β < 1 (log-convexity of Γ), so r_* > 2; any number of atoms by induction
(adding a far atom). R6 (interval + atom + half-line): contraction estimate plus intermediate value argument around p_*, uniform-convergence and continuity
estimates only outlined. Numerics: r_*(0.5) ≈ 2.4039689621 (p_* ≈ 0.58402; constructor 2.404), independent quadrature of the field to ~2·10⁻⁷; r_*(β) → 2 as
β → 0 (apparently). Awaiting hostile D before the verdict.

## Hostile audit D (bc-ed27364a…, `audit_hostile_D.md`), finished 2026-12-10 04:42 PT — recorded by the coordinator
**VALID WITH FIXES; no fatal or serious finding.** VALID: Theorems HL′, HL, GAP, G, AH; Corollaries GAP2, E, G1; Lemmas 3, HS, 4, D, SA. VALID WITH FIXES: Lemmas 2 and
P (O_ε must be defined as an open interval); Theorem IA ('for every δ' — the proof assumes δ small); §6: two statements about Lemma AC are too strong (a
counterexample need not have a singular part); the [CDL] citation names the wrong authors (arXiv:1409.4106 is by Chen, Li, Zhang and Cheng; the warning it supports
is correct). Bucur's Theorem 2.10 and Deny's Théorème 3′ are used within their exact hypotheses (texts checked). Numerics: all 13 stored outputs of code_D reproduce;
independent hypergeometric closed form for Q: r_* = 2.2267698, 2.4039690, 2.7272227 (β = 0.3, 0.5, 0.8), p_* = 0.55092, 0.58402, 0.63333; the two-atom threshold
recomputed without that formula agrees; Φ = 1 only at σ and 1 + σ; off-centre Poisson formulas to ~10⁻⁹. Novelty (moderate credit fix): Lemma P is the fractional
Weyl lemma (Bogdan–Byczkowski 1999; Fall–Weth; Fall 2016) — KNOWN; HL′ is KNOWN for functions (Bogdan–Kulczycki–Kwaśnicki 2008, Thm 3), the Choquet–Deny proof a new
route; **HL, GAP (prob:gaps under (H1)), G, G1, AH, IA NEW AS FAR AS WE CAN TELL** (no work citing Jaye–Nazarov or JNRT covers them).

## Coordinator's verdict, fourth pass (2026-12-10 04:46 PT)
**VERIFIED (hostile audit D: VALID WITH FIXES; blind reconstruction D, level 1: R1–R6, R6 at outline level).** Verified by both passes: **Theorem HL (half-line
classification: k-reflectionless, (H1), ν((−∞,0)) = 0, m₁|_(0,∞) ≪ ν ⟹ ν = b t_+^{β/2}dt)**; Theorem HL′ (Martin representation at the level of measures; known for
functions — credit BKK08); **Theorem GAP (under (H1) every bounded gap has an atom at an endpoint: Problem prob:gaps answered positively under (H1))**; Corollary GAP2;
**Theorem G (finitely many gaps: structure, growth b R^{1+β/2}/(1+β/2) + O(R^{β/2}))**, Corollary G1 (no support [0,a] ∪ [b,∞)); **Theorem AH (two atoms + half-line iff
(q − p₀)/(q − p₁) > r_*(β), r_* > 2; every number of gaps occurs)**. Theorem IA (interval + atom + half-line, for small δ): hostile VALID WITH FIXES, blind at outline
level (†). Required fixes as listed above (Lemma P credited as known). **N060 stays PARTIAL (stronger).** Open: Lemma AC (σ-harmonicity on the interior of the
support; would answer prob:full under (H1)), equality W(b−) = c at non-atom gap endpoints, prob:gaps without (H1), conj:growth in general. Paper version 4 writer launched.

## Fifth pass (constructor E, finished 2026-12-10 06:17 PT; `constructor_E.md`, 509 lines, md5 c25d0d56cb0ed7d8960d0cab63dce48b) — UNAUDITED
Target: Lemma AC (σ-harmonicity on the interior of the support under (H1)). Claims [proved]: **Theorem MP** (on a bounded interval I where ν has no atoms, V = ∫(W_ν − c)
is maximal on Ī at ν-a.e. point of I; mechanism: one-dimensional displacement convexity of the interaction energy (McCann 1997 credited) plus the concave exterior
potential (lem:gap); the reflectionless condition makes the first variation vanish, so ν|_I minimizes against all measures of the same mass on I); **Theorem AC0**
(Lemma AC on every atom-free open J ⊂ supp ν, with a continuous positive density); **Theorem S** (structure: components of ℝ ∖ Ā; singular continuous part on Ā;
every interior atom a two-sided limit of atoms; Lemma AC on J iff J has no atom); consequences: **Corollary W′ (every non-atomic k-reflectionless ν with (H1) is
c·m₁ or c(±(t − p))_+^{β/2}dt, unconditionally); prob:full under (H1) whenever Ā is countable (e.g. finitely many atoms)**; Theorem HL″ (half-line without absolute
continuity); Theorem G′ (Theorems X, AH(a), Z(i), Cor. Y with 'no interior atom'); Corollary T′; Corollary AC1 (Lemma AC under a polynomial lower mass bound);
Propositions TH, FAT (a counterexample needs super-polynomially thin mass beside an atom and a fat closure of the atoms). [numerical] periodic gap ≈ 0.40·W₀ around a
heavy atom (β = ½, N ≤ 512). Missing lemma (AC-atom): no atom in the interior of the support (equivalent to the full Lemma AC).
Hostile audit E and blind reconstruction E (level 1, `blind_statements_E.md`: R1–R5) launched (06:21 PT).

## Hostile audit E (bc-2eae1eba…, `audit_hostile_E.md`, md5 21c001289ef6220cd06dbbfd1f506335), finished 2026-12-10 06:47 PT — recorded by the coordinator
**VALID WITH FIXES; no fatal, serious or moderate error.** VALID: Theorem MP (including uniqueness), Theorem AC0, Lemma 3.1, Theorem S(a)–(d), Corollaries W′ (as in §4),
FS, AC1, Theorems HL″ and G′, Propositions TH, FAT, E, monotone minimality, the (AC-atom) reductions, the §6 numerics. VALID WITH FIXES: Corollary T′, the §0 statement
of W′, the §5.1 summary, one §5.3 example, the credits. Fixes: m1 (strict minima of V dense in Ā ∩ J, not in J); m2 (§5.3 example: compose with Λ(x) = |K ∩ (−∞, x]|
for a fat Cantor set K); m3 (T′: 'from the side of the support'); m4 (T′ inherits the paper's dagger on lem:dirichlet(c), G′ those on Theorem X(ii)–(iii)); m5 (add the
zero measure to W′ in §0); m6 (credit the one-dimensional displacement-convexity criterion (Carrillo–Chipot–Huang, citing Carrillo–Ferreira–Precioso), classical Riesz
equilibrium theory for s < 0, and Jaye–Nazarov II §9.1 as the closest known analogue of AC0). Numerics: an explicit reflectionless configuration (Theorem C): first
variation zero, G″ < 0 on the interval, no monotone competitor lowers Φ, splitting an atom lowers Φ at the predicted rate; code_E outputs reproduce byte for byte.
Novelty: the ingredients are known; their application to reflectionless measures NEW AS FAR AS WE CAN TELL. Open: (AC-atom), infinitely many gaps, anything without (H1).

## Blind reconstruction E (bc-c52146af…, `blind_reconstruction_E.md`, md5 d35f77721e0f7da94ad8de7a103f240f), finished 2026-12-10 06:57 PT — recorded by the coordinator
Level 1 (`blind_statements_E.md`): **R1–R4 PROVED, no extra hypotheses; R5 not reconstructed.** R1 stronger: V attains its maximum over Ī at EVERY point of supp ν ∩ I
(energy argument: convexity under monotone rearrangement on an atom-free interval, ν|_I a minimiser, moving a small mass to any point); the no-atom hypothesis is
necessary (V has a strict local minimum at every atom). R2 from R1 with lem:derivative and lem:weyl. R3 with (c) strengthened: near an interior atom, Ā has positive
Lebesgue measure. R4 with (ii) strengthened: prob:full holds under (H1) whenever Ā is Lebesgue-null (not only countable). R5 (polynomial lower mass bound): not
reconstructed — it amounts to 'the mass bound excludes atoms' (the constructor's Proposition TH, verified by the hostile audit only). Numerics agree with Theorem J.

## Coordinator's verdict, fifth pass (2026-12-10 06:59 PT)
**VERIFIED (hostile audit E: VALID WITH FIXES; blind reconstruction E, level 1: R1–R4 proved, R5 not reconstructed).** Verified by two passes: **Theorem MP (maximum
principle on atom-free intervals; the blind's stronger form: maximum at every support point)**; **Theorem AC0: Lemma AC holds on every open interval J ⊂ supp ν without
atoms, with a continuous positive density**; Theorem S (structure; every interior atom is a two-sided limit of atoms; near it Ā has positive Lebesgue measure; the
singular continuous part is carried by Ā; Lemma AC on J iff J has no atom); consequences: **Corollary W′ (every non-atomic k-reflectionless ν with (H1) is c·m₁ or
c(±(t − p))_+^{β/2}dt, unconditionally)**; **Problem prob:full under (H1) whenever Ā is Lebesgue-null (in particular countable, e.g. finitely many atoms)**; Theorem HL″;
Theorem G′ (with the paper's daggers inherited, hostile m4). One pass only (hostile, †): Corollary AC1 (Lemma AC under a polynomial lower mass bound) and Proposition TH.
Required fixes: hostile m1–m6 (m6: credit Carrillo–Chipot–Huang / Carrillo–Ferreira–Precioso for the 1D displacement-convexity criterion, classical Riesz equilibrium
theory for s < 0, and Jaye–Nazarov II §9.1 as the closest analogue of AC0). Novelty: the ingredients are known; their application to reflectionless measures NEW AS
FAR AS WE CAN TELL. **N060 stays PARTIAL (stronger).** Open: (AC-atom) — whether an atom can lie in the interior of the support (equivalent to the full Lemma AC and
to prob:full under (H1)); infinitely many gaps; anything without (H1). Paper version 5 writer launched.

### Correction to the coordinator's fifth-pass verdict (2026-12-10 07:46 PT; found by paper v5 audit 1, R5)
The verdict listed Theorem G′ (paper: Theorem X′) among the results verified by two passes. That was wrong: neither G′ nor Corollary T′ was among the blind statements
(R1–R5 of `blind_statements_E.md`), and `blind_reconstruction_E.md` does not treat them. **G′ (X′) and T′ were checked by the hostile audit only (VALID / VALID WITH
FIXES) — one pass (†).** Two passes cover: Theorem MP, Theorem AC0, Theorem S (= paper's R), Corollary W′, prob:full under (H1) for a Lebesgue-null closure of the atoms,
and Theorem HL″ (= paper's V′, which needs supp ν = [0, ∞)). The paper (version 5, revision 1) and the problem sheet are corrected accordingly.

## Sixth pass (constructor F, finished 2026-12-10 09:10 PT; `constructor_F.md`, 321 lines, md5 4c3d5e23364d2cbc956162adcf27555a) — UNAUDITED
Target: (AC-atom). Claims [proved]: **Theorem I: if ν is k-reflectionless with (H1), every atom of ν is an isolated point of supp ν** (window identity: integrate W_ν = c over
(p, p+r] against ν; self-interaction cancels; the atom pushes with force ≥ w r^{−β} per unit window mass; the leftward force ≤ the one-sided pressure P(r) = ∫_{(p+r,p+½]}
(τ−p−r)^{−β}dν; dividing by the window mass gives P(r) ≥ w r^{−β} − C for every small r; averaging over r ∈ (0,s) gives O(s^{−β}ν((p,p+2s])) + O(1); contradiction);
Corollary I.1 (no interior atom; **Lemma AC in full**); **Corollary I.2 (Problem prob:full under (H1): full support ⟹ ν = b·m₁; product measures in ℝ^d)**; I.3 (half-line
⟹ b t_+^{β/2}dt); I.4 (Theorems X, AH(a), Z(i), Cor. Y under (H1) alone; one-pass markers inherited); I.5 (structure ν = atoms + ρ1_{int S}dt + ν|_{A′}); I.7 (every bounded
gap has an isolated endpoint); Remark I.6 (quantitative gap lower bound). [numerical] window identity, pressure inequality on Theorem C's configuration. Missing
lemma NS: ν(A′) = 0 (proved when A′ is countable). Open: everything without (H1).
Hostile audit F and blind reconstruction F (level 1, `blind_statements_F.md`: R1–R3) launched (09:13 PT).

## Hostile audit F (bc-b714ec73…, `audit_hostile_F.md`, md5 959e59e100a20fb7d009eee094ab256f), finished 2026-12-10 09:30 PT — recorded by the coordinator
**VALID WITH FIXES; no fatal, serious or moderate error; all required fixes are wording.** **Theorem I VALID** (W = c only ν-a.e. is harmless since the identity is
integrated against ν; the atom is admissible under (H1); the diagonal vanishes since k(0) = 0; every sign correct; C₁ independent of r; R_r ≤ P(r) pointwise; reflection
covers accumulation from the left; Tonelli and (2.6) check). **I.1, I.2 (incl. the ℝ^d version), I.3, I.7 VALID**; I.4 VALID conditional on the one-pass Theorem X′ (as stated);
I.5, Remark I.6, §6, §7 VALID WITH FIXES. Fixes: F1 (I.5(d): for ν = wδ_a both neighbouring gaps are unbounded); F2 (I.6: since τ > g, (4.1) is exactly w ≤ K_β(N₀ + C₁)g^β,
an explicit gap lower bound; drop the 'g → 0 with the rest fixed' sentence); F3 (§6: delete a vacuous clause about Lemma NS); F4 (§7: cite this audit's literature
search). Optional: I.1(a) + Corollary W′ ⟹ a support without isolated points forces b·m₁ or a half-line power. Numerics: window identities to ~2.4e−13 on Theorem C, the
heavy-atom periodic equilibria and Theorem J; the sharp pressure ratio P/Q ≥ 1 (equality at r = g); code_F reproduces byte for byte. Most dangerous step: dividing by
m(r) — valid since R_r ≤ P(r) uniformly on the window and m(r) > 0. **Novelty: NEW AS FAR AS WE CAN TELL** (closest: Prat–Tolsa, assuming growth and excluding atoms).

## Blind reconstruction F (bc-b868b793…, `blind_reconstruction_F.md`, md5 73ec1a288fd393df0b38160ff208d953), finished 2026-12-10 09:43 PT — recorded by the coordinator
Level 1 (`blind_statements_F.md`): **R1–R3 all PROVED; none false; no extra hypothesis.** **R1 (every atom is an isolated point of supp ν):** translate the atom to 0 and
integrate W_ν = c against ν over a window Ω = (0, r]; the self-interaction of Ω cancels by antisymmetry (Fubini from (H1)); the atom pushes every point of Ω to the
right with force ≥ w r^{−β}, the mass on [−½, 0) pushes the same way, the far field is bounded; every point of Ω lies left of r, so the pull of the mass on (r, ½] at
q ∈ Ω is at most the one-sided potential Ψ(r) = ∫_{(r,½]}(τ − r)^{−β}dν; the window mass cancels: Ψ(r) ≥ w r^{−β} − C₁ at every r with ν((0, r]) > 0; since β < 1 the
average of Ψ over (a, 2a) is O(a^{−β}ν((a, 4a])) + o(a^{−β}), a contradiction as a → 0 if mass accumulates at 0 (reflection for the left side). R2 (a)–(d) from R1 and the
verified Theorems AC, T(iii), V′ and Proposition M (or Corollary M′). R3 with g₀ = 1/8, K = 8^β·3^{1−β}/(1−β), C₁ = |c| + C_F, and a sharper form. Remark: R1 shows that
the hypothesis of the paper's Proposition TH is never satisfied (its proof stops one step short of R1). Numerics (evidence only): window identities on Theorem J's
configuration (relative error ≤ 1.6e−4) and on a two-weight lattice (12 digits). **Access disclosure:** while searching AUDIT.md for the end of the permitted part, the
output displayed lines 196–203 (the coordinator's record of constructor F, which outlines the constructor's proof of Theorem I); the blind states that this happened
after its Lemmas 1–2 and the arguments of its §§3 and 5 had been derived, and that nothing was taken from those lines.

## Coordinator's verdict, sixth pass (2026-12-10 09:50 PT)
**VERIFIED (hostile audit F: VALID WITH FIXES, wording only; blind reconstruction F, level 1: R1–R3 proved).** On the disclosure: the exposed lines outline the
constructor's proof, so the exposure is material in content. The blind states that it happened after its proofs were derived; its write-up is self-contained and
organized differently (Lemma 1, Lemma 2, Proposition 3; its own constants for R3); and the hostile audit checked Theorem I line by line. I accept the blind. Because
Theorem I is the main result of the pass, a clean confirmation blind of R1 was launched as well (F2, bc-f0ddcabe…: an isolated packet with the audit record cut
before the sixth pass, NOTE and the paper as of the fifth pass, and no access to the repository); its result will be recorded here. Verified by two passes:
**Theorem I (under (H1), every atom of a k-reflectionless measure is an isolated point of supp ν)** = R1; **Corollary I.1 (no atom lies in the interior of the support;
Lemma AC in full: on every open interval of the support ν has a continuous positive density and W_ν is Lebesgue-a.e. constant)** = R2(a); **Corollary I.2 (Problem
prob:full under (H1): supp ν = ℝ ⟹ ν = b·m₁)** = R2(b); **Corollary I.3 (supp ν = [0, ∞) ⟹ ν = b·t_+^{β/2}dt)** = R2(c); **Corollary I.7 (every bounded gap of the support
has an isolated endpoint)** = R2(d); **Remark I.6 (an atom clears a gap: w ≤ K(∫_{(g,½]}min{1,(g/τ)^β}dν + C₁g^β))** = R3 (with hostile fix F2). Single pass (hostile only):
the ℝ^d product-measure form of I.2 (immediate from Theorem A of the paper); Corollary I.4 (Theorems X, AH(a), Z(i), Corollary Y under (H1) alone; it inherits the
one-pass marker of Theorem X′); Corollary I.5 (structure under (H1)). For the paper: the hypothesis of Proposition TH is never satisfied (blind remark), and
Corollary AC1 is superseded by Corollary I.1. Required fixes: hostile F1–F4. Novelty: NEW AS FAR AS WE CAN TELL (closest: Prat–Tolsa, which assumes growth and
excludes atoms). **N060 stays PARTIAL (stronger):** the paper's Problem prob:full is answered positively under (H1), i.e. for reflectionless product measures with
the energy condition; open: everything without (H1), the full description (half-line measures of intermediate growth, non-product measures), and the missing
lemma NS (ν(A′) = 0 for the set A′ of accumulation points of atoms; proved when A′ is countable, one pass). Paper version 6 writer launched.

## Clean confirmation blind F2 (bc-f0ddcabe…, `blind_reconstruction_F2.md`, md5 5cfbf7c3ca524fb8cd2a6e141df2e879), finished 2026-12-10 10:10 PT — recorded by the coordinator
Level 1 (`blind_statements_F2.md`: R1 only), from an isolated packet (the audit record cut before the sixth pass, NOTE and the paper as of the fifth pass, ROLES; no
access to the repository, no web search): **R1 PROVED; no extra hypothesis.** Only black box: Lemma lem:pointwise (with eq:field); the admissibility of atoms is
re-derived from (H1); no (†) result, no Theorem X′ and no Proposition TH is used. Proof: the block identity over B = (p, p+r] (Fubini by (H1); the internal term
vanishes by antisymmetry, with k(0) = 0 on the diagonal); the atom term is ≥ w r^{−β}m(r), the mass left of p contributes ≥ 0, the far field and c contribute ≤ C₁m(r),
so the mass beyond the cut gives X(r) ≥ (w r^{−β} − C₁)m(r); for q ≤ p+r < τ, (τ−q)^{−β} ≤ (τ−p−r)^{−β}, so X(r) ≤ m(r)R(r) with R(r) the field at the cut point of the
mass beyond it; dividing by m(r) > 0 gives R(r) ≥ w r^{−β} − C₁; integrating over r ∈ [s, 2s] and dividing by s^{1−β}, the left side stays ≥ w(2^{1−β} − 1)/(1−β) > 0 while
the right side tends to 0 (continuity from above, dominated convergence) — a contradiction; the left side by reflection. The difference from Proposition TH: the
division by m(r) comes before the averaging. Numerics (evidence only): the block identity to 1e−13 on eight 3-periodic configurations (four with c ≠ 0). Access
disclosure: only the five packet files were read; only environment metadata (session preamble, search-result headers) was seen; no mathematical text from outside
the packet.

## Coordinator's addendum to the sixth-pass verdict (2026-12-10 10:13 PT)
The clean confirmation blind F2 reconstructs Theorem I (R1) independently, with clean access. Theorem I now has a hostile audit and two level-1 blind
reconstructions, one of them from an isolated packet, so the disclosure concerning blind F no longer affects the verification. The sixth-pass verdict stands
unchanged: VERIFIED.

## Seventh pass (constructor G, finished 2026-12-10 11:21 PT; `constructor_G.md`, 791 lines, md5 bf9740bdb3b502f955b068710ebef479) — UNAUDITED
Targets: Lemma NS; whether (H1) is automatic. **Main claim [proved]: the window arguments do not need (H1).** The pairing ℓ_ν is extended to test functions that
are Lipschitz on finitely many windows and jump only at admissible points (Lebesgue-a.e. point is admissible); the self-interaction inside a window is never
integrated against the kernel, and the interactions across admissible cut points are absolutely integrable (Lemmas 2.1, 2.2, Proposition 2.3) — giving the
**window identity (Proposition 2.5)** for every k-reflectionless ν. Consequences, all **without (H1)**: **Theorem 3.1 (every atom is isolated; atoms are admissible
and W_ν(p) = c)**; **Theorem 4.1 / Corollary 4.2 (every bounded gap has an isolated atom at an endpoint: Problem prob:gaps answered)**; Theorem 4.3 (W_ν = c at
admissible non-endpoint points of S; Lebesgue-a.e. on S); Theorems 5.1, 5.2 (MP, AC); **Corollary 6.1 (supp ν = ℝ ⟹ ν = b·m₁: Problem prob:full answered without
(H1); every reflectionless product measure with full support is b·m_d)**; Corollary 6.2 (half-lines; the singular Martin mode removed by a defect identity);
Corollaries 6.4, 6.5 (perfect supports; structure up to ν|_{A′}); Remark 6.6. Target 2 partial: Proposition 7.1 (E(K) < ∞ for compact K ⊂ ℝ∖A′, so (H1) holds
when atoms are locally finite), Corollaries 7.4–7.6, Remark 7.7, Proposition 7.8 (ν([−R,R]) = o(R^{β/2}) ⟹ single atom), Corollary 7.9 (self-similar: κ > β/2;
(H1) if A′ ⊂ {0}), Proposition 7.10. Not reached: Lemma H1-loc (finite energy near A′); Lemma NS, shown equivalent to ν(A″) = 0 (A″ = two-sided limits of atoms;
Lemmas 8.1, 8.2). [numerical] self-similar cluster scans agree with Corollary 7.9.
Hostile audit G (bc-cb60a125…) and blind reconstruction G (bc-53acf74a…; level 1, `blind_statements_G.md`: R1–R6; isolated packet /tmp/n060_blindG with the audit
record through the sixth pass, NOTE, the paper v6, ROLES; no repository access) launched (11:26 PT).

## Blind reconstruction G (bc-53acf74a…, `blind_reconstruction_G.md`, md5 58076dbf8de59a52dc640a59eb4df7de), finished 2026-12-10 12:02 PT — recorded by the coordinator
Level 1 (`blind_statements_G.md`), from the isolated packet (clean access; no seventh-pass material seen): **R1–R6 all PROVED without (H1); no extra hypothesis.**
Replacement of the pointwise criterion (its own route): (1) a weak identity from lem:local(b) and restricted growth, with one constant c, for every Lipschitz compactly
supported g; (2) window identities for windows whose endpoints are 'good' (ν([x−h, x+h]) ≤ Mh for small h; Lebesgue-a.e. point) or screened by a ν-null interval,
by trapezoid approximation of v·1_I; with v ≡ 1 the self-interaction cancels pair by pair, so no Fubini on I×I. R1: windows (a, r) with good endpoints give
Ψ(r) ≥ w r^{−β} − C for a.e. small r, and averaging gives w ≤ 0. Endpoint lemma (Theorem T(i)–(ii) without (H1)): at a non-atomic point with no mass just to its left,
x is admissible, W(x) ≥ c and W(x−) = W(x). R2 from the endpoint lemma and lem:gap. R3: no atoms (R1); energy minimization on good windows (convexity along
monotone maps, first variation zero by the window identity, weak continuity), a Frostman argument gives W = c a.e., then lem:weyl and the Poisson formula. R4: R3 +
Proposition M. R5: R3 + Theorem U, and the endpoint lemma at 0 kills the singular mode. R6: four cases off A′ (atoms; outside S; interior of S; one-sided boundary
points via the Poisson formula and the endpoint lemma, ρ(t) ≤ C(t−x)^σ — replacing the one-pass lem:dirichlet), then compactness. Paper results used (none assumes
(H1) or carries †): lem:local(b), lem:derivative(b), lem:weyl, lem:gap, Theorem U, Proposition M (Theorem F in one side remark). Numerics (evidence): for t_+^{σ−1}dt
the screened window identity fails by exactly Θ (Proposition G, ~1e−15); on Theorem J's measure the endpoint bookkeeping reproduces W(0). Awaiting hostile G.

## Hostile audit G (bc-cb60a125…, `audit_hostile_G.md`, md5 5bc7d0ed6fc019862370fdcc9b841d8f), finished 2026-12-10 12:09 PT — recorded by the coordinator
**VALID WITH FIXES; no fatal, serious or moderate error: the window arguments go through without (H1).** §2 (extended pairing, Lemmas 2.1–2.4, Proposition 2.5,
Remark 2.6) VALID WITH FIX F1 — every limit in Lemma 2.2 uses only the (one-sided) admissibility of the cut points; c exists and is unique, also for a single atom;
§§3–4 (Theorems 3.1, 4.1, 4.3; Corollaries 3.3, 4.2 = prob:gaps) VALID; §5: Theorem 5.1 VALID WITH FIX F3 (Fatou in Step 4′ runs in the favourable direction),
Theorem 5.2 VALID (both proofs independent); §6 (Corollary 6.1 = prob:full, b·m_d; Lemma 6.3; Corollaries 6.2, 6.4, 6.5; Remark 6.6) VALID — every cited paper result
is free of (H1) as stated; §7 VALID (Harnack constant, the cases of Proposition 7.1, the tail bound of Proposition 7.8), three summary sentences need F2; §8 VALID
(Lemma H1-loc and Lemma NS correctly labelled open). Fixes: F1 (define ℓ̃_ν only for mean-zero G); F2 (lines 54, 545, 647–648: (H1) for self-similar clusters is
proved only when the atoms accumulate only at 0); F3 (Step 4′: extend the quantile map Q₁ to 0 and m by one-sided limits). Most dangerous step: Lemma 2.2 with
Proposition 2.3 and Lemma 2.4(b) — tested by quadrature on t_+^{β/2−1}dt alone and mixed with t_+^{β/2}dt, where (H1) fails inside the window: 126 cases match to
2e−17, including the exact defect Θg(0). Novelty: NEW AS FAR AS WE CAN TELL (arXiv, OpenAlex citation lists, web; the closest results assume s-growth, minimality or
a bounded density).

## Coordinator's verdict, seventh pass (2026-12-10 12:12 PT)
**VERIFIED (hostile audit G: VALID WITH FIXES; blind reconstruction G, level 1, clean access: R1–R6 proved without (H1)).** Verified by two passes, **all without
(H1)**: the window identity (Proposition 2.5; the blind's own form for good or screened windows); **Theorem 3.1 (every atom is an isolated point of S)** = R1;
**Theorem 4.1 / Corollary 4.2 (every bounded gap has an atom at an endpoint: Problem prob:gaps)** = R2 (the blind's endpoint lemma = Theorem 4.1's first part);
**Theorem 5.2 (an open interval of S contains no atom and carries a continuous positive density)** = R3; **Corollary 6.1 (supp ν = ℝ ⟹ ν = b·m₁: Problem prob:full;
by Theorem A, every reflectionless product measure with full support is b·m_d)** = R4; **Corollary 6.2 for supp ν = [0,∞) (ν = b·t_+^{β/2}dt)** = R5; **Proposition 7.1
((H1) holds on every compact K ⊂ ℝ∖A′)** = R6. Single pass (hostile only): Lemmas 2.1–2.4 as stated, Corollary 3.3 (W_ν(p) = c at atoms), Theorem 4.3, Theorem 5.1
(MP), Lemma 6.3 and the general form of Corollary 6.2, Corollaries 6.4, 6.5, Remark 6.6, Lemmas 7.2, 7.3, Corollaries 7.4–7.6, Remark 7.7, Proposition 7.8,
Corollary 7.9 (with F2), Proposition 7.10, Lemmas 8.1, 8.2. Required fixes: hostile F1–F3. Novelty: NEW AS FAR AS WE CAN TELL. **N060 stays PARTIAL (substantially
stronger):** the paper's Problems prob:full and prob:gaps are answered for every k-reflectionless measure, hence for all reflectionless product measures, with no
condition beyond the definition; open: whether (H1) holds near A′ (Lemma H1-loc), Lemma NS (⟺ ν(A″) = 0), the full description (half-line measures of intermediate
growth; non-product measures beyond concentric spheres). Paper version 7 writer launched.

## Eighth pass (constructor H, finished 2026-12-10 13:33 PT; `constructor_H.md`, md5 6b4b9bd7691914c36f970c8785202c5a) — UNAUDITED; no audit commissioned
Targets: Lemma NS (ν(A″) = 0) and Lemma H1-loc. **Neither reached.** Claimed [proved] without (H1), from two-pass inputs: Lemma H (for a bounded gap (a,b) of length
g: ν{a} + ν{b} ≥ c_β∫_{ℝ∖[a,b]}min{1, (g/dist(τ,[a,b]))^{1+β}}dν — a new proof that every gap has an atom at an endpoint); Lemma Z (screened windows carry mass
≤ C(b−a)^β × an outside integral); Theorem P (∫M_R dν ≤ (2/c_β)ν(A ∩ [−R−1, R+1]), M_R summing the gap weights); corollaries: S has porosity 0 at ν-a.e. point that is
not a gap endpoint, so NS holds when S is porous at ν-a.e. point of A″; NS when atoms p_n → x satisfy dist(p_n, S∖{p_n}) ≥ θ|p_n − x|; a central Cantor set with
Σε_n^{1+β} = ∞ carries no mass; Lemma U (ν{p} ≤ C_β∫min{1, (g_p/|τ−p|)^{1+β}}dν). [heuristic] a fat Cantor set with one atom of weight ≈ C_βρ|G| in each gap G is
consistent with all proved constraints and would give ν(A″) > 0 with (H1): NS may be false. [numerical] one hole with an atom: w/(ρ̄g) ≈ 1.11, 1.21, 1.40 at
β = 0.3, 0.5, 0.8. Missing for a counterexample to NS: Lemma C (adding many small holes keeps a measure reflectionless) and a weak-limit step. H1-loc: [failed].
Coordinator's decision (2026-12-10 13:36 PT, owner directive): partial results that do not change the status of N060 or the open problems of the paper (NS and
H1-loc remain open); recorded unaudited, no audit commissioned.

## Ninth pass (constructor I, finished 2026-12-10 17:56 PT; `constructor_I.md`, md5 5420335a5128c193d67492004b595180) — UNAUDITED; no audit commissioned
Target: decide (NS). **Not decided.** Claimed [proved]: Proposition I.1 (for every k-reflectionless ν that is not a single atom, ν|_{A″} = ν|_{A′} = the non-atomic part
of ν on ∂S = S∖int S, from the two-pass Theorem T*(iii) and Corollary AC*; so (NS) holds iff the non-atomic part always lives in int S, and any reflectionless measure
with nowhere dense support that is not purely atomic is a counterexample; it re-proves the one-pass Lemma Asecond from two-pass inputs); Theorem I.4 (a vague limit of
1-periodic reflectionless ν_N = ρ_N·1_{K_N}dt + one atom per hole, with uniform bounds ρ_N ≤ M and continuous mass ≥ θ, is reflectionless with nowhere dense support
and ν(A″ ∩ [0,1)) ≥ θ — (NS) would fail; uses the one-pass weak-limit lemma of constructor A). Missing: Lemma C_unif (the finite levels exist with uniform bounds).
[numerical] levels N ≤ 6 (64 holes per period), β = 0.3, 0.5, 0.8: residual ≤ 9e−4 (1e−7 in an independent check), positive densities and weights, sup ρ/mean ≤ 1.32,
continuous mass multiplied by (1 − C_βε_N) per level. Coordinator's decision (2026-12-10 17:58 PT): a reduction and a conditional construction that do not change the
status of N060 or the open problem (NS) of the paper; recorded unaudited, no audit commissioned.

## Tenth pass (constructor J, finished 2026-12-10 19:59 PT; `constructor_J.md`, 574 lines, md5 b1d23aa0799102b6bb94d8327c591ea1) — UNAUDITED
Target: Lemma C_unif. **Main claim [proved]: Theorem J.1 — (NS) is FALSE** (without Lemma C_unif): for a closed, nowhere dense, 1-periodic C with θ = |C ∩ [0,1)| > 0,
a minimiser Q of the periodic interaction energy ½∬Ṽ(Q(s′) − Q(s)) (Ṽ′ = −Φ₁) over non-decreasing Q with Q(s+1) = Q(s) + 1, constant on each hole of C, gives ν = Q_#m₁,
k-reflectionless and 1-periodic, with one atom per hole (weight = hole length), a non-atomic part of mass θ per period carried by A″ (so ν(A″) > 0), and support with
empty interior (inputs: Lemma periodic, Lemma local(b); part (d) uses IP*); via Theorem A also for product measures. J.2 (periodic mixed measures with intervals and atoms,
satisfying (H1)); J.3 (Remark rem:global(b): periodic discrete configurations with given weights in a given order form one translation orbit); J.5, J.6 (finite-level
minimisers converge; uniform density and punctured-energy bounds pass to the limit); non-uniqueness example (§10). [numerical] maximal densities 0.93–0.98, support
lengths 0.54–0.61 (β = 0.3, 0.5, 0.8). Open: O1 (ν^c absolutely continuous?), O2 ((H1) for ν?), O3 (uniqueness with the planned atoms).
Hostile audit J (bc-1e853fc4…) and blind reconstruction J (bc-c10403ff…; level 1, `blind_statements_J.md`: R1, R2; isolated packet /tmp/n060_blindJ with the audit record
through the ninth pass, NOTE, the paper v7, ROLES) launched (20:03 PT).

## Hostile audit J (bc-1e853fc4…, `audit_hostile_J.md`, md5 1e41393fd6fff713b16b6b2192ac694d), finished 2026-12-10 20:27 PT — recorded by the coordinator
**Theorem J.1 sound: (NS) as stated in version 7 of the paper (no (H1)) is FALSE.** The version-6 form ((NS) under (H1)) is not refuted (open item O2). VALID: Lemmas J.A,
J.B (the identity without (H1); numerically to 3.5e−12), J.C1, **J.E (no unplanned atoms: splitting an atom gains ≍ δ^{1−β} against a push cost o(δ^{1−β}))**; Propositions
J.C2, J.D, J.5, J.6; **Theorem J.1 (a)–(e) and its ℝ^d form**; Theorem J.2; the O3 non-uniqueness example; O1, O2 correctly open with valid reductions. VALID WITH FIXES:
Remark J.4, Theorem J.3, the O3 'finite C' sentence, the §10 impact paragraph. Fixes (minor): F1 (Remark J.4's 'ν(A″) = 0' needs IP*; add to the ledger); F2 (J.3: credit
the first-pass hostile audit's convexity argument (recommendation F10) and the classical equal-weight case: Ventevogel 1978; Sandier–Serfaty 2015); F3 ('Z is globally
the graph' only over configurations in Theorem D's box; real-analyticity needs the nondegenerate weighted-Laplacian Hessian); F4 (O3 'finite C' = finitely many points per
period; finite unions of intervals open); F5 (do not say Corollary structureH1free is false — it is a statement under (H1)). Most dangerous step: Lemma J.E; runner-up
Lemma J.B. Novelty: J.1, J.2, Remark J.4 NEW AS FAR AS WE CAN TELL (closest analogues: Cauchy kernel, spectral notion — Sodin–Yuditskii; Nazarov–Volberg–Yuditskii); J.3
KNOWN within the project. Awaiting blind J.

## Blind reconstruction J (bc-c10403ff…, `blind_reconstruction_J.md`, md5 91fcfd3b95397113421fbafb6721e59f), finished 2026-12-10 20:36 PT — recorded by the coordinator
Level 1 (`blind_statements_J.md`), from the isolated packet (clean access; no tenth-pass material seen; no (H1), no † result used): **R1 PROVED ((NS) is false) and
R2 PROVED (every β ∈ (0,1)).** Its own construction: minimize ½∬F(T(x) − T(y))dν₀dν₀ (F the periodized −|x|^{1−β}/(1−β)) over nondecreasing T with T(x+1) = T(x) + 1,
for a reference measure ν₀ = m₁ + summable positive atoms at all rationals; Helly gives a minimizer; the variations (id + εG)∘T (G periodic Lipschitz, both signs) give a
periodic identity, turned into ℓ_ν(g) = 0 by a new periodic criterion (its Lemma 2, via lem:local(b), no (H1)); no merging of mass (IP* isolates a merged point; splitting
it into q ± δ lowers the energy by ≍ δ^{1−β} at cost O(δ)); so ν = T#ν₀ keeps exactly the atoms of ν₀; every support point is a limit of atoms, IP* gives int S = ∅
(R2, non-atomic mass 1 per period), and the countability argument behind lem:Asecond (re-proved) gives ν(A″ ∩ [0,1)) = 1 (R1). Remarks: (a) via Theorem A, a reflectionless
product measure can give positive mass to the hyperplanes at which weighted hyperplanes accumulate from both sides (a question listed in the paper's abstract);
(b) for every b > 0 a periodic k-reflectionless 'slab + atom' measure (one atom of weight b and one slab with continuous positive density per period; via T*(iii), AC*);
open: whether ν_c is singular or absolutely continuous, whether ν satisfies (H1). Numerics (evidence): discrete minimizers are equilibria (residual ≤ 2e−8); gaps around
heavy atoms ≈ 0.24–0.36 × weight, stable under refinement.

## Coordinator's verdict, tenth pass (2026-12-10 20:40 PT)
**VERIFIED (hostile audit J: Theorem J.1 sound, fixes F1–F5 minor; blind reconstruction J, level 1, clean access, its own construction: R1, R2 proved).** Verified by two
passes: **Theorem J.1 / R1: statement (NS) of the paper (without (H1)) is FALSE — there is a k-reflectionless measure ν with ν(A″) > 0**; **R2: for every β there are
1-periodic k-reflectionless measures with support of empty interior and non-atomic mass in every period** (constructor: one atom per hole of a fat Cantor set; blind:
atoms at all rationals); via Theorem A, reflectionless product measures charging the hyperplanes at which weighted hyperplanes accumulate from both sides (constructor's
ℝ^d form, hostile VALID; blind Remark 8(a)); the periodic 'one atom + one slab' measures for every weight b > 0 (constructor's J.2 special case; blind Remark 8(b)).
Single pass (hostile only): Theorem J.2 in its general form (prescribed masses, several slabs, (H1)), Theorem J.3 (with F2: credit the first-pass audit and the classical
equal-weight case), J.5, J.6, the non-uniqueness example. Not refuted: (NS) under (H1) (open item O2 — the examples are not known to satisfy (H1)). Required fixes: F1–F5
(F5: Corollary structureH1free is a statement under (H1) and is not contradicted). Novelty: NEW AS FAR AS WE CAN TELL. **N060 stays PARTIAL (substantially stronger):**
the structure question of the paper is answered in the negative without (H1) (the non-atomic part need not live in int S; supports may be nowhere dense); open: (NS) under
(H1), Lemma H1-loc, whether the non-atomic part can be singular, the full description. Paper version 8 writer launched.

## Eleventh pass (constructor K, finished 2026-12-11 06:29 UTC = 2026-12-10 22:29 PT; `constructor_K.md`, 364 lines, md5 656e678aaf69a76ef7e8c8c0dfb7578f) — UNAUDITED; audit commissioned
Target: a k-reflectionless measure with (H1) and ν(A″) > 0 ((NS) under (H1)). **Not decided; reduced to one inequality.** Claimed [proved]: K.1 (straddle characterization:
reflectionless ⟺ Π_ν ≡ 0 ⟺ X_ν = 𝒲_ν a.e.); K.2 (X ≤ 𝒲 everywhere; atom energy = straddle deficit; product bound; Frostman exponent β/2; discrete virial identity); K.3 (Cantor
measures with bounded straddle function and infinite energy: "X ≤ const" never gives (H1)); K.4 (PLG(M) ⟹ (H1) and ν_na ≤ M m₁); K.5, K.5′ (discrete minimizers converge to a
minimizer; PLG passes to limits); K.6 and K.6(b) as implications ((DG_κ) for the discretizations, or uniformly bounded punctured energies ⟹ PLG/(H1) for the measure of
Theorem ND); K.7 (discrete maximum principle for the medium); K.8 as an implication (for ν⋆ = m₁ + Σ2^{−j}δ_{r_j}: (LG_κ) ⟹ (NS) false, ν_na ≤ C m₁); K.9′ (atom ratio ≥
min{¼, ρ_β min(1, λ′)}). [failed] K.9 (packing comparison at an atom gap loses 2^{−β}/(1−β) > 1); K.7 + K.9′ circular. [numerical] (LG) minima ≈ 0.94, 0.84, 0.69, 0.66 for
β = 0.2, 0.5, 0.9, 0.97 on the K.8 sequence (n ≤ 11); medium ratios ≥ 1. Smallest missing lemma: (LG_κ).
Coordinator (2026-12-11 06:40 UTC): hostile audit K (bc-4866748c…) and blind reconstruction K (bc-ef94082d…; level 1, R1–R5 of `blind_statements_K.md`, md5
03895627b11309cecee83d58cb6b94f1; R6 = K.9′ optional) launched in parallel with constructor L (bc-4db3fa29…; twelfth pass, target (LG_κ) or (DG_κ) for some admissible ν⋆,
starting with the single-atom case), so that a proof of (LG) would need only its own audit before a paper version 9.

## Blind reconstruction K (bc-ef94082d…, `blind_reconstruction_K.md`, md5 08f8c11dae8a142f9ce7c098d69dd541), finished 2026-12-11 06:48 UTC — recorded by the coordinator
Level 1, clean access (read the paper v8, `blind_statements_K.md`, constructor_J and code_J only). **R1–R5 PROVED, R6 (optional) PROVED; no correction.** R2(a) via an
extended continuous-mapping lemma (maps and measures varying together). R3 in a stronger form: if the minimal ratio is attained at a gap with both endpoint weights m, it
equals 1 (so all ratios are 1); hence min ratio ≥ min{1, λ_*} (proof: the virtual-particle packing with the end slack v_N ≤ 1 − 2γ, Φ₁‴ < 0, telescoping). R4(a): the
proof of Theorem ND starts from an arbitrary minimizer and uses only its minimality, so (i)–(v) hold for the limit minimizer T (and (i)–(iii) for every discrete
minimizer, without (★)). R4(b) even with (DG_{min(κ,1)}). R6 with ρ_β = (1−β)(1−7^{−β})2^{β−1}, without the hypothesis λ ≤ λ′ ≤ 1. Numerics (evidence only): 450 random
configurations with a heavy particle, the minimal ratio never at a medium–medium gap.

## Hostile audit K (bc-4866748c…, `audit_hostile_K.md`, md5 509a0dd91708703ca29f04d3f5839644), finished 2026-12-11 06:50 UTC — recorded by the coordinator
**VALID WITH FIXES (F1–F7, wording/scope/attribution only).** VALID: K.1 (Steps 1–3 of periodiccrit use Π ≡ 0 only in the last equality), K.2(a)–(d), K.3, K.4, K.5 (the
Step B u.s.c. envelope is uniform in m; the limit T is in 𝒯), K.5′, K.7 (split-point bookkeeping and argument ranges checked algebraically and numerically), §6 continuum PLG.
VALID WITH FIXES: K.2(e) (F1 scope), K.2(f) (F2: define D), K.9′ (F6: stated for odd multiples W = (2p−1)m; extends to every integer multiple with the factor 2 − m/μ_r;
the K.8 atoms are even multiples). VALID as implications and correctly tagged: K.6, K.6(b), K.8 (the paper's proof of Theorem ND is written for an arbitrary minimizer).
F3 (§4 citation range), F4 ("T_#ν⋆ for the limit minimizer T of K.5"), F5 ("the atom of weight ½, at r₁ = 0"), F7 (credit the Irving–Kirkwood stress picture for K.1,
Georgakopoulos–Kolountzakis, Proc. AMS 2017, for the equal-mass extremal-gap principle behind K.7; K.4 standard (Mattila)). Numerics: an independent solver reproduced
the stored §7 values. Novelty: K.1 statement NEW AS FAR AS WE CAN TELL (mechanism classical); K.4 KNOWN (elementary); K.7 weighted lemma NEW AS FAR AS WE CAN TELL.

## Coordinator's verdict, eleventh pass (2026-12-11 06:58 UTC)
**VERIFIED (hostile audit K: VALID WITH FIXES; blind reconstruction K, level 1: R1–R6 proved).** Verified by two passes: K.1 (straddle characterization), K.4 (PLG ⟹ (H1),
ν_na ≤ M m₁), K.5 and K.5′ (discrete minimizers converge to a minimizer; PLG passes to limits), K.6 and K.8 as implications (for ν⋆ = m₁ + Σ2^{−j}δ_{r_j} and its dyadic
discretizations: (LG_κ) ⟹ T_#ν⋆ satisfies PLG, (H1), ν(A″) > 0 and ν_na ≤ C m₁, so (NS) would be false and (O1) answered for this measure), K.7 (discrete maximum principle,
λ ≥ 1/(1+m) at lightest–lightest minima), K.9′ (odd multiples). Single pass: K.6(b); the stronger form of K.7 (λ = 1, blind only); K.9′ for even multiples (F6, hostile
only); K.3 and K.2 (one pass each beyond what the blind reconstructed). Required fixes F1–F7. **N060 stays PARTIAL (substantially stronger):** (NS) under (H1) is reduced to
the explicit finite-dimensional inequality (LG_κ) (numerically true, minima 0.66–0.94). Constructor L (twelfth pass, (LG)) is running. Paper version 9 writer launched.

## Twelfth pass (constructor L, finished 2026-12-11 07:54 UTC = 2026-12-10 23:54 PT; `constructor_L.md`, 368 lines, md5 e5ae943f8474870a8acc080cf204470b) — UNAUDITED; audit commissioned
Target: (LG_κ)/(DG_κ). **Claimed: (DG_{2κ_β²}) for every discrete periodic equilibrium with arbitrary weights (κ_β = (1−β)^{1/β}); with the verified reduction
(Lemmas 16.5–16.8, Theorem 16.12 of paper v9) (NS) under (H1) is FALSE.** Claimed [proved]: L.1 (comparison principle; L.1a pinned barriers, L.1b uniqueness of equilibria
up to translation, L.1c reflection, L.1d merging moves the external particles by less than the block span and increases the two gaps next to the block); L.2 (one-sided
Riemann inequality Φ₁(t+κW) ≥ W^{−1}∫_t^{t+W}Φ₁ for κ ≤ κ_β); L.3 (merging lemma: merging p equally spaced units (spacing ≥ ℓ) gives atom gaps ≥ κ_β pℓ); L.4 (one atom: gaps
≥ κ_β W); L.H (monotone harmonic measure: the harmonic function η with η_r = 0, η_{r+1} = 1 for the conductances c_σc_τψ(q_σ−q_τ) is strictly decreasing from r+1 to
r+n, for every configuration; via strict log-convexity of ψ (L.H1), a two-row sign lemma (L.H2) and an open–closed argument); L.9 (merging two neighbours never
decreases another gap: along the constrained minimizing path q(t) the velocity is η); L.10 (weights in mℤ: unit–unit gaps ≥ m, atom–unit ≥ κ_βW, atom–atom
≥ 2κ_β²max(W,W′)); L.10′ (all weights, by density); L.11 (with K.4–K.6: the measure T_#ν⋆ for every ν⋆ with (★) and (ν⋆)_na ≠ 0 satisfies PLG(2M⋆/κ_β²), (H1),
ν(A″) > 0: (NS) false). [numerical] ~9000 random configurations consistent (12 apparent (HM) violations in extreme ranges rechecked at 60 digits: all hold).
Coordinator (2026-12-11 08:00 UTC): hostile audit L (bc-8f240f8a…) and blind reconstruction L (bc-752455d1…; level 1, R1–R6 of `blind_statements_L.md`, md5
see file; packet: paper v9, constructor_J/K, blind_reconstruction_K) launched.

## Hostile audit L (bc-8f240f8a…, `audit_hostile_L.md`, md5 8433fcf1afe209833f4c948000dd57d2), finished 2026-12-11 08:13 UTC — recorded by the coordinator
**VALID WITH FIXES (all minor); no fatal or serious gap.** VALID: Lemma 1.1, L.1, L.1a–L.1d, L.2 (sharp: fails numerically at 1.02·κ_β), L.3, L.4, L.H1, L.H2, Theorem L.H,
L.10, L.10′. VALID WITH FIXES: L.9 (step (d): "as in (b)" must allow the pinned particle inside a coincidence block — move an end point that is not the pinned particle;
step (b): cite 𝒱(1−δ) = 𝒱(δ) for pairs whose difference is near 1), L.11 (status labels: K.4–K.6 are verified). Other fixes: credit Georgakopoulos–Kolountzakis in L.1b;
flag in §10 that double-precision (HM) values are unreliable in extreme ranges. Numerics: high-precision rechecks (40–80 digits) found no violation of L.2, (HM), L.9,
L.1d, L.3, L.10/L.10′; every apparent double-precision violation had the required sign. Novelty: L.1 known mechanism (Georgakopoulos–Kolountzakis comparison); L.H and
the merging monotonicity (L.9, L.10) NEW AS FAR AS WE CAN TELL (the Chebyshev-system tools behind L.H are classical). With the verified Theorem 16.12(a): (NS) under (H1)
refuted, pending the blind reconstruction.

## Blind reconstruction L (bc-752455d1…, `blind_reconstruction_L.md`, md5 c0f08d57acf7e56b23b23ad127ede0d0), finished 2026-12-11 08:16 UTC — recorded by the coordinator
Level 1, clean access (paper v9, constructor_J/K, blind_reconstruction_K, `blind_statements_L.md`). **R1–R6 PROVED; no correction; R4 in a stronger form.** Own routes:
R1 (one-sided Riemann inequality) by splitting Φ₁ = y^{−β} + F with a power-mean step and F decreasing and concave; R2(a) (existence and uniqueness of equilibria) by
convexity and minimization, without the †-marked Theorem 15.12; R2(b) (merging lemma) from R4, the force balance at the neighbour and R1 at t = 0 (the hypothesis on the
gap on the other side is not needed); R3(a) (log-convexity of ψ) by Cauchy–Schwarz on the series; R3(b) (monotone harmonic measure) by a four-point inequality
("non-crossing beats crossing", from log-convexity and symmetry of ψ), weak-to-strict monotonicity and continuity in the weights; R4 (merging never shrinks the other
gaps) by integrating η along the constrained equilibria, strict, and also for the two gaps next to the merged particle; R5(a), (b) by merging from the equally spaced
configuration and rational approximation; R6 from R5(b) and Theorem 16.12(a). Black boxes: Lemma 3.6, Corollary 3.7, Lemma 15.1, Theorem 16.12(a), the statement (NS).

## Coordinator's verdict, twelfth pass (2026-12-11 08:20 UTC)
**VERIFIED (hostile audit L: VALID WITH FIXES, all minor; blind reconstruction L, level 1: R1–R6 proved by independent routes).** Verified by two passes: the comparison
principle and uniqueness of equilibria (L.1, L.1b; R2(a)); the one-sided Riemann inequality (L.2; R1); the merging lemma (L.3; R2(b)); the strict log-convexity of ψ and
the monotone harmonic measure theorem (L.H1, L.H; R3); merging never shrinks the other gaps (L.9; R4); the gap theorem (L.10, L.10′; R5): every discrete periodic
k-reflectionless configuration satisfies γ_r ≥ κ_β²(c_r+c_{r+1})/Σc, κ_β = (1−β)^{1/β}; and, with the verified Theorem 16.12(a), **Corollary L.11 (R6): for every
1-periodic ν⋆ with (★) and (ν⋆)_na ≠ 0, the measure T_#ν⋆ for the limit minimizer is k-reflectionless, satisfies PLG(2M⋆/κ_β²) and (H1), has ν(A″) = (ν⋆)_na([0,1)) > 0
and ν_na ≤ (2M⋆/κ_β²)m₁. Hence (NS) under (H1) is FALSE.** Single pass: L.4 and L.1c/L.1d as stated (L.1d's strict increase of the adjacent gaps also follows from the
blind's stronger R4); the blind's stronger forms of R2(b) and R4. Required fixes: hostile L's (labels of K.4–K.6 as verified; L.9(d) pinned particle in a coincidence
block; L.9(b) 𝒱(1−δ) = 𝒱(δ); credit Georgakopoulos–Kolountzakis in L.1b; §10 double-precision caveat). Novelty: L.H and the merging monotonicity NEW AS FAR AS WE CAN
TELL. **N060 stays PARTIAL (substantially stronger):** the structure statement (NS) of the paper fails even under (H1); open: whether (H1) holds near accumulation points
of atoms in general (H1-loc), whether the non-atomic part can be singular, the full description. Paper version 10 writer launched.
Correction to the twelfth-pass verdict (coordinator, 2026-12-11 08:40 UTC): the blind's R2(a) reconstructs existence and uniqueness of equilibria (L.1b) by its
own convexity argument, and its R2(b)–R5 take routes that do not pass through the comparison principle. So the comparison principle L.1, the pinned barriers L.1a and the
two-row lemma L.H2 are, as statements, checked by the hostile audit only (single pass); they are proof tools of the two-pass statements L.3, L.H, L.9, L.10. The
two-pass statements are exactly those of R1–R6 (L.2; existence and uniqueness L.1b; L.3; L.H1 and L.H; L.9; L.10, L.10′; L.11).

## Thirteenth pass (constructor M, finished 2026-12-11 09:36 UTC = 01:36 PT; `constructor_M.md`, 308 lines, md5 616ea16fe2d5df6f7ce838b1105bb0ae) — UNAUDITED; audit commissioned
Target: structure of ALL periodic k-reflectionless measures. **Claimed Theorem M** (ν ≠ 0 1-periodic k-reflectionless, M = ν([0,1))): M.0 (X, X^± ≤ 𝒲 everywhere; re-proves
the † remark); M.1 (id minimizes ℐ_ν over 𝒯 for ν⋆ = ν: convexity along id + s(T₁ − id), right derivative ½(𝒲 − A) with A the straddle function integrated against the
Stieltjes measure of T₁, A ≤ 𝒲); M.2 (ν is reflectionless iff id minimizes ℐ_ν); M.3 (minimizers exactly T with T − id constant ν-a.e.; re-proves Lemma unique †); M.4
(ν is a vague limit of discrete periodic reflectionless configurations of mass ≤ M keeping the first n atoms exactly); M.5 (PLG(2M/κ_β²), (H1), ν_na ≤ (2M/κ_β²)m₁); M.6
(atom gap law g = κ_β²ν({a})/M); M.6′ (two-point gap law); M.7 (gap measure ≥ κ_β²ν_at/M); §5: general periods, product measures in ℝ^d invariant under a hyperplane and
a transversal translation are weighted hyperplanes plus a bounded density, (H1-loc) holds and the singular part is purely atomic for all periodic reflectionless
measures; §5.4 extension to limits of periodic measures with bounded mean density (implication only).
Coordinator (2026-12-11 09:40 UTC): hostile audit M (bc-7acad883…) and blind reconstruction M (bc-8422968a…; level 1, R1–R6 of `blind_statements_M.md`) launched.

## Hostile audit M (bc-7acad883…, `audit_hostile_M.md`, md5 4dab58619b017e2b02997f8b6d5933b9), finished 2026-12-11 09:52 UTC — recorded by the coordinator
**VALID WITH FIXES (no mathematical gap).** VALID: M.0 (Fatou needs no finiteness; one-sided limits re-derived), M.1 (segment convexity including coinciding images and
images at distance 1; the monotone-convergence derivative; the jump decomposition needs no right-continuity of T₁ and covers atoms at jump points; sign correct;
finite-difference check of ℐ(T_s) against (𝒲 − A)/2 for three β), M.3, M.4, M.5, M.6, M.6′ (which even gives ν_na ≤ (M/(2κ_β²))m₁), M.7, §5.1, §5.3, §5.4 (implication).
VALID WITH FIXES: M.2 (F2: without (★), Theorem ND's class is the periodic reflectionless ν with ν_na ≠ 0), M.4 summary (F1: the approximants contain particles of the exact
atom weights at T_n(p_j) − c → p_j, not the atoms themselves), §5.2 (F3: the decomposition is in rotated coordinates). F4 (credit): McCann; Carrillo–Chipot–Huang /
Carrillo–Ferreira–Precioso; Carlen–Carvalho–Esposito–Lebowitz–Marra (ARMA 2009); the paper's Remark MP(c). Novelty: the mechanism (1D displacement convexity ⟹
Euler–Lagrange solutions minimize) is known; the periodic, (H1)-free statement for measures with atoms is NEW AS FAR AS WE CAN TELL.

## Blind reconstruction M (bc-8422968a…, `blind_reconstruction_M.md`, md5 c7805d1940f97cdd3e1a1f2e60c8263f), finished 2026-12-11 09:54 UTC — recorded by the coordinator
Level 1, clean access (paper v10, constructor_J/K/L, blind_reconstruction_K/L, `blind_statements_M.md`; no †/‡ result used as a black box). **All twelve items PROVED; no
mathematical correction.** R2(a) by a pairwise tangent-line comparison of 𝒱 (convex on [0,1]) with the jumps of T split into left and right parts, each paired with the
matching one-sided straddle function, Tonelli and R1; R3 by strict convexity (not the † Lemma unique); R4(a) for the whole sequence (not only a subsequence); R5(c) with the
stronger constant 2κ_β²; R6(b) with P read as the absolute value of the last coordinate of the rotated v. Re-proved the ‡ periodicity step of Lemma potential and checked
the ‡ step of Lemma periodiccrit. Black boxes: Lemma rearr, Lemma potential (statement), Proposition minrefl, Lemma nomerge, Proposition 16.2, Lemmas 16.5, 16.7, 16.8,
Theorem 16.12(a), Corollary 17.17, Theorem A, Remark reduction, Remark dilation.

## Coordinator's verdict, thirteenth pass (2026-12-11 09:58 UTC)
**VERIFIED (hostile audit M: VALID WITH FIXES, no mathematical gap; blind reconstruction M, level 1: all items proved).** Verified by two passes: **Theorem M** — for every
1-periodic k-reflectionless ν ≠ 0 with M = ν([0,1)): X, X^± ≤ 𝒲 everywhere (M.0); id minimizes ℐ_ν over 𝒯 (M.1), so a periodic ν ≠ 0 is k-reflectionless iff id minimizes
ℐ_ν (M.2); the minimizers are exactly the T with T − id constant ν-a.e. (M.3); ν is a vague limit of discrete periodic reflectionless configurations of mass ≤ M
containing particles of the exact atom weights converging to the atoms (M.4); PLG(2M/κ_β²), (H1), ν_na ≤ (2M/κ_β²)m₁ (M.5); the atom gap law κ_β²ν({a})/M (M.6), the
two-point gap law (M.6′), |[0,1) \ supp ν| ≥ κ_β²ν_at([0,1))/M (M.7); general periods by dilation (5.1); product measures in ℝ^d invariant under a hyperplane and one
transversal translation are weighted hyperplanes (each isolated by a slab ∝ its weight) plus a bounded density, in rotated coordinates (5.2); for periodic measures
(H1-loc) holds and the singular part is purely atomic (5.3). Single pass: the improved constants (M.6′ density M/(2κ_β²), hostile; R5(c) with 2κ_β², blind); the
whole-sequence convergence in R4(a) (blind); §5.4 (implication, hostile only). Required fixes F1–F4 (wording; credit McCann, Carrillo et al., Carlen et al.).
Novelty: mechanism known (1D displacement convexity); the periodic (H1)-free statement with atoms NEW AS FAR AS WE CAN TELL. **N060 stays PARTIAL (substantially
stronger):** the structure of periodic reflectionless measures is now determined up to the variational characterization; open: (H1-loc) and singular parts for
non-periodic measures; the full description. Paper version 11 writer launched.

## Fourteenth pass (constructor N, finished 2026-12-11 11:10 UTC = 03:10 PT; `constructor_N.md`, 762 lines, md5 65140185a05564b2f1a83ff4dc772af6) — UNAUDITED; audit commissioned
Target: non-periodic k-reflectionless measures: (A) (H1-loc), (B) singular continuous parts. **Claimed: (B) answered negatively — for every k-reflectionless ν the
non-atomic part is absolutely continuous, with locally bounded density near every point that ν charges on both sides (Corollary N.12′). (A) not decided; reduced
(N.12″) to the local finiteness of the atom–atom energy Σ_{j≠l} w_j w_l |p_j − p_l|^{−β}.** Claimed [proved]: N.0 (good windows: endpoints of finite upper density;
W^Ω continuous, strictly decreasing); N.1′ (window straddle identity; everywhere bounds); N.1 (window minimality: E_Ω(T) ≥ E_Ω(id), equality iff T = id ν-a.e.; the
line form of Theorem M's M.1 without (H1) or periodicity); N.2 ((L1) for compactly supported rearrangements); N.3 (discrete window problems: unique strictly ordered
minimizers, comparison without pinning, convergence with atoms kept); N.4 (Frostman bound, exponent β/2); N.5, N.5′ (monotone harmonic measure in a window with the
exterior as a ground node); N.6, N.6′ (merging never shrinks other gaps in a window, also with particles at the walls); N.8a (continuum window equilibrium, unique, no
atoms, discrete minimizers converge); N.11 (one-sided atom gap law); N.12a (its support is an interval with a C^∞ density, by elliptic regularity); N.12 (ν_na ≤ C_* m₁
on (a′,b′) via run stretching and counting); N.12′; N.12″. Conditional: N.7–N.10 (superseded for (B); (A) via (Base_win), (Atom_win), supported numerically).
Coordinator (2026-12-11 11:20 UTC): hostile audit N (bc-335e690d…) and blind reconstruction N (bc-0328391e…; level 1, R1–R7 of `blind_statements_N.md`) launched.

## Blind reconstruction N (bc-0328391e…, `blind_reconstruction_N.md`, md5 b593249cbcbc947b9d93f94092983e87), finished 2026-12-11 11:32 UTC — recorded by the coordinator
Level 1, clean access (paper v11, constructor_J–M, blind_reconstruction_K–M, `blind_statements_N.md`; black boxes: the definitions, the window field, Proposition WI in its
verified case, Theorem F; no numerics). **R1–R7 PROVED; R2(c) PROVED WITH CORRECTION; two implicit hypotheses made explicit.** R1 (window minimality) for ν ≠ 0 (for
ν = 0 the field is not strictly decreasing and c is not unique), via the window straddle identity a.e., Fatou for bounds at every point, and an exact tangent-line
identity; R2(a), (b) proved; **R2(c) correction:** the atom cells must approach the atoms uniformly, Σ_{j≤n}(|J_j^{(n)}| − w_j) → 0 (e.g. J_j^{(n)} = J_j); with the
per-j reading only, a long cell around J_n can survive and produce a spurious atom (whether a reflectionless ν realizing this exists was not decided) — the
constructor's standard partitions satisfy the uniform condition (Σ ≤ 2n m_n ≤ 1/n); R3 (window harmonic measure) via the ground node as a node of the cycle,
log-convexity of ψ, a two-row sign lemma and connectedness; R4 (window merging, walls allowed) by adding atoms of mass ε at a and b (particles stay off the walls), the
R3 harmonic measure as the velocity of the constrained minimizers, then ε → 0; R5 (continuum window equilibrium) for m > 0; R6(a), (b) (no singular continuous part)
by R4 with finitely many imposed atoms, the R5 limit for the atom-free partitions, then infinitely many atoms; R7 from R6.

## Hostile audit N (bc-335e690d…, `audit_hostile_N.md`, md5 3e34aa4e09bf6907067ef24d1b93ab55), finished 2026-12-11 11:43 UTC — recorded by the coordinator
**No [proved] claim invalid.** VALID: N.0, N.1′, N.1, N.2, N.3, N.4, N.5a/N.5b/N.5, N.5′, N.6, N.6′ (step (L) holds near the walls), N.11a/N.11b/N.11, N.12a, N.12 (Step 2:
merging the atom pieces turns the base partition into the final one and the runs stay consecutive), N.12′, N.12″. VALID WITH FIXES: N.8a (no atoms: the interaction
of the moved mass with the rest of μ_eq is ε·o(δ^{1−β}), not O(εδ), split |y − p| < 2δ and ≥ 2δ, using that the rest has no atom at p; conclusion unchanged).
Cosmetic: delete "along the reversed list" in N.5a; rename the block index b in N.11; tidy constants in N.6′(L); correct the §8 side bounds; clarify one integral in N.2.
Proposition WI is used only for good windows. Numerics: 21 merge paths (12 with a particle leaving a wall), no gap shrank beyond rounding (−2.1·10⁻¹²); a direct Step 2
test: run gaps grew in all 86 solved trials. (A) remains open.

## Coordinator's verdict, fourteenth pass (2026-12-11 11:48 UTC)
**VERIFIED (hostile audit N: all claims VALID or VALID WITH FIXES; blind reconstruction N, level 1: R1–R7 proved, R2(c) with correction).** Verified by two passes:
window minimality (N.1, N.1′; R1, for ν ≠ 0 not a single atom); discrete window problems (N.3(a), (b); R2(a), (b)) and their convergence under the uniform hypothesis
Σ_{j≤n}(|J_j^{(n)}| − w_j) → 0 (R2(c) as corrected; satisfied by the standard partitions used in N.7–N.12, Σ ≤ 2n m_n ≤ 1/n); the grounded monotone harmonic measure
(N.5; R3); merging monotonicity in a window, walls allowed (N.6′; R4); the continuum window equilibrium (N.8a with the fix, N.12a; R5); **N.12, N.12′: for every
k-reflectionless measure ν the non-atomic part is absolutely continuous, with a locally bounded density near every point that ν charges on both sides — no
k-reflectionless measure has a singular continuous part (R6)**; N.12″: near such a point (H1) holds iff the atom–atom energy is locally finite (R7). Single pass: N.2,
N.4, N.5′, N.11 (hostile only); the conditional N.7–N.10. Novelty: NEW AS FAR AS WE CAN TELL. **N060 stays PARTIAL (substantially stronger):** the singular question of
the paper is answered negatively for all reflectionless measures; open: (H1-loc) for non-periodic measures (equivalently the local atom–atom energy), the full
description. Paper version 12 writer launched.

## Fifteenth pass (constructor O, finished 2026-12-11 12:47 UTC = 04:47 PT; `constructor_O.md`, 406 lines, md5 84e5977348f6f59e6145ad65c75f6e0a) — UNAUDITED; audit commissioned
Target: (H1-loc) for non-periodic measures. **Claimed Theorem O.7: every k-reflectionless ν (not a single atom) satisfies (H1) near every x ∈ A′ with inf S < x < sup S
(including one-sided points at gap endpoints); Corollary O.8: E(K) < ∞ for every compact K avoiding A′ ∩ {inf S, sup S}, so (H1) holds whenever S is unbounded above and
below or inf S, sup S ∉ A′.** Claimed [proved]: O.1 (atom identities: L(p) − R(p) = c − W^Ω(p), W_ν(p) = c); O.2 (one side of each atom suffices, via the force balance
and the density bound of Theorem 19.12); O.3 (two-atom gap identity); O.4 (one-sided empty intervals of length κw ⟹ (H1-loc), packing); O.5 (semi-discrete window
problem with one cell kept as a continuum piece, density ≤ C_*); O.6 (one-sided gap law: every atom inside the window has an empty side of length κ_β w/C_*; uses
the single-pass N.11a/N.11b, re-proved or checked here); O.7, O.8; O.9 (the window equilibrium does not reach a far left wall). Conditional: O.10 (the edge case
x = inf S ∈ A′, on (E1′), (E2)). [numerical] both gaps ≥ 1.57 × the bound in 92 solves.
Coordinator (2026-12-11 12:52 UTC): hostile audit O (bc-4d5edef4…) and blind reconstruction O (bc-740f924b…; level 1, R1–R4 of `blind_statements_O.md`) launched.
Final assembly moved to ~08:00 PT.

## Hostile audit O (bc-4d5edef4…, `audit_hostile_O.md`, md5 004fe6f7dd3aa9cd5d2c6c6beda5711c), finished 2026-12-11 12:59 UTC — recorded by the coordinator
**No gap; VALID WITH minor fixes.** VALID: O.1 (Theorem IP* verified and (H1)-free; X^± = Z with equality, no limit needed), O.3, O.4 (packing re-derived with
constants and the use of O.2(b)), O.5 (C_* is the constant of Theorem 19.12: the proof uses only J ⊂ 𝒰, the same approximation error over 𝒰 and f_eq ≤ C_* on
Q_eq(𝒰); cosmetic F3), O.6 (N.11a and N.11b re-checked in full — N.11b allows entries below the wall, which the left shift needs; the limit step keeps only the side of
the empty interval), O.7, O.8, O.9. VALID WITH FIXES: O.2 (F1: in the one-sided-growth example add r^{−β}ν(I) to the bound on R_I(p); F2: choose η < δ; the density bound
near x is legitimate since Theorem 19.12 only needs mass beyond a′ and b′). O.10 correctly tagged conditional (proof a sketch). Citation fixes: include the proofs of
N.11a and N.11b (not in the paper); cite version-12 labels. Numerics agree. Novelty: nothing found. (H1-loc) away from the ends of the support established, pending the
blind reconstruction; open only at finite inf S or sup S lying in A′.

## Blind reconstruction O (bc-740f924b…, `blind_reconstruction_O.md`, md5 1b7071ca0fe69da81effc9b0bda9d50b), finished 2026-12-11 13:08 UTC — recorded by the coordinator
Level 1, clean access (paper v12, constructor_L/M/N, blind_reconstruction_N, `blind_statements_O.md`; no †/‡ result used). **R1–R4 PROVED; no correction.** R1 (atom
identities) via Theorem IP*, Proposition WI (good windows) and splitting the field (the † atoms corollary not used); R2 (one-sided empty intervals ⟹ (H1-loc)) via the
disjoint empty intervals bounding Σ_p w_p(L(p) + R(p)) and Theorem 19.12 for the non-atomic part (the hypothesis x ∈ A′ is not needed); R3 (one-sided gap law) by its own
route: the atom's particle fixed in the discrete window problem, a comparison principle and monotonicity in the fixed position, comparison with the atom's mass as a
continuum piece (exact density bound ≤ C_* via Theorems 19.9 and 19.11(d)), a one-sided Riemann inequality, Jensen and κ_β < 1/2 for barriers on both sides, the gap
surviving the limit by Proposition 19.5(c); R4 from R3, R2, IP*, Proposition FE and a Lebesgue-number covering.

## Coordinator's verdict, fifteenth pass (2026-12-11 13:12 UTC)
**VERIFIED (hostile audit O: no gap, minor fixes; blind reconstruction O, level 1: R1–R4 proved, own route for R3).** Verified by two passes: O.1 (atom identities, R1);
O.2 + O.4 (one-sided empty intervals of length κw ⟹ (H1-loc), R2); O.6 (one-sided gap law: every atom inside a window has an empty side of length κ_β w/C_*, R3 — the
constructor's proof uses N.11a/N.11b, now checked by the hostile audits of passes 14 and 15, and the blind proved R3 by another route); **O.7, O.8 (R4): every
k-reflectionless ν (not a single atom) satisfies (H1) near every x ∈ A′ with inf S < x < sup S; E(K) < ∞ for every compact K avoiding A′ ∩ {inf S, sup S}; so ν satisfies
(H1) whenever S is unbounded above and below or inf S, sup S ∉ A′.** Single pass: O.3, O.5 as stated, O.9 (hostile only); O.10 conditional. Required fixes: F1, F2
(O.2), F3 (O.5), include the proofs of N.11a/N.11b, version-12 labels. Novelty: NEW AS FAR AS WE CAN TELL. **N060 stays PARTIAL (substantially stronger):** open: (H1)
at a finite end of the support lying in A′ (O.10 conditional), and the full description. Paper version 13 writer launched.

## Sixteenth pass (constructor P, finished 2026-12-11 14:14 UTC = 06:14 PT; `constructor_P.md`, 346 lines, md5 f4a811a525f579a6c3854e97f2e47b5f) — UNAUDITED; audit commissioned
Target: (H1-loc) at a finite end of the support in A′. **Claimed Theorem P.5: if x = inf S (or sup S) is finite and in A′, then E((x−r,x+r)) < ∞ for some r > 0; with
Corollary 20.9, EVERY k-reflectionless measure satisfies (H1).** Claimed [proved]: P.1 (edge straddle bounds, weights and growth near the end); P.2 (counting criterion);
P.3 ((E2): the first discrete particle tends to the soft edge α; uniform convergence of quantiles on (0,u]); P.4 (∫(y−α)^{−β}dμ_eq ≤ F(α)); P.7 (a finite measure on (c,d)
with a.e.-constant field and finite one-sided pushes at c and d is zero); P.8 ((E1′): f_eq = O((t−α)^{β/2})); P.5 (Theorem 19.12, Lemmas 20.4–20.5, Theorem 20.6 and
Proposition 20.2 rerun with a′ = a); P.6 (every self-similar k-reflectionless measure satisfies (H1)). [numerical] a model window matches P.3 and P.8.
Coordinator (2026-12-11 14:18 UTC): hostile audit P (bc-e1a57b06…) and blind reconstruction P (bc-2ff4f8dc…; level 1, R1–R5 of `blind_statements_P.md`) launched.

## Hostile audit P (bc-e1a57b06…, `audit_hostile_P.md`, md5 aa8a79af05a09dcc131ae9422d2a0b21), finished 2026-12-11 14:28 UTC — recorded by the coordinator
**No fatal error; the proof of (H1-loc) at a finite end of the support in A′ holds, so every k-reflectionless measure satisfies (H1) (pending the blind).** VALID: P.1,
P.3, P.4 (sharp: Π(α) = F(α) to 15 digits at a model soft edge), P.7 (numerics on the Martin-kernel densities of (−1,1)), P.8, P.6. VALID WITH FIXES: P.2 (with a
non-atomic part near x add Σν_na([x,p_i)); the pointer "(by P.1(c))" needs γ < β/2 — the γ < β claim follows from the N(t) route), P.5 (Step B(1): state why cells exist
on the left of the atom cell J; status: the edge version of Step B uses the write-up route and so rests on the † Lemmas 20.4–20.5, re-read here without error).
**Mandatory scope fix:** (H1) can be dropped only where it is assumed for a k-reflectionless measure, not "from every statement": by Proposition G, t_+^{β/2−1}dt is a
counterexample to the converse of lem:pointwise, the last line of lem:HS, Remark V(b), and lem:dirichlet for a general σ-harmonic measure. The † inputs (Lemmas 20.4,
20.5, Proposition 20.10, lem:dirichlet in the form used) were re-read without error. `code_P` table reproduced exactly.

## Blind reconstruction P (bc-2ff4f8dc…, `blind_reconstruction_P.md`, md5 ba86921acc8421da46d6c5510e8cf996), finished 2026-12-11 14:30 UTC — recorded by the coordinator
Level 1, clean access (paper v13, constructor_N/O, blind_reconstruction_N/O, `blind_statements_P.md`). **R1–R5 PROVED; no correction.** R1 (α > a; first particle → α;
uniform quantile convergence) — re-proved the † Proposition 20.10 (prop:edgewall); force balances summed left of a moving threshold, integrated in the threshold, with no
lower bound on cell masses. R2 (finite push at α; f_eq = O((t−α)^{β/2})) via P′ ≤ 0 on (a,α), a Poisson extension plus remainder decomposition, R3 kills the remainder.
R3 (uniqueness lemma) from the Poisson representation (end masses o(r^{β/2}) suffice). R4 by rerunning Sections 19–20 with 𝒰 = (0,u*], re-proving the † Lemmas 20.4
(lem:pinned) and 20.5 (lem:semidiscrete); with Corollary 20.9, every k-reflectionless measure satisfies (H1). R5 (self-similar) directly: admissibility of the edge gives
κ > β, then a scaling sum. Numerical model check of the edge exponent β/2 agrees.

## Coordinator's verdict, sixteenth pass (2026-12-11 14:33 UTC)
**VERIFIED (hostile audit P: no fatal error, fixes; blind reconstruction P, level 1: R1–R5 proved, own routes, re-proving the † inputs).** Verified by two passes: P.3
((E2)), P.4, P.8 ((E1′)), P.7 (uniqueness lemma), **P.5: (H1-loc) at a finite end of the support in A′; with Corollary 20.9, EVERY k-reflectionless measure satisfies
(H1)**; P.6 (self-similar measures satisfy (H1); the blind's direct scaling proof). Also: Lemmas 20.4, 20.5 and Proposition 20.10 (previously †) are now checked by the
hostile audits of passes 15–16 and re-proved by blind P (two passes). Required fixes: the scope fix (H1 dropped only where assumed for a k-reflectionless measure; not for
the converse of lem:pointwise, the last line of lem:HS, Remark V(b), lem:dirichlet for general σ-harmonic measures — counterexample t_+^{β/2−1}dt by Proposition G);
P.2 corrections; Step B(1). Novelty: NEW AS FAR AS WE CAN TELL. **N060 stays PARTIAL (substantially stronger):** the structure questions of the paper about (H1) and
singular parts are answered for all reflectionless measures on the line; open: the full description. Paper version 14 writer launched.

## Seventeenth pass (constructor Q, finished 2026-12-11 15:32 UTC = 07:32 PT; `constructor_Q.md`, md5 0c15cdbe8adfa7a22b73a1f8bba756c1) — UNAUDITED; audit commissioned
Target: a variational characterization of all reflectionless measures on the line. **Claimed Theorem Q:** for ν ≠ 0 with restricted growth, (a) k-reflectionless ⟺
(b) the window identity Γ_Ω(g) = c∫_Ω g dν on every good window (one c) ⟺ (c) id minimizes the confined window energy E_Ω^{(c)} on every good window (one c); "not a single
atom" not needed; (b)⇒(a), (c)⇒(a) via ℓ_ν(g) = −Γ_Ω(g) for mean-zero g ∈ Lip₀ supported in (a,b) and a two-sided first variation. **Corollary Q (rigidity):** if ν, ν′ are
k-reflectionless, ν not a single atom, and ν = ν′ off a compact set, then ν = ν′ and c = c′ (no same-mass or same-c hypothesis; the exclusion of single atoms is necessary:
δ_{0.1} vs δ_{−0.1}). In ℝ^d via Theorem A: reflectionless product measures agreeing outside a slab coincide unless one is a weighted hyperplane.
Coordinator (2026-12-11 15:36 UTC): hostile audit Q (bc-f869f3d9…, 30 min) and blind reconstruction Q (bc-01d7325e…, 35 min; R1–R3 of `blind_statements_Q.md`) launched.

## Hostile audit Q (bc-f869f3d9…, `audit_hostile_Q.md`, md5 c1aa46258142f4898561e3e83e7271c0), finished 2026-12-11 15:40 UTC — recorded by the coordinator
**VALID WITH FIXES (no fatal, serious or moderate error; fixes are wording/references).** Lemma Q.0 VALID WITH FIXES (good windows and W^Ω well defined under restricted
growth alone; correct "remaining set bounded" near a, b; eq:farbound is in §3); Lemma Q.1 VALID (signs against the §1.2 definition; the exterior-field constants cancel by
mean zero; numerical check to 4·10⁻¹⁵); Lemma Q.2 VALID; Theorem Q VALID WITH FIXES (the proof needs only directions vanishing near the endpoints; for g(a) ≥ 0 ≥ g(b), (c)
gives only an inequality; say "there exist" in (b₀), (c₀); add "ν ≠ 0, not a single atom" in the form asked); single atoms not needed — VALID; Lemma Q.7 VALID; Corollary Q
VALID WITH FIXES (it never uses window uniqueness: equal masses and equal c are conclusions; δ_{0.1}/δ_{−0.1} valid); ℝ^d consequence VALID WITH FIXES (same hyperplanes,
parallel slab).

## Blind reconstruction Q (bc-01d7325e…, `blind_reconstruction_Q.md`, md5 10a37ead1a96a74e1134d08231075c7b), finished 2026-12-11 15:43 UTC — recorded by the coordinator
Level 1, clean access. **R1–R3 PROVED.** R1 (the equivalence) via Γ_Ω(g) = −ℓ_ν(g) for mean-zero test functions inside a window; good windows and W^Ω need only
restricted growth; the single-atom exclusion is not needed (a single atom wδ_p satisfies (a)–(c) with c = W_ν(p), with a non-unique minimizer in (c)). R2 (rigidity) also
needs ν ≠ 0, which the setting gives (ν = 0, ν′ = δ₀ is a counterexample otherwise); its proof does not use Theorem windowmin: Theorem F makes the support unbounded, and
analyticity of the field of ν − ν′ kills all its moments. R3 via R2, Theorem A and Theorem F.

## Coordinator's verdict, seventeenth pass (2026-12-11 15:47 UTC)
**VERIFIED (hostile audit Q: VALID WITH FIXES, wording/references; blind reconstruction Q, level 1: R1–R3 proved).** Verified by two passes: **Theorem Q** — for ν ≠ 0
with restricted growth, k-reflectionless ⟺ window identity on every good window with one c ⟺ window minimality on every good window with one c (single atoms included);
**Corollary Q** — two k-reflectionless measures (ν ≠ 0 not a single atom) agreeing off a compact set coincide, with equal constants; the ℝ^d consequence for product
measures (same hyperplane direction, parallel slab), unless one is a weighted hyperplane. Required fixes: hostile F1–F5. Novelty: NEW AS FAR AS WE CAN TELL. **N060 stays
PARTIAL:** open: an explicit full description. Paper version 15 writer launched.

## Eighteenth pass (constructor R, finished 2026-12-11 16:31 UTC = 08:31 PT; `constructor_R.md`, md5 49e90af71a1d4fccf756ed8ba5596437) — UNAUDITED; audit commissioned
Target: half-line reflectionless measures of growth o(R^{1+β/2}). **Not decided; partial results claimed [proved]:** R.0 (vague limits of k-reflectionless measures with
uniformly small tails are k-reflectionless); R.1 (N(R) = ν([0,R]) regularly varying with index κ ⟹ single atom, or κ = 1+σ, or κ = 1+β, σ = β/2; so the conjecture holds for
regularly varying N of index < 1+σ); R.3 (β < κ < 1+σ and N = O(R^κ) ⟹ ∫(N/R^κ)² dR/R < ∞); R.4 (no N ≍ R^κ with κ ∈ [β, 1+σ); κ = β checked once). Open: index exactly
1+σ, irregular growth.
Coordinator (2026-12-11 16:35 UTC): hostile audit R (bc-d52e5b65…, 25 min) and blind reconstruction R (bc-599248dd…, 30 min; R1–R3 of `blind_statements_R.md`, R3 for
β < κ < 1+σ) launched. Any paper v16 will be drafted outside main.tex and copied in only after both paper audits confirm.

## Hostile audit R (bc-d52e5b65…, `audit_hostile_R.md`, md5 5b9ed2cd565e996e4f084f83cd682f2f), finished 2026-12-11 16:40 UTC — recorded by the coordinator
**No fatal, serious or moderate error; all fixes cosmetic.** R relies on no † or numerical v15 result (thm:I(iii), thm:K, cor:H1all, lem:symbol, lem:kernelG all doubly
checked). R.0 VALID WITH FIXES (A ≥ 2A₁+1 in the tail estimate; justify the uniform convergence of k(gν_n); state sup_n ν_n(compact) < ∞). R.1 VALID WITH FIXES (cite
Potter's theorem precisely; apply R.0 along sequences; the limit is exactly κt_+^{κ−1}dt, so no classification is needed; index 1+σ is attained by t_+^σdt, 1+β only not
excluded). R.3 VALID WITH FIXES (ϱ lives on (0,∞)). R.4(a) VALID. R.4(b), κ = β, VALID WITH FIXES (κ-uniform constants re-derived independently, numerics agree; fix
t^{−α−κ} ≤ 1 and the block start a ≥ log R₀).

## Blind reconstruction R (bc-599248dd…, `blind_reconstruction_R.md`, md5 5e7a39fafbc8fe85312c3bf109673d70), finished 2026-12-11 16:42 UTC — recorded by the coordinator
Level 1, clean access; no †/‡ result used. **R1–R3 PROVED (R3 including the optional κ = β).** R1 via mean-zero corrections and product vague convergence, with the uniform
tail bound for the far part. R2: Theorem K settles κ = 0; otherwise a blow-down limit (R1 and Potter bounds) gives κt_+^{κ−1}dt, and Theorem I(iii) then forces κ = 1+σ (a
stronger conclusion than the stated "κ ∈ {1+σ, 1+β}"). R3 by a windowed version of the log-scale Fourier argument of Theorem S, with Lemmas kernelG and symbol(d),
Corollary 21.7 and Lemma pointwise; it does not use R1.

## Coordinator's verdict, eighteenth pass (2026-12-11 16:46 UTC)
**VERIFIED (hostile audit R: VALID WITH FIXES, cosmetic; blind reconstruction R, level 1: R1–R3 proved).** Verified by two passes: R.0 (closure under vague limits with
uniformly small tails); R.1 (half-line, N regularly varying with index κ ⟹ single atom or κ ∈ {1+σ, 1+β}); R.4 (no N ≍ R^κ with β ≤ κ < 1+σ; the κ = β case re-derived by
the hostile audit and proved by the blind). Single pass: the blind's stronger form of R.1 (κ = 1+σ only); R.3 as stated (constructor and hostile). Required fixes:
hostile R's cosmetic fixes. Novelty: NEW AS FAR AS WE CAN TELL. **N060 stays PARTIAL:** open: half-line measures of irregular growth below R^{1+σ}; an explicit full
description. Paper version 16 to be drafted in a separate folder and copied into place only after both paper audits confirm.
Correction to the eighteenth-pass records (coordinator, 2026-12-11 16:55 UTC): the blind reconstruction's conclusion in R2 is κ ∈ {0, 1+σ, 1+β} with κ = 0 only for single
atoms — the same as the constructor's R.1; it does NOT exclude κ = 1+β (its phrase "forces κ = 1+σ" concerns 0 < κ < 1+β with κ ≠ 1+σ). So there is no stronger single-pass
form of R.1; the exceptional index 1+β is not excluded by any check.

## Nineteenth pass (constructor S, finished 2026-12-11 17:29 UTC = 09:29 PT; `constructor_S.md`, md5 b81c713a833deff59985e91e4a4e9935) — UNAUDITED; audit commissioned
**Claimed: the half-line conjecture (conj:growth): every k-reflectionless measure supported in [0,∞) with N(R) = o(R^{1+β/2}) is a single atom;** and if N = O(R^{1+β/2}) and
ν is not an atom, then N ≍ R^{1+β/2}. Proof at the critical exponent via nonnegativity of the window energy (lem:symbol(b),(d)): inner mass pushes (G > 0, total ≥ Φ(T₁)J_W,
Φ → ∞ by Theorem K), outer mass pulls (G < 0) and tends to 0. Target (B) (index 1+β) not attempted.
Coordinator (2026-12-11 17:33 UTC): hostile audit S (bc-6ceb038e…, 15 min) and blind reconstruction S (bc-85748723…, 20 min; R1–R2 of `blind_statements_S.md`) launched.

## Blind reconstruction S (bc-85748723…, `blind_reconstruction_S.md`, md5 7f022df0778dc93b99e8fbb55c242a2b), finished 2026-12-11 17:35 UTC — recorded by the coordinator
Level 1, clean access; no †/‡ result used. **R1, R2 PROVED WITH CORRECTION (both need ν ≠ 0; the zero measure meets the hypotheses).** Own route: translate ν far to the
right, so Theorem K drives the field constant c₁ to −∞; at the exponent 1+β/2 the window energy is nonnegative (lem:kernelG, lem:symbol(b),(d)); the cross term vanishes
where N/R^{1+β/2} is small, forcing c₁ ≥ 0 — a contradiction. R2 implies R1.

## Hostile audit S (bc-6ceb038e…, `audit_hostile_S.md`, md5 b2b64bda3d79f6ccbdb8bcf071971eec), finished 2026-12-11 17:36 UTC — recorded by the coordinator
**Both claims VALID WITH FIXES (presentational).** At κ = 1+σ the self-energy ≥ 0 follows from lem:kernelG and lem:symbol(b),(d) within their stated hypotheses; the signs
of G check out; Φ → ∞ by thm:K; the outer term tends to 0 under o(R^{1+σ}); independent quadrature matched the symbol formula to six digits. The dichotomy holds and is
consistent with t_+^σdt, thm:L, prop:G. Fixes: restate Steps 1–2 as a lemma for all κ ∈ [β, 1+β); justify the choice of T₁ and the existence of T_n; label the window
identity as new.

## Coordinator's verdict, nineteenth pass (2026-12-11 17:40 UTC)
**VERIFIED (hostile audit S: VALID WITH FIXES; blind reconstruction S, level 1: R1, R2 proved, with ν ≠ 0).** Verified by two passes: **every k-reflectionless measure
ν ≠ 0 supported in a half-line with N(R) = o(R^{1+β/2}) is a single atom (the paper's half-line growth conjecture); if N(R) = O(R^{1+β/2}) and ν is not a single atom,
then N(R) ≍ R^{1+β/2}.** Novelty: NEW AS FAR AS WE CAN TELL. **N060 stays PARTIAL:** open: half-line measures of growth ≍ R^{1+β/2} beyond the known examples; an explicit
full description. A paper version 17 will be drafted outside main.tex only if it can be audited and confirmed before the deadline; otherwise the paper write-up is pending.
Paper (coordinator, 2026-12-11 17:55 UTC): the nineteenth pass is in paper version 17 (FINAL, 154 pp.), drafted separately and copied into place after both paper audits confirmed.
