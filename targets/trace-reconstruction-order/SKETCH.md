Curated by Paata Ivanisvili

# SKETCH — N203, order of log T(n) for fixed deletion probability

Started 04:40 PT, 22 December 2026. This file is updated as the work goes on; the newest part is at the end.

Goal of the task: narrow the gap c(log n)(log log n) <= log T(n) <= C_q (log n)^3 (log log n)^6 by a power of log n:
(a) an upper bound with exponent 2 or 2 + o(1), or (b) a lower bound (log n)^{1+c}.

## 0. Literature after October 2026 (04:45 PT)

- arXiv (newest first, queries "trace reconstruction", "deletion channel", "insertion-deletion reconstruction",
  "separating words", "k-deck"): nothing on the worst-case problem after the three manuscripts of September/October 2026.
  New and relevant only indirectly: arXiv:2612.21244 (superpolylogarithmic lower bound for separating words, 13 Dec 2026),
  arXiv:2612.13417 (separating words with O(n^{1/4+o(1)}) states, 8 Dec 2026), arXiv:2610.41110 (deck reconstruction for
  restricted classes). To be looked at for (b) and for the deck connection, not for the order of log T(n).
- DataCite: the two upper-bound manuscripts (DOIs 10.83295/argy-99np, 10.83295/wutv-gb4e, records of 31 Oct 2026) and BVW.
  Nothing else.
- Web: a manuscript version of Burudgunte–Valiant–Wang of 2 November 2026 is mentioned on a formalization site; the
  statement is the same (exp(p^{-7/3}(log n)^c)). A seminar abstract (23 Oct 2026) calls n^{log log n} "almost matching".
- Verdict: the gap on the sheet is the current state.

## 1. Where the cube comes from in UB1 (read 04:45–05:05 PT)

Notation of UB1: stage j has a probe (a k-point correlation of bits of one trace, latest anchor at the first difference d)
whose difference generating function H_j satisfies |H_j(e^{-a_j+iθ})| >= e^{-B_j} for some |θ| <= 5a_j.

- Scale step: a_{j+1} ≈ q a_j^2. Reason: the new probe multiplies 2-4 copies of the old one with phases e^{iθ_s m_s},
  |θ_s| up to 10^4 a_j (the old pivot only carries information on an arc of angular size ≈ a_j of the unit circle,
  by the Poisson kernel). A statistic of the trace can only use generating-function values in the retention disc
  |w - q| <= p, which near w = 1 is the parabola η >= φ^2/(2p) (η = radial damping, φ = angle). So phases of size a_j
  need damping of size a_j^2 on the gaps. This is the CLT: a window of length L is blurred by √L.
  Hence log(1/a_j) doubles at each step, and there are b ≈ log_2(log n) steps.
- Cost step: B_{j+1} = 8 B_j. Here 8 ≈ 6 + 1.2 + margin:
  * 6: in the phase test all products of 2, 3 or 4 Fourier values agree up to Λ = e^{-6B}. The 4-products of the chain
    d_j - d_{j-1} contain two reference pairs, each with deficit <= R = G/M, where G <= 1.003 is the Poisson-averaged
    deficit and M ≈ 0.21–0.42 is the minimal weight of a vertex cover (Cauchy weights). So 2R can be up to ≈ 5–6.
  * 1.2: the Gaussian mask of width σ = (2.4B)^{1/2}/t must be written as a superposition of e^{(-t+iω)Y}; the tilt
    costs e^{t^2σ^2/2r}·(...) <= e^{1.203B}. The width is forced by the spread of the next pivot angle (weight f(u)).
- The final interpolation (masks expanded by their compact Fourier representations) costs again
  Σ_h 4^{b-h}·(R_h/t_h)·B_h = 8^b·poly(b): 4 copies per step, times R/t = 2 per level (R_h must absorb the phases of up
  to 4^{b-h} overlapping masks), times the growth of B.
- So log T ≈ B_b ≈ 8^b = (log n)^{log_2 8} = (log n)^3. In the companion UB2 the factor is 7.98 (exponent 2.997).

Heuristic consequence: for this whole paradigm the exponent is log_2(cost factor per squaring of the scale). The scale
squaring is forced by the parabola. The cost factor is at least the order r of the invariant that is needed
(power spectrum r = 2, bispectrum r = 3), because each Fourier value may have deficit ≈ 1 (|F|, |G| ≈ e^{-E} on the
whole arc). So the method cannot give less than (log n)^{1} and gives (log n)^{log_2 3} ≈ (log n)^{1.585} at best if
bispectra always suffice and nothing else is lost; the present losses (cover weight M < 1/2, the 4-product chain,
the tilt) give 8.

