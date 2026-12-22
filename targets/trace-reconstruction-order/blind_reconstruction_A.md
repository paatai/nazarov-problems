Curated by Paata Ivanisvili

# N203: blind reconstruction A

Statements: `targets/trace-reconstruction-order/blind_statements_A.md`, md5 ba3a149f19596c614660fb56e1914933, read at 06:11 PT and checked again
at 07:46 PT (the corrected version, with Theorem 1' and Corollary 2(c)). Times: Pacific time, 22 December 2026, 06:10 to 07:50.
**Levels.** Level 1 for everything. For Theorem 1 with k >= 2 level 1 did not succeed; at 07:44 PT I opened `blind_hints_A.md` for Theorem 1
only (level 2). Apart from the statements and the hints no file of the target folder was opened. A final check of my own files at 07:47 PT listed
the names of the files that start with "blind"; I saw that `blind_statements_A2.md` and a folder `code_blind_A2` exist and did not open them.
Published papers opened: Nazarov and Peres (arXiv:1612.03599) and De, O'Donnell and Servedio (arXiv:1612.03148). No search of the literature
was made, and no computation was used.

## Verdicts

| Statement | Verdict | Level | Remark |
|---|---|---|---|
| Proposition 3 | **VALID** | 1 | complete proof, Section 1 |
| Theorem 1, k = 1 (both forms) | **VALID**, even with exp(-c_q n^{1/3}) | 1 | Section 2; uses Nazarov-Peres, Theorem 1.2 |
| Theorem 1, k >= 2 | **NOT RECONSTRUCTED** | 1 and 2 | parts of the hinted route checked, Section 3; nothing found that contradicts the statement |
| Theorem 1' | deduction from Theorem 1 **VALID** (take c_0 < 1/14) | 1 | Section 4; so its status is that of Theorem 1 |
| Corollary 2, (a), (b), (c) | deductions from Theorems 1 and 1' **VALID** | 1 | Section 5; (a) needs k = 2, (b) and (c) need all k |

No correction of a statement is necessary. A remark on c_0 is in Section 4.

## 1. Proposition 3

Let F(y) = Sum_a f(a) y^a and G(y) = Sum_a g(a) y^a (Laurent polynomials), F~(y) = F(1/y), G~(y) = G(1/y). For every D put
r_f(D) = Sum_a f(a) f(a+D) and m_f(D) = Sum_a a f(a) f(a+D). Then

    Sum_D r_f(D) y^D = Sum_{a,b} f(a) f(b) y^{b-a} = F(y) F~(y),
    Sum_D m_f(D) y^D = (Sum_a a f(a) y^{-a}) (Sum_b f(b) y^b) = -y F~'(y) F(y),

since -y (d/dy) y^{-a} = a y^{-a}. Suppose that (r_f, m_f) = (r_g, m_g) for all D. Then F F~ = G G~ and F F~' = G G~' in the ring of Laurent
polynomials, which has no zero divisors. If f = 0, then Sum g = r_g(0) = r_f(0) = 0, so g = 0. If f is not 0, then F F~ = G G~ is not 0, and in the
field of rational functions F~'/F~ = G~'/G~. So (F~/G~)' = 0, F~ = c G~ with a constant c != 0, that is, f = c g. At a point a with g(a) = 1 we get
c = f(a) in {0,1}, so c = 1 and f = g. Hence for f != g some D separates the pairs. QED

Both moments are needed: a sequence and its translate have the same r, and for f = indicator of {0}, g = 0 all numbers m vanish.

## 2. Theorem 1 for k = 1

Let f(Y) = h(Y_s). We have P(Y_s = ⊥) = P(M < s) = P(Bin(n,p) < s), which does not depend on the word, and P(Y_s = 0) = P(M >= s) - P(Y_s = 1). So

    E f(Y(x)) - E f(Y(y)) = (h(1) - h(0)) (P(Y_s(x) = 1) - P(Y_s(y) = 1)),    |h(1) - h(0)| <= 2,

and P(Y_s(x) = 1) is the mean of the s-th letter of the trace padded by zeros. Nazarov and Peres, Theorem 1.2 (read in the source, with their
padding "with zeroes to the right"): for a fixed deletion probability q < 1 and each n there are two different words x, y in {0,1}^n such that for
all j the total variation distance between the laws of T independent copies of the j-th letters is at most T exp(-c n^{1/3}), c = c(q) > 0. For
T = 1 this distance is |P(Y_{j+1}(x) = 1) - P(Y_{j+1}(y) = 1)|. So all differences are at most 2 exp(-c n^{1/3}), which is at most
exp(-n^{1/7}) and at most exp(-c_q n^{1/3} (log n)^{-2/3}) for n >= n_0(q). QED (The hinted construction gives the weaker form of the statement.)

## 3. Theorem 1 for k >= 2: not reconstructed

**Level 1.** I expressed the k-point statistics by the polynomials Q_b(z) = Sum_{i_1<...<i_k} Prod_j [x_{i_j} = b_j] z_1^{i_1} Prod_{j>=2} z_j^{i_j - i_{j-1} - 1}
on the torus |z_j - q| = p (they are products of transfer matrices, one per letter), and tried words that are built from two similar blocks on many
scales. An unproved estimate: if every scale can absorb only one step from k - 1 to k points, one needs about k scales, and the length is at
least squared at every scale. This would give exp(-n^{c 2^{-k}}) and not exp(-n^{c/k}). I did not find a way around this at level 1.

**Level 2 (hints).** The hints use only b = ceil(log_2(k+1)) scales. The length is again about squared at every scale, so K is about n^{1/(2^b-1)}, and
2^b - 1 <= 2k. This removes the obstacle above and explains the order n^{c/k}; with a loss of the form exp(-K^{1/3}/polylog) it is consistent with
1/(7k), and for k = 1 (b = 1, K about n) with the separate bound in Theorem 1. I checked the following parts.

1. *Hint 1.* For independent retention at positions 0, 1, 2, ... let r_1 < r_2 < ... be the retained positions, r_0 = -1. The increments of
   (r_{s_1}, ..., r_{s_k}) are independent sums of geometric variables, and the law does not depend on the word. Y_{s_i} is the letter at r_{s_i} if
   r_{s_i} <= n - 1 and ⊥ otherwise. The event that exactly h coordinates exist and have the sources a_1 < ... < a_h has the additional factor
   P(Bin(n-1-a_h, p) <= s_{h+1} - s_h - 1) if h < k. Correct.
2. *Vanishing moments (hint 2).* The vectors (Sum_c a_c c^i)_{i<s}, a in {0,1}^L, take at most (2L)^{s(s+1)/2} values. For L = C s^2 log(s+2) this is
   smaller than 2^L, so two different 0/1 sequences have equal moments of order < s, and their difference is the required sigma. Correct.
3. *Forced tree (hint 3).* Let the letters be (1 - t_i)/2 with types t_i = +-1, and let a child have the type +1 (if sigma_c = 0) or sigma_c t (if
   sigma_c != 0), where t is the type of its parent. For a fixed set T of positions the product of the letters is E + O t in the root type t (since t^2 = 1),
   and Prod_T x - Prod_T y = 2O. Expand O along the tree of the blocks that meet T: a vertex is called odd if its odd part is taken. At an odd vertex the
   number of children whose odd part is taken is odd, and all these children are signed. If all odd vertices (except leaves) had at least two such
   children, there would be at least 2^b odd leaves, and these are different elements of T. So if |T| < 2^b, every nonzero term has an odd vertex with
   exactly one odd child, and the term contains sigma at the offset of this child exactly once. Correct. (Here |T| <= k < 2^b.)
4. *Newton's formula (hint 5).* For integers c >= 0: h(c) = Sum_{i<s} C(c,i) Delta^i h(0) + Sum_{l<=c-s} C(c-1-l, s-1) Delta^s h(l). If sigma has s vanishing
   moments, the first sum contributes 0 to Sum_c sigma_c h(c), so |Sum_c sigma_c h(c)| <= ||sigma||_1 C(L-2, s-1) Sum_l |Delta^s h(l)|. Correct.

**Missing.** (i) Hint 4: the grouping of the sources into clusters, and the proof that moving one cluster by multiples of S_{j-1} leaves all other
factors unchanged outside an event of small probability, also if other active blocks lie in the same cluster. (ii) The bounds for the i-th
differences of the negative binomial laws and of the binomial tail factor. (iii) The final count of the exceptional events and of the classes of
terms, uniformly for k <= c_0 log n / log log n, which should give the constant 7. I did not see an error in these steps, but I have no proof of them.

## 4. Theorem 1' from Theorem 1

Let f be a finite sum of functions g_i that depend on sets A_i of at most k coordinates, with |f| <= 1. Take the uniform measure on {0,1,⊥}^n and
f = Sum_S f_S with f_S = Sum_{T subset S} (-1)^{|S|-|T|} E[f | Y_T] (Efron-Stein). The decomposition of g_i has only sets S contained in A_i, so
f_S = 0 for |S| > k. Since |E[f | Y_T]| <= 1, |f_S| <= 2^{|S|}, and f_S depends only on the coordinates in S. With the words of Theorem 1

    |E f(Y(x)) - E f(Y(y))| <= Sum_{|S| <= k} 2^{|S|} exp(-n^{1/(7k)}) <= (2n+2)^k exp(-n^{1/(7k)}) .

This is at most exp(-n^{1/(8k)}) if n^{1/(7k)} - n^{1/(8k)} >= k log(2n+2). The left side is at least n^{1/(7k)}/2 for large n. The worst case is
k = c_0 log n / log log n. Then n^{1/(7k)} = (log n)^{1/(7c_0)}, while k log(2n+2) is about c_0 (log n)^2 / log log n. So the inequality holds for
n >= n_0 if c_0 < 1/14, and it can fail for larger c_0. *Remark:* Theorem 1' says "with c_0 of Theorem 1". Since Theorem 1 with some c_0 implies
Theorem 1 with every smaller c_0, one should fix c_0 < 1/14 (this also makes n^{1/(7k)} grow faster than (log n)^2). QED

## 5. Corollary 2 from Theorems 1 and 1'

Let x != y be the words of Theorem 1 and Delta = max |E f(Y(x)) - E f(Y(y))| over all f of size at most k. If tau >= Delta/2, then the oracle that
answers every query f with (E f(Y(x)) + E f(Y(y)))/2 is admissible for x and for y. With this oracle a (possibly randomized, adaptive) algorithm has
the same distribution of outputs for both words, so it cannot output each of them with probability >= 2/3. Hence tau < Delta/2 < exp(-n^{1/(7k)}).
(a) This is the case k = 2; exp(-n^{1/14}) is smaller than every negative power of n. (b) Let the tolerance be exp(-(log n)^A). If
k <= c_0 log n / log log n, then (log n)^A > n^{1/(7k)}, that is, k > log n / (7A log log n). So k > min(...). (c) If k <= c_0 log n / log log n, take the
pair of Theorem 1'. Then exp(-(log n)^A) <= exp(-n^{1/(8k)}), that is, k >= log n / (8A log log n). QED
