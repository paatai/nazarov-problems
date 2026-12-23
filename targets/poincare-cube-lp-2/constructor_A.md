Curated by Paata Ivanisvili

# L^p Poincaré inequalities on the discrete cube for 1 ≤ p ≤ 4/3: the bound (2/π)^{(4−3p)/2} (problem N207)

Constructor A. Monday 21 December 2026; written from 22:24 PT on, last revision 22:32 PT.

**Status: PROVED** (complete proof of the inequality and of both inputs; to be audited). For 1 ≤ p ≤ 4/3, all n and all real f on {−1,1}^n: E|f|^p − |E f|^p ≤ (π/2)^{(4−3p)/2}E|∇f|^p. So (2/π)^{(4−3p)/2} ≤ c_p ≤ T_p ≤ 1, with the correct values √(2/π) at p = 1 and 1 at p = 4/3. The exact values of c_p and T_p for 1 < p < 4/3 remain open. One step is a polynomial identity in seven variables, checked in exact rational arithmetic (0.2 seconds).

---

## 1. Claims

> **Setting.** Ω = {−1,1}^n with the uniform probability, E its expectation. For f: Ω → ℝ let D_jf(x) = ½(f(x)−f(x^{(j)})), where x^{(j)} is x with the j-th coordinate changed in sign; ∇f = (D_1f,…,D_nf), |·| the Euclidean norm of ℝ^n, Δ = Σ_jD_j. For g: Ω → ℝ let Tg = ∇Δ^{−1}(g−E g), where Δ^{−1}h (E h = 0) is the solution u of Δu = h with E u = 0. For 1 ≤ p ≤ 2 let c_p, T_p be the largest constants such that c_p(E|f|^p−|E f|^p) ≤ E|∇f|^p and T_pE|f−E f|^p ≤ E|∇f|^p for all n and all f: Ω → ℝ.
>
> **Theorem 1.** max_Ω|Tg| ≤ √(π/2)·max_Ω|g| for all n and all g: Ω → ℝ.
>
> **Theorem 2.** |E g|⁴ + E|Tg|⁴ ≤ E g⁴ for all n and all g: Ω → ℝ.
>
> **Theorem 3.** For 1 ≤ p ≤ 4/3, all n and all f: Ω → ℝ,
>  E|f|^p − |E f|^p ≤ (π/2)^{(4−3p)/2} E|∇f|^p.
> Consequently (2/π)^{(4−3p)/2} ≤ c_p ≤ T_p ≤ 1 for 1 ≤ p ≤ 4/3; moreover c_1 = T_1 = √(2/π), c_{4/3} = T_{4/3} = 1, and c_p, T_p → √(2/π) as p ↓ 1.

**Claim ledger**

| Item | Content | Tag |
|---|---|---|
| Theorem 1 (Section 2) | the sharp L^∞ bound for T | [proved] |
| Lemma 3.1 (Section 3) | the polynomial identity (3.5) and the positivity of ten matrices | [proved], with a finite computation in exact rational arithmetic (`code_A/verify_polynomials.py`) |
| Theorem 2 (Section 3) | the case q = 4 of the dual inequality | [proved], using Lemma 3.1 |
| Proposition 4.1 (Section 4) | \|E g\|^q+(2/π)^{(q−4)/2}E\|Tg\|^q ≤ E\|g\|^q for q ≥ 4 | [proved] |
| Theorem 3 (Section 5) | | [proved] |
| `code_A/verify_direct.py` | exact test of the identity (3.4) on random functions, and numerical tests of Theorems 1–3 | [numerical], not used |

**Black boxes used:** none from the literature; textbook facts only (Hölder's inequality, Fubini, Fourier series of a Lipschitz function, maximum principle and mean value property for holomorphic functions, Sylvester's criterion, the central limit theorem).

**Notation.** w_S(x) = ∏_{j∈S}x_j (S ⊂ {1,…,n}), ĝ(S) = E g w_S. D_jw_S = w_S if j ∈ S and 0 otherwise, so Δw_S = |S|w_S and
  Tg = ( Σ_{S∋j} |S|^{−1}ĝ(S)w_S )_{j≤n}. (1.1)
P_t = e^{−tΔ}, i.e. P_tw_S = e^{−t|S|}w_S.

---

## 2. Proof of Theorem 1

**Step 1: a representation.** Fix t > 0 and put ρ = e^{−t} ∈ (0,1). Let ζ_1,…,ζ_n be independent random signs with E ζ_j = ρ, and δ_j = (ζ_j−ρ)/√(1−ρ²); then E δ_j = 0 and E δ_j² = 1. Write xζ for the coordinatewise product. If j ∉ S, then E δ_jw_S(ζ) = 0 by independence; if j ∈ S, then E δ_jw_S(ζ) = ρ^{|S|−1}E δ_jζ_j = ρ^{|S|−1}√(1−ρ²). Since w_S(xζ) = w_S(x)w_S(ζ),
  E δ_jg(xζ) = Σ_{S∋j}ĝ(S)w_S(x)ρ^{|S|−1}√(1−ρ²) = (√(1−ρ²)/ρ)·D_jP_tg(x),
