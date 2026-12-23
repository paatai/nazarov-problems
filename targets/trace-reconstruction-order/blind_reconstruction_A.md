Curated by Paata Ivanisvili

# N203: blind reconstruction A

Statements: `targets/trace-reconstruction-order/blind_statements_A.md`, md5 ba3a149f19596c614660fb56e1914933 (read at 06:11 PT, unchanged at 08:21 PT).
Hints: `blind_hints_A.md`, md5 d60cbe2ebd60ed9df4f2da9883557a7c. Times: Pacific time, 22 December 2026; first session 06:10 to 07:50, second session
08:08 to 08:36 (first complete version saved at 08:27; then all sections were read again and Section 3 was corrected).
**Levels.** Proposition 3, the case k = 1 of Theorem 1 and the deductions in Sections 4 and 5: level 1. Theorem 1 for k >= 2: level 2. The hints
were opened at 07:44 PT for Theorem 1 only. The proof in Section 3 follows the hints; all steps are proved here, and one sentence of hint 3 is
corrected (Section 3.3).
Apart from the statements and the hints no file of the target folder was opened. At 07:47 PT a check of my own files listed the names of the
files whose names start with "blind"; I saw that `blind_statements_A2.md` and a folder `code_blind_A2` exist and did not open them. Published papers
opened: Nazarov and Peres (arXiv:1612.03599) and De, O'Donnell and Servedio (arXiv:1612.03148). No search of the literature was made.
The proofs use no computation. As a check of single steps, `code_blind_A/check_steps.py` (output `check_steps.txt`, run at 08:33 PT) tests: (3.2) and
Lemma 3.1 for b = 2 and |T| <= 3 against the concatenated words (all T for a word of length 40, random triples for two longer words); the Claim
of 3.4 in exact integers on 65025 random lines with b <= 3 and k <= 5, of which 21319 have other active children of v in the cluster; and Lemma 3.2 for
some p, m <= 256, i <= 4. No assertion failed. The final inequality of Theorem 1 was not tested numerically.

## Verdicts

| Statement | Verdict | Level | Remark |
|---|---|---|---|
| Proposition 3 | **VALID** | 1 | Section 1 |
| Theorem 1, k = 1, both forms | **VALID**, even with exp(-c_q n^{1/3}) | 1 | Section 2 (Nazarov-Peres); Section 3 gives the stated form |
| Theorem 1, all 1 <= k <= c_0 log n/log log n | **VALID**, with the constant 7 and c_0 = 1/100 | 2 | Section 3. For every c < 1/6 the bound exp(-n^{c/k}) holds if c_0 < (1/6 - c)/2 |
| Theorem 1' | **VALID** (needs c_0 < 1/14; 1/100 is fine) | 1 | Section 4 |
| Corollary 2, (a), (b), (c) | **VALID** | 1 | Section 5 |

**On the hints.** Hints 1, 2, 4 and 5 are correct (hint 4 with m_0 = pKS_{j-1}^2/(8k), see 3.4). Hint 3 is false if "active child" means "child that
contains an element of T": Section 3.3 gives an odd term with |T| = 3 < 4 = 2^b in which no vertex has exactly one such child. It is correct, and
it is what the proof needs, if a child of a vertex counts as active when its factor depends on its offset (symbol Z or S below): then every odd
term has a vertex with exactly one S-child and no Z-child.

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
exp(-n^{1/7}) and at most exp(-c_q n^{1/3} (log n)^{-2/3}) for n >= n_0(q). QED (The construction of Section 3 with b = 1 gives exactly the
second form of the statement.)

## 3. Theorem 1 (level 2)

### 3.1 Reduction (hint 1)