Mirror image in the lower bound QLB: one step of depth b doubles log N b times and multiplies the number of factors of
the old score by 2^b (forced binary subtree: every odd vertex has at least 2 active children). So the cost per doubling
is exactly 2, and the gain is only additive (N^{-1/4} per level from the shared displacement of two siblings), which
gives d ≈ c·log log n. A lower bound (log n)^{1+c} would need a construction in which every odd vertex needs at least 3
active children per doubling of log N (bispectrum-hard pairs at every scale): cost per doubling 3 would give
log T ≈ (log n)^{log_2 3}.

## 2. Plan (05:05 PT)

1. Read QLB Sections 5–7 to see exactly why two active children survive (2-point correlation of the sign pattern under a
   shared displacement V and independent displacements H_u), and whether a sign pattern can be chosen whose shared
   2-point terms also cancel (then at least 3 children per odd vertex).
2. In parallel: can the per-step cost of UB1 be lowered below 8 (bispectrum chain with deficit sum 3 + o(1); tilt o(1))?
   Even a factor 6 would give exponent log_2 6 = 2.58 < 3, a power improvement.
3. At least one idea in the opposite direction (could log T be (log n)^{1+o(1)}?).

## 3. Restart after the technical error (05:15 PT); new instruction of 05:11 PT

New aim of the coordinator: any strict improvement with a complete proof (first the lower bound, or the exponent 3),
or a clean conditional statement, or a new result for a restricted class of algorithms (mean-based, k-mer based).

### 3.1 Lower bound: why QLB gains only an additive constant per step, and a first obstruction (05:15–05:30 PT)

QLB, Section 7 (read in /tmp/n203/lb.txt): at an odd vertex the two forced active children carry one factor sigma and one
factor chi of the same displacement Y_I. Summing the two expansion roles, the odd two-child term is, up to singletons,
  sigma(xi)(1-chi(xi+D)) + (1-chi(xi))sigma(xi+D),  D = h'-h in (-L,L) \ {0}.
For a ternary forced tree (which would give (log n)^{log_2 3}) these terms must vanish after smoothing in Y_I.
- For odd s (antisymmetric Thue–Morse block, sigma_{L-1-a} = -sigma_a) the zeroth moment vanishes for every D: the two
  negativity sets are reflections of each other, hence homometric. (This is what /tmp/n203ord/bnd.py tested.)
- The first moment never vanishes for D = 1 (it equals -L sigma_0).
- General form (to be proved in constructor_A.md): two different finite 0/1 sequences f != g cannot have equal zeroth AND
  first weighted moments of all their pair products f(a)f(a+D), g(a)g(a+D). Proof idea: generating functions give
  F(z)F(1/z) = G(z)G(1/z) and (theta F)(1/z)F(z) = (theta G)(1/z)G(z); on |z| = 1 this forces the phases of F and G to have
  the same derivative, so F = cG, and c = 1.
- Even the zeroth-moment cancellation does not help: the two sibling factors at the parent share the global offset V,
  and the product of two zero-mean factors has no reason to have zero mean; only the independent parts H_I (spread
  sqrt(t_j), t_j = N^eps) smooth it. Gain per pair L^2/t_j = N^{-eps+o(eps)}: negligible.
- Geometry of hiding: a gadget (pair of runs w^k, w^{k+1}) has length about |w|^2 and blurs by one copy of w. So blur is
  always much smaller than the length of the gadget, and the relative positions of the elements of a motif are either
  rigid (no gadget between them) or known (gadgets between them). Rigid motifs + one hidden common shift is forced.
Conclusion: within compositions of QLB type the forced tree is binary and the gain per step is additive; an order
improvement of the lower bound needs a new hiding mechanism. Recorded as an obstruction (Prop. "rigid pairs").

### 3.2 Upper bound: where the exponent 3 sits (05:30 PT)
In UB1 the factor 8 appears three times and consistently: B grows by 8 per step; the final cost of the masks is
Sum_h 4^{b-h} (R_h/t_h) B_h with 4 = copies per step and R_h/t_h = 2^{b-h}; each level h contributes 8^b. So lowering
the growth of B alone (e.g. 8 -> 7.21 by cutting margins) changes nothing: the masks still cost 8^b. An exponent below 3
needs simultaneously fewer copies per step (3: bispectrum only), R_h/t_h = O(1), and a smaller growth of B. This is a
re-engineering of the whole manuscript; not attempted with complete proofs today.

### 3.3 New lead: restricted class "k-junta statistics" (05:30 PT)
Key observation: a k-junta of the trace at fixed positions s_1 < ... < s_k is E g(x_{pi(s_1)}, ..., x_{pi(s_k)}), where
pi(s) is the position in x of the s-th retained bit, and the law of pi does not depend on x. In a QLB-type composition
with depth b every odd likelihood term with fewer than 2^b leaves has a singleton odd vertex and is killed by smoothing.
So k-junta statistics with k < 2^b see only the smoothing error. To check: novelty (Chen–De–Lee–Servedio 2024 treat
local SQ = windows of consecutive bits; non-local k-juntas?), and a clean direct proof on genuine traces with single-bit
leaves (no surrogate space needed, since pi is independent of x).

