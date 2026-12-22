Curated by Paata Ivanisvili

# Blind reconstruction A5 (N058, level 1): the Wolff energy is controlled by the square function, non-integer s, without compactness

Input: `blind_statements_A5.md` (md5 480963df5013eaab17eba3d0efa4bc4b) and the rules only. No other file of the folder, not the two papers, not the sheet, no git history. Work of 22 December 2026, task received 06:59 PT.

## 0. Verdicts

| Statement | Verdict |
|---|---|
| Theorem K | **VALID**, complete direct proof (Sections 1–5), for all finite ν with growth, no doubling assumption |
| Corollary L (a) | **VALID** (Section 6) |
| Corollary L (b), growth of μ | **VALID** (Section 7, step 1; it is implicit in the statement) |
| Corollary L (b), energy bound on cubes | **VALID** (Section 7, step 2) |
| Corollary L (b), L²(μ) bounds for T_{K,δ} | **VALID** (Section 7, step 3; uses the T1 theorem that the statement allows; its hypothesis is quoted inexactly there, see step 3) |

No correction of Theorem K and Corollary L; one correction to the description of the allowed T1 theorem (Section 7, step 3). No hints. No weak limits, no sequence of measures, no classification of measures with vanishing square function is used, and neither of the two forbidden black boxes.

**Route.** Let R_t(x) be the vector whose square is integrated in S_ν². Its derivative is DR_t(x) = t^{−s−1}(m_t·I−N_t), where m_t(x) is a smooth version of ν(B(x,t)), N_t ≥ 0 and tr N_t = t∂_tm_t. If R_t is small on most of a much smaller ball B(x,r), Taylor's formula shows that ν|_{B(x,r)} is close to x+V, V = the space where N_t ≈ m_t. The integer n = dim V is the only possible "dimension" of ν near x. If n > s, then tr N_t ≥ (s+c)m_t at all larger scales, so the density ν(B(x,t))/t^s increases with t. If n < s, a covering count shows that at most points near x the density increases when t decreases. In both cases the density at scale t is a small multiple of the density at another scale, and it is absorbed. Scales where R_t is not small are paid by S_ν².

## 1. Notation

B(x,r) are open balls. C denotes constants depending on d, s, φ only. All points x are in supp ν. Put
 R_t(x) = ∫(x−y)t^{−s−1}φ(|x−y|/t)dν(y), so S_ν² = ∫₀^∞|R_t|²dt/t,
 m_t(x) = ∫φ(|x−y|/t)dν(y) > 0, α(x,t) = t^{−s}m_t(x),
 ψ(u) = −uφ′(u) ≥ 0 (supported in [1,2]), N_t(x) = ∫ψ(|x−y|/t)e⊗e dν(y), e = (x−y)/|x−y|, B_t(x) = N_t(x)/m_t(x).
B_t(x) is a symmetric matrix ≥ 0. Since φ = 1 on [0,1), φ = 0 on [2,∞) and φ is non-increasing, m_t increases in t and
 ν(B(x,t)) ≤ m_t(x) ≤ ν(B(x,2t)), α(x,t) ≤ 2^sΛ, α(x,t′) ≥ (t/t′)^sα(x,t) for t′ ≥ t. (1.1)
As t∂_t[φ(|z|/t)] = ψ(|z|/t) and ∂_j[z_iφ(|z|/t)] = δ_{ij}φ(|z|/t)−ψ(|z|/t)z_iz_j/|z|²,
 **t∂_t log α(x,t) = tr B_t(x)−s, DR_t(x) = t^{−1}α(x,t)(I−B_t(x)).** (1.2)
Because of (1.1) it is enough to prove Theorem K with α(x,t) in place of ν(B(x,t))/t^s. For ϱ > 0 let W_ϱ = ∫∫_ϱ^∞α(x,t)²(dt/t)dν(x). As α ≤ min(2^sΛ,t^{−s}ν(ℝ^d)), W_ϱ < ∞. We show W_ϱ ≤ C(∫S_ν²dν+Λ²ν(ℝ^d)) with C independent of ϱ, and let ϱ → 0.

