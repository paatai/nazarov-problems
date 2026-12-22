Curated by Paata Ivanisvili

# N118, part 3: blind reconstruction A3 (level 1)

**Statements:** `blind_statements_A3.md` (md5 `2ae76dd9cf556c5a77a62abdd0cc20a3`), claims C1 and C2.
**Files read for this part:** the statements file, `RULES_BLIND2.md`, and my own reports on parts 1 and 2 (the second one, `blind_reconstruction_A2.md`, is cited as [A2]). The hints `blind_hints_A3.md` were not opened. From parts 1 and 2 I also know the introduction and the list of statements of `paper/busemann-k-intersection/main.tex` (allowed). After the proofs were on file (06:02 PT) I read more of that paper, for Section 9.
**Not opened:** constructor files, sketches, notes, audit files, the sheet N118, other folders under `targets/`, git history.

## Verdicts

| Claim | Verdict | Level | Remark |
|---|---|---|---|
| C1 (k near n/m, m ≥ 4 even, all origin-symmetric star bodies) | **PROVED** | 1 | Theorem C′ of part 2 is used as given in the brief. Near equality in the Riesz–Sobolev inequality is *not* imported: for star-shaped sets there is a short elementary proof (Section 4) |
| C2, functions: R(T(f)) ≥ R(f) | **PROVED** | 1 | duality; equality iff T(T(f)) = cf with c > 0 |
| C2, bodies: I_kK and I_k(I_kK) | **PROVED** | 1 | the first part with f = ρ_K^{n−k}; equality iff I_k(I_kK) is a dilate of K |

No correction of the statements is needed. Section 6 has a stronger form of C1: for k near n/m, m ≥ 4 even, R_k(f) ≤ exp(−c dist_k(f)²) for *all* real even f ∈ L^{n/(n−k)}(S), so V_k(K) ≤ exp(−c d(K)²)V_k(B_K) for all K; for odd m ≥ 3 the same holds if the Fourier transform is nonnegative.

**Route for C1.** (i) R_k is Lipschitz in k with a constant that does not depend on the body (Section 2). (ii) At k = n/m the m-th power can be expanded; V_k(K) is a multiple convolution form of dilates of K and is maximal for ellipsoids (Section 3). (iii) If the bodies K_i are almost extremal at k = n/m, then almost all sums x+y, x ∈ K_i, y ∈ tK_i, lie in the expected way in dilates of one set. Since K_i is star-shaped, this makes K_i tight after a linear map, and compactness gives d(K_i) → 0 (Section 4). (iv) Near ellipsoids Theorem C′ applies for all k near n/m (Section 5).

## 0. Notation and known facts

S = S^{n−1}, n ≥ 2, σ normalized, B the unit ball, ω_n = |B|. All functions on S are even. For 0 < k < n/2 let p_k = n/(n−k), q_k = n/k; so 1 < p_k < 2 < q_k and 1/p_k+1/q_k = 1. f_[k](x) = |x|^{−n+k}f(x/|x|). H_{2j} = spherical harmonics of degree 2j, Π_{2j} the projection onto it. Λ_k, R_k, dist_k are the objects Λ, R, dist of the statements, with the index k. E always denotes a centred ellipsoid, f_E = ρ_E^{n−k}.

**(0.1)** For 0 < s < n the Fourier transform of |x|^{−n+s}Y(x/|x|), Y ∈ H_{2j}, is μ_j(s)|ξ|^{−s}Y(ξ/|ξ|) with μ_j(s) = (−1)^j 2^s π^{n/2} Γ(j+s/2)/Γ(j+(n−s)/2). So μ_j(s)μ_j(n−s) = (2π)^n. T_k has the multipliers μ_j(k), and Λ_k = T_k/μ_0(k) has the multipliers λ_j(k) = (−1)^j∏_{i<j}(2i+k)/(2i+n−k).

**(0.2)** Λ_k is bounded L^{p_k} → L^{q_k}, and it is a *compact* operator L² → L^{q_k}. The first is [A2, (1.4)]. For the second, Λ_k maps L²(S) boundedly into the Sobolev space H^s(S), s = n/2−k, and 1/q_k > 1/2 − s/(n−1) with strict inequality, so H^s(S) ⊂ L^{q_k}(S) is compact.

**(0.3)** For M ∈ GL(n) let f^M(θ) = |Mθ|^{−n+k}f(Mθ/|Mθ|), that is (f^M)_[k] = f_[k]∘M. Then R_k(f^M) = R_k(f), dist_k(f^M) = dist_k(f) [A2, (2.1)].

**(0.4)** For f ≥ 0, f ∈ L^{p_k}(S), let K_f = {x ≠ 0: f_[k](x) > 1} = {0 < |x| < f(x/|x|)^{1/(n−k)}}. This is a symmetric *star-shaped* set: x ∈ K_f and 0 < λ ≤ 1 imply λx ∈ K_f. We have |K_f| = ω_n∫f^{p_k}dσ, K_{f^M} = M^{−1}K_f, |K_f△K_g| = ω_n∫|f^{p_k}−g^{p_k}|dσ. For a star body K and f_K = ρ_K^{n−k}: K_{f_K} = K up to a null set, V_k(K)/V_k(B_K) = R_k(f_K)^{q_k}, and dist_k(f_K) ≤ d(K)^{1/p_k} with d(K) = inf_E|K△E|/|K| [A2, (6.1), (6.2)].

