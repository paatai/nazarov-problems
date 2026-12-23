Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1): comparison of solutions of Π²K = cK in R³, and bodies near an ellipsoid

Source of the claims: `blind_statements_A2.md`, md5 876f0ae15515ac9bd0b06b39f8104959. Work: 22 December 2026, from 03:16 PT. First version, with complete proofs of all claims: 03:22 PT. Final version: 03:51 PT.
Read in this folder: only that file. The sheet N108, the papers `projection-body-*`, the audit files and the git history were not opened. The proofs were on file before the literature search (Section 8) and before the numerical tests (Section 7). The only later change in the proofs: Lemma 5.1 is now proved by hand; the first version used Morrey's inequality, the maximal function and a Sobolev embedding at this place.
Disclosure: in other work of the same night I had seen the abstract and Theorems 1–3 of `paper/busemann-petty-revolution` (bodies of revolution), a truncated index line with the content of the quoted fact (2), commit titles that mention N108, and a status listing with names of some files of this folder. None of this concerns Theorems 6 and 7, Proposition 8 or their proofs.

## 1. Verdicts

| Claim | Verdict | Where | Literature (Section 8) |
|---|---|---|---|
| Theorem 6, inequality | **VALID**, complete proof | Section 3 | not found |
| Theorem 6, equality if K is not a prism | **VALID**, complete proof from the two quoted facts | Section 3 | not found |
| Theorem 6, special case of ellipsoids (3π²/4) | **VALID** | Section 3 | also follows from known results |
| Theorem 6, special case of prisms (8) | **VALID** | Section 3 | not found |
| Proposition 8 | **VALID**, complete proof, with the rate ε = Cη^{1/10} | Sections 4, 5 | not found |
| Theorem 7 (a), (b) | **VALID**, complete proofs from Proposition 8 | Section 6 | known only under stronger closeness |
| Theorem 7 (c) | **VALID**, complete proof from (a), (b) | Section 6 | contained in a preprint of August 2026, for all convex bodies in R³ |

No correction of a statement is needed. The text around Theorem 7 (c) should mention that preprint.

*Routes in short.* Theorem 6: apply the planar log-Minkowski inequality to the projections of K and N along v, and average over v with the cone-volume measure of ΠK. The average of the cone-volume measures of the projections of K is exactly the cone-volume measure of K, because ΠΠK = cK. Do this twice, for (K, N) and for (ΠK, ΠN).
Proposition 8: h_{ΠN} is quadratic in h_N, and its nonlinear term G is small in L² for trivial reasons. G is the cosine transform of the signed measure S_N − 2S(N,B) + S_B, up to a factor, and this measure is bounded in H^{−5/4} by C‖∇h_N‖, by a comparison of the radial and the support function. Interpolation gives the claim.
Theorem 7: after a linear normalization the linear part 2R of Π contracts by 3/4 in the norm ‖∇h‖_{L²}, and Proposition 8 controls the rest.

## 2. Conventions and standard facts

σ is the area measure of S², du = dσ(u), ‖·‖ is the norm of L²(S²), ∇ and Δ are the gradient and the Laplacian of S². C, c denote positive absolute constants that may change from line to line. For a unit vector v let K_v be the orthogonal projection of K to v^⊥, a planar convex body. Its support function is the restriction of h_K to the circle S²∩v^⊥. S_{K_v} is its length measure on this circle, regarded as a measure on S². V(·,·,·) is the mixed volume in R³, V_2(·,·) the mixed area in a plane, S(K,M) the mixed area measure: 3V(K,M,N) = ∫h_N dS(K,M), S(K,K) = S_K, 2V_2(C,D) = ∫h_D dS_C. References for this section: R. Schneider, *Convex Bodies: The Brunn–Minkowski Theory*, 2nd ed., Chapters 1, 2, 4, 5, 7 ((F2) is (5.77) there), and H. Groemer, *Geometric Applications of Fourier Series and Spherical Harmonics*, Chapter 3 (Funk–Hecke formula).

The proofs use the following theorems without proof: the two facts quoted in the statements file (only in Section 3); bilinearity, symmetry, monotonicity and translation invariance of mixed volumes; Minkowski's first inequality V(K,K,M)³ ≥ |K|²|M| for convex bodies, with equality only if K and M are homothetic (only for (6.1)); the uniqueness of the outer normal at almost every boundary point; Rademacher's theorem; the inverse function theorem; the Funk–Hecke formula.

(F1) h_{ΠK}(u) = |K_u| = ½∫|u·v|dS_K(v) for |u| = 1. ΠK is an origin-symmetric convex body. ΠK depends on K only up to translations; Π(λK) = λ²ΠK for λ > 0; K ⊂ M implies ΠK ⊂ ΠM. For T ∈ GL(3): Π(TK) = |det T|T^{−t}ΠK. (The 1-homogeneous extension of h_{ΠK} is x ↦ |K+[0,x]| − |K|, and |TK+[0,x]| − |TK| = |det T|(|K+[0,T^{−1}x]| − |K|).)

