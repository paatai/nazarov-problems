Curated by Paata Ivanisvili

# N203: blind reconstruction A, level 1

- Statements: `blind_statements_A.md`, md5 `14f22b4b78350da01b03d0fedeb1afc8`. No other file of the folder, no sheet and no history was read.
- First version: 22 December 2026, 04:10 PT (proofs complete, before any search of the literature).
- Logarithms are natural unless a base is written.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1, both bounds with the printed constants | VALID |
| Corollary 1 | VALID |
| Corollary 2 | VALID |
| Theorem 2, main inequality | VALID |
| Theorem 2(a), and the form for p = n^{−a} | VALID |
| Theorem 2(b), and the form for p = n^{−a} | VALID, given the theorem of Dudík and Schulman |
| Theorem 3(i) | VALID; C′ depends on C only |
| Theorem 3(ii) | VALID |

All proofs are complete and self-contained, except for the cited theorem in 2(b), which I compared with the source (Section 8). No statement needs a correction.

## 2. Lemmas

For a word x of length n the law of a trace is P[Y = w] = N(w,x) p^{|w|}(1−p)^{n−|w|}. The constant word 0…0 of length h is written 0^h.

**Lemma 1 (smaller decks).** Let |x| = n, 0 ≤ j ≤ k ≤ n and |v| = j. Then Σ_{|u|=k} N(v,u) N(u,x) = C(n−j, k−j) N(v,x). So two words of length n with equal k-decks have equal j-decks for all j ≤ k.

*Proof.* Both sides count the pairs R ⊆ S ⊆ {1,…,n} with |R| = j, |S| = k and x_R = v: on the left S is chosen first, with u = x_S, on the right R. The binomial coefficient is not 0. ∎

*Consequence.* Let κ = κ(𝒞). Then there are x ≠ y in 𝒞 with equal j-decks for all 0 ≤ j ≤ κ−1. For κ ≥ 2 this is the minimality of κ with Lemma 1. For κ = 1 any two different words of 𝒞 will do, because all 0-decks are equal.

**Lemma 2 (binomial tail).** For 1 ≤ k ≤ n: C(n,k) p^k (1−p)^{n−k} ≤ P[Bin(n,p) ≥ k] ≤ C(n,k) p^k ≤ (enp/k)^k.

*Proof.* The first bound is P[Bin(n,p) = k]. The second one is the union bound over the k-subsets all of whose elements are retained. Finally C(n,k) ≤ n^k/k! and k! ≥ (k/e)^k. ∎

**Lemma 3 (two words, with padding).** Let x ≠ y be words of length m with equal j-decks for all j ≤ k−1, where 1 ≤ k ≤ m. Let h ≥ 0, and let 𝒞′ ⊆ {0,1}^{m+h} contain x0^h and y0^h. Then T_p(𝒞′,δ) ≥ (1−2δ)/P[Bin(m,p) ≥ k].

*Proof.* Let π′ = P[Bin(m,p) ≥ k]. The total variation distance of the laws of a trace of x and a trace of y is

½ Σ_w |N(w,x) − N(w,y)| p^{|w|}(1−p)^{m−|w|}.

The words w with |w| ≤ k−1 contribute 0. The others contribute at most ½ Σ_{|w|≥k}(N(w,x) + N(w,y)) p^{|w|}(1−p)^{m−|w|} = π′. A trace of x0^h has the form Y0^B, where Y is a trace of x and B is an independent Bin(h,p) variable; the same holds for y, with the same law of B. The map (w,b) ↦ w0^b does not increase the total variation distance. So the laws P and Q of the traces of x0^h and y0^h have distance at most π′. By the telescoping sum for products, the laws P^T and Q^T of T independent traces have distance at most Tπ′.

Let X̂ have the property in the definition of T_p(𝒞′,δ), and let A be the event X̂ = x0^h. Then P^T(A) ≥ 1−δ and Q^T(A) ≤ 1 − Q^T(X̂ = y0^h) ≤ δ. So 1 − 2δ ≤ Tπ′. ∎

**Lemma 4 (deviation).** Let Z_1,…,Z_T be independent with values in [0,1], let M = E ΣZ_i, V ≥ M, V > 0 and 0 < s ≤ 2V. Then P[|ΣZ_i − M| ≥ s] ≤ 2 exp(−s²/(4V)).

