# Constructor A — N135 / P006-Q1 (polygon-lebesgue)

Version 2 (2026-12-07). Full proofs of the main results below. Tags follow `targets/ROLES.md`; "[proof written]" means a
complete proof is in this file but it has **not** yet been audited or blindly reconstructed, so nothing here is final.

## 0. Results

Notation as in `NOTE.md`: $e(x)=e^{2\pi ix}$, $\{x\}$ fractional part, $\|x\|$ distance to $\mathbb Z$, $\mathbb T=\mathbb R/\mathbb Z$,
$D_N(t)=\sum_{v=0}^{N}e(vt)$, $\Lambda_N=\|D_N\|_{L^1(\mathbb T)}$ ($\Lambda_N\le C\log(N+2)$, classical),
$S_\lambda(\alpha;t)=\sum_{v=0}^{\lambda}\{\alpha v\}e(vt)$, $I_\lambda(\alpha)=\|S_\lambda(\alpha;\cdot)\|_{L^1(\mathbb T)}$, $\lambda\in\mathbb N$.
For $q\ge2$: $K_q=\{k\in\mathbb Z:\,-q/2<k\le q/2,\ k\neq0\}$. $\log^+x=\max(\log x,0)$. $C$ denotes absolute constants
(not always the same). Continued fractions: $\alpha=[a_0;a_1,a_2,\dots]$, convergents $p_n/q_n$, $A_n=\max_{1\le m\le n}a_m$.

**Theorem 1 (rational model).** Let $q\ge2$, $(p,q)=1$, $0<c\le1$, and assume the separation condition
$$(\mathrm S_c)\qquad \|pd/q\|\ \ge\ c/|d|\qquad\text{for all integers }0<|d|<q .$$
Put $L=\log q+2$. Then for every integer $\lambda\ge2$
$$\Big|\,I_\lambda(p/q)-\frac{2}{\pi^3}\Big[\log^2\lambda-\Big(\log^+\frac{\lambda}{q}\Big)^2\Big]\Big|\ \le\ C\,(\log\lambda+L)\Big(\log L+\log\frac1c\Big).$$
**[proof written, §7]**

**Theorem 2 (irrational $\alpha$).** Let $\alpha$ be irrational, $n\ge1$ with $q_n\ge2$, and $q_n\le\lambda<q_{n+1}$. Then
$$\Big|\,I_\lambda(\alpha)-\frac{2}{\pi^3}\Big[\log^2\lambda-\Big(\log\frac{\lambda}{q_n}\Big)^2\Big]\Big|\ \le\ C\,\log\lambda\,\big(\log\log\lambda+\log(A_n+2)\big)\qquad(\lambda\ge e^2).$$
**[proof written, §8]**

**Corollary 3.**
(a) If $a_n\le A$ for all $n$ (badly approximable $\alpha$, e.g. the golden ratio), then
$I_\lambda(\alpha)=\frac{2}{\pi^3}\log^2\lambda+O_A(\log\lambda\log\log\lambda)$; in particular $\lim_{\lambda\to\infty}I_\lambda(\alpha)/\log^2\lambda=\frac2{\pi^3}$.
**This answers the triangle form of N135 positively.** [proof written, §8]
(b) If $\mu(\alpha)=2$, then $\lim_{\lambda\to\infty}I_\lambda(\alpha)/\log^2\lambda=\frac{2}{\pi^3}$. [proof written, §8]
(c) For irrational $\alpha$: the limit exists **iff** $\mu(\alpha)=2$, and then it equals $\frac2{\pi^3}$.
["if": (b); "only if": [NP, Proposition (4)], cited, not re-proved]
(d) $\omega=\Omega=\frac{2}{\pi^3}$ (the almost-sure liminf/limsup of [NP §2]); this answers N136 (P006-Q2). [proof written, §8]

**Corollary 4 (polygon).** If $\mu(\alpha)=2$ then $\lim_{\lambda\to\infty}L_\lambda(W_\alpha)/\log^2\lambda=\frac{8}{\pi^3}$; if $\mu(\alpha)>2$ there is no limit.
**[conditional on two cited results of [NP]: formula (*) and $\iint|\widetilde{\mathcal D}_\lambda|\sim\frac6{\pi^3}\log^2\lambda$; §9]**

So the answer to N135 is **yes**: e.g. for the triangle $W_\alpha$ with $\alpha=(\sqrt5-1)/2$ (one side of irrational slope),
$L_\lambda(W_\alpha)/\log^2\lambda\to8/\pi^3$, i.e. the irrational side counts as two sides in the constant $\frac{2}{\pi^3}\#\{\text{sides}\}$.

**Mechanism.** For $\alpha\approx p/q$ the sum is *exactly* a combination of $q$ shifted Dirichlet kernels ("peaks") with
weights $|w_k|\approx\frac1{2\pi|k|}$ at the points $pk/q$ (Lemma 1). Peak $k$ dominates its neighbourhood of radius
$\asymp 1/(|k|\cdot\mathrm{polylog})$ and contributes $|w_k|\cdot\frac4{\pi^2}\log\frac{\lambda}{|k|}$ there; summing,
$\frac{2}{\pi^3}\log^2\lambda$. The triangle inequality used in [NP §3] credits every peak with the full $\Lambda_\lambda$ and loses a factor
2. Everything outside the peak cores is $O(\log\lambda\log\log\lambda)$: small values by the weak-type (1,1) bound,
large values by an $L^2$ bound for the sum with all cores removed. Both bounds use only the three-distance separation $(\mathrm S_c)$.

