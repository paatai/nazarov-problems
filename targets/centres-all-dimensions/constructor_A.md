Curated by Paata Ivanisvili

# N121 in dimension d ≥ 3 (constructor A)

## 0. Conventions and quoted facts

A convex body K ⊂ ℝ^d is a compact convex set with interior points; h_K its support function, w̄(K) its mean width, D its diameter, R its circumradius, S=|∂K| its surface area, |K| its volume, Q=|K|/S. g=c(K) centroid, b=c(∂K) centroid of the boundary (surface measure), s=s(K) Steiner point, o circumcentre, i an incentre. n=d−1; ω_k is the volume of the unit ball of ℝ^k. γ_d is the mean width of a segment of length 1.

G is a standard Gaussian vector in ℝ^d. For a unit vector u we write G=tu+G', t=⟨G,u⟩, G' ⊥ u. φ is the density of the standard normal law on ℝ, g_n=E|G'|=√2·Γ((n+1)/2)/Γ(n/2). As |G| and G/|G| are independent,
 (0.1) s(K)=E[h_K(G)G], w̄(K)=2E h_K(G)/E|G|, γ_d=√(2/π)/E|G|.
For x∈K let x_u=⟨x,u⟩ (height), x'=x−x_uu.

Classical facts (R. Schneider, *Convex Bodies: The Brunn–Minkowski Theory*, 2nd ed.):
- (Q1) K⊂L implies |∂K|≤|∂L|.
- (Q2) |∂((1−s)A+sB)|^{1/(k−1)}≥(1−s)|∂A|^{1/(k−1)}+s|∂B|^{1/(k−1)} for convex bodies in ℝ^k, k≥2.
- (Q3) |∂A|≥kω_k^{1/k}|A|^{(k−1)/k}. (Q4) |∂A|≤kω_k(w̄(A)/2)^{k−1}.
- (Q5) Co-area formula and divergence theorem for ∂K; the outer unit normal ν exists almost everywhere on ∂K.

## 1. Steiner point and boundary centroid, mean width: all d ≥ 5

**Theorem 1.** Let d≥5. For every convex body K⊂ℝ^d
 |s(K)−c(∂K)| < ((d−2)/(2dγ_d))·w̄(K),
and the constant is best possible.