*Proof.* Let μ_i = E Z_i. By convexity e^{θz} ≤ 1 + z(e^θ − 1) for z ∈ [0,1] and real θ. So E e^{θZ_i} ≤ exp(μ_i(e^θ − 1)), and

E exp(θ(ΣZ_i − M)) ≤ exp(M(e^θ − 1 − θ)) ≤ exp(V(e^θ − 1 − θ)),

because e^θ − 1 − θ ≥ 0. For |θ| ≤ 1 the power series gives e^θ − 1 − θ ≤ (e−2)θ² ≤ θ². With θ = ±s/(2V) each of the two tails is at most exp(Vθ² − |θ|s) = exp(−s²/(4V)). ∎

**Lemma 5 (lower bounds for κ(m)).**
(i) If x ≠ y have the same length l ≤ m and equal j-decks for all j ≤ k, then κ(m) ≥ k+1. In particular S(k) ≤ m implies κ(m) ≥ k+1.
(ii) κ(m) > log₂ m for all m ≥ 1.

*Proof.* (i) We have N(w,x0) = N(w,x) + ε N(w⁻,x), where ε = 1 if w ends with 0 and ε = 0 otherwise, and w⁻ is w without its last letter. So x0 and y0 again have equal j-decks for all j ≤ k. Iterate: x0^{m−l} and y0^{m−l} are different words of length m with equal j-decks for all j ≤ k. So κ(m) > k.

(ii) Let t_0 = 0, s_0 = 1, t_{k+1} = t_k s_k and s_{k+1} = s_k t_k. These are words of length 2^k with t_k ≠ s_k. *Claim:* N(w,t_k) = N(w,s_k) for |w| ≤ k. This is clear for k = 0. Let it hold for k and let 1 ≤ |w| ≤ k+1. We have N(w,ab) = Σ N(w′,a) N(w″,b), where the sum is over all factorizations w = w′w″. If w′ and w″ are not empty, then both have length at most k, and the terms for (a,b) = (t_k,s_k) and for (s_k,t_k) are equal. The two other terms add up to N(w,t_k) + N(w,s_k) in both cases. This proves the claim. For m ≥ 1 take k = ⌊log₂ m⌋ in (i): κ(m) ≥ k+1 > log₂ m. ∎

## 3. Theorem 1

*Lower bound.* Lemma 3 with m = n, h = 0, 𝒞′ = 𝒞, k = κ and the pair x, y after Lemma 1. ∎

*Upper bound.* Let C = C(n,κ). For u ∈ {0,1}^κ and x ∈ 𝒞 let f_u(x) = N(u,x)/C ∈ [0,1]. For a word Y let Z_u(Y) = N(u,Y)/C(|Y|,κ) if |Y| ≥ κ, and Z_u(Y) = 0 otherwise. Then 0 ≤ Z_u ≤ 1.

*Unbiased estimator.* If Y = x_S is a trace of x, then E Z_u(Y) = π f_u(x). Indeed, let |S| = l ≥ κ be given, and let R be a uniformly random κ-subset of S. Then S is uniform among the l-subsets, so by symmetry R is uniform among the κ-subsets of {1,…,n}. Given S, the probability of x_R = u is Z_u(Y). So the conditional mean of Z_u(Y) is P[x_R = u] = f_u(x) for every l ≥ κ.

*The function X̂.* Let T = ⌈16C²(κ+1+log(1/δ))/π⌉ and s = Tπ/(2C). For words Y_1,…,Y_T let X̂ be the element x of 𝒞 with

|Σ_i Z_u(Y_i) − Tπ f_u(x)| < s for all u ∈ {0,1}^κ,

if there is one, and a fixed element of 𝒞 otherwise. There is at most one such x: for two of them, x and x′, we would have Tπ|f_u(x) − f_u(x′)| < 2s = Tπ/C, that is |N(u,x) − N(u,x′)| < 1 for all u. So their κ-decks would be equal, and x = x′.

*Probability of an error.* Let the Y_i be independent traces of x ∈ 𝒞. By Lemma 4 with V = Tπ ≥ Tπ f_u(x) and s = V/(2C) ≤ 2V, the inequality for a given u fails with probability at most 2exp(−Tπ/(16C²)) ≤ 2e^{−(κ+1)}δ. There are 2^κ words u. So P[X̂ ≠ x] ≤ (2/e)^{κ+1} δ < δ. Hence T_p(𝒞,δ) ≤ T ≤ 1 + 16C²(κ+1+log(1/δ))/π. ∎

