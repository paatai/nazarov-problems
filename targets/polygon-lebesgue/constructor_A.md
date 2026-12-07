# Constructor A — N135 / P006-Q1 (polygon-lebesgue)

Author: Curated by Paata Ivanisvili. Version 4 (2026-12-07; v3 added §9.2–9.4: inhomogeneous sums and general polygons; v4 re-proves the cited polygon inputs of [NP]
(formula (*), NP §6 Proposition 2 I, and II for exponent-2 slopes) in §9.1 and §9.3, so the polygon results no longer depend on them). Full proofs of the main results below. Tags follow `targets/ROLES.md`; "[proof written]" means a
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
**[proof written, §9.1 (Lemmas 7–8 and Proposition 9 re-prove formula (*) of [NP] and $\iint|\widetilde{\mathcal D}_\lambda|=\frac6{\pi^3}\log^2\lambda+O(\log\lambda)$); the
"no limit" part uses [NP, Proposition (4)], cited]**

**Theorem 2′ (inhomogeneous sums, §9.2).** Theorems 1–2 hold for $\sum_{m=M_1}^{M_2}\{\alpha m+\theta\}e(mt)$ with any real shift $\theta$
and any window ($\log\lambda$ replaced by $\log N$, $N=M_2-M_1$; $q_n\le\max(|M_1|,|M_2|)<q_{n+1}$). **[proof written, §9.2]**

