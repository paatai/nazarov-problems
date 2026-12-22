Curated by Paata Ivanisvili

# N203, worst-case trace reconstruction: sketch (constructor A)

First version 22 December 2026, 03:45 PT. Status: ideas and a chosen main target; proofs are being written in `constructor_A.md`.

## 1. What the source asks, and what is open after the preprints of 2026

The source (Nazarov–Peres 2017) asks how many traces are needed so that every x in {0,1}^n is recovered with probability at least 1 − δ. Fix the deletion probability q in (0,1), put p = 1 − q, and let T(n,q,δ) be the least number of traces. The sheet (version of 22 December, 03:08 PT) records:

- Refereed: Ω̃(n^{3/2}) ≤ T ≤ exp(Õ(n^{1/5})) (Chase 2021, both).
- Lower bound, manuscript QLB (DOI 10.83295/x4x9-capg), read twice by this project without a gap: T ≥ n^{c log log n} for every c < 1/(4 log 2). So the question "polynomial or not?" is answered: **not polynomial**. (The task text speaks of "a lower bound a power of n"; the sheet records the stronger bound. If QLB fell, the best refereed lower bound would again be n^{3/2−o(1)}, and "polynomial or quasipolynomial" would be open again.)
- Upper bound, manuscript UB1 (DOI 10.83295/argy-99np), read twice: log T ≤ C p^{-1} (log n)^3 (1 + log log 2n)^6 for all 0 < p ≤ 1, and T polynomial if q ≤ n^{−ε}.

What remains open for fixed q: the order of log T between c log n log log n and C (log n)^3 (log log n)^6. In terms of the channel: the threshold in q between polynomial and superpolynomial (between n^{−ε} and (log n)^{−1/3}), and **the dependence on p as p → 0** (the upper bound grows like exp(p^{-1}…), and no lower bound grows with 1/p faster than a power).

## 2. Ideas and where they stop

1. **Larger lower bound for fixed q** (expected direction). In QLB one step from length N^{2^{−b}} to N multiplies about 2^b old scores, which exactly restores the old exponent at the new length; only the hidden displacement gains a factor N^{−1/4} per scale. So the exponent grows by a bounded amount per step and the total is of order log log n. A better order needs a step that multiplies the exponent. No mechanism found. Stopped.
2. **Exact exponent for pairs at Hamming distance 2.** Chase's pair needs n^{3/2−o(1)}; mean-based tests need O(n^2) (Grigorescu–Sudan–Zhu). A matching test must work in every background word, and the correlations of the bits of a trace in a general background are not controlled. Stopped.
3. **Opposite direction: natural classes with polynomially many traces.** Bounded Hamming distance (Krishnamurthy–Mazumdar–McGregor–Pal; Grigorescu–Sudan–Zhu) and bounded edit distance (Sima–Bruck) are known. A periodic word with a bounded number of insertions is at bounded edit distance from any other such word, so this case is also known. The class of words without 00 does not help: the QLB words are in {01,1}*.
4. **Approximate version.** A direct-sum argument (Assouad) turns a hard pair of length n^γ into a lower bound for recovery up to n^{1−γ} Hamming errors. It inherits everything from the hard pair. Only a remark.
5. **Small deletion probability, q → 0.** UB1 gives polynomial for q ≤ n^{−ε}, QLB superpolynomial for q ≫ (log n)^{−1/3}. The hiding mechanism of QLB needs q^3 log n → ∞. No new tool found. Stopped.
6. **Small retention, p → 0.** A trace of length j is a uniformly random j-letter subsequence of x, so its law is the normalized j-deck (the multiset of all j-letter subsequences). Two different words with the same (κ−1)-deck are therefore indistinguishable by traces shorter than κ. This gives a lower bound that grows with 1/p, and for p → 0 it should be sharp. **Chosen as main target.**

## 3. Main target (small retention and the deck problem)

Let κ(n) be the least k such that any two different words in {0,1}^n have different k-decks. Known: exp(c√(log n)) ≤ κ(n) ≤ C√n (Dudík–Schulman 2003; Krasikov–Roditty 1997).

- **A (exact exponent).** For fixed n and δ in (0,1/2), T(n,1−p,δ) is of order p^{−κ(n)} as p → 0; so log T / log(1/p) → κ(n). A uniform version for p ≤ κ(n)/n.
- **B (lower bound for all p).** log T(n,1−p,δ) ≥ exp(c√(log(1/p))) − C_δ for all n ≥ 1/p. So the dependence on 1/p is more than polynomial.
- **C (the power of 1/p in the upper bounds).** If log T(n,1−p,1/3) ≤ C p^{−α}(log 2n)^β for all n and p ≥ 1/n, then κ(n) ≤ C′ n^{α/(1+α)}(log 2n)^{β/(1+α)}. So replacing the factor p^{−1} of UB1 by p^{−α} with α < 1 would improve the bound κ(n) = O(√n) by a power of n, a question open since 1997.

Tools: exact formula for the trace law, union bound P(Bin(n,p) ≥ k) ≤ C(n,k)p^k, data processing for padding, Hoeffding, and the two deck theorems.

## 4. Next steps

Novelty search (arXiv 2024–2026, DataCite/Zenodo, survey texts); proofs in `constructor_A.md`; statements in `blind_statements_A.md`; then `MAIN_READY.txt`.

## 5. Outcome (04:02 PT)

The main target is done: Theorems 1–3 and Corollaries 1–3 in `constructor_A.md`, statements in `blind_statements_A.md`. Two changes against the plan of Section 3:
- B became stronger: with a deck-equivalent pair of length about p^{−1/2} the bound is (1 − 2δ) p^{−κ(m)/4}, m = min(n, ⌈p^{−1/2}⌉), for every n. The Thue–Morse words alone already give more than every power of 1/p.
- The novelty search found a precedent for the mechanism: Chen, De, Lee, Servedio and Sinha (SODA 2023, Claim 21) use mixtures with equal k-decks, k constant, for approximate recovery from few traces. They are credited; the statements for exact recovery were not found.
