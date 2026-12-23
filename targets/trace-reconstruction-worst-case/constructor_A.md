Curated by Paata Ivanisvili

# N203, worst-case trace reconstruction: small retention probability and the deck problem (constructor A)

Work on 22 December 2026, 03:13–04:02 PT (Pacific time). Statements for a blind reconstruction: `blind_statements_A.md`.

**Status: PARTIAL.** For fixed deletion probability q, nothing new is proved. The question of the source for fixed q stands as on the sheet: the answer "not polynomial" rests on the manuscript QLB, and the order of log T(n) between log n · log log n and (log n)^3 (up to log log factors) is open. New are three results on the dependence on the retention probability p = 1 − q:

- Theorem 1 determines the number of traces for small p up to a factor that does not depend on p. For fixed n it is of order p^{−κ(n)} as p → 0, where κ(n) is the threshold of the deck problem (the least k such that the k-letter subsequences, with multiplicity, determine every word of length n).
- Theorem 2 gives lower bounds that grow faster than every power of 1/p, for all n ≥ p^{−1/2}. For p = n^{−a} the number of traces is more than every power of n. Parts (1) and (a) have a complete proof of about one page from first principles; part (b) uses the theorem of Dudík and Schulman.
- Theorem 3 ties the power of 1/p in any upper bound of the form exp(C p^{−α} (log n)^β) to the order of κ(n). With α < 1 such a bound would improve the known bound κ(n) = O(√n) (Krasikov–Roditty 1997) by a power of n. The best upper bound for trace reconstruction, UB1, has α = 1.

Not claimed: any statement for fixed p as n → ∞, any algorithm with fast running time, or any new bound for κ(n).

## 1. Claims

### Definitions

All logarithms are natural unless a base is written.

- *Words.* For a word x over {0,1}, |x| is its length. For S ⊆ {1,…,|x|}, x_S is the word of the letters of x at the places in S, in increasing order. N(u,x) is the number of S with |S| = |u| and x_S = u; so N(∅,x) = 1.
- *Decks.* The k-deck of x is the function u ↦ N(u,x) on {0,1}^k. Write x ≈_k y if N(u,x) = N(u,y) for all words u with |u| ≤ k.
- *Deck threshold.* For n ≥ 1 and 𝒞 ⊆ {0,1}^n with at least two elements, κ(𝒞) is the least k in {1,…,n} such that any two different elements of 𝒞 have different k-decks. (k = n works: the n-deck of x is the indicator function of x.) κ(n) = κ({0,1}^n).
- *Traces.* For 0 < p ≤ 1, a trace of x ∈ {0,1}^n is x_S, where S contains each place independently with probability p.
- *Number of traces.* For 0 < δ < 1/2, T_p(𝒞,δ) is the least T ≥ 1 for which some function X̂ of T words recovers every x ∈ 𝒞 from T independent traces with probability at least 1 − δ. T_p(n,δ) = T_p({0,1}^n,δ) = T(n,1−p,δ) in the notation of the sheet.
- Bin(n,p) is a binomial variable, C(n,k) the binomial coefficient.

### Theorem 1 [proved]
Let n ≥ 1, let 𝒞 ⊆ {0,1}^n have at least two elements, κ = κ(𝒞), 0 < p ≤ 1, 0 < δ < 1/2, π = P[Bin(n,p) ≥ κ]. Then

(1 − 2δ)/π ≤ T_p(𝒞,δ) ≤ 1 + 16 C(n,κ)² (κ + 1 + log(1/δ))/π.

The lower bound holds also for randomized estimators.

### Corollary 1 [proved]
For n ≥ 1 and 0 < δ < 1/2 there are 0 < c < C, depending only on n and δ, with c p^{−κ(n)} ≤ T_p(n,δ) ≤ C p^{−κ(n)} for all 0 < p ≤ 1/2. So log T_p(n,δ)/log(1/p) → κ(n) as p → 0.

### Corollary 2 [proved]
For 0 < δ < 1/2 there is C_δ such that for all n ≥ 2 and real A ≥ 1, with p = n^{−A}: |log T_p(n,δ)/(κ(n) log(1/p)) − 1| ≤ C_δ/A.

### Theorem 2 [(1) and (a) proved; (b) proved, given the refereed theorem of Dudík and Schulman]
Let 0 < δ < 1/2, 0 < p ≤ 1/1000, n ≥ 1 and m = min(n, ⌈p^{−1/2}⌉). Then

(1) T_p(n,δ) ≥ (1 − 2δ) p^{−κ(m)/4}.

Consequences for integers n ≥ p^{−1/2}:

(a) T_p(n,δ) ≥ (1 − 2δ) p^{−(1/8) log₂(1/p)}.

(b) There is an absolute c > 0 with T_p(n,δ) ≥ (1 − 2δ) p^{−(1/4) exp(c √(log(1/p)))}.

In particular, for 0 < a ≤ 2, n ≥ 1000^{1/a} and p = n^{−a}: T_p(n,δ) ≥ (1 − 2δ) n^{(a²/8) log₂ n} and T_p(n,δ) ≥ (1 − 2δ) n^{(a/4) exp(c √(a log n))}.

