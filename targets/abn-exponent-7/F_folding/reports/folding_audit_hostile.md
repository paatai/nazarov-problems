Curated by Paata Ivanisvili

# Hostile audit: N131, folding_C.md (Theorem F, Corollaries F1, F2, examples, Theorem B)

31 December 2026, 00:33 - 00:45 PT. Frozen file n131_late_audit_version/folding_C.md, md5 060ccde0e48e4d2efdec9404406d0b0d (checked). KAPPA_F_B.md in the same folder was not audited.

## 0. Verdict

| Statement | Verdict | Reason in one line |
|---|---|---|
| Theorem F, (2.1), both inequalities | VALID | proof complete and correct in all five steps; one line on the continuity of H is missing (C1, cosmetic) |
| (2.2) zeros: density >= one per lattice point where w > 0 | VALID | maximal function and Jensen argument proved again in 2.1 |
| (2.3) and max H_J = \|J\|G(q)/pi | VALID | proved again; numerically confirmed |
| Corollaries F1, F2 | VALID | immediate |
| Examples (a), (b), (c); values of rho, a_* | VALID | three thresholds are rounded down instead of up (C2) |
| Section 1 (doubling map) | VALID | the Consequence needs "S mod L is an arc" (C3) |
| Theorem B (Section 3) | VALID | short proof, completely different from the published one; it also gives the n-th eigenvalues |

No fatal error, no gap. The criterion is true as stated: S in I+LZ, (2L/pi)G(\|I\|/L) <= \|S\| imply A(S,T) <= \|S\|\|T\|/2 for EVERY finite union T. For the folded problem (2.1) seems to be even an equality (tests with differences about 10^{-5}, 3.1; sketch of the reason in Section 5).

## 1. Theorem F: line by line

