Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1): doubled resonances, planar projections, a sufficient condition

Mon 21 Dec 2026 (Pacific time); first draft 22:17, final version 22:38. **Level 1**: I read only `blind_statements_A2.md`, `blind_statements_A.md`, my own `blind_reconstruction_A.md`, the rules file, and published papers. No other file of the target folder was opened or listed; no git history, no keyword search of the repository.

## 0. Verdicts

| Statement | Verdict | Proof |
|---|---|---|
| Theorem A (i), (ii), (iii) | **VALID** | §3 |
| Theorem B | **VALID** | §4 |
| Proposition C | **VALID** | §5 |
| Corollary D | **VALID** | §5 |
| Corollary D′ | **VALID** | §5 |
| Theorem E | **VALID**; the bound is not sharp, see (S) below | §6 |
| Theorem E′ | **VALID** | §6 |
| Proposition F | **VALID** | §7 |

All proofs are complete and self-contained. No statement needs a correction or a further hypothesis. Remarks on the formulation:

- **(S) Theorem E can be sharpened at no cost.** The system has a mirror symmetry (f_2 = σf_1σ for a reflection σ whose axis is parallel to e_0). It identifies *all* first-return words in pairs, not only 12 and 21. So z_q may be replaced by the smaller number 2^{1−q}(2^q−1)^{1/2}, and the bound becomes the closed form D_q^+(Π_{e_0}μ) ≤ log(2^q−1)/(2(q−1)log(1/λ)); for q = 2 this is log 3/(2 log(1/λ)), against s = log 4/(2 log(1/λ)). For q = 2 this value is exact for λ ≤ 1/40 and a.e. γ (§8.1, §8.2).
- **Hypotheses that are not used:** "there is an exact relation" in Proposition C (without relations both sides are true); log θ/log c ∉ ℚ in Corollary D′; γ/π ∉ ℚ in E, E′ except for the density of the directions; the words "no exact relations" in the title of Proposition F.
- The G_δ sets in A(iii) and E may depend on q in the statement; one set works for all q > 1 (§8.4).

**Route.** (1) If ν dominates a countable sum of its own affine images, ν ≥ Σm_aT_aν, then so does every antichain of words, and equal maps may be merged. (2) If Σm_a^q r_a^{−T_0} = 1 and two different words have the same map, merging makes a finite sum > 1 because (x+y)^q > x^q+y^q; hence D_q^+(ν) < T_0/(q−1) (Lemma 3). (3) On the line the alphabet consists of the primitive resonant pairs and the sum is ψ(q); in the plane it consists of the words whose rotation number returns to 0 for the first time, and the sum is the return probability of a random walk. (4) The doubled resonance, resp. the choice of e_0, produces the two words with equal maps.

## 1. Notation and general lemmas

For a finite Borel measure ν with bounded support in ℝ^d, q > 1 and r > 0 let I_q(ν,r) = ∫ν(B(x,r))^{q−1}dν(x) (closed balls), so I_2(ν,r) = 𝒞_ν(r). I_q(ν,·) is non-decreasing. Tν is the push-forward; ν ≥ ν′ means ν(A) ≥ ν′(A) for all Borel A.

**Fact A.** If ν ≥ Σ_eν_e, where ν_e has mass m_e and is concentrated on a set J_e of diameter ≤ r, then I_q(ν,r) ≥ Σ_em_e^q. *Proof.* For x ∈ J_e, ν(B(x,r)) ≥ ν(J_e) ≥ m_e. Integrate against ν_e and sum. ∎

**Fact B (domination).** If ν ≥ cTν̃ with c > 0 and a similarity T of ratio r_0, then I_q(ν,r_0r) ≥ c^qI_q(ν̃,r) and sup_xν(B(x,r_0r)) ≥ c sup_xν̃(B(x,r)). So D_q^±(ν) ≤ D_q^±(ν̃) and dim_∞ν ≤ dim_∞ν̃. ∎

**Words.** For a finite or countable alphabet 𝒜, ∅ is the empty word and x⁻ is x without its last letter. Two words are *incomparable* if neither is a prefix of the other; an *antichain* is a set of pairwise incomparable words. Quantities m_a, r_a, p_i, λ_i, P_i are extended to words multiplicatively, maps by composition.

**Lemma 1.** Let f_i (i ∈ I, |I| ≥ 2) be similarities of ℝ^d with ratios λ_i ∈ (0,1), strongly separated, with weights p_i > 0; let q > 1 and Σp_i^qλ_i^{−τ} = 1. Then τ > 0 and D_q(μ) = τ/(q−1). More precisely, with δ = min_{i≠j}dist(f_i(E),f_j(E)), R = diam E, λ_min = min λ_i: I_q(μ,r) ≤ (r/δ)^τ for all r > 0 and I_q(μ,r) ≥ (λ_min r/R)^τ for r < R.

*Proof.* τ exists, is unique and positive, since Σp_i^qλ_i^{−x} increases strictly from Σp_i^q < 1 to ∞. If u, u′ are incomparable with longest common prefix w, then f_u(E) ⊂ f_wf_i(E), f_{u′}(E) ⊂ f_wf_j(E) with i ≠ j, so dist(f_u(E),f_{u′}(E)) ≥ δλ_w > 0. For 0 < ρ < 1 let 𝒲(ρ) = {u : λ_u ≤ ρ < λ_{u⁻}}. Every infinite word has exactly one prefix in 𝒲(ρ); so 𝒲(ρ) is a finite antichain, the sets f_u(E), u ∈ 𝒲(ρ), partition E, μ(f_u(E)) = p_u, and Σ_{𝒲(ρ)}P_u = 1 for P_i = p_i^qλ_i^{−τ}. As p_u^q = P_uλ_u^τ and λ_minρ < λ_u ≤ ρ, we get (λ_minρ)^τ ≤ Σ_{𝒲(ρ)}p_u^q ≤ ρ^τ. *Upper bound:* for r < δ take ρ = r/δ. Two different elements of 𝒲(ρ) have a common prefix w with λ_w > ρ, so their pieces are more than r apart, and I_q(μ,r) ≤ Σp_u^q ≤ (r/δ)^τ; for r ≥ δ the bound is trivial. *Lower bound:* take ρ = r/R and use Fact A for the measures p_uf_uμ. ∎

