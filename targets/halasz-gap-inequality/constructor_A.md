Curated by Paata Ivanisvili

# A Turán inequality across a gap in the middle of an interval (Halász's question of 1983; lead L8, context N234 and N129) — constructor A

Times: work from 22:05 PT, 21 December 2026; this report written 23:40 PT, 21 December – 00:15 PT, 22 December 2026, followed by a
second reading as a hostile referee (changes recorded in §9).

**Status: PROVED (Theorem 1, Corollary 1, Theorem 2, Corollary 3, Proposition 4); not yet audited.** For every exponential sum
$f(x)=\sum_{j=1}^nb_je^{\lambda_jx}$ with arbitrary complex $b_j$ and arbitrary complex exponents $\lambda_j$ (in particular for real
frequencies), $|f(0)|\le C n\,e^{Cna}\max_{a\le|x|\le1}|f(x)|$ for $0<a\le\frac12$, with an absolute constant $C$. This is the inequality
that G. Halász asked for in 1983 ("$\sqrt a$ can probably be replaced by $a$ in this case which, if true, would be sharp"), with the
polynomial factor even of order $n$; the exponent is of the right order (Proposition 4). The same proof gives a version with arbitrary
"holes" in a lattice of sample points (Theorem 2) and a version for measurable exceptional sets that stay away from the ends of the
interval (Corollary 3). *Not claimed:* the sharp constant in the exponent; measurable exceptional sets that reach the ends; the general
case of N234 (where the maximum of $|f|$ on the interval may sit near an end); anything about N129. For **real** exponents the result
(even with measurable exceptional sets anywhere in $[-1,1]$) is a theorem of P. Borwein and T. Erdélyi (Math. Ann. 2000, see §6); their
method needs real exponents. The new part is the case of complex exponents, which contains the case of real frequencies.

## 1. Claims

