Curated by Paata Ivanisvili

# Supplement S — problem N013: one-sided averaged wave operators in rank three, for a singular Rajchman measure

This is a complete proof of "Theorem S" (first written in Section 7 of `paper/almost-intertwiners-singular/AUDIT_paper_2.md`). It uses only classical facts: Wiener's theorem on Fourier coefficients of measures without atoms, the inequalities of Chebyshev and Hoeffding, the weak law of large numbers, the Glivenko–Cantelli theorem. In particular it does not use Bessonov's theorem: the rank is computed directly (Section 7). Report of the hostile audit: `audit_hostile_S.md`.

## 0. Statement

𝕋 is the unit circle, μ a Borel probability measure on 𝕋, (Uf)(z) = zf(z) on L²(μ). For a bounded operator X on L²(μ) and N ≥ 1

A_N^+(X) = (1/N)Σ_{n=0}^{N−1} U^{−n}XU^n (future), A_N^−(X) = (1/N)Σ_{n=0}^{N−1} U^nXU^{−n} (past).

All limits of operators are in the weak operator topology. If the sums run over 1 ≤ n ≤ N, as in the problem sheet, the averages change by an operator of norm at most 2‖X‖/N, so the limits are the same. The scalar product is linear in the first variable. "The operator with the kernel k(ω,ω′)" maps f to ∫k(ω,·)f(ω)dP(ω): the first variable is the input variable.

**Theorem S.** There are a Borel probability measure μ on 𝕋 that is singular with respect to the Lebesgue measure and satisfies ∫zⁿdμ → 0 as |n| → ∞, and integers N_1 < N_2 < ⋯, such that for every integer r ≥ 3 there is a bounded operator X on L²(μ) with rank(XU−UX) = r and

A_N^+(X) → 0 (N → ∞), A_{N_j}^−(X) → −e^{−2}U^{−1}, A_{4N_j}^−(X) → 0 (j → ∞).

So the averaged wave operator of the future exists and is 0, and the averages of the past do not converge.

## 1. The limit functions

Let λ be the measure on ℝ with the density p(b) = (2/π)b²(1+b²)^{−2}, and let v(b) = ((b+i)/(b−i))², w(b) = 1/b. Then λ is a probability measure, |v| = 1, 0 ≤ p ≤ 1/(2π), ∫w²dλ = (2/π)∫(1+b²)^{−2}db = 1 and ∫w dλ = 0 (odd integrand). For a probability measure ν on ℝ∖{0} with ∫|w|dν < ∞ put

F_ν(x) = ∫ v̄(b)e^{ixb}dν(b), H_ν(x) = ∫ w(b)e^{−ixb}dν(b); F = F_λ, H = H_λ.

**Lemma 1.** F(x) = 0 for x ≥ 0; F(x) = (2/3)(x³+6x²+6x)e^x for x < 0; H(x) = −ixe^{−|x|}; ∫e^{itb}dλ(b) = (1−|t|)e^{−|t|}. Hence FH = 0 on [0,∞), F(−x)H(−x) = −(2i/3)(x⁴−6x³+6x²)e^{−2x} for x ≥ 0, and for ρ > 0

(1/ρ)∫_0^ρ F(−x)H(−x)dx = −(i/3)ρ²(4−ρ)e^{−2ρ}; this is −ie^{−2} for ρ = 1 and 0 for ρ = 4.

*Proof.* We have v̄(b)p(b) = (2/π)b²(b+i)^{−4}. For x ≥ 0 the function b²(b+i)^{−4}e^{ixb} is analytic in the closed upper half-plane and O(|b|^{−2}) there, so its integral over ℝ is 0. For x < 0 we close the contour in the lower half-plane; the pole at b = −i has order 4 and

F(x) = (2/π)(−2πi)(1/6)(b²e^{ixb})‴|_{b=−i} = (2/π)(−2πi)(1/6)·i(x³+6x²+6x)e^x = (2/3)(x³+6x²+6x)e^x.

From ∫(1+b²)^{−1}e^{itb}db = πe^{−|t|} and ∫(1+b²)^{−2}e^{itb}db = (π/2)(1+|t|)e^{−|t|} we get ∫e^{itb}dλ = 2e^{−|t|}−(1+|t|)e^{−|t|}, and by differentiation of the second formula ∫b(1+b²)^{−2}e^{−ixb}db = −(iπ/2)xe^{−|x|}, which is the formula for H. For the last assertion: (d/dρ)[½ρ³(4−ρ)e^{−2ρ}] = (ρ⁴−6ρ³+6ρ²)e^{−2ρ}. ∎

