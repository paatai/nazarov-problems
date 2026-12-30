Curated by Paata Ivanisvili

# N028, one weight, fourth part: dimension n = 2, m = 2, all sparse families, p < 2

Role: constructor A, folder `targets/sparse-information-loss-5`. Continues `constructor_A.md` ([A]) and `constructor_A2.md` ([A2]).

**Status (29 December 2026, 23:05 PT, not changed after this time): Theorems 5, 6, Corollary 2, Proposition 5: [proved] (one step, Lemma 4, by exact computer arithmetic), not audited.** Open: the other pairs (n,m), n ≥ 2, for families that are not porous (Section 9).

## 1. Claims

[A2, Theorem 2] settles (M2) with equal weights for n = 1. For n ≥ 2 and p < 2 the pairs with mp < 2+p′ are known only for porous families [A2, Theorem 3]. Here the porosity is removed for n = m = 2. The method is a criterion for all n, m (Proposition 5): a finite system of matrix inequalities in one angle. For n = m = 2 we solve the system with polynomials that have integer coefficients.

**Setting.** As in [A, Section 1]: n ≥ 1, m ≥ 2, 1 < p < ∞, r = mp, r′ = r/(r−1), p′ = p/(p−1), w ∈ A_{mp}(ℝⁿ), σ = w^{−1/(r−1)}, [w] = [w]_{A_r}. R_j^{(i)} are the components of the m-linear Riesz transforms, kernel (x_j−y_{i,j})|(x−y_1,…,x−y_m)|^{−mn−1}; N_2(w) = max_{i,j}‖R_j^{(i)}‖_{L^r(w)×…×L^r(w)→L^p(w)}; T(f) = (R_1^{(1)}(f,…,f),…,R_n^{(1)}(f,…,f)). For a cube I let I^* be the cube with the same centre and twice the side; ⟨f⟩_I is the mean.

> **Theorem 5 (bilinear L log L theorem in the plane).** Let n = m = 2. Let I be a square, f ≥ 0 bounded, f = 0 outside I^*. Then
> ∫_If log(e+f/⟨f⟩_{I^*})dx ≤ C(∫_{I^*}|T(f)|^{1/2}dx+∫_{I^*}f dx) with an absolute constant C.

> **Corollary 2 (packing).** Let n = m = 2, 1 < p < ∞, w ∈ A_{2p}. For every finite ½-thin family 𝒮 of dyadic squares and every dyadic Q: Σ_{R∈𝒮,R⊂Q}σ(R) ≤ C max_j‖R_j^{(1)}‖^{1/2}σ(Q), C = C(p).

> **Theorem 6 ((M2), n = m = 2, p < 2).** Let n = m = 2, 1 < p < 2,
> γ = max(1/(2p+p′),1/(5p−2)), β = 1+max(1/(1+p′),1/4).
> For all w ∈ A_{2p} and all Λ-Carleson families 𝒮: ‖A_{𝒮,2}‖ ≤ C[w]^γN_2(w) and ‖A_{𝒮,2}‖ ≤ CN_2(w)^β, C = C(p,Λ).

By the examples of [A] (Theorem 2(b), (7.1), (7.11), valid for all n) neither γ nor β can be replaced by a smaller number.

> **Proposition 5 (criterion, all n ≥ 1, m ≥ 2).** If there is a certificate for (n,m) in the sense of Section 3, then the statements of Theorem 5, Corollary 2 and Theorem 6 hold for (n,m), with |T(f)|^{1/m}, ‖·‖^{1/m} and the numbers γ = max(1/(mp+p′),1/(2mp+p−2)), β = 1+max(1/(m−1+p′),1/(2m)).

---

## 2. The extension and its data at one point (all n ≥ 1, m ≥ 2)

Let f ≥ 0 be bounded with bounded support, f ≢ 0; q = 1/m. C, c > 0 depend only on n, m. ∇ and Δ are taken in x ∈ ℝⁿ, t > 0,
 U(x,t) = ∫Πf(y_i)ρ^{−mn+1}dy, ρ² = t²+Σ_{i=1}^m|x−y_i|², P = −∂_tU, V = −∇U ∈ ℝⁿ, Q = (∂_t²+Δ)U, S = −∂_tQ,
 F = (P,V) ∈ ℝ^{1+n}, D = DV (matrix ∂_jV_i, symmetric), p(x,t) = c_n∫f(y)t(t²+|x−y|²)^{−(n+1)/2}dy (Poisson extension of f).
Then ∂_tV = ∇P, ∂_tP+div V = −Q. (2.1)
We write |DF|² = (∂_tP)²+|∇P|²+|D|².

**The heat formula.** Let u(x,s) = e^{sΔ}f(x) = (4πs)^{−n/2}∫f(y)e^{−|x−y|²/(4s)}dy, g(t,s) = s^{−1/2}e^{−t²/(4s)}, k(t,s) = −∂_tg = ½ts^{−3/2}e^{−t²/(4s)}. With a constant c_0 = c_0(n,m) > 0
 U = c_0∫_0^∞g u^mds, P = c_0∫_0^∞k u^mds, V = −c_0∫_0^∞g∇(u^m)ds, (2.2)
