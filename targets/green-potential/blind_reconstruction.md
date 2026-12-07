# Blind reconstruction (level 1) — N006 / green-potential, claims G1–G5

Curated by Paata Ivanisvili. Role: blind reconstructor, level 1 (hypotheses and claimed conclusions only).
Sources read: `targets/ROLES.md`; `NOTE.md` §§1–3 only; `problems/N006-*/problem.tex`; NTV source TeX §8
(`data/src/P011/main.tex`); for G4 the published LSUT paper (arXiv:1001.4043, construction and verification of the example,
fetched from arXiv). Not read: `constructor_A.md`, `code_A/`, `NOTE.md` §§4–6, any audit file.

Status: complete, level 1. Verdicts:

| claim | verdict | key idea |
|---|---|---|
| G1 | VALID | $[H,b_z]$ is rank one; test $f=\bar k_zw$; constant 1 for NTV's $H$ |
| G2 | VALID | HMW + G1 give $1\le vw\le K$; Bellman $x-x^{-1}y^{-2}$; Jensen-type potentials |
| G3 | VALID (existence, lower bounds $\gtrsim\log\frac1\delta$); upper bounds not checked | $(1-t)Hf=H((1-t)f)-2i\hat f(-1)$; $\int m(r)^2\frac{dr}r=\infty$ |
| G4 | VALID [conditional on the published certification of the LSUT pair] | smooth and glue LSUT's Cantor pair; Lemma 4.1 gives $\|H_0\|^2\gtrsim N$ |
| G5 | VALID, $C=\pi$ | supersolution $W=w+\kappa(P[w^2]-w^2)$ in (T3) |

LSUT source TeX (arXiv:1001.4043) was downloaded to `/tmp` for reading only; no code was written.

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
See "G2 (proof)" after G5 (written last because it uses (T3) as in G5).

## G3

**Two lemmas.**

*Lemma 3.1 (certificate for $v_*=|1-t|^2/4=\sin^2\frac\theta2$).* If $w\in L^1$, $w\ge0$ and $\Lambda:=\operatorname{ess\,sup}|1-t|^2w(t)<\infty$,
then $\|H(\varphi w)\|_{L^2(v_*)}\le\frac12\bigl(\Lambda^{1/2}+2\|w\|_1^{1/2}\bigr)\|\varphi\|_{L^2(w)}$.
*Proof.* $[P_+,t]f=P_+(tf)-tP_+f=\hat f(-1)$, so $[H,t]f=-2i\hat f(-1)$ and $(1-t)Hf=H((1-t)f)-2i\hat f(-1)$ (first for
$f\in L^2$, then for $f\in L^1$ as in §0). For $f=\varphi w$: $\|(1-t)f\|_2^2\le\Lambda\|\varphi\|^2_{L^2(w)}$, $H$ is unitary on
$L^2$, $|\hat f(-1)|\le\|f\|_1\le\|w\|_1^{1/2}\|\varphi\|_{L^2(w)}$, and $\|Hf\|_{L^2(v_*)}=\frac12\|(1-t)Hf\|_2$. $\square$

*Lemma 3.2 (monotonicity).* If $H:L^2(W^{-1})\to L^2(V)$ has norm $A$ and $0\le w\le W$, $0\le v\le V$, then
$H:L^2(w^{-1})\to L^2(v)$ has norm $\le A$. *Proof.* $\|H(\varphi w)\|_{L^2(v)}\le\|H(\frac{\varphi w}W\,W)\|_{L^2(V)}\le
A(\int\varphi^2w^2/W)^{1/2}\le A\|\varphi\|_{L^2(w)}$. $\square$

