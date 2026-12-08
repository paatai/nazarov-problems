STATUS (2026-12-08, blind reconstructor B, level 1, v2 — proofs complete, numerics done): W1 VALID · W2 VALID · W3 VALID (diagonal consequence of W2) · W4 VALID (explicit form: $c\,\mathrm{sinc}(c/n)<w/\sin(\alpha/2)+j_{\pi/\alpha,1}$ when $c/n\le\pi/2$) · W5 VALID. All five were reconstructed from the statements with my own proofs (below); surrogate numerics with actual degree-600/1000 harmonics show the sign change exactly at $j_{1,1}$ ($k=1$) and $j_{2,1}$ ($k=2$). The comparison with the constructor's written proof was NOT made: that file is forbidden to me by the task file.

# Blind reconstruction B — target quasisymmetry-scale, claims W1–W5

**Level 1.** Read: `targets/ROLES.md`, `blind_statements_B.md`, `NOTE.md` §§1–5, `paper/quasisymmetry-scale/main.tex`.
Not read: `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`, NOTE §6, any audit file, `AUDIT.md`, the earlier `blind_reconstruction.md`.

## Verdict table

| Claim | Verdict | Key idea of my proof |
|---|---|---|
| **W1** (one diameter, every $c<j_{1,1}$, ratio $\le4.04/\log n$, all $r\le c/n$) | **VALID** | $u=T_n[f_n]$, $f(t)=it\,S(\rho t/\varepsilon)$, $\rho=\frac12\log n$, $f_n$ = Taylor truncation. $S$ entire with $\lvert S(w)-\operatorname{sgn}\Im w\rvert\le 32\beta_K/(1+\lvert w\rvert)$ for $\lvert\Im w\rvert\ge\pi/2$, built as $\chi(\Im w)\operatorname{erf}(-iK\sinh\frac w2)+(1-\chi(\Im w))\operatorname{sgn}\Im w$ minus a Cauchy transform. Integral formula with $p_\pm(t)=\pm it$: the background is EXACTLY $T_n[\pm it]=-2F_{n,1}(\xi)\lvert\Im z\rvert$, and $F_{n,1}\ge\mu/2>0$ on the whole cap because $c<j_{1,1}$. The $1/(1+\lvert w\rvert)$ decay of the jump error matches the $1/\lvert\zeta\rvert$ decay of the margin next to the diameter; that is why a FIXED $K$ works and the exceptional strip has width exactly $\pi$ in the variable $\zeta=\rho z/\varepsilon$. |
| **W2** ($k(c)$ diameters, every $c>0$, ratio $\le4.04k(c)/\log n$) | **VALID** | Same, with $f(t)=it^kS_k(\rho t/\varepsilon)$, $S_k(\zeta)=\prod_{m=0}^{k-1}S(e^{im\pi/k}\zeta)$ (product formula $\sin k\varphi=2^{k-1}\prod_m\sin(\varphi+m\pi/k)$). Background $-2F_{n,k}(\xi)\lvert\Im z^k\rvert$ with $F_{n,k}(\sin^2\frac y{2n})\to k!(2/y)^kJ_k(y)>0$ on $[0,c]$. Paths: along the bisector of the sector to the vertex of the shifted sector, then straight; the near-origin overlap of the strips costs a constant $C_1(K,k)$ that is killed by the factor $\lambda_n\varepsilon^2/\rho^2\lesssim c^2/\rho^2$ (or $c^2/\rho$ for $k=1$). |
| **W3** (radii $c_n/n$, $c_n\to\infty$, ratio $\le4.04\log\log n/\log n$) | **VALID** | Diagonal argument on W2: on blocks $N_k\le n<N_{k+1}$ with $N_k\ge\max(n_0(c^{(k)}),e^{e^k})$ use $c_n=c^{(k)}=\frac12(j_{k-1,1}+j_{k,1})$, so $k(c_n)=k\le\log\log n$. |
| **W4** (star obstruction) | **VALID** | In the largest gap, the shifted sector of opening $\alpha$ with vertex at distance $w'/\sin(\alpha/2)$ on the bisector carries $f<0$; Barta's inequality (a positive solution of $-\Delta_g v=\Lambda v$ forces $\lambda_1^{\rm Dir}\ge\Lambda$) + the metric comparison $\mathrm{sinc}(c/n)\,r\le n\sin(r/n)\le r$ + the test function $J_\nu(j_{\nu,1}r'/c')\cos(\nu\theta')$, $\nu=\pi/\alpha$. Explicit: $c\,\mathrm{sinc}(c/n)<w/\sin(\alpha/2)+j_{\pi/\alpha,1}$ whenever $c/n\le\pi/2$. |
| **W5** (fixed backgrounds) | **VALID** | The $L^1$ limit $b$ is a distributional, hence real-analytic, solution of $\Delta b+b=0$; $\lvert\{U_n>0\}\rvert\to0$ plus $L^1$ convergence give $b\le0$; strong maximum principle and Green's identity against $J_0(\lvert y\rvert)$ on $D(0,j_{0,1})$. |

Nothing below depends on numerics; §5 is evidence only.

---

## 0. Notation and the facts from the paper that are used

$\mathbb S^2$, $\mathbf n$, $\lambda_n=n(n+1)$, $\mathcal H_n$, $B(x,r)$, $\operatorname{ratio}$ as in the paper. Stereographic coordinate $z=\tan(\vartheta/2)e^{i\varphi}$, $\xi=\lvert z\rvert^2/(1+\lvert z\rvert^2)=\sin^2(\vartheta/2)$, area element $4(1+\lvert z\rvert^2)^{-2}dm\le4\,dm$, $B(\mathbf n,r)=\{\lvert z\rvert\le\varepsilon\}$ with $\varepsilon=\tan(r/2)$ and $\operatorname{Area}B(\mathbf n,r)=4\pi\varepsilon^2/(1+\varepsilon^2)$. $F_{n,j}(\xi)=F(-n,n+1;1+j;\xi)$.

From the paper (I re-derived nothing of these; I checked each statement and its hypotheses):

* **(T)** Definition `def:T`: for a complex polynomial $p=\sum_jp_jt^j$ with $p_0\in\mathbb R$, $T_n[p](z)=p_0P_n(\cos\vartheta)+2\Re\sum_{j\ge1}p_jz^jF_{n,j}(\xi)$; $T_n$ is $\mathbb R$-linear.
* **(L-closed)** Lemma `lem:closed`: if $\deg p\le n$ and $p(0)\in\mathbb R$ then $T_n[p]\in\mathcal H_n$ and $T_n[p](\mathbf n)=p(0)$.
* **(L-int)** Lemma `lem:integral`: $T_n[p](z)=2\Re p(z)-p(0)P_n(\cos\vartheta)-2\Re\int_\gamma R_z'(t)p(t)\,dt$ for every piecewise $C^1$ path $\gamma$ from $0$ to $z$.
* **(L-ker)** Lemma `lem:kernel`: $\lvert R_z'(t)\rvert\le\lambda_n\lvert z\rvert\,I_0\big(2\sqrt{\lambda_n\lvert z\rvert\,\lvert t-z\rvert}\big)$.

Bessel facts: $j_{\nu,1}$ increases with $\nu$; $J_\nu>0$ on $(0,j_{\nu,1})$; $\Lambda_k(y):=\sum_{m\ge0}\frac{(-1)^m(y/2)^{2m}}{m!\,(k+1)_m}=k!\,(2/y)^kJ_k(y)$, so $\Lambda_k(0)=1$ and $\Lambda_k>0$ on $[0,j_{k,1})$.

---

## 1. W4 (star obstruction) — VALID

**Statement proved.** Let $n\ge1$, $c>0$ with $c/n\le\pi/2$, $f\in\mathcal H_n\setminus\{0\}$, $x\in\mathbb S^2$. Let $\mathcal R$ be a finite nonempty set of geodesic rays $\{\exp_x(te):0\le t\le\pi\}$ issuing from $x$, and let $\alpha$ be the largest angular gap between consecutive directions; assume $\alpha\le\pi$. If $\{f>0\}\cap B(x,c/n)\subset\{y:\ n\,d(y,\cup\mathcal R)\le w\}$ for some $w\ge0$, then
$$c\,\mathrm{sinc}(c/n)\;<\;\frac{w}{\sin(\alpha/2)}+j_{\pi/\alpha,1},\qquad \mathrm{sinc}(s)=\frac{\sin s}{s}.$$
Since $1/\mathrm{sinc}(c/n)=1+O(c^2/n^2)$ and $j_{\pi/\alpha,1}\ge j_{1,1}>3$, this is $c\le w/\sin(\alpha/2)+j_{\pi/\alpha,1}(1+o(1))$ as $n\to\infty$, which is W4 (for fixed $c$; the $o(1)$ is $O(c^3/n^2)$ uniformly in $w,\alpha$). With $\alpha=\pi/k$ ($k$ diameters) and $w=w_n\to0$ it gives $\limsup c\le j_{k,1}$.

**Proof.** *Coordinates.* Identify $T_x\mathbb S^2$ with $\mathbb R^2=\mathbb C$, put $\Psi(Y)=\exp_x(Y/n)$ on $D(0,c)$ and $F=f\circ\Psi$. In polar coordinates $Y=re^{i\theta}$ the pulled-back rescaled metric is $g_n=\Psi^*(n^2g_{\rm round})=dr^2+s(r)^2d\theta^2$, $s(r)=n\sin(r/n)$, and $\Delta_{g_n}F+(\lambda_n/n^2)F=0$. Since $\mathrm{sinc}$ decreases on $[0,\pi]$, $\;\mathrm{sinc}(c/n)\,r\le s(r)\le r$ for $0\le r\le c$.

*Step 1 (distances).* Let $\ell=\{\exp_x(te)\}\in\mathcal R$, $\hat\ell=\{te:t\ge0\}\subset\mathbb C$ its direction half-line, $Y\in D(0,c)$, $y=\Psi(Y)$, $\vartheta=\lvert Y\rvert/n$, and $\beta\in[0,\pi]$ the angle between $Y$ and $e$. The Euclidean distance is $d_E(Y,\hat\ell)=\lvert Y\rvert\sin\beta$ if $\beta\le\pi/2$ and $\lvert Y\rvert$ otherwise. I claim $n\,d(y,\ell)\ge\mathrm{sinc}(c/n)\,d_E(Y,\hat\ell)$. Write $y=\cos\vartheta\,x+\sin\vartheta(\cos\beta\,e+\sin\beta\,e^\perp)$. If $\beta\le\pi/2$: $d(y,\ell)\ge d(y,C)$ for the great circle $C\supset\ell$, and $\sin d(y,C)=\lvert\langle y,e^\perp\rangle\rvert=\sin\vartheta\sin\beta$, so $n\,d(y,\ell)\ge n\sin(\lvert Y\rvert/n)\sin\beta\ge\mathrm{sinc}(c/n)\lvert Y\rvert\sin\beta$. If $\beta>\pi/2$: for $q=\cos t\,x+\sin t\,e$, $t\in[0,\pi]$, $\langle y,q\rangle=\cos\vartheta\cos t+\sin\vartheta\sin t\cos\beta\le\cos\vartheta$ because $\cos\vartheta\ge0$ ($\vartheta\le c/n\le\pi/2$) and $\cos\beta\le0$; hence $d(y,\ell)\ge\vartheta$ and $n\,d(y,\ell)\ge\lvert Y\rvert=d_E$.

*Step 2 (the gap sector).* Let the largest gap be $(\theta_1,\theta_2)$, $\theta_2-\theta_1=\alpha\le\pi$, $\Sigma=\{te^{i\theta}:t>0,\ \theta_1<\theta<\theta_2\}$, and $L_1,L_2$ the lines through $0$ in the directions $\theta_1,\theta_2$. For $Y=\lvert Y\rvert e^{i\theta}\in\Sigma$ and any ray direction $\theta_\ell$ (none lies in $(\theta_1,\theta_2)$), the angle $\beta_\ell$ between $\theta$ and $\theta_\ell$ is $\ge\min(\theta-\theta_1,\theta_2-\theta)$, and $\beta\mapsto h(\beta)$ ($h=\sin$ on $[0,\pi/2]$, $h=1$ on $[\pi/2,\pi]$) is nondecreasing; hence $\min_\ell d_E(Y,\hat\ell)=\min_{i=1,2}d_E(Y,\hat\ell_i)\ge\min_i\operatorname{dist}(Y,L_i)$.

*Step 3 (where $F\le0$).* Put $w'=w/\mathrm{sinc}(c/n)$, $b=w'/\sin(\alpha/2)$, $c'=c-b$. If $c'\le0$ the claim holds. Otherwise let $\psi=\frac12(\theta_1+\theta_2)$, $v=be^{i\psi}$ and $V=\{v+te^{i\theta}:0<t<c',\ \lvert\theta-\psi\rvert<\alpha/2\}$. Then $\operatorname{dist}(v,L_i)=b\sin(\alpha/2)=w'$; moving from $v$ in a direction $\theta$ with $\theta-\theta_1\in(0,\alpha)$ increases the distance to $L_1$ at rate $\sin(\theta-\theta_1)>0$, and similarly for $L_2$, so $\operatorname{dist}(Y,L_i)>w'$ on $V$; also $V\subset\Sigma$ (convex cone containing $v$) and $\lvert Y\rvert<b+c'=c$. By Steps 1–2, $n\,d(\Psi(Y),\cup\mathcal R)>\mathrm{sinc}(c/n)\,w'=w$ on $V$, so $F\le0$ on $V$.

*Step 4 ($F<0$ on $V$).* $\Delta_{g_n}F=-(\lambda_n/n^2)F\ge0$ on $V$, so $F$ is $g_n$-subharmonic and $\le0$; if $F(Y_0)=0$ at some $Y_0\in V$, the strong maximum principle gives $F\equiv0$ on the connected open set $V$, and then $f\equiv0$ by real analyticity — excluded.

*Step 5 (Barta).* Let $W=-F>0$ on $V$, so $-\Delta_{g_n}W=\Lambda W$ with $\Lambda=\lambda_n/n^2=1+1/n$. For $\phi\in C_c^\infty(V)$ write $\phi=W\psi$; then $\lvert\nabla\phi\rvert^2=\psi^2\lvert\nabla W\rvert^2+\nabla W\cdot\nabla(\psi^2)W+W^2\lvert\nabla\psi\rvert^2$ and $\int(\psi^2\lvert\nabla W\rvert^2+W\nabla W\cdot\nabla\psi^2)=\int\nabla W\cdot\nabla(W\psi^2)=-\int W\psi^2\Delta W$ (all in $g_n$, compact support), so
$\int\lvert\nabla_{g_n}\phi\rvert^2dA_{g_n}=\int W^2\lvert\nabla\psi\rvert^2+\Lambda\int\phi^2\ge\Lambda\int\phi^2dA_{g_n}$, i.e. $R_{g_n}(\phi)\ge1+1/n>1$.

*Step 6 (metric comparison).* In the polar coordinates centred at $0$: $\lvert\nabla_{g_n}\phi\rvert^2dA_{g_n}=(\phi_r^2s+\phi_\theta^2/s)\,dr\,d\theta\le\mathrm{sinc}(c/n)^{-1}(\phi_r^2+\phi_\theta^2/r^2)\,r\,dr\,d\theta$ and $\phi^2dA_{g_n}=\phi^2s\,dr\,d\theta\ge\mathrm{sinc}(c/n)\,\phi^2r\,dr\,d\theta$, so $R_{g_n}(\phi)\le\mathrm{sinc}(c/n)^{-2}R_E(\phi)$ (Euclidean Rayleigh quotient). This uses only $\lvert Y\rvert\le c$ on $V$, not that $V$ is centred at $0$.

*Step 7 (sector).* With polar coordinates $(r',\theta')$ at $v$, $\theta'$ measured from the bisector, and $\nu=\pi/\alpha\ge1$, the function $u_1=J_\nu(j_{\nu,1}r'/c')\cos(\nu\theta')$ is smooth in $V$, Lipschitz on $\overline V$ ($u_1=O(r'^\nu)$, $\nabla u_1=O(r'^{\nu-1})$ at the vertex), vanishes on $\partial V$, hence lies in $H^1_0(V)$, and $-\Delta u_1=(j_{\nu,1}/c')^2u_1$; Green's formula on $V\setminus D(v,\delta)$, $\delta\to0$, gives $R_E(u_1)=(j_{\nu,1}/c')^2$. Taking $\phi_m\in C_c^\infty(V)$ with $\phi_m\to u_1$ in $H^1$, Steps 5–6 give $1<\mathrm{sinc}(c/n)^{-2}(j_{\nu,1}/c')^2$, i.e. $c'<j_{\nu,1}/\mathrm{sinc}(c/n)$, i.e. $c\,\mathrm{sinc}(c/n)<w/\sin(\alpha/2)+j_{\pi/\alpha,1}$. $\square$

*Remarks.* (i) Only the largest gap is used, and it gives the strongest bound ($w/\sin(\alpha/2)$ and $j_{\pi/\alpha,1}$ both decrease as $\alpha$ grows). (ii) The hypothesis $n>c/\pi$ of W4 is enough for the coordinates; I use $c/n\le\pi/2$ only in Step 1 ($\cos\vartheta\ge0$), which holds for all large $n$, as W4 is asymptotic. (iii) The content of W4 is for small $w>0$: for $\alpha=\pi$ and $w=w_n\to0$ it says that a positive set confined to an $o(1)$-neighbourhood of a diameter forces $c\le j_{1,1}+o(1)$ (this sharpens Corollary `cor:Bp` of the paper, whose threshold is $4j_{0,1}$). For $w=0$ the positive set would be null, $f\le0$ on the cap, and Proposition `prop:B` already gives the stronger bound $c\le j_{0,1}(1+o(1))$. (iv) Barta's inequality: J. Barta, C. R. Acad. Sci. Paris 204 (1937), 472–473; the proof in Step 5 is self-contained.

---

## 2. W5 (fixed backgrounds) — VALID

**Statement proved.** Let $c>0$, $x\in\mathbb S^2$, $u_n\in\mathcal H_n$ ($n$ in an infinite set, $n>c/\pi$), $m_n>0$, $U_n(Y)=u_n(\exp_x(Y/n))/m_n$ on $D=D(0,c)$. If $U_n\to b$ in $L^1(D)$ and $\operatorname{ratio}(u_n,B(x,c/n))\to0$, then either $b=0$ a.e. or $c\le j_{0,1}$.

**Proof.** *(a) $b$ solves $\Delta b+b=0$.* With $g_n$ as in §1 written in Cartesian normal coordinates, $g_{n,ij}(Y)=h_{ij}(Y/n)$ where $h$ is the round metric in normal coordinates at $x$, smooth with $h_{ij}(0)=\delta_{ij}$; so $g_n\to\delta$ in $C^\infty$ on compact subsets of $D$. For $\phi\in C_c^\infty(D)$, Green's formula gives $\int U_n(\Delta_{g_n}\phi+\frac{\lambda_n}{n^2}\phi)\sqrt{\det g_n}\,dm=0$. The bracket times $\sqrt{\det g_n}$ converges uniformly to $\Delta\phi+\phi$ and is uniformly bounded with support in $\operatorname{supp}\phi$, and $U_n\to b$ in $L^1$; hence $\int b(\Delta\phi+\phi)\,dm=0$. By elliptic regularity (Weyl's lemma for the constant-coefficient elliptic operator $\Delta+1$), $b$ coincides a.e. with a real-analytic solution of $\Delta b+b=0$ in $D$; use this representative.

*(b) $b\le0$.* Let $E_n=\{U_n>0\}\cap D$. The area element of $\Psi$ is $n^{-2}\mathrm{sinc}(\lvert Y\rvert/n)\,dm\ge n^{-2}\mathrm{sinc}(c/n)\,dm$ and $\operatorname{Area}B(x,c/n)\le\pi c^2/n^2$, so $m(E_n)\le\pi c^2\operatorname{ratio}(u_n,B(x,c/n))/\mathrm{sinc}(c/n)\to0$. Since $t\mapsto t_+$ is 1-Lipschitz, $\int_{D\setminus E_n}b_+=\int_{D\setminus E_n}\lvert b_+-(U_n)_+\rvert\le\lVert U_n-b\rVert_{L^1}\to0$, and $\int_{E_n}b_+\to0$ by absolute continuity of the integral. So $\int_Db_+=0$ and, $b$ being continuous, $b\le0$ on $D$.

*(c) Conclusion.* Suppose $b\not\equiv0$ and $c>j_{0,1}$. Since $\Delta b=-b\ge0$, $b$ is subharmonic and $\le0$, so $b<0$ on $D$ by the strong maximum principle. Let $\Omega=D(0,j_{0,1})$, $\overline\Omega\subset D$, $Z(y)=J_0(\lvert y\rvert)$: $\Delta Z+Z=0$, $Z=0$ and $\partial_\nu Z=-J_1(j_{0,1})<0$ on $\partial\Omega$. Green: $0=\int_\Omega(Z\Delta b-b\Delta Z)=\int_{\partial\Omega}(Z\partial_\nu b-b\partial_\nu Z)=J_1(j_{0,1})\int_{\partial\Omega}b<0$. Contradiction. $\square$

*Remark (consistency, heuristic).* W5 does not contradict Theorem W below for $j_{0,1}<c<j_{k,1}$: it says that the rescalings $U_n$ of those examples cannot converge in $L^1(D(0,c))$ to a nonzero limit, for any normalisation $m_n$. This is expected, since off the strips $u$ is comparable to the background $-2F_{n,k}(\xi)\lvert\Im z^k\rvert\approx-2k!\,n^{-k}J_k(\lvert Y\rvert)\lvert\sin k\varphi\rvert$, which is $\le0$ but NOT a solution of $\Delta b+b=0$ across the diameters (it has a kink there), while inside the strips $u$ is presumably huge (as in Remark `rem:size` of the paper; numerically confirmed in §5, not proved).

---

## 3. W1 and W2 — VALID

W1 is the case $k=1$ of the following theorem and W2 is the case $k=k(c)$ (then $c<j_{k(c),1}$ by definition of $k(c)$).

> **Theorem W.** Let $k\ge1$ and $0<c<j_{k,1}$. There is $n_0=n_0(c,k)$ such that for every $n\ge n_0$ and every $r\in(0,c/n]$ there is $u\in\mathcal H_n$, $u\not\equiv0$, $u(\mathbf n)=0$, with
> $$\operatorname{ratio}(u,B(\mathbf n,r))\le\frac{4k(1+\tan^2(r/2))}{\log n}\le\frac{4.04\,k}{\log n}\le\frac{8.1\,k}{\log\lambda_n}.$$

The last inequality: $4.04\log\lambda_n\le8.1\log n$ is equivalent to $4.04\log(1+\frac1n)\le0.02\log n$; the left side decreases and the right side increases in $n$, and at $n=60$ they are $0.0668$ and $0.0819$, so it holds for all $n\ge60$ (numerically it holds exactly for $n\ge51$; it FAILS for $n\le50$, so the side condition $n\ge60$ is needed and is part of (n4)). Since $(c/n)\sqrt{\lambda_n}\to c$, W2 with $r=c/n$ answers the refined version of Question (b) of the paper ("for which $c$ can one have, in addition, $r_i\sqrt{\lambda_{n_i}}\to c$?") affirmatively for EVERY $c>0$, with $C=8.1k(c)$ (and $K=\max\{1/c,\sqrt2c\}$ as in the paper); $k(c)\asymp c$ because $\nu<j_{\nu,1}\le\nu+O(\nu^{1/3})$, so $C$ is not uniform in $c$.

### 3.1 The background

**Lemma B1.** $\sup_{0\le y\le c}\lvert F_{n,k}(\sin^2\frac y{2n})-\Lambda_k(y)\rvert\to0$ as $n\to\infty$.

*Proof.* $F_{n,k}(\xi)=\sum_{m=0}^n\frac{(-1)^m\pi_{n,m}\xi^m}{m!(k+1)_m}$ with $\pi_{n,m}=\prod_{i=0}^{m-1}(n-i)(n+1+i)=\prod_{i<m}(\lambda_n-i(i+1))\in[0,\lambda_n^m]$. For $\xi=\sin^2\frac y{2n}$, $0\le\lambda_n\xi\le\lambda_ny^2/(4n^2)\le y^2/2$, so the $m$-th term is bounded by $(c^2/2)^m/(m!)^2$, summable; for each fixed $m$, $\pi_{n,m}\xi^m\to(y/2)^{2m}$ uniformly on $[0,c]$ (because $\pi_{n,m}/n^{2m}\to1$ and $n^2\sin^2\frac y{2n}\to y^2/4$ uniformly). Tannery's theorem gives the uniform limit $\Lambda_k$. $\square$

Fix $\mu:=\min_{[0,c]}\Lambda_k\in(0,1]$ (positive because $c<j_{k,1}$) and $A:=I_0(2c)$. By Lemma B1 there is $n_1$ with
$$F_{n,k}(\xi)\ge\mu/2\quad\text{at every point of }B(\mathbf n,c/n),\ n\ge n_1, \tag{B}$$
because there $\xi=\sin^2(\vartheta/2)$ with $n\vartheta\in[0,c]$. **This is the only place where $c<j_{k,1}$ is used** — it is the background's sign on the WHOLE cap.

For $\sigma\in\{\pm1\}$ and $p_\sigma(t)=i\sigma t^k$, Definition (T) gives exactly (no asymptotics; $F_{n,k}(\xi)$ is real)
$$T_n[p_\sigma](z)=2\Re\big(i\sigma z^kF_{n,k}(\xi)\big)=-2\sigma F_{n,k}(\xi)\Im(z^k). \tag{3.1}$$
Hence where $\operatorname{sgn}\Im z^k=\sigma$: $T_n[p_\sigma](z)=-2F_{n,k}(\xi)\lvert z\rvert^k\lvert\sin k\varphi\rvert$. (By (L-closed) and `eq:closed`, $F_{n,k}(\xi)=\frac{k!(n-k)!}{(n+k)!}\frac{2^kP_n^{(k)}(\cos\vartheta)}{(1+\lvert z\rvert^2)^k}$; rescaled, the background is $\propto-\lvert J_k(\lvert Y\rvert)\sin k\varphi\rvert$, as in the orientation of the claims.)

### 3.2 The jump function

Let $K\ge2$ and $\beta_K:=e^{-K^2/2}/(\sqrt{2\pi}\,K)$.

**Lemma J.** There is an entire function $S$ such that
* (J1) $\lvert S(w)-\operatorname{sgn}\Im w\rvert\le\dfrac{32\beta_K}{1+\lvert w\rvert}$ whenever $\lvert\Im w\rvert\ge\pi/2$;
* (J2) $\lvert S(w)\rvert\le3K\,e^{\lvert w\rvert/2}\exp\!\big(\tfrac{K^2}{4}e^{\lvert w\rvert}\big)$ for all $w\in\mathbb C$.

*Proof.* (a) *erfc bound.* For $\Re W>0$: $\operatorname{erfc}W=\frac2{\sqrt\pi}\int_0^\infty e^{-(W+s)^2}ds$ (both sides are entire in $W$, have derivative $-\frac2{\sqrt\pi}e^{-W^2}$ and tend to $0$ as $W\to+\infty$), so
$\lvert\operatorname{erfc}W\rvert\le\frac2{\sqrt\pi}e^{-\Re W^2}\int_0^\infty e^{-2s\Re W}ds=\frac{e^{-\Re W^2}}{\sqrt\pi\,\Re W}$.
Also $\operatorname{erf}W=\frac2{\sqrt\pi}\int_0^1We^{-\tau^2W^2}d\tau$ gives $\lvert\operatorname{erf}W\rvert\le\frac2{\sqrt\pi}\lvert W\rvert e^{\max(0,-\Re W^2)}$.

(b) *The model $\Phi(w)=\operatorname{erf}(-iK\sinh\frac w2)$* (entire, odd). Write $w=x+iy$, $W=-iK\sinh\frac w2=K\cosh\frac x2\sin\frac y2-iK\sinh\frac x2\cos\frac y2$, $W^2=-\frac{K^2}2(\cosh w-1)$, so $\Re W^2=\frac{K^2}2(1-\cosh x\cos y)$. For $y\in[\frac\pi2,\frac{3\pi}2]$: $\Re W\ge K\cosh(x/2)/\sqrt2>0$ and $\Re W^2=\frac{K^2}2(1+\cosh x\lvert\cos y\rvert)\ge K^2/2$; by (a),
$$\lvert\Phi(w)-1\rvert=\lvert\operatorname{erfc}W\rvert\le\frac{2\beta_K}{\cosh(x/2)}\,e^{-\frac{K^2}2\cosh x\lvert\cos y\rvert}.$$
By oddness the same bound holds for $\lvert\Phi(w)+1\rvert$ when $y\in[-\frac{3\pi}2,-\frac\pi2]$. So on $\frac\pi2\le\lvert y\rvert\le\frac{3\pi}2$: $\lvert\Phi-\operatorname{sgn}y\rvert\le2\beta_K/\cosh(x/2)$, and on $\frac{3\pi}4\le\lvert y\rvert\le\frac{5\pi}4$ (where $\lvert\cos y\rvert\ge2^{-1/2}$): $\lvert\Phi-\operatorname{sgn}y\rvert\le2\beta_Ke^{-a\cosh x}$, $a:=K^2/(2\sqrt2)\ge\sqrt2$. Growth: $\lvert W\rvert\le K\cosh\frac x2\le Ke^{\lvert w\rvert/2}$ and $-\Re W^2\le\frac{K^2}2(\cosh\lvert w\rvert-1)\le\frac{K^2}4e^{\lvert w\rvert}$, so $\lvert\Phi(w)\rvert\le\frac2{\sqrt\pi}Ke^{\lvert w\rvert/2}e^{K^2e^{\lvert w\rvert}/4}$.

(c) *Gluing.* Let $\chi\in C^\infty(\mathbb R)$ be even, $0\le\chi\le1$, $\chi=1$ on $[-\frac{3\pi}4,\frac{3\pi}4]$, $\chi=0$ off $(-\frac{5\pi}4,\frac{5\pi}4)$, $\lvert\chi'\rvert\le1$ (possible: the transition intervals have length $\pi/2>1$; mollify a linear ramp of slope $1/(\pi/2-0.5)<1$; $\chi\in C^1$ would also suffice for everything below, e.g. the cubic smoothstep, $\lvert\chi'\rvert\le\frac32\cdot\frac2\pi<1$, used in §5). Put $G(w)=\chi(y)\Phi(w)+(1-\chi(y))\operatorname{sgn}y$ (smooth: $1-\chi=0$ near $y=0$) and $g=\bar\partial G=\frac i2\chi'(y)\,(\Phi(w)-\operatorname{sgn}y)$, supported in $T=\{\frac{3\pi}4\le\lvert y\rvert\le\frac{5\pi}4\}$, with $\lvert g\rvert\le\beta_Ke^{-a\cosh x}\mathbf 1_T$ by (b). Hence $\lVert g\rVert_\infty\le\beta_Ke^{-a}$ and $\lVert g\rVert_1\le\beta_K\pi\int_{\mathbb R}e^{-a\cosh x}dx\le\beta_K\pi e^{-a}\sqrt{2\pi/a}$ (use $\cosh x\ge1+x^2/2$). Let $v(w)=\frac1\pi\int g(\omega)\,\frac{dm(\omega)}{w-\omega}$. Truncating $g$ by smooth cut-offs in $\Re\omega$ and using the classical result for $C^1_c$ data (Hörmander, *An introduction to complex analysis in several variables*, Thm 1.2.2) together with the uniform bound in (d) below, $v$ is continuous and $\bar\partial v=g$ in $\mathcal D'$. Then $S:=G-v$ is continuous with $\bar\partial S=0$ in $\mathcal D'$, hence entire.

