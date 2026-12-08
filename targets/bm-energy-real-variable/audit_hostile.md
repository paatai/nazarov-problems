# Hostile audit — N151 / P038-Q2, `constructor_A.md`

Auditor role: hostile auditor (`targets/ROLES.md`). No git writes; scratch code in `code_hostile/`.

## 0. Version audited, sources, what could not be checked

* Audited file: `targets/bm-energy-real-variable/constructor_A.md`, 504 lines, md5 `6711689d32fbf069e97b87595ee533f7`
  (verified), identical to its version at commit `9d38e07e` (the last commit touching it). Statement taken from `NOTE.md`.
* Sources actually read:
  * [MNH] J. Mashreghi, F. Nazarov, V. Havin, *Beurling–Malliavin multiplier theorem: the seventh proof*, St. Petersburg
    Math. J. 17 (2006) 699–744: a full-text copy of the English translation (text only, figures missing, formulas partly
    garbled by text extraction; kept in `/tmp`, not in the repository). Read: Intro, §§1.1–1.18, §§2.1–2.7.2,
    §§3.1–3.6.9, references.
  * [Va] I. Vasilyev, Anal. PDE 17 (2024), arXiv:2203.16674: the arXiv TeX source (in `/tmp`), read in full.
  * [BH] A. D. Baranov, V. P. Havin, *Admissible majorants for model subspaces, and arguments of inner functions*,
    Funct. Anal. Appl. 40 (2006), no. 4, doi:10.1007/s10688-006-0042-z. MNH cite it as "in preparation" and the
    constructor did not consult it. I obtained the text: Theorem 1.2 (statement and proof of necessity), Theorem 2.1
    (proof), Theorem 1.4 (statement), Corollaries 1.5–1.6.
* Cited statements that could **not** be checked against a source:
  1. The Havin–Mashreghi criterion [BH, Theorem 1.1] = [HMI/HMII]: its displayed formula (1) was lost in text
     extraction. I checked [BH, Theorem 1.2], which is the form actually needed, together with its proof from
     Theorem 1.1 and Theorem 2.1. I did not check [HMI, HMII] themselves.
  2. Fact (F) (M. Riesz–Smirnov) and Kolmogorov's weak-type (1,1) theorem: classical, not checked against a specific
     textbook. Their use is standard and correct; MNH themselves use Kolmogorov's theorem in §3.6.5.
  3. MNH formulas visible only in garbled form: (3.4) (the tilde/conjugation marks are lost), the constant in
     |J₁| ≤ (2/π)‖s′‖ in §1.11, and figures 3, 5–7. I re-derived the congruence h(Ω − log m) ∈ −πσx + πℤ + const
     from [BH, (8)] and Dyakonov's criterion; it agrees with the constructor.
  4. Everything checked against MNH, Va and BH matched what the constructor attributes to them, apart from the points
     listed under the individual results: the constant #N(a), the smoothness remark, and one §-number.

## 1. Conventions (§0) and the statement

* Normalisation of h: MNH §1.7 define h₀f = (1/π) p.v.∫ f(t)/(x − t) dt (spectral multiplier −i sgn ξ), and §3.6.2 gives
  h = h₀ + const on compactly supported f, with h f(x) = x h₀(f/t)(x) − ∫(f/t) dP. This is exactly the constructor's
  h f = (1/π)∫ f(t)(1/(x − t) + t/(1 + t²)) dt. MNH §3.6.1 identify h f with the boundary values of the conjugate
  harmonic function normalised by v(i) = 0, which matches ṽ in §0 (ṽ(0, 1) = 0). **Correct.**
* Black box (MNH Theorem 1, §1.14): "0 < ω ≤ 1, L(ω) > −∞, h(Ω) ∈ Lip(ℝ), ‖(hΩ)′‖_∞ < πσ ⇒ ω is σ-admissible", with
  H²_σ = {f ∈ L² : spec f ⊂ [0, σ]}. The constructor's version (Ω₁ ≥ 0, Ω₁ ∈ L¹(P), hΩ₁ ∈ Lip, ‖(hΩ₁)′‖ < πσ) is the
  same statement. [Va] writes the Hilbert transform without the factor 1/π (𝓗 = πh) and dP without 1/π, and quotes
  the threshold ‖(𝓗Ω)′‖ < πσ. That is a weaker, still true, form of MNH Theorem 1. The constructor uses MNH's
  normalisation throughout. **Correct.**
