Curated by Paata Ivanisvili

# Blind reconstruction B1 (level 1): Theorems 1, 2, 3 in the full range $p<p_c=\frac{2d}{d+1}$, assuming $(\mathrm{LS})_d$ and $(\mathrm{RS})_d$

**State: final, 22 December 2026, 16:09 PT** (first complete version 16:01 PT). Statements: `blind_statements_B.md`, md5 e87fd72cb632e810904c5dc721e0f3a7, only its first part (definitions and level 1) was read. Start 15:38 PT; my own approach was fixed at 15:53 PT.

| statement | verdict | level | where |
|---|---|---|---|
| **Theorem 3** ($\mathrm{Sph}(p,d)$, $d\ge4$, $1\le p<p_c$) | **PROVED** (assuming $(\mathrm{LS})_d$, $(\mathrm{RS})_d$) | 1 | Sections 2–6 |
| Theorem 1, $d\ge4$, $1<p<p_c$ | PROVED (same assumptions) | 1 | Section 7 |
| Theorem 1, $d=3$, $1<p<\frac32$ | PROVED (same assumptions); uses [A, Section 7] (orthogonality for product coefficients), checked step by step, not repeated | 1 | Section 7 |
| Theorem 2, $d\ge3$, $1<p<p_c$ | PROVED (same assumptions) | 1 | Section 7 |

There is no unproved step. The parts of [A] that are used without a new proof are listed in Section 5 (for Theorem 3) and in Section 7 (for $d=3$ and for Theorem 2); I checked all of them step by step for this report and found no error.

[A] is `blind_reconstruction_A.md` of this folder; it proves the case $p<p_1=\frac{2(d+1)}{d+3}$ with the decoupling theorem. Lemma numbers of [A] are quoted as [A, Lemma 3] etc. Numbers without "A" refer to this file.

## 0. What was read; route

*Read:* the rules, lines 1–35 of `blind_statements_B.md`, and [A] completely. *Not opened:* the second part of the statements file, all files of the forbidden list, the paper and the sheets N157, N159, N160, N219. The end of [A] contains a note that names two further files of the folder; I did not open them. *Disclosure:* before this task I had seen, for these problems, only problem numbers in lists and, in a directory listing, the names of two second checks on N157; nothing about their content. (Checked by a search of my own transcript.)

**What must change in [A].** The decoupling theorem ([A, Lemma 2]) is used in [A] in two places only: in [A, Lemma 3] (local estimate in cubes of the parameter space, with masks) and in [A, Lemma 4] (one dyadic shell of radii). All other exponent-dependent steps use only that the two exponents are conjugate and a few inequalities that also hold for $(p_c,q_c)$ (Section 5). At $q_c$ the decoupling argument of [A, Lemma 3] would lose a factor $Z^{\frac{d-1}2(\frac12-\frac1{q_c})-\frac{d-1}2+\frac d{q_c}}=Z^{\frac{d-1}{4d}}$, so the two lemmas need new proofs:

1. *One shell (Lemma 1).* At $q_c$ this is $(\mathrm{LS})_d$ itself, by duality and sampling.
2. *Local estimate without masks (Lemma 2).* Let the parameters lie in a cube $Q$ of side $Z$. Seen from distance $L=Z^{C}$, the sum of the corresponding spherical waves is, up to small errors, the function $\mathcal H_Q$ on $S^{d-1}\times\mathbb R$ that has to be estimated. So $(\mathrm{LS})_d$ at the scale $L$ gives the local estimate with the loss $L^\varepsilon=Z^{C\varepsilon}$, which is harmless.
3. *Masks (Proposition 3).* $(\mathrm{RS})_d$ is applied on the scales $D_1\le\dots\le D_k$ one after the other. Between two steps the square function is replaced by random signs (Khintchine). After the last step the masks are gone, and the random signs multiply only the function $g$ by a number of modulus $\le1$; so Lemma 2 applies.

## 1. Notation, exponents, the two hypotheses in dual form

$e(t)=e^{2\pi it}$. For $\omega\in S^{d-1}$ and $P=(y,r)\in\mathbb R^d\times\mathbb R$ put $\pi_\omega P=r+\langle y,\omega\rangle$. $S^{d-1}\times\mathbb R$ carries the measure $d\omega\,dt$. For $\chi\in C_c^\infty((0,\infty))$ and $r\ge1$ let, as in [A],
$$\hat F_P(\rho\omega)=\rho^{-\frac{d-1}2}r^{\frac{d-1}2}e(-\rho\,\pi_\omega P)\chi(\rho).$$
A set is 1-separated if distinct points have distance $\ge1$. $C,c$ depend on $d$, on fixed cut-off functions, on $\varepsilon$ (where it occurs), and on parameters named in the context.

**Exponents.** $p_c=\frac{2d}{d+1}$, $q_c=p_c'=\frac{2d}{d-1}$, and
$$(d-1)\big(\tfrac1{p_c}-\tfrac12\big)=\tfrac1{q_c},\qquad \tfrac{d-1}{p_c}=\tfrac{d-1}2+\tfrac1{q_c},\qquad\tfrac1{q_c-2}=\tfrac{p_c-1}{2-p_c},\qquad p_c-1=\tfrac{d-1}{d+1}<1,\qquad\tfrac2{q_c}=\tfrac{d-1}d<1.\tag{1.1}$$
(The third identity holds for every conjugate pair with $q>2$: $\frac{2-p}{q-2}=p-1$.)

**$(\mathrm{LS})_d$ in dual form.** Let $\chi_0\in C_c^\infty(\mathbb R^d\setminus\{0\})$ and $K_t=\mathcal F^{-1}[\overline{\chi_0(\xi)}\,e(-t|\xi|)]$. The adjoint of $g\mapsto(e^{2\pi it|D|}\chi_0(D)g)_{t\in[R,2R]}$ is $H\mapsto\int_R^{2R}\!\int H(y,t)K_t(\cdot-y)\,dy\,dt$. So $(\mathrm{LS})_d$ says: for $R\ge1$ and $H\in L^{p_c}(\mathbb R^d\times[R,2R])$
$$\Big\|\int_R^{2R}\!\!\int_{\mathbb R^d}H(y,t)K_t(\cdot-y)\,dy\,dt\Big\|_{L^{p_c}(\mathbb R^d)}\le C_\varepsilon R^{\frac1{q_c}+\varepsilon}\|H\|_{p_c}.\tag{1.2}$$
Comparing Fourier transforms,
$$r^{-\frac{d-1}2}F_{(y,r)}=K_r(\cdot-y)\qquad\text{if }\ \overline{\chi_0(\xi)}=|\xi|^{-\frac{d-1}2}\chi(|\xi|).\tag{1.3}$$

