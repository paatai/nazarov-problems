Curated by Paata Ivanisvili

# N129, measurable sets, all ratios: second report of constructor A

Problem sheet: `problems/N129-sharp-constant-in-tur-n-s-lemma/`. Started 5:31 PM PT, 29 December 2026; this version 7:52 PM PT. Statements only: `statements_A2.md`.

**Status: PARTIAL.** Proved: for frequencies in an arithmetic progression the inequality of N129 holds with the constant 4 for every n, every interval I and **all measurable** E ⊂ I, without any loss (Theorem P). So the resonant sums, which beat the polynomials for periodic sets E, never beat the value (4|I|/|E|)^{n−1}. **Not claimed:** the target (T) (constant 4 for all real frequencies and all ratios), nor any new case for frequencies that are not in a progression. Section 4 says which cases remain open; there is one that the summaries so far do not name.

## 1. Claims

> **Theorem P.** Let N ≥ 1, a ∈ ℝ, h > 0, let P be an algebraic polynomial of degree ≤ N and p(t) = e^{iat}P(e^{iht}). For every bounded interval I and every measurable E ⊂ I, |E| > 0,
>
>   sup_I|p| ≤ (4|I|/|E|)^N sup_E|p|.
>
> The constant 4 cannot be replaced by a smaller absolute constant.

So if n real numbers λ_1, …, λ_n lie in {a, a + h, …, a + (n−1)h}, then sup_I|p| ≤ (4|I|/|E|)^{n−1}sup_E|p| for p(t) = Σc_je^{iλ_jt}. No relation between |I| and the period 2π/h is assumed.

> **Theorem P′ (products with different steps).** Let I be a bounded interval and p(t) = Π_{k=1}^N(a_k + b_ke^{ih_kt}), a_k, b_k ∈ ℂ, 0 < h_k ≤ 2/|I|. Then the same inequality holds for every measurable E ⊂ I, |E| > 0.

| claim | tag |
|---|---|
| Lemma 1, Theorem P for h|I| ≤ 2, Theorem P′ | [proved], Section 2; uses only Pólya's inequality |
| Theorem P for h|I| > 2 | [proved], Section 3; uses the sharp Remez inequality on the circle (Tikhonov–Yuditskii 2020) |
| Proposition 2 (what a near-counterexample must look like) | [proved], Section 4 |
| (T) for general real frequencies | open, Section 4 |
| "log-mean" form with the transplanted arcsine law | [false], Section 5 |

## 2. Small steps

Notation: L = |I|, δ = |E|. We use Pólya's inequality in the form

 (2.0) |{t ∈ ℝ : |q(t)| ≤ c}| ≤ 4c^{1/m} for q(t) = Π_{k=1}^m(t − x_k), x_k ∈ ℝ, m ≥ 1, c > 0

(the best constant is 4·2^{−1/m}).

**Lemma 1.** Let I = [a, b], b − a = L, h > 0, hL ≤ 2, z ∈ ℂ, x ∈ I, sin(h(x − z)/2) ≠ 0, and R(t) = |sin(h(t − z)/2)/sin(h(x − z)/2)|. Then either there is z′ ∈ [a, b] with R(t) ≥ |t − z′|/L for all t ∈ I, or R(t) ≥ cos 1 for all t ∈ I.

*Proof.* Let c be the centre of I and z = α + iβ. R does not change if α is replaced by α + 2π/h, so let |α − c| ≤ π/h. Put S_t = |sin(h(t − α)/2)|, B = |sinh(hβ/2)|. Then R(t)² = (S_t² + B²)/(S_x² + B²) ≥ min(1, S_t²/S_x²) (read 1 if S_x = 0). So it is enough to bound S_t/S_x from below by the numbers above, which are ≤ 1. Let s(r) = sin(hr/2); on [0, π/h] it is increasing and concave, and s(0) = 0.

(i) α ∈ [a, b]. For t ∈ I we have |t − α| ≤ L < π/h, so S_t/S_x ≥ s(|t − α|)/s(L) ≥ |t − α|/L. Take z′ = α.

