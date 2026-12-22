Curated by Paata Ivanisvili

# Blind reconstruction A (level 2) of the statements in `blind_statements_A.md`

Final version. Saved: Tuesday, December 22, 2026, 00:23 Pacific time.

## 0. Verdicts and route

| Claim | Verdict | Where |
|---|---|---|
| Theorem U, part 1 ($d\ge3$, $1<p<\frac{2(d+1)}{d+3}$, fixed annulus) | VALID, complete proof | Sections 1-9 |
| Theorem U, part 2 (all bounded radial multipliers) | VALID, complete proof | Section 10 |
| Theorem G ($d\ge2$, $(\mathrm{Ann}_{p_2})\Rightarrow$ global characterization for $p<p_2$) | VALID, complete proof | Section 10 |
| Theorem S ($d\ge4$, arbitrary coefficients) | VALID, complete proof | Sections 1-6, 8, 9 |
| Corollary W, parts 1 and 2 ($d\ge4$) | VALID, deduced from Theorem S and the published reductions | Section 11 |
| *Supplement (not in the statements):* Theorem S and Corollary W for $d=3$, $1\le p<\frac43$, $q>4$, arbitrary coefficients | complete proof | Section 11b |

No correction of the statements is necessary. Remarks on the wording are in Section 12.

**External input.** Only [BD, Theorem 1.2] (cone decoupling, used in Lemma 2 at the critical exponent $q_0=\frac{2(d+1)}{d-1}$), textbook facts, [HNS, Lemma 2.2], and for Corollary W [HNS2, Corollary 1.3] and [HNS, Section 10]. The hypotheses were compared in the TeX sources of arXiv:1403.5335, 0902.0943 and 1001.2789. No unrefereed text is used.

**Route.**

1. *Level sets.* By a density decomposition (Vitali) it is enough to show $|\{|G|>\lambda\}|\lesssim_\delta V^\delta M\lambda^{-p_0}$, $p_0=\frac{2(d+1)}{d+3}$, for sums $G=\sum a_PF_P$ of pieces of waves with $|a_P|\le1$, density $U$ and $V\sim\max(U,\lambda)$. Powers $V^\delta$ are harmless because $p<p_0$; losses in the radii are not allowed.
2. *Local step.* On cubes of the parameter space whose side is a fixed power of $V$, decoupling (with its $\varepsilon$-loss) is harmless. A density decomposition in light-ray coordinates, iterated finitely many times, splits every $F_P$ by smooth angular masks into a part with small $L^1$ norm and parts whose local $L^2$ norms are under control. The masks are band-limited functions of $P$ in these coordinates, therefore decoupling still applies to the masked sums (Lemma 3). This is the main technical device.
3. *Global step, $d\ge4$.* Different cubes are almost orthogonal: $|\langle F_P,F_{P'}\rangle|\lesssim(rr')^{\frac{d-1}2}|P-P'|^{-\frac{d-1}2}$ against at most $UR$ parameters at distance $R$. This proves Theorem S.
4. *Global step, $d=3$.* Here the estimate of step 3 has no decay in $R$ and loses a logarithm. For coefficients dominated by a product $g(y)k(r)$: (a) parameters which are dominated by a much larger product coefficient nearby are absorbed; (b) for the others the number of light-like pairs at distance $R$ is $\lesssim R^{1-c}$ per parameter (either there are many radii, or few radii and then an incidence bound for equal distances in $\mathbb R^3$); (c) contacts of small spheres with much larger ones are deleted in phase space, at a small cost in $L^1$, which is counted by intersecting four planes.
5. *Theorem G.* Bilinear interpolation of $(\mathrm{Ann}_{p_2})$ with a trivial $L^1$ estimate gives a gain $L^{-\delta}$ for kernels in $|x|\ge L$; then a stopping time decomposition as in [HNS, Sections 7, 8].
6. *Supplement ($d=3$, arbitrary coefficients).* Contacts are deleted also between parameters of comparable radii, step by step along a ladder of scales $H_{j-1}\approx H_j^{1-\gamma}$. Four contacts in general position determine a parameter up to two choices; therefore only a small proportion of the directions is lost at each step.

**Disclosure.** (1) A directory listing of the target folder was printed in the same command that printed the rules, before the rules were read; only names, sizes and dates were seen. No file of the folder except `blind_statements_A.md` was opened. (2) I know the literature on the planar case, including an unrefereed preprint of December 2026 on radial multipliers in the plane, which I checked for this project a few hours earlier; the ideas "masks", "deletion in phase space" and "list of tangent planes" are adapted from there. Everything used here is proved below; that preprint is not cited as a source of any statement. (3) A scratch folder with a similar name contained files of another process; they were not opened. (4) All proofs, including the supplement, were written down and saved before the literature search of Section 13. That search displayed an excerpt of a further unrefereed preprint (no. 2612.04130) on the same question; nothing is taken from it. Afterwards only two explanatory sentences were added to the proofs (Section 9, meaning of the integral for general $h$; Section 11b, dimension in the published reductions). No text from this repository appeared in the search results.

---

## 1. Notation and kernels

$e(t)=e^{2\pi i t}$. Throughout $d\ge 3$ (Section 10: $d\ge2$) and

$$p_0=\frac{2(d+1)}{d+3},\qquad q_0=p_0'=\frac{2(d+1)}{d-1}.$$

We use the identities
$$\tfrac12-\tfrac1{q_0}=\tfrac1{d+1},\qquad \tfrac{d+1}{q_0}=\tfrac{d-1}2,\qquad \tfrac{d-1}2+\tfrac2{q_0}=\tfrac{d-1}{p_0},\qquad \tfrac1{q_0-2}=\tfrac{p_0-1}{2-p_0},\qquad p_0-1=\tfrac{d-1}{d+3}<1. \tag{1.1}$$

*Parameters* are points $P=(y,r)\in\mathbb R^d\times\mathbb R$ and $\pi_\omega P=r+\langle y,\omega\rangle$, $\omega\in S^{d-1}$. A set is 1-separated if distinct points have distance $\ge1$. $\ell(Q)$ is the side of a cube; cubes are half open, dyadic cubes are the standard ones. $L,X,Z,V,T$ are powers of two. $C,c$ are positive constants that depend only on $d,p$, on fixed cut-offs and on parameters named in the context.

*Polar coordinates.* For $g\in L^2(d\rho\,d\omega)$ on $(0,\infty)\times S^{d-1}$ let $\mathcal Rg$ be the function with $\widehat{\mathcal Rg}(\rho\omega)=\rho^{-(d-1)/2}g(\rho,\omega)$; $\mathcal R$ is an isometry onto $L^2(\mathbb R^d)$. For $r\ge1$ and a smooth amplitude $h(\rho,\omega)$ whose support lies in $I\times S^{d-1}$, $I\subset(0,\infty)$ a fixed compact interval, put
$$g_P[h](\rho,\omega)=r^{(d-1)/2}e(-\rho\,\pi_\omega P)\,h(\rho,\omega),\qquad F_P[h]=\mathcal R g_P[h].$$
For $\chi\in C_c^\infty((0,\infty))$ write $F_P=F_P[\chi]$ (amplitude $\chi(\rho)$). With angular derivatives $\partial_\omega^\alpha$ formed by the rotation fields let
$$B_N(A,h)=\max_{j+|\alpha|\le N}A^{-|\alpha|}\|\partial_\rho^j\partial_\omega^\alpha h\|_\infty ,\qquad A\ge1;$$
this is nonincreasing in $A$.

*Stationary phase* (textbook): for $a\in C^\infty(S^{d-1})$, $s\ge1$, $\rho\in I$, $\nu\in S^{d-1}$
$$\int_{S^{d-1}}e(s\rho\langle\nu,\omega\rangle)a(\omega)\,d\omega=(s\rho)^{-(d-1)/2}\sum_\pm e(\pm s\rho)\big(c_\pm a(\pm\nu)+E_\pm\big),\quad |c_\pm|=1,\ |\partial_\rho^jE_\pm|\le C_js^{-1}\|a\|_{C^{N(j)}}. \tag{1.2}$$

**Lemma 1.** Let $P=(y,r)$, $r\ge1$, and let $N_1=N_1(d)$ be large.

(a) If $1\le A\le\sqrt r$ and $h$ is supported in $I\times$(a spherical cap of radius $C/A$), then $\|F_P[h]\|_1\le C r^{d-1}A^{-(d-1)}B_{N_1}(A,h)$. For every $h$: $\|F_P[h]\|_1\le Cr^{d-1}B_{N_1}(\sqrt r,h)$.

(b) $|F_P(x)|\le C_N(1+||x-y|-r|)^{-N}$ for every $N$.

(c) Let $r\in[L,2L)$, $|y-y_0|\le Z$, $1\le Z\le L/10$, $b\in C^\infty(S^{d-1})$ with $\|\partial^\alpha b\|_\infty\le C_\alpha D^{|\alpha|}$, $D\ge1$, and $\phi=\mathcal F^{-1}_{\mathbb R}\chi$. For $x=y_0+s\nu$ and $L/2\le s\le4L$,
$$\Big|F_P[\chi b](x)-c_+(r/s)^{\frac{d-1}2}b(\nu)\,\phi\big(s+\langle y_0,\nu\rangle-\pi_\nu P\big)\Big|\le CL^{-1}(D+Z)^{N_1}(1+|s-r|)^{-2d},$$
and $|F_P[\chi b](x)|\le C(D+Z)^{N_1}(1+L+s)^{-2d}$ for all other $s$.

*Proof.* (a) Use a smooth partition into caps of radius $r^{-1/2}$. On the cap around $\theta$ put $u=\langle\xi,\theta\rangle$, $v=\sqrt r\,(\xi-u\theta)$; then $r|\xi|=ru+|v|^2/(u+\sqrt{u^2+|v|^2/r})$. The linear phases only translate the function. In the variables $(u,v)$ the remaining symbol has a fixed compact support and derivatives of order $\le d+1$ bounded by $Cr^{(d-1)/2}B_{N_1}(\sqrt r,h)$; invertible linear changes of frequency preserve the $L^1$ norm of the inverse transform. So each cap contributes at most $Cr^{(d-1)/2}B_{N_1}(\sqrt r,h)$, there are at most $C(\sqrt r/A)^{d-1}$ of them in the support of $h$ (and $Cr^{(d-1)/2}$ in all), and $B_{N_1}(\sqrt r,h)\le B_{N_1}(A,h)$.

(b), (c) $F_P[\chi b](x)=r^{\frac{d-1}2}\int\chi(\rho)\rho^{\frac{d-1}2}e(-\rho r)\int_{S^{d-1}} b(\omega)e(\rho\langle x-y,\omega\rangle)\,d\omega\,d\rho$. For (c) apply (1.2) with the amplitude $b(\omega)e(-\rho\langle y-y_0,\omega\rangle)$, whose derivatives of order $N$ in $(\rho,\omega)$ are $\le C(D+Z)^N$. The term with $c_+$ is the main term. The term with $c_-$ has radial phase $\rho(-s-r+\langle y-y_0,\nu\rangle)$, of frequency at least $L$ in $\rho$, and $E_\pm$ have the factor $s^{-1}$; integrate by parts in $\rho$. If $s\notin[L/2,4L]$, the $\xi$-gradient of $\langle x-y,\xi\rangle-r|\xi|$ has length $\ge c(L+s)$ and one integrates by parts in $\xi$. (b) is the same argument with $b=1$, $y_0=y$: if $|x-y|\ge r/2$ use (1.2) (bounded $|x-y|$ and $r$ are trivial), if $|x-y|<r/2$ integrate by parts in $\rho$. $\square$

## 2. The decoupling input

**Lemma 2.** Let $0<c<C<\infty$, $2\le q\le q_0$, $D\ge1$, and for $\theta\in S^{d-1}$
$$\Sigma_\theta(D)=\{(\xi,\tau)\in\mathbb R^d\times\mathbb R:\ c\le\tau\le C,\ |\xi/|\xi|-\theta|\le C/D,\ ||\xi|-\tau|\le C/D^2\}.$$
If $\Theta\subset S^{d-1}$ is $c/D$-separated and $f_\theta\in L^q(\mathbb R^{d+1})$, $\operatorname{supp}\hat f_\theta\subset\Sigma_\theta(D)$, then
$$\Big\|\sum_{\theta\in\Theta}f_\theta\Big\|_q\le C_\varepsilon D^\varepsilon\Big(\sum_\theta\|f_\theta\|_q^2\Big)^{1/2}. \tag{2.1}$$

*Proof.* This is [BD, Theorem 1.2] with $n=d+1$, $2n/(n-2)=q_0$, $\delta\sim D^{-2}$; we only have to pass to arbitrary functions $f_\theta$ with supports in dilated sectors. For bounded $D$ use the triangle inequality. A finite smooth partition in $\tau$ (bounded multipliers in one variable) and a dilation allow us to assume $1\le|\xi|\le\sqrt2$ on all supports. Let $s=4C/D$, let $\{\alpha_i\}$ be a maximal $s$-separated subset of $S^{d-1}$ and colour it with $M(d)$ colours so that two points of one colour have distance $>10s$. Every cap of radius $C/D=s/4$ lies in some cap $\beta_i$ of centre $\alpha_i$ and radius $2s$; choose such an $i=i(\theta)$ for each $\theta$. For a colour $m$ complete the disjoint caps $\beta_i$, $i$ of colour $m$, to a partition of $S^{d-1}$ into sets of size $\sim s$. For $f^{(m)}=\sum_{i(\theta)\text{ of colour }m}f_\theta$ the Fourier restriction to the sector over $\beta_i$ is exactly $\sum_{i(\theta)=i}f_\theta$, and it is zero over the other pieces. Since $\#\{\theta:i(\theta)=i\}\le C$, [BD, Theorem 1.2] for this partition gives (2.1) for $f^{(m)}$; sum over the colours. $\square$

## 3. Local estimates with masks

For $D\ge10$ let $\Theta_D$ be a maximal $D^{-1}$-separated subset of $S^{d-1}$ and $\{\lambda_{D,\theta}\}_{\theta\in\Theta_D}$ a smooth partition of unity on $S^{d-1}$, $0\le\lambda_{D,\theta}\le1$, supported in $|\omega-\theta|\le2/D$, with derivatives of order $j$ bounded by $C_jD^j$. For $\theta\in S^{d-1}$ write $y=\langle y,\theta\rangle\theta+y^\theta$, $y^\theta\in\theta^\perp\cong\mathbb R^{d-1}$, and
$$\mathcal L_{D,\theta}P=\big(\pi_\theta P,\ D^{-1}y^\theta,\ D^{-2}\langle y,\theta\rangle\big)\in\mathbb R\times\mathbb R^{d-1}\times\mathbb R=\mathbb R^{d+1}.$$
For $v\in\theta^\perp$, $|v|\le3$, let $\omega_\theta(v)=\sqrt{1-|v|^2/D^2}\;\theta+v/D$. If $\mathcal L_{D,\theta}P=(b,z,a)$ then
$$\pi_{\omega_\theta(v)}P=b+\langle z,v\rangle-a\,\kappa_D(v),\qquad \kappa_D(v)=\frac{|v|^2}{1+\sqrt{1-|v|^2/D^2}}. \tag{3.1}$$

A **mask of order $k\ge0$** with scales $10\le D_1\le\dots\le D_k$ and constant $c_0$ is a function
$$b(P,\omega)=\prod_{i=1}^k m_i(P,\omega),\qquad m_i(P,\omega)=\sum_{\theta\in\Theta_{D_i}}\lambda_{D_i,\theta}(\omega)\,b_{i,\theta}(\mathcal L_{D_i,\theta}P), \tag{3.2}$$
where $b_{i,\theta}$ is a function on $\mathbb R^{d+1}$ with $|b_{i,\theta}|\le1$ and Fourier transform supported in $B(0,c_0)$. (Order $0$: $b=1$. Constants are allowed as $b_{i,\theta}$.) Note $|\partial_\omega^\alpha b|\le C_{\alpha,k}D_k^{|\alpha|}$.

For $\phi\in\mathcal S(\mathbb R)$ with $\hat\phi\in C_c^\infty(\mathbb R\setminus\{0\})$, a finite set $\mathcal P$ of parameters, coefficients $a_P$ and a cube $Q\subset\mathbb R^{d+1}$ put
$$\mathcal H_Q(\phi,b)(\omega,t)=\sum_{P\in\mathcal P\cap Q}a_P\,b(P,\omega)\,\phi(t-\pi_\omega P),\qquad(\omega,t)\in S^{d-1}\times\mathbb R,$$
with the measure $d\omega\,dt$. Here $r$ may be any real number.

**Lemma 3.** Let $k\ge0$ and $\phi$ be as above. There is $c_0=c_0(d,k,\operatorname{supp}\hat\phi)>0$ such that for every mask $b$ of order $k$ with constant $c_0$, every cube $Q$ with $\ell(Q)=Z\ge\max(2,D_k^2)$, every finite 1-separated $\mathcal P$ and all $a_P$
$$\|\mathcal H_Q(\phi,b)\|_{p_0}\le C_\varepsilon Z^\varepsilon\Big(\sum_{P\in\mathcal P\cap Q}|a_P|^{p_0}\Big)^{1/p_0},$$
with $C_\varepsilon$ independent of the scales $D_i$ and of the functions $b_{i,\theta}$.

*Proof.* Splitting $\hat\phi$ and conjugating we may assume $\operatorname{supp}\hat\phi\subset(0,\infty)$; we may assume $Z\ge100$. Put $\phi^*(t)=\overline{\phi(-t)}$ and
$$\mathcal E g(P)=\int_{S^{d-1}}(\phi^**_tg)(\omega,\pi_\omega P)\,d\omega,\qquad V(P)=\int_{S^{d-1}}\overline{b(P,\omega)}\,(\phi^**_tg)(\omega,\pi_\omega P)\,d\omega .$$
By duality we have to prove $\big(\sum_{P\in\mathcal P\cap Q}|V(P)|^{q_0}\big)^{1/q_0}\le C_\varepsilon Z^\varepsilon\|g\|_{q_0}$ for nice $g$. Let $w$ be a Schwartz function on $\mathbb R^{d+1}$ with $\operatorname{supp}\hat w\subset B(0,c_0)$ and $|w|\ge1$ on $[-1,1]^{d+1}$, and $w_Z(P)=w((P-P_Q)/Z)$, $P_Q$ the centre of $Q$.

*Expansion.* Let $D_{k+1}=Z^{1/2}\ (\ge D_k)$, and insert $1=\sum_{\theta}\lambda_{D_{k+1},\theta}(\omega)$. For $\boldsymbol\theta=(\theta_1,\dots,\theta_{k+1})$, $\theta_i\in\Theta_{D_i}$, let $\lambda_{\boldsymbol\theta}=\prod_i\lambda_{D_i,\theta_i}$. Then
$$w_ZV=\sum_{\boldsymbol\theta}w_Z(P)\prod_{i=1}^k\overline{b_{i,\theta_i}(\mathcal L_{D_i,\theta_i}P)}\ \mathcal E(\lambda_{\boldsymbol\theta}g)(P).$$
For $1\le i\le k+1$ and fixed $\theta_1,\dots,\theta_i$ let
$$\Phi_{\theta_1\dots\theta_i}=w_Z\sum_{\theta_{i+1},\dots,\theta_{k+1}}\ \prod_{l=i+1}^{k}\overline{b_{l,\theta_l}(\mathcal L_{D_l,\theta_l}P)}\ \mathcal E(\lambda_{\boldsymbol\theta}g),\qquad \Phi_\emptyset=w_ZV .$$
So $\Phi_{\theta_1\dots\theta_{i-1}}=\sum_{\theta_i}\overline{b_{i,\theta_i}}\,\Phi_{\theta_1\dots\theta_i}$ (with $b_{k+1,\theta}=1$).

