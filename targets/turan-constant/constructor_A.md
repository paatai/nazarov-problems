# Constructor A — turan-constant (P004-Q5)

Mechanism: Hadamard factorisation + Langer's zero count (refining Nazarov's "Case 1" of Thm 1.5), with Chebyshev's inequality
for the near-zero polynomial and a factorisation window pushed to infinity; numerics on the exact extremal problem for small $n$.
Notation as in NOTE.md §2: $p(t)=\sum_{k=1}^nc_ke^{i\lambda_kt}$ ($c_k\in\mathbb C$, $\lambda_k\in\mathbb R$), spread
$\Lambda=\max\lambda_k-\min\lambda_k$, intervals $J\subset I$, $\ell=|J|$, $L=|I|$, $r=L/\ell\ge1$,
$\rho(r)=2r-1+2\sqrt{r^2-r}$ (so $T_m(2r-1)\le\rho(r)^m\le 2T_m(2r-1)$ and $\rho(r)\le4r-2$).

## 0. Summary
Audit status (AUDIT.md, 2026-12-06):
- VERIFIED by both the hostile audit and the blind reconstruction: TC1, Theorem A, Corollary A1, Theorem A′.
- Hostile audit only, blind check pending: Theorem B and Proposition 6.1.
- The exact conjecture EC (S3) is FALSE for every $n\ge3$ (audit_hostile.md §6). This affects only the TC4 support
  claim and §5; no proved result depends on EC.

- **TC1** [proved, §1; VERIFIED]: $M_2(r)=2r-1$; hence $A_2=2$.
- **Theorem A** [proved, §2; VERIFIED]: for every $p\in\mathcal E_n$, $J\subset I$ and $\theta\in(0,\frac12]$ (and also for
  $\theta\in(\frac12,1]$, by the classical Turán lemma; see the end of §2.7),
  $$\sup_I|p|\le(4r)^{n-1}\exp\Bigl\{6.4\,\theta\,(n-1)+\Lambda L\Bigl(2.3+\tfrac2\pi\log\bigl(1+\tfrac1{4\theta}\bigr)\Bigr)\Bigr\}\sup_J|p|.$$
  Corollary A1: if $\Lambda|I|\le\kappa(n-1)$, $\kappa\le\frac12$, then $\sup_I|p|\le(A(\kappa)\,r)^{n-1}\sup_J|p|$ with
  $A(\kappa)=4\exp\{\kappa(8.7+\frac2\pi\log(1+\frac1{4\kappa}))\}$, for all $n$ and all $r$. With the polynomial examples
  ($\Lambda\to0$): $4\cdot2^{-1/(n-1)}\le A_n(\kappa)\le A(\kappa)$, so $\lim_{\kappa\to0}A_\infty(\kappa)=4$ (answers S2).
  [Corollary A1 VERIFIED.]
- **Theorem A′** [proved, §3; VERIFIED]: for each fixed $r>1$, $\lim_{\kappa\to0}\limsup_{n}M_n(r;\kappa)^{1/(n-1)}=\rho(r)$
  (sharp Remez growth rate for every ratio, in the polynomial-like regime).
