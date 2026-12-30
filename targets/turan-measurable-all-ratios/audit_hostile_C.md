Curated by Paata Ivanisvili

# N129, hostile audit of targets/turan-measurable-all-ratios/constructor_C.md (md5 cde07cbbd718a64d9069a11e55d4a11f)

Start time (Los Angeles): Tuesday 29 December 2026, 10:55 PM
End time (Los Angeles): Tuesday 29 December 2026, 11:49 PM. Status: COMPLETE (every line of Sections 1 to 8 derived again; own test programs in `n129_C_audit_code/`)

## 0. Verdict table
| statement | verdict |
|---|---|
| Lemma K (moving the poles) | VALID |
| Lemma Z, Corollary Z1 (complex zeros, vanishing coefficients, Haar property in the strip) | VALID |
| Theorem U and U′: constant 21, all $n$, all measurable sets, all real frequencies, geometric mean | **VALID** |
| Lemmas 6.1, 6.2 (univalence with $n-2$ common zeros), (6.3) Goluzin with the square root, Lemma 6.3 | VALID |
| Proposition M, Proposition 7.1 (gap collapse), Corollary 7.2 | VALID (for gaps $\le2.19/|I|$; false for large gaps, Issue 4) |
| Theorem G (constant 4, factor $n$, gaps $\le2.19/|I|$) | **VALID**; the same proof gives the exact rate $\rho(|I|/|E|)^{n-1}$ for every ratio (Issue 5) |
| Theorem S (symmetric lists, gaps $\le\pi/|I|$) | **VALID** |
| Theorem F (all lists, loss for the large gaps) | **VALID** |
| Section 9, "closing gaps seems to work ... for ALL lists" | FALSE as a general remark (not used in the proofs) |
| (T4) for all lists | not claimed, open; the sheet stays partial |

To be fixed: credit (Issues 1, 3), the reservation about Ganzburg 2001 (Issue 2), the false remark (Issue 4). No step of a proof changes.

## 1. Step table

