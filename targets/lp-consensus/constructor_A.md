# Constructor A — target lp-consensus (P142-Q1)

First pass, 2026-12-06. Author: Paata Ivanisvili. Code: `code_A/` (`sims.py`, `check_constants.py`, `check_L2.py`).

Tags: **[proved, unaudited]** = a complete proof is written in this file but has not yet been audited or blindly reconstructed;
**[numerical]** = evidence only; **[sketch]** = argument outlined, details not written; **[heuristic]** = explanation, not a proof.

## 0. Results

**Theorem A (L1; star).** Let $n\ge 1000$, $G=K_{1,n}$ (so $N=n+1$ vertices), and $f_0=\mathbb 1_{\ell}$ for one leaf $\ell$.

* (i) $\epsilon=\tfrac14$, $p_1=2$, $p_2=1+c\ln n$ with any constant $c\ge 1/\ln 3$ (e.g. $c=1$): 
  $\ \mathbb E\tau_{2}(\tfrac14)\le 1.0002\,N\ $ and $\ \mathbb E\tau_{p_2}(\tfrac14)\ge 0.1\,N\ln n$.
* (ii) $p_1=2$, $p_2=3$, $\epsilon=\tfrac{1}{2\sqrt n}$: 
  $\ \mathbb E\tau_{2}(\epsilon)\le 1.0002\,N\ $ and $\ \mathbb E\tau_{3}(\epsilon)\ge 0.1\,N\ln n$.

So $\mathbb E\tau_{p_2}(\epsilon)/\mathbb E\tau_{p_1}(\epsilon)\ge 0.0999\ln n$ in both versions, which exceeds any given $C$ once
$n\ge\max(1000,e^{10.01C})$. **Question 6.1 has a negative answer.** Moreover the ratio is $\ge(\tfrac12-o(1))\ln n$, and it is
$O(\ln n)$ for this example (Remark 2.15). **[proved, unaudited]** (§2)

**Theorem B (L2; broom, fixed parameters).** Let $p_1=2$, $p_2=3$, $\epsilon=\tfrac14$. Let $\mathrm{Br}_n$ be a hub $o$ with $n$ pendant
bristles $u_1,\dots,u_n$ and a handle path $o-z_1-\dots-z_L$, $L=\lceil\sqrt n\rceil$ ($N=n+L+1$), and let
$g_0=\mathbb 1_{\{u_1,\dots,u_k\}}$ with $k=\lceil 0.22n\rceil$ (everything else is $0$). For every $n\ge 4\cdot 10^{10}$:
$$\mathbb E\tau_2(\tfrac14)\le N(\ln n+3),\qquad \mathbb E\tau_3(\tfrac14)\ge 0.0038\,N\sqrt n .$$
Hence $\sup_{G,f_0}\mathbb E\tau_3(\frac14)/\mathbb E\tau_2(\frac14)=\infty$ (the ratio is $\ge 0.0038\sqrt n/(\ln n+3)$, which is $\ge 27$ at
$n=4\cdot10^{10}$). This settles the NOTE's L2 question for $(2,3,\frac14)$ negatively, with a polynomially growing ratio.
**[proved, unaudited]** (§3). Simulations suggest the true ratio on this family grows like $n/\ln n$ (§3.6) **[numerical]**, and
the construction should work for every fixed $1<p_1<p_2<\infty$ and $\epsilon\in(0,\frac12)$ (§3.7) **[sketch]**.

## 1. The model, read from the source TeX (`data/src/P142/main.tex`)

* $G=(V,E)$ finite, connected, simple; initial opinions $f_0:V\to[0,1]$ (the main theorems use $[0,1]$; Question 6.1 just says
  "initial profile"; our profiles are $\{0,1\}$-valued). Here I write $N=|V|$.
* **Discrete time** (equation `eq:pdef`, lines 213–221): at each step $t\ge1$ a vertex $v_t$ is chosen uniformly from $V$
  ("choosing uniformly a vertex $v_t\in V$ at each step"; independent over steps, as used throughout the source);
  $f_t(v_t)=\arg\min_y\sum_{w\sim v_t}|f_{t-1}(w)-y|^p$ and $f_t(v)=f_{t-1}(v)$ for $v\neq v_t$. The minimizer is unique
  because $y\mapsto|y|^p$ is strictly convex (line 221), so no tie-breaking is needed. Any vertex may be chosen, including a hub.
* $\mathrm{osc}(f)=\max_v f(v)-\min_v f(v)$ and $\tau_p(\epsilon)=\min\{t\ge0:\mathrm{osc}(f_t)\le\epsilon\}$ (lines 251–256), counted in
  **single-vertex updates**. Energy: $\mathcal E_p(f)=\sum_{\{u,v\}\in E}|f(u)-f(v)|^p$ (`eq:energy def`, line 260).
* Continuous time (subsection "Background and history", line 646): i.i.d. Poisson clocks on the vertices; the source states
  $\mathbb E\tau^{\rm Cont}_p(\epsilon)=\mathbb E\tau_p(\epsilon)/n$ (its $n=|V|$, my $N$). Indeed the rings form a rate-$N$ Poisson process whose marks (the ringing vertices) are i.i.d. uniform and
  independent of the ring times, so $\tau^{\rm Cont}$ is the sum of the first $\tau_p$ inter-ring times and Wald's identity gives the
  formula. **All ratios below are therefore the same in both time conventions.** [proved, unaudited]
* **Question 6.1** (line 2636): *Is there an absolute constant $C$ such that for every integer $n>1$, connected graph $G$ with $n$
  vertices, initial profile $f_0$ and $\epsilon>0$, and every $1<p_1<p_2<\infty$, $\mathbb E[\tau_{p_2}(\epsilon)]\le C\,\mathbb E[\tau_{p_1}(\epsilon)]$?*
  The constant must be uniform over all $n,G,f_0,\epsilon,p_1,p_2$ (so $p_i$ and $\epsilon$ may depend on $n$). A negative answer
  means: for every $C$ some instance has $\mathbb E\tau_{p_2}>C\,\mathbb E\tau_{p_1}$.

Throughout, $\mathcal F_t=\sigma(v_1,\dots,v_t)$. For an a.s. finite stopping time $\sigma$, the shifted sequence
$(v_{\sigma+j})_{j\ge1}$ is i.i.d. uniform and independent of $\mathcal F_\sigma$ (strong Markov property of an i.i.d. sequence); I use
this repeatedly without comment.

## 2. L1: the star $K_{1,n}$

### 2.1 Facts about $p$-means

For $x\in\mathbb R^m$ and $p>1$ let $\Phi_x(y)=\sum_i|y-x_i|^p$. It is strictly convex and $C^1$ with
$\Phi_x'(y)=p\sum_i\psi_p(y-x_i)$, where $\psi_p(s)=|s|^{p-1}\operatorname{sgn}(s)$ is continuous, odd and strictly increasing. Let
$M_p(x)$ be the unique minimizer, i.e. the unique zero of $\Phi'_x$ (the "$p$-mean"). For a multiset I write e.g.
$M_p(1,a^{j},0^{m-1-j})$.

**Lemma 2.1.** [proved, unaudited]
(a) $\min_i x_i\le M_p(x)\le\max_i x_i$.
(b) *Monotonicity:* if $x\le x'$ coordinatewise then $M_p(x)\le M_p(x')$.
(c) *Equivariance:* $M_p(\alpha x+\beta)=\alpha M_p(x)+\beta$ for $\alpha>0$; $M_p$ is symmetric in its arguments.
(d) $M_p(x_1)=x_1$; $M_p(x_1,x_2)=\frac{x_1+x_2}{2}$ (for every $p$).
(e) $v_1(m,p):=M_p(1,0^{m-1})=\dfrac{1}{1+(m-1)^{1/(p-1)}}$, and $M_p(1,c^{m-1})=c+(1-c)\,v_1(m,p)$.
(f) For $A\ge0$, $c,r\ge1$: $M_p(0^{c},A^{r})=A\,\dfrac{r^{1/(p-1)}}{r^{1/(p-1)}+c^{1/(p-1)}}$.
(g) $M_p(x)\ge a\iff\sum_i\psi_p(a-x_i)\le0$, and $M_p(x)\le b\iff\sum_i\psi_p(b-x_i)\ge0$.

