Curated by Paata Ivanisvili

# Hostile audit of `constructor_A4.md` (N225, Question 2: all spectral measures, all levels, cubes and balls)

22 December 2026, 06:24–06:59 PT. Audited file: `constructor_A4.md`, md5 eaba58f513f85c605dfb86549cedea7a (frozen, 06:22 PT). Also opened: `MAIN_READY_A4.txt`, `blind_statements_A4.md` (its claims agree with the file), `constructor_A3.md`, `audit_hostile_A3.md`, `second_reading_E1.md`, `AUDIT.md`, `code_A4/`, the sheet N225. No other `blind_*` file was opened. References as in the audited file: [I], [II], [III], [IIIa], [BMM25], [MM25], [EF16]. $m\ge2$ is the dimension.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Lemmas 1.1–1.6 | VALID |
| Theorem 15 (two leading chaoses, every level; central limit theorem) | VALID |
| Proposition 16 (mean density, $\nu'=-c$ almost everywhere) | VALID |
| Corollary 17 (Theorem C of the sheet, balls and without (O)) | VALID, given the verified Section 4 of [III] and Theorem B of the sheet |
| Corollary 18 (regularly varying covariance) | VALID |
| Corollary 19 (surfaces; isotropic waves in every dimension) | VALID |
| Theorem 20 (two isotropic waves, nodal components) and Lemma 7.1 | VALID |
| Lemmas 8.1, 8.2, Theorem 21 (two arms) | VALID |
| Lemmas 9.1, 9.2, Theorem 22(a)–(e) | VALID |
| Proposed text for the sheet (Section 14) | VALID WITH FIXES F1–F4 (Section 7; wording only) |
| Section 10 (numerics) | evidence only; the test that the author calls not conclusive was repeated with ten times more samples and agrees with the theorem (Section 5, T4, T5) |

**No fix is required in a proof.** Novelty: new as far as I can tell (Section 8). **Question 2 of the source** (Section 9): the guess of the volume order is settled, in both directions. It is true for all fields with a bounded spectral density (always in the sense of Theorem C: $C^3$ paths and $\sum_{z\in\mathbb Z^m}\sup_{z+[0,1]^m}\rho<\infty$) and false under the assumptions of Theorem 1 of the lecture notes, also for isotropic fields and also for isotropic fields with a smooth positive spectral density off the origin. The task "find the asymptotics" is solved for large classes, but not in the case where the leading terms vanish; this case contains the isotropic monochromatic wave at the nodal level. **N225 stays partial.**

## 2. What depends on what

- Theorem 15, Proposition 16, Corollaries 18, 19, Theorem 20 use only Section 1, textbook facts, and the effect of one critical point ([BMM25, Lemmas 1, 2] for boxes; for balls the description in the proof of Lemma 1.3, which is complete).
- Theorem 21 uses Lemma 8.2 and the second moment of the number of critical points on faces. Theorem 22 uses Theorem 21, Lemma 1.4 and Section 1. Only the lower bound in Theorem 22(e) uses Theorem B of the sheet. Corollary 17 uses [III, Section 4] and Theorem B.
- Nothing depends on [I], [II] or on a file that is under check.

## 3. The points of attack

**3.1 Is the count smooth enough for chaos expansions?** Yes. $N_R$ is only in $L^2$. All derivatives are taken of $S=P_sN_R$, $s<1$, which is in $\mathbb D^{1,2}$. $DS=s\,\mathcal I[\theta_s]$ is identified along Cameron–Martin directions with the Kac–Rice formula with marks. I checked the counting of equations for each kind of event: two events at one time ($k+k'+2$ equations, $k+k'+1$ variables, for distinct points, in the same or in different strata); events at the end times; an event at a time when $f_u=\ell$ at a vertex; a point of a stratum that is critical along a higher stratum. At an event the Jacobian is $\pm sh(x)\det\nabla_x^2A_u(x)$. The passage back from $S$ to $N_R$ is exact for each chaos ($J_qS=s^qJ_qN_R$), and in the sum over $q\ge3$ it costs $2\delta(s)B(R)R^m$, $\delta(s)\to0$. The order of the limits is $R\to\infty$, $b\to\infty$, $\varepsilon\to0$, $s\to1$; it is correct.

**3.2 The Bessel constant.** $B(R)$ enters through the duality $\|\mathcal I[\phi]\|^2\le CB(R)\sum_a(\int_{Q_a}|\phi|)^2$, through $\int_{[-R,R]^m}\sup_{|w|\le b}|K(u+w)|^2du\le C_bB(R)$ and through the norm of $T$. All three are proved correctly. In (a) the points $q_p$ may leave the translate that contains $p$; they can be divided into $C$ families with mutual distances $\ge1$, so nothing changes. Lemma 1.1(e): the frequencies of $|T_c|^2$ lie in $[-R,R]^m$ and $\hat w=1$ on $|y|_\infty\le3$; correct, also for large $\zeta$.

**3.3 Lemma 1.4(a).** The determinant: $k+1$ canonical correlations, and Courant–Fischer on the $k$-dimensional space of the variables $w\cdot\nabla_yF(y)$ on the stratum of the *smaller* dimension; correct also for two orthogonal edges, because the conditional variance is bounded below by the one given the full gradient. The conditional means: $\mathsf q=\ell^2/v_t$ is correct. *The claim $v_t\ge c'$:* I went through the compactness argument. If the coefficients are bounded, each of the three cases ($t<1$; $t=1,u\ne0$; $t=1,u=0$) contradicts (A). If they are not bounded, then $1-t_j=o((|a_j|+|d_j|)^{-2})$, so replacing $t_j$ by $1$ changes the combination by $o(1)$, $u_j\to0$, and the three divided differences converge to $\nabla F(0)$, $\partial_v\nabla F(0)$, $-\frac1{12}\partial_v^3F(0)$ (trapezoidal rule; the constant is right). Test T3.

**3.4 The jump at infinity (Lemmas 1.2, 1.5).** The point is that only components contained in a bounded domain are counted. If a saddle joins two unbounded components, the jump is $0$; no uniqueness statement is hidden here. Correct.

**3.5 Theorem 20.** See 3.6 and T1. *Is the constant non-zero for a set of positive measure of ratios?* Yes: $\nu$ is continuous on $[0,1]$ (Lemma 7.1(b); $\mu_s$ satisfies (A) also at the end points) and locally Lipschitz on $(0,1)$ by (0.4), and $\nu(1)=\lambda^m\nu(0)\ne\nu(0)>0$. So $\nu'$ cannot vanish almost everywhere.

**3.6 What is computed in Theorem 20, and what is only shown to exist.** *Computed:* the exponent $m+1$, the form of the constant, and the double integral; for discs in the plane $R^{-3}\iint(K_1^2+K_\lambda^2)\to\frac{16}3(1+\frac1\lambda)$, so $\operatorname{Var}N_R\sim\frac{32}3(1+\frac1\lambda)s^2(1-s)^2\nu'(s)^2R^3$. *Not computed:* $\nu'(s)$, the derivative of the Nazarov–Sodin constant. *Only shown to exist:* the values $s$ with $\nu'(s)\ne0$, as a set of positive measure; no single $s$ is exhibited by the proof. (In the simulations $s=0.2$ is one, for $\lambda=4$ and for $\lambda=2.5$.) The words "with an explicit constant" should be read in this sense (F2).

**3.7 Theorem 21.** The counting argument is correct and short. When the level decreases, the number $J$ of the components of $\{f>u\}\cap\mathfrak B$ that meet $\partial\mathfrak B$ increases at most by one at a local maximum of $f|_{\partial\mathfrak B}$, does not increase at any other critical value, and decreases at least by one at a point of $\mathcal T$. From $J=0$ for large $u$ and $J\ge0$ the claim follows. In the theorem the arms of length $\varrho$ of $x\in\operatorname{int}\mathfrak B$, $\operatorname{diam}\mathfrak B=\varrho$, leave $\mathfrak B$, and different components in $\bar B(x,\varrho)$ are different in $\mathfrak B$; both directions are right. The second moment is that of $C\varrho^{m-1}$ critical-point counts on unit faces. For the second moment on unit faces [EF16] is not needed, see R5. Test T2 (also in dimension 3).

**3.8 Lemma 9.1.** The step that I tried hardest to break. The shift of the level by $\zeta$, $|\zeta|\le w=s'\varrho^{-\alpha/2}$, is absorbed by the independent noise $s'F'$: on $\bar B(x,\varrho)$ the field $A-\zeta$ is $A$ with $F'$ replaced by $F'-\frac\zeta{s'}\psi_*$, and the Cameron–Martin density $D_\zeta$ has $\frac{|\zeta|}{s'}\|\psi_*\|\le C$. So (9.4) holds pointwise in $F$ on $\{D_\zeta\ge R^{-\varepsilon}\}$. On the complement the *conditional* mean of $\frac\zeta{s'}I'(\psi_*)$ given $\mathcal A_x(A)$ is $(\zeta,0)\operatorname{Cov}(U)^{-1}(\ell,0)^T$, which is bounded; so the probability is smaller than every power of $R$ and beats $C_s\le CR^{2(m+1)}$. The average over $\zeta$ is taken inside the square, then Theorem 21 is applied to $\mathbb E[\mathcal N_B(A)|F]$. The result $(1-t)^{-1}\varrho^{2m-2+\alpha}$ is right.

