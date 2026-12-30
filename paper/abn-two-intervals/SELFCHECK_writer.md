Curated by Paata Ivanisvili

# N131, `paper/abn-two-intervals`: self-check by the writer of the paper

**THIS IS NOT AN INDEPENDENT AUDIT.** It was requested as paper audit no. 2, but the reader who writes this report wrote `main.tex`, including Theorem 1.2 and its proof (integration, 29 December 2026, 21:27-21:46 PT), and also the hostile audit of Theorem M2. So this report must not be counted as one of the two independent paper audits, and after it Theorem 1.2 still has no second reader.

Started 29 December 2026, 22:53 PT. Text: `main.tex`, md5 8b5df6964de0cbac3d70254f1446f25d. (The file name given in the task, `n131_AUDIT_paper_2.md`, is taken: it is an older audit of another paper.)

## 1. Comparison with the literature, checked in the sources

| Place in the paper | Source (opened) | Result |
|---|---|---|
| Section 1.2, "One interval": Abreu–Speckbacher, Theorem 1.1 | arXiv:2607.19192v1, pp. 1–2 | correct: Ω a bounded interval, E measurable, 0 < \|E\| < ∞, \|I\| = \|E\|; no restriction on \|Ω\|\|E\|; they say themselves that it "confirms the interval extremal conjecture formulated by Donoho and Stark" |
| "treats first trigonometric polynomials on the circle, by a variational argument, and then passes to the limit" | same, Sections 2.2, 3.3 and 9 | correct |
| Donoho–Stark, Conjecture 1 | SIAM J. Appl. Math. 49 (1989), p. 921 (scan on the page of the first author) | correct: "max ‖P_W P_T‖, where W is an interval and T ranges over measurable sets with \|T\|\|W\| = C, is attained when both W and T are intervals" |
| "known before for \|E\|\|Σ\| ≤ 0.8" | same page: "we prove Conjecture 1 for the case \|W\|\|T\| ≤ 0.8 in a sequel" | correct; the sequel (IEEE 1993) itself was not opened |
| "and for \|E\|\|Σ\| ≤ 1" (Baeza-Guasch) | arXiv:2307.04558 | correct |
| Donoho–Stark, Theorem 10 | p. 920: W an interval, T a union of n equal width intervals, minimum separation → ∞; then ‖P_W P_T‖² → λ_0*(π\|W\|\|T\|/2n) | correct, also on the sheet (error n(n−1)/(πΔ), p. 921) |
| Equality case for one interval, Zelent | arXiv:2610.01299v1, (3) | correct: stated, "that adaptation is not reproduced here" |
| Sheet only: Nicola–Tilli, level-set method | arXiv:2106.03423v1, Section 3 | correct: they prove (u*)′ + u* ≥ 0 for the decreasing rearrangement u* of the energy density; integrated over (s,∞) this is ∫_{u≤t} u ≥ t, the inequality that the sheet calls a false shortcut here |

The paper does not cite Nicola and Tilli. This is right: their theorem concerns sets in the time-frequency plane and the short-time Fourier transform with Gaussian window, not products E × Σ. Abreu and Speckbacher say in their introduction (p. 2) that this method cannot be adapted to the Paley–Wiener space.

*Possible addition (optional), Section 1.2, "Two intervals":* Donoho and Stark report on p. 921 an argument of Daubechies: ‖P_W P_T‖ decreases if an interval T is changed into a union of intervals with the same measure and small gaps (W an interval). This is the infinitesimal form of Theorem 1.2 if the other set is an interval. Text:
```latex
They also report an argument of Daubechies \cite[p.~921]{DS1}: if both sets are intervals and small gaps are opened in one of them, without a change of its measure, then the norm decreases.
```

## 2. Theorem 1.2 (equality only for intervals)

I cannot give a blind proof, because I wrote the printed one. What I did: a second reading of every step, and a search for another route.