because ρ^{−mn+1} = c∫_0^∞s^{−(mn+1)/2}e^{−ρ²/(4s)}ds. As ∂_t²g = ∂_sg and ∂_su = Δu, integration by parts in s (gu^m → 0 for s → 0 and s → ∞) gives
 Q = c_0∫_0^∞g(Δ−∂_s)(u^m)ds = c_0m(m−1)∫_0^∞g u^{m−2}|∇u|²ds, S = c_0m(m−1)∫_0^∞k u^{m−2}|∇u|²ds. (2.3)

**Lemma 1.** *For x ∈ ℝⁿ, t > 0:* (a) P > 0, Q ≥ 0. (b) |DF|+Q ≤ CP/t, |∇p|+|∂_tp| ≤ Cp/t. (c) p ≤ CP^{1/m} ≤ C|F|^{1/m}. (d) |F|^{1/m} ≤ C∫f(y)(t+|x−y|)^{−n}dy.
Proof. (a) (2.3). (b) P = (mn−1)∫Πf(y_i)tρ^{−mn−1}dy, V = (mn−1)∫Πf(y_i)Σ_i(x−y_i)ρ^{−mn−1}dy. The first derivatives of tρ^{−mn−1} and (x−y_i)ρ^{−mn−1} are at most Cρ^{−mn−1} = Ct^{−1}·tρ^{−mn−1}; Q = −∂_tP−div V. The proof for p is the same. (c) Let R ≥ t. If |x−y_i| ≤ R for all i, then ρ² ≤ (m+1)R². So P ≥ ctR^{−mn−1}(∫_{|x−y|≤R}f)^m, that is ∫_{|x−y|≤R}f ≤ C(P/t)^{1/m}R^{n+1/m}. With R = 2^kt,
 p ≤ CΣ_{k≥0}t^{−n}2^{−k(n+1)}∫_{|x−y|≤2^kt}f ≤ CΣ_kt^{−n}2^{−k(n+1)}(P/t)^{1/m}(2^kt)^{n+1/m} = CP^{1/m}Σ_k2^{−k(1−1/m)} ≤ CP^{1/m}.
(d) |F| ≤ C∫Πf(y_i)ρ^{−mn}dy and ρ ≥ c max_i(t+|x−y_i|) ≥ cΠ_i(t+|x−y_i|)^{1/m}. ∎

**Normalized data.** At a point (x,t) put
 T = t∂_tP/P, 𝐩 = t∇P/P ∈ ℝⁿ, 𝐃 = tD/P, κ = tQ/P, 𝐒 = t²S/P. By (2.1) κ = −T−tr 𝐃. (2.4)

**Lemma 2.** *At every point:* (a) T < 1, κ ≥ 0. (b) 𝐃_{ee} := 𝐃e·e ≤ m for every unit vector e. (c) qκ/(1−q) ≤ mn+T. (d) 𝐒 ≥ (1−q)|𝐩|².
Proof. Let E be the mean with respect to the probability measure with the density c_0k(t,s)u(x,s)^m/P(x,t) on (0,∞), and b(s) = m∇u(x,s)/u(x,s) ∈ ℝⁿ.
 (a) ∂_tk = k(1/t−t/(2s)); so T = 1−t²E[1/(2s)] < 1. κ ≥ 0 by Lemma 1(a).
 (d) ∇(u^m) = u^mb gives 𝐩 = tE b. By (2.3) S = P(1−q)E|b|², because m(m−1)u^{m−2}|∇u|² = (1−q)u^m|b|². So 𝐒 = (1−q)t²E|b|² ≥ (1−q)|tE b|².
 (b), (c) As g = (2s/t)k, (2.3) gives κ = (1−q)tr Γ with the matrix Γ = E[2s b⊗b] ⪰ 0, and D = −c_0∫g D²(u^m)ds gives 𝐃 = −E[2s u^{−m}D²(u^m)]. Now u^{−m}D²(u^m) = b⊗b+m D²log u and
 D²log u = −(2s)^{−1}Id+(4s²)^{−1}Cov_s,
where Cov_s ⪰ 0 is the covariance matrix of y with respect to the probability density ∝ f(y)e^{−|x−y|²/(4s)}. (Indeed ∇log u = (2s)^{−1}(E_sy−x), and the derivative of E_sy with respect to x is (2s)^{−1}Cov_s.) Hence
 𝐃 = m Id−Γ−𝒞, 𝒞 = E[(m/(2s))Cov_s] ⪰ 0. (2.5)
This gives (b). The trace of (2.5) and (2.4) give −T−κ = mn−κ/(1−q)−tr 𝒞, so 0 ≤ tr 𝒞 = mn+T−qκ/(1−q). ∎

---

## 3. The pointwise identity, certificates, and two area integrals (all n ≥ 1, m ≥ 2)

Let φ, ψ, η be polynomials in one variable and, for (P,V) ∈ ℝ^{1+n}∖{0},
 Φ = |F|^qφ(P/|F|), Ψ = |F|^{q−2}ψ(P/|F|), h = |F|^{q−1}η(P/|F|), |F|² = P²+|V|². (3.1)