**(0.5) Theorem C′ (given in the brief).** For every compact I ⊂ (0, n/2) there are δ, c > 0 such that for k ∈ I and real f ∈ L^{p_k}(S), f ≠ 0, dist_k(f) ≤ δ: R_k(f) ≤ exp(−c dist_k(f)²), and R_k(f) = 1 iff f = a f_E with a ≠ 0. (The constants in my proof of this theorem in [A2] are indeed locally uniform in k: they come from the gap 1−((2+k)/(2+n−k))², from scalar inequalities with exponents in compact subsets of (1,2) and (2,∞), from the operator norms in (0.2), and from the implicit function theorem for kernels that are smooth in k.)

**(0.6)** 𝒯(A,A′,C) = |{(x,y) ∈ A×A′: x+y ∈ C}|. A* is the centred ball with |A*| = |A|. We use the Riesz–Sobolev inequality 𝒯(A,A′,C) ≤ 𝒯(A*,A′*,C*), its extension to several functions (Brascamp–Lieb–Luttinger), and Burchard's theorem (Ann. of Math. 143 (1996), 499–527): if the three measures are positive and finite, the radii of A*, A′*, C* satisfy the strict triangle inequalities, and 𝒯(A,A′,C) = 𝒯(A*,A′*,C*), then up to null sets A = a+αE, A′ = a′+α′E, C = a+a′+γE.

## 1. Proof of C2

Let p = p_k, q = q_k. Then (q−1)p = q. For f, g ∈ L^p(S) we have ∫Λf·g dσ = ∫f·Λg dσ: both sides are continuous on L^p×L^p by (0.2), and they agree for spherical harmonics.

Let f ∈ L^p be real, f ≠ 0, h = T(f) = |Λf|^{q−2}Λf. All λ_j ≠ 0, so Λf ≠ 0 and h ≠ 0, and ‖h‖_p = ‖Λf‖_q^{q−1} < ∞. Hence

(1.1) ‖Λf‖_q^q = ∫Λf·h dσ = ∫f·Λh dσ ≤ ‖f‖_p‖Λh‖_q.

Divide by ‖f‖_p‖h‖_p = ‖f‖_p‖Λf‖_q^{q−1}: R(f) ≤ ‖Λh‖_q/‖h‖_p = R(T(f)). Equality holds iff there is equality in Hölder's inequality in (1.1), that is f = c|Λh|^{q−2}Λh = cT(T(f)) with c > 0.

*Bodies.* Let k be an integer, 1 ≤ k < n/2, and let L = I_kK exist. Then ρ_L^k = γT_k(ρ_K^{n−k}) with a constant γ = γ(n,k) > 0 (Koldobsky). So Λf_K = Cρ_L^k > 0 with C > 0, and as k(q−1) = n−k, T(f_K) = C′ρ_L^{n−k} = C′f_L with C′ > 0. By the first part R(f_L) ≥ R(f_K). Next, V_k(K) = c_{n,k}|I_kK|, and V_k(B_K) = c′|K|^{(n−k)/k}, because V_k(sB) = s^{(n−k)q}V_k(B) and (n−k)q = n(n−k)/k. So by (0.4), R(f_K)^q = c″|I_kK||K|^{−(n−k)/k}, with c″ > 0 depending only on n and k, for every K such that I_kK exists. Apply this to K and to L = I_kK:

|I_k(I_kK)||I_kK|^{−(n−k)/k} ≥ |I_kK||K|^{−(n−k)/k}. ∎

## 2. R_k is Lipschitz in k, uniformly in the function

**Lemma 1.** Let I ⊂ (0, n/2) be a compact interval. There is C = C(n, I) such that for all w ≥ 0 on S with ∫w dσ = 1, all measurable s: S → {1,−1} and all k, k′ ∈ I

|R_k(s w^{1−k/n}) − R_{k′}(s w^{1−k′/n})| ≤ C|k−k′|.

Here ‖s w^{1−k/n}‖_{p_k} = 1. For a star body K with |K| = ω_n take s = 1, w = ρ_K^n; then w^{1−k/n} = f_K for every k.

*Proof.* **(a) Complex parameters.** Let z = x+iy, 0 < x < n/2, p = p_x, q = q_x, f ∈ L^p(S) complex valued with ‖f‖_p = 1, G(ξ) = |ξ|^{−n+z}f(ξ/|ξ|). Then |{|G| > τ}| = ω_nτ^{−p} for τ > 0. Let G_1 = G·1{|G| > τ_0}, G_2 = G−G_1. Then ‖G_1‖_1 = ω_n(p/(p−1))τ_0^{1−p} and ‖G_2‖_2² ≤ (2ω_n/(2−p))τ_0^{2−p}. Choose τ_0 with ‖G_1‖_1 = 1/2. So Ĝ is a function, |Ĝ_1| ≤ 1/2, and

