Curated by Paata Ivanisvili

# N055: hostile audit of the text R4 (Theorem A, mean potential; Theorem B, thinness; all 1 < s < d−1, all d)

**Verdict: Theorem A and Theorem B VALID WITH FIXES,** for all 1 < s < d−1 and all d, as stated; the two fixes (issues 1 and 2) are one line each and change neither a statement nor the logic. No fatal gap. Section 7, item 3 of the text is right as a plan but incomplete; a complete text is proposed. Audited text: n055_R4_audit_version.md, md5 5b222d24934094936f23f489ef580887.
Started: Wednesday, 30 December 2026, 3:43 AM PT. Finished: 4:01 AM PT. No file n055_R4_blind_* was opened.

## 1. Verdict per claim

| Claim | Verdict |
|---|---|
| R4.1 (Lemmas 2.1, 2.2), every d | VALID |
| R4.2 (Lemmas 3.1, 3.2), every d, s integer or not | VALID |
| R4.3 (Lemma 4.1, Proposition 4.2) | VALID WITH FIXES: one constant in the definition of U(y,R) (issue 1) |
| **Theorem A** (mean potential), all 1 < s < d−1, all d | **VALID WITH FIXES** (issues 1, 2; one line each) |
| **Theorem B** (thinness), all 1 < s < d−1, all d | **VALID WITH FIXES** (the same two lines) |
| Section 7, item 3 (what remains) | correct as a plan, incomplete as a list of conditions (issue 3, Section 7 below) |

No fatal gap. No condition on (s,d) enters: from [G] and [R2] only parts without (P), (C) are used.

## 2. Table: step, what I checked, result

| Step | What I checked | Result |
|---|---|---|
| 2.1 | constants of the Gaussian mixture; J^> for finite energy; \|v\| ≤ r_0 and \|v\| > r_0; second proof of the sign: J = (3−s)^{−1}∂_f²\|v\|^{3−s} | correct for all s > 1, all d |
| 2.2 (a) | sign of −K·X(x′); (s+1−γ)/2 = 1+δ | correct |
| 2.2 (b), (c) | freezing of DX with error κ+τ; Σχ_iχ_i′ = 1+O(τ²/κ²); r^{1−s}e^{−\|v\|²/4r²} ≤ C max(\|v\|,r)^{1−s}; 1−γ_i/(s−1) ≥ 2δ/(s−1) | correct; constants independent of ρ_0, ν |
| 2.2 (d) | (s−1−γ)/2 = δ | correct |
| 3.1 | embedding at height ρ_0; exponent 2m = s−1+γ; factor δ−iξ; φ = ∫_0^{N′}[T(a+u)−T(a+M−δ+u)]du; φ ≤ 3π/4; three cases | correct; also numerically (Section 5) |
| 3.2 | (i) error δ_1/h = h; (ii); (iii) s−1 < k; the pigeonhole: C_4 does not depend on n, b_0 = h_n² does not depend on ν | correct |
| 4.1 | terms (i), (ii) of [R2]; H² ≤ CV; \|X\| integral with 1−γ+s−1 = 1+2δ; scales ρ_j > 2R; p against p_ν; flat case | correct after issue 1 |
| 4.2 | M ≤ C∫G_j; Σ_jG_j ≤ C_τp; Vitali with f comparable on 40R_*; Chebyshev; absorption with the shift by 32; ≤ n_0+1 runs | correct; κ, n_0 depend on d, s, δ |
| 5.1, 5.2 | exponents 3ε/32−ε/4 ≤ −ε/8; points with small f; R_* ≥ t; en ≤ Cat²P(8r); (R_*/ρ_min)^{δ} ≤ T^{ε/200} | correct |
| 5.3 | iteration, (5.2) | correct; ε < ε_0/4 is not used |
| 6.2 | (5.2) for the balls B(p_0,4ϱ_{i+1}); either mass < T^{−C_3} or gain T^{−ε/13} | correct |
| 6.3 | [G, 6.3 (i)–(iii)] for every non-decreasing g | correct |
| 6.4 | pairs O × (S∖O): negative only if \|x−y\| ≥ cr; p_O ≤ Cμ(O)^{1/s} | correct |
| 6.5 | c_0 ≥ (13/16)θ_0²w²; comparability; R_* ≥ T^{−1−ε_7} > ρ_min; Cases I, II | correct |
| 6.6, iteration | 2C_2η_* conditions; contraction 4^9θ_0 = 1/2 | correct |

