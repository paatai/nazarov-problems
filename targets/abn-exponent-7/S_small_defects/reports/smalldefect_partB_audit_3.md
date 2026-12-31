Curated by Paata Ivanisvili

# N131, small defects, Part B: hostile reading no. 3, Section B4 (Theorem B4 = Theorem M)

**Text judged (new version):** PARTB_SOURCE_2.md, md5 80a42e37072ee6b981bf8c63ccf6b0c2.
Old version, read first: PARTB_SOURCE.md, md5 739fbbfb1f02b7d5e62b6f668d9ad94b. Definitions and permitted facts: N131_smalldefects_level1.md, md5 6bf8944c3e9e8ee2267cb731defe83c2. No other text about the problem was opened. Section B3 is taken as proved; I used its statements and its method.

**STATE: FINAL (31 December 2026).** Two passes; own numerical tests.

## Result
**Theorem B4 in the new version: correct after small repairs. I could not break it.** One auxiliary statement, F0 (e), is false as stated and is used once in F3; a short complete repair is given (Issue 1). Three additions of one or two sentences are needed (Issues 3, 4, 5). The old version had a real gap in F2 (iii) (Issue 2); the new version closes it. No circular choice of constants, no hidden induction hypothesis, no hidden bound for the number of components.

| Step | Verdict (new version) | What was checked |
|---|---|---|
| Order of the constants | correct with fix (one missing entry) | D_1, eps', (eps, Lambda), K_1, k_0, r_0, r_*, then C_6 = C/r_*, e_9, kappa, then (n given) nu_0, nu, vr, then eta_0(n). No circle. D_1 is missing in the list (Issue 5) |
| F0, filling | correct | D_1 G_1 <= measure of S_0 outside K_0 <= eta_0, so K \ K_0 has length <= C eta_0; the maximum point of u_{S_0} lies in K_0; d(S_0) <= eta_0, so (Position of the mass) may be used |
| F0 (a), with B5 Step 3 and Lemma B5 | correct | selection, disjoint windows B(y,r_*/8), thickening C/r_*, N(w) <= 2; no n, no (H) |
| F0 (b) | correct | hypotheses of Theorem B3 hold for the rest (distances <= r_*/2+C eta_0, measure <= eta_0); 4c <= (2/7)g_2; only the trivial direction d(S_0) <= d(S_n)+g_2 is needed |
| F0 (c), (d) | correct | cost 4 kappa c; length of Q <= 2c from the pair (Q,K'); window B(y,4c), thickening C/r_*; nu_0(n) = C n/(kappa r_*) |
| F0 (e) | **false as stated**; complete repair | false for components squeezed between other components (examples below); true for the outer part of a set, with o(1) = C(r_*)eta_0, no n |
| F0 (f) | correct | all shells lie at distances >= K_1 r_*; pigeonhole for both sets together; choice of vr |
| F1 | correct | kernel, complex points, shift of the contour, vertical sides, spectrum S~, contents <= C_n c^2, constant a, uniform for very distant clusters; comparison with the exact value for S = K |
| F2 (i) | correct with fix (wording) | Step 1 of B3 with the three changes; the two majorants are not true at the far clusters themselves (Issue 3) |
| F2 (ii) | correct | additional term c^S; the path passes near transition clusters of T only where the loss is an absolute constant |
| F2 (iii), old version | **gap** (for clusters with very large frequency) | Issue 2 |
| F2 (iii), new version | correct, closes the gap | R_j, L_j, all jumps, all slit values, both sides of the real axis |
| F2 (iv), maximum principle | correct | the majorant is superharmonic and dominates every jump and every slit value |
| F2 (iv), estimate of P_2 (new) | correct | line by line; valid for any number of small gaps in K; in Theorem B4 the set Z_r is even empty |
| F2 (iv), P_1 and the factor 1/2 | correct | one side has harmonic measure (1/pi)arcsin(1/(2x_j)); 2P_1 <= (1/2)(1+...)b' |
| F2 (iv), P_3 and the terms r^{1/2}c^S, r^{1/2}c^T | correct with fix (one sentence) | the text writes the estimate only for the clusters of S (Issue 4) |
| F3 | correct with fix | needs the repair of (e); all coefficients; total cost < .9(b+b'+l) |

**Answers to the three questions about the new text.** (1) The piecewise function Psi is handled by a correct maximum principle. (2) The estimate of P_2 holds for x in S_{0n} with an arbitrary number of tiny gaps in K. (3) The term C r^{1/2}c^T fits into F3, but only through F1 (Issue 4), not through c^T <= C_6 g_*.

## Details of the checks

**Constants and o(1).** Without n: C_6, the length of K \ K_0, (e) in the corrected form, u_{S_n}-u_{S_{0n}} <= C r^{-1}(fill+a_0)|y| at distances >= r, w_* = C(fill+a_0+c)/r^{1/2}, the comparison of c with the loss c(eps)/rho in (ii). With n (through nu and vr): the constant C_n in F1 and in (i), the smallness of c in F1 (c < c'vr e_0/(2+4Cc')), the normal derivative of u_{T_n} at Q'_j (error C eta_0^{3/2}/vr^2), the sum over the intervals around the x_j. All are used after n is fixed and before eta_0(n) is chosen. n itself enters only in F0 (d): thickened measure of T <= n(1+C/r_*).

**F0 (a).** Contents outside the window are <= 2C_0, the distance of Q from the outside is >= r_*/16, so the thickening is C/r_*. After the removal of the components with contents <= w the other set has thickened measure <= (C/r_*)(1+N(w)). Lemma B5 (its proof is right: two blocks D_i that are used share only an end element) gives N(w) <= 2 for w = 10 sum (C/r_*)m_Q, so c <= C g_*/r_*.

**F0 (d).** content(Q) >= A(Q,K') = |Q|/2, so |Q| <= 2c. The contents are <= c at distances >= r_*/2, and <= 4C_0 on the rest, whose distance from Q is >= r_*/4; so the integral in (Decoupling) is <= C+C/r_*. This gives |S n B(y,4c)| >= c kappa r_*/(C n), and disjoint windows give nu_0(n) = C n/(kappa r_*).

**F1.** (1) *Kernel.* k = const (sinc(2 e_1 t xi/N))^N, N even, has its spectrum in t[-e_1,e_1]. At distances >= vr/8 it is <= const (4N/(pi t e_1 vr))^N; N = pi t e_1 vr/(4e) gives e^{-pi t e_1 vr/(4e)}, which is <= e^{-3 pi t c} as soon as e_1 >= 12e c/vr (12e = 32.6). At complex points one gets the factor e^{2 pi t e_1|eta|}, which the text takes into account. (2) *Shift.* At eta = c'vr the exponent is <= c(1+2Cc')-c'vr e_0-2(x-a)eta < 0 for small c; on the vertical sides it is <= -2c. For x < -a shift to eta = -c'vr. The square integral over |x| > a converges, and on Q'_j the error is also small pointwise. (3) *New pair.* Off Q'_j: inside B(xi_j,vr) g =< 0; outside only (1-P)(...) and chi g_k remain, both =< 0. |Q_k+[-e_1,e_1]| <= C_n c because each cluster lies in nu intervals of length C c. The pieces of S~ have mutual distances >= vr/2 and exponents <= C_n|Q'_j|, so the thickening in (Decoupling) is C_n c and the contents are <= C_n c^2. (4) (One interval) gives 2a m(Q'_j) <= a|Q'_j|, and 2a <= (1+4r)lam(xi_j). No bound for |x_k|, |xi_j| is used. (5) *Test.* For S = K the principle of Phragmen and Lindeloef gives g =< u_T, so the content of Q' is at most the maximum of u_T on Q' (this is the known exact value). High precision values of this maximum divided by lam(xi)|Q'|/2, for |Q'| = 10^{-3}: 1.0000134 (distance p = .05), 1.0000002 (.3), 1.000000001 (2), 1.0000000 (20). So the constant is right and cannot be improved.

