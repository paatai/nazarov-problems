Curated by Paata Ivanisvili

# Blind reconstruction A (level 1), target `busemann-k-intersection`, problem N118

Date: Dec 21, 2026. Files of the repository that were read: `blind_statements_A.md`, `targets/ROLES.md`,
`problems/N118-*/problem.tex`. No forbidden file was opened or searched, and no forbidden content was seen. (Disclosure: after the
report was finished, one read-only status command printed the names, not the contents, of a few changed files in other folders of the
repository; for this target it showed only the files written here.) All proofs below were found from the statements only.

## 0. Verdicts

| Claim | Verdict | Route (section) |
|---|---|---|
| C1, inequality | **VALID**, complete proof | multilinear Fourier identity + Riesz rearrangement (2, 3, 4) |
| C1, equality | **VALID**, complete elementary proof | dilates + one-dimensional fibres + minimal ellipsoid (4) |
| C2, inequality and equality | **VALID**, complete proof | the same (2, 3, 4) |
| C3 | **VALID**, complete proof | K = I_{n−k}L and C1 (5) |
| C4 | **VALID**, complete proof | C2 with the last body an ellipsoid (5) |
| C5, first bound | **VALID**, complete proof with the printed constant 3; I get exp((k²+2k)/n²) | complex interpolation between the exponents n/(2p+2) and n/(2p) (6) |
| C5, second bound and last sentence | **VALID**, complete proof; rate exp(C(log n/n)^{2/3}) | sharp Hausdorff–Young + a two-level splitting (6) |
| C6, inequality and equality | **VALID**, complete proof | bilinear identity on R^N×R^N + Cauchy–Schwarz + sharp HLS (7) |
| C7 | **VALID**, complete proof of the implication ((M) itself is not claimed) | bilinear identity + Hölder + Minkowski (7) |
| C8 | **VALID WITH A CORRECTION** | for k = 2 and k = 4 special cases of C1 (bodies invariant under unit complex numbers / unit quaternions) ARE in print (8) |

Imported theorems, with the place where the hypotheses are checked: Riesz rearrangement inequality for three functions (Lemma 3);
Bochner–Hecke formula (Lemmas 1, 2); positivity and approximation property of the Poisson kernel of the ball (Section 1); three lines
theorem and the product formula for |Γ(a+ib)| (Section 6); sharp Hausdorff–Young inequality (only C5, second bound); Lieb's sharp HLS
inequality with its equality cases (only C6); uniqueness of the ellipsoid of minimal volume (only equality in C1, C2).
Burchard's theorem on equality in the Riesz inequality is NOT needed.

## 1. Conventions and the operators T_z

n ≥ 3. f̂(ξ) = ∫ f(x) e^{−ix·ξ} dx. σ is the invariant probability measure on S^{n−1}, |S^{n−1}| the area, κ_n = |B_2^n| = |S^{n−1}|/n.
‖·‖_p is the norm of L^p(S^{n−1},σ). The index e means "even". 𝓗_j are the spherical harmonics of degree j, π_j the projection onto 𝓗_j.
For a function h on the sphere and 0 < Re z < n put

  h^{[z]}(x) = h(x/|x|)·|x|^{−(n−z)}  (homogeneous of degree −(n−z), locally integrable if h is bounded).

For even j let

  m_j(z) = (−1)^{j/2} π^{n/2} 2^z Γ((j+z)/2)/Γ((j+n−z)/2),
  t_j(z) = m_j(z)/m_0(z) = (−1)^{j/2} Π_{i=0}^{j/2−1} (2i+z)/(2i+n−z).

For h ∈ C_e^∞(S^{n−1}) put M_z h = Σ_j m_j(z) π_j h and T_z h = Σ_j t_j(z) π_j h. As |m_j(z)| grows polynomially in j and ‖π_jh‖_∞ decays
faster than any power, these are in C_e^∞. T_z1 = 1. If 0 < Re z ≤ n/2 then |2i+z| ≤ |2i+n−z|, so |t_j(z)| ≤ 1 and T_z is a contraction of L²_e.

P_s u = Σ_j s^j π_j u (0<s<1) is the Poisson operator: it has a positive kernel, maps C(S^{n−1}) into C^∞, P_s u → u uniformly as s → 1 for
u ∈ C(S^{n−1}), P_s1 = 1, and it commutes with all rotations and with T_z.

**Lemma 1.** Let f be an even Schwartz function on R^n, 0 < Re z < n, F(θ) = ∫_0^∞ r^{n−z−1} f(rθ) dr, G(θ) = ∫_0^∞ t^{z−1} f̂(tθ) dt.
Then F, G ∈ C_e^∞(S^{n−1}) and G = M_z F.

*Proof.* Smoothness: θ-derivatives of f(rθ) are bounded by C_M(1+r)^{−M}. Let Y ∈ 𝓗_j, j even, also regarded as a homogeneous harmonic
polynomial, a = (n−z+j)/2, b = (z+j)/2. In polar coordinates |S^{n−1}| ∫ G Y dσ = ∫_{R^n} f̂(ξ) Y(ξ)|ξ|^{−(n−z)−j} dξ, and
Γ(a)2^a|ξ|^{−2a} = ∫_0^∞ s^{a−1}e^{−s|ξ|²/2} ds with 2a = n−z+j. By Bochner–Hecke the Fourier transform of Y e^{−s|·|²/2} is
(−i)^j (2π)^{n/2} s^{−n/2−j} Y(x) e^{−|x|²/(2s)}. Using ∫ f̂ g = ∫ f ĝ and Fubini (absolute convergence because ∫|f̂||ξ|^{−(n−Re z)} < ∞
and ∫|f||x|^{−Re z} < ∞),

  ∫ f̂ Y|ξ|^{−(n−z)−j} dξ = (−1)^{j/2}(2π)^{n/2}(Γ(a)2^a)^{−1} ∫ f(x)Y(x) ∫_0^∞ s^{a−1−n/2−j}e^{−|x|²/(2s)} ds dx
     = (−1)^{j/2}(2π)^{n/2} 2^{b−a} (Γ(b)/Γ(a)) ∫ f(x) Y(x)|x|^{−z−j} dx,

since n/2+j−a = b. As (2π)^{n/2}2^{b−a} = π^{n/2}2^z, the right side is m_j(z)|S^{n−1}|∫ F Y dσ. So π_jG = m_j(z)π_jF for all even j. ∎

*Dual form.* For h ∈ C_e^∞(S^{n−1}) the tempered distribution h^{[z]} has the Fourier transform (M_z h)(ξ/|ξ|)·|ξ|^{−z}. (1.1)
(Test with Schwartz f and use Lemma 1 and the symmetry of M_z.)

**Lemma 2.** Let 1 ≤ k ≤ n−1 be an integer and K, L origin-symmetric star bodies. Then L = I_kK if and only if
π_jρ_L^k = c_{n,k} t_j(k) π_jρ_K^{n−k} for all even j, c_{n,k} = κ_{n−k}/κ_k (in short: ρ_L^k = c_{n,k}T_kρ_K^{n−k}). So I_kK is unique if it exists.