Since F(0) = 0, also ∫v dλ = 0.

## 2. The points

**Lemma 2.** There are numbers ε_n → 0 and, for all sufficiently large n, sets D^{(n)} ⊂ ℝ∖{0} with exactly n points, whose uniform probability measures ν = ν^{(n)} have the following properties.
1. n^{−1} ≤ |a| ≤ n² for a ∈ D^{(n)}, and |a−b| ≥ n^{−3} for different a, b ∈ D^{(n)}.
2. ∫w²dν ≤ 2, |∫w dν| ≤ n^{−1/3}, |∫v dν| ≤ n^{−1/3}.
3. |∫e^{ita}dν(a) − (1−t)e^{−t}| ≤ n^{−1/8} for all real t with 0 ≤ t ≤ exp(√n).
4. ν(I) ≤ λ(I)+ε_n for every interval I.
5. |F_ν(x)−F(x)|+|H_ν(x)−H(x)| ≤ ε_n for |x| ≤ 1/ε_n.

*Proof.* Let a_1,…,a_n be independent with the distribution λ and ν = (1/n)Σδ_{a_k}. We show: the probability of 1, of 2, of 3, and for every fixed ε > 0 the probability of 4 and 5 with ε instead of ε_n, tends to 1. Then for every k ∈ ℕ there is n_k such that for n ≥ n_k all five properties hold with ε = 1/k with positive probability; we may take n_1 < n_2 < ⋯ and put ε_n = 1/k for n_k ≤ n < n_{k+1}.

1: As p(b) ≤ (2/π)min(b²,b^{−2}), we have P(|a_k| < 1/n) = O(n^{−3}) and P(|a_k| > n²) = O(n^{−2}). As p ≤ 1/(2π), P(|a_k−a_l| < n^{−3}) ≤ n^{−3} for k ≠ l. There are n points and fewer than n² pairs, so the probability of the complement of 1 is O(1/n).

2: w² has the mean 1 with respect to λ, so the first bound follows from the weak law of large numbers (which needs only the first moment of w²; the second moment is infinite). The variables w(a_k) and v(a_k) have mean 0 and E|·|² = 1; by Chebyshev's inequality each of the other two bounds fails with probability at most n^{−1}n^{2/3} = n^{−1/3}.

3: Fix t. The real and the imaginary part of e^{ita_k} lie in [−1,1]. By Hoeffding's inequality each of the two empirical means deviates from its expectation by at least ¼n^{−1/8} with probability at most 2exp(−n·n^{−1/4}/32). So, for fixed t, the left-hand side of 3 is larger than ½n^{−1/8} with probability at most 4exp(−n^{3/4}/32). A net of step n^{−3} in [0,exp(√n)] has O(n³exp(√n)) points, and n³exp(√n−n^{3/4}/32) → 0. So with probability tending to 1 the bound ½n^{−1/8} holds on the whole net. If 1 holds, then between neighbouring points of the net the first function changes by at most n^{−3}max|a_k| ≤ n^{−1}, and the second one by at most 2n^{−3}, because |((1−t)e^{−t})′| = |t−2|e^{−t} ≤ 2 for t ≥ 0. So 3 holds for large n.

4: This is the Glivenko–Cantelli theorem.

5: Since |w(b)b| = 1, |H_ν(x)−H_ν(x′)| ≤ |x−x′|, and |F_ν(x)−F_ν(x′)| ≤ ∫min(2,|x−x′||b|)dν(b); the same bounds hold for H and F with λ in place of ν. The function m_h(b) = min(2,h|b|) is bounded and ∫m_h dλ → 0 as h → 0. So for a small h, with probability tending to 1, all four differences are at most ε/8 for |x−x′| ≤ h, and it remains to apply the weak law of large numbers at finitely many points x. ∎

## 3. The matrices

Let D = D^{(n)}, ν = ν^{(n)} be as in Lemma 2. For a, b ∈ D put B(a) = a·v̄(a), G(a) = 1/a,

κ(a,b) = B(a)(G(b)−G(a)) = (a−b)v̄(a)/b; M(a,b) = κ(a,b)/(a−b) = v̄(a)w(b) for a ≠ b, M(a,a) = 0.

M is also the operator (Mf)(b) = ∫M(a,b)f(a)dν(a) on L²(ν). Its *profile* is e(x) = ∬M(a,b)e^{ix(a−b)}dν(a)dν(b).

