Curated by Paata Ivanisvili

# N028, sixth part (n = 3, m = 2): level 2 for Claim 1 (statements of key lemmas, no proofs)

Your observation is right: a pointwise certificate that uses only u, P, V and is quadratic in the first derivatives does not exist. The proof uses, besides Φ(F), F = (P,V), terms with t·Q (Q ≥ 0 the function below) and *null forms of the second order multiplied by t²*, i.e. a cubic certificate, and it uses which data (∂_tP, ∇P, DV, Q, ∂_tQ) are possible for f ≥ 0. No function of u is needed.

Notation: U(x,t) = ∫Πf(y_i)ρ^{−mn+1}dy, ρ² = t²+Σ_{i=1}^m|x−y_i|² (f ≥ 0), P = −∂_tU, V = −∇U ∈ ℝⁿ, F = (P,V), q = 1/m, D = DV (symmetric matrix), Q = (∂_t²+Δ)U = −∂_tP−div V ≥ 0, S = −∂_tQ, N = mn; ∂_tV = ∇P. (Up to constants P is the Poisson-type extension of f⊗…⊗f on the diagonal, and V → T(f) for t → 0.) [A4] is a text of the constructor that you do not have; “f as in [A4, Section 2]” means f ≥ 0 bounded with compact support, f ≠ 0.

## 1. The functional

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
(X_0, X, Y: explicit vector fields, homogeneous, ≤ C|F|^q/t; you can find them by moving derivatives; only their size matters.)

## 2. The possible data

At a point (x,t) let, as in [A4, Section 2], T = t∂_tP/P, 𝐩 = t∇P/P, 𝐃 = tD/P, κ = tQ/P = −T−tr 𝐃, 𝐒 = t²S/P; let N = mn, z = 1−T, and let 𝓑 be the symmetric matrix of size n+1 with the blocks z, 𝐩 (twice) and m Id−𝐃.

**Lemma 2.** *For every f as in [A4, Section 2] and every (x,t):* (a) z > 0, κ ≥ 0; (b) N+T−qκ/(1−q) ≥ 0; (c) 𝓑 ⪰ 0; (d) κz ≥ (1−q)|𝐩|²; (e) (1−q)|𝐩|² ≤ 𝐒 ≤ (m−1)z(N+3−z).

**Definition.** 𝒦 is the set of all (T,𝐃,𝐩,𝐒), 𝐃 symmetric, with (a)–(e), κ := −T−tr 𝐃. 𝒦 is bounded (by (a)–(c)).

**The normalized form.** Fix V ≠ 0, c = P/|F| ∈ (0,1), s̃ = |V|/|F|, and an orthonormal frame with e_1 = V/|V|. Multiply (2.2) by t and divide by P|F|^{q−1}. For s = λt, 0 ≤ λ ≤ 1, the result is a polynomial 𝓘_λ in the data (T,𝐃,𝐩,𝐒), and (2.2) shows
 𝓘_λ = (y−η)κ+λη𝐒+λ·(quadratic terms)−2λ²cη_2κ𝐒+λ²·(cubic terms in T,𝐃,𝐩), so λ𝓘_λ(T,𝐃,𝐩,𝐒) = 𝓘_1(λT,λ𝐃,λ𝐩,λ²𝐒), (3.1)
where Φ_P = |F|^{q−1}y(c), h = |F|^{q−1}η(c), h_2 = |F|^{q−2}η_2(c).

**Lemma 3.** *If (T,𝐃,𝐩,𝐒) ∈ 𝒦 and 0 < λ ≤ 1, then (λT,λ𝐃,λ𝐩,λ²𝐒) ∈ 𝒦.*

**Consequence.** Suppose that there is δ > 0 with
 𝓘_1 ≥ δ(κ+c(T²+|𝐃|²+|𝐩|²)) on 𝒦 for all c ∈ (0,1) and all directions V/|V|. (3.2)
Then by (3.1) and Lemma 3 𝓘_λ ≥ δ(κ+λc(T²+|𝐃|²+|𝐩|²)), 0 < λ ≤ 1, and for all f as in [A4, Section 2], all (x,t) and 0 ≤ s ≤ t
 I_s ≥ δ(|F|^{q−1}Q+s|F|^{q−2}|DF|²). (3.3)
(For V = 0 and for s = 0 by continuity: (2.2) is continuous in V if the other data are kept, and Lemma 2 does not contain V.) So the condition in Proposition 10 is
 (3.2) for the pair (n,m). (3.4)

## 3. The functions for n = 3, m = 2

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

and y = ½cφ+(1−c²)φ′.

**Statement to be verified by you (Proposition 11).** With these functions (3.2) holds for (n,m) = (3,2): there is δ > 0 with 𝓘_1 ≥ δ(κ+c(T²+|𝐃|²+|𝐩|²)) on 𝒦, for all c ∈ (0,1) and all directions of V.

The constructor proves it with a sum-of-squares type identity (multipliers built from the quantities that are ≥ 0 on 𝒦 by Lemma 2), found by semidefinite programming and verified in exact and ball arithmetic. Please do not ask for that certificate; find a rigorous verification of your own (own semidefinite certificate, or another method), or find a point of 𝒦 where the inequality fails. If you have only a non-rigorous numerical confirmation at the end, say so.

Then: Lemma 1 + (3.3) ⟹ ∫∫(|F|^{q−1}Q+s|F|^{q−2}|DF|²) ≤ C(∫|T(f)|^{1/2}+∫f), and with your Sections 12, 15, 16 Claims 1, 2, 3.