* The energy: MNH §3.4 (p. 730) put k = Ω/x "(without loss of generality, we assume that Ω ≡ 0 near the origin)" and
  E(k) = ∬((k(x) − k(y))/(x − y))² dx dy; p = ∞ version: ω_ε(x) = |Ext ω|(x + iε) = exp(−P_ε * Ω). So `NOTE.md` and the
  constructor use MNH's energy. All of the constructor's examples (E2, Proposition B, Example C) vanish near 0, so
  E(Ω/x) is meaningful for them. MNH say explicitly that they "have not managed to prove it by using our elementary
  approach" (the problem is open as stated in `NOTE.md`). **Correct.**
* Minor: §0 should say that "|f| ≤ ω" is meant a.e. (Lemma 2, Theorem A and Theorem D only give Ω₁ ≥ Ω a.e.). For
  continuous ω this is the same thing.

## 2. Lemma 1 (local Nazarov lemma without regularity) — **VALID** (cosmetic fixes only)

Checked against MNH §§2.6.2–2.7.1 and [Va, §2, Lemmas 2–4]:
* (a) The tails match MNH §2.7: t_p⁺(a) has 3^p cells of length |a|2^{−p} filling [ā + |a|Σ_{q<p}(3/2)^q,
  ā + |a|Σ_{q≤p}(3/2)^q); together with the mirror tail that is 2·3^p cells, and the annulus description in (a) is
  the same set. The annulus endpoints are multiples of |a|2^{−p}, so tail cells are dyadic. B and τ = {c ∈ B^max : c ⊆ I}
  are MNH's B_f and r (2.23). If A_M = ∅ then f < δ|a|/2 a.e. on every cell a, so f = 0 a.e. (countably many cells; no
  differentiation theorem needed).
* (b) This is MNH §2.7.1, property (i) ("long" cells), verbatim. Correct.
* (c) MNH §2.6.6 derive the geometry from property (ii) of §2.6.5, d(a, b) ≥ (3/2)^{k−1}|a| when |a| = 2^k|b|, k ≥ 2.
  Property (ii) is proved in §2.7.1 using **only** the tail structure and maximality in B_f; no property of f is used.
  So the constructor's claim "this is a statement about the tail construction only" is **true**. I also re-derived
  the three cases of §2.6.6.
  *Constant:* MNH and [Va] state #N(a) ≤ 9 ("at most four neighbours on each side"). With the closed condition
  d(a, b) ≤ 2|a| five cells of length |a|/2 fit on one side (e.g. a = [0, 1), b = [3, 3.5) has d = 2), so the
  correct bound is #N(a) ≤ 11. Only finiteness matters; A₀ changes by an absolute factor.
* (d) Item 1 and item 2 are correct. Item 3: the scaling (Hφ_b)′(x) = δ(Hφ)′((x − c_b)/|b|) is correct, and the
  I + II + III bounds of MNH §2.6.8 (constants 9‖(hφ*)′‖, 72, 108, with δ inserted) carry over. For points x outside
  ∪_b 2b, MNH use a separate monotonicity argument (§2.6.8, first paragraph). The constructor's sentence covers this
  only implicitly; add "for x outside ∪_b 2b use [MNH, §2.6.8, first paragraph]". Item 4: ∫φ_b ≤ (3/2)δ|b|²,
  1 + 2Σ_p 3^p4^{−p} = 7, total (21/2)δΣ|c|²; and δ|c|² ≤ 4(ess sup_c f)²/δ. All correct.
* *Remark after the proof (smoothness) is wrong, but harmlessly.* The cells of τ cannot accumulate. Fix any a₀ ∈ A_M.
  Every x ∈ I with |x − c_{a₀}| ≤ |I| lies in a tail cell of a₀ of length ≥ |a₀|2^{−p₀}, where p₀ depends only on
  |I|/|a₀|. So every cell of τ has length ≥ |a₀|2^{−p₀}, τ is **finite**, and F is a finite sum of C^∞ caps. [Va]'s
  claim F ∈ C^∞ (and MNH's) is correct, and the limiting argument the remark worries about is not needed. (A_M itself
  can be infinite; that does not matter.) Delete the remark or replace it with "τ is finite".
* Citation: the statement "Lemma 3 of [Va] (proof in [MNH, §2.6.6])" is accurate. [Va]'s Lemma 3 is stated for the
  system built from A_M of a V_β function, but its proof uses only the tail construction (re-derived).

## 3. Lemma 2 (global criterion) — **VALID WITH FIXES** (minor, fully specified)