|{|Ĝ| > 1}| ≤ |{|Ĝ_2| > 1/2}| ≤ 4(2π)^n‖G_2‖_2² ≤ C(p),

with C(p) bounded for p in compact subsets of (1,2). Ĝ is homogeneous of degree −z. With T_zf := Ĝ|_S we have |Ĝ(ξ)| = |ξ|^{−x}|T_zf(ξ/|ξ|)|, so |{|Ĝ| > 1}| = ω_n‖T_zf‖_q^q. Hence ‖T_zf‖_{q_x} ≤ C‖f‖_{p_x}, where C is locally bounded in x ∈ (0,n/2) and does not depend on y.

T_z has the multipliers μ_j(z) of (0.1), and μ_0(z) ≠ 0. So Λ_z = T_z/μ_0(z) satisfies ‖Λ_zf‖_{q_x} ≤ C_Q‖f‖_{p_x} for z in a compact set Q ⊂ {0 < Re z < n/2}. Its multipliers are λ_j(z) = (−1)^j∏_{i<j}(2i+z)/(2i+n−z), and |λ_j(z)| ≤ 1, since |2i+z| ≤ |2i+n−z| for 0 < Re z ≤ n/2.

**(b) Analytic families.** Let w, w′ ≥ 0 be bounded with ∫w = ∫w′ = 1, and let s, s′ be signs. For 0 < Re z < n/2 put (with 0^{1−z/n} = 0)

H(z) = ∫_S Λ_z(s w^{1−z/n})·s′w′^{1−z/n}dσ = Σ_jλ_j(z)h_j(z), h_j(z) = ∫_SΠ_{2j}(s w^{1−z/n})·s′w′^{1−z/n}dσ.

Each h_j is holomorphic (a finite sum of products of integrals ∫s w^{1−z/n}Y dσ), and Σ_j|λ_jh_j| ≤ ‖w^{1−x/n}‖_2‖w′^{1−x/n}‖_2 is bounded. So the partial sums are uniformly bounded and converge, and H is holomorphic (Vitali). Since |w^{1−z/n}|^{p_x} = w, part (a) gives |H(z)| ≤ C_Q for z ∈ Q, uniformly in w, w′, s, s′. By Cauchy's estimate on discs around the points of I, |H(k)−H(k′)| ≤ C|k−k′| for k, k′ ∈ I, C = C(n,I).

**(c) Duality.** Let w be bounded. As Λ_k(s w^{1−k/n}) is even, its L^{q_k} norm is the supremum of |∫Λ_k(s w^{1−k/n})g dσ| over bounded even g with ‖g‖_{p_k} = 1, that is, over g = s′w′^{1−k/n} with (w′,s′) as in (b). The set of pairs (w′,s′) does not depend on k. So R_k(s w^{1−k/n}) = sup_{(w′,s′)}|H(k)| is a supremum of functions with the Lipschitz constant C. For general w use w_j = min(w,j)/∫min(w,j) → w in L¹: by |a^{1/p}−b^{1/p}|^p ≤ |a−b|, s w_j^{1−k/n} → s w^{1−k/n} in L^{p_k}, and R_k is continuous on L^{p_k}∖{0}. ∎

## 3. The exponent k = n/m

In Sections 3 and 4, m ≥ 3 is an *integer* and k = n/m, so q_k = m and p := p_k = m/(m−1). We write F_j = (f_j)_[k], F = f_[k]. Since (m−1)k = n−k < n, convolutions of up to m−1 such functions are homogeneous, F_2*…*F_m has degree −k. Put

(3.1) 𝒬(f_1,…,f_m) = ∫_S f_1·(F_2*…*F_m)dσ = ∫_S∫_{(ℝⁿ)^{m−2}} f_1(θ)F_2(y_2)…F_{m−1}(y_{m−1})F_m(θ+y_2+…+y_{m−1}) dy dσ(θ)

(the F_j are even), and Q(f) = 𝒬(f,…,f).

**Lemma 2.** For real f_j ∈ L^p(S) the integral (3.1) converges absolutely, |𝒬(f_1,…,f_m)| ≤ C∏‖f_j‖_p, and

(3.2) ∫_S∏_{j=1}^m T_kf_j dσ = (2π)^n𝒬(f_1,…,f_m).

*Proof.* First let f_j ∈ C^∞(S). Then u_j = F̂_j is smooth off 0 and homogeneous of degree −k, u_j|_S = T_kf_j. The convolution D = F_2*…*F_m converges absolutely off 0 and |D| ≤ C|x|^{−k}. *We have D̂ = u_2…u_m.* For this let F_j^ε = F_je^{−ε|x|²} ∈ L¹. Its transform is u_j*γ_ε with Gaussian probability densities γ_ε, and |u_j*γ_ε| ≤ C|ξ|^{−k} uniformly in ε. The transform of F_2^ε*…*F_m^ε is the product of these functions. Let ε → 0; both sides converge as tempered distributions by dominated convergence, with the majorants C|x|^{−k} and C|ξ|^{−(m−1)k}, (m−1)k < n.