*Proof.* (a) $\Phi'_x<0$ on $(-\infty,\min x)$ and $>0$ on $(\max x,\infty)$. (g) $\Phi'_x$ is strictly increasing with unique zero
$M_p(x)$. (b) Each summand $\psi_p(y-x_i)$ is non-increasing in $x_i$, so $\Phi'_{x'}\le\Phi'_x$ pointwise; at $y=M_p(x)$ this gives
$\Phi'_{x'}(M_p(x))\le0$, hence $M_p(x')\ge M_p(x)$ by (g). (c) Substitute. (d) $\psi_p(y-x_1)+\psi_p(y-x_2)=0$ iff
$y-x_1=x_2-y$ ($\psi_p$ odd and injective). (e) By (a) the zero lies in $(0,1)$, where it solves $(m-1)y^{p-1}=(1-y)^{p-1}$, i.e.
$(m-1)^{1/(p-1)}y=1-y$. The second formula follows from (c) with the map $x\mapsto c+(1-c)x$. (f) The zero lies in $(0,A)$ and
solves $c\,y^{p-1}=r(A-y)^{p-1}$. $\square$

For $p=2$: $v_1(m,2)=1/m$. For $p=3$: $v_1(m,3)=1/(1+\sqrt{m-1})$. For $p=1+c\ln m$: $v_1(m,p)\to 1/(1+e^{1/c})$.

### 2.2 The star, the maximum principle, the energy

$V=\{o\}\cup\{1,\dots,n\}$ (centre $o$, leaves), $\ell=1$, $N=n+1$, $n\ge3$, $q:=1-1/N$. By Lemma 2.1(d) a chosen leaf copies the
centre, $f(u)\leftarrow f(o)$; a chosen centre takes $f(o)\leftarrow M_p(f(1),\dots,f(n))$.

**Lemma 2.2 (maximum principle; any graph).** Along every trajectory $\max f_t$ is non-increasing, $\min f_t$ is non-decreasing,
$\mathrm{osc}(f_t)$ is non-increasing and $f_t\in[0,1]^V$ when $f_0\in[0,1]^V$. Hence $\tau_p(\epsilon)>t\iff\mathrm{osc}(f_t)>\epsilon$.
*Proof.* Lemma 2.1(a). [proved, unaudited]

**Lemma 2.3 (energy on the star).** Let $\mathcal E_p(f)=\sum_{u=1}^n|f(u)-f(o)|^p$ (the source's energy, line 260, for the star).
(a) $\mathcal E_p(f_t)$ is non-increasing along every trajectory. (b) $\mathbb E[\mathcal E_p(f_t)\mid\mathcal F_{t-1}]\le q\,\mathcal E_p(f_{t-1})$.
(c) $\mathrm{osc}(f)\le 2\,\mathcal E_p(f)^{1/p}$. [proved, unaudited]

*Proof.* (a) A leaf update sets $|f(u)-f(o)|^p$ to $0$; a centre update replaces $f(o)$ by the minimizer of
$y\mapsto\sum_u|f(u)-y|^p$. (b) Leaf $u$ is chosen with probability $1/N$ and then the energy drops by $|f(u)-f(o)|^p$; centre
updates do not increase it. So the expected drop is at least $\frac1N\mathcal E_p(f_{t-1})$. (c) Every value is within
$\max_u|f(u)-f(o)|\le\mathcal E_p(f)^{1/p}$ of $f(o)$. $\square$

**Proposition 2.4 (upper bound, any $p$).** For every initial profile $f$ on the star and $\epsilon>0$,
$\mathbb E_f\tau_p(\epsilon)\le N\ln_+\!\big(\mathcal E_p(f)(2/\epsilon)^p\big)+N+1$. For $f_0=\mathbb 1_\ell$ ($\mathcal E_p(f_0)=1$):
$\mathbb E\tau_p(\epsilon)\le Np\ln_+(2/\epsilon)+N+1$. [proved, unaudited]

*Proof.* Let $B=\mathcal E_p(f)(2/\epsilon)^p$. By Lemma 2.2, 2.3(c), Markov and 2.3(b),
$P(\tau>t)\le P(\mathcal E_p(f_t)>(\epsilon/2)^p)\le Bq^t$. So $\mathbb E\tau=\sum_{t\ge0}P(\tau>t)\le\sum_t\min(1,Bq^t)$. If $B\le1$
this is $\le\sum_tq^t=N$. If $B>1$ put $t_0=\lceil\ln B/\ln(1/q)\rceil\le N\ln B+1$ (as $\ln(1/q)\ge1/N$); then the sum is
$\le t_0+Bq^{t_0}/(1-q)\le N\ln B+1+N$. $\square$

### 2.3 Centre values while $\ell$ still holds 1

Let $\sigma_o,\sigma_\ell$ be the first times the centre, resp. $\ell$, is chosen; $A=\{\sigma_o<\sigma_\ell\}$; $K$ the number of
centre choices in $[1,\sigma_\ell)$; $c_j$ the centre value after its $j$-th update ($1\le j\le K$); $v_1=v_1(n,p)$.

**Lemma 2.5.** [proved, unaudited] (a) $P(A)=\frac12$ and $P(K\ge j)=2^{-j}$ for $j\ge0$.
(b) For $t<\sigma_\ell$, every leaf $u\ne\ell$ holds $0$ or one of the values $c_1,\dots,c_{j(t)}$ ($j(t)$ = number of centre
updates up to $t$), and $\ell$ holds $1$.
(c) For $1\le j\le K$: $v_1\le c_j\le 1-(1-v_1)^j$. In particular $f_t(o)\ge v_1$ for all $t\in[\sigma_o,\sigma_\ell)$.

*Proof.* (a) Restricted to the steps that choose $o$ or $\ell$, the choices are i.i.d. fair coin flips; $K$ is the number of $o$'s
before the first $\ell$. (b) A leaf copies the current centre value, which before the first centre update is $0$. (c) At its $j$-th
update (at time $r<\sigma_\ell$) the centre sees $f_{r-1}(\ell)=1$ and $f_{r-1}(u)\in[0,1]$, so $c_j\ge M_p(1,0^{n-1})=v_1$ by
Lemma 2.1(b),(e). For the upper bound, by induction all leaves $u\neq\ell$ hold values $\le\bar c_{j-1}:=1-(1-v_1)^{j-1}$ (true for
$j=1$ since $\bar c_0=0$), so by Lemma 2.1(b),(e) $c_j\le M_p(1,\bar c_{j-1}^{\,n-1})=\bar c_{j-1}+(1-\bar c_{j-1})v_1=1-(1-v_1)^j$. $\square$

*Caveat (requested check).* After $\sigma_\ell$ the centre **can** fall below $v_1$: e.g. if at time $\sigma_\ell$ all leaves other
than $\ell$ still hold $0$ and $\ell$ holds $c\in[v_1,1)$, the next centre value is $M_p(c,0^{n-1})=c\,v_1<v_1$. The lower-bound
argument below never uses centre values after $\sigma_\ell$; it only uses leaves that are not updated after $\sigma_\ell$.

### 2.4 The case $p_1=2$

**Proposition 2.6.** For $0<\epsilon<2$: $\ \mathbb E\tau_2(\epsilon)\le N+2^{-\epsilon n}\big(N\ln(4/\epsilon^2)+N+1\big)$. [proved, unaudited]

*Proof.* Here $v_1=1/n$. At time $\sigma_\ell$, $\ell$ copies the centre value ($0$ if $K=0$, else $c_K$), and by Lemma 2.5(b),(c)
every value lies in $[0,1-(1-1/n)^K]\subseteq[0,K/n]$, so $\mathrm{osc}(f_{\sigma_\ell})\le K/n$. Let $\tau'$ be the consensus time of
the process restarted at $\sigma_\ell$, so $\tau_2(\epsilon)\le\sigma_\ell+\tau'$, and $\tau'=0$ on $\{K\le\epsilon n\}$. By the strong
Markov property and Proposition 2.4 with $p=2$, $\mathbb E[\tau'\mid\mathcal F_{\sigma_\ell}]\le N\ln_+(4\mathcal E_2(f_{\sigma_\ell})/\epsilon^2)+N+1$,
and $\mathcal E_2(f_{\sigma_\ell})\le\mathcal E_2(f_0)=1$ by Lemma 2.3(a). Also $\mathbb E\sigma_\ell=N$ and
$P(K>\epsilon n)\le 2^{-\epsilon n}$ (Lemma 2.5(a)). $\square$

### 2.5 The lower bound for $p_2$

On $A$ define, at time $\sigma_\ell$: $J$ = set of leaves chosen at some time in $(\sigma_o,\sigma_\ell)$ (none of them is $\ell$),
$H=J\cup\{\ell\}$, $Z=\{1,\dots,n\}\setminus H$. For $S\subseteq V$ let $R_S=\min\{j\ge0:S\subseteq\{v_{\sigma_\ell+1},\dots,v_{\sigma_\ell+j}\}\}$.

**Lemma 2.7 (two frozen groups).** On $A$: $f_{\sigma_\ell}(u)\ge v_1$ for $u\in H$ and $f_{\sigma_\ell}(u)=0$ for $u\in Z$. If
$v_1>\epsilon$, then on $A\cap\{Z\ne\emptyset\}$: $\ \tau_p(\epsilon)\ge\sigma_\ell+\min(R_H,R_Z)$. [proved, unaudited]

*Proof.* A leaf $u\in J$, at its last update $r\in(\sigma_o,\sigma_\ell)$, copied $f_{r-1}(o)\ge v_1$ (Lemma 2.5(c), since
$r-1\in[\sigma_o,\sigma_\ell)$); $\ell$ copies $f_{\sigma_\ell-1}(o)\ge v_1$ at time $\sigma_\ell$. A leaf in $Z$ held $0$ at time
$\sigma_o$ (Lemma 2.5(b)) and is not chosen in $(\sigma_o,\sigma_\ell]$. For $t<\sigma_\ell$: $\ell$ holds 1 and any $z\in Z$ holds 0, so
$\mathrm{osc}=1>\epsilon$. For $\sigma_\ell\le t<\sigma_\ell+\min(R_H,R_Z)$ some $h\in H$ and some $z\in Z$ are not chosen in
$(\sigma_\ell,t]$, so $\mathrm{osc}(f_t)\ge f_t(h)-f_t(z)\ge v_1>\epsilon$. $\square$

**Lemma 2.8 (coupon-collector lower tail).** Let $u_1,u_2,\dots$ be i.i.d. uniform on a set of size $N\ge2$, $S$ a fixed subset with
$|S|=s\ge1$, and $R_S$ the time at which all of $S$ has been drawn. For every integer $j\ge0$: $P(R_S\le j)\le\dfrac{1}{s\,q^{j}}$.
[proved, unaudited]

*Proof.* Let $X$ be the number of elements of $S$ not drawn among $u_1,\dots,u_j$. Then $\mathbb EX=sq^j$ and
$\mathbb E[X(X-1)]=s(s-1)(1-\frac2N)^j\le s^2q^{2j}$, so $\mathrm{Var}X\le\mathbb EX$ and, by Chebyshev,
$P(X=0)\le P(|X-\mathbb EX|\ge\mathbb EX)\le 1/\mathbb EX$. $\square$

**Lemma 2.9.** On $A\cap\{Z\neq\emptyset\}$, with $a=|H|$, $b=|Z|$ ($a+b=n$):
$\ \mathbb E[\min(R_H,R_Z)\mid\mathcal F_{\sigma_\ell}]\ge n\ln\frac{ab}{n}-n-2$. [proved, unaudited]

*Proof.* $A$, $H$, $Z$ are $\mathcal F_{\sigma_\ell}$-measurable and the post-$\sigma_\ell$ choices are i.i.d. uniform on $V$. Put
$m=ab/n$, so $\frac1a+\frac1b=\frac1m$. By Lemma 2.8,
$\mathbb E[\min(R_H,R_Z)\mid\mathcal F_{\sigma_\ell}]=\sum_{j\ge0}P(R_H>j,R_Z>j\mid\cdot)\ge\sum_{j\ge0}\big(1-\tfrac{q^{-j}}{m}\big)_+$.
Since $\ln(1/q)\le\frac{1/N}{1-1/N}=\frac1n$, $q^{-j}\le e^{j/n}$. If $m<1$ the claim is trivial. Otherwise let $J_0=\lfloor n\ln m\rfloor$;
then $\sum_{j=0}^{J_0}e^{j/n}=\frac{e^{(J_0+1)/n}-1}{e^{1/n}-1}\le n(me^{1/n}-1)$, so the sum is
$\ge(J_0+1)-\frac{n(me^{1/n}-1)}{m}\ge n\ln m-ne^{1/n}\ge n\ln m-n-2$, using $e^{1/n}\le1+\frac1n+\frac1{n^2}$. $\square$

**Lemma 2.10 (law of the split).** Let $w_j:=v_{\sigma_o+j}$ ($j\ge1$), i.i.d. uniform on $V$ and independent of
$\mathcal F_{\sigma_o}\ni A$; let $\Lambda=\min\{j:w_j=\ell\}$ and $Y_j$ = number of leaves $u\neq\ell$ not among $w_1,\dots,w_j$. On $A$,
$\sigma_\ell=\sigma_o+\Lambda$, $|Z|=Y_{\Lambda-1}$ and $|H|=n-Y_{\Lambda-1}$. Consequently, if $v_1>\epsilon$,
$$\mathbb E\tau_p(\epsilon)\ \ge\ \tfrac12\,\mathbb E\Big[\Big(n\ln\frac{Y_{\Lambda-1}(n-Y_{\Lambda-1})}{n}-n-2\Big)_+\Big] \tag{2.1}$$
(the integrand is read as $0$ when $Y_{\Lambda-1}=0$, i.e. $Z=\emptyset$).
For integers $0\le k_1\le k_2$, with $h=1+\frac{n-1}{2}(1-q^{k_1})$, $z=\frac{n-1}{2}q^{k_2}$ and
$$\Pi=q^{k_1}-q^{k_2+1}-\frac{4}{(n-1)q^{k_2}}-\frac{4q^{k_1}}{(n-1)(1-q^{k_1})^2},$$
one has $\mathbb E\tau_p(\epsilon)\ge\frac12\,\Pi\,\big(n\ln\frac{\min(h,z)}{2}-n-2\big)$ whenever both factors are $\ge0$. [proved, unaudited]

*Proof.* The identities are immediate from the definitions. (2.1): by Lemmas 2.7 and 2.9,
$\mathbb E\tau\ge\mathbb E[\mathbb 1_A\,\mathbb E[\min(R_H,R_Z)\mid\mathcal F_{\sigma_\ell}]]\ge\mathbb E[\mathbb 1_A(n\ln\frac{|H||Z|}{n}-n-2)_+]$
($A\in\mathcal F_{\sigma_\ell}$), and on $A$ the integrand is a function of $(w_j)$, independent of $A$, $P(A)=\frac12$. For the second
claim let $G=\{k_1\le\Lambda-1\le k_2\}\cap\{Y_{k_1}\le n-h\}\cap\{Y_{k_2}\ge z\}$. As $j\mapsto Y_j$ is non-increasing, on $G$ we get
$z\le|Z|\le n-h$, so $|H|\ge h$, $|Z|\ge z$ and $\frac{|H||Z|}{n}\ge\frac12\min(|H|,|Z|)\ge\frac12\min(h,z)$. Next,
$P(k_1\le\Lambda-1\le k_2)=q^{k_1}-q^{k_2+1}$; $\mathbb EY_j=(n-1)q^j$ and $\mathrm{Var}Y_j\le\mathbb EY_j$ (as in Lemma 2.8). Chebyshev
gives $P(Y_{k_2}<z)=P(Y_{k_2}<\frac12\mathbb EY_{k_2})\le\frac{4}{(n-1)q^{k_2}}$, and, since
$n-h=\mathbb EY_{k_1}+\frac{n-1}{2}(1-q^{k_1})$, $P(Y_{k_1}>n-h)\le\frac{4q^{k_1}}{(n-1)(1-q^{k_1})^2}$. So $P(G)\ge\Pi$. $\square$

**Proposition 2.11 (explicit lower bound).** If $v_1(n,p)>\epsilon$ and $n\ge1000$, then
$$\mathbb E\tau_p(\epsilon)\ \ge\ \tfrac12\Big(0.6-\frac{102}{n-1}\Big)\Big(n\big(\ln(n-1)-\ln20-1\big)-4\Big)\ \ge\ 0.1\,N\ln n .$$
Moreover $\liminf_{n\to\infty}\mathbb E\tau_p(\epsilon)/(N\ln n)\ge\frac12$, uniformly over $(p,\epsilon)$ with $v_1(n,p)>\epsilon$.
[proved, unaudited]

*Proof.* Take $k_1=\lceil\alpha N\rceil$, $k_2=\lfloor\beta N\rfloor$ with $e^{-\alpha}=0.8$, $e^{-\beta}=0.2$. Using $e^{-k/n}\le q^k\le e^{-k/N}$:
$q^{k_1}\ge0.8e^{-(\alpha+1)/n}\ge0.8-\frac{0.9786}{n}$; $q^{k_1}\le0.8$, so $1-q^{k_1}\ge0.2$; $q^{k_2+1}\le e^{-\beta}=0.2$;
$q^{k_2}\ge0.2\cdot5^{-1/n}$. Hence for $n\ge1000$, $\Pi\ge0.6-\frac{0.9786}{n}-\frac{20.04}{n-1}-\frac{80}{n-1}\ge0.6-\frac{102}{n-1}$,
and $\frac12\min(h,z)\ge0.05(n-1)5^{-1/n}$, so $n\ln\frac{\min(h,z)}{2}-n-2\ge n(\ln(n-1)-\ln20-1)-4$. At $n\ge1000$ both factors are
positive, which gives the first inequality via Lemma 2.10. For the second: for $n\ge1000$ the first factor
$0.6-\frac{102}{n-1}$ is $\ge0.4978$, and $\ln(n-1)\ge\ln n-\frac{1}{n-1}$, $\ln20+1\le3.9958$, so the bound is
$\ge0.2489(n\ln n-3.9958n-5.01)$, which is $\ge0.1(n+1)\ln n$ iff $0.1489\,n\ln n\ge0.99456\,n+1.247+0.1\ln n$. At $n=1000$ this
needs $\ln n\ge6.693$ (true: $\ln1000=6.9078$), and the margin increases with $n$.
(`code_A/check_constants.py` evaluates the exact bound and the simplification on a grid up to $10^{12}$; min ratio $0.1047$.) For the
$\liminf$: for fixed $\alpha,\beta>0$, $\Pi\to e^{-\alpha}-e^{-\beta}$ and $\ln\frac{\min(h,z)}2=\ln n+O_{\alpha,\beta}(1)$, so
$\liminf\ge\frac12(e^{-\alpha}-e^{-\beta})$; let $\alpha\downarrow0$, $\beta\uparrow\infty$. $\square$

### 2.6 Proof of Theorem A [proved, unaudited]

*(i)* $p_2=1+c\ln n>2$ since $c\ln n\ge\ln 1000/\ln3>1$. Also $(n-1)^{1/(p_2-1)}<n^{1/(c\ln n)}=e^{1/c}\le3$, so
$v_1(n,p_2)>\frac14=\epsilon$. Proposition 2.11 gives $\mathbb E\tau_{p_2}(\frac14)\ge0.1N\ln n$. Proposition 2.6 gives
$\mathbb E\tau_2(\frac14)\le N+2^{-n/4}(N\ln64+N+1)\le(1+10^{-70})N$. (Proposition 2.4 alone gives $\mathbb E\tau_2(\frac14)\le2N\ln8+N+1\le5.2N+1$ for every $n\ge3$.)

*(ii)* $v_1(n,3)=\frac{1}{1+\sqrt{n-1}}>\frac{1}{2\sqrt n}=\epsilon$ for all $n\ge1$. Proposition 2.11 gives $\mathbb E\tau_3(\epsilon)\ge0.1N\ln n$.
Proposition 2.6 with $\epsilon n=\sqrt n/2$ and $4/\epsilon^2=16n$: $\mathbb E\tau_2(\epsilon)\le N+2^{-\sqrt n/2}(N\ln(16n)+N+1)\le1.0002N$ for
$n\ge1000$; the correction is $1.86\cdot10^{-4}N$ at $n=1000$ and decreases in $n$.

In both cases the ratio is $\ge0.1/1.0002\cdot\ln n\ge0.0999\ln n$. Since $P(K>\epsilon n)\to0$ exponentially in $\epsilon n$, the
same proofs give $\mathbb E\tau_{p_1}=(1+o(1))N$ and, by Proposition 2.11, ratio $\ge(\frac12-o(1))\ln n$. Version (ii) works for any
$\epsilon=c'n^{-1/2}$ with fixed $c'\in(0,1)$ and $n$ large (then still $v_1(n,3)>\epsilon$ and $2^{-c'\sqrt n}\to0$). $\square$

### 2.7 Remarks on L1

**Remark 2.12 (the example cannot work with fixed parameters).** On the star with $f_0=\mathbb 1_\ell$ and fixed $(p_2,\epsilon)$
the ratio is bounded: for $\epsilon<1$, $\tau_{p}(\epsilon)\ge\min(\sigma_o,\sigma_\ell)$ (before that time the centre is $0$ and $\ell$ is $1$), so
$\mathbb E\tau_{p_1}(\epsilon)\ge N/2$, while Proposition 2.4 gives $\mathbb E\tau_{p_2}(\epsilon)\le N(p_2\ln(2/\epsilon)+1)+1$. So
ratio $\le2p_2\ln(2/\epsilon)+3$. This is why version (i) needs $p_2\asymp\ln n$ and version (ii) needs $\epsilon\to0$, and why L2
needs another family. [proved, unaudited]

**Remark 2.13 (order of first updates).** The whole effect lives on $A=\{\sigma_o<\sigma_\ell\}$: on $A^c$, $\ell$ copies $0$ and
consensus is exact at $\sigma_\ell$. This is why the constant is $\frac12$. [proved, unaudited]

**Remark 2.14 (comparison with NOTE §2).** NOTE §2 gives $(0.19-o(1))N\ln n$, from requiring two linear-size groups with
probability $\approx0.38$. Lemma 2.9 bounds the conditional expectation directly in terms of $|H||Z|/n$, which gives the sharper
$(\frac12-o(1))N\ln n$. [proved, unaudited]

**Remark 2.15 (the ratio is $\Theta(\ln n)$ here).** By Proposition 2.4: in (i), $\mathbb E\tau_{p_2}(\frac14)\le(1+c\ln n)N\ln8+N+1$; in
(ii), $\mathbb E\tau_3(\epsilon)\le3N\ln(4\sqrt n)+N+1=1.5N\ln n+O(N)$. So the star gives exactly a logarithmic separation.
[proved, unaudited]

**Numerics (`python3 code_A/sims.py star 2000`, 2000 runs each, $\pm$ = standard error)** [numerical]; version (i) uses $c=1$:

| $n$ | version | $\mathbb E\tau_2/N$ | $\mathbb E\tau_{p_2}/N$ | $\mathbb E\tau_{p_2}/(N\ln n)$ | ratio |
|---|---|---|---|---|---|
| $10^2$ | (i) | $0.970\pm0.022$ | $3.017\pm0.059$ | 0.655 | 3.11 |
| $10^2$ | (ii) | $0.970\pm0.022$ | $3.259\pm0.066$ | 0.708 | 3.36 |
| $10^3$ | (i) | $0.991\pm0.022$ | $3.972\pm0.082$ | 0.575 | 4.01 |
| $10^3$ | (ii) | $0.991\pm0.022$ | $4.261\pm0.091$ | 0.617 | 4.30 |
| $10^4$ | (i) | $0.999\pm0.022$ | $5.187\pm0.107$ | 0.563 | 5.19 |
| $10^4$ | (ii) | $0.999\pm0.022$ | $5.505\pm0.116$ | 0.598 | 5.51 |
| $10^5$ | (i) | $1.001\pm0.023$ | $6.552\pm0.133$ | 0.569 | 6.55 |
| $10^5$ | (ii) | $1.001\pm0.023$ | $6.858\pm0.141$ | 0.596 | 6.85 |

These are consistent with $\mathbb E\tau_2=(1+o(1))N$ and $\mathbb E\tau_{p_2}=(\frac12+o(1))N\ln n+O(N)$.

## 3. L2: unbounded ratio for fixed $(p_1,p_2,\epsilon)=(2,3,\frac14)$ — the broom

### 3.1 Construction and mechanism

$\mathrm{Br}_n$ as in Theorem B: hub $o$; bristles $U=\{u_1,\dots,u_n\}$ (leaves at $o$); handle $z_1,\dots,z_L$ with edges $oz_1$,
$z_iz_{i+1}$; $L=\lceil\sqrt n\rceil$, $N=n+L+1$, $|E|=n+L$, diameter $L+1$. Initial profile $g_0=\mathbb 1_{\{u_1,\dots,u_k\}}$,
$k=\lceil0.22n\rceil$; hub and handle start at $0$.

**Mechanism** [heuristic]. The hub sees a minority of about 22% ones among its bristles, and
$M_2(0.22\text{ ones})=0.22<\frac14<M_3(0.22\text{ ones})=\big(1+\sqrt{0.78/0.22}\big)^{-1}\approx0.347$. Bristles copy the hub. A copy sits
exactly at the value the hub had, so it contributes $\psi_p(0)=0$ to the hub's equation; as the ones and zeros are replaced in
random order, the hub's $p$-mean is approximately conserved (the star "locks" near $M_p$). Under $p=2$ the lock is below $\frac14$, so
consensus follows once the 1-bristles are refreshed ($\approx N\ln n$ steps). Under $p=3$ the lock is above $\frac14$ while the far end of
the handle is still near $0$. The hub's only non-copy neighbour is $z_1$, and a single neighbour among $n+1$ moves a $3$-mean by only
$O(n^{-1/2})$ of the gap per update (Lemma 2.1(f)), so the lock survives $\gg\ln n$ rounds.

### 3.2 Common lemmas

**B.1 (local rules).** Bristles copy the hub; for $1\le i<L$, $z_i\leftarrow\frac12(f(z_{i-1})+f(z_{i+1}))$ with $z_0:=o$; $z_L$
copies $z_{L-1}$; the hub takes $M_p(f(u_1),\dots,f(u_n),f(z_1))$ (Lemma 2.1(d)). The handle rules do not depend on $p$.

**B.2 (handle maximum principle).** At every time, every handle value is $\le$ the maximum of the hub's values up to that time,
and $\ge0$. *Proof:* induction over updates, since handle updates average neighbour values. [proved, unaudited]

**B.3 (phase structure).** Let $s_1$ be the first hub update. Before $s_1$ the hub is $0$, so chosen bristles become $0$ and the
handle stays $0$. Let $U_1$ be the set of 1-bristles not chosen before $s_1$, $k'=|U_1|$, $\rho'=k'/n\le k/n$. After $s_1$, call a
bristle an *original* until its first choice after $s_1$; originals in $U_1$ hold $1$ and the other originals hold $0$. Let $\pi$ be
the order in which bristles are first chosen after $s_1$, and $T_1$ the time when all bristles have been chosen after $s_1$. For a
hub update at time $t>s_1$ let $K(t)$ be the number of originals and $K_1(t)$ the number of those in $U_1$; the originals at time $t$
are exactly the last $K(t)$ entries of $\pi$, and $K(\cdot)$ is non-increasing. A non-original ("copy") holds one of the hub values
$y_1,y_2,\dots$ computed in $[s_1,t)$, where $y_j$ is the value after the $j$-th hub update. **$\pi$ is a uniform random permutation of
$U$, independent of $\mathcal F_{s_1}$**: the post-$s_1$ sequence is i.i.d. uniform on $V$ and independent of $\mathcal F_{s_1}$, and its
law is invariant under relabelling the bristles, which maps $\pi$ to the relabelled $\pi$. [proved, unaudited]

**B.4 (suffix lemma).** Fix $\gamma\in(0,1)$ and an integer $K^*\ge1$. Let $\mathcal R^-$ (resp. $\mathcal R^+$) be the event that for
every $K\in[K^*,n]$ the last $K$ entries of $\pi$ contain at least $(\rho'-\gamma)K$ (resp. at most $(\rho'+\gamma)K$) elements of
$U_1$. Then $P((\mathcal R^\pm)^c\mid\mathcal F_{s_1})\le e^{-2\gamma^2K^*}/(1-e^{-2\gamma^2})$. *Proof:* the last $K$ entries form a
uniform $K$-subset, so the count is hypergeometric. W. Hoeffding (J. Amer. Statist. Assoc. 58 (1963), §6, Theorem 4) shows that
the bound $P(\bar X-\mu\ge t)\le e^{-2Kt^2}$ for the mean of $K$ draws from a finite population of numbers in $[0,1]$ holds for
draws without replacement too. Applied to both tails, it bounds each by $e^{-2\gamma^2K}$; then take a union bound over $K\ge K^*$.
[proved, unaudited]

**B.5 (race lemma).** Let $J^{(K^*)}$ be the number of hub updates at times $t\in(s_1,T_1]$ with $1\le K(t)<K^*$. Then
$\mathbb E[e^{J^{(K^*)}/2}\mid\mathcal F_{s_1}]\le2.85\,(K^*)^{0.97}$, so $P(J^{(K^*)}\ge j\mid\mathcal F_{s_1})\le2.85(K^*)^{0.97}e^{-j/2}$.
*Proof:* while exactly $K$ originals remain, each step that chooses the hub or an original is the hub with probability $\frac1{K+1}$,
so the number of hub updates in that stretch is $G_K$ with $P(G_K\ge j)=(K+1)^{-j}$, independently over $K$ (and of
$\mathcal F_{s_1}$), and $J^{(K^*)}=\sum_{K=1}^{K^*-1}G_K$. Then $\mathbb Ee^{G_K/2}=\frac{K}{K+1-e^{1/2}}$, which is $2.8467$ for $K=1$.
For $K\ge2$ it equals $e^{g(K)/K}$ with $g(K)=-K\ln(1-\frac{e^{1/2}-1}{K})$, which is decreasing in $K$ (since $-\ln(1-x)/x$ is increasing),
with $g(2)=0.7843$. Hence $\mathbb Ee^{J/2}\le2.8467\exp(0.785\sum_{K=2}^{K^*-1}\frac1K)\le2.8467(K^*)^{0.785}\le2.85(K^*)^{0.97}$.
[proved, unaudited]

**B.6 (crude bound for $p=2$, any connected graph).** For $f\in[0,1]^V$ and $\epsilon>0$:
$\mathbb E_f\tau_2(\epsilon)\le\frac{N\,\mathrm{vol}\,\mathrm{Diam}}{2}\big(\ln_+\frac{\mathrm{Diam}\,|E|}{\epsilon^2}+1\big)+1$, where
$\mathrm{vol}=2|E|$. *Proof:* let $\mathcal E(f)=\sum_{uv\in E}(f(u)-f(v))^2$, $d_v$ the degree, $A_vf$ the neighbour average and
$(\mathsf Lf)(v)=d_v(f(v)-A_vf)$. Updating $v$ to $A_vf$ lowers $\mathcal E$ by $d_v(f(v)-A_vf)^2=(\mathsf Lf)(v)^2/d_v$. So the expected
one-step decrease is $\frac1N\sum_v(\mathsf Lf)(v)^2/d_v=\frac1N g^\top\mathcal N^2g$ with $g=D^{1/2}f$, $D=\mathrm{diag}(d_v)$ and
$\mathcal N=D^{-1/2}\mathsf LD^{-1/2}$, while $\mathcal E(f)=g^\top\mathcal Ng$. The eigenvalues of $\mathcal N$ lie in $\{0\}\cup[\lambda_1,2]$, so
$g^\top\mathcal N^2g\ge\lambda_1g^\top\mathcal Ng$ and $\mathbb E[\mathcal E(f_t)\mid\mathcal F_{t-1}]\le(1-\frac{\lambda_1}{N})\mathcal E(f_{t-1})$. Also
$\lambda_1=\min\{\mathcal E(f)/\sum_vd_vf(v)^2:\ f\neq0,\ \sum_vd_vf(v)=0\}\ge\frac{2}{\mathrm{vol}\,\mathrm{Diam}}$, because for such $f$,
$\sum_vd_vf(v)^2=\frac{1}{2\mathrm{vol}}\sum_{u,v}d_ud_v(f(u)-f(v))^2\le\frac{\mathrm{vol}\,\mathrm{Diam}}{2}\mathcal E(f)$ by Cauchy–Schwarz along
shortest paths. Finally $\mathrm{osc}(f)\le\sqrt{\mathrm{Diam}\,\mathcal E(f)}$ and $\mathcal E(f)\le|E|$, and the summation is as in
Proposition 2.4 with $q$ replaced by $1-\lambda_1/N$. [proved, unaudited]

**B.7 (handle stays low).** For every $t$ and $m>0$:
$\mathbb E f_t(z_L)\le P(\mathrm{Bin}(t,\frac1N)>m)+4e^{-L^2/(2m)}$. *Proof:* let $\tilde f$ be the handle process with the hub frozen at
$1$, driven by the same choices. By induction $f_t\le\tilde f_t$ on the handle (B.1 is monotone and $f(o)\le1$). The process $\tilde f$
is linear, $\mathbb E\tilde f_t=Q^t\tilde f_0$ with $Q$ the lazy walk on $z_0,\dots,z_L$ (each step moves with probability $\frac1N$,
reflects at $z_L$, is absorbed at $z_0$). So $\mathbb E\tilde f_t(z_L)=P_{z_L}(\text{absorbed by }t)$. Absorption needs at least $L$
moves; the moves form a walk whose distance from $z_L$ is a reflected simple random walk $|S|$; and
$P(\max_{i\le m}|S_i|\ge L)\le4P(S_m\ge L)\le4e^{-L^2/(2m)}$ (reflection principle and Hoeffding). [proved, unaudited]

### 3.3 Upper bound for $p=2$

**Proposition B.8.** Let $\gamma_2=0.02$, $K_2^*=\lceil\sqrt n\rceil$, $j_2=\lceil8\ln n\rceil$, $b=\frac kn+\gamma_2$. If
(C2a) $B:=b+j_2K_2^*/(n+1)\le\frac14$, and (C2b) $\big(\frac{e^{-2\gamma_2^2K_2^*}}{1-e^{-2\gamma_2^2}}+2.85(K_2^*)^{0.97}e^{-j_2/2}\big)C_{\rm cr}\le N$
with $C_{\rm cr}=N(n+L)(L+1)\big(\ln(16(L+1)(n+L))+1\big)+1$, then $\mathbb E\tau_2(\frac14)\le N(\ln n+3)$. [proved, unaudited]

*Proof.* Let $E_2=\mathcal R^+\cap\{J^{(K_2^*)}<j_2\}$; it lies in $\mathcal F_{T_1}$. Let $Y^*_j=\max(0,y_1,\dots,y_j)$. At the $j$-th hub
update at time $t\le T_1$: the originals contribute $K_1(t)$ to the sum, the $n-K(t)$ copies and $f(z_1)$ (B.2) are each $\le Y^*_{j-1}$,
so $y_j\le\frac{K_1(t)+(n+1-K(t))Y^*_{j-1}}{n+1}$. Also $y_1=\frac{k'}{n+1}\le b$. On $\mathcal R^+$, if $K(t)\ge K_2^*$ then
$K_1(t)\le bK(t)$, so $y_j\le\max(b,Y^*_{j-1})$; if $K(t)<K_2^*$ then $y_j\le Y^*_{j-1}+\frac{K_2^*}{n+1}$. So on $E_2$ all hub values in
$[s_1,T_1]$ are $\le B$. At $T_1$ every bristle is a copy, so by B.2 all values lie in $[0,B]\subseteq[0,\frac14]$, hence
$\tau_2\le T_1$ on $E_2$. By the strong Markov property at $T_1$ and B.6 (with $\epsilon=\frac14$, $\mathrm{Diam}=L+1$, $|E|=n+L$),
$\mathbb E\tau_2\le\mathbb ET_1+P(E_2^c)C_{\rm cr}$. Next, $\mathbb ET_1=\mathbb Es_1+NH_n\le N(\ln n+2)$ (coupon collector on $n$ of $N$
vertices). By B.4 and B.5, $P(E_2^c)$ is at most the bracket in (C2b), which gives the claim. $\square$

### 3.4 Lower bound for $p=3$

**Proposition B.9.** Let $\gamma_3=0.02$, $K_3^*=15540$, $j_3=32$, $\rho_0=0.187$,
$a=\big(1+\sqrt{(1-\rho_0+2\gamma_3)/(\rho_0-2\gamma_3)}\big)^{-1}=0.29335\ldots$, $\theta=0.05$, $\eta=0.01$, $T=\lfloor\theta N\sqrt n\rfloor$. If
(C3a) $a\exp\big(-j_3\sqrt{K_3^*/(n-K_3^*)}-2T/(N\sqrt n)\big)>\frac14+\eta$, then
$$P(\tau_3(\tfrac14)>T)\ \ge\ \Big(1-e^{-0.1+1/N}-\frac{40}{k}\Big)-0.0050-0.0038-\frac NT-\frac1\eta\Big(\frac NT+4e^{-L^2N/(4T)}\Big)=:P_3 .$$
[proved, unaudited]

*Proof.* (1) *Early hub.* Let $X'$ be the number of steps $t\le\lfloor0.1N\rfloor$ that choose one of $u_1,\dots,u_k$; it is
$\mathrm{Bin}(\lfloor0.1N\rfloor,\frac kN)$. On $\mathcal A=\{s_1\le\lfloor0.1N\rfloor\}\cap\{X'\le0.15k\}$ we have $k'\ge k-X'\ge0.85k\ge\rho_0n$.
Also $P(s_1\le\lfloor0.1N\rfloor)\ge1-e^{-0.1+1/N}$, and Chebyshev gives $P(X'>0.15k)\le\frac{0.1k}{(0.05k)^2}=\frac{40}{k}$.

(2) *Lock (no loss while $K\ge K_3^*$).* Let $A_j=\min(y_1,\dots,y_j)$. At the $j$-th hub update at time $t$, the bristles hold:
$K_1$ ones, $K_0=K-K_1$ zeros, and $r=n-K$ copies $\ge A_{j-1}$; also $f(z_1)\ge0$. So by Lemma 2.1(b),
$y_j\ge M_3(1^{K_1},0^{K_0+1},A_{j-1}^{\,r})$. Put $\phi(x)=(\rho_0-\gamma_3)(1-x)^2-(1-\rho_0+\gamma_3)x^2$; it is decreasing on $[0,1]$, and the
definition of $a$ gives $\phi(a)=\gamma_3((1-a)^2+a^2)\ge\gamma_3/2$. On $\mathcal A\cap\mathcal R^-$ with $K\ge K_3^*$:
$K_1\ge(\rho_0-\gamma_3)K$ and $K_0\le(1-\rho_0+\gamma_3)K$. So for any $a'\le\min(a,A_{j-1})$, Lemma 2.1(g) with $\psi_3(s)=s|s|$ gives
$\sum\psi_3(a'-x_i)\le-K\phi(a')+a'^2\le-K_3^*\gamma_3/2+\frac14\le0$ (as $K_3^*\ge1/(2\gamma_3)$). Hence $y_j\ge a'$. This includes $j=1$,
where $K=n$ and $r=0$. So $A_j\ge a$ while $K\ge K_3^*$.

(3) *Tail ($1\le K<K_3^*$).* Lower the ones and $f(z_1)$ to $0$: by Lemma 2.1(b),(f),
$y_j\ge M_3(0^{K+1},A_{j-1}^{\,n-K})=A_{j-1}\big(1+\sqrt{(K+1)/(n-K)}\big)^{-1}\ge\beta A_{j-1}$ with $\beta=(1+\sqrt{K_3^*/(n-K_3^*)})^{-1}$
(as $K+1\le K_3^*$).

(4) *After $T_1$ ($K=0$).* $y_j\ge M_3(0,A_{j-1}^{\,n})=\beta_0A_{j-1}$ with $\beta_0=(1+n^{-1/2})^{-1}$.

(5) *Counting.* Let $J(T)\sim\mathrm{Bin}(T,\frac1N)$ be the number of hub updates up to $T$. Chebyshev gives $P(J(T)>2T/N)\le N/T$. By B.4
and B.5, $P((\mathcal R^-)^c)\le0.0049881$ and $P(J^{(K_3^*)}>j_3)\le0.0037311$. On the intersection of $\mathcal A$, $\mathcal R^-$,
$\{J^{(K_3^*)}\le j_3\}$ and $\{J(T)\le2T/N\}$, the hub value at time $T$ (its last update, and $s_1\le T$) is at least
$a\beta^{j_3}\beta_0^{2T/N}\ge a\exp(-j_3\sqrt{K_3^*/(n-K_3^*)}-2T/(N\sqrt n))>\frac14+\eta$ by (C3a), using $\ln(1+x)\le x$.

(6) *Handle.* By B.7 with $m=2T/N$ and Markov, $P(f_T(z_L)\ge\eta)\le\frac1\eta(\frac NT+4e^{-L^2N/(4T)})$.

On the intersection of all these events, $\mathrm{osc}(f_T)\ge f_T(o)-f_T(z_L)>\frac14$, so $\tau_3>T$ (Lemma 2.2). A union bound gives $P_3$. $\square$

### 3.5 Proof of Theorem B [proved, unaudited]

`code_A/check_L2.py` evaluates (C2a), (C2b), (C3a), $P_3$ and the constants of B.4–B.5. At $n=4\cdot10^{10}$: $B=0.24098$;
the (C2b) left side over $N$ is $3.5\cdot10^{-20}$; $a_T=0.260193>0.26$; $P_3=0.07634$. For $n\ge4\cdot10^{10}$ every condition
stays valid: $B$, the (C2b) left side over $N$, the loss in (C3a), $40/k$, $N/T\approx1/(\theta\sqrt n)$ and $e^{-L^2N/(4T)}\le e^{-\sqrt n/(4\theta)}$
are all decreasing in $n$ on this range, and $1-e^{-0.1+1/N}$ is increasing. So for all $n\ge4\cdot10^{10}$: Proposition B.8 gives
$\mathbb E\tau_2(\frac14)\le N(\ln n+3)$, and Proposition B.9 gives
$\mathbb E\tau_3(\frac14)\ge T\,P_3\ge(0.05N\sqrt n-1)\cdot0.0763\ge0.0038N\sqrt n$. $\square$

(The large $n_0$ comes from crude union bounds, mainly B.4 with $\gamma=0.02$ and the tail losses in (3); nothing in the argument
needs $n$ that large qualitatively.)

### 3.6 Numerics for the broom [numerical]

`python3 code_A/sims.py broom n L rho runs hub0 eps p2`; $\epsilon=\frac14$; times in rounds $\tau/N$.

| $n$ | $L$ | $\rho$, hub$_0$ | runs | $\mathbb E\tau_2/N$ | $\mathbb E\tau_3/N$ | ratio |
|---|---|---|---|---|---|---|
| 1000 | 32 | 0.22, 0 | 30 | 5.78 | 79.5 | 14 |
| 4000 | 64 | 0.22, 0 | 30 | 7.03 | 191 | 27 |
| 16000 | 127 | 0.22, 0 | 30 | 9.28 | 1076 | 116 |
| 64000 | 253 | 0.22, 0 | 10 | 9.82 | 4112 | 419 |

The construction of Theorem B (hub starting at 0) has a bimodal $p=3$ time: the minimum over runs is $5.5$ rounds ($n=4000$)
and $6.9$ rounds ($n=16000$), the maximum $908$, resp. $2955$. When the hub's first update is late, too many 1-bristles have already
copied $0$, and the run is fast. This matches event $\mathcal A$ in the proof. Starting the hub at $0.2$ with $\rho=0.2$ removes the
fast runs: the minimum $p=3$ time is $96$ rounds ($n=4000$, 20 runs) and $168$ rounds ($n=16000$, 10 runs). With such long handles
the mean $p=3$ time is $528$ rounds ($n=4000$, both $L=160$ and $L=320$; the runs use the same seeds and are strongly coupled) and
$2056$, resp. $2186$, rounds ($n=16000$,
$L=160$, resp. $320$), while $\mathbb E\tau_2/N=7.1$, resp. $9.3$. There the bottleneck is the drift of the lock (the mean hub value at
$\tau_3$ is $0.25$), and the time scales roughly linearly in $n$. This suggests
$\mathbb E\tau_3\asymp N\,n$ on brooms with $L\gtrsim\sqrt n$, i.e. ratio $\asymp n/\ln n$, versus the proved $\sqrt n/\ln n$. Heuristic
reason: the handle's first vertex tracks the hub, and its gap decays like $R^{-1/2}$ after $R$ rounds (heat equation), so the
cumulative $3$-mean drift after $R$ rounds is $\sum_r(nr)^{-1/2}\asymp\sqrt{R/n}$ [heuristic]. The pair $(2,2.5)$ (with $\rho=0.2$,
hub$_0=0.2$, $L=\lceil\sqrt n\rceil$) gives $\mathbb E\tau_{2.5}/N=174.6$ against $\mathbb E\tau_2/N=6.86$ ($n=4000$, 20 runs; ratio 25), and
$1611$ against $9.27$ ($n=16000$, 10 runs; ratio 174).

### 3.7 General fixed $1<p_1<p_2<\infty$, $\epsilon\in(0,\frac12)$ [sketch]

$M_p(\rho):=M_p(\rho\,\delta_1+(1-\rho)\delta_0)=\big(1+((1-\rho)/\rho)^{1/(p-1)}\big)^{-1}$ is strictly increasing in $p$ for $\rho<\frac12$.
So there is $\rho$ with $M_{p_1}(\rho)<\epsilon<M_{p_2}(\rho)$. The same broom with a $\rho$-fraction of 1-bristles should give
$\mathbb E\tau_{p_1}(\epsilon)=O(N\ln n)$ and $\mathbb E\tau_{p_2}(\epsilon)\gtrsim N\,n^{1/(p_2-1)}$, with $L\ge n^{1/(2(p_2-1))+\delta}$. The
$p_2$ part repeats B.9 with $\psi_{p_2}$: the threshold $a$ solves $(\rho_0-2\gamma)(1-a)^{p_2-1}=(1-\rho_0+2\gamma)a^{p_2-1}$, so
$\phi(a)=\gamma((1-a)^{p_2-1}+a^{p_2-1})\ge\gamma\min(1,2^{2-p_2})$, and the losses come from Lemma 2.1(f). The $p_1$ part repeats B.8 using Lemma 2.1(g): the lock condition
becomes $K_1(1-b)^{p_1-1}\le K_0b^{p_1-1}$, and each tail update raises the bound by $\le(K^*/(n+1-K^*))^{1/(p_1-1)}$. The crude bound
can be replaced by the source's Theorem 1.1(b) ($\mathbb E\tau_p(\epsilon)\le C_pn^{\beta_p}\log\frac n\epsilon$ for $f_0\in[0,1]^V$,
$\epsilon\in(0,\frac12]$). Not written out. For $\epsilon/\mathrm{osc}(f_0)\ge\frac12$ the construction does not apply (the lock values
$M_p(\rho)$ lie below $\frac12$).

## 4. Claim ledger (constructor A)

| claim | tag | where |
|---|---|---|
| Model facts: discrete time, uniform vertex, unique minimizer, $\tau$ in steps; continuous-time ratios identical | proved, unaudited | §1 |
| Lemma 2.1 ($p$-mean facts incl. exact $v_1$, monotonicity, (f), (g)) | proved, unaudited | §2.1 |
| Energy decay on the star, Prop. 2.4 ($\mathbb E\tau_p\le Np\ln(2/\epsilon)+N+1$ for $\mathbb 1_\ell$) | proved, unaudited | §2.2 |
| Centre values while $\ell=1$: $v_1\le c_j\le1-(1-v_1)^j$; $P(A)=\frac12$; centre may drop below $v_1$ after $\sigma_\ell$ | proved, unaudited | §2.3 |
| Prop. 2.6: $\mathbb E\tau_2(\epsilon)\le N+2^{-\epsilon n}(N\ln(4/\epsilon^2)+N+1)$ | proved, unaudited | §2.4 |
| Lemmas 2.7–2.10, Prop. 2.11: $\mathbb E\tau_{p}(\epsilon)\ge0.1N\ln n$ ($n\ge1000$, $v_1>\epsilon$); $\liminf\ge\frac12$ | proved, unaudited | §2.5 |
| **Theorem A: Q6.1 negative; ratio $\ge0.0999\ln n$ ($n\ge1000$), both versions** | proved, unaudited | §2.6 |
| Star with $\mathbb 1_\ell$ and fixed $(p_2,\epsilon)$: ratio $\le2p_2\ln(2/\epsilon)+3$ | proved, unaudited | Rem. 2.12 |
| Star ratio is $\Theta(\ln n)$ | proved, unaudited | Rem. 2.15 |
| Star numerics ($\mathbb E\tau_{p_2}/(N\ln n)\approx0.57$–$0.6$, $\mathbb E\tau_2/N\approx1$) | numerical | §2.7 |
| B.1–B.7 (broom lemmas) | proved, unaudited | §3.2 |
| **Theorem B: fixed $(2,3,\frac14)$, broom, ratio $\ge0.0038\sqrt n/(\ln n+3)$ for $n\ge4\cdot10^{10}$; L2 answered (sup $=\infty$)** | proved, unaudited | §3.3–3.5 |
| Broom ratio actually $\asymp n/\ln n$ | numerical + heuristic | §3.6 |
| Extension to all fixed $1<p_1<p_2$, $\epsilon\in(0,\frac12)$ | sketch | §3.7 |

**Smallest items an auditor should check first.** (1) Lemma 2.9 (the conditional-expectation sum). (2) The independence claims in
Lemma 2.10 and B.3 (uniformity of $\pi$ given $\mathcal F_{s_1}$). (3) The induction in B.9 step (2): it uses $a'\le\min(a,A_{j-1})$
and the fact that $K(\cdot)$ is non-increasing, so loss phases never precede lock phases. (4) Hoeffding's without-replacement theorem
(Hoeffding 1963, Thm 4) as used in B.4.

## 5. Files

* `code_A/sims.py` — numba Monte Carlo: `star` (Theorem A numerics) and `broom` (Theorem B numerics). Bristles are stored as value
  classes with multiplicities; $p$-means are computed by bisection to relative precision $10^{-15}$.
* `code_A/check_constants.py` — checks Prop. 2.11 and the $p=2$ bounds of Theorem A on a dense grid ($10^3\le n\le10^7$, plus spot values
  up to $10^{12}$).
* `code_A/check_L2.py` — checks (C2a), (C2b), (C3a) and $P_3$ of Theorem B for $n\in[10^9,10^{16}]$ (all hold from $4\cdot10^{10}$ on).


## Post-audit fix (applied by the coordinator, 2026-12-06 00:50 PT; verbatim from audit_hostile.md §4)

**F1 (required, minor, fully specified).** In §3.5, replace the sentence "$B$, the (C2b) left side over $N$, the loss in (C3a), $40/k$,
$N/T\approx1/(\theta\sqrt n)$ and $e^{-L^2N/(4T)}\le e^{-\sqrt n/(4\theta)}$ are all decreasing in $n$ on this range". As written it is
false: $B(n)=\lceil0.22n\rceil/n+0.02+\lceil8\ln n\rceil\lceil\sqrt n\rceil/(n+1)$ and $N/T=N/\lfloor\theta N\sqrt n\rfloor$ have
ceiling and floor jumps. Replace it with these monotone majorants, valid for all $n\ge4\cdot10^{10}$:

| Quantity | Monotone majorant |
|---|---|
| $B$ | $\le0.24+\frac1n+\frac{(8\ln n+1)(\sqrt n+1)}{n+1}$, decreasing for $n\ge10$ |
| $2T/(N\sqrt n)$ | $\le2\theta$ |
| $N/T$ | $\le1/(\theta\sqrt n-1/N)$ |
| $40/k$ | $\le40/(0.22n)$ |
| $e^{-L^2N/(4T)}$ | $\le e^{-\sqrt n/(4\theta)}$ |
| (C2b) LHS$/N$ | $\le\big[\frac{e^{-0.0008\sqrt n}}{1-e^{-0.0008}}+2.85(\sqrt n+1)^{0.97}n^{-4}\big]\big[(n+\sqrt n+1)(\sqrt n+2)\big(\ln(16(\sqrt n+2)(n+\sqrt n+1))+1\big)+1\big]$ |

Each majorant is monotone in $n$. At $n=4\cdot10^{10}$ they give the following, with every displayed digit unchanged from the reported
values (for $B$, the reported 0.24098 is the exact value; the majorant is $1.5\cdot10^{-6}$ larger):
* $B\le0.2409815$;
* $a_T\ge0.2601933$;
* $P_3\ge0.0763434$;
* (C2b) LHS$/N\le4.99\cdot10^{-20}$.

I evaluated all of them on a geometric grid (ratio $1.05$) from $4\cdot10^{10}$ to $10^{24}$, and every condition held. Beyond that,
each majorant tends monotonically to its limit: $B\to0.24$, $a_T\to ae^{-0.1}=0.26543$, $P_3\to0.086443$, and (C2b) LHS $\to0$.