**3.9 Lemma 9.2.** The realisation of $(A,B)$ by $(\tilde A,\tilde B)$ with the covariance operator $2\mathcal T$ needs only $\|2\mathcal T\|\le1$, which holds for $n\ge C_2(L_1+L_2)$ for every $t\in[0,1]$, $t=1$ included. The coefficient of $K(u)X^\sharp X'^\sharp$ is $2t\cdot s^2=t$. The use of $L^p$ with $p$ close to $1$ is legitimate: $\|\Upsilon_q\|_2\le(p-1)^{-q/2}\|\Upsilon\|_p$, and $C_2$ may depend on $p$.

**3.10 Section 9.5.** Recomputed: $2\kappa+\alpha=2$; the two cases of (9.14); (9.15) and its three vertices $(1,CR),(R,R),(1,1)$; the four parts of (v), each $R^m\lambda^{m-2+2\varepsilon}$; the cancellation $t-2t+t=0$ of the terms $K(u)X_i^{\sharp2}$ in (iv). The balls used in (9.3) never have a radius larger than $R$. The factor $(1-t)^{-1}$ is integrated only up to $1-R^{-4}$, and the rest is $O(R^{2m-2})$. The range $\delta<\min(\alpha,2-2\alpha)$ is what the three error terms give. A script that maximises every contribution over all scales finds no violation (`exponents_check.py`; $m\le5$, $\alpha$ in steps of $\frac1{12}$).