Averages: ⨍_{B}g dν = ν(B)^{−1}∫_Bg dν. **(1.3)** *For g ≥ 0 and r > 0: ∫⨍_{B(x,r)}g dν dν(x) ≤ C_d∫g dν.* Indeed the left side is ∫g(z)∫_{B(z,r)}ν(B(x,r))^{−1}dν(x)dν(z); cover B(z,r) by C_d balls B_i of radius r/2; for x ∈ B_i we have B_i ⊂ B(x,r), so the inner integral is ≤ Σ_iν(B_i)/ν(B_i) ≤ C_d.

**Doubling scales.** C₀ := 10^{s+1}, 𝒟(x) := {t > 0 : m_{10t}(x) ≤ C₀m_t(x)}, a closed set in (0,∞). If t ∉ 𝒟(x), then α(x,10t) > 10α(x,t). If t ∈ 𝒟(x), then ν(B(x,10t)) ≤ C₀m_t(x).

**Parameters.** Let N₊ be the least integer > s and N₋ = N₊−1 < s; σ := s−N₋ > 0. (Here s ∉ ℤ is used.) c₁ := min(¼,(N₊−s)/(2N₊)), c₂ := (N₊−s)/2 ≤ ½. j := 2N₊+5; J > j+1 an integer with (J−j−1)c₂/2 ≥ s(j+1)+2. Then λ, κ, ε ∈ (0,1) are chosen in this order, all depending on d, s, φ only: λ small, κ small depending on λ, ε small depending on κ.

## 2. Two lemmas

**Lemma 1 (small R_τ forces flatness at smaller scales).** *Let τ ∈ 𝒟(x), 0 < ρ ≤ τ, and*
 ⨍_{B(x,ρ)}|R_τ|²dν+|R_τ(x)|² ≤ ε²α(x,τ)². (2.1)
*Let M_ρ := ⨍_{B(x,ρ)}((z−x)/ρ)⊗((z−x)/ρ)dν(z), and let W be the span of the eigenvectors of B_τ(x) with eigenvalues b, |1−b| ≥ c₁. Then*
 ⟨M_ρw,w⟩ ≤ γ²|w|² for w ∈ W, γ² := C(ε²(τ/ρ)²+(ρ/τ)²).
*Proof.* The kernel zτ^{−s−1}φ(|z|/τ) has second derivatives ≤ Cτ^{−s−2}1_{|z|≤2τ}. So for |z−x| < ρ ≤ τ, by (1.2),
 |R_τ(z)−R_τ(x)−τ^{−1}α(x,τ)(I−B_τ(x))(z−x)| ≤ C(ρ/τ)²τ^{−s}ν(B(x,4τ)) ≤ CC₀(ρ/τ)²α(x,τ).
With (2.1), ⨍_{B(x,ρ)}|(I−B_τ(x))(z−x)|²dν(z) ≤ Cτ²(ε²+(ρ/τ)⁴), i.e. tr[(I−B_τ)M_ρ(I−B_τ)] ≤ C(ε²(τ/ρ)²+(ρ/τ)²). If w ∈ W, then w = (I−B_τ)v with v ∈ W, |v| ≤ c₁^{−1}|w|, and ⟨M_ρw,w⟩ = ⟨(I−B_τ)M_ρ(I−B_τ)v,v⟩. ∎

