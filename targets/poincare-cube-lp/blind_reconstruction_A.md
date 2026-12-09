# Blind reconstruction A — poincare-cube-lp (N205)

**Level reached: 1** (hypotheses and conclusions only; no key-lemma statements were used).

**Read:** `targets/ROLES.md`, `targets/poincare-cube-lp/blind_statements_A.md`, and `problems/N205-.../problem.tex` up to
"Our progress". **Not read:** `constructor_A.md`, `NOTE.md`, any audit file, `code_A/`, `code_hostile_A/`.

**Literature actually used.**
- J. Kahn, J. Park, *An isoperimetric inequality for the Hamming cube and some consequences*, Proc. AMS 148 (2020) 4213–4224
  (arXiv 1909.04274v2), Theorem 1.1. I read the statement and checked the structure of its proof (§2).
- B. Davis, *On the $L^p$ norms of stochastic integrals and other martingales*, Duke Math. J. 43 (1976) 697–704. The
  original was not accessible (paywall). I used its statement as restated in A. Osękowski, *A logarithmic bound for a stopped
  Brownian motion* (Introduction, (1.2)–(1.3)), and in G. Peskir, J. Math. Anal. Appl. 222 (1998), eqs. (2.8)–(2.11). The two
  restatements agree. The result is used **only** to identify $s_p$ as Davis' constant in R4. The inequality $\kappa\le 1/s_p$
  is proved below without it.
- Standard facts: Itô's formula, the strong Markov property and Blumenthal's 0–1 law for Brownian motion, Doob's $L^2$
  maximal inequality, and the large-$z$ asymptotics of Kummer's function (DLMF 13.7.1). The INV papers were not needed.

**Code:** `code_blind_A/` (scripts and text outputs; numerics marked as evidence unless stated rigorous).

## Verdicts

| | verdict | extra hypotheses / citations |
|---|---|---|
| R1 | **[proved]** | none |
| R2 | **[proved]**, in a stronger form: $\eta_0=\tfrac13$ works for **every** $p\in(1,2)$ (so any $\delta_0<1$), uniformly in $n$. **Yes**, $\eta_0=\tfrac12$ works for every $p\in(1,1.5]$. | none |
| R3 | **[proved]**; $p_n$ comes from compactness and is not explicit. The proof uses R2. | none |
| R4 | **[proved]** | Davis (1976) is cited only to identify $s_p$ with the sharp constant; the bound $\kappa\le1/s_p$ is self-contained |
| R5 | **[proved]**, computer-assisted: one explicit odd symmetric $f$ on $\{-1,1\}^{20001}$, certified with exact rationals and ball arithmetic on $p$-intervals covering $[1,1.1122]$ | none |
| R6 | **[proved]** | Kahn–Park, Theorem 1.1 (stated exactly below) |

---

## 0. Notation and elementary lemmas

$\mathbb E$ is the uniform expectation on $\{-1,1\}^n$, $x^{(i)}$ flips coordinate $i$, $D_if(x)=\frac{f(x)-f(x^{(i)})}2$, and
$|\nabla f|^2=\sum_i (D_if)^2$. Write $f=\sum_S\hat f(S)x^S$, $\delta=2-p$, and
$$\Phi_p(f):=\mathbb E|\nabla f|^p-\mathbb E|f|^p+|\mathbb Ef|^p .$$
For non-constant $f$ the denominator of $R_p$ is $>0$ (strict convexity of $|t|^p$, $p>1$; for $p=1$ use the definition), so
$R_p(f)\ge1\iff\Phi_p(f)\ge0$ and $R_p(f)=1\iff\Phi_p(f)=0$. Note $\Phi_p(\lambda f)=|\lambda|^p\Phi_p(f)$.
Let $\psi(t)=t^2\log t^2$, with $\psi(0)=0$.

**Lemma A (two-point inequality).** For $1\le p\le2$ and $c,t\in\mathbb R$,
$\frac{|c+t|^p+|c-t|^p}2-|c|^p\le|t|^p$. For $1<p<2$ and $ct\neq0$ the inequality is strict.

*Proof.* By the sign symmetries we may take $c\ge0$, $t>0$, and put $s=c/t$. We must show
$\phi(s)=\frac{(s+1)^p+|s-1|^p}2-s^p\le1=\phi(0)$. For $p=1$, $\phi(s)=\max(s,1)-s\le1$. For $p>1$, $\phi\in C^1(0,\infty)$ and
$\phi'(s)=\frac p2[(s+1)^{\alpha}+\operatorname{sgn}(s-1)|s-1|^{\alpha}]-ps^{\alpha}$ with $\alpha=p-1\in(0,1]$.
- For $s>1$, concavity of $y^\alpha$ gives $\frac{(s+1)^\alpha+(s-1)^\alpha}2\le s^\alpha$.
- For $0<s<1$, subadditivity gives $(1+s)^\alpha\le1+s^\alpha$ and $1\le(1-s)^\alpha+s^\alpha$, so
  $\frac{(1+s)^\alpha-(1-s)^\alpha}2\le s^\alpha$.

Hence $\phi'\le0$. For $\alpha<1$ both inequalities are strict, so $\phi(s)<1$ for $s>0$. ∎

**Lemma B (Fourier facts).** We have $D_if=\sum_{S\ni i}\hat f(S)x^S$, so $\mathbb E|\nabla f|^2=\sum_S|S|\hat f(S)^2\ge\operatorname{Var}f$
(Poincaré), and
$$\Phi_2(f)=\sum_{|S|\ge2}(|S|-1)\hat f(S)^2 .$$
If $r$ has no Fourier mass on degrees $\le1$, then $\mathbb E|\nabla r|^2\ge2\,\mathbb Er^2$ and $\mathbb E[x_iD_ir]=\hat r(\{i\})=0$.

