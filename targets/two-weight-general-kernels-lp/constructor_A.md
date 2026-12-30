Curated by Paata Ivanisvili

# N017 on the line, 1 < p < infinity: quadratic tests on intervals characterize the two-weight inequality for all non-degenerate Calderón-Zygmund kernels

Constructor A. Started Tuesday 29 December 2026, 10:32 PM PT. Complete and re-read by the author before MAIN_READY.txt was written.

## 0. Setting and claims

σ, w are locally finite positive Borel measures on ℝ; common point masses are allowed. *Interval* = bounded interval of positive length (open, closed or half-open), |I| its length, c_I its centre. 1/p+1/p′ = 1.

**Kernels.** 𝒦(C₀): all k: {x ≠ y} → ℂ with continuous derivatives in x and in y up to order 2 and |D_x^jk|+|D_y^jk| ≤ C₀|x−y|^{−1−j}, j = 0,1,2; k(x,x) := 0. (Vector-valued kernels: componentwise.) No cancellation is assumed. If k ∈ 𝒦(C₀) is bounded and vanishes for |x−y| ≥ b (some b < ∞), put
  T(fσ)(x) = ∫k(x,y)f(y)dσ(y), T*(gw)(y) = ∫k̄(x,y)g(x)dw(x).
For general k let k_{a,b}(x,y) = χ(|x−y|/a)χ(b/|x−y|)k(x,y), 0 < a < b, with a fixed nondecreasing χ ∈ C^∞, χ = 0 on [0,1], χ = 1 on [2,∞); k_{a,b} ∈ 𝒦(CC₀), and T_{a,b} is its operator.

**Quadratic tests.** 𝒯_p(T) is the least constant such that for all finite families of intervals I_i and numbers a_i
  ‖(Σ_i|a_i|²1_{I_i}|T(1_{I_i}σ)|²)^{1/2}‖_{L^p(w)} ≤ 𝒯_p‖(Σ_i|a_i|²1_{I_i})^{1/2}‖_{L^p(σ)};
𝒯*_{p′}(T) is the same with (T*,w,σ,p′) in place of (T,σ,w,p). For p = 2 these are the usual tests, one interval at a time.

**Quadratic A_p.** 𝒜_p is the least constant such that for all finite families of intervals I_i and functions f_i ≥ 0
  ‖(Σ_i1_{I_i}(∫_{ℝ∖I_i}f_i(y)dσ(y)/(|I_i|+|y−c_{I_i}|))²)^{1/2}‖_{L^p(w)} ≤ 𝒜_p‖(Σ_if_i²)^{1/2}‖_{L^p(σ)};
𝒜*_{p′} is the same with (w,σ,p′) in place of (σ,w,p).

> **Theorem 1.** Let 1 < p < ∞, and let k ∈ 𝒦(C₀) be bounded with bounded range. Then
>   ‖T‖_{L^p(σ)→L^p(w)} ≤ C(𝒜_p+𝒜*_{p′}+𝒯_p(T)+𝒯*_{p′}(T)), C = C(p,C₀).

> **Theorem 2.** Let 1 < p < ∞ and let k ∈ 𝒦(C₀) (values in ℝ^m or ℂ) be *non-degenerate*: |k(x,y)| ≥ c₀|x−y|^{−1} for x ≠ y. Then for all σ, w
>   sup_{a,b}‖T_{a,b}‖_{L^p(σ)→L^p(w)} ≈ sup_{a,b}(𝒯_p(T_{a,b})+𝒯*_{p′}(T_{a,b})),
> with constants that depend only on p, m, C₀, c₀. So the quadratic tests on intervals alone characterize boundedness; for p = 2 one interval at a time.

*Necessity in Theorem 2:* a linear operator T bounded from L^p(σ) to L^p(w) satisfies ‖(Σ|Tf_i|²)^{1/2}‖_p ≤ C‖T‖‖(Σ|f_i|²)^{1/2}‖_p (Marcinkiewicz-Zygmund; use independent Gaussian variables); take f_i = a_i1_{I_i}. Here C = C(p,m).

*Known.* The case of the Hilbert transform is a conjecture of Hytönen and Vuorinen; it is proved in the unrefereed preprint of Li, Sawyer, Shen and Wick (22 December 2026), for vector Riesz transforms in ℝⁿ. That paper is NOT used as a black box; two of its ideas are used (factorization with one weight on each side, change of the measure together with suppressed kernels), with proofs. For p = 2, general real kernels on the line with tests on intervals, the one-tailed A₂ conditions being assumed, are Corollary 5.5 of the same preprint (this is Proposition 0 below, proved here in another way). For doubling measures, all n, all 1 < p < ∞ and smooth Stein elliptic kernels a quadratic theorem (outputs on tripled cubes) is due to Sawyer and Wick (arXiv:2211.01920). *Not claimed:* n ≥ 2 for p ≠ 2; any criterion for degenerate kernels beyond Theorem 1.

## 1. The case p = 2

𝒜_h = 𝒜_h(σ,w): 𝒜_h² = sup_Iw(I)∫_{ℝ∖I}dσ(y)/(|I|+|y−c_I|)²+sup_Iσ(I)∫_{ℝ∖I}dw(x)/(|I|+|x−c_I|)². (By duality 𝒜_h ≈ 𝒜₂+𝒜₂*.)
𝒯(T) = 𝒯_2(T), 𝒯*(T) = 𝒯*_2(T).

> **Proposition 0.** For k ∈ 𝒦(C₀) bounded with bounded range and all σ, w: ‖T‖_{L²(σ)→L²(w)} ≤ C(𝒜_h+𝒯(T)+𝒯*(T)), C = C(C₀).

*Proof.* We need two facts.

(1.1) (w×σ){(x,y) ∈ I×I : x ≠ y} ≤ C𝒜_h²|I|² for every interval I. (Sort the pairs by the smallest dyadic subinterval of I that contains both points; `two-weight-general-kernels/constructor_S.md`, Section 7.)

(1.2) *Hardy.* For z ∈ ℝ the operator H_zf(x) = ∫_{y≠x}max(|x−z|,|y−z|)^{−1}f(y)dσ(y) has norm ≤ C𝒜_h from L²(σ) to L²(w). *Proof.* If we apply the definition of 𝒜_h to intervals centred at z whose lengths tend to 0, we get w({z})∫_{y≠z}|y−z|^{−2}dσ ≤ 𝒜_h² and σ({z})∫_{x≠z}|x−z|^{−2}dw ≤ 𝒜_h². This bounds the parts x = z and y = z. Let A_i = {2^i ≤ |·−z| < 2^{i+1}}. For x, y in the same A_i the square of the Hilbert-Schmidt norm is ≤ C𝒜_h² by (1.1). The remaining parts are dominated by |x−z|^{−1}∫_{0<|y−z|<|x−z|}|f|dσ and ∫_{|y−z|>|x−z|>0}|y−z|^{−1}|f|dσ. By Hardy's inequality with two measures (Muckenhoupt, Studia Math. 44 (1972)) their norms are ≤ C𝒜_h, because
  σ{|y−z| < ϱ}∫_{|x−z|≥ϱ}|x−z|^{−2}dw+w{|x−z| ≤ ϱ}∫_{|y−z|>ϱ}|y−z|^{−2}dσ ≤ C𝒜_h² for all ϱ > 0. ∎

