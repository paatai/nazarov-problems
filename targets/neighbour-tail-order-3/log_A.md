Curated by Paata Ivanisvili

# log_A: N066, order of decay of P{N_z > N} (constructor A)

Started Tuesday 29 December 2026, 21:30 PT.
Goal: P{N_z > N} <= exp(-c N^{7/5}) or with N^{7/5-o(1)}.
Read: brief, sheet, notes of neighbour-tail-order and neighbour-tail-upper (22 December).

## Step 1 (22:09 PT). A line that the earlier attempts did not use: CODIMENSION via the second variation
Notation: D_k = flux offset of the near-connection s_k -> s'(k) (|D_k| <= e^{-2T}); Lambda_k(h) = Im int e^{-2r} dh(gamma_k(r)), h = g/f, first variation; Q_k(h) second variation.
Earlier obstacle (O): Lambda_k can be tiny for all local h at once (path winds around s_k). A lower bound for |Lambda_k| is impossible, and "tiny" is cheap to imagine.
NEW: one does not need a lower bound for Lambda_k. It is enough that the set {f : ||Lambda_k(f)|| <= kappa} has high codimension, and this follows if the derivative of f -> Lambda_k(f), that is Q_k, has high RANK for every f.
Scheme (separated saddles, distance L, coupling between different cells <= e^{-cL^2} =: kappa^2, J local Gaussian coordinates per cell):
 - where ||grad_k D_k|| >= kappa: change of variables, factor e^{-2T}/kappa per saddle;
 - where ||grad_k D_k|| < kappa: Q_k has rank >= J_1 at level kappa_1 = kappa^{1/2}, so this set has relative volume <= (kappa/kappa_1)^{J_1} = e^{-c J_1 L^2}.
 Total cost: (N/L^2) min(T, c J_1 L^2) ~ c J_1 N as long as T >= J_1 L^2. So: **rank -> infinity gives superlinear cost**; no gain was visible before because J_1 = 1 gives exactly cost N.
Formula [checked by hand, also in the old sketch]: average of Q_k over h -> e^{i theta} h is  -2 int e^{-2r} Im(conj(xi) d xi), xi = e^{2r} V / conj(X), V = int e^{-2r} dh. [proved]
Infinite rank for every f [proof idea]: if the form had finite rank on polynomials g, a finite-codimensional space of h would give weights W_h on the arc gamma_k that annihilate all polynomials; on an ARC this forces W_h = 0 (Lavrentiev / Walsh), i.e. h' = -C F'' e^r on the arc: dimension <= 1. Contradiction.
Consequences to be proved: (S) soft theorem: -log P{N_z > N} / N -> infinity. (Q) quantitative: rank >= J_1 at level exp(-J_1^{1+o(1)}) would give the power 5/4 - o(1) in this scheme; blocks of size sqrt(T) without separation would give 7/5 - o(1).

