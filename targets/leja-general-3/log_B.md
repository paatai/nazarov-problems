Curated by Paata Ivanisvili

# Log of constructor B, N162 general case (folder leja-general-3)

Start: Tue Dec 29 07:20:22 PM PST 2026

## Tue 19:58 PT first ideas

1. [identity, elementary] For the pure strategy (harmonic measure from x of the later discs) the total cost is
   sum_l lambda_l p_l (1 - s_l q_l), p_l = P_x(D_l before later discs), q_l = P_inf(D_l before later discs), s_l = N-l.
   For x = infinity p = q and p(1-sp) <= 1/(4s): so the global problem ||w_N|| <= cap^N * N^C is only a question of the self-energies lambda_l
   (local radii), no second moment method is needed. This is the harmonic-measure form of Wilkinson's bound for complete pivoting.
2. [heuristic, main plan] loss per dyadic time step A <= C log(2+k), k = depth (at the beginning of the step) of the places that are visited soon.
   A place y that is visited soon cannot be deep now: its hole V has been visited not long ago (expected number of nodes u_0 in V since then
   is <= C*depth), and since then the level rises at most A*log(u_0+C). So k <= kappa*k + A log k + C A, A <= C log(2+k): both bounded.
   This would give polynomial growth for all uniformly perfect K. To do: make every step rigorous.
## Tue 20:07 PT tools that should make plan 2 rigorous

3. [tool] Exact harmonic measure with CENTRES: for a finite set S of points y with discs D_y (radius kappa*dist to the rest of S) let Brownian motion from x
   be stopped on the circles dD_y with a linear acceptance rule (accept the part c*mass*uniform of the arrival distribution, restart the rest). The law of the
   stopped point is sum pi_y uniform(dD_y). So for all nodes x_l: sum pi_y log|y-x_l| <= log|x-x_l| + G(x,x_l) - G(x,inf), equality if x_l is in no D_y.
   No discretisation error, and only the levels AT the points y (not on the circles) enter. pi_y is positive harmonic in x (Harnack).
4. [tool] Harnack argument (S2*): y visited at time t2, z0 at time t0 < t2, |z0-y| <= kappa*rho, no visits in B(y,rho) during (t0,t2). Then
   h_{t0+1}(y) <= 3 kappa * psi_2(y) + 2a, psi_2 = mean level at time t2 of the nodes visited during (t0,t2) around y, a = self term O(1).
   So a place that is visited at t2 was at level O(1)+small*(rise) when its close neighbour z0 was visited.
5. [tool] elementary one-step loss: comparison of x_j with the last visits to the discs B(x_j, kappa^m), choice of m by pigeonholing:
   X <= delta*Y + C_delta (Y = number of nodes, weighted by the Green function, in the hole of the later stops).
## Tue 20:15 PT structure of the argument (doubling case first)

6. [identity (P)] For j < t put a(j,t) = h_j(x_t) (level at time j of the place visited at t), D(j,t) = log|w_t|_K - log|w_j|_K - sum_{j<i<t} log|x_j-x_i|,
   b(j,t) = D(j,t) + log(1/|x_j-x_t|) (level at time t of the place visited at j). Then a(j,t) + b(j,t) = sum_{j<i<t} log(|x_t-x_i|/|x_j-x_i|). a >= 0, b >= -C.
