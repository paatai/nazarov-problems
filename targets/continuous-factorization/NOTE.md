STATUS (2026-12-08 10:03 PT): VERIFIED (hostile + blind): factorization for white-in-time mollified Gaussian noise, d ≥ 3, L² region, every σ < 1 with polynomial rate; sharp along ballistic rays (β > 0). Correction: σ < 3/4 was already known (Cosco–Nakajima–Nakashima 2022, Thm B.1). N215 PARTIAL (modest); time-correlated fields open.

# continuous-factorization — locked note (N215 = P131-Q2: factorization formula, fully continuous setting)

## 1. Source and exact quotes
T. Hurth, K. Khanin, B. Navarro Lameda, F. Nazarov ("HKLN"), *On a factorization formula for the partition function of
directed polymers*, J. Stat. Phys. 190 (2023), no. 10, Paper 165; arXiv:2107.12738. Text used: arXiv TeX
`data/src/P131/Factorization_discrete_v2.tex`; catalogue `catalog/papers/P131.md`; openness block
`catalog/openness/G_prob_comb.md`, entry P131-Q2 (lines 545–556, status STILL OPEN).

- HKLN, Section 1, concluding remark 2 (p. 3 of arXiv v1; TeX lines 380–381):
  > 2. We believe that a similar factorization formula can be proved in the fully continuous case. For this, one would
  > need to assume that the correlations of the disorder field $\{\xi(x,t): x\in \R^d, t \in \R\}$ are decaying
  > sufficiently fast.
- HKLN, remark 1 (TeX lines 375–376): "The factorization formula can be extended to the full sub-ballistic regime
  $\|y-x\|=o(t-s)$. We are considering a smaller region $\|x-y\|<(t-s)^\sigma$ which allows for effective estimates of
  the smallness of the error term $\delta_{x,s}^{y,t}$." (asserted, not proved there).
- HKLN, Theorem 2.3 (TeX lines 646–660): if $\alpha_d\lambda<1$, then for every $\sigma\in(0,1)$ there is
  $\theta=\theta(\sigma)>0$ with $Z_{x,s}^{y,t}=q_{t-s}^{y-x}(Z_{x,s}^\infty Z_{-\infty}^{y,t}+\delta_{x,s}^{y,t})$ and
  $\lim_{t-s\to\infty}(t-s)^\theta\sup_{\|x-y\|<(t-s)^\sigma}\langle|\delta_{x,s}^{y,t}|\rangle=0$.
  After the theorem (TeX line 664): the formula "is similar to the ones obtained by Sinai in [Theorem 2] and Kifer in
  [Theorem 6.1]" (Kifer = continuous setting, diffusive range only).
- HKNL (T. Hurth, K. Khanin, B. Navarro Lameda), *On global solutions to the semidiscrete stochastic heat equation*,
  arXiv:2605.23222 (TeX read in /tmp/hknl, file `SHE_arxiv_version.tex`):
  - line 254: "We certainly believe that our results and methods can be extended to the continuous-space setting, and
    plan to address this problem in the future."
  - line 494 (remark 2 after Thm 2): extension to slope $b\neq0$ "In continuous space, this extension would be a simple
    consequence of shear-invariance, whereas shearing in discrete space will require minor technical adjustments."
  - line 497: "The independence in $x$ and the white behavior in $t$ are purely technical conditions that simplify our
    proofs; they can be relaxed by considering weakly dependent potentials."
- HKNL, *A factorization formula for the partition function in the semi-discrete parabolic Anderson model*,
  arXiv:2605.09377 (abstract read via the arXiv API): continuous-time SRW on $\Z^d$, $d\ge3$, two-sided Wiener
  potentials, "high-temperature regime"; "a factorization formula for the point-to-point partition function, which is
  shown to be valid up to any sub-ballistic scale". (Full text not read; statement as quoted in arXiv:2605.23222,
  Thm 3 (lines 515–528): small β, every σ<1, polynomial rate, same form as HKLN Thm 2.3 with $p_{t-s}^{y-x}$.)

## 2. Precise model and statement