(d) *Bounds on $v$.* Globally, $\lvert v(w)\rvert\le\frac1\pi(2\pi\lVert g\rVert_\infty+\lVert g\rVert_1)\le\beta_Ke^{-a}(2+\sqrt{2\pi/a})\le\beta_K$ (the middle expression decreases in $a$ and equals $0.9986\,\beta_K$ at $a=\sqrt2$). For $s=\lvert w\rvert\ge5\pi/2$: points $\omega\in T$ with $\lvert\omega-w\rvert<s/2$ have $\lvert\Re\omega\rvert>s/2-5\pi/4=:R_s\ge0$, so
$\lvert v(w)\rvert\le\frac2{\pi s}\lVert g\rVert_1+\beta_Ke^{-a\cosh R_s}\cdot s\le\beta_K\big(\tfrac{1.025}s+s\,e^{-\sqrt2\cosh(s/2-5\pi/4)}\big)$.
Consequently $(1+\lvert w\rvert)\lvert v(w)\rvert\le12\beta_K$ for all $w$: for $s\le11$ use the global bound; for $s\ge11$, $(1+s)1.025/s\le1.12$ and $s(1+s)e^{-\sqrt2\cosh(s/2-5\pi/4)}$ equals $3.77$ at $s=11$ and decreases afterwards (its logarithmic derivative is $\frac1s+\frac1{1+s}-\frac{\sqrt2}2\sinh(\frac s2-\frac{5\pi}4)<0.18-1.6<0$).