*Natural weights* p_i = λ_i^s, s = dim E: then τ = s(q−1), so D_q(μ) = s for all q > 1. Also dim_∞μ = s: for u ∈ 𝒲(r/δ) and x ∈ f_u(E), μ(B(x,r)) ≤ λ_u^s ≤ (r/δ)^s; a ball B(x,r) that meets E lies in some B(x′,2r), x′ ∈ E; and μ(B(x,r)) ≥ (λ_min r/R)^s for x ∈ E, r < R.

**Lemma 2.** Let 𝒜 be countable, m_a > 0, T_a(x) = r_ax+b_a with 0 < r_a < 1 (a ∈ 𝒜), and let ν be a probability measure on ℝ with bounded support such that

    ν ≥ Σ_{a∈𝒜} m_a T_aν.                                                                  (1)

(a) ν ≥ Σ_{x∈S}m_xT_xν for every finite antichain S of words over 𝒜.
(b) Let S be a finite antichain of non-empty words, divided into classes C by the relation T_x = T_y; let T_C, r_C be the common map and its ratio, m_C = Σ_{x∈C}m_x. If T ∈ ℝ and Σ_Cm_C^qr_C^{−T} ≥ 1, then T ≥ 0 and D_q^+(ν) ≤ T/(q−1).

*Proof.* (a) Induction on the maximal length. S = {∅} is trivial. Otherwise S = ∪_{a∈𝒜_0}aS_a with 𝒜_0 finite and antichains S_a of shorter words, and Σ_{x∈S}m_xT_xν = Σ_{a∈𝒜_0}m_aT_a(Σ_{y∈S_a}m_yT_yν) ≤ Σ_{a∈𝒜_0}m_aT_aν ≤ ν.
(b) By (a), ν ≥ Σ_Cm_CT_Cν; so Σm_C ≤ 1, hence Σm_C^q ≤ 1, which gives T ≥ 0, and (1), (a) hold for the finite alphabet 𝒞 of classes. Let R = diam supp ν. If R = 0, then I_q = 1 and D_q^+(ν) = 0. Let R > 0, r_0 = min r_C, 0 < ρ < 1, and W(ρ) = {words c over 𝒞 : r_c ≤ ρ < r_{c⁻}}. This finite antichain arises from {∅} by finitely many steps in which a word c is replaced by its children cC, C ∈ 𝒞. With w(c) = m_c^qr_c^{−T} such a step multiplies the term w(c) by Σ_Cw(C) ≥ 1. So Σ_{W(ρ)}w(c) ≥ 1. Since m_cT_cν lives on a set of diameter r_cR ≤ ρR and r_c > r_0ρ, Fact A gives I_q(ν,ρR) ≥ Σ_{W(ρ)}m_c^q = Σ_{W(ρ)}w(c)r_c^T ≥ (r_0ρ)^T for every ρ ∈ (0,1). Take logarithms, divide by (q−1)log(ρR) < 0 and let ρ → 0. ∎

**Lemma 3 (merging gives a strict drop).** Assume (1), q > 1, T_0 > 0 and Σ_{a∈𝒜}m_a^qr_a^{−T_0} = 1. If two different words a ≠ b over 𝒜 have T_a = T_b, then D_q^+(ν) < T_0/(q−1).

*Proof.* As r_a = r_b, and proper prefixes have strictly larger ratios, a and b are incomparable (and non-empty). Let V be the finite set of all proper prefixes of a and of b, and S = {vc : v ∈ V, c ∈ 𝒜, vc ∉ V}. Then a, b ∈ S (a = a⁻c with a⁻ ∈ V, and a ∉ V). S is an antichain: if s ∈ S were a proper prefix of vc ∈ S, it would be a prefix of v, hence in V. Put w(x) = m_x^qr_x^{−T_0}. The words vc (v ∈ V, c ∈ 𝒜) are pairwise different and comprise S and V∖{∅}; so Σ_Vw = Σ_{v∈V}Σ_cw(vc) = Σ_{V∖{∅}}w + Σ_Sw, i.e. Σ_Sw = w(∅) = 1. Merge a and b: since (x+y)^q > x^q+y^q for x, y > 0,

    Σ_{S∖{a,b}}w + (m_a+m_b)^qr_a^{−T_0} > 1.

The same holds for a finite subset S_0 ∋ a, b of S, and merging further equal maps only increases the sum. So Σ_Cm_C^qr_C^{−T_0} > 1 for the classes of S_0. The finite sum is continuous in the exponent, so it is still ≥ 1 for some T_1 < T_0, and Lemma 2(b) gives D_q^+(ν) ≤ T_1/(q−1) < T_0/(q−1). ∎

**Lemma 4 (Baire).** Let Y be an open interval or a circle, K > 0, and let ν_y (y ∈ Y) be probability measures on ℝ with I_q(ν_{y′},r+K|y−y′|) ≥ I_q(ν_y,r) for all y, y′, r. If D_q^+(ν_y) ≤ β for all y in a dense set Q, then D_q^−(ν_y) ≤ β for all y in a dense G_δ set.

