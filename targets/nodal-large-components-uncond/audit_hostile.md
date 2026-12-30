Curated by Paata Ivanisvili

# Hostile audit of targets/nodal-large-components-uncond/constructor.md (N091)

Start: 29 December 2026, 23:18 PT. End: 23:28 PT.

**Verdicts.**
- **Theorem A: VALID WITH FIXES; the fixes are a credit and a sentence (issues 2, 3), no step of the proof changes.** It does not depend on the companion text. (In the version that I read first one technical repair was necessary, issue 1; the current version contains one.)
- **Theorem B and the Corollary: VALID WITH FIXES (issues 3, 4), conditional on Theorem 1 of `targets/nodal-variance-power/constructor.md`**, which I assumed and did not audit. No further gap.
- **Statement for the random plane wave** (mean number per unit area): VALID under the same condition.
- Fatal issues: none.

Object: `targets/nodal-large-components-uncond/constructor.md`. I read the version with md5 97196684fdfb95309e16c1497f1a5146 (23:06 PT) completely. During the audit it was replaced by the version with md5 9925eb8ba5515a7a6fe15646a12acab9. I compared the two: six places differ ((Q3), new Lemma 1.6, (K), (iii), (iv), 5.3(c)), all about non-degenerate zeros in the Kac–Rice formula. I checked all of them. The verdicts below are for the current version. Companion text: md5 7caa989fd27a456fd2cb10619e814c36 when I compared its Theorem 1; it was replaced, too (now 36e687e9b7b96684889c6b1d3a728729), but Theorem 1 and the definitions of four arms and of the Palm law are the same in both versions.

## Step 1. Sections 1–3 (own derivation)

| step | checked | result |
|---|---|---|
| 1.1, Palm laws under one measure μ | addition theorems; a_0, (a_1,b_1) are value and gradient at o; −det∇²(o) ∝ a_2²+b_2² | correct |
| Lemma 1.2 | groups of points, exponentials of different growth for ϑ=(cos z, sin z), z=s+it | correct |
| Lemma 1.3 | trapezoidal rule; Gram determinant changes by s^{10}; independence at s=0 (cos³) | correct |
| Lemma 1.4 | zero set of G is {q=0}∪{q'=0}∪{q=q'}; Łojasiewicz only on a compact set, the far part by the decay of J_0 | correct |
| Lemma 1.5 | pairs at distance s≤1: density C s^{-3}(s+h)²·h·min(h,s³); the integral is ≤ C h | correct |
| Prop. 2.1(a) | in the projective plane a two-sided simple closed curve bounds exactly one disc; exactly one of {g>0}, {g<0} has a non-contractible loop | correct |
| Prop. 2.1(b) | Bulinskaya for 4, 5, 6 conditions with 3, 3, 5 parameters; Lemma 1.3 (not only 1.2) gives the bounded density near the diagonal, uniformly for n≥n_0 | correct |
| Prop. 2.1(c) | detour along σ inside the simply connected ball B(p,ρ), ρ<πN/2, keeps the homotopy class; T jumps only at saddles with four arms | correct |
| Prop. 2.1(d) | constants recomputed: (π/2)(2πN²)(2π)^{-3/2}·2·(2/π)^{1/2}·¼ = N²/4, so π_4^{(n)}(ρ) ≥ (2−o(1))N^{-2} | correct |
| Lemma 3.1 | Laplace integrals; ∂_α²e^{iz}=(−iz−(ρ²−z²))e^{iz}; κ_k=1+k²/(2N)+O(k⁴n^{-2}); terms 1/N cancel for N=n+½; k>30R by the shift α+2i | correct |

Point (1) of the task: no crossing theorem is used. For even n the sign T(f) of the non-contractible loops is ± with probability ½ and independent for independent copies; along f_t=cos t·f+sin t·f' it must change with probability ½, and it changes only at saddles with four arms to every distance <πN/2. This is where the four arms come from.

## Step 2. Section 4, transfer to the plane wave (own derivation)