and √(1−ρ²)/ρ = (e^{2t}−1)^{1/2}. As ∫_0^∞e^{−t|S|}dt = 1/|S| for S ≠ ∅, (1.1) gives Tg = ∫_0^∞∇P_tg dt. So for l ∈ ℝ^n and x ∈ Ω
  l·Tg(x) = ∫_0^∞(e^{2t}−1)^{−1/2} E[(Σ_jl_jδ_j)g(xζ)]dt ≤ max|g|·J(l), J(l) = ∫_0^∞(e^{2t}−1)^{−1/2}E|Σ_jl_jδ_j|dt. (2.1)
(J(l) ≤ |l|∫_0^∞(e^{2t}−1)^{−1/2}dt = (π/2)|l| < ∞, because E|Σl_jδ_j| ≤ |l|.) It remains to show
  J(l) ≤ √(π/2)|l| for all l ∈ ℝ^n; (2.2)
then |Tg(x)| = max_{|l|=1}l·Tg(x) ≤ √(π/2)max|g|.

*Another form of J.* Put q = (1−ρ)/2 ∈ (0,½) and ζ_j = 1−2η_j, where the η_j are independent with P(η_j=1) = q = 1−P(η_j=0). Then ζ_j−ρ = −2(η_j−q), √(1−ρ²) = 2√(q(1−q)), (e^{2t}−1)^{−1/2} = ρ/√(1−ρ²) = (1−2q)/(2√(q(1−q))) and dt = −dρ/ρ = 2dq/(1−2q) (as t runs from 0 to ∞, q runs from 0 to ½). Hence
  J(l) = ∫_0^{1/2}E|S_q(l)| dq/(q(1−q)), S_q(l) = Σ_jl_j(η_j−q).
Replacing q by 1−q and η_j by 1−η_j changes S_q(l) into −S_q(l). So
  J(l) = ½∫_0^1E|S_q(l)| dq/(q(1−q)). (2.3)
We also use, for a real random variable Z with E|Z| < ∞,
  E|Z| = (2/π)∫_0^∞(1−Re E e^{irZ})dr/r², (2.4)
which follows from |z| = (2/π)∫_0^∞(1−cos rz)dr/r² and Tonelli's theorem.

**Step 2: signs.** *Claim: J(l) ≤ J(|l|), where |l| = (|l_1|,…,|l_n|).* Let X = Σ_{j:l_j>0}l_j(η_j−q) and Y = Σ_{j:l_j<0}|l_j|(η_j−q). They are independent, S_q(l) = X−Y and S_q(|l|) = X+Y. Since Re E e^{ir(X±Y)} = E cos rX·E cos rY ∓ E sin rX·E sin rY, (2.3) and (2.4) give
  J(|l|)−J(l) = (2/π)∫_0^1∫_0^∞E sin(rX)·E sin(rY) (dr/r²) dq/(q(1−q)). (2.5)
The double integral converges absolutely: E|η_j−q| = 2q(1−q), so |E sin rX| and |E sin rY| are at most min(1,Crq(1−q)) with C = 2Σ|l_j|, and ∫_0^∞min(1,Crq(1−q))²dr/r² = 2Cq(1−q). So it is enough to show
  I(r) := ∫_0^1E sin(rX)·E sin(rY) dq/(q(1−q)) ≥ 0 for every r > 0. (2.6)

*Fourier coefficients in q.* For c ≥ 0 and 0 ≤ q ≤ 1 put φ_c(q) = E e^{ic(η−q)} = e^{−icq}(1+q(e^{ic}−1)). Since φ_c(0) = φ_c(1) = 1, it extends to a 1-periodic Lipschitz function. Its Fourier coefficients m_c(k) = ∫_0^1φ_c(q)e^{−2πikq}dq are, with ω = c+2πk ≠ 0,
  m_c(k) = (1−e^{−ic})/(iω) + (e^{ic}−1)[ −e^{−ic}/(iω) − (1−e^{−ic})/ω² ] = −(e^{ic}−1)(1−e^{−ic})/ω² = 4sin²(c/2)/(c+2πk)²;
here e^{−iω} = e^{−ic} was used, and (e^{ic}−1)e^{−ic} = 1−e^{−ic} cancels the terms with 1/(iω). If ω = 0, then c = −2πk and φ_c(q) = e^{−icq} = e^{2πikq}, so m_c(k) = 1. In all cases m_c(k) ≥ 0, and there is a constant C_c with m_c(k) ≤ C_c(1+|k|)^{−2}. Moreover:

(i) *for k ≥ 0, m_c(k) is nonincreasing in k, and m_c(k) ≤ m_c(−k).* For c = 0, m_0(k) = 1 for k = 0 and 0 otherwise. If c > 0 is not in 2πℤ, this follows from the formula, since 0 < c+2πk and |c−2πk| ≤ c+2πk for k ≥ 0. If c = 2πm, m ≥ 1, then m_c is 1 at k = −m and 0 elsewhere.

*Convolutions.* Let c_1,…,c_N ≥ 0 and M = m_{c_1}*…*m_{c_N} (for N = 0, M = 1 at 0 and 0 elsewhere).

(ii) *M(n) ≤ M(−n) for n ≥ 1.* Write m_{c_i} = s_i+r_i with s_i(k) = m_{c_i}(|k|) and r_i = m_{c_i}−s_i. By (i), s_i is nonnegative, even and nonincreasing on {0,1,2,…}, and r_i ≥ 0 vanishes on {0,1,2,…}. Expanding the product, M is a sum of terms S*R, where S is a convolution of some of the s_i and R a convolution of the r_i with the other indices (an empty convolution is the unit mass at 0). An even, summable function on ℤ that is nonincreasing on {0,1,2,…} is a sum of nonnegative multiples of indicator functions of the sets {−k,…,k}, and the convolution of two such indicator functions is again even and nonincreasing on {0,1,2,…}. So S has these properties. R ≥ 0 is supported on {k ≤ 0}. For n ≥ 1
  (S*R)(n)−(S*R)(−n) = Σ_{k≤0}R(k)[S(n−k)−S(−n−k)] ≤ 0,
