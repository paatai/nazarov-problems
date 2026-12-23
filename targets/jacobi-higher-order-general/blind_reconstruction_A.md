Curated by Paata Ivanisvili

# Blind reconstruction A of `targets/jacobi-higher-order-general` (problem N149), level 1

Statements file: `blind_statements_A.md`, md5 5a4305cd118e1656778d878b86a71ca5. Tuesday 22 December 2026, start 08:55 PT, first version 09:01 PT (interrupted 09:02–09:21 PT), **FINAL 09:34 PT**. Of this folder I opened only that file. **Level 1**: the hints were not opened. Programs (evidence only, not used in the proofs): `code_blind_A/`.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem A (two-sided estimate of F for all block sizes m) | **VALID**, complete proof; sharper form in Theorem A' | Sections 2–5 |
| Theorem B (exact condition for zeros of T_m of multiplicity 4 and zeros of U_m of multiplicity 2) | **VALID**, complete proof from Theorem A and Facts 1, 2 | Sections 6, 7 |
| Corollary, m = 2, A = x²(x²−2)⁴ | **VALID** | Section 8 |
| Corollary, one-sided versions (sufficient if A ≤ CT_m⁴U_m², necessary if A ≥ cT_m⁴U_m²) | **VALID** (for J ∈ 𝒥, as in Theorem B) | Section 8 |

No correction to the statements is needed.

*Route.* With K = G²−2 the functional F is a cubic polynomial in R = K−K_0 plus a logarithm. Its terms of first order cancel, and those of second order are *exactly* ½M(G). The cubic part is evaluated by counting orders: A_i−I and B_i have order 1 (in ℓ⁶), k_i, h_i, μ_i order 2 (in ℓ³), X_i, Y_i, Z_i order 3 (in ℓ²), always with p-th powers bounded by C(M+Σ); terms of order > 6 are small. The cubic part of order 6 is a sum of squares when it is written with the complex matrices q_i = B_i±2i(A_i−I). Theorem B follows by the polynomial map x → T_m(x), a gauge transformation with orthogonal blocks, and a cut-off.

---

## 1. Conventions

|·| is the Frobenius norm, |ab| ≤ |a||b|, ⟨a,b⟩ = Re tr(a b*), [a,b] = ab−ba, {a,b} = ab+ba, sym(a) = ½(a+a^T), asym(a) = ½(a−a^T). m is fixed; C, c > 0 depend only on m. Sequences are indexed by i ∈ ℤ and finitely supported; ‖a‖_p = (Σ_i|a_i|^p)^{1/p}.

Let G be as in Theorem A (A_i symmetric, positive definite), E_i = A_i−I, η = max_i max(|E_i|,|B_i|) ≤ η_0 ≤ 1/10, 𝓜 = M(G)+Σ(G). We use

P_i = E_i+E_{i−1}, T_i = E_{i+1}−E_{i−1}, W_i = T_i+T_{i−1}, B⁺_i = B_i+B_{i+1}, B⁺⁺_i = B⁺_i+B⁺_{i+1}, g_i = A_iA_{i+1}−I = h_i+ω_i, ω_i = ½[A_i,A_{i+1}].

So h_i is the symmetric and ω_i the antisymmetric part of g_i. (Think of E_i = (−1)^iδ+α, B_i = (−1)^iβ with slowly varying δ, β, α: T and B⁺ are first, W and B⁺⁺ second differences.)

*Classes.* For p ∈ {2,3,6} we write a ∈ 𝓞_p if ‖a‖_p^p ≤ C𝓜 and ‖a‖_∞ ≤ Cη. The classes are stable under sums and shifts of the index, and

(R1) 𝓞_6·𝓞_3 ⊂ 𝓞_2, 𝓞_6·𝓞_6 ⊂ 𝓞_3 (Hölder); 𝓞_3·𝓞_3 ⊂ 𝓞_2, because ‖w‖_4⁴ ≤ Cη‖w‖_3³; 𝓞_2 ⊂ 𝓞_3 ⊂ 𝓞_6, because the sequences are bounded by Cη ≤ C.

(R2) If ρ ∈ 𝓞_2 and w, w' ∈ 𝓞_3, then Σ_i|ρ_i||w_i||w_i'| ≤ ‖ρ‖_2‖w‖_4‖w'‖_4 ≤ Cη^{1/2}𝓜.

By definition X, Y, Z ∈ 𝓞_2 (they are bounded by Cη).

---

## 2. The exact identity

**Lemma 1.** F(G) = ½M(G)+C_3(G)+Σ_iθ_i, where |θ_i| ≤ |g_i|⁴ if |g_i| ≤ ½, and C_3 = Σ_ic_i,

(2.1) c_i = −(1/6)tr k_i³−½tr k_i(μ_iμ_i^T+μ_{i−1}^Tμ_{i−1}+g_ig_i^T+g_{i−2}^Tg_{i−2})−tr(μ_iμ_{i+1}g_i^T)−(2/3)tr g_i³.

