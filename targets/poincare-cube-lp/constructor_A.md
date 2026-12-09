# Constructor A — poincare-cube-lp (N205), mechanisms: asymptotics near p = 2, explicit test functions, numerics

Version 2 (2026-12-09, end of the session). Tags: [proved] / [conditional on X] / [numerical] / [failed].
Notation as in `NOTE.md`: $R_p(f)=\mathbb E|\nabla f|^p/(\mathbb E|f|^p-|\mathbb Ef|^p)$, $\kappa_p^p=\inf R_p$, $\delta=2-p$,
$\partial_jf=(f-f\circ S_j)/2$. Code in `code_A/`.

## 0. Summary
- A1 [proved] $1-s_{p'}=\sigma\delta+O(\delta^2)$, $\sigma=\frac12(e^{1/2}\int_0^1e^{-t^2/2}dt-1)=0.2053430673\ldots$ (§1).
  Directions: $s_{p'}\le\kappa_p\le1$, so $0\le1-\kappa_p\le\sigma\delta+O(\delta^2)$; "$1-\kappa_p=O(\delta)$" is automatic, and the open
  issue is whether $1-\kappa_p\ge c\delta$ (needs test functions with $R_p^{1/p}\le1-c\delta$) or $1-\kappa_p=o(\delta)$.
- A2 [proved] Dimension-free strict local minimality of the dictator: if $\hat g(\{1\})=0$, $\|g\|_\infty\le\eta$ and
  $\max_x|\nabla g|(x)\le\eta$ with $\eta=\eta_p$ (e.g. $\eta=0.43$ for $p\le1.999$; table in §2), then $R_p(x_1+g)\ge1$ with
  equality iff $g\equiv0$. Second variation: $\frac p2\sum_S\hat g(S)^2(|S|-(p-1)-\delta\mathbf 1_{1\in S})$, smallest coefficient
  $\delta$. So perturbations $f=x_1+\epsilon g$ give NO upper bound below 1: the best constant in front of $\delta$ obtainable
  from test functions near a dictator is $0$ (versus $\sigma=0.2053$ needed for first-order sharpness) (§2).
- A7 [proved] For every fixed $n$ there is $p_n<2$ with $\kappa_{p,n}=1$ on $[p_n,2)$: in each fixed dimension the sharp constant
  is exactly 1 near $p=2$, so it is not $s_{p'}$. Ingredients: Jensen shows that every non-dictator affine function (the $p=2$
  extremals) satisfies the inequality strictly to first order in $\delta$ (Lemma A7a); A2 with a radius uniform as $p\to2$; and
  compactness. Any counterexample to $\kappa_p=1$ near $p=2$ needs $n\to\infty$ (§2b).
- A3 [proved, citing Davis' sharp constant] Ceiling of the INV method: any $M$ satisfying the two-point inequality (8) and the
  needed majorization proves at most $\kappa\le1/s_p$ ($s_p>1$ = Davis' constant), and $1/s_p=1-\sigma\delta+O(\delta^2)$. The
  method is first-order equal to $s_{p'}$ and can never give $\kappa_p=1$ or any first-order improvement (§3).
- A4 [proved via Kahn–Park for $p\ge2\log_2(3/2)\approx1.170$; all $p\in[1,2]$ conditional on the 2026 critical-exponent theorem]
  $R_p(f)\ge1$ for every $\pm1$-valued $f$ (§4).
- A5 [proved, certified interval arithmetic] $\kappa_p<1$ for every $p\in[1,1.1122]$, by six explicit symmetric functions on
  $\{-1,1\}^{1000}$ and $\{-1,1\}^{4000}$; rigorous bounds $U(p)$ (e.g. $U(1.1)=0.9915$, $U(1.111)=0.9988$) in §5.
- A6 [numerical] All $f$ on $\{-1,1\}^n$ ($n\le8$), block-symmetric mixtures (including dictator $\times$ symmetric block of size
  2000), symmetric $f$ up to $n=4000$, the 1D Gaussian problem, and Davis-extremal stopped random walks: for $p\ge1.12$ the minimum of $R_p$ found is exactly $1$ (the dictator). Below 1
  only for $p$ near 1; the crossover moves up with $n$ ($n=200$: $1.075$; $n=1000$: $1.103$; $n=4000$: $1.1124$) towards the
  Gaussian crossover $p_*\approx1.1156$ (§6).
- Working conjecture [numerical]: $\kappa_p=\min(1,\kappa_p^G)$; in particular $\kappa_p=1$ on $[p_*,2)$, $p_*\approx1.115$. Then (Q1)
  and (Q2) of `NOTE.md` have NEGATIVE answers: $s_{p'}$ is not sharp near 2, not even to first order
  ($\lim(1-\kappa_p)/(1-s_{p'})=0$).
- Smallest missing lemma (§8): $\mathbb E|f|^p-|\mathbb Ef|^p\le\mathbb E|\nabla f|^p$ for all $n$, all $f$, for $p$ in some interval
  $[p_0,2)$. By A3 it cannot come from the two-point inequality (8) alone.

## 1. Expansion of $s_{p'}$ near $p=2$ [proved]
$N_\alpha(x)={}_1F_1(-\frac\alpha2;\frac12;\frac{x^2}2)=\sum_{m\ge0}\frac{(-2x^2)^m}{(2m)!}(\tfrac\alpha2)(\tfrac\alpha2-1)\cdots(\tfrac\alpha2-m+1)$
(INV18 (2.1)). Put $a=\alpha/2$, $c_m(a)=a(a-1)\cdots(a-m+1)$. At $a=1$: $c_0=c_1=1$, $c_m=0$ ($m\ge2$), $N_2=1-x^2$, $s_2=1$,
$N_2'(1)=-2\neq0$. Derivatives: $c_1'(1)=1$, and for $m\ge2$, $c_m(a)=(a-1)\cdot a(a-2)\cdots(a-m+1)$ gives
$c_m'(1)=(-1)(-2)\cdots(-(m-2))=(-1)^m(m-2)!$. Hence (termwise differentiation is legitimate: the series is entire in
$(a,x)$, locally uniformly)
$$\partial_\alpha N_\alpha(x)\big|_{\alpha=2}=\tfrac12\Big(-x^2+\sum_{m\ge2}\frac{(2x^2)^m(m-2)!}{(2m)!}\Big)
=\tfrac12\big(-x^2+T(x)\big),\qquad T(x)=\sum_{m\ge2}\frac{x^{2m}}{m(m-1)(2m-1)!!},$$
using $(2m)!=2^mm!\,(2m-1)!!$. **Closed form of $T(1)$.** Let $F(x)=\sum_{k\ge0}\frac{x^{2k+1}}{(2k+1)!!}=e^{x^2/2}\int_0^xe^{-t^2/2}dt$
(both sides solve $F'=1+xF$, $F(0)=0$). Termwise, $T'(x)=2\sum_{k\ge1}\frac{x^{2k+1}}{k(2k+1)!!}$ and
$(T'(x)/x)'=4\sum_{k\ge1}\frac{x^{2k-1}}{(2k+1)!!}=\frac4{x^2}(F(x)-x)$. With $T'(0)=0$ and $T(0)=0$, Fubini gives
$T(1)=\int_0^1x\int_0^x\frac{4(F(y)-y)}{y^2}dy\,dx=2\int_0^1(F(y)-y)\frac{1-y^2}{y^2}dy$. Since $F'=1+yF$,
$\frac d{dy}\big[-\frac{F(y)-y}y\big]=-F+\frac{F-y}{y^2}$, so $(F-y)(\frac1{y^2}-1)=\frac d{dy}\big[-\frac{F-y}y\big]+y$ and
(using $(F(y)-y)/y\to0$ as $y\to0$) $\int_0^1=1-F(1)+\frac12$. Thus $T(1)=3-2F(1)$ and
$$\partial_\alpha N_\alpha(1)\big|_{\alpha=2}=1-F(1),\qquad F(1)=e^{1/2}\!\int_0^1e^{-t^2/2}dt=\sqrt{e\pi/2}\,\mathrm{erf}(1/\sqrt2)=1.4106861346\ldots$$
**Implicit function theorem.** $(\alpha,x)\mapsto N_\alpha(x)$ is real-analytic and $\partial_xN_2(1)=-2\ne0$, so near $\alpha=2$
there is an analytic zero $\tilde s(\alpha)$ with $\tilde s(2)=1$ and $\tilde s'(2)=-\partial_\alpha N/\partial_xN=(1-F(1))/2$. It is the
*smallest* positive zero: $N_2\ge\epsilon_0>0$ on $[0,1-\epsilon]$ and $N_\alpha\to N_2$ uniformly on compacts, so $N_\alpha>0$ on
$[0,1-\epsilon]$ for $\alpha$ near 2, while $\tilde s$ is the unique zero in $[1-\epsilon,1+\epsilon]$. Finally
$p'=\frac{2-\delta}{1-\delta}=2+\delta+O(\delta^2)$. Hence
$$s_{p'}=1-\sigma\delta+O(\delta^2),\qquad\sigma=\frac{F(1)-1}2=0.2053430673212239988\ldots$$
Checks (`code_A/s_alpha.py`, 40 digits): the series value, `mpmath.diff`, and $(1-s_{p'})/\delta=0.20548$ at $p=1.999$ agree.
For comparison $\sqrt{2/p'}=1-\delta/4+O(\delta^2)$ (INV18 Lemma A.2), so $s_{p'}$ beats that bound at first order.
Values: $s_{p'}=0.46334,\,0.71573,\,0.84242,\,0.92227,\,0.97795,\,0.98937,\,0.99793$ at $p=1.1,1.3,1.5,1.7,1.9,1.95,1.99$.

Consequence for (Q2): first-order sharpness would mean $1-\kappa_p\sim0.2053\,\delta$. Note $\kappa_p\le1$, so any test function
with $R_p(f)^{1/p}\le1-c\delta$ is needed to get $1-\kappa_p\gtrsim\delta$; see §2 and §6: none is known, the dictator is a strict local
minimizer and the numerics give $\min R_p=1$.

## 2. The dictator is a strict local minimizer, dimension-free [proved]
**Theorem A2.** Let $p\in(1,2)$ and $\eta\in(0,\frac12]$ satisfy
 (i) $\psi(\eta^2)/\eta^2>\Lambda$, where $\psi(B)=((1+\eta)^2+B)^{p/2}-(1+\eta)^p$, $\Lambda=\frac{\varphi(\tau)-1}{\tau^2}(1-\eta)^{p-2}$,
 $\tau=\frac\eta{1-\eta}$, $\varphi(t)=\frac{(1+t)^p+(1-t)^p}2$;
 (ii) $\eta^{2-p}\Lambda<1$.
Then for every $n\ge1$ and every $g:\{-1,1\}^n\to\mathbb R$ with $\hat g(\{1\})=\mathbb E[x_1g]=0$, $\|g\|_\infty\le\eta$ and
$|\nabla g|(x)\le\eta$ for all $x$:
$$\mathbb E|\nabla(x_1+g)|^p-\big(\mathbb E|x_1+g|^p-|\mathbb E g|^p\big)\ \ge\ \Big(\frac{\psi(\eta^2)}{\eta^2}-\Lambda\Big)\mathbb E h_0^2+\big(|c|^p-\Lambda c^2\big)\ \ge0,$$
where $c=\mathbb Eg$ and $h_0(x')=\frac{g(1,x')+g(-1,x')}2-c$; in particular $R_p(x_1+g)\ge1$, with equality iff $g\equiv0$.
Since $R_p$ is invariant under $f\mapsto\lambda f$, this covers every $f=\lambda x_1+\tilde g$ with $\tilde g$ small relative to $\lambda$.

Certified values (interval arithmetic, `code_A/local_radius.py`): (i),(ii) hold with $\eta=0.5$ for $p\le1.5$; $\eta=0.478$
($p=1.7$), $0.446$ ($1.9$), $0.438$ ($1.95$), $0.432$ ($1.99$), $0.431$ ($1.999$). As $p\to2$ the admissible radius tends to a
positive limit $\approx0.43$ (both margins are $O(\delta)$ but positive).

*Proof.* Write $x=(x_1,x')$ and $g=c+h_0(x')+x_1h_1(x')$ (Fourier split; $h_0,h_1$ have no constant term because $\mathbb Eg=c$
and $\hat g(\{1\})=0$). Then $h_1=\frac{g(1,\cdot)-g(-1,\cdot)}2$, $k:=c+h_0=\frac{g(1,\cdot)+g(-1,\cdot)}2$, so
$|h_1|\le\eta$, $|k|\le\eta$. Let $f=x_1+g$.

*Gradient.* $\partial_1f=x_1(1+h_1)$, and for $j\ge2$, $\partial_jf=\partial_jh_0+x_1\partial_jh_1$. So
$|\nabla f|^2=A+|\alpha+x_1\beta|^2$ with $A=(1+h_1(x'))^2\in[(1-\eta)^2,a_1]$, $a_1=(1+\eta)^2$, $\alpha=\nabla'h_0(x')$,
$\beta=\nabla'h_1(x')$ ($\nabla'$ = gradient in $x'$). For fixed $A>0$, $\Psi_A(r)=(A+r^2)^{p/2}-A^{p/2}$ is increasing and convex
on $[0,\infty)$: $\Psi_A''(r)=p(A+r^2)^{p/2-2}(A+(p-1)r^2)>0$. By convexity and $|\alpha+\beta|+|\alpha-\beta|\ge2|\alpha|$,
$$\tfrac12\textstyle\sum_{x_1=\pm1}\Psi_A(|\alpha+x_1\beta|)\ge\Psi_A\big(\tfrac{|\alpha+\beta|+|\alpha-\beta|}2\big)\ge\Psi_A(|\alpha|)\ge\psi(|\alpha|^2),$$
the last step because $A\mapsto(A+B)^{p/2}-A^{p/2}$ is non-increasing (concavity of $t^{p/2}$) and $A\le a_1$. Moreover
$|\alpha|=|\nabla'k(x')|=\frac12|\nabla'g(1,x')+\nabla'g(-1,x')|\le\eta$. As $\psi$ is concave with $\psi(0)=0$,
$\psi(B)\ge\frac{\psi(\eta^2)}{\eta^2}B$ on $[0,\eta^2]$. Hence, with Poincaré on $\{-1,1\}^{n-1}$ ($\mathbb E'h_0=0$),
$$\mathbb E|\nabla f|^p\ \ge\ \mathbb E'(1+h_1)^p+\frac{\psi(\eta^2)}{\eta^2}\mathbb E'|\nabla'h_0|^2\ \ge\ \mathbb E'(1+h_1)^p+\frac{\psi(\eta^2)}{\eta^2}\mathbb E'h_0^2 .$$
*Function.* $|f|=|(1+h_1)+x_1k|$. With $a=1+h_1\ge1-\eta>0$, $|k/a|\le\tau\le1$:
$\frac12\sum_\pm|a\pm k|^p=a^p\varphi(k/a)$, and $\varphi(t)-1=\sum_{m\ge1}\binom p{2m}t^{2m}$ with all $\binom p{2m}>0$ for
$p\in(1,2)$ (the factors $p,p-1$ are positive and the $2m-2$ factors $p-2,\dots,p-2m+1$ negative). So $(\varphi(t)-1)/t^2$ is
increasing in $|t|$ and $\varphi(k/a)\le1+\frac{\varphi(\tau)-1}{\tau^2}\frac{k^2}{a^2}$. Using $a^{p-2}\le(1-\eta)^{p-2}$,
$$\mathbb E|f|^p\le\mathbb E'(1+h_1)^p+\Lambda\,\mathbb E'k^2=\mathbb E'(1+h_1)^p+\Lambda(c^2+\mathbb E'h_0^2).$$
*Conclusion.* $\mathbb Ef=c$, so subtracting gives the displayed inequality. By (i) the first term is $\ge0$; by (ii) and
$|c|\le\eta$, $|c|^p-\Lambda c^2=|c|^p(1-\Lambda|c|^{2-p})\ge0$, with equality only if $c=0$. If $R_p(f)=1$ then $c=0$ and $h_0=0$;
then $k=0$, $\mathbb E|f|^p=\mathbb E'(1+h_1)^p$ and $\mathbb E|\nabla f|^p-\mathbb E'(1+h_1)^p=\mathbb E\,\Psi_A(|\nabla'h_1|)>0$ unless
$\nabla'h_1\equiv0$, i.e. $h_1$ constant, i.e. $h_1=0$. So $g\equiv0$. $\square$

Remarks. (1) Without the Lipschitz condition one still gets, for each fixed $n$, the neighbourhood $\|g\|_\infty\le\eta/\sqrt{n}$
(since $|\nabla g|\le\sqrt n\|g\|_\infty$). (2) The second variation at $x_1$ in direction $g$ (formal, small $\epsilon$):
$R_p(x_1+\epsilon g)=1+\frac p2\epsilon^2\sum_{S}\hat g(S)^2\big(|S|-(2-p)\mathbf 1_{1\in S}-(p-1)\big)+O(\epsilon^3)$ for
$\mathbb Eg=\hat g(\{1\})=0$; the smallest coefficient is $2-p$ (directions $x_j$, $j\ne1$), consistent with $\kappa_2$ being
attained by all linear functions. A constant direction $g=c$ costs $+\epsilon^p|c|^p$ (first order in $\epsilon^p$).
(3) Novelty: this local statement is NEW AS FAR AS WE CAN TELL (no discussion of extremizers for $1<p<2$ was found).

## 2b. In every fixed dimension the constant is exactly 1 near $p=2$ [proved]
Let $\kappa_{p,n}^p=\inf\{R_p(f):f:\{-1,1\}^n\to\mathbb R\text{ non-constant}\}$; $\kappa_{p,n}$ is non-increasing in $n$ and
$\kappa_p=\lim_n\kappa_{p,n}$.

**Lemma A7a (first-order test on the $p=2$ extremals).** Let $\Psi_p(f)=\mathbb E|\nabla f|^p-\mathbb E|f|^p+|\mathbb Ef|^p$ and let
$f=a+L$, $L=\sum_ib_ix_i\ne0$, $|b|^2=\sum b_i^2$. Then $\Psi_2(f)=0$ and, with $u(t)=t\log t$, $F=f/|b|$, $\alpha=a/|b|$,
$$\partial_p\Psi_p(f)\big|_{p=2}=-\tfrac{|b|^2}2\big(\mathbb E\,u(F^2)-u(\alpha^2)\big)\le0,$$
with equality iff $a=0$ and $L=\pm|b|x_j$ for some $j$.
*Proof.* $\partial_p|t|^p=|t|^p\log|t|$ and $|\nabla f|\equiv|b|$; expanding $\log|f|=\log|F|+\log|b|$ and using $\mathbb EF^2=\alpha^2+1$, the
$\log|b|$ terms cancel, giving the formula. Jensen for the convex $u$: $\mathbb Eu(F^2)\ge u(\alpha^2+1)$, with equality iff $F^2$ is
constant. And $u(\alpha^2+1)\ge u(\alpha^2)$, strictly if $\alpha\ne0$ ($u(\alpha^2+1)>0\ge u(\alpha^2)$ when $\alpha^2\le1$; $u$
increasing on $[1,\infty)$). If $\alpha=0$ and $L^2/|b|^2\equiv1$ then $\sum_{i\ne k}b_ib_kx_ix_k\equiv0$, so one $b_i$ is nonzero. $\square$

So, to first order in $\delta$, no extremal of the $p=2$ Poincaré inequality violates $\kappa_p\ge1$. Formal first-order
perturbation theory gives $1-\kappa_p=o(\delta)$, i.e. coefficient $0$ instead of the $\sigma$ that first-order sharpness of
$s_{p'}$ would require. The degenerate points are exactly the pure dictators, which Theorem A2 covers. For each fixed $n$
this formal argument is rigorous:

**Proposition A7.** For every $n\ge1$ there is $p_n<2$ such that $\kappa_{p,n}=1$ for all $p\in[p_n,2)$. Equivalently,
$\mathbb E|f|^p-|\mathbb Ef|^p\le\mathbb E|\nabla f|^p$ for all $f$ on $\{-1,1\}^n$ and $p\in[p_n,2)$, with equality for $f=\pm c\,x_j$.

*Uniform radius in A2 near $p=2$* (`code_A/margins_p2.py`). At fixed $\eta$ both margins of (i),(ii) in Theorem A2 are
real-analytic in $\delta$ near $0$ (powers of positive bases) and vanish at $\delta=0$. Their $\delta$-derivatives at $0$ for
$\eta=0.3$ are $+0.352$ and $+2.331$, so A2 holds with $\eta_0=0.3$ for all $p\in[2-\delta_0,2)$, for some $\delta_0>0$. (The
derivative of margin (i) changes sign at $\eta\approx0.4315$, the limit radius.)

*Proof of A7.* Fix $n$; $V=\mathbb R^{\{-1,1\}^n}$ (all norms equivalent). $(p,f)\mapsto\Psi_p(f)$ is continuous on $[\frac32,2]\times V$
and $C^1$ in $p$ with $\partial_p\Psi$ jointly continuous ($|t|^p\log|t|$ is continuous, $=0$ at $t=0$). Suppose the claim fails:
there are $\delta_k\downarrow0$ and $f_k$ with $\Psi_{2-\delta_k}(f_k)<0$, normalized by $\mathbb Ef_k^2=1$ (homogeneity), and (subsequence)
$f_k\to f^*$, $\mathbb Ef^{*2}=1$.
*Case 1: $f^*$ non-constant.* $\Psi_2(f^*)=\lim\Psi_{2-\delta_k}(f_k)\le0$ and $\Psi_2=\mathbb E|\nabla f|^2-\mathrm{Var}f\ge0$ with equality only
for affine $f$, so $f^*=a+L$ is affine. (1a) If $f^*$ is not $\pm c\,x_j$, Lemma A7a gives $\partial_p\Psi_2(f^*)=-2c_0<0$; by the
mean value theorem $\Psi_{2-\delta_k}(f_k)=\Psi_2(f_k)-\delta_k\partial_p\Psi_{\tilde p_k}(f_k)\ge-\delta_k\partial_p\Psi_{\tilde p_k}(f_k)\ge c_0\delta_k>0$
for large $k$, a contradiction. (1b) If $f^*=\pm c\,x_j$, write $f_k=\lambda_kx_j+g_k$ with $\lambda_k=\mathbb E[x_jf_k]\to\pm c$ and
$\hat g_k(\{j\})=0$. Then $g_k/\lambda_k\to0$, so eventually $\|g_k/\lambda_k\|_\infty\le\eta_0$ and $\max|\nabla(g_k/\lambda_k)|\le\eta_0$,
and A2 (uniform radius) gives $R_{2-\delta_k}(f_k)=R_{2-\delta_k}(x_j+g_k/\lambda_k)\ge1$, a contradiction.
*Case 2: $f^*=\pm1$ constant.* WLOG $f_k=c_k+g_k$, $\mathbb Eg_k=0$, $c_k\to1$, $g_k\to0$, $g_k\ne0$; eventually $\|g_k\|_\infty\le\frac14$.
Taylor with $\mathbb Eg_k=0$: $\mathbb E|f_k|^p-c_k^p=\frac{p(p-1)}2\mathbb E[\xi^{p-2}g_k^2]$ with $\xi\in[\frac12,2]$, so it is
$\le\frac{p(p-1)}22^{2-p}\mathbb Eg_k^2$. With $g_k=t_kh_k$, $\mathbb Eh_k^2=1$, $t_k\le1$: $\mathbb E|\nabla f_k|^p=t_k^p\mathbb E|\nabla h_k|^p\ge t_k^2\mathbb E|\nabla h_k|^p$,
hence $R_p(f_k)\ge Q_p(h_k):=\frac{2^{p-1}}{p(p-1)}\mathbb E|\nabla h_k|^p$. Subsequence $h_k\to h^*$; $Q_2(h^*)=\mathbb E|\nabla h^*|^2\le1$
forces $h^*$ linear with $|\nabla h^*|\equiv1$ (Poincaré, $\mathbb Eh^*=0$, $\mathbb Eh^{*2}=1$). Then
$\partial_p\log Q_p(h^*)|_{p=2}=\log2-\frac32+\mathbb E[|\nabla h^*|^2\log|\nabla h^*|]=\log2-\frac32<0$. The same mean value argument gives
$Q_{2-\delta_k}(h_k)\ge Q_2(h_k)+0.4\,\delta_k\ge1+0.4\,\delta_k$ for large $k$, contradicting $R_{2-\delta_k}(f_k)<1$. $\square$

Remarks. (1) A7 is the rigorous version of the conjecture in each fixed dimension. A failure of the conjecture near $p=2$
(in particular first-order sharpness of $s_{p'}$) would need extremal sequences with $n\to\infty$: $p_n\to2$. (2) The proof is
soft (compactness); $p_n$ is not explicit. The numerics give $p_n\le1.1$ for $n\le8$. Symmetric functions show $p_n\ge1.1$ for
$n\ge500$, and $p_n\to p_*\approx1.115$ is the conjecture. (3) Novelty: NEW AS FAR AS WE CAN TELL.

## 3. Ceiling of the two-point (Bellman/duality) method: $\kappa\le1/s_p$ [proved, citing Davis 1976]
CRAS Thm 1.3/1.4 (= INV18 Thm 2.3 + Lemma): if $M:\mathbb R\times[0,\infty)\to\mathbb R$ satisfies the two-point inequality
$$2M(x,\|y\|)\ge M\big(x+a,\sqrt{a^2+\|y+b\|^2}\big)+M\big(x-a,\sqrt{a^2+\|y-b\|^2}\big)\quad\forall x,a\in\mathbb R,\ y,b\in\mathbb R^N,\ N\ge1,\tag{8}$$
then $\mathbb EM(f,|\nabla f|)\le M(\mathbb Ef,0)$ for all $f$. To deduce $\kappa(\mathbb E|f|^p-|\mathbb Ef|^p)^{1/p}\le\|\nabla f\|_p$ one
needs (H1) $M(x,y)\ge C(|x|^p-\kappa^{-p}y^p)$ and (H2) $M(x,0)\le C|x|^p$ for some $C>0$ (INV: $C=\frac{\alpha-1}{\alpha\beta}$,
$\kappa=s_{p'}$).

**Proposition A4.** Let $p\in(1,2)$. If $M$ satisfies (8) (even only for $b=0$, $N=1$), (H1) with constants $C,\kappa>0$, and
$M(0,0)\le0$, then $\kappa\le1/s_p$, where $s_p>1$ is Davis' sharp constant in $\|B_\tau\|_p\le s_p\|\tau^{1/2}\|_p$
(smallest positive zero of $N_p={}_1F_1(-\frac p2;\frac12;\frac{x^2}2)$; Davis, Duke Math. J. 43 (1976) 697–704, as quoted in
INV18 (1.6)). Since $s_\alpha=1-\sigma(\alpha-2)+O((\alpha-2)^2)$ (§1), $1/s_p=1-\sigma\delta+O(\delta^2)$: **the ceiling of the method
coincides with $s_{p'}$ to first order at $p=2$**, and is $<1$ for every $p<2$.

Values: $1/s_p=0.79213,\,0.84319,\,0.89104,\,0.93625,\,0.97924,\,0.997944$ vs $s_{p'}=0.46334,\,0.71573,\,0.84242,\,0.92227,\,0.97795,
\,0.997932$ at $p=1.1,1.3,1.5,1.7,1.9,1.99$ ($s_1=1.3069297$, Davis' classical constant).

*Proof.* (8) with $b=0$, $N=1$, $\|y\|=u$ reads $M(x,u)\ge\frac12\sum_\pm M(x\pm a,\sqrt{a^2+u^2})$ for all $x,a\in\mathbb R$, $u\ge0$.
Let $\tau$ be a bounded stopping time of a Brownian motion $B$ ($B_0=0$) and $h>0$. Skorokhod embedding: $\sigma_0=0$,
$\sigma_k=\inf\{t>\sigma_{k-1}:|B_t-B_{\sigma_{k-1}}|=h\}$, $G_k=\mathcal F_{\sigma_k}$, $X_k=B_{\sigma_k}$, $\kappa_h=\min\{k:\sigma_k\ge\tau\}$
(a $G$-stopping time, since $\{\kappa_h\ge k\}=\{\sigma_{k-1}<\tau\}\in G_{k-1}$). Put $U_k=h\sqrt{k\wedge\kappa_h}$. Given $G_{k-1}$,
$X_{k\wedge\kappa_h}-X_{(k-1)\wedge\kappa_h}=a_k\varepsilon_k$ with $a_k=h\mathbf 1\{\kappa_h\ge k\}$ $G_{k-1}$-measurable and
$\varepsilon_k=\pm1$ with probability $\frac12$ independent of $G_{k-1}$ (strong Markov property), and $U_k^2=U_{k-1}^2+a_k^2$. The
stopped process up to a fixed $K$ takes finitely many values, so the displayed inequality gives
$M(0,0)\ge\mathbb E\,M(X_{K\wedge\kappa_h},U_{K\wedge\kappa_h})\ge C\,\mathbb E\big[|X_{K\wedge\kappa_h}|^p-\kappa^{-p}U_{K\wedge\kappa_h}^p\big]$.
Let $K\to\infty$ (domination by $\sup_{t\le\sigma_{\kappa_h}}|B_t|^p\in L^1$ and Wald: $\mathbb E h^2\kappa_h=\mathbb E\sigma_{\kappa_h}\le\max\tau+h^2$),
then $h\to0$: $|X_{\kappa_h}-B_\tau|\le2h$, and by Wald's second identity
$\mathbb E|h^2\kappa_h-\sigma_{\kappa_h}|^2=\mathrm{Var}(\xi)h^2\,\mathbb E\,h^2\kappa_h\to0$ ($\xi$ = exit time of $[-1,1]$, $\mathrm{Var}\,\xi=2/3$),
$0\le\sigma_{\kappa_h}-\tau\le h^2\xi_{\kappa_h}$; so $h^2\kappa_h\to\tau$ in $L^1$, hence $\mathbb E(h^2\kappa_h)^{p/2}\to\mathbb E\tau^{p/2}$ ($p/2<1$). Thus
$$0\ge M(0,0)\ge C\big(\mathbb E|B_\tau|^p-\kappa^{-p}\,\mathbb E\tau^{p/2}\big)\quad\text{for every bounded stopping time }\tau.$$
By the sharpness of Davis' constant (and truncation $\tau\wedge T$, which is harmless since $\mathbb E\sup_{t\le\tau}|B_t|^p<\infty$ when
$\mathbb E\tau^{p/2}<\infty$), $\sup_\tau\mathbb E|B_\tau|^p/\mathbb E\tau^{p/2}=s_p^p$. Hence $\kappa^{-p}\ge s_p^p$. $\square$

Consequences. (1) No function $M(f,|\nabla f|)$ handled by the two-point induction can prove $\kappa_p>1/s_p$; in particular the
method can neither reach $\kappa_p=1$ nor disprove first-order sharpness (Q2): it is itself first-order sharp, which is
consistent with the authors' impression ("seems to be pretty good"). (2) The loss is structural: (8) must hold for trees
with *adapted* step sizes and $b=0$, which no cube function produces (if the step in coordinate $k$ depends on earlier
coordinates, the gradient picks up the extra terms $b\ne0$). Any proof of $\kappa_p>s_{p'}+o(\delta)$ must use more than the
pair $(f,|\nabla f|)$ with (8). (3) Between $s_{p'}$ and $1/s_p$ there is room only at second order near $p=2$.
Novelty: NEW AS FAR AS WE CAN TELL (no statement of this obstruction found in INV, INV18, or citing works).

## 4. Boolean functions satisfy $R_p\ge1$ [proved for $p\ge2\log_2\frac32$, citing Kahn–Park]
For $f=1-2\cdot\mathbf 1_A$ ($\mu=|A|2^{-n}$), $\partial_jf\in\{0,\pm1\}$ and $|\nabla f|^2=h_A$ on $A$, $h_{A^c}$ on $A^c$
($h_S(x)$ = number of neighbours of $x\in S$ outside $S$, $0$ off $S$). Kahn–Park (Proc. AMS 148 (2020), Thm 1.1;
arXiv:1909.04274): $\mathbb Eh_S^{\beta_0}\ge2\mu(S)(1-\mu(S))$, $\beta_0=\log_2\frac32$. For $\beta=p/2\ge\beta_0$, $h^\beta\ge h^{\beta_0}$
($h\in\{0,1,2,\dots\}$), so applying it to $A$ and $A^c$:
$$\mathbb E|\nabla f|^p\ge4\mu(1-\mu)=1-(1-2\mu)^2\ge1-|1-2\mu|^p=\mathbb E|f|^p-|\mathbb Ef|^p\qquad(2\log_2\tfrac32\le p\le2).$$
So $R_p(f)\ge1$ for all $\pm1$-valued $f$ when $p\ge1.16993$, with equality for $f=\pm x_j$. [conditional on the
Durcik–Ivanisvili–Roos–Xie theorem at $\beta=\frac12$ (arXiv:2602.20462, sharp $L^1$ Poincaré for Boolean $f$:
$\mathbb E|\nabla f|\ge\mathbb E|f-\mathbb Ef|=4\mu(1-\mu)$)] the same holds for all $p\in[1,2]$. A trivial corollary, recorded because it
confirms the working conjecture on the Boolean class; general two-valued $f=\alpha+\beta(1-2\mathbf 1_A)$ need the extra
inequality $\mathbb E|X|^p-|\mathbb EX|^p\le\mathrm{Var}X$ for two-point $X$ with gap 2. [numerical] This inequality holds on a
grid ($c\in[-4,4]$ step $0.005$, $\mu\in[0.0005,0.9995]$, nine values of $p\in[1,2)$; max ratio $=1$, approached only at $X=\pm1$
symmetric); with it, $R_p\ge1$ for all two-valued $f$ and $p\ge1.17$. Proved in the special case $c=1$ ($X\in\{0,2\}$,
$q=\Pr(X=2)$): it reduces to $h(q)=2^{2-p}(1-q)-1+q^{p-1}\ge0$, and $h$ is concave with $h(0)=2^{2-p}-1\ge0$, $h(1)=0$.

## 5. Rigorous upper bounds: $\kappa_p<1$ for all $p\in[1,1.1122]$ [proved by certified computation]
**Proposition A5.** For every $p\in[1,1.1122]$ there is an explicit symmetric $f:\{-1,1\}^n\to\mathbb Q$ ($n\in\{1000,4000\}$) with
$R_p(f)<1$; hence $\kappa_p<1$ on $[1,1.1122]$, with the explicit bounds $U(p)$ below.

*Method* (`code_A/cert_upper.py`, `code_A/cert_table.py`). For $f(x)=G(k)$, $k=\#\{j:x_j=-1\}$, the exact formula
$$R_p(f)=\frac{\sum_kw_k\,g_k^{p/2}}{\sum_kw_k|G_k|^p-|m|^p},\qquad w_k=\binom nk2^{-n},\quad m=\sum_kw_kG_k,\quad
g_k=(n-k)\Big(\frac{G_k-G_{k+1}}2\Big)^2+k\Big(\frac{G_k-G_{k-1}}2\Big)^2$$
holds (a point at level $k$ has $n-k$ neighbours at level $k+1$ and $k$ at level $k-1$). $G$ is stored with 9 decimals, so
$G_k,g_k,w_k,m$ are exact rationals. Every term $c\,a^t$ ($c,a\ge0$) is monotone in $t$, so for $p\in[a,b]$:
$N(p)\le\sum_kw_k\max(g_k^{a/2},g_k^{b/2})$ and $D(p)\ge\sum_kw_k\min(|G_k|^a,|G_k|^b)-\max(|m|^a,|m|^b)$. Powers are enclosed by
`mpmath.iv` (outward rounding, 25 digits); a $p$-interval is accepted when the upper end of the $N$-enclosure is below the lower
end of the $D$-enclosure. Adaptive bisection covers $[1,1.1]$ with three intervals (test functions optimized at $p=1.02,1.06,1.08$,
$n=1000$; bounds $R_p\le0.9496,\,0.9735,\,0.9990$), and $[1.1,1.1122]$ with three intervals ($n=4000$, optimized at
$p=1.104,1.109,1.111$; $R_p\le0.99418,\,0.99986,\,0.99988$ on $[1.1,1.10575]$, $[1.10575,1.1115]$, $[1.1115,1.1122]$). Independently,
$n=2000$ functions certify $[1.1,1.109]$. Commands: `python3 cert_upper.py results_crossover_n1000.json 1.0 1.1`,
`python3 cert_upper.py testfun_asym_n4000.json 1.1 1.1115`, `... 1.1115 1.1122`. The formula was cross-checked against a
brute-force full-cube evaluation ($n=12$, random rational $G$, agreement to 15 digits). The test functions are in
`code_A/results_crossover_n1000.json` (key `F`), `code_A/testfun_asym_n2000.json` and `code_A/testfun_asym_n4000.json`. They are
smoothed, slightly asymmetric step functions of $(n-2k)/\sqrt n$. The optimizers are not odd (the asymmetry is up to 35% of
$\|G\|_\infty$), and the odd part is slightly worse.

Rigorous point bounds ($\kappa_p\le U(p)$, interval arithmetic) and the known lower bounds:

| $p$ | $U(p)$ (rigorous) | $s_{p'}$ | $2^{-1/p}\cdot2/\pi$ |
|---|---|---|---|
| 1.00 | 0.88317 | 0 | 0.31831 |
| 1.02 | 0.90968 | 0.21889 | 0.32267 |
| 1.04 | 0.93460 | 0.30516 | 0.32691 |
| 1.06 | 0.95743 | 0.36858 | 0.33105 |
| 1.08 | 0.97333 | 0.41990 | 0.33508 |
| 1.10 | 0.99151 | 0.46334 | 0.33901 |
| 1.104 | 0.99508 | 0.47130 | 0.33979 |
| 1.107 | 0.99769 | 0.47713 | 0.34037 |
| 1.109 | 0.99701 | 0.48095 | 0.34075 |
| 1.110 | 0.99790 | 0.48285 | 0.34094 |
| 1.111 | 0.99877 | 0.48473 | 0.34113 |

(At $p=1$ the Gaussian half-space bound $\sqrt{2/\pi}=0.7979$ is better; the table uses only the finite-$n$ functions above.)
*No* test function in any family we tried gives $R_p<1$ for $p\ge1.12$ (§6), so the requested "$U(p)<1$ for all $1<p<2$"
[failed]: the evidence says no such $U$ exists for $p\ge p_*\approx1.115$.
Novelty: that $\kappa_p<1$ for $p$ near 1 follows softly from the $p=1$ Gaussian example and continuity of $p\mapsto R_p(f)$ for a
fixed $f$ (implicit in the literature, not stated); the explicit interval $[1,1.1122]$ and the bounds $U(p)$ are NEW AS FAR AS WE
CAN TELL. The gap to the conjectured threshold is small: the 1D Gaussian crossover is $p_*\approx1.1156$ (§6), and larger $n$
would push the certificate towards it.

## 6. Numerics [numerical]
Code: `code_A/ratio.py` (exact evaluation of $R_p$ and its analytic gradient on block-symmetric functions: blocks of size 1 are cube
coordinates, one block of size $n$ is the class of symmetric functions; validated by finite differences and by comparing the
block and full-cube evaluations), L-BFGS with many starts; `code_A/gauss1d.py` (1D Gaussian problem
$\inf_\varphi\mathbb E|\varphi'(Z)|^p/(\mathbb E|\varphi(Z)|^p-|\mathbb E\varphi(Z)|^p)$, piecewise-linear $\varphi$ on a graded grid, which
by the CLT is an upper bound for $\kappa_p^p$ in the limit and, via Ehrhard-type symmetrization (not verified here), plausibly
equals $(\kappa_p^G)^p$).
- All $f$ on $\{-1,1\}^n$: $n=2,3,4$ (40 starts), $n=5,6,7,8$ (36 starts: Gaussian, Cauchy, Boolean, low degree, smoothed majority,
  dictator+noise), $p\in\{1.1,1.3,1.5,1.7,1.9,1.95,1.99\}$: minimum $=1.000000000$ in every case; each of the five best local
  minima equals 1 and the minimizer is $c\,x_j$ (relative distance $<10^{-5}$) (`log_full.txt`, `results_full_n*.json`).
- Block-symmetric mixtures (`log_blocks.txt`): $(1,40)$, $(1,1,24)$, $(1,1,1,10)$, $p\in\{1.05,\dots,1.99\}$: min $=1$ (dictator, to
  $10^{-6}$); $(2,24)$ (which does not contain dictators): min $1.058$–$1.122$ for $p\le1.7$, $1.003$ at $p=1.99$.
- Symmetric $f$ (`log_cross.txt`, `log_push*.txt`), min $R_p$:

| $p$ | $n=100$ | $n=200$ | $n=500$ | $n=1000$ | $n=2000$ | $n=4000$ |
|---|---|---|---|---|---|---|
| 1.02 | 0.9797 | 0.9533 | 0.9247 | 0.9080 | | |
| 1.06 | | 0.9877 | 0.9664 | 0.9549 | | |
| 1.08 | | 1.0035 | 0.9855 | 0.9761 | | |
| 1.10 | 1.034 | 1.0182 | 1.0031 | 0.9955 | 0.9907 | 0.9876 |
| 1.104 | | | | | 0.9946 | 0.9917 |
| 1.107 | | | | | 0.9974 | 0.9947 |
| 1.109 | | | | | 0.9993 | 0.9967 |
| 1.111 | | | | | 1.0012 | 0.9986 |
| 1.113 | | | | | 1.0030 | 1.0005 |
| 1.115 | | | | | 1.0049 | 1.0024 |

  For $p\ge1.2$ symmetric functions were run at $n=100$ only ($1.083,1.112,1.123,1.092,1.035$ at $p=1.2,1.3,1.5,1.7,1.9$); the
  Gaussian minima below (the $n\to\infty$ limit of this class) are also $>1$ there. Crossover of the symmetric class: $\approx1.075$ ($n=200$), $1.098$ ($n=500$), $1.103$ ($n=1000$),
  $1.1097$ ($n=2000$), $1.1124$ ($n=4000$), increasing towards the Gaussian value $1.1156$.
- 1D Gaussian problem (`code_A/gauss1d.py`, 600 cells on $[-7,7]$, 15 starts per $p$, including asymmetric ones and the
  transplanted cube optimizers; `log_gauss.txt`). Min $R$: $0.9837$ ($p=1.1$), $0.9944$ ($1.11$), $0.99943$ ($1.115$), $1.0043$
  ($1.12$), $1.0136$ ($1.13$), $1.0304$ ($1.15$), $1.0637$ ($1.2$), $1.1040$ ($1.3$), $1.1216$ ($1.5$), $1.0917$ ($1.7$),
  $1.03487$ ($1.9$), $1.003633$ ($1.99$). Linear $\varphi$ gives $1/\mathbb E|Z|^p=1.244,1.211,1.163,1.103,1.03593,1.003643$ at
  $p=1.1,1.3,1.5,1.7,1.9,1.99$. Near $p=2$ the Gaussian minimum is $1+0.365\,\delta+O(\delta^2)$ (first order equal to the linear
  value, as the envelope argument predicts), so $\kappa^G_p>1$ there: the dictator, which has no Gaussian counterpart, is what
  pins $\kappa_p$ at 1 on the cube. Crossover
  $p_*\approx1.1156$ (linear interpolation between $1.115$ and $1.12$). The cube symmetric minima at $p=1.1$ ($0.9955,0.9907,0.9876$ for
  $n=1000,2000,4000$) approach the Gaussian $0.9837$ from above, as the CLT predicts.
- Dictator + Gaussian-type mixtures (`code_A/mixed_test.py`, `log_mixed*.txt`): the class of $f(x_1,x_2+\dots+x_{m+1})$, $m=1000,2000$,
  13 structured starts per $p$ (dictator; the symmetric optimum on all $m+1$ coordinates; symmetric optimum of the block $+\,t\,x_1$;
  products $x_1a(S)$; weighted thresholds $\mathrm{clip}((c\,x_1+S/\sqrt m)/\eta)$). Below the symmetric crossover the minimum is the
  symmetric optimum ($0.99537$ at $p=1.1$, $0.99993$ at $p=1.105$, $m=1000$). Above it ($m=1000$: $p=1.11,1.12,1.15,1.3$; $m=2000$:
  $p=1.111,1.115,1.12$) every start converges either to the dictator ($R=1+O(10^{-5})$) or to a local minimum $>1.001$.
  No mixture beats $\min(1,\text{symmetric})$, which supports $\kappa_p=\min(1,\kappa_p^G)$.
- Davis-extremal test (`code_A/stopped_walk.py`, full cube $n=14,18$): $f=X_\tau$, $X_k=x_1+\dots+x_k$,
  $\tau=\min\{k\ge k_0:|X_k|\ge c\sqrt{k+t_0}\}\wedge n$, 96 parameter choices, $p\in\{1.2,1.5,1.8\}$. These stopping rules beat the
  martingale square function ($\mathbb E|X_\tau|^p/\mathbb E\tau^{p/2}$ up to $1.054$ at $n=18$, $p=1.2$), yet $\min R_p=1$, attained
  only by the trivial rule $\tau\equiv1$ ($f=x_1$). On the cube the true gradient of an adapted stopping rule contains the
  extra terms ($b\neq0$ in (8)), and they more than pay for the Davis gain. This is the mechanism behind §3 and supports
  $\kappa_p=1$.

## 7. Literature and novelty
Searched: OpenAlex works citing the CRAS paper (9 records: Vasyunin–Volberg's Bellman-function book and its chapters,
Ivanisvili–Volberg 2017 martingale transforms, Ivanisvili–Russell 2023 Gauss space) and citing INV18 (7 records:
Ivanisvili–Li–van Handel–Volberg 2018 ($p=1$ endpoint), Li–Volberg 2018 (fractional Laplacians), Nayar–Rutkowski 2023,
Cordero-Erausquin–Eskenazis 2024 (log-Sobolev in Banach spaces), Beltran–Ivanisvili–Madrid 2026 (sharp isoperimetry,
exponent $\log_2\frac32$)); arXiv full-text search "Poincaré" + "Hamming cube" (through Nov 2026: also the 2026
critical-exponent paper arXiv:2602.20462 and an unrefereed Nov 2026 preprint arXiv:2611.09620 on Fourier positivity and
$L^1$ Poincaré inequalities with $\ell^q$ gradients on graphs, where dictators are extremal in a range of $q$, an analogous
phase transition for a different functional). Also an unrefereed 2026 preprint by an individual author claims the $p=1$
endpoint ($\mathbb E|f-\mathbb Ef|\le\sqrt{\pi/2}\,\mathbb E|\nabla f|$, problem N206), not used here.
None of these gives an upper bound on $\kappa_p$ ($c_p$) for $1<p<2$ other than $\kappa_p\le1$, or discusses extremizers.

| claim | status | novelty |
|---|---|---|
| A1 expansion $1-s_{p'}=\sigma\delta+\dots$, closed form of $\sigma$ | proved | elementary; probably classical in the theory of zeros of Hermite functions $H_\nu$ in the degree $\nu$, but not stated in the Poincaré literature (INV18 only gives $s_{p'}\ge\sqrt{2/p'}$) |
| A2 dimension-free local minimality of $x_1$ | proved | NEW AS FAR AS WE CAN TELL |
| A7 fixed-$n$: $\kappa_{p,n}=1$ for $p\in[p_n,2)$; first-order test on $p=2$ extremals | proved | NEW AS FAR AS WE CAN TELL |
| A3 ceiling $1/s_p$ of the two-point method | proved (uses Davis 1976) | NEW AS FAR AS WE CAN TELL |
| A4 Boolean $f$: $R_p\ge1$, $p\ge1.17$ | proved (Kahn–Park) | immediate corollary of KNOWN results |
| A5 $\kappa_p<1$ on $[1,1.1122]$ with explicit $U(p)$ | proved (certified computation) | qualitative version implicit/folklore; explicit range NEW AS FAR AS WE CAN TELL |
| A6 $\min R_p=1$ for $p\ge1.12$ in all tested classes | numerical | NEW AS FAR AS WE CAN TELL |

## 8. Ledger, conjecture, smallest missing lemma
- [proved] A1, A2, A7, A3, A5 (and A4 for $p\ge1.17$); [conditional on arXiv:2602.20462] A4 for $p\in[1,1.17)$; [numerical] A6
  and the two-valued extension of A4.
- [failed] (i) Perturbative test functions $x_1+\epsilon g$ cannot give $1-\kappa_p\gtrsim\delta$ (A2). (ii) Stopped random walks
  (Davis extremals) do not beat 1 (§6). (iii) Rigorous $U(p)<1$ for all $p<2$: none found; no test function beats 1 for
  $p\ge1.12$.
- Conjecture [numerical]: $\kappa_p=\min\{1,\kappa_p^G\}$, with $\kappa_p^G<1$ iff $p<p_*\approx1.115$; in particular
  $\kappa_p=1>s_{p'}$ on $[p_*,2)$, so (Q1) and (Q2) both have negative answers ($\lim_{p\to2}(1-\kappa_p)/(1-s_{p'})=0$).
- **Smallest missing lemma.** There is $p_0<2$ such that for all $p\in[p_0,2)$, all $n$ and all $f:\{-1,1\}^n\to\mathbb R$,
  $$\mathbb E|f|^p-|\mathbb Ef|^p\le\mathbb E|\nabla f|^p .$$
  Equivalently, $\sup_np_n<2$ in Proposition A7, i.e. the compactness argument of §2b must be made uniform in $n$. Two
  obstacles: the limit objects as $n\to\infty$ (Gaussian parts via the CLT, mixed with finitely many cube coordinates), and the
  non-uniform remainder of the $\delta$-expansion when $|\nabla f|$ has spikes. The dimension-free inputs already available are
  A2 (near dictators), Lemma A7a (first order on the extremals), and the Poincaré stability
  $\mathbb E|\nabla f|^2-\mathrm{Var}f\ge\|f-f^{\le1}\|_2^2$. Even a first-order version ($\kappa_p\ge1-o(\delta)$) would answer (Q2)
  negatively. By A3 the lemma cannot be proved from the
  pair $(f,|\nabla f|)$ and the two-point inequality (8) alone: an induction must keep track of more information, e.g. the
  conditional gradient in the last coordinate separately ($\partial_nf$ and $\nabla'f$), which is exactly what the counterexamples
  to (8) for $M=|x|^p-y^p$ exploit. A natural intermediate target is the Gaussian version
  $\int|\varphi|^pd\gamma-|\int\varphi\,d\gamma|^p\le\int|\varphi'|^pd\gamma$ for $p\in[p_*,2)$ (necessary by the CLT).
