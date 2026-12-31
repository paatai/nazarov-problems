Curated by Paata Ivanisvili

# N017, Part B9: one Riesz transform, p = 2, all pairs of measures: the two LOCAL tests on 1_R and (x_i−c)1_R alone characterize boundedness

Constructor A. Wednesday 30 December 2026. (The number of this part has nothing to do with "Theorem B9" of Part B3.) [B3] = `constructor_B3_v2.md` (Theorem B9 and its proof), [B7] = `constructor_B7_v2.md` (Theorem B18), *Second version* with the corrections of the two hostile audits (wording, credit, text for the sheet; the proof is unchanged). [S] = `targets/two-weight-general-kernels/constructor_S.md` (Lemmas 1-3).

## B9.0. Claim

k(x,y) = (x₁−y₁)K(x,y) as in [B3], Theorem B8: K > 0 on {x ≠ y}, (K) of [B3], and K(x,y) ≥ c₀|x−y|^{−N}, N = n+1; for K = |x−y|^{−n−1} this is the kernel of the Riesz transform R₁. T_{a,b} = the smooth truncations with the kernels χ(|x−y|/a)χ(b/|x−y|)k(x,y), χ ∈ C^∞ non-decreasing, χ = 0 on [0,1], χ = 1 on [2,∞). σ, w are ANY locally finite positive measures on ℝⁿ; common point masses are allowed. *Local tests:* 𝒯_{loc} is the best constant such that for all cubes R, α, β ∈ ℝ, q(x) = α+βx₁, and all 0 < a < b
  ‖1_RT_{a,b}(1_Rq)‖_{L²(w)} ≤ 𝒯_{loc}‖1_Rq‖_{L²(σ)}, ‖1_RT*_{a,b}(1_Rq)‖_{L²(σ)} ≤ 𝒯_{loc}‖1_Rq‖_{L²(w)}. (0.1)

> **Theorem B20.** sup_{0<a<b}‖T_{a,b}‖_{L²(σ)→L²(w)} and 𝒯_{loc} are comparable; the constants depend only on n, c₀ and the constants in (K).

So for one Riesz transform it is necessary and sufficient to test, for every cube R, the two functions 1_R and (x_i−c)1_R, where c is the mean of x_i on R with respect to σ in the test of T_{a,b} and with respect to w in the test of T*_{a,b}, and to measure the output on R only. (With another c the two tests need not control the function (x_i−m)1_R, m the mean, whose norm can be much smaller.) No replacement of the A₂ condition has to be assumed. For n ≥ 2 the second function cannot be omitted (`constructor_B4.md`, Proposition B11). This improves Theorem B8 of [B3] (global tests) and Theorem B18 of [B7] (local tests and the constant 𝒜_P).

The proof has two steps: the size condition on one scale follows from the local tests by the positivity of K (B9.1), and the proof of [B3] needs the size condition on one scale only (B9.2).

## B9.1. The size condition on one scale

Let 𝒜₁ be the best constant in
  ∫_G∫_G(x₁−y₁)²dσ(y)dw(x) ≤ 𝒜₁²ℓ(G)^{2N} for all cubes G. (1.1)

**Lemma 1.** *𝒜₁ ≤ C𝒯_{loc}.*
*Proof.* Let G be a cube, q₁, q₂ (or only q₁) a real orthonormal basis of the space of the functions 1_G(α+βy₁) in L²(σ), 0 < a < 1, b ≥ 2√nℓ(G); so k_{a,b}(x,y) = χ(|x−y|/a)k(x,y) on G×G. For x ∈ G let L_x(y) = x₁−y₁, Φ(x)² = ∫_GL_x²dσ. If Φ(x) > 0, then
  Σ_j|T_{a,b}(1_Gq_j)(x)|² ≥ |T_{a,b}(1_GL_x)(x)|²/Φ(x)², T_{a,b}(1_GL_x)(x) = ∫_Gχ(|x−y|/a)(x₁−y₁)²K(x,y)dσ(y) ≥ c₀(√nℓ(G))^{−N}∫_Gχ(|x−y|/a)(x₁−y₁)²dσ(y).
