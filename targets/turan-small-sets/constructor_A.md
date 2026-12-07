# Constructor A — W001-Q6 (N234): Turán's lemma with exponent B(|E|)n, B(0+)=0

Version 1 (first save). Notation as in `NOTE.md` §2: $\mathcal E_n$, active frequencies, spread $\Lambda=\Lambda(P)$, $I=[0,1]$,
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
| G | Remaining gap: measurable $E$ with many components and $\Lambda|E|\gtrsim n$ (non-periodic); smallest missing lemma in §6 | [open] |

What T1/C1/T2 say about a counterexample: it must have $\Lambda(P)|E|\ge c\,n$ (spread at least of order $n/|E|$); with P4/P5
(conditional) also $E$ must have unboundedly many components as $|E|\to0$; with P3, $P$ must not be periodic of period $\le1$.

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

## 6. The remaining gap (first pass) — to be expanded
By C1, P3–P5 the hard core is: $E$ measurable with many components at a fine scale, $\Lambda(P)|E|\gtrsim n$, $P$ not periodic.
Expected truth: $B(x)\asymp\sqrt x$ (lower bound $L(x)$). The L² form ($\|P\|_{L^2(I)}\le e^{\varphi(|E|)n}\|P\|_{L^2(I\setminus E)}$, Nazarov's
remark (i)) would imply Q6 via a polynomial Nikolskii inequality for $\mathcal E_n$; the $L^0$ form is elementary (see §6.1, to be written).