**Lemma 3.** For all sufficiently large n:
- (i) ‖M‖ ≤ 3 and |H_ν| ≤ 2;
- (ii) ‖M1‖+‖M^*1‖ ≤ 6n^{−1/3}, hence |e(0)| ≤ 6n^{−1/3};
- (iii) |e(x)−F_ν(x)H_ν(x)| ≤ 2/n for all x ∈ ℝ.
- (iv) Let σ_n be the supremum of (1/N)Σ_{k=0}^{N−1}|F_ν(kℓ)|² over all N ≥ 1 and all ℓ with 0 < ℓ·max_D|a| ≤ 1/2. Then σ_n → 0 as n → ∞.

*Proof.* The kernel v̄(a)w(b) has the value v̄(a)w(a) on the diagonal, and a point has ν-measure 1/n. Hence M = (·,v)w − n^{−1}T, where Tf = v̄wf.

(i) ‖M‖ ≤ ‖v‖‖w‖+n^{−1}max_D|w| ≤ √2+1, because |a| ≥ 1/n on D. Also |H_ν| ≤ ‖w‖ ≤ √2.

(ii) M1 = (∫v̄dν)w − n^{−1}v̄w and M^*1 = (∫w dν)v − n^{−1}vw. So the sum of the norms is at most (√2+1)n^{−1/3}+2√2n^{−1}. Moreover e(0) = (M1,1).

(iii) With φ_x(a) = e^{ixa} we have e(x) = (Mφ_x,φ_x) = (φ_x,v)(w,φ_x) − n^{−1}∫v̄w dν = F_ν(x)H_ν(x) − n^{−1}∫v̄w dν.

(iv) Let Q ≥ 1. If Nℓ ≤ Q, the mean is at most sup_{[0,Q]}|F_ν|². Let Nℓ > Q. For a, b ∈ D we have ℓ|a−b| ≤ 1, and |Σ_{k<N}e^{iky}| ≤ 2/|e^{iy}−1| ≤ π/|y| for 0 < |y| ≤ π. Hence

(1/N)Σ_{k<N}|F_ν(kℓ)|² = ∬v̄(a)v(b)(1/N)Σ_{k<N}e^{ikℓ(a−b)}dν(a)dν(b) ≤ ∬min(1, π/(Nℓ|a−b|))dν(a)dν(b).

The pairs with |a−b| ≤ Q^{−1/2} contribute at most the largest ν-measure of an interval of length 2Q^{−1/2}, which is at most Q^{−1/2}+ε_n by property 4 and p ≤ 1/(2π); the other pairs contribute at most πQ^{−1/2}. So in both cases the mean is at most sup_{[0,Q]}|F_ν|²+ε_n+(π+1)Q^{−1/2}. By property 5 and since F = 0 on [0,∞), the first term tends to 0 as n → ∞, for fixed Q. Let first n → ∞, then Q → ∞. ∎

## 4. The scales, the measure and the functions

Let n_0 be a large integer, n_j = 100^jn_0, D_j = D^{(n_j)}, and let ν_j, B_j, G_j, κ_j, M_j, e_j be the objects of Section 3 for n = n_j. Put

L_j = n_j³; w_1 = 1, w_j = 1/(n_1n_2⋯n_{j−1}) (j ≥ 2); N_0 = ℓ_0 = 1,
N_j = 1600·4^j·L_j⁴·N_{j−1}²/w_j, ℓ_j = 1/N_j, η_j = (ℓ_j/w_j)^{1/2} (j ≥ 1).

(No confusion between the numbers w_j and the function w = 1/b will arise.) The N_j are integers, N_1 < N_2 < ⋯, and

(4.1) η_j = 2^{−j}ℓ_{j−1}/(40L_j²).

By property 1 of Lemma 2, |a|, |B_j(a)|, |G_j(a)|, |M_j(a,b)| ≤ L_j on D_j and |a−b| ≥ 1/L_j for a ≠ b.

**Consequences of (4.1).** η_j ≤ 1 and ℓ_j = w_jη_j² ≤ η_j ≤ ℓ_{j−1}. Let t_j = Σ_{k>j}L_kη_k and s_j = Σ_{k>j}L_kℓ_k. Then

(4.2) Σ_kL_kη_k ≤ 1/40; t_j ≤ 2^{−j}ℓ_j/(40L_j); L_j⁴ℓ_j = 4^{−j}w_jℓ_{j−1}²/1600; s_j ≤ ℓ_j².