All constants were re-checked. δ = η/(6A₀): an essential block contributes exactly δ, so there are finitely many.
2J_j = [2^{|j|−1}, 5·2^{|j|−1}) (for j > 0) contains x for at most three j. dist(x, (3/2)J_j) ≥ |J_j|/4 off 2J_j.
(hF_j)′ = −(1/π)∫F_j(t)(x − t)^{−2} dt off the support. The near-field bound is 3A₀δ = η/2 and the far-field bound is
(16/π)τ₁ = η/(2A₀) ≤ η/2. The bound ∫F_j dP ≤ (16/(9π))4^{−|j|}∫F_j holds. Σ|c′|² ≤ |c|² for disjoint c′ ⊂ c.
Fixes:
1. Lemma 1 needs δ ≤ 1. Add "WLOG η ≤ 6A₀".
2. hΩ₁ = B + Σ_j hF_j needs a limiting argument: S_M → Ω₁ in L¹(P), so hS_M → hΩ₁ in P-measure (Kolmogorov). The hS_M
   are η-Lipschitz uniformly in M, so by Arzelà–Ascoli hΩ₁ agrees a.e. with an η-Lipschitz function. This is exactly
   the argument of Theorem D(c), which should be cited here too.
3. The "≍" in the definition paragraph holds only for cells c ≠ J_j (as stated there). Harmless.

## 4. Theorem A and Examples E1, E2 — proof **VALID**; strictness **VALID**; novelty **KNOWN IN SUBSTANCE**

*Proof.* I re-derived every step. Step 1: ρ-window inside Ĵ_j, including the negative blocks and J_{−1}⁺ = J₀; the
exponent bookkeeping (H/2^{|j|})^{1+1/β} ≤ 2·4^{1/β}(κ_j2^{−|j|(1−β)})^{1/β}â_j is right. Step 2: (A2) in both cases.
Step 3: the overlap argument, including the case analysis b = a / b > a and the use of Step 1 to exclude
J_{j₁} ⊊ d. Step 4: Hölder twice, giving 32â_j + 64δ^{−β}κ_j2^{−|j|(1−β)}â_j^β. No error found.

*V_β ⊂ V_β^→ and strictness.* [Va, Def. 1]: for β < 1, V_β consists of **absolutely continuous** φ that are β-Hölder
on each J_j with Σ2^{−|j|}κ_j^{1/(1−β)} < ∞, and V_1 = Lip(ℝ). The inclusion with κ_j^→ = 2^{1−β}max(κ_j, κ_{j⁺}) is
correct (continuity at the common endpoint and concavity of t^β). E1 is discontinuous, so E1 ∉ V_β; E1 ∈ V_1^→ with κ = 1.
E2 is absolutely continuous, has Ω′ ≥ −1, ramp slope e^{√n} → ∞ (so E2 ∉ Lip), and
2^{−n}κ_n^{1/(1−β)} ≥ n^{−1}e^{β√n/(1−β)} → ∞ (so E2 ∉ V_β for every β < 1). E2's energy: the cases (1)–(5) for F_ρ,
E(T_n) ≤ H_n²(C + 2√n), the product estimate with ‖g_n‖ ≤ 2^{−n}, ‖g_n′‖ ≲ 4^{−n} (the needed gap between supp T_n and
∂J_n is ≥ 0.25·2^n for n ≥ 4), Σ(1 + √n)n^{−2} < ∞, and the cross-term sign. All correct.

*Significance (main issue of this section).* Theorem A gives nothing beyond the classical theorem, by an elementary
domination argument:
* **E1 and E2 are dominated by L¹(P) Lipschitz functions.** T_n ≤ (H_n − |x − x_n|)₊, and the E2 tooth is
  ≤ (H_n + w_n − |x − x_n|)₊. These tents are 1-Lipschitz, have disjoint supports inside J_n, and satisfy
  ∫ dP = O(n^{−2}). So full admissibility of e^{−E1}, e^{−E2} already follows from BM1 (or MNH Theorems 1 + 2).
* **Theorem A for β = 1 follows from BM1.** Let Ω ∈ L¹(P) ∩ L^∞_loc ∩ V_1^→ with κ = sup κ_j. Step 1 of the
  constructor gives Ω(x) = o(|x|). Put Ω′(x) = ess sup_t (Ω(t) − κ|t − x|). This is κ-Lipschitz, finite (by
  sublinear growth and local boundedness), and Ω′ ≥ Ω a.e.
  * Contributions from x − |x|/4 ≤ t < x are ≤ Ω(x) a.e. by (A1) (this range lies inside the window of (A1)).
  * Contributions from |t − x| > |x|/4 (either side) are ≤ C, by sublinear growth.
  * If Ω(t) − κ(t − x) > λ with x < t ≤ x + |x|/4, then (A1) gives Ω > λ a.e. on [t, 2t − x]. So the interval
    I_x = [x, 2t − x] lies inside Ĵ_j and satisfies |I_x ∩ {Ω > λ}| ≥ |I_x|/2.
  * The 1-D covering lemma (a subfamily of the I_x with overlap ≤ 2 covers any compact part of their union) then
    gives P({Ω′ > λ + C}) ≤ C′P({Ω > λ}). Here I_x ⊂ [x, 1.5x] for x > 0 and I_x ⊂ [x, x/2] for x < 0, so the
    density of P varies by a bounded factor on each I_x.
  Integrating in λ yields Ω′ + C ∈ L¹(P). Classical BM1 then makes e^{−Ω′−C} ≤ e^{−Ω} fully admissible.