**Lemma 2 (growth).** *Let 0 < τ₀ < τ₁, 0 < c ≤ 1, and suppose that for every τ ∈ [τ₀,τ₁] either τ∂_τlog α(x,τ) ≥ c or α(x,10τ) ≥ 10α(x,τ). Then α(x,τ₁) ≥ 10^{−s−1}(τ₁/τ₀)^{c/2}α(x,τ₀).*
*Proof.* f(u) = log α(x,e^u) is C¹. Let u_i = log τ_i and let u* be the largest u ∈ [u₀,u₁] with f(u) ≥ f(u₀)+(c/2)(u−u₀). Suppose u* < u₁−log 10. Then there is equality at u*. If f′(u*) ≥ c, the inequality holds also slightly to the right of u*; if f(u*+log 10) ≥ f(u*)+log 10, it holds at u*+log 10. Both contradict the choice of u*. So u* ≥ u₁−log 10, and by (1.1) f(u₁) ≥ f(u*)−s log 10. ∎

## 3. The alternative at (x,t)

Fix x ∈ supp ν, t > 0. Let 𝐈 = [t/κ,t/κ^J].

**Case β (R is not small).** *There are τ ∈ 𝐈∩𝒟(x) and an integer i ≥ 1 with ρ = 2^it ≤ τ such that (2.1) fails.* Then
 α(x,t)² ≤ C(κ,ε)·𝔅(x,t), 𝔅(x,t) := ∫_t^{2t/κ^J}[|R_{τ′}(x)|²+Σ_{1≤i≤I₀}⨍_{B(x,2^it)}|R_{τ′}|²dν]dτ′/τ′, 2^{I₀} ≥ κ^{−J}. (3.1)
*Proof.* |τ∂_τR_τ(z)| ≤ Cτ^{−s}ν(B(z,2τ)). For z ∈ B(x,ρ), τ′ ∈ [τ/2,3τ/2]: B(z,2τ′) ⊂ B(x,4τ), and ν(B(x,4τ)) ≤ C₀m_τ(x). So |R_{τ′}(z)−R_τ(z)| ≤ C|log(τ′/τ)|α(x,τ) ≤ (ε/4)α(x,τ) if |log(τ′/τ)| ≤ cε. Hence for these τ′ the left side of (2.1) with τ′ in place of τ is ≥ (ε²/4)α(x,τ)². Integrate over τ′; and α(x,t) ≤ κ^{−Js}α(x,τ) by (1.1).

*From now on let (x,t) be not in case β:* (2.1) holds for all τ ∈ 𝐈∩𝒟(x), ρ = 2^it ≤ τ, i ≥ 1. Let 𝐓 be the smallest element of 𝐈∩𝒟(x), if this set is not empty.

**Case α₁.** *𝐈∩𝒟(x) = ∅ or 𝐓 > t/κ^j.* Then α(x,10τ) ≥ 10α(x,τ) for all τ ∈ [t/κ,t/κ^j]. By Lemma 2 (c = 1) and (1.1), α(x,t/κ^j) ≥ 10^{−s−1}κ^{−(j−1)/2}α(x,t/κ) ≥ 10^{−s−1}κ^{−(j−1)/2+s}α(x,t), so
 α(x,t) ≤ 10^{s+1}κ²α(x,t/κ^j). (3.2)

If 𝐓 ≤ t/κ^j, let n be the number of eigenvalues of B_𝐓(x) in (1−c₁,1+c₁). Either n ≥ N₊ or n ≤ N₋.

**Case α₂.** *𝐓 ≤ t/κ^j, n ≥ N₊.* Claim: α(x,t) ≤ 10^{s+1}κ²α(x,t/κ^J). (3.3)
*Proof.* Let τ ∈ [𝐓/κ,t/κ^J]. If τ ∉ 𝒟(x), α(x,10τ) ≥ 10α(x,τ). Let τ ∈ 𝒟(x). Choose i ≥ 1 with ρ = 2^it ∈ [2𝐓,4𝐓); then ρ ≤ 4κτ ≤ τ, and ρ/τ ≥ κ^J. Since ψ(|x−y|/𝐓) ≠ 0 only for 𝐓 ≤ |x−y| < 2𝐓, where e⊗e ≤ 𝐓^{−2}(x−y)⊗(x−y),
 N_𝐓(x) ≤ ‖ψ‖_∞(ρ/𝐓)²ν(B(x,ρ))M_ρ, so B_𝐓(x) ≤ 16‖ψ‖_∞C₀M_ρ, (3.4)