| Step | What I checked | Result |
|---|---|---|
| Notation | A(I,J) = \|I\|\|J\|/2 for intervals; "good" = A(S,T) <= \|S\|\|T\|/2 for every T; scaling H^q_{LT}(Lx) = L H^q_T(x) (the Cauchy process is 1-selfsimilar) | correct |
| Step 1, folding | F_theta(x) = sum_k F(x+kL)e(-k theta) = (1/L)sum_m F^((m+theta)/L)e((m+theta)x/L); int_P\|F\|^2 = int_0^1 int_{P n [0,L)}\|F_theta\|^2 for L-periodic P (Zak transform); for a.e. theta F_theta is a finite sum | correct |
| Step 1, remainder R | complement of I+LZ lies in (complement of S) u (R n S); R n S has finite measure; int_R\|F\|^2 <= \|R n S\|e^{2 pi t(c_R+o(1))} int off S, by the uniformity of c_R. The factors multiply: e^{2 pi t(A_*+o(1))}(1+\|R n S\|e^{2 pi t(c_R+o(1))}); so the SUM c_R+A_* | correct |
| Step 1, theta | the o(1) must be uniform in theta. This is automatic: Step 3 is an argument by contradiction with arbitrary sequences t_n -> inf, theta_n in [0,1) | correct |
| Step 2, duality | delta = 1-\|\|P_I Q_Lambda\|\|^2 on the circle. For an extremal p put g = 1_I p: sum over Lambda of \|g^\|^2 = (1-delta)^2\|\|p\|\|^2, off Lambda delta(1-delta)\|\|p\|\|^2; quotient (1-delta)/delta | correct |
| Step 2, type | I may be centred at 0 (translate S). Then \|e(-zx/L)\| <= e^{pi b\|Im z\|/L} = e^{pi q\|Im z\|}, and \|f(z)\| <= (b/(L delta))^{1/2}e^{pi q\|Im z\|} | correct |
| Step 2, log(1/delta) <= Ct | Turan-Nazarov on the circle: log(1/delta) <= 2#Lambda log(CL/(L-b)), #Lambda <= tL\|T\|+#T+1, uniformly in theta | correct |
| Step 2, max against l^2 | sum over Lambda \|f\|^2 <= #Lambda max\|f\|^2 and #Lambda <= Ct: only a factor t; off Lambda \|f(m)\| <= 1 for every m | correct |
| Step 3, compactness | w_n <= C+pi q\|Im z\| locally uniformly; w_n(z_n) >= pi A_*+3eps at points z_n of the bounded set T'; so no subsequence tends to -inf, w_n -> w in L^1_loc, and limsup w_n(z_n) <= w(z_*) for z_n -> z_* (upper envelope theorem). Upper semicontinuity of w is the right direction | correct |
| (2.2) | see 2.1 below; ν({x_0}) = 0 follows from the assumption that is to be refuted | correct |
| Step 4, V | Delta P[H] = -2 Lambda H dx, Delta\|Im z\| = 2dx: Delta V/2pi = (q-Lambda H)dx <= (1-1_{T'})dx as measures, no atoms at end points | correct |
| Step 4, U bounded above | w <= C+pi q\|Im z\| and H >= 0 give U <= C on all of the plane; no other growth condition is needed | correct |
| Step 4, subharmonic | see 2.2 below | correct |
| Step 4, w = V+c | then nu = Delta V/2pi; for large real x Lambda H(x) = -(1/pi)int H(s)(x-s)^{-2}ds -> 0, density -> q < 1, but w(x) >= c > 0: contradiction to (2.2). So c = 0 | correct |
| Step 5, discrete scheme | H_j^{(s)} = value with stopping times in s{0,...,j}; increasing in j and under s -> s/2; H = sup; H >= P_rH+int_0^r P_{r'}g dr' for dyadic r, so Lambda H >= g = 1_{T'}-(1-q) | correct |
| Step 5, (*) | P_s and int P_r1_{T'}dr: Riesz inequality, plus: for symmetric decreasing k the integral of k against h* is monotone in the primitive of h*. (h-kappa)^+: with B = A n {h > kappa}: int_A(h-kappa)^+ = int_B h-kappa\|B\| <= int_{B*}(h^#-kappa) <= int_{A*}(h^#-kappa)^+. The constant reward -(1-q)s is exactly such a kappa. \|A\| -> 0 gives sup H_j <= sup H_j* | correct |
| (2.3) | G_B(x,s) = (1/pi)log(...) and u_B = (beta^2-x^2)^{1/2} are the Green function and the mean exit time of B; so H_J = E(int_0^{tau_B}(1_J-(1-q))). The coefficient of (beta-x)^{1/2} vanishes iff (2/pi)arcsin(a/beta) = 1-q, that is beta = a/cos(pi q/2) | correct |
| (2.3), signs | with x = beta sin psi, a = beta sin alpha: V_x = -log\|sin(alpha+psi)/sin(alpha-psi)\| < 0 for 0 < psi < pi/2, so H_J decreases and is >= 0; density of Delta V/2pi: 0 on J, 1 on B minus J, < 1 off B. So Lambda H_J >= 1_J-(1-q), and H_J majorizes the value function | correct |
| max H_J | int_0^a arcosh(beta/s)ds = a arcosh(beta/a)+beta arcsin(a/beta); the arcsin term cancels; pi H_J(0) = \|J\|arcosh(1/cos(pi q/2)) = \|J\|G(q) | correct; numerically .2805499 against .2805499 (q = 1/2) |
| L -> inf | q u_T <= H^q_T <= q u_C, C = the continuation region, which shrinks to T as q -> 0; so L max H_T -> b m(T) | correct |

## 2. The two points that decide the theorem (own derivation)

**2.1. (2.2): one zero per lattice point.** Let x_0 be real, not in the closure of T', w(x_0) > 0, and nu(D(x_0,r)) < 2r(1-3eta) for arbitrarily small r. Fix such an r, n large, scale of f_n. There are 2r(1-eta/4)t_n lattice points within r(1-eta/4)t_n of the centre, and at most (2r(1-3eta)+o(1))t_n zeros in the disc of radius rt_n; a zero is within 1/2 of at most one lattice point; so >= 5 eta r t_n lattice points have no zero within 1/2. By the covering lemma at most 24rt_n/C_eta <= eta r t_n of them have more than C_eta s zeros within some s in [1/2,rho], C_eta = 24/eta, rho = eta r t_n/8. For the others Jensen gives log|f_n(m)| = mean over |z-m| = rho minus int_{1/2}^{rho}n(s)ds/s >= mean-C_eta rho = mean-3rt_n. *The means are large:* write w = int log|z-zeta|d nu+h near x_0. For a centre x, |x-x_0| <= r, the mean over radius eta r/8 is int log max(|x-zeta|,eta r/8)d nu+h(x) >= w(x_0)-n(Kr)log(8K/eta)-O(r int_{Kr} n(s)s^{-2}ds)-o(1), n(s) = nu(D(x_0,s)). Since w(x_0) > -inf, int_0 n(s)ds/s < inf and n(s) -> 0, so both errors tend to 0. Hence log|f_n(m)| >= t_nw(x_0)/2 > 0 at a lattice point off Lambda, where |f_n| <= 1: contradiction. Only w(x_0) > 0 AT the point is used; semicontinuity does no harm.

**2.2. Comparison.** At x_0 off the closure of T' with U(x_0) > 0 we have w(x_0) > V(x_0) >= 0. The mean of w over |z-x_0| = r is w(x_0)+int_0^r nu(D(x_0,s))ds/s >= w(x_0)+2r-o(r), that of V is <= V(x_0)+int_0^r 2s ds/s = V(x_0)+2r. So the mean of U+eps'|Im z| is >= U(x_0)+2eps'r/pi-o(r) > U(x_0) for small r. An upper semicontinuous function with this property at every point where it is positive has a subharmonic positive part; at the finitely many end points of T' use w(x_0) = limsup w (removable set). Bounded and subharmonic in the plane: constant. The two "ones" (zeros >= one per lattice point; sources of V <= 1 off T') match exactly, therefore no constant is lost; this explains the equality seen in 3.1.

## 3. Numerical tests (own programs; ball arithmetic for eigenvalues, exponents as slopes in t: evidence, no proof)

**3.1. The core: circle problem with an arc of density q, Lambda = integers in tT'.** Here delta is exactly the smallest eigenvalue of the matrix 1-[sin(pi q(m-m'))/(pi(m-m'))] on Lambda. I computed it in ball arithmetic (inverse iteration) and compared the slope of log(1/delta)/(2 pi) in t, corrected by (1/2)log t, with max H^q_{T'}, computed independently from the obstacle problem H >= 0, Lambda H >= 1_{T'}-(1-q) on a lattice (kernel 1/(pi h((i-j)^2-1/4)), step 1/400, 1/800, extrapolated).

| q, T' (measure 1) | slope t = 40-80 | slope t = 80-160 | max H | \|T'\|G(q)/pi |
|---|---|---|---|---|
| 1/2, one interval | .28051 | .28054 | .28055 | .28055 |
| 1/2, [0,.5] u [.7,1.2] | .19560 | .19563 | .19564 | .28055 |
| 1/2, [0,.5] u [.55,1.05] | .24879 | .24880 | .24881 | .28055 |
| 1/3, [0,.4] u [.5,.8] u [1,1.3] | .08639 | .08720 | .08720 | .17485 |
| 3/4, [0,.5] u [.7,1.2] | .42801 | .42804 | .42804 | .51404 |
| 3/4, [0,.4] u [.5,.8] u [1,1.3] | .42316 | .42335 | .42336 | .51404 |
| 9/10, [0,.5] u [.7,1.2] | .72309 | .72311 | .72312 | .80917 |
| 9/10, five intervals of length .2, gaps .1 | .70100 | .70105 | .70106 | .80917 |

So for the folded problem (2.1) is not only true but, as far as the numbers show, an EQUALITY (difference about 10^{-5}; reason: remark at the end of Section 5). For one interval T' it is Slepian's asymptotics of the discrete prolate problem, 1-lambda_0 = e^{-gamma n+O(log n)}, gamma = log((1+sin(pi q/2))/(1-sin(pi q/2))) = 2G(q).

**3.2. The theorem on the line** (Gauss-Legendre matrix on S, ball arithmetic; last slope in t):

| S, T | slope | L max H_T | \|T\|(L/pi)G(b/L) | \|S\|\|T\|/2 |
|---|---|---|---|---|
| S = [0,1] u [1.5,2.5], T = [0,1] | .486 (exact .535) | .629 | .629 | 1 |
| same S, T = S/2 | .292 | .480 | .629 | 1 |
| S = [0,.5]+{0,1,2}, T = [0,.4] u [.6,1] | .134 | .146 | .224 | .6 |
| same S, T = [0,.3] u [.4,.8] u [1.1,1.4] | .110 | .174 | .281 | .75 |
| S = [0,1] u [1.073,2.073], T = [0,1] | .591 (exact .612) | 1.0002 | 1.0002 | 1 |
| same S, T = [0,.5] u [.55,1.05] | .443 | .966 | 1.0002 | 1 |
| S = [0,.5]+.75{0,..,4}, T = [0,.3] u [.4,.7] | .127 | .154 | .189 | .75 |

No violation. For an interval T the exact exponent is |T|max u_S (given in brackets); at the values of t used here (|S||T|t <= 24) the slopes still oscillate with the phases of the copies of S.

**3.3. R not empty.** S = [0,1] u [1.5,2.5] u [3.3,3.6], R = [3.3,3.6]: T = [0,1]: slope .546, c_R+L max H_T = .161+.629; T = [0,.5] u [.75,1.25]: .280 against .111+.480.

**3.4. Constants.** rho = 1.0491, 1.1222, 1.2576, 1.3708, 1.5983, 1.8524; a_* = .261, .191, .145, .089, .043; thresholds in (b): g/a = .07305 (M = 2), .01226 (M = 3). All values of the text are confirmed up to rounding (C2).

**3.5. Theorem B.** T an interval, 4000 random S with 2-5 components, |S||T| <= 5: lambda_1(S) <= lambda_1(J), and lambda_n(S) <= lambda_{ceil(n/#S)}(J) for n <= 12, no violation beyond rounding (10^{-17}).

## 4. Section 1, corollaries, examples, Theorem B

| Statement | What I checked | Result |
|---|---|---|
| doubling, A_L(E,T) <= A_{L/2}(E mod L/2,T) | F = F_0+F_1 (m even, odd), \|F(x)\|^2+\|F(x+L/2)\|^2 = 2(\|F_0\|^2+\|F_1\|^2) | correct |
| lossless iff sin(pi alpha/2) >= tan(pi beta/4) | tanh G(alpha) = sin(pi alpha/2), tanh(G(beta)/2) = tan(pi beta/4); double density >= (pi^2/4)alpha^3 | correct |
| a_*(L) | from (L/pi)G(b/L) <= 1/2; expansion pi^2/(24L^2) = .411/L^2 | correct if S mod L is an ARC (C3) |
| Corollaries F1, F2 | (2L/pi)G(b/L) = b rho(b/L); 2A(S,T) <= \|S\|\|T\| | correct |
| (a), (b), (c) | S minus K lies in K+(k+g) or K-(k+g); b = a, L = a+g, rho <= M | correct |
| Theorem B | phi = (b-aR)/(1-R), R = prod(z-b_i)/(z-a_i); one pole in every gap; Boole's identity makes (g_j(x_i)phi'(x_i)^{-1/2}) orthogonal; Szego kernels: k(z,w) = sum g_j(z)g_j(w)k(phi(z),phi(w)); the kernel vectors span (H^2)^{m+1}, because all m+1 solutions of phi = zeta lie in the upper half-plane; PW_T is contained in U(PW_T^{m+1}), as e(tau(phi-x)) is inner; minimax | VALID |

## 5. Issues (all cosmetic, exact texts)

**C1 (one line is missing; first inequality of (2.1) only).** With T'+[-r,r] and mollification one needs max H_{T'+[-r,r]} -> max H_{T'}. Simpler: H is continuous. *New text for the last sentence of the paragraph on H:* "H is continuous: rounding a stopping time up to a multiple of s changes the reward by at most s, and in the discrete problem one stops at the first multiple of s outside B, B = support of (2.3) for hull T'; so 0 <= H-H_j <= s+s sum_{i>=j}(1-c_s)^i, c_s = min_{x in B}P_x(X_s not in B) > 0. Thus H is a uniform limit of the continuous functions H_j."
**C2 (rounding down).** *New numbers:* (a) .258k, .123k, .050k; (b) g >= .0123a for M = 3, g >= .0731a for M = 2. [g = .012a gives rho = 3.01 > 3.]
**C3.** Section 1, Consequence: add "if S mod L is an arc (Theorem F needs S in I+LZ with an INTERVAL I)".
**C4.** End of Section 3: not only the proof, the inequality lambda_max(S,T) <= lambda_max(J,T) is false for T with two components: S = [0,.67] u [1.175,1.765], T = [0,.345] u [.817,1.161] gives .604 against .421 for the interval J, |J| = |S| (two intervals of the measures |S|, |T| give .719).
**C5.** Step 2: say that I is centred at 0 (translate S).
**C6 (credit).** The value |T|(L/pi)G(q) for one interval T is Slepian's exponent (Bell System Tech. J. 57 (1978), 1371-1430, formula (58), W = q/2: gamma = 2G(q)). Zeros against a lattice as a constraint of density 1 in an equilibrium problem: E. A. Rakhmanov, Sbornik Math. 187 (1996), 1213-1228; P. D. Dragnev, E. B. Saff, J. Anal. Math. 72 (1997), 223-259.

**Remark (sharpness; sketch, not needed).** L max H_T is the exact exponent of S = I+LZ: with V from Step 4 for H = H^q_{T'} the measure Delta V/2pi has density 0 on T', 1 on {H > 0} minus T', and between q and 1 outside; put zeros at ALL lattice points of {H > 0} minus T' and discretize the rest. This gives f of type pi q t with |f(m)| <= e^{o(t)} off T' and log|f| = pi t H on T'. So the criterion can only be improved by using more about S than S in I+LZ (for example the number of copies).

## 6. The points named in the task

| Point | Answer |
|---|---|
| 1. periodization, R, theta | correct; the sum c_R+A_* comes from the product of two factors; R n S has finite measure; uniformity in theta is built into the argument by contradiction |
| 2. duality, type, Nazarov, max against l^2 | correct; type pi q after centring I; only a factor #Lambda <= Ct is lost |
| 3. compactness, (2.2) | correct; nothing escapes, because T' is bounded and w_n is large at a point of T'; end points are excluded in (2.2) and removable in Step 4; w usc is enough |
| 4. comparison | correct; U <= C on the whole plane; w = V+c is excluded far away, where the density of Delta V/2pi is q+o(1) < 1 |
| 5. rearrangement, support, (2.3) | correct; the running loss (1-q)s is the constant kappa in h -> (h-kappa)^+ |
| 6. S = interval | L -> inf gives b·m(T) = A(I,T), the exact value |
| 6. T = interval | the bound is \|T\|max u_{I+LZ}, because max u_{I+LZ} = (L/pi)arcosh(1/cos(pi b/(2L))) = (L/pi)G(b/L); exact for S = I+LZ and consistent with u_S <= u_{I+LZ} |
| 6. S = 2T, two intervals | slope .29, bound .48; two intervals with small gaps in S and T: .44 against .97 |
| 6. L close to b | the bound grows like \|T\|(b/pi)log(1/(L-b)), as max u_{I+LZ} does; no contradiction |

## 7. Two final paragraphs

**(1) What it gives for the question of the sheet.** Theorem F proves the finite case A(S,T) <= |S||T|/2 for all T and for a new class of S with any number of components, gaps and hulls: S must fold into an arc with enough overlap, |S| >= b rho(b/L) > b. It says nothing for S near an interval (rho > 1) and nothing if the folded set is not contained in an arc of density < 1 with this gain. So (FC) and the question kappa* = pi stay open; the theorem removes a class where the other tests are weak. By the remark on sharpness no better constant is possible for the class {S in I+LZ} without a bound on the number of copies.

**(2) Novelty and credit (short search).** Theorem B's inequality for lambda_max is due to L. D. Abreu and M. Speckbacher, arXiv:2607.19192 (July 2026); their proof goes through polynomials on the circle, factorization and a second variation. The proof here (Boole map, unitary equivalence, inner function, minimax) is different and gives all eigenvalues; I did not find it in the literature, but Boole maps, Lebesgue measure and the unitary operators built from them are classical, so a specialist in de Branges spaces should be asked before a claim of novelty. For Theorem F the ingredients are known (Zak transform; Slepian 1978; equilibrium problems with a lattice constraint, Rakhmanov, Dragnev-Saff); I found no source for the statement.