**Printed proof (Section 8, version 1.0): I find no error.** Step 1 (Σ is a superlevel set of |f̂|², τ > 0, finitely many end points), Step 2 (f̂_1/f̂_2 is continuous at a pole of m, but θ(y) has the two limit values −1 and −(ψ(0)−iψ(c))/(ψ(0)+iψ(c)) as y → ∞) and Step 3 (Titchmarsh, u_2 = u_1+c, v_2 = v_1+c, c′ ≤ c−(x_2−x_1), monotonicity of λ_0) are complete. The limits of θ agree with numerical values. This is the opinion of the writer; it does not replace a second reader.

**Another, shorter route for the last step.** Let E° = [x_1−c, x_1] ∪ [x_2, x_2+c] ⊃ E.
1. By Theorem 1.1 for E°, the extremal function f for E is extremal for E°, too. So λf = P_Σf on E°, and P_Σf is entire, because Σ is bounded. Hence f ≠ 0 almost everywhere on E°, and E = E° up to a null set.
2. After Step 2 of the printed proof (Σ is an interval, m = ξ+d) we have f̂_1(ξ)b(ξ+d) = f̂_2(ξ)b^♯(ξ+d) for all complex ξ. For ξ = −iη, η → ∞, the Laplace asymptotics of the four integrals give the exponential factors e^{−2πη(x_1−c)} on the left and e^{−2πη(x_2−c)} on the right. So x_1 = x_2.

This needs neither Titchmarsh's theorem nor the monotonicity of λ_0 nor the number c′; Lemma 8.1 and one reference disappear. Complete text: Appendix B.

## 3. Comparison with the blind reconstruction (md5 1330a38881f0b55b6907f19220431808)

**It is the same certificate, found independently.** With O = b̄, V = λ·(conjugate of b_∞), E = λ·(conjugate of b_t) on ℝ one has m − 1_I = D and κ_0 = Φ (up to conjugation), and τ is the map m of the paper. This is a strong confirmation of Sections 2 to 6. The differences:

| Point | Paper 1.0 | Blind reconstruction | Better |
|---|---|---|---|
| statement | identity for f_1, f_2 | inequality ∫_Σ(A+Re H) ≤ λ∫A for all A ≥ 0 with spectrum in [−c,c] and H ∈ H¹, \|H\| ≤ A | blind: more general |
| D ≥ 1−λ on I | Wronskians of (R,X), (S,X); function W; Cauchy–Schwarz; about one page | one function V = λR−(1−λ)S; maximum principle on the imaginary axis; one Wronskian | **blind: shorter by a quarter, only sign arguments** |
| D > 0 off I | \|b_t\| < \|b_∞\|, because y−y′ has one sign; three lines | sign of a Cauchy integral of k | paper |
| integrals that vanish | Lemma 6.1 (bounded H, logarithmic bounds) | factors g_n and the Smirnov class | paper: more elementary |
| identity with a square | yes; needed for Theorem 1.2 | can be read off, not stated | paper |
| Theorem 1.2 | yes | not treated | – |

**Answer to the question.** Neither proof is simpler as a whole, but each has a simpler part. The paper should not print a second proof. It should (i) take over the positivity argument inside I (Appendix A) and (ii) state the more general inequality as a remark (Appendix C). According to INTEGRATION_BRIEF.md the shorter proof of the blind reader is to be used, and AUDIT.md should say that this argument and Theorem A are his.

I tested (i) and (ii) numerically: the differential equation of L, L > 0, V > 0 and 2πL′(0) = V′(0) for |I||J| = 0.3, 1, 2.5, 4; and 1500 random Σ (1 to 4 intervals) with f̂_2 multiplied by Blaschke products of degree 0 to 4 and delays: largest value of ‖·‖² − λ_0 is 4·10⁻¹⁵.

## 4. Proposals of the writer for version 1.1 (no error found in version 1.0)