### Part A. Lemma K, Lemma Z, Theorem U (own derivation of every line)
| step | what I derived / tried to break | result |
|---|---|---|
| Lemma K (a), (b) | continuity of $\Psi$ on the sphere (uniform integrability of $\log\frac1{|t-z|}$ on compact $E$); $\log(|F|+A)=\max_\theta\log|F+Ae^{i\theta}|$ is subharmonic in $z_k$ off $\{t\}$; $\hat{\mathbb C}\setminus E$ is connected with boundary $E$ ($|E|>0$), so the maximum of the continuous function $\Psi$ is attained on $E$; one pole after the other | OK |
| Lemma K (c) | Boole: $|\{|F|>y\}|=2N/y$ (also for coinciding poles); rearrangement; $\int_0^1\log(\frac1v+a)dv=(1+\frac1a)\log(1+a)$ | OK |
| Remarks (1), (2) | $N$ may be any real number $\ge N_0$, also $N_0=0$; $Q$ is concave because $l''\le-(l')^2$; tangent line constants $c_1,c_2$ recomputed | OK |
| Lemma Z (a) | $|\Delta|=\int_0^\pi\#\{(\theta+\frac\pi2+\pi\Z)\cap\text{interval}\}d\theta$; Descartes' rule for real exponential sums; the set of $\theta$ with opposite signs has measure $\mathrm{ang}$ | OK |
| Lemma Z (b), (c) | orientation: top side contributes $-\lambda_0l$, bottom side $+\lambda_ml$; zeros on the lines by $\alpha+\epsilon,\beta-\epsilon$ (finitely many zeros in the closed strip) | OK |
| Corollary Z1, vanishing coefficients | $r$ merged gaps: $\tau\le r\pi$; the three cases for $r=1$ and $r\pi+2\pi\le2\pi r$ for $r\ge2$; the sum of the $r$'s is $\le m$. Valid for every open strip of width $l$ and complex zeros | OK |
| reduction U′ ⇒ U | weights $w_\pm$, concavity: $\sum w_\pm\log(l_\pm/|E_\pm|)\le\log(|I|/|E|)$ | OK |
| Lemma 4.1 | order $k\le m$ of the zero at $b$; the mean of $\log(b-t)$ is minimal for $[b-T,b]$; $k=m$: divided difference and Hermite–Genocchi, $|p(t)|\le|p^{(m)}(b)||t-b|^m/m!$ | OK |
| maximal pair | $W$ is upper semicontinuous, $\to-\infty$ for $x\to-\infty$ ($m\ge1$), below $m+\epsilon<m\log21$ near $c=b$; boundary case $x^*=c^*$ gives $W^*\le m$ | OK |
| 5.1, 5.2 | $\operatorname{Re}p'(0)=-m$ from the maximum in $x$; $q=p'-i\sigma p$ loses one frequency, $|q(0)|\ge(m^2+S^2/4)^{1/2}$ with the right sign of $\sigma$; the induction hypothesis is used for the same $E$, base point and $b$ | OK |
| 5.3, (5.5) | Turán with $J=[-\sqrt t,0]$; $G$ has the boundary values $\gamma$ and is $O(\log|z|)$, hence the Poisson integral; $e^{\pm iSz/2}p$ bounded in the half planes | OK |
| 5.4, (5.6) | Poisson–Jensen, $N_0\le m+S\rho/\pi$ (strip of width $2\rho$); reflected poles at distance $\ge\rho-t$; Harnack type gradient bound for $\hat B-U\ge0$, $U(0)\ge\log|p(0)|=0$ | OK |
| 5.5, (5.7) | Fourier series of $|\sin\phi|$; oscillation $\omega$; gradient bound $\frac{4}{\pi(1-|z|^2)}$; all numbers recomputed by hand: $g_0=3.01856$, $d_G=0.71861$, $d_Y=0.29650$, $A_0=5.74644$, $A_1=2.55811$, $\alpha_1=12.4912$, $\alpha_2=8.4286$, $(\alpha_1^2+4\alpha_2^2)^{1/2}=20.981$ | OK |
| 5.6 | $\delta\le1$ gives $\frac{2N}\delta Q(\frac{A\delta}{2N})\le\frac{2Nc_1+c_2A}\delta$; no lower bound for $\delta$ is needed, so small sets are covered; geometric mean: the whole induction is written for $\frac1{|E|}\int_E\log|p|$ | OK |

### Part B. Sections 6 to 8 (Lemmas 6.1 to 6.3, Proposition M, gap collapse, Theorems G, S, F)
| step | what I derived / tried to break | result |
|---|---|---|
| Lemma 6.1 | $hL<\pi$, $\Sigma$ has width $l=\pi/h>L$ and contains $[0,L]$; more than $m+1-k$ dimensions would give $q\ne0$ with $m+1$ zeros, against Z1 (also for multiple and complex zeros) | OK |
| Lemma 6.2, common zeros | at $z_0\in\hat t$ of multiplicity $\mu$: $w(z_0)=c$ gives a zero of $q_1-cq_2=q_2(w-c)$ of order $\ge\mu+1$; so two different points with the same value of $w$ give $m+1$ zeros; value $\infty$ by exchanging $q_1,q_2$. $w$ is not constant | OK |
| (6.1), (6.2) | Möbius invariance: $T'(w_s)/(T(w_x)-T(w_s))=\frac1{w_x-w_s}+\frac c{cw_s+d}$ (times $w'(s)$); $q^{(s)}=\mathrm{const}\cdot q_2(w-w(s))$, also for $s\in\hat t$ | OK |
| (6.3) Goluzin | rederived from the Grunsky inequality with $g(1/z)=1/f(z)$; one-variable terms cancel in the second difference; symmetric complex matrix: the norm is $\max|x^TBx|$ (Takagi), so the bilinear form is bounded; $\sum\frac{|a^p-b^p|^2}p=-\log(1-\rho^2)$. The form (6.3) is exact, including the square root | OK |
| Lemma 6.3 | $\tan$ maps $|\operatorname{Re}u|<\frac\pi4$ onto the disc; $w\circ\psi^{-1}$ omits a value (its domain is not compact), so it can be made holomorphic; $Y/Y_0=\exp[F(s,s)-F(s,x)-F(x^*,s)+F(x^*,x)]$; $1-\rho^2=\frac{\cos2u_1\cos2u_2}{\cos^2(u_1+u_2)}\ge\cos^2\frac{hL}2$; $-2\log\cos1.095=1.5616<\frac\pi2$ | OK |
| (7.1), continuity | $q_t$ depends continuously on $t$ up to a unimodular factor (kernel of a matrix of constant rank); the domains $[0,a+\tau]$ and $[a+\tau,b]$ move continuously, also at $\tau=g$ | OK |
| Prop. 7.1, base point | $N(F)>1$ forces $x^*<a$; $\operatorname{Re}(q'/q)(x^*)=0$ if $x^*\in(0,a)$ and $\le0$ if $x^*=0$ (one-sided derivative); $x^*$ is never inside a gap or to the right of $F$, because the base point is reduced to the left end first (Theorem G) | OK |
| zeros | $t_k\in F_-$ or $=b_1$ move with $F_-$, $t_k\in(b_1,c_1)$ stay; the partition is chosen again at every $\tau$; multiple zeros move together, $q_t(x)/q_t(x^*)$ is analytic in $t$ | OK |
| Danskin | the maximum runs over the compact $F=F_-\cup F_+$, $\varphi(x,\sigma)$ is $C^1$ in $\sigma$ near the maximal set (where $q\ne0$) | OK |
| $x\in F_+$, $x\in F_-$ | $x^*<t_k<x$ for $k\in G_-$; translation invariance gives $D(x)=\operatorname{Re}(q'/q)(x^*)+\sum_{G_+}\operatorname{Re}Y_k(x)$ with $x^*<x<t_k$; both $\le0$ | OK |
| (7.2) ⇒ claim, Cor. 7.2 | the $\epsilon\tau$ argument is complete; gaps are closed one after the other, $|F|$ and $b$ do not change; the right side of 7.2 exceeds $1$, so $N(F)\le1$ is harmless | OK |
| Theorem G | side with $|E\cap I_1|/L\ge|E|/|I|$ (mediant); Fekete points in $E$ ($V\ne0$ by Z1); $l_k$ has $m$ zeros in $E$; closed $\eta$-neighbourhoods are finite unions of intervals of positive length, $|F_\eta|\to|E|$, $\sup_{F_\eta}|l_k|\to\sup_E|l_k|\le1$ ($E$ compact) | OK |
| Theorem S | $R_H$ has real dimension $m+1$; exchange argument: $r$ has exactly the prescribed simple real zeros, room to the right of $b$ since $l>L$; $w$ real, injective, so $Y$ has the right sign for all $hL<\pi$; $h|I|=\pi$ by a limit in $L$ | OK |
| Theorem F | $n+K$ frequencies, $\lceil u\rceil-1<u$, and $=0$ for $u\le1$ | OK |

## 2. Issues (none is fatal)

**Issue 1 (credit; to be fixed).** The text does not mention two sources for the shape and the method of Theorem U. (a) The inequality with the *geometric mean*, $\sup_I|p|\le e^{|I|\max|\operatorname{Re}\lambda|}(C|I|/|E|)^{m-1}GM_E(p)$ with an unspecified absolute $C$, is Theorem 1.2 of O. Friedland, arXiv:2606.24823 (June 2026); its proof is also an induction with geometric means on the same set $E$. (b) The step $q=p'-i\sigma p$ (removal of one extreme frequency, weak type bound for $p'/p$) is Nazarov's (1993, Section 1.4). New in Theorem U: the explicit constant $21$ (instead of $316$ for the supremum), the maximal pair (base point, left cut), Lemma K (moving the poles into $E$, so that Boole's identity gives the exact weak type constant).
*Text to add after Theorem U:* "For the supremum norm the constant $316$ is Nazarov's [N93, Theorem 1.5]. The form with the geometric mean, with an unspecified absolute constant, is due to Friedland [Fri, Theorem 1.2]. The removal of an extreme frequency by the operator $\frac d{dt}-i\sigma$ is taken from [N93, Section 1.4]."

