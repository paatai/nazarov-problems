Curated by Paata Ivanisvili

# N130, blind reconstruction of Theorem B, Theorem C, Corollary D (statements file n130_4B_blind_statements.md, md5 0c6681933019b9344bb6073394a2c19a)

Started 30 December 2026, 03:05 PST. Status: COMPLETE (all proofs written out; see the end of Section 10 for what was not checked).

## 0. What was read, level, independence

- Statements file, all lines except the last one ("Hint"). The hint was NOT read.
- The sheet problems/N130-*/problem.tex. WARNING ABOUT INDEPENDENCE: on this branch the sheet contains, besides the statement and the previous results, a section "Our progress" with a page of main ideas of the proof of Theorem C (corners, induction over corners, one-sided combinations of translates glued by the corona theorem, the cut at points of small density) and an outline of "C implies B" and of the proof of D. I read this section together with the rest of the sheet before I noticed it. So this is a reconstruction of complete proofs from a published outline of ideas, not a reconstruction from the bare statements. Nothing else about the problem was opened.

## 1. Verdicts

- **Theorem C: PROVED** (Section 6), in a stronger form: A_0, B_0 >= 0 arbitrary, T in [-A_0-2a,-A_0], S in [-B_0-2b,-B_0], ||g|| <= 1, C_1 = 1770.
- **Theorem B: PROVED** (Section 7), both forms, c_* = 1/(16 C_1^2), C_* = 5 C_1.
- **Corollary D: PROVED** (Section 8).

Level 1: no "level 2 request" was sent and the hint line was not read. But see the warning in Section 0: the outline of ideas in the sheet was known to me.

Structure: Lemma 1 (cut), Lemma 2 (passage), Lemma 3 (gap), Lemma 4 (small product, corona theorem) => Lemmas 5-7 (one corner, good points, one step) => Theorem C => Theorem B => Corollary D. Section 9: second proof of the gluing step, without the corona theorem.

## 2. Notation and tools

p_y(t) = (1/pi) y/(y^2+t^2); om(z,X) = int_X p_y(x-t) dt for z = x+iy, y > 0, X in R (harmonic measure). H^2 = {f in L^2(R): f^ = 0 a.e. on R_-}; such f extends to C_+ by f(z) = int_0^inf f^(xi) e^{2 pi i z xi} dxi = int p_y(x-t) f(t) dt. Q_T f = f 1_{(-inf,T)}, P_S = P_{<S}, Q_{-inf} = P_{-inf} = 0, Q = Q_0, P = P_0. So H^2 = ker P. "Measurable" sets may be replaced by Borel sets that differ by null sets.

**(2.1) Symmetries.** J f = conj(f^). Then (Jf)^ = conj(f), so J is an antilinear isometry, J^2 = 1, J P_S = Q_S J, J Q_T = P_T J. Hence ||P Q Jv|| = ||Q P v||. The unitary map W v(x) = e^{-2 pi i S x} v(x+T) has |Wv(x)| = |v(x+T)|, |(Wv)^(xi)| = |v^(xi+S)|, W Q_T = Q W, W P_S = P W; it moves the corner (T,S) to (0,0).

**(2.2) Jensen.** Let F in H^2, z = x+iy in C_+, X in R, 0 < c <= om(z,X), u = int_X |F(t)| p_y(x-t) dt, U = int_R |F(t)| p_y(x-t) dt. Then |F(z)| <= 2 u^c U^{1-c}.
Proof. Let F be not 0, om = om(z,X) < 1 (om = 1 is trivial). log|F(z)| <= int log|F(t)| p_y(x-t) dt (classical; e.g. Garnett, Bounded Analytic Functions, Ch. II). Concavity of log on X and on R\X gives |F(z)| <= (u/om)^om ((U-u)/(1-om))^{1-om} <= 2 u^om U^{1-om} = 2U (u/U)^om <= 2U (u/U)^c, because -om log om - (1-om) log(1-om) <= log 2 and u <= U. []

**(2.3) Vertical half-line.** For phi >= 0 in L^2(R) let R phi(y) = int p_y(t) phi(t) dt. Then ||R phi||_{L^2(0,inf)} <= ||phi||. In particular ||F(i .)||_{L^2(0,inf)} <= ||F|| for F in H^2.
Proof. With g(t) = phi(t)+phi(-t), t > 0, ||g|| <= 2^{1/2} ||phi||, we have R phi(y) = int_0^inf g(ys) ds/(pi(1+s^2)). By Minkowski ||R phi|| <= ||g|| (1/pi) int_0^inf s^{-1/2}/(1+s^2) ds = ||g||/2^{1/2}. []

**(2.4) Duality.** ||P Q w|| = sup |int_{-inf}^0 w H dx| over H in H^2, ||H|| <= 1; it is enough to take H with H^ in C_c^inf((0,inf)).
Proof. <PQw,psi> = int_{-inf}^0 w conj(P psi) dx, and psi -> conj(P psi) maps the unit ball of L^2 onto the unit ball of H^2. []

**(2.5) Corona theorem (published version that is used).** S. Treil, B. D. Wick, *The matrix-valued H^p corona problem in the disk and polydisk*, J. Funct. Anal. 226 (2005), no. 1, 138-172, DOI 10.1016/j.jfa.2005.04.010, arXiv:math/0409494, Theorem 0.1 (numbering of the arXiv version):

> Let F in H^inf(D; E -> E_*), dim E_* = r < +inf, such that delta^2 I <= F F^* <= I for some 0 < delta^2 <= 1/e. For 1 <= p <= inf if g in H^p(D; E_*) then the equation F f = g has an analytic solution f in H^p(D; E) with the estimate ||f||_p <= ( (C/delta^{r+1}) log(1/delta^{2r}) + 1/delta ) ||g||_p, with C = sqrt(1+e^2) + sqrt(e) + sqrt(2) e ~ 8.38934. Remark. Note, that we do not assume dim E < +inf here.

(Wording checked in the PDF of the arXiv version, p. 4. The site of the journal refused the download, so the numbering and wording of the printed version were not compared. Section 9 shows that nothing depends on this theorem. Hilbert spaces are separable there. For countably many functions the theorem goes back to Rosenblum 1980 and Tolokonnikov 1981, after Carleson 1962.) I use it with r = 1, E = l^2, E_* = C, p = inf, g = 1, moved from D to C_+ by a conformal map:

(C) *If c_1, c_2, ... are analytic in C_+ and delta^2 <= sum |c_n(z)|^2 <= 1 for all z in C_+, 0 < delta <= 1, then there are analytic d_n in C_+ with sum c_n d_n = 1 and (sum |d_n(z)|^2)^{1/2} <= D := 25 delta^{-4} for all z.*

Indeed, if delta^2 <= 1/e, then log(1/delta^2) <= delta^{-2}/e, and the bound of the theorem is at most (C/e+1) delta^{-4} <= 5 delta^{-4}. If delta^2 > 1/e, take 1/e in place of delta^2: the bound is C e + e^{1/2} < 25.

## 3. Three lemmas without the corona theorem

**Lemma 1 (cut).** Let e in R_-, |e n (-s,0)| <= s/2 for all s > 0 ("n" = intersection). Let A in H^2, ||A|| <= K, ||A 1_{R_- \ e}|| <= eps. Then ||P Q A|| <= 2 K^{3/4} eps^{1/4}.

Proof. (a) By the layer cake formula om(iy,e) = int_0^inf (-p_y'(r)) |e n (-r,0)| dr <= (1/2) int_0^inf (-p_y'(r)) r dr = (1/2) int_0^inf p_y = 1/4. So om(iy, R_- \ e) >= 1/2 - 1/4 = 1/4 for all y > 0. By (2.2) with c = 1/4, |A(iy)| <= 2 u(y)^{1/4} U(y)^{3/4}, where u = R(|A| 1_{R_- \ e}), U = R(|A|). By Hoelder and (2.3), int_0^inf |A(iy)|^2 dy <= 4 ||u||^{1/2} ||U||^{3/2} <= 4 eps^{1/2} K^{3/2}.
(b) Let H in H^2, ||H|| <= 1, H^ in C_c^inf((0,inf)). If also A^ in C_c^inf((0,inf)), then |A H(x+iy)| <= C(1+x^2)^{-1} e^{-cy} for y >= 0, and Cauchy's theorem in the quarter-plane {x < 0, y > 0} gives int_{-inf}^0 A H dx = -i int_0^inf A(iy) H(iy) dy. By (2.3) both sides are continuous in A in H^2, so this holds for all A in H^2. By (2.3) and (a) its modulus is <= ||A(i .)|| ||H(i .)|| <= 2 eps^{1/4} K^{3/4}. Now use (2.4). []

**Lemma 2 (from one function to the other one).** Let ||v|| <= 1, sigma in R_-, |sigma n (-s,0)| <= s/2 for all s > 0, 0 <= eps <= 1, ||v^ 1_{R_- \ sigma}|| <= eps and ||P Q v|| <= eps. Then ||Q P v|| <= 4 eps^{1/4}.

Proof. Let w = v 1_{(0,inf)} = v - Qv. Then w^ - v^ = -(PQv)^ on R_-, so ||w^ 1_{R_- \ sigma}|| <= 2 eps. The function A = Jw has A^ = conj(w) = 0 on R_-, so A in H^2, ||A|| <= 1, |A| = |w^|. Lemma 1 with e = sigma gives ||Q P w|| = ||P Q J w|| <= 2 (2 eps)^{1/4}. Since QPv = QPw + QPQv, we get ||QPv|| <= 2 (2 eps)^{1/4} + eps <= 4 eps^{1/4}. []

**Lemma 3 (a bounded gap in x).** Let ||v|| <= 1, l, b' > 0, e in (-l,0), |e n (-s,0)| <= s/2 for all s > 0, sigma in R_-, |sigma| <= b', ||v 1_{R_- \ e}|| <= eps, ||v^ 1_{R_- \ sigma}|| <= eps, 0 < eps <= 1. Then ||P Q v|| <= 6 e^{8 b' l} eps^{1/32}. (Nothing is assumed about sigma except its measure.)

Proof. Put h = 4b'/pi and K = e^{2 pi h l} = e^{8 b' l}.
(a) *At depth h the set sigma is invisible.* Let v_1 = v 1_{(-l,inf)}. Since (-inf,-l] is in R_- \ e, ||v - v_1|| <= eps, so ||v_1^ 1_{R_- \ sigma}|| <= 2 eps. For Im zeta <= 0 let V(zeta) = int_{-l}^inf v(x) e^{-2 pi i x zeta} dx and F(zeta) = e^{-2 pi i l zeta} V(zeta) = int_{-l}^inf v(x) e^{-2 pi i (x+l) zeta} dx. F is an H^2 function of the lower half-plane, |F| = |v_1^| on R, |V(xi-ih)| = K |F(xi-ih)|. For xi < 0 the harmonic measure of R_- \ sigma at xi - ih (in C_-) is at least 1/2 - b'/(pi h) = 1/4. By (2.2) in C_- with c = 1/4, |F(xi-ih)| <= 2 (p_h * phi_1)(xi)^{1/4} (p_h * phi_2)(xi)^{3/4}, phi_1 = |v_1^| 1_{R_- \ sigma}, phi_2 = |v_1^|. Hoelder and ||p_h * phi|| <= ||phi|| give ||F(. - ih) 1_{R_-}|| <= 2 (2 eps)^{1/4} <= 2.4 eps^{1/4}.
(b) *Cut.* Let v_h(x) = v_1(x) e^{-2 pi h x}. Then ||v_h|| <= K and v_h^(xi) = V(xi-ih), so ||P v_h|| <= 2.4 K eps^{1/4}. Let A = v_h - P v_h in H^2, ||A|| <= K. As v_h = 0 on (-inf,-l) and |v_h| <= K|v| elsewhere, ||A 1_{R_- \ e}|| <= K eps + 2.4 K eps^{1/4} <= 3.4 K eps^{1/4}. Lemma 1 gives ||P Q A|| <= 2 K^{3/4} (3.4 K eps^{1/4})^{1/4} <= 2.8 K eps^{1/16}, so ||P Q v_h|| <= ||PQA|| + ||P v_h|| <= 5.2 K eps^{1/16}.
(c) *Back to the real line.* Let u = v 1_{(-l,0)} and U(zeta) = int_{-l}^0 v(x) e^{-2 pi h x} e^{-2 pi i x zeta} dx for Im zeta >= 0. U is an H^2 function of C_+ with boundary values (Q v_h)^, ||U|| <= K, ||U 1_{R_-}|| = ||P Q v_h|| <= 5.2 K eps^{1/16}, and U(xi+ih) = u^(xi). For xi < 0 we have om(xi+ih, R_-) >= 1/2, so (2.2) with c = 1/2 and Cauchy-Schwarz give ||u^ 1_{R_-}|| <= 2 (||U 1_{R_-}|| ||U||)^{1/2} <= 4.6 K eps^{1/32}. Finally Qv = u + v 1_{(-inf,-l]}, so ||P Q v|| <= 4.6 K eps^{1/32} + eps <= 6 K eps^{1/32}. []