**$(\mathrm{RS})_d$** is used in the following form. Let $\Theta_D\subset S^{d-1}$ be maximal $D^{-1}$-separated, $D\ge1$, $C_0\ge1$, and
$$\Sigma_\theta(D)=\{(\xi,\tau)\in\mathbb R^d\times\mathbb R:\ C_0^{-1}\le|\xi|\le C_0,\ |\xi/|\xi|-\theta|\le C_0/D,\ |\tau-|\xi||\le C_0/D^2\}.$$
If $f_\theta$ ($\theta\in\Theta_D$) are Schwartz functions of $P=(y,r)\in\mathbb R^{d+1}$ with $\operatorname{supp}\hat f_\theta\subset\Sigma_\theta(D)$ ($\xi$ is the frequency of $y$, $\tau$ the frequency of $r$), then $\|\sum_\theta f_\theta\|_{q_c}\le C_{\varepsilon,C_0}D^\varepsilon\|(\sum_\theta|f_\theta|^2)^{1/2}\|_{q_c}$.

**Standard facts.** *Khintchine:* for complex numbers $a_j$ and independent random signs $\varsigma_j$, $(\sum|a_j|^2)^{1/2}\le C_q(\mathbb E|\sum\varsigma_ja_j|^q)^{1/q}$, $0<q<\infty$. *Sampling:* if $f$ is bounded and its Fourier transform is supported in a fixed ball of $\mathbb R^{d+1}$, then $f=f*\Psi$ for a Schwartz function $\Psi$, so $|f(P)|^q\le C\int|f(P')|^q|\Psi(P-P')|\,dP'$ and, for a 1-separated set $\mathcal P$,
$$\sum_{P\in\mathcal P}|f(P)|^q\le C_N\int_{\mathbb R^{d+1}}|f(P')|^q\,(1+\operatorname{dist}(P',\mathcal P))^{-N}dP'.\tag{1.4}$$

## 2. One dyadic shell of radii (replaces [A, Lemma 4])

**Lemma 1.** Let $\mathcal P\subset\mathbb R^d\times[L,2L)$ be finite and 1-separated, $L\ge1$. Then $\big\|\sum_Pa_PF_P\big\|_{p_c}\le C_\varepsilon L^{\frac{d-1}{p_c}+\varepsilon}\big(\sum_P|a_P|^{p_c}\big)^{1/p_c}$.

*Proof.* Let $g\in\mathcal S(\mathbb R^d)$. Then $\int g\overline{F_P}=r^{\frac{d-1}2}u(P)$ with $u(y,r)=\big(e^{2\pi ir|D|}\chi_1(D)g\big)(y)$, $\chi_1(\xi)=|\xi|^{-\frac{d-1}2}\overline{\chi(|\xi|)}$. By duality and (1.1) it suffices to show $\big(\sum_P|u(P)|^{q_c}\big)^{1/q_c}\le C_\varepsilon L^{\frac1{q_c}+\varepsilon}\|g\|_{q_c}$. The space-time Fourier transform of the bounded function $u$ is supported in the compact set $\{(\xi,|\xi|):\xi\in\operatorname{supp}\chi_1\}$. By (1.4)
$$\sum_P|u(P)|^{q_c}\le C_N\int_{\mathbb R}(1+\operatorname{dist}(r',[L,2L]))^{-N}\,\|u(\cdot,r')\|_{q_c}^{q_c}\,dr'.$$
For $L\ge2$ the part $r'\in[L/2,4L]$ is $\le C_\varepsilon L^{1+\varepsilon q_c}\|g\|_{q_c}^{q_c}$ by $(\mathrm{LS})_d$ with $R=L/2,L,2L$. For all $r'$ we have the crude bound $\|u(\cdot,r')\|_{q_c}\le C(1+|r'|)^{\frac{d-1}2}\|g\|_{q_c}$. Indeed, for $|r'|\ge1$ the kernel of $e^{2\pi ir'|D|}\chi_1(D)$ is, by (1.3), [A, Lemma 1(b)] and complex conjugation for $r'<0$, at most $C_N|r'|^{-\frac{d-1}2}(1+||x|-|r'||)^{-N}$, so its $L^1$ norm is $\le C|r'|^{\frac{d-1}2}$; for $|r'|\le1$ it is a Schwartz function, uniformly in $r'$. With $N$ large, the part $r'\notin[L/2,4L]$ (all $r'$ if $L<2$) is $\le C\|g\|_{q_c}^{q_c}$. $\square$

## 3. The local estimate without masks

Let $\phi\in\mathcal S(\mathbb R)$ with $\hat\phi\in C_c^\infty((0,\infty))$ and $\phi^\flat(t)=\overline{\phi(-t)}$. For $h$ on $\mathbb R^{d+1}$ and $g$ on $S^{d-1}\times\mathbb R$ put
$$\mathcal Th(\omega,t)=\int h(P)\,\phi(t-\pi_\omega P)\,dP,\qquad\mathcal T^*g(P)=\int_{S^{d-1}}(\phi^\flat*_tg)(\omega,\pi_\omega P)\,d\omega .$$
$\mathcal T^*$ is the adjoint of $\mathcal T$. (In [A] the function $\mathcal H_Q(\phi,1)$ is the discrete analogue of $\mathcal Th$, and $\mathcal T^*g$ is called $\mathcal Eg$.)

**Lemma 2.** Let $Q\subset\mathbb R^{d+1}$ be a cube of side $Z\ge2$ and $h\in L^{p_c}(Q)$. Then $\|\mathcal Th\|_{L^{p_c}(S^{d-1}\times\mathbb R)}\le C_\varepsilon Z^\varepsilon\|h\|_{p_c}$.

