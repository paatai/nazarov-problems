Curated by Paata Ivanisvili

# Hostile audit A of `nodal-short-components/constructor_A.md` (N088, components of almost minimal length)

Audited file: md5 c7d085e3a0695a366acfe4201561f8f4; statements file: md5 80b337dc31c1cb8df4f7189b2fcbbf72. FINAL VERSION, Tuesday 22 December 2026, 04:21 PT. Of the `blind_*` files of this folder I opened only the statements. "[S, …]" is `targets/nodal-small-components-clt/constructor_A.md`.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1(a): $b_\eta$ exists, $b_\eta<0$ for $0<\eta\le\eta_0$, $b_\eta\le-c\big(\frac{\log(1/\eta)}{\log\log(1/\eta)}\big)^2\nu_\eta(0)$ | **VALID** |
| Theorem 1(b): $N_\eta=\mathbb EN_\eta+b_\eta h_n+R_n$, $\mathbb ER_n^2\le C_\eta n^2$; $\operatorname{Var}N_\eta(f_n)=576\,b_\eta^2n^2\log n+O_\eta(n^2)$ | **VALID** |
| Theorem 1(c): central limit theorem, without a condition | **VALID** |
| Proposition 3.1; Lemmas 4.1–4.3, Proposition 4.4; Lemmas 5.1–5.3; Lemma 6.1, Propositions 6.2–6.4 | **VALID** |
| Remark after Theorem 1 (other cut-offs with Lipschitz constant $\le\eta^{-p}$) | correct |
| 8.2, last sentence, and "first unconditional statement of this kind" (Section 9) | **outdated**, to be corrected (F1) |

Novelty: Theorem 1 is new as far as I can tell. It is **not the first unconditional result**: Proposition N of `targets/nodal-small-components-clt` (components of *diameter* in $(2j,2j+\delta)$, verified on 22 December 2026, 03:02 PT, on the sheet N088) has the same conclusion for another selection. What is new here is the selection by length, a complete proof with a simpler mechanism (all modes are frozen by one positive definite form), and an exact identity for the coefficient.

No fix is needed for validity. One correction of statements about earlier work (F1) and five corrections of wording (E1–E5) are listed in Section 4.

## 1. The sign, recomputed before the proof was read