These are smooth functions of (P,V) ≠ 0, homogeneous of degree q, q−2, q−1, and they depend only on P and ϱ = |V|. Subscripts P, V denote derivatives (Φ_V ∈ ℝⁿ, Φ_{VV} a symmetric matrix). Along F = F(x,t) and for a number s ∈ [0,t] put
 I_s = Φ_PQ−h(Q−sS)−sQ(h_P∂_tP+h_V·∇P)
  +s{Φ_{PP}(|∇P|²−∂_tP div V)+Φ_{VV}:(∇P⊗∇P−∂_tP D)+Φ_{PV}·(D∇P−div V ∇P)−Ψ((div V)²−|D|²)−∇(Ψ(F))·(V div V−DV)}. (3.2)

**Lemma 3.** *Let ε > 0 and s = t−ε. For t > ε,*
 I_s = −∂_t(Φ(F))+∂_t(s(X_0−Qh))+div(s(Y−X)),
*X_0 = Φ_V·∇P−Φ_P div V, X = ∂_tP Φ_V−Φ_P∇P, Y = −Ψ(V div V−DV).*
Proof. By (2.1) −∂_tΦ(F) = −Φ_P∂_tP−Φ_V·∇P = Φ_PQ−X_0. As ∂_ts = 1, −∂_tΦ(F)+∂_t(sX_0)−div(sX) = Φ_PQ+s(∂_tX_0−div X), and
 ∂_tX_0−div X = ∂_t(Φ_V)·∇P−∂_t(Φ_P)div V−∂_tP div(Φ_V)+∇(Φ_P)·∇P
(the terms Φ_V·∇∂_tP and Φ_PΔP cancel, since ∂_tdiv V = ΔP). Insert ∂_t(Φ_V) = Φ_{PV}∂_tP+Φ_{VV}∇P, ∂_t(Φ_P) = Φ_{PP}∂_tP+Φ_{PV}·∇P, div(Φ_V) = Φ_{PV}·∇P+Φ_{VV}:D, ∇(Φ_P) = Φ_{PP}∇P+DΦ_{PV}: the result is the sum of the first three terms in {…}. Next, V = −∇U is a gradient; so DV = ½∇|V|², ΔV = ∇div V and div(V div V−DV) = (div V)²−|D|². This gives div Y = −Ψ((div V)²−|D|²)−∇(Ψ(F))·(V div V−DV). Finally −∂_t(sQh) = −Qh+sSh−sQ(h_P∂_tP+h_V·∇P). ∎

**The form in a frame.** At a point with V ≠ 0 let e_1 = V/|V|, e_1,…,e_n an orthonormal basis, ∂_jP = ∇P·e_j, D_{ij} = De_i·e_j. Since Φ_{VV} = Φ_{ϱϱ}e_1⊗e_1+(Φ_ϱ/ϱ)(Id−e_1⊗e_1), Φ_{PV} = Φ_{Pϱ}e_1, and ∇(Ψ(F)) = Ψ_P∇P+Ψ_ϱDe_1, the bracket {…} in (3.2) is
 A((∂_1P)²−D_{11}∂_tP)+BΣ_{j≥2}((∂_jP)²−D_{jj}∂_tP)+EΣ_{j≥2}(∂_jP D_{1j}−∂_1P D_{jj})−b_1Σ_{j≥2}(D_{11}D_{jj}−D_{1j}²)−ΨΣ_{i,j≥2}(D_{ii}D_{jj}−D_{ij}²),
 A = Φ_{PP}+Φ_{ϱϱ}, B = Φ_{PP}+Φ_ϱ/ϱ, E = Φ_{Pϱ}+ϱΨ_P, b_1 = 2Ψ+ϱΨ_ϱ. (3.3)

**Definition.** (Φ,Ψ,h) is a *certificate for (n,m)*, if there is ε_0 > 0 such that for all f as in Section 2 and all x ∈ ℝⁿ, t > 0
 Φ_P−h ≥ ε_0|F|^{q−1}, I_t ≥ ε_0(|F|^{q−1}Q+t|F|^{q−2}|DF|²). (3.4)

If (3.4) holds, then for all 0 ≤ s ≤ t
 I_s ≥ ε_0(|F|^{q−1}Q+s|F|^{q−2}|DF|²), (3.5)
because I_s is affine in s with I_0 = (Φ_P−h)Q, so that I_s = (s/t)I_t+(1−s/t)(Φ_P−h)Q, and Q ≥ 0.

**The domain.** Let I = (−1,1)ⁿ, I^* = (−2,2)ⁿ, ∫f = 1, f = 0 outside I^*. For t = 2 and x ∈ I^* we have p, P ≥ c and |F| ≤ C. By Lemma 1(d) and ∫p(x,t)dx = 1
 ∫_{I^*}∫_0^2(|F|^{1/m}+p log(e/t))dtdx ≤ C∫_0^2(1+log(e/t))dt ≤ C.