**3.11 The non-Gaussian limit.** (b) reduces it to $\int_{\Lambda_R}(F^2-K(0))$; $2\alpha<m$ because $\alpha<1$. A proof that covers balls is in R6. A non-zero element of the second chaos is not Gaussian. There is no conflict with Theorem 15(c): there the two leading terms must have the order $B(R)R^m=R^{2m-\alpha}$, and here they have the order $R^{2m-2\alpha}$.

**3.12 Theorem 22(d).** The constants in (9.2)–(9.10) are uniform in $\epsilon,\tau$: upper bounds for the variances of the derivatives up to order $3$ and lower bounds for covariances come from the summand with the density $\rho_0$, $\|h\|_{\rho_\tau}\le\|h\|_{\rho_0}$, and for the second moments in Theorem 21 see R5. The function $h=K_1(\epsilon\,\cdot)$ has $\|h\|_{\rho_\tau}^2\le K_1(0)/\tau_0$. Correct. The proof exhibits no particular field.

## 4. Other steps that I recomputed

- (0.1): the conditional mean of $(M_bF)(0)$ given $A$ is $s(M_bA)(0)$; for $b=1$ this gives $\int\varphi\,d\mu=\ell c(\ell)$.
- (0.4): the covariance of $\partial_tA_t(x)$ and $A_t(y)$ is $\frac12\int e^{i(x-y)\cdot\xi}d(\mu_1-\mu_0)$; this is the factor $\frac12$. Consistency: for $\mu_1=c\mu_0$ both sides are the derivative of $\nu(\ell/\sigma)$ in $\sigma^2$.
- (0.5): $\varphi^{(0)}=-2s\nu'$, $\varphi^{(1)}=2(1-s)\nu'$, and $\frac12Q_R$ gives $2s^2(1-s)^2\nu'^2$.
- Corollary 19 for the unit circle and discs: $\frac12\cdot\frac1{(2\pi)^2}\cdot\int_{\mathbb R}|2\pi J_1(r)/r|^2dr\cdot2\pi=\frac83$ (numerically $2.6666667$). This is the constant of Theorem A of the sheet.
- (6.1) for cubes: only the coordinates $i\in I$ are used, so slow decay along the axes does no harm; $q(V)<\infty$ for the same reason.
- Theorem 15(c): $\Gamma=\|x\|^2+\frac32\langle x,DY\rangle+\frac12\|DY\|^2$; $\operatorname{Var}\Gamma/\beta_R^2\le C_\varepsilon B(R)/R^m\to0$.
- Lemma 8.1: all cases of $n_+$ for both counts. For level sets, $m\ge3$, $n_+=1$, two different sheets that both reach $\partial B_\varrho$ force $g\in\mathsf T_\varrho$: $C_1$ separates the ball, and the negative side near $0$ touches both sheets. For $m=2$ the arc from $1$ cannot end at $3$, because the sign of $g$ on the two sides of the arc would change.
- (9.1), (9.2): dyadic decomposition; $\int L^{2m}|\hat g(L\xi)|^2\rho^{-1}d\xi\le CL^\alpha\|g\|_{C^n}^2$ for integers $n\ge k+\frac{m-\alpha}2$.