**The pair (single pair, $w,v>0$ off one point).** Let $\nu$ be the probability measure on $[0,1)$ with
$\nu([1-r,1))=m(r):=(\log\frac er)^{-1/2}$ for $0<r\le1$, $P_\rho(t)=\frac{1-\rho^2}{|1-\rho t|^2}$, and
$$w_0=\int_{[0,1)}P_\rho\,d\nu(\rho),\qquad w=w_0+\tfrac{|1+t|^2}4,\qquad v=\tfrac{|1-t|^2}4=\sin^2\tfrac\theta2 .$$
Facts: $\|w_0\|_1=1$ (Tonelli); $w_0>0$; since $|1-\rho t|^2\ge\rho|1-t|^2$, $P_\rho\le4/|1-t|^2$ for $\rho\ge\frac12$ and
$P_\rho\le3$ for $\rho<\frac12$, so $|1-t|^2w_0\le16$ and $\Lambda\le20$. Poisson extensions:
$w_0(z)=\int u_\rho(z)\,d\nu$, $u_\rho(z)=\frac{1-\rho^2|z|^2}{|1-\rho z|^2}=P(\rho z,1)$, $w_0'(z)=\int\rho(1-\rho z)^{-2}d\nu$
(dominated convergence on compacts); $v(z)=\frac{1-\operatorname{Re}z}2$, $v'=-\frac14$; $(\frac{|1+t|^2}4)(z)=\frac{1+\operatorname{Re}z}2$,
derivative $\frac14$. By Lemma 3.1, **$H:L^2(w^{-1})\to L^2(v)$ is bounded** (norm $\le\frac12(\sqrt{20}+2\sqrt{3/2})$).
$w,v$ are integrable and positive on $\mathbb T\setminus\{1\}$.

**Sector estimates.** $S=\{\zeta=1-re^{i\alpha}:0<r\le\frac12,\ |\alpha|\le\frac\pi6\}\subset\mathbb D$. For $\zeta\in S$:
(a) $1-|\zeta|^2=2r\cos\alpha-r^2\ge r$, so $1-|\zeta|\ge r/2$ and $P(\zeta,1):=\frac{1-|\zeta|^2}{|1-\zeta|^2}\ge\frac1r$;
(b) $\frac{\sqrt3}4r\le v(\zeta)=\frac{r\cos\alpha}2\le\frac r2$;
(c) $|w'(\zeta)|\ge m(r)/(16r^2)$: $1-\rho\zeta=(1-\rho)+\rho re^{i\alpha}$ has argument between $0$ and $\alpha$, so
$\operatorname{Re}(1-\rho\zeta)^{-2}\ge\frac12|1-\rho\zeta|^{-2}>0$; for $\rho\ge1-r$ ($\ge\frac12$), $|1-\rho\zeta|\le2r$; and the
derivative of $\frac{1+\operatorname{Re}z}2$ is $+\frac14$;
(d) $w(\zeta)\le5/r$: $u_\rho\le\frac{2(1-\rho|\zeta|)}{|1-\rho\zeta|^2}\le\frac2{|1-\rho\zeta|}$ and $|1-\rho\zeta|\ge\max(1-\rho,\rho r)$;
(e) $\mathcal K(\zeta_0):=G(|w'||v'|)(\zeta_0)\ge c_0\,m(r_0)$ for $\zeta_0=1-r_0e^{i\alpha_0}\in S$, $r_0\le\frac14$, with
$c_0=\pi/9216$: on $A=\{1-re^{i\alpha}:r_0\le r\le2r_0,|\alpha|\le\frac\pi6\}\subset S$ one has
$G(\zeta_0,\zeta)\ge\frac{(1-|\zeta_0|^2)(1-|\zeta|^2)}{2|1-\bar\zeta_0\zeta|^2}\ge\frac{r_0^2}{2(3r_0)^2}=\frac1{18}$
(using $\log(1+x)\ge\frac x{1+x}$ and $|1-\bar z\zeta|^2-|z-\zeta|^2=(1-|z|^2)(1-|\zeta|^2)$), $|w'|\ge m(r_0)/(64r_0^2)$,
$|v'|=\frac14$, $|A|=\frac\pi2r_0^2$.
Also, for all $z,\zeta\in\mathbb D$: $G(z,\zeta)\ge\frac18(1-|z|^2)(1-|\zeta|)$ (same inequality, $|1-\bar z\zeta|\le2$).
Key divergence: $\int_0 m(r)^2\frac{dr}r=\int_0\frac{dr}{r\log(e/r)}=\infty$.

