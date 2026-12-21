Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N225, long-range variance order R^{2d−α}, Theorem S)

Auditor: hostile auditor A (protocol `targets/ROLES.md`).
File audited: `targets/longrange-variance-order/constructor_A.md`, md5 at start 9e79732f91bc9934e79396c803bb6da0, 1051 lines
(checked 2026-12-21 10:10 PST; rechecked 10:29 PST, unchanged).

**VERDICT: VALID WITH FIXES.**

Theorem S (a)–(d) is correct as stated, in every dimension d ≥ 2. Part (a) holds for **all** R ≥ R_0, not only along a
sequence. I found no gap in the mathematics. Three fixes are required:

- **F1.** The literature and credit omit McAuley–Muirhead [MM25]. They prove the super-volume order R^{d+2} = R^{2d−α}
  (α = d−2) for cluster counts of the lattice Gaussian free field in every d ≥ 3, and lattice lower bounds of this order
  for a class of lattice fields.
- **F2.** One false sub-claim, which nothing depends on: "for every k ≥ 1" in Prop 7.2(i).
- **F3.** Two inaccuracies in the proposed sheet text: the normalisation of ν_⋆ against the sheet's cube (−R,R)^d, and
  the phrase "at generic levels".

---

## Per-claim table

"Verified" means checked line by line against the file, the verified targets [WN] and [LR], and the third-party sources
in the versions named below.

| # | Claim | Verdict | What was checked / notes |
|---|---|---|---|
| C1 | Prop 2.1, Cameron–Martin space H = q∗G, norm formula, H ⊂ C³_b, reproducing kernel K | VERIFIED | H = image of L² under φ ↦ q∗φ, with kernel {φ̂ = 0 a.e. on {q̂ ≠ 0}}, so H = q∗G and q∗L² = q∗G. The norm is the quotient norm. C³_b uses ∂^αq ∈ L² for \|α\| ≤ 3 ([LR] Lemma 4.1′(a), which needs only (H′)). |
| C2 | Prop 2.2, Cameron–Martin formula on C²(Ū) for Borel G ≥ 0 | VERIFIED | Cov(∂^αF(x), W(φ)) = ∂^α(q∗φ)(x) for \|α\| ≤ 2: differentiate under ∫q(x−y)φ(y)dy, dominated by ∂^αq ∈ L². Then apply the Gaussian-measure Cameron–Martin theorem on the separable Banach space C²(Ū). |
| C3 | Cor 2.3, the Hammersley–Chapman–Robbins form \|EΦ(F+q∗φ) − EΦ(F)\| ≤ √VarΦ √(e^{‖φ‖²}−1) | VERIFIED | Cauchy–Schwarz applied to E[(Φ−EΦ)(e^{W(φ)−‖φ‖²/2}−1)], with E(e^{W−‖φ‖²/2}−1)² = e^{‖φ‖²}−1. The case Var = ∞ is trivial, and EΦ = ∞ is handled by the split in the file. |
| C4 | Prop 3.1, path sensitivity E\|N_⋆(F+u_1) − N_⋆(F+u_0)\| ≤ C(1+\|ℓ\|+M)^d(R+2)^d sup\|u_1−u_0\| | VERIFIED | [WN] Cor 6.3 allows χ ≡ 0 and a non-centred field F + u_0 (checked in [WN] v2). Remark 3.4 also covers every use. Vertices are handled by [WN] Lemma 5.4 with m = 0. Step 2 chains [BMM25] Lemma 12 on the constancy intervals and Lemma 5.4 at the event times; see R1. Lemma 3.3 and the face count are fine. Kac–Rice is [AW09] Thm 6.2, which allows a non-zero mean. |
| C5 | Lemma 4.1, superadditivity and ν_⋆ = lim = sup | VERIFIED | Components contained in disjoint sub-cubes are distinct components contained in the big cube, so E N_⋆ is superadditive over tilings. Hence lim = sup. |
| C6 | Lemma 4.2, Gaussian decay of E N_⋆ and of ν_⋆ | VERIFIED | Each counted component contains, or bounds a region containing, a stratified critical point at height ≥ ℓ or ≤ ℓ as appropriate. The Kac–Rice bound on these points gives the stated Gaussian factor. |
| C7 | Lemma 4.3, ν_⋆ locally Lipschitz | VERIFIED | C4 with constant shifts u_0 = 0, u_1 = ℓ − ℓ′ (M = \|ℓ−ℓ′\|), divided by R^d. |
| C8 | Lemma 4.4, ν_⋆ > 0 at every level | VERIFIED | This is [LR] Lemma 8.1′ (verified), which needs only q ∈ L² and continuous paths. |
| C9 | Prop 4.5, uniform sandwich R^dν_⋆ − C(1+\|ℓ\|)^{d−1}R^{d−1} ≤ E N_⋆(R) ≤ R^dν_⋆ | VERIFIED | Checked the decomposition of components of Λ(mR)° into those inside a tile and those meeting a tile boundary. Also the injectivity into components of X ∩ facet, the factorials (d−1−k)! from unwinding [WN] Lemma 5.2(b), and simultaneous ℓ-regularity on all tiles (countable union of null events). |
| C10 | Theorem S(a): Var ≥ cR^{2d−α}L(R) at every (DC) level, R ≥ R_0 | VERIFIED | Details below the table. |
| C11 | Theorem S(b): positive-measure (DC) sets in every half-line | VERIFIED | Lipschitz ⟹ ν_⋆ is absolutely continuous and differentiable a.e. Positivity plus decay at ±∞ force ν_⋆′ < 0 on a positive-measure subset of (a,∞), and > 0 on one of (−∞,a). |
| C12 | Lemma 6.1, Dini–Zygmund | VERIFIED | Standard (Saks, Ch. VI §7). The proof given is correct. It is not needed once Lipschitz continuity is known. |
| C13 | Prop 7.1, (RV) ⟹ (LF), with σ_T² ∼ I_Θ(ψ)T^{−α}L(T) | VERIFIED | Potter bounds for measurable slowly varying L ([BGT87] Thm 1.5.6), including the case T\|w\| < X_1 in Claim B (see R2). Uniform convergence on \|z\| ≤ 1 via equi-Lipschitz bounds. U(0) > 0 needs Θ > 0. Numerics agree (see Numerics). |
| C14 | Prop 7.2, the example: (H′) in every order, (RV) with α = 2β−d, L ≡ 1, Θ ≡ c_{d,β}, and (S) | VERIFIED WITH FIX F2 | (i) The derivative bounds are correct, but "the hypotheses of [LR] Corollary LR hold for every k ≥ 1" is false: Corollary LR needs 2k > d−β. (ii) Substitution and monotone convergence are correct, and c_{d,β} < ∞. Numerically r·K(r) ↑ π³ for β = 2, and r^{0.6}K(r) ↑ c_{3,1.8} ≈ 35.23 (Riesz formula). (iii) Holds with any admissible k, or directly from q̂ = G > 0 off 0 ([LR] §6.3). |
| C15 | Theorem S(c): Var ≤ CR^{2d−α}L(R); ≍ at (DC) levels; example ≍ R^{3d−2β} | VERIFIED | Against the [BMM25] arXiv v2 source: Assumption 1, Theorem 4, Corollary 2(1). C³ paths from q ∈ C⁴ via [LR] Lemma 4.1′(b) with one more derivative. ∂^αK → 0. ∫_{Λ_{2R}}K̃ ≍ R^{d−α}L(R) by the uniform convergence theorem and Karamata (BGT Prop 1.5.8 or Thm 1.5.11; [BMM25] cite the latter). |
| C16 | d = 2: essentially [BMM22, Thm 2.7(2)] | VERIFIED (as a reading) | Checked [BMM22] Assumptions 2.1 and 2.5, Theorem 2.7 and Remark 2.10 in the arXiv v2 source. The comparison is right; one wording point is in R4. |
| C17 | Remark 1.3: the plan's literal (LF) fails for the example (d = 3, β = 2) | VERIFIED | q̂ = 2π²e^{−\|ξ\|}/\|ξ\| and K = 2π²arctan(\|x\|/2)/\|x\|, K(0) = π² (also numerically to 8 digits). The analyticity argument is correct. The ratio m_T(0) goes from 1 to U(0)/I > 1; numerically 1.00002 → 1.3936, limit 1.3943. |
| C18 | Extension of (a) to α ≥ 2 by this method fails | VERIFIED | R^dσ_{κR} ≍ R^{d−α/2}L^{1/2} ≤ R^{d−1}L^{1/2} when α ≥ 2. Negative control B: Tσ_T stays bounded and then decreases for β = 2.6. |
| C19 | Novelty: d = 2 known (essentially); d ≥ 3 NEW AS FAR AS WE CAN TELL | NEEDS FIX F1 | Correct for fields on ℝ^d, but [MM25] (lattice, d ≥ 3, order R^{d+2} = R^{2d−α}, exact asymptotics) is not mentioned, and its §1.3 assertion that [BMM22]'s lower bound "translated to the setting of the GFF" gives R^{d+2} is not quoted. See Literature and credit. |