(ii) α > b (the case α < a is symmetric). Let ϱ = α − b and r_t = α − t ∈ [ϱ, ϱ + L].
 If ϱ + L ≤ π/h: for r_t ≥ r_x, S_t/S_x ≥ 1 ≥ (b − t)/L. For r_t < r_x, concavity gives S_t/S_x = s(r_t)/s(r_x) ≥ r_t/r_x ≥ (r_t − ϱ)/(r_x − ϱ) = (b − t)/(b − x) ≥ (b − t)/L. Take z′ = b.
 If ϱ + L > π/h: then h(α − a)/2 > π/2, so h(α − c)/2 ∈ (π/2 − hL/4, π/2], and for t ∈ I, |h(α − t)/2 − π/2| ≤ hL/4 + hL/4 ≤ 1. So S_t ≥ cos 1 and R(t) ≥ cos 1. ∎

*Proof of Theorem P′.* We may assume that E is compact (inner regularity) and p ≢ 0. Let x ∈ Ī be a point with |p(x)| = sup_I|p| > 0 and M = sup_E|p|. Factors with a_kb_k = 0 have constant modulus. For the others a_k + b_ke^{ih_kt} = b_k(e^{ih_kt} − e^{ih_kz_k}) with z_k ∈ ℂ, and |e^{iht} − e^{ihz}| = 2e^{−h Im z/2}|sin(h(t − z)/2)| for real t. So |p(t)/p(x)| is a product of at most N functions R of Lemma 1, with the same point x. If m of them are of the first kind and l of the second kind, m + l ≤ N, then |p(t)/p(x)| ≥ (cos 1)^lΠ_{k≤m}|t − z′_k|/L^m on I. If m ≥ 1, then on E: Π|t − z′_k| ≤ L^m(cos 1)^{−l}M/|p(x)|, and (2.0) gives δ ≤ 4L[(cos 1)^{−l}M/|p(x)|]^{1/m}. (If M = 0, the set {Π|t − z′_k| = 0} would contain E, but |E| > 0; so M > 0.) Hence |p(x)|/M ≤ (4L/δ)^m(1/cos 1)^l ≤ (4L/δ)^{m+l}, because 1/cos 1 < 2 < 4L/δ. If m = 0, |p(x)|/M ≤ (1/cos 1)^l ≤ (4L/δ)^N. ∎

*Theorem P for hL ≤ 2* is the special case h_k = h: P(w) = CΠ(w − w_k), deg P ≤ N. ∎

*The constant 4 is best possible:* for h → 0 the functions P(e^{iht}) approximate all polynomials of degree N locally uniformly, and for I = [0, 1], E = [1 − δ, 1] the best constant for polynomials is T_N(2/δ − 1); its N-th root tends to (1 + √(1−δ))²/δ as N → ∞, and δ times this tends to 4 as δ → 0.

## 3. Large steps

Let hL > 2. Let E be compact, M = sup_E|p|, and let E* ⊂ ℝ/2πℤ be the set of the classes of ht, t ∈ E. So |P| ≤ M on {e^{iθ} : θ ∈ E*}. I is covered by m = ⌈hL/2π⌉ intervals of length 2π/h; on the interior of each of them t ↦ ht mod 2π is injective, so

 (3.1) |E*| ≥ hδ/m.

**(TY)** (S. Tikhonov, P. Yuditskii, *Sharp Remez inequality*, Constr. Approx. 52 (2020), 233–246, Theorem 1.2.) If P is a polynomial of degree N, |P| ≤ 1 on a set of arguments E* ⊂ ℝ/2πℤ with |E*| ≥ 2π − s, 0 < s < 2π, then |P| ≤ T_N(1/cos(s/4)) on the unit circle.

Here T_N(y) ≤ (y + (y² − 1)^{1/2})^N, and for y = 1/cos(s/4), s = 2π − |E*|, y + (y² − 1)^{1/2} = (1 + sin(s/4))/cos(s/4) = cot(π/4 − s/8) = cot(|E*|/8). (If |E*| = 2π, then |P| ≤ M on the circle by continuity. If deg P < N, use N replaced by deg P; the bound below is ≥ 1.) As cot u ≤ 1/u on (0, π/2),

 sup_ℝ|p| ≤ (8/|E*|)^NM ≤ (8m/(hδ))^NM.

It remains to see that 2m ≤ hL. Let ϑ = hL/2π > 1/π. If ϑ ≤ 1, then m = 1 and 2 < hL. If ϑ > 1, then m < ϑ + 1 < 2ϑ < πϑ = hL/2. So 8m/(hδ) ≤ 4L/δ. ∎

