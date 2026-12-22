Curated by Paata Ivanisvili

# N169 (finite-time blow-up for inviscid SQG from smooth data): second independent reading (B) of the claimed solution

**Verdict: VALID. The claimed solution is correct as far as I can see; no gap.** Theorem 1.1 of the manuscript (blow-up on
$\mathbb T^2$ from $C^\infty$ data) is proved completely. I read all 56 pages from the PDF and Sections 2-13 once more, line by line, from the TeX source,
re-derived every estimate that the theorem needs, and tested the critical formulas numerically (Section 8). The points in Section 6 are
additions of one or two lines, not corrections. The proof is human-readable and self-contained: from outside it uses only textbook facts
(Riesz transforms on $L^p$, commutator estimates in $H^m$, min-max principle, Arzela-Ascoli, Schauder-Tychonoff).

*Independence.* Started Monday, 21 December 2026, 22:35 PT; first version saved 22:56 PT; the verdict and Sections 1-10 were on file at 23:34 PT.
Reading A was opened at 23:35 PT, after that; the sweep files and `targets/` were not opened. Section 11 and the items marked (*) were added after the comparison; last change 22 December 2026, 00:10 PT.

## 1. Citation and versions

L. Silvestre, *Formation of singularities for the surface quasi-geostrophic equation*, preliminary version, December 2026, 56 pages.

- Home page file https://math.uchicago.edu/~luis/sqg.pdf: md5 `bac21976bf7f10e9092c22ad02768911`, server date 14 December 2026. **Unchanged**:
  this is the file read by reader A.
- Preprint server: Hexagon 2612.02082, only version v1 (14 December 2026), md5 of the PDF `704af46384e5e65a285f1ae8836a874f`. A word-by-word
  comparison shows the same text (the only difference is the stamp on page 1). The TeX source there (zip, md5
  `4451b23c3dceccdc9c54eb1d7bc60290`) was used for the second reading.
- Unrefereed. Section 1.3: the outline, the proof and the text were produced with automated assistance; the author writes "I have no
  intention to submit this paper for publication to a peer-reviewed journal."

## 2. Match with the question of the sheet

**Theorem 1.1, verbatim.** "There is a function $\theta_0\in C^\infty(\mathbb T^2)$ with zero average such that the maximal time of existence
$T_*$ of the smooth solution of (1.1) is finite. In particular, $\int_0^{T_*}\|\nabla\theta(t,\cdot)\|_{L^\infty}\,dt=+\infty$. Moreover, we can
take $\theta_0$ satisfying $\theta_0(-x)=\theta_0(x)<\theta_0(0)$ for every $x\ne0$, $\partial^\alpha\theta_0(0)=0$ for every $|\alpha|>0$."

**Question, verbatim.** Kiselev-Nazarov: "Despite significant effort by many researchers, whether blow up for the solutions of (1) can happen
in a finite time remains open." Kiselev-Nazarov-Shterenberg: "Existence of blow up in the non-viscous quasi-geostrophic equation remains a
challenging open question."

| Item | Question | Theorem 1.1 | Result |
|---|---|---|---|
| Equation | K-N, (1): $\theta_t=(u\cdot\nabla)\theta$, $u=\nabla^\perp(-\Delta)^{-1/2}\theta$ | $\theta_t+u\cdot\nabla\theta=0$, same $u$ | same: $\theta\mapsto-\theta$ maps one to the other |
| Domain | K-N, source of arXiv:1106.4591: "set on the torus $\mathbb T^2$ (which is equivalent to working with periodic initial data in $\mathbb R^2$)" | $\mathbb T^2=(\mathbb R/2\pi\mathbb Z)^2$ | same |
| Data | smooth | $C^\infty$, zero average, even | contained |
| Force, viscosity | none | none | same |
| Conclusion | singularity in finite time | $T_*<\infty$ and $\int_0^{T_*}\lVert \nabla\theta\rVert _\infty=\infty$ | same |
| Sheet, $H^s$, $s>2$ | $\limsup_{t\uparrow T_*}\lVert \theta\rVert _{H^s}=\infty$ | follows: $H^s\subset W^{1,\infty}$ for $s>2$, so bounded $H^s$ norm would make the integral finite | yes, for every $s>2$ |

The question is answered in the affirmative, in the periodic alternative of the sheet. **Not covered:** compactly supported data on
$\mathbb R^2$. The manuscript does not claim this case and I did not try to prove it. The sheet asks for blow-up in one of the two settings,
so nothing is left open in the question itself.