**C10 in detail (all of §5).**

- *All large R.* The Dini condition in each of the four forms gives \|ν_⋆(ℓ±h) − ν_⋆(ℓ)\| ≥ c_1h for **all** small h > 0
  of the appropriate sign. So the conclusion holds for every R ≥ R_0, not just along a sequence.
- *Where α < 2 enters.* Only through Tσ_T → ∞. This gives two things:
  1. The C²-norm of the shift σ_T m_T is O(1/(Tσ_T)) = o(1), by Lemma 1.2. So M stays bounded and the constant of C4
     is uniform.
  2. The boundary term satisfies R^{d−1} = o(R^dσ_{κR}).
- *Order of choices.* C_6 depends on M_* = 3 + λ^*, then κ from (LF3), then R_2 and R_0. Not circular. η ≤ 1 holds
  before M_T ≤ M_* is used.
- *Shift construction.* With φ = g_T/σ_T, ‖φ‖ = 1, the shift is σ_T m_T. The HCR bound gives
  Var ≥ (c′R^dσ_T)²/(e−1).
- *Last step.* σ_{κR}² ≥ c_0(κR)^{−α}L(κR) ≥ cR^{−α}L(R), since κ is fixed and L is slowly varying.

**Imports and integrability.** No step needs integrability of q or K beyond (H′):

- The [WN] lemmas use no property of q ([LR] table A21).
- [LR] Lemmas 4.1′ and 8.1′ need only ∂^αq ∈ L² and q ∈ L².
- Kac–Rice needs C² paths and non-degeneracy ([LR] Lemma 4.1′(c)).
- (c) uses [BMM25] Assumption 1, which asks for no integrability.

---

## Required fixes

### F1 (literature and credit: [MM25] must be cited). Affects C19, §10, the summary item 8, and the §12 credit.

**What is missing.**

- [MM25] = M. McAuley, S. Muirhead, arXiv:2501.14707, v2 of 12 October 2026, read in source.
  - Theorem 1.4: for the GFF on ℤ^d, d ≥ 3, at every non-critical level ℓ with μ′(ℓ) ≠ 0,
    Var[N_R(ℓ)] ∼ β_{d,1}(μ′(ℓ))²R^{d+2}. Since G(x) ∼ c_d\|x\|^{2−d}, this is the order R^{2d−α} with α = d−2, in
    every d ≥ 3. It includes α = 2 (d = 4) and α > 2 (d ≥ 5), which Theorem S does not reach.
  - Theorem 1.6: at ℓ_c, Var ≥ β_{d,1}μ′(ℓ_c)²R^{d+2}(1+o(1)) if μ′(ℓ_c) ≠ 0.
  - Theorem 1.10, under Assumption 1.8 (K(x) ∼ c\|x\|^{−α} + O(\|x\|^{−α−2}), K ≥ 0, invariant under coordinate
    reflections and permutations) and Assumption 1.9 (an independent i.i.d. component), with α = d−2: "the second item
    of Theorem 1.6 holds at every level for which μ′(ℓ) ≠ 0".
- MM25 §1.3 ("Related work"), quoted: "Translated to the setting of the GFF, [bmm24b] showed that, at all levels,
  Var[N_R(ℓ)] ≤ c_1R^{d+2}, and [bmm22] showed that, if μ′(ℓ) ≠ 0, Var[N_R(ℓ)] ≥ c_2R^{d+2} … Note that although
  [ns09,ns16,ns20,bmm22,bmm24b] studied smooth Gaussian fields, the proofs can be adapted to the (simpler) setting of
  discrete fields without much difficulty."
- [McA26] §1.1 itself also cites [MM25] (source line 137): "the analogue of the component count for a discrete Gaussian
  field f: ℤ^d → ℝ with long-range dependence has been studied using the Wiener chaos expansion [mm25]. This work proved
  variance asymptotics …".
- The sentence of [McA26b] §1 that §10 item 3 quotes begins with a clause the file drops (source of arXiv:2403.03033v3,
  line 565): "Analogous behaviour has recently been proven in [mm25] for a non-local functional of a discrete Gaussian
  field, while upper and lower variance bounds of the conjectured order have been established for the component count of
  smooth fields [bmm22,bmm24b]." Here "analogous behaviour" means variance of order n^{2d−β}L(n). So the papers the file
  quotes point to [MM25] themselves.

