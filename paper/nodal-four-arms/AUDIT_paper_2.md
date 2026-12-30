Curated by Paata Ivanisvili

# N096, N225: paper nodal-four-arms: paper audit 2 (hostile referee)

**Verdict: ACCEPT WITH FIXES.** 0 fatal, 1 major (credit only, change 1), 2 minor, 2 cosmetic. All proofs were read line by line and derived again; no gap found. Finished 2026-12-30 01:37 PT.
Read: paper/nodal-four-arms/main.tex, md5 5483fa18cd59c2b026953c3d69a704dc (1001 lines), main.pdf md5 93f6b5863ab765e1da01ede1671daa9e (25 pages); commit 288ab1c94.
Sheets: N096 problem.tex md5 70361b812136128e73573326cb7a7604, N225 problem.tex md5 7ecbc27a62647e925f30bb310b865a0b.
Started 2026-12-30 00:52 PT. Not read: the report of the other auditor.

## Necessary changes (old text, new text)

Fatal: none. Major: 1 (credit only). Minor: 2, 3. Cosmetic: 4, 5. No statement and no proof has to change. The replacements were not compiled (no TeX here).

**1 (major, credit; Section 1.4, "The theorem of Chen", line 112).** The credit is too narrow. I compared Chen's text (paper.tex, commit 0f580b33). His Section 2.2 contains Lemma 4.1 with the same bound, the same constant 5 and the same red/blue argument,
and Lemma 4.2; his Section 3 contains the rectangles, the selection of the switches, the graph with terminals and the estimate for (U2) with lambda = R^{-3/10}; his Section 4 contains the weights with R^{-6} and the exponent -1/3, A, B_p, V_p and the estimate of the divergence term by term.
Old text:
```latex
The method of our Sections~\ref{s:entropy}--\ref{s:divergence} is his: the relative entropy of the signs of the near-critical values, the directions $V_p$ of Section~\ref{s:directions}, and the conjugation that is used for their divergence. We do not quote anything from his text; all statements are proved here.
```
New text:
```latex
The method of our Sections~\ref{s:setup}--\ref{s:divergence} is his, and in the following points we follow his text closely: the rectangles about the saddles, the random selection of the switches and the graph with its terminals in Section~\ref{ss:switches}; the treatment of the points with a small $2$-jet in Lemma~\ref{lem:good}; the exploration inequality and the bound for the entropy in Lemmas~\ref{lem:explore} and~\ref{lem:entropy}, which are his inequalities (1) and (2); the weights $m^\tau$, the operators $A$ and $B_p$, the directions $V_p$ and the integration by parts with its jump terms in Section~\ref{s:directions}; the conjugation and the estimate of the terms of the derivative in Section~\ref{s:divergence}. He relates the exploration to the two-ghost inequality of Hutchcroft \cite{Hut20}. None of his results is used without proof.
```
In the same paragraph, old text: `and this gives the rate $R^{-a}$.` New text:
```latex
and this gives the rate $R^{-a}$. The splitting $f=\alpha u+\delta v$ with fixed $u$ and the estimates under the Palm law in Section~\ref{s:palmend} make the other errors powers of $R$, too.
```
**2 (minor, credit; abstract, line 56).** Old text: `B.~Chen had proved that the probability tends to $0$.` New text:
```latex
B.~Chen had proved that the probability tends to $0$; our proof of the estimate uses his method.
```
**3 (minor, credit; end of line 112).** Exact covariance formulas with signed pivotal saddles are known; one of the two papers is cited in the companion paper [VU]. Old text: `and the identity \eqref{eq:identity}, on which they rest, are new.` New text:
```latex
and the identity \eqref{eq:identity}, on which they rest, are new. Exact covariance formulas in which the saddles at the given level enter with a sign and are integrated against the covariance kernel are due to Beliaev, Muirhead and Rivera \cite{BMR20} for topological events and to Beliaev, McAuley and Muirhead \cite{BMM25} for the number of components; \eqref{eq:identity} is a formula of this kind for the covariance with a functional of the critical points of $u$.
```
Bibliography, to be added for 1 and 3:
```latex
\bibitem{BMM25}
D.~Beliaev, M.~McAuley, and S.~Muirhead, \emph{A covariance formula for the number of excursion set components of Gaussian fields and applications}, Ann. Inst. Henri Poincar\'e Probab. Stat. \textbf{61} (2025), no.~1, 713--745; arXiv:2303.07823.

\bibitem{BMR20}
D.~Beliaev, S.~Muirhead, and A.~Rivera, \emph{A covariance formula for topological events of smooth Gaussian fields}, Ann. Probab. \textbf{48} (2020), no.~6, 2845--2893; arXiv:1811.08169.

\bibitem{Hut20}
T.~Hutchcroft, \emph{Locality of the critical probability for transitive graphs of exponential growth}, Ann. Probab. \textbf{48} (2020), no.~3, 1352--1371; arXiv:1808.08940.
```
**4 (cosmetic; Lemma 9.3, line 806).** The lemma is applied to intervals that do not begin at a_1 (Step 2 of Lemma 9.4). Old text: `For $1\le\rho\le\frac{\pi n}2$ and $0<\delta\le1$ with $\delta\log n\le1$, $\EP_x[\cY_{[a_1,\rho]}(x)^2]\le C\delta\rho$.` New text:
```latex
For $1\le\rho\le\frac{\pi n}2$, every interval $I\subset[a_1,\rho]$ and $0<\delta\le1$ with $\delta\log n\le1$, $\EP_x[\cY_I(x)^2]\le C\delta\rho$.
```
**5 (cosmetic).** Add the first line `% Curated by Paata Ivanisvili` to main.tex; delete the unused macro `\re`.