## 4. The case |E| |Sigma| <= 2^{-13}

**Lemma 4 (small product).** Let ||v|| <= 1, a', b' > 0, a'b' <= c_1 := 2^{-13}, e, sigma in R_- Borel, |e| <= a', |sigma| <= b', |e n (-s,0)| <= s/2 for all s > 0, ||v 1_{R_- \ e}|| <= eps, ||v^ 1_{R_- \ sigma}|| <= eps, 0 < eps <= 1. Then ||P Q v|| <= 230 eps^{1/8}.

Notation: N = log(1/eps) >= 0, l = 128 a', I = (l,2l), dmu(L) = dL/l (probability measure on I), eta = 1/32.

**Step 1 (each point lies in few of the sets e_L).** For L in I let e_L = R_- n U_{k>=1} (e + kL). For x in R, with t = kL,
mu{L: x in e_L} <= sum_{k>=1} (1/l) int_l^{2l} 1_e(x-kL) dL = (1/l) int_0^inf 1_e(x-t) S(t) dt, S(t) = sum of 1/k over the integers k >= 1 with t/(2l) < k < t/l.
S <= 2: with tau = t/l, S = 0 for tau <= 1, S <= 1 for 1 < tau <= 2; for tau > 2 there are at most tau/2+1 integers in (tau/2,tau), each 1/k < 2/tau, so S < 1+2/tau < 2. Hence mu{L: x in e_L} <= 2|e|/l <= 1/64 for every x, and after integration against p_y
(4.1) int_I om(z,e_L) dmu(L) <= 1/64 for all z in C_+.