(e) *Conclusion.* Let $\lvert y\rvert\ge\pi/2$. Then $S-\operatorname{sgn}y=\chi(\Phi-\operatorname{sgn}y)-v$, and $\chi=0$ for $\lvert y\rvert\ge5\pi/4$. For $\lvert y\rvert\le5\pi/4$, (b) and $\cosh(x/2)\ge(1+\lvert x\rvert)/2$ (the difference is $\ge0.03$ at its minimum $x=2\operatorname{arsinh}1$) and $1+\lvert w\rvert\le(1+\lvert x\rvert)(1+5\pi/4)$ give $\lvert\Phi-\operatorname{sgn}y\rvert\le(4+5\pi)\beta_K/(1+\lvert w\rvert)$. Adding (d): $\lvert S-\operatorname{sgn}y\rvert\le(16+5\pi)\beta_K/(1+\lvert w\rvert)\le32\beta_K/(1+\lvert w\rvert)$, which is (J1). (J2): $\lvert S\rvert\le\lvert\Phi\rvert+1+\beta_K\le\frac2{\sqrt\pi}Ke^{\lvert w\rvert/2}e^{K^2e^{\lvert w\rvert}/4}+2\le3Ke^{\lvert w\rvert/2}e^{K^2e^{\lvert w\rvert}/4}$ as $K\ge2$. $\square$