### Theorem 3 [proved]
(i) Let α, β ≥ 0, C ≥ 1 and suppose T_p(n,1/3) ≤ exp(C p^{−α}(log 2n)^β) for all n ≥ 2 and p ∈ [1/n,1]. Then κ(n) ≤ C′ n^{α/(1+α)} (log 2n)^{β/(1+α)} for all n ≥ 2, with C′ = C′(C,α).

(ii) Let 0 < c ≤ 1, 0 < γ < 1 and suppose κ(m) ≥ c m^γ for all m ≥ 1. Then there is c′ = c′(c,γ) > 0 such that log T_p(n,δ) ≥ c′ p^{−γ/(1−γ)} + log(1 − 2δ) for all 0 < p ≤ c/(2e²), all integers n ≥ p^{−1/(1−γ)} and all 0 < δ < 1/2.

### Corollary 3 [conditional on UB1, only for its first sentence]
The bound of UB1 (α = 1, β = 3 + ε for every ε > 0) gives κ(n) ≤ C_ε √n (log 2n)^{3/2+ε}. This is weaker than the bound κ(n) ≤ ⌊16√n/7⌋ + 5 of Krasikov and Roditty, so the two are consistent. A bound exp(C p^{−α}(log 2n)^β) with some α < 1 would give κ(n) ≤ n^{α/(1+α)+o(1)}, where α/(1+α) < 1/2, and so improve the bound of Krasikov and Roditty by a power of n.

## 2. Claim ledger

| Claim | Tag |
|---|---|
| Lemmas 1–3, 5–7 | [proved] |
| Lemma 4 | [proved], uses Dudík–Schulman 2003, Theorem 4 (refereed) |
| Theorem 1, Corollaries 1, 2 | [proved] |
| Theorem 2 (1) and (a) | [proved], from first principles |
| Theorem 2(b) | [proved], uses Dudík–Schulman 2003, Theorem 4 (refereed) |
| Theorem 3 | [proved] |
| Corollary 3, first sentence | [conditional on UB1] |
| Exact checks for n ≤ 10 and a simulation for n = 4 (Section 4) | [numerical], not used in the proofs |

## 3. Proofs

### 3.1 Decks

**Lemma 1 (lower decks).** Let |x| = n, 0 ≤ j ≤ k ≤ n and |u| = j. Then C(n−j,k−j) N(u,x) = Σ_{|v|=k} N(u,v) N(v,x). So words of equal length n with the same k-deck satisfy x ≈_k y.

*Proof.* Count pairs (S,R) with S ⊆ R ⊆ {1,…,n}, |S| = j, |R| = k and x_S = u. For fixed S there are C(n−j,k−j) sets R. For fixed R, put v = x_R; the sets S ⊆ R with x_S = u correspond to the embeddings of u into v, so there are N(u,v) of them, and the number of R with x_R = v is N(v,x). ∎

**Lemma 2 (concatenation).** N(w,uv) = Σ N(w′,u) N(w″,v), summed over the |w| + 1 factorizations w = w′w″. So x ≈_k y implies xz ≈_k yz for every word z.

*Proof.* Split an index set of uv into its parts in u and in v. ∎

**Lemma 3 (properties of κ).**
(a) If 𝒞 ⊆ {0,1}^n has at least two elements, there are different x, y ∈ 𝒞 with x ≈_{κ−1} y, κ = κ(𝒞).
(b) If two different words of length ℓ ≤ m satisfy x ≈_k y, then κ(m) ≥ k + 1.
(c) κ(m) ≥ log₂ m for m ≥ 1, and κ(m) ≥ 2 for m ≥ 2. (The Thue–Morse example is due to Manvel, Meyerowitz, Schwenk, Smith and Stockmeyer 1991; the short proof is included.)

*Proof.* (a) If κ = 1, take any two different elements: the 0-deck is constant. If κ ≥ 2, then by minimality there are different x, y ∈ 𝒞 with equal (κ−1)-decks; κ − 1 ≤ n − 1, so Lemma 1 gives x ≈_{κ−1} y. (b) By Lemma 2, x0^{m−ℓ} and y0^{m−ℓ} are different words of length m with x0^{m−ℓ} ≈_k y0^{m−ℓ}. If k ≥ m, taking u = x0^{m−ℓ} gives a contradiction; so k < m, and the two words have equal k-decks, hence also equal j-decks for every 1 ≤ j ≤ k. So no j ≤ k is admissible in the definition of κ(m), and κ(m) ≥ k + 1. (c) Let x_0 = 0, y_0 = 1, x_{k+1} = x_k y_k, y_{k+1} = y_k x_k (Thue–Morse words of length 2^k). They are different, since x_k begins with 0 and y_k with 1. Claim: x_k ≈_k y_k. For k = 0 this is clear. If it holds for k, let |w| ≤ k + 1. By Lemma 2, N(w, x_k y_k) = Σ N(w′,x_k) N(w″,y_k). If |w′|, |w″| ≤ k, the term equals N(w′,y_k) N(w″,x_k), the corresponding term for y_k x_k. If |w| = k + 1, the two remaining terms, with w′ or w″ empty, have the sum N(w,x_k) + N(w,y_k), which is symmetric in x_k and y_k. So N(w, x_k y_k) = N(w, y_k x_k), and the claim holds for k + 1. By (b), κ(m) ≥ k + 1 whenever 2^k ≤ m. So κ(m) ≥ ⌊log₂ m⌋ + 1 ≥ log₂ m, and κ(m) ≥ 2 for m ≥ 2. ∎

