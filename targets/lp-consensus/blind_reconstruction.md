# Blind reconstruction — lp-consensus (Question 6.1 of arXiv:2508.19411), level 1

**Integrity statement.** Phase 1 below was written using only `targets/ROLES.md`, the source TeX
`data/src/P142/main.tex` (definitions of the dynamics, of $\tau_p(\varepsilon)$, Question 6.1) and the level-1 statement in
the task. No file in `targets/lp-consensus/` was opened before Phase 1 was complete (the only files touched there were this
file and my own code in `blind_code/`). Phase 2 (comparison with `constructor_A.md`) is at the end.

**Level:** 1 (only hypotheses and claimed conclusions were given).

**Summary of Phase 1.** Both claims are reconstructed with complete proofs and explicit constants:

* **Theorem A** (star $K_{1,n}$, $f_0=\mathbf 1_{\ell_1}$): $E\tau_2(1/4)\le 5.2(n+1)$, $E\tau_2(\tfrac1{2\sqrt n})\le (n+1)(1+o(1))$,
  and for **every** $p>1$ and every $\varepsilon<\alpha_p(n):=1/(1+(n-1)^{1/(p-1)})$ (the hub's first value),
  $E\tau_p(\varepsilon)\ge 0.05\,(n+1)\ln n$ for $n\ge n_0$. Since $\alpha_3(n)>\frac1{2\sqrt n}$ and $\alpha_{1+c\ln n}(n)>\frac14$ when
  $c\ge 1/\ln 3$, both versions of (A) follow. **[proved]**
* **Theorem B** (fixed $(p_1,p_2,\varepsilon)=(2,3,\tfrac14)$): star with $n$ leaves plus a path of length $L=\lfloor n^{1/8}\rfloor$ hanging
  from the hub, $\lceil n/5\rceil$ leaves initially at $1$, everything else at $0$:
  $E\tau_2(1/4)\le N(3\ln n+o(1))$ and $E\tau_3(1/4)\ge 0.002\,NL^2$, so the ratio is $\ge c\,n^{1/4}/\ln n\to\infty$. **[proved]**

---

## 0. Setting, conventions, basic facts

$G=(V,E)$ finite connected, $|V|=N$, $1<p<\infty$, $f_0:V\to[0,1]$. For a finite list $x=(x_1,\dots,x_k)$ (repetitions allowed)
let $m_p(x)$ be the unique minimiser of $\Psi_x(y)=\sum_i|y-x_i|^p$. The update at $v$ is $U_vf$: $(U_vf)(v)=m_p\big((f(w))_{w\sim v}\big)$,
$(U_vf)(u)=f(u)$ for $u\ne v$. Discrete time: $f_t=U_{v_t}f_{t-1}$ with $v_t$ i.i.d. uniform on $V$.
$\operatorname{osc} f=\max f-\min f$, $\tau_p(\varepsilon)=\min\{t\ge0:\operatorname{osc} f_t\le\varepsilon\}$.

**F1 (criterion).** $\Psi_x'(y)=p\sum_i\operatorname{sgn}(y-x_i)|y-x_i|^{p-1}$ is continuous and strictly increasing with unique zero $m_p(x)$.
Hence $m_p(x)\ge\lambda \iff \sum_i\operatorname{sgn}(\lambda-x_i)|\lambda-x_i|^{p-1}\le 0$.

**F2 (monotone, equivariant, range).** If $x_i\le x_i'$ for all $i$ then each term $\operatorname{sgn}(\lambda-x_i)|\lambda-x_i|^{p-1}$ is
non-increasing in $x_i$, so $\Psi_x'\ge\Psi_{x'}'$ pointwise and $m_p(x)\le m_p(x')$. Also $m_p(ax+b)=a\,m_p(x)+b$ ($a>0$) and
$\min x\le m_p(x)\le\max x$.

**F3 (explicit values).** For $k\ge1$: $m_p(1,0^{(k)})=\dfrac1{1+k^{1/(p-1)}}$ (solve $ky^{p-1}=(1-y)^{p-1}$ on $(0,1)$). For $\mu>0$,
$a,b\ge1$: $m_p(\mu^{(a)},0^{(b)})=\dfrac{\mu}{1+(b/a)^{1/(p-1)}}$ (solve $by^{p-1}=a(\mu-y)^{p-1}$).

**F4 (low degree).** A degree-1 vertex copies its neighbour; a degree-2 vertex moves to the midpoint of its two neighbours — for
every $p$ (the minimiser of $|y-a|^p+|y-b|^p$ is $(a+b)/2$ by symmetry and strict convexity).

**F5.** By F2 (range), $\max f_t$ is non-increasing and $\min f_t$ non-decreasing; so $\operatorname{osc}f_t$ is non-increasing,
$\{\tau>t\}=\{\operatorname{osc}f_t>\varepsilon\}$, and all values stay in $[0,1]$.

**P1 (Poissonisation).** Continuous-time version: independent rate-1 Poisson clocks at the vertices; at a ring of $v$ apply $U_v$.
The superposition is a rate-$N$ Poisson process with ring times $0<\Gamma_1<\Gamma_2<\dots$ whose marks are i.i.d. uniform on $V$
and independent of $(\Gamma_k)$. The sequence of states after successive rings is the discrete chain, so
$\tau^{\rm cont}=\Gamma_{\tau^{\rm disc}}$ ($\Gamma_0=0$) with $\tau^{\rm disc}$ independent of $(\Gamma_k)$ and $E\Gamma_k=k/N$:
$$E\tau^{\rm disc}=N\,E\tau^{\rm cont}\qquad(\text{in }[0,\infty]).$$
From now on all estimates are in continuous time; "$E\tau$" in a theorem statement means the discrete quantity $N E\tau^{\rm cont}$.
Clocks of different vertices are independent, and the strong Markov property holds at stopping times.

