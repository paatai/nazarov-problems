## 5. Sufficiency: what is proved (3 ⇒ 2) and what is missing (2 ⇒ 1)

By Section 4, 1 ⇒ 2 ⇒ 3 ⇒ 4 (every c > 0) and 4 ⇒ 3 (with c/√2). So the sufficiency part of Theorem 1 is equivalent to: **3 with one constant c > 0 ⇒ 1.** Section 5.1 proves 3 ⇒ 2 (both versions). Then the whole theorem reduces to 2 ⇒ 1, which I did not reconstruct (Section 5.2).

*Level.* Section 5.1 was found after the hints were read (08:22 PT); the rule T̂ has the shape of the rule in hint H8 (observed frequencies at a later time, a uniform threshold). The proofs are my own. Section 5.1 does not use the end point devices of the hints.

**Lemma 3 (concentration in the metric d).** If S ~ Bin(N,x) and Y = S/N, then P(√N d(x,Y) ≥ t) ≤ 2e^{−t²} for t ≥ 0.
*Proof.* (Known; Lemma on the angle in Section 8 of `paper/factory-moments`.) For y > x, P(Y ≥ y) ≤ e^{−N D(y‖x)} (Hoeffding), and by concavity of log, −D(y‖x) = 2[y log√(x/y) + (1−y) log√((1−x)/(1−y))] ≤ 2 log(√(xy)+√((1−x)(1−y))) = 2 log cos d(x,y) ≤ −d(x,y)². Symmetrically for y < x; d(x,·) is monotone on each side. ∎

### 5.1 Proposition 4: 3 ⇒ 2 (uniform and pointwise)

Let f satisfy (∂) and 3, with a system of widths s and a constant c; as W_n decreases when c decreases, assume c ≤ 1. Put β = α in the uniform version, β = 0 in the pointwise version, and Σ(p) = Σ_{n∈𝔻, nv(p)≥1} n^αW_n(p). In the uniform version C_U := max{1, sup_pΣ(p)} < ∞, so W_n(p) ≤ C_Un^{−α} on 𝒬; in the pointwise version put C_U = 1. Every width satisfies s_{m,y}(n) ≥ s_0 := (log 4)^{1/2}, because each term exp(−s²) is at most ¼. Also W_n(p) ≥ b_n(f;p) on 𝒬 (source (n,p)).

*The rule.* For k ∈ 𝔻, x ∈ [0,1] let
 Ŵ_k(x) = sup{b_m(f;y) : (m,y) ∈ 𝒬, m ≥ k, kv(y) ≥ 1, d(x,y) ≤ ½c·s_{m,y}(k)·k^{−1/2}} (sup ∅ = 0),
 w_k(x) = k^{−β} if kv(x) < 12, w_k(x) = Ŵ_k(x) if kv(x) ≥ 12.
