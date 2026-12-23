Curated by Paata Ivanisvili

# Blind reconstruction (level 1) of Theorem 12: all pairs with s ≤ 14 or d−s ≤ 14

- Statements: `blind_statements_A5.md`, md5 6d3165f1142352f1a0de3576751ea75a. Level 1 only; `blind_hints_A5.md` was not opened, nor `constructor_A5.md`, `code_A5/`, `MAIN_READY_A5.txt`, SKETCH files or audits.
- Read as tools (allowed): `blind_statements_A.md`, `_A2.md`, `_A4.md`, `constructor_A.md` ([A]), `constructor_A4.md` ([A4]).
- 22 December 2026, Pacific time. Start 08:36, proof and computation complete 09:10, final 09:11. Own code: `code_blind_A5/` (`common.py`, `verify14.py`, `form14.json`; output `output.txt`; tests `tests14.py`, `tests14.txt`).

## 0. Verdict

| Claim | Verdict |
|---|---|
| Theorem 12: (s,d) is positive for all real s > 1 and integers d > s with s ≤ 14 or d−s ≤ 14 | **VALID.** Complete proof below; it contains one computer-assisted step (Proposition 5), done in exact rational arithmetic and ball arithmetic with rigorous error bounds |
| New on the way: one kernel of order 14 is positive in every dimension d ≥ 15 | proved |

No correction of the statement is needed. *Route:* (1) one kernel B = VL of order 14 whose multipliers m_n(τ) are positive for all n ("positive in all dimensions"); the exponents are integers and half-integers, and powers of D/(PQ) are used; (2) □^jB, j ≥ 1, is positive for (14+2j,28+2j), by the duality formula; (3) Theorem 3(ii) gives all pairs with d−s ≤ 14; (4) duality from the larger to the smaller order gives all pairs with s ≤ 14.

Notation of [A]: P,Q,R squared distances, C = P+Q−R, D = C²−4PQ, V = P∂_P−Q∂_Q+(P−Q)∂_R, □ = ∂_P∂_Q+∂_Q∂_R+∂_R∂_P, M and μ the largest and smallest distance, η = τ/2, x_n = (n−1)/2, b̂_l^{(d)}[B](τ) the multipliers of B in dimension d. V annihilates PQ, C and D. H = 15/2, s₀ = 14 = 2H−1.

## 1. Reduction to one kernel

**Proposition 1.** *Suppose that for infinitely many integers N the pair (N−14,N) is positive. Then Theorem 12 holds.*

*Proof.* (a) *d−s ≤ 14.* Let s > 1 be real, s < d ≤ s+14. Take N from the set with N ≥ s+15, N > d. With s′ = N−14, d′ = N, i = s′−s ≥ 1 we have d′−d ≥ N−14−s = i and 1 < s = s′−i < d. So Theorem 3(ii) applies and (s,d) is positive.
(b) *s ≤ 14.* Let 1 < s ≤ 14 and d > s. Choose an integer d₁ ≥ max(d,2s+1) and put s* = d₁−s. Then s* ≥ s+1 > 1 and d₁−s* = s ≤ 14, so (s*,d₁) is positive by (a). As d₁−s* = s > 1 and 2s*−d₁ = d₁−2s ≥ 1, duality shows that (d₁−s*,d₁) = (s,d₁) is positive. If d < d₁, use Theorem 3(i). ∎

## 2. The kernel of order 14

For integers or half-integers u > v ≥ 0 let e(u,v) = (P^{u−H}Q^{v−H}−P^{v−H}Q^{u−H})R^{1−u−v}; it is antisymmetric in P,Q and homogeneous of degree −14. Let

 L = Σ_{k=0}^{2}(D/(PQ))^k Σ_{(u,v)}β_k(u,v)e(u,v), B = VL, (2.1)

where u+v ≤ H, at most one of u,v is not an integer, and v ∈ {0,½} if k ≥ 1. The rational numbers β_k(u,v) (91 of them, |β| ≤ 200) are in `form14.json`. They satisfy exactly
 (E0) B(P,Q,R)+B(P,R,Q)+B(Q,R,P) = 26 p₁₄; (E1) Σ_uβ_k(u,0) = 0 for k = 0,1,2; (E2) β_k(½,0) = Σ_uβ_k(u,½) for k = 0,1,2.