*Proof.* Let K = G²−2, K_0 = G_0²−2 = 𝕊²+𝕊^{−2} (𝕊 the shift, (𝕊u)_i = u_{i+1}), R = K−K_0. R is symmetric with finitely many non-zero blocks, R_{ij} = 0 for |i−j| > 2, and

R_{ii} = A_{i−1}²+A_i²+B_i²−2I = −k_i, R_{i,i+1} = B_iA_i+A_iB_{i+1} = (−1)^{i+1}μ_i, R_{i,i+2} = A_iA_{i+1}−I = g_i.

With x² = y+2 one computes Φ(x) = Ψ(y)−8/3, Ψ(y) = y³/6+y²/2−y. All traces below are traces of matrices with finitely many non-zero blocks, so they are cyclic, and

F(G) = tr[Ψ(K_0+R)−Ψ(K_0)]−2Σ_ilog det(I+g_i),

because Σ_ilog det(A_iA_{i+1}) = 2Σ_ilog det A_i. Now

tr[Ψ(K_0+R)−Ψ(K_0)] = tr((½K_0²+K_0−1)R)+½tr(K_0R²)+½tr R²+(1/6)tr R³,
−2log det(I+g_i) = −2tr g_i+tr g_i²−(2/3)tr g_i³+θ_i, |θ_i| ≤ 2Σ_{n≥4}|g_i|^n/n ≤ |g_i|⁴ (|tr gⁿ| ≤ |g|ⁿ for n ≥ 2).

*First order.* ½K_0²−1 = ½(𝕊⁴+𝕊^{−4}) does not meet R, and tr(K_0R) = 2Σtr g_i; this cancels −2Σtr g_i.

*Second order.* ½tr R² = Σ_i(½|k_i|²+|μ_i|²+|g_i|²) with |g_i|² = |h_i|²+|ω_i|²; tr g_i² = |h_i|²−|ω_i|²; and

½tr(K_0R²) = Σ_itr(R²)_{i,i+2} = Σ_itr(R_{ii}R_{i,i+2}+R_{i,i+1}R_{i+1,i+2}+R_{i,i+2}R_{i+2,i+2}) = −Σ_i[tr k_i(h_i+h_{i−2})+tr(μ_iμ_{i+1})]

(tr kω = 0; the signs (−1)^{i+1}(−1)^{i+2} = −1). The ω_i cancel, and the sum is

Σ_i[½|k_i|²−tr k_i(h_i+h_{i−2})+2|h_i|²+|μ_i|²−⟨μ_{i+1}^T,μ_i⟩] = ½Σ_i(|X_i|²+|Y_i|²+|Z_i|²),

since ½|h_i+h_{i−2}|²+½|h_i−h_{i−2}|² = |h_i|²+|h_{i−2}|². This is ½M(G).

*Third order.* (1/6)tr R³: the diagonal terms give −(1/6)Σtr k_i³; the terms with exactly two equal indices give 3·(1/6)Σ_itr(R_{ii}Σ_{l≠i}R_{il}R_{il}^T); the terms with three different indices have the index set {i,i+1,i+2}, and their six orders have the same trace tr(R_{i,i+1}R_{i+1,i+2}R_{i,i+2}^T) = −tr(μ_iμ_{i+1}g_i^T). Together with −(2/3)Σtr g_i³ this is C_3. ∎

---

## 3. Orders

**Lemma 2 (interpolation).** Let a be a finitely supported sequence in a Euclidean space. (i) If b_i = a_i+a_{i+1}, then ‖b‖_3² ≤ 2‖a‖_6‖c‖_2, c_i = b_{i−1}+b_i. (ii) If t_i = a_{i+1}−a_{i−1}, then ‖t‖_3² ≤ 4‖a‖_6‖w‖_2, w_i = t_i+t_{i−1}.

*Proof.* φ(x) = |x|x is odd and |φ(x)−φ(y)| ≤ (|x|+|y|)|x−y|. (i) Σ|b_i|³ = Σ⟨a_i+a_{i+1},φ(b_i)⟩ = Σ⟨a_i,φ(b_i)−φ(−b_{i−1})⟩ ≤ Σ|a_i|(|b_i|+|b_{i−1}|)|c_i| ≤ 2‖a‖_6‖b‖_3‖c‖_2. (ii) Σ|t_i|³ = Σ⟨a_i,φ(t_{i−1})−φ(t_{i+1})⟩, and t_{i−1}−t_{i+1} = w_i−w_{i+1}; so it is ≤ 4‖a‖_6‖t‖_3‖w‖_2. ∎

**Lemma 3.** There is η_0(m) > 0 such that for η ≤ η_0:
(a) E, B ∈ 𝓞_6; (b) P, T, B⁺, h, k, μ, g ∈ 𝓞_3; (c) W, ω ∈ 𝓞_2, and

