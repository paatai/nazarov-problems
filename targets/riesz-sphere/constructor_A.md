STATUS: PROVED (constructor A, first pass; not yet audited). Target statement proved, with an extension to round
m-spheres in ℝ^d for m−1 ≤ s < m, s > 1. Report complete at 2026-12-21 01:02 PT (opened 00:37 PT).

# Constructor A — maximum principle on round spheres for 1 < s < 2 (N047, target `riesz-sphere`)

Curated by Paata Ivanisvili

**Main result (Theorem 9).** Let m ≥ 2, d ≥ m+1, m−1 ≤ s < m, s > 1, S ⊂ ℝ^d a round m-sphere, f ≥ 0 continuous on S,
f ≢ 0, μ = fσ, Λ = sup_{supp μ}|R^sμ|. Then θ_μ ≤ C_θΛ and sup_{ℝ^d}|R^sμ| ≤ (1 + C_1(d,s)C_θ)Λ, where
C_θ = 2^{4s}(1 + 2^s(s−1)ρ_m(s)/(2^{s−1}−1)) and C_1 is the constant of (E). The case m = 2, d = 3 is the target.
Route: normal component −U/2 → stereographic projection → in-plane maximum principle (ENV range) for the projected
measure, which has unbounded support when the pole lies in supp μ → growth lemma → pull back from two antipodal poles → (E).

## Claims ledger

| # | claim | tag | depends on |
|---|---|---|---|
| T9 | maximum principle on round m-spheres, m−1 ≤ s < m, s > 1 (target: S ⊂ ℝ³, 1 < s < 2), with θ_μ ≤ C_θΛ | [proved] | L0–L5, P6, P7, L8; imports paper (I0), (I1), Lemma "moments", (E)(a), Lemmas "continuity", "thickening" |
| C10 | S ⊂ ℝ³ round: maximum principle for every 0 < s < 2; round m-spheres: 0 < s < 1 and m−1 ≤ s < m, s > 1 | [proved] | T9; (D) for s = 1; [EN18, Thm 2.3] (paper (K3)) and Lemma "thickening" for s < 1 |
| P11 | sup_S\|R^sμ\| ≤ √3Λ and sup_S U = sup_{supp μ}U (same range as T9) | [proved] | L1, L2, L2′, L4, L5; the scalar part is known (Brauchart–Dragnev–Saff 2014, Thm 5) |
| L0 | regularity without compact support: R^sν bounded, uniformly continuous, → 0; U_ν ∈ C¹, ∇U_ν = (s−1)R^sν | [proved] | layer cake (as in paper Lemma "continuity") |
| L1 | on S: x·R^sμ = −U/2, ∇_S u = (s−1)T, \|R^sμ\|² = \|T\|² + U²/4, μ(S) ≤ 2^{s−1}U | [proved] | L0 |
| L2 | in-plane maximum principle for finite measures with growth, m−1 ≤ s < m, s > 1, unbounded support allowed | [proved] | L0, (I1); the argument of paper Prop. "in-plane maximum principle" |
| L2′ | scalar in-plane maximum principle, same hypotheses | [proved] | L0, (I0) |
| L3 | growth lemma: sup\|R^s_mν\| ≤ L ⇒ ν(B̄(ξ,r)) ≤ c_gLr^s, 1 < s < m | [proved] | L0, (I0), Lemma "moments" |
| L4 | stereographic projection facts | [proved] (classical) | — |
| L5 | projected measure ν: continuous density, supp ν = Ψ(supp μ∖{N}), U = 2^{s−1}\|x−N\|^{1−s}V∘Ψ, identity (5.1), \|R^s_mν∘Ψ\| ≤ 2√2\|R^sμ\| | [proved] | L0, L1, L4 |
| P6 | sup_{ℝ^m}\|R^s_mν\| ≤ 4Λ and ν(B̄(ξ,r)) ≤ 4c_gΛr^s | [proved] | L2, L3, L5 |
| P7 | θ_μ ≤ 2^{4s}(1+c_g)Λ | [proved] | L1, L4, L5, P6 |
| L8 | (E) for compactly supported measures with growth β ∈ (s,d] | [proved] | (E)(a), Lemma "thickening" |
| R12 | the blow-up order (m−s)^{−1} of the sphere constant is sharp | [proved] | T9; riesz-max-principle constructor_A Thm 4.7 (passed hostile audit; see the caution in Remark 12) |
| R13 | m ≥ 3, 1 < s < m−1: C*(m,s) < ∞ ⇒ maximum principle on round m-spheres in every ℝ^d | [proved] | as T9, with L2 replaced by truncation and C*(m,s) |
| R14 | the planning note's duality proof of the growth lemma is correct for non-compactly supported ν | [conditional on standard facts (F1), (F2) on (−Δ)^{α/2}] | — |
| K | kill checks (a) growth lemma and (b) measure class of the in-plane principle: both pass | [proved] | L2, L3 |
| N1 | stereographic identities, (5.1), Lemma 5(c) bound | [numerical] | `code_A/check_identities.py` |
| N2 | planar maximum principle for projected caps, bounded and unbounded support | [numerical] | `code_A/check_ratios.py` |
| N3 | sphere ratios sup_{ℝ³}/Λ ∈ [1.10, 1.78] and θ_μ/Λ ≥ 0.60 in 12 examples; sup_S = Λ in the 9 with supp μ ≠ S | [numerical] | `code_A/check_ratios.py` |
| Lit | not already known, as far as we can tell | literature verdict | §2 |

## 0. Readings (done 00:31–00:37 PT)

* `targets/ROLES.md`: constructor role; tags [proved]/[conditional]/[numerical]/[failed]; nothing counts as proved before a
  hostile audit and a blind reconstruction.
* `targets/SIXTH_PASS_CANDIDATES.md` §3: route = normal component → stereographic projection → ENV in the plane + growth
  lemma → pull back → (E). Kill checks: (a) growth lemma by duality, including non-compactly supported ν; (b) the measure
  class of the ENV maximum principle versus the projected measure ν (non-compact support when the pole is in supp μ).
* Sheet `problems/N047-*/problem.tex`: verified items (A) planar, (D) spheres at s = 1, (E) density form.
* `paper/riesz-max-principle/main.tex`:
  - Prop. "kernel identities" (I0)–(I2): for P_t(v) = c_{m,α} t^α (|v|²+t²)^{−(m+α)/2}, α = m+1−s,
    ∫P_t(v)|w−v|^{1−s}dv = (|w|²+t²)^{(1−s)/2}, etc. (proved for all 0 < s < m by Gaussian subordination + analytic continuation);
  - Lemma "moments": ∫P_1(v)|v|dv = ρ_m(s);
  - Prop. "in-plane maximum principle": for f ∈ C_c(ℝ^m) real, max(0,m−1) ≤ s < m: sup e·F ≤ max(0, sup_{supp f} e·F).
    Its proof (extension kernel, comparison of t^α with t²) uses only: F continuous, F → 0 at ∞, finiteness of the measure and
    (I1) + Fubini. It does not use compact support.
  - Theorem E(a) (for μ ∈ 𝒜_d) and Lemma "thick" (convolution thickening; uniform convergence of fields).
  - Theorem D (s = 1, spheres): normal component constant, Bochner for |T|², Gauss law on caps.
* `targets/riesz-max-principle/constructor_A.md` Remark 4.1′ (an alternative route via the conformal fractional Laplacian
  on S²; not used here).

## 1. Plan

1. Literature check (ENV14 = arXiv:1109.2260, EN18 = arXiv:1701.04500 and their citing works; spheres/curved surfaces).
2. Kill check (a): the growth lemma. Plan: prove it with the Caffarelli–Silvestre/Poisson kernel P_t and (I0) only:
   V(x) − (P_t∗V)(x) is ≥ c t^{1−s} ν(B(x,t/2)) by (I0), and ≤ Lip(V)·t·∫P_1|v| = Lip(V) t ρ_m(s). Valid for every finite
   positive ν; no compact support needed. Also check the duality sketch of the planning note.