**Corollary 5 (polygons without parallel sides).** If $W$ has $s$ sides, no two parallel, $s'$ of them with irrational slopes, all of
irrationality exponent $2$, then $L_\lambda(W)/\log^2\lambda\to\frac2{\pi^3}(s+s')$; e.g. $\frac{12}{\pi^3}$ for a triangle with three quadratic-irrational
slopes. **[proof written, §9.3 (Lemmas 7, 10, 11 and Proposition 12 re-prove the needed parts of [NP §6, Proposition 2])]**

**Proposition 6 (parallel sides).** If every irrational slope of $W$ has irrationality exponent $2$ and its sides lie on at most two lines
(e.g. $W$ convex), then $L_\lambda(W)=\frac1{2\pi^2}\big(\sum_j\mathcal M_{\alpha_j}+\sum_{\alpha_j\notin\mathbb Q}\mathcal M_{\alpha_j}\big)\log^2\lambda+o(\log^2\lambda)$ (NP's notation).
**[proof written, §9.4, using Lemma 7′ and Proposition 12(b) of §9.3]**

**Lemma 7′ and Proposition 12 ([NP §6, Proposition 2], which NP prove in outline).** Part I holds for every polygon. Part II holds for every
polygon whose irrational slopes all have exponent $2$. For every polygon,
$L_\lambda=\iint|\widetilde{\mathcal D}_\lambda|+\iint|\sum_\Gamma\varepsilon(\Gamma)e(\lambda\nu_\Gamma s)f_{\Gamma,\lambda}(t+\alpha_\Gamma s)|+O(\log\lambda\log\log\lambda)$ (the general form of (*)). **[proof written, §9.3]**

So the answer to N135 is **yes**: e.g. for the triangle $W_\alpha$ with $\alpha=(\sqrt5-1)/2$ (one side of irrational slope),
$L_\lambda(W_\alpha)/\log^2\lambda\to8/\pi^3$, i.e. the irrational side counts as two sides in the constant $\frac{2}{\pi^3}\#\{\text{sides}\}$; and also for
polygons all of whose slopes are irrational (Corollary 5). In general, each irrational direction of exponent $2$ counts twice (Proposition 6).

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

Let $\alpha$ be irrational, $q=q_n\ge2$, $p=p_n$, $1\le\lambda<q_{n+1}$. Then $|I_\lambda(\alpha)-I_\lambda(p/q)|\le C\log(\lambda+2)$.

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

## 9. Polygons [proof written; only the "no limit" statements cite [NP (4)]]

### 9.1 The triangle $W_\alpha$ (Corollary 4)

**Self-contained proof of Corollary 4, "if" part [proof written].** The two inputs below were cited in v2; Lemmas 7–8 and
Proposition 9 prove them, so the "if" part of Corollary 4 now needs no cited result (the "only if" part still uses [NP (4)]).

**Lemma 7 (integral term; polygons without parallel sides).** Let $W$ be a polygon with $s$ edges, no two parallel, and
$\widetilde{\mathcal D}_{W,\lambda}(t,s)=\iint_{\lambda W}e(xt+ys)\,dx\,dy$. Then $\iint_{[-\frac12,\frac12]^2}|\widetilde{\mathcal D}_{W,\lambda}|=\frac{2s}{\pi^3}\log^2\lambda+O_W(\log\lambda)$ ($\lambda\ge2$).

*Proof.* $\widetilde{\mathcal D}_{W,\lambda}(t,s)=\lambda^2\hat\chi_W(\lambda t,\lambda s)$ with $\hat\chi_W(\zeta)=\iint_We(x\cdot\zeta)dx$, so the left side is $\iint_Q|\hat\chi_W|$, $Q=[-\frac\lambda2,\frac\lambda2]^2$. For
$\zeta\ne0$, Gauss–Green applied to the field $e(x\cdot\zeta)\zeta/(2\pi i|\zeta|^2)$ gives $\hat\chi_W(\zeta)=\frac1{2\pi i|\zeta|^2}\sum_e(\zeta\cdot\nu_e)\hat\sigma_e(\zeta)$, where $\nu_e$ is
the outer unit normal of the edge $e$, $u_e$ its unit tangent, $\ell_e$ its length, and $|\hat\sigma_e(\zeta)|=|\int_0^{\ell_e}e(x\,\zeta\cdot u_e)dx|=\big|\frac{\sin(\pi\ell_e\zeta\cdot u_e)}{\pi\zeta\cdot u_e}\big|\le\frac1{\pi|\zeta\cdot u_e|}$.
Fix $\epsilon\in(0,\frac12]$ so small that the cones $\Gamma_e=\{|\zeta\cdot u_e|\le\epsilon|\zeta\cdot\nu_e|\}$ satisfy $|\zeta\cdot u_{e'}|\ge c_0|\zeta|$ on $\Gamma_e$ for $e'\ne e$ (possible
because the $\nu_e$ are pairwise non-parallel). (i) $|\zeta|\le1$: $|\hat\chi_W|\le|W|$. (ii) $|\zeta|\ge1$ outside all cones: $|\zeta\cdot u_e|\ge\frac\epsilon2|\zeta|$ for every $e$, so
$|\hat\chi_W|\le\frac{C_W}{\epsilon|\zeta|^2}$, whose integral over $1\le|\zeta|\le\lambda$ is $O(\epsilon^{-1}\log\lambda)$. (iii) $|\zeta|\ge1$ in $\Gamma_e$: the other edges contribute
$\le\frac{C_W}{c_0|\zeta|^2}$, i.e. $O(\log\lambda)$ in total. In coordinates $\rho=\zeta\cdot\nu_e$, $\tau=\zeta\cdot u_e$ the $e$-term has modulus
$\frac{|\rho|}{2\pi(\rho^2+\tau^2)}\frac{|\sin\pi\ell_e\tau|}{\pi|\tau|}$; replacing $\frac{|\rho|}{\rho^2+\tau^2}$ by $\frac1{|\rho|}$ costs at most $\frac{|\tau|}{2\pi^2|\rho|^3}$, whose integral over $|\tau|\le\epsilon|\rho|$ is
$\le\frac{\epsilon^2}{2\pi^2|\rho|}$, again $O(\log\lambda)$ in total. Since $|\rho|\le|\zeta|\le2|\rho|$ on $\Gamma_e$ and $\{|\zeta|\le\frac\lambda2\}\subseteq Q\subseteq\{|\zeta|\le\frac\lambda{\sqrt2}\}$, and the
integrand is nonnegative, it remains to evaluate, for $R\in[\frac\lambda4,\lambda]$,
$\frac1{2\pi^2}\int_{1\le|\rho|\le R}\frac{1}{|\rho|}\int_{|\tau|\le\epsilon|\rho|}\frac{|\sin\pi\ell_e\tau|}{|\tau|}d\tau\,d\rho$. As in Lemma 5 ($|\sin\pi x|=\frac2\pi+g(x)$, $g$ of mean $0$ with bounded primitive),
the inner integral is $\frac4\pi\log^+(\epsilon|\rho|)+O_{\ell_e}(1)$, so the double integral is $\frac1{2\pi^2}\cdot\frac4\pi\cdot2\cdot\frac12\log^2(\epsilon R)+O(\log R)=\frac2{\pi^3}\log^2\lambda+O_{W}(\log\lambda)$.
Summing over the $s$ edges proves the lemma. $\square$

**Lemma 8 (decomposition; [NP §1], written out).** Let $\alpha>0$, $\lambda\ge2$ an integer, $\Sigma_\lambda(\tau)=\sum_{m=0}^\lambda\{\alpha m\}e(m\tau)$. Then
$\mathcal D_\lambda(t,s)=\widetilde{\mathcal D}_\lambda(t,s)-\Sigma_\lambda(t+\alpha s)+R_\lambda(t,s)$ for $W=W_\alpha$, with $\iint_{[-\frac12,\frac12]^2}|R_\lambda|\le C_\alpha\log\lambda$.

*Proof.* $\lambda W_\alpha\cap\mathbb Z^2=\{(m,n):0\le m\le\lambda,\ 0\le n\le\alpha m\}$. For $A\ge0$ and $s\ne0$, with Stieltjes integrals over $[0,A]$ (the atom of
$d\lfloor x\rfloor$ and of $d\{x\}$ at $0$ included; $\{0^-\}=1$) and integration by parts,
$$\sum_{n=0}^{\lfloor A\rfloor}e(ns)=\int_{[0,A]}e(xs)\,d\lfloor x\rfloor=\int_0^Ae(xs)dx-\int_{[0,A]}e(xs)\,d\{x\}=\int_0^Ae(xs)dx-\{A\}e(As)+1+2\pi is\int_0^A\{x\}e(xs)dx .$$
With $\{x\}=\frac12-\sum_{r\ne0}\frac{e(rx)}{2\pi ir}$ (boundedly convergent symmetric partial sums),
$2\pi is\int_0^A\{x\}e(xs)dx=\frac{e(As)-1}2-\sum_{r\ne0}\frac{s}{2\pi ir(r+s)}\big(e(A(r+s))-1\big)$. Put $A=\alpha m$, multiply by $e(mt)$ and sum over $0\le m\le\lambda$:
$$\mathcal D_\lambda=S_1-\Sigma_\lambda(t+\alpha s)+D_\lambda(t)+\tfrac12\big(D_\lambda(t+\alpha s)-D_\lambda(t)\big)-\sum_{r\ne0}\frac{s}{2\pi ir(r+s)}\big(D_\lambda(t+\alpha(r+s))-D_\lambda(t)\big),$$
$S_1=\frac{D_\lambda(t+\alpha s)-D_\lambda(t)}{2\pi is}$. For each $s\in[-\frac12,\frac12]$ the last three terms have $t$-norm $\le C\Lambda_\lambda$ (as $|r+s|\ge|r|/2$). Next,
$S_1-\widetilde{\mathcal D}_\lambda=\frac{\Delta(t+\alpha s)-\Delta(t)}{2\pi is}$ with $\Delta(\xi)=D_\lambda(\xi)-\int_0^\lambda e(x\xi)dx$, and $|\Delta(\xi)|\le C$ for $|\xi|\le\frac34$ (write $\frac1{e(\xi)-1}=\frac1{2\pi i\xi}+O(1)$).
Split $s$: for $|s|\le\lambda^{-2}$ use $|S_1|+|\widetilde{\mathcal D}_\lambda|\le2\alpha\lambda^2$; for $\lambda^{-2}\le|s|\le\frac1{4\alpha}$ (so $|t+\alpha s|\le\frac34$) use $|S_1-\widetilde{\mathcal D}_\lambda|\le\frac{C}{|s|}$; for
$|s|\ge\frac1{4\alpha}$ use $|S_1|+|\widetilde{\mathcal D}_\lambda|\le4\alpha\big(|D_\lambda(t+\alpha s)|+|D_\lambda(t)|+|\frac{e(\lambda(t+\alpha s))-1}{2\pi(t+\alpha s)}|+|\frac{e(\lambda t)-1}{2\pi t}|\big)$, whose $t$-integral is
$O_\alpha(\log\lambda)$. Altogether $\iint|R_\lambda|\le C_\alpha\log\lambda$. $\square$

**Proposition 9 (formula (*) of [NP]).** For $\alpha>0$ and integers $\lambda\ge3$:
$L_\lambda(W_\alpha)=\iint_{[-\frac12,\frac12]^2}|\widetilde{\mathcal D}_\lambda|+I_\lambda(\alpha)+O_\alpha(\log\lambda\log\log\lambda)$.

*Proof.* By Lemma 8, $L_\lambda=\iint|\widetilde{\mathcal D}_\lambda-\Sigma_\lambda(t+\alpha s)|+O(\log\lambda)$. Let $B=\{|s|<1/\log\lambda\}$. For every $s$, $\int_0^1|\Sigma_\lambda(t+\alpha s)|dt=I_\lambda(\alpha)$, and
$I_\lambda(\alpha)\le C\log^2\lambda$ (Lemmas 1–2 with $q_n\le\lambda<q_{n+1}$: $I_\lambda\le(w_0+\sum_k|w_k|)\Lambda_\lambda+C\log\lambda$); so $\iint_B|\Sigma_\lambda(t+\alpha s)|=\frac2{\log\lambda}I_\lambda=O(\log\lambda)$.
From $\widetilde{\mathcal D}_\lambda=\frac1{2\pi is}\big(\frac{e(\lambda(t+\alpha s))-1}{2\pi i(t+\alpha s)}-\frac{e(\lambda t)-1}{2\pi it}\big)$, $\int_{-1/2}^{1/2}|\widetilde{\mathcal D}_\lambda(t,s)|dt\le\frac{C_\alpha\log\lambda}{|s|}$, so
$\iint_{B^c}|\widetilde{\mathcal D}_\lambda|=O_\alpha(\log\lambda\log\log\lambda)$. Hence $L_\lambda=\iint_B|\widetilde{\mathcal D}_\lambda|+\iint_{B^c}|\Sigma_\lambda(t+\alpha s)|+O(\log\lambda\log\log\lambda)=\iint|\widetilde{\mathcal D}_\lambda|+I_\lambda(\alpha)+O(\log\lambda\log\log\lambda)$. $\square$

*Proof of Corollary 4.* $W_\alpha$ has edges of slopes $0,\infty,\alpha$, pairwise non-parallel, so Lemma 7 gives $\iint|\widetilde{\mathcal D}_\lambda|=\frac6{\pi^3}\log^2\lambda+O(\log\lambda)$; with
Proposition 9, $L_\lambda(W_\alpha)=\frac6{\pi^3}\log^2\lambda+I_\lambda(\alpha)+O(\log\lambda\log\log\lambda)$, and Corollary 3 gives the limit $\frac8{\pi^3}$ when $\mu(\alpha)=2$ and no limit when
$\mu(\alpha)>2$ (the latter via [NP (4)]). For bounded type: $L_\lambda(W_\alpha)=\frac8{\pi^3}\log^2\lambda+O_A(\log\lambda\log\log\lambda)$. $\square$

*Original (v2) form of the argument, kept for reference.* Cited inputs: (i) [NP §0 item 3), formula (*); re-derived in NP §1] $L_\lambda(W_\alpha)=\iint|\widetilde{\mathcal D}_\lambda|+I_\lambda(\alpha)+O(\log\lambda\log\log\lambda)$;
(ii) [NP §0 item 3) ("the first term is equivalent to $\frac6{\pi^3}\log^2\lambda$"); NP §6 Proposition 2 I) with $\mathcal M_\alpha=\frac4\pi$ for each of the
three pairwise non-parallel sides] $\iint|\widetilde{\mathcal D}_\lambda|\sim\frac6{\pi^3}\log^2\lambda$.
Both $L_\lambda(W_\alpha)$ and $I_\lambda(\alpha)$ depend only on $\lfloor\lambda\rfloor$. With Corollary 3: $\mu(\alpha)=2\Rightarrow L_\lambda(W_\alpha)/\log^2\lambda\to\frac8{\pi^3}$;
$\mu(\alpha)>2\Rightarrow$ no limit. I checked the derivation of (*) from the decomposition $\mathcal D_\lambda=\widetilde{\mathcal D}_\lambda-\sum_m\{\alpha m\}e(m(t+\alpha s))+R$,
$\|R\|_1\le C\log\lambda$ ([NP §1]): splitting at $|s|=1/\log\lambda$ and using that for each $s$ the $t$-integral of the middle term equals $I_\lambda(\alpha)$
gives (*); the decomposition itself is NP's (Euler–Maclaurin in $n$ plus the Fourier series of $\{n\}$), which I did not re-verify line by line.

