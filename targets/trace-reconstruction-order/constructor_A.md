Curated by Paata Ivanisvili

# N203, order of log T(n) for fixed deletion probability: statistics of bounded size (constructor A)

Work on 22 December 2026, 04:40–05:15 PT (first attempt, ended by a technical error) and from 05:15 PT. Sketch and the
history of the ideas: `SKETCH.md`. Statements for a blind reconstruction: `blind_statements_A.md`.

**Status: PARTIAL (restricted class of algorithms) + OBSTRUCTION (one method for the unrestricted lower bound).**
For unrestricted estimators nothing new is proved: the order of log T(n) for fixed q stays between c (log n)(log log n)
(manuscript QLB) and C (log n)^3 (log log n)^6 (manuscript UB1). New are:

- **Theorem 1.** For fixed q and every k up to log n /(50 log log n) there are two different words of length n whose trace
  laws give values within exp(-n^{1/(7k)}) for every bounded function of at most k coordinates of the (padded) trace. The
  k coordinates may be anywhere in the trace; they need not be consecutive.
- **Theorem 1'.** The same words satisfy |E f(Y(x)) - E f(Y(y))| <= exp(-n^{1/(8k)}) for every [-1,1]-valued f of degree at
  most k, i.e. every bounded sum of functions of at most k coordinates each. This covers bounded polynomial test statistics
  of degree k in the letters of one trace, the kind used by Burudgunte–Valiant–Wang and by UB1 (UB1's final test is a
  bounded polynomial of degree (log n)^{3+o(1)}). So the least degree of a bounded test statistic that separates all pairs
  with quasipolynomial gap lies between about log n/log log n and (log n)^{3+o(1)}.
- **Corollary 2.** Statistical-query algorithms with queries of size k must use tolerance below exp(-n^{1/(7k)}); in
  particular size-2 queries need tolerance at most exp(-n^{1/14}). This settles, in a strong form, the "concrete first
  goal" stated as open by Chen, De, Lee and Servedio (RANDOM 2024, Section 1.3: show that size-2 queries need tolerance
  n^{-omega(1)}). Also: an algorithm of this kind with tolerance exp(-(log n)^A) needs queries of size at least about
  log n /(7A log log n). Burudgunte–Valiant–Wang state that their algorithm queries polylog(n) letters of the trace.
- **Proposition 3** (an algebraic obstruction). Two different finite 0/1 sequences cannot have pair products with equal
  zeroth and first moments for every shift. In the hierarchical lower-bound constructions of QLB type this is the reason
  why the odd likelihood terms with two active children survive, so that the forced tree is binary and the exponent of
  log T(n) obtained in this way stays 1 (Section 5).

The proof of Theorem 1 is self-contained and elementary (about four pages). It does not use QLB, UB1 or any other
unrefereed text; the mechanism (Thue–Morse-type cancellation along a tree of scales, singleton terms killed by a hidden
shift) is that of QLB, but the hidden shifts are produced by the deletion channel itself, so no surrogate space is needed.
For k = 1 the theorem is the known bound exp(-n^{1/3-o(1)}) for mean-based algorithms, with a new proof.

Not claimed: any new bound for T(n) itself (all algorithms); any upper bound for size-k statistical queries; that the
exponent 1/(7k) is of the right order.

## 1. Claims

### Definitions

All logarithms are natural, log_2 is the binary one. q in (0,1) is fixed and p = 1 - q.

- *Channel.* Let xi_0, xi_1, ... be independent Bernoulli(p) variables and r_1 < r_2 < ... the indices i with xi_i = 1;
  put r_0 = -1. For x in {0,1}^n let M = #{s >= 1 : r_s <= n-1}. The trace of x is (x_{r_1}, ..., x_{r_M}); this is the
  deletion channel with deletion probability q.
- *Padded trace.* Y = Y(x) in {0,1,⊥}^n with Y_s = x_{r_s} for s <= M and Y_s = ⊥ for M < s <= n. Padding by zeros (as in
  Chen–De–Lee–Servedio) is a special case.
- *Size.* f : {0,1,⊥}^n -> [-1,1] has size at most k if f(Y) = g(Y_{s_1}, ..., Y_{s_k}) for some 1 <= s_1 < ... < s_k <= n
  and some g : {0,1,⊥}^k -> [-1,1].
- *Size-k statistical-query (SQ) algorithm with tolerance tau.* It submits (adaptively) functions f of size at most k and
  receives numbers v with |v - E f(Y(x))| <= tau; it must output x, for every x in {0,1}^n and every admissible oracle
  (with probability >= 2/3 if randomized).

### Theorem 1 [proved]
For every q in (0,1) there is n_0(q) such that for all n >= n_0(q) and all integers 1 <= k <= log n /(50 log log n) there
are words x != y in {0,1}^n with

    |E f(Y(x)) - E f(Y(y))| <= exp(-n^{1/(7k)})   for every f : {0,1,⊥}^n -> [-1,1] of size at most k.

More precisely, with b = ceil(log_2(k+1)) and constants c_q > 0, C > 0 (c_q depends only on q, C is absolute), the left
side is at most exp(-c_q k^{-1/3} n^{1/(3(2^b-1))} (log n)^{-2/3} + C k log(2k+2) + 2 log n + 1) for all n >= 64 for which
the parameters of Section 4.7 are admissible (this holds for n >= n_0(q) if k <= log n /(50 log log n)). For k = 1 this is exp(-c_q n^{1/3} (log n)^{-2/3} + O(log n)).

### Theorem 1' (bounded statistics of low degree) [proved]
Say that f : {0,1,⊥}^n -> R has *degree at most k* if f is a sum of functions each of which depends on at most k coordinates
(for instance, a polynomial of degree at most k in the letters of the zero-padded trace, as the test statistics of
Burudgunte–Valiant–Wang and of UB1, which have degree polylog(n)). For n >= n_0(q), 1 <= k <= log n /(50 log log n) and the
words x, y of Theorem 1:

    |E f(Y(x)) - E f(Y(y))| <= exp(-n^{1/(8k)})   for every f : {0,1,⊥}^n -> [-1,1] of degree at most k.

### Corollary 2 [proved]
Let n >= n_0(q) and 1 <= k <= log n /(50 log log n). Every size-k SQ algorithm for worst-case trace reconstruction on
{0,1}^n uses some tolerance tau < exp(-n^{1/(7k)}). In particular:
(a) size-2 SQ algorithms need tau < exp(-n^{1/14});
(b) a size-k SQ algorithm with tolerance exp(-(log n)^A), A >= 1, has k > min(log n /(7A log log n), log n /(50 log log n));
(c) if f is a [-1,1]-valued function of degree at most k of the padded trace with |E f(Y(x)) - E f(Y(y))| >= exp(-(log n)^A)
    for the words of Theorem 1, then k >= min(log n /(8A log log n), log n /(50 log log n)). In particular, a family of bounded
    test statistics of degree at most k that separates every pair of words of length n with gap exp(-(log n)^A) needs such k.

### Remark 2' [conditional on QLB]
The literal goal of Chen–De–Lee–Servedio (size-2 queries need tolerance n^{-omega(1)}) also follows from the lower bound
T(n) >= n^{c log log n} of the unrefereed manuscript QLB, by simulating the oracle with traces (Section 4.8). Theorem 1 gives
the much smaller bound exp(-n^{1/14}) and does not depend on QLB.

### Proposition 3 [proved]
Let f, g : Z -> {0,1} be finitely supported with f != g. Then there is D in Z with
( Sum_a f(a)f(a+D), Sum_a a f(a)f(a+D) ) != ( Sum_a g(a)g(a+D), Sum_a a g(a)g(a+D) ).

## 2. Claim ledger

| Claim | Tag | Where |
|---|---|---|
| Theorem 1 | [proved] | Sections 4.1–4.7 |
| Theorem 1' | [proved] | Section 4.8 |
| Corollary 2 | [proved] | Section 4.8 |
| Remark 2' | [conditional on QLB] | Section 4.8 |
| Proposition 3 | [proved] | Section 5.1 |
| "Rigid motifs + one hidden shift give binary forced trees only" (meaning of Prop. 3 for QLB-type constructions) | heuristic, not a claim | Section 5.2 |
| An exponent below 3 for the upper bound by the method of UB1 | [failed]: not attempted beyond the analysis in Section 5.3 | Section 5.3 |
| Type rule (Lemma 4.6) | [proved]; also [numerical] check, 30 random instances | Section 4.4; `/tmp/n203ord/check_typerule.py` |

