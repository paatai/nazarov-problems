Curated by Paata Ivanisvili

# Hostile audit B: N109, Bonnesen's uniqueness question in odd dimensions (claimed counterexample)

Audited file: `constructor_A.md`, md5 `8da2001cc291b891cc2573ad4fc3e2e9` (final text, `MAIN_READY.txt` of 01:32 PT). I began with an earlier version (md5 `26fd757adc9717f3f3f0d9590afe06c9`); the differences are clarifications (domain of $k_\pm$, Step 4 of Prop. 4.1, conventions (T1)–(T2), numerics, literature, sheet text), all read and correct. At 02:49 PT a Section 13 (errata) was appended, last changed at 02:52 PT; the present file has md5 `95c1cc6bc182dd4219088fb97a425c9a`, and its first 389 lines are the audited text. Section 13, in this version, is checked in Section 8 below.
Work: Tuesday 22 December 2026, 01:23 PT to 03:10 PT. The first version of this report, with the same verdicts, was saved at 02:48 PT (md5 `398588e3b1134f8bf39c5035ce0f73cf`), before I saw Section 13. Not opened: the `blind_*` files, `audit_hostile_A.md`, `AUDIT.md`, and the programs of the constructor and of the other readers. One exception to report: between 03:06 and 03:09 PT, when I checked citations by a text search in saved outputs, the search also displayed a short excerpt of `audit_hostile_A.md` (parts of its numerics and literature sections) and the log entry for N109. All verdicts had been saved before; nothing below is taken from these texts. All computations below are my own (`code_audit_B/`).

## 1. Verdicts