**Lemma 4 (Dudík–Schulman, for all m).** There is an absolute c₀ > 0 with κ(m) ≥ exp(c₀ √(log m)) for all m ≥ 2.

*Proof.* Let S(k) be the least n for which there are different words x, y of length n with N(w,x) = N(w,y) for all |w| ≤ k [DS, Definitions 1 and 2; binary words suffice there]. [DS, Theorem 4]: S(k) ≤ exp(((3 + o(1))/(2 log 3)) (log k)²). Since 3/(2 log 3) < 3, there is k₀ ≥ 2 with S(k) ≤ exp(3 (log k)²) for k ≥ k₀. Let m ≥ m₀ := exp(3 (log(k₀+1))²) and k = ⌊exp(√(log m/3))⌋. Then exp(√(log m/3)) ≥ k₀ + 1, so k ≥ k₀ and S(k) ≤ exp(3 (log k)²) ≤ m. Lemma 3(b) with the words of length S(k) gives κ(m) ≥ k + 1 ≥ exp(√(log m/3)). For 2 ≤ m < m₀, κ(m) ≥ 2 by Lemma 3(c). So c₀ = min(1/√3, (log 2)/√(log m₀)) works. ∎

### 3.2 Traces

**Lemma 5 (law of a trace).** Let |x| = n and let Y be a trace of x with retention probability p.
(a) P[Y = u] = N(u,x) p^{|u|} (1−p)^{n−|u|}. In particular |Y| has the law Bin(n,p).
(b) Let 1 ≤ k ≤ j ≤ n with P[|Y| = j] > 0, and let v ∈ {0,1}^k. Then E[ N(v,Y)/C(j,k) | |Y| = j ] = N(v,x)/C(n,k).

*Proof.* (a) P[Y = u] = Σ P[S], summed over the sets S with x_S = u; each has |S| = |u| and probability p^{|u|}(1−p)^{n−|u|}. (b) Given |Y| = j, the set S of retained places is uniform among the j-subsets of {1,…,n}, since all of them have the same probability. N(v,x_S) is the number of k-subsets R ⊆ S with x_R = v. For a fixed k-subset R, P[R ⊆ S] = C(n−k,j−k)/C(n,j) = C(j,k)/C(n,k). Sum over the N(v,x) sets R with x_R = v and divide by C(j,k). ∎

**Lemma 6 (tail).** For 1 ≤ k ≤ n and 0 < p ≤ 1: P[Bin(n,p) ≥ k] ≤ C(n,k) p^k ≤ (enp/k)^k. If also p ≤ 1/2, then P[Bin(n,p) ≥ k] ≥ C(n,k) p^k (1−p)^{n−k} ≥ C(n,k) p^k e^{−2np}.

*Proof.* If at least k places are retained, then all places of some k-set are retained; a union bound over the C(n,k) sets gives the first inequality, and C(n,k) ≤ (en/k)^k the second. The lower bound is P[Bin(n,p) = k], and 1 − p ≥ e^{−2p} for 0 ≤ p ≤ 1/2, since the concave function log(1−p) + 2p vanishes at p = 0 and equals 1 − log 2 > 0 at p = 1/2. ∎

### 3.3 Proof of Theorem 1

**Lower bound.** Let x ≠ y be as in Lemma 3(a). Let P_x and P_y be the laws of a trace of x and of y. By Lemma 5(a) and x ≈_{κ−1} y, they give the same probability to every word of length at most κ − 1. Both give the probability π to the words of length at least κ. So the total variation distance satisfies

d(P_x,P_y) = ½ Σ_u |P_x(u) − P_y(u)| ≤ ½ (π + π) = π.

Let an estimator X̂, possibly randomized, recover x and y from T traces with probability at least 1 − δ each. Since x ≠ y, the event {X̂ = x} has probability at least 1 − δ under P_x^{⊗T} and at most δ under P_y^{⊗T}. So 1 − 2δ ≤ d(P_x^{⊗T}, P_y^{⊗T}) ≤ T d(P_x,P_y) ≤ Tπ.

**Upper bound.** Write C = C(n,κ). For x ∈ 𝒞 and v ∈ {0,1}^κ put D_x(v) = N(v,x)/C.