*Proof.* For y ∈ Q and N ∈ ℕ choose r = r(y,N) < 1/N with I_q(ν_y,r) ≥ r^{(q−1)(β+1/(2N))} ≥ (2r)^{(q−1)(β+1/N)} (true for all small r). Let U_N be the union over y ∈ Q of the open balls B(y,r(y,N)/K). U_N is open and dense. If y′ ∈ ∩_NU_N, then for every N there is r < 1/N with I_q(ν_{y′},2r) ≥ (2r)^{(q−1)(β+1/N)}. So D_q^−(ν_{y′}) ≤ β. ∎

**Lemma 5 (all tilted weights occur).** Let λ_i ∈ (0,1), i ∈ I, |I| ≥ 2, q > 1. For every probability vector P with all P_i > 0 there are weights p_i > 0, Σp_i = 1, with P_i = p_i^qλ_i^{−τ}, Σp_i^qλ_i^{−τ} = 1. If k_i ∈ ℤ take both signs, P can be chosen with ΣP_ik_i = 0.

*Proof.* h(T) = Σ_i(P_iλ_i^T)^{1/q} decreases continuously from h(0) = ΣP_i^{1/q} > ΣP_i = 1 to 0. Let h(T) = 1 and p_i = (P_iλ_i^T)^{1/q}. Then Σp_i = 1, p_i^qλ_i^{−T} = P_i, so τ = T. Second claim: give mass ε to all letters except one with k_i > 0 and one with k_i < 0; for small ε the two remaining masses can be chosen positive. ∎

**Lemma 6 (recurrence).** (a) Let S_n be a random walk on ℤ with i.i.d. bounded steps of mean 0, not a.s. 0. Then S returns to 0 a.s.
(b) Let a_i (i ∈ I), b_j (j ∈ J) be positive integers and ω, ω′ independent i.i.d. sequences whose laws P, P′ charge every letter. Then a.s. a_{ω_1}+…+a_{ω_n} = b_{ω′_1}+…+b_{ω′_m} for some n, m ≥ 1.

*Proof.* (a) Let σ² > 0 be the variance of a step, G_N(x) = Σ_{n≤N}P(S_n = x). By the first visit to x, G_N(x) ≤ G_N(0). By Chebyshev P(|S_n| ≤ 2σ√N) ≥ 3/4 for n ≤ N. Summing over n ≤ N and |x| ≤ 2σ√N: ¾(N+1) ≤ (4σ√N+1)G_N(0). So the expected number of visits to 0 is infinite; it equals Σ_{j≥0}ψ^j with ψ the return probability, so ψ = 1.
(b) Let A, B ⊂ ℕ_0 be the sets of partial sums (including 0) of the two sequences. For k ≥ 0 let α_k = min{x ∈ A : x ≥ k}−k and β_k = min{x ∈ B : x ≥ k}−k. (α_k,β_k) is a Markov chain on a finite set (if α_k > 0 then α_{k+1} = α_k−1, if α_k = 0 then α_{k+1} = a_i−1 with probability P_i; same for β), started at (0,0), and k ∈ A∩B iff (α_k,β_k) = (0,0). From every state reached at a level k, (0,0) can be reached again: k+α_k = Σn_ia_i and k+β_k = Σm_jb_j with counts n_i, m_j ≥ 0; for large L continue the first sequence with LΣ_jb_j−n_i further letters i (each i) and the second with LΣ_ia_i−m_j further letters j (each j). This has positive probability and both reach LΣ_ia_iΣ_jb_j > k. The state space is finite, so there are M and ε > 0 such that from every reachable state (0,0) is visited within M steps with probability ≥ ε. Hence it is visited at some level k ≥ 1 a.s. ∎

## 2. Resonant pairs

Fix λ ≠ 0, ν_λ = μ∗S_λμ′. For (u,v) ∈ R put m_{u,v} = p_up′_v and T_{u,v}(z) = λ_uz+f_u(0)+λg_v(0). Since λ_u = λ′_v,

    f_u(x)+λg_v(y) = T_{u,v}(x+λy) for all x, y;    hence T_{u,v}ν_λ = (f_uμ)∗S_λ(g_vμ′),    T_{uu′,vv′} = T_{u,v}∘T_{u′,v′}.       (2)

*Primitive pairs.* Let [u,v] ⊂ I^ℕ×J^ℕ be the set of (ω,ω′) such that ω starts with u and ω′ with v. The pairs in R that are prefixes of one (ω,ω′) form a chain: if u′ is a proper prefix of u, then λ′_{v′} = λ_{u′} > λ_u = λ′_v, so v′ is a proper prefix of v. Let 𝒫 be the set of (u,v) ∈ R such that no other pair of R consists of prefixes of u and v. By the chain property the sets [u,v], (u,v) ∈ 𝒫, are pairwise disjoint, their union is the event "ω, ω′ have non-empty prefixes with equal ratios", and every element of R is, in exactly one way, a product of elements of 𝒫. So words over 𝒫 are the elements of R and ∅.

*ν_λ satisfies (1) with 𝒜 = 𝒫.* Let κ, κ′ be the coding maps of E, E′. The image of p^ℕ×p′^ℕ restricted to [u,v] under (ω,ω′) ↦ κ(ω)+λκ′(ω′) is p_up′_v(f_uμ)∗S_λ(g_vμ′) = m_{u,v}T_{u,v}ν_λ, and the sets [u,v] are disjoint.

*Weights.* With T_0 = τ+τ′ and λ_u = λ′_v: m_{u,v}^qλ_u^{−T_0} = P_uP′_v. Therefore

    Σ_{(u,v)∈𝒫} m_{u,v}^qλ_u^{−(τ+τ′)} = ψ(q).                                              (3)

