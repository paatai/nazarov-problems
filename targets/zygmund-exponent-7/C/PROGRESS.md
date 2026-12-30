Curated by Paata Ivanisvili

# N133, constructor C: the local statement (LF') with exponent one. Progress log

* 29 Dec 18:59 PT: started; read briefs, sheet N133, logs of A and B.
* 29 Dec 19:28 PT: **main idea (heuristic, promising)**: induction on n with ONE intermediate scale.
  f = sum of n terms, |f| <= 1 off H, density rho, sup in the middle e^h, h >= A n^eps (n rho + 1) (to be contradicted). For a frequency scale w let P_c be the parts of f with
  frequencies in the clusters c of diameter ~ w, t_c(h') = |{|P_c| >= e^{h'}}|, Y_w(h') = max_c t_c(h'). Y goes from rho (w = infinity) to 1 (w = 1/|J|).
  UPPER BLOCK: each relevant P_c (sup >= e^{h'}) is a sum of n_c < n terms, bounded off a set of measure <= Y_w; induction hypothesis: n_c >= h/(10 n^eps Y_w). As sum n_c <= n, the
  number of relevant clusters is K_w <= 20 Y_w/rho (no loss of the constant in the exponent n^eps!).
  LOWER BLOCK: on typical windows near the set Z_{c0} (where the largest P_{c0} is big) the density of H is <= rho/Y_w, so (number of relevant clusters)*(density) <= n^{small}: hence the
  loss there is only n^{small} << h. Contradiction at ANY intermediate scale rho n^delta << Y_w << n^{-delta} where most clusters are frozen and separated (true if the range is long).
  If Y jumps from rho n^delta to n^{-delta} within n^delta scales: direct one-scale argument (B's (OS)) with n^delta steps.
* 29 Dec 19:38 PT: **the scheme closes on paper (to be checked line by line)**. Statement (LF)_theta: loss <= A n^theta (n rho + 1).
  Turan gives theta = 1. BOOTSTRAP: (LF)_theta for all n implies (LF)_theta' with theta' = theta - theta^2/4. Proof of the step by induction on n (constant A' large):
  - levels w_i = n^{-C i}; Y_i(s) = max_c |{|P_c| > e^s}|, c = clusters at resolution w_i. Range of levels with n^delta rho <= Y_i <= n^{-delta}, M levels.
  - SHORT range, M <= n^{theta'-3delta}: direct filling, doubling the scale each time; exact linear relations (kernel of a map C^{(L+1)(m+1)} -> C^n, no error terms), cost n^{C(n rho n^{2delta}+1)}
    per doubling, the unknown set grows only by 1+4 eta per doubling (rule with intervals of length eta T on both sides; two-sided Turan by stable recurrences), eta = 1/#doublings.
  - LONG range: upper block (induction in n) gives K <= C + Y/rho relevant clusters. By pigeonhole a level where the heights at typical places grow by at most r = h/M and where
    sum over relevant clusters 1/(distance to the next branching) <= C K log M / M. Taylor polynomials of degree r/distance: local dimension D <= C K r/M, density v <= n^delta rho/Y, D v <= n^{2delta} r/M,
    D <= n^{1-theta'+...} < n; (LF)_theta for D: loss <= A D^theta (Dv+1) << r. Contradiction.
* 29 Dec 19:47 PT: **revised scheme, no bootstrap needed (to be checked)**. Fix theta > 0; claim loss <= A n^theta (n rho+1), induction on n. Profile S_i(y) = sup{s : |{max_c |P_c| >= e^s}| >= y}
  (c = clusters at resolution w_i = n^{-C i}). y_* = (log n)^{-C6}, kappa'' = (log n)^{-C7}.
  (1) SHORT: from (C rho, s) at level i to (y_*, s+g) at level i+M costs g <= M (log n)^C (n rho+1) (direct filling; exact linear relations; unknown set grows by 1+4eta per doubling).
  (2) STEEP at (i,y), y <= y_* (S_i(y) - S_i(2y) >= kappa h): K <= y/(kappa rho) relevant clusters (induction in n), density of H near typical points of the top y-set <= C rho/y, so K*density is polylog.
      Taylor degree q per cluster: loss <= A D^theta polylog (1+q), D <= n y polylog; accuracy n^{-C m q} over m levels. So with m = A (n y_*)^theta polylog the heights grow by kappa h within m levels, or the larger set
      catches up. Potential sum_j S_i(y_j) <= polylog h: total number of steep levels <= A n^theta (log n)^{-10}.
  (3) FLAT levels: stages with growth kappa'' h between flat levels; growth cluster is large; heavy-path decomposition: sum over stages of the local dimensions D_p <= n log(1/kappa); so some D_p <= kappa'' n loglog n,
      and (D_p/n)^theta beats 1/y_*. Contradiction by the induction hypothesis for D_p terms on windows.
* 29 Dec 20:02 PT: much simpler final scheme, written in constructor_C.md Section 0 (only ONE splitting: giant cluster / no giant cluster; sharp constants 1+eps in the measure of the unknown set; no stages).
  Next: check every lemma line by line, then the reduction beta* = 1.
* 29 Dec 20:11 PT: reduction (LF)_theta => beta* = 1 closed on paper as well (Section 0' of constructor_C.md): new point = column subset selection gives the local exponential sums with only
  polynomial loss, so no level-set trick is needed. Now: line-by-line check of all lemmas and write-up.
* 29 Dec 20:14 PT: news from the coordinator: A and B have written proofs; mine is a third proof. Decision: finish the write-up now (aim 10 PM PT, < 8 pages), without looking at A and B.
* 29 Dec 20:24 PT: constructor_C.md complete (about 8 pages), re-read line by line once; MAIN_READY.txt written. Next: compare with A and B, then N131.
