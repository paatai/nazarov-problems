# Constructor A — turan-constant (P004-Q5)

Mechanism: Hadamard factorisation + Langer's zero count (refining Nazarov's "Case 1" of Thm 1.5), with Chebyshev's inequality
for the near-zero polynomial and a factorisation window pushed to infinity; numerics on the exact extremal problem for small $n$.
Notation as in NOTE.md §2: $p(t)=\sum_{k=1}^nc_ke^{i\lambda_kt}$ ($c_k\in\mathbb C$, $\lambda_k\in\mathbb R$), spread
$\Lambda=\max\lambda_k-\min\lambda_k$, intervals $J\subset I$, $\ell=|J|$, $L=|I|$, $r=L/\ell\ge1$,
$\rho(r)=2r-1+2\sqrt{r^2-r}$ (so $T_m(2r-1)\le\rho(r)^m\le 2T_m(2r-1)$ and $\rho(r)\le4r-2$).

## 0. Summary
- **TC1** [proved, §1]: $M_2(r)=2r-1$; hence $A_2=2$.
- **Theorem A** [proved, §2]: for every $p\in\mathcal E_n$, $J\subset I$ and $\theta\in(0,\frac12]$,
  $$\sup_I|p|\le(4r)^{n-1}\exp\Bigl\{6.4\,\theta\,(n-1)+\Lambda L\Bigl(2.3+\tfrac2\pi\log\bigl(1+\tfrac1{4\theta}\bigr)\Bigr)\Bigr\}\sup_J|p|.$$
  Corollary A1: if $\Lambda|I|\le\kappa(n-1)$, $\kappa\le\frac12$, then $\sup_I|p|\le(A(\kappa)\,r)^{n-1}\sup_J|p|$ with
  $A(\kappa)=4\exp\{\kappa(8.7+\frac2\pi\log(1+\frac1{4\kappa}))\}$, for all $n$ and all $r$. With the polynomial examples
  ($\Lambda\to0$): $4\cdot2^{-1/(n-1)}\le A_n(\kappa)\le A(\kappa)$, so $\lim_{\kappa\to0}A_\infty(\kappa)=4$ (answers S2).
- **Theorem A′** [proved, §3]: for each fixed $r>1$, $\lim_{\kappa\to0}\limsup_{n}M_n(r;\kappa)^{1/(n-1)}=\rho(r)$
  (sharp Remez growth rate for every ratio, in the polynomial-like regime).

## 1. The case n = 2 (TC1) [proved]
Let $p=c_1e^{i\lambda_1t}+c_2e^{i\lambda_2t}$, $\omega=\lambda_2-\lambda_1>0$ (if $c_1c_2=0$, $|p|$ is constant). Replacing $p$
by $e^{-i(\lambda_1+\lambda_2)t/2}p$ (same modulus on $\mathbb R$) we may assume $p=\alpha e^{-i\omega t/2}+\beta e^{i\omega t/2}$.
Fix $x_0\in I$ with $p(x_0)\neq0$ and $|\xi|=1$ with $\xi p(x_0)=|p(x_0)|$. Then $q=\mathrm{Re}(\xi p)$ is real,
$q(t)=A\cos(\omega t/2)+B\sin(\omega t/2)=R\cos(\omega t/2-\phi)$, $|q|\le|p|$ on $\mathbb R$, $q(x_0)=|p(x_0)|$; so
$|p(x_0)|/\sup_J|p|\le|q(x_0)|/\sup_J|q|$. In the variable $v=\omega t/2-\phi$ the intervals $J\subset I$ become intervals
$V_J\subset V_I$ of lengths $h=\omega\ell/2$ and $rh$. It suffices to prove:

**Lemma 1.1.** For intervals $V_J\subset V_I$ of lengths $h$ and $rh$: $\sup_{V_I}|\cos|\le(2r-1)\sup_{V_J}|\cos|$.

