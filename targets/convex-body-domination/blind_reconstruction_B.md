STATUS (2026-12-07 15:45 UTC): COMPLETE — B1(a) VALID, B1(b) VALID, B2 VALID ($\gamma^{\rm pw}_n\le C_Tn$), B3 VALID ($\gamma^{1,1}_n\le C_Tn\log(n+1)$). Level 1, blind; no comparison with the written proof (not opened).

# Blind reconstruction B (level 1) — target convex-body-domination

Inputs used: `blind_statements_B.md`, `NOTE.md` §§1–5, P114 (`data/src/P114/main.tex`), Hytönen arXiv:2301.00617 (downloaded to /tmp,
Example 5.7 checked), general literature. Not opened: `constructor_A.md`, `NOTE.md` §6, `AUDIT.md`, `audit_*`, `blind_statements_A.md`,
`code_A/`. Level 1 (statements only). Definitions: exactly those of `NOTE.md` §2 (they agree with `blind_statements_B.md`).

## 0. Conventions and elementary facts

Cubes are axis-parallel with nonempty interior; boundaries of countably many cubes form a null set and are ignored. $|v|$ is the Euclidean
norm on $\mathbb R^n$, $B_V$ the closed Euclidean unit ball of a subspace $V$, $P_V$ the orthogonal projection, $\gamma_V$ a standard Gaussian
vector in $V$. For a symmetric convex body $K\subset V$ (compact, convex, symmetric, nonempty interior in $V$) write $h_K(\theta)=\max_{a\in K}\theta\cdot a$,
$\|\theta\|_K$ its gauge, $K^\circ_V=\{b\in V: h_K(b)\le1\}$, $M^*(K)=\int_{S_V}h_K\,d\sigma$, $M(K)=\int_{S_V}\|\theta\|_K\,d\sigma$ ($\sigma$ = normalized
surface measure on the unit sphere $S_V$ of $V$). $Mh$ is the uncentered Hardy–Littlewood maximal function over cubes.

For $f\in L^1(Q;\mathbb R^n)$ and $K=\langle\!\langle f\rangle\!\rangle_Q$:

* (P1) $h_K(\theta)=\langle|\theta\cdot f|\rangle_Q$ (take $\varphi=\operatorname{sign}(\theta\cdot f)$); in particular $\max_{a\in K}|a|=\max_{|\theta|=1}\langle|\theta\cdot f|\rangle_Q\le\langle|f|\rangle_Q$.
  $K$ is compact (weak$^*$ compactness of the unit ball of $L^\infty$, P114 §2.2), convex, symmetric.
* (P2) For every linear $A:\mathbb R^n\to\mathbb R^k$: $\langle\!\langle Af\rangle\!\rangle_Q=A\langle\!\langle f\rangle\!\rangle_Q$ (since $\langle\varphi Af\rangle_Q=A\langle\varphi f\rangle_Q$).
* (P3) Let $V=\operatorname{span}K$. Then $f(y)\in V$ for a.e. $y\in Q$ (for $\theta\perp V$, $\langle|\theta\cdot f|\rangle_Q=h_K(\theta)=0$; use a basis of
  $V^\perp$), and $K$ is a symmetric convex body in $V$ (it contains a basis $v_1,\dots,v_m$ of $V$, hence $\operatorname{conv}\{\pm v_i\}$).
* (P4) For $v\in V$: $|v|=\sqrt{\pi/2}\,\mathbb E|\gamma_V\cdot v|$ ($\gamma_V\cdot v\sim N(0,|v|^2)$). Hence, by Fubini and (P1), for a $V$-valued $u\in L^1(Q;V)$
  with body $L=\langle\!\langle u\rangle\!\rangle_Q$:
  $$\langle|u|\rangle_Q=\sqrt{\pi/2}\,\mathbb E\,h_L(\gamma_V)=\sqrt{\pi/2}\;\mathbb E|\gamma_V|\;M^*(L),\qquad \mathbb E|\gamma_V|\le(\mathbb E|\gamma_V|^2)^{1/2}=\sqrt{\dim V},$$
  the second identity by polar integration ($\gamma_V=|\gamma_V|\cdot\frac{\gamma_V}{|\gamma_V|}$ with independent factors, the direction uniform on $S_V$).
* (P5) If $Q\subset R$ then $\langle\!\langle f\rangle\!\rangle_Q\subset\frac{|R|}{|Q|}\langle\!\langle f\rangle\!\rangle_R$ (since $\langle\varphi f\rangle_Q=\frac{|R|}{|Q|}\langle\varphi\mathbf 1_Qf\rangle_R$).
* (P6) For symmetric convex bodies $K\subset V$: $h_{K^\circ_V}=\|\cdot\|_K$ on $V$ (bipolar theorem), so $M^*(K^\circ_V)=M(K)$; and for an
  invertible $S:V\to V$, $(SK)^\circ_V=S^{-*}K^\circ_V$ ($S^*$ = adjoint on $V$).

**Lemma M (countable Minkowski sums).** Let $K_i$ ($i\in I$, $I$ countable) be compact convex symmetric sets in $\mathbb R^n$ with
$\sum_iR_i<\infty$, $R_i=\max_{K_i}|\cdot|$. Define $\sum_iK_i=\{\sum_ik_i:\ k_i\in K_i\}$ (all such series converge absolutely). Then
$\sum_iK_i$ is compact, convex, symmetric, $h_{\sum_iK_i}=\sum_ih_{K_i}$, it equals the closure of the union of the finite partial Minkowski
sums (so every reasonable convention for the infinite Minkowski sum gives the same set), and $\sum_{i\in J}K_i\subset\sum_{i\in I}K_i$ for $J\subset I$.