---

## 1. Lemma 1 (exact formula for rational slopes) [proof written; checked numerically, see §10]

Let $q\ge2$, $(p,q)=1$, and for $k\not\equiv0\pmod q$ put $w_k=\dfrac{1}{q\,(e(k/q)-1)}$, $w_0=\dfrac{q-1}{2q}$. Then for every $v\in\mathbb Z$
$$\{pv/q\}=w_0+\sum_{k=1}^{q-1}w_k\,e(-pkv/q),\qquad\text{hence}\qquad S_\lambda(p/q;t)=w_0D_\lambda(t)+\sum_{k\in K_q}w_k\,D_\lambda(t-x_k),\quad x_k=\{pk/q\}.$$
Moreover $|w_k|=\frac{1}{2q|\sin(\pi k/q)|}$ and, for $k\in K_q$: $\ \frac{1}{2\pi|k|}\le|w_k|\le\frac{1}{4|k|}$, $\ |w_k|=\frac1{2\pi|k|}+\frac1{2q}h(|k|/q)$ with
$h(x)=\frac1{\sin\pi x}-\frac1{\pi x}\in[0,1]$ on $(0,\frac12]$.

*Proof.* $f(v)=\{pv/q\}$ is $q$-periodic, so $f(v)=\sum_{j\in\mathbb Z_q}\hat f(j)e(jv/q)$, $\hat f(j)=\frac1q\sum_{u=0}^{q-1}f(u)e(-ju/q)$.
$\hat f(0)=\frac1q\sum_{s=0}^{q-1}\frac sq=\frac{q-1}{2q}$ (as $u\mapsto pu$ permutes $\mathbb Z_q$). For $j\ne0$ write $j\equiv-pk$, $k\not\equiv0$
(bijection). With $s\equiv pu$: $\hat f(-pk)=\frac1{q^2}\sum_{s=0}^{q-1}s\,\omega^s$, $\omega=e(k/q)\ne1$, $\omega^q=1$. For $F=\sum_{s=0}^{q-1}s\omega^s$:
$\omega F=\sum_{s=1}^{q}(s-1)\omega^s=(F+q\omega^q)-\sum_{s=1}^q\omega^s=F+q$, so $F=\frac{q}{\omega-1}$ and $\hat f(-pk)=w_k$. The term is
$w_ke(-pkv/q)$. Multiplying by $e(vt)$ and summing over $0\le v\le\lambda$ gives the second formula ($w_k,x_k$ depend only on $k$ mod $q$, so
we may index by $K_q$). $|e(x)-1|=2|\sin\pi x|$; for $0<x\le\frac12$, $2x\le\sin\pi x\le\pi x$, which gives the bounds; $h$ is increasing on
$(0,\frac12]$ with $h(0^+)=0$, $h(\frac12)=1-\frac2\pi$. $\square$

## 2. Lemma 2 (reduction to a convergent; [NP §3]) [proof written]

Let $\alpha$ be irrational, $q=q_n\ge2$, $p=p_n$, $1\le\lambda<q_{n+1}$. Then $|I_\lambda(\alpha)-I_\lambda(p/q)|\le2\Lambda_\lambda\le C\log(\lambda+2)$.

*Proof.* $\gamma=\alpha-p/q$ satisfies $|\gamma|<\frac{1}{qq_{n+1}}$, so $|\gamma v|<\frac1q$ for $0\le v\le\lambda$. If $q\nmid v$ then
$\{pv/q\}\in[\frac1q,1-\frac1q]$, hence $\{\alpha v\}=\{pv/q\}+\gamma v$. If $q\mid v$ then $pv/q\in\mathbb Z$ and $\{\alpha v\}=\gamma v+\mathbb 1[\gamma v<0]$.
Hence $S_\lambda(\alpha;t)-S_\lambda(p/q;t)=\gamma\sum_{v=0}^{\lambda}v\,e(vt)+\mathbb 1[\gamma<0]\sum_{1\le j\le\lambda/q}e(jqt)$. By Abel summation,
$\sum_{v=0}^{\lambda}v\,e(vt)=\lambda D_\lambda(t)-\sum_{v=0}^{\lambda-1}D_v(t)$, so its $L^1$ norm is $\le\lambda\Lambda_\lambda+\sum_{v<\lambda}\Lambda_v\le C\lambda\log(\lambda+2)$, and the
first term has norm $\le|\gamma|C\lambda\log(\lambda+2)\le C\log(\lambda+2)/q$. The second has norm $\|D_{J-1}\|_1\le C\log(\lambda+2)$, $J=\lfloor\lambda/q\rfloor$
(for $J\ge1$). So $|I_\lambda(\alpha)-I_\lambda(p/q)|\le C\log(\lambda+2)$. $\square$

## 3. Lemma 3 (weak type (1,1) for Dirichlet sums of measures) [proof written; standard]

There is an absolute $C_W$ such that for all finite sets $\{y_j\}\subset\mathbb T$, $c_j\in\mathbb C$, $N\ge0$, $y>0$:
$$\big|\{t\in\mathbb T:\ |\textstyle\sum_jc_jD_N(t-y_j)|>y\}\big|\le C_W\sum_j|c_j|\,/\,y .$$