(3.1) S_i−(4E_i²+B_i²) ∈ 𝓞_2, asym(μ_i)−(−1)^{i+1}[B_i,E_i] ∈ 𝓞_2.

*Proof.* All sequences are bounded by Cη. The following identities are checked by inserting the definitions:

(3.2) −X_i = 4P_i+T_i−T_{i−1}+Q_i, Q_i = E_{i−1}²+E_i²+B_i²+½{E_i,E_{i+1}}+½{E_{i−2},E_{i−1}};
(3.3) Y_i = W_i+½({T_{i−1},E_{i+1}}+{E_{i−2},T_i});
(3.4) μ_i = (−1)^{i+1}(B⁺_i+[B_i,E_i]+E_iB⁺_i);
(3.5) B⁺⁺_i = (−1)^iZ_i−[B_i,P_{i+1}]+[B⁺_i,E_{i+1}]−B⁺_{i+1}E_{i+1}−E_iB⁺_i.

((3.2): k_i = −2P_i−E_{i−1}²−E_i²−B_i², h_i = P_{i+1}+½{E_i,E_{i+1}}, P_{i+1}+P_{i−1} = 2P_i+T_i−T_{i−1}. (3.3): h_i−h_{i−2} and P_{i+1}−P_{i−1} = W_i. (3.5): insert (3.4) in Z_i = μ_{i+1}^T−μ_i and use [B_i,E_i]^T = −[B_i,E_i] and [B_{i+1},E_{i+1}] = [B⁺_i,E_{i+1}]−[B_i,P_{i+1}]+[B_i,E_i], which holds because B_{i+1} = B⁺_i−B_i, E_{i+1} = P_{i+1}−E_i.)

(a) Let D_i = E_i−E_{i−1}. tr S_i = |D_i|²+|B_i|² and tr S_i³ ≥ m^{−2}(tr S_i)³, so ‖D‖_6⁶+‖B‖_6⁶ ≤ m²Σ(G). As T_i−T_{i−1} = D_{i+1}−D_{i−1}, (3.2) gives ‖P‖_6 ≤ C(‖X‖_6+‖D‖_6+η‖E‖_6+η‖B‖_6), and 2E_i = P_i+D_i. ‖E‖_6 is finite; so for small η_0 ‖E‖_6 ≤ C(‖X‖_6+‖D‖_6+‖B‖_6), and ‖X‖_6⁶ ≤ ‖X‖_∞⁴‖X‖_2² ≤ 𝓜.

(b), (c) By (3.3) and Lemma 2(ii) with a = E

‖W‖_2 ≤ ‖Y‖_2+2‖E‖_6‖T‖_3 ≤ ‖Y‖_2+4‖E‖_6^{3/2}‖W‖_2^{1/2} ≤ ‖Y‖_2+½‖W‖_2+8‖E‖_6³,

so W ∈ 𝓞_2, and ‖T‖_3³ ≤ (4‖E‖_6‖W‖_2)^{3/2} ≤ C(𝓜^{1/6+1/2})^{3/2} = C𝓜, i.e. T ∈ 𝓞_3. In (3.2) X ∈ 𝓞_2 ⊂ 𝓞_3 and Q ∈ 𝓞_3 by (R1), so P ∈ 𝓞_3. Hence h_i = P_{i+1}+½{E_i,E_{i+1}} ∈ 𝓞_3 and k_i = X_i+h_i+h_{i−2} ∈ 𝓞_3; ω_i = ½[E_i,E_{i+1}] = ½[E_i,P_{i+1}] ∈ 𝓞_2 by (R1), and g = h+ω ∈ 𝓞_3. By (3.5), (R1) and Lemma 2(i) with a = B

‖B⁺⁺‖_2 ≤ C𝓜^{1/2}+4‖E‖_6‖B⁺‖_3 ≤ C𝓜^{1/2}+4‖E‖_6(2‖B‖_6‖B⁺⁺‖_2)^{1/2} ≤ C𝓜^{1/2}+½‖B⁺⁺‖_2+C‖E‖_6²‖B‖_6,

so ‖B⁺⁺‖_2² ≤ C𝓜 and ‖B⁺‖_3³ ≤ (2‖B‖_6‖B⁺⁺‖_2)^{3/2} ≤ C𝓜. By (3.4) and (R1) μ ∈ 𝓞_3. Finally D_i = 2E_i−P_i, so S_i = 4E_i²+B_i²−2{E_i,P_i}+P_i², and {E,P}, P² ∈ 𝓞_2 by (R1); by (3.4) asym(μ_i) = (−1)^{i+1}([B_i,E_i]+½[E_i,B⁺_i]), and the last term is in 𝓞_2. ∎

---

## 4. The cubic part

