Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES** (no fatal issue, no major issue; 6 minor, 2 cosmetic). Paper auditor 2 of `reflectionless-near-planes-2` (N041, N045), version 1.0. main.tex: md5 `61d810e54cd24e778b27b1b9a13aa77c`. Work: 30 December 2026, 11:23 PT to 11:47 PT.
Every line of Sections 2 to 8 was derived again by hand, twice; (5.5), (5.8), Prop. 5.2, W = h(N-alpha) and the exponents of beta_1, beta_2, beta_3 also with computer algebra; (4.4) and (4.5) also numerically. **The proof is complete and correct**; the only step whose reason is not sufficient is the case beta = 1 in Lemma 5.1 (issue 1), and it can be removed by a shorter argument.
Not opened: `n045K2_AUDIT_paper_1.md`; `blind_reconstruction_K.md`, `constructor_K_v2.md`, `audit_hostile_K.md` (so this check is independent of them); Alm79, CS07, CSS08, ROS14, Wei99 (registry data only).

## 1. Table of statements
| Statement | Verdict | Remark |
|---|---|---|
| Theorem 1.1 | VALID WITH FIX | through Theorem 1.3 (issue 1), and issue 2 (invariant metric), one sentence |
| Corollary 1.2 | VALID | given Theorem 1.1 |
| Theorem 1.3 (Liouville) | VALID WITH FIX | through Lemma 5.1, issue 1 |
| Theorem 1.4 (L^3_loc and quantitative form) | VALID WITH FIX | through Lemma 5.1, issue 1; weight and constant are right; the exponent 3s+4 can be 3(s+1) (O2) |
| Corollary 1.5 (random measures) | VALID | given Corollary 1.2; the hypothesis on the integral is superfluous (O1, complete proof) |
| Lemmas 2.1 to 2.4 (from [I]) | VALID | quoted correctly |
| Lemmas 3.1, 3.2, 3.3; reduction in Section 3.2 | VALID | constants independent of z and i |
| Lemmas 4.1, 4.2; (4.1) to (4.9) | VALID | issue 6 cosmetic |
| (5.1) to (5.6) | VALID | |
| Lemma 5.1 | VALID WITH FIX | issue 1 |
| Proposition 5.2, (5.8), Lemma 5.3 | VALID | |
| (n1) to (n3), Lemma 6.1 | VALID | |
| Lemma 7.1 | VALID | |
| Lemma 8.1, (t1) to (t4), end of the proof | VALID | all powers recomputed |
| Remarks 9.1, 9.2 | VALID | N(0+) = alpha-1 for the layers is right |

## 2. Issues (no fatal or major issue)
**1. (minor) Lemma 5.1, end of the proof, line 448, case beta = 1.** "If beta = 1, it is 0, because grad V_* = 0 holds lambda_*-almost everywhere in the weak sense" is not proved: a weak equation on the measure has to be linked with a classical derivative. The value of the constant is not needed. Replace the text from "Let $e\in\supp\lambda_*$." to "with $n=\dim L=k-\alpha+\beta$." by
```latex
Let $e\in\supp\lambda_*$. The difference of \eqref{eq:homall} for $x'=0$ and $x'=e$ is $e\cdot\nabla U_*=\beta U_*(e)$. So for $\tau\in\R$ the function $U_*(X+\tau e)-U_*(X)$ is constant, and by \eqref{eq:ext} $\lambda_*$ is invariant under the translation by $\tau e$. Hence $\lambda_*$ is invariant under the translations in $L=\spn(\supp\lambda_*)$, and it lives on $L$. So $\lambda_*=c\,\cH^n|_L$ with $n=\dim L=k-\alpha+\beta$.
```
The next sentence ("This is an integer with ...") stays; for beta = 1 it gives n = s, which is not an integer.

**2. (minor) Section 2, line 135, and Section 3.2, line 235: the metric.** "By rotation Theorem 1.3 holds for every linear k-plane in place of R^k" with the same number omega_1 needs a metric that is invariant under rotations; in [I] it is "a fixed metric". After "The states form a compact metric space with the metric $\sfd$." insert
```latex
We choose $\sfd$ invariant under the rotations of $\R^d$. This is possible, because the group of rotations is compact, and it changes only the constants in \cite{I}, because all metrics for this topology are uniformly equivalent.
```

