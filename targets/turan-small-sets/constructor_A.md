# Constructor A — W001-Q6 (N234): Turán's lemma with exponent B(|E|)n, B(0+)=0

Author: Curated by Paata Ivanisvili.

Version 3 (§5bis new: Lemma PV, Lemma CC, P6, P7, splitting lemma S; §5ter new: Lemmas W, RF, Theorem M; §5quater new: Propositions P8, P9, P10; §6 reformulations and gap; §7 numerics). Notation as in `NOTE.md` §2: $\mathcal E_n$, active frequencies, spread $\Lambda=\Lambda(P)$, $I=[0,1]$,
$x=|E|$, and
$$L(\varepsilon):=\log\frac{1+\sqrt\varepsilon}{1-\sqrt\varepsilon}=2\,\mathrm{artanh}\sqrt\varepsilon=\mathrm{arcosh}\frac{1+\varepsilon}{1-\varepsilon},\qquad\rho_x=e^{L(x)} .$$
Mechanism assigned to A: reduction to the polynomial-like regime (Hadamard factorization in a *local window* around the maximum
point + the sharp measurable Remez inequality for algebraic polynomials), plus a separate treatment of large spread.

## 0. Summary of claims
| id | statement | tag |
|---|---|---|
| T1 | Local window bound (§2): for all $h\in(x,1]$, $\theta\in(0,\frac12]$: $\log\frac{\sup_I|P|}{\sup_{I\setminus E}|P|}\le(n-1+\frac{\Lambda h}{2\pi\theta})L(\frac xh)+6.32\,\theta(n-1)+1.17\,\Lambda h$ | [proved] (§2) |
| C1 | $u:=\max\{\sqrt x,(\Lambda x/(n-1))^{1/3}\}\le\frac12\Rightarrow\sup_I|P|\le e^{7.2u(n-1)}\sup_{I\setminus E}|P|$; so on $\{\Lambda\le K(n-1)\}$, $B_K(x)=7.2\max\{\sqrt x,(Kx)^{1/3}\}$, $\epsilon_n=0$ | [proved] (§2.4) |
| T2 | Sharp rate in the regime $\Lambda=o(n)$, measurable $E$: $\lim_{\kappa\to0}\limsup_n\frac1{n-1}\log\mathcal M_n(x;\kappa)=L(x)$ | [proved] (§3) |
| P3 | Periodic case: frequencies in $\omega\mathbb Z$, $\omega\ge2\pi$: $\sup_I|P|\le\sqrt n\,e^{2A(n-1)x}\sup_{I\setminus E}|P|$ ($x\le\frac13$) | [conditional on Nazarov's complete Turán lemma on $\mathbb T$ (published, OTAA 113, 2000; constant $A$ unspecified)] (§4) |
| P4 | $E$ of small diameter: $E\subset[a,a+\delta]$: $B=4\,\mathrm{arcosh}(1+\frac{4\delta}{1-\delta})\le8\sqrt{2\delta/(1-\delta)}$; $E\subset[1-\delta,1]$: $B=4L(\delta)$; $\epsilon_n=\log(C n)$ | [conditional on Zhang, arXiv:2607.10501v2, Thm 1.1 (unrefereed)] (§5) |
| P5 | $E$ a union of at most $m$ intervals: $B_m(x)=8\sqrt3\,(4x)^{1/(2m)}$ for $x\le x_m$ | [conditional on Zhang] (§5) |
| PV | Positive variation of $\arg q$ over disjoint zero-free intervals of a unit interval: $\le(4\pi+1)(n'-1)+(3+\frac2\pi)\sigma$ (frequencies in $[0,\sigma]$) | [proved] (§5bis) |
| P6 | Polynomial-like cluster ($\sigma\le\kappa(n-2)$) + one outlier at **any** distance, measurable $E$: $\sup_I|p|\le33e^{7.2u(n-1)}\sup_{I\setminus E}|p|$, $u=\max\{\sqrt x,((25.8+4.44\kappa)x)^{1/3}\}$ | [proved] (§5bis) |
| P7 | Two polynomial-like clusters at any distance, measurable $E$: Q6 with $B(x)=O(x^{1/6})$, $\epsilon_n=o(n)$ | [proved] (§5bis) |
| RF | Relative freezing: $k$ groups of frequencies across gaps $\gamma\ge C_k(n+\max\sigma_g)$; off a set of measure $2|E|+O_k((n+\sum\sigma_g)/\gamma)$ every group is $\le\Gamma_k\sup_{I\setminus E}|P|$ | [proved] (§5ter) |
| M | **Any fixed number $m$ of polynomial-like clusters at arbitrary positions**, measurable $E$: Q6 with some $B_m(0+)=0$, $\epsilon_n=O_m(1)$ | [proved] (§5ter) |
| P8 | Lattice-centred clusters, **any number**: $P(t)=\Phi(Dt,t)$, $\Phi(\theta,s)=\sum_{j<m}e^{ij\theta}h_j(s)$, $m-1\le\kappa(n-1)$, with bounded slow Lipschitz ratio $\sup|\partial_s\Phi|\le L_0\max|\Phi|$: Q6 for all $D$ with $B=O(x^{1/6})$, $\epsilon_n=\log2$; covers $A(e^{iDt})+tB(e^{iDt})$ and $A(e^{iDt})+B(e^{iD't})$, $|D'-D|\le\frac1{m-1}$ | [proved] (§5quater; instance (c) modulo a standard multiplier bound) |
| P9 | **Any number of bounded-size clusters on a lattice**: $P=\sum_{j<m}e^{ijDt}h_j$, $h_j\in\mathcal E_{s_0}$ with frequencies in $[0,\Lambda_0]$, $m-1\le\kappa(n-1)$, **all $D$**, measurable $E$: $B=O(x^{1/6})$, $\epsilon_n=\frac12\log n+O_{s_0}(1)$, valid for $s_0\lesssim\log(1/x)$ | [proved] (§5quater) |
| P10 | Same for bounded-size clusters at **arbitrary real positions** $\omega_g$ with comparable gaps (min gap $\gamma$, spread $\le\kappa'(k-1)\gamma$), every $\gamma$ (Montgomery–Vaughan in place of exact orthogonality) | [proved] (§5quater; condensed, needs audit) |
| E | Q6 $\Leftrightarrow$ $L^2$ concentration bound $\int_{I\setminus F}|P|^2\ge e^{-\varphi(|F|)n-o(n)}\int_I|P|^2$, $\varphi(0+)=0$ (Nazarov's remark (i) on an interval) | [proved, given Erdélyi's Nikolskii inequality] (§6.1) |
| L0 | $\|P\|_{L^0(I)}\le e^{6.76(n-1)x/(1-x)}\|P\|_{L^0(I\setminus E)}$ (geometric means) — does not imply Q6 | [proved] (§6.2) |
| G | Remaining gap: measurable $E$ with many components and $\Lambda|E|\gtrsim n$, frequencies in unboundedly many groups (non-periodic): unboundedly many clusters of size $\gg\log(1/|E|)$ at an intermediate gap scale, or multi-scale arrangements; see §6.4 | [to prove] |

What T1/C1/T2 say about a counterexample: it must have $\Lambda(P)|E|\ge c\,n$ (spread at least of order $n/|E|$); with P4/P5
(conditional) also $E$ must have unboundedly many components as $|E|\to0$; with P3, $P$ must not be periodic of period $\le1$; with Theorem M,
its frequencies must not fit into any bounded number of polynomial-like clusters: the number of clusters must tend to infinity as $|E|\to0$.
With P9 and P10, at every scale at which the frequencies form unboundedly many clusters with comparable gaps, the clusters must be large:
size $\gtrsim c\log(1/|E|)$. So a counterexample needs many large clusters, or a genuinely multi-scale arrangement in which no scale has comparable
gaps and no bounded set of large gaps splits the frequencies (Theorem M).

## 1. Tools (exact statements)
**(R) Remez inequality** (E. J. Remez, 1936; see Borwein–Erdélyi, *Polynomials and Polynomial Inequalities*, GTM 161, Springer
1995, Thm 5.1.1 — numbering to be checked by the auditor). If $q$ is a real polynomial of degree $\le N$, $K$ a compact interval,
$F\subset K$ measurable with $|F|\ge(1-\varepsilon)|K|$, $0\le\varepsilon<1$, then $\sup_K|q|\le T_N(\frac{1+\varepsilon}{1-\varepsilon})\sup_F|q|$.
*Complex coefficients.* For complex $Q$ of degree $\le N$ and $t_0\in K$ take $|\xi|=1$ with $\xi Q(t_0)=|Q(t_0)|$ and
$q=\mathrm{Re}(\xi Q)$: $q$ is real of degree $\le N$, $|q|\le|Q|$, $q(t_0)=|Q(t_0)|$; so the same inequality holds for $Q$.
*Bound.* For $y\ge1$, $T_N(y)\le(y+\sqrt{y^2-1})^N$, and at $y=\frac{1+\varepsilon}{1-\varepsilon}$: $y+\sqrt{y^2-1}=\frac{(1+\sqrt\varepsilon)^2}{1-\varepsilon}=\rho_\varepsilon$.
Hence $\sup_K|Q|\le e^{N L(\varepsilon)}\sup_F|Q|$. Also $L(\varepsilon)\le\frac{2\sqrt\varepsilon}{1-\varepsilon}$ (from $\mathrm{artanh}\,u\le\frac u{1-u^2}$).

**(La) Langer's lemma** (Nazarov 1993, Lemma 1.3; turan-constant paper Lemma `lem:langer`, VERIFIED). For $p(z)=\sum_{k=1}^nc_ke^{i\lambda_kz}$,
$c_k\ne0$, $\lambda_1<\dots<\lambda_n$, $\Lambda=\lambda_n-\lambda_1$: (a) the closed strip $\{|\mathrm{Re}\,z-a|\le w\}$ contains at most
$n-1+\Lambda w/\pi$ zeros; (b) along a zero-free vertical segment $|\Delta\arg p|\le\pi(n-1)$.

**(Fa) Far zeros, exponential factor** (turan-constant paper §4 = `sec:A`, eqs. (4.2)–(4.6), VERIFIED; the computation only uses the
length $L$ of the interval on which the oscillation is taken, centred at $0$, and $W=L/(2\theta)$). Let $p\in\mathcal E_n$ as in (La)
with $\lambda_1=0$, $\theta\in(0,\frac12]$, $W=L/(2\theta)$, and factor (Hadamard, order $\le1$)
$p(z)=Ce^{\beta z}Q(z)R(z)$, $Q=\prod_{|\mathrm{Re} z_j|\le W}(z-z_j)$, $R=\prod_{|\mathrm{Re} z_j|>W}E_1(z/z_j)$. Then
- $\deg Q=N\le n-1+\Lambda W/\pi$;
- $\mathrm{osc}_{[-L/2,L/2]}\log|R|\le\frac{\theta^2}{1-\theta}(n-1)+\frac\theta{1-\theta}\frac{\Lambda L}\pi$;
- $|\mathrm{Re}\,\beta|\,L\le3\sqrt\pi\,\theta(n-1)+\frac3{2\sqrt\pi}\Lambda L$.

## 2. Theorem T1 (local window) and Corollary C1
**Theorem T1.** Let $n\ge2$, $P\in\mathcal E_n\setminus\{0\}$ with spread $\Lambda$, $E\subset I$ measurable with $|E|=x<1$. For every
$h\in(x,1]$ and $\theta\in(0,\frac12]$,
$$\log\frac{\sup_I|P|}{\sup_{I\setminus E}|P|}\le\Bigl(n-1+\frac{\Lambda h}{2\pi\theta}\Bigr)L\Bigl(\frac xh\Bigr)+6.32\,\theta\,(n-1)+1.17\,\Lambda h .$$

*Proof.* 2.1 Reductions. Multiplying $P$ by $e^{-i\lambda_1t}$ changes neither $|P|$ nor $\Lambda$. If $P$ has $m<n$ active
frequencies, apply the result with $m$ (the right side increases with $n$); if $m=1$, $|P|$ is constant and the ratio is $1$. So
assume exactly $n$ active frequencies $0=\lambda_1<\dots<\lambda_n=\Lambda$, all $c_k\ne0$.

2.2 Window. Let $t_*\in I$ with $|P(t_*)|=\sup_I|P|$ (continuity). Choose a closed interval $K\subset I$ with $|K|=h$ and $t_*\in K$
(possible as $h\le1$); let $a$ be its centre and $p(z)=P(z+a)$, so $p\in\mathcal E_n$ has the same frequencies and $K-a=[-\frac h2,\frac h2]$.
Then $\sup_I|P|=\sup_K|P|$ and $\sup_{I\setminus E}|P|\ge\sup_{K\setminus E}|P|$, so it suffices to bound
$\sup_{K'}|p|/\sup_{K'\setminus E'}|p|$, $K'=[-\frac h2,\frac h2]$, $E'=(E-a)\cap K'$, $|E'|\le x$.

2.3 Factorization with $L=h$, $W=h/(2\theta)$: $p=Ce^{\beta z}QR$, $G:=Ce^{\beta z}R$ has no zeros on $K'$ (all zeros of $G$ have
$|\mathrm{Re}\,z|>W\ge h>\frac h2$). Since $\sup_{K'}|p|\le\sup_{K'}|Q|\sup_{K'}|G|$ and $\sup_{K'\setminus E'}|p|\ge\sup_{K'\setminus E'}|Q|\inf_{K'}|G|$
(and $\sup_{K'\setminus E'}|Q|>0$ because $Q\not\equiv0$ is a polynomial and $|K'\setminus E'|\ge h-x>0$):
$$\log\frac{\sup_{K'}|p|}{\sup_{K'\setminus E'}|p|}\le\log\frac{\sup_{K'}|Q|}{\sup_{K'\setminus E'}|Q|}+\mathrm{osc}_{K'}\log|G| .$$
By (R) with $\varepsilon=|E'|/h\le x/h<1$ and monotonicity of $L$: first term $\le N\,L(x/h)$, $N\le n-1+\Lambda W/\pi=n-1+\frac{\Lambda h}{2\pi\theta}$.
For real $t$, $\log|G(t)|=\log|C|+t\,\mathrm{Re}\,\beta+\log|R(t)|$, so by (Fa)
$$\mathrm{osc}_{K'}\log|G|\le|\mathrm{Re}\,\beta|h+\mathrm{osc}_{K'}\log|R|\le\Bigl(3\sqrt\pi\,\theta+\frac{\theta^2}{1-\theta}\Bigr)(n-1)+\Lambda h\Bigl(\frac3{2\sqrt\pi}+\frac{\theta}{\pi(1-\theta)}\Bigr).$$
For $\theta\le\frac12$: $\frac{\theta^2}{1-\theta}\le\theta$, $\frac\theta{1-\theta}\le1$, $3\sqrt\pi+1=6.3175\ldots<6.32$, $\frac3{2\sqrt\pi}+\frac1\pi=1.1646\ldots<1.17$. $\square$

**2.4 Corollary C1.** Let $y=\Lambda x/(n-1)$ and $u=\max\{\sqrt x,y^{1/3}\}$. If $u\le\frac12$ then
$\sup_I|P|\le e^{7.2\,u\,(n-1)}\sup_{I\setminus E}|P|$.

*Proof.* Take $h=x/u^2$ and $\theta=0.26\,u$. Then $x<h\le1$ (as $u^2\ge x$, $u<1$), $\theta\le0.13$, $L(x/h)=L(u^2)=\log\frac{1+u}{1-u}\le\frac{2u}{1-u^2}\le\frac83u$,
and $\Lambda h=(n-1)y/u^2\le(n-1)u$. So $\frac{\Lambda h}{2\pi\theta}\le\frac{(n-1)u}{0.52\pi u}=\frac{n-1}{0.52\pi}$ and T1 gives
$(n-1)u\,[\frac83(1+\frac1{0.52\pi})+6.32\cdot0.26+1.17]=(n-1)u\,[4.2988+1.6432+1.17]<7.12\,(n-1)u$. $\square$

Consequences. (i) On $\{\Lambda(P)\le K(n-1)\}$: $B_K(x)=7.2\max\{\sqrt x,(Kx)^{1/3}\}\to0$, valid for $x\le\min\{\frac14,\frac1{8K}\}$,
with $\epsilon_n=0$. (ii) For each $P$ the loss exponent is $\le7.2\,(n-1)\max\{\sqrt x,(\Lambda x/(n-1))^{1/3}\}$, which is $o(n)$
uniformly over all $P$ with $\Lambda(P)|E|=o(n)$. (iii) Hence a counterexample to Q6 (a family with $\sup_{I\setminus E}|P|\le e^{-cn}\sup_I|P|$,
$c$ fixed, $|E|\to0$) must satisfy $\Lambda(P)\,|E|\ge(c/7.2)^3(n-1)$.

## 3. Theorem T2 (sharp rate, polynomial-like regime)
$\mathcal M_n(x;\kappa)=\sup\{\sup_I|P|/\sup_{I\setminus E}|P|:\ P\in\mathcal E_n\setminus0,\ \Lambda(P)\le\kappa(n-1),\ |E|\le x\}$.

**Theorem T2.** For $0<x<1$ and $0<\kappa\le\frac14$, for every $n\ge2$:
$$\tfrac12\rho_x^{\,n-1}\le T_{n-1}\Bigl(\frac{1+x}{1-x}\Bigr)\le\mathcal M_n(x;\kappa)\le\exp\Bigl\{(n-1)\Bigl[\Bigl(1+\frac{\sqrt\kappa}{2\pi}\Bigr)L(x)+6.32\sqrt\kappa+1.17\kappa\Bigr]\Bigr\}.$$
Hence $\lim_{\kappa\to0}\limsup_n\frac1{n-1}\log\mathcal M_n(x;\kappa)=\lim_{\kappa\to0}\liminf_n(\dots)=L(x)=\log\frac{1+\sqrt x}{1-\sqrt x}$.

*Proof.* Upper: T1 with $h=1$, $\theta=\sqrt\kappa\le\frac12$, $\Lambda\le\kappa(n-1)$ ($L$ increasing, so $|E|\le x$ suffices). Lower: let
$Q(t)=T_{n-1}(\frac{2t}{1-x}-1)$, $E=(1-x,1]$; $\sup_{[0,1-x]}|Q|=1$, $Q(1)=T_{n-1}(\frac{1+x}{1-x})$. With $u_\epsilon(t)=(e^{i\epsilon t}-1)/(i\epsilon)$
(turan-constant Lemma `lem:poly`, VERIFIED) $Q(u_\epsilon)\in\mathcal E_n$, $\Lambda\le(n-1)\epsilon\le\kappa(n-1)$ for $\epsilon\le\kappa$, and
$Q(u_\epsilon)\to Q$ uniformly on $I$; so the ratios converge to $\ge T_{n-1}(\frac{1+x}{1-x})$. Finally $T_m(y)\ge\frac12(y+\sqrt{y^2-1})^m$. $\square$

Remarks. (a) T2 is the measurable-set analogue of Theorem A′ of the turan-constant paper ($\rho(\frac1{1-x})=\rho_x$): in the
polynomial-like regime the worst measurable set of measure $x$ is asymptotically no worse than an end interval. (b) Since
$L(x)\ge2\sqrt x$, every admissible $B$ in Q6 satisfies $B(x)\ge L(x)$ (NOTE §3), and T2 shows that $L(x)$ is the exact answer
on the polynomial-like class. (c) The constant 7.2 of C1 (vs. the sharp 2 of T2) is lost because the crude bounds (Fa) on the
zero-free factor force a short window when $\Lambda\asymp n$.

## 4. Proposition P3 (periodic case) [conditional on the published theorem of Nazarov on $\mathbb T$]
**Cited theorem** (Nazarov, OTAA 113 (2000) 239–246, Theorem; statement as in `catalog/papers/P017.md`): for
$p(z)=\sum_{k=1}^nc_kz^{m_k}$, $m_k\in\mathbb Z$, measurable $E_{\mathbb T}\subset\mathbb T$ with $\mu(E_{\mathbb T})\ge\frac13$ ($\mu$ = normalized
arc length) and $0\le q\le2$: $\|p\|_{L^q(\mathbb T)}\le e^{A(n-1)\mu(\mathbb T\setminus E_{\mathbb T})}\|p\|_{L^q(E_{\mathbb T})}$, $A$ absolute.

**P3.** If all frequencies of $P$ lie in $\omega\mathbb Z$ with $\omega\ge2\pi$ and $|E|=x\le\frac13$, then
$\sup_I|P|\le\sqrt n\,e^{2A(n-1)x}\sup_{I\setminus E}|P|$.

*Proof.* $\tau=2\pi/\omega\le1$, $J_0=\lfloor1/\tau\rfloor\ge1$ full periods $[j\tau,(j+1)\tau]\subset I$, $J_0\tau\ge\frac12$. Let
$E_j=(E\cap[j\tau,(j+1)\tau))-j\tau$ and $E'=\bigcap_{j<J_0}E_j\subset[0,\tau)$. If $s\in[0,\tau)\setminus E'$, some $s+j\tau\in I\setminus E$ and
$P(s+j\tau)=P(s)$; so $\sup_{I\setminus E}|P|\ge\sup_{[0,\tau)\setminus E'}|P|$. Also $|E'|\le\min_j|E_j|\le x/J_0$, so $\mu(E'_{\mathbb T})=|E'|/\tau\le x/(J_0\tau)\le2x\le\frac23$
for the image under $s\mapsto e^{i\omega s}$. Apply the theorem with $q=2$, $E_{\mathbb T}$ = image of $[0,\tau)\setminus E'$, $p(z)=\sum c_kz^{m_k}$
($P(s)=p(e^{i\omega s})$): $\sup|p|\le\sum|c_k|\le\sqrt n\|p\|_{L^2(\mathbb T)}\le\sqrt n\,e^{2A(n-1)x}\|p\|_{L^2(E_{\mathbb T})}\le\sqrt n\,e^{2A(n-1)x}\sup_{E_{\mathbb T}}|p|$
(the last step for either normalization of $\|\cdot\|_{L^2(E_{\mathbb T})}$). $\square$

## 5. Propositions P4, P5 [conditional on Zhang's Theorem 1.1]
**Cited result** (R. Zhang, *Optimal extrapolation bounds for sparse Fourier sums*, arXiv:2607.10501v2 (2026), Theorem 1.1, as read
and checked by the turan-constant paper audits, `paper/turan-constant/AUDIT_paper_1.md` R3): for $g(t)=\sum_{j\le k}v_je^{i\lambda_jt}$
with arbitrary real $\lambda_j$ and $X\ge1$: $|g(X)|\le C_Zk\,e^{4k\,\mathrm{arcosh}X}\|g\|_{L^2[-1,1]}$. With $\|g\|_{L^2[-1,1]}\le\sqrt2\sup_{[-1,1]}|g|$,
an affine change of variable and $t\mapsto-t$: for an interval $J$ and $t\notin J$ at distance $d$ from $J$,
$$|g(t)|\le\sqrt2C_Zk\,e^{4k\,\mathrm{arcosh}(1+2d/|J|)}\sup_J|g|,\qquad\mathrm{arcosh}(1+\delta)\le\sqrt{2\delta}. \tag{Z}$$

**P4.** (i) If $E\subset[1-\delta,1]$ (or $[0,\delta]$), $\delta<1$: $\sup_I|P|\le\sqrt2C_Zn\,\rho_\delta^{4n}\sup_{I\setminus E}|P|$, i.e. $B=4L(|E|)$ when $E$ is an
end interval. (ii) If $E\subset[a,a+\delta]\subset I$, $\delta\le\frac13$: $\sup_I|P|\le\sqrt2C_Zn\,e^{4n\,\mathrm{arcosh}(1+4\delta/(1-\delta))}\sup_{I\setminus E}|P|$;
in particular $B(x)=8\sqrt{2x/(1-x)}$ for every interval $E$.

*Proof.* (i) $J=[0,1-\delta]\subset I\setminus E$, $d\le\delta$, $1+2d/|J|\le\frac{1+\delta}{1-\delta}$, $\mathrm{arcosh}\frac{1+\delta}{1-\delta}=L(\delta)$. (ii) One of $[0,a]$,
$[a+\delta,1]$ (both in $I\setminus E$) has length $\ge\frac{1-\delta}2$; call it $J$; for $t\in[a,a+\delta]$, $d\le\delta$ and $2d/|J|\le\frac{4\delta}{1-\delta}$. Points of
$I\setminus E$ are trivial. $\square$

**P5.** Let $E$ be a union of at most $m$ intervals, $|E|=x$, $\eta:=3(4x)^{1/m}\le\frac14$. Then
$\sup_I|P|\le\sqrt2C_Zn\,e^{8\sqrt\eta\,n}\sup_{I\setminus E}|P|$, i.e. $B_m(x)=8\sqrt3(4x)^{1/(2m)}$.

*Proof.* Let $t_*\in E$ (else trivial). One side of $t_*$ in $I$, say $[t_*,1]$, has length $\ge\frac12$. Going right from $t_*$ we meet
alternately pieces of $E$ and components $G_1,G_2,\dots,G_k$ of $I\setminus E$ ($k\le m$, since each $G_i$ is preceded by a piece of $E$
in $[t_*,1]$ and $E$ has at most $m$ components). Let $d_i=\mathrm{dist}(t_*,G_i)$. Call $G_i$ good if $d_i\le\eta|G_i|$. If some $G_i$ is
good, (Z) with $J=G_i$ gives the claim since $\mathrm{arcosh}(1+2\eta)\le2\sqrt\eta$. Otherwise $|G_i|<d_i/\eta$ for all $i$, $d_1\le x$, and
$d_{i+1}\le d_i+|G_i|+x\le(1+\frac1\eta)d_i+x$, whence $d_i\le x(2+\frac1\eta)^{i-1}$ (induction: $(1+\frac1\eta)x(2+\frac1\eta)^{i-1}+x\le x(2+\frac1\eta)^i$).
The interval $[t_*,1]$ is covered by $[t_*,t_*+d_k+|G_k|]$ and at most one more piece of $E$, so
$\frac12\le d_k(1+\frac1\eta)+x\le x(2+\frac1\eta)^k+x\le x((3/\eta)^m+1)$ (as $\eta\le1$). With $\eta=3(4x)^{1/m}$: $(3/\eta)^m=\frac1{4x}$, so the right
side is $\frac14+x<\frac12$ (since $4x\le(\eta/3)^m<1/12$), a contradiction. $\square$

## 5bis. Two separated clusters, measurable $E$ (Lemma PV, Propositions P6, P7) [proved — new in v3, needs audit]
Mechanism: on $I\setminus E$ a near-cancellation $A\approx-B$ between two clusters forces $\arg(A/B)$ to stall while $e^{i\Omega t}$ rotates; a
polynomial-like sum can supply only $O(n+\sigma)$ of total *positive* argument increase on $I$, while the stalling needs $\Omega\cdot|\text{set}|$.

**Lemma PV (positive variation of the argument).** Let $q\in\mathcal E_{n'}$ ($n'\ge1$) have all frequencies in $[0,\sigma]$, and let $[a_1,b_1],\dots,[a_r,b_r]$
be disjoint closed subintervals of an interval $I_0$ of length $1$ on which $q$ has no zeros; let $\Delta_i$ be the increase of a continuous
branch of $\arg q$ on $[a_i,b_i]$. Then
$$\textstyle\sum_i\Delta_i\le V(n',\sigma):=(4\pi+1)(n'-1)+(3+\frac2\pi)\sigma .$$
*Proof.* Translate so that $I_0=[-\frac12,\frac12]$. If $n'=1$, $q=ce^{i\lambda t}$, $\lambda\in[0,\sigma]$, and $\sum\Delta_i\le\lambda$. Let $n'\ge2$, active frequencies
$\lambda_1<\dots<\lambda_{n'}$. Replacing $q$ by $e^{-i\lambda_1t}q$ lowers $\sum\Delta_i$ by $\lambda_1\sum(b_i-a_i)\le\lambda_1$ and replaces $\sigma$ by $\sigma'=\lambda_{n'}-\lambda_1$; as
$V(n',\sigma')+\lambda_1\le V(n',\sigma)$, we may assume $\lambda_1=0$, $\lambda_{n'}=\sigma$. Factor as in (Fa) with $W=1$: $q=Ce^{\beta z}QR$, $N=\deg Q\le n'-1+\sigma/\pi$ (La(a)),
$\Sigma_1:=\sum_{|\mathrm{Re}z_j|>1}|\mathrm{Re}z_j|^{-2}\le(n'-1)+2\sigma/\pi$ (turan-constant Lemma `lem:far`, valid for every $W>0$), and
$|R'/R(z)|\le|z|\Sigma_1/(1-W')$ for $|\mathrm{Re}z|\le W'<1$ (eq. `logder`).
*Step 1 ($\mathrm{Im}\beta$).* Take $a\in(-\frac12-\epsilon,-\frac12)$, $b\in(\frac12,\frac12+\epsilon)$ with no zeros of $q$ on the lines $\mathrm{Re}z=a,b$, and $h\in(0,\epsilon)$ with no
zeros on $H=[a,b]+ih$. Let $\Delta_H$ be the increase of $\arg q$ along $H$. As $\mathrm{Im}z\to+\infty$, $q(z)=c_1(1+o(1))$, and as $\mathrm{Im}z\to-\infty$,
$q(z)=c_{n'}e^{i\sigma z}(1+o(1))$, uniformly for $\mathrm{Re}z\in[a,b]$. The argument principle on $[a,b]\times[h,Y]$ and on $[a,b]\times[-Y,h]$ ($Y\to\infty$; zero counts
$\ge0$), with La(b) on the four vertical sides, gives $-2\pi(n'-1)\le\Delta_H\le\sigma(b-a)+2\pi(n'-1)$. Along $H$, $\arg e^{\beta z}$ increases by $(b-a)\mathrm{Im}\beta$,
each factor $z-z_j$ of $Q$ turns by less than $\pi$, and $|\Delta_H\arg R|\le\frac{\Sigma_1}{1/2-\epsilon}\int_a^b(|t|+h)dt$. Since $b-a>1$ and $\beta$ does not depend on
$\epsilon$, letting $\epsilon\to0$: $|\mathrm{Im}\beta|\le\sigma+2\pi(n'-1)+\pi N+\Sigma_1/2$.
*Step 2.* On each $[a_i,b_i]$, $\arg q=\mathrm{const}+t\,\mathrm{Im}\beta+\sum_{j\in\mathcal N}\arg(t-z_j)+\arg R(t)$. For fixed $j$, $t\mapsto\arg(t-z_j)$ is nondecreasing on $\mathbb R$
with total increase $\pi$ if $\mathrm{Im}z_j>0$, nonincreasing if $\mathrm{Im}z_j<0$, and locally constant off $z_j$ if $z_j\in\mathbb R$; so its increases over disjoint
zero-free intervals sum to $\le\pi$. And $\sum_i|\Delta_i\arg R|\le\int_{-1/2}^{1/2}|R'/R|\le2\Sigma_1\int_{-1/2}^{1/2}|t|dt=\Sigma_1/2$ ($W'=\frac12$). Hence
$\sum_i\Delta_i\le|\mathrm{Im}\beta|+\pi N+\Sigma_1/2\le\sigma+2\pi(n'-1)+2\pi N+\Sigma_1\le(4\pi+1)(n'-1)+(3+\frac2\pi)\sigma$. $\square$

**Lemma CC (no near-cancellation on a large set).** Let $A\in\mathcal E_{n_A}$ have frequencies in $[0,\sigma_A]$, $B=e^{i\Omega t}B_0$ with $B_0\in\mathcal E_{n_B}$
having frequencies in $[0,\sigma_B]$, $\Omega>\sigma_A$, $A,B\not\equiv0$. Let $0<\eta\le\frac1{16}$, $\eta'=\arcsin\eta$, and let $Y\subset I$ be measurable with
$|A+B|\le\eta|B|$ on $Y$. Then
$$\Omega\bigl(|Y|-\tfrac{4\eta'}\pi\bigr)\le V(n_A,\sigma_A)+V(n_B,\sigma_B)+2\eta'\bigl(4n_An_B-1\bigr)+\tfrac{4\eta'}\pi\sigma_B .$$
*Proof.* On $Y$, $B\ne0$ and $F:=-A/B$ satisfies $|F-1|\le\eta$, so $|\arg F|\le\eta'$ (mod $2\pi$). Let $\Sigma=\{t\in I:A(t)B(t)\ne0,\ |\arg F(t)|\le\eta'\ (\mathrm{mod}\ 2\pi)\}\supset Y$,
with components $J_1,\dots,J_r$. *Counting.* $\arg F=\arg(-A\bar B)$. Every endpoint of a $J_i$ interior to $I$ is a zero of $g_+g_-$, $g_\pm:=\mathrm{Im}(e^{\mp i\eta'}(-A\bar B))$:
either $|\arg F|=\eta'$ there, or $AB=0$ there (if $AB\ne0$ at a limit point of $J_i$ then $|\arg F|\le\eta'<\frac\pi2$ there and the point belongs to $J_i$).
The frequencies of $A\bar B$ lie in $[-\Omega-\sigma_B,\sigma_A-\Omega]\subset(-\infty,0)$, those of its conjugate in $(0,\infty)$, and the extreme term of $A\bar B$ is a
single nonzero product; so $g_\pm\in\mathcal E_{2n_An_B}\setminus0$ with spread $\le2(\Omega+\sigma_B)$, and La(a) on the strip $|\mathrm{Re}z-\frac12|\le\frac12$ gives at most
$2n_An_B-1+(\Omega+\sigma_B)/\pi$ zeros in $I$ for each sign. Distinct components have distinct right endpoints, so $r\le4n_An_B-1+2(\Omega+\sigma_B)/\pi$.
*Argument.* Choose closed $[a_i,b_i]\subset J_i$ with $\sum(b_i-a_i)\ge|\Sigma|-\epsilon$. On $J_i$ the continuous branch of $\arg F$ stays in one interval
$[2\pi k-\eta',2\pi k+\eta']$, so $\Delta_{[a_i,b_i]}\arg A-\Delta_{[a_i,b_i]}\arg B\ge-2\eta'$, i.e. $\Delta_i\arg A+\Delta_i\arg\tilde B\ge\Omega(b_i-a_i)-2\eta'$, where
$\tilde B=e^{i\sigma_Bt}\overline{B_0}\in\mathcal E_{n_B}$ has frequencies in $[0,\sigma_B]$ and $\arg\tilde B=\sigma_Bt-\arg B_0$ (so $-\Delta_i\arg B_0\le\Delta_i\arg\tilde B$). Summing and
applying Lemma PV to $A$ and to $\tilde B$ on $I_0=I$: $\Omega(|Y|-\epsilon)-2\eta'r\le V(n_A,\sigma_A)+V(n_B,\sigma_B)$. Insert the bound on $r$ and let $\epsilon\to0$. $\square$

**Proposition P6 (polynomial-like cluster + one outlier at any distance).** Let $n\ge3$, $p=q+ce^{i\Omega t}$ with $q\in\mathcal E_{n-1}$ having
frequencies in an interval of length $\sigma$, $d=\mathrm{dist}(\Omega,\text{that interval})$, and $E\subset I$ measurable, $|E|=x\le\frac1{10}$, $S=I\setminus E$.
(i) If $d>17.2n+3.44\sigma$, then $|c|\le16\sup_S|p|$ and $\sup_I|p|\le33\,\frac{\sup_I|q|}{\sup_S|q|}\,\sup_S|p|$.
(ii) If $\sigma\le\kappa(n-2)$ and $u:=\max\{\sqrt x,((25.8+4.44\kappa)x)^{1/3}\}\le\frac12$, then for **every** $\Omega$: $\sup_I|p|\le33\,e^{7.2u(n-1)}\sup_S|p|$.

*Proof.* (i) Using $t\mapsto e^{i\sigma t}\overline{(\cdot)}$ if needed and a frequency shift (neither changes $|p|$), $q$ has frequencies in $[0,\sigma]$ and
$\Omega=\sigma+d>\sigma$. Suppose $|c|>16m_S$, $m_S=\sup_S|p|$. Lemma CC with $A=q$, $B=ce^{i\Omega t}$ ($n_B=1$, $\sigma_B=0$), $\eta=\frac1{16}$, $Y=S$, $|Y|\ge0.9$,
$\eta'<0.06255$: $0.8203\,\Omega\le V(n-1,\sigma)+0.1251(4n-5)\le14.07n+3.637\sigma$, so $\Omega\le17.16n+4.434\sigma$, contradicting $d>17.2n+3.44\sigma$.
Hence $|c|\le16m_S$, $\sup_S|q|\le17m_S$ and $\sup_I|p|\le\sup_I|q|+|c|\le33\frac{\sup_I|q|}{\sup_S|q|}m_S$ (if $q|_S\equiv0$ then $q\equiv0$).
(ii) If $d>17.2n+3.44\sigma$, use (i) and C1 for $q$ ($n-1$ terms, spread $\le\kappa(n-2)$, so its $u_q\le\max\{\sqrt x,(\kappa x)^{1/3}\}\le u$). Otherwise
$\Lambda(p)\le\sigma+d\le17.2n+4.44\sigma\le(25.8+4.44\kappa)(n-1)$ (as $n\le1.5(n-1)$), and C1 applies to $p$. $\square$

**Proposition P7 (two polynomial-like clusters at any distance).** Let $p=A+B$, $A\in\mathcal E_{n_A}$, $B\in\mathcal E_{n_B}$, $n=n_A+n_B$, the frequencies of $A$
in $[0,\sigma_A]$, those of $B$ in $[\Omega,\Omega+\sigma_B]$, $\Omega>\sigma_A$, with $\sigma_A\le\kappa(n_A-1)$, $\sigma_B\le\kappa(n_B-1)$ (read $\sigma=0$ if one term), $\kappa\le1$.
Let $E\subset I$, $|E|=x$, $S=I\setminus E$, and $g:=x+\sqrt x\le\frac14$. Put $u(y)=\max\{\sqrt y,(\kappa y)^{1/3}\}$ and assume
$v:=\max\{u(g),(2(16.3+9\kappa)\sqrt x+2\kappa x)^{1/3}\}\le\frac12$. Then
$$\sup_I|p|\le\frac{8\pi(n^2+4)}{\sqrt x}\,e^{14.4\,v\,n}\,\sup_S|p| ,$$
and on this class Q6 holds with $B(x)=15.4\,v(x)=O(x^{1/6})$ and some $\epsilon_n=o(n)$ (remark (b)).

*Proof.* Let $m_S=\sup_S|p|$, $r_A=e^{7.2u(x)(n_A-1)}$, $r_B(y)=e^{7.2u(y)(n_B-1)}$ (C1; $u(y)\le v\le\frac12$ for $y\le g$).
*Level set of $B$.* $G:=\{|B|\ge\lambda\sup_I|B|\}$ with $\lambda=1/(2r_B(g))$ has $|G|\ge g$ (else C1 with exceptional set $G$ gives $\sup_I|B|\le r_B(g)\lambda\sup_I|B|$).
*Far case* $\Omega>\Omega_*:=(16.3n+4.4\sigma_A+4.6\sigma_B)/\sqrt x$. Let $\eta=\sin\frac{\sqrt x}{8n_An_B+8}$ ($\le\frac1{16}$) and suppose $\sup_S|B|>m_S/(\lambda\eta)$. On
$Y=S\cap G$ ($|Y|\ge g-x=\sqrt x$): $|B|\ge\lambda\sup_S|B|>m_S/\eta$, so $|A+B|\le m_S<\eta|B|$. Lemma CC with $\eta'=\frac{\sqrt x}{8n_An_B+8}$: $\frac{4\eta'}\pi\le\frac{\sqrt x}6$,
$2\eta'(4n_An_B-1)\le\sqrt x\le1$, $\frac{4\eta'}\pi\sigma_B\le\frac{\sigma_B}6$, hence $\frac56\sqrt x\,\Omega\le13.57(n-2)+3.64\sigma_A+3.81\sigma_B+1$, i.e. $\Omega\le\Omega_*$: contradiction.
So $\sup_S|B|\le\tau m_S$ with $\tau=\frac{2r_B(g)}\eta\le\frac{2\pi(n^2+4)}{\sqrt x}r_B(g)$ (as $\sin s\ge\frac{2s}\pi$ and $n_An_B\le\frac{n^2}4$), $\sup_S|A|\le(1+\tau)m_S$, and
$\sup_I|p|\le r_A\sup_S|A|+r_B(x)\sup_S|B|\le(r_A+r_B(x))(1+\tau)m_S\le4e^{7.2u(x)n}\tau m_S\le\frac{8\pi(n^2+4)}{\sqrt x}e^{7.2(u(x)+u(g))n}m_S$.
*Near case* $\Omega\le\Omega_*$. Then $\Lambda(p)\le\Omega_*+\sigma_B\le(16.3+9\kappa)n/\sqrt x+\kappa n$, so $\Lambda(p)x/(n-1)\le2(16.3+9\kappa)\sqrt x+2\kappa x$ ($n\ge2$), and C1
for $p$ gives $\sup_I|p|\le e^{7.2v(n-1)}m_S$. $\square$

*Remarks.* (a) P6/P7 are the cases $m=2$ of Lemma M (§6.4), for measurable $E$, with no restriction on the distance between the clusters
(explicit constants; Theorem M in §5ter covers every fixed $m$ by a different mechanism).
(b) *Removing $x^{-1/2}$ (Q6 needs $\epsilon_n$ independent of $E$).* Since $v(y)\ge y^{1/6}$, the equation $\log(1/y)=2v(y)n$ has a solution $x_n$ with
$x_n\to0$ and $v(x_n)\to0$ as $n\to\infty$. A set of measure $x$ also has measure $\le x':=\max\{x,x_n\}$, and P7 is monotone in the bound on $|E|$;
apply it with $x'$: $\frac12\log\frac1{x'}\le v(x')n$, so $\log\frac{\sup_I|p|}{\sup_S|p|}\le15.4\,v(x)\,n+\bigl[15.4\,v(x_n)n+2\log n+5\bigr]$ whenever P7's hypotheses hold
at $x'$ (true for $n\ge n_1(\kappa)$); for $n<n_1$ Nazarov's bound $(A/(1-x))^{n-1}$ is a constant. So on the two-cluster class Q6 holds with
$B(x)=15.4\,v(x)=O(x^{1/6})$ and $\epsilon_n=o(n)$.
(c) **Splitting lemma S** [proved; it is the far case of P7 verbatim]. For arbitrary $A\in\mathcal E_{n_A}$ (frequencies in $[0,\sigma_A]$) and
$B\in\mathcal E_{n_B}$ (frequencies in $[\Omega,\Omega+\sigma_B]$), let $r_A(y),r_B(y)$ be the worst ratios $\sup_I/\sup_{I\setminus G}$ over measurable $G$ with $|G|\le y$.
If $x+\sqrt x\le\frac14$ and $\Omega>(16.3n+4.4\sigma_A+4.6\sigma_B)/\sqrt x$, then for $|E|=x$:
$\sup_I|A+B|\le(r_A(x)+r_B(x))\bigl(1+\frac{2\pi(n^2+4)}{\sqrt x}r_B(x+\sqrt x)\bigr)\sup_{I\setminus E}|A+B|$. (No polynomial-like assumption is used.)
So Q6 passes from the two sides to the sum across any gap $\gg(n+\text{spreads})/\sqrt x$; with a bounded number of such splits this covers
hierarchically separated unions of boundedly many polynomial-like clusters.
(d) The argument-variation method does not iterate cheaply: each split costs $\mathrm{poly}(n/x)\,r_B(x+\sqrt x)$, and the gap must dominate
the spread of *both* sides, so $m\ge3$ clusters with comparable gaps (e.g. lattice centres $0,D,2D$) are not covered by CC/S. Freezing the slow
variable with errors measured in $\sup_I|q_c|$ fails too (the Remez factor amplifies them unless $D\ge e^{cn}$). Both obstructions are removed in
§5ter by measuring the freezing error relative to $|q_c(t)|$ on the same short window (Lemma RF).
(e) [numerical] Lemma PV checked on 400 random/adversarial sums ($n'\le8$, $\sigma\le80$; zeros placed just above the real axis; dominant far
terms; progressions): worst observed ratio (positive variation)/$V$ $=0.26$ (`code_A/check_pv.py`); the coefficient $3+\frac2\pi$ of $\sigma$ is loose
(truth $\approx1$ for $a+be^{i\sigma t}$, $|b|>|a|$).

## 5ter. Any bounded number of clusters (Lemmas W, RF; Theorem M) [proved — new in v3, needs audit]
Mechanism: *relative freezing.* On a window of length $T_w\asymp1/\gamma$ ($\gamma$ = gap between groups) each slow factor $h_g$ changes by a
factor $1+O(\epsilon_0)$ *relative to its own value*, except for windows meeting a set of measure $O((n+\sum\sigma_g)/(\epsilon_0\gamma))$ (weak type
(1,1) for $Q'/Q$). On a good window the frozen sum is a $k$-term exponential sum in the fast variable; its coefficients $|h_g(t)|$ are bounded by its
values off $E$ (Nazarov's Turán lemma + Ingham). The freezing error is relative to $|h_g(t)|$, so the Remez factor never amplifies it (this is what
defeats §5bis remark (d)).

**Tools.** (NT) Nazarov's Turán lemma (1993): for a $k$-term exponential sum $f$, an interval $J$ and measurable $F\subset J$,
$\sup_J|f|\le(A_N|J|/|F|)^{k-1}\sup_F|f|$, $A_N$ absolute. (Ing) Ingham's inequality (1936): if $\omega_{g+1}-\omega_g\ge\gamma$ and $|J|=4\pi/\gamma$, then
$\sum_g|a_g|^2\le C_I\frac1{|J|}\int_J|\sum_ga_ge^{i\omega_gs}|^2ds$, $C_I$ absolute. (Kol) Kolmogorov's weak type (1,1) bound for the Hilbert transform
of finite positive measures, $|\{|H\mu|>\lambda\}|\le C_H\|\mu\|/\lambda$, $H\mu(s)=\frac1\pi\,\mathrm{p.v.}\!\int\frac{d\mu(u)}{s-u}$.

**Lemma W.** For a polynomial $Q$ of degree $N$ and $K>0$: $|\{s\in\mathbb R:|Q'(s)|\ge K|Q(s)|\}|\le C_ZN/K$ with $C_Z=2\pi(1+C_H)$, and this set
consists of at most $N+1$ closed intervals.
*Proof.* With zeros $z_j=a_j+ib_j$: $\frac{Q'}{Q}(s)=\sum_j\frac{s-a_j}{(s-a_j)^2+b_j^2}+i\sum_j\frac{b_j}{(s-a_j)^2+b_j^2}$. The imaginary part has $L^1(\mathbb R)$-norm $\le\pi N$,
so it exceeds $K/2$ on a set of measure $\le2\pi N/K$. The real part equals $\pi H\mu$, $\mu=\sum_jP_{|b_j|}(\cdot-a_j)\ge0$ ($P_b$ the Poisson kernel,
$P_0=\delta_0$; $HP_b$ is the conjugate Poisson kernel), $\|\mu\|=N$; by (Kol) it exceeds $K/2$ on a set of measure $\le2\pi C_HN/K$. The set is
$\{\Phi\ge0\}$ for the real polynomial $\Phi=|Q'|^2-K^2|Q|^2$ of exact degree $2N$ (leading coefficient $-K^2|\mathrm{lead}\,Q|^2$). $\square$

**Lemma RF (relative freezing; $k$ groups).** Let $P=\sum_{g=1}^kq_g$, $q_g=e^{i\omega_gt}h_g$, where $h_g\in\mathcal E_{n_g}$ has lowest active frequency $0$
and spread $\sigma_g$, $\sum n_g=n$, and $\omega_{g+1}-\omega_g\ge\gamma$. Put $\Gamma_k=2\sqrt{kC_I}(2A_N)^{k-1}$, $\epsilon_0=1/(2\Gamma_k)$,
$K_0=\max_g\{13.6(n_g-1)+3.81\sigma_g\}$, and assume $\gamma\ge\max\{8\pi K_0/\epsilon_0,\,4\pi\}$. Let $E\subset I$, $|E|=x$, $S=I\setminus E$, $m_S=\sup_S|P|$.
Then there is a measurable $G\subset I$ with
$$|I\setminus G|\le x'':=2x+\frac{4\pi}\gamma\Bigl[\Bigl(\frac{4\pi(1+C_H)}{\epsilon_0}+1\Bigr)\Bigl(n+\frac1\pi\sum_g\sigma_g\Bigr)+k+1\Bigr]\quad\text{and}\quad\sum_g|q_g(t)|\le\Gamma_k\,m_S\ \ (t\in G).$$
*Proof.* (a) *Slow factors.* Factor $h_g$ about the centre of $I$ as in (Fa) with $W=1$ ($\theta=\frac12$, $L=1$): $h_g=C_ge^{\beta_gz}Q_gR_g$, $z=t-\frac12$,
$N_g=\deg Q_g\le n_g-1+\sigma_g/\pi$. On $I$: $|R_g'/R_g|\le\Sigma_1\le(n_g-1)+\frac{2\sigma_g}\pi$ (eq. `logder` with $W'=\frac12$, $|z|\le\frac12$);
$|\mathrm{Re}\,\beta_g|\le\frac{3\sqrt\pi}2(n_g-1)+\frac3{2\sqrt\pi}\sigma_g$ (Fa); $|\mathrm{Im}\,\beta_g|\le\sigma_g+2\pi(n_g-1)+\pi N_g+\frac{\Sigma_1}2$ (Lemma PV, Step 1). Hence
$|\beta_g|+|R_g'/R_g|\le13.59(n_g-1)+3.81\sigma_g\le K_0$ on $I$ (for $n_g=1$, $h_g$ is constant).
(b) *Good windows.* Let $T_w=4\pi/\gamma\le1$ and $K'=\epsilon_0/T_w-K_0\ge\epsilon_0/(2T_w)$. For $t\in[0,1-T_w]$ let $C_t=[t,t+T_w]$ and $e_t=|E\cap C_t|/T_w$.
Call $t$ *good* if $e_t\le\frac12$ and $C_t$ meets none of the sets $Z_g=\{s\in I:|Q_g'(s)|\ge K'|Q_g(s)|\}$. As $\int_0^{1-T_w}e_t\,dt\le x$, $|\{e_t>\frac12\}|\le2x$. By
Lemma W, $|\{t:C_t\cap Z_g\ne\emptyset\}|\le|Z_g|+(N_g+1)T_w\le\frac{2C_ZT_w}{\epsilon_0}N_g+(N_g+1)T_w$. With the end piece $(1-T_w,1]$ and $\sum_gN_g\le n+\frac1\pi\sum_g\sigma_g$, the set $G$
of good $t$ satisfies $|I\setminus G|\le x''$.
(c) *Freezing.* For good $t$, $h_g$ has no zeros on $C_t$ and $|(\log h_g)'|\le K_0+K'=\epsilon_0/T_w$ there, so $|h_g(t+s)-h_g(t)|\le(e^{\epsilon_0}-1)|h_g(t)|\le2\epsilon_0|h_g(t)|$
for $0\le s\le T_w$. Put $f_t(s)=\sum_ga_ge^{i\omega_gs}$, $a_g=e^{i\omega_gt}h_g(t)$; then $|P(t+s)-f_t(s)|\le2\epsilon_0\Sigma_t$, $\Sigma_t:=\sum_g|h_g(t)|=\sum_g|q_g(t)|$.
(d) *Coefficients.* $F_t=\{s\in[0,T_w]:t+s\in S\}$ has $|F_t|\ge T_w/2$ and $|f_t|\le m_S+2\epsilon_0\Sigma_t$ on $F_t$. By (Ing) on $[0,T_w]$ and (NT):
$\Sigma_t\le\sqrt k\,(\sum_g|a_g|^2)^{1/2}\le\sqrt{kC_I}\sup_{[0,T_w]}|f_t|\le\frac{\Gamma_k}2(m_S+2\epsilon_0\Sigma_t)=\frac{\Gamma_k}2m_S+\frac12\Sigma_t$. $\square$

Lemma RF uses no polynomial-like assumption. It is a splitting lemma for $k$ groups across gaps $\gamma\ge C_k(n+\max_g\sigma_g)$, with constant loss
$\Gamma_k$ and measure loss $x\mapsto2x+O_k((n+\sum_g\sigma_g)/\gamma)$. Compare lemma S (§5bis (c)): two groups, gap $\ge C(n+\sigma_A+\sigma_B)/\sqrt x$, loss $\mathrm{poly}(n/x)$.

**Theorem M (any fixed number of polynomial-like clusters, arbitrary positions, measurable $E$).** Fix $m\ge1$ and $\kappa\in(0,1]$. There are
$x_m>0$, $C_m\ge1$ and $B_m:(0,x_m]\to(0,\infty)$ with $B_m(0+)=0$, depending only on $m,\kappa$, such that: if $P=\sum_{c=1}^me^{i\omega_ct}p_c$ with $p_c\in\mathcal E_{n_c}$
having frequencies in $[0,\kappa(n_c-1)]$, $\sum_cn_c=n$, $\omega_c\in\mathbb R$ arbitrary, and $E\subset I$ with $|E|\le x\le x_m$, then
$$\sup_I|P|\le C_m\,e^{B_m(x)\,n}\,\sup_{I\setminus E}|P| .$$
So Q6 holds on this class with $B=B_m$ and $\epsilon_n=\log C_m$ (bounded). This is Lemma M of §6.4 for every fixed $m$; P6/P7 are the case $m=2$ with explicit constants.

*Proof.* Induction on $m$; replacing $B_m,C_m$ by running maxima and $x_m$ by running minima over $m'\le m$, the statement for $m-1$ covers every
sum of at most $m-1$ clusters. For $m=1$ this is C1 ($\Lambda\le\kappa(n-1)$): $B_1(x)=7.2\max\{\sqrt x,(\kappa x)^{1/3}\}$, $C_1=1$, $x_1=\frac18$.
Let $m\ge2$ and order the clusters so that the bands $\beta_c=[\omega_c,\omega_c+\kappa(n_c-1)]$ have nondecreasing left ends; let
$d_c=\max\{0,\ \omega_{c+1}-\max_{c'\le c}(\omega_{c'}+\kappa(n_{c'}-1))\}$ be the gap between $\beta_1\cup\dots\cup\beta_c$ and $\beta_{c+1}$. If $d_c\ge\gamma$, every frequency of the
clusters $c'>c$ exceeds every frequency of the clusters $c'\le c$ by at least $\gamma$; and the union of any run of consecutive bands has length $\le$
(sum of their lengths) + (sum of the $d$'s inside the run). Put $\delta=\sqrt x$, $M=x^{-1/(4m)}$, $D_0=n/\delta$, $J_j=[D_0M^j,D_0M^{j+1})$ ($0\le j\le m-1$). Some $J_j$ contains no $d_c$; let $j_0$ be the least such.
Join consecutive clusters with $d_c<D_0M^{j_0}$ into groups; the other gaps are $\ge\gamma:=D_0M^{j_0+1}$.
*Case 1: one group.* Then $\Lambda(P)\le(m-1)D_0M^{m-1}+\kappa n$, and C1 applies with $u=\max\{\sqrt x,(2(m-1)M^{m-1}x/\delta+2\kappa x)^{1/3}\}$, where
$M^{m-1}x/\delta=x^{1/2-(m-1)/(4m)}\le x^{1/4}$.
*Case 2: $k\ge2$ groups.* Each group has $\le m-1$ clusters; with $\omega_g$ its lowest frequency, $\omega_{g+1}-\omega_g\ge\gamma$, and its spread is
$\sigma_g\le(\#\text{internal gaps})\,\gamma/M+\kappa(n_g-1)$, so $\sum_g\sigma_g\le(m-1)\gamma/M+\kappa n$. Lemma RF applies once $M\ge192(m-1)/\epsilon_0(m)$ and
$x^{-1/2}\ge876/\epsilon_0(m)$ (then $8\pi K_0/\epsilon_0\le\frac\gamma2+\frac\gamma2$, using $\gamma\ge D_0$); both hold for small $x$. Since $\gamma\ge D_0=n/\sqrt x$,
$$x''\le\xi_m(x):=2x+c_m\bigl(\sqrt x+x^{1/(4m)}\bigr),\qquad c_m=4\pi\Bigl(\frac{4\pi(1+C_H)}{\epsilon_0(m)}+1\Bigr)\bigl(2+\tfrac{m}\pi\bigr)+4\pi(m+1).$$
On $G$, $|q_g|\le\Gamma_mm_S$ for each group. By the induction hypothesis for the group $q_g$ (at most $m-1$ clusters of the same type) with exceptional
set $I\setminus G$: $\sup_I|q_g|\le C_{m-1}e^{B_{m-1}(\xi_m(x))n}\Gamma_mm_S$. Summing over $\le m$ groups gives the claim with
$$B_m(x)=\max\Bigl\{7.2\bigl(2(m-1)x^{1/4}+2\kappa x+\sqrt x\bigr)^{1/3},\ B_{m-1}(\xi_m(x))\Bigr\},\qquad C_m=m\,\Gamma_m\,C_{m-1},$$
and $x_m$ small enough that the above conditions hold, $u\le\frac12$ in Case 1, and $\xi_m(x)\le x_{m-1}$. Since $\xi_m(0+)=0$, $B_m(0+)=0$. $\square$

*Remarks.* (a) $C_m=e^{O(m^2)}$ and $\xi_m(x)\approx x^{1/(4m)}$; the recursion gives $B_m(x)\to0$ only as a power $x^{a_m}$ with $a_m\to0$ fast, and $x_m\to0$
quickly. So Theorem M says nothing uniform when the number of clusters grows with $n$.
(b) What fails for $m\to\infty$: the fast-scale constant $\Gamma_k\sim(2A_N)^{k}$ comes from the Turán lemma for the frozen $k$-term sum $f_t$ on a window of
Ingham length; one needs a *complete* Turán lemma there ($e^{o(k)}$ loss when $E$ has small relative density in the window). For lattice
$\omega_g\in\gamma\mathbb Z$ this is Nazarov's theorem on $\mathbb T$ (as in P3), but then $\epsilon_0=1/(2\Gamma_k)$ is exponentially small in $k|E|^{1/2}$ and Lemma RF
needs $\gamma$ exponentially large; for non-lattice $\omega_g$ it is a special case of Q6 itself. (For lattice $\omega_g$ with a bounded slow
Lipschitz ratio, P8 in §5quater avoids freezing: it uses the exact period of the fast phase instead.)
(c) Combined with C1, a counterexample to Q6 must have frequencies that do not fit into any bounded number of polynomial-like clusters as $|E|\to0$.

## 5quater. Unboundedly many clusters (Propositions P8, P9, P10) [proved — new in v3, needs audit]

Here the number of clusters is unrestricted, but the fast frequencies lie on a lattice $D\mathbb Z$. Write $P(t)=\Phi(Dt,t)$ with
$$\Phi(\theta,s)=\sum_{j=0}^{m-1}e^{ij\theta}h_j(s),\qquad h_j(s)=\sum_{\lambda\in\Sigma_j}c_{j\lambda}e^{i\lambda s},\quad\Sigma_j\subset[0,\sigma]\ \text{finite},$$
so $P$ has frequencies $jD+\lambda$; let $n\ge2$ be its number of active frequencies. Put $M'=\max_{\theta\in\mathbb R,\,s\in I}|\Phi(\theta,s)|$ and call
$L\ge1$ a *slow Lipschitz ratio* if $|\partial_s\Phi(\theta,s)|\le LM'$ on $\mathbb R\times I$.

**Proposition P8.** Assume $m-1\le\kappa(n-1)$ and $\sigma\le D$; put $K=2\pi(\kappa+1)$. Let $\eta\in(0,1)$ with $u:=\max\{\sqrt\eta,(K\eta)^{1/3}\}\le\frac12$ and
$\frac{4\pi}D+\frac x\eta<\frac1{2L}$. Then for every measurable $E\subset I$ with $|E|\le x$: $\ \sup_I|P|\le2e^{7.2u(n-1)}\sup_{I\setminus E}|P|$.

*Proof.* (1) $|P(t)|=|\Phi(Dt,t)|\le M'$. Fix $(\theta_*,s_*)$ with $|\Phi(\theta_*,s_*)|=M'$ (compactness; $\Phi$ is $2\pi$-periodic in $\theta$). On
$J_*:=I\cap[s_*-\frac1{2L},s_*+\frac1{2L}]$ we have $|\Phi(\theta_*,s)|\ge M'-\frac1{2L}LM'=\frac{M'}2$, and $|J_*|\ge\frac1{2L}$ since $\frac1{2L}\le\frac12$.
(2) Let $T=2\pi/D$ and $W_i=[iT,(i+1)T)$. At least $|J_*|/T-2$ of the $W_i$ lie in $J_*$, and at most $x/(\eta T)$ of them have $|E\cap W_i|>\eta T$.
Since $|J_*|>2T+x/\eta$, some $W=W_i\subset J_*$ has $|E\cap W|\le\eta T$. On $W$ the phase $Dt$ runs over a full period, so there is $t_1\in W$ with
$Dt_1\in\theta_*+2\pi\mathbb Z$; then $P(t_1)=\Phi(\theta_*,t_1)$ and $\sup_W|P|\ge|P(t_1)|\ge\frac{M'}2\ge\frac12\sup_I|P|$.
(3) The function $v\mapsto P(iT+vT)$ on $[0,1]$ has the same $n$ active frequencies multiplied by $T$, so its spread is at most
$2\pi(m-1)+2\pi\sigma/D\le K(n-1)$, and the rescaled exceptional set has measure $\le\eta$. C1 gives $\sup_W|P|\le e^{7.2u(n-1)}\sup_{W\setminus E}|P|$. $\square$

**Corollary P8'.** If in addition $L\le L_0$, then for **all** $D>0$, with $\epsilon_n=\log2$ and
$$B(x)=7.2\max\bigl\{(K\sqrt x)^{1/3},\ (16\pi L_0(\kappa+1)x)^{1/3}\bigr\}=O_{\kappa,L_0}(x^{1/6}),$$
Q6 holds for this class whenever $\sqrt x<\frac1{4L_0}$ and $B(x)\le3.6$. (For $D\ge16\pi L_0$ take $\eta=\sqrt x$ in P8. For $D<16\pi L_0$ the spread of
$P$ is $\le(m-1)D+\sigma\le16\pi L_0(\kappa+1)(n-1)$ and C1 applies directly.)

**Instances with bounded $L$** (with $m-1\le\kappa(n-1)$, e.g. $A$ with all $m$ coefficients nonzero, $\kappa=1$):
- (a) Two-term clusters with a common inner gap $\eta_0\in(0,1]$: $P(t)=A(e^{iDt})+e^{i\eta_0t}B(e^{iDt})$, $\deg A,B<m$. Then
  $\partial_s\Phi=i\eta_0e^{i\eta_0s}B(e^{i\theta})$ and $\Phi(\theta,1)-\Phi(\theta,0)=(e^{i\eta_0}-1)B(e^{i\theta})$, so $L=2\eta_0/|e^{i\eta_0}-1|\le2.1$.
  Letting $\eta_0\to0$ (replace $e^{i\eta_0t}B$ by $\frac{e^{i\eta_0t}-1}{i\eta_0}B$; the same computation gives $L\le2.1$) covers the coalesced limit
  $A(e^{iDt})+tB(e^{iDt})$ for every $D$. This was listed as the concrete open instance in an earlier draft of §6.4; it is not open.
- (b) Polynomial slow parts: $h_j(s)=\sum_{k<r}c_{jk}s^k$, i.e. limits of the frequency sets $\{jD+k\eta_0\}$ as $\eta_0\to0$. For fixed $\theta$,
  $s\mapsto\Phi(\theta,s)$ is a polynomial of degree $<r$, and Markov's inequality gives $L=\max\{1,2(r-1)^2\}$. [proved for the limit objects;
  for a fixed $r$-point pattern $\eta_0\cdot\{\mu_k\}$ with $\eta_0$ small the Markov constant of the span is close to $2(r-1)^2$ by finite-dimensional
  continuity, not quantified]
- (c) Two lattices with nearby steps: $P(t)=A(e^{iDt})+B(e^{iD't})$, $0<\tau:=D'-D\le\frac1{m-1}$. Here $h_j(s)=a_j+b_je^{ij\tau s}$ ($\sigma\le1$), and
  $\Phi(\theta,s)=A(e^{i\theta})+B(e^{i(\theta+\tau s)})$, so $|\partial_s\Phi|\le\|\tau zB'(z)\|_{L^\infty(\mathbb T)}$. Moreover $\tau zB'=T_\mu(\Delta_\tau B)$ with
  $\Delta_\tau B(z)=B(e^{i\tau}z)-B(z)=\Phi(\cdot,1)-\Phi(\cdot,0)$ and $T_\mu$ the multiplier $b_j\mapsto\mu(j\tau)b_j$, $\mu(v)=\frac{iv}{e^{iv}-1}$, which is real-analytic on
  $[0,1]$. Extending $\mu$ to $\psi\in C_c^\infty(\mathbb R)$, the kernel $\sum_j\psi(j\tau)e^{ij\theta}$ has $L^1(\mathbb T,\frac{d\theta}{2\pi})$-norm $\le\frac1{2\pi}\|\hat\psi\|_{L^1(\mathbb R)}$
  by Poisson summation, uniformly in $\tau$. Hence $L\le\max\{1,\frac1\pi\|\hat\psi\|_{L^1}\}$, an absolute constant (not computed).
  [proved, modulo this standard multiplier bound]

*What P8 does not cover.* An unbounded slow Lipschitz ratio, e.g. $h_j=a_j+b_je^{i\lambda_js}$ with $\lambda_j\in[0,1]$ irregular in $j$. Then
$\partial_s\Phi$ is a rough Fourier multiplier of $\Phi$, and in general only $L=O(m)$ is available. P9 below handles this case in $L^2$ when the
clusters have bounded size.

**Proposition P9 (bounded-size clusters on a lattice, any number, any $D$) [proved — new in v3, needs audit].** Fix $s_0\ge1$, $\Lambda_0\ge0$, $\kappa>0$.
Let $P(t)=\sum_{j=0}^{m-1}e^{ijDt}h_j(t)$ with $h_j\in\mathcal E_{s_0}$ having frequencies in $[0,\Lambda_0]$ ($h_j\equiv0$ allowed), $n\ge2$ active
frequencies, $m-1\le\kappa(n-1)$. Put $N:=\sqrt2(2A_N)^{s_0-1}$, $C_2:=N^2$. Then there are $D_0=D_0(s_0,\Lambda_0)$ and $x_9=x_9(s_0,\Lambda_0,\kappa)>0$ such that
for **every** $D>0$, every measurable $E\subset I$ with $|E|\le x\le x_9$:
$$\sup_I|P|\le\sqrt{2mC_2}\;e^{B_9(x)(n-1)}\sup_{I\setminus E}|P|,\qquad B_9(x)=7.2\max\bigl\{(2\pi(\kappa+1)\sqrt x)^{1/3},((\kappa D_0+\Lambda_0)x)^{1/3}\bigr\}.$$
So $\epsilon_n=\frac12\log n+O(1)$, and $B_9(x)=7.2(2\pi(\kappa+1))^{1/3}x^{1/6}$ for small $x$.

*Two one-cluster inequalities* (for $f\in\mathcal E_{s_0}$ with frequencies in $[0,\Lambda_0]$):
- (Nik) $\sup_I|f|\le N\|f\|_{L^2(I)}$. Let $\lambda=(2A_N)^{-(s_0-1)}$ and $F=\{|f|\le\lambda\sup_I|f|\}$. If $|F|>\frac12$, (NT) gives
  $\sup_I|f|<(2A_N)^{s_0-1}\lambda\sup_I|f|$, which is absurd. So $|I\setminus F|\ge\frac12$, and $\|f\|_2^2\ge\frac12\lambda^2\sup|f|^2$.
- (Mar) $\sup_I|f'|\le M_0\sup_I|f|$ with $M_0:=K_0+2N_0^2e^{K_0}$, where $K_0=13.6(s_0-1)+3.81\Lambda_0$ and $N_0=s_0-1+\Lambda_0/\pi$. Factor
  $f=gQ$ as in Lemma RF (a): $g=Ce^{\beta z}R$ is zero-free on $I$ with $|g'/g|\le K_0$, and $\deg Q\le N_0$. Then $|g'Q|\le K_0|f|$. Also
  $|gQ'|(t)\le|g(t)|\,2N_0^2|Q(t_1)|$ (Markov on $I$, with $|Q(t_1)|=\sup_I|Q|$) $\le2N_0^2e^{K_0}|f(t_1)|$, since $|g(t)/g(t_1)|\le e^{K_0}$.

*Proof of P9.* Write $h(s)=(h_j(s))_j$, $H=\int_I\|h\|^2$, $\beta_j=\sup_I|h_j'|$. By (Nik) and (Mar),
$\|\beta\|^2\le M_0^2C_2H=:C_1H$ and $\sup_s\|h(s)\|^2\le\sum_j\sup|h_j|^2\le C_2H$.
*Period Parseval.* Let $W=[a,a+T]$, $T=2\pi/D$. Write $P=F+\Delta$ on $W$ with $F=\sum_jh_j(a)e^{ijDt}$ and $\Delta=\sum_j\delta_je^{ijDt}$, where $\delta_j=h_j-h_j(a)$, so
$|\delta_j(t)|\le(t-a)\beta_j$ and $|\delta_j'|\le\beta_j$. Then $\int_W|F|^2=T\|h(a)\|^2$ exactly. In $\|\Delta\|_{L^2(W)}^2$ the diagonal is $\le T^3\|\beta\|^2/3$. Each
off-diagonal term is integrated by parts with the antiderivative $e^{i(j-j')Dt}/(i(j-j')D)$, which takes equal values at $a$ and $a+T$, and
$\delta(a)=0$. The boundary sum and the remaining integrand are bilinear forms with kernel $1/(j-j')$, so Hilbert's inequality ($\le\pi\|u\|\|v\|$)
bounds them by $\frac\pi DT^2\|\beta\|^2$ and $\frac1D\int_0^T2\pi u\|\beta\|^2du=\frac\pi DT^2\|\beta\|^2$. Since $\frac{2\pi}D=T$, $\|\Delta\|^2_{L^2(W)}\le\frac43T^3\|\beta\|^2$, and therefore
$\bigl|\int_W|P|^2-T\|h(a)\|^2\bigr|\le2.31T^2\|h(a)\|\|\beta\|+1.34T^3\|\beta\|^2$. Also $|T\|h(a)\|^2-\int_W\|h\|^2|\le T^2\sup|\frac d{ds}\|h\|^2|\le2T^2\sup\|h\|\|\beta\|$.
With $T\le\frac14$: $|\int_W|P|^2-\int_W\|h\|^2|\le c_4T^2H$, where $c_4:=5C_2M_0^2$.
*Good periods.* Take the disjoint full periods $W_i=[iT,(i+1)T]\subset I$. Call $W_i$ good if $|E\cap W_i|\le\eta T$, $\eta=\sqrt x$, and let $G$ be their union.
Then $|I\setminus G|\le x/\eta+T$, so
$$\int_G|P|^2\ge\int_G\|h\|^2-c_4TH\ge H\bigl(1-C_2(\sqrt x+T)-c_4T\bigr)\ge\tfrac12H\qquad(\text{if }D\ge D_0:=\max\{\Lambda_0,8\pi(1+C_2+c_4)\},\ \sqrt x\le\tfrac1{4C_2}).$$
By C1 on each good period (spread $\times T\le2\pi(\kappa+1)(n-1)$ as in P8 (3), using $\Lambda_0\le D$),
$\int_G|P|^2\le e^{14.4u(n-1)}\sup_{I\setminus E}|P|^2$ with $u=(2\pi(\kappa+1)\sqrt x)^{1/3}$.
Finally $\sup_I|P|\le\sup_t\sum_j|h_j(t)|\le\sqrt m\sup_t\|h(t)\|\le\sqrt{mC_2H}\le\sqrt{2mC_2}\,e^{7.2u(n-1)}\sup_{I\setminus E}|P|$.
For $D<D_0$ the spread of $P$ is $\le(\kappa D_0+\Lambda_0)(n-1)$, and C1 applies. $\square$

*Remarks.* (a) P9 needs $\sqrt x\le1/(4C_2)=\frac18(2A_N)^{-2(s_0-1)}$, so it allows cluster sizes up to $s_0\approx c\log(1/x)$. With Erdélyi's
Nikolskii inequality (N) in place of (Nik), $C_2=(\pi s_0/2)^2$, and sizes up to $\approx x^{-1/4}$ are allowed; but $D_0$ still grows like $e^{O(s_0+\Lambda_0)}$
through (Mar).

**Proposition P10 (dense bounded-size clusters at arbitrary real positions) [proved — condensed write-up of P9's proof; needs audit].**
Let $P=\sum_{g=1}^ke^{i\omega_gt}h_g(t)$ with $h_g\in\mathcal E_{s_0}$ having frequencies in $[0,\Lambda_0]$, real $\omega_1<\dots<\omega_k$ with gaps $\ge\gamma$, and
$\omega_k-\omega_1\le\kappa'(k-1)\gamma$. Then the conclusion of P9 holds, with $m$ replaced by $k$, the constant $\sqrt{2mC_2}$ replaced by $\sqrt{2.5kC_2}$,
$2\pi(\kappa+1)$ replaced by $15\pi(\kappa'+1)$, and $D$ replaced by $\gamma$. *Changes to the proof:*
- Use windows of length $T=15\pi/\gamma$.
- In place of exact orthogonality, the Montgomery–Vaughan mean value theorem ($\int_0^T|\sum a_ge^{i\omega_gt}|^2=\sum|a_g|^2(T+3\pi\theta_g/\gamma)$,
  $|\theta_g|\le1$) gives $0.8T\|h(a)\|^2\le\int_W|F|^2\le1.2T\|h(a)\|^2$.
- In place of Hilbert's inequality, their generalized Hilbert inequality ($|\sum_{g\ne g'}a_g\bar a_{g'}/(\omega_g-\omega_{g'})|\le\frac{3\pi}{2\gamma}\|a\|^2$; by polarization
  and scaling the bilinear form is $\le\frac{6\pi}\gamma\|u\|\|v\|$).
- The boundary term at $a+T$ no longer matches the one at $a$, but $\delta(a)=0$ still kills the latter. The off-diagonal part is then
  $\le\frac{7.5\pi}\gamma T^2\|\beta\|^2=\frac12T^3\|\beta\|^2$, so $\|\Delta\|^2_{L^2(W)}\le0.84T^3\|\beta\|^2$ and $\int_W|P|^2\ge0.8\int_W\|h\|^2-3.61T^2M_0C_2H$.
- Hence $\int_G|P|^2\ge0.4H$ once $C_2|I\setminus G|\le\frac14$ and $3.61TM_0C_2\le0.2$.
- The window spread is $\le(\kappa'(k-1)\gamma+\Lambda_0)T\le15\pi(\kappa'+1)(n-1)$ for $\gamma\ge\Lambda_0$. For $\gamma<\gamma_0$, C1 applies to the whole of $P$.

P9 is the lattice case of P10 (up to constants and the density hypothesis). So **any configuration of bounded-size clusters with comparable
gaps satisfies Q6**, for every value of the common gap scale.

## 6. Reformulations, the $L^0$ remark, failed routes, and the remaining gap

### 6.1 Proposition E (sup form $\Leftrightarrow$ $L^2$ form) [proved, given the cited Nikolskii inequality]
**Cited inequality (N)** (T. Erdélyi, *Inequalities for exponential sums*, arXiv:1602.02315, Thm 2.3, as quoted in Zhang's preprint,
Lemma 2.2; to be checked against the source by the auditor): for $F\in\mathcal E_k$, $\|F\|_{L^\infty[0,1]}\le\frac{\pi k}2\|F\|_{L^2[0,1]}$.

**Proposition E.** (a) Suppose $\varphi:(0,x_1)\to(0,\infty)$ and $\eta_n\ge0$ are such that for all $n$, $P\in\mathcal E_n$ and measurable $F\subset I$
with $0<|F|<x_1$: $\int_I|P|^2\le e^{2\varphi(|F|)n+2\eta_n}\int_{I\setminus F}|P|^2$. Then Q6 holds with $B=\varphi$ and $\epsilon_n=\eta_n+\log\frac{\pi n}2$.
(b) Conversely, if Q6 holds with $(x_0,B,\epsilon_n)$, put $B^*(y)=\sup_{0<y'\le y}B(y')$. Then for all $P\in\mathcal E_n$ and $F\subset I$ with
$|F|=x$, $0<2x<x_0$: $\int_{I\setminus F}|P|^2\ge x\,e^{-2B^*(2x)n-2\epsilon_n}\int_I|P|^2$.

*Proof.* (a) $\sup_I|P|\le\frac{\pi n}2\|P\|_{L^2(I)}\le\frac{\pi n}2e^{\varphi n+\eta_n}\|P\|_{L^2(I\setminus F)}\le\frac{\pi n}2e^{\varphi n+\eta_n}\sup_{I\setminus F}|P|$
(as $|I\setminus F|\le1$). (b) Let $\mu=\int_{I\setminus F}|P|^2/\int_I|P|^2$ (if $\mu\ge x$ there is nothing to prove), $\lambda=\mu/x$ and
$G=\{t\in I\setminus F:|P(t)|^2>\lambda\|P\|^2_{L^2(I)}\}$. Chebyshev: $|G|\le\mu/\lambda=x$. With $E=F\cup G$: $0<|E|\le2x<x_0$ and
$\sup_{I\setminus E}|P|^2\le\lambda\|P\|_{L^2(I)}^2\le\lambda\sup_I|P|^2$. Q6 gives $e^{-2B(|E|)n-2\epsilon_n}\le\lambda=\mu/x$. $\square$

So Q6 is equivalent (up to the factor $x$ and $\log n$ terms) to the **$L^2$ concentration bound on an interval**: an $n$-term sum cannot put
more than a fraction $1-e^{-\varphi(x)n-o(n)}$ of its $L^2(I)$-mass on a set of measure $x$, with $\varphi(0+)=0$. This is exactly the
interval analogue of Nazarov's complete Turán lemma on $\mathbb T$ (his remark (i), 1995 preprint). Note (N) is *polynomial* in $n$; a Nikolskii
inequality deduced from Nazarov's Turán lemma would be exponential and useless here.

### 6.2 Remark L0 (geometric-mean form) [proved; elementary, probably folklore]
Let $A$ be the constant of Nazarov's measurable Turán lemma ($\sup_I|P|\le(A|I|/|F|)^{n-1}\sup_F|P|$; $A\le316$ in the 1993 paper) and
$a:=1+\log A<6.76$. For $P\in\mathcal E_n\setminus0$, $E\subset I$, $|E|=x<1$, with $\|P\|_{L^0(S)}:=\exp(\frac1{|S|}\int_S\log|P|)$:
$$\int_I\log\frac{\sup_I|P|}{|P|}\le a(n-1),\qquad\|P\|_{L^0(I)}\le e^{a(n-1)\frac x{1-x}}\|P\|_{L^0(I\setminus E)} .$$
*Proof.* $M=\sup_I|P|$, $u=\log(M/|P|)\ge0$. For $F_s=\{u\ge s\}=\{|P|\le e^{-s}M\}$ the lemma gives $M\le(A/|F_s|)^{n-1}e^{-s}M$, so
$|F_s|\le Ae^{-s/(n-1)}$; hence $\int_Iu=\int_0^\infty|F_s|ds\le\int_0^\infty\min(1,Ae^{-s/(n-1)})ds=(n-1)(1+\log A)$. Then
$\frac1{1-x}\int_{I\setminus E}\log|P|\ge\frac1{1-x}(\int_I\log|P|-x\log M)$, so $\log\frac{\|P\|_{L^0(I\setminus E)}}{\|P\|_{L^0(I)}}\ge\frac x{1-x}(\int_I\log|P|-\log M)\ge-\frac{x}{1-x}a(n-1)$. $\square$

This does **not** bear on Q6: $\|P\|_{L^0}$ and $\sup|P|$ can differ by $e^{cn}$. Example: $P=(1+e^{i\omega t})^{n-1}$, $\omega\in2\pi\mathbb Z$: geometric
mean $1$, sup $2^{n-1}$; yet its Q6 loss is only $\approx(n-1)\pi^2x^2/8$.

### 6.3 Failed routes (each checked to fail; recorded so nobody retries them blindly) [failed]
- **F1 $n$-sample methods** (Turán's power-sum lemma on a grid, Makai–de Bruijn): the factor $P_{m,n}\ge2^n-1$ forces $B(0+)\ge\log2$.
- **F2 Nazarov's 1993 Case 2** (derivative induction on $n$): loses a constant factor per frequency, $B\ge\log A>0$.
- **F3 Harmonic measure in a $\delta$-neighbourhood of $I$**: the growth of $P$ off the real line costs $\Lambda\delta$ and the
  measure-to-harmonic-measure conversion $\gtrsim\sqrt{x/\delta}$; the optimum is $\gtrsim\Lambda\sqrt{x}\cdot$const, useless for $\Lambda\gg n$.
- **F4 Zhang's weighted-energy method with an exceptional set.** His proof bounds $|g(1+\delta)|^2\le\alpha\mathcal E_\alpha(g)\sum_{m<k}\Phi_m(\delta)^2$
  with $\mathcal E_\alpha=\int_{-\infty}^1e^{\alpha(t-1)}|g|^2$, and controls $\mathcal E_\alpha$ by the mass on the window $W=[1-8k/\alpha,1]$. If $E\cap W\ne\emptyset$, the only
  available bound is $\int_{W\cap E}|g|^2\le|W\cap E|\sup|g|^2$, which is absorbed only if $\alpha k|W\cap E|e^{4\sqrt{\alpha\delta k}}\lesssim1$, i.e. $|E|\lesssim k^{-2}$.
  The method transfers to measurable $E$ only through an $L^2$ concentration bound, i.e. through Proposition E's (a) itself.
- **F5 Gram determinants / gap probabilities.** For $V=\mathrm{span}\{e^{i\rho_kt}\}$ and $T_S=P_V1_SP_V$: $\lambda_{\min}(T_{I\setminus F})\ge\det T_{I\setminus F}=\mathbb P(\text{DPP with kernel }K_V\text{ has no point in }F)$.
  Correct but far too weak: in the polynomial-like case the gap probability is $e^{-ck^2x}$ while $\lambda_{\min}\approx e^{-ck\sqrt x}$
  (many eigenvalues of $T_F$ near $1$ are all charged).
- **F6 Restriction to arithmetic progressions** ($P(t_0+j\tau)$ is a power sum in $j$). The discrete complete Turán lemma is false:
  on $\mathbb Z_N$, $N=nM$, the indicator of the subgroup $M\mathbb Z_N$ has exactly $n$ frequencies and support of density $1/n$. Any
  fibering argument must use the continuity of $P$ across fibres.
- **F7 Ingham / $L^2$ almost orthogonality**: needs separation $\gg1$ of all frequencies and loses $\sum|c_k|^2\ge M^2/n$; works only for $x\lesssim n^{-C}$.
- **F8 Dirichlet almost periods**: simultaneous $\epsilon$-periods of $n$ frequencies may require $\tau\sim\epsilon^{-n}\gg1$.
- **F9 Averaging the power-sum recurrence over random steps**: the averaged weights are exponentially large.
- **F10 Lemma CC for three lattice clusters with a sharper variation bound** ($P=q_0+e^{iDt}B'$, $B'=q_1+e^{iDt}q_2$). CC only needs the
  *negative* variation of $\arg B'$ on the stall set, and in the model $B'=q_1(1+re^{i\theta})$ ($\theta=Dt$, $q$'s frozen) it is $0$ where $r>1$ and
  $2\arcsin r\le\pi$ per period where $r<1$; that is at most $D/2$ per unit length against the rotation $D$. But the stall set has measure only
  $\ge\sqrt x$ (level set of the far side), and the negative variation concentrates near $\theta=\pi$, where $|1+re^{i\theta}|\approx1-r$ need not be small
  relative to the level $\lambda$ of the level-set argument, which is exponentially small in $n$. Also $\varphi=\arg(-q_0/(e^{iDt}B'))$ has stationary points whenever $\frac12\le r\le1$ (as
  $1+\frac{d}{d\theta}\arg(1+re^{i\theta})=\frac{1+2r^2+3r\cos\theta}{1+r^2+2r\cos\theta}$), and bounding $|\{|\varphi-\varphi_0|\le\eta'\}|$ near degenerate stationary points is a
  sublevel-set problem for $\varphi'$; the only available tool there is the Turán lemma, which loses exponentially. Phase filtering with absolute
  freezing errors (DFT over the shifts $t+k\tau/m$): see §5bis remark (d). (The three-cluster case is settled differently, by Theorem M, §5ter.)

### 6.4 The hard core and the smallest missing lemma [to prove]
**What remains.** By C1 (pointwise form, see below), P3, P4/P5 (conditional) and Theorem M, a counterexample family ($\sup_{I\setminus E}|P|\le e^{-cn}\sup_I|P|$,
$c$ fixed, $|E|\to0$) must have: $\Lambda(P)|E|\ge(c/7.2)^3(n-1)$; $E$ with unboundedly many components; $P$ not periodic of period $\le1$; frequencies
not contained in any bounded number of polynomial-like clusters (and, by Lemma RF, not splitting into boundedly many groups across gaps
$\gg n+\text{spreads}$ with Q6 for each group); at every scale with comparable gaps, cluster sizes $\gtrsim\log(1/|E|)$ (P9, P10), and on a
dense lattice an unbounded slow Lipschitz ratio (P8);
and — by C1 rescaled to any
window $K\ni t_*$, $K\subset I$ (spread $\Lambda|K|$, relative measure $x_K=|E\cap K|/|K|$; for $\Lambda|K|\le n-1$ one has $u\le x_K^{1/3}$) — $E$ must have
relative density $x_K\ge\min\{\frac18,(c/7.2)^3\}$ in **every** window $K\ni t_*$ with $\Lambda|K|\le n-1$, where $t_*$ is a maximum point.
(T1's proof bounds $\sup_K|P|/\sup_{K\setminus E}|P|$ for any window $K$; it uses $t_*$ only through $\sup_I|P|=\sup_K|P|$.)

**Separated polynomial-like clusters (Lemma M).**
$$P(t)=\sum_{c=1}^m e^{i\omega_ct}q_c(t),\qquad q_c\in\mathcal E_{n_c}\text{ with frequencies in }[0,\kappa(n_c-1)],\ \textstyle\sum n_c=n .$$
*Lemma M:* for every $\eta>0$ there are $\kappa_\eta,x_\eta>0$ with $\sup_I|P|\le e^{\eta n+o(n)}\sup_{I\setminus E}|P|$ for all such $P$ ($\kappa\le\kappa_\eta$) and $|E|\le x_\eta$.
*Status:* [proved for every fixed $m$ (Theorem M, §5ter), with $x_\eta$ depending on $m$]. With $m$ unrestricted it contains Q6 itself (take
$n_c=1$), so the open part is exactly: **unboundedly many clusters at mutually comparable separations** (no gap dominating the spreads of the groups
it separates, so Lemma RF cannot split off a bounded number of groups).
*Lattice-centred clusters* are settled by P8 (§5quater) when they are dense on the lattice ($m-1\le\kappa(n-1)$) and the slow Lipschitz ratio $L$
is bounded. Examples are
$A(e^{iDt})+tB(e^{iDt})$, which an earlier draft wrongly listed here as open, and $A(e^{iDt})+B(e^{iD't})$ with $|D'-D|\le\frac1{m-1}$.
With bounded cluster sizes (any slow parts, any $D$) they are settled by P9; this includes $\sum_{j<m}e^{ijDt}(a_j+b_je^{i\lambda_jt})$ with
irregular $\lambda_j\in[0,1]$.
*A concrete open instance:* **many large clusters on a lattice**,
$$P(t)=\sum_{j<m}e^{ijDt}h_j(t),\qquad h_j\in\mathcal E_s\ \text{with frequencies in }[0,\kappa s],\quad s\asymp m\asymp\sqrt n,$$
with $s\gg\log(1/x)$ and $s/x\ll D\ll e^{Cs}$. Here C1 (which needs $D\lesssim s/x$), Theorem M (bounded $m$) and P9 (which needs $s\lesssim\log(1/x)$ and
$D\ge e^{O(s)}$) all fail. In P9 the loss enters through the Nikolskii and Markov constants of a single cluster, $e^{O(s)}$; with polynomial
constants one would still need $C_2|I\setminus G|\ll1$, i.e. an $L^2$ concentration bound for the slow vector $h$ that is uniform in $s$.
P10 removes the lattice assumption for bounded sizes, so the same instance with $\omega_j$ at arbitrary positions with comparable gaps is open
exactly when the clusters are large. Hierarchical arrangements are also open: unboundedly many super-clusters separated by gaps $\gg$ their
widths, each made of unboundedly many small clusters. There P10 applies inside a super-cluster but not across super-clusters, whose size is
unbounded, and Theorem M needs boundedly many super-clusters.
- For $D\to\infty$ with $E$ *fixed*, Lemma M holds with the polynomial-like rate: the phases $(\omega_ct)_c$ wind fast, so on every
  neighbourhood of a density point of $I\setminus E$ the sup of $|P|$ tends to $\sup_\phi|\sum_ce^{i\phi_c}q_c(t)|$ over the closure of the phase
  orbit, and for each fixed phase vector $t\mapsto\sum_ce^{i\phi_c}q_c(t)$ is polynomial-like (frequencies in $[0,\kappa(n-1)]$), so T2 applies.
  [heuristic; the limit interchange is routine but not written]
- The difficulty is $E=E_D$ adapted to the fast scale $1/D$: it may remove, near $t_*$, exactly the phases where the clusters add up.
  For boundedly many groups this is handled by Lemma RF: continuity is used inside windows of length $\asymp1/D$, relative to the local size of
  each slow factor (F6 shows that some use of continuity across fibres $t_0+\frac{2\pi}D\mathbb Z$ is unavoidable).
- For unboundedly many groups the missing ingredient is a *complete* Turán lemma ($e^{o(k)}$ loss) at the fast scale, for $k$-term sums with
  $\gamma$-separated frequencies on windows of Ingham length $\asymp1/\gamma$, combined with relative freezing at a cost polynomial (not
  exponential) in $1/\epsilon_0$. For lattice-centred clusters, P9 reduces the problem to the slow vector $h(s)=(h_j(s))_j$. What is missing
  there is a bound $\int_{I\setminus G}\|h\|^2\le\frac12\int_I\|h\|^2$ for $|I\setminus G|$ small, with errors relative to the local mass, uniform in the
  cluster size. Configurations with many comparable clusters
  are also where a counterexample, if any, should be sought (numerics §7, including three lattice clusters, found none).

## 7. Numerics [numerical] (evidence only; `code_A/search.py`, `code_A/explore.py`, `code_A/explore3.py`; outputs `code_A/explore_out.txt`, `code_A/explore3_out.txt`)
Method. Grid $t_i=(i+\frac12)/N$ on $I$ ($N=3000$–$4000$); fixed frequency configuration (coalesced clusters are represented exactly by the
closure basis $T_j(2t-1)e^{iw_ct}$, $j<$ multiplicity); alternating maximisation: for fixed $E$ (a set of $\lceil xN\rceil$ grid cells), maximise
$\mathrm{Re}P(t_{i_*})$ subject to $|P(t_i)|\le1$ off $E$ (SOCP, CLARABEL); then replace $E$ by the top-$\lceil xN\rceil$ superlevel cells of $|P|$; starts: end
interval, centred interval, random union of 8 intervals. $R$ = best ratio found, $T=T_{n-1}(\frac{1+x}{1-x})$ (polynomial value, T2).
Sanity: the pure polynomial cluster reproduces $R/T=1.0000$–$1.0002$ ($x=0.02$, $n=3..6$).

Results ($N=4000$; gap $w$ over 32 values in $[2,200]$, outliers at $w,2.3w$ over 16 of them, AP spacing over 24 values in $[0.5,12]$,
15 random configurations; 20 alternating iterations from each start; best over the scan; $R/T$ shown):

| family | $x=0.01$: $n=4$ | $n=6$ | $n=8$ | $x=0.04$: $n=4$ | $n=6$ | $n=8$ |
|---|---|---|---|---|---|---|
| cluster ($n-1$) + one outlier at distance $w$ | 1.095 ($w\approx101$) | 1.151 ($w\approx172$) | 1.118 ($w\approx186$) | 1.028 ($w\approx34$) | 0.996 | 0.998 |
| two equal clusters | 0.997 | 0.997 | 0.990 | 0.991 | 0.993 | 0.978 |
| cluster ($n-2$) + two outliers | 1.068 | 1.133 | 1.075 | 0.969 | 0.979 | 0.986 |
| arithmetic progression $w\cdot\{0,\dots,n-1\}$ (best at $w\le1.5$) | 0.999 | 0.998 | 0.971 | 0.997 | 0.995 | 0.970 |
| random frequencies (spreads 5–80) | 1.041 | 0.994 | 0.979 | 0.992 | 0.984 | 0.957 |

In every row the best $E$ found has **one component**. ($T=1.187,1.547,2.160$ at $x=0.01$; $1.836,3.863,8.572$ at $x=0.04$.)
`code_A/explore_out.txt` has the complete log.

Three lattice clusters (the case settled by Theorem M; `code_A/explore3.py`, output `code_A/explore3_out.txt`; centres $0,w,2w$, multiplicities
$(2,2,2)$ and $(3,3,2)$, $x=0.01$, $w\in\{5,20,50,100,200,400\}$; extra starts: combs adapted to the period $2\pi/w$): $R/T\le0.954$ ($n=6$) and
$\le0.962$ ($n=8$), decreasing to $0.65$–$0.74$ for $w\ge200$. For $w\ge100$ the best $E$ found has 2–8 components (a comb at the fast scale).

Reading. (i) In the five families of the table every optimum found is a **single interval** (at the end of $I$). For three lattice clusters
with large $w$ the optimiser does use fast-scale combs, but they stay $25$–$35\%$ below $T$.
(ii) Ratios above $T$ (at most $15.1\%$) come only from far outliers (the best random $n=4$ configuration is also three close frequencies
plus one far one) and match the interval phenomenon of the turan-constant paper, Proposition `prop:outlier` there
($|c|\le\sup_J|p|$ and $\sup_I|p|\le B\sup_J|p|+(B+1)|c|$, $B=\sup_I|q|/\sup_J|q|$): an outlier raises the constant by a bounded factor, not the
rate; P6 is the measurable-set version. (iii) Small $n$ only ($n\le8$, so at most 4 clusters of size $\ge2$); this cannot probe the open regime
of many comparable clusters with $\Lambda|E|\gg n$ (it would need $n$ and the grid size $N\gg\Lambda$ far beyond SOCP reach).
