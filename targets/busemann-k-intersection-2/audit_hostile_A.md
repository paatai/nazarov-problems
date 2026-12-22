Curated by Paata Ivanisvili

# Hostile audit A — `busemann-k-intersection-2`, part 1 (problem N118)

Audited file: `constructor_A.md`, md5 8f9791760284d94a0505cd8af79c22b7 (frozen 05:13 PT; the version of 05:11 PT, md5 0f1b46c3…, differs only by two added lines on numerics in Section 7).
Audit of 22 December 2026, 05:12–05:51 PT. No `blind_*` file of the target was opened. Notation of the audited file: S = S^{n−1}, F = ‖x‖_K^{−n+k}, W = F^, k = (n−β)/2, σ = normalized measure.

## 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| Theorem A / A′ (0 < β < 2) | **VALID.** Improved here: the equality cases hold for all star bodies (Section 4.1) | new as far as I can tell |
| Corollary A1 (n = 2k+1, e.g. (5,2)) | **VALID**, equality only for centred ellipsoids | new as far as I can tell |
| Corollary A2 (k = n/2−1, isotropic constant) | **VALID**; uniqueness added here | easy consequence of a known theorem (Section 4.2); has a version for every k < n/2 |
| Corollary A3 | **VALID**, for all 0 < k < n/2 | **not new in substance**: weaker than the sharp Sobolev (dual HLS) inequality on the sphere of Lieb and Beckner |
| Theorem B | **VALID**; it holds in the form of Section 4.3 for all integers 1 ≤ k < n/2 | corollary of the project's Theorem 2; new as a statement |
| Last remark of Section 6 (n−2k ≥ 2) | true, but the given argument has a gap; repaired in Section 4.3 | |

**Overall: VALID WITH FIXES** (Section 3; all minor, none touches a proof of a main claim). The conjecture |I_kK| ≤ |I_kB_K| for k ∤ n is not claimed and stays open.

## 2. What was checked, line by line

1. **Normalizations.** (|x|^{−n+k})^ = λ|ξ|^{−k} with the stated λ; λ(k)λ(n−k) = 1, in agreement with Parseval on S. Multipliers (−1)^jΓ(j+k/2)Γ((n−k)/2)/(Γ(j+(n−k)/2)Γ(k/2)) ~ j^{k−n/2}. Formula (1) and γ_β. The product in Theorem A has degree 2n(n−k) − n(n+β) = 0 under K ↦ sK and is GL(n)-invariant (the exponent 2n−2k−n−β = 0). All correct.
2. **Lemma 1.** q(W,v) is finite: at η = θ because β < 2, at η = 0 because 2k < n, at ∞ because v ~ |ζ|^{−n−β}. (a) The convolution theorem for F = F1_{|x|≤1} + F1_{|x|>1} ∈ L¹+L² (this uses k < n/2) and v_ε ∈ L¹; the uniform bound C|ξ|^{−k−β} of the truncated integrals; both limits are dominated by locally integrable functions; AW and T_{n−k}g are continuous, so they agree on S. (b) R_ε is symmetric and conic; D_ε converges absolutely, and its dr/r-integral vanishes; the shell between R_ε(θ) and {|θ−η| > ε} has width O(ε²), so the error is O(ε^{2−β}). Correct. The constants were confirmed by direct quadrature in the plane with a non-round M (Section 5).
3. **Lemma 2.** (a) the layer-cake identity, ds dt = k²(ab)^{−k−1}da db, total power a^{−1}, factor 2·2k² = 4k². (b) |L| < ∞, v_m ∈ L¹, (v_m)* = min(v_{M*},m), Riesz. (c) R_m is monotone in m; equality for a.e. (λ,r); λ and r can be chosen so that the radii satisfy the strict triangle inequality; the theorem of Burchard was checked in the form quoted by Haddad and Ludwig (arXiv:2207.06375v3, Theorem 8). Correct.
4. **Proof of Theorem A′.** (2), the scalings r_L^{2k} and r_M^{n+β}, (3), the choice M = Γ_f and the exponent −β/n, the Sobolev condition n−2k ≥ 0, the L²-approximation, the equality discussion (W has no zero on the connected set S) and the converse. Correct. No sign condition on W is used, because only |W| enters. The theorem needs n ≥ 2.
5. **β = 2.** The limit β → 2− for smooth f and then density are correct (n ≥ 3).
6. **A1.** Koldobsky's formula for integer k is Lemma 2.4 of the project's paper, also for continuous ρ_K. The polar centroid inequality: Lutwak and Zhang, J. Differential Geom. 47 (1997), Theorem B: V(K)V(Γ*_pK) ≤ ω_n² for *star bodies*, 1 ≤ p ≤ ∞, equality only for centred ellipsoids. In the normalization of Γ_β^∘ this is |Γ_β^∘K|^β|K|^{n+β} ≤ the value for the ball. Correct. (For integers k the range 0 < β < 2 contains only β = 1.)
7. **A2.** L_K² = (det S_K)^{1/n}|K|^{−1−2/n} and the exponents are correct. The left inequality is KPZ (arXiv:1105.2629v1), Theorem 1.3, (1.3): star bodies, |K| = |B_2^n|, all 1 ≤ k ≤ n−1, equality only for ellipsoids.
8. **Theorem B.** k_1+k_2+k_3 = 2k+1 = n; I_1N = ½IN exists for every star body N; R is self-adjoint; the exponents of |K| and |IL| are correct; the equality case is that of Theorem 2. Correct.
9. **Citations of the method.** Haddad–Ludwig: arXiv:2207.06375v3, Theorem 6 (L¹ energies, 0 < s < 1, K a star body, f ≥ 0 integrable) and arXiv:2209.10540v1, Theorem 12 (f ∈ L^p, f ≥ 0, 0 < s < 1, 1 < p < n/s; for p = 2 the kernel is ‖x−y‖_K^{−n−2s}, s = β/2). The numbers and ranges are quoted correctly. The theorem cannot be applied directly, since W ∉ L²(ℝⁿ); the author proves the version that is needed.

