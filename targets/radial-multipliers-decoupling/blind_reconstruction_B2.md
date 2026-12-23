Curated by Paata Ivanisvili

# Blind reconstruction B2 (level 1): Theorems 3 and 1 of `blind_statements_B.md` in the full range $p<p_c=\frac{2d}{d+1}$

22 December 2026, Pacific time. Start 15:38; route complete, first version saved 15:47; complete text 15:54; final version 15:59.
Statements: `blind_statements_B.md`, md5 e87fd72cb632e810904c5dc721e0f3a7, lines 1–35 (level 1). Basis allowed by the task: `blind_reconstruction_A.md`, md5 0ebad9474113d046cc19df711ddc1a21 (called [A] below).

## 0. Verdicts, route, disclosure

| Claim (version $p_\sharp=p_c$, under the hypotheses (LS)$_d$ and (RS)$_d$) | Verdict | Where |
|---|---|---|
| **Theorem 3**: $\mathrm{Sph}(p,d)$ for $d\ge4$, $1\le p<p_c$ | **PROVED at level 1** (VALID) | Sections 1–8 |
| **Theorem 1**, $d\ge4$, $1<p<p_c$ | **PROVED at level 1** (VALID) | Section 9 |
| **Theorem 1**, $d=3$, $1<p<\frac32$ | **PROVED at level 1** (VALID) | Sections 9, 10 |

There is no unproved step. (LS)$_d$ and (RS)$_d$ are used as printed, only at $q=q_c$, as black boxes; otherwise only textbook facts are used (stationary phase, Khinchin, Vitali, sampling of band-limited functions). The statements need no correction. In $\mathrm{Sph}(p,d)$ the integral converges absolutely for bounded $h$ with compact support; for general $h$ it is the extension by density.

**What has to change in [A].** Decoupling enters [A] only through its Lemmas 2, 3, 4 at $q_0=\frac{2(d+1)}{d-1}$. I keep the numbers of the statements of [A], so that the texts can be compared.

| [A], exponent $q_0$ | here, exponent $q_c$ |
|---|---|
| Lemma 3, no mask: decoupling into caps of radius $Z^{-1/2}$ and one estimate for each cap | **Lemma 2**: (LS)$_d$, applied to a wave that looks like the given superposition of plane waves on a cube of side $Z$ at the distance $R=(10Z)^{2d+4}$ |
| Lemma 3, masks: successive decoupling | **Lemma 3**: successive use of (RS)$_d$ with values in $\ell^2$; the masks are bounded by $1$ and disappear inside the square function; then Khinchin's inequality leads back to Lemma 2 |
| Lemma 4: decoupling | **Lemma 4**: (LS)$_d$, duality and sampling |
| recursion $\nu_i=(\nu_{i-1}^2/E)^{1/q_0}$ | the same with $q_c$; it needs only $q>2$ |
| Sections 4–9 | the exponent enters only through $p_*=q'$, $1<p_*<2$, and through Lemmas 3, 4; the orthogonality arguments contain no exponent |

New here are Lemmas 2–4 and the passage to $q_c$. Sections 3–8 and 10 follow [A] closely (its Propositions 5, 6, 8, 9, 13 and Lemmas 7, 10–12, 15). All proofs are written out, so that this file can be read alone, and I checked every step again.

**Route.** (1) By a density decomposition (Vitali) one needs only $|\{|G|>\lambda\}|\lesssim_\delta V^\delta M\lambda^{-p_c}$ for sums $G=\sum a_PF_P$ with $|a_P|\le1$, where $V\sim\max(\text{density},\lambda)$: powers $V^\delta$ are harmless because $p<p_c$. (2) On cubes of the parameter space whose side is a fixed power of $V$ the $\varepsilon$-losses of (LS)$_d$, (RS)$_d$ are harmless. An iterated density decomposition in light-ray coordinates splits each $F_P$ by angular masks into a part with small $L^1$ norm and parts with controlled local $L^2$ norms. (3) For $d\ge4$ different cubes are almost orthogonal, without any loss in the radii. (4) For $d=3$ and coefficients $f(y)k(r)$ this is replaced by the count of light-like pairs and the deletion of contacts of [A, Section 7].

**Disclosure.** (1) At 15:38, in the same step in which I opened the rules, I listed the target folder (names, sizes, dates) and searched the statements file for its headings. The search printed the first 160 characters of two lines of the second half (level 2): line 38, notation ("separated = mutual distances $\ge1$; $\pi_\omega(P)=r+\langle y,\omega\rangle$"), and line 48, "S4 (level sets). Let $q$ satisfy S1 and the corresponding estimate for one dyadic shell of radii, $p_\sharp=q'$. Let $\mathcal P$ be a finite separated s". Both notions are in [A] (notation, Lemma 4, Proposition 6), which I was allowed to use. I read nothing else of the second half. (2) [A] is itself a reconstruction of level 2 of the case $p<p_1$. Its last sections mention that an unrefereed preprint announces Theorem 1 in the full range from local smoothing and a reverse square function estimate, without details. (3) No other file of the target folder was opened, no literature search was made, and there was no contact with the second reader.

---

## 1. Notation and waves

$e(t)=e^{2\pi it}$; $d\ge3$ unless said otherwise. Throughout
$$q=q_c=\tfrac{2d}{d-1},\quad p_c=q'=\tfrac{2d}{d+1},\qquad \tfrac dq=\tfrac{d-1}2,\quad \tfrac{d-1}2+\tfrac1q=\tfrac{d-1}{p_c},\quad \tfrac1{q-2}=\tfrac{p_c-1}{2-p_c}=\tfrac{d-1}2,\quad p_c-1=\tfrac{d-1}{d+1}<1,\quad \tfrac2q=\tfrac{d-1}d<1. \tag{1.1}$$

*Parameters* are points $P=(y,r)\in\mathbb R^d\times\mathbb R$; $\pi_\omega P=r+\langle y,\omega\rangle$ for $\omega\in S^{d-1}$. A set is 1-separated if distinct points have distance $\ge1$. $\ell(Q)$ is the side of a cube; dyadic cubes are the standard half open ones. $L,X,Z,V,T,U$ are powers of two. $C,c$ are positive constants that depend only on $d$, $p$, fixed cut-offs and parameters named in the context.

*Polar coordinates.* For $g\in L^2(d\rho\,d\omega)$ on $(0,\infty)\times S^{d-1}$ let $\widehat{\mathcal Rg}(\rho\omega)=\rho^{-(d-1)/2}g(\rho,\omega)$; $\mathcal R$ is an isometry onto $L^2(\mathbb R^d)$. Let $I\subset(0,\infty)$ be a fixed compact interval. For $r\ge1$ and a smooth amplitude $h(\rho,\omega)$ supported in $I\times S^{d-1}$ let
$$g_P[h](\rho,\omega)=r^{\frac{d-1}2}e(-\rho\,\pi_\omega P)\,h(\rho,\omega),\qquad F_P[h]=\mathcal Rg_P[h]. \tag{1.2}$$
For $\chi\in C_c^\infty(I)$ let $F_P=F_P[\chi]$, so $\hat F_P(\xi)=(r/|\xi|)^{\frac{d-1}2}\chi(|\xi|)e(-\langle y,\xi\rangle-r|\xi|)$. With derivatives $\partial_\omega^\alpha$ formed by rotation fields let
$$B_N(A,h)=\max_{j+|\alpha|\le N}A^{-|\alpha|}\|\partial_\rho^j\partial_\omega^\alpha h\|_\infty\quad(A\ge1),\ \text{ nonincreasing in }A .$$

*Stationary phase.* For $a\in C^\infty(S^{d-1}\times I)$, $s\ge1$, $\rho\in I$, $\nu\in S^{d-1}$
$$\int_{S^{d-1}}a(\omega,\rho)e(s\rho\langle\nu,\omega\rangle)d\omega=(s\rho)^{-\frac{d-1}2}\sum_\pm e(\pm s\rho)\big(c_\pm a(\pm\nu,\rho)+E_\pm(s,\rho,\nu)\big),\quad|c_\pm|=1,\ |\partial_\rho^jE_\pm|\le\tfrac{C_j}s\max_{i\le j}\|\partial^i_\rho a\|_{C^{n(j)}}. \tag{1.3}$$

**Lemma 1.** Let $P=(y,r)$, $r\ge1$, and let $N_1=N_1(d)$ be large.

(a) $|F_P(x)|\le C_N(1+||x-y|-r|)^{-N}$ for every $N$.

(b) Let $r\in[L,2L)$, $|y-y_0|\le Z$, $1\le Z\le L/10$, $b\in C^\infty(S^{d-1})$ with $\|\partial^\alpha b\|_\infty\le C_\alpha D^{|\alpha|}$, $D\ge1$, and $\phi=\mathcal F_{\mathbb R}^{-1}\chi$. For $x=y_0+s\nu$ and $L/2\le s\le4L$
$$\Big|F_P[\chi b](x)-c_+\big(\tfrac rs\big)^{\frac{d-1}2}b(\nu)\,\phi\big(s+\langle y_0,\nu\rangle-\pi_\nu P\big)\Big|\le CL^{-1}(D+Z)^{N_1}(1+|s-r|)^{-2d},$$
and $|F_P[\chi b](x)|\le C(D+Z)^{N_1}(1+L+s)^{-2d}$ for all other $s$.

*Proof.* (b) $F_P[\chi b](x)=r^{\frac{d-1}2}\int\chi(\rho)\rho^{\frac{d-1}2}e(-\rho r)\int_{S^{d-1}}b(\omega)e(-\rho\langle y-y_0,\omega\rangle)\,e(\rho s\langle\nu,\omega\rangle)\,d\omega\,d\rho$. Apply (1.3) to the amplitude $a(\omega,\rho)=b(\omega)e(-\rho\langle y-y_0,\omega\rangle)$, whose derivatives of order $N$ are $\le C(D+Z)^N$. The term with $c_+$ is $c_+(r/s)^{\frac{d-1}2}b(\nu)\int\chi(\rho)e(\rho(s-r-\langle y-y_0,\nu\rangle))d\rho$, which is the main term. The terms with $E_\pm$ have the factor $s^{-1}$, and integration by parts in $\rho$ gives the decay in $|s\mp r|$; the term with $c_-$ has the phase $-\rho(s+r-\langle y-y_0,\nu\rangle)$, of frequency $\ge L$ in $\rho$, and is $O(L^{-4d}(D+Z)^{N_1})$. If $s\notin[L/2,4L]$, then the $\xi$-gradient of $\langle x-y,\xi\rangle-r|\xi|$ has a length $\ge||x-y|-r|\ge c(L+s)$, because $|x-y|\in[s-Z,s+Z]$; integrate by parts in $\xi$. (a) is the same with $b=1$, $y_0=y$: use (1.3) if $|x-y|\ge r/2$ (bounded $|x-y|$, $r$ are trivial), and integrate by parts in $\rho$ if $|x-y|<r/2$. $\square$

## 2. The two hypotheses in the form in which they are used

Let $\phi\in\mathcal S(\mathbb R)$ with $\hat\phi\in C_c^\infty(\mathbb R\setminus\{0\})$. For $g\in C_c^\infty(S^{d-1}\times\mathbb R)$ let
$$\mathcal E_\phi g(P)=\int_{S^{d-1}}\int_{\mathbb R}\phi(\pi_\omega P-t)\,g(\omega,t)\,dt\,d\omega ,\qquad P\in\mathbb R^{d+1}.$$

### 2.1 Plane waves

**Lemma 2** (uses (LS)$_d$). For every ball $\mathsf B\subset\mathbb R^{d+1}$ of radius $Z\ge1$ and every $\varepsilon>0$
$$\|\mathcal E_\phi g\|_{L^q(\mathsf B)}\le C_\varepsilon Z^\varepsilon\|g\|_{L^q(S^{d-1}\times\mathbb R)},\qquad C_\varepsilon=C(d,\phi,\varepsilon). \tag{2.1}$$
Consequently $\|w_Z\,\mathcal E_\phi g\|_{L^q(\mathbb R^{d+1})}\le C_{\varepsilon,w}Z^\varepsilon\|g\|_q$ for $w\in\mathcal S(\mathbb R^{d+1})$ and $w_Z(P)=w((P-P_0)/Z)$.

*Proof.* Split $\hat\phi$ smoothly into the parts on $(0,\infty)$ and on $(-\infty,0)$. Since $\overline{\mathcal E_\phi g}=\mathcal E_{\bar\phi}\bar g$, we may assume $\operatorname{supp}\hat\phi\subset(0,\infty)$. Since $\mathcal E_\phi g(P_0+P)=\mathcal E_\phi[g(\omega,t+\pi_\omega P_0)](P)$, we may assume that $\mathsf B$ has the centre $0$. Let $R=(10Z)^{2d+4}$, $g_1=g\mathbf 1_{\{|t|\le4Z\}}$, $g_2=g-g_1$. For $P\in\mathsf B$ we have $|\pi_\omega P|\le2Z$, so $|\mathcal E_\phi g_2(P)|\le CZ^{-2d}\|g\|_q$ by the decay of $\phi$ and Hölder's inequality; this part is harmless.

Let $f((R+s)\omega)=g_1(\omega,s)$ for $|s|\le4Z$, $\omega\in S^{d-1}$, and $f=0$ elsewhere; then $\|f\|_{L^q(\mathbb R^d)}\le CR^{\frac{d-1}q}\|g\|_q$. Let $\chi_0(\xi)=|\xi|^{-\frac{d-1}2}\hat\phi(|\xi|)$, a function in $C_c^\infty(\mathbb R^d\setminus\{0\})$, and $u(y,t)=e^{2\pi it|D|}\chi_0(D)f(y)=\int f(x)K_t(y-x)dx$,
$$K_t(x)=\int_0^\infty\hat\phi(\rho)\rho^{\frac{d-1}2}e(t\rho)\int_{S^{d-1}}e(\rho\langle x,\omega\rangle)\,d\omega\,d\rho=c_-|x|^{-\frac{d-1}2}\phi(t-|x|)+O\big(R^{-\frac{d+1}2}\big)\qquad(|x|\ge\tfrac R2,\ \tfrac R2\le t\le2R)$$
by (1.3): the term with $e(+|x|\rho)$ has the phase $\rho(t+|x|)$ and is $O(R^{-N})$. For $P=(y,r)\in\mathsf B$ and $x=(R+s)\omega$, $|s|\le4Z$, we have $|y-x|=R+s-\langle y,\omega\rangle+O(Z^2/R)$, hence $(R+r)-|y-x|=\pi_\omega P-s+O(Z^2/R)$, and $|y-x|^{-\frac{d-1}2}(R+s)^{d-1}=R^{\frac{d-1}2}(1+O(Z/R))$. As $\phi,\phi'$ are bounded and $\|g_1\|_1\le CZ\|g\|_q$,
$$u(y,R+r)=c_-R^{\frac{d-1}2}\Big(\mathcal E_\phi g_1(P)+O\big(Z^3R^{-1}\|g\|_q\big)\Big)\qquad(P\in\mathsf B).$$
Now (LS)$_d$ on the time intervals $[\frac R2,R]$ and $[R,2R]$ gives
$$\|\mathcal E_\phi g_1\|_{L^q(\mathsf B)}\le CR^{-\frac{d-1}2}\|u\|_{L^q(\mathbb R^d\times[R/2,2R])}+CZ^{3}R^{-1}|\mathsf B|^{1/q}\|g\|_q\le C_{\varepsilon'}R^{-\frac{d-1}2+\frac1q+\varepsilon'+\frac{d-1}q}\|g\|_q+C\|g\|_q .$$
By (1.1) the exponent of $R$ is $\varepsilon'$. Take $\varepsilon'=\varepsilon/(2d+4)$. The last assertion follows by covering $\mathbb R^{d+1}$ with the balls of radius $C_dZ$ about $P_0+Zn$, $n\in\mathbb Z^{d+1}$, since $\sup|w_Z|$ on them is $O((1+|n|)^{-N})$. $\square$