* **β < 1** goes the same way and reduces to [Va, Theorem 1] (sketch, which I believe is routine):
  * blockwise envelopes Ω′_j(x) = ess sup_{t∈Ĵ_j, t≥x}(Ω(t) − κ̃_j(t − x)^β), with κ̃_j the maximum of the neighbouring
    constants, are β-Hölder on J_j with constant ≲ κ̃_j;
  * the same covering bound works for the concave modulus t^β (Ω(t) − κ(t − x)^β > λ forces Ω > λ on [t, 2t − x]);
  * β-Hölder "bridges" (M − κ̃_j|x − 2^{|j|}|^β)₊ at the block endpoints cost ≲ â_j, which is exactly the quantity
    bounded in Step 1;
  * a unit-scale mollification (cost Σ2^{−|j|}κ̃_j < ∞) gives absolute continuity.

So **Theorem A is KNOWN IN SUBSTANCE**: it is BM1 (β = 1) or [Va, Theorem 1] (β < 1) after an elementary one-sided
envelope. What is genuinely new is the one-sided Hadamard–Landau estimate (A2) together with the overlap Step 3, a
mild variant of [MNH, (2.14)] and [Va, Lemma 4]. Required fix: the sentence "So Theorem A gives full admissibility of
ω itself ... for finite-energy Ω outside Lip ∪ ⋃_β V_β" is literally true but misleading. Add the domination remark
and the envelope reduction, and drop "a class strictly larger than V_β" as a selling point. The class is larger, but
the set of weights it certifies is not, up to the envelope.

## 5. Lemma N and fact (F) — **VALID** (wording fix in other sections)

* (F) is the classical statement that if G, hG ∈ L¹(T) then the conjugate Poisson integral of G is the Poisson integral
  of hG (Smirnov: F = P[G] + iQ[G] lies in H^p for p < 1 and has L¹ boundary values, so F ∈ H¹). It transfers by the
  Cayley map (dP becomes normalised arc length, and h is the circle conjugation up to a constant). Correct.
* Proof: the translation identities, hG = D_a + c_a with |D_a| ≤ Lip(hΩ₁)·a, α(a, y) affine in y with α₁ = 0
  (∂_xṽ → 0 as y → ∞ by dominated convergence, since |∂_sQ_y(s)| ≤ 1/(π(s² + y²))), α₀ = 0, ∂_xṽ ≤ C₁,
  ∂_yu = −∂_xṽ ≥ −C₁, and Poisson convergence at Lebesgue points. All correct. Two-sided version: same.
* Hypothesis check: Lemma N uses that hΩ₁ is (two-sided) Lipschitz, to get hG ∈ L¹(P). MNH's one-sided refinement
  (§1.11, quoted: "h(Ω) ∈ Lip(ℝ) and (h(Ω))′ ≥ −πσ ... an arbitrary growth estimate (h(Ω))′ ≤ C suits us") also
  assumes hΩ ∈ Lip(ℝ). So Lemma N covers it and (B3) is right.
* Wording fix: in §4 "Meaning", §5 "Interpretation", §8 item 3 and ledger row 7, write "hΩ₁ Lipschitz with
  (hΩ₁)′ ≤ C₁" instead of "(hΩ₁)′ bounded above". Lemma N is not proved, and was not claimed, for hΩ₁ with downward
  jumps.

## 6. Proposition B — **VALID**; novelty **NEW AS FAR AS WE CAN TELL** (see §11)

