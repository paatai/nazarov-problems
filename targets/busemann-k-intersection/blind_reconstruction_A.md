Curated by Paata Ivanisvili

# Blind reconstruction A (level 1), target `busemann-k-intersection`, problem N118

Date: Dec 21, 2026. Files of the repository that were read: `blind_statements_A.md`, `targets/ROLES.md`, `problems/N118-*/problem.tex`.
No forbidden file was opened, listed or searched, and no forbidden content was seen. All proofs below were found from the statements only.

## 0. Verdicts

| Claim | Verdict | Route (section) |
|---|---|---|
| C1 inequality | **VALID**, complete proof | multilinear Fourier identity + Riesz rearrangement (2, 3, 4) |
| C1 equality | **VALID**, complete elementary proof | dilates + one-dimensional fibres + Löwner ellipsoid (4) |
| C2 inequality and equality | **VALID**, complete proof | the same (2, 3, 4) |
| C3 | **VALID**, complete proof | K = I_{n-k}L and C1 (5) |
| C4 | **VALID**, complete proof | C2 with the last body an ellipsoid (5) |
| C5, first bound | **VALID**, complete proof, with the printed constant 3 (I get exp((k²+2k)/n²)) | complex interpolation between the exponents n/(2p+2) and n/(2p) (6) |
| C5, second bound and the last sentence | **VALID**, complete proof; rate exp(C(log n/n)^{2/3}) | sharp Hausdorff–Young + a two-level splitting (6) |
| C6 inequality and equality | **VALID**, complete proof | bilinear identity on R^N x R^N + Cauchy–Schwarz + sharp HLS (7) |
| C7 | **VALID**, complete proof (the implication; (M) itself is not claimed) | bilinear identity + Hölder + Minkowski (7) |
| C8 | **VALID WITH A CORRECTION** | see Section 8: for k = 2 and k = 4 special cases of C1 (bodies invariant under unit complex numbers / unit quaternions) ARE in print |

Imported theorems (all with hypotheses checked where they are used): the Riesz rearrangement inequality for three functions; the
Bochner–Hecke formula; positivity and approximation property of the Poisson kernel of the ball; Hadamard's three lines theorem; the product
formula for |Γ(a+ib)|; the sharp Hausdorff–Young inequality (only for C5, second bound); Lieb's sharp HLS inequality with its
equality cases (only for C6); uniqueness of the minimal volume ellipsoid (only for equality in C1, C2). The equality theorem of Burchard for the Riesz
inequality is NOT needed.

## 1. Conventions and the operators T_z

n ≥ 3. f^(ξ) = ∫ f(x) e^{-ix·ξ} dx. σ is the invariant probability measure on S^{n-1}, |S^{n-1}| the area, κ_n = |B_2^n| = |S^{n-1}|/n. ‖·‖_p is the norm of
L^p(S^{n-1},σ). The index e means "even". 𝓗_j are the spherical harmonics of degree j, π_j the projection onto 𝓗_j. For a function h on the sphere and 0 < Re z < n put

  h^{[z]}(x) = h(x/|x|) |x|^{-(n-z)}  (homogeneous of degree −(n−z), locally integrable if h is bounded).

For even j let

  m_j(z) = (−1)^{j/2} π^{n/2} 2^z Γ((j+z)/2)/Γ((j+n−z)/2),  t_j(z) = m_j(z)/m_0(z) = (−1)^{j/2} Π_{i=0}^{j/2−1} (2i+z)/(2i+n−z).

For h ∈ C_e^∞(S^{n−1}) put M_z h = Σ m_j(z) π_j h and T_z h = Σ t_j(z) π_j h. As |m_j(z)| grows polynomially in j and ‖π_jh‖_∞ decays faster than any power,
these are again in C_e^∞. T_z 1 = 1. On L²_e, |t_j(z)| ≤ 1 if 0 < Re z ≤ n/2 (compare |2i+z| ≤ |2i+n−z|), so T_z is a contraction there.

P_s u = Σ s^j π_j u (0<s<1) is the Poisson operator: it has a positive kernel, maps C(S^{n−1}) into C^∞, P_s u → u uniformly as s→1 for u ∈ C(S^{n−1}), P_s1 = 1, it commutes
with all rotations and with T_z.

**Lemma 1.** Let f be an even Schwartz function on R^n, 0 < Re z < n, F(θ) = ∫_0^∞ r^{n−z−1} f(rθ) dr, G(θ) = ∫_0^∞ t^{z−1} f^(tθ) dt. Then F, G ∈ C_e^∞ and G = M_z F.

*Proof.* Smoothness: θ-derivatives of f(rθ) are bounded by C_M(1+r)^{−M}. Let Y ∈ 𝓗_j, j even, also regarded as a homogeneous harmonic polynomial, a = (n−z+j)/2, b = (z+j)/2. By polar
coordinates |S^{n−1}| ∫ G Y dσ = ∫ f^(ξ) Y(ξ)|ξ|^{−(n−z)−j} dξ and Γ(a)2^a|ξ|^{−2a} = ∫_0^∞ s^{a−1}e^{−s|ξ|²/2} ds. By Bochner–Hecke, (Y e^{−s|·|²/2})^ (x) =
(−i)^j (2π)^{n/2} s^{−n/2−j} Y(x) e^{−|x|²/(2s)}. Using ∫ f^ g = ∫ f g^ and Fubini (absolute convergence because ∫|f^||ξ|^{−(n−Re z)} < ∞ and ∫|f||x|^{−Re z} < ∞),

∫ f^ Y|ξ|^{−(n−z)−j} = (−1)^{j/2}(2π)^{n/2}/(Γ(a)2^a) ∫ f(x)Y(x) ∫_0^∞ s^{a−1−n/2−j}e^{−|x|²/(2s)} ds dx = (−1)^{j/2}(2π)^{n/2} 2^{b−a} Γ(b)/Γ(a) ∫ f(x) Y(x)|x|^{−z−j} dx,

since a−n/2−j = −b. As (2π)^{n/2}2^{b−a} = π^{n/2}2^z, the right side is m_j(z)|S^{n−1}|∫ F Y dσ. So π_jG = m_j(z)π_jF for all even j. ∎

Dual form: for h ∈ C_e^∞ the tempered distribution h^{[z]} has the Fourier transform (M_z h)(ξ/|ξ|)|ξ|^{−z} (test with f and use that M_z is symmetric). (1.1)

**Lemma 2.** Let 1 ≤ k ≤ n−1 be an integer, K, L origin-symmetric star bodies. Then L = I_kK if and only if π_j ρ_L^k = c_{n,k} t_j(k) π_j ρ_K^{n−k} for all even j, with c_{n,k} = κ_{n−k}/κ_k.
("ρ_L^k = c_{n,k}T_kρ_K^{n−k}".) In particular I_kK is unique if it exists.