For $L=\sum c_ix_i$, $|\nabla L|^2=|c|^2$ pointwise. Moreover $|L|$ is constant on the cube iff at most one $c_i\ne0$. Indeed,
if $c_1,c_2\ne0$, then $L(x)-L(x^{(2)})=2c_2x_2\ne0$. So $|L(x)|=|L(x^{(2)})|$ would force $L(x)+L(x^{(2)})=2\sum_{i\ne2}c_ix_i=0$
for all $x$, contradicting $c_1\ne0$.

**Lemma C (even binomial series).** For $1<p<2$ and $|t|<1$,
$$\tfrac12[(1+t)^p+(1-t)^p]=1+\tfrac{p(p-1)}2t^2+\textstyle\sum_{k\ge2}\binom p{2k}t^{2k},\qquad 0\le\binom p{2k}\le\frac{p(p-1)\delta}{2k(2k-1)}\le\frac\delta6\quad(k\ge2).$$
Hence $\frac12[(1+t)^p+(1-t)^p]\le 1+\big(\frac{p(p-1)}2+\frac\delta6\frac{t^2}{1-t^2}\big)t^2$.

*Proof.* $\binom p{2k}=\frac{p(p-1)}{(2k)!}\prod_{j=2}^{2k-1}(p-j)$. The product has $2k-2$ negative factors, so it is positive, and it is at most
$\delta\prod_{j=3}^{2k-1}(j-1)=\delta(2k-2)!$. Finally $p(p-1)\le2$. ∎

**Lemma D (one-sided Taylor bound).** For $1<p<2$ and $u,v\in\mathbb R$ (with $|u|^{p-2}u:=0$ at $u=0$),
$$|u+v|^p\le|u|^p+p|u|^{p-2}uv+\tfrac{p(p-1)}2\big(1+\tfrac{4\delta}{1-\delta}\big)|v|^p .$$

*Proof.* Let $g(t)=|u+tv|^p$. Then $g'$ is absolutely continuous with $g''=p(p-1)|u+tv|^{-\delta}v^2$ a.e., which is integrable
since $\delta<1$. So
$$g(1)-g(0)-g'(0)=p(p-1)v^2\int_0^1(1-t)|u+tv|^{-\delta}dt=p(p-1)|v|^{p}\int_0^1(1-t)|t-t_0|^{-\delta}dt,\qquad t_0=-u/v .$$
Write $|y|^{-\delta}\le1+(|y|^{-\delta}-1)_+$. Since $(|y|^{-\delta}-1)_+$ is supported in $[-1,1]$,
$$\int_0^1(1-t)|t-t_0|^{-\delta}dt\le\tfrac12+\int_{-1}^1(|y|^{-\delta}-1)_+dy=\tfrac12+\tfrac{2\delta}{1-\delta}.\ \ ∎$$

**Lemma E (logarithmic two-point facts).**
(a) $\frac{\psi(c+t)+\psi(c-t)}2\ge\psi(c)+\psi(t)$ for all $c,t$.
(b) $h(c):=\frac{\psi(1+c)+\psi(1-c)}2-\psi(c)>0$ for $c\ne0$.

*Proof.* (a) Set $D_p:=|c|^p+|t|^p-\frac{|c+t|^p+|c-t|^p}2$. By Lemma A, $D_p\ge0$ on $[1,2]$, and $D_2=0$. Hence
$\partial_pD_p|_{p=2}\le0$, and this derivative equals $\frac12[\psi(c)+\psi(t)-\frac{\psi(c+t)+\psi(c-t)}2]$.

(b) $h$ is even and $h(0)=0$. Let $\chi(t)=t\log|t|$. A direct computation gives $h'(c)=2k(c)$ with
$k(c)=\chi(1+c)-\chi(1-c)-2\chi(c)$, $k(0)=0$, and $k'(c)=\log\frac{|1-c^2|}{c^2}$. So for $c>0$, $k$ increases on $(0,2^{-1/2})$ and
decreases on $(2^{-1/2},\infty)$. For $c>1$, $k(c)=c\log(1-c^{-2})+\log\frac{c+1}{c-1}=c^{-1}+O(c^{-3})\to0^+$. Therefore
$k>0$ on $(0,\infty)$, so $h'>0$ there and $h(c)>0$ for $c>0$. ∎

---

## R1 — [proved]

$N_\alpha(x)={}_1F_1(-\frac\alpha2;\frac12;\frac{x^2}2)=\sum_{j\ge0}c_j(\alpha)x^{2j}$ with $c_0=1$ and
$c_{j+1}=c_j\frac{2j-\alpha}{(2j+1)(2j+2)}$. It is entire in $x$, analytic in $\alpha$, and solves $N''-xN'+\alpha N=0$, $N(0)=1$,
$N'(0)=0$ (Kummer's equation under $z=x^2/2$). In particular $N_2(x)=1-x^2$, so $s_2=1$ and $N_2'(1)=-2\ne0$.

*Location of the zero.* By the implicit function theorem there are $\rho,\epsilon>0$ and an analytic $x(\alpha)$, $x(2)=1$, such that
for $|\alpha-2|<\epsilon$ the function $N_\alpha$ has exactly one zero in $(1-\rho,1+\rho)$, namely $x(\alpha)$. On $[0,1-\rho]$,
$N_\alpha\to N_2\ge1-(1-\rho)^2>0$ uniformly, so for $\alpha$ close to 2, $N_\alpha$ has no zero there. Hence $s_\alpha=x(\alpha)$
is analytic near $\alpha=2$, and $s'(2)=-\partial_\alpha N_\alpha(1)|_{\alpha=2}/N_2'(1)$.