**Exact replacements in `constructor_A.md`.**

(a) Ledger row C19, Tag column. Replace "Novelty: d = 2 KNOWN (essentially); d ≥ 3 NEW AS FAR AS WE CAN TELL, with the
caveat of §10" by:

> Novelty: d = 2 KNOWN (essentially); d ≥ 3, fields on ℝ^d: NEW AS FAR AS WE CAN TELL, with the caveat of §10; the
> lattice analogue (GFF on ℤ^d, d ≥ 3, order R^{d+2} = R^{2d−α}, α = d−2) is KNOWN [MM25, Theorems 1.4, 1.6, 1.10]

(b) §10, add a fifth verbatim quote after item 4:

> 5. [MM25] (arXiv:2501.14707v2), §1.3: "Translated to the setting of the GFF, [bmm24b] showed that, at all levels,
>    Var[N_R(ℓ)] ≤ c_1R^{d+2}, and [bmm22] showed that, if μ′(ℓ) ≠ 0, Var[N_R(ℓ)] ≥ c_2R^{d+2} … Note that although
>    [ns09,ns16,ns20,bmm22,bmm24b] studied smooth Gaussian fields, the proofs can be adapted to the (simpler) setting of
>    discrete fields without much difficulty." Their Theorem 1.4 proves Var[N_R(ℓ)] ∼ β_{d,1}(μ′(ℓ))²R^{d+2} for the GFF
>    on ℤ^d, d ≥ 3, at non-critical levels with μ′(ℓ) ≠ 0. Their Theorem 1.10 proves the lower bound
>    Var[N_R(ℓ)] ≥ β_{d,1}(μ′(ℓ))²R^{d+2}(1+o(1)) at every level with μ′(ℓ) ≠ 0, for lattice fields with K ≥ 0
>    invariant under coordinate reflections and permutations, K(x) = c|x|^{2−d} + O(|x|^{−d}), and an independent i.i.d.
>    component.
>
> Also, in item 3 restore the first half of the quoted sentence of [McA26b]: "Analogous behaviour has recently been
> proven in [mm25] for a non-local functional of a discrete Gaussian field, while upper and lower variance bounds of the
> conjectured order have been established for the component count of smooth fields [8, 10]".

(c) §10 "Verdict", second bullet. Replace it by:

> - d ≥ 3, fields on ℝ^d: NEW AS FAR AS WE CAN TELL. We found no written proof of Var N_⋆ ≥ cR^{2d−α} (or of any
>   super-volume lower bound) for the component counts of a stationary Gaussian field on ℝ^d, d ≥ 3. For lattice fields
>   the super-volume order is KNOWN: [MM25, Theorem 1.4] (GFF on ℤ^d, d ≥ 3, exact asymptotics of order
>   R^{d+2} = R^{2d−α} with α = d−2, by chaos expansion) and [MM25, Theorem 1.10] (lower bound for a class of lattice
>   fields with covariance ∼ c|x|^{2−d}).

(d) §10 "Novelty caveat", add a bullet after the second one:

> - [MM25, §1.3] say that the lower bound of [BMM22], translated to the GFF on ℤ^d, d ≥ 3, gives Var ≥ cR^{d+2}, and
>   that the smooth-field proofs adapt to discrete fields "without much difficulty"; [MM25] prove the lattice analogue
>   with exact asymptotics, including α ≥ 2.

(e) Summary item 8 ("§9–§10, scope and novelty"). After "…citing only the planar [BMM22] for the lower half." insert:

> For the lattice GFF on ℤ^d, d ≥ 3, [MM25] prove the order R^{d+2} = R^{2d−α} (α = d−2) with exact constants.

(f) §12 credit: use the credit block of "LaTeX I would accept" below. It adds the [MM25] bullet and restricts "new as far
as we can tell" to fields on ℝ^d.

(g) §13: add the reference

> - [MM25] M. McAuley, S. Muirhead, *Limit theorems for the number of sign and level-set clusters of the Gaussian free
>   field*, arXiv:2501.14707 (v1 January 2025, v2 October 2026). Numbering of v2: Theorem 1.4 (variance asymptotics),
>   Theorem 1.6 (critical level), Assumptions 1.8–1.9 and Theorem 1.10 (general lattice fields); §1.3 "Related work".

### F2 (Prop 7.2(i): "for every k ≥ 1" is false). Affects C14.

[LR] Corollary LR (verified; `targets/whitenoise-longrange/constructor_A.md`, line 105) requires 2k > d − β. For d ≥ 6,
every β in the range (d/2, d/2+1) has d − β > d/2 − 1 ≥ 2, so k = 1 is not admissible. For d = 5 the same happens when
β ≤ 3. Nothing downstream depends on k = 1: (iii) needs one admissible k, and [LR] §6.3 even gives q̂ = G > 0 off 0.

Exact replacement in Prop 7.2(i). Replace

> In particular q ∈ C^∞ satisfies (H′) in every order, and the hypotheses of [LR] Corollary LR hold for every k ≥ 1.

by

> In particular q ∈ C^∞ satisfies (H′) in every order, and the hypotheses of [LR] Corollary LR hold for every integer k
> with 2k > d − β, e.g. k = ⌊d/4⌋ + 1 (since d − β < d/2). Moreover q̂ is continuous and strictly positive on
> ℝ^d∖{0} ([LR] §6.3).

In the proof of (iii), replace "By (i) and [LR] Corollary LR (verified), q̂ has a continuous representative g on
ℝ^d∖{0} with g ≢ 0." by

> By (i) and [LR] Corollary LR (verified), applied with k = ⌊d/4⌋ + 1, q̂ has a continuous representative g on ℝ^d∖{0}
> with g ≢ 0 (indeed g = G > 0, [LR] §6.3).

### F3 (proposed sheet text: normalisation and "generic"). Affects §12 only. The file's internal convention Λ(R) = [−R/2, R/2]^d is consistent.

(a) The sheet's N_⋆(R) counts components in the open cube (−R,R)^d, of volume (2R)^d ("as in (3)"). So
lim R^{−d}E N_⋆(R) is 2^d times the mean number of components per unit volume. The sandwich as written stays true,
with C changed, because both sides scale the same way. Only the descriptive phrase is wrong. In §12:

- replace "Let $\nu_\star(\ell):=\lim_{R\to\infty}R^{-d}\,\mathbb E N_\star(R)$ be the mean number of components per unit
  volume." by "Let $N_{\mathrm{LS}}(R)$ and $N_{\mathrm{ES}}(R)$ be as in (3), and let
  $\nu_\star(\ell):=\lim_{R\to\infty}(2R)^{-d}\,\mathbb E N_\star(R)$ be the mean number of components per unit volume.";