## 3. Required fixes (text only)

1. **Section 0, "New as far as I can tell: Theorem A with its corollaries".** Remove A3 from this list and add the credit of Section 4.2 (Lieb 1983, Beckner 1993). Say that A2 follows from the same known inequality after a linear change of position. In Section 5, A3, delete the suggestion in brackets that this is a new sharp Sobolev inequality.
2. **Section 6, last remark.** Theorem 2 of the paper needs that I_{n−2k}(N) exists for N = I_{n−2k}(I_kK), which is not known for n−2k ≥ 2. Replace the remark by the statement and proof in Section 4.3.
3. **Theorem A:** add n ≥ 2. The sentence "If ρ_K is smooth, equality holds only for centred ellipsoids" may be replaced by "equality holds only for centred ellipsoids" (Section 4.1).
4. **Credits.** (i) The identity "affine fractional L² energy of u = centroid functional of |û|²" is elementary and is recorded for u ∈ L²(ℝⁿ) by Fan, Li and Zhang (arXiv:2605.03732, (2.3)) and Langharst (arXiv:2612.30263, Proposition 5). (ii) For 0 < β < 1 the polar L_β-centroid inequality is due to Adamczak, Paouris, Pivovarov and Simanjuntak (arXiv:2211.16263, Theorem 2.2; quoted for star bodies in arXiv:2601.20117, Theorem G); with it, the conjecture for real k implies Theorem A for all 0 < β < 2, not only for β ≥ 1.
5. **Section 1, reference.** Parseval's formula on S is Lemma 2.3(b) of `paper/busemann-k-intersection`, not Lemma 2.2(b).

## 4. Additions of the auditor (with proofs)

### 4.1 Equality cases without smoothness
**Claim.** Let 0 < β < 2. For every real even f ∈ L²(S), f ≠ 0, equality in Theorem A′ holds only if f = cρ_E^{n−k} a.e. for a centred ellipsoid E. So in Theorem A and A1 equality holds only for centred ellipsoids, for all star bodies K.

*Proof.* Let W(ξ) = |ξ|^{−k}(T_kf)(ξ/|ξ|). *Lemma 1 holds for f ∈ L²(S) and every star body M.* For smooth f and continuous ρ_M approximate ρ_M uniformly by smooth functions: then (1−δ)v_M ≤ v_{M_δ} ≤ (1+δ)v_M, and both sides converge. For f ∈ L²(S) let f_j → f in L²(S), f_j smooth and even. By Lemma 1 for f_i−f_j the functions W_j(θ)−W_j(η) form a Cauchy sequence in L²(S×ℝⁿ, v_M(θ−η)dη dθ), and T_kf_j → T_kf in L²(S), so a subsequence converges a.e. to W(θ)−W(η). Hence q(W,v_M) = 2∫f²ψ_M < ∞.
*Lemma 2 holds for measurable ρ_L ≥ 0 with 0 < |L| < ∞;* its proof uses nothing else. Therefore the chain (2) holds for f and M = Γ_f (G_f is continuous and positive on S), and in the case of equality all its steps are equalities. From q(|W|,v_M) = q(W,v_M) < ∞ we get W(θ)W(η) ≥ 0 for a.e. (θ,η), so W ≥ 0 a.e. or W ≤ 0 a.e. By Lemma 2(c), L_f is a centred ellipsoid E′ up to a null set, so W = ±‖·‖_{E′}^{−k} a.e. As in the audited text, f = cρ_E^{n−k} a.e. ∎