(1.3) *From indicators to affine functions* (Theorem (uncond)(ii) of the sheet N017; proof for completeness). For every interval I and every affine q ≢ 0: ‖T(1_Iqσ)‖_{L²(w)} ≤ C(𝒜_h+𝒯)‖1_Iq‖_{L²(σ)}. *Proof.* Let Z consist of the two end points of I and of the point z₀ ∈ ℝ nearest to the zero of q in ℂ (no z₀ if q is constant), s(x) = dist(x,Z), θ = 1/100. If |x−y| ≥ θs(x) and z ∈ Z is nearest to x, then |x−z| ≤ |x−y|/θ and |y−z| ≤ (1+1/θ)|x−y|; so this part of the kernel is at most CΣ_{z∈Z}max(|x−z|,|y−z|)^{−1}, and (1.2) applies. The part |x−y| < θs(x), y ∈ I, is empty for x ∉ I. Cut {x ∈ I : 2^l ≤ s(x) < 2^{l+1}} by the dyadic intervals G of length θ2^l (for convenience take θ a power of 2 near 1/100), and let J be the concentric interval of length 5|G|. Then J ⊂ I, J contains all y with |x−y| < θs(x), x ∈ G, the values of |q| on J differ at most by a factor 2, and |q(y)−q(x)| ≤ C|q(x)||x−y|2^{−l}. So for x ∈ G this part is q(x)T(1_Jσ)(x) up to an error ≤ C|q(x)|2^{−l}σ(J∖{x}). In L²(w|_G) the first term is ≤ C𝒯‖1_Jq‖_{L²(σ)}, the error is ≤ C sup_J|q|2^{−l}(σ(J)(w×σ){x ≠ y ∈ J})^{1/2} ≤ C𝒜_h‖1_Jq‖_{L²(σ)} by (1.1). The intervals J have bounded overlap. ∎

By Theorem 3 of `two-weight-general-kernels/constructor_S2.md` (n = 1), ‖T‖ ≤ C(𝒜_h+𝓑+𝓑*) with the tests 𝓑, 𝓑* on 1_Iq, q affine. By (1.3) and its dual 𝓑+𝓑* ≤ C(𝒜_h+𝒯+𝒯*). ∎

**Remark.** Degenerate kernels are allowed in Proposition 0. This is essential below: it is applied to suppressed kernels.

## 2. Suppressed kernels

Lip₁ is the set of the functions φ: ℝ → [0,∞) with |φ(x)−φ(y)| ≤ |x−y|. Fix an even ζ ∈ C_c^∞(−1,1), ζ ≥ 0, ∫ζ = 1, and ξ ∈ C^∞(ℝ), 0 ≤ ξ ≤ 1, ξ = 1 on (−∞,65], ξ = 0 on [255,∞). For φ ∈ Lip₁, x ≠ y, r = |x−y| put
  φ_r(x) = ∫φ(x−ru)ζ(u)du, W_φ(x,y) = ξ(φ_r(x)/r)ξ(φ_r(y)/r), k_φ = kW_φ, k_φ(x,x) = 0.
(Device of Nazarov, Treil and Volberg; this form is taken from Li, Sawyer, Shen and Wick.)

(2.1) W_φ(x,y) = 0 if max(φ(x),φ(y)) ≥ 256r, and W_φ(x,y) = 1 if max(φ(x),φ(y)) ≤ 64r; because |φ_r−φ| ≤ r.

(2.2) If k ∈ 𝒦(C₀), then k_φ ∈ 𝒦(C) with C = C(C₀), and |k_φ| ≤ |k|. *Proof.* We show |D_x^jW_φ|+|D_y^jW_φ| ≤ Cr^{−j}, j = 1,2. As a function of (x,r), φ_r(x) = ∫φ(v)r^{−1}ζ((x−v)/r)dv, and the derivatives of order i ≥ 1 of r^{−1}ζ((x−v)/r) have integral 0 in v, vanish for |x−v| > r and have L¹(dv)-norm ≤ Cr^{−i}. So |D^i_{x,r}φ_r(x)| = |∫(φ(v)−φ(x))D^i[…]dv| ≤ Cr^{1−i}. Where a derivative of ξ at φ_r(x)/r does not vanish, φ_r(x) ≤ 255r; there |D^i_{x,r}(φ_r(x)/r)| ≤ Cr^{−i}. Use the chain rule with r = ±(x−y). ∎

(2.3) *Comparison.* Let φ, ρ ∈ Lip₁, φ₁ = max(φ,ρ), x ≠ y, r = |x−y|, ρ(x) ≤ r, ρ(y) ≤ r. Then W_{φ₁}(x,y) = W_φ(x,y). *Proof.* If max(φ(x),φ(y)) ≤ 64r, the same holds for φ₁, and both sides are 1. Otherwise φ > 63r at x and at y; for every v with |v−x| ≤ r or |v−y| ≤ r we get φ(v) > 62r and ρ(v) ≤ 2r. So φ₁ = φ at all these v, and φ_{1,r} = φ_r at x and y. ∎

In Sections 3 and 4, α and β are finite positive Borel measures on ℝ with bounded support, k ∈ 𝒦(C₀) is bounded with bounded range, T_φ is the operator with the kernel k_φ, T = T_0. For a function g > 0 with ∫_Ig²dα < ∞ let
  𝐓_g(φ;α,β) = sup_I‖1_IT_φ(g1_Iα)‖_{L²(β)}/‖g1_I‖_{L²(α)}, 𝐓*_g(φ;β,α) = sup_I‖1_IT_φ*(g1_Iβ)‖_{L²(α)}/‖g1_I‖_{L²(β)}
(intervals with nonzero denominator; in the second constant g is a function on the side of β).

## 3. Tests for suppressed kernels

**Lemma 1.** 𝐓_g(φ;α,β) ≤ C(𝐓_g(0;α,β)+𝒜_h(α,β)) for all φ ∈ Lip₁, and the same holds for 𝐓*.