D has degree −k = −n+(n−k) and D|_S is bounded, so Π_{2j}(D̂|_S) = μ_j(n−k)Π_{2j}(D|_S) by (0.1). As μ_j(k)μ_j(n−k) = (2π)^n,

∫_Su_1·u_2…u_m dσ = Σ_jμ_j(k)μ_j(n−k)∫_SΠ_{2j}f_1·Π_{2j}(D|_S)dσ = (2π)^n∫_Sf_1D dσ.

For f_j ≥ 0 in L^p choose smooth f_j^{(l)} ≥ 0 that converge to f_j in L^p and a.e. By (3.2) for smooth functions, Hölder's inequality and (0.2), 𝒬(f_1^{(l)},…,f_m^{(l)}) ≤ C∏‖f_j^{(l)}‖_p; Fatou's lemma gives the bound for f_j. So (3.1) converges absolutely for all real f_j ∈ L^p. Both sides of (3.2) are continuous m-linear forms on L^p(S), and they agree for smooth functions. ∎

**Consequences.** (2π)^nQ(1) = μ_0(k)^m. If m is *even*, then |T_kf|^m = (T_kf)^m, so for real f ∈ L^p, f ≠ 0,

(3.3) R_k(f)^m = 𝒬(f,…,f)/(Q(1)‖f‖_p^m) ≤ Q(|f|)/(Q(1)‖f‖_p^m), with equality for f ≥ 0.

For f ≥ 0 polar coordinates give, since F^{*(m−1)} has degree −k,

(3.4) ∫_{K_f}F^{*(m−1)}dx = nω_n∫_SF^{*(m−1)}(θ)∫_0^{f(θ)^{1/(n−k)}}r^{n−1−k}dr dσ = (nω_n/(n−k))Q(f).

If |det M| = 1, then Q(f^M) = Q(f) by (3.4) and (F∘M)^{*(m−1)} = F^{*(m−1)}∘M.

**Lemma 3 (sharp inequality at k = n/m).** Let f ≥ 0, ‖f‖_p = 1, K = K_f (so |K| = ω_n), H = F^{*(m−2)}, L = {H > 1}, ℓ = (|L|/ω_n)^{1/n}; let ℓ_1 be the value of ℓ for f = 1. Let dμ(t) = (n−k)t^{−n+k−1}dt, dν(r) = 2k r^{−2k−1}dr on (0,∞). Then ℓ ≤ ℓ_1 < ∞ and

(3.5) (nω_n/(n−k))Q(f) = ∬𝒯(K,tK,rL)dμ(t)dν(r) ≤ ∬𝒯(B,tB,rℓB)dμ(t)dν(r) = (ℓ/ℓ_1)^{2k}(nω_n/(n−k))Q(1).

In particular Q(f) ≤ Q(1).

*Proof.* H has degree −n+(m−2)k = −2k. By homogeneity F = ∫1_{tK}dμ(t) and H = ∫1_{rL}dν(r). As F, H are even, the left side of (3.4) is ∬1_K(x)F(y)H(x+y)dxdy, which gives the first equality. The inequality is the Riesz–Sobolev inequality. The substitution r → r/ℓ gives ∬𝒯(B,tB,rℓB)dμdν = ℓ^{2k}J with J = ∬𝒯(B,tB,rB)dμdν. For f = 1 we have K = B, H(x) = (ℓ_1/|x|)^{2k}, L = ℓ_1B, and the first equality reads (nω_n/(n−k))Q(1) = ℓ_1^{2k}J.

*Bound for ℓ.* The level sets of F have the same measures as those of |x|^{−n+k}. So by the Brascamp–Lieb–Luttinger inequality ∫_AH dx ≤ ∫_{A*}(ℓ_1/|x|)^{2k}dx for |A| < ∞. If A ⊂ L and |A| = ω_na^n, then ω_na^n ≤ ∫_AH ≤ (n/(n−2k))ω_nℓ_1^{2k}a^{n−2k}; hence |L| < ∞. For A = L, polar coordinates give ∫_LH dx = (n/(n−2k))ω_n∫_SH^{n/(2k)}dσ = (n/(n−2k))|L|. So ω_nℓ^n ≤ ω_nℓ_1^{2k}ℓ^{n−2k}, that is ℓ ≤ ℓ_1. ∎

## 4. Almost extremal functions at k = n/m

**Proposition 4.** Let m ≥ 3 be an integer, k = n/m, f_i ≥ 0, ‖f_i‖_p = 1, Q(f_i) → Q(1). Then inf_E|K_{f_i}△E| → 0.

*Proof.* Let K_i = K_{f_i}, and L_i, ℓ_i as in Lemma 3.