Let f(Y) = g(Y_{s_1}, ..., Y_{s_{k'}}), k' <= k, 1 <= s_1 < ... < s_{k'} <= n, s_0 = 0. Let rho_1 < rho_2 < ... be the retained positions of an
infinite Bernoulli(p) sequence on {0, 1, 2, ...}, rho_0 = -1. Then Y_s = x_{rho_s} if rho_s <= n-1, and Y_s = ⊥ otherwise. The increments
rho_{s_i} - rho_{s_{i-1}} are independent with laws nu_{s_i - s_{i-1}}, where nu_m(d) = C(d-1, m-1) p^m q^{d-m} (d >= m) is the law of a sum of m
geometric variables on {1, 2, ...}. The existing coordinates are 1, ..., h for some h. Hence

    E f(Y(x)) = Sum_{h=0}^{k'} Sum_{-1 = a_0 < a_1 < ... < a_h <= n-1} w_h(a) g_h(x_{a_1}, ..., x_{a_h}),
    w_h(a) = Prod_{i<=h} nu_{s_i - s_{i-1}}(a_i - a_{i-1}) * tau_h(a_h),    tau_h(a) = Sum_{d >= n-a} nu_{s_{h+1}-s_h}(d)   (h < k'),   tau_{k'} = 1,

with g_h(u) = g(u, ⊥, ..., ⊥). Here tau_h(a) = P(Bin(n-1-a, p) <= s_{h+1} - s_h - 1), as in the hint. The weights do not depend on the word.
With g_h(u) = Sum_{T subset [h]} g^_h(T) Prod_{i in T} u_i, g^_h(T) = Sum_{U subset T} (-1)^{|T-U|} g_h(1_U), |g^_h(T)| <= 2^{|T|}, and since the
term T = empty is the same for x and y,

    |E f(Y(x)) - E f(Y(y))| <= Sum_{h=1}^{k'} Sum_{T != empty} 2^{|T|} |D_h(T)|,   D_h(T) = Sum_a w_h(a) (Prod_{i in T} x_{a_i} - Prod_{i in T} y_{a_i}).   (3.1)

### 3.2 The words (hint 2)

Let b = ceil(log_2(k+1)); then 2^{b-1} <= k < 2^b and 2^b - 1 <= 2k - 1. Let s, L, K be positive integers (chosen in 3.6).

*Vanishing moments.* There is sigma in {-1,0,1}^L, sigma != 0, with Sum_{c<L} sigma_c c^i = 0 for 0 <= i < s, as soon as 2^L > (2L)^{s(s+1)/2}: for
a in {0,1}^L the vector (Sum_c a_c c^i)_{i<s} has integer entries in [0, L^{i+1}], so it takes at most Prod_{i<s} (L^{i+1}+1) <= (2L)^{s(s+1)/2} values;
two different a, a' with the same vector give sigma = a - a'. The least such L is <= C_1 s^2 log(s+2) (C_1 absolute). ||sigma||_1 <= L.

*Words.* W_0^+ = 0, W_0^- = 1, S_0 = 1. For 1 <= j <= b: P_j = K S_{j-1}, S_j = (2P_j + L) S_{j-1}, and W_j^t (t = +1 or -1) is the concatenation of
2P_j + L words of scale j-1; the word at offset e has the type t_e = (1 - chi(e)) + sigma(e) t, where sigma(e) = sigma_{e-P_j} for
P_j <= e < P_j + L ("middle offsets") and sigma(e) = 0 otherwise ("padding"), chi = sigma^2. So padding and middle offsets with sigma = 0 carry the
plus-word, and a middle offset with sigma != 0 carries the word of type sigma t. x = W_b^+ 0^{n-S_b}, y = W_b^- 0^{n-S_b}. If L <= K, then
S_j <= 3K S_{j-1}^2, so S_b <= (3K)^{2^b-1} <= n for K = floor(n^{1/(2^b-1)}/3). By induction W_j^+ != W_j^- (sigma != 0), so x != y.

*Blocks.* The words of scale j-1 inside W_b occupy intervals of length S_{j-1} that start at multiples of S_{j-1} ("blocks of scale j-1"; blocks of
scale 0 are single positions, the block of scale b is [0, S_b)). Every position a < S_b lies in one block of each scale, and these are nested. The letter
at a is (1 - t)/2, where t is the type of the block {a}, computed downwards with the rule above from t = +1 (word x) or t = -1 (word y).

### 3.3 Parity expansion and good blocks (hint 3, corrected)

Fix h, T and a configuration a. If a_i >= S_b for some i in T, both products in (3.1) vanish. Otherwise let the active blocks be the blocks that
contain some a_i, i in T. They form a rooted tree (root [0, S_b)); the children of an active block of scale j >= 1 are its active blocks of scale j-1;
the leaves are the |T| blocks {a_i}. For an active block B with offset e in its parent put sigma_B = sigma(e), chi_B = sigma_B^2. Let Pi_B(t) be the
product of the letters at the T-positions in B when B has type t, and write Pi_B(t) = e_B + o_B t (t = +1, -1). For a leaf e = 1/2, o = -1/2. For a block
with active children B_1, ..., B_r the child types are (1 - chi) + sigma t, which are +1 or -1, so for t = +1, -1

    Pi_B(t) = Prod_i ( e_{B_i} + o_{B_i} (1 - chi_{B_i}) + o_{B_i} sigma_{B_i} t ).

Expanding and using t^2 = 1, each child gets a label E (factor e), Z (factor o(1 - chi)) or S (factor o sigma t), and e_B (o_B) is the sum over the
choices with an even (odd) number of S. Iterating,

    Prod_T x - Prod_T y = Pi_root(1) - Pi_root(-1) = 2 o_root = 2 Sum_lambda val(lambda),                                   (3.2)

over the labelings lambda of the non-root active blocks with E, Z, S such that the root has an odd number of S-children, every non-leaf block with
label E an even number, and every non-leaf block with label Z or S an odd number. val(lambda) is the product over the non-root active blocks of
1, 1 - chi_B, sigma_B (non-leaf B with label E, Z, S) and 1/2, -(1 - chi_B)/2, -sigma_B/2 (leaf B). So |val| <= 1, and there are at most 3^{kb} labelings.

*Definition.* An active non-leaf block v is good for lambda if it has exactly one S-child and no Z-child.

**Lemma 3.1.** If |T| < 2^b, then every lambda in (3.2) has a good block.
*Proof.* Let O consist of the root and the active blocks labelled Z or S. Every non-leaf block of O has an odd number (at least one) of S-children, and
they lie in O. If no block were good, every non-leaf block of O would have at least two children in O (three S-children, or one S-child and a Z-child).
Blocks of scale j >= 1 have their children at scale j-1, so O would contain at least 2^b blocks of scale 0, that is, 2^b different elements of T. QED
(A good block has one S-child, an odd number, so it lies in O.) If v is good with S-child u, then val(lambda) = sigma_u Phi, where Phi does not depend
on the offsets of the children of v: the E-children contribute factors that depend only on their interior.

*The literal hint 3 is false.* Let b = 2 (k = 2 or 3) and T = {a_1, a_2, a_3}, with a_1, a_2 in a block u of scale 1 and a_3 in another block w of
scale 1; u at a middle offset with sigma_u != 0, a_1 at a middle offset of u with sigma != 0. Labels: u: S, w: E, a_1: S, a_2: E, a_3: E. The root has
one S-child, u (label S) one, w (label E) none, so lambda is admissible, and val = sigma_u (-sigma_{a_1}/2)(1/2)(1/2) = -sigma_u sigma_{a_1}/8 != 0.
The root and u have two children that contain elements of T, and w has one, but with label E and a child with label E. So no vertex has "p = 1 and
exactly one active child" if active means "contains an element of T", although |T| = 3 < 2^b. The root is good in the sense of the definition, and
this is what 3.4 needs: E-children may move together with u.

### 3.4 Clusters: what changes when the cluster moves (hint 4, part (i))

Fix h, T and a *type* omega: the partition of T into active blocks at each scale 1, ..., b-1 (these partitions are nested and determine the tree) together
with one labeling lambda of this tree that is admissible in (3.2). A configuration a (with all a_i < S_b, i in T) has type omega if its partitions are
those of omega. For such a configuration choose the good block v of largest scale; if there are several, the one that contains the
smallest index of T. This choice depends only on omega. Let j >= 1 be its scale, S = S_{j-1}, u its S-child, and

    m_0 = p K S^2 / (8k).

The clusters are the maximal runs of consecutive indices in {0, 1, ..., k'} (index 0 is the virtual coordinate s_0 = 0, rho_0 = -1) whose consecutive
values s_i differ by less than m_0. They depend only on the statistic, not on the configuration. Let C be the cluster of an index of T in u.

*(a) All coordinates in u lie in C.* If w_h(a) > 0, then a_{i+1} - a_i >= s_{i+1} - s_i (every geometric variable is >= 1). So positions of indices in
different clusters are at distance >= m_0 >= S, if K >= 8k/p, while two positions in u are at distance < S.

*(b) Exceptional event.* E_C = { rho_{s_{max C}} - rho_{s_{min C}} > K S^2/2 }, for the positions of the infinite retention process (so also for
coordinates that do not exist). The increment s_{max C} - s_{min C} is less than k' m_0 <= p K S^2/8. If E_C happens, fewer than p K S^2/8 of the
next N = floor(K S^2/2) positions after rho_{s_{min C}} are retained. For K >= 20 the mean mu = pN of this number is at least 0.475 p K S^2, so
p K S^2/8 <= (1 - delta) mu with delta = 0.73, and Chernoff's bound exp(-delta^2 mu/2) gives P(E_C) <= exp(-p K S^2/10) <= exp(-pK/10).
(With this m_0 we have k m_0/2 = p K S^2/16, so the bound exp(-k m_0/2) of the hint holds.)

*(c) Outside E_C* all positions of C are at distance <= K S^2/2 from u. If u is a middle child of v, its distance from both ends of v is
at least P_j S = K S^2, and v is contained in [0, S_b), which is contained in [0, n-1]. So C contains neither the index 0 nor an index of a
coordinate that does not exist, all positions of C lie in v, and they stay in v if u is moved to any other middle offset of v (a shift by at most
(L-1)S <= K S^2/2, if K >= 2L).

*(d) Exceptional configurations.* If u is not at a middle offset, or at a middle offset with sigma = 0, then val = 0, and we discard these
configurations. If u is at a middle offset and C is not contained in {1, ..., h}, then by (c) E_C happens in every realization with exactly h existing
coordinates at the positions a. If C is contained in {1, ..., h}, then a determines whether E_C happens. So every remaining configuration is
either exceptional (E_C happens surely) or not (E_C does not happen), and the sum of w_h(a) over the exceptional ones is at most P(E_C).

*Lines.* Let a have type omega and w_h(a) > 0, let u have the middle offset c_u (that is, offset P_j + c_u in v), and let a be not exceptional. For
0 <= c < L let a^(c) be the configuration in which (c - c_u)S is added to all a_i, i in C, and the other a_i are kept.

**Claim.** Every a^(c) has type omega, the same good block v, the S-child u^(c) at middle offset c, the same cluster C, and is not exceptional; and
val(a^(c), lambda) = sigma_c Phi with the same Phi for all c.
*Proof.* The positions of C move by a multiple of S, so every block of scale <= j-1 that contains one of them is moved to a block of the same
scale, with the same offsets of all blocks inside it; by (c) they stay in v. Positions outside C had distance >= m_0 from C (by (a)), so they have
distance >= m_0 - (L-1)S >= S afterwards, if K >= 16kL/p. So they are in other blocks of scale j-1, no two blocks merge, and the order of the
indices does not change. Hence the partitions of T are the same at all scales, that is, the type is omega, and v is the same. *Unchanged factors of
val:* all blocks outside v, v itself, the children of v without an index of C, and all blocks inside the moved children (their offsets in their
parents did not change). The moved children of v other than u are E-children, because v is good, and an E-factor does not depend on the offset. The factor
of u becomes sigma_c. The span in E_C does not change. QED

This is the point where a second active block in the same cluster is harmless: it must be an E-child of v. (With a Z-child or a second S-child in the
cluster the claim would fail. For example, with one Z-child at distance D the factor is sigma_c (1 - chi_{c+D}); for sigma = (1, -1), D = 1 its sum
over c is -1, although Sum_c sigma_c = 0.) Two lines { a^(c) : 0 <= c < L } are equal or disjoint. So the sum of w_h(a) val(a, lambda) over the
configurations a of type omega that are not exceptional is equal to

    Sum_{lines l} Phi_l Sum_{c=0}^{L-1} sigma_c W_l(c),     W_l(c) = w_h(a^(c)).                                          (3.3)

*Weights on a line.* Only two factors of w_h change with c:
f(c) = nu_{m_1}(a^(c)_{min C} - a_{min C - 1}), m_1 = s_{min C} - s_{min C - 1} (with a_0 = -1), and g(c) = nu_{m_2}(a_{max C + 1} - a^(c)_{max C}),
m_2 = s_{max C + 1} - s_{max C}, if max C < h; g(c) = tau_h(a^(c)_h), m_2 = s_{h+1} - s_h, if max C = h < k'; g = 1 if max C = k'. By the maximality of
the cluster and by (c), m_1, m_2 >= m_0. All other factors are constant on the line. (This is the form given in hint 4.)

### 3.5 Differences of the negative binomial laws and of the tail factor (hint 5, part (ii))

Let Delta F(z) = F(z + S) - F(z) with a step S >= 1.

**Lemma 3.2.** Let C_p = (pi (p^2 + 4q) / (8q))^{1/2}. For 1 <= i <= m: ||Delta^i nu_m||_1 <= (2 C_p S (2i/m)^{1/2})^i. For i <= t the function
tau(a) = Sum_{d >= n-a} nu_t(d) satisfies sup_a |Delta^i tau(a)| <= (2 C_p S (2i/t)^{1/2})^i.
*Proof.* (1) max nu_m <= C_p m^{-1/2}: the geometric law has |phi(theta)|^2 = 1/(1 + 2q(1 - cos theta)/p^2) <= 1/(1 + kappa theta^2) for
|theta| <= pi, kappa = 4q/(pi^2 p^2). With log(1+y) >= y/(1+Y) for 0 <= y <= Y = kappa pi^2 = 4q/p^2,
nu_m(d) <= (1/2pi) Int |phi|^m <= (1/2pi) Int exp(-m kappa theta^2/(2(1+Y))) dtheta <= C_p m^{-1/2}.
(2) nu_m is unimodal: nu_m(d+1)/nu_m(d) = q d/(d-m+1) decreases in d. For a unimodal probability mu on Z,
Sum_z |mu(z+S) - mu(z)| <= S Sum_z |mu(z+1) - mu(z)| = 2 S max mu.
(3) Write m = m_1 + ... + m_i with m_r >= floor(m/i) >= m/(2i). Then nu_m = nu_{m_1} * ... * nu_{m_i}, Delta commutes with convolution, so
Delta^i nu_m = (Delta nu_{m_1}) * ... * (Delta nu_{m_i}), and by Young's inequality ||Delta^i nu_m||_1 <= Prod_r 2 S C_p (2i/m)^{1/2}.
(4) tau(a+S) - tau(a) = Sum_{d = n-a-S}^{n-a-1} nu_t(d). So, up to a reflection, Delta^i tau is
(Delta nu_{t_1}) * ... * (Delta nu_{t_{i-1}}) * (nu_{t_i} * 1_{[0,S)}) with t_r >= t/(2i). Its sup norm is at most
Prod_{r<i} ||Delta nu_{t_r}||_1 * S max nu_{t_i} <= (2 C_p S (2i/t)^{1/2})^i. QED

**Lemma 3.3 (Newton).** If sigma has s vanishing moments and H is a function on {0, ..., L-1}, then
|Sum_c sigma_c H(c)| <= ||sigma||_1 C(L-2, s-1) Sum_{l=0}^{L-1-s} |Delta_1^s H(l)|.
*Proof.* H(c) = Sum_{i<s} C(c,i) Delta_1^i H(0) + Sum_{l=0}^{c-s} C(c-1-l, s-1) Delta_1^s H(l). The first sum is annihilated by sigma, and
C(c-1-l, s-1) <= C(L-2, s-1). QED

**Bound for one type.** Put beta = 2 C_p S (2s/m_0)^{1/2} = 8 C_p (k s/(pK))^{1/2}. Apply Lemma 3.3 to H(c) = f(c) g(c) and the Leibniz rule
Delta_1^s(fg)(l) = Sum_i C(s,i) Delta_1^i f(l) Delta_1^{s-i} g(l+i); a step 1 in c is a step S in the positions. The lines of type omega are determined
injectively by the positions outside C, the gaps inside C and the base point z_0 (the first position of C if u has offset 0). For fixed l and i, the sum over
z_0 of |Delta^i f(l)| is at most ||Delta^i nu_{m_1}||_1, the sum over a_{max C + 1} of |Delta^{s-i} g(l+i)| is at most ||Delta^{s-i} nu_{m_2}||_1 (for the tail
factor we use the sup norm, for g = 1 only i = s remains), and the sum over all other positions of the remaining factors is at most 1, since they are
products of probabilities. There are at most L values of l. With i <= s <= m_0 and C(L-2, s-1) <= (2eL/s)^s we get

    Sum_{lines of type omega} |Phi_l| |Sum_c sigma_c W_l(c)| <= L ||sigma||_1 C(L-2,s-1) Sum_i C(s,i) beta^i beta^{s-i}
                                                           <= L^2 (32 e C_p L (k/(p s K))^{1/2})^s.                                 (3.4)

The exceptional configurations of type omega contribute at most P(E_C) <= exp(-pK/10), by (d) and |val| <= 1.

### 3.6 The count and the constant (part (iii))

*Number of classes.* For given (h, T), |T| <= k: the partitions of T at the scales 1, ..., b-1 consist of runs of consecutive indices, and each one
refines the next one, so there are at most 2^{(|T|-1)(b-1)} of them; there are at most 3^{|T| b} labelings. So there are at most 6^{kb} types. There are at
most 2^{k+1} pairs (h, T), and |g^_h(T)| <= 2^{|T|} <= 2^k. With (3.1), (3.2) (factor 2), (3.3) and (3.4)

    |E f(Y(x)) - E f(Y(y))| <= 4^{k+1} 6^{kb} ( L^2 (32 e C_p L (k/(p s K))^{1/2})^s + exp(-pK/10) ).                          (3.5)

*Choice of the parameters.* K = floor(n^{1/(2^b-1)}/3); s is the largest integer with s^{3/2} log(s+2) <= gamma_p (K/k)^{1/2},
gamma_p = p^{1/2}/(32 e^2 C_p C_1); L is the least integer of 3.2, so L <= C_1 s^2 log(s+2). Then the base in (3.5) is at most
32 e C_p C_1 s^{3/2} log(s+2) (k/(pK))^{1/2} <= 1/e, and the first term in the bracket is at most L^2 e^{-s}. The proof has used the conditions
L <= K, K >= 2L, K >= 16kL/p, K >= 8k/p, K >= 20 and 1 <= s <= pK/(8k) <= m_0. They hold for n >= n_0(q), uniformly in k: since 2^b - 1 <= 2k - 1,
K >= n^{1/(2k-1)}/4 for large n, and for k <= c_0 log n/log log n with c_0 < 1/12

    K/k >= n^{1/(2k)}/(4k) >= (log n)^{1/(2c_0) - 1}/4 >= (log n)^5/4 -> infinity.

By the choice of s, s <= C_q (K/k)^{1/3}, and s^2 log(s+2) = (s^{3/2} log(s+2))^{4/3} (log(s+2))^{-1/3} <= C_q (K/k)^{2/3}, so L <= C_q (K/k)^{2/3} and
kL/K <= C_q (K/k)^{-1/3} -> 0. This gives the first three conditions; the others follow from K/k -> infinity and s <= C_q (K/k)^{1/3}.

*Estimates, uniformly for 1 <= k <= c_0 log n/log log n.* By the maximality of s, s >= gamma_p^{2/3} (K/k)^{1/3} (log n)^{-2/3} - 1. With
K >= n^{1/(2k-1)}/4 and k <= log n this gives s >= c'_p n^{1/(6k-3)} (log n)^{-1} - 1. The number of classes costs
log(4^{k+1} 6^{kb} L^2) <= C log n, because k b <= k log_2(4k) <= 2 c_0 log n for large n, and L <= n. Let 0 < c < 1/6 and c_0 < (1/6 - c)/2.
Then

    n^{1/(6k-3)} >= n^{1/(6k)} = n^{c/k} n^{(1/6-c)/k} >= n^{c/k} (log n)^{(1/6-c)/c_0},    since (log n)/k >= (log log n)/c_0.

So s >= c'_p n^{c/k} (log n)^{(1/6-c)/c_0 - 1} - 1, and the exponent of log n is larger than 1. Hence s - C log n >= n^{c/k} + 1 for n >= n_0(q, c).
Also pK/10 >= (p/40) n^{1/(2k-1)} >= n^{c/k} + C log n + 1. With (3.5)

    |E f(Y(x)) - E f(Y(y))| <= exp(-n^{c/k})      for all f of size at most k, n >= n_0(q, c), 1 <= k <= c_0 log n/log log n.

With c = 1/7 this is Theorem 1, for every c_0 < 1/84, for instance c_0 = 1/100. For k = 1 we have b = 1, K = floor(n/3), s of order
n^{1/3} (log n)^{-2/3}, and (3.5) gives exp(-c_q n^{1/3} (log n)^{-2/3}), the second form of the statement. QED

*Which constant the method gives.* Every c < 1/6 (with c_0 depending on c), but not c = 1/6 uniformly in k: for k = 2^{b-1} we have 2^b - 1 = 2k - 1, K is
of order n^{1/(2k-1)}, and s is of order n^{1/(6k-3)} up to powers of log n. For k = 2^b - 1 one gets the better exponent n^{1/(3k)}, up to
powers of log n.

**Answers to the three questions.** (i) Outside the event E_C, whose probability is at most exp(-p K S_{j-1}^2/10), all factors except sigma_{c_u}
and the two boundary weights f, g stay the same when the cluster of the S-child u moves by multiples of S_{j-1}. Other active blocks in the same
cluster do no harm, because they are E-children of v. This is where the corrected form of hint 3 is needed. (ii) Lemma 3.2; the tail factor satisfies the
same bound as nu_m. (iii) At most 4^{k+1} 6^{kb} classes, that is, exp(O(log n)) for k <= c_0 log n/log log n; the constant is 1/7 for c_0 < 1/84,
and any c < 1/6 for c_0 < (1/6 - c)/2.

## 4. Theorem 1' from Theorem 1

Let f be a finite sum of functions g_i that depend on sets A_i of at most k coordinates, with |f| <= 1. Take the uniform measure on {0,1,⊥}^n and
f = Sum_S f_S with f_S = Sum_{T subset S} (-1)^{|S|-|T|} E[f | Y_T] (Efron-Stein). The decomposition of g_i has only sets S contained in A_i, so
f_S = 0 for |S| > k. Since |E[f | Y_T]| <= 1, |f_S| <= 2^{|S|}, and f_S depends only on the coordinates in S. With the words of Theorem 1

    |E f(Y(x)) - E f(Y(y))| <= Sum_{|S| <= k} 2^{|S|} exp(-n^{1/(7k)}) <= (2n+2)^k exp(-n^{1/(7k)}) .

This is at most exp(-n^{1/(8k)}) if n^{1/(7k)} - n^{1/(8k)} >= k log(2n+2). The left side is at least n^{1/(7k)}/2 for large n. The worst case is
k = c_0 log n / log log n. Then n^{1/(7k)} = (log n)^{1/(7c_0)}, while k log(2n+2) is about c_0 (log n)^2 / log log n. So the inequality holds for
n >= n_0 if c_0 < 1/14, and it can fail for larger c_0. *Remark:* Theorem 1' says "with c_0 of Theorem 1". Since Theorem 1 with some c_0 implies
Theorem 1 with every smaller c_0, one should fix c_0 < 1/14; Section 3 gives c_0 = 1/100. QED

## 5. Corollary 2 from Theorems 1 and 1'

Let x != y be the words of Theorem 1 and Delta = max |E f(Y(x)) - E f(Y(y))| over all f of size at most k. If tau >= Delta/2, then the oracle that
answers every query f with (E f(Y(x)) + E f(Y(y)))/2 is admissible for x and for y. With this oracle a (possibly randomized, adaptive) algorithm has
the same distribution of outputs for both words, so it cannot output each of them with probability >= 2/3. Hence tau < Delta/2 < exp(-n^{1/(7k)}).
(a) This is the case k = 2; exp(-n^{1/14}) is smaller than every negative power of n. (b) Let the tolerance be exp(-(log n)^A). If
k <= c_0 log n / log log n, then (log n)^A > n^{1/(7k)}, that is, k > log n / (7A log log n). So k > min(...). (c) If k <= c_0 log n / log log n, take the
pair of Theorem 1'. Then exp(-(log n)^A) <= exp(-n^{1/(8k)}), that is, k >= log n / (8A log log n). QED