> **Setting.** $n\ge1$ is an integer, $b_1,\dots,b_n\in\mathbb C$, $\lambda_1,\dots,\lambda_n\in\mathbb C$ (repetitions allowed),
> $f(x)=\sum_{j=1}^nb_je^{\lambda_jx}$ for $x\in\mathbb R$. For $0<a<1$, $E_a=[-1,-a]\cup[a,1]$. $|E|$ is Lebesgue measure. All constants
> are absolute.
>
> **Theorem 1.** There is an absolute constant $C_1$ such that for all $n\ge1$, $a\in(0,\frac12]$ and all $f$ as above,
> $$|f(0)|\le C_1\,n\,e^{C_1na}\max_{x\in E_a}|f(x)| .$$
>
> **Corollary 1** (Halász's normalization). For all $n\ge1$, $a\in(0,1]$ and all $f$: $|f(0)|\le C_1\,n\,e^{C_1na}\max_{a\le|x|\le a+1}|f(x)|$.
>
> **Theorem 2** (lattice with holes). There is an absolute constant $C_2$ such that for all integers $n\ge1$, $K\ge8n$, every set
> $J\subset\{1,\dots,K-8n+2\}$ and all $f$ as above,
> $$|f(0)|\le C_2\sqrt{nK}\;C_2^{\,|J|}\max_{k\in\{1,\dots,K\}\setminus J}\max\bigl(|f(k/K)|,|f(-k/K)|\bigr).$$
>
> **Corollary 3** (measurable sets away from the ends). There is an absolute constant $C_3$ such that for all $n\ge1$, $\eta\in(0,1]$,
> every measurable $E\subset[-1+\eta,1-\eta]$ and all $f$ as above,
> $$|f(0)|\le\frac{C_3\,n}{\sqrt\eta}\exp\Bigl(\frac{C_3(1+n|E|)}{\eta}\Bigr)\sup_{x\in[-1,1]\setminus E}|f(x)| .$$
>
> **Proposition 4** (order of the exponent). (a) For odd $n=2m+1$, every $a\in(0,1)$ and $\varepsilon>0$ there is $f$ with real
> frequencies and $|f(0)|\ge(1-\varepsilon)T_m\bigl(\frac{1+a^2}{1-a^2}\bigr)\max_{E_a}|f|\ge\frac{1-\varepsilon}2e^{(n-1)a}\max_{E_a}|f|$.
> (b) For odd $n=2m+1$ and $a\in(0,1)$ there is $f$ with real frequencies (in arithmetic progression) and
> $|f(0)|\ge\frac12\exp\bigl((n-1)\sin\frac{\pi a}{1+a}\bigr)\max_{E_a}|f|$.

Explicit admissible values (not optimized): with $\beta=(128e/\pi)^4$, $C_2=\sqrt{5\beta}$, $C_1=4C_2$, $C_3=\sqrt{17}\,C_2$.

## 2. Claim ledger

| Claim | Tag | Where |
|---|---|---|
| Theorem 2 | [proved] | §4.7 |
| Theorem 1, Corollary 1 | [proved] (from Theorem 2) | §4.8 |
| Corollary 3 | [proved] (from Theorem 2 and an averaging over the lattice step) | §4.9 |
| Proposition 4 | [proved] (classical Chebyshev examples) | §4.10 |
| The construction behaves as claimed for random data (identity exact to 50 digits, costs grow like $e^{cna}$ at fixed $na$ only through a factor $\approx n$) | [numerical], not used | §7, `code_A/` |
| No frequency set with superlinear exponent found for $n\le10$ | [numerical], not used | `code_A/lp_extremal.py` |

## 3. Notation and external results

* $T_k$ is the Chebyshev polynomial of degree $k$: $T_k(\cos z)=\cos(kz)$ for all $z\in\mathbb C$ (both sides are entire functions of $z$
  that agree on $\mathbb R$). With $z=iu$: $T_k(\cosh u)=\cosh(ku)$ for all $u\in\mathbb C$, $k\ge0$.
* $w(y)\,dy=\frac{dy}{\pi\sqrt{1-y^2}}$ on $(-1,1)$ (a probability measure); it is the image of the uniform probability measure $d\mu$ on
  $\mathbb T=\mathbb R/2\pi\mathbb Z$ under $\theta\mapsto\cos\theta$. $\langle u,v\rangle=\int_{-1}^1u\bar v\,w$, $\|u\|^2=\langle u,u\rangle$.
  Orthogonality: $\int T_kT_lw=0$ ($k\ne l$), $\int T_0^2w=1$, $\int T_k^2w=\frac12$ ($k\ge1$). For a polynomial $p=\sum_k\hat p_kT_k$:
  $\hat p_0=\int pw$, $\hat p_k=2\int pT_kw$ ($k\ge1$), and $\|p\|^2=|\hat p_0|^2+\frac12\sum_{k\ge1}|\hat p_k|^2$.
* $\mathcal P_D$: polynomials of degree $\le D$ with complex coefficients.
* **(E1) Turán's lemma on the circle** (F. L. Nazarov, *Local estimates for exponential polynomials and their applications to inequalities
  of the uncertainty principle type*, Algebra i Analiz 5 (1993), no. 4, 3–66; St. Petersburg Math. J. 5 (1994), 663–717,
  **Theorem 1.4**; text checked in the author's archived draft). *Let $p(z)=\sum_{k=1}^Nc_kz^{m_k}$, $c_k\in\mathbb C$, $m_1<\dots<m_N$
  integers, and let $E\subset\mathbb T$ be measurable. Then $\sum_k|c_k|\le\bigl(\frac{16e}{\pi\,\mu(E)}\bigr)^{N-1}\sup_{z\in E}|p(z)|$.*
  ($\mu$ is the normalized Haar measure.) We use it for $p(e^{i\theta})=\sum_kc_ke^{im_k\theta}$; then $\sup_{\mathbb T}|p|\le\sum|c_k|$.
* The averaging idea of Lemma 3 is that of P. Borwein, T. Erdélyi, *Nikolskii-type inequalities for shift invariant function spaces*,
  Proc. Amer. Math. Soc. 134 (2006), 3243–3246; we need a discrete version and prove it.

## 4. Proofs

### 4.1 Lemma 1 (even part)

Let $c(x)=\frac12(f(x)+f(-x))=\sum_jb_j\cosh(\lambda_jx)$. Then $c(0)=f(0)$ and $|c(x)|\le\max(|f(x)|,|f(-x)|)$ for all $x$. *Proof:*
$e^{\lambda x}+e^{-\lambda x}=2\cosh(\lambda x)$, and the triangle inequality. $\square$

### 4.2 Lemma 2 (lattice identity)

Let $K\ge1$, $\tau=1/K$, $J\subset\{1,\dots,K\}$, and let $R=\sum_{k=0}^K\hat R_kT_k$ be a polynomial of degree $\le K$ with
(i) $\hat R_0=1$, (ii) $\hat R_k=0$ for $k\in J$, (iii) $R(\cosh(\lambda_j\tau))=0$ for $j=1,\dots,n$. Then
$$c(0)=-\sum_{k\in\{1,\dots,K\}\setminus J}\hat R_k\,c(k\tau),\qquad |f(0)|\le\Bigl(\sum_{k=1}^K|\hat R_k|\Bigr)\max_{k\in\{1..K\}\setminus J}\max\bigl(|f(k\tau)|,|f(-k\tau)|\bigr).$$
*Proof.* By §3, $0=R(\cosh\lambda_j\tau)=\sum_{k=0}^K\hat R_k\cosh(k\lambda_j\tau)$. Multiply by $b_j$ and sum over $j$:
$0=\sum_k\hat R_k\sum_jb_j\cosh(\lambda_jk\tau)=\sum_k\hat R_kc(k\tau)$. Use (i), (ii), then Lemma 1. $\square$

### 4.3 Lemma 3 (a discrete Nikolskii inequality at the centre)

Let $Z\subset\mathbb C\setminus\{0\}$ be finite, $N=|Z|$, and let $\mathcal H$ be the complex span of the functions $k\mapsto z^k$
($z\in Z$) on $\mathbb Z$. For every integer $m\ge N$ and every $H\in\mathcal H$,
$$|H(0)|^2\le\frac Nm\sum_{l=-(m-1)}^{m-1}|H(l)|^2 .$$
*Proof.* For distinct $z_1,\dots,z_N$ and $m\ge N$ the matrix $(z_i^k)_{1\le i\le N,\,0\le k\le m-1}$ has rank $N$ (its first $N$ columns
form an invertible Vandermonde matrix). Hence the functions $k\mapsto z^k$ are linearly independent on $\{0,\dots,m-1\}$, $\dim\mathcal H=N$,
and $\langle G,H\rangle_m=\sum_{k=0}^{m-1}G(k)\overline{H(k)}$ is an inner product on $\mathcal H$. Let $u_1,\dots,u_N$ be an orthonormal
basis for it. Then $\sum_{k=0}^{m-1}\sum_i|u_i(k)|^2=N$, so there is $k_0\in\{0,\dots,m-1\}$ with $\sum_i|u_i(k_0)|^2\le N/m$. For
$G\in\mathcal H$, $G=\sum_i\langle G,u_i\rangle_mu_i$ and by Cauchy–Schwarz $|G(k_0)|^2\le\frac Nm\sum_{k=0}^{m-1}|G(k)|^2$. The space
$\mathcal H$ is shift-invariant ($z^{k-k_0}=z^{-k_0}z^k$), so we may apply this to $G(k)=H(k-k_0)$:
$|H(0)|^2=|G(k_0)|^2\le\frac Nm\sum_{l=-k_0}^{m-1-k_0}|H(l)|^2$, and $\{-k_0,\dots,m-1-k_0\}\subset\{-(m-1),\dots,m-1\}$. $\square$

### 4.4 Lemma 4 (a multiplier that vanishes at prescribed points and is large on a fixed proportion of the circle)

Let $Y\subset\mathbb C$ be finite, $d=|Y|\ge1$, and let $D$ be an integer with $D+1\ge4d$. Let $V=\{p\in\mathcal P_D:\ p(\eta)=0\ \forall\eta\in Y\}$
and $\Phi=P_V1$, the orthogonal projection of the constant $1$ onto $V$ in $(\mathcal P_D,\langle\cdot,\cdot\rangle)$. Then:
(a) $\Phi\in\mathcal P_D$ and $\Phi=0$ on $Y$;
(b) $\kappa:=\|\Phi\|^2=\int\Phi\,w$ and $\frac12\le\kappa\le1$;
(c) $\sup_{[-1,1]}|\Phi|\le\sqrt{2D+1}$;
(d) the set $A=\{\theta\in\mathbb T:\ \mathrm{Re}\,\Phi(\cos\theta)\ge\frac14\}$ has $\mu(A)\ge\frac18$; on $A$, $|\Phi(\cos\theta)|\ge\frac14$.

*Proof.* (a) by definition. For $\eta\in\mathbb C$ put $K_\eta(x)=1+2\sum_{k=1}^DT_k(x)\overline{T_k(\eta)}\in\mathcal P_D$. For $p=\sum_{k\le D}\hat p_kT_k$,
by orthogonality $\langle p,K_\eta\rangle=\hat p_0+2\sum_{k\ge1}\hat p_kT_k(\eta)\cdot\frac12=p(\eta)$. Hence $V$ is the orthogonal
complement in $\mathcal P_D$ of $W=\mathrm{span}\{K_\eta:\eta\in Y\}$, and $1=P_V1+P_W1$ with orthogonal summands.

(b) $\int\Phi w=\langle P_V1,1\rangle=\|P_V1\|^2=\kappa$, and $\kappa=1-\|P_W1\|^2\le1$. We show $\|P_W1\|^2\le\frac{2d}{D+1}\le\frac12$. As
$\|P_W1\|^2=\sup_{0\ne g\in W}|\langle1,g\rangle|^2/\|g\|^2$, take $g=\sum_\eta\alpha_\eta K_\eta$ and put
$H(k)=\sum_\eta\alpha_\eta\overline{T_{|k|}(\eta)}$ for $k\in\mathbb Z$. Then $g=H(0)+2\sum_{k=1}^DH(k)T_k$, so
$\|g\|^2=|H(0)|^2+2\sum_{k=1}^D|H(k)|^2=\sum_{|k|\le D}|H(k)|^2$, and $\langle1,g\rangle=\overline{\langle g,1\rangle}=\overline{\sum_\eta\alpha_\eta}$ has
modulus $|H(0)|$. Write each $\eta=\cosh u_\eta$ with some $u_\eta\in\mathbb C$ ($\cosh$ maps $\mathbb C$ onto $\mathbb C$). Then
$\overline{T_{|k|}(\eta)}=\overline{\cosh(ku_\eta)}=\frac12(e^{k\bar u_\eta}+e^{-k\bar u_\eta})$ for all $k\in\mathbb Z$, so $H$ lies in the span of
$k\mapsto z^k$, $z\in Z=\{e^{\pm\bar u_\eta}:\eta\in Y\}$, $|Z|\le2d\le D+1$. Lemma 3 with $m=D+1$ gives
$|H(0)|^2\le\frac{2d}{D+1}\sum_{|k|\le D}|H(k)|^2$, i.e. $|\langle1,g\rangle|^2\le\frac{2d}{D+1}\|g\|^2$.

(c) With $\Phi=\sum_{k\le D}\hat\Phi_kT_k$ and $|T_k|\le1$ on $[-1,1]$:
$|\Phi|\le|\hat\Phi_0|+\sum_{k\ge1}\sqrt2\cdot\frac{|\hat\Phi_k|}{\sqrt2}\le\sqrt{1+2D}\,\bigl(|\hat\Phi_0|^2+\frac12\sum_{k\ge1}|\hat\Phi_k|^2\bigr)^{1/2}=\sqrt{2D+1}\sqrt\kappa$.

(d) Let $\theta$ be uniform on $\mathbb T$ and $X=\Phi(\cos\theta)$. Then $\mathbb EX=\int\Phi w=\kappa$ and $\mathbb E|X|^2=\|\Phi\|^2=\kappa$. Since
$\mathrm{Re}X<\frac14$ off $A$: $\kappa=\mathbb E\,\mathrm{Re}X\le\frac14+\mathbb E[\mathrm{Re}X\,\mathbf 1_A]\le\frac14+(\kappa\,\mu(A))^{1/2}$. So
$\mu(A)\ge(\kappa-\frac14)^2/\kappa$. The function $t\mapsto(t-\frac14)^2/t$ has derivative $(t-\frac14)(t+\frac14)/t^2>0$ for $t>\frac14$, and
equals $\frac18$ at $t=\frac12$; as $\kappa\ge\frac12$, $\mu(A)\ge\frac18$. $\square$

### 4.5 Lemma 5 (Turán's lemma in $L^2$ on a set)

Let $q(\theta)=\sum_{k=1}^Nc_ke^{im_k\theta}$ ($N\ge1$ distinct integers $m_k$) and let $A\subset\mathbb T$ be measurable with $\mu(A)>0$. Then
$$\int_A|q|^2d\mu\ \ge\ \frac{\mu(A)^{2N-1}}{2N-1}\Bigl(\frac{\pi}{16e}\Bigr)^{2N-2}\sup_{\mathbb T}|q|^2 .$$
*Proof.* Let $\nu(y)=\mu\{|q|>y\}$ (decreasing, right-continuous) and $q^*(u)=\inf\{y\ge0:\nu(y)\le u\}$ for $u\in[0,1)$ (the decreasing
rearrangement). By right-continuity $\nu(q^*(u))\le u$, so $E_u=\{|q|\le q^*(u)\}$ has $\mu(E_u)\ge1-u$, and (E1) gives
$\sup|q|\le(\frac{16e}{\pi(1-u)})^{N-1}q^*(u)$. Since $|q|$ and $q^*$ are equimeasurable, the integral of $|q|^2$ over a set of measure
$\alpha=\mu(A)$ is at least the integral of $(q^*)^2$ over $[1-\alpha,1)$:
$\int_A|q|^2=\int_0^\infty\mu(A\cap\{|q|^2>t\})dt\ge\int_0^\infty(\nu(\sqrt t)-(1-\alpha))^+dt=\int_{1-\alpha}^1(q^*)^2$, because
$\{u:q^*(u)^2>t\}=[0,\nu(\sqrt t))$. Hence
$\int_A|q|^2\ge\sup|q|^2(\frac{\pi}{16e})^{2N-2}\int_{1-\mu(A)}^1(1-u)^{2N-2}du$, which is the claim. $\square$

*Remark.* The right side decreases when $N$ increases (the ratio of consecutive values is $\mu(A)^2\frac{2N-1}{2N+1}(\frac\pi{16e})^2<1$), so
the inequality holds with $N$ replaced by any upper bound for the number of non-zero coefficients.

### 4.6 Lemma 6 (the polynomial $R$)

Let $Y\subset\mathbb C$ be finite with $d=|Y|\le n$, $D=4n-1$, and let $\Phi$, $A$ be as in Lemma 4 (applicable since $D+1=4n\ge4d$). Put
$\Phi^\#(y)=\overline{\Phi(\bar y)}$ and $\Psi=\Phi\Phi^\#$. Then $\Psi$ is a polynomial with real coefficients, $\deg\Psi\le2D$,
$\Psi=0$ on $Y$, and $\Psi(y)=|\Phi(y)|^2\ge0$ for real $y$. Let $J\subset\{1,2,\dots\}$ be finite, $J_0=J\cup\{0\}$,
$\mathcal T_J=\mathrm{span}_{\mathbb R}\{T_k:k\in J_0\}$, and $[u,v]=\int_{-1}^1uv\,\Psi\,w$ for $u,v\in\mathcal T_J$. Then:
(a) $[\cdot,\cdot]$ is an inner product on $\mathcal T_J$, and there is a unique $S\in\mathcal T_J$ with $[S,p]=\int pw$ for all $p\in\mathcal T_J$;
(b) $R=\Psi S$ has $\deg R\le2D+\max J_0$, $R=0$ on $Y$, $\hat R_0=1$ and $\hat R_k=0$ for $k\in J$;
(c) $\int R^2w\le(2D+1)\Lambda_J$, where $\Lambda_J=[S,S]=\sup_{0\ne p\in\mathcal T_J}\frac{(\int pw)^2}{[p,p]}\le128\,(4|J|+1)\,\beta^{|J|}$, $\beta=(128e/\pi)^4$.

*Proof.* $\Psi$: $(\Phi\Phi^\#)^\#=\Phi^\#\Phi$, so the coefficients are real; for real $y$, $\Phi^\#(y)=\overline{\Phi(y)}$.
(a) $\Psi\ge0$ on $[-1,1]$ and $\Psi$ has finitely many zeros ($\Psi\not\equiv0$ since $\int\Psi w=\kappa>0$); so $[p,p]>0$ for real
$p\ne0$. $p\mapsto\int pw$ is linear on the finite-dimensional space $\mathcal T_J$; $S$ is its Riesz representer.
(b) Degrees add. $\Phi=0$ on $Y$. For $k\in J_0$, $T_k\in\mathcal T_J$, so $\int RT_kw=[S,T_k]=\int T_kw$, which is $1$ for $k=0$ and
$0$ for $k\ge1$. By §3, $\hat R_0=\int Rw=1$ and $\hat R_k=2\int RT_kw=0$ for $k\in J$.
(c) $R^2=\Psi\cdot\Psi S^2\le\sup_{[-1,1]}\Psi\cdot\Psi S^2\le(2D+1)\Psi S^2$ on $[-1,1]$ by Lemma 4(c), so
$\int R^2w\le(2D+1)[S,S]$. By Riesz, $[S,S]=\sup_p(\int pw)^2/[p,p]$. For $0\ne p\in\mathcal T_J$ let $q(\theta)=p(\cos\theta)$, a
trigonometric polynomial with at most $2|J|+1$ non-zero coefficients (frequencies $0$ and $\pm k$, $k\in J$). Then
$(\int pw)^2=(\int_{\mathbb T}q\,d\mu)^2\le\sup|q|^2$ and, by Lemma 4(d), $[p,p]=\int_{\mathbb T}q^2\,\Psi(\cos\theta)\,d\mu\ge\frac1{16}\int_Aq^2d\mu$.
Lemma 5 (with the Remark, $N\le2|J|+1$, $\mu(A)\ge\frac18$) gives
$\int_Aq^2d\mu\ge\frac{8^{-(4|J|+1)}}{4|J|+1}(\frac\pi{16e})^{4|J|}\sup|q|^2$. Hence $\Lambda_J\le16(4|J|+1)8^{4|J|+1}(\frac{16e}\pi)^{4|J|}=128(4|J|+1)\beta^{|J|}$. $\square$

### 4.7 Proof of Theorem 2

Let $K\ge8n$, $J\subset\{1,\dots,K-8n+2\}$, $\tau=1/K$, $Y=\{\cosh(\lambda_j\tau):1\le j\le n\}$ (distinct values), $d=|Y|\le n$, and let $R$ be
as in Lemma 6 for this $Y$ and $J$. Then $\deg R\le2D+\max J_0\le(8n-2)+(K-8n+2)=K$, so $R=\sum_{k=0}^K\hat R_kT_k$ satisfies (i)–(iii)
of Lemma 2. By Parseval (§3) and Lemma 6(c),
$$\sum_{k=1}^K|\hat R_k|\le\sqrt K\Bigl(\sum_{k\ge1}\hat R_k^2\Bigr)^{1/2}\le\sqrt K\,\bigl(2\textstyle\int R^2w\bigr)^{1/2}\le\sqrt{2K(8n-1)\cdot128(4|J|+1)\beta^{|J|}}\le46\sqrt{nK}\,(5\beta)^{|J|/2},$$
using $4|J|+1\le5^{|J|}$ and $\sqrt{2048}<46$. Lemma 2 gives Theorem 2 with $C_2=\sqrt{5\beta}$ ($\ge46$). $\square$

### 4.8 Proof of Theorem 1 and Corollary 1

Let $0<a\le\frac12$, $K=16n$, $M=\lceil aK\rceil$ and $J=\{1,\dots,M-1\}$ (empty if $M=1$). Then $M-1<aK\le8n$, so
$J\subset\{1,\dots,K-8n+2\}$, and $|J|\le16na$. For $k\in\{1,\dots,K\}\setminus J$ we have $M\le k\le K$, hence $a\le k/K\le1$ and
$\pm k/K\in E_a$. Theorem 2 gives $|f(0)|\le C_2\sqrt{16n^2}\,C_2^{16na}\max_{E_a}|f|=4C_2\,n\,e^{16na\log C_2}\max_{E_a}|f|$, and
$16\log C_2\le4C_2=:C_1$.

Corollary 1: for $0<a\le1$ let $g(x)=f((1+a)x)=\sum_jb_je^{(1+a)\lambda_jx}$ and $a'=\frac a{1+a}\le\frac12$. Then $g(0)=f(0)$ and
$\max_{E_{a'}}|g|=\max_{a\le|y|\le1+a}|f(y)|$; Theorem 1 for $g$ and $a'\le a$ gives the claim. $\square$

### 4.9 Proof of Corollary 3

Let $E\subset[-1+\eta,1-\eta]$ be measurable, $E_+=\{|x|:x\in E\}\subset[0,1-\eta]$, so $|E_+|\le|E|$ ($E_+$ is the union of
$E\cap[0,\infty)$ and of the reflection of $E\cap(-\infty,0]$). Let $K=\lceil16n/\eta\rceil$ (so $K\ge16n$ and $K\le17n/\eta$), and for
$v\in[1-\frac\eta2,1]$ let $J_v=\{1\le k\le K:\ kv/K\in E_+\}$.

*(i) Admissible holes.* If $k\in J_v$ then $kv/K\le1-\eta$, so $k\le\frac{(1-\eta)K}{v}\le\frac{1-\eta}{1-\eta/2}K\le(1-\frac\eta2)K\le K-8n$,
using $(1-\eta)\le(1-\frac\eta2)^2$ and $\eta K\ge16n$. So $J_v\subset\{1,\dots,K-8n+2\}$.

*(ii) Theorem 2 for $g(x)=f(vx)$.* $g$ is an exponential sum with exponents $v\lambda_j$, $g(0)=f(0)$ and $g(\pm k/K)=f(\pm kv/K)$. For
$k\in\{1..K\}\setminus J_v$ the points $\pm kv/K$ lie in $[-1,1]$ (as $v\le1$) and not in $E$ (otherwise $kv/K\in E_+$). Hence
$|f(0)|\le C_2\sqrt{nK}\,C_2^{|J_v|}\sup_{[-1,1]\setminus E}|f|$ for every $v\in[1-\frac\eta2,1]$.

*(iii) Choice of $v$.* Let $v$ be uniform on $[1-\frac\eta2,1]$. For each $k$, $kv/K$ is uniform on $I_k=[\frac{k(1-\eta/2)}K,\frac kK]$ (length
$\frac{k\eta}{2K}$), so $\mathbb P(k\in J_v)=\frac{2K}{k\eta}|E_+\cap I_k|$ (and $\le1$). With $k_0=\lceil1/\eta\rceil$ and Tonelli,
$$\mathbb E|J_v|\le(k_0-1)+\frac{2K}\eta\int_{E_+}\sum_{k\ge k_0}\frac{\mathbf 1_{I_k}(y)}k\,dy .$$
For $y>0$, $y\in I_k$ iff $Ky\le k\le\frac{Ky}{1-\eta/2}$; there are at most $Ky\frac{\eta/2}{1-\eta/2}+1\le Ky\eta+1$ such integers, each
$\ge\max(Ky,k_0)$ when also $k\ge k_0$. So the inner sum is $\le\frac{Ky\eta+1}{\max(Ky,k_0)}\le\eta+\frac1{k_0}\le2\eta$, and
$\mathbb E|J_v|\le\frac1\eta+4K|E|\le\frac{1+68n|E|}\eta$. Since $v\mapsto|J_v|=\sum_k\mathbf 1_{E_+}(kv/K)$ is measurable, some $v$ has
$|J_v|\le\frac{1+68n|E|}\eta$. With (ii) and $K\le17n/\eta$:
$|f(0)|\le\sqrt{17}\,C_2\frac n{\sqrt\eta}\exp\bigl(\frac{(1+68n|E|)\log C_2}\eta\bigr)\sup_{[-1,1]\setminus E}|f|$, and
$68\log C_2\le\sqrt{17}C_2=:C_3$. $\square$

### 4.10 Proof of Proposition 4

(a) Let $P(x)=T_m\bigl(\frac{2x^2-1-a^2}{1-a^2}\bigr)$, an even polynomial of degree $2m=n-1$. For $x\in E_a$, $x^2\in[a^2,1]$ and the argument
lies in $[-1,1]$, so $|P|\le1$ on $E_a$, while $|P(0)|=T_m(\frac{1+a^2}{1-a^2})$. For $\epsilon>0$ the functions
$x\mapsto((e^{i\epsilon x}-1)/(i\epsilon))^r$, $0\le r\le2m$, are exponential sums with frequencies in $\{0,\epsilon,\dots,2m\epsilon\}$ and tend
to $x^r$ uniformly on $[-1,1]$ as $\epsilon\to0$. Writing $P=\sum_rp_rx^r$, the sums $P_\epsilon=\sum_rp_r((e^{i\epsilon x}-1)/(i\epsilon))^r$
have $n$ frequencies and tend to $P$ uniformly on $[-1,1]$; for small $\epsilon$ the ratio is $\ge(1-\varepsilon)T_m(\frac{1+a^2}{1-a^2})$.
Finally $\frac{1+a^2}{1-a^2}=\cosh(2\,\mathrm{artanh}\,a)$, so $T_m(\cdot)=\cosh(2m\,\mathrm{artanh}\,a)\ge\frac12e^{2ma}=\frac12e^{(n-1)a}$.

(b) Let $\omega=\frac{2\pi}{1+a}$, $\beta=\cos\frac{2\pi a}{1+a}$ and $c(x)=T_m\bigl(\frac{2\cos(\omega x)+1-\beta}{1+\beta}\bigr)$; $c$ is a sum of
$n=2m+1$ exponentials with frequencies $\omega k$, $|k|\le m$. For $x\in[a,1]$, $\omega x\in[\frac{2\pi a}{1+a},2\pi-\frac{2\pi a}{1+a}]$, so
$\cos(\omega x)\in[-1,\beta]$ and the argument of $T_m$ lies in $[-1,1]$; $c$ is even, so $|c|\le1$ on $E_a$. At $0$ the argument is
$\frac{3-\beta}{1+\beta}=\frac{1+s^2}{1-s^2}$ with $s=\sin\frac{\pi a}{1+a}$, so $c(0)=\cosh(2m\,\mathrm{artanh}\,s)\ge\frac12e^{2ms}$. $\square$

## 5. How the result bears on the questions

* **Halász's question (lead L8).** G. Halász, *On the first and second main theorem in Turán's theory of power sums*, in: Studies in Pure
  Mathematics (to the memory of P. Turán), Birkhäuser, 1983, 259–269, proves $|f(0)|\le30n^2e^{6n\sqrt a}\max_{a\le x\le a+1}|f|$ for
  $\mathrm{Re}\lambda_j\ge0$, $0<a\le1$, and writes (p. 260, as quoted in `catalog/recheck/sweep2_E1.md`) that for estimates by
  $\max_{a\le|x|\le a+1}|f(x)|$ "nothing better than Theorem 1 is known whereas $\sqrt a$ can probably be replaced by $a$ in this case
  which, if true, would be sharp". Corollary 1 proves this, for arbitrary complex exponents, with the factor $C_1n$ in front; Proposition
  4 confirms that the exponent is sharp up to the constant. The lead L8 of the sweep asks for exactly
  $|f(0)|\le n^Ce^{Cna}\max_{a\le|x|\le1}|f|$ for real frequencies: Theorem 1. Its "dual form" (a polynomial with prescribed zeros on the
  circle and a two-sided spectral gap) is what Lemma 6 constructs, in the Chebyshev form.
* **N234** (Turán's lemma with exponent $B(|E|)n$). The question asks for $\sup_I|P|$, and the maximum may sit anywhere in $I$. Corollary 3,
  rescaled to a window $[t_*-r,t_*+r]\subset I$ around the maximum point $t_*$, gives a linear rate whenever $E$ avoids the outer part
  $\{(1-\eta)r\le|t-t_*|\le r\}$ of such a window: $\sup_I|P|\le\frac{Cn}{\sqrt\eta}e^{C(1+n|E|/r)/\eta}\sup_{I\setminus E}|P|$. For intervals
  $E$ around an interior maximum this improves the rate $\sqrt{|E|}$ (Halász, Zhang) to $|E|$. The general case of N234 stays open:
  in the proof, the top $8n$ points of the sampling lattice must avoid $E$, which a set of measure $\gg1/n$ spread over the whole window
  prevents.
* **N129** is about one-sided comparisons and the constant $A_\infty$; nothing is claimed.
* **Nazarov's remark (i)** (origin of N234): "I have no idea how to get the good estimate for arbitrary exponential polynomials and sets
  $E$ close to the whole interval $I$." Corollary 3 gives the good estimate for the value at the centre and sets $E$ that stay away
  from the ends.

**What stays open.** The sharp constant in the exponent (Proposition 4(b) shows it is at least $\pi$ per term in the regime $a\to0$,
$na\to\infty$, if measured as $\log(\text{ratio})/((n-1)a)$); the complex-exponent analogue of the Borwein–Erdélyi pointwise Remez
inequality for measurable sets that reach the ends; the general case of N234.

## 6. Literature and novelty

*Read.* Halász 1983 (abstract and the quotations in the sweep; the full text was not available); R. Zhang, *Optimal extrapolation bounds
for sparse Fourier sums*, arXiv:2607.10501v2 (one-sided, $e^{O(k\sqrt\delta)}$, sharp; the two-sided problem is not discussed); T. Erdélyi,
*Inequalities for exponential sums*, Sb. Math. 208 (2017), 433–464, arXiv:1602.02315 (survey of Turán, Remez and Nikolskii type
inequalities; Theorems 14.5 and 14.7 quoted below); Nazarov's 1993 paper (Theorem 1.4) and his preprint of the complete Turán lemma
(1995/2000). *Searched.* OpenAlex: works citing Halász 1983 (13; titles and abstracts checked: Totik's papers on polynomials with
prescribed zeros and small norm, Andrievskii–Blatt, Kós, Erdélyi, Denisov, Borichev–Kononova–Sodin — none treats the two-sided gap);
Semantic Scholar: works citing Borwein–Erdélyi 2000 (18; none extends their pointwise Remez inequality to complex exponents); arXiv API (9
queries on Turán/Remez/gap/two-sided/sparse Fourier, 0–1 hits each, nothing relevant); web searches on the two-sided inequality and on
interpolation across a central gap.

*Closest known results.*
1. P. Borwein, T. Erdélyi, *Pointwise Remez- and Nikolskii-type inequalities for exponential sums*, Math. Ann. 316 (2000), 39–60,
   DOI 10.1007/s002080050003, Theorem 1 (= Theorem 14.5 of Erdélyi's survey): for $f=a_0+\sum_{j\le n}a_je^{\lambda_jt}$ with **real**
   $a_j,\lambda_j$ and $m(\{x\in[-1,1]:|f(x)|\le1\})\ge2-s$, $s\in(0,\frac12]$: $|f(0)|\le\exp(c\,\min\{ns,(ns)^2\})$, and this is sharp. This
   answers Halász's two-sided question for real exponents (complex coefficients by taking real and imaginary parts), even with measurable
   exceptional sets anywhere in $[-1,1]$. Erdélyi stresses that "having real exponents ... is essential in the proofs using subtle
   Descartes system methods". **The sheet and the sweep do not mention this.**
2. P. Borwein, T. Erdélyi, Proc. Amer. Math. Soc. 134 (2006), 3243–3246 (Theorem 14.7 of the survey): Nikolskii inequality in the interior
   for shift-invariant spaces, complex exponents; the averaging idea of our Lemma 3.
3. Nazarov's complete Turán lemma (Oper. Theory Adv. Appl. 113 (2000), 239–246): the analogue on the circle with integer frequencies.

*Verdict.* Theorem 1, Corollary 1, Theorem 2, Corollary 3 for complex exponents (in particular for real frequencies): **NEW AS FAR AS WE
CAN TELL.** For real exponents they are known (Borwein–Erdélyi 2000, in a stronger form). Proposition 4: classical in substance
(Chebyshev polynomials; part (a) is the construction used by Borwein–Erdélyi for their lower bound, part (b) is an elementary variant).
Credit for the method: the even-part reduction and the Chebyshev structure of lattice samples are elementary; the multiplier of Lemma 4
uses the shift-invariance averaging of Borwein–Erdélyi; the Turán lemma on the circle is Nazarov's.

## 7. Sanity checks and numerics

* $n=1$: $|f(0)|=|b_1|$ and $|f(\pm x)|=|b_1|e^{\pm\mathrm{Re}\lambda_1x}$, so $\max_{E_a}|f|\ge|b_1|$: consistent.
* Scaling: replacing $\lambda_j$ by $s\lambda_j$ does not change the class, so only the ratio "gap/length" matters (used in Corollaries 1 and 3).
* No condition on $\mathrm{Re}\lambda_j$ is needed, unlike one-sided Turán inequalities, where a factor $e^{\max|\mathrm{Re}\lambda_j|}$ is necessary: a
  centre point is surrounded on both sides, and the even part $\sum b_j\cosh(\lambda_jx)$ only sees $\cosh$.
* The one-sided analogue fails, as it must: for one-sided data the lattice values are power sums $\sum b_jz_j^k$, the polynomial $R$ must
  have one-sided spectrum, and the positive weight $|\Phi|^2$ (Lemma 6) is not available; the exponent $n\sqrt a$ is then sharp.
* `code_A/construct_check.py` (real frequencies, the construction of Theorem 1) and `code_A/check_theorem2.py` (complex exponents, random
  holes $J$) build $\Phi$, $S$, $R$ in 50–60 digit arithmetic and check: $\|\Phi\|^2\in[0.82,0.93]$ ($\ge\frac12$ as proved),
  $\hat R_0=1$, $\hat R_k=0$ on $J$ and $R=0$ on $Y$ up to $10^{-48}$, the identity of Lemma 2 up to $10^{-48}$, and $\deg R\le K$. For the
  gap $J=\{1,\dots,M-1\}$ at fixed $na=1$ and $n=5,10,20,40$ the cost $\sum|\hat R_k|$ is $614,1965,4227,7709$ (arithmetic progressions) —
  growth like $n$ at fixed $na$, as Theorem 1 predicts; at fixed $n=10$ and $na=0.5,1,2$ the logarithm of the cost grows linearly in $na$.
  These runs are evidence only and are not used in the proofs.

## 8. Steps an auditor should attack hardest

1. Lemma 4(b): that $W$ is spanned by the kernels $K_\eta$ for complex $\eta$ (with the conjugations), that $|\langle1,g\rangle|=|H(0)|$ and
   $\|g\|^2=\sum_{|k|\le D}|H(k)|^2$, and that $H$ lies in a shift-invariant space of dimension $\le2d$ (also when $\eta=\pm1$, where the two
   exponentials coincide).
2. Lemma 3: injectivity on $m\ge N$ consecutive integers and the shift.
3. Lemma 6(b): the representer identity is used only for $p=T_k$ with $k\in J_0$, which belong to $\mathcal T_J$ by definition; nothing
   is claimed about $\hat R_k$ for $k\notin J_0$ (those coefficients enter only through $\sum|\hat R_k|$). The bound $\sup\Psi\le2D+1$.
4. The degree count $\deg R\le K$ in §4.7 and the condition $J\subset\{1,\dots,K-8n+2\}$.
5. Lemma 5: the rearrangement inequality and the use of Nazarov's Theorem 1.4 for level sets.
6. Corollary 3: the averaging over $v$ (the bound $Ky\eta+1$ for the number of $k$, the role of $k_0$), and that holes stay below $K-8n$.
7. Lemma 2 for complex exponents: $T_k(\cosh u)=\cosh(ku)$.

## 9. Second reading (hostile referee), 00:10 PT, 22 December

Checked again: the conjugations in $K_\eta$ and $H$; $\cosh$ is onto $\mathbb C$, so $u_\eta$ exists; Lemma 4(d) uses $\mathbb E|X|^2=\kappa$ (not
only $\le1$); in Lemma 6(c) the factor $\sup\Psi=\sup|\Phi|^2\le(2D+1)\kappa\le2D+1$; in §4.8, $M-1<aK$ gives $|J|\le16na$ also when $aK$ is an
integer; in §4.9 the lattice points $\pm kv/K$ with $k\notin J_v$ are in $[-1,1]\setminus E$. No change of the claims was needed.

## 10. Proposed sheet text (LaTeX), for the sheet N234 (and a cross-reference on N129)

```latex
\item[(vi)] \emph{A gap in the middle (Halász's question of 1983).} Let $f(x)=\sum_{j=1}^nb_je^{\lambda_jx}$ with arbitrary complex $b_j$ and
$\lambda_j$. Then $|f(0)|\le Cn\,e^{Cna}\max_{a\le|x|\le1}|f(x)|$ for $0<a\le\frac12$, with an absolute constant $C$; the exponent is sharp up to
the constant (Chebyshev polynomials). This answers the question of Halász \cite{Hal83}, p.~260, whether $\sqrt a$ can be replaced by $a$
when $f(0)$ is compared with values on both sides. For real exponents this was known (Borwein--Erd\'elyi \cite{BE00}, even with
measurable exceptional sets), by Descartes-system methods that need real exponents. The same proof gives, for measurable
$E\subset[-1+\eta,1-\eta]$, $|f(0)|\le\frac{Cn}{\sqrt\eta}e^{C(1+n|E|)/\eta}\sup_{[-1,1]\setminus E}|f|$: a linear rate $B(x)\asymp x$ in the
present problem whenever the maximum of $|P|$ is the centre of a window whose outer part avoids $E$.
\emph{Proof in brief.} The even part $c(x)=\frac12(f(x)+f(-x))=\sum_jb_j\cosh(\lambda_jx)$ has the same value at $0$, and its values on
a lattice $k\tau$ are Chebyshev polynomials: $c(k\tau)=\sum_jb_jT_k(\eta_j)$, $\eta_j=\cosh(\lambda_j\tau)$. So it suffices to find a
polynomial $R=\sum_k\hat R_kT_k$ that vanishes at the $\eta_j$, has $\hat R_0=1$, no coefficients with $1\le k<M\asymp na$, and
$\sum|\hat R_k|\le Cne^{Cna}$. Take $R=|\Phi|^2S$, where $\Phi$ is the projection of $1$ onto the polynomials of degree $<4n$ that vanish at the
$\eta_j$ (a Borwein--Erd\'elyi averaging over shifts shows $\int\Phi\,w\ge\frac12$, $w$ the Chebyshev weight, so $|\Phi|\ge\frac14$ on one
eighth of the circle), and $S$ of degree $<M$ is the representer of $p\mapsto\int pw$ for the weight $|\Phi|^2w$; Nazarov's Tur\'an lemma
on the circle bounds its norm by $C^M$.
\emph{Still open:} the general case of the problem (sets $E$ that reach the ends of every window around the maximum point).
\bibitem{Hal83} G.~Hal\'asz, \emph{On the first and second main theorem in Tur\'an's theory of power sums}, in: Studies in Pure Mathematics.
To the Memory of Paul Tur\'an, Birkh\"auser, Basel, 1983, 259--269, DOI 10.1007/978-3-0348-5438-2\_24.
\bibitem{BE00} P.~Borwein, T.~Erd\'elyi, \emph{Pointwise Remez- and Nikolskii-type inequalities for exponential sums}, Math.\ Ann.\ \textbf{316}
(2000), 39--60, DOI 10.1007/s002080050003.
\bibitem{BE06} P.~Borwein, T.~Erd\'elyi, \emph{Nikolskii-type inequalities for shift invariant function spaces}, Proc.\ Amer.\ Math.\ Soc.\
\textbf{134} (2006), 3243--3246.
```

## 11. Errata after the audit (added by the recorder, 01:40 PT, 22 December 2026)

Sections 1–10 are unchanged (md5 of the audited text 4553209bc16b85808a5c841e6dcafdf5). Required by `audit_hostile_A.md` (F1–F5) and by `blind_reconstruction_A.md` (E6). No proof changes.

- **E1 (F1; §5, §6, §7).** The footnote on p. 260 of Halász (1983) was not quoted: "For this case of two intervals it was only shown by the author that Turán type inequalities hold without any condition on λ_j. This will appear in [2]" ([2] is Turán's book of 1984). So it was known that no condition on the exponents is needed. A theorem of Halász quoted in the Encyclopedia of Mathematics ("Turán theory", item F) gives |f(0)| ≤ (8e(a+1))^n max_{a≤|x|≤a+1}|f|; Nazarov 1993, Proposition 4.4, is of the same kind. New is the exponent na, not the absence of conditions (§7, second item).
- **E2 (F2; title, status line, §5, §10).** The source states an expectation ("can probably be replaced"), not a question. Read "expected by" for "asked for by" and "confirms" for "answers".
- **E3 (F3; §6, item 1).** Borwein–Erdélyi 2000 is Theorem 2.1 there, has the bound exp(c·ns), and concerns sums with real coefficients and a constant term. The form with min{ns,(ns)²} is in Erdélyi's later survey (arXiv:1602.02315v1, Theorem 14.5).
- **E4 (F4; §5, §10).** "A linear rate whenever the maximum of |P| is the centre of a window whose outer part avoids E" is not precise, because the constant depends on the radius of the window and on the width of its free part. The correct statement is Corollary K in `AUDIT.md`.
- **E5 (F5; §6).** For na ≤ 1/8 Theorem 1, with √n in place of n, follows from Borwein–Erdélyi 2006.
- **E6 (Proposition 4).** f ≢ 0 and 0 < ε < 1 are needed in (a). The function in (b) satisfies more: f(0) ≥ ½exp(π(n−1)a/(1+a)).
- **E7 (O1, optional).** By uniform limits on [−1,1] all results hold for exponential polynomials Σ P_j(x)e^{λ_jx} with Σ(deg P_j + 1) ≤ n.
- The text proposed in §10 is replaced by item (vii) of the sheet N234.