*Proof.* Let Q be an interval and 𝒥 the set of the maximal dyadic intervals J with 2^{12}|J| ≤ inf_Jφ. They are disjoint, their union is {φ > 0}, and by maximality 2^{12}|J| ≤ φ ≤ 2^{14}|J| on J. If φ(x) = 0, then φ(y) ≤ |x−y| for all y, so T_φ(g1_Qα)(x) = T(g1_Qα)(x) by (2.1). Let x ∈ J∩Q, J ∈ 𝒥. For y ∈ 3J we have |x−y| ≤ 2|J| ≤ φ(x)/256, so k_φ(x,y) = 0. Hence
  T_φ(g1_Qα)(x) = T(g1_Qα)(x)−T(g1_{Q∩3J}α)(x)+∫_{Q∖3J}(k_φ−k)(x,y)g(y)dα(y).
If k_φ(x,y) ≠ k(x,y), y ∉ 3J, then max(φ(x),φ(y)) > 64r, so φ(x) ≥ 63r and |J| ≤ r ≤ 2^9|J|. So the last integral is at most C|J|^{−1}∫_{Q∩(J*∖3J)}g dα, where J* is the concentric interval of length 2^{11}|J|. By (1.1) its norm in L²(β|_J) is at most C|J|^{−1}(β(J)α(J*∖3J))^{1/2}‖g1_{Q∩J*}‖_{L²(α)} ≤ C𝒜_h‖g1_{Q∩J*}‖_{L²(α)}. On J* the function φ is comparable with |J|, so the intervals J* have bounded overlap. Q∩3J is an interval that contains J∩Q. Therefore
  ‖1_QT_φ(g1_Qα)‖ ≤ 𝐓_g(0)‖g1_Q‖+(Σ_J𝐓_g(0)²‖g1_{Q∩3J}‖²)^{1/2}+C𝒜_h(Σ_J‖g1_{Q∩J*}‖²)^{1/2} ≤ C(𝐓_g(0)+𝒜_h)‖g1_Q‖. ∎

## 4. Change of the measure

**Regularity.** (R) for a pair (α,g), g > 0 α-a.e., with constants δ ∈ (0,1], C_g ≥ 1: for every interval I with α(I) > 0 the average m_I = α(I)^{−1}∫_Ig dα is finite and
  ∫_Ig^{2+δ}dα ≤ C_gm_I^{2+δ}α(I), α{x ∈ I : g(x) < tm_I} ≤ C_gt^δα(I) for 0 < t < 1.
(R) is inherited by (1_Jα,g) for every interval J. The pair (α,1) satisfies (R).

For ψ ∈ Lip₁ let 𝐍_ψ(α,β), 𝐓_{g,ψ}(α,β), 𝐓*_{f,ψ}(β,α) be the suprema over all φ ∈ Lip₁, φ ≥ ψ, of ‖T_φ‖_{L²(α)→L²(β)}, 𝐓_g(φ;α,β), 𝐓*_f(φ;β,α). As k is bounded, 𝐍_ψ < ∞.

**Lemma 2.** *Let 𝔹 be a set of pairs (β,f) with (β,f) ∈ 𝔹 ⟹ (1_Jβ,f) ∈ 𝔹 for all intervals J. Suppose that*
  𝐍_ψ(α,β) ≤ C_*(𝒜_h(α,β)+𝐓_{1,ψ}(α,β)+𝐓*_{f,ψ}(β,α)) *for all α, all (β,f) ∈ 𝔹 and all ψ ∈ Lip₁.*  (4.1)
*Then for all (α,g) with (R), all (β,f) ∈ 𝔹 and all ψ*
  𝐍_ψ(α,β) ≤ C(𝒜_h(α,β)+𝐓_{g,ψ}(α,β)+𝐓*_{f,ψ}(β,α)), C = C(C_*,C_g,δ,C₀).  (4.2)

*Proof.* Let F be the sum on the right of (4.2), 𝐍 = 𝐍_ψ(α,β). We show that for every ε > 0
  𝐓_{1,ψ}(α,β) ≤ C_εF+ε𝐍.  (4.3)
Then (4.1) with ε = 1/(2C_*) and 𝐍 < ∞ give (4.2). Fix φ ≥ ψ and an interval Q with α(Q) > 0, and put X = g/m_Q. Let κ ≥ 1, M ≥ κ, 0 < t < 1; they are chosen at the end.

*The set O.* Let O be the union of all intervals I ⊂ Q with α(I) > 0 and m_I > κm_Q. It is the union of countably many of them, and every finite union can be written with overlap at most 2. So α(O) ≤ 2(κm_Q)^{−1}∫_Qg dα = (2/κ)α(Q). Let J_1, J_2, … be the connected components of O (disjoint intervals), ρ(x) = dist(x,ℝ∖J_j) for x ∈ J_j, ρ = 0 off O. Then ρ ∈ Lip₁. Put φ₁ = max(φ,ρ).

*The new measures.* h = min(X,M), α₁ = h1_Qα ≤ Mα, β_Q = 1_Qβ. We apply (4.1) to α₁, (β_Q,f), ψ := φ₁. Clearly 𝒜_h(α₁,β_Q) ≤ M^{1/2}𝒜_h(α,β) and 𝐓*_{f,φ₁}(β_Q,α₁) ≤ M^{1/2}𝐓*_{f,ψ}(β,α) (replace I by I∩Q; if this is one point, the term is 0 because k(x,x) = 0). We claim that, if C_g(κ/M)^{1+δ} ≤ ½,
  𝐓_{1,φ₁}(α₁,β_Q) ≤ C(M^{1/2}F+κ^{(1+δ)/2}M^{−δ/2}𝐍).  (4.4)

*Proof of (4.4).* Let φ′ ∈ Lip₁, φ′ ≥ φ₁, and let A = I∩Q be an interval with α(A) > 0 (α₁ and β_Q live on Q; if I∩Q is a point, there is nothing to prove). We estimate ‖1_AT_{φ′}(1_Aα₁)‖_{L²(β)}. Let d = m_A/m_Q, the average of X on A.
*Case 1: d ≤ κ.* On Q we have h = X−e, e = (X−M)_+, and e ≤ M^{−1−δ}X^{2+δ}, e² ≤ M^{−δ}X^{2+δ}. By (R) ∫_AX^{2+δ}dα ≤ C_gd^{2+δ}α(A). Hence α₁(A) ≥ dα(A)(1−C_g(d/M)^{1+δ}) ≥ ½dα(A), and
  ‖X1_A‖²_{L²(α)} ≤ Cd²α(A) ≤ Cκα₁(A), ‖e1_A‖²_{L²(α)} ≤ CM^{−δ}d^{2+δ}α(A) ≤ CM^{−δ}κ^{1+δ}α₁(A).