because ν(B(x,ρ)) ≤ ν(B(x,10𝐓)) ≤ C₀m_𝐓(x). By Lemma 1 (for τ, ρ), on the space W = W_τ, ⟨B_𝐓w,w⟩ ≤ C(ε²κ^{−2J}+κ²)|w|² ≤ ½|w|², if κ is small and ε ≤ κ^{J+1}. On the span of the eigenvectors of B_𝐓(x) with eigenvalues in (1−c₁,1+c₁), of dimension n ≥ N₊, the form is ≥ ¾|w|². So dim W_τ ≤ d−N₊, that is, B_τ(x) has at least N₊ eigenvalues ≥ 1−c₁. By (1.2) τ∂_τlog α(x,τ) ≥ N₊(1−c₁)−s ≥ c₂. So Lemma 2 applies on [𝐓/κ,t/κ^J] with c = c₂:
 α(x,t/κ^J) ≥ 10^{−s−1}κ^{−(J−j−1)c₂/2}α(x,𝐓/κ) ≥ 10^{−s−1}κ^{−(J−j−1)c₂/2+s(j+1)}α(x,t),
since t/(𝐓/κ) ≥ κ^{j+1}. The choice of J gives (3.3).

**Case γ.** *𝐓 ≤ t/κ^j, n ≤ N₋.* Let Γ_t be the set of the x for which (x,t) is in case γ. It is treated in Section 4 by an integration in x.

## 4. Case γ: low dimension

**Lemma 3.** *If x ∈ Γ_t, there is a set X ⊂ B(x,2t), ν(X) ≤ 2λν(B(x,2t)), such that*
 α(z,κt) ≥ λ′κ^{−σ}t^{−s}ν(B(x,2t)) for all z ∈ B(x,2t)∖X, λ′ = λ′(λ,d,s,φ) > 0 independent of κ.
*Proof.* Lemma 1 with τ = 𝐓, ρ = 2t: κ^j ≤ t/𝐓 ≤ κ, so γ² ≤ C(ε²κ^{−2j}+κ²) ≤ Cκ². Let V be the span of the eigenvectors of B_𝐓(x) with eigenvalues in (1−c₁,1+c₁), dim V = n ≤ N₋, W = V^⊥, P_W the orthogonal projection. Then ∫_{B(x,2t)}|P_W(z−x)|²dν(z) ≤ dγ²(2t)²ν(B(x,2t)) ≤ Cκ²t²ν(B(x,2t)). So outside a set of measure ≤ λν(B(x,2t)) we have |P_W(z−x)| ≤ h := Cλ^{−1/2}κt. The set {z ∈ B(x,2t) : |P_W(z−x)| ≤ h} is covered by at most C(1/κ)^n(1+h/(κt))^{d−n} ≤ C_λκ^{−n} balls B_i of radius κt/2, with C_λ independent of κ. Let λ′ := λ/C_λ and let X₂ be the set of the z in this set with ν(B(z,κt)) ≤ λ′κ^nν(B(x,2t)). If z ∈ X₂∩B_i, then B_i ⊂ B(z,κt), so ν(B_i) ≤ λ′κ^nν(B(x,2t)); summing, ν(X₂) ≤ λν(B(x,2t)). For all other z, α(z,κt) ≥ (κt)^{−s}ν(B(z,κt)) ≥ λ′κ^{n−s}t^{−s}ν(B(x,2t)), and n−s ≤ −σ. ∎