**Issue 2 (novelty; to be checked before publication).** M. I. Ganzburg, Constr. Approx. 17 (2001), 275–306, Section 3, contains, according to its zbMATH review, "upper estimates of the constants in Remez-type inequalities for trigonometric and exponential polynomials". I could not open it, and the project has never opened it. Papers of 2001 (Nazarov–Sodin–Volberg) and 2026 (Lazar–Lohéac–Mimica, slides) still quote $316$, and Ganzburg 2012 quotes the 2001 paper only for trigonometric polynomials of degree $n$ on the circle. *Until somebody has read Section 3 of that paper, write:* "We found no better constant than $316$ in the literature; Section 3 of [Gan01] was not accessible to us."

**Issue 3 (credit; to be fixed).** The gap collapse is a version of the "moving zeros" argument for Remez' inequality (Markov; for polynomials see Nazarov–Sodin–Volberg, math/0108212, §2). *Add to Section 7:* "For algebraic polynomials this is the classical argument with moving zeros. New is that for exponential sums with small gaps the ratio of two functions with $n-2$ common zeros is univalent near $I$, and that this gives the monotonicity."

**Issue 4 (false remark; to be fixed).** Section 9 says: "So closing gaps seems to work on the exponential scale for ALL lists." This is false for lists with large gaps. Take frequencies in a progression with step $h>\frac{7\pi}{3|I|}$ and let $F$ be two intervals of length $\delta/2$ at the distance of one period $2\pi/h$, the right one at the end of $I$. On the circle $F$ is *one* arc of length $h\delta/2$, the closed interval $J$ is an arc of length $h\delta$. For $\delta\to0$ and $2\pi<h|I|\le3\pi$ one gets $(N(F)/N(J))^{1/m}\to2\sin\frac{h|I|-2\pi}2$, which is $>1$ for $h|I|>\frac{7\pi}3$. Computed ($|I|=1$, $\delta=0.02$, $m=2,3$; `test_collapse_progression.py`): $\frac1m\log\frac{N(F)}{N(J)}=-0.26,-0.18$ for $h=2.3\pi$; $+0.18,+0.11$ for $2.4\pi$; $+0.53,+0.55$ for $3\pi$. So Proposition 7.1 is false for gaps $\le h$ with $h|I|>\frac{7\pi}3$, also on the exponential scale, and "What is needed is the inequality $D(x)\le0$ ... only on the exponential scale" cannot be the whole missing step for all lists.
*Replacement:* "For these two-cluster lists closing the gaps seems to work on the exponential scale. It does not work for all lists: for a progression with step $h>7\pi/(3|I|)$ and two short intervals at the distance of one period it makes the extremal value exponentially smaller (the inequality (T4) itself is true there, by the theorem on progressions). So for lists with many large gaps a different argument is needed."

