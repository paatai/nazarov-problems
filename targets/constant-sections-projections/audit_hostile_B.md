Curated by Paata Ivanisvili

# Hostile audit B: N109, Bonnesen's uniqueness question in odd dimensions (claimed counterexample)

Audited file: `constructor_A.md`, md5 `8da2001cc291b891cc2573ad4fc3e2e9` (final version, `MAIN_READY.txt` of 01:32 PT). Work began with an earlier version, md5 `26fd757adc9717f3f3f0d9590afe06c9`; the difference consists of clarifications only (domain of $k_\pm$, Step 4 of Prop. 4.1, conventions (T1)–(T2), numerics, literature, sheet text), all of them read and correct.
Work: Tuesday 22 December 2026, 01:23 PT to 02:48 (first version) PT. Not opened: the `blind_*` files, `audit_hostile_A.md`, and the programs in `code_A` and in the folders of the other readers. All computations below are my own (`code_audit_B/`).

## 1. Verdicts

| claim | verdict | remark |
|---|---|---|
| **Theorem 1** ($d\ge3$, $d\ne4$: two non-congruent bodies of revolution near the ball with equal $M$ and $P$) | **VALID** | every step re-derived; the mechanism confirmed on an explicit nonlinear pair in $\mathbb R^3$ |
| **Corollary** (odd $d$; Bonnesen's question for $d=3$: uniqueness fails) | **VALID** | matches the question of the sheet word for word; the stronger version with central sections is not claimed |
| **Theorem 2** ($d=3$: $B(a,b)\equiv0$ with $a$ an odd polynomial of degree 9, $b$ smooth, odd, zonal, not linear) | **VALID** | proof re-derived; $b$ computed and tested from the definition of $B$ |
| Lemmas 1.1–1.5, 2.1–2.3, 3.1–3.2, Prop. 4.1, Lemma 5.1, Prop. 5.2 | VALID | details in Section 2 |

Fatal errors: none. Gaps: none. Required fixes: none in the mathematics; one credit for the sheet (Section 8, F1). The other points of Section 8 are optional.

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
| Lemma 3.1 | derived ($\hat\varkappa_j=\tilde k_j\,\Gamma(j+1+\alpha)/(\Gamma(j+1)\Gamma(\alpha))$ for the Taylor coefficients); identity tested for $\alpha=\frac32,2,\frac52,3,\frac72$ to $10^{-14}$; diagonal value correct |
| Lemma 3.2 | derived, signs included; (3.4) compared with finite differences of the true maximal section function for $d=3,\dots,7$ and $x=0.45,\,0.75,\,0.97,\,1$: agreement to 5–8 digits. $\nu(1)=1$ and $(L_1+L_2)(1,\cdot)=0$ also numerically ($10^{-9}$ against $\lvert L_1\rvert\approx100$) |
| Prop. 4.1 | see Section 3 |
| Lemma 5.1, (5.3), Prop. 5.2 | see Section 5 |
| Section 6, non-congruence | see Section 4. The argument with two axes, the sign cases $\pm$ and the use of "$a_\varepsilon'$ not constant" are correct for every $d\ge3$ |
| Section 7 | see Section 6 |

## 3. Section 4 of the paper (functional equation)

*Existence and uniqueness.* With $E=c+g$ the map $g\mapsto\nu^{-1}(g\circ T-\mathbf Lg-F)$ is a contraction in the norm $\sup\lvert g\rvert(1-z)^{-1/2}$, with constant $\max Q<1$. $F(1)=0$ uses exactly $\nu(1)=1$, (A3) and $f(1)=0$. $Q$ is continuous up to $z=1$ with $Q(1)=T'(1)^{1/2}$, by (A3). At $z=y_0$: $L(y_0,\cdot)=0$ on $I$, so $Q(y_0)=1/\nu(y_0)$. Correct.

*Smoothness.* The differentiated equations have the weights $w_k=(T')^k/\nu$. At $y_0$: $w_k=1/\nu(y_0)<1$ for **every** $k$, because $T'(y_0)=1$; at $1$: $w_k=T'(1)^k<1$ for $k\ge1$. This is the only place where the double zero of $T(z)-z$ is needed, and it is what gives $C^\infty$ instead of finite smoothness. For $k=0$ the weight at $1$ is $1$; the products stay bounded since $\lvert\nu-1\rvert\le C(1-z)$ and orbits tend to $1$ geometrically. The induction ($u_n\to u$, then $u_n'$) is complete.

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

* **(5.1), (5.2)**: re-derived by hand; compared with symmetric quotients in $\varepsilon$ for $d=3,5,6,7$: 5–6 digits.
* **Exact identity for $d=4$** (not in the paper; an independent test of (3.1)). For $m=1$ the critical $\tau$ is the midpoint of the axial interval, so $r(y_+)=r(-y_-)$ for the parallel radius $r(y)=\sqrt{1-y^2}\,p_H(y)$. Since $r'=-yq_H/\sqrt{1-y^2}$, at every crossing $y_+=y_-=y_0$ one gets $T'(y_0)=q_H(-y_0)/q_H(y_0)=\nu(y_0)$. So for $d=4$ a double zero of $T(z)-z$ forces $\nu(y_0)=1$, for every $K_1$ and not only to first order. My program reproduces $T'(y_0)=\nu(y_0)$ to 8 digits for $d=4$, and gives different numbers for $d=3,5,6,7$. The exclusion of $d=4$ is therefore necessary for this method.
* **$\sigma_d$** in exact rational arithmetic: $\sigma_3=\frac{184}{25575}$; (5.3) holds for $d=5,\dots,59$. The algebraic identity for the numerator was checked as a polynomial identity. For $d=3$ the factor $w-\frac45$ is needed: $\delta=w^k(w-1)^2$ alone gives $\sigma_3<0$.
* **Order of choices.** $C_1,C_2,c_*,\sigma_d$ are bounds at $\varepsilon=\mu=\lambda=0$, uniform in $s\in[\frac12,1]$; then $h=1-y_0$ is fixed, then $\varepsilon\to0$. $\mu(\varepsilon),\lambda(\varepsilon)$ come from the implicit function theorem at fixed $s=y_0$; the Jacobian is triangular with entries $\ne0$ since $\delta_*''(1)\neq0$. No circular choice.
* **(A4) for all $z\in[y_0,1)$.** The estimates in the text are correct, including the two ends: at $z=y_0$ the term $n(y_0)\ge2m\sigma_dh$ wins, near $z=1$ the term $\hat X/4\ge c_*h^2/8$ wins against $2C_2\rho^{1/2}h^2$. Numerically (`t3_A4.py`, 21 values of $z$ down to $1-z=10^{-4}h$): to first order in $\varepsilon$, (A4) holds on all of $[y_0,1)$ for $d=3$ already at $y_0=0.9$; for $d=5$ from $1-y_0\le3\cdot10^{-3}$, for $d=6$ from $1-y_0\le10^{-3}$. The ratio of $1-Q$ to $\varepsilon(n+\hat X)$ tends to $\frac12$ at the worst point as $h\to0$, as the proof predicts.
* **Explicit $K_1$** (`t7_explicit.py`). For $d=3$, $\varepsilon=0.05$ and $y_0=0.9$ or $0.8$, with $(\mu,\lambda)$ solved for an exact double contact, all of (A1)–(A4) hold numerically for the exact objects: $\nu(y_0)-1=1.5\cdot10^{-4}$ and $3.2\cdot10^{-4}$, $\min(1-Q)=1.5\cdot10^{-4}$ and $3.2\cdot10^{-4}$, attained at $y_0$. The same for $d=5$, $y_0=0.998$, $\varepsilon=0.02$.

## 6. Section 7 of the paper (Theorem 2) as a consistency check

The proof was re-derived: the reduction to $\int_{w_0}^r(\beta(t)-\bar\beta(r))\psi'(t)(r-t)^{-1/2}dt=0$, equation (7.1), $\gamma(w_0)=\sigma_3/(2w_0)>0$, the bound $\int_{w_0}^r\mathsf e\le C\delta\mathsf e$, the Volterra equation for $g$, and flatness of $\Lambda$ at $w_0$. All correct.
`t5_theorem2.py` computes $b$ for $y_0=\frac12$ in another way (collocation of the scalar equation, not (7.1)) and then evaluates $B(a,b)(u)$ **from the definition** on ten circles $C_u$. With 40 000 points per circle $\lvert B(a,b)(u)\rvert\le6\cdot10^{-5}$ where $\int\lvert\partial_ua\,\partial_ub\rvert\approx10$, falling like a high power of the number of points (from $4\cdot10^{-2}$ with 4000 points); for $s=0.83,\ 0.86$ the value is $10^{-11}$ against $1$ and $2.5$. The remaining error is quadrature across the steep start of $b'$ (width $0.002$).

## 7. Does the method prove too much?

**A real pair in $\mathbb R^3$.** `t4_pair.py` solves $M_{K_\zeta}=M_{K_1}$ by Gauss–Newton collocation, from Lemma 1.3 and the definition of $M$ only; neither the functional equation nor (A4) is used. $K_1$: $H_1=1+0.2\,a$, $a$ an odd polynomial of degree 21, exact double contact at $y_0=0.65$, $\nu(y_0)=1.00908$.
* Linear level: with $E(1)=1$ the residual of the kernel equation is $1.5\cdot10^{-5}$, $1.8\cdot10^{-6}$, $2.4\cdot10^{-7}$, $1.4\cdot10^{-8}$, $2.3\cdot10^{-9}$ for $12,20,28,36,44$ basis functions: a genuine kernel.
* Nonlinear level: for $E(1)=4\cdot10^{-7}$ the kernel element alone gives $\max\lvert M_{K_2}-M_{K_1}\rvert=1.5\cdot10^{-11}$ (quadratic error); the iteration brings it to $7\cdot10^{-15}$, while $\max\lvert h_{K_2}-h_{K_1}\rvert=6.9\cdot10^{-7}$.
* Independent verification (`t8_verify_pair.py`): 40 random directions, another quadrature: $5\cdot10^{-15}$; for a $\zeta$ changed by 30% the same quantity is $7\cdot10^{-9}$. Direct integration of the plane sections in space at two directions: $10^{-14}$. The curvature densities differ by an odd function up to $7\cdot10^{-16}$, so the projections agree. $h_{K_2}-h_{K_1}$ is $0$ for $\lvert y\rvert\le0.65$ and about $\mp7\cdot10^{-7}$ at $y=\pm1$; no translation or reflection does this.

**Known uniqueness results; none is contradicted.**

| result | why there is no conflict |
|---|---|
| origin-symmetric bodies are determined by $P_K$ (Aleksandrov) and by $M_K=A_K$ (Funk) | $K_1,K_2$ are not symmetric. For symmetric $K_1$ (even $H_1$) one has $T=\mathrm{id}$, $\nu=1$, $L_1+L_2=0$ (checked) and $D\mathcal M(0)=0$: the method gives nothing |
| uniqueness near the ball if $h_{K_1}-1$, $h_{K_2}-1$ are spherical polynomials of bounded degree (sheet, (ii)); no zero divisors of $B$ among polynomials (sheet, (i)) | $h_{K_2}-h_{K_1}$ and $b$ vanish on a zone, so they are not polynomials |
| partners of a body of revolution are coaxial (sheet, (iii)) | they are |
| no body of revolution except the ball has both $M_K$ and $P_K$ constant (N110) | $M_{K_1}$ is not constant; at the ball $T=\mathrm{id}$ and the method does not start |
| in $\mathbb R^3$, equal areas of $K\cap u^\perp$ and $K\vert u^\perp$ for all $u$ only for the ball (lecture notes of Zvavitch, Theorem 7.1) | here $P-M>0$ for most $u$ |
| real-analytic pairs | $K_2$ is not analytic; nothing is claimed |
| $d=2$: $M_K=P_K$ always | the derivative of $M$ carries the factor $2m=d-2$ and vanishes for $d=2$, as it must |
| even $d\ge4$: non-uniqueness, even with equal central sections (Nazarov–Ryabogin–Zvavitch) | same direction as Theorem 1; $d=4$ is not covered by the method (Section 5) |

The number of unknown functions and equations also agrees: one function $\zeta$ of one variable against one equation on $[x_0,1]$; the free parameter comes from the dynamics of $T$, not from a missing equation.

## 8. Fixes and remarks

* **F1 (credit, for the sheet).** Add D. Ryabogin, V. Yaskin, *On counterexamples in questions of unique determination of convex bodies*, Proc. Amer. Math. Soc. 141 (2013), 2869–2874, Corollary 2.3: in every dimension there are non-congruent convex bodies with equal **central** sections and equal projections. This belongs next to the open stronger version, and it shows what is new here: maximal sections.
* R1 (optional). The bodies $K_2(c)$ are pairwise non-congruent, not only different: if $K_2(c')=gK_2(c)$, then $H_{\zeta_{c'}}(y)=H_{\zeta_c}(\pm y)+by$, and on $[-y_0,y_0]$ both functions are $H_1$; the argument of Section 6 gives $\zeta_{c'}=\zeta_c$.
* R2 (optional). Replace the remark on $d=4$ after (5.3) by the exact identity $T'(y_0)=\nu(y_0)$ (Section 5 above).
* R3 (optional). In Theorem 1 one may add that the construction is not special to very small $1-y_0$: for $d=3$ all hypotheses hold numerically at $y_0=0.9$, $\varepsilon=0.05$.

## 9. Match with the problem and novelty

*Match.* The sheet asks, for odd $d\ge3$, for convex bodies with $M_{K_1}\equiv M_{K_2}$, $P_{K_1}\equiv P_{K_2}$ that are not images of each other under an isometry; reflections are included in "isometry", and the proof excludes them. Theorem 1 answers this for every odd $d$, and also Problem 2 of the survey of Alfonseca, Nazarov, Ryabogin and Yaskin near the ball. Not answered: equality of central sections in addition; Problem 1 of the survey (both functions constant, N110).

*Novelty.* Searches on 22 December 2026 (five web searches, arXiv listing queries on maximal/inner sections and projections, the 2026 paper arXiv:2608.29505 and its account of earlier results, the report of the 2026 Banff workshop, a MathOverflow thread of the authors of the even-dimensional theorem): no answer in odd dimensions found. The 2026 paper describes only the even-dimensional theorem and the result of F1; the workshop report names "the Klee and Bonnesen problems" in an overview, without a reference to an odd-dimensional result; in the MathOverflow thread (question 70391) the authors call Bonnesen's question in odd dimensions open for them. **New as far as I can tell**, for Theorem 1 with odd $d$ and for Theorem 2. For even $d\ge6$ Theorem 1 is weaker than the known theorem, except that $K_1$ can be a polynomial perturbation and the pairs come in families.

## 10. Wording that I accept for the sheet

> **Theorem.** Let $d\ge3$, $d\ne4$. In every $C^\infty$-neighbourhood of the unit ball of $\mathbb R^d$ there are two convex bodies of revolution $K_1,K_2$ with $C^\infty$ boundaries of positive curvature such that $M_{K_1}\equiv M_{K_2}$ and $P_{K_1}\equiv P_{K_2}$ on $S^{d-1}$, but $K_2$ is not the image of $K_1$ under an isometry. In particular a convex body in $\mathbb R^3$ is in general not determined by the areas of its maximal sections and of its projections; this answers the question of Bonnesen. For even $d$ such pairs were known (Nazarov–Ryabogin–Zvavitch).
>
> *Still open:* for odd $d$, whether $A_{K_1}\equiv A_{K_2}$ is possible in addition (equal central sections and projections alone are possible in every dimension, Ryabogin–Yaskin 2013); pairs with real-analytic boundaries; bodies with constant $M_K$ and $P_K$ (N110).

The rest of the proposed sheet text (Section 12 of the audited file) is correct and does not overclaim.

## 11. Files in `code_audit_B/`

`body.py` (sections of bodies of revolution), `lin.py` ($T,\nu,L_1,L_2$), `profile_lp.py` and `pair.py` (collocation), `t1_geometry.py` (Section 1), `t2_linear.py` (Section 3, (5.1)–(5.3)), `t3_A4.py` and `t7_explicit.py` ((A1)–(A4)), `t4_pair.py` and `t8_verify_pair.py` (pair in $\mathbb R^3$), `t5_theorem2.py`, `t6_functional.py`, `t9_special.py` ($d=4$, symmetric bodies); outputs `*.out`. The numerics are evidence only; the verdicts rest on the derivations.