### 9.2 Inhomogeneous sums (Theorems 1′, 2′) [proof written]

For integers $M_1\le M_2$, $N=M_2-M_1$, and reals $\beta,\theta$ put $f_\beta(t)=\sum_{m=M_1}^{M_2}\{\beta m+\theta\}e(mt)$ and
$E(\tau)=\sum_{m=M_1}^{M_2}e(m\tau)=e(M_1\tau)D_N(\tau)$, so $|E|=|D_N|$.

**Theorem 1′.** Under $(\mathrm S_c)$ for $p/q$ ($q\ge2$, $L=\log q+2$), for all integers $M_1\le M_2$ with $N\ge2$ and all real $\theta$:
$$\Big|\,\|f_{p/q}\|_1-\frac2{\pi^3}\Big[\log^2N-\Big(\log^+\frac Nq\Big)^2\Big]\Big|\le C(\log N+L)\Big(\log L+\log\frac1c\Big).$$
*Proof.* Let $j_0=\lfloor q\theta\rfloor$, $\beta_0=q\theta-j_0\in[0,1)$, $\bar p$ an inverse of $p$ mod $q$. For every integer $m$,
$\{pm/q+\theta\}=\{\frac{pm+j_0}q\}+\frac{\beta_0}q$ (the numerator $((pm+j_0)\bmod q)+\beta_0$ is $<q$), and $pm+j_0\equiv p(m+\bar pj_0)\pmod q$, so
Lemma 1 gives $\{\frac{pm+j_0}q\}=w_0+\sum_{k\in K_q}w_k\,e(-kj_0/q)\,e(-mx_k)$. Hence
$$f_{p/q}(t)=\Big(w_0+\frac{\beta_0}q\Big)E(t)+\sum_{k\in K_q}w_k\,e(-kj_0/q)\,E(t-x_k).$$
The weights have the moduli $|w_k|$ of Lemma 1 and $|E|=|D_N|$, so §7 applies verbatim with $\lambda$ replaced by $N$ and
$T_k(t)=w_ke(-kj_0/q)E(t-x_k)$: (7.1) holds with $\Lambda_N$ (as $w_0+\beta_0/q\le1$); (F1)–(F4), Steps 1–3 and the majorant $M$ use only
$|T_k|$; Lemma 3 holds for the kernels $E$ with the same constant, because
$\sum_jc_jE(t-y_j)=e((M_2+1)t)\big[-\frac12\nu_2(\mathbb T)-\frac i2H\nu_2(t)\big]-e(M_1t)\big[-\frac12\nu_3(\mathbb T)-\frac i2H\nu_3(t)\big]$ with
$\nu_2=\sum_jc_je(-(M_2+1)y_j)\delta_{y_j}$, $\nu_3=\sum_jc_je(-M_1y_j)\delta_{y_j}$; Lemma 5 and Step 6 involve only $|D_N|$. $\square$

**Lemma 2′.** Let $\alpha$ be irrational, $q=q_n\ge2$, $p=p_n$, and $B=\max(|M_1|,|M_2|)<q_{n+1}$. Then for every real $\theta$,
$\big|\|f_\alpha\|_1-\|f_{p/q}\|_1\big|\le C\log(N+2)$.

*Proof.* $\gamma=\alpha-p/q$ has $|\gamma|<\frac1{qq_{n+1}}$, so $|\gamma m|<\frac1q$ for $M_1\le m\le M_2$. With $j_0,\beta_0$ as above and
$r_m=(pm+j_0)\bmod q$: $\{pm/q+\theta\}=\frac{r_m+\beta_0}q$ and $\alpha m+\theta\equiv\frac{r_m+\beta_0}q+\gamma m\pmod1$. If $1\le r_m\le q-2$ the right side
lies in $(0,1)$; if $r_m=0$ it lies in $(-\frac1q,\frac2q)$; if $r_m=q-1$ it lies in $(\frac{q-2}q,\frac{q+1}q)$. Hence
$\{\alpha m+\theta\}=\{pm/q+\theta\}+\gamma m-\mathbb 1_{P_+}(m)+\mathbb 1_{P_-}(m)$ with $P_+=\{m:r_m=q-1,\ \gamma m\ge\frac{1-\beta_0}q\}$,
$P_-=\{m:r_m=0,\ \gamma m<-\frac{\beta_0}q\}$. Each $P_\pm\cap[M_1,M_2]$ is a residue class mod $q$ cut by a half-line, i.e. an arithmetic
progression of difference $q$, so $\|\sum_{m\in P_\pm\cap[M_1,M_2]}e(mt)\|_1\le\max_{J\le N}\Lambda_J\le C\log(N+2)$. Finally
$\sum_{m=M_1}^{M_2}m\,e(mt)=e(M_1t)\big[M_1D_N(t)+\sum_{j=0}^Nj\,e(jt)\big]$ has norm $\le C(|M_1|+N)\log(N+2)\le3CB\log(N+2)$, and $|\gamma|B<\frac1q$. $\square$

**Theorem 2′.** Let $\alpha$ be irrational, $M_1\le M_2$ integers, $N=M_2-M_1\ge e^2$, $B=\max(|M_1|,|M_2|)\le\rho N$ with $\rho\ge1$, and let $n$
satisfy $q_n\le B<q_{n+1}$, $q_n\ge2$. Then for every real $\theta$
$$\Big|\,\|f_\alpha\|_1-\frac2{\pi^3}\Big[\log^2N-\Big(\log^+\frac N{q_n}\Big)^2\Big]\Big|\le C\log(\rho N)\big(\log\log(\rho N)+\log(A_n+2)\big),\qquad
\log^+\frac N{q_n}\le\log(2a_{n+1}+2).$$
*Proof.* Lemma 2′, Lemma 4 and Theorem 1′ with $q=q_n\le\rho N$ (so $L\le2\log(\rho N)$, $\log L\le2\log\log(\rho N)$, $\log N+L\le3\log(\rho N)$);
and $N\le2B<2q_{n+1}\le2(a_{n+1}+1)q_n$. $\square$

### 9.3 General polygons: NP Proposition 2 re-proved (Lemmas 7′, 10, 11; Proposition 12); Corollary 5 [proof written]