**3. (minor, credits) Section 1.3, line 123.** Earlier theorems of the same type on $\R^k$ are not mentioned, nor the earlier lemma on light masses off a plane, nor that the energy identity was averaged in the same way in [I]. After "and the count of the balls in which $\lambda$ is not flat." insert
```latex
In \cite{I} the energy identity was averaged over the centres in the same way. Other theorems of Liouville type on $\R^k$ are known: if $k-1<s<k$, then there is no nice reflectionless measure $\nu\ne0$ on $\R^k$ \cite[Proposition~3.3]{JN19}, and there is none with weaker bounds at small scales, if it decays at large scales and satisfies an energy bound \cite[Theorem~1.2]{AR}. Planar measures need not be nice, and they need not decay. That a measure close to an $m$-plane has no light masses off this plane was proved in \cite[Lemma~10.4]{AR2} in another situation; the proof there uses shrinking balls, and the one in Section~\ref{sec:reduction} is different.
```
and in the bibliography
```latex
\bibitem{AR} Curated by Paata Ivanisvili, \emph{Growth of reflectionless measures for Riesz transforms at all large radii}, companion paper, 2026 (\path{paper/reflectionless-growth-all-radii/main.pdf} in the same repository).
\bibitem{AR2} Curated by Paata Ivanisvili, \emph{Growth of reflectionless measures for Riesz transforms at all large radii, II: the remaining orders}, companion paper, 2026 (\path{paper/reflectionless-growth-remaining-orders/main.pdf} in the same repository).
```

**4. (minor) Sheet N045, "Idea", new sentence.** "one shows that a measure on R^k that looks like Lebesgue measure at all scales >= 2 about all points of its support is a multiple of Lebesgue measure" is false as it stands (Remark 9.1 of the paper; or any small perturbation of Lebesgue measure at scale 1). The measure has to be a limit of rescaled measures nu. Replace by
```latex
For the second statement in (a) one shows: if a limit of rescaled measures of this kind lives on $\R^k$ and looks like Lebesgue measure at all scales $\ge2$ about all points of its support, then it is a multiple of Lebesgue measure.
```

**5. (minor) STATUS.md, "What is new", and sheet N041 ("If on the contrary ...").** "Corollary 1.5: random reflectionless measures that are not recurrent do not look like planes from far away": the corollary assumes that the integral of D^2 dt/t over (0,infinity) is finite almost surely. This is not the negation of "recurrent" (integral over (0,1) infinite almost surely). With improvement 1 below no hypothesis is needed. Then write in STATUS.md: "Corollary 1.5: no random reflectionless measure as in [I, Section 9], recurrent or not, looks like a plane from far away", and in the sheet N041 replace the sentence "If on the contrary ... for all large $R$." by
```latex
For every random measure as in part (ii), recurrent or not, almost surely $\nu$ is not close to an $\lfloor s\rfloor$-plane or a $\lceil s\rceil$-plane in the balls $B(0,R)$ for all large $R$. For laws that are not recurrent nothing else is known.
```

**6. (cosmetic) Lemma 4.1, line 321.** Lemma 2.1(b) is stated for continuous g, but the kernel in (4.2) divided by |x-x'|^(1-s) is not continuous on the diagonal. Replace "By Lemma~\ref{lem:states}(b) the left side converges." by
```latex
The left side converges by Lemma~\ref{lem:states}(b); near the diagonal, where the quotient of the integrand and $|x-x'|^{1-s}$ is bounded but not continuous, we use Lemma~\ref{lem:states}(a).
```

**7. (cosmetic) Section 1.4, line 130.** The flatness holds outside of the balls $5B_i$, not outside of the $B_i$ (Lemma 6.1(a)), and the contribution of a ball is not "a fixed amount". Replace "There are disjoint balls ... because $\alpha>1$." and "Each ball contributes a fixed amount to the integral of $\cQ$." by
```latex
There are disjoint balls $B(c_i,\rho_i)$, $\rho_i\le2$, such that $\lambda$ is flat at all scales about every point outside of the balls $B(c_i,5\rho_i)$. At these points $V$ has the derivative $0$, because $\alpha>1$.
```
```latex
The $i$-th ball contributes to the integral of $\cQ$ at least $c\,\vartheta_i^3\rho_i^k$, where $\vartheta_i$ is the $k$-dimensional density of $\lambda$ in this ball.
```