- replace "$R^d\nu_\star(\ell)-C(1+|\ell|)^{d-1}R^{d-1}\le\mathbb EN_\star(R)\le R^d\nu_\star(\ell)$" by
  "$(2R)^d\nu_\star(\ell)-C(1+|\ell|)^{d-1}R^{d-1}\le\mathbb EN_\star(R)\le(2R)^d\nu_\star(\ell)$".

(b) "At generic levels" (twice, in the quote title and the item title) overstates (b). (b) gives positive-measure sets in
every half-line, not almost every level: ν_⋆′ = 0 on a set of positive measure is not excluded. Replacements:

- quote title: "variance of order $R^{2d-\alpha}$ at levels where the mean density has a non-zero one-sided Dini
  derivative";
- item title: "\emph{Super-volume lower bound.}"

---

## Optional remarks

- **R1 (§3, Step 2).** State the choice explicitly: at each event time θ_i, take 0 < κ_i < min(κ_0(i), ½ of the gaps to
  the neighbouring event times), where κ_0(i) is the constant of [WN] Lemma 5.4. The chaining is then visibly
  well-defined. The argument is already correct.
- **R2 (Prop 7.1, Claim B).** Use D := max(1, 2ρ_ψ), with supp ψ ⊂ B(0, ρ_ψ), so that the case split T|w| < X_1 /
  T|w| ≥ X_1 covers the bump support without comment.
- **R3 (§12 proof in brief).** "(of order 1/κ for the kernels above)" should read "(at most of order 1/κ for the kernels
  above)". For radial kernels and a radial smooth ψ the flatness error is in fact O(κ^{−2}). Numerically η(κ,T) ≈ 0.75κ^{−2}
  for β = 2, d = 3, uniformly in T ∈ {100, 1000}.
- **R4 (§9 and §12, the d = 2 comparison).** [BMM22, Theorem 2.7] also allows non-isotropic fields. Assumption 2.1
  normalises Cov∇f = cI_2 by a linear change of variables, and the theorem is stated for open rectangles centred at the
  origin, so for a non-isotropic field it applies to parallelograms. Isotropy is needed only for the explicit levels of
  [BMM18, Corollary 1.19]. Suggested wording for "our hypothesis is stated in physical space and covers non-isotropic
  kernels": "our hypothesis is stated in physical space rather than through a spectral density bounded below near the
  origin, and the domains are squares for every kernel".
- **R5 (§13 references).**
  - [McA26b]: Ann. Appl. Probab. **36** (2026), no. 1, 146–205; DOI 10.1214/25-AAP2228; arXiv:2403.03033.
  - [Ham50]: Crossref gives J. Roy. Statist. Soc. Ser. B **12** (1950), no. 2, 192–229, DOI
    10.1111/j.2517-6161.1950.tb00056.x; the range 192–240 includes the printed discussion.
  - [CR51]: add no. 4 and DOI 10.1214/aoms/1177729548.
  - [BMM22]: add DOI 10.2140/pmp.2022.3.105.
- **R6 (§10, how routine the d ≥ 3 case is).** Worth one sentence in the file. [BMM22]'s route uses Chatterjee's lemma
  together with the planar second-moment bound for critical points in shrinking height windows of Muirhead
  (*Statist. Probab. Lett.* 2020; [BMM22] §3, citing its Theorem 1.3). So a d ≥ 3 transcription of [BMM22] would need a
  d-dimensional version of that bound. The first-moment route of this file avoids it. This supports "expected, with a
  different and shorter proof" rather than "verbatim extension".
- **R7.** (S) is a genuine extra hypothesis of (c); it does not follow from (H′). The file states it. For the example it
  follows from q̂ = G > 0 without Corollary LR.
- **R8.** The remark in §8 on the [BMM25] restatement of [BMM22] is correct: the source has R^{2−β}L(R) where the planar
  order is R^{4−β}L(R).

---

## Literature and credit

**Question.** Is a lower bound of larger than volume order, in particular R^{2d−α}, for component counts of a long-range
field in d ≥ 3 already in print, or announced with proof?

**Answer.**

- **KNOWN for lattice fields.** [MM25] (arXiv:2501.14707; v1 24 January 2025, v2 12 October 2026, no journal reference
  yet):
  - Theorem 1.4: Var[N_R(ℓ)] ∼ β_{d,1}(μ′(ℓ))²R^{d+2} for the number N_R(ℓ) of clusters of {f > ℓ} and {f < ℓ}
    contained in [−R,R]^d (their "level-set clusters"), for the GFF on ℤ^d, every d ≥ 3, at non-critical levels with
    μ′(ℓ) ≠ 0. This is R^{2d−α} with α = d−2, including α ≥ 2.
  - Theorem 1.6: the analogous lower bound at ℓ_c when μ′(ℓ_c) ≠ 0.
  - Theorem 1.10: the lower bound β_{d,1}μ′(ℓ)²R^{d+2}(1+o(1)) at every level with μ′(ℓ) ≠ 0, for lattice fields with
    K ≥ 0 invariant under coordinate reflections and permutations, K(x) = c|x|^{2−d} + O(|x|^{−d}), and an independent
    i.i.d. component.

  The method is a Wiener chaos expansion: the first chaos carries R^{d+2}. The constructor's file does not mention this.
- **NEW AS FAR AS WE CAN TELL for stationary Gaussian fields on ℝ^d, d ≥ 3.** No written proof of any super-volume lower
  bound for the component counts was found. It is, however, stated as known by the specialists:
  - [BMM22, §2.3]: the method "in principle works equally well for Gaussian fields in higher dimensions".
  - [McA26, §1.1] (v2, 25 February 2026): c_1R^{2d−α} ≤ Var ≤ c_2R^{2d−α} in every dimension, citing [bmm22, bmm24b] =
    [BMM22, BMM25].
  - [McA26b, §1] (Ann. Appl. Probab. 36 (2026)): "Analogous behaviour has recently been proven in [mm25] for a
    non-local functional of a discrete Gaussian field, while upper and lower variance bounds of the conjectured order
    have been established for the component count of smooth fields [bmm22,bmm24b]" = [BMM22, BMM25].
  - [MM25, §1.3]: [BMM22]'s bound "translated to the setting of the GFF" gives Var ≥ c_2R^{d+2}, and the proofs adapt
    "without much difficulty".
  - [BMM25, §1] itself (v2, October 2025): "the existing second-order results are limited to variance bounds which are
    mostly sub-optimal and apply only to planar fields". [McA26], [McA26b] and [MM25] each cite the planar [BMM22] for
    the continuum lower bound.