*Why the decay in (J1) matters.* Next to a diameter, at distance $\pi/2$ in $\zeta$ and at $\lvert\zeta\rvert\approx\rho$, the background is only $\approx\mu k(\varepsilon/\rho)^k\lvert\zeta\rvert^{k-1}$, a fraction $\approx1/\lvert\zeta\rvert$ of its typical size. A jump function with a merely UNIFORM error $\kappa$ would need $\kappa=o(1/\log n)$, i.e. $K\to\infty$; for $k\ge2$ the factors of $S_k$ are then of size $e^{cK^2}$ near the origin, where all strips overlap, and one would have to check that this is beaten by the gain $1/\rho^2$. With the $1/(1+\lvert w\rvert)$ decay (the erfc tail decays like $e^{-\lvert x\rvert/2}$ along the strip, and the Cauchy transform like $1/\lvert w\rvert$), $K$ is a constant depending only on $(c,k)$ and this issue does not arise.

### 3.3 The $k$-star function

Let $\ell_m=e^{-im\pi/k}\mathbb R$ ($m=0,\dots,k-1$); $\operatorname{dist}(\zeta,\ell_m)=\lvert\Im(e^{im\pi/k}\zeta)\rvert$. The closed strips are $L_m=\{\operatorname{dist}(\zeta,\ell_m)\le\pi/2\}$. Define $S_k(\zeta)=\prod_{m=0}^{k-1}S(e^{im\pi/k}\zeta)$ (entire) and $\delta:=32\beta_K$.