**Step 2 (one-sided combinations of translates; Nazarov's device).** Let L in I and let sigma_L be the image of L sigma in R/Z; |sigma_L| <= L|sigma| <= 2 l b' = 256 a'b' <= eta. Let q_L(w) = sum_{k>=0} q_{L,k} w^k be the outer function in D with |q_L(e^{-2 pi i tau})| = e^{-N} on sigma_L and = exp(N|sigma_L|/(1-|sigma_L|)) off sigma_L. The mean of log|q_L| is 0, so (normalization) q_{L,0} = q_L(0) = 1, and |q_L| <= e^{2 eta N}. Define G_L in L^2 by G_L^(xi) = q_L(e^{-2 pi i L xi}) v^(xi). Then ||G_L|| <= e^{2 eta N}.
*Frequencies.* For xi in sigma the factor has modulus e^{-N}; so ||P G_L|| <= e^{-N} + e^{2 eta N} eps <= 2 e^{-(1-2eta)N}.
*Space.* For 0 < r < 1 the series sum_{k>=0} r^k q_{L,k} v(.-kL) converges in L^2, its transform is q_L(r e^{-2 pi i L xi}) v^(xi), so it tends to G_L in L^2 for r -> 1. Let v' = v 1_{R_- \ e}. If x in R_- \ e_L and k >= 1, then x-kL in R_- \ e, so v(x-kL) = v'(x-kL). Hence on R_- \ e_L the sum over k >= 1 equals sum_{k>=1} r^k q_{L,k} v'(x-kL), whose L^2(R) norm is <= (e^{2 eta N}+1)||v'|| <= 2 e^{2 eta N} eps. With r -> 1: ||(G_L - v) 1_{R_- \ e_L}|| <= 2 e^{-(1-2eta)N}.
So F_L := G_L - P G_L satisfies
(4.2) F_L in H^2, ||F_L|| <= e^{2 eta N}; (4.3) ||(F_L - v) 1_{R_- \ e_L}|| <= 4 e^{-(1-2eta)N}.

**Step 3 (gluing).** Let O_L be the outer function in C_+ with |O_L(z)| = exp(-N om(z,e_L)); so |O_L| <= 1, |O_L| = e^{-N} a.e. on e_L and = 1 a.e. on R \ e_L. By (4.2), (4.3)
(4.4) ||O_L (F_L - v) 1_{R_-}|| <= 4 e^{-(1-2eta)N} + e^{-N}(e^{2 eta N}+1) <= 6 e^{-(1-2eta)N}.
By (4.1) and Jensen's inequality for exp, int_I |O_L(z)|^2 dmu(L) >= exp(-2N int_I om(z,e_L) dmu) >= e^{-N/32} =: delta^2 for all z in C_+.
(Measurability: {(L,x): x in e_L} and {(L,tau): tau in sigma_L} are Borel sets, so O_L(z), q_L(r e^{-2 pi i L xi}) and their boundary values are, up to null sets, Borel in all variables; G_L(x) is the inverse Fourier transform in the second variable of an element of L^2(I x R).)
Let (phi_n) be an orthonormal basis of L^2(I,mu) and c_n(z) = int_I O_L(z) conj(phi_n(L)) dmu(L), analytic in C_+. By Parseval sum|c_n(z)|^2 = int_I |O_L(z)|^2 dmu in [delta^2,1]. Take d_n from (C); D = 25 delta^{-4} = 25 e^{N/16}. On the boundary, for a.e. x in R:
 (i) c_n(x) = int_I O_L(x) conj(phi_n(L)) dmu(L), because O_L(z) = int p_y(x-t) O_L(t) dt and by Fubini c_n is the Poisson integral of the right side;
 (ii) sum|d_n(x)|^2 <= D^2 (pass to the limit in finite sums) and sum c_n(x) d_n(x) = 1: the partial sums s_m are bounded by D in C_+ and a.e. on R, s_m -> 1 in C_+, s_m -> s a.e. on R; dominated convergence in the Poisson integral gives int p_y(x-t) s(t) dt = 1 for all x+iy, so s = 1 a.e.
Let Y_n(x) = int_I O_L(x) F_L(x) conj(phi_n(L)) dmu(L). O_L F_L in H^2 and H^2 is closed, so Y_n in H^2. By Parseval int_R sum|Y_n|^2 dx = int_I ||O_L F_L||^2 dmu <= e^{4 eta N}. As |sum_{n=p}^q d_n Y_n| <= D (sum_{n=p}^q |Y_n|^2)^{1/2}, the series A := sum d_n Y_n converges in L^2(R), A in H^2 and ||A|| <= D e^{2 eta N} = 25 e^{N/8}.
On R_- we have v = sum d_n c_n v, and Y_n - c_n v = int_I O_L (F_L - v) conj(phi_n(L)) dmu(L), so by Cauchy-Schwarz and Parseval |A - v|^2 <= D^2 int_I |O_L|^2 |F_L - v|^2 dmu(L) a.e. on R_-. With (4.4):
(4.5) ||(A - v) 1_{R_-}|| <= 6 D e^{-(1-2eta)N} = 150 e^{N/16 - 15N/16} = 150 e^{-7N/8}.

**Step 4 (cut).** ||A 1_{R_- \ e}|| <= eps + 150 e^{-7N/8} <= 151 e^{-7N/8}. Lemma 1 with K = 25 e^{N/8} gives ||P Q A|| <= 2 (25 e^{N/8})^{3/4} (151 e^{-7N/8})^{1/4} <= 79 e^{(3/32-7/32)N} = 79 e^{-N/8}. So ||P Q v|| <= ||PQA|| + ||(A-v) 1_{R_-}|| <= 79 e^{-N/8} + 150 e^{-7N/8} <= 230 eps^{1/8}. []

(A second proof of Step 3-4, which does not use the corona theorem at all, is in Section 9.)

## 5. One corner, and the choice of the corners

For f in L^2 and T, S in [-inf,0] put D(T,S) = max(||P_S Q_T f||, ||Q_T P_S f||). So D(T,S) <= ||f||, and D(-inf,S) = D(T,-inf) = 0.

**Lemma 5 (reduction to a small part of E and Sigma).** Let ||f|| <= 1, ||f 1_{R_- \ E}|| <= eps, ||f^ 1_{R_- \ Sigma}|| <= eps, -inf <= T' < T <= 0, -inf <= S' < S <= 0, D(T',S) <= eps, D(T,S') <= eps. Put v = (1-P_{S'})(1-Q_{T'}) f, e = E n (T',T), sigma = Sigma n (S',S). Then ||v|| <= 1 and
(5.1) ||v 1_{(-inf,T) \ e}|| <= 3 eps, ||v^ 1_{(-inf,S) \ sigma}|| <= 3 eps;
(5.2) ||P_S Q_T f|| <= ||P_S Q_T v|| + 3 eps, ||Q_T P_S f|| <= ||Q_T P_S v|| + 3 eps.

Proof. We use Q_T Q_{T'} = Q_{T'}, P_S P_{S'} = P_{S'} and ||P_{S'} Q_{T'} f|| = ||P_{S'} P_S Q_{T'} f|| <= D(T',S) <= eps.
Q_T v = (Q_T - Q_{T'}) f - Q_T P_{S'} f + Q_T P_{S'} Q_{T'} f = f 1_{[T',T)} + r_1 with ||r_1|| <= D(T,S') + eps <= 2 eps. Since f 1_{[T',T)} has norm <= eps outside e, the first part of (5.1) follows.
P_S v = (P_S - P_{S'})(1 - Q_{T'}) f = (P_S - P_{S'}) f - r_2 with r_2 = (1-P_{S'}) P_S Q_{T'} f, ||r_2|| <= eps. The transform of (P_S - P_{S'}) f is f^ 1_{[S',S)}, of norm <= eps outside sigma. This is the second part of (5.1).
P_S Q_T f = P_S (f 1_{[T',T)}) + P_S Q_{T'} f = P_S Q_T v - P_S r_1 + P_S Q_{T'} f, and the last two terms have norms <= 2 eps, <= eps.
Q_T P_S f = Q_T (P_S - P_{S'}) f + Q_T P_{S'} f = Q_T P_S v + Q_T r_2 + Q_T P_{S'} f, and the last two terms have norms <= eps. []

**Good points.** Let E in R_-, |E| <= a, a > 0. A point T <= 0 is *good for E* if |E n (T-s,T)| <= s/2 for all s > 0.

**Lemma 6.** (i) Every closed interval in (-inf,0] of length 2a contains a good point. (ii) Let T_* be good and kappa > 0. There are good points T_1 < ... < T_n = T_*, n <= 2a/kappa + 1, such that with T_0 = -inf for every i = 1,...,n either |E n (T_{i-1},T_i)| <= kappa ("small step"), or i >= 2 and T_i - T_{i-1} <= 2a ("gap").

Proof. Let m(x) = |E n (-inf,x)|, F(x) = m(x) - x/2 on R, F_*(x) = min_{t<=x} F(t); the minimum exists, since F is continuous and F(t) -> +inf for t -> -inf. F_* is continuous and non-increasing. F(T) - F(T-s) = |E n (T-s,T)| - s/2, so T <= 0 is good iff F(T) = F_*(T). Let (alpha,beta) be a component of the open set {F > F_*}. *It is bounded and beta - alpha = 2|E n (alpha,beta)| <= 2a.*
Bounded on the left: given r in R take y > F(r) and x = min{t: F(t) <= y}; then F(x) = y < F on (-inf,x), so F(x) = F_*(x), and x < r. So points with F = F_* exist to the left of every point. Bounded on the right: F(x) = |E| - x/2 for x >= 0, so F(x) = F_*(x) for large x. F_* is constant on (alpha,beta): if x < x' are in (alpha,beta) and F_*(x') < F_*(x), then F_*(x') = F(t) for some t in (x,x'], and F_*(t) <= F(t) = F_*(x') <= F_*(t), so F(t) = F_*(t), a contradiction. By continuity F(alpha) = F_*(alpha) = F_*(beta) = F(beta), that is |E n (alpha,beta)| = (beta-alpha)/2.
(i) A closed interval of length 2a without good points would lie in one component, whose length would be > 2a; impossible.
(ii) Suppose that T_i < T_* is constructed (i >= 0; m(-inf) = 0). Let x = max{t <= T_*: m(t) <= m(T_i) + kappa}; x > T_i.
 - If x = T_*, put T_{i+1} = T_* (small step) and stop.
 - If x < T_*, then m(x) = m(T_i) + kappa. If x is good, put T_{i+1} = x (small step).
 - If x < T_* is not good, let (alpha,beta) be the component that contains x. T_i and T_* are good (or T_i = -inf), so T_i <= alpha < x < beta <= T_*; alpha and beta are good. If T_i < alpha, put T_{i+1} = alpha (small step, since m(alpha) <= m(x)) and T_{i+2} = beta (gap). If T_i = alpha, put T_{i+1} = beta (gap). In both cases m increases from T_i to beta by at least kappa. Stop if beta = T_*.
So the steps are grouped into groups of at most two steps; each group increases m by at least kappa, except possibly the last group, which consists of one step. As 0 <= m <= a, there are at most a/kappa complete groups. So the procedure stops and n <= 2a/kappa + 1. A gap starts at alpha > -inf, so i >= 2 there. []

**Lemma 7 (one step of the induction).** Let ||f|| <= 1, |E| <= a, |Sigma| <= b, a, b > 0, 0 < eps <= 1, ||f 1_{R_- \ E}|| <= eps, ||f^ 1_{R_- \ Sigma}|| <= eps. Let T' < T <= 0 and S' < S <= 0 (T' = -inf, S' = -inf allowed), T good for E, S good for Sigma, D(T',S) <= eps, D(T,S') <= eps. Suppose that at least one of the following holds:
 (A) T' > -inf and T - T' <= 2a; (B) S' > -inf and S - S' <= 2b; (C) |E n (T',T)| |Sigma n (S',S)| <= kappa kappa' = 2^{-13}, where |E n (T',T)| <= kappa, |Sigma n (S',S)| <= kappa', kappa, kappa' > 0.
Then D(T,S) <= 21 e^{4ab} eps^{1/128}.

Proof. If 3 eps > 1, the right side is > 1 >= D(T,S). Let eps_1 = 3 eps <= 1. Take v from Lemma 5 and move the corner to 0: v_0 = W v with W from (2.1), e_0 = E n (T',T) - T, sigma_0 = Sigma n (S',S) - S. By (5.1) ||v_0 1_{R_- \ e_0}|| <= eps_1 and ||v_0^ 1_{R_- \ sigma_0}|| <= eps_1. Because T and S are good, |e_0 n (-s,0)| <= s/2 and |sigma_0 n (-s,0)| <= s/2 for all s > 0. Put eps_2 = 230 e^{16ab} eps_1^{1/32} >= eps_1. *Claim:* ||P Q v_0||, ||Q P v_0|| <= 4 eps_2^{1/4}. Let eps_2 <= 1 (otherwise trivial).
 Case (A): e_0 in (-2a,0), |sigma_0| <= b. Lemma 3 with l = 2a, b' = b gives ||P Q v_0|| <= 6 e^{16ab} eps_1^{1/32} <= eps_2.
 Case (C): Lemma 4 with a' = kappa, b' = kappa' gives ||P Q v_0|| <= 230 eps_1^{1/8} <= eps_2.
 In both cases Lemma 2 (with sigma_0 and eps_2) gives ||Q P v_0|| <= 4 eps_2^{1/4}.
 Case (B): the function J v_0 has |J v_0| = |v_0^|, |(J v_0)^| = |v_0|. So Lemma 3 for J v_0 with sigma_0 in (-2b,0) as the set in x, l = 2b, and e_0 as the set in xi, b' = a, gives ||Q P v_0|| = ||P Q J v_0|| <= 6 e^{16ab} eps_1^{1/32} <= eps_2, and Lemma 2 for J v_0 (with e_0) gives ||P Q v_0|| = ||Q P J v_0|| <= 4 eps_2^{1/4}.
By (5.2) D(T,S) <= 4 eps_2^{1/4} + 3 eps <= 4 (230)^{1/4} 3^{1/128} e^{4ab} eps^{1/128} + 3 eps <= 21 e^{4ab} eps^{1/128}. []

## 6. Theorem C

**Theorem C (proved in a stronger form).** Let C_1 = 1770. Let f, E, Sigma, a, b, M be as in Theorem C, and let A_0, B_0 >= 0 be arbitrary. Then there are T in [-A_0-2a,-A_0] and S in [-B_0-2b,-B_0] with D(T,S) <= e^{-M'}, M' = M exp(-C_1(1+(ab)^{1/2})), and f = g+h as in the statement, even with ||g|| <= 1.

Proof. By Lemma 6(i) choose T_* in [-A_0-2a,-A_0] good for E and S_* in [-B_0-2b,-B_0] good for Sigma. Let c_1 = 2^{-13}, kappa = (c_1 a/b)^{1/2}, kappa' = (c_1 b/a)^{1/2}; so kappa kappa' = c_1 and a/kappa = b/kappa' = (ab/c_1)^{1/2}. Lemma 6(ii) for (E,a,kappa,T_*) and for (Sigma,b,kappa',S_*) gives chains -inf = T_0 < ... < T_n = T_*, -inf = S_0 < ... < S_m = S_* of good points with n, m <= 2(ab/c_1)^{1/2} + 1.

Put N_0 = M, N_{k+1} = N_k/128 - 4(1+ab). *Claim:* D(T_i,S_j) <= exp(-N_{i+j-1}) for 1 <= i <= n, 1 <= j <= m.
Induction on i+j. If N_{i+j-1} <= 0, the claim is trivial, since D <= 1. Let N_{i+j-1} > 0. Then N_k = 128(N_{k+1}+4(1+ab)) shows that all N_k with k <= i+j-1 are positive, so they decrease in k and are <= M. Let eps = exp(-N_{i+j-2}) in [e^{-M},1]. D(T_{i-1},S_j) <= eps: it is 0 if i = 1, otherwise it is the claim for (i-1,j). In the same way D(T_i,S_{j-1}) <= eps. If (T_{i-1},T_i) is a gap, then (A) of Lemma 7 holds; if (S_{j-1},S_j) is a gap, then (B) holds; otherwise both steps are small and (C) holds, because kappa kappa' = c_1. So D(T_i,S_j) <= 21 e^{4ab} eps^{1/128} <= exp(-N_{i+j-2}/128 + 4ab + 4) = exp(-N_{i+j-1}). (log 21 < 4.)

*Counting.* Let t = 1+(ab)^{1/2} >= 1 and k = n+m-1 <= 4(ab/c_1)^{1/2} + 1 <= 363 t (4 * 2^{6.5} < 363). Then N_k >= 128^{-k} M - 5(1+ab) >= e^{-1762 t} M - 5t^2 (363 log 128 < 1762; 1+ab <= t^2). Since M >= e^{1770 t}, e^{-1762 t} M >= e^{8t} >= 32 t^2 >= 10 t^2, so N_k >= (1/2) e^{-1762 t} M >= e^{-1763 t} M >= e^{-C_1 t} M = M'. So D(T_*,S_*) = D(T_n,S_m) <= e^{-M'}. Put T = T_*, S = S_*.

*Decomposition.* g = (1-P_S)(1-Q_T) f, h = f - g = (1-P_S) Q_T f + P_S f. Then g^ = 0 on (-inf,S), ||g|| <= 1, ||h|| <= ||Q_T f|| + ||P_S f|| = ||f 1_{(-inf,T)}|| + ||f^ 1_{(-inf,S)}||, and Q_T g = -Q_T P_S (1-Q_T) f = -Q_T P_S f + Q_T P_S Q_T f has norm <= 2 D(T,S) <= 2 e^{-M'}. []

This contains Theorem C as stated: there A_0 >= 2000a, B_0 >= 2000b, and [-A_0-2a,-A_0] is contained in [-A_0-200a,-A_0]. The hypotheses A_0 >= 2000a, B_0 >= 2000b are not needed.

**Order of the constants** (all absolute): density 1/2 in the definition of good points => exponent 1/4 in Lemma 1 => corona bound 25 delta^{-4} => l = 128a', c_1 = 2^{-13} (so that the losses e^{N/16}, e^{2 eta N} = e^{N/16} are small against the gain e^{-N/4}) => Lemma 4 => loss factor 128 and additive loss 4(1+ab) per step => number of steps <= 363 t => C_1 = 1770 => c_* = 1/(16 C_1^2) => C_* = 5 C_1.

## 7. Theorem B

Let C_1 = 1770, c_* = 1/(16 C_1^2), C_* = 5 C_1. For f in L^2, alpha_f and beta_f are non-increasing and tend to 0 (take E = (-a,0)), so A(M), B(M) are finite.

**Second form.** Let f be not 0 and suppose liminf (1+A(M))(1+B(M))/log^2 M < c_*. Then there are M_k -> inf with a_k b_k <= c_* log^2 M_k, where a_k = 1+A(M_k), b_k = 1+B(M_k). Let f_1 = f/||f||.
(a) *Hypotheses of Theorem C.* alpha_f(a_k) <= e^{-2M_k}, so there is E_k in R_-, |E_k| <= a_k, with int_{R_- \ E_k} |f|^2 <= 2e^{-2M_k}; hence int_{R_- \ E_k} |f_1|^2 <= 2||f||^{-2} e^{-2M_k} <= e^{-2m_k}, m_k := M_k/2, for large k. In the same way we get Sigma_k with |Sigma_k| <= b_k. Moreover C_1(1+(a_k b_k)^{1/2}) <= C_1 + (1/4) log M_k. So for large k the condition m_k >= exp(C_1(1+(a_k b_k)^{1/2})) holds, and m_k' = m_k exp(-C_1(1+(a_k b_k)^{1/2})) >= (1/2) e^{-C_1} M_k^{3/4} >= M_k^{1/2}.
(b) *Clean corners far away.* Theorem C for f_1 with A_0 = 2000 a_k + log M_k, B_0 = 2000 b_k + log M_k gives T_k, S_k <= -log M_k and f_1 = g_k + h_k. Since a_k, b_k >= 1, we have a_k, b_k <= a_k b_k <= log^2 M_k, so |T_k|, |S_k| <= 2201 log^2 M_k for large k. As T_k, S_k -> -inf, ||h_k|| -> 0. So g_k -> f_1 in L^2, ||g_k|| <= 2, g_k^ = 0 on (-inf,S_k), ||g_k 1_{(-inf,T_k)}|| <= 2 exp(-M_k^{1/2}).
(c) *The functions g_k at height y_k = 1/|S_k| -> 0.* Let u_k(x) = int_{S_k}^inf g_k^(xi) e^{-2 pi y_k xi} e^{2 pi i x xi} dxi. The factor e^{-2 pi y_k xi} is <= e^{2 pi} on (S_k,inf) and tends to 1 pointwise. So u_k -> f_1 in L^2. On the other hand G_k(x) = e^{-2 pi i S_k x} g_k(x) is in H^2, |G_k| = |g_k| on R, and |u_k(x)| = e^{-2 pi y_k S_k} |G_k(x+iy_k)| = e^{2 pi} |G_k(x+iy_k)|.
(d) *Jensen.* Fix R > 0, let |x| <= R and k so large that |T_k| >= R, |T_k| >= y_k. Then om(x+iy_k, (-inf,T_k)) >= (1/pi) int_{|T_k|+R}^inf y_k ds/(s^2+y_k^2) >= y_k/(2 pi (|T_k|+R)) >= 1/(4 pi |S_k T_k|) =: om_k. By Cauchy-Schwarz and ||p_y||^2 = 1/(2 pi y) the integrals in (2.2) are u <= 2 exp(-M_k^{1/2}) |S_k|^{1/2}, U <= 2 |S_k|^{1/2}. So |u_k(x)| <= 4 e^{2 pi} |S_k|^{1/2} exp(-om_k M_k^{1/2}) -> 0 uniformly on [-R,R], because |S_k| and 1/om_k are <= C log^4 M_k.
So f_1 = 0 a.e. on [-R,R] for every R, a contradiction. []

**First form.** Let f be not 0 and suppose that the liminf in the first form is 0. Then there are a_k, b_k -> inf with alpha_f(a_k) + beta_f(b_k) <= exp(-exp(C_*(a_k b_k)^{1/2})) =: e^{-2M_k}, and M_k -> inf. So A(M_k) <= a_k, B(M_k) <= b_k and (a_k b_k)^{1/2} = (log M_k + log 2)/C_*. Hence (1+A(M_k))(1+B(M_k))/log^2 M_k <= (1+a_k)(1+b_k)/log^2 M_k -> C_*^{-2} = 1/(25 C_1^2) < c_*. This contradicts the second form. []

## 8. Corollary D

Phi: (0,inf) -> [0,inf] decreasing majorizes |f| in distribution on R_- if |{x<0: |f(x)| > y}| <= |{t>0: Phi(t) > y}| for all y > 0.

*Claim.* If Phi(a) < inf, then alpha_f(a) <= a Phi(a)^2 + int_a^inf Phi^2. Proof: E = {x<0: |f(x)| > Phi(a)}. Since Phi is decreasing, {Phi > Phi(a)} is contained in (0,a], so |E| <= a. (If Phi(a) = 0, let y -> 0 in the definition.) And int_{R_- \ E} |f|^2 <= int_0^{Phi(a)} 2y |{x<0: |f| > y}| dy <= int_0^{Phi(a)} 2y |{t>0: Phi(t) > y}| dy = int_0^inf min(Phi(t),Phi(a))^2 dt. []

Let Phi(t) <= C exp(-e^{eps t^p}) for t >= t_0. For a >= t_0 we have exp(-2e^{eps t^p}) <= exp(-e^{eps a^p}) exp(-e^{eps t^p}) for t >= a, so the claim gives alpha_f(a) <= C^2 exp(-e^{eps a^p}) ( a exp(-e^{eps a^p}) + int_0^inf exp(-e^{eps t^p}) dt ) <= C' exp(-e^{eps a^p}). In the same way beta_f(b) <= C' exp(-e^{eps b^q}) for large b. For s -> inf take a = (s/eps)^{1/p}, b = (s/eps)^{1/q}. Then a, b -> inf, (ab)^{1/2} = (s/eps)^theta with theta = (1/p+1/q)/2 < 1, and
exp(exp(C_*(ab)^{1/2})) (alpha_f(a)+beta_f(b)) <= 2C' exp( exp(C_*(s/eps)^theta) - e^s ) -> 0,
because C_*(s/eps)^theta - s -> -inf. By the first form of Theorem B, f = 0. []

## 9. Cross-check: Steps 3 and 4 of Lemma 4 without the corona theorem

This gives Lemma 4 with some absolute constant C in place of 230 (then only C_1 changes). The idea: only an *almost analytic* gluing in the quarter-plane {x < 0, y > 0} is needed, and there om(z,R_+) <= 1/2. Steps 1, 2 and (4.1)-(4.4) are used; om_L(z) := om(z,e_L); 2 eta = 1/16; C denotes absolute constants; dbar = (d_x + i d_y)/2, d = (d_x - i d_y)/2.

**(9.1)** For g in H^2: iint_{C_+} y |g'|^2 dxdy = ||g||^2/4 (Plancherel). If u is the Poisson integral of a real function bounded by 1, then |grad u| <= 1/y and iint_{C_+} y |grad u|^2 |g|^2 dxdy <= (e/2) ||g||^2.
Proof. p_y(x-t) = (1/pi) Im 1/(t-z), so |grad u| <= int dt/(pi |t-z|^2) = 1/y. Let Psi = e^{u^2}|g|^2. As d dbar u = 0, Laplace(Psi) = 4 d dbar Psi = 4 e^{u^2} ( |g' + 2u g d u|^2 + 2 |d u|^2 |g|^2 ) >= 2 |grad u|^2 |g|^2. If g^ is in C_c^inf((0,inf)), Green's formula in {y > s} with the weight y-s gives iint_{y>s} (y-s) Laplace(Psi) dxdy = int_R Psi(x+is) dx <= e ||g||^2; let s -> 0. For general g approximate and use Fatou's lemma. []

**(9.2) The glued function.** Let chi in C^2(R), 0 <= chi <= 1, chi = 1 on (-inf,1/32], chi = 0 on [1/16,inf). By (4.1) and Chebyshev X(z) := int_I chi(om_L(z)) dmu(L) >= 1/2 in C_+. Put A = X^{-1} int_I chi(om_L) F_L dmu(L) in C_+ (not analytic).

**(9.3) On R_-.** For a.e. x < 0 and a.e. L, om_L(x+is) -> 1_{e_L}(x) and F_L(x+is) -> F_L(x) for s -> 0, and |F_L(x+is)| is bounded by the maximal function of F_L. So A(x+is) -> A(x) := the mean value of F_L(x) over {L: x not in e_L} (a set of measure >= 63/64), with a majorant in L^2(R_-). By (4.3) ||(A-v) 1_{R_-}|| <= 8 e^{-15N/16}.

**(9.4) On iR_+.** If chi(om_L(iy)) is not 0, then om(iy, R_- \ (e u e_L)) >= 1/2 - 1/4 - 1/16 = 3/16, and on R_- \ (e u e_L) the norm of F_L is <= 5 e^{-15N/16}. By (2.2) with c = 3/16, Hoelder and (2.3), the norm of chi(om_L(i .)) F_L(i .) in L^2(0,inf) is <= 2 (5 e^{-15N/16})^{3/16} (e^{N/16})^{13/16} <= 3 e^{-N/8}. So ||A(i .)||_{L^2(0,inf)} <= 6 e^{-N/8}.

**(9.5) Stokes.** Let H in H^2, ||H|| <= 1, H^ in C_c^inf((0,inf)), so |H(x+iy)| <= C_H (1+x^2)^{-1} e^{-cy}. In the domain Om_s = {x < 0, y > s}, s > 0, Stokes' formula gives
int_{-inf}^0 (AH)(x+is) dx + i int_s^inf (AH)(iy) dy = 2i J_s, J_s = iint_{Om_s} dbar A . H dxdy.

**(9.6) Claim: |J_s| <= C(1+N) e^{-5N/16} for all s > 0.** Differentiation of A gives
dbar A = X^{-2} iint_{I x I} chi'(om_L) chi(om_{L'}) dbar om_L (F_L - F_{L'}) dmu(L) dmu(L').
Fix L, L'. Let Z be the outer function with |Z| = 1 on R_-, |Z| = e^{-N} on R_+, and Theta = O_L O_{L'} Z, g = Theta (F_L - F_{L'}) in H^2. By (4.4) on R_- and by (4.2) on R_+, ||g|| <= 12 e^{-15N/16} + 2 e^{-N} e^{N/16} = 14 e^{-15N/16}. We have to estimate
J = iint_{Om_s} Phi dxdy, Phi = B dbar om_L . g H, B = X^{-2} chi'(om_L) chi(om_{L'}) Theta^{-1}.
*Size of B.* In Om_s we have om(z,R_+) <= 1/2, and om_L, om_{L'} <= 1/16 where chi'(om_L) chi(om_{L'}) or a derivative of it is not 0. So there |Theta^{-1}| = exp(N(om_L + om_{L'} + om(z,R_+))) <= e^{5N/8}. Write O_L = e^{-N w_L} with Re w_L = om_L, |w_L'| = |grad om_L|, and in the same way for O_{L'}, Z. So |B| <= C e^{5N/8} and |d B| <= C(1+N) e^{5N/8} ( |grad om_L| + |grad om_{L'}| + |grad om(z,R_+)| + int_I |grad om_{L''}| dmu(L'') ).
*Integration by parts.* Since d_y = 2i d - i d_x and Phi decays at infinity in {y >= s},
J = - iint_{Om_s} (y-s) d_y Phi dxdy = -2i iint_{Om_s} (y-s) d Phi dxdy + i int_s^inf (y-s) Phi(iy) dy.
*Second term.* y |dbar om_L| <= 1/2, so it is <= C e^{5N/8} int_0^inf |g(iy)| |H(iy)| dy <= C e^{5N/8} ||g|| ||H|| by (2.3).
*First term.* d dbar om_L = 0, so d Phi = d B . dbar om_L . gH + B dbar om_L (g'H + gH'). By Cauchy-Schwarz and (9.1), iint y |grad u| |grad om_L| |g| |H| <= (e/2) ||g|| ||H|| for each of the functions u in the bound of d B, and iint y |grad om_L| (|g'||H| + |g||H'|) <= (e/2)^{1/2} ||g|| ||H||. So the first term is <= C(1+N) e^{5N/8} ||g|| ||H||.
Together |J| <= C(1+N) e^{5N/8} e^{-15N/16} = C(1+N) e^{-5N/16}. Integrate over L, L'. []

**(9.7) End of the proof.** Let s -> 0 in (9.5). By (9.3) and dominated convergence the first integral tends to int_{-inf}^0 A H dx. So by (9.4), (2.3), (9.6)
|int_{-inf}^0 v H dx| <= ||(A-v) 1_{R_-}|| + ||A(i .)|| + 2 sup_s |J_s| <= 8 e^{-15N/16} + 6 e^{-N/8} + C(1+N) e^{-5N/16} <= C e^{-N/8}.
By (2.4), ||P Q v|| <= C eps^{1/8}. [] So Theorems B, C and Corollary D do not depend on the corona theorem; they need only Jensen's inequality, Cauchy's and Green's formulas and Hoelder's inequality.

## 10. Remarks

**Points that decide the validity.** (1) Step 1 of Lemma 4: for an arbitrary set e with |e| <= l/128 the mean over L in (l,2l) of om(z,e_L) is <= 1/64 *for all z in C_+*; number, scales and positions of the pieces of e do not matter. (2) Lemma 5: a corner (T,S) needs only the corners (T',S) and (T,S'), and there both functions of D are used (||P_S Q_{T'} f|| at the first, ||Q_T P_{S'} f|| at the second). So only about 2 (ab/c_1)^{1/2} + 2 (ab/c_1)^{1/2} steps are needed, not their product. (3) Gaps: a component of the bad set of E has length <= 2a, and Lemma 3 uses of Sigma only its measure; the price e^{8b'l} <= e^{16ab} is harmless because M >= exp(C_1(1+(ab)^{1/2})). (4) The gluing: corona theorem for infinitely many functions with a power bound; cross-check without it in Section 9.

**Where the double exponential comes from.** Every step multiplies log(1/eps) by 1/128, and there are about (ab)^{1/2} steps. The proof gives nothing better than M' = M exp(-C(1+(ab)^{1/2})).

**Differences from the statement.** (i) A_0 >= 2000a, B_0 >= 2000b are not needed; A_0, B_0 >= 0 is enough. (ii) Windows of length 2a, 2b are enough (instead of 200a, 200b). (iii) ||g|| <= 1. (iv) Admissible constants: C_1 = 1770, c_* = 1/(16 * 1770^2), C_* = 5 * 1770 (not optimized). The proof uses a, b > 0; if |E| = 0 or |Sigma| = 0, any positive a or b may be taken.

**What comes from the sheet and what does not.** From the outline in the sheet: the scheme corners / two earlier corners / cut at points of small density / translates over all periods L glued by the corona theorem / bad intervals crossed in one step / passage from one of the two functions to the other one, and C => B => D. Not in the outline: all estimates and constants, the duality form (2.4) of the cut, and the whole of Section 9 (gluing in the quarter-plane by Green's formula, no corona theorem).

**Numerical sanity checks (not part of the proof).** Lemma 6 on 3000 random unions of intervals (window, length of the bad components, small step or gap, number of steps); S < 2 and the kernel norm in (2.3); the contour identity in Lemma 1; Lemma 1 for outer functions with |A| = e^{-N} on R_- \ e, density of e equal to 1/2, N = 5,...,40 (observed exponent about 0.57, claimed 0.25); (9.1) for one example. No contradiction.

**Not checked.** Novelty and credit; the other results of the sheet (Theorems R and U, items (i)-(iv)); the constants in the sheet (17a, 17b).