**Credit I would give.** Theorem S(a) in d ≥ 3 is a written proof of a bound that the specialists regard as known, or as
a routine extension of [BMM22].

- The level-shift strategy is [BMM22]'s.
- The proof is genuinely different and shorter. It uses the HCR form of the Cameron–Martin bound plus a first-moment
  path sensitivity bound, and needs no second moments of critical points. [BMM22]'s planar input, the shrinking-window
  second-moment bound, has no d-dimensional version that we found stated (R6).
- The lattice analogue, with exact asymptotics and including α ≥ 2, is [MM25].
- Technical additions: a physical-space hypothesis, anisotropic (RV) kernels, the white-noise class under (H′) with
  q ∈ C³, and the regularity, decay and positivity of ν_⋆ in d dimensions.

Suggested label: "new as far as we can tell for fields on ℝ^d, d ≥ 3; expected; the lattice analogue is [MM25]". In
d = 2 it is essentially [BMM22, Theorem 2.7(2)], as the file says.

**Searches done** (all on 2026-12-21, between 10:12 and 10:28 PST).

1. *Sources read in full source form (in /tmp):*
   - [BMM22] arXiv:1908.10708v2;
   - [BMM25] arXiv:2303.07823v2 (Assumption 1, Lemmas 2 and 12, Theorem 4, Corollary 2, §1.2.1);
   - [McA26] arXiv:2601.04002v2 (§1.1, including line 137 on [MM25]);
   - [McA26b] arXiv:2403.03033v3;
   - [MM25] arXiv:2501.14707v2 (§§1.1–1.5);
   - Beliaev's survey arXiv:2207.13448, "Smooth Gaussian fields and percolation", Probab. Surveys 2023. Its variance
     section states only the planar [BMM22] lower bound and the short-range d-dimensional result.
2. *arXiv API* (export.arxiv.org, newest first, 50 results each). Topic queries, with entry counts:
   - `all:"excursion set" AND variance AND components` (8);
   - `all:"level set" AND components AND variance AND Gaussian` (6);
   - `abs:"long-range" AND abs:excursion AND abs:Gaussian` (4);
   - `abs:"component count" AND abs:Gaussian` (9);
   - `abs:"number of connected components" AND Gaussian AND variance` (4);
   - `abs:"nodal domains" AND variance AND "lower bound"` (0);
   - `abs:"regularly varying" AND Gaussian AND excursion` (4);
   - `abs:clusters AND "Gaussian free field" AND variance` (5);
   - `abs:"Betti numbers" AND "long-range"` (0).

   Author queries `au:X AND cat:math.PR`, for X = McAuley, Muirhead, Beliaev, Rivera, Severo, Vanneuville, Priya,
   Sodin, Nazarov, Kiro (2021–2026 entries screened).

   Relevant hits (none gives a continuum d ≥ 3 super-volume lower bound for counts):
   - [MM25];
   - [McA26];
   - [McA26b];
   - Beliaev–Hegde arXiv:2606.15630 (abstract read: excursion *volume* fluctuations converge to fractional Gaussian
     fields; a local functional);
   - Beliaev–Hegde arXiv:2602.20434 (title screened: high local maxima);
   - Gass–Marinucci–Peccati–Pistolato–Stecconi arXiv:2512.17076 (abstract read, source searched: uniform random waves
     on manifolds, a norm-constrained non-Gaussian high-frequency model. Component counts enter only through a
     cancellation of the first two chaoses; the variance lower bounds proved are for the excursion area, via the fourth
     chaos. Not a stationary Gaussian field on ℝ^d, and no lower bound for counts);
   - Cheng–Liu–Shao–Xu arXiv:2610.37240 (abstract read: CLT rates for the unbounded component);
   - Cheng–He–Shi arXiv:2612.00704 (abstract read: cluster extent and mass);
   - Chiarini–Muirhead–Nitzschner arXiv:2612.04062, Feldheim–Feldheim–Muirhead arXiv:2605.20587 and Muirhead–Wigman
     arXiv:2604.22567 (titles screened: disconnection, persistence, sign-balance; not about count variances).
3. *Citation indices.*
   - OpenAlex `filter=cites:W2971119844` ([BMM22]): 15 citing works. OpenAlex `filter=cites:W4407379190` ([BMM25]):
     5 citing works.
   - A second citation index (public graph API), citations of DOI 10.2140/pmp.2022.3.105: 17 citing works.
   - Besides [MM25], the citing works are BMM24, BMM25, McA26, McA26b, Gass–Stecconi, Peccati–Stecconi,
     Sartori(–Wigman), Kabluchko–Sartori–Wigman, Gayet, Dewan–Muirhead, Nazarov–Sodin, Beliaev (survey),
     Lachièze-Rey, Muirhead (2020), BMM20, and Maini (arXiv:2507.00704). None has a d ≥ 3 super-volume lower bound for
     counts.
4. *Web search* (one query: "variance number of excursion set components long-range Gaussian field dimension d≥3 lower
   bound R^{2d-alpha} 2026"). Hits: [McA26], [BMM25], [MM25], [BMM24]. The engine's own summary credited [McA26] to the
   wrong authors; it was ignored, and only primary sources were used.
5. *Theses.* McAuley's DPhil thesis "Excursion sets of planar Gaussian fields" (Oxford, 2020, DOI 10.5287/ora-qyxnqvng1,
   found via OpenAlex) is planar by title and scope; not read.
6. *Not searched:* MathSciNet and zbMATH (no access), commercial "cited by" search engines, conference proceedings.

---

## Numerics (evidence only)

Code: `code_audit_A/lf_numerics.py`; output: `code_audit_A/lf_numerics_output.txt`. Run with `nice -n 10`, pinned to
2 cores, single-threaded BLAS, about 25 s.

**Method.** d = 3. All quantities are computed through radial Fourier integrals:

- σ_T² = (2π)^{−3}∫|ψ̂(Tξ)|²K̂(ξ)dξ;
- (K∗ψ_T)(x) = (2π)^{−3}∫ψ̂(Tξ)K̂(ξ)e^{ix·ξ}dξ.

The bump is ψ̂ = j⁴ with j(u) = 3(sin u − u cos u)/u³, i.e. ψ is the four-fold self-convolution of the normalised unit
ball. It is radial, nonnegative, nonincreasing, C², supported in |x| ≤ 4, with ∫ψ = 1.