**F2 (ii).** I repeated Step 2 of B3 with g_n =< c^S+(1+Y)u_{T_n}. The duality u_{K'}(zeta)-2Im(zeta z) = Re[R cos(b-b_0)] is right (R sin b_0 = 1/2, R cos b_0 = iz). A constant c^S goes through the integral; all inequalities in (b), (c), (d) have a room >= c(eps)/rho.

**F2 (iii), new version.** v_j = u_{S_{0n}}-2X_j|y|-c_j is harmonic in the lower half-plane and equals -c_j on the slits. So R_j = {v_j > 0} does not touch a slit; it touches the real axis exactly where u_{S_{0n}} > c_j.
(1) Boundary of R_j (level line, or |z| = rho/2): jump =< c_j+2X_j|y| <= u_{S_{0n}} <= H_0'. True for every xi_j, no matter how large.
(2) L_j is not empty only if kap_j < lam(1/2+2r) <= C r^{-1/2}. So kap_j is bounded there and u_{S_{0n}} >= (1-o(1))kap_j|y| for |y| <= 4c_j/e_9 with a uniform o(1). At the height 4c_j/e_9: u_{S_{0n}}-2X_j|y| >= e_9 X_j|y| >= 2c_j, so the layer is not higher.
(3) Vertical ends of L_j: jump =< u_{S_{0n}}+c_j, and P_2 >= .7*16c_j there (interval of half length 8c_j/e_9, seen from a height <= 4c_j/e_9); at |x| = 1/2+2r the set Z does it.
(4) Lower side of the slits: Psi = F =< 0 in all L_j; for |x| > 1/2+2r only the F_j with xi_j > 0, x_j < |x| are missing; for |x| <= 1/2+2r Psi =< c^T <= P_2/16.
(5) Real points of S_{0n}: where u_{S_{0n}} > c^T they lie in all R_j, no jump; at the other points, all in Z, the jump is =< c^T <= P_2/16.
(6) S_{>=r}: Psi =< c. (7) On |z| = rho the F_j with xi_j > 0 are removed below, those with xi_j < 0 are =< c_j-|y| there.
So every curve and every side of every slit is dominated, and the principle "Jumps" of B3 applies. (Its number th < 1 depends on the pair S, T; this is allowed, because t -> infinity for a fixed pair.)

**F2 (iv), estimate of P_2.** The Z-part of P_2 is 16c^T times the harmonic measure of Z in Om_{S'}, S' = {u_{S_{0n}} > 2c^T}.
(1) u_{S_{0n}}-2c^T <= u_{S'}: the difference is bounded, harmonic in Om_{S'}, and <= 0 on the boundary. (2) h = u_{S_n}-u_{S'} is >= 0 and harmonic in Om_{S'}; on Z_r h = u_{S_n} >= u_K >= c'r^{1/2}. So u_{S_{0n}} <= 2c^T+m(S_n)-c'r^{1/2}w. (3) m(S_n) <= |S_n|/2 = m(S_{0n})+(a_0+fill)/2. (4) The part of Z with 1/2-r <= |x| <= 1/2+3r has harmonic measure <= C r^{1/2} from [-1/4,1/4] (compare with the slit domain of (-1/2+r,1/2-r)); the intervals around the x_j: <= C(c/e_9)^{1/2}; S_{>=r}: <= C r^{-1/2}b. (5) The two cases w >= w_* and w < w_* are right (one needs 32c^T <= c'r^{1/2}). The number of gaps does not enter, only fill+a_0+c. The factor (1+X) in front of u_{S_{0n}} in H_0' does no harm: (1+X)u+P_2 = (u+P_2)+Xu. For P_1: with more slits the harmonic measure of a fixed part of the boundary becomes smaller, so gaps do no harm either.
*Remark.* In Theorem B4 K_0 is a component and K \ K_0 has length <= C eta_0, so u_{S_{0n}} >= u_{K_0} >= c'r^{1/2} > 2c^T on [-1/2+r,1/2-r]. So Z_r is empty, w = 0, and the estimate is trivial here. The longer argument is correct; it is needed only for a more general statement.

**F2 (iv), factor 1/2.** With z = sin(s)/2 the domain Om_K becomes the strip |Re s| < pi/2; harmonic measure from 0 has the density 1/(2 pi cosh) on both lines, and one half of each line is the lower side. So one side of {|x'| > X} has the measure (1/pi)arcsin(1/(2X)). From other points of K one side is one half of both sides, by symmetry. With c_j = (lam/2)m and 1/(2x_j) = 1/lam: 2P_1 <= 2c_j/(2 lam) = m/2. (For distances p -> 0 the cost is m/pi.) The factor between "=<" and 2A is right: Phi =< phi means |Phi|^2 <= C delta^2 e^{2 pi t phi}, so A = max phi.

**Where the far clusters of S (measure b) are paid.** Not with m/2. They enter (1) as c^S on |z| = rho (P_3): C c^S/rho <= C(Lambda)K_1^{-1/2}b for far and C(Lambda)|Q_k| for transition clusters; (2) as the slit value 5c on S_{>=r}: o(1)c; (3) in F1 with C_n c^2. This agrees with the exact case T = K', where 2A = 2m(S) = 1+o(1)b. So the total cost is (1/2+small)b'+small(b+b'+l+g_*) < .9(b+b'+l).

**F3.** With X = a_0+b+b'+l the main terms are -.9a_0-.9b-.9l-.4b', the small terms are <= .1X, so -.2X is safe. g_* <= 5X and d(S_0)+d(T_0) <= 2d(S_0) <= 2(a_0+b+l), so .02g_*+.05(d(S_0)+d(T_0)) <= .2X. *Distances between r_*/4 and r_5/2:* these components are counted in g_* but not in g; the theorem claims nothing for them. All components at a distance > r_5/2 belong to b, b' or l, because r <= 2r_0/K_1 is much smaller than r_5.

**Own numerical tests of the statement** (even sets K u +-[1/2+p,1/2+p+m], eigenvalues with 175 digits, value at t = 80, in the last line at t = 60). The number (1/(pi t))log(delta(K,tK')/delta(S,tT)) approximates 2A-1.

| p, m of S | p, m of T | value | 2m(S)2m(T)-1 | b'/2 (bound of F2) | budget of (A) |
|---|---|---|---|---|---|
| .3, .1 | .3, .1 | .0140 | .0107 | .1 | .44 |
| 1.5, .1 | 1.5, .1 | .0012 | .0013 | .1 | .44 |
| none | 1.5, .1 | .0006 | .0006 | .1 | .20 |
| .6, .2 | .6, .2 | .0176 | .0170 | .2 | .96 |
| 3, .2 | .25, .2 | .0228 | .0227 | .2 | .96 |

No sign of a contradiction; the bound of F2 has much room.

## Issues

**Issue 1 (F0 (e), F3): false as stated, harmless; repair complete.** (e) claims 2m(E) <= 2m(E_a)+o(1)|E_b| for every decomposition into unions of components with E_b at distances >= r_*/4. But the harmonic measure of E_b in Om_{E_a} is not <= C|E_b| if components of E_a are close to E_b.
*Examples* (high precision): K_0 = [-1/2,1/2]; at the distance .05 a cluster of length .01 with three components; E_b = the middle one.

| hole between the two outer components | length of E_b | height of u_E on E_b / on the neighbours | (2m(E)-2m(E_a))/length of E_b |
|---|---|---|---|
| 2*10^{-8} | 2*10^{-8} (gaps 10^{-60}) | about 1 | 1196 |
| 10^{-9} | 1.6*10^{-10} | .011 | 114 |
| 10^{-12} | 2*10^{-14} | .0009 | 7246 |

So d(E) < d(E_a) is possible, also if E_b is light compared with its neighbours. Exactly such components are removed in F0 (c). So "d(T_{0n}) <= d(T_0)" in F3 is not true in general. (In the other use, "near components at a distance >= r_*/4", E_b is an outer part, and there the statement is true.)

*Text for (e):* "(e) Let rho_1 >= r_*/8, |E \ K_0| <= eta_0, E_b = the union of ALL components of E at distances >= rho_1 from the long component K_0, E_a = E \ E_b. Then m(E) <= m(E_a)+C(r_*)eta_0|E_b|, so d(E) >= d(E_a)+(1-o(1))|E_b| with o(1) = C(r_*)eta_0. *Proof.* Let x_0 in K_0 be the maximum point of u_E. First the right side. For a point tau of E_b to the right of K_0 let E^tau = E n (-infinity,tau], G = Green function of Om_{E^tau} with the pole x_0. To the right of tau there is only slit. The proof of (P1) uses only that the function is >= 0, symmetric, harmonic off the slits and 0 on them. So u_{E^tau} and G are <= C(r_*)eta_0 at the points of E^tau at distances >= r_*/16 from K_0, hence <= C(r_*)(eta_0+|y|) for |z-tau| <= r_*/64, hence <= C(r_*)eta_0^{1/2}|z-tau|^{1/2} for |z-tau| <= eta_0/2 (comparison in the slit disc |z-tau| < eta_0). So the harmonic measure omega of Om_{E^tau} from x_0 has a density <= C(r_*)eta_0^{1/2}(s-tau)^{-1/2} at the points s > tau close to tau. For tau < tau' in one component of E, tau'-tau small,
 u_{E^{tau'}}(x_0)-u_{E^tau}(x_0) = int_tau^{tau'} u_{E^{tau'}} d omega <= C(r_*)eta_0 int_tau^{tau'}((tau'-s)/(s-tau))^{1/2}ds = C(r_*)eta_0(pi/2)(tau'-tau).
Sum over the components (gaps give nothing; the first small piece of a new component gives o(its length)). Then the left side in the same way. So m(E)-m(E_a) <= u_E(x_0)-u_{E_a}(x_0) <= C(r_*)eta_0|E_b|. ∎"
(Numerical check: cluster of length m', a gap 10^{-60}, behind it E_b of length 10^{-8}: the quotient is 3.99m', 4.54m', 4.60m' for m' = 10^{-2}, 10^{-3}, 10^{-4}.)

*Text for F3, in place of "d(T_{0n}) <= d(T_0) <= d(S_0)":* "Let T_a = the components of T_0 at distances < r_*/2. They are not removed, so T_a is contained in T_{0n}, and by (e) 2m(T_0) <= 2m(T_a)+o(1)g_* <= 2m(T_{0n})+o(1)g_*. So d(T_{0n}) <= d(T_0)+o(1)g_* <= d(S_0)+o(1)g_* <= a_0+b+l+o(1)g_*, and g_* <= (1+o(1))(a_0+d(T_{0n}))+b+b'+l <= 5(a_0+b+b'+l)." Nothing else changes, because M, M_S, fill, fill_T are estimated with d(S_0), d(T_0) before the removal.

**Issue 2 (old version, F2 (iii)): gap, closed by the new version.** In the old text the clusters of T were removed on the ellipses {u_K = kap_j|y|} and the jump was compared with u_K. But the majorant H_0' dominates u_{S_{0n}}, not u_K, and u_{S_{0n}} = 0 on the filled gaps of K. The distances of the far clusters are not bounded in terms of n. If |xi_j| is very large, the ellipse is a thin curve around K of height about 1/(2kap_j). Above a filled gap near the end of K the bound for the jump is about kap_j|y|, that is about (1/4-x^2)^{1/2}, while u_{S_{0n}} <= C|y| with a constant that depends on the gap and not on kap_j. So the bound for the jump is not dominated by the majorant. Second, for kap_j > e_9/(2c_j) the whole ellipse lies below the height y_j = c_j/e_9, so the old text said nothing about the jump above the middle of K. For bounded |xi_j| there was no gap. *New version:* R_j is defined with u_{S_{0n}} itself, so the first jump is dominated by definition for every xi_j; a comparison with u_K is needed only in L_j, where kap_j <= C r^{-1/2}. The gap is closed. The price is the term C r^{1/2}c^T (Issue 4).

**Issue 3 (F2 (i)): the majorants are not true at the far clusters.** On S_{>=r} u_{S_{0n}} = 0, but F_n is only =< c^S+c^T there; the same for g_n on T_{>=r}. *Text to insert after (i):* "These two bounds hold at distances >= vr/2 from S_{>=r} and T_{>=r}; closer to these sets c^S has to be added for F_n and c^T for g_n. On |z| = rho, |y| < eps rho this is covered by P_3, which is c^S+c^T there. In (ii) the path for g_n has on its part (a) a distance >= c eps^2 Lambda^2 r >= r from the slit; on the parts (b), (d) the loss is >= c(eps)/rho, an absolute constant, and c^T = o(1)."

**Issue 4 (F2 (iv)): the terms r^{1/2}c^T and rho^{-1}c^T.** The text estimates only rho^{-1}c'_k (clusters of S). The bound c^T <= c <= C_6 g_* would NOT be enough for the new term C r^{1/2}c^T, because C_6 is about 1/r_* and r^{1/2}/r_* is large. *Text to insert:* "In the same way F1 gives for the clusters Q'_j of T at the distance p_j from K': rho^{-1}c_j <= C Lambda r^{1/2}max{1,p_j^{-1/2}}|Q'_j|+C_n c^2. So C r^{1/2}c^T and C rho^{-1}c^T are <= C(m_tr+K_1^{-1/2}b')+C_n c^2." (p_j >= r for transition clusters, p_j >= K_1 r/2 for far ones, r_0 <= 1/K_1.) With this the new term is contained in the bound F2 as it is stated, C m_tr <= C g_*/k_0, and F3 needs no change.

**Issue 5 (small corrections, no influence).** (1) Put D_1 at the beginning of the list of constants (F3 needs C eps' log D_1 small). (2) lam(x) <= p^{-1/2} for p <= 1 is not exactly true: lam(3/2) = 1.0607. Write 2p^{-1/2}. (3) "for transition clusters x_j = rho/2" holds only for p_j up to about 4 Lambda^2 r; for the other transition clusters x_j = x(kap_j) and 2P_1 <= C|Q'_j|+C_n c^2 as for the far ones. (4) "C|x|c_n" should be "C_n c|x|". (5) F1 needs vr <= c r_*^2 (for C_r vr) and vr <= r_*/(10 nu) (choice of a), and the disc B(xi_j,vr) must stay away from T_n: take the disc and the rectangle with 7vr/8 in place of vr. All this can be arranged in F0 (f), because the scales in the pigeonhole argument may start at any absolute scale (after nu_0(n) is known). (6) The order d(T_0) <= d(S_0) should be assumed after the scaling |K| = |K'| = 1 (the filling does not depend on the order); otherwise a factor <= 5 appears in the constants. (7) If x_j = rho/2, a vertical line close to |x| = rho/2 leaves the disc |z| < rho/2 before it meets R_j, so "layer between the slit and R_j" is not defined there. Define L_j there by |x| < x_j, |y| < 4c_j/e_9; the jump at its boundary is =< u_{S_{0n}}+c_j and is covered by P_2 (value 16c_j on ||x|-x_j| <= 8c_j/e_9).

## What I did not check
Section B3 (Theorem B3, Lemmas P, Q, "Jumps", Steps 1 to 4) was not audited, only used; while using Step 1, Step 2 and "Jumps" I saw no mistake. Not read critically: B1, B2, B5 except Step 3 and Lemma B5, B6, Part A, the numerical tests of the author. The five permitted facts were used as they are stated.