### 2.2 Masks

For $D\ge10$ let $\Theta_D$ be a maximal $D^{-1}$-separated subset of $S^{d-1}$ and $\{\lambda_{D,\theta}\}_{\theta\in\Theta_D}$ a smooth partition of unity on $S^{d-1}$, $0\le\lambda_{D,\theta}\le1$, supported in $|\omega-\theta|\le2/D$, with derivatives of order $j$ bounded by $C_jD^j$. For $\theta\in S^{d-1}$ write $y=\langle y,\theta\rangle\theta+y^\theta$, $y^\theta\in\theta^\perp\cong\mathbb R^{d-1}$, and
$$\mathcal L_{D,\theta}P=\big(\pi_\theta P,\ D^{-1}y^\theta,\ D^{-2}\langle y,\theta\rangle\big)\in\mathbb R\times\mathbb R^{d-1}\times\mathbb R .$$
For $v\in\theta^\perp$, $|v|\le3$, let $\omega_\theta(v)=\sqrt{1-|v|^2/D^2}\,\theta+v/D$. If $\mathcal L_{D,\theta}P=(\mathsf r,\mathsf z,\mathsf a)$, then
$$\pi_{\omega_\theta(v)}P=\mathsf r+\langle\mathsf z,v\rangle-\mathsf a\,\kappa_D(v),\qquad\kappa_D(v)=\frac{|v|^2}{1+\sqrt{1-|v|^2/D^2}} . \tag{2.2}$$
A **mask of order $k\ge0$** with scales $10\le D_1\le\dots\le D_k$ and constant $c_0$ is a function
$$b(P,\omega)=\prod_{i=1}^km_i(P,\omega),\qquad m_i(P,\omega)=\sum_{\theta\in\Theta_{D_i}}\lambda_{D_i,\theta}(\omega)\,b_{i,\theta}(\mathcal L_{D_i,\theta}P), \tag{2.3}$$
where $|b_{i,\theta}|\le1$ on $\mathbb R^{d+1}$ and the Fourier transform of $b_{i,\theta}$ is supported in $B(0,c_0)$. (Order $0$: $b=1$.) Note $|\partial_\omega^\alpha b|\le C_{\alpha,k}D_k^{|\alpha|}$. For a finite set $\mathcal P$ of parameters, coefficients $a_P$ and a cube $Q\subset\mathbb R^{d+1}$ let
$$\mathcal H_Q(\phi,b)(\omega,t)=\sum_{P\in\mathcal P\cap Q}a_P\,b(P,\omega)\,\phi(t-\pi_\omega P),\qquad(\omega,t)\in S^{d-1}\times\mathbb R,\ \text{ measure }d\omega\,dt .$$

### 2.3 The local estimate with masks

**Lemma 3** (uses (LS)$_d$ and (RS)$_d$). Let $k\ge0$, and let $\mathsf J\subset\mathbb R\setminus\{0\}$ be compact. There is $c_0=c_0(d,k,\mathsf J)>0$ such that for every $\phi$ as above with $\operatorname{supp}\hat\phi\subset\mathsf J$, every mask $b$ of order $k$ with constant $c_0$, every cube $Q$ with $\ell(Q)=Z\ge\max(2,D_k^2)$, every finite 1-separated $\mathcal P$ and all $a_P$
$$\|\mathcal H_Q(\phi,b)\|_{p_c}\le C_\varepsilon Z^\varepsilon\Big(\sum_{P\in\mathcal P\cap Q}|a_P|^{p_c}\Big)^{1/p_c};$$
$C_\varepsilon=C(d,k,\mathsf J,\phi,\varepsilon)$ does not depend on the scales $D_i$ and on the functions $b_{i,\theta}$.

*Proof.* As in Lemma 2 (complex conjugation maps masks to masks) we may assume $\operatorname{supp}\hat\phi\subset(0,\infty)$. Let $\phi^*(t)=\overline{\phi(-t)}$; its Fourier transform is the conjugate of $\hat\phi$.

*Step 1: duality and sampling.* For $g\in C_c^\infty(S^{d-1}\times\mathbb R)$ we have $\iint\mathcal H_Q(\phi,b)\bar g=\sum_Pa_P\overline{V(P)}$ with
$$V(P)=\int_{S^{d-1}}\overline{b(P,\omega)}\int_{\mathbb R}\phi^*(\pi_\omega P-t)g(\omega,t)\,dt\,d\omega .$$
So we have to show $\big(\sum_{P\in\mathcal P\cap Q}|V(P)|^q\big)^{1/q}\le C_\varepsilon Z^\varepsilon\|g\|_q$. Let $w\in\mathcal S(\mathbb R^{d+1})$ with $\operatorname{supp}\hat w\subset B(0,c_0)$, $|w|\ge1$ on $[-1,1]^{d+1}$, and $w_Z(P)=w((P-P_Q)/Z)$, $P_Q$ the centre of $Q$. The function $w_ZV$ is a Schwartz function with Fourier support in a fixed ball (Step 2). As $\mathcal P$ is 1-separated, $\sum_{P\in\mathcal P\cap Q}|V(P)|^q\le\sum_{P\in\mathcal P}|w_ZV(P)|^q\le C\|w_ZV\|_{L^q(\mathbb R^{d+1})}^q$. It remains to prove
$$\|w_ZV\|_{L^q(\mathbb R^{d+1})}\le C_\varepsilon Z^\varepsilon\|g\|_q . \tag{2.4}$$

*Step 2: expansion and Fourier supports.* For $\boldsymbol\theta=(\theta_1,\dots,\theta_k)$, $\theta_i\in\Theta_{D_i}$, let $\lambda_{\boldsymbol\theta}=\prod_i\lambda_{D_i,\theta_i}$. For $0\le i\le k$ and given $\theta_1,\dots,\theta_i$ let
$$\Phi_{\theta_1\dots\theta_i}=w_Z\sum_{\theta_{i+1},\dots,\theta_k}\ \prod_{l=i+1}^k\overline{b_{l,\theta_l}(\mathcal L_{D_l,\theta_l}P)}\ \mathcal E_{\phi^*}(\lambda_{\boldsymbol\theta}g).$$
So $\Phi_\emptyset=w_ZV$, $\Phi_{\theta_1\dots\theta_k}=w_Z\mathcal E_{\phi^*}(\lambda_{\boldsymbol\theta}g)$, and, writing $\mathsf b_{i,\theta}(P)=\overline{b_{i,\theta}(\mathcal L_{D_i,\theta}P)}$,
$$\Phi_{\theta_1\dots\theta_{i-1}}=\sum_{\theta_i\in\Theta_{D_i}}\mathsf b_{i,\theta_i}\Phi_{\theta_1\dots\theta_i}\qquad(1\le i\le k). \tag{2.5}$$
*Claim:* the Fourier transform of $\mathsf b_{i,\theta_i}\Phi_{\theta_1\dots\theta_i}$ is supported in
$$\Sigma_{\theta_i}(D_i)=\big\{(\xi,\tau):C_0^{-1}\le|\xi|\le C_0,\ \big|\tfrac\xi{|\xi|}-\theta_i\big|\le\tfrac{C_0}{D_i},\ |\tau-|\xi||\le\tfrac{C_0}{D_i^2}\big\},\qquad C_0=C_0(d,k,\mathsf J).$$
Indeed $\mathcal E_{\phi^*}(\lambda_{\boldsymbol\theta}g)$ has the frequencies $\rho(\omega,1)$ with $\rho\in\operatorname{supp}\hat\phi$, $\omega\in\operatorname{supp}\lambda_{\boldsymbol\theta}$. The factor with the index $l\ge i$ adds a frequency $\big(s_l\theta_l+D_l^{-1}\zeta_l+D_l^{-2}a_l\theta_l,\ s_l\big)$ with $\zeta_l\in\theta_l^\perp$, $|s_l|,|\zeta_l|,|a_l|\le c_0$, and $w_Z$ adds a vector of length $\le c_0/Z\le c_0D_i^{-2}$. We have $D_l\ge D_i$, $|\omega-\theta_i|\le2/D_i$ and $|\theta_l-\theta_i|\le4/D_i$. Let $(\xi,\tau)$ be the total frequency. The component of $\xi$ orthogonal to $\theta_i$ is $O(D_i^{-1})$. The number $\langle\xi,\theta_i\rangle-\tau$ is the sum of $\rho(\langle\omega,\theta_i\rangle-1)$, of $s_l(\langle\theta_l,\theta_i\rangle-1)$, of $D_l^{-1}\langle\zeta_l,\theta_i-\theta_l\rangle$, and of terms $O(D_i^{-2})$; so it is $O(D_i^{-2})$. If $c_0$ is small, $\tau=\rho+\sum s_l+O(c_0)$ and $\langle\xi,\theta_i\rangle$ stay in a fixed compact subset of $(0,\infty)$ (recall $D_i\ge10$). Hence $|\xi|=\langle\xi,\theta_i\rangle+O(D_i^{-2})=\tau+O(D_i^{-2})$. This proves the claim. Only factors with $l\ge i$ occur: the masks have to be removed from the coarse to the fine scales.

*Step 3: removing one mask.* Let $\mathcal S_i=\big\|\big(\sum_{\theta_1,\dots,\theta_i}|\Phi_{\theta_1\dots\theta_i}|^2\big)^{1/2}\big\|_{L^q(\mathbb R^{d+1})}$, $\mathcal S_0=\|w_ZV\|_q$. We claim
$$\mathcal S_{i-1}\le C_{\varepsilon'}D_i^{\varepsilon'}\,\mathcal S_i\qquad(1\le i\le k). \tag{2.6}$$
Write $\alpha=(\theta_1,\dots,\theta_{i-1})$ and let $\epsilon_\alpha=\pm1$ be independent random signs. By Khinchin's inequality and (2.5)
$$\mathcal S_{i-1}^q\le C\,\mathbb E\Big\|\sum_\alpha\epsilon_\alpha\sum_{\theta}\mathsf b_{i,\theta}\Phi_{\alpha\theta}\Big\|_q^q=C\,\mathbb E\Big\|\sum_{\theta\in\Theta_{D_i}}f_\theta^\epsilon\Big\|_q^q,\qquad f_\theta^\epsilon=\mathsf b_{i,\theta}\sum_\alpha\epsilon_\alpha\Phi_{\alpha\theta}.$$
The $f_\theta^\epsilon$ are Schwartz functions with $\operatorname{supp}\widehat{f_\theta^\epsilon}\subset\Sigma_\theta(D_i)$. By (RS)$_d$ and $|\mathsf b_{i,\theta}|\le1$
$$\mathcal S_{i-1}^q\le C_{\varepsilon'}D_i^{q\varepsilon'}\,\mathbb E\Big\|\Big(\sum_\theta|f^\epsilon_\theta|^2\Big)^{\frac12}\Big\|_q^q\le C_{\varepsilon'}D_i^{q\varepsilon'}\int\mathbb E\Big(\sum_\theta\Big|\sum_\alpha\epsilon_\alpha\Phi_{\alpha\theta}\Big|^2\Big)^{\frac q2}dP .$$
Since $q\ge2$, Minkowski's inequality in $L^{q/2}$ of the probability space and Khinchin's inequality show that the expectation is at most $\big(\sum_\theta(\mathbb E|\sum_\alpha\epsilon_\alpha\Phi_{\alpha\theta}|^q)^{2/q}\big)^{q/2}\le C\big(\sum_{\theta,\alpha}|\Phi_{\alpha\theta}|^2\big)^{q/2}$. This is (2.6). The masks have disappeared.

*Step 4: end.* By (2.6), $D_i\le Z$ and Khinchin's inequality with independent signs $\epsilon_{\boldsymbol\theta}$,
$$\|w_ZV\|_q^q\le C_{\varepsilon'}Z^{kq\varepsilon'}\Big\|\Big(\sum_{\boldsymbol\theta}|w_Z\mathcal E_{\phi^*}(\lambda_{\boldsymbol\theta}g)|^2\Big)^{\frac12}\Big\|_q^q\le C_{\varepsilon'}Z^{kq\varepsilon'}\,\mathbb E\Big\|w_Z\,\mathcal E_{\phi^*}\Big(g\sum_{\boldsymbol\theta}\epsilon_{\boldsymbol\theta}\lambda_{\boldsymbol\theta}\Big)\Big\|_q^q .$$
Since $\big|\sum_{\boldsymbol\theta}\epsilon_{\boldsymbol\theta}\lambda_{\boldsymbol\theta}(\omega)\big|\le\prod_i\sum_{\theta_i}\lambda_{D_i,\theta_i}(\omega)=1$, Lemma 2 bounds the last norm by $C_{\varepsilon'}Z^{\varepsilon'}\|g\|_q$. This proves (2.4). (For $k=0$ (2.4) is Lemma 2.) $\square$

### 2.4 One dyadic shell of radii

**Lemma 4** (uses (LS)$_d$). Let $\mathcal P\subset\mathbb R^d\times[L,2L)$ be finite and 1-separated, $L\ge1$. Then
$$\Big\|\sum_Pa_PF_P\Big\|_{p_c}\le C_\varepsilon L^{\frac{d-1}{p_c}+\varepsilon}\Big(\sum_P|a_P|^{p_c}\Big)^{1/p_c}.$$

*Proof.* For $g\in\mathcal S(\mathbb R^d)$ Plancherel gives $\langle g,F_P\rangle=r^{\frac{d-1}2}u(P)$ with $u(\cdot,r)=e^{2\pi ir|D|}\chi_1(D)g$, $\chi_1(\xi)=|\xi|^{-\frac{d-1}2}\overline{\chi(|\xi|)}$. By duality and (1.1) it suffices to show $\sum_P|u(P)|^q\le C_\varepsilon L^{1+q\varepsilon}\|g\|_q^q$. The bounded function $u$ on $\mathbb R^{d+1}$ has its Fourier support in a fixed ball, so $u=u*\Phi$ with a Schwartz function $\Phi$ and $|u(P)|^q\le C\int|u(P')|^q(1+|P-P'|)^{-4d}dP'$. As $\mathcal P$ is 1-separated,
$$\sum_P|u(P)|^q\le C\int_{\mathbb R}\|u(\cdot,r)\|_q^q\,\big(1+\operatorname{dist}(r,[L,2L])\big)^{-2d}dr .$$
On $[\frac L2,4L]$ use (LS)$_d$ for three dyadic intervals (for $r\le1$ the trivial bound below). For the other $r$ the weight is $\le C(L+|r|)^{-2d}$, and the kernel of $e^{2\pi ir|D|}\chi_1(D)$ has $L^1$ norm $\le C(1+|r|)^{\frac{d-1}2}$, so $\|u(\cdot,r)\|_q^q\le C(1+|r|)^{\frac{q(d-1)}2}\|g\|_q^q=C(1+|r|)^d\|g\|_q^q$; these $r$ contribute at most $C\|g\|_q^q$. $\square$

