Curated by Paata Ivanisvili

# SKETCH: N186, second attack (slug bernoulli-factory-moments-2)

Started 22 December 2026, 02:46 PT. This file: 03:17 PT.

**Question.** Which continuous f:[0,1] -> (0,1) have a Bernoulli factory with sup_p E_p N^alpha < infinity (U), or with E_p N^alpha < infinity for every p (P)?

## Ideas and what happened to them

1. **Atomic condition of type L^infinity(l^1)** (idea of the task): f = c_0 + sum_Q c_Q a_Q with smooth atoms and sup_x sum_Q n(Q)^alpha |c_Q| G_Q(x) < infinity. *Necessary: yes* (Bernstein polynomials are atoms). *Sufficient: NO, for every alpha > 0.* The tree of bumps of Long (Theorem 2.5 of his preprint) is a sum of C^infinity bumps with disjoint supports and n(Q)^alpha |c_Q| = 1; the atomic sum is bounded (also with polynomial tails), (U) fails.
   *Why the heuristic fails.* The envelopes h_n - f, f - g_n are not only the tails of the sums for f and 1-f near the atoms. The undecided mass that is not needed by the atoms must also be stopped, and at distance delta from a small atom it can be stopped only after the atom can be excluded, about time delta^{-2} (loglog)... So an atom of height A costs A delta^{-2 alpha} (and an iterated logarithm) at distance delta, although its own Gaussian tail is negligible there.

2. **Positive atoms for K+f and K-f.** Necessary (trivial). For sufficiency one has to restore condition (i) of the reformulation (nested coefficients). For alpha < 1 this looks possible (second differences), for alpha >= 1 not directly. It is again a statement about stopping rules, not about smoothness. Dropped.

3. **Survival functions as majorants.** Report `catalog/recheck/deep_check_N186_B.md`, Section 5: for alpha < 1 the property holds iff the local approximation numbers b_n(f;p) are at most C P_p(T>n) for a stopping time T with bounded alpha-moment; for alpha >= 1 only for f that are smooth near 0 and 1. I checked the main construction there line by line: correct. This is the right type of answer. Two things were missing: the end points for alpha >= 1, and a condition without the words "stopping time".

4. **What survives: a complete theorem for all alpha > 0** (this folder).
   - *End points.* One preliminary experiment (wait for the second symbol, with killing) removes them: f = (killed part) + A(p) g(p). The exact condition at 0 and 1 is: sum n^alpha omega_e(1/n) < infinity for alpha < 1, Lipschitz at the end point for alpha >= 1. Only scales with n p(1-p) >= 1 remain.
   - *Explicit form.* A number b_m(f;y) must be "visible" at all earlier times n <= m from all points p with |theta(p)-theta(y)| <= c s(n)/sqrt n, where the widths s(n) of this funnel may be chosen freely with sum_{n<=m} exp(-s(n)^2) <= 1/4 (compare Kolmogorov's test and Farrell's theorem). The criterion: the funnel-maximal function W_n(p) satisfies sup_p sum_n n^alpha W_n(p) < infinity.
   - *Consequence.* The tree example becomes a ten-line computation, because in every funnel most of the widths exceed (log L)^{1/2}.

5. **Opposite direction** (is every natural smoothness condition false?): any condition that only sees b_n(f;p) at the point p, or in windows of constant width, fails (tree). So the answer cannot be a Besov or Triebel-Lizorkin norm. The iterated-logarithm windows are necessary.

## Plan of the proof
regular rules (survival function comparable on windows Delta_n(p)) -> change of measure (undecided mass cannot disappear unnoticed) -> necessity; height times and funnels; unbiased estimation theorem (construction of report B, rewritten for regular rules); the experiment at the end points; assembly.