because |n−k| = n+|k| ≥ |−n+|k|| = |−n−k|. This proves (ii).

(iii) *M(k) ≤ C(1+|k|)^{−2}* with C depending on c_1,…,c_N: if two nonnegative functions u, v on ℤ have this property, then so has u*v, because in Σ_ju(j)v(k−j) either |j| ≥ |k|/2 or |k−j| ≥ |k|/2.

*Conclusion of Step 2.* Apply this with c_i = rl_j over the j with l_j > 0: E e^{irX} = ∏φ_{rl_j}(q) = Σ_kM(k)e^{2πikq} for 0 ≤ q ≤ 1 (absolutely convergent Fourier series of a Lipschitz function, products correspond to convolutions). Since M is real, E sin rX = Σ_kM(k)sin(2πkq) = −Σ_{n≥1}u_nsin(2πnq) with u_n = M(−n)−M(n) ≥ 0 and u_n = O(n^{−2}). In the same way E sin rY = −Σ_{m≥1}v_msin(2πmq) with v_m ≥ 0, v_m = O(m^{−2}). Therefore
  I(r) = Σ_{n,m≥1}u_nv_mI_{nm}, I_{nm} = ∫_0^1sin(2πnq)sin(2πmq)dq/(q(1−q)).
(Exchange of sum and integral: |sin(2πnq)sin(2πmq)| ≤ min(1,2πnq,2πn(1−q)), so the integrals of the absolute values are at most 2∫_0^1min(1,2πnq)dq/q ≤ 2+2log(2πn), and Σu_nlog(2πn) < ∞.) Now 1/(q(1−q)) = 1/q+1/(1−q), and the product of the two sines does not change under q → 1−q. Hence
  I_{nm} = 2∫_0^1sin(2πnq)sin(2πmq)dq/q = ∫_0^1[(1−cos2π(n+m)q)−(1−cos2π(n−m)q)]dq/q = ∫_{2π|n−m|}^{2π(n+m)}(1−cos y)dy/y ≥ 0.
So I(r) ≥ 0, and the claim is proved. ∎(Step 2)

**Step 3: nonnegative coefficients.** *Claim: if l_j ≥ 0 for all j, then*
  J(l) = ∫_0^∞(1−∏_j(1+l_jr)e^{−l_jr})dr/r² ≤ √(π/2)|l|. (2.7)

In (2.3) put q = sin²α, 0 < α < π/2. Then q(1−q) = sin²α cos²α, dq = 2 sinα cosα dα, and S_q(l)/(sinα cosα) = −Σ_jl_jξ_j with ξ_j = −(η_j−q)/(sinα cosα). The ξ_j are independent and take the value −cot α with probability sin²α (η_j = 1) and tan α with probability cos²α (η_j = 0). So J(l) = ∫_0^{π/2}E|Σ_jl_jξ_j|dα, and by (2.4) and Tonelli's theorem
  J(l) = ∫_0^∞ [ (2/π)∫_0^{π/2}(1−Re∏_jΦ_{l_jr}(α))dα ] dr/r², Φ_u(α) = E e^{iuξ} = cos²α e^{iu tan α}+sin²α e^{−iu cot α}. (2.8)

For u ≥ 0 and z in the unit disc 𝔻, z ≠ 0, let
  F_u(z) = [ (1+z)²e^{−u(1−z)/(1+z)} − (1−z)²e^{−u(1+z)/(1−z)} ]/(4z).
The numerator is h(z)−h(−z) with h(z) = (1+z)²e^{−u(1−z)/(1+z)}, so it vanishes at z = 0, F_u extends holomorphically to 𝔻, and F_u(0) = h′(0)/2 = (1+u)e^{−u}, because h′(z)/h(z) = 2/(1+z)+2u/(1+z)² and h(0) = e^{−u}. For z ∈ 𝔻 the numbers (1−z)/(1+z) and (1+z)/(1−z) have positive real part. So the numerator is at most 8 in modulus, |F_u| ≤ 4 for ½ ≤ |z| < 1, and by the maximum principle |F_u| ≤ 4 in 𝔻. F_u extends continuously to the closed disc without the points ±1. For z = e^{2iα}, 0 < α < π/2, we have (1+z)²/(4z) = cos²α, (1−z)²/(4z) = −sin²α and (1−z)/(1+z) = −i tan α; hence F_u(e^{2iα}) = Φ_u(α). Also F_u(z̄) is the complex conjugate of F_u(z).

For fixed r put 𝒢(z) = ∏_jF_{l_jr}(z), a bounded holomorphic function on 𝔻, continuous up to the unit circle except at ±1. The mean value property on circles of radius R < 1 and dominated convergence for R → 1 give
  ∏_j(1+l_jr)e^{−l_jr} = 𝒢(0) = (1/2π)∫_{−π}^{π}𝒢(e^{iθ})dθ = (1/π)∫_0^πRe 𝒢(e^{iθ})dθ = (2/π)∫_0^{π/2}Re∏_jΦ_{l_jr}(α)dα.
