# Blind reconstruction 2 (level 1)

Level: **1** (only the original hypotheses and the claimed conclusions were used; the only file read besides this one is
`problems/N036-.../problem.tex`, for the definitions; nothing else in `targets/weak-boundedness/` was read).

Earlier session: timed out, nothing saved; this file restarts from scratch. Time budget: 90 minutes after 11:39.

## Setting (from problem.tex)
- mu Borel on R^2, mu(B(x,r)) <= r (d = 1). K symmetric (K(x,y) = K(y,x)), smooth CZ kernel of dimension 1.
- B_eps(E,F) := <T_eps chi_E, chi_F> = iint_{E x F, |x-y|>eps} K(x,y) dmu(x) dmu(y); every condition uniform in eps > 0.
- (W1): exists A >= 1, C: |B_eps(Q,Q)| <= C mu(AQ) for all squares Q.
- (W2)_a: exists A, C: |B_eps(aQ,Q)| <= C mu(AQ) and |B_eps(Q,aQ)| <= C mu(A aQ). For symmetric K the two left sides
  coincide, so (W2)_a <=> |B_eps(aQ,Q)| <= C mu(AQ).
- (W3), (W4)_a: the same with discs B.
- Claims to reconstruct: S' = (W1) & (W2)_a & not(W3) & not(W4)_a; R = (W2)_a & not(W1); R' = (W4)_a & not(W3);
  in R^2, d = 1, for every a > 1, with a smooth symmetric CZ kernel.

## Preliminary facts proved so far
**F1 (one scale costs at most C mu(E)).** For E, F Borel and r > 0, the pairs with r < |x-y| <= 2r contribute at most
C_K * mu(E) * sup_x mu(B(x,2r))/r <= 2 C_K mu(E). Hence |B_eps(E,F)| <= C mu(E) * (number of dyadic scales on which pairs
of E x F interact). Large values of |B(E,E)|/mu(AE) need many scales with coherent sign.

**F2 (single line: all four conditions are equivalent).** If mu = (1/2) H^1 on a line L, then for any CZ kernel
|B(J\I, I)| <= C |I| (1 + log(|J|/|I|)) for intervals I in J; cubes and discs cut L in intervals, aQ cuts L in the
concentric interval aI, the chord of aB contains the concentric interval of length a|I|, and mu(AE) is comparable to the
length of the relevant chord. So (W1) <=> (W2) <=> (W3) <=> (W4) on a line. Any construction must use 2-dimensional
geometry of supp mu.