**Credit (should be done).**
P1. *Lemma 2.1, the map m.* The paper credits Boole and Letac only. The quotient B/A of Lemma 2.1 and the sums of the roots of B = τA are the tools of E. M. Stein and G. Weiss, J. Math. Mech. 8 (1959), 263–284, Lemma 3 (p. 268, read in an extract), and L. Colzani, E. Laeng and L. Monzón, J. Math. Anal. Appl. 363 (2010), 225–229 (abstract read), prove their theorem with "a rational change of variable of the type used by George Boole". The blind reader pointed to Stein and Weiss. Add after "We shall not use it." at the end of Section 2:
```latex
The quotient $B/A$ and the roots of the equations $B=\tau A$ are the tools of Stein and Weiss \cite[Lemma~3]{SW} in their theorem that the distribution function of the Hilbert transform of $\one_\Sigma$ depends only on $\abs\Sigma$. Colzani, Laeng and Monz\'on \cite{CLM} proved this theorem with a rational change of variable of Boole's type.
```
```latex
\bibitem{CLM} L.~Colzani, E.~Laeng, L.~Monz\'on, \emph{Variations on a theme of Boole and Stein--Weiss}, J.\ Math.\ Anal.\ Appl.\ \textbf{363} (2010), no.~1, 225--229, doi:10.1016/j.jmaa.2009.08.017.
\bibitem{SW} E.~M.~Stein, G.~Weiss, \emph{An extension of a theorem of Marcinkiewicz and some of its applications}, J.\ Math.\ Mech.\ \textbf{8} (1959), 263--284, doi:10.1512/iumj.1959.8.58019.
```
P2. *Section 1.2, Zelent.* Add: `Theorem~\ref{t:eq} contains a complete proof of it.`

**Simplifications (recommended).**
P3. Section 5, "Inside I": the argument of the blind reader (Appendix A). P4. Section 8: the shorter last step (Appendix B); Lemma 8.1 and the reference to Titchmarsh are deleted. P5. A remark with the more general inequality (Appendix C), after the proof of Theorem 1.1.

**Cosmetic.**
P6. The letter P is used for projections and for the set of end points. Write $\mathcal P$ for the set in Lemma 2.1 and Section 6.

All changes except P6 were put into a trial copy: it compiles without warnings, 9 pages.

## 5. Sheet

The fourth item and its proof agree with the paper; Theorem 1.2 is not on the sheet, which is right as long as it has no second reader. The status word "verified" is now correct for Theorem M2. No correction is necessary. If P3 is accepted, the last part of Step 3 on the sheet can be shortened in the same way.

## 6. What is still needed

1. **An independent paper audit no. 2**, by a reader who had no part in N131. The blind reader has read the statements of Theorem 1.1, but not the paper; I am the writer. The first point is Theorem 1.2 (Section 8), which nobody except me has read, in version 1.0 or in the new form of Appendix B.
2. A decision on P1 to P6. It is best to make version 1.1 before the new reader starts, so that he reads the final text.
3. `STATUS.md` must not count this report as a paper audit.

Self-check finished 23:02 PT. Nothing in the paper, the sheet or the repository was changed; no git writes.

## Appendix A. Section 5: text from "Inside I" to the end of the proof of Proposition 5.1 (P3)