*Proof.* Convexity and symmetry are termwise. The map $\Phi:\prod_iK_i\to\mathbb R^n$, $(k_i)\mapsto\sum_ik_i$, is a uniform limit of continuous
finite partial sums (tails $\le\sum_{i\notin F}R_i\to0$), hence continuous on the compact product; so $\sum_iK_i=\Phi(\prod K_i)$ is compact.
$h(\theta)=\sup\sum_i\theta\cdot k_i=\sum_i\max_{K_i}\theta\cdot k$ (choose maximizers termwise). A finite partial sum lies in the set (put $k_i=0$
elsewhere), every element is a limit of finite partial sums, and the set is closed; the same "put $0$" argument gives the monotonicity in $J$. $\square$

**Lemma S (a.e. finiteness).** If $\mathcal S$ is $\eta$-sparse and $f\in L^2(\mathbb R^d;\mathbb R^n)$ (e.g. $f\in L^\infty_c$), then
$\sum_{Q\in\mathcal S}\langle|f|\rangle_Q\mathbf 1_Q\in L^2(\mathbb R^d)$, in particular it is finite a.e. ($\mathcal S$ is countable: the $E_Q$ are disjoint of positive measure.)

*Proof.* For $0\le g\in L^2$: $\int\sum_Q\langle|f|\rangle_Q\mathbf 1_Qg=\sum_Q|Q|\langle|f|\rangle_Q\langle g\rangle_Q\le\eta^{-1}\sum_Q\int_{E_Q}M|f|\,Mg\le\eta^{-1}\|M|f|\|_2\|Mg\|_2\le\eta^{-1}C_d^2\|f\|_2\|g\|_2$. $\square$

Consequently, for $f\in L^\infty_c$ and $\eta$-sparse $\mathcal S$, at a.e. $x$ the set $\mathcal K(x):=C\sum_{Q\in\mathcal S}\langle\!\langle f\rangle\!\rangle_Q\mathbf 1_Q(x)=C\sum_{Q\ni x}\langle\!\langle f\rangle\!\rangle_Q$ is a
compact convex symmetric set with support function $h_{\mathcal K(x)}(\theta)=C\sum_{Q\ni x}\langle|\theta\cdot f|\rangle_Q$ (Lemmas M, S and (P1)).

---

## 1. Claim B1(a) — VALID

**Statement.** For $f\in L^\infty_c(\mathbb R^d;\mathbb R^n)$ and an $\eta$-sparse $\mathcal S$: $Tf(x)\in C\sum_{Q\in\mathcal S}\langle\!\langle f\rangle\!\rangle_Q\mathbf 1_Q(x)$ a.e. $\iff$
for a.e. $x$ and all $\theta$, $|T(\theta\cdot f)(x)|\le C\sum_{Q\ni x}\langle|\theta\cdot f|\rangle_Q$.

Quantifier remark. $T(\theta\cdot f)$ is an $L^1_{\rm loc}$ class for each $\theta$, so "a.e. $x$, all $\theta$" only makes sense with the representative
$T(\theta\cdot f):=\theta\cdot Tf$ (fixed representative of $Tf$; by linearity this is a representative of $T(\theta\cdot f)$). I prove that the inclusion is
equivalent both to (i) "there is one null set $N$ such that for $x\notin N$ and all $\theta$: $|\theta\cdot Tf(x)|\le h_{\mathcal K(x)}(\theta)$" and to
(ii) "for every $\theta$: $|T(\theta\cdot f)(x)|\le C\sum_{Q\ni x}\langle|\theta\cdot f|\rangle_Q$ for a.e. $x$" (null set depending on $\theta$).

*Proof.* Let $N_0$ be the null set where $\sum_{Q\ni x}\langle|f|\rangle_Q=\infty$ (Lemma S). For $x\notin N_0$, $\mathcal K(x)$ is compact convex symmetric with
$h_{\mathcal K(x)}(\theta)=C\sum_{Q\ni x}\langle|\theta\cdot f|\rangle_Q$.

Inclusion $\Rightarrow$ (i): if $v\in\mathcal K(x)$ then $|\theta\cdot v|\le h_{\mathcal K(x)}(\theta)$ for every $\theta$ (symmetry). (i) $\Rightarrow$ (ii): $T(\theta\cdot f)=\theta\cdot Tf$ a.e.