- *The numbers D_x separate 𝒞.* If x ≠ y in 𝒞, their κ-decks differ, so N(v,x) ≠ N(v,y) for some v, and |D_x(v) − D_y(v)| ≥ 1/C.
- *Unbiased statistic.* For a word z with |z| ≥ κ put f_z(v) = N(v,z)/C(|z|,κ) ∈ [0,1]. By Lemma 5(b), E[f_Y(v) | |Y| = j] = D_x(v) for every j ≥ κ with P[|Y| = j] > 0. So E[f_Y(v) | |Y| ≥ κ] = D_x(v).

Let M = ⌈2C² ((κ+2) log 2 + log(1/δ))⌉ and T = ⌈(2M + 8 log(2/δ))/π⌉. The estimator: let Z_1,…,Z_M be the first M of the T traces that have length at least κ, and F(v) = (1/M) Σ_i f_{Z_i}(v). If there are fewer than M such traces, or if no y ∈ 𝒞 satisfies max_v |F(v) − D_y(v)| < 1/(2C), output a fixed word. Otherwise output such a y; it is unique, by the first item. This is a function of the T traces.

*Error.* Let x be the true word. Continue the T traces to an infinite sequence of independent traces, and let Z_1, Z_2,… be the traces of length at least κ in it. They are independent, each with the law of Y given |Y| ≥ κ. If at least M of the first T traces have length at least κ, the Z_i of the estimator are these. The estimator errs only if one of the following events happens.

- *E₁: fewer than M of the first T traces have length at least κ.* Their number is Bin(T,π), with mean μ = Tπ ≥ 2M + 8 log(2/δ). By the Chernoff bound P[Bin(T,π) ≤ μ/2] ≤ e^{−μ/8}, P(E₁) ≤ δ/2.
- *E₂: |F(v) − D_x(v)| ≥ 1/(2C) for some v*, where F is computed from the infinite sequence. By Hoeffding's inequality for M independent variables with values in [0,1], each v has probability at most 2 exp(−2M/(2C)²) = 2 exp(−M/(2C²)). There are 2^κ words v, so P(E₂) ≤ 2^{κ+1} exp(−M/(2C²)) ≤ 2^{κ+1} 2^{−(κ+2)} δ = δ/2.

If neither happens, x is the unique element y of 𝒞 with max_v |F(v) − D_y(v)| < 1/(2C), and the output is x. So the error probability is at most δ, and T_p(𝒞,δ) ≤ T.

*Size of T.* T ≤ 1 + (2M + 8 log(2/δ))/π, and since C ≥ 1,

2M + 8 log(2/δ) ≤ 2 + 4C² ((κ+2) log 2 + log(1/δ)) + 8 log 2 + 8 log(1/δ) ≤ C² (4κ log 2 + 2 + 16 log 2 + 12 log(1/δ)) ≤ 16 C² (κ + 1 + log(1/δ)),

because 4 log 2 < 16 and 2 + 16 log 2 < 14. ∎

### 3.4 Proof of Corollaries 1 and 2

Let κ = κ(n), C = C(n,κ), L = log(1/δ).

*Corollary 1.* Lower bound: π ≤ C p^κ (Lemma 6), so T_p(n,δ) ≥ ((1−2δ)/C) p^{−κ}. Upper bound: for p ≤ 1/2, π ≥ C p^κ (1−p)^{n−κ} ≥ 2^{−n} C p^κ. So T_p(n,δ) ≤ 1 + 16·2^n C (κ+1+L) p^{−κ} ≤ (1 + 16·2^n C (κ+1+L)) p^{−κ}. Dividing the logarithms by log(1/p) → ∞ gives the limit.

*Corollary 2.* Let p = n^{−A} with n ≥ 2, A ≥ 1. Then p ≤ 1/2 and np ≤ 1 ≤ κ. By Lemma 6, C p^κ e^{−2κ} ≤ π ≤ C p^κ. The lower bound of Theorem 1 gives log T ≥ κ log(1/p) − log C − log(1/(1−2δ)). For the upper bound, put X = 16 C (κ+1+L) e^{2κ} p^{−κ} ≥ 16. Theorem 1 gives T ≤ 1 + X ≤ (17/16) X, so log T ≤ κ log(1/p) + log C + 2κ + log(κ+1+L) + log 17. Since log C ≤ κ(1 + log n) and log(κ+1+L) ≤ κ + log(2+L) (as κ+1+L ≤ κ(2+L)),

|log T − κ log(1/p)| ≤ κ (log n + 4) + log(2+L) + 3 + log(1/(1−2δ)).

Divide by κ log(1/p) = κ A log n, where κ ≥ 1 and log n ≥ log 2. The result is at most C_δ/A. ∎

### 3.5 Proof of Theorem 2

**Lemma 7 (short words give lower bounds for long words).** For 1 ≤ m ≤ n and 0 < δ < 1/2: T_p(n,δ) ≥ (1 − 2δ)/P[Bin(m,p) ≥ κ(m)].

