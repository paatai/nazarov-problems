# Blind reconstruction A — polygon-lebesgue (claims P1–P4)

Role: blind reconstructor, **level 1** (only the hypotheses and claimed conclusions P1–P4 were given; no lemma statements, no proofs).
Author line: Curated by Paata Ivanisvili.
Read: `targets/ROLES.md`; `NOTE.md` §§1–3 only; the NP draft `kkr.tex` (archived English draft, fetched to `/tmp`, read in full).
Not read: `constructor_A.md`, `code_A/`, `NOTE.md` §§4–6, any other `audit*`/`blind*` file, `AUDIT.md`.
Code: `code_blindA/` (numerics are evidence only, never proof).

## 0. Verdicts (level 1)

| claim | verdict | key idea of the independent reconstruction |
|---|---|---|
| P1 | **VALID** | discrete Fourier transform of $r\mapsto r/q$ on $\mathbb Z/q\mathbb Z$ |
| P2 | **VALID** | peak domains of radius $\rho_k=1/(\lvert k\rvert Y)$, $Y=8L^2/c$; on them the background is bounded termwise (pair sums $O(L^3/c)$); off them $\lvert S\rvert\le 6.6L^3/c$ pointwise, and the Boole/Kolmogorov weak-type bound turns this into $\int_{\rm off}\lvert S\rvert=O(L\log(L/c))$ |
| P3 | **VALID** | NP's reduction $\lvert I_\lambda(\alpha)-I_\lambda(p_n/q_n)\rvert\le C\log\lambda$ plus P2 for $p_n/q_n$ with $c=1/(A_n+2)$ (best approximation for the convergent) |
| P4 | **VALID** | (a), (b) from P3; (c) "if" is (b), "only if" is NP Proposition (4) (proof in draft §5 checked line by line); (d) $\mu=2$ a.e. (Borel–Cantelli) plus (b) |

All four rest on P2; P2's proof (§3) is self-contained apart from standard facts (Fatou/Poisson representation of bounded
harmonic functions, elementary trigonometric bounds). Comparing with the constructor's written proof is left to the
coordinator, because this role was not allowed to read it.

Throughout, $\log$ is natural, $N:=\lambda+1$, $\mathbb T=\mathbb R/\mathbb Z$, $\|x\|$ = distance to $\mathbb Z$, $C,C_1,\dots$ are absolute constants.

---

## 1. Elementary facts

**(F1)** $D_\lambda(x)=\sum_{v=0}^{\lambda}e(vx)=\dfrac{1-e(Nx)}{1-e(x)}$, $\lvert D_\lambda(x)\rvert=\Bigl\lvert\dfrac{\sin\pi Nx}{\sin\pi x}\Bigr\rvert\le\min\Bigl(N,\dfrac1{2\|x\|}\Bigr)$ (as $\lvert\sin\pi x\rvert\ge2\|x\|$).

**(F2)** There is an absolute $C_1$ such that for $1/N\le\rho\le1/2$:
$\Bigl\lvert\int_{-\rho}^{\rho}\lvert D_\lambda\rvert-\frac4{\pi^2}\log(N\rho)\Bigr\rvert\le C_1$; for $0<\rho<1/N$, $0\le\int_{-\rho}^{\rho}\lvert D_\lambda\rvert\le2N\rho$; and
$\int_0^1\lvert D_\lambda\rvert\le\frac4{\pi^2}\log N+C_1$.