```latex
\emph{Inside $I$.} On $(-\beta,\beta)$ let $R=-\im b_t$ and $V=\lambda R-(1-\lambda)S$. By Lemma~\ref{l:b}(iii), $b_t=\frac{1-\lambda}\lambda X-iR$, so $\re(\bar bb_t)=\frac{1-\lambda}\lambda X^2+RS$, and
\begin{equation}\label{Din}
D-(1-\lambda)=\lambda-1+\frac{2(1-\lambda)X^2+2\lambda RS}{\abs b^2}-(1-\lambda)=\frac{2SV}{\abs b^2},
\end{equation}
because $\abs b^2=X^2+S^2$. As $\psi$ is real, $b(-y)=\overline{b(y)}$ and $b_t(-y)=\overline{b_t(y)}$. Hence $D$ is even, $R$, $S$ and $V$ are odd, and $D(0)=1-\lambda$. Since $S>0$ on $(0,\beta)$, it remains to show that $V>0$ on $(0,\beta)$.

\emph{Step 1: the differential equation.} For $u(t,y)=e(-ty)$ one checks that
\[
\partial_y\bigl((\beta^2-y^2)\partial_yu\bigr)-4\pi^2c^2y^2u=\partial_t\bigl((c^2-t^2)\partial_tu\bigr)-\omega^2t^2u ;
\]
both sides are equal to $4\pi ity\,u-4\pi^2(\beta^2t^2+c^2y^2-t^2y^2)u$. We multiply by $\psi(t)$, integrate over $t\in(0,c)$, and integrate by parts twice on the right side. The boundary terms at $t=c$ vanish. At $t=0$ we use $\psi'(0)=0$ and $\partial_tu(0,y)=-2\pi iy$. With $\mathcal Qu=((\beta^2-y^2)u')'+(\omega^2M-4\pi^2c^2y^2)u$ and Lemma~\ref{l:prol}(a) this gives
\begin{equation}\label{odeb}
\mathcal Qb=2\pi ic^2\psi(0)y ,\qquad\text{in particular}\quad\mathcal QX=0\ \text{ on }\R .
\end{equation}
If we integrate over $t\in(c,\infty)$ instead, for $y\in\C_-$, there are no boundary terms: $c^2-t^2$ vanishes at $c$, the functions $\psi,\psi'$ are bounded on $\R$, and $e(-ty)$ decays exponentially as $t\to\infty$. So $\mathcal Qb_t=0$ in $\C_-$, and by Lemma~\ref{l:bt} also on $(-\beta,\beta)$. Therefore the function $h=(1-\lambda)b-\lambda b_t$ satisfies
\begin{equation}\label{odeh}
\mathcal Qh=2\pi i(1-\lambda)c^2\psi(0)y\quad\text{in $\C_-$ and on }(-\beta,\beta),\qquad h=iV\ \text{ on }(-\beta,\beta).
\end{equation}

\emph{Step 2: $V'(0)>0$.} For $s\ge0$ let $L(s)=h(-is/2\pi)$. So $L(s)=(1-\lambda)\int_0^c\psi(t)e^{-st}dt-\lambda\int_c^\infty\psi(t)e^{-st}dt$ for $s>0$. The function $L$ is real and smooth on $[0,\infty)$, $L(0)=iV(0)=0$, $L(s)\to0$ as $s\to\infty$, and $L'(0)=V'(0)/2\pi$. In the variable $s$ the equation \eqref{odeh} is
\begin{equation}\label{odeL}
-\bigl((\omega^2+s^2)L'\bigr)'+(\omega^2M+c^2s^2)L=(1-\lambda)c^2\psi(0)\,s\qquad(s\ge0).
\end{equation}
If $L$ had a negative value, it would have a negative minimum at some $s_0>0$. There $L'(s_0)=0$ and $L''(s_0)\ge0$, so the left side of \eqref{odeL} would be negative, but the right side is positive. Hence $L\ge0$ and $L'(0)\ge0$. Suppose that $L'(0)=0$. Then \eqref{odeL} gives $L''(0)=0$, and its derivative at $0$ gives $-\omega^2L'''(0)=(1-\lambda)c^2\psi(0)>0$. So $L(s)<0$ for small $s>0$, a contradiction. Hence $L'(0)>0$.

\emph{Step 3: the interval $(0,\beta)$.} We have $X=\frac12\Psi>0$ on $[0,\beta)$. Let $G=(\beta^2-y^2)(V'X-VX')$. By \eqref{odeb} and \eqref{odeh} $G'=X\mathcal QV-V\mathcal QX=2\pi(1-\lambda)c^2\psi(0)yX>0$ on $(0,\beta)$, and $G(0)=\beta^2V'(0)X(0)>0$. So $G>0$ and $(V/X)'=G/((\beta^2-y^2)X^2)>0$ on $[0,\beta)$. Since $V(0)=0$, we get $V>0$ on $(0,\beta)$.
\end{proof}
```

