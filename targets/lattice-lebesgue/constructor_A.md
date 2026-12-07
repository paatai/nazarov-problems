# N223 — constructor A: lattice reformulation, fibre arguments, coset restriction

Author: Curated by Paata Ivanisvili. Constructor A, first pass (2026-12-07), version 2 (annealing results and Example O numerics added in §8). Target: `NOTE.md` (statement (C), lattice form
(Q$^*_n$)). Mechanism assigned: positive direction for $n=2$ and natural classes, via fibre inequalities (Hanson Thm 1.2 = MPS in one
variable) and restriction to cosets of sublattices; plus the exact lattice reformulation of the general problem.

## 0. Summary

| # | statement | status | new? |
|---|---|---|---|
| T1 | For fixed $n$: (C) for all bounded $W\supset$ ball ⟺ (Q$^*_n$); if (Q$^*_n$) fails, (C) fails for $W=[0,1)^n\cup Z$, $Z\subset\mathbb Q^n$ countable. Also (C) in dim $n$ ⇒ (C) in dim $n-1$ | [proved] §2 | new as far as we can tell (elementary) |
| L2 | Coset monotonicity $\|c\,1_{a+\Gamma}\|_W\le\|c\|_W$; rescaling identity | [proved] §3 | standard (cf. Hanson, Lemma 3.4) |
| P3 | Convex $K\subset\mathbb R^n$ containing a ball of radius $\rho\ge64^{n-1}$: $\|\mathbb Z^n\cap K\|\ge\frac{C_0^n}{6^{n-1}n!}\ln^n(\rho/64^{n-1})$, uniform in position and diameter | [proved] §4 | Yudin's theorem (re-proof; the uniformity statement may be new, minor) |
| T4 | $n=2$, "fat extreme" condition (H) in one lattice direction ⇒ $\|\mathbb Z^2\cap(\lambda W+b)\|\ge\frac{C_0^2}{48\gamma}\ln^2\lambda$, $\lambda\ge\lambda_0$; $W$ need not contain a ball | [proved] §5 | new as far as we can tell |
| C4.1 | (H) holds for: $W$ star-shaped w.r.t. a disc; $\Omega\subset W\subset\bar\Omega$ with $\Omega$ a bounded Lipschitz domain (cone condition); polygons; polynomial cusps | [proved] §5 | Lipschitz / star-shaped classes new as far as we can tell |
| T4′ | $n\ge2$: $W\cap\{\pi\cdot x<\inf_W\pi\cdot x+s_0\}$ convex with interior points ⇒ $L_N(W)\ge c\ln^nN$ | [proved] §5 | new as far as we can tell |
| T5 | Protrusions on few hyperplanes: $\Lambda_N(W)\setminus NW_0$ covered by $p_N\le N^{1-\varepsilon}$ hyperplanes, $W_0$ convex (or (H), $n=2$) ⇒ $L_N(W)\ge c\,\varepsilon^n\ln^nN$ | [proved] §6 | new as far as we can tell |
| O | Smallest open case: square ∪ four polygonal flat cusps (§7); the missing lemma ML | open | — |
| N | Numerics (§8) | [numerical] | — |

Constants: $C_0=C_{\rm MPS}\in(0,1]$ is the absolute constant of the McGehee–Pigno–Smith inequality (F3). Nothing below uses its value.

## 1. Notation and cited facts

$e(t)=e^{2\pi it}$, $\mathbb T=\mathbb R/\mathbb Z$. For finitely supported $c:\mathbb Z^n\to\mathbb C$, $\|c\|_W=\int_{\mathbb T^n}|\sum_kc_ke(k\cdot x)|\,dx$;
for finite $A\subset\mathbb Z^n$, $F_A=\sum_{k\in A}e(k\cdot x)$, $\|A\|=\|1_A\|_W$. $\Lambda_\lambda(W)=\mathbb Z^n\cap\lambda W$, $L_\lambda(W)=\|\Lambda_\lambda(W)\|$.
$Q_N=\{0,\dots,N-1\}^n$.

- (F1) $\|A+b\|=\|A\|$ for $b\in\mathbb Z^n$ ($F_{A+b}=e(b\cdot x)F_A$).
- (F2) $\|UA\|=\|A\|$ for $U\in GL_n(\mathbb Z)$ ($F_{UA}(x)=F_A(U^{\mathsf T}x)$, and $x\mapsto U^{\mathsf T}x$ preserves Haar measure on $\mathbb T^n$).
  Also $U\Lambda_\lambda(W)=\Lambda_\lambda(UW)$. Every primitive $\pi\in\mathbb Z^n$ is the first row of some $U\in GL_n(\mathbb Z)$.
- (F3) [MPS, Ann. of Math. 113 (1981); stated as Thm 1.1 in Hanson, arXiv:2003.01561] For integers $a_1<\dots<a_m$ and $u_j\in\mathbb C$:
  $\int_0^1|\sum_ju_je(a_jt)|\,dt\ge C_0\sum_{j=1}^m|u_j|/j$. Consequently, for finite $A\subset\mathbb Z$, $\|A\|\ge C_0\sum_{j\le|A|}j^{-1}\ge C_0\ln(1+|A|)$.
  By conjugation ($t\mapsto-t$) the same holds with the reverse order.