*Derivative.* $M:=\partial_\alpha N_\alpha|_{\alpha=2}$ solves $M''-xM'+2M=-N_2$ with $M(0)=M'(0)=0$. With $u=N_2$,
$$\big(e^{-x^2/2}(M'u-Mu')\big)'=-e^{-x^2/2}N_2u=-e^{-x^2/2}(1-x^2)^2 .$$
Integrating over $[0,1]$ and using $u(1)=0$, $u'(1)=-2$ gives $2e^{-1/2}M(1)=-\int_0^1e^{-x^2/2}(1-x^2)^2dx$.

Put $I_k=\int_0^1x^ke^{-x^2/2}dx$. Integration by parts gives $I_{k+2}=(k+1)I_k-e^{-1/2}$, hence
$\int_0^1e^{-x^2/2}(1-x^2)^2=I_0-2I_2+I_4=2I_0-2e^{-1/2}$. Therefore $M(1)=-(e^{1/2}I_0-1)$ and
$$s'(2)=\tfrac12M(1)=-\tfrac12\Big(e^{1/2}\int_0^1e^{-t^2/2}dt-1\Big)=-\sigma ,\qquad \sigma=0.2053430673\ldots$$

Since $p'=\frac{2-\delta}{1-\delta}=2+\frac\delta{1-\delta}$ is analytic in $\delta$, $s_{p'}=1-\sigma\delta+O(\delta^2)$. ∎