*Proof.* Let $Z=\frac\pi2+\pi\mathbb Z$, $d(v)=\mathrm{dist}(v,Z)\in[0,\frac\pi2]$; then $|\cos v|=\sin d(v)$ and $d$ is
1-Lipschitz. If $h\ge\pi$, $V_J$ contains a point of $\pi\mathbb Z$ and the right side is $\ge1$. Let $h<\pi$ and
$w=\sup_{V_J}d$; the set $\{d<h/2\}$ is a union of open intervals of length $h$, none of which contains the closed interval
$V_J$ of length $h$, so $w\ge h/2$; and $\sup_{V_J}|\cos|=\sin w$. Every $v\in V_I$ is within $(r-1)h\le2(r-1)w$ of $V_J$,
so $d(v)\le w+2(r-1)w=sw$ with $s=2r-1\ge1$; also $d(v)\le\pi/2$. If $sw\le\pi/2$: by concavity of $\sin$ on $[0,\pi]$,
$\sin(sw)/(sw)\le\sin(w)/w$, i.e. $\sin d(v)\le\sin(sw)\le s\sin w$. If $sw>\pi/2$: $\sin d(v)\le1<\frac2\pi sw\le s\sin w$
(Jordan's inequality $\sin w\ge2w/\pi$ on $[0,\pi/2]$). $\square$

Lower bound: on $J=[0,\ell]$, $I=[0,L]$, $p_\varepsilon(t)=\frac2\ell\cdot\frac{e^{i\varepsilon t}-1}{i\varepsilon}-1\to\frac{2t}\ell-1$
uniformly on $I$, and $\sup_I|2t/\ell-1|=2r-1$, $\sup_J=1$. Hence $M_2(r)=2r-1$ and $A_2=\sup_r(2r-1)/r=2$ (not attained). $\square$

## 2. Theorem A (polynomial-like regime) [proved]

### 2.1 Tools (with hypotheses)
- (H) Hadamard factorisation. An entire function $f\not\equiv0$ of order $\le1$ can be written
  $f(z)=z^{m_0}e^{\alpha+\beta_0z}\prod_{j}E_1(z/z_j)$, $E_1(u)=(1-u)e^u$, product over the nonzero zeros (with multiplicity),
  absolutely and locally uniformly convergent, provided $\sum_j|z_j|^{-2}<\infty$ (true for order $\le1$). [If the genus is 0,
  $\prod E_0(z/z_j)=e^{-z\sum1/z_j}\prod E_1(z/z_j)$, so this form always holds.] Our $p$ satisfies
  $|p(x+iy)|\le\sum_k|c_k|e^{\max_k|\lambda_k||y|}$: exponential type, order $\le1$.
- (L) Langer's lemma (Nazarov 1993, Lemma 1.3): if $0=\lambda_1<\dots<\lambda_n=\Lambda$, all $c_k\ne0$, then every open vertical
  strip of width $\Delta$ contains at most $(n-1)+\Lambda\Delta/(2\pi)$ zeros of $p$ (with multiplicity). Consequently, for every
  $a\in\mathbb R$, $x>0$: $\#\{j:|\mathrm{Re}\,z_j-a|\le x\}\le n-1+\Lambda x/\pi$ (apply (L) to width $2x+2\epsilon$, let $\epsilon\to0$).
- (L′) From the proof of (L): along any vertical segment $\{x_*+is:\ s\in[s_1,s_2]\}$ free of zeros of $p$, a continuous
  branch of $\arg p$ has total increment of modulus $\le\pi(n-1)$. [Proof as in Nazarov: choose $|\xi|=1$ with
  $q(s)=\mathrm{Im}(\bar\xi p(x_*+is))$ vanishing at $s_1$; $q(s)=\sum_k\mathrm{Im}(\bar\xi c_ke^{i\lambda_kx_*})e^{-\lambda_ks}$ is a real
  exponential sum with $n$ distinct real exponents, hence either $q\equiv0$ (then $\arg p$ is constant) or $q$ has at most
  $n-1$ real zeros with multiplicity (Pólya–Szegő, Part V, Probl. 75); these split $[s_1,s_2]$ into at most $n-1$ closed
  pieces, on each of which $p$ stays in a closed half-plane bounded by $\xi\mathbb R$ and avoids 0, so $\arg p$ varies by
  $\le\pi$ on each piece.]
- (C) Chebyshev's inequality: if $P$ is a polynomial of degree $\le m$ with complex coefficients and $|P|\le1$ on
  $[a-\ell/2,a+\ell/2]$, then $|P(x)|\le T_m(2|x-a|/\ell)$ for real $|x-a|\ge\ell/2$ (real case classical; complex case:
  apply it to $\mathrm{Re}(\xi P)$ with $\xi P(x)=|P(x)|$). As every $x\in I$ has $|x-a|\le L-\ell/2$ when $a$ is the centre of
  $J\subset I$: $\sup_I|P|\le T_m(2r-1)\sup_J|P|\le\rho(r)^m\sup_J|P|\le(4r)^m\sup_J|P|$.

### 2.2 Reductions
$|p|$ on $\mathbb R$ and the zero set of $p$ are unchanged by $p\mapsto e^{-i\lambda_1t}p$ and by real translations
$t\mapsto t+c$ (which keep the frequencies). Terms with $c_k=0$ are dropped (this decreases $n$ and only strengthens the
claim, since all terms of the bound are nondecreasing in $n$). So assume $n\ge2$, all $c_k\ne0$, $0=\lambda_1<\dots<\lambda_n=\Lambda$,
$I=[-L/2,L/2]$, $J=[a-\ell/2,a+\ell/2]\subset I$. Fix $\theta\in(0,\frac12]$ and put $W=L/(2\theta)\ge L$.

### 2.3 Factorisation
Let $\{z_j\}$ be the zeros of $p$, $\mathcal N=\{j:|\mathrm{Re}\,z_j|\le W\}$ (finite by (L)), $\mathcal F$ the others,
$N=\#\mathcal N\le n-1+\Lambda W/\pi$. Regrouping (H) (for $j\in\mathcal N$, $z_j\ne0$: $E_1(z/z_j)=-z_j^{-1}(z-z_j)e^{z/z_j}$):
$$p(z)=C\,e^{\beta z}\,Q(z)\,R(z),\qquad Q(z)=\prod_{j\in\mathcal N}(z-z_j),\qquad R(z)=\prod_{j\in\mathcal F}E_1(z/z_j),$$
$C\ne0$, $\beta\in\mathbb C$. Then
$$\frac{\sup_I|p|}{\sup_J|p|}\le\frac{\sup_I|Q|}{\sup_J|Q|}\cdot\exp\bigl\{|\mathrm{Re}\,\beta|\,L+\mathrm{osc}_I\log|R|\bigr\}\qquad(2.1)$$
because $\sup_J|QG|\ge\sup_J|Q|\inf_J|G|$, $\sup_I|QG|\le\sup_I|Q|\sup_I|G|$ for $G=Ce^{\beta z}R$, $J\subset I$, and
$\log|G(x)|=\log|C|+x\,\mathrm{Re}\,\beta+\log|R(x)|$ for real $x$.

### 2.4 The far zeros
**Lemma 2.1.** $\Sigma_W:=\sum_{j\in\mathcal F}|\mathrm{Re}\,z_j|^{-2}\le\frac{n-1}{W^2}+\frac{2\Lambda}{\pi W}$.

*Proof.* $\mathcal N(x):=\#\{j:|\mathrm{Re}\,z_j|\le x\}\le n-1+\Lambda x/\pi$ by (L). For $X>W$, Stieltjes integration by parts gives
$\int_{(W,X]}x^{-2}d\mathcal N=X^{-2}\mathcal N(X)-W^{-2}\mathcal N(W)+\int_W^X2x^{-3}\mathcal N(x)\,dx
\le\frac{n-1}{X^2}+\frac{\Lambda}{\pi X}+(n-1)(W^{-2}-X^{-2})+\frac{2\Lambda}\pi(W^{-1}-X^{-1})$. Let $X\to\infty$. $\square$

For $|\mathrm{Re}\,z|\le W'<W$ and $j\in\mathcal F$: $|z_j|\ge|\mathrm{Re}\,z_j|$ and $|z-z_j|\ge|\mathrm{Re}\,z_j|-W'\ge(1-W'/W)|\mathrm{Re}\,z_j|$, so
$$\Bigl|\frac{R'}{R}(z)\Bigr|=\Bigl|\sum_{j\in\mathcal F}\frac{z}{z_j(z-z_j)}\Bigr|\le\frac{|z|\,\Sigma_W}{1-W'/W}.\qquad(2.2)$$
(Termwise logarithmic differentiation is legitimate: locally uniform convergence of the product away from its zeros.)
With $W'=L/2=\theta W$, integrating (2.2) along $I$ (where $R\ne0$) from the centre $0$:
$$\mathrm{osc}_I\log|R|\le\frac{\Sigma_W}{1-\theta}\cdot2\int_0^{L/2}x\,dx=\frac{\theta^2W^2\Sigma_W}{1-\theta}
\le\frac{\theta^2}{1-\theta}(n-1)+\frac{\theta}{1-\theta}\cdot\frac{\Lambda L}{\pi}.\qquad(2.3)$$

### 2.5 The exponential factor
Let $\eta\in(0,W)$ and pick $x_*\in(-\eta,\eta)$ such that the line $\mathrm{Re}\,z=x_*$ contains no zero of $p$ (zeros are
countable). For $\omega>0$ consider the segment $\sigma=\{x_*+is:|s|\le\omega\}$. Along $\sigma$:
$\Delta\arg p=\Delta\arg e^{\beta z}+\Delta\arg Q+\Delta\arg R$ with $\Delta\arg e^{\beta z}=2\omega\,\mathrm{Re}\,\beta$;
$|\Delta\arg Q|<\pi N$ (each factor $z-z_j$, $z_j\notin\sigma$, turns by less than $\pi$);
$|\Delta\arg R|\le\int_{-\omega}^{\omega}|R'/R(x_*+is)|\,ds\le\frac{\Sigma_W}{1-\eta/W}\int_{-\omega}^{\omega}(\eta+|s|)ds$ by (2.2) with $W'=\eta$;
and $|\Delta\arg p|\le\pi(n-1)$ by (L′). Letting $\eta\to0$ ($\beta$ does not depend on $x_*$):
$$2\omega|\mathrm{Re}\,\beta|\le\pi(n-1+N)+\Sigma_W\,\omega^2\quad\forall\omega>0\ \Longrightarrow\ |\mathrm{Re}\,\beta|\le\sqrt{\pi(n-1+N)\Sigma_W}.$$
With $u=n-1$, $v=\Lambda W/\pi=\frac{\Lambda L}{2\pi\theta}$, $N\le u+v$, $W^2\Sigma_W\le u+2v$, and $L=2\theta W$:
$$|\mathrm{Re}\,\beta|\,L\le2\theta\sqrt{\pi(2u+v)(u+2v)}\le3\sqrt\pi\,\theta(u+v)=3\sqrt\pi\,\theta(n-1)+\frac{3}{2\sqrt\pi}\Lambda L.\qquad(2.4)$$

### 2.6 The near zeros
Let $d_j=|\mathrm{Re}\,z_j-a|$ ($a$ = centre of $J$). Split $\mathcal N=\mathcal N_1\sqcup\mathcal N_2$, $\mathcal N_1=\{j\in\mathcal N:d_j<\ell\}$,
$N_1=\#\mathcal N_1\le n-1+\Lambda\ell/\pi$ (by (L) centred at $a$), $Q=Q_1Q_2$ accordingly.
- By (C): $\sup_I|Q_1|\le(4r)^{N_1}\sup_J|Q_1|$.
- For $j\in\mathcal N_2$, $x\in I$, $y\in J$: $|y-z_j|\ge d_j-\ell/2\ge d_j/2$ and $|x-y|\le L$, so
  $\frac{|x-z_j|}{|y-z_j|}\le1+\frac{|x-y|}{|y-z_j|}\le1+\frac{2L}{d_j}\ (\le1+2r\le4r)$.
Hence $\frac{\sup_I|Q|}{\sup_J|Q|}\le\frac{\sup_I|Q_1|}{\sup_J|Q_1|}\cdot\frac{\sup_I|Q_2|}{\inf_J|Q_2|}\le(4r)^{N_1}\prod_{j\in\mathcal N_2}(1+2L/d_j)$.
Order the $d_j$ ($j\in\mathcal N$) increasingly: $d_{(1)}\le\dots\le d_{(N)}$; $\mathcal N_1$ = the first $N_1$. By (L) centred at
$a$, $d_{(i)}\ge\pi(i-n+1)/\Lambda$. Charging $\log(4r)$ to each of the indices $i\le\max(N_1,n-1)$ and
$\log(1+\frac{2\Lambda L}{\pi(i-n+1)})$ to each index $i>\max(N_1,n-1)$:
$$\log\frac{\sup_I|Q|}{\sup_J|Q|}\le(n-1)\log(4r)+(N_1-n+1)^+\log(4r)+\sum_{k=1}^{N-n+1}\log\Bigl(1+\frac{2\Lambda L}{\pi k}\Bigr).$$
Now $(N_1-n+1)^+\log(4r)\le\frac{\Lambda\ell}{\pi}\log(4r)=\frac{\Lambda L}{\pi}\frac{\log4r}{r}\le\frac{\log4}{\pi}\Lambda L$ ($\frac{\log4r}{r}$ decreases on
$[1,\infty)$), and with $b=\frac{2\Lambda L}\pi$, $M=\frac{\Lambda W}\pi\ge N-n+1$, $\frac Mb=\frac1{4\theta}$ (monotone comparison with an integral):
$\sum_{k\le M}\log(1+\frac bk)\le\int_0^M\log(1+\frac bx)dx=M\log(1+\frac bM)+b\log(1+\frac Mb)\le b\bigl(1+\log(1+\frac1{4\theta})\bigr)$. So
$$\log\frac{\sup_I|Q|}{\sup_J|Q|}\le(n-1)\log(4r)+\Lambda L\Bigl(\frac{\log4+2}{\pi}+\frac2\pi\log\Bigl(1+\frac1{4\theta}\Bigr)\Bigr).\qquad(2.5)$$

### 2.7 Conclusion
Insert (2.3), (2.4), (2.5) into (2.1), use $\frac{\theta^2}{1-\theta}\le\theta$ and $\frac{\theta}{1-\theta}\le1$ for $\theta\le\frac12$:
$$\log\frac{\sup_I|p|}{\sup_J|p|}\le(n-1)\log(4r)+(3\sqrt\pi+1)\theta(n-1)+\Lambda L\Bigl(\frac{\log4+3}{\pi}+\frac3{2\sqrt\pi}+\frac2\pi\log\bigl(1+\tfrac1{4\theta}\bigr)\Bigr),$$
and $3\sqrt\pi+1<6.32$, $\frac{\log4+3}\pi+\frac3{2\sqrt\pi}<1.397+0.847<2.25$. This is Theorem A. For Corollary A1 take
$\theta=\kappa$ and $\Lambda L\le\kappa(n-1)$: exponent $\le(n-1)\kappa(6.4+2.3+\frac2\pi\log(1+\frac1{4\kappa}))$. $\square$

Remarks. (i) Nothing in the bound depends on $r$ except $(4r)^{n-1}$ (the only $r$-dependence elsewhere,
$\frac{\log 4r}{r}$, is bounded). (ii) The theorem is useful only when $\Lambda|I|=O(n)$; for $\Lambda|I|\le0.03(n-1)$ it
already beats Turán's $2e$ (take $\theta=0.02$: $4e^{0.128+0.03\cdot(2.3+0.637\log 13.5)}\approx 4e^{0.247}<5.13<2e$).

## 3. Theorem A′ (sharp growth rate for each fixed ratio) [proved]
Fix $r>1$ and put $s=\frac12+\frac{r}{\rho(r)-1}\ (\ge1)$. Repeat §2.6 with $\mathcal N_1=\{d_j<s\ell\}$, $N_1\le n-1+\Lambda s\ell/\pi$.
For $j\in\mathcal N_2$: $|y-z_j|\ge d_j-\ell/2\ge(s-\frac12)\ell$ and also $\ge d_j/2$, so the factor is
$\le\min\{1+\frac{r}{s-1/2},\,1+\frac{2L}{d_j}\}=\min\{\rho(r),1+\frac{2L}{d_j}\}$. By (C) with $\rho(r)$ instead of $4r$:
$\log\frac{\sup_I|Q|}{\sup_J|Q|}\le(n-1)\log\rho(r)+\frac{\Lambda s\ell}{\pi}\log\rho(r)+\frac{2\Lambda L}{\pi}(1+\log(1+\frac1{4\theta}))$.
With (2.3), (2.4): $\log M_n(r;\kappa)\le(n-1)[\log\rho(r)+6.4\theta+\kappa c(r,\theta)]$, $c(r,\theta)$ finite. Take
$\theta=\sqrt\kappa$, $\kappa\to0$; together with $M_n(r;\kappa)\ge T_{n-1}(2r-1)\ge\frac12\rho(r)^{n-1}$ this gives Theorem A′. $\square$