**Step 1 (sums).** Put D_i(t,r) = 𝒯(B,tB,rℓ_iB) − 𝒯(K_i,tK_i,rL_i) ≥ 0. By (3.5), ℓ_i → ℓ_1 and ∬D_i dμdν → 0. The sets K_i and L_i are star-shaped, so |tK_i△t′K_i| = |t^n−t′^n|ω_n and |rL_i△r′L_i| ≤ |r^n−r′^n|ω_nℓ_1^n; and 𝒯(A,A′,C) changes by at most |A||A′△A″| if A′ is replaced by A″, and by at most |A||C△C′| if C is replaced by C′. So the D_i are Lipschitz on compact subsets of (0,∞)², uniformly in i, and therefore

(4.1) D_i → 0 locally uniformly on (0,∞)².

Fix t = 1/(4n²) and let N_i = ((1−t)/ℓ_i)L_i, |N_i| = (1−t)^nω_n. If z ∈ (1−t)B and y ∈ tB, then z−y ∈ B, so 𝒯(B,tB,(1−t)B) = |tB||(1−t)B|. By (4.1)

η_i := |{(y,z) ∈ tK_i×N_i: z−y ∉ K_i}| = |tK_i||N_i| − 𝒯(K_i,tK_i,N_i) → 0.

**Step 2 (tightness).** *There are A_i with |det A_i| = 1 and a number R_1 = R_1(n) such that |A_iK_i∖R_1B| → 0.* We omit the index i. Let Y = {y ∈ tK: |{z ∈ N: z−y ∉ K}| ≤ √η}. Then |tK∖Y| ≤ √η. For y ∈ Y the set N−y lies in K up to measure √η, so

|N△(K+y)| = |(N−y)△K| ≤ |K|−|N|+2√η ≤ ntω_n+2√η =: γ.

Hence |K△(K+d)| ≤ 2γ for d ∈ Y−Y. If d is a sum of n elements of Y−Y, then by the triangle inequality |K△(K+d)| ≤ 2nγ = ω_n/2+4n√η ≤ ω_n for large i. So d belongs to 𝒟 = {d: |K∩(K+d)| ≥ ω_n/2}. As ∫|K∩(K+d)|dd = ω_n², we have |𝒟| ≤ 2ω_n. Thus

(4.2) (Y−Y)+…+(Y−Y) (n terms) ⊂ 𝒟, |𝒟| ≤ 2ω_n.

*Now K is star-shaped.* For x ∈ tK let b(x) = |{λ ∈ (0,1]: λx ∉ Y}|. As λx ∈ tK,

∫_{tK}b dx = ∫_0^1|{x ∈ tK: λx ∈ tK∖Y}|dλ ≤ ∫_0^1min(ω_n, λ^{−n}√η)dλ → 0 as η → 0.

So Y′ = {x ∈ tK: b(x) ≤ 1/8} satisfies |tK∖Y′| → 0. If x ∈ Y′ and |s| ≤ 1/2, then sx ∈ Y−Y: the set Λ_x = {λ ∈ (0,1]: λx ∈ Y} has measure ≥ 7/8, and Λ_x and Λ_x+s lie in an interval of length ≤ 3/2 < 7/4, so they have a common point λ, and sx = λx−(λ−s)x. By (4.2), for x_1,…,x_n ∈ Y′ the parallelepiped {Σs_jx_j: |s_j| ≤ 1/2} lies in 𝒟, so

|det(x_1,…,x_n)| ≤ 2ω_n for all x_1,…,x_n ∈ Y′.

|Y′| > 0 for large i, so the supremum Δ of these determinants is positive. Choose x_j ∈ Y′ with |det(x_1,…,x_n)| ≥ Δ/2. By Cramer's rule every x ∈ Y′ is Σc_jx_j with |c_j| ≤ 2. Let A be the linear map with Ax_j = βe_j, β = |det(x_1,…,x_n)|^{1/n} ≤ (2ω_n)^{1/n}. Then |det A| = 1 and AY′ ⊂ [−2β,2β]^n ⊂ tR_1B with R_1 = 2√n(2ω_n)^{1/n}/t. Hence |AK∖R_1B| = t^{−n}|A(tK)∖tR_1B| ≤ t^{−n}|tK∖Y′| → 0.

**Step 3 (compactness).** Let g_i = f_i^{A_i^{−1}}. Then K_{g_i} = A_iK_i, ‖g_i‖_p = 1, Q(g_i) = Q(f_i) → Q(1). Let g_i′ = min(g_i, R_1^{n−k}). As (a−b)^p ≤ a^p−b^p for a ≥ b ≥ 0,

‖g_i−g_i′‖_p^p ≤ ∫(g_i^p−R_1^n)_+dσ = |A_iK_i∖R_1B|/ω_n → 0.

The g_i′ are uniformly bounded. Pass to a subsequence with g_i′ ⇀ g weakly in L²(S), g ≥ 0. By (0.2), T_kg_i′ → T_kg and T_k(g_i−g_i′) → 0 in L^m. So by (3.2), Q(g) = lim Q(g_i) = Q(1). Also ‖g‖_p ≤ liminf‖g_i′‖_p ≤ 1. By Lemma 3, Q(g) ≤ Q(1)‖g‖_p^m, so ‖g‖_p = 1 = lim‖g_i′‖_p. Weak convergence and convergence of the norms give g_i′ → g, hence g_i → g, in L^p. So |A_iK_i△K_g| = ω_n∫|g_i^p−g^p|dσ → 0.