| step | checked | result |
|---|---|---|
| (T) | isotopy of the closed disc; the quadratic part at o is fixed up to a positive factor on every path that is used | correct |
| (K) | determinant e(q)det∇²; non-degenerate zeros by Lemma 1.6 of the current version; the first version needed issue 1 | correct |
| (D) | perturbation O(φ) of a determinant ≥ cδ^{b_0}, needs φ^{1/2} ≤ δ^{b_0}, arranged in 4.4 | correct |
| (i) | density r^{-5}; a_2, b_2, Hessian of size r, e(q) of size φr²: integrand φr, sum φd³ | correct |
| (ii) | trace at an event is s(e+Δe)=O(φ); small eigenvalue ⇒ two more conditions: φλ²·λ². The "Consequence" in 4.2 is stated only for conditioning values ≤ φ^{1/2}, here the value is ≤ 2λ; harmless, see issue 1 | correct with a remark |
| (iii) | mesh w/R²: w^{-2}·w³ and w^{-1}·w²; result φw ≈ n^{-4+Cc_1} | correct |
| h_z | reproducing kernel of the modes k≥3; σ² ~ r^6/1152; norm of the shift 1/σ(z) | correct |
| (iv) | shortest solution with the modes 2, 3: a_2=O(φd^{-3}r), a_3=O(φd^{-3}), b_2=O(φd^{-3}r) | correct |
| 4.4 | order e_1, e_2, e_3, e_4, C_6, c_1, n_0: every hidden exponent depends only on earlier choices; no circle | correct |
| 4.5 Case 1 | not both a tangency at R and one at R−1 | correct |
| 4.5 Case 2 | one critical point in B_1; σ = sign of v(1,0); σv>0 along (1,0)→(1,3)→(0,3); other events are near points with |q'−q_1| ≥ ρ_1 or lie in D_{d_2} | correct |
| 4.6 | the shift touches only k≥3, so the weight of μ is unchanged; density ≤ e off {ξ>1/η} | correct |

So π_4^{(n)}(R) ≤ n^{Cc_1}π_4(R−1)+n^{-2-c_1} with R=n^{c_1}, and with Proposition 2.1 (even n) a polynomial lower bound for the plane wave follows.

## Step 3. Section 4.7 (Theorem A) and Sections 5, 6 (Theorem B)

| step | checked | result |
|---|---|---|
| 4.7, plane | n^{-2} ≤ n^{Cc_1}π_4(n^{c_1}−1)+2n^{-2-c_1}; monotonicity between the values n^{c_1} | correct |
| 4.7, (4.3), all n | expected number of events and tangencies ≲ φ, so f° and F° agree up to probability n^{-1}; c_2C_2 ≤ 1/3 makes n^{-1} negligible | correct |
| (5.1) | aC' ≥ C_2+1; C'/2 ≥ C_2+1; (C_2+1)β_0 ≤ ¼ | correct |
| Lemma 5.1 | the two branches that bound S return to o inside 𝒥; the positive side of ℓ touches both positive sectors, so ℓ leaves D_{R_1} | correct |
| Lemma 5.2 | loss of the component only by a critical zero or by a tangency at 1, R_1−1, R_2; h R_2^{3/2}=R_2^{-1/2} | correct |
| Lemma 5.3 | shortest solution has length ≍ u=τ'/r³; r^4(1+u)^4·r^{-5}e^{-cu²}·r is bounded | correct |
| Lemma 5.4 | given f(o)=τ, ∇f(o)=0 the field is f°+τP_o; det = det H_0+(ν_nτ/2)² | correct |
| 5.5 | E𝒳_j² ≤ C (Lemma 1.5 with hR_2²=1), Cauchy–Schwarz: 𝔭 ≥ cπ_4(R_1)² | correct |
| 6, plane | the same with F°, J_0, ν=1; mean number in D_T ≥ πT²R^{-C_*} | correct |