*Proof.* vol_k(L∩H) = κ_k ∫_{S∩H} ρ_L^k and vol_{n−k}(K∩H^⊥) = κ_{n−k}∫_{S∩H^⊥} ρ_K^{n−k} (probability measures on the subspheres). So for g,h ∈ C_e(S^{n−1}) we need
(i) ∫_{S∩H} g = ∫_{S∩H^⊥} h for all H ∈ G(n,k) ⟺ (ii) π_jg = t_j(k)π_jh for all even j. For Y ∈ 𝓗_j apply ∫_H f^ = (2π)^k∫_{H^⊥} f to f = Ye^{−|x|²/2}, f^ = (2π)^{n/2}(−1)^{j/2}Y e^{−|ξ|²/2}; in polar
coordinates of H and H^⊥ this reads ∫_{S∩H^⊥}Y = C(−1)^{j/2}Γ((j+k)/2)/Γ((j+n−k)/2) ∫_{S∩H}Y with C independent of j, and j = 0 gives C, so ∫_{S∩H^⊥}Y = t_j(k)∫_{S∩H}Y. (1.2)
(ii)⇒(i): by (1.2), (i) holds for P_sg, P_sh; let s→1. (i)⇒(ii): (i) is preserved by simultaneous rotations and averages over them, and π_j is such an average (over SO(n), with the character of 𝓗_j;
n ≥ 3, the 𝓗_j are irreducible and pairwise inequivalent). So (i) holds for π_jg, π_jh, and by (1.2) all integrals of Y = π_jg − t_j(k)π_jh over the subspheres S∩H, H∈G(n,k), vanish. Averaging over H inside a
hyperplane u^⊥, ∫_{S∩u^⊥}Y = 0 for all u, and (1.2) with k = 1 gives t_j(1)Y(u) = 0, t_j(1) ≠ 0. So Y = 0. ∎

**Linear maps.** For A ∈ GL_n(R): I_k(AK) = |det A|^{1/k} A^{−*} I_kK. (1.3) Indeed, with V = A^*H: AK∩H^⊥ = A(K∩V^⊥), A^{−*}L∩H = A^{−*}(L∩V), and |det A|_{V^⊥}| = |det A|·|det A^{−*}|_V| (write A as a
block triangular matrix from V⊕V^⊥ to H⊕H^⊥). In particular I_k of a centred ellipsoid E exists and is a dilate of the polar ellipsoid E°.

## 2. The multilinear identity

**Theorem A.** Let l ≥ 3, z_1,…,z_l ∈ C, Re z_i > 0, Σz_i = n. For bounded measurable even h_1,…,h_l on S^{n−1} let H_i = h_i^{[z_i]} and

  Λ_z(h_1,…,h_l) = ∫_{S^{n−1}} h_l(ω) (H_1*⋯*H_{l−1})(ω) dσ(ω).

This integral (over S^{n−1}×(R^n)^{l−2}) converges absolutely, and for h_i ∈ C_e^∞

  (A) ∫_{S^{n−1}} Π_{i=1}^l M_{z_i}h_i dσ = (2π)^n Λ_z(h_1,…,h_l).

*Proof.* Choose φ ∈ C_c^∞((0,∞)), φ ≥ 0, supported so close to 1 that ν_i = ∫_0^∞ r^{n−z_i−1}φ(r)dr and the same numbers for Re z_i are ≠ 0. Let first h_i ∈ C_e^∞ and f_i(x) = h_i(x/|x|)φ(|x|) ∈ C_c^∞(R^n∖{0}). By Lemma 1,
∫_0^∞ t^{z_i−1}f_i^(tθ)dt = ν_i (M_{z_i}h_i)(θ), absolutely convergent uniformly in θ. Multiply these l identities, integrate in θ and substitute t_l = r, t_i = r s_i (i<l); since Σz_i = n the power of r is r^{n−1}, and by
Fubini, with f^s(x) = s^{−n}f(x/s), (f^s)^(ξ) = f^(sξ),

Πν_i ∫ΠM_{z_i}h_i dσ = |S^{n−1}|^{−1} ∫_{(0,∞)^{l−1}} Π_{i<l}s_i^{z_i−1} ∫_{R^n} f_l^(ξ)Π_{i<l}f_i^(s_iξ) dξ ds
          = (2π)^n|S^{n−1}|^{−1} ∫_{(0,∞)^{l−1}} Π_{i<l}s_i^{z_i−1} (f_l * f_1^{s_1} * ⋯ * f_{l−1}^{s_{l−1}})(0) ds.  (2.1)

Take h_i ≡ 1 and z_i replaced by Re z_i in (2.1): the last integrand is ≥ 0, so the last integral is finite with all f_i replaced by φ(|x|). Hence for all bounded measurable h_i the last expression in (2.1), written out as an integral
over s and over {x_1+…+x_l = 0}, converges absolutely, and we may integrate in s first: ∫_0^∞ s^{z_i−1}f_i^s(x)ds = ν_i H_i(x) (substitute u = |x|/s). So the last expression is
(2π)^n|S^{n−1}|^{−1}Π_{i<l}ν_i ∫_{R^n} f_l(x)(H_1*⋯*H_{l−1})(x)dx. The convolution is homogeneous of degree Σ_{i<l}(z_i−n)+(l−2)n = −z_l, and polar coordinates give (2π)^n Π_{i≤l}ν_i · Λ_z(h_1,…,h_l). ∎

Consequences, for k_i > 0 real, Σk_i = n, **k** = (k_1,…,k_l):

(A1) Λ_**k** is a positive l-linear form with |Λ_**k**(h_1,…,h_l)| ≤ Λ_**k**(1,…,1)Π‖h_i‖_∞, so it is continuous for uniform convergence; (2π)^nΛ_**k**(1,…,1) = Πm_0(k_i) ∈ (0,∞).

(A2) |Λ_z(h_1,…,h_l)| ≤ Λ_{Re z}(|h_1|,…,|h_l|).

(A3) If h_i, g_i ∈ C_e(S^{n−1}) and π_jg_i = t_j(k_i)π_jh_i for all even j, then ∫Πg_i dσ = Λ_**k**(h_1,…,h_l)/Λ_**k**(1,…,1). (Apply (A) to P_sh_i, T_{k_i}P_sh_i = P_sg_i, and let s→1, using (A1).)

## 3. Rearrangement

For measurable sets of finite measure let I(E_1,…,E_l) = (1_{E_1}*⋯*1_{E_l})(0) = ∫_{x_1+…+x_l=0}Π1_{E_i}(x_i); E^* is the centred ball with |E^*| = |E|.