**Step 4 (equality).** Q(g) = Q(1) and ‖g‖_p = 1. By (3.5) for g, ℓ = ℓ_1 and 𝒯(K_g,tK_g,rL_g) = 𝒯(B,tB,rℓ_1B) for a.e. (t,r), and by continuity for all (t,r). For t = 1, r = 1/ℓ_1 the three balls have radius 1, and Burchard's theorem gives K_g = a+E up to a null set. K_g is symmetric, so a = 0. Therefore |K_i△A_i^{−1}E| = |A_iK_i△E| → 0 along the subsequence. Every subsequence of (f_i) has such a further subsequence, which proves the proposition. ∎

## 5. Proof of C1

Let m ≥ 4 be even and k_0 = n/m ∈ (0,n/2). Suppose that no ε > 0 has the property in C1. Then there are real k_i → k_0 and origin-symmetric star bodies K_i that are not centred ellipsoids, with V_{k_i}(K_i) ≥ V_{k_i}(B_{K_i}). (For centred ellipsoids there is equality by (0.3), (0.4).) The quotient V_k(K)/V_k(B_K) does not change under dilations, so we may assume |K_i| = ω_n. Let w_i = ρ_{K_i}^n, so ∫w_idσ = 1.

By (0.4), R_{k_i}(w_i^{1−k_i/n}) ≥ 1. By Lemma 1, applied to a compact interval that contains k_0 in its interior, R_{k_0}(w_i^{1−k_0/n}) ≥ 1−C|k_i−k_0|. The functions f_i = w_i^{1−k_0/n} are nonnegative and ‖f_i‖_{p_{k_0}} = 1. As m is even, (3.3) and Lemma 3 give

(1−C|k_i−k_0|)^m ≤ R_{k_0}(f_i)^m = Q(f_i)/Q(1) ≤ 1.

So Q(f_i) → Q(1). Here K_{f_i} = K_i up to a null set, and Proposition 4 gives d(K_i) → 0. By (0.4), the functions ρ_{K_i}^{n−k_i} satisfy dist_{k_i}(ρ_{K_i}^{n−k_i}) ≤ d(K_i)^{1/p_{k_i}} → 0. For large i this is at most the number δ of Theorem C′ for the compact interval. Theorem C′ gives R_{k_i}(ρ_{K_i}^{n−k_i}) ≤ 1, with equality only if ρ_{K_i}^{n−k_i} = a f_E, that is, only if K_i is a centred ellipsoid. So V_{k_i}(K_i) < V_{k_i}(B_{K_i}), a contradiction. ∎

The sign of the Fourier transform plays no role: at k_0 the exponent m is even, and Lemma 1 and Theorem C′ do not need a sign.

## 6. A stronger form

**Theorem 5.** Let m ≥ 3 be an integer. There are ε, c > 0, depending on n and m, such that for all real k with |k−n/m| ≤ ε and all real f ∈ L^{p_k}(S), f ≠ 0, where for *odd* m we assume in addition T_kf ≥ 0 a.e.,

R_k(f) ≤ exp(−c dist_k(f)²), and R_k(f) = 1 iff f = a f_E, a ≠ 0.

Hence V_k(K) ≤ exp(−c d(K)²)V_k(B_K) (with another c) for all origin-symmetric star bodies K if m is even, and for those with (‖x‖_K^{−n+k})^ ≥ 0 if m is odd.

*Proof.* The statement on bodies follows from the first one, because d(K) ≤ C dist_k(f_K): for dist_k(f_K) ≤ 1/8 this is [A2, (6.3)], and always d(K) ≤ 1.

By Theorem C′ and dist_k ≤ 1 it suffices to show: for every δ > 0 there are ε, c_0 > 0 such that R_k(f) ≤ 1−c_0 if |k−k_0| ≤ ε, k_0 = n/m, and dist_k(f) ≥ δ (and T_kf ≥ 0 if m is odd). Suppose not. Then there are k_i → k_0 and f_i with ‖f_i‖_{p_{k_i}} = 1, dist_{k_i}(f_i) ≥ δ, R_{k_i}(f_i) ≥ 1−1/i. Let s_i = 1 where f_i ≥ 0 and s_i = −1 elsewhere, w_i = |f_i|^{p_{k_i}}, e_i = s_iw_i^{1−k_0/n}. So f_i = s_iw_i^{1−k_i/n}, and ‖e_i‖_p = 1 for p = p_{k_0}.