- (F4) [Hanson, Thm 1.2] For finite $A\subset\mathbb Z\times\mathbb Z^{n-1}$ write $A=\bigcup_m\{m\}\times A_m$ and let $m_1<\dots<m_J$ be the $m$ with
  $A_m\ne\emptyset$. Then $\|A\|\ge C_0\sum_{j=1}^J\|A_{m_j}\|/j$ (norms of $A_{m_j}$ in $\mathbb Z^{n-1}$; for $n=1$ read $\|A_m\|=1$).
  Proof (Hanson): $F_A(t,y)=\sum_je(m_jt)F_{A_{m_j}}(y)$; apply (F3) in $t$ for fixed $y$; integrate in $y$. In particular, if $A_m=\emptyset$
  for $m<m_0$, then column $m_0+i$ has rank $\le i+1$ and $\|A\|\ge C_0\sum_{i\ge0}\|A_{m_0+i}\|/(i+1)$.
- (F5) One-sided Dirichlet kernel: $\|Q_N\|_{\mathbb Z}=\int_{\mathbb T}|\tfrac{\sin\pi Nt}{\sin\pi t}|\,dt\le\int_{\mathbb T}\min(N,\tfrac1{2\|t\|})\,dt=1+\ln N$.
- (F6) Sum–integral comparison used twice: if $g\ge0$ is nondecreasing on $[i_0,\infty)$, $i_0\ge1$ an integer, then
  $\sum_{i=i_0+1}^{I}\frac{g(i)}{i+1}\ge\frac13\int_{i_0}^{I}\frac{g(t)}{t}\,dt$ (for $t\in[i-1,i]$: $g(i)\ge g(t)$ and $i+1\le t+2\le3t$ since $t\ge1$).

## 2. Theorem 1 (lattice reformulation)

**Theorem 1.** Fix $n\ge1$. The following are equivalent.
(a) (C) in dimension $n$: every bounded $W\subset\mathbb R^n$ containing a closed ball of positive radius has $L_N(W)\ge c(W)\ln^nN$ for $N\ge N_0(W)$.
(a′) The same with real $\lambda\ge\lambda_0(W)$ in place of integers $N$.
(b) (Q$^*_n$): for every $C\ge1$ there are $c(C)>0$, $N_0(C)$ such that $\|R\|\ge c(C)\ln^nN$ whenever $N\ge N_0(C)$ and $Q_N\subset R\subset[-CN,CN]^n$.
Moreover, if (b) fails, then (a) fails for some $W=[0,1)^n\cup Z$ with $Z\subset\mathbb Q^n$ countable (so $W$ is Borel and
$|W\triangle[0,1)^n|=0$).

*Proof.* (a′)⇒(a) is trivial.

(b)⇒(a′). Let $\bar B(x_0,r)\subset W\subset[-D,D]^n$ ($D\ge r>0$). Put $\ell=2\lambda r/\sqrt n$, $M=\lfloor\ell\rfloor$, and
$b=\lceil\lambda x_0-\lambda r/\sqrt n\rceil$ (coordinatewise). The cube $\lambda x_0+[-\lambda r/\sqrt n,\lambda r/\sqrt n]^n\subset\lambda\bar B(x_0,r)$, and an interval of
length $\ell$ starting at $\alpha$ contains the $\lfloor\ell\rfloor$ integers $\lceil\alpha\rceil,\dots,\lceil\alpha\rceil+M-1$; hence $b+Q_M\subset\Lambda_\lambda(W)$. Also
$\Lambda_\lambda(W)\subset[-\lambda D,\lambda D]^n$ and $|b|_\infty\le\lambda D+1$, so $\Lambda_\lambda(W)-b\subset[-2\lambda D-1,2\lambda D+1]^n\subset[-CM,CM]^n$ with
$C=3D\sqrt n/r$, as soon as $\lambda\ge\sqrt n/r$ (then $M\ge\ell-1\ge\lambda r/\sqrt n$, so $CM\ge3\lambda D\ge2\lambda D+1$ when $\lambda D\ge1$). By (F1) and (b),
$L_\lambda(W)=\|\Lambda_\lambda(W)-b\|\ge c(C)\ln^nM\ge c(C)\ln^n(\lambda r/\sqrt n)\ge2^{-n}c(C)\ln^n\lambda$ for $\lambda$ large.