## Table of statements

| Statement | Decision |
|---|---|
| Theorem 1.1 (four arms, rate R^{-a}, f_n up to kappa_0 n, and the plane) | VALID; rests on (Q4) = Theorem 8 of paper/nodal-domains-bounded, quoted exactly |
| Theorem 1.2 (Var N(f_n) >= c n^{1+kappa}, Var N(R;F) >= c R^{1+kappa}) | VALID |
| Theorem 1.3 (n^{2-eps} / max L pi_4(L)) | VALID |
| Lemmas 2.1-2.7 | VALID |
| Lemmas 3.1-3.4, 4.1, 4.2, Proposition 4.3 | VALID |
| Lemma 5.1, (F1)-(F4), (E1)-(E4), Proposition 6.1 | VALID |
| Lemma 7.1, Section 7.2 | VALID |
| Lemma 8.1, Proposition 8.2 (identity), Lemma 8.3 | VALID; the identity also agrees with a simulation |
| Lemmas 9.1-9.4 (9.3: wording, change 4) | VALID |
| Sections 10 and 11 | VALID |
| Section 1.4 (credits) | VALID WITH FIX (changes 1-3) |
| Sheets N096 (Theorems 5, 6), N225 (item (11)) | agree with the paper; no change needed |

## Notes, section by section
**Section 1 (statements, ideas).** Definition of A_r(x) (no two sectors joined) is equivalent to four arms reaching the boundary: if a sector does not reach it, the two neighbours of the other sign are joined around it. n = 1: no zero saddle, n = 2: two great circles, fine.
Theorem 1.1 + Theorem 1.3 give n^{1+a-eps}: correct. Bookkeeping of 1.5: N ~ gamma^2 R, k <= R^{1-c0}, (kN)^{1/2} = R^{1-3c0/4} against N = R^{1-c0/2}: correct. b_p for switches without four arms does not depend on sigma_p: checked in both cases.
Quotations: to be checked (below).
**2.1 (quoted facts).** (Q1)-(Q3), (Q5)-(Q7) are stated correctly; envelopes in (Q3) work because the expected number of zeros on compact sets is finite. (Q4): compared with the source below.
**Lemma 2.1.** VALID (n sin(d/n) >= 2d*/pi; elliptic estimates uniform for n >= 2; convergence as entire functions of z^2).
**Lemma 2.2.** VALID. Reduced 2-jets transform orthogonally under rotations and under the antipodal map; classes of points; growth on z = s+it: |q_i| between e^{-2t} and e^{2t}, exponents <p_i,(sin s,-cos s)> sinh t different.
**Lemma 2.3.** VALID. (a) l_6 = -(1/2) int t(1-t) d_1^3 f(th,0) dt, Jacobian h^{-5}, limit h = 0: 1, w1, w2, w1^2, w1w2, w1^3 independent. (b) degree <= 3 in the exponential argument. (c) int e = 0, int t e = 1/24, r_0 = (r_1 - h l)/3, determinant h^8/3; d_11 f(p) comes from the reduced jet and Delta f = -(1+1/n) f.
**Lemma 2.4.** VALID. Null cone parametrization; J(A,B) = J(B,C) = J(C,A) divisible by Q_q^{n-1}Q_x^{n-2}Q_{x'}^{n-2} (degree 6n-10 > 4n-2 iff n >= 5); Euler identities; end of the argument (coprime forms).
**Lemma 2.5.** VALID. (ii) |det| <= C h(h+eps)(1+||f||)^2 at both points; inner integral C min(eps,h^3); int h^{-2}(h+eps)^2 eps min(eps,h^3) dh <= C eps^2 + C eps^{3+2/3}.
**Lemma 2.6 (Palm law).** VALID. Density of A at most C A^3; Bulinskaya for (f(y),grad f(y)) given the conditions at x (Lemmas 2.2, 2.3); stability of the joined sectors under C^3-small perturbations with a zero saddle at x.
**Lemma 2.7, Steps 1-3.** VALID. Crofton factor n/4; Jensen; coupling: kernels differ by C rho^2/n, trace norm C rho^4 n^{-1/2}; P(Omega^c) <= C r^5 n^{-1/40} (three contributions recomputed); flow moves points by at most eta/2; r^{7/2} n^{-1/80} <= C for r <= n^{1/400}.
**Lemma 2.7, Step 4.** VALID. m >= max{1, R/(2r)-1} >= R/(4r); E K_R <= C R r^{-c_Q}; r >= R^{1/400}: c_0 = c_Q/400.
**3.1, 3.2, Lemma 3.1.** VALID. (3.2) orthogonal change of (u,v). (U2): R^{2.02} lambda^{-2} mesh points, lambda^9 each, R^{-0.08}. (U3): C M^2 gamma^2.
**Lemma 3.2 (near-critical points).** VALID. (i) |f'' - u''(p)| <= C(zeta0 A_p + M delta) <= A_p/10, room M^2 delta << lambda^2; (ii) |u(y)| <= 4M delta/alpha, |grad u(y)| <= lambda^2, (U2) gives |u''(y)| > lambda; (iii) implicit function theorem, U_p symmetric; (iv) derivative close to the invertible linear map on a convex set.
**Lemma 3.3 (one switch).** VALID. m(w1) = max over w2 is strictly convex with minimum delta s_p at y_p (y_p lies in the rectangle since M delta/A_p << r_p); case s_p = 0 included.
**Selection, graph.** Lipschitz constant C/M of theta_1; theta > 0 forces |v|_* <= M, so y_p exists. Clusters = components of {f>0} in the closed disc with a midpoint: correct.
**Lemma 3.4.** VALID. (i) rectangles lie in D_{R/2}; two neighbouring crossings belong to different components, so {f<=0} crosses between them. (ii) second moment: diagonal, close pairs, far pairs; lower bound with v = x P_p + v_perp.
**Lemma 4.1.** VALID. Exploration reveals exactly the edges of D(T); at most l fair steps under P; max over 2^k sets; colours: 4*(1/2)-1 = 1, 4*(3/4)-1 = 2; k = 0 trivial. **Lemma 4.2.** VALID. **(4.1), (4.2).** Correct (finite number of values of (Lambda, Gamma) for fixed u).
**5.1 (definitions, (5.1)).** Correct. h(0) = h_0, h' = -sgn * w; sum alpha_tau = beta(|s|/gamma) - beta(|s|/tau_0); m >= 1 forces r^2+e <= 1, |m'| <= C m^{5/2}/tau; m < 1 forces r^2+e > 1 (also if chi < 1), (m')^2 <= C chi^2/tau^2 <= C m/tau^2.
**Directions, (F1)-(F4).** Correct. V_p is a convex combination; Sherman-Morrison; (F2) with m_y = R^2 at s_y = 0; (F3) h_p = (1+m_p d_p)A^{-1}P_p, T^{-1}(T-I)T^{-1} <= T^{-1} and <= T-I; (F4) int m <= C tau, pairs C (M delta)^2 R^3 = C gamma^2 M^2 R, |S|^2 = |S| + pairs.
**5.3, definitions.** Theta_{p,J} is Lipschitz with compact support in W; |s| <= gamma on the support for all p' in Lambda.
**Lemma 5.1.** VALID. Dimensions: (z,v) with f = d_tau f = 0: D-1; third condition or second tangency: D-2; tangency at a critical point y_y on the circle: also D-2. Normal on T is P_z because d_tau f(z) = 0.
**5.4, (5.3), own zero, (E1).** Correct. gamma*D Theta = theta Pi h'(s_p/gamma) P_p + gamma h D(theta Pi); jump of b_p is -1 exactly on A*_R(y_p), independent of J; sum_J Pi_J = 1. (E1): C gamma^2 Q, mean C gamma^4 M^2 R.
**(E2).** Correct: (gamma/R + tau_0) per pair (p,y), mean C gamma^4 M R; tangencies C gamma delta R^3 delta = C gamma^3 R.
**(E3).** Correct. Fisher information of the product law, (1-pi) >= 1/2; convex combination V_p; (F3) with y = p', (F4) with t = gamma; mean C gamma^3 M R; the part with D theta_1 lives on {|v|_* >= M/2}.
**6.1, 6.2.** Correct. delta(P_p) = v(y_p) - tr U_p, |v(y_p)| <= 3 (room M^3 delta <= lambda_1^2); Prop. 6.1 gives (E4) <= C gamma^3 M R; |tr T^2| <= ||B^{-1/2}TB^{1/2}||^2; cut-off term <= R^{-10}; the five terms of D Z rechecked (U_y symmetric).
**6.3 (a), (c); 6.4 (b).** Correct. (c): L_yy^2 + d'/(m_y(1+m_y d')^2) = d'/(m_y(1+m_y d')); T <= A_{-y} <= (1+C)T; W_y in the cases m_y >= 1 (d_y >= 1/2, d_y < 1/2 with G_y >= 1/(2d_y)) and m_y < 1; (F4) with t = 3 tau <= 3. (b): C (delta/lambda_1)^2 tau^2 Q.
**6.4 (d), (e), Prop. 6.1, Prop. 4.3.** VALID. (d): m_y|c_y| <= d'^{-1/2} <= (1+G_y)^{1/2}; at most four points p,y,z,x; joint density C delta (M delta)^{k-1}; M delta R = M gamma <= C; result C gamma^4 M R^{0.6} tau^2. (e): XX^* = I-B. So (E1)-(E4) <= C gamma M^2 N/... <= e N/4 with C_3 large.
**(7.1).** Correct (delta_0(s_p) = delta delta_0(f(y_p)); g is not conditioned).
**Section 7, Lemma 7.1, Theorem 1.1.** VALID (given (Q4)). Step 1: branch of the nodal line along the sector returns to y, collar joins the negative sectors. Step 2: independence of g. Exceptional events: (U3) Case 1: covariance alpha Gamma+(1-alpha)Gamma', density
bounded by 1 times powers of (1+|j|); Case 2: reduction to pairs of u, C M^2 delta; (U2): r <= rho impossible, r >= 1: C M^2 R^{-0.08}, rho <= r <= 1: C M^{10} R^{-1.88}. End: (log R) R^{-c_0/8}, a = c_0/10; kappa_3 >= c_0/8.
**Plane case of Theorem 1.1.** Correct: limit n -> infinity for fixed R (Lemma 2.6), constants uniform.
**Lemma 8.1.** VALID. Matching {12},{34} outside: 2 curves -> 1 (change -1), {23},{41}: 1 -> 2 (+1); both parities of n at -x; example n = 2 (two great circles): eps_x = 0.
**Proposition 8.2 (identity).** VALID. grad f_y(q) = delta grad v_perp(q) (q critical for u, grad P_q(q) = 0); counts 5 > 3, 3 > 2, 6 > 5; Lemma 2.4 gives independence modulo P_q; jump 2 eps_x sgn P(x,q) = sum over +-x; int N H_m phi = sum J_j H_{m-1} phi; Kac-Rice in (y,x); E_u p_u(x) E_v[.|.] = p_0 E[.|.].
**8.3, beginning.** H_4 has no zero on [-1/2,1/2] (first zero 0.742); regular critical points isolated: correct.
**Lemma 8.3.** VALID (diagonal C delta n^2; d^* < 1: C delta^2 n^2; int (1+D)^{-m/2} D dD finite for m >= 5).
**Lemma 9.1.** VALID. |u-f| <= 2 delta^{7/8} on G; dichotomy d(q,x) >= a_1 or <= C delta^{7/8}; u(q) = -delta g(x)+O(delta^{13/8}); limit eps_x eps_x^{<=Y0} = indicator; w_{-q}P(x,-q) = w_q P(x,q); lower bound (1/2-1/4) EP_x[1]; local version of the uniformity argument works because w_q = 0 if hat eps_q = 0.
**Lemma 9.2 (angular modes).** VALID. (a) E' = W' g^2, log-variation of E at most 2/3, int g^2 = 2n^2/(2n+1) <= n, |I| >= 2n, n max E <= 5n + 4 max E. (b) cosh 1 < 1.6, 1.6 sin(1/6) = 0.2654, |phi| <= 3.27 r/n; sum e^{-2|k|} = 0.31 e^{-2K}.
**Lemma 9.3 (far points).** VALID. Expansion of H_k(a+b) by generating functions; covariance alpha Gamma + (1-alpha) block diagonal; diagonal C delta rho, others C delta^2 (rho log(2+rho)+1) (k >= 4).
**Lemma 9.4.** VALID. Mesh: L^2K^2 e1^{-2} * e1^3 rho1^{-5} = (LK)^C e1^{1/2}; near x: A(x) >= e1^{1/10} and C^3 norm K isolate x in B(x,rho1); f_{>K} vanishes at x to order > 2; covariance of a with f(x) is delta P(x,q); int D^{(2-m)/2} dD.
Small point (cosmetic): Step 2 uses Lemma 9.3 for Y_{[D_1, pi n/2]}, but the lemma is stated for [a_1, rho]; the proof is the same.
**Theorem 1.2 for f_n.** VALID. Near: C delta Y^{9/2} = n^{-1/10+kappa}; Lemma 9.4 with L = Y, D_1 = Y^3: delta Y^{1/2}; far: (n^{-a/5} n^kappa)^{1/2}; main term 2 c_1^{(n)}; Var >= c delta n^2.
**Section 10, beginning.** Correct: J_2(r) cos 2 omega has four arms to distance 5 (first zero of J_2 is 5.13), it is in the Cameron-Martin space; Pi >= c, n^{-1-eps} <= delta <= C n^{-eps}; telescoping over L_i.
**Theorem 1.3 (Section 10).** VALID. eps^{<=Y}: delta Y^{9/2} <= n^{-0.55 eps}, delta Y^{(11-2m)/2}; scale L: n^{(eta-eps)/2} = n^{-3 eps/8}, exponent 3/2 - eta(m-4)/2 <= 0 by m >= 4+3/eta; last scale (Pi/n * delta n)^{1/2} = n^{-eps/2}; O(log n) scales.
**Section 11 (plane).** VALID. Jump eps_x^R in all configurations of strands; N(R;F) <= number of critical points (innermost domains); second moment; tangency jump <= 1; |det G_1'|; parameter counts; q(x) counts once; boundary terms R^{1.2+kappa/2} << R^2.
**Section 11, end; Section 12.** Correct (lower bound c delta R^2; open problems consistent with the theorems).
**Companion papers.** (Q4) = Theorem 8 of paper/nodal-domains-bounded (version 1.1), quoted exactly (E M_R^2 <= C R^{2-2c}, spectral measure in an annulus); "non-overlapping" is equivalent there on a 1-manifold. [VL, Theorem 1], [VU, Theorems 1.1, 1.2], [FPP] agree with the use.
**Chen's manuscript (public repository, commit 0f580b33, paper.tex read).** Result described correctly (Palm probability of an infinite four-arm saddle is 0; no rate). Comparison with the paper: his 2.2 (1) = Lemma 4.1 (same bound, same constant 5, same red/blue
argument); (2) = Lemma 4.2; his Section 3: rectangles, concave fibres, selection probability, graph with terminals = 3.4, 3.5; cut-off with lambda = R^{-3/10} and the mesh bound R^{2.02}lambda^7 = (U2); weights (s^2+R^{-6})^{-1/3}, partition alpha_tau, A, B_p,
V_p, conjugation, the four terms of the divergence and the height term (14) = 5.1, 6.2-6.4; h, jumps, Bernoulli score, own zero = 5.4. He uses o(R) terminals (zero velocity of nodal lines) and fixed c. New in the paper: splitting f = alpha u + delta v with u fixed,
switches with |s_p| <= gamma, (Q4) for the terminals, powers of R, uniformity in n, Section 7.2. The credit in Section 1.4 ("Sections 4-6") is too narrow. He also refers to Hutchcroft's two-ghost inequality for the exploration.
**External sources (texts opened).** BMM20 (arXiv:1905.09759): abstract agrees. BMM22 (arXiv:1908.10708): Theorem 2.15 (plane wave, level != 0, non-zero Dini derivative: variance >= c R^3) and Assumption 2.6 (mean number of four-arm saddles) agree with Section 1.4.
NS20 (arXiv:2006.07730): prediction n^{2-eps} < Var < n^{2+eps} (p. 1), splitting sqrt(1-a'^2) f + a' g and critical points with small values (pp. 3-4): agree.
**Sheets.** N096, Theorems 5 and 6, ideas of proof and credits: agree with the paper (for n < 1/kappa_0 the range of r is empty, so "for all n" is right; the credit to Chen there covers the whole proof of (i)). N225, item (11), lines 42, 138, 813-824, 963: agree. N091 uses Theorem 1.1 correctly.
**Bibliography.** AKN87, BMM20, BMM22, BS02, MRV23, NS09, NS20, PS70, SW01 agree with Crossref. Missing credits: (a) Hutchcroft's two-ghost inequality (exploration of clusters and martingale bound; Ann. Probab. 48 (2020), arXiv:1808.08940), to which Chen refers;
(b) exact covariance formulas with signed pivotal saddles: Beliaev-Muirhead-Rivera, Ann. Probab. 48 (2020), no. 6, 2845-2893 (arXiv:1811.08169), and Beliaev-McAuley-Muirhead, AIHP 61 (2025), no. 1, 713-745 (arXiv:2303.07823; cited in [VU], not here). (8.3) is a formula of this kind.
**Test of (8.3) (identity.py).** n = 5, weights = types of the critical points, H_1 and H_0 in place of H_5 and H_4 (the identity holds for every odd m), delta = 0.5, 12000 samples: left side 1.476 +- 0.167, right side 1.228 +- 0.130 (difference 1.2 standard errors; a wrong factor 2 would give more than 3). Evidence only.
**Not checked.** The LaTeX source was not compiled. The classical theorems in (Q1)-(Q3), (Q5)-(Q7) were used as quoted; the books were not opened.