| claim | verdict | remark |
|---|---|---|
| **Theorem 1** ($d\ge3$, $d\ne4$: two non-congruent bodies of revolution near the ball with equal $M$ and $P$) | **VALID** | every step re-derived; confirmed on explicit nonlinear pairs in $\mathbb R^3$, one of them for the paper's own $K_1$ |
| **Corollary** (odd $d$; Bonnesen's question for $d=3$: uniqueness fails) | **VALID** | matches the question of the sheet word for word; the stronger version with central sections is not claimed |
| **Theorem 2** ($d=3$: $B(a,b)\equiv0$ with $a$ an odd polynomial of degree 9, $b$ smooth, odd, zonal, not linear) | **VALID** | proof re-derived; $b$ computed and tested from the definition of $B$ |
| Lemmas 1.1–1.5, 2.1–2.3, 3.1–3.2, Prop. 4.1, Lemma 5.1, Prop. 5.2 | VALID | details in Section 2 |

Fatal errors: none. Gaps: none. Required fixes: none in the mathematics; one credit (Section 8, F1), which is already made in the errata. Novelty: new as far as I can tell for odd $d$ and for Theorem 2, with one reservation (Section 9).

## 2. Line-by-line check

| item | what I did |
|---|---|
| (1.1), Lemma 1.1 | derived: gradient of the 1-homogeneous extension, $X_H'=q_H$, $p_H'=-yH''$, radii $p_H$ ($d-2$ times) and $q_H$ |
| Lemma 1.2 | derived; the operator $\Theta\mapsto\Theta-\frac{(1-y^2)\Theta'}{(d-1)y}$ is applied to an odd function with $\Theta'(0)=0$, so there is no singularity at $y=0$. For $u\perp e$ projection and section coincide |
| Lemma 1.3 | derived; section areas for $d=3$ compared with a direct integration in $\mathbb R^3$ (radial function in the plane): agreement $10^{-15}$; $d=3,\dots,7$ against translated balls |
| Lemma 1.4 | (1.2)–(1.5) derived; positivity set, extension of $H$ beyond $\lvert y\rvert=1$, uniform integrability for $m<1$, concavity of $V^{1/(d-1)}$: correct. At $x=1$ everything stays smooth because $N_H=(1-y^2)p_H^2$ has simple zeros at $\pm1$ |
| Lemma 1.5 | derived; finite differences for $d=3,\dots,7$: relative error $10^{-9}$ |
| Lemma 2.1 | derived, including the sign for negative arguments in (iii) |
| Lemma 2.2 | both cases re-derived. For $x<\frac18$: $\langle v,e\rangle=s\langle v,u\rangle+\sqrt x\,\langle v,u'\rangle$ with a unit vector $u'\perp u$, so the bound for $\lvert\langle v,e\rangle\rvert$ is right |
| Lemma 2.3 | see Section 4 |
| Lemma 3.1 | derived ($\hat\varkappa_j=\tilde k_j\,\Gamma(j+1+\alpha)/(\Gamma(j+1)\Gamma(\alpha))$ for the Taylor coefficients); identity tested for $\alpha=\frac32,2,\frac52,3,\frac72$ (14 decimals); diagonal value correct |
| Lemma 3.2 | derived, signs included; (3.4) compared with finite differences of the true maximal section function for $d=3,\dots,7$ and $x=0.45,\,0.75,\,0.97,\,1$: agreement to 4–9 digits, limited by the step of the differences. $\nu(1)=1$ and $(L_1+L_2)(1,\cdot)=0$ also numerically (at most $5\cdot10^{-9}$, while $\lvert L_1\rvert$ is up to $126$) |
| Prop. 4.1 | see Section 3 |
| Lemma 5.1, (5.3), Prop. 5.2 | see Section 5 |
| Section 6, non-congruence | see Section 4. The argument with two axes, the sign cases $\pm$ and the use of "$a_\varepsilon'$ not constant" are correct for every $d\ge3$ |
| Section 7 | see Section 6 |

## 3. Section 4 of the paper (functional equation)

*Existence and uniqueness.* With $E=c+g$ the map $g\mapsto\nu^{-1}(g\circ T-\mathbf Lg-F)$ is a contraction in the norm $\sup\lvert g\rvert(1-z)^{-1/2}$, with constant $\max Q<1$. $F(1)=0$ uses exactly $\nu(1)=1$, (A3) and $f(1)=0$. $Q$ is continuous up to $z=1$ with $Q(1)=T'(1)^{1/2}$, by (A3). At $z=y_0$: $L(y_0,\cdot)=0$ on $I$, so $Q(y_0)=1/\nu(y_0)$. Correct.

*Smoothness.* The differentiated equations have the weights $w_k=(T')^k/\nu$. At $y_0$: $w_k=1/\nu(y_0)<1$ for **every** $k$, because $T'(y_0)=1$; at $1$: $w_k=T'(1)^k<1$ for $k\ge1$. This is what the double zero of $T(z)-z$ is needed for: it gives $C^\infty$ instead of finite smoothness. For $k=0$ the weight at $1$ is $1$; the products stay bounded since $\lvert\nu-1\rvert\le C(1-z)$ and orbits tend to $1$ geometrically. The induction ($u_n\to u$, then $u_n'$) is complete.

*Flatness.* Step 5 is correct; $(\mathbf LE)^{(k)}(y_0)$ contains only $E^{(j)}(y_0)$, $j<k$.

*Tame estimate and uniformity.* $T-T_0=(z-y_0)^2(1-z)g$ with $\lVert g\rVert_0\le C\lVert T-T_0\rVert_{C^3}$ gives (4.2) uniformly, hence a uniform number of steps outside $V_0\cup V_1$. The coefficient of $E^{(l)}\circ T$ in $R_k$ is bounded by $C[\mathfrak p]_{k-l+1}$, and $(l,k-l+1)$ lies on the segment from $(k-1,2)$ to $(0,k+1)$; since $\lVert\mathfrak p\rVert_{C^3}$ is bounded, [Ham82, II.2.2.2] gives the claim. No derivative of $f$ is lost, one of $\mathfrak p$.

*Tests* (`t6_functional.py`; $I$ normalized to $[0,1]$, collocation with 195 nodes). With all hypotheses ($\max Q=0.85$): exactly one zero singular value ($2\cdot10^{-15}$, the next $0.30$); a manufactured flat solution is recovered to $10^{-13}$; $-z\log E(z)$ is close to $2\log\nu(0)/T''(0)$; for $f$ not flat, $E(0)=0$ and $E'(0)=f'(0)/(1-\nu(0))$; $\lVert E\rVert_k/\lVert f\rVert_k$ stays bounded for oscillating $f$ (frequency up to 32, $k\le3$).

*Hypotheses violated, one at a time:*

| violated | what happens |
|---|---|
| $\nu(y_0)<1$ | no bounded solution with $E(1)=1$ |
| $T'(y_0)=1.35$ | $E\sim(z-y_0)^{\log\nu(y_0)/\log T'(y_0)}$, only finitely smooth |
| (A3) | the kernel disappears; $E(1)$ is no longer free |
| (A4) | the kernel stays one-dimensional for moderate $L$, but becomes two-dimensional for $L_1+L_2=-58.3\,(1-z)$; so some condition of this kind is needed for uniqueness |

So each hypothesis does what the text says. (A3) is the geometric fact that $M=P$ for $u\perp e$; it is the reason for the free parameter $c$.

## 4. Section 6 of the paper (Nash–Moser)

I compared the quoted statements with the printed text of Hamilton's paper.
* **Theorem III.1.1.1**: $F,G$ tame spaces, $P:U\subset F\to G$ smooth tame, $DP(f)h=k$ uniquely solvable for all $f\in U$ and all $k$, and $VP:U\times G\to F$ smooth tame; then $P$ is locally invertible with smooth tame local inverses. **Theorem II.3.1.1**: for a smooth tame family of linear maps, unique solvability and a continuous tame family of inverses imply that this family is smooth tame. Both are used exactly in this form.
* *Tame spaces.* $\mathcal E$: extension by $0$ to the left and a Seeley extension to the right; the projection back is $f\mapsto(f-S(f|_{[y_0-1,y_0]}))|_I$. Its image is flat at $y_0$ because $S$ matches all derivatives, and the composition is the identity. $\mathcal F$ is the same with the extra condition $f(1)=0$, a direct summand ($f\mapsto f-f(1)\varphi$). This is the idea of [Ham82, II.1.3.8], for one end only. Correct.
* *Is $\mathcal M$ well defined into $\mathcal F$?* Yes. For $\zeta\in U$ and $x\in[\frac18,x_0]$ the critical plane of $K_\zeta$ is that of $K_0$, because $H_\zeta=H_1$ on $[-y_0,y_0]$; so the smooth function $A_{H_\zeta}(x,\tau_\zeta(x))-A_{H_1}(x,\tau_0(x))$ on $[\frac18,1]$ vanishes on $[\frac18,x_0]$ and is flat at $x_0$. The point $x_0$ does not depend on $\zeta$. At $x=1$ both terms are the projection volume for $u\perp e$, equal by Lemma 1.2.
* *Smooth tame.* $\zeta\mapsto H_\zeta\mapsto(y_\pm,A,D)\mapsto\tau\mapsto\mathcal M$ consists of linear operators, composition with smooth functions, compositions $f(b,\varphi(b,\theta))$ and implicit functions with derivative bounded away from $0$. The integrands contain $Q_\pm^{m-1}$ with $Q_\pm$ bounded below. Correct.
* *Inverse in a whole neighbourhood.* For all $\zeta\in U$ the quadruple has the same Taylor series of $T$ at $y_0$ and the same $\nu(y_0)$ as for $\zeta=0$, and $T(1)=1$, $\nu(1)=1$, (A3) hold identically. So $\mathfrak p_\zeta\in\mathfrak P_\delta$ needs only closeness in $C^3$, and Prop. 4.1 applies to all right-hand sides in $\mathcal F\times\mathbb R$. Flat solutions $E$ correspond to $\eta=D^{m+1}E\in\mathcal E$, with a fixed loss of $\lceil m+1\rceil$ derivatives.
* *Continuity of $V$* follows from the bounds and uniqueness, as written.

## 5. Section 5 of the paper

* **(5.1), (5.2)**: re-derived by hand, the cancellations also symbolically (`t10_symbolic.py`); compared with symmetric quotients in $\varepsilon$ for $d=3,5,6,7$: 4–7 digits, as expected for an error $O(\varepsilon^2)$.
* **Exact identity for $d=4$** (not in the paper; an independent test of (3.1)). For $m=1$ the critical $\tau$ is the midpoint of the axial interval, so $r(y_+)=r(-y_-)$ for the parallel radius $r(y)=\sqrt{1-y^2}\,p_H(y)$. Since $r'=-yq_H/\sqrt{1-y^2}$, at every crossing $y_+=y_-=y_0$ one gets $T'(y_0)=q_H(-y_0)/q_H(y_0)=\nu(y_0)$. So for $d=4$ a double zero of $T(z)-z$ forces $\nu(y_0)=1$, for every $K_1$ and not only to first order. My program reproduces $T'(y_0)=\nu(y_0)$ to 8 digits for $d=4$, and gives different numbers for $d=3,5,6,7$. The exclusion of $d=4$ is therefore necessary for this method.
* **$\sigma_d$** in exact rational arithmetic: $\sigma_3=\frac{184}{25575}$; (5.3) is an identity of rational functions of $D$ (symbolic check), and the numerator is as stated. For $d=3$ the factor $w-\frac45$ is needed: $\delta=w^k(w-1)^2$ alone gives $\sigma_3<0$ ($k=1,\dots,4$).
* **Order of choices.** $C_1,C_2,c_*,\sigma_d$ are bounds at $\varepsilon=\mu=\lambda=0$, uniform in $s\in[\frac12,1]$; then $h=1-y_0$ is fixed, then $\varepsilon\to0$. $\mu(\varepsilon),\lambda(\varepsilon)$ come from the implicit function theorem at fixed $s=y_0$; the Jacobian is triangular with entries $\ne0$ since $\delta_*''(1)\neq0$. No circular choice.
* **(A4) for all $z\in[y_0,1)$.** The estimates in the text are correct, including the two ends: at $z=y_0$ the term $n(y_0)\ge2m\sigma_dh$ wins, near $z=1$ the term $\hat X/4\ge c_*h^2/8$ wins against $2C_2\rho^{1/2}h^2$. Numerically (`t3_A4.py`, 21 values of $z$ down to $1-z=10^{-4}h$): to first order in $\varepsilon$, (A4) holds on all of $[y_0,1)$ for $d=3$ already at $y_0=0.9$; for $d=5$ from $1-y_0\le3\cdot10^{-3}$, for $d=6$ from $1-y_0\le10^{-3}$. The ratio of $1-Q$ to $\varepsilon(n+\hat X)$ tends to $\frac12$ at the worst point as $h\to0$, as the proof predicts.
* **Explicit $K_1$** (`t7_explicit.py`). With $(\mu,\lambda)$ solved for an exact double contact, all of (A1)–(A4) hold numerically for the exact objects of the paper's $K_1$ (degree 9), for example:

| $d$ | $y_0$ | $\varepsilon$ | $\nu(y_0)-1$ | $\max T(z)-z$ | $\min(1-Q)$ on the test points |
|---|---|---|---|---|---|
| 3 | 0.8 | 0.4 | $2.6\cdot10^{-3}$ | $1.1\cdot10^{-2}$ | $2.6\cdot10^{-3}$ (at $y_0$) |
| 3 | 0.9 | 0.05 | $1.5\cdot10^{-4}$ | $6.5\cdot10^{-5}$ | $1.5\cdot10^{-4}$ (at $y_0$) |
| 5 | 0.998 | 0.02 | $4.2\cdot10^{-6}$ | $3.6\cdot10^{-10}$ | $2.7\cdot10^{-7}$ |

So for $d=3$ the hypotheses do not need extreme parameters.

## 6. Section 7 of the paper (Theorem 2) as a consistency check

The proof was re-derived: the reduction to $\int_{w_0}^r(\beta(t)-\bar\beta(r))\psi'(t)(r-t)^{-1/2}dt=0$, equation (7.1), $\gamma(w_0)=\sigma_3/(2w_0)>0$, the bound $\int_{w_0}^r\mathsf e\le C\delta\mathsf e$, the Volterra equation for $g$, and flatness of $\Lambda$ at $w_0$. All correct.
`t5_theorem2.py` computes $b$ for $y_0=\frac12$ in another way (collocation of the scalar equation, not (7.1)) and then evaluates $B(a,b)(u)$ **from the definition** on ten circles $C_u$. With 40 000 points per circle $\lvert B(a,b)(u)\rvert\le6\cdot10^{-5}$ where $\int\lvert\partial_ua\,\partial_ub\rvert\approx10$, falling like a high power of the number of points (from $4\cdot10^{-2}$ with 4000 points); for $s=0.83,\ 0.86$ the value is $10^{-11}$ against $1$ and $2.5$. The remaining error is quadrature across the steep start of $b'$ (width $0.002$).

## 7. Does the method prove too much?

**Real pairs in $\mathbb R^3$.** The programs solve $M_{K_\zeta}=M_{K_1}$ by Gauss–Newton collocation, from Lemma 1.3 and the definition of $M$ only; neither the functional equation nor (A4) is used. The double contact at $y_0$ is exact, $\zeta$ is flat at $y_0$.

*(i) The paper's $K_1$* (`t4_pair_paper.py`; $y_0=0.8$, $\varepsilon=0.4$, all hypotheses hold, see Section 5).
* Linear level: with $E(1)=1$ the residual of $D\mathcal M(0)\eta=0$ is $1.8\cdot10^{-6}$, $1.2\cdot10^{-8}$, $2.1\cdot10^{-10}$, $4\cdot10^{-11}$ for $12,19,26,33$ basis functions (size of the rows: $2.5$). The kernel is there.
* Nonlinear level: for $E(1)=5\cdot10^{-8}$ the tangent step (from the solution with half this value) leaves $\max\lvert M_{K_2}-M_{K_1}\rvert=6.7\cdot10^{-13}$ (quadratic error); the iteration brings this to about $2\cdot10^{-14}$, the rounding level. In 25 random directions with a finer quadrature: $2.2\cdot10^{-14}$, against $3\cdot10^{-10}$ if $\zeta$ is changed by 30%. $\max\lvert h_{K_2}-h_{K_1}\rvert=8\cdot10^{-8}$. The change of $q$ is $2\cdot10^{-2}$ near $y_0$, already larger than $\nu(y_0)-1=2.6\cdot10^{-3}$, so this is a numerical solution of $M_{K_2}=M_{K_1}$, not a check of the smallness conditions in the proof ($K_2$ still has positive curvature, $q\ge0.71$). For $E(1)=10^{-7}$ the iteration did not converge (residual about $10^{-12}$ after seven steps). The theorem claims pairs only for small $c$.

*(ii) An example with a larger effect* (`t4_pair.py`, `t8_verify_pair.py`; $H_1=1+0.2\,a$, $\deg a=21$, $y_0=0.65$, $\nu(y_0)=1.00908$). Here (A4) **fails** ($\max Q=1.17$), so this body is not covered by the proof; it shows that (A4) is sufficient, not necessary.
* Linear level: residuals $1.5\cdot10^{-5}$, $1.8\cdot10^{-6}$, $2.4\cdot10^{-7}$, $1.4\cdot10^{-8}$, $2.3\cdot10^{-9}$ for $12,20,28,36,44$ functions (`t4_kernel.py`; the same behaviour for $d=5$, down to $5\cdot10^{-10}$).
* Nonlinear level: for $E(1)=10^{-7}$ the kernel element alone gives $4.5\cdot10^{-12}$, the iteration $5\cdot10^{-15}$; continued to $E(1)=4\cdot10^{-7}$ it gives $7\cdot10^{-15}$, with $\max\lvert h_{K_2}-h_{K_1}\rvert=6.9\cdot10^{-7}$.
* Independent verification: 40 random directions, another quadrature: $5\cdot10^{-15}$; with $\zeta$ changed by 30%: $7\cdot10^{-9}$. Direct integration of the plane sections in space for two directions: $10^{-14}$. The curvature densities differ by an odd function up to $7\cdot10^{-16}$, so the projections agree. $h_{K_2}-h_{K_1}$ is $0$ for $\lvert y\rvert\le0.65$ and about $\mp7\cdot10^{-7}$ at $y=\pm1$; no translation or reflection does this.

**Known uniqueness results; none is contradicted.**

| result | why there is no conflict |
|---|---|
| origin-symmetric bodies are determined by $P_K$ (Aleksandrov) and by $M_K=A_K$ (Funk) | $K_1,K_2$ are not symmetric. For symmetric $K_1$ (even $H_1$) one has $T=\mathrm{id}$, $\nu=1$, $L_1+L_2=0$ (checked) and $D\mathcal M(0)=0$: the method gives nothing |
| uniqueness near the ball if $h_{K_1}-1$, $h_{K_2}-1$ are spherical polynomials of bounded degree (sheet, (ii)); no zero divisors of $B$ among polynomials (sheet, (i)) | $h_{K_2}-h_{K_1}$ and $b$ vanish on a zone, so they are not polynomials |
| partners of a body of revolution are coaxial (sheet, (iii)) | they are |
| no body of revolution except the ball has both $M_K$ and $P_K$ constant (N110) | $M_{K_1}$ is not constant; at the ball $T=\mathrm{id}$ and the method does not start |
| in $\mathbb R^3$, equal areas of $K\cap u^\perp$ and $K\vert u^\perp$ for all $u$ only for the ball (lecture notes of Ryabogin and Zvavitch, 2011, Corollary 7.1) | here $P-M>0$: for $K_1$ of (i), $P-M$ lies between $9\cdot10^{-5}$ and $2.3\cdot10^{-3}$ at all twelve tested $u$ with $0<\langle u,e\rangle<1$, and is $0$ for $u\perp e$ (`t9_special.py`) |
| real-analytic pairs | $K_2$ is not analytic; nothing is claimed |
| $d=2$: $M_K=P_K$ always | the derivative of $M$ carries the factor $2m=d-2$ and vanishes for $d=2$, as it must |
| even $d\ge4$: non-uniqueness, even with equal central sections (Nazarov–Ryabogin–Zvavitch) | same direction as Theorem 1; $d=4$ is not covered by the method (Section 5) |

The number of unknown functions and equations also agrees: one function $\zeta$ of one variable against one equation on $[x_0,1]$; the free parameter comes from the dynamics of $T$, not from a missing equation.

## 8. Fixes and remarks; the errata in Section 13 of the file

* **F1 (credit).** D. Ryabogin, V. Yaskin, *On counterexamples in questions of unique determination of convex bodies*, Proc. Amer. Math. Soc. 141 (2013), 2869–2874, Corollary 2.3: in every dimension there are non-congruent convex bodies with equal **central** sections and equal projections. This belongs next to the open stronger version, and it shows what is new here: maximal sections. **Done** (E3); it should also be on the sheet.
* R1 (optional). The bodies $K_2(c)$ are pairwise non-congruent, not only different. Done (E4).
* R2 (optional). Exact statement for $d=4$ instead of the remark after (5.3). Done (E5).
* R3 (optional). One may add that for $d=3$ the hypotheses hold at moderate parameters, for example $y_0=0.8$, $\varepsilon=0.4$ (numerically).

*Section 13 of the file.* E1: the facts are correct, checked at the sources: Gardner's update of 14 September 2026 lists Problem 8.9(i) as solved, and its report on Problem 8.9 names only the theorem for even $n\ge4$ and says nothing about odd $n$; three of the five organizers are authors of the known results. The conclusion is plausible, but see the reservation in Section 9. E2: correct (Theorem 2 of that paper: even $d\ge4$, with $A_{K_1}\equiv A_{K_2}$). E3: correct. E4: correct, both signs. E5: correct; this is the identity of Section 5 above. E6: correct as far as my computations are concerned.

## 9. Match with the problem and novelty

*Match.* The sheet asks, for odd $d\ge3$, for convex bodies with $M_{K_1}\equiv M_{K_2}$, $P_{K_1}\equiv P_{K_2}$ that are not images of each other under an isometry; reflections are included in "isometry", and the proof excludes them. Theorem 1 answers this for every odd $d$, and also Problem 2 of the survey of Alfonseca, Nazarov, Ryabogin and Yaskin near the ball. Not answered: equality of central sections in addition; Problem 1 of the survey (both functions constant, N110).

*Novelty.* Searched on 22 December 2026: six web searches; arXiv queries on maximal/inner sections, sections and projections, and recent papers of the authors of the even-dimensional theorem; eight works citing that theorem (OpenAlex; the same query for the paper on Klee's problem was refused); Gardner's update; the report of the 2026 Banff workshop. No answer in odd dimensions found. arXiv:2608.29505 (August 2026) describes only the even-dimensional theorem and the result of F1; arXiv:2610.10229 and arXiv:2605.00299 (2026, opened) treat other section functions and do not mention the question; in a MathOverflow thread (question 70391, answer of January 2012) an author of the even-dimensional theorem writes that they are "still stuck with Bonnesen's question" in odd dimensions.

*One sentence points the other way.* The overview of the report of the Banff workshop 26w5574 (April–May 2026) says that the interaction of harmonic analysis and convex geometry "has led to the resolution of numerous long-standing problems, including the Busemann–Petty problem, the Klee and Bonnesen problems, …". The report gives no reference for this, does not mention Bonnesen again, and none of its 20 references concerns the question. But three of its five authors (Ryabogin, Yaskin, Zvavitch) wrote the papers with the known results, so they know the status. I read the sentence as the even-dimensional theorem: that paper says that its Theorem 2 "answers the analogue of the question of Bonnesen in even dimensions", and Gardner's later update credits only even $n\ge4$. This is a reading, not a proof. (My first version mentioned the sentence without the word "resolution"; that was incomplete.) **Recommendation:** before the result is announced as new, ask one of these three authors whether the odd-dimensional case is known to them.

**New as far as I can tell**, with this reservation, for Theorem 1 with odd $d$ and for Theorem 2. For even $d\ge6$ Theorem 1 is weaker than the known theorem, which has equal central sections in addition.

## 10. Wording that I accept for the sheet

> **Theorem.** Let $d\ge3$, $d\ne4$. In every $C^\infty$-neighbourhood of the unit ball of $\mathbb R^d$ there are two convex bodies of revolution $K_1,K_2$ with $C^\infty$ boundaries of positive curvature such that $M_{K_1}\equiv M_{K_2}$ and $P_{K_1}\equiv P_{K_2}$ on $S^{d-1}$, but $K_2$ is not the image of $K_1$ under an isometry. In particular a convex body in $\mathbb R^3$ is in general not determined by the areas of its maximal sections and of its projections; this answers the question of Bonnesen. For even $d$ such pairs were known (Nazarov–Ryabogin–Zvavitch).
>
> *Still open:* for odd $d$, whether $A_{K_1}\equiv A_{K_2}$ is possible in addition (equal central sections and projections alone are possible in every dimension, Ryabogin–Yaskin 2013); pairs with real-analytic boundaries; bodies with constant $M_K$ and $P_K$ (N110).

The rest of the proposed sheet text (Section 12 of the audited file) is correct and does not overclaim.

## 11. Files in `code_audit_B/`

`body.py` (sections of bodies of revolution), `lin.py` ($T,\nu,L_1,L_2$), `profile_lp.py`, `pair.py` (collocation); tests: `t1_geometry.py` (Section 1), `t2_linear.py` (Section 3, (5.1)–(5.3)), `t3_A4.py`, `t7_explicit.py` ((A1)–(A4)), `t4_kernel.py`, `t4_pair.py`, `t4_pair_paper.py`, `t8_verify_pair.py` (kernel and pairs), `t5_theorem2.py`, `t6_functional.py`, `t9_special.py` ($d=4$, symmetric bodies, $P-M$), `t10_symbolic.py`; outputs `*.out`. The numerics are evidence only; the verdicts rest on the derivations.