## 5. Tests (evidence only; own code in `code_audit_A4/`)

**T1. Theorem 20(c), independent simulation** (`two_waves_check.py`): plane, $\lambda=2.5$ (the author has $\lambda=4$), Gaussian waves with so many directions that the covariance is that of the isotropic wave on the whole square, the same (self-dual) connectivity for both signs. $D=s(1-s)\nu'(s)$ is measured by differences in $s$. The prediction is: slopes $-D,+D$ on $\int(G_1^2-1)$, $\int(G_\lambda^2-1)$, and $\operatorname{Var}N_R=2D^2\iint(K_1^2+K_\lambda^2)+O(R^2)$.

| $s$ | $R$ | samples | $D$ | slope 1 | slope 2 | $\operatorname{Var}N_R/R^2$ | $2D^2\iint/R^2$ + residual |
|---|---|---|---|---|---|---|---|
| $0.2$ | $60$ | $500$ | $0.0080(1)$ | $-0.0082(4)$ | $0.0082(7)$ | $0.023(1)$ | $0.010+0.011$ |
| $0.2$ | $120$ | $500$ | $0.0080(1)$ | $-0.0076(3)$ | $0.0084(5)$ | $0.033(2)$ | $0.020+0.012$ |
| $0.2$ | $240$ | $200$ | $0.0081(1)$ | $-0.0083(4)$ | $0.0086(6)$ | $0.052(5)$ | $0.042+0.012$ |
| $0.65$ | $120$ | $400$ | $0.0018(1)$ | $-0.0017(5)$ | $0.0014(7)$ | $0.021(2)$ | $0.001+0.021$ |

This confirms (0.5) with its constant.

**T2. Lemma 8.2** (`boundary_maxima_check.py`): 360 random functions in dimension 2 and 108 in dimension 3, no violation. The largest ratio of the two sides is $0.96$, so the lemma is almost sharp.

**T3. $v_t$** (`conditional_variance_waves.py`, 80 digits) for isotropic monochromatic waves, the most degenerate fields that (A) allows, $10^{-5}\le|u|\le1$, $10^{-30}\le1-t\le1$ and $t=1$: the minima are $0.329$ ($m=2$) and $0.439$ ($m=3$).