## 3. Idea in three sentences

A function of k coordinates of the trace is an average, over the positions in x of the k retained letters, of a function of
k letters of x, and the law of these positions is a random walk with negative binomial steps that does not depend on x.
We build x and y as two-type words on b = ceil(log_2(k+1)) scales: each word of scale j is a long run of plus-words of scale
j-1, a short motif of plus- and minus-words with a sign pattern sigma that has many vanishing moments, and another long run;
expanding the products of letters along this tree, every term that distinguishes x from y and involves fewer than 2^b
letters contains a vertex with a single signed child. Shifting the cluster of trace positions around that child by whole
words changes only the factor sigma(offset), the conditional weight of the cluster is a product of two smooth negative
binomial factors, and the vanishing moments of sigma make the sum over the offset smaller than exp(-n^{c/k}).

## 4. Proof of Theorem 1 and Corollary 2

Throughout, Delta_S h(z) = h(z+S) - h(z) for functions h : Z -> R and integers S >= 1, Delta = Delta_1, and
||h||_1 = Sum_z |h(z)|, ||h||_inf = sup_z |h(z)|. The binomial coefficient is C(N, i).

### 4.1 Positions of the retained letters

The gaps G_s = r_s - r_{s-1} (s >= 1) are independent with P(G_s = l) = p q^{l-1}, l >= 1. Let nu_m be the law of
G_1 + ... + G_m (m >= 1): nu_m(l) = C(l-1, m-1) p^m q^{l-m} for l >= m and nu_m(l) = 0 otherwise.

**Lemma 4.1.** Let 1 <= s_1 < ... < s_k <= n, s_0 = 0, a_0 = -1, and f(Y) = g(Y_{s_1}, ..., Y_{s_k}). For 0 <= h <= k let
A_h = {(a_1, ..., a_h) in Z^h : -1 < a_1 < ... < a_h <= n-1} and

    w_h(a) = Prod_{i=1}^{h} nu_{s_i - s_{i-1}}(a_i - a_{i-1}) * Phi_h(a_h),

where Phi_h(a) = P(Bin(n-1-a, p) <= s_{h+1} - s_h - 1) for h < k (with Bin(N,p) = 0 for N <= 0, so Phi_h(a) = 1 for
a >= n-1) and Phi_k = 1. Then for every x in {0,1}^n

    E f(Y(x)) = Sum_{h=0}^{k} Sum_{a in A_h} w_h(a) g(x_{a_1}, ..., x_{a_h}, ⊥, ..., ⊥),

the weights w_h(a) >= 0 do not depend on x, and Sum_h Sum_{a in A_h} w_h(a) = 1.

*Proof.* Y_{s_i} is a letter iff r_{s_i} <= n-1, and then Y_{s_i} = x_{r_{s_i}}. The events E_h(a) = {r_{s_i} = a_i for
i <= h, r_{s_{h+1}} > n-1} (h < k), E_k(a) = {r_{s_i} = a_i for i <= k} (a in A_h) are disjoint and cover the probability
space, and on E_h(a) the vector (Y_{s_1}, ..., Y_{s_k}) equals (x_{a_1}, ..., x_{a_h}, ⊥, ..., ⊥). Since r_{s_i} - r_{s_{i-1}}
is the sum of the s_i - s_{i-1} gaps G_{s_{i-1}+1}, ..., G_{s_i}, and these blocks of gaps are independent,
P(E_h(a)) = Prod_i nu_{s_i - s_{i-1}}(a_i - a_{i-1}) * P(r_{s_{h+1}} - r_{s_h} > n-1-a_h), and the last factor is the
probability that fewer than s_{h+1} - s_h of the n-1-a_h trials after position a_h succeed, which is Phi_h(a_h). []

### 4.2 Negative binomial estimates

Put c_p = 2q/(pi^2 (p^2 + 4q)) and C_p = (4 pi c_p)^{-1/2}.

**Lemma 4.2.** For all m >= 1:
(a) nu_m is unimodal on Z.
(b) max_l nu_m(l) <= C_p m^{-1/2}.
(c) For all integers S >= 1 and 1 <= i <= m: ||Delta_S^i nu_m||_1 <= (2 sqrt2 C_p S sqrt(i/m))^i.
(d) For all integers S >= 1, m >= 2 and 0 <= i <= m/2: ||Delta_S^i nu_m||_inf <= (4 C_p S sqrt(i/m))^i * sqrt3 C_p m^{-1/2}.