The case p = 1 is included (π = 1). The function X̂ depends on p, n, δ and 𝒞; the definition allows this.

## 4. Corollaries

**Corollary 1.** Let κ = κ(n) and 0 < p ≤ 1/2. By Lemma 2, 2^{−n}p^κ ≤ π ≤ 2^n p^κ. Theorem 1 with C(n,κ) ≤ 2^n and p^{−κ} ≥ 1 gives

(1−2δ) 2^{−n} p^{−κ} ≤ T_p(n,δ) ≤ (1 + 16·8^n (n+1+log(1/δ))) p^{−κ}.

Take logarithms, divide by log(1/p) and let p → 0. ∎

**Corollary 2.** Let n ≥ 2, κ = κ(n), λ = log(1/(1−2δ)) and L = log(1/δ). Then p = n^{−A} ≤ 1/n ≤ 1/2 and log(1/p) = A log n ≥ A log 2.

*Lower bound.* π ≤ C(n,κ)p^κ ≤ n^κ p^κ. So log T_p(n,δ) ≥ κ log(1/p) − κ log n − λ, and the quotient is at least 1 − 1/A − λ/(κA log n) ≥ 1 − (1 + λ/log 2)/A.

*Upper bound.* Since p ≤ 1/n and κ ≥ 1, (1−p)^{n−κ} ≥ (1−1/n)^{n−1} ≥ 1/e. So π ≥ C(n,κ)p^κ/e, and one factor C(n,κ) cancels:

T_p(n,δ) ≤ 1 + 16e C(n,κ)(κ+1+L)p^{−κ} ≤ n^κ p^{−κ}(1 + 16e(κ+1+L)) ≤ n^κ p^{−κ} κ b, b = 1 + 16e(2+L).

As log κ ≤ κ, the quotient is at most 1 + 1/A + (1 + log b)/(A log 2).

So C_δ = 1 + max{λ, 1 + log b}/log 2 has the required property. ∎

## 5. Theorem 2

*Main inequality.* Let κ = κ(m). We have m ≤ n and m < p^{−1/2} + 1. Lemma 3 with this m, k = κ, h = n−m and 𝒞′ = {0,1}^n gives T_p(n,δ) ≥ (1−2δ)/P[Bin(m,p) ≥ κ]. By Lemma 2,

P[Bin(m,p) ≥ κ] ≤ (emp/κ)^κ ≤ (e(p^{1/2}+p))^κ = (p^{1/4})^κ · (e p^{1/4}(1+p^{1/2}))^κ ≤ p^{κ/4},

because p ≤ 1/1000 implies p^{1/4} < 0.18 and 1+p^{1/2} < 1.04, and e·0.18·1.04 < 1. ∎

Now let n ≥ p^{−1/2} be an integer. Then m = ⌈p^{−1/2}⌉, so m ≥ p^{−1/2}, m ≥ 32 and log m ≥ ½ log(1/p).

*(a)* By Lemma 5(ii), κ(m) ≥ log₂ m ≥ ½ log₂(1/p). ∎

*(b)* By the theorem of Dudík and Schulman there is an absolute k_0 ≥ 2 with S(k) ≤ exp(2(log k)²) for all k ≥ k_0, because 3/(2 log 3) < 2. We show that κ(m) ≥ exp(c√(log(1/p))) for c = min{1/2, 1/(2 log k_0)}. Let g = exp(√(½ log m)).

- If g ≥ k_0, let k = ⌊g⌋ ≥ k_0. Then S(k) ≤ exp(2(log g)²) = m, and Lemma 5(i) gives κ(m) ≥ k+1 > g ≥ exp(½√(log(1/p))).
- If g < k_0, then ½ log m < (log k_0)², so log(1/p) ≤ 2 log m < 4(log k_0)² and exp(c√(log(1/p))) ≤ e. By Lemma 5(ii), κ(m) > log₂ 32 = 5 > e. ∎

*The case p = n^{−a}.* Let 0 < a ≤ 2 and n ≥ 1000^{1/a}. Then p ≤ 1/1000 and p^{−1/2} = n^{a/2} ≤ n. Moreover p^{−(1/8)log₂(1/p)} = n^{(a/8)·a log₂ n}, and p^{−(1/4)exp(c√(log(1/p)))} = n^{(a/4)exp(c√(a log n))}. ∎