## 3. Issues

**1. To be fixed (Section 4, definition of U).** A charge x′ ∈ B(0,T/8) can have the distance 9T/64 from y, but the largest dyadic number ≤ T/4 may be smaller than 9T/64. Then the bound |Q|R+… ≤ CH misses an annulus. *Fix:* "U(y,R) = Σ_{R≤2^i≤T/2}u(y,2^i)". Then all charges of B(0,T/8) are counted, B(y,T/2) ⊂ B(0,T), and U(y,R_*) ≤ CMR_*^{1−s} stays true. Nothing else changes.

**2. To be fixed (Section 1, definition of t for all (s,d)).** a > 0 is proved in [G, 5.1] under (P) and in [R2, Section 4] under (C). *Fix, add:* "a > 0 for all (s,d): if a = 0, then E is compact. In the local equation with a large radius F = 0. A field that is constant on E gives q = 0, and a field equal to x on E gives ½∬|x−x′|^{1−s}dμdμ = 0, so μ = 0. (This is Proposition 10.2 of Jaye–Nazarov.)"

**3. To be fixed (Section 7, item 3).** The list of what remains is incomplete; text in Section 7 below.

**4. Cosmetic.** Theorem A: say that ε < ε_0/4 in Section 5 is only a convenience. Remark after 3.2 ("there the form may be negative"): true for signed densities from d = 20 on, and, by my computation, for positive measures from d = 34 or 36 on (Section 5, item 3); this could be said there. Proposition 4.2: for the measurability of Y assume that f is continuous on E; this is so in both applications.

## 4. The points that decide the validity, own derivations

**4.1 Close pairs are harmless in every dimension.** For close pairs b(x,x′) ≈ ω^{−γ}[|v|^{1−s}−γ_x|v|^{−s−1}(v·x̂)²] with γ_x ≤ γ < s−1. Write this as (1−γ_x/(s−1))|v|^{1−s}+(γ_x/(s−1))J(v), J(v) = |v|^{1−s}−(s−1)|v|^{−s−1}(v·f)². Direct differentiation gives ∂_f²|v|^{3−s} = (3−s)J(v). The Fourier transform of |v|^{3−s} is a multiple of |ξ|^{s−3−d} with the sign of (s−3), so the one of J is C(ξ·f)²|ξ|^{s−3−d} with C > 0. The sign does not depend on d. (At s = 3 take the limit, or the Gaussian formula of the text.) So the close pairs give at least (2δ/(s−1)) times their energy, up to pairs at distance ~ τω. The dimension enters only through pairs at distances comparable to ω, and these are put into M_τ with absolute values.

**4.2 Typical centres.** Three facts, no other input:
1. *Few bad scales.* The energy of the pairs at distance ~ ρ_j, seen from y, is at most C∫_{B(y,4ρ_j)}G_jdμ, and Σ_jG_j ≤ C_τp. If scale j is bad for all y in a set Y_j, disjoint balls and the comparability of f give ∫_{Y_j}f p ≤ (C/κ)∫f G_j. Summation over j: on average at most C_τ/κ bad scales, with respect to f p dμ. The number of all scales (~ log T) does not matter.
2. *A run of good scales.* There M_τ is absorbed, and the one-centre inequality gives en(y,ρ) ≤ C_δ(R/ρ)^{2δ}log²T·Z(R): the energy density does not grow inwards.
3. *A bad scale* costs the factor 2^{s−1}, at most n_0 times.

