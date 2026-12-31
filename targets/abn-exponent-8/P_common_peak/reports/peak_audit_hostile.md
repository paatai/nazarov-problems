Curated by Paata Ivanisvili

# Hostile audit: N131, H_common_peak.md (determinant of the components, common peak)

31 December 2026, 04:01 - 04:25 PT. Frozen text n131_peak_audit_version/H_common_peak.md, md5 6863a81589d946c1cbae64ca097dc021 (checked). (1.1) (one-interval theorem) is taken as known.

## 0. Verdict

| Statement | Verdict | Reason in one line |
|---|---|---|
| Section 1, (1.2)-(1.4) | VALID | products of bounded L^2 functions; phase lemma with correct signs |
| Theorem 1, (2.1) and the statement for fixed shapes | VALID | constants exact; every finite union S, every n |
| Theorem 2, (3.3) | VALID | column j* and N^{N+2} correct; no cancellation for eta <= 1/\|hull T\|; touching pieces allowed |
| Remarks (1), (3) | VALID | (1) is empty for touching pieces (C3); (3) up to a reflection |
| (4.1) bathtub | VALID | for every top function; T, S are then finite unions automatically |
| Theorem 3 (a) | VALID | "T optimal for S" is an assumption in the text; such T always exist (Lemma E, F2) |
| Theorem 3 (b) | VALID WITH FIXES | the exchanged formula is not written; exact text F3 |
| Theorem 3 (c) | VALID WITH FIXES | "gaps" and the constants are not defined; exact text F3 |
| (4.3) | GAP as stated, VALID after F1 | a sequence t -> inf bounds the liminf, A(S,T) is a limsup |
| Section 5 (wording) | VALID WITH FIXES | one wrong number (F4); (5.3), (5.4) must be marked as heuristic |

Theorem 1 proves the finite case, with an explicit inequality, for every pair in which one set consists of two EQUAL intervals.

## 1. Sections 1 to 3, step by step

| Step | What I checked | Result |
|---|---|---|
| (1.1)-(1.3) | (1.1): E of finite measure, I an interval, no other condition; eps_n decreasing, so \|E\|\|I\| may be replaced by a larger number. (1.3): F_j has a bounded spectrum, so F_j is in L^2 and bounded; products of N such functions are in L^2, their transform is a convolution, supported in the closure of T_1+...+T_N, an interval of length sum \|T_j\| | correct, also if the T_j touch or overlap |
| (1.4) | G_1 = G e(-alpha z) has frequencies in [0,beta-alpha], bounded in Im z > 0, \|G_1(x+iy)\| <= max over R (Poisson integral); derivative in y of log\|G_1\| is -Im(G_1'/G_1); G_1'/G_1 = G'/G-2 pi i alpha | correct |
| Th. 1, real top function | conjugation commutes with Q_T, 1_S for T = -T and every S; the eigenspace is invariant, also if it has dimension > 1 | correct |
| Th. 1 (i), (ii) | frequencies (alpha,beta)+(-beta,-alpha), length 2(beta-alpha) = \|T\|; W = F(x+h/2)conj F_1(x-h/2)-conj F_1(x+h/2)F(x-h/2); (a+b)^2 <= 2a^2+2b^2; \|E\| <= \|S\|+Mh (also for components shorter than h); factor 2·2 = 4 | correct |
| Th. 1 (iii) | k(s): both factors have frequencies omega/2, sum in [alpha,beta]; k(-s) = conj k(s), so q is odd, q''(0) = 0; q'(0) = Im(F_1' conj F_1)(x_1); Bernstein for k; (2 pi beta h)^3/6 <= pi alpha h iff h <= (3alpha/beta)^{1/2}/(2 pi beta) | correct, constant exact |
| Th. 1 (iv) | \|\|W\|\|^2 >= \|W(x_1)\|^2/\|T\|; \|F\| <= 2m | correct: (2.1) |
| Th. 1, fixed shapes | h_t = h_1/t, n' <= t\|S\|\|T\|+1, alpha_t h_t constant; lambda_0(S,tT) >= lambda_0(I,tT_1) >= lambda_0(I,T_1) for t >= 1; t^{-1}t^{1/2} | correct |
| Th. 2 (i) | every term of the determinant contains each F_j once: spectrum in T_1+...+T_N | correct |
| Th. 2 (ii) | F = sum F_j, so column j* may be replaced by (F(x+h_i))_i for ANY j*; choice of the largest m_j is only needed in (iv). Hadamard with column norms: product over j != j* of N m_j^2, times sum_i\|F(x+h_i)\|^2; integration over R minus E gives another factor N | correct: N^N |
| Th. 2, \|E\| | union over i of (S-h_i) lies in S+[-(N-1)eta/2,(N-1)eta/2] | correct |
| Th. 2 (iii) | i-(N+1)/2 = (i-1)-(N-1)/2; each index occurs in N-1 pairs; with z_j^{1/2} := e(eta omega_j/2) each factor is 2i sin(pi eta(omega_k-omega_j)), 0 <= eta(omega_k-omega_j) <= eta\|hull T\| <= 1, so all sines are >= 0; the phases i^{N(N-1)/2} and prod sigma_j are constant | correct: no cancellation, \|W(0)\| = Delta prod m_j |
| Th. 2 (iv) | 1-eps <= \|S\|(sum m_j)^2 <= \|S\|N^2m_{j*}^2 | correct: (3.3) |
| Remark (1) | sin(pi x) >= 2x on [0,1/2]; n' <= \|S\|\|T\|+1; 1/(4 eta min d) <= MN\|hull T\|/min d | correct; min d = smallest gap; useless if pieces touch |
| Remark (3) | G = 1_S F_0/\|\|.\|\|: its transform has "frequencies" in -S; lambda_0(T,-S) = lambda_0(T,S) by conjugation | correct |