So for i = 1,…,n there are a_i^− ∈ (−2,−1), a_i^+ ∈ (1,2) such that the integral of |F|^{1/m}+p log(e/t) over {x ∈ I^*: x_i = a_i^±}×(0,2) is ≤ C. Let J = Π_i(a_i^−,a_i^+), so I ⊂ J ⊂ I^*. Let 0 < ε < 1, Ω = J×(ε,2), s = t−ε, and ∂′Ω = ∂Ω without the lower side J×{ε}. Then
 ∮_{∂′Ω}(|F|^{1/m}+p)+∮_{lateral sides}p log(e/t) ≤ C; B_ε := 1+∫_J|F(x,ε)|^{1/m}dx. (3.6)

**Proposition 4.** *If there is a certificate for (n,m), then ∫∫_Ω(|F|^{1/m−1}Q+s|F|^{1/m−2}|DF|²)dxdt ≤ CB_ε.* (3.7)
Proof. Integrate the identity of Lemma 3 over Ω. On the lower side s = 0; so
 ∫∫_ΩI_s = ∫_JΦ(F(x,ε))dx−∫_JΦ(F(x,2))dx+∫_Js(X_0−Qh)|_{t=2}dx+∮_{lateral}s(Y−X)·ν.
By homogeneity |Φ| ≤ C|F|^q, |Φ_P|+|Φ_V|+|h| ≤ C|F|^{q−1}, |Ψ| ≤ C|F|^{q−2}. By Lemma 1(b) s(|DF|+Q) ≤ CP ≤ C|F|. So all integrands on the right side are ≤ C|F|^q, and the right side is ≤ CB_ε by (3.6). Use (3.5). ∎

---

## 4. A certificate for n = m = 2

Here q = ½. For V ≠ 0 let c = P/|F| ∈ (0,1), s̃ = |V|/|F| = (1−c²)^{1/2}. If X = |F|^dχ(c), then
 X_P = |F|^{d−1}𝓟_dχ, X_ϱ = |F|^{d−1}s̃𝓡_dχ, 𝓟_dχ = dcχ+(1−c²)χ′, 𝓡_dχ = dχ−cχ′. (4.1)

**The polynomials.** Let Φ, Ψ, h be given by (3.1) with
 φ = 1000+38c+340c²−164c³, ψ = 237+215c−847c²+543c³, η = cη_1, η_1 = 382+269c−360c²,
and let μ = 188−232c+122c², ν = 178−373c+196c² (multipliers).

By (4.1) and Euler's relation PΦ_{Pϱ}+ϱΦ_{ϱϱ} = −½Φ_ϱ the coefficients in (3.2), (3.3) are, with y = 𝓟_{1/2}φ,
 Φ_P = |F|^{−1/2}y, A = |F|^{−3/2}a, B = |F|^{−3/2}b, E = |F|^{−3/2}s̃e, b_1 = |F|^{−3/2}d, h_P = |F|^{−3/2}𝓟_{−1/2}η, h_ϱ = |F|^{−3/2}s̃𝓡_{−1/2}η,
 a = 𝓟_{−1/2}y−½𝓡_{1/2}φ−c𝓡_{−1/2}y, b = 𝓟_{−1/2}y+𝓡_{1/2}φ, e = 𝓡_{−1/2}y+𝓟_{−3/2}ψ, d = 2ψ+(1−c²)𝓡_{−3/2}ψ.

**Reduction to matrices.** In the frame e_1 = V/|V|, e_2 let p_j = 𝐩·e_j, d_{ij} = 𝐃e_i·e_j; κ = −T−d_{11}−d_{22} by (2.4). The last sum in (3.3) vanishes for n = 2. Multiply (3.2) with s = t by t and divide by P|F|^{−1/2}:
 tI_t/(P|F|^{−1/2}) = (y−η)κ+η𝐒+c{−κ(T𝓟_{−1/2}η+s̃p_1𝓡_{−1/2}η)+a(p_1²−d_{11}T)+b(p_2²−d_{22}T)+s̃e(p_2d_{12}−p_1d_{22})−d(d_{11}d_{22}−d_{12}²)}. (4.2)
By Lemma 2 (n = m = 2) κ ≥ 0, 4+T−κ ≥ 0, 2−d_{11} ≥ 0, 𝐒 ≥ ½(p_1²+p_2²). If η_1, μ, ν ≥ 0, then the right side of (4.2) does not increase if we replace 𝐒 by ½(p_1²+p_2²) and subtract cμκ(4+T−κ)+cνκ(2−d_{11}). So
 tI_t/(P|F|^{−1/2}) ≥ Lκ+cM_1(T,d_{11},d_{22},p_1)+cM_2(p_2,d_{12}), L = y−η−4cμ−2cν, (4.3)
with the quadratic forms (κ = −T−d_{11}−d_{22} is inserted)
 M_1 = ½η_1p_1²−κ(T𝓟_{−1/2}η+s̃p_1𝓡_{−1/2}η)+a(p_1²−d_{11}T)−b d_{22}T−s̃e p_1d_{22}−d d_{11}d_{22}+μκ(κ−T)+νκd_{11},
 M_2 = (½η_1+b)p_2²+s̃e p_2d_{12}+d d_{12}².