*Proof.* $g(x)=1/\sin(\pi x)-1/(\pi x)$ is continuous on $[0,1/2]$ ($g(0^+)=0$), so $0\le g\le C_2:=1-2/\pi$ (it is increasing,
because $\sin^2y\ge y^2\cos y$ on $[0,\pi/2]$: $\phi(y)=\sin y/\sqrt{\cos y}-y$ has $\phi(0)=0$, $\phi'=\frac{1+\cos^2y}{2\cos^{3/2}y}-1\ge0$ by AM–GM).
$\int_0^{1/N}\lvert D_\lambda\rvert\le1$. On $[1/N,\rho]$, $\lvert D_\lambda\rvert=\lvert\sin\pi Nx\rvert(\frac1{\pi x}+g)$, so
$\int_{1/N}^{\rho}\lvert D_\lambda\rvert=\frac1\pi\int_\pi^{\pi N\rho}\frac{\lvert\sin u\rvert}u\,du+O(1)$.
With $h(u)=\lvert\sin u\rvert-\frac2\pi$ ($\pi$-periodic, mean $0$, primitive $H$ bounded by $2$), $\int_\pi^X\frac{h}{u}=\frac{H(X)}X+\int_\pi^X\frac{H}{u^2}=O(1)$,
so $\int_\pi^X\frac{\lvert\sin u\rvert}u=\frac2\pi\log\frac X\pi+O(1)$. Doubling (evenness) gives the claim; $\rho=1/2$ gives the last bound. ∎

**(F3) Separated points.** If $P\subset\mathbb T$ is $\delta$-separated and $x\in\mathbb T$, the $m$-th smallest distance $d_m$ from $x$ to $P$
satisfies $d_m\ge(m-1)\delta/2$ (an arc of length $2r$ holds $\le 2r/\delta+1$ points of $P$). If moreover $P\cup\{x\}$ is
$\delta$-separated, $x\notin P$, then $d_m\ge m\delta/2$. Consequently:
(a) $\sum_{y\in P}\|x-y\|^{-1}\le\frac2\delta(1+\log\lvert P\rvert)$ when $P\cup\{x\}$ is $\delta$-separated;
(b) if all distances are $\ge\eta$: $\sum_{y\in P}\|x-y\|^{-1}\le\frac2\eta+\frac2\delta\log\lvert P\rvert$ (use $\eta$ for $m=1,2$ and $d_m\ge(m-1)\delta/2$ for $m\ge3$).

**(F4) Periodic Boole identity.** Let $a_k>0$, $A=\sum a_k$, $\varphi_k\in\mathbb T$ distinct, $f(t)=\sum_k a_k\cot\pi(t-\varphi_k)$. Then for $s\in\mathbb R$,
$\lvert\{t:f(t)>s\}\rvert=\frac12-\frac1\pi\arctan\frac sA$. In particular $\lvert\{\lvert f\rvert>s\}\rvert\le\frac{2A}{\pi s}$ for $s>0$.

*Proof.* $F(z)=\sum_k a_k\frac{\zeta_k+z}{\zeta_k-z}$ ($\zeta_k=e(\varphi_k)$) is rational, $\operatorname{Re}F=\sum a_k\frac{1-\lvert z\rvert^2}{\lvert\zeta_k-z\rvert^2}>0$ on $\mathbb D$,
and for $t\ne\varphi_k$: $\frac{e(\varphi)+e(t)}{e(\varphi)-e(t)}=i\cot\pi(t-\varphi)$, so $F(e(t))=if(t)$. $U=\frac1\pi\operatorname{Arg}(F-is)$ is harmonic on
$\mathbb D$ with values in $(-\frac12,\frac12)$ and extends continuously to $\partial\mathbb D$ except at the finitely many points
$\{\varphi_k\}\cup\{f=s\}$ ($f$ is strictly decreasing between consecutive poles), with boundary value $\frac12\operatorname{sgn}(f(t)-s)$.
A bounded harmonic function is the Poisson integral of its a.e. boundary values, so
$-\frac1\pi\arctan\frac sA=U(0)=\frac12(\lvert\{f>s\}\rvert-\lvert\{f<s\}\rvert)$, which gives the identity. Apply it with $\pm s$. ∎
(Numerically confirmed to 5 digits: `code_blindA/check_tools.py`, (T1).)

**(F5) Weak type for complex weights.** For $b_k\in\mathbb C$ and $f_b=\sum b_k\cot\pi(t-\varphi_k)$:
$\lvert\{\lvert f_b\rvert>s\}\rvert\le\frac{8\sqrt2}{\pi}\frac{\sum\lvert b_k\rvert}{s}\le3.61\frac{\sum\lvert b_k\rvert}{s}$.
(Split $b_k$ into real and imaginary parts and each of those into positive and negative parts, and apply (F4) four times at level $s/4$:
the total is at most $\frac{8}{\pi s}\sum(\lvert\operatorname{Re}b_k\rvert+\lvert\operatorname{Im}b_k\rvert)$.)

---

## 2. P1 — exact formula: **VALID**

For $v\in\mathbb Z$, $\{pv/q\}=h(pv\bmod q)$ with $h(r)=r/q$ on $\{0,\dots,q-1\}$. Fourier inversion on $\mathbb Z/q\mathbb Z$:
$h(r)=\sum_{j=0}^{q-1}\hat h(j)e(jr/q)$, $\hat h(j)=\frac1q\sum_{r}\frac rq e(-jr/q)$. $\hat h(0)=\frac{q-1}{2q}$. For $j\ne0$ put $z=e(-j/q)\ne1$, $z^q=1$:
$(z-1)\sum_{r=0}^{q-1}rz^r=(q-1)z^q-\sum_{r=1}^{q-1}z^r=(q-1)+1=q$, so $\hat h(j)=\frac1{q(e(-j/q)-1)}$. Hence
$\{pv/q\}=\frac{q-1}{2q}+\sum_{j=1}^{q-1}\frac{e(jpv/q)}{q(e(-j/q)-1)}$; multiply by $e(vt)$ and sum over $0\le v\le\lambda$:
$S_\lambda=\frac{q-1}{2q}D_\lambda(t)+\sum_j\frac{D_\lambda(t+jp/q)}{q(e(-j/q)-1)}$. Substituting $j=q-k$ gives $e(-j/q)=e(k/q)$ and $D_\lambda(t+(q-k)p/q)=D_\lambda(t-kp/q)$
(1-periodicity), which is P1. (Coprimality is not needed for the identity.) Numerical check to $10^{-10}$: `check_P1_and_quadrature.py`. ∎

Re-indexing $k\in(q/2,q)$ as $k-q$, P1 reads
$$S_\lambda(p/q;t)=c_0D_\lambda(t)+\sum_{k\in K_q}c_kD_\lambda(t-\theta_k),\qquad K_q=\{k\in\mathbb Z:-\tfrac q2<k\le\tfrac q2,\ k\ne0\},\ \theta_k=\tfrac{pk}q,\ c_k=\tfrac1{q(e(k/q)-1)} .\tag{2.1}$$
Here $c_0=\frac{q-1}{2q}<\frac12$ and $\lvert c_k\rvert=\frac1{2q\sin(\pi\lvert k\rvert/q)}$, hence for $k\in K_q$
$$\frac1{2\pi\lvert k\rvert}\le\lvert c_k\rvert\le\min\Bigl(\frac1{4\lvert k\rvert},\ \frac1{2\pi\lvert k\rvert}+\frac{C_2}{2q}\Bigr)\tag{2.2}$$
($\sin y\le y$; $\sin(\pi x)\ge2x$ on $[0,\frac12]$; $1/\sin y\le1/y+C_2$).

---

## 3. P2 — rational model: **VALID**

Hypotheses: $(p,q)=1$, $q\ge2$, $0<c\le1$, and (D) $\|pd/q\|\ge c/\lvert d\rvert$ for $0<\lvert d\rvert<q$. $L=\log q+2$, integer $\lambda\ge2$.
Target $T:=\frac2{\pi^3}[\log^2\lambda-(\log^+(\lambda/q))^2]$. Claim: $\lvert I_\lambda(p/q)-T\rvert\le C(\log\lambda+L)(\log L+\log\frac1c)$.

### 3.1 Two reductions
* **Trivial case $\log(1/c)>L$.** By (2.1), (2.2), (F2): $I_\lambda\le(\frac12+\sum_{K_q}\frac1{4\lvert k\rvert})(\frac4{\pi^2}\log N+C_1)\le CL\log\lambda$, and
  $0\le T\le\frac2{\pi^3}\cdot2\log\lambda\min(\log\lambda,\log q)\le CL\log\lambda$
  (if $\lambda\ge q$: $\log^2\lambda-\log^2(\lambda/q)=\log q(2\log\lambda-\log q)$). So $\lvert I_\lambda-T\rvert\le CL\log\lambda\le C(\log\lambda+L)\log\frac1c$.
  **Henceforth $\log(1/c)\le L$.**
* **Removing $k=0$.** Put $S'=\sum_{k\in K_q}c_kD_\lambda(t-\theta_k)$, $I'=\int_0^1\lvert S'\rvert$. By (F2), $\lvert I_\lambda-I'\rvert\le c_0\|D_\lambda\|_1\le\frac2{\pi^2}\log N+C_1$.

### 3.2 Bookkeeping
* $\Lambda:=\sum_{k\in K_q}\lvert c_k\rvert\le\frac12H_{\lfloor q/2\rfloor}\le\frac12(1+\log\frac q2)\le\frac L2$, and $\Lambda\ge\lvert c_1\rvert\ge\frac1{2\pi}$.
* Separation: for distinct $k,k'\in K_q$, $0<\lvert k-k'\rvert<q$, so by (D), $d(k,k'):=\|\theta_k-\theta_{k'}\|\ge\frac c{\lvert k-k'\rvert}\ge\frac c{\lvert k\rvert+\lvert k'\rvert}$.
* Blocks $B_j=\{k\in K_q:2^j\le\lvert k\rvert<2^{j+1}\}$, $0\le j\le J:=\lfloor\log_2(q/2)\rfloor$; $\lvert B_j\rvert\le2^{j+1}$; $J_1:=J+1\le\log_2q\le1.45L$.
  For $k\in B_i,k'\in B_j$, $i\le j$, $k\ne k'$: $d(k,k')>\delta_j:=c\,2^{-j-2}$. So $\{\theta_k:k\in B_j\}\cup\{\theta_{k_0}\}$ is $\delta_j$-separated for any $k_0\in\bigcup_{i\le j}B_i$.

### 3.3 Peak domains
$Y:=8L^2/c\ (\ge32/c)$, $\rho_k:=\frac1{\lvert k\rvert Y}\le\frac c{32\lvert k\rvert}$, $U_k:=\{t:\|t-\theta_k\|<\rho_k\}$ ($k\in K_q$), $U:=\bigcup U_k$, $F:=\mathbb T\setminus U$.
* (U1) If $k\ne k'$, $\lvert k'\rvert\ge\lvert k\rvert$: $d(k,k')\ge\frac c{2\lvert k'\rvert}\ge16\rho_{k'}$, so $U_{k'}$ lies at distance $\ge\frac{15}{16}d(k,k')$ from $\theta_k$. In particular $U_k\cap U_{-k}=\emptyset$.
* (U2) For $t\in U$ let $\kappa(t)$ be the index with $t\in U_k$ and $\lvert k\rvert$ maximal (unique by (U1)); $V_k:=\{t\in U:\kappa(t)=k\}$.
  The $V_k$ are disjoint, $V_k\subset U_k$, $\bigcup V_k=U$, and $U_k\setminus V_k\subset\bigcup_{\lvert k'\rvert>\lvert k\rvert}U_{k'}$.
* Background: $B_k(t):=S'(t)-c_kD_\lambda(t-\theta_k)$, $\lvert B_k(t)\rvert\le\sum_{k'\ne k}\frac{\lvert c_{k'}\rvert}{2\|t-\theta_{k'}\|}$ by (F1).

### 3.4 Lemma A (pair sum). $\Sigma_2:=\sum_{k\ne k'\in K_q}\frac1{\lvert k\rvert\lvert k'\rvert d(k,k')}\le\frac{56}cJ_1^3$.
*Proof.* By symmetry $\Sigma_2\le2\sum_{i\le j}\sum_{k\in B_i}\frac1{\lvert k\rvert}\sum_{k'\in B_j\setminus\{k\}}\frac1{\lvert k'\rvert d(k,k')}$. By §3.2 and (F3a),
$\sum_{k'\in B_j\setminus\{k\}}\frac1{d(k,k')}\le\frac{2^{j+3}}c(1+(j+1)\log2)$; with $\frac1{\lvert k'\rvert}\le2^{-j}$ and $\sum_{k\in B_i}\frac1{\lvert k\rvert}\le2$ the $(i,j)$ term is
$\le\frac{16}c(1+(j+1)\log2)\le\frac{27.2}c(j+1)$. Summing over $i\le j\le J$: $\le\frac{27.2}c\sum_{m=1}^{J_1}m^2\le\frac{27.2}cJ_1^3$; double it. ∎

### 3.5 Lemma B (parents). Let $P(k'):=\{k\in K_q\setminus\{k'\}:d(k,k')<2\rho_k\}$. Then $k\in P(k')\Rightarrow\lvert k'\rvert>15\lvert k\rvert$, and
$\Sigma_3:=\sum_{k'}\lvert c_{k'}\rvert\sum_{k\in P(k')}\log\frac{3\lvert k'\rvert}{\lvert k\rvert}\le\frac{32}{cY}J_1^3+2.5J_1$.
*Proof.* $\frac c{\lvert k\rvert+\lvert k'\rvert}\le d<2\rho_k\le\frac c{16\lvert k\rvert}$ gives $\lvert k'\rvert>15\lvert k\rvert$, so $k\in B_i$, $k'\in B_j$ with $j>i$. For fixed $k\in B_i$ the $k'\in B_j$
with $d(k,k')<2\rho_k$ lie in an arc of length $4\rho_k\le2^{2-i}/Y$ and are $\delta_j$-separated: at most $\frac{2^{j+4-i}}{cY}+1$ of them, each contributing
$\le2^{-j-2}\log(3\cdot2^{j+1-i})\le2^{-j-2}(j-i+3)$. Summing over $k\in B_i$: $\le(\frac8{cY}+2^{i-j-1})(j-i+3)$. Summing over $0\le i<j\le J$:
$\frac8{cY}\sum_j\sum_{m=1}^{j}(m+3)\le\frac{32}{cY}J_1^3$ and $\sum_j\sum_{m\ge1}2^{-m-1}(m+3)=2.5J_1$. ∎

### 3.6 Lemma C (background on the domains). $E_B:=\sum_k\int_{V_k}\lvert B_k\rvert\le\frac{0.77}Y\Sigma_2+\Sigma_3\le33L$.
*Proof.* $E_B\le\sum_{k'}\lvert c_{k'}\rvert\int_{W_{k'}}\frac{dt}{2\|t-\theta_{k'}\|}$ with $W_{k'}=\bigcup_{k\ne k'}V_k$. By (U2), a point of $V_k$ ($k\ne k'$) lies either in $U_k\setminus U_{k'}$
or in $U_k$ with $\lvert k\rvert>\lvert k'\rvert$. Hence $\int_{W_{k'}}\le\sum_{k\ne k'}\int_{U_k\setminus U_{k'}}+\sum_{\lvert k''\rvert>\lvert k'\rvert}\int_{U_{k''}}$, and:
(i) $k\notin P(k')$: on $U_k$, $\|t-\theta_{k'}\|\ge d(k,k')/2$, so the integral is $\le\frac{2\rho_k}{d(k,k')}=\frac2{\lvert k\rvert Yd(k,k')}$;
(ii) $k\in P(k')$: $U_k\setminus U_{k'}\subset\{\rho_{k'}\le\|t-\theta_{k'}\|<3\rho_k\}$, so the integral is $\le\log\frac{3\rho_k}{\rho_{k'}}=\log\frac{3\lvert k'\rvert}{\lvert k\rvert}$;
(iii) $\lvert k''\rvert>\lvert k'\rvert$: by (U1) the integral is $\le\frac{16/15}{\lvert k''\rvert Yd(k',k'')}$.
With $\lvert c_{k'}\rvert\le\frac1{4\lvert k'\rvert}$, (i)+(iii) give $\le\frac{2+16/15}{4Y}\Sigma_2$, and (ii) gives $\Sigma_3$. Numerically:
$\frac{0.77\cdot56+32}{cY}J_1^3+2.5J_1=\frac{75.2}{8L^2}J_1^3+2.5J_1\le28.7L+3.7L$. ∎

### 3.7 Lemma D (overlap loss). $E_U:=\sum_k\int_{U_k\setminus V_k}\lvert c_kD_\lambda(t-\theta_k)\rvert\le\frac{0.27}Y\Sigma_2\le5.8L$.
*Proof.* By (U2) and (U1): $\le\sum_k\lvert c_k\rvert\sum_{\lvert k'\rvert>\lvert k\rvert}\int_{U_{k'}}\frac{dt}{2\|t-\theta_k\|}\le\sum_k\frac1{4\lvert k\rvert}\sum_{k'}\frac{16/15}{\lvert k'\rvert Yd(k,k')}$. ∎

### 3.8 Lemma E (far field). (a) $\sup_F\lvert S'\rvert\le Z_0:=\frac{J_1Y}2+\frac{0.7J_1^2}c\le\frac{6.6L^3}c$. (b) $\lvert\{\lvert S'\rvert>y\}\rvert\le\min(1,15\Lambda/y)$ for all $y>0$.
(c) $\int_F\lvert S'\rvert\le7.5L(1+2\log L+\log\frac1c)$.
*Proof.* (a) For $t\in F$ and each block, $\|t-\theta_k\|\ge\rho_k\ge\eta_j:=2^{-j-1}/Y$ for $k\in B_j$, and the block is $\delta_j$-separated, so by (F3b)
$\sum_{k\in B_j}\frac{\lvert c_k\rvert}{2\|t-\theta_k\|}\le\frac1{8\cdot2^j}\bigl(2^{j+2}Y+\frac{2^{j+3}}c(j+1)\log2\bigr)=\frac Y2+\frac{(j+1)\log2}c$; sum over $j$.
(b) By (F1), $c_kD_\lambda(t-\theta_k)=c_kG(t-\theta_k)-e(Nt)c_k\omega_kG(t-\theta_k)$ with $G(x)=\frac1{1-e(x)}=\frac12+\frac i2\cot\pi x$, $\omega_k=e(-N\theta_k)$. So
$\lvert S'\rvert\le\Lambda+\frac12(\lvert f_1\rvert+\lvert f_2\rvert)$, where $f_1=\sum c_k\cot\pi(t-\theta_k)$ and $f_2=\sum c_k\omega_k\cot\pi(t-\theta_k)$. For $y\ge2\Lambda$, $\lvert S'\rvert>y$ forces
$\lvert f_1\rvert>y/2$ or $\lvert f_2\rvert>y/2$, and by (F5) the measure is $\le2\cdot3.61\Lambda/(y/2)\le15\Lambda/y$. For $y<2\Lambda$ the bound exceeds 1.
(c) Layer cake: $\int_F\lvert S'\rvert\le\int_{\{\lvert S'\rvert\le Z_0\}}\lvert S'\rvert\le\int_0^{Z_0}\min(1,\frac{15\Lambda}y)dy\le15\Lambda(1+\log^+\frac{Z_0}{15\Lambda})$. The map $x\mapsto x(1+\log^+(Z/x))$
is increasing and $\Lambda\le L/2$, which gives $\le7.5L(1+\log^+\frac{6.6L^2}{7.5c})$. ∎
(Observed weak-type constant: $\sup_y y\lvert\{\lvert S'\rvert>y\}\rvert/\Lambda\approx0.3$–$0.4$, against the bound 15; (T2) in `check_tools.out`.)

### 3.9 Main term
For $N\rho_k\ge1$, (F2) and (2.2) give
$\frac1{2\pi\lvert k\rvert}\bigl(\frac4{\pi^2}\log(N\rho_k)-C_1\bigr)\le\lvert c_k\rvert\int_{U_k}\lvert D_\lambda(t-\theta_k)\rvert\le\bigl(\frac1{2\pi\lvert k\rvert}+\frac{C_2}{2q}\bigr)\bigl(\frac4{\pi^2}\log(N\rho_k)+C_1\bigr)$
(for the left inequality use $\int\ge0$ first). For $N\rho_k<1$, i.e. $\lvert k\rvert>N/Y$, the domain term is $\le\frac1{4\lvert k\rvert}2N\rho_k$, and these sum to $\le2$.
Let $\Phi(K)=\log N\log K-\frac12\log^2K$, which is increasing on $[1,N]$. For integers $1\le K\le N$:
$\sum_{k\le K}\frac{\log(N/k)}k=\Phi(K)+E_1$ with $\lvert E_1\rvert\le1.1\log N+0.74$ (from $H_K=\log K+\gamma+\varepsilon_K$, and from $x\mapsto\log x/x$ being unimodal with maximum $1/e$).
With $K^*=\min(q/2,N)$ one checks $\lvert\frac4{\pi^3}\Phi(K^*)-T\rvert\le C(\log N+1)$ in all three cases $q/2\ge N$; $q\le\lambda$; $\lambda<q<2N$
(there $\log^2(2N/q)\le\log^23$). Also $\Phi(\lfloor K^*\rfloor)\ge\Phi(K^*)-\log2\log N$.

### 3.10 Upper bound
$I'=\sum_k\int_{V_k}\lvert S'\rvert+\int_F\lvert S'\rvert\le\sum_k\lvert c_k\rvert\int_{U_k}\lvert D_\lambda(\cdot-\theta_k)\rvert+E_B+\int_F\lvert S'\rvert$. By §3.9 the first sum is
$\le\frac4{\pi^3}\sum_{1\le k\le\min(q/2,N/Y)}\frac{\log(N/(kY))}k+0.08\log N+C_1\Lambda+2\le\frac4{\pi^3}\sum_{k\le\lfloor K^*\rfloor}\frac{\log(N/k)}k+C(\log N+L)\le T+C(\log N+L)$.
With Lemmas C and E: $I'\le T+C(\log N+L)+33L+7.5L(1+2\log L+\log\frac1c)$.

### 3.11 Lower bound
The $V_k$ are disjoint, so $I'\ge\sum_k\int_{V_k}\lvert S'\rvert\ge\sum_k\lvert c_k\rvert\int_{U_k}\lvert D_\lambda(\cdot-\theta_k)\rvert-E_U-E_B$. With $K_0=\min(\lceil q/2\rceil-1,\lfloor N/Y\rfloor)$, for which both $\pm k\in K_q$ when $k\le K_0$:
$I'\ge\frac4{\pi^3}\sum_{k\le K_0}\frac{\log(N/(kY))}k-\frac{C_1}\pi L-39L$. Now $\sum_{k\le K_0}\frac{\log(N/(kY))}k=\sum_{k\le\lfloor K^*\rfloor}\frac{\log(N/k)}k-R-\log Y\,H_{K_0}$.
The removed part satisfies $R\le\log N$ when $K_0=\lceil q/2\rceil-1$ (one term, $k=q/2$), and $R\le\log Y(\log Y+1)$ otherwise (all removed $k$ exceed $N/Y$, so $\log(N/k)<\log Y$).
Also $\log Y\,H_{K_0}\le\log Y(1+\min(\log q,\log N))$. Hence
$I'\ge T-C(\log N+L)-\frac4{\pi^3}\log Y\,(\log Y+2+\min(L,\log N))$.

### 3.12 Conclusion
$\log Y=\log8+2\log L+\log\frac1c\le6(\log L+\log\frac1c)$ (using $\log8\le3.1\log L$ for $L\ge2$). In the non-trivial case $\log Y\le2.08+2\log L+L\le3L$, so
$\log Y(\log Y+2+\min(L,\log N))\le5L\log Y\le30L(\log L+\log\frac1c)$. Together with §3.1 ($\log N\le1.6\log\lambda$):
$$\Bigl\lvert I_\lambda(p/q)-\tfrac2{\pi^3}\bigl[\log^2\lambda-(\log^+\tfrac\lambda q)^2\bigr]\Bigr\rvert\le C(\log\lambda+L)\Bigl(\log L+\log\tfrac1c\Bigr),\quad C\ \text{absolute}.\qquad∎$$

**Remarks.** (1) The $\log L+\log(1/c)$ loss is an artifact of the choice of $\rho_k$: the domains are shrunk by the factor $Y$, which is polylogarithmic.
The numerics in §6 suggest that the true error is $O(\log\lambda)$, possibly $O(1)$ at $\lambda\approx q$.
(2) For $\lambda=\ell q-1$, P2 gives $I=\frac4{\pi^3}\log q\log\ell+\frac2{\pi^3}\log^2q+O(\cdot)$. This is consistent with NP §5, whose additive constant
$\mathrm{const}(q)$ P2 therefore identifies as $\frac2{\pi^3}\log^2q+O(L(\log L+\log\frac1c))$ under (D).

---

## 4. P3 — irrational $\alpha$: **VALID**

**4.1 NP's reduction (re-proved).** Let $q_n\le\lambda<q_{n+1}$ and $\gamma=\alpha-p_n/q_n$. Since $\alpha\notin\mathbb Q$, $\lvert\gamma\rvert=\frac1{q_n(\alpha_{n+1}q_n+q_{n-1})}<\frac1{q_nq_{n+1}}$, so $\lvert\gamma\rvert v<1/q_n$ for $0\le v\le\lambda$.
Write $\{p_nv/q_n\}=r/q_n$ with $0\le r\le q_n-1$. If $\gamma>0$: $0\le r/q_n+\gamma v<1$, so $\{\alpha v\}=\{p_nv/q_n\}+\gamma v$. If $\gamma<0$, the same holds unless $r=0$ and $v\ge1$, in which case
$\{\alpha v\}=1+\gamma v$. Hence $S_\lambda(\alpha)=S_\lambda(p_n/q_n)+\gamma\sum_{v\le\lambda}ve(vt)+[\gamma<0]\sum_{1\le u\le\lambda/q_n}e(uq_nt)$. Now
$\sum_vve(vt)=\lambda D_\lambda-\sum_{u=0}^{\lambda-1}D_u$ has $L^1$ norm $\le2\lambda(\frac4{\pi^2}\log N+C_1)$, and $\lvert\gamma\rvert<\frac1{q_n\lambda}$. The last sum has the same $L^1$ norm as
$\sum_{u=1}^{U}e(us)$, namely $\le C\log(U+2)$. So $\lvert I_\lambda(\alpha)-I_\lambda(p_n/q_n)\rvert\le C\log\lambda$.

**4.2 Diophantine lemma.** For $\beta=p_n/q_n=[a_0;a_1,\dots,a_n]$ and $0<d<q_n$: $\|d\beta\|\ge\frac1{(A_n+2)d}$.
*Proof.* Choose $m\le n-1$ with $q_m\le d<q_{m+1}$. For any integer $b$, write $(d,b)=x(q_m,p_m)+y(q_{m+1},p_{m+1})$ with $x,y\in\mathbb Z$ (the determinant is $\pm1$).
Here $y\ne0$ would force $x\ne0$ with $xy<0$ (because $0<d<q_{m+1}$), and then $q_m\beta-p_m$ and $q_{m+1}\beta-p_{m+1}$ are of opposite signs or the second is $0$ (when $m+1=n$).
So $\lvert d\beta-b\rvert\ge\lvert x\rvert\lvert q_m\beta-p_m\rvert\ge\lvert q_m\beta-p_m\rvert$; if $y=0$ the same holds trivially. Finally
$\lvert q_m\beta-p_m\rvert=\frac1{q_m\beta_{m+1}+q_{m-1}}$ with $\beta_{m+1}=[a_{m+1};\dots,a_n]\le a_{m+1}+1$, hence $d\|d\beta\|\ge\frac{q_m}{q_m(a_{m+1}+1)+q_{m-1}}\ge\frac1{a_{m+1}+2}$. ∎
(Check over 300 random continued fractions: $\min c\,(A_n+2)=1.017$, so the bound is nearly sharp; (T3).)

**4.3 Conclusion.** Apply P2 to $p_n/q_n$ (coprime, $q_n\ge2$) with $c=1/(A_n+2)$. Since $\lambda\ge q_n$, $\log^+(\lambda/q_n)=\log(\lambda/q_n)$.
From $\lambda\ge e^2$: $L=\log q_n+2\le2\log\lambda$ and $\log L\le2\log\log\lambda$. So the P2 error is $\le C\log\lambda(\log\log\lambda+\log(A_n+2))$; add §4.1. ∎

Numerically, for $\alpha=[0;1^{\times9},10^5,1,1,\dots]$ ($q_n=55$), $I_\lambda(\alpha)$ follows the P3 main term over $55\le\lambda\le5.5\cdot10^6$. At $\lambda=5.5\cdot10^6$, $I=10.86$, the P3 main term is $6.99$,
and the naive $\frac2{\pi^3}\log^2\lambda$ is $15.54$. The residual grows like $\approx0.2\log(\lambda/q_n)$, which matches the $k=0$ peak $c_0D_\lambda$ (an $O(\log\lambda)$ term).

---

## 5. P4 — consequences: **VALID** (all parts)

**(a) Bounded type**, $A=\sup a_n<\infty$. For large $\lambda$ choose $n$ with $q_n\le\lambda<q_{n+1}$ (and $q_n\ge2$). Then $0\le\log(\lambda/q_n)<\log(a_{n+1}+1)\le\log(A+1)$, and P3 gives
$I_\lambda=\frac2{\pi^3}\log^2\lambda+O(\log^2(A+1))+O(\log\lambda(\log\log\lambda+\log(A+2)))=\frac2{\pi^3}\log^2\lambda+O_A(\log\lambda\log\log\lambda)$.
The golden ratio has $A=1$, and $I_\lambda$ depends only on $\alpha\bmod1$. So $I_\lambda/\log^2\lambda\to2/\pi^3$.

**(b) $\mu(\alpha)=2$.** If $q_{n+1}\ge q_n^{1+\delta}$ for infinitely many $n$, then $\lvert\alpha-p_n/q_n\rvert<\frac1{q_nq_{n+1}}\le q_n^{-2-\delta}$ infinitely often, which means $\mu\ge2+\delta$.
So $\mu=2$ implies that for every $\varepsilon>0$, eventually $q_{n+1}<q_n^{1+\varepsilon}$. Then $a_{m}\le q_m/q_{m-1}<q_{m-1}^{\varepsilon}$ for $m>n_1(\varepsilon)$, so $\log(A_n+2)\le\varepsilon\log\lambda+C_\varepsilon$.
Also $\log(\lambda/q_n)\le\varepsilon\log q_n$. P3 then gives $\limsup\lvert I_\lambda/\log^2\lambda-2/\pi^3\rvert\le\frac2{\pi^3}\varepsilon^2+C\varepsilon$ for every $\varepsilon$, so the limit is $2/\pi^3$.

**(c) Limit exists iff $\mu(\alpha)=2$** (for irrational $\alpha$). "If" is (b). "Only if": if $\mu>2$, pick $2<M<\mu$; then $\lvert\alpha-p/q\rvert<q^{-M}$ infinitely often,
and NP Proposition (4) says the limit does not exist. *Check of NP's proof (draft §5, lines 1044–1201):*
(i) The reduction $\lvert I_\lambda(\alpha)-I_\lambda(p/q)\rvert\le C\log\lambda$ for $\lambda\le q^{M-1}$ is cited "in §2" but proved in §3. Its hypothesis $\lvert\alpha-p/q\rvert\le1/(q\lambda)$ holds;
the borderline $\lvert\gamma\rvert\lambda=1/q$ changes at most one coefficient, and one may take $(p,q)=1$.
(ii) For $\lambda=\ell q-1$ all phases $e(\ell q\theta_k)=1$, so the sum becomes $(e(\ell qt)-1)\sum_k\frac1{2\pi ik}F(t+kp/q)$ up to $O(\log q)$ in $L^1$. Here $\lvert\hat\varphi(k)-\frac1{2\pi ik}\rvert\le C/q$, and
$\log\ell\le(M-2)\log q$ with $M$ fixed.
(iii) $F\to f$ costs $O(\log q)$ (here $\int\lvert F-f\rvert\le C$). On each $\Delta_j$ exactly one $k_j$ is singular, so
$\int_{\Delta_j}=\int_{-1/2}^{1/2}\lvert e(\ell\beta)-1\rvert\,\lvert-\frac1{4\pi^2k_j\beta}+b_j\rvert d\beta$ with $b_j$ independent of $\ell$. I re-derived the scaling.
(iv) Symmetrizing in $\beta$ gives $\sum\lvert b_j\rvert\le\frac\pi4I_{q-1}+O(\log q)\le C\log^2q$, using Proposition (1).
(v) $\bigl\lvert\lvert x+y\rvert-\lvert x\rvert-\lvert y\rvert\bigr\rvert\le2\min$ and $\log^+x\le\varepsilon x+2\log\frac1\varepsilon$ (valid for $0<\varepsilon\le1$) give $I_{\ell q-1}(p/q)=\frac4{\pi^3}\log q\log\ell+\mathrm{const}(q)+O(\log q\log\log q)$
uniformly for $1\le\ell\le q^{M-2}$.
(vi) If $I_\lambda\sim L_\alpha\log^2\lambda$ (finite by Proposition (2)), then $\ell=\lfloor q^x\rfloor$ gives $L_\alpha(2x+x^2)=\frac4{\pi^3}x$ for all $x\in(0,M-2]$, which is impossible.
I found no gap; the "§2" reference is a typo for §3.

**(d) Almost every $\alpha$.** For $M>2$, the set of $\alpha\in[0,1)$ with $\lvert\alpha-p/q\rvert<q^{-M}$ for infinitely many $p/q$ is null by Borel–Cantelli ($\sum_q(q+1)2q^{-M}<\infty$).
So $\mu=2$ a.e., and by (b) $\liminf=\limsup=2/\pi^3$ a.e. NP's a.e. constants therefore satisfy $\omega=\Omega=2/\pi^3$; NP's ergodicity argument is not needed.

---

## 6. Numerics (evidence only)
Method: Riemann sums of $\lvert S_\lambda\rvert$ at $M=16N$ and $32N$ nodes via a real FFT, followed by Richardson extrapolation. The observed error ratio is about $2^{2.5}$ per doubling,
so the residual quadrature error is $\lesssim10^{-3}$. Scripts and outputs are in `code_blindA/`.

* **P2, Fibonacci $p/q=F_{n-1}/F_n$** (`exp_P2_fibonacci.out`): the difference $I-T$ is bounded.

| $q$ | $\lambda$ | $I$ | $T$ | $I-T$ |
|---|---|---|---|---|
| 987 | 986 | 4.664 | 3.065 | 1.60 |
| 75025 | 75024 | 9.841 | 8.128 | 1.71 |
| 75025 | 16q | 14.191 | 12.143 | 2.05 |
| 2178309 | 2178308 | 15.366 | 13.738 | 1.63 |
| 39088169 | q/16 | 15.840 | 13.955 | 1.89 |

* **Golden ratio** ($\alpha=(\sqrt5-1)/2$): $I-\frac2{\pi^3}\log^2\lambda=1.43,1.65,1.83,1.90,1.89,1.89,1.84$ for $\lambda=10^2,\dots,10^7,3\cdot10^7$.
  The ratio $I/\log^2\lambda$ decreases ($0.0718$ at $10^7$) towards $2/\pi^3=0.0645$ like $1.9/\log^2\lambda$.
* **Small $c$ / random $p$** (`exp_P3_P4.out`): $I-T\in[0.57,2.0]$ for $c$ down to $0.0033$ and $q$ up to $1.6\cdot10^7$.
* **P3 with a huge partial quotient:** see §4.3.
* **Tools:** Boole identity exact to 5 digits; weak-type constant about 0.4 (bound 15); Diophantine lemma $\min c(A_n+2)=1.017$.

None of this is proof; all of it is consistent with P1–P4. The bounded residuals suggest that P2 holds with error $O(\log\lambda)$.

## 7. Points an auditor should re-check in this reconstruction
1. (F4)–(F5) and Lemma E(b): the weak type for $S'$ through its splitting into the $G$-part and the $e(Nt)$-part. Both parts are conjugate functions of discrete measures with total mass $\Lambda$.
2. Use of (D) only for differences $0<\lvert k-k'\rvert<q$ of indices in $K_q=(-q/2,q/2]\setminus\{0\}$.
3. Lemma A, $\Sigma_2=O(L^3/c)$, and the parents count in Lemma B. These are what make $Y\asymp L^2/c$ sufficient.
4. Lemma E(a): the pointwise bound off the domains, $O(L^3/c)$. It needs every $\theta_k$, $k\in K_q$ (not only $\lvert k\rvert\le N/Y$), to carry a domain.
5. The uniform constant in (F2) for all $1/N\le\rho\le1/2$, and the bookkeeping of $\Phi(K)$ against the target in the three regimes of $\lambda/q$.

## 8. Comparison with the written proof
Not performed: this role was forbidden to read `constructor_A.md`. The coordinator should compare the mechanisms. Mine is peak domains with
$\rho_k=1/(\lvert k\rvert Y)$, a termwise background bound, and the weak-type (Boole) bound for the far field.