**Lemma 4.** ∫_{Γ_t}α(x,t)²dν(x) ≤ 4λ′^{−2}κ^{2σ}∫α(z,κt)²dν(z)+Cλ∫α(z,4t)²dν(z), C = C(d,s).
*Proof.* Divide ℝ^d into cubes Q of diameter t. For each Q with Q∩Γ_t ≠ ∅ choose x_Q ∈ Q∩Γ_t with ν(B(x_Q,2t)) ≥ ½sup_{x∈Q∩Γ_t}ν(B(x,2t)), and let X_Q be the set X of Lemma 3 for x_Q. Every z ∈ Q∩Γ_t lies in B(x_Q,2t) and α(z,t) ≤ t^{−s}ν(B(z,2t)) ≤ 2t^{−s}ν(B(x_Q,2t)). If z ∉ X_Q, then α(z,t) ≤ 2λ′^{−1}κ^σα(z,κt); this gives the first term. Moreover
 ∫_{X_Q}α(z,t)²1_{Q∩Γ_t}dν ≤ 4t^{−2s}ν(B(x_Q,2t))²·2λν(B(x_Q,2t)) ≤ 8·4^{2s}λ∫_{B(x_Q,2t)}α(z,4t)²dν(z),
since α(z,4t) ≥ (4t)^{−s}ν(B(z,4t)) ≥ (4t)^{−s}ν(B(x_Q,2t)) for z ∈ B(x_Q,2t). The balls B(x_Q,2t) have bounded overlap. ∎

## 5. End of the proof of Theorem K

For all t ≥ ϱ and ν-almost all x one of the cases β, α₁, α₂, γ holds. (All sets are defined by conditions on functions that are continuous or Borel in (x,t) and on τ in compact intervals, so they are measurable.) By (3.1)–(3.3) and Lemma 4
 W_ϱ ≤ C(κ,ε)∫∫₀^∞𝔅(x,t)(dt/t)dν(x)+10^{2s+2}κ⁴Σ_{M∈{κ^{−j},κ^{−J}}}∫∫_ϱ^∞α(x,Mt)²(dt/t)dν(x)
 +4λ′^{−2}κ^{2σ}∫∫_ϱ^∞α(z,κt)²(dt/t)dν(z)+Cλ∫∫_ϱ^∞α(z,4t)²(dt/t)dν(z).
– By (1.3) and Fubini, the first term is ≤ C(κ,ε)∫S_ν²dν (for given τ′ the variable t runs through [κ^Jτ′/2,τ′], and the number I₀ of radii is finite).
– The second and the fourth term are ≤ (2·10^{2s+2}κ⁴+Cλ)W_ϱ, because Mt, 4t ≥ ϱ.
– The third is ≤ 4λ′^{−2}κ^{2σ}(W_ϱ+∫∫_{κϱ}^ϱα²(dt/t)dν) ≤ 4λ′^{−2}κ^{2σ}(W_ϱ+4^sΛ²log(1/κ)ν(ℝ^d)).
Choose λ with Cλ ≤ ⅛ (this fixes λ′), then κ such that 2·10^{2s+2}κ⁴ ≤ ⅛, 4λ′^{−2}κ^{2σ} ≤ ⅛ and the smallness conditions in case α₂ hold, then ε ≤ κ^{J+1} small. As W_ϱ < ∞, we get W_ϱ ≤ C(∫S_ν²dν+Λ²ν(ℝ^d)). Let ϱ → 0. ∎

*Where the hypotheses are used.* s ∉ ℤ: c₂ > 0 in case α₂ and σ > 0 in case γ. For integer s and n = s neither case gives a gain, as it must be (Lebesgue measure on an s-plane: R_t = 0 in the interior, α constant). The growth Λ is used only at the lower end t ≈ ϱ.

## 6. Corollary L (a)