3. Kill check (b): run the in-plane (ENV) maximum principle proof for finite measures ν with bounded continuous density whose
   field tends to 0 at ∞ (no compact support), and alternatively by truncation.
4. Write the full proof: normal component; conformal identities; |R^s_2 ν(Ψx)| ≤ 4|R^sμ(x)| for every x ∈ S∖{N};
   ENV; growth; pull back with both poles; (E) via thickening.
5. Extension to round m-spheres in ℝ^d, m−1 ≤ s < m, s > 1.
6. Numerics in `code_A/`: stereographic identities, the bound of step 4, ratios for sample densities.

## 2. Literature check (00:37–00:43 PT)

* **ENV14** (Eiderman–Nazarov–Volberg, J. Anal. Math. 122 (2014), 1–23; arXiv:1109.2260), read in the arXiv text:
  - §17 "The maximum principle": *"Suppose that η is a vector-valued measure with compactly supported C^∞ density with
    respect to m_2. Then max_{ℝ²} R^*η = max_{supp η} R^*η provided that the left hand side is positive."* Proof: R^*η is the
    (s−1)-dimensional Newton potential of a scalar signed measure with C_c^∞ density supported in supp η, and the density is
    recovered by p(x) = σ P.V.∫(u(x+y) − u(x))|y|^{−(5−s)}dy; at a positive maximum off the support the integral is < 0.
    **Hypothesis on the measure: compactly supported C^∞ density** (vector-valued, no sign condition).
  - §5 "The growth bound and its implications": *for every finite positive measure μ on ℝ² with ‖Rμ‖_{L^∞(m_2)} ≤ 1,
    μ(D(c,r)) ≤ C_3 r^s*, via a Schwartz function ψ_∘ with R^*(ψ_∘m_2) = φ_∘ ≥ 1_{D(0,1)}, |ψ_∘(x)| ≤ C_2(1+|x|)^{s−4}.
    **No compact support and no density assumed.** This is exactly the growth lemma of step 3 of the route.
* **Citing works.** OpenAlex: ENV14 (W2143153065) has 38 citing works; I read all 38 titles. They concern rectifiability,
  reflectionless measures, the Wolff energy for codimension < 1, gradients of single layer potentials, parabolic and
  Heisenberg settings, surveys (Tolsa ICM 2026, Volberg–Eiderman 2013). None treats measures on spheres or curved surfaces
  or a maximum principle for them. EN18 (both versions, W2575906973 and W4300538780): 0 citing works.
* **arXiv API** ("maximum principle" AND "Riesz transform" in abstracts; and with "sphere"): only unrelated hits, plus
  J. S. Brauchart, P. D. Dragnev, E. B. Saff, *Riesz external field problems on the hypersphere and optimal point
  separation*, Potential Anal. 41 (2014), 647–678 (arXiv:1310.2765). Its Theorem 5 ("Sphere Maximum Principle") is for
  the **scalar** potential U_s^μ on S^d, d−2 ≤ s < d. Its proof uses the s-Kelvin transform (stereographic projection
  with the weight 2^{s/2}|x−a|^{−s}, their (54)–(57)); this is the same transform as step 2 here, with s replaced by s−1.
  It says nothing about the vector field R^sμ.
* **Most recent statement of openness.** V. Ya. Eiderman, abstract of the talk "The maximum principle for vector Riesz
  potentials", St. Petersburg seminar, 7 December 2026 (mathnet.ru, present53008): the principle *"has been proved for
  0 < s < 1 and d−1 ≤ s < d, and is an open problem in the general case. As far as I know, the latest results related to
  this problem were obtained in 2018."* This is a survey talk announcing no new results.
* Web search (4 queries on spheres, curved surfaces, Riesz transform maximum principle, 2025–2026): nothing further. An
  unrefereed 2026 preprint on the David–Semmes problem in higher codimension (already on the sheet, N046) mentions the
  maximum principle only as the obstacle in [NToV14]; it has no sphere result.
* **Verdict: not already known, as far as we can tell.** The sphere case for 1 < s < 2 is the paper's own open
  Question q:sphere. No AI-generated claim on it was found.

## 3. Kill checks (00:43 PT): both pass

* **(a) Growth lemma.** It is ENV14 §5 verbatim (finite positive measures, no compact support). I also give a
  self-contained proof (Lemma 3 below) using only the extension identity (I0) of the paper: with P_t the
  Caffarelli–Silvestre kernel for α = m+1−s ∈ (1,2], V − P_t∗V is ≥ (2^{s−1}−1)t^{1−s}ν(B(x,t/2)) at x and ≤ Lip(V)·tρ_m(s).
  The planning note's duality sketch is also correct for finite ν (checked: Fubini needs only ν(ℝ^m) < ∞, and
  ∫|z||(−Δ)^{α/2}φ| < ∞ because α > 1), but needs standard facts on (−Δ)^{α/2} that the extension proof avoids.
* **(b) Measure class.** ENV14 §17 assumes C_c^∞ densities. The paper's extension-kernel proof (Prop. "in-plane maximum
  principle") uses only: finiteness of ν, R^sν continuous and → 0 at ∞, and (I1) with Fubini. It runs verbatim for every
  finite positive ν on ℝ^m with ν(B(x,r)) ≤ Λ_0 r^β, β ∈ (s,m] (Lemma 2 below), in particular for the projected ν with
  continuous density ≍ |η|^{s−1−2m} at ∞ (density ≍ |η|^{s−5} for m = 2). Truncation plus mollification and ENV14 §17
  directly also work (Remark after Lemma 2).

## 4. Setting and statements (written from 00:54 PT)

**Notation.** K(z) = z|z|^{−s−1}. For a finite positive Borel measure ν on ℝ^n: R^sν(x) = ∫K(y−x)dν(y) (written R^s_mν
when n = m and ν lives on ℝ^m), U_ν(x) = ∫|x−y|^{1−s}dν(y), θ_ν = sup_{x,r>0} ν(B(x,r))/r^s; balls B(x,r) are open,
B̄ closed. ν satisfies **(G_β)** with constant Λ_0 if ν(B(x,r)) ≤ Λ_0 r^β for all x ∈ ℝ^n, r > 0. P_t, α = m+1−s,
ρ_m(s) and the identities (I0), (I1) are those of the paper (§planar: Lemma "moments", Prop. "kernel identities"; valid for
m ≥ 1, 0 < s < m, every w ∈ ℝ^m, t > 0); P_t > 0, ∫P_t = 1, P_t(v) = t^{−m}P_1(v/t), ∫P_1|v|dv = ρ_m(s).
ω_m = volume of the unit ball of ℝ^m. 𝒜_d = {ϱ dm_d: ϱ ≥ 0 continuous with compact support, ϱ ≢ 0} (paper §1.2).

**Sphere setting.** m ≥ 2, d ≥ m+1, S ⊂ ℝ^d a round m-sphere, σ its surface measure, f ∈ C(S), f ≥ 0, f ≢ 0, μ = fσ,
supp μ = closure of {f > 0}, U = U_μ, Λ := sup_{supp μ}|R^sμ|.
*Normalization.* If T(x) = c + ρOx (ρ > 0, O orthogonal), then R^s(T_*μ_0)(Tx) = ρ^{−s}O R^sμ_0(x),
supp T_*μ_0 = T(supp μ_0), and T_*(f_0σ_{S_0}) = (ρ^{−m}f_0∘T^{−1})σ_{T(S_0)}. So the ratio sup_{ℝ^d}|R^sμ|/Λ is
invariant, and from now on S = S^m := {x ∈ ℝ^{m+1}×{0}^{d−m−1} : |x| = 1}, N := e_{m+1}.