**From now on (LS)$_d$ and (RS)$_d$ are used only through Lemmas 3 and 4.**

## 3. Iterated density decomposition

Let $V\ge2$ be a power of two, $1\le\lambda\le V$, $E=\lambda^{2-p_c}$, $k\ge1$, $B\ge10$ an integer, and
$$Z_0=1,\qquad D_i=(VZ_{i-1})^B,\quad X_i=D_i^2,\quad Z_i=V^2D_i^2\quad(1\le i\le k);\qquad\nu_0=1,\quad\nu_i=(\nu_{i-1}^2/E)^{1/q}. \tag{3.1}$$
With $\nu_\infty=E^{-1/(q-2)}=\lambda^{1-p_c}$ (by (1.1)) we have $\nu_i=\nu_\infty^{1-(2/q)^i}$. Since $\frac2q<1$ and $0<p_c-1<1$,
$$V^{-1}\le\lambda^{1-p_c}\le\nu_i\le1,\qquad\nu_k\le V^{(2/q)^k}\lambda^{1-p_c}. \tag{3.2}$$

**Proposition 5.** Let $\hat\phi\in C_c^\infty(\mathbb R\setminus\{0\})$, let $\mathcal P\subset\mathbb R^{d+1}$ be 1-separated with $N<\infty$ elements, $|a_P|\le1$, $0<\varepsilon<1$. There are masks as in (2.3) with the scales $D_1,\dots,D_k$ and $0\le b_{i,\theta}\le1$ such that for $b_0=1$, $b_i=m_1\cdots m_i$
$$\sum_{\ell(Q)=Z_k}\|\mathcal H_Q(\phi,b_k)\|_1\le CV^\varepsilon\nu_kN, \tag{3.3}$$
$$\sum_{\ell(Q)=X_i}\|\mathcal H_Q(\phi,b_{i-1}-b_i)\|_2^2\le CV^\varepsilon EN\qquad(1\le i\le k) \tag{3.4}$$
(sums over dyadic cubes), $C=C(d,\varepsilon,k,B,\phi)$. Moreover $|\partial_\omega^\alpha b_i|\le C_{\alpha,k}D_i^{|\alpha|}$.

*Proof.* Fix a compact $\mathsf J\subset\mathbb R\setminus\{0\}$ whose interior contains $\operatorname{supp}\hat\phi$, and $c_0$ so small that Lemma 3 holds for $\mathsf J$ and all orders $\le k$ and that the $3kc_0$-neighbourhood of $\operatorname{supp}\hat\phi$ lies in $\mathsf J$. Let $\varepsilon_1=\varepsilon/4$, $\phi_k=\phi$, and choose $\phi_{k-1},\dots,\phi_0$ such that $\hat\phi_{i-1}\in C_c^\infty$ is $1$ on the $2c_0$-neighbourhood and $0$ outside the $3c_0$-neighbourhood of $\operatorname{supp}\hat\phi_i$ $(\supset\operatorname{supp}\hat\phi)$; so $\operatorname{supp}\hat\phi_i\subset\mathsf J$ for all $i$. All $Z_i$ are fixed powers of $V$, so Lemma 3 with a small exponent gives, whatever the masks will be,
$$\sum_{\ell(Q)=Z_i}\|\mathcal H_Q(\phi_i,b_i)\|_{p_c}^{p_c}\le CV^{\varepsilon_1}N . \tag{3.5}$$
We construct the masks and prove by induction
$$\sum_{\ell(Q)=Z_i}\|\mathcal H_Q(\phi_i,b_i)\|_1\le CV^{\varepsilon_1}\nu_iN\qquad(0\le i\le k). \tag{3.6}$$
For $i=0$ this is the triangle inequality, and $i=k$ is (3.3). *Step $i-1\to i$.* Write $Z=Z_{i-1}$, $D=D_i$, $X=D^2$, $\nu=\nu_{i-1}$,
$$A=E/\nu\ (\ge1),\qquad W=100d\,V^{\varepsilon_1},\qquad\text{and note }Z/D\le V^{-1}\le\nu .$$

*(i) A measure for each direction.* For each nonempty dyadic cube $\mathsf C$ of side $Z$ choose $P_{\mathsf C}\in\mathcal P\cap\mathsf C$. Fix $\theta\in\Theta_D$ and write $\mathcal L=\mathcal L_{D,\theta}$, $\omega=\omega_\theta(v)$,
$$w_P(v)=\pi_\omega(P-P_{\mathsf C}),\qquad h_{\mathsf C}(v,x)=\sum_{P\in\mathsf C}a_Pb_{i-1}(P,\omega)\,\phi_{i-1}(x-w_P(v)),$$
so $h_{\mathsf C}(v,x)=\mathcal H_{\mathsf C}(\phi_{i-1},b_{i-1})(\omega,x+\pi_\omega P_{\mathsf C})$. Let $\mathbf e=(0,1)\in\mathbb R^d\times\mathbb R$, $P_{\mathsf C,n}=P_{\mathsf C}+n\mathbf e$ for $n\in\mathbb Z$, $M_0=d+10$,
$$\alpha_{\mathsf C,n,\theta}=\int_{|v|\le3}\int_{\mathbb R}\frac{|h_{\mathsf C}(v,x)|\,dx\,dv}{(1+|x-n|)^{M_0}}+\frac ZD\sum_{P\in\mathsf C}\frac1{(1+|n-\pi_\theta(P-P_{\mathsf C})|)^{M_0}},\qquad\mu_\theta=\sum_{\mathsf C,n}\alpha_{\mathsf C,n,\theta}\,\delta_{\mathcal LP_{\mathsf C,n}} .$$
Since $d\omega\sim D^{-(d-1)}dv$, the caps $\{|v|\le3\}$ have bounded overlap and $\#\Theta_D\le CD^{d-1}$, (3.6) for $i-1$ gives
$$D^{-(d-1)}\sum_\theta\|\mu_\theta\|\le C\big(V^{\varepsilon_1}\nu+\tfrac ZD\big)N\le CV^{\varepsilon_1}\nu N . \tag{3.7}$$
Moreover
$$|\partial_v^\alpha\partial_x^jh_{\mathsf C}(v,x)|\le C_{\alpha,j}\,\alpha_{\mathsf C,n,\theta}\qquad(|v|\le\tfrac52,\ |x-n|\le2). \tag{3.8}$$
Indeed, by (2.2) $w_P(v)-w_P(0)$ and all its $v$-derivatives are $O(Z/D)$ on $|v|\le3$, and each $v$-derivative of $b_{i-1}(P,\omega_\theta(v))$ costs $CD_{i-1}/D\le CZ/D$. So for $\alpha\ne0$ the left side is at most a constant times the second term of $\alpha_{\mathsf C,n,\theta}$, even for $|v|\le3$. For $\alpha=0$ write $\partial_x^jh_{\mathsf C}=\Psi^{(j)}*_xh_{\mathsf C}$ with a Schwartz function $\Psi$, $\hat\Psi=1$ on $\operatorname{supp}\hat\phi_{i-1}$: the average over $|v|\le3$ is bounded by the first term, and the difference from the average by the $v$-gradient.

*(ii) The mask.* Tile $\mathbb R^{d+1}$ (the range of $\mathcal L$) by cubes $B'$ of side $W$. $B'$ is *heavy* if $\mu_\theta(B')>AW$; so $W\#\{\text{heavy }B'\}\le A^{-1}\|\mu_\theta\|$. Let $\beta\ge0$ be a Schwartz function with $\int\beta=1$, $\operatorname{supp}\hat\beta\subset B(0,c_0)$, and
$$b_{i,\theta}=\beta*\mathbf 1_{\bigcup5B'},\qquad\text{union over the heavy cubes for }\theta .$$
Then $0\le b_{i,\theta}\le1$, and $\hat b_{i,\theta}$ is supported in $B(0,c_0)$. As $W\ge100V^{\varepsilon_1}$ and $\beta$ is rapidly decreasing, $1-b_{i,\theta}$ is $O_M(V^{-M})$ with all derivatives in the $4$-neighbourhood of a heavy cube, and $b_{i,\theta}$ is $O_M(V^{-M})$ outside $\bigcup7B'$, for every $M$. The estimate for $\partial_\omega^\alpha b_i$ is clear.

*(iii) (3.6) for $i$.* For a dyadic cube $Q$ with $\ell(Q)=Z_i$ let $\mathcal U_Q\subset S^{d-1}\times\mathbb R$ be the union of the strips $|\omega-\theta|\le2/D$, $|t-\pi_\omega P_{B'}|\le C_1W$ over all $\theta$ and all heavy $B'$ (for $\theta$) such that $Q$ meets $\mathcal L^{-1}(7B')$; here $P_{B'}=\mathcal L^{-1}(\text{centre of }B')$. By (2.2), $|\pi_\omega(P-P_{B'})|\le\frac12C_1W$ on this cap if $\mathcal LP\in7B'$. Since $\|\mathcal L^{-1}\|\le CD^2$, the set $\mathcal L^{-1}(7B')$ has diameter $\le CD^2W\le CZ_i$ and meets boundedly many $Q$. So by (3.7)
$$\sum_Q|\mathcal U_Q|\le CD^{-(d-1)}\sum_\theta W\#\{\text{heavy }B'\}\le CV^{\varepsilon_1}\frac\nu A\,N .$$
Outside $\mathcal U_Q$ consider the term of $P\in Q$ and $\theta$ in $\mathcal H_Q(\phi_i,b_i)$. Either $b_{i,\theta}(\mathcal LP)=O(V^{-M})$, or $\mathcal LP\in7B'$ for a heavy cube, and then $|t-\pi_\omega P|\ge\frac12C_1W$ and only the tail of $\phi_i$ is left. So the $L^1$ norms outside the sets $\mathcal U_Q$ add up to $O_M(V^{-M}N)$. On $\mathcal U_Q$ use Hölder's inequality (also for the sum over $Q$) and (3.5):
$$\sum_Q\int_{\mathcal U_Q}|\mathcal H_Q(\phi_i,b_i)|\le\Big(CV^{\varepsilon_1}\frac\nu AN\Big)^{\frac1q}\Big(CV^{\varepsilon_1}N\Big)^{\frac1{p_c}}\le CV^{\varepsilon_1}\Big(\frac{\nu^2}E\Big)^{\frac1q}N=CV^{\varepsilon_1}\nu_iN .$$

*(iv) (3.4).* Fix $Q$ with $\ell(Q)=X=D^2$ and $\theta$; $Q$ is a union of dyadic cubes $\mathsf C$ of side $Z$. As $\sum_\theta\lambda_{D,\theta}=1$, we have $b_{i-1}-b_i=\sum_\theta\lambda_{D,\theta}(\omega)\,b_{i-1}(P,\omega)\,\mathsf b(\mathcal LP)$ with $\mathsf b=\mathsf b_\theta=1-b_{i,\theta}$. Let $e_1=\mathcal L\mathbf e=(1,0,0)$ and $\Delta_P(v)=\mathcal L(P-P_{\mathsf C})-w_P(v)e_1$; by (2.2) $\Delta_P=O(Z/D)$ with all $v$-derivatives. In the variable $x=t-\pi_\omega P_{\mathsf C}$ we claim
$$\sum_{P\in\mathsf C}a_Pb_{i-1}(P,\omega)\,\mathsf b(\mathcal LP)\,\phi(x-w_P(v))=\phi*_xH_{\mathsf C}(v,x),\quad H_{\mathsf C}(v,x)=\sum_{P\in\mathsf C}a_Pb_{i-1}(P,\omega)\,\mathsf b\big(\mathcal LP_{\mathsf C}+xe_1+\Delta_P(v)\big)\,\phi_{i-1}(x-w_P(v)). \tag{3.9}$$
Indeed, at $x=w_P(v)$ the argument of $\mathsf b$ is $\mathcal LP$; so (3.9) is true if $\phi_{i-1}(\cdot-w_P(v))$ is replaced by the point mass at $w_P(v)$. The Fourier transform of the difference of these two vanishes on the $2c_0$-neighbourhood of $\operatorname{supp}\hat\phi$. As a function of $x$ the factor $\mathsf b(\cdots)$ has its frequencies in $[-c_0,c_0]$. So the product has no frequencies in $\operatorname{supp}\hat\phi$, and $\phi*_x$ annihilates it.

By the mean value theorem $\mathsf b(\mathcal LP_{\mathsf C}+xe_1+\Delta_P)-\mathsf b(\mathcal LP_{\mathsf C}+xe_1)=O(Z/D)$ with all derivatives. So (3.8) holds for $H_{\mathsf C}$ as well: the main part is $\mathsf b(\mathcal LP_{\mathsf C}+xe_1)h_{\mathsf C}$, and the rest is bounded by the second term of $\alpha_{\mathsf C,n,\theta}$. Insert a partition of unity $\sum_{n\in\mathbb Z}\zeta(x-n)=1$, $\operatorname{supp}\zeta\subset[-2,2]$, into $H_{\mathsf C}$. If $\mathcal LP_{\mathsf C,n}=\mathcal LP_{\mathsf C}+ne_1$ lies in a heavy cube, then on $\operatorname{supp}\zeta(\cdot-n)$ the argument of $\mathsf b$ has distance $\le4$ from that cube and $\mathsf b=O(V^{-M})$. All these pieces together contribute at most $C_MV^{-2M}\sum_Q(\#\mathcal P\cap Q)^2\le C_MV^{-2M}X^{d+1}N$ to (3.4), which is negligible because $X$ is a fixed power of $V$. For the remaining indices $\iota=(\mathsf C,n)$, $\mathsf C\subset Q$, let $P_\iota=P_{\mathsf C,n}$, $\alpha_\iota=\alpha_{\mathsf C,n,\theta}$. Including the factor $\lambda_{D,\theta}$, the contribution of $\iota$ is $u_\iota(v,t-\pi_\omega P_\iota)$ with
$$\operatorname{supp}u_\iota\subset\{|v|\le\tfrac52\},\quad\text{frequencies in }t\text{ in }\operatorname{supp}\hat\phi,\quad|\partial_v^\alpha\partial_t^ju_\iota(v,t)|\le C\alpha_\iota(1+|t|)^{-M}.$$
Let $\iota,\iota'$ be two such indices in $Q$ and $(\mathsf r,\mathsf z,\mathsf a)=\mathcal L(P_\iota-P_{\iota'})$. Then $|\mathsf a|=D^{-2}|\langle y_{\mathsf C}-y_{\mathsf C'},\theta\rangle|\le\sqrt d\,X/D^2=\sqrt d$. By Plancherel in $t$ the scalar product of the two contributions is $D^{-(d-1)}\alpha_\iota\alpha_{\iota'}$ times an integral in $(\rho,v)$, $\rho\in\operatorname{supp}\hat\phi$, $|v|\le\frac52$, with the phase $\mp\rho(\mathsf r+\langle\mathsf z,v\rangle-\mathsf a\kappa_D(v))$ and an amplitude with bounded derivatives. If $|\mathsf r|+|\mathsf z|$ is large, integrate by parts in $v$ if $|\mathsf z|\ge\frac1{10}(|\mathsf r|+|\mathsf z|)$, and in $\rho$ otherwise. So the scalar product is at most
$$CD^{-(d-1)}\,\alpha_\iota\alpha_{\iota'}\,(1+|\mathcal LP_\iota-\mathcal LP_{\iota'}|)^{-(d+3)} .$$
Every cube $B'$ that is not heavy has $\mu_\theta(B')\le AW$, and $\sum_{B'}(1+\operatorname{dist}(x,B'))^{-(d+3)}\le C$ for all $x\in\mathbb R^{d+1}$. Sum over $\iota'$, then over $\iota$, $Q$ and $\theta$ (for different $\theta$ use the bounded overlap of the caps). By (3.7)
$$\sum_{\ell(Q)=X}\|\mathcal H_Q(\phi,b_{i-1}-b_i)\|_2^2\le CAW\,D^{-(d-1)}\sum_\theta\|\mu_\theta\|+N\le CV^{2\varepsilon_1}A\nu\,N+N\le CV^\varepsilon EN .\qquad\square$$