| Test | Claim tested | Result |
|---|---|---|
| 1 | Remark 1.3: K(x) = 2π²arctan(\|x\|/2)/\|x\|, K(0) = π² for β = 2 | Fourier quadrature equals the closed form to 8 digits at r = 0, 0.5, 2, 10, 50. r·K(r) = 9.15, 27.11, 30.61, 30.97 at r = 1, 10, 100, 1000, increasing to π³ = 31.006. |
| 2 | (LF1) and (LF2), and Remark 1.3's two limits, β = 2 (α = 1) | T·σ_T² = 0.0987, 0.983, 7.76, 17.12, 19.06, 19.27 at T = 0.01, …, 1000, converging to I = 19.2925. m_T(0) = 1.00002, 1.0020, 1.0989, 1.3348, 1.3878, 1.3936, from 1 to U(0)/I = 1.3943 > 1. So the plan's literal (LF) (m_T(0) ≡ λ) fails, as claimed. T·σ_T = 0.03, …, 138.8, growing like √T. |
| 3 | (LF3), β = 2: η(κ,T) at the cube corner \|x\| = √3T/κ | T = 100: 1.7e−1, 4.6e−2, 1.2e−2, 3.0e−3, 7.5e−4 for κ = 2, 4, 8, 16, 32. T = 1000: the same to 2%. So lim_κ limsup_T η = 0, with η ≈ 0.75κ^{−2} (R3). |
| 4 | Example β = 1.8 (α = 0.6) | r^{0.6}K(r) = 17.12, 30.28, 34.44, 35.12 at r = 1, 5, 25, 125, increasing to c_{3,1.8} = π^{3/2}Γ(0.3)Γ(0.6)²/(Γ(0.9)²Γ(1.2)) ≈ 35.23. T^{0.6}σ_T² converges (25.48 at T = 100, 25.56 at T = 1000), and m_T(0) → 1.222. |
| 5 | Negative control A: Gaussian kernel (short range) | T³σ_T² → 0.461 (σ_T² ≍ T^{−d}). T^{1.99}σ_T² = 0.23, 0.045, 0.0044 → 0, and Tσ_T = 0.48, 0.21, 0.068 → 0. (LF1) fails for every α < 2, as it must, since the variance is of volume order there. |
| 6 | Negative control B: β = 2.6 (α = 2.2 ≥ 2) | T^{2.2}σ_T² = 2.2, 16.8, 30.3, 36.9, converging slowly. Tσ_T = 1.48, 3.26, 3.47, 3.05: bounded and eventually decreasing (∝ T^{−0.1}). So R^dσ_{κR} = O(R^{d−1}), and §5 gives nothing, consistent with C18. |

No numerics on actual component counts were attempted. Within the time budget a simulation could not separate R^{2d−α}
from R^d at the accessible scales. The numerics support the analytic claims C13, C14(ii), C17 and C18.

---

## LaTeX I would accept

To be inserted after the credit paragraph of item (8). The item number is left as (N). It uses the sheet's macros
(\R, \mathbb E) and keys already in the bibliography, plus the new keys Ham50, CR51 and BGT87 given below.