(ii) $\Rightarrow$ inclusion: let $D\subset\mathbb R^n$ be countable dense, $N=N_0\cup\bigcup_{\theta\in D}(N_\theta\cup N'_\theta)$, where $N_\theta$ is the exceptional set
in (ii) and $N'_\theta=\{T(\theta\cdot f)\neq\theta\cdot Tf\}$. For $x\notin N$, $|\theta\cdot Tf(x)|\le h_{\mathcal K(x)}(\theta)$ for $\theta\in D$; both sides are continuous in $\theta$
($h_{\mathcal K(x)}$ is a finite sublinear function, Lipschitz with constant $\le C\sum_{Q\ni x}\langle|f|\rangle_Q$), so it holds for all $\theta$. If
$Tf(x)\notin\mathcal K(x)$, the separation theorem for the compact convex set $\mathcal K(x)$ gives $\theta$ with $\theta\cdot Tf(x)>h_{\mathcal K(x)}(\theta)$, a contradiction. $\square$

The only role of sparseness is a.e. finiteness of $\sum_{Q\ni x}\langle|f|\rangle_Q$; on that set the equivalence is pointwise in $x$.

---

## 2. Claim B1(b) — VALID

**Lemma G.** Let $Q$ be a cube, $f,g\in L^1(Q;\mathbb R^n)$, $K=\langle\!\langle f\rangle\!\rangle_Q$, $L=\langle\!\langle g\rangle\!\rangle_Q$, $m=\dim\operatorname{span}L$. Then
$$\frac1{|Q|}\int_Q h_K(g(x))\,dx=\frac1{|Q|^2}\int_Q\!\!\int_Q|g(x)\cdot f(y)|\,dy\,dx\ \le\ \sqrt{\pi/2}\,\sqrt m\,\mathbb E|\gamma_m|\;K\cdot L\ \le\ \sqrt{\pi/2}\;n\;K\cdot L .$$

*Proof.* The identity is (P1). If $L=\{0\}$ then $g=0$ a.e. Otherwise let $V=\operatorname{span}L$; $g\in V$ a.e. on $Q$ and $L$ is a symmetric convex
body in $V$ (P3). By John's theorem (symmetric case) there is an invertible $S:V\to V$ with $S B_V\subset L\subset\sqrt m\,SB_V$. Put $g'=S^{-1}g$,
$L'=\langle\!\langle g'\rangle\!\rangle_Q=S^{-1}L$ (P2), so $B_V\subset L'\subset\sqrt m\,B_V$, and $K'=S^*P_VK=\langle\!\langle S^*P_Vf\rangle\!\rangle_Q$. For a.e. $x$ and all $y$,
$g(x)\cdot f(y)=Sg'(x)\cdot P_Vf(y)=g'(x)\cdot S^*P_Vf(y)$, hence $h_K(g(x))=h_{K'}(g'(x))\le|g'(x)|\max_{a\in K'}|a|$, and
$$\max_{a\in K'}|a|=\max_{b\in B_V}h_{K'}(b)\le\max_{b\in L'}h_{K'}(b)=K'\cdot L'=\sup_{a\in K,\,b\in L}|S^*P_Va\cdot S^{-1}b|=\sup_{a\in K,b\in L}|a\cdot b|=K\cdot L .$$
Finally by (P4), $\langle|g'|\rangle_Q=\sqrt{\pi/2}\,\mathbb E\,h_{L'}(\gamma_V)\le\sqrt{\pi/2}\sqrt m\,\mathbb E|\gamma_V|\le\sqrt{\pi/2}\,m\le\sqrt{\pi/2}\,n$. $\square$

**Proof of B1(b).** Let $T:L^\infty_c\to L^1_{\rm loc}$ be linear with $(\mathrm{PW}_n)(C,\eta)$, and $f,g\in L^\infty_c(\mathbb R^d;\mathbb R^n)$. Take the $\eta$-sparse $\mathcal S$ given
for $f$. For a.e. $x$, $Tf(x)\in\mathcal K(x)$, so $|Tf(x)\cdot g(x)|\le h_{\mathcal K(x)}(g(x))=C\sum_{Q\ni x}h_{\langle\!\langle f\rangle\!\rangle_Q}(g(x))$. Since $Tf\in L^1_{\rm loc}$ and
$g\in L^\infty_c$, $Tf\cdot g\in L^1$ and, by Tonelli and Lemma G,
$$\Big|\sum_k\langle Tf_k,g_k\rangle\Big|=\Big|\int Tf\cdot g\Big|\le C\sum_{Q\in\mathcal S}\int_Q h_{\langle\!\langle f\rangle\!\rangle_Q}(g(x))\,dx\le\sqrt{\pi/2}\,n\,C\sum_{Q\in\mathcal S}|Q|\,\langle\!\langle f\rangle\!\rangle_Q\cdot\langle\!\langle g\rangle\!\rangle_Q .$$
Same family, same $\eta$: $(\mathrm F^{1,1}_n)(\sqrt{\pi/2}\,nC,\eta)$. $\square$ (Remark: the proof gives the slightly better factor $\sqrt{\pi/2}\sqrt n\,\mathbb E|\gamma_n|<\sqrt{\pi/2}\,n$.)

[numerical] `code_blindB/lemma_g_check.py` (step functions with $N=12$ cells, exact $K\cdot L$ by enumeration of $\pm1$ sign patterns, random
search + hill climb): the largest ratio $\langle h_K(g)\rangle_Q/(K\cdot L)$ found is $1.00,\,1.74,\,1.95,\,2.14$ for $n=1,2,3,4$, against the bound $\sqrt{\pi/2}\,n=1.25,\,2.51,\,3.76,\,5.01$.
The example "$f$ uniform on $\{\pm e_k\}$, $g$ uniform on $\{\pm1\}^n$" gives exactly $n/\mathbb E|\sum_{i\le n}\varepsilon_i|\sim\sqrt{\pi n/2}$ (ratio $2$ at $n=2$). So the
factor $n$ in B1(b) is sufficient but probably not sharp (order $\sqrt n$ may be the truth); this does not affect the claim, which is an upper bound.

---

## 3. Calderón–Zygmund tools (cited), with the $n$-independence checked