Indeed L_kη_k ≤ 2^{−k}ℓ_{k−1}/(40L_k), and for k > j we have ℓ_{k−1} ≤ ℓ_j, L_k ≥ L_j. The third relation is the square of (4.1); it gives L_kℓ_k ≤ 4^{−k}w_kℓ_{k−1}² ≤ 4^{−k}ℓ_j² for k > j.

**The choice of n_0.** From the recursion, log N_j = Σ_{i≤j}2^{j−i}[log1600+i·log4+12·log n_i+Σ_{k<i}log n_k] ≤ C(1+log n_0)2^j with an absolute constant C. As √n_j = 10^j√n_0, we can fix n_0 so large that Lemmas 2 and 3 apply to all n_j, j ≥ 1, and that for all j ≥ 1

(4.3) d_j := ‖M_j1‖+‖M_j^*1‖ ≤ 6n_j^{−1/3} ≤ 2^{−j}, (4.4) (j+1)N_{j+1} ≤ exp(√n_j).

**The measure.** Let Ω = Π_{j≥1}D_j with the product topology, P = the product of the measures ν_j. The coordinates ω_j of ω ∈ Ω are its digits. Put

θ(ω) = Σ_kℓ_kω_k, ζ = e^{iθ}, θ_j(ω) = Σ_{k<j}ℓ_kω_k, β(ω) = Σ_kη_kB_k(ω_k), β^{(j)}(ω) = Σ_{k<j}η_kB_k(ω_k), γ(ω) = Σ_kη_kG_k(ω_k),
δ(ω) = −Σ_kη_kβ^{(k)}(ω)G_k(ω_k), κ(ω,ω′) = β(ω)(γ(ω′)−γ(ω))+δ(ω′)−δ(ω).

By (4.2) all series converge uniformly, the functions are continuous on the compact space Ω, and |θ|, |β|, |β^{(j)}|, |γ| ≤ 1. Let μ be the image of P under ζ: Ω → 𝕋.

**Two points.** Let Θ_j be the set of the pairs (ω,ω′) with ω_k = ω′_k for k < j and ω_j ≠ ω′_j. For (ω,ω′) ∈ Θ_j, a = ω_j, b = ω′_j we claim

(4.5) κ(ω,ω′) = η_j²κ_j(a,b)+r_1, |r_1| ≤ 5t_j;
(4.6) 1/(ζ(ω)−ζ(ω′)) = −ie^{−iθ_j(ω)}(1+r_2)/(ℓ_j(a−b)), |r_2| ≤ 12L_j³ℓ_j ≤ 1.

*(4.5).* γ(ω′)−γ(ω) = η_j(G_j(b)−G_j(a))+u with |u| ≤ 2t_j, and β(ω) = β^{(j)}(ω)+η_jB_j(a)+u′ with |u′| ≤ t_j. As |β| ≤ 1 and 2η_jL_j ≤ 1, the product β(ω)(γ(ω′)−γ(ω)) is (β^{(j)}(ω)+η_jB_j(a))η_j(G_j(b)−G_j(a)) up to an error of at most 3t_j. In δ(ω′)−δ(ω) the terms with k < j cancel, the terms with k > j contribute at most 2t_j, and the term with k = j is −η_jβ^{(j)}(ω)(G_j(b)−G_j(a)), because β^{(j)}(ω) = β^{(j)}(ω′). The terms with β^{(j)} cancel, and η_j²B_j(a)(G_j(b)−G_j(a)) = η_j²κ_j(a,b) remains.

*(4.6).* θ(ω) = θ_j(ω)+ℓ_ja+h, θ(ω′) = θ_j(ω)+ℓ_jb+h′ with |h|, |h′| ≤ s_j ≤ ℓ_j². Since |e^{ix}−1−ix| ≤ x²/2, ζ(ω)−ζ(ω′) = e^{iθ_j(ω)}(iℓ_j(a−b)+u) with |u| ≤ 2ℓ_j²+(ℓ_jL_j+ℓ_j²)² ≤ 6L_j²ℓ_j². As |a−b| ≥ 1/L_j, the ratio |u|/(ℓ_j|a−b|) is at most 6L_j³ℓ_j ≤ 1/2 by (4.2). Use |(1+y)^{−1}−1| ≤ 2|y| for |y| ≤ 1/2.

## 5. The measure μ is singular, has no atoms, and is a Rajchman measure