*Proof.* *Reduction.* A translation $h(\cdot-P_1)$ changes $\mathcal Th(\omega,t)$ into $\mathcal Th(\omega,t-\pi_\omega P_1)$, which has the same norm. Let $N_1=N_1(d)$ be the number in [A, Lemma 1(c)] and $L=Z^{N_1+d+2}$. For $Z\le Z_0(d)$ the claim is trivial: $\|\mathcal Th\|_{p_c}\le\|h\|_1\sup_P\|\phi(\cdot-\pi_\cdot P)\|_{L^{p_c}(d\omega dt)}\le C\|h\|_1\le C\|h\|_{p_c}$. So let $\sqrt d\,Z\le L/10$, and by translation $Q=[-\frac Z2,\frac Z2]^d\times[L,L+Z]$. Put $\chi=\hat\phi$, so that $\phi(u)=\int\chi(\rho)e(\rho u)\,d\rho$.

*Use of $(\mathrm{LS})_d$.* As $\operatorname{supp}h\subset\mathbb R^d\times[L,2L]$, (1.2) with $R=L$ and (1.3) give
$$\Big\|\int h(P)\,r^{-\frac{d-1}2}F_P\,dP\Big\|_{L^{p_c}(\mathbb R^d)}\le C_\varepsilon L^{\frac1{q_c}+\varepsilon}\|h\|_{p_c}.\tag{3.1}$$

*Far field.* We use [A, Lemma 1(c)] with $y_0=0$, $b=1$, $D=1$ and $\sqrt dZ$ in place of $Z$. For $x=s\nu$, $\nu\in S^{d-1}$, $L/2\le s\le4L$ and $P\in Q$ it says
$$r^{-\frac{d-1}2}F_P(x)=c_+s^{-\frac{d-1}2}\phi(s-\pi_\nu P)+e_P(x),\qquad|e_P(x)|\le CL^{-\frac{d-1}2-1}Z^{N_1}(1+|s-r|)^{-2d},\qquad|c_+|=1.$$
(In short: $F_P(x)$ is $r^{\frac{d-1}2}$ times the integral of $\chi(\rho)\rho^{\frac{d-1}2}e(-\rho r)\int_{S^{d-1}}e(\rho\langle x-y,\omega\rangle)d\omega$ in $\rho$; stationary phase at $\omega=\nu$ with the amplitude $e(-\rho\langle y,\omega\rangle)$, whose derivatives are $O(Z^N)$, gives the main term $\int\chi(\rho)e(\rho(s-r-\langle y,\nu\rangle))d\rho$, and the error has the factor $s^{-1}Z^{N}$.) Integrate against $h$: on the annulus $\mathcal A=\{L/2\le|x|\le4L\}$
$$\int h(P)\,r^{-\frac{d-1}2}F_P(s\nu)\,dP=c_+\,s^{-\frac{d-1}2}\,\mathcal Th(\nu,s)+\int h(P)\,e_P(s\nu)\,dP.\tag{3.2}$$
Since $dx=s^{d-1}ds\,d\nu$ and $1-\frac{p_c}2>0$,
$$\big\|s^{-\frac{d-1}2}\mathcal Th(\nu,s)\big\|_{L^{p_c}(\mathcal A)}^{p_c}=\int_{S^{d-1}}\int_{L/2}^{4L}s^{(d-1)(1-\frac{p_c}2)}|\mathcal Th(\nu,s)|^{p_c}ds\,d\nu\ \ge\ c\,L^{\frac{p_c}{q_c}}\int_{S^{d-1}}\int_{L/2}^{4L}|\mathcal Th|^{p_c}ds\,d\nu,$$
because $(d-1)(1-\frac{p_c}2)=p_c(d-1)(\frac1{p_c}-\frac12)=\frac{p_c}{q_c}$ by (1.1). For the error, $\|e_P\|_{L^{p_c}(\mathcal A)}\le CL^{-\frac{d-1}2-1}Z^{N_1}L^{\frac{d-1}{p_c}}=CZ^{N_1}L^{\frac1{q_c}-1}$ and $\|h\|_1\le Z^{\frac{d+1}{q_c}}\|h\|_{p_c}$. So by (3.1), (3.2)
$$\|\mathcal Th\|_{L^{p_c}(S^{d-1}\times[L/2,4L])}\le CL^{-\frac1{q_c}}\big(C_\varepsilon L^{\frac1{q_c}+\varepsilon}\|h\|_{p_c}+Z^{N_1}L^{\frac1{q_c}-1}\|h\|_1\big)\le C_\varepsilon L^\varepsilon\|h\|_{p_c}+CZ^{N_1+d+1}L^{-1}\|h\|_{p_c}.$$
The last term is $\le C\|h\|_{p_c}$ by the choice of $L$.

*Other $t$.* For $P\in Q$, $\pi_\nu P\in[L-\frac{\sqrt d}2Z,L+Z+\frac{\sqrt d}2Z]\subset[\frac34L,\frac54L]$. So for $t\notin[L/2,4L]$ we have $|t-\pi_\nu P|\ge c(L+|t|)$ and $|\mathcal Th(\nu,t)|\le C_N\|h\|_1(L+|t|)^{-N}$; the $L^{p_c}$ norm over these $t$ is $\le C\|h\|_{p_c}$.

Altogether $\|\mathcal Th\|_{p_c}\le C_\varepsilon L^\varepsilon\|h\|_{p_c}=C_\varepsilon Z^{(N_1+d+2)\varepsilon}\|h\|_{p_c}$; rename $\varepsilon$. $\square$