**Issue 5 (improvement, same proof; recommended).** At the end of Corollary 7.2 use (1.1) of `turan-exact-l2/constructor_A.md` instead of (1.2). With $S_n(r)=\sum_{k<n}(2k+1)P_k(2r-1)^2$ (increasing in $r\ge1$, $\ge1$) and $\rho(r)=2r-1+2\sqrt{r^2-r}$:
*Theorem G′.* If all gaps are $\le2.19/|I|$, then with $r=|I|/|E|$: $\sup_I|p|\le n\,S_n(r)^{1/2}\sup_E|p|\le n^2\rho(r)^{n-1}\sup_E|p|$. For symmetric lists with gaps $\le\pi/|I|$: $\sup_I|p|\le S_n(r)^{1/2}\sup_E|p|\le n\rho(r)^{n-1}\sup_E|p|$.
*Proof.* $N(F)\le N(J)\le\max_xS_n((b-x)/|F|)^{1/2}\le S_n(L/|F|)^{1/2}$, and $|P_k(2r-1)|\le\rho(r)^k$. $\square$ Since $T_{n-1}(2r-1)\ge\frac12\rho(r)^{n-1}$ is attained for small frequencies and intervals $E$, this is the exact growth rate for *every* ratio, also for $|E|$ close to $|I|$; Theorem G follows from $S_n(r)\le\frac{49}{60}(4r)^{2(n-1)}$.

**Issue 6 (precision).** (a) The status line ("complete proofs of Theorem U, U′, Lemma Z, Z1, Lemma K") does not mention G, S, F. (b) "Goluzin's inequality" is used with the square root and with $n(a,b)=-\log(1-\rho^2)$; give the exact reference or keep the derivation in the text (it is complete). (c) In 5.5(iii) quote the gradient bound: for real harmonic $u$, $|u|<1$ in the unit disc, $|\nabla u(z)|\le\frac4\pi\frac1{1-|z|^2}$ (Schwarz–Pick lemma for the strip).

**Issue 7 (remark).** Numerically there is room: $\operatorname{Re}Y$ has the right sign for gaps up to $4/|I|$, and for $n=3,4$ the narrowest strip with $n$ zeros that I found has width $1.92\pi/h$, $1.99\pi/h$, not $\pi/h$. By Issue 4 the gap condition of Proposition 7.1 cannot be weakened beyond $\frac{7\pi}3/|I|=7.33/|I|$.

