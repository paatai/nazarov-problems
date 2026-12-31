Curated by Paata Ivanisvili

# N131, fresh eyes, letter M2: level sets and symmetrization (Talenti's method for the ghosts)

31 December 2026. Notation of the limit problem (T, G, Z): a(x) = level of F = lim log K_S(x,x)/(2 pi t), so A = A(S,T) = max a and E = 2 pi t A; the claim is A <= |S||T|/2. |D| = (-Lap)^{1/2}, w(x) = 1/(pi x^2), int_G |D|f = int_G int_{G^c} (f(x)-f(y))w(x-y)dydx. l = |S|/2.
**The full claim is NOT proved here.** Proved: Theorem 1 (a comparison theorem), Theorem 2 (two equal intervals T, second proof, four lines), Theorem 3 (two intervals T of ANY lengths: the claim, unless one part of F is dominated at the maximum point), **Theorem 4 (all gaps of T at least |T|: the claim for EVERY S, any number and lengths of components)**. Checked by me only. The basis is the limit problem (harmonic map to the tree of ultrametric norms on C^2), as in the texts of T, G, Z.

## 0. First idea, dead [fails: test T = interval]
Boole flow S_s = {|phi_S| < s}. If E(s) were convex, or E(s)/s nondecreasing, or E(2s) >= 2E(s), the one-interval theorem at s = oo would give the claim. Already for T = interval in the limit problem all this is false: c = .007, p = 1.69: A''(s) = -.77 at s = 1.6 and A/s decreases (S_s is an interval up to s = 1.69, then a slit opens). For S = (0,.5)u(.68,1.18), T = 2S: E''/|T|^2 = -7 at n = 2.4. Only the slope bound itself, E' <= 2 pi|T|, survives (largest .997 for T = interval). So (BF) is not a convexity statement. code/conv*.py.

## 1. Comparison theorem [proved]
**Theorem 1.** Let S be a finite union of intervals, f >= 0 continuous, f = 0 off S, piecewise analytic in S and constant on no interval of {f>0}, f = O(dist^{1/2}) at the ends, and
 (FLUX) int_{f>s} |D|f dx <= tau |{f>s}| for every s > 0.
Then max f <= tau |S|/2.
*Proof.* (i) int_{f>s}|D|f = lim (1/h) int 1_{f>s}(f-P_hf), P_h = Poisson semigroup. Riesz' inequality: this is >= the same expression for the symmetric decreasing rearrangement f*. So int_{-r}^{r}|D|f* <= 2 tau r for 0 < r < l (l = half the measure of {f>0}).
(ii) f_0 = tau(l^2-x^2)_+^{1/2} has |D|f_0 = tau in (-l,l). Put phi = f*-f_0 and Phi(x) = int_{-x}^{x}phi, an odd function, constant for x >= l. Then |D|Phi(x) = int_{-x}^{x}|D|phi <= 0 for 0 < x < l.
(iii) f* is Lipschitz in (-l,l) and O((l-|x|)^{1/2}). If sup Phi > 0, let it be attained at x_1 in (0,l]. There |D|Phi(x_1) = int(Phi(x_1)-Phi(y))w dy > 0, because Phi is odd. For x_1 < l this contradicts (ii); for x_1 = l also: Phi'' <= -2f_0' = O((l-x)^{-1/2}) and Phi(y) <= Phi(l) <= Phi(x)+O((l-x)^{3/2}), so liminf |D|Phi(x) >= int(Phi(l)-Phi(y))w dy > 0 for x -> l-. So Phi <= 0, and f*(0) = Phi'(0)/2+f_0(0) <= tau l. QED
For T = interval (no ghosts) |D|a = |T| on S: this is the one-interval theorem in the limit problem, without moving components.
**So the claim for (S,T) follows from (FLUX) for f = a, tau = |T|.** With Lambda = sum of all levels, |D|Lambda = |T| on S, it says: int_{a>s}|D|(Lambda-a) >= 0, the ghosts do not gain flux on the level sets of F.

