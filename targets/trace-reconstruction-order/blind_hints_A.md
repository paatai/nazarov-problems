Curated by Paata Ivanisvili

# N203 — hints for a blind reconstruction of Theorem 1 (level 2: statements of the key steps, no proofs)

To be used only if the reconstruction from `blind_statements_A.md` alone (level 1) does not succeed.

1. **Positions.** Let r_1 < r_2 < ... be the retained positions (i.i.d. Bernoulli(p) trials on positions 0, 1, 2, ...;
   r_0 = -1). For trace positions 1 <= s_1 < ... < s_k, the law of (r_{s_1}, ..., r_{s_k}) does not depend on the word;
   its increments are independent, r_{s_i} - r_{s_{i-1}} has the negative binomial law nu_{s_i - s_{i-1}} (sum of
   s_i - s_{i-1} geometric variables). Every function of (Y_{s_1}, ..., Y_{s_k}) has expectation
   Sum_h Sum_a w_h(a) g(x_{a_1}, ..., x_{a_h}, ⊥, ...), with weights w_h independent of x; the event that exactly h
   coordinates exist contributes the factor P(Bin(n-1-a_h, p) <= s_{h+1} - s_h - 1).

2. **Words.** Take b = ceil(log_2(k+1)) scales. Start with the one-letter words 0 (type +) and 1 (type -). A word of scale
   j and type t is: P_j = K S_{j-1} copies of the plus-word of scale j-1, then L words of scale j-1 whose types are
   t sigma_c (plus-word where sigma_c = 0), then P_j copies again; here sigma in {-1,0,1}^L is nonzero and has vanishing
   moments Sum_c sigma_c c^i = 0 for i < s. Such sigma exists with L = O(s^2 log s) (pigeonhole over 0/1 sequences).
   x and y are the plus- and minus-words of scale b, padded with zeros; K is about n^{1/(2^b-1)}.

3. **Parity expansion and forced tree.** For a set T of letters, Prod_T x - Prod_T y is twice the sum of the terms odd in the
   root type, in the expansion of the type rule t_child = 1 - chi(c) + sigma(c) t along the tree of blocks containing T
   (as in a 2026 manuscript on quantitative lower bounds, Section 7). If |T| < 2^b, every odd term contains a vertex with
   p = 1 and exactly one active child; that child is signed and the term is sigma(offset of the child) times factors that do
   not depend on the offsets of the children of that vertex.

4. **Clusters.** Group consecutive trace positions into clusters when their differences are < m_0, with
   m_0 about p K S_{j-1}^2/k. Translating the cluster that contains the signed child by a multiple of S_{j-1} keeps the shape
   of the tree and all other factors (outside an event of probability exp(-k m_0/2) where the cluster is too long), and the
   conditional weight of the cluster position is nu_{m_1}(z - a_-) times nu_{m_2}(a_+ - z - Delta) (or times a binomial tail
   factor, or times 1).

5. **Smoothing.** For sigma with s vanishing moments and any h on {0, ..., L-1}:
   |Sum sigma_c h(c)| <= ||sigma||_1 C(L-2, s-1) Sum_l |Delta^s h(l)| (Newton's formula). For the negative binomial laws,
   ||Delta_S^i nu_m||_1 <= (C_p S sqrt(i/m))^i (write nu_m as a convolution of i unimodal pieces), and the same bound holds for
   the sup norm of the finite differences of the binomial tail factor. With the Leibniz rule this gives, per class of terms,
   the bound L (C L S_{j-1}/sqrt(s m_0))^s, and the choice s about (K/k)^{1/3}/(log n)^{2/3} makes it exp(-n^{c/k}).