**Lemma P.** Assume $k\delta\le1$. (P1) If $\operatorname{dist}(\zeta,\ell_m)\ge\pi/2$ for all $m$, then $\lvert S_k(\zeta)-\operatorname{sgn}\sin(k\arg\zeta)\rvert\le2k\delta/(1+\lvert\zeta\rvert)$. (P2) $\lvert S_k(\zeta)\rvert\le(3K)^ke^{k\lvert\zeta\rvert/2}\exp(\frac{kK^2}4e^{\lvert\zeta\rvert})$.

*Proof.* (P1) With $w_m=e^{im\pi/k}\zeta$: $\lvert\Im w_m\rvert\ge\pi/2$, $\lvert w_m\rvert=\lvert\zeta\rvert$, so $S(w_m)=\sigma_m+e_m$ with $\sigma_m=\operatorname{sgn}\Im w_m=\operatorname{sgn}\sin(\varphi+m\pi/k)$ and $\lvert e_m\rvert\le d:=\delta/(1+\lvert\zeta\rvert)$ by (J1). Expanding, $\lvert\prod(\sigma_m+e_m)-\prod\sigma_m\rvert\le(1+d)^k-1\le e^{kd}-1\le(e-1)kd\le2kd$ (as $kd\le1$). Finally $\prod_m\sigma_m=\operatorname{sgn}\prod_m\sin(\varphi+m\pi/k)=\operatorname{sgn}\sin k\varphi$ by $\sin k\varphi=2^{k-1}\prod_{m=0}^{k-1}\sin(\varphi+m\pi/k)$. (P2) is (J2) for each factor. $\square$

### 3.4 Geometry of the paths

Let $s_0=\frac{\pi/2}{\sin(\pi/(2k))}$ ($=\pi/2$ for $k=1$; $s_0\ge\pi/2>1$) and, for $\rho\ge2s_0$, $\Omega_\rho=\{\zeta\in\overline D(0,\rho):\operatorname{dist}(\zeta,\ell_m)>\pi/2\ \forall m\}$.

**Lemma G.** Let $\zeta_1\in\Omega_\rho$, $\varphi_1=\arg\zeta_1$. There is $j\in\{0,\dots,2k-1\}$ with $\varphi_1\in(j\pi/k,(j+1)\pi/k)$; put $\sigma=(-1)^j$, $\psi_j=(j+\frac12)\pi/k$, $q=s_0e^{i\psi_j}$, $\Gamma_0=[0,q]$, $\Gamma_1=[q,\zeta_1]$. Then:
(G1) every $\zeta\in\Gamma_1$ has $\operatorname{dist}(\zeta,\ell_m)\ge\pi/2$ for all $m$, $\operatorname{sgn}\sin(k\arg\zeta)=\sigma$ and $\lvert\zeta\rvert\le\lvert\zeta_1\rvert$; $\operatorname{length}\Gamma_1\le2\lvert\zeta_1\rvert$;
(G2) $s_0\le\lvert\zeta_1\rvert\le\rho$;
(G3) $\operatorname{sgn}\sin k\varphi_1=\sigma$ and $\lvert\sin k\varphi_1\rvert>k/\lvert\zeta_1\rvert$.