(F2) V(K,M,[0,v]) = ⅓V_2(K_v,M_v) for |v| = 1. (Polarize |K+s[0,v]| = |K| + s|K_v|.)

(F3) V(K,M,ΠN) = ⅓∫V_2(K_v,M_v)dS_N(v). In particular V(K,K,ΠN) = V(N,N,ΠK). (By (F1), h_{ΠN} = ∫h_{[−v/2,v/2]}dS_N(v), and V(K,M,·) is linear in the support function and invariant under translations; use (F2). For the second statement: 3V(K,K,ΠN) = ½∬|u·v|dS_K(u)dS_N(v).)

(F4) If Π²K = cK, c > 0, then K = −K, because projection bodies are symmetric. Put L = ΠK. Then ΠL = cK, Π²L = c²L, and |L| = V(L,L,ΠK) = V(K,K,ΠL) = c|K|.

(F5) *Constants.* ΠB = πB, so Π²B = π³B. For a centred ellipsoid E = TB, (F1) gives Π²E = |det T|π³E = (3π²/4)|E|·E. For P = C×[−a,a], C = −C ⊂ R², let J be the rotation of R² by π/2. S_P consists of two atoms of mass |C| at ±e_3 and of 2a·S_C on the horizontal circle. As ½∫|x·v|dS_C(v) = 2h_C(Jx), ΠP = 4aJC × |C|[−1,1]. Applied twice with a = 1: Π²P = 16|C|·P = 8|P|·P. By (F1) Π²(AP) = |det A|·A Π²P = 8|AP|·AP. So Π²N = 8|N|N for every prism N.