So p(y)² ≤ (log T)^{C(δ)}T^{C_sδ}Z(y) for all y outside a set that carries at most one quarter of ∫f p dμ, and this quarter is absorbed on the left. This is the only place where a supremum of p was replaced, and the logic is sound: the exceptional set depends on f, but P(r) is a supremum over f of quotients, so for every single f the exceptional part is absorbed before the supremum is taken. The recursion P(r) ≤ T^{−ε/11}(P(8r)+ar²) uses P at the radii r and 8r only through f_{0,4ρ} and f_{0,8r}, which are admissible because μ(B(0,1)) ≥ c. All constants are uniform in x_0 and ϱ: they enter only through |∇(1−|x−x_0|²/ϱ²)| ≤ 2/ϱ and the lower bound T^{−C_3} for the mass.

**4.3 Flat measures: positivity in dimension k+1, not d.** The phase in dimension D is φ = ∫_0^{N}[T(a+u)−T(a+M−δ+u)]du with N = (D−s+1)/2. For D = d large, N is large and φ exceeds π. A measure near a k-plane is compared with a measure on ℝ^k; the regularization ρ_0 adds one dimension. So D = k+1 and N = (k+2−s)/2 ∈ (1,3/2] because k−1 ≤ s < k. Hence φ ≤ arctan(η/a)+½T(a+1) ≤ 3π/4 for all s, also for integers (N = 3/2). Only the upper bound on dim is used: the measure may live near a plane of lower dimension, or have any structure at scales below ρ_0. If dim L_0 < k, one enlarges L_0 to dimension k.

**4.4 From Theorem A to Theorem B.** In [G, 6.3] the pointwise bound of p was used once: the pairs in B(0,2r)² contribute ≥ −Cw²r^{−2}∫f(x)p(x)dμ(x) to the local equation with the field f∇Ψ. This is a mean value with the weight f, so a bound ∫f p dμ ≤ T^{−c}ar²∫f dμ is exactly what is needed. Theorem A does not give it directly: f lives in {Ψ > c_0/2} and varies on the scale w (the thickness), which can be much smaller than T^{−ε/8}r. The text applies Proposition 4.2 again, with R_* = T^{−ε_7}w. My check of Z(y), y ∈ E, |y| < r, with W_0 = ∫_{B(0,2r)}p dμ ≤ CMar² (Theorem A at the radius 4r) and Mt^{1−s} = at²:
- *w ≥ T^{−ε_7}t:* R_*^{1−s}M ≤ T^{2(s−1)ε_7}at², so en(y,64R_*) ≤ CT^{2sε_7}at²·ar² = CT^{2sε_7}(t/r)²(ar²)², and U ≤ CT^{2sε_7}(t/r)²ar². As t/r ≤ T^{−16sε_7}, both are small.
- *w < T^{−ε_7}t:* here R_*^{1−s}M is of no use. But on B(y,2t) the measure lies within 2w of an affine k-plane through y, by the definition of w itself. So (4.1) holds without M_τ between ρ_0 = 2w/b_0 and t: en(y,ρ) ≤ C_δ(t/ρ)^{2δ}V(y,t), V(y,t) ≤ C(t/r)²(ar²)². From ρ_0 down to R_* the trivial step costs (ρ_0/R_*)^{s−1} ≤ CT^{(s−1)ε_7}. This is not circular: only the number w = Y(2r) enters, whatever its size.
- |q|+a|y| ≤ Car, so the third term of Z^{1/2} is ≤ CT^{−ε_7}w·ar ≤ T^{−ε_7}ar².

In all cases p(y) ≤ T^{−ε_7/4}ar² for typical y. The touching inequality then holds at some x with Ψ(x) > c_0/2, hence |x_N−b|² ≥ θ_0²w²/4, and gives 2ηa|x_N−b|² ≤ C_2η²aw²+T^{−c}a(Y^*)²+Cawr²/T. With η ≤ η_*(d,s) this is w² ≤ C_η{T^{−c}(Y^*)²+wr²/T}.

**4.5 Small masses near the maximum of Ψ.** A mean value argument needs ∫f dμ ≥ T^{−C}. If {Ψ > c_0+½θ_2w²} has mass < T^{−C_3}, the text uses the original weight (Ψ−c)_+. Let f(x) > 0 and let y be outside this set. Then f(y) = 0 and Ψ(x)−Ψ(y) ≥ θ_2w²/4, so (x−y)·∇Ψ(x) ≥ θ_2w²/4−Cw²|x−y|²/r², which is positive for |x−y| ≤ c√θ_2 r. The remaining pairs are far apart and cost Mr^{1−s}; the pairs inside the set cost p_O ≤ Cμ(O)^{1/s}. So no information on p is needed there. The alternative (m ≤ c_0+θ_2w²) puts mass ≥ T^{−C_3} at a level comparable with the maximum, and 6.5 applies. The two cases are complementary; the case c_0 = 0 belongs to the first one or gives Y(r′) < θ_0w.