**Dini CZO** (Hytönen, arXiv:2301.00617, Example 5.7; same as P114 §3.2 up to the harmless form of the side condition):
$T\in\mathcal L(L^2(\mathbb R^d))$, $Tf(x)=\int K(x,y)f(y)\,dy$ for $f\in L^\infty_c$ and a.e. $x\notin\operatorname{supp}f$; $|K(x,y)|\le c_K|x-y|^{-d}$; for $|x-x'|\le\frac12|x-y|$:
$|K(x,y)-K(x',y)|+|K(y,x)-K(y,x')|\le\omega(|x-x'|/|x-y|)\,|x-y|^{-d}$, with $\omega:[0,\frac12]\to[0,\infty)$ increasing, subadditive, $\|\omega\|_{\rm Dini}=\int_0^{1/2}\omega(t)\frac{dt}t<\infty$.
$T$ acts coordinatewise on $\mathbb R^n$-valued functions; by linearity $T(Ah)=A\,Th$ for every matrix $A$, and if $h$ is $V$-valued a.e. then so is $Th$
($\theta\cdot Th=T(\theta\cdot h)=0$ for $\theta\perp V$). Dyadic sums: since $\omega(2^{-k-1})\le2\omega(2^{-k-2})\le\frac2{\log2}\int_{2^{-k-2}}^{2^{-k-1}}\omega\frac{dt}t$,
$$\textstyle\sum_{k\ge0}\omega(2^{-k-1})\le\frac{2}{\log 2}\|\omega\|_{\rm Dini}.\tag{3.1}$$

**(T1) Weak (1,1) of the vector extension.** Let $H=\ell^2$ (real). $T_H=T\otimes I_H$ is bounded on $L^2(\mathbb R^d;H)$ with norm $\|T\|$
($\|T_Hf\|^2=\sum_k\|Tf_k\|^2\le\|T\|^2\|f\|^2$), its kernel $K(x,y)I_H$ has operator norm $|K(x,y)|$, and Hörmander's condition holds:
$\int_{|x-y|\ge2|y-y'|}|K(x,y)-K(x,y')|\,dx\le\sigma_{d-1}\|\omega\|_{\rm Dini}$. By Banach/Hilbert-space-valued CZ theory (Rubio de Francia–Ruiz–Torrea,
Adv. Math. 62 (1986); García-Cuerva–Rubio de Francia, *Weighted norm inequalities*, Ch. V; Grafakos, *Classical Fourier Analysis*, §5.6, convolution
case (Thm. 5.6.1 in the 3rd ed.), the proof being identical for kernels $K(x,y)$): $\|T_HF\|_{L^{1,\infty}}\le C_1\|F\|_{L^1(H)}$ with $C_1=C_1(d,\|T\|,\|\omega\|_{\rm Dini})$.
(The CZ decomposition proof uses only the triangle inequality in $H$, $\|T_H\|_{L^2(H)}=\|T\|$ and the Hörmander integral.)

**(T2) Weak (1,1) of the maximal truncation** $T^\natural F(x)=\sup_{\varepsilon>0}\big|\int_{|x-y|>\varepsilon}K(x,y)F(y)\,dy\big|_H$: $\|T^\natural F\|_{L^{1,\infty}}\le C_\natural\|F\|_{L^1(H)}$ for $F\in L^\infty_c(\mathbb R^d;H)$,
with $C_\natural=C(d,C_1,c_K,\|\omega\|_{\rm Dini})$. This is Cotlar's inequality (Grafakos, *CFA* 3rd ed., Thm. 5.3.4, scalar convolution Hölder case; Grafakos,
*Modern Fourier Analysis*, §4.2, scalar non-convolution Hölder case; Yabuta, Studia Math. 82 (1985), for $\omega$-CZOs). In the $H$-valued Dini case the proof
(which I checked, so nothing beyond (T1) is really being cited) is: for $\varepsilon>0$, $F_1=F\mathbf 1_{B(x,\varepsilon)}$, $F_2=F-F_1$, $B=B(x,\varepsilon/2)$, for a.e. $z\in B$,
$|T_\varepsilon F(x)-TF_2(z)|\le\int_{|y-x|\ge\varepsilon}\omega(\tfrac{|x-z|}{|x-y|})|x-y|^{-d}|F(y)|dy\le C_d\|\omega\|_{\rm Dini}M|F|(x)$ (as $|x-z|<\frac\varepsilon2\le\frac12|x-y|$; dyadic annuli and (3.1)), and $TF_2=TF-TF_1$;
taking the $L^\delta(B)$-average ($0<\delta<1$) and Kolmogorov's inequality $\big(\frac1{|B|}\int_B|TF_1|^\delta\big)^{1/\delta}\le(1-\delta)^{-1/\delta}C_1\frac{\|F_1\|_1}{|B|}\le C_d(1-\delta)^{-1/\delta}C_1M|F|(x)$ gives
$T^\natural F\le C\big(M|F|+M(|TF|^\delta)^{1/\delta}\big)$, and $M$ is bounded on $L^{1/\delta,\infty}$. Only the norm of $H$, the kernel bounds and $C_1$ enter.

**$n$-independence.** Embed $\mathbb R^n=\operatorname{span}\{e_1,\dots,e_n\}\subset H$ isometrically. For $F\in L^\infty_c(\mathbb R^d;\mathbb R^n)$: $T_HF=TF$, $T^\natural_HF=T^\natural F$, $|F|_H=|F|$.
Hence **one pair of constants $C_1,C_\natural$ (depending only on $d,\|T\|,c_K,\omega$) serves every $n$.** Besides this, only scalar facts are used: $M$ has weak
(1,1) constant $c_d$ and $L^2$ constant $C_d$; John's theorem (constant exactly $\sqrt m$); (P4) (exact); the $MM^*$ estimate (absolute $C_0$).

Define Lerner's grand maximal truncation (Lerner, New York J. Math. 22 (2016) 341–349; P114 (3.10)) for $F\in L^\infty_c(\mathbb R^d;\mathbb R^n)$:
$$\mathcal M_TF(x)=\sup_{Q\ni x}\ \operatorname*{ess\,sup}_{\xi\in Q}\big|T(F\mathbf 1_{\mathbb R^d\setminus3Q})(\xi)\big| .$$

