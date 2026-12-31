Curated by Paata Ivanisvili

# Many maximal paths without a rate (N211, Question 11.2 of paper/lpp-weights)

Written 31 December 2026, 06:36 to 06:41 PT; the seven text changes of the hostile audit (`audit_hostile_C.md`; none of them changes a step of the proof) were made at 06:45 PT, the audited version had the md5 e0cc66d867f0bbab3b2ab207020bfec5. [P, …] = `paper/lpp-weights/main.pdf` (version 2), [A] = `constructor_A.md`, [B] = `constructor_B.md` in this folder. Notation as there. W_π is the weight of π, W_max^{(x)} = max over the directed paths from 0 to x, W_max^{(n)} = max over the directed paths from 0 with n sites.

**Theorem C.** Let d ≥ 2 and let ν be a non-degenerate law on ℝ with at least one atom and

(I) ∫_0^∞ P(ω_0 > s)^{1/d} ds < ∞ (for example E(ω_0^+)^q < ∞ for some q > d).

Nothing is assumed on the lower tail. Then there is δ > 0 with P(|Π_max^{(n)}| ≤ 2^{δn}) → 0 as n → ∞, and for every β > 0 there is δ > 0 with sup{P(|Π_max^{(x)}| ≤ 2^{δn}) : x ∈ C_β, ‖x‖ = n} → 0.

So the answer to [P, Question 11.2] (all moments finite, purely atomic) is yes. By [B] there is an exponential rate if and only if E e^{tω_0^+} < ∞ for some t > 0.

*Idea.* The surgery in [A] has its own exponential bound for every law; the upper tail is needed only for "maximal paths have linearly many turns". There cut the weights at a high level K. For the cut weights a path with few turns loses linearly, with a constant that does not depend on K, and this with an exponentially small probability of failure. What was cut off has along every path a sum ≤ ηn, with probability tending to 1.

## 1. What lies above a high level

**Lemma C1.** Let (I) hold. For every η > 0 there is K ≥ 0 such that P(G_n ≥ ηn) → 0, where G_n = G_n^{(K)} = max Σ_{z∈π}(ω_z−K)^+ over the directed paths π in Λ_n. (The same then holds for every larger K.)

*Proof.* Let θ = η/8, I_K = ∫_K^∞P(ω_0 > s)^{1/d}ds, q_k = P(ω_0 > K+2^kθ) for k ≥ 0. Choose K with 2c_dI_K ≤ η/8 and c_dP(ω_0 > K)^{1/d} ≤ 1/(2d). For u ≥ 0 we have u ≤ θ+Σ_{k≥0}2^kθ1{u > 2^kθ} (proof of [P, Corollary 2.2], scaled). So G_n ≤ (n+1)θ+Σ_k2^kθM^{(k)}, where M^{(k)} is the largest length of a chain in Λ_n with ω_z > K+2^kθ at all its sites. As in [P, Corollary 2.2], Σ_k2^kθq_k^{1/d} ≤ 2∫_{θ/2}^∞P(ω_0 > K+s)^{1/d}ds ≤ 2I_K < ∞. Let s_k = max(c_dq_k^{1/d}, 4^{−k}/(2d)) ≤ 1/(2d). By [P, Lemma 2.1(a)] P(M^{(k)} ≥ s_kn) ≤ e^{−s_kn}, and Σ_k2^kθs_k ≤ 2c_dI_K+θ/d ≤ η/8+η/16. By [P, Lemma 2.1(b)] EM^{(k)} ≤ (C_d+2)q_k^{1/d}(n+1). Fix k_0. If M^{(k)} < s_kn for k < k_0 and Σ_{k≥k_0}2^kθM^{(k)} < ηn/4, then G_n < 2nθ+3ηn/16+ηn/4 < ηn. So by Markov's inequality
P(G_n ≥ ηn) ≤ Σ_{k<k_0}e^{−s_kn}+(8/η)(C_d+2)Σ_{k≥k_0}2^kθq_k^{1/d}.
Let n → ∞ and then k_0 → ∞. ∎

## 2. Maximal paths have many turns, with probability tending to 1

**Lemma C2.** Let ν be non-degenerate with (I). (a) For every β > 0 there is κ > 0 such that sup{P(some π ∈ Π_max^{(x)} has fewer than κn turns) : x ∈ C_β, ‖x‖ = n} → 0. (b) There is κ > 0 such that P(some π ∈ Π_max^{(n)} has fewer than κ(n−1) turns) → 0.

For K ≥ 0 let ω^K = min(ω,K), and let W^K be the weights for ω^K. Then for every path π in Λ_n

(2.1) W^K_π ≤ W_π ≤ W^K_π+G_n^{(K)}.