*λ_* is well defined and ≠ 0.* Let (u_1,v_1), (u_2,v_2) be as in (D). u_1 ≠ u_2 have equal ratios, so they are incomparable and f_{u_1}(E)∩f_{u_2}(E) = ∅. Both maps have the same ratio, so f_{u_1}(0) ≠ f_{u_2}(0). As λ′_{v_1} = λ′_{v_2}, likewise g_{v_1}(0) ≠ g_{v_2}(0). By definition of λ_*, f_{u_1}(0)+λ_*g_{v_1}(0) = f_{u_2}(0)+λ_*g_{v_2}(0), i.e.

    T_{u_1,v_1} = T_{u_2,v_2} at λ = λ_*.                                                    (4)

## 3. Theorem A

D_q(μ) = s, D_q(μ′) = s′, dim_∞μ = s, dim_∞μ′ = s′ by §1. Let λ = λ_*, L = log(1/ρ).

**(i)** The four pairs (u_a,v_b), a, b ∈ {1,2}, lie in R, have ratio ρ and mass ρ^{s+s′}; they are different words over 𝒫 with equal ratios, hence an antichain. By (4) two of them have the same map. (The other two have different maps, but this is not needed: merging more only increases the sum.) So Σ_Cm_C^qr_C^{−T} ≥ ρ^{q(s+s′)−T}(2^q+2) = 1 for T = q(s+s′)−log(2+2^q)/L. Lemma 2(b): D_q^+(ν) ≤ T/(q−1) = s+s′−[log(2+2^q)−(s+s′)L]/((q−1)L). This is < s+s′ iff 2+2^q > ρ^{−(s+s′)}, true for all large q. As s+s′ ≤ 1, the identity would require D_q(ν) = s+s′; so it fails for these q.

**(ii)** Lemma 2(a) for {(u_1,v_1),(u_2,v_2)} and (4): ν ≥ 2ρ^{s+s′}T_1ν with T_1 = T_{u_1,v_1}. Iterating, ν ≥ (2ρ^{s+s′})^nT_1^nν, and T_1^nν lives on a set of diameter ρ^nR, R = diam supp ν. So sup_xν(B(x,ρ^nR)) ≥ (2ρ^{s+s′})^n and dim_∞ν ≤ s+s′−log 2/L.

**(iii)** Let λ = λ_*λ_w/λ′_{w′}. Then f_w(x)+λg_{w′}(y) = λ_w(x+λ_*y)+const, so ν_λ ≥ p_wp′_{w′}Tν_{λ_*} with a similarity T of ratio λ_w. Fact B transfers (i) and (ii). If α = log(1/λ_i), α′ = log(1/λ′_j) and α/α′ ∉ ℚ, then already {nα′−mα : m, n ∈ ℕ_0} is dense in ℝ (for given x choose m large with mα+x close to α′ℤ), so these λ are dense in λ_*·(0,∞). Finally |x+λ′y−x′−λ′y′| ≤ |x+λy−x′−λy′|+|λ−λ′|diam E′, so I_q(ν_{λ′},r+|λ−λ′|diam E′) ≥ I_q(ν_λ,r), and Lemma 4 gives the dense G_δ set. ∎

## 4. Theorem B

By §2, ν_{λ_*} satisfies (1) with 𝒜 = 𝒫; by (3) and ψ(q) = 1 the assumption of Lemma 3 holds with T_0 = τ+τ′; by (4) the two different words (u_1,v_1), (u_2,v_2) over 𝒫 have equal maps. Lemma 3: D_q^+(ν_{λ_*}) < (τ+τ′)/(q−1) = D_q(μ)+D_q(μ′). If the right side is ≤ 1, it equals min(D_q(μ)+D_q(μ′),1), and the identity fails at λ_*. ∎

## 5. Proposition C, Corollaries D and D′

**Proposition C.** In an exact relation n ≠ 0 and m ≠ 0. *If i_0 exists:* every u with (u,v) ∈ R is a power of i_0, so λ_{u_1} = λ_{u_2} forces u_1 = u_2, and (D) fails. Same for j_0. *If neither i_0 nor j_0 exists:* take a relation and a letter i_1 with n_{i_1} > 0. As i_1 does not have the property, some relation has a letter i_2 ≠ i_1 with n_{i_2} > 0. Their sum is a relation whose n has two non-zero entries. In the same way there is a relation whose m has two non-zero entries. The sum (N,M) of all of these is a relation in which N and M both have at least two non-zero entries. So there are two different words u_1 ≠ u_2 with letter counts N and two different words v_1 ≠ v_2 with letter counts M, and λ_{u_1} = λ_{u_2} = λ′_{v_1} = λ′_{v_2}: (D) holds. ∎

**Corollary D.** There are r ∈ (0,1) and positive integers a_i, b_j with λ_i = r^{a_i}, λ′_j = r^{b_j}. *(D) holds:* for letters 1, 2 of each alphabet and x = b_1+b_2, y = a_1+a_2, the words 1^x2^x, 2^x1^x of Φ and 1^y2^y, 2^y1^y of Ψ all have ratio r^{(a_1+a_2)(b_1+b_2)}. The corresponding λ_* depends only on the maps. *ψ(q) = 1 for all q and all weights:* the laws P, P′ charge every letter, and λ_u = λ′_v means Σa_{u_l} = Σb_{v_l}; Lemma 6(b). Now apply Theorem B. ∎

**Corollary D′.** If |u| = |v| and Σ_lk_{u_l} = 0, then λ_u = c^{|u|} = λ′_v. *(D):* let k_{i_+} > 0 > k_{i_−}, x = −k_{i_−}, y = k_{i_+}. The words i_+^xi_−^y ≠ i_−^yi_+^x and any two different words over J of length x+y have the ratio c^{x+y}. *ψ(q) = 1:* by Lemma 5 choose p with ΣP_ik_i = 0. The walk Σ_{l≤n}k_{ω_l} returns to 0 a.s. (Lemma 6(a)), and at such a time n the prefixes of length n of ω and ω′ have equal ratios, for every p′. Theorem B applies for all p′. ∎