*Point (2), use of the companion text.* Its Theorem 1 is used only for the plane wave and only as stated (same definition of "joined" and of the Palm law): in the second inequality of (5.1), through (4.3), in the value of C', and in Section 6. Theorem A does not use it. I did not audit it; Theorem B is conditional on it.
*Point (3), few giant components.* Not possible in this argument. The count is made in ≥ c(N/R_2)² disjoint discs of radius 2R_2; a component is counted only if it is contained in the disc, so different discs give different components, and one disc gives at least one with probability 𝔭. Several saddles on one component only enter through E𝒳_j² ≤ C.
*Point (4).* The sphere is compared with the plane only on discs of radius 2n^{c_1}; no antipodal pair lies in them. The antipodal symmetry is used, not neglected: Section 2 needs even n, and (4.3) carries the bound to odd n. My own computation (30 digits, n=40, 80, 160, k=0, 2, 3, 6, r≤8): n²·max|P̃^k−J_k| is 1.2, 2.0, 2.9–3.0, 4.8–5.0; with the radius n in place of n+½ the difference is only O(1/n).

## Issues (none is fatal)

**Issue 1 (SETTLED in the current version; was: to be fixed, technical).** *The current version does it better: Lemma 1.6 shows that a C² random map G: U → ℝ^k whose density is locally bounded has almost surely no degenerate zero. I checked the proof: near a zero t with G′(t)w=0 the set {|G| ≤ C_kMε²} contains a box of volume c_kε^{2k−1}, and its mean volume is ≤ Cε^{2k}; so the probability is ≤ Cε. The lemma needs only that (𝔾_s,∇𝔾_s)(q) is non-degenerate for q ≠ o, which is shown in (i) for |q| ≤ 1 and in (D) for |q| ≥ 1; a deterministic shift, as in (iv) and 5.3, does not matter. What follows is my own repair of the first version; it is not needed any more.* **4.1 (K), item (2): almost sure non-degeneracy of ∇²𝔾_s at the events.** The text conditions on the trace of ∇²𝔾_s(q) and says that the trace-free part then "has a bounded density by 4.2". But (D) says nothing about the trace, which for 0<s≤1 is one more random variable, and (D) needs |q| ≥ δ with φ^{1/2} ≤ δ^{b_0}, so it says nothing for very small |q|. (Q3) needs the non-degeneracy at all events with 0<|q|<R. Replace item (2) by:
> *(2)* Let v := (½(∂₁₁−∂₂₂)𝔾_s, ∂₁₂𝔾_s)(q) and T := trace ∇²𝔾_s(q); so −det∇²𝔾_s(q) = |v|²−T²/4. Given 𝔾_s(q) = 0, ∇𝔾_s(q) = 0, (v,T) is a centred Gaussian vector. Let r₀ > 0 be a small absolute constant. *|q| ≥ r₀:* by (D) with δ = r₀ the smallest standard deviation of v is ≥ c. *q = (r,0), 0 < r ≤ r₀:* v₁ depends only on the a_k, v₂ only on the b_k. The determinant of the functionals 𝔾_s, ∂₁𝔾_s, v₁ on the modes 2, 3, 4 is ≍ r⁶, that of ∂₂𝔾_s, v₂ on the modes 2, 3 is ≍ r² (leading terms r^k); so the conditional standard deviations are ≥ cr² for v₁ and ≥ cr for v₂. From the equation of f on X in polar coordinates, T = −𝔾_s+s[(1−ν_n)f°+(1/r−N^{−1}cot(r/N))∂_rf°+(r^{−2}−N^{−2}sin^{−2}(r/N))∂_ω²f°] at q; so given the event T has a standard deviation ≤ CR²N^{−2}, and ≤ CN^{−2}r³ for r ≤ r₀. Hence T = ⟨α,v⟩+T′ with |α| ≤ ½ and T′ independent of v. For fixed T′, |v|²−(⟨α,v⟩+T′)²/4 is a quadratic polynomial in v ∈ ℝ² with a positive definite leading part, so its law has a bounded density. Therefore the density of (𝔾_s,∇𝔾_s,det∇²𝔾_s)(q) near 0 is bounded, locally uniformly in (s,q), q ≠ o, and (Q2) applies (four conditions, three parameters). For the families in 4.3 (iv) the same argument holds with non-centred vectors, because Δh_z = −h_z.