Since T_{φ′}(1_Aα₁) = m_Q^{−1}T_{φ′}(g1_Aα)−T_{φ′}(e1_Aα), the norm is at most 𝐓_{g,ψ}‖X1_A‖+𝐍‖e1_A‖ ≤ C(κ^{1/2}F+κ^{(1+δ)/2}M^{−δ/2}𝐍)α₁(A)^{1/2}.
*Case 2: d > κ.* Then A is one of the intervals in the definition of O, A ⊂ J_j for some j, and φ′(x) ≥ ρ(x) ≥ dist(x,ℝ∖A) for x ∈ A. Let x, y ∈ A, r = |x−y| > 0, k_{φ′}(x,y) ≠ 0, and let z be the end point of A nearest to x. By (2.1) |x−z| ≤ φ′(x) < 256r, |y−z| < 257r. So |k_{φ′}(x,y)| ≤ C₀/r ≤ CΣ_zmax(|x−z|,|y−z|)^{−1}, the sum over the two end points of A. By (1.2) for (α₁,β_Q) the norm is at most C𝒜_h(α₁,β_Q)α₁(A)^{1/2} ≤ CM^{1/2}Fα₁(A)^{1/2}. This proves (4.4).

*Back to α.* From (4.1) and (4.4), 𝐍₁ := 𝐍_{φ₁}(α₁,β_Q) ≤ C(M^{1/2}F+κ^{(1+δ)/2}M^{−δ/2}𝐍), C = C(C_*,C_g,δ,C₀). Let x ∈ Q, y ∈ Q∖O, x ≠ y. Then ρ(y) = 0 and ρ(x) ≤ |x−y| (if x ∈ J_j, then y ∉ J_j), so k_φ(x,y) = k_{φ₁}(x,y) by (2.3). With E = {y ∈ Q∖O : X(y) ≥ t} and E′ = {y ∈ Q∖O : X(y) < t} we get on Q
  T_φ(1_Qα) = T_{φ₁}(h^{−1}1_Eα₁)+T_{φ₁}(1_{E′}α)+T_φ(1_{Q∩O}α).
On E, h ≥ t. So the norm in L²(β_Q) of the first term is at most 𝐍₁(∫_Eh^{−2}dα₁)^{1/2} = 𝐍₁(∫_Eh^{−1}dα)^{1/2} ≤ t^{−1/2}𝐍₁α(Q)^{1/2}; by (R) those of the other two are at most 𝐍(C_gt^δα(Q))^{1/2} and 𝐍((2/κ)α(Q))^{1/2}. Hence
  𝐓_{1,ψ}(α,β) ≤ t^{−1/2}𝐍₁+(C_g^{1/2}t^{δ/2}+(2/κ)^{1/2})𝐍.
Given ε, choose first κ and t so that the bracket is ≤ ε/2, then M so large that C_g(κ/M)^{1+δ} ≤ ½ and Ct^{−1/2}κ^{(1+δ)/2}M^{−δ/2} ≤ ε/2. This is (4.3). ∎

**Proposition 3.** *For all α, β, all k as above and all pairs (α,g), (β,f) with (R) (constants δ, C_g)*
  ‖T‖_{L²(α)→L²(β)} ≤ C(𝒜_h(α,β)+𝐓_g(0;α,β)+𝐓*_f(0;β,α)), C = C(C₀,δ,C_g).

*Proof.* By (2.2) all kernels k_φ lie in 𝒦(C) with C = C(C₀); so Proposition 0 for each T_φ, φ ≥ ψ, gives (4.1) for 𝔹 = {(β,1)}, all α, ψ, with C_* = C(C₀). By Lemma 2, (4.2) holds with f = 1 for all (α,g) with (R), all β and ψ. This is hypothesis (4.1) with the roles of the two sides exchanged (T* in place of T; 𝔹 = the set of all pairs (α,g) with (R) and constants δ, C_g, which is closed under restriction). A second application of Lemma 2 gives (4.2) for all (α,g) and (β,f) with (R). Take ψ = 0; then ‖T‖ ≤ 𝐍_0, and by Lemma 1 the tests for all φ ≥ 0 are bounded by those for φ = 0 and 𝒜_h. ∎

(T_φ* has the kernel k̄_φ(x,y) = (k̄)_φ(x,y), since W_φ is real and symmetric in x, y.)

## 5. Weights

In this section 2 < p < ∞, r = (p/2)′ = p/(p−2), δ ∈ (0,1] is fixed with 1+δ < r, and σ, w are finite with bounded support. ⟨f⟩_I^σ is the average over I.

**Lemma 4.** *Let b₀ ∈ L^r(σ), b₀ ≥ 0, ε₁ > 0. There is b ≥ b₀+ε₁ with ‖b‖_{L^r(σ)} ≤ C‖b₀+ε₁‖_{L^r(σ)} and, for every interval I with σ(I) > 0,*
  c₁λ_I ≤ b σ-a.e. on I, where λ_I = λ_I(b) = (⟨b^{1+δ}⟩_I^σ)^{1/(1+δ)}, c₁ = c₁(p,δ) ∈ (0,1].  (5.1)

*Proof.* The maximal function M_σf(x) = sup{⟨|f|⟩_I^σ : I ∋ x, σ(I) > 0} over intervals satisfies σ{M_σf > λ} ≤ 2λ^{−1}‖f‖_{L¹(σ)} (finite unions of intervals can be written with overlap ≤ 2), so it is bounded on L^{r/(1+δ)}(σ), with a norm B = B(p,δ). Put b^{1+δ} = Σ_{j≥0}(2B)^{−j}M_σ^j((b₀+ε₁)^{1+δ}). Then ‖b^{1+δ}‖_{r/(1+δ)} ≤ 2‖(b₀+ε₁)^{1+δ}‖_{r/(1+δ)} and M_σ(b^{1+δ}) ≤ 2Bb^{1+δ}. ∎

**Lemma 5.** *(a) Let u satisfy (5.1) with respect to σ, and μ = u^{−1}σ. Then (μ,u) satisfies (R) with constants δ, C(p,δ), and for intervals J ⊂ I*
  σ(I)² ≤ μ(I)∫_Iu dσ ≤ Cσ(I)², μ(J)σ(I) ≤ Cσ(J)μ(I).  (5.2)
*(b) Let v satisfy (5.1) with respect to w, and ν = vw. Then (ν,v^{−1}) satisfies (R), and with θ = δ/(1+δ)*
  w(I)² ≤ ν(I)∫_Iv^{−1}dw ≤ Cw(I)², ν(J) ≤ C(w(J)/w(I))^θν(I).  (5.3)

