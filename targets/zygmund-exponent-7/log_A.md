Curated by Paata Ivanisvili

# N133, constructor A: log of ideas (working notes; NOT part of the proof)

The proof is in `constructor_A.md` (Parts I and III) and the independent weaker theorem in `part2_local_A.md`. These notes record the way, including the ideas that failed.
Real times of the saved versions (PT, Tuesday 29 December 2026): 16:13 start, 16:29, 16:37, 16:47, 17:08, 17:57, 18:09, 18:17, 18:58, 19:06, 19:14 (Part I), 19:22 (Part II), 19:46 (plan for exponent one), 19:53 (Part III written).

## Working notes (chronological order)

* 16:13 PT: read the briefs, the sheet, T1 (potential argument).

### Idea 1 [heuristic, promising]: median scale + filling cost n^{number of holes in a progression}
Notation: H = E^c, n = C R/mu, v_s = f(. + s), eps = c/n.
* (R) *Relations at all scales up to the median scale.* For a.e. x in E let s(x) be the largest s such that |H cap [x,x+s']| <= eps s' for all s' <= s. Let sigma be the
 median of s(x) on E. For every s' <= sigma and random shifts t_0,...,t_L in [0,s'] (L = Kn): with probability >= 7/8 the set {x : x+t_k in E for all k} has measure
 >= |E|/4 (each x with s(x) >= sigma loses at most (L+1) eps). So the exceptional space has dimension <= n, and a linear algebra argument (projection of the unit vectors
 e_i to the space of relations, codimension <= n in C^{L+1}) gives, for all but 2n of the L+1 indices i, v_{t_i} = sum_{k != i} b_k v_{t_k} + e, |b|^2 <= 2, |e| <= 2 kappa,
 kappa^2 = (8(L+1)/|E|) int_E |f|^2. NO factor C^n, no Turan lemma.
* (F) *Cheap filling.* If around y, at a scale s' <= sigma, H has density <= c/L, then y - t_0 + t_k in E for all k with probability >= 3/4, so |f(y)|^2 <= C L (average of
 |f|^2 over E near y) + error: the price is only a power of n.
* (B) *Balance.* The other half of E has s(x) <= sigma. Around these points H has density >= eps at a scale <= sigma. A window with density rho of H costs n^{C rho n}
 (rho n holes in a typical progression with n terms) and gives the gain rho. So cost/gain = n log n whatever rho is. Total: n log n instead of n^2.
* Open points: (i) localization of the filling (clean windows on both sides of the window that is filled); (ii) different scales at different places at the same time.

### Where Idea 1 stands [heuristic]
* Lower points are fine: with M holes between two clean windows of scale r <= sigma (H-density <= eps) at distance <= C'r the filling costs n^{C(M+1)} (sheet, inequality (fill)),
 the gain is M/(n) per unit length: balanced. Different scales at different places can be filled at the same time with one common error term (write v_s = w_s + e_s,
 w_s in a fixed space W of dimension <= Cn, for most s in [0,sigma], and average over the starting shift, as in Step 1 of the sheet).