Inserting this in (2.8) gives the equality in (2.7). For the inequality: the function u ↦ log(1+u)−u+u²/2 vanishes at u = 0 and has the derivative u²/(1+u) ≥ 0, so (1+u)e^{−u} ≥ e^{−u²/2} for u ≥ 0. Hence
  J(l) ≤ ∫_0^∞(1−e^{−|l|²r²/2})dr/r² = |l|∫_0^∞(1−e^{−s²/2})ds/s² = |l|∫_0^∞e^{−s²/2}ds = √(π/2)|l|
(integration by parts; for l = 0 everything is 0). Steps 2 and 3 give (2.2). ∎(Theorem 1)

---

## 3. Proof of Theorem 2

**3.1 The quartic form.** Fix g. Let m = E g, b = Tg and, with the function 𝐰(S) = max(1,|S|),
  v_∅ = m, v_S = ĝ(S)/|S| (S ≠ ∅), so ĝ(S) = 𝐰(S)v_S and b_j = Σ_{S∋j}v_Sw_S.
A+B denotes the symmetric difference of sets; w_Aw_B = w_{A+B}. Since |b|² = Σ_{A,B}|A∩B|v_Av_Bw_{A+B},
  E g⁴ = Σ𝐰(A)𝐰(B)𝐰(C)𝐰(D)v_Av_Bv_Cv_D, E|b|⁴ = Σ|A∩B||C∩D|v_Av_Bv_Cv_D,
where both sums are over all ordered quadruples of subsets of {1,…,n} with A+B+C+D = ∅. In the second sum we may replace the weight by its mean over the three ways to divide {A,B,C,D} into pairs. Put
  X(A,B,C,D) = 3𝐰(A)𝐰(B)𝐰(C)𝐰(D)−|A∩B||C∩D|−|A∩C||B∩D|−|A∩D||B∩C|, s = |A|+|B|+|C|+|D|.
The quadruple of four empty sets contributes m⁴ to E g⁴ and 0 to E|b|⁴. So, with Σ′ the sum over all quadruples as above except (∅,∅,∅,∅),
  F(g) := E g⁴−(E g)⁴−E|Tg|⁴ = ⅓Σ′X(A,B,C,D)v_Av_Bv_Cv_D. (3.1)
Replacing g by P_tg multiplies v_S by e^{−t|S|}. So for 𝓕(t) = F(P_tg)
  −¼𝓕′(0)+4𝓕(0) = ⅓Σ′(s/4+4)X(A,B,C,D)v_Av_Bv_Cv_D. (3.2)
*We shall show that (3.2) is a sum of squares.*

**3.2 The certificate.** To every unordered pair {A,B} of finite sets we attach vectors φ_{β,I}(A,B); β is one of ten names and I a tuple of distinct integers. Put a = |A|, b = |B|, p = |A∩B|, U = A+B. For i ∈ U let o(i) be the cardinality of that one of the sets A, B which does not contain i. Two elements of U are *together* if they lie in the same one of the sets A∖B, B∖A, and *apart* otherwise. All vectors that are not listed are 0.

(3.3) *If A ≠ ∅ and B ≠ ∅:*

| β | I | φ_{β,I}(A,B) |
|---|---|---|
| 0 | () | (ab−p, 0) |
| 1e | i ∈ A∩B | (ab−1, p−1, \|U\|) |
| 1o | i ∈ U | (ab, p, o(i)−p, 0) |
| 2oo | (i,j), i ≠ j in U | (o(i),0,0) if i, j are together; (0,1,0) if they are apart |
| 2oe | (i,j), i ∈ U, j ∈ A∩B | (1, o(i)) |
| 2ee | (i,j), i ≠ j in A∩B | (1, a+b) |
| 3ooo | (i,j,k), i<j<k in U, not all three together | (1,0,0), (0,1,0) or (0,0,1), if i, j or k, respectively, is apart from the other two |
| 3ooe | (i,j,k), i<j in U, k ∈ A∩B | (1,0) if i, j are together; (0,1) if they are apart |
| 3oee | (i,j,k), i ∈ U, j<k in A∩B | 1 |
| 3eee | (i,j,k), i<j<k in A∩B | 1 |

*If exactly one of A, B is empty and S is the other one:* φ_{0,()} = (0,|S|); φ_{1o,(i)} = (|S|,0,0,1) for i ∈ S; φ_{2oo,(i,j)} = (0,0,1) for i ≠ j in S. *If A = B = ∅:* all vectors are 0.

The matrices:
  G_0 = (1/48)[44, 40; 40, 79], G_1e = (1/48)[48, −22, −43; −22, 852, 123; −43, 123, 56],
  G_1o = (1/288)[216, 573, 93, 339; 573, 2040, 411, 864; 93, 411, 98, 144; 339, 864, 144, 576],
  G_2oo = (1/288)[480, 201, 480; 201, 88, 192; 480, 192, 576], G_2oe = (1/3)[12, −6; −6, 8], G_2ee = (1/6)[109, −18; −18, 6],
  G_3ooo = (1/72)[221, −108, −108; −108, 221, −108; −108, −108, 221], G_3ooe = (1/8)[5, 0; 0, 44], G_3oee = 19/3, G_3eee = 1