**Lemma 4 (computer-assisted, exact arithmetic).** *On the interval 0 ≤ c ≤ 1 the polynomials L, η_1, μ, ν and the leading principal minors of the matrices of M_1 (4×4, order T, d_{11}, d_{22}, p_1) and M_2 (2×2) are positive.*
Proof. The minors contain s̃ only in even powers (replace (s̃,p_1) by (−s̃,−p_1), or (s̃,p_2) by (−s̃,−p_2)); with s̃² = 1−c² they are polynomials in c with rational coefficients, of degree ≤ 16. The program `code_A/cert22_verify.py` computes them exactly, counts their zeros in [0,1] with Sturm sequences (the number is 0 in each case) and evaluates them at c = ½ (positive). For orientation, the smallest values on a grid:

| L | η_1 | μ | ν | minors of M_1 | minors of M_2 |
|---|---|---|---|---|---|
| 0.89 | 291 | 77.7 | 0.54 | 5.6; 1.66·10²; 2.7·10³; 1.1·10⁴ | 223; 5.3·10⁴ |

∎

> **Proposition 6.** *(Φ,Ψ,h) is a certificate for (n,m) = (2,2).*

Proof. By Lemma 4 and compactness there is ε_1 > 0 with L ≥ ε_1, M_1 ≥ ε_1(T²+d_{11}²+d_{22}²+p_1²), M_2 ≥ ε_1(p_2²+d_{12}²) for all c ∈ [0,1]. As μ, ν ≥ 0, Φ_P−h = |F|^{−1/2}(y−η) ≥ |F|^{−1/2}L ≥ ε_1|F|^{−1/2}. By (4.3), κ = tQ/P, and |𝐃|² ≤ 2(d_{11}²+d_{22}²+d_{12}²),
 tI_t ≥ ½ε_1P|F|^{−1/2}{κ+c(T²+|𝐩|²+|𝐃|²)} = ½ε_1{t|F|^{−1/2}Q+t²|F|^{−3/2}|DF|²}.
This is (3.4) at the points with V ≠ 0. At a point with V = 0 the expression (3.2) is continuous in V if the other data P, DF, Q, S are kept, and Lemma 2 does not contain V. So (3.4) follows with V → 0. ∎

---

## 5. From a certificate to the L log L inequality

**Proposition 7.** *Let (n,m) have a certificate, I a cube, f ≥ 0 bounded, f = 0 outside I^*. Then ∫_If log(e+f/⟨f⟩_{I^*})dx ≤ C(∫_{I^*}|T(f)|^{1/m}dx+∫_{I^*}f dx), C = C(n,m).* With Proposition 6 this gives Theorem 5.

Proof. The statement does not change under translations, dilations and f → λf (T(f) is m-homogeneous in f and commutes with dilations). So let I = (−1,1)ⁿ, ∫f = 1, and use Ω, J, s, B_ε from Section 3. Δ̃ = ∂_t²+Δ. All functions are smooth on the closure of Ω, and P, p > 0 there. Green's formula with Δ̃s = 0, s = 0 and ∂_ts = 1 on the lower side: for smooth H
 ∫∫_ΩsΔ̃H = ∫_JH(x,ε)dx+𝓔, |𝓔| ≤ ∫_J|H(x,2)|dx+∮_{∂′Ω}s|∇_{x,t}H|. (5.1)

*Step 1. ∫∫_Ωs|∇_{x,t}p|²p^{−1}dxdt ≤ CB_ε.* (5.2)
Let 𝓜 = ∇_{x,t}F = −∇²_{x,t}U, a symmetric matrix of size n+1 with the entries ∂_tP, ∇P (twice) and D. So |𝓜|² ≤ 2|DF|², tr 𝓜 = −Q, and Δ̃F = −∇_{x,t}Q, because Δ̃U = Q. Hence
 Δ̃log|F| = |F|^{−2}(|𝓜|²−2|𝓜F|²/|F|²)−|F|^{−2}F·∇_{x,t}Q. (5.3)
Multiply by sp, integrate over Ω, and integrate by parts in the last term (s = 0 on the lower side):
 |∫∫_ΩspΔ̃log|F|| ≤ C∫∫_Ωsp|F|^{−2}|DF|²+∫∫_ΩQ|div_{x,t}(sp|F|^{−2}F)|+∮_{∂′Ω}spQ/|F|.
By Lemma 1(b), (c): p ≤ C|F|^{1/m}, s|∇_{x,t}p| ≤ Cp, s(|DF|+Q) ≤ C|F|. So |div_{x,t}(sp|F|^{−2}F)| ≤ C(p+s|∇_{x,t}p|+sp|𝓜|/|F|)/|F| ≤ C|F|^{1/m−1}, and by (3.7), (3.6)
 |∫∫_ΩspΔ̃log|F|| ≤ CB_ε. (5.4)