### 2.1 Main model (W): white in time, mollified in space (the standard continuum Brownian polymer)
- $d\ge3$. $W$ = Gaussian space-time white noise on $\R\times\R^d$ (isonormal process on $L^2(\R\times\R^d)$), law $Q$,
  expectation $\langle\cdot\rangle$. Mollifier $\phi\ge0$ bounded measurable, $\phi\not\equiv0$, supp $\phi\subset
  \bar B(0,\rho/2)$. Smoothed field $\xi(r,x)=\int\phi(x-w)W(r,dw)$, covariance
  $\langle\xi(r,x)\xi(r',x')\rangle=\delta(r-r')R(x-x')$ with $R:=\phi*\check\phi$, so $0\le R\le R(0)=\|\phi\|_2^2$,
  $R$ even, supp $R\subset\bar B(0,\rho)$, $\|R\|_1=(\int\phi)^2$.
- $p_r(z)=(2\pi r)^{-d/2}e^{-|z|^2/2r}$; drifted kernel $p^{(a)}_r(z):=p_r(z-ra)$, $a\in\R^d$.
- Normalized point-to-point partition function (Feynman–Kac with Wick renormalization), for $s<t$:
  $Z_{x,s}^{y,t}=p_{t-s}(y-x)\,E^{\rm br}_{x,s\to y,t}\big[\exp\big(\beta\int_s^t\!\!\int\phi(B_r-w)W(dr,dw)-\tfrac{\beta^2}{2}(t-s)R(0)\big)\big]$,
  rigorously defined by its Wiener chaos expansion $Z_{x,s}^{y,t}=p_{t-s}(y-x)\sum_{n\ge0}\beta^nI_n(f_n)$ with
  $f_n(r,w)=\mathbf 1_{s<r_1<\dots<r_n<t}\int\prod_{j=1}^{n+1}p_{r_j-r_{j-1}}(z_j-z_{j-1})\,p_{t-s}(y-x)^{-1}\prod_{j=1}^n
  \phi(z_j-w_j)\,dz$ ($z_0=x$, $z_{n+1}=y$, $r_0=s$, $r_{n+1}=t$). So $\langle Z_{x,s}^{y,t}\rangle=p_{t-s}(y-x)$
  (annealed measure = Brownian bridge, because the noise is white in time).
- Point-to-line $Z_{x,s}^T=\int Z_{x,s}^{y,T}dy$ (forward), $Z_S^{y,t}=\int Z_{x,S}^{y,t}dx$ (backward), mean 1,
  martingales; limits $Z_{x,s}^\infty$, $Z_{-\infty}^{y,t}$ in $L^2(Q)$ in the L² region. Drifted versions
  $Z^{\infty,(a)}_{x,s}$, $Z^{y,t,(a)}_{-\infty}$: same chaos kernels with $p$ replaced by $p^{(a)}$.
- Replica process: $X=B-B'$ (two independent BMs) = BM with covariance $2I$; $I_\infty:=\int_0^\infty R(X_r)dr$.
  L² region: $\beta^2<\beta_{L^2}^2:=\sup\{\gamma:E_0e^{\gamma I_\infty}<\infty\}$; equivalently
  $\sup_t\langle(Z^t_{0,0})^2\rangle=E_0e^{\beta^2I_\infty}<\infty$ (up to the boundary). Khasminskii sub-region:
  $\beta^2K<1$, $K:=\sup_xE_x I_\infty\le R(0)\rho^2/(2(d-2))$ (analogue of HKLN's $\alpha_d\lambda<1$).
- Weak disorder: $Z^\infty_{0,0}>0$ a.s. (Mukherjee–Shamov–Zeitouni: holds for small β, fails for large β).

**Statement (F_σ).** For every $\sigma<1$ there is $\theta>0$ with
$Z_{x,s}^{y,t}=p_{t-s}(y-x)(Z_{x,s}^\infty Z_{-\infty}^{y,t}+\delta_{x,s}^{y,t})$ and
$\sup_{|x-y|\le(t-s)^\sigma}\langle|\delta_{x,s}^{y,t}|\rangle\le C(t-s)^{-\theta}$.
Strong form (F_sb, HKLN remark 1): $\sup_{|x-y|\le\varepsilon(t-s)}\langle|\delta|\rangle\to0$ as $t-s\to\infty$, then
$\varepsilon\to0$.

### 2.2 General model (C): Gaussian fields correlated in space and time
$\xi$ centred stationary Gaussian with covariance $C(r-r',x-x')$ of fast decay in both variables. Then the conditional
variance $\int\!\!\int C(r-r',B_r-B_{r'})\,dr\,dr'$ is path dependent, the annealed point-to-point measure is a
self-interacting (non-Brownian) path measure with an effective covariance $\neq I$, and the literal prefactor
$p_{t-s}(y-x)$ in (F_σ) is wrong already at the diffusive scale; the formulation must use the annealed kernel
$\langle Z_{x,s}^{y,t}\rangle$ instead. Shear invariance fails: the sheared field has covariance $C(r,x+rv)$.