(a)⇒(b), contrapositive. Suppose (b) fails for some $C\ge1$: for every $\eta>0$ and $N_0$ there are $N\ge N_0$ and $R$ with $Q_N\subset R\subset[-CN,CN]^n$,
$\|R\|<\eta\ln^nN$. Given such $(N,R)$ with $N\ge4$, take a prime $p\in(N/2,N]$ (Bertrand). Then $Q_p\subset Q_N\subset R\subset[-2Cp,2Cp]^n$ and
$\|R\|<\eta\ln^nN\le2^n\eta\ln^np$. Hence we can choose primes $p_1<p_2<\cdots$ and sets $R_i$ with $Q_{p_i}\subset R_i\subset[-C'p_i,C'p_i]^n$, $C'=2C$, and
$\|R_i\|<i^{-1}\ln^np_i$. Put
$$Z=\bigcup_i\{k/p_i:\ k\in R_i\setminus p_i\mathbb Z^n\},\qquad W=[0,1)^n\cup Z\subset[-C',C']^n .$$
$W$ contains the closed ball of radius $1/3$ centred at $(\frac12,\dots,\frac12)$. Fix $i$ and $k\in\mathbb Z^n$. (i) $k/p_i\in[0,1)^n$ iff $k\in Q_{p_i}$. (ii) If
$k/p_i=k'/p_j$ with $j\ne i$ and $k'\in R_j\setminus p_j\mathbb Z^n$, then $p_jk=p_ik'$; as $\gcd(p_i,p_j)=1$, $p_j$ divides every coordinate of $k'$, a
contradiction. Hence $\Lambda_{p_i}(W)=Q_{p_i}\cup(R_i\setminus p_i\mathbb Z^n)=R_i\setminus E_i$ with $E_i=(R_i\cap p_i\mathbb Z^n)\setminus Q_{p_i}$, and
$|E_i|\le|p_i\mathbb Z^n\cap[-C'p_i,C'p_i]^n|\le(2C'+1)^n$. By the triangle inequality, $L_{p_i}(W)\le\|R_i\|+|E_i|<i^{-1}\ln^np_i+(2C'+1)^n$, so
$L_{p_i}(W)/\ln^np_i\to0$ and (a) fails for this $W$. ∎

**Corollary 1.1 (dimension descent).** (Q$^*_n$) ⇒ (Q$^*_{n-1}$) for $n\ge2$; hence (C) in dimension $n$ implies (C) in dimension $n-1$, and
$n=2$ is the base case. *Proof.* If $Q^{(n-1)}_N\subset R\subset[-CN,CN]^{n-1}$ and $\|R\|\le\eta\ln^{n-1}N$, then $R'=R\times\{0,\dots,N-1\}$ satisfies
$Q^{(n)}_N\subset R'\subset[-CN,CN]^n$ and $F_{R'}(x',x_n)=F_R(x')F_{\{0..N-1\}}(x_n)$, so $\|R'\|=\|R\|\,\|Q_N\|_{\mathbb Z}\le\eta\ln^{n-1}N(1+\ln N)\le2\eta\ln^nN$ by (F5). ∎

**Remarks.** (1) The counterexample set of Theorem 1 differs from a cube by a null set, so no method that compares $\Lambda_N(W)$ with
$\widehat{\chi_{NW}}$ can prove (C) in general; and closedness of $W$ is not reached by this construction (the closure of $Z$ may add lattice points),
so (C-reg) for closed $W$ is a separate question. (2) "Contains a ball" can be replaced by "contains a cube", and the shape of $W$ is irrelevant
beyond the two boxes. (3) The proof ties the box constant $C$ in (b) to the ratio $D/r$ of $W$: (b) for $C\ge3D\sqrt n/r$ gives (a) for $W$, and a
failure of (b) for $C$ gives a counterexample $W\subset[-2C,2C]^n$ containing a ball of radius $1/3$. Statement (b) gets stronger as $C$ grows.

## 3. Lemma 2 (coset restriction)

**Lemma 2.** Let $\Gamma\le\mathbb Z^n$ have finite index $q$, $a\in\mathbb Z^n$, $c$ finitely supported. Then $\|c\,1_{a+\Gamma}\|_W\le\|c\|_W$. In particular
$\|A\cap(a+\Gamma)\|\le\|A\|$. Moreover $\|A\cap(a+q\mathbb Z^n)\|=\|\{k\in\mathbb Z^n:a+qk\in A\}\|$.

*Proof.* Let $\Gamma^*=\{\theta\in\mathbb R^n:k\cdot\theta\in\mathbb Z\ \forall k\in\Gamma\}$; $\Gamma^*/\mathbb Z^n$ has $q$ elements and indexes the characters of $\mathbb Z^n/\Gamma$, so
$1_{a+\Gamma}(k)=q^{-1}\sum_{\theta\in\Gamma^*/\mathbb Z^n}e((k-a)\cdot\theta)$. Hence $\sum_kc_k1_{a+\Gamma}(k)e(k\cdot x)=q^{-1}\sum_\theta e(-a\cdot\theta)\sum_kc_ke(k\cdot(x+\theta))$, and
the triangle inequality and translation invariance of $dx$ give the inequality. For the identity: with $B=\{k:a+qk\in A\}$,
$F_{A\cap(a+q\mathbb Z^n)}(x)=e(a\cdot x)F_B(qx)$, and $x\mapsto qx$ is a surjective endomorphism of $\mathbb T^n$, hence measure preserving. ∎

For $A=\mathbb Z^n\cap X$ ($X\subset\mathbb R^n$) this reads $\|A\|\ge\|\mathbb Z^n\cap\tfrac1q(X-a)\|$: a coset restriction shrinks the set by $q$ and translates it.

## 4. Proposition 3 (convex bodies; Yudin's theorem via fibres)

Let $\phi_n(\rho)=\inf\{\|\mathbb Z^n\cap K\|:K\subset\mathbb R^n\text{ bounded convex},\ K\supset\text{a closed ball of radius }\rho\}$.