Let H = p log(|F|/p^m) = p log|F|−mp log p. Since Δ̃p = 0,
 Δ̃H = 2∇_{x,t}p·∇_{x,t}log|F|+pΔ̃log|F|−m|∇_{x,t}p|²/p, (5.5)
 2|∇_{x,t}p·∇_{x,t}log|F|| ≤ |∇_{x,t}p|²/p+p|𝓜|²/|F|² ≤ |∇_{x,t}p|²/p+C|F|^{1/m−2}|DF|².
By Lemma 1(c) H ≥ −Cp, so −∫_JH(x,ε)dx ≤ C∫p(x,ε)dx ≤ C. From (5.5), (5.1), (5.4), (3.7)
 m∫∫_Ωs|∇_{x,t}p|²/p ≤ ∫∫_Ωs|∇_{x,t}p|²/p+CB_ε+|𝓔|.
As m ≥ 2, the first integral on the right side (it is finite) can be absorbed. The boundary terms in 𝓔: with a = |F|^{1/m}/p ≥ c, |log(|F|/p^m)| = m|log a| ≤ C+m log^+a and p log^+a ≤ pa = |F|^{1/m}. So |H| and s|∇_{x,t}H| ≤ Cp(1+|log(|F|/p^m)|) are ≤ C|F|^{1/m}, and |𝓔| ≤ C by (3.6). This proves (5.2).

*Step 2.* Since Δ̃(p log p) = |∇_{x,t}p|²/p, (5.1) with H = p log p and (5.2) give
 ∫_Jp log p(x,ε)dx ≤ CB_ε+∫_J|p log p|(x,2)dx+C∮_{∂′Ω}p(1+|log p|) ≤ CB_ε.
(For t = 2 p is bounded from both sides. On the lateral sides p ≤ Ct^{−n}; so p(1+|log p|) ≤ 2 if p ≤ 1 and ≤ Cp log(e/t) if p > 1; use (3.6), and log(e/t) ≥ 1−log 2 > 0.)

*Step 3. ε → 0.* At every Lebesgue point of f, p(x,ε) → f(x) and P(x,ε) → cf(x)^m, and both are bounded by constants that depend on sup f. V(·,ε) = (mn−1)Σ_{i=1}^mT_ε^{(i)}(f,…,f), where T_ε^{(i)} has the kernel (x−y_i)(ε²+|(x−y_1,…,x−y_m)|²)^{−(mn+1)/2}. These kernels satisfy the m-linear Calderón–Zygmund estimates uniformly in ε. So V(·,ε) → m(mn−1)T(f) in L¹(ℝⁿ): this holds for f ∈ C_c^∞, and the operators T_ε^{(i)}: L^m×…×L^m → L¹ are uniformly bounded [Grafakos–Torres]. As | |a|^{1/m}−|b|^{1/m} | ≤ |a−b|^{1/m} and J is bounded, limsup B_ε ≤ 1+C∫_{I^*}(f+|T(f)|^{1/m})dx. With dominated convergence on the left side of Step 2
 ∫_Jf log f dx ≤ C+C∫_{I^*}(f+|T(f)|^{1/m})dx.
Since u log u ≥ −1/e, ∫_If log^+f dx ≤ ∫_Jf log f dx+C. As ⟨f⟩_{I^*} = 4^{−n} and log(e+4ⁿf) ≤ C+log^+f, the proposition follows. ∎

---

## 6. From the L log L inequality to packing

**Proposition 8.** *Let the inequality of Proposition 7 hold for (n,m), 1 < p < ∞, w ∈ A_{mp}, N = max_j‖R_j^{(1)}‖. Then Σ_{R∈𝒮,R⊂Q}σ(R) ≤ CN^{1/m}σ(Q) for every finite ½-thin family 𝒮 of dyadic cubes and every dyadic cube Q, C = C(n,m,p).* With Theorem 5 this gives Corollary 2.

Proof. By [A, (2.7)] N ≥ c (‖R_1^{(2)}‖ = ‖R_1^{(1)}‖ by symmetry). For E ⊂ ℝⁿ bounded and K > 0 let f = σ1_{E∩{σ≤K}}. Then f is bounded and ‖f‖^r_{L^r(w)} ≤ σ(E). For a cube S ⊃ E, Hölder's inequality with 1 = w^{1/r}σ^{1/r′} and r/m = p gives
 ∫_S|T(f)|^{1/m}dx ≤ (∫|T(f)|^pw)^{1/r}σ(S)^{1/r′} ≤ CN^{1/m}σ(E)^{1/r}σ(S)^{1/r′}. (6.1)
We let K → ∞ at the end of each step (monotone convergence) and do not mention K.

*Step 1. For every dyadic cube S: Σ_{R∈𝒮,R⊂S}σ(R) ≤ CN^{1/m}σ(S^*).* The sets E_R = R∖∪{R′ ∈ 𝒮: R′ ⊊ R} are disjoint and |E_R| ≥ ½|R|. With the dyadic maximal function on S
 Σ_{R⊂S}σ(R) ≤ 2Σ_{R⊂S}∫_{E_R}M^d(σ1_S)dx ≤ 2∫_SM^d(σ1_S)dx ≤ C∫_Sσ log(e+σ/⟨σ⟩_S)dx ≤ C∫_Sσ log(e+σ/⟨σ⟩_{S^*})dx+Cσ(S)log^+(⟨σ⟩_{S^*}/⟨σ⟩_S).
