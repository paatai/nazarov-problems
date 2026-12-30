Curated by Paata Ivanisvili

# N141, target 9 (constructor A): blind reconstruction

Started 30 December 2026, 02:31 PT. Read: only `blind_inputs/n141_A9_blind_statements.md` (md5 4ed79dd4cef01f35b30fc5bc67cf1fb7), CHECK_BRIEF, OWN_VM_RULES. Nothing else on N141 or N142 was opened.

## Table

| claim | result | level |
|---|---|---|
| Theorem A | PROVED, with ε_0 = 2^{−51}, L(K) ≤ 120(ln(em))^{30ε} | 1 |
| Theorem B | PROVED, with the exponent η²/24 | 1 |
| Theorem C | PROVED, with k ≤ log*(m)+1 | 1 |
| Proposition 5 | PROVED (with the entropy theorem [MV]) | 1 |
| Proposition 7 | PROVED | 1 |

## 1. Quoted theorems (exact statements)

**[T7]** (given in the task, Theorem B of target 7) There is an absolute constant C such that for K with d(K) ≥ c, a ≥ 0, |a| ≤ 1, scalars z_j and 0 < V ≤ 1 some v ∈ Cc^{−6}ln(e/V)K has Σ{a_j² : |z_j+v_j| < a_j} ≤ V.

**[MV]** S. Mendelson, R. Vershynin, *Entropy and the combinatorial dimension*, Invent. Math. 152 (2003), 37–55, Theorem 1: *Let A be a class of functions bounded by 1, defined on a set Ω. Then for every probability measure μ on Ω, N(A,t,L_2(μ)) ≤ (2/t)^{K_0·vc(A,c_0t)} for 0 < t < 1, where K_0, c_0 are positive absolute constants.* Here N is the covering number by balls of radius t, and vc(A,t) is the maximal cardinality of a t-shattered set σ ⊂ Ω: there is h: σ → R such that for every σ' ⊂ σ some f ∈ A has f ≤ h on σ' and f ≥ h+t on σ∖σ'. (Used only in Proposition 5.)

## 2. Proofs

### 2.1. Proposition 7

(a) For u ∈ K_1, w^j ∈ K_2 we have Σ_{j,k}u_j²(w^j_k)² = Σ_ju_j²|w^j|² ≤ |u|² ≤ 1; the ball is convex, so K_1∘K_2 ⊂ B_2^{m_1m_2}. (The set is compact, convex, and symmetric because K_1 is.) Let b = (b_{jk}) ≥ 0, |b| = 1. Put β_j = (Σ_kb_{jk}²)^{1/2}, so β ≥ 0, |β| = 1. For β_j > 0 the vector (b_{jk}/β_j)_k is a unit vector with entries ≥ 0; so there is w^j ∈ K_2 with Σ_kb_{jk}|w^j_k| ≥ β_jd(K_2). For β_j = 0 take any w^j ∈ K_2. Take u ∈ K_1 with Σβ_j|u_j| ≥ d(K_1). Then Σ_{j,k}b_{jk}|u_jw^j_k| = Σ_j|u_j|Σ_kb_{jk}|w^j_k| ≥ d(K_2)Σ_jβ_j|u_j| ≥ d(K_1)d(K_2). As b was arbitrary, d(K_1∘K_2) ≥ d(K_1)d(K_2). ∎

(b) By the quoted Theorem B of target 7 with c = q^n: L(K^{(n)}) ≤ Cq^{−6n}ln(em_n) ≤ C(Aq^{−6})^n. In particular L(K^{(n)}) < ∞, so L(K_0) < ∞, and (κL(K_0)^α)^n ≤ C(Aq^{−6})^n for every n. Take n-th roots and let n → ∞: κL(K_0)^α ≤ Aq^{−6}. ∎

### 2.2. Theorem C (with k ≤ log*(m)+1)