**8. (minor) Section 1.2, line 110, against Section 2, line 139.** "we do not know whether it is planar" is right for the definition in Section 1.2 (limits of nice measures), but with the definition in Section 2 ("From now on ...", tame in place of nice) the half-space density *is* planar: the measure is reflectionless by [RP, Theorem I], its energies on B_q are at most Cq^C, and D(z,t) <= C_z t^(k-s) for t < 1, so it is tame. The same holds for Lebesgue measure on R^k. (These are also the only examples that we know for Theorem 1.4.) Replace the sentence "For example, ... whether it is planar." by
```latex
For example, Lebesgue measure on $\R^k$ and the density $\dist(x,\partial)^{(1+s-k)/2}$ on a half-space of $\R^k$ are reflectionless measures \cite[Theorem~I]{RP}. They are tame in the sense of \cite[Definition~3.1]{I}, and so they are planar in the wider sense of Section~\ref{sec:facts}, for which our theorems hold, too. We do not know whether they are limits of nice measures; if there is no nice reflectionless measure $\nu\ne0$, then they are not.
```

### Optional improvements
**O1. Corollary 1.5 holds without the hypothesis on the integral**, for all laws of [I, Section 9], and with a bound for the probability. In the proof the integral only gives (D+A)(0,R) -> 0, but any growth slower than R^((k-s)/2) is enough, and this follows from E theta(0,r)^2 = 1. Statement (line 112) and proof (line 256), complete text:
```latex
\begin{corollary}\label{cor:random}
Let $\nu$ be a random measure as in \cite[Section~9]{I}. There are $w>0$ and $C$, depending only on $s$ and $d$, such that for every $R\ge4$ the probability that $\nu$ is $w$-close to an $m$-plane or to a $k$-plane at $(0,R)$ is at most $CR^{-(k-s)}$. Almost surely there is $R_0<\infty$ such that $\nu$ is not $w$-close to an $m$-plane or to a $k$-plane at $(0,R)$ for any $R\ge R_0$.
\end{corollary}
```
```latex
\begin{proof}[Proof of Corollary \textup{\ref{cor:random}}]
In \cite[Section~9]{I} the random measure is normalized by $\theta_\nu(0,1)=1$, where $D_\nu(0,r)\le\theta_\nu(0,r)\le2^sD_\nu(0,2r)$, so $D_\nu(0,2)\ge2^{-s}$, and $0\in\supp\nu$. Almost every $\nu$ is tame; the part of the proof of \cite[Corollary~9.1]{I} that shows this does not use that the law is recurrent. Let $w$ be the minimum of the number in \cite[Theorem~1.1]{I} and of the number $w_*$ in Corollary~\ref{cor:decay} for $\eta=\frac{k-s}2$. For $m$-planes the claims follow from \cite[Theorem~1.1(a)]{I}. If $\nu$ is $w$-close to a $k$-plane at $(0,R)$, $R\ge4$, then Corollary~\ref{cor:decay} with $z_0=x=0$, $r_0=R$, $r=2$ gives
\begin{equation}\label{eq:far}
2^{-s}\le D_\nu(0,2)\le CR^{-\frac{k-s}2}(D_\nu+A_\nu)(0,R) .
\end{equation}
By \cite[(9.1)]{I} with $G=1$ we have $\bE\,\theta_\nu(0,r)^2=1$ for all $r>0$. Since $A_\nu(0,R)\le C\sum_{i\ge1}2^{-i}D_\nu(0,2^iR)$, Minkowski's inequality gives $\bE\,(D_\nu+A_\nu)(0,R)^2\le C$, and the first claim follows from \eqref{eq:far} and Chebyshev's inequality. By Chebyshev's inequality and the Borel--Cantelli lemma almost surely $\theta_\nu(0,2^i)\le2^{i(k-s)/8}$ for all large $i$. As $D_\nu(0,r)\le2^sD_\nu(0,r')$ for $r\le r'\le2r$, we get $(D_\nu+A_\nu)(0,R)\le C_\nu R^{(k-s)/8}$ for $R\ge1$, almost surely with $C_\nu<\infty$. So \eqref{eq:far} is false for all large $R$.
\end{proof}
```
(with `\newcommand{\bE}{\mathbb{E}}` in the preamble). The sentence before the corollary can stay.