## 6. Theorems E and E′

**Set-up.** Let f_i(z) = λ_iR_{k_iγ}z+t_i be strongly separated, and for a word u let K(u) = Σk_{u_l}, b_u = f_u(0), so f_u(z) = λ_uR_{K(u)γ}z+b_u. For a unit vector e

    Π_e(f_u(z)) = λ_uΠ_{R_{−K(u)γ}e}(z)+⟨b_u,e⟩.                                             (5)

*Resonance.* If K(u) = 0, then Π_e∘f_u = T_u∘Π_e with T_u(x) = λ_ux+⟨b_u,e⟩. Let 𝒫 be the set of non-empty words u with K(u) = 0 and K(u′) ≠ 0 for all proper non-empty prefixes u′. The words of 𝒫 are pairwise incomparable, so their cylinders are disjoint and μ ≥ Σ_{u∈𝒫}p_uf_uμ; hence Π_eμ satisfies (1) with 𝒜 = 𝒫, m_u = p_u. Every non-empty word with K = 0 is a product of elements of 𝒫 in exactly one way. With P_i = p_i^qλ_i^{−τ},

    Σ_{u∈𝒫} p_u^qλ_u^{−τ} = Σ_{u∈𝒫}P_u = probability that the walk with steps k_{ω_l} (ω_l i.i.d. of law P) returns to 0.    (6)

*Moving the direction.* By (5) with e = R_{K(u)γ}e_0, Π_eμ ≥ p_uT(Π_{e_0}μ) for a similarity T; so D_q^±(Π_eμ) ≤ D_q^±(Π_{e_0}μ) for all e = R_{K(u)γ}e_0.                              (7)

**Theorem E′.** Let k_{i_+} > 0 > k_{i_−}, x = −k_{i_−}, y = k_{i_+}, u = i_+^xi_−^y, u′ = i_−^yi_+^x. Then K(u) = K(u′) = 0, λ_u = λ_{u′}, u ≠ u′, so u, u′ are incomparable and f_u(E)∩f_{u′}(E) = ∅. Both maps have the linear part λ_u·id; so b_u ≠ b_{u′}. Let e_0 be a unit vector orthogonal to b_u−b_{u′}. Then T_u = T_{u′} for e = e_0. By (6), ΣP_ik_i = 0 and Lemma 6(a), Σ_{u∈𝒫}p_u^qλ_u^{−τ} = 1. Lemma 3 with T_0 = τ: D_q^+(Π_{e_0}μ) < τ/(q−1) = D_q(μ) (Lemma 1 in ℝ²). By (7) the same holds for e = R_{jγ}e_0, j ∈ H = {K(u) : u a word}. H is a semigroup that contains the positive number y and the negative number −x, so it is a group: for h ∈ H, h > 0, we have −h = (x−1)h+h(−x) ∈ H, and similarly for h < 0. So H = gℤ, g ≥ 1, and {R_{jγ}e_0 : j ∈ gℤ} is dense because gγ/(2π) ∉ ℚ. The existence of the weights is Lemma 5. ∎

(If D_q(μ) > 1 the statement is trivial, since D_q^+ ≤ 1 on ℝ. If D_q(μ) ≤ 1 it is a failure of D_q(Π_eμ) = min(D_q(μ),1).)

**Theorem E.** *Separation.* M = max_E|z| satisfies M ≤ λM+|t|, so f_1(E) ⊂ B(0,λM), f_2(E) ⊂ B(t,λM), and these discs are disjoint since 2λM ≤ 2λ|t|/(1−λ) < |t| for λ < 1/3. By Lemma 1, 2·2^{−q}λ^{−τ} = 1, i.e. D_q(μ) = log 2/log(1/λ) = s < 1.
*Coincidence.* f_1f_2(z) = λ²z+λR_γt, f_2f_1(z) = λ²z+t. So T_{12} = T_{21} for e_0 ⊥ (λR_γ−1)t (this vector is ≠ 0).
*Generating function.* Here K(u) = #1−#2, and 12, 21 ∈ 𝒫. The number of u ∈ 𝒫 of length 2k is 4^kF_{2k}, F_{2k} the probability that simple random walk returns to 0 for the first time at time 2k; F_2 = ½ and ΣF_{2k}z^{2k} = 1−(1−z²)^{1/2} for 0 ≤ z ≤ 1. For T ∈ ℝ put z = 2^{1−q}λ^{−T}, so 2^{−q}λ^{−T} = z/2. After merging 12 and 21 (class of mass ½) the sum over the classes is

    2^{−q}λ^{−2T}+Σ_{k≥2}4^kF_{2k}(z/2)^{2k} = 2^{q−2}z²+1−(1−z²)^{1/2}−½z² = 1−(1−z²)^{1/2}+¼(2^q−2)z² =: G(z).

G is continuous and strictly increasing on [0,1], G(0) = 0, G(1) > 1; so z_q ∈ (0,1) is well defined. Let T_q correspond to z_q: T_q log(1/λ) = (q−1)log 2−log(1/z_q). For T > T_q close to T_q we have G(z) > 1, so a finite part of the sum is > 1 and Lemma 2(b) gives D_q^+(Π_{e_0}μ) ≤ T/(q−1). Let T ↓ T_q: D_q^+(Π_{e_0}μ) ≤ s−log(1/z_q)/((q−1)log(1/λ)) < s.
*Other directions.* K takes every value k ∈ ℤ, so (7) gives the bound for all R_{kγ}e_0. They are dense in the circle. Since |⟨z−z′,e′⟩| ≤ |⟨z−z′,e⟩|+|e−e′|diam E, Lemma 4 gives the statement on D_q^−. ∎