7. [tool, better than 3] point-charge harmonic measure: for a finite set S with mutual distances >= C0*eps_i the solution pi^z of
   sum_i pi_i k(i,i') = k(z,i') + c0(z), sum pi_i = 1, k(i,i') = log 1/|x_i-x_i'|, k(i,i) = log 1/eps_i, is >= 0 (C0 absolute). So the strategy "harmonic measure of the
   later nodes" is exact with centres; adding a node = Schur complement; the block estimate (second moment) can be done with this kernel, with eps = N^{-C}, N = LOCAL number of nodes.
8. Plan for sets with doubling equilibrium measure: B = sup of after-visit levels between consecutive visits at the same scale.
   (i) before-visit levels a <= C*B + C by the Harnack argument (tool 4); (ii) number N of nodes at the scale between consecutive visits is <= C(B+1);
   (iii) one-scale loss <= C log N * N^{1/2} + C N/log N + C log^2 N = o(B). So B <= o(B) + C, i.e. B bounded; sum over scales: T <= C log n.
   For non-doubling measures the loss per scale should be C log(mu(B(x,2r))/mu(B(x,r))), which telescopes.
## Tue 20:45 PT observations on far nodes

9. Exact jump identity with fixed stops J, levels only: for x = x_l and the window (l,t): X := D(l,t)+self - sum pi_s h_t(s), Y := sum_{i in (l,t)} G^J(x,x_i),
   Y = X + H + (t-l) c0^J(x), H = sum pi_s h_l(s). Block estimate X <= C (lambda Lambda Y)^{1/2} + C lambda Lambda, lambda, Lambda ~ log Y with local discs. So far nodes
   need not be counted; they enter only through levels at the stops and the hole rate (t-l) c0^J(x).
10. If J is itself a time window [t,t+Delta), then Delta*c0^J(x) <= h_t(x) + sum pi_s D~(s,t+Delta): the hole rate is bounded by levels, NO DOUBLING NEEDED.
    So windows of nodes are better stops than points chosen by scales. Possible route to all uniformly perfect sets.
## Tue 20:52 PT plan for ALL uniformly perfect sets (heuristic, no obstruction found yet)

11. Chain of jumps y_0=j -> y_1 -> ... -> N, y_{k+1} = first hit of J_{k+1} = last half of the remaining indices. W_k = number of Whitney scales of the complement of
    J_{k+1} crossed between y_k and y_{k+1} = log(d_k/d'_{k+1}), d_k = dist(y_k,J_{k+1}), d'_{k+1} = distance of y_{k+1} to the rest of J_{k+1}.
    Sum W_k telescopes up to sum log(d_{k+1}/d'_{k+1}), so sum (1+W_k) should be O(log n). Allowed loss: X_k <= A(1+W_k).
12. Y = number (Green weighted) of nodes placed in the J-hole of x_j during I. Claim: Y <= C A (W + log A) if the expected number is O(1):
    the hole has not been visited for v >= Y - O(1) units of its local time before j; during this time the surroundings must rise by v - O(1) relative to
    nothing (levels inside move in parallel, one inside place is at level 0 at both ends), but the rise is at most A*(W + log v).
13. One jump: X <= C sum over Whitney scales of Y_v^{alpha}, alpha < 1 (second moment method with local discs on each Whitney scale), so A <= C (A log A)^alpha + C.
    => A bounded => polynomial growth. To be written rigorously: (a) telescoping of W; (b) claim 12; (c) second moment with Whitney scales; (d) discs/centres.
## Tue 20:55 PT DECISION: write the doubling case first

Class: equilibrium measure mu doubling on F = supp mu (outer boundary), F uniformly perfect, nodes in F. This contains all Jordan polygons (re-entrant corners),
quasicircles, polygonal trees (letter T), finite unions of such sets. In this case all hole sizes are known up to factors Q^C (Q = the sup of the normalised after-visit levels),
and log(Q^C) losses are harmless. Normalisation to prove: B(j,t) := D(j,t) + log(1/rho(j,t)) <= Q (1+log^+ v(j,t)) + Q^{2/3} log^+(d_*/rho), v = local time,
d_* = typical spacing after t-j steps. Contradiction for large Q because one jump costs only Q^{1/2} polylog(Q) while log v decreases by a fixed amount.
Tool for the stops: representatives (latest node) of maximal isolated clusters of the nodes of the window; so they are terminal, separated, and have capacity density.
## Tue 20:58 PT doubling case: improved plan, no before-visit levels needed

14. Discrepancy bounds with stops s visited BEFORE time j (their after-visit levels at time j are bounded by Q log Q):
    (Disc+) z1 = x_{i1} visited at i1 > j: sum_{l in [j,i1)} G^S(z1,x_l) <= (i1-j) c0^S(z1) + sum pi_s B~(s,j) + C.
    (Disc-) z = x_i visited at i < j: (j-i) c0^S(z) <= sum_{l in (i,j)} G^S(z,x_l) + sum pi_s B~(s,j) + C + log(1/eps).
    So the number of nodes placed during I in a ball B(p,r) near x_j is <= C (Q log Q + |I| mu(B(p,Cr))), and <= C Q log Q / k in B(p, 2^{-k} d_*).
15. Local jump inequality with discs of relative radius exp(-lambda0), lambda0 = Q^{1/3}; nodes that come within C0*eps of a later kept node are skipped (cost <= C pi).
    Skipping cost <= C Q lambda0^{-1/2} polylog (second moment for clusters of n nodes: Y_class <= Y/n). Total loss of a jump <= Q^{5/6} polylog(Q) + (gain).
    => contradiction for large Q. Next: write all lemmas in detail (potential theory of point charges first).
## Tue 21:03 PT CORRECTION and new key point

16. [gap found in plan 8/12/14] After-visit levels D(i,t)+log(1/eps) at the CENTRE x_i are NOT bounded below by -C for eps ~ local spacing: x_i may be a tiny deep hole
    (circle, i = 2^m-1: D(i,2^m) = -(m-1) log 2). So the Harnack argument (4) and (Disc+) fail as written: "typical" places can be at a level H ~ log n while holes are at level 0.
    Consequence: Y (nodes placed in the J-hole of x_j during I) can be as large as H ~ typical level (when the typical level of the surroundings drops from H to 0 during I).
17. [new key point] But such events cannot repeat at consecutive steps of the chain: after the hole of x_j was filled with Y_k nodes and x_j ended at level X_k above the next stops,
    the next stops near it can receive only C(1+u+X_k) nodes, because otherwise the hole of x_j would be lowest again. So Y_{k+1} <= C(1+u+X_k) and X_k <= C Y_k^{1-c}:
    the sum of the X_k along the chain is <= C*(number of steps) + (one large initial term <= T^{1-c}). Then T <= C log n + T^{1-c}, i.e. T <= C log n.
    This is the statement to prove rigorously (it replaces the bound of the before-visit levels).
## Tue 21:07 PT idea: long jumps instead of many jumps

18. Separate jumps cost sum (lambda Lambda H_k)^{1/2}; ONE long jump over m dyadic blocks should cost only (lambda Lambda * H_total)^{1/2} + m*O(1), with H_total = level at time j
    of the last stops <= T (not the sum of the H_k). If the gain terms -c are kept (nodes with s_l q_l >= 1 cost nothing), this could give T <= C lambda Lambda + C (lambda Lambda T)^{1/2}
    in one step, i.e. T <= C log^2 n with global discs, and T <= C log n with local discs. To check: second moment method for the nodes with s_l q_l < 1 only,
    first moment bounded by levels only (no hole rates).
## Tue 21:09 PT COUNTEREXAMPLE CANDIDATE (nested circles with openings)

19. The claim Y_{k+1} <= C(1+u+X_k) of item 17 FAILS for nested circles: nodes on an outer circle raise everything inside by the same amount.
    Scenario: circles C_1 (outer), ..., C_R (inner), radii 2^{-i}, harmonic measure ~ 2^{-i}, numbers of nodes at time N: nu_i = 2^{m_i} + 2^k - 1.
    Circle C_i gets its last 2^k-1 nodes just before C_{i-1} gets its last ones, etc.; each circle ends with local depth k log 2 and the mean levels ADD UP:
    level(C_R) ~ R k log 2. The plateau of a full circle (nu = 2^m) has height m log 2, so 2^k ~ m/(log m)^2 is possible: depth ~ log n * loglog n ?
    To be tested in the reduced model: F_i - F_{i-1} = log 2 * (N_{>=i} - t mu_{>=i}), next node on the circle with the smallest F_i - log2*s_2(nu_i).
## Tue 21:13 PT !!! THE SCENARIO WORKS IN THE REDUCED MODEL: polynomial growth is probably FALSE for general K

20. code_B/chain_scan.cpp: nested circles, radii ratio e^{0.7}, harmonic measure of C_i ~ 2^{-i}, every circle becomes full (nu_i = multiple of a high power of 2, plateau
    height P) at the time N - K/mu_i. Result (R = 12 circles, P = 38, K = 8): final mean levels 0.7 1.4 2.1 2.8 3.5 4.2 6.3 8.3 10.4 12.5 14.6 16.0, i.e. an increment
    k log 2 = 2.08 per circle with k = 3 (each circle gets 2^k - 1 or 2^k new nodes just before the next larger one gets its nodes). k can be taken ~ log P - O(loglog P).
    So depth ~ R*log P with R, P ~ log n: depth ~ c log n * loglog n, i.e. Lambda_n >= n^{c loglog n} for suitable K (uniformly perfect!).
    Plan: rigorous counterexample. For tau < 1 the tolerance can be used to steer the sequence; for tau = 1 the design of K must be exact/robust.
## Tue 21:15 PT The counterexample FAILS in the plane (reduced model not realisable)

21. In the reduced model the circles interact like full circles (a new node on C_{i-1} raises C_i as much as C_{i-1} itself, kappa = 1), but the harmonic measures decrease only
    by a factor q = 2 per circle. In the plane the two are linked: if Brownian motion passes C_{i-1} with probability eps, then the rates drop by q ~ 1/eps AND the nodes of C_{i-1} raise
    C_i only by (1-eps). Hence Y(1-kappa) <= X + C, Y <= C q log q, loss per circle <= log q + loglog q + C, and the product of the q's is <= n: total O(log n).
    (The equilibrium measure must be in the kernel of the interaction matrix; the reduced model violates this.) So no contradiction to polynomial growth.
22. Consequence for the proof: the recursion is (1-kappa_k) Y_{k+1} <= C (1+u+X_k); in the doubling case kappa <= 1-c. With tiny holes one gets only the summed version
    sum_k Y_k <= C (T + sum X_k + number of steps), which is enough (Hoelder): T <= C log n. Back to the proof of the doubling case.
## Tue 21:25 PT MAIN IDEA FOR THE DOUBLING CASE (looks complete up to local discs)

23. Record chain from x_j: exact identity D~(j,N) = E sum over records l of (lambda_l - m_l - H_l), H_l = E h_l(next record), m_l = (N-l) c^{E_{>l}}(x_l).
    VISIBILITY: for x = x_l and l < t <= b (b = middle of (l,N]) let Psi >= 0 be harmonic off E_{>=t} with values h_l(x_s) >= 0 at the nodes s >= t and logarithmic
    growth (N-l) at infinity. Psi(x) = H^{(t)} + (N-l) c^{(>=t)}(x). H_l + m_l is the part of Psi(x) carried by the paths that do not meet the nodes i in (l,t) before.
    If the direct part is >= c2 * Psi(x) (true when the nodes in (l,t), being points of K outside a disc about x, cannot shield x: DOUBLING of mu), then
      H_l + m_l >= c2 (Y^{(t)} - X^{(t)}) >= c2 (Y - C (lambda Lambda Y)^{1/2} - C lambda Lambda),  Y^{(t)} = sum_{i in (l,t)} G^{>=t}(x,x_i).
    So a record with positive loss (H_l + m_l < lambda_l) has Y^{(b)} <= C, hence the expected number of further records in its block is <= C.
    => expected number of records with positive loss <= C per dyadic block => D~(j,N) <= C lambda log n. No "typical level", no additivity needed.
    For full circles around x the direct part is only ~ 1/(1+Y), consistent with the logarithmic loss there.
24. DECISION (3 hours): a full proof for the class "mu doubling" (all polygons, quasicircles, letter T, ...) looks realistic. General K: open (needs the log-budget for shielding).
    To do now: (a) visibility lemma, (b) local discs so that lambda, Lambda = O(1).
## Tue 21:35 PT KEY LEMMA (doubling case), cleaner than 23

25. For a node a (time a) and a horizon N let d = distance of x_a to the later nodes, n_k = number of later nodes in B(x_a, 2^k d), H_a + m_a = value at x_a of the positive
    harmonic function A off the later nodes with values h_a(x_s) at the nodes s and growth (N-a) log|z|.
    KEY LEMMA: H_a + m_a >= c 2^{-Ck} n_k - C (loss of the after-visit levels in the ball).
    Proof: f = h_a - h_N = A - A' (A' has the values of the after-visit levels). Jensen: mean of f over the circle of radius 2^{k+1}d minus f(x_a) = int (nu - (N-a)mu)(B(x_a,t)) dt/t
    >= c n_k - C (N-a) mu(B(x_a,2^{k+1}d)) >= c n_k - C 2^{Ck} A(x_a)   (doubling: (N-a)c(x_a) >= c (N-a) mu(B(x_a,d/2))). And A(x_a) >= c 2^{-Ck} * mean of A over the circle
    (visibility, since the nodes lie on K and mu is doubling). So a step of the record chain with positive cost has only O(1) later nodes at each comparable scale.
26. Left: number of positive-cost records along the chain <= C log n by a potential function (log of the remaining time and log d), local discs for clusters.
## Tue 21:46 PT COMPLETE PARTIAL RESULT IN REACH: polynomial bound for the norms, ALL uniformly perfect K

27. THEOREM N (target): for every uniformly perfect K and every tau-Leja sequence ||w_n||_K <= C n^C cap(K)^n. (Known: exp(C log^2 n).) Proof idea:
    start of the descent at infinity; there p_l = q_l (hitting probability = rate), so the cost of the node l is q_l (lambda_l + ell) - s_l lambda_l q_l^2 <= (lambda_l+ell)^2/(4 s_l lambda_l).
    LOCAL DISCS SOLVED: dyadic blocks; radius of the disc about x_i = eta * (upper end of the first gap, of ratio 1/eta^2, in the distances from x_i to the other nodes of the block set,
    below the distance to the LATER nodes). Then every earlier node is either inside the disc (cost <= 0) or at distance >= eps_i/eta (separated: exact point-charge calculus).
    lambda_i <= C (1 + M_i), M_i = number of occupied scales, and sum_i M_i <= C * (number of nodes) (each node is the latest one in an annulus for at most C centres). So the mean of
    lambda_i is O(1) and each block costs O(1). Change of the radii between two blocks: the same trick, since d(-log cap)/d log(1/eps_i) = pi_i^2.
    Consequences: for EVERY n the geometric mean of ||L_{k,n}|| over k < n is <= n^C; sums x_0^m+...+x_{n-1}^m = n int t^m dmu + O(log n).
28. The same adaptive radii should be used for the doubling case.
## Tue 21:59 PT norms: the energy identity of the chain (this makes the norm theorem almost trivial up to one point)

29. CHAIN + ENERGY. Chain with increasing indices, from i to the harmonic measure (point charges) of the later nodes, radii eps^{(r)} in the dyadic block r. nu_l = law of the first
    index >= l, p_l = P(l visited), c_l = rate of the hole of l (later nodes), lambda_l = self energy. Then exactly
       I(nu_{l+1}) = I(nu_l) - lambda_l p_l^2 + 2 p_l c_l,        I = energy with the radii of the block,
    and a change of radii changes I by sum nu_j^2 Lambda_j and the cost by sum nu_j Lambda_j. Since I + log cap K >= -C 2^{-r}, for the start at infinity:
       log(||w_N||/cap^N) <= sum_r C (1 + mean of lambda over the block).
    So polynomial norms <=> the mean of the self energies lambda_l = O(1) (or: overpopulated small regions cost O(1) per block). Crude version: overpopulated regions with n
    nodes cost <= n^{1/2} each, there are <= 2^r/n of them; with n <= C log^4 n (known window estimate) this gives log N * loglog N; O(1) needs the gain H.
## Tue 22:02 PT status of the doubling case; a simpler idea for 1-dimensional sets

30. Doubling case, refined plan: per block the chain costs O(1) if (I) the net cost of the climb from the hole scale d_s to the hole scale of the next block is <= C per occupied scale
    (KEY LEMMA 25 pays the crowds at comparable scale), (II) E(number of occupied later scales below the landing scale) <= C (to land deep one must pass later nodes at every scale:
    probability theta^M). The induction for (I) is not finished: clusters inside clusters. Plausible, but long.
31. Idea: for sets that are locally finite unions of arcs (polygons with re-entrant corners, letter T, crosses) perhaps the recursion B_{j+1}(z) = min(B_j(z),B_j(X_j)) + log|X_j-z| - log|X_j-y|
    is <= C log(D/Delta) for ARBITRARY sequences (as on the line and on the circle), i.e. a deterministic Key Lemma for finite unions of segments. Test numerically first.
## Tue 22:06 PT NUMERICS: a deterministic Key Lemma for finite unions of segments seems TRUE

32. code_B/arb_seq.cpp: maximum of B over ARBITRARY orders of the points k/m on each ray (annealing), divided by log(D/delta), m = 4, 8, 16:
    line 1.90 1.77 1.75; T (branch point) 2.45 2.37 2.19; Y 2.70 2.50 2.48; cross 3.58 3.31 3.01; 6-star 4.70 4.42 4.00; corners of angle pi/4, pi/2, 3pi/4 (m = 8,16,24): 0.96-0.99,
    1.33-1.28, 1.67-1.60; circle 1.56-1.59. So the ratio does not grow. For such sets polynomial growth would follow for ALL separated sequences (no greedy property, no doubling):
    all polygons (re-entrant corners too), letter T, all polygonal trees and graphs, for all tau-Leja sequences with nodes on the graph.
    Natural strategy: finitely many references per dyadic scale and per branch, updated O(log(D/Delta)) times, costs <= 0 for all other nodes (linear programming, as for the line).
## Tue 22:12 PT closed polygons: the deterministic lemma also holds numerically; a provable extension: the letter T

33. arb_seq on closed polygons, base point at the re-entrant vertex of an L-shape: max B = 4.58, 5.48, 6.32 for m = 3, 6, 12 (slope 1.26 per log 2 of refinement); sharp re-entrant
    corner 3.97, 4.82, 5.85; square 1.68, 2.47, 3.36. So also there arbitrary separated sequences seem to have B <= C log(D/Delta).
34. LP (code_B/lp_refs.py) at a vertex with one reference per ray: feasible with strict gain for two rays of ANY angle and for the T-vertex (rays 0, pi, -pi/2); Y needs far references;
    cross and 6-star infeasible with finitely many references per scale.
35. PROVABLE EXTENSION of the audited method (reference measure lambda, Part I of leja-general-2): it needs at every point y of Gamma a first order gain g(q+) >= c u at q+ = y + u nu.
    This holds whenever the exterior has a sector of angle >= pi at y; the opposite point q- = y - u nu may lie ON Gamma. So letter T (and H, E, F, all polygonal trees whose
    branch points are of T type) should follow. To be written if the general case does not close.
## Tue 22:32 PT more facts

36. CORRECTION to 35: the letter T is NOT covered by the audited method: for y on the stem near the branch point both sides see only sectors of angle pi/2 (exponent kappa = 2 > 1),
    exactly as at a re-entrant corner. So T and re-entrant corners are the same difficulty: kappa > 1 at a vertex, far mass per scale does not decay.
37. A contraction argument for one-scale pairs (doubling case): Q1 = sup of the after-visit levels b(j,t) with no visits near x_j in between. Stop at x_t (level 0) with probability
    c0, other stops have level <= Q1 + C, crowd of M nodes costs <= M^{1/2} polylog(M), M <= C Q1 log Q1 by the KEY LEMMA. So Q1 <= (1-c0)(Q1+C) + Q1^{1/2+} : bounded.
    Gap: landing nodes that are not isolated (depth) and far scales (counts grow like C_d^i, absorption only theta^i).
## Tue 22:39 PT !!! COMPLETE SCHEME for the doubling case (all steps identified; to be written and checked)

38. PLACES instead of nodes. V_z(t) = h_t(z), z in F. Delta := sup of V_z(t) - V_z(s) over all z, rho, s < t with no node in B(z,rho) at the times in [s,t) and |x_t - z| <= Theta rho.
    (i) Chain from z (exact harmonic measure of the nodes of the window, point charges with radii r*exp(-polylog(Delta)); nodes too close to later ones are skipped at the cost C pi).
    (ii) Near ball B(z,C1 rho): continue the chain until it meets the disc about x_t (level 0, rise <= 0) - probability >= c0 - or leaves the ball; number of records <= C n^{1/2} polylog(n)
         (second moment), n = number of window nodes there.
    (iii) A landing node sigma (time sigma, distance r to x_t): let sigma' = last visitor of B(sigma,kappa0 r) before t. After sigma' the PLACE sigma rises at most Delta. Between sigma and
         sigma' the chain from sigma meets the disc about x_{sigma'} (level 0) before it leaves B(sigma,r) with probability >= 1 - eps1, eps1 = C log(1/kappa2)/log(1/kappa0) small.
         So value(sigma) <= (1+c0/8) Delta + C n(sigma)^{1/2} polylog.
    (iv) KEY LEMMA (Jensen + doubling visibility): u_i(z) n_i(z) <= C (Delta+1), n_i = window nodes in B(z,2^i rho), u_i = P_z(reach distance 2^i rho before the window nodes).
         So E n(sigma)^{1/2} polylog <= sum (u_i-u_{i+1}) (C Delta/u_i)^{1/2} polylog <= C Delta^{1/2} polylog(Delta).
    => Delta <= (1-c0)(1+c0/8) Delta + C Delta^{1/2} polylog(Delta) + C Delta/log(Delta) => Delta <= C.
    Then summation over the scales: D(j,N) <= C log n, polynomial growth for all K with doubling mu on a uniformly perfect outer boundary.
## Tue 22:59 PT numerics for sets that are not 1-dimensional (evidence only)

39. arb_seq, corner Cantor dust, base point at a CORNER (exposed, says nothing about shielded points), 63 points, ratio 0.25/0.33/0.40/0.45: max B/log(D/delta) = 1.11, 1.18, 1.15, 1.14;
    square grid, base at a corner, m = 3,5,7,9: 1.11, 1.16, 1.16, 1.15.
    Same with an INTERIOR base point (added shapes dustc, gridc; base of dustc = the node most surrounded in the four quadrants, my choice of rule):
    dust 63 points, ratio 0.25/0.33/0.40/0.45: 1.70, 2.44, 3.09, 2.45; 255 points, 0.25/0.40/0.45: 1.69, 1.99, 2.41; grid m = 3,5,7,9 (centre): max B 2.77, 6.29, 8.69, 8.89 (ratio 8.0, 6.0, 6.0, 5.1).
    Annealing gives only lower bounds for the maximum (the runs with many points are not converged), so a falling ratio is not evidence of boundedness for the grid. One run per case.
    The heading of item 38 says "complete scheme": it is a plan, NOTHING in it is proved yet.
## Tue 23:22 PT check of the plan 38: one step was FALSE, and a repair

40. Report draft with complete proofs of Tools A-E saved in constructor_B.md (identities also checked numerically, code_B/checkA-C.py).
41. Step (iv) of 38 (u_i n_i <= C(Delta+1)) is FALSE in general: Brownian motion can also escape through the INSIDE of K (the nodes are points). At a re-entrant corner with exterior angle beta < pi
    the inside route has probability 2^{-i pi/(2pi-beta)}, while n_i ~ 2^{i pi/beta} Delta. Even with n^{1/2} the sum diverges for beta < 2pi/3. The same for quasi-arcs with sides of varying angles.
42. REPAIR (no visibility needed): outside the near ball stop at ALL places of K. A landing place sigma at distance R = 2^i rho has two bounds of its value:
      (1+small) Delta + C n^{1/2} polylog(n)    (near scales, i <= i0),      C Delta (1 + log(R/d_sigma))    (far scales; sum over the scales between d_sigma and R),
    d_sigma = distance to the window nodes. P(scale i) <= C theta^i by capacity density; E log(R/d_sigma) <= C(1+log n_i) <= C(i + log Delta).
    With i0 = C loglog Delta: far part <= small*Delta, near part has n_i <= C_d^{i0} Delta = Delta polylog(Delta). Only doubling of mu and capacity density are used.
    Hole rate: (t-s) mu(B(z,rho)) <= C (t-s) c^S(z) <= C (bound of the values), because B(z,rho) contains no stops.
## Tue 23:25 PT the repair 42 is not enough either; NEW PLAN: bootstrap from the known polylog theorem

43. Problem in 42: near scales. The value of a landing place at distance r is only bounded by about Q log(r/d), and P(leave) ~ 1/log(r/rho): the profile Q log(r/rho) is harmonic,
    so probabilities alone give no contraction. The clusters at the target y are harmless (nodes deep inside the disc of y have cost <= 0; radius by pigeonholing).
44. NEW PLAN (doubling mu). Delta = sup of one-scale rises (normalised: h_t(q)-h_s(q)-log^+(rho/|q-x_s|), no node x_i, s<i<t, in B(q,rho), |x_t-q| <= Theta rho).
    (a) hole rate + Jensen + doubling: the number n of window nodes in B(q, Delta^A rho) is <= Delta^C.
    (b) LOCAL version of the known polylog theorem (all uniformly perfect K: D(j,N) <= C log^4 N): rise <= C log^4(n) + C, n = number of window nodes near q.
    => Delta <= C log^4(Delta) + C => Delta <= C. Then summation over the scales gives D(j,N) <= C log N.
    To check: does the proof of the polylog theorem localise? far landing places have value <= C Delta log Delta and must have probability <= Delta^{-2}.
## Tue 23:30 PT plan 44 made precise (doubling mu)

45. Read the proof of the polylog theorem (paper, Section 8): block I=[t-2^{k+1},t-2^k), E = discs of the later nodes; cost of the block <= C(k1 k2 Y)^{1/2} + C k1 k2, Y = sum_{i in I} g_E(x_i,x),
    k1 = self-energy, k2 = number of dyadic classes of hitting probabilities. Localised: k1, k2 <= C log Delta if the discs have radius Delta^{-A} rho_u, rho_u = spacing for u = t-l remaining steps,
    u mu(B(x,rho_u(x))) = 1.
46. (a) n <= Delta^C is NOT automatic: the typical level H may be >> Delta (up to log N), then the number of window nodes near q can be ~ H. But: at a record l with H_l + m_l >= K Delta log Delta
    the net cost is so negative that the value of l is <= 0. So one may assume H_l + m_l <= K Delta log Delta at every record, hence Y <= C Delta log Delta (Y = X + H + m) and each block costs
    <= Delta^{1/2} polylog(Delta), independent of H.
    (b) the target y is hit with probability >= c in every group of C log Delta blocks, so the expected number of blocks is <= C log Delta.
    => Delta <= Delta^{1/2} polylog(Delta), Delta <= C. To write: values far away (V2), discrepancy (Jensen + doubling), clusters (latest representatives, pigeonholed radii), block lemma.
## Tue 23:37 PT check of 46: the gap is the CROWD (excess of nodes in a region that was not visited for long)

47. In 46(a) the numbers H_l, m_l belong to ALL later nodes (block nodes included), but Y = sum_{i in I} G^E(z,x_i) belongs to E = nodes of the later blocks. Y = V(z) - W + H^E + m^E, and H^E can be large
    (typical level >> Delta) although H_l + m_l is small, if the block nodes shield z. So 46 is incomplete: Y <= C Delta log Delta is not proved when a crowd of n >> Delta^C nodes lies around z.
48. Useful exact facts (places as stops, E = F outside a ball B around z, omega_z = harmonic measure of the complement of E):
      h_t(z) = int h_t d omega_z + sum_{i<t, x_i in B} G^E(z,x_i) - t c_E(z).
    (i) at z = x_t:  sum_{i<t} G^E(x_t,x_i) <= ell + t c_E(x_t): near a new node there are at most C(ell + t mu(B)) older ones (absolute, no induction).
    (ii) Rise of z over [s,t) without visits to B(z,rho): V(z) = L_t - L_s - m, L = typical level near z at scale rho. So Delta <-> increase of the TYPICAL level near a new node in one unit of local time.
    (iii) crowd of n nodes in B during [s,t) => typical level outside falls by >= c n: at time s the region was a deep hole (drought of >= c n local time units before s).
49. The block lemma can be made free of the number of nodes: sum over classes of comparable gamma of P(class is hit) <= C kappa (each visit to a class is followed by absorption with probability >= c/kappa).
    Clusters: radii by an exponential-growth pigeonhole; cost of the critical nodes <= Delta^{-C} * (Green sum). Both ingredients look fine.
## Wed 00:00 PT norms (ML3) reconsidered; decision to attack ML1 next

50. Skipped nodes in the chain from infinity: total cost of a skipped node i is c^{S_{>i}}(x_i) (telescoping by Lemma 3), <= 0 if x_i is deep in the disc of a later kept node.
    Kept nodes: cost c_l (1 + ell/lambda_l) - s_l c_l^2/lambda_l, so a large lambda_l is harmless when c_l <= C/s_l. A single system of radii costs log^2 N (old blocks are denser), so the radii
    must grow from block to block; the open point is a later node sigma' whose disc should grow over an earlier node sigma that still carries mass (pairs at distance << spacing). Worst case of
    such pairs in every block is not excluded: only P_N <= C log N loglog N seems to follow. Not finished.
51. ML1 (arbitrary separated orders on finite unions of segments) has no typical-level problem, because it does not use the greedy dynamics at all. It is the best remaining chance for
    polygons with re-entrant corners, letter T and all polygonal graphs. Next: look for an explicit strategy.
## Wed 00:12 PT !!! NEW IDEA FOR ML1: a MARKOV PROCESS on Gamma that hits points

52. Consistency of the reference measures (mass may only move to the new node) is AUTOMATIC if the reference at each index is the law of a strong Markov process Z on Gamma, started at y and stopped
    when it hits the set E of later nodes. Z must hit points: Z = 1-dimensional diffusion along Gamma + jumps. If the generator A satisfies
        (G)   A_z log|X-z| <= - slack(z,X) < 0     for all z, X in Gamma, z != X,
    then for EVERY set E the cost E log|X-Z_{T_E}| - log|X-y| is <= 0 for all nodes X that Z does not cross. On a line A = d^2/ds^2 works: this is the two-reference strategy of the real Key Lemma.
53. On a polygon: A f(z) = f''(z) + int (f(z')-f(z)) lambda_z(dz'). f_X'' = -cos(2 phi)/|X-z|^2 has the wrong sign for X seen from z at an angle phi in (45,135) degrees from the side.
    EXISTENCE of lambda_z by LP duality: it fails only if there is nu >= 0 on Gamma\{z} with U^nu <= U^nu(z) on Gamma, impossible by the maximum principle (z in the outer boundary).
    Quantitative form by compactness + scaling near the vertices (rates d^{-2}, d = distance to the vertex); slack (d/|X-z|)^p with p > largest sector exponent.
54. LP numerics (lp_reent.py, lp_far.py, lp_vertex.py): L-shape, y on a side near the re-entrant vertex, hole of size h, dense later nodes: there IS a probability on the later nodes with all costs <= 0
    outside 0.8*hole; minimal far mass ~ h^2 (1.9e-3, 5.9e-4, 1.5e-4, 3.7e-5 for h = .04,.02,.01,.005). At the vertex itself the values are below the discretisation error (undecided).
55. Then the cost of the nodes that split gaps must be summed: far masses decay with the hole size, so O(1) per dyadic hole scale is expected => B <= C log(D/Delta).
## Wed 00:15 PT Markov process proof: bookkeeping checked on paper (Gamma = finite union of segments)

56. Let E_i = {x_i,...,x_N}, T_i = hitting time of E_i by Z from y = x_j, pi_i = law of Z_{T_i}, H_i = int h_i dpi_i. Then T_i <= T_{i+1}, pi_{i+1} >= pi_i - pi_i(x_i) delta_{x_i}, h_i >= 0 on K, so
      D(j,N) <= C + ell + sum_{j<i<N} ( cost_i + ell p_i ),  cost_i = E log|x_i - Z_{T_{i+1}}| - log|x_i - y|,  p_i = P(Z hits x_i before E_{i+1}).
57. Cost of X in a gap J of E (y not in J): <= C omega_J - E int_0^T slack(Z_s,X) ds, omega_J = expected number of jumps that land in J; it is <= 0 if X is within eta|J| of an end of J
    (then also ell p_i is compensated). Gap containing y: cost <= C (1 + log(|J|/|X-y|)).
58. At every time s compare: jumps into J at rate C d^{-2} (|J|/t)(d/t)^{kappa'}, slack c d^{-2} (d/t)^p, t = |X-Z_s|, d = distance of Z_s to the vertex. Only gaps with |J|/t >= c (d/t)^{p-kappa'} count;
    sum over them <= C sum_t (d/t)^{kappa'} log(t/d) <= C, and only over scales t that the path has not yet covered. (G) with X = v gives log|Z-v| a downward drift, so the number of
    time units in which new scales are seen is <= C log(1/delta). => B <= C log(1/delta).
59. A node y may be moved by delta/10 (cost <= C log(1/delta), because Gamma is 1-dimensional). Near a vertex (distance < delta/4) Z re-enters by a jump with the static law (S).
    TO PROVE: existence of lambda_z with (G), density and tail bounds, uniform near the vertices (duality + compactness).
## Wed 00:17 PT !!!! EXPLICIT GENERATOR (no duality needed): all polygons, letter T, Y

60. Let P(z,z') be the kernel of the trace of planar Brownian motion on Gamma (sum over the sides of the normal derivatives of the Poisson kernels), A_C f(z) = int (f(z')-f(z)) P(z,z') dz' (Dirichlet-to-Neumann).
    With f_X = log|X-.|, X in Gamma:  A_C f_X = 2 pi delta_X - 2 pi mu'  on Gamma. So for every function R on Gamma, psi = (1/2pi) A_C R satisfies
          int psi = 0,      int log|X-z'| psi(z') dz' = R(X) - int R dmu.
61. GENERATOR:  A = A_C + b(z) d^2/ds^2 + psi_z,   b(z) = eps d(z), d = distance to the vertices,   psi_z = (1/2pi) A_C R_z,   int R_z dmu = 0. Then
          A f_X(z) = -2 pi mu'(z) + b Re(-tau^2/(X-z)^2) + R_z(X).
    Choose R_z(X) = b Re(tau^2/(X-z)^2) - slack for |X-z| > c d (cancels the bad sign), and smaller than b/|X-z|^2 - slack near z, with mean 0 (possible: the mean over |X-z| > r_1 of the first term is
    about 2 b mu'(z)/r_1 > 0). Then A f_X(z) <= - slack for ALL X in Gamma \ {z}: condition (G).
    POSITIVITY of the jump density P(z,z') + psi_z(z'): psi_z(z') = O(eps d t^{-3}) + O(eps) P(z,z') at distance t >> d, and P(z,z') >= c d^{kappa-1} t^{-kappa-1}, kappa = pi/(angle of the common sector).
    OK for eps small if any two sides at a vertex have a common sector with kappa <= 2: ALL corners (one of the two angles is >= pi), end points, triple points with angles >= pi/2 (T, Y).
    Not covered as it stands: cross (opposite rays have no common sector), stars with narrow sectors.
    => target theorem: polynomial growth for all polygons (re-entrant corners), polygonal arcs, letter T, ... for tau-Leja sequences with points on the outer boundary. NOW WRITE ALL DETAILS.
## Wed 00:20 PT positivity of the jump density: exact cancellation

62. With q_z(X) = Re(tau^2/(X-z)^2), chi = cutoff (0 for |X-z| < c_* d/2, 1 for |X-z| > c_* d), S = slack >= 0:   R_z = b [ chi q_z - c_1 chi S - a_z d^{-2} (1-chi) ],  a_z fixed by int R_z dmu = 0.
    q_z is the boundary value of Q(w) = Re(tau^2/(w-z)^2), harmonic on BOTH sides of Gamma, so its two normal derivatives at z' cancel. Hence
       A_C[chi q_z](z') = (m_0/d) P(z',z) + small,  A_C[1-chi](z') = m_1 d P(z',z)(1+small),  and m_0 - a_z m_1 = O(c_*) + O(c_1).
    So psi_z(z') = O(eps) P(z,z') - (b c_1/2pi) A_C[chi S](z'): no condition kappa <= 2 is needed for this part. (Corrects item 61, where absolute values were taken.)
    For S = d^{-2} min((d/t)^2,(d/t)^p), p > all sector exponents pi/angle:  A_C[chi S](z') <= (C/d) P(z,z') if z, z' lie on curves WITHOUT branch points. For branch points (T, stars) S must be chosen
    with a peak at the vertex; later.
63. mean zero: int chi q_z dmu = - pv int m'(s)/s ds, m = (1-chi) mu', which is >= mu'(z)/(c_* d) for c_* small. So a_z in [0, C c_*^{-2}] for c_1 small.
64. Vertices: Z never reaches a vertex by diffusion; inside B(v,delta_1) (no nodes there) let Z jump with the harmonic measure omega_z of Gamma\B(v,delta_1): cost = - g_{E'}(z) <= 0 exactly.
PLAN: write the theorem for Gamma = finite disjoint union of closed polygons and polygonal arcs with arbitrary angles in (0,2pi): includes the L-shape and all re-entrant corners.
## Wed 00:23 PT NUMERICAL CONFIRMATION of the generator + complete proof of its properties on paper

65. gen_check.py (L-shape, 1108 graded panels, A_C from the inverse of the log matrix): for eps = 1, c_* = 0.5, c_1 = 0.05, p = 3 the minimum of psi_z/P(z,.) is between -6.1 and -6.5 for z at distance
    0.5, 0.3, 0.1, 0.03, 0.01 from convex and re-entrant vertices (uniform!), and -8.7 at d = 0.001 (attained next to another vertex, where the mesh is coarsest). So eps = 1/20 gives a positive jump density. a_z = 6.5 - 6.9.
66. Exact formulas (proved): l_z[phi] := int log|s| d^2/ds^2[(1-chi)phi] ds. Then A_C[chi q_z](z') = l_z[P(z',.)], int chi q_z dmu = l_z[mu'], l_z[phi] = (m_0/d) phi(z)(1+O(c_*^2)) for phi = P(z',.) or mu'.
    |A_C S_z(z')| <= (C/d) P(z,z') by the behaviour r^{kappa-1} at the vertices (both sectors at a corner are common to both rays; one of the two exponents is <= 1). S_z is taken constant on the
    other components of Gamma. => |psi_z| <= C eps P(z,.) everywhere. Existence of the generator is DONE for disjoint unions of polygons and polygonal arcs with any angles in (0,2pi).
    K may be any uniformly perfect set whose nodes lie on Gamma (only h_i >= 0 at the nodes is used).
67. NEXT: write-up: (1) kernel lemmas, (2) generator, (3) truncated jump-diffusion Z, (4) costs of nodes in gaps, (5) summation.
## Wed 00:25 PT process and cost estimates (paper check)

68. Finite activity: remove the jumps |z'-z| < rho_0 d, add the diffusion 2 rho_0 d/pi and correct the moments of order 1,3,4,..,m-1 (m > p) by a small change of the jump density on rho_0 d < |s| < K rho_0 d.
    The error is <= C rho_0^{m-1} d^{-1} (d/t)^m, absorbed by the slack. Result: A f = beta f'' + int (f(z')-f(z)) J(z,z') dz', beta ~ d, P/4 <= J <= 4P for |z'-z| >= rho_0 d, J = 0 below, and
    (G') A f_X(z) <= -c d s_z(X) for all X != z.
69. Exact cost formula: F = beta G (G = occupation density of Z before T_E), F'' = Lambda G - a - delta_y + (positive atoms at E), a = arrival density of the jumps. For X in a gap of size g <= c d_X, y far:
    cost_X <= C g a(X) - c int_{|z-X|>g} d(z) s_z(X) G(z) dz;   cost_X + ell p_X <= 0 if X is within eta g of an end of the gap (the log divergence -g a log(g/xi) wins).
70. Nodes that split gaps (distance >= eta g from both ends): at every place w at most C(eta) splits per dyadic size. Hence sum of their costs <= C E int d(Z_s)^{-1} (over scales not yet covered) ds.
    Nodes in LARGE gaps (g >= c d_X): at most C per vertex, ray and dyadic scale, i.e. <= C log(1/delta) in total; each should cost <= C + log ratio of the hole (telescopes).
    LEFT: hitting estimates by scales around the vertices for these two sums.
## Wed 00:28 PT summation: all steps identified for polygons and arcs with arbitrary angles

71. Classes of nodes X = x_i (E = E_{i+1}, d_X = distance to the vertices): 
    L-nodes: no later node within eta d_X; at most C per ray and dyadic scale, so <= C log(1/delta). LEMMA L: cost <= C(1 + log^+(dist(X,E)/d_X)) + y-term; the logs telescope (r_i = min distance of the later
    nodes to v). Proof: f_X(Z) is a supermartingale until Z enters B(X,c d_X), and E_w log^+(|X-Z_T|/D) <= C for D = dist(X,E).
    Creeping nodes: cost + ell p <= 0.   Splitting nodes in small gaps: cost_i + ell p_i <= E int_0^{T_i} [C g_i P~(Z_s,x_i) - c d s_{Z_s}(x_i)]^+ ds; before T_i the path has NOT covered x_i.
    y-terms: sum <= sum log(h_i/h_{i+1}) + C (number of dyadic distances) <= C log(1/delta).
72. LEMMA R: for every region R = (ray, dyadic annulus): E int_0^{tau_R} kappa_{Z_s}(R) ds <= C, tau_R = time when R is covered by the path, kappa_z(R) = int_R P~(z,w) log^+(C d_w/theta_z(w)) dw.
    Reason: every arrival in R covers R with probability >= c; the log factor is harmless because A |z-v|^q >= c |z-v|^{q-1} for q = kappa_min/2 (A_C r^q = q r^{q-1}(tan(q a_1/2)+tan(q a_2/2)) > 0),
    so the time spent at scales d << t before reaching scale t is at most (t/d)^q, and the jump rate is (d/t)^{kappa_min}. Large scales do not contribute (theta > d_w).
    Number of regions <= C log(1/delta)  =>  D(j,N) <= C log N.
## Wed 00:30 PT SIMPLER GENERATOR (exact, finite activity) - version to be written up

73. A f(z) = eps d f''(z) + (1/rho)[ int f d(omega-bar_z) - f(z) ] + int f psi_z,  rho = rho_0 d(z), omega-bar_z = average over u in [1,2] of the harmonic measure from z of Gamma\B(z,u rho).
    For |X-z| >= 2rho the middle term is - average of g_{Gamma\B(z,u rho)}(z)/rho <= 0 EXACTLY. For |X-z| < 2 rho the diffusion term - eps d/|X-z|^2 dominates (rho_0 << eps).
    (1/rho) omega-bar_z(dz') >= c_0 P(z,z') dz' for |z'-z| >= 2 rho with c_0 independent of rho_0 (slit plane: exactly r/2 * P * |s|/sqrt(s^2-r^2)).
    psi_z >= 0 for |z'-z| <= c_* d/2, because R_z + b a_z d^{-2} = b chi (q_z + a_z d^{-2} - c_1 S_z) >= 0 (a_z >= 1/c_*^2 roughly, q_z >= -1/(16 c_*^2 d^2) off the edge). So the jump kernel is >= 0 everywhere.
    No moment matching (68) is needed.
74. Exact formula: int f d omega_z^r - f(z) = (1/2pi) int_{hole} g_{Gamma\B(z,r)}(z,s) A_C f(s) ds. Hence A |z-v|^q >= c |z-v|^{q-1} (q = kappa_min/2), and from (G') with X = v: A |z-v|^{q_1} <= -c|z-v|^{q_1-1} (q_1 small).
75. LEMMA L2 (E_w log^+(|X-Z_T|/D) <= C, D = max(d_X, dist(v,E))): geometric trials with these two Lyapunov functions.
## Wed 00:33 PT final structure of the proof (to be written now)

76. Jump kernel J(z,w) is comparable to P~(z,w) (= P for |w-z| >= c_* d, d^{-2} below) from ABOVE AND BELOW (psi_z >= c eps d^{-2} near z). So arrival densities are comparable on intervals of length <= c_3 d_X.
77. Cost via local excursions (no Green function calculus): for X with a later node p at distance xi <= eta d_X let I be the gap; excursion from w in I until exit from I or the first jump:
      zeta(w) = E_w f_X(exit) - f_X(w) = log(g/w) - ((g-w)/(g+xi)) log(g/xi) + small.  Outside I, f_X(Z) is a supermartingale.
      splitting (xi >= eta_1 g): zeta <= C + log^+(|I|/|X-w|);  creeping (xi < eta_1 g): average of zeta + ell over arrivals <= 0.
78. y-nodes (|x_i - y| <= C' dist(x_i,E_{i+1})): at most C per dyadic distance; cost <= C + log^+(xi_i/|x_i-y|) + C(1+log(D/d)); logs telescope.
79. After T_i: p_i * C (g_i/d_i)^2 (return to I needs a jump), absorbed in the part before T_i. Before T_i the path has not covered x_i, so the sum over splitting nodes is <= sum_R E int_0^{tau_R} kappa ds <= C #R.
80. Lemma R: Lyapunov W = min(|z-v|,t)^q t^{-q} and W_* = dist(z,V)^q with q = kappa_min/2; P(z,R) is comparable to P(z,B(v,t)) for |z-v| >= 4t because each ray at a corner borders both sectors.
## Wed 00:42 PT first complete draft for polygons with arbitrary corners

81. part5_draft.md: complete text of THEOREM 9 (Gamma = finite disjoint union of polygons and polygonal arcs, any angles in (0,2pi), nodes on Gamma, g_K Hoelder: D(j,N) <= C log N). Status: written, NOT yet re-checked.
    Next: numerical test of the strategy (total cost against log(1/delta)), then a hostile second reading of every lemma.
## Wed 00:49 PT numerical test of the strategy (evidence only) and first hostile reading

82. strategy_test.py, L-shape, uniform grid delta = 1/m, eps = 0.1, full kernel A_0 + diffusion + psi_z (not the truncated version (5.6)), y at distance 1/(2m) from the re-entrant vertex and y ~ 0.24; one run per case.
    Sum of the POSITIVE costs for m = 8,16,32,64 (y next to the vertex): near nodes first 8.63 12.24 16.28 19.51; bit reversal order 8.92 11.77 14.77 17.88; random order 6.59 7.59 9.73 14.09;
    far nodes first 0.71 0.61 0.55 0.51; edge first 1.41 1.46 1.47 1.49; edge last 1.39 1.47 1.53 1.63. y ~ 0.24: near first 8.48 11.85 15.06 16.11; bit reversal 8.57 10.33 11.63 12.51; random 6.22 6.95 8.88 11.48.
    So at most about linear in log m. The sum of the p_i grows faster for "near first" (8.9 13.6 21.1 33.8), but there the total cost is very negative (-0.65 -10.4 -37 -104), as in Lemma 22. All jump rates were >= 0.
83. Hostile reading of part5: no gap found; corrections needed: constant C' in Lemmas 23, 24 must be >= 1/eta_1; phi_R needs the indicator z not in I_i.
    The property "each ray at a vertex borders all sectors" is used in Lemmas 16, 19, 25; so branch points (letter T) are NOT covered by this text.
## Wed 00:52 PT uniformity checks with sharp corners

84. slack_check.py, slack3.py: zigzag arc with 40 degree angles, p = 6: psi_z d/P in [-0.51, 0.08] and A_0[chi S] d/P in [0.56, 4.4] for d = 0.1, 0.01, 0.001. Dart (interior angle 15 degrees, exterior angle 60 at the
    re-entrant vertex), p = 13: min psi_z d/P = -6.3 for c_* = 0.2, stable under refinement (672, 1128, 1708 panels) and in d = 0.1, 0.03, 0.01; for c_* = 0.5 (too large for this polygon, the condition on c_G fails) -40.
    The ratio A_0[chi S] d/P is 21-38 except next to the re-entrant vertex (distance 0.003), where it is 240-480 at d = 0.1 and grows with refinement. There P(z,w) is about 1e-5 while the matrix entries go up to 1e6;
    I believe that this is discretisation error (the estimate of Lemma 16 gives a tiny value there), but I have NOT verified it numerically.
## Wed 00:54 PT MAIN_READY written

85. constructor_B.md assembled (Theorem 9 with proof in Section 4, general tools in Section 5, failed ideas in Section 7), blind_statements_B.md and MAIN_READY.txt written. Second reading of Section 4 finished: only cosmetic
    changes. Next: extension to branch points (letter T) and to curved sides.
## Wed 00:57 PT !!! EXTENSION TO ALL FINITE UNIONS OF SEGMENTS (letter T, crosses, stars): plan

86. At a branch point take the slack function S_z supported ONLY ON THE RAY OF z and vanishing at the vertex like |X-v|^m (m large). Then A_0[chi S_z](w) is 0 on rays without a common sector, and <= (C/d) P(z,w) on the ray of z and on the
    adjacent rays. int S_z dmu <= C mu'(z)/d is then automatic (it would be false with slack on other rays: T, z on the stem, mu'(z) ~ d, mu(bar at scale d) ~ d). So the generator with J >= 0 exists for EVERY star with angles > 0;
    (G) holds with slack only for X on the same ray as z, and A f_X <= 0 for all other X.
87. New accounting for the splitting nodes X on a ray e_j while Z is on another ray (no slack): the number of size classes that are not suppressed is C(1+m), if the nearest m dyadic scales of e_j (inside) are already dense and the next one is
    free, because Z spends time on e_j at the free scale; but to get past m dense scales has probability <= theta^m. If all inner scales are dense: probability theta^{log(t/d_0)}, all log(1/delta) classes count; the sum over t is
    <= C log(1/delta). So again D(j,N) <= C log(1/delta).
88. Reduction: if the outer boundary F of K is contained in a finite union of segments, finitely many small cuts in the complement of F and removing edges without points of F give a graph Gamma with all edges on the boundary of the unbounded component.
    => TARGET THEOREM: polynomial growth for all uniformly perfect K whose outer boundary lies in a finite union of segments (tau-Leja sequences on the outer boundary).
## Wed 01:02 PT general finite unions of segments: details settled on paper (to be written as constructor_B2.md; constructor_B.md stays frozen for the audit)

89. Slack at the vertex v itself is impossible for stars with >= 4 rays (a slack function must be superharmonic for the trace process up to the source z; radial superharmonic = concave in log r). So L = log|Z-v| is only a
    supermartingale (critical), and Lemma 17(d), Lemma 19 of constructor_B.md have no analogue there. For triple points the ray opposite to the narrowest sector does have slack at v.
90. L-nodes in the critical case: with a_y <= L_0 = log|y-v| <= b_y the nearest occupied scales around y: cost <= C + (b_y - l_X) or C(1 + l_X - a_y) if X lies between them (telescopes), <= C if an occupied scale separates X from y,
    and one term <= C log(1/delta) if nothing is occupied below y. Only: L supermartingale, exponential tails of the jumps in log scale, absorption with probability >= c at an occupied scale.
91. Splitting nodes, SIMPLER than Lemma 25: for R (ray e_j, scale t), class g_i/t ~ 2^{-n}: arrivals a_i <= C(e^{-cN} + good time in the window of N scales) if y is outside the window (each step at a new scale has probability >= c to be
    absorbed or to spend time on e_j; steps have exponential tails), and slack >= c 2^{-C_0 N} (good time). With N = c_4 n:  cost_i <= C (g_i/t) e^{-c'n}. Sum over the class and over n: <= C per region. If the window would contain y:
    cost_i <= C (g_i/t) e^{-c |log(|y-v|/t)|}, at most log(1/delta) classes, summable over t. Total <= C log(1/delta).
92. Slack function on the ray of z only, F(x) = x^{m_1} near the vertex: Lemma 16 becomes a one-line computation with the sector kernels, no Taylor polynomials, no condition kappa <= 1.
## Wed 01:09 PT constructor_B2_draft.md: complete text of the theorem for all finite unions of segments; next: second reading and a numerical test on the letter T and the cross
## Wed 01:25 PT numerics for branch points (second report)

93. gen_graph.py (slack function on the ray of z only, c_* = 0.2, c_1 = 0.02): min over w of psi_z d/P(z,w) = -1.05 to -1.33 for T (bar and stem), Y, cross, for d = 0.3, 0.1, 0.03, 0.01: uniform. For the 6-star -1.3, -4.3, -7.9, -26
    for d = 0.3, 0.1, 0.03, 0.01, attained on rays WITHOUT a common sector with z, where the true P is tiny and the computed P has the wrong sign at 13-73 points; so the 6-star is numerically NOT resolved (no evidence either way there).
94. strategy_graph.py (eps = 0.2, c_* = 0.4, uniform grid 1/m, m = 16,32,64,128; y next to the vertex; one run per case, seven orders): sum of the positive costs, order "near first": T, y on the stem 9.30 11.82 14.33 16.55; T, y on the bar
    8.38 10.95 13.50 15.78; cross 12.89 16.52 19.76 21.96; bit reversal T stem 3.96 4.84 5.68 6.47, cross 2.32 2.83 3.31 3.73; random up to 14.3, irregular; the other orders below 4.
    CAVEAT: on this grid the generator had negative rates (min -1.4 to -12), which I set to 0; so the tested process is not exactly the one of the proof. strategy_graph2.py repeats the test without diffusion for d < 6h.
## Wed 01:29 PT MAIN_READY_B2 written

95. strategy_graph3.py (eps = 0.08, no diffusion for d < 8h; NO negative rates, so this is a faithful discretisation): sums of the positive costs for m = 16, 32, 64: T, y on the stem, near first 9.98 13.09 16.54, bit reversal 3.92 4.86 5.75,
    random 6.01 7.93 11.88, the other four orders <= 3.6; T, y on the bar (m = 16, 32 when this was written) near first 9.01 12.15, bit reversal 1.89 2.56, random 6.07 8.07. One run per case.
96. check_lemma2.py: true Leja sequences (tau = 1) of the grid points of the T, m = 16, 32, three starting points: total cost - left side of Lemma 2 >= 0.60 for all tested j: the direction of the inequality is right.
97. constructor_B2.md, blind_statements_B2.md, MAIN_READY_B2.txt written. Next idea: uniformly disconnected sets (Cantor dusts). There a Markov process on K can hit points without a diffusion part: slack functions S_z = sum b_n u_n with fast growing b_n.
## Wed 01:32 PT small Cantor sets: a third theorem in reach (dim_A K < 1)

98. Item 95 again: for the CROSS negative rates remain also with eps = 0.08 (sum -6.8, -13.7 for m = 16, 32). They are the same with eps = 0, so they come from the discretised trace kernel A_0 itself (opposite rays near the centre, where the
    true kernel is tiny). For T (bar and stem) there are none. Cross, near first, m = 16, 32: 14.03, 18.65.
99. LP DUALITY for the jump kernel at a point z of ANY compact K (levels r_n = rho_0^n, A_n = K n {r_{n+1} < |w-z| <= r_n}): there is eta_z >= 0 with cost_z(X) = int (f_X(w)-f_X(z)) eta_z(dw) <= -s_n for X in A_n and eta_z(A_n) <= C s_n iff
    for all nu >= 0: sum s_n nu(A_n) <= C sum s_n max_{A_n}(U^nu - U^nu(z))^+. If the maximum principle at one scale is quantitative (K n A_n does not nearly surround z), then max_{A_n}(U^nu-U^nu(z)) >= c m_n - C sum_{k>n}(k-n+1)m_k
    - C sum_{k<n} rho_0^{n-k} m_k, m_n = nu(A_n). So it holds for s_n = r_n^{-a} with 0 < a < 1 suitable: jump processes with rate r^{-a} at scale r and strict slack for ALL X exist on all such K (John complements, quasicircles, dusts).
    The process hits points if a > dimension. So:
    TARGET THEOREM C: polynomial growth for every uniformly perfect K with Assouad dimension < 1 (all small planar Cantor sets). For curves one needs a > 1, where the first order coupling (rho_0^{n-k}) is an obstruction.
## Wed 01:35 PT CORRECTION of 99 and a better target: all uniformly disconnected, uniformly perfect sets

100. Item 99 is wrong as stated: the one-scale constant c(rho_0) is only >= rho_0^{kappa_max}, so s_n = r_n^{-a} with a fixed a in (0,1) does not satisfy the dual inequality in general (escape exponents may be > 1 also for thin sets). The right slack is
    s(z,X) = |X-z|^{-b} / mu(B(z,|X-z|)) with a small b > 0 (trace process of Brownian motion, accelerated by r^{-b} at scale r).
101. DUAL INEQUALITY (D'): sum_n s_n nu(A_n) <= C sum_n s_n max_{A_n}(U^nu - U^nu(z))^+ for all nu >= 0. Proof idea when the complement of K is a UNIFORM domain (boundary Harnack principle with Hoelder continuous ratios): V = U^nu - U^nu(z) is superharmonic
    with V(z) = 0; W = H_M - V >= 0; the part of W carried by finer scales, tau_n, satisfies tau_{n+m} <= theta tau_{n-m} + C 2^{-beta(n-j)} M_j/mu_j because the circular means of V are <= 0. So nu(A_n) <= C mu_n ( sum_{j<=n} 2^{-beta''(n-j)} M_j/mu_j
    + sum_{j>n} M_j/mu_j ), which gives (D') for 0 < b < beta''.
102. With J(z,.) from LP duality the process hits points (sum 2^{-bn} < infinity) and every X in K has slack. TARGET THEOREM D: polynomial growth for every compact K that is uniformly perfect and uniformly disconnected (all such planar Cantor sets, any
    dimension < 2). The complement of such K is a uniform domain. To be written: (D'), the process on a finite net, costs as in constructor_B2.md.
## Wed 01:38 PT Cantor sets postponed; curved sides next

103. Theorem D (item 102): the kernels from LP duality have slack for all X, but nothing is known about their structure, and I need a quantitative point-hitting property (probability >= c to hit a node p from distance r before leaving B(p,Mr)).
    |Z-p|^q is a supermartingale only if sum_{m>n} s_m (r_m/r_n)^2 <= C s_n, i.e. if the local exponents of mu are < 2. An explicit construction (nice reversible kernel + compensator) fails on constants: the compensator at scale k is comparable
    with, not small against, the main part. So Theorem D is NOT proved; open points: (D') in detail, point hitting.
104. Curved sides: with q_z(X) := -(d/ds)^2 log|gamma(s)-X| (harmonic in X on both sides, = 1/t^2 + O(1) on the edge) the whole proof of constructor_B2.md goes through for finite graphs with C^4 edges and positive angles. To be written as an addendum.
## Wed 01:38 PT

105. constructor_B2_curved.md (Theorem 2, C^4 graphs) and MAIN_READY_B2_curved.txt written.
## Wed 01:42 PT !!!! THEOREM D: exact generator -L^{1+s} for all uniformly disconnected, uniformly perfect sets

106. Let K be uniformly perfect and uniformly disconnected, mu its equilibrium measure, L = - (Dirichlet-to-Neumann operator of C\K with respect to mu), P_t = e^{-tL} (trace of Brownian motion). Then L f_X = 2 pi (1 - delta_X). For 0 < s < 1
       A := -L^{1+s} = -(1/Gamma(-1-s)) int_0^infty (P_t - 1 + tL) t^{-2-s} dt    satisfies EXACTLY   A f_X(z) = - 2 pi j_s(z,X) < 0 for ALL X != z,  j_s = jump kernel of the subordinated process (-L^s).
    -L^{1+s} is a Markov generator for small s: its kernel is (1/Gamma(-1-s)) int (t j - p_t) t^{-2-s} dt, the large times give (1/s) j rho^{-s}, the small times O(j rho^{-s}) because p_t - t j <= C t (t/rho)^beta rho^{-2} (Hoelder continuity of the
    Naim kernel j ~ rho^{-2}, rho(z,w) = mu(B(z,|z-w|)); boundary Harnack principle in the uniform domain C\K). J ~ rho^{-2-s}: order 1+s > 1 = dimension, so points are hit.
107. SUMMATION IS TRIVIAL: for X with r = rho(X,E) and t = rho(X,y): a_R = P(visit B(X,R) before T), b_R = scale-time in the annulus R. a_r <= a_R <= C sum_{R'>=R} (R/R') b_{R'}; sum over dyadic R in [r,t]: log(t/r) a_r <= C sum b_{R'} <= C (slack).
    cost_X + ell p_X <= C a_r - c sum b <= 0 if t/r >= C_0. So only nodes with rho(X,E) >= c rho(X,y) have a positive cost: at most C per dyadic scale around y, each <= C + telescoping logs. => D(j,N) <= C log(1/delta).
    TO WRITE: constructor_B3.md. Literature used: complement of a uniformly disconnected set is uniform (MacManus), boundary Harnack principle (Aikawa), heat kernel bounds for stable-like jump processes (Chen-Kumagai).
## Wed 02:03 PT numerics for Cantor sets (third report); literature checked

108. Literature opened and checked: MacManus 1999, Theorem 1 (empty interior and uniform complement <=> uniformly disconnected <=> quasiconformally equivalent to a porous subset of R); Chen-Kumagai 2003, Theorem 1.1 (d-sets, 0 < alpha < 2, alpha = d allowed);
    Bendikov-Grigor'yan-Hu-Hu 2021 (ultrametric spaces).
109. dust_check.py, four-corner Cantor sets, point charges with radius 0.04*(min distance): identity A f_X(z) = -2 pi j_s(z,X) holds up to 1e-8 ... 1e-13. First run with radius 0.3*(min distance) was invalid (charges not positive for ratio 0.33, 0.45).
110. Positivity of -L^{1+s}: ratio 0.20: all entries > 0 for s <= 0.2 (n = 64, 256); ratio 0.33: > 0 for s <= 0.1 (n = 64), for s <= 0.02 (n = 256), at n = 1024 for s = 0.005 but NOT for s = 0.02; ratio 0.45: > 0 for s <= 0.02 (n = 64), NOT even for s = 0.005 or
    0.01 at n = 256. So the admissible s shrinks with the level in this range. I checked that the kernel bound (J1) saturates: sup j over adjacent clusters for m = 2..6: ratio 0.20: 42 104 149 167 172; 0.25: 68 306 588 726 771; 0.33: 147 2758 12790 23511 29763.
    So the constants are finite but huge, and s_0(K) > 0 is very small for large ratios (it is not observed directly for the ratio 0.45).
111. Total positive cost, ratio 0.20, s = 0.05, levels 2, 3, 4: random 1.73 7.58 14.66; near first 3.21 10.24 19.80; far first 0.50 0.61 0.63; lexicographic 3.15 8.62 16.17. Level 5 is running.
112. Correction: MAIN_READY_B3.txt was written at 02:04 with the sentence "the author has read it twice" BEFORE the second reading was done. File withdrawn at once; it comes back only after the second reading. The values of sup j in Section 7(c) were compared with item 110: correct.
113. m = 64, positive-cost sums (near first, bit reversal, random): T, y on the bar 15.63, 3.26, 11.72; cross 23.84, 3.39, 14.09. One run per case.
114. Second reading of constructor_B3.md, Sections 2-5 (Lemmas 1-10), done line by line on Wed Dec 30: no error found. To change in the text: (F2) cite MacManus Theorem 1 directly; (F3) say that the cited theorems are applied after localisation; (F4) the
    ultrametric case is covered by [BGHH] without an embedding; in Lemma 10 the reference to Lemma 7(a) is not needed. Open: item 108 records only Theorem 1 of MacManus as checked, but the text also uses Theorem 3.
115. MacManus 1999 opened again: Theorem 1 AND Theorem 3 (compact K with empty interior: uniformly perfect with uniform complement <=> uniformly perfect and uniformly disconnected <=> quasiconformally equivalent to the middle-third Cantor set) are stated as used.
116. Level 5 (n = 1024), ratio 0.20. s = 0.05: all rates positive, positive cost random 21.55, near first 29.11, far first 0.63, lexicographic 22.02 (levels 2-5, random: 1.73 7.58 14.66 21.55: linear). s = 0.20: the kernel of -L^{1+s} has NEGATIVE entries at level 5 (min density
    -12; it was positive at levels 2-4), so the cost printed there is not evidence. Item 110 (s <= 0.2 for ratio 0.20) holds only for n = 64, 256. Scale-free check of min J rho^{2+s} by generation started (dust_norm.py).
117. dust_norm.py: minimum over all pairs of J rho^{2+s}, levels 2-6 (n up to 4096). Ratio 0.20: s = 0.02: 3.53 1.48 1.14 0.90 0.84; 0.05: 3.65 1.45 1.08 0.85 0.78; 0.10: 3.69 1.37 0.93 0.72 0.62; 0.20: 3.62 1.04 0.39 -0.56 -2.01 (NOT admissible). Ratio 0.33: s = 0.002:
    2.96 0.82 0.30 0.12 0.09; 0.005: 2.98 0.81 0.30 0.11 0.08; 0.010: 3.00 0.80 0.29 0.10 -6.02 (NOT admissible). Positivity on few levels proves nothing for higher levels.
118. constructor_B3.md final: (F1) proved directly (chain metric); (F2)-(F4) and the trace form with exact theorem numbers, statements read in the papers; Section 7 with the negative results. MAIN_READY_B3.txt rewritten with a correct description of what was checked.
## Wed 02:20 PT A one-line criterion (S_eps); what it gives and where it cannot work

119. CRITERION [short proof on paper, to be written out and checked]. Suppose there are eps > 0 and a strong Markov process Z on Gamma that hits points, such that for every X in Gamma |Z_t - X|^eps is a supermartingale up to the hitting time of X. Then D(j,N) <= C log(1/delta).
    Proof: r = dist(X,E_{i+1}), t = |X-y|, p in E_{i+1} with |X-p| = r, a = P_y(Z enters B(X,r) before T). (i) From any point of B(X,r): E|Z_T-p|^eps <= (2r)^eps, so E log|Z_T-X| <= log r + C. (ii) Let Y = |Z-X|/t at the time min(T, entrance into B(X,r)); E Y^eps <= 1. Replace Y
    by Cr/t on the event of entrance (probability a). By Jensen off this event: cost_i + ell p_i <= a(ell + C - log(t/r)) + ((1-a)/eps) log(1/(1-a)) <= a (ell + C + 1/eps - log(t/r)) <= 0 if t/r >= C_0. (iii) If t < C_0 r: cost_i <= C + log^+(r/|y-X|) from (i). (iv) Packing
    in the plane: at most C indices of type (iii) per dyadic scale around y; the logarithms telescope. No heat kernels, no symmetry, no regularity of a measure are needed.
120. Pointwise form: at every z a jump measure a_z >= 0 on Gamma\{z} with int (|w-X|^eps - |z-X|^eps) a_z(dw) <= 0 for all X in Gamma\{z}. Dual (Farkas, finite nets): it fails at z iff some W = int |w-X|^eps dsigma(X), sigma >= 0 on Gamma\{z}, has a strict minimum over Gamma at z. For
    eps = 0 this never happens (minimum principle). LIMITS [heuristic, by scaling]: (a) fails at the centre of a cross (4 rays at 90 degrees), where the zero-slack exponent is 2 = the exponent of infinite quadratic variation; holds for the line, for corners and for 3 rays. (b) For curves
    that are valley at small scales and hill at large scales with a long flat range between, the slack tends to 0; so it cannot hold uniformly on fractal quasicircles (there log(omega_+/omega_-) is unbounded over the scales). Candidates: piecewise C^{1,a} graphs with at most 3 edges at a vertex.
121. damped_corner.py: kernel |z-w|^{-s} j(z,w) (j = trace of planar Brownian motion) for an infinite corner, z = 1, 68 positions of X on the two rays: s = 0 gives 0 (max 5e-7, exact identity); for s = 0.05 and 0.2 the drift of log|Z-X| is < 0 for ALL tested X, angles 20, 45, 90, 120, 135, 170 degrees
     (max I/(s rate) between -0.45 and -1.61). Evidence only. The first version of the program gave NaN (grid points on the singularities) and was replaced.
122. THEOREM E [proof written, second reading pending]: K with outer boundary = finite disjoint union of C^{1,a} Jordan curves has (S_eps), so polynomial growth. Kernel phi(|z-w|) j(z,w), phi = (r/c_1)^{-s} near 0. The constant drift -2 pi mu' absorbs the errors from far X. Draft of the fourth report: /tmp/work/rep4/B4.md.
## Wed 02:42 PT fourth report finished; notes on fractal curves for whoever continues (all HEURISTIC)

123. constructor_B4.md: full text re-read once (all steps of Sections 2-4). One correction: for tau = 1 the nodes x_m, m >= 1, lie on Gamma, but x_0 need not; the setting now says so. curve_check.py: first version discarded (identity error up to 11, singularity at X not resolved); second version: identity error * R <= 1.5e-3,
     drift < 0 for all 3 x 3360 pairs, |drift| >= 900 times the identity error.
124. Local model for a delta-flat curve at z: scales k, normal displacement c_k in [-delta,delta]; A = normalised jump rate, M = normal first moment. Zero slack: A' = cM, M' = cA (trace of Brownian motion). With slack s: A' = cM - sA, so q = M/A satisfies q' = c(1-q^2) + s q. The bounded solution is
     q(k) = - int_k^infty c(j) e^{-s(j-k)} dj; it exists for delta << s. A truncated kernel at scale k is balanced only if q(k) = 0. So slack s is possible at the points z and truncation scales with q_z(k) = 0; near long flat pieces followed by bends of opposite sign there are no such points nearby.
125. A more serious obstacle: let y be the lowest point of a small valley, with later nodes on both sides near y, and many nodes X_i far away and lower. Then E(Z_T - y) has a positive normal component for EVERY process, so cost_i > 0 for each of these X_i. The sum of the positive parts can then be large although the signed sum is not
     (the nodes are distributed like mu, and the potential of mu is constant on Gamma). So for fractal quasicircles the reduction to sum (cost_i + ell p_i)^+ is too lossy; one has to use the signed sum, that is the distribution of the nodes. This is where I would start.
126. Idea not carried out: A = -(B+K)L with L = trace generator with respect to a measure nu, Bf(z) = int (f(z)-f(u)) b(z,u) dnu(u), b local: A f_X = -2 pi [ b(z,X) + K(z) m(z) + Bm(z) ], m = dmu/dnu. With K(z) = C dist(z,corner)^{-s} this is <= -pi b(z,X) for ALL X, also at re-entrant corners. It could replace the
     long computation in B2 and lower C^4 to C^{1,a}.
## Wed 03:05 PT fifth round (task: criterion with loss, towards all uniformly perfect sets). Working notes, nothing proved yet unless said

127. LP form of the reduction: chain W on the nodes with increasing indices, W(i) = first visited node with index >= i; D(j,N) <= E sum_i [log|W(i+1)-x_i| - log|y-x_i|] + ell E(number of visited nodes) + ell. By LP duality this is sharp for sequences that are greedy only with respect to their own later nodes, with an ARBITRARY external
     field h_{j+1} >= 0. The history (h_i >= 0 on all of K) is not used by any chain of this kind.
128. Planar Brownian motion B stopped at discs around the later nodes: E f_X(B_T) - f_X(y) = G(y,X) - g(y), so the cost of an X that is NOT visited is <= 0 (= -g). Positive cost only at visited nodes: log(R/rho) + ell each. So: D <= C E(#visited nodes) + telescoping logs, IF the discs may have radius comparable to the current spacing.
     Obstacle: off K the bound h_i >= 0 is lost, h_i >= -i g_K, and discs of the size of the current spacing (mu-mass 1/(N-i)) give i g_K ~ i/(N-i) >> 1; moving from the disc to its centre makes dipole errors rho/|X-x_k| per far node.
129. For e = 0 (log kernel) and landing points in K there is never an obstruction (domination principle: U^nu >= U^nu(z) on supp nu implies it everywhere). The obstruction is only the discreteness of the later nodes.