Put s_i = sym(μ_i), a_i = asym(μ_i), and define complex m×m matrices

q_i = B_i+2(−1)^{i+1}iE_i, 𝐍_i = (h_i−h_{i−1})+is_i (i in front of a matrix is the imaginary unit).

**Lemma 4.** |C_3(G)−(1/16)Σ_itr(q_iq_i*)³−(3/4)Σ_i|𝐍_iq_i|²| ≤ Cη^{1/2}𝓜.

*Proof.* We write ≈ for equality up to a sequence whose ℓ¹ norm is ≤ Cη^{1/2}𝓜. By (R2), in the trace of a product of three factors from 𝓞_3 each factor may be changed by an element of 𝓞_2. By definition

(4.1) k_i = 2h_i+X_i−Y_i, g_i = h_i+ω_i, g_{i−2} = h_i−Y_i+ω_{i−2}, μ_{i−1} = μ_i^T−Z_{i−1}, μ_{i+1} = μ_i^T+Z_i^T.

So in (2.1) we may replace k_i by 2h_i, g_i and g_{i−2} by h_i, μ_{i±1} by μ_i^T:

c_i ≈ −(4/3+2+2/3)tr h_i³−(2+1)tr(h_iμ_iμ_i^T) = −4tr h_i³−3tr(h_iμ_iμ_i^T).

Let u_i = ½(h_i+h_{i−1}), w_i = ½(h_i−h_{i−1}). Then h_i = u_i+w_i, h_{i−1} = u_i−w_i, μ_i = s_i+a_i, μ_{i−1} = s_i−a_i−Z_{i−1}. Omitting the index i we get

c_i+c_{i−1} ≈ −4tr[(u+w)³+(u−w)³]−3tr[(u+w)(s+a)(s−a)+(u−w)(s−a)(s+a)]
 = −8tr u³−24tr(uw²)−6tr(u(s²−a²))−6tr(w[a,s]).

Let 𝐇 = −2u−ia (Hermitian, since a^T = −a) and 𝐍 = 2w+is. Then

tr 𝐇³ = −8tr u³+6tr(ua²) (tr(u²a) = tr a³ = 0),
𝐍*𝐍 = 4w²+s²+2i[w,s], tr(𝐇𝐍*𝐍) = −2tr(u(4w²+s²))+2tr(a[w,s]) = −2tr(u(4w²+s²))−2tr(w[a,s]).

Hence

(4.2) c_i+c_{i−1} ≈ tr 𝐇_i³+3tr(𝐇_i𝐍_i*𝐍_i).

Next, k_i+S_i = 2I−{A_{i−1},A_i} = −2h_{i−1}. With k_i = 2h_i+X_i−Y_i this gives the exact identity

(4.3) −2u_i = −(h_i+h_{i−1}) = ½(S_i+X_i−Y_i).

By (4.3) and (3.1), 𝐇_i = ½(4E_i²+B_i²)−i(−1)^{i+1}[B_i,E_i]+ρ_i with ρ ∈ 𝓞_2, and

q_iq_i* = (B_i+2(−1)^{i+1}iE_i)(B_i−2(−1)^{i+1}iE_i) = B_i²+4E_i²−2(−1)^{i+1}i[B_i,E_i].

So **𝐇_i = ½q_iq_i*+ρ_i**: up to terms of higher order 𝐇_i is positive semidefinite. As qq* ∈ 𝓞_3 and 𝐍 ∈ 𝓞_3, (4.2) becomes c_i+c_{i−1} ≈ (1/8)tr(q_iq_i*)³+(3/2)tr(𝐍_iq_iq_i*𝐍_i*). Now C_3 = ½Σ_i(c_i+c_{i−1}). ∎

*Remark.* The term −6tr(w[a,s]) has no sign, and for m ≥ 2 it can be of the same order as the other ones. So the positivity is not visible in the real matrices S, h, μ; it appears only for the combination 𝐇 = −2u−ia. (If E_i = (−1)^iδ and B_i = (−1)^iβ with slowly varying δ, β, then q_i = q for even i and q_i = −q̄ for odd i, q = β−2iδ; both have the same traces in Lemma 4.)

---

## 5. Theorem A

**Theorem A'.** For η ≤ η_0(m)

|F(G)−½M(G)−(1/16)Σ_itr(q_iq_i*)³−(3/4)Σ_i|𝐍_iq_i|²| ≤ Cη^{1/2}(M(G)+Σ(G)).

*Proof.* Lemma 1, Lemma 4, and Σ|θ_i| ≤ Σ|g_i|⁴ ≤ Cη‖g‖_3³ ≤ Cη𝓜. ∎

**Proof of Theorem A.** *Lower bound.* Let 𝖯_i = 4E_i²+B_i² ≥ 0 and 𝖼_i = [B_i,E_i], so q_iq_i* = 𝖯_i∓2i𝖼_i with 𝖯_i symmetric, 𝖼_i antisymmetric. As tr(𝖯²𝖼) = tr 𝖼³ = 0,