**Lemma L2 (vector form of Lerner's Lemma 3.2(ii)).** For every $x$: $\mathcal M_TF(x)\le C_M\,M|F|(x)+T^\natural F(x)=:W_F(x)$, with
$C_M=c_K(4\sqrt d)^d+\frac{2\cdot4^d}{\log2}\|\omega\|_{\rm Dini}$ ($n$-free). $W_F$ is measurable and $|\{W_F>t\}|\le2(c_dC_M+C_\natural)t^{-1}\|F\|_{L^1}$.

*Proof.* Fix $Q\ni x$, $\ell=\ell(Q)$, $R=2\operatorname{diam}Q$; then $3Q\subset\bar B(x,R)$. For a.e. $\xi\in Q$ ($\xi\notin\operatorname{supp}(F\mathbf 1_{\mathbb R^d\setminus3Q})$, distance $\ge\ell$),
$T(F\mathbf 1_{\mathbb R^d\setminus3Q})(\xi)=\int_{\bar B(x,R)\setminus3Q}K(\xi,y)F(y)dy+\int_{|y-x|>R}K(x,y)F(y)dy+\int_{|y-x|>R}[K(\xi,y)-K(x,y)]F(y)dy$.
First term: $|K(\xi,y)|\le c_K\ell^{-d}$ and $\bar B(x,R)$ lies in the cube of side $2R=4\sqrt d\,\ell$ centred at $x$: $\le c_K(4\sqrt d)^dM|F|(x)$. Second term: $\le T^\natural F(x)$.
Third: $|\xi-x|\le R/2<\frac12|x-y|$, so the kernel condition applies; on $2^kR<|x-y|\le2^{k+1}R$ the integrand is $\le\omega(2^{-k-1})(2^kR)^{-d}|F(y)|$ and
$\int_{|x-y|\le2^{k+1}R}|F|\le(2^{k+2}R)^dM|F|(x)$; sum with (3.1). Measurability: $M|F|$ is lower semicontinuous; $\varepsilon\mapsto T_\varepsilon F(x)$ is right-continuous,
so the sup may be taken over rational $\varepsilon$. The distribution bound follows from (T2) and the weak (1,1) of $M$. $\square$

**Lemma L1 (vector form of Lerner's Lemma 3.2(i)).** For $F\in L^\infty_c(\mathbb R^d;\mathbb R^n)$ and a.e. $x$: $|TF(x)|\le c_1|F(x)|+\mathcal M_TF(x)$, $c_1=4\cdot3^dC_1$.

*Proof.* Let $x$ be a Lebesgue point of $F$ and of $TF\in L^2$, $Q_r=x+[-\frac r2,\frac r2]^d$. For a.e. $y\in Q_r$: $TF(y)=T(F\mathbf 1_{3Q_r})(y)+T(F\mathbf 1_{\mathbb R^d\setminus3Q_r})(y)$ and
$|T(F\mathbf 1_{\mathbb R^d\setminus3Q_r})(y)|\le\mathcal M_TF(x)$ (definition, $Q_r\ni x$). By (T1), $|T(F\mathbf 1_{3Q_r})|\le t_r:=4\cdot3^dC_1\langle|F|\rangle_{3Q_r}$ outside a set of measure $\le|Q_r|/4$; and
$|TF(y)-TF(x)|\le\varepsilon$ outside a set of measure $<|Q_r|/4$ for small $r$. Picking $y$ in the remaining set: $|TF(x)|\le\varepsilon+t_r+\mathcal M_TF(x)$; let $r\to0$
($t_r\to c_1|F(x)|$), then $\varepsilon\to0$. $\square$

**Lemma L3 (one stopping step in an arbitrary linear frame).** Let $P$ be a cube, $f\in L^\infty_c(\mathbb R^d;\mathbb R^n)$, $V=\operatorname{span}\langle\!\langle f\rangle\!\rangle_{3P}$, and $A\in GL(n)$
with $AV=V$. Put $F=Af\mathbf 1_{3P}$ and $\Lambda=\langle|Af|\rangle_{3P}$. There are pairwise disjoint proper dyadic subcubes $\mathcal P(P)=\{P_j\}$ of $P$ with
$\sum_j|P_j|\le\frac12|P|$ such that, with
$$D_P(x):=T(f\mathbf 1_{3P})(x)-\sum_j\mathbf 1_{P_j}(x)\,T(f\mathbf 1_{3P_j})(x),$$
for a.e. $x\in P$: $D_P(x)\in V$ and $|A\,D_P(x)|\le c_*\Lambda$, where $c_*=c_1\alpha+\beta$, $\alpha=2^{d+3}3^d$, $\beta=2^{d+4}3^d(c_dC_M+C_\natural)$ — independent of $n,f,A,P$.

*Proof.* By (P3), $f\in V$ a.e. on $3P$, so $f\mathbf 1_{3P}$ and $f\mathbf 1_{3P_j}$ ($3P_j\subset3P$) are $V$-valued and so are their images: $D_P\in V$ a.e. If $\Lambda=0$, then $f\mathbf 1_{3P}=0$
a.e., take $\mathcal P(P)=\emptyset$, $D_P=0$. Let $\Lambda>0$ and
$E=\{x\in P:|F(x)|>\alpha\Lambda\}\cup\{x\in P:W_F(x)>\beta\Lambda\}$. Since $\|F\|_1=3^d|P|\Lambda$, Chebyshev and Lemma L2 give $|E|\le(2^{-d-3}+2^{-d-3})|P|=2^{-d-2}|P|$.
Let $\{P_j\}$ be the maximal dyadic subcubes $P'$ of $P$ with $|P'\cap E|>2^{-d-1}|P'|$ ($P$ itself does not qualify). Then the $P_j$ are disjoint, proper,
$\sum_j|P_j|<2^{d+1}|E|\le\frac12|P|$; the parent $\hat P_j$ does not qualify, so $|P_j\cap E|\le2^{-d-1}|\hat P_j|=\frac12|P_j|$, i.e. $|P_j\setminus E|>0$; and $|E\setminus\bigcup_jP_j|=0$ by the
dyadic Lebesgue differentiation theorem.
*Off $\bigcup P_j$:* for a.e. such $x$, $x\notin E$ and $AD_P(x)=AT(f\mathbf 1_{3P})(x)=TF(x)$, so by Lemmas L1, L2: $|AD_P(x)|\le c_1|F(x)|+W_F(x)\le(c_1\alpha+\beta)\Lambda$.
*On $P_j$:* for a.e. $x\in P_j$, $AD_P(x)=AT(f\mathbf 1_{3P\setminus3P_j})(x)=T(F\mathbf 1_{\mathbb R^d\setminus3P_j})(x)$. Pick $x'\in P_j\setminus E$; since $P_j\ni x'$, the definition of $\mathcal M_T$ gives
$\operatorname{ess\,sup}_{\xi\in P_j}|T(F\mathbf 1_{\mathbb R^d\setminus3P_j})(\xi)|\le\mathcal M_TF(x')\le W_F(x')\le\beta\Lambda$. $\square$

Everything in L1–L3 is the scalar argument of Lerner (as reproduced in P114 §3.3) run on the single $\mathbb R^n$-valued function $Af$ with the
Euclidean norm; the frame $A$ is the only new ingredient, and it enters only through $\Lambda=\langle|Af|\rangle_{3P}$.

**Iteration (common to B2 and B3).** Given a cube $Q_0$ and, for every cube $P$, a choice of $A_P$ as in L3, put $\mathcal G_0=\{Q_0\}$,
$\mathcal G_{k+1}=\bigcup_{P\in\mathcal G_k}\mathcal P(P)$, $\mathcal S(Q_0)=\bigcup_k\mathcal G_k$. Each $\mathcal G_k$ consists of disjoint dyadic subcubes of $Q_0$ with $|\bigcup\mathcal G_k|\le2^{-k}|Q_0|$; every
$P\in\mathcal G_{k+1}$ lies strictly inside a unique cube of $\mathcal G_k$. The sets $E_P=P\setminus\bigcup\mathcal P(P)$ satisfy $|E_P|\ge\frac12|P|$ and are pairwise disjoint, so $\mathcal S(Q_0)$
is $\frac12$-sparse. For a.e. $x\in Q_0$ (off the countably many exceptional null sets and off the null set $\bigcap_k\bigcup\mathcal G_k$) $x$ lies in exactly one cube
$P_i(x)\in\mathcal G_i$ for $i=0,\dots,k(x)<\infty$ and in none of $\mathcal G_{k(x)+1}$, and telescoping gives
$$T(f\mathbf 1_{3Q_0})(x)=\sum_{i=0}^{k(x)}D_{P_i(x)}(x).\tag{3.2}$$
**Globalization.** Let $Q_0$ be a cube with $\operatorname{supp}f\subset Q_0$ and $\{R_j\}$ the tiling consisting of $Q_0$ and, for each $k\ge0$, the $3^d-1$ cubes of side
$3^k\ell(Q_0)$ tiling $3^{k+1}Q_0\setminus3^kQ_0$ (each is adjacent to $3^kQ_0$, hence $3^kQ_0\subset3R$). Then $f=f\mathbf 1_{3R_j}$, so $Tf=T(f\mathbf 1_{3R_j})$ a.e. on $R_j$;
$\mathcal S=\bigcup_j\mathcal S(R_j)$ is $\frac12$-sparse ($E_P\subset R_j$), and $\{3P:P\in\mathcal S\}$ is $\frac{3^{-d}}2$-sparse (same sets $E_P$, $|E_P|\ge\frac12|P|=\frac{3^{-d}}2|3P|$; $P\mapsto3P$ is injective).

---

## 4. Claim B2 — VALID: $\gamma^{\rm pw}_n(T)\le 2\cdot3^d\sqrt{\pi/2}\,c_*\,n$

*Choice of frame (John position).* For a cube $P$ with $f\not\equiv0$ on $3P$, let $K=\langle\!\langle f\rangle\!\rangle_{3P}$, $V=\operatorname{span}K$, $m=\dim V\in[1,n]$. By (P3) and John's
theorem there is $S\in GL(V)$ with $SB_V\subset K\subset\sqrt m\,SB_V$; put $A_P=S^{-1}\oplus I_{V^\perp}$. Then $\langle\!\langle A_Pf\rangle\!\rangle_{3P}=S^{-1}K$ (P2) satisfies $B_V\subset S^{-1}K\subset\sqrt m B_V$, so by (P4)
$\Lambda=\langle|S^{-1}f|\rangle_{3P}=\sqrt{\pi/2}\,\mathbb E\,h_{S^{-1}K}(\gamma_V)\le\sqrt{\pi/2}\sqrt m\,\mathbb E|\gamma_V|\le\sqrt{\pi/2}\,m$.

*Step.* By L3, for a.e. $x\in P$: $A_PD_P(x)\in V$, $|A_PD_P(x)|\le c_*\sqrt{\pi/2}\,m$, i.e. $A_PD_P(x)\in c_*\sqrt{\pi/2}\,m\,B_V\subset c_*\sqrt{\pi/2}\,m\,S^{-1}K$, i.e.
$$D_P(x)\in\lambda_n\,\langle\!\langle f\rangle\!\rangle_{3P},\qquad\lambda_n:=c_*\sqrt{\pi/2}\,n .$$
(If $f\equiv0$ on $3P$, $D_P=0$.) By (3.2), for a.e. $x\in Q_0$: $T(f\mathbf 1_{3Q_0})(x)\in\lambda_n\sum_{P\in\mathcal S(Q_0),P\ni x}\langle\!\langle f\rangle\!\rangle_{3P}$ (a finite sum).

*Global.* For a.e. $x$ (in some $R_j$): $Tf(x)\in\lambda_n\sum_{P\in\mathcal S(R_j),P\ni x}\langle\!\langle f\rangle\!\rangle_{3P}\subset\lambda_n\sum_{P\in\mathcal S}\langle\!\langle f\rangle\!\rangle_{3P}\mathbf 1_{3P}(x)$ (Lemma M monotonicity, valid a.e. by
Lemma S applied to the sparse family $\{3P\}$). So $(\mathrm{PW}_n)(\lambda_n,3^{-d}/2)$ holds with the family $\{3P:P\in\mathcal S\}$, and
$\gamma^{\rm pw}_n(T)\le2\cdot3^d\lambda_n=2\cdot3^d\sqrt{\pi/2}\,c_*\,n$, with $c_*=c_*(d,\|T\|,c_K,\omega)$ independent of $n$. $\square$

(Compare P114, Lemma 3.2: there the $n$ coordinates are stopped separately with $\varepsilon=\delta/n$ and the box is compared with the John
ellipsoid, giving $n^2$. Here a single stopping time is run on $|Af|$ using the $\ell^2_n$-valued theory, whose constants are $n$-free; the only loss is
$\langle|Af|\rangle\le\sqrt{\pi/2}\,n$ in John position.)

---

## 5. Claim B3 — VALID: $\gamma^{1,1}_n(T)\le 2\cdot3^d\cdot\frac\pi2\,c_*C_0\;n\log(n+1)$

Cited: the $MM^*$ estimate (Figiel–Tomczak-Jaegermann 1979, Lewis 1979, Pisier 1982): every symmetric convex body $K\subset\mathbb R^m$ has a linear
image $\tilde K$ with $M(\tilde K)M^*(\tilde K)\le C_0\log(m+1)$, $C_0$ absolute. (Applied in $V\cong\mathbb R^m$ isometrically, $m\le n$.)

*Choice of frame ($\ell$-position).* For a cube $P$ with $f\not\equiv0$ on $3P$, $K=\langle\!\langle f\rangle\!\rangle_{3P}$, $V$, $m$ as before; choose $S\in GL(V)$ with
$M(S^{-1}K)M^*(S^{-1}K)\le C_0\log(m+1)$, and $A_P=S^{-1}\oplus I_{V^\perp}$; then $A_P^{-T}=S^*\oplus I_{V^\perp}$ and $P_VA_P^{-T}=S^*P_V$. The cubes $\mathcal P(P)$ depend on $f$ only.

*Step (form version).* Let $g\in L^\infty_c(\mathbb R^d;\mathbb R^n)$ and $L_P=\langle\!\langle g\rangle\!\rangle_P$. For a.e. $x\in P$, since $A_PD_P(x)\in V$,
$|D_P(x)\cdot g(x)|=|A_PD_P(x)\cdot P_VA_P^{-T}g(x)|\le c_*\Lambda\,|S^*P_Vg(x)|$, hence
$$\Big|\int_PD_P\cdot g\Big|\le c_*|P|\,\langle|S^{-1}f|\rangle_{3P}\,\langle|S^*P_Vg|\rangle_P=c_*|P|\,\tfrac\pi2(\mathbb E|\gamma_V|)^2\,M^*(S^{-1}K)\,M^*(S^*P_VL_P)$$
by (P4) twice (bodies $S^{-1}K$ and $S^*P_VL_P$, (P2)). For $a\in K$, $b\in L_P$: $|S^{-1}a\cdot S^*P_Vb|=|a\cdot P_Vb|=|a\cdot b|\le K\cdot L_P$ (as $a\in V$), so
$S^*P_VL_P\subset(K\cdot L_P)\,(S^{-1}K)^\circ_V$ and, by (P6), $M^*(S^*P_VL_P)\le(K\cdot L_P)\,M(S^{-1}K)$. With $(\mathbb E|\gamma_V|)^2\le m$ and (P5) ($L_P\subset3^d\langle\!\langle g\rangle\!\rangle_{3P}$):
$$\Big|\int_PD_P\cdot g\Big|\le\mu_n\,|3P|\,\langle\!\langle f\rangle\!\rangle_{3P}\cdot\langle\!\langle g\rangle\!\rangle_{3P},\qquad\mu_n:=\tfrac\pi2c_*C_0\,n\log(n+1).$$
(If $K\cdot L_P=0$ then $P_Vg=0$ a.e. on $P$ and the left side is $0$; if $f\equiv0$ on $3P$, $D_P=0$.)

*Iteration.* For $P\in\mathcal G_k$: $\int_PT(f\mathbf 1_{3P})\cdot g=\int_PD_P\cdot g+\sum_{P'\in\mathcal P(P)}\int_{P'}T(f\mathbf 1_{3P'})\cdot g$, the series converging absolutely because
$\int_{P'}|T(f\mathbf 1_{3P'})||g|\le\|g\|_\infty|P'|^{1/2}\|T\|\,\|f\|_\infty|3P'|^{1/2}=3^{d/2}\|T\|\|f\|_\infty\|g\|_\infty|P'|$. Inducting,
$\int_{Q_0}T(f\mathbf 1_{3Q_0})\cdot g=\sum_{k\le N}\sum_{P\in\mathcal G_k}\int_PD_P\cdot g+\rho_N$ with $|\rho_N|\le3^{d/2}\|T\|\|f\|_\infty\|g\|_\infty2^{-N-1}|Q_0|\to0$. Hence
$|\int_{Q_0}T(f\mathbf 1_{3Q_0})\cdot g|\le\mu_n\sum_{P\in\mathcal S(Q_0)}|3P|\langle\!\langle f\rangle\!\rangle_{3P}\cdot\langle\!\langle g\rangle\!\rangle_{3P}$.

*Global.* $\sum_k\langle Tf_k,g_k\rangle=\int Tf\cdot g=\sum_j\int_{R_j}T(f\mathbf 1_{3R_j})\cdot g$ (finitely many $R_j$ meet $\operatorname{supp}g$), so
$|\Lambda(f,g)|\le\mu_n\sum_{P\in\mathcal S}|3P|\,\langle\!\langle f\rangle\!\rangle_{3P}\cdot\langle\!\langle g\rangle\!\rangle_{3P}$ with $\{3P\}$ $\frac{3^{-d}}2$-sparse: $(\mathrm F^{1,1}_n)(\mu_n,3^{-d}/2)$, and
$\gamma^{1,1}_n(T)\le2\cdot3^d\mu_n=2\cdot3^d\cdot\frac\pi2c_*C_0\,n\log(n+1)$. $\square$

(Remarks. (1) With the John frame instead, the same step gives $\langle|Af|\rangle\langle|A^{-T}P_Vg|\rangle\le\frac\pi2n^{3/2}K\cdot L$, i.e. $n^{3/2}$; and B1(b)+B2 give $n^2$. The gain comes
from choosing the frame for the *product* $\langle|Af|\rangle\langle|A^{-T}P_Vg|\rangle$, which is at most $\frac\pi2(\mathbb E|\gamma_m|)^2M^*(AK)M(AK)\,K\cdot L$ for every frame $A$. (2) The frame and the
stopping cubes depend on $f$ only; $g$ enters only through the final Hölder-type bound, which is why a pointwise analogue is not obtained this way.)

[numerical] `code_blindB/b3_chain_check.py` (step functions, $N=10$ cells, random frames $A$, $n=2,3,4$, 3 trials each; $M^*$ by 4000 and $M$ by 600
Monte Carlo directions, the gauge by linear programming, $K\cdot L$ exact): (P4) $\langle|Af|\rangle=\sqrt{\pi/2}\,\mathbb E|\gamma|M^*(AK)$ agrees to $\le0.5\%$ (Monte Carlo error), and
$\langle|Af|\rangle\langle|A^{-T}g|\rangle\le\frac\pi2(\mathbb E|\gamma|)^2M^*(AK)M(AK)\,K\cdot L$ held in all 9 trials (ratios $0.27$–$0.84$). This only checks normalizations, not the $MM^*$ theorem.

---

## 6. Summary of verdicts (level 1; no comparison with the written proof was made, by the blindness rule)

| Claim | Verdict | Key idea of the reconstruction |
|---|---|---|
| B1(a) | VALID | Support functions: $h$ of the (a.e. compact, Lemmas M, S) Minkowski sum is $C\sum_{Q\ni x}\langle|\theta\cdot f|\rangle_Q$; separation theorem; dense set of $\theta$ + continuity handles the quantifier order. |
| B1(b) | VALID | Lemma G: put $\langle\!\langle g\rangle\!\rangle_Q$ in John position; $h_K(g)\le|g'|\,(K\cdot L)$ and $\langle|g'|\rangle=\sqrt{\pi/2}\,\mathbb E h_{L'}(\gamma)\le\sqrt{\pi/2}\,n$. |
| B2 | VALID, $\gamma^{\rm pw}_n\le2\cdot3^d\sqrt{\pi/2}\,c_*\,n$ | Lerner's grand-maximal stopping step run on the single $\ell^2_n$-valued function $A_Pf$ ($A_P$ = John frame of $\langle\!\langle f\rangle\!\rangle_{3P}$), $n$-free constants via $\ell^2_n\subset\ell^2$; loss only $\langle|A_Pf|\rangle_{3P}\le\sqrt{\pi/2}\,n$; $\{3P\}$ is $3^{-d}/2$-sparse. |
| B3 | VALID, $\gamma^{1,1}_n\le2\cdot3^d\frac\pi2c_*C_0\,n\log(n+1)$ | Same stopping step in the $\ell$-position frame; pair $A_P$ with $A_P^{-T}$ on $g$; $\langle|Af|\rangle\langle|A^{-T}P_Vg|\rangle\le\frac\pi2\,m\,M^*(AK)M(AK)\,K\cdot L\le\frac\pi2C_0\,n\log(n+1)\,K\cdot L$. |

Cited results and where $n$-independence is needed: (T1) weak (1,1) of $T\otimes I_H$, $H=\ell^2$, and (T2) of its maximal truncation (Cotlar), both applied
to the single operator on $\ell^2$ and restricted to $\ell^2_n$, hence $n$-free; scalar Hardy–Littlewood maximal theorem; Lebesgue differentiation; John's
theorem (exact $\sqrt m$); the $MM^*$ estimate (absolute $C_0$); Lerner's grand maximal truncation argument (reproved above in the vector form, Lemmas
L1–L3). $c_*=c_1\alpha+\beta$ with $c_1=4\cdot3^dC_1$, $\alpha=2^{d+3}3^d$, $\beta=2^{d+4}3^d(c_dC_M+C_\natural)$, $C_M=c_K(4\sqrt d)^d+\frac{2\cdot4^d}{\log2}\|\omega\|_{\rm Dini}$.

Caveats (none affects the verdicts): (i) in B1(a) "for a.e. $x$ and all $\theta$" requires the representative $T(\theta\cdot f):=\theta\cdot Tf$; with
$\theta$-dependent null sets the statement is equivalent (proved). (ii) Infinite Minkowski sums: all conventions agree a.e. (Lemma M). (iii) [numerical]
B1(b)'s factor $n$ is probably not sharp (worst ratios found $\approx\sqrt n$); not needed for the claim.