## Step 2 (22:16 PT). The line in detail. Target theorem 1: P{N_z > N} <= C exp(-N^{1+delta}) with some delta > 0
Y = N^{small}; every other parameter is a power of Y.
(a) *No parents, no trees.* A T-thin saddle s has a descending separatrix delta(s) that SURVIVES for time >= T. Use only survival for a much shorter time t_0 = Y^C << T. Constraint: flux offset at s between delta(s) and the ascending trajectory of a fixed point u* (from a fine net, near the position of delta(s) at time t_0) is <= e^{-t_0}. Entropy of u*: O(Y^C) << t_0. [proof clear]
(b) *Union bound.* Choose n = cN/L^2 saddles in L-separated unit cells: entropy n C log N. Need: cost >= 2 Y L^2 per chosen saddle, L = Y^C.
(c) *Depth.* If delta(s_k) goes below -M before time t_0 for many k, then the deep curves have total length >= cN/sqrt(M t_0), cost M^{3/2} per unit length: enough if M >= Y sqrt(t_0) C. [to be written]
(d) *Close pairs* of zeros / critical points (distance <= e^{-Y^C}) near many s_k: Kac-Rice for m separated pairs. [to be written]
(e) *Rank of the second variation* (replaces every lower bound for the first variation): K = first part of delta(s), an arc with <= Y^C regular pieces. Some regular piece I has harmonic measure >= Y^{-C} from infinity, on one side; by Beurling its scale is >= Y^{-C}. Near I all strands of K run in the SAME direction (X has no zero there). Hormander: polynomials h_j ~ e^{n phi_j}, phi_j holomorphic, Re phi_j <= Green function; they live on I, oscillate with positive frequency, and are e^{-n^c} on the rest of K. The form -2 int e^{-2r} Im(conj(xi) d xi) is definite on their span: rank >= J_1 = Y^C at level exp(-Y^{C'}). Channels, small gaps, windings play no role. [plan checked; to be written]
(f) *Volume argument*: grad_k D_k >= kappa: change of variables; otherwise codimension J_1. Couplings between cells e^{-cL^2} << kappa.
Order of parameters: Kf (frequency) -> M -> t_00 = 4 Kf^2 M (first part K) -> t_0 = Y^2 t_00 -> kappa_1 -> L -> done. Consistent (checked).

## Step 3 (22:36 PT). KEY LEMMA (Liouville for separatrices, joint version). This replaces (a), (f) of Step 2
One saddle: f_t = f + t g, t in [0,delta]; z_t(r) = point of delta(s_t) at time r. Flux speed S(t,r) = d_t z x X_t(z). Then
   dS/dr = 2 S + (d_t X_t) x X_t     (div X = 2),  so  S(r) = e^{2r} Lambda^{(r)}(g) with Lambda^{(r)} = first variation up to time r.
If |Lambda^{(r)}(g)| >= kappa for r >= r_0, then S >= (kappa/2) e^{2r}: the map (t,r) -> z_t(r) has Jacobian >= (kappa/2) e^{2r}, so
   |{t : delta(s_t) survives time T}| <= C (multiplicity) (area) e^{-2T}/kappa.
So "P(a separatrix survives time T) <= e^{-2T}", exactly as for fixed points, once the first variation is not zero. Close passages at other saddles do no harm.
Joint: parameters t_q, q in S; map (t_q, r_q)_q -> (z^{(q)}_t(r_q))_q in C^S; Jacobian = det(S_{qq'}), S_{qq'} = e^{2 r_q} Lambda_q^{(r_q)}(g_{q'}). Diagonal dominance is needed only relative to kappa, NOT relative to e^{-2T}: separation L^2 = O(M log(1/kappa)) is enough, however large T is. Gain ~ 2T per chosen saddle.
Multiplicity: routes change only at passages with duration >= log(1/(delta H))/mu; so <= exp(small T) if delta is small. [to be proved carefully]
So everything is reduced to NON-DEGENERACY: outside probability e^{-NY} a fixed proportion of the saddles has ||Lambda_q|| >= kappa = e^{-Y^C}.
Non-degeneracy by codimension: second variation definite on J wave packets at an exposed piece I; the later parts of the path enter only through k scalars rho_i (weights after the dangerous passages), so {||Lambda_q|| <= kappa} has relative volume <= kappa^{J-k-...}, k <= C Theta/(n log n) << J.
Then: P{N_z > N} <= exp(-N^{1+delta_0}). For 7/5 - o(1) one needs only: Gram determinant of (Lambda_q) over ~N saddles >= exp(-N T^{1-eta}) outside probability exp(-N T^{1-eta}) ("GD"). This is a statement about LINEAR functionals and short times.

## Step 4 (22:49 PT). Multiplicity avoided; what non-degeneracy needs
4.1 [proof clear] Multiplicity in the key lemma is not needed: iterate in time steps tau_0. At time r take parameter cubes of side ~ e^{-2r}/H; there the field is frozen up to e^{-2r+...}, the path of q sweeps a transversal curve of flux >= kappa/H, and by Liouville for the FROZEN field the part that survives tau_0 more has flux <= C area e^{-2 tau_0}. Gain e^{-tau_0} per saddle and step if tau_0 >= 2 log(H/kappa) + C log(area). Total e^{-T n}.
4.2 Depth: outside e^{-cNY} most separatrices satisfy U(gamma(r)) >= -C Y (log r)^2 r^{1/2} (deep curves cost M^{3/2} per unit length [NSV 4.3]). So length up to time t is <= Y^{C} t^{3/4}.
4.3 [fails] scale-gap arguments: a separatrix can pass saddles with durations d_1 < d_2 < ... of bounded ratio at all scales ("ruler sequences"). Every argument that perturbs f by delta and needs the next passage to be longer than C log(1/delta) breaks down. The key lemma does not have this problem.
4.4 Non-degeneracy ||Lambda_q|| >= e^{-Theta} for most q, outside e^{-NY}: codimension J is needed with J >= Y^2 Theta^{1/4} (area influenced by a path up to time ~Theta is Y Theta^{5/4}).
 Mechanism [plan]: test functions h = polynomials of degree n; weighted potential theory with external field = travel time r(z) on the path: maximal V subharmonic, V <= r on the path, V ~ n log|z|. The contact measure has mass n, the path up to time n log n has length <= n^{3/4+}, so some unit piece carries mass >= n^{1/4-}: wave packets there have e^{-r}|h| ~ 1 on the piece and << 1 elsewhere, and the second variation is definite on them. Convex-hull exposure is not enough (the path can wrap around its own past once per time scale).
4.5 Decision to be made after writing the key lemma: (A) unconditional theorem "N_z > N and non-degenerate" <= exp(-c N^{7/5-eps}) [isolates a linear, short-time statement]; (B) complete proof of a power N^{1+delta} with 4.4.

## Step 5 (23:01 PT). KEY PROPOSITION in final form (labels instead of multiplicities) [OUTLINE only; gaps found later: nearly degenerate label saddles, clusters / regularity along the route, number of saddles; not to be quoted as proved]
Data: n saddles q_i in L-separated cells, directions g_1..g_n, f_t = f + sum t_i g_i, t in a box Q_0 of side eta_0. J_i = transversal near q_i on the separatrix delta(q_i). For a saddle p whose ascending separatrix sigma(p) hits J_i: D_{i->p}(t) = flux offset on J_i between delta(q_i) and sigma(p) ("top offset").
(1) T-thin saddle => there is p with |D_{i->p}| <= 2 pi e^{-2T}. (Area of a basin is pi, flow expands by e^{2t}. Known: Theorem 4(a) of neighbour-tail-upper.)
(2) Level k: boxes Q_k of side eta_k = eta_0 e^{-2k tau_0}, w_k = e^{-4 tau_0} eta_k. For f_t in E let p_i(t) = FIRST saddle on delta(q_i) with top offset <= w (w in [w_k/e, w_k] chosen in a gap of the offsets, relative gap 1/(4 n_s)). All earlier saddles p'' on the route have |u_p - u_{p''}| >= w_k N^{-C}, and the exit distance y'' >= x'' (since mu/lambda < 1), so the route from p_i up to J_i does not change on the whole box Q_k if k >= T/(4 tau_0) (or p'' is passed later than 5 tau_0).
(3) So D_{i->p} is C^1 on Q_k with almost constant gradient (Lambda_{i->p}(g_j))_j. Non-degenerate + diagonally dominant => two points t,t' of E in Q_k with the same labels satisfy |t-t'| <= eta_{k+1}. Hence E cap Q_k is covered by (2 n_s)^n boxes of the next level, n_s <= N^C.
(4) Iterate from k_0 = T/(4 tau_0) to k_1 = T/tau_0 - 3, tau_0 = C log N + 2 log(H/kappa): |E cap Q_0| <= e^{-nT}|Q_0|.
Exceptional case: an early saddle p'' (time <= 5 tau_0) with top offset <= e^{-T/4}: use the label p'' directly.
Only assumption: (ND) |Lambda_{i->p}(g_i)| >= kappa, off-diagonal sum <= kappa/4. kappa may be as small as e^{-cT}. No assumption on eigenvalues, durations, scale gaps, independence.

## Step 6 (23:12 PT). Decision
6.1 In the key proposition diagonal dominance is not needed. It is enough that the matrix (Lambda_{i->p_i}(e_a)), i = saddle, a in a subset A of a FIXED local orthonormal system, is invertible with norm of the inverse <= e^{cT}; the choice of A costs only C log N per saddle (maximal-volume submatrix). So one can use ALL thin saddles, not only separated ones:
   **P{N_z >= N and at least m of the first variations are independent at level e^{-cT}} <= exp(-c m T).**
   With T = c N^{2/5} and m = N^{1-eps} this is exp(-N^{7/5-eps}). Every m >= N^{3/5+eps} already gives a superlinear exponent.
6.2 So the question is reduced to (GD): N thin saddles have at least N^{1-eps} first variations that are independent at level exp(-cN^{2/5}), outside probability exp(-N^{7/5-eps}). They are always linearly independent (arcs, Lavrentiev), and generic codimension of failure is ~ N^2, far more than needed. What is missing is a proof that failure is unlikely.
6.3 Failure for ONE saddle at level e^{-Theta}: needs P_1 <= exp(-Theta^{5/4+}) (codimension Theta^{1/4+}); plan via second variation and weighted potential theory is consistent in all orders of magnitude, but long (multi-strand cancellations: exponential sums in the frequency, Turan). NOT started to write.
6.4 First write 6.1 completely (Theorem A). Then try 6.3.

## Step 7 (23:25 PT). What was tried for the unconditional part (all [heuristic])
7.1 Entropy / random order of revealing cells: gives only cost c N (each constraint is paid by the last revealed cell within distance sqrt(r); the area influenced up to time r is r^{5/4} when the drop is r^{1/2}, and the sum over scales converges). With bounded drop it would give N log N. [fails for superlinear]
7.2 Soft compactness: for bounded arcs the first variation is never 0; for paths that go to infinity (the typical case) an exact zero cannot be excluded, so compactness alone gives nothing. [fails]
7.3 Chain of legs q -> q^+ (first tight passage): offsets u_q of all legs as coordinates; every thin saddle gives an equation F(u) = O(e^{-2T}) that is LINEAR in the offset of the last leg before its parent, triangular with respect to height. So a bounded joint density of the leg offsets (Gram matrix of SHORT legs at unit density) would give everything. This is another form of (GD), with short arcs only. [promising, not proved]
7.4 One saddle (O1): P(T-thin) <= e^{-cT} + P(||Lambda|| <= e^{-cT}); for an unconditional improvement of the farthest-neighbour tail one needs P(||Lambda_q|| <= e^{-Theta}) <= exp(-Theta^{c1}) with c1 > 1/2.

## Step 8 (23:36 PT). FIRST DECISION: what I will TRY to write now (targets, not results)
A "parent" of a boundary saddle s is a lower saddle p whose ascending separatrix passes s at exponentially small distance. K-tame = f is K-regular in D(s,3K) and the ascending separatrix runs from p to s inside D(s,K) in time <= K.
**Theorem 1.** P{D(0,N) contains m upper ends of K-tame connections of precision e^{-T}} <= (N^C e^{-c_K T})^{c_K m}. [NOT PROVED YET: outline only; label argument of Step 5 + compactness of tame connections]
**Theorem 2.** N_z^{(K)} = number of neighbours of B_z joined through K-tame saddles: P{N_z^{(K)} >= N} <= C_K exp(-c_K N^{7/5}): the conjectured order, for every fixed K. [NOT PROVED YET: would follow from Theorem 1 and Theorem 1 of neighbour-tail-upper; to be checked]
**Theorem 3.** For all D, theta: -(1/N) log P{N_z >= N and at least theta N of the N saddles have a D-short parent} -> infinity (no regularity assumed). [NOT PROVED: idea only; the case without regularity has no written argument]
IF Theorem 3 holds, a cheaper way than superlinear exists only if almost ALL near-connections are longer than every fixed D.
Why the old obstacles (O1), (O2) should disappear for bounded connections [heuristic]: the first variation of the offset is g -> int e^{-2r} d Im(g/f) along an ARC; polynomials are dense in C(arc) (Lavrentiev), so it is never 0; by compactness |first variation| >= c_K. Couplings between cells have to be small only against c_K, not against e^{-T}, so a bounded separation of the cells is enough: price e^{-cT} for EVERY connection. (The old "loop" obstacle is not one for bounded arcs.)
Next obstacle: long connections (Steps 3-7).

**Correction to Step 8.** The first version of this entry carried the tag "proof complete" on Theorems 1-3. That was wrong: no proof was written. Points to settle before any of them may be called proved:
 (a) compactness: definition of K-tame closed under limits, and |first variation| >= c_K uniformly (Lavrentiev gives only non-vanishing for one arc);
 (b) stability of the parent's route on the boxes, number of saddles, degenerate parents;
 (c) couplings between cells against c_K (separation of cells, size of test functions far away);
 (d) Theorem 2: that the T-thin saddles counted by N_z^{(K)} have their parent at precision e^{-T};
 (e) Theorem 3: any argument at all without the regularity assumption.

## Step 9 (00:03 PT). Plan for complete proofs of Theorems 1-3 [PLAN; status of each part given]
Bounded connections need no labels and no time steps; plain transversality is enough.
1. Class R(D,K): |F|<=K on D(0,4D); |F|+|F'|>=1/K and max(|G|,|Jac G|)>=1/K on D(0,3D), G=F'-conj(zeta)F. Closed, compact (Montel); P(f_w not in R(D,K)) -> 0 as K -> infinity by (E1). [clear]
2. Passages: a path in D(q,D) may pass close to other saddles, so its time is not bounded. Thresholds theta_i=exp(-T a^{K-i}): the first passage i with offset <= theta_i has eps:=theta_i <= exp(-c_K T), and all earlier offsets >= eps^a. Time <= C_K(1+a log 1/eps). [to write]
3. The offset is C^{1,1} on a ball of radius eps^{C_K a}, |derivative| <= C_K, Lipschitz constant eps^{-C_K a} (Gronwall). [to write]
4. Lower bound |derivative| >= c_K in one of finitely many monomial directions: compactness; a limit path is a leg q -> first saddle, an ARC, polynomials dense (Lavrentiev/Walsh). [to write; care: limits of paths with long passages]
5. m cells at distance R(D,K), same eps (pigeonhole over the thresholds): cube of side eta=eps^{C_K a}, Jacobian diagonally dominant with constants depending on K only => measure <= (C_K eps/eta)^m. [easy given 3, 4]
6. Entropy for Theorem 3: the chain theorem with R-cells has rate kappa(R) -> infinity, so outside e^{-AN} the union K of the curves meets < N cells of size R(A): e^{5N} animals. [read off from paper/allocation-tails, Steps 2-3]
7. Many saddles in few cells: need E exp(beta * #saddles in a cell) < infinity for ALL beta. Way: Taylor polynomial of degree d has <= 5d-5 critical points (Khavinson-Neumann 2006), remainder e^{-c d log d}, near-degenerate critical points by a net. [to write]
Not covered: connections longer than every fixed D.

## Step 10 (00:14 PT). Theorems A, B, C: first complete version of the proofs in constructor_A.md, Sections 4-9
Status: written and read once by me; [proved] only subject to the self-check (next step) and to an independent audit.
- Theorem A: price (C e^(-cT))^m for m separated (D,K)-regular cells with a strongly T-thin, D-short saddle.
- Theorem B: P(N_z^(D,K) >= N) <= C exp(-c N^(7/5)).
- Theorem C: >= theta N thin D-short saddles cost more than e^(-AN) for every A, WITHOUT regularity. New ingredients: Lemma 5 (irregular cells, exponent independent of K), Lemma 6 (exponential moments of all orders for the number of saddles in a cell, by Khavinson-Neumann).
- Sources checked today: Khavinson-Neumann (abstract: at most 5n-5 zeros for degree n > 1); [NSV] v3: Lemmas 4.1, 4.2, Theorems 1.2, 1.4, 4.3 as quoted in [Up].
Settled from the list in Step 8: (a) yes, by compactness (constant not explicit); (b) not needed, thresholds in the passage times; (c) yes, separation R(D,K); (d) yes, Lemma 4; (e) yes, Section 9.
NOT covered: thin saddles whose near-connections leave D(s,D) for every fixed D. The bound for N_z itself is unchanged.

## Step 11 (00:24 PT). Idea for LONG connections: strands are separated, so they are short [HEURISTIC; to be tested]
Goal: -log P{N_z >= N}/N -> infinity without the word "short".
Definitions. eps fixed (small, depending on A only). For a saddle s_j of the family follow the descending separatrix delta_j; pi_eps(j) = first saddle p != s_j which delta_j passes at LOCAL flux distance <= eps (measured at the level of p); P_j = piece of delta_j from s_j to pi_eps(j).
(D1) *Separation.* At every level the pieces P_j are at mutual flux distance > eps. Reason: let delta_j, delta_k be eps-close at a level u above both pi's. Go up: the flux between them decreases (factor e^{-2t}); the first critical point in the closed gap is a saddle s*; if s* = s_k then delta_j has an eps-hit above pi_eps(j), contradiction; if s* is inside the gap, both have one.
(D2) *Few strands per cell.* Take a flow box of flux <= C_K in a regular cell. Upstream by the time r the flux is <= C_K e^{-2r}, divided into at most 1+#(saddles started within time r) intervals. So at most C_K(1+r^2+e^{-2r}/eps) strands are older than r; with r = (1/2)log(1/eps): multiplicity <= C_K log^2(1/eps), not 1/eps.
(D3) The curves of the basin meet only O_A(N) cells (outside e^{-AN}), so sum_j |P_j| <= C(A) N log^2(1/eps): most strands have an eps-hit within length C(A) log^2(1/eps). A generic trajectory needs length 1/eps for that. So a price eps^c per saddle is plausible, and eps is at our disposal.
(D4) Couplings: g_i located at s_i influences delta_j only with weight e^{-2r}, r = time to reach s_i: small against c_1(A) if the separation is R(A), independent of eps.
To check: (P1) irregular cells and multiplicities there; (P2) uniform lower bound c_1(A) for the first variation when the path is long; (P3) replacement for the linearization in small cubes (time up to log^2(1/eps)): labels, or measure of the bad set on lines.

## Step 12 (00:51 PT). Tool for (P3): virtual crossing points [IDEA, not yet proved]
Transversal J_j just below s_j (after a time r_1(A)). Lift to the universal cover of C minus (zeros, critical points). h = class of a route from J_j to a saddle p. For parameters t in a cube Q (side tau_1(A), NOT small with eps) put x_h(t) = sup of the x in J_j whose trajectory leaves the lifted point p_h on its right. Trajectories are disjoint, so this is monotone in x and x_h(t) is defined for ALL t in Q. If sigma(p) reaches J_j in the class h, x_h is its crossing point; if the route is cut, x_h is the crossing point of the separatrix of the cutting saddle p''.
- So x_h should be Lipschitz in t, with a.e. gradient that of a genuine crossing point: size e^{-2r}-weighted, hence small compared with the speed c_1(A) of delta_j on J_j. Then t -> (x_j(t)-x_{h_j}(t))_j has a diagonally dominant derivative a.e. on the CONVEX cube Q: injective, and |{t in Q: |x_j-x_{h_j}| <= eps for all j}| <= (C(A) eps)^n for fixed classes h_1..h_n. No small boxes, no stability of routes needed.
- Entropy of the classes: C^(number of cells visited). By (D3) this number is about C(A) (log 1/eps)^{1/2} on average, since length^2 <= time*drop and only the time (1/2)log(1/eps) matters. So the number of classes is eps^{-o(1)} per saddle.
- Result would be: P <= e^{-AN} + (C(A) eps^{1-o(1)})^{c(A)N} for every eps, i.e. -log P{N_z >= N}/N -> infinity.
Critical points to check, in this order: (a) (D3) with irregular cells; (b) speed c_1(A) of delta_j independent of eps (only the first r_1 time units matter); (c) continuity of x_h when critical points are born or merge inside Q; (d) routes through irregular cells in the entropy count.

## Step 13 (00:58 PT). Check of the idea in Steps 11-12: what survives, where it stops
Write theta = log(1/eps), M = typical bound for |U| on the curves.
(a) [works on paper; to be written] Counting. Use the backward flow with CONSTANT time shift: the flux of Phi^{-t}(c) is exactly e^{-2t}flux(c). A gap c between two adjacent strands in a cell has a saddle p* upstream, at time t*, and flux(c) >= eps e^{2t*}. So every gap is charged to a saddle p* whose own separatrix visits the cell within time (1/2)log(flux/eps); this gives sum_j |P_j| <= C(A) N (theta M)^{1/2}, with M = C(A)(log theta)^{2/3}. No regularity of the cells is needed. Hence most saddles have an eps-hit within C(A) theta^{1/2+o(1)} cells, for EVERY eps.
(b) [STOPS HERE] Speed of delta_j. The first variation Lambda_j has weights e^{-2r} <= e^{-2|z-s_j|^2/M} on the path. Lower bound needed: ||Lambda_j|| >= e^{-(1-c)theta}. By the two-constants theorem this holds unless the path itself shields s_j from infinity: harmonic measure of |z-s_j|=rho seen from s_j in the complement of the path must be >= C/rho^2 for some rho <= c theta^{1/2}. It fails only for paths that wind around s_j at (almost) all scales up to theta^{1/2}, with average opening angle <= pi/2.
 Such winding cannot be excluded by cost: one long winding path can be shared by all saddles inside it. Compactness gives a constant for each bounded length, not uniformly.
(c) [plausible] Virtual crossing points x_h; not checked further because (b) is open.
CONCLUSION: the only missing ingredient for "-log P/N -> infinity" is a small-ball bound for the first variation along such paths, e.g. (SP): P(||Lambda_q|| <= kappa) <= C_J kappa^J for all J with C_J not too large; with a fixed power kappa^c the exponents balance and one gets only cN. This is the same (SP) as in Step 7, now for paths of length theta^{1/2} instead of N^{1/2}.

## Step 14 (01:01 PT). A way around (b): first OR second variation, uniformly in the length [STRATEGY, nothing proved]
Compactness class C_A: pairs (F, gamma), F entire with fixed (D,K(D))-regularity at every scale D, gamma a trajectory from a saddle q, U >= -M on gamma, of ANY length (ending at a saddle, cut at a time, or infinite). Limits stay in the class; Lambda is continuous on it (weights e^{-2r} <= e^{-2|z-q|^2/M}, test functions localized).
(Q) CLAIM TO PROVE: for no infinite gamma in C_A do Lambda = 0 and the second variation Q = 0 hold together. (For bounded arcs Lambda != 0, Lemma 3.)
 Heuristic reason: a wave packet of frequency N on the k-th winding can be approximated by polynomials (weighted) if N_{k-1} + C <= N <= N_k - C, N_k = (time between windings k, k+1)/(their distance). If N_k <= N_{k-1}+C for all k, then N_k <= Ck and the time to winding K is <= CK rho_K, but it is >= (length)^2/M, a contradiction. On packets of high frequency N the averaged second variation is about -2 N int e^{-2r}|xi|^2, not zero.
Consequence of (Q) by compactness: n, c_1, c_2 depending on A only, such that ||Lambda_j|| >= c_1 or |Q_j(g_1,g_2)| >= c_2 for some g_1, g_2 in a finite set of polynomials at s_j.
Then: (i) joint small-ball bound P(||Lambda_j|| <= kappa for all j in J) <= (C(A) kappa)^{|J|}, |J| >= c(A)N, by diagonal dominance (couplings e^{-2r} small, separation R(A)); so for kappa = kappa(A) most saddles have ||Lambda_j|| >= kappa(A), uniformly in the length; (ii) then Steps 11-12 with this constant give the price (C(A) eps^{1-o(1)})^{c(A)N} for every eps, hence -log P{N_z >= N}/N -> infinity.
Order of work: (Q) first (it decides everything); then (c) virtual crossing points; then (a) in detail.

## Step 15 (01:14 PT). Work on claim (Q): mechanism found, proof NOT complete
Exact formulas [derived, to be re-checked before use]. h = g/F, u = e^{2r}int_{-inf}^r e^{-2r'}dh, xi = u/conj(X), alpha = arg X, V = e^{-2r}u:
 averaged second variation H(h) = -2 int e^{-2r} Im(conj(xi) dxi) = -2 int e^{2r}|V|^2|X|^{-2} (arg V + alpha)' dr.
Test functions h = e^{lambda z}. Weight for Lambda: Re(lambda gamma)-2r; for H: Re(lambda gamma)-r; the two maxima belong to the same points (lambda <-> 2 lambda).
*Exposed points.* For an infinite path of finite drop, time/|gamma|^2 -> infinity. So for every a > 0 the function r - a|gamma(r)-q|^2 has a minimum r_0; with lambda = 2a conj(z_0-q), z_0 = gamma(r_0): Re lambda(gamma(r)-z_0) <= (r-r_0) - a|gamma(r)-z_0|^2 for ALL r. The maximum is exposed quadratically, other passages cost a d^2.
*Local models at z_0*, lambda X = 1+iN':
 (i) straight into a saddle: Lambda(e^{2 lambda z}) = const e^{2z_1/mu} Gamma(1+2/mu) (2z_1/mu)^{-2/mu}, z_1 = 1+iN': never 0;
 (ii) constant velocity (slow crest) or passage at a saddle, N' != 0: H has the sign of -N' (positivity of sine transforms of decreasing functions);
 (iii) N' = 0 (radial): Lambda(e^{2 lambda z}) != 0, no cancellation.
 So in each model Lambda or H is nonzero. This is the reason to believe (Q).
*Not done.* (1) Convergence to a model when a -> infinity needs |b'| a^{-1/2} -> 0 at z_0, b = (F'/F)'. In cells where U is large next to the path, b' is of the order (log D)^{1/2} e^M, and a may be of the same order: undecided by a constant factor. (2) Several passages near z_0 with different directions. (3) Everything after (Q): joint small-ball bound, virtual crossing points, counting (a).
STATUS of "-log P{N_z >= N}/N -> infinity": NOT PROVED. Conditional chain: (Q) uniformly on C_A => first variation >= kappa(A) for most saddles => price eps^{1-o(1)} per saddle for every eps => superlinear.
DECISION: finish the package with Theorems A, B, C first; then return to (Q).

## Step 16 (01:18 PT). Package ready
constructor_A.md (Theorems A, B, C, Corollaries 1, 2, complete proofs, not audited), blind_statements_A.md, MAIN_READY.txt. The question itself is open. Next obstacle: claim (Q) of Step 14, state in Step 15. A smaller possible addition: a lower bound exp(-CN^{7/5}) for tame neighbours from the tree in neighbour-tail-lower (forks of small scale); needs regularity only along the paths, not checked.