**P2 (energy identity, $p=2$).** For $p=2$, $(U_vf)(v)=Pf(v):=\frac1{\deg v}\sum_{w\sim v}f(w)$. With
$\mathcal E(f)=\sum_{uw\in E}(f(u)-f(w))^2$ and $\sum_{w\sim v}(y-f(w))^2=\deg(v)(y-Pf(v))^2+{\rm const}$,
$$\mathcal E(f)-\mathcal E(U_vf)=\deg(v)\,(f(v)-Pf(v))^2 .$$
The generator is $\mathcal LF(f)=\sum_v[F(U_vf)-F(f)]$, so $\mathcal L\mathcal E=-D$ with $D(f):=\sum_v\deg(v)(f(v)-Pf(v))^2$; by
Dynkin's formula (bounded rates, $\mathcal E$ bounded on $[0,1]^V$), $E\mathcal E(f_{s\wedge\sigma})=\mathcal E(f_0)-E\int_0^{s\wedge\sigma}D(f_r)\,dr$
for every stopping time $\sigma$.

Chernoff bounds used (independent Bernoulli sum $X$, mean $\mu$, $0<\eta<1$): $P(X\le(1-\eta)\mu)\le e^{-\eta^2\mu/2}$,
$P(X\ge(1+\eta)\mu)\le e^{-\eta^2\mu/3}$; Poisson($\mu$), $x>\mu$: $P(X\ge x)\le e^{-\mu}(e\mu/x)^x$. Hoeffding: independent
$[0,1]$-valued $U_i$, $P(\sum U_i\ge E\sum U_i+\lambda)\le e^{-2\lambda^2/n}$.

---

## 1. Theorem A (the star)

$G=K_{1,n}$, hub $h$, leaves $\ell_1,\dots,\ell_n$, $N=n+1$, $f_0=\mathbf 1_{\ell_1}$. Write $x_i=f(\ell_i)$, $y=f(h)$, and
$\alpha_p(n):=m_p(1,0^{(n-1)})=1/(1+(n-1)^{1/(p-1)})$ (F3).

**Theorem A.**
(a) $E\tau_2(1/4)\le(1+\ln 64)(n+1)<5.2\,(n+1)$.
(b) $E\tau_2\big(\tfrac1{2\sqrt n}\big)\le(n+1)\big[1+2^{-\sqrt n/2}(1+\ln(16n^2))\big]=(n+1)(1+o(1))$.
(c) There is an absolute $n_0$ such that for all $n\ge n_0$, all $p\in(1,\infty)$ and all $\varepsilon\in(0,\alpha_p(n))$:
$E\tau_p(\varepsilon)\ge0.05\,(n+1)\ln n$.
(d) $\alpha_3(n)>\frac1{2\sqrt n}$ for $n\ge2$; if $c\ge1/\ln3$ and $p_2=1+c\ln n$ then $\alpha_{p_2}(n)>\frac14$ for all $n\ge2$.

**Consequence (claim A).** $p_1=2$. (A1) $\varepsilon=\frac14$, $p_2=1+c\ln n$ with $c\ge1/\ln3$ (e.g. $c=1$), $n$ large so that $p_2>2$:
$E\tau_{p_2}(\frac14)/E\tau_2(\frac14)\ge 0.05\ln n/5.2\ge0.0096\ln n$. (A2) $p_2=3$, $\varepsilon=\frac1{2\sqrt n}$:
$E\tau_3(\varepsilon)/E\tau_2(\varepsilon)\ge(0.05-o(1))\ln n$. In both cases the ratio is unbounded, so the answer to Question 6.1 is
negative. **[proved]**

*Remark on $c$.* The mechanism needs $\alpha_{p_2}(n)>\frac14$, i.e. $(n-1)^{1/(p_2-1)}<3$; for $p_2=1+c\ln n$ this holds for all
$n$ iff (essentially) $c\ge1/\ln 3\approx0.91$. For smaller $c$ the claim with $\varepsilon=\frac14$ is not covered by this proof.

**Lemma A.0 (energy on the star, $p=2$).** For every $g:V\to\mathbb R$ and $\varepsilon>0$:
$E_g\tau_2^{\rm cont}(\varepsilon)\le1+\ln^+\!\big(4\mathcal E(g)/\varepsilon^2\big)$. In particular
$\sup_{g\in[0,1]^V}E_g\tau_2^{\rm cont}(\varepsilon)\le1+\ln(4n/\varepsilon^2)$.

*Proof.* Here $\mathcal E(f)=\sum_i(x_i-y)^2$ and $D(f)=n(y-\bar x)^2+\sum_i(x_i-y)^2\ge\mathcal E(f)$. By P2, $u(s)=E\mathcal E(f_s)$
is Lipschitz with $u'(s)=-ED(f_s)\le-u(s)$ a.e., so $u(s)\le e^{-s}\mathcal E(g)$. Any two values differ by at most
$|x_i-y|+|y-x_j|$, so $\operatorname{osc}f\le2\sqrt{\mathcal E(f)}$. By F5 and Markov,
$P(\tau^{\rm cont}>s)\le\min(1,4\varepsilon^{-2}\mathcal E(g)e^{-s})$; integrating over $s\ge0$ gives the bound. $\square$