B is symmetric in P,Q, since L and V are antisymmetric.

**Lemma 1 (bounds).** *Let B_j = □^jB, s_j = 14+2j, j ≥ 0. Then |B_j| ≤ C_jM^{−s_j−1}μ^{1−s_j} and |∂_PB_j|+|∂_QB_j|+|∂_RB_j| ≤ C_jM^{−s_j−1}μ^{−s_j−1} on 𝒯.*

*Proof.* By homogeneity M = 1. If μ ≥ ¼, use compactness: B is smooth for P,Q,R > 0.
*Case μ = |y−z| < ¼.* Then P,Q ∈ [9/16,1] and (P−Q)² ≤ 4R. Let 𝒯_w be the set of finite sums of (P−Q)^aR^bg(P,Q,R), a ≥ 0 an integer, b ∈ ½ℤ, g smooth near [9/16,1]²×[0,1/16], b+a/2 ≥ w. Its elements are O(R^w). e(u,v) = (P−Q)R^{1−u−v}g(P,Q) with g smooth, and 1−u−v ≥ 1−H.
 V[(P−Q)R^bg] = (P+Q)R^bg+b(P−Q)²R^{b−1}g+(P−Q)R^b(Pg_P−Qg_Q) ∈ 𝒯_b.
Multiplication by D/(PQ) preserves 𝒯_w, because D = (P−Q)²+R²−2R(P+Q) is smooth, and it commutes with V. So B ∈ 𝒯_{1−H}. ∂_P∂_Q lowers the weight by at most 1; ∂_P+∂_Q does not act on (P−Q)^a and does not lower it; ∂_R lowers it by at most 1. So □ = ∂_P∂_Q+∂_R(∂_P+∂_Q) lowers it by at most 1, and so do the first derivatives. Hence B_j ∈ 𝒯_{1−H−j}, and R^{1−H−j} = μ^{1−s_j}, R^{−H−j} = μ^{−s_j−1}.
*Case μ = |x−y| < ¼.* Then Q,R ∈ [9/16,1], (Q−R)² ≤ 4P. Let 𝒯′_w be the sums of (Q−R)^aP^bg(P,Q,R), a ≥ 0 an integer, b ∈ ½ℤ, b+a/2 ≥ w; they are O(P^w). D/(PQ) = C²/(PQ)−4 with C = (Q−R)+P ∈ 𝒯′_{1/2}, so multiplication by D/(PQ) preserves 𝒯′_w. Modulo 𝒯′_{1−H}:
 – P^{u−H}Q^{v−H}R^{1−u−v} ≡ 0 for u ≥ 1, and for u = ½, v = 0 it is P^{½−H}Q^{−H}R^{½} ≡ (PQ)^{½−H};
 – P^{v−H}Q^{u−H}R^{1−u−v} ≡ 0 for v ≥ 1; for v = ½ it is P^{½−H}Q^{½−H}(Q/R)^{u−½} ≡ (PQ)^{½−H}; for v = 0 it is P^{−H}Q^{1−H}(Q/R)^{u−1} ≡ P^{−H}Q^{1−H}+(u−1)P^{−H}Q^{−H}(Q−R) ≡ P^{−H}Q^{1−H}+(u−1)C(PQ)^{−H}, since (Q−R)² has weight 1 and Q−R = C−P.
By (E1) the terms P^{−H}Q^{1−H} cancel for each k. So the k-th inner sum is const·C(PQ)^{−H}+const·(PQ)^{½−H}+T_k, T_k ∈ 𝒯′_{1−H}, and V annihilates the first two terms. V = P∂_P−Q(∂_Q+∂_R)+P∂_R does not lower the weight in 𝒯′, because ∂_Q+∂_R does not act on (Q−R)^a. Hence B ∈ 𝒯′_{1−H}. Again □ = ∂_Q∂_R+∂_P(∂_Q+∂_R) and the first derivatives lower the weight by at most 1.
*Case μ = |x−z|:* symmetry in P,Q. ∎