### 4.2 A3 and A2 follow from the sharp Sobolev inequality on the sphere, for all 0 < k < n/2
**Known theorem** (Lieb, Ann. of Math. 118 (1983); in this form Beckner, Ann. of Math. 138 (1993), 213–242; see Dolbeault–Zhang, Adv. Nonlinear Stud. 16 (2016), Section 1). On S^N, 2 < q < ∞, for G = ΣG_l, G_l a spherical harmonic of degree l:
‖G‖²_{L^q(σ)} ≤ Σ_lγ_l‖G_l‖²_{L²(σ)},  γ_l = Γ(N/q)Γ(l+N−N/q)/(Γ(N−N/q)Γ(l+N/q)).

**Claim.** For 0 < k < n/2, N = n−1, q = n/k and every j ≥ 1: γ_{2j}m_j² < 1. Hence ‖Λ_kf‖_{L^{n/k}(σ)} ≤ ‖f‖_{L²(σ)} for all even f ∈ L²(S) and **all 0 < k < n/2**, with equality only for constants.

*Proof.* Let s = k/n, s′ = 1−s, a_i = 2i+n−k, b_i = 2i+k. Then N/q = k−s, N−N/q = n−k−s′, and taking the factors l = 2i, 2i+1 together, γ_{2j} = Π_{i<j}(a_i−s′)(a_i+s)/((b_i−s)(b_i+s′)), while m_j^{−2} = Π_{i<j}a_i²/b_i². The inequality (a−s′)(a+s)b² < a²(b−s)(b+s′) is equivalent to ss′(a−b) < (s′−s)ab. Since a−b = n−2k and s′−s = (n−2k)/n, this says k(n−k)/n < ab, which is true because ab ≥ k(n−k) and n > 1. Apply the known theorem to G = Λ_kf. ∎

**Consequence (moment bound for every k < n/2).** Let V_k(K) = |{|F^| > 1}| (a constant multiple of |I_kK| if I_kK exists). For every star body K and 0 < k < n/2,
**(V_k(K)/V_k(B_K))^{2k/n} ≤ min_{A∈SL(n)} ∫_K|Ax|^{n−2k}dx / ∫_{B_K}|x|^{n−2k}dx**, with equality only for centred ellipsoids.
Indeed V_k(AK) = V_k(K) for A ∈ SL(n), and ∫_Sρ_{AK}^{2(n−k)} = 2(n−k)∫_K|Ax|^{n−2k}dx. For k = n/2−1 the right side is min_A tr(A^TAS_K)/tr S_{B_K} = (L_K/L_B)²; this is Corollary A2, now with uniqueness. For 0 < n−2k < 2 the bound is weaker than Theorem A, because it corresponds to (3) for ellipsoids M only, while Γ_f is the optimal M. So the new content of Theorem A is the passage from ellipsoids to the body Γ_β^∘K.

### 4.3 Theorem B for all k < n/2
**Claim.** Let 1 ≤ k < n/2 be an integer, m = n−2k, and suppose that I_kK exists. Then I_m(I_kK) exists, and |I_m(I_kK)| ≤ |I_m(I_kB_K)|, with equality only for centred ellipsoids. (For n = 2k+1 this is Theorem B.)

*Proof.* References are to `paper/busemann-k-intersection`. Let f = ρ_K^{n−k}, F = f_[k], L = I_kK. Φ = F∗F converges absolutely outside 0, is continuous, positive and homogeneous of degree −m (Lemma 2.3(a)). Take f^ε as in Lemma 2.4(a): f^ε → f and T_kf^ε → ((n−k)/k)ρ_L^k uniformly. Let F^ε = f^ε_[k]. The Fourier transform of F^ε∗F^ε is (F^ε^)², which is homogeneous of degree −2k = −n+m, so by Fourier inversion T_m[(T_kf^ε)²] = (F^ε∗F^ε)|_S → Φ|_S uniformly. Also (k/(n−k))²(T_kf^ε)² → ρ_L^{2k} = ρ_L^{n−m} uniformly. By Lemma 2.4(b), N := I_mL exists and ρ_N^m = cΦ|_S with c = c(n,k) > 0. Theorem 3.1 with l = 3, exponents (m,k,k), f_1 = ρ_N^{n−m} = ρ_N^{2k}, f_2 = f_3 = f gives
c^{−1}∫_Sρ_N^n dσ = ∫_Sf_1Φ dσ ≤ λ(m)λ(k)²‖ρ_N^{2k}‖_{n/(2k)}‖f‖²_{n/(n−k)},
that is, ‖ρ_N‖_n^{m} ≤ C‖ρ_K‖_n^{2(n−k)}, with equality for balls. In the case of equality Theorem 3.1 says that K is a centred ellipsoid. ∎