Let λ' ∈ 𝔻 be large (depending on c and C_U), X_j = S_j/j, let Θ be uniform on (0,1), independent of the tosses, and put T̂ = λ'·min{k ∈ 𝔻 : w_k(X_{λ'k}) < Θ}. For n < λ' we have T̂ > n. For n ∈ 𝔻, n ≥ λ', with K = n/λ' ∈ 𝔻: {T̂ > n} = {w_k(X_{λ'k}) ≥ Θ for all k ∈ 𝔻, k ≤ K} ∈ 𝓕_n (up to auxiliary randomness), and
 (5.1) P_p(T̂>n) = E_p min{1, min_{k∈𝔻, k≤K} w_k(X_{λ'k})}.
(X_{λ'k} takes finitely many values, so no measurability question arises.)

**(a) Lower bound.** If λ' is large, then P_y(T̂>n) ≥ b_n(f;y)/(2C_U) for all (n,y) ∈ 𝒬.
*Proof.* Let n ≥ λ' (otherwise the probability is 1 ≥ b_n). Let k ∈ 𝔻, k ≤ K, X = X_{λ'k}.
(i) If kv(X) < 12, then w_k(X) = k^{−β} ≥ n^{−β} ≥ b_n(f;y)/C_U: in the uniform version b_n(f;y) ≤ W_n(y) ≤ C_Un^{−α}; in the pointwise version w_k(X) = 1.
(ii) Let kv(X) ≥ 12 and kv(y) ≥ 1. The source (n,y) is admissible in Ŵ_k(X) as soon as √k d(X,y) ≤ ½c s_{n,y}(k), and then w_k(X) ≥ b_n(f;y). By Lemma 3 with N = λ'k this fails with probability at most 2exp(−μ s_{n,y}(k)²), μ = λ'c²/4 ≥ 1. As exp(−s²) ≤ ¼, exp(−μs²) ≤ 4^{1−μ}exp(−s²), so the sum over k of these probabilities is at most 2·4^{1−μ}·¼ = 2·4^{−μ}.
(iii) Let kv(X) ≥ 12 and kv(y) < 1. By symmetry let y ≤ ½, so ky ≤ 2kv(y) < 2. Since v(X) ≥ 12/k and v ≤ ¼, k ≥ 48; hence X ≥ v(X) ≥ 12/k if X ≤ ½, and X > ½ ≥ 12/k otherwise. So S_{λ'k} ≥ 12λ', where S_{λ'k} ~ Bin(λ'k, y) has mean λ'ky < 2λ'. By Chernoff's bound this has probability at most (e·λ'ky/(12λ'))^{12λ'} = (eky/12)^{12λ'}. The k with ky < 2 are dyadic, so the sum over k is at most 2(e/6)^{12λ'}.
For large λ' the total failure probability is at most ½. On the complement all w_k(X_{λ'k}), k ≤ K, are ≥ b_n(f;y)/C_U (≤ 1), and (5.1) gives the claim. ∎

**(b) Upper bounds.** Let n ∈ 𝔻, n ≥ λ', K = n/λ'. By (5.1), P_x(T̂>n) ≤ E_x min{1, w_K(X_{λ'K})}.
(b1) *Uniform version:* for every admissible source, b_m(f;y) ≤ W_m(y) ≤ C_Um^{−α} ≤ C_UK^{−α}. So w_K ≤ C_UK^{−α} on [0,1], and P_x(T̂>n) ≤ C_U(λ'/n)^α for all x ∈ [0,1].
(b2) *Cost.* Let p ∈ (0,1), nv(p) ≥ 1, X = X_{λ'K}, D = √K d(X,p); by Lemma 3, P(D ≥ t) ≤ 2e^{−λ't²}.
 *Case A: Kv(p) < 24.* Then 1/v(p) ≤ n < 24λ'/v(p): at most log₂(24λ')+1 values of n, each with n^αP_p(T̂>n) ≤ C (uniform, by (b1)) or ≤ (24λ'/v(p))^α (pointwise).
 *Case B: Kv(p) ≥ 24.* Let 𝒳 be the exceptional event {kv(X) < 12} ∪ {D ≥ c_2√(Kv(p))} with c_2 = cs_0/16 and k = K in the first set. If Kv(X) < 12, then √v(X) < (v(p)/2)^{1/2}, so by (2.1) d(X,p) ≥ √v(p) − √v(X) ≥ 0.29√v(p), and D ≥ 0.29√(Kv(p)). So P(𝒳) ≤ 4exp(−c_3λ'Kv(p)), c_3 = c_3(c) > 0. On 𝒳 use w_K ≤ 1 (pointwise) or w_K ≤ C_UK^{−α} (uniform).
 Off 𝒳 let (m,y) be an admissible source for Ŵ_K(X).
 – If D ≤ ½c s_{m,y}(K), then d(p,y) ≤ c s_{m,y}(K)K^{−1/2}; so (m,y) is admissible for W_K(p), and b_m(f;y) ≤ W_K(p).
 – If D > ½c s_{m,y}(K) (hence D > ½cs_0), then d(p,y) ≤ DK^{−1/2}+½cs_{m,y}(K)K^{−1/2} < 2DK^{−1/2}. Let i ≥ 0 be the integer with 2^{i−1}cs_0 ≤ D < 2^ics_0 and K_i := 4^{−i−2}K. Then K_i ∈ 𝔻 or K_i < 1, and 2DK^{−1/2} < 2^{i+1}cs_0K^{−1/2} = ½cs_0K_i^{−1/2}. Since D < c_2√(Kv(p)), 4^iK^{−1} ≤ 4D²/(c²s_0²K) < 4c_2²v(p)/(c²s_0²) = v(p)/64, so K_iv(p) > 4 (in particular K_i ≥ 1). By (2.1), |√v(y) − √v(p)| ≤ d(p,y) < ½cs_0K_i^{−1/2} < 0.3√v(p), so v(y) ≥ 0.49v(p) > 1/K_i. Therefore (m,y) (note m ≥ K ≥ K_i) is admissible for W_{K_i}(p), because d(p,y) ≤ cs_0K_i^{−1/2} ≤ cs_{m,y}(K_i)K_i^{−1/2}; so b_m(f;y) ≤ W_{K_i}(p).
 Consequently, with 𝟙_i := 1 if K_iv(p) ≥ 1 and 0 otherwise,
 w_K(X) ≤ W_K(p) + Σ_{i≥0}1{D ≥ 2^{i−1}cs_0}𝟙_iW_{K_i}(p) + 1_𝒳·(1 or C_UK^{−α}).
 Take expectations and sum over all n = λ'K in case B with the weight n^α = λ'^αK^α. Since Σ_KK^α𝟙_iW_{4^{−i−2}K}(p) ≤ 4^{(i+2)α}Σ(p), the first two groups give at most λ'^α(1+Σ_{i≥0}2exp(−λ'4^{i−1}c²s_0²)4^{(i+2)α})Σ(p) ≤ CΣ(p). The third group gives, over dyadic K ≥ 24/v(p), at most Σ_K λ'^αK^α·4exp(−c_3λ'Kv(p))·(1 or C_UK^{−α}), which is ≤ C(λ')v(p)^{−α} (pointwise) resp. ≤ C(λ', C_U) (uniform).
 So **Σ_{n∈𝔻, nv(p)≥1} n^αP_p(T̂>n) ≤ C(1+Σ(p)) in the uniform version** (C independent of p), **and it is finite for every p ∈ (0,1) in the pointwise version.** In particular T̂ < ∞ P_p-a.s. for p ∈ (0,1). ∎

**(c) Conclusion.** Apply the construction "The rule T" of Section 3 with N replaced by T̂. Its proof of regularity used only that N is a rule, finite for p ∈ (0,1), with P_x(N>n) ≤ C_0a_n on [0,1] (a_n = n^{−α} in the uniform version by (b1); a_n = 1 in the pointwise version). So T is regular, and M_n(p) = P_p(T>n) ≥ ½w_0P_p(T̂>n) ≥ c'b_n(f;p) on 𝒬 by (a). For the moment sum: the terms with 2^jR and the terms with 2^j > n are treated as in Section 3. For the terms with 2^jT̂, Σ_{nv(p)≥1}n^αP_p(T̂>n2^{−j}) = 2^{jα}Σ_{k∈𝔻, kv(p)≥2^{−j}}k^αP_p(T̂>k); here the k with 2^{−j} ≤ kv(p) < 1 contribute at most C(j+1) (uniform, by (b1)) or Cv(p)^{−α} (pointwise), and the k with kv(p) ≥ 1 are bounded by (b2). With the weights w_j = (1−2^{−γ})2^{−γj} and γ > α the sum over j converges. Together with (∂), which is part of 3, this is condition 2 of Theorem 1, in the same version. ∎

Hence **2 ⇔ 3 ⇔ 4** (for 4 with the constant changed by the factor √2 as in Section 4), and **1 ⇒ 2**.

### 5.2 What is missing: 2 ⇒ 1

NOT RECONSTRUCTED. The missing step is exactly the following statement.
*Let f satisfy (∂), and let T be a regular rule with b_n(f;p) ≤ CP_p(T>n) on 𝒬 and with Σ_{n∈𝔻, nv(p)≥1}n^αP_p(T>n) bounded uniformly in p ∈ (0,1) (resp. finite for every p ∈ (0,1)). Then f has (U) (resp. (P)).*
The hints propose two lemmas for it, which I did not prove: H7 (end points: toss once, wait for the other symbol with killing times, reduce f to a function g on (0,1)) and H6 (unbiased estimation: a rule N_Z and a bounded, 𝓕_{N_Z}-measurable Z with E_pZ = g(p) and P_p(N_Z > C_*n) ≤ C_*P_p(T>n)).

Three routes that I tried and that do not give it (for the record):
1. *Consistent sandwiches with a barrier function* (the method of `paper/factory-moments`, Theorem on the condition (L_κ)). The barrier Φ_n must satisfy Φ_{2n} ≤ 2^{−σ}Φ_n and Φ_n(x) ≤ (1+√n d(x,x')/c)^κΦ_n(x') with κ/c small. Then a single source (m,y) of size b costs at a point at distance D from y at least about b·D^{−2α}(mD²)^σ, more than the charge of order b(c/D)^{2α} in condition 3 by the factor (mD²)^σ. So this method cannot prove 3 ⇒ 1 in full.
2. *The survival function of a rule as barrier.* Its Bernstein coefficients are exactly consistent, but between the degrees n and 2n its coefficients must decrease by at least a multiple of the local error e_n(f;·), conditionally on the number of heads in 2n tosses. This forces the survival to contain a potential of the future errors, evaluated at the observed frequency; the comparison of the observed frequency with the final one over log n dyadic scales loses an iterated logarithm.
3. *Unbiased estimators with independent random truncation of the levels* (accuracy levels AB^{−i}, level i used with probability B'^{−i}): the estimator is bounded only if B' < B, and then the tail is only P_p(T>n)^θ with θ < 1.
Hint H6 avoids these obstacles by stopping each level at an observed frequency and then using a fresh sample, larger by a constant factor, with the operator Σ_{l<ν}(I − 𝓑_N)^l; I did not complete this construction in the time available.

I found no counterexample and no reason to doubt 2 ⇒ 1.