*Proof of (a).* $\mathcal E(\mathbf 1_{\ell_1})=1$, $\varepsilon=\frac14$: $E\tau^{\rm cont}\le1+\ln64$; multiply by $N=n+1$ (P1). $\square$

*Proof of (b).* Let $T_1$ be the first ring of $\ell_1$ and $H$ the number of hub rings in $[0,T_1)$.
*Claim:* $\operatorname{osc}f_{T_1}\le H/n$. Induction over the rings in $[0,T_1)$: after $k$ hub rings every value other than
$x_1=1$ lies in $[0,k/n]$. True for $k=0$. A ring of $\ell_i$, $i\ne1$, copies the hub. A hub ring sets
$y=\frac1n(1+\sum_{i\ge2}x_i)\le\frac1n(1+(n-1)\frac kn)\le\frac{k+1}n$. At $T_1$, $\ell_1$ copies $y\in[0,H/n]$, so all values lie in
$[0,H/n]$.
Each ring of the pair $\{h,\ell_1\}$ is the hub's with probability $\frac12$ independently, so $P(H\ge k)=2^{-k}$. On
$\{H\le\varepsilon n\}$, $\tau^{\rm cont}\le T_1$; always $\tau^{\rm cont}\le T_1+\tau^{\rm cont}\circ\theta_{T_1}$. Since
$\{H>\varepsilon n\}\in\mathcal F_{T_1}$, the strong Markov property and Lemma A.0 give
$E\tau^{\rm cont}\le ET_1+P(H>\varepsilon n)\,(1+\ln(4n/\varepsilon^2))$. With $\varepsilon=\frac1{2\sqrt n}$:
$ET_1=1$, $P(H>\frac{\sqrt n}2)=2^{-\lfloor\sqrt n/2\rfloor-1}\le2^{-\sqrt n/2}$, $4n/\varepsilon^2=16n^2$. Multiply by $n+1$. $\square$

*Proof of (c).* Let $h_1<h_2$ be the first two hub rings, $T_1$ as above, $E_0=\{h_1<T_1\}$; $P(E_0)=\frac12$.
On $E_0$: at time $h_1$ every leaf except $\ell_1$ has value $0$ (it could only have copied the hub's value $0$), $x_1=1$, so the hub
takes the value $\alpha:=\alpha_p(n)$ and keeps it on $[h_1,h_2)$. Let $A$ be the set of leaves that ring in $(h_1,h_2)$ and
$Z'=\{\ell_2,\dots,\ell_n\}\setminus A$. Then:

* for $s<h_1$: $x_1=1$, $y=0$, so $\operatorname{osc}=1$;
* for $s\in[h_1,h_2)$: $y=\alpha$ and the leaves of $Z'$ are still $0$, so $\operatorname{osc}\ge\alpha$ (if $Z'\neq\emptyset$);
* for $s\ge h_2$: a leaf of $A$ that has not rung in $[h_2,s]$ has value exactly $\alpha$, and a leaf of $Z'$ that has not rung in
  $[h_2,s]$ has value $0$.