Setting of [NP §6] (draft lines 1206–1531). $W$ is compact, the closure of its interior, and $\partial W$ is a finite union of segments; a
*side* is a maximal segment of $\partial W$ (collinear sides of a non-convex $W$ count as parallel). Fix $n_0\in\mathbb Z$ with $W\subset\{y\ge n_0\}$.
For a non-vertical side $\Gamma=\{a_\Gamma\le x\le b_\Gamma,\ y=\alpha_\Gamma x+\nu_\Gamma\}$ let $T(\Gamma)=\{a_\Gamma\le x\le b_\Gamma,\ n_0\le y\le\alpha_\Gamma x+\nu_\Gamma\}$,
$\varepsilon(\Gamma)=+1$ if $W$ lies below $\Gamma$ near $\Gamma$ and $-1$ otherwise, and
$f_{\Gamma,\lambda}(t)=\sum_{a_\Gamma\lambda\le m\le b_\Gamma\lambda}\{\alpha_\Gamma m+\lambda\nu_\Gamma\}e(mt)$. For a slope $\alpha$ let
$Q_\alpha(t,s)=\sum_{\Gamma:\alpha_\Gamma=\alpha}\varepsilon(\Gamma)e(\nu_\Gamma\lambda s)f_{\Gamma,\lambda}(t)$,
$\mathcal G_\alpha(t,s)=\sum_{\Gamma:\alpha_\Gamma=\alpha}\varepsilon(\Gamma)e(\nu_\Gamma s)(e(b_\Gamma t)-e(a_\Gamma t))$ and $\mathcal M_\alpha$ the invariant (Bohr) mean of $|\mathcal G_\alpha|$ on $\mathbb R^2$
(vertical sides: same definition with the axes exchanged; they have no boundary term). NP Proposition 2, with $\alpha_1,\dots,\alpha_d$ the distinct slopes:
I) $\iint|\widetilde{\mathcal D}_\lambda|=\frac1{2\pi^2}\big(\sum_j\mathcal M_{\alpha_j}+o(1)\big)\log^2\lambda$;
II) $L_\lambda=\iint|\widetilde{\mathcal D}_\lambda|+\sum_j\iint_{[-\frac12,\frac12]^2}|Q_{\alpha_j}(t,s)|\,dt\,ds+o(\log^2\lambda)$.
A single side gives $\mathcal M_\alpha=\mathrm{mean}\,|e((b-a)t)-1|=\frac4\pi$, so $\frac1{2\pi^2}\mathcal M_\alpha=\frac2{\pi^3}$ (consistent with [NP §0 item 2)]). NP prove I–II
only in outline ("it is easy to check", "see [] for details"). Lemma 7′ proves I; Proposition 12 proves II when every irrational slope has
exponent $2$, which is the only case used below.

**Lemma 7′ (NP Proposition 2 I).** For every such $W$, $\iint_{[-\frac12,\frac12]^2}|\widetilde{\mathcal D}_{W,\lambda}|=\frac1{2\pi^2}\sum_j\mathcal M_{\alpha_j}\log^2\lambda+o(\log^2\lambda)$. Moreover, for
$\frac1\lambda\le\eta\le\frac12$: $\iint_{[-\frac12,\frac12]^2\setminus[-\eta,\eta]^2}|\widetilde{\mathcal D}_{W,\lambda}|\le C_W\log\lambda\,\log\frac2\eta$.

*Proof.* Tail bound: Gauss–Green as in Lemma 7 gives $|\hat\chi_W(\zeta)|\le\frac1{2\pi|\zeta|}\sum_e\min(\ell_e,\frac1{\pi|\zeta\cdot u_e|})$. In polar coordinates the angular
integral of $\min(\ell_e,\frac1{\pi r|\cos\psi|})$ is $\le\frac2r(1+\log^+(\pi\ell_er))$ (use $|\cos\psi|\ge\frac2\pi\,\mathrm{dist}(\psi,\frac\pi2+\pi\mathbb Z)$), and the region is contained in
$\{\eta\lambda\le|\zeta|\le\lambda\}$; integrate $\frac{dr}{2\pi}$. Main term: group the edges into direction classes $j$ (normals $\pm\nu_j$, tangent $u_j$) and take
cones $\Gamma_j=\{|\zeta\cdot u_j|\le\epsilon|\zeta\cdot\nu_j|\}$ as in Lemma 7; as there, everything except the class-$j$ terms inside $\Gamma_j$ contributes
$O_W(\log\lambda)$. Write the points of an edge $e$ of class $j$ as $c_e\nu_j+yu_j$, $a_e\le y\le b_e$, and $\nu_e=\sigma_e\nu_j$. With $\rho=\zeta\cdot\nu_j$, $\tau=\zeta\cdot u_j$,
$$\sum_{e\in j}\frac{(\zeta\cdot\nu_e)\,\hat\sigma_e(\zeta)}{2\pi i|\zeta|^2}=-\frac{\rho\,\mathcal H_j(\tau,\rho)}{4\pi^2|\zeta|^2\,\tau},\qquad \mathcal H_j(\tau,\rho)=\sum_{e\in j}\sigma_e\,e(c_e\rho)\big(e(b_e\tau)-e(a_e\tau)\big).$$
$\mathcal H_j$ is $\pm\mathcal G_{\alpha_j}$ composed with a linear bijection of $\mathbb R^2$ (for $y=\alpha x+\nu$: $c_e=\nu/\sqrt{1+\alpha^2}$, the coordinate along $u_j$ is
$\sqrt{1+\alpha^2}\,x+\alpha\nu/\sqrt{1+\alpha^2}$, and $\sigma_e=\varepsilon(\Gamma)$). Bohr means are invariant under linear bijections (they are limits along any
Følner sequence), so $F=|\mathcal H_j|$ has mean $\mathcal M_{\alpha_j}$. Replacing $\frac{|\rho|}{|\zeta|^2}$ by $\frac1{|\rho|}$ and discarding $|\tau|\le1$ (where $|\mathcal H_j|\le C_W|\tau|$) cost
$O(\log\lambda)$ as in Lemma 7. It remains to show that, uniformly for $R\in[\frac\lambda4,\lambda]$,
$$J(R)=\int_{1\le|\rho|\le R}\frac1{|\rho|}\int_{1\le|\tau|\le\epsilon|\rho|}\frac{F(\tau,\rho)}{|\tau|}\,d\tau\,d\rho=2\mathcal M_{\alpha_j}\log^2R+o(\log^2R),$$
since then the class-$j$ cone contributes $\frac1{4\pi^2}J=\frac{\mathcal M_{\alpha_j}}{2\pi^2}\log^2\lambda+o(\log^2\lambda)$. $F$ is uniformly almost periodic (a.p.) on $\mathbb R^2$ (a continuous
function of finitely many characters). Approximating $F$ uniformly by trigonometric polynomials: $\frac1U\int_x^{x+U}F(\tau,\rho)\,d\tau\to\bar F(\rho)$ as
$U\to\infty$, uniformly in $x$ and $\rho$, and $\bar F$ is a.p. with mean $\mathcal M_{\alpha_j}$. Integrating by parts against $\Phi(\tau)=\int_0^\tau(F(\cdot,\rho)-\bar F(\rho))$,
which is $o(|\tau|)$ uniformly in $\rho$, gives $\int_{1\le|\tau|\le T}\frac{F(\tau,\rho)}{|\tau|}d\tau=2\bar F(\rho)\log^+T+\theta(T)\log^+T+O(1)$ with $\theta(T)\to0$ independent of $\rho$.
With $H(X)=\int_{1/\epsilon}^X\bar F=\mathcal M_{\alpha_j}X+o(X)$, integration by parts gives
$\int_{1/\epsilon}^R\frac{\bar F(\rho)\log(\epsilon\rho)}\rho d\rho=\frac{\mathcal M_{\alpha_j}}2\log^2R+o(\log^2R)$, and the same holds for $\rho<0$. Hence $J(R)=4\cdot\frac{\mathcal M_{\alpha_j}}2\log^2R+o(\log^2R)$. $\square$

(With one edge per class, $F=2|\sin\pi\ell_e\tau|$ and all errors are $O(\log\lambda)$; this is Lemma 7.)