*Numerical check* (`r1_r4_numerics_output.txt`): the central difference gives $s'(2)=-0.205343067321$, and
$(1-s_{p'})/\delta=0.205357$ at $\delta=10^{-4}$.

---

## R2 — [proved], with explicit constants

Fix $n\ge1$ and $p\in(1,2)$. Write $x=(x_1,x')$ and $g=a(x')+x_1b(x')$. Then $\mathbb E[x_1g]=\mathbb Eb=0$ and
$f=x_1+g=x_1\beta+a$ with $\beta:=1+b$. Let $\eta<1$ be any number with $\|g\|_\infty\le\eta$ and $\max_x|\nabla g|(x)\le\eta$, and put
$$\nabla'=(D_2,\dots,D_n),\qquad Q_\pm:=|\nabla'a\pm\nabla'b|^2,\qquad m:=\mathbb Ea=\mathbb Ef .$$

*Pointwise facts.*
- $g(\pm1,x')=a\pm b$, so $|a|+|b|=\max(|a+b|,|a-b|)\le\eta$.
- $D_1f=x_1\beta$ and $D_if=D_ia+x_1D_ib$ for $i\ge2$. Hence $|\nabla f|^2=\beta^2+Q_{x_1}$ and $|\nabla g|^2=b^2+Q_{x_1}$, so
  $Q_\pm\le\eta^2-b^2$.
- If $\eta<1$, then $\beta-|a|\ge1-\eta>0$, so $|f|=\beta+x_1a$.

Averaging over $x_1$ (with $a,b$ independent of $x_1$):
$$\Phi_p(f)=\mathbb E_{x'}\big[G-H\big]+|m|^p,\qquad G=\tfrac12\textstyle\sum_\pm(\beta^2+Q_\pm)^{p/2},\quad H=\tfrac12\sum_\pm(\beta\pm a)^p .$$

*Lower bound for $G$.* $y\mapsto y^{p/2}$ is concave, and $0\le Q\le\eta^2-b^2$. So
$(\beta^2+Q)^{p/2}-\beta^p\ge\frac p2(\beta^2+\eta^2-b^2)^{-\delta/2}Q$. Since $\beta^2+\eta^2-b^2=1+2b+\eta^2\le(1+\eta)^2$,
$$G\ge\beta^p+\tfrac p2(1+\eta)^{-\delta}\,\bar Q,\qquad \bar Q=\tfrac{Q_++Q_-}2=|\nabla'a|^2+|\nabla'b|^2 .$$

*Upper bound for $H$.* $H=\beta^p\frac12\sum_\pm(1\pm t)^p$ with $t=a/\beta$, and $|t|\le\frac{\eta-|b|}{1-|b|}\le\eta$. By Lemma C,
using $\beta^{-\delta}\le(1-\eta)^{-\delta}$,
$$H\le\beta^p+W_2a^2,\qquad W_2:=(1-\eta)^{-\delta}\Big[\tfrac{p(p-1)}2+\tfrac{\delta\eta^2}{6(1-\eta^2)}\Big].$$

*Integration.* Poincaré on $\{-1,1\}^{n-1}$ (Lemma B) gives $\mathbb E|\nabla'a|^2\ge\mathbb Ea^2-m^2$ and
$\mathbb E|\nabla'b|^2\ge\mathbb Eb^2$ (as $\mathbb Eb=0$). Hence, with $W_1:=\frac p2(1+\eta)^{-\delta}\le1$,
$$\Phi_p(x_1+g)\ \ge\ (W_1-W_2)\,\mathbb Ea^2+W_1\,\mathbb Eb^2+\big(|m|^p-W_1m^2\big). \tag{R2.1}$$
Since $|m|\le\eta<1$, $|m|^p\ge m^2\ge W_1m^2$. So $\Phi_p\ge0$ as soon as

**(C)** $\displaystyle \frac p2\Big(\frac{1-\eta}{1+\eta}\Big)^{\delta}>\frac{p(p-1)}2+\frac{\delta\eta^2}{6(1-\eta^2)}$  (equivalently $W_1>W_2$).

Under strict (C), $\Phi_p=0$ forces $\mathbb Ea^2=\mathbb Eb^2=0$, i.e. $g\equiv0$. Conversely $R_p(x_1)=1$. So equality holds iff
$g\equiv0$. (For $n=1$, $\nabla'$ is empty, $a$ is constant and $b=0$, and the same computation applies.)

*$\eta_0=1/3$ for every $p\in(1,2)$.* Here $\frac{1-\eta}{1+\eta}=\frac12$ and $\frac{\eta^2}{6(1-\eta^2)}=\frac1{48}$. Since
$2^{-\delta}\ge1-\delta\log2$ and $p-1=1-\delta$,
$$\text{LHS}-\text{RHS}\ \ge\ \frac p2\,\delta(1-\log2)-\frac\delta{48}\ \ge\ \delta\big(0.1534-0.0209\big)>0 .$$
So R2 holds with $\eta_0=\frac13$ for all $p\in(1,2)$, all $n$ and every admissible $g$; any $\delta_0\in(0,1)$ works.
The constraint $\max|\nabla g|\le\eta_0$ is genuinely used (to get $Q_\pm\le\eta^2-b^2$).

*$\eta_0=1/2$ for $p\le1.5$: yes.* At $\eta=\frac12$, (C) reads
$k(p):=\frac p2\,3^{p-2}-\frac{p(p-1)}2-\frac{2-p}{18}>0$. Since $3^{p-2}$ is convex, it lies above its tangent at $p=1.5$, so
$k\ge q$ with
$$q(p)=\tfrac p{2\sqrt3}\big(1+(p-1.5)\log3\big)-\tfrac{p(p-1)}2-\tfrac{2-p}{18}.$$
$q$ is a concave quadratic (coefficient of $p^2$ is $\frac{\log3}{2\sqrt3}-\frac12<0$), with $q(1)=0.0745$ and $q(1.5)=0.0302$, so
$q>0$ on $[1,1.5]$. A rigorous ball-arithmetic evaluation gives $\min_{[1,1.5]}k\ge0.0300$ (`r2_condC_check_output.txt`).
Thus R2 holds with $\eta_0=\frac12$ for every $p\in(1,1.5]$. Numerically (C) at $\eta=\frac12$ holds up to $p\approx1.70$ and fails
just beyond it. As $p\to2$, (C) becomes $\log\frac{1+\eta}{1-\eta}+\frac{\eta^2}{6(1-\eta^2)}<1$, i.e. $\eta<0.4457$. This limits
the method, not the statement: no violation was found at $\eta=\frac12$ near $p=2$ (see below).

*Checks* (evidence): (R2.1) holds on 15,000 random admissible $g$, $n=2,\dots,6$, $p\in[1,2]$, $\eta\le0.6$
(`r2_chain_check_output.txt`, minimum slack $\ge0$). A local search for counterexamples ($n\le4$, $\eta\in\{\frac13,\frac12\}$,
$p\in[1.1,1.97]$) found none. The minimum of $\Phi_p/\mathbb Eg^2$ behaves like $\approx0.9\,\delta$ near $p=2$, matching the weak
coercivity in the affine directions (`r2_numerics_output.txt`).

---

## R3 — [proved] ($p_n$ non-explicit)

For $n=1$, Lemma A gives $\Phi_p\ge0$ for all $p\in[1,2]$. Fix $n\ge2$ and set
$A_n=\sqrt n\,2^{n/2}$, $K_n=2^{n/2}+1$. For $\mathbb Eh=0$ we have $\|h\|_\infty\le2^{n/2}\|h\|_2$ and
$\||\nabla h|\|_\infty\le A_n\|h\|_2$.

Decompose $f=c_0+L+r$ with $c_0=\hat f(\emptyset)$, $L=\sum c_ix_i$, $r$ the part of degree $\ge2$, and $s=\|r\|_2$. By homogeneity,
assume $\operatorname{Var}f=|c|^2+s^2=1$.

**Step 1 (near-constant: $|c_0|\ge K_n$).** Put $h=f-c_0$; WLOG $c_0>0$. Then $f\ge c_0-2^{n/2}\ge1$. By Taylor's formula with
$\xi\ge1$ and $\xi^{-\delta}\le1$, $\mathbb Ef^p-c_0^p=\frac{p(p-1)}2\mathbb E[\xi^{-\delta}h^2]\le\frac{p(p-1)}2$. Next,
$|\nabla h|^p\ge|\nabla h|^2\,\||\nabla h|\|_\infty^{-\delta}$, $\mathbb E|\nabla h|^2\ge|c|^2+2s^2=1+s^2$, and
$\||\nabla h|\|_\infty\le1+A_ns$. So
$$\mathbb E|\nabla f|^p\ge(1+s^2)(1-\delta A_ns)\ge1+s^2-2\delta A_ns\ge1-\delta^2A_n^2 .$$
Since $1-\frac{p(p-1)}2=\frac{\delta(3-\delta)}2$, we get $\Phi_p(f)\ge\frac{\delta(3-\delta)}2-\delta^2A_n^2>0$ for $\delta<A_n^{-2}$.
This is the near-constant degeneracy: at $p=2$, $c_0+h$ with $h$ linear has $R_2=1$ for every $c_0$. It is handled
uniformly here because $\xi^{-\delta}\le1$ costs nothing and the gain $\frac{3\delta}2$ beats the $O(\delta^2)$ loss.

**Step 2 (far from affine: $|c_0|\le K_n$, $s\ge\epsilon$).** On this compact set, $\|f\|_\infty,\||\nabla f|\|_\infty\le Y_n:=K_n+A_n$.
So $|\partial_q\Phi_q(f)|\le B_n:=3\max(e^{-1},Y_n^2\log Y_n)$ for $q\in[1,2]$, and by Lemma B,
$\Phi_p(f)\ge\Phi_2(f)-B_n\delta\ge s^2-B_n\delta\ge\epsilon^2-B_n\delta>0$ for $\delta<\epsilon^2/B_n$.

**Step 3 (near affine: $|c_0|\le K_n$, $s<\epsilon$), with $\epsilon:=1/(20A_n)$.** Replace $f$ by $f/|c|$. Then
$|c|=1$, $s\le2\epsilon$ (so $\|r\|_\infty\le A_ns\le\frac1{10}$ and $\||\nabla r|\|_\infty\le\frac1{10}$), and
$|c_0|\le2K_n$. Let $\ell=c_0+L$.

*3a (near a dictator).* Suppose $|c_0|+\sum_{j\ne i}|c_j|\le\frac1{10}$ for some $i$. Write $f=c_i(x_i+g)$ with
$g=(c_0+\sum_{j\ne i}c_jx_j+r)/c_i$. Then $\mathbb E[x_ig]=0$, $|c_i|\ge\sqrt{0.99}$, $\|g\|_\infty\le0.2/|c_i|<\frac13$ and
$|\nabla g|\le(0.1+0.1)/|c_i|<\frac13$. By R2 with $\eta_0=\frac13$ (and a coordinate permutation),
$\Phi_p(f)=|c_i|^p\Phi_p(x_i+g)\ge0$ for every $p\in(1,2)$.

*3b (affine part away from dictators).* Otherwise $\ell$ lies in the compact set
$$\mathcal L'=\{c_0+L:\ |c|=1,\ |c_0|\le2K_n,\ |c_0|+\textstyle\sum_{j\ne i}|c_j|\ge\frac1{10}\ \forall i\}.$$

(i) *Linear-in-$\delta$ gain at $\ell$.* We have $\Phi_p(\ell)=1-\mathbb E|\ell|^p+|c_0|^p$ and $\Phi_2(\ell)=0$. With
$\gamma(\ell):=-\partial_p\Phi_p(\ell)|_{p=2}=\frac12[\mathbb E\psi(\ell)-\psi(c_0)]$ and $T:=2K_n+\sqrt n\ge\|\ell\|_\infty$,
$$\Phi_{2-\delta}(\ell)\ge\delta\gamma(\ell)-\tfrac{\delta^2}2B',\qquad B'=2\sup_{0\le y\le T,\,1\le q\le2}y^q\log^2y .$$
Why $\gamma>0$ on $\mathcal L'$:
- $L$ is symmetric, so by Lemma E(a), $\mathbb E\psi(c_0+L)=\mathbb E\frac{\psi(c_0+L)+\psi(c_0-L)}2\ge\psi(c_0)+\mathbb E\psi(L)$.
  Hence $\gamma(\ell)\ge\frac12\mathbb E[L^2\log L^2]\ge0$ (Jensen, $\mathbb EL^2=1$), with strict inequality unless $|L|$ is
  constant.
- By Lemma B, $|L|$ is constant only for $L=\pm x_i$. In $\mathcal L'$ that forces $|c_0|\ge\frac1{10}$, and then
  $\gamma=\frac12h(c_0)>0$ by Lemma E(b).

$\gamma$ is continuous, so $\gamma\ge2\gamma_*>0$ on $\mathcal L'$, and $\Phi_p(\ell)\ge\gamma_*\delta$ for $\delta\le2\gamma_*/B'$.
This is where the degenerate affine functions are handled: non-dictator affine $\ell$ has $R_p(\ell)\downarrow1$ as $p\to2$, but
only at rate $\delta$. Dictators plus a small constant fall in 3a.

(ii) *Perturbation.* $|\nabla f|^2=1+u$ with $u=2\sum_ic_ix_iD_ir+|\nabla r|^2$. Then $|u|\le2|\nabla r|+|\nabla r|^2\le0.21$,
$\mathbb Eu=\mathbb E|\nabla r|^2$, and $u^2\le4.5|\nabla r|^2$. Second-order Taylor with $(1+\xi)^{p/2-2}\le0.79^{-3/2}<1.43$ gives
$$\mathbb E|\nabla f|^p\ge1+p\big(\tfrac12-0.81\,\delta\big)\mathbb E|\nabla r|^2\ge1+p(1-1.62\,\delta)s^2 .$$
By Lemma D, $\mathbb E|r|^p\le s^p$, $\mathbb E[\ell r]=0$ and $\mathbb Ef=c_0$,
$$\Phi_p(f)\ \ge\ \Phi_p(\ell)+p(1-1.62\delta)s^2-p\,\omega\,s-\big(1+\tfrac{5\delta}2\big)s^{2-\delta},$$
where $\omega:=\sup_{0\le y\le T}|y^{1-\delta}-y|\le C_T\delta$, $C_T=\max(\frac1{e(1-\delta)},T\log T)$. This uses
$|\mathbb E[|\ell|^{p-2}\ell r]|=|\mathbb E[(|\ell|^{p-2}\ell-\ell)r]|\le\omega s$ and
$\frac{p(p-1)}2(1+\frac{4\delta}{1-\delta})=\frac{(2-\delta)(1+3\delta)}2\le1+\frac{5\delta}2$.
- If $s^{-\delta}\le\frac32$: the quadratic terms are $\ge(\frac12-8\delta)s^2\ge\frac14s^2$ for $\delta\le\frac1{32}$, so
  $\Phi_p(f)\ge\gamma_*\delta-4C_T^2\delta^2$.
- If $s<(2/3)^{1/\delta}$: $\Phi_p(f)\ge\gamma_*\delta-2(C_T\delta+1)(2/3)^{1/\delta}$.

Both are $>0$ for $\delta$ small. This regime is the non-smoothness of $|t|^p$ at zeros of $\ell$: there the second-order term
behaves like $|r|^{p}$, not $r^2$, and it is absorbed by the $\gamma_*\delta$ gain when $s$ is tiny and by coercivity otherwise.

**Conclusion.** With $\delta_n$ the minimum of the finitely many thresholds above, $\Phi_p\ge0$ on $\{-1,1\}^n$ for all
$p\in[p_n,2)$, $p_n:=2-\delta_n$. Hence $\kappa_{p,n}=1$ there; it cannot exceed 1 because of $x_1$.
Finally $s_{p'}<s_2=1$ for $p'>2$ (Sturm, see R4), so $\kappa_{p,n}=1>s_{p'}$. ∎

*Illustration* (`r3_small_n_output.txt`, evidence): numerical $\inf R_p=1.000000$ for $n=2,3$ at $p\in[1.05,1.95]$, and for $n=4$
at $p\ge1.4$. By contrast R5 gives $\kappa_{p,20001}<1$ for $p\le1.1122$, so $p_n$ must depend on $n$.

---

## R4 — [proved]

**Davis' theorem (as restated by Osękowski and Peskir).** Let $B$ be a standard Brownian motion from 0 and $\tau$ a stopping time.
- For $0<q<\infty$: $\|B_\tau\|_q\le A_q\|\tau^{1/2}\|_q$.
- For $1<q<\infty$ with $\|\tau^{1/2}\|_q<\infty$: $a_q\|\tau^{1/2}\|_q\le\|B_\tau\|_q$.

The best constants are $A_q=\nu_q$ for $0<q\le2$ and $A_q=\mu_q$ for $q\ge2$, and $a_q=\mu_q$ for $1<q\le2$ and $a_q=\nu_q$ for
$q\ge2$. Here $\nu_q$ is the smallest positive zero of $x\mapsto M(-\frac q2,\frac12,\frac{x^2}2)$ (so $\nu_q=s_q$) and $\mu_q$ is
the largest positive zero of the parabolic cylinder function $D_q$. So for $1<p<2$, $s_p$ is the sharp constant in
$\|B_\tau\|_p\le s_p\|\tau^{1/2}\|_p$.

**$s_p$ exists and $s_p>1$.** For $0<\alpha<2$, $a=-\alpha/2\in(-1,0)$ gives $\Gamma(a)<0$. So
$N_\alpha(x)\sim\frac{\Gamma(1/2)}{\Gamma(a)}e^{x^2/2}(x^2/2)^{a-1/2}\to-\infty$ (DLMF 13.7.1), and a positive zero exists.

Sturm comparison: let $\alpha<\beta$, $u=N_\alpha$, $v=N_\beta$. Then $(e^{-x^2/2}(u'v-uv'))'=(\beta-\alpha)e^{-x^2/2}uv$. If
$s_\alpha\le s_\beta$, integrating over $[0,s_\alpha]$ gives $e^{-s_\alpha^2/2}u'(s_\alpha)v(s_\alpha)>0$, which is impossible
since $u'(s_\alpha)\le0\le v(s_\alpha)$. The same integration on $[0,s_\alpha]$ shows that $v=N_\beta$ must vanish in
$(0,s_\alpha)$, so $s_\beta$ exists for every $\beta>\alpha$ (e.g. $\beta=p'>2$). So $s_\alpha$ is strictly decreasing, and
$s_p>s_2=1>s_{p'}$ for $1<p<2$.

Also $(e^{-x^2/2}N_p')'=-pe^{-x^2/2}N_p<0$ on $[0,s_p)$, so $N_p$ decreases on $[0,s_p]$.

**Proof that $\kappa\le1/s_p$.** Label the hypotheses on $M$:
- (i) $M(x,u)\ge\frac12[M(x+a,\sqrt{a^2+u^2})+M(x-a,\sqrt{a^2+u^2})]$;
- (ii) $M(0,0)\le0$;
- (iii) $M(x,u)\ge C(|x|^p-\kappa^{-p}u^p)$.

No regularity or measurability of $M$ is needed.

*(a) Discrete consequence of (i)–(iii).* Let $\epsilon_1,\epsilon_2,\dots$ be i.i.d. Rademacher signs and
$a_k=a_k(\epsilon_1,\dots,\epsilon_k)$ arbitrary (predictable). Set $X_0=U_0=0$, $X_{k+1}=X_k+a_k\epsilon_{k+1}$ and
$U_{k+1}=\sqrt{U_k^2+a_k^2}$. Hypothesis (i) at $(X_k,a_k,U_k)$ says exactly that $M(X_k,U_k)$ is a supermartingale. Everything
takes finitely many values, so there are no integrability issues. By (iii) and (ii),
$$C\,\mathbb E[|X_N|^p-\kappa^{-p}U_N^p]\le\mathbb EM(X_N,U_N)\le M(0,0)\le0,\qquad\text{so}\qquad \mathbb E|X_N|^p\le\kappa^{-p}\,\mathbb EU_N^p. \tag{R4.1}$$

*(b) A Brownian test with $\mathbb E\tau^{p/2}<\infty$.* Fix $a<s_p$ and let $\tau=\inf\{t\ge1:|B_t|\ge a\sqrt t\}$. Then
$|B_\tau|\ge a\sqrt\tau$. The function $V(x,t)=t^{p/2}N_p(x/\sqrt t)$ satisfies $V_t+\frac12V_{xx}=0$, so on $\{|B_1|<a\}$,
$V(B_{t\wedge\tau\wedge T},t\wedge\tau\wedge T)$, $t\ge1$, is a bounded martingale: it stays in the compact set
$\{|x|\le a\sqrt t,\,1\le t\le T\}$. There $V\ge N_p(a)t^{p/2}$ with $N_p(a)>0$, and $V(B_1,1)\le1$. Hence
$N_p(a)\mathbb E[(\tau\wedge T)^{p/2};|B_1|<a]\le1$. Letting $T\to\infty$ gives $\tau<\infty$ a.s. and
$\mathbb E\tau^{p/2}\le1+1/N_p(a)<\infty$. So $\mathbb E|B_\tau|^p\ge a^p\mathbb E\tau^{p/2}$.

*(c) Transfer to (R4.1).* Fix $T$. Embed the simple random walk of step $h$ into $B$ (Skorokhod): $T^h_0=0$,
$T^h_{k+1}=\inf\{t>T^h_k:|B_t-B_{T^h_k}|=h\}$, $X^h_k=B_{T^h_k}$. The increments of $T^h$ are i.i.d. with mean $h^2$ and variance
$\frac23h^4$, so by Doob $\sup_{k\le T/h^2}|T^h_k-kh^2|\to0$ in probability. Hence $Z^h(t):=X^h_{\lfloor t/h^2\rfloor}\to B$
uniformly on $[0,T]$ in probability.

Let $\sigma_h=\min\{k\ge\lceil h^{-2}\rceil:|X^h_k|\ge ah\sqrt k\}\wedge\lfloor T/h^2\rfloor$, a stopping time of the walk. Taking
$a_k=h\mathbf 1_{k<\sigma_h}$ in (R4.1) gives $\mathbb E|X^h_{\sigma_h}|^p\le\kappa^{-p}\mathbb E(h^2\sigma_h)^{p/2}$.

Almost surely $|B_1|\ne a$ and $\tau\ne T$, and if $\tau<T$ the path enters $\{|x|>a\sqrt t\}$ immediately after $\tau$. The last
fact follows from the strong Markov property and $\limsup_{s\downarrow0}W_s/s=\infty$ (Blumenthal 0–1), since the boundary
increment is $\le\frac{a s}{2}$. On this event, uniform convergence gives $h^2\sigma_h\to\tau\wedge T$ and
$X^h_{\sigma_h}\to B_{\tau\wedge T}$ along a.s.-convergent subsequences. The family $|X^h_{\sigma_h}|^p\le\max_{k\le T/h^2}|X^h_k|^p$
is bounded in $L^{2/p}$ (Doob: $\mathbb E\max|X^h|^2\le4T$), so it is uniformly integrable, and $h^2\sigma_h\le T$. Therefore
$$\mathbb E|B_{\tau\wedge T}|^p\le\kappa^{-p}\,\mathbb E(\tau\wedge T)^{p/2}.$$

*(d) $T\to\infty$.* $\mathbb E|B_{\tau\wedge T}|^p\ge a^p\mathbb E[\tau^{p/2};\tau\le T]$, and
$\mathbb E(\tau\wedge T)^{p/2}\le\mathbb E[\tau^{p/2};\tau\le T]+\mathbb E[\tau^{p/2};\tau>T]$, where the last term tends to 0. Hence
$a^p\mathbb E\tau^{p/2}\le\kappa^{-p}\mathbb E\tau^{p/2}$ with $\mathbb E\tau^{p/2}\ge1$, so $a\le1/\kappa$. Since $a<s_p$ was arbitrary,
$\kappa\le1/s_p$. ∎

Only the sharpness direction of Davis' theorem enters (part (b) is a self-contained Shepp-type argument). Davis' inequality
itself is needed only to call $s_p$ "the sharp constant".

**Expansion.** By the R1 computation, $\frac{ds_\alpha}{d\alpha}|_{\alpha=2}=-\sigma$. With $\alpha=p=2-\delta$:
$s_p=1+\sigma\delta+O(\delta^2)$ and $1/s_p=1-\sigma\delta+O(\delta^2)$, with the same $\sigma$ as R1. ∎

Numerically $(1-1/s_p)/\delta=0.2053453$ at $\delta=10^{-4}$. Also, for every $\delta$ tested, $s_{p'}<1/s_p$
(e.g. $0.97795<0.97924$ at $\delta=0.1$), consistent with INV's constant lying under this ceiling (`r1_r4_numerics_output.txt`).

---

## R5 — [proved] (computer-assisted, rigorous)

**Test function.** $n=20001$, $m=10000$, $k(x)=\#\{i:x_i=+1\}$, $f(x)=F(k(x))$, where:
- $F(m+j)=N_j/10^6$ for $1\le j\le114$, with the integers $N_j\in[1,10^6]$ listed in `code_blind_A/r5_F_n20001.txt`
  ($N_1=38170,\dots,N_{114}=999986$);
- $F(k)=1$ for $k\ge m+115$;
- $F(n-k)=-F(k)$.

Then $\mathbb Ef=0$ exactly, and for $k>m$, $|\nabla f|^2(k)=k\big(\frac{F(k)-F(k-1)}2\big)^2+(n-k)\big(\frac{F(k)-F(k+1)}2\big)^2$,
an exact rational.

**Certificate** (`r5_certify.py`, output `r5_certify_output.txt`). The symmetry $x\mapsto-x$ gives
$$\mathbb E|\nabla f|^p=2\sum_{k=m+1}^{m+115}w_kG_k^{p/2},\qquad \mathbb E|f|^p=2\sum_{k=m+1}^{m+114}w_k|F(k)|^p+\tau_0,$$
with $w_k=\binom nk2^{-n}$ (exact integers) and $\tau_0=(2^n-2\sum_{k=m+1}^{m+114}\binom nk)/2^n$ (exact).

Each term $t^p$ is monotone in $p$. So on a $p$-interval $[\alpha,\beta]$, $\sup\mathbb E|\nabla f|^p$ is bounded by taking each
$G_k^{p/2}$ at the worse endpoint, and $\inf\mathbb E|f|^p$ by taking each $|F(k)|^p$ at $\beta$. These bounds are evaluated in
160-bit ball arithmetic (arb via python-flint). A second check evaluates $\mathbb E|\nabla f|^p-\mathbb E|f|^p$ with $p$ itself a
ball covering the interval.

Result: **all 57 intervals** of an initial step $1/500$ covering $[1,\frac{5561}{5000}]=[1,1.1122]$ are certified; an independent
rerun with step $1/20000$ certifies 2244 intervals. The smallest certified gap is
$\inf_p\mathbb E|f|^p-\sup_p\mathbb E|\nabla f|^p\ge0.002251$, on $[1.110,1.112]$. Hence $R_p(f)<1$, so $\kappa_p\le R_p(f)^{1/p}<1$
for every $p\in[1,1.1122]$; $p=1$ is included and read with $p=1$.

**Independent cross-check** (`r5_verify_full.py`, evidence). All 20002 levels in 60-digit arithmetic, without the symmetry or
tail reduction, give $\mathbb Ef=0$, $R_1(f)=0.895465$ and $R_{1.1122}(f)=0.997350$, matching the certified bounds digit for digit.

**Context** (`r5_exploration_output.txt`, evidence). For odd functions of the Hamming weight, the Gaussian (CLT) limit problem
$\inf_\phi\mathbb E|\phi'|^p/\mathbb E|\phi|^p$ crosses 1 at $p\approx1.1156$ (grid-limited). So 1.1122 is close to the ceiling of this family. The optimized cube values at
$p=1.1122$ approach the Gaussian value $0.9966$ from above: $R\approx1.0063,\ 0.99975,\ 0.99735,\ 0.99700$ for
$n=1001,\ 4001,\ 20001,\ 40001$.

---

## R6 — [proved] (citation: Kahn–Park)

**Kahn–Park, Theorem 1.1.** For every $A\subseteq\{0,1\}^n$, $\int h_A^\beta d\mu\ge2\mu(A)(1-\mu(A))$. Here
$\beta=\log_2\frac32$, $\mu$ is uniform measure, and $h_A(x)$ is the number of neighbours of $x$ outside $A$ if $x\in A$, and $0$
otherwise. It is sharp for subcubes of codimension 1 and 2.

**Proof of R6.** Identify $\{-1,1\}^n$ with $\{0,1\}^n$, and let $f$ be non-constant and $\{\pm1\}$-valued with $A=\{f=1\}$,
$\mu=\mu(A)$. Then $D_if\in\{0,\pm1\}$, so $|\nabla f|^2(x)$ is the number of neighbours $y$ with $f(y)\ne f(x)$. At each $x$
exactly one of $h_A(x),h_{A^c}(x)$ can be nonzero, so $|\nabla f|^{2\beta}=h_A^\beta+h_{A^c}^\beta$. Applying Kahn–Park to $A$ and
to $A^c$:
$$\mathbb E|\nabla f|^{2\beta}\ge4\mu(1-\mu)=1-(\mathbb Ef)^2 .$$
For $2\beta\le p\le2$:
- $|\nabla f|^2\in\{0,1,2,\dots\}$, so $|\nabla f|^p\ge|\nabla f|^{2\beta}$ pointwise;
- $|\mathbb Ef|\le1$ and $p\le2$, so $|\mathbb Ef|^p\ge(\mathbb Ef)^2$.

Hence $\mathbb E|f|^p-|\mathbb Ef|^p=1-|\mathbb Ef|^p\le1-(\mathbb Ef)^2\le\mathbb E|\nabla f|^p$, i.e. $R_p(f)\ge1$. ∎

*Check* (`r6_check_output.txt`, exhaustive over all Boolean $f$ for $n\le4$): the Kahn–Park slack and the R6 slack have minimum
exactly 0 (subcubes and dictators). On these small cubes Boolean violations of $R_p\ge1$ appear only for $p\lesssim0.83$
(majority on 3 bits: $R_p=\frac34 2^{p/2}$). So R6's range is far from sharp there, but that is not claimed.

---

## Comparison with the written proof

Not performed: per the task I did not read `constructor_A.md`, so the comparison is left to the coordinator. Points worth
comparing:
1. R2 is proved here by a single global inequality with $\eta_0=\frac13$ for all $p\in(1,2)$, without any smallness of $\delta$.
   The only inputs are Poincaré on the $x'$-cube, and the uniform $L^\infty$ and gradient bounds, which control the weights
   $\beta^{-\delta}$ and the concavity loss.
2. R3 needs three regimes: near-constant (Step 1), near-dictator (via R2), and affine non-dictator. The last needs a
   linear-in-$\delta$ gain $\gamma(\ell)=\frac12[\mathbb E\psi(\ell)-\psi(c_0)]>0$, from Lemma E and Jensen, plus the
   one-sided bound of Lemma D at zeros of $\ell$.
3. R4 uses only the sharpness direction (a Shepp-type stopping time) plus an invariance-principle transfer to Rademacher
   martingales.
4. R5's certificate is on $n=20001$ and covers exactly $[1,1.1122]$, with minimum gap $2.25\times10^{-3}$.