(rows separated by semicolons). They are symmetric and positive definite: their leading principal minors are
 G_0: 11/12, 469/576; G_1e: 1, 10103/576, 24281/13824; G_1o: 3/4, 12479/9216, 18865/663552, 693923/254803968;
 G_2oo: 5/3, 613/27648, 239/41472; G_2oe: 4, 20/3; G_2ee: 109/6, 55/6; G_3ooo: 221/72, 37177/5184, 541205/373248; G_3ooe: 5/8, 55/16.

For sets with A+B = C+D let
  K(A,B;C,D) = Σ_βΣ_I⟨φ_{β,I}(A,B), G_βφ_{β,I}(C,D)⟩.

**Proposition.** *For every g: Ω → ℝ*
  −¼𝓕′(0)+4𝓕(0) = Σ_{U⊂{1,…,n}}Σ_βΣ_I⟨Φ_{β,I,U}, G_βΦ_{β,I,U}⟩ ≥ 0, Φ_{β,I,U} = Σ_{(A,B): A+B=U}v_Av_Bφ_{β,I}(A,B) (3.4)
*(ordered pairs (A,B)).* This follows from the next lemma.

**Lemma 3.1.** *For all finite sets A, B, C, D with A+B+C+D = ∅, not all four empty,*
  (s/4+4)·X(A,B,C,D) = K(A,B;C,D)+K(A,C;B,D)+K(A,D;B,C). (3.5)

*Lemma 3.1 implies (3.4).* The set of quadruples in Σ′ and the product v_Av_Bv_Cv_D are invariant under permutations of A, B, C, D. So the three terms on the right of (3.5) contribute equally to (3.2), and (3.2) equals Σ′K(A,B;C,D)v_Av_Bv_Cv_D. The quadruple (∅,∅,∅,∅) may be added, since K(∅,∅;∅,∅) = 0. Order the quadruples by U = A+B = C+D: this is (3.4). Each term is ≥ 0 because G_β is positive definite.

**3.3 Proof of Lemma 3.1.** Every element of A∪B∪C∪D lies in exactly two or in all four of the sets. Let n_AB be the number of elements lying in A and B only, and so on for the six pairs, and let e be the number of elements lying in all four sets. Then |A| = n_AB+n_AC+n_AD+e, |A∩B| = n_AB+e, etc., and A+B = C+D = U is the union of the four regions AC, AD, BC, BD. Both sides of (3.5) are functions of the seven numbers n_AB, n_CD, n_AC, n_BD, n_AD, n_BC, e:

*(a) No empty set.* Put a, b, c, d = |A|, |B|, |C|, |D|, p = n_AB+e = |A∩B|, q = n_CD+e = |C∩D|, u = |U|. For R ∈ {AC, AD, BC, BD} let m_R = n_R, let o_R be the cardinality of that one of A, B that does not contain R (b, b, a, a), and o′_R the cardinality of that one of C, D that does not contain R (d, c, d, c). A vector φ_{β,I}(A,B) and a vector φ_{β,I}(C,D) with the same I are both nonzero only if the entries of I that must belong to A∩B and to C∩D belong to all four sets. Hence
  K(A,B;C,D) = ⟨(ab−p,0),G_0(cd−q,0)⟩ + e⟨(ab−1,p−1,u),G_1e(cd−1,q−1,u)⟩
   + Σ_Rm_R⟨(ab,p,o_R−p,0),G_1o(cd,q,o′_R−q,0)⟩ + eΣ_Rm_R⟨(1,o_R),G_2oe(1,o′_R)⟩
   + Σ_{R,R′}m_R(m_{R′}−δ_{RR′})[⟨θ,G_2ooθ′⟩+½e⟨τ,G_3ooeτ′⟩] + e(e−1)⟨(1,a+b),G_2ee(1,c+d)⟩
   + (1/6)Σ_{R,R′,R″}m_R(m_{R′}−δ_{RR′})(m_{R″}−δ_{RR″}−δ_{R′R″})⟨ε,G_3oooε′⟩ + (19/6)u e(e−1) + (1/6)e(e−1)(e−2), (3.6)