## 4. The level set estimate

**Definition (property O).** Let $V\ge2$, $X\ge1$, $L_0\ge X$ be powers of two and $M>0$. Let $\mathcal P\subset\mathbb R^d\times[L_0,\infty)$ be finite and 1-separated, $S_L=\mathcal P\cap\{L\le r<2L\}$. $\mathcal P$ has property $O(X,V,M)$ with constants $C_O$, $J$ if for all amplitudes $h_P$, $P\in\mathcal P$, supported in $I\times S^{d-1}$ with $B_J(\sqrt X,h_P)\le1$ there are $\tilde g_P\in L^2(d\rho\,d\omega)$ with

(O1) $\ \sum_P\|\mathcal R(g_P[h_P]-\tilde g_P)\|_{L^1(\mathbb R^d)}\le C_OV^{-10}M$;

(O2) $\ \big\|\sum_P\tilde g_P\big\|_2^2\le C_O\Big(M+\sum_L\sum_{\ell(Q)=X}\big\|\sum_{P\in Q\cap S_L}g_P[h_P]\big\|_2^2\Big)$, dyadic cubes $Q\subset\mathbb R^{d+1}$.

**Proposition 6.** Let $\delta>0$, $C_*\ge1$. There are integers $k$, $B\ge C_*$, $B_0$, depending only on $d,\delta,C_*$, such that the following holds. Let $\mathcal P\subset\mathbb R^d\times[1,\infty)$ be finite and 1-separated, $|a_P|\le1$, $\lambda\ge1$, $V\ge\max(2,\lambda)$ a power of two, $M\ge\sum_{P\in\mathcal P}r^{d-1}$. Let $X_1,\dots,X_k$ be as in (3.1) and $L_0=V^{B_0}$; then $X_1\ge V^{2C_*}$ and $L_0\ge X_k^{C_*}$. If $\mathcal P\cap\{r\ge L_0\}$ has property $O(X_i,V,M)$ for $i=1,\dots,k$, then
$$\Big|\Big\{\Big|\sum_{P\in\mathcal P}a_PF_P\Big|>\lambda\Big\}\Big|\le C\,V^\delta M\lambda^{-p_c},\qquad C=C(d,\delta,C_*,C_O,J,\chi).$$

*Proof.* Choose $k$ with $(2/q)^k\le\delta/4$, $B=\max(10,\lceil C_*\rceil)$, and $B_0$ so large that $L_0\ge X_k^{C_*}$, $L_0\ge100dZ_k$, $L_0\ge V^{10}(D_k+Z_k)^{N_1}$.

*Small radii.* Lemma 4 and Hölder's inequality over the $O(B_0\log(2V))$ dyadic intervals below $L_0$ give $\|\sum_{r<L_0}a_PF_P\|_{p_c}^{p_c}\le C(\log2V)^{p_c-1}L_0^{\varepsilon p_c}M\le CV^\delta M$ if $\varepsilon$ is small. Use Chebyshev's inequality.

*Large radii.* For $L\ge L_0$ apply Proposition 5 to $S_L$ with $\varepsilon=\delta/4$, $\phi=\mathcal F_{\mathbb R}^{-1}\chi$ and the coefficients $a'_P=a_P(r/2L)^{\frac{d-1}2}$, $|a_P'|\le1$. The masks may depend on $L$. Split $1=b_k+\sum_{i=1}^k(b_{i-1}-b_i)$.

*The part with $b_k$.* Let $\ell(Q)=Z_k$, and let $y_0$ be the spatial centre of $Q$. By Lemma 1(b) the main term of $\sum_{P\in Q\cap S_L}a_PF_P[\chi b_k(P,\cdot)]$ at $x=y_0+s\nu$, $\frac L2\le s\le4L$, is $c_+(2L/s)^{\frac{d-1}2}\mathcal H_Q(\phi,b_k)(\nu,s+\langle y_0,\nu\rangle)$, with $a'_P$ as coefficients in $\mathcal H_Q$. As $dx=s^{d-1}ds\,d\nu$, its $L^1$ norm is $\le CL^{d-1}\|\mathcal H_Q(\phi,b_k)\|_1$. The errors, also for the other $s$, have $L^1$ norm $\le C(D_k+Z_k)^{N_1}L^{d-2}\le CV^{-10}L^{d-1}$ for each $P$. By (3.3) and (3.2) the total $L^1$ norm is at most
$$C\sum_LL^{d-1}\#S_L\big(V^{\delta/4}\,V^{\delta/4}\lambda^{1-p_c}+V^{-10}\big)\le CV^{\delta/2}\lambda^{1-p_c}M .$$