```latex
\begin{quote}
\textbf{Partial result (Q2, long-range white-noise fields in every dimension): variance of order $R^{2d-\alpha}$ at levels where the mean density has a non-zero one-sided Dini derivative.}

Let $d\ge2$ and $F=q*W$ with $q$ as in (8): $q\in C^3$ is real, $q\not\equiv0$, and $|\partial^\alpha q(x)|\le A(1+|x|)^{-\beta}$ for all $x$
and all $|\alpha|\le3$, for some $A<\infty$ and $\beta>d/2$; the hypothesis on $\tilde q$ is not needed here. Let $K(x)=\int q(x+z)q(z)\,dz$ be
the covariance, and assume that
\[
K(x)=|x|^{-\alpha}L(|x|)\bigl(\Theta(x/|x|)+o(1)\bigr)\qquad(|x|\to\infty),
\]
where $0<\alpha<\min(2,d)$, $L$ is slowly varying and $\Theta$ is continuous and positive on the unit sphere. Let $N_{\mathrm{LS}}(R)$ and
$N_{\mathrm{ES}}(R)$ be as in (3), and let $\nu_\star(\ell):=\lim_{R\to\infty}(2R)^{-d}\,\mathbb E N_\star(R)$ be the mean number of components
per unit volume.
\begin{itemize}
\item[(N)] \emph{Super-volume lower bound.} For $\star\in\{\mathrm{LS},\mathrm{ES}\}$, $\nu_\star$ is locally Lipschitz on $\R$, positive at
every level, and tends to $0$ at $\pm\infty$. At every level $\ell$ with $D^+\nu_\star(\ell)<0$, $D_+\nu_\star(\ell)>0$, $D^-\nu_\star(\ell)<0$ or
$D_-\nu_\star(\ell)>0$ (one-sided Dini derivatives) there are $c>0$ and $R_0<\infty$ such that $\operatorname{Var}N_\star(R)\ge cR^{2d-\alpha}L(R)$
for all $R\ge R_0$. Such levels form a set of positive Lebesgue measure in every half-line. If moreover $q\in C^4$ with the same decay for
$|\alpha|\le4$, and the support of the spectral measure $|\hat q(\xi)|^2d\xi$ contains a non-empty open set, then
$\operatorname{Var}N_\star(R)\asymp R^{2d-\alpha}L(R)$ at these levels.
\end{itemize}
For $q=(1+|x|^2)^{-\beta/2}$ with $d/2<\beta<d/2+1$ all these hypotheses hold with $\alpha=2\beta-d$ and $L\equiv1$, so
$\operatorname{Var}N_\star(R)\asymp R^{3d-2\beta}$ at these levels, for both counts. More generally, the lower bound holds under a low-frequency
hypothesis in physical space: for a fixed bump $\psi\ge0$ with $\int\psi=1$, $\psi_T:=T^{-d}\psi(\cdot/T)$ and
$\sigma_T^2:=\iint\psi_T(x)\psi_T(y)K(x-y)\,dx\,dy$, it suffices that $\sigma_T^2\ge c_0T^{-\alpha}L(T)$ with $\alpha<2$, that
$|(K*\psi_T)(0)|/\sigma_T^2$ is bounded above and below by positive constants, and that
$\lim_{\kappa\to\infty}\limsup_{T\to\infty}\sup_{|x|_\infty\le T/\kappa}|(K*\psi_T)(x)-(K*\psi_T)(0)|/\sigma_T^2=0$.
\end{quote}

\noindent\emph{Proof in brief of (N).}
\begin{itemize}
\item \emph{Cameron--Martin.} The Cameron--Martin space of $q*W$ is $\{q*\varphi:\varphi\in L^2\}$. For $\varphi\in L^2$ and every Borel
functional $\Phi\ge0$ of the field, $|\mathbb E\Phi(F+q*\varphi)-\mathbb E\Phi(F)|\le\sqrt{\operatorname{Var}\Phi(F)}\,\sqrt{e^{\|\varphi\|_2^2}-1}$, by
the Cameron--Martin formula and the Cauchy--Schwarz inequality (the Hammersley--Chapman--Robbins inequality \cite{Ham50,CR51}). With
$\varphi:=\sigma_T^{-1}\,q(-\,\cdot)*\psi_T$ and $T=\kappa R$ one has $\|\varphi\|_2=1$, and the shift $q*\varphi=\sigma_T\,(K*\psi_T)/\sigma_T^2$
is, on the cube, within $\varepsilon_\kappa\sigma_T$ of the constant $\delta_T:=(K*\psi_T)(0)/\sigma_T$, where $|\delta_T|\asymp\sigma_T$ and
$\varepsilon_\kappa\to0$ as $\kappa\to\infty$. Its first and second derivatives are $O(1/(T\sigma_T))=o(1)$, since $\alpha<2$.
\item \emph{Sensitivity.} For deterministic $C^3$ functions $u_0,u_1$ with $C^2$ norms at most $M$ near the cube,
$\mathbb E|N_\star(R;F+u_1)-N_\star(R;F+u_0)|\le C(1+|\ell|+M)^dR^d\sup|u_1-u_0|$ for $R\ge1$. Along $F+u_0+\theta(u_1-u_0)$, $0\le\theta\le1$,
the count changes only at stratified critical points at level $\ell$, in the bulk or on a face of the cube. Almost surely these are
finitely many and non-degenerate, the count changes by at most their number, and their expected number is bounded by the Kac--Rice formula.
The ingredients are those of (3): genericity, the stratified Morse lemmas of \cite{BMM25}, and the multi-point jump lemma.
\item \emph{Mean count.} By superadditivity and a tiling, $\nu_\star$ exists and
$(2R)^d\nu_\star(\ell)-C(1+|\ell|)^{d-1}R^{d-1}\le\mathbb EN_\star(R)\le(2R)^d\nu_\star(\ell)$ for all $\ell$ and $R\ge1$. Sensitivity with
constant shifts makes $\nu_\star$ locally Lipschitz. It is positive by the support-theorem argument of (8), and has Gaussian decay by Kac--Rice.
\item \emph{Conclusion.} Adding a constant $\delta$ to the field moves the level from $\ell$ to $\ell-\delta$. The Dini condition gives
$|\nu_\star(\ell-\delta_T)-\nu_\star(\ell)|\ge c|\delta_T|$ for all large $T$, after choosing the sign of $\varphi$. By the mean-count bounds and
sensitivity, the shift then changes $\mathbb EN_\star(R)$ by at least $cR^d\sigma_T-CR^{d-1}-C\varepsilon_\kappa R^d\sigma_T\ge c'R^d\sigma_T$,
once $\kappa$ is fixed large, for all large $R$. Here $R^{d-1}=o(R^d\sigma_{\kappa R})$ is where $\alpha<2$ is used. The Cameron--Martin bound
gives $\operatorname{Var}N_\star(R)\ge c''R^{2d}\sigma_{\kappa R}^2\ge cR^{2d-\alpha}L(R)$. By Lebesgue's differentiation theorem, applied to
the Lipschitz function $\nu_\star$, which is positive and tends to $0$ at $\pm\infty$, the levels exist in every half-line.
\item \emph{Regularly varying kernels.} $T^\alpha\sigma_T^2/L(T)\to\iint\psi(x)\psi(y)\Theta(\tfrac{x-y}{|x-y|})|x-y|^{-\alpha}\,dx\,dy$, and
$T^\alpha(K*\psi_T)(Tz)/L(T)$ converges uniformly on $|z|\le1$ to a positive Lipschitz function, by Potter's bounds and the uniform
convergence theorem \cite{BGT87}. This gives the low-frequency hypothesis, with $\varepsilon_\kappa=O(1/\kappa)$. The upper bound is
\cite[Theorem~4]{BMM25} with Karamata's theorem \cite{BGT87}. For the example, $K(x)|x|^{2\beta-d}$ increases to a finite positive limit, and
$\hat q$ is continuous and positive off the origin, since $(1+|x|^2)^{-\beta/2}$ is a positive mixture of Gaussians.
\end{itemize}

\noindent\emph{Novelty and credit for (N).}
\begin{itemize}
\item For fields on $\R^d$ with $d\ge3$, (N) is new as far as we can tell: we found no written proof of a lower bound of larger than volume
order for these counts. It is, however, expected, and specialists state it as known. \cite[\S2.3]{BMM22} write that their method ``in
principle works equally well for Gaussian fields in higher dimensions''. \cite[\S1.1]{McA26} states $c_1R^{2d-\alpha}\le\operatorname{Var}\le
c_2R^{2d-\alpha}$ in every dimension, citing \cite{BMM22,BMM25}, whose lower bound is planar. \cite[\S1.3]{MM25} write that the lower bound of
\cite{BMM22}, translated to the Gaussian free field on $\mathbb Z^d$, gives $\operatorname{Var}\ge cR^{d+2}$ at levels where the derivative
of the cluster density is non-zero, the proofs adapting to discrete fields ``without much difficulty''.
\item For lattice fields the super-volume order is proved. For the Gaussian free field on $\mathbb Z^d$, $d\ge3$, whose covariance decays
like $|x|^{2-d}$ (so $\alpha=d-2$ and $R^{2d-\alpha}=R^{d+2}$), let $N_R(\ell)$ be the number of clusters of $\{f>\ell\}$ and
$\{f<\ell\}$ in a box of side $2R$, and $\mu(\ell)$ their density. \cite[Theorem~1.4]{MM25} prove $\operatorname{Var}N_R(\ell)\sim
\beta_{d,1}\mu'(\ell)^2R^{d+2}$ at non-critical levels with $\mu'(\ell)\ne0$, by a chaos expansion. \cite[Theorem~1.10]{MM25} prove the lower
bound $\operatorname{Var}N_R(\ell)\ge\beta_{d,1}\mu'(\ell)^2R^{d+2}(1+o(1))$ at every level with $\mu'(\ell)\ne0$, for lattice fields whose
covariance is non-negative, invariant under coordinate reflections and permutations, and equal to $c|x|^{2-d}+O(|x|^{-d})$, and which have
an independent i.i.d.\ component. These results include $\alpha\ge2$ ($d\ge4$), which
(N) does not reach.
\item The strategy (shift the level by an almost constant Cameron--Martin vector, and use a non-zero Dini derivative of the mean count) is
that of \cite{BMM22}. Their proof combines Chatterjee's lemma with a planar second-moment bound for critical points in shrinking height
windows. The proof of (N) uses only first moments (the Cameron--Martin bound and the sensitivity bound above), which makes the extension to
$d\ge3$ direct.
\item In the plane, (N) is essentially \cite[Theorem~2.7]{BMM22} (with \cite[Corollary~1.19]{BMM18} for explicit levels of isotropic
fields). The differences are minor: (N) assumes the decay of $K$ in physical space rather than a spectral density bounded below near the
origin, the domains are squares for every kernel, and the conclusion is a variance bound rather than a fluctuation bound.
\item Not covered: $\alpha\ge2$; levels at which no one-sided Dini derivative of $\nu_\star$ has the required sign (presumably including
the nodal level of $N_{\mathrm{LS}}$); explicit levels in $d\ge3$; balls.
\end{itemize}
```