By (4.6) ζ is injective, hence a homeomorphism of Ω onto a compact set. A point of Ω has P-measure 0, so μ has no atoms; we identify L²(μ) with L²(P), and U is the multiplication by ζ. For every j the set θ(Ω) is covered by 1/w_j intervals (one for each choice of the first j−1 digits) of length 2Σ_{k≥j}L_kℓ_k ≤ 2Σ_{k≥j}4^{−k}w_j ≤ (8/3)4^{−j}w_j, by (4.2). So θ(Ω) and the support of μ have Lebesgue measure 0, and μ is singular.

*Fourier coefficients.* By independence, ∫zⁿdμ = Π_k∫e^{inℓ_ka}dν_k(a), and every factor has modulus at most 1. Let n ≥ N_1. The numbers jN_j increase to ∞, so there is exactly one j = j_n ≥ 1 with jN_j ≤ n < (j+1)N_{j+1}, and j_n → ∞ as n → ∞. For the factor with k = j put t = nℓ_j = n/N_j. By (4.4), j ≤ t ≤ exp(√n_j). By property 3 of Lemma 2

|∫zⁿdμ| ≤ |∫e^{ita}dν_j(a)| ≤ (t−1)e^{−t}+n_j^{−1/8} ≤ je^{−j}+n_j^{−1/8} → 0,

because te^{−t} decreases for t ≥ 1. For n < 0 take complex conjugates. ∎

## 6. The operator X

**Construction.** For ω ≠ ω′ let Ξ(ω,ω′) = κ(ω,ω′)/(ζ(ω)−ζ(ω′)). Let Ξ_j(ω,ω′) = −ie^{−iθ_j(ω)}w_j^{−1}M_j(ω_j,ω′_j) if the first j−1 digits of ω and ω′ agree, and Ξ_j = 0 otherwise; since M_j vanishes on the diagonal, Ξ_j = 0 outside Θ_j. As η_j²/ℓ_j = 1/w_j, (4.5), (4.6) and (4.2) give on Θ_j

|Ξ−Ξ_j| ≤ w_j^{−1}L_j·12L_j³ℓ_j + 5t_j·2L_j/ℓ_j ≤ 12·4^{−j}/1600+2^{−j}/4 ≤ 2^{−j}.

Let R be the operator with the kernel Ξ−Ξ_j on Θ_j (j ≥ 1) and 0 on the diagonal. Its kernel is bounded by 1/2, so R is a Hilbert–Schmidt operator and ‖R‖ ≤ 1/2. Let X_j be the operator with the kernel Ξ_j. For j ≥ 0 let E_j be the orthogonal projection of L²(P) onto the functions of the first j digits. Since the first j−1 digits of ω agree with those of ω′ with probability w_j,

(6.1) (X_jf)(ω′) = −ie^{−iθ_j(ω′)}∫M_j(a,ω′_j)(E_jf)(ω′_1,…,ω′_{j−1},a)dν_j(a).

So for fixed first j−1 digits X_j acts as M_j on the j-th digit of E_jf, up to a unimodular factor. Hence ‖X_j‖ ≤ ‖M_j‖ ≤ 3 and X_j = E_jX_jE_j.

**Almost orthogonality.** If f depends on the first j−1 digits only, then (X_jf)(ω′) = −ie^{−iθ_j(ω′)}f(ω′)(M_j1)(ω′_j). By independence ‖X_jE_{j−1}‖ = ‖M_j1‖, and in the same way ‖E_{j−1}X_j‖ = ‖X_j^*E_{j−1}‖ = ‖M_j^*1‖. Let Π_j = E_j−E_{j−1}. From X_j = E_jX_jE_j we get

X_j = Π_jX_jΠ_j+Z_j, Z_j = E_{j−1}X_jΠ_j+X_jE_{j−1}, ‖Z_j‖ ≤ d_j ≤ 2^{−j}.

The projections Π_j are mutually orthogonal, so ‖Σ_{j∈S}Π_jX_jΠ_jf‖² = Σ_{j∈S}‖Π_jX_jΠ_jf‖² ≤ 9Σ_{j∈S}‖Π_jf‖² for finite S ⊂ ℕ. So ΣΠ_jX_jΠ_j converges strongly, with norm at most 3, and ΣZ_j converges in norm, with norm at most 1. Therefore

(6.2) X := R+Σ_{j≥1}X_j

converges in the strong operator topology and ‖X‖ ≤ 5.