(This is the dual form of Theorem 3.1 for l = 3 and two equal functions.)

## 5. Numerical checks (`code_audit_A/`, independent of the author's code)

- `lemma1_plane.py`: Lemma 1 for n = 2, β = 0.5, 1, 1.4, 1.8, a non-round body M and two functions f (one with sign changes of f and W). q(W,v_M) by quadrature over S×ℝ² agrees with 2∫f²ψ_M to a relative error ≤ 2·10⁻⁷. This tests the constant γ_β, the normalization of the Fourier transform and the factor 2.
- `revolution_52.py`: bodies of revolution, (n,k) = (5,2), (7,3), (5,1.8), (5,2.3), (3,1), (3,0.75), (6,2.5), 60 even harmonics, 400 random bodies each, F^ with sign changes in up to 213 of 400. Ellipsoids: equality in Theorem A up to 10⁻¹⁴. Theorem A, A3 and Theorem B hold in every case.
- `adversary.py`: local ascent of the left side of Theorem A′ from random starts, in the plane (all even f, k = 0.25, 0.5, 0.75) and for zonal f in (5,2) and (7,3), positive and signed f. All ascents end at values ≤ 1 (up to rounding). It also checks γ_{2j}m_j² < 1 for n ≤ 40, j < 200 on a grid in k (maximum 0.999995).
- `theoremB_allk.py`: Section 4.3 for (5,2), (7,2), (8,3), (9,2), (9,4), (10,3), (10,4), (11,4), 120 bodies each: T_m[ρ_L^{2k}] > 0 whenever I_kK exists, and the volume inequality holds in every case.
The conjecture itself held in all tests.

## 6. Literature

Checked in the sources: Haddad–Ludwig (three papers), KPZ 2011, Yaskin 2024 (arXiv:2208.03882: Theorem 2 is the bound (n/(2p))^{p/2} for the norm L^{n/(n−p)} → L^{n/p}, Theorem 5 the local result; the only bound on L² there is ‖I_pf‖_2 ≤ ‖f‖_2), Lutwak–Zhang 1997, Adamczak et al., Langharst–Manui–Zvavitch (arXiv:2601.20117), Fan–Li–Zhang, Langharst (arXiv:2612.30263), Dolbeault–Zhang. Citation lists (OpenAlex, 22 December 2026) of Yaskin 2024 (4 works), of the Haddad–Ludwig papers (36, 47 and 16) and of Adamczak et al. (11), arXiv title and abstract queries, and web searches gave no inequality between |I_kK| and polar centroid bodies, no version of the affine fractional inequality for homogeneous functions, and nothing equivalent to Theorem A or A1. (The citation list of KPZ 2011 could not be retrieved.)

## 7. Wording that I accept on the sheet

> **An unconditional inequality for n = 2k+1.** Let n = 2k+1 and suppose that I_kK exists; the first open case is (5,2). Put Γ₁°K = {y : ∫_K|x·y|dx ≤ 1} (a dilate of the polar centroid body). Then (|I_kK|/|I_kB_K|)^{n−1} ≤ |Γ₁°B_K|/|Γ₁°K|, with equality only for centred ellipsoids. The right side is at least 1 by the polar Busemann–Petty centroid inequality, so this is weaker than the conjecture, and it is a necessary condition for it. More generally, for real k with n/2−1 < k < n/2 and β = n−2k, |{|(‖·‖_K^{−n+k})^| > 1}|^{2k}|{y : ∫_K|x·y|^βdx ≤ 1}|^β is largest for centred ellipsoids, without a sign condition. The proof is the affine fractional Pólya–Szegő argument of Haddad and Ludwig for L² energies, applied to the Fourier transform of ‖·‖_K^{−n+k}.
>
> **A moment bound for all k < n/2.** (|I_kK|/|I_kB_K|)^{2k/n} ≤ min_{A∈SL(n)}∫_K|Ax|^{n−2k}dx/∫_{B_K}|x|^{n−2k}dx, with equality only for centred ellipsoids. For even n and k = n/2−1 the right side is (L_K/L_B)². This follows from the sharp Hardy–Littlewood–Sobolev inequality on the sphere (Lieb, Beckner).
>
> **One more application.** For all integers 1 ≤ k < n/2: if I_kK exists, then I_{n−2k}(I_kK) exists and |I_{n−2k}(I_kK)| ≤ |I_{n−2k}(I_kB_K)|, with equality only for centred ellipsoids. For n = 2k+1 this is |I(I_kK)| ≤ |I(I_kB_K)|.

Not acceptable: any sentence that suggests that (5,2) is solved, that A3 is new, or that A2 is new without the credit to Lieb and Beckner.
