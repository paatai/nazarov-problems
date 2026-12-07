# Blind reconstruction (level 1) — N006 / green-potential, claims G1–G5

Curated by Paata Ivanisvili. Role: blind reconstructor, level 1 (hypotheses and claimed conclusions only).
Sources read: `targets/ROLES.md`; `NOTE.md` §§1–3 only; `problems/N006-*/problem.tex`; NTV source TeX §8
(`data/src/P011/main.tex`). Not read: `constructor_A.md`, `code_A/`, `NOTE.md` §§4–6, any audit file.

Status: work in progress (skeleton; sections are filled in below as they are completed).

## 0. Conventions and tools

* $m$ = normalised arc length on $\mathbb T$, $dA$ = area measure, $D_r=\{|z|<r\}$. For $u\in L^1(\mathbb T)$ (or a finite
  measure), $u(z)=P[u](z)=\int P_z u\,dm$, $P_z(t)=\frac{1-|z|^2}{|t-z|^2}$. For real harmonic $u$: $u'=\partial_z u$,
  $|\nabla u|=2|u'|$. Weights $w,v\ge0$ are integrable and not a.e. $0$, so $w(z),v(z)>0$ on $\mathbb D$.
* $G(z,\zeta)=\log\bigl|\frac{1-\bar z\zeta}{z-\zeta}\bigr|$; with this normalisation $\Delta G(\mu)=-2\pi\mu$.
* $H=i(I-2P_+)$ (NTV's operator; $H$ is unitary on $L^2(m)$). $\tilde H$ = conjugate function ($\tilde H1=0$), so
  $H=\tilde H-iR$, $Rf=\hat f(0)$.
* **Meaning of boundedness.** If $f\in L^2(w^{-1})$ then $f=\varphi w$ with $\varphi\in L^2(w)$ and
  $\|f\|_{L^1}\le\|\varphi\|_{L^2(w)}\|w\|_1^{1/2}$, so $Hf$ is defined a.e. (conjugate function of an $L^1$ function).
  "$H:L^2(w^{-1})\to L^2(v)$ bounded with norm $\le A$" means $\int|Hf|^2v\,dm\le A^2\int|f|^2w^{-1}dm$ for all
  $f\in L^2(w^{-1})$. If the inequality holds on a dense subclass (e.g. $\{pw: p$ trigonometric polynomial$\}$, dense because
  trigonometric polynomials are dense in $L^2(w\,dm)$), it holds for all $f$: $f_n\to f$ in $L^2(w^{-1})$ implies $f_n\to f$
  in $L^1$, hence $Hf_n\to Hf$ in measure (Kolmogorov), and Fatou along an a.e. subsequence gives the inequality.
  The same remark applies to every identity below that is first proved for $f\in L^2(m)$ and then extended to $f\in L^1$.
* $\|H_0\|_{L^2(w^{-1})\to L^2(v)}=\sup\{|(H_0f,g)|:\|f\|_{L^2(w^{-1})}\le1,\ \|g\|_{L^2(v^{-1})}\le1\}$ (duality of
  $L^2(v)$ and $L^2(v^{-1})$ under $\int Fg\,dm$). Since the kernel is positive, $|(H_0f,g)|\le(H_0|f|,|g|)$ and
  $|f(z)|\le P[|f|](z)$, so it suffices to treat $f,g\ge0$.

**(T1) Riesz-type inequality.** If $s\in C^2(\mathbb D)$, $s\ge0$, $\Delta s\le0$, then
$G\bigl(\tfrac{-\Delta s}{2\pi}\bigr)(z)\le s(z)$ for all $z\in\mathbb D$.
*Proof.* For $|z|<r<1$, Green's representation on $D_r$ gives
$s(z)=\int_{\mathbb T}P_{z/r}(t)s(rt)\,dm(t)+\frac1{2\pi}\int_{D_r}G_r(z,\zeta)(-\Delta s)\,dA$, with
$G_r(z,\zeta)=G(z/r,\zeta/r)$. The first term is $\ge0$. For fixed $z,\zeta$, $r\mapsto G_r(z,\zeta)\mathbf 1_{D_r}(\zeta)$ is
nondecreasing (for $r<r'$, $G_{r'}-G_r$ is harmonic in $\zeta\in D_r$ and $\ge0$ on $\partial D_r$) and tends to $G(z,\zeta)$.
Monotone convergence gives the claim. (Check of the normalisation: $u=|\zeta|^2-r^2$, $z=0$: $-r^2=-\frac1{2\pi}\int_{D_r}4\log\frac r{|\zeta|}dA$.) $\square$