## 4. Choice of the main target (05:45 PT): size-k statistical queries

Novelty (05:35–05:45 PT). Chen, De, Lee, Servedio, *Trace reconstruction from local statistical queries* (RANDOM 2024,
arXiv:2407.11177), Section 1.3, state as "a concrete first goal" which "appears to be quite challenging": show that any
SQ algorithm for worst-case trace reconstruction that makes only size-2 queries (2-juntas at arbitrary, not necessarily
consecutive, positions of the trace) must have tolerance n^{-omega(1)}. Burudgunte–Valiant–Wang (July 2026) recall that
their algorithm queries polylog(n) bits "anywhere". QLB cites CDLS but does not discuss size-s queries. Web search
(Dec 2026): no paper on size-s SQ lower bounds. Remark: QLB already implies the literal goal (size-s SQ with tolerance tau
gives O(s log n / tau^2) traces, so tau <= n^{-c log log n} polylog), but only with QLB's 42 pages and only n^{-omega(1)}.

**Main target.** For fixed q and every k: words x != y of length n such that every query depending on at most k
coordinates of the (padded) trace has |E_x f - E_y f| <= exp(-n^{c/k}) (for k <= c log n / log log n).
For k = 1 this is the mean-based bound exp(-n^{1/3-o(1)}) (De–O'Donnell–Servedio, Nazarov–Peres).
Consequence: an SQ algorithm with tolerance exp(-(log n)^A) needs queries of size >= c log n /(A log log n).

**Construction.** Single-bit leaves, depth b = ceil(log2(k+1)). Level-j word: K S_{j-1} copies of the plus-word of level
j-1, a motif of L words of types tau*sigma_m (sigma in {-1,0,1}^L, m-th word of type + if sigma_m = 0), then K S_{j-1}
copies again. S_j ~ 3K S_{j-1}^2, K ~ n^{1/(2^b-1)}. sigma has s vanishing moments; by pigeonhole on 0/1 sequences such
sigma exists with L ~ s^2 log s (elementary; replaces Borwein–Erdelyi–Kos).

**Proof skeleton.**
1. Junta of the trace at fixed positions = expectation over the retained positions r_{s_1} < ... < r_{s_k}, whose law is a
   random walk with negative binomial steps, independent of the word; padding gives a factor P(Bin(n-1-a,p) < c).
2. Expand the junta in monomials; expand each monomial of bits in the type rule (as QLB (7.6)-(7.7)): the difference of
   the two words is twice the sum of the odd chosen terms. Forced tree: an odd term with < 2^b points has a vertex with
   exactly one active child (singleton), whose factor is sigma(index).
3. Cluster shift: consecutive junta positions with trace gap < m_0 form clusters (deterministic). Shifting the cluster of
   the singleton by multiples of S_{j-1} changes only sigma(index). Its conditional weight is a product of two negative
   binomial pmfs (or a pmf and a binomial tail). Vanishing moments + Newton's formula + finite differences of negative
   binomial pmfs (ell^1 bound via convolution of i.i.d. unimodal pieces) give the error (C L S/sqrt(s m_0))^s.
4. Bad event: a cluster with x-span > 4k m_0/p: probability exp(-k m_0).

### 4.1 Details fixed (05:53 PT)
- Type rule checked by script (/tmp/n203ord/check_typerule.py, 30 random instances, b <= 3).
- The class sum needs only ell^1 norms: Newton gives |Sum sigma_c h(c)| <= |sigma|_1 C(L-2,s-1) Sum_l |Delta^s h(l)|; the
  points z = o_I - delta' + rho + lS are distinct over (I, rho, l), so the sum over them is a full ell^1 norm of
  Delta_S^s(u v); Leibniz + sum over the right neighbour give Sum_i C(s,i) |Delta^i nu_{m1}|_1 |Delta^{s-i} nu_{m2}|_1.
  ell^1 bound: nu_m = nu_{m_1} * ... * nu_{m_i}, unimodal pieces: |Delta_S nu|_1 = 2S max nu <= 2S C_p / sqrt(m/(2i)).
- Padding factor Phi(a) = P(Bin(n-1-a,p) <= c-1): Delta_1 Phi(a) = nu_c(n-1-a), so sup bounds follow.
- Parameters: b = ceil(log2(k+1)), K ~ n^{1/(2^b-1)}/9, m_0(j) = p K S_{j-1}^2/(16k), D_0 = 4k m_0/p <= K S_{j-1}^2/4,
  s ~ (K/k)^{1/3}/(A (log n)^{2/3}), L = ceil(16 s^2 log2(4s)). Error <= exp(C k log k + 2 log n - s).
- Result: |E_x f - E_y f| <= exp(-n^{1/(7k)}) for 1 <= k <= log n/(50 log log n), n >= n_0(q); for k = 1 the precise
  form is exp(-c n^{1/3} (log n)^{-2/3}).
- Secondary: Proposition "rigid pairs" (two distinct finite 0/1 sequences cannot have all pair products with equal zeroth
  and first moments), full proof via |F|^2 = |G|^2 and equal phase derivatives on the circle.
Now writing blind_statements_A.md and constructor_A.md.

### 4.2 Progress (06:01 PT)
- blind_statements_A.md written (Theorem 1, Corollary 2, Proposition 3; definitions of padded trace, size, size-k SQ).
- constructor_A.md: claims, ledger, idea, complete proofs of Theorem 1 and Corollary 2 (Sections 4.1–4.8) written.
  One fix made while re-reading: Lemma 4.10 needs c_V(a) in [0, L) (otherwise the summand is 0 anyway).
- Next: Section 5 (Proposition 3 and what it says about QLB-type constructions; where the cube sits in UB1), Sections 6–9
  (bearing on the question, literature, weakest steps, sheet text); then a hostile re-reading and MAIN_READY.txt.

### 4.4 Freeze (06:12 PT) and new task: unrestricted estimators, by 10:00 PT
constructor_A.md and blind_statements_A.md FROZEN (md5 53b75140..., ba3a149f...; list of changes since 06:06 in
MAIN_READY.txt). Later additions only in constructor_A2.md / blind_statements_A2.md.

Ideas for unrestricted estimators (06:15–06:40 PT):
1. All-motif words (no pure background, every child signed): then odd vertices need an odd number of signed children,
   so ternary forced trees (3^b leaves; would give exponent log_2 3). Fails at the boundaries: a finite motif has ends;
   near an end the two-child terms sigma(xi)(1-chi(xi+D)) come back, with coefficient about 1/W (density of the shift at
   the end), i.e. polynomially small only. Spacers of zeros between children do not help (the cluster must be blurred over
   a whole child period, which needs separation ~ period^2). Signed backgrounds (types sigma'_c independent of tau): the
   boundary terms become sigma(xi) sigma'(xi+D)(1-chi(xi+D)); for D = 1 a single point mass, never zero.
2. Channel randomness instead of gadgets (as in Theorem 1): fine for statistics of few coordinates, but an unrestricted
   estimator sees all letters; a surrogate that reveals cuts kills the channel shifts. So gadgets are needed (QLB).
3. Opposite direction: the method of compositions has a cap. Quantitative one-level fact: for a rigid motif pair and a
   binomial shift Bin(N,1/2), one- or two-point differences are >= c/N (Prop. 3 + discrete Taylor). In a tree of depth b
   with identical subtrees at the two forced children, the coefficient of a binary leaf set is >= prod_j (c/N_j)^{2^{b-j}}
   (independent shifts), so the chi^2 of the surrogate is >= N^{-d-O(b)}: the certified exponent grows by O(b) per step,
   d_final = O(log log n). Lemma: hiding one copy of a word of length m by a pair of runs needs runs of length >= c m^2 p/q.
Decision (06:40 PT): deliver an OBSTRUCTION (rigorous one-level theorem, hiding lemma, cap in the independent-shift model),
in constructor_A2.md.

### 4.5 Part 2 filed, note 3 on the main question (07:00–07:15 PT)
MAIN_READY_A2.txt filed (part 2 = OBSTRUCTION, worth recording; md5 constructor_A2.md 3e47ae20...). Decision message sent.
NOTE_A3.md: cost per squaring (QLB 2, UB1 8 = 4 copies x 2 mask damping), gamma = log_2(true cost) in [1,3]; missing lemmas;
restricted-class analogue (degree k: exp(-n^{c/k}) proved vs exp(-n^{C/sqrt k}) heuristic); reversal remark; the observation
that sum-1 pairs already link adjacent good frequencies, so UB1's quadruples only jump over runs of bad frequencies.
No theorem for unrestricted estimators.

### 4.3 First result filed (06:08 PT)
constructor_A.md complete (Sections 1–9), re-read as a referee (fixes: statement of Theorem 1 needs n >= 64 for
log_2(4s) <= 2 log n; Remark 2' renamed the query size r to avoid a clash with s). blind_hints_A.md written. MAIN_READY.txt
filed with md5s. Next (till 12:30): (a) try to push the restricted-class result further (larger k, or a matching upper
bound for size-k queries?); (b) return to the unrestricted lower bound with the new viewpoint (channel randomness as the
hidden shift instead of gadgets) — does it change the binary-tree obstruction?