where θ = (o_R,0,0), τ = (1,0) if R, R′ lie in the same one of A, B, and θ = (0,1,0), τ = (0,1) otherwise; θ′, τ′ are defined in the same way with C, D and o′_R; ε ∈ {(1,0,0),(0,1,0),(0,0,1),0} marks which of R, R′, R″ lies alone in one of A, B (ε = 0 if all three lie in the same one), and ε′ is the same for C, D. (Ordered pairs and triples of distinct elements are counted by the products of the m's; the factors ½ and 1/6 pass from ordered to unordered index sets. This is allowed because the terms for 3ooe are symmetric in i, j, and the terms for 3ooo do not change if i, j, k are permuted: G_3ooo has equal diagonal entries and equal off-diagonal entries.) K(A,C;B,D) and K(A,D;B,C) are obtained by renaming the sets. So both sides of (3.5) are polynomials in the seven numbers. *These two polynomials are identical* (degree 5, 572 monomials): `code_A/verify_polynomials.py` expands them in exact rational arithmetic.

*(b) Exactly one empty set.* Both sides of (3.5) are symmetric in the four sets, so let A = ∅. Then n_AB = n_AC = n_AD = e = 0, b = n_BC+n_BD, c = n_BC+n_CD, d = n_BD+n_CD, B = C+D, X = 3bcd, and the table gives, with q = n_CD,
  K(∅,B;C,D) = ⟨(0,b),G_0(cd−q,0)⟩ + n_BC⟨(b,0,0,1),G_1o(cd,q,d−q,0)⟩ + n_BD⟨(b,0,0,1),G_1o(cd,q,c−q,0)⟩
   + n_BC(n_BC−1)⟨(0,0,1),G_2oo(d,0,0)⟩ + n_BD(n_BD−1)⟨(0,0,1),G_2oo(c,0,0)⟩ + 2n_BCn_BD⟨(0,0,1),G_2oo(0,1,0)⟩, (3.7)
and K(∅,C;B,D), K(∅,D;B,C) by renaming. Again both sides of (3.5) are the same polynomial in n_BC, n_BD, n_CD (same program).

*(c) Exactly two empty sets,* say A = D = ∅; then B = C = S ≠ ∅; put σ = |S|. The left side of (3.5) is (σ/2+4)·3σ² = (3/2)σ³+12σ². On the right, K(∅,∅;S,S) = 0 and
  2K(∅,S;∅,S) = 2[ (79/48)σ² + σ((216/288)σ²+2(339/288)σ+576/288) + σ(σ−1)(576/288) ] = (3/2)σ³+12σ².

*(d)* Three empty sets are impossible. ∎(Lemma 3.1)

**3.4 End of the proof of Theorem 2.** (3.4) holds for every g, in particular for P_tg instead of g; so −¼𝓕′(t)+4𝓕(t) ≥ 0 for all t ≥ 0 (the semigroup property P_{t+t′} = P_tP_{t′} shows that the derivative of t′ ↦ F(P_{t′}P_tg) at t′ = 0 is 𝓕′(t)). Hence (e^{−16t}𝓕(t))′ = −4e^{−16t}(−¼𝓕′(t)+4𝓕(t)) ≤ 0. 𝓕 is bounded on [0,∞), because by (3.1) it is a finite linear combination of the functions e^{−ts}, s ≥ 0. So F(g) = 𝓕(0) ≥ lim_{t→∞}e^{−16t}𝓕(t) = 0. ∎(Theorem 2)

---

## 4. The dual inequality for q ≥ 4

**Proposition 4.1.** *Let κ = √(π/2). For all q ≥ 4, all n and all g: Ω → ℝ*
  |E g|^q + κ^{−(q−4)}E|Tg|^q ≤ E|g|^q.

**Proof.** For q = 4 this is Theorem 2. Let q > 4. For λ > 0 let g_1 = max(−λ,min(g,λ)) and g_0 = g−g_1. Then |g_1| ≤ λ and |g_0| = (|g|−λ)_+. By linearity of T and Theorem 1, |E g| ≤ |E g_0|+λ and |Tg| ≤ |Tg_0|+κλ on Ω. So (|E g|−λ)_+ ≤ |E g_0| and (|Tg|−κλ)_+ ≤ |Tg_0|, and Theorem 2 for g_0 gives
  (|E g|−λ)_+⁴ + E(|Tg|−κλ)_+⁴ ≤ E(|g|−λ)_+⁴ for every λ > 0. (4.1)
For y ≥ 0 and μ > 0 the substitution λ = yθ/μ gives ∫_0^∞(y−μλ)_+⁴λ^{q−5}dλ = B·μ^{−(q−4)}y^q with B = ∫_0^1(1−θ)⁴θ^{q−5}dθ ∈ (0,∞), because q > 4. Multiply (4.1) by λ^{q−5}, integrate over λ ∈ (0,∞) and divide by B. ∎

---

## 5. Proof of Theorem 3

**Duality identity.** For f, ψ: Ω → ℝ, by (1.1) and Parseval,
  E fψ = (E f)(E ψ) + E ∇f·Tψ, (5.1)
because E ∇f·Tψ = Σ_jΣ_{S∋j}f̂(S)ψ̂(S)/|S| = Σ_{S≠∅}f̂(S)ψ̂(S).

**The inequality for p = 1.** Let ψ = sgn f (0 where f = 0). Then E|f| = (E f)(E ψ)+E∇f·Tψ ≤ |E f|+κE|∇f|, by Theorem 1. This is the claim, as (4−3)/2 = 1/2.

**The inequality for 1 < p ≤ 4/3.** Let f ≠ 0, q = p/(p−1) ≥ 4 and ψ = |f|^{p−2}f (0 where f = 0). Then fψ = |f|^p = |ψ|^q. Put γ = (q−4)/q ≥ 0. By (5.1) and Hölder's inequality on the disjoint union of Ω and one point of mass 1,
  E|f|^p ≤ |E f||E ψ|+E(κ^γ|∇f|)(κ^{−γ}|Tψ|) ≤ (|E f|^p+κ^{γp}E|∇f|^p)^{1/p}(|E ψ|^q+κ^{−(q−4)}E|Tψ|^q)^{1/q}.
By Proposition 4.1 the last factor is at most (E|ψ|^q)^{1/q} = (E|f|^p)^{1/q}. Divide by (E|f|^p)^{1/q} > 0 and raise to the power p:
  E|f|^p ≤ |E f|^p+κ^{γp}E|∇f|^p.
Finally γp = (q−4)p/q = (q−4)(p−1) = p−4(p−1) = 4−3p, since q(p−1) = p. As κ = (π/2)^{1/2}, this is the claim.

**The constants.** The inequality gives c_p ≥ (2/π)^{(4−3p)/2}. Applying the inequality with c_p to f−E f gives T_p ≥ c_p. For f = x_1, E f = 0 and |f| = |∇f| = 1, so T_p ≤ 1. For p = 4/3 the lower bound is 1, so c_{4/3} = T_{4/3} = 1.

*p = 1.* The lower bound is √(2/π), so we need T_1 ≤ √(2/π). Let h ∈ C^∞(ℝ) be odd and nondecreasing with h = 1 on [1,∞), let ε > 0 and h_ε(y) = h(y/ε). On {−1,1}^n consider f = h_ε(Σ), Σ = n^{−1/2}Σ_jx_j. By Taylor's formula with step 2x_jn^{−1/2}, D_jf = x_jn^{−1/2}h_ε′(Σ)+R_j with |R_j| ≤ max|h_ε″|/n. So | |∇f|−|h_ε′(Σ)| | ≤ max|h_ε″|·n^{−1/2}. By the central limit theorem, for a standard Gaussian variable G and n → ∞, E|∇f| → E h_ε′(G) ≤ (2π)^{−1/2}∫h_ε′ = 2(2π)^{−1/2} = √(2/π), and E|f−E f| = E|f| → E|h_ε(G)| ≥ P(|G| ≥ ε) (E f = 0 because h is odd). Hence T_1 ≤ √(2/π)/P(|G| ≥ ε) for every ε > 0, so T_1 ≤ √(2/π).

*p ↓ 1.* c_p ≥ (2/π)^{(4−3p)/2} → √(2/π). For every fixed nonconstant f, T_p ≤ E|∇f|^p/E|f−E f|^p, and the right side is continuous in p; so lim sup_{p↓1}T_p ≤ inf_fE|∇f|/E|f−E f| = T_1 = √(2/π). Since c_p ≤ T_p, both tend to √(2/π). ∎(Theorem 3)

---

## 6. Edge cases and sanity checks

1. *n = 1.* f = α+βx: E|f|^p−|α|^p ≤ |β|^p for 1 ≤ p ≤ 2 is stronger than Theorem 3; for g = α+βx, Tg = β and Theorem 2 is α⁴+β⁴ ≤ α⁴+6α²β²+β⁴.
2. *Functions with values where f = 0 or g = 0:* ψ is defined as 0 there; nothing is divided by f.
3. *Theorem 1, l = (1,…,1)/√n:* (2.7) gives J(l) = ∫_0^∞(1−(1+r/√n)^ne^{−r√n})dr/r², which tends to √(π/2) = 1.2533… as n → ∞; values 1 (n = 1), 1.0607 (n = 2), 1.0906 (n = 3). For n = 1, J(1) = ∫_0^∞(1−(1+r)e^{−r})dr/r² = 1, and indeed |Tg| = |β| ≤ max|α±β|.
4. *Exponents:* the function p ↦ (2/π)^{(4−3p)/2} increases from 0.7979 at p = 1 to 1 at p = 4/3; at p = 1.1 it is 0.854, at p = 1.2 it is 0.914. This is consistent with item (4) of the sheet (T_p < 1 for 1 ≤ p ≤ 1.1122).
5. *Code* (`code_A/`): `verify_polynomials.py` (output `verify_polynomials.out`): positivity of the ten matrices by Sylvester's criterion and the polynomial identity (3.5) in the cases (a), (b), (c), with integers and rational numbers only. `verify_direct.py` (output `verify_direct.out`): for 472 random integer-valued functions on {−1,1}^n, n ≤ 4, the two sides of (3.4) were computed from the definitions (left side pointwise on the cube, right side from table (3.3)); they agree exactly; Theorems 1–3 are not violated. The second script is a check of the transcription, not part of the proof.

---

## 7. Match with the sheet

*Verbatim question of N207:* "To the best of our knowledge, the constants c_p, T_p are unknown for p ∈ [1,2)."; the sheet asks: "Determine c_p and T_p for 1 ≤ p < 2."
- The normalization is that of (41) and (42) of the source (constants in front of p-th powers, gradient |∇f|² = Σ(D_jf)² with the factor ½ in D_j).
- *Answered here:* the values at p = 1 (√(2/π)) and at p = 4/3 (1), and for 1 < p < 4/3 the two-sided bound (2/π)^{(4−3p)/2} ≤ c_p ≤ T_p ≤ 1. It improves the bound (2/π)^{4−3p} on the sheet by a square root and has the correct limit at p = 1. The sheet already has c_p = T_p = 1 for 4/3 ≤ p ≤ 2.
- *Open:* c_p and T_p for 1 < p < 4/3, in particular whether they are equal, and where they become 1.
- For N206 (p = 1): Section 2 is a complete proof of c_1 = T_1 = √(2/π).

## 8. Novelty and credit

- **Theorem 1** is due to B.-X. Han and Y.-H. Wang (arXiv:2611.09620, 6 November 2026, Theorems 4.5 and 5.2 with Proposition 3.2) and, independently, to T. S. Tomar (preprint, DOI 10.5281/zenodo.23524863, October 2026); both are unrefereed. The proof above follows them (representation of the gradient by biased signs, positivity of Fourier coefficients in q, formula (2.7)); all steps are written out here, and Step 3 uses the mean value property instead of Hurwitz' identity.
- **Theorem 2** is a result of this project (`targets/cube-poincare-duality/constructor_A.md`, audited there; the ten matrices are taken from that file). The verification program of this folder was written anew: it expands the identity symbolically and does not use evaluation at points.
- **Theorem 3 for 1 < p < 4/3** with the constant (π/2)^{4−3p} is item (5) of the sheet; the better constant comes from Theorem 1. The truncation argument of Section 4 is Marcinkiewicz' classical one.
- *Searches (21 December 2026; numbers of hits in brackets):* arXiv: L¹/L^p Poincaré inequality and Pisier's inequality [10], Gaussian Poincaré, Bernstein and Riesz inequalities since 10 December [6], sharp or dimension-free constants since 12 December [12]; all arXiv submissions of 8–19 December in 24 categories, screened by title and abstract; web search with 11 phrasings (among them Riesz transforms on the cube, p-Laplacian ground states, Beckner-type inequalities). No bound for 1 < p < 4/3 other than the one on the sheet was found. Relevant: S. G. Bobkov, B. Volzone, Electron. J. Probab. 29 (2024), DOI 10.1214/24-EJP1104 (the Gaussian constants are unknown except for p = 1, 2).

## 9. What an auditor should attack hardest

1. Step 2 of Section 2: the sign of the Fourier coefficients (ii), the case c ∈ 2πℤ, the exchange of sum and integral.
2. Step 3 of Section 2: the correspondence F_u(e^{2iα}) = Φ_u(α) and the behaviour near z = ±1.
3. Lemma 3.1: the passage from table (3.3) to (3.6) (which index tuples contribute), and the program. An auditor should write his own program from table (3.3).
4. Section 5: the exponents γp = 4−3p.

## 10. Proposed sheet text (LaTeX, replaces item (5) of the section "Our progress" of N207)

```latex
\item[(5)] \emph{A lower bound for $1\le p<\frac43$.} For all $1\le p\le\frac43$, all $n\ge1$ and all $f:\{-1,1\}^n\to\R$,
\[
\E|f|^p-|\E f|^p\le\Bigl(\frac\pi2\Bigr)^{(4-3p)/2}\,\E|\nabla f|^p .
\]
Hence $(2/\pi)^{(4-3p)/2}\le c_p\le T_p\le1$. The bound is attained at both ends: $c_1=T_1=\sqrt{2/\pi}$ and
$c_{4/3}=T_{4/3}=1$; in particular $c_p,T_p\to\sqrt{2/\pi}$ as $p\downarrow1$. \emph{Proof in brief.} By \cite{HW,Tom},
$\|Tg\|_\infty\le\sqrt{\pi/2}\,\|g\|_\infty$ (a complete proof is in our report). Let $q>4$, $\lambda>0$ and $g=g_0+g_1$, where $g_1$ is $g$ cut
off at the heights $\pm\lambda$. Then (2) with $q=4$ for $g_0$ gives
$(|\E g|-\lambda)_+^4+\E(|Tg|-\sqrt{\pi/2}\,\lambda)_+^4\le\E(|g|-\lambda)_+^4$. Multiply by $\lambda^{q-5}$ and integrate over $\lambda>0$:
$|\E g|^q+(\frac2\pi)^{(q-4)/2}\,\E|Tg|^q\le\E|g|^q$ for all $q\ge4$; the argument in (a) gives the claim, since
$(q-4)(p-1)=4-3p$ for $q=p/(p-1)$.
```

References for the sheet (both already in its bibliography): B.-X. Han, Y.-H. Wang, *Fourier positivity and sharp Poincaré inequalities on graphs*, arXiv:2611.09620 (6 November 2026); T. S. Tomar, *The L¹ Poincaré constant of the Hamming cube*, preprint, DOI 10.5281/zenodo.23524863.

---

## Errata after the audit (22 December 2026; no statement and no proof changes)

The text above is the audited version (md5 95976eac8cf6c833acd508580ac44843). The corrections F1–F3 of `audit_hostile_A.md`:

- **F1 (Sections 7 and 8, status of the sheet).** On 21 December 2026 the bound of Theorem 3 was already on the sheet N207 (its former item (6), a corollary resting on two preprints) and in Remark 7.2 of `paper/cube-poincare-duality`. In Section 7, "It improves the bound (2/π)^{4−3p} on the sheet by a square root", and in Section 8, "with the constant (π/2)^{4−3p} is item (5) of the sheet; the better constant comes from Theorem 1", read: "Theorem 3 was on the sheet as a corollary; here it gets a proof that does not rest on the two preprints."
- **F2 (Section 8, credit for Theorem 1).** (a) The first public proof is Tomar's (21 October 2026); the proof of Han and Wang (6 November 2026) is independent. (b) Step 3 of Section 2 is Tomar's proof (Lemmas 3.3–3.5 and Theorem 3.6 of version 4, DOI 10.5281/zenodo.24644680): the same function on the disc, the same bound 4, the same limit R → 1. The words "Step 3 uses the mean value property instead of Hurwitz' identity" describe only the difference from Han–Wang. The bound for T itself is in his Appendix A; in Han–Wang it follows from Proposition 3.2, Example 3.3 and Theorem 5.2.
  (c) The representation of ∇P_t by biased signs is Lemma 2.1 of Ivanisvili–van Handel–Volberg, Ann. of Math. 192 (2020), 665–678; the dual approach is in Ivanisvili–Li–van Handel–Volberg, arXiv:1811.05584.
- **F3 (Section 10).** The sheet text there is replaced by the text in Section 5 of `audit_hostile_A.md`; it takes the place of the former items (5) and (6).
