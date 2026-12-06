# Blind reconstruction 2 (level 1) — target turan-constant: claims (B), (P61), (H)

Date: 2026-12-06. Role: blind reconstructor, **level 1** (only hypotheses and claimed conclusions were given; no lemma statements).
Inputs read: `targets/ROLES.md`; `NOTE.md` §§1–3; `catalog/papers/P004.md` (`data/src/P004/` is empty).
Not opened: `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`, `AUDIT.md`, the target's `code/`.
Disclosure: the first read of `NOTE.md` displayed lines 1–80, which include the start of §4–§7 (case split, forbidden routes, and
ledger *statements* TC1–TC3 without proofs). No proof text was seen, and nothing below relies on those lines.
Scratch numerics were run in `/tmp/br2` (mpmath at 40–60 digits, Clarabel SOCP, 2 cores). The numbers are quoted below as evidence only.

| claim | verdict |
|---|---|
| (B) second-order deficit and EC near the polynomial limit | **VALID** (reconstructed independently, and two-sided) |
| (H) EC fails for every $n\ge3$ | **VALID WITH FIXES** (one intermediate inequality is false on part of the stated $h$-range) |
| (P61) cluster + outlier "costs nothing" | **VALID WITH FIXES** in the reformulation P61′ below. The literal "costs nothing" (ratio $\le$ cluster bound, or cluster bound $\cdot\sup_J\lvert p\rvert+\lvert c\rvert$) is **INVALID** |

Conventions: $T_m,U_m$ are the Chebyshev polynomials. $\eta_j=\cos(j\pi/(n-1))$ ($0\le j\le n-1$) are the extremal points of $T_{n-1}$, and
$\ell_j$ is the Lagrange basis at the $\eta_j$. For $x>1$, $(-1)^j\ell_j(x)>0$ and $\sum_j(-1)^j\ell_j(x)=T_{n-1}(x)$.
$\|f\|_J=\sup_J|f|$.

---------------------------------------------------------------------------------------------------------------------------

## 1. Claim (B)

**Statement.** Fix $n\ge2$. (a) For $x$ in a compact $K\subset(1,\infty)$ and $\sigma=\sigma(\lambda)\to0$:
$V(\lambda;x)\le T_{n-1}(x)-\gamma_n(x)\sigma^2+O_K(\sigma^3)$, where $\gamma_n(x)=x(x^2-1)U_{n-2}(x)/(2n(n+1))$.
(b) For every $r>1$ there is $\varepsilon_0(n,r)>0$ such that $\sup_I|p|\le T_{n-1}(2r-1)\sup_J|p|$ whenever $\sigma(\lambda)|J|\le\varepsilon_0$.

### 1.1 Reconstruction

**Reductions.** An affine change of variable maps $J$ to $[-1,1]$ and multiplies all frequencies, and $\sigma$, by $|J|/2$.
Multiplying $p$ by $e^{-i\bar\lambda t}$ does not change $|p|$. So take $J=[-1,1]$ and centred frequencies $\mu_k=\lambda_k-\bar\lambda$,
with $\sum\mu_k=0$, $\sum\mu_k^2=\sigma^2$ and $|\mu_k|\le\sigma$.

**Lemma B1 (the span as an ODE kernel; this is where only $\sigma^2$ appears).** $W(\mu):=\mathrm{span}\{e^{i\mu_kt}\}=\ker q_\mu(D)$ with
$q_\mu(z)=\prod_k(z-i\mu_k)=z^n+\sum_{j\ge1}a_jz^{n-j}$, where $a_j=(-i)^je_j(\mu)$ and $e_j$ is the $j$-th elementary symmetric function.
Since $e_1=0$ and $e_2=-\sigma^2/2$, we get $a_1=0$, $a_2=\sigma^2/2$ and $|a_j|\le\binom nj\sigma^j$.
For coincident $\mu$ the confluent span $\{t^se^{i\mu t}\}$ is also $\ker q_\mu(D)$, so everything below covers confluent frequency sets too.
Consequently $|a(\mu)-a^*|\le C_n\sigma^3$, where $a^*:=(0,\sigma^2/2,0,\dots,0)$ and $\ker q_{a^*}(D)=\ker D^{n-2}(D^2+\omega^2)$ with $\omega=\sigma/\sqrt2$.
So, up to an error of order $\sigma^3$ in the coefficients, the space depends only on $\sigma^2$.