## 6. Theorem 3

**(i)** Let n ≥ 2, κ = κ(n) and Q = n^{α/(1+α)}(log 2n)^{β/(1+α)}. Since log 2n ≥ log 4 > 1, Q ≥ 1. If κ ≤ 7, then κ ≤ 7Q.

Let κ ≥ 8 and p = κ/(e²n). Then 1/n < p ≤ e^{−2}, because e² < 8 and κ ≤ n. By Theorem 1 and Lemma 2 with enp/κ = 1/e, T_p(n,1/3) ≥ ⅓ e^κ. The hypothesis gives

κ − log 3 ≤ C p^{−α}(log 2n)^β = C (e²n/κ)^α (log 2n)^β.

Since κ ≥ 8, κ − log 3 ≥ ½κ. So κ^{1+α} ≤ 2C e^{2α} n^α (log 2n)^β, that is κ ≤ (2C)^{1/(1+α)} e^{2α/(1+α)} Q ≤ 2C e² Q. So C′ = 2e²C works, and it does not depend on α. ∎

**(ii)** Let y = (c/(e²p))^{1/(1−γ)} and m = ⌊y⌋. Since c/(e²p) ≥ 2, y ≥ 2, so m ≥ 1 and m ≥ y/2. Since c/e² ≤ 1, m ≤ y ≤ p^{−1/(1−γ)} ≤ n. Let κ = κ(m) ≥ c m^γ. Lemma 3 with this m, k = κ, h = n−m, 𝒞′ = {0,1}^n and Lemma 2 give

T_p(n,δ) ≥ (1−2δ)(κ/(emp))^κ, and emp/κ ≤ e m^{1−γ} p/c ≤ e y^{1−γ} p/c = 1/e.

So log T_p(n,δ) ≥ log(1−2δ) + κ, and

κ ≥ c m^γ ≥ c 2^{−γ} y^γ = c′ p^{−γ/(1−γ)}, c′ = c 2^{−γ} (c/e²)^{γ/(1−γ)}. ∎

## 7. Tests of the statements

- *Degenerate cases.* n = 1: κ(1) = 1 and π = p, and Theorem 1 says (1−2δ)/p ≤ T ≤ 1 + 16(2+log(1/δ))/p, which is true. κ(𝒞) = 1: the lower bound uses only that an empty trace carries no information. p = 1: π = 1 and one trace is enough.
- *Role of the padding.* In Theorems 2 and 3(ii) the lower bound of Theorem 1 for length n itself is not enough: if np is much larger than κ(n), then π is close to 1. The words must differ in a short piece of length m only. This is Lemma 3 with h > 0.
- *Sharp case.* For 𝒞 = {01, 10} one has κ = 2 and π = p², and the total variation distance of T traces is exactly 1 − (1−p²)^T. So the lower bound of Theorem 1 has the right order there.
- *Numbers.* κ(n) = 1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 4, 5, 5, 5, 5, 6 for n = 1,…,16 (exhaustive search). The identities in Lemma 1 and in the estimator were checked exactly for all words up to length 6. The bound of Lemma 3 was checked in exact fractions, with and without padding. The function X̂ was simulated for n = 3, 4, 5 at the number of traces given in Theorem 1. Script and output: `code_blind_A/check_blind_A.py`, `code_blind_A/check_blind_A_output.txt`. This is evidence only.

## 8. Literature (searched after the proofs were written)