*Proof.* vol_k(L∩H) = κ_k ∫_{S∩H} ρ_L^k and vol_{n−k}(K∩H^⊥) = κ_{n−k}∫_{S∩H^⊥} ρ_K^{n−k} (probability measures on the subspheres). So for
g, h ∈ C_e(S^{n−1}) we need: (i) ∫_{S∩H} g = ∫_{S∩H^⊥} h for all H ∈ G(n,k) ⟺ (ii) π_jg = t_j(k)π_jh for all even j.
For Y ∈ 𝓗_j, j even, apply ∫_H f̂ = (2π)^k∫_{H^⊥} f to f = Ye^{−|x|²/2}, f̂ = (2π)^{n/2}(−1)^{j/2}Y e^{−|ξ|²/2}. In polar coordinates of H and
H^⊥ this reads ∫_{S∩H^⊥}Y = C(−1)^{j/2}Γ((j+k)/2)/Γ((j+n−k)/2)·∫_{S∩H}Y with C independent of j; j = 0 gives C, and we get

  ∫_{S∩H^⊥}Y = t_j(k)∫_{S∩H}Y. (1.2)

(ii)⇒(i): by (1.2), (i) holds for P_sg, P_sh; let s → 1.
(i)⇒(ii): (i) is preserved by simultaneous rotations of g, h and by averages over rotations. π_j is such an average (over SO(n), against the
character of 𝓗_j; for n ≥ 3 the 𝓗_j are irreducible and pairwise inequivalent). So (i) holds for π_jg, π_jh, and by (1.2) all integrals of
Y = π_jg − t_j(k)π_jh over the subspheres S∩H, H ∈ G(n,k), vanish. Averaging over the H inside u^⊥ gives ∫_{S∩u^⊥}Y = 0 for all u, and (1.2) with
k = 1 gives t_j(1)Y(u) = 0 with t_j(1) ≠ 0. So Y = 0. ∎

**Linear maps.** For A ∈ GL_n(R): I_k(AK) = |det A|^{1/k} A^{−*} I_kK. (1.3)
Indeed, with V = A^*H: AK∩H^⊥ = A(K∩V^⊥), A^{−*}L∩H = A^{−*}(L∩V), and the volume distortions satisfy |det(A|V^⊥)| = |det A|·|det(A^{−*}|V)| (write A as a
block triangular matrix from V⊕V^⊥ to H⊕H^⊥). In particular I_k of a centred ellipsoid E exists and is a dilate of the polar ellipsoid E°.

## 2. The multilinear identity

**Theorem A.** Let l ≥ 3, z_1,…,z_l ∈ C, Re z_i > 0, Σz_i = n. For bounded measurable even h_1,…,h_l on S^{n−1} let H_i = h_i^{[z_i]} and

  Λ_z(h_1,…,h_l) = ∫_{S^{n−1}} h_l(ω) (H_1*⋯*H_{l−1})(ω) dσ(ω).

This integral (over S^{n−1}×(R^n)^{l−2}) converges absolutely, and for h_i ∈ C_e^∞(S^{n−1})

  (A) ∫_{S^{n−1}} Π_{i=1}^l M_{z_i}h_i dσ = (2π)^n Λ_z(h_1,…,h_l).

*Proof.* Choose φ ∈ C_c^∞((0,∞)), φ ≥ 0, φ ≢ 0, supported so close to 1 that ν_i = ∫_0^∞ r^{n−z_i−1}φ(r)dr ≠ 0 for all i. First let h_i ∈ C_e^∞ and
f_i(x) = h_i(x/|x|)φ(|x|) ∈ C_c^∞(R^n∖{0}). By Lemma 1, ∫_0^∞ t^{z_i−1} f̂_i(tθ) dt = ν_i (M_{z_i}h_i)(θ), absolutely convergent, uniformly in θ.
Multiply these l identities, integrate in θ, and substitute t_l = r, t_i = r s_i (i<l). As Σz_i = n, the power of r is r^{n−1}. Write
f_{(s)}(x) = s^{−n}f(x/s), whose Fourier transform is f̂(sξ). By Fubini and Fourier inversion at 0

  Πν_i · ∫ΠM_{z_i}h_i dσ = |S^{n−1}|^{−1} ∫_{(0,∞)^{l−1}} Π_{i<l}s_i^{z_i−1} ∫_{R^n} f̂_l(ξ)Π_{i<l}f̂_i(s_iξ) dξ ds
     = (2π)^n|S^{n−1}|^{−1} ∫_{(0,∞)^{l−1}} Π_{i<l}s_i^{z_i−1} (f_l * f_{1,(s_1)} * ⋯ * f_{l−1,(s_{l−1})})(0) ds. (2.1)

Take h_i ≡ 1 and Re z_i instead of z_i in (2.1): the last integrand is ≥ 0, so the last integral is finite when all f_i are replaced by φ(|x|).
Hence for all bounded measurable h_i the last expression in (2.1), written as an integral over s and over {x_1+…+x_l = 0}, converges
absolutely, and we may integrate in s first: ∫_0^∞ s^{z_i−1}f_{i,(s)}(x)ds = ν_i H_i(x) (substitute u = |x|/s). So the last expression in (2.1) is
(2π)^n|S^{n−1}|^{−1}Π_{i<l}ν_i ∫_{R^n} f_l(x)(H_1*⋯*H_{l−1})(x)dx. The convolution is homogeneous of degree Σ_{i<l}(z_i−n)+(l−2)n = −z_l, and
polar coordinates give (2π)^n Π_{i≤l}ν_i·Λ_z(h_1,…,h_l). ∎

Consequences, for real k_i > 0, Σk_i = n, **k** = (k_1,…,k_l):

(A1) Λ_**k** is a positive l-linear form and |Λ_**k**(h_1,…,h_l)| ≤ Λ_**k**(1,…,1)Π‖h_i‖_∞, so it is continuous for uniform convergence; and
(2π)^nΛ_**k**(1,…,1) = Πm_0(k_i) ∈ (0,∞).

(A2) |Λ_z(h_1,…,h_l)| ≤ Λ_{Re z}(|h_1|,…,|h_l|).

(A3) If h_i, g_i ∈ C_e(S^{n−1}) and π_jg_i = t_j(k_i)π_jh_i for all even j, then ∫Πg_i dσ = Λ_**k**(h_1,…,h_l)/Λ_**k**(1,…,1).
(Apply (A) to P_sh_i; T_{k_i}P_sh_i = P_sg_i; let s → 1 and use (A1).)

## 3. Rearrangement

For measurable sets of finite measure let I(E_1,…,E_l) = (1_{E_1}*⋯*1_{E_l})(0) = ∫_{x_1+…+x_l=0}Π1_{E_i}(x_i). E^* is the centred ball with |E^*| = |E|.

**Lemma 3.** I(E_1,…,E_l) ≤ I(E_1^*,…,E_l^*) for l ≥ 3.

*Proof.* l = 3 is the Riesz inequality ∫∫f(x)g(x−y)h(y) ≤ ∫∫f^*(x)g^*(x−y)h^*(y) for non-negative measurable functions whose superlevel sets have
finite measure (Lieb–Loss, Analysis, Theorem 3.7). Let l ≥ 4, F = 1_{E_3}*⋯*1_{E_l} and φ = 1_{E_1^*}*1_{E_2^*}, a symmetric decreasing function. Riesz
gives I(E_1,…,E_l) ≤ ∫φF^* = ∫_0^∞∫_{B_λ}F^* dx dλ with the balls B_λ = {φ>λ}. Now ∫_{B_λ}F^* = sup{∫_E F : |E| = |B_λ|}, and
∫_E F = I(−E,E_3,…,E_l) ≤ I(B_λ,E_3^*,…,E_l^*) by induction. Integrating in λ, ∫φF^* ≤ ∫φ·(1_{E_3^*}*⋯*1_{E_l^*}) = I(E_1^*,…,E_l^*). ∎