**Lemma 2.** *B_j is a kernel of order s_j with (A1), (A2), and I_{2j}B_j = π^{2j}B for j ≥ 1.*

*Proof.* (A2) is Lemma 1. In the variables (P,Q,C) one has □ = ∂_P∂_Q−∂_C², so □[C(PQ)^{−h}] = h²C(PQ)^{−h−1}, and □ commutes with permutations; so (E0) gives (A1) with a positive constant. Next, I₂G(p) = ∬_{ℝ²×ℝ²}G(P+|t|²,Q+|t′|²,R+|t−t′|²)dtdt′ = π²∫G(p+w)E(w)dw with a locally integrable E ≥ 0, supported in the closed cone Ω̄ ⊂ [0,∞)³ and homogeneous of degree −1. For G = exp(−αP−βQ−γR) the integral over ℝ²×ℝ² is a product of two Gaussian integrals over ℝ², each equal to π(αβ+βγ+γα)^{−1/2}. So the Laplace transform of E is (αβ+βγ+γα)^{−1}, and □E = δ₀ by uniqueness of the Laplace transform.
For p ∈ 𝒯 and w ∈ Ω̄ the point p+w lies in 𝒯, its smallest distance is ≥ c_p > 0 and M² ≥ c_p(1+|w|). By Lemma 1, g(w) = B_j(p+w) satisfies |g|+|∇g| ≤ C(1+|w|)^{−(s_j+1)/2} and |□g| ≤ C(1+|w|)^{−(s_j+3)/2}. With cut-off functions χ(w/N), g(0) = ∫E□(χ(·/N)g) = ∫Eχ(·/N)□g+O(N^{−1−(s_j+1)/2+2}) → ∫E□g. So I₂B_{j+1} = π²B_j. By Fubini's theorem I_{2j}B_j = I₂⋯I₂B_j = π^{2j}B (absolute convergence: |B_j| ≤ M^{−s_j−1}μ^{1−s_j} and s_j−1 > 2j). ∎

(This is the argument of [A4], Lemmas 6 and 7; new is only Lemma 1 for half-integer exponents and k ≥ 1.)

**Lemma 3 (coefficients of the powers of C).** *Let m_n(τ), n ≥ 0, be the Fourier transform in t of the coefficient of C^n in B(e^t,e^{−t},2cosh t−C). For τ ≠ 0*
 m_n(τ) = τΣ_{k,(u,v)}Σ_{i=0}^{k}β_k(u,v)·binom(k,i)(−4)^{k−i}/(n−2i)!·Im[Γ(x_n−i+v−iη)Γ(x_n−i+u+iη)]/Γ(u+v−1), (2.2)
*with 1/(n−2i)! = 0 for n < 2i and 1/Γ(0) = 1/Γ(−1) = … = 0. Moreover the coefficient of C^n is O((2θ)^{−n}e^{−|t|}) for every θ < 1.*

*Proof.* On the curve V = d/dt and D/(PQ) = C²−4. So B = Σ_k(C²−4)^k∂_tℓ_k, ℓ_k = Σβ_k(u,v)(e^{(u−v)t}−e^{−(u−v)t})(2cosh t−C)^{1−u−v}. For t > 0, with x = e^{−t},
 ℓ_k = Σβ_k(u,v)[x^{2v−1}−x^{2u−1}](1−Cx+x²)^{1−u−v}.
2u and 2v are integers, so ℓ_k is analytic in (x,C) near |x| ≤ 1/e, |C| ≤ 2, apart from the terms x^{−1}, which cancel by (E1). So ∂_tℓ_k = −x∂_xℓ_k = O(e^{−t}), uniformly for t ≥ 1, |C| ≤ 2; for |t| ≤ 1 and |C| ≤ 2θ use |2cosh t−C| ≥ 2−2θ. This gives the last statement by Cauchy's estimates.
The rest is the proof of [A], Lemma 2.3, which works for real exponents: with q = u+v−1, α = u−v, the coefficient of C^n in ℓ_k is Σβ_k((q)_n/n!)(e^{αt}−e^{−αt})(2cosh t)^{−q−n}; for ν > |α|, ∫e^{αt}(2cosh t)^{−ν}e^{−iτt}dt = ½Γ((ν+α−iτ)/2)Γ((ν−α+iτ)/2)/Γ(ν); insert the factor (2cosh t)^{−ζ} and continue analytically from large ζ to ζ = 0 in {Re ζ > −1, |Im ζ| < |τ|}, where no Gamma function in the numerators has a pole; finally (q)_n/Γ(q+n) = 1/Γ(q). Multiplication by C² shifts n by 2. ∎