## 7. Proposition F

Let M = e^β, D = D(μ)+D(μ′), d = min(D,1). By Lemma 1, 𝒞_μ(r) ≤ Cr^{D(μ)} and 𝒞_{μ′}(r) ≤ Cr^{D(μ′)} for all r > 0.

*Step 1: ∫_1^M𝒞_{ν_t}(r)dt/t ≤ C r^d(1+log(1/r)) for 0 < r ≤ ½.* By Fubini the integral is ∫Θ(x−x′,y−y′), integrated over μ×μ×μ′×μ′, where Θ(a,b) is the dt/t-measure of {t ∈ [1,M] : |a+tb| ≤ r}. Θ ≤ β; Θ ≤ 2r/|b| for b ≠ 0 (dt/t ≤ dt, and the set lies in an interval of length 2r/|b|); and Θ(a,b) = 0 unless |a| ≤ r+M|b|. The part |b| ≤ r contributes at most β𝒞_μ((1+M)r)𝒞_{μ′}(r) ≤ Cr^D. The part 2^jr < |b| ≤ 2^{j+1}r (j ≥ 0, 2^jr ≤ diam E′) contributes at most 2^{1−j}𝒞_μ((1+M)2^{j+1}r)𝒞_{μ′}(2^{j+1}r) ≤ C2^{−j}(2^jr)^D. The sum over j is ≤ Cr^D, Cr(1+log(1/r)), Cr for D < 1, D = 1, D > 1.

*Step 2.* By the hypothesis, for t ∈ [1,M] and L ≥ L_0(ε), 𝒞_{ν_t}(e^{−L}) ≤ Ce^{εL}(1+L)e^{−dL}. So D_−(ν_t) ≥ d−ε for every ε, i.e. D_−(ν_t) ≥ d for all t ∈ [1,M].

*Step 3: convex combinations.* If ν = Σ_{k≤N}c_kν_k, c_k > 0, Σc_k = 1, then 𝒞_ν(r) ≤ 2 max_k𝒞_{ν_k}(2r), so D_−(ν) ≥ min_kD_−(ν_k). Indeed, for h_ν(z) = ν(B(z,r)) we have ‖h_ν‖²_{L²(ℝ)} = ∫∫|B(x,r)∩B(x′,r)|dν(x)dν(x′), and |B(x,r)∩B(x′,r)| is ≥ r for |x−x′| ≤ r, always ≤ 2r, and 0 for |x−x′| > 2r. So r𝒞_ν(r) ≤ ‖h_ν‖² ≤ (Σc_k‖h_{ν_k}‖)² ≤ 2r max_k𝒞_{ν_k}(2r).

*Step 4: all λ > 0.* For 0 < λ < 1 cut μ by 𝒲 = {u : λ_u ≤ λ < λ_{u⁻}}: f_u(x)+λy = λ_u(x+(λ/λ_u)y)+f_u(0), so ν_λ = Σ_{u∈𝒲}p_u·(similar copy of ν_{λ/λ_u}), and 1 ≤ λ/λ_u < e^β because λ_u ≥ e^{−β}λ_{u⁻}. For λ > e^β cut μ′ by {v : λ′_v ≤ e^β/λ < λ′_{v⁻}}: ν_λ = Σp′_v·(translate of ν_{λλ′_v}), and 1 < λλ′_v ≤ e^β. The sums are finite. By Steps 2 and 3, D_−(ν_λ) ≥ d for all λ > 0.

*Step 5: λ < 0.* S_{−1}μ′ is the self-similar measure of y ↦ λ′_jy−t′_j with the weights p′_j, strongly separated with the same ratios, and ν_λ = μ∗S_{|λ|}(S_{−1}μ′). Use the second hypothesis and Steps 1–4.

*Step 6: upper bound for every λ ≠ 0.* 𝒞_{ν_λ}(r) ≥ 𝒞_μ(r/2)𝒞_{μ′}(r/(2|λ|)), so D_+(ν_λ) ≤ D. If supp ν_λ lies in an interval of length ℓ, cover it by at most ℓ/r+1 intervals of length r; Fact A and Cauchy–Schwarz give 𝒞_{ν_λ}(r) ≥ r/(ℓ+r), so D_+(ν_λ) ≤ 1. Hence D(ν_λ) exists and equals d. ∎

*What F says.* For t ∈ [1,M] we have 𝒞_{ν_t}(r) ≥ cr^d (0 < r ≤ 1) by the argument of Step 6 and Lemma 1. So the hypothesis (for all ε > 0) is equivalent to 𝒞_{ν_t}(e^{−L}) ≤ e^{−(d−ε)L} for L ≥ L_1(ε), *uniformly* in 1 ≤ t ≤ e^β (for all ε > 0): F reduces the identity for all λ ≠ 0 to a uniform statement on two compact intervals. By Theorem B the hypothesis must fail if (D) holds, ψ(2) = 1 and D(μ)+D(μ′) ≤ 1.

## 8. Extras and special cases (not part of the claims)

**8.1 Mirror symmetry in Theorem E: a sharper bound in closed form.** Let z_2 = (1−λR_{−γ})^{−1}t be the fixed point of f_2 (0 is that of f_1) and σ the reflection in the perpendicular bisector of [0,z_2]. σf_1σ is a similarity with ratio λ, rotation −γ and fixed point z_2; so **f_2 = σf_1σ**. In complex notation z_2 = t/(1−λe^{−iγ}) is a real multiple of (λe^{iγ}−1)t. So e_0 ⊥ z_2, i.e. e_0 is parallel to the axis of σ, and Π_{e_0}∘σ = Π_{e_0}. For a word u let ū be u with 1 and 2 exchanged; f_ū = σf_uσ. If K(u) = 0, then T_ū∘Π_{e_0} = Π_{e_0}σf_uσ = Π_{e_0}f_uσ = T_u∘Π_{e_0}∘σ = T_u∘Π_{e_0}, so T_ū = T_u. *All* first-return words are identified in pairs, and with z as in §6 the merged sum is at least

    ½·2^qΣ_{u∈𝒫}2^{−q|u|}λ^{−T|u|} = 2^{q−1}(1−(1−z²)^{1/2}),

