Curated by Paata Ivanisvili

# N028, one weight, sixth part: dimension n = 3, m = 2, all sparse families, p < 2

Role: constructor A, folder `targets/sparse-information-loss-5`. Started 30 December 2026, 4:20 AM PT. Continues [A] = `constructor_A.md`, [A4] = `constructor_A4.md`, [A5] = `constructor_A5.md`.

**Status (30 December 2026, 4:45 AM PT): Theorem 9, Proposition 10: [proved]; Lemma 4 is computer-assisted (exact rational arithmetic and ball arithmetic, 2 minutes). Hostile audit VALID; blind reconstruction PROVED at level 2, with another certificate for (3.2) (`blind_reconstruction.md`, Sections 18 to 20).**

**Changes after the audits (integrator, 30 December 2026).** The audited version has the md5 eaf192d38fb2209898dfd44195138c69. Changed: the status line; the statement of Lemma 4 (one sentence on the correction of the data); Section 5, item 3; the list of literature. Everything else is unchanged. Verdicts: `AUDIT.md`.

## 1. Claims

In [A4] the exponents of (M2), equal weights, p < 2, were found for n = m = 2 with a pointwise certificate that is quadratic in the first derivatives of F = (P,V). Here we also use null forms of the second order, multiplied by t², as in [A5]; the certificate is then a cubic polynomial in the data. This settles n = 3, m = 2. Setting and notation are those of [A4, Sections 1–3] and [A5]: q = 1/m, D = DV, Q, S = −∂_tQ, T(f) = (R_j^{(1)}(f,…,f))_j, N_2(w) = max_{i,j}‖R_j^{(i)}‖.

> **Theorem 9.** Let n = 3, m = 2.
> (a) For every cube I and bounded f ≥ 0 with f = 0 outside I^*: ∫_If log(e+f/⟨f⟩_{I^*})dx ≤ C(∫_{I^*}|T(f)|^{1/2}dx+∫_{I^*}f dx).
> (b) Let 1 < p < ∞, w ∈ A_{2p}, σ = w^{−1/(2p−1)}. For every finite ½-thin family 𝒮 of dyadic cubes and every Q ∈ 𝒟: Σ_{R∈𝒮,R⊂Q}σ(R) ≤ C max_j‖R_j^{(1)}‖^{1/2}σ(Q).
> (c) Let 1 < p < 2, γ = max(1/(2p+p′),1/(5p−2)), β = 1+max(1/(1+p′),1/4). For all w ∈ A_{2p} and all Λ-Carleson families: ‖A_{𝒮,2}‖ ≤ C[w]^γN_2(w) and ‖A_{𝒮,2}‖ ≤ CN_2(w)^β, C = C(p,Λ).

By the examples of [A] (valid for all n) neither γ nor β can be replaced by a smaller number. The numbers are the same as for n = 1 and n = 2.

> **Proposition 10 (criterion for all n ≥ 1, m ≥ 2, weaker assumption than in [A4, Proposition 5]).** If there are functions Φ, Ψ, h, h_2, a, b, g as in Section 2 and ε_0 > 0 with (3.4) for all admissible data of (n,m) (Section 3), then the statements of Theorem 9 hold for (n,m), with |T(f)|^{1/m}, ‖·‖^{1/m} and the numbers γ, β of [A4, Proposition 5].

---

## 2. The functional and the identity (all n ≥ 1, m ≥ 2)

Let Φ, Ψ, h, h_2, a, b, g be functions of (P,V) of the form |F|^dχ(P/|F|), |F|² = P²+|V|², χ a polynomial, with the degrees d = q, q−2, q−1, q−2, q−2, q−4, q−3. They are smooth for F ≠ 0. We write π = ∇P, and (sum over repeated indices k)
 N_{ij} = div V D_{ij}−(D²)_{ij}, L_i = (Dπ)_i−div Vπ_i, α_{ij} = aδ_{ij}+bV_iV_j, β_i = gV_i, 𝒩 = Σα_{ij}N_{ij}+Σβ_iL_i,
 𝒯 = Σ{(∂_tα_{ij})N_{ij}−(∂_kα_{ij})(π_kD_{ij}−D_{ik}π_j)−(∂_iα_{ij})(div Vπ_j−π_kD_{kj})}
  +Σ{(∂_tβ_i)L_i−(∂_kβ_i)(−π_kπ_i+D_{ik}∂_tP)−(∂_iβ_i)(|π|²−div V∂_tP)}, (2.1)