**T4. Theorem 22(b) at the nodal level, $\alpha=\frac12$, squares** (`strong_correlation_check.py`). At first sight the data in Section 10 of the audited file contradict the theorem. With the function $\varphi$ measured there, the slope of $N_R$ on the squares of the low frequencies at $R=384$ should be about $0.0012$ to $0.0014$; the file has $0.0006(2)$, and $0.0002(2)$ for the full field. Negative values of $\varphi$ at high frequencies, the explanation given there, do not suffice. I repeated the test with ten times more samples and with batch errors:

| $R$ | samples | $\frac12\nu''(0)$, shift $0.3$ | $\frac12\varphi$ at wave length $R$, amplitude $0.3$ | slope, $\lvert\xi\rvert\le0.06$ | slope, $\lvert\xi\rvert>0.06$ | slope, full field | slope on $\int F$ |
|---|---|---|---|---|---|---|---|
| $192$ | $4000$ | $0.00127(6)$ | $0.00075(6)$ | $0.00117(7)$ | $-0.0024(2)$ | $0.00043(7)$ | $0.0001(1)$ |
| $384$ | $2000$ | $0.00103(6)$ | $0.00077(6)$ | $0.00100(7)$ | $-0.0028(2)$ | $0.00061(7)$ | $0.0000(1)$ |

So the slope on the low frequencies is positive, with 14 standard errors, and has the size of $\frac12\nu''(0)$; the two values in the file were low by about two standard errors. In the full field the high frequencies have a weight of 10 to 20 per cent, because the generator drops the lowest mode of the torus.

**T5. (0.1), (0.4) and (9.11) on a torus** (`torus_modes_check.py`; $\alpha=\frac12$, side $384$, 1800 samples; no boundary). By translation invariance the regression coefficient of the count on the square of one mode is exactly $\frac12\varphi(\xi)$. Result: $\frac12\varphi=0.0009(3),\,0.0011(4),\,0.0013(2),\,0.0013(1)$ for the wave lengths $172,192,272,384$, and $\frac12\nu''(0)=0.0018(1)$ (shifts $z\to0$; $0.0015$ for $z=0.3$). So $\varphi(\xi)$ increases towards $\nu''(0)$ as $\xi\to0$, as (9.11) says, but at wave lengths of thirty mean spacings it is still about 25 per cent lower. This explains why the asymptotic regime is hardly visible at the sizes used in the file.

## 6. Remarks of the auditor

**R1. What Theorem 15 says for absolutely continuous measures.** *Let $\mu$ be absolutely continuous and $B(R)\to\infty$. Then $Q_R=o(B(R)R^m)$. So at every level with $c(\ell)=0$, in particular for the nodal set, Theorem 15 gives only $c'R^m\le\operatorname{Var}N_R=o(B(R)R^m)$* (the lower bound is Theorem B of the sheet).
*Proof.* Let $\mu=\rho\,d\xi$ and $\psi_R(\xi)=R^{-m}\int\kappa_R(\xi-\eta)^2\rho(\eta)d\eta\ge0$. By Plancherel's theorem $\int\psi_Rd\xi=(2\pi)^m|W|\mu(\mathbb R^m)$. So $\psi_R/B(R)\to0$ in $L^1(d\xi)$, hence in measure with respect to the finite measure $\varphi^2\rho\,d\xi$; and $\psi_R/B(R)\le C$ by (3.1). By dominated convergence $Q_R/(B(R)R^m)=\int(\psi_R/B(R))\,\varphi^2\rho\,d\xi\to0$. $\square$
The second term matters at the scale $B(R)R^m$ only for the singular part of $\mu$. For the nodal set and unbounded densities the information comes from Theorem 22, not from Theorem 15. This should be said on the sheet (F3).

**R2.** $\varphi$ does not depend on the window, and $q(V)>0$ for both windows. So in Corollary 19 the limit is positive for cubes if and only if it is positive for balls. For the waves $F_a$ in item (13) of the sheet the order $R^3$ in squares follows at once from the lower bound in discs; the argument in Section 11, item 4(i), is not needed.

**R3.** In Theorem 22(d) take $\rho_0$ and $\rho_1$ radial. So there are *isotropic* examples for all $m\ge2$, $0<\alpha<1$.