**Lemma 4 (from m_n to (A3)).** *Suppose there is δ > 0 with*
 n!·m_n(τ) ≥ δτη|Γ(x_n+iη)|² for all n ≥ 0 and τ ≠ 0. (2.3)
*Then B satisfies (A3) in every dimension d ≥ 15; so (14,d) is positive for every d ≥ 15.*

*Proof.* Let A_{l,l+2k} = 2π^{d/2}(l+2k)!/(k!Γ(l+k+d/2)) (Funk–Hecke). By (A2), Lemma 3 and dominated convergence, b̂_l(τ) = lim_{θ→1}Σ_kθ^{l+2k}A_{l,l+2k}m_{l+2k}(τ) ([A], Lemma 2.4; the proof uses only these two facts and s₀−1 < d). All terms are ≥ 0, so b̂_l = Σ_kA_{l,l+2k}m_{l+2k} by monotone convergence. With (2.3), x_{l+2k} = x_l+k, and Gauss' formula Σ_kΓ(a+k)Γ(b+k)/(k!Γ(c+k)) = Γ(a)Γ(b)Γ(c−a−b)/(Γ(c−a)Γ(c−b)), a = b̄ = x_l+iη, c = l+d/2, c−a−b = d/2+1 > 0:
 b̂_l(τ) ≥ 2π^{d/2}δΓ(d/2+1)·τη|Γ(x_l+iη)|²/|Γ(x_l+1+d/2+iη)|². (2.4)
The right side is ≥ c(1+|τ|)^{−N} for |τ| ≥ 1 by Stirling's formula (it is of the order |τ|^{−d}). For |τ| ≤ 1 it is ≥ cτ² if l ≠ 1, and for l = 1 (x₁ = 0) τη|Γ(iη)|² = 2πη/sinh πη ≥ c > 0. b̂_l is continuous, bounded and even by (A2). ∎

## 3. The computer-assisted step

Let w = x_n−2+iη, g(w) = Γ(w+½)/Γ(w). Since n = 2x_n+1 = w+w̄+5, all Gamma functions in (2.2) are polynomials in w or w̄ times Γ(w), Γ(w+½) or their conjugates. So

 m_n(τ) = (τη/n!)|Γ(w)|²Φ_n(η), Φ_n(η) = η^{−1}(Im S_A(w̄,w)+π^{−1/2}Im[S_B(w̄,w)g(w)]), (3.1)

with two polynomials S_A,S_B ∈ ℚ[w̄,w] of degree 11 that do not depend on n (the terms with u,v ∈ ℤ give S_A, the others S_B; `common.py`). Φ(w) is defined by the same formula for all w with Im w > 0.

**Proposition 5.** *(a) Φ(w) ≥ 2·10^{−5}|w|^{21/2} for |w| ≥ 16, Re w ≥ −5/2, Im w > 0. (b) For n = 0,1,…,37 the function Φ_n is continuous and positive on {η ≥ 0: |w| ≤ 16}. Hence there is δ₁ > 0 with Φ_n(η) ≥ δ₁(1+|w|²)^{21/4} for all n ≥ 0, η > 0, and (2.3) holds.*

*Why (2.3) follows:* |Γ(x_n+iη)|² = |w(w+1)|²|Γ(w)|² ≤ (1+|w|)⁴|Γ(w)|² and 21/2 > 4. The case n ≥ 38 is contained in (a), because then Re w ≥ 33/2. The uniform bound follows from (a), and from (b) by compactness.

*What is verified, and how* (`verify14.py`; rational numbers and polynomials exact; balls with 160 bits).