(For d≥6 this is Theorem B of HIGHER_1.md. New: d=5, and the same short proof for all d≥5. For d=3 see HIGHER_1.md, d=4 see Section 2.) The constant is best possible because of thin cones: for K_ε=conv({u}∪{x: x_u=0, |x'|≤ε}) and ε→0 we have s→u/2, c(∂K_ε)→u/d, w̄→γ_d (the base has the relative area O(ε)).

### 1.1 An inequality for the boundary centroid in all directions at once

**Lemma 1.1.** For every G∈ℝ^d: h_K(G) ≤ n·h_K(−G)+d⟨b,G⟩+d|G|Q.
*Proof.* Let G≠0, e=−G/|G|, let p∈K be a point with the smallest value of ⟨·,e⟩, and W=w_K(e)=max_K⟨x−p,e⟩. For 0<y<W let K_{≤y}={x∈K: ⟨x−p,e⟩≤y} and v_e(y)=|{x∈K: ⟨x−p,e⟩=y}|. By convexity p+(y/W)(K−p)⊂K_{≤y}. So by (Q1) (y/W)^nS≤|∂K_{≤y}|=|{x∈∂K: ⟨x−p,e⟩≤y}|+v_e(y), and therefore
 S⟨b−p,e⟩=∫_0^W|{x∈∂K: ⟨x−p,e⟩>y}|dy≤∫_0^W[S−(y/W)^nS+v_e(y)]dy=SW(1−1/d)+|K|.
Here ⟨p,e⟩=−h_K(G)/|G| and W|G|=h_K(G)+h_K(−G). Multiply by |G|/S: h_K(G)−⟨b,G⟩≤(1−1/d)(h_K(G)+h_K(−G))+|G|Q. ∎

### 1.2 Reduction, and the two sides of K

If s=b there is nothing to prove. Otherwise let u be the direction of s−b. By a translation and a dilation let min_Kx_u=0, max_Kx_u=1. Put λ=(d−2)/(2dγ_d), β=b_u; so 0<β<1. We have to show s_u−λw̄(K)<β. Let p₀,p₁∈K have the heights 0 and 1, a=p₁'−p₀'. Let
 κ=√(2π)(½−1/d); by (0.1) s_u−λw̄(K)=E[(t−κ)h_K(G)], since 2λ/E|G|=2λγ_d√(π/2)=κ.
For t≥0 let
 χ₊(t)=E max_{x∈K}(⟨x',G'⟩−t(1−x_u)), χ₋(t)=E max_{x∈K}(⟨x',G'⟩−t x_u).
Then E h_K(tu+G')=t+χ₊(t), E h_K(−tu+G')=χ₋(t). Both functions are ≥0 (take x=p₁, x=p₀; E⟨p',G'⟩=0) and nonincreasing. As ∫_0^∞(t−κ)tφ=½−κ/√(2π)=1/d,
 (1.1) s_u−λw̄(K)=1/d+∫_0^∞(t−κ)φχ₊dt−∫_0^∞(t+κ)φχ₋dt.

### 1.3 The upper side is controlled by the lower side

Let Δ=max(0,√(2/π)−κ). As χ₊ is nonincreasing and ∫_0^∞tφ=√(2/π)∫_0^∞φ, Chebyshev's inequality gives ∫_0^∞(t−κ)φχ₊dt≤Δ∫_0^∞φχ₊dt. For t>0 take the mean over G' in Lemma 1.1 for G=tu+G' (−G' has the law of G'):
 t+χ₊(t)≤nχ₋(t)+dβt+dQ·E_{G'}|tu+G'|.
Integrate with φ over t>0: ∫φχ₊≤n∫φχ₋+(dβ−1)/√(2π)+½dQE|G|. Insert this in (1.1). With
 κ'=κ−nΔ, c_*=1−Δd/√(2π), D_*=½ΔdE|G|, C_*=c_*+D_*, 𝒜=∫_0^∞(t+κ')φ(t)χ₋(t)dt
we get: *the inequality s_u−λw̄(K)<β holds if*
 (1.2) c_*(β−1/d)+𝒜>D_*Q.
For d≥6 κ≥0.8355>0.7979>√(2/π), so Δ=0, κ'=κ, c_*=C_*=1, D_*=0. For d=5: κ=0.751988, Δ=0.045896, E|G|=2.127692, κ'=0.568404, c_*=0.908450, D_*=0.244132, C_*=1.152583.

### 1.4 A lower bound for β

For 0≤y≤1 let K_y={x'∈u^⊥: x∈K, x_u=y}, K^y={x∈K: x_u≥y}, v(y)=|K_y|, and for 0<y<1 p(y)=|∂K_y| (dimension n−1). For 0<y<1 almost every boundary point of height y has a normal ν≠±u; there let ω=ν'/|ν'| (the outer normal of K_y) and τ=−ν_u/|ν'|, so 1/|ν'|=√(1+τ²). By (Q5), for 0≤y₁<y₂≤1,
 (1.3) |{x∈∂K: y₁<x_u<y₂}|=∫_{y₁}^{y₂}∫_{∂K_y}√(1+τ²), v(y₂)−v(y₁)=∫_{y₁}^{y₂}∫_{∂K_y}τ.
F(y)=(|∂K^y|/S)^{1/n} is concave on [0,1) by (Q1), (Q2), since (1−s)K^y+sK^z⊂K^{(1−s)y+sz}; F(0)=1, 0≤F≤1. As |∂K^y|=|{x∈∂K: x_u>y}|+v(y), we have Sβ=∫_0^1(|∂K^y|−v(y))dy, i.e. β=∫_0^1Fⁿdy−Q. Let 0<h<1, f=F(h). By concavity F(y)≥1−(1−f)y/h on [0,h] and F(y)≥f(1−y)/(1−h) on [h,1). Integration gives
 (1.4) β≥1/d−Q+D(h), D(h)=(1/d)[h(1+f+…+f^{n−1})−(1−fⁿ)]≥0
(D(h)≥0 because f≥1−h). For fixed h D(h) increases with f. So we need a lower bound for f.

*Area below h.* Let A=√(1+|a|²). For 0<h<1
 (1.5) S−|∂K^h|≤∫_0^h[A·p(z)+2n·v(z)/(1−z)]dz.
Proof. By (1.3) S−|∂K^h|=v(0)−v(h)+∫_0^h∫_{∂K_z}√(1+τ²)=∫_0^h∫_{∂K_z}(√(1+τ²)−τ). Let q_z=p₀'+za∈K_z and r=⟨x'−q_z,ω⟩≥0. From ⟨p₁−x,ν⟩≤0 we get τ≥⟨a,ω⟩−r/(1−z). The function j(x)=√(1+x²)−x has −2<j'<0. So j(τ)≤j(⟨a,ω⟩)+2r/(1−z)≤A−⟨a,ω⟩+2r/(1−z). Integrate over ∂K_z: ∫ω=0, ∫r=n·v(z) (divergence theorem). ∎

*The radius of the sections.* Let ϱ(y)=(p(y)/(nω_n))^{1/(n−1)}. By (Q1), (Q2) ϱ is concave on (0,1); it extends to a continuous concave function on [0,1]. Let ϱ_m=ϱ(T) be its maximum, p_m=nω_nϱ_m^{n−1}, σ=ϱ/ϱ_m. Then
 (1.6) n·v(y)≤p(y)ϱ(y) by (Q3), Q≤ϱ_m/n, and ϱ(y)≤b̄(y):=½w̄(K_y) by (Q4) (w̄ formed in u^⊥; b̄ is continuous on [0,1]).
For the second inequality: S≥∫_0^1p by (1.3), and |K|=∫_0^1v≤(ϱ_m/n)∫_0^1p.
*Area above h, for 0<h≤T.* ϱ(z)≥ϱ_mz/T on [h,T] and ϱ(z)≥ϱ_m(1−z)/(1−T) on [T,1], so
 |∂K^h|≥∫_h^1p dz≥(p_m/n)[T−hⁿ/T^{n−1}+1−T]≥(p_m/n)(1−h).
With (1.5) and (1.6): for 0<h≤T, h<1,
 (1.7) fⁿ=|∂K^h|/S≥(1−h)/(1−h+X), if X≥n∫_0^hσ(z)^{n−1}(A+2ϱ_mσ(z)/(1−z))dz.

### 1.5 Two lower bounds for 𝒜

Let c₁=(1/√(2π)+κ'/2)g_n and c=½+κ'/√(2π). For every y∈[0,1] χ₋(t)≥E h_{K_y}(G')−ty=g_nb̄(y)−ty, hence with (1.6)
 (1.8) 𝒜≥c₁ϱ(y)−c·y for all y∈[0,1].
The points p₀, p₁ give χ₋(t)≥E max(0,⟨a,G'⟩−t). With polar coordinates in the plane of (t,⟨a,G'⟩/|a|) (E|·|²=2, E|·|=√(π/2) for a standard Gaussian vector in the plane)
 (1.9) 𝒜≥𝒯(|a|), 𝒯(α)=(1/2π)[α−arctan α+κ'√(π/2)(√(1+α²)−1)].

### 1.6 End of the proof

Suppose s_u−λw̄(K)≥β. Then (1.2) is false: c_*(β−1/d)+𝒜≤D_*Q. With (1.4) and (1.6) we get c_*D(h)+𝒜≤C_*Q≤C_*ϱ_m/n for all h∈(0,1). So with 𝔞:=𝒜/ϱ_m
 (1.10) 0≤𝔞≤C_*/n, and D(h)/ϱ_m≤(C_*/n−𝔞)/c_* for all h∈(0,1).
(1.8) gives, for x=y/ϱ_m, σ(ϱ_mx)≤ℓ(x):=(𝔞+cx)/c₁; for y=T this is T≥ϱ_m(c₁−𝔞)/c, and T≤1 gives ϱ_m≤ϱ̄:=c/(c₁−𝔞). We take **h=0.6ϱ_m**. In all cases below (c₁−𝔞)/c>0.6 and 0.6ϱ̄<1, so h<T. In (1.7) we may take X=ϱ_mξ with
 (1.11) ξ=n[A∫_0^{0.6}ℓ^{n−1}dx+(2ϱ̄/(1−0.6ϱ̄))∫_0^{0.6}ℓⁿdx].
If ξ<0.6, then (1.7) gives 1−fⁿ≤ϱ_mξ/(1−ϱ_m(0.6−ξ)), hence
 (1.12) (1−fⁿ)/ϱ_m≤ξ/(1−ϱ̄(0.6−ξ)), D(h)/ϱ_m≥(1/d)[0.6(1+f+…+f^{n−1})−(1−fⁿ)/ϱ_m].

**d≥6.** Here c_*=C_*=1, c=1−1/d∈[5/6,1), and c₁=(1/√(2π)+κ/2)g_n increases with d; for d=6 c₁=1.73771…. So 𝔞≤1/n≤0.2, ϱ̄≤1/(1.7377−0.2)<0.6504, (c₁−𝔞)/c>1.5. From (1.9), κ√(π/2)≥1.047 and 𝒜=𝔞ϱ_m≤0.1301 we get 0.1666(A−1)≤0.1301, A<1.782. Next ℓ(0.6)≤(0.2+0.6)/1.7377<0.4604. As ℓ is affine with the slope c/c₁, n∫_0^{0.6}ℓ^{n−1}≤(c₁/c)ℓ(0.6)ⁿ=((𝔞+0.6c)/c)ℓ(0.6)^{n−1}≤0.84·0.4604⁴<0.0378 and n∫_0^{0.6}ℓⁿ≤0.4604·0.0378<0.0175. So ξ≤1.782·0.0378+(1.3008/0.6097)·0.0175<0.105, (1−fⁿ)/ϱ_m≤0.105/(1−0.6504·0.495)<0.155 and fⁿ≥1−0.6504·0.155>0.89. As f^j≥fⁿ for j≤n,
 D(h)/ϱ_m≥(1/d)(0.534n−0.155)≥(2.67−0.155)/6>0.41>1/n
(the middle term increases with n). This contradicts (1.10).

**d=5.** Here n=4, C_*/n=0.288146, c₁=1.284292, c=0.726760, κ'√(π/2)=0.712389.
*Case 1: 𝔞≤0.15.* Then ϱ̄≤0.640717, 𝒜≤0.0962; 𝒯(1.1)=0.0976…, so |a|<1.1, A<1.4867. ℓ(x)≤0.116796+0.565884x, ∫_0^{0.6}ℓ³≤0.019075, ∫_0^{0.6}ℓ⁴≤0.006987, ξ≤4(1.4867·0.019075+2.0818·0.006987)<0.1717, (1−f⁴)/ϱ_m≤0.1717/(1−0.640717·0.4283)<0.2367, f⁴≥0.8483, f≥0.9596, and D(h)/ϱ_m≥0.2(0.6·3.7646−0.2367)>0.404. But (1.10) says D(h)/ϱ_m≤0.288146/0.908450<0.3172, a contradiction.
*Case 2: 0.15<𝔞≤0.28815.* Then ϱ̄≤0.729575, 𝒜≤0.2103; 𝒯(1.68)=0.2111…, so |a|<1.68, A<1.9552. ℓ(x)≤0.224365+0.565884x, ∫_0^{0.6}ℓ³≤0.043551, ∫_0^{0.6}ℓ⁴≤0.019953, ξ≤4(1.9552·0.043551+2.5952·0.019953)<0.5478, (1−f⁴)/ϱ_m≤0.5478/(1−0.729575·0.0522)<0.5696, f⁴≥0.5844, f≥0.8743, and D(h)/ϱ_m≥0.2(0.6·3.3070−0.5696)>0.282. But (1.10) says D(h)/ϱ_m≤(0.288146−0.15)/0.908450<0.1521, a contradiction. ∎

The numbers are checked in ball arithmetic by code/thm1_numbers.py (output code/out_thm1_numbers.txt).

### 1.7 Remarks on Section 1

- *The idea.* In HIGHER_1.md the case d≥6 used κ≥√(2/π): then the part of K near the top (the side of the apex) cannot help. For d=4, 5 this is false. Here Lemma 1.1, the inequality of the type "b divides every width at most in the ratio (d−1):1, up to d|K|/|∂K|", is used for all directions G at once (as in the short proof for s and g in the paper on centres). It bounds χ₊ by nχ₋, and the inequality is reduced to the lower side of K.
- *Where to attack.* (1) Lemma 1.1 (monotonicity of the surface area; p is a lowest point in the direction e). (2) Chebyshev's inequality in 1.3 and the sign conditions κ'>0, c_*>0. (3) (1.5) for oblique bodies (a≠0). (4) (1.10)–(1.12).
- *Tests.* code/thm1_tests.py: Lemma 1.1 with exact b and Q for random simplices in ℝ^5, ℝ^6 (many of them thin or needle-like; no violation), and the quotient |s−b|/(λw̄) by Monte Carlo (largest value 1.006 with an error of about 0.005).

## 2. Steiner point and boundary centroid, mean width: d = 4

**Theorem 2.** For every convex body K⊂ℝ⁴: |s(K)−c(∂K)| < (1/(4γ₄))·w̄(K) = (3π/16)·w̄(K), and the constant is best possible. (The last step is a computation.)

So together with Theorem 1 and with Theorem A of HIGHER_1.md (d=3) the sharp constant for s, c(∂K) and the mean width is (d−2)/(2dγ_d) in every dimension d≥3.

*Proof.* Sharpness: thin cones, as in Section 1. We use the notation and the results of 1.1–1.5; they are valid for d=4, n=3, with
 κ=0.626657, Δ=0.171227, κ'=0.112975, c_*=0.726760, C_*=1.370566
(κ'>0 and c_*>0 are needed). Suppose s_u−λw̄(K)≥β. Then (1.2) is false. Put 𝒢=∫_0^1F³dy−¼=β−¼+Q; 𝒢≥0 because F(y)≥1−y. So
 (2.1) c_*𝒢+𝒜 ≤ C_*Q.
Let ϱ=ϱ_m, and let σ:[0,1]→[0,1] be the concave function of 1.4, σ(T)=1; A=√(1+|a|²).

### 2.1 Four estimates in terms of σ, ϱ and A

(a) Q≤(ϱ/3)r, r:=∫_0^1σ³/∫_0^1σ². Indeed |K|=∫v≤⅓∫pϱ(·) by (1.6), and S≥∫p.
(b) For 0<h<1 let Π(h)=∫_h^1σ² and Y_A(h)=∫_0^hσ(z)²(A+2ϱσ(z)/(1−z))dz. Then F(h)³=|∂K^h|/S≥Π(h)/(Π(h)+Y_A(h)), since |∂K^h|≥∫_h^1p=p_mΠ(h) and S−|∂K^h|≤p_mY_A(h) by (1.5), (1.6). F is concave and nonincreasing with F(0)=1. So for numbers 0=h_0<h_1<…<h_k<1 and lower bounds f_i of F(h_i) (f_0=1) 𝒢 is at least ∫_0^1L³−¼, where L is the piecewise linear function with L(h_i)=f_i and L(1)=0, and also if the nodes h_i are replaced by smaller numbers.
(c) *The part of 𝒜 that comes from the sections.* Let r'=|G'| and let f be the direction of G'; they are independent. For fixed t, r' the mean over f of max_{x∈K}(⟨x',G'⟩−tx_u) is at least max_y(r'b̄(y)−ty), and at least 0 (take x=p₀). By b̄≥ϱσ and with θ=t/r'
 𝒜≥∫_0^∞M(θ)dν(θ), M(θ)=max{0, max_{0≤y≤1}(ϱσ(y)−θy)}, ν(E)=∫_0^∞φ(t)(t+κ')E[r'; t/r'∈E]dt.
In polar coordinates (t=|G|sin ϕ, r'=|G|cos ϕ, θ=tan ϕ, 0<ϕ<π/2)
 (2.2) dν=(2/π)(4cos³ϕ sin ϕ+κ'E|G|cos³ϕ)dϕ, ν(0,∞)=0.726760, ∫θdν=0.545070.
M is convex. So by Jensen's inequality, for every partition of (0,π/2) into intervals with the ν-masses m_j and the first moments c_j=∫θdν: 𝒜≥Σ_jmax{0, max_y(m_jϱσ(y)−c_jy)}.
(d) 𝒜≥𝒯(|a|), see (1.9); 𝒯 is increasing.

**Lemma 2.1.** Let J⊂[0,1] be an interval, σ concave on J, 0≤σ≤1, and let the value 1 be attained in J. Then ∫_Jσ³≤(9/8)∫_Jσ²−|J|/8. In particular r≤9/8−1/(8∫_0^1σ²).
*Proof.* Cut J at a point where σ=1. On each part σ is monotone; let it be nonincreasing. Let q(s)=s³−(9/8)s²+1/8. Then ∫_0^1q=0, q(1)=0, and q>0 on [0,s_0), q<0 on (s_0,1), s_0=0.4215…. The image of dy under σ is an atom at s=1 plus a measure m(s)ds, where m=1/|σ'| is nondecreasing in s (m=0 below the smallest value of σ), because σ is concave. So ∫q(σ(y))dy=∫q(s)m(s)ds≤m(s_0)∫_0^1q=0. ∎

### 2.2 What remains to be shown

By (2.1), (a) and (d) 𝒯(|a|)≤(C_*/3)ϱr−c_*𝒢, and by (2.1), (a), (c) we have a contradiction as soon as
 (2.3) (1/ϱ)∫M dν+(c_*/ϱ)𝒢 > (C_*/3)r, C_*/3=0.456856.
In the estimate (b) of 𝒢 only an upper bound of A is needed, and it is found by iteration: from 𝒢≥0 we get 𝒯(|a|)≤(C_*/3)ϱr, hence an upper bound A⁰ for A; with A⁰ (b) gives a lower bound g⁰ for 𝒢, so 𝒯(|a|)≤(C_*/3)ϱr−c_*g⁰ gives a better bound A¹≤A⁰, and so on.
So everything depends only on the number ϱ>0 and on the concave function σ. *If T≤ϱ/2* (in particular if ϱ≥2), then M(θ)≥ϱ(1−θ/2)₊ and ∫M dν≥0.4649ϱ>(C_*/3)ϱ, and (2.3) holds. It remains to treat ϱ<2, T>ϱ/2.

### 2.3 The computation

We cover the set of all (ϱ,σ) by finitely many boxes and prove (2.3) on each box.
*Region I: 0<ϱ≤0.1.* A box is given by intervals for ϱ, for the six values σ(ϱη_k), η_k=0, 0.15, 0.4, 0.8, 1.4, 2.5, and for P=(1−H)^{−1}∫_H^1σ², H=2.5ϱ. We have P≥⅓ if T>H, and P≥(1−H)²/3 if T≤H, because then σ(H)≥1−H.
*Region II: 0.06≤ϱ≤2, T≥0.03.* A box is given by intervals for ϱ, T, for σ(xT), x=0, 0.05, 0.15, 0.35, 0.65, and for P=(1−T)^{−1}∫_T^1σ²∈[⅓,1]. (If ϱ≥0.06 and T<0.03, then T<ϱ/2.)
*Bounds on a box.* Between two nodes a concave function is at least the chord, and at most the minimum of 1 and of the two lines through the neighbouring pairs of nodes; in region II σ is moreover nondecreasing on [0,T]. With these two envelopes we get: a lower bound for ∫M dν from (c) with the nodes y and 24 intervals for ϕ; an upper bound for r (in region I from Lemma 2.1; in region II r is at most every number r̄ with ∫max(l³−r̄l²,u³−r̄u²)≤0, where on [T,1] Lemma 2.1 is used, ∫_T^1σ³≤(1−T)((9/8)P−⅛)); lower bounds for Π and upper bounds for Y_A at the nodes, and so a lower bound for 𝒢 by (b); the iteration for A of 2.2. In region I all quantities are divided by ϱ, so that the bounds are uniform for ϱ→0: with f_K a lower bound of F at the last node used, 𝒢/ϱ≥Σ(η_{i+1}−η_i)¼(f_i+f_{i+1})(f_i²+f_{i+1}²)−¼[Y/(ϱ(Π+Y))+η_K].
*Result.* The boxes are bisected until (2.3) holds on each of them with a margin of at least 10^{−6}. All bounds are computed in interval arithmetic with outward rounding (code/ivl.hpp); auxiliary choices (r̄, the bounds for A, the polygon L) are made in ordinary arithmetic and then verified with intervals. No box is left (programs code/thm2_region1.cpp, code/thm2_region2.cpp, table of the m_j, c_j: code/nu_table.py; outputs: code/out_thm2.txt):
 region I: 102 822 boxes, 1 second; region II: 2 190 796 boxes, about 50 seconds (8 threads).
The margin of (2.3) found by minimization over concave σ is at least 0.09 (relative to (C_*/3)r≈0.37), attained near ϱ≈1. ∎

*Remark.* The same inequality fails for d=3: there the thin limit of (2.3) is false (minimum 0.188 against C_*/2=0.727). So d=3 needs the finer proof in HIGHER_1.md.

*Tests (no part of the proof).* code/thm2_containment_test.cpp compares the bounds of the box routines with values computed for random concave σ (about 10⁵ tests, no violation); code/thm2_tests.py: |s−b|/(λ₄w̄) for 400 random simplices in ℝ⁴, largest value 0.997 (error about 0.001).

*Where to attack.* (1) (2.1) and the signs of κ', c_*. (2) (b): S−|∂K^h|≤p_mY_A(h) and |∂K^h|≥p_mΠ(h) for the same body, all h∈(0,1). (3) (c): the mean over the direction f for fixed r'. (4) Lemma 2.1 at jumps of σ at the ends 0, 1. (5) The covering: every pair (ϱ,σ) with T>ϱ/2, ϱ<2 is in a box of region I or II.

## 3. The Steiner point and an incentre relative to R and to the diameter

"Incentre": the centre of any ball of maximal radius in K; the statements hold for every incentre. For m≥2 let c_m=(∫₀^π sin^{m−2})^{−1} and

 E_m(α)=1+c_m[∫₀^α cosθ sin^{m−2}θ dθ+cosα∫_α^{(π+α)/2} sin^{m−2}θ dθ−∫_{(π+α)/2}^π sin^{m−2}θ dθ], E_m=max_{0≤α≤π/2}E_m(α);
 E'_m(α)=c_m[∫₀^α cosθ sin^{m−2}θ dθ+cosα∫_α^{α+π/2} sin^{m−2}θ dθ], E'_m=max_{0≤α≤π/6}E'_m(α).

| m | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| E_m | 1.11533 | (405+51√17)/512=1.20172 | 1.26987 | 1.32542 | 1.37173 |
| E'_m | √3/4+1/(2π)=0.59217 | (7+2√3)/16=0.65401 | √3/4+5/(6π)=0.69827 | (111+44√3)/256=0.73129 | 0.75672 |

(E_2 is the number of Durocher and Kirkpatrick, E_3 of Durocher; as m→∞, E_m→2 and E'_m→1, because E_m(α)→1+cosα and E'_m(α)→cosα for fixed α>0.)

**Theorem 3.** Let d≥3.
(a) E_{d−1} ≤ sup|s(K)−i(K)|/R(K) ≤ E_d<2 and E'_{d−1} ≤ sup|s(K)−i(K)|/diam K ≤ E'_d<1.
(b) For 3≤d≤7 the left sides are the exact values: |s(K)−i(K)|<E_{d−1}R(K) and |s(K)−i(K)|<E'_{d−1}diam K for every convex body K⊂ℝ^d, and both constants are best possible.

So for d=3 the constants are 1.1153… and √3/4+1/(2π), for d=4 they are (405+51√17)/512 and (7+2√3)/16. In no dimension the trivial bounds 2R and diam K are approached. The last step of (b) is an inequality in one variable, checked in ball arithmetic. Compared with the paper: the lower bounds for R and d=3, 4 are in its last section; the upper bounds and the results for the diameter are new.

### 3.1 The Steiner point against any point of the body

**Lemma 3.1.** Let m≥2, K⊂ℝ^m a convex body and z∈K. Then |s(K)−z|≤E_mR(K) and |s(K)−z|≤E'_m diam K. Equality holds for conv({−e}∪C_α) and conv({0}∪C_α), where C_α={y: |y|≤1, y·e≥cosα} and α is a maximum point.

*Proof.* s(K)=m∫h_K(u)u dσ(u) (σ: normalized measure on the sphere), and s(K) is also the mean of the support point y(u) of K over u. Let e be the direction of s(K)−z.

(R) Let R(K)=1 and K⊂B(0,1). Replace K by its mean over the rotations about ℝe (mean of support functions) and z by (z·e)e. This changes neither s·e nor z·e, and the new body lies in B(0,1). So let K be rotationally symmetric about ℝe and z=−τe, |τ|≤1. Let ρ=sinα, 0≤α≤π/2, be the value of h_K at the unit vectors f⊥e. K has a point p=p_ee+ρf, p_e≤cosα, and K⊂{|y|≤1, |y−(y·e)e|≤ρ}. Hence for u=cosθ e+sinθ f:
 if cosθ>0: h_K(u)≤h_{C_α}(u); if cosθ<0: h_K(u)≥max(p·u, −τcosθ)≥max(cosα cosθ+ρ sinθ, −τcosθ).
With K_τ=conv(C_α∪{−τe}) this says h_K(u)u_e≤h_{K_τ}(u)u_e for all u, so s(K)·e≤s(K_τ)·e. If τ grows by δ, h_{K_τ}(u) grows by at most δ|u_e| for u_e<0 and does not grow for u_e>0; so s(K_τ)·e decreases by at most m δ∫_{u_e<0}u_e² dσ=δ/2. Hence s(K_τ)·e+τ≤s(K_1)·e+1. The support point of K_1 is u for θ<α, the point (cosα, sinα) for α<θ<(π+α)/2, and −e beyond; so the right side is E_m(α).

(D) Let diam K=1 and z=0. The mean over the rotations about ℝe contains 0 and has width at most 1 in every direction, so its diameter is at most 1 and it lies in B(0,1). Now 2ρ=h_K(f)+h_K(−f)≤1, so α≤π/6. As before h_K(u)u_e≤h_{K_0}(u)u_e with K_0=conv(C_α∪{0}), and s(K_0)·e=E'_m(α). For α≤π/6 the diameter of K_0 is 1. ∎

**Corollary 3.2.** If B(z,r)⊂K, then |s(K)−z|≤E_mR(K)−r and |s(K)−z|≤E'_m diam K−r.
*Proof.* With e as before, z−re∈K, and (s(K)−z)·e=(s(K)−(z−re))·e−r. ∎

### 3.2 Proof of Theorem 3(a)

The upper bounds are Lemma 3.1; E_d<2 and E'_d<1, because the support point is −e (resp. has first coordinate less than 1) on a set of positive measure. Lower bounds (for R this is the construction of the paper): let L⊂ℝ^{d−1} and z∈L be a body and a point with equality in Lemma 3.1 for m=d−1, and K_ε=conv(L×{0}∪B((z,0),ε)). K_ε lies in a slab of width 2ε, so (z,0) is an incentre. For ε→0, R(K_ε)→R(L), diam K_ε→diam L and s(K_ε)→(s(L),0), because s is the Gaussian mean of h_K(G)G and the projection of a standard Gaussian vector is a standard Gaussian vector. ∎

### 3.3 A projection estimate

**Lemma 3.3.** Let K⊂ℝ^d be a convex body with B(0,r)⊂K, ν a unit vector, W=h_K(ν)+h_K(−ν), s=s(K). Let s=σν+D'e' with σ≥0, D'≥0 and a unit vector e'⊥ν. Then for every q≥0
 D'+qσ ≤ s(K₀)·e'+W m(q)−rq, m(q)=¾q+¼E max(|G₁G₂|,q),
where K₀⊂ν^⊥ is the projection of K, s(K₀) is its Steiner point in ν^⊥, and G₁, G₂ are independent standard Gaussian variables.

*Proof.* Let G=G''+gν be standard Gaussian in ℝ^d, G''⊥ν, y=y(G) the support point of K in the direction G and t=y·ν∈[−a,b], where a=h_K(−ν)≥r, b=h_K(ν), a+b=W. Then h_K(G)=y·G''+gt≤h_{K₀}(G'')+gt, and by Jensen's inequality E[h_K(G)|G'']≥h_K(G'')=h_{K₀}(G''). Using the first inequality for G·e'>0 and the second one for G·e'<0 we get
 D'=E[h_K(G)G·e']≤E[h_{K₀}(G'')G''·e']+E[g(G·e')₊t]=s(K₀)·e'+E[g(G·e')₊t].
Also σ=E[y(G)·ν]=E t. So D'+qσ−s(K₀)·e'≤E[(Z+q)t], Z=g(G·e')₊, and as −a≤t≤b and E Z=0,
 E[(Z+q)t]≤b E(Z+q)₊+a E(Z+q)₋=W E(Z+q)₊−aq≤W E(Z+q)₊−rq.
Finally Z=0 with probability ½, and Z=±|G₁G₂| with probability ¼ each, so E(Z+q)₊=½q+¼(E|G₁G₂|+q)+¼E(q−|G₁G₂|)₊=¾q+¼E max(|G₁G₂|,q). ∎

### 3.4 Proof of Theorem 3(b)

Let r>0 be the inradius of K, i=0, D=|s|. We treat R; for the diameter replace R(K) by diam K and E by E'. Let R(K)=1. By Steinhagen's theorem there is a direction ν with W≤S_dr, S_d=2√d for odd d and S_d=2(d+1)/√(d+2) for even d. Write s=σν+D'e' with σ≥0 (change the sign of ν if necessary) and let first D'>0, q=σ/D'. Then D'+qσ=D√(1+q²). K₀ contains the ball of radius r about 0 in ν^⊥, R(K₀)≤1 (and diam K₀≤diam K); so s(K₀)·e'≤E_{d−1}−r by Corollary 3.2. Lemma 3.3 gives

(3.1) D√(1+q²)≤E_{d−1}+r(S_dm(q)−1−q).

Suppose D≥E_{d−1}. By Corollary 3.2 in ℝ^d, D≤E_d−r, so r≤E_d−E_{d−1}. If S_dm(q)−1−q≤0, then D√(1+q²)≤E_{d−1} by (3.1), so q=0; but S_dm(0)=S_d/(2π)<1 for d≤7, and (3.1) with q=0 gives D<E_{d−1}, a contradiction. Otherwise

(3.2) E_{d−1}(√(1+q²)−1)≤(E_d−E_{d−1})(S_dm(q)−1−q).

If D'=0, then D=σ≤W−r≤(S_d−1)r≤(S_d−1)(E_d−E_{d−1}), which is less than E_{d−1} (the largest value of the right side for 3≤d≤7 is 0.22; for the diameter 0.16). So the theorem follows from

(3.3) E_{d−1}(√(1+q²)−1)−(E_d−E_{d−1})(S_dm(q)−1−q)>0 for all q≥0, 3≤d≤7, and the same with E'.

*Check of (3.3).* m is increasing with m'≤1, and m(q)=¾q+qK₁(q)/(2π)+¼qP(|G₁G₂|<q), P(|G₁G₂|<q)=(2/π)∫₀^qK₀. For q in a cell [q₀,q₁] the left side is at least E_{d−1}(√(1+q₀²)−1)−(E_d−E_{d−1})(S_dm(q₁)−1−q₀). code/thm3_check.py evaluates this in ball arithmetic on the cells of length 1/1024 of [0,8], with enclosures of E_m, E'_m of length 4·10^{−5}, 1.4·10^{−5} (a grid of 20 000 cells and |E_m'(α)|≤1, |E'_m'(α)|≤1; indeed E_m'(α)=−sinα c_m∫_α^{(π+α)/2}sin^{m−2}+c_mcos^m(α/2) and E'_m'(α)=−sinα c_m∫_α^{α+π/2}sin^{m−2}+c_mcos^{m−1}α, and c_m<1 for m≤7). For q≥8, m(q)≤q+1/(2π) and √(1+q²)−1≥q−1 make the left side at least a linear function, which is positive at 8 and increasing. Lower bounds found on [0,8] (R; diameter):

| d | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|
| R | .0283 | .0141 | .0081 | .0029 | .0005 |
| diameter | .0173 | .0077 | .0044 | .0016 | .0004 |

This proves (b); the constants are best possible by (a). ∎

*Remarks.* 1. For d=8 inequality (3.3) fails, although S_8<2π: the method stops there, the statement probably not. For d≥10, S_d>2π. For large d the gain r in Corollary 3.2 and the loss in Lemma 3.3 should be compared by averaging over the contact normals of the inscribed ball. We conjecture that E_{d−1} and E'_{d−1} are the exact values for all d≥3.
2. The estimate of the loss is not sharp: for thin bodies W is close to 2r and the loss is r/π+o(r), while the gain is r. So thin bodies are strict local maxima of the problem.
3. *Where to attack:* the monotonicity in τ in Lemma 3.1; that the averaged body in (D) has diameter ≤1; the sign of σ and of r q in Lemma 3.3; Steinhagen's constants.

## 4. The remaining entries for D and R: the trivial bounds are not reached in any fixed dimension, and they are the limits for d→∞

Trivial bounds: two of the points g, b, s, i lie in K, so their distance is <diam K and <2R; the distance of g, b or s from o is <R, and R≤√(d/(2(d+1))) diam K (Jung), R≤w̄(K)/(2γ_d) (Linhart). Put

 j_d=√(d/(2(d+1))), σ_d=½+½E√(1−u₁²)=½+½Γ(d/2)²/(Γ((d−1)/2)Γ((d+1)/2)), β_d=1−1/(2d)

(u uniformly distributed on the unit sphere of ℝ^d); so σ_d<1, σ_3=½+π/8=0.8927.

**Theorem 4.** Let d≥3 and let K⊂ℝ^d be a convex body with diameter D and circumradius R.
(a) For Y=g, b, i, and for every other point Y∈K: |s−Y|≤E_dR and |s−Y|≤E'_dD, with the numbers E_d<2, E'_d<1 of Section 3.
(b) |s−o|≤σ_dR, |s−o|≤σ_dj_dD, |s−o|≤σ_dw̄/(2γ_d); moreover |s−o|≤0.91·w̄/(2γ_d) for all d.
(c) |b−o|≤β_dR, |b−o|≤β_dj_dD.
(d) Let Λ_d(X,Y;size) be the supremum of |X−Y|/size in ℝ^d. For d→∞
 Λ_d(s,Y;R)→2 and Λ_d(s,Y;D)→1 for Y=g, b, i; Λ_d(X,o;R)→1 and Λ_d(X,o;D)→1/√2 for X=s, b (and for X=g).

So for the pairs s,g; s,b; s,i; s,o; b,o the answer to the question "can the ratio come arbitrarily close to the trivial bound?" is: for D and R not in any fixed dimension, but there is no bound better than the trivial one that holds in all dimensions. For s,o relative to the mean width it is: no, not even for d→∞. (For g,o the corresponding statements follow from the known results: |g−o|<c_dR with c_d<1, hence |g−o|<c_dj_dD.)

*Proof of (a).* This is Lemma 3.1.

*Proof of (b).* Let o=0, R=1, s=|s|v, |s|>0. The Steiner point is the mean of the support point y(u) of K over the unit vectors u. As 0∈K, ⟨y(u),u⟩=h_K(u)≥0. Let u_v=⟨u,v⟩<0, y_v=⟨y(u),v⟩>0. Then y_v|u_v|≤√(1−y_v²)√(1−u_v²), that is y_v≤√(1−u_v²). For u_v>0 we use y_v≤1. So |s|≤½+½E√(1−u_v²)=σ_d. Jung's and Linhart's inequalities give the next two bounds.
 For the last bound let G be a standard Gaussian vector, H(x)=E[h_K(xv+G')], G'=G−⟨G,v⟩v. H is convex, H≥0 and |H'|≤1. With M=w̄/(2γ_d)=√(π/2)E h_K(G) we have M≥1, |s|=E[∂_vh_K(G)]=E H'(x) for a standard normal x, and M=√(π/2)E H(x)≥√(π/2)H(0) by Jensen's inequality. Let |s|=1−η. For X>0, with the normal density φ,
 η=E(1−H'(x))≥φ(X)∫_{−X}^0(1−H')=φ(X)(X−H(0)+H(−X))≥φ(X)(X−H(0)),
so H(0)≥X−η/φ(X). Let X=3/2; φ(X)>0.1295. If η≥0.09, then |s|≤0.91≤0.91M. If η<0.09, then M≥1.2533·(1.5−7.723η)>1.25·(1.5−7.723η), and (1−η)/M≤(1−η)/(1.25(1.5−7.723η)), which increases with η and is less than 0.91 at η=0.09. ∎

*Proof of (c).* **Lemma 4.1.** *Let p∈K and let v be a unit vector. Then d⟨b,v⟩≤(d−1)h_K(v)+⟨p,v⟩+(1/S)∫_{∂K}⟨x−p,ν⟩⟨v,ν⟩dS.*
 (Paper, Lemma on the divergence theorem on the boundary with N=0, for polytopes; both sides are continuous in K. For smooth K: the tangential part X of φ(x)(x−p), φ=h_K(v)−⟨x,v⟩≥0, κ=⟨x−p,ν⟩≥0, has the divergence (d−1)φ−⟨x−p,v⟩+κ⟨v,ν⟩−φκH with the mean curvature H≥0, and the integral of div X over ∂K is 0.)
 Let o=0, R=1, b=|b|v, and take p=0∈K. Then ⟨x,ν⟩=h_K(ν)∈[0,1]; so the last term is at most (1/S)∫_{⟨v,ν⟩>0}⟨v,ν⟩dS=|P_vK|/S≤½, because S≥2|P_vK|. So d|b|≤d−1+½. ∎

*Proof of (d).* The upper estimates are the trivial bounds and j_d<1/√2. Examples: let L be a convex body in ℝ^m, z∈L, k≥2, and

(4.1) K_ε=conv(L×{0}∪{z}×εB^k)⊂ℝ^{m+k}.

The section of K_ε over y∈L is a ball of ℝ^k with radius εf(y), where 1−f(y)=|y−z|/ρ_y and ρ_y is the length of the chord of L from z through y. So f is concave, f(z)=1 and f(y)≤1−|y−z|/diam L. In the examples below f is a Lipschitz function on L. For ε→0 (m, k fixed) the diameter, R, o and s of K_ε tend to those of L×{0} (for s see 3.2); g(K_ε)→(g_k,0) and b(K_ε)→(g_{k−1},0), where g_k∈L is the centre of mass of the density f^k on L, because the part of ∂K_ε over A⊂L has the area ε^{k−1}kω_k(∫_Af^{k−1}dy+O(ε²)). For k→∞, g_k→z, since f has its only maximum at z. In each case m is fixed and k=d−m→∞ (after ε→0); then m→∞.

(i) s and Y=g, b relative to R: L=conv({−e}∪C_α), z=−e, 0<α<π/2. Then R(L)=1 and |s−Y|/R→E_m(α), and E_m(α)→1+cosα for m→∞. Now let α→0. For Y=i use Theorem 3(a) and E_m→2.
(ii) s and Y=g, b relative to D: L=conv({0}∪C_α), z=0, α≤π/6. Then |s−Y|/D→E'_m(α)→cosα; let α→0. For Y=i use Theorem 3(a) and E'_m→1.
(iii) b and o. For R take thin cones: |b−o|/R→1−2/d. For D let L be a regular simplex in ℝ^m with circumradius 1 and z a vertex; the edge of L is √(2(m+1)/m). Then b→(z,0), o→0 and |b−o|/D→√(m/(2(m+1)))→1/√2. The same body serves for g and o.
(iv) s and o. For R take L=conv({−e}∪C_α)⊂ℝ^d itself: o=0, R=1 and s·e=E_d(α)−1→cosα. For D let L be the regular simplex as in (iii) with the vertices z=z_0, …, z_m, and now fix ε and let k→∞. Let u=(u',u'') be a random unit vector of ℝ^{m+k}. The support point of K_ε in the direction u is (z,εu''/|u''|) if ε|u''|>max_i⟨z_i−z,u'⟩, and the probability of this event tends to 1 for k→∞, as |u'|→0 in probability. Hence s(K_ε)→(z,0). By symmetry o(K_ε)=(q,0) with |q−z_i|≤R(K_ε)≤1+ε for all i; as 0 is the only point of ℝ^m with |q−z_i|≤1 for all i, |q|≤η(ε) with η(ε)→0, independently of k. Moreover diam K_ε≤√(2(m+1)/m)+2ε. So k→∞, then ε→0, then m→∞ give the limit 1/√2. ∎

*Remarks.* 1. For i, o and for the pairs of g, b, i all constants are known (paper). With Theorem 4 every entry of the table of ten pairs and four sizes in dimension d≥3 has an answer to the question about the trivial bound. The exact constants for D and R remain open for s,g; s,b; s,o; b,o (and g,o for D, d≥4), and for s,i if d≥8.
2. Thin cones give |s−g|/D→(d−1)/(2(d+1)), |s−b|/D→(d−2)/(2d), and twice these values for R. By (d) these numbers are not the suprema if d is large.
3. The bounds σ_d, β_d are not sharp. For b, o and R flat bodies L×[−ε,ε] give at least the sharp constant c_{d−1} of the pair g, o in dimension d−1.

## 5. The Steiner point and an incentre in every dimension

**Theorem 5.** For every d≥8 and every convex body K⊂ℝ^d: |s(K)−i(K)|<E_{d−1}R(K) and |s(K)−i(K)|<E'_{d−1}diam K. Hence, with Theorem 3, for all d≥3

 sup|s−i|/R=E_{d−1}, sup|s−i|/diam=E'_{d−1},

and neither supremum is attained.

The lower bounds are 3.2. The proof below is by hand except for the check of the explicit inequalities (5.4) for 8≤d≤105 and (5.8) for 100≤d≤1001 in ball arithmetic. In 3.4 the body was projected along a direction of small width; this loses too much for large d. Here we average over the projections along the contact normals of the inscribed ball.

*Notation.* E_m(α), E'_m(α), E_m, E'_m, C_α as in Section 3; c_m=1/∫₀^π sin^{m−2}; x_±=max(±x,0); φ, Φ̄(x)=∫_x^∞φ normal density and tail; G a standard Gaussian vector in ℝ^d, y(G) the support point of K in the direction G (unique almost surely). d≥8, m=d−1.

### 5.1 Lemma 3.1 with a ball

ζ_m(α)=m c_m∫_{(π+α)/2}^π(|cosθ|−cos²θ)sin^{m−2}θdθ, Z_m(α)=m c_m∫_{π/2+α}^π|cosθ|sin^{m−2}θdθ=(m/(m−1))c_mcos^{m−1}α. Both decrease in α.

**Lemma 5.1.** Let L⊂ℝ^m be compact and convex, B(z,r)⊂L, e a unit vector. Then
 R(L)≤1: (s(L)−z)·e≤max_α[E_m(α)−r(1+ζ_m(α))]; diam L≤1: (s(L)−z)·e≤max_α[(1−r)E'_m(α)−rZ_m(α)] (0≤α≤π/2).

*Proof.* As for Lemma 3.1; we use its notation (mean over the rotations about ℝe; z=−τe; ρ=sinα). (R) For cosθ<0 now h_L(u)≥max(cos(θ−α), τ|cosθ|+r). Again (s−z)·e does not decrease if τ is replaced by its largest value 1−r. Then τ|cosθ|+r=|cosθ|+r(1−|cosθ|), and |cosθ|≥cos(θ−α) for θ≥(π+α)/2; so the value is at most E_m(α)−r−rζ_m(α). (D) z=0. If x∈L, then −rx/|x|∈L; so |x|≤1−r. Hence L⊂B(0,1−r), and with ρ=(1−r)sinα: h_L(u)≤(1−r)h_{C_α}(u) for cosθ>0 and h_L(u)≥max((1−r)cos(θ−α), r) for cosθ<0. For θ>π/2+α the second number is larger. ∎

*Monotonicity.* E_m'(α)=c_mcos^m(α/2)−sinα·P(α), P(α)=c_m∫_α^{(π+α)/2}sin^{m−2}, and E'_m'(α)=c_mcos^{m−1}α−sinα·P'(α), P'(α)=c_m∫_α^{α+π/2}sin^{m−2}. The programs check that each derivative has exactly one change of sign on [0,π/2], from + to −, and that for m≥7 the maximum of E'_m(α) over [0,π/2] is attained at a point <π/6. (c_mcos^m(α/2)/sinα and c_mcos^{m−1}α/sinα decrease; P increases as long as 2sin(α/2)≤2^{−1/(m−2)} and decreases afterwards; P' increases on [0,π/4], decreases on [π/4,π/2] and is ≥½. So it is enough to compare a few values.)

Let Δ=E_d−E_{d−1} (case R), Δ=E'_d−E'_{d−1} (case D). By Corollary 3.2 a body with |s−i|≥E_{d−1}R, R=1 (resp. |s−i|≥E'_{d−1}diam, diam=1) has inradius r≤Δ. Let E=E_{d−1}, resp. E=E'_{d−1}. By Lemma 5.1 there is an explicit number g with

(5.1) (s(L)−z)·e≤E−g r for all L⊂ℝ^{d−1}, B(z,r)⊂L, 0<r≤Δ, R(L)≤1 (resp. diam L≤1):

if α_+ is larger than the maximum point and E−E_m(α_+)≥Δζ_m(α_+), then g=1+ζ_m(α_+) is admissible; in case D: if (1−Δ)(E−E'_m(α_+))≥ΔZ_m(α_+), then g=E+Z_m(α_+).

### 5.2 Averaging over the contact normals

Let R(K)=1 (resp. diam K=1), i=0, r the inradius, and suppose D:=|s(K)|≥E. Let ν_1,…,ν_N be unit vectors, N≤d+1, with weights μ_k>0, Σμ_k=1, Σμ_kν_k=0, h_K(ν_k)=r (contact normals of the ball). Put ŝ=s/D, X=G·ŝ, c_k=ŝ·ν_k, p_k=√(1−c_k²), g_k=G·ν_k, t_k=y(G)·ν_k. Then t_k≤r, Dc_k=s·ν_k≤r, so c_k≤δ:=r/D, and Σμ_kc_k=0; hence Σμ_k(c_k)_−=Σμ_k(c_k)_+≤δ. The numbers π_k=μ_k(1−t_k/r) are ≥0, Σπ_k=1, and

(5.2) μ_kt_k=r(μ_k−π_k), Σ_kμ_k(t_k)_−≤Σ_kμ_k(t_k)_+≤r.

*One projection.* Let |c_k|<1 and e_k=(ŝ−c_kν_k)/p_k, a unit vector ⊥ν_k. Let K_k be the projection of K on ν_k^⊥ and G'=G−g_kν_k. K_k contains the ball of radius r about 0, R(K_k)≤1 (diam K_k≤1), and E[h_K(G')G·e_k]=s(K_k)·e_k≤E−gr by (5.1). Moreover g_k·(y(G')·ν_k)≤h_K(G)−h_K(G')≤g_kt_k(G). For G·e_k>0 use the upper, for G·e_k<0 the lower bound; g_k is independent of G' and has mean 0. So

(5.3) D p_k=E[h_K(G)G·e_k]≤E−gr+E[(G·e_k)_+g_kt_k].

*The sum.* Let 0<θ<1, Γ={k: c_k≥−θ}, a=Σ_Γμ_k(c_k)_−, b=Σ_{k∉Γ}μ_k|c_k|; a+b≤δ and μ(Γ)≥1−b/θ. Multiply (5.3) by μ_kp_k and add over Γ. As p_k(G·e_k)=X−c_kg_k, D≥E and p_k−p_k²≤c_k²/2,
 grΣ_Γμ_kp_k≤(E/2)Σ_Γμ_kc_k²+T₁+T₂, T₁=Σ_Γμ_kE[X_+g_kt_k], T₂=Σ_Γμ_kE[((X−c_kg_k)_+−X_+)g_kt_k].
(i) Σ_Γμ_kc_k²≤δ²+θa=:C, Σ_Γμ_kp_k≥1−b/θ−C; as E≤r/δ, (E/2)Σ_Γμ_kc_k²≤r((a+b)/2+θa/(2δ)).
(ii) By (5.2) Σ_Γμ_kg_kt_k≤rΣ_Γμ_kg_k+r max_Γ(−g_k)_+. E[X_+g_k]=c_k/2, so the first sum contributes rb/2. For X>0 and k∈Γ, (−g_k)_+≤θX+(−w_k)_+ with standard normal variables w_k=G·(ν_k−c_kŝ)/p_k independent of X. So T₁≤r(b/2+θ/2+κ_N/√(2π)), where κ_N is an upper bound for E max_{k≤N}(w_k)_+: κ_N=x+N(φ(x)−xΦ̄(x)) with any x≥0.
(iii) |(X−c_kg_k)_+−X_+|≤|c_kg_k|, and a look at the signs shows ((X−c_kg_k)_+−X_+)g_kt_k≤(c_k)_−g_k²(t_k)_++(c_k)_+g_k²(t_k)_−. So by (5.2) T₂≤ra+δrM₂, M₂≥E max_{k≤N}g_k²; M₂=x²+2N((1−x²)Φ̄(x)+xφ(x)) for any x≥0.
Divide by r. The result is linear in (a,b) on {a,b≥0, a+b≤δ}; with θ=√(2gδ) the vertex (δ,0) is the worst one, and
 g≤κ_N/√(2π)+θ+δ(3/2+M₂+g(δ+θ)).
The right side increases with δ, and δ≤Δ/E. So we have a contradiction if

(5.4) κ_N/√(2π)+√(2gδ)+δ(3/2+M₂+g(δ+√(2gδ)))<g for δ=Δ/E, N=d+1.

code/thm5_check.py verifies (5.4) for 8≤d≤105 in both cases; the smallest difference of the two sides is 0.15 (R) and 0.046 (D). For large d (5.4) is false, since κ_N grows like √(2logN) and g→1. ∎ (8≤d≤105)

### 5.3 Large d: the loss in one projection

In (5.3) nothing was gained from G·e_k<0. For large d this gain cancels most of the loss. Let k be fixed with |c_k|<1, ν=ν_k, e=e_k, and let u=cosθe+sinθω, θ∈[0,π], ω a unit vector ⊥e,ν (u is a unit vector of ν^⊥≅ℝ^m). Write G=|G''|(u+ξν), G''=G−g_kν, ξ=g_k/|G''|. u is uniformly distributed on S^{m−1} and independent of (|G''|,ξ). Let 𝔼 be the expectation for uniform ω and for ξ with the law F↦E[|G''|²F(ξ)]/m; its density is a constant times (1+ξ²)^{−(m+3)/2}. In case R let the circumcentre of K be the origin, in case D let i=0; z=i. With y=y(u+ξν) put

 x_e(θ)=𝔼[y·e], x_ω(θ)=𝔼[y·ω], τ(θ)=𝔼[ξ(y·ν)], H(θ)=𝔼h_K(u+ξν)=cosθx_e+sinθx_ω+τ.

y·ν is nondecreasing in ξ, so τ≥0. Let λ=1 (R), λ=1−r (D). As K⊂B(0,λ), x_e²+x_ω²≤λ² (Jensen). With dσ=c_msin^{m−2}θdθ and E|G''|²=m

(5.5) (s(K)−z)·e=m∫_0^πH(θ)cosθdσ−z·e, m∫f(θ)τ(θ)dσ=E[|G''|f(θ)g_kt_k] for bounded f (cosθ=G·e/|G''|).

(A constant shift of y changes nothing in the second formula.) Every y in the mean for θ may be tested in the direction for another θ'; hence

(5.6) H(θ')≥cosθ'x_e(θ)+sinθ'x_ω(θ)+τ(θ).

Let q_e,q_ω,τ₀ be the values of x_e,x_ω,τ at θ=π/2, and q=max(q_ω,0)=:λsinα', 0≤α'≤π/2. As H(π/2)≥r (ball), q_ω>−τ₀. Let U(θ)=cos(θ−α') for θ≥α' and U=1 for θ≤α'.

*(a) θ<π/2.* Let η=(τ(θ)−τ₀)_+. Then H(θ)≤λU(θ)+τ₀+ηχ(θ), where χ=1 for θ<α' and χ=min(1, 1−sinθ+cosθtanα') for θ≥α'. Proof: (5.6) with θ'=π/2 says x_ω+τ≤q_ω+τ₀. If x_ω≤q and τ≤τ₀, then H≤τ₀+max_{s≤q}(cosθ√(λ²−s²)+sinθs)=τ₀+λU. If x_ω>q, then τ≤q+τ₀−x_ω, and H≤cosθ√(λ²−q²)+sinθq+τ₀−(1−sinθ)(x_ω−q)≤λU+τ₀. If x_ω≤q and τ=τ₀+η, then x_ω≤q−η and H≤τ₀+η+max_{s≤q−η}(cosθ√(λ²−s²)+sinθs); this is ≤τ₀+η+λU, and for θ≥α' the maximum is at s=q−η, where √(λ²−s²)≤λcosα'+ηtanα'.

*(b) θ>π/2.* By (5.6) with base π/2, H(θ)≥cosθq_e+sinθq_ω+τ₀≥λcos(θ−α')+τ₀', where τ₀'=τ₀ if q_ω≥0, and τ₀'=0 (α'=0) otherwise. Also H(θ)≥(z·e)cosθ+r.

Insert this into (5.5). As in 5.1, −z·e may be replaced by 1−r in case R, and then (1−r)|cosθ|+r≥|cosθ|. With M_+=m∫_0^{π/2}cosθdσ=mc_m/(m−1), u_k:=τ₀M_+ and

 v_k=E[(G·e)_+g_kt_k]≥0, w_k(α)=E[(G·e)_+(cosθtanα+cos²θ/cos²α)g_kt_k]≥0

(for all θ<π/2, χ≤1 and χ≤cosθtanα'+cos²θ/cos²α') we get

(5.7) R: Dp_k≤E_m(α')−r+u_kcos^{m−1}(α'/2)+min(v_k,w_k(α')); D: Dp_k≤(1−r)E'_m(α')+u_kcos^{m−1}α'+min(v_k,w_k(α')).

(The terms with τ₀ are τ₀M_+−τ₀'m∫_{π/2}^{x}|cosθ|dσ, x=(π+α')/2 resp. π/2+α', because for these θ the first of the two lower bounds is the larger one even without τ₀'.)

### 5.4 Averages

Let 0<c₀≤0.1, δ≤c₀ and Γ'={k: |c_k|≤c₀}; μ(Γ')≥1−δ/c₀. κ_N, M₂ as in 5.2; K₂,M₂,M₃,M₄ are upper bounds for the moments of order 1,…,4 of max_{k≤N}|w_k|, w_k standard normal. p₀²=1−c₀².

(v) As in 5.2: Σ_{Γ'}μ_kv_k≤rV, V=[κ_N/√(2π)+c₀/2+δ(3/2+M₂)]/p₀.

(u) *Σ_{Γ'}μ_ku_k≤rU, U=((m+1)/(m−1))(2π)^{−1/2}[(κ_N+1.6/E)/p₀²+2.3/E].* Proof. Let V_k=G−(G·e_k)e_k=g_kν_k+Z, Z∈ℝ^{m−1}. E[g_ky(V_k)·ν_k] is E|Z| times the mean of ξy(ω+ξν)·ν with the density const·(1+ξ²)^{−(m+1)/2}. The even part of this function of ξ is ≥0; comparing the two densities, τ₀≤((m+1)/m)E[g_ky(V_k)·ν_k]/E|Z|, and c_m=E|Z|/√(2π). So u_k≤((m+1)/(m−1))(2π)^{−1/2}A_k, A_k=E[g_ky(V_k)·ν_k]. Let V=G−Xŝ, ν_k'=(ν_k−c_kŝ)/p_k, w=V·ν_k'. The rotation of the plane of ŝ,ν_k with ŝ→e_k, ν_k'→ν_k maps V to a vector with the law of V_k and moves V by at most 1.002|c_kw|. Integration by parts in w gives A_k=E[(w²−1)h_K(rotated V)]≤A_k'+1.15|c_k|, A_k':=E[(w²−1)h_K(V)]=E[w y(V)·ν_k']≥0, since h_K is 1-Lipschitz and E|w³−w|≤1.138. As V·ν_k=p_kw and y·ν_k=p_ky·ν_k'+c_ky·ŝ, E[(V·ν_k)(y(V)·ν_k)] differs from p_k²A_k' by at most 0.8|c_k|. By (5.2), applied to the points y(V)−i, Σ_kμ_k(V·ν_k)((y(V)−i)·ν_k)≤r max_k(−V·ν_k)_+. Sum up, with Σμ_k|c_k|≤2δ and δ≤r/E.

(w) *Σ_{Γ'}μ_kw_k(α)≤rW(α)*,
 W(α)=tanα{1/(2√(2πm))+√(3/m)p₀^{−2}[½K₂+.8c₀+2c₀(.8c₀²+c₀K₂+.4M₂)+4c₀²(1.6c₀³+M₃)]+e}+cos^{−2}α{.8/(m√(2π))+3m^{−1}p₀^{−3}[1.5c₀+.8K₂+3c₀(3c₀²+M₂)+3c₀²(6c₀³+1.6M₃)+8c₀³(3c₀⁴+M₄)]+e}, e=(d+2)√N e^{−.107m}.
Proof. w_k is a mean of F_kg_kt_k with F_k=(G·e_k)_+²/|G''_k| and (G·e_k)_+³/|G''_k|², which are independent of g_k. By (5.2) Σμ_kF_kg_kt_k≤r[Σμ_kF_k(g_k)_++max_{Γ'}F_k(g_k)_−]. The means of the F_k are ≤1/(2√m) and ≤.8/m. If |G''_k|²≥m/3 for all k, use |G''_k|^{−1}≤√(3/m), (G·e_k)_+≤(X_++c₀|g_k|)/p₀ and |g_k|≤c₀|X|+max|w_j|, where the w_j are independent of X, and multiply out. The complement has probability ≤Ne^{−.2159m}; there F_k≤|G| and Schwarz' inequality gives e.

### 5.5 End of the proof for d≥100

Suppose D≥E. Let α_−<α_+ be such that E_m(α)≤E−γ (resp. E'_m(α)≤E−γ) for all α∉[α_−,α_+], γ>0. C_−=cos^{m−1}(α_−/2) (R), cos^{m−1}α_− (D). For k∈Γ' we have 1−p_k≤.51c_k². If α'=α'_k∈[α_−,α_+], then (5.7) gives r≤u_kC_−+w_k(α_+)+.51Ec_k² (in case D: rE≤…). If α'∉[α_−,α_+], then γ≤u_k+v_k+.51Ec_k². By 5.4 and EΣ_{Γ'}μ_kc_k²≤r(δ+c₀), the second alternative holds for a set of indices of measure ≤r(U+V+.51(δ+c₀))/γ. Adding the first one over the other indices in Γ' we get a contradiction if

(5.8) 1−δ/c₀−(U+V+.51(δ+c₀))Δ/γ>UC_−+W(α_+)+.51(δ+c₀), in case D with the left side multiplied by E,

for δ=Δ/E. *This is verified by code/thm5_check.py with c₀=.02 for 100≤d≤1001;* the smallest differences are 0.04 (R) and 0.15 (D), at d=100, and 0.85, 0.87 at d=1001.

*d≥1002.* Let L=log m≥6.9. Let β(α)=c_m∫_{(π+α)/2}^πsin^{m−2}. Then E_m(α)=(1+cosα)(1−β(α))+T(α), 0≤T(α)≤(1−cosα)c_m∫_0^αsin^{m−2}≤½(1−cosα). Let ε=2−E_m.
1. ε≤4.05L/m: take sin²(α/2)=2L/(m−3) and β≤c_me^{−(m−3)s²/2}/((m−3)s), s=sin(α/2), c_m≤√((m−1)/(2π)).
2. Δ≤16.3L/m²: E_m increases with m (Lemma 3.1 for lower-dimensional sets), so Δ≤E_d(α)−E_{d−2}(α) for the maximum point α of E_d. The recursion for ∫sin^{d−2} gives c_dcos^{d−3}(α/2)sin(α/2)/(d−2) for the difference of the β's, T decreases, and E_d'(α)=0 gives c_dcos^d(α/2)≤sinα. So Δ≤4sin²(α/2)/(d−2), and sin²(α/2)≤2−E_d because 2−E_d≥½(1−cosα).
3. α_−: sin²(α_−/2)=L/(2m). C_−≤e^{−(m−1)L/(4m)}, and β(α_−)≥.2547m^{−1/4}/√L (integrate over [s,2s] and use 1−x≥e^{−x−x²}). For α≤α_−, E_m(α)≤2−2β(α_−)+10^{−100}.
4. α_+: 1−cosα_+=16.2L/m. For α≥α_+, E_m(α)≤2−½(1−cosα)≤2−8.1L/m.
So γ≥min(2β(α_−)−ε, 4.05L/m)−10^{−100}. In case D in the same way: 1−E'_m≤1.03L/m, Δ≤sin²α/(cosα(d−2))≤4.2L/m², sin²α_−=L/(2m), 1−cosα_+=4.12L/m, γ≥min(β−1.03L/m, 1.03L/m)−10^{−100}. Finally κ_N≤√(2log(N+1)), and E exp(¼max w_k²)≤√2N gives K₂²≤M₂≤4L₁, M₃≤8L₁^{3/2}, M₄≤16L₁², L₁=L+.36. With these bounds every term on the right side of (5.8) decreases in m, and the left side increases. For m=1001 (code/thm5_tail.py):

| | ε | Δ | γ | C_− | U | V | W | left | right |
|---|---|---|---|---|---|---|---|---|---|
| R | .0280 | 1.13·10^{−4} | .0065 | .179 | 2.28 | 1.50 | .129 | .931 | .545 |
| D | .0072 | 2.9·10^{−5} | .0071 | .179 | 3.06 | 1.50 | .069 | .972 | .624 |

So (5.8) holds for all d≥1002. This proves Theorem 5. ∎

*Tests (no part of the proof).* code/thm5_test.py: (5.3) and (5.7) for 60 random polytopes in ℝ⁴ and all their contact normals.

*Where to attack.* (1) (5.2) and (ii), (iii) in 5.2. (2) The law of ξ and the second formula in (5.5). (3) The three cases in 5.3(a). (4) The comparison of A_k and A_k' in 5.4(u). (5) The two alternatives in 5.5.

## 6. The boundary centroid and the circumcentre relative to the mean width: d = 10, 11

**Theorem 6.** Let d=10 or d=11. For every convex body K⊂ℝ^d: |c(∂K)−o(K)|<((d−2)/(2dγ_d))w̄(K), and the constant is best possible.

For d≥12 this is Theorem B of HIGHER_2.md ("[H]" below). So it holds for all d≥10. (d=3: false, [H, 2.9]. d=4,…,9: open, see 6.5.) Sharpness: thin cones, [H, 2.8].

*Notation.* n=d−1, o(K)=0, R(K)=1, b=c(∂K), M=w̄/(2γ_d), S=|∂K|, Q=|K|/S, E_S the mean with respect to the surface measure, ν the outer normal. p_j∈K, |p_j|=1, λ_j>0, Σλ_j=1, Σλ_jp_j=0 (contact points). G standard Gaussian; M=√(π/2)E h_K(G). ρ=(d/(d−2))|b|. *Suppose M≤ρ.* We know M>1.

### 6.1 A point q of K without a loss

a=E_S[h_K(ν)ν], 𝒜=E_S[ν⊗ν]. For p∈K let e_p=E_S[((x−p)·ν)ν]=a−𝒜p; |e_p|≤E_S[(x−p)·ν]=dQ. By Lemma 4.1, d b·u≤n h_K(u)+p·u+e_p·u for all u, that is

(6.1) (d b−e_p−p)/n∈K for every p∈K.

(6.2) dQ≤γ_dM. (Alexandrov–Fenchel: the quermassintegrals W₀=|K|, W₁=S/d, …, W_{d−1}=ω_dw̄/2, W_d=ω_d are log-concave, so W₀/W₁≤W_{d−1}/W_d.)

Let p̄ be a minimum point of F(p)=p·(d b−a)+½p·𝒜p on conv{p_j}, and z=∇F(p̄)=d b−e_{p̄}. Then (p_j−p̄)·z≥0 for all j. z≠0, because otherwise |b|≤Q and ρ<1. Let v=z/|z|, ζ=|z|/(d−2), τ_j=p_j·v, t=−p̄·v. So t=−min τ_j, 0≤t≤1, and q=(z−p̄)/n∈K. As q·v≤1,

(6.3) ζ≤1+(1−t)/(d−2); (6.4) ρ=|z+e_{p̄}|/(d−2)≤ζ+dQ/(d−2)≤ζ+ϑM, ϑ=γ_d/(d−2).

With 1<M≤ρ: ζ≥1−ϑ and M≤ζ/(1−ϑ).

**Lemma 6.1.** Let c=((d−2)/n)ζ and let ϕ:ℝ→ℝ be continuous, at most linearly growing, ϕ(0)≤c and
(6.5) βϕ(α)+αϕ(−β)≤(α+β)[max(α, c+β/n)+(1−1/n)β] for α,β>0.
Then M≥Σ_jλ_jJ_ϕ(τ_j)+t/(2n), J_ϕ(τ)=¼∫_{−π/2}^{π/2}ϕ(τ+√(1−τ²)tanθ)cosθdθ.
*Proof.* M=√(π/2)E[(h_K(G)+h_K(−G))1_{G·v>0}]. Let σ=G·v>0, p_j·G=σm_j, α=max m_j, β=−min m_j, −p̄·G=σm̄; m̄≤β. K contains the p_j and q, and q·G=σ(c+m̄/n). So h_K(G)+h_K(−G)≥σ[max(α,c+m̄/n)+β]≥σ[max(α,c+β/n)+(1−1/n)β]+σm̄/n. The first term is ≥σΣλ_jϕ(m_j): since Σλ_jm_j=0, Σλ_jϕ(m_j) is a mean of the numbers (|m_j|ϕ(m_i)+m_iϕ(m_j))/(m_i+|m_j|), m_i>0>m_j, and of ϕ(0), and the right side of (6.5) increases in α and β. Integrate: √(π/2)E[−p̄·G;G·v>0]=t/2, and √(π/2)E[σϕ(p_j·G/σ);σ>0]=J_ϕ(τ_j). ∎
(This is the method of the paper for g and o. There every contact point has its own q_j; here this would cost a term of order Q in M. With one point p̄ nothing is lost in M; only (6.4) contains Q.)

### 6.2 The case t≤0.9

(6.6) *For 0≤t≤.9 and 1−ϑ≤ζ≤1+(1−t)/(d−2): M>ζ/(1−ϑ).* This contradicts (6.4). By Lemma 6.1 it is enough to find for each (ζ,t) a function ϕ with (6.5) and a number C with J_ϕ(τ)−Cτ+t/(2n)>ζ/(1−ϑ) for −t≤τ≤1. If ϕ satisfies (6.5) for one ζ, then for all larger ζ. So one ϕ can be used on a rectangle. The program code/thm6_check.py covers the region by 886 (d=10) and 292 (d=11) rectangles. ϕ is piecewise linear with 94 nodes on each half line, found by linear programming. Then it is checked:
 (6.5): on each cell of the node grid (α,β) the difference of the two sides, with one of the two terms of the maximum, is α² or α²+(1−1/n)β² or β² plus a bilinear function; so it is bounded below by its values at the vertices minus h²/4-terms. For |m|≥16 ϕ is linear through 0, and the condition is one for quadratic polynomials.
 J_ϕ: for ϕ=A+Bm+½Σδ_i|m−m_i| we have J_ϕ(τ)=½A+½Bτ+¼Σδ_i√(1−2m_iτ+m_i²). The square roots are concave in τ; on small intervals they are replaced by chords (δ_i>0) or tangents (δ_i<0).
The smallest excess is 1·10^{−5} (d=10), 7·10^{−3} (d=11); the arithmetic is double precision, all inequalities are required with a margin of 10^{−9}.

### 6.3 A linear gain for t near 1

**Lemma 6.2.** Let p₀ be a contact point with p₀·v=−t, e=−p₀, ε=1−t≤.055. Then M−ζ≥ε/(1.3(d−2)).
*Proof.* Let J(χ) be the function (1.2) of [H]; by [H, Lemmas 1.3, 1.4, proof of 1.5, 1.6], for every x∈K, 0<|x|≤1,
 M≥Σλ_jJ(∠(p_j,x))−½(1−|x|), J≥1, J(χ)−1≥½(sin(χ/2)+cos(χ/2)−1)≥.207sinχ for χ≤π/2, and J(χ)−1≥.17sin²χ for all χ.
Take the mean of these inequalities for x=q and x=p₀. Let 𝑞̂=q/|q|, φ=∠(𝑞̂,e), s=sin(φ/2), and let w be the unit vector in the direction 𝑞̂+p₀; 𝑞̂·w=p₀·w=s. For every j let S_j=½[J(∠(p_j,q))+J(∠(p_j,p₀))−2]/.1035. If p_j·x≥0 for x=𝑞̂ or x=p₀, let r_j be the length of the component of p_j orthogonal to x; then S_j≥r_j and p_j·w≥s(1−r_j)−r_j. Otherwise both angles are in [π/2,π/2+φ], S_j≥1 (φ≤.37 and .17cos²(.37)>.1035) and p_j·w≥−1. In both cases p_j·w≥s−(1+s)S_j. Hence Σλ_jS_j≥s/(1+s), and M≥1+.1035s/(1+s)−¼(1−|q|), where 1−|q|≤1−q·v=(ε−(d−2)(ζ−1))/n. As ζ−1≤ε/(d−2), M−ζ≥.1035s/(1+s)−ε/(d−2). Finally ∠(v,e)=arccos t≥√(2ε), and the angle between q and v is at most arcsin(√(1−t²)/(n|q|)), n|q|≥(d−2)ζ+t≥8.6; so φ≥.885√(2ε) and .1035s/(1+s)≥.225ε for ε≤.055. This is ≥(1+1/1.3)ε/(d−2). ∎

For .9≤t≤.945 the inequality M−ζ≥ε/(1.3(d−2)) is verified by the same program as (6.6). So for t≥.9, by (6.4),

(6.7) dQ≥(d−2)(M−ζ)≥ε/1.3.

### 6.4 The case t≥0.9

Let p₀, e be as in Lemma 6.2 (e·v=t), and for 0≤y≤2 let K_y={x∈K: x·e=1−y}, b̄(y) its mean half-width in ℝ^n, p(y), v(y) its surface area and volume in ℝ^n, ϱ(y)=(p(y)/(nω_n))^{1/(n−1)}, ϱ=max ϱ(y), σ=ϱ(y)/ϱ. ϱ(y) is concave, nv≤pϱ(y), ϱ(y)≤b̄(y), Q≤ϱ/n (as in [H, 2.5]).

(1) *Thin tip.* K contains −e and K_y; so M≥1−y/2+kb̄(y), k=√(π/8)E|G'|, G' Gaussian in ℝ^n (k=1.8285 for d=10, 1.9328 for d=11). By (6.3), (6.4), (6.7): kϱ(y)≤(ε+dQ)/(d−2)+y/2≤2.3(d/n)ϱ/(d−2)+y/2. With y=ϱx: σ≤.175+.2735x (d=10), σ≤.146+.2588x (d=11). For y at the maximum of ϱ(y) (y≤2, ε≤.1, dQ≤γ_dM, M≤1.05): ϱ≤.573.
(2) *Position of b.* Φ(y)=(|∂(K∩{x·e≤1−y})|/S)^{1/n} is concave on [0,2], Φ(0)=1. As in [H, 2.4], b·e=1−∫_0^2Φ^n+Q=1−2/d−𝒢+Q with, for f=Φ(s₀),
 𝒢≥(1/d)[s₀(1+f+…+f^{n−1})−2(1−f^n)] for every s₀∈(0,2).
(3) z·e=(d−2)ζt and z·e=d b·e−e_{p̄}·e≤d−2−d𝒢+2dQ. By (6.4) and M>1, (d−2)ζ≥d−2−dQ. So d𝒢≤(d−2)ε+3dQ≤(1.3(d−2)+3)(d/n)ϱ, that is 𝒢≤1.49ϱ (d=10), 𝒢≤1.48ϱ (d=11).
(4) *The area near the tip.* Let s₀=2ϱ. As in [H, (2.12)] S(1−f^n)≤∫_0^{s₀}[Ap+2nv/(2−y)]dy, A²=1+|α|², |α|²≤(1−h)/(1+h), h=h_K(e)≥q·e≥((d−2)ζt+2t²−1)/n≥.83; so A≤1.05. For y≤s₀: 2nv/(2−y)≤.97p. And S≥∫p≥p_max(1+h)/n≥1.83p_max/n. By (1), ∫_0^2σ^{n−1}dx≤.0217 (d=10), ≤.0065 (d=11). So 1−f^n≤.216ϱ (d=10), ≤.073ϱ (d=11), and with ϱ≤.573 the sum 1+f+…+f^{n−1} is ≥8.4, ≥9.8. By (2) 𝒢≥1.63ϱ (d=10), 𝒢≥1.76ϱ (d=11). This contradicts (3). ∎

### 6.5 The remaining dimensions

d=9: (6.6) is true for t≥.52, but the same estimate of e_{p̄} by (6.2) is too weak for smaller t (the linear programming bound is M≥1.018ζ, needed is 1.041ζ). For d≤8 it is too weak for all t. The loss is only in |e_{p̄}|≤dQ≤γ_dM; equality in the two inequalities is attained for different bodies (cones and balls). d=4: the inequality would imply Theorem A of [H] (g and o in ℝ³), because for flat bodies L×[−δ,δ] c(∂K) tends to the centroid of L. Numerically the inequality is true for 4≤d≤9, with a positive margin away from thin cones. In dimension 3 the supremum is larger than 1/3: thin cones over a disc of radius η with the height 2 have |b−o|/M=⅓(1+(1−π/4)η+O(η²)), and flat bodies over the planar set of the paper have the quotient .3352.

## 7. Steiner point and centroids relative to D and R: thin cones are not optimal in large dimensions

Thin cones give |s−g|/diam→(d−1)/(2(d+1)), |s−b|/diam→(d−2)/(2d), and twice these values relative to R. Theorem 4(d) shows that these are not the suprema for large d. Here are explicit bounds.

**Theorem 7.** (a) sup|s−g|/diam>(d−1)/(2(d+1)) for every d≥7, and sup|s−g|/R>(d−1)/(d+1) for every d≥9.
(b) sup|s−b|/diam>(d−2)/(2d) for every d≥8, and sup|s−b|/R>(d−2)/d for every d≥10.

*Proof.* Let L⊂ℝ² be a convex body in the strip 0≤y≤H with the bottom edge I₀={|x|≤a, y=0}, ℓ₀=2a, let k≥1 and K_ε=conv(L×{0}∪I₀×εB^k)⊂ℝ^{k+2}. The section of K_ε over a point of L is a ball of radius εf, where f is the function on L with {f≥t}=(1−t)L+tI₀. As in the proof of Theorem 4(d), for ε→0 s(K_ε)→s(L), diam and R tend to those of L, g(K_ε) tends to the centre of mass of the density f^k, and for k≥2 c(∂K_ε) tends to the one of f^{k−1}. With A=|L|, M=∫_Ly: |(1−t)L+tI₀|=(1−t)²A+t(1−t)ℓ₀H, and the integral of y over this set is (1−t)³M+t(1−t)²ℓ₀H²/2. So the height of the centre of mass for f^k is

(7.1) ḡ_k=r_k/(k+3), r_k=(6M+kℓ₀H²)/(2A+kℓ₀H).

As 3M>AH, r_k decreases and tends to H. The Steiner point of L has the height s=H/2+(1/π)∫_0^H arctan(R'(y))dy, if L={|x|≤R(y)}.
*Diameter.* Let R(y)=min(a+μy, √(1−y²)−a), a=.0646, μ=.5198, H=√(1−a²). The two arcs have the centres (∓a,0) and the radius 1, and 2R≤.991. The distance of two points of L is largest for extreme points of L: a lower corner and a point of the opposite arc have the distance 1, all other pairs (two points of the arcs, T≤y≤H, H−T<.17) a smaller one. So diam L=1. In dimension d=k+2 the difference of (s−ḡ_k) and (d−1)/(2(d+1))=½−1/(k+3) is s−½+(1−r_k)/(k+3). Here s=.56…>½. If r_k≤1, it is positive; as long as r_k>1, it increases with k. For k=5 it is >3.9·10^{−4} (ball arithmetic, code/thm7_check.py). So it is positive for all k≥5.
*Circumradius.* Let L be the part of the unit disc bounded by the chord of length 2a at the bottom, the arc of the points with the height ≥c above the centre, and the two segments that join them; a=.131, c=.7543. Then R(L)=1, s>1, and the difference is s−1+(2−r_k)/(k+3), which is >1.7·10^{−3} for k=7 and therefore positive for all k≥7.
(b) The centre of mass for f^{k−1} in dimension d is the one for g in dimension d−1, and (d−2)/d=((d−1)−1)/((d−1)+1). ∎

*Remark.* For smaller d no body is known with a larger quotient than thin cones (numerical search among such bodies: the difference is −.014 for d=6 relative to the diameter, −.012 for d=8 relative to R). We conjecture that thin cones are optimal for s,g if d≤6 (diameter; for d=2 this is a theorem of the paper) and for s,b if d≤7. For large d the exact constants belong to free boundary problems; no closed formula is to be expected.


## 8. The Steiner point and the circumcentre: the constants increase with the dimension

By Theorem 4 the trivial bounds are not reached for the pair s, o. In the plane the exact constants are 1/π (R), 1/(2π) (diameter), both for half-discs, and ϰ=.194512… (mean width) (theorem of the paper). For d≥2 let

A_d=sup|s−o|/R, A'_d=sup|s−o|/diam, Ā_d=sup|s−o|/(w̄/(2γ_d)) (convex bodies in ℝ^d).

So A_2=1/π, A'_2=1/(2π), Ā_2=2γ_2ϰ=4ϰ/π=.24766…

**Theorem 8.** (a) A_2<A_3<A_4<…, and A_d→1. For d≥2 A_d is attained. If |s−o|=A_dR, o=0, R=1 and e=s/|s|, then K contains a neighbourhood of e in the unit sphere.
(b) Ā_d>Ā_2 for every d≥3.
(c) A'_d≥½A_d>1/(2π) for every d≥3.

So the planar constants, and in general the constants of the dimension d−1, are not the constants of the dimension d for R; the optimal bodies are neither polytopes nor limits of cones, nor contained in a hyperplane. They are solutions of a free boundary problem: the boundary of the set K∩S^{d−1} near e is not known. We do not expect a closed formula.

*Conventions.* All compact convex sets with more than one point are admitted. s, o, R and w̄/(2γ_d) of a set do not depend on the dimension of the space in which it lies (3.2). So A_d≤A_{d+1}, Ā_d≤Ā_{d+1}. Let o=0, R=1; this means K⊂B and 0∈conv(K∩∂B); let P⊂K∩∂B be a finite set with 0∈conv P. For a unit vector e, s(K)·e=E[h_K(G)G_e], and h_K≥0.

*Proof of (a).* The sets with o=0, R=1 form a compact set, and s is continuous. So A_d is attained. A_d≤σ_d<1, and A_d→1 by Theorem 4(d).

Let D≥2, let K⊂ℝ^D be a set with |s(K)|=A_D and e=s/|s|. If K'⊃K, K'⊂B, then o(K')=0, R(K')=1, so

(8.1) E[(h_{K'}−h_K)(G)G_e]=s(K')·e−s(K)·e≤0.

*Step 1: e∈K.* Let K'=conv(K∪{e}). Then h_{K'}−h_K=(G_e−h_K(G))_+, which is 0 for G_e≤0. If e∉K, then h_K(e)<1, and the left side of (8.1) is positive.

For G∈ℝ^D write G=G_ee+G'', G''⊥e. Let N={w∈e^⊥: h_K(w)=0}. This is a closed convex cone, and N⊥P (from w·p≤0 for p∈P and 0∈conv P with positive weights).

*Step 2: if N={0}, then K contains the cap C_δ={x∈S^{D−1}: ∠(x,e)≤δ} for some δ>0.* There is r>0 with h_K(w)≥r|w| for w⊥e. As every point of K has a height ≤1 in the direction e, h_K(u)≥max(0, r|u''|−|u_e|) for all u. Let 0<δ with tanδ+sinδ<r, and let y∈C_δ, y∉K. If y·u>h_K(u) and u_e≤0, then 0<y·u≤sinδ|u''|−cosδ|u_e|, so |u_e|<tanδ|u''| and h_K(u)≥(r−tanδ)|u''|≥sinδ|u''|≥y·u, a contradiction. So for K'=conv(K∪{y}) the function h_{K'}−h_K=(y·G−h_K(G))_+ vanishes for G_e≤0, and it is not identically 0. This contradicts (8.1).

*Step 3: N={0}.* Suppose N≠{0}, V=span N. V is orthogonal to e and P. Let K̄=∫gK dμ(g) be the Minkowski mean over the orthogonal group O(V) (which acts trivially on V^⊥). K̄⊂B contains P and, as s is linear, s(K̄)·e=A_D. So K̄ is a maximal set, too.
 Let N≠V. Then h_{K̄}(w)=∫h_K(g^{−1}w)dμ>0 for all w∈e^⊥∖{0}: for w∉V this follows from w∉N and from gw∉V; for w∈V∖{0} the sphere {gw} is not contained in N, because otherwise V⊂N. By Steps 1 and 2 K̄ contains a cap C_δ. A point x of K̄ with |x|=1 is a mean of points of gK⊂B, so x∈gK for almost all g and, by continuity, for all g. Take a unit vector w∈N; the point cosδe+sinδw is in K̄, so it is in K, and h_K(w)≥sinδ, a contradiction.
 So N=V, h_K(±w)=0 for w∈V, and K⊂V^⊥. In V^⊥≅ℝ^d, d<D, K is a maximal set as well (A_d≤A_D), and now the cone N formed in V^⊥ is {0}. d≥2, because for d=1 K is a segment and s=o. By Step 2 K contains a cap C_δ of the unit sphere of V^⊥; let δ be so small that tanδ+sinδ<r. Let f∈V be a unit vector, 0<τ<1, and
 K_τ=conv(K∪{cosτx+sinτf: x∈C_δ})⊂B.
 h_{K_τ}−h_K=(Δ_τ)_+, Δ_τ=cosτ·max_{x∈C_δ}(x·G)+sinτG_f−h_K(G). If the direction of the projection Ĝ of G to V^⊥ is in C_δ, then h_K(G)=|Ĝ| and Δ_τ=sinτG_f−(1−cosτ)|Ĝ|; so for τ→0 this part of E[(Δ_τ)_+G_e]/τ tends to E[(G_f)_+G_e; Ĝ/|Ĝ|∈C_δ]>0. The other G with G_e≥0 contribute ≥0. If G_e<0 and the component of Ĝ orthogonal to e is not 0, then max_{C_δ}x·G<h_K(G) by the estimate of Step 2, so Δ_τ<0 for small τ; as (Δ_τ)_+≤τ(|G_f|+|Ĝ|), this part of E[(Δ_τ)_+G_e]/τ tends to 0 by dominated convergence. So E[(Δ_τ)_+G_e]>0 for small τ, in contradiction to (8.1).

So N={0}, and by Step 2 K contains a cap. In particular K is not contained in a hyperplane. Hence A_{D−1}<A_D: otherwise a maximal set of ℝ^{D−1} would be a maximal set in ℝ^D that lies in a hyperplane. ∎

*Proof of (b).* It is enough to show Ā_3>Ā_2. Let K be the planar optimal body: the convex hull of ±p and of the arc of the angular distance ≤T=π/2−α_0 from e (e⊥p). Let λ=Ā_2√(π/2)<.32. As w̄/(2γ_d)=√(π/2)E h_K(G), the functional F(K)=E[h_K(G)(G_e−λ)] is 0 for this K, and Ā_3>Ā_2 follows from F(K')>0 for one K'⊂ℝ³ with o=0, R=1. Let f be the unit vector orthogonal to the plane and K_τ=conv(K∪{cosτx+sinτf: x in the arc}). As above, F(K_τ)/τ tends to E[(G_f)_+(G_e−λ); the support point of K in the direction Ĝ is on the arc]. These directions Ĝ are those with an angle ≤T'=(T+π/2)/2 to e (T' is the direction of the outer normal of the edge between p and the end of the arc). So the limit is E(G_f)_+·(1/2π)[2sinT'·√(π/2)−2T'λ], which is positive because sinT'/T'≥2/π>.32. ∎

*Proof of (c).* diam K≤2R. ∎

*Numerical values* (not proved; code/thm8_numbers.py): for d=3 bodies conv({±p}∪C), C⊂S² bounded by a smooth curve around e, give A_3≥.406 (planar value .318; upper bound σ_3=.8927 of Theorem 4) and Ā_3≥.278 (planar value .248).

## 9. The boundary centroid and the circumcentre relative to the mean width: all dimensions d ≥ 8

**Theorem 9.** Let d≥8. For every convex body K⊂ℝ^d: |c(∂K)−o(K)|<((d−2)/(2dγ_d))w̄(K), and the constant is best possible.

This contains Theorem 6 (d=10, 11) and Theorem B of HIGHER_2.md (d≥12); the proof is new and does not use them. (d=7: Theorem 10 in Section 11; d=3: false; d=4, 5, 6: open.) The last step is a computation of three seconds for a problem with four real variables, one for all d≥8.

*Notation as in 6.1:* o=0, R=1, n=d−1, M=w̄/(2γ_d)>1, ρ=(d/(d−2))|b|, contact points p_j with weights λ_j, Q=|K|/|∂K|, μ:=dQ; p̄, z=d b−e_{p̄}, v=z/|z|, ζ=|z|/(d−2), τ_j=p_j·v, −t=min τ_j=p̄·v, q=(z−p̄)/n∈K, |e_{p̄}|≤μ. *Suppose M≤ρ.* Put
 c=q·v=((d−2)ζ+t)/n≤1, ε=1−t. As in 6.1 with ϑ=γ_d/(d−2):
(9.1) ρ≤ζ+μ/(d−2), μ≤γ_dM, 1−ϑ≤ζ≤1+ε/(d−2), ρ≤ζ/(1−ϑ).

### 9.1 A second upper bound for |b|

**Lemma 9.1.** |b|²≤1−μ²−(2/(d+1))[1−(1+1/d)μ+((d−2)/d)ζt].
*Proof.* Let u(x)=½(1−|x|²)≥0 on K, and let K first be smooth. E_S denotes the mean over ∂K. For the field X=u(x)(x−p̄) the tangential divergence has the mean E_S[H X·ν]≥0 (H≥0 the sum of the principal curvatures, (x−p̄)·ν≥0), and it is nu−x·(x−p̄)+(x·ν)((x−p̄)·ν). With |x|²=1−2u this gives (n+2)E_Su≥1−b·p̄−E_S[(x·ν)((x−p̄)·ν)]. Here 0≤x·ν≤1 and E_S[(x−p̄)·ν]=μ. So (d+1)E_Su≥1−b·p̄−μ; by approximation for all K. Next 1−2E_Su=E_S|x|²=|b|²+E_S|x−b|²≥|b|²+μ², because μ=E_S[x·ν]=E_S[(x−b)·ν]≤E_S|x−b|. Finally d b·p̄=(z+e_{p̄})·p̄≤−(d−2)ζt+μ. ∎
(The use of the field u(x)(x−Y) is due to the second text on the pair b, o relative to R, folder centres-boundary-circumcentre.)

### 9.2 A lower bound for M by second moments of the contact points

Put p_j'=p_j−τ_jv, θ=Σλ_jτ_j², y=θ/t (t>0), m₁=Σλ_jτ_jp_j', m=|m₁|, u₁=m₁/m. As (τ_j+t)(1−τ_j)≥0 and Σλ_jτ_j=0, 0≤y≤1. For 0≤κ≤1 let R_κ²=1−θ+κθ(y−t)−κ²m², V_κ=θ−κθ(y−t)−κ²θ², and (x)₊=max(x,0)

 J_κ=½∫_0^{π/2}max(t cosφ, κθcosφ+√(R_κ²sin²φ−V_κcos²φ)₊)dφ,
 A=½∫_0^{π/2}max(c cosφ, √(sin²φ−θ)₊)dφ,
 D=½∫_0^{π/2}max(c cosφ, √((m²/θ)sin²φ−θcos²φ)₊, ½[(c+y)cosφ+(m/t−√(1−t²)/n)sinφ])dφ.

**Proposition 9.2.** m≤t√(1−y²), and M≥max_κJ_κ+max(A,D). For t=0: M≥½(1+√(1+c²)).

*Proof.* Let G be a standard Gaussian vector, τ=G·v, G'=G−τv, G*=τv−G' (reflection in the axis v). As h_K(G)+h_K(−G) is even and G* has the law of G,
(9.2) M=√(π/2)E[½(h_K(G)+h_K(G*))+½(h_K(−G)+h_K(−G*)); τ>0].
Let a_j=p_j'·G', c_j=τ_jτ; so p_j·G=c_j+a_j, p_j·G*=c_j−a_j, Σλ_ja_j=Σλ_jc_j=0.
*(i) The points −G, −G*.* Let β=max_j(−p_j·G), β*=max_j(−p_j·G*), S=β+β*, δ=½(β*−β). Then −β−c_j≤a_j≤β*+c_j, that is |a_j−δ|≤S/2+c_j for all j. For j with τ_j=−t this gives S/2≥tτ. Let λ'_j=λ_j(1−κτ_j)≥0; Σλ'_j=1. Let ā, c̄, Var' be formed with λ'. The mean of (S/2+c_j)²≥(a_j−δ)² is (S/2+c̄)²+Var'(c)≥(ā−δ)²+Var'(a). Since c̄=−κθτ and S/2+c̄≥(t−κθ)τ≥0,
(9.3) S/2≥max(tτ, κθτ+√(Var'(a)−Var'(c))₊).
Here Var'(a)=G'·CG' with a positive semidefinite matrix C on v^⊥ of trace Σλ'_j(1−τ_j²)−κ²m²=1−θ+κs₃−κ²m², and Var'(c)=(θ−κs₃−κ²θ²)τ², s₃=Σλ_jτ_j³. From Σλ_j(τ_j+t)(τ_j−y)²≥0 we get s₃≥θ(y−t). So tr C≥R_κ², Var'(c)≤V_κτ².
 For fixed G' the integral over τ>0 of the right side of (9.3) (with Var'(c) replaced by V_κτ²) against the normal density ϕ is a function ψ(B) of B=G'·CG'. The second term is the larger one for τ<x*√B with a constant x*; so ψ'(B)=½∫_0^{x*√B}(B−V_κτ²)^{−1/2}ϕ(τ)dτ=½∫_0^{x*}(1−V_κx²)^{−1/2}ϕ(√B x)dx, which decreases in B. Hence ψ is increasing and concave, and C↦Eψ(G'·CG') is concave on the compact convex set {C≥0, tr C=const}; its minimum is attained at an extreme point C=tr(C)·f⊗f, |f|=1. Then G'·CG'=tr(C)g² with a standard normal g, and in polar coordinates of (τ,g) the expectation √(π/2)E[·;τ>0] is ½∫_0^{π/2}. So the second half of (9.2) is ≥J_κ.
*(ii) The points G, G*: the bound A.* Let α=max_jp_j·G, α*=max_jp_j·G*, s=q·G, s*=q·G*; s+s*=2cτ. ½(h_K(G)+h_K(G*))≥½(max(α,s)+max(α*,s*)). As in (i) with κ=0, |a_j−δ'|≤½(α+α*)−c_j, and (½(α+α*))²≥Σλ_ja_j²−Σλ_jc_j²=G'·T'G'−θτ², where T'=Σλ_jp_j'⊗p_j' has the trace 1−θ. So the first half of (9.2) is at least √(π/2)E[max(cτ,√(G'·T'G'−θτ²)₊);τ>0], and by the same concavity argument this is ≥A.
*(iii) The bound D.* The matrix Σλ_jp_j⊗p_j is positive semidefinite and has the blocks θ, m₁, T'; so T'≥m₁⊗m₁/θ and G'·T'G'≥(m²/θ)g₁², g₁=u₁·G'. The numbers λ_j(1+τ_j/t)≥0 have the sum 1; so α≥Σλ_j(1+τ_j/t)(c_j+a_j)=yτ+(m/t)g₁, α*≥yτ−(m/t)g₁. (By the same weights applied to p_j': m₁/t=Σλ_j(1+τ_j/t)p_j', |p_j'|=√(1−τ_j²), and the concavity of √(1−τ²) gives m/t≤√(1−y²).) For g₁≥0 use ½(α+s*), for g₁<0 ½(α*+s). As q'=q−cv=−p̄'/n, both are ≥½[(c+y)τ+(m/t)|g₁|+sgn(g₁)p̄'·G'/n]. The part of p̄'·G' orthogonal to u₁ is independent of (τ,g₁) and has the mean 0; by Jensen's inequality for the maximum it can be omitted; the rest is ≥−√(1−t²)|g₁|, since |p̄'|²≤1−t². So the first half of (9.2) is ≥D.
For t=0 all τ_j=0: S/2≥√(G'·T'G'), and the bound is J_0+A for θ=0. ∎

### 9.3 The case t≤0.9

(9.4) *Let 0≤t≤.9. Then max_κJ_κ+max(A,D)>ρ.* This contradicts M≤ρ.

*Reduction to d=8.* We regard c, t, y, h=m/(t√(1−y²)) as the variables. Only the term √(1−t²)/n in D depends on d, and D increases with d. By (9.1) ζ≥1−ϑ>.95>t, so c>t and c=1−(1+γ_d−t)/n+((d−2)/n)(ζ−1+ϑ)≥c₀(t):=1−(1+γ_8−t)/7 for d≥8. ζ=c+(c−t)/(d−2) decreases in d for given (c,t). By (9.1) and Lemma 9.1, with (d−2)ζ=nc−t,
(9.5) ρ≤min{ζ/(1−ϑ), max_{0≤μ≤.4}min(ζ+μ/(d−2), N_d)}, N_d²=(d/(d−2))²[1−μ²−(2/(d+1))X_d], X_d=1−(1+1/d)μ+(nc−t)t/d.
(μ≤γ_dρ≤.4.) X_d increases in d and X_d≤1.9−μ. Hence the derivative of N_d² with respect to d is at most (4d/(d−2)³)·{−(1−μ²)+X_d[2/(d+1)+d(d−2)/(2(d+1)²)]}; the last bracket is ≤.5186 for d≥8, and 1−μ²>.5186(1.9−μ) for 0≤μ≤.4. So the right side of (9.5) decreases in d for fixed (c,t). Therefore it is enough to verify, for d=8 and all c₀(t)≤c≤1, 0≤t≤.9, 0≤y≤1, 0≤h≤1, that max_κJ_κ+max(A,D) is larger than the right side of (9.5).
 *Verification* (code/thm9_check.cpp): branch and bound in the four variables, κ∈{0,.2,…,1}. All integrands are maxima of functions that increase in sinφ, decrease in cosφ, or conversely; so lower Riemann sums with 720 cells and the worst parameter values on a box give lower bounds. 73 320 boxes, none left open; required excess 10^{−7} (double precision). On a fine grid the smallest excess is about .006 (at t=.9, c=1).

### 9.4 The case t≥0.9

(9.6) *For .9≤t≤1: M−ζ≥2ε/(d−2). Hence μ≥(d−2)(ρ−ζ)≥(d−2)(M−ζ)≥2ε.*
For t≤.9875 this follows from max_κJ_κ+max(A,D)>c+(c−t)₊/(d−2)+2ε/(d−2); again d=8 is the worst case, and the program verifies it (21 033 boxes). For t≥.9875 we use the proof of Lemma 6.2: M−ζ≥.1035s/(1+s)−ε/(d−2) with s=sin(φ/2), φ≥∠(v,e)−arcsin(√(1−t²)/(nc)), ∠(v,e)≥√(2ε), nc≥7c₀≥6.69. So φ≥.85√(2ε), s≥.6√ε, .1035s/(1+s)≥.058√ε≥.5ε≥3ε/(d−2) for ε≤.0125. (The condition φ≤.37 of that proof is satisfied.) For ε=0: M>1≥ζ.

Now let p₀ be a contact point with p₀·v=−t, e=−p₀, and let K_y={x∈K: x·e=1−y}, b̄(y), p(y), v(y), ϱ(y), ϱ, k be as in 6.4. We know: ϱ(y) is concave, nv≤pϱ(y), ϱ(y)≤b̄(y), μ=dQ≤(d/n)ϱ.
(1) M≥1−y/2+kb̄(y) and M≤ζ+μ/(d−2)≤1+(ε+μ)/(d−2). So kϱ(y)≤1.5μ/(d−2)+y/2, and for y=ϱx: ϱ(y)≤ϱσ(x), σ(x)=(3d/(2n(d−2))+x/2)/k. For d=8 k=1.6000…, σ(1.3)≤.585; σ(1.3) decreases in d. For y at the maximum of ϱ(y): ϱ≤(1+(ε+μ)/(d−2))/k≤.67 (ε≤.1, μ≤γ_dM≤.312).
(2) Let h=h_K(e). For 0≤s≤2 let Φ(s)=(|∂(K∩{x·e≤1−s})|/|∂K|)^{1/n}; Φ is concave, Φ(0)=1, and 1−b·e=∫_0^2Φ^n−Q. With f=Φ(s₀), 0<s₀<2, ∫_0^2Φ^n≥2/d+𝒢, 𝒢=(1/d)[s₀(1+f+…+f^{n−1})−2(1−f^n)] ([H, 2.4]).
(3) (d−2)ζt=z·e=d b·e−e_{p̄}·e≤d−2−d𝒢+2μ, and (d−2)ζ≥(d−2)M−μ≥d−2−μ. So d𝒢≤(d−2)ε+3μ≤½(d+4)μ, 𝒢≤((d+4)/(2n))ϱ≤.858ϱ.
(4) Let s₀=1.3ϱ≤.871. h≥q·e≥((d−2)ζt+2t²−1)/n≥.82, because the contact points p_i with p_i·v=−t satisfy p_i·p₀≥2t²−1. As in [H, (2.12)]: |∂K|(1−f^n)≤∫_0^{s₀}[A₀p+2nv/(2−y)]dy, A₀²=1+(1−h)/(1+h)≤1.05². For y≤s₀: 2nv/(2−y)≤2ϱσ(1.3)p/(2−1.3ϱ)≤.695p. With p(y)≤p_maxσ(y/ϱ)^{n−1}, ∫_0^{1.3}σ^{n−1}dx≤(2k/n)σ(1.3)^n and |∂K|≥∫p≥p_max(1+h)/n≥1.82p_max/n:
 1−f^n≤1.745·(2k/1.82)σ(1.3)^nϱ≤.072ϱ≤.049 (d=8; for larger d kσ(1.3)^n is smaller).
 So 𝒢≥(ϱ/d)[1.3·.951n−.144]≥1.06ϱ for d≥8. This contradicts (3). ∎

*Sharpness:* thin cones, [H, 2.8].

### 9.5 Remarks

1. For t=0 Proposition 9.2 is sharp: ½(1+√(1+c²)) is the value for conv{p,−p,cv}, p⊥v. So for a contact set in v^⊥ the antipodal pairs are the worst case. The linear method of Lemma 6.1 gives less (1.159 instead of 1.207 for c=1).
2. For d=7 the same estimates miss the goal by about .02 for small t and by about .01 for t≥.2; Section 11 adds a gain of first order in μ for M. For d≤6 the upper bounds for |b| in (9.1) and Lemma 9.1 are too weak.

### 9.6 Bounds for d = 4, 5, 6, 7

**Proposition 9.3.** |c(∂K)−o(K)|<C_d·w̄(K)/(2γ_d) with C_4=.685, C_5=.708, C_6=.7334, C_7=.7643 (for d=7 see now Theorem 10). (Thin cones give the lower bounds (d−2)/d=.5, .6, .6667, .7142 for the best constants.)

*Proof.* Let F=C_dd/(d−2), so F=1.37, 1.18, 1.10, 1.07, and suppose ρ≥FM. Then ρ>1, (9.1) and Lemma 9.1 hold (they need d≥4 only), and Proposition 9.2 holds for every d. From ρ≤ζ+μ/(d−2), ζ≤1+1/(d−2) and μ≤γ_dM≤γ_dρ/F we get μ≤.55, .48, .42, .38 for d=4, 5, 6, 7. So it is enough that F·max(1, max_κJ_κ+max(A,D)) is larger than the right side of (9.5), with the maximum taken over 0≤μ≤.7, for all 0≤t≤1, 1−(1+γ_d−t)/n≤c≤1, 0≤y, h≤1. This is verified for each d by code/thm9_small.cpp (at most 92 000 boxes, 5 seconds). ∎

## 10. The Steiner point and the centroid relative to the diameter in dimension 3: a partial result and a plan

Conjecture (Section 7): |s−g|<¼diam K for every convex body K⊂ℝ³ (thin cones; then also |s−g|<½R). Status: **open**. Proved are only Proposition 10.1 and the tools (T1)–(T3); the rest is numerical evidence and a plan.

*Set-up.* Let u be the direction of s−g, let K lie between the planes y=0 and y=1 (y the coordinate in the direction u, both planes touch K), D=diam K≥1, K_y the section at the height y, v(y)=|K_y|, a=g·u. For a unit vector ω⊥u let R_ω(y)=h_{K_y}(ω), ℓ_ω=R_ω+R_{−ω} (width of K_y). With η(z)=z(1+z²)^{−1/2}
(10.1) s·u=½+½·avg_ωF_ω, F_ω=∫_0^1η(R_ω'(y))dy. The conjecture is avg_ωF_ω<Λ:=2(a−¼)+½(D−1).

**Proposition 10.1 (proved).** |s−g|<¼diam K if (g−m)·(s−g)≥0, where m is a point in the middle between the two supporting planes orthogonal to s−g.
*Proof.* The assumption means a≥½. Let p₀∈K_0 be the origin of the horizontal planes. Then R_ω(0)≥0 and R_ω(y)²+y²≤D². Let R_ω be largest at y=T. As η is odd, increasing, and concave on [0,∞), and R_ω is concave, F_ω≤∫_0^Tη(R_ω')dy≤Tη(R_ω(T)/T)≤T√(D²−T²)/D≤D/2. So s·u−a≤½+D/4−a≤D/4. Equality would need for almost all ω that T=D/√2 and R_ω(T)=T; then the section at the height D/√2 has the width √2·D>D in almost all directions, a contradiction. ∎

*Tools (proved).* (T1) For y<b and every ω the mixed area satisfies V(K_y,K_b)≥½v(y)ℓ_ω(b)/ℓ_ω(y). [K_b contains a segment I whose width in the direction ω is ℓ_ω(b); V(K_y,I)=½|I|·(width of K_y orthogonal to I), and v(y)≤(width orthogonal to I)·(longest chord parallel to I); this chord has a width ≤ℓ_ω(y) in the direction ω.] So for z=(1−λ)y+λb: v(z)≥v(y)[(1−λ)²+λ(1−λ)ℓ_ω(b)/ℓ_ω(y)]+λ²v(b).
(T2) With y=a or z=a this gives lower bounds of v above the height a and upper bounds below it; since ∫(y−a)v dy=0, the ratio ℓ_ω(1)/ℓ_ω(y) is limited by a, for all ω at once.
(T3) Let L be the projection of K to the plane of u and ω, f the length of the fibres (concave on L), O a point of this plane outside L or on ∂L. If on every line through O the density |x−O|·|x−x₁| on the chord of L (x₁ its end point with the larger height) has a mean height ≥a₀, then a≥a₀. [Polar coordinates about O: the mass on a chord has the density |x−O|f(x), and f(x)/|x−x₁| is monotone on the chord, not decreasing towards x₁, because f is concave and ≥0.]

*Numerical facts (random search and local optimization; not proved).* (N1) For bodies with elliptic sections s·u−a−D/4 has, away from thin cones, the largest value −.073 (a flat body, D=1.17, a=.43). (N2) If one uses only one direction ω, that is F_ω instead of the mean, together with the exact minimum of a over all concave f, the largest value found for F_ω−Λ is about −.003. With the bounds (T2), (T3) instead of the exact minimum the values found are about +.01 to +.02 for .38<a<.45, −.026 for a=.37 and −.09 for a=.33. (N3) For flat bodies near these critical cases the mean over ω is smaller than F_ω for the best ω by about .14.
*Plan.* a≥½: Proposition 10.1. a≤.36: one direction is enough. .36<a<½: the mean over ω, with (T2) for all directions. What is missing is a rigorous treatment of the variational problems for one concave function.

*Remark to Section 7.* With general concave densities instead of the family used there, the difference |s−g|/diam−(d−1)/(2(d+1)) becomes +.007 for d=7 and stays negative (−.006) for d=6 (numerical). So the thresholds of Theorem 7 do not change.

## 11. The boundary centroid and the circumcentre relative to the mean width: dimension 7

**Theorem 10.** For every convex body K⊂ℝ^7: |c(∂K)−o(K)|<(5/(14γ_7))w̄(K), and the constant is best possible (thin cones). So the statement of Theorem 9 holds for all d≥7.

New are three estimates that hold in every dimension: a sharper form of Lemma 9.1 (11.1), a second upper bound for |b| (Lemma 11.1), and a gain of first order in |K|/|∂K| for the mean width (Lemma 11.2). Notation as in Section 9 (and 6.1): o=0, R=1, M=w̄/(2γ_d), ρ=(d/(d−2))|b|, z=d b−e_{p̄}, v=z/|z|, ζ=|z|/(d−2), τ_j=p_j·v, −t=min τ_j=p̄·v, μ=dQ=d|K|/|∂K|, c=q·v=((d−2)ζ+t)/n≤1. p̄=Σα_ip_i is a convex combination of contact points p_i with p_i·v=−t. E denotes the mean over ∂K, h=x·ν, y_p=(x−p)·ν≥0 for p∈K; E ν=0, E[x_iν_j]=δ_{ij}μ/d, so E h=E y_p=μ; e_p=E[y_pν]. *Suppose M≤ρ.* We use (9.1).

### 11.1 Two upper bounds for |b|

(11.1) |b|²≤1−μ²−(2/(d+1))[1−μ+((d−2)/d)ζt].
*Proof.* The proof of Lemma 9.1 gives (d+1)E u≥1+((d−2)/d)ζt−E[y(h+s/d)] with s=p̄·ν, y=y_{p̄}=h−s. As 0≤h≤1 and s≤h, y(h+s/d)≤(1−1/d)y+h/d, because the difference of the two sides is (1−h)(h−(1−1/d)s)+s²/d≥0. So the last mean is ≤μ (before: (1+1/d)μ). ∎

**Lemma 11.1.** Let β₀=(d−2)ζ/d, l²=1+β₀²+2β₀t, K₀=(1+1/d)l−(1+β₀t)/l, C_*=√(1+K₀²)+1/(4d). Then
(11.2) |b|²≤1−((d−2)/d)μ²−(2/(d+1))[1+((d−2)/d)ζt−C_*μ]−l²/d².
*Proof.* Let w_i=(β₀v−p_i)/l (unit vectors, |β₀v−p_i|=l), ℓ_i(x)=(x−p_i)·w_i, A>0 a constant, u=½(1−|x|²), and X=Σα_i[u+½(A−ℓ_i)²](x−p_i). As X·ν≥0, E div_SX≥0 (first for smooth K). For φ=u+½(A−ℓ_i)²: div_S(φ(x−p_i))=nφ+∇φ·(x−p_i)−(∇φ·ν)y_{p_i}, ∇φ=−x−(A−ℓ_i)w_i, and with |x|²=1−2u
(n+2)E[u+½Σα_i(A−ℓ_i)²]≥1−b·p̄+AΣα_i(A−E ℓ_i)−E[y_{p̄}h]−Σα_iE[y_{p_i}(A−ℓ_i)w_i·ν].
 *The errors.* Here Σα_iy_{p_i}=y_{p̄}. The vector x+(A−ℓ_i(x))w_i has the component A+p_i·w_i in the direction w_i, and the rest of it is the projection of x to w_i^⊥; so [h+(A−ℓ_i)w_i·ν]≤√(1+(A+p_i·w_i)²), and p_i·w_i=−(1+β₀t)/l. Moreover −b·p̄=((d−2)/d)ζt−E[y_{p̄}s]/d and y_{p̄}s=(h−s)s≤h²/4≤h/4. So the three error terms together are at least −C_*μ if A=(1+1/d)l.
 *The squares.* b=β₀v+e_{p̄}/d, so E ℓ_i=l+η_i with η_i=e_{p̄}·w_i/d, |η_i|≤μ/d. Let δ=A−l=l/d. We have E(A−ℓ_i)²=Var ℓ_i+(δ−η_i)², 2E u=1−|b|²−E|x−b|², and with Π=I−Σα_iw_i⊗w_i, 0≤Π≤I, trΠ=d−1: E|x−b|²−Σα_iVar ℓ_i=E(x−b)·Π(x−b)≥(E[(x−b)·Πν])²=((d−1)μ/d)². As n+2=d+1 and 2A/(d+1)=2δ,
|b|²≤1−((d−1)μ/d)²+Σα_i[(δ−η_i)²−2δ(δ−η_i)]−(2/(d+1))[1+((d−2)/d)ζt−C_*μ], and (δ−η_i)²−2δ(δ−η_i)=−δ²+η_i²≤−l²/d²+μ²/d². ∎

### 11.2 The thickness lemma

**Lemma 11.2.** Let K⊂ℝ^d be a convex body, E a subspace, 0≤dim E<d, m=d−dim E, and θ a uniformly distributed unit vector of E^⊥. For all w∈E, r≥0
(11.3) 𝔼_θh_K(w+rθ)≥b·w+r(m/d)μ, b=c(∂K), μ=d|K|/|∂K|.
*Proof.* For x∈E let K_x be the section of K over x (in x+E^⊥), L={x: K_x≠∅}, f(x)=(|K_x|/ω_m)^{1/m} the radius of the ball with the same volume. f is concave on L (Brunn–Minkowski). For x∈L: 𝔼_θh_K(w+rθ)≥x·w+r𝔼_θh_{K_x}(θ)≥x·w+rf(x) (Urysohn). Take x=b_E, the projection of b. By Jensen's inequality f(b_E)≥E[f(x_E)]. By the coarea formula (the projection to E is 1-Lipschitz; tangential Jacobian ≤1) and the isoperimetric inequality |∂K_x|≥mω_mf(x)^{m−1},
|∂K|·E[f(x_E)]≥∫_Lf(x)|∂K_x|dx≥m∫_L|K_x|dx=m|K|. So f(b_E)≥m|K|/|∂K|=(m/d)μ. ∎

### 11.3 Lower bounds for M

The two halves of (9.2) are treated separately. T'=Σλ_jp_j'⊗p_j' (trace 1−θ), J_κ, D as in 9.2; φ is the normal density. By (9.1) and z∥v: b·v=(|b|²−|e_{p̄}^⊥|²/d²)^{1/2}≥b_v:=((d−2)²ρ²/d²−μ²/d²)^{1/2}. Let E_k be the mean length of a standard Gaussian vector in ℝ^k, ε₁=((d−1)/d)μE_{d−1}, ε₂=((d−2)/d)μE_{d−2}.

(a) *First half ≥A_T:=sup_{τ₀≥0}√(π/2){∫_0^{τ₀}φ(τ)a(τ)dτ+∫_{τ₀}^∞φ(τ)max(cτ,b_vτ+ε₁)dτ}*, a(τ)=𝔼_gmax{√((1−θ)g²−θτ²)₊,cτ}, g standard normal.
*Proof.* For τ>τ₀ use ½(h_K(G)+h_K(G*))≥cτ and (11.3) with E=ℝv for G and G*. For τ<τ₀ use ½(h_K(G)+h_K(G*))≥max{√(G'·T'G'−θτ²)₊,cτ} (9.2(ii)). The integral over 0<τ<τ₀ of the right side against φ is a concave function of B=G'·T'G': its derivative is ½∫_0^{min(τ₀/√B,x₁)}(1−θx²)^{−1/2}φ(√Bx)dx, x₁=(c²+θ)^{−1/2}, decreasing in B. So, as in 9.2, T'=(1−θ)f⊗f is the worst case. ∎

(b) *Two cases.* Let σ(1−θ) be the largest eigenvalue of T', f a unit eigenvector, and ½≤s≤1.
 If σ≥s: *first half ≥C₁(s):=½∫_0^{π/2}Λ(m(φ),b_vcosφ,ε₂)dφ*, m(φ)=max{c cosφ,√(s(1−θ)sin²φ−θcos²φ)₊}, Λ(m,a,k)=m+√(2/π)k−(m−a)₊erf(k/(√2(m−a))) for m>a, Λ=a+√(2/π)k for m≤a.
*Proof.* Fix τ and g=f·G', and take the mean over the rest G'' of G'. We have G'·T'G'≥s(1−θ)g², and by (11.3) with E=span(v,f), for G=τv+gf+G'' and G*=τv−gf−G'', the mean of ½(h_K(G)+h_K(G*)) is ≥b·vτ+((d−2)/d)μE_{d−2}. The mean of the maximum is ≥ the maximum of the means. In polar coordinates of (τ,g) the radial integral is explicit: √(2/π)∫_0^∞max(mR,aR+k)Re^{−R²/2}dR=Λ(m,a,k). ∎
 If σ≤s: *first half ≥H(c;s), second half ≥H_κ(s)*, where H(c;s)=∫_0^{π/2}sinφ⟨max{c cosφ,√((1−θ)ω²sin²φ−θcos²φ)₊}⟩dφ, ω²=s cos²ψ+(1−s)sin²ψ, ⟨·⟩ the mean over 0≤ψ≤π/2, and
 H_κ(s)=∫_0^{π/2}sinφ⟨max{t cosφ,κθcosφ+√((Lcos²ψ+(R_κ²−L)sin²ψ)sin²φ−V_κcos²φ)₊}⟩dφ, L=min{R_κ²,(1+κt)s(1−θ)} (and L=R_κ²/2 if this is larger), 0≤κ≤1.
*Proof.* The matrices C≥0 with trC=1 and C≤sI form a convex set whose extreme points have the eigenvalues s, 1−s, 0,…; so the concavity in the proof of Proposition 9.2 gives the eigenvalues (1−θ)(s,1−s) as the worst case of the first half. For the second half the matrix C of 9.2(i) satisfies trC≥R_κ² and C≤Σλ_j(1−κτ_j)p_j'⊗p_j'≤(1+κt)T'≤(1+κt)s(1−θ)I; decrease C to the trace R_κ². The formulas are polar coordinates in (τ,g₁,g₂). ∎
 So for ½≤s_1<…<s_N≤1 (s_0: no C₁-term; s_{N+1}: no H-terms)
(11.4) M≥min_{0≤i≤N}{max(A_T,C₁(s_i),H(c;s_{i+1}))+max(max_κJ_κ,max_κH_κ(s_{i+1}))}, and M≥max_κJ_κ+max(A_T,D).

### 11.4 The case t≤0.99

Put U=min{ζ+μ/(d−2), ζ/(1−ϑ), (d/(d−2))(min of the right sides of (11.1), (11.2))^{1/2}}. Then ρ≤U. The lower bounds (11.4) depend on ρ only through b_v, and their derivative with respect to ρ is ≤½·db_v/dρ<1. So it is enough that the right side of one of the two inequalities (11.4), with ρ=U in b_v, is larger than U; then it is larger than ρ, a contradiction. This is verified for d=7 and all 0≤t≤.99, 1−(1+γ_7−t)/6≤c≤1, 0≤y≤1, 0≤h≤1 (θ=ty, m=ht√(1−y²)), 0≤μ≤γ_7U by code/thm10_check.cpp: branch and bound in the five variables, lower Riemann sums and closed forms, s_i∈{.82,.85,.87,.89,.905,.92,.94,.965}, double precision with the required excess 10^{−7}; 1.02 million boxes, none left open, about two minutes (code/out_thm10.txt).

### 11.5 The case t≥0.99

Let ε=1−t≤.01, p₀ a contact point with p₀·v=−t, e=−p₀, and K_y, b̄(y), p(y), v(y), ϱ(y), ϱ, Φ, 𝒢 as in 6.4 and 9.4; n=6, k=√(π/8)E_6=1.4726….
(1) By the proof of Lemma 6.2, M−ζ≥.1035s/(1+s)−ε/5, s=sin(φ/2), φ≥arccos t−arcsin(√(1−t²)/(6c)), 6c=5ζ+t≥5.67. So φ≥.823√(2ε), s≥.581√ε, .1035s/(1+s)≥.0568√ε≥.568ε, and μ≥5(ρ−ζ)≥5(M−ζ)≥1.84ε.
(2) *A sharper form of 6.4(3).* From 5ρ=|z+e_{p̄}|≤|z|+e_{p̄}·v+μ²/(2(|z|−μ)), ρ≥M>1 and |z|≥4.68: 5ζ≥5−e_{p̄}·v−μ²/8.6. With z·e=5ζt and z·e=7b·e−e_{p̄}·e=5−7𝒢'+μ−e_{p̄}·e (𝒢'≥𝒢): 7𝒢≤5ε+μ+e_{p̄}·(tv−e)+μ²/8.6, and |tv−e|=√(1−t²)≤√(2ε). As μ≤γ_7M≤.34 and ε≤.01, 7𝒢≤(5/1.84+1+.1415+.04)μ≤3.9μ. With μ≤(7/6)ϱ: 𝒢≤.65ϱ.
(3) M≥1−y/2+kb̄(y), ϱ(y)≤b̄(y) and M≤1+(ε+μ)/5: kϱ(y)≤(1+1/1.84)μ/5+y/2≤.3602ϱ+y/2. So ϱ(ϱx)≤ϱσ(x), σ(x)=(.3602+x/2)/k, σ(1.3)≤.686; and at the maximum of ϱ(y) (y≤2): ϱ≤(.105+1)/k≤.751.
(4) Let s₀=1.3ϱ≤.977. h_K(e)≥q·e≥(5ζt+2t²−1)/6≥.93; A₀≤1.02; for y≤s₀ 2nv/(2−y)≤2pϱσ(1.3)/(2−1.3ϱ)≤1.01p; ∫_0^{1.3}σ^5dx≤(2k/6)σ(1.3)^6≤.0512; |∂K|≥1.93p_max/6. So 1−f^6≤(1.02+1.01)·.0512·(6/1.93)ϱ≤.324ϱ≤.244, the mean of 1, f,…, f^5 is ≥(1−.244)^{5/12}≥.889, and 𝒢≥(ϱ/7)(1.3·6·.889−2·.324)≥.89ϱ. This contradicts (2). ∎