**The imported theorem.** M. Dudík, L. J. Schulman, J. Combin. Theory Ser. A 103 (2003), 337–348. Definition 2: S(k) is the least n for which there are different x, y of length n with N(w,x) = N(w,y) for all w of length at most k; binary words suffice. Theorem 4: S(k) ≤ exp((3+o(1))/(2 log 3) · log² k). This is what the statements quote. The authors also give the explicit bound S(k) ≤ 1.2 Γ(z) 3^{(3/2)z² − z/2}, z = log₃ k, for k ≥ 5. It implies S(k) ≤ exp(2(log k)²) for all k ≥ 5 (computed for k < 2·10⁵; beyond that Stirling's formula gives log Γ(z) ≤ z²/e). So c = 0.3 is possible in Theorem 2(b).

**What was known.**
- *Upper bound of Theorem 1.* The method is known: estimate the deck from the traces. A. McGregor, E. Price, S. Vorotnikova (ESA 2014, Section 4) do this for p ≥ c√(log n/n). F. Ban, X. Chen, A. Freilich, R. Servedio, S. Sinha (FOCS 2019, arXiv:1904.05532, Theorem 4) do it for every p: O(k ξ^{−2} p^{−2k}) traces give the normalized k-deck with error ξ. With k = κ(n) and ξ of order 1/C(n,κ) this is the bound of Theorem 1 with p^{−2κ} in place of 1/π ≤ p^{−κ}/(C(n,κ)(1−p)^{n−κ}). Theorem 1 gains the factor 2 in the exponent, because it uses the variance of the estimator.
- *Link between the two problems.* Z. Chase (*Separating words and trace reconstruction*, STOC 2021, Section 2 "Connections", and a talk of July 2022) says that the two problems are closely connected, and that the proof for trace reconstruction with p ≈ n^{−1/2} also gives the bound κ(n) = n^{1/2+o(1)}. This is a remark on the proofs. Theorem 1 turns it into an implication between the results.
- *Bounds for κ(n).* exp(c√(log n)) ≤ κ(n) ≤ (2√(log 2) + o(1))√n (Dudík–Schulman; Foster–Krasikov 2000, after Krasikov–Roditty 1997). arXiv:2610.41110 (30 October 2026) still names exp(c√(log n)) and O(√n) as the best known bounds.
- *Lower bounds for T_p.* n^{3/2−o(1)} for fixed p (Chase, arXiv:1905.03031). An unrefereed preprint of October 2026 (DOI 10.83295/x4x9-capg) has n^{c log log n} for fixed p, also for p → 0. For p = n^{−a} Theorem 2 is much stronger.

**Not found:** the exponent κ(n) in Corollaries 1 and 2, the lower bound (1−2δ)/π, Theorem 2 and Theorem 3. So they are new as far as I can tell. The proofs are short, and the lower bound is an observation that experts may know.

Searches: arXiv (trace reconstruction with deck, retention or deletion probability; k-deck; trace reconstruction and lower bound; deletion channel and worst case), nine web searches. No result showed text from this repository.

## 9. Remarks (optional, not needed for the verdicts)

1. **When are the hypotheses of Theorem 3 possible?** In (ii), κ(m) = O(√m) forces γ ≤ 1/2; for γ > 1/2 the statement is true but empty. In (i), α = 0 is impossible for every β, by Theorem 2(b) with p = 1/n.
2. **Theorem 3(i) needs its hypothesis only for 1/n ≤ p ≤ n^{−1/2}.** The proof uses one value, p = κ(n)/(e²n), with κ(n) ≥ 8. By the theorem of Krasikov and Roditty, κ(n) ≤ (16/7)√n + 5, so p ≤ n^{−1/2}(16/7 + 5/√n)/e² < n^{−1/2}. In this range the hypothesis is true with α = β = 1: Theorem 1 with π ≥ C(n,κ)p^κ(1−p)^{n−κ}, p^{−κ} ≤ n^κ and (1−p)^{−n} ≤ e^{2np} ≤ e^{2√n} gives log T_p(n,1/3) = O(√n log 2n) = O(p^{−1} log 2n). So every α < 1 in this range alone would improve the exponent 1/2 in the k-deck problem.
3. **The two problems are equivalent at one value of p, up to a logarithm.** Let κ = κ(n) ≥ 8 and p = κ/(e²n). Then κ − log 3 ≤ log T_p(n,1/3) ≤ C κ log 2n with an absolute constant C. The lower bound is in the proof of Theorem 3(i); the upper bound is the computation in remark 2, with 2np = 2κ/e².
4. **Known bounds in the form of Theorem 3(i).** An unrefereed preprint (A. Burudgunte, P. Valiant, H. Wang, arXiv:2607.04073) has log T_p(n) ≤ p^{−7/3}(log₂ n)^{O(1)} for all p; a later unrefereed one replaces p^{−7/3} by p^{−1}. By Theorem 3(i) the power p^{−1} corresponds to κ(n) ≤ √n (log n)^{O(1)}. So a power better than p^{−1} would improve the bound for the k-deck problem as well.

FINAL VERSION, 22 December 2026, 04:16 PT.