**Lemma 10 (decomposition; [NP §6], written out).** For every integer $\lambda\ge2$,
$$\mathcal D_{W,\lambda}(t,s)=\widetilde{\mathcal D}_{W,\lambda}(t,s)-\sum_{\Gamma\ \text{non-vertical}}\varepsilon(\Gamma)\,e(\lambda\nu_\Gamma s)\,f_{\Gamma,\lambda}(t+\alpha_\Gamma s)+R_\lambda(t,s),\qquad \iint|R_\lambda|\le C_W\log\lambda .$$
*Proof.* On a vertical line $x=x_0$ through no vertex, $W\cap\{x=x_0\}$ is a disjoint union of closed intervals $[\beta_i,\tau_i]$, each $\tau_i$ on a side
with $\varepsilon=+1$ and each $\beta_i$ on a side with $\varepsilon=-1$; so $\chi_W=\sum_\Gamma\varepsilon(\Gamma)\chi_{T(\Gamma)}+\sum_{\varepsilon(\Gamma)=-1}\chi_\Gamma$ on that line (sums over
non-vertical sides). The lattice
points of $\lambda W$ on the finitely many exceptional lines $m=\lambda x_v$ change $\mathcal D$ by $O_W(1)$ terms $e(mt)\sum_{n\in J}e(ns)$ ($J$ an interval of
length $O(\lambda)$), each of $L^1$ norm $O(\log\lambda)$. A term $\chi_{\lambda\Gamma}$ gives at most one lattice point (irrational slope) or a sum
$e(m_1t+n_1s)D_J(q't+p's)$ (slope $p'/q'$), of norm $O(\log\lambda)$. Moreover $\widetilde{\mathcal D}_W=\sum\varepsilon(\Gamma)\widetilde{\mathcal D}_{T(\Gamma)}$. So it suffices to treat one
trapezoid $T=T(\Gamma)$, with $\Gamma$ of slope $\alpha$, intercept $\nu$ and $x$-range $[a,b]$. Its lattice points are the $(m,n)$ with $a\lambda\le m\le b\lambda$ and $n_0\lambda\le n\le\alpha m+\lambda\nu$.
Apply the identity in the proof of Lemma 8 with $A_m=\alpha m+\lambda(\nu-n_0)\ge0$; note $\{A_m\}=\{\alpha m+\lambda\nu\}$ and $e(n_0\lambda s)e(A_ms)=e(\lambda\nu s)e(\alpha ms)$. With
$E(\xi)=\sum_{a\lambda\le m\le b\lambda}e(m\xi)$ and $N=\#\{m\}-1$ this gives
$$\mathcal D_{T,\lambda}=S_{1,T}-e(\lambda\nu s)f_{\Gamma,\lambda}(t+\alpha s)+R',\qquad S_{1,T}=\sum_me(mt)\int_{n_0\lambda}^{\alpha m+\lambda\nu}e(ys)\,dy=\frac{e(\lambda\nu s)E(t+\alpha s)-e(n_0\lambda s)E(t)}{2\pi is},$$
$R'=e(n_0\lambda s)\big[\frac12E(t)+\frac12e(\lambda(\nu-n_0)s)E(t+\alpha s)-\sum_{r\ne0}\frac{s}{2\pi ir(r+s)}\big(e(\lambda(\nu-n_0)(r+s))E(t+\alpha(r+s))-E(t)\big)\big]$, so
$\|R'(\cdot,s)\|_{L^1}\le C\Lambda_N$ for $|s|\le\frac12$. Also $\widetilde{\mathcal D}_{T,\lambda}=\frac{e(\lambda\nu s)\tilde E(t+\alpha s)-e(n_0\lambda s)\tilde E(t)}{2\pi is}$ with $\tilde E(\xi)=\int_{a\lambda}^{b\lambda}e(x\xi)dx$, and $|E-\tilde E|\le C$
for $|\xi|\le\frac34$. The three-range split of Lemma 8 gives $\iint|S_{1,T}-\widetilde{\mathcal D}_{T,\lambda}|\le C_T\log\lambda$: for $|s|\le\lambda^{-2}$ both terms are $O(\lambda^2)$; for
$\lambda^{-2}\le|s|\le\frac1{4|\alpha|}$ the difference is $\le\frac C{|s|}$; for $|s|\ge\frac1{4|\alpha|}$ both terms are $\le4|\alpha|(|E|+|\tilde E|)$ evaluated at $t$ and at $t+\alpha s$. $\square$

**Lemma 11 (concentration).** Let $\alpha$ be irrational with $\mu(\alpha)=2$, and let $\Gamma_1,\dots,\Gamma_g$ be the sides of $W$ of slope $\alpha$. There are
sets $G_\lambda\subset\mathbb T$ with $|G_\lambda|\to0$ and $\int_{\mathbb T\setminus G_\lambda}|f_{\Gamma_i,\lambda}|=o(\log^2\lambda)$ for each $i$. For bounded type, $|G_\lambda|\le C/\log^2\lambda$ and the
integrals are $O(\log\lambda\log\log\lambda)$.

*Proof.* Let $B=\max_i\max(|M_1^i|,|M_2^i|)\asymp\lambda$, where $M_1^i=\lceil a_{\Gamma_i}\lambda\rceil$ and $M_2^i=\lfloor b_{\Gamma_i}\lambda\rfloor$. Let $q_n\le B<q_{n+1}$, $p/q=p_n/q_n$,
$c=1/(A_n+2)$, $L=\log q_n+2$, and let $G_\lambda=\bigcup_k\mathrm{core}_k$ be the set $G$ of §7 for $p/q$ (independent of $i$). By (F3), $|G_\lambda|\le c/L^2$. Lemma 2′ (its
proof bounds $\|f_\alpha-f_{p/q}\|_1$), the formula in the proof of Theorem 1′ and (7.4) for the kernels $E$ give
$\int_{G_\lambda^c}|f_{\Gamma_i,\lambda}|\le C\log\lambda+CL(\log L+\log(A_n+2))$. This is $o(\log^2\lambda)$ as in the proof of Cor. 3(b). $\square$

**Proposition 12 (NP Proposition 2 II).**
(a) For every $W$: $L_\lambda=\iint|\widetilde{\mathcal D}_{W,\lambda}|+\iint\big|\sum_{\Gamma}\varepsilon(\Gamma)e(\lambda\nu_\Gamma s)f_{\Gamma,\lambda}(t+\alpha_\Gamma s)\big|\,dt\,ds+O_W(\log\lambda\log\log\lambda)$, the sum over
the sides of irrational slope.
(b) If every irrational slope of $W$ has irrationality exponent $2$: $L_\lambda=\iint|\widetilde{\mathcal D}_{W,\lambda}|+\sum_{j:\,\alpha_j\notin\mathbb Q}\iint|Q_{\alpha_j}|+o(\log^2\lambda)$.