* Danger: very long clusters (no clean window of the same scale nearby, only smaller ones: many scales nested). Then one needs a LOCAL statement
 (LF') f = exponential sum with n frequencies on a window J*, H subset J* of density rho, |f| <= 1 off H  ==>  |f| <= exp(C(rho n + 1) polylog n) in the middle of J*.
 In the periodic setting (J* = T) this is Nazarov's L^2 theorem ||p||_{L^2(T)} <= e^{A(n-1)|T \ E|} ||p||_{L^2(E)}. N234 (T2) is the local statement with the weak rate B(rho) n.
* If (LF') holds with n^{o(1)} losses, then beta* = 1: at the median scale choose rho in [1/n, 1/2] dyadic such that a portion 1/log n of E sees H with density ~ rho at a scale
 <= sigma; pay exp(rho n polylog), gain rho/log n.
* If (LF') holds only in the form exp(n^{1-c'}) for rho <= n^{-1+c}, then still beta* < 2.

### Idea 2 [heuristic]: level sets, "use a lower level for the relations", reduction to a local statement for exponential sums
Replace E by the sublevel sets E_t = {|f| <= e^t}. Suppose |E_t| grows only from mu to 2mu while t runs over an interval of length n*Gamma*C. For most t (maximal theorem)
 |{ | log|f| - t | <= T }| <= T mu/(n Gamma) for ALL T >= 0. Consequences:
* relations between shifts may be taken from E_{t - Cn} (which is still most of E_t); so losses C^n in the relations are harmless: one can replace the polynomial Q of the
 relation by a polynomial with all roots on the unit circle (|z - zeta/|zeta|| <= 2|z - zeta| for |z| = 1), error C^n * e^{t-C'n} <= e^t. So on windows of length <= sigma f IS an
 exponential sum with <= Cn real frequencies up to an error < e^t.
* then the whole question reduces to the local statement (LF') for exponential sums with n frequencies:
 |f| <= 1 on J* minus H, |H| = rho |J*|, rho = N/n  ==>  |f| <= e^{F(n,rho)} on a good part of H near the middle; beta* <= sup of log_n (F(n,rho)/rho).
 F = n^{1+o(1)} rho + n^{o(1)} gives beta* = 1;  F <= n^{1-c'} for rho <= n^{-1+c} gives beta* < 2.
### Ideas for (LF') [heuristic]
 (a) local relations of order ~ 4N (trace bound: at most 2 rho n directions of an n-dimensional space are concentrated on H) for shifts under which H is stable;
 (b) such a relation kills all frequencies but those in few short bands: "either halve n or gain a portion of H" (this proves the periodic case with logs);
 (c) localization is the difficulty (tails must be e^{-T}); for a polynomial range of scales a greedy filling from fine to coarse scales works with a loss n^{o(1)};
 (d) T2 (persistence of high level sets) with groups of ~ n^{delta} frequencies per step.

### Idea 3 [fails for hierarchical clusters of gaps]
Fix f in L^2_Lambda, a level tau, l(x) = log|f(x)| - tau, E = {l <= 0}, H_h = {l > h}, n ~ R/|E|, K = C log n. A "gap" = component of H_h.
Assume for contradiction (GAMMA): |{0 < l <= T}| <= T|E|/(Gamma n) for all T in [K, C_1 n], Gamma = polylog(n).
(1) RANK. If x_1,...,x_P are shifts such that for >= |E|/polylog of the z in E no point z+x_p lies in H_h, then the family f(.+x_p) has at most n polylog directions with norm >
 e^h n^C in L^2(T). (Hilbert-Schmidt bound for the compression of chi_{E'}.)
(2) BLOCK LEMMA (replaces Turan's lemma; elementary). If l <= h at both ends of an interval J (robustly) and sup_J l = h + g, then the concave majorant of l on J has total kink
 >= g/|J|; at a touching point y with kink mass 8K/delta in an interval Q of length delta one has l(y + k delta) <= l(y) + beta k delta - K|k|: so the Toeplitz matrix f(y+(p-q)delta) is
 (after conjugation by e^{beta x}) diagonally dominant. Total number of rows: >= c g/K with shifts in a range |J|. So a gap of height g over h and length d gives c g/K independent
 directions with shifts in [0, C d]. B random translates of this block give B c g/K directions if the translates do not meet other parts of H_h: B ~ 1/(density of H_h + [-d,d]).
 Hence g <= C K n * density(H_h + [-d,d]) near the gap.
(3) ORDER OF THE SCALES = potential. For z in E let w_z(s) = n * (density near z, at scale <= e^s, of the gaps with length <= e^s). Induction on the scale s: "heights seen by z at scale <= s are
 <= C K w_z(s) + K, where w_z is lifted to the lower quartile q(s) of all w_z(s)". A new gap y at scale s near z: threshold h = height already reached by z; then only the
 new gaps (of scale ~ s) conflict, so the enlargement by d ~ e^s costs only a constant, and the lower quartile of E gives the relation (1). The lift is harmless: the mean of w grows
 by the input plus at most (1/4) dq, and q <= mean of w; so mean w <= (4/3) * n|{0<l<=h_max}|/|E| <= (4/3) h_max/Gamma.
 Therefore typical z in E never see heights > h_max/2, at any scale up to 1: contradiction if |E| < 1/2.
(4) So for each level tau with |E_tau| < 1/2 there is T <= C_1 n with |E_{tau+T}| >= (1 + T/(Gamma n))|E_tau|. Total cost of doubling |E|: C Gamma n. This gives
 log C(E,Lambda) <= C (R/mu) polylog(R/mu), i.e. beta* = 1.
To do: rigorous version of (1)-(3): pointwise evaluation versus L^2(T) errors, density of small-measure classes, scale of a gap versus components at lower levels, boundary effects in (2).

### Idea 4 [fails as first written: confluent clusters are not constant; see the check below]: charge only the frequency directions that SPLIT at a scale
(replaces the block lemma and the potential of Idea 3; Idea 3 has a gap for hierarchical clusters of gaps.)
(LF') Let f be an exponential sum with n real frequencies, W' a window, H = {|f| > 1}, density of H in 5W' <= rho. Then avg_{W'} |f|^2 <= exp(C log n (n rho + 1)).
Proof idea. Tree of the frequencies: at the resolution 1/r they form n(r) clusters. Divide the scales into groups [r_{i-1}, r_i] such that in each group at most c/rho splittings occur:
at most C n rho + 1 groups. One group costs only n^C:
 * f = f_const + f_split on windows of size r_i; f_const = clusters (resolution 1/r_{i-1}) that do not split before 1/r_i: their amplitudes are constant on windows of size r_i, so the
 mean of |f_const|^2 is the same on all windows of size between r_{i-1} n^C and r_i, and it is <= the mean of |f|^2 on ONE good window of size r_{i-1} n^C (almost orthogonality).
 * f_split lives in <= 2 c/rho dimensions; random shifts x_0,...,x_P, P = C/rho * c: f(y) = sum_q b_q f(y + x_q - x_p) + g_const, |b| <= 2, and with probability >= 1/2 all points y + x_q - x_p
 lie outside H. So mean_{W'}|f|^2 <= n^C (1 + mean_W |f|^2), W one good subwindow of size ~ r_{i-1} n^C.
 * induction over the groups. The densities do not deteriorate (choose the good subwindow by averaging, factor 1 + n^{-C}).
Top level: sigma = median scale at which E sees H with density c/n; f = f_2 + f_1, spec f_2 in C n intervals of length 1/sigma, ||f_1|| <= n^C e^tau. Then for dyadic rho in [c/n, 1/100]:
cost C log n (n rho + 1), gain rho |E|/log n. Total C n log^2 n. Expected theorem: log C(E,Lambda) <= C (R/mu) log^2(2R/mu), so beta* = 1.

### Check of Idea 4
Two gaps in the sketch of Idea 4, both seem repairable:
 (g1) [fails as written] clusters that do not split are NOT constant on windows: a cluster with m confluent frequencies behaves like a polynomial of degree m-1 on short windows. Repair:
 only near few places. A function with spectrum in an interval of length w has <= w zeros per unit length; the places with a zero within r n^C have measure <= r w n^C; summed over all
 scales r <= n^{-C'}/w this is <= n^{C-C'} (each frequency gap g contributes sum_{r <= n^{-C'}/g} r g). So outside of a set of tiny measure all non-split clusters are constant at ALL
 scales (weak type estimate for P'/P, Nazarov's Lemma 1.2).
 (g2) many frequency gaps at the same scale ("dense" steps): use the block lemma of Idea 3 for ranges [d, n^delta d]; it loses only n^delta.
Cleaner induction (upwards in the scale d): claim (C_d): every component of {l > h(d)} at a good place has length >= d.
 sparse step d_- -> d_+ (at most c/rho frequency gaps in [n^{-C}/d_+, n^C/d_-]): h increases by C log n (random shifts, trivial counting).
 dense step d_+ = n^delta d_-: components of {l>h} have length >= d_-, so their d_+-neighbourhood has measure <= 3 n^delta rho; block lemma: h increases by C log n (n^delta rho s + 1),
 s = number of frequency gaps in the range.
 Sum over all steps: <= C_delta log n (n^{1+delta} rho + 1). This is (LF') with the loss n^delta, enough for beta* = 1.

### Plan P: beta* <= 3/2 [replaced by Parts II and III]
Local problem: f = exponential sum with n real frequencies, |f| <= 1 on a window W_0 minus H, density of H in W_0 <= rho; show log sup |f| <= polylog(n) (n rho + 1)^2 in the middle.
DOWNWARD PATH of windows W_0 > W_1 > ... , |W_{i-1}|/|W_i| >= n^C, density of H in W_i <= rho (1 + n^{-2})^i, T_i = (1/2) log mean_{W_i}|f|^2.
 Clusters C_i of the frequencies at the resolution n^C/|W_i|; f = sum_c P_c e(lambda_c x).
 (P1) A typical subwindow avoids the neighbourhoods of the zeros of all P_c (at most n^{O(1)} zeros): so on W_i every P_c, c in C_i, is constant up to a relative error n^{-C''}.
 (P2) Orthogonality: mean_{W_i}|f|^2 ~ sum_c |P_c|^2.
 (P3) FINISH: if at most c/rho clusters carry all but 1/n of the energy on W_i, then T_i <= 1 (trace bound: these functions cannot live on H).
 (P4) STEP W_i -> W_{i+1}: choose the length of W_{i+1} such that fewer than c/rho frequency gaps lie in the range; then some relevant cluster does not split, it is constant, so the energy
 is >= e^{2T_i}/n^2 on ALL typical subwindows: T_{i+1} >= T_i - log n. Number of such steps <= C n rho + 1.
 (P5) DENSE STEP (>= c/rho gaps within a factor n^C of scales; at most C n rho such steps): let N' = number of relevant clusters of the finer window. If N' > c/rho: a relevant cluster with
 m <= n/N' <= C n rho frequencies, Turan-Nazarov: loss C n rho log n on typical subwindows. If N' <= c/rho: all subwindows with density <= c/N' have T <= 1 by (P3), the others have
 portion v <= C N' rho; a relevant cluster has m <= n/N' frequencies; Remez with small exceptional portion (block lemma): loss <= polylog(n)(m v + 1) <= polylog(n)(n rho + 1).
 Total: polylog(n) (n rho + 1)^2.
Global: beta <= sup_rho min(n, (n rho)^2)/rho = n^{3/2}.
Obstruction for beta = 1: ranges of scales with more than 1/(rho polylog) frequency gaps per unit of log-scale (there the loss per step is not yet proportional to the number of gaps).

### The reduction is complete on paper and short (written out in Part I)
New tools: (i) trivial filling around clean points (projection argument, polynomial price), which turns half of E into a union of long arcs N; (ii) "determinantal selection": the inequality
D_{m+1} <= C n^C D_m for Gram determinants, integrated over all shifts, and Cauchy-Binet + Andreief give m <= 16 R/|E| frequencies of Lambda such that on EVERY window of length sigma/32
f is an exponential sum with these m frequencies up to an L^2 error n^C (no factor C^n, no small windows needed); (iii) choice of windows by doubling of the density.
Consequence: any bound (LF') with F(n,rho) <= polylog(n)(n rho+1)^a, a fixed, gives beta* <= 2 - 1/a < 2.

### Part I (reduction) written: `part1_reduction_A.md` [proved]. Outline of a weak local statement, F <= polylog(n)(n rho+1)^3 [fails, see the next item]
Fixed centre x_0 (typical point of W; all densities of H around x_0 are <= C rho at all scales), S(r) = mean of |p|^2 on [x_0-r, x_0+r], A = e^{K_A}, K_A = polylog(n)(n rho+1)^2. Atoms at scale r = classes of
frequencies with consecutive gaps <= 1/(A r). Growth control S(A^2 r) <= A^{1/4} S(r) makes the atoms constant on [x_0 -r, x_0 + r] up to A^{-1/8} S(r)^{1/2}.
 sparse step r -> r' (at most c/rho gaps in [1/(Ar), A/r']): either <= 2c/rho atoms carry the energy, then S(r) <= A^{1/4} (finish), or some relevant atom is isolated at resolution A/r', so S(r') >= S(r)/A^{1/8}.
 dense step: scales w_j = r A^{-2j-3}; a_l = number of atoms at scale w_{J-l} with mean energy >= e^{-2lD_0} S(r)/(Cn) on a window r_l; there is l <= log n with a_{l+1} <= 2 a_l. If a_{l+1} <= c/rho: finishing on
 all subwindows of density <= c/a_{l+1}; the others have portion <= C a_{l+1} rho; a relevant isolated cluster has m <= n/a_l frequencies: Lemma DS (Remez with small exceptional set) => S(r) <= A.
 If a_{l+1} > c/rho: a relevant isolated cluster with <= C n rho frequencies, Turan-Nazarov at the typical point x_0: loss C n rho log n, continue with r' = w_{J-l}.
 At most C n rho steps, each with a loss <= K_A.
Lemma DS (elementary; replaces Turan's lemma): p in E_m, |p| <= 1 on I \ V, |V + [-w,w]| <= v|I|, components of I \ V longer than w => log|p| <= C Lam^2 (m v Lam + 1)^2 + ..., Lam = log(|I|/w), inside.
 Proof: concave majorant of log|p| on a component of V; a kink gives a diagonally dominant Toeplitz block of p(x_p + s_q); random translates of the block that do not meet V; rank <= m.

### Check of the outline of Part II (dense steps): CIRCULAR as it stands [fails: why]
In the dense step the atoms must be constant up to e^{-X}, X >= 2*(loss), so the separation parameter is A >= e^X and the range of scales has log-length Lam >= X >= 2*(loss); Lemma DS then loses >= Lam. Replacing
"constant atoms" by kernels of length A w (A = small power of n) enlarges the exceptional set by the factor (loss), again circular. So single "dense ranges" need a genuinely better argument. What survives:
Part I (reduction, determinantal selection, choice of windows), Lemma DS (Remez for a solid exceptional set, elementary), the sparse steps.
Repair under study: do not prove (LF') first; use the level condition |{0 < log|f| <= g}| <= g|E|/(Gamma n) for all g (typical level) inside the windows of Part I, where f = exact exponential sum, and argue at the
smallest gap (Gamma ~ sqrt n polylog gives 3/2).

### 19:22 PT: NEW Part II (no circularity): weak (LF') and beta* <= 19/10 < 2 [proved]; written in `part2_local_A.md`, checked once line by line (19:27-19:50 PT)
Use sup norms on nested windows around ONE typical point x in W \ H: u_k = log sup_{[x-w_k,x+w_k]}|p|, w_k = B^{-k}, B = n^{20}; u_k decreases, u_0 >= T, u_infinity = log|p(x)| <= 0.
 (O) clusters gamma in P_k (gaps <= B^{k+1/2}) are obtained from p by kernels of length B^{-k-1/2} << w_k; tails are harmless because |p| <= e^{Cn} on 5W.
 (U) uncertainty principle of Nazarov on R with a cut-off of band width m_0/w: if N_0 clusters (constant at scale w) carry p on a window of size w, density of H there d, growth outwards <= e^{D} per step, then
 sup <= (values off H) * exp(C d N_0 m_0), m_0 = C(D + n/(k+1)).
 (SS) no steep step: u_k - u_{k+1} <= D_1(k). If it were larger, then by Turan-Nazarov at the typical point only N_0 <= n^{1+eps}/D_1 clusters of P_{k+1} are above e^{u_k - D_1/2}; by (U) p is small on all
 subwindows of size w_{k+2} with density <= D_1/(N_0 m_0); the others have portion v <= C rho N_0 m_0/D_1, and Lemma DS gives a contradiction if (n v)^2 polylog < D_1.
 (RC) hence many clusters are relevant: >= N_1(k) = c D_1/(rho m_0) of P_{k-1} are >= e^{u_k - 2D_1}.
 (P) as long as fewer than N_1/4 frequency gaps are met, one of them with <= 4n/N_1 frequencies survives, and |P_beta(x)| >= e^{u_k - 4 D_1}: one round costs <= 6 D_1 and uses up N_1/4 gaps.
 Sum over the rounds gives the bound. All ranges of scales are polynomial inside a step, so nothing is circular.

### 19:46 PT: PLAN FOR EXPONENT ONE [complete on paper, being written in `part3_exponent_one_A.md`]
Claim: (LF') with F <= polylog(n)(n rho + 1); with Theorem R this gives log C(E,Lambda) <= C n log^A(en), n = R/mu(E), so beta* = 1.
Same frame as Part II (one typical point x, windows r_k = e^{-h k}, h = log^4 n, partitions P_i of the frequencies with gaps <= e^{h(i+1/2)}), with five changes:
 1. *Linear Remez lemma (LR)* for a solid exceptional set (trace bound + relations of order m = C q v polylog + two-sided extension): loss polylog (1 + q v) instead of the square in Lemma DS.
 2. *Pigeonhole over (position, level)*: for a steep step (loss X at scale k) let M_j(tau) = number of clusters of P_{k+j} with sup >= e^{u-tau} on the window. M_{j-1}(tau+X/4J) >= M_j(tau), so for some j <= J = log n and tau
   M' = M_{j-1}(tau') <= e M_j(tau) = eM. Uncertainty principle for the M' clusters on windows of size e^{-h(k+j)}: p is small on all windows of density <= c/(JM); there the clusters of P_{k+j} can be extracted; so ONE cluster
   gamma_0 of P_{k+j} is small off a portion v <= C J rho M of the window, and LR for gamma_0 alone (choose it with the smallest rank, <= (total rank)/M) gives X <= polylog(1 + rho * total rank).
 3. *Effective rank.* gamma = union of classes beta of P_{k-2}. At a typical point the largest class beta_0 is approximated by (polynomial of degree < D) x exponential, D <= X/polylog, with an error e^{-2X}. So the rank is mu_gamma + D,
   mu_gamma = number of frequencies of gamma outside of beta_0; D is absorbed.
 4. *Small to large*: sum over all k and gamma of mu_gamma <= (J+3) n log_2 n, because each time a frequency is counted its class at least doubles. Hence sum of all steep losses <= polylog * rho n.
 5. *Growth*: the uncertainty principle needs the growth rate m(theta) of log sup around x (one-sided maximal function in the log-scale); choosing the radius r_k well in each block of log-length h, sum over the rounds of m(theta_k) <= 3 #rounds + C (log n/h) L,
   L = total loss: absorbed because h >> log^3 n. Non-steep rounds: >= c/(rho h) relevant clusters, one of them survives and is constant at x (no zeros near a typical point): cost polylog per round, number of rounds <= C h n rho.