Integrate over x ∈ G with respect to w; the left side gives ≤ 2𝒯_{loc}² by (0.1). As a → 0 the last integral increases to Φ(x)². So c₀²(√nℓ(G))^{−2N}∫_GΦ²dw ≤ 2𝒯_{loc}². ∎

*Source.* The same idea is used in the proof of Lemma 2.1, Step 1, of Li, Shen, Volberg and Wick (arXiv:2612.32079) for the vector of the Riesz transforms. As there, already the two tests on 1_G are enough: with c the σ-mean of x₁ on G, ∫_G∫_G(x₁−y₁)k_{a,b}dσdw = ∫_G(x₁−c)T_{a,b}1_Gdw−∫_G(y₁−c)T*_{a,b}1_Gdσ ≤ √2𝒯_{loc}(∫_G∫_G(x₁−y₁)²dσdw)^{1/2}.

(The point is that for the fixed point x the function y ↦ x₁−y₁ itself is an admissible test function, and that T is positive on it. One of the two tests in (0.1) is enough here.)

## B9.2. Theorem B9 of [B3] with 𝒜₁ in place of 𝒜

> **Proposition 2.** *Theorem B9 of [B3] remains true if 𝒜 is replaced by 𝒜₁, and also if in addition 𝒯, 𝒯* are replaced by the local tests:* ‖T‖ ≤ C(𝒜₁+𝒯^ℓ+𝒯^{ℓ*}).

*Proof.* In [B3] the constant 𝒜 is used in the form (A) of B3.1, which is (1.1), with one exception: (4.1), where the tail of 𝒜 enters. (The other places are: 1.1, ‖T‖ < ∞; 2.2 (I) and 2.3; 4.2 (b); 6.1; 6.4, w(P)𝔢(P) ≤ Cℓ(P)^{2N}, c_{P,P′} ≤ Cσ(P∖P′); 7.1 (a), (b); Lemma 7.1, second alternative in Case 1; and the comparison of T_{a,b} with T_{(a,b)} in B3.0. All these are estimates for the pairs of points of one cube, or of two cubes that lie in one larger cube, by (A); in the second case the loss ℓ(G)^{2N} is compensated by the decay of the kernel in 1.1, by the factor 2^{−q} from the cancellation in 2.2 (I) and 2.3, and by θ in B3.0.) We change the exponent in the averages of Section B3.4. Let N″ = N+1 and
  m̂_P = Σ_{A∈𝒟,A⊇P}2^{−2N″d(P,A)}Σ(A), g_P = m̂_P^{−1}Σ_{P⊆A⊆S₀}2^{−2N″d(P,A)}Σ(A)φ_A.
– *(4.1):* by (A), tr(w^{(2)}(P)m̂_P) = Σ_{A⊇P}2^{−2N″d(P,A)}∫_P∫_A(x₁−y₁)²dσdw ≤ CΣ_{d≥0}2^{−2N″d+2Nd}ℓ(P)^{2N} ≤ Cℓ(P)^{2N}.
– *(F1), (F2), (F3)* are Lemmas 1, 2, 3 of [S] with the weights 4^{−N″} in place of 4^{−n}; the exponent 2n+1 in Lemma 2 becomes 2N″+1. Their proofs use only that 2ⁿ4^{−N″} ≤ 1, and that 2N″+1 > 2N″.
– *Lemma 4.1:* m̂_C = Σ_{t=1}^{i′}2^{−2N″(i′−t)}Σ(C_t)+2^{−2N″i′}m̂_P, and C_t contains 2^{n(i′−t)} cubes C, so ΣN_C ≤ 3m̂_P as before.
– *(4.4):* the Cauchy–Schwarz inequality with the weights 2^{−d(S,P)} gives the factor 2^{−(2N₁−1)d(S,P)}, and 2N₁−1 ≥ 2N+3 = 2N″+1, because N₁ ≥ N+2 ([B3], 1.3). So (4.4) holds with 2N″+1 in place of 2N+1, and its right side is ≤ CK2^{−2N₁i}m̂_S[c].
Nothing else in 4.2 depends on the exponent. So Theorem 3.1 for m = D holds under (A). Sections B3.5-B3.7 do not contain m̂_P. This proves the first claim. The second one is the proof of Theorem B18 in [B7], B7.4, where 𝒜 is used only through (A). ∎