*Proof.* (a) ∫_Iu dσ ≤ λ_Iσ(I) and u ≥ c₁λ_I on I give σ(I)/λ_I ≤ μ(I) ≤ σ(I)/(c₁λ_I), and μ(J) ≤ σ(J)/(c₁λ_I); this is (5.2). The average of u with respect to μ is m_I = σ(I)/μ(I) ∈ [c₁λ_I,λ_I]. So ∫_Iu^{2+δ}dμ = ∫_Iu^{1+δ}dσ = λ_I^{1+δ}σ(I) ≤ λ_I^{2+δ}μ(I) ≤ Cm_I^{2+δ}μ(I), and u ≥ c₁λ_I ≥ c₁m_I on I, so the second set in (R) is empty for t < c₁.
(b) Now c₁λ_Iw(I) ≤ ν(I) ≤ λ_Iw(I), and the average of v^{−1} with respect to ν is m_I = w(I)/ν(I) ∈ [λ_I^{−1},c₁^{−1}λ_I^{−1}]. As v^{−1} ≤ c₁^{−1}λ_I^{−1} ≤ c₁^{−1}m_I on I, the first part of (R) is clear. If v^{−1} < tm_I, then v > c₁λ_I/t, and ∫_{I∩{v>c₁λ_I/t}}v dw ≤ (t/(c₁λ_I))^δλ_I^{1+δ}w(I) ≤ Ct^δν(I). Finally ν(J) ≤ (∫_Iv^{1+δ}dw)^{1/(1+δ)}w(J)^θ = λ_Iw(I)^{1−θ}w(J)^θ ≤ C(w(J)/w(I))^θν(I). ∎

**Lemma 6 (selection of the weight).** *Let K, c > 0. Let ℱ be a set of pairs (A,D), 0 ≤ A ∈ L^p(w), 0 ≤ D ∈ L^p(σ), and 𝒢 a set of pairs (A,D), 0 ≤ A ∈ L^{p′}(σ), 0 ≤ D ∈ L^{p′}(w), such that for all finite families and all λ_i ≥ 0*
  ‖(Σλ_iA_i²)^{1/2}‖_{L^p(w)} ≤ K‖(Σλ_iD_i²)^{1/2}‖_{L^p(σ)} (ℱ), ‖(Σλ_iA_i²)^{1/2}‖_{L^{p′}(σ)} ≤ K‖(Σλ_iD_i²)^{1/2}‖_{L^{p′}(w)} (𝒢).
*Let v > 0, ‖v‖_{L^r(w)} ≤ c. Then there is u₀ ≥ 0, ‖u₀‖_{L^r(σ)} ≤ 2, such that for every u ≥ u₀, u > 0,*
  ∫A²v dw ≤ cK²∫D²u dσ for (A,D) ∈ ℱ, ∫A²u^{−1}dσ ≤ cK²∫D²v^{−1}dw for (A,D) ∈ 𝒢.  (5.4)

*Proof.* Let B = {u ≥ 0 : ‖u‖_{L^r(σ)} ≤ 1}, a convex, weakly compact set. It is enough to find u₁ ∈ B for ℱ and u₂ ∈ B for 𝒢; then u₀ = u₁+u₂.
*ℱ.* For finitely many pairs and λ_i ≥ 0, Σλ_i∫A_i²v dw ≤ c‖Σλ_iA_i²‖_{L^{p/2}(w)} ≤ cK²‖Σλ_iD_i²‖_{L^{p/2}(σ)} = cK²max_{u∈B}Σλ_i∫D_i²u dσ. So no λ ≥ 0 separates the compact convex set {(∫A_i²v dw−cK²∫D_i²u dσ)_i : u ∈ B} from the cone {s : s_i ≤ 0}; hence they meet. The sets of the u ∈ B that satisfy one of the inequalities are weakly closed; by compactness there is one u₁ for all pairs.
*𝒢.* First, for 0 ≤ Φ ∈ L^{p′}(σ)
  min_{u∈B}∫Φ²u^{−1}dσ = ‖Φ‖²_{L^{p′}(σ)} (0/0 := 0).  (5.5)
Indeed (2−p′)/p′ = 1/r, and Hölder's inequality for Φ^{p′} = (Φ²u^{−1})^{p′/2}u^{p′/2} gives ‖Φ‖²_{p′} ≤ ∫Φ²u^{−1}dσ·‖u‖_r; equality holds for u = Φ^{2−p′}/‖Φ^{2−p′}‖_r. In the same way ‖Ψ‖²_{L^{p′}(w)} ≤ c∫Ψ²v^{−1}dw. Hence for finitely many pairs and λ_i ≥ 0
  min_{u∈B}Σλ_i∫A_i²u^{−1}dσ = ‖(Σλ_iA_i²)^{1/2}‖²_{p′} ≤ K²‖(Σλ_iD_i²)^{1/2}‖²_{L^{p′}(w)} ≤ cK²Σλ_i∫D_i²v^{−1}dw.  (5.6)
Let G_i(u) = ∫A_i²u^{−1}dσ−cK²∫D_i²v^{−1}dw (pairs with ∫D_i²v^{−1}dw = ∞ may be omitted). G_i is convex, with values in (−∞,∞], and weakly lower semicontinuous on B (Fatou, and convexity). Suppose that for some ε > 0 there is no u ∈ B with G_i(u) ≤ ε for all i. Let B′ = {u ∈ B : all G_i(u) < ∞}; by (5.6) with λ = (1,…,1) there is some u′ ∈ B′. The convex sets {s ∈ ℝ^N : s_i ≥ G_i(u) for all i, some u ∈ B′} and {s : s_i ≤ ε for all i} are disjoint, so there are λ_i ≥ 0, Σλ_i = 1, with Σλ_iG_i(u) ≥ ε for all u ∈ B′. Let u_λ be a minimizer in (5.6) and u = (1−η)u_λ+ηu′ ∈ B′, 0 < η < 1. Then Σλ_i∫A_i²u^{−1}dσ ≤ (1−η)^{−1}Σλ_i∫A_i²u_λ^{−1}dσ, so Σλ_iG_i(u) ≤ ((1−η)^{−1}−1)cK²Σλ_i∫D_i²v^{−1}dw → 0 as η → 0, a contradiction. So for every ε such a u exists; by weak compactness also for ε = 0, and then for all pairs in 𝒢 at once. ∎

## 6. The A₂ condition for the new measures

**Lemma 7.** *Let u, v satisfy (5.1) with respect to σ and w, and (5.4) for the pairs*
  (1_I∫_{ℝ∖I}f(y)dσ(y)/(|I|+|y−c_I|),f) ∈ ℱ and (1_I∫_{ℝ∖I}h(x)dw(x)/(|I|+|x−c_I|),h) ∈ 𝒢, I an interval, f ∈ L^p(σ), h ∈ L^{p′}(w), f, h ≥ 0.
