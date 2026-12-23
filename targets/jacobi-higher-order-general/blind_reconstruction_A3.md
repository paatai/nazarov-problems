Curated by Paata Ivanisvili

# Blind reconstruction A3: arbitrary multiplicities for α ∈ ℓ⁶ (circle) and dj ∈ ℓ⁶ (line) (target `jacobi-higher-order-general`, problem N149), level 1

- Statements: `blind_statements_A3.md`, md5 d2716f8dd14e53e27105ecb329c7144a. Read besides, as allowed: `blind_statements_A2.md` and my own report `blind_reconstruction_A2.md` (md5 2e26dcea48d19457d7b74e595d439a8a), quoted as [R2]. No other file of the folder was opened, and no hints were used. The sheet N149 was not opened for this task; I had read it for [R2].
- First version: 12:07 PT, 22 December 2026 (all proofs). FINAL VERSION: 12:15 PT; since the first version some steps were written out, and Sections 10 and 11 were added.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem E | VALID, own complete proof (Sections 2–5; it uses four facts from [R2], listed in 2.2) |
| Theorem F | VALID, own complete proof (Sections 6, 7), for every admissible R |
| Sharpness of α ∈ ℓ⁶ in Theorem E | VALID, own proof (Section 8), for every 0 < c_0 < ½; the theorem of the sheet is not used |
| Lemma (energy inequality) | VALID, short proof by an explicit identity (Section 9); it gives the larger lower bound 0.28∫\|q'''\|²+5∫\|q\|⁸ |

No statement needs a correction.

*Route.* The functional H(α) = ∫W log|a|² is a sum of local terms with the expansion H = H_2+H_4+O(‖α‖_6^6). So for α ∈ ℓ⁶ only the quadratic and the quartic part matter. The symbol of H_4 is explicit. At a resonant tuple of critical points it vanishes to an order that is high enough to be absorbed by the quadratic part and the ℓ⁶ norm; the only exception are four equal points of multiplicity 1, and there it is positive. This gives two-sided bounds for H. On the line, x = G(α)+r, where G is the two-sided Geronimus map, α has only frequencies near Ω, and r has none there. The mixed terms between α and r of degree 1 and 2 in α are controlled by the Geronimus identity, the terms of degree ≥ 3 by ‖α‖_6³‖r‖_2. The quadratic part of G gives the correction Q.

## 2. Preliminaries

**2.1. Conventions.** ‖·‖_p is the norm of ℓ^p(ℤ), α̂(φ) = Σα_ne^{iφn}, so S has the multiplier e^{−iφ}, and α_n = e^{−iθ_kn} is the wave with (S−w_k)α = 0. Multipliers with C^∞ symbols have ℓ¹ kernels and are bounded on all ℓ^p. *Weight* means a trigonometric polynomial W ≥ 0 with the zeros θ_1,…,θ_K of the orders 2m_k, m_k ∈ ℕ arbitrary. In (i) a weight may be replaced by a comparable one, because log⁺w is integrable.

**2.2. What is used from [R2].** The proofs of the following facts in [R2] do not use the assumption m_k ≤ 2 of [R2].

(A) ([R2], 2.2) For a finitely supported α on ℤ with |α_n| < 1 there is a sum of local terms H(α) = H_W(α) = Σ_nh(α_n,…,α_{n+M}), M = deg W, with H(α) = ∫W log|a|²dθ/2π ≥ 0, where a is the diagonal entry of the product of the normalized transfer matrices (|a| ≥ 1). For ‖α‖_∞ ≤ ½

(2.1) H(α) = H_2(α)+H_4(α)+H_{≥6}(α), H_2(α) = ⟨Wα,α⟩ := ∫W|α̂|²dφ/2π, |H_{≥6}(α)| ≤ C‖α‖_6^6.

Here H_4 is a sum of translates of a form of finite range with two factors α and two factors ᾱ, and H_{≥6} is a sum of translates of an analytic function of finitely many α_n, ᾱ_n that vanishes to the order 6 at 0. H and (2.1) extend to α ∈ ℓ²(ℤ), ‖α‖_∞ ≤ ½.

(B) ([R2], Lemma 1) Let α_n → 0, n_0 ≥ 0, α^{(N)} = α on [n_0,N) and 0 elsewhere. Then ∫W log w dθ/2π > −∞ if and only if sup_NH(α^{(N)}) < ∞.

(C) ([R2], Lemma 3) H_4(α) = ∫κ_4 \overline{α̂(φ_a)α̂(φ_b)}α̂(φ_c)α̂(φ_d) over {φ_a+φ_b ≡ φ_c+φ_d mod 2π}, where with u = φ_c−φ_a ≡ φ_b−φ_d, v = φ_c−φ_b ≡ φ_a−φ_d

(2.2) κ_4 = ⅛{[W(φ_c)+W(φ_d)−W(φ_a)−W(φ_b)]cot(u/2)cot(v/2)+Σ_{i=a,b,c,d}W(φ_i)}.

(D) ([R2], Lemma 2) Let 𝓗(x) = Σ_jk_j(x_j,…,x_{j+M}), k_j real-analytic near 0, k_j(0) = 0, k_j dependent only on the parity of j, and 𝓗(x) ≥ 0 for all finitely supported x with small sup norm. Then 𝓗(x+ρ) ≤ 2𝓗(x)+C‖ρ‖_2² for finitely supported x, ρ with small sup norms.

**2.3. Multilinear forms.** Fix δ_0 > 0 small. For y with ŷ supported in |φ−θ_k| ≤ 2δ_0 let ∂y be the sequence with the transform (φ−θ_k)ŷ(φ). For a smooth function σ on the resonance set let T_σ(y_1,y_2,y_3,y_4) = ∫σ \overline{ŷ_1(φ_a)ŷ_2(φ_b)}ŷ_3(φ_c)ŷ_4(φ_d). Then

(a) |T_σ(y)| ≤ C_σ∏‖y_i‖_{p_i} if Σ1/p_i ≥ 1 (absolutely summable kernel, Hölder, ℓ^p ⊂ ℓ^q for p ≤ q).

(b) Let ŷ_i be supported within 2δ_0 of a critical point θ_{k_i}. If the tuple (θ_{k_i}) is not resonant, then T_σ(y) = 0 (δ_0 small). If it is resonant and σ is of order j there (in the deviations x_i = φ_i−θ_{k_i}), then by Taylor's formula T_σ(y) is a finite sum of terms T_{σ′}(∂^{j_1}y_1,…,∂^{j_4}y_4), Σj_i = j, σ′ smooth.

(c) ‖∂^{i+j}y‖_p ≤ C‖∂^iy‖_p for i, j ≥ 0, 1 ≤ p ≤ ∞.

**Lemma 1 (interpolation).** *Let m ≥ 1, 0 ≤ i ≤ m, 1/p_i = 1/6+i/(3m). For ζ ∈ ℓ²(ℤ), Δζ_n = ζ_{n+1}−ζ_n: ‖Δ^iζ‖_{p_i} ≤ C_m‖ζ‖_6^{1−i/m}‖Δ^mζ‖_2^{i/m}. The same is true for ∂^iy, ∂^my, y in place of Δ^iζ, Δ^mζ, ζ if y ∈ ℓ² and ŷ is supported in |φ−θ_k| ≤ 2δ_0.*

*Proof.* p_0 = 6, p_m = 2, and 1/p_i is affine in i. Let N_i = ‖Δ^iζ‖_{p_i}. *Claim:* N_i² ≤ CN_{i−1}N_{i+1} for 1 ≤ i ≤ m−1. Put a = Δ^{i−1}ζ, p = p_i > 2, g_n = |Δa_n|^{p−2}\overline{Δa_n}. Then Σ|Δa_n|^p = Σa_n(g_{n−1}−g_n), and |g_{n−1}−g_n| ≤ (p−1)max(|Δa_{n−1}|,|Δa_n|)^{p−2}|Δ²a_{n−1}|. Hölder's inequality with the exponents p_{i−1}, p/(p−2), p_{i+1} (as 1/p_{i−1}+1/p_{i+1} = 2/p) gives N_i^p ≤ CN_{i−1}N_i^{p−2}N_{i+1}; all norms are finite, since ζ ∈ ℓ². This is the claim. So L_i = log N_i−½i(m−i)log C is a convex function of i (if ζ ≠ 0, then no N_i is 0), and L_i ≤ (1−i/m)L_0+(i/m)L_m. For y apply this to ζ_n = e^{iθ_kn}y_n: |Δ^iζ| = |(S−w_k)^iy|, and on the sequences y the multipliers ∂^i and (S−w_k)^i differ by an invertible smooth factor. ∎

## 3. The quartic symbol at resonant tuples

**Lemma 2.** *Let (θ_{k_a},θ_{k_b};θ_{k_c},θ_{k_d}) be a resonant tuple of critical points, x_i = φ_i−θ_{k_i}, m_i = m_{k_i}. Then exactly one of the following cases holds; σ stands for smooth functions near the tuple.*

*(Q1) {k_a,k_b} ∩ {k_c,k_d} = ∅. Then κ_4 = Σ_ix_i^{2m_i}σ_i.*

*(Q2) {k_a,k_b} = {k_c,k_d} = {k,l}, k ≠ l, say k_a = k_c = k, k_b = k_d = l. Then κ_4 = Σ_ix_i^{2m_i}σ_i+f_k(x_a,x_c)σ+f_l(x_b,x_d)σ, f_k smooth of order 2m_k−1, f_l smooth of order 2m_l−1.*

*(Q3) All four indices are equal to k, m = m_k. If m ≥ 2, then κ_4 is of order 2m−2. If m = 1, then κ_4 = ½W″(θ_k) > 0 at the tuple.*

*Proof.* If k_a = k_c, then the resonance gives θ_{k_b} ≡ θ_{k_d}, so k_b = k_d, and similarly for the other coincidences. So the three cases are exhaustive. (Q1): u, v ≢ 0 at the tuple, the cotangents are smooth, and W(φ_i) = x_i^{2m_i}σ. (Q2): u = x_c−x_a = x_b−x_d, and v ≢ 0 at the tuple. The function f_k = [W(φ_c)−W(φ_a)]cot((φ_c−φ_a)/2) of (x_a,x_c) is smooth, since the bracket vanishes for x_a = x_c, and its order is 2m_k−1, since the bracket has the order 2m_k. In the same way f_l = −[W(φ_d)−W(φ_b)]cot((φ_d−φ_b)/2), because u = −(φ_d−φ_b). Insert this in (2.2). (Q3): the bracket in (2.2) is of order 2m and vanishes for u = 0 and for v = 0 (then {x_a,x_b} = {x_c,x_d}); u and v are independent linear functions on the resonance set; so the bracket is uv times a smooth function, which has the order 2m−2. If m = 1, the leading part of the bracket is ½W″(θ_k)(x_c²+x_d²−x_a²−x_b²) = W″(θ_k)uv, and ⅛·W″·uv·4/(uv) = ½W″. ∎

## 4. Expansion of H

**Proposition 3.** *Let δ_0 be small (dependent on W). Let α = Σ_kβ_k+v ∈ ℓ²(ℤ), β̂_k supported in |φ−θ_k| ≤ 2δ_0, the sup norms of α, β_k, v at most δ ≤ ½ and their ℓ⁶ norms at most Λ. Put D² = Σ_k‖∂^{m_k}β_k‖_2². Then for every ε > 0*

|H(α)−⟨Wα,α⟩−Σ_{k: m_k=1}½W″(θ_k)‖β_k‖_4^4| ≤ ε(D²+‖v‖_2²)+Cδ²‖v‖_2²+C(ε,Λ),

*where C depends only on W and δ_0, and C(ε,Λ) on W, δ_0, ε, Λ.*

*Proof.* By (2.1) |H_{≥6}(α)| ≤ CΛ⁶. Expand H_4(Σβ_k+v). *Terms with at least two factors v:* at most Cδ²‖v‖_2². *Terms with one factor v:* by 2.3(a) at most C‖v‖_2Λ³ ≤ ε‖v‖_2²+C_εΛ⁶. *Terms with four factors β:* only resonant tuples count. We use Lemma 2 and 2.3(b).

(1) A term with ∂^{j}β_k, j ≥ m_k, at one place and any derivatives at the three other places is at most C‖∂^{m_k}β_k‖_2Λ³ ≤ εD²+C_εΛ⁶, by 2.3(a) with the exponents 2, 6, 6, 6 and by 2.3(c). This settles (Q1), and also (Q2): in f_k the derivatives are ∂^iβ_k, ∂^{2m_k−1−i}β_k, and one of the numbers i, 2m_k−1−i is at least m_k. It settles the error terms in (Q3) for m_k = 1 (one derivative); the value ½W″(θ_k) at the tuple gives exactly ½W″(θ_k)‖β_k‖_4^4.

(2) (Q3) with m = m_k ≥ 2: the derivatives at the four places are i_1,…,i_4 with Σi_j = 2m−2. If one of them is ≥ m, use (1). Otherwise use the exponents p_{i_j} of Lemma 1: Σ_j1/p_{i_j} = 2/3+(2m−2)/(3m) = 4/3−2/(3m) ≥ 1. So the term is at most

C∏_j‖∂^{i_j}β_k‖_{p_{i_j}} ≤ C‖∂^mβ_k‖_2^{2−2/m}‖β_k‖_6^{2+2/m} ≤ ε‖∂^mβ_k‖_2²+C_εΛ^{2m+2}.

The number of terms depends only on W; so after a change of ε the proposition follows. ∎

**Proposition 4.** *Let P_k be the multiplier with a smooth symbol 0 ≤ P_k ≤ 1 that is 1 for |φ−θ_k| ≤ δ_0 and 0 for |φ−θ_k| ≥ 2δ_0. There are δ > 0 and 0 < c < C, dependent on W only, and C(Λ), such that for α ∈ ℓ²(ℤ), ‖α‖_∞ ≤ δ, ‖α‖_6 ≤ Λ, β_k = P_kα, v = α−Σβ_k,*

c𝓔(α)−C(Λ) ≤ H(α) ≤ C𝓔(α)+C(Λ), 𝓔(α) = Σ_k‖∂^{m_k}β_k‖_2²+Σ_{m_k=1}‖β_k‖_4^4+‖v‖_2².

*Proof.* β̂_k and v̂ are nonnegative multiples of α̂, and the supports of the β̂_k are disjoint. So Σ|β̂_k|²+|v̂|² ≤ |α̂|² ≤ (K+1)(Σ|β̂_k|²+|v̂|²). W is comparable to |φ−θ_k|^{2m_k} on the support of β̂_k, and to 1 on the support of v̂. Hence ⟨Wα,α⟩ is comparable to D²+‖v‖_2². The sup norms and ℓ⁶ norms of β_k, v are at most C times those of α. Apply Proposition 3 with a small fixed ε, and then choose δ small. ∎

## 5. Proof of Theorem E

W = ∏(1−cos(θ−θ_k))^{m_k} is a weight. α ∈ ℓ⁶, so α_n → 0. Let b = ∏_k(z−w_k)^{m_k}, b_{≥2} = ∏_{m_k≥2}(z−w_k)^{m_k}, b_k = b/(z−w_k)^{m_k}.

*(iii) ⟹ (ii).* b(S)β^{(k)} ∈ ℓ² for all k. b_{≥2}(S)β^{(k)} is in ℓ² if m_k ≥ 2, and in ℓ⁴ if m_k = 1.

*(ii) ⟹ (iii).* The polynomials b_k have no common zero. So Σ_kc_kb_k = 1 with polynomials c_k. Let β^{(k)} = c_k(S)b_k(S)α. Then Σβ^{(k)} = α, β^{(k)} ∈ ℓ⁶, and (S−w_k)^{m_k}β^{(k)} = c_k(S)b(S)α ∈ ℓ². If m_k ≥ 2, then ℓ⁶ ⊂ ℓ^{2m_k+2}. If m_k = 1, then b_k is divisible by b_{≥2}, so β^{(k)} ∈ ℓ⁴.

*(i) ⟹ (iii).* Let n_0 be such that |α_n| ≤ δ for n ≥ n_0. By (B) and Proposition 4 with Λ = ‖α‖_6 the numbers 𝓔(α^{(N)}) are bounded. P_kα^{(N)} → β_k := P_k(α1_{[n_0,∞)}) pointwise for N → ∞, since the kernels are in ℓ¹. By Fatou's lemma ∂^{m_k}β_k ∈ ℓ², β_k ∈ ℓ⁴ if m_k = 1, and v = α1_{[n_0,∞)}−Σβ_k ∈ ℓ². Moreover β_k ∈ ℓ⁶ ⊂ ℓ^{2m_k+2} if m_k ≥ 2. Restrict to n ≥ 0 and add the restriction of v and the finite sequence α1_{[0,n_0)} to β_1. This gives (iii).

*(iii) ⟹ (i).* Let n_0 be as before, γ_k = β^{(k)}1_{[n_0,N)}; so α^{(N)} = Σγ_k, ‖α^{(N)}‖_6 ≤ ‖α‖_6. ‖(S−w_k)^{m_k}γ_k‖_2 ≤ C uniformly in N, since the cut changes at most 2m_k terms, which are bounded; and ‖γ_k‖_4 ≤ C if m_k = 1. The symbols of P_j (j ≠ k) and of 1−Σ_jP_j vanish near θ_k. So P_jγ_k and (1−ΣP_j)γ_k are smooth multipliers applied to (S−w_k)^{m_k}γ_k, and are bounded in ℓ². Hence 𝓔(α^{(N)}) is bounded, by Proposition 4 sup_NH(α^{(N)}) < ∞, and (B) gives (i). ∎

## 6. Lower bound on the line

**6.1. The Geronimus map.** For small real α let G(α) = Γ(α) be the map of Fact 3, L = S^{−1}−S^{−3}, 𝖲^± = S^{−2}±½(S^{−1}+S^{−3}). Expansion of the square root gives G(α) = Lα+G_2(α)+G_{≥3}(α), |G_{≥3}(α)_j| ≤ C max_{|i−j|≤3}|α_i|³,

(6.1) G_2(α)_j = −½(𝖲^+α)_j²−½(−1)^j(𝖲^−α)_j²,

that is, −α_{j−2}²−¼(α_{j−1}+α_{j−3})² for even j and −α_{j−2}(α_{j−1}+α_{j−3}) for odd j. *So Q(x) = G_2(R(S)x).* Let W_A(φ) = 4sin²φ·A(2cos φ). This is a weight with the critical points ω ∈ Ω, with the numbers m_ω, and 0, π, with m = 1, as A(±2) ≠ 0. By Fact 3 (or [R2], Lemma 6), since 1+|φ_{−∞}|² = |a|²,

(6.2) H_A(G(α)) = ½H_{W_A}(α)

for small finitely supported α. By Fact 2, H_A is a sum of local analytic terms, which depend on the parity of the place, H_A ≥ 0 for small x, so its linear part is 0, and its quadratic part is ½⟨Tx,x⟩, T = A(J_0), the convolution operator with the symbol τ(φ) = A(2cos φ). H_A and (6.2) extend by continuity to small sequences in ℓ². 2.2(D) applies to H_A. In Sections 2–5 the wave at the critical point θ_k is e^{−iθ_kn}, here it is e^{iωj}; this makes no difference, because Ω, the numbers m_ω and W_A are symmetric under ω ↦ −ω.

**Proposition 5.** *There are δ, c > 0, and C(Λ) for Λ < ∞, such that every real x ∈ ℓ²(ℤ) with ‖x‖_∞ ≤ δ, ‖x‖_6 ≤ Λ can be written as x = G(α)+r, where α, r ∈ ℓ² are real, ‖α‖_∞ ≤ C‖x‖_∞, ‖α‖_6 ≤ C‖x‖_6, α = Σ_{ω∈Ω}α_ω, α_ω is a fixed smooth multiplier of α with frequencies near ω, and*

H_A(x) ≥ c(Σ_ω‖(S−e^{iω})^{m_ω}α_ω‖_2²+Σ_{m_ω=1}‖α_ω‖_4^4+‖r‖_2²)−C(Λ).

*Proof.* **Decomposition.** Here a frequency φ means a wave e^{iφj}; L has the symbol s(φ) = e^{−iφ}−e^{−3iφ}, which vanishes only at 0 and π. Let P be a smooth even function, 0 ≤ P ≤ 1, P = 1 at distance ≤ δ_0 from Ω, P = 0 at distance ≥ 2δ_0, and 𝖬 the multiplier P/s. The map α ↦ 𝖬(x−G_2(α)−G_{≥3}(α)) is a contraction of the ball ‖α‖_∞ ≤ C_1‖x‖_∞ in the sup norm, and there it has a small Lipschitz constant also in ℓ² and in ℓ⁶. So it has a real fixed point α ∈ ℓ² with ‖α‖_6 ≤ C‖x‖_6. Let y = x−G_2(α)−G_{≥3}(α). Then Lα = Py and r := x−G(α) = (1−P)y. So r has no frequencies at distance < δ_0 from Ω. Let D² = Σ_ω‖∂^{m_ω}α_ω‖_2²; ‖∂^{m_ω}α_ω‖_2 and ‖(S−e^{iω})^{m_ω}α_ω‖_2 are comparable.

**Expansion in r.** ‖r‖_∞ ≤ Cδ. By Taylor's formula, with D²H_A(G(α)) = T+O(δ) as operators on ℓ²,

H_A(x) = H_A(G(α))+⟨g_1(α)+g_2(α)+g_{≥3}(α),r⟩+½⟨Tr,r⟩+O(δ)‖r‖_2²,

where g_1, g_2, g_{≥3} are the parts of degree 1, 2, ≥ 3 of the local map α ↦ ∇H_A(G(α)). (1) g_1(α) = TLα, so ⟨g_1(α),r⟩ = ⟨TPy,(1−P)y⟩ = ∫τP(1−P)|ŷ|² ≥ 0. (2) |⟨g_{≥3}(α),r⟩| ≤ C‖α‖_6³‖r‖_2 ≤ ε‖r‖_2²+C(ε,Λ). (3) *Claim:*

(6.3) ‖g_2(α)‖_2 ≤ C‖α‖_∞D.

**Proof of (6.3).** Differentiate (6.2): ⟨∇H_A(G(α)),DG(α)β⟩ = ½DH_{W_A}(α)[β]. H_{W_A} is even in α, so the part of degree 2 in α of the right side is 0. As the quadratic part of G is (6.1),

⟨g_2(α),Lβ⟩ = Σ_j[b^+_j(𝖲^+β)_j+(−1)^jb^−_j(𝖲^−β)_j] for β ∈ ℓ², b^±_j := (TLα)_j(𝖲^±α)_j.

*b^± are differences:* b^±_j = B^±_{j+1}−B^±_j, where B^± are local quadratic forms in α. Indeed, on two waves with the frequencies φ_1, φ_2 the form b^± has the symmetric symbol ½[τ(φ_1)s(φ_1)σ^±(φ_2)+τ(φ_2)s(φ_2)σ^±(φ_1)], σ^±(φ) = e^{−2iφ}(1±cos φ). For φ_2 ≡ −φ_1 it is 0, because s(φ)σ^±(−φ) = 2i sin φ(1±cos φ) is odd and τ is even. So the symbol can be divided by e^{i(φ_1+φ_2)}−1; the quotient is a trigonometric polynomial 𝔅^±(φ_1,φ_2).

With η = S^{−3}(1+S)β we have (Lβ)_j = η_{j+1}−η_j, (𝖲^+β)_j = ½(η_{j+1}+η_j), and summation by parts gives Σb^+_j(𝖲^+β)_j = −½Σ(B^+_{j+1}+B^+_j)(Lβ)_j. With η = S^{−3}(S−1)β we have (Lβ)_j = η_{j+1}+η_j, (𝖲^−β)_j = −½(η_{j+1}−η_j), and Σ(−1)^jb^−_j(𝖲^−β)_j = ½Σ(−1)^j(B^−_{j+1}+B^−_j)(Lβ)_j. The range of L is dense in ℓ². Hence

(6.4) g_2(α)_j = −½(B^+_{j+1}+B^+_j)+½(−1)^j(B^−_{j+1}+B^−_j).

So it is enough to estimate ‖B^±(α_{ω_1},α_{ω_2})‖_2. Let x_1, x_2 be the deviations of φ_1, φ_2 from ω_1, ω_2. As τ(φ_i) = x_i^{2m_{ω_i}}(smooth), the symbol of b^± is x_1^{2m_{ω_1}}σ_1+x_2^{2m_{ω_2}}σ_2. If ω_1+ω_2 ≢ 0 mod 2π, then 𝔅^± has the same form, and the norm is at most C‖∂^{2m_{ω_1}}α_{ω_1}‖_2‖α_{ω_2}‖_∞+C‖α_{ω_1}‖_∞‖∂^{2m_{ω_2}}α_{ω_2}‖_2. If ω_2 = −ω_1, then m_{ω_1} = m_{ω_2} = m, and 𝔅^± is of order ≥ 2m−1, since (e^{i(x_1+x_2)}−1)𝔅^± is of order 2m. So we get terms with ∂^iα_{ω_1}, ∂^{2m−1−i}α_{ω_2}, and one of i, 2m−1−i is ≥ m. In all cases the norm is at most C‖α‖_∞D. This proves (6.3).

**Conclusion.** r has no frequencies near Ω, and A(±2) ≠ 0, so ⟨Tr,r⟩ ≥ 2c_2‖r‖_2². By (6.2) and Proposition 3 for W_A (β_k ↔ α_ω, no waves at 0 and π, v = 0; ⟨W_Aα,α⟩ ≥ 4c_1D²), with a small ε, H_A(G(α)) ≥ c_1D²+c_1Σ_{m_ω=1}‖α_ω‖_4^4−C(Λ). Hence

H_A(x) ≥ c_1D²+c_1Σ_{m_ω=1}‖α_ω‖_4^4+c_2‖r‖_2²−CδD‖r‖_2−ε‖r‖_2²−Cδ‖r‖_2²−C(ε,Λ).

Take ε = c_2/4 and then δ small. ∎

## 7. Proof of Theorem F

All sequences are extended by 0 to j ≤ 0. We write a ≈ b if a−b ∈ ℓ²(ℤ). Products of a sequence in ℓ³ and one in ℓ⁶, and of three sequences in ℓ⁶, are in ℓ². dj ∈ ℓ⁶ gives p_n → 1, q_n → 0. So J−J_0 is compact and J ∈ 𝒥. A polynomial R as in the definition exists: s(ω) ≠ 0 for ω ∈ Ω, so take the Hermite interpolation of order M of 1/(z^{−1}−z^{−3}) at the points e^{iω}; its coefficients are real, as Ω is symmetric. The proof below works for every admissible R; so the condition in Theorem F does not depend on the choice.

**(7.1)** *Let α ∈ ℓ⁶ be real with R(S)Lα ≈ α, and dj ≈ Lα+G_2(α). Then Q(dj) ≈ G_2(α), so dj−Q(dj) ≈ Lα.* Indeed R(S)dj ≈ R(S)Lα+R(S)G_2(α) ≈ α+(ℓ³), that is, u = R(S)dj = α+ρ, ρ ∈ ℓ³. By (6.1) G_2(u)−G_2(α) is a sum of products of shifts of ρ and of u+α ∈ ℓ⁶, so it is in ℓ².

*(⟹)* Let Λ_A(J) < ∞. Choose n_0 with |dj_j| ≤ δ for j ≥ 2n_0. By Fact 4, sup_nH_A(x^{(n)}) < ∞, and ‖x^{(n)}‖_6 ≤ ‖dj‖_6. Let x^{(n)} = G(α^{(n)})+r^{(n)} as in Proposition 5. Then ‖(S−e^{iω})^{m_ω}α^{(n)}_ω‖_2, ‖α^{(n)}_ω‖_4 (m_ω = 1), ‖α^{(n)}‖_6 and ‖r^{(n)}‖_2 are bounded. A subsequence of α^{(n)} converges pointwise to a real sequence α; then α^{(n)}_ω → α_ω and r^{(n)} → r := dj1_{[2n_0,∞)}−G(α) pointwise. By Fatou's lemma α ∈ ℓ⁶, (S−e^{iω})^{m_ω}α_ω ∈ ℓ², α_ω ∈ ℓ⁴ if m_ω = 1, r ∈ ℓ². As G_{≥3}(α) ∈ ℓ², dj ≈ Lα+G_2(α). R(S)L−1 is a Laurent polynomial in S that vanishes to the order M ≥ m_ω at e^{iω}, so it is divisible by (S−e^{iω})^{m_ω}. Hence (R(S)L−1)α_ω ∈ ℓ², and R(S)Lα ≈ α. By (7.1) y := dj−Q(dj) ≈ Σ_ωLα_ω. Hence b_A(S)y ∈ ℓ², and b_{≥2}(S)y ∈ ℓ⁴, because b_{≥2}(S)Lα_ω is in ℓ² if m_ω ≥ 2 and in ℓ⁴ if m_ω = 1.

*(⟸)* Let y = dj−Q(dj), b_A(S)y ∈ ℓ², b_{≥2}(S)y ∈ ℓ⁴. Q(dj) ∈ ℓ³, so y ∈ ℓ⁶. As in Section 5 take polynomials c_ω with Σ_ωc_ωb_ω = 1, b_ω = b_A/(z−e^{iω})^{m_ω}. Then y = Σξ^{(ω)}, ξ^{(ω)} = c_ω(S)b_ω(S)y ∈ ℓ⁶, (S−e^{iω})^{m_ω}ξ^{(ω)} ∈ ℓ², and ξ^{(ω)} ∈ ℓ⁴ if m_ω = 1. Let α^{(ω)} = R(S)ξ^{(ω)}, α = Σα^{(ω)} = R(S)y; α is real, because y and the coefficients of R are real. The α^{(ω)} have the same three properties. LR(S)−1 is a Laurent polynomial in S that is divisible by (z−e^{iω})^{m_ω}, so Lα^{(ω)} ≈ ξ^{(ω)}, Lα ≈ y. Moreover u = R(S)dj = R(S)y+R(S)Q(dj) = α+(ℓ³), so Q(dj) = G_2(u) ≈ G_2(α) as in (7.1), and

(7.2) dj = y+Q(dj) ≈ Lα+G_2(α).

Let n_0 be large and α^{[n]} = α1_{[2n_0,2n)}. For 2n_0+3 ≤ j < 2n the numbers G(α^{[n]})_j and Lα_j+G_2(α)_j differ by at most C max_{|i−j|≤3}|α_i|³, and x^{(n)}_j = dj_j; at most six other places are not zero, and there the terms are bounded. So ‖x^{(n)}−G(α^{[n]})‖_2 ≤ C uniformly in n, and all sup norms are as small as we like. By 2.2(D) and (6.2)

H_A(x^{(n)}) ≤ 2H_A(G(α^{[n]}))+C = H_{W_A}(α^{[n]})+C.

The right side is bounded: this is the proof of (iii) ⟹ (i) in Section 5 for the weight W_A, with β^{(k)} = α^{(ω)} at the points of Ω and β^{(k)} = 0 at 0 and π. By Fact 4, Λ_A(J) < ∞. ∎

## 8. Sharpness in Theorem E

Let A ≥ 0 have a zero of multiplicity 2m ≥ 6 at √2, A(−√2) ≠ 0, W(θ) = A(2cos θ)sin²θ, a_n = c_0(n+1)^{−1/6}, 0 < c_0 < ½, α_n = 2a_ncos(πn/4). W is a weight; ±π/4 are critical points with m ≥ 3, and W_3 := W(3π/4) = W(−3π/4) > 0. α ∈ ℓ^p exactly for p > 6.

*(iii) holds:* take β_n = a_ne^{∓iπn/4} for the two points ±π/4 and 0 for the others. Then |(S−w)^mβ_n| = |Δ^ma_n| = O(n^{−m−1/6}), so it is in ℓ², and β ∈ ℓ⁸ ⊂ ℓ^{2m+2}.

*(i) fails.* Let 𝔪(a,v) be the mean over n of h(α_n,…,α_{n+M}) for the 8-periodic sequence α_n = 2a cos(πn/4)+2a³v cos(3πn/4), a > 0 small, v ∈ ℝ. It is the limit of R^{−1}H(α1_{[0,R)}) for R → ∞, so 𝔪(a,v) ≥ 0 by 2.2(A). Expand in powers of a. The coefficient of a² is 2W(π/4) = 0. The coefficient of a⁴ contains the mixed terms of H_2, which are 0, since the frequencies are different, and values of κ_4 at resonant tuples of the points ±π/4, which are 0 by Lemma 2, since m ≥ 2. In the coefficient of a⁶ we have the mean k_6 of H_6 along 2cos(πn/4), the term 2W_3v² of H_2, and the terms of H_4 with one wave ±3π/4 and three waves ±π/4. For the frequency τ = 3π/4 the only possibility is τ+(−π/4) = π/4+π/4, and by (2.2) in the form κ_4 = ⅛Σ_iW(φ_i)[1+cot((φ_i−φ_j)/2)cot((φ_i−φ_l)/2)] ([R2], Lemma 3; j, l are the indices of the other pair) κ_4 = ⅛W_3(1+cot²(π/4)) = ¼W_3. The factor τ can stand at a or b and, in the conjugate terms, at c or d; with the two signs of τ this gives 8·¼W_3v = 2W_3v. So

0 ≤ lim_{a→0}a^{−6}𝔪(a,v) = k_6+2W_3(v²+v) for all v, and v = −½ gives k_6 ≥ ½W_3 > 0.

Now let α be the sequence of the example, n_0 large, α^{(N)} = α1_{[n_0,N)}. For j = 1, 2, 3 the term of H_{2j} at the place n is a_n^{2j}π_j(n)+O(a_n^{2j−1}n^{−7/6}), n_0 ≤ n < N−M, where π_j is 8-periodic with the mean 0, 0, k_6. The errors are summable. Σ_na_n^{2j}(π_j(n)−mean) is bounded, since a_n^{2j} is decreasing. The terms of degree ≥ 8 are O(a_n⁸), summable. So H(α^{(N)}) = k_6c_0⁶log N+O(1) → ∞, and by 2.2(B) (i) fails. ∎

## 9. The Lemma

For q ∈ H³(ℝ;ℂ) the functions ρRe(q̄′q″), Re(q̄²q′q″), |q′|²Re(q̄q′) are in W^{1,1}(ℝ), so the integrals of their derivatives are 0. With 2Re z·Re w = Re(zw)+Re(zw̄) one finds

(ρRe(q̄′q″))′ = |q′|²Re(q̄q″)+Re(q̄q̄″q′²)+ρ|q″|²+ρRe(q̄′q‴),

(Re(q̄²q′q″))′ = 2|q′|²Re(q̄q″)+Re(q̄²q″²)+Re(q̄²q′q‴),

(|q′|²Re(q̄q′))′ = 2|q′|²Re(q̄q″)+Re(q̄q̄″q′²)+|q′|⁴.

Add −10 times the first, −2 times the second and 7 times the third line to the integrand of the Lemma. Since 70ρ(Re q̄q′)²+30ρ(Im q̄q′)² = 50ρ²|q′|²+20ρRe(q̄²q′²), the result is

|q‴|²−10ρRe(q̄′q‴)−2Re(q̄²q′q‴)+50ρ²|q′|²+20ρRe(q̄²q′²)+2ρ|q″|²+2|q′|⁴+3Re(q̄q̄″q′²)+5ρ⁴

= |q‴−5ρq′−q²q̄′|²+24ρ²|q′|²+10ρRe(q̄²q′²)+2ρ|q″|²+2|q′|⁴+3Re(q̄q̄″q′²)+5ρ⁴.

Here 24ρ²|q′|²+10ρRe(q̄²q′²) ≥ 14ρ²|q′|², and 2ρ|q″|²+2|q′|⁴+3Re(q̄q̄″q′²) ≥ ½(ρ|q″|²+|q′|⁴). With Z = 5ρq′+q²q̄′, |Z| ≤ 6ρ|q′|, so |q‴−Z|²+14ρ²|q′|² ≥ |q‴−Z|²+(7/18)|Z|² ≥ (7/25)|q‴|². Therefore the integral in the Lemma is at least

0.28∫|q‴|²dt+½∫(|q|²|q″|²+|q′|⁴)dt+5∫|q|⁸dt. ∎

## 10. Tests

Programs and outputs in `code_blind_A3/`. Only `check_lemma.py` concerns an exact statement; the others are numerical evidence, and no proof uses them.
- `check_lemma.py`: symbolic check of the identity of Section 9. For 400 random periodic functions the energy is at least 1.1∫(\|q‴\|²+\|q\|⁸).
- `check_g2.py`: formula (6.4) against the gradient of H_A for random α and four random polynomials A; error ≤ 2·10⁻⁷ for values up to 63.
- `check_circle3.py`: κ_4 at four equal points of multiplicity 1, 2, 3, 4 has the order 0, 2, 4, 6. For slow waves of scale L = 50,…,3200 at points of multiplicity 3, 1, 2, 1 with fixed ℓ⁶ norms H grows from 0.26 to 1.00 as Σ½W″‖β_k‖_4^4 does, and the difference in Proposition 3 stays below 0.04. Section 8 with A = (x−√2)⁶: 𝔪(a,0)/a⁶ → 128 = ½W_3, so k_6 = ½W_3 there; the partial sums up to 2¹⁹ grow like log N, by 0.0642 per doubling after extrapolation (predicted 0.0647).
- `check_line3.py`: dj = Lα+G_2(α), α a sum of waves j^{−s}cos(ωj), s = 0.19 (and s = 0.27 at a zero of multiplicity 2), zeros of A of multiplicity 6; 6 and 2 at ω and π−ω; 6 and 4. Q(dj) is computed from the definition. The increments of H_A of the truncations and of ‖b_A(S)(dj−Q(dj))‖_2² over dyadic blocks up to 10⁵ are small and decrease; for 6 and 2 those of H_A approach the convergent series given by the ℓ⁴ energy of the simple point. If G_2, or only its interaction of different waves, is left out of dj, both increments grow: for s = 0.19 by the factor 1.18 = 2^{1−4s}, and for the missing interaction in the case 6 and 2 by 1.05 (2^{0.08} is expected), as Theorem F predicts.

*Special cases.* (i) α ∈ ℓ⁴: then b_{≥2}(S)α ∈ ℓ⁴ holds always, and Theorem E is the theorem of Golinskii and Zlatoš. In the same way Q(dj) ∈ ℓ² for dj ∈ ℓ⁴, and the condition of Theorem F is b_A(S)dj ∈ ℓ². (ii) All m_k ≤ 2: Theorem E is Theorem C for α ∈ ℓ⁶, and Theorem F is Theorem D′ with Q instead of B; under the conditions of either theorem Q(dj) ≈ G_2(α) ≈ B(dj). (iii) The interaction of points with ω_1+ω_2 ≡ π and different multiplicities is harmless, because the form b^± can be divided there without a loss. (iv) The known counterexample to the decomposition without α ∈ ℓ⁶ (Section 11) has the exponent 3/20 < 1/6, so it is not in ℓ⁶ and does not contradict Theorem E.

## 11. Literature (searched after the first version was saved)

Thirteen arXiv queries and two web searches, 12:12 to 12:13 PT. No result showed text from this repository.
- *Theorem E for α ∈ ℓ⁴:* L. Golinskii, A. Zlatoš, Constr. Approx. 26 (2007), arXiv:math/0509192, Theorem 1.4 (arbitrary polynomial weights; the condition is ∏(S−w_k)^{m_k}α ∈ ℓ²). This must be cited as the predecessor.
- *Form of the conditions:* M. Lukic, Constr. Approx. 38 (2013), arXiv:1210.6953, Conjecture 1.2, is the equivalence (i) ⟺ (iii) without α ∈ ℓ⁶; the condition of the type (ii) is discussed there, Section 2, for the multiplicities 2, 1.
- *One critical point (K = 1), arbitrary m:* (ii) ⟹ (i), even for α ∈ ℓ^{2m+2}, is due to J. Yan, arXiv:1706.07925, Theorem 4. The converse is claimed in the preprint arXiv:2605.06722 (May 2026), Theorem 1.1, which I did not check. A single point with (S−w)α ∈ ℓ²: M. Lukic, arXiv:1310.6712.
- *Failure without ℓ⁶:* J. Yan, arXiv:2607.26419 (July 2026), gives a counterexample to Lukic's conjecture with the multiplicities 3, 3 at 0 and π/2 and α_n = c(n+1)^{−3/20}(1+(−i)^n). He remarks that the exponent has to be at most 1/6 for the divergence of the sextic term. So the sharpness statement is close to his result, and he should be cited next to it; the example here has the borderline exponent 1/6, and the divergence comes from the non-critical frequency 3π/4.
- *The line:* F. Nazarov, F. Peherstorfer, A. Volberg, P. Yuditskii, arXiv:math/0311469, prove Fact 4 and give no condition of the type of Theorem F. I found no such condition for zeros of multiplicity ≥ 6 in the interior.
- *Verdict.* Theorem E for K ≥ 2 with some m_k ≥ 3, and Theorem F with some multiplicity ≥ 6, are new as far as I can tell. For K = 1, m ≥ 2, Theorem E follows from Yan's theorem and arXiv:2605.06722, if that preprint is correct; for K = m = 1 it is Simon's theorem.