**R4.** Theorem 22(e) shows that a bounded density is not necessary for a nodal variance of (almost) volume order: for $m=2$, $1\le\alpha<2$ the density is unbounded at $0$, and the variance is between $c'R^2$ and $C_\varepsilon R^{2+\varepsilon}$.

**R5. Second moment of the number of critical points, directly.** For a stationary field with $C^3$ paths on $\mathbb R^k$ the density of $(\nabla F(x),\nabla F(y))$ at $0$ is at most $C|x-y|^{-k}$ for $|x-y|\le1$. Under $\nabla F(x)=\nabla F(y)=0$ all derivatives are centred, with variances not larger than before, and $D^2F(x)v=-|x-y|\int_0^1(1-\tau)\partial_v^2\nabla F(x+\tau(y-x))d\tau$ for $v=(y-x)/|y-x|$. So the conditional mean of $|\det D^2F(x)\det D^2F(y)|$ is at most $C|x-y|^2$, and the second factorial moment in a unit cube is at most $C\int_{|u|\le1}|u|^{2-k}du<\infty$. The constant depends only on lower bounds for the covariances of $(\nabla F(0),\nabla F(u))$, $|u|$ bounded away from $0$, and of $(\nabla F(0),\partial_v\nabla F(0))$, and on upper bounds for the variances up to order $3$. This also gives the uniformity that Theorem 22(d) needs. (I could not open the text of [EF16]; its use is supported by [BMM25, Section 1.2].)

**R6. The limit law in Theorem 22(c), for both windows.** $R^{\alpha-m}\int_{\Lambda_R}(F^2-K(0))$ is, in law, the double Wiener integral of $\kappa_1(\xi+\eta)g_R(\xi)g_R(\eta)$, $g_R(\xi)^2=R^{\alpha-m}\rho(\xi/R)\to c_0|\xi|^{\alpha-m}$, $g_R(\xi)^2\le C|\xi|^{\alpha-m}$. As $\iint|\kappa_1(\xi+\eta)|^2|\xi|^{\alpha-m}|\eta|^{\alpha-m}d\xi d\eta=C\iint_{W^2}|x-y|^{-2\alpha}<\infty$, the kernels converge in $L^2$ by dominated convergence.

## 7. Corrections

*For the sheet text (Section 14); wording only, all required there.*
- **F1.** Theorem D(d): define $K_1$, $K_\lambda$ (the covariances of $G_1$, $G_\lambda$), and write $N(R;F_s)$ for the count in $D_R$, cube or ball.
- **F2.** Theorem D(d): add that $\nu'(s)$ is not computed and that the proof gives a set of positive measure of $s$, but no particular $s$. "Explicit constant" (summary of the file) means: explicit in terms of $\nu'(s)$.
- **F3.** Theorem D(a): add R1.
- **F4.** The sentence after Theorem C on the sheet, "so a condition of this kind is necessary for the volume order that the question expects", should become "so some condition on the spectral measure is necessary"; compare R4.

*Editorial, in the file (not required).* Section 10: replace the explanation of the first test by T4 and T5. Section 11, item 3: the two leading chaoses determine the variance at the scale $B(R)R^m$ only if they do not vanish at this scale (R1). Section 11, item 4(i): R2. Theorem 22(d): R3.

## 8. Literature and novelty