*Let u ≥ ε₁ > 0. Then 𝒜_h(μ,ν)² ≤ 2cK² for μ = u^{−1}σ, ν = vw.*

*Proof.* The function f = u^{−1}1_{ℝ∖I}/(|I|+|·−c_I|) is bounded, so f ∈ L^p(σ), and (5.4) says ν(I)(∫_{ℝ∖I}dμ(y)/(|I|+|y−c_I|)²)² ≤ cK²∫_{ℝ∖I}dμ(y)/(|I|+|y−c_I|)². For the other half take h = v1_{ℝ∖I}/(|I|+|·−c_I|) ∈ L^r(w) ⊂ L^{p′}(w) (w is finite and p′ < r). ∎

## 7. Proof of Theorem 1

By duality (T* has the same type, and the four constants are exchanged) and Proposition 0 we may assume p > 2. If we replace σ, w by 1_{[−R,R]}σ, 1_{[−R,R]}w, the four constants do not increase (for an interval I, I∩[−R,R] is an interval, a point or empty, and k(x,x) = 0); by monotone convergence it is enough to prove the estimate with a constant that does not depend on R. So let σ, w be finite with bounded support. Let K = 𝒜_p+𝒜*_{p′}+𝒯_p(T)+𝒯*_{p′}(T) < ∞ and f ∈ L^p(σ), ‖f‖_p = 1. We have ‖T(fσ)‖²_{L^p(w)} = sup∫|T(fσ)|²v₀dw over v₀ ≥ 0, ‖v₀‖_{L^r(w)} ≤ 1. Fix v₀.
*Choice of v and u.* By Lemma 4 for (w,v₀) there is v ≥ v₀, v ≥ ε₁ > 0, with (5.1) with respect to w and ‖v‖_{L^r(w)} ≤ C. Let ℱ consist of the pairs (1_I|T(1_Iσ)|,1_I) and of those in Lemma 7, 𝒢 of the pairs (1_I|T*(1_Iw)|,1_I) and of those in Lemma 7. By the definition of the four constants the hypotheses of Lemma 6 hold with 2K in place of K (split a family into its two kinds). Let u₀ be the weight of Lemma 6, and u ≥ u₀ the weight of Lemma 4 for (σ,u₀); ‖u‖_{L^r(σ)} ≤ C for small ε₁. Put μ = u^{−1}σ, ν = vw; these are finite measures with bounded support.
*Tests.* By (5.4), for every interval I
  ‖1_IT(u1_Iμ)‖²_{L²(ν)} = ∫_I|T(1_Iσ)|²v dw ≤ CK²∫_Iu dσ = CK²‖u1_I‖²_{L²(μ)},
  ‖1_IT*(v^{−1}1_Iν)‖²_{L²(μ)} = ∫_I|T*(1_Iw)|²u^{−1}dσ ≤ CK²∫_Iv^{−1}dw = CK²‖v^{−1}1_I‖²_{L²(ν)}.
So 𝐓_u(0;μ,ν)+𝐓*_{v^{−1}}(0;ν,μ) ≤ CK. By Lemma 5, (μ,u) and (ν,v^{−1}) satisfy (R); by Lemma 7, 𝒜_h(μ,ν) ≤ CK.
*Conclusion.* Proposition 3 gives ‖T‖_{L²(μ)→L²(ν)} ≤ CK. As fσ = fuμ,
  ∫|T(fσ)|²v₀dw ≤ ∫|T(fuμ)|²dν ≤ CK²∫|f|²u²dμ = CK²∫|f|²u dσ ≤ CK²‖f‖²_{L^p(σ)}‖u‖_{L^r(σ)} ≤ CK². ∎

## 8. Proof of Theorem 2

Let K = sup_{a,b}(𝒯_p(T_{a,b})+𝒯*_{p′}(T_{a,b})) < ∞; by duality p ≥ 2. As in Section 7 we may assume that σ, w are finite with bounded support. Each component of k_{a,b} is bounded with bounded range and lies in 𝒦(CC₀), and its tests are ≤ K. *It remains to replace the condition 𝒜_p, 𝒜*_{p′} by the tests*, that is, to prove 𝒜_h(μ,ν) ≤ CK for suitable weights.

**8.1. Lower bound.** There is an integer Λ = Λ(C₀,c₀) ≥ 5 with 2Λ ≥ 4C₀/c₀ such that |x−c_I| ≥ Λ|I| implies |k(x,y)−k(x,c_I)| ≤ C₀Λ^{−1}|x−c_I|^{−1} ≤ ½c₀|x−c_I|^{−1} for y ∈ I, hence |∫_Ik(x,y)dσ(y)| ≥ ½c₀σ(I)/|x−c_I|. The same holds with x and y exchanged. For intervals I ⊂ I* let E(I,I*) = {x ∈ I* : |x−c_I| ≥ Λ|I|}.

**8.2. New pairs.** *The pairs (1_{E(I,I*)}(x)σ(I)/|x−c_I|,1_{I*}), I ⊂ I*, satisfy the hypothesis (ℱ) of Lemma 6 with the constant CK, and the pairs (1_{E(I,I*)}(y)w(I)/|y−c_I|,1_{I*}) the hypothesis (𝒢).* Given finitely many pairs (I_i,I_i*), take one a so small and one b so large that k_{a,b}(x,y) = k(x,y) for all i, y ∈ I_i, x ∈ E(I_i,I_i*). Write I* = L∪I∪R with L to the left and R to the right of I (L, R may be empty or points). For x ∈ R we have T_{a,b}(1_Iσ)(x) = T_{a,b}(1_{I∪R}σ)(x)−T_{a,b}(1_Rσ)(x), and for x ∈ L the same with L. So by 8.1 the first function of the pair is at most C times the sum of the four functions 1_S|T_{a,b}(1_Sσ)|, S = I∪R, R, L∪I, L, and 1_S ≤ 1_{I*}. Now use the quadratic tests for this one T_{a,b}. ∎

**8.3. Lemma 8.** *Let u, v satisfy (5.1) and, for all I ⊂ I*, (5.4) for the pairs in 8.2 with cK² =: K₁ on the right. Then 𝒜_h(μ,ν)² ≤ CK₁, μ = u^{−1}σ, ν = vw.* (For p = 2 take u = v = 1.)

*Proof.* By (5.4) and (5.2), (5.3), if σ(I*), w(I*) > 0,
  μ(I*)(σ(I)/σ(I*))²∫_{E(I,I*)}|x−c_I|^{−2}dν(x) ≤ CK₁, ν(I*)(w(I)/w(I*))²∫_{E(I,I*)}|y−c_I|^{−2}dμ(y) ≤ CK₁.  (8.1)