*Remark.* For hL ≥ 2 this gives more: sup over ℝ in place of sup over I, and for hL → ∞ the constant 4/π in place of 4. If Λ lies in a progression with M + 1 terms, M ≥ N, the exponent is M; so (T) also holds for n-term sums whose frequencies fill a progression up to o(n) places.

## 4. What this means for (T); which cases are open

* The two known extreme types, coinciding frequencies (polynomials) and full resonance (progressions), both satisfy the bound (4|I|/|E|)^{n−1} for all E and all n, exactly.
* Cases settled for general real frequencies (constructor A, Theorem A; constructor B, Theorems C, D, E): |E| ≤ δ_0|I|; spread ≤ κ_0(n−1)/|I|; well spread frequencies (at most η_1(n−1) in each interval of length K_1(n−1)/|I|) for |E| ≤ |I|/2.
* **Open** for |E| > δ_0|I|: (a) a fixed proportion of the frequencies in an interval of length K_1(n−1)/|I| and the rest far away, and also (b) **intermediate spread**: *all* frequencies in one interval of length K_1(n−1)/|I|, but spread > κ_0(n−1)/|I|. Theorem C needs the small constant κ_0, Theorem E the large constant K_1. So removing the far frequencies and applying Theorem C to the cluster does not finish (a) either, unless the cluster has spread ≤ κ_0(n−1)/|I|; (b) must be solved first.

**What a counterexample must look like.** For fixed N let A_N be the smallest number with sup_I|p| ≤ (A_N|I|/|E|)^N sup_E|p| for all (N+1)-term sums p with real frequencies, all bounded I and all measurable E ⊂ I (so A_N = A_n^{meas} ≤ 316).

> **Proposition 2.** Let 0 ≤ ε < 1, let p be an (N+1)-term sum with real frequencies, I = [0, T], E ⊂ I measurable, s = sup_E|p|^{1/N}, sup_I|p| = 1 and |E| ≥ (1 − ε)A_NTs > 0.
> (i) For every bounded interval J ⊃ E: sup_J|p|^{1/N} ≤ |J|/((1 − ε)T). For every t ∈ I: |E ∩ [t, T]|·sup_{[t,T]}|p|^{1/N} ≤ (1 − ε)^{−1}(1 − t/T)|E| and |E ∩ [0, t]|·sup_{[0,t]}|p|^{1/N} ≤ (1 − ε)^{−1}(t/T)|E|.
> (ii) If ε = 0, |p(0)| = 1 and inf E > 0, then |p(t)| ≤ (1 − t/T)^N for all t < inf E (also for all t < 0), (log|p|)′(0) = −N/T, and |p| < 1 on (0, T).

*Proof.* (i) For a bounded interval J and F = E ∩ J the definition of A_N gives |F| ≤ A_N|J|s/sup_J|p|^{1/N}, and A_NTs ≤ |E|/(1 − ε). (ii) The first inequality is (i) with J = [t, T]. The function log|p(t)| − N log(1 − t/T) is differentiable near 0 and has a maximum at 0, so its derivative vanishes there. Let 0 < y < T and |p(y)| = 1. As |E| = A_NTs, |E ∩ [0, y]| ≤ A_Nys and |E ∩ [y, T]| ≤ A_N(T − y)s, there is equality in both. If s = 1 then |E| = A_NT ≥ 4T(1 − o(1)) is impossible (A_N ≥ 4·2^{−1/N} ≥ 2 > 1), so s < 1, |p| > s near y, and inf(E ∩ [y, T]) > y. So the first part of (ii) holds for the interval [y, T] with y in place of 0: (log|p|)′(y) = −N/(T − y) < 0, and |p| > 1 at points t < y near y. Contradiction. ∎

So if the best constant is attained, the extremal p has no "full gap" (a point between two parts of E where |p| is again maximal), it leaves its maximum with exactly the slope of (1 − t/T)^N, and it nowhere grows faster than polynomials of degree N. So a counterexample with an attained constant would be of polynomial type near its maximum, and its set E would have gaps, none of them full (for a single interval E the constant is ≤ 4 by the exact interval theorem). Whether the constant is attained is not known.