## 3. Tests

Own programs in `n129_C_audit_code/` (independent of code_C):
* `test_Y_sign.py` (100 digits; $Y$ from determinants, $n=3,\dots,8$, clustered and equal gaps, real and complex $\hat t$): for gaps $\le2.19$ always $\cos\arg(Y/Y_0)\ge0.998$ (5800 cases), and $|\log(Y/Y_0)|\le0.25$ of the bound of Lemma 6.3; for gaps $\le3.13$: $\ge0.983$; $\le4$: $\ge0.925$; $\le5$: $\ge0.17$. So Lemma 6.3 is far from sharp. (A first version of my program reported violations; they were exact coincidences of a test point with a point of $\hat t$, a $0/0$ of the program, not of the lemma.)
* `test_gap_closing.py` ($m=2,3$, two and three intervals, free optimisation over $x$ and the zeros, 6 steps per gap): $\log N(F(\tau))$ increases in all 348 steps for gaps $\le2.19$ (smallest increment $0.027$), and also in all 570 steps for gaps up to $6$.
* `test_G_extremal.py` (linear programming, all $p$ in the span, $n=3,\dots,6$, $E$ = 1, 2 or 3 intervals, $|E|/|I|=0.15,0.3,0.5,0.7$, gaps $\le2.19$): $\sup_I|p|/[(\frac{49}{60})^{1/2}(\frac{4|I|}{|E|})^{n-1}\sup_E|p|]\le0.32$ in all cases, the largest values for one interval at the end of $I$. Theorem G allows $n$.
* `test_U_geometric_mean.py` (free coefficients and frequencies, $n=2,3,4$, 1 to 3 intervals, geometric mean with safe quadrature): the largest value of $C$ in $\sup_I|p|=(C|I|/|E|)^{n-1}GM_E(p)$ was $5.09$, $4.94$, $4.82$; the limit for polynomials is $2e=5.437$. No contradiction to $21$; the true constant is probably $2e$. (With a naive midpoint rule one finds $C\approx8$: an artefact of zeros on grid points.)
* `test_interval_theorem.py` (40 digits): the quoted inequality (1.1), 1500 random lists, $n\le7$, also with large gaps: left side / right side $\le0.999998$. The form (6.3) of Goluzin's inequality for rotated Koebe functions and random points: quotient up to $0.998$, never above $1$; so the constant and the square root in (6.3) are exact.
* `test_corollary_Z1.py` (argument principle, $n=3,\dots,6$, 2900 functions): never more than $n-1$ zeros in the open strip of width $1$ for gaps $\le\pi$; also none for gaps $\le1.4\pi$ (random functions); $n$ zeros occur for gaps up to $2\pi$.
* `test_collapse_progression.py`: the counterexample of Issue 4.

## 4. The question of the sheet, novelty

**Would (T4) for ALL lists be a full answer?** The sheet asks for $A_n^{\rm meas}$, "or at least" $\limsup_nA_n^{\rm meas}$, and whether it is $4$. (T4) for all lists and every fixed ratio would answer the second question, with the help of the theorem on small sets that is already on the sheet: given $\eta>0$, for $|E|\le\delta_0(\eta)|I|$ the constant is $4+\eta$; for $\delta_0\le|E|/|I|\le1$ take a finite net $\delta_0<\delta_1<\dots<1$ with quotients $\le1+\eta$ and pass from $E$ to a subset of measure $\delta_i|I|$; this costs $(1+\eta)^{n-1}$ and makes the $o(n)$ uniform. So $\limsup_nA_n^{\rm meas}=4$. It would *not* give $A_n^{\rm meas}$ for a fixed $n\ge3$, nor $\sup_nA_n^{\rm meas}=4$ (a factor $e^{o(n)}$ is lost).