*Part 1 (exact).* The structure (2.1), the identity (E0) between Laurent polynomials (with half-integer exponents), (E1), (E2), and the symmetry of B.

*Part 2 = (a).* Write w = re^{iφ}, h = cos(φ/2), ε = r^{−1/2}, and let U_m be the Chebyshev polynomials of the second kind, U_{−1} = 0, U_{−m−2} = −U_m. With g(w) = w^{1/2}(Σ_{j<11}ρ_jw^{−j}+E(w)),
 2hΦr^{−21/2} = Σs^A_{ab}ε^{23−2(a+b)}U_{2(b−a)−1}(h)+π^{−1/2}Σs^B_{ab}ρ_jε^{22−2(a+b)+2j}U_{2(b−a−j)}(h)+err, (3.2)
because sin(mφ)·2h/sin φ = U_{2m−1}(h) for integers and half-integers m. This is a polynomial in (h,ε).
*Error.* From log g(w) = log Γ(2w)−2log Γ(w)−(2w−1)log 2+½log π and Stirling's formula with the classical remainder bound (terminated after K−1 terms, the remainder of log Γ(w) is at most |B_{2K}|(cos(φ/2))^{−2K}/(2K(2K−1)|w|^{2K−1}) for |arg w| < π), log g(w) = ½log w+Σ_{k<K}c_kw^{1−2k}+ϱ(w), c_k = B_{2k}(2^{1−2k}−2)/(2k(2k−1)), |ϱ| ≤ (2+2^{1−2K})|B_{2K}|h^{−2K}/(2K(2K−1)|w|^{2K−1}). K = 6 is used. The ρ_j are the rational Taylor coefficients of exp(Σc_kx^{2k−1}); the tail is bounded with the majorant series exp(Σ|c_k|x^{2k−1}). So |E(w)| ≤ C_E|w|^{−11} for |w| ≥ 0.466·16.
For (3.2) one needs |Re E| and |Im E|/sin φ. If sin φ ≥ ½, then |Im E|/sin φ ≤ 2|E|. If sin φ < ½, then Re w ≥ 0.866r, E is real on the real axis, Im E(w) = ∫_0^{Im w}Re E′(Re w+it)dt, and Cauchy's estimate in discs of radius 0.4r (they lie in {|ζ| ≥ 0.466r, Re ζ > 0}) gives |Im E|/sin φ ≤ 2.5·0.466^{−11}C_Er^{−11}. With |U_{2m}| ≤ 2|m|+1 the total error is < 10^{−8}.
*Positivity.* The rectangle h ∈ [h_min,1], ε ∈ [0,¼], where 2h_min²−1 = −5/32, is divided adaptively. On each rectangle the polynomial is expanded at the centre, and the constant term minus the sum of the absolute values of all other terms is checked to be > 5·10^{−5}+err. Rectangles on which 2h²−1 < −(5/2)ε² (that is Re w < −5/2) are not needed. ε = 0 is included, so all r ≥ 16 are covered at once. 325 rectangles.

*Part 3 = (b).* n is fixed and η is the only variable. As Re w may be negative, g(w) = g(w+3)·w(w+1)(w+2)/((w+½)(w+3/2)(w+5/2)) is used; Re(w+3) = (n+1)/2 > 0. For n = 0,2,4 one factor of the denominator is iη; the program checks that numerator and denominator are divisible by η² (this is where (E2) enters), and so Φ_n is continuous at η = 0. [0,√(256−(x_n−2)²)] is divided adaptively; on each interval the polynomials are expanded exactly at the centre, and g(w+3) by its Taylor polynomial of degree 7 with the Lagrange remainder, enclosed in ball arithmetic; near η = 0, Im g/η is enclosed by the range of ∂_η Im g. Positivity of the lower bound is checked on each interval. 17149 intervals.

*Result* (`output.txt`): all checks passed, with r₀ = 16 (15 s) and again with r₀ = 24 (n ≤ 53, 34754 intervals). In a natural normalization the smallest multiplier is about 0.045 (at n = 3, η → 0), so the margin is not delicate. ∎

## 4. Proof of Theorem 12

