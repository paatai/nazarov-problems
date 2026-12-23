Curated by Paata Ivanisvili

# Blind reconstruction A2 of `targets/reflectionless-square-function`, part 2, level 1

Statements file: `blind_statements_A2.md`, md5 `da8c18580e30a138db6b29bd641a7def`. For the definitions of nice, reflectionless, $K_s$, $\theta_\mu$ and (P) it refers to `blind_statements_A.md` (md5 `372dd10820dda346bbd44a9047553cc9`). I opened only these two files of the folder. Tuesday 22 December 2026, start 04:49 PT. I opened no hints file. The facts (F1)–(F7) are used exactly as they are stated in Section 2 of the statements file; they are under a separate audit, and I did not check them.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem A2.1, inequality for $\delta_\nu$ | **VALID**, complete proof from (F1), (F3), (F4), (F6) | Section 3 |
| Theorem A2.1, $\delta_\mu(x,r)\to0$ for $\mu$-a.e. $x$ | **VALID**, complete proof | 3.4 |
| Theorem A2.2 | **VALID**, complete proof from (F1)–(F3), (F5)–(F7) | Section 2 |

No correction of the statements is necessary. The constant $C(d,s)$ in Theorem A2.1 comes from a compactness argument, so it is not explicit. Theorem A2.2 does not use Theorem A2.1.

