Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `cauchy-pv-zero-density`, problem N054)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N054-*/problem.tex`;
- the literature: Tolsa–Verdera, Ann. Acad. Sci. Fenn. Math. 31 (2006); Melnikov–Poltoratski–Volberg, arXiv:0704.0621; Jones–Poltoratski (2004); Tolsa, *Growth estimates for Cauchy
  integrals of measures and rectifiability*, GAFA 17 (2007), 605–643 (author's version on his web page), and Proc. AMS 128 (2000); Martínez-Finkelshtein–Rakhmanov, arXiv:0902.0193;
  Tolsa's book on analytic capacity; and anything else in print. Keep third-party sources in /tmp.

**Forbidden:**
- every other file in `targets/cauchy-pv-zero-density/` (constructor report, code, audits, `AUDIT.md`);
- every other folder under `targets/`; `STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`, and the git history of this target.

**Write only** `targets/cauchy-pv-zero-density/blind_reconstruction_A.md` and code in `targets/cauchy-pv-zero-density/code_blind_A/`.

## Setting
B(z,r) is the closed disc. For a finite Borel measure μ on ℂ and ε > 0, C_εμ(z) = ∫_{|w−z|>ε} dμ(w)/(z−w), and C(μ)(z) = lim_{ε→0} C_εμ(z) when the limit exists (principal value);
C_*μ(z) = sup_ε|C_εμ(z)|. μ has zero linear density at z if μ(B(z,r))/r → 0 as r → 0. "Rectifiable curve" means a curve of finite length; H¹ is one-dimensional Hausdorff measure.

## Claims
**C1 (uniqueness at points of zero linear density).** Let μ be a finite positive Borel measure on ℂ, U ⊂ ℂ open, h holomorphic in U. The set of z ∈ U at which μ has zero linear density,
C(μ)(z) exists and C(μ)(z) = h(z), has μ-measure zero. (First case: h = 0, U = ℂ.) No growth, curvature or maximal function hypothesis is made.

**C2 (structure of positive solutions).** Let μ be a finite positive Borel measure without atoms such that C(μ)(z) exists and equals 0 for μ-a.e. z. Then there are countably many
rectifiable curves Γ_i and 0 ≤ g_i ∈ L¹(H¹|Γ_i) with μ = Σ_i g_i H¹|Γ_i. The same holds if C(μ) exists μ-a.e. and takes only countably many values μ-a.e. (A deep published theorem may be used here, if
you quote it with its exact hypotheses.) Consequently μ = 0 if μ is purely unrectifiable, or if μ(B(z,r)) = o(r) for μ-a.e. z.

**C3 (characterization by one-sided gradients).** For μ as in C2 (finite, positive, no atoms) write ∇U = conj(Cμ) ∈ L¹_loc. The following are equivalent: (a) C(μ)(z) exists and equals 0 for μ-a.e. z;
(b) μ = g H¹|E with E countably 1-rectifiable and 0 < g ∈ L¹(H¹|E), and at μ-a.e. x, where μ then has an approximate tangent line x + ℝτ with density g(x), with n = iτ, the
fields ζ ↦ ∇U(x + rζ) converge in L¹(B(0,1)) as r → 0 to a constant V_+(x) on {Re(ζ n̄) > 0} and to a constant V_−(x) on {Re(ζ n̄) < 0}, with V_+(x) = −V_−(x). Then V_±(x) = ±πg(x)n.

**C4 (locally holomorphic phase).** Let ν be a finite complex Borel measure without atoms such that every point of ℂ has a disc D on which ν = hμ, with μ a finite positive measure on D and h holomorphic
without zeros near the closure of D. If C(ν) exists and equals 0 |ν|-a.e., then ν is carried by countably many rectifiable curves and |ν| is absolutely continuous with respect to arc length; if moreover |ν|
has zero linear density |ν|-a.e., then ν = 0.

**C5 (complex measures, finite exceptional set).** Let ν be a finite complex Borel measure without atoms, F = {a_1, …, a_n} a finite set (n ≥ 0), Q(z) = Π(z − a_k). Then the following are equivalent:
(i) C(ν)(z) exists and equals 0 for |ν|-a.e. z, and ∫_K C_*ν d|ν| < ∞ for every compact K ⊂ ℂ∖F; (ii) there is a polynomial P with deg P ≤ n − 2 (P = 0 if n ≤ 1) such that (Cν)² = P/Q a.e. with
respect to area. If they hold, then C_*ν(z) ≤ c Σ_k|z − a_k|^{−1/2} off F, and |ν| is absolutely continuous with respect to H¹ on a countably 1-rectifiable set. For given P, Q the measures in (ii) are exactly
ν = π^{−1}∂̄s, where s runs over the measurable functions with s² = P/Q a.e. whose distributional derivative ∂̄s is a finite measure. In particular ν = 0 if n ≤ 1. A positive, nonzero, compactly
supported ν is determined by P/Q; for n = 2 it is a multiple of the arcsine measure of the segment [a_1, a_2].

**C6 (sharpness).** The density hypothesis in C1 cannot be dropped: dμ = π^{−1}(1−x²)^{−1/2}dx on [−1,1].

**C7 (literature).** C1, C2, C3 are not in print; C5 is close to Melnikov–Poltoratski–Volberg (their Theorem 2.2 and Section 3) and Martínez-Finkelshtein–Rakhmanov (Section 5). Check this, and say precisely what is known.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise
  missing step). Order of priority: C1 with h = 0, C1 in general, C2, C5, C3, C4, C6, C7.
- Try to refute C1 as hard as you try to prove it: Cantor-type measures, measures with very irregular densities, sums of many small pieces at many scales.
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