*Proof.* Let x′ ≠ y′ in {0,1}^m with x′ ≈_{κ(m)−1} y′ (Lemma 3(a)). Put x = x′0^{n−m} and y = y′0^{n−m}. A trace of x is a trace of x′ followed by 0^B, where B is Bin(n−m,p) and independent of the trace of x′; the same holds for y. So the laws of the traces of x and y are images of those of x′ and y′ under the same random map, and their total variation distance is at most that of x′ and y′. By the lower bound part of the proof of Theorem 1, that distance is at most P[Bin(m,p) ≥ κ(m)]. The last step of that proof, applied to x and y, gives the claim. ∎

**Proof of Theorem 2.** Let m = min(n, ⌈p^{−1/2}⌉). Then 1 ≤ m ≤ n and m ≤ 2p^{−1/2}, since p^{−1/2} ≥ 1. By Lemma 6 (note κ(m) ≤ m) and κ(m) ≥ 1,

P[Bin(m,p) ≥ κ(m)] ≤ (emp/κ(m))^{κ(m)} ≤ (2e p^{1/2})^{κ(m)}.

Since p ≤ 1/1000, (1/4) log(1/p) ≥ (1/4) log 1000 = 1.7269… > 1.6931… = log(2e). So log(1/(2e p^{1/2})) = ½ log(1/p) − log(2e) ≥ ¼ log(1/p), and Lemma 7 gives

T_p(n,δ) ≥ (1 − 2δ) p^{−κ(m)/4}.

This is (1). Now let n be an integer with n ≥ p^{−1/2}. Then m = ⌈p^{−1/2}⌉ ≥ p^{−1/2} and m ≥ 2.
(a) By Lemma 3(c), κ(m) ≥ log₂ m ≥ ½ log₂(1/p).
(b) By Lemma 4, κ(m) ≥ exp(c₀ √(log m)) ≥ exp(c₀ √(½ log(1/p))); take c = c₀/√2.

For p = n^{−a} with 0 < a ≤ 2 and n ≥ 1000^{1/a}: p ≤ 1/1000 and p^{−1/2} = n^{a/2} ≤ n, and log₂(1/p) = a log₂ n, log(1/p) = a log n. ∎

### 3.6 Proof of Theorem 3

**(i)** Let n ≥ 2 and κ = κ(n). If κ ≤ 7, the claim holds with C′ ≥ 7, since n^{α/(1+α)} ≥ 1 and (log 2n)^{β/(1+α)} ≥ (log 4)^{β/(1+α)} ≥ 1. Let κ ≥ 8. Put p = κ/(e²n). Since e² < 8 ≤ κ ≤ n, 1/n < p < 1. By Lemma 6, P[Bin(n,p) ≥ κ] ≤ (enp/κ)^κ = e^{−κ}. Theorem 1 with δ = 1/3 and the hypothesis give

e^κ/3 ≤ T_p(n,1/3) ≤ exp( C (e²n/κ)^α (log 2n)^β ).

Since κ ≥ 8 > 2 log 3, κ/2 ≤ κ − log 3 ≤ C e^{2α} n^α κ^{−α} (log 2n)^β. So κ^{1+α} ≤ 2C e^{2α} n^α (log 2n)^β, and C′ = max(7, (2C e^{2α})^{1/(1+α)}) works.

**(ii)** Put z = (c/(e²p))^{1/(1−γ)} and m = ⌊z⌋. Since p ≤ c/(2e²), c/(e²p) ≥ 2 and z ≥ 2, so m ≥ z/2 and m ≥ 1. Since c ≤ 1 < e², m ≤ z ≤ p^{−1/(1−γ)} ≤ n. By hypothesis κ(m) ≥ c m^γ, so

emp/κ(m) ≤ (ep/c) m^{1−γ} ≤ (ep/c) z^{1−γ} = 1/e.

By Lemma 6, P[Bin(m,p) ≥ κ(m)] ≤ e^{−κ(m)}, and Lemma 7 gives log T_p(n,δ) ≥ κ(m) + log(1−2δ). Finally κ(m) ≥ c m^γ ≥ c (z/2)^γ = c 2^{−γ} (c/e²)^{γ/(1−γ)} p^{−γ/(1−γ)}. ∎

**Corollary 3.** UB1 states log T_p(n,1/3) ≤ C p^{−1} (log n)^3 (1 + log log 2n)^6 for n ≥ 2, 0 < p ≤ 1. The right side is at most C_ε p^{−1} (log 2n)^{3+2ε} for every ε > 0. Theorem 3(i) with α = 1, β = 3 + 2ε gives κ(n) ≤ C′ n^{1/2} (log 2n)^{3/2+ε}. For α < 1, α/(1+α) < 1/2, and the powers of log n contribute n^{o(1)}. ∎

## 4. Checks (numerical, not used)

An exact computation for small n (a few seconds) confirms the definitions: κ(1) = 1, κ(2) = κ(3) = 2, κ(4) = κ(5) = κ(6) = 3 and κ(7) = … = κ(10) = 4, in agreement with the known values S(2) = 4 and S(3) = 7. The Thue–Morse words x_k, y_k satisfy ≈_k but not ≈_{k+1} for k ≤ 4. For 0110 and 1001 the total variation distance of the trace laws equals P[Bin(4,p) ≥ 3] exactly (for p = 1/10 and p = 1/2), so the lower-bound argument is sharp there. For n = 4, p = 0.3, δ = 1/3 the estimator of Section 3.3 made no error in 96 runs (six for each word).