*Proof.* For $x\notin\mathbb Z$, $D_N(x)=(e((N+1)x)-1)\cdot\frac1{e(x)-1}$ and $\frac{1}{e(x)-1}=-\frac12-\frac i2\cot\pi x$. With
$H\mu(t)=\sum_j\mu_j\cot\pi(t-y_j)$ (the conjugate function of the measure $\mu=\sum_j\mu_j\delta_{y_j}$, up to the normalisation of the
period-1 conjugate kernel $\cot\pi x$), $\nu=\sum c_j\delta_{y_j}$, $\nu_1=\sum c_je(-(N+1)y_j)\delta_{y_j}$:
$\sum_jc_jD_N(t-y_j)=e((N+1)t)\big[-\tfrac12\nu_1(\mathbb T)-\tfrac i2H\nu_1(t)\big]+\tfrac12\nu(\mathbb T)+\tfrac i2H\nu(t)$.
Kolmogorov's weak type inequality for conjugate functions of finite measures ($|\{|H\mu|>y\}|\le C_K\|\mu\|/y$; e.g. Zygmund,
*Trigonometric Series*, Vol. I, Ch. VII. For finitely many atoms it is elementary: $\cot\pi u=\frac1{\pi u}+\frac1{\pi(u-1)}+\frac1{\pi(u+1)}+O(1)$
for $u\in(-1,1)$, so on $[0,1)$, $H\mu$ is $\frac1\pi$ times the Hilbert sum $\sum_j\sum_{|m|\le1}\frac{\mu_j}{t-y_j-m}$ of a measure of mass
$3\|\mu\|$ on $\mathbb R$, plus $O(\|\mu\|)$; splitting $\mu_j$ into four nonnegative parts, Boole's equality
$|\{x\in\mathbb R:\sum_j\frac{c_j}{x-z_j}>y\}|=\frac{\sum_jc_j}{y}$ for $c_j>0$ (Loomis, Bull. AMS 1946) gives the bound) and $\|\nu_1\|=\|\nu\|$ give: for
$y>2\|\nu\|$ the set is contained in $\{|H\nu_1|>y/2\}\cup\{|H\nu|>y/2\}$, of measure $\le4C_K\|\nu\|/y$; for $y\le2\|\nu\|$ the bound
$1\le2\|\nu\|/y$ is trivial. So $C_W=\max(4C_K,2)$. (This is the estimate used in [NP §3] for property (5).) $\square$

## 4. Lemma 4 (separation for convergents) [proof written; standard]

Let $\alpha$ be irrational (or rational with at least $n$ partial quotients), $n\ge1$. Then $(\mathrm S_c)$ holds for $p_n/q_n$ with
$c=\frac{1}{A_n+2}$: $\ \|dp_n/q_n\|\ge\frac{1}{(A_n+2)|d|}$ for $0<|d|<q_n$.

*Proof.* Let $\theta=p_n/q_n=[a_0;a_1,\dots,a_n]$; its convergents are $p_m/q_m$, $m\le n$, and its complete quotients are
$\theta_{m+1}=[a_{m+1};a_{m+2},\dots,a_n]\in[a_{m+1},a_{m+1}+1]$. By symmetry take $d>0$ and choose $0\le m\le n-1$ with $q_m\le d<q_{m+1}$.
*Case $m\ge1$.* Best approximation (Lagrange; e.g. Khinchin, *Continued Fractions*, Thms. 16–17): for $0<d<q_{m+1}$ and all $b\in\mathbb Z$,
$|d\theta-b|\ge|q_m\theta-p_m|$. [Sketch: write $d=xq_m+yq_{m+1}$, $b=xp_m+yp_{m+1}$ with $x,y\in\mathbb Z$ (unimodular); $0<d<q_{m+1}$ forces
$x\ne0$ and $xy\le0$; since $q_m\theta-p_m$ and $q_{m+1}\theta-p_{m+1}$ have opposite signs (or the latter is $0$), the two terms of
$d\theta-b=x(q_m\theta-p_m)+y(q_{m+1}\theta-p_{m+1})$ have the same sign, so $|d\theta-b|\ge|x||q_m\theta-p_m|$.] Moreover
$q_m\theta-p_m=\frac{(-1)^m}{q_m\theta_{m+1}+q_{m-1}}$, of modulus $\le\frac1{q_{m+1}}\le\frac12$, so
$\|d\theta\|\ge\frac1{q_m(a_{m+1}+1)+q_{m-1}}\ge\frac{1}{(a_{m+1}+2)q_m}\ge\frac{1}{(A_n+2)d}$.
*Case $m=0$* ($1\le d<q_1=a_1$): $\{d\theta\}=d/\theta_1$ with $\theta_1\in[a_1,a_1+1]$, so $\{d\theta\}\in[\frac1{a_1+1},\frac{a_1-1}{a_1}]$ and
$\|d\theta\|\ge\frac{1}{a_1+1}\ge\frac{1}{(A_n+2)d}$. $\square$

## 5. Lemma 5 (local $L^1$ mass of $D_\lambda$) [proof written; standard]

For $\lambda\in\mathbb N$ and $0<r\le\frac12$: $\ \big|\int_{-r}^{r}|D_\lambda(\delta)|\,d\delta-\frac{4}{\pi^2}\log^+(\lambda r)\big|\le C_5$.