**Proposition 3.** $\phi_1(\rho)\ge C_0\ln(1+\rho)$ for $\rho\ge1$, and for $n\ge2$, $\rho\ge b_n:=64^{n-1}$:
$\phi_n(\rho)\ge a_n\ln^n(\rho/b_n)$, $a_n=C_0^n/(6^{n-1}n!)$.

*Proof.* $n=1$: an interval of length $2\rho\ge2$ contains $\ge\lfloor2\rho\rfloor\ge\rho$ integers; apply (F3).
Induction step, $n\ge2$ (with $b_1=1$, $a_1=C_0$, and $\phi_1(r)\ge C_0\ln r$ for $r\ge1$). Let $K\supset\bar B(x_0,\rho)$, $\rho\ge b_n$, $u_-=\inf_Kx_1$. Choose $w\in K$
with $w_1<u_-+\frac12$ and put $D'=x_{0,1}-w_1>\rho-\frac12\ge\rho/2$. Since $\mathrm{conv}(\{w\}\cup\bar B(x_0,\rho))\subset K$, for $0\le s\le D'$ the section
$K\cap\{x_1=w_1+s\}$ contains an $(n-1)$-ball of radius $\rho s/D'$ (the points $(1-\tau)w+\tau z$, $\tau=s/D'$, $z\in\bar B(x_0,\rho)$, $z_1=x_{0,1}$).
Let $m_0=\lceil u_-\rceil$; fibres $A_m=\{y:(m,y)\in K\}\cap\mathbb Z^{n-1}$ vanish for $m<m_0$, so $m_0+i$ has rank $\le i+1$. For $m=m_0+i$, $s=m-w_1\in(i-\frac12,i+1)$;
so for $1\le i\le D'-1$ the section contains a ball of radius $\ge\rho i/(2D')$ and $\|A_m\|\ge\phi_{n-1}(\rho i/(2D'))$. By (F4),
$$\|\mathbb Z^n\cap K\|\ge C_0\sum_{1\le i\le D'-1}\frac{\phi_{n-1}(\rho i/(2D'))}{i+1}.$$
Let $i_0=\lceil2b_{n-1}D'/\rho\rceil$ ($\ge1$), $I=\lfloor D'\rfloor-1$, $g(t)=\ln^{n-1}\frac{\rho t}{2D'b_{n-1}}$ (nondecreasing, $\ge0$ on $[i_0,\infty)$). The induction
hypothesis gives $\phi_{n-1}(\rho i/(2D'))\ge a_{n-1}g(i)$ for $i\ge i_0$. By (F6), the sum is $\ge\frac{a_{n-1}}3\int_{i_0}^I\frac{g(t)}tdt=\frac{a_{n-1}}{3n}[\ln^n\frac{\rho I}{2D'b_{n-1}}-\ln^n\frac{\rho i_0}{2D'b_{n-1}}]$.
Here $\frac{\rho i_0}{2D'b_{n-1}}\le1+\frac{\rho}{2D'b_{n-1}}\le2$, and $D'\ge\rho/2\ge32$ gives $I\ge D'/2$ and $I\ge i_0+1$ (as $i_0+1\le D'/16+2$). So
$\frac{\rho I}{2D'b_{n-1}}\ge\frac{\rho}{4b_{n-1}}\ge16$ and $\ln^n\frac{\rho}{4b_{n-1}}-\ln^n2\ge\frac12\ln^n\frac{\rho}{4b_{n-1}}\ge\frac12\ln^n\frac\rho{b_n}$. Hence
$\phi_n(\rho)\ge\frac{C_0a_{n-1}}{6n}\ln^n(\rho/b_n)=a_n\ln^n(\rho/b_n)$. ∎

**Corollary 3.1.** For every bounded convex $W\subset\mathbb R^n$ containing a ball of radius $r$, every real $\lambda\ge b_n/r$ and every $b\in\mathbb R^n$:
$\|\mathbb Z^n\cap(\lambda W+b)\|\ge a_n\ln^n(\lambda r/b_n)$. (Yudin's lower bound; the constant depends only on $n$ and $r$, not on the diameter.)
Sharpness of the order: the cube of side $2\rho$ has norm $\le(1+\ln(2\rho+1))^n$ by (F5).

## 5. Theorem 4 (a fat extreme in one lattice direction, $n=2$)

**Condition (H)** for bounded $W\subset\mathbb R^2$ and primitive $\pi\in\mathbb Z^2$: with $u_-=\inf_W\pi\cdot x$, there are $\kappa\in(0,1]$, $\gamma\ge1$, $s_0\in(0,1]$ such that
for every $s\in(0,s_0]$ the set $W\cap\{\pi\cdot x=u_-+s\}$ contains a segment of length $\ge\kappa s^\gamma$.

**Theorem 4.** If $W$ satisfies (H), then for all real $\lambda\ge\lambda_0(\kappa,\gamma,s_0,|\pi|)$ and all $b\in\mathbb R^2$:
$\|\mathbb Z^2\cap(\lambda W+b)\|\ge\frac{C_0^2}{48\gamma}\ln^2\lambda$. ($W$ need not contain a ball.)

*Proof.* Let $\Lambda=\mathbb Z^2\cap(\lambda W+b)$ and $\Lambda^{(m)}=\{k\in\Lambda:\pi\cdot k=m\}$. By (F2) (with $U$ having first row $\pi$) and (F4),
$\|\Lambda\|\ge C_0\sum_j\|\Lambda^{(m_j)}\|/j$ over the nonempty fibres in increasing order of $m$. A fibre lies on the lattice line $\pi\cdot k=m$, whose lattice points
are spaced $|\pi|$ apart; its norm equals the 1D norm of its parameter set, so $\|\Lambda^{(m)}\|\ge C_0\ln(1+|\Lambda^{(m)}|)$ by (F3). Put $\mu=\lambda u_-+\pi\cdot b$,
$m_0=\lceil\mu\rceil$; fibres vanish for $m<m_0$, so $m=m_0+i$ has rank $\le i+1$, and $m$ corresponds to depth $s=(m-\mu)/\lambda\in[i/\lambda,(i+1)/\lambda)$. If
$i+1\le s_0\lambda$, (H) gives a segment of length $\ge\lambda\kappa s^\gamma\ge\kappa\lambda^{1-\gamma}i^\gamma$ on the line $\pi\cdot k=m$ inside $\lambda W+b$, hence
$|\Lambda^{(m)}|\ge\lfloor y_i\rfloor$, $y_i=\kappa\lambda^{1-\gamma}i^\gamma/|\pi|$, and $\ln(1+\lfloor y_i\rfloor)\ge\ln y_i$ when $y_i\ge1$. Now $y_i\ge1$ iff $i\ge i_*:=(|\pi|/\kappa)^{1/\gamma}\lambda^{1-1/\gamma}$,
and $i_*\ge1$ for $\lambda\ge1$. With $i_1=\lceil i_*\rceil\le2i_*$, $I=\lfloor s_0\lambda\rfloor-1$ and (F6) applied to $g(t)=\gamma\ln(t/i_*)$:
$$\|\Lambda\|\ge C_0^2\sum_{i=i_1+1}^{I}\frac{\gamma\ln(i/i_*)}{i+1}\ge\frac{C_0^2\gamma}{6}\Big[\ln^2\frac{I}{i_*}-\ln^22\Big].$$
For $s_0\lambda\ge4$, $I\ge s_0\lambda/2$, so $\ln\frac I{i_*}\ge\frac1\gamma\ln\frac{\lambda\kappa s_0^\gamma}{2^\gamma|\pi|}\ge\frac1{2\gamma}\ln\lambda$ once $\lambda\ge(2^\gamma|\pi|/(\kappa s_0^\gamma))^2$; then also
$I\ge i_1+1$ for $\lambda$ large, and $\|\Lambda\|\ge\frac{C_0^2\gamma}6[\frac{\ln^2\lambda}{4\gamma^2}-\ln^22]\ge\frac{C_0^2}{48\gamma}\ln^2\lambda$ once $\ln^2\lambda\ge8\gamma^2\ln^22$. ∎

**Corollary 4.1.** Each of the following bounded $W\subset\mathbb R^2$ satisfies (H) (with $\gamma=1$ in (a)–(c)) in every lattice direction, hence
$L_\lambda(W)\ge\frac{C_0^2}{48\gamma}\ln^2\lambda$ for $\lambda\ge\lambda_0(W)$, uniformly in translations:
(a) $W$ star-shaped with respect to every point of a closed disc $\bar B(x_0,r)\subset W$;
(b) $\Omega\subset W\subset\bar\Omega$ for a bounded Lipschitz domain $\Omega$ (more generally: an open cone of fixed aperture and height with vertex at a point of
$\bar W$ minimising $\pi\cdot x$ lies in $W$);
(c) polygons in the sense of [NP] (closed, bounded, equal to the closure of their interior, boundary a finite union of segments);
(d) $W$ whose extreme (in some lattice direction $\pi$) is the tip of a cusp $\{x:\pi\cdot x=u_-+s,\ \text{transversal coordinate}\in[g_1(s),g_2(s)]\}$, $0<s\le s_0$, with
$g_2-g_1\ge\kappa s^\gamma$ (polynomial cusp of order $\gamma$).

*Proof.* (a) Let $d=\pi\cdot x_0-u_-\ge r|\pi|$, $s\in(0,\min(1,d/2)]$. Pick $w\in W$ with $\pi\cdot w<u_-+s/2$. The segment $\sigma=\{z\in\bar B(x_0,r):\pi\cdot z=\pi\cdot x_0\}$ has
length $2r$, and $\{(1-\tau)w+\tau z:z\in\sigma\}\subset W$ for $\tau\in[0,1]$. Choosing $\tau=\frac{u_-+s-\pi\cdot w}{\pi\cdot x_0-\pi\cdot w}\in[\frac s{2d},1]$ puts this segment, of length
$2r\tau\ge rs/d$, on the line $\pi\cdot x=u_-+s$. So (H) holds with $\gamma=1$, $\kappa=\min(1,r/d)$, $s_0=\min(1,d/2)$.
(b) $\bar\Omega$ is compact, so $u_-=\inf_W\pi\cdot x=\min_{\bar\Omega}\pi\cdot x$ is attained at some $v\in\partial\Omega$. A bounded Lipschitz domain has the uniform cone
property (e.g. Grisvard, *Elliptic problems in nonsmooth domains*, Thm 1.2.2.2): there is an open circular cone $v+\Gamma$, $\Gamma=\{t\omega:0<t<h,\ \angle(\omega,\nu)<\theta/2\}$,
contained in $\Omega$. Since $\Omega\subset\{\pi\cdot x\ge u_-\}$, every $\omega$ with $\angle(\omega,\nu)<\theta/2$ has $\pi\cdot\omega\ge0$, so the sub-cone of aperture $\theta/2$ about $\nu$
consists of directions with $\pi\cdot\omega\ge|\pi|\sin(\theta/4)$. For $0<s<h|\pi|\sin(\theta/4)$, the points $v+\frac{s}{\pi\cdot\omega}\omega$ over that sub-cone form a segment on the line
$\pi\cdot x=u_-+s$, inside $v+\Gamma$; its endpoints are at distance $\ge s/|\pi|$ from $v$ and subtend the angle $\theta/2$ at $v$, so its length is $\ge\frac{2s}{|\pi|}\sin\frac\theta4$
(a triangle with two sides $\ge\rho$ and included angle $\varphi$ has third side $\ge2\rho\sin\frac\varphi2$). So (H) holds with $\gamma=1$.
(c) The minimum of $\pi\cdot x$ over $W$ is attained at a vertex $v$ or along a side contained in $\{\pi\cdot x=u_-\}$; near such a point $W$ coincides with a finite union of
closed sectors of positive angle (resp. contains a rectangle), which gives (H) with $\gamma=1$ by the computation in (b).
(d) is (H) by definition. ∎

Comments. (i) In (a)–(d) the set may be arbitrary away from one extreme point; only one lattice direction and one side are used.
(ii) (c) re-proves the polygon lower bound recalled in [NP §0 item 1)], for real $\lambda$ and arbitrary translates.
(iii) Known results already give power growth for domains with a $C^2$ boundary arc of non-zero curvature (Liflyand Thm 1.3); what (b) adds are
Lipschitz domains without such arcs and not polygons (e.g. boundaries with infinitely many corners, or $C^1$ boundaries with curvature $0$ a.e.).

**Theorem 4′ ($n\ge2$, locally convex extreme).** Let $W\subset\mathbb R^n$ be bounded, $\pi$ primitive, $u_-=\inf_W\pi\cdot x$, and suppose
$W_-:=W\cap\{\pi\cdot x<u_-+s_0\}$ is convex and contains a ball $\bar B(x_1,r_1)$. Then $L_\lambda(W)\ge c\ln^n\lambda$ for $\lambda\ge\lambda_0$, uniformly in translations, with
$c=c(n,\pi)>0$.
*Proof.* Take $U\in GL_n(\mathbb Z)$ with first row $\pi$; $UW_-$ is convex and contains a ball of radius $r_1/\|U^{-1}\|$, and the fibres of $U\Lambda_\lambda(W)$ with first
coordinate $m<\lambda(u_-+s_0)+\pi\cdot b$ are exactly the lattice points of the sections of $\lambda UW_-+Ub$. Run the proof of Proposition 3 on these fibres only (the depths
used there are $\le D'\le\lambda(\pi\cdot x_1-u_-)<\lambda s_0$), with Proposition 3 in dimension $n-1$ for the fibres. ∎

## 6. Theorem 5 (protrusions on few hyperplanes are removable)

**Theorem 5.** Let $W_0\subset W\subset\mathbb R^n$, $W$ bounded, and suppose $\|\mathbb Z^n\cap(tW_0+b)\|\ge\Phi(t)$ for all $t\ge t_0$, $b\in\mathbb R^n$. If for an integer $N$ the
set $\Lambda_N(W)\setminus NW_0$ is contained in the union of $p$ affine hyperplanes, then $L_N(W)\ge\Phi(N/q)$ for every prime $q>p$ with $N/q\ge t_0$.

*Proof.* Let $H$ be one of the hyperplanes and $S=H\cap\mathbb Z^n\ne\emptyset$, $k_0\in S$. $V=\mathrm{span}_{\mathbb R}(S-k_0)$ is spanned by integer vectors and has dimension $\le n-1$,
so $V^\perp$ contains a primitive $\pi_H\in\mathbb Z^n$, and $S\subset\{k:\pi_H\cdot k=m_H\}$, $m_H=\pi_H\cdot k_0$. Since $\pi_H$ is primitive, $\pi_H\not\equiv0\pmod q$, and the
residues of $\{k:\pi_H\cdot k=m_H\}$ lie in an affine hyperplane of $\mathbb F_q^n$, which has $q^{n-1}$ elements. The $p$ hyperplanes cover at most $pq^{n-1}<q^n$
residues, so some $a\in\mathbb Z^n$ has $(a+q\mathbb Z^n)\cap\Lambda_N(W)\subset NW_0$, i.e. $(a+q\mathbb Z^n)\cap\Lambda_N(W)=(a+q\mathbb Z^n)\cap\Lambda_N(W_0)$. By Lemma 2,
$L_N(W)\ge\|(a+q\mathbb Z^n)\cap\Lambda_N(W_0)\|=\|\mathbb Z^n\cap(\frac NqW_0-\frac aq)\|\ge\Phi(N/q)$. ∎

**Corollary 5.1.** Let $p_N$ be the least number of affine hyperplanes covering $\Lambda_N(W)\setminus NW_0$, and suppose $p_N\le N^{1-\varepsilon}$ for large $N$.
(i) If $W_0$ is convex and contains a ball of radius $r$: $L_N(W)\ge a_n\ln^n(\frac{rN}{(2p_N+2)b_n})\ge\frac{a_n\varepsilon^n}{2}\ln^nN$ for large $N$ (Proposition 3,
Bertrand's postulate: a prime $q\in(p_N,2p_N+2]$).
(ii) $n=2$ and $W_0$ satisfies (H): $L_N(W)\ge\frac{C_0^2\varepsilon^2}{48\gamma}\ln^2N\cdot(1-o(1))$ (Theorem 4).
Examples: $W$ = disc (or any set as in Corollary 4.1) ∪ arbitrary subsets of finitely many lines (here $p_N$ is bounded, and the protrusions may
have Wiener norm as large as $N^{1/2}$, so the triangle inequality does not apply); $W_0$ ∪ arbitrary subsets of $\bigcup_{j\ge1}\{x_2=1/j\}$
($p_N\le d(N)=N^{o(1)}$); in $\mathbb R^n$, a convex body ∪ arbitrary subsets of finitely many hyperplanes.

## 7. What remains: obstructions and the smallest open case

**Why fibres plus cosets do not suffice.** The two mechanisms above need, after a coset restriction, one lattice direction in which the fibres grow
polynomially from an extreme. Both fail for protrusions that are two-dimensional but sub-polynomially thin at their tips.

*Example O (smallest open case found).* $W_O=[0,1]^2\cup\bigcup_{\nu=1}^4T_\nu$, where $T_1=\{(2-s,y):0<s\le1,\ |y-\frac12|\le g(s)\}$ (tip at $(2,\frac12)$, base
on the right side of the square) and $T_2,T_3,T_4$ are its images under the rotations by $\pi/2,\pi,3\pi/2$ about $(\frac12,\frac12)$, with $g$ the piecewise-linear
interpolation of $s\mapsto e^{-1/s}$ at the nodes $s=1/j$, $j\ge1$ (so $\partial W_O$ consists of countably many segments; no boundary arc has non-zero curvature).
- Since $0<g(s)<s$ on $(0,1]$, $W_O$ lies in the diamond $|x-\frac12|+|y-\frac12|\le\frac32$ and meets its boundary only at the four tips, which are its vertices.
  Hence in every direction both extremes of $W_O$ are cusp tips, and the sections at depth $s$ from a tip have length $O(g(s))$. So (H) fails in every
  direction, because $g(s)=o(s^\gamma)$ for every $\gamma$.
- Heuristic count [not proved], with $L=\ln N$. In direction $e_1$ the column at depth $i$ from a tip has about $2Ng(i/N)\approx2Ne^{-N/i}$ points. So the
  nonempty columns start at depth $\approx N/L$, and the column of rank $j$ (an interval) has Wiener norm $\asymp L-\frac{L}{1+jL/N}$. The fibre sum in
  (F4) is then $\asymp\sum_{j\le N}\frac{L^2/N}{1+jL/N}\asymp L\ln L$. A similar count applies in every fixed lattice direction. A coset restriction modulo
  $q\le N^{1-\delta}$ leaves $\mathbb Z^2\cap(\frac NqW_O-\frac aq)$, a translated dilate by $\lambda=N/q\ge N^\delta$, for which the count gives $\asymp\ln\lambda\ln\ln\lambda$.
  So neither Theorem 4 nor Theorem 5 applies, and neither do Yudin's theorem, the polygon bound or Liflyand Thm 1.3. (Taking $W_0$ in Theorem 5 to be $W_O$ with the cusps cut where their width is $\delta$ does not help: covering the cut tips takes
  $\asymp\delta N$ lines, and a restriction modulo $q\gtrsim\delta N$ shrinks the cut ends to fewer than one lattice point.)
- The triangle inequality does not apply either: each cusp's lattice set has Wiener norm of order $\ln^2N$ (its wide end is a fat extreme for the cusp alone).
- (C) for $W_O$ is open; numerics in §8 test it.

**Smallest missing lemma (ML).** *Let $A\subset\mathbb Z^2$ be finite, $A=\bigcup_m\{m\}\times A_m$, and let $I\subset\mathbb Z$ be an interval of $N$ consecutive integers with
$A_m\supset J$ for all $m\in I$, where $J$ is an interval of $N$ integers. Suppose that $A\subset[-CN,CN]^2$. Then $\|A\|\ge c(C)\ln^2N$.*
This is exactly (Q$^*_2$) (Theorem 1), restated to show where (F4) loses: the weights $1/\mathrm{rank}$ waste the $\ln N$ coming from the columns in $I$ whenever
$\gtrsim N^{1-o(1)}$ nonempty columns precede $I$ from both sides — in every lattice direction. A proof must show that numerous preceding columns
cannot cancel the $\ln^2N$ of the block $I\times J$ unless they themselves carry Wiener norm $\gtrsim\ln^2N$.
A possible route, not pursued. Consider a weighted-rank form of (F3) for $a_1<a_2<\cdots$ and complex $u_j$:
$\int_0^1|\sum_ju_je(a_jt)|\,dt\ge c\sum_j|u_j|^2/(|u_j|+\sum_{i<j}|u_i|)$. When all $|u_j|=1$ it is (F3) up to constants. Applied pointwise in the
other variable, as in the proof of (F4), it would discount preceding columns in proportion to their size rather than their number.
[not checked]: whether this inequality holds, and whether it suffices for Example O. A rough count suggests it does not, because the preceding cusp
columns are not small.

## 8. Numerics [numerical]

Code: `code_A/wiener.py` (Wiener norm by FFT on an $M\times M$ grid; mean of $|F|$ on the grid; error estimated by doubling $M$),
`code_A/search.py` (greedy single-point flips), `code_A/anneal2.py` (annealing with point, segment and rectangle flips).
Grid check: $\|Q_N\|$ for $N=8,16,32,64$ equals $3.347,4.450,5.709,7.126$ (grid change $\le1.3\%$), consistent with $\|Q_N\|=\|D_N\|_1^2$.

Local search for (Q$^*_2$), $Q=[0,N)^2\subset R\subset[-hN,(1+h)N)^2$:

| $N$ | $h$ | $\|Q_N\|$ | best found from start "square" | from "full box" | from "random" |
|---|---|---|---|---|---|
| 8 | 0.5 | 3.355 | 3.355 | 3.938 | 6.97 |
| 12 | 0.5 | 3.983 | 3.983 | 5.17 | 10.0 |
| 16 | 0.5 | 4.462 | 4.462 | 5.71 | 12.9 |
| 24 | 0.5 | 5.182 | 5.182 | 6.52 | 19.0 |
| 8, 12, 16 | 1.0 | 3.357, 3.985, 4.464 | unchanged | 3.53, 5.94, 6.02 | 10.2, 15.9, 20.3 |

Under single flips the square is a strict local minimum, and greedy descent from the other starts ends above $\|Q_N\|$.

Annealing (`anneal2.py`; 400000 moves, temperature $1.0\to0.01$; moves: point flips, flips of lattice segments in the directions
$(1,0),(0,1),(1,\pm1),(1,2),(2,1)$, and flips of rectangles, all avoiding $Q$; greedy polish at the end; grid factor 4, final values at factor 8/16).
For $h=0.5$, $N=8,12,16,24,32$, and for $h=1$, $N=8,12,16,24$, the best set found was $R=Q_N$ itself ($|R|=N^2$) in every run. No superset with
smaller Wiener norm was found. Logs: `code_A/anneal_h05.log`, `code_A/anneal_h10.log`.

Example O (`code_A/cusps.py`, table in `code_A/cusps_results.txt`). Here the "square" is the closed square $[0,N]^2$. "Flat" means $W_O$; "linear" means
the square with four triangular cusps of half-width $0.3s$ (these satisfy (H)). $H_{e_1}=\min_{\pm}\sum_j\|A_{m_j}\|/j$ is the fibre sum of (F4)
without $C_0$, in direction $e_1$, minimised over the two ends. The grid factor is 8 for $N\le64$ and 4 above; factors 4 and 8 agree to $0.05\%$ at
$N=64,128$.

| $N$ | $L_N$(square) | $L_N(W_O)$ | $L_N$(linear) | $H_{e_1}$(square) | $H_{e_1}(W_O)$ | $H_{e_1}$(linear) | $\ln^2N$ |
|---|---|---|---|---|---|---|---|
| 16 | 4.57 | 8.55 | 8.58 | 7.35 | 6.29 | 6.50 | 7.69 |
| 32 | 5.79 | 12.16 | 11.84 | 9.84 | 7.58 | 8.22 | 12.01 |
| 64 | 7.19 | 16.49 | 15.96 | 12.76 | 9.01 | 10.14 | 17.30 |
| 128 | 8.75 | 22.43 | 20.83 | 16.10 | 10.46 | 12.25 | 23.54 |
| 256 | 10.47 | 30.87 | 26.23 | 19.84 | 11.95 | 14.56 | 30.75 |
| 384 | 11.55 | 36.94 | 29.59 | 22.22 | 12.83 | 16.00 | 35.41 |

Reading. $L_N(W_O)/\ln^2N$ stays between $0.95$ and $1.11$, and $L_N(W_O)>L_N(\text{square})$ for all $N$, consistent with (C) for $W_O$. The fibre
sum for $W_O$ is $\approx2.16\ln N$ throughout ($H_{e_1}(W_O)/\ln N\in[2.15,2.27]$). The fibre sums for the square and the linear cusps grow faster:
their increments per doubling of $N$ increase. This matches the count in §7: the one-direction bound loses a factor of order $\ln N/\ln\ln N$ on
$W_O$, while the true norm does not drop. The range of $N$ is far too small to separate $\ln N$ from $\ln N\ln\ln N$, or to estimate exponents of
$\ln N$. This is evidence only (small $N$; local search; one family).