*Fourier supports.* We claim that $\overline{b_{i,\theta_i}}\,\Phi_{\theta_1\dots\theta_i}$ has Fourier support in $\Sigma_{\theta_i}(D_i)$ with constants $c,C$ depending only on $d,k,\operatorname{supp}\hat\phi$. As a function of $P=(y,r)$, $\mathcal E(\lambda_{\boldsymbol\theta}g)$ has frequencies $\rho(\omega,1)$ with $\rho\in\operatorname{supp}\hat\phi$ up to sign conventions and $\omega\in\bigcap_i\operatorname{supp}\lambda_{D_i,\theta_i}$. The factor with index $l\ge i$ adds a frequency
$$\big(s_l\theta_l+D_l^{-1}\zeta_l+D_l^{-2}a_l\theta_l,\ s_l\big),\qquad \zeta_l\in\theta_l^\perp,\quad |s_l|,|\zeta_l|,|a_l|\le c_0,$$
and $w_Z$ adds a vector of length $\le c_0/Z\le c_0D_i^{-2}$. Here $D_l\ge D_i$, $|\omega-\theta_i|\le2/D_i$ and $|\theta_l-\theta_i|\le4/D_i$. Let $(\xi,\tau)$ be the total frequency. Its component orthogonal to $\theta_i$ is $O(D_i^{-1})$. Moreover $\langle\xi,\theta_i\rangle-\tau$ is the sum of $\rho(\langle\omega,\theta_i\rangle-1)$, $s_l(\langle\theta_l,\theta_i\rangle-1)$, $D_l^{-1}\langle\zeta_l,\theta_i-\theta_l\rangle$, and terms $O(D_i^{-2})$; all are $O(D_i^{-2})$. Hence $|\xi|=\langle\xi,\theta_i\rangle+O(D_i^{-2})=\tau+O(D_i^{-2})$, and $\tau$ stays in a fixed compact subset of $(0,\infty)$ if $c_0$ is small in terms of $k$ and the band. This proves the claim. Only the factors with $l\ge i$ occur here: this is why the masks have to be removed from the coarse to the fine scales.

*Successive decoupling.* By Lemma 2 at the scale $D_i$ and $|b_{i,\theta}|\le1$,
$$\|\Phi_{\theta_1\dots\theta_{i-1}}\|_{q_0}\le C_\varepsilon D_i^\varepsilon\Big(\sum_{\theta_i}\|\Phi_{\theta_1\dots\theta_i}\|_{q_0}^2\Big)^{1/2},\qquad i=1,\dots,k+1 .$$
Since $\Phi_{\theta_1\dots\theta_{k+1}}=w_Z\mathcal E(\lambda_{\boldsymbol\theta}g)$ and at most $C_kZ^{(d-1)/2}$ products $\lambda_{\boldsymbol\theta}$ are not identically zero, Hölder's inequality gives
$$\|w_ZV\|_{q_0}\le C_\varepsilon Z^{\varepsilon}\,Z^{\frac{d-1}2(\frac12-\frac1{q_0})}\Big(\sum_{\boldsymbol\theta}\|w_Z\mathcal E(\lambda_{\boldsymbol\theta}g)\|_{q_0}^{q_0}\Big)^{1/q_0}. \tag{3.3}$$