**2.1. The case Eω_0^− < ∞.** As P(ω_0 > s) ≤ P(ω_0 > s)^{1/d}, also Eω_0^+ < ∞. Let 𝐦 = Eω_0, Δ = E max(ω_0,ω_0′)−𝐦 > 0.
(a) Let x ∈ C_β, ‖x‖ = n, β′ = min(β,1/d). By the proof of [P, Proposition 3.1] W_max^{(x)} ≥ Y, a sum of n+1 independent variables, ℓ of them with the law of max(ω_0,ω_0′) and the others with that of ω_0, β′n ≤ ℓ ≤ n/2. By the weak law of large numbers for these two laws (both groups have at least β′n and n/2 members), with μ = 𝐦+β′Δ/2, P(W_max^{(x)} < μn) → 0, uniformly in x ∈ C_β with ‖x‖ = n. Let μ′ = (𝐦+μ)/2, η = (μ−μ′)/2, K from Lemma C1. The law of ω_0^K satisfies the assumptions of [P, Proposition 3.2], and Eω_0^K ≤ 𝐦 < μ′. So there is κ ∈ (0,½] such that for n large the probability that some path π from 0 to x has fewer than κn turns and W^K_π ≥ μ′n is ≤ e^{−κn}. If π ∈ Π_max^{(x)} has fewer than κn turns, W_max^{(x)} ≥ μn and G_n^{(K)} < ηn, then W^K_π ≥ (μ−η)n > μ′n by (2.1). So the probability in (a) is ≤ P(W_max^{(x)} < μn)+P(G_n^{(K)} ≥ ηn)+e^{−κn} → 0.
(b) Let N = n−1 and let x_n be balanced, ‖x_n‖ = N. Then W_max^{(n)} ≥ W_max^{(x_n)}, and x_n ∈ C_{1/(2d)} for n large. The union bound in the proof of [P, Proposition 3.2] is over all directed paths from 0 with N steps and fewer than κN turns, whatever their end. So the proof of (a) applies. ∎

**2.2. The case Eω_0^− = ∞.** Here we use [B, Sections 1–5]; "good" is ω_z ≥ −M (the same as ω_z^K ≥ −M, as K, M ≥ 0), q_M = P(ω_0 < −M).
(a) *Constants,* in this order: β′ = min(β,1/d); M ≥ 0 with 8q_M^{1/4} ≤ ½ and (8q_M^{1/4})^{β′/16} ≤ 1/(16e); K from Lemma C1 for η = β′/64; c > 0 from [B, 1.1] for the law of ω^K_0 (its upper exponential moments are finite and its mean is −∞) and for M+1 in place of M; ε = β′/4; m_1 ≥ 2 with H(1/m_1) ≤ cε/8; m = m_1+1; c_* = min(1,cε/4); κ ∈ (0,½] with κ ≤ β′/(2m), κ ≤ β′/16, κ ≤ c_*/4, H(κ)+κ ln(d−1) ≤ c_*/2. Note that M and η do not depend on K.
Let x ∈ C_β, n = ‖x‖, and let π be a directed path from 0 to x with fewer than κn turns. An interval J is now *atypical* if Σ_{h∈J}ω^K_{π_h} ≥ −(M+1)|J|; U and R = {|U| < εn} as in [B, Section 4]. As there: P(R^c) ≤ e^{−cε(n−1)/4}, and on R there is a set 𝒞 of at least β′n/4 chords, all lower or all upper, of length ≥ m with t−1 ∉ U; R and 𝒞 are determined by the weights on π.
*Unblocked chords give a linear gain.* Let 𝒰 be the set of the (s,t) ∈ 𝒞 that are not blocked. For (s,t) ∈ 𝒰 there are s_1 ≤ s, t_1 ≥ t and a directed path from π_{s_1} to π_{t_1} with good inner sites, on one side of π. J = {s_1+1,…,t_1−1} contains t−1 ∉ U and has length ≥ m_1, so it is not atypical: putting this path into π in place of the portion between π_{s_1} and π_{t_1} raises W^K by more than |J| = t_1−s_1−1 ≥ (t_1−s_1)/2. From the real intervals (s_1,t_1), (s,t) ∈ 𝒰, one can choose pairwise disjoint ones whose lengths add up to at least half of the length of the union of all of them. These replacements can be made at the same time (disjoint open intervals have t_1 ≤ s_1′ or t_1′ ≤ s_1). The union contains the intervals (t−1,t), (s,t) ∈ 𝒰, which are different, because different chords have different t. So

(2.2) W_max^{K,(x)} ≥ W^K_π+|𝒰|/4 on R.

*Many blocked chords are unlikely.* If |𝒰| < β′n/8, then at least β′n/8 chords of 𝒞 are blocked. There are at most n lower chords, hence at most 2^n subsets of 𝒞. Blocking depends only on the weights off π; so, given the weights on π, [B, Lemma 3.3], applied to every subset of 𝒞 with at least β′n/8 elements (r_0 is at most the number of turns, so r_0 ≤ κn ≤ β′n/16), gives for this event a probability ≤ 2^n·2·8^{n+1}(8q_M^{1/4})^{β′n/16} ≤ 16e^{−n}.
So P(W^K_π > W_max^{K,(x)}−β′n/32) ≤ 16e^{−n}+e^{−cε(n−1)/4} ≤ 50e^{−c_*(n−1)} for every such π, and the union bound of [B, Section 4] gives, for n large and all x ∈ C_β with ‖x‖ = n,