**Lemma 3.** I(E_1,…,E_l) ≤ I(E_1^*,…,E_l^*) for l ≥ 3.
*Proof.* l = 3 is the Riesz inequality (∫∫f(x)g(x−y)h(y) ≤ ∫∫f^*(x)g^*(x−y)h^*(y) for non-negative measurable functions whose superlevel sets have finite measure; Lieb–Loss, Analysis, Thm 3.7).
If l ≥ 4, let F = 1_{E_3}*⋯*1_{E_l} and φ = 1_{E_1^*}*1_{E_2^*}, a symmetric decreasing function. Riesz gives I(E_1,…,E_l) ≤ ∫φF^* = ∫_0^∞∫_{{φ>λ}}F^* dx dλ. For the ball B_λ = {φ>λ}, ∫_{B_λ}F^* = sup{∫_E F : |E| = |B_λ|} and
∫_E F = I(−E,E_3,…,E_l) ≤ I(B_λ,E_3^*,…,E_l^*) by induction. Integrating in λ gives ∫φF^* ≤ ∫φ·(1_{E_3^*}*⋯*1_{E_l^*}) = I(E_1^*,…,E_l^*). ∎

**Proposition B.** Let l ≥ 3, k_i > 0, Σk_i = n, p_i = n/(n−k_i), h_i ≥ 0 measurable, even, in L^{p_i}(σ). Put D_i = {x ≠ 0 : |x|^{n−k_i} ≤ h_i(x/|x|)}. Then

  (B1) Λ_**k**(h_1,…,h_l) = |S^{n−1}|^{−1} Π_{i=1}^l(n−k_i) ∫_{(0,∞)^{l−1}} Π_{i<l}s_i^{k_i−n−1} I(s_1D_1,…,s_{l−1}D_{l−1},D_l) ds,

  (B2) Λ_**k**(h_1,…,h_l) ≤ Λ_**k**(1,…,1)·Π‖h_i‖_{p_i}.

*Proof.* 1_{sD_i}(x) = 1 iff s ≥ H_i(x)^{−1/(n−k_i)}, so H_i = (n−k_i)∫_0^∞ s^{k_i−n−1}1_{sD_i}ds; and for G ≥ 0 homogeneous of degree −k_l, ∫_{D_l}G dx = |S^{n−1}|(n−k_l)^{−1}∫h_lG dσ. With Tonelli and D_l = −D_l this is (B1). Next |D_i| = κ_n∫h_i^{p_i}dσ, so
D_i^* is (up to the origin) the set belonging to the constant function ‖h_i‖_{p_i}. Apply Lemma 3 under the integral in (B1), then (B1) for constants. ∎

## 4. Proof of C2 and C1

**Inequality.** Let k_i, K_i, L_i be as in C2, h_i = ρ_{K_i}^{n−k_i}, g_i = ρ_{L_i}^{k_i}/c_{n,k_i}. By Lemma 2 the hypothesis of (A3) holds, so by (A3) and (B2)

∫Πρ_{L_i}^{k_i}dσ = Πc_{n,k_i}·Λ_**k**(h_1,…,h_l)/Λ_**k**(1,…,1) ≤ Πc_{n,k_i}‖ρ_{K_i}^{n−k_i}‖_{n/(n−k_i)}.  (4.1)

The radius R_i of B_{K_i} satisfies R_i^n = ∫ρ_{K_i}^n dσ, so ‖ρ_{K_i}^{n−k_i}‖_{n/(n−k_i)} = R_i^{n−k_i}, and T_{k_i} fixes constants; hence the right side of (4.1) is ∫Πρ_{I_{k_i}B_{K_i}}^{k_i}dσ. This is the inequality of C2.
For C1 take l = n/k ≥ 3, k_i = k, K_i = K: ∫ρ_{I_kK}^n dσ = |I_kK|/κ_n and the right side is |I_kB_K|/κ_n. ∎

**Equality, sufficiency.** If K_i = r_iAB (one A ∈ GL_n), then I(s_1K_1,…) = |det A|^{l−1}I(s_1r_1B,…) and |K_i| = |det A||r_iB|; so there is equality in Lemma 3 for all s in (B1), hence in (4.1).