Hence, with $R_S:=\max_{\ell\in S}(\text{first ring of }\ell\text{ after }h_2)-h_2$, on $E_0$ (and $A,Z'\ne\emptyset$)
$$\tau_p^{\rm cont}(\varepsilon)\ \ge\ h_2+\min(R_A,R_{Z'})\qquad\text{for every }\varepsilon<\alpha .$$
*Probabilities.* $D:=h_2-h_1\sim{\rm Exp}(1)$ is independent of $(h_1,T_1)$, hence of $E_0$; the clocks of $\ell_2,\dots,\ell_n$ are
independent of all of these. So $P(E_0\cap\{D\in[\frac12,1]\})=\frac12(e^{-1/2}-e^{-1})\ge0.1193$, and given $(h_1,h_2)$,
$|A\setminus\{\ell_1\}|\sim{\rm Bin}(n-1,q)$, $|Z'|=n-1-|A\setminus\{\ell_1\}|\sim{\rm Bin}(n-1,1-q)$, $q=1-e^{-D}\in[0.393,0.633]$.
Chernoff ($\eta=0.1$): $M:=\min(|A|,|Z'|)\ge0.33(n-1)$ with conditional probability $\ge1-2e^{-0.0018(n-1)}$. Given
$\mathcal F_{h_2}$, the residual first-ring times after $h_2$ are i.i.d. ${\rm Exp}(1)$, so with $u=\frac12\ln M$,
$P(R_S\le u\mid\mathcal F_{h_2})=(1-M^{-1/2})^{|S|}\le e^{-\sqrt M}$ for $S\in\{A,Z'\}$. Therefore
$$E\tau_p^{\rm cont}(\varepsilon)\ge0.1193\,(1-2e^{-0.0018(n-1)})(1-2e^{-\sqrt{0.33(n-1)}})\cdot\tfrac12\ln(0.33(n-1))\ge0.05\ln n$$
for $n\ge n_0$ (absolute), uniformly in $p$ and $\varepsilon<\alpha_p(n)$. Multiply by $n+1$. $\square$

*Proof of (d).* $1+\sqrt{n-1}<2\sqrt n$ since $1\le\sqrt n$ and $\sqrt{n-1}<\sqrt n$. For $p_2=1+c\ln n$:
$(n-1)^{1/(c\ln n)}<n^{1/(c\ln n)}=e^{1/c}\le3$, so $\alpha_{p_2}(n)>\frac14$. $\square$

*Why $p=2$ escapes:* $\alpha_2(n)=\frac1n<\varepsilon$ in both regimes, so the hub's first value is already within $\varepsilon$ of $0$,
and consensus happens at the first ring of $\ell_1$, at time $O(1)$ (continuous) $=O(n)$ steps.

---

## 2. Theorem B (fixed $(p_1,p_2,\varepsilon)=(2,3,\frac14)$)

**Graph and data.** $n\ge2$, $L:=\lfloor n^{1/8}\rfloor$. $G_n$: hub $h$, leaves $\ell_1,\dots,\ell_n$ attached to $h$, and a path
$h=p_0-p_1-\dots-p_L$; $N=n+L+1$; $G_n$ is a tree. $m:=\lceil n/5\rceil$, $S_1:=\{\ell_1,\dots,\ell_m\}$, $S_0$ the other leaves;
$f_0:=\mathbf 1_{S_1}$ (hub, $S_0$ and path at $0$).

**Theorem B.** As $n\to\infty$: (a) $E\tau_2(\frac14)\le N(3\ln n+o(1))$; (b) $E\tau_3(\frac14)\ge0.002\,NL^2$ for $n\ge n_0$.
Hence $E\tau_3(\frac14)/E\tau_2(\frac14)\ge(6.6\cdot10^{-4}-o(1))\,n^{1/4}/\ln n\to\infty$. **[proved]**

*Heuristic.* Before the initial leaves are overwritten, the hub's $\ell^p$-centre is pinned by the proportion of $1$'s to $0$'s: about
$\theta'$ for $p=2$ and about $\sqrt{\theta'}/(\sqrt{\theta'}+\sqrt{1-\theta'})$ for $p=3$ ($\theta'\le\frac15$, e.g. $\frac15\mapsto\frac13$).
Leaves copying the hub do not move this balance. So the star part settles below $\frac14$ for $p=2$ (and the path, still at
$0$, is within $\frac14$) but above $\frac14$ for $p=3$, which then must wait for diffusion to lift the far end of the path
(time $\asymp L^2$, continuous).

**Notation (continuous time).** $\mathcal H$ is the $\sigma$-field of the hub clock, $s_1<s_2<\dots$ its rings, $J(s)$ the number of
hub rings in $[0,s]$, $y_j$ the hub value set at $s_j$, $y_0:=0$.

**O1 (leaf values, any $p$).** At time $s$ a leaf has value $1$ if it is in $S_1$ and has not rung in $[0,s]$; value $0$ if it has
not rung and is in $S_0$, or if its last ring in $[0,s]$ is before $s_1$; value $y_k$ if its last ring in $[0,s]$ lies in
$(s_k,s_{k+1})$, $k\ge1$. (A leaf copies the hub, whose value is $0$ on $[0,s_1)$ and $y_k$ on $[s_k,s_{k+1})$.)

**O2 (path, any $p$).** Path values at time $s$ lie in $[0,\max_{k\le J(s)}y_k]$: by F4 every path update is an average of current
neighbour values; induction over rings, starting from $0$.

### 2.1 The $p=2$ upper bound

**Lemma B1 (crude bound).** For every $g:V\to[0,1]$ and $\varepsilon\in(0,1]$: $E_g\tau_2^{\rm cont}(\varepsilon)\le4L^4(N-1)/\varepsilon^2$.

*Proof.* Let $\eta=\max_v|f(v)-Pf(v)|$. Leaves: $|f(\ell)-f(h)|\le\eta$. Path: with $d_j=f(p_j)-f(p_{j-1})$,
$f(p_j)-Pf(p_j)=\frac{d_j-d_{j+1}}2$ for $1\le j<L$ and $f(p_L)-Pf(p_L)=d_L$; so $|d_L|\le\eta$, $|d_j-d_{j+1}|\le2\eta$,
$|d_j|\le\eta+2\eta(L-j)$, $\sum_j|d_j|\le\eta L^2$. Hence all values are within $\eta L^2$ of $f(h)$ and
$\operatorname{osc}f\le2\eta L^2$. Thus $\operatorname{osc}f>\varepsilon\Rightarrow D(f)\ge\eta^2>\varepsilon^2/(4L^4)$. By P2 with
$\sigma=\tau$: $0\le\mathcal E(g)-\frac{\varepsilon^2}{4L^4}E[s\wedge\tau]$; let $s\to\infty$ and use $\mathcal E(g)\le|E|=N-1$. $\square$

**Lemma B2 (the good event).** Let $T=3\ln n$, $\lambda=\sqrt{n\ln n}$, $J^*=\lceil10\ln n\rceil$, $\bar y=(m/n)e^{-s_1}$,
$\delta_j=j(\lambda+1)/(n+1)$. For $n\ge n_0$: $P(\tau_2^{\rm cont}(\frac14)>T)\le12\ln n/n^2$.

*Proof.* For $j\ge1$ and each leaf $\ell_i$ put
$U_i^{(j)}=\mathbf 1\{\ell_i\in S_1,\ \text{no ring in }[0,s_j)\}+(\bar y+\delta_{j-1})\,\mathbf 1\{\ell_i\text{ rings in }(s_1,s_j)\}$.
Given $\mathcal H$ these are independent over $i$ and $[0,1]$-valued (for $j\le J^*$ and $n$ large), with
$E[\sum_iU_i^{(j)}\mid\mathcal H]=me^{-s_j}+(\bar y+\delta_{j-1})\,n(1-e^{-(s_j-s_1)})\le n\bar y+n\delta_{j-1}$, because
$me^{-s_j}+n\bar y(1-e^{-(s_j-s_1)})=n\bar y$. Let $G_j=\{\sum_iU_i^{(j)}\le E[\,\cdot\mid\mathcal H]+\lambda\}$; Hoeffding gives
$P(G_j^c\mid\mathcal H)\le e^{-2\lambda^2/n}=n^{-2}$.
*Induction:* on $G_1\cap\dots\cap G_j$, $y_k\le\bar y+\delta_k$ for $k\le j$. Indeed $y_j=\frac1{n+1}\big(\sum_if_{s_j^-}(\ell_i)+f_{s_j^-}(p_1)\big)$;
by O1 and the hypothesis, $f_{s_j^-}(\ell_i)\le U_i^{(j)}$ (leaves rung only before $s_1$ hold $0$); and $f(p_1)\le1$. So
$y_j\le\frac{n(\bar y+\delta_{j-1})+\lambda+1}{n+1}\le\bar y+\delta_j$.
*Good event* $\mathcal G$: every leaf of $S_1$ rings in $[0,T]$; $J(T)\le J^*$; $G_1,\dots,G_{J^*}$ hold. On $\mathcal G$, at time $T$
every leaf holds $0$ or some $y_k$ ($k\le J(T)$), the hub holds $y_{J(T)}$, the path is in $[0,\max_ky_k]$ (O2), so
$\operatorname{osc}f_T\le\bar y+\delta_{J^*}\le\frac15+\frac1n+11(\ln n)^{3/2}n^{-1/2}<\frac14$.
$P(\mathcal G^c)\le me^{-T}+P({\rm Poi}(3\ln n)\ge10\ln n)+J^*n^{-2}\le n^{-2}+n^{-5}+(10\ln n+1)n^{-2}\le12\ln n/n^2$. $\square$

*Proof of B(a).* $\{\tau>T\}\in\mathcal F_T$ and $\tau\le T+\tau\circ\theta_T$, so by the Markov property, Lemma B1 and Lemma B2,
$E\tau_2^{\rm cont}\le T+\frac{12\ln n}{n^2}\cdot64L^4(N-1)\le3\ln n+\frac{1536\ln n}{\sqrt n}$ ($L^4\le n^{1/2}$, $N-1\le2n$). Multiply by $N$. $\square$

### 2.2 The $p=3$ lower bound

**Lemma B3 (far end of the path; any $p$).** For $S>0$:
$P\big(\sup_{s\le S}f_s(p_L)>0.01\big)\le100\big[(e/4)^S+2e^{-L^2/(4S)}\big]$.

*Proof.* Comparison process $g$ on $p_1,\dots,p_L$: $g(p_0):\equiv1$, $g_0\equiv0$, updated at the rings of the path vertices by the
F4 rule (midpoint, or copy at $p_L$). (i) $f_s\le g_s$ on the path: induction over path rings; the rule is monotone in the
neighbour values and $f(h)\le1=g(p_0)$. (ii) $s\mapsto g_s$ is non-decreasing: $g_0$ is subharmonic ($g(v)\le Pg(v)$ on the path);
an update at $u$ sets $g(u)=Pg(u)\ge g(u)$ and preserves subharmonicity (at $u$ with equality, elsewhere because $g$ only
increased). So $\sup_{s\le S}g_s(p_L)=g_S(p_L)$. (iii) $u(s,v)=Eg_s(v)$ satisfies $u(s+\Delta,v)-u(s,v)=\Delta(Pu_s(v)-u_s(v))+O(\Delta^2)$
(values in $[0,1]$), i.e. the linear ODE $\partial_su=(P-I)u$ on the path with $u(\cdot,p_0)=1$, $u(0,\cdot)=0$. By uniqueness,
$u(s,p_L)=P_L(\sigma_0\le s)$ for the rate-1 walk on $\{0,\dots,L\}$ (from $j\in[1,L-1]$ to $j\pm1$ w.p. $\frac12$, from $L$ to $L-1$),
absorbed at $0$ — this hitting probability solves the same backward Kolmogorov system. (iv) Folding: $L-X_k=|W_k|$ with $W$ a simple
random walk on $\mathbb Z$ (until absorption). The number of jumps by time $S$ is ${\rm Poi}(S)$, and
$P({\rm Poi}(S)>2S)\le(e/4)^S$. On $\{\le2S\text{ jumps}\}$, absorption requires $\max_{k\le2S}|W_k|\ge L$, which has probability
$\le2e^{-L^2/(4S)}$ (exponential martingale and Doob: $P(\max_{k\le K}W_k\ge L)\le e^{-L^2/(2K)}$). Finally apply Markov's
inequality to $g_S(p_L)$ and use (i), (ii). $\square$

**Definitions for the hub.** $\lambda^*:=0.29$, $s_A:=\frac12\ln n$, $S:=L^2/40$. For $s\ge s_1$:
$k_1(s):=\#\{\ell\in S_1:\text{no ring in }[0,s)\}$ (leaves still at $1$) and
$Z(s):=\#\{\ell:\text{no ring in }(s_1,s)\}-k_1(s)$. These are the leaves that rang only before $s_1$ or are untouched members of
$S_0$; they hold $0$ by O1. $Z(\cdot)$ is non-increasing on $[s_1,\infty)$.

**Lemma B4 (hub stays high for $p=3$).** Let $\mathcal A$ be the intersection of:
(E1) $s_1\le0.1$;
(E2) for every $j$ with $s_j\le s_A$: $k_1(s_j)\ge0.92\,E[k_1(s_j)\mid\mathcal H]$ and $Z(s_j)\le1.08\,E[Z(s_j)\mid\mathcal H]$; and
$Z(s_A)\le1.08\,E[Z(s_A)\mid\mathcal H]$;
(E3) $J(s_A)\le3\ln n$;
(E4) $J(S)\le2S$.
Then for $n\ge n_0$, on $\mathcal A$: $f_s(h)\ge0.273$ for all $s\in[s_1,S]$, and some leaf has value $1$ for $s<s_1$.
Moreover $P(\mathcal A)\ge0.0951-o(1)$.

*Proof.* *Means.* Given $\mathcal H$ the leaves are independent; $k_1(s)\sim{\rm Bin}(m,e^{-s})$, and $Z(s)$ is a sum of independent
indicators with $E[Z(s)\mid\mathcal H]=e^{-(s-s_1)}\big[(n-m)+m(1-e^{-s_1})\big]=e^{-(s-s_1)}(n-me^{-s_1})$. Hence
$\dfrac{E[k_1(s)\mid\mathcal H]}{E[Z(s)\mid\mathcal H]}=\dfrac{\theta'}{1-\theta'}$, $\theta':=\frac mne^{-s_1}$, **independent of $s$**.
On (E1), $\theta'\ge0.2e^{-0.1}=0.18097$ and $\theta'/(1-\theta')\ge0.22096$.

*Phase A ($s_j\le s_A$): $y_j\ge\lambda^*$.* Induction on $j$. At $s_j$ the hub's neighbours are: $k_1(s_j)$ leaves at $1$; leaves that
rang in $(s_1,s_j)$, holding $y_i$, $1\le i<j$, which are $\ge\lambda^*$ by induction; $Z(s_j)$ leaves at $0$; and $p_1$ with value
$b\in[0,1]$. By F1 ($p=3$), $y_j\ge\lambda^*$ as soon as
$-k_1(1-\lambda^*)^2+0+Z\lambda^{*2}+\operatorname{sgn}(\lambda^*-b)(\lambda^*-b)^2\le0$, and the last term is $\le\lambda^{*2}$.
So it suffices that $k_1/(Z+1)\ge(\lambda^*/(1-\lambda^*))^2=(29/71)^2=0.1668$. On (E1)-(E2), using
$E[Z\mid\mathcal H]\ge e^{-s_A}(n-m)\ge0.79\sqrt n\ge100$,
$\frac{k_1}{Z+1}\ge\frac{0.92}{1.08+0.01}\cdot0.22096\ge0.186$.

*Phase B ($s_j>s_A$): geometric loss at most $\rho$ per ring.* Let $\mu_{j-1}=\min_{i<j}y_i$. At $s_j$ every neighbour value is $1$,
or a hub value $\ge\mu_{j-1}$, or $0$ (at most $Z(s_j)\le Z(s_A)$ leaves), or $b\ge0$. By F2 and F3,
$y_j\ge m_3\big(\mu_{j-1}^{(n-Z)},0^{(Z+1)}\big)=\mu_{j-1}/(1+\sqrt{(Z+1)/(n-Z)})\ge\rho\,\mu_{j-1}$, where
$\rho:=(1+\sqrt{(Z(s_A)+1)/(n-Z(s_A))})^{-1}$. On (E1)-(E2), $Z(s_A)\le1.08e^{0.1}\sqrt n\le1.2\sqrt n$, hence
$\rho\ge(1+1.2n^{-1/4})^{-1}\ge e^{-1.2n^{-1/4}}$ (for $n\ge130$).

*Conclusion.* For $s\in[s_1,S]$, $f_s(h)=y_{J(s)}\ge\lambda^*\rho^{J(S)}\ge0.29\exp(-1.2n^{-1/4}\cdot2S)\ge0.29e^{-0.06}\ge0.273$,
using (E4) and $2S=L^2/20\le n^{1/4}/20$. For $s<s_1$: $k_1(s)\ge k_1(s_1)>0$.
*Probability.* $P(E1)=1-e^{-0.1}\ge0.0951$. Given $\mathcal H$ on (E1), for $s\le s_A$: $E[k_1\mid\mathcal H]\ge mn^{-1/2}\ge0.2\sqrt n$ and
$E[Z\mid\mathcal H]\ge0.79\sqrt n$. Chernoff ($\eta=0.08$) plus a union bound over $j\le3\ln n$ and the time $s_A$ bounds the failure of
(E2) on (E1)∩(E3) by $(3\ln n+2)\,2e^{-0.00064\sqrt n}$. Also $P(E3^c)\le P({\rm Poi}(\frac12\ln n)>3\ln n)\le n^{-2.8}$ and
$P(E4^c)\le(e/4)^S\to0$. $\square$

*Proof of B(b).* Let $\mathcal B=\{\sup_{s\le S}f_s(p_L)\le0.01\}$. With $S=L^2/40$, Lemma B3 gives
$P(\mathcal B^c)\le100[(e/4)^{L^2/40}+2e^{-10}]\le0.0091+o(1)$. On $\mathcal A\cap\mathcal B$, for every $s\le S$:
$\max f_s\ge0.273$ (or $=1$ when $s<s_1$) and $\min f_s\le f_s(p_L)\le0.01$, so $\operatorname{osc}f_s\ge0.263>\frac14$ and
$\tau_3^{\rm cont}(\frac14)\ge S$. Since $P(\mathcal A\cap\mathcal B)\ge0.0951-0.0091-o(1)\ge0.085$, we get
$E\tau_3^{\rm cont}\ge0.085\,L^2/40\ge0.002L^2$; multiply by $N$. $\square$

*Remarks.* (1) The restriction $L\le n^{1/8}$ only serves the crude Phase-B estimate ($L^2\ll n^{1/4}$). The separation needs
$L^2\gg\ln n$. Heuristically the $p=3$ star part has effective inertia $\asymp\sqrt n$ against the path, versus $\asymp n$ for $p=2$, so
the mechanism should persist up to $L=o(\sqrt n)$. That is not needed and is not proved here. (2) All $p$-dependence sits at the hub
(F4). Only $\frac1{10}<\theta'$ (for $p=3$) and $\theta\le\frac15<\frac14$ (for $p=2$) matter; no linearity is used for $p=3$, only F1-F3.

---

## 3. Numerical sanity checks ([numerical], evidence only)

Code: `blind_code/sim.py` (exact discrete-time simulator; leaves stored by hub-epoch labels; $\ell^p$-centre by bisection),
`check_A.py`, `check_B.py`, `check_B_hub.py`; outputs in `blind_code/*.out`.

*(A), 400 runs per entry:*

| $n$ | case | $E\tau_2/(n+1)$ | $E\tau_{p_2}/((n+1)\ln n)$ | ratio |
|---|---|---|---|---|
| 100 | A1 / A2 | 0.96 | 0.68 / 0.73 | 3.3 / 3.5 |
| 1600 | A1 / A2 | 1.04 | 0.65 / 0.69 | 4.6 / 4.9 |
| 25600 | A1 / A2 | 0.91 | 0.60 / 0.64 | 6.7 / 7.1 |

(A1: $\varepsilon=\frac14$, $p_2=1+\ln n$; A2: $\varepsilon=\frac1{2\sqrt n}$, $p_2=3$.) The ratio grows like $\approx0.65\ln n$, as predicted.

*(B), $\theta=\frac15$, $\varepsilon=\frac14$, 100 runs per entry, $\tau$ resolved to $N/100$ steps:* for $n=8000$,
$E\tau_2/N=8.0$ for all $L\in\{0,4,8,16,32\}$ (the coupon-collector value $\ln(n/5)+0.58$), while $E\tau_3/N=8.9,9.0,14.0,36.9,103.9$
(ratio $1.1,1.1,1.7,4.6,13.0$), i.e. $E\tau_3/N\approx0.1L^2$. The same picture holds at $n=2000$. Hub diagnostic ($n=32000$,
$L=24$, $S=14.4$): on runs with $s_1\le0.1$, the minimum hub value up to $S$ was $\ge0.312$ (Lemma B4 claims $\ge0.273$), and the
far end stayed $\le1.3\cdot10^{-7}$. These are consistent with Lemmas B2-B4 but are not used in the proofs.

---

## Phase 2 — comparison with `constructor_A.md` (read only after Phase 1 above was written)

Version audited: `constructor_A.md` as found on 2026-12-06, including the coordinator's "Post-audit fix F1" (monotone majorants in
§3.5). Level 1. Constants re-computed independently in `blind_code/recheck_constructorA_constants.py`.

### Theorem A (star): **VALID**

*Agreement.* Same graph, same initial profile, same mechanism. The hub's first value $v_1(n,p)=\alpha_p(n)$ exceeds $\varepsilon$ for
$p_2$ but not for $p=2$. Two leaf groups (one $\ge v_1$, one $=0$) are frozen and must each be fully refreshed. The constructor also
requires $c\ge1/\ln3$ in version (i), as I found independently. The $p=2$ upper bound is the same argument as my Theorem A(b): after
$K$ hub updates while $\ell$ is untouched, every other value is $\le K/n$; this is combined with an energy-based restart. The
constructor uses $\mathcal E_2(f_{\sigma_\ell})\le\mathcal E_2(f_0)=1$, which is sharper than my $\mathcal E\le n$.

*Differences (both valid).* The constructor freezes the groups at $\sigma_\ell$ (the first update of $\ell$), taking
$H=\{\text{leaves updated in }(\sigma_o,\sigma_\ell)\}\cup\{\ell\}$. This works because every hub value on $[\sigma_o,\sigma_\ell)$ is
$\ge v_1$, as the hub always sees $\ell=1$ (Lemma 2.5(c), monotonicity). I froze at the second hub update $h_2$, where the copied
value is exactly $\alpha_p$. The constructor also gets the sharper constant
$\liminf E\tau_{p_2}/(N\ln n)\ge\frac12$ (Lemma 2.9 bounds the conditional expectation via $|H||Z|/n$), against my $0.05$.

*Line-by-line check.* Lemma 2.1(a)-(g); Lemma 2.3 and Prop. 2.4 (energy decay with factor $q=1-1/N$, and
$\operatorname{osc}\le2\mathcal E_p^{1/p}$). Lemma 2.5, including the upper bound $c_j\le1-(1-v_1)^j$ by induction using
$M_p(1,c^{n-1})=c+(1-c)v_1$. Prop. 2.6. Lemma 2.7. Lemma 2.8 ($\operatorname{Var}X\le EX$ since $(1-2/N)^j\le q^{2j}$).
Lemma 2.9: the truncation at $J_0=\lfloor n\ln m\rfloor$ keeps only non-negative terms, and
$\sum_{j\le J_0}e^{j/n}\le n(me^{1/n}-1)$. Lemma 2.10: $\Lambda$ and $(Y_j)$ are dependent, but only a union bound is used, so this is
correct; the Chebyshev tails are correct. Prop. 2.11: re-derived $\Pi\ge0.6-102/(n-1)$, and at $n=1000$ the bound is $723.7\ge0.1N\ln n=691.5$.
The numerics match mine ($E\tau_{p_2}/(N\ln n)\approx0.6$, $E\tau_2/N\approx1$). Remarks 2.12 and 2.15 are also correct. **No gap found.**

### Theorem B (fixed $(2,3,\frac14)$, broom): **VALID** (as amended by fix F1)

*Agreement.* Same family: a star with a fixed fraction of $1$-leaves ($0.22$ there, $\frac15$ here) and a path hanging from the
hub; hub and path start at $0$. Same mechanism: the $p$-mean "lock" at the proportion of ones, below $\frac14$ for $p=2$ and above
for $p=3$, while the far end of the path stays near $0$. Same tools: comparison with the hub frozen at $1$ plus a walk estimate for
the far end (their B.7, my B3), and an event of constant probability that the first hub update comes early (their $\mathcal A$, my E1).

*Differences.* My Phase 1 proves the weaker rate $E\tau_3/E\tau_2\ge c\,n^{1/4}/\ln n$ with $L=\lfloor n^{1/8}\rfloor$. My lock phase
is time-based (Chernoff at each hub ring up to $\frac12\ln n$), followed by a crude loss factor $(1+1.2n^{-1/4})^{-1}$ per ring. The
constructor gets $\sqrt n/\ln n$ with $L=\lceil\sqrt n\rceil$. It keeps the lock until only $K^*=15540$ originals remain (suffix
lemma B.4 on the uniform first-refresh order $\pi$). It then bounds the number of hub updates in the tail by an exponential moment
(race lemma B.5), and pays only $(1+n^{-1/2})^{-1}$ per update afterwards. It checks $\operatorname{osc}$ at the single time $T$ and
uses its monotonicity. Both routes are correct, and my reconstruction independently confirms the qualitative claim
($\sup$ ratio $=\infty$ at fixed $(2,3,\frac14)$).

*Line-by-line check.* B.1, B.2.
B.3: $\pi$ is uniform and independent of $\mathcal F_{s_1}$ by exchangeability of the post-$s_1$ i.i.d. sequence.
B.4: Hoeffding 1963, Thm 4 (sampling without replacement) gives the hypergeometric tails, plus a union bound over $K\ge K^*$.
B.5: $G_K$ is geometric with $P(G_K\ge j)=(K+1)^{-j}$, independent over $K$; $Ee^{G_K/2}=K/(K+1-e^{1/2})$; and $g$ is decreasing.
B.6: $g^\top\mathcal N^2g\ge\lambda_1g^\top\mathcal Ng$, and $\lambda_1\ge2/(\mathrm{vol}\cdot\mathrm{Diam})$ via the variance identity and
Cauchy–Schwarz on geodesics.
B.7: lazy absorbed walk, folding, reflection plus Hoeffding.
B.8: the recursion $y_j\le(K_1+(n+1-K)Y^*_{j-1})/(n+1)$, with $\le j_2-1$ increments of $K_2^*/(n+1)$; and
$ET_1=Es_1+NH_n\le N(\ln n+2)$.
B.9: $\phi(a)=\gamma((1-a)^2+a^2)$ follows from the defining equation of $a$; $K_3^*\gamma/2\ge\frac14$; tail factor $\beta$, post-$T_1$
factor $\beta_0$.
Recomputed at $n=4\cdot10^{10}$: $a=0.293351$, $a_T=0.260193>0.26$, $P((\mathcal R^-)^c)\le0.0049881$, $P(J\ge32)\le0.0037311$,
$P_3=0.0763434$, $E\tau_3/(N\sqrt n)\ge0.00382$, $B=0.24098\le\frac14$. All agree with the file. **No gap found.**

*Non-blocking remarks.*
(1) In B.9(1), $\mathcal A$ is not $\mathcal F_{s_1}$-measurable, since $X'$ counts steps up to $0.1N$, possibly after $s_1$. This is
harmless: only a union bound is used, and B.4/B.5 hold conditionally on every $\mathcal F_{s_1}$, hence unconditionally. Worth one
sentence.
(2) The value $0.0037311$ bounds $P(J\ge32)$ and is used for $P(J>32)$. That is conservative; the sharper exponent $0.785$ would give
$\le4\cdot10^{-4}$.
(3) The (C3a) margin at $n_0=4\cdot10^{10}$ is thin ($1.9\cdot10^{-4}$) but correct, and the majorant
$a\exp(-32\sqrt{K_3^*/(n-K_3^*)}-0.1)$ is increasing in $n$.
(4) §3.6 (ratio $\asymp n/\ln n$) and §3.7 (all fixed $p_1<p_2$, $\varepsilon<\frac12$) are correctly tagged
[numerical]/[sketch]; they were not audited here.

### Verdict summary (level 1)

| Theorem | Verdict | Basis |
|---|---|---|
| A (star; $p_2=1+c\ln n$, $c\ge1/\ln3$, $\varepsilon=\frac14$; or $p_2=3$, $\varepsilon=\frac1{2\sqrt n}$) | **VALID** | independent reconstruction (same mechanism, different freezing time) + line-by-line check |
| B (fixed $(2,3,\frac14)$; star + path, fixed fraction of ones) | **VALID** (with F1) | independent reconstruction on the same family (rate $n^{1/4}/\ln n$) + line-by-line check of the constructor's $\sqrt n/\ln n$ proof |