## 3. Known results (with exact scope)
- Discrete space-time: Sinai 1995 (diffusive $|y-x|=O(\sqrt{t-s})$); HKLN Thm 2.3 ($\alpha_d\lambda<1$, every σ<1,
  polynomial rate). Junk, arXiv:2307.05097 (Thm 1.1, read): beyond L² (if $p^*>1+2/d$), uniform $L^p$ bounds for the
  point-to-point partition function over $|x-y|\le\alpha n$ and a local limit theorem (Cor. 1.6; range not checked).
  Junk–Lacoin, arXiv:2611.02998 (abstract read): local limit theorem in the full weak-disorder phase (incl. β_c), in
  $L^p$ for an optimal range of p (diffusive scale per the openness block).
- Semi-discrete: HKNL arXiv:2605.09377 (high temperature, any sub-ballistic scale).
- Continuous: Kifer, PTRF 108 (1997) 29–65, Thm 6.1 (diffusive scale; as cited by HKLN, not read). Vargas, AIHP 42
  (2006) 521–534, Thm 2.9 (read): Brownian polymer in a Poissonian environment (Comets–Yoshida model), $d\ge3$, whole
  L² region, $\sup_{|y-x|\le A\sqrt t}Q|\delta|\to0$; **no rate, diffusive scale only**; method: L² computations and
  Brownian-bridge absolute continuity, truncation at times $l_t$ and $t-l_t$ (the same truncation we use).
- Continuum white-in-time model: Mukherjee–Shamov–Zeitouni, EJP 21 (2016) (weak/strong disorder, $d\ge3$);
  Comets–Cosco–Mukherjee (arXiv:1902.04104, renormalized KPZ in weak disorder; arXiv:1807.03902 fluctuations and rate
  of convergence); Gu–Ryzhik–Zeitouni CMP 2018 and Dunlap–Gu–Ryzhik–Zeitouni PTRF 2020 / ARMA 2021
  (Edwards–Wilkinson limits, stationary solutions); Cosco–Nakajima–Nakashima SPA 2022 (sub-critical and L² regions).
  These use diffusive-scale decouplings; none (as far as we checked) states (F_σ) for σ>1/2. [literature check pending]
- **Shear invariance (known).** For white-in-time noise, $(r,w)\mapsto(r,w+rv)$ preserves the law; the normalized
  point-to-point partition function $Z_{0,0}^{y,t}/p_t(y)$ has a law independent of $y$. Stated for the Poissonian
  model in Comets, *Directed polymers in random environments*, LNM 2175 (2017), eq. (4.1.5) (as quoted in a 2026
  preprint found by web search; book not read), and used by HKNL (line 494 above) for slopes $b\ne0$.

## 4. Case split
- (W-a) model (W), σ ≤ 1/2 (diffusive): Vargas-type; with rate: ledger items F and T2 below.
- (W-b) model (W), 1/2 < σ < 1, and the sub-ballistic form (F_sb): main target of constructor A.
- (W-c) model (W), tilted/ballistic form: $Z^{y,t}_{x,s}/p_{t-s}(y-x)\approx Z^{\infty,(v)}_{x,s}Z^{y,t,(v)}_{-\infty}$,
  $v=(y-x)/(t-s)$, for all $y$.