where the derivatives of α and β are computed with the chain rule (∂_tF = (∂_tP,π), ∂_kF = (π_k,De_k)). So 𝒯 is a cubic form in (∂_tP,π,D). For 0 ≤ s ≤ t let ∂_th = h_P∂_tP+h_V·π, ∂_th_2 in the same way, and
 I_s = Φ_PQ+s{Φ_{PP}(|π|²−∂_tP div V)+Φ_{VV}:(π⊗π−∂_tP D)+Φ_{PV}·(Dπ−div Vπ)−Ψ((div V)²−|D|²)−∇(Ψ(F))·(V div V−DV)}
  −h(Q−sS)−sQ∂_th+2sQ²h_2−2s²QSh_2+s²Q²∂_th_2+2s𝒩+s²𝒯. (2.2)

**Lemma 1.** *Let ε > 0, s = t−ε. For t > ε,*
 I_s = −∂_t(Φ(F))+∂_t(s(X_0−Qh)+s²Q²h_2+s²𝒩)+div(s(Y−X)−s²Y_3),
*X_0, X, Y as in [A4, Lemma 3], |Y_3| ≤ C|F|^{q−2}|DF|².*
Proof. For h_2 = 0, 𝒩 = 0 this is [A4, Lemma 3] (its proof uses only that the functions are smooth). ∂_t(s²Q²h_2) = 2sQ²h_2−2s²QSh_2+s²Q²∂_th_2, because ∂_tQ = −S. By [A5, (2.4), (2.5)] ∂_tN_{ij} and ∂_tL_i are divergences of bilinear forms in (∂_tP,π,D); moving the outer derivatives to α and β as in [A5, Lemma 2] gives ∂_t𝒩 = 𝒯+div Y_3. So ∂_t(s²𝒩)−div(s²Y_3) = 2s𝒩+s²𝒯. ∎

(Numerical test of the whole identity, integrated over a torus: `code_A/cert32_test.py`, test 1.)

---

## 3. The admissible data

At a point (x,t) let, as in [A4, Section 2], T = t∂_tP/P, 𝐩 = t∇P/P, 𝐃 = tD/P, κ = tQ/P = −T−tr 𝐃, 𝐒 = t²S/P; let N = mn, z = 1−T, and let 𝓑 be the symmetric matrix of size n+1 with the blocks z, 𝐩 (twice) and m Id−𝐃.

**Lemma 2.** *For every f as in [A4, Section 2] and every (x,t):* (a) z > 0, κ ≥ 0; (b) N+T−qκ/(1−q) ≥ 0; (c) 𝓑 ⪰ 0; (d) κz ≥ (1−q)|𝐩|²; (e) (1−q)|𝐩|² ≤ 𝐒 ≤ (m−1)z(N+3−z).
Proof. (a), (b) and the first part of (e) are [A4, Lemma 2]. Let E and b be as in its proof and r = t²/(2s), so z = E[r], 𝐩 = E[tb], κ = (1−q)tr Γ, Γ = E[2s b⊗b], 𝐃 = m Id−Γ−𝒞, 𝒞 ⪰ 0, 𝐒 = (1−q)E|tb|². For ξ ∈ ℝⁿ, (𝐩·ξ)² = (E[r^{1/2}·(2s)^{1/2}b·ξ])² ≤ z Γξ·ξ. So Γ ⪰ z^{−1}𝐩⊗𝐩. This gives (d), and with m Id−𝐃 ⪰ Γ also (c). For the upper bound in (e): ∂_slog u = Δlog u+|∇log u|² and Δlog u ≥ −n/(2s) (the formula for D²log u in the proof of [A4, Lemma 2]). So |b|² = m²|∇log u|² ≤ m²∂_slog u+m²n/(2s), and
 E|tb|² ≤ m t²E[∂_slog(u^m)]+mNz.