## Appendix B. Complete new Section 8 (P4)

```latex
\section{Equality}\label{s:eq}

\begin{proof}[Proof of Theorem~\textup{\ref{t:eq}}]
If $\Sigma$ is an interval and $E$ is an interval of length $2c$, equality holds by the definition of $\lambda_0$. Conversely, let $\norm{P_\Sigma P_E}^2=\lambda:=\lambda_0(2c\abs\Sigma)$ and $\abs\Sigma=2\beta$. The operator $P_\Sigma P_E$ is compact, so there is $f\in L^2(E)$ with $\norm f_2=1$ and $\int_\Sigma\abs{\hat f}^2=\lambda$. Let $E^\circ=[x_1-c,x_1]\cup[x_2,x_2+c]$. Then $E\subset E^\circ$, up to a null set, and $\norm{P_\Sigma P_{E^\circ}}^2\le\lambda$ by Theorem~\ref{t:main}. So the maximum of $\int_\Sigma\abs{\hat g}^2$ over all $g\in L^2(E^\circ)$ with $\norm g_2=1$ is $\lambda$, and it is attained at $f$.

\emph{Step 1: $\Sigma$ is a finite union of bounded intervals, up to a null set.} The set $E$ is bounded, so $\hat f$ is the restriction of an entire function, and $\hat f(\xi)\to0$ as $\xi\to\pm\infty$ on $\R$. By Theorem~\ref{t:main}, $\int_{\Sigma'}\abs{\hat f}^2\le\lambda=\int_\Sigma\abs{\hat f}^2$ for every measurable $\Sigma'$ with $\abs{\Sigma'}=\abs\Sigma$. Hence there is a number $\tau\ge0$ with $\abs{\hat f}^2\ge\tau$ almost everywhere on $\Sigma$ and $\abs{\hat f}^2\le\tau$ almost everywhere on $\R\setminus\Sigma$. Here $\tau>0$, since $\hat f$ has only countably many zeros and $\abs{\R\setminus\Sigma}>0$. The function $\abs{\hat f}^2$ is real-analytic on $\R$, it is not constant, and it tends to $0$ at $\pm\infty$. So $\{\abs{\hat f}^2=\tau\}$ is a finite set, and up to null sets $\Sigma=\{\abs{\hat f}^2>\tau\}$ is a finite union of bounded intervals. We may assume that $\Sigma$ has the form in Lemma~\ref{l:boole}.

\emph{Step 2: $E=E^\circ$, up to a null set.} By the choice of $f$ we have $P_{E^\circ}P_\Sigma P_{E^\circ}f=\lambda f$. So on $E^\circ$ the function $f$ is equal to
\[
F(x)=\frac1\lambda\int_\Sigma\hat f(\xi)e(x\xi)\,d\xi ,
\]
which is an entire function of $x$, since $\Sigma$ is bounded. As $F\not\equiv0$, we have $f\ne0$ almost everywhere on $E^\circ$. But $f=0$ outside $E$. So $E^\circ\setminus E$ is a null set.

\emph{Step 3: $\Sigma$ is an interval.} Let $f_i=f\one_{E_i}$. By \eqref{lamlam} the left side of \eqref{ident} is $0$, and $D(m)>0$ outside a finite set by Proposition~\ref{p:pos}. So
\begin{equation}\label{eqcase}
\hat f_1=\theta(m)\hat f_2\quad\text{almost everywhere on }\R .
\end{equation}
Since $\abs\theta=1$ and $f\ne0$, neither of the entire functions $\hat f_1,\hat f_2$ vanishes identically. The quotient $Q=\hat f_1/\hat f_2$ is meromorphic in $\C$, and $\abs Q=1$ almost everywhere on $\R$. So $Q$ has no poles on $\R$ and is continuous there. Suppose that $N\ge2$, and let $\mu$ be a pole of $m$. If $\xi$ increases to $\mu$, then $m(\xi)$ increases continuously to $+\infty$ and $\theta(m(\xi))=Q(\xi)\to Q(\mu)$. So $\theta(y)$ has a limit as $y\to+\infty$. On the other hand, let $w(y)=2\pi iy\,b(y)$. By \eqref{parts} and the Riemann--Lebesgue lemma $w(y)=\psi(0)-\psi(c)e(-cy)+o(1)$, and $\theta=\bar b/b=-\bar w/w$. For $cy\in\mathbb Z$, $y\to\infty$, we get $\theta(y)\to-1$. For $cy\in\frac14+\mathbb Z$ we get
\[
\theta(y)\to-\frac{\psi(0)-i\psi(c)}{\psi(0)+i\psi(c)}\ne-1,
\]
since $\psi(0),\psi(c)>0$. This is a contradiction. So $N=1$, $\Sigma$ is an interval, and $m(\xi)=\xi+d$.

\emph{Step 4: $x_1=x_2$.} By \eqref{eqcase} $\hat f_1(\xi)\,b(\xi+d)=\hat f_2(\xi)\,b^\sharp(\xi+d)$ on $\R$. Both sides are entire functions, so this is true for $\xi=-i\eta$ with $\eta>0$. We let $\eta\to\infty$. If $g\not\equiv0$ is real-analytic on an interval $[u,v]$ and $k$ is the order of its zero at $u$, then
\[
\int_u^vg(x)e^{-2\pi\eta x}\,dx=e^{-2\pi\eta u}\,\eta^{-k-1}\,(C+o(1)),\qquad C=\frac{g^{(k)}(u)}{(2\pi)^{k+1}}\ne0 .
\]
All four functions in the equation have this form at $\xi=-i\eta$: $\hat f_1$ and $\hat f_2$ with $g=F$ on $[x_1-c,x_1]$ and on $[x_2,x_2+c]$, by Step~2; $b(d-i\eta)$ with $g(t)=\psi(t)e(-dt)$ on $[0,c]$; and $b^\sharp(d-i\eta)$ with the same $g$ on $[-c,0]$, since $\psi$ is even. We compare the exponential factors and get $x_1-c=x_2-c$. So $x_1=x_2$, and $E$ is the interval $[x_1-c,x_1+c]$, up to a null set.

The last sentence of the theorem follows, since a union of two intervals at a positive distance is not an interval up to null sets.
\end{proof}
```