*Proof.* $|D_\lambda(\delta)|=|\sin\pi N\delta|/|\sin\pi\delta|\le N$, $N=\lambda+1$. If $r<1/\lambda$ the integral is $\le2rN\le4$. Otherwise the part
$|\delta|<1/\lambda$ is $\le4$, and on $\frac1\lambda\le|\delta|\le r$ we use $0\le\frac1{\sin\pi\delta}-\frac1{\pi\delta}\le1$:
$2\int_{1/\lambda}^r\frac{|\sin\pi N\delta|}{\pi\delta}d\delta+O(1)=\frac2\pi\int_{N/\lambda}^{Nr}\frac{|\sin\pi u|}{u}du+O(1)$. Write $|\sin\pi u|=\frac2\pi+g(u)$, $g$
1-periodic with mean $0$ and bounded primitive $G$; then $\int_a^b\frac{g}{u}=[\frac Gu]_a^b+\int_a^b\frac{G}{u^2}=O(1)$ for $a=N/\lambda\ge1$. Hence the
integral is $\frac{4}{\pi^2}\log\frac{Nr}{N/\lambda}+O(1)=\frac4{\pi^2}\log(\lambda r)+O(1)$. $\square$

## 6. Lemma 6 (sums over the peak configuration) [proof written]

Assume $(\mathrm S_c)$ for $p/q$, $0<c\le1$, and let $L=\log q+2$. Write $x_k=\{pk/q\}$ and $D_{kk'}=\|x_k-x_{k'}\|=\|p(k-k')/q\|$.

(i) For $1\le D\le q-1$ and $\epsilon>0$: $\#\{1\le d\le D:\|pd/q\|\le\epsilon\}\le2\epsilon D/c$.
(ii) For $1\le D\le q-1$: $\sum_{d=1}^D\frac1{\|pd/q\|}\le\frac{2D}{c}\big(1+\log\frac Dc\big)$.
(iii) $\Sigma_2:=\sum_{k\ne k'\in K_q}\frac{1}{|k|\,|k'|\,D_{kk'}}\ \le\ \frac{64}{c}L^2\big(L+\log\frac1c\big)$.
(iv) $\sum_{k\in K_q}\frac1{|k|}\le2L$, hence $\sum_{k\in K_q}|w_k|\le L/2$.

*Proof.* (i) For $0\le d<d'\le D$, $(\mathrm S_c)$ with $0<d'-d<q$ gives $\|y_{d'}-y_d\|\ge c/D$, $y_d=\{pd/q\}$. The points with $1\le d\le D$ and
$\|y_d\|\le\epsilon$ avoid $(-c/D,c/D)$ (as $y_0=0$) and are $c/D$-separated, so each of $[c/D,\epsilon]$, $[-\epsilon,-c/D]$ contains at most
$\frac{\epsilon-c/D}{c/D}+1=\frac{\epsilon D}c$ of them. (ii) Layer cake: $\sum_d\frac1{\|y_d\|}=\int_0^\infty\#\{d:\|y_d\|<1/s\}ds$; the integrand is
$\le D$ for $s\le2$, $\le\frac{2D}{cs}$ by (i) for $s>2$, and $0$ for $s\ge D/c$ (since $\|y_d\|\ge c/d$). Total $\le2D+\frac{2D}c\log^+\frac{D}{2c}$.
(iii) For $d\ne0$, $\sum_{k\in\mathbb Z\setminus\{0,d\}}\frac{1}{|k||k-d|}=\frac{2H_{|d|-1}+2H_{|d|}}{|d|}\le\frac{4(1+\log|d|)}{|d|}$ (split $k$ between $0$ and $d$, and outside).
With $d=k-k'$, $0<|d|<q$: $\Sigma_2\le8\sum_{d=1}^{q-1}\frac{1+\log d}{d\,\|pd/q\|}$. On a dyadic block $2^j\le d<\min(2^{j+1},q)$, by (ii) with
$D=\min(2^{j+1},q-1)$, the block sum is $\le\frac{1+(j+1)\log2}{2^j}\cdot\frac{2^{j+2}}{c}\big(1+\log\frac{2^{j+1}}c\big)\le\frac4c\,L\,(L+\log\frac1c)$ (as
$(j+1)\log 2\le\log(2q)\le L$); there are $\le\log_2q+1\le2L$ blocks. (iv) $\sum_{1\le k\le q/2}\frac1k\le1+\log\frac q2$; and $|w_k|\le\frac1{4|k|}$. $\square$

## 7. Proof of Theorem 1 [proof written]

Fix $q,p,c,\lambda$ with $(\mathrm S_c)$; $L=\log q+2\ge2$, $\Theta=L+\log\frac1c$. Parameters:
$$Y'=\frac{4L^3}{c},\qquad Y=\frac{L^5}{c}.$$
For $k\in K_q$: $T_k(t)=w_kD_\lambda(t-x_k)$, $\phi_k(t)=\frac1{|k|\,\|t-x_k\|}$, $r_k=\frac1{|k|Y'}$ ($\le\frac1{32}$),
$\mathrm{core}_k=\{t:\|t-x_k\|<r_k\}=\{\phi_k>Y'\}$, $G=\bigcup_k\mathrm{core}_k$. By Lemma 1, $S_\lambda(p/q;\cdot)=w_0D_\lambda+S'$ with
$S'=\sum_{k\in K_q}T_k$, so
$$|I_\lambda(p/q)-\|S'\|_1|\le\tfrac12\Lambda_\lambda.\tag{7.1}$$
**Basic facts.** (F1) $|T_k|\le|w_k|\cdot\frac1{2\|t-x_k\|}\le\frac18\phi_k$ (as $|D_\lambda(\delta)|\le\frac{1}{|\sin\pi\delta|}\le\frac1{2\|\delta\|}$).
(F2) The $x_k$ are distinct and, for $k\ne k'$, $D_{kk'}\ge\frac{c}{|k-k'|}\ge\frac{c}{2\max(|k|,|k'|)}$ (by $(\mathrm S_c)$, since $0<|k-k'|<q$).
(F3) $|G|\le\sum_k2r_k\le\frac{4L}{Y'}=\frac{c}{L^2}$ (Lemma 6(iv)).
(F4) Majorant off the cores: $M(t):=\frac18\sum_{k\in K_q}\frac{1}{|k|\max(\|t-x_k\|,r_k)}$; by (F1), $\big|\sum_{k:\,t\notin\mathrm{core}_k}T_k(t)\big|\le M(t)$ for all $t$.

**Step 1 (overlaps of cores).** Let $\Xi=\sum_{k\ne k'}\int_{\mathrm{core}_k\cap\mathrm{core}_{k'}}\min(\phi_k,\phi_{k'})\,dt$ (ordered pairs). Claim:
$\Xi\le\frac4{Y'}\Sigma_2\le\frac{64\,\Theta}{L}$. Take $k\ne k'$ with intersecting cores and, by symmetry, $|k|\le|k'|$, so $r_{k'}\le r_k$. If
$D_{kk'}<2r_{k'}=\frac{2}{|k'|Y'}$, then by (F2) $\frac{c}{2|k'|}<\frac{2}{|k'|Y'}$, i.e. $Y'<4/c$, contradicting $Y'=4L^3/c$. So $D_{kk'}\ge2r_{k'}$;
then on $\mathrm{core}_{k'}$, $\|t-x_k\|\ge D_{kk'}/2$, $\phi_k\le\frac{2}{|k|D_{kk'}}$, and
$\int_{\mathrm{core}_k\cap\mathrm{core}_{k'}}\min(\phi_k,\phi_{k'})\le\int_{\mathrm{core}_{k'}}\phi_k\le\frac{4}{|k||k'|Y'D_{kk'}}$. Summing and using Lemma 6(iii) gives the claim.

**Step 2 ($L^2$ bound for the majorant).** Claim: $\|M\|_2^2\le\frac{41}{c}L^2\Theta^2$. For $a,b\in\mathbb T$ with $\|a-b\|=D>0$ and
$0<r,r'\le\frac12$, put $J=\int_{\mathbb T}\frac{dt}{\max(\|t-a\|,r)\max(\|t-b\|,r')}$. If $a=b$, $r=r'$: $J=\frac4r-4\le\frac4r$. If $a\ne b$: on
$\{\|t-a\|<D/2\}$ the second factor is $\le\frac2D$ and $\int_{\|t-a\|<D/2}\frac{dt}{\max(\|t-a\|,r)}\le2(1+\log^+\frac{D}{2r})$; similarly near $b$; on the
rest $\frac1{\|t-a\|\|t-b\|}\le\frac12(\|t-a\|^{-2}+\|t-b\|^{-2})$ integrates to $\le\frac4D$. So $J\le\frac4D(3+\log^+\frac Dr+\log^+\frac D{r'})$.
For our points $D/r_k\le\frac12|k|Y'\le qY'$ and $\log(qY')\le4L+\log\frac1c$, so $3+2\log(qY')\le10\Theta$. Hence
$\|M\|_2^2\le\frac1{64}\big[\sum_k\frac{4|k|Y'}{k^2}+10\Theta\cdot4\,\Sigma_2\big]\le\frac{Y'L}{8}+\frac{10\Theta}{16}\cdot\frac{64}{c}L^2\Theta=\frac{L^4}{2c}+\frac{40}{c}L^2\Theta^2$.
Consequently $\|M\|_2\le7c^{-1/2}L\Theta$ and, by (F3), $\int_GM\le|G|^{1/2}\|M\|_2\le7\Theta$.

**Step 3 (the cores).** For $t\in G$ (off the finite set $\{x_k\}$) let $k^*(t)$ be a maximiser of $\phi_k(t)$ (smallest $|k|$, then smallest
$k$). Then $\phi_{k^*}(t)>Y'$, so $t\in\mathrm{core}_{k^*(t)}$, and
$$S'(t)=T_{k^*(t)}(t)+\sum_{k\ne k^*(t),\,t\in\mathrm{core}_k}T_k(t)+\sum_{k:\,t\notin\mathrm{core}_k}T_k(t).$$
For $k$ in the middle sum, $t\in\mathrm{core}_k\cap\mathrm{core}_{k^*}$ and $|T_k(t)|\le\frac18\phi_k(t)=\frac18\min(\phi_k,\phi_{k^*})(t)$. With (F4):
$$\Big|\int_G|S'|-\int_G|T_{k^*}|\Big|\le\tfrac18\Xi+\int_GM\le\tfrac18\Xi+7\Theta.\tag{7.2}$$
Main term: $\{t\in G:k^*(t)=k\}\subseteq\mathrm{core}_k$, and $\mathrm{core}_k\setminus\{k^*=k\}\subseteq\bigcup_{k'\ne k}\{t\in\mathrm{core}_k\cap\mathrm{core}_{k'}:\phi_{k'}(t)\ge\phi_k(t)\}$,
on which $|T_k|\le\frac18\min(\phi_k,\phi_{k'})$. Hence, with $\mathcal M:=\sum_{k\in K_q}\int_{\mathrm{core}_k}|T_k|$,
$$\mathcal M-\tfrac18\Xi\le\int_G|T_{k^*}|\le\mathcal M.\tag{7.3}$$

**Step 4 (off the cores).** On $G^c$ every term is off its core, so $|S'|\le M$ there (F4). By Lemma 3 and Lemma 6(iv),
$|\{|S'|>y\}|\le C_1/y$ with $C_1=C_WL/2$. Therefore
$$0\le\int_{G^c}|S'|\le\int_{\{|S'|\le Y\}}|S'|+\int_{\{|S'|>Y\}}M\le\int_0^Y\min\Big(1,\frac{C_1}y\Big)dy+\Big(\frac{C_1}{Y}\Big)^{1/2}\|M\|_2$$
$$\le C_1\Big(1+\log^+\frac{Y}{C_1}\Big)+7\sqrt{C_W/2}\,\frac{\Theta}{L}\ \le\ C\,L\Big(\log L+\log\frac1c\Big).\tag{7.4}$$
(We used that $C_1(1+\log^+(Y/C_1))$ is increasing in $C_1$, $Y/C_1=2L^4/(C_Wc)$, $\log L\ge\log2$, and $\Theta/L\le1+\log\frac1c$.)

**Step 5 (assembling).** From (7.1)–(7.4) and Step 1:
$$\big|I_\lambda(p/q)-\mathcal M\big|\le\tfrac12\Lambda_\lambda+\tfrac14\Xi+7\Theta+CL\Big(\log L+\log\frac1c\Big)\le C\big(\log\lambda+L(\log L+\log\tfrac1c)\big).\tag{7.5}$$

**Step 6 (evaluation of $\mathcal M$).** By Lemma 5 ($r_k\le\frac12$) and Lemma 6(iv),
$\mathcal M=\frac4{\pi^2}\Sigma_w+O(L)$ with $\Sigma_w=\sum_{k\in K_q}|w_k|\log^+\frac{X}{|k|}$, $X=\lambda/Y'$. If $X<1$, $\Sigma_w=0$. Let $X\ge1$ and
$K=\lfloor\min(X,q/2)\rfloor\ge1$. By Lemma 1, $\Sigma_w=\frac1\pi\sum_{k=1}^{K}\frac1k\log\frac Xk-\epsilon_q+E_h$, where $0\le\epsilon_q\le\frac{\log\lambda}{\pi q}$ corrects the
single term $k=q/2$ ($q$ even) and $0\le E_h\le\frac{1}{q}\sum_{k=1}^{K}\log\frac Xk\le\frac1qK(1+\log\frac XK)\le2+\log^+\frac\lambda q$ (using $\log K!\ge K\log K-K$ and
$K\ge\min(X,q/2)/2$). With $\log K\le H_K\le\log K+1$ and $\big|\sum_{k\le K}\frac{\log k}k-\frac12\log^2K\big|\le C$:
$\sum_{k=1}^K\frac1k\log\frac Xk=\frac12\big[\log^2X-\log^2\frac XK\big]+O(\log X+1)$. Finally $\log\frac XK\in[0,\log2]$ if $X\le q/2$, and
$\log\frac XK=\log\frac{2X}q+O(1)$ if $X>q/2$; so $\big|\log^2\frac XK-(\log^+\frac{2X}q)^2\big|\le C(1+\log\lambda)$. Altogether
$$\mathcal M=\frac2{\pi^3}\Big[\log^2X-\Big(\log^+\frac{2X}{q}\Big)^2\Big]\mathbb 1_{X\ge1}+O(\log\lambda+L).$$
Replace $X$ by $\lambda$: $\log Y'=\log4+3\log L+\log\frac1c\le C(\log L+\log\frac1c)$. If $X\ge1$, $0\le\log^2\lambda-\log^2X\le2\log\lambda\log Y'$, and
$0\le(\log^+\frac\lambda q)^2-(\log^+\frac{2X}{q})^2\le2\log\lambda\log Y'$ (as $\frac{2X}q=\frac\lambda q\cdot\frac2{Y'}$, $\frac2{Y'}\le1$). If $X<1$ then $\lambda<Y'$ and
$(\log^+\frac{\lambda}{q})^2\le\log^2\lambda\le\log\lambda\log Y'$. Combined with (7.5) this proves Theorem 1. $\square$

*Remarks.* (1) Only the moduli $|T_k|$, Lemma 3 and $(\mathrm S_c)$ were used; the phases of the weights play no role.
(2) For fixed $p/q$ and $\lambda\to\infty$ the theorem gives $I_\lambda(p/q)=\frac2{\pi^3}(2\log q\log\lambda-\log^2q)+O_q(\log\lambda)$, consistent with
[NP (1)] and with the slope $\frac4{\pi^3}\log q\log\ell$ found in [NP §5].

## 8. Proof of Theorem 2 and Corollary 3 [proof written]

*Theorem 2.* Let $q_n\le\lambda<q_{n+1}$, $q_n\ge2$, $\lambda\ge e^2$. By Lemma 2, $I_\lambda(\alpha)=I_\lambda(p_n/q_n)+O(\log\lambda)$. By Lemma 4, $p_n/q_n$
satisfies $(\mathrm S_c)$ with $c=1/(A_n+2)$. Apply Theorem 1 with $q=q_n\le\lambda$: $L=\log q_n+2\le\log\lambda+2$, $\log L\le2\log\log\lambda$
(for $\log\lambda\ge2$), $\log\frac1c=\log(A_n+2)$, and $\log^+\frac{\lambda}{q_n}=\log\frac\lambda{q_n}$. $\square$

*Corollary 3(a).* $A_n\le A$ and $\log\frac{\lambda}{q_n}<\log\frac{q_{n+1}}{q_n}\le\log(A+1)$; so the bracket in Theorem 2 is
$\log^2\lambda+O_A(1)$ and the error is $O(\log\lambda(\log\log\lambda+\log(A+2)))$. $\square$

*Corollary 3(b).* Recall $|\alpha-\frac{p_n}{q_n}|=\frac{1}{q_n(q_n\alpha_{n+1}+q_{n-1})}<\frac{1}{a_{n+1}q_n^2}$ ($\alpha_{n+1}\ge a_{n+1}$ the complete
quotient). If $\log a_{n+1}\ge\epsilon\log q_n$ for infinitely many $n$, then $|\alpha-p_n/q_n|<q_n^{-2-\epsilon}$ infinitely often and
$\mu(\alpha)\ge2+\epsilon$. Hence $\mu(\alpha)=2$ implies $\log(a_{n+1}+1)=o(\log q_n)$, and then also $\log(A_n+2)=o(\log q_n)$ (given
$\epsilon>0$, $\log a_m\le\epsilon\log q_{m-1}$ for $m>m_0$, so $\log A_n\le\max(\log A_{m_0},\epsilon\log q_n)$). For $q_n\le\lambda<q_{n+1}$ we have
$\log\frac{\lambda}{q_n}\le\log(a_{n+1}+1)$, so Theorem 2 gives $I_\lambda(\alpha)=\frac2{\pi^3}\log^2\lambda+o(\log^2\lambda)$. $\square$

*Corollary 3(c).* "If" is (b). "Only if": if $\mu(\alpha)>2$ there is $M>2$ with $|\alpha-p/q|<q^{-M}$ for infinitely many $p/q$, and
[NP, Proposition (4), proved in NP §5] says the limit does not exist. [cited]

*Corollary 3(d).* For $M>2$, $\{\alpha\in[0,1):|\alpha-p/q|<q^{-M}\text{ i.o.}\}$ has measure $\le\sum_{q\ge Q}2(q+1)q^{-M}\to0$
(Borel–Cantelli), so $\mu(\alpha)=2$ a.e.; by (b), $\omega(\alpha)=\Omega(\alpha)=\frac2{\pi^3}$ a.e. $\square$

*Quantitative by-product.* Theorem 2 also describes $\mu(\alpha)>2$ on every scale $[q_n,q_{n+1})$ with $\log A_n=o(\log q_n)$:
$I_\lambda/\log^2\lambda=\frac{2}{\pi^3}\big(1-(1-\frac{\log q_n}{\log\lambda})^2\big)+o(1)$, which dips to $\frac2{\pi^3}\frac{2M'-1}{M'^2}$ at $\lambda=q_n^{M'}$.

## 9. Corollary 4 (polygons) [conditional on cited results of NP]

Cited inputs: (i) [NP §0 item 3), formula (*); re-derived in NP §1] $L_\lambda(W_\alpha)=\iint|\widetilde{\mathcal D}_\lambda|+I_\lambda(\alpha)+O(\log\lambda\log\log\lambda)$;
(ii) [NP §0 item 3) ("the first term is equivalent to $\frac6{\pi^3}\log^2\lambda$"); NP §6 Proposition 2 I) with $\mathcal M_\alpha=\frac4\pi$ for each of the
three pairwise non-parallel sides] $\iint|\widetilde{\mathcal D}_\lambda|\sim\frac6{\pi^3}\log^2\lambda$.
Both $L_\lambda(W_\alpha)$ and $I_\lambda(\alpha)$ depend only on $\lfloor\lambda\rfloor$. With Corollary 3: $\mu(\alpha)=2\Rightarrow L_\lambda(W_\alpha)/\log^2\lambda\to\frac8{\pi^3}$;
$\mu(\alpha)>2\Rightarrow$ no limit. I checked the derivation of (*) from the decomposition $\mathcal D_\lambda=\widetilde{\mathcal D}_\lambda-\sum_m\{\alpha m\}e(m(t+\alpha s))+R$,
$\|R\|_1\le C\log\lambda$ ([NP §1]): splitting at $|s|=1/\log\lambda$ and using that for each $s$ the $t$-integral of the middle term equals $I_\lambda(\alpha)$
gives (*); the decomposition itself is NP's (Euler–Maclaurin in $n$ plus the Fourier series of $\{n\}$), which I did not re-verify line by line.

**Remark (other polygons; sketch, not a claim).** The proof of Theorem 1 uses only $|T_k|$ and Lemma 3, so it extends to
$f(t)=\sum_{a\lambda\le m\le b\lambda}\{\alpha m+\theta\}e(mt)$ with arbitrary real $\theta=\theta(\lambda)$: for $\alpha=p/q$,
$\{pm/q+\theta\}=\{(pm+j_0)/q\}+\beta/q$ ($j_0=\lfloor q\theta\rfloor$, $\beta=\{q\theta\}$), and Lemma 1 gives weights $w_ke(-kj_0/q)$ of the same moduli,
with kernels $e(M_1(\cdot))D_{M_2-M_1}$; the reduction to $p/q$ produces $O(1)$ extra arithmetic-progression Dirichlet kernels (as noted in
[NP §6]). Together with [NP §6 Proposition 2 II] this would give $L_\lambda(W)\sim\frac{2}{\pi^3}(s+s')\log^2\lambda$ for a polygon $W$ with $s$ sides,
no two parallel, $s'$ of which have irrational slopes all of irrationality exponent $2$. Parallel irrational sides lead to coherent
combinations of peaks whose phases depend on $\lambda$; not analysed.

## 10. Numerical evidence [numerical]

Code: `code_A/ilam.py` (FFT evaluation of $I_\lambda$, Riemann sum on $8M$ points, $M\ge\lambda+1$; relative accuracy $\approx10^{-4}$, checked against
oversampling 4/16/32), `code_A/sweep.py` (convergent denominators), `code_A/sweep2.py` (log grid). Outputs: `code_A/*.txt`.

- Lemma 1 checked against direct summation for 5 rationals: max error $\le8\cdot10^{-12}$.
- Golden ratio, $\lambda=F_n-1$, $13\le F_n\le3.5\cdot10^6$: $I_\lambda-\frac2{\pi^3}\log^2\lambda$ rises to $1.715$ (at $\lambda\approx4.6\cdot10^4$) and then
  slowly decreases to $1.607$ (at $\lambda\approx3.5\cdot10^6$) while $\log^2\lambda$ grows from $86$ to $227$; a leading constant different from
  $\frac2{\pi^3}=0.064503$ by more than $\approx10^{-3}$ would be visible. Second differences of $I(F_n-1)$ in $n$ average $0.0274$ over the last 15
  (prediction $\frac4{\pi^3}\log^2\varphi=0.0299$ minus an $O(1/n)$ correction).
- $\sqrt2-1$: $I-\frac2{\pi^3}\log^2\lambda\in[1.61,1.71]$ for $\lambda\in[1.4\cdot10^4,2.7\cdot10^6]$. $e-2$ (unbounded quotients, $\mu=2$): $1.45$–$1.61$ up to $5\cdot10^6$.
  Random $\alpha$ (quotients $1,1,1,4,3,1,189,1,\dots$): after the scale $q_7=11196$, $I-\frac2{\pi^3}\log^2\lambda\in[0.8,1.3]$ up to $3\cdot10^6$.
- $\alpha=[0;1,2,1,3,1,2,1,1,2,5000,1,1,\dots]$ ($q_9=322$, $q_{10}=1610125$): inside $[q_9,q_{10})$, $I_\lambda$ is linear in $\log\lambda$ with slope
  $0.968$, matching the exact slope $\frac4{\pi^2}\big(\sum_{k\in K_q}|w_k|+w_0\big)=0.964$ for $q=322$ (the $w_0$ peak included). After $q_{10}$ the deficit
  relative to $\frac{2}{\pi^3}\log^2\lambda$ is $\approx4.5$, versus $\frac2{\pi^3}\log^2a_{10}=4.68$ predicted by the conjectural general formula of §11.

## 11. Open ends and the next smallest steps

1. **General formula (conjecture, [numerical] support only).** For every irrational $\alpha$ and $q_n\le\lambda<q_{n+1}$:
   $I_\lambda(\alpha)=\frac{2}{\pi^3}\big[\log^2\lambda-\log^2\frac{\lambda}{q_n}-\sum_{m<n}\log^2\frac{q_{m+1}}{q_m}\big]+o(\log^2\lambda)$.
   Heuristic: a peak $k$ with $q_m\le|k|<q_{m+1}$ belongs to a "comb" of spacing $\|q_m\alpha\|\approx1/q_{m+1}$ and dominates only a radius
   $\asymp1/q_{m+1}$ instead of $1/|k|$, losing $\frac{4}{\pi^2}|w_k|\log\frac{q_{m+1}}{|k|}$; summing over the comb gives $\frac{2}{\pi^3}\log^2\frac{q_{m+1}}{q_m}$. This would give
   $\omega(\alpha),\Omega(\alpha)$ for every $\alpha$. Missing lemma: a version of Steps 1–2 where the cores of comb members have radius
   $\min(\frac1{|k|},\|q_m\alpha\|)/Y'$ and the off-core $L^2$ bound exploits the cotangent identity inside each comb (the crude bound
   $\Sigma_2\gtrsim\sum_m a_{m+1}$ is too large when $\log a_{m+1}\asymp\log q_m$).
2. Error term: numerics suggest $I_\lambda(\alpha)=\frac2{\pi^3}\log^2\lambda+O(\log\lambda)$ (perhaps even $+O(1)$) for bounded type; Theorem 2 gives
   $O(\log\lambda\log\log\lambda)$.
3. Audit checklist (for the hostile auditor): Lemma 3 constant uniform in $N$ and in the atoms; Step 1 case analysis (needs $Y'\ge4/c$);
   Step 2 off-diagonal bound and $D/r_k\le qY'$; Step 3 inclusion $\mathrm{core}_k\setminus\{k^*=k\}\subseteq\dots$; Step 6 boundary terms; Lemma 2 for $\gamma<0$.