**Lemma 5.** *Let ν be a finite measure, 𝓔(ν) := ∫∫₀^∞(ν(B(x,t))/t^s)²(dt/t)dν(x). For K ∈ 𝒦(s,1), δ > 0: ∫|T_{K,δ}ν|²dν ≤ C(s)𝓔(ν).*
*Proof.* Let a_i(x) = 2^{−is}ν(B(x,2^i)), i ∈ ℤ; Σ_ia_i(x)² ≤ C∫₀^∞(ν(B(x,t))/t^s)²dt/t. Write
 ∫|T_{K,δ}ν|²dν = ∭_{|x−y|>δ,|x−z|>δ}K(x−y)K(x−z) = ∭_{G}+∭_{H},
G: all three distances > δ; H: |x−y|, |x−z| > δ ≥ |y−z|. Everything converges absolutely, as |K| ≤ δ^{−s} there.
*H:* |x−y| ≤ 2|x−z| ≤ 4|x−y|, and z ∈ B(y,2|x−y|), so |∭_H| ≤ C∬_{|x−y|>δ}|x−y|^{−2s}ν(B(y,2|x−y|))dν(x)dν(y). Decomposing in 2^{i−1} ≤ |x−y| < 2^i and using ν(B(y,2^i)) ≤ ν(B(y,2^{i+1})), this is ≤ C∫Σ_ia_{i+1}(y)²dν(y) ≤ C𝓔(ν).
*G:* G is symmetric, so by permuting the variables and K(−u) = −K(u),
 ∭_G = ⅓∭_Gp, p = K(x−y)K(x−z)+K(y−x)K(y−z)+K(z−x)K(z−y).
p is symmetric; consider the part of G where |x−y| is the smallest distance. There |x−z| ≤ 2|y−z| ≤ 4|x−z|, and
 p = K(x−y)[K(x−z)−K(y−z)]+K(z−x)K(z−y), |p| ≤ C(|x−y|^{1−s}|x−z|^{−s−1}+|x−z|^{−2s}).
(If |x−y| ≤ ½|x−z| use the mean value theorem on the segment from x−z to y−z; if not, use |K(u)| ≤ |u|^{−s}.) The second term is estimated as H. For the first, with 2^{i−1} ≤ |x−z| < 2^i and |x−y| ≤ |x−z|,
 ∫_{|x−y|<2^i}|x−y|^{1−s}dν(y) ≤ CΣ_{l≥0}2^{i−l}a_{i−l}(x), so the integral is ≤ C∫Σ_iΣ_{l≥0}2^{−l}a_i(x)a_{i−l}(x)dν(x) ≤ C∫Σ_ia_i²dν
by the Cauchy–Schwarz inequality. ∎

Corollary L (a) is Lemma 5 together with Theorem K. ∎

## 7. Corollary L (b)

Let μ and N be as in (b), f real or complex.

**Step 1: growth.** *μ(B(x,r)) ≤ C_*Nr^s for all x, r, with C_* = C_*(d,s,φ).*
*Proof.* (i) *Let A₁, A₂ be Borel sets of diameter ≤ r/40, contained in a ball of radius r, at distance ≥ r/10 from each other. Then μ(A₁)μ(A₂) ≤ C₃N²r^{2s}.* For x ∈ A₁, t ∈ [2r,4r] we have |x−y| < t for y ∈ A₂, so φ = 1 and the vector in S_{1_{A₂}μ}(x) is t^{−s−1}∫_{A₂}(x−y)dμ(y). Its length is ≥ t^{−s−1}(r/10−r/40)μ(A₂). So S_{1_{A₂}μ}² ≥ c(μ(A₂)/r^s)² on A₁, and cμ(A₁)μ(A₂)²r^{−2s} ≤ N²μ(A₂).
(ii) Let B be a ball of radius r with μ(B) = A·N·r^s. Cover B by C_d sets of diameter ≤ r/40. Let A₁ be one of largest measure, μ(A₁) ≥ μ(B)/C_d. Every set A₂ of the cover at distance ≥ r/10 from A₁ has μ(A₂) ≤ C₃N²r^{2s}C_d/μ(B) = C₃C_dA^{−2}μ(B). The other sets lie in a ball B′ of radius r/2 whose centre is in B. So μ(B′) ≥ (1−C₄A^{−2})μ(B), and μ(B′) = A′N(r/2)^s with A′ ≥ 2^s(1−C₄A^{−2})A.
(iii) Suppose A ≥ A₀, A₀ = A₀(d,s,φ) large. Iterating (ii) we get balls B_i of radius 2^{−i}r, the centre of B_{i+1} in B_i, with A_i ≥ 2^{is/2}A and μ(B_i) ≥ Π_l(1−C₄2^{−ls}A^{−2})μ(B) ≥ ½μ(B). The centres converge to a point x₀, and every ball around x₀ contains some B_i. So μ({x₀}) ≥ ½μ(B) > 0, a contradiction. So A < A₀. (If N = 0, the same argument gives μ = 0.) ∎