## Appendix C. New remark after the proof of Theorem 1.1 (P5)

```latex
\begin{remark}\label{r:general}
The proof gives a more general inequality. Let $A\in L^1(\R)$, $A\ge0$, with $\int_\R A(\xi)e(x\xi)\,d\xi=0$ for $\abs x>c$, and let $H\in H^1(\C_-)$ with $\abs H\le A$ almost everywhere on $\R$. If $\Sigma$ is a finite union of bounded intervals, then
\begin{equation}\label{general}
\lambda\int_\R A\,d\xi-\int_\Sigma(A+\re H)\,d\xi=\int_\R D(m)\bigl(A-\re(\theta(m)H)\bigr)\,d\xi\ge0 .
\end{equation}
Indeed, $A$ is bounded, since its spectrum is compact, and $e(-c\xi)A$ is a bounded function in $H^1(\C_-)$. We apply Lemma~\ref{l:H1} to $q_1$ and $e(-c\xi)A$, and to $q_2$ and $H$; the rest is as in the proof of Proposition~\ref{p:ident}. By \eqref{lamlam} and by approximation, as in the last proof, $\int_\Sigma(A+\re H)\le\lambda_0(2c\abs\Sigma)\int_\R A$ for all measurable $\Sigma$ with $0<\abs\Sigma<\infty$. Theorem~\ref{t:main} is the case $A=\abs{\hat f_1}^2+\abs{\hat f_2}^2$, $H=2\hat f_2\overline{\hat f_1}$. So in Theorem~\ref{t:main} one may multiply $\hat f_2$ by any inner function of $\C_-$. The distance of the two intervals corresponds to the inner function $e(-(x_2-x_1)\xi)$.
\end{remark}
```