*Step 1: Π(I) := (μ×ν){(y,x) ∈ I×I : x ≠ y} ≤ CK₁|I|² for all I.* Let μ(I)ν(I) > 0. Cut I into m = 10Λ intervals I_1,…,I_m of equal length, in this order. Choose i₀ with μ(I_{i₀}) ≥ μ(I)/m and j₀ with ν(I_{j₀}) ≥ ν(I)/m. By (5.2) and (5.3) σ(I_{i₀}) ≥ cσ(I) and w(I_{j₀}) ≥ cw(I), c = c(p,δ,m) > 0. If |j−i₀| ≥ Λ+1, then I_j ⊂ E(I_{i₀},I), and (8.1) gives μ(I)ν(I_j) ≤ CK₁|I|². In the same way ν(I)μ(I_i) ≤ CK₁|I|² if |i−j₀| ≥ Λ+1. If |i₀−j₀| ≥ Λ+1, then μ(I)ν(I) ≤ mμ(I)ν(I_{j₀}) ≤ CK₁|I|², and we are done. Otherwise all pairs (y,x) ∈ I_i×I_j are controlled except those with |j−i₀| ≤ Λ and |i−j₀| ≤ Λ; then |i−i₀| ≤ 2Λ, so x and y lie in an interval I^{(1)} ⊂ I of length ≤ (4Λ+1)|I|/m ≤ |I|/2. So Π(I) ≤ CK₁|I|²+Π(I^{(1)}). Iterate; the lengths decrease geometrically, and Π(I^{(l)}) → 0, because ⋂I^{(l)} has at most one point. ∎ (Step 1)
*Step 2: ν(I)∫_{ℝ∖I}dμ(y)/(|I|+|y−c_I|)² ≤ CK₁.* Let ν(I) > 0; then w(I) > 0. Let I_i = {|x−c_I| < 2^i|I|}, i ≥ 0, R_i = I_{i+1}∖I_i, W_i = w(I_i). The part over I_0∖I is ≤ |I|^{−2}Π(I_0) ≤ CK₁. On R_i the denominator is ≥ 4^i|I|². Let s_0 = 0 and s_{n+1} = min{i > s_n : W_i > 2W_{s_n}} (∞ if there is no such i). Then W_{s_n} ≥ 2^nw(I), and by (5.3), for i ≥ s_n,
  ν(I) ≤ C2^{−nθ}ν(I_i).  (8.2)
Fix i₃ with 2^{i₃} ≥ 2Λ and consider the i with s_n ≤ i < s_{n+1}.
(a) If i < s_n+i₃ or i = s_{n+1}−1 (at most i₃+1 indices): I_{s_n} and R_i are disjoint subsets of I_{i+1}, so by Step 1 ν(I_{s_n})μ(R_i) ≤ CK₁4^i|I|², and by (8.2) ν(I)μ(R_i)4^{−i}|I|^{−2} ≤ C2^{−nθ}K₁.
(b) For the other i let I* = I_{i*} with i* = s_{n+1}−1, or any i* > i if s_{n+1} = ∞. Then R_i ⊂ E(I_{s_n},I*), and w(I*) ≤ 2W_{s_n}. The second inequality in (8.1) for I_{s_n} ⊂ I* gives ν(I*)Σ_iμ(R_i)4^{−i}|I|^{−2} ≤ CK₁, the sum over all i in (b) with i < i*; by (8.2) ν(I)Σ_i(…) ≤ C2^{−nθ}K₁. If s_{n+1} = ∞, let i* → ∞.
Sum over n. *The other half of 𝒜_h(μ,ν)²*, μ(I)∫_{ℝ∖I}dν(x)/(|I|+|x−c_I|)², is estimated in the same way with σ in place of w, the first inequality in (8.1), and (5.2) in place of (5.3) (there θ = 1). ∎

**8.4. End of the proof.** Let p > 2 and fix a, b and a component T of T_{a,b}. We repeat Section 7 for T with the pairs of 8.2 in place of those of Lemma 7. Lemma 6 gives u₀ with (5.4) for the tests of T and for the pairs of 8.2, with CK in place of K, and then u ≥ u₀; (5.4) holds for u too. Lemma 8 gives 𝒜_h(μ,ν) ≤ CK, and the rest of Section 7 is unchanged. So ‖T_{a,b}‖_{L^p(σ)→L^p(w)} ≤ CK, C = C(p,m,C₀,c₀). For p = 2, Lemma 8 with u = v = 1 gives 𝒜_h(σ,w) ≤ CK, and Proposition 0 gives the claim. Necessity was shown in Section 0. ∎

## 9. The dyadic model: why the proof for p = 2 cannot be copied

The proof for p = 2 in ℝⁿ (`two-weight-general-kernels/constructor_S.md`) uses the L²(σ)-orthogonal projections on 1_Q·(polynomials) and an embedding for the vectors y_P, which is tested only on 1_Sq. For p ≠ 2 this fails, even if the tests are quadratic:

**Proposition 9.** *Let 1 < p < ∞, N ≥ 1, p′−1 ∉ {0,1,…,N}, σ_M = Σ_{m=0}^M2^{mp′}δ_{2^{−m}}, and ℓ(f) = ∫f(x)x dσ_M(x). Then ‖ℓ‖_{L^p(σ_M)→ℝ} = (M+1)^{1/p′}, but for all finite families of intervals S_i and polynomials q_i of degree ≤ N*
  (Σ_i|ℓ(1_{S_i}q_i)|²)^{1/2} ≤ C(N,p)(M+1)^{(1/2−1/p)_+}‖(Σ_i1_{S_i}|q_i|²)^{1/2}‖_{L^p(σ_M)}.

*Proof.* For a function f put F_m = 2^{m(p′−1)}f(2^{−m}). Then ‖f‖_{L^p(σ_M)} = ‖F‖_{ℓ^p} and ℓ(f) = Σ_mF_m; this gives the norm. If f = 1_Sq, then F_m = Σ_{l≤N}c_l2^{m(p′−1−l)} for m in an interval {a,…,b} of integers, and F_m = 0 otherwise. The polynomial P(τ) = Π_l(τ−2^{p′−1−l}) in the shift τ annihilates these sums, and P(1) ≠ 0. Write P(τ) = P(1)+(τ−1)R(τ) and G = R(τ)F; then F_m = −P(1)^{−1}(G_{m+1}−G_m) for a ≤ m < b−N. So |ΣF_m| ≤ C max_m|F_m| ≤ C‖F‖_{ℓ²}, and the left side is at most C‖(Σ_i|F^{(i)}|²)^{1/2}‖_{ℓ²}. Compare ℓ² with ℓ^p on M+1 points. ∎