*Opened:* M. Sodin's lecture notes (Theorem 1, Sections 1.2, 1.5, 4.1); [BMM25] (source, version of October 2025: Assumption 1, Lemmas 1–3, 13, Theorems 3, 4, Corollary 2, Section 1.2.1); [MM25] (version 2: abstract, Theorems 1.1, 1.2, 1.4); M. McAuley, arXiv:2601.04002; bibliographic data of [BMM22], [KW18], [DM79], [Ta79], [Al95] by Crossref (correct). The continuity of the mean density in the spectral measure (Lemma 7.1(b)) is known in the plane [KW18]. The quotations in Section 12 of the file are correct.
*Searches (06:35–06:58 PT):* arXiv by title, abstract and author; four web searches (nodal components or component count with variance, long-range dependence, non-central limits, superposition of random waves). Nothing that contains Theorems 15, 20, 21 or 22 was found. Near miss: K. Smutek (arXiv:2402.18219) treats two independent waves of different energies, but counts the common zeros of the two waves, a local functional. For local functionals see also L. Gass, arXiv:2501.07356.
*What supports novelty:* [BMM25, Section 1.2.1] calls the behaviour for regularly varying and for oscillating covariances "expected" and says that it is unclear whether a central limit theorem holds. McAuley (January 2026): for slower decay "precise asymptotics have not been established". The slides of a talk of McAuley (Oxford, March 2026) list as open questions "Chaos expansion for smooth fields?" and "What happens at the critical level?".
*Credit.* The dichotomy of Corollary 18 and Theorem 22 (order $R^{2m-\alpha}$ if $\nu'\ne0$, order $R^{2m-2\alpha}$ and a Hermite limit if $\nu'=0\ne\nu''$) is that of [MM25] for the lattice Gaussian free field at non-critical levels; there $\mu''(0)\ne0$ is open. New here: fields on $\mathbb R^m$, all levels without information from percolation, the existence of nodal examples with $\nu''(0)\ne0$. The file says this.
*Verdict:* **new as far as I can tell**, except the parts of Corollaries 17 and 19 that are on the sheet already.

## 9. What this means for Question 2, and is N225 solved?

*The source* (Sodin, Section 1.5): "Question 2. Find the asymptotics of the variance of $N(R;F)$ as $R\to\infty$. It is likely that under some assumptions, similar to those of Theorem 1, the variance of the random variable $N(R;F)$ also grows as $\operatorname{vol}B(R)$." $N(R;F)$ is the number of nodal components in the open ball. Theorem 1 assumes: ($\rho$1) no atoms; ($\rho$2) $\int|\lambda|^pd\rho<\infty$ for some $p>4$; ($\rho$3) the support is not contained in a hyperplane; and, for a positive limit, ($\rho$4), which holds if the support contains a sphere about $0$ or has interior points.