which is 1 for z = z̃_q := 2^{1−q}(2^q−1)^{1/2}, i.e. λ^{−2T} = 2^q−1. As in §6,

    D_q^+(Π_{e_0}μ) ≤ log(2^q−1)/(2(q−1)log(1/λ)) for all q > 1.

z̃_q < z_q because 1−(1−z²)^{1/2} > ½z² for z ∈ (0,1]. Example λ = 1/4, q = 2: s = 0.5; bound of the statement 0.4321; new bound log 3/(2 log 4) = 0.3962; measured local exponents up to 0.393 (§9).

**8.2 For q = 2 this is the exact value: D(Π_{e_0}μ) = D_* := log 3/(2 log(1/λ)) for 0 < λ ≤ 1/40 and Lebesgue-a.e. γ.** Only D_− ≥ D_* is needed. Let t = 1 ∈ ℂ (no loss), κ(ω) = Σ_{j : ω_j=2}λ^{j−1}e^{iγS_{j−1}(ω)}, S_j = #1−#2 among the first j letters. By 8.1, exchanging 1 and 2 between two consecutive zeros of S, or after the last zero, does not change Π_{e_0}κ(ω); so this number depends only on the path |S|. Let ω, ω′ be independent, N the largest n with |S_j(ω)| = |S_j(ω′)| for all j ≤ n, and ρ_n = P(N ≥ n).
*ρ_n ≤ C3^{−n/2}.* |S| goes from 0 to 1 with probability 1 and from k ≥ 1 to k±1 with probability ½. So ρ_n is the sum over paths h of length n of the products of the factors 1 (step from 0) and ¼ (other steps). The function 3^{−k/2} is an eigenfunction of this transfer operator with eigenvalue 3^{−1/2} (at 0: 3^{−1/2}; at k ≥ 1: ¼(3^{1/2}+3^{−1/2}) = 3^{−1/2}). So paths with h_m = 0 have total weight ≤ 3^{−m/2}. The part of h after its last zero m has total weight ≤ 2·2^{−(n−m)}, and Σ_m3^{−m/2}2^{−(n−m)} ≤ C3^{−n/2}.
*Transversality.* On {N = n} let k = |S_n|; k ≥ 1, since from 0 both paths go to 1. After exchanges the two words agree up to n with S_n = k, and the next letters are 2 and 1. With e_0 = i(λe^{iγ}−1)/|λe^{iγ}−1| the two projections differ by λ^n|λe^{iγ}−1|^{−1}|F(γ)|, F(γ) = Im[(λe^{−iγ}−1)e^{ikγ}(κ(v)−κ(v′))], v_1 = 2, v′_1 = 1. Here κ(v)−κ(v′) = 1+Δ, Δ = Σ_{j≥2}λ^{j−1}(±e^{iγS_{j−1}} terms, at most two for each j). So F = −sin kγ+G with |G| ≤ 5λ, and |G′| ≤ 11λk because the frequencies in the j-th terms are ≤ k+j ≤ (1+j)k. For λ ≤ 1/40, on {|F| ≤ λ} we have |sin kγ| ≤ 6λ and |F′| ≥ k((1−36λ²)^{1/2}−11λ) ≥ k/2; this set lies in 2k arcs on each of which F is monotone. So |{γ ∈ [0,2π) : |F| ≤ ρ}| ≤ 8ρ for ρ ≤ λ, and ≤ C_λρ for all ρ, uniformly in k, v, v′.
*Conclusion.* ∫_0^{2π}𝒞_{Π_{e_0}μ}(r)dγ ≤ Σ_nρ_n min(2π, C_λrλ^{−n}) ≤ C_λ′r^{D_*}, because 3^{−n/2} = λ^{nD_*} and D_* < 1. By Chebyshev and Borel–Cantelli along r = 2^{−m}, 𝒞_{Π_{e_0}μ}(2^{−m}) ≤ C_γm²2^{−mD_*} for a.e. γ. ∎

**8.3 Robustness.** The strict inequality in Theorem B and in E′ (at e_0) comes from a finite sum being > 1; so it persists for all weights close to p, p′ and all exponents close to q. For the maps of Theorem E with weights p_1, p_2, the argument of 8.1 gives a drop at e_0 whenever 2^q min(P_1,P_2) > 1, P_i = p_i^q/(p_1^q+p_2^q) (return probability 2 min(P_1,P_2)).

**8.4 One residual set for all q.** The bounds β(q) in A(i), E and 8.1 are continuous in q, and D_q^−(ν) is non-increasing in q. Intersect the G_δ sets for rational q > 1 and let rational q_k ↑ q. As in A(iii), Theorems B and E′ also give the drop of D_q^− on a dense G_δ set of λ ∈ λ_*·(0,∞) (if some log λ_i/log λ′_j ∉ ℚ), resp. of directions.