* (B1) Re-derived: ∫Ω_j dP ≤ 8h_j/(25πL_j) ≤ h_j/L_j = 4j^{−3/2}. E(u) = 4π²∫|ξ||û|² = 2πD(Pu): the Fourier
  computations ∫|e^{2πihξ} − 1|²h^{−2}dh = 4π²|ξ| and D = 2π∫|ξ||û|² are right. Dirichlet's principle with the radial
  competitor gives D = π/L, so E(ψ_L) ≤ 2π²/L. Dilation invariance holds. The product estimate gives
  E(Ω_j/x) = O(h_j²/L_j) = O(j^{−2}), with ∫₀¹log² = 2. Cross terms are ≤ 0, then Fatou. Also r_j = 2^{j−2}e^{−j/4}
  ≥ 2^{0.63j−2}. Correct.
* (B2) Re-derived, constants included. Ω_ε ≥ H_j/2 near x_j. The choice of ξ_j off countably many null sets is fine.
  y_j = H_j/(4C₁) gives P_yΩ₂(ξ_j) ≥ H_j/4. The comparison 1/(t − ξ_j)² ≤ 1700/(1 + t²) holds (17·100 for |t| ≤ 4X_j,
  ≤ 5 beyond). Then T_j → 0 by dominated convergence, the near part is ≥ πH_j²/(32C₁),
  ∫_{N_j}Ω₂ dP ≥ 1/(96C₁j), and the N_j are disjoint. Correct, and the Ω version is the same.
* (B3) The direct proof that N_δ(Ω) = N_δ(Ω_ε) = ∞ is correct.
* Formulation of "the method": MNH §1.15 describe the two-step scheme: find Ω₁ ≥ Ω with hΩ₁ Lipschitz with small
  constant (their Theorem 2 for Lipschitz Ω), then apply Theorem 1. (B2) rules out even the weakest version: any
  additive constant, any upper derivative bound C₁, majorising Ω_ε − C₀ only. That is a fair formalisation. It does
  not rule out other real-variable routes; Theorem 1′ is one.
* Relation to known obstructions: MNH §1.18 / [BeH] give an Ω ∈ Lip ∩ L¹(P) for which no Ω₁ with ‖Ω₁ − Ω‖_∞ < ∞ has
  uniformly continuous hΩ₁. That is a different statement, about bounded perturbations of a weight for which BM1
  holds. Proposition B is about one-sided majorants of a finite-energy weight. The constructor should cite [BeH] as
  the closest relative.
* Easy strengthening worth noting (L^p version of the method): the same proof shows there is no Ω₁ ∈ L¹(P) with hΩ₁
  Lipschitz, (hΩ₁)′ ≤ C₁ and e^{Ω_ε − Ω₁} ∈ L^p(dx) for some p < ∞. For large j, the set
  {Ω₁ < Ω_ε − 1} ∩ [x_j − 1, x_j + 1] has measure ≤ e^{−p}∫_{[x_j−1, x_j+1]}e^{p(Ω_ε−Ω₁)} → 0, so ξ_j can be chosen
  with Ω₁(ξ_j) ≥ H_j/2 − 1, and the rest is unchanged.

## 7. Theorem 1′ — **VALID**; novelty **KNOWN** (immediate corollary of [BH, Theorems 1.2 and 1.4])

* Re-derived against MNH §§1.10–1.13. MNH's congruence (§1.10) is needed only modulo π, and the lower bound for J₁
  (§1.11) needs only "s = Lipschitz − nondecreasing". MNH's text confirms it: "J₁ is bounded below if s is the
  difference of a Lipschitz function and a monotone decreasing function". With φ = πσx + g (g Lipschitz,
  ‖g′‖ < πσ) both hold. The inversion formula h(h(s)) = −s + const for s ∈ L²(P) is MNH §3.6.2 (bounded s is in
  L²(P)). The polynomial correction is §1.13, with ‖(hγ_k)′‖ ≤ Const·A/k computed in MNH §3.6.4 (MNH's own
  cross-reference in §1.13 says "3.6.3"; the constructor copies it).
* MNH Theorem 1 is stated for 0 < ω ≤ 1. The extension to ω₁ = e^{−Ω₁} with Ω₁ = +∞ on a null set (zeros at the
  log singularities) is harmless, because only log ω₁ ∈ L¹(P) enters the outer-function construction. Correct.
