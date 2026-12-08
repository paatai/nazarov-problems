# Constructor A — packing-cantor-sums (P058-Q4)

Mechanism assigned: lower densities of $\nu=\mu_a*\mu_b$ via correlation integrals, overlap counts and parameter transversality,
with the irrational rotation as the main source of non-resonance.

## 0. Summary (tags as in `targets/ROLES.md`)
- **Statement attacked.** For $0<a,b<1/2$, $s=d_a+d_b<1$, $\log b/\log a\notin\mathbb Q$: is $P^s(C_a+C_b)>0$?
- **§2 [proved]** $P^s_0(C_a+C_b)\le 4\cdot 8^s$, so $P^s(C_a+C_b)<\infty$, for all $a,b$.
- **§3 [proved, conditional on Eroğlu Thm 2.13]** If $d_a+d_b=1$ then $P^1(C_a+C_b)=0$. The literal question is answered *no*
  at $s=1$.
  **§3.2 [conditional on Peres–Shmerkin + standard facts]** If $\log b/\log a\in\mathbb Q$ and $s\le1$ then $P^s(C_a+C_b)=0$.
- **§4 [proved]** Reduction: if $\liminf_{r\to0}r^{-s}C_\nu(r)<\infty$, then $P^s(\operatorname{supp}\nu)>0$. Conversely,
  $P^s(\operatorname{supp}\nu)=0$ forces $r^{-s}C_\nu(r)\to\infty$. There is also an overlap-count version that only needs
  tightness.
- **§5 [proved] Theorem A.** For every $a\in(0,1/2)$ and Lebesgue-a.e. $b\in(0,1/2)$ with $d_a+d_b<1$, $P^{d_a+d_b}(C_a+C_b)>0$.
  Hence the answer is *yes* for Lebesgue-a.e. pair $(a,b)$ in the subcritical region. The key trick is
  $C_a+C_b\supseteq C_a+b^mC_b$: the factor $b^m$ ($m$ large) makes the family $b\mapsto C_a+b^mC_b$ transversal for *all*
  digit sequences.
- **§6 [proved identity + open lemma]** For a fixed pair, $r^{-s}C_\nu(r)$ equals a bounded term plus a sum, along the orbit of
  the irrational rotation, of one explicit cross-correlation function $g(\lambda,\rho)$. Missing lemma **ML**: this orbit sum
  is bounded along a subsequence of scales. A single "spike" of $g$ already shows the sum is governed by a shrinking-target
  problem for the rotation.
- **§7 [numerical]** Exact computations of $a^{-ns}C_\nu(a^n)$.

---

## 1. Notation and elementary facts

$0<a,b<1/2$; $d_a=\log2/\log(1/a)$, so $a^{d_a}=1/2$ and $2^{-j}=a^{jd_a}$; $s=d_a+d_b$.
$C_a=\{(1-a)\sum_{j\ge0}\omega_ja^j\}$, $\mu_a$ = law of $X=(1-a)\sum_j\omega_ja^j$, $\omega_j$ i.i.d. fair bits.
$f_{a,0}(x)=ax$, $f_{a,1}(x)=ax+1-a$; for $u\in\{0,1\}^n$, $f_{a,u}=f_{a,u_1}\circ\cdots\circ f_{a,u_n}$, and
$f_{a,u}[0,1]$ is an interval of length $a^n$ with $\mu_a(f_{a,u}[0,1])=2^{-n}$.
$E=C_a\times C_b$, $\eta=\mu_a\times\mu_b$, $\Pi(x,y)=x+y$, $\nu=\Pi_\#\eta=\mu_a*\mu_b$, $K=C_a+C_b=\operatorname{supp}\nu$.
$C_\nu(r):=\int\nu(B(x,r))\,d\nu(x)=(\nu\times\nu)\{|x-y|\le r\}$ (closed balls).