**Main ideas.** At the critical exponent $\kappa_c=2(k-s)$ the weight $r^{-\kappa_c}$ turns $r^{-s}$ into $r^{-k}$, and the square functions become scale invariant for $k$-dimensional measures. *Both theorems:* the bounds of $J(\kappa,\varepsilon,R)$ stay uniform as $\kappa\uparrow\kappa_c$, because by the Cauchy–Schwarz inequality only $h_{\kappa'}$ with one fixed $\kappa'<\kappa_c$ enters. So the critical square function is bounded. *Theorem A2.2:* for the growth exponent $g=2k/3$ this bound does not depend on $R$. So the critical square function of $\mu$ is finite on the whole space. If $\limsup R^{-g}\mu(B(0,R))>0$, then at arbitrarily large distance from $0$ there is a set of points whose density must drop by a fixed factor, and each such set costs a fixed amount; so the limit is $0$. Then the square function is $0$, and (F6) applies. *Theorem A2.1:* a one-scale estimate $\delta^2\le C\,(\text{square functions})+\eta\,(\text{averages of }\delta^2)$, proved by compactness and linearization at a flat measure, and absorption of the last term.

---

## 1. Conventions; the critical square function

$C$ denotes constants that depend only on $d,s$ (and $k,\kappa_c,M$, which are functions of $s$); other dependences are written. $\sigma_V=H^k|_V$ for a $k$-plane $V$. Recall $s+\frac{\kappa_c}2=k$ and $\kappa_c\in(0,2)$.

**1.1. Admissible functions.** $\psi$ is *admissible* if $\psi(u)=\varphi(|u|)Y(u/|u|)$, $\varphi\in C_c^\infty(0,\infty)$, $\int_0^\infty\varphi(t)t^{k-1}dt=0$, $Y$ a real spherical harmonic. This is the moment condition of the statements for $\kappa=\kappa_c$. For a measure $\nu$
$$r^{-\kappa_c}|V^\psi_r\nu(x)|^2=r^{-2k}\Big|\int\psi\big(\tfrac{y-x}r\big)d\nu(y)\Big|^2=\Big|\int\psi\,d\nu^{x,r}\Big|^2 .\tag{1.1}$$
**1.2. The number $\kappa'$.** We fix $\kappa'=\kappa'(s)$ with $\max(0,2\kappa_c-2)<\kappa'<\kappa_c$; this is possible since $\kappa_c<2$. For $\kappa\in[\kappa',\kappa_c]$ let $b=2-2\kappa+\kappa'$. Then
$$0<b_0:=2-2\kappa_c+\kappa'\le b\le2-\kappa'<2 .\tag{1.2}$$
**1.3. Passage to the critical exponent.** *Let $\mu$ be a 1-nice reflectionless measure, $R>0$, $\nu=\chi_R\mu$, and suppose that $|J(\kappa,\varepsilon,R)|\le\mathcal J$ for all $\kappa\in[\kappa',\kappa_c)$, $0<\varepsilon\le R$. Then for every finite set $\Psi$ of admissible functions*
$$\sum_{\psi\in\Psi}\iint_0^\infty\Big|\int\psi\,d\nu^{x,r}\Big|^2\frac{dr}r\,d\nu(x)\le C_\Psi\,\mathcal J,\qquad C_\Psi=C(d,s,\Psi).\tag{1.3}$$
*(If $\mathcal J$ is allowed to depend on $\kappa$, the right-hand side is $C_\Psi\liminf_{\kappa\uparrow\kappa_c}\mathcal J(\kappa)$.)*

*Proof.* Fix $\varphi_0\in C_c^\infty(0,\infty)$, $\varphi_0\ge0$, $\varphi_0\ne0$. For $\psi=\varphi Y\in\Psi$ let $\varphi_\kappa=\varphi-\varphi_0\int\varphi t^{s+\kappa/2-1}dt\big/\int\varphi_0t^{s+\kappa/2-1}dt$ and $\psi_\kappa=\varphi_\kappa Y$. The functions $\psi_\kappa$ satisfy the moment condition for $\kappa$, depend continuously on $\kappa\in[\kappa',\kappa_c]$ in every $C^j$, have supports in a fixed compact subset of $\mathbb R^d\setminus\{0\}$, and $\psi_{\kappa_c}=\psi$. By (F3) $\sum_\psi\iint|V_r^{\psi_\kappa}\nu(x)|^2r^{-\kappa}\frac{dr}rd\nu(x)\le C_\Psi\mathcal J$ for $\kappa'\le\kappa<\kappa_c$. For fixed $x,r$, $V_r^{\psi_\kappa}\nu(x)\to V_r^\psi\nu(x)$ as $\kappa\uparrow\kappa_c$, since $\nu$ is finite. Use Fatou's lemma and (1.1). $\square$

**1.4. Scaling.** For $T>0$ let $\mu_T(F)=T^{-s}\mu(TF)$. If $\mu$ is a 1-nice reflectionless measure, so is $\mu_T$ ($K_s$ is homogeneous). $\theta_{\mu_T}(x,r)=\theta_\mu(Tx,Tr)$, $\chi_\varrho\mu_T=(\chi_{T\varrho}\mu)_T$, and therefore, with the obvious notation,
$$h_\kappa^{\mu_T}(\varrho)=T^{\kappa-s}h_\kappa^\mu(T\varrho),\qquad(\nu_T)^{x,r}=T^{k-s}\,\nu^{Tx,Tr}.\tag{1.4}$$

---

## 2. Theorem A2.2

### 2.1 Reductions
Let $\mu$ be nice and reflectionless with $\limsup_{R\to\infty}R^{-g}\mu(B(0,R))<\infty$, $g=\frac{2k}3$. If $k=2$ and $s\le\frac43$, then $\mu=0$ by (F7). In the remaining cases $g<s$: for $k=2$ because $s>\frac43$, and for $k\ge3$ because $\frac{2k}3\le k-1<s$. The definition of reflectionless measures is homogeneous in $\mu$, so we may divide $\mu$ by a constant and assume that $\mu$ is 1-nice. Let
$$\Lambda(T)=\sup_{t\ge T}t^{-g}\mu(B(0,t))\quad(T>0),\qquad\Lambda_0=\lim_{T\to\infty}\Lambda(T)=\limsup_{t\to\infty}t^{-g}\mu(B(0,t)).$$
$\Lambda(T)<\infty$ for every $T>0$. For $T>0$ and $t\ge1$, $\mu_T(B(0,t))=T^{-s}\mu(B(0,Tt))\le C_1t^g$ with
$$C_1=\Lambda(T)\,T^{g-s}.\tag{2.1}$$
We shall use several times that $3g-2s=2k-2s=\kappa_c$.

### 2.2 Growth of $h_\kappa$ below the critical exponent
**(2.2)** *Let $\widetilde\mu$ be a 1-nice reflectionless measure with $\widetilde\mu(B(0,t))\le C_1t^g$ for $t\ge1$. For $0<\kappa<\kappa_c$ and $\varrho\ge1$: $\ h_\kappa^{\widetilde\mu}(\varrho)\le C(d,s,\kappa)\,C_1^3\,\varrho^{\kappa_c-\kappa}$.*

*Proof.* Let $a(\varrho)=\varrho^{-(\kappa_c-\kappa)}h_\kappa^{\widetilde\mu}(\varrho)$. By (F2), as $3g-2s-\kappa=\kappa_c-\kappa$, $a(\varrho)\le C\{\eta^24^{\kappa_c-\kappa}a(4\varrho)+C_1^3\eta^{-2s}\}$ for $\varrho\ge1$, $\eta\in(0,1]$. Choose $\eta=\eta(d,s,\kappa)$ so small that $C\eta^24^{\kappa_c-\kappa}\le q:=4^{-s-1}$. Iteration gives $a(\varrho)\le q^na(4^n\varrho)+\frac{C\,C_1^3\eta^{-2s}}{1-q}$. By (F1) and because $\widetilde\mu$ is 1-nice, $a(4^n\varrho)\le C(4^n\varrho)^{-\kappa_c}(2\cdot4^n\varrho)^s\le C_\varrho4^{ns}$. So $q^na(4^n\varrho)\to0$. $\square$

### 2.3 Uniform bound for $J$
**(2.3)** *Let $\widetilde\mu$ be as in (2.2). Then $|J^{\widetilde\mu}(\kappa,\varepsilon,1)|\le C\,C_1^3$ for $\kappa'\le\kappa<\kappa_c$, $0<\varepsilon\le1$, with $C=C(d,s)$.*

*Proof.* Let $\widetilde\nu=\chi_1\widetilde\mu$ and $\lambda=\chi_{102}\widetilde\mu$. For $x\in B(0,2)$ and $0<t\le100$ we have $B(x,t)\subset B(0,102)$, so $\theta_{\widetilde\mu}(x,t)=\theta_\lambda(x,t)$. For $t\ge100$, $\theta_{\widetilde\mu}(x,t)\le t^{-s}\widetilde\mu(B(0,2t))\le CC_1t^{g-s}$, and $g<s$. So for $x\in\operatorname{supp}\widetilde\nu$ and $0<r\le16$ the function $N_1$ of (F5) satisfies
$$N_1(x,r)\le\int_{r/4}^{100}\theta_\lambda(x,t)\frac{dt}t+\frac1r\int_0^{6r}\theta_\lambda(x,t)\,dt+CC_1 .$$
By (F5) with $R=1$ and the Cauchy–Schwarz inequality, with $r^{1-\kappa}=r^{-\kappa'/2}\cdot r^{b/2}$,
$$|J^{\widetilde\mu}(\kappa,\varepsilon,1)|\le C\Big(\iint\theta_{\widetilde\nu}^2r^{-\kappa'}\frac{dr}rd\widetilde\nu\Big)^{1/2}\Big(\int\int_0^{16}r^b\,N_1(x,r)^2\frac{dr}r\,d\widetilde\nu(x)\Big)^{1/2}.$$
The first factor is $h_{\kappa'}^{\widetilde\mu}(1)^{1/2}\le(CC_1^3)^{1/2}$ by (2.2). By (1.2) and Hardy's inequalities (the first one needs $b\ge b_0>0$, the second one $b\le2-\kappa'<2$)
$$\int_0^{16}r^b\Big(\int_{r/4}^{100}\theta_\lambda\frac{dt}t\Big)^2\frac{dr}r+\int_0^{16}r^b\Big(\frac1r\int_0^{6r}\theta_\lambda dt\Big)^2\frac{dr}r\le C\int_0^{100}t^b\theta_\lambda(x,t)^2\frac{dt}t\le C\int_0^{100}t^{-\kappa'}\theta_\lambda(x,t)^2\frac{dt}t .$$
As $\widetilde\nu\le\lambda$ and $\widetilde\nu(\mathbb R^d)\le\widetilde\mu(B(0,2))\le CC_1$, the second factor is at most $\big(C\,h_{\kappa'}^{\widetilde\mu}(102)+CC_1^2\cdot C_1\big)^{1/2}\le(CC_1^3)^{1/2}$, again by (2.2). $\square$

### 2.4 The critical square function of $\mu$ is finite
**(2.4)** *For every finite set $\Psi$ of admissible functions*
$$\sum_{\psi\in\Psi}\int_{\mathbb R^d}\int_0^\infty\Big|\int\psi\,d\mu^{x,r}\Big|^2\frac{dr}r\,d\mu(x)\le C_\Psi\Lambda_0^3<\infty .$$
*Proof.* Let $R>0$. Apply (2.3) and (1.3) to $\widetilde\mu=\mu_R$ with the radius $1$, where $C_1=\Lambda(R)R^{g-s}$ by (2.1). With $\nu=\chi_R\mu$ we have $\chi_1\mu_R=\nu_R$, and by (1.4)
$$R^{2(k-s)-s}\sum_\psi\iint\Big|\int\psi\,d\nu^{x,r}\Big|^2\frac{dr}rd\nu(x)=\sum_\psi\iint\Big|\int\psi\,d(\nu_R)^{x,r}\Big|^2\frac{dr}rd\nu_R(x)\le C_\Psi\Lambda(R)^3R^{3g-3s}.$$
As $3g=2k$, the sum for $\nu=\chi_R\mu$ is at most $C_\Psi\Lambda(R)^3$. Let $R\to\infty$. For fixed $x,r$ we have $\int\psi\,d(\chi_R\mu)^{x,r}=\int\psi\,d\mu^{x,r}$ and $\chi_R(x)=1$ for large $R$. Use Fatou's lemma. $\square$

### 2.5 $\Lambda_0=0$
Suppose $\Lambda_0>0$. Let $\Omega\in C_c^\infty((\frac12,4))$, $0\le\Omega\le1$, $\Omega=1$ on $[1,2]$, and $\widetilde D(x,r)=\int\Omega(|y|)\,d\mu^{x,r}(y)=r^{-k}\int\Omega(|z-x|/r)\,d\mu(z)$. Then
$$-r\,\partial_r\widetilde D(x,r)=\int\psi_0\,d\mu^{x,r},\qquad\psi_0(u)=k\,\Omega(|u|)+|u|\,\Omega'(|u|).$$
$\psi_0$ is admissible with $Y=1$, because $\int_0^\infty(k\Omega+t\Omega')t^{k-1}dt=\int_0^\infty(t^k\Omega)'dt=0$. Let $\omega$ be the measure $|\int\psi_0d\mu^{x,r}|^2\frac{dr}rd\mu(x)$ on $\mathbb R^d\times(0,\infty)$. It is finite by (2.4).

Let $R_0>0$ be arbitrary. There are arbitrarily large $R$ with $\mu(B(0,R))\ge\frac{\Lambda_0}2R^g$, and for large $R$ of this kind $\mu(B(0,R)\setminus B(0,R_0))\ge\frac{\Lambda_0}4R^g$. Cover $B(0,R)$ by $C(d)$ balls of radius $\frac R2$. For one of these balls, $B'$, the set $E=B'\cap B(0,R)\setminus B(0,R_0)$ has $\mu(E)\ge c_2R^g$, $c_2=c(d)\Lambda_0$. Let $x\in E$.

*Lower bound at one scale.* $B(x,R)\supset B'$, so $\mu(B(x,R))\ge c_2R^g$. As $\mu(\{x\})=0$, there is $i\ge1$ with $\mu\big(B(x,2^{1-i}R)\setminus B(x,2^{-i}R)\big)\ge2^{-i}c_2R^g$. Hence $\widetilde D(x,2^{-i}R)\ge(2^{-i}R)^{-k}2^{-i}c_2R^g=2^{i(k-1)}c_2R^{g-k}$.

*Upper bound at large scales.* For $r\ge R$, $\widetilde D(x,r)\le r^{-k}\mu(B(0,4r+R))\le C\Lambda(1)\,r^{g-k}$ if $R\ge1$. As $g<k$, there is $j\in\mathbb N$, depending only on $d,s,\Lambda(1),\Lambda_0$, with $\widetilde D(x,2^jR)\le\frac12c_2R^{g-k}$.

So $\widetilde D(x,\cdot)$ changes by at least $\frac12\,2^{i(k-1)}c_2R^{g-k}$ between $2^{-i}R$ and $2^jR$. By the Cauchy–Schwarz inequality
$$\int_0^\infty\Big|\int\psi_0\,d\mu^{x,r}\Big|^2\frac{dr}r\ge\frac{2^{2i(k-1)}c_2^2R^{2(g-k)}}{4(i+j)\log2}\ge c_3R^{2(g-k)},$$
with $c_3>0$ independent of $i,x,R,R_0$ (recall $k\ge2$). Integrate over $E$: $\ \omega(E\times(0,\infty))\ge c_3R^{2(g-k)}c_2R^g=c_2c_3$, because $3g=2k$. As $E\cap B(0,R_0)=\emptyset$, $\omega(\{|x|\ge R_0\}\times(0,\infty))\ge c_2c_3$ for every $R_0$. This is impossible for a finite measure $\omega$. So $\Lambda_0=0$.

### 2.6 End of the proof
By (2.4) with $\Lambda_0=0$, for every admissible $\psi$ the function $(x,r)\mapsto\int\psi\,d\mu^{x,r}$ vanishes almost everywhere for $\mu\otimes\frac{dr}r$. It is continuous, so it vanishes for all $x\in\operatorname{supp}\mu$, $r>0$. This is the hypothesis of (F6) with $\sigma=k$. If $\mu\ne0$, then $\mu$ is a multiple of a point mass, which is not nice, or $\mu=cH^k|_V$ with a $k$-plane $V$ and $c>0$. In the second case $R^{-2k/3}\mu(B(0,R))\to\infty$, against the hypothesis. So $\mu=0$. $\square$

---

## 3. Theorem A2.1

### 3.1 Bound of the critical square function
Let $\mu,R,\nu=\chi_R\mu$ be as in the theorem and $m=\nu(\mathbb R^d)\le\mu(B(0,2R))$.

**(3.1)** *For every finite set $\Psi$ of admissible functions $\ \sum_{\psi\in\Psi}\iint_0^\infty\big|\int\psi\,d\nu^{x,r}\big|^2\frac{dr}rd\nu(x)\le C_\Psi\,m\,R^{-\kappa_c}$.*

*Proof.* Let $\kappa'\le\kappa<\kappa_c$, $b=2-2\kappa+\kappa'\ge b_0>0$. By (F4), the Cauchy–Schwarz inequality with $r^{1-\kappa}=r^{-\kappa'/2}r^{b/2}$, and (F1) for the one exponent $\kappa'$,
$$|J(\kappa,\varepsilon,R)|\le\frac CR\,h_{\kappa'}(R)^{1/2}\Big(m\int_0^{16R}r^b\big(1+\log^+\tfrac Rr\big)^2\frac{dr}r\Big)^{1/2}\le\frac CR\,(mR^{-\kappa'})^{1/2}(mR^b)^{1/2}=C\,m\,R^{-\kappa},$$
with $C=C(d,s)$, uniformly in $\kappa$ and $\varepsilon$. Use 1.3. $\square$

### 3.2 An averaging operator
Let $\tau=\min\{\frac14,\kappa_c\}$ and $w(u)=\min\{u,\frac1u\}^\tau$. For a finite measure $\nu$ and a Borel function $F\ge0$ on $\operatorname{supp}\nu\times(0,\infty)$ let
$$\mathfrak MF(x,r)=\int_0^\infty w\big(\tfrac tr\big)\Big[F(x,t)+\sum_{p\ge0}2^{-\tau p}\,\frac1{\nu(B(x,2^pr))}\int_{B(x,2^pr)}F(y,t)\,d\nu(y)\Big]\frac{dt}t,\qquad x\in\operatorname{supp}\nu .$$
**(3.2)** *Let $\varepsilon>0$ and $W_\varepsilon(r)=\min\{\frac r\varepsilon,1\}^{\tau/2}$. Then $\iint\mathfrak MF(x,r)W_\varepsilon(r)\frac{dr}rd\nu(x)\le C_1\iint F(x,r)W_\varepsilon(r)\frac{dr}rd\nu(x)$ with $C_1=C_1(d,s)$.*

*Proof.* We have $W_\varepsilon(r)\le\max\{\frac rt,1\}^{\tau/2}W_\varepsilon(t)$. So $\int_0^\infty w(\frac tr)W_\varepsilon(r)\frac{dr}r\le\frac3\tau W_\varepsilon(t)$. Moreover, for $\varrho>0$ and $G\ge0$,
$$\int\frac1{\nu(B(x,\varrho))}\int_{B(x,\varrho)}G\,d\nu\,d\nu(x)=\int G(y)\int_{B(y,\varrho)}\frac{d\nu(x)}{\nu(B(x,\varrho))}\,d\nu(y)\le C(d)\int G\,d\nu :$$
cover $B(y,\varrho)$ by $C(d)$ balls $B_i$ of radius $\frac\varrho2$; for $x\in B_i$, $\nu(B(x,\varrho))\ge\nu(B_i)$. Use this for fixed $p,r,t$, then integrate over $r$, sum over $p$ and integrate over $t$. $\square$

### 3.3 Properties of $\delta$
Let $\|f\|=\sup\{(1+|y|)^M|\partial^\alpha f(y)|:y\in\mathbb R^d,|\alpha|\le2\}$, so $\mathcal F_k=\{\|f\|\le1\}$ and $|\int f\,dT|\le\|f\|\,\|T\|_*$. For $|a|\le1$ and $\frac12\le q\le2$ the norms of $f(\cdot-a)$ and $f(q\,\cdot)$ are at most $C\|f\|$. In this section $\lambda$ denotes a measure with $N_\lambda(y,t)<\infty$. We use
$$(\lambda^{x,r})^{y,t}=\lambda^{x+ry,\,rt},\qquad\delta_{a\lambda}=a\,\delta_\lambda,\quad N_{a\lambda}=a\,N_\lambda\quad(a>0).\tag{3.3}$$
Constants $C,c$ depend now only on $d,k$ (and $\tau$). Let $\omega(u)=(1+|u|^2)^{-M/2}$, $N^\omega_\lambda(y,t)=\int\omega\,d\lambda^{y,t}$ and $a_0=\int_{\mathbb R^k}\omega$. Then $N_\lambda\le N_\lambda^\omega\le CN_\lambda$.

**Lemma 3.1.** (a) $\delta_\lambda(y,t)^2\le2N_\lambda(y,t)^2$. (b) $\delta_\lambda(y,t)\le C\,\delta_\lambda(y,qt)$ for $1\le q\le2$. (c) The infimum in the definition of $\delta_\lambda(y,t)$ is attained at some $c=c(y,t)$, $L=L(y,t)$. (d) $|N^\omega_\lambda(y,t)-a_0c(y,t)|\le C\delta_\lambda(y,t)$ and $|N^\omega_\lambda(y,2t)-N^\omega_\lambda(y,t)|\le C\delta_\lambda(y,2t)$.

*Proof.* (a) Take $c=0$. (b) Let $\lambda_1=\lambda^{y,qt}$. Then $\int f\,d\lambda^{y,t}=q^k\int f(qu)\,d\lambda_1(u)$, and the same formula holds for $\sigma_L$ instead of $\lambda^{y,t}$ and $\lambda_1$. As $(1+q|u|)^{-1}\le(1+|u|)^{-1}$, each of the three quantities $\|\lambda^{y,t}-c\sigma_L\|_*$, $N_\lambda(y,t)$, $\int|u''|^2(1+|u|)^{-M-2}d\lambda^{y,t}$ is at most $C$ times the same quantity for $\lambda_1$. (c) $\|\lambda^{y,t}-c\sigma_L\|_*\ge c\,a_0/C-CN_\lambda(y,t)$, so $c$ can be restricted to a bounded interval, and the functional is continuous in $(c,L)$. (d) $\|\omega\|\le C$ and $\int\omega\,d\sigma_L=a_0$; this gives the first inequality. With $c,L$ for $(y,2t)$, $N^\omega_\lambda(y,t)=2^k\int\omega(2u)\,d\lambda^{y,2t}(u)=c\,2^k\int_L\omega(2u)\,d\sigma_L+O(\delta_\lambda(y,2t))=ca_0+O(\delta_\lambda(y,2t))$. $\square$

For linear subspaces let $|L-L'|$ be the norm of the difference of the orthogonal projections.

**Lemma 3.2.** Let $0<c_0<c_1<\infty$. There are $\kappa_0>0$ and $C$, depending on $c_0,c_1,d,k$, such that the following holds for $c\in[c_0,c_1]$, a linear $k$-dimensional $L$ and $c'\ge0$. (a) If $L'$ is linear, $a\perp L$, $|a|\le1$, then $\|c\,\sigma_{a+L}-c'\sigma_{L'}\|_*\ge\kappa_0(|c-c'|+|L-L'|+|a|)$. (b) If $c'\le c_1$, then $\|c\,\sigma_L-c'\sigma_{L'}\|_*\le C(|c-c'|+|L-L'|)$.

*Proof.* (b) is clear from $\|f\|\le1$: rotate $L$ to $L'$. (a) If it is false, there are sequences for which the quotient of the two sides tends to $0$. Testing with $\omega$ shows that $c'$ is bounded. So for a subsequence all parameters converge, and in the limit $c\sigma_{a+L}=c'\sigma_{L'}$, that is, $c=c'$, $L=L'$, $a=0$. Rotate so that $L'=\mathbb R^k\times\{0\}$ for all members of the sequence. Then $a+L=\{v+a_1+Bv:v\in L'\}$ with $a_1\in L'^\perp$ and a linear $B:L'\to L'^\perp$, and $|a_1|+|B|$ tends to $0$ and is comparable to $|a|+|L-L'|$. Let $\omega_1(u)=(1+|u|^2)^{-M/2-2}$ and let $e\in L'$, $n\in L'^\perp$ be unit vectors. Testing with $\omega$, $u_n\omega_1$, $u_nu_e\omega_1$ (all of norm $\le C$) gives, up to errors $O((|a_1|+|B|)^2)$, the numbers $(c-c')a_0$, $c\,(a_1\cdot n)\int_{L'}\omega_1$, $c\,(Be\cdot n)\int_{L'}v_e^2\,\omega_1$. So the left-hand side is at least $c_2(|c-c'|+|a_1|+|B|)-C(|a_1|+|B|)^2$, a contradiction. $\square$

### 3.4 The one-scale estimate, and the proof of Theorem A2.1
Let $\mathcal D$ be a countable set of functions $\varphi\in C_c^\infty(0,\infty)$ with $\int\varphi t^{k-1}dt=0$ such that every function of this kind, with support in $[\alpha,\beta]$, is a limit in $C^3$ of functions in $\mathcal D$ with supports in $[\frac\alpha2,2\beta]$. Let $(\varphi_j,l_j)_{j\ge1}$ be an enumeration of $\mathcal D\times\{0,1,2,\dots\}$, $(Y_{lm})_m$ an orthonormal basis of the spherical harmonics of degree $l$, and
$$|E^{(j)}_\nu(y,t)|^2=\sum_m\Big|\int\varphi_j(|u|)Y_{l_jm}(\tfrac u{|u|})\,d\nu^{y,t}(u)\Big|^2 .$$
This does not depend on the choice of the basis. So $|E^{(j)}|$, $\delta$, $N$ and $\mathfrak M$ are compatible with rotations.

**Proposition 3.3.** *For every $\eta\in(0,1]$ there are $j_0\in\mathbb N$ and $C$, depending only on $d,k,\tau,\eta$, such that for every finite measure $\nu$ on $\mathbb R^d$ without atoms, all $x\in\operatorname{supp}\nu$ and all $r>0$*
$$\delta_\nu(x,r)^2\le C\,\mathfrak M\Big(\sum_{j\le j_0}|E_\nu^{(j)}|^2\Big)(x,r)+\eta\,\mathfrak M(\delta_\nu^2)(x,r).$$

*Proof of Theorem A2.1.* Let $\nu=\chi_R\mu$; it has no atoms, because $\mu$ is nice. $\delta_\nu$ is continuous in $(x,r)$. For $\varepsilon>0$ let $I_\varepsilon=\iint\delta_\nu(x,r)^2W_\varepsilon(r)\frac{dr}rd\nu(x)$.

*$I_\varepsilon<\infty$.* We have $\nu^{x,r}(B(0,2^j))=2^{jk}D_\nu(x,2^jr)$ and $D_\nu(x,t)=t^{s-k}\theta_\nu(x,t)$. So $\delta_\nu(x,r)\le2N_\nu(x,r)\le C\sum_{j\ge0}2^{-j(M-k)}D_\nu(x,2^jr)$, and $D_\nu(x,t)^2=t^{-\kappa_c}\theta_\nu(x,t)^2$. By the Cauchy–Schwarz inequality, $W_\varepsilon(r)\le W_\varepsilon(2^jr)$ and $W_\varepsilon(t)\le(t/\varepsilon)^{\tau/2}$,
$$I_\varepsilon\le C\sum_{j\ge0}2^{-j(M-k)}\iint D_\nu(x,2^jr)^2W_\varepsilon(2^jr)\frac{dr}rd\nu(x)\le C\varepsilon^{-\tau/2}\iint\theta_\nu(x,t)^2t^{-(\kappa_c-\tau/2)}\frac{dt}td\nu(x)=C\varepsilon^{-\tau/2}h_{\kappa_c-\tau/2}(R),$$
which is finite by (F1), since $0<\kappa_c-\frac\tau2<\kappa_c$.

*Absorption.* Let $\eta=\frac1{2C_1}$ with $C_1\geq 1$ from (3.2). Multiply the inequality of Proposition 3.3 by $W_\varepsilon(r)$ and integrate. By (3.2), $W_\varepsilon\le1$ and (3.1) for the finite set of functions with $j\le j_0$
$$I_\varepsilon\le C\,C_1\sum_{j\le j_0}\iint|E_\nu^{(j)}|^2\frac{dr}rd\nu+\tfrac12I_\varepsilon\le C(d,s)\,m\,R^{-\kappa_c}+\tfrac12I_\varepsilon .$$
As $I_\varepsilon<\infty$, $I_\varepsilon\le2C(d,s)\,mR^{-\kappa_c}$. Let $\varepsilon\to0$; $W_\varepsilon\uparrow1$. As $\kappa_c=2(k-s)$ and $m\le\mu(B(0,2R))$, this is the assertion.

*Convergence to $0$.* Let $R\in\mathbb N$ and $\nu=\chi_R\mu$. For $\nu$-almost every $x$, $\int_0^1\delta_\nu(x,r)^2\frac{dr}r<\infty$. For such $x$, $\delta_\nu(x,r)\to0$ as $r\to0$: if $\delta_\nu(x,r_i)\ge c>0$ for a sequence $r_i\to0$, then $\delta_\nu(x,t)\ge c/C$ for $r_i\le t\le2r_i$ by Lemma 3.1(b), and the integral diverges. Let in addition $|x|<R$ and $\varrho=R-|x|$. Then $\mu=\nu$ in $B(x,\varrho)$, and
$$e(r):=\int_{|y|\ge\varrho/r}(1+|y|)^{-M}d\mu^{x,r}(y)\le C\sum_{2^j\ge\varrho/(2r)}2^{-jM}r^{-k}(2^{j+1}r)^s\le C_\varrho\,r^{M-k}.$$
So for all $c,L$: $\|\mu^{x,r}-c\sigma_L\|_*\le\|\nu^{x,r}-c\sigma_L\|_*+e(r)$, $N_\mu(x,r)\le N_\nu(x,r)+e(r)$, and the second moments differ by at most $e(r)$. As $N_\nu(x,r)\le Cr^{s-k}$, we get $\delta_\mu(x,r)^2\le2\delta_\nu(x,r)^2+C_\varrho(r^{2(M-k)}+r^{M+s-2k})$, and this tends to $0$ because $M=2k+6$. Take the union over $R\in\mathbb N$. $\square$

### 3.5 Proof of Proposition 3.3: set-up, no loss of mass
Suppose that the proposition is false for some $\eta\in(0,1]$. Then for every $i\in\mathbb N$ there are a finite measure $\nu_i$ without atoms, $x_i\in\operatorname{supp}\nu_i$ and $r_i>0$ for which the inequality fails with $j_0=i$, $C=i$. Let $\lambda_i=\nu_i^{x_i,r_i}/N_{\nu_i}(x_i,r_i)$ and $\delta_i=\delta_{\lambda_i}(0,1)$. By (3.3) and the scaling of $\mathfrak M$ we have $0\in\operatorname{supp}\lambda_i$, $N_{\lambda_i}(0,1)=1$, $0<\delta_i\le\sqrt2$ and
$$\text{(H1)}\quad\mathfrak M\big(|E^{(j)}_{\lambda_i}|^2\big)(0,1)\le\tfrac1i\,\delta_i^2\ \ (j\le i),\qquad\qquad\text{(H2)}\quad\mathfrak M\big(\delta_{\lambda_i}^2\big)(0,1)\le\tfrac1\eta\,\delta_i^2 .$$
$C_\eta$, $C_{\eta,P}$ denote constants that do not depend on $i$. $B_\varrho=B(0,\varrho)$. From (H2) and Lemma 3.1(b) (which gives $\delta(y,t)\le C\delta(y,u)$ for $t\le u\le2t$): for all $t>0$, $p\ge0$
$$\delta_{\lambda_i}(0,t)^2\le C_\eta\max\{t,\tfrac1t\}^\tau\delta_i^2,\qquad\frac1{\lambda_i(B_{2^p})}\int_{B_{2^p}}\delta_{\lambda_i}(y,t)^2\,d\lambda_i(y)\le C_\eta2^{\tau p}\max\{t,\tfrac1t\}^\tau\delta_i^2 .\tag{3.4}$$
Let $c(y,t),L(y,t)$ be the minimizers of Lemma 3.1(c) for $\lambda_i$. By Lemma 3.1(d) and (3.4), summing over the dyadic scales between $1$ and $2^p$,
$$|N^\omega_{\lambda_i}(0,2^p)-N^\omega_{\lambda_i}(0,1)|+|c(0,2^p)-c(0,1)|\le C_\eta2^{\tau|p|/2}\delta_i\qquad(p\in\mathbb Z).\tag{3.5}$$
So $N_{\lambda_i}(0,2^p)\le C_\eta2^{\tau|p|/2}$, and
$$\lambda_i(B_{2^p})\le C\,2^{pk}N_{\lambda_i}(0,2^p)\le C_\eta2^{pk+\tau|p|/2}\qquad(p\in\mathbb Z).\tag{3.6}$$
Hence $\int_{|y|\ge2^p}(1+|y|)^{-M}d\lambda_i\le C_\eta2^{-p(M-k-\tau)}$ and $\lambda_i(B_{2^{-p}})\le C_\eta2^{-p(k-\tau)}$ for $p\ge0$.

### 3.6 The limit is a plane through $0$, and $\delta_i\to0$
Pass to a subsequence with $\lambda_i\to\lambda_\infty$ weakly. By (3.6) $N_{\lambda_\infty}(0,1)=1$ and $\lambda_\infty(\{0\})=0$. Let $\psi=\varphi_jY_{l_jm}$ for some $j,m$. The functions $(y,t)\mapsto\int\psi\,d\lambda_i^{y,t}$ converge to $\int\psi\,d\lambda_\infty^{y,t}$, locally uniformly on $\mathbb R^d\times(0,\infty)$. By (H1) and (3.6), for every $\varrho>1$
$$\int_{B_\varrho}\int_{1/\varrho}^\varrho\Big|\int\psi\,d\lambda_i^{y,t}\Big|^2\frac{dt}td\lambda_i(y)+\int_{1/\varrho}^\varrho\Big|\int\psi\,d\lambda_i^{0,t}\Big|^2\frac{dt}t\le C_{\eta,\varrho}\frac{\delta_i^2}i .\tag{3.7}$$
So $\int\psi\,d\lambda_\infty^{y,t}=0$ for $y\in\operatorname{supp}\lambda_\infty\cup\{0\}$ and $t>0$, and by the choice of $\mathcal D$ this holds for all admissible $\psi$. By (F6) with $\sigma=k$, $\lambda_\infty$ is a multiple of a point mass or $\lambda_\infty=c_\infty\sigma_V$ with an affine $k$-plane $V$. Take $y=0$ and $Y=1$: the image of $\lambda_\infty|_{\mathbb R^d\setminus\{0\}}$ under $|\cdot|$ is a multiple of $t^{k-1}dt$ on $(0,\infty)$. This excludes point masses outside $0$, and planes $V\not\ni0$. A point mass at $0$ is excluded by $\lambda_\infty(\{0\})=0$. So $\lambda_\infty=c_\infty\sigma_{L_\infty}$ with $L_\infty$ linear; $c_\infty=1/\int_{\mathbb R^k}(1+|v|)^{-M}dv$ depends only on $k$.

$\mathcal F_k$ is bounded in $C^1$, and the tails of $\lambda_i$ are uniformly small. So $\|\lambda_i-\lambda_\infty\|_*\to0$ and $\int\operatorname{dist}(y,L_\infty)^2(1+|y|)^{-M-2}d\lambda_i\to0$. Hence $\delta_i\to0$. Let $(c_i,L_i)$ be the minimizers for $(0,1)$. By Lemma 3.2(a) $c_i\to c_\infty$, $L_i\to L_\infty$. We rotate each $\lambda_i$ such that $L_i=L:=\mathbb R^k\times\{0\}$. (H1), (H2) do not change. Write $y=(y',y'')$, $y'\in L$, $\sigma=\sigma_L$, and
$$T_i=\delta_i^{-1}(\lambda_i-c_i\sigma),\qquad h_i(y)=\delta_i^{-1}y'';\qquad\|T_i\|_*\le1,\quad\int|h_i|^2(1+|y|)^{-M-2}d\lambda_i\le1.\tag{3.8}$$
From now on $i$ is large, so that $c_i\in[\frac12c_\infty,2c_\infty]$.

### 3.7 Comparison of planes; tails
**(3.9)** *For $p\ge0$: $\|\lambda_i^{0,2^p}-c_i\sigma\|_*\le C_\eta2^{\tau p}\delta_i$ and $\int|u''|^2(1+|u|)^{-M-2}d\lambda_i^{0,2^p}(u)\le C_\eta2^{2\tau p}\delta_i^2$.*

*Proof.* Let $\epsilon_1>0$ be a small constant that depends on $\eta$ (and $d,k,\tau$). If $2^{\tau p/2}\delta_i\ge\epsilon_1$, the two left-hand sides are at most $C(N_{\lambda_i}(0,2^p)+c_i)\le C_\eta2^{\tau p/2}$ by (3.6), and this is at most $C_\eta2^{\tau p}\delta_i$ and at most $C_\eta2^{2\tau p}\delta_i^2$. If $2^{\tau p/2}\delta_i<\epsilon_1$, then $c(0,2^j)\in[\frac14c_\infty,4c_\infty]$ and $N_{\lambda_i}(0,2^j)\ge c$ for $0\le j\le p$, by (3.5). As in the proof of Lemma 3.1(b), $\lambda_i^{0,2^j}$ has distance at most $C\delta_{\lambda_i}(0,2^{j+1})$ both from $c(0,2^j)\sigma_{L(0,2^j)}$ and from $c(0,2^{j+1})\sigma_{L(0,2^{j+1})}$. By Lemma 3.2(a) $|L(0,2^j)-L(0,2^{j+1})|\le C\delta_{\lambda_i}(0,2^{j+1})$, and by (3.4) $|L(0,2^p)-L|\le C_\eta2^{\tau p/2}\delta_i$. With (3.5) and Lemma 3.2(b) the first claim follows. For the second one use $|u''|^2\le2\operatorname{dist}(u,L(0,2^p))^2+2|L(0,2^p)-L|^2|u|^2$ and $N_{\lambda_i}(0,2^p)\int\operatorname{dist}(u,L(0,2^p))^2(1+|u|)^{-M-2}d\lambda_i^{0,2^p}\le\delta_{\lambda_i}(0,2^p)^2$. $\square$

Let $\zeta_P(y)=\chi(2^{-P}y)$.

**(3.10)** *For $P\in\mathbb N_0$ and $f\in\mathcal F_k$: $|T_i((1-\zeta_P)f)|\le C_\eta2^{-P}$, and $\int_{|y|\ge2^P}|h_i|^2(1+|y|)^{-M-2}d\lambda_i\le C_\eta2^{-P}$.*

*Proof.* Let $f_p(u)=((\zeta_{p+1}-\zeta_p)f)(2^pu)$ for $p\ge P$. It is supported in $1\le|u|\le4$, and $\|f_p\|\le C2^{2p-pM}$. So by (3.9)
$$|T_i((\zeta_{p+1}-\zeta_p)f)|=\delta_i^{-1}2^{pk}\Big|\int f_p\,d\lambda_i^{0,2^p}-c_i\int f_p\,d\sigma\Big|\le C_\eta2^{p(k+2-M+\tau)}=C_\eta2^{-p(k+4-\tau)} .$$
Sum over $p\ge P$ (the sum converges to $T_i((1-\zeta_P)f)$ by (3.6)). In the same way $\int_{2^p\le|y|<2^{p+1}}|h_i|^2(1+|y|)^{-M-2}d\lambda_i\le C\delta_i^{-2}2^{-p(M+2)}2^{p(k+2)}\int_{|u|<2}|u''|^2d\lambda_i^{0,2^p}\le C_\eta2^{-p(M-k-2\tau)}$. $\square$

**(3.11)** *Let $P,q\in\mathbb N_0$. For $y\in B_{2^P}\cap\operatorname{supp}\lambda_i$ let $\Delta_i(y)=\delta_i+\sum_{j=-q}^{P+1}\delta_{\lambda_i}(y,2^j)$. Then, with constants independent of $q$ and $i$,*
$$\Big(\int_{B_{2^P}}\Delta_i^2\,d\lambda_i\Big)^{1/2}\le C_{\eta,P}2^{\tau q/2}\delta_i,\qquad N_{\lambda_i}(y,2^{-q})\le C_{\eta,P}(1+\Delta_i(y)),$$
*and there is $\epsilon_0=\epsilon_0(\eta,P)>0$ such that $\Delta_i(y)\le\epsilon_0$ implies $\ |c(y,2^{-q})-c_i|+|L(y,2^{-q})-L|+|y''|\le C_{\eta,P}\Delta_i(y)$.*

*Proof.* The first inequality is (3.4), (3.6) and Minkowski's inequality. By Lemma 3.1(d) $N^\omega_{\lambda_i}(y,2^{-q})\le N^\omega_{\lambda_i}(y,2^P)+C\Delta_i(y)$, and $N_{\lambda_i}(y,2^P)\le CN_{\lambda_i}(0,2^P)$ since $|y|\le2^P$. For the last claim let $t_P=2^P$. $\lambda_i^{y,t_P}$ is the translate of $\lambda_i^{0,t_P}$ by $-y/t_P$, $|y/t_P|\le1$. By (3.9) $\|\lambda_i^{y,t_P}-c_i\sigma_{L-y''/t_P}\|_*\le C_{\eta,P}\delta_i$. So $\|c_i\sigma_{L-y''/t_P}-c(y,t_P)\sigma_{L(y,t_P)}\|_*\le C_{\eta,P}\Delta_i(y)$, and Lemma 3.2(a) gives $|c(y,t_P)-c_i|+|L(y,t_P)-L|+|y''|\le C_{\eta,P}\Delta_i(y)$. By Lemma 3.1(d) $|c(y,2^j)-c(y,2^{j+1})|\le C\delta_{\lambda_i}(y,2^{j+1})$. So if $\epsilon_0$ is small, $c(y,2^j)\in[\frac14c_\infty,4c_\infty]$ for $-q\le j\le P$, and as in the proof of (3.9) $|L(y,2^j)-L(y,2^{j+1})|\le C\delta_{\lambda_i}(y,2^{j+1})$. Sum over $j$. $\square$

### 3.8 Fine scales
Let $\Phi\in C_c^\infty(B_1)$ be even, $\Phi\ge0$, $\int\Phi=1$, $\Phi_\rho=\rho^{-d}\Phi(\cdot/\rho)$.

**Lemma 3.4.** *Let $P\in\mathbb N_0$. There are $i_0(P)$ and $C_{\eta,P}$ such that for $i\ge i_0(P)$, $q\in\mathbb N_0$, $t=2^{-q}$, $\rho=t^2$ and $f\in\mathcal F_k$ the function $F=\zeta_P\,(f-f*\Phi_\rho)$ satisfies $|T_i(F)|\le C_{\eta,P}\,t^{2-\tau/2}$.*

*Proof.* As $\Phi$ is even, $|\partial^\alpha F|\le C\rho^{2-|\alpha|}$ for $|\alpha|\le2$. $F$ is supported in $B_{2^{P+1}}$. Let $B=B_{2^{P+2}}$; we use (3.11) with $P+2$ instead of $P$, and the corresponding $\Delta_i$, $\epsilon_0$. Let $\Theta\in C_c^\infty(B_1)$ be radial, $\Theta\ge0$, $\int_L\Theta\,d\sigma=1$, and $G(z)=\int\Theta\,d\lambda_i^{z,t}=t^{-k}\int\Theta(\frac{y-z}t)d\lambda_i(y)$. Then
$$c_i\int F\,d\lambda_i=\int FG\,d\lambda_i+\int F(c_i-G)\,d\lambda_i .$$
*(1) $|G-c_i|\le C_{\eta,P}\Delta_i$ on $B\cap\operatorname{supp}\lambda_i$.* If $\Delta_i(z)\le\epsilon_0$, then $|G(z)-c(z,t)|\le C\delta_{\lambda_i}(z,t)$ and $|c(z,t)-c_i|\le C_{\eta,P}\Delta_i(z)$. If $\Delta_i(z)>\epsilon_0$, then $|G(z)-c_i|\le C(N_{\lambda_i}(z,t)+1)\le C_{\eta,P}(1+\Delta_i(z))\le C_{\eta,P}(1+\epsilon_0^{-1})\Delta_i(z)$. So by (3.11) and (3.6)
$$\Big|\int F(c_i-G)\,d\lambda_i\Big|\le C\rho^2C_{\eta,P}\int_B\Delta_i\,d\lambda_i\le C_{\eta,P}\,t^4\,t^{-\tau/2}\delta_i .$$
*(2)* By Fubini's theorem $\int FG\,d\lambda_i=\int I\,d\lambda_i$ with $I(y)=\int F(y+tu)\Theta(u)\,d\lambda_i^{y,t}(u)$; $I=0$ outside $B$. For $v\in L$ let $H(v)=\int_LF(v+tu)\Theta(u)\,d\sigma(u)$, and $\widetilde H(y)=H(y')\chi(y'')$. *Claim:* $|I(y)-c_i\widetilde H(y)|\le C_{\eta,P}t^2\Delta_i(y)$ for $y\in B\cap\operatorname{supp}\lambda_i$. If $\Delta_i(y)$ is larger than a small constant $\epsilon_0'(\eta,P)$, this follows from $|I(y)|\le C\rho^2N_{\lambda_i}(y,t)$, $|\widetilde H|\le C\rho^2$ as in (1). Otherwise $|y''|\le1$ and all parts of (3.11) hold. The function $u\mapsto F(y+tu)\Theta(u)$ has norm $\le C(\rho^2+t\rho+t^2)\le Ct^2$. So
$$I(y)=c(y,t)\int_{L(y,t)}F(y+tu)\Theta(u)\,d\sigma_{L(y,t)}(u)+O(t^2\delta_{\lambda_i}(y,t)).$$
Let $O_y$ be a rotation with $O_yL=L(y,t)$ and $|O_y-I|\le C|L(y,t)-L|$. As $\Theta$ is radial, the integral is $\int_LF(y+tO_yu)\Theta(u)\,d\sigma(u)$, and $|F(y+tO_yu)-F(y'+tu)|\le C\rho\,(|y''|+t|O_y-I|)\le C_{\eta,P}t^2\Delta_i(y)$. Finally $|c(y,t)-c_i|\,\rho^2\le C_{\eta,P}t^2\Delta_i(y)$. This proves the claim. By (3.11), $\int FG\,d\lambda_i=c_i\int\widetilde H\,d\lambda_i+O(C_{\eta,P}t^{2-\tau/2}\delta_i)$; note that $\operatorname{supp}\widetilde H\subset B$.

*(3)* Integrating by parts in $L$ we have $|\partial^\alpha H|\le C\rho^2t^{-|\alpha|}$, $|\alpha|\le2$, so $\|\widetilde H\|\le C_P\rho^2t^{-2}=C_Pt^2$. Hence $|\int\widetilde H\,d\lambda_i-c_i\int_L\widetilde H\,d\sigma|\le C_Pt^2\delta_i$. Moreover $\int_L\widetilde H\,d\sigma=\int_LF\,d\sigma$, because $\int_L\Theta\,d\sigma=1$.

Together, $c_i\int F\,d\lambda_i=c_i^2\int_LF\,d\sigma+O(C_{\eta,P}t^{2-\tau/2}\delta_i)$. Divide by $c_i\delta_i$. $\square$

### 3.9 Strong convergence
*The functionals.* By (3.8) and a diagonal argument we may assume that $T_i(f)$ converges for every $f\in C_c^3(\mathbb R^d)$. For $f\in\mathcal F_k$ write
$$f=(1-\zeta_P)f+\zeta_P(f-f*\Phi_\rho)+\zeta_P(f*\Phi_\rho).$$
For fixed $P,\rho$ the functions $\zeta_P(f*\Phi_\rho)$, $f\in\mathcal F_k$, have supports in a fixed ball and are bounded in $C^4$. So they form a precompact set for the norm $\|\cdot\|$, and $T_i$ converges on it uniformly. By (3.10) and Lemma 3.4 the other two parts contribute at most $C_\eta2^{-P}+C_{\eta,P}t^{3/2}$. Choose first $P$, then $t$. Hence there is a linear functional $T_\infty$ with
$$\sup_{f\in\mathcal F_k}|T_i(f)-T_\infty(f)|\longrightarrow0 .\tag{3.12}$$
*The heights.* Let $n\in L^\perp$ be a unit vector and $\psi(u)=\varphi(|u|)\frac{u_n}{|u|}$ with $\varphi\in\mathcal D$ such that $\int\varphi(r)r^{k-2}dr\ne0$; $\psi$ is admissible ($l=1$). Let $\psi_t=t^{-k}\psi(\cdot/t)$. For $z\in\mathbb R^d$ the substitution $y=z'+tv$ gives
$$\int_L\psi_t(y-z)\,d\sigma(y)=-\frac{z_n}t\,g\big(\tfrac{|z''|}t\big),\qquad g(a)=\int_L\frac{\varphi(\sqrt{|v|^2+a^2})}{\sqrt{|v|^2+a^2}}\,d\sigma(v).$$
$g$ is smooth and bounded, and $g(0)\ne0$; after division by a constant $g(0)=1$. As $\lambda_i=c_i\sigma+\delta_iT_i$,
$$\frac{c_i}t\,h_{i,n}(z)\,g\big(\tfrac{|z''|}t\big)=T_i\big(\psi_t(\cdot-z)\big)-\delta_i^{-1}\int\psi\,d\lambda_i^{z,t}.\tag{3.13}$$
Fix $P$. Let $a_1>0$ be such that $g\ge\frac12$ on $[0,a_1]$, and $t_1=2^P/a_1$. For $z\in B_{2^P}\cap\operatorname{supp}\lambda_i$ and $t_1\le t\le2t_1$ we have $g(|z''|/t)\ge\frac12$, and $|T_i(\psi_t(\cdot-z))|\le C_P$. So
$$|h_i(z)|\le C_P(1+e_i(z)),\qquad e_i(z)^2=\delta_i^{-2}\sum_n\int_{t_1}^{2t_1}\Big|\int\psi\,d\lambda_i^{z,t}\Big|^2\frac{dt}t,\qquad\int_{B_{2^P}}e_i^2\,d\lambda_i\to0\tag{3.14}$$
by (3.7) ($n$ runs through an orthonormal basis of $L^\perp$). Now use (3.13) for $1\le t\le2$, multiply by $\frac t{c_i\log2}$ and integrate with respect to $\frac{dt}t$:
$$h_{i,n}=V_{i,n}+b_{i,n},\qquad V_{i,n}(z)=\frac1{c_i\log2}\int_1^2T_i(\psi_t(\cdot-z))\,dt .$$
The functions $V_i$ are bounded on $B_{2^P}$ together with their first derivatives, uniformly in $i$. The rest $b_i$ consists of a term that tends to $0$ in $L^2(\lambda_i|_{B_{2^P}})$ by (3.7), and of a term bounded by $C|h_i|\sup_{1\le t\le2}|1-g(|z''|/t)|\le C|h_i|\min\{1,\delta_i|h_i|\}\le C_P(\delta_i+e_i)$, by (3.14). So $b_i\to0$ in $L^2(\lambda_i|_{B_{2^P}})$ for every $P$. Passing to a subsequence, $V_i\to V$ locally uniformly on $\mathbb R^d$, with a continuous $V$. Let $h=V|_L:L\to L^\perp$. As $\lambda_i(\{|y''|>\epsilon\}\cap B_{2^P})\to0$ for all $\epsilon>0$, we obtain
$$\int_{B_{2^P}}|h_i(y)-h(y')|^2\,d\lambda_i(y)\to0\quad\text{for every }P,\qquad\int_L|h|^2(1+|v|)^{-M-2}d\sigma(v)<\infty .\tag{3.15}$$

### 3.10 The form of $T_\infty$
For $g\in C_c^3(L)$ let $T_0(g)=T_\infty(g(y')\chi(y''))$. Then $|T_0(g)|\le C\sup\{(1+|v|)^M|\partial^\alpha g(v)|:v\in L,|\alpha|\le2\}$; so $T_0$ is a tempered distribution on $L\cong\mathbb R^k$. *For $f\in C_c^3(\mathbb R^d)$*
$$T_\infty(f)=T_0(f|_L)+c_\infty\int_Lh\cdot\nabla''f\,d\sigma,\tag{3.16}$$
where $\nabla''$ is the gradient in $y''$. Indeed, $R(y)=f(y)-\chi(y'')\big(f(y')+y''\cdot\nabla''f(y')\big)$ vanishes on $L$ and is bounded by $C_f|y''|^2$ with support in a fixed ball $B_{\varrho}$. So $|T_i(R)|\le C_f\delta_i\int_{B_\varrho}|h_i|^2d\lambda_i\to0$. The linear term gives $T_i(\chi(y'')y''\cdot\nabla''f(y'))=\int\chi(y'')h_i\cdot\nabla''f(y')\,d\lambda_i\to c_\infty\int_Lh\cdot\nabla''f\,d\sigma$ by (3.15).

### 3.11 The linearized equations
Let $\psi$ be admissible, $g\in C_c^\infty(\mathbb R^d)$, $t>0$, and $K(y,z)=g(y)\psi_t(z-y)$, $\psi_t=t^{-k}\psi(\cdot/t)$. Suppose first $\psi=\varphi_jY_{l_jm}$. Let $\beta_i(t)=\int g(y)\int\psi\,d\lambda_i^{y,t}\,d\lambda_i(y)=\iint K\,d\lambda_id\lambda_i$. By (3.7) and the Cauchy–Schwarz inequality $\delta_i^{-1}\beta_i\to0$ in $L^1((\frac1\varrho,\varrho),\frac{dt}t)$ for every $\varrho$. Insert $\lambda_i=c_i\sigma+\delta_iT_i$:
$$\beta_i(t)=c_i^2\iint_{L\times L}K\,d\sigma d\sigma+c_i\delta_i\Big\{T_i\Big(\int_LK(y,\cdot)\,d\sigma(y)\Big)+T_i\Big(\int_LK(\cdot,z)\,d\sigma(z)\Big)\Big\}+\delta_i^2\,T_i\big(y\mapsto T_i(K(y,\cdot))\big).$$
The first term is $0$, because $\int_L\psi_t(z-y)\,d\sigma(z)=\int\varphi r^{k-1}dr\int_{S^{k-1}}Y=0$ for $y\in L$. The function $y\mapsto T_i(K(y,\cdot))$ has compact support and norm $\le C_K$; so the last term is $O(\delta_i^2)$. Divide by $c_i\delta_i$ and let $i\to\infty$. The limit is continuous in $t$. So for all $t>0$, first for $\psi=\varphi_jY_{l_jm}$ and then, by the choice of $\mathcal D$, for all admissible $\psi$, $\ T_\infty(\int_LK(y,\cdot)d\sigma(y))+T_\infty(\int_LK(\cdot,z)d\sigma(z))=0$. By (3.16), since the function $y\mapsto\int_L\psi_t(z-y)d\sigma(z)$ vanishes on $L$, this is
$$T_0\Big(z\mapsto\int_Lg(y)\psi_t(z-y)\,d\sigma(y)\Big)+c_\infty\iint_{L\times L}g(y)\,\big(h(z)-h(y)\big)\cdot(\nabla''\psi_t)(z-y)\,d\sigma(z)d\sigma(y)=0 .\tag{3.17}$$
In the same way $\int\psi\,d\lambda_i^{0,t}=c_i\int_L\psi_t\,d\sigma+\delta_iT_i(\psi_t)=\delta_iT_i(\psi_t)$ and the second term in (3.7) give
$$T_\infty(\psi_t)=0\qquad\text{for all }t>0\text{ and all admissible }\psi .\tag{3.18}$$

### 3.12 Solution of the linearized equations
*(i) $T_0=c'\sigma$ with a constant $c'$.* Let $e\in L$ be a unit vector and $\psi=\varphi(|u|)\frac{u_e}{|u|}$. $\psi$ is even in $u''$, so $\nabla''\psi=0$ on $L$, and (3.17) says that the convolution of $T_0$ with the reflected $\psi_t|_L$ is $0$. Let $p=T_0*\vartheta$ with a mollifier $\vartheta\in C_c^\infty(L)$. $p$ is smooth, and $\int_0^\infty\varphi(\frac rt)\big[\int_{S^{k-1}}\theta_e\,p(y+r\theta)\,d\theta\big]r^{k-1}dr=0$ for all $y\in L$, $t>0$ and all $\varphi$ with $\int\varphi r^{k-1}dr=0$. So the bracket does not depend on $r>0$; for $r\to0$ it tends to $0$; so it is $0$. Its expansion at $r=0$ begins with $r\,\partial_ep(y)\int\theta_e^2d\theta$. So $\partial_ep=0$ for all $e$, and $p$ is constant. Let $\vartheta\to\delta_0$.

*(ii) $h$ is affine.* Let $n\in L^\perp$ and $e\perp e'$ in $L$ be unit vectors ($k\ge2$). The polynomials $u_n$, $u_nu_eu_{e'}$ and $u_n(u_e^2-u_{e'}^2)$ are harmonic. So $\psi=\varphi(|u|)\,\frac{u_n\,q(u)}{|u|^l}$ is admissible for $q=1$ ($l=1$) and for $q=u_eu_{e'}$, $q=u_e^2-u_{e'}^2$ ($l=3$). On $L$ we have $\psi=0$ and $\nabla''\psi=\varphi(|v|)\,q(v)|v|^{-l}\,n$. By (3.17) and the continuity of $h$, for all $y\in L$ and all $\varphi$ with $\int\varphi r^{k-1}dr=0$, $\int_L\varphi(\frac{|v|}t)\frac{q(v)}{|v|^l}(h_n(y+v)-h_n(y))\,d\sigma(v)=0$. As $q$ is homogeneous of degree $l-1$, this means that
$$A_q(y,r)=\frac1r\int_{S^{k-1}}q(\theta)\,\big(h_n(y+r\theta)-h_n(y)\big)\,d\theta\quad\text{does not depend on }r>0 .$$
This property is preserved by mollification in $L$, so let $h_n$ be smooth. As $q$ is even, $A_q(y,r)=\frac r2\int q(\theta)\,D^2h_n(y)[\theta,\theta]\,d\theta+O(r^2)$ for $r\to0$. So $A_q=0$, and $\int q(\theta)D^2h_n(y)[\theta,\theta]d\theta=0$. For $q=1$ this is $\Delta h_n=0$; for the other two $q$ it is $\partial_e\partial_{e'}h_n=0$ and $\partial_e^2h_n=\partial_{e'}^2h_n$. Hence $D^2h_n=0$. Removing the mollification, $h_n$ is affine.

*(iii) $h(0)=0$.* Use (3.18) for $\psi=\varphi(|u|)\frac{u_n}{|u|}$ with $\int\varphi r^{k-2}dr\ne0$. By (3.16)
$$0=T_\infty(\psi_t)=\frac{c_\infty}t\int_L\frac{\varphi(|v|)}{|v|}\,h_n(tv)\,d\sigma(v)=\frac{c_\infty}t\,h_n(0)\,|S^{k-1}|\int\varphi r^{k-2}dr ,$$
since $h_n$ is affine. So $h(v)=Bv$ with a linear map $B:L\to L^\perp$, and
$$T_\infty(f)=c'\int_Lf\,d\sigma+c_\infty\int_LBv\cdot\nabla''f(v)\,d\sigma(v),\tag{3.19}$$
first for $f\in C_c^3(\mathbb R^d)$ and then, by (3.12) and approximation as in 3.9, for all $f\in\mathcal F_k$.

### 3.13 The contradiction
Let $L_i'=\{v+\delta_iBv:v\in L\}$ and $c_i'=c_i+\delta_ic'$. For large $i$, $L_i'$ is a linear subspace of dimension $k$ and $c_i'>0$. For $f\in\mathcal F_k$, Taylor's formula and $|D^2f(v+\theta\delta_iBv)|\le C(1+|v|)^{-M}$ give, uniformly in $f$,
$$c_i'\int f\,d\sigma_{L_i'}=c_i\int_Lf\,d\sigma+\delta_i\Big(c'\int_Lf\,d\sigma+c_i\int_LBv\cdot\nabla''f\,d\sigma\Big)+O(\delta_i^2).$$
With (3.19), (3.12) and $c_i\to c_\infty$ we get $\|\lambda_i-c_i'\sigma_{L_i'}\|_*\le\delta_i\sup_{f\in\mathcal F_k}|T_i(f)-T_\infty(f)|+o(\delta_i)=o(\delta_i)$. The distance of $y$ to $L_i'$ is at most $|y''-\delta_iBy'|=\delta_i|h_i(y)-h(y')|$. By (3.15) on $B_{2^P}$ and (3.10) for $|y|\ge2^P$ (and the same tail bound for $By'$, by (3.6))
$$\int\operatorname{dist}(y,L_i')^2(1+|y|)^{-M-2}\,d\lambda_i\le\delta_i^2\int|h_i(y)-By'|^2(1+|y|)^{-M-2}d\lambda_i=o(\delta_i^2).$$
As $N_{\lambda_i}(0,1)=1$, the pair $(c_i',L_i')$ shows that $\delta_i^2=\delta_{\lambda_i}(0,1)^2=o(\delta_i^2)$. This is impossible, since $\delta_i>0$. Proposition 3.3 and Theorem A2.1 are proved. $\square$

---

## 4. Remarks and checks (not part of the claims)
**4.1. What is used.** In Theorem A2.1 the reflectionless property enters only through (F1), (F3) and (F4), that is, through (3.1) and the finiteness of $h_\kappa(R)$ for $\kappa<\kappa_c$. Proposition 3.3 is a statement about arbitrary finite measures without atoms.

**4.2. Degree 3 is needed.** For the degrees $l\le2$ the linearized equations have more solutions: every harmonic polynomial $h$ on $L$ satisfies them (for $l=2$, $q=u_e$, $A_q(y,r)=\mathrm{const}\cdot\partial_eh(y)$). So a proof of Proposition 3.3 with harmonics of degree $\le2$ alone cannot work in this way. With $l\le3$ only affine functions remain. This was checked in exact arithmetic (`code_blind_A2/check_linear.py`, output `output_check_linear.txt`): for $k=2,3,4$ and polynomials of degree at most $6,5,4$ the solution space for $l\le2$ has the dimension $13,36,55$ of the space of harmonic polynomials, and for $l\le3$ the dimension $k+1$. The program also checks that $\psi_0$ in 2.5 is admissible, and the identities for the exponents in Section 2.

**4.3. A quantitative form of 2.4.** For every nice reflectionless $\mu$ that is 1-nice and every $R>0$ the proof gives $\sum_{\psi\in\Psi}\iint|\int\psi\,d(\chi_R\mu)^{x,r}|^2\frac{dr}r\,d(\chi_R\mu)(x)\le C_\Psi\big(\sup_{t\ge R}t^{-2k/3}\mu(B(0,t))\big)^3$, if $s>\frac43$.

---

## 5. Literature
Short search at 05:27 PT, after the proofs were on file (05:25 PT). No result came from an older copy of this repository.

* *The question.* For non-integer $s\in(1,d-1)$ it is open whether a non-zero nice reflectionless measure exists: B. Jaye, F. Nazarov (arXiv:1507.08329, Section 1.2), and B. Jaye, F. Nazarov, M. C. Reguera, X. Tolsa (arXiv:1602.02821, Introduction). For $0<s<1$ there is none (L. Prat, X. Tolsa, arXiv:1502.01483), and also for $d-1<s<d$ (Jaye–Nazarov, arXiv:1309.6661). I found no later result for $1<s<d-1$, and no source for Theorems A2.1 and A2.2.
* *Square functions and flat measures.* Related results are in V. Chousionis, J. Garnett, T. Le, X. Tolsa, *Square functions and uniform rectifiability* (arXiv:1401.3382), X. Tolsa, T. Toro, *Rectifiability via a square function and Preiss' theorem* (arXiv:1402.2799), and J. Azzam, G. David, T. Toro, *Wasserstein distance and the rectifiability of doubling measures* (arXiv:1408.6645). The number $\delta_\nu$ combines a distance to flat measures of this type with a $\beta_2$-number. There the measure is AD-regular, or has positive lower density, or is doubling, and the first two papers use only radial functions, so that they need Preiss' theorem. Here no lower bound for the measure is available, but all spherical harmonics are, and (F6) replaces Preiss' theorem. The one-scale estimate with an absorbed error (Proposition 3.3) I did not find there.