**Proposition B.** Let l ≥ 3, k_i > 0, Σk_i = n, p_i = n/(n−k_i), and let h_i ≥ 0 be measurable, even, in L^{p_i}(σ).
Put D_i = {x ≠ 0 : |x|^{n−k_i} ≤ h_i(x/|x|)}. Then

  (B1) Λ_**k**(h_1,…,h_l) = |S^{n−1}|^{−1} Π_{i=1}^l(n−k_i) ∫_{(0,∞)^{l−1}} Π_{i<l}s_i^{k_i−n−1} I(s_1D_1,…,s_{l−1}D_{l−1},D_l) ds,

  (B2) Λ_**k**(h_1,…,h_l) ≤ Λ_**k**(1,…,1)·Π‖h_i‖_{p_i}.

*Proof.* 1_{sD_i}(x) = 1 iff s ≥ H_i(x)^{−1/(n−k_i)}, so H_i = (n−k_i)∫_0^∞ s^{k_i−n−1}1_{sD_i}ds. For G ≥ 0 homogeneous of degree −k_l,
∫_{D_l}G dx = |S^{n−1}|(n−k_l)^{−1}∫h_lG dσ. With Tonelli and D_l = −D_l this gives (B1). Next, |D_i| = κ_n∫h_i^{p_i}dσ, so D_i^* is (up to the
origin) the set that belongs to the constant function ‖h_i‖_{p_i}. Apply Lemma 3 under the integral in (B1), and then (B1) for constants. ∎

## 4. Proof of C2 and C1

**Inequality.** Let k_i, K_i, L_i be as in C2, h_i = ρ_{K_i}^{n−k_i}, g_i = ρ_{L_i}^{k_i}/c_{n,k_i}. By Lemma 2 the hypothesis of (A3) holds, so by (A3) and (B2)

  ∫Πρ_{L_i}^{k_i}dσ = Πc_{n,k_i}·Λ_**k**(h_1,…,h_l)/Λ_**k**(1,…,1) ≤ Πc_{n,k_i}‖ρ_{K_i}^{n−k_i}‖_{n/(n−k_i)}. (4.1)

The radius R_i of B_{K_i} satisfies R_i^n = ∫ρ_{K_i}^n dσ, so ‖ρ_{K_i}^{n−k_i}‖_{n/(n−k_i)} = R_i^{n−k_i}. As T_{k_i} fixes constants, the right side of (4.1) is
∫Πρ_{I_{k_i}B_{K_i}}^{k_i}dσ. This is the inequality of C2. For C1 take l = n/k, which is an integer ≥ 3 because k | n and k < n/2, and k_i = k, K_i = K:
∫ρ_{I_kK}^n dσ = |I_kK|/κ_n, and the right side is |I_kB_K|/κ_n. ∎

**Equality, sufficiency.** If K_i = r_iAB_2^n with one A ∈ GL_n and r_i > 0, then I(s_1K_1,…,s_lK_l) = |det A|^{l−1}I(s_1r_1B_2^n,…,s_lr_lB_2^n) = I(s_1B_{K_1},…,s_lB_{K_l}). So in
(B1) the integrands for (K_i) and (B_{K_i}) coincide, and (4.1) is an equality.