- (W-d) regime: Khasminskii ($\beta^2K<1$) ⊂ L² region ⊂ weak disorder. Beyond L²: open.
- (C) time-correlated fields: formulation (annealed prefactor) + lack of shear invariance.
- (P) Poissonian environment (Comets–Yoshida): shear invariant; chaos = Poisson chaos.
- L¹ vs L²: the error is controlled in L² for the truncated product and in L¹ for the limits (products of two L²
  variables); L² control of δ itself needs fourth moments of $Z^\infty$ (beyond the L² region's reach in general).

## 5. Forbidden / false routes
1. Do not normalize by $p_{t-s}(y-x)$ in model (C): the annealed point-to-point function is not the heat kernel.
2. Do not import the discrete exponential-tilt / ratio estimates (HKLN Lemmas 3.2–3.4) into model (W): unnecessary,
   shear invariance is exact there. In discrete space shear invariance fails (lattice), which is why HKLN need them.
3. Do not claim (F_σ) with the untilted limits for $|y-x|\asymp t-s$: the correct ballistic statement uses tilted
   limits; the untilted one fails along every ray $y-x=v(t-s)$, $v\ne0$ (ledger item N below:
   $\langle|\delta|\rangle\to c_\infty(v)>0$).
4. Hölder/Cauchy–Schwarz with $e^{2\beta^2I_\infty}$ requires $2\beta^2$ in the L² region; use exponents $p$ close to 1.
5. Shear invariance and the proofs below use white-in-time noise; they do not transfer to model (C) as they stand.

## 6. Claims ledger (constructor A, `constructor_A.md`)
Tags: [proved] = full written proof (audit pending), [conditional on X], [numerical], [failed], [open].
- S [known/standard; proof written, Lemma 2]: shear identities for $Z^{y,t}_{0,0}$, $Z^\infty_{0,0}$, $Z^{y,t}_{-\infty}$.
- U [proved, Lemma 4]: in model (W), $E_0e^{\gamma I_\infty}<\infty$ implies $\sup_xE_xe^{\gamma I_\infty}<\infty$
  (so the whole open L² region satisfies the standing assumption (A) of constructor_A.md).
- F [proved, Prop. 6]: model (W), assumption (A): $\langle|Z^{0,t}_{0,0}/p_t(0)-Z^\infty_{0,0}Z^{0,t}_{-\infty}|\rangle
  \le C_Ft^{-(d-2)/(d+2)}$ for $t\ge4^{(d+2)/(d-2)}$.
- T1 [proved, Thm 1]: tilted factorization, all endpoints, same bound $C_F(t-s)^{-(d-2)/(d+2)}$.
- D [proved, Prop. 7]: drift continuity $\|Z^{\infty,(a)}-Z^\infty\|_{L^2}\le C_D|a|^{(d-2)/(2(d-1))}$, $|a|\le1$.
- T2 [proved, Thm 2]: (F_σ) for every σ<1 and (F_sb) in model (W) in the whole L² region, with
  $\langle|\delta|\rangle\le C_F(t-s)^{-(d-2)/(d+2)}+C'(|y-x|/(t-s))^{(d-2)/(2(d-1))}$.
- N [proved, Prop. 8]: sharpness of the untilted form: for fixed $v\ne0$ and $y-x=v(t-s)$,
  $\langle|\delta^{y,t}_{x,s}|\rangle\to c_\infty(v)>0$.
- Num [numerical, §7]: identities of Lemmas 1–2 to machine precision; d=3 first-order and Monte Carlo evidence that
  $\|Z^{\infty,(a)}-Z^\infty\|_2^2\asymp|a|^{d-2}$ (better than the proved exponent in D).
- G1 [open]: weak disorder beyond L² in model (W); model (C) (smallest missing lemma (M1), constructor_A.md §6.3);
  model (P) [conditional; expected to follow the same route]; sharp exponents.
All [proved] entries are pending hostile audit and blind reconstruction (per `targets/ROLES.md`).
