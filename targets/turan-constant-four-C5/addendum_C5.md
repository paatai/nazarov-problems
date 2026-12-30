Curated by Paata Ivanisvili

# N129, constructor C: addendum to the fifth text: it is enough to close the FIRST gap (L^2 kernel); numerical range

Status, 30 December 2026: Proposition A.1 is proved (unaudited), its hypothesis is NOT proved. constructor_C5.md is frozen and not changed.

**Proposition A.1.** Let Lambda be a list of n real numbers, L > 0. For a finite union E of disjoint compact intervals in (0,L] let K_E be the reproducing kernel of H_Lambda in L^2(E), [a_1,b_1] the first component of E, M(E) = max_{0 <= x <= a_1}K_E(x,x). Suppose
 (END) for every such E with at least two components there is a maximum point x* in [0,a_1] of K_E(x,x) with |K_E(a_1,x*)| >= |K_E(b_1,x*)|.
Then for all p in H_Lambda and all measurable E in [0,L], |E| > 0:  |p(0)|^2 <= |E|^{-1} sum_{k<n}(2k+1)P_k(2L/|E|-1)^2 int_E|p|^2 (P_k Legendre): the exact constant of polynomials and intervals. If (END) holds for Lambda and -Lambda with L = |I|, then sup_I|p| <= (49/60)^{1/2}(4|I|/|E|)^{n-1}sup_E|p| (n >= 2), measurable E in I.
*Proof.* Move the first component to the right with speed 1: E_tau. K_E(x*,x*) = sup|p(x*)|^2/int_E|p|^2, so d/dtau K_{E_tau}(x*,x*) = |K_E(a_1,x*)|^2-|K_E(b_1,x*)|^2 >= 0 at tau = 0 (the extremal function is K_E(.,x*), mass is lost at a_1 and added at b_1). M(E_tau) >= K_{E_tau}(x*,x*), M is continuous in tau, so its lower right derivative is >= 0 and M does not decrease until the gap is closed. |E| and max E do not change.
After finitely many steps E is an interval [b-|E|,b], b <= L; there M <= the value for polynomials (`../turan-exact-l2/constructor_A.md`, Theorem 1), which increases with the distance. Measurable E: approximation in L^1. Last part: a maximum point of |p| on I has a side on which the density of E is >= |E|/|I|; the left side by reflection. QED
No zeros, no phase and no zero count are used. For symmetric lists and real nodes (END) is contained in the known gap closing.

**Numerics for (END)** (`end1.py`; m = 1,2,3,5,7, about 60 sets with m = 13, 17; 6 types of lists; 2828 random sets E with 2-3 components, max E = 1; s = S/m):
   s                                   1      1.5    2      2.5    3      4      5      6
   min log|K(a_1,x*)/K(b_1,x*)|       .016   .015   .014   .012   -1.04  -3.8   -3.7   -4.8
So no failure for s <= 2.5; (END) is false for s = 3 (two atoms). In the failures that I looked at K is far below the bound (example, s = 3: (1/2m)log K = 1.56, log(4/|E|) = 3.53).
With the FIXED base point 0 in place of x* the criterion fails earlier (`dec.py`; two equal atoms, short first component, E_+ = [1-delta,1]): from s = 1.8, 1.6, 1.4 on for m = 7, 13, 23 and delta <= .1, from s = 2.4, 2.0, 2.0 on for delta = .5. So the optimal base point is essential, and for m -> infinity the threshold of (END) may be lower than 2.5: larger m have to be tested.
The exact inequality itself (kernel at 0, `mon.py`, about 4000 sets, s <= 6) was true in all tests.
The run of `end1.py` was stopped by the user while I waited for it; its output files were complete, and I did not start it again.