Integration by parts in s in ∫∂_s(k u^m)ds = 0 gives E[∂_slog(u^m)] = −E[∂_slog k] = E[3/(2s)−t²/(4s²)], so t²E[∂_slog(u^m)] = 3z−E[r²] ≤ 3z−z². Hence E|tb|² ≤ mz(N+3−z). Multiply by 1−q, m(1−q) = m−1. ∎

**Definition.** 𝒦 is the set of all (T,𝐃,𝐩,𝐒), 𝐃 symmetric, with (a)–(e), κ := −T−tr 𝐃. 𝒦 is bounded (by (a)–(c)).

**The normalized form.** Fix V ≠ 0, c = P/|F| ∈ (0,1), s̃ = |V|/|F|, and an orthonormal frame with e_1 = V/|V|. Multiply (2.2) by t and divide by P|F|^{q−1}. For s = λt, 0 ≤ λ ≤ 1, the result is a polynomial 𝓘_λ in the data (T,𝐃,𝐩,𝐒), and (2.2) shows
 𝓘_λ = (y−η)κ+λη𝐒+λ·(quadratic terms)−2λ²cη_2κ𝐒+λ²·(cubic terms in T,𝐃,𝐩), so λ𝓘_λ(T,𝐃,𝐩,𝐒) = 𝓘_1(λT,λ𝐃,λ𝐩,λ²𝐒), (3.1)
where Φ_P = |F|^{q−1}y(c), h = |F|^{q−1}η(c), h_2 = |F|^{q−2}η_2(c).

**Lemma 3.** *If (T,𝐃,𝐩,𝐒) ∈ 𝒦 and 0 < λ ≤ 1, then (λT,λ𝐃,λ𝐩,λ²𝐒) ∈ 𝒦.*
Proof. κ becomes λκ, z becomes z_λ = 1−λ+λz. (a) is clear. (b): N+λT−qλκ/(1−q) = λ(N+T−qκ/(1−q))+(1−λ)N ≥ 0. (c): the new matrix is λ𝓑+(1−λ)diag(1,m Id) ⪰ 0. (d): λκz_λ ≥ λ²κz ≥ (1−q)λ²|𝐩|². (e): the lower bound is clear. By (b) z ≤ N+1; so z_λ ≥ λz and N+3−z_λ = (1−λ)(N+2)+λ(N+3−z) ≥ λ(N+3−z), which gives the upper bound. ∎

**Consequence.** Suppose that there is δ > 0 with
 𝓘_1 ≥ δ(κ+c(T²+|𝐃|²+|𝐩|²)) on 𝒦 for all c ∈ (0,1) and all directions V/|V|. (3.2)
Then by (3.1) and Lemma 3 𝓘_λ ≥ δ(κ+λc(T²+|𝐃|²+|𝐩|²)), 0 < λ ≤ 1, and for all f as in [A4, Section 2], all (x,t) and 0 ≤ s ≤ t
 I_s ≥ δ(|F|^{q−1}Q+s|F|^{q−2}|DF|²). (3.3)
(For V = 0 and for s = 0 by continuity: (2.2) is continuous in V if the other data are kept, and Lemma 2 does not contain V.) So the condition in Proposition 10 is
 (3.2) for the pair (n,m). (3.4)

**Proof of Proposition 10.** Integrate Lemma 1 over the domain Ω = J×(ε,2) of [A4, Section 3]. On ∂′Ω all terms Φ, sX_0, sQh, s²Q²h_2, s²𝒩, sX, sY, s²Y_3 are ≤ C|F|^q, because the functions are homogeneous and s(|DF|+Q) ≤ C|F| [A4, Lemma 1(b)]; on the lower side s = 0. As in [A4, Proposition 4], (3.3) gives
 ∫∫_Ω(|F|^{1/m−1}Q+s|F|^{1/m−2}|DF|²)dxdt ≤ CB_ε.
This is [A4, (3.7)]. From here on the certificate is not used any more: [A4, Propositions 7 and 8, Section 7] give (a), (b), (c). ∎

---

## 4. The certificate for n = 3, m = 2