*Proof.* Points on the $2k$ rays $\arg\zeta\in\frac\pi k\mathbb Z$ lie on some $\ell_m$, so $\varphi_1$ lies in an open sector $\Sigma_j$ of opening $\pi/k$; its bounding lines $\ell',\ell''$ are among the $\ell_m$. Let $V$ be the intersection of the two closed half-planes at signed distance $\ge\pi/2$ from $\ell'$ and $\ell''$ on the side of $\Sigma_j$. Then $\zeta_1\in V$, $V$ is convex, and $V=q+\overline{\Sigma_j}$ ($q$ is at distance $s_0\sin\frac\pi{2k}=\frac\pi2$ from both lines). For $\zeta=q+te^{i\theta}\in V$: $\lvert\zeta\rvert^2=s_0^2+t^2+2s_0t\cos(\theta-\psi_j)\ge s_0^2$ since $\lvert\theta-\psi_j\rvert\le\pi/(2k)\le\pi/2$; this gives (G2) and, by convexity of $\overline D(0,\lvert\zeta_1\rvert)\ni q,\zeta_1$, $\lvert\zeta\rvert\le\lvert\zeta_1\rvert$ on $\Gamma_1$; $\operatorname{length}\Gamma_1\le s_0+\lvert\zeta_1\rvert\le2\lvert\zeta_1\rvert$. Points of $V$ have positive distance from $\ell',\ell''$, so $\arg\zeta\in(j\pi/k,(j+1)\pi/k)$ and $\operatorname{sgn}\sin(k\arg\zeta)=(-1)^j$. For any other $\ell_m$ with direction $\theta_m$: $\operatorname{dist}(\zeta,\ell_m)=\lvert\zeta\rvert\lvert\sin(\arg\zeta-\theta_m)\rvert$, and since $\lvert\sin\rvert$ is $\pi$-periodic and increasing in the distance to $\pi\mathbb Z$ on $[0,\pi/2]$, while the line directions nearest to $\arg\zeta$ modulo $\pi$ are those of $\ell',\ell''$, we get $\operatorname{dist}(\zeta,\ell_m)\ge\min(\operatorname{dist}(\zeta,\ell'),\operatorname{dist}(\zeta,\ell''))\ge\pi/2$. This proves (G1). (G3): let $\Delta=\min(\varphi_1-j\pi/k,(j+1)\pi/k-\varphi_1)\in(0,\frac\pi{2k}]$; then $\lvert\zeta_1\rvert\sin\Delta>\pi/2$ and, by Jordan's inequality ($k\Delta\le\pi/2$), $\lvert\sin k\varphi_1\rvert=\sin k\Delta\ge\frac2\pi k\Delta\ge\frac2\pi k\sin\Delta>k/\lvert\zeta_1\rvert$. $\square$

### 3.5 Parameters

Given $k\ge1$, $c\in(0,j_{k,1})$, $\mu$, $A$ as in §3.1, fix $K\ge2$ with
$$\beta_K\le\min\Big\{\frac{\mu}{512(1+c^2A)},\ \frac1{32k}\Big\}\qquad\text{(K)}$$
(so $k\delta\le1$ and $4\delta(1+c^2A)\le\mu/4$), and put $C_1:=s_0^{k+1}\big((3K)^ke^{ks_0/2}\exp(\frac{kK^2}4e^{s_0})+1\big)$. Let $\sigma_j$ be the Taylor coefficients of $S_k$ and $\tau_n:=\sum_{j>n-k}\lvert\sigma_j\rvert\rho^j$ with $\rho=\frac12\log n$.

*Taylor tail.* Let $J=J(k,K)\ge3$ be such that for $j\ge J$: $\log\log j+\log(kK^2/4)\le0.1\log j$, $(3K)^kj^{k/2}\le e^{j/\log j}$ and $e^{2/\log j}\le1.05$. For $j\ge J$ take $r_j=\log j-\log\log j-\log(kK^2/4)\in[0.9\log j,\log j]$; then $\frac{kK^2}4e^{r_j}=j/\log j$, $e^{kr_j/2}\le j^{k/2}$, and Cauchy's inequality with (P2) gives $\lvert\sigma_j\rvert\le e^{2j/\log j}r_j^{-j}$, so $\lvert\sigma_j\rvert\rho^j\le\big(1.05\,\rho/(0.9\log j)\big)^j$. If $n\ge\max(2k,2^{10})$ and $j>n-k$, then $j>n/2$ and $\log j\ge\log(n/2)\ge0.9\log n$, so $\lvert\sigma_j\rvert\rho^j\le(1.05\cdot0.5/0.81)^j\le0.65^j$. Hence, if also $n-k\ge J$: $\tau_n\le0.65^{n-k+1}/0.35\le3\cdot0.65^{n-k}$.

Let $n_0(c,k)$ be such that every $n\ge n_0$ satisfies:
(n1) $n\ge n_1$ (so (B) holds); (n2) $\varepsilon_n:=\tan\frac c{2n}\le\frac1{10}$ and $\lambda_n\varepsilon_n^2\le c^2/2$ (true for large $n$, as $\lambda_n\varepsilon_n^2\to c^2/4$); (n3) $\rho=\frac12\log n\ge\max\{2s_0,\ 4c^2AC_1/\mu\}$; (n4) $n\ge\max(2k,2^{10})$ (this includes $n\ge60$) and $n-k\ge J$; (n5) $6\rho^k\,0.65^{n-k}(1+2c^2A)\le\mu/4$.

### 3.6 The construction and the sign off the strips

Let $n\ge n_0$, $0<r\le c/n$, $\varepsilon=\tan(r/2)\le\varepsilon_n$, $\rho=\frac12\log n$,
$$f(t)=it^kS_k(\rho t/\varepsilon)=i\sum_{j\ge0}\sigma_j(\rho/\varepsilon)^jt^{j+k},\qquad f_n(t)=i\sum_{j\le n-k}\sigma_j(\rho/\varepsilon)^jt^{j+k},\qquad u=T_n[f_n].$$
By (L-closed), $u\in\mathcal H_n$ and $u(\mathbf n)=f_n(0)=0$. For $\lvert t\rvert\le\varepsilon$: $\lvert f(t)-f_n(t)\rvert\le\varepsilon^k\sum_{j>n-k}\lvert\sigma_j\rvert\rho^j=\varepsilon^k\tau_n$.

**Proposition M.** If $\lvert z\rvert\le\varepsilon$ and $\zeta_1:=\rho z/\varepsilon\in\Omega_\rho$, then $u(z)\le-\frac\mu4\,k(\varepsilon/\rho)^k\lvert\zeta_1\rvert^{k-1}<0$.

*Proof.* Take $j,\sigma,\Gamma=\Gamma_0\cup\Gamma_1$ from Lemma G and $\gamma=(\varepsilon/\rho)\Gamma$, a path from $0$ to $z$ inside $\overline D(0,\varepsilon)$ (by (G1)–(G2) and $\Gamma_0\subset\overline D(0,s_0)$). By linearity, $u=T_n[p_\sigma]+T_n[f_n-p_\sigma]$; $f_n-p_\sigma$ is a polynomial of degree $\le n$ vanishing at $0$, so (L-int) applies, and writing $f_n=f-(f-f_n)$:
$$u(z)=T_n[p_\sigma](z)+\underbrace{2\Re(f-p_\sigma)(z)}_{\rm I}-\underbrace{2\Re\!\int_\gamma R_z'(f-p_\sigma)\,dt}_{\rm II}-\underbrace{\Big(2\Re(f-f_n)(z)-2\Re\!\int_\gamma R_z'(f-f_n)\,dt\Big)}_{\rm III}.$$
*Kernel.* On $\gamma$: $\lvert t\rvert,\lvert z\rvert\le\varepsilon$, so $\lambda_n\lvert z\rvert\lvert t-z\rvert\le2\lambda_n\varepsilon^2\le c^2$ by (n2), and (L-ker) gives $\lvert R_z'(t)\rvert\le\lambda_n\lvert z\rvert A$.
*Main term.* By (G3), $\sigma=\operatorname{sgn}\Im z^k$, so by (3.1), (B) and (G3): $T_n[p_\sigma](z)=-2F_{n,k}(\xi)\lvert z\rvert^k\lvert\sin k\varphi_1\rvert\le-\mu(\varepsilon/\rho)^k\lvert\zeta_1\rvert^k\cdot k/\lvert\zeta_1\rvert=-\mu k(\varepsilon/\rho)^k\lvert\zeta_1\rvert^{k-1}$.
*Term I.* $(f-p_\sigma)(z)=iz^k(S_k(\zeta_1)-\sigma)$ and (P1) give $\lvert{\rm I}\rvert\le2(\varepsilon/\rho)^k\lvert\zeta_1\rvert^k\frac{2k\delta}{1+\lvert\zeta_1\rvert}\le4k\delta(\varepsilon/\rho)^k\lvert\zeta_1\rvert^{k-1}$.
*Term II.* With $t=(\varepsilon/\rho)\zeta$: $\lvert{\rm II}\rvert\le2\lambda_n\lvert z\rvert A(\varepsilon/\rho)^{k+1}\int_\Gamma\lvert\zeta\rvert^k\lvert S_k(\zeta)-\sigma\rvert\lvert d\zeta\rvert$, $\lvert z\rvert=(\varepsilon/\rho)\lvert\zeta_1\rvert$. On $\Gamma_0$ ($\lvert\zeta\rvert\le s_0$), (P2) gives $\lvert S_k-\sigma\rvert\le(3K)^ke^{ks_0/2}e^{kK^2e^{s_0}/4}+1$, so $\int_{\Gamma_0}\le C_1$. On $\Gamma_1$, (G1) and (P1) give $\lvert S_k-\sigma\rvert\le2k\delta/(1+\lvert\zeta\rvert)$, so $\int_{\Gamma_1}\le2k\delta\lvert\zeta_1\rvert^{k-1}\cdot2\lvert\zeta_1\rvert$. Thus $\lvert{\rm II}\rvert\le2\lambda_nA(\varepsilon/\rho)^{k+2}\lvert\zeta_1\rvert\big(C_1+4k\delta\lvert\zeta_1\rvert^k\big)$.
*Term III.* $\operatorname{length}\gamma\le(\varepsilon/\rho)(s_0+2\lvert\zeta_1\rvert)\le3\varepsilon$, so $\lvert{\rm III}\rvert\le2\varepsilon^k\tau_n(1+3\lambda_n\varepsilon^2A)$.
*Sum.* Divide by $D:=k(\varepsilon/\rho)^k\lvert\zeta_1\rvert^{k-1}$ and use $\lambda_n\varepsilon^2\le c^2/2$, $1\le s_0\le\lvert\zeta_1\rvert\le\rho$, $\rho\ge1$:
$\lvert{\rm I}\rvert/D\le4\delta$; $\lvert{\rm II}\rvert/D\le\frac{c^2A}{\rho^2}\big(\frac{C_1}k\lvert\zeta_1\rvert^{2-k}+4\delta\lvert\zeta_1\rvert^2\big)\le\frac{c^2AC_1}\rho+4\delta c^2A$ (for $k=1$ use $\lvert\zeta_1\rvert\le\rho$, for $k\ge2$ use $\lvert\zeta_1\rvert^{2-k}\le1$); $\lvert{\rm III}\rvert/D\le2\rho^k\tau_n(1+2c^2A)\le6\rho^k0.65^{n-k}(1+2c^2A)$. Hence
$$u(z)/D\le-\mu+4\delta(1+c^2A)+\frac{c^2AC_1}\rho+6\rho^k0.65^{n-k}(1+2c^2A)\le-\mu+\frac\mu4+\frac\mu4+\frac\mu4$$
by (K), (n3), (n5). $\square$

### 3.7 Area, conclusion, uniformity

By Proposition M, $\{u>0\}\cap B(\mathbf n,r)\subset\frac\varepsilon\rho\big(\overline D(0,\rho)\setminus\Omega_\rho\big)\subset\frac\varepsilon\rho\bigcup_mL_m$. Each $L_m\cap\overline D(0,\rho)$ lies in a rectangle $2\rho\times\pi$. With the area element $\le4\,dm$:
$$\operatorname{ratio}(u,B(\mathbf n,r))\le\frac{4(\varepsilon/\rho)^2\cdot2\pi k\rho}{4\pi\varepsilon^2/(1+\varepsilon^2)}=\frac{2k(1+\varepsilon^2)}\rho=\frac{4k(1+\varepsilon^2)}{\log n}\le\frac{4.04\,k}{\log n}.$$
$u\not\equiv0$: $\rho e^{i\psi_0}\in\Omega_\rho$ (its distance to the nearest line is $\rho\sin\frac\pi{2k}\ge\pi$), so $u<0$ at $z=\varepsilon e^{i\psi_0}$. This proves Theorem W. $\square$

*Uniformity in $r$.* $K,C_1,\mu,A,n_0$ depend only on $(c,k)$; every estimate used $\varepsilon\le\varepsilon_n$ only through (n2), and (B) holds on the whole cap $B(\mathbf n,c/n)\supset B(\mathbf n,r)$. The harmonic depends on $r$ (through $\varepsilon$), as it must (Lemma `lem:half`).

*Where each hypothesis enters.* $c<j_{k,1}$: only (B). Width $\pi$ and length $2\rho$ of each strip: (J1) holds from $\lvert\Im w\rvert=\pi/2$ on, i.e. NO widening of the strips is needed despite the vanishing of the background on the diameters; this is what gives the constant $4$ ($\times(1+\varepsilon_n^2)$). $\rho=\frac12\log n$: only the Taylor tail (the double-exponential growth rate $e^{\lvert\zeta\rvert}$ in (P2) is the Phragmén–Lindelöf-minimal one for a strip of width $\pi$, which is why $\rho=\frac12\log n$ is reachable, exactly as for $F_R$ in the paper).

---

## 4. W3 — VALID (consequence of W2)

For $k\ge1$ put $c^{(k)}=\frac12(j_{k-1,1}+j_{k,1})$ (with $j_{0,1}\approx2.405$); since $j_{k-1,1}<c^{(k)}<j_{k,1}$, $k(c^{(k)})=k$, and $c^{(k)}\to\infty$. Let $N_1=\max(n_0(c^{(1)},1),16)$ and $N_{k+1}=\max\big(N_k+1,\ n_0(c^{(k+1)},k+1),\ \lceil e^{e^{k+1}}\rceil\big)$. For $N_k\le n<N_{k+1}$ let $c_n=c^{(k)}$ and let $u_n$ be the harmonic of Theorem W with $r=c_n/n$. Then $u_n\in\mathcal H_n\setminus\{0\}$, $u_n(\mathbf n)=0$, $c_n\to\infty$ (each block is finite), and since $n\ge N_k\ge e^{e^k}$ for $k\ge2$ (and $k=1\le\log\log n$ for $n\ge16$), $k\le\log\log n$, so
$$\operatorname{ratio}(u_n,B(\mathbf n,c_n/n))\le\frac{4.04\,k}{\log n}\le\frac{4.04\log\log n}{\log n}\to0.\qquad\square$$
The growth of $c_n$ is not explicit (it is governed by $n_0(c,k)$, which in my proof is at least doubly exponential in $C_1(K,k)$); W3 claims none. The phrase "(not with a fixed $C$)" in W3 is a description, not a claim; I did not try to decide whether a fixed $C$ is possible with $c_n\to\infty$ (Problem `prob:large` of the paper remains open as far as this reconstruction goes).

---

## 5. Numerics (evidence only)

Scripts and outputs in `code_blindB/` (single-threaded; numpy/scipy/mpmath; total runtime about 1 minute). No proof depends on them.

**(a) Elementary inequalities** (`checks.py`, `checks_out.txt`): $\min(\cosh\frac x2-\frac{1+x}2)=0.0328>0$; $e^{-a}(2+\sqrt{2\pi/a})=0.9987$ at $a=\sqrt2$ and decreasing; $\sup_s$ of the bound for $(1+s)\lvert v\rvert/\beta_K$ is $11.12\le12$ (at $s\approx10.1$); the erfc bound of Lemma J(a) holds on $2\cdot10^5$ random points (max ratio $0.987$); the erf growth bound (max ratio $0.99999$); the product formula for $k\le11$ (error $10^{-14}$). **One side claim of my v1 draft was wrong and is corrected above:** $4.04/\log n\le8.1/\log\lambda_n$ fails for $n\le50$ and holds for $n\ge51$; the proof uses $n\ge2^{10}$ anyway. Lemma G (`geometry.py`, `geometry_out.txt`): on 14 132 random endpoints $\zeta_1\in\Omega_\rho$, $k\le8$, $\rho\in[2s_0,12s_0]$, all of (G1)–(G3) hold (deviations at rounding level, $5\cdot10^{-15}$; $\min\lvert\sin k\varphi_1\rvert\lvert\zeta_1\rvert/k=1.048>1$; no sign failure).

**(b) The jump function of Lemma J** (`jump.py`, `jump_K2_out.txt`, `jump_K3_out.txt`): $v$ computed by the singularity-free polar quadrature $v(w)=\frac1\pi\int_0^{2\pi}\!\int_0^\infty g(w-re^{i\theta})e^{-i\theta}dr\,d\theta$, cubic smoothstep $\chi$. At 67 points with $\lvert\Im w\rvert\ge\pi/2$, $\lvert\Re w\rvert\le14$, $\lvert\Im w\rvert\le7$: $\max(1+\lvert w\rvert)\lvert S-\operatorname{sgn}\Im w\rvert/\beta_K=4.29$ ($K=2$), $4.70$ ($K=3$), against the proved $32$; $\max\lvert v\rvert/\beta_K=0.046$ (proved $\le1$); $\max(1+\lvert w\rvert)\lvert v\rvert/\beta_K=0.21$ (proved $\le12$). Holomorphy of $S=G-v$ inside the gluing bands, where $\lvert\bar\partial G\rvert=\lvert g\rvert$ reaches $1.5\cdot10^{-3}$: $\lvert\bar\partial S\rvert\le4\cdot10^{-6}$ (finite differences, $h=10^{-3}$, at the level of the quadrature error). This confirms the sign convention $v=g*\frac1{\pi z}$.

**(c) Evaluator cross-checks** (`crosscheck.py`, `crosscheck_out.txt`): the series for $F_{n,j}$ agrees with `hyp2f1` to $9\cdot10^{-48}$ and $z^jF_{n,j}(\xi)$ with the closed form of `lem:closed` (via Ferrers functions) to $5\cdot10^{-48}$. The float64 FFT summation used in (d) agrees with direct 60-digit summation, in units of $u\rho/\varepsilon$, to $1.3\cdot10^{-8}$ ($k=1$, $c=3.5$) and to $5.4\cdot10^{-7}$ ($k=2$, $c=5.1$, on the circle through the extremal off-strip point, where $u\rho/\varepsilon=-1.74\cdot10^{-4}$). So every sign in the tables below is robust; the smallest value used, $-1.3\cdot10^{-5}$ at $k=2$, $c=5.2$, is about 25 times that error. Direct summation also shows the expected picture: $u\approx$ background off the strips, and $\lvert u\rvert\rho/\varepsilon$ up to $8\cdot10^7$ ($k=1$) and $10^{10}$ ($k=2$) inside them.

**(d) Sign pattern of actual degree-$n$ harmonics** (`sign_surrogate.py`, `sign_k1_out.txt`, `sign_k2_out.txt`). $u=T_n[f_N]$ with $f(t)=it^k\prod_{m<k}\Phi(e^{im\pi/k}\rho t/\varepsilon)$, i.e. the construction of §3 with the bare entire function $\Phi=\operatorname{erf}(-iK\sinh\frac w2)$ in place of $S$ (legitimate for this test because $\rho<3\pi/2$: on $\overline D(0,\rho)$ the correction $v$ is not needed). Taylor coefficients by a 2048-point DFT at 60 digits, truncation where $\lvert\sigma_j\rvert\rho^j<10^{-30}\max$, polar grid $36\times720$ of $B(\mathbf n,c/n)$, sums by FFT with a hi/lo split of 60-digit coefficients. "max off" = maximum of $u\rho/\varepsilon$ over grid points off the closed strips.

$k=1$, $K=3$, $\rho=2.5$, $N=343$, strips occupy $74.5\%$ of the cap ($n=600$; the $n=1000$ values, computed for $c\in\{3.5,3.7,3.8,3.9,4.1\}$, agree to within $0.001$, with the same signs):

| $c$ | 1.0 | 2.0 | 2.4 | 2.8 | 3.2 | 3.5 | 3.7 | 3.8 | **3.9** | 4.1 | 4.5 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| max off | $-2.80$ | $-1.89$ | $-1.45$ | $-1.00$ | $-0.578$ | $-0.294$ | $-0.125$ | $-0.047$ | $\mathbf{+0.027}$ | $+0.177$ | $+0.480$ |
| fraction $\{u>0\}$ | .200 | .204 | .205 | .207 | .211 | .213 | .215 | .216 | .231 | .293 | .381 |

$k=2$, $K=2$, $\rho=3.5$, $N=496$, $n=1000$, strips occupy $84.6\%$ of the cap:

| $c$ | 4.0 | 4.5 | 4.8 | 5.0 | 5.1 | 5.2$^*$ | **5.4** | 5.8 |
|---|---|---|---|---|---|---|---|---|
| max off | $-2.0\mathrm e{-3}$ | $-1.1\mathrm e{-3}$ | $-6.3\mathrm e{-4}$ | $-3.2\mathrm e{-4}$ | $-1.7\mathrm e{-4}$ | $-1.3\mathrm e{-5}$ | $\mathbf{+2.7e{-4}}$ | $+6.8\mathrm e{-4}$ |
| fraction $\{u>0\}$ | .315 | .322 | .327 | .332 | .335 | .339 | .383 | .433 |

$^*$For $c=5.2$ the outermost grid radius is $n\vartheta=5.128<j_{2,1}=5.1356$, so the grid does not sample the thin annulus beyond $j_{2,1}$; the sign change is between $5.1$ and $5.4$.

What this shows: the sign mechanism of Proposition M works for actual spherical harmonics well beyond $j_{0,1}\approx2.405$ (one diameter, up to $c=3.8$) and beyond $j_{1,1}\approx3.832$ (two diameters, up to $c=5.1$), and it breaks exactly where the background $-F_{n,k}$ changes sign ($j_{1,1}$, resp. $j_{2,1}$), as W4 predicts for vein patterns. What it does not show: the $1/\log n$ asymptotics (here $\rho$ is fixed and the strips occupy most of the cap), or anything in the regime of the proof's constants ($K$ from (K), $\rho=\frac12\log n$).

---

## 6. Notes for the coordinator / auditor (no knowledge of the constructor's proof)

1. My jump function is a single erf composed with $\sinh(w/2)$, glued to the constants $\pm1$ by a cut-off in $\Im w$ and made entire by one $\bar\partial$-correction (a Cauchy transform); the orientation in the task file speaks of "glued erf-type functions". The claims do not depend on the gluing method, but the error bound must have the decay of (J1) or an equivalent substitute (point 2).
2. The two points I would check first in any written proof of W1/W2: (a) whether the error of the jump function is shown to be $o(\text{margin})$ next to the diameters, where the margin is only $\asymp1/\lvert\zeta\rvert$ relative (a uniform error $\kappa$ forces $\kappa=o(1/\log n)$, see the remark after Lemma J); (b) for $k\ge2$, the near-origin overlap of the strips: the path from $0$ necessarily crosses a region where the product $S_k$ is of size $C(K,k)$, and it must be paid for by the factor $\lambda_n\varepsilon^2/\rho^2$ of the kernel integral (here (n3)).
3. W4 is stronger than stated: the $o(1)$ is $O(c^3/n^2)$, uniformly in $w$ and $\alpha$.
4. The constant $4.04$ (resp. $4.04k$) corresponds exactly to closed strips of width $\pi$ (in $\zeta=\rho z/\varepsilon$) along $k$ full diameters, $\rho=\frac12\log n$, and $1+\varepsilon_n^2\le1.01$. Any written proof that needs wider strips (e.g. width $\pi+O(\sqrt{\log\log n})$ because of a uniform jump error) gives $4.04(1+o(1))$, not $4.04$, unless it also adjusts $\rho$.

## 7. Checklist of the points of attention in the task

| Point | Where handled |
|---|---|
| Uniformity in $r\in(0,c/n]$ | §3.7: all constants depend on $(c,k)$ only; $\varepsilon\le\varepsilon_n$ enters only via (n2); (B) holds on the whole cap $B(\mathbf n,c/n)$. |
| Background sign on the whole cap | §3.1, (B): exact identity (3.1) $T_n[\pm it^k]=-2F_{n,k}(\xi)\lvert\Im z^k\rvert$ and the uniform limit $F_{n,k}\to\Lambda_k>0$ on $[0,c]$, $c<j_{k,1}$. |
| Entire approximation of sign functions, error bounds | Lemma J (explicit erfc tail bound, explicit Cauchy-transform bounds with constants $1$ and $12$, final constant $32\beta_K$, decay $1/(1+\lvert w\rvert)$), Lemma P (products), §5(b) numerics. |
| Area of the positive set | §3.7: positive set inside the closed strips, no widening; ratio $\le2k(1+\varepsilon^2)/\rho$. |
| Barta-type comparison | §1 Steps 5–7 (self-contained ground-state substitution, metric comparison with explicit $\mathrm{sinc}(c/n)$, sector test function). |
| Constants | $4.04=4\cdot1.01$; $8.1$ needs $n\ge51$ (true for $n\ge n_0$); (K), (n1)–(n5) explicit up to the qualitative thresholds $n_1$ (Lemma B1) and $J(k,K)$. |