*Proof of Theorem B20.* 𝒯_{loc} ≤ sup‖T_{a,b}‖ is trivial. Let 𝒯_{loc} < ∞. By Lemma 1 𝒜₁ ≤ C𝒯_{loc}. As in [B3], B3.0, ‖T_{a,b}−T_{(a,b)}‖ ≤ C𝒜₁ (only (1.1) is used), so the local tests hold for T_{(a,b)} with the constant C𝒯_{loc}, and Proposition 2 gives ‖T_{(a,b)}‖ ≤ C𝒯_{loc}, ‖T_{a,b}‖ ≤ C𝒯_{loc}. ∎

*Corollary.* 𝒜_P ≤ C𝒯_{loc} for the constant 𝒜_P of [B7] (with tails), by Theorem B20 and [B], Theorem B1 (ii). *Remark.* The theorem holds for the sharp truncations 1_{a<|x−y|<b}k(x,y) as well: only 0 ≤ cut-off ≤ 1 is used in the comparison with T_{(a,b)}, and monotone convergence in Lemma 1.

## B9.3. Text for the sheet (LaTeX; a new part of Theorem `t:oneR`, after (iii); wording of the auditor)

```latex
\item[(iv)] Let $d=1$, $\Omega_1(x)=x_i$, $\Omega'\in C^\infty(S^{n-1})$ and $\Omega'>0$; for $\Omega'=1$ this is the $i$-th Riesz transform. Then $N$ is comparable with the least constant $C$ such that for all $0<a<b<\infty$, all cubes $Q$ and all $q(x)=\alpha+\beta x_i$, $\alpha,\beta\in\R$,
\[
\|\mathbf 1_QT_{a,b}(q\mathbf 1_Q)\|_{L^2(w)}\le C\|q\mathbf 1_Q\|_{L^2(\sigma)}\quad\text{and}\quad \|\mathbf 1_QT'_{a,b}(q\mathbf 1_Q)\|_{L^2(\sigma)}\le C\|q\mathbf 1_Q\|_{L^2(w)};
\]
the constants depend only on $n$ and $\Omega'$. So two functions for each cube are enough, $\mathbf 1_Q$ and $(x_i-c)\mathbf 1_Q$, where $c$ is the mean of $x_i$ on $Q$ with respect to $\sigma$ (for $T_{a,b}$) or $w$ (for $T'_{a,b}$), and the output has to be measured on $Q$ only. For $n\ge2$ the functions $\mathbf 1_Q$ alone are not enough, by (iii). The condition in (ii) follows from these tests.
```

## B9.4. Ledger, points to attack

| Claim | Status | Rests on |
|---|---|---|
| Lemma 1 (one-scale size from one local test) | proved | – |
| Proposition 2, Theorem B20 | proved | [B3] (Theorem B9, corrected version), [B7] (B7.4), [S], Lemmas 1-3 |

*Points to attack.* (1) The list of the places where [B3] uses 𝒜. (2) (F2) with the exponent 2N″+1 and (4.4): N₁ ≥ N+2. (3) Lemma 1: q_j depends on G only, L_x on x; the inequality is Bessel's inequality in the two-dimensional space of the functions 1_G(α+βy₁).