By Proposition 5 and Lemma 4, B satisfies (A3) in every dimension d ≥ 15. Let j ≥ 1 and N = 28+2j. B_j has order s_j = 14+2j and satisfies (A1), (A2) (Lemma 2). Apply the duality in dimension N to the kernel B_j: N−s_j = 14 > 1 and 2s_j−N = 2j ≥ 1. The dual kernel is I_{2j}B_j ([A4], Theorem 8(a)), and this is π^{2j}B by Lemma 2. So for all l and τ
 b̂_l^{(N)}[B](τ) = c·|Γ((14+l+iτ)/2)/Γ((14+2j+l+iτ)/2)|²·b̂_l^{(N)}[B_j](τ), c > 0.
The quotient of Gamma functions is continuous, positive and, by Stirling's formula, ≤ C_l(1+|τ|)^{−2j}. So the lower bounds in (A3) for B in dimension N give those for B_j, and (14+2j,28+2j) = (N−14,N) is positive for every j ≥ 1. Proposition 1 finishes the proof. ∎

## 5. Checks of special cases, and independent tests

- *Planes.* For s = 14 the measures H¹⁴ on 14-planes through x must be in the null space; they contain only harmonics of even degree at τ = 0. (3.1) gives m_n(0) = 0 for even n, because Φ_n is continuous at 0 for n = 0,2,4 by (E2). For n = 1,3,5 m_n(0) > 0 is possible and occurs. A first version of the coefficients without (E2) violated this at n = 4; so (E2) is a real condition and not a convention.
- *Small n.* n = 0 (x₀ = −½), n = 1 (x₁ = 0, |Γ(iη)|² has a pole) are included in Part 3 and in (2.4).
- *Edge pairs.* (14,15), (14,16): Lemma 4 directly. (s,15) with 14 < s < 15: d−s < 1, Proposition 1(a) with i ≥ 1. (13.5,d): Proposition 1(b); no kernel of order 13.5 has to be written down, and the case 0 < i < 1 of Theorem 3(ii) is not needed.
- *Is the claim too strong?* It is consistent with the known obstruction (no positive pair with s ≥ 61, d−s ≥ 32 or s ≥ 32, d−s ≥ 60).
- `tests14.py` (floating point, not part of the proof): T1, the explicit kernel (a sum of monomials) → coefficients of C^n by a contour integral → Fourier integral agrees with (3.1) for eight pairs (n,τ), relative difference ≤ 3·10^{−6}; T2, |B|M¹⁵μ¹³ stays bounded for thin triangles, μ/M from 10^{−1} to 10^{−5}, both types; T3, I₂(□B)/(π²B) = 1.00000004 at (1,1.3,0.9), by a triple integral; T4, minimum 0.045 of the normalized multipliers at 1500 random points with n up to 10⁷, 30 digits.

## 6. How the kernel was found (not part of the proof)
For s = 14 the exponent H is a half-integer; the exponents of p₁₄ are two half-integers and one integer. The β with (E0), (E1), (E2) form an affine space; positivity on a grid in (n,η), together with the leading coefficient at |w| = ∞, is a linear programme with bounds |β| ≤ 200. The free coefficients were rounded to three decimals and the others computed exactly. Without the factors D/(PQ) (only k = 0) the margin is about zero; with k ≤ 2 it is comfortable.
[numerical, not verified] With exponents in ¼ℤ and k = 0 the same linear programme for s = 15 has a very small positive margin on a grid. So the class used here may not be the end of the method.

## 7. Literature and disclosures
The proof was written down before any search. No other file of the project was opened for this task, except those named at the top; the names of the files in the target folder were seen in a listing. One web query (09:10 PT, on positive kernels that replace the symmetrization for Riesz transforms of any order) gave known results only for symmetrization-type identities in other settings (order 1 and coordinate kernels in the plane) and for curvatures of Menger type that are not related to the norm of the Riesz transform; nothing of the kind of Theorem 12, and nothing from a copy of this repository. The statement extends [A], Theorem 1, and [A4], Theorem 9, by one unit in s and in d−s; verdict as there: new as far as I can tell.