**4.6 Integers, and measures of small dimension.** For integer s, k = s+1 ≤ d−1, tr_P 𝐀 ≥ a for dim P = s+2, and N = 3/2 in 4.3. The plane P in Theorem B then has dimension ≤ s+1, not ≤ s. If E near 0 lies near a plane of dimension < k, nothing in the proof changes; there is no lower bound for the dimension anywhere.

## 5. Tests; search for a counter-scenario

Own programs with outputs: EX/code_n055_R4_hostile.

1. *flat_positivity.py (Lemma 3.1).* For 22 values of s in (1,40.5], integers included, and δ from 10^{−4} to δ_0: the minimum of (δcos φ+ξsin φ)/δ in dimension k+1 is 1.000 (needed ½), max φ = 2.02 (claimed ≤ 3π/4 = 2.36). In ℝ^d itself, s ≈ d/2, the same inequality fails from d = 22 on (minimum −182 for d = 22, −1350 for d = 30). So the comparison with ℝ^k is essential, and it is used correctly.
2. *form_gamma.py.* Both spectral formulas of 3.1 (factor δ−iξ, line Re z = s−1−δ) against direct quadrature, 15 cases with s = 1.5, 2.5, 3, 4.7, 10.5: ratio 1.00000.
3. *Counter-scenario, d ≥ 20, s ≈ d/2 (positive_measures.py, positive_measures_check.py).* Rings {r(cos α f+sin α σ): σ ∈ S^{d−2}, σ ⊥ f} at the radii r = e^{jL}, masses r^{(s−1+γ)/2}, γ = s−1−0.02. Minimum over α and L of (one-centre form)/∫|x|^{−γ}p dν:

| d | 20 | 24 | 28 | 32 | 34 | 36 | 40 | 60 | 100 | 200 |
|---|---|---|---|---|---|---|---|---|---|---|
| s = d/2 | +.0011 | +.0008 | +.0006 | +.0004 | +.0002 | −.0001 | −.0014 | −.029 | −.087 | −.158 |

   Pair kernels and multipliers give the same numbers to six digits. *End point γ = s−1,* the field of [R2, Theorem Q] (endpoint.py): the form per ring, divided by its self term, has the minimum −0.014 (d = 34), −0.13 (d = 36), −0.48 (d = 40), −8.1 (d = 60); 10 rings are enough for −0.22 at d = 40; for d ≤ 30 no negative value was found. *Consequence:* the form is negative also on positive measures if d ≥ 34 and s is about 0.65d. So the condition (C) of [R2, Theorem Q] cannot be removed just by using that μ ≥ 0, and the term M_τ in Lemma 2.2 cannot be dropped. (Numerical, not a proof.)
   *Why this does not hit Theorem A.* For the centre 0 of this measure every scale is bad (M_τ(ν;ρ) is comparable to the energy at every scale). By 4.2 this can happen only for centres that carry little of f p dμ: a point y on a ring sees this structure only at the scale |y|; at smaller scales it sees its own ring, a flat piece of dimension d−2. To spoil Theorem A, most points (for f p dμ) would need more than n_0 bad scales, and this contradicts Σ_j∫f G_jdμ ≤ C_τ∫f p dμ, whatever d and s are.
4. *Equal energy on all N scales* (μ of dimension s−1 between ρ_min and R_*, u ≈ u_0): p ≈ Nu_0, M/W ≈ 1/N. For N > 1/κ all scales are good, for N ≤ 1/κ all are bad, but there are at most n_0 of them. (4.2) says N²u_0² ≤ (log)^C·Nu_0², consistent.
5. *Planes.* s integer, μ = 𝓗^s on an s-plane: t is comparable to T, the hypothesis t < T^{1−ε_0} fails, and the theorems say nothing, as they must.