The special case $z=0$ reads $\frac1{2\pi}\int_{\mathbb D}\log\frac1{|\zeta|}(-\Delta s)\,dA\le s(0)$.

**(T2) Laplacians.** For real harmonic $x$ and $W\in C^2$, $W>0$:
$\Delta(x^2/W)=\frac2W\bigl|\nabla x-\frac xW\nabla W\bigr|^2-\frac{x^2}{W^2}\Delta W$.
For real harmonic $u_1,\dots,u_k$ and $B\in C^2$: $\Delta[B(u)]=d^2B(u)[\partial_xu,\partial_xu]+d^2B(u)[\partial_yu,\partial_yu]$.
In particular, for positive harmonic $u$: $\Delta(u^2)=2|\nabla u|^2$, $\Delta(1/u)=2|\nabla u|^2/u^3$,
$\Delta\log u=-|\nabla u|^2/u^2$. (Direct computation.)

**(T3) Weighted embedding from a supersolution.** Let $w\in L^1$, $w\ge0$, $\rho\ge0$ a function on $\mathbb D$, and suppose
there is $W\in C^2(\mathbb D)$ with $w\le W\le\Lambda w$ and $-\Delta W\ge c\,|w'|^2\rho$ ($c>0$). Then for every real
$f\in L^2(w^{-1})$
$$\int_{\mathbb D}\log\tfrac1{|z|}\,f(z)^2\,\frac{|w'(z)|^2}{w(z)^2}\,\rho(z)\,dA(z)\le\frac{2\pi\Lambda^2}{c}\,\|f\|^2_{L^2(w^{-1})}.$$
*Proof.* Let $X=P[f^2/w]$ (so $X(0)=\|f\|^2_{L^2(w^{-1})}$), $x=f(z)$, $p=X-x^2/W$. By Cauchy–Schwarz,
$x^2\le X\,w\le XW$, so $p\ge0$; $p(0)\le X(0)$. By (T2), $-\Delta p=\frac2W|\nabla x-\frac xW\nabla W|^2+\frac{x^2}{W^2}(-\Delta W)
\ge\frac{c}{\Lambda^2}\frac{x^2|w'|^2\rho}{w^2}\ge0$. Apply (T1) at $z=0$. $\square$

## G1

**Claim.** If $H:L^2(w^{-1})\to L^2(v)$ is bounded, then $w(z)v(z)\le\|H\|^2$ for all $z\in\mathbb D$.

**Proof.** Fix $z\in\mathbb D$; $b_z(t)=\frac{t-z}{1-\bar zt}$, $K_z(t)=\frac1{1-\bar zt}$, $k_z(t)=tK_z(t)$; on $\mathbb T$,
$|K_z|^2=|k_z|^2=P_z/(1-|z|^2)$.

*Step 1 (commutator).* For $f\in L^1(\mathbb T)$:
$H(b_zf)-b_zHf=-2i(1-|z|^2)\,K_z\int f\,k_z\,dm$ a.e.
For $f\in L^2$: $[H,b_z]=-2i[P_+,b_z]$ and $[P_+,b_z]f=P_+(b_zP_-f)$ because $b_zP_+f\in H^2$. Write
$b_z=\sum_{j\ge0}\beta_jt^j$, $\beta_0=-z$, $\beta_j=(1-|z|^2)\bar z^{\,j-1}$ ($j\ge1$). For $h=\sum_{m\ge1}h_{-m}t^{-m}$ and
$n\ge0$: $\widehat{b_zh}(n)=\sum_{m\ge1}\beta_{n+m}h_{-m}=(1-|z|^2)\bar z^{\,n}\sum_{m\ge1}\bar z^{\,m-1}h_{-m}
=(1-|z|^2)\bar z^{\,n}\int h\,k_z\,dm$. Hence $P_+(b_zP_-f)=(1-|z|^2)K_z\int (P_-f)k_z\,dm=(1-|z|^2)K_z\int fk_z\,dm$
($k_z$ has only frequencies $\ge1$, so $\int (P_+f)k_z\,dm=0$). Extension to $L^1$: §0 (approximation, convergence in measure;
the right side is continuous in $L^1$).

*Step 2 (test function).* Let $f=\overline{k_z}\,w$. Then $\|f\|^2_{L^2(w^{-1})}=\int|k_z|^2w\,dm=\frac{w(z)}{1-|z|^2}$ and
$\|b_zf\|=\|f\|$. By Step 1, $[H,b_z]f=-2i(1-|z|^2)K_z\frac{w(z)}{1-|z|^2}=-2iw(z)K_z$, whose $L^2(v)$ norm is
$2w(z)\bigl(\frac{v(z)}{1-|z|^2}\bigr)^{1/2}$. Since $|b_z|=1$,
$\|[H,b_z]f\|_{L^2(v)}\le\|H(b_zf)\|_{L^2(v)}+\|Hf\|_{L^2(v)}\le2\|H\|\,\|f\|=2\|H\|\bigl(\frac{w(z)}{1-|z|^2}\bigr)^{1/2}$.
Dividing by $2(w(z)/(1-|z|^2))^{1/2}>0$: $\sqrt{w(z)v(z)}\le\|H\|$. $\square$

**Remark (which $H$).** The constant 1 is for NTV's $H$. For the conjugate function $\tilde H$ one still gets (8.1)
qualitatively, since $\|R\|_{L^2(w^{-1})\to L^2(v)}=\sqrt{w(0)v(0)}$ and $\|H\|\le\|\tilde H\|+\sqrt{w(0)v(0)}$; but no bound
$\sup wv\le C\|\tilde H\|^2$ holds: for $w=\chi_I/m(I)$, $v=\chi_{-I}/m(I)$, $I$ the arc $|\theta|\le\delta$, one has
$|\cot\frac{\theta-s}2|\le\tan\delta$ for $\theta\in-I$, $s\in I$, so $\|\tilde H\|\le\tan\delta\to0$ while $w(0)v(0)=1$.

**Verdict G1: VALID (level 1), with constant 1 for NTV's $H$.**

## G2
(in progress)

## G3
(in progress)

## G4
(in progress)

## G5

**Claim.** If $w,v\in L^\infty$, then $\|H_0\|_{L^2(w^{-1})\to L^2(v)}\le\pi\sqrt{\|w\|_\infty\|v\|_\infty}$.

**Proof.** Let $a=\|w\|_\infty$ and, for $\kappa>0$, $W=w+\kappa\,(P[w^2]-w(z)^2)$. By Cauchy–Schwarz $w(z)^2\le P[w^2]$, and
$P[w^2]\le a\,w(z)$; so $w\le W\le(1+\kappa a)w$. By (T2), $-\Delta W=\kappa\Delta(w^2)=2\kappa|\nabla w|^2=8\kappa|w'|^2$.
(T3) with $\rho\equiv1$, $c=8\kappa$, $\Lambda=1+\kappa a$ gives
$\int\log\frac1{|z|}f(z)^2\frac{|w'|^2}{w^2}dA\le\frac{\pi(1+\kappa a)^2}{4\kappa}\|f\|^2_{L^2(w^{-1})}$; with $\kappa=1/a$ the
constant is $\pi a$. The same for $v$, $g\in L^2(v^{-1})$. Since $1-|z|\le\log\frac1{|z|}$, Cauchy–Schwarz gives for $f,g\ge0$
$$(H_0f,g)\le\Bigl(\int f^2\tfrac{|w'|^2}{w^2}\log\tfrac1{|z|}\Bigr)^{1/2}\Bigl(\int g^2\tfrac{|v'|^2}{v^2}\log\tfrac1{|z|}\Bigr)^{1/2}
\le\pi\sqrt{\|w\|_\infty\|v\|_\infty}\,\|f\|_{L^2(w^{-1})}\|g\|_{L^2(v^{-1})}.\ \square$$
(Sanity check: $w=v=1+\varepsilon\cos\theta$ gives $(H_01,1)\approx\frac{\varepsilon^2}4\int(1-|z|)dA=\frac{\pi\varepsilon^2}{12}\le\pi$.)

The same supersolution shows that bounded weights satisfy (8.2) and (8.3): $G(|v'|^2w)\le aG(|v'|^2)\le\frac{\pi a}4P[v^2]\le
\frac\pi4\|w\|_\infty\|v\|_\infty\,v$ (by (T1) applied to $s=P[v^2]-v^2$). So any counterexample in G3/G4 needs unbounded weights.

**Verdict G5: VALID (level 1), with $C=\pi$.**

## G2 (proof)

Let $v\in A_2$ (arcs of $\mathbb T$), $w=1/v$ on $\mathbb T$.

*Step 0: (8.1).* By Hunt–Muckenhoupt–Wheeden (Trans. AMS 176 (1973); the periodic case is treated there), $\tilde H$ is bounded
on $L^2(v)$. As $\|R\|_{L^2(v)\to L^2(v)}=(\int v^{-1}\int v)^{1/2}<\infty$, $H$ is bounded from $L^2(w^{-1})=L^2(v)$ to $L^2(v)$,
and G1 gives $K:=\sup_{\mathbb D}v(z)w(z)\le\|H\|^2<\infty$. By Cauchy–Schwarz, $v(z)w(z)=P[v]P[1/v]\ge1$. So
$1\le vw\le K$ on $\mathbb D$, which is all that is used below.

*Step 1: a Bellman function.* $B(x,y)=x-x^{-1}y^{-2}$ on $\{x,y>0\}$. Direct computation:
$-d^2B[(h,k)]=x^{-3}y^{-2}\bigl[2h^2+4\tfrac xy hk+6\tfrac{x^2}{y^2}k^2\bigr]\ge\tfrac43\,(xy)^{-2}\,\tfrac{h^2}x$
(minimise over $u=xk/y$: $2h^2+4hu+6u^2\ge\frac43h^2$). On $1\le xy\le K$: $0\le B\le x$ and
$-d^2B[(h,k)]\ge\frac4{3K^2}\frac{h^2}x$. By (T2), $s=B(v,w)$ is $C^\infty$, $0\le s\le v$, $-\Delta s\ge\frac4{3K^2}\frac{|\nabla v|^2}v$,
and (T1) gives
$$G\bigl(|v'|^2/v\bigr)\le\tfrac{3\pi}8K^2\,v,\qquad\text{and symmetrically}\quad G\bigl(|w'|^2/w\bigr)\le\tfrac{3\pi}8K^2\,w .$$
(Check of the Hessian: $B_{xx}=-2x^{-3}y^{-2}$, $B_{xy}=-2x^{-2}y^{-3}$, $B_{yy}=-6x^{-1}y^{-4}$.)

*Step 2: (8.2), (8.3).* Since $w\le K/v$: $G(|v'|^2w)\le K\,G(|v'|^2/v)\le\frac{3\pi}8K^3v$. Symmetrically
$G(|w'|^2v)\le\frac{3\pi}8K^3w$.

*Step 3: (8.4).* $W:=w+B(w,v)=2w-w^{-1}v^{-2}$ satisfies $w\le W\le2w$ and
$-\Delta W\ge\frac{16}{3K^2}\frac{|w'|^2}{w}\ge\frac{16}{3K^3}|w'|^2v$. (T3) with $\rho=v$:
$\int\log\frac1{|z|}f^2\frac{v|w'|^2}{w^2}\le\frac{3\pi K^3}2\|f\|^2_{L^2(w^{-1})}$; symmetrically for $g$. For $f,g\ge0$, write
$fg\frac{|w'|}w\frac{|v'|}v=\bigl[fv^{1/2}\frac{|w'|}w\bigr]\bigl[gw^{1/2}\frac{|v'|}v\bigr](vw)^{-1/2}$ and use $vw\ge1$,
$1-|z|\le\log\frac1{|z|}$ and Cauchy–Schwarz: $(H_0f,g)\le\frac{3\pi K^3}2\|f\|\,\|g\|$.

*Step 4: Theorem 8.3 conditions.* Two more potentials (both by (T1)):
(a) $s=\log w(z)-P[\log w](z)\ge0$ (Jensen; $|\log w|\le w+v\in L^1$), $\Delta s=-4|w'|^2/w^2$, and
$s\le\log\bigl(w(z)P[1/w](z)\bigr)=\log(wv)\le\log K$ (Jensen: $P[\log\frac1w]\le\log P[\frac1w]$). Hence
$G(|w'|^2/w^2)\le\frac\pi2\log K$; likewise $G(|v'|^2/v^2)\le\frac\pi2\log K$.
(b) $s=w(z)-1/v(z)\ge0$, $-\Delta s=\Delta(1/v)=8|v'|^2/v^3$, so $G(|v'|^2/v^3)\le\frac\pi4w$; likewise $G(|w'|^2/w^3)\le\frac\pi4 v$.
Now $|w'v'|=wv\frac{|w'|}w\frac{|v'|}v\le\frac K2\bigl(\frac{|w'|^2}{w^2}+\frac{|v'|^2}{v^2}\bigr)$, so
$\mathcal K:=G(|w'v'|)\le\frac\pi2K\log K$. Next $Kw\frac{|w'v'|}{wv}$ in NTV's notation is $\mathcal K\frac{|w'||v'|}v$ and
$\frac{|w'||v'|}v=w\frac{|w'|}w\frac{|v'|}v\le\frac12\bigl(\frac{|w'|^2}w+w\frac{|v'|^2}{v^2}\bigr)\le\frac12\bigl(\frac{|w'|^2}w+K\frac{|v'|^2}{v^3}\bigr)$.
Therefore $M\le\|\mathcal K\|_\infty\cdot\frac12\bigl(\frac{3\pi}8K^2+\frac{\pi}4K\bigr)w\le\frac{\pi^2}{32}K^2(3K+2)\log K\cdot w$,
and symmetrically $N\le\frac{\pi^2}{32}K^2(3K+2)\log K\cdot v$.

**Verdict G2: VALID (level 1).** All constants depend only on $K=\sup_{\mathbb D}vw\le\|H\|^2_{L^2(v)\to L^2(v)}$. In fact the
proof shows more: every pair of positive harmonic functions with $1\le vw\le K$ on $\mathbb D$ satisfies (8.2)–(8.6), and
(8.2)+(8.3)+$\inf_{\mathbb D}vw>0$ imply (8.4) (by the argument of Step 3, with (T3) applied to $W=w+G(|w'|^2v)$, which is $C^\infty$
with $\Delta W=-2\pi|w'|^2v$ because the density is smooth in $\mathbb D$).