**Lemma B2 (Lipschitz stability).** For $a\in\mathbb C^n$, let $Y_k(t;a)$ ($0\le k\le n-1$) solve $y^{(n)}+\sum_ja_jy^{(n-j)}=0$ with
$Y_k^{(i)}(0)=\delta_{ik}$. Define $V(a;x):=\sup\{|f(x)|:f\in\ker q_a(D),\ \|f\|_J\le1\}$. For every $X$ there are $a_0,K_X$ with
$|V(a;x)-V(a';x)|\le K_X|a-a'|$ for $|a|,|a'|\le a_0$ and $|x|\le X$.
*Proof.* $Y_k$ is entire in $(t,a)$, so $|Y_k(t;a)-Y_k(t;a')|\le L_X|a-a'|$ for $|t|\le X$. At $a=0$, $Y_k=t^k/k!$, and
$\|\sum c_kY_k(\cdot;0)\|_J\ge\kappa|c|$ by equivalence of norms. Hence $\|\sum c_kY_k(\cdot;a)\|_J\ge\kappa|c|/2$ for $|a|\le a_0$.
Write $V=\sup_c N(c)/D(c)$ with $N,D$ the numerator and denominator. Both move by at most $nL_X|a-a'||c|$, and $D\ge\kappa|c|/2$, $N\le C_X|c|$.
So the ratios differ by at most $K_X|a-a'|$, with $K_X$ depending only on $n$ and $X$. ∎

**Lemma B3 (complex value equals real value).** Let $U$ be a real subspace of $C_{\mathbb R}(J)$. Then the complex extremal value at $x$ over
$U+iU$ equals the real one. *Proof.* Real Hahn–Banach and Riesz give a real measure $\nu$ with $\|\nu\|=V_{\mathbb R}$ and
$\int f\,d\nu=f(x)$ on $U$. By linearity the same identity holds on $U+iU$, so $V_{\mathbb C}\le V_{\mathbb R}$. The reverse inequality is trivial. ∎

**Lemma B4 (expansion for $U_\omega=\ker D^{n-2}(D^2+\omega^2)$, $x\in K$).** $V(U_\omega;x)=T_{n-1}(x)-\omega^2E(x)+O_K(\omega^4)$, where
$E(x)=x(x^2-1)U_{n-2}(x)/(n(n+1))$.
*Proof.* The Taylor-normalised basis is $Y_k=t^k/k!$ for $k\le n-3$, and $Y_k=\sum_{m\ge0}(-\omega^2)^mt^{k+2m}/(k+2m)!$ for $k=n-2,n-1$.
For $P=\sum p_kt^k\in\mathcal P_{n-1}$, put $f_P:=\sum p_kk!\,Y_k$. Then
$f_P=P-\omega^2L(P)+O(\omega^4)$ with $L(P)=p_{n-2}t^n/(n(n-1))+p_{n-1}t^{n+1}/(n(n+1))$.
For $P=T_{n-1}$ we have $p_{n-1}=2^{n-2}$ and $p_{n-2}=0$, so $L(T)=2^{n-2}t^{n+1}/(n(n+1))$.
*Upper bound.* For small $\omega$ the matrix $[Y_k(\eta_j)]$ is invertible. Let $w(\omega)$ be the weights with $f(x)=\sum_jw_jf(\eta_j)$ on
$U_\omega$; they are analytic in $\omega^2$, with $w(0)=(\ell_j(x))$. Then $V\le\sum|w_j|=\sum(-1)^jw_j$, where the signs persist for
$\omega^2\le c_K$. Differentiating $f_P(x)=\sum w_jf_P(\eta_j)$ in $\omega^2$ gives
$\sum_jw_j'P(\eta_j)=-[L(P)(x)-\Pi_\eta L(P)(x)]$, with $\Pi_\eta$ the interpolation at the $\eta_j$.
Take $P=T$. The nodal polynomial is $\prod(t-\eta_j)=(t^2-1)U_{n-2}(t)/2^{n-2}$, and $t^{n+1}[\eta_0,\dots,\eta_{n-1},t]=t+\sum\eta_j=t$.
Hence $t^{n+1}-\Pi_\eta t^{n+1}=t(t^2-1)U_{n-2}(t)/2^{n-2}$, and so $\sum(-1)^jw_j'=-E(x)$.
*Lower bound (two-sidedness).* Take $f=f_{T+\omega^2\Pi_\eta L(T)}=T+\omega^2g+O(\omega^4)$ with $g(\eta_j)=0$ and $g(x)=-E(x)$.
At interior extrema $T''(\eta_j)\neq0$, which gives $\|f\|_J\le1+O(\omega^4)$; at $\pm1$, $T'(\pm1)\ne0$ and $g(\pm1)=0$. ∎

**Theorem B(a).** Combining B1, B2 (with $a=a(\mu)$, $a'=a^*$), B3 and B4 (with $\omega^2=\sigma^2/2$):
$$V(\lambda;x)=T_{n-1}(x)-\gamma_n(x)\sigma^2+O_K(\sigma^3),\qquad \gamma_n=E/2=\frac{x(x^2-1)U_{n-2}(x)}{2n(n+1)}>0,$$
which is the claimed formula, **two-sided**, uniformly on compacts $K\subset(1,\infty)$. For $n=2$ it is exact: $V=\sin(\omega x)/\sin\omega$.

**Theorem B(b).** Normalise $J=[-1,1]$ and $I=[-1-\alpha,1+\beta]$ with $\alpha+\beta=2(r-1)$. Points $x<-1$ reduce to $x>1$ via
$t\mapsto-t$, which sends $\lambda\to-\lambda$ and keeps $\sigma$. For $x\in(1,r]$, Lemma B2 with $a'=0$, together with
$V(0;x)=T_{n-1}(x)$ (Chebyshev, complex case, by the $\eta$-interpolation identity), gives $V\le T(r)+C\sigma^2<T(2r-1)$ for small $\sigma$.
For $x\in[r,2r-1]$, apply B(a) on the compact $[r,2r-1]$: $V\le T(2r-1)-\sigma^2(\min\gamma-C\sigma)\le T(2r-1)$.
Frequencies with zero coefficients, or fewer than $n$ distinct frequencies, are covered by adding frequencies at $\bar\lambda$, which changes neither $\bar\lambda$ nor $\sigma$ (confluent case of B1). ∎
The uniformity required is exactly: (i) a Lipschitz bound $V\le T(x)+C\sigma^2$ on all of $[1,X]$, needed because $\gamma_n(x)\to0$ as $x\to1^+$; and (ii) the $O(\sigma^3)$ term being uniform on $[r,2r-1]$. Both are proved above.

**Remark on the divided-difference basis.** In the Newton basis $\phi_j=[\mu_1,\dots,\mu_j]e^{i\cdot t}=\sum_{m\ge j-1}(it)^mh_{m-j+1}(\mu_1..\mu_j)/m!$,
only $\phi_n$ is symmetric, with $h_1=0$ and $h_2=\sigma^2/2$. The lower $\phi_j$ involve non-symmetric partial sums. So "depends only on
$\sigma^2$" is *not* visible term by term in that basis. It needs a symmetry argument (a symmetric quadratic form on $\sum\mu=0$ is
$c\sum\mu_k^2$) or Lemma B1. Any written proof that reads it off the basis term by term should add one of these two arguments.

### 1.2 Numerics (evidence)
I computed $V$ to roughly 50 digits for distinct, *asymmetric* frequency sets. The upper bound is $\min_\eta\sum|w_j(\eta)|$ over $n$-point measures with endpoints $\pm1$; the lower bound is the interpolating test function, renormalised by its true sup. The two bounds differ by $\le2\cdot10^{-48}$.

| $n$, $\mu\propto$ | $x$ | $\gamma_n(x)$ | $(T-V)/\sigma^2$ at $\sigma=0.1$ | at $\sigma=0.0125$ | $(T-V-\gamma\sigma^2)/\sigma^4$ |
|---|---|---|---|---|---|
| 3, $(-3,1,2)$ | 2 | 1 | 0.99958330 | 0.99999349 | $-0.0416667$ (stable) |
| 3, $(-3,1,2)$ | 3 | 6 | 5.99250325 | 5.99988281 | $-0.75$ |
| 4, $(-3,-1,0,4)$ | 2.5 | 7.875 | 7.87045143 | 7.87492891 | $-0.45498$ |
| 4, $(-2,-2.5,1,3.5)$ | 1.5 | 0.375 | 0.37495397 | 0.37499928 | $-0.0046035$ |
| 5, $(-4,-1,0,2,3)$ | 2 | 5.6 | 5.59871126 | 5.59997986 | $-0.128889$ |

The remainder is numerically $O(\sigma^4)$, not just $O(\sigma^3)$. This is consistent with $V$ being even in $a_3$ under
$\mu\mapsto-\mu$ (which conjugates $a$). The claimed $O(\sigma^3)$ is therefore correct but not sharp.

**Verdict (B): VALID.** No material discrepancy. Minor points: $\varepsilon_0(n,r)$ is not explicit; the $O(\sigma^3)$ term is not uniform as $x\to1^+$ (handled separately as above); and the "$\sigma^2$ only" step needs a symmetric-function or ODE argument.

---------------------------------------------------------------------------------------------------------------------------

## 2. Claim (H)

$p_h(t)=(\tfrac23+G)-s(1+h-t)+\tfrac13e^{i\Omega(t-1-h)}$, with $\Omega=5h^{-2/3}$, $G=\tfrac34h^{2/3}$, $s=\tfrac23-h$, $0<h\le10^{-2}$.

**Admissibility.** $p_h\notin\mathcal E_3$, because it has a linear coefficient at frequency 0, so it must be replaced by a limit.
Use $p_{h,\varepsilon}$, obtained by replacing $t$ with $(e^{i\varepsilon t}-1)/(i\varepsilon)$. This has frequencies $0,\varepsilon,\Omega$, and
$\|p_{h,\varepsilon}-p_h\|_{C[-1,1+h]}\le s\varepsilon(1+h)^2/2\to0$. Since $M_3$ is a supremum of ratios, $M_3(r)\ge\|p_h\|_I/\|p_h\|_J$.
For small $\varepsilon$ the genuine 3-term sum $p_{h,\varepsilon}$ itself beats $T_2$ whenever $p_h$ does with strict inequality.
**Normalisation.** $J=[-1,1]$ and $I=[-1,1+h]$ give $r=1+h/2$ and $2r-1=1+h$. Correct.

**Rigorous proof that $\|p_h\|_J\le1$ (indeed $<1$) for all $0<h\le10^{-2}$.** Put $u=1+h-t\in[h,2+h]$ and $a(u)=\tfrac23+G-su$ (decreasing), so that
$|p_h|^2=a^2+\tfrac{2a}3\cos\Omega u+\tfrac19$.
* For $u\ge u_0:=G/s$: $a\le\frac23$ and $a\ge a(2+h)=-\frac23+G+\frac43h+h^2>-\frac23$, so $|p_h|\le|a|+\frac13\le1$.
* For $h\le u<u_0$: write $a=\frac23+\delta$ with $0<\delta\le G$ and $\theta=\Omega u$. Then
$1-|p_h|^2=(\frac49+\frac{2\delta}3)(1-\cos\theta)-2\delta-\delta^2$. Since $2\delta+\delta^2\le\frac92\delta(\frac49+\frac{2\delta}3)$, it suffices that $1-\cos\theta\ge\frac92\delta$.
Here $\theta\in[5h^{1/3},\,\frac{15}{4s})\subset[5h^{1/3},5.7107)\subset(0,2\pi)$.
  - If $\theta\le\pi$: $1-\cos\theta\ge2\theta^2/\pi^2\ge\frac{50}{\pi^2}h^{2/3}=5.066h^{2/3}>\frac{27}8h^{2/3}=\frac92G\ge\frac92\delta$.
  - If $\theta\ge\pi$: $1-\cos\theta\ge1-\cos(5.7107)=0.1595$, while $\frac92\delta\le\frac92h^{2/3}(\frac34-\frac{\pi s}5)\le1.519h^{2/3}\le0.0705$. ∎

Also $p_h(1+h)=1+G$, and $\|p_h\|_{[1,1+h]}=1+G$ (since $a\le\frac23+G$ there). Hence $M_3(1+\frac h2)\ge1+\frac34h^{2/3}$ for all $0<h\le10^{-2}$. **Correct.**
An interval-arithmetic check (mpmath `iv`, 4000 cells) of $1-|p_h|^2>0$ on $[h,u_0]$ gives margins $0.071$ ($h=10^{-2}$),
$4.1\cdot10^{-4}$ ($h=10^{-6}$) and $4.06\cdot10^{-8}$ ($h=10^{-12}$), i.e. about $4.06h^{2/3}$.

**Comparison with $T_2$ (discrepancy).** $1+\frac34h^{2/3}>T_2(1+h)=1+4h+2h^2$ holds **iff $h<h_1=0.00652767227940$**. It is false on
$(h_1,10^{-2}]$: at $h=10^{-2}$, $1+G=1.0348119<1.0402$. Using the exact $\|p_h\|_J$ (40-digit computation):

| $h$ | $\|p_h\|_J$ | $(1+G)/\|p_h\|_J$ | $T_2(1+h)$ |
|---|---|---|---|
| $10^{-2}$ | 0.99659366463 | 1.0383489 | 1.0402 (**fails**) |
| $8\cdot10^{-3}$ | 0.99695437001 | 1.0331466 | 1.0321280 |
| $2.5\cdot10^{-3}$ | 0.99845483257 | 1.0153841 | 1.0100125 |
| $10^{-6}$ | 0.99999122472 | 1.0000838 | 1.0000040 |

So $p_h$ beats $T_2$ for $h<h_2\approx0.0087465$. This is proved for $h<h_1$; on $[h_1,h_2)$ it is numerical, from grid values and a bisection with a single crossing on $[0.008,0.01]$. It does not beat $T_2$ at $h=10^{-2}$. EC still fails at $h=10^{-2}$ within the same family: maximising over
$\{1,t,e^{i\Omega t}\}$ (SOCP, renormalised on a $4\cdot10^6$-point grid) gives $1.07485$ at $\Omega\approx54.1$, against $T_2(1.01)=1.0402$ [numerical].

**Extension to $n\ge3$.** Inclusion $\mathcal E_3\subset\mathcal E_n$ (pad with zero coefficients, or with tiny ones if $n$ genuine terms are wanted) gives $M_n\ge M_3$.
Let $m=n-1$ and $h=2(r-1)<0.16m^{-6}$, so $h\le0.0025$. Then
$T_m(1+h)-1\le\cosh(m\sqrt{2h})-1\le m^2h\cosh(0.1415)\le1.0101\,m^2h<\frac34h^{2/3}$, because $h<0.409m^{-6}$.
Hence $M_n(r)>T_{n-1}(2r-1)$ for $1<r<1+0.08(n-1)^{-6}$. **Correct.** Numerically the margin at the endpoint is positive for $m=2..50$, and the true crossing is $h^*_m\to\frac{27}{64}m^{-6}$, so the range could be $r-1<0.2089(n-1)^{-6}$.

**Verdict (H): VALID WITH FIXES.**
(1) The step "$1+\frac34h^{2/3}>T_2(1+h)$" must be restricted to $h<0.0065276$ (or, using $\|p_h\|_J<1$, to $h<0.0087465$); it is false at $h=10^{-2}$.
(2) The linear coefficient must be read as the limit of the distinct frequencies $0,\varepsilon$.
(3) The final statement for all $n\ge3$ with $r<1+0.08(n-1)^{-6}$ is proved and unaffected.
Consequence: EC (S3) is false for every $n\ge3$, and $M_3(r)-1\ge1.19(r-1)^{2/3}$ near $r=1$, so $M_3$ is not Lipschitz at $r=1$. A
quick check shows S1 and S2 are untouched, since near $r=1$ we have $M_n(r)^{1/(n-1)}/r\approx1\ll4$.

---------------------------------------------------------------------------------------------------------------------------

## 3. Claim (P61) — correct statement

Setting: $p=q+ce^{i\lambda_nt}$, $q\in\mathrm{span}\{e^{i\lambda_kt}\}_{k<n}$, with $|\lambda_n-\lambda_k|\ge\omega$ for all $k<n$. The cluster
width $\ell$ plays **no role** in (i)–(iii); it enters only through $B$.

**Proposition P61′.** Assume $\omega|J|\ge2(n-1)\pi$. This is implied by the stated $\omega|J|\ge(2n-1)\pi+\delta|J|$ for any $\delta\ge0$. Then:
(i) $|c|\le\int_J|p|K\le\|p\|_J$ for an explicit probability density $K$ on $J$;
(ii) $\|q\|_J\le\|p\|_J+|c|\le2\|p\|_J$;
(iii) $\|p\|_I\le B\|p\|_J+(B+1)|c|\le(2B+1)\|p\|_J$, where $B=\|q\|_I/\|q\|_J\le M_{n-1}(r)$, or the cluster-restricted bound.
*Proof.* Normalise $J=[-1,1]$, so the hypothesis becomes $\omega\ge(n-1)\pi$. Let $\xi_k=|\lambda_n-\lambda_k|$, $a_k=\pi/\xi_k\le\frac1{n-1}$, and
$K=k_1*\dots*k_{n-1}$ with $k_j=\frac1{2a_j}1_{[-a_j,a_j]}$. Then $K\ge0$, $\int K=1$, $\mathrm{supp}K\subset[-\sum a_k,\sum a_k]\subset J$, and
$\hat K(\xi)=\prod\frac{\sin a_j\xi}{a_j\xi}$ vanishes at $\pm\xi_k$. So $\int_Jp(t)e^{-i\lambda_nt}K(t)\,dt=c$, which is (i).
(ii) and (iii) follow from the triangle inequality: $\|p\|_I\le\|q\|_I+|c|\le B(\|p\|_J+|c|)+|c|$. ∎

(iv) **Confluent cluster** ($q=P(t)e^{i\lambda t}$, $\deg P\le n-2$): (i) already holds under $\omega|J|\ge(n-1)\pi$. This is sharp for $n=2$ (analytic) and numerically sharp for $n=3,4$ (table below).
*Proof.* If $\|p\|_J<|c|=1$, then $g=Pe^{-i(\lambda_n-\lambda)t}$ takes values in $D(-1,1)\subset\{\mathrm{Re}\,z<0\}$. So a branch of $\arg g$ varies by less than $\pi$ on $J$.
But each zero of $P$ off $J$ changes $\arg P$ by less than $\pi$ along $J$, so $|\Delta_J\arg g|>\omega|J|-(n-2)\pi\ge\pi$ (for $\deg P=0$ the variation is exactly $\omega|J|\ge\pi$). Contradiction. ∎
SOCP thresholds for $\min_q\|e^{i\lambda_nt}+q\|_J\ge1$ ($|J|=2$, $\omega$ measured from the nearest cluster point):

| cluster | computed $\omega_c$ |
|---|---|
| $n=2$ | 1.5702 ($\pi/2$) |
| $n=3$, $\{0,10^{-3}\}$ | 3.1403 ($\pi$) |
| $n=3$, $\{0,0.5\}$ | 2.891 |
| $n=3$, $\{0,2\}$ | 2.141 |
| $n=4$, $\{0,10^{-3},2\cdot10^{-3}\}$ | 4.7008 ($3\pi/2$) |

All are far below the stated $(2n-1)\pi/2$.

(v) **What fails.** (a) "Costs nothing", i.e. $\|p\|_I\le B\|p\|_J$, is false.
(b) $\|p\|_I\le B\|p\|_J+|c|$ is also false, and the coefficient $B+1$ in (iii) is attained. Example: $n=3$, $q=t$ (the limit of $\{0,\varepsilon\}$; checked for $\varepsilon=10^{-3}$ and $10^{-5}$), $c=0.04$, $\lambda_3=\Omega=15\pi/2$, so $\Omega|J|=15\pi\ge5\pi$. Take $J=[-1,1]$ and $I=[-1,1.4]$, so $B=1.4$.
Since $\cos2\Omega=-1$ and $4c+2(c\Omega)^2<2$ (here $c\Omega=0.94$), we get exactly $\|p\|_J=1-c=0.96$: with $\phi(u)=|p(1-u)|^2-(1-c)^2\le u(-2+4c+2c^2\Omega^2)<0$ on $(0,2c]$, symmetrically at $-1$, and $|p|\le|t|+c$ elsewhere.
Also $\|p\|_I=p(1.4)=1.44$, since $0.4\Omega=3\pi$. Then $B\|p\|_J+|c|=1.384<1.44=B\|p\|_J+(B+1)|c|$.
(c) (H) is itself an instance (cluster $\{0,0\}$, $\Omega|J|=10h^{-2/3}$). It exceeds both $B=1+h$ and $T_2(1+h)$, so near $r=1$ the outlier configuration even breaks EC.
(vi) **True EC-type corollary.** If $r\ge\frac{3+\sqrt5}4\approx1.309$ and $B\le T_{n-2}(2r-1)$ (for example by B(b) for $n-1$ terms when $\sigma_q|J|\le\varepsilon_0(n-1,r)$), then $\|p\|_I\le T_{n-1}(2r-1)\|p\|_J$. This uses $T_{n-1}(y)\ge2T_{n-2}(y)+1$ for $y\ge\frac{1+\sqrt5}2$, which follows from $T_{n-1}-2T_{n-2}=2(y-1)T_{n-2}-T_{n-3}$ and $(2-\varphi)(2\varphi+1)/\varphi=1$.

**Verdict (P61): VALID WITH FIXES as P61′.** Corrections: the additive term must be $(B+1)|c|$, not $|c|$, and this is sharp. The threshold $2(n-1)\pi$ suffices, and $(n-1)\pi$ suffices for a confluent cluster. "Costs nothing" holds only in the EC sense of (vi), for $r\gtrsim1.309$, and fails near $r=1$.

## 4. Discrepancies
1. (H): $1+\frac34h^{2/3}>T_2(1+h)$ is false for $h\in(0.0065277,10^{-2}]$. $p_h$ itself fails to beat $T_2$ for $h>0.0087465$, though EC still fails there by optimisation [numerical].
2. (H): the polynomial-coefficient term is not in $\mathcal E_3$; it must be read as a limit (harmless).
3. (P61): literal "costs nothing" is false; the correct additive coefficient is $B+1$, which is attained. The hypothesis $(2n-1)\pi+\delta|J|$ is stronger than needed; $2(n-1)\pi$, or $(n-1)\pi$ for a confluent cluster, suffices.
4. (B): none material. The remainder is numerically $O(\sigma^4)$; "$\sigma^2$-only" needs a symmetry or ODE argument, not a term-by-term divided-difference reading.