(2.3) P(some π from 0 to x with fewer than κn turns has W^K_π > W_max^{K,(x)}−β′n/32) ≤ e^{−κn}.

Now let π ∈ Π_max^{(x)} (for ω) have fewer than κn turns, let the event in (2.3) not occur, and let G_n^{(K)} < β′n/64. By (2.1) W_max^{(x)} = W_π ≤ W^K_π+β′n/64 ≤ W_max^{K,(x)}−β′n/64 < W_max^{(x)}: a contradiction. So the probability in (a) is ≤ e^{−κn}+P(G_n^{(K)} ≥ β′n/64) → 0.
(b) Let N = n−1. *First, there is β > 0 such that with probability tending to 1 no π ∈ Π_max^{(n)} ends outside C_β.* Take M with 4q_M^{1/4} ≤ e^{−4}, K from Lemma C1 for η = 1/32, c from [B, 1.1] for ω^K_0 and M+1, m_1 with H(1/m_1) ≤ c/64, c_♯ = min(1,c/32), β ∈ (0,1/8] with β ≤ c_♯/4 and H(β)+β ln(d−1) ≤ c_♯/2. Let π be a path from 0 with N ≥ 8m_1 steps that ends outside C_β; atypical as in (a), R = {|U| < N/8}, σ and A_σ as in [B, Section 5]. If A_σ has a site on level N, there are h ≤ σ < 7N/8 and a good path with N−h sites from π_h to level N; on R the interval {h+1,…,N}, longer than N/8, is not atypical, so W_max^{K,(n)} ≥ W^K_π+(N−h) > W^K_π+N/8. The probability that A_σ has no site on level N is ≤ e^{−N} for N large, by the contour bound of [B, Section 5]. With P(R^c) ≤ e^{−cN/32} and the number of such π as there, P(some π of this kind has W^K_π > W_max^{K,(n)}−N/8) ≤ 2d e^{−c_♯N/2}. As in (a), with (2.1) and P(G_N^{(K)} ≥ N/32) → 0, the claim follows.
*Second,* for this β take κ, K from (a). Every π ∈ Π_max^{(n)} is in Π_max^{(x)} for its end x. By (2.3), summed over the at most (N+1)^d points x ∈ C_β with ‖x‖ = N, and by P(G_N^{(K)} ≥ β′N/64) → 0, with probability tending to 1 no π ∈ Π_max^{(x)}, x ∈ C_β, ‖x‖ = N, has fewer than κN turns. ∎

## 3. Conclusion

Let s* = sup supp ν. If s* is an atom, then ω_0 ≤ s*, E e^{tω_0^+} < ∞, and [B] gives (T1) and (T2), even with a rate. So let s* not be an atom, and let a be an atom of ν. Let κ be given by Lemma C2, and take ε, K_0, a_0, b, D_0, m, R for this κ as in [A, Section 3], where K_0 is the number K of [A], not the level K of Section 2 (law with an atom below its top; (M) is not needed for this choice). Let 𝓑_n be the event that every directed path in Λ_n has at most εn sites with ω > a_0 and at most εn turns y with ω_{y*} < −K_0. By the proof of [A, Lemma 6] P(𝓑_n^c) ≤ e^{−εn}+e^{−εn/2}, and on 𝓑_n, for n large, every directed path from 0 with n steps and at least κn turns has at least κn/2 good turns ((g1)–(g3) make sense for every directed path from 0 to x, and the proof of [A, Lemma 6] does not use that π is maximal). By [A, Lemma 5] with δ_3 = κ/2, which holds for every law and all x, there is δ_4 > 0 with P(|Π_max^{(x)}| ≤ 2^{δ_4n} and some π ∈ Π_max^{(x)} has at least κn/2 good turns) ≤ e^{−δ_4n} for all x with ‖x‖ = n large.

*Paths to x ∈ C_β:* P(|Π_max^{(x)}| ≤ 2^{δ_4n}) ≤ P(some π ∈ Π_max^{(x)} has fewer than κn turns)+P(𝓑_n^c)+e^{−δ_4n} → 0, uniformly, by Lemma C2(a).

*Paths with n sites:* let N = n−1, π ∈ Π_max^{(n)}, x its end. Then Π_max^{(x)} ⊂ Π_max^{(n)}. So, with Lemma C2(b), P(|Π_max^{(n)}| ≤ 2^{δ_4N}) ≤ P(some π ∈ Π_max^{(n)} has fewer than κN turns)+P(𝓑_N^c)+(N+1)^de^{−δ_4N} → 0, and 2^{δn} ≤ 2^{δ_4N} for δ = δ_4/2 and n ≥ 2. ∎

## 4. What remains open
Laws with ∫_0^∞P(ω_0 > s)^{1/d}ds = ∞. If s^dP(ω_0 > s) does not tend to 0 as s → ∞, then Lemma C1 is false: for every η > 0 and K the largest weight in Λ_n exceeds ηn+K with a probability that does not tend to 0. For the laws between this case and (I) we have no result.