* Novelty: the constructor already credits MNH §3.5.4. In fact Theorem 1′ is an immediate corollary of [BH]:
  * φ = 2πσx + 2g is absolutely continuous and increasing with φ′ ∈ [2πσ − 2‖g′‖, 2πσ + 2‖g′‖] ⊂ (0, ∞). Taking d_n
    with φ(d_n) = 2πn gives Osc(φ, I_n) = 2π and the integral condition (5) with C = 2‖φ′‖_∞, so φ is mainly
    increasing.
  * [BH, Theorem 1.4] then gives φ = 2h(log m) + 2πk + γ with m ∈ L^∞ ∩ L², log m ∈ L¹(Π).
  * Since 2πσx + 2hΩ₁ = φ + 2π(integer), the sufficiency part of [BH, Theorem 1.2] (Θ = e^{2πiσz}, K_Θ = H²_σ) gives
    e^{−Ω₁} ∈ Adm(Θ).

  See also Mashreghi–Pouryayevali, *Argument of outer functions on the real line* (2007): increasing bi-Lipschitz
  functions are arguments of outer functions. So **KNOWN**. The self-contained write-up via MNH §§1.10–1.13 is fine;
  the credit line should cite [BH, Theorems 1.2, 1.4].

## 8. Theorem D and Example C — **VALID WITH FIXES** (minor); novelty **NEW AS FAR AS WE CAN TELL**, low significance

Every step was re-derived.
* (Φ1): −log z has boundary imaginary part −π1_{(−∞,0)}, so h(log(1/|x|)) = π1_{(0,∞)} + const. The jump is upward,
  matching Theorem 1′.
* (Φ2): Ψ′ is smooth and equals 1/s for |s| ≥ 2, so H(Ψ′) is bounded and continuous. Since Ψ′ ∉ L¹, this needs the
  explicit computation, not just Ψ′ ∈ L^∞; it holds. |R′| ≤ C_Φ min(1, s^{−2}) uses ‖Φ‖₁/(s − 2)² for |s| ≥ 4.
* (a)–(e): ℓ_n ≥ 1/D(0); 1 + x² ≥ (1 + x_n²)/10 on supp Φ_n; ‖Φ‖₁ ≤ 4(1 + log 2); the drift bound
  |g_M′| ≤ η/2 + C_ΦD(n₀). The limit uses Kolmogorov, then a.e. convergence along a subsequence, then Arzelà–Ascoli.
  Next: P_ε log|· − x_n| = log|x − x_n + iε|; P_y * m_n ≤ (4 + (16/π)y/ℓ_n)m_n, using ∫m_n = 4ℓ_n; and the final
  constant C₂. All correct.
* Fix 1: B = C + Σ_{n≤n₀}H_n must be ≥ 0 for Ω₁ ≥ 0. State C ≥ 0 WLOG.
* Fix 2: in (c), say that the η-Lipschitz bound for g_M also uses Corollary A′ for Ω₁^a. It is implicit.
* Example C: (D1) and (D2) re-derived, including the nearest-point geometry giving m_j ≤ (4/9)4^{j−J} and ≤ 4/9.
  Correct.
* Novelty and significance. Once Ω₁ is built, the method (integer-valued unknown in the congruence) is the one MNH
  §3.5.4 attribute to [HMII]/[BH]. The new part is the explicit construction (a)–(c),(e) of a quantised majorant from
  integer log pieces under (D1)–(D2), plus the ω_ε step. That construction is simple. The conclusion is of classical
  type: (D2) is a uniform zero-density condition, and PW_σ functions with such prescribed real zeros are classical via
  canonical products and the multiplier theorem. I found no statement in the literature with these hypotheses (see
  §11), so NEW AS FAR AS WE CAN TELL, as a real-variable theorem. Example C's ω_ε is covered by the classical energy
  theorem (Example C is not a new admissibility result for ω_ε). For ω itself I found no classical reference.

## 9. Section 8: (QN), Theorem R, Proposition F, Lemma H, (QN-loc′)