## 6. Order of the constants

*Theorem A:* ε, C_3 → δ with δ(2s+1) ≤ ε/200 → κ_part = c_1δ, τ = κ_part² (Lemma 2.2), b_0 = b_0(d,s,δ) → C_δ, κ, n_0 (Proposition 4.2) → Λ(C_3,ε,s) → J → T_0(μ, all of these). Nothing depends on x_0, ϱ, r.
*Theorem B:* ε_0 → ε_1 → ε_2 ≤ ε_0/2, ε_2 so small that ε ≤ ε_1 → ε_7 = ε_2/(16s) → ε = ε_7/16 → δ ≪ ε; η_*(d,s) from 6.4 and 6.6, then η (finite set); Λ_0, I in 6.2 → C_3 ≥ max(Λ_0, s(s+3)) → Λ → T_0. The numbers θ_0, θ_2 are absolute. η does not depend on T, and C_η in 6.6 is therefore a constant. Consistent.

## 7. Section 7 of the text: which conditions remain, and for what

*Judgement.* Item 3 names the right tools, and it is right that Theorem B removes (C) only from the thinness. But it does not say where (C) or (P) enters, although Section 1 announces this, and three points are missing: the case t ≥ T^{1−ε_0}, the second level for integers s, and the exclusion of m-planes for non-integer s. Proposed text:

"3. *What remains for Question 10.4.* Theorem B, the local equation, Lemma 6.1 of [G] and the Liouville theorems on ℝ^k need no condition on (s,d) (there the forms are used in ℝ^{k+1} only). A condition is still used for:
(α) *Flat scales, w ≤ ρ ≤ t:* D(ρ) ≤ T^{o(1)}at. The proof is by compactness, so it needs bounds at all scales r ≤ ρ, also r < w, with constants that do not depend on T; Theorem A loses a power of T and is not enough. Known: the cubic estimate h(R) ≤ CD(R)³R^{s−κ_0} under (P) ([G], [R2]); or, for s > 3 under (C), the mean estimate and the small gain θ(p,r) ≤ CD(R)(R/r)^{1−β} ([H2], [H3], [R3]). With the second set one also has to exclude m-planes, m = floor(s), if s is not an integer ([H3, Theorem H4]).
(β) *Below the scale h ≈ t²/T:* c ≤ T^{o(1)}D(h)h^A (the density grows inwards at most like r^{−A}). A loss T^{o(1)} is harmless here. Known: A = s−2k/3+o(1) under (P), A = 1 under (C).
(γ) *The case t ≥ T^{1−ε_0},* which Theorems A and B do not treat: the same bound at the scale T^{1−ε_0} gives M ≥ T^{s−A−o(1)}.
(δ) *Integers s:* P has dimension ≤ s+1; a second step to dimension ≤ s is needed (constructor_R4b.md), with (α), (β) for the effective field.
With an exponent A in (β) the result is μ(B(0,R)) ≥ R^{g−o(1)}, g = [s+(s−1)A]/(1+2A) for non-integer s, which is > s/2 if and only if A < s/2; and g = 2(s−A)/(2+A) for integers s, which is > s/2 if and only if A < 2s/(s+4)."

*Derivation.* M = at^{s+1}, a ≤ 1/T, h = t²/T. (α), (β): at·h^A ≥ T^{−o(1)}. In exponents, t = T^τ, M = T^g: g ≥ (s−2A)τ+A and τ ≥ (g+1)/(s+1), so g(1+2A) ≥ s+(s−1)A. For integers s, M = λat_2^{s+1}, h_2 = t_2²/(λT), t_2/T ≤ λ ≤ 1; the minimum is at λ = t_2/T: M = at_2^{s+2}/T, at_2^{2+A} ≥ T, so M ≥ T^{2(s−A)/(2+A)}. *Check:* A = s−2k/3 gives g_1(s) of [G], [R2]; A = 1 gives (2s−1)/3 of [H3] and 2(s−1)/3 of [R3]; for s = 2 one needs A < 2/3, as in [G2]. (Also checked with a linear program.)

