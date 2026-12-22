Curated by Paata Ivanisvili

# N013, averaged wave operators: sketch (constructor A)

Setting: mu singular probability measure on the circle, U = multiplication by z on L^2(mu), X bounded, K = XU - UX,
W_N^- = (1/N) sum_{n<=N} U^n X U^{-n} (past), W_N^+ = (1/N) sum_{n<=N} U^{-n} X U^n (future), D_N = W_N^- - W_N^+.

## Questions
1. Rank 1, 2: settled in the literature. Rank <= 2 implies D_N -> 0 (Bessonov 2012, proof read; the lemma of Bessonov-Kapustin 2015
   gives a second proof). No counterexample of rank 2 exists.
2. Which measures admit a counterexample of finite rank? Idea: NOT all singular continuous ones.
   (a) If mu(B(x,2r))/mu(B(x,r)) -> 1 in mu-measure as r -> 0, then D_N -> 0 weakly for EVERY bounded X: at the scale 1/N the measure
       consists, up to a small part, of clusters of length << 1/N with distances >> 1/N; inside a cluster U^n is almost a scalar for n <= N,
       and between clusters the average kills everything (Schur multiplier). Example: x = 2 pi sum xi_j 2^{-j}, xi_j independent,
       P(xi_j = 1) = eta_j -> 0, sum eta_j = infinity.
   (b) Conversely, if this fails, there is a scale sequence r_l where a fixed part of mu splits. On the intervals J of length r_l put
       b = sum eps_J (r/mu(J))^{1/2} 1_{L_J}, a = sum eps_J (r/mu(J))^{1/2} 1_{R_J}. The operator with the kernel b(x)a(y)/(x-y) is bounded by
       the discrete Hilbert inequality, for every mu. Its action on constants is cancelled by two more coordinates that use the large field
       of the preceding level. Total rank <= 5.
   So: Kapustin's conjecture holds for U if and only if mu(B(x,2r))/mu(B(x,r)) -> 1 in measure.
3. Both limits exist and differ? Idea: kernel k(x,y) = |Phi(x)-Phi(y)|^2/2 with Phi: supp mu -> unit sphere of R^d, rank <= d+1.
   X is antisymmetric, so W_N^+ = -(W_N^-)^t, and W_± exist as soon as D_N converges. Take a Cantor type measure whose density D_j at the
   scale j grows slowly to infinity, and Phi = sum alpha_j u_j e_j, alpha_j^2 = 1/D_{j-1} - 1/D_j, e_j(x) a unit vector orthogonal to the
   partial sum Phi_{<j}(x) and to its field. Then |Phi| = 1 because D_j -> infinity, the mean of k at the scale j is 1/D_j, D_N -> c I.
   To do: boundedness of X (T1 type argument).
4. Testing conditions for rank >= 2: not started.

Order of work: 2 (complete characterization), then 3.

## State at 05:26 PT
Question 2 is solved on paper (proof complete in my notes, being written): for every finite measure mu on the circle the following are
equivalent: (1) D_N(X) -> 0 weakly for every bounded X on L^2(mu); (2) the same for all X with rank(XU-UX) <= 5;
(3) mu(B(x,2r))/mu(B(x,r)) -> 1 in mu-measure as r -> 0.
Construction for (2)=>(3): stages; stage m has a field scale sigma_m and a much smaller jump scale tau_m.
 k(x,y) = c(y)-c(x)+b(x).(a(y)-a(x)), a, b with three components; jump part b^0(x)a^0(y) with separated supports and amplitudes
 (tau/mu(K))^{1/2}; h = T1, h' = T^t 1; corrections b^1 = -h/A, a^2 = -h'/B, where A, B are the large fields of the field scale.
 Only L^2-norms of the corrections are needed (Hilbert-Schmidt bounds for the cross terms), so no removal of bad intervals is necessary.
 Y_m = T+S+S' tends to 0 strongly together with its transpose when sigma_m, tau_m -> 0; Cotlar-Stein.

Question 3: plan. Self-similar measure with two incommensurable contraction ratios; self-similar finite rank kernel; the jump function
 E(N) satisfies a renewal equation, so it converges to a constant (no log-periodic oscillation). Antisymmetric X or two mirrored copies
 give convergence of each average. Boundedness: exact solution of T1 = T^t 1 = 0 by perturbation from the limit of infinitely sparse scales.