**(8.3) fails: $G(|w'|^2v)\equiv+\infty$.** $\int_{\mathbb D}(1-|\zeta|)|w'|^2v\,dA\ge\int_S\frac r2\frac{m(r)^2}{256r^4}\frac{\sqrt3r}4\,dA
=\frac{\pi}3\frac{\sqrt3}{2048}\int_0^{1/2}m(r)^2\frac{dr}r=\infty$, hence $G(|w'|^2v)(z)=\infty$ for every $z$.

**(8.5) fails: $M\equiv+\infty$.** In NTV's notation $M=G\bigl(\mathcal Kw\frac{|w'v'|}{wv}\bigr)=G\bigl(\mathcal K\frac{|w'||v'|}v\bigr)$, and
$\int(1-|\zeta|)\mathcal K\frac{|w'||v'|}v\,dA\ge\int_{S,\,r\le1/4}\frac r2\,c_0m(r)\,\frac{m(r)}{16r^2}\,\frac14\cdot\frac2r\,dA
=\frac{\pi c_0}{192}\int_0^{1/4}m(r)^2\frac{dr}r=\infty .$

**(8.2) fails (at $t=1$).** For $x\in(0,1)$, $G(x,\zeta)\ge\frac12(1-x)\frac{1-|\zeta|^2}{|1-x\zeta|^2}$, so
$\frac{G(|v'|^2w)(x)}{v(x)}=\frac{G(w)(x)}{8(1-x)}\ge\frac1{16}\int\frac{1-|\zeta|^2}{|1-x\zeta|^2}w\,dA$, and by Fatou
$\liminf_{x\to1}\ge\frac1{16}\int_{\mathbb D}P(\zeta,1)w_0(\zeta)\,dA=\frac1{16}\int d\nu(\rho)\int_{\mathbb D}P(\zeta,1)u_\rho\,dA$.
Termwise integration of $P(\zeta,1)=\sum_js^{|j|}e^{ij\varphi}$, $u_\rho=\sum_k(\rho s)^{|k|}e^{ik\varphi}$ ($\zeta=se^{i\varphi}$) gives
$\int_{\mathbb D}P(\zeta,1)u_\rho\,dA=\pi\sum_k\frac{\rho^{|k|}}{|k|+1}\ge\pi\log\frac1{1-\rho}$. So the $\liminf$ is
$\ge\frac\pi{16}\int_0^1\log\frac1r\,dm(r)=\frac\pi{16}\int_0^1\frac{\log(1/r)\,dr}{2r(\log(e/r))^{3/2}}=\infty$.

**(8.6) fails (at $t=1$).** $N=G\bigl(\mathcal Kv\frac{|w'v'|}{wv}\bigr)=G\bigl(\mathcal K\frac{|w'||v'|}w\bigr)$. As above,
$\liminf_{x\to1}\frac{N(x)}{v(x)}\ge\int P(\zeta,1)\,\mathcal K\frac{|w'|}{4w}\,dA\ge\int_{S,r\le1/4}\frac1r\,c_0m(r)\frac{m(r)}{16r^2}\frac r{20}\,dA
=\frac{\pi c_0}{960}\int_0^{1/4}m(r)^2\frac{dr}r=\infty .$

So for this pair $H$ is bounded and (8.2), (8.3), $M\le Cw$, $N\le Cv$ all fail; (8.1) holds by G1. (By Lemma 3.2,
$(w\chi_A,v\chi_A)$ for an arc $A\ni1$ is still a bounded pair, but the failure proofs above would have to be redone for it.)

**Quantitative family.** $W=W_\delta=(2\delta)^{-1}\chi_{\{|s|\le\delta\}}$ (so $\int W\,dm=\frac1{2\pi}$), $V=\chi_J$, $J$ a fixed arc with
$m(J)>0$ and $J\subset\{\theta_0\le|\theta|\le\pi\}$, $\theta_0>0$.

*$\|H\|\le C$ uniformly in $\delta\le\theta_0/2$:* for $\theta\in J$, $|s|\le\delta$, $|\cot\frac{\theta-s}2|\le\cot\frac{\theta_0}4$, so
$|H(\varphi W)(\theta)|\le(1+\cot\frac{\theta_0}4)\|\varphi W\|_1\le(1+\cot\frac{\theta_0}4)(2\pi)^{-1/2}\|\varphi\|_{L^2(W)}$ on $J$.

*Lower bounds, all four constants $\ge c_J\log\frac1\delta-C_J$.* Fix $\varepsilon=\varepsilon(J)\le\min(0.1,\theta_0/8)$ (chosen below) and
$S'=\{1-re^{i\alpha}:8\delta\le r\le\varepsilon,\ |\alpha|\le\frac\pi{12}\}$. For $\zeta\in S'$ and $t=e^{is}$, $|s|\le\delta$:
$\frac78r\le|t-\zeta|\le\frac98r$, $r\le1-|\zeta|^2\le2r$; hence $\frac{0.12}r\le W(\zeta)\le\frac{0.42}r$. Further
$|\arg(t-\zeta)-\alpha|\le\arcsin\frac18$, so $|\arg\frac t{(t-\zeta)^2}|\le\frac\pi6+0.26+\delta<\frac\pi3$ and
$\operatorname{Re}W'(\zeta)=\operatorname{Re}\int W\frac{t}{(t-\zeta)^2}dm\ge\frac{0.062}{r^2}$ (here $u'(z)=\int u(t)\frac{t}{(t-z)^2}dm(t)$).
For $V$: $V'(1)=\int_J\frac t{(t-1)^2}dm=-\int_J\frac{dm}{4\sin^2(\theta/2)}\le-\frac{m(J)}4$, $V'$ is continuous near $1$, so for
$\varepsilon$ small $|V'|\ge m(J)/8$ on $\mathbb D\cap B(1,\varepsilon)$; and $\frac{m(J)}4r\le V(\zeta)\le\frac{8m(J)}{\theta_0^2}r$
(since $|t-\zeta|\ge\theta_0/2$ for $t\in J$). As in (e): $\mathcal K=G(|W'||V'|)\ge c_J>0$ on $S'\cap\{r\le\varepsilon/2\}$.
Test points: $x\to1$ for (8.2), (8.6), where $V(x)/(1-x)\to\beta_J=\int_J\frac{2\,dm}{|1-t|^2}$; and $x\zeta_J\to\zeta_J$
(midpoint of $J$) for (8.3), (8.5), where $W(x\zeta_J)/(1-x)\to\int\frac{2W\,dm}{|\zeta_J-t|^2}\le\beta'_J$ uniformly in $\delta$.
By Fatou as before, each constant is at least a positive multiple of
$\int_{S'}P(\zeta,1)|V'|^2W$, $\int_{S'}P(\zeta,1)\mathcal K\frac{|W'||V'|}W$, $\int_{S'}P(\zeta,\zeta_J)|W'|^2V$,
$\int_{S'}P(\zeta,\zeta_J)\mathcal K\frac{|W'||V'|}V$ respectively, with $P(\zeta,1)\ge\frac1r$, $P(\zeta,\zeta_J)\ge\frac r4$. In each case
the integrand is $\ge c/r^2$ on $S'$ (resp. on $S'\cap\{r\le\varepsilon/2\}$), so each integral is $\ge c\int_{16\delta}^{\varepsilon/2}\frac{dr}r$.

*Not verified:* the matching upper bounds ($O(\log\frac1\delta)$, or even finiteness for fixed $\delta$) of the four
constants. They are not needed for non-necessity, which is settled by the single pair above.

**Verdict G3: VALID (level 1)** for the existence statement (explicit pair, $w,v>0$ off one point, via Lemma 3.1; no gluing
needed) and for the lower bounds $\gtrsim\log\frac1\delta$ with $\|H\|\le C$ in the quantitative form. The "grow like"
upper bounds: **INCONCLUSIVE** (not attempted in full).

## G4

**Lemma 4.1 (test functions for $H_0$).** For a Borel set $B\subset\mathbb T$ with $v(B):=\int_Bv\,dm>0$ put
$$\Psi_B(t)=\int_{\mathbb D}P_\xi(t)\,\frac{P[v\chi_B](\xi)}{v(\xi)}\,\frac{|w'(\xi)||v'(\xi)|(1-|\xi|)}{w(\xi)}\,dA(\xi)\in[0,\infty].$$
Then $\int\Psi_B^2w\,dm\le\|H_0\|^2_{L^2(w^{-1})\to L^2(v)}\,v(B)$.
*Proof.* Take $f=\varphi w$, $\varphi\ge0$, and $g=v\chi_B$ ($\|g\|^2_{L^2(v^{-1})}=v(B)$). By NTV's definition
$(H_0f,g)=\int_{\mathbb D}f(\xi)g(\xi)\frac{|w'||v'|}{wv}(1-|\xi|)dA$ and Tonelli, $(H_0f,g)=\int\varphi\,w\,\Psi_B\,dm$; take the sup
over $\|\varphi\|_{L^2(w)}\le1$ (monotone truncation of $\Psi_B$ if needed). $\square$

**The base pair (published; not re-proved here).** On $[0,1]$: $E$ the middle-thirds Cantor set, $\omega$ the Cantor measure,
$I^k_j$ ($k\ge0$, $1\le j\le2^k$) the generation-$k$ intervals, $|I^k_j|=3^{-k}$, $\omega(I^k_j)=2^{-k}$, $G^k_j$ the open middle
third of $I^k_j$. On $G^k_j$, $H\omega(x)=\int\frac{d\omega(y)}{x-y}$ decreases strictly from $+\infty$ to $-\infty$; $z^k_j$ is its
zero. $\sigma=\sum_{k,j}s_k\delta_{z^k_j}$, $s_k=(2/9)^k$. Lacey–Sawyer–Uriarte-Tuero (arXiv:1001.4043, Theorem `t.example`,
§§ "The $A_2$ condition", "The testing conditions") verify the Poisson $A_2$ condition $\sup_I\mathsf P(I,\omega)\mathsf P(I,\sigma)<\infty$
and both interval testing conditions for $(\omega,\sigma)$. The two-weight theorem of Lacey–Sawyer–Shen–Uriarte-Tuero and Lacey
(Duke Math. J. 163 (2014)) has hypotheses: locally finite positive Borel measures on $\mathbb R$ without common point masses
(true: $\omega$ has no atoms). Its conditions are Poisson $A_2$ (both halves follow from LSUT's product form) and the two
testing conditions, and the weak boundedness property is *not* needed. Conclusion: $\|H(f\sigma)\|_{L^2(\omega)}\le B_0\|f\|_{L^2(\sigma)}$ uniformly
over truncations. *What I checked myself:* the zero location below, and the forward testing on Cantor intervals (it even holds for the
positive kernel $1/|x-y|$; see (iii)). I read LSUT's dual testing argument for $I=I^\ell_r$, which uses $H\omega(z^k_j)=0$.
LSUT state that the case of arbitrary intervals "follows easily" without giving details; I have **not** re-derived that case.

**Lemma 4.2 (geometry of the atoms).** Let $a=z^k_j$.
(i) $\operatorname{dist}(a,E)\ge3^{-k-7}$. *Proof:* $G=G^k_j=(\alpha,\beta)$, $\ell=|G|=3^{-k-1}$, and $L,R$ are the two children
(masses $2^{-k-1}$). At $x=\alpha+3^{-n}\ell$: $H(\omega|_L)(x)\ge\frac{\omega([\alpha-3^{-n}\ell,\alpha])}{2\cdot3^{-n}\ell}\ge\frac34(\frac32)^{k+n}$, and
$H(\omega|_R)(x)\ge-\frac{2^{-k-1}}{\ell/2}=-3(\frac32)^k$. The rest of $\omega$ lies in the siblings of the ancestors of $I^k_j$, at distance $\ge3^{-m-1}$ with mass $2^{-m-1}$
($m<k$), so $|H(\omega|_{\rm rest})(x)|\le\sum_{m<k}(\frac32)^{m+1}\le3(\frac32)^k$. With $n=6$, $H\omega(\alpha+3^{-6}\ell)>0$; symmetrically
$H\omega(\beta-3^{-6}\ell)<0$, so $a\in(\alpha+3^{-6}\ell,\beta-3^{-6}\ell)$. Two distinct atoms lie in distinct components of $[0,1]\setminus E$, so
$|a-a'|\ge3^{-k-7}$ for every atom $a'\ne a$.
(ii) $\sum_{a'\ne a}s_{k(a')}|a-a'|^{-2}\le C_02^k$, $\int\frac{d\omega(x)}{(x-a)^2}\ge(\frac92)^k$, and $\int\frac{d\omega(x)}{|x-a|^3}\le C_0(\frac{27}2)^k$
($C_0$ absolute). *Proof:* Group points by the generation $m$ of their last common Cantor ancestor with $a$. For $m<k$ the region
$I^m\setminus I^{m+1}$ (with $I^m$ the ancestor of $a$) has $\omega$-mass $2^{-m-1}$ and $\sigma$-mass $\le2s_m$, at distance $\ge3^{-m-7}$ from $a$. Inside
$I^k_j$ the remaining atoms have total mass $\le s_k$ and lie at distance $\ge3^{-k-7}$, and $\omega(I^k_j)=2^{-k}$ lies within
distance $3^{-k}$. Sum the geometric series.
(iii) For $x\in E\cap I^\ell_r$: $\sum_{a'\in I^\ell_r}s_{k(a')}/|x-a'|\le C(\frac23)^\ell$, by the same grouping. Hence
$\int_{I^\ell_r}|H(\chi_{I^\ell_r}\sigma)|^2d\omega\le C(\frac49)^\ell2^{-\ell}\le C'\sigma(I^\ell_r)$.

**Lemma 4.3 (stage-$N$ integrable pair on $[0,1]$).** Let $\sigma_N=\sum_{k<N}s_k\delta_{z^k_j}$, $d_N=3^{-N-7}$,
$\varepsilon=\varepsilon_N=d_N^2/16$, $W_N=\sum_{k<N,j}\frac{s_k}{2\varepsilon}\chi_{[z^k_j-\varepsilon,z^k_j+\varepsilon]}$, and $V_N=\omega*\frac1{2\varepsilon}\chi_{[-\varepsilon,\varepsilon]}$.
Then $\int W_N\le2$, $\int V_N=1$, the supports are at distance $\ge d_N/2$, and $\|H_{\mathbb R}(\varphi W_N)\|_{L^2(V_N)}\le(B_0+1)\|\varphi\|_{L^2(W_N)}$.
*Proof.* Let $a_j=\int\varphi W_N$ over bump $j$, $F(x)=\sum_ja_j/(x-z_j)$, and $g(z_j)=a_j/s_j$; then $\|g\|_{L^2(\sigma_N)}\le\|\varphi\|_{L^2(W_N)}$
(Cauchy–Schwarz on each bump). On $E$, $F=H(g\sigma_N)$ (a finite sum, equal to every truncation below $d_N$), so
$\|F\|_{L^2(\omega)}\le B_0\|\varphi\|$. For $x\in{\rm supp}V_N$ and $|y-z_j|\le\varepsilon$: $|\frac1{x-y}-\frac1{x-z_j}|\le4\varepsilon d_N^{-2}$, so
$|H(\varphi W_N)-F|\le4\varepsilon d_N^{-2}\int|\varphi|W_N\le4\sqrt2\varepsilon d_N^{-2}\|\varphi\|$ on ${\rm supp}V_N$. Likewise $|F(x+u)-F(x)|\le2\sqrt2\varepsilon d_N^{-2}\|\varphi\|$
for $x\in E$, $|u|\le\varepsilon$, and Minkowski in $L^2(d\omega(x)\frac{du}{2\varepsilon})$ gives $\|F\|_{L^2(V_N)}\le\|F\|_{L^2(\omega)}+2\sqrt2\varepsilon d_N^{-2}\|\varphi\|$.
Since $6\sqrt2\varepsilon d_N^{-2}<1$, we are done. $\square$
(At finite $N$ the supports are disjoint compact sets, so $H(\varphi W_N)$ is an absolutely convergent integral on ${\rm supp}V_N$.)

**The pair on $\mathbb T$ (gluing).** $\theta_n=2^{-n}$, $\lambda_n=\kappa8^{-n}$ ($n\ge1$, $\kappa\le\kappa_0$ small absolute), $N_n=n$,
$A_n=\{e^{i\theta}:\theta_n\le\theta\le\theta_n+\lambda_n\}$ (disjoint arcs inside the closed arc $\{0\le\theta\le1\}$),
$w_n(e^{i\theta})=W_{N_n}(\frac{\theta-\theta_n}{\lambda_n})$, $v_n(e^{i\theta})=V_{N_n}(\frac{\theta-\theta_n}{\lambda_n})$ on $A_n$ (zero elsewhere), $w=\sum w_n$, $v=\sum v_n$.
Then $\int w_n\,dm\le\lambda_n/\pi$ and $\int v_n\,dm=\lambda_n/2\pi$, so $w,v\in L^1$, $w,v\ge0$, supported in a closed arc.

*$H$ is bounded.* For $|u|\le1$, $\cot\frac u2=\frac2u+\kappa_0(u)$ with $|\kappa_0|\le1$. For $\varphi$ on $A_n$, with $\tilde\varphi(y)=\varphi(e^{i(\theta_n+\lambda_ny)})$:
$\tilde H(\varphi w_n)(e^{i(\theta_n+\lambda_nx)})=\frac1\pi H_{\mathbb R}(\tilde\varphi W_{N_n})(x)+\frac{\lambda_n}{2\pi}\int\tilde\varphi W_{N_n}\kappa_0(\lambda_n(x-y))dy$. Since
$\|\cdot\|^2_{L^2(v_n)}=\frac{\lambda_n}{2\pi}\int|\cdot|^2V_{N_n}dx$ and $\|\varphi\|^2_{L^2(w_n)}=\frac{\lambda_n}{2\pi}\int\tilde\varphi^2W_{N_n}dx$, Lemma 4.3 gives
$\|H\|_{L^2(w_n^{-1})\to L^2(v_n)}\le\frac{B_0+1}\pi+2=:B_1$. Here the $\kappa_0$-term and the rank-one term $R$ each contribute $\le\sqrt{w_n(\mathbb T)v_n(\mathbb T)}\le1$. For $m\ne n$ the
arcs are $\ge2^{-\max(m,n)-2}$ apart, $|\cot\frac u2|\le\frac2{|u|}$, so $\|H\|_{L^2(w_m^{-1})\to L^2(v_n)}\le2^{\max(m,n)+4}\sqrt{w_m(\mathbb T)v_n(\mathbb T)}
\le16\kappa\,2^{\max(m,n)}8^{-(m+n)/2}=:c_{mn}$ and $\sum_{m\ne n}c_{mn}^2\le2^8\kappa^2\sum_{m,n}2^{-m-n}<\infty$. Writing $f=\sum_mf\chi_{A_m}$ gives
$\|Hf\|_{L^2(v)}\le(B_1+16\kappa)\|f\|_{L^2(w^{-1})}$. On ${\rm supp}\,v$ every $H(f\chi_{A_m})$ is an absolutely convergent integral.

*$\|H_0\|=\infty$.* Fix $n$, $N=N_n$, and apply Lemma 4.1 with $B=A_n$ ($v(A_n)=\lambda_n/2\pi$). For an atom $a=z^k_j$, $k<N$, let
$\tau=e^{i(\theta_n+\lambda_na)}$, $\beta_a$ its bump arc (half-width $\lambda_n\varepsilon_N\le h/144$), $h=\eta\lambda_n3^{-k}$ ($\eta\le\eta_0$ small absolute), and
$R_a=\{re^{i\theta}:h\le1-r\le2h,\ |\theta-\arg\tau|\le h\}$, $|R_a|\ge h^2$. For $\xi\in R_a$, $t\in\beta_a$: $1-|\xi|^2\in[h,4h]$, $|\xi-\tau|\le3h$,
$h\le|t-\xi|\le4h$. By Lemma 4.2(i), all other bumps of block $n$ and ${\rm supp}\,v_n$ are at distance $\ge\frac2\pi\lambda_n3^{-k-7}\ge8h$ from $\tau$. The
following hold with absolute constants once $\eta$, then $\kappa$, are small:
1. $w(\xi)\le2\cdot\frac{\lambda_ns_k}{2\pi}\frac4h$. The own bump gives $\le\frac{\lambda_ns_k}{2\pi}\frac4h$. The other bumps of block $n$ give $\le\frac{\lambda_n}{2\pi}16h\frac{\pi^2}{4\lambda_n^2}C_02^k$
   (Lemma 4.2(ii)), which is a fraction $\pi^2C_0\eta^2$ of it. The other blocks give $\le4h\sum_m w_m(\mathbb T)D_{mn}^{-2}$, a fraction $O(\eta^2)$. With $P_\xi(t)\ge\frac1{16h}$:
   $P_\xi(t)/w(\xi)\ge\frac\pi{64\lambda_ns_k}$.
2. $|w'(\xi)|\ge\frac{\lambda_ns_k}{2\pi}\frac1{36h^2}$. On $\beta_a$, $|t(t-\xi)^{-2}-\tau(\tau-\xi)^{-2}|\le\frac1{18h^2}$ and $|\tau-\xi|^{-2}\ge\frac1{9h^2}$, so the own bump gives
   $\ge\frac{\lambda_ns_k}{2\pi}\frac1{18h^2}$. The other bumps give $\le\frac{\lambda_n}{2\pi}\frac{\pi^2}{\lambda_n^2}C_02^k$, a fraction $18\pi^2C_0\eta^2$; the other blocks are negligible.
3. $|v'(\xi)|\ge\frac{(9/2)^k}{16\pi\lambda_n}$. For $t\in\mathbb T$, $t(t-\tau)^{-2}=-\bar\tau/(4\sin^2\frac{\arg t-\arg\tau}2)$ has a *fixed phase*, so
   $|v_n'(\tau)|=\int\frac{v_n\,dm}{4\sin^2(\cdot/2)}\ge\frac1{2\pi\lambda_n}\int\frac{V_N(x)dx}{(x-a)^2}\ge\frac{(9/2)^k}{4\pi\lambda_n}$ (Lemma 4.2(ii); smearing costs a factor 2). Next,
   $|v_n'(\xi)-v_n'(\tau)|\le18h\int v_n|t-\tau|^{-3}dm\le C\eta\frac{(9/2)^k}{\lambda_n}$ by $\int\frac{d\omega}{|x-a|^3}\le C_0(\frac{27}2)^k$. The other blocks are negligible.
4. $v_n(\xi)/v(\xi)\ge\frac12$: $v_n(\xi)\ge\frac h4\int\frac{v_n\,dm}{|t-\tau|^2}\ge\frac\eta{16\pi}(\frac32)^k$, while $\sum_{m\ne n}v_m(\xi)\le4h\sum_mv_m(\mathbb T)D_{mn}^{-2}=O(\eta\kappa)$.

Hence for $t\in\beta_a$: $\Psi_{A_n}(t)\ge h^2\cdot\frac\pi{64\lambda_ns_k}\cdot\frac12\cdot\frac{\lambda_ns_k}{72\pi h^2}\cdot\frac{(9/2)^k}{16\pi\lambda_n}\cdot h=c_4\eta(\frac32)^k$ with $c_4=(147456\pi)^{-1}$.
Summing over the $2^k$ atoms of generation $k<N$ (bump mass $\frac{\lambda_ns_k}{2\pi}$):
$$\|H_0\|^2\ge\frac{2\pi}{\lambda_n}\sum_{k<N}2^k\frac{\lambda_ns_k}{2\pi}c_4^2\eta^2(\tfrac94)^k=c_4^2\eta^2N_n\xrightarrow[n\to\infty]{}\infty.$$
This is the "one unit per generation" divergence of the dual pivotal sum $\sum\sigma(G)\mathsf P(\omega,G)^2$, seen through $H_0$. The mechanism is that near
each atom $|w'|/w\approx1/|\xi-\tau|$ (the atom dominates $w$), while $|v'|\approx\mathsf P(\omega,G)/|G|$ has no cancellation. $H$ only sees the
cancelling quantity $H\omega(a)=0$.

**Verdict G4: VALID (level 1), [conditional on the published certification of the LSUT measure pair]**, i.e. on LSUT's verification
of Poisson $A_2$ and both testing conditions for arbitrary intervals (detailed there for Cantor intervals only). The remaining
ingredients are proved here: zero location, smoothing to integrable weights with uniform $\|H\|$, transfer to $\mathbb T$, gluing, and the
divergence of $\|H_0\|$. The 2014 characterisation is applied with its exact hypotheses (no common point masses).
**Failed easier routes** (each gives $\|H_0\|<\infty$): the $|1-t|^2$ certificate of Lemma 3.1 (it makes $H_0$ Hardy-type at a single
point); weights $|h|^2$ with $h$ analytic; sub-pairs of one-weight $A_2$ pairs (Lemma 3.2 + G2). The last route is impossible: an $A_\infty$ weight cannot
carry the concentration of $\omega$ on $E$.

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