The last term is ≤ C|S|⟨σ⟩_{S^*} ≤ Cσ(S^*), because x log(a/x) ≤ a/e. Proposition 7 with I = S, f = σ1_{S^*}, and (6.1) with E = S^* and the cube S^* bound the first term by C(N^{1/m}+1)σ(S^*).

*Step 2. The boundary layers.* Let Q be dyadic. By translation and dilation let Q = [0,1)ⁿ (only the subcubes of Q in the grid of Q occur). d(x) = distance of x to ∂Q in the norm max|x_i|. For k ≥ 0 let Λ_k = {x ∈ Q: d(x) ≤ 2^{−k}}. *Claim:* Σ_{k≥0}σ(Λ_k) ≤ CN^{1/m}σ(Q). (6.2)
Let k ≥ 3, 2 ≤ l ≤ k−1, and let 𝒲_l be the set of the dyadic cubes W ⊂ Q with ℓ(W) = 2^{−l} whose distance to ∂Q is exactly 2^{−l}. On W ∈ 𝒲_l we have d ≥ 2^{−l} > 2^{−k}; so f = σ1_{Λ_k} vanishes on W. Let x_W be the centre of W and ρ = ½2^{−l}, so B(x_W,ρ) ⊂ W. By the gap lemma [A2, Lemma 2] with A = 4√n: ∫_W|T(f)|^{1/m}dx ≥ c∫_{B(x_W,4√nρ)}f. The balls B(x_W,4√nρ), W ∈ 𝒲_l, cover Λ_l: let x lie in a dyadic cube of side 2^{−l} with the index (i_1,…,i_n) ∈ {0,…,2^l−1}ⁿ and closure meeting ∂Q; replace every i_a = 0 by 1 and every i_a = 2^l−1 by 2^l−2; this gives a cube W ∈ 𝒲_l with |x−x_W| ≤ (3/2)√n2^{−l} = 3√nρ. (The points with d(x) = 2^{−l} are a null set.) As Λ_k ⊂ Λ_l, Σ_{W∈𝒲_l}∫_W|T(f)|^{1/m}dx ≥ cσ(Λ_k). For W ∈ 𝒲_l 2^{−l} ≤ d ≤ 2^{1−l} on W; so for different l the sets ∪𝒲_l are disjoint up to null sets. Add over l and use (6.1) with E = Λ_k, S = Q:
 c(k−2)σ(Λ_k) ≤ ∫_Q|T(f)|^{1/m}dx ≤ CN^{1/m}σ(Λ_k)^{1/r}σ(Q)^{1/r′}, so σ(Λ_k) ≤ (CN^{1/m}/(k−2))^{r′}σ(Q).
We use this for k > 3+N^{1/m} and σ(Λ_k) ≤ σ(Q) for the other k. As r′ > 1, the sum over k is ≤ C(1+N^{1/m})σ(Q), and (6.2) follows.

*Step 3.* Let R ⊂ Q be dyadic. If the closure of R meets ∂Q and ℓ(R) = 2^{−k}, then R ⊂ Λ_k; the cubes R of the same size are disjoint. So by (6.2) these R ∈ 𝒮 contribute at most Σ_kσ(Λ_k) ≤ CN^{1/m}σ(Q). Let 𝒲 be the set of the maximal dyadic cubes W ⊂ Q whose closure does not meet ∂Q. Every other R is contained in some W ∈ 𝒲. For W ∈ 𝒲 the closure of the parent has a face in ∂Q, so the distance of W to ∂Q is ℓ(W). Therefore W^* ⊂ Q and ½ℓ(W) ≤ d ≤ (5/2)ℓ(W) on W^*; for a given point x at most 3 values of ℓ(W) with x ∈ W^* are possible, and for each of them at most 3ⁿ cubes W. By Step 1
 Σ_{W∈𝒲}Σ_{R∈𝒮,R⊂W}σ(R) ≤ CN^{1/m}Σ_{W∈𝒲}σ(W^*) ≤ CN^{1/m}σ(Q). ∎

---

## 7. The exponents

**Proof of Theorem 6 and of the last part of Proposition 5.** Let (n,m) have a certificate, 1 < p < 2. By [A, 2.2] we may assume that 𝒮 is finite and η-thin, with the η of [A, Lemma 3]. Let N = N_2(w), M = m_σ(𝒮) ≥ 1. We use from [A] (all n):
 ‖A_{𝒮,m}‖ ≤ C(τ_1+τ_2) (Proposition 1); τ_2 ≤ CN[w]^{1/(mp+p′)}, τ_2 ≤ CN^{1+1/(m−1+p′)} (Proposition 3(a));
 τ_1 ≤ C([w]M)^{1/p}, τ_1 ≤ CNM^{1/2} (Proposition 4(a), (b)).