**O2. Theorem 1.4: the natural exponent is 3(s+1).** The proof works with it: int (1+|x|)^(2(s+1)-3(s+1)) dlambda = 1. In lines 107 and 461 write `(1+|x|)^{-3(s+1)}` for `(1+|x|)^{-3s-4}`, and in line 461 replace "As $3s+4>3(s+1)$, the conditions" by "Since $\int(1+|x|)^{2(s+1)}\varphi\,d\lambda=1$, the conditions". A scale-invariant form can be added after the theorem:
```latex
By scaling, $\int_{B(z,r)}f^3\,dx\le C\,r^k\Bigl(r^{-k}\int\bigl(1+\frac{|y-z|}r\bigr)^{-s-1}d\lambda(y)\Bigr)^3$ for all $z\in\R^k$ and $r>0$.
```
**O3. Section 8, (ii), line 625:** write "and (t3) with $r=Q_i$" for "and (t3)" (Q_i >= 4 > rho_i).
**O4. Further credits, end of Section 1.3** (registry data checked; I read only the abstracts of the last two):
```latex
The idea to average an identity over its centres, with the density itself as a weight, is known from the interaction Morawetz estimates for Schr\"odinger equations \cite{CKSTT04}. For the logarithmic kernel in the plane, measures that are stationary in the same sense are studied in \cite{Rod16}. For integers $s$ a reflectionless measure that coincides with a flat measure outside of a compact set is flat, under bounds for its growth at large scales \cite{CLL}.
```
```latex
\bibitem{CKSTT04} J.~Colliander, M.~Keel, G.~Staffilani, H.~Takaoka and T.~Tao, \emph{Global existence and scattering for rough solutions of a nonlinear Schr\"odinger equation on $\R^3$}, Comm. Pure Appl. Math. \textbf{57} (2004), no.~8, 987--1014.
\bibitem{Rod16} R.~Rodiac, \emph{Regularity properties of stationary harmonic functions whose Laplacian is a Radon measure}, SIAM J. Math. Anal. \textbf{48} (2016), no.~4, 2495--2531.
\bibitem{CLL} L.~Chen, H.~Liu and H.~Liu, \emph{Rigidity of reflectionless Riesz measures and Sobolev estimates for Riesz transforms on Lipschitz graphs}, preprint, 2026, arXiv:2609.32179.
```
**O5. Sheet N041:** "where $\nu$ is close to a $\lceil s\rceil$-plane, or where ..., the density decays like a power of the radius on a set of positive measure" can now be sharpened: "where $\nu$ is close to a $\lceil s\rceil$-plane, the density decays like a power of the radius at all points of the support nearby; where the field of the outer masses changes much faster than the local mass can explain, it does so on a set of positive measure."

**O6. Part I, Section 1.3** (line 162 of version 1.0): "We have no result for a random measure as in \cite[Theorem~1.4]{RA} that is not recurrent." is out of date. Add: "See, however, Corollary~1.5 of the second part of this paper."

*Search for overlap (three web searches, 11:39 PT):* nothing on a frequency function averaged over its centres for stationary measures, and nothing like Theorem 1.4 for the kernels |x|^(1-s). A search does not prove novelty.

## 3. Sections read, with the checks

