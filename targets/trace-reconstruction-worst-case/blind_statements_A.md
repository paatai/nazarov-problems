Curated by Paata Ivanisvili

# N203: statements for a blind reconstruction (constructor A)

Only definitions, hypotheses and conclusions. All logarithms are natural unless a base is written.

## Definitions

- *Words.* For a word x over {0,1}, |x| is its length. For S ⊆ {1,…,|x|}, x_S is the word formed by the letters of x at the places in S, in increasing order. For words u, x let N(u,x) be the number of sets S ⊆ {1,…,|x|} with |S| = |u| and x_S = u. So N(∅,x) = 1 for the empty word ∅.
- *Decks.* The k-deck of x is the function u ↦ N(u,x) on {0,1}^k.
- *Deck threshold.* Let n ≥ 1 and let 𝒞 ⊆ {0,1}^n have at least two elements. κ(𝒞) is the least k in {1,…,n} such that any two different elements of 𝒞 have different k-decks. (k = n has this property.) Put κ(n) = κ({0,1}^n).
- *Traces.* Let 0 < p ≤ 1 (the retention probability). A trace of x ∈ {0,1}^n is the random word x_S, where S contains each i ∈ {1,…,n} independently with probability p.
- *Number of traces.* Let 0 < δ < 1/2. T_p(𝒞,δ) is the least integer T ≥ 1 for which there is a function X̂ of T words such that, for every x ∈ 𝒞, if Y_1,…,Y_T are independent traces of x, then P[X̂(Y_1,…,Y_T) = x] ≥ 1 − δ. Put T_p(n,δ) = T_p({0,1}^n,δ). (In the notation of the sheet, with q = 1 − p: T_p(n,δ) = T(n,q,δ).)
- Bin(n,p) is a binomial random variable, and C(n,k) is the binomial coefficient.

## Theorem 1

Let n ≥ 1, let 𝒞 ⊆ {0,1}^n have at least two elements, κ = κ(𝒞), 0 < p ≤ 1, 0 < δ < 1/2, and π = P[Bin(n,p) ≥ κ]. Then

(1 − 2δ)/π ≤ T_p(𝒞,δ) ≤ 1 + 16 C(n,κ)² (κ + 1 + log(1/δ))/π.

## Corollary 1

Let n ≥ 1 and 0 < δ < 1/2. There are constants 0 < c < C, depending only on n and δ, such that c p^{−κ(n)} ≤ T_p(n,δ) ≤ C p^{−κ(n)} for all 0 < p ≤ 1/2. In particular, log T_p(n,δ)/log(1/p) → κ(n) as p → 0.

## Corollary 2

For every 0 < δ < 1/2 there is C_δ such that for all n ≥ 2 and all real A ≥ 1, with p = n^{−A},

| log T_p(n,δ)/(κ(n) log(1/p)) − 1 | ≤ C_δ/A.

## Theorem 2

Let 0 < δ < 1/2, 0 < p ≤ 1/1000, n ≥ 1 and m = min(n, ⌈p^{−1/2}⌉). Then T_p(n,δ) ≥ (1 − 2δ) p^{−κ(m)/4}. Moreover, if n is an integer with n ≥ p^{−1/2}, then:

(a) T_p(n,δ) ≥ (1 − 2δ) p^{−(1/8) log₂(1/p)}.

(b) There is an absolute constant c > 0 such that T_p(n,δ) ≥ (1 − 2δ) p^{−(1/4) exp(c √(log(1/p)))}.

In particular, for 0 < a ≤ 2, n ≥ 1000^{1/a} and p = n^{−a}: T_p(n,δ) ≥ (1 − 2δ) n^{(a²/8) log₂ n} and T_p(n,δ) ≥ (1 − 2δ) n^{(a/4) exp(c √(a log n))}.

For (b) the following theorem may be used. (Dudík–Schulman, *Reconstruction from subsequences*, J. Combin. Theory Ser. A 103 (2003), Theorem 4.) Let S(k) be the least n for which there are different words x, y of length n with N(w,x) = N(w,y) for all words w of length at most k. Then S(k) ≤ exp( ((3 + o(1))/(2 log 3)) (log k)² ) as k → ∞.

## Theorem 3

(i) Let α, β ≥ 0 and C ≥ 1. Suppose that T_p(n,1/3) ≤ exp( C p^{−α} (log 2n)^β ) for all integers n ≥ 2 and all p ∈ [1/n, 1]. Then there is C′, depending only on C and α, such that κ(n) ≤ C′ n^{α/(1+α)} (log 2n)^{β/(1+α)} for all n ≥ 2.

(ii) Let 0 < c ≤ 1 and 0 < γ < 1. Suppose that κ(m) ≥ c m^γ for all m ≥ 1. Then there is c′ > 0, depending only on c and γ, such that for all 0 < p ≤ c/(2e²), all integers n ≥ p^{−1/(1−γ)} and all 0 < δ < 1/2: log T_p(n,δ) ≥ c′ p^{−γ/(1−γ)} + log(1 − 2δ).
