Curated by Paata Ivanisvili

# N203, order of log T(n) for fixed deletion probability: statistics of bounded size (constructor A)

Work on 22 December 2026, 04:40–05:15 PT (first attempt, ended by a technical error) and from 05:15 PT. Sketch and the
history of the ideas: `SKETCH.md`. Statements for a blind reconstruction: `blind_statements_A.md`.

**Status: PARTIAL (restricted class of algorithms) + OBSTRUCTION (one method for the unrestricted lower bound).**
For unrestricted estimators nothing new is proved: the order of log T(n) for fixed q stays between c (log n)(log log n)
(manuscript QLB) and C (log n)^3 (log log n)^6 (manuscript UB1). New are:

- **Theorem 1.** For fixed q and every k up to c_0 log n / log log n there are two different words of length n whose trace
  laws give values within exp(-n^{1/(7k)}) for every bounded function of at most k coordinates of the (padded) trace. The
  k coordinates may be anywhere in the trace; they need not be consecutive.
- **Corollary 2.** Statistical-query algorithms with queries of size k must use tolerance below exp(-n^{1/(7k)}); in
  particular size-2 queries need tolerance at most exp(-n^{1/14}). This settles, in a strong form, the "concrete first
  goal" stated as open by Chen, De, Lee and Servedio (RANDOM 2024, Section 1.3: show that size-2 queries need tolerance
  n^{-omega(1)}). Also: an algorithm of this kind with tolerance exp(-(log n)^A) needs queries of size at least about
  log n /(7A log log n). The algorithms of Burudgunte–Valiant–Wang and of UB1 use queries of size polylog(n), with
  exponent 3 + o(1) in UB1.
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
side is at most exp(-c_q k^{-1/3} n^{1/(3(2^b-1))} (log n)^{-2/3} + C k log(2k+2) + 2 log n + 1) for all n >= 16 for which
the parameters of Section 4.7 are admissible. For k = 1 this is exp(-c_q n^{1/3} (log n)^{-2/3} + O(log n)).

### Corollary 2 [proved]
Let n >= n_0(q) and 1 <= k <= log n /(50 log log n). Every size-k SQ algorithm for worst-case trace reconstruction on
{0,1}^n uses some tolerance tau < exp(-n^{1/(7k)}). In particular:
(a) size-2 SQ algorithms need tau < exp(-n^{1/14});
(b) a size-k SQ algorithm with tolerance exp(-(log n)^A), A >= 1, has k > min(log n /(7A log log n), log n /(50 log log n)).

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