**What is proved and what is missing.** Proved: (T4) if the gaps larger than $2.19/|I|$ have total length $o(n/|I|)$ (Theorem F), with the exact rate $\rho(|I|/|E|)$ for every ratio by Issue 5. Missing: lists whose large gaps have total length $\ge\varepsilon n/|I|$, at ratios $\delta_0\le|E|/|I|<1$. There the best general constants are $21$ (Theorem U) and $4(4|I|/|E|)^{\kappa}$ with $\kappa=K/(n-1)$ (Theorem F; useful only for small $\kappa$). Simplest open case: two clusters of about $n/2$ frequencies at a distance comparable with $n/|I|$. Progressions and products with large steps are known (third paper). The collapse of gaps in $E$ cannot be the general tool (Issue 4). So the sheet stays *partial*.

**Is Theorem U new?** Nazarov (1993, Theorem 1.5): $316$ for the supremum. Friedland–Yomdin (2013): unspecified constant, metric span in place of the measure. Friedland (June 2026, Theorem 1.2): the geometric mean, unspecified constant, complex exponents. The project's third paper: $4$ for products of two-term factors (so for $n=2$) and for progressions, best constant $2e$ with the geometric mean for products; nothing for general lists. Ganzburg (2001), Section 3: not accessible, to be checked (Issue 2). Papers of 2026 still quote $316$. *Verdict: the explicit constant $21$ for all lists is new as far as I can tell, with the reservation of Issue 2; the shape of the inequality with the geometric mean is Friedland's.* Theorems G, S, F, Corollary Z1 (zeros in strips under a gap condition) and the univalence argument: nothing similar found (four searches, 29 December 2026).

**Not checked.** The interval theorem ((1.1), (1.2) of `turan-exact-l2/constructor_A.md`) is quoted from the verified record; I recomputed only the step from (1.1) to $(49/60)^{1/2}$. The programs of code_C were not run (own programs instead); of `const21_interval_arithmetic.py` I recomputed the numbers independently. The numerical remarks on two clusters in Section 9 were not repeated.

## 5. LaTeX text for the sheet