### 3.1 Sections 2 and 3 (two readings, 11:31 and 11:33 PT): VALID, up to issue 2
- *Lemma 2.4:* fl_k(S_j) -> 0 implies h_0(S_j) -> 0, so no smallness of h_0 is needed; factor vr^(s+3)/(vr^k vr^2). The proof in [I] uses only Lemma 3.2 and Theorem 2.1 there, both hold for (lambda,0) in Z. OK.
- *Lemma 3.1:* pairs outside B_rho': |x-y| >= delta/2; r^zeta = c delta^(s+1), q = (s+1)(s-1)/zeta, theta^(-q) < 2; e(3/8) finite is used. OK.
- *Lemma 3.2:* support of X((.-z)/r) lies in B(x,7h/32); Gamma(u) recomputed (no extra factor, both sides scale by r^s); |z+ru-y| >= |y-z|/4; the shell sum converges because d+2 > s; the bounds do not depend on z and i, so j_0 does not either. Covering by C(h/rho)^d balls with mass C_j rho^(d+2). OK.
- *Lemma 3.3:* c.e = 0; Gamma_j.e -> (z.e) int |z-y'|^(-s-1)dlambda, z.e >= 3h/4. OK.
- *Reduction (Theorem 1.3 => Theorem 1.1):* the sum of the steps is <= 2K_jtau_j = tau_j^(1/2)/4 -> 0, so B(x_j,K_jr_j) lies in B(0,3/4) for large j; sigma = 0 by growth 2^(k+eta_0), k+eta_0 < s+1; h_0(S^(x,2)) = 0 by iteration from infinity; 0 in W by Lemma 3.3. OK. (The metric d has to be invariant under rotations, or omega_1 has to be decreased; see issues.)
- *Corollaries 1.2, 1.5:* OK, D_nu(0,2) >= 2^(-s), A_nu(0,R) -> 0.