**8.5 Special cases.** (a) Φ = Ψ = {ρx, ρx+1−ρ}, ρ ≤ 1/4 (so that s+s′ ≤ 1), λ_* = 1: ν = μ∗μ is, up to scaling, the measure with digits 0, 1, 2, ratio ρ and weights ¼, ½, ¼; it is separated, and by Lemma 1 D_q(ν) *equals* the bound in A(i). So the bound in A(i) is attained. (b) γ ∈ πℤ in Theorem E: E lies on ℝt and e_0 ⊥ t, so Π_{e_0}μ is a point mass; the bound holds trivially. (c) k_i > 0 for all i: K never returns to 0, there is no resonance, in agreement with the positive theorem for homogeneous systems. (d) No exact relation: R = ∅, ψ = 0, (D) fails.

**8.6 No conflict with known positive theorems.** In E and E′ the semigroup generated by the rotations is dense in SO(2), so dim_H Π_eμ = min(dim μ,1) for *every* e (Hochman–Shmerkin 2012, Theorem 1.6: strong separation and minimality). For 1 < q ≤ 2, D_q^−(Π_eμ) = min(D_q(μ),1) for a.e. e (Hunt–Kaloshin 1997, quoted from the survey in §10, Theorem 3.1). So for 1 < q ≤ 2 the exceptional directions form a null set, although it is dense, and residual for D_q^−.

## 9. Numerical checks (evidence only; `code_blind_A2/`, one process)

- `planar_exact.py` (60 digits): for all words with K = 0 and n ≤ 12, two parameter sets, the classes of equal ⟨b_u,e_0⟩ number 1, 2, 5, 14, 42, 132 (Catalan numbers) and Σ mult^q (q = 2, 3, 4) equals the mirror prediction of 8.1 exactly. It is ≥ the smaller number used in the statement of E. z_2 = (2√2−2)^{1/2} = 0.910180, z̃_2 = 0.866025.
- `planar_direct.py`: λ = 1/4, γ = 1, 2^20 words. Local exponents at e_0 increase to 0.393 (q = 2) and 0.351 (q = 3) at the smallest scale used; 8.1 gives the bounds 0.3962 and 0.3509. The same at R_γe_0. In a generic direction: 0.50.
- `planar_general_and_F.py`: E′ with ratios 1/5, 1/7, rotation numbers 1, −2, q = 2, tilted weights 2/3, 1/3: D(μ) = 0.38033, merging 112 and 211 gives D_+(Π_{e_0}μ) ≤ 0.36770. Lemma 5 on 200 random systems. The average in Step 1 of F divided by r^d stays between 1.0 and 1.3 in two examples.
- `line_checks.py`: Proposition C against brute force on 3000 random systems with ratios 2^{−a}3^{−b} (no contradiction); ψ = 1 by linear algebra in four commensurable examples; Corollary D for ratios 1/4, 1/16 and 1/8, 1/8 (λ_* = 45/56, equal weights, q = 2: sum of the dimensions 0.65482, bound ≤ 0.62001); Theorem A for ratios 1/5, 1/20 and 1/10, 1/10, where ψ = 0.79 < 1 (drop proved for q ≥ 4; all computed I_q above the proved lower bounds).
- `corD_direct.py`: the same example of Corollary D measured directly (8.6 million points, q = 2): exponents over the last three periods 0.6176, 0.6198, 0.6195 at λ_* = 45/56 and 0.6191, 0.6196, 0.6195 at λ_*/4; 0.65 at two generic scalings (sum of the dimensions 0.6548).
- `sharp_value.py`: ρ_n3^{n/2} → 2; averages over γ in 8.2; the transversality estimate; equality in 8.5(a).

## 10. Literature (planar part and Shmerkin–Usuki; the line is treated in my first report, §8)

- P. Shmerkin, *Projections of self-similar and related fractals: a survey of recent developments* (2015), arXiv:1501.00875, §4.1: Theorem 4.1 is D_q(Π_αμ) = min(D_q(μ),1) for all α, 1 < q ≤ 2, for *homogeneous* planar systems with irrational rotation. For arbitrary self-similar measures of irrational type, "the problem of whether Theorem 4.1 remains valid in this setting, for any values of q, remains open". D. Galicer, S. Saglietti, P. Shmerkin, A. Yavicoli (2016), arXiv:1504.04893, after Theorem 2.1, write that it would be interesting to know whether homogeneity can be dropped. Theorem E shows that the answer is no in general, for every q > 1, even with equal ratios and equal weights; under the condition of the next item it is yes.
- P. Shmerkin, S. Usuki, arXiv:2611.00962v1 (31 Oct 2026), Theorem 1.5: under the open set condition the identity holds for all q > 1 and all directions if ‖Σn_iθ_i‖_{ℝ/ℤ} ≥ c_0N^{−K} for infinitely many N and all 0 ≤ n_i ≤ N, not all 0 (rotation angles 2πθ_i). In E and E′ some Σn_iθ_i = 0 with n ≠ 0, so the hypothesis fails. The paper gives no counterexample and does not discuss whether the formula can fail.
- Searches (preprint server and web, 21 Dec 2026) for failures of the L^q projection formula for planar self-similar measures: nothing found. Rapaport's example (arXiv:1703.09977) has singular projections in a residual set of directions, but it is homogeneous with dense rotations and strong separation, so its L^q dimensions do not drop (Shmerkin, Ann. of Math. 189 (2019), Theorem 8.2). **New as far as I can tell.**

## 11. Points where I am least sure

1. *Reading of Proposition F.* The title says "no exact relations", the text does not list it as a hypothesis. I proved the implication without it.
2. *Reading of A(iii).* "All words w, w′" may include the empty word; the proof covers this.
3. *8.2 (extra).* The constants 5, 11, 1/40 were estimated by hand and only spot-checked numerically. No claim of the statements file depends on them.
4. *Novelty.* It rests on searches, not on a complete survey.
5. In the proofs of the claims I see no open point. The steps I would check first are the antichain S in Lemma 3 (Σ_Sw = 1 for a countable alphabet) and the return argument in Lemma 6(b).