**The commutator.** Let X^{(n)} be the operator with the kernel Ξ on Θ_1∪…∪Θ_n and 0 elsewhere. It is X_1+…+X_n plus the operator whose kernel is the restriction of the kernel of R, so X^{(n)} → X strongly. Its kernel is bounded, so X^{(n)}U−UX^{(n)} has the kernel (ζ(ω)−ζ(ω′))Ξ(ω,ω′) = κ(ω,ω′) on Θ_1∪…∪Θ_n and 0 elsewhere. These kernels converge to κ in L²(P×P), as κ is bounded and the diagonal has measure 0. Hence XU−UX is the operator with the kernel κ.

## 7. The rank is exactly three

(7.1) κ(ω,ω′) = −(βγ+δ)(ω)·1 + β(ω)·γ(ω′) + 1·δ(ω′).

So it suffices to show that each of the triples (1, γ, δ) and (1, β, βγ+δ) is linearly independent in L²(P). The functions are continuous and P has full support, so a linear relation that holds almost everywhere holds everywhere. Recall that

δ = −Σ_{i<k}η_iη_kB_i(ω_i)G_k(ω_k), βγ+δ = Σ_{i≥k}η_iη_kB_i(ω_i)G_k(ω_k).

For a function h on Ω, a, a′ ∈ D_1, b, b′ ∈ D_2 and fixed digits ω_3, ω_4, … let Qh = h(a,b,…)−h(a′,b,…)−h(a,b′,…)+h(a′,b′,…). Q annihilates every function that does not depend on ω_1 or does not depend on ω_2. Hence Q1 = Qβ = Qγ = 0,

Qδ = −η_1η_2(B_1(a)−B_1(a′))(G_2(b)−G_2(b′)), Q(βγ+δ) = η_1η_2(G_1(a)−G_1(a′))(B_2(b)−B_2(b′)).

The functions G_j(a) = 1/a are injective. The functions B_j are not constant, because |B_j(a)| = |a| takes at least two values on a set of at least three points. So Qδ ≠ 0 and Q(βγ+δ) ≠ 0 for suitable a, a′, b, b′. Therefore in a relation x+yγ+zδ = 0 we have z = 0, then y = 0 since γ is not constant (vary the first digit), then x = 0. The same argument applies to the other triple. So rank(XU−UX) = 3. ∎

## 8. The averages

For j ≥ 1 and n ∈ ℤ let τ_j(n) = Π_{k>j}|∫e^{inℓ_ka}dν_k(a)|² ∈ [0,1]; τ_j(−n) = τ_j(n). Let a_j^±(N) = (1/N)Σ_{n=0}^{N−1}τ_j(n)e_j(±nℓ_j).

**8.1. Exact formula.** Let f, g be functions of the first q digits, j > q and n ∈ ℤ. If Ξ_j(ω,ω′) ≠ 0, then the first j−1 ≥ q digits of ω and ω′ agree, so that f(ω)ḡ(ω′) = (fḡ)(ω) and θ(ω)−θ(ω′) = Σ_{k≥j}ℓ_k(ω_k−ω′_k). By independence

(U^{−n}X_jU^nf,g) = ∬Ξ_j(ω,ω′)e^{in(θ(ω)−θ(ω′))}f(ω)ḡ(ω′)dP dP = −i·c_j(f,g)·τ_j(n)·e_j(nℓ_j), c_j(f,g) = ∫fḡe^{−iθ_j}dP.

Hence (A_N^±(X_j)f,g) = −i·c_j(f,g)·a_j^±(N) for j > q.

**8.2. Two bounds.** For all j, N ≥ 1 and both signs |a_j^±(N)| ≤ 3 and

(8.1) |a_j^±(N)| ≤ 2^{−j}+2L_j²Nℓ_j, |a_j^±(N)| ≤ 2πL_j²/(Nℓ_j).

The first bound: |e_j(0)| ≤ d_j ≤ 2^{−j} by (4.3), and |e_j′| ≤ ∬|M_j(a,b)||a−b|dν_jdν_j ≤ 2L_j². (Here, and in Section 6, the exact balance of the matrices of the earlier version is replaced by (4.3).) The second bound: let ϑ(ω) = Σ_{k≥j}ℓ_kω_k. By independence a_j^±(N) = ∬M_j(ω_j,ω′_j)(1/N)Σ_{n<N}e^{±in(ϑ(ω)−ϑ(ω′))}dP dP. If M_j(ω_j,ω′_j) ≠ 0, then ω_j ≠ ω′_j and y = ϑ(ω)−ϑ(ω′) satisfies |y| ≤ 2 and |y| ≥ ℓ_j/L_j−2ℓ_j² ≥ ℓ_j/(2L_j), because 4L_jℓ_j ≤ 1. The geometric sum is at most π/|y|, and |M_j| ≤ L_j.