### 3.2 Section 4 (second reading, 11:34 PT): VALID
- *(4.1):* the second-order term of |X-w|^(1-s) gives exactly Q_sigma; div(|y|^a grad Q_sigma) = 0 since 2(s+1)-2k-2-2a = 0. (4.2): sign checked. (4.4), (4.5) tested numerically on the half-space solution (k=1, alpha = 1.2, 1.5, 1.8; centre in the interior, radii below and above the distance to the edge): residuals 1e-3 to 1e-6 relative to values 2 to 550.
- *Lemma 4.1:* overlap integral <= C delta^2|w-w'|^(1-s) checked for s<3 and s>3. b_j -> 0 for lambda = 0: (4.2) divided by tau_j^2 is (3.3) with Gamma_j = -grad F_j/((s-1)tau_j), Gamma_j.e -> (|b| - O(h))/(s-1); Lemma 3.2 with x = 0 contradicts 0 in supp lambda_j. OK, also for tau_j -> infinity. The kernel (x-x').(X-X')/|x-x'|^2 is discontinuous on the diagonal; Lemma 2.1(a) is needed besides (b) (cosmetic).
- *(4.8), (4.9):* all four powers of r checked.
- *Lemma 4.2:* (a) int over the window equals q_j^2 int t^(1-s)P~ dt and q_j^2 >= c eps; OK. (b) |X-w| >= |x'-w|/2; equicontinuity with delta_1 <,> delta^(1/2); OK. (c) both lower bounds; OK. In the last claim 0 may lie outside supp lambda; the argument does not use the contrary.

### 3.3 Section 5 (second reading, 11:35 PT): VALID up to issue 1 (beta = 1)
- *(5.3):* swap of x and z is allowed (phi(z)|V(x)-V(z)| is integrable over |x-z| <= r because int phi q(.,r)^2 < infinity); factor (r/R) q r^(s-1) q r^0 gives (1/R) r^s int phi q^2. OK. *(5.4), (5.5):* algebra redone, sign of c_0 TM correct; |T| <= C E for r <= R.
- *Lemma 5.1:* e_j scales to q_j^2 int t^(1-s)(...)dt; (5.6) by Fubini with the weights 2^(-l). sigma_* = 0: majorant C(1+|w|)^(-s-1) after division by t^2 checked in both ranges; OK. Homogeneity of degree beta gives lambda_*(B_r) ~ r^(k-alpha+beta); integer in (s-1,k), so n = m, contradiction to (NM). The case beta = 1: issue 1.
- *Proposition 5.2:* r h' = (-s-2alpha+s+2N_1)h. OK.
- **Theorem 1.4 (quantitative form): VALID.** m_r(x) <= (1+r)^(s+1)(1+|x|)^(s+1); int phi q(.,r)^2 dlambda <= C_r int (1+|x|)^(-3s-4+2s+2)dlambda <= C_r; A_0 = A_0(s); f_r(x) <= C theta(z,2r) for |x-z| <= r; Fubini; weak limit in L^3(phi dx). The constant depends only on s,d: Lemma 5.1 enters only through N(0+) >= alpha, and C_1 depends on A_0,s,d.
- *(5.8):* k+alpha = s-1+2alpha and k+alpha+1 = s+2alpha, both used correctly. *Lemma 5.3:* W = h(N-alpha), limits along sequences, (5.3) also for r > R. OK.

### 3.4 Sections 6, 7, 8 (second reading, 11:37 PT): VALID, no correction needed
- *(n3):* B(p,t/20) lies in the interior of B(p,|p-x|) for t < 20|p-x|, and |p-x|/t <= 20. OK. *Lemma 6.1(c):* f(G) is a null set because f' = 0 on G (alpha - eta > 1); OK without measurability. *(d):* scaling factor rho^(-2alpha)q^2 theta rho^k = theta^3 rho^k; fl(c_i,rho_i) = omega_1 by continuity; no mass escapes since k + eta < s+1; the points x' lie in the open unit ball, the cone property gives the whole support; n = k. OK.
- *Lemma 7.1:* (b) number of balls <= C(1+2^j l), series needs alpha - eta > 1; (c) decay |g| <= C(1+|x|)^(-k-alpha-1), first moments of g vanish since g^(xi) = O(|xi|^(1+alpha)); Fubini: |w|^(-alpha-s) = |w|^(-k-1), int |x|^2|g| < infinity needs alpha > 1; (d) telescoping sum with r^(1+2eta-alpha); (e) W = theta^2 W~, blow-down is flat by Lemma 6.1(a) and (c), U_* = -c'|y|^alpha. OK.
- *Section 8:* finiteness of D (so N < infinity) proved before it is used. (t2) cone of opening C rho_i/|x-c_i|; (t3) with r = Q_i in (ii) is allowed because Q_i >= 4 > rho_i; (t4) Prop. 5.2 with the weight centred at c_i, A_0 = A_0(k). Pairs with a point in G, pairs outside G, (i), (ii): all powers recomputed: exponents 2+2eta-alpha, 1+2eta-alpha; beta_1: R^(1+3eta-alpha)(Q/R)^(kappa-k+1-alpha+3eta); beta_2: Q^(1+3eta-alpha); beta_3: R^(1+4eta-alpha)(Q/R)^(kappa-k+1-alpha+4eta); kappa-k+1-alpha+4eta = -(alpha-1)/2+4eta < 0 for eta <= (alpha-1)/40. OK.
- *Conclusion:* Theorem 1.3 is proved, and with Section 3.2 Theorem 1.1. (NM) enters only in Lemma 5.1.

### 3.5 Quotations, bibliography, formal points (11:40 PT)
- *From [I]* (text of the audited version): Lemma 2.1 = [I, Lemma 3.2]; the convergence of the vectors c_j is indeed only in the proof there, and it is quoted so. Lemma 2.2 = (NM) in Section 3.3, Lemma 2.3 = Theorem 2.1 (same hypotheses). (4.1): Q_sigma equals Q in [I,(4.1)] since tr L' = -(1+a)sigma(S). (4.2) equals [I, Lemma 3.2(c)] with the factor 1/(s-1) and the right sign. (4.4)-(4.6) are [I,(4.4)-(4.7)]; there the state may have sigma != 0. Lemma 2.4: steps (i)-(iv) of [I, Lemma 6.2] use [I, Lemma 3.2] and Theorem 2.1 only. [I, Theorem 1.1, Corollaries 1.3, 9.1, Section 9, Remark 10.1]: quoted correctly. Tameness of almost every nu in Cor. 1.5: the part of the proof of [I, Cor. 9.1] for (t1), (t2) does not use recurrence. OK.
- *Companion papers:* [RP, Theorem I] exponent (s-d+1)/2 for d = k is (1+s-k)/2; [RA, Theorem 1.4]; [CI, Theorems 5, 6]; [SQ, Theorem 1.8]: correct. [JN19, Question 1.2(a)]: correct (arXiv text).
- *Bibliography:* CS07, CSS08, ROS14, Wei99, JN18, JN19 agree with the registry (volume, issue, pages, year). Alm79 has no registry entry (not opened).
- *Formal:* 15 pages, no undefined or uncited reference, no text outside the margins, first page and pdfauthor correct, acknowledgments sentence correct, no e-mail address, no company name elsewhere.