**Constants.** c_g(m,s) := 2^s(s−1)ρ_m(s)/(2^{s−1}−1), C_θ(m,s) := 2^{4s}(1 + c_g(m,s)),
C_1(d,s) = (7/3)4^s + 8max(1,s)4^{d+1} + (s+1)max(1,s)2^s (the constant of (E)).

**Theorem 9 (maximum principle on round m-spheres).** Let m ≥ 2, d ≥ m+1, m−1 ≤ s < m and s > 1. For every round
m-sphere S ⊂ ℝ^d and every μ = fσ with f ∈ C(S), f ≥ 0, f ≢ 0:
  θ_μ ≤ C_θ(m,s) Λ  and  sup_{ℝ^d}|R^sμ| ≤ (1 + C_1(d,s)C_θ(m,s)) Λ,  Λ = sup_{supp μ}|R^sμ| ∈ (0,∞).
For m = 2, d = 3 this is the target (round spheres in ℝ³, 1 < s < 2). For m ≥ 3 it includes the endpoint s = m−1.

**Corollary 10.** (a) For every round sphere S ⊂ ℝ³ and every 0 < s < 2 there is C(s) < ∞ with
sup_{ℝ³}|R^sμ| ≤ C(s) sup_{supp μ}|R^sμ| for all μ = fσ as above. (b) For round m-spheres in ℝ^d (m ≥ 2, d ≥ m+1) the
same holds for 0 < s < 1 and for m−1 ≤ s < m, s > 1.

**Proposition 11 (the sphere itself).** Under the hypotheses of Theorem 9, sup_S|R^sμ| ≤ √3 Λ, and sup_S U = sup_{supp μ} U.

## 5. Proofs

### Lemma 0 (regularity; no compact support) [proved]
Let n ≥ 2, 1 < s < n, and let ν be a finite positive Borel measure on ℝ^n satisfying (G_β) with constant Λ_0 for some
β > s. Then:
(a) R^sν(x) converges absolutely for every x; R^sν is bounded and uniformly continuous on ℝ^n, and R^sν(x) → 0 as |x| → ∞;
(b) U_ν is finite, U_ν ∈ C¹(ℝ^n), ∇U_ν = (s−1)R^sν; also U_ν(x) → 0 as |x| → ∞.

*Proof.* Layer cake (as in the proof of the paper's Lemma "continuity", which assumes compact support; the bound itself
does not use it): for all x and r > 0,
  ∫_{B(x,r)}|x−y|^{−s}dν(y) ≤ r^{−s}ν(B(x,r)) + ∫_{r^{−s}}^∞ ν(B(x,λ^{−1/s}))dλ ≤ Λ_0 r^{β−s} + Λ_0∫_{r^{−s}}^∞λ^{−β/s}dλ
  = Λ_0β(β−s)^{−1}r^{β−s} =: ε(r).
In particular ν has no atoms.
(a) ∫|x−y|^{−s}dν(y) ≤ ε(1) + ν(ℝ^n) for every x, so R^sν is defined and bounded. Let K^{(r)}(z) = z max(|z|,r)^{−s−1};
it is bounded and Lipschitz, so R^{(r)}ν(x) := ∫K^{(r)}(y−x)dν(y) is Lipschitz. For |z| < r the vectors K(z), K^{(r)}(z)
are parallel and |K(z) − K^{(r)}(z)| = |z|^{−s} − |z|r^{−s−1} ≤ |z|^{−s}; they agree for |z| ≥ r. So
sup|R^sν − R^{(r)}ν| ≤ ε(r) → 0, and R^sν is uniformly continuous. Decay: given η > 0 choose δ ∈ (0,1) with ε(δ) < η,
then R with R^{−s}ν(ℝ^n) + δ^{−s}ν({|y| ≥ R}) < η. For |x| > 2R split ∫|x−y|^{−s}dν over {|y| < R} (there |x−y| > R),
over {|y| ≥ R, |x−y| < δ} (≤ ε(δ)) and over {|y| ≥ R, |x−y| ≥ δ}: the total is < 2η.
(b) Put κ_r(z) = |z|^{1−s} for |z| ≥ r and κ_r(z) = r^{1−s}[(s+1) − (s−1)|z|²/r²]/2 for |z| < r. Then κ_r ∈ C¹ with
∇κ_r = (1−s)K^{(r)} (both formulas give (1−s)z r^{−s−1} on |z| = r). For |z| < r, 0 < κ_r(z) ≤ (s+1)r^{1−s}/2 ≤
(s+1)|z|^{1−s}/2, so |κ_r(z) − |z|^{1−s}| ≤ ((s+3)/2)|z|^{1−s} ≤ ((s+3)/2) r|z|^{−s}. With U_r(x) := ∫κ_r(x−y)dν(y):
sup|U_r − U_ν| ≤ ((s+3)/2) r ε(r) → 0, and U_ν ≤ ε(1) + ν(ℝ^n) < ∞. Since ∇κ_r is bounded and continuous and ν is finite,
U_r ∈ C¹ with ∇U_r(x) = ∫(1−s)K^{(r)}(x−y)dν(y) = (s−1)R^{(r)}ν(x) (K^{(r)} is odd), which converges uniformly to
(s−1)R^sν. A uniform limit of C¹ functions whose gradients converge uniformly is C¹ with the limit gradient (pass to
the limit in U_r(x+h) − U_r(x) = ∫_0^1∇U_r(x+τh)·h dτ). Decay of U_ν: the decay argument of (a) with |x−y|^{1−s}
(≤ |x−y|^{−s} for |x−y| < 1). ∎