*Proof.* (a) For l >= m, nu_m(l+1)/nu_m(l) = q l/(l-m+1), which is nonincreasing in l. So the ratio passes 1 at most once,
and nu_m increases and then decreases.
(b) The characteristic function of G is phi(theta) = p e^{i theta}/(1 - q e^{i theta}), and
|phi(theta)|^{-2} = |1 - q e^{i theta}|^2/p^2 = 1 + 4q sin^2(theta/2)/p^2. For |theta| <= pi, sin^2(theta/2) >= theta^2/pi^2,
and log(1+u) >= u/(1+u_max) for 0 <= u <= u_max = 4q/p^2; hence |phi(theta)| <= exp(-c_p theta^2). By Fourier inversion,
nu_m(l) = (2pi)^{-1} Int_{-pi}^{pi} phi(theta)^m e^{-i l theta} d theta <= (2pi)^{-1} Int_R exp(-c_p m theta^2) d theta = C_p m^{-1/2}.
(c) Write m = m_1 + ... + m_i with integers m_l >= floor(m/i) >= m/(2i). Then nu_m = nu_{m_1} * ... * nu_{m_i}
(convolution), Delta_S commutes with convolution, so Delta_S^i nu_m = (Delta_S nu_{m_1}) * ... * (Delta_S nu_{m_i}), and
||u * v||_1 <= ||u||_1 ||v||_1. Further Delta_S = Sum_{t=0}^{S-1} E^t Delta (E^t the shift by t), so
||Delta_S nu||_1 <= S ||Delta nu||_1, and for a unimodal probability sequence ||Delta nu||_1 = 2 max nu. By (b),
||Delta_S nu_{m_l}||_1 <= 2 S C_p (m/(2i))^{-1/2} = 2 sqrt2 C_p S sqrt(i/m).
(d) For i = 0 this follows from (b). For i >= 1 write nu_m = nu_{m'} * nu_{m''} with m' = ceil(m/2) >= i and
m'' = floor(m/2) >= m/3 (as m >= 2). Then Delta_S^i nu_m = (Delta_S^i nu_{m'}) * nu_{m''}, and by (c) and (b)
||Delta_S^i nu_m||_inf <= ||Delta_S^i nu_{m'}||_1 max nu_{m''} <= (2 sqrt2 C_p S sqrt(2i/m))^i sqrt3 C_p m^{-1/2}
= (4 C_p S sqrt(i/m))^i sqrt3 C_p m^{-1/2}. []

**Lemma 4.3.** Let c >= 2 be an integer and Phi(a) = P(Bin(n-1-a, p) <= c-1) for a in Z (with Bin(N,p) = 0 for N <= 0).
Then Delta Phi(a) = nu_c(n-1-a) for all a, ||Phi||_inf <= 1, and for all integers S >= 1 and 1 <= i <= c/2 + 1:
||Delta_S^i Phi||_inf <= (4 C_p S sqrt(i/c))^i.

*Proof.* For N = n-1-a >= 1: P(Bin(N-1,p) <= c-1) - P(Bin(N,p) <= c-1) = p P(Bin(N-1,p) = c-1) (the N-th trial decreases
the count condition only if it succeeds when exactly c-1 successes were there), and p P(Bin(N-1,p) = c-1) = nu_c(N) is the
probability that the c-th success occurs at trial N. For N <= 0 both sides vanish (Phi = 1 and nu_c(N) = 0). Hence
Delta_S Phi(z) = Sum_{t=0}^{S-1} nu_c(n-1-z-t) and Delta_S^i Phi(z) = Sum_{t<S} (Delta_S^{i-1} nu~)(z+t) with
nu~(w) = nu_c(n-1-w); Delta_S^{i-1} nu~ is, up to the sign (-1)^{i-1} and a translation, the reflected sequence
Delta_S^{i-1} nu_c. By Lemma 4.2(d) (i-1 <= c/2), ||Delta_S^i Phi||_inf <= S (4 C_p S sqrt((i-1)/c))^{i-1} sqrt3 C_p c^{-1/2}
<= (4 C_p S sqrt(i/c))^i. []

Notation: B(i, m) = (4 C_p S sqrt(i/m))^i, B(0, m) = 1. Then ||Delta_S^i nu_m||_1 <= B(i,m) for 0 <= i <= m and
||Delta_S^i Phi||_inf <= B(i, c) for 0 <= i <= c/2 + 1.

### 4.3 Sign patterns with vanishing moments

**Lemma 4.4.** Let s >= 1 and L = ceil(16 s^2 log_2(4s)). There is sigma in {-1,0,1}^L, sigma != 0, with
Sum_{c=0}^{L-1} sigma_c c^i = 0 for i = 0, 1, ..., s-1 (with 0^0 = 1).

*Proof.* For A subset of {0, ..., L-1} let v(A) = (Sum_{c in A} c^i)_{0 <= i < s}; its i-th entry is an integer in
[0, L^{i+1}]. So v takes at most Prod_{i<s}(L^{i+1}+1) <= 2^s L^{s(s+1)/2} values. Since log_2 L <= log_2(17 s^2 log_2(4s))
<= 1 + 3 log_2(4s) <= 3.5 log_2(4s), we have s + (s(s+1)/2) log_2 L <= s + 3.5 s^2 log_2(4s) < L, so there are fewer values
than the 2^L sets. Take A != A' with v(A) = v(A') and sigma = 1_A - 1_{A'}. []

(This pigeonhole replaces the theorem of Borwein–Erdelyi–Kos on polynomials with coefficients in {-1,0,1} and a zero of high
order at 1; the length L = O(s^2 log s) is what that theorem gives up to the logarithm.)

**Lemma 4.5.** Let sigma in R^L with Sum_c sigma_c c^i = 0 for 0 <= i < s, where 1 <= s <= L-1. Then for every
h : {0, ..., L-1} -> R:

    |Sum_{c=0}^{L-1} sigma_c h(c)| <= ||sigma||_1 C(L-2, s-1) Sum_{l=0}^{L-1-s} |Delta^s h(l)|.

*Proof.* Newton's forward formula with exact remainder: for integers c >= 0,
h(c) = Sum_{i=0}^{s-1} C(c,i) Delta^i h(0) + Sum_{l=0}^{c-s} C(c-1-l, s-1) Delta^s h(l) (empty sum if c < s). [Proof: as
operators, E^c = (1+Delta)^c; and Sum_{l=0}^{c-s} C(c-1-l, s-1) E^l = Sum_i Delta^i Sum_l C(c-1-l, s-1) C(l, i)
= Sum_i C(c, s+i) Delta^i by the identity Sum_l C(l,i) C(N-l, s-1) = C(N+1, s+i) with N = c-1; so
Delta^s Sum_l C(c-1-l,s-1) E^l = Sum_{i >= s} C(c,i) Delta^i.] Since c -> C(c,i) is a polynomial of degree i < s,
Sum_c sigma_c C(c,i) = 0, and only the remainder survives; finally 0 <= C(c-1-l, s-1) <= C(L-2, s-1) for 0 <= l <= c-s,
c <= L-1. []

### 4.4 The words and the type rule

Parameters: integers b >= 1, K >= 1 and sigma in {-1,0,1}^L, sigma != 0. For c in Z put sigma(c) = sigma_c if 0 <= c < L
and sigma(c) = 0 otherwise, and chi(c) = |sigma(c)|.

Define words U_j^+ and U_j^- (0 <= j <= b): U_0^+ = 0, U_0^- = 1 (one letter each), S_0 = 1, and for j >= 1, with
P_j = K S_{j-1},

    U_j^t = (U_{j-1}^+)^{P_j} U_{j-1}^{(t,0)} U_{j-1}^{(t,1)} ... U_{j-1}^{(t,L-1)} (U_{j-1}^+)^{P_j}    (t in {+1,-1}),

where U_{j-1}^{(t,c)} is U_{j-1}^+ if sigma_c = 0 and U_{j-1}^{t sigma_c} if sigma_c = +-1 (signs read as types). Its length
is S_j = (2P_j + L) S_{j-1}. U_j^+ != U_j^- because sigma != 0 (induction on j). For n >= S_b put

    x = U_b^+ 0^{n - S_b},     y = U_b^- 0^{n - S_b}.

*Addresses.* Every a in [0, S_b) has a unique expansion a = Sum_{j=1}^{b} m_j S_{j-1} with 0 <= m_j < 2P_j + L. The word of
scale j-1 that contains a inside the word of scale j that contains a is the m_j-th one; its *offset* is c_j = m_j - P_j
(so it belongs to the motif iff 0 <= c_j < L). The *level-j block* of a is the word of scale j that contains a, identified
with the prefix (m_b, ..., m_{j+1}); the level-b block is the whole U_b.

**Lemma 4.6 (type rule).** For a in [0, S_b) with offsets c_b, ..., c_1 and tau in {+1,-1} define t_b = tau and
t_{j-1} = 1 - chi(c_j) + sigma(c_j) t_j (j = b, ..., 2). Then the letter of U_b^tau at a equals (chi(c_1) - sigma(c_1) t_1)/2.

*Proof.* Induction on b. In U_1^t the letter with offset c is 0 if sigma(c) = 0, and it is the letter U_0^{t sigma_c}, that
is (1 - sigma_c t)/2, if sigma(c) = +-1; both cases are (chi(c) - sigma(c) t)/2. In U_j^t the word of scale j-1 with offset c
is U_{j-1}^+ if sigma(c) = 0 and U_{j-1}^{sigma(c) t} otherwise; in both cases its type is 1 - chi(c) + sigma(c) t. Apply the
induction hypothesis to it. [] (Also checked by a script on 30 random instances with b <= 3: `/tmp/n203ord/check_typerule.py`.)

### 4.5 Expansion of a product of letters, and the forced tree

Fix h, a set T of indices in {1, ..., h} with T nonempty, and a configuration a in A_h whose points a_i, i in T (the
*T-points*), lie in [0, S_b). (If some T-point is >= S_b, both products below vanish.)

*Occupied tree.* Its vertices of level j (1 <= j <= b) are the level-j blocks that contain T-points; the root is U_b. The
children of a vertex of level j >= 2 are the occupied blocks of level j-1 inside it; the children of a vertex of level 1 are
its T-points. A child J of a vertex I has the offset c_J of J inside I (its c_j, for J of level j-1 or for a point if j = 1).
The *shape* of a is the occupied tree as an abstract rooted tree whose leaves are labelled by T (equivalently: for every
level 1 <= j <= b-1, the partition of T into the classes "same level-j block"; the classes are intervals of T). There are
at most 2^{(|T|-1)(b-1)} shapes.

For a vertex I of level j define F_I : {+1,-1} -> R by F_I(t) = Prod_{points u of I} (chi(c_u) - sigma(c_u) t)/2 if j = 1 and
F_I(t) = Prod_{children J of I} F_J(1 - chi(c_J) + sigma(c_J) t) if j >= 2. By Lemma 4.6,

    Prod_{i in T} x_{a_i} = F_root(+1),     Prod_{i in T} y_{a_i} = F_root(-1).

*Chosen terms.* Expand recursively, as in QLB (7.6)–(7.7):
- at a vertex I of level 1, choose from every point u either chi(c_u)/2 (unsigned) or -sigma(c_u) t/2 (signed); every point is
  an *active child*;
- at a vertex I of level j >= 2, choose for every child J a chosen term M_J t^{p_J} of J (p_J in {0,1}); if p_J = 0 the
  child contributes M_J; if p_J = 1, choose one of M_J (J *inactive*), -M_J chi(c_J) (J active, unsigned) or
  M_J sigma(c_J) t (J active, signed); for p_J = 0, J is inactive;
- the parity p_I in {0,1} is the number of signed choices at I modulo 2, and M_I is the product of the contributions with
  t^2 = 1 used; the chosen term of I is M_I t^{p_I}.
By the distributive law F_I(t) = Sum M_I t^{p_I} over all chosen terms of I. Every M_I is a product of constants of modulus
<= 1 and of factors chi(c_J), sigma(c_J) for vertices or points J of the subtree of I other than I. The chosen terms depend
only on the shape (as formal products); their values depend on the offsets. Hence

    Prod_{i in T} x_{a_i} - Prod_{i in T} y_{a_i} = 2 Sum_{odd chosen terms of the root} M_root.        (4.1)

The number of chosen terms of the root is at most 2^{|T|} 3^{|T|(b-1)}.

**Lemma 4.7 (forced tree).** In a chosen term, call a vertex I with p_I = 1 and exactly one active child a *singleton*.
If |T| < 2^b, then every odd chosen term of the root contains a singleton. The active child V of a singleton is signed, so
the chosen term equals sigma(c_V) Xi, where Xi is a product of constants of modulus <= 1 and of factors chi(c_J), sigma(c_J)
in which neither c_V nor the offset of any other child of the singleton's vertex occurs.

*Proof.* Claim: if a vertex I of level j has p_I = 1 and its subtree contains no singleton, then at least 2^j T-points lie
below I. For j = 1: p_I = 1 forces a signed point; not being a singleton, I has at least two points. For j >= 2: p_I = 1
forces at least one signed, hence active, child; not being a singleton, I has at least two active children J, and active
children have p_J = 1; by induction each carries at least 2^{j-1} T-points. Applied to the root (p = 1 for odd terms) the
claim gives the first statement. If I is a singleton with active child V, the number of signed choices at I is odd and V is
the only active child, so V is signed: its contribution is -sigma(c_V) t/2 (level 1) or M_V sigma(c_V) t (level >= 2). The
other children of I are inactive, so no factor of the term depends on their offsets; M_V depends only on offsets inside V. []

### 4.6 Clusters, and the shift of a cluster

Assume (s_i) and the data of Section 4.5 are fixed, and in addition: a shape with |T| < 2^b and an odd chosen term of the
root for it. Fix a singleton of this term by a rule that depends only on the shape and the term (Lemma 4.7); let I be its
vertex, j >= 1 the level of I, V its active child, S = S_{j-1}. Let

    K(h, T, shape, term) = { a in A_h : the T-points lie in [0, S_b) and a has this shape }      (the *class*),

so that, by (4.1) and Lemma 4.1, with D_h(T) = Sum_{a in A_h} w_h(a) (Prod_T x_{a_i} - Prod_T y_{a_i}),

    D_h(T) = 2 Sum_{shapes} Sum_{odd terms} Sum_{a in class} w_h(a) sigma(c_V(a)) Xi(a).            (4.2)

Let m_0 = m_0(j) be an integer with (P1) m_0 >= 2S and m_0 >= 2s, (P2) D_0 := 4k m_0/p <= K S^2/4, (P3) m_0 <= pn/96
(chosen in Section 4.7). Consider the index set {0, 1, ..., h}, together with h+1 if h < k (s_0 = 0, a_0 = -1). A *cluster*
is a maximal set of consecutive indices in which consecutive values of s differ by less than m_0. Clusters depend only on
(s_i), not on a. If some a in the class has w_h(a) > 0, then all indices from the first to the last T-point of V lie in one
cluster: these junta points lie in V, a word of length S <= m_0/2, and s_{i+1} - s_i <= a_{i+1} - a_i when w_h(a) > 0.
Call this cluster C (if no a in the class has positive weight, the class sum is 0). Let C' = C minus {h+1}, and

    B = { a in A_h : a_{max C'} - a_{min C'} > D_0 }       (span of the existing points of C; a_0 = -1).

**Lemma 4.8.** Sum_{a in B} w_h(a) <= exp(-k m_0/2).

*Proof.* s_{max C'} - s_{min C'} < k m_0, since C' has at most k+1 elements. With D = floor(D_0) >= D_0 - 1, the event
a_{max C'} - a_{min C'} > D_0 implies that fewer than k m_0 of the D trials after a_{min C'} succeed. By Chernoff's bound
P(Bin(D,p) <= Dp - t) <= exp(-t^2/(2Dp)) with Dp >= 4k m_0 - 1 >= 3.5 k m_0 and t = Dp - k m_0 >= (5/7) Dp, the
probability is at most exp(-(25/98) Dp) <= exp(-k m_0/2). []

**Lemma 4.9.** If a is in the class, a not in B, then 0 is not in C. If moreover h < k and h+1 is in C, then the total weight
of these a is at most exp(-pn/10) for n >= n_0(q).

*Proof.* V lies in the motif part of I, which is preceded inside I by K S^2 letters; so the T-points of V are >= K S^2 > D_0 + 1,
and 0 in C would give span > D_0. If h+1 is in C then h is in C' (C is an interval containing h+1 and the indices of V), so
a_h <= S_b + D_0 <= n/3 + n/24 and n-1-a_h >= n/2; and s_{h+1} - s_h < m_0 <= pn/96. So
Phi_h(a_h) <= P(Bin(ceil(n/2) - 1, p) <= pn/96) <= exp(-pn/10) for large n, and Sum_a w_h(a) <= sup Phi_h, because the
products of the nu's sum to at most 1. []

*Main case.* It remains to treat the a in the class, not in B, with C contained in {1, ..., h}. Write C = {i_0, ..., i_1},
1 <= i_0 <= i_1 <= h, m_1 = s_{i_0} - s_{i_0 - 1} >= m_0 (the left neighbour i_0 - 1 may be the index 0, a_0 = -1). Exactly
one of the following holds: (R1) i_1 < h, and m_2 = s_{i_1+1} - s_{i_1} >= m_0; (R2) i_1 = h < k, and
c := s_{h+1} - s_h >= m_0; (R3) i_1 = h = k.

(Configurations with c_V(a) not in [0, L) contribute 0 to (4.2), because sigma(c_V) = 0; they are discarded.)

**Lemma 4.10 (shift).** Let a be in the class, not in B, in the main case, with w_h(a) > 0 and c_V(a) in [0, L); let e in Z
with c_V(a) + e in [0, L), and let a^e be obtained from a by adding eS to a_i for every i in C. If w_h(a^e) > 0, then a^e is in
the class, not in B, c_V(a^e) = c_V(a) + e, and Xi(a^e) = Xi(a).

*Proof.* (i) Inside I the words of scale j-1 are consecutive blocks of length S. The points of C lie within D_0 <= K S^2/4 of
the T-points of V, which lie in the motif part of I; that part is preceded and followed inside I by K S^2 letters. After the
translation by eS, the T-points of V lie in the word of scale j-1 with offset c_V + e in [0, L), and the other points of C
are still within D_0 of them. So all points of C lie in I before and after the translation, each of them keeps its offsets
at all levels other than j, and its offset at level j increases by e. (ii) The points with indices outside C do not move.
(iii) As w_h(a) > 0 and w_h(a^e) > 0, consecutive points are at distance at least the corresponding difference of s; between C
and its neighbours this is >= m_0 >= 2S. So in a and in a^e no word of scale j-1 contains both a point of C and a point
outside C. (iv) By (i)–(iii) the partition of T into blocks of each level is the same for a and a^e: for levels >= j the
blocks of all points are unchanged; for levels <= j-1 the points of C are translated together by a multiple of S inside I and
do not share words of scale j-1 with other points. So a^e has the same shape, and its T-points lie in U_b. (v) In the chosen
term only offsets occur. The offsets that change are the level-j offsets of points of C, i.e. the offsets c_J of the
children J of I that contain points of C. Among the children of I only V is active (Lemma 4.7). So Xi(a^e) = Xi(a) and
sigma(c_V) becomes sigma(c_V + e). (vi) The span of C does not change, so a^e is not in B; the main case depends only on (s_i). []

**Lemma 4.11 (class sum).** Let sigma have vanishing moments of orders 0, ..., s-1 with 1 <= s <= L-1. In the main case,

    | Sum_{a in class, a not in B} w_h(a) sigma(c_V(a)) Xi(a) | <= ||sigma||_1 C(L-2, s-1) (8 C_p S sqrt(s/m_0))^s.

*Proof.* Write a in terms of lambda = (a_i)_{i < i_0} (with a_- := a_{i_0 - 1}), the internal gaps delta = (a_i - a_{i-1})
for i_0 < i <= i_1, the points rho_+ = (a_i)_{i > i_1}, and z = a_{i_0}. By Lemma 4.1,

    w_h(a) = W_1(lambda) nu_{m_1}(z - a_-) W_2(delta) R(z + Delta) W_3(rho_+),

where Delta = Sum delta_i, W_1(lambda) = Prod_{i < i_0} nu_{s_i - s_{i-1}}(a_i - a_{i-1}),
W_2(delta) = Prod_{i_0 < i <= i_1} nu_{s_i - s_{i-1}}(delta_i), and: in (R1) R(w) = nu_{m_2}(a_+ - w) with a_+ = a_{i_1+1} and
W_3 = Prod_{i > i_1+1} nu_{s_i - s_{i-1}}(a_i - a_{i-1}) Phi_h(a_h); in (R2) R = Phi_h, W_3 = 1; in (R3) R = 1, W_3 = 1.
Sum_lambda W_1 <= 1, Sum_delta W_2 <= 1, and in (R1) the sum of W_3 over (a_i)_{i > i_1+1} is <= 1 for every a_+.

Let i_V be the index of the first T-point of V and delta' = a_{i_V} - z (a function of delta). Write
a_{i_V} = o_I + c_V S + rho with o_I the first position of the motif part of I, c_V in [0, L) and rho in [0, S) (for j = 1,
S = 1 and rho = 0). For fixed (lambda, delta, rho_+, I, rho) consider the L configurations with z = z_c := o_I - delta' + cS + rho,
0 <= c < L. By Lemma 4.10, if one of them with positive weight lies in the class outside B (main case), then so does every one
of them with positive weight, and Xi takes one value Xi_0 on them. Every a in the class outside B with w_h(a) > 0 arises in
this way from exactly one tuple and one c. Hence the sum in the lemma is

    Sum_{tuples} W_1 W_2 W_3 Xi_0 Sum_{c=0}^{L-1} sigma_c u(z_c) R~(z_c),    u(w) = nu_{m_1}(w - a_-),  R~(w) = R(w + Delta),

over a set of tuples, with |Xi_0| <= 1. By Lemma 4.5 applied to c -> u(z_c) R~(z_c),

    |Sum_c sigma_c u(z_c) R~(z_c)| <= ||sigma||_1 C(L-2, s-1) Sum_{l=0}^{L-1-s} |Delta_S^s (u R~)(z_l)|.

For fixed (lambda, delta, rho_+) the points z_l = o_I - delta' + lS + rho, over all blocks I of level j, rho in [0, S) and
l in [0, L), are pairwise different (o_I + lS + rho runs over different letters of U_b). So their contribution is at most
Sum_{w in Z} |Delta_S^s(u R~)(w)|. By the Leibniz rule Delta_S^s(uv)(w) = Sum_{i=0}^{s} C(s,i) Delta_S^i u(w) Delta_S^{s-i} v(w + iS):
- (R1): summing also over a_+ (the other coordinates of rho_+ are summed with W_3 <= 1), and using
  Sum_{a_+} |Delta_S^{s-i} R~(w')| = ||Delta_S^{s-i} nu_{m_2}||_1 for every w', we get at most
  Sum_i C(s,i) ||Delta_S^i nu_{m_1}||_1 ||Delta_S^{s-i} nu_{m_2}||_1 <= Sum_i C(s,i) B(i, m_1) B(s-i, m_2);
- (R2): at most Sum_i C(s,i) ||Delta_S^i nu_{m_1}||_1 ||Delta_S^{s-i} Phi_h||_inf <= Sum_i C(s,i) B(i, m_1) B(s-i, c);
- (R3): at most ||Delta_S^s nu_{m_1}||_1 <= B(s, m_1).
Here Lemmas 4.2(c) and 4.3 apply because m_1, m_2, c >= m_0 >= 2s. As B(i, m) <= (4 C_p S sqrt(s/m_0))^i for m >= m_0 and
i <= s, each bound is <= 2^s (4 C_p S sqrt(s/m_0))^s. Summing over lambda and delta with weights W_1, W_2 gives the lemma. []

### 4.7 Choice of the parameters, and the end of the proof

Let n >= n_0(q) and 1 <= k <= log n /(50 log log n). Put

- b = ceil(log_2(k+1)), so 2^b >= k+1 and 2^b - 1 <= 2k;
- K = floor((n/3)^{1/(2^b-1)}/3), so K >= n^{1/(2^b-1)}/18 >= n^{1/(2k)}/18 >= (log n)^{25}/18;
- C_8 = 32 sqrt2 e C_p, A = (34 e C_8)^{2/3}, s = floor((pK/k)^{1/3} A^{-1} (log n)^{-2/3}), L = ceil(16 s^2 log_2(4s)),
  sigma as in Lemma 4.4;
- m_0(j) = floor(p K S_{j-1}^2/(16k)) for 1 <= j <= b.

*Admissibility* (for n >= n_0(q)). s -> infinity, since pK/k >= p (log n)^{24}/18. L <= 17 s^2 log_2(4s) <= 34 s^2 log n
<= 34 (pK/k)^{2/3} A^{-2} (log n)^{-1/3} <= K. Hence L <= K S_{j-1}, so S_j <= 3K S_{j-1}^2, S_j <= (3K)^{2^j - 1}, and
S_b <= (3K)^{2^b-1} <= n/3. (P1): m_0(j) >= pK S_{j-1}^2/(32k) >= 2S_{j-1} and >= 2s, as pK >= 64k and pK/(32k) >= 2s.
(P2) holds by definition, and (P3) as m_0(j) <= pK S_{b-1}^2/16 <= pS_b/32. Also s <= L-1.

*Error of one class.* By Lemma 4.11, C(L-2, s-1) <= C(L, s) <= (eL/s)^s, ||sigma||_1 <= L and S_{j-1}/sqrt(m_0(j)) <= sqrt(32k/(pK)):

    E := L (8 e C_p L S_{j-1}/sqrt(s m_0(j)))^s <= L (C_8 L sqrt(k/(spK)))^s <= L (17 C_8 s^{3/2} log_2(4s) sqrt(k/(pK)))^s.

With s^{3/2} <= (pK/k)^{1/2} A^{-3/2} (log n)^{-1} and log_2(4s) <= 2 log n, the base is <= 34 C_8 A^{-3/2} = 1/e, so E <= L e^{-s}.

*Assembly.* By (4.2), Lemmas 4.8, 4.9, 4.11, and since |sigma(c_V) Xi| <= 1, for every h <= k and T subset of {1..h} with
1 <= |T| <= k < 2^b:

    |D_h(T)| <= 2 * 12^{kb} * ( L e^{-s} + exp(-k m_0(1)/2) + exp(-pn/10) ) <= 6 * 12^{kb} L e^{-s},

where 12^{kb} bounds the number of pairs (shape, chosen term) (Section 4.5), and k m_0(1)/2 >= pK/64 >= s, pn/10 >= s. For
f(Y) = g(Y_{s_1}, ..., Y_{s_k}) write, for each h, g(u, ⊥, ..., ⊥) = Sum_{T subset of {1..h}} g^_h(T) Prod_{i in T} u_i on
{0,1}^h, with g^_h(T) = Sum_{U subset of T} (-1)^{|T|-|U|} g(1_U, ⊥, ..., ⊥), so |g^_h(T)| <= 2^{|T|}. By Lemma 4.1,

    E f(Y(x)) - E f(Y(y)) = Sum_{h=0}^{k} Sum_{T} g^_h(T) D_h(T),

and T = {} gives D = 0. Hence, as Sum_T 2^{|T|} = 3^h, L <= n and b <= log_2(2k+2),

    |E f(Y(x)) - E f(Y(y))| <= (k+1) 3^k * 6 * 12^{kb} n e^{-s} <= exp(C k log(2k+2) + 2 log n - s)

with an absolute C. Finally s >= c_q k^{-1/3} n^{1/(3(2^b-1))} (log n)^{-2/3} - 1 with c_q = (p/18)^{1/3}/A; this is the
precise form in Theorem 1. To get exp(-n^{1/(7k)}), put N = n^{1/(42k)} >= (log n)^{50/42}. Then
n^{1/(3(2^b-1))} >= n^{1/(6k)} = N^7, and c_q k^{-1/3} N^7 (log n)^{-2/3} >= N^6 * c_q N/log n >= 2N^6 for large n, while
N^6 >= (log n)^7 >= C k log(2k+2) + 2 log n + 2. So the exponent is at most -N^6 = -n^{1/(7k)}. []

### 4.8 Proof of Theorem 1', Corollary 2 and Remark 2'

*Theorem 1'.* Every f : {0,1,⊥}^n -> R has the unique expansion
f(Y) = Sum_{U, w} c_{U,w} Prod_{s in U} 1[Y_s = w_s] over subsets U of {1, ..., n} and w in {1,⊥}^U, with
c_{U,w} = Sum_{S subset of U} (-1)^{|U|-|S|} f(Y^{S, w|S}), where Y^{S,v} has the values v on S and 0 elsewhere. (Evaluate the
expansion at Y^{U,w}: the product equals 1 exactly for the pairs (S, w|S), S subset of U; Moebius inversion over subsets gives
c; every point of {0,1,⊥}^n is some Y^{U,w}.) So |c_{U,w}| <= 2^{|U|} sup|f|. If f is a sum of functions g_1, g_2, ... each
depending on at most k coordinates, then each g_i expands with sets U inside its own coordinate set, so by uniqueness
c_{U,w} = 0 for |U| > k. The number of pairs (U, w) with |U| <= k is Sum_{i <= k} C(n,i) 2^i <= 2(2n)^k, so
Sum |c_{U,w}| <= 2^k * 2(2n)^k <= (8n)^k for |f| <= 1. Each product Prod_{s in U} 1[Y_s = w_s] is a {0,1}-valued function of at
most k coordinates, and the term U = {} cancels in the difference. By Theorem 1,
|E f(Y(x)) - E f(Y(y))| <= (8n)^k exp(-n^{1/(7k)}). With N = n^{1/(56k)} >= (log n)^{50/56}: n^{1/(7k)} - n^{1/(8k)} =
N^7 (N - 1) >= (log n)^6 >= k log(8n) for large n. So the difference is at most exp(-n^{1/(8k)}). []

*Corollary 2.* Let x, y be as in Theorem 1 and tau >= exp(-n^{1/(7k)}). The oracle that answers every query f with
E f(Y(y)) is admissible for x and for y. So the algorithm behaves identically on x and y and cannot output each of them with
probability >= 2/3. Hence tau < exp(-n^{1/(7k)}). (a) is k = 2 (admissible for n >= n_0(q)). (b): if
k <= log n/(50 log log n) and tau = exp(-(log n)^A), then (log n)^A > n^{1/(7k)}, i.e. k > log n/(7A log log n).
(c): if k <= log n/(50 log log n), Theorem 1' gives exp(-(log n)^A) <= exp(-n^{1/(8k)}), i.e. k >= log n/(8A log log n). []

*Remark 2'.* (Here r denotes the size of the queries.) A size-r query g(Y_{t_1}, ..., Y_{t_r}) is the combination
Sum_w g(w) 1[(Y_{t_1}, ..., Y_{t_r}) = w] of 3^r indicators. With N_T = ceil(9^r tau^{-2}(r log(3n) + 3)) traces,
Hoeffding's inequality and a union bound over the at most (3n)^r indicators give all their expectations within tau/3^r
simultaneously, with probability >= 1 - 2(3n)^r exp(-2 N_T tau^2 9^{-r}) >= 0.99; then every size-r query is answered within
tau, also adaptively. So a size-r SQ algorithm with tolerance tau gives an estimator from N_T traces with success probability
>= 0.65. QLB (Theorem 1.1 there, valid for every fixed success probability) gives N_T >= n^{c log log n} for every
c < 1/(4 log 2) and large n; hence tau <= 3^r (r log(3n) + 4)^{1/2} n^{-(c/2) log log n}, which is n^{-omega(1)} for r = 2.
This uses the unrefereed QLB. []

## 5. The unrestricted problem: an obstruction for the lower bound, and where the cube sits in the upper bound

### 5.1 Proof of Proposition 3

Let F(z) = Sum_a f(a) z^a and G(z) = Sum_a g(a) z^a (Laurent polynomials with coefficients in {0,1}) and
(theta F)(z) = Sum_a a f(a) z^a. Then

    Sum_D z^D Sum_a f(a) f(a+D) = F(z) F(1/z),     Sum_D z^D Sum_a a f(a) f(a+D) = (theta F)(1/z) F(z),

since both sides are Sum_{a,b} f(a) f(b) z^{b-a} (times a in the second case). Suppose that, for every D, the two moments of f
and of g agree. Then F(z)F(1/z) = G(z)G(1/z) and (theta F)(1/z)F(z) = (theta G)(1/z)G(z) as Laurent polynomials. On the unit
circle z = e^{i phi} the coefficients are real, so F(1/z) is the complex conjugate of F(z) and (theta F)(1/z) that of
(theta F)(z) = -i (d/d phi) F(e^{i phi}). Hence |F| = |G| on the circle. If F = 0 then G = 0 and f = g = 0. Otherwise F has
finitely many zeros on the circle; on an open arc J without zeros write F = rho e^{i psi}, G = rho e^{i psi_G} with smooth
real rho > 0, psi, psi_G. Then (theta F)(e^{i phi}) = (rho psi' - i rho') e^{i psi}, so
conj(theta F) F = rho^2 psi' + i rho rho', and the second identity gives psi' = psi_G' on J. So F/G is a constant kappa of
modulus 1 on J; F - kappa G is a Laurent polynomial vanishing on an arc, hence F = kappa G. Taking a with g(a) = 1 gives
kappa = f(a) in {0,1}, so kappa = 1 and f = g, a contradiction. []

### 5.2 What Proposition 3 says about lower-bound constructions of QLB type (heuristic; not a claim)

In QLB a word of the next scale is cut into windows; inside a window the old words of a short motif have types tau sigma_c
(sigma the Thue–Morse signs, c the offset), the other old words are of type +, and the position of the motif inside the
window is hidden by a random shift Y (pairs of runs of k and k+1 copies with a random order). Expanding the likelihood ratio,
the difference of the two words keeps only the terms that are odd in the type of the root (exactly the expansion of
Section 4.5). A term in which an odd vertex has one active child is killed by the shift; the surviving terms have at least two
active children at every odd vertex, hence at least 2^b old scores after b scales, and log T gains only an additive amount
per step: d -> d + (b-1)/4 while log N is multiplied by 2^b. A lower bound of order (log n)^{1+c} would need surviving terms
with at least three active children at every odd vertex (3^b old scores per factor 2^b of log N gives exponent log_2 3).

The odd terms with exactly two active children at offsets xi and xi + D (D != 0) are, after summing the two places of the
signed factor, n^+(xi) n^+(xi+D) - n^-(xi) n^-(xi+D), where n^tau = 1_{B^tau} is the indicator of the negative places
B^tau = {c : tau sigma_c = -1}. After averaging over the shift Y (a smooth law of width W much larger than the motif), such a
term is negligible only if the function xi -> n^+(xi)n^+(xi+D) - n^-(xi)n^-(xi+D) has vanishing moments of high order. By
Proposition 3 (with f = 1_{B^+}, g = 1_{B^-}) already the moments of orders 0 and 1 cannot vanish for all D. For the
antisymmetric Thue–Morse block of odd order (sigma_{L-1-c} = -sigma_c) the zeroth moments do vanish for all D, because B^- is
the reflection of B^+ (homometric sets); but the first moment at D = 1 equals -L sigma_0/2 != 0 (write the term as
-(sigma(xi) + sigma(xi+D))/2 + g_D(xi)/2 with g_D(xi) = sigma(xi)(1 - chi(xi+D)) + (1 - chi(xi)) sigma(xi+D); for D = 1,
g_1 has the two values sigma_{L-1} at L-1 and sigma_0 at -1). Checked for L = 2^s, s <= 6, by `/tmp/n203ord/bnd.py`: for odd
s all zeroth moments vanish and D = 1 is never among the shifts with vanishing first moment. Even this zeroth-order cancellation gains nothing in QLB's setting: two forced siblings share
the global offset V and the product of two zero-mean factors need not have zero mean; only the independent parts H_I of the
offsets (spread sqrt(t_j), t_j = N^eps) smooth it, which gains N^{-eps+o(eps)} per pair.

Two further observations, both about the geometry of hiding: a gadget that hides a shift by one copy of a word w (a pair of
runs w^k, w^{k+1}) has length about |w|^2, since the trace lengths of w^k and w^{k+1} must overlap; so the blur produced
by gadgets is always much smaller than their length. Therefore the old words of one motif are either adjacent (rigid motif,
one common hidden shift) or separated by gadgets (then the observer knows which one is which). This is why the rigid motif
with one hidden shift seems forced, and Proposition 3 then rules out ternary forced trees. A lower bound (log n)^{1+c} needs a
different source of hidden randomness.

### 5.3 Upper bound: where the exponent 3 sits in UB1 (analysis only)

In UB1 the cost B_j of stage j grows by the factor 8 per stage while the scale a_j is squared (a_{j+1} ~ q a_j^2, forced by
the parabola eta >= phi^2/(2p) of the retention disc near 1). The 8 appears three times and consistently: (i) the phase test
compares products of 2, 3 or 4 Fourier values with tolerance e^{-6B}, and the Gaussian mask costs e^{1.203B}, which gives
B_{j+1} = 8B_j with margins 0.49B and 0.26B; (ii) each stage makes up to 4 copies of the old probe; (iii) the masks of level h
need damping R_h proportional to the number 4^{b-h} of their copies, against t_h proportional to 2^{b-h}, and the final cost
is Sum_h 4^{b-h} (R_h/t_h) B_h, where every level contributes 8^b. So lowering the growth of B alone (say to 7.21 + o(1) by
removing the margins) changes nothing: the masks still cost 8^b = (log n)^3. An exponent below 3 needs at the same time fewer
copies per stage (bispectrum only, 3 copies), R_h/t_h = O(1), and a smaller growth of B; with growth lambda and m copies the
exponent would be log_2 max(lambda, m). This is a re-engineering of the whole manuscript and was not attempted.

Theorems 1 and 1' give a bound in the opposite direction for this kind of algorithm. The final test of UB1 is
T(U) = n^{-A}(1+varsigma)^{-2K} Sum_{s_1 < ... < s_k} lambda_0^{s_1} Prod_e lambda_e^{s_{e+1}-s_e-1} Prod_e chi_e(U_{s_e}), a
function of the trace U with |T| <= 1 that is a sum of functions of k coordinates, k = O(8^b) = (log n)^{3+o(1)} (text of UB1,
end of the proof). By Theorem 1', a bounded test of degree k <= log n /(50 log log n) can only reach a gap
exp(-n^{1/(8k)}) <= exp(-(log n)^6) on our pair; so a test of this kind with a quasipolynomial gap exp(-(log n)^A) needs
degree k >= c log n /(A log log n). The degree (log n)^{3+o(1)} of UB1 and this lower bound are far apart.

## 6. Bearing on the question of the sheet, and what stays open

The question asks for the growth of T(n) for all estimators, at fixed q. This report does not change the known range
c (log n)(log log n) <= log T(n) <= C (log n)^3 (log log n)^6.

Theorems 1 and 1' concern the estimators that see the traces only through averages of bounded functions of at most k
coordinates of the trace (size-k statistical queries; the coordinates may be far apart), or of bounded functions of degree
at most k. Several known algorithms are of this kind: the mean-based ones (k = 1), and those of Burudgunte–Valiant–Wang and
UB1 (degree polylog n; (log n)^{3+o(1)} in UB1). For them:
- with k fixed, the precision needed is exp(-n^{c/k}), so such estimators need exponentially many traces (in the usual
  translation tolerance tau <-> about tau^{-2} traces);
- a quasipolynomial estimator of this kind (precision exp(-(log n)^A)) must use statistics of size or degree at least about
  log n /(8A log log n); UB1 uses degree (log n)^{3+o(1)}.
The hard pairs are the hierarchical words of QLB type on b = ceil(log_2(k+1)) scales, without hiding gadgets: the deletion
channel itself hides the shifts. So the obstacle that QLB turns into n^{c log log n} for all estimators is exponentially
strong for statistics of bounded size.

For the unrestricted lower bound, Proposition 3 explains why constructions with rigid motifs and one hidden shift give binary
forced trees, hence log T(n) of order (log n)(log log n) only (Section 5.2). For the upper bound, Section 5.3 shows that the
exponent 3 of UB1 is built in three times; lowering it needs a new mechanism in several places at once.

Open: (1) the order of log T(n) (unchanged); (2) the right tolerance for size-k statistical queries: is it exp(-n^{Theta(1/k)})?
No size-2 algorithm better than the mean-based exp(-n^{1/3}) seems to be known; (3) the least degree d(n) of a bounded test
statistic of one trace that separates every pair of words with a quasipolynomial gap: Theorem 1' and UB1 give
c log n/log log n <= d(n) <= (log n)^{3+o(1)}; the analogous least size of queries for statistical-query algorithms is at
least c log n/log log n.

## 7. Literature

Read (December 2026; copies in /tmp, not in the repository):
- X. Chen, A. De, C. H. Lee, R. A. Servedio, *Trace reconstruction from local statistical queries*, APPROX/RANDOM 2024,
  LIPIcs 317, 52:1–52:24, doi 10.4230/LIPIcs.APPROX/RANDOM.2024.52; arXiv:2407.11177 v1 (15 July 2024), full text read.
  Section 1.3 ("Future work") defines size-s statistical queries and states: "Even the following goal appears to be quite
  challenging: Show that any SQ algorithm for the worst-case trace reconstruction problem that makes only size-2 queries
  must have tolerance tau = 1/n^{omega(1)}. We believe that this is an interesting target problem for future work."
  Their Theorem 23 / Claim 24 treat l-juntas (not necessarily local) only for the average case (bound O(l/sqrt n)).
- A. Burudgunte, P. Valiant, H. Wang, *Quasipolynomial trace reconstruction*, arXiv:2607.04073 v1: Section 1 recalls the local
  SQ lower bound and says that their algorithm "only queries polylog(n) bits in the trace, these bits could be anywhere, and
  not consecutive". No size-s lower bound.
- QLB (manuscript of September 2026, DOI 10.83295/x4x9-capg): cites the local SQ paper only as a "tolerance oracle for
  functions of contiguous blocks"; no statement on size-s queries. Its Section 7 (expansion (7.6)–(7.7), singleton smoothing,
  forced binary subtree) is the model for Section 4.5.
- UB1 (manuscript of October 2026, DOI 10.83295/argy-99np): no discussion of statistical queries (text searched).
- F. Nazarov, Y. Peres (STOC 2017) and A. De, R. O'Donnell, R. A. Servedio (STOC 2017; Ann. Appl. Probab. 2019): mean-based
  algorithms need exp(Omega(n^{1/3})) — this is the case k = 1 of Theorem 1.
Searched: arXiv listing "trace reconstruction" (newest first, up to December 2026; nothing on the worst-case problem after the
three manuscripts of September/October 2026), web search "trace reconstruction statistical query lower bound size-2 queries
junta non-local 2025 2026" (only the local SQ paper and the 2026 preprints; nothing on size-s lower bounds), DataCite records
of the 2026 manuscripts.

Verdicts:
- Theorem 1 for k >= 2, Theorem 1' and Corollary 2: NEW AS FAR AS WE CAN TELL. They settle the goal of Chen–De–Lee–Servedio
  in a strong form (exp(-n^{1/14}) instead of n^{-omega(1)} for size 2), and they extend to bounded low-degree statistics
  without any locality or size condition.
- Theorem 1 for k = 1: KNOWN (Nazarov–Peres; De–O'Donnell–Servedio); the proof here is different (vanishing moments instead
  of polynomials small on an arc).
- Remark 2': an immediate consequence of QLB; not stated there; we found it nowhere else.
- Proposition 3: elementary; it is the classical phase argument for homometric sets with an extra condition on first moments.
  We found no statement of this form; we do not claim substance.
- Lemma 4.4 (pigeonhole for {-1,0,1} sequences with s vanishing moments and length O(s^2 log s)): standard; compare
  P. Borwein, T. Erdelyi, G. Kos, *Littlewood-type problems on [0,1]*, Proc. London Math. Soc. (3) 79 (1999), 22–46.

Credit for the method: the cancellation along a tree of scales with sign patterns of vanishing moments, the parity expansion
and the forced binary tree are taken from QLB, Sections 5–7; the use of the channel's own random shifts and of smooth position
laws goes back to the mean-based lower bounds. New here: the reduction of a k-junta of the trace to positions with
negative binomial increments, the clusters of trace positions and their shift by whole words, and the finite-difference
estimates that make this work without hiding gadgets and without a surrogate space.

## 8. Steps an auditor should attack hardest

1. Lemma 4.10 (shift): that the class, the bad event and the value Xi are invariant; the role of positive weights in (iii);
   that every point of the cluster stays inside I; that outside points never share a word of scale j-1 with the cluster.
2. Lemma 4.11: that the evaluation points z_l are pairwise different over all (I, rho, l), so that their sum is bounded by a
   full ell^1 norm; the interchange with the sum over a_+ in case (R1); the case (R2) with the tail factor Phi_h.
3. Lemma 4.7 and Section 4.5: the definition of active children, that the active child of a singleton is signed, and that no
   other factor contains the offset of a child of the singleton's vertex.
4. Lemma 4.9: the virtual start cannot lie in C outside B, and the case of the virtual end.
5. Lemma 4.2(c) (ell^1 bound through a convolution of i unimodal pieces; needs i <= m) and Lemma 4.3.
6. Section 4.7: admissibility of the parameters, and the final simplification to exp(-n^{1/(7k)}).

## 9. Proposed text for the sheet (LaTeX)

```latex
\subsection*{A restricted class: statistics of bounded size}
A function of the trace has \emph{size at most $k$} if it depends on at most $k$ coordinates of the trace (padded by a
blank symbol, or by zeros), at arbitrary positions. Chen, De, Lee and Servedio \cite{CDLS} proved that statistical-query
algorithms whose queries depend on blocks of $\widetilde O(n^{1/5})$ \emph{consecutive} coordinates need tolerance
$\exp(-\widetilde\Omega(n^{1/5}))$, and they asked to show that queries of size $2$ (two arbitrary coordinates) need
tolerance $n^{-\omega(1)}$ \cite[Section~1.3]{CDLS}.

\begin{theorem*}
For every $q\in(0,1)$ there is $n_0(q)$ such that for all $n\ge n_0(q)$ and $1\le k\le \log n/(50\log\log n)$ there are words
$x\ne y$ in $\{0,1\}^n$ with $|\E f(Y(x))-\E f(Y(y))|\le\exp(-n^{1/(7k)})$ for every function $f$ of size at most $k$ of the
padded trace $Y$, with values in $[-1,1]$, and $|\E f(Y(x))-\E f(Y(y))|\le\exp(-n^{1/(8k)})$ for every $[-1,1]$-valued
sum $f$ of functions of at most $k$ coordinates each (for instance a bounded polynomial of degree at most $k$ in the letters
of the trace). Consequently, statistical-query algorithms with queries of size $k$ need tolerance below $\exp(-n^{1/(7k)})$;
for $k=2$ below $\exp(-n^{1/14})$; a statistical-query algorithm with tolerance $\exp(-(\log n)^A)$ must use queries of size
at least $\min(\log n/(7A\log\log n),\log n/(50\log\log n))$; and a bounded test statistic of one trace that separates all
pairs with gap $\exp(-(\log n)^A)$ must have degree at least $\min(\log n/(8A\log\log n),\log n/(50\log\log n))$.
The final test of \cite{UB1} has degree $(\log n)^{3+o(1)}$.
\end{theorem*}

\noindent\emph{Idea of the proof.} A function of $k$ coordinates of the trace is an average, over the positions in $x$ of $k$
retained letters, of a function of $k$ letters of $x$; these positions form a random walk with negative binomial steps that
does not depend on $x$. The words are built on $b=\lceil\log_2(k+1)\rceil$ scales: a word of scale $j$ consists of a long run
of plus-words of scale $j-1$, a short motif of plus- and minus-words with a sign pattern that has many vanishing moments, and
another long run. Expanding products of letters along this tree, as in \cite{QLB}, every term that distinguishes $x$ from
$y$ and involves fewer than $2^b$ letters contains a vertex with one signed child. Shifting the cluster of trace positions
around that child by whole words changes only the sign factor, the conditional weight of the cluster is a product of two
negative binomial factors, and the vanishing moments give the bound. No hiding gadgets are needed: the channel's own
randomness hides the shifts. For $k=1$ this is the known bound for mean-based algorithms \cite{NP,DOS}.

\noindent\emph{Status.} Complete proof in \texttt{targets/trace-reconstruction-order/constructor\_A.md} (not yet audited).
It does not use the unrefereed manuscripts. New as far as we can tell for $k\ge2$. (The weaker statement that size-$2$ queries
need tolerance $n^{-\omega(1)}$ also follows from the lower bound of \cite{QLB} by simulating the oracle with traces.)

\noindent\emph{What remains open here.} Whether the tolerance $\exp(-n^{\Theta(1/k)})$ is the right order for size-$k$
queries, and the least size of the queries of a quasipolynomial statistical-query algorithm (between $\log n/\log\log n$ and
$(\log n)^{3+o(1)}$, the latter by \cite{UB1}).
```

Bibliography entry to update: \bibitem{CDLS} X.~Chen, A.~De, C.~H.~Lee, R.~A.~Servedio, \emph{Trace reconstruction from local
statistical queries}, Approximation, Randomization, and Combinatorial Optimization (APPROX/RANDOM 2024), LIPIcs 317, Schloss
Dagstuhl, 2024, 52:1--52:24, doi 10.4230/LIPIcs.APPROX/RANDOM.2024.52; arXiv:2407.11177.

## Errata after the audit (22 December 2026, 09:01 PT)

Audited text: everything above this line (md5 53b751402e1bcd5a3c87364a9fe8fcd6). No proof changes.

- **E1 (Lemma 4.9, first sentence).** Add the hypothesis c_V(a) in [0,L): "If a is in the class with c_V(a) in [0,L), a not in B, then 0 is not in C." The
  other configurations contribute 0 to (4.2), because sigma(c_V(a)) = 0; the text says so only after the lemma.
- **E2 (Lemma 4.7, the word "active").** A child counts as active only if its offset enters the chosen term, as defined in Section 4.5. If "active" is read as
  "contains a T-point", the lemma is false: `blind_reconstruction_A.md`, Section 3.3, has an example with b = 2 and |T| = 3. The same holds for hint 3 in
  `blind_hints_A.md`, where the definition is missing.
- **E3 (range of k).** The hostile audit confirms k <= log n/(50 log log n), the blind reconstruction k <= log n/(100 log log n). The sheet uses the second range.
- **E4 (literature; Status list, Sections 5.3 and 6).** The known upper bound is now log T(n) <= C_q (log n)^3 (`catalog/recheck/deep_check_N203_C.md`). By
  Theorem 2.2 of the third manuscript (DOI 10.83295/wutv-gb4e), for every pair of words a product of at most C(log n)^2 letters of the trace at fixed places
  separates them by more than exp(-(log n)^{3+o(1)}). So (log n)^{3+o(1)} can be replaced by C(log n)^2 as upper bound for the least size and the least degree.
- **E5 (Section 9).** The proposed text is replaced by the text on the sheet (fixes S1-S5 in `audit_hostile_A.md`).