**Equality, necessity.** Assume equality in (4.1). In (B1) D_i = K_i up to the origin. The integrands for (K_i) and (B_{K_i}) are ordered pointwise and have the same finite integral, so they agree for a.e. s, and by continuity for all s
(for star bodies ‖1_{sE}−1_{s'E}‖_{L¹} = |s^n−s'^n||E|, and I is continuous for L¹-convergence of uniformly bounded indicator functions). By common scaling,

  I(s_1K_1,…,s_lK_l) = I(s_1B_{K_1},…,s_lB_{K_l}) for all s_1,…,s_l > 0.  (4.2)

Replacing the K_i by dilates we may assume |K_i| = κ_n, B_{K_i} = B := B_2^n.

*Step 1 (three bodies).* If l ≥ 4 divide (4.2) by Π_{i≥4}|s_iB| and let s_i → 0 for i ≥ 4. As 1_{s_1K_1}*1_{s_2K_2}*1_{s_3K_3} is continuous,

  I(s_1K_1,s_2K_2,s_3K_3) = I(s_1B,s_2B,s_3B) for all s_1,s_2,s_3>0,  (4.3)

and the same for any three of the indices.

*Step 2 (the bodies coincide and are convex).* Let 0<λ<1, s_1 = 1−λ, s_2 = λ, s_3 = 1 in (4.3). The right side is |(1−λ)B||λB|, because (1−λ)B+λB = B. So for almost all (x_1,x_2) ∈ (1−λ)K_1×λK_2 we have x_1+x_2 ∈ −K_3 = K_3; K_3 is closed and
a star body with continuous positive radial function is the closure of its interior, so (1−λ)K_1+λK_2 ⊂ K_3 for every λ ∈ (0,1). With x_2 = 0, λ → 0 this gives K_1 ⊂ K_3, and similarly K_2 ⊂ K_3. The volumes are equal and the radial functions are continuous, so
K_1 = K_2 = K_3 =: K, and then (1−λ)K+λK ⊂ K says that K is convex. Using all triples, K_1 = … = K_l = K.

*Step 3 (K is an ellipsoid).* Let u ∈ S^{n−1} and let P be the interior of the projection of K to u^⊥. For y ∈ P the chord K∩(y+Ru) is {y+τu : |τ−m(y)| ≤ ℓ(y)}, where m±ℓ is concave/convex, so m, ℓ are continuous on P, ℓ>0; m is odd, ℓ is even. For three intervals with centres c_i and
half-lengths ℓ_i>0 one has |{τ_1+τ_2+τ_3=0, |τ_i−c_i| ≤ ℓ_i}| = g(c_1+c_2+c_3), g = 1_{[−ℓ_1,ℓ_1]}*1_{[−ℓ_2,ℓ_2]}*1_{[−ℓ_3,ℓ_3]}. The function g is even, and for c>0 g'(c) = q(c+ℓ_3)−q(c−ℓ_3) with the even trapezoid q = 1_{[−ℓ_1,ℓ_1]}*1_{[−ℓ_2,ℓ_2]}, which is constant on
|τ| ≤ |ℓ_1−ℓ_2| and strictly decreasing on |ℓ_1−ℓ_2| ≤ |τ| ≤ ℓ_1+ℓ_2. Hence g(c) ≤ g(0), and

  g(c) < g(0) for all c ≠ 0 if ℓ_1,ℓ_2,ℓ_3 satisfy the strict triangle inequalities.  (4.4)

Let S_u be Steiner symmetrization (it replaces m by 0). Integrating over the fibres (y_1+y_2+y_3 = 0, y_i ∈ s_iP) we get I(s_1K,s_2K,s_3K) ≤ I(s_1S_uK,s_2S_uK,s_3S_uK) ≤ I(s_1B,s_2B,s_3B), the last by Lemma 3. By (4.3) there is equality, so by (4.4) and continuity

  s_1m(y_1/s_1)+s_2m(y_2/s_2)+s_3m(y_3/s_3) = 0  (4.5)

whenever y_1+y_2+y_3 = 0, y_i ∈ s_iP and the numbers s_iℓ(y_i/s_i) satisfy the strict triangle inequalities (an open condition; a.e. equality on an open set gives equality everywhere on it).
(a) s_i = 1, y_i near 0: the three half-lengths are close to ℓ(0)>0. So m(y_1)+m(y_2) = m(y_1+y_2) for |y_1|,|y_2|<δ; m is continuous, so m(y) = v·y for |y|<δ with some v ∈ u^⊥.
(b) Let y ∈ P be arbitrary, y_1 = y, y_2 = 0, y_3 = −y, s_1 = 1, s_3 = t large, s_2 = tℓ(y/t)/ℓ(0). The second and third half-lengths are both equal to tℓ(y/t) → ∞, the first is ℓ(y)>0, so the strict triangle inequalities hold for large t. By (4.5) and m(0) = 0, m(y) = t m(y/t) = v·y.
So for every direction u the linear involution Σ_u(y+τu) = y+(2v·y−τ)u maps K onto K; it maps u to −u and fixes the hyperplane {y+(v·y)u} pointwise. The ellipsoid 𝓔 ⊃ K of minimal volume is unique, hence centred and invariant under all Σ_u (|det Σ_u| = 1). Take A ∈ GL_n with A𝓔 = B.
Then AΣ_uA^{−1} is an orthogonal involution fixing a hyperplane pointwise and sending Au to −Au, i.e. the orthogonal reflection in (Au)^⊥. All directions occur as Au/|Au|, so AK is invariant under all orthogonal reflections, AK is a centred ball and K is a centred ellipsoid. ∎

This proves C2 and C1 with the equality cases. (With Burchard's theorem, Ann. of Math. 143 (1996), quoted as Theorem 4 in arXiv:2212.12194, Steps 2 and 3 can be replaced by one citation. The proof above does not need it.)

*Remarks.* (i) The proof works for real k_i>0. If l = n/k is an even integer, no sign condition on T_kh is needed: ‖T_kh‖_{n/k} ≤ ‖h‖_{n/(n−k)} for all even h (see (6.1)). (ii) Positivity of ρ_L^k enters only through ∫ρ_L^n = ∫(ρ_L^k)^{n/k} for odd n/k.
(iii) For l = 2 the left side of C2 is constant (Parseval), in accordance with l ≥ 3.

## 5. C3 and C4

**C3.** Let n/2<k<n, k' = n−k, k' | n, L = I_kK. The definition is symmetric: vol_{k'}(K∩H') = vol_{n−k'}(L∩H'^⊥) for all H' ∈ G(n,k'), i.e. K = I_{k'}L. As 1 ≤ k' < n/2, C1 gives |K| ≤ |I_{k'}B_L|, that is B_K ⊂ I_{k'}B_L. On centred balls I_k and I_{k'} are inverse to each other and
increasing in the radius, so I_kB_K ⊂ B_L and |I_kB_K| ≤ |L|. Equality holds iff there is equality in C1 for L, i.e. iff L is a centred ellipsoid, i.e. (1.3) iff K = I_{k'}L is one. ∎

**C4.** Let a = n−jk ≥ 1. By (1.3) there is a dilate E' of E° with I_aE' = E, and |I_aB_{E'}| = |I_aE'| = |E| because |I_aAB| depends only on |det A|; so I_aB_{E'} = B_E. Apply C2 with l = j+1 ≥ 3, k_1 = … = k_j = k, k_{j+1} = a, K_1 = … = K_j = K, K_{j+1} = E'. Equality holds iff K and E' are dilates
of one centred ellipsoid, i.e. iff K is a dilate of E°. ∎
(The condition k<n/2 is only used through jk<n, j ≥ 2. If k | n, C4 without the equality case follows from C1 and Hölder's inequality; it is new information only for k ∤ n.)

## 6. C5

Let N_k = sup{‖T_kh‖_{n/k} : h ∈ L^∞_e, ‖h‖_{n/(n−k)} = 1}. By Lemma 2, ‖ρ_{I_kK}^k‖_{n/k} ≤ c_{n,k}N_k‖ρ_K^{n−k}‖_{n/(n−k)}, and c_{n,k}‖ρ_K^{n−k}‖_{n/(n−k)} is the constant function ρ_{I_kB_K}^k. As |L| = κ_n‖ρ_L^k‖_{n/k}^{n/k},

  (|I_kK|/|I_kB_K|)^{1/n} ≤ N_k^{1/k}.  (6.0)

**First bound: N_k ≤ exp((k+2)k²/n²) for 1 ≤ k ≤ n/2; so (6.0) ≤ exp((k²+2k)/n²) ≤ exp(3k²/n²).**

*Step 1 (the lines Re z = n/(2p)).* Let p ≥ 1 be an integer, κ = n/(2p), z = κ+iτ. Claim: for h ∈ L^∞_e (complex valued)

  ‖T_zh‖_{n/κ} ≤ β_κ(τ)‖h‖_{n/(n−κ)}, β_κ(τ) = Γ(κ/2)/|Γ((κ+iτ)/2)|.  (6.1)

For p = 1, |t_j(n/2+iτ)| = 1, so T_z is an isometry of L²_e, and β ≥ 1. Let p ≥ 2 and h ∈ C_e^∞. Since conj(M_zh) = M_{z̄}h̄, (A) with l = 2p, z_1 = … = z_p = z, z_{p+1} = … = z_{2p} = z̄ (sum 2pκ = n), (A2), (B2) and (A1) give
∫|M_zh|^{2p}dσ = (2π)^nΛ(h,…,h,h̄,…,h̄) ≤ (2π)^nΛ_{(κ,…,κ)}(|h|,…,|h|) ≤ m_0(κ)^{2p}‖h‖_{n/(n−κ)}^{2p}. So (6.1) holds with m_0(κ)/|m_0(z)| = Γ(κ/2)|Γ((n−κ−iτ)/2)|/(|Γ((κ+iτ)/2)|Γ((n−κ)/2)) ≤ β_κ(τ). For h ∈ L^∞_e use P_sh → h in L² (and n/(n−κ) ≤ 2), T_zP_sh → T_zh in L² and Fatou.
From |Γ(a)/Γ(a+ib)|² = Π_{m≥0}(1+b²/(a+m)²) and Σ_{m≥0}(a+m)^{−2} ≤ a^{−2}+a^{−1} we get, with a = κ/2, b = τ/2,

  log β_κ(τ) ≤ τ²(1/(2κ²)+1/(4κ)).  (6.2)

*Step 2 (interpolation).* Let p = ⌊n/(2k)⌋ ≥ 1, κ_0 = n/(2p+2) < k ≤ κ_1 = n/(2p) ≤ n/2, w = κ_1−κ_0 = κ_0/p, k = κ_0+ϑw. Let f, g ∈ L^∞_e with ‖f‖_{n/(n−k)} = ‖g‖_{n/(n−k)} = 1. For 0 ≤ Re ζ ≤ 1 put z(ζ) = κ_0+wζ, f_ζ = (f/|f|)|f|^{(n−z(ζ))/(n−k)} (0 where f = 0), g_ζ similarly, and
Φ(ζ) = ∫(T_{z(ζ)}f_ζ)g_ζ dσ = Σ_j t_j(z(ζ))∫(π_jf_ζ)g_ζ dσ. The f_ζ, g_ζ are uniformly bounded and depend continuously (in L²) on ζ in the closed strip and holomorphically inside; |t_j(z)| ≤ 1 for 0<Re z ≤ n/2; so the series converges uniformly on compact sets (Cauchy–Schwarz for the tails), and Φ is bounded and
continuous on the closed strip and holomorphic inside. On Re ζ = i ∈ {0,1}, ζ = i+iy (first i = 0 or 1), ‖f_ζ‖_{n/(n−κ_i)} = ‖g_ζ‖_{n/(n−κ_i)} = 1, so by Hölder, (6.1) and (6.2), |Φ| ≤ exp(Ay²) with A = w²(1/(2κ_0²)+1/(4κ_0)) = (2+κ_0)/(4p²) (recall κ_1>κ_0). The function Φ(ζ)e^{A(ζ²−ζ)} is bounded in the strip and has
modulus ≤ 1 on its boundary, since Re(ζ²−ζ) = x²−x−y² for ζ = x+iy. By the three lines theorem |Φ(ϑ)| ≤ e^{Aϑ(1−ϑ)} ≤ e^{A/4}. As f_ϑ = f, g_ϑ = g, duality gives N_k ≤ exp((2+κ_0)/(16p²)). Finally κ_0<k and n/k < 2p+2 ≤ 4p, i.e. 1/p < 4k/n; so N_k ≤ exp((2+k)k²/n²). ∎

**Second bound: N_k ≤ n^{C} for all integers 1 ≤ k<n/2; so (6.0) ≤ exp(C log n/k).**

*Proof.* Imported: the sharp Hausdorff–Young inequality (Beckner, Ann. of Math. 102 (1975); Lieb–Loss Thm 5.7): for 1 ≤ p ≤ 2, 1/p+1/p' = 1, F ∈ L^p(R^n), ‖F^‖_{p'} ≤ (2π)^{n/p'}(p^{1/p}/p'^{1/p'})^{n/2}‖F‖_p. With y = 1/p' ∈ [0,1/2] the constant is
B(y) = (2π)^{ny}(y^y(1−y)^{−(1−y)})^{n/2}.
Let x = k/n ∈ [1/n,1/2), δ = 1/(2n), x_± = x±δ; then 1/(2n) ≤ x_− and x_+ ≤ 1/2 because k ≤ (n−1)/2. Let h ∈ L^∞_e, ‖h‖_{n/(n−k)} = 1, H = h^{[k]}, g = M_kh. With q' = 1/(1−x) = n/(n−k), |{|H|>s}| = κ_ns^{−q'}. Split H = H^++H^− at the level |H| = a>0 (H^+ = H1_{|H|>a}). With p_∓ = 1/(1−x_∓), p_−<q'<p_+ ≤ 2,

‖H^+‖_{p_−}^{p_−} = κ_n a^{p_−−q'}q'/(q'−p_−), ‖H^−‖_{p_+}^{p_+} = κ_n a^{p_+−q'}q'/(p_+−q'), and q'/|q'−p_∓| = (1−x_∓)/δ ≤ 2n.

As a^{(p_∓−q')/p_∓} = b^{∓1} with b = a^{δ/(1−x)} ∈ (0,∞) arbitrary, Hausdorff–Young gives ‖(H^+)^‖_{1/x_−} ≤ 2n e^{N(x_−)}/b, ‖(H^−)^‖_{1/x_+} ≤ 2n e^{N(x_+)}b, where N(y) = log B(y)+(1−y)log κ_n. By (1.1) (and approximation of h in L²) H^ = g(ξ/|ξ|)|ξ|^{−k}, so
|{|H^|>2λ}| = κ_n(2λ)^{−1/x}‖g‖_{n/k}^{n/k}. This set is contained in {|(H^+)^|>λ}∪{|(H^−)^|>λ}; by Chebyshev

κ_n(2λ)^{−1/x}‖g‖_{n/k}^{n/k} ≤ (2ne^{N(x_−)}/(bλ))^{1/x_−}+(2ne^{N(x_+)}b/λ)^{1/x_+}.

Choose b so that both terms on the right equal 1: this needs bλ = 2ne^{N(x_−)} and λ/b = 2ne^{N(x_+)}, i.e. λ = 2n exp((N(x_−)+N(x_+))/2). Hence ‖g‖_{n/k} ≤ (2/κ_n)^x·4n·exp((N(x_−)+N(x_+))/2). Now N''(y) = (n/2)(1/y−1/(1−y)) ∈ [0,n²] for 1/(2n) ≤ y ≤ 1/2, so (N(x_−)+N(x_+))/2 ≤ N(x)+δ²n²/2 = N(x)+1/8, and

  N_k = sup‖g‖_{n/k}/m_0(k) ≤ 8n·B(k/n)κ_n^{1−2k/n}/m_0(k).

By Stirling, log Γ(x) = x log x−x+O(log n) for 1/2 ≤ x ≤ n, both log(B(k/n)κ_n^{1−2k/n}) and log m_0(k) are equal to
(n/2)log 2π+(n−2k)/2+(k/2)log k−((n−k)/2)log(n−k)+O(log n), with absolute constants. So N_k ≤ n^C. ∎ (The approximation: for h ∈ L^∞_e, P_sh → h in L²; H-extensions converge as tempered distributions, T_kP_sh → T_kh in L².)

**Last sentence of C5.** If k ≤ n^{2/3}(log n)^{1/3} the first bound is ≤ exp(3(log n/n)^{2/3}), otherwise the second is ≤ exp(C(log n/n)^{2/3}). So the rate is exp(C'(log n/n)^{2/3}) = 1+o(1), uniformly in k and K. ∎

## 7. C6 and C7

n = 2N, x = (y,z) ∈ R^N×R^N, 0<k<N (real k is allowed in this section), q = n/k = 2N/k, q' = 2N/(2N−k). For h ∈ C_e(S^{2N−1}) let H = h^{[k]} (degree −(2N−k)) and for ω, θ ∈ S^{N−1}, w, v ∈ R^N

  χ_ω(w) = H(w,ω), and for a second function ψ, Ψ = ψ^{[k]}, ψ_θ(v) = Ψ(θ,v).

Both are bounded by C(1+|w|)^{−(2N−k)}, so they are in L¹(R^N); ^ is now the Fourier transform on R^N; σ is the probability measure on S^{N−1} or S^{2N−1}.

**Lemma 4.** For h, ψ ∈ C_e^∞(S^{2N−1}), with C_N = |S^{N−1}|²/|S^{2N−1}|,

  (E) ∫_{S^{2N−1}}(M_kh)ψ dσ = C_N∫∫_{S^{N−1}×S^{N−1}}∫_0^∞ r^{k−1}χ_ω^(rθ)ψ_θ^(rω) dr dσ(θ)dσ(ω),

  (F) ∫_{S^{N−1}}‖χ_ω‖_{L^{q'}(R^N)}^{q'}dσ(ω) = (|S^{2N−1}|/|S^{N−1}|)‖h‖_{q'}^{q'}, and the same for ψ_θ, ψ.

*Proof.* (F): Let u ∈ C_c^∞((0,∞)), u ≥ 0, u ≢ 0, c_u = ∫u(r)dr/r. |H|^{q'} is homogeneous of degree −2N; compute ∫|H(y,z)|^{q'}u(|z|)dydz once in polar coordinates of R^{2N} (= c_u|S^{2N−1}|‖h‖_{q'}^{q'}) and once with z = tω, y = tw (= c_u|S^{N−1}|∫‖χ_ω‖^{q'}dσ(ω)).
(E): Write ξ = (η,ζ). By (1.1) H^(ξ)Ψ(ξ) is homogeneous of degree −2N, so ∫H^(ξ)Ψ(ξ)u(|η|)dξ = c_u|S^{2N−1}|∫(M_kh)ψ dσ. On the other hand, with 𝓕_1, 𝓕_2 the Fourier transforms in the first/second group of variables,

  ∫H^(ξ)e(ξ)dξ = ∫∫𝓕_1H(η,z)·𝓕_2e(η,z)dηdz, e(ξ) = Ψ(ξ)u(|η|).  (7.1)

For e ∈ C_c^∞ with support in {|η| ∈ supp u} this follows from ∫H^e = ∫He^ and Fubini for each z ≠ 0, because ‖H(·,z)‖_{L¹(R^N)} ≤ C|z|^{−(N−k)} is locally integrable in z and 𝓕_2e is a Schwartz function. For our e use e_R = e·v(ζ/R), v ∈ C_c^∞, v = 1 near 0, and dominated convergence: |H^e| ≤ C(1+|ζ|)^{−2N} on the support of u(|η|), and
|𝓕_2e_R(η,z)| ≤ C_M(1+|z|)^{−M} uniformly in R, as ζ-derivatives of e are O((1+|ζ|)^{−(2N−k)}). By homogeneity 𝓕_1H(sθ,tω) = t^{−(N−k)}χ_ω^(stθ), 𝓕_2Ψ(sθ,tω) = s^{−(N−k)}ψ_θ^(stω), so the right side of (7.1) is |S^{N−1}|²∫∫∫∫(st)^{k−1}χ_ω^(stθ)ψ_θ^(stω)u(s)dsdtdσdσ, and r = st gives c_u|S^{N−1}|² times the triple integral
in (E), which converges absolutely because χ_ω^, ψ_θ^ are bounded and rapidly decreasing uniformly in ω, θ. ∎

Put A(ω,θ) = ∫_0^∞r^{k−1}|χ_ω^(rθ)|²dr, A'(θ,ω) = ∫_0^∞r^{k−1}|ψ_θ^(rω)|²dr. By (E) and Cauchy–Schwarz in r

  |∫(M_kh)ψ dσ| ≤ C_N∫∫A(ω,θ)^{1/2}A'(θ,ω)^{1/2}dσ(θ)dσ(ω).  (7.2)

For h = ψ = 1, χ_ω = ψ_θ = (1+|w|²)^{−(2N−k)/2} are radial and the same for all ω, θ, and (7.2) is an equality with A = A' = const.

**From the bilinear form to the bodies.** Suppose for a class 𝓒 of even positive continuous functions on S^{2N−1}, invariant under P_s and under positive powers and such that h ∈ 𝓒 and T_kh = g positive and continuous imply g ∈ 𝓒, we know

  ∫(M_kh)ψ dσ ≤ m_0(k)‖h‖_{q'}‖ψ‖_{q'} for h, ψ ∈ 𝓒∩C^∞.  (7.3)

If L = I_kK, h = ρ_K^{n−k} ∈ 𝓒, g = T_kh = ρ_L^k/c_{n,k}, apply (7.3) to P_sh, P_s(g^{q−1}) and let s → 1: ∫g^q ≤ ‖h‖_{q'}‖g^{q−1}‖_{q'} = ‖h‖_{q'}(∫g^q)^{1/q'}, i.e. ‖g‖_{n/k} ≤ ‖h‖_{n/(n−k)}, which is |I_kK| ≤ |I_kB_K| (as in Section 4). (7.4)

**C7.** 𝓒 = all even positive continuous functions. For h ∈ C_e^∞ positive, χ_ω is positive, smooth and |∂^αχ_ω(w)| ≤ C_α(1+|w|)^{−(2N−k)−|α|} since ∂_w^αH is homogeneous of degree −(2N−k)−|α| and smooth off 0; the same for ψ_θ. So (M) gives ‖A(ω,·)‖_{L^{N/k}} ≤ D‖χ_ω‖_{q'}² and ‖A'(θ,·)‖_{L^{N/k}} ≤ D‖ψ_θ‖_{q'}², i.e.
F(ω,θ) = A(ω,θ)^{1/2} and F'(ω,θ) = A'(θ,ω)^{1/2} satisfy ‖F(ω,·)‖_{L^q_θ} ≤ D^{1/2}‖χ_ω‖_{q'}, ‖F'(·,θ)‖_{L^q_ω} ≤ D^{1/2}‖ψ_θ‖_{q'}. By Hölder in θ, Hölder in ω, and Minkowski's integral inequality (q ≥ q'),

∫∫FF' ≤ ∫‖F(ω,·)‖_{L^q_θ}‖F'(ω,·)‖_{L^{q'}_θ}dσ(ω) ≤ ‖F‖_{L^{q'}_ωL^q_θ}‖F'‖_{L^q_ωL^{q'}_θ} ≤ ‖F‖_{L^{q'}_ωL^q_θ}‖F'‖_{L^{q'}_θL^q_ω} ≤ D(∫‖χ_ω‖_{q'}^{q'}dσ)^{1/q'}(∫‖ψ_θ‖_{q'}^{q'}dσ)^{1/q'},

which by (F) is const·‖h‖_{q'}‖ψ‖_{q'}. For h = ψ = 1 all steps, including (M) (by the definition of D), are equalities; so with (7.2) the constant is m_0(k), and (7.3) holds for all positive smooth even h, ψ. By (7.4) the conjecture holds for (2N,k). ∎

*Remark (consistency).* (M) is not vacuous. Let F_χ be the autocorrelation of χ and u(ξ) = ∫_0^∞t^{N−k−1}F_χ(tξ)dt; by Lemma 1 on R^N, ∫_0^∞r^{k−1}|χ^(rθ)|²dr = (M_ku)(θ). If k<N/2 and the conjecture is known for (N,k), or k = N/2 (Parseval), then ‖M_ku‖_{N/k} ≤ m_0‖u‖_{N/(N−k)}, and ‖u‖_{N/(N−k)} ≤ C‖χ‖²_{2N/(2N−k)}
with equality for (1+|w|²)^{−(2N−k)/2} is the affine HLS inequality (arXiv:2212.12194, Theorem 1 with α = N−k). So "conjecture for (N,k)" ⇒ (M) for (N,k) ⇒ "conjecture for (2N,k)".

**C6, inequality.** 𝓒 = even positive continuous G-invariant functions; P_s and T_k commute with O(2N) ⊃ G, so 𝓒 has the required properties, and I_kK is G-invariant by uniqueness. Let h, ψ ∈ 𝓒∩C^∞. By Cauchy–Schwarz on S^{N−1}×S^{N−1} the right side of (7.2) is at most C_N(∫∫A)^{1/2}(∫∫A')^{1/2}, and with polar coordinates in R^N

  ∫A(ω,θ)dσ(θ) = |S^{N−1}|^{−1}∫_{R^N}|ξ|^{−(N−k)}|χ_ω^(ξ)|²dξ = c∫∫χ_ω(x)χ_ω(x')|x−x'|^{−k}dxdx' ≤ C‖χ_ω‖_{q'}²  (7.5)

by Lieb's sharp HLS inequality on R^N (0<λ = k<N, exponent 2N/(2N−λ) = q'; equality for non-negative χ ≢ 0 iff χ(w) = a(b²+|w−c|²)^{−(2N−k)/2}, a, b>0, c ∈ R^N; Lieb, Ann. of Math. 118 (1983), Thm 3.1; statement checked in arXiv:2212.12194, (1)–(2) with α = N−k); C is the sharp constant. If (g_1,g_2) ∈ G then χ_{g_2ω}(g_1w) = χ_ω(w); the second projection of G is
transitive, so ‖χ_ω‖_{q'} does not depend on ω and by (F) equals const·‖h‖_{q'}. In the same way ∫A'(θ,ω)dσ(ω) ≤ C‖ψ_θ‖_{q'}², and ‖ψ_θ‖_{q'} = const·‖ψ‖_{q'} because the first projection is transitive. So |∫(M_kh)ψ dσ| ≤ const·‖h‖_{q'}‖ψ‖_{q'}; for h = ψ = 1 all steps are equalities, so the constant is m_0(k). This is (7.3), and (7.4) finishes the proof.

**C6, equality.** "If": by (1.3) and Section 4 (|I_kE| = |I_kB_E| for centred ellipsoids). "Only if": let K be G-invariant, L = I_kK, |L| = |I_kB_K|, h = ρ_K^{n−k}, g = T_kh, ψ = g^{q−1}; all are positive, continuous and G-invariant.
(1) Let 𝒬(h) = ∫∫∫r^{k−1}|χ_ω^(rθ)|²drdσdσ = c∫∫∫χ_ω(x)χ_ω(x')|x−x'|^{−k}, a positive quadratic form with 𝒬(h) ≤ C‖h‖_∞² (from |χ_ω(w)| ≤ ‖h‖_∞(1+|w|²)^{−(2N−k)/2}), and 𝒬'(ψ) the same form with the two factors exchanged. The right side of (E) is bounded by C_N𝒬(h)^{1/2}𝒬'(ψ)^{1/2}. So, replacing h, ψ by P_sh, P_sψ and letting s → 1
(T_kP_sh = P_sg → g uniformly), (E) holds for our h, ψ, where χ_ω^(rθ), ψ_θ^(rω) are elements of L²(r^{k−1}drdσdσ), and
m_0(k)∫gψ dσ ≤ C_N𝒬(h)^{1/2}𝒬'(ψ)^{1/2} ≤ m_0(k)‖h‖_{q'}‖ψ‖_{q'}. By the assumption the first and the last terms are equal.
(2) So (7.5) is an equality for a.e. ω, hence for all ω by continuity, and similarly for all ψ_θ. As H = ‖·‖_K^{−(2N−k)},

  ‖(w,ω)‖_K² = α(ω)(b(ω)²+|w−c(ω)|²) for all w ∈ R^N, ω ∈ S^{N−1},

with α, b²+|c|², c continuous in ω (coefficients of a polynomial in w that is continuous in ω). Dividing by |w|² and letting w = Rθ, R → ∞: α(ω) = ‖(θ,0)‖_K² for all ω, θ, so α is constant. At w = 0: α(ω)(b²+|c|²) = ‖(0,ω)‖_K² =: γ is constant by G-invariance (transitivity of the second projection). Similarly ψ_θ(v) = a'(b'(θ)²+|v−c'(θ)|²)^{−(2N−k)/2} with c' continuous.
(3) There is equality in Cauchy–Schwarz in L²(r^{k−1}drdσdσ): conj(χ_ω^(rθ)) = τψ_θ^(rω) a.e. with a constant τ>0. The Fourier transform of (b²+|w|²)^{−(2N−k)/2} is a positive function (it is a mixture of Gaussians). So χ_ω^(rθ) = e^{−irθ·c(ω)}·(positive), ψ_θ^(rω) = e^{−irω·c'(θ)}·(positive), and comparing phases e^{ir(θ·c(ω)+ω·c'(θ))} = 1 for a.e. (r,θ,ω), i.e.
θ·c(ω) = −ω·c'(θ) for all θ, ω ∈ S^{N−1}. With θ = e_1,…,e_N this shows that c(ω) = Mω with a matrix M. Hence for z ≠ 0

  ‖(y,z)‖_K² = |z|²‖(y/|z|,z/|z|)‖_K² = α|y|²−2α y·Mz+γ|z|²,

and by continuity for z = 0. This is a quadratic form, positive off the origin: K is a centred ellipsoid. ∎

The two examples: for {‖(y,z)‖_K depends only on |y|,|z|,y·z} take G = {(g,g) : g ∈ O(N)}; for K ⊂ H² invariant under right multiplication by unit quaternions G = {(R_a,R_a) : |a| = 1}, and unit quaternions act transitively on S³ by right multiplication. Here n = 8, k = 3 < N = 4 and 3 ∤ 8, so this is outside C1.

## 8. C8 (literature)

Read (in /tmp only): arXiv:1105.2629, 2208.03882, 2211.16263, 2212.12194, 2304.00794, 2409.01057; abstracts of the works found by the search phrases "k-intersection body/bodies" and "Busemann intersection inequality" in the preprint server (up to Dec 21, 2026), and the titles of all works listed as citing the 2011 paper of Koldobsky–Paouris–Zymonopoulou (32 titles),
Yaskin's 2024 paper (4) and the 2023 survey (2).

* **k = 1.** I_1K = ½IK and C1 is Busemann's inequality (Busemann 1953 for convex bodies, Petty for star bodies; equality iff K is a centred ellipsoid): confirmed.
* **arXiv:2211.16263, Theorem 2.3** (now in J. Eur. Math. Soc.): f ∈ P_n (bounded density), p ∈ [−1,0), C an origin-symmetric convex body, dim C ≥ 1; "if p>−1 and n/|p| ∈ N then |Z^◇_{p,C}(f)| ≤ |Z^◇_{p,C}(f^*)|", and for p ≥ −1 an empirical version with bodies C_i of dimension ≥ n+1; Corollary 2.5 is the functional Busemann inequality. With C = [−1,1], f = 1_K/|K| the radial
  function is (∫_K|x·u|^{p}dx)^{1/|p|} up to a constant, which is (‖·‖_K^{−n+q})^(u)^{1/q}, q = |p| (Koldobsky's formula, (8) in arXiv:2208.03882). So this is the inequality of C1 for the parameter q = n/l ∈ (0,1]. It does NOT contain any k ≥ 2: the range is |p| ≤ 1, and for k ≥ 2 the kernel |x·u|^{−k} is not locally integrable. No equality cases are stated in Theorem 2.3.
  The arithmetic condition is the same (n/q an integer), and Section 2–4 above gives a different proof of the case C = [−1,1], f = 1_K, for all q = n/l, l ≥ 3.
* **arXiv:2304.00794** (complex L_p-intersection bodies): Corollary E and Theorem 1.4 need 0<p<1 or −1 ≤ p<0 with n/|p| ∈ N. The complex intersection body is the limit p → −2, which is not covered. So no k ≥ 2 there either.
* **CORRECTION.** arXiv:2409.01057 (Saroglou–Wannerer, Math. Ann. 2025), Theorem 1.3: for F = R, C, H, p = dim_R F, 1 ≤ m ≤ n−1, |K_1|⋯|K_m| ≥ (κ_{np}^m/κ_{mp}^n)∫_{Gr_m(n,F)}Π|K_i∩E|^{n/m}dE, for m ≥ 2 with equality iff the K_i are homothetic F-ellipsoids centred at the origin; convexity can be replaced by compactness (their Remark 1.2). With m = n−1 this is the
  sharp volume bound for complex and quaternionic intersection bodies (said explicitly in their §1.1; the complex case goes back to Grinberg 1991, where they found a gap). If K ⊂ C^N = R^{2N} is a star body invariant under multiplication by unit complex numbers, then T_2ρ_K^{2N−2} is invariant too, so by Lemma 2 its value at u is the mean of ρ_K^{2N−2} over the complex hyperplane u^⊥; it is positive, so
  I_2K always exists and is the complex intersection body. Hence **C1 for k = 2, n even, and K invariant under unit complex numbers, and in the same way C1 for k = 4, 4 | n, and K ⊂ H^{n/4} invariant under unit quaternions, are in print (with the equality cases)**. The sentence "for k ≥ 2 the inequality C1 is not in print" has to be restricted to "in the stated generality (without symmetry assumptions)".
* Apart from this I found no source for C1 with k ≥ 2, for C2 with not all k_i = 1, or for C4 (k ∤ n), C5, C6 (k ∤ n). The printed global bounds are √(n/(2k)) (arXiv:2208.03882, Theorem 3 and the remark after it) and c·min{log n, k log k} for convex I_kK (arXiv:1105.2629); C5 improves both. For k | n, C4 without equality cases is C1 + Hölder, so for k = 1 it is implied by
  Busemann's inequality. This is a search result, not a proof of novelty.

## 9. Numerics (`code_blind_A/`; evidence only)

* `identity_test.py`: identity (A) for n = 2, l = 3 (quadrature): relative error 5e-10, 2e-10 for real z and 1e-9 for z = (2/3+0.3i, 2/3−0.5i, 2/3+0.2i); Monte Carlo for (n;k_i) = (3;1,1,1), (6;2,2,2), (6;1,2,3), (5;1,2,2): agreement within the statistical error (0.1–0.3 %).
* `zonal.py`, `run_zonal.py`: ratio (|I_kK|/|I_kB_K|)^{k/n} for bodies of revolution, (n,k) = (3,1),(4,1),(5,1),(5,2),(6,2),(7,2),(7,3),(8,2),(8,3),(9,2),(9,3),(9,4),(12,3),(12,4),(12,5),(20,7). For ellipsoids it is 1 up to 1e-14; for 400 random non-ellipsoidal bodies per case with I_kK existing it is always <1 (down to 0.92). Maximizing over all zonal densities
  converges to ellipsoids with ratio → 1 from below, also when k ∤ n.
* `several_bodies_and_symmetric.py`: C2 for (4;1,1,2), (5;1,2,2), (6;1,2,3), (7;2,2,3), (7;1,1,5), (9;2,3,4), (8;1,2,2,3); C4 for five triples (n,k,j), equality at K = E° up to 1e-15; C6 for bodies depending on |y|,|z|,y·z with (n,k) = (6,2),(8,3),(10,2),(10,3),(10,4),(12,5),(14,5), 3000 random bodies each. No violation.
* `constants_and_bilinear.py`: identity (E) with the constant C_N for N = 2, k = 0.5, 1, 1.7 on two unrelated quadratic forms, agreement to 10 digits; the exponent C in N_k ≤ n^C stays below 2.2 for all tested n ≤ 10^5; inequality (6.2).

## 10. What had to be corrected or made precise

1. C8: the special cases k = 2 (unit complex numbers) and k = 4 (unit quaternions) of C1 are in print (Saroglou–Wannerer 2025).
2. C4 for k | n is, up to the equality cases, a consequence of C1 and Hölder; its content is the case k ∤ n.
3. No other correction: the constants and hypotheses of C1–C7 are right as stated. In C5 the first exponent can be taken (k²+2k)/n².
4. Not claimed and not proved here: the conjecture for k ∤ n without symmetry, and (M) for N/2<k<N.