**F3 (necessary structure for R and R').** B(aE,E) - B(E,E) = B(aE\E, E). At scale r only x in E with dist(x, dE) <= 2r
take part, so |B(aE\E,E)| <= C int_E (1 + log(l(E)/dist(x,dE))) dmu(x). For R / R' the sets E where B(E,E) is large must
carry a large part of their mass extremely close to their boundary, on both sides, interacting over many scales.

## Constructions

### S' (squares good, discs bad): reconstructed construction
Idea: a disc can run its boundary *between* two concentric circles along their whole length; a square side is straight
and runs between them only on short bits. Put a 1-D operator that is WBP-bounded on arcs but unbounded (paraproduct with a
non-BMO symbol) along the circles, and let the two circles carry complementary angular sets.

Configuration m (n = n_m levels, parameters M = M_m, L = 2 pi R, rho = r_n, delta), placed far apart:
- scales r_k = L M^{-k}, k = 1..n; symbols b_k(s) = cos(2 pi s / r_k) on the circle (arc-length coordinate s);
- S(s) = sum_k b_k(s), A = {S > 0};
- mu_m = c_0 * (push-forward of ds by s -> (R-delta) e^{is/R} for s in A and s -> (R+delta) e^{is/R} for s not in A);
  linear growth holds for c_0 small;
- K_m(x,y) = sum_k omega(d(s(x),s(y))/r_k) (b_k(s(x)) + b_k(s(y))) / r_k * eta((|x|-R)/r_k) eta((|y|-R)/r_k), with omega a
  bump on [1,2], eta = 1 on [-1,1], d the arc distance; K = sum_m K_m (disjoint supports). Smooth, symmetric, CZ with
  constants independent of m, n, M (each annular piece lives at |x-y| ~ r_k, |b_k| <= 1, |b_k'| <= C/r_k).
- On the two circles K equals the 1-D kernel k(s,t), so B(E,F) = c_0^2 <T g^F, g^E> with
  g^E(s) = chi_A(s) chi_E(x_in(s)) + chi_{A^c}(s) chi_E(x_out(s)), T = sum_k T_k.

Verified (sketch level, all bounds uniform in eps, n, M once n * C sqrt(R delta) <= rho):
1. WBP of every piece on arcs: |<T_k chi_I, chi_I>| <= C min(r_k, |I|^2/r_k) (b_k has mean zero over each period r_k; only
   the 2 r_k-neighbourhood of dI and the case r_k > |I| contribute). Summable over k, so all eps-truncations
   (= partial sums plus one partial piece) satisfy |<T_eps chi_I, chi_I>| <= C|I|.
2. For a square Q: g^Q = chi_W + e, W = union of <= 8 arcs (both levels inside Q), e supported on <= 8 bits of length
   <= C sqrt(R delta) (a straight line stays within delta of a circle of radius R for length <= C sqrt(R delta)).
   |<T chi_W, chi_W>| <= C|W| (item 1 + |k| <= C/|s-t| on disjoint arcs); |<T chi_W, e>| <= ||e||_1 * C n;
   |<T e, e>| <= C ||e||_1^2 / rho. If l(Q) < rho: |B| <= (C/rho) mu(Q)^2 <= C mu(Q). If l(Q) >= rho: 3Q contains an arc
   of length >= rho of the configuration, so mu(3Q) >= c rho >= c n ||e||_1. Hence (W1) with A = 3.
3. (W2)_a for squares, A = max(3,a): g^{aQ} = chi_{W'} + e', W in W', bits of Q lie inside W'; split
   <T chi_{W'}, chi_W> = <T chi_W, chi_W> + <T chi_{W' \ W}, chi_W> (both <= C|W'|), bit terms as in item 2.
4. Disc D = D(0,R): g^D = chi_A, g^{aD} = 1. Then <T 1, chi_A> = (c_omega + lambda) int S^+ ds and
   <T chi_A, chi_A> = 2 sum_k int_A b_k D_k, D_k(s) = int_A omega(|s-t|/r_k) dt / r_k. In base-M digits of s/L,
   b_k(s) = cos(2 pi d_{k+1}/M) + O(1/M) with i.i.d. digits, so S is a random walk with i.i.d. steps Y_k up to O(n/M);
   E S^+ ~ c sqrt(n), and each level gives E[Y_k G_k(S_{<k} + Y_k) F_k(S_{<k})] ~ c / sqrt(n) (association inequality +
   local CLT), total ~ c sqrt(n) L. Since mu(A'D) <= c_0 L for every A', (W3) and (W4)_a fail as n -> infinity.

**Item 4 made rigorous (12:25), no probability needed.** Take M >= 4 an integer, omega >= 0.
(a) T1 = (c_omega + lambda) S exactly, with c_omega = int omega(|u|) du and lambda = int omega(|u|) cos(2 pi u) du, so
    c_omega + lambda = 2 int_1^2 omega(u)(1 + cos 2 pi u) du > 0; and <T1, 1> = 0.
(b) Frequencies M^k (M >= 4) have only paired solutions of +-N_1 +-N_2 +-N_3 +-N_4 = 0 (top exponent must cancel since
    3 M^{K-1} < M^K), so (1/L) int S^2 = n/2, (1/L) int S^4 <= 3n^2/4, and by Hoelder
    (1/L) int |S| >= (n/2)^{3/2} / (3n^2/4)^{1/2} = sqrt(n/6). Hence <T1, chi_A> = (c_omega+lambda) int S^+ >=
    (c_omega+lambda)(L/2) sqrt(n/6).
(c) For symmetric T: <T chi_A, chi_A> - <T chi_{A^c}, chi_{A^c}> = <T1, chi_A - chi_{A^c}> = 2 <T1, chi_A>.
    So either <T chi_A, chi_A> >= <T1, chi_A> or <T chi_{A^c}, chi_{A^c}> <= -<T1, chi_A>. Put on the inner circle the
    set E in {A, A^c} that realizes this. Then for D = D(centre, R): |B(D,D)| = c_0^2 |<T chi_E, chi_E>| and
    |B(aD,D)| = c_0^2 |<T1, chi_E>| = c_0^2 <T1, chi_A> are both >= c c_0^2 L sqrt(n), while mu(A'D) <= A' R. So
    (W3) and (W4)_a fail for every A' as n -> infinity (take eps < 0.3 rho, so T_eps = T on the configuration).

**Remaining checks for S', done (12:30).**
- Bits: for a side on a line at distance h from the centre, the radial segments [R-delta, R+delta] e^{i theta} meeting
  it form <= 2 angle intervals of length |arccos(h/(R+delta)) - arccos(h/(R-delta))| <= C sqrt(delta/R), i.e. arcs of
  length <= C sqrt(R delta); <= 8 bits per square; U, V are <= 4 arcs each.
- Truncations: pieces live at |x-y| in [0.6 r_k, 2 r_k + 2 delta]; scales are M-separated, so T_eps (and T_{r,eps}) is a
  partial sum of whole pieces plus <= 2 partially truncated pieces, each bounded by C ||g||_1 on |f| <= 1. Item 1 gives
  absolute summability, so all bounds in items 2-3 hold uniformly in the truncation.
- Squares with l(Q) < 0.4 rho: B(Q,Q) = 0 (no piece acts below 0.6 rho); |B(aQ,Q)| <= (C/rho) mu(Q) mu(aQ) <= C mu(aQ).
- Several configurations: K_m have disjoint supports, so B = sum_m B_m and the bounds add. Linear growth: configurations of
  length L = 1 centred at (10^m, 0), c_0 <= 1/10.
- Kernel: C^infinity off the diagonal, |K| <= C/|x-y|, |grad K| <= C/|x-y|^2 (|x-y| >= c d(s(x),s(y)) on the support).

**Verdict for S': VALID** (independent reconstruction complete at the level written here).

### R' (balls): reduction found, key 1-D lemma missing
Same two-circle configuration, but the symbols are modulated so that T1 is orthogonal to the inner set:
b_k(s) = Y_k(s) theta(W_{k-1}(s)), Y_k = cos(2 pi s / r_k), W_j = sum_{i<=j} Y_i, theta odd, smooth, = sign outside
[-1/2, 1/2]; E = A = {W_n > 0}. (Smooth at scale r_k because W_{k-1} varies at scale r_{k-1} = M r_k.)
- Discs in general position cut the configuration like squares (arcs + bits): items 1-3 give (W4)_a for them.
- A disc whose boundary runs between the circles on a long arc I is nearly concentric of radius ~ R; then a D' contains
  the configuration up to bits, mu(A'D') ~ c_0 L, and (W4)_a for it reduces to sup_I |<T1, chi_{E cap I}>| <= C L.
  (Only one of D', aD' can have a long between-levels arc.)
- Failure of (W3) at D(centre, R) needs <T chi_E, chi_E> >> L.
Missing lemma (1-D): for the modulated paraproduct, (i) sup over arcs I of |int_{A cap I} T1| <= C L and
(ii) <T chi_A, chi_A> >= c sqrt(n) L. Heuristics: (i) by the sign-flip symmetry of the walk (exact 0 for I = whole circle;
for an arc at depth j the bias is O(j M^{-j} L)); (ii) each level contributes E[theta(W)(F_k(W)-1/2) g_k(W)] ~ sqrt(k)/n,
summing to ~ sqrt(n). Not proved; the digit/independence errors are not controlled yet.

**R' refinement (12:35).**
- Use Y_k = sin(2 pi s / r_k). The reflection s -> -s flips every Y_k, hence W_j -> -W_j, b_k -> b_k (theta odd), so T
  commutes with it and it maps A onto A^c (up to {W_n = 0}). Therefore <T1, chi_A> = <T1, 1>/2, and integrating by parts
  int b_k = O(L/M), so |<T1, chi_A>| <= C n L / M <= C L for M >= n: (W4)_a holds at the concentric disc without any
  probability. It also gives <T chi_A, chi_A> = <T chi_{A^c}, chi_{A^c}>.
- Exact probabilistic model: with an integer M and Lipschitz sigma, b_k = sigma(d_{k+1}/M) + O(1/M) in terms of the i.i.d.
  base-M digits of s/L. Taking omega with sum_m omega(v+m) = 1 (smooth, supported in [1,3]) makes the window average of
  the finer digits exactly uniform, so D_k(s) = c_omega F_k(W_{k-1}(s)) + O(n/M), F_k(m) = P(m + Z' + W' > 0).
- Then <T_k chi_A, chi_A> = 2 c_omega L E[theta(W_{k-1}) (F_k - 1/2) g_k](W_{k-1}) + O(nL/M), with
  g_k(m) = E[Z_k 1{m + Z_k + W' > 0}] >= 0 even, and theta (F_k - 1/2) >= 0 (the part with F_k replaced by 1/2 vanishes
  since theta g_k is odd). So every level contributes a nonnegative amount.
- (i) reduces to: for an M-adic arc at depth j with W_j = m, |sum_{k>j} E[theta(W_{k-1}) g_k(W_{k-1}) | W_j = m]|
  <= sum_k sup g_k * ||law(W_{k-1}) - reflected law||_TV <= C sum_k (n-k)^{-1/2} min(1, |m|/sqrt(k-j)) <= C (|m| + m^2/sqrt n)
  <= C j, giving |int_{A cap I} T1| <= C L sum_j j M^{1-j} <= C L.
Exact missing step for R': the two random-walk estimates used above, written with constants: the concentration bound
sup_x P(W' in [x, x+2]) <= C/sqrt(N), the reflection total-variation bound, and the matching lower bound
E[theta(W_{k-1})(F_k - 1/2) g_k] >= c sqrt(k)/n for k <= n/2 (local limit theorem for sums of sigma(d/M)). With these,
(W3) fails at the concentric disc and (W4)_a holds for every disc.

### R (cubes): not reconstructed; a plausible route in the Haar model (12:45)
- The circle trick is unavailable: a square side follows a straight line, so long "between-levels" structures are
  straight, and sub-squares at the same height select A cap I for every interval I with the tight normalization
  mu(A'Q) ~ |I|. This is the F6 model: (W2)_a <=> |S(K)| <= C|K| for all dyadic K (non-dyadic I by Whitney
  decomposition; squares containing both levels only need the WBP, automatic for Bloch beta), while
  <T chi_A, chi_A> = 2 X_{I_0} S(I_0) + 2 sum_K delta_K Delta_K |K|, Delta_K := (sigma_{K+} - sigma_{K-})/2.
- Any bounded tree process sigma with sigma := 0 below the bottom level gives e_K := sigma_K - avg(sigma_children) and
  S(K) = sigma_K |K| exactly; the CZ constraint is |e_K| <= |delta_K| (i.e. |beta_K| <= 1).
- Mean-reverting choice: delta_K ~ kappa n^{-1/2} (A's density martingale kept inside [1/4,3/4] by shrinking delta near
  the edges), sigma_{K+-} = (1 - gamma_K) sigma_K +- Delta_K with gamma_K = |delta_K|/C_sigma,
  Delta_K = sgn(delta_K) d_0 sqrt(gamma_K) while |sigma_K| <= C_sigma/2, and a final decay phase (Delta = 0) so that
  |sigma_leaf| <= |delta_leaf|. Then |sigma| <= C_sigma, (W2)_a holds, and
  <T chi_A, chi_A> ~ n * kappa n^{-1/2} * (kappa/C_sigma)^{1/2} n^{-1/4} ~ n^{1/4} (up to a log n loss from taking
  C_sigma ~ 1/log n so the decay always finishes before the density reaches the edges): (W1) fails.
- Smooth realization: b_k(s) = sum_{|J| = r_k} c_J sigma(frac(s/r_k)) 1_J(s) with sigma(0) = sigma(1) = 0 is Lipschitz at
  scale r_k for any coefficients |c_J| <= 1, so Haar-type coefficients are available in a smooth kernel (dyadic scales,
  grid-adapted smooth averages).
Exact missing step for R: (a) a complete construction of the tree data (A, sigma) satisfying |e_K| <= |delta_K| at every
node, including branches where the density approaches 0 or 1 and the bottom level; (b) transfer of the Haar identities
to the smooth grid-adapted kernel with error control; (c) the check of (W2)_a for all remaining squares (ends of the
levels, squares of side ~ delta) in the 2-D configuration. None of (a)-(c) is written.

## Still missing (level 1 snapshot, 11:39; superseded by the verdicts at the end)
- S': measure + kernel; verification of (W1), (W2)_a for all squares; failure of (W3), (W4)_a.
- R: measure + kernel; verification of (W2)_a; failure of (W1).
- R': measure + kernel; verification of (W4)_a; failure of (W3).

**F4 (local balance).** Small squares and small discs around a point see the same local structure. So every coherent
multi-scale contribution that is local (a line or strip in a direction where the kernel does not vanish, a self-similar
piece with nonzero per-level interaction) breaks (W1) and (W3) together. A cube/disc difference can only come from
how the boundary of a large set cuts supp mu. A useful fact: near a boundary point at scales below the size of the set,
a square looks like a half-plane with a horizontal or vertical edge (or a quadrant), while a disc looks like a
half-plane of *any* orientation; a disc can also cut a horizontal line in a short chord while being large.

**F5 (smoothness kills "parallel opposite-sign" structures).** If two pieces of supp mu are at distance h, then at scales
r >> h the kernel cannot tell them apart (|K(x,y)-K(x',y)| <= C h / r^2, summable over r >= h). Hence two parallel lines
or strips interact at scales >> h exactly like one strip with itself (same sign), and two exact lines in a zero
direction of the kernel interact by O(length) only. Log-size contributions need strips (1-dimensional only above a
bottom scale) along nonzero directions of the kernel, which F4 then forbids locally.

**F6 (obstruction to R in the two-level model).** Natural model for R: near the bottom side of Q, supp mu consists of
H^1 on A x {+delta} (inside Q) and A^c x {-delta} (outside), A a multi-scale subset of [0,1]. At scales >> delta all
pairings reduce to a 1-D symmetric CZ operator T on R. (W2) on squares containing both levels gives the WBP for T on
intervals, so by the T1 decomposition T = (bounded) + Pi_beta + Pi_beta^* with beta = T1 (|Haar coefficients of
beta| <= C, beta need not be BMO). (W2) on squares whose bottom side lies between the levels gives
S(I) := sum_{J in I} <beta,h_J><chi_A,h_J> = O(|I|) for every dyadic I. Failure of (W1) needs
sum_J <beta,h_J><chi_A>_J <chi_A,h_J> >> 1. Writing <chi_A>_J as a martingale with increments +-delta_K gives
sum_J (...) = <chi_A>_{I_0} S(I_0) + sum_K delta_K (S(K_+) - S(K_-)); with sigma_K := S(K)/|K| bounded, sigma is a bounded
(almost) martingale on the tree, so by Cauchy-Schwarz and the square-function bound the sum is
<= (sum_K delta_K^2 |K|)^{1/2} (sum_K (sigma_{K+}-sigma_{K-})^2 |K|)^{1/2} + O(1) = O(1). So in this model (W2) implies
(W1): R cannot be realized this way (heuristic, Haar model; smooth version not written out).
**CORRECTION (12:45): the last step of F6 is wrong.** sigma is not a martingale: sigma_K = e_K + avg(sigma_children)
with e_K = beta_K delta_K, and the quadratic variation satisfies
sum_K ((sigma_{K+}-sigma_{K-})/2)^2 |K| = |I_0| (E sigma_leaf^2 - sigma_root^2) + sum_K (2 sigma_K e_K - e_K^2)|K|,
where the drift term can be of size C sum_K |delta_K| |K| ~ C sqrt(n). So F6 only gives the bound O(n^{1/4}), not O(1),
and F6 is NOT evidence against R (see the R section).

## Work log
- 11:39 file created (level 1 snapshot).
- 12:12 added F4-F6 (no construction found yet for any claim; F6 is evidence against the obvious route to R).
- 12:20 S' construction (concentric circles + paraproduct kernel) with items 1-4.
- 12:30 S' item 4 made rigorous (identity (c) + lacunary L^1 bound); remaining S' checks done; R' reduction; R evidence.
- 12:35 R' refinement (reflection symmetry, exact digit model); missing step for R' stated.
- 12:45 F6 retracted (drift term); R route in the Haar model with growth n^{1/4}; missing steps for R stated.
- 12:50 note on R': the modulation can be moved from the symbols to the set (Haar increments of E with sign
  sgn(X_J - 1/2), unmodulated symbols): then L_E = sum_J delta_J |J| = 0 by the X <-> 1-X symmetry while
  Q_E - L_E = 2 sum_J delta_J (X_J - 1/2)|J| ~ sqrt(n). Equivalent to the version above; the same random-walk estimates
  are needed. No exact (Sidon-type) shortcut found: for unmodulated symbols with E = {W > 0} one has Q_E ~ L_E.

## Verdicts (level 1, 12:52)
- **S' : VALID.** Construction (two concentric circles carrying complementary angular sets, smooth annular-piece
  paraproduct kernel with lacunary symbols cos(2 pi s/r_k)) fully reconstructed: (W1) with A = 3 and (W2)_a with
  A = max(3,a) for all squares, uniformly in the truncations; (W3) and (W4)_a fail at the concentric discs by the identity
  <T chi_A,chi_A> - <T chi_{A^c},chi_{A^c}> = 2<T1,chi_A> and the lacunary bound int |S| >= L sqrt(n/6). Not yet
  compared with the written proof (blindness rule).
- **R' : INCONCLUSIVE.** Construction and reduction found (same configuration, modulated symbols, reflection symmetry
  gives (W4)_a at the concentric disc). Missing step: the random-walk estimates for sums of sigma(d/M) over i.i.d.
  base-M digits: (1) concentration sup_x P(W' in [x,x+2]) <= C/sqrt(N); (2) reflection total-variation bound
  ||law(m + W_N) - law(-m - W_N)||_TV <= C min(1, |m|/sqrt N); (3) lower bound
  E[theta(W_{k-1})(F_k - 1/2) g_k](W_{k-1}) >= c sqrt(k)/n for k <= n/2. (1)-(2) give (W4)_a for nearly concentric
  discs, (3) gives the failure of (W3).
- **R : INCONCLUSIVE.** No complete construction. The two-level straight model reduces the claim to a tree problem in
  which (W2)_a <=> |S(K)| <= C|K|, and a mean-reverting choice plausibly gives (W1)-failure of order n^{1/4}/sqrt(log n).
  Missing steps: (a) the tree data (A, sigma) with |e_K| <= |delta_K| at every node, including near-0/1 densities and
  the bottom level; (b) the smooth grid-adapted kernel and transfer of the Haar identities; (c) (W2)_a for the remaining
  squares of the 2-D configuration. No evidence that R is false (the earlier obstruction F6 was wrong).