Now q = ½, N = 6. Put h = |F|^{−1/2}cη_1(c), and for the other functions Φ = |F|^{1/2}φ(c), Ψ = |F|^{−3/2}ψ(c), h_2 = |F|^{−3/2}η_2(c), a = |F|^{−3/2}a(c), b = |F|^{−7/2}b(c), g = |F|^{−5/2}g(c), with the polynomials χ(c) = Σ_{k≤6}χ_kc^k:

| | c⁰ | c¹ | c² | c³ | c⁴ | c⁵ | c⁶ |
|---|---|---|---|---|---|---|---|
| φ | 20 | 0.7345 | 5.0026 | 3.8373 | −9.8883 | 5.1535 | −0.5301 |
| ψ | −4.2324 | 4.3121 | −18.2513 | 20 | 3.2495 | −20 | 10.2618 |
| η_1 | 9.8686 | 19.9998 | −18.2408 | −19.9999 | 6.6363 | 19.9999 | −10.3983 |
| η_2 | 0.7054 | 1.4286 | −1.3029 | −1.4286 | 0.4741 | 1.4285 | −0.7427 |
| a | −2.8533 | −2.0824 | 1.9278 | 2.7868 | −2.7205 | −1.3177 | 1.9179 |
| b | 2.9783 | 0.2054 | 1.3515 | −0.2358 | −13.0774 | 19.9999 | −12.012 |
| g | −4.5321 | −0.0449 | 2.9044 | −3.0556 | −2.9312 | 1.3063 | 2.8528 |

and ℓ_0 = 17.9605−39.6947c+22.7573c²+13.7254c³−10.4684c⁴; y = ½cφ+(1−c²)φ′.

**Explicit form of 𝓘_1.** Let all functions be evaluated at |F| = 1, P = c, |V| = s̃; so for X = |F|^dχ(P/|F|) one has X_P = dcχ+(1−c²)χ′, X_ϱ = s̃(dχ−cχ′) (ϱ = |V|). With A, B, E, b_1 from [A4, (3.3)],
 𝓘_1 = (y−cη_1)κ+c{η_1𝐒+2η_2κ²−2η_2κ𝐒−κ(Th_P+p_1h_ϱ)+A(p_1²−𝐃_{11}T)+BΣ_{j≥2}(p_j²−𝐃_{jj}T)+EΣ_{j≥2}(p_j𝐃_{1j}−p_1𝐃_{jj})
  −b_1Σ_{j≥2}(𝐃_{11}𝐃_{jj}−𝐃_{1j}²)−ΨΣ_{i,j≥2}(𝐃_{ii}𝐃_{jj}−𝐃_{ij}²)+2𝒩+c𝒯+cκ²(Th_{2,P}+p_1h_{2,ϱ})},
where 𝒩 and 𝒯 are the expressions of Section 2 with V = s̃e_1 and (∂_tP,π,D) replaced by (T,𝐩,𝐃). This is (2.2) for s = t after the normalization.

**The multipliers.** In the frame e_1 = V/|V|, e_2, e_3 let u = (𝐃_{12},𝐃_{13}), v = (p_2,p_3), τ = 𝐃_{22}+𝐃_{33}, G = (𝐃_{ij})_{i,j=2,3}−½τ Id, ς = (T,𝐃_{11},p_1,τ), σ_0 = 𝐒−½|𝐩|², and
 K_2 = 6+T−κ, K_3 = κ(1−T)−½|𝐩|², K_5 = (1−T)(8+T)−𝐒.