**Step 2.** For a cube Q let ν = μ|_Q. It is finite with growth C_*N, and ∫S_ν²dν ≤ ∫S_{1_Qμ}²dμ ≤ N²μ(Q). Theorem K gives the energy bound in (b).

**Step 3.** Let N > 0 and μ′ = μ/N, so μ′(B(x,r)) ≤ C_*r^s. K(x−y) is a Calderón–Zygmund kernel of dimension s with constants depending on d, s only. By (a) for ν = μ|_Q, ∫_Q|T_{K,δ}(1_Qμ)|²dμ ≤ CN²μ(Q), that is
 ∫_Q|T_{K,δ}(1_Qμ′)|²dμ′ ≤ Cμ′(Q) for all cubes Q and δ > 0. (7.1)
*The T1 theorem in the source.* X. Tolsa, Adv. Math. 164 (2001), Theorem 1.3 (checked in arXiv:math/0006039; there the measure satisfies μ(B(x,r)) ≤ C₀r^n with a fixed real n, 0 < n ≤ d): *if T is a Calderón–Zygmund operator that is weakly bounded, |⟨T_ε1_Q,1_Q⟩| ≤ Cμ(ϱQ), and T_ε(1), T_ε*(1) ∈ BMO_ϱ(μ) uniformly in ε > 0 for some ϱ > 1, then the T_ε are bounded on L²(μ) uniformly in ε.* So the hypothesis is not literally "testing on cubes"; it follows from (7.1) as follows.
– *Weak boundedness:* ⟨T_{K,δ}(1_Qμ′),1_Q⟩ = 0, because K is odd.
– *BMO with ϱ = 2:* let Q be a cube with side length l and centre x_Q ∈ supp μ. T_{K,δ}(1) is defined modulo constants; put c_Q = T_{K,δ}(1_{(2Q)^c}μ′)(x_Q). For x ∈ Q, |T_{K,δ}(1_{(2Q)^c}μ′)(x)−c_Q| ≤ I₁+I₂,
 I₁ = ∫_{(2Q)^c}|K(x−y)−K(x_Q−y)|dμ′(y), I₂ = ∫_{(2Q)^c}|K(x_Q−y)|·|1_{|x−y|>δ}−1_{|x_Q−y|>δ}|dμ′(y).