*Application.* For μ = fσ on S^m ⊂ ℝ^d: if S ∩ B(x,r) ∋ x_0 then S ∩ B(x,r) ⊂ S ∩ B(x_0,2r), a cap of geodesic radius
≤ 2arcsin(min(r,1)) ≤ πr, so σ(S ∩ B(x,r)) ≤ σ_{m−1}∫_0^{πr}θ^{m−1}dθ = ω_m(πr)^m and μ satisfies (G_m) with constant
‖f‖_∞ω_mπ^m; β = m > s. Lemma 0 applies with n = d. (The paper's Lemma "continuity" lists this case explicitly.)

### Lemma 1 (normal and tangential parts on S) [proved]
Let 1 < s < m and μ = fσ as above. For x ∈ S, R^sμ(x) ∈ ℝ^{m+1}×{0}, and with T(x) := R^sμ(x) − (x·R^sμ(x))x:
(a) x·R^sμ(x) = −U(x)/2;
(b) u := U|_S ∈ C¹(S) and ∇_S u = (s−1)T;
(c) |R^sμ(x)|² = |T(x)|² + U(x)²/4; in particular U(x) ≤ 2|R^sμ(x)| and |T(x)| ≤ |R^sμ(x)|;
(d) μ(S) ≤ 2^{s−1}U(x).
*Proof.* (a) For x, y ∈ S, (y−x)·x = y·x − 1 = −|y−x|²/2, so x·R^sμ(x) = −½∫|y−x|^{1−s}dμ(y) (absolutely convergent by
Lemma 0). (b) U ∈ C¹(ℝ^d) with ∇U = (s−1)R^sμ (Lemma 0(b)); the gradient of the restriction to the submanifold S is the
orthogonal projection of ∇U(x) onto T_xS = x^⊥ ∩ (ℝ^{m+1}×{0}); since R^sμ(x) ∈ ℝ^{m+1}×{0}, this projection is
(s−1)T(x). (c) Orthogonal decomposition and (a). (d) |x−y| ≤ 2 on S and 1−s < 0, so |x−y|^{1−s} ≥ 2^{1−s}. ∎
(This is the computation of the paper's Theorem D and of BDS, used for 1 < s < m.)

### Lemma 2 (in-plane maximum principle for finite measures with growth) [proved]
Let m ≥ 2, m−1 ≤ s < m, s > 1, and let ν ≠ 0 be a finite positive Borel measure on ℝ^m satisfying (G_β) for some
β > s (no compact support assumed). Then for every unit vector e ∈ ℝ^m,
  sup_{ℝ^m} e·R^s_mν ≤ max{0, sup_{supp ν} e·R^s_mν},  hence  sup_{ℝ^m}|R^s_mν| = sup_{supp ν}|R^s_mν|.
*Proof.* This is the proof of the paper's Prop. "in-plane maximum principle" with f dz replaced by ν; the only inputs
that change are listed. G := e·R^s_mν is continuous and tends to 0 at ∞ by Lemma 0(a) (n = m). Suppose
M := sup G > max{0, sup_{supp ν}G}. As G → 0 < M at ∞, M is attained at some x_0; then x_0 ∉ supp ν, and
δ_0 := dist(x_0, supp ν) > 0.
*Case m−1 < s < m, so α = m+1−s ∈ (1,2).* For t > 0 put W(t) = ∫P_t(v)G(x_0+v)dv. Since
∫∫P_t(v)|K(z−x_0−v)|dv dν(z) ≤ ν(ℝ^m) sup_w∫P_t(v)|w−v|^{−s}dv < ∞ (P_t is bounded and integrable, s < m), Fubini and
(I1) with w = z−x_0 give
  W(t) = ∫ e·(z−x_0)(|z−x_0|²+t²)^{−(s+1)/2} dν(z) = h(t²),  h(τ) := ∫ e·(z−x_0)(|z−x_0|²+τ)^{−(s+1)/2} dν(z).
On supp ν, |z−x_0| ≥ δ_0, so for |τ| ≤ δ_0²/2 the τ-derivative of the integrand is bounded by
((s+1)/2)|z−x_0|(|z−x_0|²/2)^{−(s+3)/2} ≤ C(s)δ_0^{−s−2}; hence h ∈ C¹([0, δ_0²/2]), h(0) = G(x_0) = M, and
|W(t) − M| ≤ C_0t² for small t > 0. On the other hand M − W(t) = ∫P_t(v)(M − G(x_0+v))dv, where M − G(x_0+·) is
continuous, ≥ 0 and not ≡ 0 (G → 0 < M at ∞). Choose R_1 with κ := ∫_{|v|≤R_1}(M − G(x_0+v))dv > 0; for 0 < t ≤ 1 and
|v| ≤ R_1, P_t(v) ≥ c_{m,α}t^α(R_1²+1)^{−(m+α)/2}, so M − W(t) ≥ c_1t^α with c_1 > 0. Then c_1t^α ≤ C_0t² for all small
t > 0, impossible since α < 2.
*Case s = m−1 (then m ≥ 3 because s > 1).* K(z−ξ) = (z−ξ)|z−ξ|^{−m} = ∇_ξ[|ξ−z|^{2−m}/(m−2)], so each component is
harmonic in ξ ≠ z. On compact subsets of Ω := ℝ^m∖supp ν all ξ-derivatives of the integrand are bounded uniformly in
z ∈ supp ν, and ν is finite, so G is harmonic on Ω. By the strong maximum principle G ≡ M on the component Ω_0 ∋ x_0. If
Ω_0 is unbounded, G → 0 along points of Ω_0 tending to ∞, contradicting M > 0. Otherwise ∅ ≠ ∂Ω_0 ⊂ supp ν and G = M on
∂Ω_0 by continuity, contradicting M > sup_{supp ν}G.
Finally, if R^s_mν(ξ) ≠ 0, take e = R^s_mν(ξ)/|R^s_mν(ξ)|. ∎
*Remark (not used).* For m = 2 one can instead truncate ν by a continuous cutoff χ_R, mollify, apply ENV14 §17 (C_c^∞
vector densities, η = eχ_Rν∗φ) and let R → ∞, δ → 0: the tail field tends to 0 uniformly because the tail density is
≤ C R^{s−5} with mass ≤ C R^{s−3}, and supp(χ_Rν) ⊂ supp ν.

### Lemma 2′ (scalar in-plane maximum principle) [proved]
Under the hypotheses of Lemma 2, V := U_ν satisfies sup_{ℝ^m}V = sup_{supp ν}V.
*Proof.* V is continuous, > 0, and → 0 at ∞ (Lemma 0(b)). If sup V > sup_{supp ν}V, the sup is attained at some
x_0 ∉ supp ν, δ_0 > 0 as before. If α ∈ (1,2): by Tonelli and (I0), ∫P_t(v)V(x_0+v)dv = ∫(|z−x_0|²+t²)^{(1−s)/2}dν(z),
again C¹ in t² near 0 with value V(x_0) at t = 0; the lower bound V(x_0) − ∫P_tV(x_0+·) ≥ c_1t^α is the same as in
Lemma 2. Contradiction as α < 2. If s = m−1 ≥ 2: V = ∫|ξ−z|^{2−m}dν is harmonic on ℝ^m∖supp ν; strong maximum
principle and V → 0 at ∞, as in Lemma 2. ∎ (For a single measure this is the classical Frostman maximum principle for
Riesz potentials of order α ≤ 2; the proof is included because ν need not have compact support.)

### Lemma 3 (growth from a bounded field) [proved]
Let m ≥ 2, 1 < s < m, and let ν be a finite positive Borel measure on ℝ^m satisfying (G_β) for some β > s, with
L := sup_{ℝ^m}|R^s_mν| (< ∞ by Lemma 0). Then ν(B̄(ξ,r)) ≤ c_g(m,s) L r^s for all ξ ∈ ℝ^m, r > 0.
*Proof.* V := U_ν is C¹ with ∇V = (s−1)R^s_mν (Lemma 0(b)), so V is (s−1)L-Lipschitz. Fix ξ and t > 0. By Tonelli and
(I0) with w = z−ξ: ∫P_t(v)V(ξ+v)dv = ∫(|z−ξ|²+t²)^{(1−s)/2}dν(z). Hence, using ∫P_t = 1,
  V(ξ) − ∫P_t(v)V(ξ+v)dv = ∫[|z−ξ|^{1−s} − (|z−ξ|²+t²)^{(1−s)/2}]dν(z).
The integrand is ≥ 0 (1−s < 0); for |z−ξ| ≤ t/2 it is ≥ (t/2)^{1−s} − t^{1−s} = (2^{s−1}−1)t^{1−s}. So the left side is
≥ (2^{s−1}−1)t^{1−s}ν(B̄(ξ,t/2)). Also |V(ξ) − ∫P_t(v)V(ξ+v)dv| ≤ (s−1)L∫P_t(v)|v|dv = (s−1)L t ρ_m(s) (scaling of P_t;
ρ_m(s) < ∞ because 1 < α). Therefore ν(B̄(ξ,t/2)) ≤ (s−1)ρ_m(s)L t^s/(2^{s−1}−1); put t = 2r. ∎
(ENV14 §5 is the same statement for m = 2 with an unspecified constant, by duality. Lemma 3 does not need s ≥ m−1.)

### Lemma 4 (stereographic projection) [proved; classical]
Work in ℝ^{m+1} ≅ ℝ^{m+1}×{0}. Ψ: S∖{N} → ℝ^m, Ψ(x) = x′/(1−x_{m+1}) (x′ = (x_1,…,x_m)); Φ := Ψ^{−1},
Φ(ξ) = (2ξ, |ξ|²−1)/(1+|ξ|²); λ(ξ) := 2/(1+|ξ|²). Then:
(i) |Φ(ξ) − N|² = 4/(1+|ξ|²), i.e. λ(ξ) = |Φ(ξ) − N|²/2 and (1+|ξ|²)^{−1/2} = |Φ(ξ) − N|/2 ≤ 1;
(ii) |Φ(ξ) − Φ(η)|² = 4|ξ−η|²/((1+|ξ|²)(1+|η|²)); equivalently |Ψx − Ψy| = 2|x−y|/(|x−N||y−N|) for x, y ∈ S∖{N};
(iii) dΦ_ξ = λ(ξ)J_ξ with J_ξ a linear isometry of ℝ^m onto T_{Φ(ξ)}S;
(iv) ∫_S h dσ = ∫_{ℝ^m} h(Φ(ξ))λ(ξ)^m dξ for Borel h ≥ 0;
(v) if U ∈ C¹(ℝ^d), then U∘Φ ∈ C¹(ℝ^m), ∇(U∘Φ)(ξ) = dΦ_ξ^T ∇_S u(Φ(ξ)) (u = U|_S) and |∇(U∘Φ)| = λ|∇_S u|∘Φ;
(vi) Ψ is a homeomorphism of S∖{N} onto ℝ^m, and |Ψ(x)| → ∞ iff x → N.
*Proof.* (i) |2ξ|² + (|ξ|²−1−(1+|ξ|²))² = 4|ξ|² + 4, divided by (1+|ξ|²)². (ii) Φ(ξ)·Φ(η) =
[4ξ·η + (|ξ|²−1)(|η|²−1)]/((1+|ξ|²)(1+|η|²)), and |Φξ − Φη|² = 2 − 2Φξ·Φη = 2[2|ξ|² + 2|η|² − 4ξ·η]/((1+|ξ|²)(1+|η|²));
the second form follows with (i). (iii) By (ii), |dΦ_ξ v| = lim_{h→0}|Φ(ξ+hv) − Φ(ξ)|/|h| = λ(ξ)|v|; a linear map that
multiplies all lengths by λ is λ times an isometry; its range is T_{Φ(ξ)}S. (iv) Area formula with Jacobian λ^m;
σ({N}) = 0. (v) Chain rule; the columns of dΦ_ξ lie in T_xS, so only the tangential part ∇_S u of ∇U(x) contributes,
and dΦ_ξ^T = λJ_ξ^T with J_ξ^T an isometry from T_xS onto ℝ^m. (vi) Standard. ∎

### Lemma 5 (the projected measure) [proved]
Let m ≥ 2, 1 < s < m, μ = fσ on S = S^m as above, w(y) := |y−N|^{1−s}, and ν := Ψ_*(wμ|_{S∖{N}}), a positive Borel
measure on ℝ^m; V := U_ν. Then:
(a) ν has the continuous density g(η) = 2^{m+1−s}f(Φ(η))(1+|η|²)^{(s−1)/2−m}; so 0 ≤ g ≤ 2^{m+1−s}‖f‖_∞, ν is finite,
ν satisfies (G_m) with constant 2^{m+1−s}‖f‖_∞ω_m (β = m > s), and supp ν = Ψ(supp μ∖{N}).
(b) For x ∈ S∖{N}: U(x) = 2^{s−1}|x−N|^{1−s}V(Ψ(x)); equivalently V(ξ) = (1+|ξ|²)^{(1−s)/2}U(Φ(ξ)) for ξ ∈ ℝ^m.
(c) For ξ ∈ ℝ^m and x = Φ(ξ), with T as in Lemma 1,
  R^s_mν(ξ) = −ξ(1+|ξ|²)^{−(s+1)/2}U(x) + (1+|ξ|²)^{(1−s)/2} dΦ_ξ^T T(x),   (5.1)
  |R^s_mν(ξ)| ≤ (1+|ξ|²)^{−s/2}U(x) + 2(1+|ξ|²)^{−(s+1)/2}|T(x)| ≤ U(x) + 2|T(x)| ≤ 2√2|R^sμ(x)| ≤ 4|R^sμ(x)|.
(d) For every Borel E ⊂ S∖{N}: μ(E) = ∫_{Ψ(E)}|Φ(η)−N|^{s−1}dν(η) ≤ 2^{s−1}ν(Ψ(E)).
*Proof.* (a) For Borel A ⊂ ℝ^m, ν(A) = ∫_{Φ(A)}|y−N|^{1−s}f(y)dσ(y) = ∫_A|Φ(η)−N|^{1−s}f(Φ(η))λ(η)^m dη (Lemma 4(iv)),
and |Φ(η)−N|^{1−s}λ^m = 2^{1−s}(1+|η|²)^{(s−1)/2}·2^m(1+|η|²)^{−m} (Lemma 4(i)). As (s−1)/2 − m < 0, g ≤ 2^{m+1−s}‖f‖_∞,
so ν(B(ξ,r)) ≤ 2^{m+1−s}‖f‖_∞ω_m r^m; ν(ℝ^m) = ∫|y−N|^{1−s}dμ(y) < ∞ since s−1 < m. Support: g is continuous, so
supp ν = closure_{ℝ^m}{g > 0} = closure_{ℝ^m}Ψ({f > 0}∖{N}). Ψ is a homeomorphism S∖{N} → ℝ^m (Lemma 4(vi)), so this equals
Ψ(closure_{S∖{N}}({f>0}∖{N})) = Ψ(closure_S({f>0}∖{N}) ∖ {N}) = Ψ(supp μ ∖ {N}); the last step uses that {f > 0} is open in
S, which has no isolated points, so removing N does not change its closure.
(b) For x ∈ S∖{N}, by Lemma 4(ii) and μ({N}) = 0:
V(Ψx) = ∫|Ψx−Ψy|^{1−s}|y−N|^{1−s}dμ(y) = ∫2^{1−s}|x−y|^{1−s}|x−N|^{s−1}|y−N|^{s−1}|y−N|^{1−s}dμ(y) = 2^{1−s}|x−N|^{s−1}U(x).
The second form follows from 2^{1−s}|Φ(ξ)−N|^{s−1} = (1+|ξ|²)^{(1−s)/2} (Lemma 4(i)).
(c) V ∈ C¹(ℝ^m) with ∇V = (s−1)R^s_mν (Lemma 0(b), n = m, by (a)); U∘Φ ∈ C¹ with ∇(U∘Φ) = dΦ_ξ^T∇_S u = (s−1)dΦ_ξ^T T
(Lemma 0(b) in ℝ^d, Lemma 4(v), Lemma 1(b)). Differentiate the second form of (b) with a(ξ) = (1+|ξ|²)^{(1−s)/2},
∇a = (1−s)ξ(1+|ξ|²)^{−(s+1)/2}, and divide by s−1 > 0: this is (5.1). Then |ξ|(1+|ξ|²)^{−(s+1)/2} ≤ (1+|ξ|²)^{−s/2},
|dΦ_ξ^T T| = λ|T| = 2(1+|ξ|²)^{−1}|T| (Lemma 4(iii),(v); T(x) ∈ T_xS), and (1+|ξ|²)^{−1/2} ≤ 1. Finally
U + 2|T| = 2(U/2 + |T|) ≤ 2√2(U²/4 + |T|²)^{1/2} = 2√2|R^sμ(x)| by Cauchy–Schwarz and Lemma 1(c).
(d) Push-forward formula ∫h dν = ∫(h∘Ψ)w dμ for Borel h ≥ 0 on ℝ^m, with h = 1_{Ψ(E)}|Φ(·)−N|^{s−1}; then
h∘Ψ·w = 1_E. The bound uses |Φ(η) − N| ≤ 2. ∎

### Proposition 6 (planar growth bound) [proved]
Let m ≥ 2, m−1 ≤ s < m, s > 1, and μ, ν as in Lemma 5. Then sup_{ℝ^m}|R^s_mν| ≤ 4Λ and ν(B̄(ξ,r)) ≤ 4c_g(m,s)Λr^s for
all ξ ∈ ℝ^m, r > 0.
*Proof.* ν ≠ 0 satisfies the hypotheses of Lemmas 2 and 3 by Lemma 5(a). If η ∈ supp ν, then η = Ψ(x) with
x ∈ supp μ∖{N} (Lemma 5(a)), so |R^s_mν(η)| ≤ 4|R^sμ(x)| ≤ 4Λ (Lemma 5(c)). By Lemma 2,
sup_{ℝ^m}|R^s_mν| = sup_{supp ν}|R^s_mν| ≤ 4Λ. Lemma 3 with L = 4Λ gives the growth bound. ∎

### Proposition 7 (density bound on the sphere) [proved]
Let m ≥ 2, d ≥ m+1, m−1 ≤ s < m, s > 1, μ = fσ on S = S^m ⊂ ℝ^d. Then θ_μ ≤ C_θ(m,s)Λ = 2^{4s}(1+c_g)Λ.
*Proof.* Let x ∈ ℝ^d, r > 0 with μ(B(x,r)) > 0, and pick x_0 ∈ S ∩ B(x,r); then B(x,r) ⊂ B(x_0,2r).
*Case 1: r ≥ 1/8.* For any x_1 ∈ supp μ, Lemma 1(d),(c) give μ(B(x,r)) ≤ μ(S) ≤ 2^{s−1}U(x_1) ≤ 2^s|R^sμ(x_1)| ≤ 2^sΛ
≤ 2^s(8r)^sΛ = 2^{4s}Λr^s.
*Case 2: r < 1/8 and x_0·N ≤ 0.* Then |x_0−N|² = 2 − 2x_0·N ≥ 2, and for y ∈ E := S ∩ B(x_0,2r),
|y−N| ≥ √2 − 2r > √2 − 1/4 > 1; so E ⊂ S∖{N} and, by Lemma 4(ii), |Ψy − Ψx_0| = 2|y−x_0|/(|y−N||x_0−N|) < 2·2r/√2 < 4r.
Thus Ψ(E) ⊂ B(Ψx_0, 4r), and by Lemma 5(d) and Proposition 6,
μ(B(x,r)) ≤ μ(E) ≤ 2^{s−1}ν(B(Ψx_0,4r)) ≤ 2^{s−1}·4c_gΛ(4r)^s = 2^{3s+1}c_gΛr^s.
*Case 3: r < 1/8 and x_0·N > 0.* Let ρ be the reflection x ↦ x − 2x_{m+1}e_{m+1} of ℝ^d: a linear isometry with
ρ(S) = S, ρ_*σ = σ, ρN = −N. Then μ′ := ρ_*μ = (f∘ρ)σ is in the same class, R^sμ′(ρz) = ρR^sμ(z) (since K(ρw) = ρK(w)),
supp μ′ = ρ(supp μ), so Λ′ = Λ; μ′(B(ρx,r)) = μ(B(x,r)), ρx_0 ∈ S ∩ B(ρx,r) and (ρx_0)·N = −x_0·N < 0. Case 2 for μ′
(with its own projected measure from the same pole N) gives μ(B(x,r)) ≤ 2^{3s+1}c_gΛr^s.
Since 2^{3s+1} ≤ 2^{4s} for s ≥ 1, θ_μ ≤ max(2^{4s}, 2^{3s+1}c_g)Λ ≤ 2^{4s}(1+c_g)Λ. ∎

### Lemma 8 ((E) for compactly supported measures with growth) [proved, importing (E)(a) and Lemma "thickening"]
Let d ≥ 2, 0 < s < d, and let ν ≠ 0 be a finite positive Borel measure on ℝ^d with compact support satisfying (G_β)
for some β ∈ (s,d]. Then sup_{ℝ^d}|R^sν| ≤ sup_{supp ν}|R^sν| + C_1(d,s)θ_ν.
*Proof.* (E)(a) (paper Theorem E(a), VERIFIED; hypothesis: 0 < s < d and a measure in 𝒜_d) does not apply directly
since ν ∉ 𝒜_d. Take φ ∈ C_c(ℝ^d), φ ≥ 0, ∫φ = 1, supp φ ⊂ B̄(0,1), and ν_δ = ν∗φ_δ. ν satisfies the hypotheses of the
paper's Lemma "continuity" (finite, compact support, growth exponent β ∈ (s,d]), so by Lemma "thickening": ν_δ ∈ 𝒜_d,
sup_{ℝ^d}|R^sν_δ| → sup_{ℝ^d}|R^sν| and limsup_{δ→0} sup_{supp ν_δ}|R^sν_δ| ≤ sup_{supp ν}|R^sν|. By Tonelli,
ν_δ(B(x,r)) = ∫φ_δ(z)ν(B(x−z,r))dz ≤ θ_νr^s, so θ_{ν_δ} ≤ θ_ν. Apply (E)(a) to ν_δ and let δ → 0. ∎

### Theorem 9 [proved]
*Proof.* Normalize S = S^m. Λ < ∞ by Lemma 0(a); Λ > 0 because for x ∈ supp μ, |R^sμ(x)| ≥ U(x)/2 ≥ 2^{−s}μ(S) > 0
(Lemma 1(a),(d)). By Proposition 7, θ_μ ≤ C_θΛ. μ ≠ 0 is finite, compactly supported, and satisfies (G_m) in ℝ^d with
m ∈ (s,d] (Lemma 0, Application). Lemma 8 gives sup_{ℝ^d}|R^sμ| ≤ Λ + C_1θ_μ ≤ (1 + C_1C_θ)Λ. ∎
*Where s ≥ m−1 is used:* only in Lemma 2 (and Lemma 2′ for Proposition 11). Lemmas 0, 1, 3, 4, 5, 8 hold for 1 < s < m.

### Corollary 10 [proved, importing (D), (K3) = EN18 Thm 2.3, and Lemma "thickening"]
(a) d = 3, m = 2. For 1 < s < 2 this is Theorem 9; for s = 1 it is (D) (constant 19.2). For 0 < s < 1: C*(3,s) < ∞ by
[EN18, Thm 2.3] (paper (K3)); μ satisfies the hypotheses of Lemma "continuity" (β = 2 ∈ (s,3]); and Λ > 0, because the
computation of Lemma 1(a) holds for every 0 < s < m and gives x·R^sμ(x) = −U(x)/2 < 0 on S (U > 0 as μ ≠ 0 has no atoms).
The "consequently" clause of Lemma "thickening" gives sup_{ℝ³}|R^sμ|/Λ ≤ C*(3,s).
(b) The same argument with C*(d,s) < ∞ for 0 < s < 1, and Theorem 9 for m−1 ≤ s < m, s > 1. ∎

### Proposition 11 [proved, importing nothing beyond Lemmas 1, 2, 2′, 4, 5]
*Proof.* Let x ∈ S. Orthogonal maps of ℝ^{m+1} preserve the class of μ and |R^sμ|, so we may assume x = −N; then
ξ := Ψ(x) = 0 and |x − N| = 2. By (5.1) at ξ = 0, R^s_mν(0) = dΦ_0^T T(x), so |R^s_mν(0)| = λ(0)|T(x)| = 2|T(x)|. By
Lemma 2 and Lemma 5(a),(c), 2|T(x)| ≤ sup_{supp ν}|R^s_mν| ≤ sup_{y∈supp μ∖{N}}(U(y) + 2|T(y)|) ≤ 2√2Λ. By Lemma 5(b),
U(x) = 2^{s−1}2^{1−s}V(0) = V(0) ≤ sup_{supp ν}V (Lemma 2′), and for η = Ψ(y) ∈ supp ν, V(η) = 2^{1−s}|y−N|^{s−1}U(y) ≤ U(y).
So U(x) ≤ sup_{supp μ}U ≤ 2Λ, and |R^sμ(x)|² = |T(x)|² + U(x)²/4 ≤ 2Λ² + Λ² = 3Λ². ∎
The scalar statement sup_S U = sup_{supp μ}U is a case of the known sphere maximum principle of Brauchart–Dragnev–Saff
(Potential Anal. 41 (2014), Theorem 5, kernel exponent s−1 ∈ [m−2, m)); the bound for the vector field is new as far as
we can tell. Numerically sup_S|R^sμ| = Λ in every example of §7 with supp μ ≠ S (as for s = 1 in (D)); whether √3 can
be replaced by 1 is open here.

## 6. Remarks

**Remark 12 (the order of blow-up (m−s)^{−1} is sharp) [proved, importing riesz-max-principle constructor_A Thm 4.7,
VERIFIED in that target's AUDIT.md].** Let C_sph(m,d,s) be the supremum of sup_{ℝ^d}|R^sμ|/Λ over round m-spheres in ℝ^d
and μ = fσ as above. The measures μ_ε = bσ + H_#(ε^{s−m}f_n(z/ε)dz) of Thm 4.7 (b > 0, f_n continuous and supported in
an annulus, H(z) = (z, −(1−|z|²)^{1/2}) the graph map onto the lower hemisphere, called Φ there) have the form fσ with f
continuous and ≥ 0 on a round m-sphere (the density of the second term is ε^{s−m}f_n(z/ε)/J_H(z), with Jacobian J_H ≥ 1,
supported in |z| ≤ εe^{2n} < 1),
and Steps 2, 3 and 5 of that proof bound the ratio of μ_ε itself from below by (bB_s + N_n)/((bB_s)² + a_n²)^{1/2} − o(1)
(Step 4 only transfers the ratio to 𝒜_d). Hence C_sph(m,d,s) ≥ (1+ρ_m(s)²)^{1/2} for 1 < s < m. (Caution for the
auditor: the paper proves its Theorem C with the profile on the tangent plane L_p, and its Appendix A.3 says of the
sphere-carried variant at s = 1 "we do not prove it"; the sphere-carried proof is constructor_A Thm 4.7, which passed the
hostile audit of that target. Only this remark depends on it.) As s ↑ m,
ρ_m(s) ~ 2Γ((m+1)/2)/(√πΓ(m/2)(m−s)), while Theorem 9 gives C_sph ≤ 1 + C_1C_θ with c_g ≍ ρ_m(s). So
C_sph(m,d,s) ≍ (m−s)^{−1} as s ↑ m, with constants depending on m, d. For m = 2, d = 3: (2−s)(1 + C_1C_θ) is
4.4·10^5, 9.9·10^5, 2.1·10^6, 3.2·10^6, 4.1·10^6 at s = 1.25, 1.5, 1.75, 1.9, 1.99 (bounded, as it must be; the constants
are not optimized). As s ↓ 1 (m = 2), c_g → π/ln 2 ≈ 4.53 and the bound stays finite, consistent with (D) at s = 1.

**Remark 13 (the rest of the sphere range reduces to the flat problem one dimension down) [proved].** Let m ≥ 3 and
1 < s < m−1. If C*(m,s) < ∞ (the open problem N047 in ℝ^m), then for every round m-sphere in every ℝ^d, d > m,
sup_{ℝ^d}|R^sμ| ≤ (1 + C_1(d,s)2^{4s}(1 + C*(m,s)c_g(m,s)))Λ.
*Proof.* Lemma 2 is used only in Proposition 6. Replace it by: for every finite ν ≠ 0 on ℝ^m with continuous density
g ≤ A(1+|η|)^{−γ}, γ > m, sup_{ℝ^m}|R^s_mν| ≤ C*(m,s) sup_{supp ν}|R^s_mν|. Proof: let χ_R be continuous, 0 ≤ χ_R ≤ 1,
χ_R = 1 on B(0,R), χ_R = 0 off B(0,2R); then χ_Rν ∈ 𝒜_m for large R and supp(χ_Rν) ⊂ supp ν. The tail τ_R = (1−χ_R)ν has
density ≤ A(1+R)^{−γ} and mass → 0, so |R^s_mτ_R(ξ)| ≤ A(1+R)^{−γ}σ_{m−1}/(m−s) + τ_R(ℝ^m) → 0 uniformly in ξ (split at
|η−ξ| = 1). Apply C*(m,s) to χ_Rν and let R → ∞. The projected ν of Lemma 5 qualifies (γ = 2m+1−s). Then Proposition 6
holds with 4C*(m,s)Λ in place of 4Λ, and Proposition 7, Lemma 8 and Theorem 9 follow as written. ∎
So, for instance, the first open case of N047 (C*(3,s) < ∞ for some 1 < s < 2) would give the maximum principle on round
3-spheres in every ℝ^d, d ≥ 4, for the same s. The converse direction is not clear: on S the normal component U/2
never vanishes, and (5.1) does not control U by the planar field.

**Remark 14 (route variants and kill checks).**
* *Duality proof of the growth lemma (planning note) [conditional on standard facts (F1), (F2)].* For m−1 < s < m,
  α = m+1−s ∈ (1,2), φ ∈ C_c^∞(ℝ^m): (F1) (−Δ)^{α/2}φ is smooth, O((1+|z|)^{−m−α}) and has integral 0; (F2)
  I_α((−Δ)^{α/2}φ) = φ (α < m since s > 1; ENV14 §17 proves the companion identity via Landkof's analytic continuation).
  Then for finite ν and u = |·|^{α−m}∗ν = V: γ_{m,α}∫φ dν = ∫(u(y) − u(x))(−Δ)^{α/2}φ(y)dy (Fubini needs only
  ν(ℝ^m) < ∞), and with φ = φ_0((·−x)/r) this is ≤ Lip(u) r^{m+1−α}∫|z||(−Δ)^{α/2}φ_0(z)|dz = Lip(u) r^s·(finite, as
  α > 1). So the sketch is correct for non-compactly supported ν; Lemma 3 avoids (F1), (F2) and gives an explicit constant.
* *ENV14 §17 directly (m = 2):* by truncation and mollification (Remark after Lemma 2). Not needed.
* *Brauchart–Dragnev–Saff:* their s-Kelvin transform ((54)–(57) of arXiv:1310.2765) is Lemma 5(b) with s replaced by s−1.
  They use it for the scalar potential only; the new input here is (5.1), which controls the planar vector field by the
  sphere field pointwise, together with the growth lemma and (E).
* *Why spheres are tractable while ℝ³ is open:* the conformal map flattens the m-sphere onto ℝ^m, where s ≥ m−1 is the
  (E)NV range; the price is a weight, which (5.1) shows is harmless, and a non-compact support, which Lemma 2 handles.

## 7. Numerics [numerical] (evidence only; no proof uses them)

Code in `code_A/`, run with `nice -n 10` and at most 2 threads; Python with NumPy. `sphere_fields.py`: fields and
potentials of fσ on S² and of the projected ν, by quadrature in geodesic polar coordinates graded at the evaluation
point (θ = πu^q), with the displacement y − c computed from the parametrization. A first version computed y − x by
subtraction; cancellation at the innermost rings gave spurious values up to 10^{23} in the planar scan. That version was
discarded and every run below was repeated with the fixed module.

* `check_identities.py` → `identities_out.txt` (densities: von Mises–Fisher κ = 4 centred at (1,1,1)/√3; two bumps, one
  near N; s ∈ {1.25, 1.5, 1.75}; up to 6 random points x ∈ S with x_3 ≤ 0.97 per case; dΦ by central differences):
  - chordal identity Lemma 4(ii): max rel. error 4.7·10^{−16}; Lemma 4(i): 8.9·10^{−16};
  - Lemma 5(b) U = 2^{s−1}|x−N|^{1−s}V∘Ψ: max rel. error ≤ 2.3·10^{−15};
  - (5.1), in the form dΦ_ξR^s_2ν(ξ) = 2^{−1−s}(|x−N|^{s+3}T(x) + U(x)|x−N|^{s+1}((N·x)x − N)): max rel. error
    6.7·10^{−11} to 1.1·10^{−6} (largest at s = 1.75, where the quadrature singularity is strongest);
  - normal component x·R^sμ(x) = −U(x)/2: max relative error ≤ 6.2·10^{−5};
  - Lemma 5(c): |R^s_2ν(Ψx)| divided by the middle bound 2^{−s}(|x−N|^sU + |x−N|^{s+1}|T|) is ≤ 0.83, and
    |R^s_2ν(Ψx)|/|R^sμ(x)| ≤ 1.07 (proved bound 2√2 ≤ 4).
* `check_ratios.py` → `ratios_out.txt` (axisymmetric densities; fields on a meridian, off-sphere radii 0.3–2.5 including
  1 ± 10^{−3}):
  - planar maximum principle for ν (along a ray; ν is radial): south cap ψ_0 = 1 (supp ν a disc) and north cap ψ_0 = 1
    (supp ν = {|ξ| ≥ cot(1/2)}, unbounded): max on supp ν vs off supp ν = 2.53 vs 0.30, 3.20 vs 0.22, 4.20 vs 0.16
    (disc) and 0.063 vs 0.0098, 0.052 vs 0.018, 0.045 vs 0.025 (unbounded support), at s = 1.25, 1.5, 1.75;
  - sphere ratios:

| density | s | sup_S/Λ | sup_{ℝ³}/Λ (location) | θ_μ/Λ (lower est.) |
|---|---|---|---|---|
| cap (1−(ψ/1)²)³₊ at south pole | 1.25 / 1.5 / 1.75 | 1.0000 / 1.0000 / 1.0000 | 1.23 / 1.36 / 1.67 (just outside, below the pole) | 0.95 / 0.92 / 0.91 |
| cap (1−(ψ/0.3)²)³₊ at north pole | 1.25 / 1.5 / 1.75 | 1.0000 / 1.0000 / 1.0000 | 1.10 / 1.26 / 1.49 (r ≈ 1.02–1.03, over the cap) | 0.96 / 0.93 / 0.93 |
| band (1−(y_3/0.3)²)³₊ | 1.25 / 1.5 / 1.75 | 1.0000 / 1.0000 / 1.0000 | 1.26 / 1.26 / 1.37 (outside, equator) | 0.74 / 0.60 / 0.65 |
| 1 + y_3 (full support) | 1.25 / 1.5 / 1.75 | 1.0000 / 1.0000 / 1.0000 | 1.38 / 1.55 / 1.78 (outside, over the north pole) | 0.88 / 0.81 / 0.74 |

  All ratios are far below the proved constants (C_θ ≈ 2.3·10², 6.4·10², 2.3·10³ and 1 + C_1C_θ ≈ 5.8·10⁵, 2.0·10⁶,
  8.5·10⁶ at s = 1.25, 1.5, 1.75), and sup_S = Λ in the 9 cases with supp μ ≠ S (for 1 + y_3, supp μ = S and this is
  trivial; Proposition 11 proves ≤ √3Λ). The largest ratios
  occur just outside the sphere, which is consistent with the mechanism of Remark 12 (normal bulk field plus the field
  of a concentrated part).

## 8. What would change on the N047 sheet (only after hostile audit and blind reconstruction)

* New verified item **(F) Round spheres, s > 1.** Let m ≥ 2, d ≥ m+1, m−1 ≤ s < m, s > 1, S ⊂ ℝ^d a round m-sphere,
  f ≥ 0 continuous on S, f ≢ 0, μ = fσ. Then θ_μ ≤ C_θΛ and sup_{ℝ^d}|R^sμ| ≤ (1 + C_1C_θ)Λ, Λ = sup_{supp μ}|R^sμ|,
  with C_θ = 2^{4s}(1 + 2^s(s−1)ρ_m(s)/(2^{s−1}−1)); moreover sup_S|R^sμ| ≤ √3Λ. Together with (D) and [EN18, Thm 2.3],
  round spheres in ℝ³ satisfy the maximum principle for every 0 < s < 2. The constant is of order (m−s)^{−1} as s ↑ m,
  which is the right order: the sphere-carried curvature-boost measures of riesz-max-principle constructor_A Thm 4.7
  give the lower bound (1+ρ_m(s)²)^{1/2} for this class (the paper's proof of (C) uses a tangent-plane variant).
* *Proof in brief*, to add: on S the normal component of R^sμ is −U/2 with U = ∫|x−y|^{1−s}dμ. Stereographic projection
  (the Kelvin-type transform of Brauchart–Dragnev–Saff with exponent s−1) maps μ to a measure ν on ℝ^m with continuous
  density, and the planar field of ν is at most 4|R^sμ| at the corresponding point. The in-plane maximum principle (ENV
  range s ≥ m−1, here for measures without compact support) and a growth lemma from the extension identity give
  ν(B(ξ,r)) ≲ Λr^s; pulling back from two antipodal poles gives θ_μ ≲ Λ, and (E) concludes.
* *Credit*, to add: (F) is new as far as we can tell; its ingredients (stereographic projection, ENV14, the
  Caffarelli–Silvestre kernel, (E)) are classical; the scalar sphere maximum principle is Brauchart–Dragnev–Saff (2014).
* *Still open*: delete "and the maximum principle on round spheres for 1 < s < 2". Add: the maximum principle on round
  m-spheres for 1 ≤ s < m−1 (m ≥ 3), which for 1 < s < m−1 would follow from C*(m,s) < ∞ (Remark 13); and whether
  sup_S|R^sμ| = sup_{supp μ}|R^sμ| for 1 < s < 2, as for s = 1.
* The literature status of the main problem stays STILL OPEN: Theorem 9 concerns a special class of singular measures.

## 9. Steps an auditor should attack hardest

1. **Lemma 2 without compact support:** decay and continuity of the planar field (Lemma 0(a)); Fubini with (I1) for a
   finite measure with unbounded support; the C¹ dependence of h(τ) near τ = 0; the harmonic case s = m−1.
2. **Identity (5.1) and Lemma 5(c):** the chain rule ∇(U∘Φ) = dΦ^T∇_S u needs U ∈ C¹(ℝ^d), which uses s < m (Lemma 0(b));
   the conformal factor λ = 2/(1+|ξ|²) and the factor (1+|ξ|²)^{(1−s)/2} in V = a·(U∘Φ).
3. **Lemma 5(a):** supp ν = Ψ(supp μ∖{N}) when N ∈ supp μ (then supp ν is unbounded); Proposition 6 needs only that
   every point of supp ν is the image of a point of supp μ.
4. **Proposition 7:** the case split by hemisphere, the bound |y−N| > 1 on S ∩ B(x_0,2r), the inclusion
   Ψ(S ∩ B(x_0,2r)) ⊂ B(Ψx_0,4r), Lemma 5(d), and the reflection in Case 3 (Λ′ = Λ).
5. **Lemma 8:** the transfer of (E)(a) from 𝒜_d to fσ via Lemma "thickening", including θ_{ν_δ} ≤ θ_ν.
6. **Lemma 3:** the lower bound V − P_t∗V ≥ (2^{s−1}−1)t^{1−s}ν(B̄(ξ,t/2)) and the use of (I0) via Tonelli for unbounded
   support.
7. **Remark 12:** that the Thm 4.7 measures are in the sphere class and that its Steps 2, 3, 5 bound the ratio of μ_ε
   itself.
8. **Novelty:** a further search for a maximum principle for vector Riesz potentials of measures on spheres (Kelvin
   transform, conformal methods), including 2025–2026 preprints.