1. **The guess with the assumptions of Theorem 1 themselves: refuted.** For non-isotropic plane waves this is item (13) of the sheet. New: (i) isotropic fields in every dimension, with the exact order $R^{m+1}$, an asymptotic formula and a central limit theorem (Theorem 20(c)); these fields satisfy ($\rho$1)–($\rho$4) with all moments; (ii) isotropic fields with a spectral density that is smooth and positive off $0$, with the exact order $R^{2m-2\alpha}$, $0<\alpha<1$, and a non-Gaussian limit (Theorem 22(c), (d), R3). So neither isotropy nor absolute continuity is the missing assumption.
2. **The guess with "some assumptions, similar to those of Theorem 1": proved** for all fields with $C^3$ paths and $\sum_{z\in\mathbb Z^m}\sup_{z+[0,1]^m}\rho<\infty$, in balls and cubes: $\operatorname{Var}N(R;F)\sim\sigma^2\operatorname{vol}B(R)$, $\sigma^2>0$, and a central limit theorem (Theorem C; Corollary 17). What replaces the assumptions of Theorem 1 is a bound for the spectral measure at small scales.
3. **"Find the asymptotics".** Now known for the nodal count: the class in 2; measures with a part on a surface on which $\varphi\ne0$; the class $(\mathrm{SC})_\alpha$, $\alpha<1$, if $\nu''(0)\ne0$. For all fields with (A) and $B(R)\to\infty$: $\operatorname{Var}N_R=\frac12Q_R+o(B(R)R^m)$, which is an asymptotic formula if the first term is not of lower order than $B(R)R^m$; for absolutely continuous $\mu$ with unbounded $B(R)$ it is always of lower order (R1).
4. **What is missing.** (a) *The isotropic monochromatic wave at the nodal level.* Here $\varphi=0$, and in the plane the order is only known to lie between $cR$ and $CR^{5/2}$. It is the field to which Section 4 of the lecture notes is devoted; there the prediction $R^2$ of Bogomolny and Schmit is quoted. Question 2 itself does not single it out, but it satisfies all assumptions of Theorem 1, and an answer to "find the asymptotics" that leaves it out is not complete. (b) Other cases in which the leading terms vanish: unbounded densities outside $(\mathrm{SC})_\alpha$, for instance with a singularity at a frequency $\xi_0\ne0$; slowly decaying covariances with $\alpha\ge1$ in dimension $m\ge3$ (upper bounds $R^{2m-2+\varepsilon}$ for $\alpha<2$ and $o(R^{2m-\alpha})$ for $\alpha\ge2$, lower bound $c'R^m$); the asymptotics, not only the exponent, for $1\le\alpha<2$ in the plane; $\nu''(0)=0$. (c) Fields that satisfy ($\rho$1)–($\rho$3) but not (A): paths that are only $C^2$, or $K\not\to0$.
5. **Recommendation.** *N225 stays partial.* For Question 2 the sheet can say: "the expected volume order: settled (true for bounded spectral densities, false under the assumptions of Theorem 1); the asymptotics: found for large classes, open for the random plane wave and in other degenerate cases". Question 5 of the same sheet (no infinite nodal line of the plane wave) is open, so the sheet as a whole cannot be "solved" in any case.

## 10. Accepted wording for the sheet

Theorems D and E as proposed in Section 14 of the file, with F1–F3 and R3. In detail:

- *Theorem D, first lines:* add after (a): "If $\mu$ is absolutely continuous, the second term is $o(B(R)R^d)$; so for the nodal set (a) then only says that the variance is $o(B(R)R^d)$; compare Theorem E."
- *Theorem D(d):* "Let $G_1$, $G_\lambda$ be independent isotropic monochromatic waves in $\R^d$ with wave numbers $1$ and $\lambda\ne1$, $\E G_i^2=1$, and covariances $K_1$, $K_\lambda$; $F_s=\sqrt{1-s}\,G_1+\sqrt s\,G_\lambda$; let $N(R;F_s)$ be the number of nodal components in $D_R$ and $\nu(s)$ their mean number per unit volume. For almost every $s\in(0,1)$ [formula]. Since $\nu(1)=\lambda^d\nu(0)\ne\nu(0)$, $\nu'(s)\ne0$ for a set of $s$ of positive measure (we do not exhibit a particular $s$); for almost all these $s$ the variance has the exact order $R^{d+1}$ and the count is asymptotically normal. All assumptions of Theorem 1 in [Sod16] hold for $F_s$, so they do not imply the volume order, not even for isotropic fields."
- *Theorem E(a), last sentence:* "there are such fields, also isotropic ones, with $\nu_{\mathrm{LS}}''(0)\ne0$, for every $d\ge2$ and every $\alpha\in(0,1)$; for a given field we cannot decide this."
- *Head of the sheet (Question 2):* "The volume order that the question expects is true for all fields with a bounded spectral density (Theorem C gives the precise condition), and false under the assumptions of Theorem 1 of \cite{Sod16}, even for isotropic fields: orders $R^{d+1}$ and $R^{2d-2\alpha}$, $0<\alpha<1$, occur for the nodal set. Open: the asymptotics if the two leading terms vanish, above all for the random plane wave."

*Not acceptable:* "Question 2 is solved"; "the variance is determined for every spectral measure"; any statement that $\nu''(0)\ne0$ or $\nu'(s)\ne0$ for a named field.

*Sentences of the sheet that become outdated:* under "What remains": the items on the waves $F_a$ and on unbounded densities (Section 11, item 4 of the file, with R2); in (19) and there, "for waves in dimension $d\ge3$ we have only the upper bound"; F4; in the audit records, "were checked by one person only" for balls and without the hypothesis (O): there is a second reading (VALID), and Section 1 of the audited file proves these parts again; I checked that proof.

## 11. Files

`code_audit_A4/`: `two_waves_check.py`, `.out` (T1); `boundary_maxima_check.py`, `.out` (T2); `conditional_variance_waves.py`, `.out` (T3); `strong_correlation_check.py`, `sc_192.txt`, `sc_384.txt` (T4); `torus_modes_check.py`, `.out` (T5); `exponents_check.py` (3.10). Evidence only; no step of the audit uses them.