On 𝒦 the numbers κ, 1−T, K_2, K_3, K_5, σ_0 are ≥ 0 and 𝓑 ⪰ 0 (Lemma 2; the indices of 𝓑 are 0,…,3). So the following symmetric matrices M_k, whose entries are polynomials of degree ≤ 3 in the data, are ⪰ 0 on 𝒦:
 M_1 = ς⊗ς, M_2 = Gram matrix of (u,v), M_3 = |G|²; M_4 = κ(1,ς)⊗(1,ς); M_5, M_6, M_7 = K_2M_1, K_2M_2, K_2M_3;
 M_8 = (E_k𝓑E_l^T), 10×10, with the row vectors E: ς_je_0, ς_je_1 (j = 1,…,4), (0,0,u), (0,0,v);
 M_9 = (tr(A_k𝓑A_l^T)), 9×9, with the 2×4 matrices A: u⊗e_0, u⊗e_1, v⊗e_0, v⊗e_1, ς_j(0|Id), (0|G);
 M_{10} = the same expression, 4×4, for the four linear maps ℝ⁴ → {symmetric 2×2 matrices with trace 0}: x ↦ (u⊗x″)_0, (v⊗x″)_0, x_0G, x_1G (x″ = (x_2,x_3), (·)_0 the symmetric part without trace);
 M_{11} = K_3(𝓑_{ij})_{i,j≤1}, M_{12} = K_2K_3, M_{13} = σ_0K_2, M_{14} = σ_0(1−T), M_{15} = κK_5.

**Lemma 4 (computer-assisted, exact arithmetic and ball arithmetic).** *There are functions Z_k(c), 1 ≤ k ≤ 15, on [0,1], whose values are positive definite symmetric matrices of the sizes of the M_k, such that for all c ∈ (0,1) and all real (T,𝐃,𝐩,𝐒)*
 𝓘_1 = (y−cη_1−cℓ_0)κ+cΣ_{k=1}^{15}⟨Z_k(c),M_k⟩ (4.1)
*(⟨A,B⟩ = tr(AB)). Moreover the smallest eigenvalues of all Z_k(c), and y−cη_1−cℓ_0, are ≥ δ_0 > 0 on [0,1].* (The Z_k are the corrected ones: the data file contains the entries with 9 decimals, and (4.1) holds exactly only after the small correction that is described in the proof.)
Proof. *Form of Z_k.* The reflection e_1 ↦ −e_1 changes the sign of s̃, p_1, u; so every entry of M_k is even or odd under (p_1,u) ↦ (−p_1,−u), and the coefficients of the odd monomials in 𝓘_1 contain the factor s̃, the others only s̃² = 1−c². Accordingly the entries of Z_k(c) are Z_{k,ij}(c)s̃^{ϵ_{ij}}, ϵ_{ij} ∈ {0,1}, where the Z_{k,ij} are polynomials with rational coefficients on each of the intervals [j/8,(j+1)/8], 0 ≤ j ≤ 7 (degree ≤ 11; no continuity at the end points is needed).
*Identity.* After division by the common factor s̃^{ϵ} both sides of (4.1) are, on each of the 8 intervals, polynomials in c and in the 11 variables T, 𝐃, 𝐩, σ_0. `code_A/cert32_verify.py` expands them exactly (rational numbers; 105 monomials in the data) and compares all coefficients. The polynomials Z_{k,ij} are stored in `code_A/cert32_data.json` with 9 decimals; the program first adds to 57 of the 160 entries the corrections (≤ 2·10^{−8}) that make (4.1) exact, by solving a linear system over ℚ.
*Positivity.* Let [c_0−h,c_0+h] be a small interval and s_1 ≥ (1−(c_0−h)²)^{1/2}. A matrix (Z_{ij}(c)s^{ϵ_{ij}}) with 0 ≤ s ≤ s_1 is a convex combination of the matrices with s_1 and −s_1, and these two are congruent by a diagonal matrix with entries ±1. So it is enough to consider s = s_1. With the Taylor expansion Z(c_0+u) = Σ_kZ^{(k)}u^k and an invertible lower triangular matrix Λ (an approximate inverse of the Cholesky factor of Z^{(0)}) the program shows, in ball arithmetic with 160 bits,
 |ΛZ^{(0)}Λ^T−Id|+Σ_{k≥1}h^k|ΛZ^{(k)}Λ^T| < 1 (Hilbert–Schmidt norms).
This proves positive definiteness on the interval. The interval [0,1] is covered by 3786 such intervals. In the same way y−cη_1−cℓ_0 > 0 is shown. As Z_k is continuous on each closed piece, compactness gives δ_0. ∎