## 2. T = two equal intervals, gap g, every S [proved in the limit problem]
On S: |D|a = H-lam, |D|q = -g+lam, lam >= 0 only where a = q; off S a = 0, |D|q = -g where q > 0; a <= q; H-g = |T|.
*Proof of (FLUX).* {a>s} is contained in {q>s}, and lam has the same mass on both, because a = q where lam lives. The flux of q through its own level set is >= 0: lam({q>s}) >= g|{q>s}|. Hence int_{a>s}|D|a = H|{a>s}|-lam({q>s}) <= |T||{a>s}|-g|{q>s>=a}|. QED By Theorem 1 **A <= |S||T|/2**. (T, 03:35, proves more: monotonicity in g. The proof here does not use that the gap can be closed.)

## 3. T = two intervals of any lengths l_1, l_2, gap g, every S [proved in the limit problem]
W_i = level of the part F_i (sup of |F_i(x)|), Lambda = level of the 2x2 Gram determinant, v = Lambda-a. At every point: either (e) a < W_1 = W_2 = v, or {a,v} = {W_1,W_2} with a = max. [ultrametric norm on C^2 with e = e_1+e_2; the map stays in the tripod of the ends e, e_1, e_2, because the retraction onto it does not raise energy or a.]
**Theorem 3.** min(a(x),Lambda(x)/2) <= |S||T|/2 for every x. So **A <= |S||T|/2 if at the maximum point x_0 both parts have the exponent of F or more; otherwise A+v(x_0) <= |S||T|,** v(x_0) = exponent of the smaller part.
*Proof.* Put vb = (W_1+W_2)/2 and ab = Lambda-vb = min(a,Lambda/2). Then ab <= vb with equality outside (e), ab = 0 off S, vb >= 0.
W_2 is subharmonic in C with growth -2t_2^- y above, W_1 with growth 2t_1^+|y| below. With zeros mu_i >= 0 of F_i swept to the axis: |D|W_2 = -d_yW_2(x+i0)-2t_2^- -mu_2, |D|W_1 = d_yW_1(x-i0)+2t_1^+ -mu_1. In (e) W_1 = W_2 is harmonic across the axis, so the derivatives cancel: **|D|vb <= t_1^+-t_2^- = -g in (e)**, wherever the zeros are.
For s > 0 {ab>s} is contained in {vb>s} and the difference lies in (e). So int_{ab>s}|D|vb = int_{vb>s}|D|vb-int_{vb>s>=ab}|D|vb >= g|{vb>s>=ab}| >= 0, and int_{ab>s}|D|ab <= |T||{ab>s}|. Theorem 1. QED
The zeros may lie anywhere in the plane; this is what stopped the axis arguments for l_1 != l_2. The same holds with S and T exchanged. *Remark (H's common peak, limit form):* if both parts have the exponent A at x_0, then even A <= |T|u_S(x_0), because Lambda = |T|u_S+P_S[q] on S and the ghost q is <= A.
*Test (exact kernels, n = 10, 62 random pairs, S with 1 to 3 components):* largest flux quotient of ab .45, largest ab .236 (claim .5). code/flux2.py.

## 4. All gaps of T at least |T|, any number and any lengths of components, EVERY S [proved in the limit problem]
l_1 >= l_2 >= ... the lengths of the N components of T, g = smallest gap, W_j = level of F_j, u = U_S (|D|U_E = 1 on E, 0 off E; U_E <= |E|/2 is the one-interval theorem), Z = {x not in S: max_j W_j > 0} the ghost zone, S^ = S u Z.
**Theorem 4.** 2A <= l_1|S|+l_2|Z|, and |Z| <= |S||T|/g (N = 2: |Z| <= |S||T|/(2g)). Hence **2A/(|S||T|) <= l_1/|T|+l_2/g (N = 2: l_1/|T|+l_2/(2g))**, and **A <= |S||T|/2 for every S as soon as g >= l_2|T|/(|T|-l_1); this holds if all gaps are >= |T| (N = 2: >= |T|/2).** The same with S and T exchanged.
*Proof.* (a) a <= max_j W_j everywhere, so A <= W_j(x_0) for some j.
(b) Off S the sum of the F_j is O(1), so the largest level there is attained by at least TWO parts. Each part is a function of ONE interval, O(1) off S^: W_k <= l_kU_{S^}. So on Z max_j W_j <= l_2U_{S^}: the ghosts are bounded with the SECOND length.
(c) Poisson-Jensen for F_j in the plane slit along R minus S: W_j(x_0) <= l_ju(x_0)+P_S[l_2U_{S^}](x_0), P_S = harmonic average over the exit from S. As U_{S^}-u is harmonic (|D| = 0) on S, the average is l_2(U_{S^}-u)(x_0). So A <= (l_1-l_2)u(x_0)+l_2U_{S^}(x_0) <= (l_1-l_2)|S|/2+l_2(|S|+|Z|)/2.
(d) Mass balance. N = 2: X = W_1+W_2 has int|D|X = 0, |D|X <= |T| on S (each W_j is subharmonic with growth l_j), |D|X <= -2g on Z (Section 3), |D|X <= 0 elsewhere. N >= 3: the same for the sum of all levels, |D|Lambda = |T| on S, <= -g on Z (D, 04:11, (3)). QED
*For N = 2 no harmonic map is needed:* take ONE sequence F = F_t in PW_{tT} with |F| <= 1 off S, large at x_0, and w_j = lim (1/(2 pi t))log|F_j|^2 (compactness of subharmonic functions; limit_theorem.md, Section 1). (a) and (c) are the same. On Z = {x not in S: w_1 > 0} F_1 = -F_2+O(1), so w_1 = w_2 also in a complex neighbourhood; with growth -2t_2^-y of w_2 above and 2t_1^+|y| of w_1 below, |D|w_1+|D|w_2 <= -2g on Z (zeros of F_j only make it smaller). For X = w_1^+ +w_2^+ use |D|f^+ <= 1_{f>0}|D|f.
*Test:* 251 random pairs, n = 10, N = 2, 3, gaps .05 to 1.2: A/(bound) <= .853 (one interval at this n: about .85).
*Comparison:* M's inequality (03:56) is better for nearly equal lengths; E's corrected thresholds for N = 2 (04:09) are .57, 1.5, 3.7, 10.7 times |T| for l_2/|T| = .2, .1, .05, .02; here it is .5|T| for all lengths. For small l_2 the bound is close to 1 also for smaller gaps: l_2 = .02|T|, g = .1|T|: 1.08.

## 5. What is missing
(1) N = 2, l_1 > l_2, x_0 where F_2 is exponentially smaller than F_1. There a = Lambda-W_2, and (FLUX) for a is: **int_{a>s}|D|W_2 >= 0**, i.e. the zeros of F_2, swept to the axis, have at most their natural density l_2 on {a>s}. It holds if {a>s} is a level set of W_2 (common peak in the strong sense). *Another way out:* by Theorem 3 every pair with N = 2 and A > |S||T|/2 is dominated at every maximum point. So N = 2 is finished if every DOMINATED pair has one end of T with force dA/dt <= |S|/2: shrink T there, A-|S||T|/2 does not decrease, at the end T is one interval, contradiction. (This is (P') / "one good end", but only for dominated pairs.) A linear program with all block inequalities at one level (code/lp.py) gives it for l_1 = l_2 also when both cases occur, and does NOT give it for l_1 > l_2: a new fact is needed there.
(2) (FLUX) for f = a and general pairs [numerical, n = 8, 10]: 102 random pairs with up to 4+4 components, 62 pairs with N = 2: the largest quotient (.854) is the one of two intervals at the same n. In hill climbings the quotient .97 occurs once, for two nearly equal halves with a wide gap 1.15 (.508, .492), at the top level only; this is an oscillation in t (for equal halves (FLUX) is proved in the limit).
(3) *A sharper form for N = 2, l_1 > l_2, which would finish it:* f = ab-(l_1-l_2)u/2 satisfies int_{f>s}|D|f <= 2l_2|{f>s}|; then A <= max f+(l_1-l_2)|S|/2 <= |S||T|/2. [numerical, n = 12, 44 pairs, gaps .003 to .6: largest quotient .67; code/flux4.py] For very large l_1/l_2 single levels s may fail [heuristic].
(4) N >= 3: the argument of Section 2 works if F has the smallest exponent among all combinations Sum c_jF_j at every x in S and the levels meet only on the axis [by hand, not written]. The obstruction is always a dominated part of F.
(5) Level-set iteration for fixed T [proved, trivial]: A(S,T) <= s+A({a>s},T). So it is enough to find for every S ONE level s with |{x in S: a(x) <= s}| >= 2s/|T|. For an S with the largest quotient A/|S|: a*(r) >= A(1-r/l).