By Proposition 8 M ≤ CN^{1/m}. Let κ_0 = 2/(2mp+p−2). If M ≤ [w]^{κ_0}, then τ_1 ≤ CN[w]^{κ_0/2}. If M > [w]^{κ_0}, then N ≥ cM^m and 1/p−m < 0 give
 τ_1 ≤ C([w]M)^{1/p} ≤ CN[w]^{1/p}M^{1/p−m} ≤ CN[w]^{1/p−κ_0(mp−1)/p} = CN[w]^{κ_0/2},
because 1−κ_0(mp−1) = p/(2mp+p−2) = pκ_0/2. So τ_1 ≤ CN[w]^{1/(2mp+p−2)}. For the second bound τ_1 ≤ CNM^{1/2} ≤ CN^{1+1/(2m)}. For m = 2: 2mp+p−2 = 5p−2, m−1+p′ = 1+p′, 2m = 4. With Proposition 6 Theorem 6 is proved. ∎

*Sharpness.* The examples of [A, Theorem 2(b), (c)] and [A, 7.8] exist for every n and give the lower bounds 1/(mp+p′), 1/(2mp+p−2) for the exponent of [w], and 1+1/(m−1+p′), 1+1/(2m) for the power of N, up to powers of log(e+[w]), log(e+N). For m = 2: 1/(2p+p′) ≥ 1/(5p−2) if and only if p ≥ 1+1/√3.

**Ledger.** Lemmas 1–3, Propositions 4, 5, 7, 8 (all n, m, under the assumption of a certificate): [proved]. Lemma 4, Proposition 6: [proved], computer-assisted (exact rational arithmetic, short program). Theorems 5, 6, Corollary 2: [proved]. Not audited. Used from [A]: 2.2, (2.7), Propositions 1, 3(a), 4(a), (b), examples 7.1–7.8; from [A2]: Lemma 2.

---

## 8. The steps an auditor should attack first

1. Lemma 2: the formula for D²log u, the trace relation (c), and that only κ ≥ 0, 4+T−κ ≥ 0, 𝐃_{11} ≤ 2, 𝐒 ≥ ½|𝐩|² are used in (4.3). Test: f = sum of two Gaussians (`code_A/identity_check.py`).
2. Lemma 3: signs. (`code_A/identity_check.py` compares both sides for random smooth U and n = 1, 2, 3.)
3. (4.1), the formulas for a, b, e, d, and the bookkeeping from (4.2) to (4.3) (the terms −4cμκ, −2cνκ go into L).
4. Lemma 4: an independent program for the 6 minors (Sturm sequences or interval arithmetic). Smallest margins: L and ν near c = 0.9, the 4×4 minor. `code_A/cert22_indep.py` recomputes the matrices by differentiation of Φ, Ψ, h, without (4.1); smallest eigenvalue 0.227 at c ≈ 0.94. `code_A/cert22_test.py` tests (3.4) as a whole for random f (sums of Gaussians), random V, from the coordinate-free formula (3.2): the ratio I_t/(|F|^{−1/2}Q+t|F|^{−3/2}|DF|²) was ≥ 2.3 in 3000 samples (coefficients of size 1000).
5. (3.5): I_s is affine in s; the role of Φ_P−h ≥ ε_0|F|^{q−1} (the lower side of Ω is t = ε, not t = 0).
6. Proposition 4: boundary terms on ∂′Ω; all are ≤ C|F|^{1/m} because s(|DF|+Q) ≤ CP.
7. (5.3), (5.4): here the curvature term |𝓜|²−2|𝓜F|²/|F|² (zero for n = 1) is estimated in absolute value by (3.7).
8. Section 6, Step 2: the layers 𝒲_l and the gap lemma; no doubling property of σ is used.

## 9. What stays open

(M2), p < 2, mp < 2+p′, families that are not porous, for the other pairs n ≥ 2, (n,m) ≠ (2,2). By Proposition 5 a certificate is sufficient, also a more general one (functionals with null forms of higher order in tDF; then I_t is a cubic or higher polynomial in the data of Lemma 2, and Sections 5–7 do not change). [numerical]: linear programmes with sampled data indicate such certificates for m = 2, n = 3, 4, 5, 7; for m = 3, n = 2 none was found (`notes_A_n2.md`).

## 10. Literature

* [A] = `constructor_A.md` (md5 8bf0e039801f336754077cead527b6a8), [A2] = `constructor_A2.md` (md5 af538a486fa1a83abbbf6b4660fe3648) of this folder.
* E. M. Stein, *Note on the class L log L*, Studia Math. 32 (1969): the case m = 1 (Riesz transforms in L¹ and f ≥ 0 give f log f ∈ L¹). Theorem 5 is a bilinear version in the plane; we do not know a source for it.
* E. M. Stein, G. Weiss, *On the theory of harmonic functions of several variables I*, Acta Math. 103 (1960): |F|^q is subharmonic for harmonic gradients F on ℝ^{n+1}_+ if q ≥ (n−1)/n. For n = m = 2 we have q = ½ = (n−1)/n, but F is not harmonic here (Q ≠ 0) and |F|^q alone does not suffice.
* L. Grafakos, R. H. Torres, *Multilinear Calderón–Zygmund theory*, Adv. Math. 165 (2002): bounds L^m×…×L^m → L¹ (used in Section 5, Step 3).