**Proposition 11.** *(3.2) holds for (n,m) = (3,2).*
Proof. On 𝒦 all M_k ⪰ 0, so all terms in (4.1) are ≥ 0, and (4.1) gives
 𝓘_1 ≥ δ_0κ+cδ_0(tr M_1+tr M_2+tr M_3) = δ_0κ+cδ_0(T²+𝐃_{11}²+p_1²+τ²+|u|²+|v|²+|G|²) ≥ ½δ_0(κ+c(T²+|𝐃|²+|𝐩|²)),
since |𝐃|² = 𝐃_{11}²+2|u|²+½τ²+|G|². ∎

**Proof of Theorem 9.** Propositions 10 and 11. For m = 2: 2mp+p−2 = 5p−2, m−1+p′ = 1+p′, 2m = 4. ∎

**Ledger.** Lemmas 1–3, Proposition 10: [proved]. Lemma 4, Proposition 11, Theorem 9: [proved], computer-assisted. Not audited. Used: [A4, Lemmas 1–3, Section 3, Propositions 7, 8, Section 7], [A5, (2.4), (2.5)], and [A] through [A4].

---

## 5. Remarks

1. *How the certificate was found.* A semidefinite programme for the coefficients of the seven polynomials and for the matrices Z_k at 15 values of c; the analytic centres at 112 values of c were then interpolated. The essential new multiplier in comparison with simpler attempts is M_{11} = K_3·(𝓑_{ij}).
2. *Independent tests* (`code_A/cert32_test.py`, floating point): the identity of Lemma 1 for a random periodic U; (4.1) against the coordinate-free formula (2.2) (relative error 10^{−8}); for 600 random functions f (sums of Gaussians) and random V the smallest quotient of the two sides of (3.3) for s = t was 0.25.
3. *Other pairs* [numerical]. With the same functionals and multipliers of degree ≤ 3 no certificate was found for (n,m) = (4,2), (5,2) and (2,3). For (2,3) even the linear programme with sampled data has no solution. The remark on n = 4, 5, 7 in [A4, Section 9] rests on random samples only and is not reliable (see `erratum_A4.md`).

## 6. What stays open

(M2), p < 2, mp < 2+p′, families that are not porous: n = 2, m ≥ 3; n = 3, m ≥ 3; n ≥ 4, m ≥ 2. By [A5, Theorem 7] only big jumps of σ are an obstacle.

## 7. The steps an auditor should attack first

1. Lemma 2(c), (d), (e): Cauchy–Schwarz with r^{1/2} and (2s)^{1/2}b; the integration by parts for the upper bound of 𝐒.
2. (2.2): signs of the terms with h, h_2; the formula (2.1) for 𝒯.
3. (3.1) and Lemma 3: here the positivity for all 0 ≤ s ≤ t is reduced to s = t (𝐒 scales with λ²).
4. M_k ⪰ 0 on 𝒦 for k = 8–11: they are Gram matrices of the form (tr(A_k𝓑A_l^T)) with 𝓑 ⪰ 0.
5. Lemma 4: an independent program for (4.1), for instance at random rational points (T,𝐃,𝐩,𝐒), c, and an independent check of positivity. The structural coefficients in the program are products of the polynomials in the table with the operators 𝓟_d, 𝓡_d of [A4, (4.1)].
6. That [A4, Propositions 7, 8, Section 7] use only (3.7), (3.6) of [A4] and Lemma 1.

## 8. Literature

* A. K. Lerner, *A characterization of the weighted weak type Coifman–Fefferman and Fefferman–Stein inequalities*, Math. Ann. 378 (2020), 425–446, arXiv:1910.07245, Lemma 2.4: for m = 1, ‖f‖_{L log L,Q}|Q| ≤ C(Σ_j∫_{3Q}|R_j(fχ_Q)|dx+∫_Qf dx) for f ≥ 0 on Q (a local form of the theorem of Stein, Studia Math. 32 (1969), with all Riesz transforms).

[A], [A4], [A5] of this folder (md5 of [A4]: 2f073ecb34863606d61ea7bc2b927392, of [A5]: 5a517ae309fca61ad262e8c5000c6013) and the sources given there. Ball arithmetic: F. Johansson, *Arb: efficient arbitrary-precision midpoint-radius interval arithmetic*, IEEE Trans. Comput. 66 (2017).