tr(q_iq_i*)³ = tr 𝖯_i³−12tr(𝖯_i𝖼_i²) = tr 𝖯_i³+12|𝖯_i^{1/2}𝖼_i|² ≥ tr 𝖯_i³.

By (3.1) and (R2) |Σ_itr 𝖯_i³−Σ(G)| ≤ Cη^{1/2}𝓜. So Theorem A' gives

F(G) ≥ ½M(G)+(1/16)Σ(G)−Cη^{1/2}(M(G)+Σ(G)) ≥ (1/32)(M(G)+Σ(G)), if η ≤ η_0 and η_0 is small.

*Upper bound.* Σtr(q_iq_i*)³ ≤ Σ|q_i|⁶ ≤ C(‖E‖_6⁶+‖B‖_6⁶) ≤ C𝓜 and Σ|𝐍_iq_i|² ≤ ‖𝐍‖_3²‖q‖_6² ≤ C𝓜 by Lemma 3. ∎

---

## 6. From J to block matrices

Let A_0 = mT_m⁴U_m². Then T_m' = mU_m and T_m²−4 = (x²−4)U_m²; at the zeros of U_m T_m = ±2, so in [−2,2] A_0 has exactly the m zeros of T_m (multiplicity 4) and the m−1 zeros of U_m (multiplicity 2), all in (−2,2).

**Lemma 5.** Φ_{A_0} = Φ∘T_m+const and a_0(A_0) = 4m.

*Proof.* For z ∉ [−2,2], (1/π)∫_{−2}^2√(4−t²)/(z−t)dt = z−√(z²−4) (branch ~ z at ∞). So the definition in Fact 1 gives for every polynomial A

Φ_A'(z) = A(z)√(z²−4)+(1/π)∫_{−2}^2A(t)√(4−t²)/(z−t)dt = A(z)√(z²−4)+a_0/z+O(z^{−2}), z → ∞;

that is, A(z)√(z²−4) = Φ_A'(z)−a_0(A)/z+O(z^{−2}), and this determines the polynomial Φ_A' and a_0(A). For A = x⁴: Φ_A' = x⁵−2x³−2x = Φ', a_0 = 4. As √(T_m²−4) = U_m√(z²−4) for large z,

A_0(z)√(z²−4) = mU_m·T_m⁴√(T_m²−4) = T_m'(z)[Φ'(T_m(z))−4/T_m(z)+O(T_m(z)^{−2})] = (Φ∘T_m)'(z)−4m/z+O(z^{−2}). ∎

For a half-line matrix J' with finitely many coefficients p'_k, q'_k different from 1, 0 let

H(J') = Σ_{k≥0}([Φ_{A_0}(J')−Φ_{A_0}(J_0)]_{kk}−4m log p'_{k+1}) = Σ_{i≥0}tr[Φ(T_m(J'))−Φ(T_m(J_0))]_{ii}−4mΣ_{k≥1}log p'_k,

where [·]_{ii} are the m×m blocks of the indices im+a, 0 ≤ a < m. T_m(J') has bandwidth m, so it is a block Jacobi matrix with blocks A_i, B_i (i ≥ 0), and

(6.1) A_i is lower triangular with diagonal entries p'_{im+a+1}···p'_{im+a+m}, 0 ≤ a < m (T_m is monic).

For i ≥ 1 the entries of A_i are fixed polynomials (independent of i) of the coefficients with indices in [(i−1)m,(i+3)m−1], those of B_i with indices in [(i−1)m,(i+2)m−1]: a path of at most m steps between two points ≥ im stays ≥ im−m/2 > 0, so it does not feel the end of the half-line. For J_0 they are A_i = I, B_i = 0 (i ≥ 1), as T_m(𝕊+𝕊^{−1}) = 𝕊^m+𝕊^{−m}. Hence A_i → I, B_i → 0 for i → ∞ if p_n → 1, q_n → 0.

**Lemma 6 (gauge).** Let G be a block Jacobi matrix with invertible A_i, A_i = I and B_i = 0 for all but finitely many i. With L_i, R_i, V_i as in the statement (A_i = L_iV_i = V_iR_i) let O_i = I for i ≤ i_1 (where A_i = I for i < i_1) and O_{i+1} = V_i^TO_i. Then G'_{ij} = O_i^TG_{ij}O_j is a block Jacobi matrix as in Theorem A, F(G') = F(G), |A_i'−I| ≤ 3|A_i−I| if |A_i−I| ≤ 1, |B_i'| = |B_i|, and

X_i' = O_i^TX_iO_i, Y_i' = O_i^TY_iO_i, S_i' = O_i^TS_iO_i, Z_i' = O_i^TZ_iO_{i+1},