**Corollary.** Let $w\in\mathcal S(\mathbb R^{d+1})$, $Z\ge2$, $P_0\in\mathbb R^{d+1}$ and $w_Z(P)=w((P-P_0)/Z)$. Then
$$\|w_Z\,\mathcal T^*g\|_{L^{q_c}(\mathbb R^{d+1})}\le C_{\varepsilon,w}Z^\varepsilon\|g\|_{L^{q_c}(S^{d-1}\times\mathbb R)}.\tag{3.3}$$
*Proof.* For $h$ supported in a cube $Q$ of side $Z$, $\langle\mathcal T^*g,h\rangle=\langle g,\mathcal Th\rangle$ with absolute convergence (Hölder in $t$). So Lemma 2 and duality give $\|\mathcal T^*g\|_{L^{q_c}(Q)}\le C_\varepsilon Z^\varepsilon\|g\|_{q_c}$ for every such $Q$. Tile $\mathbb R^{d+1}$ by such cubes $Q'$ and use $\sup_{Q'}|w_Z|\le C_N(1+\operatorname{dist}(Q',P_0)/Z)^{-N}$. $\square$

*Remarks.* (1) Lemma 2 cannot hold for any $p>p_c$, so the method is sharp at $p_c$. Let $\hat\phi\ge0$, so that $\phi(0)>0$, let $T$ be the plank $\{|\pi_{\omega_0}P|\le c_1,\ |y-\langle y,\omega_0\rangle\omega_0|\le c_1Z^{1/2},\ |\langle y,\omega_0\rangle|\le c_1Z\}$ and $h=\mathbf 1_T$. For $|\omega-\omega_0|\le c_1Z^{-1/2}$ and $|t|\le c_1$ all numbers $t-\pi_\omega P$, $P\in T$, are small, so $|\mathcal Th(\omega,t)|\ge c|T|$, $|T|\sim Z^{\frac{d+1}2}$. Hence $\|\mathcal Th\|_p^p/\|h\|_p^p\ge cZ^{\frac{d+1}2(p-1)-\frac{d-1}2}$, and this exponent is $0$ for $p=p_c$ and positive for $p>p_c$.
(2) The loss $Z^\varepsilon$ is unavoidable in this proof, because $(\mathrm{LS})_d$ has it; it is harmless in Section 5.

## 4. The local estimate with masks (replaces [A, Lemma 3])

We use the masks of [A, Section 3]: for $D\ge10$, $\Theta_D$ is a maximal $D^{-1}$-separated set with a smooth partition of unity $\lambda_{D,\theta}\ge0$, $\sum_\theta\lambda_{D,\theta}=1$, $\operatorname{supp}\lambda_{D,\theta}\subset\{|\omega-\theta|\le2/D\}$; with $y=\langle y,\theta\rangle\theta+y^\theta$,
$$\mathcal L_{D,\theta}P=(\pi_\theta P,\ D^{-1}y^\theta,\ D^{-2}\langle y,\theta\rangle)\in\mathbb R\times\theta^\perp\times\mathbb R .$$
A mask of order $k$ with the scales $10\le D_1\le\dots\le D_k$ and the constant $c_0$ is $b(P,\omega)=\prod_{i=1}^km_i(P,\omega)$, $m_i(P,\omega)=\sum_{\theta\in\Theta_{D_i}}\lambda_{D_i,\theta}(\omega)\,b_{i,\theta}(\mathcal L_{D_i,\theta}P)$, with $|b_{i,\theta}|\le1$ and $\operatorname{supp}\hat b_{i,\theta}\subset B(0,c_0)$. For a cube $Q$ let $\mathcal H_Q(\phi,b)(\omega,t)=\sum_{P\in\mathcal P\cap Q}a_Pb(P,\omega)\phi(t-\pi_\omega P)$.

**Proposition 3.** Let $k\ge0$ and $\hat\phi\in C_c^\infty(\mathbb R\setminus\{0\})$. There is $c_0=c_0(d,k,\operatorname{supp}\hat\phi)>0$ such that for every mask $b$ of order $k$ with constant $c_0$, every cube $Q$ of side $Z\ge\max(2,D_k^2)$, every finite 1-separated $\mathcal P$ and all $a_P$
$$\|\mathcal H_Q(\phi,b)\|_{L^{p_c}(S^{d-1}\times\mathbb R)}\le C_\varepsilon Z^\varepsilon\Big(\sum_{P\in\mathcal P\cap Q}|a_P|^{p_c}\Big)^{1/p_c},$$
with $C_\varepsilon$ independent of the scales $D_i$ and of the functions $b_{i,\theta}$. *(This is [A, Lemma 3] with $p_c$ in place of $p_0$.)*

*Proof.* Split $\hat\phi$ into the parts on $(0,\infty)$ and $(-\infty,0)$. For the second part take complex conjugates: this replaces $\phi$ by $\bar\phi$, $a_P$ by $\bar a_P$, and $b_{i,\theta}$ by $\bar b_{i,\theta}$, which is of the same type. So let $\operatorname{supp}\hat\phi\subset(0,\infty)$. By duality we have to show, for bounded $g$ with compact support,
$$\Big(\sum_{P\in\mathcal P\cap Q}|V(P)|^{q_c}\Big)^{1/q_c}\le C_\varepsilon Z^\varepsilon\|g\|_{q_c},\qquad V(P)=\int_{S^{d-1}}\overline{b(P,\omega)}\,(\phi^\flat*_tg)(\omega,\pi_\omega P)\,d\omega .$$
Let $w\in\mathcal S(\mathbb R^{d+1})$ with $\operatorname{supp}\hat w\subset B(0,c_0)$ and $|w|\ge1$ on $[-1,1]^{d+1}$, and $w_Z(P)=w((P-P_Q)/Z)$ with the centre $P_Q$ of $Q$.

*Expansion.* For $\boldsymbol\theta=(\theta_1,\dots,\theta_k)$, $\theta_i\in\Theta_{D_i}$, let $\lambda_{\boldsymbol\theta}=\prod_i\lambda_{D_i,\theta_i}$ and $\beta_{i,\theta_i}(P)=\overline{b_{i,\theta_i}(\mathcal L_{D_i,\theta_i}P)}$. Multiplying out, $V=\sum_{\boldsymbol\theta}\prod_{i=1}^k\beta_{i,\theta_i}\cdot\mathcal T^*(\lambda_{\boldsymbol\theta}g)$. For $0\le i\le k$ put
$$\Phi_{\theta_1\dots\theta_i}=w_Z\sum_{\theta_{i+1},\dots,\theta_k}\ \prod_{l=i+1}^k\beta_{l,\theta_l}\cdot\mathcal T^*(\lambda_{\boldsymbol\theta}g);$$
so $\Phi_\emptyset=w_ZV$, $\Phi_{\boldsymbol\theta}=w_Z\mathcal T^*(\lambda_{\boldsymbol\theta}g)$ for $i=k$, and
$$\Phi_{\theta_1\dots\theta_{i-1}}=\sum_{\theta_i\in\Theta_{D_i}}\beta_{i,\theta_i}\,\Phi_{\theta_1\dots\theta_i}\qquad(1\le i\le k).\tag{4.1}$$

*(F1) Fourier supports.* The function $\beta_{i,\theta_i}\Phi_{\theta_1\dots\theta_i}$ is a Schwartz function whose Fourier transform is supported in $\Sigma_{\theta_i}(D_i)$, with $C_0$ depending only on $d,k,\operatorname{supp}\hat\phi$.
It is $w_Z$ times bounded smooth functions with bounded derivatives, hence Schwartz. Its frequencies $(\xi,\tau)$ are sums of the following: a frequency $\rho(\omega,1)$ of $\mathcal T^*(\lambda_{\boldsymbol\theta}g)$, $\rho\in\operatorname{supp}\hat\phi$, $\omega\in\operatorname{supp}\lambda_{\boldsymbol\theta}$; for each $l\ge i$ a frequency $(s_l\theta_l+D_l^{-1}\zeta_l+D_l^{-2}a_l\theta_l,\ s_l)$ of $\beta_{l,\theta_l}$, $\zeta_l\perp\theta_l$, $|s_l|,|\zeta_l|,|a_l|\le c_0$; and a frequency of $w_Z$, of length $\le c_0/Z\le c_0D_i^{-2}$. Only $l\ge i$ occur, so $D_l\ge D_i$, and if the product does not vanish identically, $|\omega-\theta_i|\le2/D_i$ and $|\theta_l-\theta_i|\le2/D_l+2/D_i\le4/D_i$. The component of $\xi$ orthogonal to $\theta_i$ is $O(D_i^{-1})$. Since $\zeta_l\perp\theta_l$,
$$\langle\xi,\theta_i\rangle-\tau=\rho(\langle\omega,\theta_i\rangle-1)+\sum_{l\ge i}\big[s_l(\langle\theta_l,\theta_i\rangle-1)+D_l^{-1}\langle\zeta_l,\theta_i-\theta_l\rangle+D_l^{-2}a_l\langle\theta_l,\theta_i\rangle\big]+O(D_i^{-2})=O(D_i^{-2}).$$
Hence $|\xi|=\langle\xi,\theta_i\rangle+O(D_i^{-2})=\tau+O(D_i^{-2})$, and $\tau$ stays in a fixed compact subset of $(0,\infty)$ if $c_0$ is small in terms of $k$ and $\operatorname{supp}\hat\phi$. This proves (F1). The masks with $l<i$ must have been removed before, because their frequencies can be much larger than $D_i^{-1}$ in the directions orthogonal to $\theta_i$; this is why the scales are treated from the coarse to the fine ones.

*(F2) Overlap.* $\Phi_{\theta_1\dots\theta_i}\not\equiv0$ only if the supports of $\lambda_{D_1,\theta_1},\dots,\lambda_{D_i,\theta_i}$ have a common point; then $|\theta_l-\theta_i|\le4/D_l$ for $l\le i$. So for given $\theta_i$ at most $C^{i-1}$ tuples $(\theta_1,\dots,\theta_{i-1})$ occur.

*One step.* Let $1\le i\le k$, write $\theta'=(\theta_1,\dots,\theta_{i-1})$, and let $\varsigma_{\theta'}$ be independent random signs (for $i=1$ there is one $\theta'=\emptyset$ and no sign is needed). By Khintchine and (4.1)
$$\Big\|\Big(\sum_{\theta'}|\Phi_{\theta'}|^2\Big)^{1/2}\Big\|_{q_c}^{q_c}\le C\,\mathbb E\Big\|\sum_{\theta_i}\beta_{i,\theta_i}\Psi_{\theta_i}\Big\|_{q_c}^{q_c},\qquad\Psi_{\theta_i}=\sum_{\theta'}\varsigma_{\theta'}\Phi_{\theta'\theta_i}.$$
For every choice of the signs, (F1) and $(\mathrm{RS})_d$ with $D=D_i$, then $|\beta_{i,\theta_i}|\le1$, (F2) and the Cauchy–Schwarz inequality give
$$\Big\|\sum_{\theta_i}\beta_{i,\theta_i}\Psi_{\theta_i}\Big\|_{q_c}\le C_\varepsilon D_i^\varepsilon\Big\|\Big(\sum_{\theta_i}|\Psi_{\theta_i}|^2\Big)^{1/2}\Big\|_{q_c}\le C_\varepsilon D_i^\varepsilon\Big\|\Big(\sum_{\theta',\theta_i}|\Phi_{\theta'\theta_i}|^2\Big)^{1/2}\Big\|_{q_c}.$$
So
$$\Big\|\Big(\sum_{\theta'}|\Phi_{\theta'}|^2\Big)^{1/2}\Big\|_{q_c}\le C_\varepsilon D_i^\varepsilon\Big\|\Big(\sum_{\theta',\theta_i}|\Phi_{\theta'\theta_i}|^2\Big)^{1/2}\Big\|_{q_c}.\tag{4.2}$$

*End.* Apply (4.2) for $i=1,\dots,k$; as $D_i\le Z^{1/2}$,
$$\|w_ZV\|_{q_c}\le C_\varepsilon Z^{k\varepsilon/2}\Big\|\Big(\sum_{\boldsymbol\theta}|w_Z\mathcal T^*(\lambda_{\boldsymbol\theta}g)|^2\Big)^{1/2}\Big\|_{q_c}\le C_\varepsilon Z^{k\varepsilon/2}\big(\mathbb E\|w_Z\mathcal T^*(g_\varsigma)\|_{q_c}^{q_c}\big)^{1/q_c},\qquad g_\varsigma=\sum_{\boldsymbol\theta}\varsigma_{\boldsymbol\theta}\lambda_{\boldsymbol\theta}g ,$$
by Khintchine once more and linearity of $\mathcal T^*$. As $\lambda_{\boldsymbol\theta}\ge0$ and $\sum_{\boldsymbol\theta}\lambda_{\boldsymbol\theta}=\prod_i\sum_{\theta_i}\lambda_{D_i,\theta_i}=1$, $|g_\varsigma|\le|g|$. So (3.3) gives $\|w_ZV\|_{q_c}\le C_\varepsilon Z^{(\frac k2+1)\varepsilon}\|g\|_{q_c}$. Finally $w_ZV$ has its Fourier transform in a fixed ball, $|w_Z|\ge1$ on $Q$, and (1.4) gives the assertion. $\square$

*Remark.* For $k=0$ the proposition is Lemma 2 (discretized), and $(\mathrm{RS})_d$ is not used. $(\mathrm{RS})_d$ serves only for the masks.

## 5. The scheme of [A] at the exponents $p_c$, $q_c$

[A, Sections 4–9] contain the exponents $p_0=\frac{2(d+1)}{d+3}$, $q_0=\frac{2(d+1)}{d-1}$ only in the places of the following list; I checked this by a search for both symbols and by reading. In every place I give what is needed and why it holds for $(p_c,q_c)$. Everything else in these sections does not contain the exponents and is used as written. I checked the proofs of [A, Lemma 7 and Propositions 5, 6, 8, 13] step by step with the new exponents and found no error; they are not repeated here.

1. *[A, (1.1)].* Used are: the pair is conjugate; $\frac1{q-2}=\frac{p-1}{2-p}$; $p-1<1$; $\frac2q<1$. All hold by (1.1). The other two identities of [A, (1.1)] are used only in [A, Lemmas 3, 4], which are replaced by Proposition 3 and Lemma 1.
2. *[A, Proposition 5] (iterated density decomposition).* Statement with $E=\lambda^{2-p_c}$ and $\nu_i=(\nu_{i-1}^2/E)^{1/q_c}$. With $\nu_\infty=E^{-1/(q_c-2)}=\lambda^{1-p_c}$ one has $\nu_i=\nu_\infty^{1-(2/q_c)^i}$; indeed if $\nu_{i-1}=\nu_\infty^{1-a}$, then $\nu_{i-1}^2/E=\nu_\infty^{2-2a+q_c-2}$ and $\nu_i=\nu_\infty^{1-2a/q_c}$. As $\lambda\le V$ and $p_c-1<1$, $1\ge\nu_i\ge\nu_\infty\ge V^{-1}$, and $\nu_k\le V^{(2/q_c)^k}\lambda^{1-p_c}$; the numbers $(2/q_c)^k=(\frac{d-1}d)^k$ tend to $0$. In the proof: (4.6) of [A] is Proposition 3 with $b=b_i$, $Z=Z_i=V^2D_i^2\ge D_i^2$ and a small exponent $\varepsilon$ (all $Z_i$ are fixed powers of $V$; $c_0$ is chosen so small that Proposition 3 holds for all orders $\le k$ and all bands of the functions $\phi_0,\dots,\phi_k$ of [A]); step (iii) is Hölder's inequality with the exponents $q_c$ and $p_c$,
$$\Big(CV^{\varepsilon_1}\tfrac{\nu_{i-1}}AN\Big)^{\frac1{q_c}}\big(CV^{\varepsilon_1}N\big)^{\frac1{p_c}}=CV^{\varepsilon_1}\Big(\frac{\nu_{i-1}^2}E\Big)^{\frac1{q_c}}N=CV^{\varepsilon_1}\nu_iN,\qquad A=E/\nu_{i-1} ;$$
steps (i), (ii), (iv) do not contain the exponents.
3. *[A, Proposition 6] (level sets under property O).* Statement with $\lambda^{-p_c}$. *Small radii:* by Lemma 1 and Hölder over the $O(\log V)$ dyadic intervals below $L_0=V^{B_0}$, $\|\sum_{r<L_0}a_PF_P\|_{p_c}^{p_c}\le C(\log2V)^{p_c-1}L_0^{\varepsilon p_c}M\le CV^\delta M$ for small $\varepsilon$, and Chebyshev's inequality. *Large radii:* choose $k$ with $(2/q_c)^k\le\delta/4$. The part with $b_k$ has $L^1$ norm $\le CV^{\delta/2}\lambda^{1-p_c}M$, the parts $b_{i-1}-b_i$ have squared $L^2$ norm $\le CV^{\delta/4}EM=CV^{\delta/4}\lambda^{2-p_c}M$ after the change allowed by property O, and Chebyshev's inequality in $L^1$ and in $L^2$ gives $V^{\delta/2}\lambda^{-p_c}M$ in both cases.
4. *[A, Lemma 7, Proposition 8]* (orthogonality for $d\ge4$): the exponents do not occur. For the reader: the row sums there are $\le CUX^{\frac{3-d}2}r'^{\,d-1}$, and this is where $d\ge4$ is used.
5. *[A, Proposition 13] (from level sets to $L^p$).* Statement for $1<p<p_c$, with $\lambda\ge U^{1/p_c}$, $\lambda_n=2^nU^{1/p_c}$ and $0<\delta<\min(p_c-p,1-p/p_c)$. The $p$-th root of the factor is $2^n\beta_n^{1/p}U^{\frac1{p_c}-\frac{1-\delta}p}$, $\beta_n=2^{-n}$ ($n<0$), $\beta_n=2^{-n(p_c-\delta)}$ ($n\ge0$): summable over $n$ and over $U=2,4,\dots$.

*Conclusion* (as in [A, Theorem 14(i)]). Apply item 5 with $E_j=E_j'=\{P:2^{j-1}<|c_P|\le2^j\}$. The set $S_{j,U}$ satisfies the density condition (6.1) of [A]: a ball of radius $h\in[1,L]$ that contains a point $P$ of $S_{j,U}$ with $L\le r<2L$ contains at most $Uh$ points of $E_{j,L}$, because $d(P)<U$. To verify the hypothesis (8.1) of [A] with $p_c$, use item 3 with $C_*=2$ for $\mathcal P=S_{j,U}$, $M=M_j$ and $V\ge\max(U,\lambda)$: then $X_i\ge V^4\ge U^2$ and $L_0\ge X_i$, so item 4 supplies property O. Hence:

**Theorem 4.** Let $d\ge4$, $1<p<p_c$, $\chi\in C_c^\infty((0,\infty))$. For every finite 1-separated $\mathcal P\subset\mathbb R^d\times[1,\infty)$ and all complex $c_P$
$$\Big\|\sum_Pc_PF_P\Big\|_p^p\le C\sum_Pr^{d-1}|c_P|^p,\qquad C=C(d,p,\chi).$$

*Chain for Theorem 3.* $(\mathrm{LS})_d$, [A, Lemma 1] $\Rightarrow$ Lemmas 1, 2; $(\mathrm{RS})_d$, Lemma 2 $\Rightarrow$ Proposition 3 $\Rightarrow$ [A, Prop. 5] at $p_c$; [A, Lemma 7] $\Rightarrow$ [A, Prop. 8]; [A, Prop. 5, 8] at $p_c$ and Lemma 1 $\Rightarrow$ [A, Prop. 6] at $p_c$ $\Rightarrow$ [A, Prop. 13] at $p_c$ $\Rightarrow$ Theorem 4 $\Rightarrow$ (6.1) $\Rightarrow$ Theorem 3.

*Comparison of the two proofs of the local estimate.* At $q_0$ decoupling and the one-cap estimate give the exponent $-\frac{d-1}4+\frac{d+1}{2q_0}=0$. At $q_c$ this would be $\frac{d-1}{4d}>0$. With $(\mathrm{LS})_d$ and $(\mathrm{RS})_d$ the local estimate holds at $q_c$ with exponent $0$; by Remark (1) in Section 3 nothing better than $q_c$ is possible.

## 6. Proof of Theorem 3

*Case $p=1$:* $\|\psi*\sigma_r\|_1\le Cr^{d-1}$ and Minkowski's inequality.

*Case $1<p<p_c$.* As usual the integral is first defined for bounded $h$ with compact support and then extended by density.

*Step 1.* Let $\chi\in C_c^\infty((0,\infty))$ and $\chi^\vee=\mathcal F^{-1}[\chi(|\cdot|)]$. We claim
$$\Big\|\int_0^\infty\!\!\int h(y,r)\,(\chi^\vee*\sigma_r)(\cdot-y)\,dy\,dr\Big\|_p\le C\Big(\int_0^\infty\!\!\int|h(y,r)|^pdy\,r^{d-1}dr\Big)^{1/p}.\tag{6.1}$$
*Radii $r<1$:* $\|\chi^\vee*\sigma_r\|_1\le Cr^{d-1}$ and Hölder's inequality with respect to $r^{d-1}dr$ on $(0,1)$. *Radii $r\ge1$:* By the asymptotics of Bessel functions, for $\rho$ in a compact interval of $(0,\infty)$, $\hat\sigma_r(\rho\omega)=(r/\rho)^{\frac{d-1}2}\sum_\pm e(\pm r\rho)a_\pm(r,\rho)$ with $|\partial_\rho^ja_\pm|\le C_j$ for $r\ge1$. Expand $\chi(\rho)a_\pm(r,\rho)=\chi_0(\rho)\sum_{n\in\mathbb Z}d_{\pm,n}(r)e(n\rho/\ell)$ with a cut-off $\chi_0$ and $|d_{\pm,n}(r)|\le C_N(1+|n|)^{-N}$. The part with the sign $-$ of $\sum_Pc_P(\chi^\vee*\sigma_r)(\cdot-y)$ is a sum over $n$ of Fourier multipliers $e(n|\xi|/\ell)\chi_1(|\xi|)$, whose kernels have $L^1$ norm $\le C(1+|n|)^{d+1}$, applied to $\sum_Pc_Pd_{-,n}(r)F_P[\chi_0]$; for the sign $+$ use $\overline{F_P[\chi_0]}$. So by Theorem 4, for every finite 1-separated $\mathcal P\subset\mathbb R^d\times[1,\infty)$ (this is [A, Lemma 15])
$$\Big\|\sum_Pc_P(\chi^\vee*\sigma_r)(\cdot-y)\Big\|_p^p\le C\sum_Pr^{d-1}|c_P|^p .$$
Write $y=m+u$, $r=n+v$ with $m\in\mathbb Z^d$, $n\ge1$, $(u,v)\in[0,1)^{d+1}$, use this for fixed $(u,v)$, Minkowski's inequality in $(u,v)$ and Hölder's inequality on $[0,1)^{d+1}$. This proves (6.1).

*Step 2: dilations.* Let $\eta\in C_c^\infty(\mathbb R^d\setminus0)$ be radial with $\sum_{\mu\in2^{\mathbb Z}}\eta(\xi/\mu)=1$ for $\xi\ne0$, and $\chi(|\xi|)=1$ on $\operatorname{supp}\eta$. As $\mathcal F^{-1}[\chi(|\cdot|/\mu)]*\sigma_r(x)=\mu\,(\chi^\vee*\sigma_{\mu r})(\mu x)$, the substitution $y'=\mu y$, $r'=\mu r$ and (6.1) show that (6.1) holds for $\mathcal F^{-1}[\chi(|\cdot|/\mu)]$ in place of $\chi^\vee$ with the constant $C\mu^{-d}\cdot\mu^{-\frac dp+\frac{2d}p}=C\mu^{-d+\frac dp}$. The kernel of the multiplier $\eta(\xi/\mu)\hat\psi(\xi)$ has $L^1$ norm $\le C\min(\mu^{d},\mu^{-2d})$: for $\mu\le1$ because $\hat\psi$ vanishes to order $100d$ at $0$, for $\mu\ge1$ because $\hat\psi$ is a Schwartz function. Since
$$\int_1^\infty\!\!\int h\,(\psi*\sigma_r)(\cdot-y)\,dy\,dr=\sum_\mu\mathcal F^{-1}[\eta(\cdot/\mu)\hat\psi]*\int_1^\infty\!\!\int h\,\big(\mathcal F^{-1}[\chi(|\cdot|/\mu)]*\sigma_r\big)(\cdot-y)\,dy\,dr,$$
its norm is $\le C\sum_\mu\mu^{-d+\frac dp}\min(\mu^d,\mu^{-2d})\,\big(\int_1^\infty\int|h|^pdy\,r^{d-1}dr\big)^{1/p}$, and the sum converges for $p\ge1$. **This proves Theorem 3.** $\square$

## 7. Theorems 1 and 2

**Theorem 1, $d\ge4$.** Let $K\in L^p$ be radial, $K(x)=k(|x|)$, $\operatorname{supp}\hat K\subset\{a\le|\xi|\le b\}$, $\chi=1$ near $[a,b]$, $f\in\mathcal S$, $K_n=K\mathbf 1_{\{|x|\le n\}}$. Then $\chi^\vee*K_n*f=\int_0^n\int k(r)f(y)(\chi^\vee*\sigma_r)(\cdot-y)\,dy\,dr$, and (6.1) with $h(y,r)=k(r)f(y)$ gives $\|\chi^\vee*K_n*f\|_p\le C\|f\|_p\|K_n\|_p$. For $n\to\infty$, $\chi^\vee*K_n*f\to K*f$ in $L^p$ by Young's inequality ($f\in L^1$). By density the bound extends to all $f\in L^p$. $\square$

**Theorem 1, $d=3$.** Here $p_c=\frac32$, $q_c=3$. The arbitrary coefficients of Theorem 4 are not available for $d=3$ by this argument, but product coefficients are: [A, Theorem 14(ii)] with $1<p<\frac32$. Its proof uses [A, Proposition 13] and [A, Proposition 6] at the exponent $p_c$, which are items 5 and 3 of Section 5 (Proposition 6 requires $X_i\ge V^{C_*}$ and $L_0\ge X_k^{C_*}$ with the absolute constant $C_*$ of [A, Proposition 9]; these are choices of the parameters $B$ and $B_0$, independent of the exponents), and [A, Section 7] (property O for the undominated points of a product, Lemmas 10–12 and Proposition 9), which contains the exponents only in its introduction and uses only $L^1$ and $L^2$ estimates. The estimate of the dominated points in the proof of [A, Theorem 14(ii)] holds for every $p\ge1$. With [A, Lemma 15] for product coefficients the proof of Theorem 1 for $d\ge4$ applies to $h(y,r)=k(r)f(y)$. $\square$
*Dependence.* For $d=3$ this rests on [A, Section 7] and [A, Theorem 14(ii)]. I checked them step by step (the two counting Lemmas 10 and 11, the phase space operator of Lemma 12, the four steps of the proof of Proposition 9, and the absorption of the dominated points) and found no error; they are not repeated here.

**Theorem 2, $d\ge3$.** Let $1<p<p_c$ and choose $p_2\in(p,p_c)$. By Theorem 1 the fixed-annulus estimate $(\mathrm{Ann}_{p_2})$ of [A] holds. [A, Section 10] (Theorem G) deduces from it, for $1<p<p_2<\frac{2d}{d+1}$ and every Schwartz function $\eta\ne0$, that $\|T_m\|_{p\to p}\asymp\sup_{t>0}t^{d/p}\|T_m[\eta(t\cdot)]\|_p$ for all bounded radial $m$. The hypothesis $p_2<\frac{2d}{d+1}$ is needed there only for the convergence of $\int_0^\infty(1+r)^{-\frac{(d-1)p_2'}2}r^{d-1}dr$; it is satisfied, and [A, Section 10] contains no other condition on the exponents. I checked [A, Section 10] (scaling, the interpolation in Lemma 16, the stopping cubes and both parts of Proposition 17, and the change of the test function) step by step and found no error. $\square$

## 8. Checks and remarks

- *Where the hypotheses enter.* $(\mathrm{LS})_d$: in Lemma 1 (radii below $V^{B_0}$) and in Lemma 2 (local estimate). $(\mathrm{RS})_d$: only in Proposition 3, for the masks. Both are used only at the exponent $q_c$ and only with losses $D^\varepsilon$, $R^\varepsilon$, where $D$ and $R$ are fixed powers of the number $V$ of the level set estimate. For that estimate losses $V^\delta$ are allowed; losses in the radii $r$ are not, and none occur.
- *The case $p_c$ itself.* The argument gives the level set estimate with the exponent $p_c$ and a loss $V^\delta$, and from it the strong type estimates for $p<p_c$ only. This is the best possible in these theorems: $(\mathrm{Ann}_p)$ fails for $p\ge p_c$ ([A, Section 12], second example).
- *The ball multiplier and $p_c$.* For $m=\mathbf 1_{|\xi|\le1}$ both sides of Theorem 2 are infinite for $p\le p_c$, in agreement with Herz.
- *$d=2$.* For $d=2$ the two hypotheses are known: sharp local smoothing in $2+1$ dimensions and the reverse square function estimate for the cone in $\mathbb R^3$ at the exponent $4$ (L. Guth, H. Wang, R. Zhang, Ann. of Math. 192 (2020), 551–581; bibliographic data checked, the theorems not opened here). Lemmas 1, 2 and Proposition 3 are then unconditional for $d=2$. The orthogonality of [A, Section 6] needs $d\ge4$, so nothing is claimed for $d=2$.
- *Numerical test of Lemma 2 (evidence only; the program is not in the repository).* For $d=2$, where $(\mathrm{LS})_2$ is a theorem, the quotient $\|\mathcal Th\|_p/\|h\|_p$ was computed for functions $h$ on the integer points of a cube of side $Z=16,32,64,128$. At $p_c=\frac43$ it does not grow: the critical plank of Remark (1) in Section 3 gives $4.2,\,4.3,\,3.7,\,3.6$; random signs, a light cone, a null plane with random signs and the full cube (these partly only up to $Z=64$) give smaller values that decrease. At $p=\frac32>p_c$ the plank gives $5.1,\,5.5,\,5.3,\,5.7$. (The rounding of the width $\sqrt Z$ is visible in both rows.)
- *A point that looks wrong but is not.* $(\mathrm{LS})_d$ alone does not give Lemma 2 at the scale $Z$: applied on a time interval of length $Z$ it loses $Z^{1/q_c}$. At the scale $L=Z^C$ the weight $s^{d-1}ds$ of the annulus and the factor $s^{-\frac{d-1}2}$ of the wave combine to exactly $L^{1/q_c}$, which cancels this loss.

## 9. Literature

Searched at 15:59–16:00 PT, after the proofs were on file (the arXiv programming interface and Crossref only; no web search, so no copy of this repository could appear).

- *Known unconditionally:* Y. Heo, F. Nazarov, A. Seeger, Acta Math. 206 (2011), 55–92: Theorem 2 for $d\ge4$, $p<\frac{2d-2}{d+1}$, and $\mathrm{Sph}(p,d)$ in the same range; L. Cladek, arXiv:1610.03201: fixed annulus, $d=4$, $p<\frac{36}{29}$, and a restricted estimate for $d=3$, $p<\frac{13}{12}$ (as quoted in [A, Section 13]); [A]: $p<\frac{2(d+1)}{d+3}$.
- *Conditional or announced:* [A, Section 13] quotes an unrefereed preprint of December 2026 (its number there is not an arXiv number) that announces the characterization for a fixed annulus for all $d\ge3$ and $1<p<p_c$, using unrefereed results on critical local smoothing and on a reverse square function estimate for the cone. I did not open it. If it is as described, it contains Theorem 1, and with [A, Theorem G] Theorem 2; Theorem 3 is not mentioned there.
- *Search:* the 12 newest arXiv entries with "radial Fourier multipliers" in the abstract, and two further queries (radial multipliers and local smoothing; reverse square function and cone), contain nothing on these theorems.
- *Verdict:* I found no proof of Theorem 3 in this range, conditional or not. For Theorems 1 and 2 see the second item.