So at present, outside (C) (that is d ≥ 16 and 5 < s < d−3) the steps (α) and (β) are open, not the thinness. (The one-centre form is positive for d ≤ 19, see issue 3 of my audit of R2; whether [H3] and [R3] extend to d ≤ 19 I did not check.)

## 8. Answer to the question of the source; novelty and credit

The text does not claim an answer to Question 10.4, and Theorems A and B alone give none. They are a step: for every nice reflectionless μ ≠ 0, all 1 < s < d−1 and all d, the part of the support inside the critical scale t is thin around a plane of dimension ≤ floor(s)+1. Open for the question: (α)–(δ) outside (C).

One search (30 December 2026) found nothing comparable. The nearest text is arXiv:2609.32179 (integer dimension n; support in a translate of an n-plane if the orthogonal energy is finite and a lower growth bound holds). New, as far as I can tell: the one-centre inequality with a dimension-free positive part, its use at typical centres, the comparison with ℝ^k for flat measures, and Theorem B without conditions. Known ingredients: positive definiteness of Riesz kernels and their second derivatives, covering lemmas; the touching argument, the tiny-mass lemma and the splitting are from [G].

*Scope.* Derived again: everything in R4, with [G, 5.2, 6.1, 6.3, Lemma 6.1] and [R2, 2.2(a), (c), 3, 4.1(3), (4.2)]. Not checked: constructor_R4b.md, constructor_R5.md; [H2], [H3], [R3] were read only for the conditions they use.

## Log
- 3:43 AM PT skeleton saved, md5 of the frozen text checked
- 3:43 AM PT frozen text R4 read completely once
- 3:49 AM PT derived (first pass, by hand): Lemma 2.1, field X, Lemma 2.2 (a)-(d), Lemma 3.1 (embedding, line Re z = s-1-del, argument of G_l, three cases), Lemma 3.2 (i)-(v), Lemma 4.1, Proposition 4.2, Section 5, Section 6 (6.1-6.6): no error found so far; points to look at again: corner scales in U(y,R), range of eps in Theorem A, Section 7
- 3:49 AM PT [G] compared with the version audited before: only the start of the induction in Lemma 6.1 was corrected; n055_G_audit_version.md does not exist, constructor_G.md (md5 cf3dab0a...) used. R3 read for the conditions used after the thinness
- 3:51 AM PT flat_positivity.py: Lemma 3.1 in dimension k+1: minimum of (del cos phi + xi sin phi)/del = 1.000 (needed 1/2), max phi = 2.02 (claimed <= 2.36), 22 values of s incl. integers, up to s = 40.5; in R^d itself, s about d/2, the inequality fails from d = 22 on (strongly for d >= 30)
- 3:53 AM PT form_gamma.py: both spectral formulas of Lemma 3.1 (factor del - i xi, line Re z = s-1-del) agree with direct quadrature, 15 cases, ratio 1.00000; Sections 1 to 3 written
- 3:53 AM PT Section 4.1 to 4.3 written
- 3:54 AM PT Section 4.4 to 4.6 written
- 3:58 AM PT positive_measures.py, positive_measures_check.py: in R^d the one-centre form (gam = s-1-0.02) is NEGATIVE on positive measures (rings around an axis at radii exp(jL), critical masses) from d = 36 on, s about d/2 to 0.65 d; positive in this family for d <= 34. Two independent computations (pair kernels, multipliers) agree to 6 digits. My first version cut the slowly decaying energy sum at t = 14 (same sign, wrong ratio); corrected. Not a counterexample to Theorems A, B: the centre is one exceptional point
- 3:58 AM PT Sections 5 and 6 written
- 4:00 AM PT Sections 7 and 8 written; exponents after the thinness checked with a linear program against g_1, (2s-1)/3, 2(s-1)/3; one web search
- 4:01 AM PT endpoint.py: at the end point gam = s-1 (field of [R2, Theorem Q]) the form is negative on positive measures in the same family from d = 34 on (relative to the self term: -0.014 for d = 34, -0.13 for d = 36, -0.48 for d = 40; with only 10 rings -0.22 for d = 40); verdict words adapted to the brief (VALID WITH FIXES), remark on Borel sets corrected