* **Theorem R(i): VALID** (two lines; Ω₁ + C ≥ 0 and h(Ω₁ + C) = hΩ₁).
* **Theorem R(ii): VALID, given [BH, Theorem 1.2], which I checked.** The constructor tagged it [sketch] and left
  "boundedness of m" unverified. [BH, Theorem 1.2] reads: for w ≥ 0 with Ω = log(1/w) ∈ L¹(Π), w ∈ Adm(Θ) if and only
  if arg Θ + 2hΩ = 2h(log m) + 2πk + γ a.e., with m ∈ L^∞, m ≥ 0, mw ∈ L², log m ∈ L¹(Π), k integer-valued and
  γ ∈ ℝ. In [BH]'s proof of necessity the inner factor I of the Havin–Mashreghi parametrisation is absorbed by
  [BH, Theorem 2.1]: arg I = 2h(log m₁) + 2πk₁ + γ with m₁ ∈ L^∞ ∩ L². The proof constructs outer functions from
  reproducing kernels (1 − conj(Θ(x₀))·Θ)/(z − x₀) and does not move zeros. So m stays bounded: mm₁ ∈ L^∞.
  * Sign check: [BH]'s own (8) gives arg Θ = 2h(log|f|) + 2πk + γ for f ∈ K_Θ outer with f̄Θ outer. Since |f| = mw,
    the Ω in their Theorem 1.2 is log(1/w), not log w; the extracted text "Ω = log w" lost the exponent −1.
  * For Θ = e^{2πiσz} (K_Θ = H²_σ, MNH §3.5) this gives h(Ω_ε − log m) = −πσx + πk + γ/2, exactly the constructor's
    formula.

  Fix: replace "[sketch; cites ... [MNH, §3.5.4], proved in [BH]]" and the "Not re-verified" note with "[proved, given
  [BH, Theorem 1.2] (Funct. Anal. Appl. 40 (2006))]". With that, §8 "Status" and ledger rows 11–12 are correct.
  Note, however, that **Theorem R is then a restatement of [BH, Theorem 1.2]** for Θ = e^{2πiσz}. R(i) also follows
  from [BH, Theorems 1.2 + 1.4], as in §7. So (QN) is the [BH] parametrisation of Adm(e^{2πiσz}) applied to ω_ε, with
  the harmless extra freedom that g is small-Lipschitz instead of linear. It is a sound target formulation, not a new
  result, and the text should say so.
* **Proposition F: VALID.** Every constant was re-derived:
  * the right side: (f1)–(f4) give < 2cH′|I|, using cH′ = 6A₁ and 5A₁ < 6A₁;
  * total charge: Σ_nN_n ≤ A₁δ|I| = T/100;
  * far pieces: Σ_mG_m ≤ (48/s)Σ_nN_nℓ_n, via log₊(16ℓ/s) ≤ 16ℓ/s and ∫₀^∞log₊(8ℓ/t)dt = 8ℓ;
  * case (iii): (s/48)(H′/8)(T/50) = 2cH′|I|;
  * good indices: 0.96T; Lemma N with y = 12.5H′s; Harnack's factor 1/3; final bound H′|I|/25.

  Checks of the smaller steps: in (f4), θ(L/2 − log 2)(1 − (2/π)e^{−L/2}) ≥ θ(L/2 − 1) holds for every L ≥ 2 log 2,
  because max_L (L/2 − log 2)(2/π)e^{−L/2} ≈ 0.12 < 1 − log 2 (and here L ≍ A₁³ is huge). The "Meaning" paragraph's
  exponent 1/3 is right (L ≍ A₁³). Novelty: (QN-loc) is the constructor's own conjecture, so the result is new but of
  internal interest only.
* **Lemma H (a), (b): VALID** (re-derived: the variance identity, |a_j| ≤ (5π/2)∫_{J_j}Ω dP, the factor 25/2 and 10,
  multiplicity three). (c) is a sketch, as tagged.
* **(QN-loc′) ⇒ (QN) under sublinear growth: sketch, plausible** (it is the Lemma 2 bookkeeping plus the drift
  bookkeeping of Theorem D). No error found at sketch level.
* **Error in the example after the sketch (must be fixed).** "Log-spikes with h_j = 1, L_j = j² have ...
  ess sup_{J_j}Ω_ε ≍ 2^{|j|}" is false. With r_j = ℓ_je^{−j²} ≪ ε the flat top is invisible after smoothing, and
  Ω_ε(x_j) ≈ (H_j/L_j)log(ℓ_j/ε) ≈ 2^j(ln 2)/j = o(2^j). Numerically, `code_hostile/check_lemmaH_example.py` gives
  Ω_ε(x_j)/2^j = 0.065, 0.031, 0.016 for j = 8, 20, 40 (output in `check_lemmaH_example.txt`). So this example
  *satisfies* the growth assumption it is meant to violate.
  Fix: h_j = 1, L_j = j/2, j restricted to j = 2^m. Then r_j = 2^{j−2}e^{−j/2} → ∞, Ω_ε(x_j)/2^j → 1 (0.876, 0.986,
  0.9997 for j = 8, 16, 32), and Σh_j/L_j = Σh_j²/L_j = Σ_m 2^{1−m} < ∞. Sparsity is needed, since Σ_j 2/j = ∞. The
  qualitative claim that the growth assumption can fail under finite energy is therefore **true**, with the
  corrected example.

## 10. Section 9 and the ledger

* The ledger tags agree with the text, except for the items listed above. Row 3 should mention the reduction to BM1
  and [Va]. Row 7 needs the "hΩ₁ Lipschitz" wording. Row 8 needs "(corollary of [BH, Thms 1.2, 1.4])". Row 12 can be
  upgraded to [proved] given [BH, Theorem 1.2]. §9's "Novelty ... not checked" is superseded by §11 below.