*Proof.* (a) Start from Lemma 10. A rational-slope term has $\iint|\cdot|=\|f_{\Gamma,\lambda}\|_1=O(\log\lambda)$ (proof of Corollary 5 below) and is dropped. Every
$\|f_{\Gamma,\lambda}\|_1\le C_W\log^2\lambda$, by Lemmas 1, 2′, 6(iv): $\|f_{p/q}\|_1\le(1+\frac L2)\Lambda_N$ with $q=q_n\le B$. Let $\eta=1/\log\lambda$, $B_\eta=[-\eta,\eta]^2$, and let $g$ be
the displayed sum. Then $\iint_{B_\eta}|g|\le2\eta\sum_\Gamma\|f_{\Gamma,\lambda}\|_1=O(\log\lambda)$, and $\iint_{B_\eta^c}|\widetilde{\mathcal D}_{W,\lambda}|=O(\log\lambda\log\log\lambda)$ by Lemma 7′. Splitting the
integral of $|\widetilde{\mathcal D}-g|$ over $B_\eta$ and $B_\eta^c$ as in Proposition 9 proves (a).
(b) Group $g=\sum_jg_j$ by slope, $g_j(t,s)=Q_{\alpha_j}(t+\alpha_js,s)$, so $\iint|g_j|=\iint|Q_{\alpha_j}|$. The upper bound is the triangle inequality. Lower bound:
let $G_j$ be the sets of Lemma 11 for $\alpha_j$, $\tilde G_j=\{(t,s):t+\alpha_js\in G_j\}$, and $H_j=\tilde G_j\setminus\bigcup_{i\ne j}\tilde G_i$ (pairwise disjoint). Then
$$\iint|g|\ \ge\ \sum_j\iint_{H_j}\Big(|g_j|-\sum_{i\ne j}|g_i|\Big)\ \ge\ \sum_j\iint|g_j|-\sum_j\iint_{\tilde G_j^c}|g_j|-2\sum_{i\ne j}\iint_{\tilde G_i}|g_j| .$$
By Lemma 11, $\iint_{\tilde G_j^c}|g_j|\le\sum_{\Gamma:\alpha_\Gamma=\alpha_j}\int_{G_j^c}|f_{\Gamma,\lambda}|=o(\log^2\lambda)$. For $i\ne j$, put $\delta=\alpha_j-\alpha_i\ne0$ and substitute $u=t+\alpha_is$ (the "simple
observation" of [NP §6]):
$$\iint_{\tilde G_i}|g_j|\le\sum_{\Gamma:\alpha_\Gamma=\alpha_j}\int_{G_i}\int_{-1/2}^{1/2}|f_{\Gamma,\lambda}(u+\delta s)|\,ds\,du\le\frac{1+|\delta|}{|\delta|}\,|G_i|\sum_{\Gamma:\alpha_\Gamma=\alpha_j}\|f_{\Gamma,\lambda}\|_1=o(\log^2\lambda). \qquad\square$$

**Corollary 5.** Let $W$ be a polygon with $s$ sides, no two parallel, of which $s'$ have irrational slopes, each of irrationality
exponent $2$. Then $\lim_{\lambda\to\infty}L_\lambda(W)/\log^2\lambda=\frac2{\pi^3}(s+s')$. For example, a triangle whose three slopes are
distinct quadratic irrationals has limit $\frac{12}{\pi^3}$; so the answer is positive also if "irrational slopes" is read as "all slopes irrational".

*Proof.* Use Proposition 12(b) and Lemma 7. Each slope occurs once, so $\iint|Q_{\alpha_j}|=\|f_{\Gamma,\lambda}\|_{L^1(\mathbb T)}$ for the side $\Gamma$ of slope $\alpha_j$, and
Lemma 7 gives $\iint|\widetilde{\mathcal D}_{W,\lambda}|=\frac{2s}{\pi^3}\log^2\lambda+O(\log\lambda)$. Rational slope $p/q$: by the displayed formula in the proof of Theorem 1′, $\|f_{\Gamma,\lambda}\|_1\le(1+\sum_k|w_k|)\Lambda_N=O_q(\log\lambda)$,
uniformly in the shift. Irrational slope of exponent $2$: Theorem 2′ with $M_1=\lceil a_\Gamma\lambda\rceil$, $M_2=\lfloor b_\Gamma\lambda\rfloor$, $\theta=\lambda\nu_\Gamma$, so
$N=(b_\Gamma-a_\Gamma)\lambda+O(1)$, $B\le(|a_\Gamma|+|b_\Gamma|)\lambda+1$, $\rho$ bounded, $\log q_n\le\log B=\log\lambda+O(1)$; as in the proof of Cor. 3(b),
$\log(A_n+2)+\log(2a_{n+1}+2)=o(\log q_n)$. Hence $\|f_{\Gamma,\lambda}\|_1=\frac2{\pi^3}\log^2\lambda+o(\log^2\lambda)$. Sum over the sides. $\square$

For bounded-type slopes the proof gives $L_\lambda(W)=\frac2{\pi^3}(s+s')\log^2\lambda+O_W(\log\lambda\log\log\lambda)$: by Lemma 11, $|G_j|\le C/\log^2\lambda$ and the
transversality terms are $O(1)$.

*Remark (converse, partial).* Suppose exactly one slope $\alpha_1$ of such a $W$ has $\mu(\alpha_1)>2$ and the other irrational slopes have exponent $2$.
Then $L_\lambda=\frac{2}{\pi^3}(s+s'-1)\log^2\lambda+\|f_{\Gamma_1,\lambda}\|_1+o(\log^2\lambda)$ [proof written: run the proof of Proposition 12(b) with Lemma 11 only for
$\alpha_2,\alpha_3,\dots$ and add the set $U=(\bigcup_{i\ge2}\tilde G_i)^c$, on which $|g|\ge|g_1|-\sum_{i\ge2}|g_i|$; then $\iint_U|g_1|\ge\|f_{\Gamma_1,\lambda}\|_1-\sum_{i\ge2}\iint_{\tilde G_i}|g_1|$ and
$\iint_U|g_i|\le\iint_{\tilde G_i^c}|g_i|$]. So the limit exists iff $\lim\|f_{\Gamma_1,\lambda}\|_1/\log^2\lambda$ exists. NP assert that the inhomogeneous sums satisfy their
(4), i.e. no limit [cited, not re-proved]. With two or more slopes of exponent $>2$ the oscillations of different sides could in principle
compensate each other; open (§11, item 3).

### 9.4 Parallel sides (Proposition 6) [proof written]

**Proposition 6.** Let $W$ be a polygon such that each irrational slope $\alpha_j$ of its sides has irrationality exponent $2$ and the sides of
slope $\alpha_j$ lie on at most two lines (true for every convex $W$). Then
$$L_\lambda(W)=\frac1{2\pi^2}\Big(\sum_{j}\mathcal M_{\alpha_j}+\sum_{j:\ \alpha_j\notin\mathbb Q}\mathcal M_{\alpha_j}\Big)\log^2\lambda+o(\log^2\lambda).$$
So the limit exists, and each irrational direction counts twice.

*Proof.* By Lemma 7′ and Proposition 12(b) it suffices to show, for each irrational slope $\alpha$ with sides $\Gamma_1,\dots,\Gamma_g$ (lines $y=\alpha x+\nu_i$),
$$\iint_{[-\frac12,\frac12]^2}|Q|=\frac{\mathcal M_\alpha}{2\pi^2}\log^2\lambda+o(\log^2\lambda),\qquad Q(t,s)=\sum_{i=1}^g\varepsilon_ie(\nu_i\lambda s)f_{\Gamma_i,\lambda}(t).$$
Write $M_1^i=\lceil a_i\lambda\rceil$, $M_2^i=\lfloor b_i\lambda\rfloor$, $E_i(\tau)=\sum_{m=M_1^i}^{M_2^i}e(m\tau)$, $B=\max_i\max(|M_1^i|,|M_2^i|)\asymp\lambda$, and choose $n$ with
$q_n\le B<q_{n+1}$, $p/q=p_n/q_n$. By Lemma 2′ (for each $i$ and each $s$; the factors $e(\nu_i\lambda s)$ are unimodular) we may replace $\alpha$ by
$p/q$ at cost $O(\log\lambda)$. By the formula in the proof of Theorem 1′, with $j_i=\lfloor q\lambda\nu_i\rfloor$,
$$Q_{p/q}(t,s)=Z(t,s)+\sum_{k\in K_q}w_k\,\mathcal K_k(t-x_k,s),\qquad \mathcal K_k(\tau,s)=\sum_{i=1}^g\varepsilon_i\,e(\nu_i\lambda s-kj_i/q)\,E_i(\tau),$$
where $\|Z(\cdot,s)\|_1\le g\max_i\Lambda_{N_i}=O(\log\lambda)$. Fix $s$. The proof of Theorem 1 (Steps 1–5) applies to $S'=\sum_kT_k$,
$T_k=w_k\mathcal K_k(\cdot-x_k,s)$, with (F1) replaced by $|T_k|\le\frac g8\phi_k$ (as $|E_i(\tau)|\le\frac1{2\|\tau\|}$), $M$ by $gM$, and $C_W$ by $g^2C_W$
(apply Lemma 3, in the form used for Theorem 1′, to each $i$). Hence, uniformly in $s$,
$\int_0^1|Q(t,s)|dt=\sum_k\int_{\mathrm{core}_k}|T_k(t,s)|dt+O_g\big(\log\lambda(\log\log\lambda+\log(A_n+2))\big)$, and the error is $o(\log^2\lambda)$ since
$\mu(\alpha)=2$. Integrating in $s$, the main term is $\sum_k|w_k|\Phi_k(r_k)$ with $\Phi_k(r)=\int_{-1/2}^{1/2}\int_{-r}^{r}|\mathcal K_k(\tau,s)|d\tau\,ds$.
Lemma 5′ below replaces Lemma 5 (with $\frac4{\pi^2}$ replaced by $\frac{\mathcal M_\alpha}\pi$ and an error $o(\log\lambda)$ per peak, which costs
$o(\log\lambda)\sum_k|w_k|=o(\log^2\lambda)$); Step 6 then gives $\sum_k|w_k|\Phi_k(r_k)=\frac{\mathcal M_\alpha}{2\pi^2}\big[\log^2\lambda-(\log^+\frac\lambda q)^2\big]+o(\log^2\lambda)$, and
$\log^+\frac\lambda{q_n}\le\log\frac{Cq_{n+1}}{q_n}=o(\log\lambda)$. $\square$

**Lemma 5′.** In this setting, uniformly in $k\in K_q$ and $0<r\le\frac12$: $\Phi_k(r)=\frac{\mathcal M_\alpha}\pi\log^+(\lambda r)+o(\log\lambda)$ as $\lambda\to\infty$.

*Proof.* For $|\tau|\le\frac12$: $\frac1{e(\tau)-1}=\frac1{2\pi i\tau}+O(1)$ and $|e((M_2^i+1)\tau)-e(b_i\lambda\tau)|+|e(M_1^i\tau)-e(a_i\lambda\tau)|\le8\pi|\tau|$, so
$\mathcal K_k(\tau,s)=\frac{G_k(\lambda\tau,\lambda s)}{2\pi i\tau}+O(g)$ with $G_k(u,\sigma)=\sum_i\varepsilon_ic_ie(\nu_i\sigma)(e(b_iu)-e(a_iu))$, $c_i=e(-kj_i/q)$. Sides on
the same line have the same $\nu_i$, hence the same $j_i$ and $c_i$; grouping by lines,
$G_k(u,\sigma)=c^{(1)}e(\nu^{(1)}\sigma)h^{(1)}(u)+c^{(2)}e(\nu^{(2)}\sigma)h^{(2)}(u)$ with $h^{(l)}(u)=\sum_{\Gamma_i\subset\text{line }l}\varepsilon_i(e(b_iu)-e(a_iu))$ (and $h^{(2)}\equiv0$ if
there is one line). The region $|\tau|<1/\lambda$ contributes $O(1)$ (there $|\mathcal K_k|\le\sum_i(N_i+1)=O(\lambda)$), so with $u=\lambda\tau$,
$$\Phi_k(r)=\frac1{2\pi}\int_{1<|u|<\lambda r}\frac{\bar m_\lambda(u)}{|u|}du+O(1),\qquad \bar m_\lambda(u)=\frac1\lambda\int_{-\lambda/2}^{\lambda/2}|G_k(u,\sigma)|\,d\sigma .$$
Since $x\mapsto|A+c\,e(x)B|$ is $1$-periodic, $\bar m_\lambda(u)=m(u)+O\big(\frac{g}{\lambda|\nu^{(2)}-\nu^{(1)}|}\big)$ with $m(u)=\int_0^1|h^{(1)}(u)+e(x)h^{(2)}(u)|dx$, which does not
depend on $k$ or on the phases (this is where "at most two lines" is used). $m$ is a continuous function of finitely many characters
$e(a_iu),e(b_iu)$, hence uniformly almost periodic, with mean $\bar m=\mathcal M_\alpha$ (compute the invariant mean of $|\mathcal G_\alpha|$ by averaging first
in $s$). Uniform convergence of $\frac1U\int_x^{x+U}m$ to $\bar m$ gives $\int_1^X\frac{m(u)}u du=\bar m\log X+\eta(X)\log X+O(1)$ with $\eta(X)\to0$, and
$\sup_{X\le\lambda}\eta(X)\log^+X=o(\log\lambda)$. $\square$

*Remark.* With three or more parallel lines of the same irrational slope (possible for non-convex $W$) the phases
$e(-k(j_i-j_{i'})/q)$ no longer drop out of $m$, and the main term becomes a weighted average over $k$ of phase-dependent means;
not analysed.

## 10. Numerical evidence [numerical]

Code: `code_A/ilam.py` (FFT evaluation of $I_\lambda$, Riemann sum on $8M$ points, $M\ge\lambda+1$; relative accuracy $\approx10^{-4}$, checked against
oversampling 4/16/32), `code_A/sweep.py` (convergent denominators), `code_A/sweep2.py` (log grid). Outputs: `code_A/*.txt`.

- Lemma 1 checked against direct summation for 5 rationals: max error $\le8\cdot10^{-12}$.
- Lemma 4 and Lemma 6(iii) (`lemma_checks.py`, `lemma_checks.txt`): $\min_{0<d<q_n}d\|dp_n/q_n\|\cdot(A_n+2)\ge1$ for all convergents with
  $q_n\le3\cdot10^6$ of five test numbers (equality at small $q$, e.g. $2/3$); $\Sigma_2$ is $\approx1\%$ of the bound $\frac{64}c L^2(L+\log\frac1c)$ and grows like
  $L^3/c$ (ratio $\Sigma_2c/L^3\in[0.2,1]$).
- Golden ratio, $\lambda=F_n-1$, $13\le F_n\le3.5\cdot10^6$: $I_\lambda-\frac2{\pi^3}\log^2\lambda$ rises to $1.715$ (at $\lambda\approx4.6\cdot10^4$) and then
  slowly decreases to $1.607$ (at $\lambda\approx3.5\cdot10^6$) while $\log^2\lambda$ grows from $86$ to $227$; a leading constant different from
  $\frac2{\pi^3}=0.064503$ by more than $\approx10^{-3}$ would be visible. Second differences of $I(F_n-1)$ in $n$ average $0.0274$ over the last 15
  (prediction $\frac4{\pi^3}\log^2\varphi=0.0299$ minus an $O(1/n)$ correction).
- $\sqrt2-1$: $I-\frac2{\pi^3}\log^2\lambda\in[1.61,1.71]$ for $\lambda\in[1.4\cdot10^4,2.7\cdot10^6]$. $e-2$ (unbounded quotients, $\mu=2$): $1.45$–$1.61$ up to $5\cdot10^6$.
  Random $\alpha$ (quotients $1,1,1,4,3,1,189,1,\dots$): after the scale $q_7=11196$, $I-\frac2{\pi^3}\log^2\lambda\in[0.8,1.3]$ up to $3\cdot10^6$.
- $\alpha=[0;1,2,1,3,1,2,1,1,2,5000,1,1,\dots]$ ($q_9=322$, $q_{10}=1610125$; `liouville.txt`): inside $[q_9,q_{10})$, $I_\lambda$ is linear in $\log\lambda$ with
  slope $0.968$, matching the exact slope $\frac4{\pi^2}\big(\sum_{k\in K_q}|w_k|+w_0\big)=0.964$ for $q=322$ (the $w_0$ peak included). After $q_{10}$:
  $I_\lambda-\frac2{\pi^3}\log^2\lambda\approx-0.6$ at $\lambda=1.14\,q_{10}$ and $\approx-1.1$ at $\lambda=1.86\,q_{10}$ (still decreasing), i.e. a deficit of $2.4$–$2.9$ relative to
  the bounded-type level $\approx1.8$, versus $\frac2{\pi^3}\log^2\frac{q_{10}}{q_9}=4.68$ for the conjectural formula of §11.
- Two large quotients, $\alpha=[0;1,1,1,1,500,1,1,200,1,1,\dots]$ (`sweep3.py`, `twobig.txt`; $q_5=2503$, $q_7=5011$, $q_8=1004708$): $I_\lambda-\frac2{\pi^3}\log^2\lambda$
  stays in $[-0.25,0.45]$ for $3\cdot10^3\le\lambda\le8\cdot10^6$, so the permanent deficits relative to $\approx1.7$ are $\approx1.5$ after $q_5$ and only $\approx0.4$ more
  after $q_8$, versus $2.49$ and $1.81$ from the conjectural formula. Inside $[q_7,q_8)$ the dip of $I_\lambda$ is $\approx0.6$, much smaller than the
  dip $\frac2{\pi^3}\log^2\frac\lambda{q_7}\le1.81$ of the main term of Theorem 2; the difference is the slope correction
  $\frac4{\pi^2}\big(w_0+\frac1\pi(\gamma+\log\frac2\pi)\big)\approx0.22$ per unit of $\log\frac\lambda{q_7}$ (exact slope $1.32$ vs. $\frac4{\pi^3}\log q_7=1.10$; observed $1.37$), an
  $O(\log\lambda)$ effect inside the error term of Theorem 2. Reading: corrections of order $\log a_{m+1}$ (e.g. the mass of barely resolved combs,
  $\lambda\|q_m\alpha\|\le8$ here) are comparable to $\frac2{\pi^3}\log^2a_{m+1}$ unless $\log a_{m+1}\gg\pi^3/2\approx15$, so these runs neither confirm nor
  refute the conjectural formula at leading order.
- Constant quotients $a_n=10$ (`const10.txt`): $I_\lambda-\frac2{\pi^3}[\log^2\lambda-\log^2\frac\lambda{q_n}]\in[1.35,2.03]$ for $200\le\lambda\le3\cdot10^6$ (40 log-spaced
  $\lambda$), with a small sawtooth inside each $[q_n,q_{n+1})$; $I/\log^2\lambda$ decreases from $0.112$ to $0.0726$ (limit $0.0645$, gap $\approx1.87/\log^2\lambda$).
- Inhomogeneous sums (`inhom.py`, `inhom.txt`; golden ratio, windows $[0,\lambda]$, $[-\lambda,2\lambda]$, $[0.5\lambda,0.8\lambda]$, shifts $\theta\in\{0,0.3141,0.7\}$,
  $\lambda\in\{3\cdot10^3,3\cdot10^4,3\cdot10^5,10^6\}$): $\|f\|_1-\frac2{\pi^3}\log^2N\in[1.69,1.96]$ while $\log^2N$ ranges over $[46,206]$, consistent with
  Theorem 2′ and with the absence of any dependence on the window or the shift at leading order.
- Decompositions of Lemmas 8 and 10 (`decomp_check.py`, `decomp_check.txt`; midpoint Riemann sums on a $(4\lambda)^2$ grid, $\widetilde{\mathcal D}$ from the
  Gauss–Green formula, $\lambda=25,50,\dots,400$). Test polygons: $W_\alpha$ for the golden ratio, and the triangle with vertices $(0,0)$, $(1,\varphi-1)$ and
  the intersection of $y=\sqrt2\,x$ with $y=(\varphi-1)-(\sqrt3-1)(x-1)$ (three irrational slopes). $\iint|R_\lambda|=2.7,3.2,3.6,4.1,4.6$ resp.
  $2.6,3.1,3.6,4.1,4.7$: increments $0.45$–$0.55$ per doubling of $\lambda$, i.e. linear in $\log\lambda$, while $L_\lambda$ grows from $5.3$ to $13.4$ resp. $5.5$ to
  $15.1$ with increasing increments. A wrong sign or phase in one boundary term would leave a term of norm $\asymp\log^2\lambda$ in $R_\lambda$.
  $\big(L_\lambda-\iint|\widetilde{\mathcal D}_\lambda|-\sum_\Gamma\|f_{\Gamma,\lambda}\|_1\big)/\log^2\lambda$ is $-0.084,-0.067,-0.058,-0.051,-0.043$ ($W_\alpha$) and $-0.34,-0.29,-0.24,-0.20,-0.18$
  (three slopes): decreasing, as Propositions 9 and 12 predict, but far from the asymptotic regime at these $\lambda$. Second differences in
  $\log\lambda$ of $\iint|\widetilde{\mathcal D}_\lambda|$ over $\lambda=100,200,400$ give the coefficient $0.195$ resp. $0.193$ of $\log^2\lambda$, versus $\frac6{\pi^3}=0.1935$ (Lemma 7; both
  triangles have three pairwise non-parallel sides). The same second differences for $L_\lambda$ ($0.31$ resp. $0.29$, versus $\frac8{\pi^3}=0.258$ resp. $\frac{12}{\pi^3}=0.387$) are
  dominated by lower-order terms at these $\lambda$ and are not evidence either way.

## 11. Open ends and the next smallest steps

1. **General formula (conjecture; heuristic only, numerics inconclusive — at accessible $\lambda$ the measured deficits are about 20–60% of
   the predicted ones, see §10).** For every irrational $\alpha$ and $q_n\le\lambda<q_{n+1}$:
   $I_\lambda(\alpha)=\frac{2}{\pi^3}\big[\log^2\lambda-\log^2\frac{\lambda}{q_n}-\sum_{m<n}\log^2\frac{q_{m+1}}{q_m}\big]+o(\log^2\lambda)$.
   Heuristic: a peak $k$ with $q_m\le|k|<q_{m+1}$ belongs to a "comb" of spacing $\|q_m\alpha\|\approx1/q_{m+1}$ and dominates only a radius
   $\asymp1/q_{m+1}$ instead of $1/|k|$, losing $\frac{4}{\pi^2}|w_k|\log\frac{q_{m+1}}{|k|}$; summing over the comb gives $\frac{2}{\pi^3}\log^2\frac{q_{m+1}}{q_m}$. This would give
   $\omega(\alpha),\Omega(\alpha)$ for every $\alpha$. Missing lemma: a version of Steps 1–2 where the cores of comb members have radius
   $\min(\frac1{|k|},\|q_m\alpha\|)/Y'$ and the off-core $L^2$ bound exploits the cotangent identity inside each comb (the crude bound
   $\Sigma_2\gtrsim\sum_m a_{m+1}$ is too large when $\log a_{m+1}\asymp\log q_m$); in addition the per-level corrections must be shown to be
   $O(\log(a_{m+1}+1)+(\log\log\lambda)^C)$ (summed over the $\le C\log\lambda$ levels this is $o(\log^2\lambda)$), which is what the leading-order
   formula tolerates; the runs of §10 show these corrections to be numerically large.
2. Error term: numerics suggest $I_\lambda(\alpha)=\frac2{\pi^3}\log^2\lambda+O(\log\lambda)$ (perhaps even $+O(1)$) for bounded type; Theorem 2 gives
   $O(\log\lambda\log\log\lambda)$.
3. Polygons: (i) The inputs from [NP] that v2–v3 cited (formula (*); NP §6 Proposition 2 I–II, which NP prove only in outline) are
   re-proved in v4 (§9.1: Lemmas 7–8, Proposition 9; §9.3: Lemmas 7′, 10, 11, Proposition 12, with II only for exponent-2 slopes). Points for
   the auditor: the pointwise trapezoid identity off the vertex lines and the Stieltjes identity with $A_m\ge0$ (Lemmas 8, 10); uniformity
   in $\rho$ of the almost-periodic means (Lemma 7′); the transversality bound and the bookkeeping of the sets $H_j$ (Proposition 12(b)).
   Only the "no limit" statements for $\mu>2$ still cite [NP (4)] (and, for polygons, its inhomogeneous analogue). (ii) Three or more parallel lines of one irrational slope (non-convex $W$):
   open (Remark after Lemma 5′). (iii) "Only if" for polygons with two or more slopes of exponent $>2$: is there no limit? An upper
   bound $\|f_{\Gamma,\lambda}\|_1\le(\frac2{\pi^3}+o(1))\log^2\lambda$ for every slope would only show that the liminf lies below the value of
   Proposition 6; one needs simultaneous control of all slopes (e.g. the formula of item 1 for each) or a direct argument excluding
   compensation between the oscillations of different slopes.
4. Audit checklist (for the hostile auditor): Lemma 3 constant uniform in $N$ and in the atoms; Step 1 case analysis (needs $Y'\ge4/c$);
   Step 2 off-diagonal bound and $D/r_k\le qY'$; Step 3 inclusion $\mathrm{core}_k\setminus\{k^*=k\}\subseteq\dots$; Step 6 boundary terms; Lemma 2 for $\gamma<0$;
   Lemma 2′ case analysis of $r_m\in\{0,q-1\}$; Lemma 5′ uniformity in $k$ and $r$ (phase independence needs two distinct lines or one);
   Lemmas 8 and 10: the Stieltjes identity (atom at $0$), the exceptional vertex lines, the three $s$-ranges; Lemma 7′: the linear change of
   variables identifying the mean of $|\mathcal H_j|$ with $\mathcal M_{\alpha_j}$, and the uniformity of the a.p. means in $\rho$; Lemma 11: the core set $G$ of §7 does not
   depend on the window or the shift; Proposition 12(b): the chain of inequalities over the disjoint sets $H_j$ and the transversality bound.