**Equality, necessity.** Assume equality in (4.1). In (B1), D_i = K_i up to the origin. The integrands for (K_i) and for (B_{K_i}) are ordered
pointwise and have the same finite integral. So they agree for a.e. s, and by continuity for all s (‖1_{sE}−1_{s'E}‖_{L¹} = |s^n−s'^n||E| for star bodies, and I
is continuous for L¹-convergence of indicator functions). By common scaling,

  I(s_1K_1,…,s_lK_l) = I(s_1B_{K_1},…,s_lB_{K_l}) for all s_1,…,s_l > 0. (4.2)

Replacing the K_i by dilates we may assume |K_i| = κ_n, so that B_{K_i} = B := B_2^n for all i.

*Step 1 (three bodies).* If l ≥ 4, divide (4.2) by Π_{i≥4}|s_iB| and let s_i → 0 for i ≥ 4. As 1_{s_1K_1}*1_{s_2K_2}*1_{s_3K_3} is continuous,

  I(s_1K_1,s_2K_2,s_3K_3) = I(s_1B,s_2B,s_3B) for all s_1,s_2,s_3 > 0, (4.3)

and the same holds for any three of the indices.

*Step 2 (the bodies coincide and are convex).* Let 0<λ<1 and s_1 = 1−λ, s_2 = λ, s_3 = 1 in (4.3). The right side is |(1−λ)B|·|λB|, because (1−λ)B+λB = B. So
for almost all (x_1,x_2) ∈ (1−λ)K_1×λK_2 we have x_1+x_2 ∈ −K_3 = K_3. As K_3 is closed and a star body (positive continuous radial function) is the closure of
its interior, (1−λ)K_1+λK_2 ⊂ K_3 for every λ ∈ (0,1). Taking x_2 = 0 and λ → 0 we get K_1 ⊂ K_3; taking x_1 = 0 and λ → 1 we get K_2 ⊂ K_3. The volumes are equal and
the radial functions are continuous, so K_1 = K_2 = K_3 =: K. Then (1−λ)K+λK ⊂ K, i.e. K is convex. Using all triples, K_1 = … = K_l = K.

*Step 3 (K is an ellipsoid).* Let u ∈ S^{n−1} and let P be the interior of the projection of K to u^⊥. For y ∈ P the chord K∩(y+Ru) is
{y+τu : |τ−m(y)| ≤ ℓ(y)}, where m+ℓ is concave and m−ℓ is convex; so m, ℓ are continuous on P and ℓ > 0. As K = −K, m is odd and ℓ is even.
For three intervals with centres c_i and half-lengths ℓ_i > 0,

  |{τ_1+τ_2+τ_3 = 0, |τ_i−c_i| ≤ ℓ_i}| = G(c_1+c_2+c_3), G = 1_{[−ℓ_1,ℓ_1]}*1_{[−ℓ_2,ℓ_2]}*1_{[−ℓ_3,ℓ_3]}.

G is even, and G'(c) = q(c+ℓ_3)−q(c−ℓ_3) with the even trapezoid q = 1_{[−ℓ_1,ℓ_1]}*1_{[−ℓ_2,ℓ_2]}, which is constant for |τ| ≤ |ℓ_1−ℓ_2| and strictly decreasing in |τ| for
|ℓ_1−ℓ_2| ≤ |τ| ≤ ℓ_1+ℓ_2. So G' ≤ 0 on (0,∞), and G'(c) < 0 for small c > 0 if |ℓ_1−ℓ_2| < ℓ_3 < ℓ_1+ℓ_2. Hence G(c) ≤ G(0) always, and

  G(c) < G(0) for all c ≠ 0 if ℓ_1, ℓ_2, ℓ_3 satisfy the strict triangle inequalities. (4.4)

Let S_u be the Steiner symmetrization in direction u (it replaces m by 0). Integrating over the fibres (y_1+y_2+y_3 = 0, y_i ∈ s_iP) we get
I(s_1K,s_2K,s_3K) ≤ I(s_1S_uK,s_2S_uK,s_3S_uK) ≤ I(s_1B,s_2B,s_3B), the last step by Lemma 3. By (4.3) there is equality, so by (4.4) and continuity

  s_1m(y_1/s_1)+s_2m(y_2/s_2)+s_3m(y_3/s_3) = 0 (4.5)

whenever y_1+y_2+y_3 = 0, y_i ∈ s_iP and the half-lengths s_iℓ(y_i/s_i) satisfy the strict triangle inequalities (this is an open condition, and an a.e. equality
of continuous functions on an open set holds everywhere on it).

(a) Let s_1 = s_2 = s_3 = 1 and y_i near 0. The half-lengths are close to ℓ(0) > 0. So m(y_1)+m(y_2) = m(y_1+y_2) for |y_1|,|y_2| < δ, and as m is continuous,
m(y) = v·y for |y| < δ with some v ∈ u^⊥.

(b) Let y ∈ P be arbitrary; take y_1 = y, y_2 = 0, y_3 = −y, s_1 = 1, s_3 = t large, s_2 = tℓ(y/t)/ℓ(0). The second and the third half-lengths are both equal to tℓ(y/t) → ∞, and
the first is ℓ(y) > 0, so the strict triangle inequalities hold for large t. By (4.5) and m(0) = 0, m(y) = t·m(y/t) = v·y.

So for every direction u the linear involution Σ_u(y+τu) = y+(2v·y−τ)u maps K onto K; it maps u to −u and fixes the hyperplane {y+(v·y)u} pointwise. The
ellipsoid 𝓔 ⊃ K of minimal volume is unique, hence centred and invariant under all Σ_u (|det Σ_u| = 1). Take A ∈ GL_n with A𝓔 = B. Then AΣ_uA^{−1} preserves B, so it is an
orthogonal involution; it fixes a hyperplane pointwise and sends Au to −Au, so it is the orthogonal reflection in (Au)^⊥. All directions occur as Au/|Au|. So AK is invariant
under all orthogonal reflections, AK is a centred ball, and K is a centred ellipsoid. ∎

This proves C2 and C1 with the equality cases. (Burchard's theorem, Ann. of Math. 143 (1996), quoted as Theorem 4 in arXiv:2212.12194, could replace Steps 2 and 3.)

*Remarks.* (i) The proof works for real k_i > 0. (ii) Positivity of ρ_L^k enters only through ∫ρ_L^n = ∫(ρ_L^k)^{n/k} when n/k is odd; if n/k ≥ 4 is even, then
‖T_kh‖_{n/k} ≤ ‖h‖_{n/(n−k)} for all even h, see (6.1). (iii) For l = 2 the integral in C2 depends only on K_1, K_2 through ∫ρ_{K_1}^{n−k_1}ρ_{K_2}^{n−k_2} (Parseval), so
l ≥ 3 is needed for the equality statement.

## 5. C3 and C4

**C3.** Let n/2 < k < n, k' = n−k, k' | n, L = I_kK. The definition is symmetric: vol_{k'}(K∩H') = vol_{n−k'}(L∩H'^⊥) for all H' ∈ G(n,k'), i.e. K = I_{k'}L. As 1 ≤ k' < n/2, C1 gives
|K| ≤ |I_{k'}B_L|, that is B_K ⊂ I_{k'}B_L. On centred balls I_k and I_{k'} are inverse to each other and increasing, so I_kB_K ⊂ B_L and |I_kB_K| ≤ |L|. Equality holds iff there is
equality in C1 for L, i.e. iff L is a centred ellipsoid, i.e. by (1.3) iff K = I_{k'}L is one. ∎

**C4.** Let a = n−jk ≥ 1. By (1.3) there is a dilate E' of E° with I_aE' = E. By (1.3) |I_aAB_2^n| depends only on |det A|, so |I_aB_{E'}| = |I_aE'| = |E| and I_aB_{E'} = B_E.
Apply C2 with l = j+1 ≥ 3, k_1 = … = k_j = k, k_{j+1} = a, K_1 = … = K_j = K, K_{j+1} = E'. Equality holds iff K and E' are dilates of one centred ellipsoid, i.e. iff
K is a dilate of E°. ∎
(The condition k < n/2 is used only through jk < n, j ≥ 2. If k | n, the inequality C4 also follows from C1 and Hölder; it is new information for k ∤ n.)

## 6. C5

Let N_k = sup{‖T_kh‖_{n/k} : h ∈ L^∞_e, ‖h‖_{n/(n−k)} = 1}. By Lemma 2, ‖ρ_{I_kK}^k‖_{n/k} ≤ c_{n,k}N_k‖ρ_K^{n−k}‖_{n/(n−k)}, and c_{n,k}‖ρ_K^{n−k}‖_{n/(n−k)} is the constant
function ρ_{I_kB_K}^k. As |L| = κ_n‖ρ_L^k‖_{n/k}^{n/k},

  (|I_kK|/|I_kB_K|)^{1/n} ≤ N_k^{1/k}. (6.0)

### First bound: N_k ≤ exp((k+2)k²/n²) for 1 ≤ k ≤ n/2, so (6.0) is ≤ exp((k²+2k)/n²) ≤ exp(3k²/n²).

*Step 1 (the lines Re z = n/(2p)).* Let p ≥ 1 be an integer, κ = n/(2p), z = κ+iτ, τ real. Claim: for complex valued h ∈ L^∞_e

  ‖T_zh‖_{n/κ} ≤ β_κ(τ)‖h‖_{n/(n−κ)}, β_κ(τ) = Γ(κ/2)/|Γ((κ+iτ)/2)| ≥ 1. (6.1)

For p = 1, |t_j(n/2+iτ)| = 1 for all j, so T_z is an isometry of L²_e. Let p ≥ 2 and h ∈ C_e^∞. The complex conjugate of M_zh is M_{z̄}h̄. So (A) with l = 2p, z_1 = … = z_p = z,
z_{p+1} = … = z_{2p} = z̄ (the sum is 2pκ = n), then (A2), (B2) and (A1) give

  ∫|M_zh|^{2p}dσ = (2π)^nΛ_{(z,…,z̄)}(h,…,h,h̄,…,h̄) ≤ (2π)^nΛ_{(κ,…,κ)}(|h|,…,|h|) ≤ m_0(κ)^{2p}‖h‖_{n/(n−κ)}^{2p}.

This is (6.1) with the factor m_0(κ)/|m_0(z)| = β_κ(τ)·|Γ((n−κ−iτ)/2)|/Γ((n−κ)/2) ≤ β_κ(τ). For h ∈ L^∞_e use P_sh → h in L² (note n/(n−κ) ≤ 2), T_zP_sh → T_zh in L², and Fatou.
From |Γ(a)/Γ(a+ib)|² = Π_{m≥0}(1+b²/(a+m)²) and Σ_{m≥0}(a+m)^{−2} ≤ a^{−2}+a^{−1} we get, with a = κ/2, b = τ/2,

  log β_κ(τ) ≤ τ²(1/(2κ²)+1/(4κ)). (6.2)

*Step 2 (interpolation).* Let p = ⌊n/(2k)⌋ ≥ 1, κ_0 = n/(2p+2) < k ≤ κ_1 = n/(2p) ≤ n/2, w = κ_1−κ_0 = κ_0/p, k = κ_0+ϑw. Let f, g ∈ L^∞_e, ‖f‖_{n/(n−k)} = ‖g‖_{n/(n−k)} = 1. For
0 ≤ Re ζ ≤ 1 put z(ζ) = κ_0+wζ, f_ζ = (f/|f|)·|f|^{(n−z(ζ))/(n−k)} (0 where f = 0), g_ζ similarly, and

  Φ(ζ) = ∫(T_{z(ζ)}f_ζ)g_ζ dσ = Σ_j t_j(z(ζ))∫(π_jf_ζ)g_ζ dσ.

The functions f_ζ, g_ζ are uniformly bounded and depend continuously (in L²) on ζ in the closed strip and holomorphically inside, and |t_j(z)| ≤ 1 for 0 < Re z ≤ n/2. So the series converges
uniformly on compact sets (Cauchy–Schwarz for the tails), and Φ is bounded and continuous in the closed strip and holomorphic inside. On the line Re ζ = ε, ε ∈ {0,1}, with y = Im ζ, we have
z(ζ) = κ_ε+iwy and ‖f_ζ‖_{n/(n−κ_ε)} = ‖g_ζ‖_{n/(n−κ_ε)} = 1. By Hölder, (6.1) and (6.2), |Φ| ≤ exp(Ay²) there, with

  A = w²(1/(2κ_0²)+1/(4κ_0)) = (2+κ_0)/(4p²) (recall κ_1 > κ_0).

As Re(ζ²−ζ) = x²−x−y² for ζ = x+iy, the function Φ(ζ)e^{A(ζ²−ζ)} is bounded in the strip and has modulus ≤ 1 on its boundary. By the three lines theorem |Φ(ϑ)| ≤ e^{Aϑ(1−ϑ)} ≤ e^{A/4}. Since f_ϑ = f,
g_ϑ = g, duality gives N_k ≤ exp((2+κ_0)/(16p²)). Finally κ_0 < k, and n/k < 2p+2 ≤ 4p, i.e. 1/p < 4k/n. So N_k ≤ exp((2+k)k²/n²). ∎

### Second bound: N_k ≤ n^C for all integers 1 ≤ k < n/2, so (6.0) is ≤ exp(C log n/k).

*Proof.* Imported: the sharp Hausdorff–Young inequality (Beckner, Ann. of Math. 102 (1975); Lieb–Loss, Theorem 5.7): for 1 ≤ p ≤ 2, 1/p+1/p' = 1 and F ∈ L^p(R^n),
‖F̂‖_{p'} ≤ (2π)^{n/p'}(p^{1/p}/p'^{1/p'})^{n/2}‖F‖_p. With y = 1/p' ∈ [0,1/2] the constant is B(y) = (2π)^{ny}(y^y(1−y)^{−(1−y)})^{n/2}.

Let x = k/n, δ = 1/(2n), x_± = x±δ. Then x_− ≥ 1/(2n), and x_+ ≤ 1/2 because k ≤ (n−1)/2. Let h ∈ L^∞_e, ‖h‖_{q'} = 1 with q' = n/(n−k) = 1/(1−x), H = h^{[k]}, g = M_kh. Then
|{|H|>s}| = κ_ns^{−q'}. Split H = U+V, U = H1_{|H|>a}, V = H1_{|H|≤a}, with a level a > 0. With p_− = 1/(1−x_−) < q' < p_+ = 1/(1−x_+) ≤ 2, p_− ≥ 1,

  ‖U‖_{p_−}^{p_−} = κ_n a^{p_−−q'}q'/(q'−p_−), ‖V‖_{p_+}^{p_+} = κ_n a^{p_+−q'}q'/(p_+−q'), q'/|q'−p_∓| = (1−x_∓)/δ ≤ 2n.

Moreover a^{(p_∓−q')/p_∓} = b^{∓1} with b = a^{δ/(1−x)}, and b ∈ (0,∞) is arbitrary. So with N(y) = log B(y)+(1−y)log κ_n the Hausdorff–Young inequality gives

  ‖Û‖_{1/x_−} ≤ 2n e^{N(x_−)}/b, ‖V̂‖_{1/x_+} ≤ 2n e^{N(x_+)}b.

By (1.1) (for h ∈ L^∞_e: P_sh → h and T_kP_sh → T_kh in L²(σ), so both sides of (1.1) converge as tempered distributions) Ĥ(ξ) = g(ξ/|ξ|)|ξ|^{−k}. So
|{|Ĥ|>2λ}| = κ_n(2λ)^{−1/x}‖g‖_{n/k}^{n/k}. This set is contained in {|Û|>λ}∪{|V̂|>λ}, and by Chebyshev

  κ_n(2λ)^{−1/x}‖g‖_{n/k}^{n/k} ≤ (2ne^{N(x_−)}/(bλ))^{1/x_−}+(2ne^{N(x_+)}b/λ)^{1/x_+}.

Choose b and λ so that both terms on the right are 1: bλ = 2ne^{N(x_−)}, λ/b = 2ne^{N(x_+)}, i.e. λ = 2n exp((N(x_−)+N(x_+))/2). Hence ‖g‖_{n/k} ≤ (2/κ_n)^x·4n·exp((N(x_−)+N(x_+))/2).
Now N''(y) = (n/2)(1/y−1/(1−y)) ∈ [0,n²] for 1/(2n) ≤ y ≤ 1/2, so (N(x_−)+N(x_+))/2 ≤ N(x)+δ²n²/2 = N(x)+1/8, and since T_k = M_k/m_0(k),

  N_k ≤ 8n·B(k/n)·κ_n^{1−2k/n}/m_0(k).

By Stirling (log Γ(t) = t log t−t+O(log n) for 1/2 ≤ t ≤ n) both log(B(k/n)κ_n^{1−2k/n}) and log m_0(k) are equal to
(n/2)log 2π+(n−2k)/2+(k/2)log k−((n−k)/2)log(n−k)+O(log n) with absolute constants. So N_k ≤ n^C. ∎

### Last sentence of C5.

If k ≤ n^{2/3}(log n)^{1/3}, the first bound is ≤ exp(3(log n/n)^{2/3}); otherwise the second bound is ≤ exp(C(log n/n)^{2/3}). So the rate is
exp(C'(log n/n)^{2/3}) = 1+o(1), uniformly in k and K. ∎

## 7. C6 and C7

n = 2N, x = (y,z) ∈ R^N×R^N, 0 < k < N (real k is allowed in this section), q = n/k = 2N/k, q' = 2N/(2N−k). For h, ψ ∈ C_e(S^{2N−1}) let H = h^{[k]}, Ψ = ψ^{[k]} (both of
degree −(2N−k)), and for ω, θ ∈ S^{N−1}, w, v ∈ R^N

  χ_ω(w) = H(w,ω), ψ_θ(v) = Ψ(θ,v).

These are bounded by C(1+|w|)^{−(2N−k)}, so they are in L¹(R^N). χ̂_ω, ψ̂_θ are Fourier transforms on R^N; σ is the probability measure on S^{N−1} or on S^{2N−1}.

**Lemma 4.** For h, ψ ∈ C_e^∞(S^{2N−1}), with C_N = |S^{N−1}|²/|S^{2N−1}|,

  (E) ∫_{S^{2N−1}}(M_kh)ψ dσ = C_N∫∫_{S^{N−1}×S^{N−1}}∫_0^∞ r^{k−1} χ̂_ω(rθ) ψ̂_θ(rω) dr dσ(θ)dσ(ω),

  (F) ∫_{S^{N−1}}‖χ_ω‖_{L^{q'}(R^N)}^{q'}dσ(ω) = (|S^{2N−1}|/|S^{N−1}|)‖h‖_{q'}^{q'}, and the same for ψ_θ and ψ.

*Proof.* Let u ∈ C_c^∞((0,∞)), u ≥ 0, u ≢ 0, c_u = ∫u(r)dr/r. (F): |H|^{q'} is homogeneous of degree −2N. Compute ∫|H(y,z)|^{q'}u(|z|)dydz once in polar coordinates of R^{2N}
(result c_u|S^{2N−1}|‖h‖_{q'}^{q'}) and once with z = tω, y = tw (result c_u|S^{N−1}|∫‖χ_ω‖^{q'}dσ(ω)).

(E): Write ξ = (η,ζ). By (1.1) Ĥ·Ψ is homogeneous of degree −2N, so ∫Ĥ(ξ)Ψ(ξ)u(|η|)dξ = c_u|S^{2N−1}|∫(M_kh)ψ dσ. On the other hand, with 𝓕_1, 𝓕_2 the Fourier transforms in the first and in the
second group of variables,

  ∫Ĥ(ξ)e(ξ)dξ = ∫∫(𝓕_1H)(η,z)·(𝓕_2e)(η,z)dηdz, e(ξ) = Ψ(ξ)u(|η|). (7.1)

For e ∈ C_c^∞ this follows from ∫Ĥe = ∫Hê and Fubini for each z ≠ 0, because ‖H(·,z)‖_{L¹(R^N)} ≤ C|z|^{−(N−k)} is locally integrable in z and 𝓕_2e is a Schwartz function. For our e use
e_R(ξ) = e(ξ)·v(ζ/R) with v ∈ C_c^∞, v = 1 near 0, and dominated convergence as R → ∞: |Ĥe| ≤ C(1+|ζ|)^{−2N} on the support of u(|η|), and |𝓕_2e_R(η,z)| ≤ C_M(1+|z|)^{−M} uniformly in R, since all
ζ-derivatives of e_R are O((1+|ζ|)^{−(2N−k)}) uniformly in R and 2N−k > N. By homogeneity (𝓕_1H)(sθ,tω) = t^{−(N−k)}χ̂_ω(stθ) and (𝓕_2Ψ)(sθ,tω) = s^{−(N−k)}ψ̂_θ(stω). So the right side of (7.1) is
|S^{N−1}|²∫∫∫∫(st)^{k−1}χ̂_ω(stθ)ψ̂_θ(stω)u(s) ds dt dσ dσ, and r = st gives c_u|S^{N−1}|² times the triple integral in (E). That integral converges absolutely because χ̂_ω, ψ̂_θ are bounded and
rapidly decreasing, uniformly in ω, θ. ∎

Put A(ω,θ) = ∫_0^∞r^{k−1}|χ̂_ω(rθ)|²dr and A'(θ,ω) = ∫_0^∞r^{k−1}|ψ̂_θ(rω)|²dr. By (E) and Cauchy–Schwarz in r

  |∫(M_kh)ψ dσ| ≤ C_N∫∫A(ω,θ)^{1/2}A'(θ,ω)^{1/2}dσ(θ)dσ(ω). (7.2)

For h = ψ = 1, χ_ω = ψ_θ = (1+|w|²)^{−(2N−k)/2} is radial and the same for all ω, θ; then (7.2) is an equality with A = A' = const.

**From the bilinear form to the bodies.** Let 𝓒 be a class of even positive continuous functions on S^{2N−1} that is invariant under P_s and under positive powers, and such that h ∈ 𝓒 with g = T_kh
positive and continuous implies g ∈ 𝓒. Suppose

  ∫(M_kh)ψ dσ ≤ m_0(k)‖h‖_{q'}‖ψ‖_{q'} for all h, ψ ∈ 𝓒∩C^∞. (7.3)

If L = I_kK and h = ρ_K^{n−k} ∈ 𝓒, g = T_kh = ρ_L^k/c_{n,k}, apply (7.3) to P_sh, P_s(g^{q−1}) and let s → 1: ∫g^q ≤ ‖h‖_{q'}‖g^{q−1}‖_{q'} = ‖h‖_{q'}(∫g^q)^{1/q'}. So ‖g‖_{n/k} ≤ ‖h‖_{n/(n−k)}, which is
|I_kK| ≤ |I_kB_K| as in Section 4. (7.4)

### C7

𝓒 = all even positive continuous functions. For positive h ∈ C_e^∞, χ_ω is positive and smooth and |∂^αχ_ω(w)| ≤ C_α(1+|w|)^{−(2N−k)−|α|}, since ∂_w^αH is homogeneous of degree −(2N−k)−|α| and smooth off
the origin; the same holds for ψ_θ. So (M) gives ‖A(ω,·)‖_{L^{N/k}} ≤ D‖χ_ω‖_{q'}² and ‖A'(θ,·)‖_{L^{N/k}} ≤ D‖ψ_θ‖_{q'}². In terms of Q(ω,θ) = A(ω,θ)^{1/2} and Q'(ω,θ) = A'(θ,ω)^{1/2} (recall q/2 = N/k):

  ‖Q(ω,·)‖_{L^q(dθ)} ≤ D^{1/2}‖χ_ω‖_{q'} for each ω, ‖Q'(·,θ)‖_{L^q(dω)} ≤ D^{1/2}‖ψ_θ‖_{q'} for each θ.

By Hölder in θ, Hölder in ω, and Minkowski's integral inequality (q ≥ q')

  ∫∫QQ' dσdσ ≤ ∫‖Q(ω,·)‖_{L^q(dθ)}‖Q'(ω,·)‖_{L^{q'}(dθ)}dσ(ω)
     ≤ (∫‖Q(ω,·)‖_{L^q(dθ)}^{q'}dσ(ω))^{1/q'} · (∫‖Q'(ω,·)‖_{L^{q'}(dθ)}^q dσ(ω))^{1/q}
     ≤ (∫‖Q(ω,·)‖_{L^q(dθ)}^{q'}dσ(ω))^{1/q'} · (∫‖Q'(·,θ)‖_{L^q(dω)}^{q'}dσ(θ))^{1/q'}
     ≤ D(∫‖χ_ω‖_{q'}^{q'}dσ(ω))^{1/q'}(∫‖ψ_θ‖_{q'}^{q'}dσ(θ))^{1/q'},

which by (F) is const·‖h‖_{q'}‖ψ‖_{q'}. For h = ψ = 1 all steps, including (M) (by the definition of D), are equalities. With (7.2) the constant is therefore m_0(k), and (7.3) holds for all positive smooth
even h, ψ. By (7.4) the conjecture holds for (2N,k). ∎

*Remark (consistency; (M) is not vacuous).* Let F_χ be the autocorrelation of χ and u(ξ) = ∫_0^∞t^{N−k−1}F_χ(tξ)dt, ξ ∈ S^{N−1}. By Lemma 1 on R^N, ∫_0^∞r^{k−1}|χ̂(rθ)|²dr = (M_ku)(θ). If k < N/2 and the conjecture
is known for (N,k), or if k = N/2 (Parseval), then ‖M_ku‖_{N/k} ≤ m_0‖u‖_{N/(N−k)}; and ‖u‖_{N/(N−k)} ≤ C‖χ‖²_{2N/(2N−k)}, with equality for (1+|w|²)^{−(2N−k)/2}, is the affine HLS inequality
(arXiv:2212.12194, Theorem 1 with α = N−k). So: conjecture for (N,k) ⇒ (M) for (N,k) ⇒ conjecture for (2N,k). For N/2 < k < N I do not know whether (M) holds.

### C6, inequality

𝓒 = even positive continuous G-invariant functions. P_s and T_k commute with O(2N) ⊃ G, so 𝓒 has the required properties, and I_kK is G-invariant by uniqueness. Let h, ψ ∈ 𝓒∩C^∞. By Cauchy–Schwarz on
S^{N−1}×S^{N−1} the right side of (7.2) is at most C_N(∫∫A)^{1/2}(∫∫A')^{1/2}. In polar coordinates of R^N

  ∫A(ω,θ)dσ(θ) = |S^{N−1}|^{−1}∫_{R^N}|ξ|^{−(N−k)}|χ̂_ω(ξ)|²dξ = c∫∫χ_ω(w)χ_ω(w')|w−w'|^{−k}dwdw' ≤ C‖χ_ω‖_{q'}² (7.5)

(c > 0, C the sharp constant), by Lieb's sharp HLS inequality on R^N with 0 < λ = k < N and exponent 2N/(2N−λ) = q'. For non-negative χ ≢ 0 there is equality iff χ(w) = a(b²+|w−c|²)^{−(2N−k)/2} with a, b > 0, c ∈ R^N
(Lieb, Ann. of Math. 118 (1983), Theorem 3.1; the statement was checked in arXiv:2212.12194, (1)–(2), with α = N−k). If (g_1,g_2) ∈ G then χ_{g_2ω}(g_1w) = χ_ω(w). The second projection of G is transitive, so
‖χ_ω‖_{q'} does not depend on ω, and by (F) it equals const·‖h‖_{q'}. In the same way ∫A'(θ,ω)dσ(ω) ≤ C‖ψ_θ‖_{q'}², and ‖ψ_θ‖_{q'} = const·‖ψ‖_{q'} because the first projection is transitive. So
|∫(M_kh)ψ dσ| ≤ const·‖h‖_{q'}‖ψ‖_{q'}. For h = ψ = 1 all steps are equalities, so the constant is m_0(k). This is (7.3), and (7.4) finishes the proof. ∎

### C6, equality

"If": by (1.3), |I_kE| = |I_kB_E| for every centred ellipsoid E. "Only if": let K be G-invariant, L = I_kK, |L| = |I_kB_K|, h = ρ_K^{n−k}, g = T_kh, ψ = g^{q−1}; these are positive, continuous and G-invariant.

(1) Let 𝒬(h) = ∫∫∫r^{k−1}|χ̂_ω(rθ)|²drdσdσ = c∫∫∫χ_ω(w)χ_ω(w')|w−w'|^{−k}dwdw'dσ(ω). This is a positive quadratic form with 𝒬(h) ≤ C‖h‖_∞², because |χ_ω(w)| ≤ ‖h‖_∞(1+|w|²)^{−(2N−k)/2}. Let 𝒬'(ψ) be the same form with the
two factors exchanged. The right side of (E) is a bilinear form bounded by C_N𝒬(h)^{1/2}𝒬'(ψ)^{1/2}. So, applying (E) to P_sh, P_sψ and letting s → 1 (T_kP_sh = P_sg → g uniformly), (E) holds for our h, ψ, where χ̂_ω(rθ) and
ψ̂_θ(rω) are elements of L²(r^{k−1}dr dσ dσ), and

  m_0(k)∫gψ dσ ≤ C_N𝒬(h)^{1/2}𝒬'(ψ)^{1/2} ≤ m_0(k)‖h‖_{q'}‖ψ‖_{q'}.

By assumption ‖g‖_{n/k} = ‖h‖_{n/(n−k)}, so the first and the last terms are equal and all inequalities are equalities.

(2) So (7.5) is an equality for a.e. ω, hence for all ω by continuity, and similarly for all ψ_θ. As H = ‖·‖_K^{−(2N−k)}, this means

  ‖(w,ω)‖_K² = α(ω)(b(ω)²+|w−c(ω)|²) for all w ∈ R^N, ω ∈ S^{N−1},

and α, c, b² are continuous in ω, being given by the coefficients of a polynomial in w that depends continuously on ω. Dividing by |w|² and letting w = Rθ, R → ∞, we get α(ω) = ‖(θ,0)‖_K² for all ω, θ; so α is constant. At w = 0,
α(b(ω)²+|c(ω)|²) = ‖(0,ω)‖_K² =: γ is constant by G-invariance (transitivity of the second projection). Similarly ψ_θ(v) = a'(θ)(b'(θ)²+|v−c'(θ)|²)^{−(2N−k)/2} with c' continuous.

(3) There is equality in Cauchy–Schwarz in L²(r^{k−1}dr dσ dσ), so the complex conjugate of χ̂_ω(rθ) is equal to τψ̂_θ(rω) a.e., with a constant τ > 0. The Fourier transform of (b²+|w|²)^{−(2N−k)/2} is a positive function (a mixture of
Gaussians). So χ̂_ω(rθ) = e^{−irθ·c(ω)}·(positive number), ψ̂_θ(rω) = e^{−irω·c'(θ)}·(positive number), and comparing phases, e^{ir(θ·c(ω)+ω·c'(θ))} = 1 for a.e. (r,θ,ω). Hence θ·c(ω) = −ω·c'(θ) for all θ, ω ∈ S^{N−1}. Taking θ = e_1,…,e_N we
see that c(ω) = Mω with a matrix M. So for z ≠ 0

  ‖(y,z)‖_K² = |z|²‖(y/|z|,z/|z|)‖_K² = α|y|²−2α y·Mz+γ|z|²,

and by continuity this holds for z = 0 too. This is a quadratic form that is positive off the origin, so K is a centred ellipsoid. ∎

The two examples of C6: if ‖(y,z)‖_K depends only on |y|, |z|, y·z take G = {(g,g) : g ∈ O(N)}. If K ⊂ H² is invariant under right multiplication by unit quaternions take G = {(R_a,R_a) : |a| = 1}; unit quaternions act transitively on S³ by right
multiplication. Here n = 8, k = 3 < N = 4 and 3 ∤ 8, so this is outside C1.

## 8. C8 (literature)

Read in the relevant parts (copies in /tmp only): arXiv:1105.2629, 2208.03882, 2211.16263, 2212.12194, 2304.00794, 2409.01057. Also checked: the titles of the hits for "k-intersection body/bodies" and "Busemann intersection inequality" on the preprint server (up to Dec 21, 2026) and of
the works that a citation index lists as citing the 2011 paper of Koldobsky–Paouris–Zymonopoulou (32 titles), Yaskin's 2024 paper (4) and the 2023 survey (2), with abstracts where the title looked relevant (e.g. arXiv:2608.06081, a new proof of the case k = 1; arXiv:2611.31815, about sections).

* **k = 1.** I_1K = ½IK, so C1 is Busemann's inequality (Busemann 1953; for star bodies Petty; equality iff K is a centred ellipsoid). Confirmed.
* **arXiv:2211.16263, Theorem 2.3** (J. Eur. Math. Soc.): f a bounded probability density, p ∈ [−1,0), C an origin-symmetric convex body, dim C ≥ 1; if p > −1 and n/|p| ∈ N, then |Z^◇_{p,C}(f)| ≤ |Z^◇_{p,C}(f^*)|; for p ≥ −1 there is an empirical version with
  bodies C_i of dimension ≥ n+1; Corollary 2.5 is the functional Busemann inequality. With C = [−1,1] and f = 1_K/|K| the radial function is const·(∫_K|x·u|^{p}dx)^{1/|p|}, and by Koldobsky's formula ((8) in arXiv:2208.03882) its |p|-th power is, up to a constant, the
  Fourier transform of ‖·‖_K^{−n+|p|}. So this is the inequality of C1 for the parameter |p| = n/l ∈ (0,1] in place of k. It does NOT contain any k ≥ 2: the range is |p| ≤ 1, and for k ≥ 2 the kernel |x·u|^{−k} is not locally integrable. Theorem 2.3 states no equality
  cases. The arithmetic condition (n/|p| an integer) is the same as k | n. Sections 2–4 above give a different proof for C = [−1,1], f = 1_K and all |p| = n/l, l ≥ 3.
* **arXiv:2304.00794** (complex L_p-intersection bodies): Theorem 1.4 and Corollary E need 0 < p < 1 or −1 ≤ p < 0 with n/|p| ∈ N. The complex intersection body is the limit p → −2, which is not covered. So no k ≥ 2 there either.
* **CORRECTION: arXiv:2409.01057** (Saroglou–Wannerer, Math. Ann. 2025), Theorem 1.3: for F = R, C, H, p = dim_R F, 1 ≤ m ≤ n−1 and convex bodies K_i ⊂ F^n, |K_1|⋯|K_m| ≥ (κ_{np}^m/κ_{mp}^n)∫_{Gr_m(n,F)}Π|K_i∩E|^{n/m}dE; for m ≥ 2 equality holds iff the K_i are homothetic
  F-ellipsoids centred at the origin; convexity can be replaced by compactness (their Remark 1.2). For m = n−1 this is the sharp volume bound for complex and quaternionic intersection bodies (said in their §1.1; the complex case goes back to Grinberg 1991, in whose proof they
  found a gap). Now let K ⊂ C^N = R^{2N} be a star body invariant under multiplication by unit complex numbers. Then T_2ρ_K^{2N−2} is invariant too, so by (1.2) and approximation its value at u is the mean of ρ_K^{2N−2} over the unit sphere of the complex hyperplane u^⊥. It
  is positive and continuous, so I_2K always exists and is the complex intersection body. Hence **C1 for k = 2, even n ≥ 6 and K invariant under unit complex numbers, and in the same way C1 for k = 4, 4 | n, n ≥ 12 and K ⊂ H^{n/4} invariant under unit quaternions, are in
  print with the equality cases**. The sentence "for k ≥ 2 the inequality C1 is not in print" has to be restricted to "in the stated generality, without symmetry assumptions".
* Apart from this I found no source for C1 with k ≥ 2, for C2 with not all k_i = 1, or for C4 (k ∤ n), C5, C6 (k ∤ n). The printed global bounds are √(n/(2k)) (arXiv:2208.03882, Theorem 3 and the remark after it) and c·min{log n, k log k} for convex I_kK
  (arXiv:1105.2629). Neither is 1+o(1) uniformly in k, so C5 is an improvement, with one exception: if n/2−k = O(log n), the printed bound √(n/(2k)) = 1+O((n/2−k)/n) is better than exp(C log n/k). For k | n the inequality C4 is C1 + Hölder, so for k = 1 it is implied by
  Busemann's inequality. This is a search result, not a proof of novelty.

## 9. Numerics (`code_blind_A/`; evidence only, never used in a proof)

* `lemma2_sections.py`: Lemma 2 tested on the definition: vol_k(L∩H) = vol_{n−k}(K∩H^⊥) for 20 random subspaces H and a non-zonal K, (n,k) = (5,2), (6,2), (7,3), (6,4), (6,3): relative error < 1e-15.
* `identity_n3_deterministic.py`: identity (A) for n = 3, l = 3 and three functions with different axes, by quadrature in prolate spheroidal coordinates: relative error 1e-12 for k_i = 1 (the Busemann case) and 1e-11 for k = (0.8,1.3,0.9).
* `identity_test.py`: identity (A) for n = 2, l = 3 by quadrature: relative error 5e-10 and 2e-10 for real z, 1e-9 for z = (2/3+0.3i, 2/3−0.5i, 2/3+0.2i). Monte Carlo for (n;k_i) = (3;1,1,1), (6;2,2,2), (6;1,2,3), (5;1,2,2): agreement to 0.05–0.3 %. (Single runs deviate by up to
  3.6 estimated standard errors; the largest deviation, for (5;1,2,2), disappeared with 12 times more samples, and n = 3 is settled by the deterministic script.)
* `zonal.py`, `run_zonal.py`: the ratio (|I_kK|/|I_kB_K|)^{k/n} for bodies of revolution, (n,k) = (3,1), (4,1), (5,1), (5,2), (6,2), (7,2), (7,3), (8,2), (8,3), (9,2), (9,3), (9,4), (12,3), (12,4), (12,5), (20,7). For ellipsoids it is 1 up to 1e-14. For 400 random
  non-ellipsoidal bodies per case for which I_kK exists it is always < 1 (down to 0.92). Maximizing over zonal densities converges to ellipsoids with ratio → 1 from below, also when k ∤ n.
* `several_bodies_and_symmetric.py`: C2 for (4;1,1,2), (5;1,2,2), (6;1,2,3), (7;2,2,3), (7;1,1,5), (9;2,3,4), (8;1,2,2,3); C4 for five triples (n,k,j), equality at K = E° up to 1e-15; C6 for bodies depending on |y|, |z|, y·z, (n,k) = (6,2), (8,3), (10,2), (10,3),
  (10,4), (12,5), (14,5), 3000 random bodies each. No violation.
* `maximize_disc.py`: maximization over the same symmetric densities (degree ≤ 3, no sign condition) for (6,2), (8,3), (10,3), (10,4), (12,5): converges to ellipsoids, best ratio−1 between −3e-9 and −8e-11.
* `constants_and_bilinear.py`: identity (E) with the constant C_N for N = 2, k = 0.5, 1, 1.7 on two unrelated quadratic forms: agreement to 10 digits. The exponent C in N_k ≤ n^C is below 2.2 for all tested n ≤ 10^5. Inequality (6.2) on a grid.
* `condition_M.py`: (M) for N = 2 and k = 0.7, 1, 1.3, 1.5, 1.8, maximization over sums of two or three bubbles: no value above 1 (best 0.9999998). A first version gave values > 1, also at k = N/2 where (M) is a theorem (see the remark in Section 7); these came from
  under-resolved eccentric bubbles and disappear on the fine grid. So there is no evidence against (M), and no proof for N/2 < k < N.

## 10. What had to be corrected or made precise

1. C8: the special cases k = 2 (unit complex numbers) and k = 4 (unit quaternions) of C1 are in print (Saroglou–Wannerer 2025).
2. C4 for k | n is, apart from the equality cases, a consequence of C1 and Hölder; its content is the case k ∤ n.
3. No other correction: hypotheses and constants of C1–C7 are right as stated. In C5 the first exponent can be taken (k²+2k)/n², and for n/2−k = O(log n) the printed bound √(n/(2k)) is better than C5 (C5 is still true there).
4. The original Question 3 of arXiv:1105.2629 is printed for all 1 ≤ k ≤ n−1. For k > n/2 with n−k | n its answer is negative by C3 (take a non-ellipsoidal L for which K = I_{n−k}L exists; then I_kK = L and the inequality is strictly reversed). So the restriction k < n/2 on the sheet is necessary.
5. Not claimed and not proved here: the conjecture for k ∤ n without symmetry, and (M) for N/2 < k < N.