*Claim: 𝒬(e_i,…,e_i) → Q(1) and Q(|e_i|) → Q(1).* We have 𝒬(e_i,…,e_i) ≤ Q(|e_i|) ≤ Q(1) by (3.1) and Lemma 3. By (3.2), 𝒬(e_i,…,e_i)/Q(1) = ∫(Λ_{k_0}e_i)^mdσ. For even m this is R_{k_0}(e_i)^m ≥ (1−1/i−C|k_i−k_0|)^m by Lemma 1. For odd m it is at least R_{k_0}(e_i)^m − 2‖(Λ_{k_0}e_i)_−‖_m^m, and ‖(Λ_{k_0}e_i)_−‖_m ≤ C|k_i−k_0|: for bounded g = w′^{1−k_0/n} ≥ 0 with ‖g‖_p = 1, the function H of Lemma 1(b) with s′ = 1 satisfies H(k_i) = ∫Λ_{k_i}f_i·w′^{1−k_i/n}dσ ≥ 0, so ∫Λ_{k_0}e_i·g dσ = H(k_0) ≥ −C|k_i−k_0|. (For unbounded w_i approximate as in Lemma 1(c).) This proves the claim.

By Proposition 4 for |e_i| there are ellipsoids E_i with |K_{|e_i|}△E_i| → 0. So |E_i| → ω_n, and after a dilation of E_i with factor tending to 1 we may assume |E_i| = ω_n, E_i = M_iB, |det M_i| = 1. Replace f_i by f_i^{M_i} (formed with k_i) and e_i by e_i^{M_i} (formed with k_0). These come from the same pair s_i(M_iθ/|M_iθ|), |M_iθ|^{−n}w_i(M_iθ/|M_iθ|), and all assumptions and the claim are preserved (𝒬 is invariant by (3.2), since |det M_i| = 1 and ∫_Sφ(N·)dσ = |det N|^{−1}∫_Sφ dσ for φ homogeneous of degree −n). Now |K_{|e_i|}△B| → 0, that is, w_i → 1 in L¹(σ).

By |a^{1/p}−1|^p ≤ |a−1|, ‖e_i−s_i‖_p^p ≤ ‖w_i−1‖_1 → 0. Pass to a subsequence with s_i ⇀ s weakly in L²(S), |s| ≤ 1. By (0.2), Λ_{k_0}s_i → Λ_{k_0}s, hence Λ_{k_0}e_i → Λ_{k_0}s, in L^m; so 𝒬(s,…,s) = lim𝒬(e_i,…,e_i) = Q(1). Compare the integrals (3.1) for s and for 1. Equality forces, with s(x) := s(x/|x|) and by homogeneity,

s(y_1)s(y_2)…s(y_{m−1})s(y_1+y_2+…+y_{m−1}) = 1 for a.e. (y_1,…,y_{m−1}) ∈ (ℝⁿ)^{m−1}, and |s| = 1 a.e.

Replace y_1 by −y_1; s is even. With v = y_2+…+y_{m−1} we get s(v+y_1) = s(v−y_1) for a.e. (v,y_1), so s(a) = s(b) for a.e. (a,b), and s is constant, s = ±1. Then ‖s_i−s‖_2² = 2−2∫s_is dσ → 0, and as p_{k_i} < 2,

‖f_i−s‖_{p_{k_i}} ≤ ‖w_i^{1−k_i/n}−1‖_{p_{k_i}}+‖s_i−s‖_2 ≤ ‖w_i−1‖_1^{1/p_{k_i}}+‖s_i−s‖_2 → 0.

As s = ±f_B, dist_{k_i}(f_i) → 0, a contradiction. ∎

## 7. Remarks

1. The proofs of C1 and Theorem 5 are by contradiction and give no value of ε. It depends on n and m, and nothing is claimed for k that is not close to some n/m.
2. The local theorem is needed: Proposition 4 and Lemma 1 alone only give V_k(K) ≤ (1+o(1))V_k(B_K) as k → n/m.
3. Step 2 of Proposition 4 replaces an inverse theorem for the Riesz–Sobolev inequality. It uses that K is star-shaped, twice: for |tK△t′K| and for the passage from Y to the segments [−1/2,1/2]x.
   *Alternative:* Steps 2–4 can be replaced by Theorem 1.1 of Christ, arXiv:1506.00157 (Section 9). By (4.1) with t = 1, r = 1/ℓ_i it applies to the triple (K_i, K_i, ℓ_i^{−1}L_i), three sets of measure ω_n, and gives centred ellipsoids E_i and vectors v_i with |K_i△(E_i+v_i)| → 0. As K_i = −K_i, |(E_i+v_i)△(E_i−v_i)| → 0. Since |E∩(E+v)| does not increase along rays (Brunn–Minkowski), |E_i△(E_i+v_i)| ≤ |E_i△(E_i+2v_i)| → 0, so |K_i△E_i| → 0. Both routes give Proposition 4.
4. By C2 the map T does not decrease R. So a maximizer f of R, if there is one, satisfies T(T(f)) = cf.

## 8. Numerical tests (evidence only)