## 11. Novelty searches

Searched:
* the arXiv / web for real-variable proofs of the energy theorem, one-sided Lipschitz or Hölder majorant conditions,
  and quantised or integer-valued congruences;
* a public bibliographic citation index: all 40 works citing MNH 2006 and all 4 works citing [Va] 2024 (titles and
  abstracts screened);
* the 2026 lecture notes arXiv:2604.24900 (for the energy version they refer to Koosis, *The Logarithmic Integral I*,
  and to the Havin–Nikolski problem book: "the proof is, again, long");
* [BH] (above).

Relevant hits: [BH] (Theorems 1.2, 1.4, 2.1); Mashreghi–Pouryayevali 2007 (arguments of outer functions); Belov–Havin
[BeH] 2004 (cited in MNH §1.18); Khabibullin–Kudasheva 2024 (subharmonic versions of the multiplier theorem); Wei 2026
(radial multipliers in ℝ^d); Vasilyev's multidimensional papers. None contains a one-sided Hölder class, an
obstruction of Proposition B type, a log-spike criterion of Theorem D type, or anything like Proposition F. I did not
obtain Belov–Havin's survey or [HMI, HMII].

| Result | Validity | Novelty |
|---|---|---|
| Theorem A (+ E1, E2, V_β ⊊ V_β^→) | VALID | KNOWN IN SUBSTANCE: reduces to BM1 (β = 1) / [Va, Thm 1] (β < 1) by a one-sided envelope; E1, E2 are dominated by L¹(P) 1-Lipschitz tents |
| Proposition B | VALID | NEW AS FAR AS WE CAN TELL (closest: [BeH], MNH §1.18, a different obstruction) |
| Theorem 1′ | VALID | KNOWN (immediate corollary of [BH, Thms 1.2, 1.4]) |
| Theorem D (+ Example C) | VALID WITH FIXES (minor) | NEW AS FAR AS WE CAN TELL as stated; method from [BH]/MNH §3.5.4, conclusion of classical type; modest |
| Proposition F | VALID | NEW AS FAR AS WE CAN TELL (refutes the constructor's own (QN-loc); internal interest) |
| Lemma 1, Lemma 2, Lemma N, Lemma H(a,b) | VALID / VALID WITH FIXES (minor) | auxiliary; Lemma 1 = MNH §2.6 / [Va, Lemma 2] stopped before the regularity step |
| Theorem R | (i) VALID, (ii) VALID given [BH, Thm 1.2] | KNOWN IN SUBSTANCE (restatement of [BH, Thm 1.2]) |

## 12. Overall verdict and recommendation

**Overall: PASS WITH FIXES.** No result is invalid. Every proof I re-derived is correct up to minor, fully specified
fixes. The one factual error (the §8 example h_j = 1, L_j = j²) is in a side remark, and the repaired example is given
in §9.

Fixes, in order of importance:
1. **Theorem A: reframe.** Add the domination of E1 and E2 by Lipschitz tents and the envelope reduction (§4). Present
   Theorem A as a known-in-substance variant, not as "beyond Lip and V_β".
2. **§8 example:** replace h_j = 1, L_j = j² with h_j = 1, L_j = j/2 at j = 2^m (§9).
3. **Credit [BH]:** Theorem 1′ is a corollary of [BH, Thms 1.2, 1.4]. Theorem R(ii) is proved by [BH, Thm 1.2],
   which resolves the "boundedness of m" caveat. Say that (QN) is a restatement of the [BH] criterion.
4. **Wording:** "hΩ₁ Lipschitz with (hΩ₁)′ ≤ C₁" wherever "(hΩ₁)′ bounded above" is written (§5).
5. **Cosmetic:** #N(a) ≤ 11; τ is finite, so delete the remark after Lemma 1; WLOG η ≤ 6A₀ and the limiting argument
   in Lemma 2; C ≥ 0 WLOG in Theorem D; "|f| ≤ ω a.e."; cite [BeH] next to Proposition B; MNH's (hγ)′ estimate is in
   §3.6.4.

Recommendation: keep Proposition B (the clean obstruction to the two-step method for finite energy) and Theorem D with
Example C (a real-variable route through the quantised test past that obstruction) as the contributions of this note.
Treat Proposition F as an internal sanity result. Treat (QN-loc′) as the open target. The open problem itself (a
real-variable proof of the energy theorem) is **not** solved, and the note does not claim otherwise. Any summary
should say "obstruction plus reformulation plus partial class", not progress toward a proof.