Let C_0 ≥ 1 be the constant of the quoted theorem, c, δ ∈ (0,1], B = C_0c^{−6}, δ' = δ/√2, κ = δ'/B ≤ 1.

*Rescaled quotation (z = 0).* If a' ≥ 0, Σa'_j² ≤ W, 0 < V ≤ W, then there is v ∈ √W·B·ln(eW/V)K with Σ{a'_j² : |v_j| < a'_j} ≤ V. (Apply the theorem to a'/√W and V/W, and multiply the vector by √W.) (1)

*Reduction.* Replace a by ā_j = ((a_j²+1/m)/2)^{1/2}. Then |ā| ≤ 1, ā_j² ≥ 1/(2m) and √2ā_j ≥ a_j. If w^1 ∈ C'K, w^i ∈ δ'2^{−i}K (2 ≤ i ≤ k) satisfy max_i|w^i_j| ≥ ā_j for all j, then v^i = √2w^i are as required, with δ and √2C'. So let a = ā, i.e. a_j² ≥ 1/(2m).

*Choice of the masses.* Put s_1 = 20+12ln2+4ln(1/κ) and, for i ≥ 2, s_i = s_{i−1}−1+κ2^{−i}e^{s_{i−1}/2}; V_i = e^{−s_i}.
Claim: for i ≥ 2, s_{i−1} ≥ 20, s_{i−1} ≥ 4(i+1)ln2+4ln(1/κ), and s_i ≥ exp(s_{i−1}/4). For i = 2 the first two hold by the choice of s_1. If they hold for i, then κ2^{−i}e^{s_{i−1}/4} ≥ 2, so κ2^{−i}e^{s_{i−1}/2} ≥ 2e^{s_{i−1}/4} ≥ e^{s_{i−1}/4}+1 and s_i ≥ e^{s_{i−1}/4}. As e^{x/4} ≥ x+4ln2 for x ≥ 20 (true at 20, and e^{x/4}−x increases there), s_i ≥ s_{i−1}+4ln2, which gives the first two statements for i+1.
In particular κ2^{−i}e^{s_{i−1}/2} ≥ 2, so 0 < V_i ≤ V_{i−1}.

*Construction.* By (1) with W = 1 there is v^1 ∈ B(1+s_1)K such that E_1 = {j : |v^1_j| < a_j} has mass Σ_{E_1}a_j² ≤ V_1. If E_{i−1} with mass ≤ V_{i−1} is given (i ≥ 2), use (1) with a' = a1_{E_{i−1}}, W = V_{i−1}, V = V_i:
v^i ∈ √V_{i−1}·B·(1+s_i−s_{i−1})K = e^{−s_{i−1}/2}Bκ2^{−i}e^{s_{i−1}/2}K = δ'2^{−i}K,
and E_i = {j ∈ E_{i−1} : |v^i_j| < a_j} has mass ≤ V_i. Stop at the first k with s_k > ln(2m). Then E_k has mass < 1/(2m), so E_k = ∅, that is, for every j there is i ≤ k with |v^i_j| ≥ a_j.

*Number of steps.* Let u_i = s_i/4−2, so u_1 ≥ 3. With t = s_{i−1}/4 ≥ 5: u_i ≥ e^t/4−2 ≥ e^{t−2}, because e^t(1/4−e^{−2}) ≥ 0.11e^5 > 2. So u_i ≥ exp(u_{i−1}) and u_i ≥ exp^{(i−1)}(1) (iterated exponential). If r = log*(m), then m ≤ exp^{(r)}(1), hence s_{r+1} ≥ 4u_{r+1} ≥ 4m > ln(2m). So k ≤ log*(m)+1. The constant is C(c,δ) = √2B(1+s_1) (≥ 1). ∎

### 2.3. Proposition 5

Let n = |J|, b = n^{−1/2}1_J, x_e = (e_jb_j)_j, C ≥ 1, and Z = {z ∈ R^m : |z| ≤ 1, h_K(z) ≤ 1/C}, a convex symmetric set.

**Step 1.** dist(x_e,CK) ≤ sup_{z∈Z}⟨z,x_e⟩. Let x_e ∉ CK, p the point of CK nearest to x_e, z = (x_e−p)/|x_e−p|. Then ⟨z,·⟩ attains its maximum on CK at p, so Ch_K(z) = ⟨z,p⟩ ≤ |p| ≤ |x_e| = 1 (the projection to CK is a contraction and fixes 0), i.e. z ∈ Z, and dist = ⟨z,x_e⟩−⟨z,p⟩ ≤ ⟨z,x_e⟩.

**Step 2 (truncation).** Suppose E dist(x_e,CK) > τ. Let M = 4/τ, T(t) = max(−M,min(M,t)). For z ∈ Z at most n/M² indices j ∈ J have √n|z_j| > M, so |n^{−1/2}Σ_Je_jz_j−n^{−1}Σ_Je_jT(√nz_j)| ≤ n^{−1/2}(n/M²)^{1/2}|z| ≤ τ/4. Let A be the class of the functions f_z(j) = T(√nz_j)/M on J, z ∈ Z; |f_z| ≤ 1. By Step 1, E sup_{f∈A}n^{−1}Σ_Je_jf(j) ≥ (3τ/4)/M = 3τ²/16 =: δ_1.

**Step 3 (entropy).** Let μ be the uniform probability on J and N = N(A,δ_1/2,L_2(μ)), with centres g_1,…,g_N, |g_i| ≤ 1 (truncate them to [−1,1]). For f ∈ A with ‖f−g_i‖_{L_2(μ)} ≤ δ_1/2 we get n^{−1}Σe_jf(j) ≤ n^{−1}Σe_jg_i(j)+δ_1/2. As E max_{i≤N}Σ_je_jg_i(j) ≤ (2n ln N)^{1/2}, δ_1/2 ≤ (2 ln N/n)^{1/2}, i.e. ln N ≥ nδ_1²/8. By [MV] with t = δ_1/2: vc(A,t_1) ≥ ρn, t_1 = c_0δ_1/2, ρ = δ_1²/(8K_0ln(4/δ_1)). t_1 and ρ depend only on τ. Let σ ⊂ J, |σ| ≥ ρn, |σ| ≥ 1, be t_1-shattered by A.

**Step 4 (all sign patterns on σ).** For s ∈ {−1,1}^σ there are z, z' ∈ Z with s_j(f_z(j)−f_{z'}(j)) ≥ t_1 for all j ∈ σ (take f_z for the pattern s and f_{z'} for −s). T is nondecreasing and 1-Lipschitz, so s_j√n(z_j−z'_j) ≥ Mt_1. Hence w^s = (z−z')/2 ∈ Z satisfies s_jw^s_j ≥ Mt_1/(2√n) for all j ∈ σ.

**Step 5 (contradiction).** Let d(K) ≥ 1−ε, ε ≤ 1/2. There is v ∈ K with |σ|^{−1/2}Σ_σ|v_j| ≥ 1−ε. Then Σ_σv_j² ≥ (1−ε)², so Σ_{j∉σ}v_j² ≤ 1−(1−ε)² ≤ 2ε. Let s_j = 1 if v_j ≥ 0 and −1 otherwise. Then
1/C ≥ h_K(w^s) ≥ ⟨v,w^s⟩ ≥ (Mt_1/(2√n))Σ_σ|v_j|−(2ε)^{1/2} ≥ (Mt_1/(2√n))(ρn)^{1/2}(1−ε)−(2ε)^{1/2} ≥ κ_1−(2ε)^{1/2}, κ_1 = Mt_1√ρ/4.
κ_1 depends only on τ. With C(τ) = max(1,4/κ_1) and ε(τ) = min(1/2,κ_1²/32) we get κ_1 ≤ κ_1/4+κ_1/4, a contradiction. So E dist(x_e,C(τ)K) ≤ τ if d(K) ≥ 1−ε(τ). ∎ (Order of the constants: τ → M, δ_1 → t_1, ρ → κ_1 → C(τ), ε(τ).)

### 2.4. Theorem B

"Mass" of a set of indices means its cardinality divided by m; b = ‖β‖ is the cost of the move considered.

**Parameters.** λ = η²/30 (≤ 1/120), c_4 = η⁴/9000, t_k = ½(1+λ)^k (0 ≤ k ≤ K), S = t_K/3 = (1+λ)^K/6 ≥ 1, κ = c_4/S², ρ_K = 1/2, ρ_k = κρ_{k+1}² (k < K). So ρ_k ≤ ρ_{k+1}/32 and Σ_{i<k}ρ_i ≤ ρ_k/31. Let f_k(t) = max(0,1−t²/t_k²) and n_k(x) = m^{−1}Σ_jf_k(x_j). At the start n_k = 1. K is chosen in Step 6 such that ρ_0 ≥ m^{−1/3}; m is large in terms of η.

**Claim.** The adversary can play so that n_0(x) ≥ ρ_0 > 0 as long as the total cost is ≤ S. Then some |x_j| < t_0 = 1/2, and the solver has not won. So each winning strategy has worst-case cost > S.

**Step 1 (what a move does to n_k).** The adversary first chooses moduli w_j = |u_j| ≥ 0 with ‖w−β‖ ≤ ηb, then signs σ_j, u_j = σ_jw_j. Then ‖w‖² ≤ (1+η)²b² ≤ (9/4)b². Let g_k(x,w) = ½(f_k(x+w)+f_k(x−w)) and N_k = m^{−1}Σ_jg_k(x_j,w_j) = ½(n_k(x+u)+n_k(x−u)); this does not depend on σ. As f_k(y) ≥ 1−y²/t_k² for all y, with equality for |y| ≤ t_k,
g_k(x,w) ≥ f_k(x)−w²/t_k² for all x, w. Hence N_k ≥ n_k(x)−(9/4)b²/t_k². (1)

**Step 2 (signs).** There are signs with n_k(x+u), n_k(x−u) ≥ N_k−Db/√m for all k, D = (72 ln(4K+4))^{1/2}. Indeed n_k(x±u)−N_k = ±(2m)^{−1}Σσ_jΔ_{jk}, Δ_{jk} = f_k(x_j+w_j)−f_k(x_j−w_j), |Δ_{jk}| ≤ 4w_j/t_k ≤ 8w_j, so Σ_jΔ_{jk}² ≤ 144mb². For random signs P(|Σσ_jΔ_{jk}| ≥ s) ≤ 2exp(−s²/(288mb²)); with s² = 288mb²ln(4K+4) the sum over the K+1 values of k is ≤ 1/2. So whatever sign the solver takes, the new n_k is ≥ N_k−Db/√m.

**Step 3 (three kinds of levels k < K for a given b).** Put b_k* = ρ_kt_k²/(3S) (increasing in k). Level k is *low* if b² > (λ/4)ρ_{k+1}t_k²; since ρ_{k+1}t_k² increases with k, these are the k < k_0. A level k ≥ k_0 is *active* if b > b_k*. Only k_0 and k_0+1 can be active: for k ≥ k_0+2, b ≤ ½√λ·√ρ_{k_0+1}·t_{k_0} = ½(λc_4)^{1/2}S^{−1}ρ_{k_0+2}t_{k_0} ≤ ρ_{k_0+2}t_{k_0+2}²/(3S) = b*_{k_0+2} ≤ b_k*, because ½(λc_4)^{1/2} ≤ 1/6 ≤ t_{k_0+2}/3.

**Step 4 (choice of the moduli).** Suppose n_k(x) ≥ ρ_k for all k ≤ K. Outside the following disjoint sets w_j = β_j.

(a) *Low levels*, in the order k = 0,1,…,k_0−1: H_k consists of ⌈5ρ_km⌉ (≤ 6ρ_km) indices with |x_j| < t_{k+1}, β_j² ≤ 4b²/ρ_{k+1}, outside H_0,…,H_{k−1}; on H_k put w_j = |x_j|. They exist: {|x_j| < t_{k+1}} has mass ≥ n_{k+1}(x) ≥ ρ_{k+1}, {β_j² > 4b²/ρ_{k+1}} has mass < ρ_{k+1}/4, H_0∪…∪H_{k−1} has mass ≤ 6Σ_{i<k}ρ_i ≤ ρ_{k+1}/4, and ρ_{k+1}/2 ≥ 6ρ_k. Effect: g_k(x_j,|x_j|) ≥ ½f_k(0) = ½ on H_k, so N_k ≥ (5/2)ρ_k. Price: t_{k+1}² = (1+λ)²t_k² ≤ 5b²/(λρ_{k+1}), so m^{−1}Σ_{H_k}(w_j−β_j)² ≤ 6ρ_kmax(t_{k+1}²,4b²/ρ_{k+1}) ≤ 30ρ_kb²/(λρ_{k+1}) = 30κρ_{k+1}b²/λ; the sum over k is ≤ 30c_4b²/λ = η²b²/10.

(b) *Active levels* k ∈ {k_0,k_0+1} with n_k(x) < 2ρ_k+(9/4)b²/t_k² (for the other active levels nothing is done). Here b² ≤ (λ/4)ρ_{k+1}t_k². Q_k consists of ⌈3b²m/(λt_k²)⌉ indices with |x_j| < t_{k+1}, f_k(x_j) ≤ λ, β_j ≤ 4λt_k, outside all H_i (and Q_{k_0+1} outside Q_{k_0}); on Q_k put w_j = 2λt_k. As b > b_k*, b²m/t_k² ≥ ρ_k²t_k²m/(9S²) ≥ m^{1/3}/(36S²) ≥ 100 for large m, so Q_k has mass ≤ 1.01·3b²/(λt_k²) ≤ ρ_{k+1}.
*Existence.* n_k(x) < 2ρ_k+(9/16)λρ_{k+1} ≤ ρ_{k+1}/8 ≤ n_{k+1}(x)/8. As 0 ≤ f_{k+1}−f_k ≤ 1−(1+λ)^{−2} ≤ 2λ, and both vanish for |t| ≥ t_{k+1}, the set {|x_j| < t_{k+1}} has mass ≥ (n_{k+1}−n_k)/(2λ) ≥ 7n_{k+1}/(16λ). {f_k(x_j) > λ} has mass ≤ n_k/λ ≤ n_{k+1}/(8λ). So the first two conditions hold on a set of mass ≥ 5ρ_{k+1}/(16λ). We remove {β_j > 4λt_k} (mass ≤ b²/(16λ²t_k²) ≤ ρ_{k+1}/(64λ)), the H_i (mass ≤ 6Σ_{i<k_0}ρ_i ≤ ρ_{k+1}/(64λ)) and, if k = k_0+1, Q_{k_0} (mass ≤ ρ_{k_0+1} = ρ_k ≤ ρ_{k+1}/(64λ)). At least 17ρ_{k+1}/(64λ) ≥ ρ_{k+1} is left.
*Effect.* g_k(x_j,2λt_k) ≥ f_k(x_j)+¾λ on Q_k. Let y = |x_j|/t_k, (1−λ)^{1/2} ≤ y < 1+λ. If y ≥ 1, then f_k(x_j) = 0, 0 ≤ y−2λ < 1−λ and g_k ≥ ½(1−(1−λ)²) ≥ ¾λ. If y < 1, then y ≥ 1−λ, y+2λ > 1 and g_k−f_k = ½(1−(y−2λ)²)−(1−y²) = ½(y²−1+4λy−4λ²) ≥ ½(3λ−8λ²) ≥ ¾λ. With the bound of Step 1 for j ∉ Q_k: N_k ≥ n_k(x)−(9/4)b²/t_k²+¾λ·3b²/(λt_k²) = n_k(x).
*Price.* 0 ≤ β_j ≤ 4λt_k gives |w_j−β_j| ≤ 2λt_k, so m^{−1}Σ_{Q_k}(w_j−β_j)² ≤ 1.01·12λb² ≤ 0.41η²b².

The total price is ≤ (0.1+0.82)η²b² ≤ η²b², so the move is legal.

**Step 5 (invariant).** Let b_1, b_2, … be the costs so far, Σb_i ≤ S. Claim: for k < K
n_k ≥ 2ρ_k−(9/4)t_k^{−2}Σ{b_i² : b_i ≤ b_k*}−DΣb_i/√m, n_K ≥ 1−(9/4)t_K^{−2}Σb_i²−DΣb_i/√m. (2)
(2) implies n_k ≥ ρ_k for all k ≤ K: Σ{b_i² : b_i ≤ b_k*} ≤ b_k*S = ρ_kt_k²/3, Σb_i² ≤ S² = t_K²/9, and DS/√m ≤ ρ_0/4 for large m; so n_k ≥ (2−3/4−1/4)ρ_k and n_K ≥ 1−1/4−1/4.
(2) holds at the start. If it holds before a move with cost b, then n_k(x) ≥ ρ_k for all k and the adversary can play as in Steps 4 and 2. For k = K use (1). For k < K: if k is low, N_k ≥ (5/2)ρ_k; if k is not low and b ≤ b_k*, use (1); if k is active, then N_k ≥ 2ρ_k (by (1), if n_k(x) ≥ 2ρ_k+(9/4)b²/t_k²) or N_k ≥ n_k(x) (by Step 4(b)). With the loss Db/√m of Step 2 this gives (2) after the move. This proves the Claim.

**Step 6 (choice of K).** Let A = ln(2/c_4) and let K be the largest integer with 2^K(A+2λK) ≤ ⅓ln m (m large). From κρ_k = (κρ_{k+1})² we get κρ_0 = (κρ_K)^{2^K} = (κ/2)^{2^K}, so (κ ≤ 1) ρ_0 ≥ (κ/2)^{2^K} = exp(−2^K(A+2 ln S)) ≥ m^{−1/3}, since ln S ≤ K ln(1+λ) ≤ λK. K → ∞ as m → ∞, K ≤ log_2ln m, and S and D are bounded by powers of ln m; so S ≥ 1, m^{1/3}/(36S²) ≥ 100 and DS/√m ≤ m^{−1/3}/4 for m ≥ m_0(η). By the maximality of K, 2^K ≥ ln m/(6A+12λ(1+log_2ln m)). With θ = log_2(1+λ) ≥ λ(1−λ/2)/ln 2 ≥ η²/21,
S = (1/6)(2^K)^θ ≥ (1/6)(ln m)^θ(6A+12λ(1+log_2ln m))^{−θ} ≥ c_1(η)(ln m)^{η²/24} for m ≥ m_0(η).
For m < m_0(η): a win needs ‖x‖ ≥ 1, and ‖x‖ ≤ Σ‖u_i‖ ≤ (1+η)Σb_i, so the cost is ≥ 2/3. Take c(η) = min(c_1(η),(2/3)(1+ln m_0(η))^{−1}). ∎

(With other constants the proof gives every exponent < log_2(1+η²/24); the number of moves plays no role. Order of the constants: η → λ, c_4 → m_0 → for given m: K → S, κ, ρ_k.)

### 2.5. Theorem A (ε_0 = 2^{−51}, exponent 30ε)

Let d(K) ≥ 1−ε, 0 < ε ≤ ε_0, η = (2ε)^{1/2} ≤ 2^{−25}, a a unit vector with entries ≥ 0. As in 2.2 we replace a by ((a_j²+1/m)/2)^{1/2}; this costs a factor √2. So |a| = 1 and a_j² ≥ 1/(2m). Let μ be the probability on {1,…,m} with μ{j} = a_j²; ‖·‖ is the norm of L_2(μ). We write x_j = a_jξ_j and speak of the state ξ.

**Moves.** *For β ≥ 0, b = ‖β‖, there is u with (a_ju_j) ∈ bK and ‖|u|−β‖ ≤ ηb.* (Let b > 0. (a_jβ_j/b) is a unit vector with entries ≥ 0, so some v ∈ K has Σ(a_jβ_j/b)|v_j| ≥ 1−ε, and Σ(|v_j|−a_jβ_j/b)² ≤ 1+1−2(1−ε) = η². Take u_j = bv_j/a_j.) Both ξ+u and ξ−u may be used. If x ∈ sK before, then x ∈ (s+b)K after the move. We start with x = 0; the *cost* is the sum of the b's.

**Lemma 1 (coarse round).** *Let t > 0, 0 < δ < 1 and μ{|ξ| < t} ≤ V. One move of cost ≤ 2t√V gives a state with μ{|ξ| < (1−δ)t} ≤ 4η²δ^{−2}V.*
*Proof.* β = 2t·1_{|ξ|<t}, e = |u|−β. If |ξ_j| < t, then |ξ_j±u_j| ≥ 2t−|e_j|−t = t−|e_j|; otherwise |ξ_j±u_j| ≥ t−|e_j|. So the new state is < (1−δ)t in modulus only where |e_j| > δt, a set of measure ≤ ‖e‖²/(δt)² ≤ 4η²V/δ². ∎

**Lemma 2 (fine step).** *Let 0 < η ≤ 1/8, T > 0, 0 < ρ ≤ 1, μ{|ξ| < T} ≤ ρ. Finitely many moves of total cost ≤ 6η^{−2}ρ^{1/4}T lead to a state with μ{|ξ| < (1−3η²)T} ≤ ρ^{3/2}.*
*Proof.* By scaling T = 1. Let r = 1/(1+2η²) (≥ 0.96) and let φ be the even function with φ(t) = r/2−t²/2 for 0 ≤ t ≤ r, φ(t) = (1−t)²/(4η²) for r ≤ t ≤ 1, φ = 0 for t ≥ 1. Since 1−r = 2η²r, the values (η²r²) and the derivatives (−r) agree at t = r; so φ ∈ C^{1,1}, 0 ≤ φ ≤ 1/2, φ'' ≤ 1/(2η²) almost everywhere. Let P(ξ) = ∫φ(ξ)dμ. Let B = {|ξ| < (1−η²)r}. If μ(B) ≤ ρ^{3/2}, stop: (1−η²)r ≥ 1−3η². Otherwise make the move with β = (r−|ξ|)1_B.
For fixed ξ_j let ψ(w) = ½(φ(ξ_j+w)+φ(ξ_j−w)); ψ'' ≤ 1/(2η²). For j ∈ B both ξ_j±β_j lie in [−r,r], so ψ(β_j) = φ(ξ_j)−β_j²/2 and ψ'(β_j) = −β_j; for j ∉ B, β_j = 0, ψ(0) = φ(ξ_j), ψ'(0) = 0. With e = |u|−β Taylor's formula gives ψ(|u_j|) ≤ φ(ξ_j)−β_j²/2−β_je_j+e_j²/(4η²) in both cases. Integrate:
½(P(ξ+u)+P(ξ−u)) ≤ P(ξ)−b²/2+b‖e‖+‖e‖²/(4η²) ≤ P(ξ)−(1/4−η)b² ≤ P(ξ)−b²/8.
Take the sign with the smaller value. So P decreases by ≥ b²/8 in each move. At the start P ≤ ρ/2, hence Σb_i² ≤ 4ρ. As long as we do not stop, b² ≥ (η²r)²μ(B) ≥ ½η⁴ρ^{3/2}; so there are n ≤ 8η^{−4}ρ^{−1/2} moves, and Σb_i ≤ (nΣb_i²)^{1/2} ≤ (32η^{−4}ρ^{1/2})^{1/2} ≤ 6η^{−2}ρ^{1/4}. ∎

**Conclusion.** Let I be the smallest integer with (3/2)^I ≥ 1+ln(2m); as 1+ln(2m) ≤ 2ln(em), I ≤ 1+log_{3/2}(2ln(em)). Let t_0 = 2(1−3η²)^{−I}.

*Phase 0.* Five applications of Lemma 1, i = 0,…,4, with δ_i = 2^{−i−2}, t_{i+1} = (1−δ_i)t_i, V_0 = 1, V_{i+1} = 4η²δ_i^{−2}V_i = 64·4^iη²V_i ≤ 1. The cost is ≤ 10t_0. As Σδ_i ≤ 1/2, t_5 ≥ t_0/2, and we get μ{|ξ| < t_0/2} ≤ ρ_0 := V_5 = 2^{50}η^{10}. By η ≤ 2^{−25}: ρ_0 ≤ 2^{−200} and η^{−2}ρ_0^{1/4} = 2^{12.5}η^{1/2} ≤ 1.

*Phase 1.* I applications of Lemma 2 with T_i = (t_0/2)(1−3η²)^i, ρ_i = ρ_0^{(3/2)^i}, i = 0,…,I−1. The cost is ≤ Σ_i6η^{−2}ρ_i^{1/4}T_i ≤ 3t_0η^{−2}ρ_0^{1/4}Σ_iρ_0^{((3/2)^i−1)/4} ≤ 6t_0. (The last sum is ≤ 2 because ρ_0 ≤ 2^{−200}.) At the end μ{|ξ| < 1} ≤ ρ_I ≤ exp(−(3/2)^I) ≤ exp(−1−ln(2m)) < 1/(2m), since T_I = 1. Every atom of μ is ≥ 1/(2m), so |ξ_j| ≥ 1, that is |x_j| ≥ a_j, for all j; and x ∈ 16t_0K.

Therefore L(K) ≤ 16√2t_0. As −ln(1−s) ≤ 2s for 0 ≤ s ≤ 1/2, t_0 ≤ 2exp(6η²I) ≤ 2e^{6η²}(2ln(em))^{6η²/ln(3/2)} ≤ 5(ln(em))^{15η²} = 5(ln(em))^{30ε}. So L(K) ≤ 120(ln(em))^{30ε}. ∎ ([T7] is not used.)

**Remark (Theorems A and B fit).** The strategy above uses only the rule of the correction game (with the measure μ instead of the uniform one). So for η ≤ 2^{−25} the value of the game of Theorem B is between c(η)(ln m)^{η²/24} and C(ln(em))^{15η²}: the exponent is of the order η².

## 3. Summary

- All five claims are PROVED at level 1 (statements only; no key lemma was requested).
- Changes against the statements: none is weaker. Theorem C holds with k ≤ log*(m)+1. Theorem A holds with ε_0 = 2^{−51} and the bound 120(ln(em))^{30ε}. Theorem B holds with the stated exponent η²/24.
- Quoted results: [T7] (given in the task, not checked by me) is used only in Theorem C and in Proposition 7(b); [MV] only in Proposition 5. Theorems A and B are self-contained.
- Main ideas. A: a C^{1,1} potential with φ'' = −1 inside and φ'' ≤ 1/(2η²) outside; a move of cost b lowers it by b²/8 against every answer; the measure of {|ξ| < T} goes from ρ to ρ^{3/2} while T loses only the factor 1−3η². B: the adversary keeps masses ρ_k ≈ ρ_{k+1}² below the levels ½(1+η²/30)^k and refills each level from the next one. C: the sets of failures have masses that decrease like an inverse tower.
- Numerical check (one core): the two pointwise inequalities in Lemma 2 of 2.5 and in Step 4(b) of 2.4 on fine grids; no violation.

Finished 30 December 2026, 02:50 PT.