## 3. The proof in ten lines

1. Data $\theta_0=\sum_ja_jq_j^0$: nested thin horizontal strips, width $w_j=e^{-\sqrt{L_{j-1}}}$, $L_j=L_{j-1}^{5/4}$. All strips act at the same final time $T=L_1^{12}$.
2. Strip $j$ carries a wave whose frequency is just below the end point of the instability interval: growth rate $\mu=L_j^{-12}$, amplitude
   $r_0=L_j^{-22}$. It creates at the origin the velocity gradient $\begin{pmatrix}0&\beta\\ \zeta&0\end{pmatrix}$, $\beta\asymp1$, $\zeta\asymp r$, which stretches the next strip by $\exp(c\sqrt{r_0}/\mu)=e^{cL_j}$ (Lemma 3.1).
3. The amplitude $a_j=H_jw_j/R_{j-1}$, $R_{j-1}=e^{\Theta(L_{j-1})}$, beats every power of $w_j$ (so $\theta_0\in C^\infty$), and strip $j$ contributes $\asymp H_j\to\infty$ to $\nabla u(T,0)$ outside a small disk.
4. One strip (Proposition 2.1): for given exterior fields there is an almost exact solution $W$ (error $e^{-2\mathcal M}$, $\mathcal M=Q^{10000}$) with a prescribed wave at time $T$ and with smooth data at time 0.
5. The faster growing waves are removed by prescribing their coefficients to be zero at time $T$ (a problem with data at both ends).
6. Comparison (Section 4): the true $q_j$ stays $e^{-\mathcal M/8}$-close to $W$ on the central rectangle. The error is iterated on $\mathcal M$ nested rectangles and
   $(TQ^{700})^{\mathcal M}/\mathcal M!$ beats every Gronwall factor.
7. The exterior fields of strip $j$ depend on the solution. If all data in a compact convex set $\mathcal X$ gave smooth solutions on $[0,T]$, one obtains a continuous map $\mathcal X\to\mathcal X$; Schauder-Tychonoff gives a fixed point.
8. At the fixed point $|D\,\mathcal U(P_j\psi_j)(T,0)|\ge cH_j\to\infty$.
9. A solution that is smooth on $[0,T]$ would bound this quantity by $C\int|z|^{-1}dz$, uniformly in $j$. Contradiction.
10. So some datum in $\mathcal X$ has $T_*\le T$; the continuation criterion gives the divergence of $\int\|\nabla\theta\|_\infty$.

## 4. Table of the proof

V = VALID; V+ = VALID with a one-line addition (Section 6). $L=L_j$, $l=L_{j-1}=L^{4/5}$, $Q=e^{(\log L)^2}$, $D=e^{.001\sqrt l}$.