**8.3. Only one scale matters.** Let T_j = 2^{−j}/(2L_j²ℓ_j). By (4.2) L_{j+1}²ℓ_{j+1} ≤ 4^{−j−1}ℓ_j²/1600, so T_{j+1} ≥ 2^j/ℓ_j² > 1/ℓ_j > T_j. For N ≥ T_1 let j(N) be the largest j with T_j ≤ N; j(N) → ∞. Then

(8.2) Σ_{k≠j(N)}|a_k^±(N)| ≤ (j(N)+1)2^{−j(N)}.

Let j = j(N). For k > j we have N < T_k, and (8.1) gives |a_k^±(N)| ≤ 2^{−k}+2^{−k}; the sum over k > j is at most 2·2^{−j}. For k < j we have N ≥ T_j, and by (4.2)

|a_k^±(N)| ≤ 2πL_k²/(T_jℓ_k) = 4π2^jL_k²L_j²ℓ_j/ℓ_k ≤ 4π2^j·4^{−j}ℓ_{j−1}²/(1600ℓ_k) ≤ 2^{−j},

because L_k²L_j²ℓ_j ≤ L_j⁴ℓ_j and ℓ_{j−1}² ≤ ℓ_{j−1} ≤ ℓ_k. The sum over k < j is at most (j−1)2^{−j}.

**8.4. Compact operators.** If Y is a compact operator on L²(μ) and μ has no atoms, then A_N^±(Y) → 0. For Y = (·,u)v this follows from |(U^{∓n}YU^{±n}f,g)| ≤ ‖v‖‖g‖|∫z^{±n}fūdμ|, Wiener's theorem and the Cauchy–Schwarz inequality; the general case follows by linearity and approximation in norm, as ‖A_N^±(Y)‖ ≤ ‖Y‖.

**8.5. The asymptotic formula.** For all f, g ∈ L²(μ) and both signs

(8.3) (A_N^±(X)f,g) = −i·a_{j(N)}^±(N)·(U^{−1}f,g)+o(1) (N → ∞).

Let first f, g be functions of the first q digits. The operator R+X_1+…+X_q is compact (the range of X_j consists of functions of the first j digits), so its averages tend to 0. For fixed N the map Y ↦ A_N^±(Y) is continuous in the strong topology, so by (6.2) and 8.1 the averages of Σ_{k>q}X_k contribute −iΣ_{k>q}c_k(f,g)a_k^±(N). Here |c_k(f,g)| ≤ ‖f‖‖g‖ and j(N) > q for large N, so by (8.2) the sum is c_{j(N)}(f,g)a_{j(N)}^±(N)+o(1). Finally c_j(f,g) → ∫fḡe^{−iθ}dP = (U^{−1}f,g), since θ_j → θ uniformly. Functions of finitely many digits are dense, and both sides are bounded forms, uniformly in N; so (8.3) holds for all f, g.

**8.6. The future.** By (4.2) ℓ_j·max_{D_j}|a| ≤ L_jℓ_j ≤ 1/40. By Lemma 3 (i), (iii), (iv) and the Cauchy–Schwarz inequality

|a_j^+(N)| ≤ (1/N)Σ_{n<N}(2|F_{ν_j}(nℓ_j)|+2/n_j) ≤ 2σ_{n_j}^{1/2}+2/n_j → 0 (j → ∞), uniformly in N ≥ 1.

As j(N) → ∞, (8.3) gives A_N^+(X) → 0 as N → ∞.

**8.7. The past.** Let ρ ∈ {1,4} and N = ρN_j = ρ/ℓ_j. Then T_j ≤ N < T_{j+1}, so j(N) = j. For 0 ≤ n < N

0 ≤ 1−τ_j(n) ≤ Σ_{k>j}∬(1−cos(nℓ_k(a−b)))dν_k(a)dν_k(b) ≤ Σ_{k>j}2(nℓ_kL_k)² ≤ 2n²s_j² ≤ 2ρ²ℓ_j².

Comparing the Riemann sum of step ℓ_j with the integral we get

|a_j^−(N) − (1/ρ)∫_0^ρe_j(−x)dx| ≤ 6ρ²ℓ_j²+2L_j²ℓ_j → 0.