```latex
% (1) for the status paragraph
\emph{Status line:} for all real frequencies and all measurable sets $(*)$ holds with $A=21$, and with $A=4$ (up to the factor $n$) if neighbouring frequencies differ by at most $2.19/|I|$; whether $4$ is the right constant for all real frequencies is open for $n\ge3$.

% (2) two items for the section "Our progress"
\item \emph{Measurable sets: all real frequencies, constant $21$} (Theorem~U of \texttt{constructor\_C.md}). Let $p$ be a sum of $n$ exponentials with real frequencies, $I$ a bounded interval, $E\subset I$ measurable, $|E|>0$. Then
\[
\sup_I|p|\le\Bigl(\frac{21\,|I|}{|E|}\Bigr)^{n-1}\exp\Bigl(\frac1{|E|}\int_E\log|p|\,dt\Bigr)\le\Bigl(\frac{21\,|I|}{|E|}\Bigr)^{n-1}\sup_E|p| .
\]
So $A_n^{\rm meas}\le21$ for all $n$; Nazarov's constant is $316$. The form with the geometric mean, with an unspecified absolute constant, is due to Friedland \cite[Theorem~1.2]{Fri}. We found no constant between $21$ and $316$ in the literature; Section~3 of \cite{Gan01} was not accessible to us.

\emph{Proof in brief.} Induction on $n$. For $c<b=\operatorname{ess\,sup}E$ and $x\le c$ choose $(x,c)$ such that $\log|p(x)|$ minus the mean of $\log|p|$ over $E\cap[c,b]$ minus $(n-1)\log\frac{b-x}{|E\cap[c,b]|}$ is maximal; let $x=0$, $b=1$, $p(0)=1$. Maximality in $x$ gives $\operatorname{Re}p'(0)=-(n-1)$ and $|p(t)|\le(1+|t|)^{n-1}$ for $t\le0$. As in Nazarov's proof one extreme frequency $\sigma$ is removed: $q=p'-i\sigma p$ has $n-1$ terms, and $|q(0)|\ge((n-1)^2+\frac14S^2)^{1/2}$, where $S$ is the spread. So one needs an upper bound for the mean of $\log|p'/p-i\sigma|$ over $E\cap[c,b]$. Now $p'/p-i\sigma=F+g$, where $F=\sum_k(t-z_k)^{-1}$ has at most $n-1+S\rho/\pi$ poles (Langer) and $|g|\le A$. The mean of $\log(|F|+A)$ is subharmonic in every pole; so the poles can be moved into $E$, and then Boole's identity $|\{|F|>y\}|=2N/y$ gives the bound.

\item \emph{Measurable sets: no large gaps, constant $4$} (Theorems~G, G$'$, S, F of \texttt{constructor\_C.md}). Let $n\ge2$, let $\lambda_1<\dots<\lambda_n$ be real with $\lambda_{j+1}-\lambda_j\le2.19/|I|$ for all $j$, and let $r=|I|/|E|$. There is no condition on the spread. Then
\[
\sup_I|p|\le n\Bigl(\sum_{k=0}^{n-1}(2k+1)P_k(2r-1)^2\Bigr)^{1/2}\sup_E|p|\le\min\Bigl\{n^2\rho(r)^{n-1},\ n\Bigl(\frac{4|I|}{|E|}\Bigr)^{n-1}\Bigr\}\sup_E|p| .
\]
This is the exact rate of growth for every ratio $r$. If the list is symmetric ($\lambda_j+\lambda_{n+1-j}$ constant), then gaps up to $\pi/|I|$ are allowed and the first factor $n$ can be omitted. For arbitrary real frequencies let $K=\sum_j(\lceil(\lambda_{j+1}-\lambda_j)|I|/2.19\rceil-1)$. Then
\[
\sup_I|p|\le(n+K)\Bigl(\frac{4|I|}{|E|}\Bigr)^{n-1+K}\sup_E|p| .
\]
So for every fixed ratio the constant $4$ is correct, up to a factor $e^{o(n)}$, for all lists in which the gaps larger than $2.19/|I|$ have total length $o(n/|I|)$.

\emph{Proof in brief.} (1) The argument principle and Descartes' rule on vertical lines give: if all gaps are at most $h$, then no sum $p\ne0$ with frequencies in the list has more than $n-1$ zeros in an open vertical strip of width $\pi/h$. (2) Hence the ratio $w$ of two such sums with $n-2$ common zeros is univalent in the strip. By Goluzin's inequality for univalent functions the following is true if $h|I|\le2.19$: if $n-2$ zeros of $q_s$ are fixed and $x^*<x$, then $|q_s(x)/q_s(x^*)|$ decreases as the last zero $s$ moves from $x^*$ to $x$ and increases after that. (3) Let $x^*$ be to the left of $E$, let $E$ be a finite union of intervals, and consider the sums with $n-1$ zeros between $\min E$ and $\max E$. If one moves the part of $E$ to the left of a gap, together with its zeros, to the right until the gap is closed, then the maximum of $|q(x)|/\sup_E|q|$ over these sums $q$ and over the points $x$ of $I$ to the left of $E$ does not decrease, provided it is larger than $1$. At the end $E$ is an interval, and Theorem~E applies. (4) The Lagrange functions of Fekete points in $E$ have $n-1$ zeros in $E$; this gives the factor $n$. For polynomials this is the classical argument with moving zeros.

% (3) for the paragraph "Open"
\emph{Open} (replaces the part on measurable sets in item~(1)): Is $\limsup_nA_n^{\rm meas}=4$, or even $\sup_nA_n^{\rm meas}=4$? Known: $4\cdot2^{-1/(n-1)}\le A_n^{\rm meas}\le21$. It would be enough for the first question to prove
\[
\sup_I|p|\le\Bigl(\frac{4|I|}{|E|}\Bigr)^{n-1}e^{o(n)}\sup_E|p|
\]
for every fixed ratio $|E|/|I|$, uniformly in $E$ and in the real frequencies: sets of small relative measure are settled (see below), and the remaining ratios are reduced to finitely many by passing to subsets of $E$. This estimate is known if the gaps larger than $2.19/|I|$ have total length $o(n/|I|)$, and for progressions and products of factors with two terms. In general it is open if this total length is at least $\varepsilon n/|I|$; the simplest open case are two groups of about $n/2$ frequencies at a distance comparable with $n/|I|$. The closing of gaps in $E$ alone cannot settle all lists: for frequencies in a progression with step $h>\frac{7\pi}3/|I|$ it can make the extremal value exponentially smaller (there the inequality is known for another reason). The exact values $A_n^{\rm meas}$, $n\ge3$, are not touched by such an estimate.

% (4) bibliography
\bibitem{Gan01} M.~I.~Ganzburg, \emph{Polynomial inequalities on measurable sets and their applications}, Constr.\ Approx.\ \textbf{17} (2001), 275--306, DOI 10.1007/s003650010020.
```