(F6) *Harmonics.* Let F_k be the projection of F ∈ L²(S²), or of a finite signed measure F, to the spherical harmonics of degree k, and ‖F‖²_{H^s} = Σ(1+k)^{2s}‖F_k‖². P_k is the Legendre polynomial. Funk–Hecke: (RF)_k = P_k(0)F_k. For even k, |P_k(0)| = (k−1)!!/k!! ≤ C(1+k)^{−1/2}; the values are 1, ½, ⅜, … and they decrease. ∫|u·v|F(v)dv has the components λ_kF_k with λ_k = 4π∫_0^1tP_k(t)dt = −4πP_k(0)/((k−1)(k+2)) for even k. (Integrate by parts twice in ∫_0^1 t((1−t²)P_k')'dt = −k(k+1)∫_0^1tP_k dt.) So |λ_k| ≤ C(1+k)^{−5/2} for even k.
Also ‖RF‖ ≤ ‖F‖, and ‖f‖² ≤ ⅙‖∇f‖² if f is even and ∫f = 0.

## 3. Theorem 6

**Lemma 3.1.** Let Π²K = cK and L = ΠK. Then V̄_K = ∫V̄_{K_v}dV̄_L(v), where V̄_{K_v} = h_KdS_{K_v}/(2|K_v|) is the cone-volume probability measure of the planar body K_v.

*Proof.* Let N be a convex body. By (F3), applied to ΠL = cK,

 c∫h_NdS_K = 3V(K,N,cK) = 3V(K,N,ΠL) = ∫V_2(K_v,N_v)dS_L(v) = ½∫(∫h_NdS_{K_v})dS_L(v).

The differences of support functions are dense in C(S²), and the masses of S_{K_v} (the perimeters of K_v) are bounded. So for every g ∈ C(S²) the function v ↦ ∫g dS_{K_v} is continuous (for g = h_N it is 6V(K,N,[0,v])) and c∫g dS_K = ½∫(∫g dS_{K_v})dS_L(v). Take g = φh_K with φ ∈ C(S²). On v^⊥ we have h_KdS_{K_v} = 2|K_v|dV̄_{K_v} = 2h_L(v)dV̄_{K_v}. Hence

 3c|K|∫φdV̄_K = ∫(∫φdV̄_{K_v})h_L(v)dS_L(v) = 3|L|∫(∫φdV̄_{K_v})dV̄_L(v),

and |L| = c|K| by (F4). ∎

**Proof of the inequality.** Let L = ΠK, M = ΠN. All four bodies are symmetric, ΠL = c_KK, ΠM = c_NN. Put φ = log(h_N/h_K), ψ = log(h_M/h_L), both in C(S²).

*Step 1.* For every unit vector v the planar log-Minkowski inequality for K_v and N_v gives

 ∫φdV̄_{K_v} ≥ ½log(|N_v|/|K_v|) = ½ψ(v).  (3.1)

Integrate with respect to V̄_L and use Lemma 3.1: ∫φdV̄_K ≥ ½∫ψdV̄_L.

*Step 2.* L satisfies Π²L = c_K²L, and ΠL = c_KK has the cone-volume measure V̄_K. So Lemma 3.1 for L reads V̄_L = ∫V̄_{L_v}dV̄_K(v). The planar inequality for L_v and M_v gives ∫ψdV̄_{L_v} ≥ ½log(h_{ΠM}(v)/h_{ΠL}(v)) = ½(log(c_N/c_K) + φ(v)). Integrate with respect to V̄_K: ∫ψdV̄_L ≥ ½log(c_N/c_K) + ½∫φdV̄_K.

Together: ∫φdV̄_K ≥ ¼log(c_N/c_K) + ¼∫φdV̄_K, that is, ∫φdV̄_K ≥ ⅓log(c_N/c_K). ∎

**Equality.** Suppose that equality holds and that K is not a prism. Then there is equality in (3.1) for V̄_L-almost all v. By the quoted fact (2) S_L has full support, h_L > 0, so the set G of these v is dense in S²; and K is strictly convex. So K_v is strictly convex for every v (a segment in ∂K_v is the image of a face of K that is not a point), hence no parallelogram. By the equality case of the planar inequality N_v is a dilate of K_v for v ∈ G: h_N = λ(v)h_K on S²∩v^⊥. Two great circles meet, so λ(v) = λ(v') for v, v' ∈ G. The circles v^⊥, v ∈ G, cover a dense subset of S², so h_N = λh_K on S² by continuity. (Conversely, for N = λK one has c_N = λ³c_K and both sides are log λ.) ∎

**Special cases.** By (F5) c_E = 3π²|E|/4 for a centred ellipsoid and c_N = 8|N| for a prism. ∎

*Remarks.* 1. For prisms the exception is necessary: two parallelepipeds with parallel edges give equality, and they need not be dilates. 2. Steps 1 and 2 do not use that N is a solution. For every convex body N = −N and every solution K they give ∫log(h_N/h_K)dV̄_K ≥ ½∫log(h_{ΠN}/h_{ΠK})dV̄_{ΠK} ≥ ¼∫log(h_{Π²N}/h_{Π²K})dV̄_K.

## 4. Radial function and support function of a body near the ball

In Sections 4 and 5: N = −N, (1−η)B ⊂ N ⊂ (1+η)B, 0 < η ≤ η_0 with a small absolute η_0; h = h_N on S², f = h − 1. The mean of h is 1 in Section 5; in this section this is not needed.

h is Lipschitz. For almost every u the 1-homogeneous extension of h is differentiable at u; its gradient is the only point x(u) of ∂N with outer normal u, and x(u) = h(u)u + ∇h(u). So h² + |∇h|² = |x(u)|² ≤ (1+η)², and with h ≥ 1−η

 |∇h| ≤ 2√η a.e.  (4.1)

Let ρ be the radial function of N. For almost every ω ∈ S² the outer unit normal n(ω) at ρ(ω)ω is unique; let g(ω) ∈ [0,π/2) be the angle between n(ω) and ω. Then

 h(n(ω)) = ρ(ω)cos g(ω),  (4.2)

so cos g ≥ (1−η)/(1+η) and g ≤ 3√η.

**Lemma 4.1.** ‖g‖ ≤ 5‖∇h‖, and ∫(h−ρ)dσ ≤ C‖∇h‖² (0 ≤ h − ρ).

*Proof.* Let A be the area of ∂N.

(i) As dω = cos g·ρ^{−2}dA, A = ∫ρ²/cos g dω. Since 1/cos g − 1 ≥ g²/2, A − ∫ρ²dω ≥ ½(1−η)²‖g‖².

(ii) A = S_N(S²), so (F1) gives ∫|N_X|dX = ½∬|X·v|dX dS_N(v) = πA (Cauchy's formula). The planar body N_X has the support function h on the circle X^⊥, with arc length θ, and |N_X| = ½∫_{X^⊥}(h² − (∂_θh)²)dθ. For almost every X, ∂_θh = ∇h·τ at almost every point of the circle, τ the unit tangent. The average of (∇h(w)·τ)² over all great circles through w is ½|∇h(w)|², and ∫dX∫_{X^⊥}F dθ = 2π∫F dσ. Hence A = ∫h²du − ½‖∇h‖².

(iii) For almost every u let v = n(u). By (4.2) ρ(u)cos g(u) = h(v) ≥ x(u)·v = h(u)cos g(u) + ∇h(u)·v. As ∇h(u) ⊥ u and v − cos g(u)u has the length sin g(u),

 0 ≤ h(u) − ρ(u) ≤ |∇h(u)|tan g(u).  (4.3)

(The first inequality: ρ(u)u ∈ N.)

Add (i) and (ii) and use (iii):

 ½(1−η)²‖g‖² + ½‖∇h‖² ≤ ∫(h² − ρ²) ≤ 2(1+η)∫(h−ρ) ≤ 2(1+Cη)‖∇h‖‖g‖.

If ‖∇h‖ = 0, then ‖g‖ = 0. Otherwise a = ‖g‖/‖∇h‖ satisfies (1−η)²a² ≤ 4(1+Cη)a, so a ≤ 5 for small η. The second statement follows from (4.3). ∎

## 5. Proposition 8

Now also ∫h dσ = 4π, so ∫f = 0. f is even, |f| ≤ η, |∇f| ≤ 2√η, ‖f‖ ≤ ‖∇f‖ = ‖∇h‖.

**Lemma 5.1.** Let φ be a finite sum of spherical harmonics. There is a function Φ ≥ 0 on S² with ‖Φ‖ ≤ C‖φ‖_{H^{5/4}} and

 |φ(x) − φ(y)| ≤ |x−y|Φ(x) for all x, y ∈ S².

Moreover, ‖φ‖_∞ ≤ C‖φ‖_{H^{5/4}}.

*Proof.* |x−z| is the Euclidean distance. As σ{z : |x−z| < s} = πs² for 0 ≤ s ≤ 2, for 0 < b < 2 the integral of |x−z|^{−b} over {|x−z| < s} is at most C_bs^{2−b}. By the Funk–Hecke formula and Rodrigues' formula the kernel |x−z|^{−3/4} acts on harmonics of degree k as multiplication by

 γ_k = 2π∫_{−1}^{1}(2−2t)^{−3/8}P_k(t)dt = 2π·2^{1/4}·(Γ(5/8)/Γ(3/8))·Γ(k+3/8)/Γ(k+13/8),

which lies between two positive multiples of (1+k)^{−5/4}. Put ψ = Σγ_k^{−1}φ_k. Then ‖ψ‖ ≤ C‖φ‖_{H^{5/4}} and φ(x) = ∫|x−z|^{−3/4}ψ(z)dz. By the Cauchy–Schwarz inequality |φ(x)| ≤ (∫|x−z|^{−3/2}dz)^{1/2}‖ψ‖ ≤ C‖ψ‖, which is the last statement.

Let r = |x−y| > 0 and D = {z : |x−z| < 2r}. If z ∉ D, then |y−z| ≥ ½|x−z|, and by the mean value theorem ||x−z|^{−3/4} − |y−z|^{−3/4}| ≤ Cr|x−z|^{−7/4}. If z ∈ D, then |x−z|^{−3/4} ≤ 2r|x−z|^{−7/4}, |y−z| < 3r and 1 ≤ (2r)^{3/2}|x−z|^{−3/2}, so

 ∫_D|y−z|^{−3/4}|ψ(z)|dz ≤ (∫_{|y−z|<3r}|y−z|^{−3/2}dz)^{1/2}(∫_D|ψ|²)^{1/2} ≤ Cr^{1/4}·(2r)^{3/4}(∫|x−z|^{−3/2}|ψ(z)|²dz)^{1/2}.

Together |φ(x) − φ(y)| ≤ rΦ(x) with Φ(x) = C∫|x−z|^{−7/4}|ψ(z)|dz + C(∫|x−z|^{−3/2}|ψ(z)|²dz)^{1/2}. The square of the first term is at most C∫|x−z|^{−7/4}|ψ(z)|²dz. Integrate the squares with respect to x: ‖Φ‖ ≤ C‖ψ‖. ∎

**Step 1: the nonlinear term.** For X ∈ S², with p = h on the circle X^⊥,

 π^{−1}h_{ΠN}(X) = π^{−1}|N_X| = (1/2π)∫_{X^⊥}(h² − (∂_θh)²)dθ = 1 + 2Rf(X) + G(X), G(X) := (1/2π)∫_{X^⊥}(f² − (∂_θf)²)dθ.  (5.1)

As 2Rh = 2 + 2Rf, π^{−1}h_{ΠN} − 2Rh_N = G − 1. So we have to show ‖∇G‖ ≤ ε‖∇f‖.

**Step 2: G is small in L².** For almost every X, |G(X)| ≤ R(f²)(X) + R(|∇f|²)(X). By (F6)

 ‖G‖ ≤ ‖f²‖ + ‖|∇f|²‖ ≤ η‖f‖ + 2√η‖∇f‖ ≤ 3√η‖∇f‖.  (5.2)

**Step 3: G is a cosine transform.** Let μ = S_N − 2S(N,B) + σ, a finite signed even measure. For |X| = 1, by (F2),

 ∫|X·v|dS(N,B)(v) = 3V(N,B,[−X,X]) = 2V_2(N_X,B_X) = ∫_{X^⊥}h dθ = 2πRh(X) = 2π + 2πRf(X),

and ½∫|X·v|dσ(v) = π. With (5.1): ½∫|X·v|dμ(v) = π(1 + 2Rf + G) − (2π + 2πRf) + π = πG(X). By (F6)

 πG_k = ½λ_kμ_k, |λ_k| ≤ C(1+k)^{−5/2}  (k even; for odd k both sides vanish).  (5.3)

**Step 4: μ is bounded in H^{−5/4} by C‖∇f‖.** Let φ be a finite sum of spherical harmonics. We show

 |∫φdμ| ≤ C‖∇f‖·‖φ‖_{H^{5/4}}.  (5.4)

*(4a)* Mixed volumes are symmetric, and S(M,B) = ½(Δh_M + 2h_M)σ if h_M is of class C². As φ is a difference of two such support functions, 2∫φdS(N,B) = ∫h(Δφ + 2φ)dσ = 2∫φdσ + ∫f(Δφ+2φ)dσ. So

 ∫φdμ = [∫φdS_N − ∫φdσ] + ∫∇f·∇φ dσ − 2∫fφdσ,

and the last two terms are at most 3‖∇f‖‖φ‖_{H¹} in modulus.

*(4b)* S_N is the image of the area of ∂N under the Gauss map. In the radial parametrization

 ∫φdS_N − ∫φdσ = ∫(φ(n(ω)) − φ(ω))dω + ∫φ(n(ω))(ρ(ω)²/cos g(ω) − 1)dω.

*Second integral.* |ρ²/cos g − 1| ≤ 3|ρ−1| + g². So it is at most ‖φ‖_∞(3∫|ρ−1| + ‖g‖²) ≤ C‖φ‖_∞‖∇f‖: by Lemma 4.1 ∫|ρ−1| ≤ ∫(h−ρ) + ∫|f| ≤ C‖∇f‖² + C‖f‖ ≤ C‖∇f‖, and ‖g‖² ≤ 25‖∇f‖² ≤ C‖∇f‖. By Lemma 5.1 ‖φ‖_∞ ≤ C‖φ‖_{H^{5/4}}.

*First integral.* Apply Lemma 5.1 with x = ω and y = n(ω). As |n(ω) − ω| ≤ g(ω), |φ(n(ω)) − φ(ω)| ≤ g(ω)Φ(ω). Only the value of Φ at ω appears; this is why the possibly singular distribution of n(ω) does no harm. So the first integral is at most ‖g‖‖Φ‖ ≤ C‖∇f‖‖φ‖_{H^{5/4}} by Lemma 4.1. This proves (5.4).

Put φ = Σ_{k≤K}(1+k)^{−5/2}μ_k in (5.4). As ∫φdμ = Σ_{k≤K}(1+k)^{−5/2}‖μ_k‖² = ‖φ‖²_{H^{5/4}}, we get Σ_k(1+k)^{−5/2}‖μ_k‖² ≤ C‖∇f‖². With (5.3)

 ‖G‖²_{H^{5/4}} = Σ(1+k)^{5/2}‖G_k‖² ≤ CΣ(1+k)^{5/2−5}‖μ_k‖² ≤ C‖∇f‖².  (5.5)

**Step 5: interpolation.** By Hölder's inequality, (5.2) and (5.5)

 ‖∇G‖² ≤ Σ(1+k)²‖G_k‖² ≤ (Σ‖G_k‖²)^{1/5}(Σ(1+k)^{5/2}‖G_k‖²)^{4/5} ≤ C(η‖∇f‖²)^{1/5}(‖∇f‖²)^{4/5} = Cη^{1/5}‖∇f‖².

So ‖∇(π^{−1}h_{ΠN} − 2Rh_N)‖ ≤ Cη^{1/10}‖∇h_N‖ for η ≤ η_0. ∎

*Remark.* With H^{−1−s}, s ↓ 0, in place of H^{−5/4} (kernel |x−z|^{−1+s} in Lemma 5.1) the same proof gives Cη^κ for every κ < 1/6. For N = conv(B ∪ {±(1+η)e_3}), rescaled to mean 1, the ratio of the two norms is of order η^{1/4}: with δ = (2η)^{1/2}, |∇f| ≈ θ at distance θ < δ from ±e_3 and G ≈ −c(δ²−s²)^{3/2} at distance s < δ from the equator, so ‖∇f‖² and ‖∇G‖² are of order δ⁴ and δ⁵. The space H^{−1} itself is not possible: S_N may have atoms.

## 6. Theorem 7

**Lemma 6.1 (normal form).** There are η_1, C with the following property. Let N = −N, ‖h_N − 1‖_∞ ≤ η_1, and let y = ∫(h_N(u) − 1)u⊗u du, a symmetric matrix. Then there is a symmetric matrix A, |A| ≤ C|y|, such that N° := (I+A)N satisfies ∫h_{N°}(u)u⊗u du = (4π/3)I. Moreover, ‖∇h_{N°}‖ ≤ (1+C|A|)‖∇h_N‖ + C|A| and ‖h_{N°} − h_N‖_∞ ≤ C|A|.

The condition on N° means: the mean of h_{N°} is 1, and h_{N°} has no component of degree 2. We say that N° is *in normal form*.

*Proof.* For |A| ≤ ½ let Ψ_N(A) = ∫h_N((I+A)u)u⊗u du; h_N((I+A)u) = h_{(I+A)N}(u) because A is symmetric. Substitute z = (I+A)u/|(I+A)u| and w = (I+A)^{−1}z: Ψ_N(A) = |det(I+A)|^{−1}∫h_N(z)|w|^{−6}w⊗w dz. So Ψ_N is a smooth function of A, linear in h_N, with ‖Ψ_N − Ψ_B‖_{C²} ≤ C‖h_N − 1‖_∞. The derivative of Ψ_B at 0 is A ↦ ∫(Au·u)u⊗u du = (4π/15)((tr A)I + 2A), an invertible map of the space of symmetric matrices. For small η_1 the derivative of Ψ_N at 0 is invertible with a bounded inverse, and the second derivatives are bounded. By the inverse function theorem with bounds, the equation Ψ_N(A) = (4π/3)I has a solution with |A| ≤ C|Ψ_N(0) − (4π/3)I| = C|y|. (|y| ≤ 4πη_1 is small.)
For the last statements put T = I+A and z(u) = Tu/|Tu|. Then h_{N°}(u) = |Tu|h_N(z(u)), ∇h_{N°}(u) = h_N(z)∇|Tu| + |Tu|(Dz(u))^t∇h_N(z). Here ||Tu| − 1| ≤ |A|, |∇|Tu|| ≤ C|A|, |Dz(u)| ≤ 1+C|A|, and the Jacobian of z(u) is between 1−C|A| and 1+C|A|. The last inequality holds because h_N is Lipschitz with constant 1+η_1. ∎

**Lemma 6.2 (one step).** There are η_2 ∈ (0,1) and C such that for every N in normal form with ‖h_N − 1‖_∞ ≤ η_2 the body N⁺, the normal form of π^{−1}ΠN given by Lemma 6.1, exists and satisfies ‖∇h_{N⁺}‖ ≤ ⅘‖∇h_N‖.

*Proof.* Let η = ‖h_N − 1‖_∞, h_N = 1+f, N' = π^{−1}ΠN. By monotonicity (1−η)²B ⊂ N' ⊂ (1+η)²B, so ‖h_{N'} − 1‖_∞ ≤ 3η, and Lemma 6.1 applies to N' if η_2 is small. By (5.1) h_{N'} = 1 + 2Rf + G. As f has no components of degree 0 and 2, neither has Rf. So the matrix y of N' is ∫G(u)u⊗u du, and by (5.2) |A| ≤ C|y| ≤ C‖G‖ ≤ C√η‖∇f‖. Moreover 2Rf has the components 2P_k(0)f_k, k ≥ 4 even, and |2P_k(0)| ≤ 2P_4(0) = ¾. So ‖∇(2Rf)‖ ≤ ¾‖∇f‖ and, by Proposition 8, ‖∇h_{N'}‖ ≤ (¾ + Cη^{1/10})‖∇f‖. Lemma 6.1 gives ‖∇h_{N⁺}‖ ≤ (1+C√η‖∇f‖)(¾ + Cη^{1/10})‖∇f‖ + C√η‖∇f‖ ≤ (¾ + C'η^{1/10})‖∇f‖ ≤ ⅘‖∇f‖ if η_2 is small. ∎

**Lemma 6.3.** If N = −N, ½B ⊂ N ⊂ 2B, and the mean of h_N is 1, then ‖h_N − 1‖_∞ ≤ C_1‖∇h_N‖^{1/2}.

*Proof.* f = h_N − 1 has a Lipschitz constant at most 2, and |f| ≤ 1. If |f(u_0)| = a = ‖f‖_∞, then |f| ≥ a/2 on the disc of radius a/4 about u_0, whose area is at least ca². So ‖∇f‖² ≥ ‖f‖² ≥ ca⁴. ∎

**Proof of (a).** Let η_2 ≤ ½ be as in Lemma 6.2, so small that Lemma 6.1 also gives ½B ⊂ N⁺ ⊂ 2B there, and put e_0 = (η_2/C_1)².

*Start.* Let the Banach–Mazur distance of K to the ball be at most 1+ε_0. There are t ≤ 1+2ε_0 and an ellipsoid E with centre x such that E ⊂ K ⊂ x+t(E−x). An affine map changes Π^mK, m ≥ 1, only by a linear map (F1), and the distances do not change. So we may assume B ⊂ K ⊂ tB. Then B ⊂ π^{−1}ΠK ⊂ t²B, and the support function of π^{−1}ΠK is within 6ε_0 of 1 and has a gradient of size at most C√ε_0 (as in (4.1)). Let N_1 be the normal form of π^{−1}ΠK. By Lemma 6.1 ‖h_{N_1} − 1‖_∞ ≤ Cε_0 and ‖∇h_{N_1}‖ ≤ C√ε_0. Choose ε_0 so small that the first number is at most η_2 and the second at most e_0.

*Induction.* Let N_{j+1} = (N_j)⁺. We claim ‖h_{N_j} − 1‖_∞ ≤ η_2 and ‖∇h_{N_j}‖ ≤ (⅘)^{j−1}e_0 for all j ≥ 1. If this holds for j, then Lemma 6.2 gives the second claim for j+1, and Lemma 6.3 gives ‖h_{N_{j+1}} − 1‖_∞ ≤ C_1e_0^{1/2} = η_2.

By Lemma 6.3 ‖h_{N_j} − 1‖_∞ ≤ η_2(⅘)^{(j−1)/2}. By (F1) N_j is a linear image of Π^jK: if N_j = SΠ^jK, then ΠN_j = |det S|S^{−t}Π^{j+1}K. So the Banach–Mazur distance d_j of Π^jK to the ball satisfies d_j ≤ (1+‖h_{N_j}−1‖_∞)/(1−‖h_{N_j}−1‖_∞), and log d_j ≤ Cq^j with q = (⅘)^{1/2}. ∎

**Proof of (b).** Let Π²K = cK. Then K = −K, and Π^{2m}K is a dilate of K for every m. So all Π^{2m}K have the same distance to the ball as K, and by (a) this distance is 1. Then there are ellipsoids E_i with centres x_i and t_i → 1 with E_i ⊂ K ⊂ x_i+t_i(E_i−x_i). They lie in K and their volumes are at least t_i^{−3}|K|, so a subsequence converges to an ellipsoid E, and E ⊂ K ⊂ E. As K = −K, the centre of K is 0. ∎

**Proof of (c).** For a convex body K let 𝒫(K) = |ΠK|/|K|². By (F1) 𝒫 is invariant under affine maps (|ΠTK| = |det T|³|det T|^{−1}|ΠK|), and it is continuous. 𝒫(B) = π³/|B| = 3π²/4. By (F3), with ΠK in place of N, and by Minkowski's first inequality

 |ΠK| = V(ΠK,ΠK,ΠK) = V(K,K,Π²K) ≥ |K|^{2/3}|Π²K|^{1/3},  (6.1)

that is, 𝒫(ΠK) = |Π²K|/|ΠK|² ≤ |ΠK|/|K|² = 𝒫(K). So 𝒫(K) ≥ 𝒫(ΠK) ≥ 𝒫(Π²K) ≥ …. If the distance of K to the ball is at most 1+ε_0, then by (a) suitable linear images of Π^mK converge to B, and 𝒫(Π^mK) → 𝒫(B). Hence 𝒫(K) ≥ 3π²/4.

If 𝒫(K) = 3π²/4, then 𝒫(ΠK) = 𝒫(K), because 3π²/4 ≤ 𝒫(ΠK) ≤ 𝒫(K), and there is equality in (6.1). So K and Π²K are homothetic: K = x+λΠ²K, λ > 0. Then K_1 = Π²K satisfies K_1 = Π²(λK_1) = λ⁴Π²K_1. K_1 has the same distance to the ball as K, so by (b) K_1 is an ellipsoid, and so is K. ∎

## 7. Tests

Evidence only; no proof uses it. Scripts and outputs are in `code_blind_A2/`.

* `check_theorem6.py`: all 210 ordered pairs of 7 ellipsoids and 8 prisms (random linear images). The inequality of Theorem 6 holds, the smallest difference of the two sides is 0.019. For dilates, and for two parallelepipeds with parallel edges that are not dilates, the difference is 0 up to 10^{−15}. Lemma 3.1 holds to 12 digits for a prism over a polygon.
* `check_prop8.py`: exact face, edge and arc formulas for 14 symmetric polytopes with up to 3000 vertices. The ratio of the two norms in Proposition 8 decreases from 0.33 (η = 0.18) to 0.10 (η = 0.001); divided by η^{1/4} it stays between 0.43 and 0.54. For conv(B ∪ {±(1+η)e_3}) and B ∩ {|x_3| ≤ 1−η} with η from 10^{−1} to 10^{−5} the ratio divided by η^{1/4} tends to 0.553 and 1.353. In Lemma 4.1 ‖g‖/‖∇h‖ is between 0.65 and 1.04, and (4.3) holds at all sample points.
* `check_measure.py`: the central estimate (5.4). For polytopes μ is explicit (atoms and arcs). For 14 polytopes with 20 to 2560 vertices ‖μ‖_{H^{−5/4}}/‖∇h‖ (degrees up to 120) lies between 0.17 and 0.52 and does not grow with the number of vertices; ‖G‖_{H^{5/4}}/‖∇h‖ lies between 0.27 and 0.86. Quadrature confirms the formula for γ_k in Lemma 5.1. `check_cross.py`: for the same polytopes ‖∇G‖/‖∇h‖ is computed from (5.1) and, independently, from μ and (5.3); the results agree (0.333 and 0.331, 0.299 and 0.297, 0.219 and 0.213; the second numbers with degrees up to 300 only).
* `check_iteration.py`: iterates of Π in normal form for random polytopes with 60 and 120 vertices, for a linear image of such a polytope, and for the icosahedron. ‖∇h_{N_j}‖ decreases at every step; the factor tends to 0.75 = 2P_4(0), and to 0.625 = 2|P_6(0)| for the icosahedron, which has no part of degree 4. 𝒫(Π^jK) decreases to 3π²/4 from above. The cube is a fixed point with 𝒫 = 8 > 3π²/4, so the closeness to the ball in Theorem 7 (a), (b) cannot be omitted. For 4000 random symmetric polytopes 𝒫 is at least 1.09·3π²/4.

## 8. Literature

Searched from 03:38 PT, after the first version with complete proofs was on file. No result that I opened comes from this repository.

1. **Local results with stronger closeness.** C. Saroglou, A. Zvavitch, *Iterations of the projection body operator and a remark on Petty's conjectured projection inequality*, J. Funct. Anal. 272 (2017), 613–630, arXiv:1511.03381. Theorem 1.1: if d ≥ 3 and S_K has a density that is uniformly close to 1 after a linear map, then Π^mK tends to the ball in the Banach–Mazur distance. Theorem 1.3: such a K satisfies 𝒫(K) > 𝒫(B) unless it is an ellipsoid. After this theorem the authors write that one might hope for 𝒫(K) ≥ 𝒫(B) under closeness in the Banach–Mazur distance only, explain the difficulty (K may be close to B while the density is not close to 1), and say that they do not see how approximation may help. M. N. Ivaki, *A local uniqueness theorem for minimizers of Petty's conjectured projection inequality*, Mathematika 64 (2018), 1–19, arXiv:1610.03796: if Π²K = cK and h_K is close to 1 in C² after a linear map, then K is a centred ellipsoid. Extensions to other Minkowski valuations, also in C² neighbourhoods of the ball: O. Ortega-Moreno, F. E. Schuster, Adv. Math. 392 (2021), 108017, arXiv:2104.11552; O. Ortega-Moreno, J. Funct. Anal. 284 (2023), arXiv:2112.03729. *Theorem 7 (a), (b) is the version without regularity, in dimension three. I did not find it in the literature.*

2. **The inequality (c).** S. Chen, Y. Feng, Y. Li, D. Xi, L. Xu, *Petty's conjectured projection inequality in dimension three*, preprint, 7 August 2026, doi:10.5281/zenodo.21828434. Theorem 1.1: |ΠK| ≥ (3π²/4)|K|² for every convex body K ⊂ R³, with equality only for ellipsoids. *This contains Theorem 7 (c).* (I read the paper; I did not check every step of the one-dimensional inequality in its Section 3, but a short numerical minimization agrees with it.) The paper says nothing about iterates, and nothing about solutions of Π²K = cK that are not minimizers; so it does not contain (a) or (b). Related: F. Mielke-Sulz, arXiv:2609.13517 (bodies of revolution in all dimensions), and a preprint of 24 September 2026, *Petty's projection-volume conjecture in dimensions at least four*.

3. **Theorem 6 and the log-Minkowski inequality.** The planar inequality with its equality cases is Theorem 1.4 in K. J. Böröczky, E. Lutwak, D. Yang, G. Zhang, *The log-Brunn–Minkowski inequality*, Adv. Math. 231 (2012), 1974–1997; it is quoted correctly in the statements file. Every solution K of Π²K = cK is a zonoid. For zonoids K ⊂ R³ and all N = −N, R. van Handel, *The local logarithmic Brunn–Minkowski inequality for zonoids*, arXiv:2202.09429, Corollary 1.6, gives

 ∫log(h_N/h_K)dV̄_K ≥ ⅓log(|N|/|K|).  (8.1)

(Y. Liu, Q. Sun, G. Xiong, *The centered logarithmic Brunn–Minkowski inequality*, arXiv:2610.10152, preprint, October 2026, state this for all pairs of convex bodies with centroid 0, with the equality cases; not checked here.) Put p_K = c_K/|K| = 𝒫(K), see (F4). The right-hand side in Theorem 6 is ⅓log(|N|/|K|) + ⅓log(p_N/p_K). So Theorem 6 is stronger than (8.1) if p_N > p_K, and weaker if p_N < p_K.
 By item 2, p_K ≥ 3π²/4 = p_E. *So the special case of ellipsoids in Theorem 6 also follows from (8.1) and item 2.* (Also with equality: it forces p_K = p_E, so K is an ellipsoid by item 2; for K = B, by Jensen's inequality and |E||E°| = |B|², ∫log h_E dV̄_B ≥ ⅓log(|E|/|B|) with equality only for balls E.)
 By C. Saroglou, *On the shape of a convex body with respect to its second projection body*, Adv. in Appl. Math. 67 (2015), 55–74, arXiv:1409.4347, Theorem 1.2, p_K ≤ 8 with equality only for prisms. So for prisms N Theorem 6 is stronger than (8.1), strictly if K is not a prism.
 I found neither Theorem 6 nor Lemma 3.1. The idea to average an inequality for projections over the generating measure of a zonoid is also behind the proof of van Handel, who uses it for the local inequality by induction on the dimension.

4. **Proposition 8 and Lemma 4.1.** Not found. The scheme "linear contraction, normalization by a linear map, small error" is that of A. Fish, F. Nazarov, D. Ryabogin, A. Zvavitch, Adv. Math. 226 (2011), 2629–2642, for intersection bodies of star bodies close to the ball. M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, arXiv:2101.08384, compare h_K and ρ_K in L² for convex bodies close to the ball without smoothness, with the maximal function; Lemma 4.1 has the same purpose, with the gradient and with a proof by two formulas for the area.