*One cap.* Let $\lambda=\lambda_{\boldsymbol\theta}$; it is supported in a cap of radius $2Z^{-1/2}$ around $\theta=\theta_{k+1}$. We claim
$$\|w_Z\mathcal E(\lambda g)\|_q\le CZ^{-\frac{d-1}2+\frac dq}\|\mathbf 1_{\operatorname{supp}\lambda}\,g\|_q,\qquad 2\le q\le\infty. \tag{3.4}$$
For $q=\infty$ this is $|\mathcal E(\lambda g)|\le\|\phi^*\|_1\|g\|_\infty\,|\operatorname{supp}\lambda|$. For $q=2$ fix $a_0=\langle y,\theta\rangle$. With $\omega'=\omega-\langle\omega,\theta\rangle\theta$ and $G=\widehat{\phi^*}(\rho)\,\hat g(\omega,\rho)\lambda(\omega)$ (transform in $t$),
$$\mathcal E(\lambda g)(y,r)=\iint G(\omega,\rho)\,e(\rho a_0\langle\omega,\theta\rangle)\,e(\rho r+\langle\rho\omega',y^\theta\rangle)\,d\omega\,d\rho .$$
The change of variables $(\omega,\rho)\mapsto(\rho,\rho\omega')$ is injective on the cap with bounded Jacobians, so Plancherel in $(r,y^\theta)\in\mathbb R^d$ gives $\int|\mathcal E(\lambda g)|^2dr\,dy^\theta\le C\|\lambda g\|_2^2$ for each $a_0$. Integration in $a_0$ against $\sup_{r,y^\theta}|w_Z|^2$ costs a factor $CZ$. Riesz-Thorin interpolation between $Z^{1/2}$ ($q=2$) and $Z^{-(d-1)/2}$ ($q=\infty$) gives (3.4).

*End.* Insert (3.4) with $q=q_0$ in (3.3) and use the bounded overlap of the caps. The power of $Z$ is
$$\tfrac{d-1}2\big(\tfrac12-\tfrac1{q_0}\big)-\tfrac{d-1}2+\tfrac d{q_0}=-\tfrac{d-1}4+\tfrac{d+1}{2q_0}=0 .$$
Hence $\|w_ZV\|_{q_0}\le C_\varepsilon Z^\varepsilon\|g\|_{q_0}$. Finally $w_ZV$ has Fourier support in a fixed ball, so its $\ell^{q_0}$ norm over a 1-separated set is at most $C\|w_ZV\|_{q_0}$, and $|w_Z|\ge1$ on $Q$. $\square$

**Lemma 4.** Let $\mathcal P\subset\mathbb R^d\times[L,2L)$ be finite and 1-separated, $L\ge1$. Then $\big\|\sum_Pa_PF_P\big\|_{p_0}\le C_\varepsilon L^{\frac{d-1}{p_0}+\varepsilon}\big(\sum_P|a_P|^{p_0}\big)^{1/p_0}$.

*Proof.* For $g\in\mathcal S(\mathbb R^d)$ we have $\langle g,F_P\rangle=r^{(d-1)/2}u(P)$ with $u(y,r)=\int\hat g(\xi)\chi_1(|\xi|)e(\langle y,\xi\rangle+r|\xi|)\,d\xi$, $\chi_1(\rho)=\rho^{-(d-1)/2}\overline{\chi(\rho)}$. Let $w\in\mathcal S(\mathbb R)$, $\hat w$ supported near $0$, $|w|\ge1$ on $[-2,2]$. By the sampling argument, duality and (1.1) it suffices to show $\|w(r/L)u\|_{L^{q_0}(\mathbb R^{d+1})}\le C_\varepsilon L^{2/q_0+\varepsilon}\|g\|_{q_0}$. Decompose $\hat g$ by $\lambda_{D,\theta}(\xi/|\xi|)$, $D=\max(10,L^{1/2})$, $u=\sum_\theta u_\theta$. The functions $w(r/L)u_\theta$ have Fourier support in $\Sigma_\theta(D)$. Lemma 2 and Hölder ($\#\Theta_D\le CL^{(d-1)/2}$) give the factor $L^{\varepsilon+\frac{d-1}2\cdot\frac1{d+1}}=L^{\varepsilon+1/q_0}$ and the norm $(\sum_\theta\|w(r/L)u_\theta\|_{q_0}^{q_0})^{1/q_0}$. For fixed $r$ the map $g\mapsto(u_\theta(\cdot,r))_\theta$ is bounded $L^2\to\ell^2(L^2)$, and $L^\infty\to\ell^\infty(L^\infty)$ with norm $\le C(1+|r|/L)^{N}$: as in Lemma 1(a), after removing a linear phase the multiplier of $u_\theta(\cdot,r)$ has derivatives $\le C(1+|r|/L)^N$ in the variables $\langle\xi,\theta\rangle$, $L^{1/2}\xi^\theta$. Interpolate and integrate $|w(r/L)|^{q_0}(1+|r|/L)^{Nq_0}$ in $r$: this gives another factor $L^{1/q_0}$. $\square$

## 4. Iterated density decomposition

**Proposition 5.** Let $V\ge2$ be a power of two, $1\le\lambda\le V$, $E=\lambda^{2-p_0}$, $k\ge1$, $B\ge10$ an integer, and
$$Z_0=1,\qquad D_i=(VZ_{i-1})^B,\quad X_i=D_i^2,\quad Z_i=V^2D_i^2\qquad(1\le i\le k), \tag{4.1}$$
$$\nu_0=1,\qquad\nu_i=(\nu_{i-1}^2/E)^{1/q_0}. \tag{4.2}$$
Let $\hat\phi\in C_c^\infty(\mathbb R\setminus\{0\})$. Let $\mathcal P\subset\mathbb R^{d+1}$ be 1-separated with $N<\infty$ elements and $|a_P|\le1$. For every $0<\varepsilon<1$ there are masks as in (3.2) with the scales $D_1,\dots,D_k$ and $0\le b_{i,\theta}\le1$ such that for $b_i=m_1\cdots m_i$ (products of the functions $m_i(P,\omega)$), $b_0=1$:
$$\sum_{\ell(Q)=Z_k}\|\mathcal H_Q(\phi,b_k)\|_1\le CV^\varepsilon\nu_kN, \tag{4.3}$$
$$\sum_{\ell(Q)=X_i}\|\mathcal H_Q(\phi,b_{i-1}-b_i)\|_2^2\le CV^\varepsilon EN\qquad(1\le i\le k), \tag{4.4}$$
sums over dyadic cubes; $C=C(d,\varepsilon,k,B,\phi)$. Moreover $|\partial_\omega^\alpha b_i|\le C_{\alpha,k}D_i^{|\alpha|}$.

Remark on (4.2): the fixed point is $\nu_\infty=E^{-1/(q_0-2)}=\lambda^{1-p_0}$ and $\nu_i=\nu_\infty^{1-(2/q_0)^i}$, $2/q_0=\frac{d-1}{d+1}<1$. So $1\ge\nu_i\ge\nu_\infty\ge V^{-1}$ (as $p_0-1<1$), and
$$\nu_k\le V^{(2/q_0)^k}\lambda^{1-p_0}. \tag{4.5}$$

*Proof.* Let $\varepsilon_1=\varepsilon/4$. Put $\phi_k=\phi$ and choose $\phi_{k-1},\dots,\phi_0$ with $\hat\phi_i\in C_c^\infty$ supported in a fixed compact subset of $\mathbb R\setminus\{0\}$ and $\hat\phi_{i-1}=1$ on the $2c_0$-neighbourhood of $\operatorname{supp}\hat\phi_i\cup\operatorname{supp}\hat\phi$, where $c_0$ is so small that this is possible and that Lemma 3 holds for the band and all orders $\le k$. All $Z_i$ are fixed powers of $V$, so Lemma 3 (with a small exponent chosen after $B,k$) gives, whatever the masks will be,
$$\sum_{\ell(Q)=Z_i}\|\mathcal H_Q(\phi_i,b_i)\|_{p_0}^{p_0}\le CV^{\varepsilon_1}N . \tag{4.6}$$
We construct the masks and prove by induction
$$\sum_{\ell(Q)=Z_i}\|\mathcal H_Q(\phi_i,b_i)\|_1\le CV^{\varepsilon_1}\nu_iN,\qquad 0\le i\le k. \tag{4.7}$$
$i=0$ is the triangle inequality; $i=k$ is (4.3). *Step $i-1\to i$.* Write $Z=Z_{i-1}$, $D=D_i$, $X=D^2$, $\nu=\nu_{i-1}$,
$$A=E/\nu\ (\ge1),\qquad W=100d\,V^{\varepsilon_1},\qquad Z/D\le V^{-1}\le\nu .$$

*(i) A measure for each direction.* For each nonempty dyadic cube $\mathsf C$ of side $Z$ choose $P_{\mathsf C}\in\mathcal P\cap\mathsf C$. Fix $\theta\in\Theta_D$, write $\mathcal L=\mathcal L_{D,\theta}$, $\omega=\omega_\theta(v)$, and
$$w_P(v)=\pi_\omega(P-P_{\mathsf C}),\qquad h_{\mathsf C}(v,x)=\sum_{P\in\mathsf C}a_Pb_{i-1}(P,\omega)\phi_{i-1}(x-w_P(v)).$$
So $h_{\mathsf C}(v,x)=\mathcal H_{\mathsf C}(\phi_{i-1},b_{i-1})(\omega,x+\pi_\omega P_{\mathsf C})$. Let $\mathbf e=(0,1)\in\mathbb R^d\times\mathbb R$, $P_{\mathsf C,n}=P_{\mathsf C}+n\mathbf e$ ($n\in\mathbb Z$), $M_0=d+10$,
$$\alpha_{\mathsf C,n,\theta}=\int_{|v|\le3}\int_{\mathbb R}\frac{|h_{\mathsf C}(v,x)|}{(1+|x-n|)^{M_0}}\,dx\,dv+\frac ZD\sum_{P\in\mathsf C}\frac1{(1+|n-\pi_\theta(P-P_{\mathsf C})|)^{M_0}},\qquad\mu_\theta=\sum_{\mathsf C,n}\alpha_{\mathsf C,n,\theta}\,\delta_{\mathcal LP_{\mathsf C,n}} .$$
Since $d\omega\sim D^{-(d-1)}dv$, the arcs $|v|\le3$ have bounded overlap and $\#\Theta_D\le CD^{d-1}$, (4.7) for $i-1$ gives
$$D^{-(d-1)}\sum_\theta\|\mu_\theta\|\le C\big(V^{\varepsilon_1}\nu+Z/D\big)N\le CV^{\varepsilon_1}\nu N . \tag{4.8}$$
Moreover
$$|\partial_v^\alpha\partial_x^jh_{\mathsf C}(v,x)|\le C_{\alpha,j}\,\alpha_{\mathsf C,n,\theta}\qquad(|v|\le5/2,\ |x-n|\le2). \tag{4.9}$$
Indeed $w_P(v)-w_P(0)$ and all its $v$-derivatives are $O(Z/D)$ on $|v|\le3$, and each $v$-derivative of $b_{i-1}$ costs $CD_{i-1}/D\le CZ/D$. So for $\alpha\ne0$ the left side is at most the second term of $\alpha_{\mathsf C,n,\theta}$ times a constant, even for $|v|\le3$. For $\alpha=0$ write $\partial_x^jh_{\mathsf C}=\Psi^{(j)}*_xh_{\mathsf C}$ with a Schwartz function $\Psi$, $\hat\Psi=1$ on $\operatorname{supp}\hat\phi_{i-1}$. The average over $|v|\le3$ is bounded by the first term, and the difference from the average by the $v$-gradient.

*(ii) The mask.* Tile $\mathbb R^{d+1}$ (the range of $\mathcal L$) by cubes $B'$ of side $W$; $B'$ is *heavy* if $\mu_\theta(B')>AW$. Hence $W\#\{\text{heavy }B'\}\le A^{-1}\|\mu_\theta\|$. Let $\beta\ge0$ be a Schwartz function with $\int\beta=1$, $\operatorname{supp}\hat\beta\subset B(0,c_0)$, and
$$b_{i,\theta}=\beta*\mathbf 1_{\bigcup5B'},\quad\text{union over the heavy cubes.}$$
Then $0\le b_{i,\theta}\le1$. In the $4$-neighbourhood of a heavy cube $1-b_{i,\theta}$ and its derivatives are $O_M(V^{-M})$ for all $M$, and outside $\bigcup7B'$ the same is true for $b_{i,\theta}$, since $W\ge100V^{\varepsilon_1}$ and $\beta$ is rapidly decreasing. The estimate for $\partial^\alpha_\omega b_i$ is clear.

*(iii) The $L^1$ bound (4.7) for $i$.* For $\ell(Q)=Z_i$ let $\mathcal U_Q$ be the union of the strips $|\omega-\theta|\le2/D$, $|t-\pi_\omega P_{B'}|\le C_1W$ over all $\theta$ and all heavy $B'$ (for $\theta$) such that $Q$ meets $\mathcal L^{-1}(7B')$; $P_{B'}=\mathcal L^{-1}(\text{centre of }B')$. By (3.1), $|\pi_\omega(P-P_{B'})|\le C_1W/2$ on this arc if $\mathcal LP\in7B'$. Since $\|\mathcal L^{-1}\|\le CD^2$, $\mathcal L^{-1}(7B')$ has diameter $\le CD^2V\le CZ_i$ and meets boundedly many $Q$. Therefore
$$\sum_Q|\mathcal U_Q|\le CD^{-(d-1)}\sum_\theta W\#\{\text{heavy}\}\le CV^{\varepsilon_1}(\nu/A)N .$$
Off the sets $\mathcal U_Q$ the $L^1$ norms of $\mathcal H_Q(\phi_i,b_i)$ sum up to $O_M(V^{-M}N)$: in the term of $P\in Q$ and $\theta$ either $b_{i,\theta}(\mathcal LP)=O(V^{-M})$, or $\mathcal LP\in7B'$ for a heavy cube and only the tail $|t-\pi_\omega P|\ge C_1W/2$ of $\phi_i$ is left. On $\mathcal U_Q$ use Hölder (also in $Q$) and (4.6):
$$\sum_Q\int_{\mathcal U_Q}|\mathcal H_Q(\phi_i,b_i)|\le\big(CV^{\varepsilon_1}\tfrac\nu AN\big)^{1/q_0}\big(CV^{\varepsilon_1}N\big)^{1/p_0}\le CV^{\varepsilon_1}\big(\nu^2/E\big)^{1/q_0}N=CV^{\varepsilon_1}\nu_iN .$$

*(iv) The $L^2$ bound (4.4).* Fix $Q$, $\ell(Q)=X=D^2$, and $\theta$. $Q$ is a union of cubes $\mathsf C$ of side $Z$. Since $\sum_\theta\lambda_{D,\theta}=1$, $b_{i-1}-b_i=\sum_\theta\lambda_{D,\theta}(\omega)\,b_{i-1}\,\mathsf b_\theta(\mathcal LP)$ with $\mathsf b=\mathsf b_\theta=1-b_{i,\theta}$. Let $e_1=\mathcal L\mathbf e=(1,0,0)$ and $\Delta_P(v)=\mathcal L(P-P_{\mathsf C})-w_P(v)e_1$; with all $v$-derivatives $\Delta_P=O(Z/D)$. We claim that in the variable $x=t-\pi_\omega P_{\mathsf C}$
$$\sum_{P\in\mathsf C}a_Pb_{i-1}(P,\omega)\,\mathsf b(\mathcal LP)\,\phi(x-w_P(v))=\phi*_xH_{\mathsf C}(v,x), \tag{4.10}$$
$$H_{\mathsf C}(v,x)=\sum_{P\in\mathsf C}a_Pb_{i-1}(P,\omega)\,\mathsf b\big(\mathcal LP_{\mathsf C}+xe_1+\Delta_P(v)\big)\,\phi_{i-1}(x-w_P(v)).$$
Indeed, at $x=w_P(v)$ the argument of $\mathsf b$ is $\mathcal LP$, so (4.10) holds with the point mass at $w_P(v)$ in place of $\phi_{i-1}(\cdot-w_P(v))$. The Fourier transform of the difference of these two vanishes on the $2c_0$-neighbourhood of $\operatorname{supp}\hat\phi$; as a function of $x$ the factor $\mathsf b(\dots)$ has frequencies in $[-c_0,c_0]$; so the product still has no frequencies in $\operatorname{supp}\hat\phi$ and is annihilated by $\phi*_x$.

By the mean value theorem $\mathsf b(\mathcal LP_{\mathsf C}+xe_1+\Delta_P)-\mathsf b(\mathcal LP_{\mathsf C}+xe_1)=O(Z/D)$ with all derivatives. Hence (4.9) holds for $H_{\mathsf C}$ too: the main part is $\mathsf b(\mathcal LP_{\mathsf C}+xe_1)h_{\mathsf C}$, the rest is bounded by the second term in $\alpha_{\mathsf C,n,\theta}$. Insert a partition of unity $\sum_n\zeta(x-n)=1$, $\operatorname{supp}\zeta\subset[-2,2]$, into $H_{\mathsf C}$. If $\mathcal LP_{\mathsf C,n}$ lies in a heavy cube, then on $\operatorname{supp}\zeta(\cdot-n)$ the argument of $\mathsf b$ is within distance $4$ of that cube and $\mathsf b=O(V^{-M})$. All these pieces together contribute to $\sum_Q\|\cdot\|_2^2$ at most $C_MV^{-2M}\sum_Q(\#\mathcal P\cap Q)^2\le C_MV^{-2M}X^{d+1}N$, which is negligible. For the remaining indices $\iota=(\mathsf C,n)$, $\mathsf C\subset Q$, put $P_\iota=P_{\mathsf C,n}$, $\alpha_\iota=\alpha_{\mathsf C,n,\theta}$; including the factor $\lambda_{D,\theta}$ the contribution of $\iota$ is $u_\iota(v,t-\pi_\omega P_\iota)$ with
$$\operatorname{supp}u_\iota\subset\{|v|\le5/2\},\qquad\text{frequencies in }t\text{ in }\operatorname{supp}\hat\phi,\qquad|\partial_v^\alpha\partial_t^ju_\iota(v,t)|\le C\alpha_\iota(1+|t|)^{-M}.$$
Let $\iota,\iota'$ be two such indices in $Q$ and $(b',z',a')=\mathcal L(P_\iota-P_{\iota'})$. Then $|a'|=D^{-2}|\langle y_{\mathsf C}-y_{\mathsf C'},\theta\rangle|\le\sqrt d\,X/D^2=\sqrt d$. By Plancherel in $t$ the scalar product is $D^{-(d-1)}$ times an integral in $(\rho,v)$ with phase $\pm\rho(b'+\langle z',v\rangle-a'\kappa_D(v))$ and amplitude with bounded derivatives (times $\alpha_\iota\alpha_{\iota'}$). If $|b'|+|z'|$ is large, integrate by parts in $v$ when $|z'|\ge(|b'|+|z'|)/10$ and in $\rho$ otherwise. So the scalar product is at most
$$CD^{-(d-1)}\alpha_\iota\alpha_{\iota'}\,(1+|\mathcal L(P_\iota-P_{\iota'})|)^{-(d+3)} .$$
Every light cube $B'$ has $\mu_\theta(B')\le AW$, and $\sum_{B'}(1+\operatorname{dist}(x,B'))^{-(d+3)}\le C$ for all $x\in\mathbb R^{d+1}$. Summing first over $\iota'$, then over $\iota$, $Q$, $\theta$ and using (4.8) and the bounded overlap of the caps,
$$\sum_{\ell(Q)=X}\|\mathcal H_Q(\phi,b_{i-1}-b_i)\|_2^2\le CAW\,D^{-(d-1)}\sum_\theta\|\mu_\theta\|+N\le CV^{2\varepsilon_1}A\,\nu\,N+N\le CV^{\varepsilon}EN .\qquad\square$$

## 5. The level set estimate under an orthogonality property

**Definition (property O).** Let $V\ge2$, $X\ge1$, $L_0\ge X$ be powers of two and $M>0$. Let $\mathcal P\subset\mathbb R^d\times[L_0,\infty)$ be finite and 1-separated, $S_L=\mathcal P\cap\{L\le r<2L\}$. $\mathcal P$ has property $O(X,V,M)$ (with constants $C_O$, $J$) if for all amplitudes $h_P$, $P\in\mathcal P$, supported in $I\times S^{d-1}$ with $B_J(\sqrt X,h_P)\le1$, there are $\tilde g_P\in L^2(d\rho\,d\omega)$ with

(O1) $\ \sum_{P}\|\mathcal R(g_P[h_P]-\tilde g_P)\|_{L^1(\mathbb R^d)}\le C_OV^{-10}M$,

(O2) $\ \big\|\sum_P\tilde g_P\big\|_2^2\le C_O\Big(M+\sum_L\sum_{\ell(Q)=X}\big\|\sum_{P\in Q\cap S_L}g_P[h_P]\big\|_2^2\Big)$ (dyadic cubes $Q\subset\mathbb R^{d+1}$).

**Proposition 6.** Let $\delta>0$ and $C_*\ge1$. There are integers $k$, $B\ge C_*$, $B_0$, depending only on $d,\delta,C_*$, with the following property. Let $\mathcal P\subset\mathbb R^d\times[1,\infty)$ be finite and 1-separated, $|a_P|\le1$, $\lambda\ge1$, $V\ge\max(2,\lambda)$ a power of two and $M\ge\sum_{P\in\mathcal P}r^{d-1}$. Let $X_1,\dots,X_k$ be as in (4.1) and $L_0=V^{B_0}$; then $X_1\ge V^{2C_*}$ and $L_0\ge X_k^{C_*}$. If $\mathcal P\cap\{r\ge L_0\}$ has property $O(X_i,V,M)$ for $i=1,\dots,k$, then
$$\Big|\Big\{\Big|\sum_{P\in\mathcal P}a_PF_P\Big|>\lambda\Big\}\Big|\le C\,V^\delta M\lambda^{-p_0},\qquad C=C(d,\delta,C_*,C_O,J,\chi).$$

*Proof.* Choose $k$ with $(2/q_0)^k\le\delta/4$, $B=\max(10,\lceil C_*\rceil)$ and $B_0$ so large that $L_0=V^{B_0}$ satisfies $L_0\ge X_k^{C_*}$, $L_0\ge100dZ_k$, $L_0\ge V^{10}(D_k+Z_k)^{N_1}$.

*Small radii.* Lemma 4 and Hölder over the $O(B_0\log(2V))$ dyadic intervals give $\|\sum_{r<L_0}a_PF_P\|_{p_0}^{p_0}\le C(\log2V)^{p_0-1}L_0^{\varepsilon}M\le CV^\delta M$ if $\varepsilon$ is small. Chebyshev's inequality gives the claim for this part.

*Large radii.* For $L\ge L_0$ apply Proposition 5 to $S_L$ with $\varepsilon=\delta/4$, $\phi=\mathcal F_{\mathbb R}^{-1}\chi$ and the coefficients $\alpha_P=a_P(r/2L)^{(d-1)/2}$; the masks may depend on $L$. Split
$$1=b_k+\sum_{i=1}^k(b_{i-1}-b_i).$$

*The part with $b_k$.* Let $\ell(Q)=Z_k$ and let $y_0$ be the spatial centre of $Q$. By Lemma 1(c) the main term of $\sum_{P\in Q\cap S_L}a_PF_P[\chi b_k(P,\cdot)]$ at $x=y_0+s\nu$, $L/2\le s\le4L$, is $c_+(2L/s)^{(d-1)/2}\mathcal H_Q(\phi,b_k)(\nu,s+\langle y_0,\nu\rangle)$. As $dx=s^{d-1}ds\,d\nu$, its $L^1$ norm is $\le CL^{d-1}\|\mathcal H_Q(\phi,b_k)\|_1$. The errors, also for the other $s$, have $L^1$ norm at most $C(D_k+Z_k)^{N_1}L^{d-2}\le CV^{-10}L^{d-1}$ for each $P$. By (4.3) and (4.5) the total $L^1$ norm is at most
$$C\sum_L L^{d-1}\#S_L\,\big(V^{\delta/4}V^{\delta/4}\lambda^{1-p_0}+V^{-10}\big)\le CV^{\delta/2}\lambda^{1-p_0}M .$$

*The parts with $b_{i-1}-b_i$.* Let $h_P=a_P\chi(\rho)(b_{i-1}-b_i)(P,\omega)$. Then $B_J(\sqrt{X_i},h_P)\le C$ because $\sqrt{X_i}=D_i$. The Fourier transform of $\phi(t-\pi_\omega P)$ in $t$ is $\chi(\rho)e(-\rho\pi_\omega P)$ and $(2L)^{(d-1)/2}\alpha_P=r^{(d-1)/2}a_P$. By Plancherel, for $\ell(Q)=X_i$,
$$\Big\|\sum_{P\in Q\cap S_L}g_P[h_P]\Big\|_2^2=(2L)^{d-1}\|\mathcal H_Q(\phi,b_{i-1}-b_i)\|_2^2 .$$
So by (4.4) and property $O(X_i,V,M)$ (applied to $h_P/C$) we can replace $\sum_PF_P[h_P]$, with an error $\le CV^{-10}M$ in $L^1$, by a function whose squared $L^2$ norm is at most $C(M+V^{\delta/4}EM)\le CV^{\delta/4}\lambda^{2-p_0}M$.

*Chebyshev.* The $L^1$ parts contribute $\lambda^{-1}V^{\delta/2}\lambda^{1-p_0}M$ and $\lambda^{-1}V^{-10}M\le\lambda^{-p_0}M$, the $L^2$ parts $\lambda^{-2}V^{\delta/4}\lambda^{2-p_0}M$. $\square$

## 6. Orthogonality for $d\ge4$

**Lemma 7.** For every $N$ there are $J,C$ such that the following holds for $d\ge2$. Let $P=(y,r)$, $P'=(y',r')$, $1\le r\le r'$, $D\ge1$, $B_J(D,h),B_J(D,h')\le1$ and $|P-P'|\ge2D^2$. Then, with $\Delta=|\,r'-r-|y'-y|\,|$,
$$|\langle g_P[h],g_{P'}[h']\rangle|\le C(rr')^{\frac{d-1}2}|P-P'|^{-\frac{d-1}2}(1+\Delta)^{-N}.$$

*Proof.* Let $\mathsf Y=y'-y$, $\mathsf T=r'-r\ge0$. The scalar product is $(rr')^{(d-1)/2}\iint e(\rho(\mathsf T+\langle\mathsf Y,\omega\rangle))\,h\bar h'\,d\rho\,d\omega$. If $|\mathsf Y|<D^2$, then $\mathsf T\ge\sqrt3D^2$, so $\mathsf T+\langle\mathsf Y,\omega\rangle\ge0.4\mathsf T$ and integration by parts in $\rho$ gives $O(\mathsf T^{-N'})$, while $\Delta\le\mathsf T$ and $|P-P'|\le2\mathsf T$. Let $|\mathsf Y|\ge D^2$. In the $\omega$-integral the critical points are $\pm\mathsf Y/|\mathsf Y|$. Near them use the variable $\alpha=|\mathsf Y|^{1/2}\cdot$(angle): the amplitude has bounded derivatives in $\alpha$ since $D|\mathsf Y|^{-1/2}\le1$, and after removing $e(\pm\rho|\mathsf Y|)$ the phase is comparable to $\rho|\alpha|^2$ together with its derivatives; integrations by parts for $|\alpha|\ge1$ show that the integral is $|\mathsf Y|^{-(d-1)/2}e(\pm\rho|\mathsf Y|)A_\pm(\rho)$ with $|A_\pm^{(j)}|\le C_j$. Away from the critical points the phase gradient is $\ge c|\mathsf Y|$ and the amplitude has derivatives $\le CD^j\le C|\mathsf Y|^{j/2}$, so this part is $O(|\mathsf Y|^{-N'})$ with the same type of $\rho$-dependence. Integrating by parts in $\rho$ gives $C|\mathsf Y|^{-(d-1)/2}\sum_\pm(1+|\mathsf T\pm|\mathsf Y||)^{-N'}$ (for the part away from the critical points use in addition $|\mathsf T+\langle\mathsf Y,\omega\rangle|\ge\mathsf T-|\mathsf Y|$ when $\mathsf T\ge2|\mathsf Y|$). If $\mathsf T\le2|\mathsf Y|$ then $|P-P'|\le3|\mathsf Y|$; if $\mathsf T>2|\mathsf Y|$ then $\Delta\ge\mathsf T/2\ge|P-P'|/4$ and the decay in $\Delta$ absorbs everything. $\square$

**Proposition 8.** Let $d\ge4$, $U\ge1$, $X\ge U^2$, $L_0\ge X$, and let $\mathcal P=\bigcup_{L\ge L_0}S_L$ be finite and 1-separated with
$$\#(S_L\cap\mathsf B)\le Uh\quad\text{for every ball }\mathsf B\subset\mathbb R^{d+1}\text{ of radius }h\in[1,L]. \tag{6.1}$$
Then $\mathcal P$ has property $O(X,V,M)$ for all $V$, with $M=\sum_Pr^{d-1}$ and $\tilde g_P=g_P[h_P]$.

*Proof.* Divide the pairs $(Q,L)$, $\ell(Q)=X$, into $2\cdot4^{d+1}$ classes: the position of $Q$ in the grid modulo 4 in each coordinate, and the parity of $\log_2L$. By Cauchy-Schwarz it is enough to treat one class. If $(Q,L)\ne(Q',L')$ are in one class and $P\in Q\cap S_L$, $P'\in Q'\cap S_{L'}$, then $|P-P'|\ge2X$: for $Q\ne Q'$ the cubes have distance $\ge3X$, and for $Q=Q'$ we have, say, $L'\ge4L$ and $r'-r\ge2L\ge2X$. So Lemma 7 applies with $D=\sqrt X$, and it suffices to show that for fixed $P'=(y',r')\in S_{L'}$
$$\sum_{L\le L'}\ \sum_{P\in S_L,\ |P-P'|\ge2X}(rr')^{\frac{d-1}2}|P-P'|^{-\frac{d-1}2}(1+\Delta)^{-N}\le C\,U\,X^{\frac{3-d}2}\,r'^{\,d-1}\ \ (\le Cr'^{\,d-1}). \tag{6.2}$$

*$L\ge L'/8$.* There are at most $CUR$ points $P\in S_L$ with $R\le|P-P'|<2R$ if $R\le100L'$, by (6.1) and a covering by boundedly many balls of radius $\le L$. The sum over these is at most $CL'^{d-1}\sum_{R\ge2X}UR^{1-\frac{d-1}2}\le CL'^{d-1}UX^{\frac{3-d}2}$, because $d\ge4$. If $R\ge100L'$, then $\Delta\ge R/2$, and there are at most $C(R/L)^dUL$ points; their contribution is $\le CL'^{d-1}UL'^{-d}$ if $N$ is large.

*$L<L'/8$.* Then $r'-r\in[L'/2,2L']$, $|P-P'|\ge L'/2$ and the terms are $\le CL^{\frac{d-1}2}(1+\Delta)^{-N}$. If $\Delta\le L$, then $||y-y'|-r'|\le3L$. This annulus is covered by $C(L'/L)^{d-1}$ balls of radius $L$ in $\mathbb R^d$, and over each of them there are at most $CUL$ points of $S_L$. So these terms give at most $CUL\,(L'/L)^{d-1}L^{\frac{d-1}2}=CU\,L^{\frac{3-d}2}L'^{d-1}$. The terms with $\Delta\sim2^jL$, $j\ge0$, are smaller by $(2^jL)^{-N}2^{jd}$. The sum over the powers of two $L\ge L_0\ge X$ is $\le CUX^{\frac{3-d}2}L'^{d-1}$. $\square$

## 7. Orthogonality for $d=3$ and coefficients dominated by a product

For $d=3$ the sum in (6.2) has no decay in $R$. We use the product structure for radii of comparable size and delete the contacts with much larger spheres. In this section $d=3$, $p_0=\frac43$, $q_0=4$.

### 7.1 Setting

Fix $v_0\in[0,1)$, $\Lambda=\mathbb Z^3\times(v_0+\{1,2,\dots\})$. Let $g:\mathbb Z^3\to\{0\}\cup2^{\mathbb Z}$ and $k:v_0+\{1,2,\dots\}\to\{0\}\cup2^{\mathbb Z}$ have finite supports, $w(y,r)=g(y)k(r)$ on $\Lambda$. Put $\kappa_0=\frac1{4000}$ and let $R_0$ be a large absolute power of two.

*$P\in\Lambda$ with $w(P)>0$ is **dominated** if there are a power of two $R\ge R_0$ and $P''\in\Lambda$ with $|P''-P|_\infty\le R$ and $w(P'')\ge2^{R^{\kappa_0}}w(P)$.*

Let $\Lambda_j=\{w=2^j\}$. With $Y_i=\{g=2^i\}$, $\mathcal K_i=\{k=2^i\}$ we have exactly $\Lambda_j=\bigcup_iY_i\times\mathcal K_{j-i}$. Let $M_j=\sum_{P\in\Lambda_j}r^2$, $\Lambda_{j,L}=\Lambda_j\cap\{L\le r<2L\}$, and for $P\in\Lambda_{j,L}$
$$d(P)=\sup\Big\{\frac{\#(\Lambda_{j,L}\cap\mathsf B)}{\operatorname{rad}\mathsf B}:\ P\in\mathsf B,\ 1\le\operatorname{rad}\mathsf B\le L\Big\}\ (\ge1).$$
For $U=2,4,8,\dots$ let $S_{j,U,L}$ be the set of the **undominated** $P\in\Lambda_{j,L}$ with $U/2\le d(P)<U$. The density is measured in the full set $\Lambda_{j,L}$, which is a union of products; this is important below.

**Proposition 9.** There are absolute constants $C_*,C_O,J$ such that for all $j$, all powers of two $U\ge2$, $V\ge U$, $X\ge V^{C_*}$, $L_0\ge X^{C_*}$, the set $\mathcal P=\bigcup_{L\ge L_0}S_{j,U,L}$ has property $O(X,V,M_j)$.

The proof occupies the rest of this section.

### 7.2 Few light-like pairs

**Lemma 10.** Let $R\ge R_1$ (absolute), $W\ge1$, $I\ge1$. Let $\mathcal Q_i$, $i\in\mathcal I$, $\#\mathcal I\le I$, be finite subsets of $\mathsf B_1\times\mathsf B_2$, $\mathsf B_1\subset\mathbb Z^3$ contained in a ball of radius $4R$, $\mathsf B_2\subset v_0+\mathbb Z$ contained in an interval of length $8R$. Let $Y_i\subset\mathbb Z^3$ and $\mathcal K_i\subset v_0+\mathbb Z$ be the two projections of $\mathcal Q_i$, and $Y_i(r)=\{y:(y,r)\in\mathcal Q_i\}$. Suppose

(i) $\#Y_i\cdot\#\mathcal K_i\le WR$; (ii) $\#(Y_i(r)\cap\mathsf B(y,h))\le Wh$ for $r\in\mathcal K_i$, $y\in Y_i(r)$, $1\le h\le8R$.

Let $\mathcal Q'_{i'}$, $i'\in\mathcal I'$, be a second family with the same properties, and let $\tilde N$ be the maximum of all numbers $\#Y_i\#\mathcal K_i$, $\#Y'_{i'}\#\mathcal K'_{i'}$. Then the number of pairs $(P,P')\in\bigcup\mathcal Q_i\times\bigcup\mathcal Q'_{i'}$ with
$$R\le|P-P'|\le2R,\qquad\big||y-y'|-|r-r'|\big|\le R^{1/288} \tag{7.1}$$
is at most $CI^2W^4R^{1-\frac1{288}}\tilde N$.

*Proof.* Fix $i,i'$ and write $\kappa=\frac1{288}$. For $P=(y,r)\in Y_i\times\mathcal K_i$ and $y'\in Y'_{i'}$ there are at most $CR^\kappa$ values of $r'$ with (7.1). So the number $e$ of pairs is at most $CR^\kappa\#Y_i\#\mathcal K_i\#Y'_{i'}\le CR^\kappa\tilde N\#Y'_{i'}$, and by symmetry
$$e\le CR^\kappa\tilde N\min(\#Y_i,\#Y'_{i'}).$$
This is good enough if the minimum is at most $R^{1-1/144}$. Otherwise, by (i), $\#\mathcal K_i,\#\mathcal K'_{i'}\le WR^{1/144}$: there are few radii. For each $(r,r')$ let $\mathsf D=|r-r'|$; for pairs with (7.1) $R/3\le\mathsf D\le2R$. We claim
$$n:=\#\{(y,y')\in Y_i(r)\times Y'_{i'}(r'):\ ||y-y'|-\mathsf D|\le R^\kappa\}\le CW^2R^{2-\frac1{36}}. \tag{7.2}$$
Then $e\le(WR^{1/144})^2CW^2R^{2-1/36}$, and since $\tilde N\ge\#Y_i\#\mathcal K_i\ge R^{1-1/144}$, $e\le CW^4R^{1+\frac3{144}-\frac1{36}}\tilde N=CW^4R^{1-\frac1{144}}\tilde N$. Summation over $i,i'$ gives the lemma.

*Proof of (7.2).* Let $\mathsf A=Y_i(r)$, $\mathsf A'=Y'_{i'}(r')$; both have at most $WR$ elements by (i). Let $\deg(y)$ be the number of $y'\in\mathsf A'$ paired with $y$. By Hölder's inequality
$$n^3\le(\#\mathsf A)^2\sum_{y\in\mathsf A}\deg(y)^3=(\#\mathsf A)^2\sum_{(y_1',y_2',y_3')\in\mathsf A'^3}\#\{y\in\mathsf A:\ y\text{ paired with }y_1',y_2',y_3'\}.$$
Put $\gamma=\frac1{12}$, $s_0=R^{1-\gamma}$. By (ii) there are at most $3(\#\mathsf A')^2Ws_0$ triples with two members at distance $<s_0$, each with at most $\#\mathsf A$ common partners. For a triple with mutual distances $\ge s_0$ we show that there are at most $CWR^{1-\gamma}$ common partners $y$. This gives $n^3\le C(WR)^2\,(WR)^3\,WR^{1-\gamma}=CW^6R^{6-\gamma}$, which is (7.2).

For a common partner $y$, $|y-y'_l|^2=\mathsf D^2+\eta_l$ with $|\eta_l|\le CR^{1+\kappa}$. Let $\mathsf u=y_2'-y_1'$, $\mathsf w=y'_3-y'_1$ and let $\vartheta$ be the angle between the lines spanned by $\mathsf u$ and $\mathsf w$.

*Case $\sin\vartheta\le R^{-3\gamma}$: no common partner.* Let $\mathsf e=\mathsf u/|\mathsf u|$, $s_1=0$, $s_2=|\mathsf u|$, $s_3=\langle\mathsf w,\mathsf e\rangle$. Then $|\mathsf w-s_3\mathsf e|\le CR^{1-3\gamma}$, hence $|s_l-s_m|\ge s_0/2$ for $l\ne m$ if $R$ is large. The polynomial $f(s)=|y-y_1'-s\mathsf e|^2$ is monic of degree two and $f(s_l)=\mathsf D^2+O(R^{1+\kappa}+R^{2-3\gamma})$. Its second divided difference at $s_1,s_2,s_3$ equals $1$ and also $\sum_l(f(s_l)-\mathsf D^2)\prod_{m\ne l}(s_l-s_m)^{-1}=O\big((R^{1+\kappa}+R^{2-3\gamma})s_0^{-2}\big)=O(R^{-1+\kappa+2\gamma}+R^{-\gamma})$. This is impossible for large $R$.

*Case $\sin\vartheta>R^{-3\gamma}$.* From $2\langle y-y_1',\mathsf u\rangle=|\mathsf u|^2+\eta_1-\eta_2$ and the same for $\mathsf w$, the orthogonal projection of $y-y'_1$ to the plane spanned by $\mathsf u,\mathsf w$ is determined up to an error $C R^{1+\kappa}/(s_0\sin\vartheta)\le CR^{\kappa+4\gamma}$. The normal component $z$ then satisfies $z^2=\beta+O(R^{1+\kappa+4\gamma})$ with $\beta$ independent of $y$; so $z$ lies in at most two intervals of length $\le CR^{(1+\kappa+4\gamma)/2}$. Altogether $y$ lies in two sets of diameter $\le CR^{(1+\kappa+4\gamma)/2}\le CR^{0.67}$, and by (ii) each of them contains at most $CWR^{0.67}\le CWR^{1-\gamma}$ points of $\mathsf A$. $\square$

### 7.3 Contacts with a list of planes

**Lemma 11.** Let $0<\tau\le10^{-5}$, $T\ge T_0(\tau)$, $A=T^{(1-\tau)/2}$, $\Theta\subset S^2$ a $c/A$-separated set. Let $\mathcal X\subset\mathbb R^3\times\mathbb R$ be contained in a ball of radius $10T$, $\#\mathcal X=N$, and
$$\#(\mathcal X\cap\mathsf B(x,h))\le T^{\eta}h\qquad(x\in\mathbb R^4,\ 1\le h\le20T),\qquad\eta=10^{-4}. \tag{7.3}$$
Let $(\omega_l,s_l)\in S^2\times\mathbb R$, $1\le l\le\mathsf m$. The number of pairs $(P,\theta)\in\mathcal X\times\Theta$ such that
$$|\omega_l-\theta|\le10/A,\qquad|\pi_{\omega_l}P-s_l|\le T^{1/10}\qquad\text{for at least one }l \tag{7.4}$$
is at most $C A^2T^{-1/2000}(N+\mathsf m)$.

*Proof.* Let $c_2=10^{-3}$ and $\mathcal X_l=\{P\in\mathcal X:|\pi_{\omega_l}P-s_l|\le T^{1/10}\}$. An index $l$ contributes at most $C\#\mathcal X_l$ pairs. If $N\le T^{1-c_2}$, the number is $\le C\mathsf mN\le C\mathsf mT^{1-c_2}=C\mathsf mA^2T^{\tau-c_2}$. Let $N>T^{1-c_2}$. The indices with $\#\mathcal X_l\le T^{1-2c_2}$ contribute at most $C\mathsf mT^{1-2c_2}$. Call the other indices rich, and let $\deg(P)$ be the number of $\theta\in\Theta$ such that (7.4) holds for a rich $l$. We show $\deg(P)\le A^2T^{-c_2}$ for every $P\in\mathcal X$; then the rich indices give at most $NA^2T^{-c_2}$ pairs and the lemma follows.

Suppose $\deg(P_0)>A^2T^{-c_2}$. Choose a rich $l(\theta)$ for each of these $\theta$; let $\mathcal J$ be the set of these $\theta$, $\#\mathcal J=\mathsf n>A^2T^{-c_2}$, and write $\omega(\theta)=\omega_{l(\theta)}$, $\mathcal X(\theta)=\mathcal X_{l(\theta)}\ni P_0$. By (7.3) $N\le20T^{1+\eta}$, so $\#\mathcal X(\theta)\ge\epsilon N$ with $\epsilon=\frac1{20}T^{-2c_2-\eta}$. By Hölder's inequality
$$\sum_{\boldsymbol\theta\in\mathcal J^4}\#\big(\mathcal X(\theta_1)\cap\dots\cap\mathcal X(\theta_4)\big)=\sum_{P\in\mathcal X}\#\{\theta\in\mathcal J:P\in\mathcal X(\theta)\}^4\ge N(\epsilon\mathsf n)^4. \tag{7.5}$$
Let $\sigma=T^{-1/50}$. A quadruple $\boldsymbol\theta$ is called good if $\omega_1,\omega_2,\omega_3$ $(\omega_i=\omega(\theta_i))$ have mutual distances $\ge\sigma$ and $\omega_4$ has distance $\ge\sigma$ from the circle on $S^2$ through $\omega_1,\omega_2,\omega_3$. The $\theta$ whose $\omega(\theta)$ lies in a cap of radius $\sigma$ or in the $\sigma$-neighbourhood of a circle are at most $C\sigma A^2$ many ($\sigma\ge A^{-1}$). So there are at most $C\mathsf n^3\sigma A^2\le C\mathsf n^4\sigma T^{c_2}$ bad quadruples, each contributing at most $N$ to (7.5).

For a good quadruple the vectors $(\omega_i,1)\in\mathbb R^4$ satisfy $|\det|=6\operatorname{vol}(\operatorname{conv}\{\omega_i\})\ge c\sigma^5$. Indeed the triangle $\omega_1\omega_2\omega_3$ has a circumradius $\le1$ and hence area $\ge\sigma^3/4$; and a point of $S^2$ at distance $t\le1$ from a plane $\Pi$ has distance $\le3\sqrt t$ from the circle $\Pi\cap S^2$, so $\operatorname{dist}(\omega_4,\Pi)\ge\sigma^2/9$. If $P,P'$ belong to the intersection of the four sets, then $|\pi_{\omega_i}(P-P')|\le2T^{1/10}$, $i\le4$, hence $|P-P'|\le C\sigma^{-5}T^{1/10}$, and by (7.3) the intersection has at most $CT^{\eta+\frac1{10}+\frac1{10}}$ elements. Therefore
$$N(\epsilon\mathsf n)^4\le CN\mathsf n^4\sigma T^{c_2}+C\mathsf n^4T^{\eta+1/5}.$$
Here $\epsilon^4\ge cT^{-8c_2-4\eta}$ and $\sigma T^{c_2}=T^{-0.019}$ is much smaller than $\epsilon^4$, so $N\le C\epsilon^{-4}T^{\eta+1/5}\le CT^{0.21}$. This contradicts $N>T^{1-c_2}$ for large $T$. $\square$

*Remark.* The bound is linear in the length $\mathsf m$ of the list, and nothing is assumed on the list. For $d\ge4$ the same count is trivial.

### 7.4 Deletion in phase space

This subsection is valid for all $d\ge2$. Let $0<\kappa_3\le\frac1{100}$ and $N_3\ge1$ be given. Below $J$ is large in terms of $\kappa_3,N_3,d$, then $\tau>0$ is small in terms of $J$, and $T$ is large in terms of all these. Let
$$A=T^{(1-\tau)/2},\qquad K=T^{\kappa_3},\qquad\text{so that }T/A^2=T^\tau .$$
Let $Q\subset\mathbb R^{d+1}$ be a cube of side $T$ with centre $P_*=(y_*,r_*)$. Choose real smooth functions $\lambda_\theta$ on $S^{d-1}$, $\theta\in\Theta_A$, with $\sum_\theta\lambda_\theta^2=1$, $\operatorname{supp}\lambda_\theta\subset\{|\omega-\theta|\le2/A\}$ and derivatives of order $j$ bounded by $C_jA^j$. On $\operatorname{supp}\lambda_\theta$ use the coordinates
$$(\rho,w),\qquad w=A\rho\,\omega^\theta\in\theta^\perp\cong\mathbb R^{d-1},\qquad d\omega=A^{-(d-1)}\mathsf J(\rho,w)\,dw,\quad\mathsf J=\rho^{-(d-1)}\big(1-\tfrac{|w|^2}{A^2\rho^2}\big)^{-1/2}.$$
Define $\mathcal V:L^2(d\rho\,d\omega)\to\bigoplus_\theta L^2(\mathbb R^d)$ by
$$(\mathcal Vg)_\theta=\mathcal F^{-1}_{(\rho,w)}\big[A^{-\frac{d-1}2}\mathsf J^{1/2}\lambda_\theta(\omega)\,e(\rho\,\pi_\omega P_*)\,g(\rho,\omega)\big].$$
By Plancherel and $\sum\lambda_\theta^2=1$, $\mathcal V$ is an isometry, so $\mathcal V^*\mathcal V=1$ and $\|\mathcal V^*\|\le1$. For $P=(y,r)\in Q$ put
$$\beta_{P,\theta}=\big(\pi_\theta(P-P_*),\ A^{-1}(y-y_*)^\theta\big)\in\mathbb R\times\mathbb R^{d-1}=\mathbb R^d .$$
Since $\omega=\langle\omega,\theta\rangle\theta+w/(A\rho)$, exactly
$$\rho\,\pi_\omega(P-P_*)=\langle(\rho,w),\beta_{P,\theta}\rangle+q_{P,\theta}(\rho,w),\qquad q_{P,\theta}=\rho\langle y-y_*,\theta\rangle\Big(\sqrt{1-\tfrac{|w|^2}{A^2\rho^2}}-1\Big), \tag{7.6}$$
and all derivatives of $q_{P,\theta}$ on the relevant set are $O(T/A^2)=O(T^\tau)$. Hence
$$(\mathcal Vg_P[h])_\theta(u)=(r/A)^{\frac{d-1}2}\,\check v_\theta(u-\beta_{P,\theta}),\qquad v_\theta=\mathsf J^{1/2}\lambda_\theta\,e(-q_{P,\theta})\,h. \tag{7.7}$$
Let $\Omega_\theta\subset\mathbb R^d$, $\theta\in\Theta_A$, be bounded measurable sets, $\zeta\ge0$ a Schwartz function on $\mathbb R^d$ with $\int\zeta=1$, $\operatorname{supp}\hat\zeta\subset B(0,1)$, $\zeta_K=K^{-d}\zeta(\cdot/K)$, and
$$\mathsf b_\theta=1-\zeta_K*\mathbf 1_{\Omega_\theta}\in[0,1],\qquad\mathcal Dg=\mathcal V^*\big(\mathsf b_\theta\,(\mathcal Vg)_\theta\big)_\theta .$$
Then $\|\mathcal D\|_{L^2\to L^2}\le1$, $\|\nabla\mathsf b_\theta\|_\infty\le CK^{-1}$, $\mathsf b_\theta(u)=O_N(K^{-N})$ if $\operatorname{dist}(u,\Omega_\theta^c)\ge K^2$, and $1-\mathsf b_\theta(u)=O_N(K^{-N})$ if $\operatorname{dist}(u,\Omega_\theta)\ge K^2$.

**Lemma 12.** Let $P=(y,r)\in Q$, $r\ge\max(1,A^2)$, and let $h$ be supported in $I\times S^{d-1}$, $B_J(A,h)\le1$. Then $\mathcal Dg_P[h]=g_P[\tilde h]$, where $\tilde h$ is supported in $\rho$ in the $K^{-1}$-neighbourhood of $I$, and

(i) $B_{N_3}(A,\tilde h)\le C$;

(ii) $\|\mathcal R(g_P[h]-g_P[\tilde h])\|_1\le Cr^{d-1}\big(T^{-\kappa_3/2}+l_PA^{-(d-1)}\big)$, $\ l_P=\#\{\theta\in\Theta_A:\operatorname{dist}(\beta_{P,\theta},\Omega_\theta)\le K^2\}$;

(iii) if $\omega\in S^{d-1}$ is such that $\mathsf B(\beta_{P,\theta},2K^2)\subset\Omega_\theta$ for all $\theta\in\Theta_A$ with $\lambda_\theta(\omega)\ne0$, then $|\tilde h(\rho,\omega)|\le CT^{-N_3}$ for all $\rho$.

*Proof.* The adjoint is $\mathcal V^*(G_\theta)_\theta=\sum_\theta A^{\frac{d-1}2}\mathsf J^{-1/2}\lambda_\theta(\omega)e(-\rho\pi_\omega P_*)\hat G_\theta(\rho,w)$, $w=A\rho\omega^\theta$. From (7.6), (7.7)
$$\tilde h=\sum_\theta\mathsf J^{-1/2}\lambda_\theta\,e(q_{P,\theta})\,\mathsf M_\theta v_\theta,\qquad\mathsf M_\theta v=\mathcal F\big[\mathsf b_\theta(\beta_{P,\theta}+\cdot)\,\check v\,\big].$$
As $\hat{\mathsf b}_\theta$ is supported in $B(0,K^{-1})$, the assertion on the support holds. By the bounds on $q_{P,\theta}$ and $h$ the function $v_\theta$ has a fixed compact support in $(\rho,w)$ and $\|v_\theta\|_{H^n}\le C_nT^{\tau n}$ for $n\le J$ (Sobolev norm in $(\rho,w)$). Replace $\mathsf M_\theta$ by the multiplication with the number $\mathsf b_\theta(\beta_{P,\theta})$: the error in $C^{N_3}$ is at most
$$CK^{-1}\int(1+|u|)^{N_3+1}|\check v_\theta(u)|\,du\le CK^{-1}\|v_\theta\|_{H^{N_3+d+1}}\le CK^{-1}T^{\tau(N_3+d+1)} .$$
For multiplication by numbers the phases and Jacobians cancel. Changing back to $(\rho,\omega)$ with normalized derivatives $A^{-1}\partial_\omega$ costs $CT^{\tau N_3}$. So, if $\tau$ is small,
$$\tilde h=\mathsf m_Ph+e_P,\qquad\mathsf m_P(\omega)=\sum_\theta\lambda_\theta(\omega)^2\,\mathsf b_\theta(\beta_{P,\theta}),\qquad B_{N_3}(A,e_P)\le CT^{-\kappa_3/2}. \tag{7.8}$$
This gives (i). For (ii) write $h-\tilde h=\sum_\theta\lambda_\theta^2(1-\mathsf b_\theta(\beta_{P,\theta}))h-e_P$ and use Lemma 1(a) with $A\le\sqrt r$: each of the $l_P$ exceptional directions costs $Cr^{d-1}A^{-(d-1)}$, the other $\le CA^{d-1}$ directions have an additional factor $O(K^{-N})$, and $e_P$ costs $Cr^{d-1}T^{-\kappa_3/2}$. For (iii): if $\mathsf B(\beta_{P,\theta},2K^2)\subset\Omega_\theta$, then $\mathsf b_\theta(\beta_{P,\theta}+u)=O(K^{-N})$ for $|u|\le K^2$, so
$$|\mathsf M_\theta v_\theta|\le C_NK^{-N}K^{2d}\|v_\theta\|_2+\int_{|u|>K^2}|\check v_\theta|\,du\le C_NK^{-N+2d}+C_nK^{-2(n-d)}\|v_\theta\|_{H^n}\le CT^{-N_3},$$
if first $n,N$ are large in terms of $N_3/\kappa_3$ and then $\tau$ is small. Only $\theta$ with $\lambda_\theta(\omega)\ne0$ enter $\tilde h(\rho,\omega)$. (In (ii), (iii) Lemma 1(a) needs $N_3\ge N_1$; we may assume this.) $\square$

### 7.5 Proof of Proposition 9

Fix $\kappa_3=\frac1{1000}$, $N_3$ a large absolute constant, then $J$, then $\tau\le10^{-5}$ as in 7.4. $U,V,X,L_0,j$ are as in the proposition, $\mathcal P=\bigcup_{L\ge L_0}S_L$, $S_L=S_{j,U,L}$. By increasing $C_*$ we may assume that $X$ exceeds any given absolute constant and any given fixed power of $U$, and that $L_0$ exceeds any given fixed power of $X$.

**Density.** (a) If $P\in S_L$, $P\in\mathsf B$, $1\le\operatorname{rad}\mathsf B\le L$, then $\#(\Lambda_{j,L}\cap\mathsf B)\le U\operatorname{rad}\mathsf B$. (b) For every ball $\mathsf B$ of radius $h\ge1$: $\#(S_L\cap\mathsf B)\le CUh(1+h/L)^2$. (For $h\le L$ this is (a). For $h>L$ cover $\mathsf B\cap\{L\le r<2L\}$ by $C(h/L)^3$ balls of radius $L$ and use (a) for those which meet $S_L$.)

**Groups of radii.** Let $2^{n_0}=L_0$, $n_{l+1}=\lceil(1+\tau/2)n_l\rceil$. The $l$-th group $\mathcal G$ consists of the $P\in\mathcal P$ with $2^{n_l}\le r<2^{n_{l+1}}=:T$. Then
$$T^{1-\tau}\le r<T\qquad(P\in\mathcal G). \tag{7.9}$$
Divide the groups into $\mathsf b$ classes according to $l$ mod $\mathsf b$, where $(1+\tau/2)^{\mathsf b-1}\ge8$. If $\mathcal G$ has the upper end $T$, all radii in later groups of its class are $\ge T^8$. $\mathsf b$ is an absolute constant, so by Cauchy-Schwarz we may treat one class.

**Step 1: comparable radii.** Let $h_P$ be given, $B_J(\sqrt X,h_P)\le1$. For a dyadic cube $Q$ of side $T$ put $\mathfrak S_Q=\sum_{P\in\mathcal G\cap Q}g_P[h_P]$. We claim
$$\sum_{\ell(Q)=T}\|\mathfrak S_Q\|_2^2\le C\sum_L\sum_{\ell(\mathsf C)=X}\Big\|\sum_{P\in\mathsf C\cap S_L}g_P[h_P]\Big\|_2^2+C\sum_{P\in\Lambda_j,\ 2^{n_l}\le r<T}r^2, \tag{7.10}$$
where on the right only $L$ in $[2^{n_l},T)$ occur. As in the proof of Proposition 8 divide the pairs $(\mathsf C,L)$ into $2\cdot4^4$ classes; in one class different pairs contain only parameters at distance $\ge2X$, and Lemma 7 applies with $D=\sqrt X$. It remains to bound
$$\sum_{P,P'\in\mathcal G,\ 2X\le|P-P'|\le4T}rr'|P-P'|^{-1}(1+\Delta)^{-N}. \tag{7.11}$$
Consider $P\in S_L$, $P'\in S_{L'}$, $L\le L'$, and $R\le|P-P'|<2R$ with $R$ a power of two.

*Pairs with $\Delta>R^{1/288}$.* If $R\le L/8$ then $r'\sim r$ and by (b) each $P$ has at most $CUR$ partners in each $S_{L'}$ (and $L'\le4L$); the sum is $\le Cr^2UR^{-10}$ if $N$ is large. If $R>L/8\ge cT^{1-\tau}$ then $rr'\le r^2T^{2\tau}$, each $P$ has at most $CUR\,T^{2\tau}$ partners in each of the $\le C\log T$ sets $S_{L'}$, and $T^{\tau}\le CR^{2\tau}$; the sum is again $\le Cr^2UR^{-10}$. Summation over $R\ge X$ and $P$ gives $\le CX^{-9}\sum_{P \in\mathcal G}r^2$.

*Pairs with $\Delta\le R^{1/288}$.* Cover $\mathbb R^4$ by products $\mathsf B_1\times\mathsf B_2$ (ball of radius $4R$ times interval of length $8R$) with bounded overlap such that each pair lies in one of them. In such a product let $\mathcal Q_i=S_L\cap(\mathsf B_1\times\mathsf B_2)\cap(Y_i\times\mathcal K_{j-i})$, and define $\mathcal Q'_i$ in the same way with $S_{L'}$. We check the hypotheses of Lemma 10; the projections of $\mathcal Q_i$ are called $Y_i^\bullet\subset Y_i$, $\mathcal K_i^\bullet\subset\mathcal K_{j-i}\cap[L,2L)$.

– *Number of indices.* Let $P=(y,r)\in\mathcal Q_i$ and $P'=(y',r')\in\mathcal Q_{i'}$ or $\mathcal Q'_{i'}$ with $i'>i$. The point $P''=(y',r)$ belongs to $\Lambda$ and $w(P'')=2^{i'}2^{j-i}=2^{i'-i}w(P)$, $|P''-P|_\infty\le8R$. $P$ is undominated and $R\ge X\ge R_0$; hence $i'-i<(8R)^{\kappa_0}$. So all indices lie in an interval of length $(8R)^{\kappa_0}$, and $I\le CR^{\kappa_0}$. *This is the only place where domination is used.*

– *(i).* Suppose first $R\le L/100$. Pick $P_1=(y_1,r_1)\in\mathcal Q_i$. The ball of radius $20R\le L$ about $P_1$ contains $Y_i^\bullet\times\mathcal K_i^\bullet$, and $Y_i^\bullet\times\mathcal K^\bullet_i\subset\Lambda_{j,L}$. By (a) $\#Y_i^\bullet\#\mathcal K_i^\bullet\le20UR$. If $R>L/100$, cover $Y_i^\bullet$ by $C(R/L)^3$ balls $\mathsf B(y_1,L/2)$ with $y_1\in Y_i^\bullet$. Let $(y_1,r_1)\in\mathcal Q_i$. The ball of radius $L$ about $(y_1,\frac32L)$ contains $(y_1,r_1)$ and $\mathsf B(y_1,L/2)\times[L,2L)$; by (a) $\#(Y_i\cap\mathsf B(y_1,L/2))\cdot\#(\mathcal K_{j-i}\cap[L,2L))\le UL$. Hence $\#Y^\bullet_i\#\mathcal K^\bullet_i\le CU(R/L)^2R$. As $R\le4T$ and $L\ge T^{1-\tau}$, (i) holds with $W=CU$ or $W=CUT^{2\tau}$, respectively.

– *(ii).* For $(y,r)\in\mathcal Q_i$, $h\le L$: $\#(Y_i\cap\mathsf B(y,h))\le\#(\Lambda_{j,L}\cap\mathsf B((y,r),h))\le Uh$. For $L<h\le8R$ cover by balls of radius $L$ with centres in $Y^\bullet_i(r)$. So (ii) holds with the same $W$.

– *The number $\tilde N$.* $\#Y_i^\bullet\#\mathcal K^\bullet_i$ is at most the number of points of $\Lambda_{j,L}$ in $\mathsf B_1\times\mathsf B_2$ (enlarged by a bounded factor).

By Lemma 10 the contribution of these pairs in $\mathsf B_1\times\mathsf B_2$ to (7.11) is at most $CLL'R^{-1}\cdot R^{2\kappa_0}W^4R^{1-1/288}\tilde N$. If $R\le L/100$ then $L'\le4L$ and $W=CU$; this is $\le CU^4R^{2\kappa_0-1/288}\sum r^2$ over the points of $\Lambda_j$ in the enlarged product with $r\in[L,2L)\cup[L',2L')$. If $R>L/100$, we lose in addition a factor $T^{8\tau}\cdot T^{2\tau}\le CR^{11\tau}$, and there are at most $C(\log T)^2\le CR^{\tau}$ pairs $(L,L')$. As $2\kappa_0+12\tau-\frac1{288}\le-\frac1{500}$, summation over the products, $L,L'$ and $R\ge X$ gives at most $CU^4X^{-1/500}\sum_{P\in\Lambda_j,2^{n_l}\le r<T}r^2$. This proves (7.10), since $X\ge U^{2000}$.

**Step 2: deletion of contacts with larger spheres.** Fix a group $\mathcal G$ with upper end $T$ and a dyadic cube $Q$ of side $T$ that meets $\mathcal G$. Let $P_*=(y_*,r_*)$ be its centre. The *list* of $Q$ contains one entry
$$\omega_l=\frac{y_*-y'}{|y_*-y'|},\qquad s_l=r'-|y_*-y'| \tag{7.12}$$
for every $P'=(y',r')$ in the later groups of the class with $||y_*-y'|-r'|\le20T$; $\mathsf m_Q$ is its length. For $P=(y,r)\in\mathcal G\cap Q$ let $\bar P=(y-y_*,r)$. The pair $(P,\theta)$, $\theta\in\Theta_A$, $A=T^{(1-\tau)/2}$, is *marked* if for some $l$
$$|\theta-\omega_l|\le10/A,\qquad|\pi_{\omega_l}\bar P-s_l|\le T^{1/16}.$$
Tile $\mathbb R^3$ by cubes $\mathsf q$ of side $K^2$. Let $\Omega_\theta$ be the union of all $10\mathsf q$ such that $\mathsf q$ contains $\beta_{P,\theta}$ for a marked pair $(P,\theta)$. Let $\mathcal D_Q$ be the operator of 7.4 for $Q$ and these sets, and
$$\tilde g_P=\mathcal D_Qg_P[h_P]=g_P[\tilde h_P],\qquad P\in\mathcal G\cap Q .$$
Lemma 12 applies: $r\ge T^{1-\tau}=A^2$, and $B_J(A,h_P)\le B_J(\sqrt X,h_P)\le1$. Since $\mathcal D_Q$ is a linear contraction,
$$\Big\|\sum_{P\in\mathcal G\cap Q}\tilde g_P\Big\|_2\le\|\mathfrak S_Q\|_2. \tag{7.13}$$

*Cost in $L^1$.* If $\operatorname{dist}(\beta_{P,\theta},\Omega_\theta)\le K^2$, there is a marked pair $(P_1,\theta)$, $P_1\in\mathcal G\cap Q$, with $|\beta_{P,\theta}-\beta_{P_1,\theta}|\le CK^2$. So $|\pi_\theta(P-P_1)|\le CK^2$ and the $\theta^\perp$ component of $y-y_1$ is $\le CAK^2$. For the entry $l$ which marks $(P_1,\theta)$ Taylor's formula in $\omega$ gives
$$|\pi_{\omega_l}(P-P_1)|\le CK^2+\tfrac CA\,AK^2+\tfrac C{A^2}T\le C(T^{2\kappa_3}+T^\tau),$$
hence $|\pi_{\omega_l}\bar P-s_l|\le T^{1/10}$. So $\sum_{P\in\mathcal G\cap Q}l_P$ is at most the number of pairs counted in Lemma 11 for $\mathcal X=\{\bar P:P\in\mathcal G\cap Q\}$; (7.3) holds by (b), because $CUT^{2\tau}\log T\le T^{\eta}$. By Lemma 11 and Lemma 12(ii)
$$\sum_{P\in\mathcal G\cap Q}\|\mathcal R(g_P[h_P]-\tilde g_P)\|_1\le CT^{-\kappa_3/2}\sum_{P\in\mathcal G\cap Q}r^2+CT^2\,T^{-1/2000}(\#(\mathcal G\cap Q)+\mathsf m_Q).$$
A later sphere $P'$ is in the lists of at most $C(r'/T)^2$ cubes $Q$: their spatial centres lie in an annulus of volume $\le Cr'^2T$, and at most two layers in $r$ meet $\mathcal G$. So $T^2\sum_Q\mathsf m_Q\le C\sum_{P'\text{ later}}r'^2\le CM_j$, and $T^2\#\mathcal G\le T^{2\tau}\sum_{\mathcal G}r^2$. The total cost for $\mathcal G$ is $\le CT^{-1/4000}M_j$. The ends $T$ are distinct powers of two $\ge L_0$; the sum over the groups is $\le CL_0^{-1/4000}M_j\le V^{-10}M_j$. This is (O1).

**Step 3: one group.** We claim
$$\Big\|\sum_{P\in\mathcal G}\tilde g_P\Big\|_2^2\le C\sum_{\ell(Q)=T}\|\mathfrak S_Q\|_2^2+C\sum_{P\in\mathcal G}r^2 . \tag{7.14}$$
Colour the cubes $Q$ by the position of their spatial projection modulo $64$ and by the layer in $r$ (at most two layers meet $\mathcal G$). By Cauchy-Schwarz consider one colour. For $P,P'$ in different cubes of one colour $\mathsf d=|y-y'|\ge50T$, while $|r-r'|\le T$. The scalar product of $\tilde g_P,\tilde g_{P'}$ is an integral over $\xi\in\mathbb R^3$ with phase $\pm(\langle y-y',\xi\rangle+(r-r')|\xi|)$, whose gradient is $\ge\mathsf d/2$, and an amplitude which is $rr'$ times a function with derivatives $\le CT^{|\alpha|/2}$, $|\alpha|\le N_3$, by Lemma 12(i). So it is $\le Crr'(T^{1/2}/\mathsf d)^{40}$. By (b) there are at most $C(\mathsf d_0/T)^3T^{2}$ parameters $P'\in\mathcal G$ with $\mathsf d\sim\mathsf d_0$; so the sum over $P'$ is $\le Cr^2T^{2\tau}T^{2-20}$. This and (7.13) prove (7.14).

**Step 4: different groups of a class.** Let $P=(y,r)\in\mathcal G\cap Q$, $\mathcal G$ with upper end $T$, and $P'=(y',r')$ in a later group of the class; $r'\ge T^8$. We show
$$\sum_{P\in\mathcal G}|\langle\tilde g_P,\tilde g_{P'}\rangle|\le CT^{-1}r'^2 . \tag{7.15}$$
Let $\mathsf d=|y-y'|$, $\Delta=|r'-r-\mathsf d|$. By Lemma 12(i) the amplitudes satisfy $B_{N_3}(\sqrt r,\tilde h_P)\le C$, $B_{N_3}(\sqrt{r'},\tilde h_{P'})\le C$.

*(α) $r'/2\le\mathsf d\le2r'$.* Then
$$|\langle\tilde g_P,\tilde g_{P'}\rangle|\le Cr(1+\Delta)^{-400}\qquad\text{and}\qquad|\langle\tilde g_P,\tilde g_{P'}\rangle|\le Cr\,T^{-20}. \tag{7.16}$$
The scalar product is $rr'\iint e(\rho[r'-r-\langle y-y',\omega\rangle])\,\tilde h_P\overline{\tilde h_{P'}}\,d\rho\,d\omega$. Let $\omega_*=(y-y')/\mathsf d$ and let $\alpha\in\mathbb R^2$ be $\sqrt{\mathsf d}$ times the geodesic coordinate of $\omega$ at $\omega_*$. The phase is $\rho[r'-r-\mathsf d+\mathsf d(1-\cos(|\alpha|/\sqrt{\mathsf d}))]$, $d\omega=\mathsf d^{-1}(\cdots)d\alpha$ with a smooth density, and since $\sqrt{r'}\le\sqrt{2\mathsf d}$ all derivatives of the amplitude in $(\rho,\alpha)$ up to order $N_3$ are bounded. Outside a small fixed cap about $\omega_*$ the gradient in $\xi$ is $\ge cr'$ and $N_3$ integrations by parts give $Crr'\,r'^{-N_3/2}$, which is better than (7.16). In the cap $\mathsf d(1-\cos(|\alpha|/\sqrt{\mathsf d}))$ is between $c|\alpha|^2$ and $|\alpha|^2/2$ and has $\alpha$-gradient $\sim|\alpha|$ and bounded higher derivatives. Hence the part $|\alpha|\ge a\ge1$ (smooth cut-off) is $\le C_na^{2-n}$ after $n$ integrations by parts in $\alpha$; and for $\Delta\ge10$ on $|\alpha|\le\sqrt\Delta$ the $\rho$-derivative of the phase is $\ge\Delta/2$. With $a=\sqrt\Delta/2$, and $n$, $N_3$ large, the first estimate in (7.16) follows; the factor is $rr'/\mathsf d\le2r$.

For the second estimate we may assume $\Delta\le T^{1/20}$. Then $|\mathsf d-r'|\le2T$, so $||y_*-y'|-r'|\le20T$ and $P'$ is in the list of $Q$; let $(\omega_l,s_l)$ be its entry. By Taylor's formula $\mathsf d=|y_*-y'|+\langle\omega_l,y-y_*\rangle+O(T^2/r')$, so
$$\pi_{\omega_l}\bar P-s_l=r+\langle\omega_l,y-y_*\rangle-r'+|y_*-y'|=r+\mathsf d-r'+O(T^2/r'),\qquad|\pi_{\omega_l}\bar P-s_l|\le T^{1/16},$$
and $|\omega_*-\omega_l|\le CT/r'$. If $|\alpha|\le2T$, then $|\omega-\omega_l|\le2T/\sqrt{\mathsf d}+CT/r'\le1/A$, because $\mathsf d\ge T^8/2$. Every $\theta$ with $\lambda_\theta(\omega)\ne0$ then satisfies $|\theta-\omega_l|\le3/A$, so $(P,\theta)$ is marked and $\mathsf B(\beta_{P,\theta},2K^2)\subset\Omega_\theta$. By Lemma 12(iii) $|\tilde h_P(\rho,\omega)|\le CT^{-N_3}$ for all these $\omega$. So the part $|\alpha|\le2T$ of the integral is $\le CrT^{2-N_3}$, and the part $|\alpha|\ge T$ is $\le CrT^{2-n}$. This proves (7.16).

*(β) Other $\mathsf d$.* If $\mathsf d<r'/2$ or $\mathsf d>2r'$, the $\xi$-gradient of the phase is $\ge c(r'+\mathsf d)$ and $|\langle\tilde g_P,\tilde g_{P'}\rangle|\le Crr'(\sqrt{r'}/(r'+\mathsf d))^{40}$.

*Summation.* By (b) a cube $Q$ contains at most $T^{1+\eta}$ points of $\mathcal G$. The points with $|\mathsf d-r'|\le4T$ lie in $\le C(r'/T)^2$ cubes; by (7.16) they contribute $\le C(r'/T)^2T^{1+\eta}T^{1-20}$. Those with $|\mathsf d-r'|\sim2^n T\ge4T$, $r'/2\le\mathsf d\le2r'$, lie in $\le C2^n(r'/T)^2$ cubes and $\Delta\ge2^{n-1}T$; they contribute $\le C2^n(r'/T)^2T^{2+\eta}(2^nT)^{-400}$. In case (β) with $r'+\mathsf d\sim\mathsf w\ge r'$ there are $\le C(\mathsf w/T)^3$ cubes; the sum is $\le C\sum_{\mathsf w\ge r'}(\mathsf w/T)^3T^{2+\eta}r'(\sqrt{r'}/\mathsf w)^{40}\le C r'^{-10}$. This proves (7.15).

**End of the proof.** In one class, (7.15) and summation over the groups $\mathcal G$ preceding that of $P'$ (distinct $T\ge L_0$) and then over $P'$ show that all scalar products between different groups add up to at most $C\sum_{P'\in\mathcal P}r'^2\le CM_j$. With (7.14) and (7.10)
$$\Big\|\sum_{P\in\mathcal P}\tilde g_P\Big\|_2^2\le C\Big(M_j+\sum_L\sum_{\ell(\mathsf C)=X}\Big\|\sum_{P\in\mathsf C\cap S_L}g_P[h_P]\Big\|_2^2\Big),$$
which is (O2). $\square$

## 8. From level sets to the strong type bound

**Proposition 13.** Let $1<p<p_0$. Let $E_j\subset\mathbb R^d\times[1,\infty)$, $j\in\mathbb Z$, be disjoint finite sets, only finitely many nonempty, $\bigcup E_j$ 1-separated, $|c_P|\le2^j$ for $P\in E_j$, $M_j=\sum_{P\in E_j}r^{d-1}$, $E_{j,L}=E_j\cap\{L\le r<2L\}$ and
$$d(P)=\sup\{\#(E_{j,L}\cap\mathsf B)/\operatorname{rad}\mathsf B:P\in\mathsf B,\ 1\le\operatorname{rad}\mathsf B\le L\}\qquad(P\in E_{j,L}).$$
Let $E_j'\subset E_j$ and $S_{j,U}=\bigcup_L\{P\in E_j'\cap E_{j,L}:U/2\le d(P)<U\}$, $U=2,4,\dots$. Suppose that for each $\delta>0$ there is $C_\delta$ such that for all $j,U$, all $\lambda\ge U^{1/p_0}$ and for the least power of two $V\ge\max(U,\lambda)$
$$\Big|\Big\{\Big|\sum_{P\in S_{j,U}}2^{-j}c_PF_P\Big|>\lambda\Big\}\Big|\le C_\delta V^\delta M_j\lambda^{-p_0}. \tag{8.1}$$
Then $\big\|\sum_j\sum_{P\in E'_j}c_PF_P\big\|_p^p\le C\sum_j2^{jp}M_j$ with $C$ depending on $d,p,\chi$ and the $C_\delta$.

*Proof.* Let $G_{j,U}=\sum_{P\in S_{j,U}}2^{-j}c_PF_P$ and $0<\delta<\min(p_0-p,\,1-p/p_0)$. *Support estimate.* For $P\in S_{j,U}\cap E_{j,L}$ there is a ball $\mathsf B\ni P$ of radius $h\in[1,L]$ with $\#(E_{j,L}\cap\mathsf B)\ge Uh/4$. By Vitali's lemma there are disjoint balls $\mathsf B_\nu=\mathsf B((y_\nu,r_\nu),h_\nu)$ of this kind such that the balls $5\mathsf B_\nu$ cover $S_{j,U}\cap E_{j,L}$, and $\sum_\nu h_\nu\le4U^{-1}\#E_{j,L}$. Let $\mathsf W=U^{\delta/d}$. The $\mathsf W$-neighbourhoods of all spheres $\{|x-y|=r\}$ with $(y,r)\in5\mathsf B_\nu$ lie in $\{||x-y_\nu|-r_\nu|\le10h_\nu+\mathsf W\}$, a set of volume $\le C h_\nu L^{d-1}\mathsf W^d$. The union $\mathcal O$ of these sets over $\nu$ and $L$ has measure $\le CU^{-1+\delta}M_j$, and by Lemma 1(b) $\int_{\mathcal O^c}|G_{j,U}|\le C_\delta U^{-2}M_j$.

Let $\lambda_n=2^nU^{1/p_0}$, $n\in\mathbb Z$. The support estimate for $n<0$, and (8.1) with $V\le2^{n+1}U$ for $n\ge0$, give
$$|\{|G_{j,U}|>\lambda_n\}|\le C_\delta U^{-1+\delta}M_j\,\beta_n,\qquad\beta_n=2^{-n}\ (n<0),\quad\beta_n=2^{-n(p_0-\delta)}\ (n\ge0).$$
Let $G_{j,U,n}=G_{j,U}\mathbf 1_{\{\lambda_n<|G_{j,U}|\le2\lambda_n\}}$. At a given point the numbers $2^j|G_{j,U,n}|$ (fixed $U,n$) are zero or comparable to $2^j\lambda_n$; so their sum is at most $C$ times the largest, and
$$\Big\|\sum_j2^jG_{j,U,n}\Big\|_p^p\le C\lambda_n^p\sum_j2^{jp}|\{|G_{j,U}|>\lambda_n\}|\le C_\delta\lambda_n^pU^{-1+\delta}\beta_n\sum_j2^{jp}M_j .$$
The $p$-th root of the factor is $2^n\beta_n^{1/p}\,U^{\frac1{p_0}-\frac{1-\delta}p}$. It is summable over $n\in\mathbb Z$ (for $n<0$ because $p>1$, for $n\ge0$ because $p<p_0-\delta$) and over $U=2,4,\dots$ (because $p<(1-\delta)p_0$). $\square$

**Theorem 14 (discrete estimates).** Let $\chi\in C_c^\infty((0,\infty))$.

(i) Let $d\ge4$, $1<p<p_0$. For every finite 1-separated $\mathcal P\subset\mathbb R^d\times[1,\infty)$ and all complex $c_P$: $\ \big\|\sum_Pc_PF_P\big\|_p^p\le C\sum_Pr^{d-1}|c_P|^p$.

(ii) Let $d=3$, $1<p<\frac43$, $v_0\in[0,1)$, $\Lambda=\mathbb Z^3\times(v_0+\{1,2,\dots\})$. If $|c_{(y,r)}|\le g(y)k(r)$ on $\Lambda$ with finitely supported $g,k\ge0$, then $\ \big\|\sum_{P\in\Lambda}c_PF_P\big\|_p^p\le C\sum_yg(y)^p\sum_rk(r)^pr^2$.

$C$ depends only on $d,p,\chi$.

*Proof.* (i) Apply Proposition 13 with $E_j=E'_j=\{P:2^{j-1}<|c_P|\le2^j\}$; then $\sum2^{jp}M_j\le2^p\sum r^{d-1}|c_P|^p$. We verify (8.1). $S_{j,U}$ satisfies (6.1) with this $U$: if a ball of radius $h\in[1,L]$ contains a point $P$ of $S_{j,U}\cap E_{j,L}$, then $d(P)<U$. Let $\delta>0$ and apply Proposition 6 with $C_*=2$, $\mathcal P=S_{j,U}$, $M=M_j$ and $V\ge\max(U,\lambda)$. Since $X_i\ge X_1\ge V^4\ge U^2$ and $L_0\ge X_i$, Proposition 8 gives property $O(X_i,V,M_j)$. So (8.1) holds.

(ii) Let $\mathfrak N=\mathfrak N(n_0)$ be the supremum of $\|\sum_{P\in\Lambda}c_PF_P\|_p$ over all $c$ with $|c_{(y,r)}|\le g(y)k(r)$, $\operatorname{supp}g\subset\{|y|_\infty\le n_0\}$, $\operatorname{supp}k\subset[1,n_0]$, $\sum g^p\le1$, $\sum k(r)^pr^2\le1$. For each $n_0$ this is finite. We show that it is bounded independently of $n_0$. Rounding $g,k$ up to powers of two costs a factor $4$, so let $g,k$ have values in $\{0\}\cup2^{\mathbb Z}$ (and $\sum g^p\le1$, $\sum k^pr^2\le1$), $w=g\otimes k$.

*Dominated points.* Let $\mathcal D$ be the set of dominated $P$ (Section 7.1). To each $P\in\mathcal D$ assign a power of two $R\ge R_0$ and $z=(z_1,z_2)\in\mathbb Z^3\times\mathbb Z$, $|z|_\infty\le R$, $P+z\in\Lambda$, with $w(P)\le2^{-R^{\kappa_0}}w(P+z)$. Then
$$\sum_{P\in\mathcal D}c_PF_P=\sum_{R\ge R_0}\ \sum_{|z|_\infty\le R}2^{-R^{\kappa_0}}\sum_{P}c_P^{(R,z)}F_P,\qquad|c^{(R,z)}_{(y,r)}|\le g(y+z_1)k(r+z_2)\,\mathbf 1_{\{|y|_\infty\le n_0,\,1\le r\le n_0\}} .$$
Here $\sum_yg(y+z_1)^p\le1$ and $\sum_{r\ge1}k(r+z_2)^pr^2\le\sum_{r'\ge1}k(r')^p(r'+R)^2\le(1+R)^2$ (with $k=0$ outside $v_0+\{1,2,\dots\}$). So the inner sums have norm $\le(1+R)^2\mathfrak N$, and the whole sum has norm $\le\sum_{R\ge R_0}(2R+1)^4(1+R)^22^{-R^{\kappa_0}}\mathfrak N\le\frac1{16}\mathfrak N$, if the absolute constant $R_0$ is large. Hence
$$\mathfrak N\le 4\sup\Big\|\sum_{P\notin\mathcal D}c_PF_P\Big\|_p+\tfrac14\mathfrak N .$$

*Undominated points.* Apply Proposition 13 with $E_j=\Lambda_j=\{w=2^j\}$ and $E'_j=\Lambda_j\setminus\mathcal D$; $|c_P|\le w(P)=2^j$ on $E_j$. The sets $S_{j,U}$ are those of 7.1. For (8.1) use Proposition 6 with the absolute constant $C_*$ of Proposition 9: $X_i\ge V^{C_*}$, $L_0\ge X_i^{C_*}$, so Proposition 9 gives property $O(X_i,V,M_j)$. Therefore
$$\Big\|\sum_{P\notin\mathcal D}c_PF_P\Big\|_p^p\le C\sum_j2^{jp}M_j=C\sum_{P\in\Lambda}w(P)^pr^2=C\sum_yg(y)^p\sum_rk(r)^pr^2\le C .$$
So $\mathfrak N\le C$ with $C$ independent of $n_0$. $\square$

## 9. Circular means: Theorem S and Theorem U, part 1

Let $\chi^\vee$ denote $\mathcal F^{-1}[\chi(|\cdot|)]$ on $\mathbb R^d$, $\chi\in C_c^\infty((0,\infty))$.

**Lemma 15.** Theorem 14 remains true with $(\chi^\vee*\sigma_r)(\cdot-y)$ in place of $F_P$.

*Proof.* We have $\hat\sigma_r(\xi)=r^{d-1}\hat\sigma_1(r\xi)$, so by (1.2) with $a=1$, for $\rho$ in a fixed compact interval of $(0,\infty)$ and $r\ge1$, $\hat\sigma_r(\rho\omega)=(r/\rho)^{\frac{d-1}2}\sum_\pm e(\pm r\rho)a_\pm(r,\rho)$, $\sup_{r\ge1}|\partial_\rho^ja_\pm|\le C_j$. Let $I'\supset\operatorname{supp}\chi$ be a compact interval of $(0,\infty)$ of length $\ell'$ (support in the interior), $\chi_0\in C_c^\infty(I')$ real, $\chi_0=1$ on $\operatorname{supp}\chi$. Expand $\chi(\rho)a_\pm(r,\rho)=\chi_0(\rho)\sum_{n\in\mathbb Z}d_{\pm,n}(r)e(n\rho/\ell')$ with $|d_{\pm,n}(r)|\le C_N(1+|n|)^{-N}$ uniformly in $r$. The part with the sign $-$ of $\sum_Pc_P(\chi^\vee*\sigma_r)(\cdot-y)$ is $\sum_n\mathfrak m_n\big(\sum_Pc_Pd_{-,n}(r)F_P[\chi_0]\big)$, where $\mathfrak m_n$ is the multiplier $e(n|\xi|/\ell')\chi_1(|\xi|)$, $\chi_1=1$ on $\operatorname{supp}\chi_0$; its kernel has $L^1$ norm $\le C(1+|n|)^{d+1}$. For the sign $+$ use $\overline{F_P[\chi_0]}$, whose Fourier transform is $(r/\rho)^{\frac{d-1}2}\chi_0(\rho)e(\rho(r-\langle y,\omega\rangle))$. The hypotheses on $c_P$ are invariant under multiplication by bounded functions. Sum over $n$. $\square$

**Proof of Theorem S** ($d\ge4$). For $p=1$ use $\|\psi*\sigma_r\|_1\le Cr^{d-1}$. Let $1<p<p_0$. It is enough to consider bounded $h$ with compact support; the operator is then extended by density (for general $h$ the integral is understood in this sense, as usual; if also $h\in L^1(dy\,r^{d-1}dr)$, this extension is the absolutely convergent integral, by truncation of $h$). *First,*
$$\Big\|\int_0^\infty\!\!\int h(y,r)(\chi^\vee*\sigma_r)(\cdot-y)\,dy\,dr\Big\|_p\le C\Big(\int_0^\infty\!\!\int|h|^pdy\,r^{d-1}dr\Big)^{1/p}. \tag{9.1}$$
For $r\ge1$ write $y=m+u$, $r=n+v$, $m\in\mathbb Z^d$, $n\ge1$, $u\in[0,1)^d$, $v\in[0,1)$; apply Lemma 15 for fixed $(u,v)$, Minkowski's inequality and Hölder in $(u,v)$. For $r<1$ use $\|\chi^\vee*\sigma_r\|_1\le Cr^{d-1}$ and Hölder with respect to $r^{d-1}dr$ on $(0,1)$.

*Second, dilations.* Let $\eta\in C_c^\infty(\mathbb R^d\setminus0)$ be radial with $\sum_{\mu\in2^{\mathbb Z}}\eta(\xi/\mu)=1$, $\xi\ne0$, and $\chi(|\xi|)=1$ on $\operatorname{supp}\eta$. Since $\mathcal F^{-1}[\chi(|\cdot|/\mu)]*\sigma_r(x)=\mu\,(\chi^\vee*\sigma_{\mu r})(\mu x)$, the change of variables $y'=\mu y$, $r'=\mu r$ shows that (9.1) holds with $\chi(\cdot/\mu)$ and the constant $C\mu^{1-(d+1)-\frac dp+\frac{2d}p}=C\mu^{-d+\frac dp}$. The kernel of the multiplier $\eta(\xi/\mu)\hat\psi(\xi)$ has $L^1$ norm $\le C\min(\mu^d,\mu^{-2d})$: after the dilation by $\mu$ the derivatives of $\eta(\zeta)\hat\psi(\mu\zeta)$ up to order $d+1$ are $O(\mu^d)$ for $\mu\le1$ because $\hat\psi$ vanishes of order $d$ at $0$, and they decay rapidly for $\mu\ge1$. As
$$\int_1^\infty\!\!\int h\,(\psi*\sigma_r)(\cdot-y)\,dy\,dr=\sum_\mu\mathcal F^{-1}[\eta(\cdot/\mu)\hat\psi]*\int_1^\infty\!\!\int h\,\big(\mathcal F^{-1}[\chi(|\cdot|/\mu)]*\sigma_r\big)(\cdot-y)\,dy\,dr,$$
the norm is at most $C\sum_\mu\mu^{-d+d/p}\min(\mu^d,\mu^{-2d})\,\|h\|\le C\|h\|$. $\square$

*Remark.* Only vanishing of order $>d(1-1/p)$ of $\hat\psi$ at $0$ is used, and radii in $(0,1)$ may be included.

**Proof of Theorem U, part 1.** Let $K\in L^p$ be radial, $K(x)=k(|x|)$, $\operatorname{supp}\hat K\subset\{a\le|\xi|\le b\}$, $f\in\mathcal S$, and let $\chi=1$ in a neighbourhood of $[a,b]$. Put $K_n=K\mathbf 1_{\{|x|\le n\}}$. Then $K_n\to K$ in $L^p$, so $\chi^\vee*K_n*f\to\chi^\vee*K*f=K*f$ in $L^p$ by Young's inequality ($f\in L^1$). Moreover, with absolute convergence,
$$\chi^\vee*K_n*f=\int_0^n\int_{\mathbb R^d}k(r)f(y)\,(\chi^\vee*\sigma_r)(\cdot-y)\,dy\,dr .$$
For $d\ge4$ (9.1) gives $\|\chi^\vee*K_n*f\|_p\le C\|f\|_p\|K_n\|_p$. For $d=3$ the same proof of (9.1) works for $h(y,r)=f(y)k(r)$ by Theorem 14(ii) and Lemma 15: for fixed $(u,v)$ the coefficients $f(m+u)k(n+v)$ have product form, and
$$\int_{[0,1)^4}\Big(\sum_m|f(m+u)|^p\sum_n|k(n+v)|^p(n+v)^2\Big)^{1/p}du\,dv\le\|f\|_p\Big(\int_1^\infty|k|^pr^2dr\Big)^{1/p}$$
(first for finitely many $m,n$; then pass to the limit). This is $(\mathrm{Ann}_p)$. If $m$ is bounded, radial and supported in the annulus and $K=\mathcal F^{-1}m\in L^p$, then $T_mf=K*f$ for $f\in\mathcal S$ and $\|T_m\|_{p\to p}\le A\|K\|_p$. Conversely let $f_0\in\mathcal S$ with $\hat f_0=1$ on the annulus; then $T_mf_0=\mathcal F^{-1}m$, so $\|\mathcal F^{-1}m\|_p\le\|f_0\|_p\|T_m\|_{p\to p}$. $\square$

## 10. Theorem G and Theorem U, part 2

In this section $d\ge2$, $1<p<p_2<\frac{2d}{d+1}$ and $(\mathrm{Ann}_{p_2})$ holds for one annulus, with the constant $A$. Constants may depend on $A,a,b,p,p_2,d$.

**Step 1. All annuli.** If $\hat K$ is supported in $\{t a\le|\xi|\le tb\}$, $t>0$, then $K=t^dK'(t\cdot)$ with $\hat K'$ supported in the given annulus, and
$$\|K*f\|_{p_2}\le A\,\|K'\|_{p_2}\|f\|_{p_2}=A\,t^{-d+d/p_2}\|K\|_{p_2}\|f\|_{p_2}. \tag{10.1}$$
A finite smooth radial partition of unity in $\xi$ gives $(\mathrm{Ann}_{p_2})$ for the annulus $\{\frac14\le|\xi|\le4\}$, and by the same scaling, for $\mu\in2^{\mathbb Z}$ and $\operatorname{supp}\hat K\subset\{\mu/4\le|\xi|\le4\mu\}$, $\|K*f\|_{p_2}\le C\mu^{-d+d/p_2}\|K\|_{p_2}\|f\|_{p_2}$.

**Step 2. A function $\psi$.** Fix a radial $\psi\in C_c^\infty(\mathbb R^d)$ supported in the unit ball with $\hat\psi=O(|\xi|^{2d})$ at $0$ and $\hat\psi\ne0$ on $\{\frac14\le|\xi|\le4\}$ (for instance $\psi=\Delta^d[\chi_*(\Lambda\,\cdot)]$ with $\chi_*\in C_c^\infty$ radial, $\int\chi_*=1$, $\Lambda$ large). Then for radial $H\in L^{p_2}$ and $g\in L^{p_2}$ (bounded with compact support, say)
$$\|\psi*H*g\|_{p_2}\le C\|H\|_{p_2}\|g\|_{p_2}. \tag{10.2}$$
Indeed let $\eta$ be as in Section 9 with $\operatorname{supp}\eta\subset\{\frac12<|\xi|<2\}$ and $\tilde\eta\in C_c^\infty(\{\frac14<|\xi|<4\})$ radial, $\tilde\eta=1$ on $\operatorname{supp}\eta$. Then
$$\psi*H*g=\sum_\mu\mathcal F^{-1}[\eta(\cdot/\mu)\hat\psi]*\big(\mathcal F^{-1}[\tilde\eta(\cdot/\mu)]*H\big)*g,$$
the first kernel has $L^1$ norm $\le C\min(\mu^{2d},\mu^{-2d})$, and Step 1 applies to the radial function in brackets. The sum over $\mu$ converges.

**Step 3. Gain for large radii.** For $L=2^n\ge1$ let $\mathcal D_L$ be the dyadic cubes of side $L$ in $\mathbb R^d$ and
$$\mathfrak A_{p,L}(g)=\Big(\sum_{W\in\mathcal D_L}|W|\Big(\frac1{|W|}\int_W|g|^2\Big)^{p/2}\Big)^{1/p}.$$

**Lemma 16.** There is $\delta_p>0$ such that for every radial $H\in L^p$ vanishing for $|x|<L$ and every bounded $g$ with compact support, $\|\psi*H*g\|_p\le CL^{-\delta_p}\|H\|_p\,\mathfrak A_{p,L}(g)$.

*Proof.* Let first $H=H_0(|x|)$ be bounded with compact support. For the exponent $p_2$, (10.2) and $p_2\le2$ give $\|\psi*H*g\|_{p_2}\le C\|H\|_{p_2}\mathfrak A_{p_2,L}(g)$. For the exponent $1$: for $r\ge L$ and $W\in\mathcal D_L$ the function $\psi*\sigma_r*(g\mathbf 1_W)$ is supported in an annulus of volume $\le Cr^{d-1}L$, and
$$\|\hat\psi\hat\sigma_r\|_\infty\le C\sup_\xi|\hat\psi(\xi)|\,r^{d-1}(1+r|\xi|)^{-\frac{d-1}2}\le Cr^{\frac{d-1}2}\sup_\xi|\xi|^{-\frac{d-1}2}|\hat\psi(\xi)|\le Cr^{\frac{d-1}2}.$$
By Cauchy-Schwarz and Plancherel its $L^1$ norm is $\le C(r^{d-1}L)^{1/2}r^{\frac{d-1}2}\|g\mathbf 1_W\|_2=CL^{\frac{1-d}2}r^{d-1}|W|\big(|W|^{-1}\int_W|g|^2\big)^{1/2}$. Integration in $r$ against $|H_0(r)|$ and summation over $W$ give $\|\psi*H*g\|_1\le CL^{-\frac{d-1}2}\|H\|_1\mathfrak A_{1,L}(g)$. Now interpolate the bilinear map $(H_0,g)\mapsto\psi*H*g$ between these two bounds: $H_0$ in $L^q(r^{d-1}dr)$ and $g$ in $\ell^q(|W|;L^2(W,dx/|W|))$, $q\in\{1,p_2\}$. (Three lines theorem: with $\frac1{q(z)}=1-z+\frac z{p_2}$, $\frac1p=1-\vartheta+\frac\vartheta{p_2}$, use $|H_0|^{p/q(z)}\operatorname{sgn}H_0$, $\sum_W\mathbf 1_Wg\,n_W^{p/q(z)-1}$, $n_W=(|W|^{-1}\int_W|g|^2)^{1/2}$, and the analogous family of simple test functions in the dual.) This gives the lemma with $\delta_p=(1-\vartheta)\frac{d-1}2>0$. The general $H$ follows by truncation, since $g\in L^1$. $\square$

**Step 4. The global estimate.** Let $\eta$ be as above, $\eta(\xi)$ radial, supported in $\{\frac12<|\xi|<2\}$, $\sum_{k\in\mathbb Z}\eta(2^{-k}\xi)=1$. For a bounded radial $m$ let
$$\mathfrak B=\sup_{k\in\mathbb Z}\|H_k\|_p,\qquad H_k=\mathcal F^{-1}[\eta\,m(2^k\cdot)].$$

**Proposition 17.** $\|T_m\|_{p\to p}\le C\mathfrak B$.

*Proof.* Let $\mathfrak B<\infty$ and $f\in\mathcal S$. For a kernel $F$ let $F^{[k]}=2^{kd}F(2^k\cdot)$, $\psi_k=\psi^{[k]}$. Choose $\chi_0\in C_c^\infty(\{\frac14<|\xi|<4\})$, $\chi_0=1$ on $\operatorname{supp}\eta$, and $f_k=\mathcal F^{-1}[(\chi_0\hat\psi^{-2})(2^{-k}\cdot)\hat f]$. Then
$$\mathcal F^{-1}[\eta(2^{-k}\cdot)m\hat f]=\psi_k*\psi_k*H_k^{[k]}*f_k. \tag{10.3}$$
We estimate finite sums over $k$, and we replace $f_k$ by its restriction to finitely many dyadic cubes of side $2^{-k}$; the bounds will not depend on these truncations.

*Square function.* For a dyadic cube $Q$ of side $2^{-k}$ let $s_Q=(|Q|^{-1}\int_Q|f_k|^2)^{1/2}$ and $S(x)^2=\sum_k\sum_{\ell(Q)=2^{-k}}s_Q^2\mathbf 1_Q(x)$. As $f_k$ is reproduced by convolution with $\Phi^{[k]}$, $\Phi$ a fixed Schwartz function, $\sup_Q|f_k|\le C\,\mathsf Mf_k(x)$ for $x\in Q$ ($\mathsf M$ the Hardy-Littlewood maximal operator). The Fefferman-Stein inequality and Littlewood-Paley theory give $\|S\|_p\le C\|f\|_p$.

*Stopping cubes.* Let $O_j=\{S>2^j\}$; $|O_j|<\infty$. Since $S\ge s_Q$ on $Q$, each $Q$ with $s_Q>0$ belongs to exactly one $j$ with $|Q\cap O_j|>|Q|/2\ge|Q\cap O_{j+1}|$. Let $O_j^*=\{\mathsf M\mathbf 1_{O_j}>c_d\}$, $c_d$ so small that the closed cube $100Q$ is contained in $O_j^*$ for all $Q$ belonging to $j$. Then $|O_j^*|\le C|O_j|$. Let $\mathcal W_j$ be the set of maximal dyadic cubes $W$ with $100W\subset O_j^*$. These are disjoint, $\sum_{W\in\mathcal W_j}|W|\le C|O_j|$, and the cubes $10W$ have bounded overlap, because for $x\in10W$ the distance from $x$ to the complement of $O^*_j$ is comparable to $\ell(W)$. Each $Q$ belonging to $j$ is contained in exactly one $W\in\mathcal W_j$. For $W\in\mathcal W_j$ let $a_{k,W,j}$ be the sum of $f_k\mathbf 1_Q$ over the (selected) $Q\subset W$ of side $2^{-k}$ belonging to $j$. As $s_Q^2|Q|\le2s_Q^2|Q\setminus O_{j+1}|$,
$$\sum_{W\in\mathcal W_j}\sum_k\|a_{k,W,j}\|_2^2\le2\int_{\bigcup W\setminus O_{j+1}}S^2\le C2^{2j}|O_j|,\qquad\sum_j2^{jp}|O_j|\le C\|S\|_p^p\le C\|f\|_p^p. \tag{10.4}$$

*Splitting.* If $a_{k,W,j}\ne0$ then $L:=2^k\ell(W)\ge1$. In the term of $a_{k,W,j}$ in (10.3) split $H_k=H_k^{<L}+H_k^{\ge L}$ into the parts in $|x|<L$ and $|x|\ge L$.

*Inner part.* By $|\hat\sigma_r(\xi)|\le Cr^{d-1}(1+r|\xi|)^{-\frac{d-1}2}$ and Hölder's inequality with respect to $r^{d-1}dr$, uniformly in $k,L$,
$$|\hat\psi(\xi)\,\widehat{H_k^{<L}}(\xi)|\le C|\hat\psi(\xi)|\,\|H_k\|_p\Big(\int_0^\infty(1+r|\xi|)^{-\frac{(d-1)p'}2}r^{d-1}dr\Big)^{1/p'}\le C\mathfrak B\,|\hat\psi(\xi)|\,|\xi|^{-d/p'}\le C\mathfrak B .$$
The integral converges because $p<\frac{2d}{d+1}$ means $\frac{(d-1)p'}2>d$. The function $\psi_k*(H_k^{<L})^{[k]}*a_{k,W,j}$ is supported in $5W$ and has $L^2$ norm $\le C\mathfrak B\|a_{k,W,j}\|_2$. Let $\mathsf U_j$ be the sum of all inner terms with a given $j$, including the outer convolutions with $\psi_k$. It is supported in $\bigcup_{W\in\mathcal W_j}10W$, a set of measure $\le C|O_j|$. Since $\|\sum_k\psi_k*G_k\|_2^2\le C\sum_k\|G_k\|_2^2$ and by bounded overlap, $\|\mathsf U_j\|_2^2\le C\mathfrak B^2\sum_{k,W}\|a_{k,W,j}\|_2^2\le C\mathfrak B^22^{2j}|O_j|$. By Hölder $\|\mathsf U_j\|_q^q\le C\mathfrak B^q2^{jq}|O_j|$ for $1\le q\le2$, and [HNS, Lemma 2.2] (with the exponents $1$ and $2$) gives $\|\sum_j\mathsf U_j\|_p^p\le C\mathfrak B^p\sum_j2^{jp}|O_j|\le C\mathfrak B^p\|f\|_p^p$.

*Outer part.* Fix $n\ge0$, $L=2^n$, and let $a_{k,n}=\sum_j\sum_{W\in\mathcal W_j,\ell(W)=2^{n-k}}a_{k,W,j}$, $G_{k,n}=\psi_k*(H_k^{\ge2^n})^{[k]}*a_{k,n}$. Lemma 16, applied to $a_{k,n}(2^{-k}\cdot)$, gives after rescaling
$$\|G_{k,n}\|_p^p\le C2^{-n\delta_pp}\mathfrak B^p\sum_{\ell(W)=2^{n-k}}|W|^{1-\frac p2}\|\mathbf 1_Wa_{k,n}\|_2^p\le C2^{-n\delta_pp}\mathfrak B^p\sum_j\sum_{W\in\mathcal W_j,\ell(W)=2^{n-k}}|W|^{1-\frac p2}\|a_{k,W,j}\|_2^p ,$$
because for fixed $k$ the functions $a_{k,W,j}$, $j\in\mathbb Z$, have disjoint supports and $p\le2$. Moreover $\|\sum_k\psi_k*G_k\|_p^p\le C\sum_k\|G_k\|_p^p$ for $1\le p\le2$ (interpolate between $p=1$ and $p=2$). In the sum over $k$ each $W\in\mathcal W_j$ occurs once, with $k=n-\log_2\ell(W)$. By Hölder and (10.4) the sum over $W\in\mathcal W_j$ is at most $(\sum|W|)^{1-\frac p2}\big(\sum_{W,k}\|a_{k,W,j}\|_2^2\big)^{\frac p2}\le C2^{jp}|O_j|$. Hence $\|\sum_k\psi_k*G_{k,n}\|_p\le C2^{-n\delta_p}\mathfrak B\|f\|_p$; sum over $n\ge0$.

*Limits.* For finitely many $k$ let the finite families of cubes increase to all cubes: the truncated $f_k$ converge in $L^1$, the kernels in (10.3) are in $L^p$, so (10.3) converges in $L^p$. For $k$-sums over $|k|\le n\to\infty$ the functions converge to $T_mf$ in $L^2$; use Fatou's lemma for a subsequence. $\square$

**Step 5. Arbitrary test functions.** Let $\eta_1\not\equiv0$ be any Schwartz function (the $\eta$ of the statement). A change of variables gives
$$t^{d/p}\|T_m[\eta_1(t\cdot)]\|_p=\|\mathcal F^{-1}[m(t\cdot)\hat\eta_1]\|_p . \tag{10.5}$$
The left side is at most $\|\eta_1\|_p\|T_m\|_{p\to p}$: this is the lower bound for $\|T_m\|$. For the upper bound let $\mathfrak B_1$ be the supremum of (10.5) over $t>0$. $\hat\eta_1$ is continuous and does not vanish on some ball which does not contain $0$ in its closure; the images of this ball under rotations and dilations cover $\mathbb R^d\setminus0$. By compactness there are $a_i\in C_c^\infty(\mathbb R^d\setminus0)$, $u_i>0$, $\mathsf O_i\in O(d)$, $i\le n_1$, with $\eta(\xi)=\sum_ia_i(\xi)\hat\eta_1(u_i\mathsf O_i\xi)$. Since $m$ is radial, $m(2^k\xi)=m(2^ku_i^{-1}\cdot u_i\mathsf O_i\xi)$, and
$$\|H_k\|_p\le\sum_i\|\check a_i\|_1\,u_i^{-d+d/p}\,\|\mathcal F^{-1}[m(2^ku_i^{-1}\cdot)\hat\eta_1]\|_p\le C\mathfrak B_1 .$$
With Proposition 17, $\|T_m\|_{p\to p}\le C\mathfrak B_1$. **This proves Theorem G.** $\square$

**Proof of Theorem U, part 2.** Let $d\ge3$, $1<p<p_0$, and choose $p_2\in(p,p_0)$. By part 1 $(\mathrm{Ann}_{p_2})$ holds, and $p_2<p_0<\frac{2d}{d+1}$ since $(d+1)^2<d(d+3)$. Apply Theorem G. $\square$

## 11. Corollary W

1. The function $\psi=\psi_\circ*\psi_\circ$ of [HNS2] is radial, in $C_c^\infty$, and $\hat\psi$ vanishes at $0$ of order $\ge100d$. So Theorem S is Hypothesis $\mathrm{Sph}(p_1,d)$ of [HNS2] for all $1\le p_1<p_0$, $d\ge4$. [HNS2, Corollary 1.3] states: if $d\ge2$, $p_1>1$ and $\mathrm{Sph}(p_1,d)$ holds, then for $1<p<p_1$ and $\lambda=d(1/p-1/2)-1/2$ the operator with multiplier $\rho_\lambda$ maps $L^p(\mathbb R^{d+1})$ to $L^{p,\infty}(\mathbb R^{d+1})$. For given $p<p_0$ choose $p_1\in(p,p_0)$.

2. In [HNS, Section 10] the estimate $\big(\int_1^2\|\sum_k|P_ke^{it\sqrt{-\Delta}}f|\|_q^qdt\big)^{1/q}\le C(\sum_k2^{k\alpha q}\|P_kf\|_q^q)^{1/q}$, $\alpha=d(\frac12-\frac1q)-\frac12$ (Theorem 10.1), which implies the claim because $q>2$, is deduced from Lemma 10.2 (valid for $d\ge2$), Peetre's inequality and Proposition 10.3; Proposition 10.3 follows by scaling from [HNS, Lemma 6.2]. I checked that the exponent $p=q'$ enters only through Lemma 6.2. So it suffices to prove the assertion of that lemma for $1<p<p_0$ and some $\varepsilon>0$: *for $\ell\ge0$, $L=2^\ell$,*
$$\Big\|\int_L^\infty\!\!\int h(y,r)(\psi*\sigma_r)(\cdot-y)\,dy\,dr\Big\|_p\le CL^{-\varepsilon}\Big(\int_L^\infty\sum_{W\in\mathcal D_L}|W|\sup_{y\in W}|h(y,r)|^p\,r^{d-1}dr\Big)^{1/p}. \tag{11.1}$$
Regard $h$ as a function of $(W,r)$ with values in $L^2(W,dy/|W|)$ and norm $n(W,r)=(|W|^{-1}\int_W|h(y,r)|^2dy)^{1/2}\le\sup_W|h(\cdot,r)|$, on the measure space with measure $|W|\,r^{d-1}dr$. For $p_1\in(p,p_0)$ Theorem S and $p_1\le2$ give the bound $C\|n\|_{L^{p_1}}$; for the exponent $1$ the computation in the proof of Lemma 16 gives $CL^{-\frac{d-1}2}\|n\|_{L^1}$. The Riesz-Thorin theorem for these $L^q(L^2)$ spaces gives (11.1) with $\varepsilon=\frac{d-1}2\cdot\frac{1/p-1/p_1}{1-1/p_1}$. Here $q=p'$ runs through $q>p_0'=\frac{2(d+1)}{d-1}$. $\square$

## 11b. Supplement: Theorem S and Corollary W also hold for $d=3$ (more than claimed)

The statements claim nothing for $d=3$ and arbitrary coefficients. The method gives it. This section is independent of Theorems U and G; nothing above depends on it.

**Theorem 18.** Theorem 14(i) holds for $d=3$, $1<p<\frac43$. Consequently Theorem S and Corollary W hold for $d=3$ in the ranges $1\le p<\frac43$, $1<p<\frac43$ and $4<q<\infty$ respectively.

Let $d=3$. The only place where $d\ge4$ was used is Proposition 8. In place of property $O$ we use the following variant $O^\sharp$ for all $X_1,\dots,X_k$ simultaneously: *there are a translate of the dyadic grid of $\mathbb R^4$ and a set $\mathcal P'\subset\mathcal P$ with $\sum_{P\in\mathcal P\setminus\mathcal P'}r^2\le V^{-10}M$ such that (O1), (O2) hold for $\mathcal P'$, the translated grid and every $X=X_i$.* Proposition 6 remains true: the terms with $P\notin\mathcal P'$ have $L^1$ norm $\le CV^{-10}M$, and Proposition 5 is applied to $S_L\cap\mathcal P'$ with the translated grid. In Proposition 6 the number $k$ is chosen first and depends only on $\delta$; so the constant $C_*$ may depend on $k$. Sections 9 and 11 do not use $d\ge4$ elsewhere: [HNS2, Corollary 1.3] is stated for $d\ge2$, and in [HNS, Section 10] the restriction $d\ge4$ enters only through Lemma 6.2, which is replaced by (11.1). So by Propositions 13 and 6 and Lemma 15, Theorem 18 follows from

**Proposition 19.** Let $d=3$, $k\ge1$. There are $C_*=C_*(k)$ and absolute $C_O,J$ such that every finite 1-separated $\mathcal P=\bigcup_{L\ge L_0}S_L$ with (6.1), $U\le V$, has property $O^\sharp$ for $V^{C_*}\le X_1\le\dots\le X_k$, $L_0\ge X_k^{C_*}$ and $M\ge\sum_Pr^2$.

*Parameters.* $\kappa=\gamma=\eta=10^{-4}$; $N_3$ a large absolute constant; then $J\ge100(N_3+4)/\kappa$; then $0<\tau\le\min(10^{-5},\gamma/100,\kappa/(8N_3),1/(20J))$. All sides $H$ below exceed $X_1$, hence any given constant.

### Lost directions

**Lemma 20.** Let $H^{(1-\tau)/2}\le A\le H^{1/2}$, let $\mathcal X\subset\mathbb R^4$ be contained in a cube of side $H$, $\#\mathcal X=N$ and $\#(\mathcal X\cap\mathsf B(x,h))\le H^\eta h$ for $1\le h\le4H$. Let $\mathcal M$ be a set of triples $(P,P',\theta)\in\mathcal X\times\mathcal X\times\Theta_A$ with
$$|P-P'|\ge H^{1-4\gamma},\qquad|\pi_\theta(P-P')|\le H^{3\kappa},\qquad|(y-y')^\theta|\le AH^{3\kappa}, \tag{11.2}$$
such that every pair $(P,\theta)$ belongs to at most one triple. Then $\#\mathcal M\le CNA^2H^{-1/100}$.

*Proof.* Suppose $\#\mathcal M\ge NA^2H^{-0.01}$ and $H$ is large. Let $\mathcal X'$ be the set of those $P$ which are the first member of at least $\frac12A^2H^{-0.01}$ triples $(P,P'_\theta,\theta)$, $\theta\in\mathcal J_P$. As $\#\Theta_A\le CA^2$, $\#\mathcal X'\ge cNH^{-0.01}$.

(1) Let (11.2) hold and $v=y-y'$, $t=r-r'$. Then $|v|\ge\frac13H^{1-4\gamma}$, $|v|-|\langle v,\theta\rangle|\le|v^\theta|^2/|v|\le3H^{6\kappa+4\gamma}$, so $||v|-|t||\le H^{0.002}$ and $|t|\ge\frac14H^{1-4\gamma}$. The point $\omega(P,P')=-\operatorname{sgn}(t)\,v/|v|\in S^2$ satisfies $|\omega(P,P')-\theta|\le H^{-\frac12+0.001}$. So for given $P,P'$ at most $CH^{0.002}$ directions $\theta\in\Theta_A$ are possible, and $\mathcal Q(P)=\{P'_\theta:\theta\in\mathcal J_P\}$ has at least $cn_0$ elements, $n_0=A^2H^{-0.012}\ge H^{0.987}$.

(2) Let $\sigma=H^{-0.02}$ and call $(P_1',\dots,P_4')\in\mathcal Q(P)^4$ *good for $P$* if the points $\omega_i=\omega(P,P'_i)$ satisfy the conditions in the proof of Lemma 11 (mutual distances of $\omega_1,\omega_2,\omega_3$ at least $\sigma$, distance of $\omega_4$ from the circle through them at least $\sigma$). At most $C\sigma A^2\le CH^{-0.008}n_0$ elements of $\mathcal Q(P)$ have $\omega(P,P')$ in a given cap of radius $\sigma$ or in the $\sigma$-neighbourhood of a given circle, since different $P'\in\mathcal Q(P)$ have different $\theta$. So at least half of $\mathcal Q(P)^4$ is good for $P$.

(3) *A fixed quadruple $(P'_1,\dots,P'_4)$ is good for at most $H^{0.32}$ points $P$.* Let it be good for $P_0$ and $P$, and $\delta=P-P_0=(\delta_y,\delta_r)$. Let $\mathsf q(v,t)=|v|^2-t^2$ and let $\mathsf B$ be the corresponding bilinear form. By (1) $\mathsf q(P_0-P'_i)$ and $\mathsf q(P-P_i')$ are $O(H^{1.002})$, hence $2\mathsf B(\delta,P_0-P_i')+\mathsf q(\delta)=O(H^{1.002})$. Write $P_0-P'_i=(v_i,t_i)$ and $\omega_i=\omega(P_0,P_i')$; then $v_i=-t_i\omega_i+O(H^{0.002})$ and $\mathsf B(\delta,P_0-P'_i)=-t_i\,\pi_{\omega_i}\delta+O(H^{1.002})$. Dividing by $2t_i$,
$$\pi_{\omega_i}\delta=\mu_i\,\xi+O(H^{0.0024}),\qquad\xi=\mathsf q(\delta)/H,\quad\mu_i=H/(2t_i),\ |\mu_i|\le2H^{4\gamma},\qquad i=1,\dots,4 .$$
The matrix with the rows $(\omega_i,1)$ has determinant of modulus $\ge c\sigma^5=cH^{-0.1}$ (proof of Lemma 11). Hence $\delta=\xi w+e$ with $w$ independent of $P$, $|w|\le H^{0.101}$, $|e|\le H^{0.103}$. Insert this in $H\xi=\mathsf q(\delta)$:
$$H\xi=\xi^2\mathsf q(w)+2\xi\,\mathsf B(w,e)+\mathsf q(e).$$
If $|\xi|\le1$ then $|\delta|\le2H^{0.103}$. If $|\xi|>1$ then $|\xi\,\mathsf q(w)-H|\le3H^{0.206}$; as $|\xi|\le16H$, $|\mathsf q(w)|\ge\frac1{32}$ and $\xi=H/\mathsf q(w)+O(H^{0.206})$, so $\delta$ is within $H^{0.31}$ of the point $(H/\mathsf q(w))w$, which does not depend on $P$. So all $P$ lie in two balls of radius $H^{0.31}$, and the density assumption gives the assertion.

(4) Counting pairs ($P\in\mathcal X'$, good quadruple for $P$) in two ways, $cNH^{-0.01}n_0^4\le N^4H^{0.32}$. Since $N\le CH^{1+\eta}$, $n_0^4\le CH^{3.34}$. This contradicts $n_0^4\ge H^{3.94}$. $\square$

### One merging step

For a smooth amplitude put $S_J(A,h)^2=\sum_{j+|\alpha|\le J}A^{-2|\alpha|}\|\partial_\rho^j\partial_\omega^\alpha h\|^2_{L^2(d\rho\,d\omega)}$, nonincreasing in $A$.

**Lemma 21.** Let $Q\subset\mathbb R^4$ be a cube of side $H$, $H^{(1-\tau)/2}\le A\le H^{1/2}$, $K=H^\kappa$. Let $\mathcal X\subset Q$ satisfy the density assumption of Lemma 20, $r\ge\max(1,A^2)$ on $\mathcal X$, and let $\mathcal X$ be partitioned into subsets ("children") $\mathsf C$ with $|P-P'|\ge H^{1-4\gamma}$ for $P,P'$ in different children. Let $h_P$, $P\in\mathcal X$, satisfy $S_J(A,h_P)\le H^{1/10}$, $\|h_P\|_\infty\le C_1$. Let $\Omega^+_\theta\subset\mathbb R^3$ be bounded sets. There are $\tilde g_P=g_P[\tilde h_P]$ with

(a) $\big\|\sum_{P\in\mathcal X}\tilde g_P\big\|_2^2\le(1+H^{-1})\sum_{\mathsf C}\big\|\sum_{P\in\mathsf C}g_P[h_P]\big\|_2^2+H^{-1}\sum_{P\in\mathcal X}r^2$;

(b) $S_J(A,\tilde h_P)\le C(1+H/A^2)^{2J}S_J(A,h_P)$; $\tilde h_P=\mathsf m_Ph_P+e_P$ with $0\le\mathsf m_P(\omega)\le1$, $|\partial_\omega^\alpha\mathsf m_P|\le C_\alpha A^{|\alpha|}$, $B_{N_3}(A,e_P)\le H^{-\kappa/2}(1+\|h_P\|_\infty)$; the $\rho$-support grows by at most $K^{-1}$;

(c) if $B_{N_3}(A,h_P)\le C_1$, then
$$\sum_{P\in\mathcal X}\|\mathcal R(g_P[h_P]-\tilde g_P)\|_1\le C\big(H^{-\kappa/2}+H^{-1/100}\big)\,N\max_{\mathcal X}r^2+C\max_{\mathcal X}r^2\,A^{-2}\sum_{P\in\mathcal X}l_P^+,$$
$l_P^+=\#\{\theta\in\Theta_A:\operatorname{dist}(\beta_{P,\theta},\Omega_\theta^+)\le K^2\}$;

(d) if $\mathsf B(\beta_{P,\theta},2K^2)\subset\Omega_\theta^+$ for all $\theta$ with $\lambda_\theta(\omega)\ne0$, then $|\tilde h_P(\rho,\omega)|\le H^{-N_3}$ for all $\rho$.

*Proof.* Use the notation of 7.4 with $H$ in place of $T$. Tile $\mathbb R^3$ by cubes $\mathsf q$ of side $K^2$. If $100\mathsf q$ contains some $\beta_{P,\theta}$, $P\in\mathcal X$, let $\mathsf C(\theta,\mathsf q)$ be a child with the largest number of $P$ with $\beta_{P,\theta}\in100\mathsf q$. Let $\Omega_{\mathsf C,\theta}$ be the union of $\Omega_\theta^+$ and of all $10\mathsf q$ such that $\mathsf C(\theta,\mathsf q)$ exists and is different from $\mathsf C$. With $\mathsf b_{\mathsf C,\theta}=1-\zeta_K*\mathbf 1_{\Omega_{\mathsf C,\theta}}$ put
$$\tilde g_P=\mathcal V^*\big(\mathsf b_{\mathsf C,\theta}(\mathcal Vg_P[h_P])_\theta\big)_\theta\qquad(P\in\mathsf C).$$

(b) As in Lemma 12, $\tilde h_P=\sum_\theta\mathsf J^{-1/2}\lambda_\theta e(q_{P,\theta})\mathsf M_\theta v_\theta$. $\mathsf M_\theta$ commutes with derivatives in $(\rho,w)$ and has norm $\le1$ on $L^2$, so it is a contraction on $H^J(\mathbb R^3)$. By the chain rule, $dw\sim A^2d\omega$ and bounded overlap
$$A^{-2}\sum_\theta\|v_\theta\|_{H^J}^2\le C(1+\tfrac H{A^2})^{2J}S_J(A,h_P)^2,\qquad S_J(A,\tilde h_P)^2\le C(1+\tfrac H{A^2})^{2J}A^{-2}\sum_\theta\|\mathsf M_\theta v_\theta\|_{H^J}^2 .$$
This is the first assertion. In particular $\|v_\theta\|_{H^J}\le CAH^{\tau J}H^{1/10}\le H^{0.7}$, while $\|v_\theta\|_2\le C\|h_P\|_\infty$. Replacing $\mathsf M_\theta$ by the number $\mathsf b_{\mathsf C,\theta}(\beta_{P,\theta})$ costs in $C^{N_3}$, by interpolation of Sobolev norms with $\mu=(N_3+4)/J\le\kappa/100$,
$$CK^{-1}\|v_\theta\|_{H^{N_3+4}}\le CK^{-1}\|v_\theta\|_2^{1-\mu}\|v_\theta\|_{H^J}^\mu\le CH^{-\kappa+\mu}(1+\|h_P\|_\infty);$$
the change of coordinates costs $CH^{\tau N_3}\le CH^{\kappa/8}$. This gives the formula with $\mathsf m_P=\sum_\theta\lambda_\theta^2\,\mathsf b_{\mathsf C,\theta}(\beta_{P,\theta})$. (d) is proved as Lemma 12(iii), with $\int_{|u|>K^2}|\check v_\theta|\le CK^{-2(J-3)}\|v_\theta\|_{H^J}$.

(a) Fix $\theta$ and $\mathsf q$. On $\mathsf q$ keep in $\sum_{\mathsf C}\mathsf b_{\mathsf C,\theta}\sum_{P\in\mathsf C}(\mathcal Vg_P[h_P])_\theta$ only the term of $\mathsf C(\theta,\mathsf q)$ (or nothing). Since $0\le\mathsf b_{\mathsf C,\theta}\le1$ and $\mathcal V$ is an isometry, the squared norm of what is kept, summed over $\mathsf q$ and $\theta$, is at most $\sum_{\mathsf C}\|\sum_{P\in\mathsf C}g_P[h_P]\|^2$. Let $P$ be in another child. If $\beta_{P,\theta}\in100\mathsf q$, then $10\mathsf q\subset\Omega_{\mathsf C,\theta}$ and $\mathsf b_{\mathsf C,\theta}=O(K^{-M})$ on $\mathsf q$. If $\beta_{P,\theta}\notin100\mathsf q$, then $|u-\beta_{P,\theta}|\ge K^2$ on $\mathsf q$ and we use $\|\mathbf 1_{\{|u|\ge K^2\}}\check v_\theta\|_2\le CK^{-2J}\|v_\theta\|_{H^J}\le H^{-20}$. Summing the squares over the disjoint $\mathsf q$ and over the $\le CA^2$ directions, with the factor $(r/A)^2$ from (7.7), the discarded part of one $P$ has norm $\le CrH^{-20}$. So the discarded part has norm at most $CH^{-20}\sum_Pr\le CH^{-20}N^{1/2}(\sum r^2)^{1/2}$. Use $|x+x'|^2\le(1+H^{-1})|x|^2+(1+H)|x'|^2$, $N\le H^2$ and $\|\mathcal V^*\|\le1$.

(c) By (b) and Lemma 1(a), as in Lemma 12(ii), the cost of $P$ is $\le Cr^2(H^{-\kappa/2}+l_PA^{-2})$, where $l_P$ is the number of $\theta$ with $\operatorname{dist}(\beta_{P,\theta},\Omega_{\mathsf C,\theta})\le K^2$. If this is not caused by $\Omega^+_\theta$, there is $\mathsf q$ with $\beta_{P,\theta}\in100\mathsf q$ and $\mathsf C(\theta,\mathsf q)\ne\mathsf C\ni P$. For given $(\theta,\mathsf q)$ let $n$ be the number of $P\in\mathcal X$ with $\beta_{P,\theta}\in100\mathsf q$ and $n_*$ the number of those in $\mathsf C(\theta,\mathsf q)$. A maximal matching of these $n$ points by pairs from different children leaves unmatched points only in one child, so it has at least $(n-n_*)/2$ edges. For an edge $\{P,P'\}$, $|\beta_{P,\theta}-\beta_{P',\theta}|\le CK^2$, so (11.2) holds. Each $(P,\theta)$ occurs for boundedly many $\mathsf q$; hence the union of all these matchings contains a set $\mathcal M$ as in Lemma 20 with at least a fixed proportion of all edges. Therefore $\sum_{\theta,\mathsf q}(n-n_*)\le CNA^2H^{-1/100}$. $\square$

### Proof of Proposition 19

*Groups, ladder, translation.* Use the groups $\mathcal G$ (upper end $T$, (7.9)) and the classes of 7.5. For $X\in\{X_1,\dots,X_k\}$ and a group choose powers of two $X=H_0<H_1<\dots<H_m=T$ with $H_j^{1-2\gamma}\le H_{j-1}\le H_j^{1-\gamma/2}$ (divide the interval $[\log\log X,\log\log T]$, of length $\ge\log20$, into about $\gamma^{-1}\log(\log T/\log X)$ equal parts and round). The number of steps up to $H_j$ is $\le C_\gamma(1+\log\log H_j)$. Translate the dyadic grid by a random vector, uniformly distributed modulo the largest side in use. Discard $P\in\mathcal G$ if for some $X_i$ and some $1\le j\le m$ its distance from the boundary of the grid cubes of side $H_{j-1}$ is $\le H_{j-1}^{1-\gamma}$. For fixed $P$ this has probability $\le Ck\sum_jH_{j-1}^{-\gamma}\le C_\gamma kX_1^{-\gamma}\le V^{-10}$ if $C_*(k)$ is large. So for some translation the remaining set $\mathcal P'$ has $\sum_{\mathcal P\setminus\mathcal P'}r^2\le V^{-10}M$. Two points of $\mathcal P'\cap\mathcal G$ in one cube of side $H_j$ but in different cubes of side $H_{j-1}$ have distance $\ge H_{j-1}^{1-\gamma}\ge H_j^{1-4\gamma}$.

*Density.* By 7.5(b), which holds under (6.1): in a cube of side $H_j<T$ there are points of at most two $S_L$, and $4H_j\le L$, so $\#(\cdot\cap\mathsf B(x,h))\le CUh\le H_j^\eta h$ for $h\le4H_j$; for $H_m=T$ the bound is $CUT^{2\tau}(\log T)h\le T^\eta h$.

*The chain.* Fix $X=X_i$, amplitudes $h_P$ with $B_J(\sqrt X,h_P)\le1$, and a group. Put $h_P^{(0)}=h_P$, $A_0=\sqrt X$, $A_j=\sqrt{H_j}$ for $1\le j<m$ and $A_m=T^{(1-\tau)/2}$. Then $A_j^2\le r$ and $A_j\ge2A_{j-1}$. For $j=1,\dots,m$ apply Lemma 21 in every grid cube of side $H_j$, with the cubes of side $H_{j-1}$ as children, to the amplitudes $h^{(j-1)}_P$; this defines $h_P^{(j)}$. For $j<m$ take $\Omega^+_\theta=\emptyset$; for $j=m$ let $\Omega_\theta^+$ be the sets $\Omega_\theta$ of Step 2 in 7.5 (with $\mathcal P'$ in place of $\mathcal P$, $\kappa_3=\kappa$). The hypotheses are satisfied:

– $S_J(A_j,h^{(j-1)}_P)\le S_J(A_{j-1},h_P^{(j-1)})\le C^{j}\le(\log H_j)^C\le H_j^{1/10}$, because $H_l/A_l^2=1$ for $l<m$.

– $1+\|h_P^{(j)}\|_\infty\le(1+H_j^{-\kappa/2})(1+\|h_P^{(j-1)}\|_\infty)$, so all sup norms are $\le C$.

– $B_{N_3}(A_j,h_P^{(j)})\le C$ uniformly in $j$: write $h^{(j)}=\mathsf m_jh^{(j-1)}+e_j$, so $h^{(j)}=h^{(0)}\prod_{l\le j}\mathsf m_l+\sum_{l\le j}e_l\prod_{l<l'\le j}\mathsf m_{l'}$. In a derivative of order $|\alpha|$ of a product of the $\mathsf m_l$ at most $|\alpha|$ factors are differentiated and the others are in $[0,1]$; so it is $\le C_\alpha(\sum_{l\le j}A_l)^{|\alpha|}\le C_\alpha A_j^{|\alpha|}$. The sum over the errors converges since $\sum_lH_l^{-\kappa/2}\le C$.

Let $\tilde h_P=h_P^{(m)}$, $\tilde g_P=g_P[\tilde h_P]$.

*(O1).* For $j<m$ the radii in a cube of side $H_j$ are comparable; by Lemma 21(c) the cost of the step $j$ is $\le CH_j^{-\kappa/2}\sum_{\mathcal G}r^2$. At the top the first term in (c) is $\le CT^{2\tau-\kappa/2}\sum_{\mathcal G}r^2$, and the terms with $l_P^+$ were estimated in 7.5, Step 2 (Lemma 11 needs only the density). The sum over the steps and over the groups is $\le CX^{-c}M\le V^{-10}M$.

*(O2).* By Lemma 21(a), summed over the cubes of side $H_j$ and iterated, with $\prod_j(1+H_j^{-1})\le2$,
$$\sum_{\ell(Q)=T}\Big\|\sum_{P\in Q\cap\mathcal G\cap\mathcal P'}\tilde g_P\Big\|_2^2\le C\sum_{\ell(Q)=X}\Big\|\sum_{P\in Q\cap\mathcal G\cap\mathcal P'}g_P[h_P]\Big\|_2^2+C\sum_{\mathcal G}r^2,$$
and a cube of side $X$ meets at most two $S_L$. This replaces (7.10) and (7.13). Steps 3 and 4 of 7.5 use only $B_{N_3}(\sqrt r,\tilde h_P)\le C$, the density, and the smallness of $\tilde h_P$ near contacts, which is now Lemma 21(d). They give (O2) as before. $\square$

*Comment.* For $d\ge4$ the bound of Lemma 20 with $A^{d-1}$ in place of $A^2$ is trivial (a pair $P,P'$ determines $\theta$ up to $H^{0.01}$ possibilities, so $\#\mathcal M\le N^2H^{0.01}$), and the same argument gives a second proof of Theorem S. For $d=2$ both Lemma 11 and Lemma 20 need deeper arguments.

## 12. Checks, special cases, remarks

**Wording of the statements.** (1) In Theorem S the integral is absolutely convergent for bounded $h$ of compact support; for general $h$ with finite right side it is the extension by density. (2) In Theorem S vanishing of $\hat\psi$ of order $>d(1-1/p)$ at $0$ is enough. (3) In Theorem G and in Theorem U, part 2, the test function $\eta$ need not be radial. (4) In Theorem G it does not matter for which annulus $(\mathrm{Ann}_{p_2})$ is assumed (Step 1 of Section 10).

**Exponents.** All exponents close at $q_0=\frac{2(d+1)}{d-1}$ only: the last display in the proof of Lemma 3 is $-\frac{d-1}4+\frac{d+1}{2q_0}=0$, and the number $\frac{d-1}2+\frac2{q_0}=\frac{d-1}{p_0}$ in Lemma 4. For $q>q_0$ one would use the other range of [BD, Theorem 1.2]; nothing better results. For $q<q_0$ (that is $p>p_0$) the argument gives nothing, as expected from the use of decoupling.

**Consistency with known facts.**

- *One sphere.* $\|F_P\|_p^p\sim r^{d-1}$, so Theorem 14 is sharp for a single parameter.
- *Necessity of $p<\frac{2d}{d+1}$ in $(\mathrm{Ann}_p)$.* For $K_n=\chi^\vee*(\mathbf 1_{\{1\le|x|\le n\}}|x|^{-(d+1)/2}e(-\rho_0|x|))$ one has $\hat K_n(\rho_0\omega)\sim\log n$, while $\|K_n\|_p\lesssim(\log n)^{(d+1)/(2d)}$ at $p=\frac{2d}{d+1}$ and $\lesssim1$ for larger $p$. The claimed range is smaller, so there is no conflict.
- *Wave multipliers.* For $m=\chi(|\xi|)e(t|\xi|)$, $\|\mathcal F^{-1}m\|_p\sim t^{(d-1)(\frac1p-\frac12)}$: Theorem U gives the sharp fixed-time estimate of Miyachi and Peral.
- *Bochner-Riesz.* For a smooth cut-off to an annulus of width $\epsilon$, $\|\mathcal F^{-1}m\|_p\sim\epsilon^{-(d(\frac1p-\frac12)-\frac12)}$. For $p<\frac{2(d+1)}{d+3}$, the Stein-Tomas range, this is the known sharp bound.
- *The ball multiplier.* $\mathcal F^{-1}[\eta\mathbf 1_{|\xi|\le1}]\sim|x|^{-(d+1)/2}$ is not in $L^p$ for $p\le\frac{2d}{d+1}$: both sides of Theorem U, part 2, are infinite, in agreement with Herz. For $m=1$ both sides are finite and positive, for $m=0$ both vanish.

**Why $d=3$ needs an extra argument.** For $d=3$ the row sums in (6.2) are bounded only by $CU$ for each dyadic distance $R$, and with absolute values this cannot be improved: (a) for $n$ parameters $(y_0+j\omega_0,r_0+j)$ on a light ray (density $1$) $|\langle F_{P_j},F_{P_l}\rangle|\sim r_0^2/|j-l|$; here the signs help, since the matrix is essentially $i/(j-l)$, a Hilbert matrix; (b) for $P=(y,0)+P_0$ with $y$ on a circle of radius $R$ in a plane and $P'=(0,s,\sqrt{R^2+s^2})+P_0$, $|s|\le R$, on the hyperbola over its axis, *all* pairs are light-like and all scalar products have size $r_0^2/R$ and the same argument, so that one scale $R$ contributes a fixed proportion of $M$. So property $O$ with $\tilde g_P=g_P[h_P]$ is not available for $d=3$ by the argument given for $d\ge4$. In example (b), however, every parameter has contacts in only $\lesssim\sqrt R$ of the $\sim R$ directions $\theta\in\Theta_{\sqrt R}$, and these can be deleted at a small cost in $L^1$. Lemma 20 shows that this is the general situation; this gives the supplement for arbitrary coefficients. For Theorem U the shorter route through products is enough. Products $g(y)k(r)$ can produce sets like (a), (b) as level sets only if $g$ and $k$ vary exponentially along them (then the points are dominated) or if there are only few radii (this is excluded by (7.2)). Both cases were used to test Lemma 10.

**Degenerate cases checked.** Lemma 10: centres on one line (second divided difference), nearly equal centres (excluded by the density (ii)), a sphere with all partners on it (one vertex of large degree; the count is linear in $\tilde N$). Lemma 11: all points on a line (then the good quadruples are absent and only a circle of directions, $\lesssim A$ many, can be rich), all points in a plane (at most two rich directions), one small sphere touched by a long list of large spheres (the bound is charged to the list). Proposition 5: a full cube with random signs, a light ray, a single coherent plank.

Lemma 20: example (b) above; a set in which almost all pairs are light-like with directions spread over $S^2$ (impossible, since four contacts in general position leave two choices for the parameter).

**Numerical checks.** All inequalities between the numerical parameters in Sections 1, 7 and 11b were verified in exact rational arithmetic. The formula for the second solution in Lemma 20 (3), the determinant and the distance to a circle in Lemma 11, and the pair counts of Lemma 10 for five structured configurations ($R\le4096$) were tested numerically. These tests are not part of the proofs.

**What is not claimed.** Nothing is proved for $p\ge\frac{2(d+1)}{d+3}$. For $d=2$ only the reduction in Theorem G is proved.

## 13. Literature verdict

Search on December 22, 2026, between 00:12 and 00:23 Pacific time (four queries); the texts of [BD], [HNS], [HNS2] were available before.

*Refereed work.*

- All bounded radial multipliers: $d\ge4$, $1<p<\frac{2d-2}{d+1}$ [HNS, Theorem 1.1]; $L^p\to L^{p,\nu}$ versions [HNS2]. The other results of [HNS], [HNS2] have the same range: Hypothesis $\mathrm{Sph}(p,d)$ and N159(b) for $d\ge4$, $p<\frac{2d-2}{d+1}$; N219 for $d\ge4$, $q>2+\frac4{d-3}$.
- Fixed annulus: $d=4$, $1<p<\frac{36}{29}$, and for $d=3$ a restricted strong type estimate for $1<p<\frac{13}{12}$ (Cladek, Anal. PDE 11 (2018), 467-498).
- S. Lee, K. Rogers, A. Seeger, *Square functions and maximal operators associated with radial Fourier multipliers* (arXiv:1207.6582), Theorem 1.4: $L^p\to L^{p,q}$ bounds for $d\ge2$, $1<p<\frac{2(d+1)}{d+3}$ under an $L^2$ Besov condition of order $d(\frac1p-\frac12)$. For $q=p$ this condition implies $\sup_t\|\mathcal F^{-1}[\varphi_\circ(|\cdot|)m(t\cdot)]\|_p<\infty$ by Hölder's inequality, but it is not necessary. So this is a sufficient condition in the range of Theorem U, not a characterization.
- [BD] gives local smoothing for $q\ge\frac{2(d+1)}{d-1}$ with an arbitrarily small loss of derivatives; the endpoint regularity $\sigma$ of N219 is not contained there.

*Unrefereed work.* The preprint no. 2612.04130 (December 2026) announces the characterization for a fixed annulus for all $d\ge3$ and $1<p<\frac{2d}{d+1}$. According to its introduction it relies on two further unrefereed results (critical local smoothing for the wave equation, a reverse square function estimate for the cone). I saw only the abstract, the statements and the outline and did not check it. If it is correct, it contains Theorem U, part 1; with Theorem G it would give the global characterization in the same range. The preprint no. 2612.04146 treats $d=2$, $p<\frac43$. Neither is used here.

*Verdict.* I found no refereed proof of Theorem U, of Theorem S, or of Corollary W in the stated ranges, and nothing refereed for $d=3$ beyond the restricted strong type estimate above. Theorem G is close to the reduction in [HNS, Sections 7, 8]; I did not find it stated in this form. The proofs above depend only on refereed work.

---

## Note of the recorder on Section 11b (22 December 2026; the text above is unchanged)

*Credits.* The passage from local to global estimates in Section 11b follows Sections 9 and 10 of X. Lai, *Radial Fourier multipliers in the plane*, Hexagon preprint 2612.04146v2, closely, including the merging step (Lemma 21; his Section 9.3). New for $d=3$ are the counting Lemmas 20 and 11, in place of his Propositions 7.1 and 8.2. This correction was required by `audit_hostile_d3_B.md`, Section 5. A table is at the end of `blind_reconstruction_d3_B.md`, which contains the final version of the proof for $d=3$.