*The parts with $b_{i-1}-b_i$.* Let $h_P=a_P\chi(\rho)(b_{i-1}-b_i)(P,\omega)$. Then $B_J(\sqrt{X_i},h_P)\le C$, because $\sqrt{X_i}=D_i$. The Fourier transform of $\phi(t-\pi_\omega P)$ in $t$ is $\chi(\rho)e(-\rho\pi_\omega P)$, and $(2L)^{\frac{d-1}2}a'_P=r^{\frac{d-1}2}a_P$. By Plancherel, for $\ell(Q)=X_i$,
$$\Big\|\sum_{P\in Q\cap S_L}g_P[h_P]\Big\|_2^2=(2L)^{d-1}\|\mathcal H_Q(\phi,b_{i-1}-b_i)\|_2^2 .$$
By property $O(X_i,V,M)$, applied to $h_P/C$, and by (3.4) the function $\sum_PF_P[h_P]$ is the sum of a function with $L^1$ norm $\le CV^{-10}M$ and of a function whose squared $L^2$ norm is at most $C\big(M+V^{\delta/4}E\sum_LL^{d-1}\#S_L\big)\le CV^{\delta/4}\lambda^{2-p_c}M$.

*Chebyshev.* The $L^1$ parts contribute $\lambda^{-1}V^{\delta/2}\lambda^{1-p_c}M$ and $\lambda^{-1}V^{-10}M\le\lambda^{-p_c}M$; the $L^2$ parts contribute $\lambda^{-2}V^{\delta/4}\lambda^{2-p_c}M$. $\square$

## 5. Almost orthogonality for $d\ge4$

**Lemma 7.** For every $N$ there are $J,C$ such that the following holds for $d\ge2$. Let $P=(y,r)$, $P'=(y',r')$, $r,r'\ge1$, $D\ge1$, $B_J(D,h),B_J(D,h')\le1$, $|P-P'|\ge2D^2$ and $\Delta=\big||r-r'|-|y-y'|\big|$. Then
$$|\langle g_P[h],g_{P'}[h']\rangle|\le C(rr')^{\frac{d-1}2}\,|P-P'|^{-\frac{d-1}2}\,(1+\Delta)^{-N}.$$

*Proof.* By symmetry let $\mathsf T=r'-r\ge0$. Let $\mathsf Y=y'-y$, $\mathsf n=|\mathsf Y|$. The scalar product is $(rr')^{\frac{d-1}2}\mathsf I$, $\mathsf I=\iint e(\rho(\mathsf T+\langle\mathsf Y,\omega\rangle))\,H\,d\rho\,d\omega$, $H=h\overline{h'}$.

*$\mathsf n<D^2$.* Then $\mathsf T\ge\sqrt3D^2$, so $\mathsf T+\langle\mathsf Y,\omega\rangle\ge0.4\,\mathsf T$, and integration by parts in $\rho$ gives $\mathsf I=O(\mathsf T^{-N'})$, while $\Delta\le\mathsf T$, $|P-P'|\le2\mathsf T$.

*$\mathsf n\ge D^2$.* Use a smooth partition of the sphere into two small caps about $\pm\mathsf Y/\mathsf n$ and the rest. *Rest:* the gradient of $\omega\mapsto\langle\mathsf Y,\omega\rangle$ has a length $\ge c\,\mathsf n$, and derivatives of order $l$ of $H$ in $\omega$ are $\le CD^l\le C\mathsf n^{l/2}$. So $l$ integrations by parts in $\omega$ give the factor $\mathsf n^{-l/2}$. If $\mathsf T\ge2\mathsf n$, then also $|\mathsf T+\langle\mathsf Y,\omega\rangle|\ge\frac12\mathsf T$, and integrations by parts in $\rho$ give any power of $\mathsf T^{-1}$. If $\mathsf T<2\mathsf n$, then $\Delta\le\mathsf n$ and $|P-P'|\le3\mathsf n$. *Caps:* let $\alpha\in\mathbb R^{d-1}$ be $\sqrt{\mathsf n}$ times the geodesic coordinate at $\pm\mathsf Y/\mathsf n$. There $\langle\mathsf Y,\omega\rangle=\pm\mathsf n\cos(|\alpha|/\sqrt{\mathsf n})$, the function $\mathsf n(1-\cos(|\alpha|/\sqrt{\mathsf n}))$ has a gradient of length $\ge c|\alpha|$ and bounded derivatives of order $\ge2$, and $H$ has bounded derivatives in $\alpha$, since $D\le\sqrt{\mathsf n}$. Integrations by parts in the region $|\alpha|\ge1$ show that the integral over $\omega$ is $\mathsf n^{-\frac{d-1}2}e(\pm\rho\mathsf n)A_\pm(\rho)$ with $|A_\pm^{(j)}|\le C_j$. Integrating by parts in $\rho$ we get $C\mathsf n^{-\frac{d-1}2}(1+|\mathsf T\pm\mathsf n|)^{-N'}$, and $|\mathsf T\pm\mathsf n|\ge\Delta$. If $\mathsf T\le2\mathsf n$, then $|P-P'|\le3\mathsf n$. If $\mathsf T>2\mathsf n$, then $|\mathsf T\pm\mathsf n|\ge\frac12\mathsf T\ge\frac14|P-P'|$, and the decay absorbs everything. $\square$

**Proposition 8.** Let $d\ge4$, $U\ge1$, $X\ge U^2$, $L_0\ge X$, and let $\mathcal P=\bigcup_{L\ge L_0}S_L$ be finite and 1-separated with
$$\#(S_L\cap\mathsf B)\le Uh\qquad\text{for every ball }\mathsf B\subset\mathbb R^{d+1}\text{ of radius }h\in[1,L]. \tag{5.1}$$
Then $\mathcal P$ has property $O(X,V,M)$ for all $V$ with $M=\sum_{\mathcal P}r^{d-1}$ and $\tilde g_P=g_P[h_P]$; $C_O,J$ depend only on $d$, $I$.

*Proof.* (O1) is trivial. Divide the pairs $(Q,L)$, $\ell(Q)=X$, $Q\cap S_L\ne\emptyset$, into $2\cdot4^{d+1}$ classes: position of $Q$ in the grid modulo $4$ in each coordinate, and parity of $\log_2L$. By the Cauchy–Schwarz inequality it is enough to treat one class. If $(Q,L)\ne(Q',L')$ belong to one class and $P\in Q\cap S_L$, $P'\in Q'\cap S_{L'}$, then $|P-P'|\ge2X$: for $Q\ne Q'$ the distance of the cubes is $\ge3X$; for $Q=Q'$ we have, say, $L'\ge4L$ and $r'-r\ge2L\ge2X$. So Lemma 7 applies with $D=\sqrt X$, and it suffices to show for fixed $P'=(y',r')\in S_{L'}$
$$\sum_{L\le L'}\ \sum_{P\in S_L,\ |P-P'|\ge2X}(rr')^{\frac{d-1}2}|P-P'|^{-\frac{d-1}2}(1+\Delta)^{-N}\le C\,UX^{\frac{3-d}2}\,r'^{\,d-1}\ \ (\le Cr'^{\,d-1}). \tag{5.2}$$

*$L\ge L'/8$.* If $R\le100L'$, then at most $CUR$ points $P\in S_L$ satisfy $R\le|P-P'|<2R$, by (5.1) and a covering by boundedly many balls of radius $\le L$. The sum over these $R\ge X$ (powers of two) is at most $CL'^{d-1}\sum_RUR^{1-\frac{d-1}2}\le CL'^{d-1}UX^{\frac{3-d}2}$, because $d\ge4$. If $R>100L'$, then $\Delta\ge R/2$, and at most $C(R/L)^dUL$ points of $S_L$ are concerned; their contribution is $\le CL'^{d-1}UL'^{-d}$ if $N$ is large.

*$L<L'/8$.* Then $r'-r\in[L'/2,2L']$, $|P-P'|\ge L'/2$, and the terms are $\le CL^{\frac{d-1}2}(1+\Delta)^{-N}$. If $\Delta\le L$, then $||y-y'|-r'|\le3L$. This annulus in $\mathbb R^d$ is covered by $C(L'/L)^{d-1}$ balls of radius $L$, and above each of them there are at most $CUL$ points of $S_L$. So these terms give at most $CUL\,(L'/L)^{d-1}L^{\frac{d-1}2}=CU\,L^{\frac{3-d}2}L'^{d-1}$. If $\Delta\sim2^jL$, $j\ge0$, the number of points is larger by a factor $\le C2^{jd}$ and the terms are smaller by $(2^jL)^{-N}$. The sum over the powers of two $L\ge L_0\ge X$ is $\le CUX^{\frac{3-d}2}L'^{d-1}$. $\square$

## 6. From level sets to the strong type bound

**Proposition 13.** Let $1<p<p_c$. Let $E_j\subset\mathbb R^d\times[1,\infty)$, $j\in\mathbb Z$, be disjoint finite sets, only finitely many nonempty, $\bigcup E_j$ 1-separated, $|c_P|\le2^j$ for $P\in E_j$, $M_j=\sum_{P\in E_j}r^{d-1}$, $E_{j,L}=E_j\cap\{L\le r<2L\}$ and
$$d(P)=\sup\{\#(E_{j,L}\cap\mathsf B)/\operatorname{rad}\mathsf B:\ P\in\mathsf B,\ 1\le\operatorname{rad}\mathsf B\le L\}\ (\ge1),\qquad P\in E_{j,L}.$$
Let $E_j'\subset E_j$ and $S_{j,U}=\bigcup_L\{P\in E_j'\cap E_{j,L}:U/2\le d(P)<U\}$, $U=2,4,\dots$. Suppose that for each $\delta>0$ there is $C_\delta$ such that for all $j,U$, all $\lambda\ge U^{1/p_c}$ and the least power of two $V\ge\max(U,\lambda)$
$$\Big|\Big\{\Big|\sum_{P\in S_{j,U}}2^{-j}c_PF_P\Big|>\lambda\Big\}\Big|\le C_\delta V^\delta M_j\lambda^{-p_c}. \tag{6.1}$$
Then $\big\|\sum_j\sum_{P\in E_j'}c_PF_P\big\|_p^p\le C\sum_j2^{jp}M_j$, with $C$ depending on $d,p,\chi$ and the $C_\delta$.

*Proof.* Let $G_{j,U}=\sum_{P\in S_{j,U}}2^{-j}c_PF_P$ and $0<\delta<\min(p_c-p,\,1-p/p_c)$. *Support estimate.* For $P\in S_{j,U}\cap E_{j,L}$ there is a ball $\mathsf B\ni P$ of radius $h\in[1,L]$ with $\#(E_{j,L}\cap\mathsf B)\ge Uh/4$. By Vitali's lemma there are disjoint balls $\mathsf B_\nu$ of this kind with centres $(y_\nu,r_\nu)$ and radii $h_\nu$ such that the balls $5\mathsf B_\nu$ cover $S_{j,U}\cap E_{j,L}$, and $\sum_\nu h_\nu\le4U^{-1}\#E_{j,L}$. Let $\mathsf W=U^{\delta/d}$. The $\mathsf W$-neighbourhoods of all spheres $\{|x-y|=r\}$, $(y,r)\in5\mathsf B_\nu$, lie in $\{||x-y_\nu|-r_\nu|\le10h_\nu+\mathsf W\}$, a set of measure $\le Ch_\nu L^{d-1}\mathsf W^d$. The union $\mathcal O$ of these sets over $\nu$ and $L$ has measure $\le CU^{-1+\delta}M_j$, and by Lemma 1(a) $\int_{\mathcal O^c}|G_{j,U}|\le C_\delta U^{-2}M_j$.

Let $\lambda_n=2^nU^{1/p_c}$, $n\in\mathbb Z$. The support estimate for $n<0$, and (6.1) with $V\le2^{n+1}U$ for $n\ge0$, give
$$|\{|G_{j,U}|>\lambda_n\}|\le C_\delta U^{-1+\delta}M_j\,\beta_n,\qquad\beta_n=2^{-n}\ (n<0),\quad\beta_n=2^{-n(p_c-\delta)}\ (n\ge0).$$
Let $G_{j,U,n}=G_{j,U}\mathbf 1_{\{\lambda_n<|G_{j,U}|\le2\lambda_n\}}$. At a given point the numbers $2^j|G_{j,U,n}|$, with $U,n$ fixed, are zero or comparable to $2^j\lambda_n$; so their sum over $j$ is at most a constant times the largest one, and
$$\Big\|\sum_j2^jG_{j,U,n}\Big\|_p^p\le C\lambda_n^p\sum_j2^{jp}|\{|G_{j,U}|>\lambda_n\}|\le C_\delta\lambda_n^pU^{-1+\delta}\beta_n\sum_j2^{jp}M_j .$$
The $p$-th root of the factor is $2^n\beta_n^{1/p}\,U^{\frac1{p_c}-\frac{1-\delta}p}$. It is summable over $n<0$ because $p>1$, over $n\ge0$ because $p<p_c-\delta$, and over $U=2,4,\dots$ because $p<(1-\delta)p_c$. $\square$

**Theorem 14(i).** Let $d\ge4$, $1<p<p_c$. For every finite 1-separated $\mathcal P\subset\mathbb R^d\times[1,\infty)$ and all complex $c_P$: $\ \big\|\sum_Pc_PF_P\big\|_p^p\le C\sum_Pr^{d-1}|c_P|^p$, $C=C(d,p,\chi)$.

*Proof.* Apply Proposition 13 with $E_j=E_j'=\{P:2^{j-1}<|c_P|\le2^j\}$; then $\sum2^{jp}M_j\le2^p\sum r^{d-1}|c_P|^p$. We verify (6.1). $S_{j,U}$ satisfies (5.1) with this $U$: if a ball of radius $h\in[1,L]$ contains a point $P$ of $S_{j,U}\cap E_{j,L}$, then $d(P)<U$. Apply Proposition 6 with $C_*=1$, $\mathcal P=S_{j,U}$, $M=M_j$ and $V\ge\max(U,\lambda)$, $V\ge2$. Since $X_i\ge X_1\ge V^2\ge U^2$ and $L_0\ge X_i$, Proposition 8 gives property $O(X_i,V,M_j)$ for all $i$ ((O2) with $\sum_{S_{j,U}}r^{d-1}\le M_j$). So (6.1) holds. $\square$

## 7. From $F_P$ to spherical measures

For $\chi\in C_c^\infty((0,\infty))$ let $\chi^\vee$ be the function on $\mathbb R^d$ with the Fourier transform $\chi(|\xi|)$.

**Lemma 15.** Theorem 14 remains true with $(\chi^\vee*\sigma_r)(\cdot-y)$ in place of $F_P$.

*Proof.* $\hat\sigma_r(\xi)=r^{d-1}\hat\sigma_1(r\xi)$. By (1.3) with $a=1$, for $\rho$ in a compact subset of $(0,\infty)$ and $r\ge1$, $\hat\sigma_r(\rho\omega)=(r/\rho)^{\frac{d-1}2}\sum_\pm e(\pm r\rho)a_\pm(r,\rho)$ with $\sup_{r\ge1}|\partial_\rho^ja_\pm|\le C_j$. Let $\chi_0\in C_c^\infty((0,\infty))$ be real, $\chi_0=1$ on $\operatorname{supp}\chi$, supported in an interval of length $\ell'$. Expand $\chi(\rho)a_\pm(r,\rho)=\chi_0(\rho)\sum_{n\in\mathbb Z}d_{\pm,n}(r)e(n\rho/\ell')$, $|d_{\pm,n}(r)|\le C_N(1+|n|)^{-N}$ uniformly in $r\ge1$. The part with the sign $-$ of $\sum_Pc_P(\chi^\vee*\sigma_r)(\cdot-y)$ is $\sum_n\mathfrak m_n(D)\big(\sum_Pc_Pd_{-,n}(r)F_P[\chi_0]\big)$, $\mathfrak m_n(\xi)=e(n|\xi|/\ell')\chi_1(|\xi|)$ with $\chi_1=1$ on $\operatorname{supp}\chi_0$; the kernel of $\mathfrak m_n(D)$ has $L^1$ norm $\le C(1+|n|)^{d+1}$. For the sign $+$ use $\overline{F_P[\chi_0]}$, whose Fourier transform is $(r/\rho)^{\frac{d-1}2}\chi_0(\rho)e(\rho(r-\langle y,\omega\rangle))$. The hypotheses on $c_P$ do not change if the $c_P$ are multiplied by bounded numbers. Sum over $n$. $\square$

## 8. Proof of Theorem 3

Let $d\ge4$ and $1\le p<p_c$; assume (LS)$_d$, (RS)$_d$. For $p=1$ use $\|\psi*\sigma_r\|_1\le Cr^{d-1}$. Let $1<p<p_c$. By density let $h$ be bounded with compact support.

*First step.* For $\chi\in C_c^\infty((0,\infty))$
$$\Big\|\int_0^\infty\!\!\int_{\mathbb R^d}h(y,r)\,(\chi^\vee*\sigma_r)(\cdot-y)\,dy\,dr\Big\|_p\le C\Big(\int_0^\infty\!\!\int|h|^p\,dy\,r^{d-1}dr\Big)^{1/p}. \tag{8.1}$$
For $r\ge1$ write $y=m+u$, $r=n+v$ with $m\in\mathbb Z^d$, $n\ge1$, $u\in[0,1)^d$, $v\in[0,1)$. For fixed $(u,v)$ the parameters $(m+u,n+v)$ are 1-separated; apply Lemma 15, then Minkowski's and Hölder's inequalities in $(u,v)\in[0,1)^{d+1}$. For $r<1$ use $\|\chi^\vee*\sigma_r\|_1\le Cr^{d-1}$ and Hölder's inequality with respect to $r^{d-1}dr$ on $(0,1)$.

*Second step: dilations.* Let $\eta\in C_c^\infty(\mathbb R^d\setminus\{0\})$ be radial, $\sum_{\mu\in2^{\mathbb Z}}\eta(\xi/\mu)=1$ for $\xi\ne0$, and $\chi(|\xi|)=1$ on $\operatorname{supp}\eta$. We have $\mathcal F^{-1}[\chi(|\cdot|/\mu)]*\sigma_r(x)=\mu\,(\chi^\vee*\sigma_{\mu r})(\mu x)$. The change of variables $y'=\mu y$, $r'=\mu r$ shows that (8.1) holds with $\chi(\cdot/\mu)$ in place of $\chi$ and the constant $C\mu^{1-(d+1)-\frac dp+\frac{2d}p}=C\mu^{-d+\frac dp}$. The kernel $\mathcal F^{-1}[\eta(\cdot/\mu)\hat\psi]$ has $L^1$ norm $\le C\min(\mu^d,\mu^{-2d})$: after the dilation by $\mu$ the derivatives of $\eta(\zeta)\hat\psi(\mu\zeta)$ up to the order $d+1$ are $O(\mu^d)$ for $\mu\le1$, because $\hat\psi=\hat\psi_\circ^2$ vanishes of order $\ge d$ at $0$, and they decay rapidly for $\mu\ge1$. So $\psi=\sum_\mu\mathcal F^{-1}[\eta(\cdot/\mu)\hat\psi]$ in $L^1$, and
$$\int_1^\infty\!\!\int h\,(\sigma_r*\psi)(\cdot-y)\,dy\,dr=\sum_\mu\mathcal F^{-1}[\eta(\cdot/\mu)\hat\psi]*\int_1^\infty\!\!\int h\,\big(\mathcal F^{-1}[\chi(|\cdot|/\mu)]*\sigma_r\big)(\cdot-y)\,dy\,dr .$$
Its norm is at most $C\sum_\mu\mu^{-d+\frac dp}\min(\mu^d,\mu^{-2d})\big(\int_1^\infty\!\int|h|^pdy\,r^{d-1}dr\big)^{1/p}$, and the sum over $\mu$ converges. $\square$

## 9. Proof of Theorem 1

Let $K\in L^p$ be radial, $K(x)=k(|x|)$, $\operatorname{supp}\hat K\subset\{a\le|\xi|\le b\}$, $1<p<p_c$, and let first $f\in\mathcal S(\mathbb R^d)$. Choose $\chi\in C_c^\infty((0,\infty))$ with $\chi=1$ near $[a,b]$, and put $K_n=K\mathbf 1_{\{|x|\le n\}}$. Then $K_n\to K$ in $L^p$, so by Young's inequality $\chi^\vee*K_n*f\to\chi^\vee*K*f=K*f$ in $L^p$. With absolute convergence
$$\chi^\vee*K_n*f=\int_0^n\!\!\int_{\mathbb R^d}k(r)f(y)\,(\chi^\vee*\sigma_r)(\cdot-y)\,dy\,dr .$$

*$d\ge4$.* (8.1) for $h(y,r)=f(y)k(r)\mathbf 1_{\{r\le n\}}$ (approximate $h$ by bounded functions with compact support, in $L^p$ and in $L^1$ of $dy\,r^{d-1}dr$) gives $\|\chi^\vee*K_n*f\|_p\le C\|f\|_p\|K_n\|_p$.

*$d=3$.* The proof of (8.1) works for these product functions if we use Theorem 14(ii) of Section 10 and Lemma 15: for fixed $(u,v)$ the coefficients $f(m+u)k(n+v)$ are products, translations in $y$ do not matter, and
$$\int_{[0,1)^4}\Big(\sum_m|f(m+u)|^p\sum_{n\ge1}|k(n+v)|^p(n+v)^2\Big)^{1/p}du\,dv\le\|f\|_p\Big(\int_1^\infty|k|^pr^2dr\Big)^{1/p}$$
(first for finitely many $m,n$; then pass to the limit).

So $\|K*f\|_p\le C\|K\|_p\|f\|_p$ for $f\in\mathcal S$. If $f\in L^p$ and $f_j\in\mathcal S$, $f_j\to f$ in $L^p$: $K$ is band-limited, so $K\in L^p\cap L^\infty\subset L^{p'}$, $K*f_j\to K*f$ uniformly, and Fatou's lemma gives the claim. $\square$ (For $d=3$ Section 10 is needed.)

## 10. The case $d=3$: coefficients dominated by a product

In this section $d=3$, $p_c=\frac32$, $q=3$. Fix $v_0\in[0,1)$ and $\Lambda=\mathbb Z^3\times(v_0+\{1,2,\dots\})$.

**Theorem 14(ii).** Let $1<p<\frac32$. If $|c_{(y,r)}|\le g(y)k(r)$ on $\Lambda$ with finitely supported $g,k\ge0$, then $\big\|\sum_{P\in\Lambda}c_PF_P\big\|_p^p\le C\sum_yg(y)^p\sum_rk(r)^pr^2$, $C=C(p,\chi)$.

For $d=3$ the row sums in (5.2) have no decay in $R$. The product structure and a deletion of contacts replace Proposition 8. Everything in 10.1–10.5 is independent of the exponents; it is [A, Section 7], checked again step by step.

### 10.1 Setting

Let $g:\mathbb Z^3\to\{0\}\cup2^{\mathbb Z}$ and $k:v_0+\{1,2,\dots\}\to\{0\}\cup2^{\mathbb Z}$ have finite supports, $w(y,r)=g(y)k(r)$. Let $\kappa_0=\frac1{4000}$ and let $R_0$ be a large absolute power of two. *$P\in\Lambda$ with $w(P)>0$ is **dominated** if there are a power of two $R\ge R_0$ and $P''\in\Lambda$ with $|P''-P|_\infty\le R$ and $w(P'')\ge2^{R^{\kappa_0}}w(P)$.*

Let $\Lambda_j=\{w=2^j\}$. With $Y_i=\{g=2^i\}$, $\mathcal K_i=\{k=2^i\}$ we have $\Lambda_j=\bigcup_iY_i\times\mathcal K_{j-i}$. Let $M_j=\sum_{P\in\Lambda_j}r^2$, $\Lambda_{j,L}=\Lambda_j\cap\{L\le r<2L\}$, let $d(P)$ be as in Proposition 13 with $E_j=\Lambda_j$ (the density in the *full* set $\Lambda_{j,L}$), and let $S_{j,U,L}$ be the set of the *undominated* $P\in\Lambda_{j,L}$ with $U/2\le d(P)<U$.

**Proposition 9.** There are absolute constants $C_*,C_O,J$ such that for all $j$ and all powers of two $U\ge2$, $V\ge U$, $X\ge V^{C_*}$, $L_0\ge X^{C_*}$ the set $\mathcal P=\bigcup_{L\ge L_0}S_{j,U,L}$ has property $O(X,V,M_j)$.

*Theorem 14(ii) follows.* Let $\mathfrak N=\mathfrak N(n_0)$ be the supremum of $\|\sum c_PF_P\|_p$ over all $c$ with $|c_{(y,r)}|\le g(y)k(r)$, $\operatorname{supp}g\subset\{|y|_\infty\le n_0\}$, $\operatorname{supp}k\subset[1,n_0]$, $\sum g^p\le1$, $\sum k(r)^pr^2\le1$. It is finite; we bound it independently of $n_0$. Rounding $g,k$ down to powers of two costs a factor $4$. *Dominated points.* To each dominated $P$ assign $R\ge R_0$ and $z=(z_1,z_2)\in\mathbb Z^3\times\mathbb Z$, $|z|_\infty\le R$, with $P+z\in\Lambda$ and $w(P)\le2^{-R^{\kappa_0}}w(P+z)$. The sum over the points with given $(R,z)$ is $2^{-R^{\kappa_0}}\sum_Pc_P^{(R,z)}F_P$ with $|c^{(R,z)}_{(y,r)}|\le g(y+z_1)k(r+z_2)\mathbf 1_{\{|y|_\infty\le n_0,\,1\le r\le n_0\}}$, again a product, and $\sum_{r\ge1}k(r+z_2)^pr^2\le(1+R)^2\sum_{r'}k(r')^pr'^2$ (with $k=0$ outside $v_0+\{1,2,\dots\}$). So all dominated points together have norm $\le\sum_{R\ge R_0}(2R+1)^4(1+R)^22^{-R^{\kappa_0}}\mathfrak N\le\frac1{16}\mathfrak N$ if $R_0$ is large. *Undominated points.* Apply Proposition 13 with $E_j=\Lambda_j$ and $E_j'$ the set of the undominated points of $\Lambda_j$; $|c_P|\le w(P)=2^j$ on $E_j$. For (6.1) use Proposition 6 with the constant $C_*$ of Proposition 9; since $X_i\ge V^{C_*}$ and $L_0\ge X_i^{C_*}$, property $O(X_i,V,M_j)$ holds. So the norm of the undominated part is $\le C\big(\sum_j2^{jp}M_j\big)^{1/p}=C\big(\sum_yg^p\sum_rk^pr^2\big)^{1/p}\le C$. Hence $\mathfrak N\le4(C+\frac1{16}\mathfrak N)$ and $\mathfrak N\le C$. $\square$

### 10.2 Few light-like pairs

**Lemma 10.** Let $R\ge R_1$ (absolute), $W\ge1$, $\mathsf m\ge1$. Let $\mathcal Q_i$, $i\in\mathcal I$, $\#\mathcal I\le\mathsf m$, be finite subsets of $\mathsf B_1\times\mathsf B_2$, where $\mathsf B_1\subset\mathbb Z^3$ lies in a ball of radius $4R$ and $\mathsf B_2\subset v_0+\mathbb Z$ in an interval of length $8R$. Let $Y_i,\mathcal K_i$ be the two projections of $\mathcal Q_i$ and $Y_i(r)=\{y:(y,r)\in\mathcal Q_i\}$. Suppose (i) $\#Y_i\cdot\#\mathcal K_i\le WR$; (ii) $\#(Y_i(r)\cap\mathsf B(y,h))\le Wh$ for $r\in\mathcal K_i$, $y\in Y_i(r)$, $1\le h\le8R$. Let $\mathcal Q'_{i'}$, $i'\in\mathcal I'$, be a second family with the same properties, and let $\tilde N$ be the maximum of all numbers $\#Y_i\#\mathcal K_i$, $\#Y'_{i'}\#\mathcal K'_{i'}$. Then the number of pairs $(P,P')\in\bigcup\mathcal Q_i\times\bigcup\mathcal Q'_{i'}$ with
$$R\le|P-P'|\le2R,\qquad\big||y-y'|-|r-r'|\big|\le R^{\kappa},\qquad\kappa=\tfrac1{288}, \tag{10.1}$$
is at most $C\mathsf m^2W^4R^{1-\kappa}\tilde N$.

*Proof.* Fix $i,i'$ and let $e$ be the number of pairs. For given $P\in Y_i\times\mathcal K_i$ and $y'$ there are at most $CR^\kappa$ values $r'$ with (10.1). So $e\le CR^\kappa\#Y_i\#\mathcal K_i\#Y'_{i'}$, and by symmetry $e\le CR^\kappa\tilde N\min(\#Y_i,\#Y'_{i'})$. This suffices if the minimum is $\le R^{1-2\kappa}$. Otherwise (i) gives $\#\mathcal K_i,\#\mathcal K'_{i'}\le WR^{2\kappa}$. For each $(r,r')$ let $\mathsf D=|r-r'|$; for pairs with (10.1) $R/3\le\mathsf D\le2R$. We claim
$$n:=\#\{(y,y')\in Y_i(r)\times Y'_{i'}(r'):\ ||y-y'|-\mathsf D|\le R^\kappa\}\le CW^2R^{2-\frac1{36}}. \tag{10.2}$$
Then $e\le(WR^{2\kappa})^2\,CW^2R^{2-8\kappa}=CW^4R^{2-4\kappa}$, and since $\tilde N\ge\#Y_i\#\mathcal K_i\ge R^{1-2\kappa}$, $e\le CW^4R^{1-2\kappa}\tilde N$. Sum over $i,i'$.

*Proof of (10.2).* Let $\mathsf A=Y_i(r)$, $\mathsf A'=Y'_{i'}(r')$; both have at most $WR$ elements. Let $\deg(y)$ be the number of the partners $y'\in\mathsf A'$ of $y\in\mathsf A$. By Hölder's inequality $n^3\le(\#\mathsf A)^2\sum_{y}\deg(y)^3$, and the last sum counts the common partners $y$ of all triples $(y_1',y_2',y_3')\in\mathsf A'^3$. Let $\gamma=\frac1{12}$, $s_0=R^{1-\gamma}$. By (ii) at most $3(\#\mathsf A')^2Ws_0$ triples have two members at distance $<s_0$, each with at most $\#\mathsf A$ common partners. For the other triples we show that there are at most $CWR^{1-\gamma}$ common partners. This gives $n^3\le C(WR)^2(WR)^3WR^{1-\gamma}=CW^6R^{6-\gamma}$, which is (10.2).

For a common partner $y$, $|y-y_l'|^2=\mathsf D^2+\eta_l$, $|\eta_l|\le CR^{1+\kappa}$. Let $\mathsf u=y_2'-y_1'$, $\mathsf w=y_3'-y_1'$, and let $\vartheta$ be the angle between the lines spanned by them. *Case $\sin\vartheta\le R^{-3\gamma}$:* let $\mathsf e=\mathsf u/|\mathsf u|$, $s_1=0$, $s_2=|\mathsf u|$, $s_3=\langle\mathsf w,\mathsf e\rangle$. As $|\mathsf w-s_3\mathsf e|\le CR^{1-3\gamma}$, we have $|s_l-s_m|\ge s_0/2$ for $l\ne m$, and the monic quadratic polynomial $f(s)=|y-y_1'-s\mathsf e|^2$ satisfies $f(s_l)=\mathsf D^2+O(R^{1+\kappa}+R^{2-3\gamma})$. Its second divided difference is $1$, and it is also $O\big((R^{1+\kappa}+R^{2-3\gamma})s_0^{-2}\big)=O(R^{-1+\kappa+2\gamma}+R^{-\gamma})$. This is impossible for large $R$: there is no common partner. *Case $\sin\vartheta>R^{-3\gamma}$:* from $2\langle y-y_1',\mathsf u\rangle=|\mathsf u|^2+\eta_1-\eta_2$ and the same for $\mathsf w$, the projection of $y-y_1'$ to the plane of $\mathsf u,\mathsf w$ is determined up to an error $CR^{1+\kappa}/(s_0\sin\vartheta)\le CR^{\kappa+4\gamma}$, and the square of the normal component up to $O(R^{1+\kappa+4\gamma})$. So $y$ lies in two sets of diameter $\le CR^{(1+\kappa+4\gamma)/2}\le CR^{0.67}$, and by (ii) these contain at most $CWR^{0.67}\le CWR^{1-\gamma}$ points of $\mathsf A$. $\square$

### 10.3 Contacts with a list of planes

**Lemma 11.** Let $0<\tau\le10^{-5}$, $T\ge T_0(\tau)$, $A=T^{(1-\tau)/2}$, $\Theta\subset S^2$ a $c/A$-separated set, $\eta=10^{-4}$. Let $\mathcal X\subset\mathbb R^4$ be contained in a ball of radius $10T$, $\#\mathcal X=N$, and
$$\#(\mathcal X\cap\mathsf B(x,h))\le T^\eta h\qquad(x\in\mathbb R^4,\ 1\le h\le20T). \tag{10.3}$$
Let $(\omega_l,s_l)\in S^2\times\mathbb R$, $1\le l\le\mathsf m$. The number of pairs $(P,\theta)\in\mathcal X\times\Theta$ such that
$$|\omega_l-\theta|\le10/A,\qquad|\pi_{\omega_l}P-s_l|\le T^{1/10}\qquad\text{for at least one }l \tag{10.4}$$
is at most $CA^2T^{-1/2000}(N+\mathsf m)$.

*Proof.* Let $c_2=10^{-3}$, $\mathcal X_l=\{P\in\mathcal X:|\pi_{\omega_l}P-s_l|\le T^{1/10}\}$. An index $l$ contributes at most $C\#\mathcal X_l$ pairs. If $N\le T^{1-c_2}$, the number is $\le C\mathsf mT^{1-c_2}=C\mathsf mA^2T^{\tau-c_2}$. Let $N>T^{1-c_2}$. The indices with $\#\mathcal X_l\le T^{1-2c_2}$ contribute at most $C\mathsf mT^{1-2c_2}$. Call the others rich, and let $\deg(P)$ be the number of $\theta$ such that (10.4) holds with a rich $l$. We show $\deg(P)\le A^2T^{-c_2}$ for all $P\in\mathcal X$; this proves the lemma.

Suppose $\deg(P_0)>A^2T^{-c_2}$. Choose a rich $l(\theta)$ for each of these $\theta$; let $\mathcal J$ be the set of these $\theta$, $\mathsf n=\#\mathcal J$, $\omega(\theta)=\omega_{l(\theta)}$, $\mathcal X(\theta)=\mathcal X_{l(\theta)}$. By (10.3) $N\le10T^{1+\eta}$, so $\#\mathcal X(\theta)\ge\epsilon N$ with $\epsilon=\frac1{10}T^{-2c_2-\eta}$. By Hölder's inequality
$$\sum_{\boldsymbol\theta\in\mathcal J^4}\#\big(\mathcal X(\theta_1)\cap\dots\cap\mathcal X(\theta_4)\big)=\sum_{P\in\mathcal X}\#\{\theta\in\mathcal J:P\in\mathcal X(\theta)\}^4\ge N(\epsilon\mathsf n)^4. \tag{10.5}$$
Let $\sigma=T^{-1/50}$, $\omega_i=\omega(\theta_i)$. Call $\boldsymbol\theta$ good if $\omega_1,\omega_2,\omega_3$ have mutual distances $\ge\sigma$ and $\omega_4$ has distance $\ge\sigma$ from the circle on $S^2$ through them. At most $C\sigma A^2$ of the $\theta$ have $\omega(\theta)$ in a given cap of radius $\sigma$ or in the $\sigma$-neighbourhood of a given circle ($\sigma\ge A^{-1}$). So there are at most $C\mathsf n^3\sigma A^2\le C\mathsf n^4\sigma T^{c_2}$ bad quadruples, each contributing at most $N$ to (10.5). For a good quadruple the matrix with the rows $(\omega_i,1)$ has a determinant of modulus $6\operatorname{vol}(\operatorname{conv}\{\omega_i\})\ge c\sigma^5$: the triangle $\omega_1\omega_2\omega_3$ has a circumradius $\le1$ and hence an area $\ge\sigma^3/4$, and a point of $S^2$ at distance $t\le1$ from a plane $\Pi$ has distance $\le3\sqrt t$ from the circle $\Pi\cap S^2$, so $\operatorname{dist}(\omega_4,\Pi)\ge\sigma^2/9$. If $P,P'$ belong to the intersection of the four sets, then $|\pi_{\omega_i}(P-P')|\le2T^{1/10}$ for $i\le4$, so $|P-P'|\le C\sigma^{-5}T^{1/10}=CT^{1/5}$, and by (10.3) the intersection has at most $CT^{\eta+1/5}$ elements. Therefore $N(\epsilon\mathsf n)^4\le CN\mathsf n^4\sigma T^{c_2}+C\mathsf n^4T^{\eta+1/5}$. Here $\epsilon^4\ge cT^{-0.0084}$ is much larger than $\sigma T^{c_2}=T^{-0.019}$, so $N\le C\epsilon^{-4}T^{\eta+1/5}\le CT^{0.21}$, in contradiction to $N>T^{1-c_2}$. $\square$

### 10.4 Deletion in phase space

Let $0<\kappa_3\le\frac1{100}$ and $N_3\ge1$ be given; $J$ is large in terms of $\kappa_3,N_3$, then $\tau>0$ is small in terms of $J$, and $T$ is large in terms of all these. Let $A=T^{(1-\tau)/2}$, $K=T^{\kappa_3}$; so $T/A^2=T^\tau$. Let $Q\subset\mathbb R^4$ be a cube of side $T$ with centre $P_*=(y_*,r_*)$. Choose real smooth functions $\lambda_\theta$ on $S^2$, $\theta\in\Theta_A$, with $\sum_\theta\lambda_\theta^2=1$, $\operatorname{supp}\lambda_\theta\subset\{|\omega-\theta|\le2/A\}$ and derivatives of order $j$ bounded by $C_jA^j$. On $\operatorname{supp}\lambda_\theta$ use the coordinates $(\rho,w)$, $w=A\rho\,\omega^\theta\in\theta^\perp\cong\mathbb R^2$; $d\omega=A^{-2}\mathsf J\,dw$, $\mathsf J=\rho^{-2}(1-\frac{|w|^2}{A^2\rho^2})^{-1/2}$. The map
$$(\mathcal Vg)_\theta=\mathcal F^{-1}_{(\rho,w)}\big[A^{-1}\mathsf J^{1/2}\lambda_\theta(\omega)\,e(\rho\,\pi_\omega P_*)\,g(\rho,\omega)\big],\qquad\mathcal V:L^2(d\rho\,d\omega)\to\bigoplus_\theta L^2(\mathbb R^3),$$
is an isometry, so $\mathcal V^*\mathcal V=1$, $\|\mathcal V^*\|\le1$. For $P=(y,r)\in Q$ let $\beta_{P,\theta}=(\pi_\theta(P-P_*),A^{-1}(y-y_*)^\theta)\in\mathbb R^3$. Since $\omega=\langle\omega,\theta\rangle\theta+w/(A\rho)$, exactly
$$\rho\,\pi_\omega(P-P_*)=\langle(\rho,w),\beta_{P,\theta}\rangle+q_{P,\theta}(\rho,w),\qquad q_{P,\theta}=\rho\langle y-y_*,\theta\rangle\Big(\sqrt{1-\tfrac{|w|^2}{A^2\rho^2}}-1\Big), \tag{10.6}$$
and all derivatives of $q_{P,\theta}$ are $O(T/A^2)=O(T^\tau)$ on the relevant set. Hence
$$(\mathcal Vg_P[h])_\theta(u)=\tfrac rA\,\check v_\theta(u-\beta_{P,\theta}),\qquad v_\theta=\mathsf J^{1/2}\lambda_\theta\,e(-q_{P,\theta})\,h . \tag{10.7}$$
Let $\Omega_\theta\subset\mathbb R^3$, $\theta\in\Theta_A$, be bounded measurable sets, $\zeta\ge0$ a Schwartz function on $\mathbb R^3$, $\int\zeta=1$, $\operatorname{supp}\hat\zeta\subset B(0,1)$, $\zeta_K=K^{-3}\zeta(\cdot/K)$,
$$\mathsf b_\theta=1-\zeta_K*\mathbf 1_{\Omega_\theta}\in[0,1],\qquad\mathcal Dg=\mathcal V^*\big(\mathsf b_\theta(\mathcal Vg)_\theta\big)_\theta .$$
Then $\|\mathcal D\|\le1$, $\|\nabla\mathsf b_\theta\|_\infty\le CK^{-1}$, $\mathsf b_\theta(u)=O_N(K^{-N})$ if $\operatorname{dist}(u,\Omega_\theta^c)\ge K^2$, and $1-\mathsf b_\theta(u)=O_N(K^{-N})$ if $\operatorname{dist}(u,\Omega_\theta)\ge K^2$.

*A bound in $L^1$.* If $1\le A\le\sqrt r$ and $h$ is supported in $I\times$(a cap of radius $C/A$), then
$$\|F_P[h]\|_1\le C\,(r/A)^{2}B_{N_1}(A,h);\qquad\|F_P[h]\|_1\le Cr^2B_{N_1}(\sqrt r,h)\ \text{ for all }h. \tag{10.8}$$
Indeed, divide into caps of radius $r^{-1/2}$. For the cap about $\theta$ put $u=\langle\xi,\theta\rangle$, $v=\sqrt r(\xi-u\theta)$; then $r|\xi|=ru+|v|^2/(u+\sqrt{u^2+|v|^2/r})$, linear phases only translate, and in $(u,v)$ the remaining symbol has a fixed compact support and derivatives $\le CrB_{N_1}(\sqrt r,h)$. So each cap contributes $\le CrB_{N_1}(\sqrt r,h)$; there are $\le Cr/A^2$ caps, or $\le Cr$ in all; and $B_{N_1}(\sqrt r,h)\le B_{N_1}(A,h)$.

**Lemma 12.** Let $P=(y,r)\in Q$, $r\ge\max(1,A^2)$, $h$ supported in $I\times S^2$, $B_J(A,h)\le1$. Then $\mathcal Dg_P[h]=g_P[\tilde h]$, where $\tilde h$ is supported in the $K^{-1}$-neighbourhood of $I$ in $\rho$, and

(i) $B_{N_3}(A,\tilde h)\le C$;

(ii) $\|\mathcal R(g_P[h]-g_P[\tilde h])\|_1\le Cr^2\big(T^{-\kappa_3/2}+l_PA^{-2}\big)$, $\ l_P=\#\{\theta\in\Theta_A:\operatorname{dist}(\beta_{P,\theta},\Omega_\theta)\le K^2\}$;

(iii) if $\omega\in S^2$ is such that $\mathsf B(\beta_{P,\theta},2K^2)\subset\Omega_\theta$ for all $\theta$ with $\lambda_\theta(\omega)\ne0$, then $|\tilde h(\rho,\omega)|\le CT^{-N_3}$ for all $\rho$.

*Proof.* The adjoint is $\mathcal V^*(G_\theta)_\theta=\sum_\theta A\,\mathsf J^{-1/2}\lambda_\theta(\omega)e(-\rho\pi_\omega P_*)\hat G_\theta(\rho,w)$. From (10.6), (10.7)
$$\tilde h=\sum_\theta\mathsf J^{-1/2}\lambda_\theta\,e(q_{P,\theta})\,\mathsf M_\theta v_\theta,\qquad\mathsf M_\theta v=\mathcal F\big[\mathsf b_\theta(\beta_{P,\theta}+\cdot)\,\check v\big].$$
As $\hat{\mathsf b}_\theta$ is supported in $B(0,K^{-1})$, the assertion on the support holds. $v_\theta$ has a fixed compact support in $(\rho,w)$, and $\|v_\theta\|_{H^n}\le C_nT^{\tau n}$ for $n\le J$. Replace $\mathsf M_\theta$ by the multiplication with the number $\mathsf b_\theta(\beta_{P,\theta})$: the error in $C^{N_3}$ is at most $CK^{-1}\int(1+|u|)^{N_3+1}|\check v_\theta|du\le CK^{-1}\|v_\theta\|_{H^{N_3+4}}\le CK^{-1}T^{\tau(N_3+4)}$. For multiplication by numbers phases and Jacobians cancel. Changing back to $(\rho,\omega)$ with the derivatives $A^{-1}\partial_\omega$ costs $CT^{\tau N_3}$. So for small $\tau$
$$\tilde h=\mathsf m_Ph+e_P,\qquad\mathsf m_P(\omega)=\sum_\theta\lambda_\theta(\omega)^2\,\mathsf b_\theta(\beta_{P,\theta}),\qquad B_{N_3}(A,e_P)\le CT^{-\kappa_3/2}. \tag{10.9}$$
This gives (i). For (ii) write $h-\tilde h=\sum_\theta\lambda_\theta^2(1-\mathsf b_\theta(\beta_{P,\theta}))h-e_P$ and use (10.8) (we may assume $N_3\ge N_1$): each of the $l_P$ exceptional directions costs $Cr^2A^{-2}$, the other $\le CA^2$ directions have an additional factor $O(K^{-N})$, and $e_P$ costs $Cr^2T^{-\kappa_3/2}$. (iii) If $\mathsf B(\beta_{P,\theta},2K^2)\subset\Omega_\theta$, then $\mathsf b_\theta(\beta_{P,\theta}+u)=O(K^{-N})$ for $|u|\le K^2$, so $|\mathsf M_\theta v_\theta|\le C_NK^{-N+6}\|v_\theta\|_2+\int_{|u|>K^2}|\check v_\theta|du\le C_NK^{-N+6}+C_nK^{-2(n-3)}T^{\tau n}\le CT^{-N_3}$, if first $n,N$ are large in terms of $N_3/\kappa_3$ and then $\tau$ is small. Only $\theta$ with $\lambda_\theta(\omega)\ne0$ enter $\tilde h(\rho,\omega)$. $\square$

### 10.5 Proof of Proposition 9

Fix $\kappa_3=\frac1{1000}$, a large absolute $N_3$, then $J$, then $\tau\le10^{-5}$ as in 10.4. Let $S_L=S_{j,U,L}$. Taking $C_*$ large we may assume that $X$ exceeds any given absolute constant and any given fixed power of $U$, and that $L_0$ exceeds any given fixed power of $X$.

**Density.** (a) If $P\in S_L$, $P\in\mathsf B$, $1\le\operatorname{rad}\mathsf B\le L$, then $\#(\Lambda_{j,L}\cap\mathsf B)\le U\operatorname{rad}\mathsf B$. (b) For every ball $\mathsf B$ of radius $h\ge1$: $\#(S_L\cap\mathsf B)\le CUh(1+h/L)^2$ (for $h>L$ cover $\mathsf B\cap\{L\le r<2L\}$ by $C(h/L)^3$ balls of radius $L$).

**Groups of radii.** Let $2^{n_0}=L_0$, $n_{l+1}=\lceil(1+\tau/2)n_l\rceil$. The $l$-th group $\mathcal G$ consists of the $P\in\mathcal P$ with $2^{n_l}\le r<2^{n_{l+1}}=:T$; then $T^{1-\tau}\le r<T$ on $\mathcal G$. Divide the groups into $\mathsf b$ classes according to $l$ mod $\mathsf b$, $(1+\tau/2)^{\mathsf b-1}\ge8$: if $\mathcal G$ has the upper end $T$, all radii in later groups of its class are $\ge T^8$. As $\mathsf b$ is absolute, by the Cauchy–Schwarz inequality we may treat one class.

**Step 1: comparable radii.** Let $B_J(\sqrt X,h_P)\le1$. For a dyadic cube $Q$ of side $T$ let $\mathfrak S_Q=\sum_{P\in\mathcal G\cap Q}g_P[h_P]$. We claim
$$\sum_{\ell(Q)=T}\|\mathfrak S_Q\|_2^2\le C\sum_L\sum_{\ell(\mathsf C)=X}\Big\|\sum_{P\in\mathsf C\cap S_L}g_P[h_P]\Big\|_2^2+C\sum_{P\in\Lambda_j,\ 2^{n_l}\le r<T}r^2, \tag{10.10}$$
where on the right $2^{n_l}\le L<T$. As in the proof of Proposition 8 divide the pairs $(\mathsf C,L)$ into $2\cdot4^4$ classes; in one class different pairs contain only parameters at distance $\ge2X$, and Lemma 7 applies with $D=\sqrt X$. It remains to bound
$$\sum_{P,P'\in\mathcal G,\ 2X\le|P-P'|\le4T}rr'|P-P'|^{-1}(1+\Delta)^{-N}. \tag{10.11}$$
Consider $P\in S_L$, $P'\in S_{L'}$, $L\le L'$, $R\le|P-P'|<2R$, $R$ a power of two.

*Pairs with $\Delta>R^\kappa$, $\kappa=\frac1{288}$.* If $R\le L/8$, then $r'\sim r$, and by (b) each $P$ has at most $CUR$ partners; their sum is $\le Cr^2UR^{-10}$ if $N$ is large. If $R>L/8\ge cT^{1-\tau}$, then $rr'\le r^2T^{\tau}$, and each $P$ has at most $CUR\,T^{2\tau}$ partners in each of the $\le C\log T$ sets $S_{L'}$; as $T\le CR^{1+2\tau}$ the sum is again $\le Cr^2UR^{-10}$. Summation over $R\ge X$ and $P$ gives $\le CX^{-9}\sum_{\mathcal G}r^2$.

*Pairs with $\Delta\le R^\kappa$.* Cover $\mathbb R^4$ by products $\mathsf B_1\times\mathsf B_2$ (ball of radius $4R$ times interval of length $8R$) with bounded overlap such that each pair lies in one of them. In such a product let $\mathcal Q_i=S_L\cap(\mathsf B_1\times\mathsf B_2)\cap(Y_i\times\mathcal K_{j-i})$, and $\mathcal Q_i'$ the same with $S_{L'}$. We check the hypotheses of Lemma 10; let $Y_i^\bullet\subset Y_i$, $\mathcal K_i^\bullet\subset\mathcal K_{j-i}\cap[L,2L)$ be the projections of $\mathcal Q_i$.

– *Number of indices.* Let $P=(y,r)$ belong to $\mathcal Q_i$ or $\mathcal Q_i'$ and $P'=(y',r')$ to $\mathcal Q_{i'}$ or $\mathcal Q'_{i'}$ with $i'>i$. The point $P''=(y',r)$ belongs to $\Lambda$, $w(P'')=2^{i'}2^{j-i}=2^{i'-i}w(P)$ and $|P''-P|_\infty\le8R$. $P$ is undominated and $R\ge X\ge R_0$; hence $i'-i<(8R)^{\kappa_0}$. So there are $\mathsf m\le CR^{\kappa_0}$ indices. *This is the only place where domination is used.*

– *(i).* If $R\le L/100$, pick $P_1\in\mathcal Q_i$: the ball of radius $20R\le L$ about $P_1$ contains $Y_i^\bullet\times\mathcal K_i^\bullet\subset\Lambda_{j,L}$, and (a) gives $\#Y_i^\bullet\#\mathcal K_i^\bullet\le20UR$. If $R>L/100$, cover $Y_i^\bullet$ by $C(1+R/L)^3$ balls $\mathsf B(y_1,L/2)$, $y_1\in Y_i^\bullet$, and let $(y_1,r_1)\in\mathcal Q_i$. The ball of radius $L$ about $(y_1,\frac32L)$ contains $(y_1,r_1)$ and $\mathsf B(y_1,L/2)\times[L,2L)$, so by (a) $\#(Y_i\cap\mathsf B(y_1,L/2))\cdot\#(\mathcal K_{j-i}\cap[L,2L))\le UL$. Hence $\#Y_i^\bullet\#\mathcal K_i^\bullet\le CUT^{2\tau}R$, because $R\le4T$ and $L\ge T^{1-\tau}$. So (i) holds with $W=CU$ or $W=CUT^{2\tau}$, respectively.

– *(ii).* For $(y,r)\in\mathcal Q_i$, $h\le L$: $\#(Y_i\cap\mathsf B(y,h))\le\#(\Lambda_{j,L}\cap\mathsf B((y,r),h))\le Uh$. For $L<h\le8R$ cover by balls of radius $L$ with centres in $Y_i^\bullet(r)$. So (ii) holds with the same $W$.

– *$\tilde N$.* $\#Y_i^\bullet\#\mathcal K_i^\bullet$ is at most the number of points of $\Lambda_{j,L}$ in $\mathsf B_1\times\mathsf B_2$.

By Lemma 10 these pairs contribute at most $CLL'R^{-1}\cdot R^{2\kappa_0}W^4R^{1-\kappa}\tilde N$ to (10.11). If $R\le L/100$, then $L'\le4L$, $W=CU$, and this is $\le CU^4R^{2\kappa_0-\kappa}\sum r^2$ over the points of $\Lambda_j$ in $\mathsf B_1\times\mathsf B_2$ with $r\in[L,2L)\cup[L',2L')$. If $R>L/100$, we lose in addition a factor $T^{8\tau}T^\tau\le CR^{10\tau}$, and there are at most $C(\log T)^2\le CR^\tau$ pairs $(L,L')$. As $2\kappa_0+11\tau-\kappa\le-\frac1{500}$, summation over the products, $L,L'$ and $R\ge X$ gives at most $CU^4X^{-1/500}\sum_{P\in\Lambda_j,\,2^{n_l}\le r<T}r^2$. This proves (10.10), since $X\ge U^{2000}$.

**Step 2: deletion of contacts with larger spheres.** Fix a group $\mathcal G$ with upper end $T$ and a dyadic cube $Q$ of side $T$ that meets $\mathcal G$; $P_*=(y_*,r_*)$ is its centre. The *list* of $Q$ contains one entry
$$\omega_l=\frac{y_*-y'}{|y_*-y'|},\qquad s_l=r'-|y_*-y'| \tag{10.12}$$
for every $P'=(y',r')$ in the later groups of the class with $||y_*-y'|-r'|\le20T$; $\mathsf m_Q$ is its length. For $P=(y,r)\in\mathcal G\cap Q$ let $\bar P=(y-y_*,r)$. The pair $(P,\theta)$, $\theta\in\Theta_A$, $A=T^{(1-\tau)/2}$, is *marked* if $|\theta-\omega_l|\le10/A$ and $|\pi_{\omega_l}\bar P-s_l|\le T^{1/16}$ for some $l$. Tile $\mathbb R^3$ by cubes $\mathsf q$ of side $K^2$, and let $\Omega_\theta$ be the union of all $10\mathsf q$ such that $\mathsf q$ contains $\beta_{P,\theta}$ for a marked pair $(P,\theta)$. Let $\mathcal D_Q$ be the operator of 10.4 for $Q$ and these sets, and $\tilde g_P=\mathcal D_Qg_P[h_P]=g_P[\tilde h_P]$ for $P\in\mathcal G\cap Q$. Lemma 12 applies: $r\ge T^{1-\tau}=A^2$ and $B_J(A,h_P)\le B_J(\sqrt X,h_P)\le1$. Since $\mathcal D_Q$ is a linear contraction,
$$\Big\|\sum_{P\in\mathcal G\cap Q}\tilde g_P\Big\|_2\le\|\mathfrak S_Q\|_2. \tag{10.13}$$

*Cost in $L^1$.* If $\operatorname{dist}(\beta_{P,\theta},\Omega_\theta)\le K^2$, there is a marked pair $(P_1,\theta)$, $P_1\in\mathcal G\cap Q$, with $|\beta_{P,\theta}-\beta_{P_1,\theta}|\le CK^2$, that is, $|\pi_\theta(P-P_1)|\le CK^2$ and $|(y-y_1)^\theta|\le CAK^2$. For the entry $l$ which marks $(P_1,\theta)$
$$|\pi_{\omega_l}(P-P_1)|\le|\pi_\theta(P-P_1)|+|\langle(y-y_1)^\theta,\omega_l\rangle|+|y-y_1|\,(1-\langle\omega_l,\theta\rangle)\le C\big(K^2+T/A^2\big)\le C(T^{2\kappa_3}+T^\tau),$$
hence $|\pi_{\omega_l}\bar P-s_l|\le T^{1/10}$. So $\sum_{P\in\mathcal G\cap Q}l_P$ is at most the number of pairs in Lemma 11 for $\mathcal X=\{\bar P:P\in\mathcal G\cap Q\}$; (10.3) holds by (b), because $CUT^{2\tau}\log T\le T^\eta$. By Lemmas 11 and 12(ii)
$$\sum_{P\in\mathcal G\cap Q}\|\mathcal R(g_P[h_P]-\tilde g_P)\|_1\le CT^{-\kappa_3/2}\sum_{P\in\mathcal G\cap Q}r^2+CT^2\,T^{-1/2000}\big(\#(\mathcal G\cap Q)+\mathsf m_Q\big).$$
A later sphere $P'$ is in the lists of at most $C(r'/T)^2$ cubes $Q$, because the points $y_*$ lie in an annulus of volume $\le Cr'^2T$ and $\mathcal G$ meets one layer of cubes in $r$. So $T^2\sum_Q\mathsf m_Q\le CM_j$, and $T^2\#\mathcal G\le T^{2\tau}\sum_{\mathcal G}r^2$. The total cost for $\mathcal G$ is $\le CT^{-1/4000}M_j$. The ends $T$ are distinct powers of two $\ge L_0$; so the sum over the groups is $\le CL_0^{-1/4000}M_j\le V^{-10}M_j$. This is (O1).

**Step 3: one group.** We claim
$$\Big\|\sum_{P\in\mathcal G}\tilde g_P\Big\|_2^2\le C\sum_{\ell(Q)=T}\|\mathfrak S_Q\|_2^2+C\sum_{P\in\mathcal G}r^2 . \tag{10.14}$$
Colour the cubes $Q$ by their spatial position modulo $64$; by the Cauchy–Schwarz inequality consider one colour. For $P,P'$ in different cubes of one colour $\mathsf d=|y-y'|\ge50T$, while $|r-r'|\le T$. The scalar product of $\tilde g_P,\tilde g_{P'}$ is an integral over $\xi\in\mathbb R^3$ with the phase $\langle y'-y,\xi\rangle+(r'-r)|\xi|$, whose gradient is $\ge\mathsf d/2$, and an amplitude which is $rr'$ times a function with derivatives $\le CT^{|\alpha|/2}$, $|\alpha|\le N_3$, by Lemma 12(i). So it is $\le Crr'(T^{1/2}/\mathsf d)^{40}$. By (b) there are at most $C(\mathsf d_0/T)^3T^2$ parameters $P'\in\mathcal G$ with $\mathsf d\sim\mathsf d_0$. So the sum over $P'$ is $\le Cr^2T^{\tau}T^{2-20}$. With (10.13) this proves (10.14).

**Step 4: different groups of a class.** Let $P=(y,r)\in\mathcal G\cap Q$, $\mathcal G$ with upper end $T$, and $P'=(y',r')$ in a later group of the class; $r'\ge T^8$. We show
$$\sum_{P\in\mathcal G}|\langle\tilde g_P,\tilde g_{P'}\rangle|\le CT^{-1}r'^2 . \tag{10.15}$$
Let $\mathsf d=|y-y'|$, $\Delta=|r'-r-\mathsf d|$. By Lemma 12(i) $B_{N_3}(\sqrt r,\tilde h_P)\le C$ and $B_{N_3}(\sqrt{r'},\tilde h_{P'})\le C$.

*($\alpha$) $r'/2\le\mathsf d\le2r'$.* Then
$$|\langle\tilde g_P,\tilde g_{P'}\rangle|\le Cr(1+\Delta)^{-400}\qquad\text{and}\qquad|\langle\tilde g_P,\tilde g_{P'}\rangle|\le Cr\,T^{-20}. \tag{10.16}$$
The scalar product is $rr'\iint e(\rho[r'-r-\langle y-y',\omega\rangle])\,\tilde h_P\overline{\tilde h_{P'}}\,d\rho\,d\omega$. Let $\omega_*=(y-y')/\mathsf d$ and let $\alpha\in\mathbb R^2$ be $\sqrt{\mathsf d}$ times the geodesic coordinate of $\omega$ at $\omega_*$. The phase is $\rho[r'-r-\mathsf d+\mathsf d(1-\cos(|\alpha|/\sqrt{\mathsf d}))]$, $d\omega=\mathsf d^{-1}(\cdots)d\alpha$ with a smooth density, and since $\sqrt{r'}\le\sqrt{2\mathsf d}$ all derivatives of the amplitude in $(\rho,\alpha)$ up to the order $N_3$ are bounded. Outside a small fixed cap about $\omega_*$ the gradient of the phase in $\xi=\rho\omega$ is $\ge cr'$, and $N_3$ integrations by parts give $Crr'\,r'^{-N_3/2}$, which is better than (10.16). In the cap $\mathsf d(1-\cos(|\alpha|/\sqrt{\mathsf d}))$ is between $c|\alpha|^2$ and $\frac12|\alpha|^2$, has an $\alpha$-gradient $\sim|\alpha|$ and bounded higher derivatives. So the part $|\alpha|\ge a\ge1$ (smooth cut-off) is $\le C_na^{2-n}$ after $n$ integrations by parts in $\alpha$; and for $\Delta\ge10$ and $|\alpha|\le\sqrt\Delta$ the $\rho$-derivative of the phase is $\ge\Delta/2$. With $a=\frac12\sqrt\Delta$ and $n$, $N_3$ large the first estimate follows; the factor in front is $rr'/\mathsf d\le2r$.

For the second estimate we may assume $\Delta\le T^{1/20}$. Then $|\mathsf d-r'|\le2T$, so $||y_*-y'|-r'|\le20T$ and $P'$ is in the list of $Q$; let $(\omega_l,s_l)$ be its entry. By Taylor's formula $\mathsf d=|y_*-y'|+\langle\omega_l,y-y_*\rangle+O(T^2/r')$, so
$$\pi_{\omega_l}\bar P-s_l=r+\langle\omega_l,y-y_*\rangle-r'+|y_*-y'|=r+\mathsf d-r'+O(T^2/r'),\qquad|\pi_{\omega_l}\bar P-s_l|\le T^{1/16},$$
and $|\omega_*-\omega_l|\le CT/r'$. If $|\alpha|\le2T$, then $|\omega-\omega_l|\le2T/\sqrt{\mathsf d}+CT/r'\le1/A$, because $\mathsf d\ge T^8/2$. Every $\theta$ with $\lambda_\theta(\omega)\ne0$ then satisfies $|\theta-\omega_l|\le3/A$, so $(P,\theta)$ is marked and $\mathsf B(\beta_{P,\theta},2K^2)\subset\Omega_\theta$. By Lemma 12(iii) $|\tilde h_P(\rho,\omega)|\le CT^{-N_3}$ for all these $\omega$. So the part $|\alpha|\le2T$ of the integral contributes $\le CrT^{2-N_3}$, and the part $|\alpha|\ge T$ contributes $\le CrT^{2-n}$. This proves (10.16).

*($\beta$) Other $\mathsf d$.* If $\mathsf d<r'/2$ or $\mathsf d>2r'$, the $\xi$-gradient of the phase is $\ge|r'-r-\mathsf d|\ge c(r'+\mathsf d)$ and $|\langle\tilde g_P,\tilde g_{P'}\rangle|\le Crr'(\sqrt{r'}/(r'+\mathsf d))^{40}$.

*Summation.* By (b) a cube $Q$ contains at most $T^{1+\eta}$ points of $\mathcal G$. The points with $|\mathsf d-r'|\le4T$ lie in $\le C(r'/T)^2$ cubes; by (10.16) they contribute $\le C(r'/T)^2T^{1+\eta}\,T^{1-20}$. Those with $|\mathsf d-r'|\sim2^nT\ge4T$, $r'/2\le\mathsf d\le2r'$, lie in $\le C2^n(r'/T)^2$ cubes and $\Delta\ge2^{n-1}T$; they contribute $\le C2^n(r'/T)^2T^{2+\eta}(2^{n-1}T)^{-400}$. In case ($\beta$) with $r'+\mathsf d\sim\mathsf w\ge r'$ there are $\le C(\mathsf w/T)^3$ cubes, and the sum is $\le C\sum_{\mathsf w\ge r'}(\mathsf w/T)^3T^{2+\eta}r'(\sqrt{r'}/\mathsf w)^{40}\le Cr'^{-10}$. This proves (10.15).

**End of the proof.** In one class, (10.15) and summation over the groups $\mathcal G$ preceding that of $P'$ (distinct $T\ge L_0$) and then over $P'$ show that the scalar products between different groups add up to at most $C\sum_{P'\in\mathcal P}r'^2\le CM_j$. With (10.14) and (10.10) we obtain (O2). $\square$

## 11. Checks and remarks

**Where the exponent enters.** Lemma 2: the power of $R$ is $-\frac{d-1}2+\frac1q+\frac{d-1}q=\frac dq-\frac{d-1}2$, which is $0$ exactly at $q=q_c$. Lemma 4: $\frac{d-1}2+\frac1q=\frac{d-1}{q'}$ holds exactly at $q=q_c$. In Sections 3–10 only $q>2$, $0<q'-1<1$ and the relation $\frac1{q-2}=\frac{q'-1}{2-q'}$, true for all $q>2$, are used. So the argument proves in general: *if the conclusions of Lemmas 3 and 4 hold with an exponent $p_*\in(1,2)$ in place of $p_c$, then Theorem 14, $\mathrm{Sph}(p,d)$ ($d\ge4$) and the annulus inequality ($d\ge3$) hold for $1<p<p_*$.* With $p_*=p_1$ this is [A] (no hypothesis); with $p_*=p_c$ it is the present result.

**How (RS)$_d$ is used.** Only to remove the masks (Lemma 3), at the scales $D_i$, which are fixed powers of $V$; never for the full decomposition into caps of radius $Z^{-1/2}$. The loss is $V^{\varepsilon}$, never a power of the radius.

**Sharpness and consistency.**

- *The range cannot be larger.* Let $k_n(r)=\mathbf 1_{\{1\le r\le n\}}r^{-\frac{d+1}2}e(-r)$ and $\tilde K_n(x)=k_n(|x|)$. By (1.3) the Fourier transform of $\tilde K_n$ has modulus $\ge c\log n$ on $|\xi|=1$, while $\|\tilde K_n\|_{p_c}\le C(\log n)^{1/p_c}$ and $\|\tilde K_n\|_p\le C$ for $p>p_c$. The norm of a convolution operator on $L^p$ is at least the supremum of $|\text{its symbol}|$. So the annulus inequality fails for $\chi^\vee*\tilde K_n$, $\chi(1)=1$, and $\mathrm{Sph}(p,d)$ fails for $h(y,r)=f(y)k_n(r)$ (note $\hat\psi\ne0$ on $|\xi|=1$), if $p\ge p_c$. For $p<p_c$ there is no conflict.
- *Coherent plank.* Let $\mathcal P$ be a maximal 1-separated subset of $\{|\pi_\theta P|\le c,\ |y^\theta|\le cD,\ |\langle y,\theta\rangle|\le cD^2\}+(0,r_0)$, $r_0\gg D^4$; so $N\sim D^{d+1}$, the density is $U\sim D^{d-1}$, and all waves are in phase over the cap $|\omega-\theta|\le c/D$. With $a_P=1$ the sum is $\ge cN$ on a set of measure $\sim(r_0/D)^{d-1}$, and Proposition 6 with $\lambda=cN\sim V$ gives $V^\delta Nr_0^{d-1}N^{-p_c}=V^\delta(r_0/D)^{d-1}$, because $(p_c-1)(d+1)=d-1$. So Proposition 6 is sharp up to $V^\delta$, and with an exponent $p_*>p_c$ it is false. In Proposition 5 the part over this cap has squared $L^2$ norm $\sim ND^2$ and $L^1$ norm $\sim ND^{-(d-1)}$; it has to be put into (3.3) if $D^2\gg E=\lambda^{2/(d+1)}$, that is $D^{d+1}\gg\lambda$, and then $D^{-(d-1)}\ll\lambda^{1-p_c}$, as (3.3) requires.
- *One parameter.* $\|F_P\|_p^p\sim r^{d-1}$: Theorem 14 is sharp. In Proposition 5 with $N=1$ and large $V$ no cube is heavy, so $m_1=0$, (3.3) is trivial and (3.4) is the bound for one wave.
- *Light ray.* For $N$ parameters $n(-\theta,1)$, $n\le N$, with $a_P=1$ one finds $\|\mathcal H_Q(\phi,1)\|_2^2\le CN$ for $d\ge3$ (amplitude $\min(N,|\omega-\theta|^{-2})$ on $|t|\lesssim1$ and at the other end): (3.4) holds without masks.
- *Focusing.* For $c_P=1$ on $\sim L^d$ separated parameters $(y,|y|)$, $|y|\sim L$, all waves have the same value at $0$, and $\|\sum F_P\|_p^p\ge cL^{dp}$ (if $\int\chi\ne0$) against $L^{2d-1}$ on the right: this requires $p\le2-\frac1d$, and $p_c<2-\frac1d$.
- *Lemma 2 at $q_c$.* For a cap of radius $Z^{-1/2}$ and $|t|\lesssim1$ the $q$-th powers of both sides of (2.1), without $Z^\varepsilon$, are comparable: $Z^{-\frac{q(d-1)}2}\cdot Z^{\frac{d+1}2}=Z^{-\frac{d-1}2}$. For the full sphere and $|t|\lesssim1$ the left side is $\sim(\log Z)^{1/q}$. So at least a logarithmic loss is unavoidable in the local step.

**Numerical tests** (scratch programs, not stored; not a part of the proof). All identities and inequalities between exponents in Sections 1–10 were verified in exact rational arithmetic (for $3\le d<200$ where $d$ occurs). For $d=3$, where the kernel $K_t$ is explicit, the formula $u(y,R+r)=c_-R\,(\mathcal E_\phi g(P)+O(R^{-1}))$ in the proof of Lemma 2 was tested by quadrature: the errors are $2.8\cdot10^{-3}$, $3.3\cdot10^{-4}$, $3.1\cdot10^{-5}$ for $R=2\cdot10^2,2\cdot10^3,2\cdot10^4$. The examples *range* and *light ray* were computed for $d=3,4,5$.

**What fails for $d=3$ and arbitrary coefficients.** (5.2) has no decay in $R$. [A, Section 11b] treats this case for $p<p_1$ with a variant of property O. Its Lemmas 20, 21 and Proposition 19 contain no exponent $p$ or $q$, so the replacement of Lemmas 2–4 would work there in the same way. I did not check the proofs of that section, and nothing is claimed here for $\mathrm{Sph}(p,3)$.

**Not claimed.** Theorems 2, 4, 5, 6 of the statements file; the truth of (LS)$_d$, (RS)$_d$.