*Route for (b)* (different from removing far frequencies): work with the maximisers of log|p(x)| − ∫log|p|dμ for a probability measure μ on E; they have n − 1 real zeros in E (maximum principle in the coefficients). Numerically (`code_A/coincide.py`, n = 3, 42 cases) all zeros of a maximiser coincide, except for two cases with large spread and small values. A sum with a zero of order N at y is, up to a constant, (t − y)^N M̂(t − y) with M̂ the Fourier transform of the B-spline with knots Λ, and one would need only one inequality about B-splines. Missing: a proof that zeros can be merged, and the inequality for M̂ [open].

## 5. Ideas tried and dropped

* *Log-mean inequality with one measure per set.* Let χ: [0, δ] → E be the monotone measure preserving map and μ_E the image of the arcsine law of [0, δ]. "log sup_I|p| − ∫log|p|dμ_E ≤ N log(4|I|/|E|)" is true for polynomials, but **false** for n = 2: p(t) = sin πt, I = [0, 1], E = [0, δ/2] ∪ [1 − δ/2, 1]; the left side is log(1/δ) + 2log 2 + 4G/π − log π + o(1) = log(4/δ) + 0.0215… (G = 0.91597… Catalan's constant). Random tests (`arcsine_mean.py`, `removal.py`) had not found this. A measure that depends on E in a different way is not excluded. (An earlier version of this file, 7:29 PM PT, stated this inequality as a conjecture and claimed it for sums with one zero of order N; both are withdrawn.)
* *Removing an extreme frequency at the cost log(4|I|/|E|) per step* in this functional: numerically true for spread ≥ 2N/|I| and sums with one zero of order N (`removal.py`); false for smaller spread (two clusters); by the previous item the functional has to be changed anyway.
* *Domination by products of sines* (for every p a probability measure on pairs (h, z) with (1/N)log|p(t)/p(0)| ≥ ∫log|sin(h(t − z)/2)/sin(hz/2)|): false without the condition that |p| has its maximum at 0 (linear programming, two clusters, defect 0.06–0.09 [numerical]); with this condition no counterexample for n = 3 [numerical], no proof.
* *Pointwise comparison |p(t)/p(x)| ≥ Π|t − z_k|/|I|^N with the prescribed zeros z_k*: this is what Lemma 1 gives for small steps; for general Λ it holds numerically for spread ≤ 3.7N/|I| and N ≤ 6 (`pd_kappa.py`), but for N → ∞ and two clusters it fails from spread N/|I| on, because p has further zeros.
* *Merging two zeros* does not always increase the functional (`pairconv.py`).
* *Zero counts alone* (Langer's lemma) allow configurations of zeros that lose a constant factor per degree (for example dense zeros directly to the right of I and none on the left), also for sums with one zero of order N.
* *Rigidity of near-extremal sums* (polynomials B_y(s) = Σ_jc_je^{iλ_jy}Π_{k≠j}(s − λ_k), |B_y(λ_j)| independent of y): in a gap of E each block of frequencies is resonant or not; if all are resonant the gap is full and constructor B's Theorem 1 applies. But polynomials can have sets E with gaps that are not full, so gaps must also be closed by moving E; no argument for mixtures.

## 6. Literature

Used: G. Pólya's inequality for sublevel sets; Tikhonov–Yuditskii 2020 (statement checked in the preprint arXiv:1809.09726, Theorem 1.2). Related: E. Nursultanov, S. Tikhonov, *A sharp Remez inequality for trigonometric polynomials*, Constr. Approx. 38 (2013); F. Nazarov, Algebra i Analiz 5 (1993), Theorem 1.5 (constant 316 for all sums). For sets E in an interval shorter or longer than the period we found no statement with the constant 4|I|/|E|; one short web search (29 December 2026, 7:43 PM PT) only, so: NOT FOUND, novelty not verified. The proof is short; for |I| = period it is contained in (TY).

## 7. Steps an auditor should attack

1. Lemma 1 (ii): the reduction |α − c| ≤ π/h and the bound cos 1 in the last case.
2. Proof of Theorem P′: Lemma 1 is applied to all factors with the same point x, which need not be the maximum point of the single factors.
3. (3.1) and 2m ≤ hL for hL slightly larger than 2 and slightly larger than 2π.