By Lemma 3 (iii) and property 5 of Lemma 2, e_j(−x) → F(−x)H(−x) uniformly on [0,4]. So by Lemma 1 a_j^−(N_j) → −ie^{−2} and a_j^−(4N_j) → 0, and (8.3) gives

A_{N_j}^−(X) → −i·(−ie^{−2})U^{−1} = −e^{−2}U^{−1}, A_{4N_j}^−(X) → 0. ∎ (r = 3)

## 9. Ranks r > 3

Let X be the operator constructed above. Choose different points a′, a″ ∈ D_1 and let Ω′ = {ω_1 = a′}, Ω″ = {ω_1 = a″}. The compact sets ζ(Ω′) and ζ(Ω″) are disjoint, so |ζ(ω)−ζ(ω′)| is bounded from below on Ω′×Ω″. By (7.1) κ = Σ_{l=1}^3u_l(ω)v_l(ω′) with linearly independent u_1, u_2, u_3 and linearly independent v_1, v_2, v_3. The spaces of bounded functions that vanish outside Ω′, or outside Ω″, have infinite dimension. So there are bounded functions g_1,…,g_{r−3} that vanish outside Ω′ and h_1,…,h_{r−3} that vanish outside Ω″ such that u_1,u_2,u_3,g_1,…,g_{r−3} are linearly independent, and so are v_1,v_2,v_3,h_1,…,h_{r−3}. Let Y be the operator with the bounded kernel Σ_kg_k(ω)h_k(ω′)/(ζ(ω)−ζ(ω′)) on Ω′×Ω″ and 0 elsewhere. Then YU−UY has the kernel Σ_kg_k(ω)h_k(ω′), and (X+Y)U−U(X+Y) has the rank 3+(r−3) = r. As Y is a Hilbert–Schmidt operator, 8.4 shows that the averages of X+Y have the same limits as those of X. The measure μ and the numbers N_j do not depend on r. This completes the proof of Theorem S. ∎

## 10. Consequences and remarks

1. **Item (c) of the sheet N013.** Exactly one of the two averaged wave operators can exist if the commutator has rank three; the same is true for every r ≥ 3. By Bessonov's Theorem 1 (rank ≤ 2: A_N^−(X)−A_N^+(X) → 0) this is sharp. With Cf = f̄ the operator CXC has a commutator of the same rank, and past and future are interchanged.

2. **Item (d) of the sheet.** R. Bessonov and V. Kapustin (arXiv:1504.03820, p. 4) write, after recalling that for a Rajchman measure their sufficient condition gives convergence without averaging: "The last assertion of the Theorem about Rajchman measures leads us to a stronger version of the above Conjecture. Namely, if the spectral measure of U_1 is absolutely continuous with respect to a certain Rajchman measure on the circle, then one can expect that the sequence (1) weakly tends to zero, that is, that we can get the convergence even without averaging." Sequence (1) is U_2^nXU_1^{−n}−U_2^{−n}XU_1^n; the operators are singular and the commutator has finite rank. For U_1 = U_2 = U and X from Theorem S the Cesàro means of (1) along N = N_j converge to −e^{−2}U^{−1} ≠ 0. So (1) does not tend weakly to zero. The stronger version is false for every rank r ≥ 3, and it remains false if the averaging is kept.

3. **What is not claimed.** Nothing is claimed about all Rajchman measures (whether every singular Rajchman measure admits such an X is open, as in item (a) of the sheet), and nothing about measures with fast decay of the Fourier coefficients: the estimate in Section 5 gives only a negative power of log|n|, and the support of μ is very thin.

4. **No randomness for the first part.** If the Rajchman property is not required, one can take for D^{(n)}, n even, the points b_k with λ((−∞,b_k)) = (k−½)/n. Then ∫w dν = 0 by symmetry, ∫w²dν ≤ 2 (w² decreases in |b|, so each term of the sum is at most twice the integral of w² with respect to λ over the half of its cell that is closer to 0), property 4 holds with ε_n = 1/n, and property 5 and ∫v dν → 0 follow from Riemann sums. The numbers n_j have to grow so fast that d_j ≤ 2^{−j}, and L_j is then chosen as in Section 4.

5. **Credits.** The question is due to Nazarov and Volberg; the averaged wave operators, the conjecture and the results for ranks one and two are due to Kapustin and Bessonov; the version for Rajchman measures is due to Bessonov and Kapustin. Singular Rajchman measures are classical (Menshov 1916), and random choice of the digits is the standard way (Salem) to make Fourier coefficients of singular measures small.