**"Previous results" clause.** N225 has no separate Answer box. The header bullet "What remains: Q5; Q2 beyond
short-range fields, …" stays unchanged. Append at the end of the bullet "\emph{Q2, long-range fields (open).}", after
"(Section~Our progress).":

```latex
For the Gaussian free field on $\mathbb Z^d$, $d\ge3$, McAuley--Muirhead \cite[Theorem~1.4]{MM25} prove
$\operatorname{Var}N_R(\ell)\sim\beta_{d,1}\mu'(\ell)^2R^{d+2}$ for the number $N_R(\ell)$ of clusters of $\{f>\ell\}$ and $\{f<\ell\}$ in a box
of side $2R$, with density $\mu(\ell)$, at non-critical levels with $\mu'(\ell)\ne0$ (smaller orders occur where $\mu'(\ell)=0$); this is the
lattice analogue of the order $R^{2d-\alpha}$ with $\alpha=d-2$.
```

**Change to "What remains".** Replace the third bullet by:

```latex
\item For long-range white-noise fields, the order of the variance. When the covariance is regularly varying with index $\alpha<2$, (N)
gives a lower bound of order $R^{2d-\alpha}L(R)$ on sets of levels of positive measure in every half-line, and this is the exact order under
the hypotheses of the upper bound \cite[Corollary~2]{BMM25}. Open: $\alpha\ge2$ (possible for $d\ge3$), where for fields on $\R^d$ only (8)
and the upper bound of \cite[Corollary~2]{BMM25} are known, although for the lattice Gaussian free field ($\alpha=d-2$) the order
$R^{d+2}=R^{2d-\alpha}$ is proved in \cite{MM25}; the remaining levels, including the nodal level of the level-set count; and explicit levels
in $d\ge3$.
```

**Audit-record line.** Replace "item (8): \texttt{targets/whitenoise-longrange/AUDIT.md} (hostile audits and blind
reconstructions, December 2026)." by:

```latex
item (8): \texttt{targets/whitenoise-longrange/AUDIT.md}; item (N): \texttt{targets/longrange-variance-order/AUDIT.md} (hostile audits and
blind reconstructions, December 2026).
```

The sheet's existing disclosure sentence at the end of the section already covers (N), which goes in the same section.
No new disclosure sentence is needed.

**Bibitems.** Replace the existing BMM22 and MM25 entries, and add three new ones. All data were checked against
Crossref or the arXiv metadata on 2026-12-21.

```latex
\bibitem{BMM22} D.~Beliaev, M.~McAuley, S.~Muirhead, \emph{Fluctuations of the number of excursion sets of planar Gaussian fields}, Probab.\ Math.\ Phys.\ \textbf{3} (2022), no.~1, 105--144. DOI~10.2140/pmp.2022.3.105; arXiv:1908.10708.
\bibitem{MM25} M.~McAuley, S.~Muirhead, \emph{Limit theorems for the number of sign and level-set clusters of the Gaussian free field}, arXiv:2501.14707 (v2, 2026).
\bibitem{Ham50} J.~M.~Hammersley, \emph{On estimating restricted parameters}, J.\ Roy.\ Statist.\ Soc.\ Ser.\ B \textbf{12} (1950), no.~2, 192--229. DOI~10.1111/j.2517-6161.1950.tb00056.x.
\bibitem{CR51} D.~G.~Chapman, H.~Robbins, \emph{Minimum variance estimation without regularity assumptions}, Ann.\ Math.\ Statist.\ \textbf{22} (1951), no.~4, 581--586. DOI~10.1214/aoms/1177729548.
\bibitem{BGT87} N.~H.~Bingham, C.~M.~Goldie, J.~L.~Teugels, \emph{Regular Variation}, Encyclopedia Math.\ Appl.\ \textbf{27}, Cambridge University Press, Cambridge, 1987. DOI~10.1017/CBO9780511721434.
```

---

## Progress log (PT)

- 2026-12-21 10:10 PST. Started. md5 of constructor_A.md = 9e79732f91bc9934e79396c803bb6da0 (1051 lines). Read
  ROLES.md, constructor_A.md (all), AUDIT.md (coordinator summary), N225 sheet.
- 2026-12-21 10:10–10:18 PST. Read [WN] v2 and [LR] (verified targets) for every import. Downloaded the sources of BMM22,
  BMM25, BMM18, McA26, McA26b and MM25 to /tmp. Checked C1–C18 line by line (C4, C9 and C10 in detail). Checked BMM25
  Assumption 1, Lemmas 2 and 12, Theorem 4 and Corollary 2, and BMM22 Assumptions 2.1 and 2.5, Theorem 2.7 and
  Remark 2.10, in source.
- 2026-12-21 10:17–10:28 PST. Literature. Read MM25 §§1.1–1.5 (Theorems 1.4, 1.6, 1.10 found, not cited by the
  constructor) and McA26 §1.1. Ran arXiv API topic and author queries, OpenAlex and a second citation index,
  one web search, and Beliaev's survey. Checked bibliographic data on Crossref.
- 2026-12-21 10:24–10:27 PST. Numerics `code_audit_A/lf_numerics.py` (nice 10, 2 cores). All six tests as expected.
- 2026-12-21 10:29 PST. md5 rechecked (unchanged). Wrote all sections of this file.
- 2026-12-21 10:30–10:35 PST. Checks and refinements:
  - BMM22 §2.3 quote and the §3 use of Muirhead's planar shrinking-window bound, against the source;
  - the full sentence of McA26b §1, whose dropped first half cites MM25 (added to F1);
  - MM25 Assumption 1.8 symmetry;
  - gmp25 source searched (no count lower bound);
  - names of companies and products removed from this file.
- 2026-12-21 10:35 PST. End. md5 of constructor_A.md at end = 9e79732f91bc9934e79396c803bb6da0 (1051 lines):
  **unchanged** since the start. Nothing is left unchecked within the scope of the task. Not done, and outside the time
  budget: simulations of actual component counts; reading McAuley's planar thesis; MathSciNet and zbMATH searches.