I first derived the coefficient from the definitions only. Write the field at a critical point as $a_0J_0+\sum_{k\ge2}2\operatorname{Re}(a_ke^{ik\theta})J_k$. The wave $T\cos(y_1+\varphi)$ shifts $a_k$ by $T\cos(\varphi+\frac{k\pi}2)$. Let $s=T\cos\varphi$, $s'=T\sin\varphi$, $R_k=|a_k|^2$, $u=a_0^2$. For uniform independent phases the Cameron–Martin factor has the mean
$$\cosh(sa_0)e^{-s^2/2}\cdot e^{-s'^2}\cdot\prod_{k\text{ even}}I_0(2s\sqrt{R_k})e^{-s^2}\prod_{k\text{ odd}}I_0(2s'\sqrt{R_k})e^{-s'^2}.$$
With $D_e=\sum_{\rm even}(1-R_k)$ and $D_o'=1+\sum_{\rm odd}(1-R_k)$ (the critical point counts as a frozen mode of order $1$) the coefficient of $T^4$, averaged over $\varphi$, is $\frac38(\mathsf a+\mathsf c)+\frac18\mathsf b$ with
$$\mathsf a=\tfrac{u^2-6u+3}{24}-\tfrac{u-1}2D_e+\tfrac12D_e^2-\tfrac14\sum_{\rm even}R_k^2,\qquad\mathsf c=\tfrac12D_o'^2-\tfrac14\sum_{\rm odd}R_k^2,\qquad\mathsf b=-\tfrac{u-1}2D_o'+D_eD_o'.$$
So $b_\eta/\nu_\eta(0)=\langle\mathsf a+\mathsf c+\frac13\mathsf b\rangle$. This is identical, term by term, with (6.2) of the audited file (also checked numerically sample by sample). If exactly the modes $1\le k\le K$ are frozen at $0$ and the others are free, then $a_0^2$ has the $\chi^2$ law with $2K+1$ degrees of freedom, and
$$\frac{3b_\eta}{\nu_\eta(0)}=-(N_e+N_o)^2+2N_o^2-\tfrac52N_e+\tfrac32N_o+\tfrac12$$
with $N_e,N_o$ the numbers of even and odd $k\in[2,K]$: the values are $-3,-2.5,-10,-9.5,-21$ for $K=2,\dots,6$. For $K=1$ the formula gives $+\frac12$; so the sign is not automatic, and it is negative as soon as the mode $k=2$ is frozen. The leading term is $-\frac12K^2$, as in Proposition 6.4.

## 2. Line by line

**Proposition 3.1.** I read [S] again. Its proof uses the functional $\psi_x$ only through boundedness, invariance under isometries and under $u\mapsto tu$, $\int\psi_x=N$, the stability estimate [S, Lemma 4.3] and its version (6.3) for the passage from the sphere to the plane; [S, Proposition 5.1] is stated for general functionals. *Boundedness:* only curves of diameter $<L_0/2$ at distance $<1$ count, so [S, Lemma 4.1] applies. *Stability of the length:* the zero sets of $u_s=F+s(u'-F)$ move along $-(u'-F)\nabla u_s/|\nabla u_s|^2$, which is normal to them, so $\frac{d}{ds}|\gamma_s|=\int\kappa_sV_s$ with the geodesic curvature $|\kappa_s|\le\|\nabla^2u_s\|/|\nabla u_s|\le CQ/\beta$ and $|V_s|\le2\varepsilon/\beta$; $CQ\varepsilon\beta^{-2}=C\varepsilon^{1-1/40-1/2}=C\varepsilon^{19/40}$. The probabilities of (1) and (2) are those of [S]. The condition (3) of [S] is needed only for a sharp cut-off. $L^2$ bound of the remainder, constant $576$, central limit theorem: [S, Sections 5, 7, 8] do not see the functional. In (6.3) lengths change by the factor $1+O(n^{-2})$ in the coordinates $\exp_x$. The hypothesis $\rho>2j$ of [S] is not used. Correct.

**Lemma 4.1.** (a) $|D(\gamma)|\le|\gamma|^2/4\pi<2\pi j^2$ leaves room for one nodal domain only; interior zeros without change of sign are excluded by the mean value property. (b) $Lr\ge A+\pi r^2$ holds for simply connected domains (parallel curves), $LR\ge A+\pi R^2$ by passing to the convex hull. Both radii lie between the roots of $\pi t^2-Lt+A$, and $L^2-4\pi A\le4\pi j\eta+\eta^2$. Width $C\sqrt\eta$. Correct.

**Lemma 4.2.** $\nabla G$ is normal to $\gamma$ and points to one side, since $G$ has one sign in $D(\gamma)$; so the indices of the critical points inside add up to $1$ (for the inward field use $-\nabla G$, the index does not change in even dimension). At a critical point $\det\nabla^2G=\frac14(A_0^2-|A_2|^2)$; density of $\nabla G(0)$ at $0$: $\frac1\pi e^{-T^2w_1^2}$. The number of critical points has a finite mean, which gives integrability and the boundary term $O(R)$. $|\det|\cdot\operatorname{sgn}\det=\det$, so no modulus appears. Correct.

**Lemma 4.3.** Non-degeneracy of $(g(y),\nabla g(y),\nabla g(0))$: from $|(s+it\cdot\xi)|=|t'\cdot\xi|$ on the circle one gets $s=0$, $t'=\pm t$, and then $e^{iy\cdot\xi}=\mp1$, that is $t=0$ or $y=0$. Near $0$ the zero set is kept away by $|a_0|\ge2Qr_0^2$ and $\nabla u(0)=0$. The functional $\mathfrak D$ jumps only if $\gamma_0$ appears with $\chi_\eta=0$, so it is Hölder on the good event. Correct with E2, E3.

**Proposition 4.4.** Differentiation in $T$ is replaced by the Cameron–Martin expansion of finitely many modes; $m=\lceil\log\frac1{|T|}\rceil$ makes the tail $O(T^6\log^3\frac1{|T|})$. The coefficient of $T^2$ vanishes in the limit because $\mathfrak D^{(m')}$ is homogeneous of degree $2$: $\mathbb E\,\mathfrak D^{(m')}(|y|^2-(2m'-1)-2)=0$. I checked the constants $m+\frac12$, $\mathbb E_\varphi w_k^2=\frac12$, and $b_\eta=\frac83\cdot\frac1{24}L_\infty$. Correct with E1.

**Lemma 5.1.** *Step 3 is the key.* $h=u/a_0(p)-J_0$ has mean $0$ on circles about the critical point and $h\ge-J_0(r)$, because $u/a_0(p)>0$ in $D$; so $\int|h|\le4\pi J_0(r)$ and $|\sigma_k|J_k(r)\le2J_0(r)$ for all $k$ at once, with $r=j-C\eta^{1/4}$. *Step 4:* $(\log J_k)'\le k/r$ carries this to $r\le j+1/K_1$ at the cost of a constant for $k\le K_1$; for $k>K_1$ typicality suffices, since $K_1!\gg e^{2K_1}$. The critical point $p$ is unique in $D$, hence it is $0$. Correct. ($K_1=K^3$ gives $e^{-K_1}\ll\eta^C$, because $\log\frac1\eta\sim2K\log K$.)

**Lemma 5.2.** I expanded the length again: $\int\delta=\int\delta_1\partial_rP/J_1(j)+\frac1{2j}\int\delta_1^2$ and $\frac1{2j}\int\delta_1'^2$ give $4\pi\sum(\Lambda_k+\frac{1+k^2}{2j})|d_k|^2=\sum\mu_k|a_k/a_0|^2$. No linear term, since the mean of $\delta_1$ over $\theta$ is $0$. $\mu_1=0$ from $\Lambda_1=-1/j$. $\mu_k>0$ for $k\ge2$ from $j<j'_{2,1}=3.05\ldots$. The values of $\mu_k$ agree with finite differences of exact lengths to 4–5 digits for $k\le8$ (test 1). Correct.

**Lemma 5.3.** The iteration $\eta^{1/2}\to\eta^{0.7}\to(1+\eta^{0.04})\eta'\to(1+\eta^{1/4})\eta'$ works: the error is $K_1^C\mathcal Q^{3/2}$, which is small against $\eta^{5/4}$ once $\mathcal Q\le2\eta$. Correct with E4.

**Lemma 6.1.** (a) degree count $q+2+1+2n'$. (b) truncated exponential laws; for $k=2$ the factor $a_0^2-R_2$ is decreasing. (c) dilation in $R$ with Jacobian $(1-\varepsilon)^{n'}$. (d) $\sum\beta_k\le\frac18$; about $K$ factors of size $e^{-CK\log K}$. Correct.

**Proposition 6.2.** $\mathbf 1\{\mathcal Q\le(1-\varepsilon_1)t\}\le\mathbf 1\{|\gamma_0|\le2\pi j+t\}\le\mathbf 1\{\mathcal Q\le(1+\varepsilon_1)t\}$ for typical $x$. All errors are relative to $\mathsf E\mathfrak D^0_t\ge e^{-CK^2\log K}$, and the atypical set has probability $e^{-K^3}$. $\mathfrak D$ may be negative on atypical $x$; this is covered by the same error term. The limits are in the right order: $T\to0$ for fixed $\eta$ in Proposition 4.4, with $C_\eta\le C\eta^{-C}$, then $m=K_1(\eta)$, then $\eta\to0$. Correct.

**Proposition 6.3.** Expanded again by hand; (6.3) follows from Lemma 6.1(a) with $h=1,a_0^2,\sum R_k$. Correct.

**Proposition 6.4.** The bounds for the free modes, $\mathsf P_t\{a_0^2<1\}\le C4^{-K}$ (substitution $R_k\to4R_k$ for $k\le K$), $\langle a_0^2\rangle=2(K-1)+O(1)$, $\langle a_0^4\rangle\le CK^2$, and the cancellation of $|\mathsf F|$ between $D_e^2+D_o^2$ and $-\frac34\sum R_k^2$ are correct. Result: $\langle\Phi\rangle_t=-(N_e+N_o)^2+2N_o^2+O(K)$ with $N_o=\lfloor\frac{K-1}2\rfloor$.

## 3. The points of attack

1. *Does [S, Theorem 1] carry over to lengths?* Yes, see above.
2. *Kac–Rice with indices, derivatives in $T$, average over $\varphi$.* Correct. Independent test: the direct count in the plane (test 3) uses neither critical points nor modes.
3. *Annulus, quadratic form, size of the error.* Correct. The relative error of $\mathcal Q$ is $O(\sqrt\eta)$ up to powers of $K$; numerically the median of (excess length)$/\mathcal Q$ is $1.13$, $1.08$, $1.03$, $1.01$, $1.003$, $1.0006$ for $\eta=0.6$, $0.3$, $0.1$, $0.03$, $0.01$, $0.001$.
4. *Law of the modes, identity, sign.* Correct; see Section 1 and tests 1, 2.
5. *Order of limits.* Correct; $b_\eta$ is defined for each fixed $\eta$.
6. *Consistency.* (i) Sheet N088: $b_\rho=-(\frac7{48}+o(1))K_D^2\nu_\rho(0)$, $K_D=\frac{\log(1/D)}{\log\log(1/D)}$, for the diameter $2j+D$. For the length the same formula $24b/\nu=-2(V_e^2+2V_eV_o-V_o^2)+\dots$ with $V_e\approx V_o\approx K$ gives $b/\nu\approx-\frac16K^2$, the value found here. The coefficient is smaller for the length because even modes enter the diameter linearly and are frozen earlier. The second check of Proposition N (its Section 6) has the case of the length as a sketch, with the same constant. (ii) `targets/nodal-variance-lower`, Theorem C: $c_\rho n^2\le\operatorname{Var}N_\rho\le C_\rho n^2\log n$; no contradiction. (iii) Nothing follows for all components.

**An addition that the proof gives (A1).** Propositions 6.2 and 6.4 are two-sided: with $\inf_t$ in place of $\sup_t$ the same estimates give the lower bound. So
$$\frac{3b_\eta}{\nu_\eta(0)}=-\tfrac12K(\eta)^2+O(K(\eta)),\qquad b_\eta=-\Big(\frac1{24}+o(1)\Big)\Big(\frac{\log(1/\eta)}{\log\log(1/\eta)}\Big)^2\nu_\eta(0)\quad(\eta\downarrow0).$$

## 4. Corrections

- **F1 (statements about earlier work; needed on the sheet).** Section 1 ("Not claimed … diameter (simulations agree)"), 8.2, last sentence ("for the diameter … $b_\rho\ne0$ remains unproved also for $\rho$ close to $2j$"), and Section 9 ("the first unconditional statement of this kind") must be replaced by a reference to Proposition N (recorded on 22 December 2026, 03:02 PT).
- **E1 (Proposition 4.4).** $:\!X^q_{\varphi,m}\!:$ is not the Wick power with respect to $\mathsf P$, because $2Y_{\varphi,m}$ contains $2w_1^2$ while $\operatorname{Var}X=2Y-2w_1^2$. One has $\sum_q\frac{T^q}{q!}:\!X^q\!:\,=e^{-T^2w_1^2}\sum_q\frac{T^q}{q!}W_q$ with the true Wick powers $W_q$; for example $:\!X^4\!:\,=W_4-12w_1^2W_2+12w_1^4$. So "$\|:\!X^q\!:\|_2=\sqrt{q!}(2Y)^{q/2}$" is not an identity, but the bound $C\|\mathfrak D\|_2(T^2m)^3$ for $q\ge6$ holds, and the differences for $q=2,4$ are still combinations of Wick products whose maximal index is $M$. Nothing else changes.
- **E2 (Lemma 4.3).** The probability of (3) is at most $C\delta^{1/5}r_0^{-C}\le\delta^{1/6}$, not $\delta^{1/5}$.
- **E3 (Lemma 4.3).** Uniqueness of the loop is used at the level $\eta+C\delta^{0.4}$; so $\eta_1$ has to be slightly smaller than the constant of Lemma 4.1.
- **E4 (Lemma 5.3(a)).** The first bound is $\mathcal Q\le C\eta^{1/2}$ instead of $2\eta^{1/2}$.
- **E5 (Proposition 6.2).** $\mathsf E[\mathfrak D_t\Phi]=(\langle\Phi\rangle_t+O(K_1^C\eta^{0.1}))\mathsf E\mathfrak D_t$; the final error $\eta^{1/20}$ is right.

## 5. Numerics (`code_audit_A/`, own programs; evidence only)

**Test 1** (`law_of_modes.py`): the law (6.1), Gibbs sampler with an exact radial move. $3b/\nu$ from (6.2), from Proposition 6.3 and from my formula of Section 1; the three scaling identities (6.3) and the coefficient of $T^2$ are $0$ within the errors.

| $\eta$ | modes | (6.2) | Proposition 6.3 | formula of Section 1 | coefficient of $T^2$ |
|---|---|---|---|---|---|
| $0.3$ | $2..12$ | $-5.50\pm0.09$ | $-5.45\pm0.07$ | $-5.50\pm0.09$ | $0.005\pm0.011$ |
| $0.1$ | $2..12$ | $-7.66\pm0.10$ | $-7.70\pm0.07$ | $-7.66\pm0.10$ | $-0.013\pm0.011$ |
| $0.03$ | $2..13$ | $-9.51\pm0.10$ | $-9.52\pm0.08$ | $-9.51\pm0.10$ | $-0.003\pm0.012$ |
| $0.01$ | $2..14$ | $-11.05\pm0.12$ | $-11.03\pm0.10$ | $-11.05\pm0.12$ | $0.031\pm0.014$ |
| $0.003$ | $2..14$ | $-13.59\pm0.12$ | $-13.55\pm0.10$ | $-13.59\pm0.12$ | $-0.004\pm0.012$ |
| $10^{-5}$ | $2..16$ | $-23.42\pm0.15$ | $-23.38\pm0.14$ | $-23.42\pm0.15$ | $0.003\pm0.014$ |
| $10^{-8}$ | $2..18$ | $-37.50\pm0.21$ | $-37.44\pm0.19$ | $-37.50\pm0.21$ | $0.019\pm0.015$ |
| $10^{-12}$ | $2..20$ | $-58.48\pm0.24$ | $-58.49\pm0.22$ | $-58.48\pm0.24$ | $-0.016\pm0.015$ |
| $10^{-20}$ | $2..26$ | $-106.9\pm0.4$ | $-107.0\pm0.4$ | $-106.9\pm0.4$ | $0.015\pm0.019$ |

The values follow the numbers of Section 1 for the number of frozen modes that is seen in the means $\langle R_k\rangle$ (for example $-21$ for $K=6$ and $\eta$ between $0.003$ and $10^{-5}$; $-105$ for $K=14$ and $\eta=10^{-20}$).

**Test 2** (`exact_loops.py`): the true law, by importance sampling with the exact length of the loop and the weight $\chi_\eta$; no use of $\mathcal Q$ or of independent phases in the averages. (The proposal lives on $\{\mathcal Q\le t\}$ with $t$ between $1.05\eta$ and $1.25\eta$; the largest value of $\mathcal Q/t$ on the event was $0.97$, so the event is covered.)

| $\eta$ | $3b/\nu$ | coefficient of $T^2$ | median of excess$/\mathcal Q$ | $\frac{\nu(T)}{\nu(0)}-1$, $T=0.5$ | $T=0.7$ | $T=1$ |
|---|---|---|---|---|---|---|
| $1.5$ | $-4.52\pm0.38$ | $-0.009\pm0.035$ | $1.228$ | $-0.030\pm0.005$ | $-0.092\pm0.015$ | $-0.264\pm0.064$ |
| $1.0$ | $-5.32\pm0.32$ | $-0.043\pm0.033$ | $1.189$ | $-0.041\pm0.004$ | $-0.128\pm0.011$ | $-0.372\pm0.037$ |
| $0.6$ | $-5.49\pm0.33$ | $0.004\pm0.030$ | $1.133$ | $-0.034\pm0.004$ | $-0.104\pm0.014$ | $-0.276\pm0.060$ |
| $0.3$ | $-6.08\pm0.29$ | $-0.020\pm0.030$ | $1.075$ | $-0.041\pm0.004$ | $-0.123\pm0.012$ | $-0.327\pm0.052$ |
| $0.1$ | $-8.14\pm0.27$ | $-0.029\pm0.027$ | $1.029$ | $-0.054\pm0.003$ | $-0.165\pm0.008$ | $-0.445\pm0.022$ |
| $0.03$ | $-9.68\pm0.28$ | $-0.025\pm0.029$ | $1.009$ | $-0.061\pm0.003$ | $-0.178\pm0.010$ | $-0.434\pm0.052$ |
| $0.01$ | $-10.96\pm0.33$ | $-0.019\pm0.029$ | $1.003$ | $-0.065\pm0.004$ | $-0.182\pm0.018$ | $-0.36\pm0.15$ |
| $0.001$ | $-18.00\pm0.31$ | $0.014\pm0.028$ | $1.0006$ | $-0.099\pm0.003$ | $-0.279\pm0.007$ | $-0.635\pm0.018$ |

The values of $3b/\nu$ agree with those of the constructor (sharp cut-off: $-5.96(45)$, $-8.49(41)$, $-9.28(41)$, $-11.25(35)$ for $\eta=0.3,\dots,0.01$) and with test 1.

**Test 3** (`direct_count.py`): direct count of components in the plane, area $2.35\cdot10^7$, with and without $T\cos(y_1+\varphi)$; no critical points, no modes in the count. Values of $\nu_\eta(T)/\nu_\eta(0)-1$, compared with the prediction of Lemma 4.2 from test 2.

| $\eta$ | components (weighted) | $T=0.5$ | $T=0.7$ | $T=1$ | prediction for $T=0.5$, $0.7$, $1$ |
|---|---|---|---|---|---|
| $0.3$ | $2261$ | $-0.043\pm0.025$ | $-0.128\pm0.025$ | $-0.388\pm0.024$ | $-0.041(4)$, $-0.123(12)$, $-0.327(52)$ |
| $0.6$ | $10625$ | $-0.052\pm0.010$ | $-0.125\pm0.012$ | $-0.324\pm0.013$ | $-0.034(4)$, $-0.104(14)$, $-0.276(60)$ |
| $1.0$ | $25860$ | $-0.051\pm0.007$ | $-0.114\pm0.008$ | $-0.294\pm0.009$ | $-0.041(4)$, $-0.128(11)$, $-0.372(37)$ |
| $1.5$ | $43250$ | $-0.043\pm0.006$ | $-0.104\pm0.007$ | $-0.279\pm0.008$ | $-0.030(5)$, $-0.092(15)$, $-0.264(64)$ |

All differences are at most $2.1$ standard errors. So the density of short components decreases when the wave is added, as the theorem says.

**Test 4** (`density_check.py`): the absolute density $\nu_\eta(0)=\mathsf E\mathfrak D$ by plain Monte Carlo over the modes, compared with the count of test 3. This tests the constant $\frac1{4\pi}$, the index formula and Lemma 4.2 at $T=1$.

| $\eta$ | $\nu_\eta(0)$, modes | $\nu_\eta(0)$, count | $\nu_\eta(1)$, modes | $\nu_\eta(1)$, count |
|---|---|---|---|---|
| $0.3$ | $9.74(36)\cdot10^{-5}$ | $9.61(18)\cdot10^{-5}$ | $6.21(34)\cdot10^{-5}$ | $5.89(23)\cdot10^{-5}$ |
| $0.6$ | $4.47(8)\cdot10^{-4}$ | $4.52(4)\cdot10^{-4}$ | $3.03(7)\cdot10^{-4}$ | $3.05(6)\cdot10^{-4}$ |
| $1.0$ | $1.076(12)\cdot10^{-3}$ | $1.099(7)\cdot10^{-3}$ | $7.72(12)\cdot10^{-4}$ | $7.76(10)\cdot10^{-4}$ |
| $1.5$ | $1.824(15)\cdot10^{-3}$ | $1.839(10)\cdot10^{-3}$ | $1.346(14)\cdot10^{-3}$ | $1.326(15)\cdot10^{-3}$ |

($4\cdot10^6$ samples for the modes. All differences are below $1.7$ standard errors.)

## 6. Literature and novelty

D. Beliaev, I. Wigman, Probab. Theory Related Fields 172 (2018), 453–492 (arXiv:1606.05766): deterministic limit law for the areas of nodal domains, and in Section 6 for the lengths of the boundary components; the law starts at $\pi j^2$ for the random plane wave. No variance. Searches of 22 December 2026, 04:02–04:04 PT (arXiv: variance or number of small nodal domains; distribution of the length of nodal components; central limit theorem for nodal domains; area distribution), together with those in [S] and in its audit: no variance and no limit theorem for a number of nodal components in a size window. New as far as I can tell, with the reservation in Section 0.

## 7. Accepted wording for the sheet N088

> **Proposition (components selected by their length).** For $\eta>0$ let $\chi_\eta$ be $1$ on $[0,2\pi j+\frac\eta2]$, $0$ on $[2\pi j+\eta,\infty)$ and linear in between, and let $N_\eta(f_n)=\sum_\gamma\chi_\eta(\sqrt{n(n+1)}\,|\gamma|)$, the sum over all components $\gamma$ of $\{f_n=0\}$, $|\gamma|$ the length. (For large $n$ no component is shorter than $(2\pi j-o(1))/\sqrt{n(n+1)}$.) Then (i)–(iv) hold for $N_\eta$, with constants depending on $\eta$ and with the density $\nu_\eta(T)$ of $\sum_\gamma\chi_\eta(|\gamma|)$ in place of $\nu_\rho(T)$. There is $\eta_0>0$ with $b_\eta<0$ for $0<\eta\le\eta_0$, and $b_\eta=-(\frac1{24}+o(1))\big(\frac{\log(1/\eta)}{\log\log(1/\eta)}\big)^2\nu_\eta(0)$ as $\eta\downarrow0$. So for these $\eta$ the variance is of exact order $n^2\log n$ and the central limit theorem holds.

The status of N088 does not change (partial): nothing is said about the number of all components.