## 5. What this says about the question, and what stays open

**The question.** The source (Nazarov–Peres 2017, Section 1) asks, for given δ, how many traces are needed so that every x ∈ {0,1}^n is recovered with probability at least 1 − δ. The restatement on the sheet fixes q ∈ (0,1) and asks for the growth of T(n) and whether it is polynomial.

**What the sheet has for fixed q** (version of 22 December, 03:08 PT):
- not polynomial: T ≥ n^{c log log n} (manuscript QLB, read twice by this project; not refereed);
- quasipolynomial: log T ≤ C_q (log n)^3 (log log n)^6 (manuscript UB1, read twice; not refereed), after Burudgunte–Valiant–Wang;
- refereed: Ω̃(n^{3/2}) ≤ T ≤ exp(Õ(n^{1/5})) (Chase).

The task text says that the lower bound is a power of n and that the gap between polynomial and quasipolynomial is open. That matches the refereed literature, but not the sheet, which counts QLB. This report does not change the state for fixed q.

**What is new.**
1. *The power of 1/p.* The upper bounds have the factor p^{−7/3} (BVW) and p^{−1} (UB1) in the exponent. No lower bound that grows with 1/p faster than a power was found in the literature. Theorem 2(b) gives log T ≥ ¼ log(1/p) exp(c √(log(1/p))) + log(1 − 2δ) for every n ≥ p^{−1/2}. By Theorem 3(i), a smaller power than p^{−1} in the exponent would be progress on the deck problem, where the gap exp(c √(log n)) ≤ κ(n) ≤ C √n is open. By Theorem 3(ii), if κ(m) ≥ c √m for all m, then log T ≥ c′/p for all n ≥ p^{−2}, so the factor p^{−1} of UB1 would be sharp.
2. *Retention that tends to 0 with n.* For p = n^{−a} QLB gives T ≥ n^{c log log n} (its hypothesis is q³ log n → ∞, so it allows q → 1). Theorem 2 gives the larger bounds n^{(a²/8) log₂ n}, from first principles, and n^{(a/4) exp(c √(a log n))}, from the refereed theorem of Dudík and Schulman. If log(1/p) is much smaller than (log log n)², the bound of QLB is larger.
3. *Fixed n.* The exact power of 1/p is κ(n), for the class of all words and for every class of words (Theorem 1). For example (deck thresholds from arXiv:2610.41110, not refereed): for the words z^{n/d} with |z| = d, d a divisor of n, the exponent is κ(d) for every n (Corollary 1.6 there); for words with at most s ones it is at most max(s,5) (Theorem 1.1 there; append ones to reach exactly max(s,5) ones, which preserves equality of decks by Lemma 2).

**What stays open.**
- The order of log T for fixed q. The decks give nothing there: for fixed p a trace has about pn letters, far more than κ(n).
- The threshold in q between polynomial and superpolynomial (UB1: polynomial for q ≤ n^{−ε}; QLB: superpolynomial if q³ log n → ∞).
- The order of log T for p = n^{−a}, 0 < a < 1. Below: Theorem 2. Above: C min(n^a, √n) (log n)^C (UB1, or Theorem 1 with Krasikov–Roditty).
- The order of κ(n). Every improvement of the lower bound of Dudík and Schulman improves Theorem 2 through Lemma 7.

## 6. Literature

**Searches of 22 December 2026, 03:15–04:00 PT.**
- arXiv interface, 10 queries (trace reconstruction with deck, retention, deletion probability, lower bound; k-deck; deck reconstruction; deletion channel with subsequences; all titles "trace reconstruction", 46 entries, newest 1 December 2026).
- DataCite (Zenodo, OSF, figshare, Knowledge Commons), 6 queries.
- The full-text index of worldresearchstate.com (12,382 texts, 93,134 pages), 13 queries; the index was tested on a known text.
- Seven web searches (trace reconstruction with small retention or decks; the deck problem) and Crossref for the bibliographic data.

**Read in part or in full.** Manvel–Meyerowitz–Schwenk–Smith–Stockmeyer 1991 (as quoted by Dudík–Schulman and in a thesis on words of 2008, for κ(n) ≥ log₂ n); Dudík–Schulman 2003 (definitions, Theorem 4, Sections 1–4); arXiv:2211.03292v1, Sections 1 and 3.2–3.3; arXiv:1904.05532v1, Section 2.1 and Theorem 4; arXiv:1904.09618, the part on decks; McGregor–Price–Vorotnikova 2014, introduction; arXiv:2610.41110v1, introduction and Section 4; slides of Z. Chase (July 2022) on decks and trace reconstruction; sheet N203 with the records of QLB and UB1. Theorem 4 of Dudík and Schulman is quoted, not checked line by line.

**Verdicts.**