**Issue 2 (cosmetic). 4.2, "Consequence".** It is stated for conditioning values of modulus ≤ φ^{1/2}, but (ii) uses it for values up to 2λ, which is much larger. Add at the end:
> For values of modulus ≤ 1 the conditional means are ≲ 1 and all moments are ≲ 1; this is used in (ii), where the hidden exponent depends only on e₁.

**Issue 3 (to be fixed, credit). Section 2.** The fact (2.1) and the probability ½ are, for percolation, due to Freedman. The text cites nobody for the idea. Add after (2.1):
> For percolation this observation, with the consequence that each colour contains the essential cycle with probability ½, is due to M. H. Freedman, *Percolation on the projective plane*, Math. Res. Lett. 4 (1997), 889–894. New here is its use along the path f_t to count saddles with four arms.

**Issue 4 (cosmetic). 0.3.** Say in the statement of Theorem B that it depends on Theorem 1 of the companion text, not only in the status line.
(Numerical check of the powers in issue 1, n=60, s=½, modes k≤12: given the event at (r,0), sd(v₁)/r² = 0.0074 and sd(v₂)/r = 0.088 for r = 0.4, 0.2, 0.1; sd(T)N²/r³ ≤ 0.0005.)

## Points that decide the validity (own derivation)

1. *Four arms for even n.* On 𝒫 every nodal curve of a function without critical zeros is two-sided, so it bounds one disc; outside the maximal discs g has one sign T(g), and only {T(g)g>0} has a non-contractible loop. T(−g)=−T(g) gives probability ½ for each sign. Along f_t, T can change only when a saddle passes the level 0. If two sectors of one sign are joined in B(p,ρ), a loop through the bridge can be led along the joining curve, inside a simply connected disc, so T does not change. Hence ½ ≤ E#{saddles on the path with four arms to ρ} = (N²/4)(1+o(1))π_4^{(n)}(ρ).
2. *Transfer although φ > n^{-2}.* f° ∈ A_R and F° ∉ A_{R−1} forces a critical point q_1 with |F°(q_1)| ≤ φ, probability about n^{-2+Cc_1}, which is too large to be discarded. After the shift by 3σφh_z with the sign σ of f° at this point, the path from f° avoids the value 0 there; any other obstacle is a second nearly critical point, probability ≲ φw ≈ n^{-4+Cc_1}. The shift costs only a factor e and touches no mode of the Palm weight. So π_4^{(n)}(R) ≤ n^{Cc_1}π_4(R−1)+n^{-2-c_1}.
3. *From saddles to components.* 𝒩 ≥ cn²hπ_4(R_1), 𝒩 ≤ C(N/R_2)²𝔭^{1/2} and hR_2²=1 give 𝔭 ≥ cπ_4(R_1)². Without the upper bound for four arms at R_2 ≤ R_1^{C'} there would be no control from above on the size of the component; this is the only place where the companion text is needed.

## What it means for the sheet

The sheet lists as open "an unconditional lower bound for the number of nodal components of diameter about n^{-α}, α<1, that tends to infinity". The corollary gives one for diameter ≥ n^{-α}, and Theorem B for the window [n^{-α}, n^{-1+C_*(1-α)}], for α close to 1. Still open: all α away from 1 (no explicit β_0); the count in [n^{-α}, 2n^{-α}] for a given α (only some dyadic scale of the window, possibly depending on n); the exponent 2α. The bounds are consistent with the upper bound n^{1+α-c(1-α)} of the sheet, since C_* ≥ 2. The label stays partial.

## Novelty and credit

One web search and the literature section of the sheet: no earlier unconditional lower bound for large nodal components and no polynomial lower bound for four arms at the level 0 of the random plane wave were found. The topological fact on the projective plane is Freedman's (issue 3). Counting the saddles where the topology changes along a path of Gaussian fields is a known method. The use of both to get four arms without a crossing theorem, and the repair of a single small critical value, seem to be new.

## Not checked

Theorem 1 of the companion text (assumed). The exact theorem numbers of the quoted books. Of the programs I ran only check_projective.py (agrees with the text; 83 changes of T, none without four arms).