where the matrices on the left are those of Section 1 of the statements for G', and those on the right are formed from A_i, B_i by the formulas with L, R, V, N.

*Proof.* V_i = I for large |i|, so O_i is constant for large i, and G' is again a finite perturbation of G_0. Since O_i^TV_i = O_{i+1}^T,

A_i' = O_i^TA_iO_{i+1} = O_i^TL_iO_i = O_{i+1}^TR_iO_{i+1},

symmetric and positive definite. F is invariant, because tr[Φ(G')]_{ii} = tr O_i^T[Φ(G)]_{ii}O_i and |det A_i'| = |det A_i|. |A_i'−I| = |L_i−I| ≤ |L_i²−I| = |A_iA_i^T−I| ≤ 3|A_i−I|. The formula for A_i' gives h_i' = O_{i+1}^TN_iO_{i+1} = O_i^TV_iN_iV_i^TO_i, and h_{i−2}' = O_{i−1}^TN_{i−2}O_{i−1} = O_i^TV_{i−1}^TN_{i−2}V_{i−1}O_i because O_{i−1} = V_{i−1}O_i. Also A_{i−1}' = O_i^TR_{i−1}O_i. This gives X', Y', S'. Finally μ_i' = O_i^Tμ_iO_{i+1} and O_{i+2}^T = O_i^TV_iV_{i+1}, so μ_{i+1}'^T = O_{i+2}^Tμ_{i+1}^TO_{i+1} = O_i^TV_iV_{i+1}μ_{i+1}^TO_{i+1}. ∎

In particular |X_i|, |Y_i|, |Z_i|, tr S_i³ are the same for G and G'; each of them depends only on the blocks with indices i−2,…,i+2.

**Lemma 7 (cut-off).** Let p_n → 1, q_n → 0, and let J(N) have the coefficients of J for indices < N and 1, 0 for indices ≥ N. There are i_1 ≥ max(i_0,1) and N_0 such that for N ≥ N_0 and i ≥ i_1 the blocks of T_m(J(N)) satisfy |A_i−I| ≤ η_0/3, |B_i| ≤ η_0. Let G(N) be the two-sided block matrix with these blocks for i ≥ i_1 and A_i = I, B_i = 0 for i < i_1. Then |F(G(N))−H(J(N))| ≤ C(J) for all N ≥ N_0.

*Proof.* The first statement follows from the continuity of the entries, since the coefficients of J(N) are at least as close to 1, 0 as those of J. Φ has degree 6, so [Φ(G)]_{ii} depends only on blocks with indices in [i−3,i+3]. So for i ≥ i_1+3 the i-th block traces in F(G(N)) and in H(J(N)) are equal. For i < i_1+3 both sums have finitely many terms (in F only those with i ≥ i_1−3 are ≠ 0), and they depend only on finitely many coefficients, whose number does not depend on N; they do not change any more when N is large. By (6.1) Σ_{i≥i_1}log|det A_i| = Σ_kn_klog p'_k, n_k = #{(i,a,l): i ≥ i_1, 0 ≤ a < m, 1 ≤ l ≤ m, im+a+l = k}, and n_k = m for k ≥ (i_1+1)m. So 4Σ_{i≥i_1}log|det A_i|−4mΣ_klog p'_k contains only coefficients with k < (i_1+1)m. ∎

---

## 7. Theorem B

**Lemma 8 (comparison of weights).** Let A, Ã ≥ 0 be polynomials, A ≤ CÃ on [−2−ε,2+ε] for some C, ε > 0, and J ∈ 𝒥. If Λ_Ã(J) < ∞, then Λ_A(J) < ∞.

*Proof.* Let r = √(4−x²)/(2πσ'_ac) ∈ (0,∞]. As log(1/r) ≤ 1/r, ∫log⁻(r)A√(4−x²)dx ≤ 2π∫Aσ'_acdx < ∞. So the integral in Λ_A is finite iff ∫log⁺(r)A√(4−x²)dx < ∞, and this follows from the same property of Ã. All but finitely many x ∈ X are in [−2−ε,2+ε], and there F_A(x) ≤ CF_Ã(x). ∎

**Proof of Theorem B.** A/A_0 is a rational function which is continuous and positive on [−2,2], hence between two positive constants on [−2−ε,2+ε]. By Lemma 8, Λ_A(J) < ∞ iff Λ_{A_0}(J) < ∞. Let 𝔪_i denote |X_i|²+|Y_i|²+|Z_i|²+tr S_i³ formed from the blocks of T_m(J), i ≥ i_0+2.

*A common step.* Let p_n → 1, q_n → 0, let G(N) be as in Lemma 7, and G'(N) as in Lemma 6. All blocks of G'(N) satisfy the hypothesis of Theorem A, and with F(G'(N)) = F(G(N)) and Lemma 7

(7.1) sup_NH(J(N)) < ∞ ⟺ sup_NF(G'(N)) < ∞ ⟺ sup_N(M+Σ)(G'(N)) < ∞ ⟺ Σ_{i≥i_0+2}𝔪_i < ∞.

For the last equivalence: the i-th term of (M+Σ)(G'(N)) is 𝔪_i for i_1+2 ≤ i ≤ N/m−4 (only A_{i−2},…,A_{i+1} and B_i, B_{i+1}, B_{i+2} occur, and their entries depend on coefficients with indices ≤ (i+4)m−1 < N); it is 0 for i < i_1−3 and for i > N/m+4 (all blocks are I, 0); and each of the at most 20 other terms is ≤ C, because all blocks are close to I, 0.

*Necessity.* Let Λ_{A_0}(J) < ∞. Then σ'_ac > 0 a.e. on [−2,2], since A_0√(4−x²) > 0 a.e.; the essential spectrum is [−2,2] because J ∈ 𝒥. By Fact 2 p_n → 1, q_n → 0. By Fact 1 the series Σ_k([Φ_{A_0}(J)−Φ_{A_0}(J_0)]_{kk}−4m log p_{k+1}) converges, so its partial sums are bounded. The terms with k < N−3m are the same for J(N) (Φ_{A_0} has degree 6m); for k > N+3m the terms of J(N) vanish; the at most 6m+3 terms between them are bounded uniformly in N. So sup_NH(J(N)) < ∞, and (7.1) gives Σ𝔪_i < ∞.

*Sufficiency.* Let p_n → 1, q_n → 0 and Σ𝔪_i < ∞. By (7.1) sup_NH(J(N)) < ∞. By Fact 1 H(J(N)) = Λ_{A_0}(J(N)) in the normalization used there, and Λ_{A_0}(J) ≤ liminf_NΛ_{A_0}(J(N)) < ∞. ∎

---

## 8. The Corollary

*m = 2.* T_2 = x²−2, U_2 = x, so T_2⁴U_2² = x²(x²−2)⁴; its zeros are ±√2 (multiplicity 4) and 0 (multiplicity 2). (J²)_{nn} = p_n²+q_n²+p_{n+1}², (J²)_{n,n+1} = p_{n+1}(q_n+q_{n+1}), (J²)_{n,n+2} = p_{n+1}p_{n+2}. ∎

*One-sided versions, J ∈ 𝒥.* If A ≤ CT_m⁴U_m² near [−2,2] and the condition of Theorem B holds, then Λ_{A_0}(J) < ∞ by Theorem B, and Λ_A(J) < ∞ by Lemma 8. If A ≥ cT_m⁴U_m² near [−2,2] and Λ_A(J) < ∞, then Λ_{A_0}(J) < ∞ by Lemma 8 (with the roles exchanged), and Theorem B gives the condition. ∎

---

## 9. Remarks, special cases, checks

1. *m = 1: comparison with the known case.* T_1 = x, U_1 = 1, A_i = p_{i+1}, B_i = q_i, V_i = 1. Theorem 8 of the sheet N149 (read after the proofs were on file) says: Λ_A(J) < ∞ iff p_n−1, q_n ∈ ℓ⁶, q_{n−1}+2q_n+q_{n+1} ∈ ℓ² and p_n+2p_{n+1}+p_{n+2}−4+½q_n² ∈ ℓ². This is equivalent to Σ𝔪_i < ∞. Indeed, if Σ𝔪_i < ∞, then by Lemma 3 (applied to cut-offs) E, B ∈ ℓ⁶, T, B⁺, P ∈ ℓ³, W, B⁺⁺ ∈ ℓ², Q_i = B_i²+E_iP_{i+1}+E_{i−1}P_{i−1} = B_i²+ℓ², and (3.2) reads −X_i = W_i+2(E_{i−2}+2E_{i−1}+E_i)+Q_i; so E_{i−2}+2E_{i−1}+E_i+½B_i² ∈ ℓ², and the shift of the index of q is harmless, since q_n²−q_{n+1}² = (q_n−q_{n+1})(q_n+q_{n+1}) ∈ ℓ². Conversely, the four conditions give B⁺ ∈ ℓ³ (Lemma 2), W_i = (P_{i+1}+P_i)−(P_i+P_{i−1}) = −½(B_{i+1}²−B_i²)+ℓ² ∈ ℓ², T ∈ ℓ³ (Lemma 2), and then X, Y, Z ∈ ℓ² by (3.2), (3.3), (3.5).
2. *Not trivial.* Let m = 1, q_n = (−1)^nβ_n, β_n = (n+n_0)^{−γ}. For p_n = 1−β_n²/8 the terms of M are O(n^{−8γ}+n^{−4γ−2}+n^{−2γ−4}), and S_n³ ≈ β_n⁶; so the condition is γ > 1/6, and it is the term Σ that decides. For p_n = 1 we have X_n = −β_n², and the condition is γ > 1/4; here M decides. So no condition on the sizes of |p_n−1| and |q_n| alone is exact.
3. *Σ cannot be omitted.* On a long interval let A_i = I+α+(−1)^iδ, B_i = (−1)^iβ with small constant commuting α, β, δ such that X = 0. Then Y = Z = 0 there, but F is ≈ (1/16)tr(4δ²+β²)³ > 0 per site. This is the contribution of the gap (of half-width √(4δ²+β²)) that opens at 0, for the weight x⁴.
4. *The transposes in Z_i.* If β and δ do not commute, μ_i ≈ −(−1)^i[β,δ] is of order 2 and alternates; since [β,δ] is antisymmetric, μ_{i+1}^T−μ_i is of order 3, but μ_{i+1}−μ_i is not.
5. *Constants.* F ≥ (1/16−o(1))(M+Σ) for η → 0, see the proof of Theorem A; by item 3 the constant 1/16 of Σ is the right one. No attempt was made to find η_0.
6. *Numerics* (evidence only; `check_identity.py`, `check_reduction.py`, `check_lib.py` and the outputs `.txt`):
 – Lemma 1 for random G, m = 1, 2, 3: F−(½M+C_3+Σθ_i) = O(10^{−15}); |θ_i| ≤ |g_i|⁴ holds.
 – Lemma 4 for slowly varying, non-commuting amplitudes, m = 2: the quotient of C_3 and the leading form is 0.982, 0.994, 0.998, 0.9990, 0.9996 for η = 0.1, 0.05, 0.025, 0.0125, 0.00625.
 – F/(M+Σ) for 3000 random profiles, m = 1, 2, 3: between 0.064 and 0.560 (the lower limit in item 5 is 0.0625).
 – Lemma 5 for m = 1,…,4; H(J) = F(T_m(J)) and the formulas of Lemma 6 for random two-sided perturbations, m = 1, 2, 3 (differences ≤ 10^{−9} and ≤ 10^{−13}).
 – Lemma 7: for p_n−1, q_n = O(n^{−0.4}) with resonant oscillation, m = 2, 3, the difference H(J(N))−F(G'(N)) is the same for four values of N (up to 10^{−8}).
 – Fact 1 in one case: J_0+b e_0e_0^T, b = 0.35, A = 2T_2⁴U_2²: series and integral agree to 12 digits.

---

## 10. Sources and literature

The proofs were on file at 09:31 PT. After that I looked at the sources (09:32–09:33 PT) and at the sheet N149, which was allowed. No text from a copy of this repository appeared in the searches.

*Imported facts, checked in the sources.*
- Fact 1: F. Nazarov, F. Peherstorfer, A. Volberg, P. Yuditskii, *On generalized sum rules for Jacobi matrices*, IMRN 2005, no. 3, 155–186, arXiv:math/0311469v3: Definition 1.1 (Λ_A, same normalization as in the statements file), the formulas for Φ' and a, (10), (11) (H_A(J(n)) = Λ_A(J(n)), a finite sum), Theorem 1.4 (Λ_A(J) < ∞ iff the series converges), Corollary 2.3 (liminf Λ_A(J(n)) ≥ Λ_A(J)); J(n) has the coefficients of J for indices < n and 1, 0 for indices ≥ n. All as used here.
- Fact 2: S. A. Denisov, *On Rakhmanov's theorem for Jacobi matrices*, Proc. Amer. Math. Soc. 132 (2004), 847–852 (there with [−1,1] and limits ½, 0): σ_ess = [−2,2] and σ'_ac > 0 a.e. on [−2,2] imply p_n → 1, q_n → 0. As used here.

*Related results.* For A = U_m² the condition T_m(J)−T_m(J_0) ∈ Hilbert–Schmidt is Theorem 6.4 of the first paper (A. Laptev, S. Naboko and O. Safronov for the first cases); the use of block Jacobi matrices, of T_m-type polynomials of J and of the different normal forms of the blocks A_i is standard since D. Damanik, R. Killip and B. Simon (Ann. of Math. 171 (2010)). Matrix-valued sum rules: F. Gamboa, J. Nagel, A. Rouault (arXiv:1601.08135), A. Rouault (arXiv:2006.03336, higher order on the circle), B. Missaoui (arXiv:2612.15714, free and periodic background, weight without zeros). Zeros of higher order for scalar measures on the circle: Simon–Zlatoš, Golinskii–Zlatoš, Lukic, Yan, Breuer–Simon–Zeitouni, and D. Piao (arXiv:2604.23032, 2605.06722, one critical point). I found no result with an exact condition on J for all J ∈ 𝒥 when A has a zero of multiplicity ≥ 4 in (−2,2) other than Theorem 8 of the sheet (the zero 0), and no two-sided estimate like Theorem A for matrix coefficients.

*Novelty verdict:* new as far as I can tell (short search: arXiv and web, not complete).