| Item | Verdict |
|---|---|
| Traces with at most k letters carry only the k-deck | KNOWN. Motivation of the deck problem (Kalashnik 1973, quoted by Dudík–Schulman, p. 337). As a lower-bound method: Chen–De–Lee–Servedio–Sinha, SODA 2023, Claim 21 (mixtures of words with equal k-decks, k constant, approximate recovery from few traces) |
| Upper bounds through decks | KNOWN as a method: McGregor–Price–Vorotnikova 2014; Krishnamurthy–Mazumdar–McGregor–Pal 2019, Theorem 16 (arXiv numbering); Ban–Chen–Freilich–Servedio–Sinha 2019, Theorem 4, with O(k ξ^{−2} p^{−2k}) traces for precision ξ, so with the exponent 2k of 1/p instead of k |
| Theorem 1 and its corollaries (exact exponent κ(n)) | NEW AS FAR AS WE CAN TELL; short, from known ingredients. The upper half refines the known deck method: only traces of length at least κ are used, which gives the exponent κ |
| Theorem 2 | NEW AS FAR AS WE CAN TELL. Superpolynomial bounds for p → 0 were already covered by QLB, with a smaller bound for p = n^{−a} |
| Theorem 3 and Corollary 3 | NEW AS FAR AS WE CAN TELL |

## 7. What an auditor should attack first

1. The shift by one: κ − 1 in Lemma 3(a) against "length at least κ" in the lower bound of Theorem 1. The example 0110, 1001 has κ = 3 and total variation distance exactly P[Bin(4,p) ≥ 3].
2. Lemma 5(b): the average must not depend on j; this is why the exponent of 1/p is κ and not 2κ.
3. The first M long traces: independence and the conditional law (Section 3.3, "Error").
4. Lemma 4: the quotation of Theorem 4 of Dudík and Schulman, and the passage from S(k) to κ(m) for all m ≥ 2.
5. Lemma 7: the padding must add an independent block (data processing), not a longer deck pair; otherwise Bin(m,p) would have to be replaced by Bin(n,p), and the bound would be useless for np ≫ κ.
6. Theorem 3(i): p = κ/(e²n) lies in [1/n,1]; this uses κ ≥ 8 > e² and κ ≤ n.
7. The remark on p = n^{−a} in Section 5: QLB, Theorem 1.1, is stated along every sequence of pairs (n,q) with n → ∞, 0 < q < 1 and q³ log n → ∞, so it allows q → 1 (read in the text of the manuscript).

## 8. Proposed text for the sheet