- **Theorem B** [proved, §4; hostile audit VALID WITH FIXES, fixes applied; blind check pending]: the polynomial
  extremal is locally optimal. For fixed $n$ and $x$ outside $J=[-1,1]$, the best extrapolation constant satisfies
  $V(\lambda;x)=T_{n-1}(|x|)-\gamma_n(|x|)\sigma^2+O(\sigma^4)$, a two-sided estimate. Here
  $\gamma_n(x)=\frac{x(x^2-1)U_{n-2}(x)}{2n(n+1)}>0$ and $\sigma^2=\sum_k(\lambda_k-\bar\lambda)^2$. Hence
  $\sup_I|p|\le T_{n-1}(2r-1)\sup_J|p|$ whenever $\sigma(\lambda')|J|\le\varepsilon_0(n,r)$, where $\lambda'$ are the active
  frequencies of $p$. This is a local statement only.
- **TC4** [numerical, §5, corrected after audit]: EC held in every one of our runs, for $n=3,\dots,6$ and
  $r\in\{1.1,2,5\}$. EC fails for $r$ close to 1: violations are certified up to $r=1.06$ for $n=3$.
- **Proposition 6.1** [proved, §6.1; hostile audit VALID; blind check pending]: an $(n-1)$-cluster plus one outlier at
  distance $\omega$ with $\omega|J|\ge(2n-1)\pi+\delta|J|$ costs at most the factor $2M+1\le3M$, where $M$ is the
  cluster's own bound. So it costs nothing asymptotically. The threshold is conservative by about a factor 2, and the
  loss cannot be reduced to $M$ (§6.2).
- **Gap** (§6): the regime $\Lambda|I|\ge\kappa(n-1)$.
  - Smallest open case: Lemma O (§6.2), one outlier at intermediate distance, $\kappa n\lesssim\omega|I|\lesssim rn$.
  - General missing statement: Lemma Z (§6.3), a Remez inequality for entire functions whose zeros have
    discrepancy $\le m$ in vertical strips.
- The proofs of Theorems A and A′ use only order $\le1$, Langer's strip count and the vertical-argument bound. So they
  apply verbatim to the class $\mathcal Z_m(\Lambda)$ of §6.3, which contains the exponential sums with polynomial
  coefficients of total order $m+1$.

## 1. The case n = 2 (TC1) [proved; VERIFIED]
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

## 2. Theorem A (polynomial-like regime) [proved; VERIFIED]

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
$|\Delta\arg Q|\le\pi N$ (each factor $z-z_j$, $z_j\notin\sigma$, turns by less than $\pi$);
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

*The range $\theta\in(\frac12,1]$.* The proof above uses $\theta\le\frac12$. For $\theta\in(\frac12,1]$ the inequality of
Theorem A follows from the classical Turán lemma (NOTE §3): $\sup_I|p|\le(4er)^{n-1}\sup_J|p|\le(4r)^{n-1}e^{6.4\theta(n-1)}\sup_J|p|$,
since $6.4\theta>3.2>1$. This range is not used anywhere below.

Remarks.
- (i) Nothing in the bound depends on $r$ except $(4r)^{n-1}$. The only other $r$-dependence, $\frac{\log 4r}{r}$, is
  bounded.
- (ii) Comparison with Turán's inequality (NOTE §3 gives the precise statements and sources).
  - The classical Turán lemma gives the constant $4e$ for every $n$.
  - The first form of Turán's discrete inequality, $|S_0|\le n\{2e(m+n-1)/n\}^{n-1}\max_{m<k\le m+n}|S_k|$, gives
    $A_n\le2e\,n^{1/(n-1)}$. Hence $A_\infty\le2e$.
  - Theorem A is useful only when $\Lambda|I|=O(n)$. There it gives a constant below $2e$, and hence below
    $2e\,n^{1/(n-1)}$ for every $n$, whenever $\Lambda|I|\le0.057(n-1)$.
  - The optimal $\theta$ for given $\kappa$ solves $4\theta^2+\theta=\kappa/(3.2\pi)$, so $\theta\approx\kappa/10$. At
    $\kappa=0.057$, $\theta=0.00555$: $6.4\theta+\kappa\bigl(2.3+\frac2\pi\log(1+\frac1{4\theta})\bigr)=0.3056<1-\log2=0.3069$, i.e.
    $4e^{0.3056}=5.430<2e=5.437$.
  - The cruder choice $\theta=0.02$ gives the threshold $0.03(n-1)$: $4e^{0.247}<5.13$.

## 3. Theorem A′ (sharp growth rate for each fixed ratio) [proved; VERIFIED]
Fix $r>1$ and put $s=\max\{1,\frac12+\frac{r}{\rho(r)-1}\}$. Repeat §2.6 with $\mathcal N_1=\{d_j<s\ell\}$, $N_1\le n-1+\Lambda s\ell/\pi$.
For $j\in\mathcal N_2$: $|y-z_j|\ge d_j-\ell/2\ge(s-\frac12)\ell$ and also $\ge d_j/2$ (as $d_j\ge s\ell\ge\ell$), so the factor is
$\le\min\{1+\frac{r}{s-1/2},\,1+\frac{2L}{d_j}\}\le\min\{\rho(r),1+\frac{2L}{d_j}\}$. By (C) with $\rho(r)$ instead of $4r$:
$\log\frac{\sup_I|Q|}{\sup_J|Q|}\le(n-1)\log\rho(r)+\frac{\Lambda s\ell}{\pi}\log\rho(r)+\frac{2\Lambda L}{\pi}(1+\log(1+\frac1{4\theta}))$.
With (2.3), (2.4): $\log M_n(r;\kappa)\le(n-1)[\log\rho(r)+6.4\theta+\kappa c(r,\theta)]$, $c(r,\theta)$ finite. Take
$\theta=\sqrt\kappa$, $\kappa\to0$; together with $M_n(r;\kappa)\ge T_{n-1}(2r-1)\ge\frac12\rho(r)^{n-1}$ this gives Theorem A′. $\square$

## 4. Theorem B (local exactness of the polynomial extremal) [proved; hostile audit VALID WITH FIXES, fixes applied; blind check pending]
Normalise $J=[-1,1]$. For $\lambda\in\mathbb R^n$ put $\bar\lambda=\frac1n\sum\lambda_k$, $\sigma^2(\lambda)=\sum_k(\lambda_k-\bar\lambda)^2$ and
$V(\lambda;x)=\sup\{|p(x)|:\ p\in E_\lambda,\ \sup_J|p|\le1\}$, $E_\lambda=\mathrm{span}\{e^{i\lambda_kt}\}$. Let
$y_j=-\cos\frac{j\pi}{n-1}$ ($j=0,\dots,n-1$) be the extremal points of $T_{n-1}$ on $J$, $\ell_j$ the Lagrange basis
polynomials of these nodes, $\omega(x)=\prod_j(x-y_j)=2^{2-n}(x^2-1)U_{n-2}(x)$.

**Theorem B.** Fix $n\ge2$.

(a) For every $x>1$, as $\sigma(\lambda)\to0$ (distinct $\lambda$),
$$V(\lambda;x)=T_{n-1}(x)-\gamma_n(x)\,\sigma^2(\lambda)+O(\sigma^4(\lambda)),\qquad\gamma_n(x)=\frac{x(x^2-1)U_{n-2}(x)}{2n(n+1)}>0,$$
uniformly for $x$ in compact subsets of $(1,\infty)$. The upper bound comes from steps (1)–(5) below, the lower bound from
step (6). So to second order the deficit $T_{n-1}(x)-V(\lambda;x)$ depends on the frequencies only through $\sigma^2$.

(b) Consequently, for every $r>1$ there is $\epsilon_0(n,r)>0$ such that
$\sup_I|p|\le T_{n-1}(2r-1)\sup_J|p|$ for all $p\in\mathcal E_n$ and $J\subset I$ with $|I|=r|J|$ and $\sigma(\lambda')|J|\le\epsilon_0$.
Here $\lambda'$ is the vector of active frequencies of $p$: the distinct $\lambda_k$ with $c_k\ne0$. When $\sigma(\lambda')>0$
the inequality at the far end of $I$ is strict.

This is a local statement only. Globally, $M_n(r)>T_{n-1}(2r-1)$ for every $n\ge3$ and $r$ close to 1 (audit_hostile.md §6),
with spreads $\Lambda|J|\to\infty$ as $r\to1$.

*Proof.* (1) Basis and weights. Let $\phi_i^\lambda(t)=e^{it\cdot}[\lambda_1,\dots,\lambda_i]$ (divided differences, $i=1..n$),
entire in $(\lambda,t)$; for distinct $\lambda$ they span $E_\lambda$ (triangular relation with the $e^{i\lambda_kt}$), and
$\phi^0_i(t)=(it)^{i-1}/(i-1)!$. The matrix $G(\lambda)=[\phi^\lambda_i(y_j)]$ is invertible at $\lambda=0$ (scaled Vandermonde,
distinct $y_j$), hence for $|\lambda|\le\epsilon_1$, and the weights $w(\lambda;x)=G(\lambda)^{-1}\phi^\lambda(x)$ (column vectors)
satisfy $\sum_jw_j(\lambda;x)f(y_j)=f(x)$ for all $f\in E_\lambda$; they are continuous in $(\lambda,x)$, $w(0;x)=(\ell_j(x))_j$. Thus
$$V(\lambda;x)\le\textstyle\sum_j|w_j(\lambda;x)|.\qquad(4.1)$$
Since $E_{\lambda+c\mathbf1}=e^{ict}E_\lambda$, uniqueness gives $w_j(\lambda+c\mathbf1;x)=e^{ic(x-y_j)}w_j(\lambda;x)$, so $\sum_j|w_j|$ is
translation invariant and we may assume $\bar\lambda=0$, $\sigma=|\lambda|$.
(2) Second-order model of $E_\lambda$. $E_\lambda=\ker L_\lambda$, $L_\lambda=\prod_k(D-i\lambda_k)=D^n+\frac{\sigma^2}2D^{n-2}+\sum_{k\ge3}a_kD^{n-k}$
($a_1=-i\sum\lambda_k=0$, $a_2=-e_2(\lambda)=\sigma^2/2$, $|a_k|\le C|\lambda|^k$). For $P=\sum_{k<n}p_kt^k$ put
$R_P=-\frac{p_{n-2}}{n(n-1)}t^n-\frac{p_{n-1}}{n(n+1)}t^{n+1}$, so $D^nR_P=-D^{n-2}P$ and $L_\lambda(P+\frac{\sigma^2}2R_P)=O(|\lambda|^3)$
uniformly on $[-X,X]$. Let $f_P\in\ker L_\lambda$ have the same Cauchy data at $0$ as $P+\frac{\sigma^2}2R_P$; Grönwall for the
first-order system gives $f_P=P+\frac{\sigma^2}2R_P+O(|\lambda|^3)$ on $[-X,X]$.
(3) Expansion of the weights. Write $w_j=\ell_j(x)+\delta'_j$, $\delta'=o(1)$. Inserting $f_P$ in the reproducing identity and
using $\sum_j\ell_j(x)P(y_j)=P(x)$: $\sum_j\delta'_jP(y_j)=\frac{\sigma^2}2\bigl(R_P(x)-L[R_P](x)\bigr)-\frac{\sigma^2}2\sum_j\delta'_jR_P(y_j)+O(|\lambda|^3)$,
$L[\cdot]$ = interpolation at the $y_j$. Taking $P=\ell_k$ first gives $\delta'=O(|\lambda|^2)$, then
$\delta'_k=\frac{\sigma^2}2\delta_k(x)+O(|\lambda|^3)$ with real $\delta_k(x)$ defined by $\sum_j\delta_j(x)P(y_j)=R_P(x)-L[R_P](x)$ ($P\in\mathcal P_{n-1}$).
(4) Signs. For $x>1$: $\mathrm{sgn}\,\ell_j(x)=(-1)^{n-1-j}=T_{n-1}(y_j)$ and $\sum_j|\ell_j(x)|=\sum_jT_{n-1}(y_j)\ell_j(x)=T_{n-1}(x)$. For $x$ in a
compact $K\subset(1,\infty)$, $\min_j|\ell_j(x)|>0$, so $|w_j|=|\ell_j(x)|+\mathrm{sgn}(\ell_j(x))\frac{\sigma^2}2\delta_j(x)+O(\sigma^3)$ and
$$\textstyle\sum_j|w_j|=T_{n-1}(x)+\frac{\sigma^2}2\sum_jT_{n-1}(y_j)\delta_j(x)+O(\sigma^3)=T_{n-1}(x)+\frac{\sigma^2}2\bigl(R_T(x)-L[R_T](x)\bigr)+O(\sigma^3).$$
For $T=T_{n-1}$: $p_{n-1}=2^{n-2}$, $p_{n-2}=0$, $R_T=-\frac{2^{n-2}}{n(n+1)}t^{n+1}$; and $t^{n+1}-L[t^{n+1}]=\omega(t)(t+c)$ with $c=\sum_jy_j=0$
(compare $t^n$-coefficients), so $R_T(x)-L[R_T](x)=-\frac{2^{n-2}}{n(n+1)}x\,\omega(x)=-\frac{x(x^2-1)U_{n-2}(x)}{n(n+1)}$. With (4.1) this is the
upper bound in (a), with remainder $O(\sigma^3)$.

(5) Evenness: the remainder is $O(\sigma^4)$.
- For real $x$, conjugation maps $E_\lambda$ onto $E_{-\lambda}$ ($f\mapsto\bar f$ on $\mathbb R$), and the nodes are real.
  Uniqueness of the weights gives $w_j(-\lambda;x)=\overline{w_j(\lambda;x)}$, so $S(\lambda;x):=\sum_j|w_j(\lambda;x)|$ is even in $\lambda$.
- For $x>1$ the $w_j(\lambda;x)$ are analytic in $(\lambda,x)$ near $\lambda=0$, as entries of $G(\lambda)^{-1}\phi^\lambda(x)$. They are
  nonzero there, since $w_j(0;x)=\ell_j(x)\ne0$. So $S$ is real-analytic near $\lambda=0$.
- By translation invariance we restrict $S$ to the hyperplane $\sum_k\lambda_k=0$. There $S$ is even, so its Taylor
  expansion has no cubic term. With step (4): $S=T_{n-1}(x)-\gamma_n(x)\sigma^2+O(\sigma^4)$, uniformly for $x$ in compacts of $(1,\infty)$.

(6) Lower bound (the matching estimate). $V$ is translation invariant, since multiplying $p$ by $e^{ict}$ preserves $|p|$; so
assume $\sum_k\lambda_k=0$. Let $f_\lambda\in E_\lambda$ interpolate $T=T_{n-1}$ at the nodes. It exists and is unique for
$|\lambda|\le\epsilon_1$, because $G(\lambda)$ is invertible, and $f_\lambda(t)=\sum_jw_j(\lambda;t)T(y_j)$ for all $t$.
- *Expansion.* Steps (2)–(3) hold verbatim for complex $t$ in a bounded neighbourhood $U$ of $[-1,X]$, using Grönwall along
  segments from $0$. They give $f_\lambda=T+\frac{\sigma^2}2g+e$ on $U$, where
  - $g:=R_T-L[R_T]=-c_n\,t\,\omega(t)$ with $c_n=\frac{2^{n-2}}{n(n+1)}>0$;
  - $e=O(\sigma^3)$ uniformly on $U$, and $e(y_j)=0$, because $f_\lambda-T$ and $g$ vanish at the nodes.
  
  By Cauchy's estimates, $e'=O(\sigma^3)$ on $J$.
- *Imaginary part.* $T$ and $g$ are real on $\mathbb R$, so $\mathrm{Im}f_\lambda=\mathrm{Im}\,e=O(\sigma^3)$ on $J$. Hence
  $|f_\lambda|^2=F^2+O(\sigma^6)$, where $F:=\mathrm{Re}f_\lambda$.
- *Real part.* $F-T$ vanishes at every node and $(F-T)'=O(\sigma^2)$ on $J$. So $|F(t)-T(t)|\le C\sigma^2|t-y_j|$ for $t\in J$ and
  every $j$. Fix a small $u_0>0$ and split $J$:
  - *Near an interior node $y_j$.* $T(y_j)=\pm1$, $T'(y_j)=0$, $T''(y_j)\neq0$. So $|T(t)|\le1-a(t-y_j)^2$ for $|t-y_j|\le u_0$,
    with some $a>0$, and $|F(t)|\le1-au^2+C\sigma^2|u|\le1+\frac{C^2\sigma^4}{4a}$, where $u=t-y_j$.
  - *Near the endpoint $t=1$.* $T(1)=1$ and $T'(1)=(n-1)^2$, so $T(t)\le1-\frac{(n-1)^2}2(1-t)$ on $[1-u_0,1]$. Hence
    $F(t)\le1-\bigl(\frac{(n-1)^2}2-C\sigma^2\bigr)(1-t)\le1$ and $F(t)\ge1-O(u_0)>0$ for small $\sigma$. The endpoint $t=-1$ is the
    same with the sign $(-1)^{n-1}$.
  - *Elsewhere on $J$.* $|T|\le1-c(u_0)$, so $|F|<1$ for small $\sigma$.
  
  Therefore $\sup_J|f_\lambda|\le\sqrt{(1+O(\sigma^4))^2+O(\sigma^6)}=1+O(\sigma^4)$.
- *Conclusion.* For $x$ in a compact $K\subset(1,\infty)$:
  $V(\lambda;x)\ge|f_\lambda(x)|/\sup_J|f_\lambda|\ge\mathrm{Re}f_\lambda(x)\,(1-O(\sigma^4))$. Also
  $\mathrm{Re}f_\lambda(x)=T(x)+\frac{\sigma^2}2g(x)+O(\sigma^3)=T(x)-\gamma_n(x)\sigma^2+O(\sigma^3)$, by the computation in step (4).
- *Evenness.* $f_{-\lambda}=\overline{f_\lambda}$ on $\mathbb R$, by conjugation, the reality of $T$ and uniqueness of the
  interpolant. So $\mathrm{Re}f_\lambda(x)$ is even and analytic on the hyperplane, and its $O(\sigma^3)$ term vanishes.
  Hence $V(\lambda;x)\ge T(x)-\gamma_n(x)\sigma^2-O(\sigma^4)$, uniformly on $K$.

Steps (5) and (6) together give (a).

(b)
- Put $x_0=2r-1$, the far end of $I=[-1,x_0]$. The mirror case is symmetric under $t\mapsto-t$, which preserves $\sigma$.
- Choose $\eta>0$ with $T_{n-1}(1+\eta)<T_{n-1}(x_0)$.
- On $[1+\eta,x_0]$, the upper bound in (a) holds uniformly with $\gamma_n\ge\gamma_{\min}>0$. So
  $V(\lambda;x)\le T_{n-1}(x)\le T_{n-1}(x_0)$ for $\sigma\le\epsilon_2$.
- On $(1,1+\eta]$, uniform continuity of $\sum_j|w_j(\lambda;x)|$ on $\{|\lambda|\le\epsilon_1\}\times[1,1+\eta]$ gives
  $\sum_j|w_j|\le T_{n-1}(1+\eta)+\delta<T_{n-1}(x_0)$ for small $\sigma$.
- On $J$ the bound is trivial.
- Scaling $J$ to length $\ell$ replaces $\sigma$ by $\sigma\ell/2$.

This proves (b) for $p$ with exactly $n$ active frequencies, with a constant $\epsilon'_0(n,r)>0$. In general let $p$ have
$m\le n$ active frequencies $\lambda'$, and put $\epsilon_0(n,r):=\min_{2\le m\le n}\epsilon'_0(m,r)$.
- If $m\le1$, $|p|$ is constant.
- Otherwise the $m$-frequency case gives $\sup_I|p|\le T_{m-1}(2r-1)\sup_J|p|\le T_{n-1}(2r-1)\sup_J|p|$, since $T_k(2r-1)$
  increases with $k$ for $r\ge1$.
- Strictness for $\sigma(\lambda')>0$ follows from (a) when $m=n$, and from $T_{m-1}(2r-1)<T_{n-1}(2r-1)$ when $m<n$. $\square$

Checks. $n=2$: exact extremal $\sin(\omega x/2)/\sin(\omega/2)=x(1-\frac{\omega^2}{24}(x^2-1))+O(\omega^4)$; formula: $\sigma^2=\omega^2/2$,
$\gamma_2=x(x^2-1)/12$, deficit $\omega^2x(x^2-1)/24$ — agrees. Numerically [numerical] (code_A/second_order.py,
out_second_order.txt), $(T-V)/\varepsilon^2$ vs predicted $\gamma_n\sigma^2$: $n=3$, $x=3$: 3.616/3.626/3.634 (ε=.2/.1/.05) vs 3.6265;
$n=4$, $x=3$: 3.987/3.994/4.018 vs 3.9875; $n=5$, $x=3$: 47.23/47.52/48.5 vs 47.21 (drift at small ε = grid/conditioning noise;
the SOCP grid upper bounds bracket the prediction). So the fixed-node bound (4.1) is second-order sharp, as minimax
perturbation theory predicts.

The hostile audit independently checked both bounds of (a) at 60–80 digits (audit_hostile.md §4.2).
- Upper bound: $(T-S)/(\gamma_n\sigma^2)\to1$ for $n=2,\dots,6$ and $x\in\{1.2,3,9\}$.
- Interpolant of $T$ at the nodes, at $\sigma=0.03$, $x=3$: the upper bound $S/T$ and the lower bound
  $|f_\lambda(x)|/(T(x)\sup_J|f_\lambda|)$ agree to about $3\cdot10^{-7}$ for $n=3,4,5$, which is within $\sigma^4\approx8\cdot10^{-7}$.
  For $n=3$ both are $0.99988751$.

## 5. Numerics on the exact extremal problem (TC4) [numerical]
**Correction after audit.** EC is false for every $n\ge3$ (audit_hostile.md §6).
- Certified counterexample: $n=3$, $r=1.025$, ratio $\ge1.0174\,T_2(2r-1)$. Constructor A re-ran the audit's 40-digit
  check and got $1.0174077$.
- Proposition H covers all $n\ge3$ and $1<r<1+0.08(n-1)^{-6}$.

Our runs below only probe $r\in\{1.1,2,5\}$ and missed the violations, which occur for $r$ close to 1 (certified up to
$r=1.06$ for $n=3$). Observations (i)–(iii) are corrected accordingly.

Method (code_A/extremal.py). With $J=[-1,1]$, $I=[-1,x_0]$, $x_0=2r-1$, we compute
$V(\lambda;x_0)=\sup\{|p(x_0)|:p\in E_\lambda,\sup_J|p|\le1\}$. It is solved as a second-order cone program (CLARABEL) in
the divided-difference basis, which stays stable as frequencies coalesce, with the constraint $|p|\le1$ imposed on a
Chebyshev-clustered grid of 300–1000 points of $J$.
- Reported: the ratio $V/T_{n-1}(x_0)$, where EC $\iff$ ratio $\le1$. "Grid" is the relaxed value, which is $\ge V$ up to
  solver tolerance. The main number is $|p^*(x_0)|/\max_{\text{fine grid}}|p^*|$ for the grid optimiser $p^*$, using
  3000–20000 points, so it is $\approx\le V$.
- The two values agree to about $10^{-5}$ relative in every run.
- Floating point only. This is not a certificate.

| $n$ | $x_0$ ($r$) | experiment (script, output file) | max ratio found | maximiser |
|---|---|---|---|---|
| 3 | 3 (2) | random gaps + Nelder–Mead (search.py, out_s3_x3.txt) | 0.999998 (grid 1.000002) | $\lambda\to0$ (spread $5\cdot10^{-5}$) |
| 4 | 3 (2) | same (out_s4_x3.txt) | 0.999999 (grid 1.000002) | $\lambda\to0$ (spread $9\cdot10^{-4}$) |
| 3 | 1.2 / 3 / 9 | grid $(0,a,b)$, $b\in[0.05,30]$ geometric (22 values), $a/b\in[0.02,0.98]$ (13) (grid_n3.py) | 0.99994 / 0.99954 / 0.99580 | smallest spread, $a=b/2$ |
| 5 | 3 (2) | best shape at fixed spread $\Lambda=0.5,1,2,4,8$ (fixed_spread.py, out_fs_n5_x3.txt) | 0.982, 0.932, 0.753, 0.328, 0.190 | interior cluster at the centre; at $\Lambda=8$: 4-cluster + outlier |
| 6 | 9 (5) | same (out_fs_n6_x9.txt) | 0.888, 0.632, 0.273, 0.126, 0.057 | central cluster; at $\Lambda\ge2$: cluster + outlier |
| 4 | 1.2 (1.1) | same (out_fs_n4_x1.2.txt) | 0.9976, 0.9905, 0.9620, 0.8476, 0.7893 | central cluster; at $\Lambda=8$: cluster + outlier |

Observations (corrected after audit).
- (i) In every one of our runs, i.e. for the tested ratios $r\in\{1.1,2,5\}$ only, the ratio is $\le1$, and the supremum is
  approached only in the polynomial limit. The grid overshoot of $2\cdot10^{-6}$ is discretisation. This is true only
  for the $r$ tested: EC fails for $r$ close to 1.
- (ii) In our runs the best ratio at fixed spread decreased as the spread grew, and the optimal shapes put the interior
  frequencies in one cluster (minimal $\sigma^2$, consistent with Theorem B). This is false in general. For $n=3$,
  $x_0=1.1$ ($r=1.05$) the best fixed-spread ratios are $0.970$ at spread 2, $0.983$ at spread 8, and above 1 at spreads
  5.8–9 (audit_hostile.md §6.5).
- (iii) In our runs the large-spread optimum is "$(n-1)$-cluster + one outlier". Its ratio is near
  $T_{n-2}(x_0)/T_{n-1}(x_0)$: $n=5$, $\Lambda=8$ gives $0.190$ vs $99/577=0.172$; $n=6$, $\Lambda=8$ gives $0.057$ vs $0.056$.
  The earlier inference "an outlier is close to useless" is false near $r=1$. There, an outlier at distance
  $\asymp(r-1)^{-2/3}/|J|$ from the cluster is exactly what beats $T_{n-1}(2r-1)$ (audit_hostile.md §6.3–6.4).
- (iv) With equal gaps $g$ and $2\pi/g\le|J|$, $|p|$ is periodic and $J$ contains a period, so the ratio is exactly
  $1/T_{n-1}(x_0)$ (seen in out_s3/out_s4).

## 6. What is missing for S1
### 6.1 The open regime
Theorem A settles every configuration with $\Lambda|I|=o(n)$, and Theorem B settles $\sigma|J|\le\epsilon_0(n,r)$ for
fixed $n$. Outside these, the best known bounds come from Turán's inequality (NOTE §3):
- the classical Turán lemma gives the constant $4e$ for every $n$;
- the first form of Turán's discrete inequality, $|S_0|\le n\{2e(m+n-1)/n\}^{n-1}\max_{m<k\le m+n}|S_k|$, gives
  $A_n\le2e\,n^{1/(n-1)}$, hence $A_\infty\le2e$.

So $4\le A_\infty\le2e$ stays open, and the open regime is exactly $\Lambda|I|\ge\kappa(n-1)$ for small fixed $\kappa>0$.

The first configurations outside Theorem A are "$(n-1)$-cluster + one outlier",
$$p=P+ce^{i\Omega t},\qquad P\in\mathcal E_{n-1}\text{ with spectrum in }[\lambda_c-\delta,\lambda_c+\delta],\qquad\omega:=|\Omega-\lambda_c|.$$
In our runs these are the extremal shapes at large spread (§5 (iii); tested $r$ only). Theorem A covers $\omega L\le\kappa(n-1)/2$
(then $\Lambda L\le\kappa(n-1)$ if $\delta L\le\kappa(n-1)/2$). The opposite end is covered by:

**Proposition 6.1 (far outlier) [proved; hostile audit VALID; blind check pending].** If $\omega\ell\ge(2n-1)\pi+\delta\ell$, then $|c|\le\sup_J|p|$ and
$\sup_J|P|\le2\sup_J|p|$. Hence $\sup_I|p|\le(2M+1)\sup_J|p|$, where $M$ is any ratio bound valid for $P$. In particular,
if $2\delta L\le\kappa(n-2)$, then $\sup_I|p|\le3(A(\kappa)r)^{n-2}\sup_J|p|$ by Corollary A1.

*Proof.* Multiplying by $e^{-i\lambda_ct}$ we may take $\lambda_c=0$. Suppose $\sup_J|p|<|c|$ and put $\xi=\bar c/|c|$,
$u=\mathrm{Re}(\xi P)$. Then $|u(t)+|c|\cos\Omega t|<|c|$ on $J$.
- At the points $t_k=k\pi/\Omega\in J$, of which there are at least $\lfloor\omega\ell/\pi\rfloor$, we get
  $(-1)^ku(t_k)<0$. So $u$ has at least $\lfloor\omega\ell/\pi\rfloor-1$ zeros in $J$.
- $u\not\equiv0$, since otherwise $|c\cos\Omega t_k|=|c|$ contradicts the strict bound.
- $u=\frac12(\xi P+\bar\xi\bar P)$ extends to an exponential sum with at most $2n-2$ terms and spread $\le2\delta$. By
  Langer's lemma it has at most $2n-3+\delta\ell/\pi$ zeros in $J$.
- These two counts are incompatible when $\omega\ell/\pi\ge2n-1+\delta\ell/\pi$. Hence $|c|\le\sup_J|p|$.

Then $\sup_J|P|\le\sup_J|p|+|c|\le2\sup_J|p|$ and $\sup_I|p|\le\sup_I|P|+|c|$. $\square$

*Remark (slack).* The threshold $(2n-1)\pi+\delta\ell$ is conservative by about a factor 2. The loss comes from passing to
$u=\mathrm{Re}(\xi P)$, which doubles the number of frequencies. Numerically (audit_hostile.md §5), for tight clusters
$|c|\le\sup_J|p|$ already holds once $\omega\ell/\pi\ge n-1+0.07$ [numerical].

### 6.2 The smallest open case
**Lemma O (intermediate outlier) [open].** For every $\epsilon>0$ there are $\kappa>0$ and $n_0$ such that, for
$n\ge n_0$, all $r\ge1$, $2\delta L\le\kappa(n-2)$ and
$$\tfrac\kappa2(n-1)\le\omega L\le r\bigl((2n-1)\pi+\delta\ell\bigr),$$
we have $\sup_I|p|\le((4+\epsilon)r)^{n-1}\sup_J|p|$.

Lemma O is necessary for $A_\infty=4$. It is the smallest case covered by none of Theorem A, Proposition 6.1 or
Turán's lemma: in this window Theorem A only gives $4e^{O(\omega L/n)}$. Evidence:
- the $n=5$ ($\Lambda=8$, $r=2$) and $n=6$ ($\Lambda=8$, $r=5$) optima of §5 lie inside this window, and their ratios are
  $0.19$ and $0.057$, far below 1;
- both ends of the window are proved.

The counterexamples to EC (audit_hostile.md §6) are also of cluster-plus-outlier form.
- Some lie inside this window, e.g. $n=3$, $r=1.06$, $\Lambda|J|\approx11.4<5\pi$.
- Others lie in the range of Proposition 6.1: Proposition H has $\omega|J|\to\infty$.
- In all certified examples they exceed $T_{n-1}(2r-1)$ by less than 14%, far below $(4r)^{n-1}$. So they do not
  contradict Lemma O or Lemma Z.
- They do show two things. First, Lemma O cannot be proved by comparison with the polynomial extremal $T_{n-1}$.
  Second, the loss factor $2M+1$ in Proposition 6.1 cannot be reduced to $M$: in Proposition H the cluster bound is
  $M=T_1(2r-1)=1+h$, while the ratio is $\ge1+\frac34h^{2/3}$.

Why the method of Theorem A fails here.
- $P+ce^{i\Omega z}$ has about $\omega L/2\pi$ zeros near $I$. They lie on the curve $|P(z)|=|c|e^{-\Omega\,\mathrm{Im}z}$,
  which is near the real axis when $|c|\approx|P|$ on $J$, with spacing $2\pi/\omega$.
- Zero-by-zero charging costs $\gtrsim\omega L$.
- Their true joint contribution on $\mathbb R$ is $\log|1+(c/P)e^{i\Omega t}|$, which is $\le\log2$ where $|c|\le|P|$.
  So a proof must treat this regular zero sequence collectively, together with $e^{\beta z}$ and the far zeros, as a
  sine-type factor.

### 6.3 The general missing statement
Let $\mathcal Z_m(\Lambda)$ be the class of entire functions $F\not\equiv0$ of order $\le1$ such that:
- (Z1) every open vertical strip of width $\Delta$ contains at most $m+\Lambda\Delta/2\pi$ zeros;
- (Z2) $|\Delta\arg F|\le\pi m$ along every zero-free vertical segment.

Facts [proved]:
- $\overline{\mathcal E_n}\subset\mathcal Z_{n-1}(\Lambda)$, where $\overline{\mathcal E_n}$ is the closure under locally
  uniform limits $\not\equiv0$ with spreads $\le\Lambda$; it contains the exponential sums with polynomial coefficients
  of total order $n$. Reasons: for $p\in\mathcal E_n$, (Z1) is Langer's lemma and (Z2) is (L′). Both pass to locally
  uniform limits, by Hurwitz's theorem for (Z1) and continuity of the argument increment along a zero-free segment
  for (Z2).
- The proofs of Theorem A and Theorem A′ use only (Z1), (Z2) and the Hadamard factorisation. They hold verbatim for
  $F\in\mathcal Z_m(\Lambda)$ with $n-1$ replaced by $m$.

**Lemma Z (discrepancy Remez inequality) [open].** For every $\epsilon>0$ there is $m_0$ such that for all $m\ge m_0$,
$\Lambda>0$, $F\in\mathcal Z_m(\Lambda)$ and $J\subset I$: $\sup_I|F|\le((4+\epsilon)r)^m\sup_J|F|$.

Lemma Z together with the polynomial lower bound gives $A_\infty=4$, which answers S1. Theorem A is Lemma Z restricted
to $\Lambda|I|\le\kappa m$ with $\epsilon=\epsilon(\kappa)\to0$. Lemma O is the special case of Lemma Z at the first
configuration outside that restriction. No counterexample to Lemma Z is known. It is a strengthening of the problem
rather than a reduction, and a proof would have to exploit the cancellation described in §6.2.