The ratio of the two sides is ≥ cM^{min(1/2,1/p′)}. (Numerical check: `code_A/layers.py`, p = 4 and p = 4/3.) So tests on 1_Sq do not control a functional that is given by a polynomial of degree 1, and the L^p version of the embedding is false. This is a statement about the method; it is not a counterexample to a theorem for Calderón-Zygmund kernels in ℝⁿ, because no A_p condition enters.

## 10. Ledger, sources, meaning for N017, points to attack

| Claim | Status | Where | Rests on |
|---|---|---|---|
| Proposition 0 (n = 1, p = 2, all k ∈ 𝒦(C₀), tests on indicators) | proved, given Theorem 3 of `constructor_S2.md` (own text, under audit) | Section 1 | Parts I, II of the target two-weight-general-kernels |
| Proposition 3 (two-weight Tb theorem on ℝ, p = 2, test functions g, f with (R)) | proved | Sections 2-4 | Proposition 0 |
| Theorem 1 (all k ∈ 𝒦(C₀), 1 < p < ∞, n = 1) | proved | Sections 5-7 | Proposition 3 |
| Theorem 2 (non-degenerate kernels: quadratic tests on intervals alone) | proved | Section 8 | Theorem 1 |
| Proposition 9 (the L^p embedding with tests on 1_Sq is false in the dyadic model) | proved | Section 9 | – |
| n ≥ 2, p ≠ 2, arbitrary measures | OPEN, not claimed | – | – |

If an audit finds a gap in Parts I or II, Theorems 1 and 2 fall with them, unless Proposition 0 is saved for n = 1.

*Quoted without proof:* Hardy's inequality with two measures (Muckenhoupt 1972), the theorem of Marcinkiewicz and Zygmund on ℓ²-valued extensions, weak compactness, separation of convex sets.
*Ideas from the literature.* One weight on each side for ℓ²-valued inequalities: Maurey; Rubio de Francia. Suppressed kernels: Nazarov, Treil and Volberg. The combination of both with a change of the measure, for Riesz transforms: Li, Sawyer, Shen and Wick (preprint, 22 December 2026, unrefereed); all steps are proved here, in a simpler form that uses the order of the line (the components of O, Hardy's inequality at the end points). Quadratic tests: Hytönen and Vuorinen. *Known parts:* the Hilbert transform (all p), and Proposition 0 (p = 2, all kernels; Corollary 5.5 of the same preprint); the proofs here are independent of that preprint. *New as far as we can tell* (short search, 29 December 2026): the statement for p ≠ 2, all kernels of the class and all measures on the line (Theorem 1), and that for non-degenerate kernels and p ≠ 2 the quadratic tests alone suffice (Theorem 2). Given Corollary 5.5, Theorem 1 is within reach of the method of that preprint, which states its L^p theorem only for Riesz transforms.

*Meaning for the printed sentence* ("find a necessary and sufficient condition on the weights u and v such that a Calderón-Zygmund operator T: L^p(u) → L^p(v) is bounded"). On the line the question is answered for every 1 < p < ∞, every pair of weights or measures and every kernel for which a condition of A_p type is necessary at all scales. What a strict reader can still ask: (1) ℝⁿ with n ≥ 2 and p ≠ 2 for general kernels; (2) degenerate kernels (for example one Riesz transform in ℝⁿ, n ≥ 2), for which no criterion of the form "A_p and tests" exists by the sheet. So N017 remains PARTIAL on the literal question.

*Points to attack.* (1) Lemma 2: (4.1) is applied to α₁, β_Q, ψ = φ₁; C_* must not depend on them. (2) Lemma 2, case 2: only φ′ ≥ ρ and the end points of A are used. (3) Order of the constants: ε, then κ and t, then M. (4) Proposition 3: the second use of Lemma 2 changes the measure on the side of β and needs (4.2) with f = 1 for ALL β and ψ. (5) Lemma 6, 𝒢: the minimax with values +∞. (6) 8.2: one common pair (a,b) for a finite family. (7) Step 2 of Lemma 8: the indices i next to s_n and s_{n+1}. (8) Section 7: finiteness of ‖T‖_{L²(μ)→L²(ν)} (bounded kernel, finite measures).

## 11. Proposed text for the sheet N017 (LaTeX)

```latex
\begin{theorem}[the line, all $1<p<\infty$]\label{t:line}
Let $n=1$, $1<p<\infty$, and let $k\in\mathcal K(C_0)$ be non-degenerate. For all $\sigma,w$ \textup{(}common point masses allowed\textup{)} the operators $T_{a,b}$ are bounded from $L^p(\sigma)$ to $L^p(w)$ uniformly in $a,b$ if and only if, uniformly in $a,b$, for all finite families of intervals $I_i$ and numbers $c_i$
\[
\Bigl\|\Bigl(\sum_i|c_i|^2\mathbf 1_{I_i}|T_{a,b}\mathbf 1_{I_i}|^2\Bigr)^{1/2}\Bigr\|_{L^p(w)}\le C\,\Bigl\|\Bigl(\sum_i|c_i|^2\mathbf 1_{I_i}\Bigr)^{1/2}\Bigr\|_{L^p(\sigma)}
\]
and the same holds for $T'_{a,b}$ with $w,\sigma,p'$ in place of $\sigma,w,p$. The norm is comparable with the two constants. For $p=2$ it is enough to test one interval at a time.
\end{theorem}
\noindent For the Hilbert transform this was conjectured by Hyt\"onen and Vuorinen \cite{HV} and proved in the preprint \cite{LSSW2}; the proof here (this project, December 2026) does not use that preprint as a black box, but it uses two of its ideas; for $p=2$ and general kernels, with the one-tailed $A_2$ conditions assumed, see \cite[Corollary~5.5]{LSSW2}. For $n\ge2$ and $p\ne2$ the corresponding statement for general kernels is open; the proof for $p=2$, which tests on polynomials, does not extend, because the $L^2(\sigma)$-projections onto polynomials are not bounded in $L^p(\sigma)$.
```

## 12. Changes after the first announcement

Version 1 (md5 1e15b60184ce9750569636f58e472f91, announced 10:40 PM PT) is kept as `constructor_A_v1.md`. Tuesday 29 December 2026, 10:53 PM PT: only the credits changed (Section 0 "Known", Section 10, one sentence in Section 11). Version 1 claimed too much novelty: it was written before any literature search, and it did not say that the case p = 2 for general kernels on the line is Corollary 5.5 of the preprint of Li, Sawyer, Shen and Wick. No statement and no proof changed.