## 2. Section 4

| Step | What I checked | Result |
|---|---|---|
| (4.1), S optimal for T | int_{S'}\|F\|^2 <= lambda_0(S',T) <= lambda_0(S,T) = int_S\|F\|^2, so S maximises int_{S'}\|F\|^2 among \|S'\| = \|S\|; F is entire, \|F\|^2 real analytic and not constant, F -> 0 at infinity: level sets are finite, {\|F\|^2 > lambda} is a bounded open set with finitely many components; lambda > 0 because {F != 0} has infinite measure | correct; valid for EVERY top function, also if lambda_0 is a multiple eigenvalue |
| (4.1), T optimal for S | int_{T'}\|Phi\|^2 <= lambda_0(S,T')\|\|1_SF\|\|^2 <= lambda_0^2 = int_T\|Phi\|^2; Phi = lambda_0F^ on T from Q_T(1_SF) = lambda_0F; S bounded, so Phi is entire and Phi -> 0 at infinity | correct; so hull T is finite and T has finitely many components AUTOMATICALLY |
| zeros on closed components | \|Phi\|^2 >= mu > 0 on the closure of T by continuity. F^ itself jumps to 0 at the ends of T; F^ := Phi/lambda_0 is the continuous version on each closed component | correct |
| existence of T optimal for S | the text assumes it ("let T be optimal"). It is a theorem for bounded S: Lemma E below | assumption is harmless; add Lemma E (F2) |
| Th. 3 (a) | S = -S: JF(x) = conj F(-x), (JF)^ = conj F^; J commutes with Q_T and 1_S, so the top eigenspace has a vector with F^ real (F+JF or i(F-JF)), also for multiplicity > 1; no zero on the closed components, so constant sign there: (3.1) with sigma_j = +-1 and p = \|F^\| > 0 | correct; if S = c-S, the point in (3.1) is c/2, not c (C1) |
| Th. 3 (a), conclusion | eps(S,T') >= eps(S,T) for \|T'\| = \|T\| is the definition of optimal; (3.3) for the top function | correct |
| Th. 3 (b) | (a) for the pair (T,S), eps(S,T) = eps(T,S): here M (components of S) replaces N, N replaces M, \|T\| and \|S\| are exchanged: n' = (\|T\|+N(M-1)eta)\|S\|, 0 < eta <= 1/\|hull S\| | correct; write the formula (F3) |
| Th. 3 (c) | K = N: only (a) is used; K = M: only (b). With remark (1): log(1/eps) <= pi n+C+(K+2)log K+log n-log(1-eps)+K(K-1)log(MN H/d), H and d = length of the hull and SMALLEST gap of the set with K components | correct, but "gaps" is not defined and n >= 1 is needed: F3 |
| "Without optimality of T" | F^_0 real, Phi analytic: finitely many sign changes; cut there; p = \|F^_0\| >= 0, m_j > 0 | correct; Delta > 0, but remark (1) gives no lower bound for touching pieces |
| (4.3) | (3.3) with fixed N, d_{jk} ~ t: log(1/eps(S,tT)) <= pi t\|S\|\|T\|+O(log t) for the t of the SEQUENCE | GAP as stated: A(S,T) is a limsup over all t. F1 |

## 3. Issues with exact texts

**F1 (GAP as stated; (4.3)).** A(S,T) = limsup_{t->inf} (2 pi t)^{-1}log(1/eps(S,tT)) (this definition is missing in Section 0). A sequence t -> inf without sign changes bounds the limsup only along this sequence, that is the liminf. *Replace "for a sequence t -> inf" by:* "for all large t [or for one sequence t_k -> inf with (2 pi t_k)^{-1}log(1/eps(S,t_kT)) -> A(S,T)]". With this change (4.3) is VALID: N is fixed, eta = c/t, eta d_{jk} is constant, log(1/eps(S,tT)) <= pi t|S||T|+O(log t).

**F2 (to be added; existence).** Theorem 3 speaks of "T optimal for S". That such T exist is a theorem, not an assumption: **Lemma E.** *Let S be bounded, |S| > 0, tau > 0, La(tau) = sup{lambda_0(S,T') : |T'| = tau}. There is T, |T| = tau, with lambda_0(S,T) = La(tau); every such T is, up to a null set, a union of finitely many bounded intervals.*
*Proof.* lambda_0(S,T') = max{int_{T'}|g^|^2 : g in L^2(S), ||g|| = 1}. Take g_n, T_n with int_{T_n}|g_n^|^2 -> La(tau). As S is bounded, the g_n^ are uniformly bounded and uniformly Lipschitz; sup|g_n^|^2 >= La(tau)/(2tau). After modulations (translations of T_n) |g_n^(0)| >= c > 0, g_n -> g weakly, g_n^ -> g^ locally uniformly, g != 0. Put a = ||g||^2, r_n = g_n-g; ||r_n||^2 -> 1-a, r_n^ -> 0 locally uniformly. So there are rho_n -> inf with int_{|w|<rho_n}|r_n^|^2 -> 0, and int_{|w|>rho_n}|g^|^2 -> 0. Hence int_{T_n}|g_n^|^2 <= int_{T_n}|g^|^2+int_{T_n}|r_n^|^2+o(1) <= int_{T_n}|g^|^2+(1-a)La(tau)+o(1), so liminf int_{T_n}|g^|^2 >= a La(tau). The set T = {|g^|^2 > mu} with |T| = tau has int_T|g^|^2 >= int_{T_n}|g^|^2 for all n; so int_T|g^|^2 >= La(tau)||g||^2. The last claim is (4.1). QED
The same for S optimal for a bounded T. What is NOT known is the existence of an optimal PAIR for given |S||T| ((5.2)(i)): there both sets vary and the equicontinuity is lost.

**F3 (to be fixed; Theorem 3 (b), (c)).** *(b), formula:* "eps >= (1-eps)Delta_S(eta)^2/(M^{M+2}|S||T|)·eps_{n''}, n'' = (|T|+N(M-1)eta)|S|, 0 < eta <= 1/|hull S|, Delta_S formed with |F_0| on the components of S." *(c):* "Let K >= 2 be the number of components, H the length of the hull and d the smallest gap of the set with fewer components, K' the number of components of the other set, n = |S||T|. If eps <= 1/2, then log(1/eps) <= pi n+K(K-1)log(KK'H/(4d))+(K+2)log K+log^+ n+C, C absolute." For K = N only (a) is needed (S symmetric, T optimal), for K = M only (b).

**F4 (wrong number; (5.1), "What is false").** The best symmetric S for this T does not have eps = .23086. Two equal intervals with the gap .369, S = (0,.5) u (.869,1.369), give eps = .22345 (ball arithmetic: .223446; 709 symmetric starts; .23085 is the second best local maximum, three components). The asymmetric S of the text has .20526 (ball arithmetic; text .20539, probably rounding of T). So the conclusion survives. *New text:* "best symmetric one found eps = .2234 (two equal intervals, gap .369)", *and* "What is false (numerically)".

**C1 (cosmetic).** S = c-S has the centre c/2: in Theorem 3 (a) the point in (3.1) is c/2. **C2.** (3.3), step (ii): write "for the index j* with the largest m_j the column j* is replaced by the sum of all columns"; the words "let m_1 be replaced" are confusing. **C3.** Remark (1): "min d" is the smallest gap between neighbours; the remark is empty if pieces touch.

## 4. Wording of Section 5 and 6

| Place | Finding |
|---|---|
| (5.1) | conjecture and evidence are marked as such; F4 |
| (5.2) | the implication (i)+(ii)+(iii) => (FC) is correct, if (iii) is required for the minimizing pairs, gaps included. The numbers 9.36, ... use remark (4), whose proof is "not written out": say "if remark (4) holds" |
| (5.3) | claims more than proved: "(b), (c) apply from the other side when T is symmetric" needs also "and S is optimal for T"; mark the paragraph as heuristic |
| (5.4) | "In general V = ...", "the defect of (FC) is exactly the lack of a common peak": no proof is given; mark as heuristic |
| Section 6 | chk.py tests (3.3) with N!^2 instead of N^N. As N!^2 >= N^N this is a WEAKER inequality for N >= 3. My test 5(b), (c) uses (3.3) itself. The programs need T_crit3.py, fe.py, crit_grid.json, which are not in the frozen folder |

## 5. Numerical tests (own programs, Gauss-Legendre nodes on T, double precision, eps >= 10^{-11}; evidence only)

(a) (2.1): 1500 random S with 1-5 components, n <= 6.3: no violation, largest quotient bound/eps = .069.
(b) (3.3) for symmetric random S and random T, T cut at the sign changes of F^_0 (1 to 6 pieces, touching pieces included), three values of eta: 1435 cases, no violation; largest quotient .97 (N = 1, small n).
(c) Theorem 2 for arbitrary functions with (3.1) (random p >= 0, random phases sigma_j, random c, not top functions): 1500 cases, no violation; largest quotient .96, .085, .009, .001 for N = 1, 2, 3, 4. [A first run with 24 nodes per component gave eps < 0 in 46 cases; this was an error of my discretisation and disappeared with 100 nodes.]
(d) Theorem 3 (a): 24 random symmetric S, T optimised by alternating maximisation (1 to 7 components): F^_0 real up to 10^{-16}, no sign change inside a component.
(e) Example in (5.1): see F4.

## 6. The points named in the task

| Point | Answer |
|---|---|
| (i) column, Hadamard | the column with the LARGEST m_j is replaced by the sum of all columns; N^{N-1} from the other columns, N from the sum over i; correct |
| (ii) spectrum of W | the F_j are bounded and in L^2, so products are in L^2; touching pieces change nothing |
| (iii) Vandermonde | all factors 2 sin(pi eta(omega_k-omega_j)) >= 0 for eta <= 1/\|hull T\|; common phase i^{N(N-1)/2} |
| (iv) phase lemma, cubic estimate | correct; q'' vanishes at 0, h <= (3alpha/beta)^{1/2}/(2 pi beta) is exactly what is needed |
| (v) Theorem 3 (a) | continuous version Phi/lambda_0 without zeros on closed components; multiplicity > 1 is no problem; finitely many components, hull finite because S is bounded; existence of an optimal T is a theorem (Lemma E), existence of an optimal PAIR is open |
| (vi) (b), (c) | exchange correct; exact formulas in F3 |

## 7. Two final paragraphs

**(1) What it gives for the question of the sheet.** New and complete is Theorem 1: A(S,T) <= |S||T|/2 for T = two equal intervals (any gap) and every finite union S, with a loss t^{-1} only. Theorem 3 gives the exponent for symmetric S and the best T, with a loss of order N^2log(...), N = number of components of the best T, which is not known to be o(n). So (FC) stays open; what is missing is listed correctly in (5.2).

**(2) Novelty and credit (one short search).** The input (1.1) is due to L. D. Abreu and M. Speckbacher, arXiv:2607.19192. I found no source for the determinant det(F_j(x+h_i)) as a reduction from several intervals to one; determinants of translates are used for multiband sampling, a different purpose.