```latex
\section{Our progress}
\subsection*{Small retention probability and the deck problem}
Write $T_p(n,\delta)=T(n,1-p,\delta)$, so $p$ is the retention probability. For words $u,x$ let $N(u,x)$ be the number of
index sets $S$ with $x_S=u$. The $k$-deck of $x$ is the function $u\mapsto N(u,x)$ on $\{0,1\}^k$. Let $\kappa(n)$ be the
least $k$ such that different words in $\{0,1\}^n$ have different $k$-decks. It is known that
$e^{c\sqrt{\log n}}\le\kappa(n)\le C\sqrt n$ \cite{DS03,KR97}.
\begin{theorem*}
Let $0<\delta<\frac12$.
\begin{enumerate}
\item Let $0<p\le1$, $\kappa=\kappa(n)$ and $\pi=\mathbb P[\mathrm{Bin}(n,p)\ge\kappa]$. Then
\[
\frac{1-2\delta}{\pi}\le T_p(n,\delta)\le1+\frac{16}{\pi}\binom n\kappa^{2}\Bigl(\kappa+1+\log\frac1\delta\Bigr).
\]
For fixed $n$ and $\delta$ this gives $\log T_p(n,\delta)/\log\frac1p\to\kappa(n)$ as $p\to0$.
\item If $0<p\le10^{-3}$ and $n\ge p^{-1/2}$, then $T_p(n,\delta)\ge(1-2\delta)\,p^{-\frac18\log_2(1/p)}$ and
$T_p(n,\delta)\ge(1-2\delta)\,p^{-\frac14\exp(c\sqrt{\log(1/p)})}$ with an absolute constant $c>0$. In particular,
$T_p(n,\delta)\ge(1-2\delta)\,n^{\frac{a^2}8\log_2 n}$ for $p=n^{-a}$, $0<a\le2$ and $n\ge10^{3/a}$.
\item Let $\alpha,\beta\ge0$. If $\log T_p(n,\frac13)\le Cp^{-\alpha}(\log2n)^{\beta}$ for all $n\ge2$ and $\frac1n\le p\le1$,
then $\kappa(n)\le C'n^{\alpha/(1+\alpha)}(\log2n)^{\beta/(1+\alpha)}$ for all $n\ge2$.
\end{enumerate}
\end{theorem*}
\noindent So a factor $p^{-\alpha}$ with $\alpha<1$ in place of the factor $(1-q)^{-1}$ in the bound of \cite{UB1} would
improve the bound $\kappa(n)=O(\sqrt n)$ of Krasikov and Roditty by a power of $n$. For fixed $q$ the theorem gives nothing new.

\smallskip
\noindent\emph{Idea of the proof.} A trace equals $u$ with probability $N(u,x)p^{|u|}(1-p)^{n-|u|}$. By the definition of
$\kappa$ there are two different words with the same $(\kappa-1)$-deck, hence with the same $j$-decks for all $j<\kappa$.
Their traces have the same law up to length $\kappa-1$, so the total variation distance of the two laws is at most $\pi$.
This gives the lower bound in (1). For the upper bound one uses only the traces of length at least $\kappa$. Given its
length, a trace is a uniformly random subsequence, so the normalized $\kappa$-deck of such a trace has the normalized
$\kappa$-deck of $x$ as its mean. For (2) one takes a pair of words of length about $p^{-1/2}$ and appends zeros; the
Thue--Morse words give $\kappa(m)\ge\log_2m$ \cite{MMSSS91}, and \cite{DS03} gives the second bound. For (3) one takes $p=\kappa(n)/(e^2n)$
in (1), where $\pi\le e^{-\kappa(n)}$.

\smallskip
\noindent\emph{Novelty.} That short traces carry only decks is classical. As a method for lower bounds it was used for
approximate recovery from few traces \cite{CDLSS}, and for upper bounds in \cite{MPV,BCFSS}. The exact exponent
$\kappa(n)$, the bounds in (2) and the relation (3) are new as far as we can tell. For $p\to0$, superpolynomial lower bounds
follow also from \cite{QLB}; for $p=n^{-a}$ they are smaller than those in (2).

\smallskip
\noindent\emph{What remains open here.} The order of $\log T(n)$ for fixed $q$, as above; the order of $\log T_p(n,\delta)$
for $p=n^{-a}$ with $0<a<1$; the order of $\kappa(n)$.

% bibliography
\bibitem{MMSSS91} B.~Manvel, A.~Meyerowitz, A.~Schwenk, K.~Smith, P.~Stockmeyer, \emph{Reconstruction of sequences}, Discrete Math.\ \textbf{94} (1991), no.~3, 209--219.
\bibitem{DS03} M.~Dud\'{\i}k, L.~J.~Schulman, \emph{Reconstruction from subsequences}, J.\ Combin.\ Theory Ser.~A \textbf{103} (2003), no.~2, 337--348.
\bibitem{KR97} I.~Krasikov, Y.~Roditty, \emph{On a reconstruction problem for sequences}, J.\ Combin.\ Theory Ser.~A \textbf{77} (1997), no.~2, 344--348.
\bibitem{CDLSS} X.~Chen, A.~De, C.~H.~Lee, R.~A.~Servedio, S.~Sinha, \emph{Approximate trace reconstruction from a single trace}, Proc.\ ACM-SIAM Symposium on Discrete Algorithms (SODA 2023), 605--637; arXiv:2211.03292.
\bibitem{MPV} A.~McGregor, E.~Price, S.~Vorotnikova, \emph{Trace reconstruction revisited}, Algorithms -- ESA 2014, Lecture Notes in Comput.\ Sci.\ 8737, 689--700.
\bibitem{BCFSS} F.~Ban, X.~Chen, A.~Freilich, R.~A.~Servedio, S.~Sinha, \emph{Beyond trace reconstruction: population recovery from the deletion channel}, Proc.\ 60th IEEE Symposium on Foundations of Computer Science (FOCS 2019), 745--768; arXiv:1904.05532.
```

## Errata after the audit (22 December 2026, 04:30 PT)

Hostile audit A and the blind reconstruction found no mathematical error. The following corrections concern credits and wording. They are on the sheet.

1. *Credit for Theorem 3(i).* One case was observed by Z. Chase (slides of a talk, 11 July 2022, p. 26; see also *Separating words and trace reconstruction*, STOC 2021, Section 2): the argument for the bound exp(O(n^{1/3})), used with p of the order n^{−1/2}, gives again the bound n^{1/2+o(1)} for κ(n). In the table of Section 6, "new as far as we can tell" holds for the general form of Theorem 3 only.
2. *Credit for the upper bound in Theorem 1.* The sampling estimate with C(n,k)² subsequences is in McGregor–Price–Vorotnikova 2014, Section 4 (Lemma 12). The use of the traces of length at least k only is in Krishnamurthy–Mazumdar–McGregor–Pal 2019, Theorem 16, for p ≥ k/n. New is only that for smaller p one waits for such traces, which gives the exponent κ of 1/p instead of 2κ.
3. *Theorem 3 is not an equivalence.* Both parts say that a large deck threshold forces many traces. A two-sided relation follows from Theorem 1 only for very small p: for p = n^{−a} with a fixed a > 1, log T_p(n,δ) is of the order κ(n) log n.
4. *Theorem 3(i).* C′ can be chosen such that it depends only on C (C′ = 2e²C).
5. *Status.* The question of the source is for a fixed deletion probability q. For fixed q nothing new is proved. The result is recorded on the sheet as a remark, not as partial progress; this replaces the word PARTIAL at the beginning of this report.
