Curated by Paata Ivanisvili

# N129, all lists: third text of constructor C (improvements of Sections C, D, E of constructor_C2.md)

Status, 30 December 2026: complete proofs, unaudited. (T4) for ALL lists is NOT proved. **Main new result: Theorem 5 (Section 6), the measurable inequality for ALL lists, all n, all E with the absolute constant 9 (no loss), also with the logarithmic mean over E.** Notation of [C2] = `constructor_C2.md`: D_E(p;b) = log|p(b)| - int log|p|dw_E, Efin, w_E, U_E >= log(|E|/4) (0.1), blocks; I = [0,1] unless said otherwise.
[M] = `../turan-constant-four-M/constructor.md`.

## 1. Small gaps: every base point

**Theorem 1.** Let Lambda have m+1 >= 2 elements and all gaps <= h := 0.65. (i) If q in H_Lambda has m zeros t_k in [0,1] and b in [0,1], then |q(x)| >= |q(b)| prod_k|x-t_k| for x in [0,1].
(ii) D_E(p;b) <= m log(4/|E|) for all E in Efin, b in [0,1], p in H_Lambda, p(b) not 0.

([C2], Theorem C, is the case b = 0.) Proof. (ii) follows from (i) as in [C2]: by [C2], Lemma C4, and the zero count one may assume that p has exactly m zeros in [0,1], all in E, and D_E(p;b) <= -sum U_E(t_k). *Proof of (i).* We may assume q(b) not 0. H = h/2, Y as in (C.1).
*(a) Moving zeros.* Claim: for b < s <= 1, x in [0,1], x not s, any t^: Re Y(x;b,s) >= 1/(x-s). For b < s < x and for b < x < s this is the proof of [C2], Lemma C1, with alpha = h(s-b)/2, beta = h|x-s|/2: only |u_s+u_b| <= H-alpha and |u_s+u_x| <= H-beta are used, and
these hold for all points of [0,1] (u in [-H/2,H/2], |u_s-u_b| = alpha). For x < b < s: Y_0 = (h/2)[cot(h(s-b)/2)-cot(h(s-x)/2)] > 0 and |kappa| <= H^2/cos^2H < pi/2, so Re Y > 0 > 1/(x-s). So R(t) := log|q(x)/q(b)| - sum log|x-t_k| does not increase if a zero t_k > b moves to 1; by reflection z -> 1-z it does not
increase if a zero t_k < b moves to 0. Hence R(t) >= R_1, the value for m_1 zeros at 0 and m_2 = m-m_1 zeros at 1 (m_1 = 0 if b = 0, m_2 = 0 if b = 1).
*(b) The end position.* By reflection let b <= 1/2. For a multiset T of m points let F_T = log|q_T(x)/q_T(b)| - sum_{t in T}log|(x-t)/(b-t)|. For T = 1^m: F_T = log|phi(1-x)/phi(1-b)| ([C2], Section C). It is >= 0 if x >= b (Lemma C2), and if x < b it is >= -0.41h^2mb, because |(log|phi|)'(r)| <= 0.41mh^2r on [0,1]
(part (a) of the proof of Lemma C2: L(0) is imaginary, |L'| <= 0.41mh^2). If one zero s moves from 1 to 0, the derivative of F_T in s is -Re(Y-Y_pol)(x;b,s), Y_pol = 1/(x-s)-1/(b-s) = (b-x)/((x-s)(b-s)).
Now Y/Y_pol = e^{kappa+kappa'}, |kappa| <= h^2|x-s||b-s|/(4cos^2H) <= 0.279h^2|x-s||b-s|, and kappa' = -(f(x-b)-f(x-s)-f(b-s)), f(y) = -log( sin(hy/2)/(hy/2) ), f even, f(0) = 0; so |kappa'| <= |x-s||b-s| max|f''| <= 0.086h^2|x-s||b-s|
(f'' = (h/2)^2(1/sin^2z-1/z^2), z = hy/2 <= 0.325). Hence |kappa+kappa'| <= 0.16 and |Y-Y_pol| <= 1.18*0.365h^2|x-b| <= 0.44h^2. Moving m_1 zeros: F_T >= -0.41h^2mb - 0.44h^2m_1 >= -0.174mb-0.186m_1 for T = (0^{m_1},1^{m_2}). So
R_1 = F_T + m_1log(1/b) + m_2log(1/(1-b)) >= m_1(log 2 - 0.186 - 0.087) + m_2b(1-0.174) >= 0   (b <= 1/2, mb <= m_1/2+m_2b). QED

**Corollary.** In [C2], Theorem E, no side of the maximum point has to be chosen: the constant K may be taken absolute, K = K(0.1) of Proposition B.

## 2. Few changes of the list are harmless

For lists B, B' let B \ B' be the difference as multisets.

**Lemma 2.** For s_0 >= 1, delta_0, eps in (0,1) there are eta > 0, n_2 such that for n >= n_2: let B have at most n elements and spread <= s_0n, let |B \ B'| <= eta n, and suppose  D_E(g;b) <= n log(4/|E|) + eta n  for all g in H_{B'}, E in Efin with |E| >= delta_0, b in [0,1], g(b) not 0.
Then D_E(p;b) <= n log(4/|E|) + eps n for all p in H_B, E in Efin with |E| >= delta_0, b in [0,1], p(b) not 0.
Proof. Shift the frequencies so that |mu| <= s_0n/2 on B. Let mu_1..mu_N be the elements of B \ B', N <= eta n. If N = 0 there is nothing to prove. g := n^{-N}prod_j(D-i mu_j)p is in H_{B'}; if g = 0, then p is in H_{B \ B'} and D_E(p;b) <= N log(C_2/delta_0) by [C2], D0. Let g not be 0,
A := int log|p|dw_E, M := sup_{[0,1]}log|p|, 0 < rho <= 1/4.
*(1)* By Cauchy's estimates |g(a)| <= n^{-N}(s_0n+N/rho)^N max_{|z-a|<=rho}|p(z)| <= (s_0+eta/rho)^N max_{|z-a|<=rho}|p(z)|, and by the proof of [C2], D1 (doubling), int log(max_{|z-a|<=rho}|p|/|p(a)|)dw_E(a) <= C(s_0+1)n(rho/delta_0)^{1/2} =: d_rho n. So int log|g|dw_E <= A + eta n log(s_0+1/rho) + d_rho n.
With the maximum point of |g| on [0,1] as b: log sup|g| <= A + n log(4/|E|) + eta n + eta n log(s_0+1/rho) + d_rho n.
*(2)* On [0,1] p = p_1+p_2, p_1(x) = n^N int_0^x K(x-t)g(t)dt, K the fundamental solution of prod(D-i mu_j), |K(u)| <= u^{N-1}/(N-1)! (Hermite-Genocchi), p_2 in H_{B \ B'}. So sup|p_1| <= (n^N/N!)sup|g| <= e^{eta log(e/eta)n}sup|g|.
*(3)* Let X = {a in E: log|p(a)| <= A+eps n/4}, beta = w_E(X). By the distribution estimate in D0, int_X(M-log|p|)dw_E <= n beta(2log(C/(delta_0beta))+2). From A >= int_X log|p|dw_E + (1-beta)(A+eps n/4) and A <= M: beta(2log(C/(delta_0beta))+2) >= (1-beta)eps/4. So beta >= beta_0(eps,delta_0) > 0 and |X| >= delta_2(eps,delta_0) > 0.
On X |p_2| <= e^{A+eps n/4}+sup|p_1|; Nazarov's lemma for p_2 (order < N): sup|p_2| <= (316/delta_2)^N( e^{A+eps n/4}+sup|p_1| ).
*(4)* Together sup_{[0,1]}log|p| <= A + n log(4/|E|) + n[ eps/4 + d_rho + eta( 1+log(s_0+1/rho)+log(e/eta)+log(316/delta_2) ) ] + log 4. Choose rho, then eta, then n_2. As D_E(p;b) <= sup log|p| - A, this is the claim. QED

## 3. Runs of a progression: arbitrary gaps between the runs

**Lemma 3 (line M's transition inequality for polynomials, complex points).** Let V be a k-dimensional space of polynomials, k >= 2, Wr(V) = c prod_{s=1}^{D}(Z-T_s). For complex a != b, a not in {T_s}, rho > 0, f in V, beta = b-a, m_s = max(|a-T_s|,|b-T_s|), L = 2sum_s1/m_s + (k-1)/|beta|:
  |f(b)| <= max_{|Z-a|<=rho}|f(Z)| * sum_{l=0}^{k-1} |beta|^{k-1}L^{k-1-l}/((k-1-l)!rho^l) * prod_s max(1,|b-T_s|/|a-T_s|).                     (3.1)
Proof. Choose a basis f_1..f_k of V with different degrees and let V_eps = span{f_j(Z)e^{i eps tau_jZ}}, tau_j different real numbers. For V_eps the proof of [M], Lemma 4.1, applies also to complex a, b: A = UX_0U* is normal, |A-t_s| = m_s, and |e^{i tr(MA)}| <= e^{eps C}, M = eps diag(tau).
So with the notation there and c normalised, l!(k-1-l)!|D_l| <= e^{eps C}|beta|^{k-1}L_eps^{k-1-l}prod_s m_s. Divide by |Wr(V_eps)(a)| = |c_eps e^{...}|prod|a-t_s| and let eps -> 0: Wr(V_eps) -> Wr(V) locally uniformly, D of its zeros converge to the T_s, the other k(k-1)/2 zeros tend to infinity and
contribute the factor max(1,|b-t|/|a-t|) -> 1 and 1/m_s -> 0. Cramer's rule f(b) = sum_l f^{(l)}(a)D_l/Wr(V)(a) and |f^{(l)}(a)| <= l!rho^{-l}max|f| give (3.1). QED

A *run* of a finite set of numbers in a progression a_0+gamma Z is a maximal set of consecutive elements of the progression contained in it.

**Theorem 3.** For s_1 >= 1, delta_0, eps in (0,1) there are kappa > 0, n_3 such that for n >= n_3: let B' be a set of at most 2n different numbers in a progression a_0+gamma Z, 0 < gamma <= pi, with spread <= s_1n and with at most kappa n/log n runs (no condition on the gaps between the runs).
Then D_E(q;b) <= (|B'|-1)log(4/|E|) + eps n for q in H_{B'}, E in Efin, |E| >= delta_0, b in [0,1], q(b) not 0.
Proof. We may assume a_0 = 0 = min B' (|q| on R does not change). X = e^{i gamma x}; q = sum_{g=1}^k X^{a_g}P_g(X), one term for each run on which q has nonzero coefficients, integers a_g >= 0, deg P_g <= (length of the run)-1, P_g(0) != 0. k <= kappa n/log n.
*(1) One integral.* For all b in [0,1] and T in C u {infinity}:  J(T) := int log^+( |X_b-T|/|X_a-T| )dw_E(a) <= log(4/|E|).  (3.2)
J is continuous on the sphere (log|X_a-T| is integrated against a density in L^{3/2}; max(|X_b-T|,|X_a-T|) >= |X_b-X_a|/2) and subharmonic outside of the arc X(E); so it is enough to take T = e^{i gamma t}, t in E. There |X_a-T| = 2s(|a-t|), s(y) = sin(gamma y/2), which is increasing and concave on
[0,1]. If |a-t| < |b-t|, then s(|b-t|)/s(|a-t|) <= |b-t|/|a-t| <= 1/|a-t|; otherwise log^+ = 0 <= log(1/|a-t|). So J(T) <= -U_E(t) <= log(4/|E|).
*(2)* k = 1: |q(b)/q(a)| = prod_s|X_b-T_s|/|X_a-T_s| with at most |B'|-1 zeros T_s; integrate over w_E and use (3.2). Let k >= 2. In the variable Z = (X-1)/(i gamma), q lies in the space V = span{X^{a_g}P_g(X)} of polynomials in Z, dim V = k. The Wronskian of V has the zero X = 0 with a multiplicity
N_0 <= sum a_g <= k s_1n/gamma and at most sum deg P_g <= |B'|-k further zeros T_s. For a, b in [0,1]: |Z_a-Z_b| = (2/gamma)|sin(gamma(a-b)/2)| <= 1, and Z(X=0) has the distance 1/gamma from all points Z_a: **the zero X = 0 contributes the factor 1 to the product in (3.1)** and N_0 gamma <= k s_1n to sum 1/m_s.
With |beta|/m_s <= 2 for the other zeros, |beta|L <= 4|B'|+2k s_1n+k <= Ck s_1n, and the sum in (3.1) is <= (C s_1n/rho)^{k-1} for rho <= 1/8. A point with |Z-Z_a| <= rho is X = e^{i gamma z}, |z-a| <= 2rho, and there |q| <= e^{s_1n rho}|p(z)|, p = e^{-icz}q the centred sum. So for almost all a in E
  log|q(b)| <= log max_{|z-a|<=2rho}|p(z)| + s_1n rho + (k-1)log(C s_1n/rho) + sum_{s<=|B'|-k} log^+( |X_b-T_s|/|X_a-T_s| ).
Integrate over w_E: by the doubling estimate ([C2], proof of D1) and (3.2) D_E(q;b) <= (|B'|-k)log(4/|E|) + C(s_1+1)n(rho/delta_0)^{1/2} + s_1n rho + k log(C s_1n/rho). Choose rho, then kappa, then n_3. QED

*Remark (credit).* For the sup norm line P has a better theorem (`../turan-constant-four-P/constructor.md`, Theorems L, L+: every step gamma, resonances included, loss only a power of n per run). Theorem 3 is needed here because the mixture theorem below uses the canonical mean D_E.

*Example.* Two (or o(n/log n)) progressions with the same step gamma <= pi/|I| and the same phase, at arbitrary distances: gamma{1,...,n/2} u gamma{n+1,...,3n/2}. More generally all polynomials in e^{i gamma x} with o(n/log n) blocks of coefficients.

## 4. The mixture theorem, improved form

**Theorem 4.** There is an absolute K_0, and for delta_0, eps in (0,1) there are kappa_0 > 0, kappa_1(q) > 0 (q in N), and for every q_max an n_0 such that for n >= n_0: let I be a bounded interval and Lambda a list of n real numbers such that every block B of Lambda with |B| >= eps n satisfies
(W) spread(B) >= K_0|B|/|I|, or (A) for some q <= q_max q intervals of length <= kappa_1(q)n/|I| contain all but at most kappa_0n elements of B, or
(S) there is a list B' in the convex hull of B with |B \ B'|+|B' \ B| <= kappa_0n and one of the properties: (G) all gaps of B' are <= 0.65/|I|; (F) B' has at most kappa_0n different elements;
(P) B' is a set in a progression a_0+gamma Z with 0 < gamma <= pi/|I| that has at most kappa_0n/log n runs.
Then sup_I|p| <= e^{C eps n}(4|I|/|E|)^{n-1}sup_E|p| for all measurable E in I with |E| >= delta_0|I| and all p in H_Lambda; if all blocks with more than (1-theta)n elements satisfy (W), the factor is e^{C eps n-theta n/10}. C is absolute.
Proof. As for [C2], Theorem E, without the choice of a side: I = [0,1], b = x_0 a maximum point of |p|, K_0 = K(0.1). For the last block B_J (not (W), so spread(B_J) <= K_0n): (A): [C2], D2. (G): D_E(g;b) <= (|B'|-1)log(4/|E|) on H_{B'} by Theorem 1; (F): [C2], D1; (P): Theorem 3 with s_1 = K_0. Here |B'| <= |B_J|+kappa_0n, and
Lemma 2 with n' = |B_J|+2kappa_0n in the role of n and s_0 = K_0/eps (n' >= eps n) gives D_{E_1}(p_J;b) <= n'log(4/|E_1|)+eps n' <= |B_J|log(4/|E_1|)+C eps n, if kappa_0 log(4/delta_0) <= eps. QED

## 5. The canonical functional alone cannot settle all lists

For p = (e^{2 pi i x}-1)^m, I = E = [0,1], b = 1/2 one has D_E(p;b)/m = -int_0^1 log|sin(pi x)| dx/(pi sqrt(x(1-x))) = 1.50606... = log 4 + 0.11976... . So D_E(p;b) <= m log(4/|E|)+o(m) is FALSE for the progression with step 2 pi/|I| and |E| near |I|. (The inequality for sup_E|p| is not affected: here sup_I|p| = sup_E|p|.)
In numerical tests (`code_C2/progw2.py`, random and adapted sets, steps between 4.5/|I| and 21/|I|) the excess for a single progression is positive for some sets with |E| >= 0.86|I|, and the canonical functional stays below log(4/|E|) by at least 0.05 if |E| <= 0.83|I|. For a complete proof one needs either a better measure for |E| near |I| or a separate treatment of these ratios (Section F of [C2] helps there).

## 6. An absolute constant for ALL lists, all n, all measurable sets: 9

**Theorem 5.** Let p(x) = sum_{j=1}^n c_je^{i lambda_jx}, lambda_j real (or p in H_Lambda, Lambda a list of n real numbers), I a bounded interval, E in I measurable, |E| > 0. Then, for every n >= 1,
  sup_I|p| <= (9|I|/|E|)^{n-1} exp( (1/|E|) int_E log|p| dx ) <= (9|I|/|E|)^{n-1} sup_E|p|.                                       (6.0)
(Before: 316 [Nazarov 1993]; 21 in [C1], Theorem U. For the logarithmic mean no constant below 2e = 5.43... is possible: p = (x-t)^{n-1}, E a short interval with centre t.)

*Notation.* m = n-1 is the order of H_Lambda, h = log|p|, avg_E = mean over E. For a bounded interval J, an END POINT b of J, a measurable E in J, |E| > 0, and p in H_Lambda, p(b) not 0:  Psi_m(p;J,b,E) := h(b) - avg_E h - m log(|J|/|E|).
V_m := sup of Psi_m over all lists with m+1 elements, all p in H_Lambda, all J, b, E. V_0 = 0. V_m < infinity: by Nazarov's lemma |{x in J : |p| <= sigma sup_J|p|}| <= 316|J|sigma^{1/m}, so avg_E log(sup_J|p|/|p|) <= m(log(316|J|/|E|)+1).
**Claim: V_m <= m log 9.** This implies (6.0): let |p(x_0)| = max_I|p|, let x_0 divide I into I_+, I_-, E_+- = E n I_+-, theta_+- = |E_+-|/|E|. If theta_+- > 0, h(x_0) <= avg_{E_+-}h + m log(|I_+-|/|E_+-|) + V_m; multiply by theta_+- and add; by concavity
theta_+log(|I_+|/|E_+|)+theta_-log(|I_-|/|E_-|) <= log(|I|/|E|).

*Induction.* Let m >= 1, V_{m-1} <= (m-1)log 9 and suppose V_m = vm > m log 9. Let 0 < eps < 1/1000 with V_m-2eps > m log 9.

**Step 1 (a near-optimal quadruple with a critical base point).** Choose p, J, b_0, E_0 with Psi_m >= V_m-eps. By continuity (p_i -> p locally uniformly implies avg log|p_i| -> avg log|p|) we may assume that p has m+1 different frequencies with coefficients not 0. By reflection b_0 is the left end point of J = [b_0,e].
|p| is not constant (otherwise Psi_m <= 0), so its level sets are null sets. For 0 < t <= |E_0| let E^t be the sublevel set of h in E_0 with |E^t| = t, h_*(t) its level, G(t) = -avg_{E^t}h + m log t; tG'(t) = avg_{E^t}h - h_*(t) + m, and G <= V_m-h(b_0)+m log|J|.
There is t with G(t) >= sup G - eps and h_*(t) <= avg_{E^t}h + m + eps: this is clear if sup G is attained (then G' >= 0 there); if not, sup G is the upper limit at t -> 0, and if tG'(t) < -eps for all small t with G(t) >= sup G-eps, then G would be unbounded near 0. Let E := E^t, a_1 := ess inf E.
So Psi_m(p;J,b_0,E) >= V_m-2eps and h(a_1) <= avg_Eh+m+eps. Let phi(x) = h(x)-m log(e-x) for x <= a_1. As E in [x,e], Psi_m(p;[x,e],x,E) = phi(x)-avg_Eh+m log|E|. For x = a_1 it is <= m+eps-m log((e-a_1)/|E|) <= m+eps < V_m-2eps. So phi(a_1) < phi(b_0). phi(x) -> -infinity for x -> -infinity (p is bounded on R).
Hence phi has a maximum on (-infinity,a_1] at a point b < a_1, and phi'(b) = 0. We take b as new base point and apply an affine map with b -> 0, e -> 1. Result: with H_0 = h(0), delta = |E| in (0,1), E in (0,1], eps_1 = 2eps:
  H_0 - avg_Eh - m log(1/delta) >= V_m-eps_1,   h'(0) = -m.                                                      (6.1)

**Step 2 (what near-optimality says about h on R).** Put l(t) := log(1/2+|t|) for |t| >= 1/2, l(t) := 0 for |t| < 1/2. Then
  h(1/2+t) <= H_0 + m l(t) + eps_1  for all real t,                                                                (6.2)
  avg_{[alpha,beta]}h >= H_0 - V_m - m log( beta/(beta-alpha) )  for 0 <= alpha < beta,   and the same for avg_{[-beta,-alpha]}h;   avg_Jh >= H_0-V_m if J contains 0.       (6.3)
Proof. (6.3) is Psi_m(p;[0,beta],0,[alpha,beta]) <= V_m (resp. with [-beta,0]); if J contains 0 split J at 0. (6.2): for x <= 0 it is phi(x) <= phi(0). For x >= 1, Psi_m(p;[0,x],x,E) <= V_m gives h(x) <= avg_Eh+m log(x/delta)+V_m <= H_0+m log x+eps_1 by (6.1).
For 0 < x < 1 use Psi_m <= V_m for the base point x and the sets E n [x,1] in [x,1], E n [0,x] in [0,x] and average as in the proof of (6.0): h(x) <= avg_Eh+m log(1/delta)+V_m <= H_0+eps_1.

**Step 3 (removal of one frequency).** Let S be the spread of p, s = S/m, p'(0)/p(0) = -m+i omega. For one of the two extreme frequencies lambda, |omega-lambda| >= S/2. g := p'-i lambda p is in H_{Lambda minus lambda} and |g(0)/p(0)| >= m(1+s^2/4)^{1/2}. From Psi_{m-1}(g;[0,1],0,E) <= V_{m-1} and (6.1)
  V_m - eps_1 <= V_{m-1} + avg_E log( delta|g/p|/m ) - (1/2)log(1+s^2/4).                                          (6.4)

**Step 4 (the function F~).** Let w_k = u_k+iv_k be the zeros of p (with multiplicity, all w_k not 0), w~_k = u_k+i|v_k|, and
  F~(z) := iS/2 + lim_{r->infinity} sum_{|w_k|<r} 1/(z-w~_k).
(a) |g/p| <= |F~| on R. (b) For Y > 0, real x:  F~(x-iY) = d/dx(P_Y*h)(x) + i( S + d/dY(P_Y*h)(x) ), P_Y*h(x) = (1/pi)int Yh(y)dy/((x-y)^2+Y^2). (c) The number of k with |u_k-1/2| <= r is at most m+Sr/pi.
Proof. Let lambda_c be the midpoint of the frequencies, p_c = e^{-i lambda_cx}p. p_c is of exponential type with indicator (S/2)|sin|, bounded on R; so p_c(z) = p(0)lim_r prod_{|w_k|<r}(1-z/w_k), sum|v_k|/|w_k|^2 < infinity (Cartwright class). So p_c'/p_c = lim sum 1/(z-w_k). On R the real parts of 1/(x-w_k), 1/(x-w~_k) agree and
|Im sum 1/(x-w_k)| <= sum|v_k|/|x-w_k|^2 = Im sum 1/(x-w~_k). As g/p = p_c'/p_c -+ iS/2, this is (a). (b): p~ := p_c prod_{v_k<0}(1-z/conj(w_k))/(1-z/w_k) has the zeros w~_k, |p~| = |p| on R, F~ = iS/2+p~'/p~. e^{-iSz/2}p_c is bounded in the lower half plane C_- and tends to a number not 0 at -i infinity
(its frequencies are <= 0, the frequency 0 occurs); so its only inner factor in C_- is the Blaschke product of the zeros of p in C_-, and log|e^{-iSz/2}p~| at x-iY is P_Y*h(x) [the outer part]. So log|p~(x-iY)| = P_Y*h(x)+SY/2; take the complex derivative. (c) is the zero count for vertical strips ((Z) of [C]). QED

**Step 5 (one reference point).** z_1 := 1/2-iY, Y := 5.  **|F~(z_1)-iS| <= 2.7 m/Y + C eps_1**, if v <= log 21; in general <= (2.7+(v-log 21)_+)m/Y + C eps_1.                                    (6.5)
Proof. Let K_1(t) = (1/pi)(t^2-Y^2)/(t^2+Y^2)^2, K_2(t) = (2Y/pi)t/(t^2+Y^2)^2. Then d/dY(P_Y*h)(1/2) = int(h(1/2+t)-H_0)K_1dt, d/dx(P_Y*h)(1/2) = int(h(1/2+t)-H_0)K_2dt; int_{|t|>Y}K_1 = int_{|t|<Y}|K_1| = int_0^infinity K_2 = 1/(pi Y).
We estimate Y/m times these numbers, without the terms with eps_1. Where a weight K >= 0 stands with H_0-h, write K as the integral over lambda > 0 of the indicators of {K > lambda} (intervals, as K is unimodal on t > 0) and use (6.3): this gives v/pi and an extra term from the logarithms. x log(A/x) <= A/e.
* d/dY, upper bound: Y int_{|t|>Y}lK_1 <= (log Y)/pi+1/2+(1-log 2)/(2 pi Y) <= 1.0222 (log(1/2+t) <= log t+1/(2t), t = Y tau); on |t| < Y: v/pi + Y int_0^{1/2}|K_1|'(rho) 2rho log((1/2+rho)/(2rho))d rho <= v/pi+0.0398/Y^3. Sum <= 0.9691+1.0222+0.0004 <= 1.992.
* d/dY, lower bound: Y int_{|t|<Y}l|K_1| <= log(Y+1/2)/pi <= 0.543; on |t| > Y (maximum of K_1 at 3^{1/2}Y): v/pi + (2/e)( 3*3^{1/2}/(8 pi)+1/(16 pi Y) ) <= 0.9691+0.156. Sum <= 1.67.
* d/dx (both signs): (1/2+t)^2 <= (t^2+Y^2)(1+1/(4Y^2)) gives Y int_0^infinity lK_2 <= (log Y+1/2)/pi+(1/2pi)log(1.01) <= 0.6731; the other side (maximum of K_2 at Y/3^{1/2}): v/pi+(1/e)(3/(4 pi)+3/(8 pi)+0.0207) <= 0.9691+0.1395. Sum <= 1.782.
(1.992^2+1.782^2)^{1/2} <= 2.68; a larger v enters both sums with the factor 1/pi. QED

**Step 6 (near and far zeros).** R := 3/4. A zero is *near* if |u_k-1/2| <= R. Let M_1 = m mu be the number of near zeros; by (c) mu = 1+3s/(4 pi)-e with 0 <= e <= 1+3s/(4 pi). F_1 := sum_{near}1/(z-w~_k), F_2 := F~-F_1. For x in [0,1]
  |F_2(x)-iS| <= |F~(z_1)-iS| + |F_1(z_1)| + sum_{far}|z_1-x|/( |x-w~_k||z_1-w~_k| ).
|F_1(z_1)| <= M_1/Y. If r = |u_k-1/2| > R, the summand is <= (1/4+Y^2)^{1/2}g(r), g(r) = 1/((r-1/2)(r^2+Y^2)^{1/2}). By (c) the number of far zeros with |u_k-1/2| <= r is <= m+Sr/pi-M_1; partial summation gives sum_{far}g <= m e g(R) + (S/pi)int_R^infinity g dr.
With (1/4+25)^{1/2}g(3/4) <= 3.98 and (1/pi)(1/4+25)^{1/2}int_{3/4}^infinity g dr = (1/pi)(arsinh(20.3)-arsinh(0.1)) <= 1.15:
  |F_2(x)-iS| <= m B + C eps_1,   B := (2.7+(v-log 21)_+ +mu)/5 + 3.98e + 1.15s.                                           (6.6)

**Step 7 (the near zeros: majorisation).** For M_1 > 0, |E| = delta, a(t) := ((2M_1/t)^2+S^2)^{1/2}, beta >= 0:  int_E log(|F_1+iS|+beta)dx <= int_0^delta log(a(t)+beta)dt.                 (6.7)
Proof. *(i)* For y > S: int_R log^+(|F_1+iS|/y)dx <= int_0^infinity log^+(a(t)/y)dt. Indeed F_1+iS maps C_- into Pi = {Im w > S}. Let H_y be the Poisson integral in Pi of the boundary values log^+(|w|/y); log^+(|w|/y) is subharmonic with logarithmic growth, so it is <= H_y in Pi.
U = H_y o (F_1+iS) is positive and harmonic in C_-, so int_R U(x)dx <= liminf_{Y'->infinity} pi Y'U(-iY'). As F_1(-iY') = iM_1/Y'+O(Y'^{-2}) and H_y = 0 on the boundary near iS, the limit is M_1 int_R log^+(|t+iS|/y)dt/t^2 = int_0^infinity log^+(a(tau)/y)d tau (t = +-2M_1/tau).
*(ii)* Let X(l) = log(e^l+beta), convex and increasing, l_0 = log a(delta) (> log S). For all l: X(l) <= X(l_0)+X'(l_0)(l-l_0)^+ + int_{l_0}^infinity(l-eta)^+dX'(eta), with equality for l >= l_0. Put l = log|F_1+iS|, integrate over E and use (i); for l = log a(t), 0 < t <= delta, there is equality, and a(t) <= a(delta) for t >= delta. QED

**Step 8 (end).** By (a), (6.6), (6.7) (t = delta tau; the result increases with delta <= 1):
  avg_E log(delta|g/p|/m) <= int_0^1 log( (4mu^2/tau^2+s^2)^{1/2}+B )d tau + C eps_1 =: T + C eps_1.   (M_1 = 0: the same with mu = 0.)
**Elementary inequality:**  T <= log 9 - 0.005 + (1/2)log(1+s^2/4)  for v <= log 21, all s >= 0, 0 <= e <= 1+3s/(4 pi).                                        (6.8)
Since dT/dB <= 1/B and B >= 2.7/5, T grows at most by (v-log 21)/2.7 if v > log 21. So (6.4) gives vm-eps_1 <= (m-1)log 9 + log 9 - 0.005 + (v-log 21)_+/2.7 + C eps_1, that is m(v-log 9) <= -0.005+(v-log 21)_+/2.7+C'eps: impossible for small eps, as v > log 9. This proves the Claim and Theorem 5.
*Proof of (6.8).* T = 1+int_0^1 log( (4mu^2+s^2tau^2)^{1/2}+B tau )d tau. By concavity of log on [0,1/2] and [1/2,1]
  T <= T_A := 1+(1/2)log[ ( (4mu^2+s^2/12)^{1/2}+B/4 )( (4mu^2+7s^2/12)^{1/2}+3B/4 ) ],   and T <= T_L := ( (alpha+gamma)log(alpha+gamma)-alpha log alpha )/gamma, alpha = 2mu, gamma = s+B.
min(T_A,T_L)-(1/2)log(1+s^2/4) <= 2.1914 for 0 <= s <= 8 (`code_C2/const9_check.py`: upper bounds on cells of side 0.004; the maximum is at s = 2.1, e = 0, where T_A alone is enough; log 9 = 2.19722). For s >= 8 write e = s e': mu/s, B/s and the range of e' decrease in s, so
T-log(s/2) is largest at s = 8, where it is <= 2.1135. QED

*Remarks.* (1) The proof uses only Nazarov's lemma (finiteness of V_m), the zero count for strips and near-optimality; complex zeros need no special treatment. (2) As |E|/|I| -> 0 only the near zeros matter and the same proof gives constants close to 5.9; with a linear program for the far zeros
(`absc3.py`) about 6.3 instead of 9 seems possible for all ratios. The functional with the logarithmic mean cannot give less than 2e. (3) An unproved inequality that would simplify and improve the argument: (V') Y d/dY(P_Y*log|p|)(x) <= m for all p in H_Lambda, x real, Y > 0. It holds if all zeros of p are in one closed
half plane (induction: remove one extreme frequency and use the Schwarz-Pick lemma), and in all numerical tests; for general p the induction step fails (`polystep.py`: 1.03 instead of 1 for polynomials of degree 8).


## 7. What is covered now, what is open; errata to the first text

(T4), fixed ratio |E|/|I| >= delta_0, loss e^{o(n)}. Covered: lists all of whose blocks of positive proportion are, up to o(n) changes, well spread, or have gaps <= 0.65/|I|, or have o(n) different elements, or lie in finitely many intervals of length o(n/|I|), or consist of o(n/log n) runs of one progression with step <= pi/|I|.
By other methods (sup norm only): all gaps <= 2.19/|I| up to total length o(n/|I|) ([C1]); at most kappa_*n different elements ([M], Theorem M5); spread <= 2.19(r(delta)-1)(n-1)/|I| ([C2], Theorem F); o(n/log n) blocks of any progression plus o(n/log n) arbitrary frequencies (line P); |E| <= delta_0|I|, delta_0 a small absolute
constant (constructors A, B); |E| near |I| (first text, Theorem H).
Open: ratios in the middle range and a block of positive proportion with bounded normalised spread and a continuous limit distribution, in which a positive proportion of the gaps is larger than 2.19/|I|, without such a structure. Examples (|I| = 1, |E| = 1/2): pairs {5k,5k+eps}; random lists of density 1/3; two progressions with
different steps at distance n. For ALL lists one now has 9 in place of 4 (Theorem 5).
*Conjecture (numerics, `thm5test.py`, n <= 4):* the best constant in the first inequality of (6.0) is 2e, the value for polynomials.

*Errata to `constructor_C.md` (version 1; found by the hostile audit; the claims are not affected).* (1) Corollary H1 is not new, it is contained in the theorem of the sheet N234. (2) Remark (3) of Section 1 quotes "(3.6)"; it should be Lemma 2.2 and (4.2).
*Errata to `constructor_C2.md` (hostile audit `n129_C2b_audit_hostile.md`: VALID WITH FIXES; all statements stay).*
(1) End of the proof of Theorem E: a removal step can shrink the block by more than one element. Let s_1 = n-J-|B_J| >= 0 be the number of elements that are lost without a removal step. By (E.2) and the bounds for the last block, D(p) <= J(l-0.13)+|B_J|l+8eps n = nl-s_1l-0.13J+8eps n <= nl-0.13(n-|B_J|)+8eps n, since l >= log 4.
If every block with more than (1-theta)n elements has (W), then |B_J| <= max((1-theta)n, eps n), so D(p) <= (n-1)l+10eps n-0.13 theta n. End of the proof of E1: with s_1 = n-1-J-m_J, D(p) <= J(l-0.13)+m_J(l+7) <= (n-1)l-0.13(n-1-m_J)+7m_J, and m_J = 0 for n < 200, m_J <= 0.01(n-1) for n >= 200; so D(p) <= (n-1)(l-0.04).
(2) Credit: Corollary A1 and the last sentence of Theorem G are contained in the theorem of the sheet N234 (base -> 1 for |E|/|I| -> 1); new are Theorem H+, Corollary A2 and the rate in (G.1). (3) Lemma H: assume first by approximation that the frequencies of p are different; then |p| is bounded on R and log|p(b')|-m log(e-b') -> -infinity.
(4) Proposition B, Step 0: take p_i with the same extreme frequencies as p. (5) Example (1) after E2: mutual distances >= 2K/|I|. (6) A short proof of (0.1) is in the audit file, item (a).