| Item | Verdict | What I checked (all computations redone) |
|---|---|---|
| (2.1)-(2.5) kernels | V | Bump $e^{-1/(1-t^2)}$ is Gevrey 2: Cauchy estimate with radius $(1-\lvert t\rvert)/4$, $\max_rr^{-n}e^{-c/r}\le C^nn!$. Periodic kernel: opposite translates give terms $O(\lvert z\rvert\lvert m\rvert^{-3})$, so torus minus plane is odd and analytic near 0. Multiplier of $K_d$: scaling to $d=1$, oddness at low, $\lVert \nabla(k-k_1)\rVert _1<\infty$ at high frequency. Cutting the potential (not the velocity) keeps $K_df$ divergence free. |
| (2.6)-(2.8) scales | V | $\log H_j=\sum_{i\le j}(\log L_i)^2\le\frac{25}9(\log L_j)^2$. All comparisons follow from $\log D=.001L^{2/5}\gg(\log Q)^2=(\log L)^4$ and $l=o(L)$. |
| (2.9)-(2.15) moving frame | V | $\dot X=2\chi X+b_*Y$, $\dot Y=0$ derived from $\dot F=MF$, $\operatorname{tr}M=0$. $\dot B_*=2\chi B_*-(2+2Q^{100})$, hence $1/2\le B_*\le Q^{500}$. $g\le R$ and $g\ge1/L$. |
| (2.16)-(2.20) | V | $\mathcal Ax=\lambda b_*Y$; $\nu=H\sqrt{\lambda_f/\lambda}$; $-B_s=\frac{\chi}{\nu}B-\dot b_0/\nu^2\asymp\eta B$ since the second term is smaller by $l^{-11}$; $(\lambda^{-1/2})_s\asymp1/(Ql^{11})$ gives $\lvert s_0\rvert\asymp Ql^{11}$. |
| Lemma 3.1 stretching | V+ | Riccati equation $z_s=C_{21}+(C_{22}-C_{11})z-C_{12}z^2$; barriers $-L^{-30}$ and $K(\sqrt r+L^{-30})$ checked with signs; $\int_{\mathcal J}\sqrt r\le2L^{-11}/h$; $\log R_j=\sum_{i\le j}\Theta(L_i)$; $\lvert\dot{\widehat M}_j\rvert\le C(H_p^2l^4+HH_p+H^2L^{-22})$. Constants do not depend on $j$. |
| Lemma 4.1 older scalar | V | Material derivative of the cutoff along $Mz$ is $\le0$. $m_i\le Q^{-1}m_{i-1}^{1-1/p}$ with $p=\mathcal M^4$, $n=\lceil\mathcal M^3\rceil$; the result is even $Q^{-n/2}$. The quadratic term is $Cm_{i-1}^{3/2}/(\delta b)^2$ by symmetrization. |
| Lemma 4.2 far part of the strip | V | Chebyshev with $p=\mathcal M^2$ on measure preserving trajectories; backwards factor $g(u)^2/g(u')^2\le L^2$; (4.6) from (2.4): horizontal integration gives $\mathcal M^5/d$, the exterior part $R_b/D_*^{1/2}$ (value at 0 vanishes by oddness). |
| Lemma 4.3, Remark 4.4 comparison | V+ | Identity (4.9). $D/(3n)>d$ for both kernel squares. $y_i\le7\gamma/4<4\gamma-d_1$. $A_i=E_i+\epsilon'^2m_i\le Q^{700}\int A_{i-1}+2e^{-\mathcal M/2}$ with constants independent of $i$; $1/3-1/10>1/8$. |
| 5.1 local theory | V | Commutator estimate, uniqueness in $L^2$, stability in $H^m$, logarithmic bound for $\lVert \nabla u\rVert _\infty$; the double exponential inequality proves the continuation criterion. |
| 5.2 compact convex set | V | All conditions are convex and closed in $C^\infty$; $m_j\to\infty$; $a_j\lVert D^mq_j^0\rVert \le C_me^{-c_2L_{j-1}+m\sqrt{L_{j-1}}}$. |
| 5.3 map $\mathcal X\to\mathcal X$ | V | Defined for every input because of the two projections (errors of the matrices; field $V_0$). Both are continuous retractions (nearest point in $L^2$, compact range). $V_1$ satisfies (2.21) for every input. |
| Lemma 5.1, 5.4 recovery | V | Order of the induction: mass at step $j-1$, then $V_0^o$, then comparison, then matrix; not circular. $\mathcal M_{j-1}=Q^{6400}$. The final error $\ll\rho_j=\exp(-l^{1/8})$ because $D^{-9/10}=\exp(-.0009\,l^{1/2})$. |
| 5.5 contradiction | V | $P_j(T,\cdot)$ is even, vanishes at 0 and is bounded in $C^2$ uniformly in $j$. |
| (6.1)-(6.5), Lemma 6.1 | V | Derived by hand, including the exterior terms; tested at a non-flat graph (Section 8). |
| Lemma 6.2, Remark 6.3 | V | (6.11) with integration by parts in $z_1$; parity: $\partial_2^{n-1}\mathcal R$ times $n-1$ linear factors is odd of degree $-2$; $2(m-3)>m$ for $m\ge7$; uniform in the period. |
| (6.12)-(6.13) | V | $\mathcal Q_Z(f)=(C_{Z+f}-C_Z-C_Z'f)-\lambda(A_{Z+f}-A_Z-A_Z'f)Z_x$: no derivative of $f$ is left. |
| Lemma 7.1 | V | $K_0$ expansion; on $u^\perp$ the functions have mean zero on each interval, so the logarithmic forms are $O(1)$ while $\lvert U\rvert\ge\frac1\pi\log\frac1{\epsilon_0}-C$; $\mathcal Ku=0$ at $\kappa=B=0$; $\langle u,\mathcal Ku\rangle\asymp B+\kappa^2\ell_\kappa$; strict monotonicity in $\kappa$. |
| Lemma 7.2, Corollary 7.3 | V | Block inverse, Schur complement $\asymp\vartheta$; $\langle q,\mathcal K^{-1}q\rangle=z^{-2}$; off-diagonal cost $z(\lVert q\rVert ^2+\lVert P\rVert ^2)\lvert\sinh\sigma t\rvert$. |
| (7.17)-(7.20), 7.5 torus | V | Constant in (7.17) recomputed; $S_\alpha^2$ has derivative $(1+2\cos2y)/3$, mean $1/3$; crossing simple. |
| 8.1, Lemma 8.1 | V | $\mathcal L Z_1=hZ_1$; sign $\zeta=r\lambda_f^2G(pF)(0)>0$ (the null vector is positive); on $\lvert k\rvert=1$ the small eigenvalue is $(j^2-1)\mu^2$; $\lVert Z_j\rVert \le C\mu^{-2\lfloor(j-1)/2\rfloor}$. |
| Prop. 9.1: 9.1-9.2 | V | (9.7): both forms decrease. Turning point: energy with shift $\varepsilon=C_0T_c^{-2/3}$; costs $\kappa\mathfrak b\sqrt\varepsilon$ and $\eta/\varepsilon$ integrate to $C_0^{3/2}$ and $O(1)$. |
| Prop. 9.1: 9.3-9.4 | V | (9.11)-(9.13) derived; $(\log z)_s=(b_e-b_o)/2$ gives $\int(b_e+b_o)\le C\log Q$; $\sigma/\mathscr E\ge cT_c\lvert\Delta\rvert^{3/2}$; dichotomy (9.16)-(9.18). |
| Prop. 9.1: 9.5-9.7 | V | Weight $\omega$: $\sigma\ge h-L^C/Q$ on $[s_b,s_e]$, earlier $\omega$ is constant; alignment (9.23); right inverses glued by a partition of unity. Uniform in $N$ and down to $k=0$. |
| Lemma 10.1 | V | Form energy plus $Q^{-10}\lVert Y\rVert ^2$, weights $Q^{-2Aj}$ for vertical derivatives; real transport by parts; low modes in the source. |
| Prop. 10.2 | V | Costs $S(1+S)\le L^{24.5}$ on $\mathcal T$, $S^2\sqrt\mu\lvert\log\mu\rvert\le L^{18.5}$ on $\mathcal O$; no first order coupling $\mathcal T\to\mathcal T$; contraction $L^{24.5-28}+L^{43-44}$. Induction in the number of vertical derivatives closes with $r_0/h=o(1)$. |
| Lemma 11.1, 11.2-11.3 | V | Matching constant $L^C/Q<1/2$; quasilinear iteration: ball in $H^m$, contraction in $H^{m-1}$; continuity in the data at order $m-1$. |
| 11.4-11.5, Prop. 2.2 | V+ | Residual $L^{-A}r$; only $\lvert k\rvert=1$ is weakly unstable on the torus, so no coefficient has to be prescribed and $q_1^0$ is fixed. |
| Lemma 12.1 | V | All powers recomputed: $\sqrt{d\Lambda_0}=Q^{15000}/10$, $\rho\Lambda_1\ge Q^{18000}/L^2$, $R_b\lambda\Lambda_2\ge cQ^{71000}$, each $\gg\mathcal M'=Q^{10001}$ after the square root where needed. |
| 13.1 | V | Residual $D^{-9/10}\sqrt N=D^{-3/10}$, up to powers of $Q$; $M_0b=e^{(\log Q)^2}D^{-1/10}$ is smaller than every power of $Q^{-1}$. |
| Lemma 13.1, 13.3 | V | Commutators with $A^iC_0^j\partial_X^i\partial_Y^j$: cancellation of $2i\chi$, good sign of $C_0'$, only the first power of $C_0/A$, $A/C_0$ is lost; $\int a_m=o(1)$ by $\nu\le CQ^{-1497}$. |
| 13.4-13.5, Prop. 2.1 | V | (13.11) and (8.3) give (2.25); $\lvert\partial_sA\rvert\le CL^{-22}$ without time derivatives of the fields; mollification radius $e^{-4\mathcal M}$. |

## 5. The special questions

**Function spaces, regularity of the approximate solution.** The graph $Z$ is in $C(H^{m-1})\cap L^\infty(H^m)$, $m\ge8$ arbitrary but fixed; $L\ge L(m)$. The wave part $Z^a$
is a trigonometric polynomial in $x$ with $C^\infty$ coefficients on $E$. $W$ is Lipschitz in time and $C^m$ in space; the data $q_j^0$ are $C^\infty$ after a mollification. The estimates of Section 4
need only $|\nabla W|\le Q^{100}$.

**Moving frame, parameters.** There are no modulation equations that could break down. $F$ solves a *linear* equation with a continuous matrix that is already known from the previous strips;
$g=|Fe_1|>0$ because $\det F=1$; $\delta,a,\nu,\lambda,s$ are explicit functions of $g$. The only nonlinear equation is the Riccati equation for the slope; its solution stays in the explicit interval $[-L^{-30},K(\sqrt r+L^{-30})]$ on all of $[s_e,0]$.
The signs that matter are $\beta>0$ (each strip is a hump, so the shears of all strips have the same sign and $B\ge0$) and $\zeta>0$ (8.3).

**Torus against plane.** Only the difference of the kernels enters; it is odd and smooth near 0 and costs $Ca_jr_j^2$ in (5.7). Everything else uses the bound (2.4) for $k-k_d$, which holds on both.

**Uniformity.** In the comparison the constant $Q^{700}$ does not depend on the step $i\le n=\lceil\mathcal M\rceil$. In the nonlinear iteration the contraction factor is fixed. The cut-off scale enters only through $1/d$
and $\log d$. Loss of derivatives: the only dangerous term $-c(u)f_x$ is a *real* transport and stays in the linear operator; it is integrated by parts. In $y$ there is no transport.

**Instability.** The strip is violently unstable: on the long cylinder ($N=\lceil D^{6/5}\rceil$ periods) all frequencies between $\approx L^{-6}$ and 1 grow faster than the wave. These $\approx2N$ directions are removed by a *final*
condition, $\mathcal P(\mathrm{sgn}(y)\varphi f(0))=0$, not by shooting; the resulting two-point problem is solved by contraction. The coupling between infinitely many strips is solved by Schauder-Tychonoff. The data are therefore not generic.

**Why $C^\infty$ and not finite regularity.** At time 0 the wave on strip $j$ has wavelength $w_j/R^2$, $R=e^{\Theta(l)}$. Going back over the time $\alpha L/h$, while the background is almost frozen (it changes on the scale $Ql^{11}\gg L^{13}$), the wave
gains $e^{-\alpha L}$. As $l=L^{4/5}$, this beats $R^{2m}w_j^{-m}$ for every $m$. The required order $m_j$ tends to infinity slowly with $j$.

**Divergence of the gradient.** Besides the abstract criterion there is a direct check. On $I_j=[T-\tau L_j^{12}/H_j,T]$ one has $|D\,\mathcal U(P_j\psi_j)(0)|\asymp H_j$ and this is at most
$C\|\nabla\theta\|_\infty\log(1/r_j)+o(1)$, so $\|\nabla\theta\|_\infty\ge cH_j/L_{j-1}$ on $I_j$ and $\int_{I_j}\|\nabla\theta\|_\infty\ge cL_j^{12}/L_{j-1}\to\infty$. So a solution that lives up to $T$ must violate the criterion at $T$. (The proof does not exclude an earlier singularity.)
(*) The logarithm can be removed: $q_j\approx W$ in $L^2(\Omega_D)$, the older scalars vanish there up to mass $e^{-\mathcal M^2}$ and the later ones are $\ll a_j$, so $\theta$ changes by $\approx a_j$ over the distance $\approx\delta_j$ and $\|\nabla\theta\|_\infty\ge ca_j/\delta_j=c\nu\asymp H_j$ on $I_j$.

**Consistency with known results.** No conflict found; hypotheses compared in the sources that are on arXiv.
- Constantin-Majda-Tabak criterion and its form in Chae-Constantin-Wu (arXiv:1010.1506, Theorem 1.5 with $\beta=1$): continuation if $\int\|\theta\|_{C^1}<\infty$. The construction makes this integral infinite.
- Cordoba (arXiv:math/9811184, Theorem 1) excludes a simple hyperbolic saddle under the hypotheses that $\theta$ is constant along the curves $\rho=$ const and "not constant on any disc in $U$". Here the hyperbolic point belongs to $u$, and $\theta$ *is* constant on discs between consecutive strips.
- Cordoba-Fefferman (arXiv:math/0101243, Theorem 1): needs collapse on a fixed interval. Here strip $j$ is controlled only on a length that tends to 0 with $j$.
- Deng-Hou-Li-Yu (arXiv:math/0601427, Theorem 1): needs $L(t)\ge c/\log\log\Omega$ and curvature times $L(t)$ bounded. The level lines of strip $j$ have curvature $\gtrsim r_0/\delta_j$, so the second condition forces $L(t)\le C\delta_j/r_0\le e^{-cL_{j-1}}$.
- $L^p$ norms, $\|\theta\|_{\dot H^{-1/2}}$: conserved; the construction uses only $\|\theta\|_\infty\le C$. The gradient $H_j=a_j/\delta_j(T)$ comes from the width, not from the amplitude.
- Kiselev-Nazarov and He-Kiselev give lower bounds for growth; they do not bound growth from above.
- Rate: at distance $\approx L_j^{12}/H_j$ from $T$ the velocity gradient is $\approx H_j$, slightly above $1/(T-t)$. This is compatible with the lower bound for blow-up rates that follows from $\dot G\le CG^2\log G$, $G=\|\nabla\theta\|_\infty$.

## 6. Additions (one or two lines each)

1. *Lemma 3.1.* The induction hypothesis must contain the bound for $\dot M_{j-1}$ on $I_{j-1}$; (2.12)-(2.14) alone do not imply it. It is available: $|\dot M_{j-1}|\le|\dot{\widehat M}_{j-1}|+|\dot{\mathcal R}_{j-1}|\le CH_p^2l^{-22}+H_p^2l^4$ by the second conclusion of the lemma at step $j-1$ and (3.2).
2. *Proposition 2.2 / Remark 4.4.* "Uniformly bounded gradient" must be read as uniform in the field $V$. This is what the proof gives: $W_1=(\theta_Z-\min b)/a_1$ with $\|Z\|_{C^1}\le CL_1^{-22}$, so $|\nabla W_1|\le C$.
3. *Lemma 4.1.* Terms of size $\epsilon m_{i-1}$ are absorbed in $Q^{-1}m_{i-1}^{1-1/p}$ because $m_{i-1}\le1$.
4. *Lemma 4.2.* The velocity of $P(1-\psi)-P_{\rm in}$ is $\le C(\delta D_*)^{-2}e^{-\sqrt{\mathcal M}}$; the text drops the harmless factor $D_*^{-2}$.
5. *Section 5.2.* The bounds at orders $>m_j$ must hold for all admissible histories at once; this is so because $q^0$ is a mollification at the fixed radius $e^{-4\mathcal M}$ of a function with values in $[0,1]$.

## 7. The weakest points and why they hold

1. **The fixed point map (5.3).** It must be defined and continuous for inputs that satisfy none of the estimates. The projections do this. At the fixed point one has to show, in the right order, that they do nothing: $V_0^o$ first (this uses only the mass of $P_{j-1}$ and the crude Lemma 4.2, not $W$), then $q_j\approx W$, then the matrix. I checked that no estimate of step $j$ uses later strips except through $0\le v\le1$ and (5.3).
2. **Prop. 10.2, margin $L^{-1}$.** The exponents $(12,22)$ are chosen for this step; the product of the two costs with $r_0^2$ is $L^{4-a/2}$, $a=12$, times logarithms. Using the worse cost twice would fail for every $a$. The absence of first order coupling inside $\mathcal T$ is exact (translation invariance), and the remainder $L^{-28}$ is available since $Z_p-rZ_1=O(L^{-32})$, $1/Q$ and $1/d$ are smaller than every power of $L^{-1}$.
   (*) The margin is in fact larger: from $\mathcal T$ one reaches at first order only $|k|\le\mu$ and $||k|-2|\le\mu$, where the costs are $S\lvert\log\mu\rvert$ and $1/h$, so the loop is at most $r_0^2L^{24.5}L^{12.5}=L^{-7}$.
3. **The turning point (9.2-9.4) uniformly in $k$.** For small $k$ the form $\mathcal K$ degenerates like $\kappa^2\ell_\kappa$. The cancellation (9.13) shows that the moving basis costs only $\eta+b_e+b_o$, whose integral is $O(\log Q)$. I derived it and tested it numerically.
4. **Fast waves against slow fields.** $V_0=O(D^{-9/10})$ is far larger than $e^{-\alpha L}$. It is harmless only because it is Gevrey at scale $d$: its content at unit frequencies is below $e^{-\mathcal M'}$. The slow response is solved separately (Lemma 12.1), and every remaining source on $\mathcal I$ carries the weight $\omega$ or $e^{-c_1L}$, $\alpha<c_1/4$.
5. **Comparison over a time with Gronwall factor $\exp(TQ^{700})$.** Works only because $W$ solves the equation with the *actual* far field of $q_j$ and of the later strips, with error $e^{-2\mathcal M}$, and because the kernel range $d=D/(100\mathcal M)$ allows $\mathcal M$ steps.

## 8. Numerical tests (my own programs, one process)

| Test | Result |
|---|---|
| Forms $\mathcal D,\mathcal K$ on the strip, $\epsilon_0=.3,.1,.03$ | $\mathcal K\varphi=0$ at $\kappa\to0$ (to $10^{-11}$); one crossing, $\lambda_c=.6194,.6776,.7008$, consistent with the limit $.7113$; maximal rate $\approx.06$ |
| Constants of (7.6), (7.7), (7.10), (7.12), (9.7), $10^{-12}\le\kappa\le10^2$, $0\le B\le10^2$, $\epsilon_0=.05$ | all uniform: $\mathcal K/\mathfrak b$ between $.23$ and $1.97$ times $\vartheta\Pi+I-\Pi$; $\mathcal D/\mathfrak b\ge1.0$ on $P^\perp$ and $\mathcal K/\mathfrak b\ge1.0$ on $q^\perp$; $0\le-\mathcal K_s\le1.88\,\eta\mathcal K$ |
| (7.13), (7.15), (7.17) | constants $\le1.0$; $\sigma/(\kappa^2\log\frac1\kappa)=.5046$ at $\kappa=10^{-4}$, limit $.5177$ |
| (9.8), (9.11), (9.13) along paths $(\kappa,B)(s)$ | identities hold up to the finite difference error; $\ell_\kappa/\mathfrak b\in[1.48,1.80]$ at the crossing for $0\le B\le20$ |
| Passage through the crossing, five choices of $(k,Ql^{11},B)$ | the solution that is purely growing at $s_-$ is not larger anywhere before $s_-$; its growth is $\exp(\int\sigma)$ up to a factor $\le1.8$; misalignment at the end $.1$-$1.3\%$ |
| Costs (10.9), $\mu$ from $.1$ to $.00625$, $S=1/h$ (no logarithm) | local exponents at most $1.75$ on both sets, below $2$ on $\mathcal T$ and compatible with $\frac32$ and a logarithm on $\mathcal O$ |
| (*) Influence of the wave on the neighbouring frequencies: eigenvalues of $\mathcal F'(rZ_1+r^2Z_2)$ on the spaces $k\in\theta+\mathbb Z$ (torus profile, $\mu=.05$, $\theta=.003,.02,.05$, $r\le.004$; $\theta=.1$, $r=.001$) | all growth rates change by $c\,r^2$ only, $c\le.6$ near $\lvert k\rvert=1$ and $c\le9$ for the slowest modes; no new growing mode. This is the absence of first order coupling used in (10.10) |
| Torus shear, $a=.15,.10,.05$ | $\alpha_c=.513,.324,.154\to0$; slope of the least eigenvalue $-.252,-.267,-.294\to-1/3$ |
| (6.5) at a non-flat graph with exterior field | agrees with finite differences to $2\cdot10^{-7}$; $\mathcal Q_Z$ is quadratic |
| Lemma 8.1 on the torus, $\mu=.03$, $r=.0015$ | residual$/r$ for $n=1,2,3$: $1.5\cdot10^{-3}$, $2.1\cdot10^{-5}$, $3.8\cdot10^{-7}$; scaling in $r$ as predicted; $\mu^2\sup\lvert Z_3\rvert$ bounded; source of degree 2 only in harmonic 2, of degree 3 only in 1 and 3 |
| Full SQG on the torus from the datum of Prop. 2.2 ($V=0$, $\mu=.05$, $r_0=.01$, time $2/\mu$) | $\partial_1u_2(0)=r(t)G_1(pF)(0)$ within $.1$-$1.4\%$, $\partial_2u_1(0)=.75$; the line element at 0 is stretched; $L^2$ and $\dot H^{-1/2}$ norms constant to $10^{-14}$ |

These tests support single steps. They are not used as arguments.

## 9. Provenance and reception

- Manuscript with one named contributor who claims no credit for the ideas (Section 1.3); automated assistance disclosed by the author. The preprint server records the text as produced primarily with automated assistance and human understanding of "some parts".
- The author also published a machine-checked formalization. It was **not** used here. I looked only at its comments, for hints on deviations from the text. Two of them led me to write down points 1 and 2 of Section 6; both facts are proved there by hand, and I had used them in my own derivation.
- Searches on 21 December 2026 (web search in four phrasings; arXiv listings for "quasi-geostrophic" in December 2026 and for SQG singularities; page and version history on the preprint server; issue list of the public code repository, empty): no later version, erratum, withdrawal, objection, or published human check. (*) Two public tracking pages list the result as claimed and not reviewed; one online encyclopedia entry states it as proved. The citation index was not reachable (daily limit).

## 10. Proposed text for the sheet

> **Literature status:** SOLVED (preprint, unrefereed): finite-time blow-up occurs for smooth periodic data.
> L. Silvestre \cite{Sil26}, Theorem 1.1 (preliminary version, 14 December 2026): there is $\theta_0\in C^\infty(\mathbb T^2)$ with zero average whose smooth
> solution has a finite maximal time $T_*$, and $\int_0^{T_*}\|\nabla\theta\|_{L^\infty}dt=\infty$; so $\limsup_{t\uparrow T_*}\|\theta(t)\|_{H^s}=\infty$ for every $s>2$. One can take $\theta_0$ even with a strict maximum at $0$ where all derivatives of positive order vanish.
> Method: infinitely many nested thin strips; a slowly growing wave on each strip stretches the next one; the data are found by a fixed point theorem.
> Proof checked independently twice by this project (complete, no gap). Automated assistance disclosed by the author; he does not intend to submit the paper.
> The datum is not explicit; by the scaling $\varepsilon\theta(\varepsilon t,x)$ there are such data arbitrarily small in every $C^m$. Compactly supported data on $\mathbb R^2$ are not treated.

Bibliography:
- [Sil26] L. Silvestre, *Formation of singularities for the surface quasi-geostrophic equation*, preliminary version, December 2026, 56 pp., https://math.uchicago.edu/~luis/sqg.pdf; also Hexagon preprint 2612.02082v1 (14 December 2026). Unrefereed; automated assistance disclosed by the author.
- [CCW] D. Chae, P. Constantin, J. Wu, *Inviscid models generalizing the two-dimensional Euler and the surface quasi-geostrophic equations*, Arch. Ration. Mech. Anal. 202 (2011), 35-62; arXiv:1010.1506.
- [DHLY] J. Deng, T. Y. Hou, R. Li, X. Yu, *Level set dynamics and the non-blowup of the 2D quasi-geostrophic equation*, Methods Appl. Anal. 13 (2006), 157-180; arXiv:math/0601427.

(*) Reading A (final version, 23:07 PT) has the same verdict, so the condition of the status policy (clarification of 21 December 2026: two complete readings without a gap, no known objection) is fulfilled. Only [Sil26] is needed for the sheet; [CCW], [DHLY] belong to the consistency remarks above.

## 11. Comparison with reading A (opened after the verdict)

Same verdict (no gap), same match, same list of critical places. No row of the two tables contradicts the other. Differences:

1. *Only in B:* points 1 and 2 of Section 6 (bound for $\dot M_{j-1}$ in the induction of Lemma 3.1; gradient bound in Proposition 2.2 uniform in $V$). Reading A uses both facts without comment. Neither changes a statement.
2. *Only in A, checked now and correct:* $B_*\ge1$ (instead of $1/2$); explicit formula for the retraction $\Pi_i$; the kernel identity $\partial_{z_1}\big[\frac1{n!}\partial_2^nG(z)(\nabla Z(a)\cdot z)^n\big]$ behind (6.10); the derivative of the simple eigenvalue at $\lambda_c$;
   the Neumann series for the right inverse; the order of the constants in 9.2-9.4 (first the $C$ of (9.7)-(9.14), then $C_0$, then the cutoff for $T_c$). I had verified the same points in the same way, but A writes them out.
3. *Sharper in A:* $\|\nabla\theta\|_\infty\ge cH_j$ on $I_j$; I had $cH_j/L_{j-1}$. A is right (one-line proof added in Section 5).
4. *Further tests in A, plausible and consistent with mine:* scaling to arbitrarily small data (checked: $\varepsilon\theta(\varepsilon t,x)$ solves the equation); why the scheme fails for 2D Euler and with dissipation.
5. *Numbers.* Independent programs agree: end point of the band ($.6940$ at $\epsilon_0=.05$ in A, between my $.6776$ at $.1$ and $.7008$ at $.03$), uniform constants of Section 7 ($.23$ to $1.95$ against $.23$ to $1.97$), $\alpha_c$ of the torus shear ($.254$ at $a=.08$ between my $.154$ and $.324$),
   sign and size of the strain in the full equation. Different tests: A followed both growth factors through the crossing, I followed the prescribed solution backwards and forwards; I tested the residuals of Lemma 8.1 and formula (6.5) with an exterior field.
6. *Whole plane.* Both readings: not claimed, not treated.

Open points between the two readings: none.