`code_blind_A3/test_part3.py`, output `test_part3_output.txt`.
- Formula (3.2) for n = 2, m = 3 and m = 4: the convolution F*F was computed by direct quadrature in the plane, for four functions, one of them with changes of sign. Both sides agree in all 8 decimals printed.
- Chain (3.5), n = 2, m = 5, 6, 7, 8, 600 random f ≥ 0 each: Q(f)/Q(1) ≤ (ℓ/ℓ_1)^{2k} ≤ 1 without exception.
- Lemma 1: 400 pairs (w,s) in each of the dimensions 2, 4, 6, 8, with narrow high spikes: the difference quotients in k are at most 1.13, 0.55, 0.28, 0.20.
- C2: 2500 real functions with changes of sign in dimensions 2, 3, 5, 8, 11: always R(T(f)) > R(f).
- C1: 5000 zonal bodies in dimensions 4, 5, 6, 8, 12, |k−n/m| ≤ 0.1, m = 4, 6: always R_k < 1.
- Theorem 5, n = 2, |k−2/m| ≤ 0.02, 120 functions for each of m = 4, 6 (half of them with changes of sign) and m = 3, 5 (with T_kf ≥ 0), distances up to 0.92: always R_k < 1; dist_k is bounded from above by minimization over a and E, and −log R_k/dist_k² ≥ 0.099, 0.023, 0.117, 0.113 for m = 4, 6, 3, 5. (These bounds include functions far from all f_E.)

## 9. Literature

Searched on arXiv and on the web after 06:02 PT. I did not find C1, Theorem 5, or C2 for k ≥ 2. No result came from a copy of this repository. The closest sources:

- **For C1, method:** M. Christ, *On an extremization problem concerning Fourier coefficients*, arXiv:1506.00153. For indicator functions of sets in ℝ^d he proves that ellipsoids are the only maximizers of ‖1̂_E‖_q/|E|^{1/q′} for q close to an even integer m, if m is large (Theorem 2.6), if d = 1 (Theorem 2.9), and for d = 2, m = 4 (Theorem 2.11). The ingredients are parallel to those here: rearrangement at even exponents, precompactness of maximizing sequences (Theorem 2.2), and a local inequality with a quadratic remainder that is stable under small changes of the exponent (Proposition 2.5). (I read these statements, not all proofs.) A record of C1 should cite it. C1 does not follow from it, since our functions are homogeneous and not indicator functions.
- **Near equality:** M. Christ, *Near equality in the Riesz–Sobolev inequality in higher dimensions*, arXiv:1506.00157, Theorem 1.1 (statement read in the source): let d ≥ 1; for all τ, ε > 0 there is δ > 0 such that the following holds for all measurable E_1, E_2, E_3 ⊂ ℝ^d with positive finite measures whose radii r_j = |E_j|^{1/d} satisfy r_i+r_j ≥ r_k+τ max r for all permutations. If the Riesz–Sobolev form is ≥ (1−δ) times its value for the balls, then there are a centred ellipsoid 𝓔 and v_1+v_2+v_3 = 0 with |E_j△(r_j|𝓔|^{−1/d}𝓔+v_j)| ≤ ε|E_j|. Its proof is by induction on d from the case d = 1, which rests on an inverse theorem of additive combinatorics. Section 4 does not need it.
- **The exponents k = n/m themselves:** `paper/busemann-k-intersection`, Theorem `thm:multi` and Remark `rem:real`, also for real n/m; equality cases for positive continuous functions. So what C1 adds is the interval around n/m. For 0 < k < 1 and n a power of 2 the inequality (without the equality cases) is in Remark `rem:small` of that paper for all real k. R. Adamczak, G. Paouris, P. Pivovarov, P. Simanjuntak, arXiv:2211.16263, Theorem 2.3: 0 < k < 1 with n/k an integer.
- **C2, functions:** this is the monotonicity in the power method for norms of operators between L^p spaces: D. W. Boyd, *The power method for l^p norms*, Linear Algebra Appl. 9 (1974), 95–101. As Λ is self-adjoint and the exponents are dual, T is half a step of that method, with the same proof.
- **C2, bodies:** for projection bodies the analogous inequality, |ΠK||K|^{−(n−1)} ≥ |Π²K||ΠK|^{−(n−1)} with equality iff Π²K is homothetic to K, is the *class reduction* of R. Schneider (Results Math. 11 (1987)) and E. Lutwak. I did not find the case k = 1 of C2 stated, but it is the direct dual of this known argument and should not be presented as new. E. Milman, S. Shabelman, A. Yehudayoff, arXiv:2408.08171, Theorem 1.1: for n ≥ 3, I²K = cK only for centred ellipsoids; so for k = 1, n ≥ 3 equality in C2 holds only for centred ellipsoids.

## 10. Time line (22 December 2026, Pacific time)

- 05:46 statements of part 3 read. 05:58 tests. 06:02 first version with complete proofs on file (level 1, no hints, no literature search before this time). 06:02–06:12 literature search (Section 9) and the test of Theorem 5. Then final reading; added after 06:02: the alternative in Remark 3, Section 9, one test and two short explanations. The proofs are unchanged since 06:02. 06:16 all tests repeated with the final script. FINAL.