**Difference variables.** Let $(\varepsilon_j)_{j\ge0}$, $(\varepsilon'_j)_{j\ge0}$ be independent i.i.d. sequences with
$P(\varepsilon=\pm1)=1/4$, $P(\varepsilon=0)=1/2$, and put
$$A:=(1-a)\sum_{j\ge0}\varepsilon_ja^j,\qquad B=B_b:=(1-b)\sum_{j\ge0}\varepsilon'_jb^j .$$
If $X,X'\sim\mu_a$ and $Y,Y'\sim\mu_b$ are independent, then $(X-X',Y-Y')\overset d=(A,B)$, because
$\varepsilon_j=\omega_j-\omega'_j$ has the stated law. Hence for every $\lambda>0$
$$C_{\nu^\lambda}(r)=P(|A+\lambda B|\le r),\qquad \nu^\lambda:=\mu_a*(\mu_b\circ S_\lambda^{-1}).\tag{1.1}$$
The law of $(\varepsilon,\varepsilon')$ does not depend on $(a,b)$; $A$ and $B_b$ are deterministic functions of
$(a,\varepsilon)$ and $(b,\varepsilon')$.

**Leading digits.** $J:=\min\{j:\varepsilon_j\ne0\}$, $K:=\min\{k:\varepsilon'_k\ne0\}$ (a.s. finite, independent),
$P(J\ge j)=2^{-j}$, $P(J=j)=2^{-j-1}$, and the same for $K$.

(F1) $(1-2a)a^J\le|A|\le a^J$, and $\operatorname{sign}A=\varepsilon_J$. Indeed $A=(1-a)a^J(\varepsilon_J+\tau)$ with
$|\tau|\le\sum_{i\ge1}a^i=a/(1-a)<1$, so $|\varepsilon_J+\tau|\in[(1-2a)/(1-a),1/(1-a)]$.

(F2) For $t>0$: $P(a^J<t)\le t^{d_a}$. For $t\ge1$ this is trivial. For $t<1$,
$P(J\ge x)=2^{-\lceil x\rceil}\le2^{-x}$ with $x=\log(1/t)/\log(1/a)$, and $2^{-x}=t^{d_a}$. The same holds for $b,K$.

(F3) $B_b=b^Kh_b$ with $h_b:=(1-b)\big(\varepsilon'_K+\sum_{i\ge1}\varepsilon'_{K+i}b^i\big)$. Then $1-2b\le|h_b|\le1$, and
$b\mapsto h_b$ is $C^1$ on $(0,1/2)$ with $|\partial_bh_b|\le 2/(1-b)$. Proof: the bounds on $|h_b|$ are as in (F1). Termwise
differentiation is legitimate because the derivative series converges uniformly on $[0,\beta]$, $\beta<1$. We get
$\partial_bh_b=-(\varepsilon'_K+\sum_{i\ge1}\varepsilon'_{K+i}b^i)+(1-b)\sum_{i\ge1}i\varepsilon'_{K+i}b^{i-1}$, hence
$|\partial_bh_b|\le\frac1{1-b}+(1-b)\frac1{(1-b)^2}=\frac2{1-b}$.

## 2. Finiteness [proved]

**Proposition 2.1.** For all $0<a,b<1/2$: $P^s_0(C_a+C_b)\le 4\cdot8^s$. Hence $P^s(C_a+C_b)\le4\cdot8^s<\infty$.

*Proof.* Let $x=\Pi(p)\in K$, $p\in E$, $0<r\le1$. Let $n\ge1$ be minimal with $a^n\le r/4$, so $a^n>ar/4$. Let $k\ge1$ be
minimal with $b^k\le r/4$, so $b^k>br/4$. The level-$(n,k)$ rectangle $Q=f_{a,u}[0,1]\times f_{b,v}[0,1]$ containing $p$
has $\eta(Q)=2^{-n-k}=(a^n)^{d_a}(b^k)^{d_b}>(ar/4)^{d_a}(br/4)^{d_b}=\tfrac14(r/4)^s$, using $a^{d_a}=b^{d_b}=1/2$. Also
$\Pi(Q)$ is an interval of length $a^n+b^k\le r/2$ containing $x$. Hence $\Pi^{-1}B(x,r)\supseteq Q$ and
$\nu(B(x,r))\ge\frac14(r/4)^s$.
If $\{B(x_i,r_i)\}$ are disjoint closed balls with $x_i\in K$, $r_i\le1$, then
$\sum_i(2r_i)^s\le 2^s\cdot4\cdot4^s\sum_i\nu(B(x_i,r_i))\le4\cdot8^s$. So $P^s_0(K)\le4\cdot8^s$, and $P^s\le P^s_0$. ∎

(Alternatively, $P^s(\Pi A)\le 2^{s/2}P^s(A)$ for the $\sqrt2$-Lipschitz map $\Pi$, and $E$ is Ahlfors $s$-regular.)

## 3. The critical case and the resonant case

### 3.1 $s=1$ [proved, conditional on Eroğlu 2007 Thm 2.13]

**Proposition 3.1.** If $d_a+d_b=1$ then $P^1(C_a+C_b)=0$, for every pair (rational or irrational $\log b/\log a$).

*Proof.* (i) For compact $F\subset\mathbb R$: $P^1(F)\le P^1_0(F)\le\mathcal L(F)$. Given an open $U\supseteq F$, let
$\delta_0=\operatorname{dist}(F,\mathbb R\setminus U)>0$. For $\delta<\delta_0$, every family of disjoint balls
$B(x_i,r_i)$ with $x_i\in F$, $r_i\le\delta$ lies in $U$, so $\sum2r_i=\sum\mathcal L(B_i)\le\mathcal L(U)$. Take the
infimum over $U$ (outer regularity).
(ii) $\mathcal L=\mathcal H^1$ on $\mathbb R$.
(iii) Eroğlu, Nonlinearity 20 (2007), Theorem 2.13 (arXiv:math/0610891, checked in v1). If $C_\lambda,C_\gamma$ are
homogeneous Cantor sets with closed convex hull $[0,1]$ and orientation-preserving maps, then
$\mathcal H^{d_\lambda+d_\gamma}(C_\lambda+C_\gamma)=0$. $C_a,C_b$ qualify (maps $ax$, $ax+1-a$). The theorem has no dimension
hypothesis. Its proof (Thm 2.1, "if" part = Prop. 2.10 + Cor. 2.11) uses the Rogers–Taylor density theorem, which is valid at
$s=1$.
Hence $P^1(K)\le\mathcal L(K)=\mathcal H^1(K)=0$. ∎

*Remark.* This needs no irrationality. So the packing question as printed ("$d_a+d_b\le1$") is negative on the critical line,
and the open content is $s<1$.

### 3.2 Rational ratio [conditional on Peres–Shmerkin 2009 and standard self-similar facts]

**Proposition 3.2.** If $a^p=b^q$ ($p,q\in\mathbb N$) and $s\le1$, then $P^s(C_a+C_b)=0$.

*Proof.* Write $\rho=a^p=b^q$, $x_u=f_{a,u}(0)$, $y_v=f_{b,v}(0)$. Then
$C_a=\bigcup_{u\in\{0,1\}^p}(\rho C_a+x_u)$ and $C_b=\bigcup_{v\in\{0,1\}^q}(\rho C_b+y_v)$, so
$K=\bigcup_{u,v}(\rho K+x_u+y_v)$ is self-similar. For self-similar sets $\dim_PK=\overline{\dim}_BK=\dim_HK$ (Falconer,
Proc. AMS 106 (1989), quasi-self-similar sets). Peres–Shmerkin (2009), as quoted in NPS (`main.tex` lines 310–313), give
$\dim_HK<s$. So $\dim_PK<s$ and $P^s(K)=0$. ∎

So irrationality cannot be dropped in the target statement.

## 4. Reduction to correlation integrals and overlap counts [proved]

**Lemma 4.1.** Let $\nu$ be a finite Borel measure on $\mathbb R$ with compact support, $s>0$.
(a) If $r_i\downarrow0$ and $\sup_ir_i^{-s}C_\nu(r_i)=M<\infty$, then $\Theta^s_*(\nu,x)<\infty$ for $\nu$-a.e. $x$, and
$P^s(\operatorname{supp}\nu)>0$.
(b) If $P^s(\operatorname{supp}\nu)=0$, then $r^{-s}C_\nu(r)\to\infty$ as $r\to0$.

*Proof.* (a) By Fatou, $\int\liminf_ir_i^{-s}\nu(B(x,r_i))\,d\nu(x)\le\liminf_ir_i^{-s}C_\nu(r_i)\le M$. Hence
$\Theta^s_*(\nu,x)\le2^{-s}\liminf_ir_i^{-s}\nu(B(x,r_i))<\infty$ $\nu$-a.e.
Measurability: $x\mapsto\nu(B(x,r))$ is upper semicontinuous, and $r\mapsto\nu(B(x,r))$ is right-continuous. So the liminf
over $r\to0$ may be taken over rational $r$, and $\Theta^s_*$ is Borel.
Let $A_L=\{x\in\operatorname{supp}\nu:\Theta^s_*(\nu,x)\le L\}$. Then $\nu(A_L)\uparrow\nu(\mathbb R)>0$, so $\nu(A_L)>0$ for
some $L$. The density theorem (NOTE §2.3 (1)) gives $P^s(A_L)\ge c\,\nu(A_L)/L>0$, and $A_L\subseteq\operatorname{supp}\nu$.
(b) If $P^s(\operatorname{supp}\nu)=0$, then $\nu(A_L)\le c^{-1}LP^s(A_L)=0$ for every $L$, so $\Theta^s_*=\infty$ $\nu$-a.e.
Along any $r_i\to0$, Fatou gives $\liminf_ir_i^{-s}C_\nu(r_i)\ge\int2^s\Theta^s_*\,d\nu=\infty$. ∎

**Overlap counts.** For $n\ge0$ let $k(n)=\min\{k:b^k\le a^n\}$, so $b^{k(n)}\in(ba^n,a^n]$. Let $\mathcal Q_n$ be the
$2^{n+k(n)}$ rectangles $f_{a,u}[0,1]\times f_{b,v}[0,1]$, $|u|=n$, $|v|=k(n)$. Each has $\eta$-mass
$2^{-n-k(n)}\in(\tfrac12a^{ns},a^{ns}]$ (because $2^{-k(n)}=(b^{k(n)})^{d_b}$) and $\operatorname{diam}\Pi(Q)\le2a^n$.
For $p\in E$ put $M_n(p):=\#\{Q\in\mathcal Q_n:\operatorname{dist}(\Pi Q,\Pi p)\le a^n\}$. Then
$$\nu(B(\Pi p,a^n))\le a^{ns}M_n(p),\qquad \nu(B(\Pi p,3a^n))\ge\tfrac12a^{ns}M_n(p).\tag{4.1}$$
(The rectangles are $\eta$-almost disjoint; those counted in $M_n(p)$ project into $B(\Pi p,3a^n)$.) Taking expectations,
$a^{-ns}C_\nu(a^n)\le E_\eta M_n\le 2a^{-ns}C_\nu(3a^n)$.

**Lemma 4.2 (tightness suffices).** If $\limsup_n\eta\{M_n\le L\}=c>0$ for some $L$, then $P^s(K)>0$.

*Proof.* $\eta(M_n\le L\text{ i.o.})\ge\limsup_n\eta(M_n\le L)=c$ (reverse Fatou). On that event (4.1) gives
$\Theta^s_*(\nu,\Pi p)\le2^{-s}L$. Let $A=\{x\in K:\Theta^s_*(\nu,x)\le2^{-s}L\}$ (Borel). Then
$\nu(A)=\eta(\Pi^{-1}A)\ge c$, and the density theorem gives $P^s(A)>0$. ∎

So it suffices to show either $\liminf_n a^{-ns}C_\nu(a^n)<\infty$, or merely that $M_n$ does not tend to $\infty$ in
$\eta$-probability.

## 5. Theorem A: almost every parameter [proved]

**Theorem A.** Let $a\in(0,1/2)$ and let $I=[b_1,b_2]\subset(0,1/2)$ with $\sigma_+:=d_a+d_{b_2}<1$. Put $c_1:=1-2b_2$ and
fix an integer $m\ge4/c_1$. For $b\in I$ let $\nu_b:=\mu_a*(\mu_b\circ S_{b^m}^{-1})$ and $s(b)=d_a+d_b$. Then for every
$r\in(0,1/2]$
$$\Phi(r):=\int_IC_{\nu_b}(r)\,r^{-s(b)}\,db\ \le\ C_A<\infty ,\tag{5.1}$$
with $C_A$ depending only on $a,b_1,b_2,m$ (explicit in 5.3). Consequently, for Lebesgue-a.e. $b\in I$:
$\liminf_{r\to0}r^{-s(b)}C_{\nu_b}(r)<\infty$, $P^{s(b)}(C_a+b^mC_b)>0$, and therefore $P^{s(b)}(C_a+C_b)>0$.

**Corollary A.** (i) For every $a\in(0,1/2)$, $P^{d_a+d_b}(C_a+C_b)>0$ for Lebesgue-a.e. $b\in(0,b^*(a))$, where
$b^*(a)=2^{-1/(1-d_a)}$ is defined by $d_a+d_{b^*}=1$. (ii) $P^s(C_a+C_b)>0$ for Lebesgue-a.e. $(a,b)$ in the open region
$\{0<a,b<1/2:\ d_a+d_b<1\}$. (iii) The same holds with $a$ and $b$ exchanged.

*Proof of the corollary.* (i) Cover $(0,b^*(a))$ by countably many intervals $I$ as in Theorem A. (ii) For each $m$ the
function $(a,b)\mapsto\liminf_iC_{\nu^{(m)}_{a,b}}(r_i)r_i^{-s(a,b)}$ is Borel (Tonelli, as in 5.4). The bad set is contained
in the Borel set where these are $=\infty$ for all $m$. By (i) every $a$-section of that set is null, so by Tonelli it is
2-dimensionally null. (iii) Symmetric argument with $a^mC_a+C_b\subseteq C_a+C_b$. ∎

### 5.1 Transversality for all digit sequences

Fix $\varepsilon$ (hence $A$) and $\varepsilon'$ with $K<\infty$. Put $\varphi(b):=A+b^mB_b=A+b^{m+K}h_b$, $b\in I$.

**Lemma 5.1.** $\varphi$ is $C^1$ and strictly monotone on $I$. For all $b\in I$,
$|\varphi'(b)|\ge c_1(m+K)\,|b^mB_b|$.

*Proof.* $\varphi'(b)=b^{m+K-1}\big[(m+K)h_b+b\,\partial_bh_b\big]$. By (F3), $|h_b|\ge c_1$ and
$b|\partial_bh_b|\le2b/(1-b)\le2$ for $b\le1/2$. Since $(m+K)c_1\ge mc_1\ge4$, the bracket has modulus
$\ge(m+K)c_1-2\ge(m+K)c_1/2$, and its sign is that of $h_b$. That sign is constant on $I$ because $h_b$ is continuous and never
zero. Finally $b^{m+K-1}\ge b^{m+K}|h_b|/b=|b^mB_b|/b\ge2|b^mB_b|$. ∎

**Lemma 5.2.** If $|A|\ge2r$, then $S:=\{b\in I:|\varphi(b)|\le r\}$ is an interval (possibly empty) with
$|S|\le\dfrac{4r}{c_1(m+K)|A|}$, and $S\subseteq T_K(A):=\{b\in I:\ |A|/2\le b^{m+K}\le 3|A|/(2c_1)\}$.

*Proof.* $S$ is an interval because $\varphi$ is monotone. On $S$, $|A|/2\le|A|-r\le|b^mB_b|\le|A|+r\le3|A|/2$. By Lemma 5.1,
$|\varphi'|\ge c_1(m+K)|A|/2$ on $S$, and by the mean value theorem $|S|\,c_1(m+K)|A|/2\le2r$. Also
$b^{m+K}\ge|b^mB_b|\ge|A|/2$ and $c_1b^{m+K}\le|b^mB_b|\le3|A|/2$. ∎

### 5.2 Counting the admissible $K$

Let $\ell_i=\log(1/b_i)$, so $\ell_1>\ell_2>\log2$, and $C_3:=3/(2c_1)$.

**Lemma 5.3.** For every $A$ with $0<|A|\le1$: $\displaystyle\sum_{k\ge0:\,T_k(A)\ne\emptyset}\frac1{m+k}\le C_4:=
\frac{\ell_1}{\ell_2}\Big(1+\frac{\log2+\ell_2+\log C_3}{m\ell_1}\Big)$.

*Proof.* Put $N=m+k$ and $\Lambda=\log(1/|A|)\ge0$. $T_k(A)\ne\emptyset$ forces $b_2^N\ge|A|/2$ and $b_1^N\le C_3|A|$, i.e.
$N\in[N_0,N_1]$ with $N_0:=\max(m,(\Lambda-\log C_3)/\ell_1)$ and $N_1:=(\Lambda+\log2)/\ell_2$. The sum is at most
$(N_1-N_0+1)/N_0\le(N_1+1)/N_0$.
If $(\Lambda-\log C_3)/\ell_1\ge m$, then
$(N_1+1)/N_0=\frac{\ell_1}{\ell_2}\cdot\frac{\Lambda+\log2+\ell_2}{\Lambda-\log C_3}\le C_4$, using $\Lambda-\log C_3\ge m\ell_1$.
Otherwise $N_0=m$, $\Lambda<\log C_3+m\ell_1$, and $(N_1+1)/m\le(\log C_3+m\ell_1+\log2+\ell_2)/(m\ell_2)=C_4$. ∎

### 5.3 Proof of (5.1)

By (1.1) and Tonelli, $\Phi(r)=\mathbb E\int_I\mathbf 1\{|A+b^mB_b|\le r\}r^{-s(b)}\,db$. The integrand is jointly Borel in
$(b,\varepsilon,\varepsilon')$. Split according to $|A|<2r$ ($\Phi_1$) and $|A|\ge2r$ ($\Phi_2$). Let $d_+=d_{b_2}=\max_Id_b$.

*$\Phi_1$.* If $|A|<2r$ and $|A+b^mB_b|\le r$, then $|b^mB_b|<3r$, and $|b^mB_b|\ge c_1b^{m+K}$. For fixed $b$, $A$ and $B_b$
are independent, so by (F1), (F2):
$P(|A|<2r)\le P(a^J<\tfrac{2r}{1-2a})\le(\tfrac{2r}{1-2a})^{d_a}$ and
$P(c_1b^{m+K}<3r)\le(\tfrac{3r}{c_1b^m})^{d_b}$. Hence
$$\Phi_1\le\int_I\Big(\frac2{1-2a}\Big)^{d_a}\Big(\frac3{c_1b_1^m}\Big)^{d_b}db\le\frac{6|I|}{(1-2a)c_1b_1^m}.$$
(Both bases are $\ge1$ and both exponents are $\le1$.)

*$\Phi_2$.* Condition on $\varepsilon$ with $|A|\ge2r$, and on $K=k$, which has probability $2^{-k-1}$. By Lemma 5.2, for every
continuation of $\varepsilon'$ the $b$-set lies in $T_k(A)$ and has length $\le4r/(c_1(m+k)|A|)$. Hence
$$\mathbb E_{\varepsilon'}\!\int_I\mathbf 1\{|\varphi|\le r\}r^{-s(b)}db\le\sum_{k:T_k(A)\neq\emptyset}2^{-k-1}\frac{4r}{c_1(m+k)|A|}
\sup_{b\in T_k(A)}r^{-s(b)} .$$
For $b\in T_k(A)$ use the identity $2^{-k}=b^{kd_b}$ and $b^k\le3|A|/(2c_1b^m)\le C_2|A|$ with $C_2:=3/(2c_1b_1^m)\ge1$:
$$2^{-k}r^{-s(b)}=r^{-d_a}(b^k/r)^{d_b}\le r^{-d_a}(C_2|A|/r)^{d_+}\qquad(C_2|A|/r\ge1).$$
With Lemma 5.3,
$$\mathbb E_{\varepsilon'}[\cdots]\le\frac{2C_2^{d_+}C_4}{c_1}\Big(\frac r{|A|}\Big)^{1-d_+}r^{-d_a}.$$
Now average over $\varepsilon$. On $\{J=j,|A|\ge2r\}$ we have $a^j\ge|A|\ge\max(2r,(1-2a)a^j)$. With $j_r=\max\{j:a^j\ge2r\}\ge0$
and $2^{-j}=a^{jd_a}$:
$$\mathbb E\Big[\Big(\tfrac r{|A|}\Big)^{1-d_+};|A|\ge2r\Big]\le\frac{1}{1-2a}\sum_{j=0}^{j_r}2^{-j-1}\Big(\frac r{a^j}\Big)^{1-d_+}
=\frac{r^{1-d_+}}{2(1-2a)}\sum_{j=0}^{j_r}\big(a^{-(1-\sigma_+)}\big)^j\le\frac{r^{1-d_+}(2r)^{-(1-\sigma_+)}}{2(1-2a)(1-a^{1-\sigma_+})}
\le\frac{r^{d_a}}{2(1-2a)(1-a^{1-\sigma_+})}.$$
Here $\sigma_+<1$ makes the geometric sum dominated by its last term, and $a^{-j_r}\le1/(2r)$. Therefore
$$\Phi_2\le\frac{C_2^{d_+}C_4}{c_1(1-2a)(1-a^{1-\sigma_+})},\qquad C_A:=\frac{6|I|}{(1-2a)c_1b_1^m}+\frac{C_2^{d_+}C_4}{c_1(1-2a)(1-a^{1-\sigma_+})}. \qquad∎$$

### 5.4 Conclusion of Theorem A

Let $r_i=2^{-i-1}$ and $F_i(b)=C_{\nu_b}(r_i)r_i^{-s(b)}$; each $F_i$ is Borel by Tonelli. Fatou and (5.1) give
$\int_I\liminf_iF_i\,db\le C_A$, so $\liminf_iF_i(b)<\infty$ for a.e. $b\in I$. For such $b$, Lemma 4.1(a), applied to $\nu_b$
along a subsequence, gives $P^{s(b)}(\operatorname{supp}\nu_b)>0$. Here
$\operatorname{supp}\nu_b=C_a+b^mC_b\subseteq C_a+C_b$, since $b^mC_b=f_{b,0}^{\circ m}(C_b)\subseteq C_b$. ∎

**Remarks.** (1) With $m=0$ the argument breaks: for $\varepsilon'\equiv1$, $B_b\equiv1$ does not depend on $b$, and
$A+B_b\equiv0$ for $\varepsilon\equiv-1$. The factor $b^m$ restores transversality uniformly, at the price of replacing $C_b$
by its subcopy $b^mC_b$, which is harmless for a lower bound.
(2) Irrationality is not used. The conclusion fails on the countable set $\{b:\log b/\log a\in\mathbb Q\}$ (Prop. 3.2), which is
consistent.
(3) Known analogue: with $\lambda$ as parameter and $(a,b)$ fixed, $\int_{\lambda_0}^{\lambda_1}C_{\nu^\lambda}(r)\,d\lambda\lesssim r^s$
follows from $\mathrm{Leb}\{\lambda:|x+\lambda y|\le r\}\le2r/|y|$. Hence $P^s(C_a+\lambda C_b)>0$ for a.e. $\lambda$; this is
PSS 2000. The bad $\lambda$-set is null and invariant under $\lambda\mapsto\lambda a^nb^{m'}$ ($n,m'\in\mathbb Z$), because
$C_a+\lambda a^nb^{-m'}C_b\supseteq a^n(C_a+\lambda C_b)$ for $n,m'\ge0$. That alone does not reach $\lambda=1$ (NOTE F3).
Theorem A instead varies $b$, using $\lambda=b^m$ on the curve $\lambda=b^m$.
(4) Novelty: the method is the Peres–Simon–Solomyak transversality/Fatou method. The application to $C_a+C_b$ at $\lambda=1$
via the subcopy trick has not been found in the literature (NOTE 3.5); a literature check is pending.