For y ∉ 2Q: |x_Q−y| ≥ l, |x−y| ≥ l/2, |x−x_Q| ≤ l₁ := √d·l. The integrand of I₁ is ≤ Cl|x_Q−y|^{−s−1} (mean value theorem if |x−x_Q| ≤ ½|x_Q−y|; otherwise |x_Q−y| ≤ 2l₁ and both terms are ≤ Cl^{−s}). So I₁ ≤ CΣ_{i≥0}l(2^il)^{−s−1}(2^{i+1}l)^s ≤ C. In I₂ only y with | |x_Q−y|−δ | ≤ l₁ count. If δ ≥ 2l₁, then |K(x_Q−y)| ≤ (δ/2)^{−s} there, and the measure of these y is ≤ C_*(2δ)^s; if δ < 2l₁, then |K(x_Q−y)| ≤ l^{−s}, and the measure is ≤ C_*(3l₁)^s. So I₂ ≤ C. By (7.1) for 2Q, ∫_Q|T_{K,δ}(1_{2Q}μ′)|dμ′ ≤ μ′(Q)^{1/2}(Cμ′(2Q))^{1/2} ≤ Cμ′(2Q). So ∫_Q|T_{K,δ}(1)−c_Q|dμ′ ≤ Cμ′(2Q). The adjoint is −T_{K,δ}.
Hence f ↦ T_{K,δ}(fμ′) is bounded on L²(μ′), with a constant that depends only on the constants in the hypotheses, that is on d, s, φ. As T_{K,δ}(fμ) = N·T_{K,δ}(fμ′) and the norms of L²(μ) and L²(μ′) are proportional, f ↦ T_{K,δ}(fμ) has norm ≤ CN on L²(μ). ∎

## 8. Checks

*Degenerate cases.* N₋ = 0 (s < 1): in Lemma 3 V = {0} is possible; then most of ν|_{B(x,2t)} lies in a ball of radius Cλ^{−1/2}κt, and the count is C_λ. N₊ = d is allowed (n ≤ d). For ν without mass at small scales or with ν(B(x,10t)) ≫ ν(B(x,t)) the scale t is not doubling and is absorbed by larger scales (case α₁ or Lemma 2); no doubling property of ν is assumed anywhere. At a scale where one of the directions is lost when t decreases, B_t may have eigenvalues that are neither near 0 nor near 1 although R_t = 0 (a square lattice of short parallel segments). This does no harm: the proof uses only the number of eigenvalues near 1.

*Order of the parameters.* c₁, c₂, j, J depend on s only; λ on d, s; λ′ = λ/C_λ, where C_λ depends on λ and on the constant in Lemma 1 (so on C₀, c₁, φ), not on κ; then κ; then ε. No parameter depends on ν, Λ or ϱ.

*Numerics* (`code_blind_A5/`, evidence only). `matrix_check.py`: (1.2) agrees with finite differences to 10^{−7}. For a digit set in ℝ² with a line-like, a square-like and a line-like block of scales, |R_t|/α ≈ 0.3 where a direction appears as t decreases, and R_t ≈ 0 where a direction disappears, as in the proof: the local maxima of the density are paid by R_t. `energy_vs_square.py`: digit sets that alternate between blocks of L scales of dimension a < s and b > s (d = 1, 2, s = 0.3, 0.5, 0.8, 1.2, 1.5, L = 1, …, 8), integrals truncated at the finest scale: the quotient of the two sides of Theorem K (C = 1) is between 1.0 and 5.3; for s = 0.3 and s = 0.5, where there are at least 26 scales, the quotient without the term Λ² grows with L from about 6 or 7 to about 12 and stays there.

## 9. Literature (searched after the first version was on file; no text from an older copy of this repository appeared)

- B. Jaye, F. Nazarov, X. Tolsa, *The measures with an associated square function operator bounded in L²* (arXiv:1612.04754; Adv. Math. 339 (2018)): the first part of (b), by compactness (as reported in the statements file; only the abstract was read). Not used here.
- V. Chousionis, L. Prat, X. Tolsa, *Square functions of fractional homogeneity and Wolff potentials* (arXiv:1410.5272): for non-integer s the Wolff energy is comparable with the square function of the differences ν(B(x,r))/r^s−ν(B(x,2r))/(2r)^s. This is the second result excluded by the rules. Not used here.
- X. Tolsa, Adv. Math. 164 (2001), Theorem 1.3: used in Section 7, step 3, in the form of the source, which differs from the description in the statements file (weak boundedness and BMO_ϱ instead of testing on cubes). The statements file should be corrected at this point; the theorem suffices.
A direct proof of Theorem K was not found in the literature (short search).
