Curated by Paata Ivanisvili

# N058: a direct proof that the square function bounds all singular integrals, for dimensions 0 < s ≤ 1 (target `square-function-sio-direct`, constructor A)

Problem: N058, the question after Theorem 1.3 of B. Jaye, F. Nazarov, X. Tolsa, Adv. Math. 339 (2018), 60–112 ([JNT18], arXiv:1612.04754, §1.3; sheet `problems/N058-*/problem.tex`): "Proving that (iii) implies (ii) or (ii) implies (i) without going through (iv) appears to be non-trivial. (At least we do not know how to do that.)"
Times (PT): begun 01:02 on 22 December 2026; see the end of the file.

**Status: PROVED for $0<s\le1$, all dimensions $d\ge2$.** For a non-atomic, locally finite measure $\mu$ on $\mathbb R^d$ and $0<s\le1$: if the square function $\mathcal S_\mu$ of [JNT18] is bounded on $L^2(\mu)$ (condition (iii)), then all singular integrals with smooth odd $s$-dimensional kernels are bounded on $L^2(\mu)$ (condition (i)).
The proof is direct: the Wolff energy and the Jones energy (condition (iv)) do not occur, and no approximation by planes, graphs or corona decompositions is used. Together with the trivial implication (i)⇒(ii) and the standard random sign argument (ii)⇒(iii), this gives direct proofs of *all* implications between (i), (ii), (iii) in this range; in particular both
implications asked for, (iii)⇒(ii) and (ii)⇒(i). For $s=1$ the argument contains a new proof of Tolsa's theorem (2004) that the boundedness of the Cauchy transform implies the boundedness of all odd one-dimensional singular integrals.
**Not claimed:** anything for $s>1$. No computer assistance is used in the proof (three short scripts with numerical sanity checks are in `code_A/`).

**Origin of the ideas.** The case $0<s<1$ (Sections 3, 4) was proposed in `LEAD_null_forms.md` (coordinator's lead, 01:10 PT); it is checked, completed and written out here. The use of null forms is also from that lead and from `targets/riesz-square-function/`. The case $s=1$ (Sections 5–11) is new in this file; it does not use the linear programme of the lead.

---

## 1. Statements

**Conventions.** $d\ge2$, $0<s\le1$. *Measure* means positive Borel measure on $\mathbb R^d$, finite on bounded sets. A measure $\nu$ has *growth* $\Lambda$ if $\nu(B(x,r))\le\Lambda r^s$ for all $x\in\mathbb R^d$, $r>0$. $\varphi:[0,\infty)\to[0,\infty)$ is a fixed bounded Borel function with bounded support and $\varphi\ge1$ on $[0,1)$
(in [JNT18]: smooth, non-increasing, $\varphi=1$ on $[0,1)$, $\varphi=0$ on $[2,\infty)$). For a finite measure $\nu$ and for $f\in L^2(\mu)$
$$R_t\nu(x)=\int\frac{x-y}{t^{s+1}}\varphi\Big(\frac{|x-y|}t\Big)d\nu(y),\qquad S_\nu(x)^2=\int_0^\infty|R_t\nu(x)|^2\frac{dt}t,\qquad \mathcal S_\mu f=\Big(\int_0^\infty|R_t(f\mu)|^2\frac{dt}t\Big)^{1/2}.$$
For $K:\mathbb R^d\setminus\{0\}\to\mathbb R$ and $\delta>0$: $T_{K,\delta}\nu(x)=\int_{|x-y|>\delta}K(x-y)d\nu(y)$. The class $\mathcal K(s,M)$ consists of the odd $K\in C^M(\mathbb R^d\setminus\{0\})$ with $|\partial^\alpha K(x)|\le|x|^{-s-|\alpha|}$ for $|\alpha|\le M$.
$C$ denotes constants that depend only on $d,s,\varphi$, unless other dependences are indicated.

> **Theorem 1.** Let $0<s\le1$, let $\mu$ be a measure without atoms, and let $\mathcal S_\mu$ be bounded on $L^2(\mu)$ with norm $N$. Then
> (a) $\mu(B(x,r))\le CNr^s$ for all $x$, $r$;
> (b) there is $M=M(d)$ ($M=1$ if $s<1$) such that $\int_Q|T_{K,\delta}(\mathbf 1_Q\mu)|^2d\mu\le CN^2\mu(Q)$ for all cubes $Q$, $\delta>0$, $K\in\mathcal K(s,M)$;
> (c) for every $K\in\mathcal K(s,M)$ the operators $f\mapsto T_{K,\delta}(f\mu)$ are bounded on $L^2(\mu)$ uniformly in $\delta>0$.
>
> **Theorem 2 (the inequality behind it).** Let $0<s\le1$ and let $\nu$ be a finite measure with growth $\Lambda$. For all $\delta>0$ and $K\in\mathcal K(s,M)$
> $$\int|T_{K,\delta}\nu|^2d\nu\ \le\ C\Big(\int S_\nu^2\,d\nu+\Lambda^2\nu(\mathbb R^d)\Big).$$
>
> **Theorem 3 ($s=1$: from one kernel to all).** Let $s=1$, let $\nu$ be a finite measure with growth $\Lambda$, and $R_\delta\nu(x)=\int_{|x-y|>\delta}\frac{x-y}{|x-y|^2}d\nu(y)$. For all $\delta>0$, $K\in\mathcal K(1,M)$
> $$\int|T_{K,\delta}\nu|^2d\nu\le C\Big(\int|R_\delta\nu|^2d\nu+\Lambda^2\nu(\mathbb R^d)\Big).$$
> Hence, if $\mu$ has no atoms and the Riesz transform $R^1_\mu$ (for $d=2$: the Cauchy transform) is bounded on $L^2(\mu)$, then all $T_{K,\delta}$, $K\in\mathcal K(1,M)$, are bounded on $L^2(\mu)$ uniformly in $\delta$.

(c) is condition (i) of the source: a kernel with $|\partial^\alpha K|\le C_\alpha|x|^{-s-|\alpha|}$ is a multiple of an element of $\mathcal K(s,M)$. The only external theorem used is the non-homogeneous $T1$ theorem of Nazarov, Treil and Volberg (for (c); Section 12).

### Claim ledger
| claim | status |
|---|---|
| Theorem 1 (a) | [proved], Section 2 |
| Theorem 2, Theorem 1 (b) for $0<s<1$ | [proved], Sections 3, 4 |
| Theorem 2, Theorem 1 (b), Theorem 3 for $s=1$ | [proved], Sections 3, 5–11 |
| Theorem 1 (c) | [proved], uses the $T1$ theorem, Section 12 |
| $s>1$ | not claimed (Section 13) |

### Notation for triples
For distinct $x,y,z$: $p=|x-y|$, $q=|x-z|$, $r=|y-z|$; $\omega_y=\frac{y-x}{|y-x|}$, $\omega_z=\frac{z-x}{|z-x|}$, $\cos\theta=\omega_y\cdot\omega_z$ ($\theta=\theta_x\in[0,\pi]$ is the angle at $x$). $\mathsf K_s(u)=u|u|^{-s-1}$. A *form* is a function $F(x;y,z)$ of triples (always symmetric in $y,z$), and
$$\operatorname{Sym}F(x,y,z)=F(x;y,z)+F(y;z,x)+F(z;x,y).$$
$U_\delta$ is the set of triples with $p,q,r>\delta$. By dyadic annuli, for a measure with growth $\Lambda$ and $\kappa>0$ (constants depend on $\kappa$),
$$\int_{|x-y|\le\rho}|x-y|^{-s+\kappa}d\nu(y)\le C\Lambda\rho^\kappa,\qquad\int_{|x-y|>\rho}|x-y|^{-s-\kappa}d\nu(y)\le C\Lambda\rho^{-\kappa}. \tag{1.1}$$

**(1.2)** *Let $\nu$ be finite with growth $\Lambda$ and $|F(x;y,z)|\le(pq)^{-s}$. Then $\iiint_{p,q>\delta}F\,d\nu^3=\frac13\iiint_{U_\delta}\operatorname{Sym}F\,d\nu^3+O(\Lambda^2\nu(\mathbb R^d))$.*
*Proof.* $F$ is bounded on $\{p,q>\delta\}$ and $\nu$ is finite, so everything converges absolutely, and $U_\delta$ is symmetric. The error is at most $\iiint_{p,q>\delta,\,r\le\delta}(pq)^{-s}d\nu^3$. If $p>2\delta$, then $q\ge p/2$ and the integral over $z$ is $\le Cp^{-2s}\Lambda\delta^s$; by (1.1) the integral over $y$ gives $C\Lambda^2$.
If $\delta<p\le2\delta$, the integrand is $\le\delta^{-2s}$ and the integrals over $z$, $y$ are $\le C\Lambda\delta^s$ each. $\square$
In particular $\int|T_{K,\delta}\nu|^2d\nu=\iiint_{p,q>\delta}K(x-y)K(x-z)d\nu^3$ is of this kind for $K\in\mathcal K(s,0)$.

---

## 2. Growth (Theorem 1(a))

*Claim. There is $C_1=C_1(d,s)$ and an integer $m=m(s)$ such that for every cube $Q$ of side $\ell$ and $0<\kappa\le\frac12$: if $A(Q):=\mu(Q)\ell^{-s}>C_1\kappa^{-1/2}N$, then there is a cube $Q'$ of side $3\ell/m$ that meets $Q$, with $\mu(Q'\cap Q)\ge(1-\kappa)\mu(Q)$.* (Cubes are half-open.)
*Proof.* Let $m\ge6$ with $(m/3)^s\ge4$. Divide $Q$ into $m^d$ equal cubes of side $\ell/m$; let $Q_1$ be one with the largest measure, so $\mu(Q_1)\ge m^{-d}\mu(Q)$, and let $Q'$ be the cube of side $3\ell/m$ concentric with $Q_1$. If $\mu(Q\setminus Q')>\kappa\mu(Q)$, there is one of the small cubes, $Q_2\not\subset Q'$, with $\mu(Q_2)\ge\kappa m^{-d}\mu(Q)$. For some
coordinate $i$ the projections of $Q_1$ and $Q_2$ have distance $\ge\ell/m$. So for $x\in Q_2$ the numbers $(x-y)_i$, $y\in Q_1$, have the same sign and modulus $\ge\ell/m$. For $\sqrt d\,\ell<t<2\sqrt d\,\ell$ we have $\varphi(|x-y|/t)\ge1$; hence $|R_t(\mathbf 1_{Q_1}\mu)(x)|\ge\frac\ell m(2\sqrt d\,\ell)^{-s-1}\mu(Q_1)$ and
$\mathcal S_\mu\mathbf 1_{Q_1}(x)^2\ge c\,\ell^{-2s}\mu(Q_1)^2$ on $Q_2$ with $c=c(d,s)$. Therefore $N^2\mu(Q_1)\ge c\,\ell^{-2s}\mu(Q_1)^2\mu(Q_2)$, so $N^2\ge c\,\kappa m^{-2d}A(Q)^2$, which contradicts the assumption if $C_1$ is large. $\square$

Suppose $A(Q_0)>2C_1N$ for some cube $Q_0$ of side $\ell_0$. Put $\kappa_k=4^{-k-1}$ and define $Q_{k+1}=(Q_k)'$ by the claim with $\kappa=\kappa_k$. This is possible for all $k\ge0$: by induction $A(Q_k)>2^{k+1}C_1N=C_1\kappa_k^{-1/2}N$, because $A(Q_{k+1})\ge(1-\kappa_k)(m/3)^sA(Q_k)\ge2A(Q_k)$. Now $\mu(Q_k)\ge\prod_i(1-4^{-i-1})\mu(Q_0)\ge\frac12\mu(Q_0)$, the sides tend to $0$
geometrically and consecutive cubes meet, so the $Q_k$ converge to a point $x_0$ with $\mu(\{x_0\})\ge\frac12\mu(Q_0)>0$. This contradicts the assumption that $\mu$ has no atoms. So $A(Q)\le2C_1N$ for all cubes, and (a) follows. $\square$

---

## 3. The square function controls the low frequencies of degree one

Let $g_1\in C_c^\infty((-1,1))$ be even, $\ge0$, $\int g_1=1$, and $h(u)=\int g_1(\tau)\cos(\tau u)\,d\tau$. Then
$$h(0)=1,\qquad|h^{(k)}|\le1,\qquad|1-h(u)|\le\tfrac{u^2}2. \tag{3.1}$$

> **Lemma 3.1.** There is $\varepsilon_0=\varepsilon_0(s,\varphi)>0$ such that the following holds for $0<\varepsilon\le\varepsilon_0$. Let $\nu$ be a finite measure with growth $\Lambda$, $\delta>0$, $b\ge1$, and let $\phi:(0,\infty)\to[0,1]$ be measurable with $\phi=0$ on $(0,\delta]$ and $\phi=1$ on $[b\delta,\infty)$. For every $x$
> $$0\le\iint\phi(p)\phi(q)\,\mathsf K_s(y-x)\cdot\mathsf K_s(z-x)\,h\big(\varepsilon\log\tfrac pq\big)d\nu(y)d\nu(z)\le C(\varepsilon,b)\big(S_\nu(x)^2+\Lambda^2\big).$$

*Proof.* Let $\sigma$ be the $\mathbb R^d$-valued measure on $\mathbb R$ that is the image of $\phi(p)\mathsf K_s(y-x)d\nu(y)$ under $y\mapsto\log p$; it is finite, since $|\mathsf K_s|\le\delta^{-s}$ on $\{\phi\ne0\}$. With $\hat\sigma(\tau)=\int e^{i\tau u}d\sigma(u)$ and $h(\varepsilon u)=\int\varepsilon^{-1}g_1(\tau/\varepsilon)e^{i\tau u}d\tau$ the double integral equals
$\int\varepsilon^{-1}g_1(\tau/\varepsilon)|\hat\sigma(\tau)|^2d\tau\ge0$. Let $m(\tau)=\int_0^\infty v^{s-i\tau}\varphi(v)dv$. It is continuous and $m(0)>0$; let $\varepsilon_0$ be such that $|m(\tau)|\ge\frac12m(0)$ for $|\tau|\le\varepsilon_0$. For $w\in\mathbb R$, $t=e^w$, put
$$J(w)=\int\phi(p)\frac{y-x}{t^{s+1}}\varphi\Big(\frac pt\Big)d\nu(y)=\int\Phi(e^{u-w})d\sigma(u),\qquad\Phi(v)=v^{s+1}\varphi(v).$$
Its Fourier transform is $\int J(w)e^{i\tau w}dw=\hat\sigma(\tau)\int_0^\infty\Phi(v)v^{-i\tau}\frac{dv}v=\hat\sigma(\tau)m(\tau)$. By Plancherel, $\int\varepsilon^{-1}g_1(\tau/\varepsilon)|\hat\sigma|^2d\tau\le C(\varepsilon)\int|m\hat\sigma|^2d\tau=2\pi C(\varepsilon)\int|J(w)|^2dw$. Let $\operatorname{supp}\varphi\subset[0,c_\varphi]$. If $t<\delta/c_\varphi$, then $J=0$.
If $\delta/c_\varphi\le t\le\delta$, then $|J|\le C\Lambda$ by growth. If $t>\delta$, then $J(w)=-R_t\nu(x)-\int(1-\phi(p))\frac{y-x}{t^{s+1}}\varphi(\frac pt)d\nu(y)$, and the last integral is at most $Ct^{-s-1}(b\delta)\Lambda(b\delta)^s$. So $\int|J|^2dw\le2S_\nu(x)^2+C(b)\Lambda^2$. $\square$

---

## 4. The case $0<s<1$

**Lemma 4.1 (Prat).** *Let $0<s<1$ and let $L$ be the longest side of the triangle $xyz$. Then $\operatorname{Sym}[\mathsf K_s(y-x)\cdot\mathsf K_s(z-x)]\ge\frac12(2-2^s)L^{-2s}$.*
*Proof.* Let $a\ge b\ge c$ be the sides and $A,B,C$ the opposite angles. The left side is $\frac{a^s\cos A+b^s\cos B+c^s\cos C}{(abc)^s}$, and $C\le\frac\pi3$, $\cos B\geq 0$. If $\cos A\ge0$, the numerator is $\ge c^s\cos C\ge\frac12c^s$. Let $\kappa=-\cos A>0$. Then $B,C<\pi-A<\frac\pi2$, so $\cos B,\cos C>\kappa$, and $C<\frac\pi4$. Since $a\le b+c$ and
$b\mapsto b^s+c^s-(b+c)^s$ is increasing, $b^s+c^s-a^s\ge(2-2^s)c^s$. So the numerator is at least $\kappa(b^s+c^s-a^s)+c^s(\cos C-\kappa)\ge c^s(\cos C-\kappa(2^s-1))\ge(2-2^s)c^s\cos C\ge\frac12(2-2^s)c^s$. Finally $c^s/(abc)^s\ge a^{-2s}$. $\square$

**Lemma 4.2.** *Let $0<s<1$ and $F_\varepsilon(x;y,z)=\mathsf K_s(y-x)\cdot\mathsf K_s(z-x)h(\varepsilon\log\frac pq)$. There is $\varepsilon=\varepsilon(d,s,\varphi)\in(0,\varepsilon_0]$ with $\operatorname{Sym}F_\varepsilon\ge c\,L^{-2s}$ for all triangles, $c=c(s)>0$.*
*Proof.* Let $\alpha\le\beta\le L$ be the sides, let the shortest side join $u$ and $v$, and let $w$ be the third point. With $G(X)=\mathsf K_s(X)h(\varepsilon\log\frac\alpha{|X|})$,
$$F_\varepsilon(u;v,w)+F_\varepsilon(v;u,w)=\mathsf K_s(v-u)\cdot[G(w-u)-G(w-v)] .$$
Let $\alpha\le L/4$. The segment from $w-u$ to $w-v$ has length $\alpha$ and stays at distance $\ge L/2$ from $0$, and $|\nabla G(X)|\le C|X|^{-s-1}$ by (3.1); so the sum is $\le C\alpha^{-s}\alpha L^{-s-1}=C(\alpha/L)^{1-s}L^{-2s}$ in modulus. The third term is $\cos\gamma\,(\beta L)^{-s}h(\varepsilon\log\frac\beta L)$ with $\beta\ge\frac34L$ and
$\cos\gamma=\frac{\beta^2+L^2-\alpha^2}{2\beta L}\ge\frac34$, hence it is $\ge\frac12L^{-2s}$ if $\varepsilon\le\varepsilon_0$ is small. So there is $\kappa=\kappa(s)>0$ with $\operatorname{Sym}F_\varepsilon\ge\frac14L^{-2s}$ if $\alpha\le\kappa L$. If $\alpha>\kappa L$, then by (3.1) $|\operatorname{Sym}F_\varepsilon-\operatorname{Sym}F_0|\le3(\kappa L)^{-2s}\varepsilon\log\frac1\kappa$, and Lemma 4.1 finishes
the proof if $\varepsilon$ is small. $\square$

**Lemma 4.3.** *Let $0<s\le1$, $K\in\mathcal K(s,1)$. Then $|\operatorname{Sym}[K(x-y)K(x-z)]|\le CL^{-2s}$.*
*Proof.* With $u,v,w,\alpha$ as above the sum is $K(u-v)[K(u-w)-K(v-w)]+K(w-u)K(w-v)$, since $K$ is odd. If $\alpha\le L/4$, this is $\le\alpha^{-s}C\alpha L^{-s-1}+CL^{-2s}\le CL^{-2s}$. If $\alpha>L/4$, all three terms are $\le CL^{-2s}$. $\square$

*Proof of Theorem 2 for $0<s<1$.* By (1.2), Lemma 4.3, Lemma 4.2, again (1.2) (note $|F_\varepsilon|\le(pq)^{-s}$), and Lemma 3.1 with $\phi=\mathbf 1_{(\delta,\infty)}$, $b=2$,
$$\int|T_{K,\delta}\nu|^2d\nu\le C\iiint_{U_\delta}L^{-2s}d\nu^3+C\Lambda^2\nu(\mathbb R^d)\le C\iiint_{U_\delta}\operatorname{Sym}F_\varepsilon\,d\nu^3+C\Lambda^2\nu(\mathbb R^d)\le C\iiint_{p,q>\delta}F_\varepsilon\,d\nu^3+C\Lambda^2\nu(\mathbb R^d)\le C\int S_\nu^2d\nu+C\Lambda^2\nu(\mathbb R^d).\ \square$$

---

# The case $s=1$

From here to the end of Section 11, $s=1$, $\nu$ is a finite measure with growth $\Lambda$, $\mathsf K(u)=u/|u|^2$. For a non-degenerate triple let $c(x,y,z)$ be the Menger curvature (the inverse of the radius of the circumscribed circle; $0$ for collinear triples): $c=\frac{2\sin\theta_x}{|y-z|}$. By elementary trigonometry
$$\operatorname{Sym}[\mathsf K(y-x)\cdot\mathsf K(z-x)]=\tfrac12c(x,y,z)^2. \tag{5.0}$$
Put $\mathcal C_\delta=\iiint_{U_\delta}c^2d\nu^3$; it is finite since $c\le2/\delta$ on $U_\delta$. By (1.2), $\int|R_\delta\nu|^2d\nu=\frac16\mathcal C_\delta+O(\Lambda^2\nu(\mathbb R^d))$. The quantity $\mathcal C_\delta$ is used only as the symmetrized form of $\int|R_\delta\nu|^2d\nu$.

*Plan.* Section 5: an explicit positive form with vertex sum $c^2$; it bounds square functions of degree $0$ and $1$ by $\mathcal C_\delta$. Sections 6–9: interactions of two scales $2^{-j}$, $2^{-k}$ of any odd kernel are $O(2^{-|j-k|/2})$ in terms of $\mathcal C_\delta$. Section 10: (iii) bounds $\mathcal C_\delta$. Section 11: $\mathcal C_\delta$ bounds all odd kernels.

## 5. A positive form with vertex sum $c^2$

For distinct $x,y,z$ let
$$B(x;y,z)=\frac1{p^2}\log\frac qr+\frac1{q^2}\log\frac pr+\mathsf K(y-x)\cdot\mathsf K(y-z)+\mathsf K(z-x)\cdot\mathsf K(z-y).$$
**(5.1)** $\operatorname{Sym}B=c^2$. Indeed the logarithmic terms of the three vertices cancel in pairs (at $y$: $\frac1{p^2}\log\frac rq+\frac1{r^2}\log\frac pq$; at $z$: $\frac1{q^2}\log\frac rp+\frac1{r^2}\log\frac qp$), and every scalar product occurs twice; use (5.0).

**(5.2) Expansion.** Let $t=\log\frac pq$, $\mathsf c=\cos\theta$, $\mathsf C=\cosh t$. *Then $B(x;y,z)=\frac1{pq}\beta(t,\mathsf c)$ with*
$$\beta(t,\mathsf c)=t\sinh t+\mathsf C-\mathsf C\log\big(2(\mathsf C-\mathsf c)\big)-\frac{\sinh^2t}{\mathsf C-\mathsf c}=\sum_{n\ge0}\mathsf c^n\beta_n(t),\qquad\text{(series for }|\mathsf c|<\mathsf C)$$
$$\beta_0=t\sinh t-\mathsf C\log(2\mathsf C)+\tfrac1{\mathsf C},\qquad\beta_n=\mathsf C^{-n-1}-\tfrac{n-1}n\mathsf C^{1-n}\quad(n\ge1).$$
*Proof.* Both sides are homogeneous of degree $-2$; let $pq=1$, $p=e^{t/2}$, $q=e^{-t/2}$, so $r^2=2(\mathsf C-\mathsf c)$. The logarithmic terms are $e^{-t}(-\frac t2-\log r)+e^t(\frac t2-\log r)=t\sinh t-\mathsf C\log r^2$. Since $\mathsf K(y-x)\cdot\mathsf K(y-z)=\frac{p^2+r^2-q^2}{2p^2r^2}$ and similarly at $z$, the other terms give
$\frac1{r^2}+\frac12(\frac1{p^2}+\frac1{q^2})-\frac{p^4+q^4}{2r^2}=\mathsf C+\frac{1-\cosh2t}{r^2}=\mathsf C-\frac{\sinh^2t}{\mathsf C-\mathsf c}$. Expand $\log(\mathsf C-\mathsf c)$ and $(\mathsf C-\mathsf c)^{-1}$ in powers of $\mathsf c/\mathsf C$ and use $\sinh^2t=\mathsf C^2-1$. $\square$

**(5.3) Positivity.** *Let $\hat\beta_n(\tau)=\int\beta_n(t)e^{-i\tau t}dt$ and $F_\nu(\tau)=\int\cosh^{-\nu}t\,e^{-i\tau t}dt=2^{\nu-1}\frac{|\Gamma(\frac{\nu+i\tau}2)|^2}{\Gamma(\nu)}>0$. Then*
$$\hat\beta_0(\tau)=\frac{\pi\tau^2}{(1+\tau^2)\cosh\frac{\pi\tau}2},\qquad\hat\beta_1(\tau)=\frac{\pi\tau}{\sinh\frac{\pi\tau}2},\qquad\hat\beta_n(\tau)=\frac{\tau^2F_{n-1}(\tau)}{n(n-1)}\quad(n\ge2);$$
*all of them are $\ge0$.*
*Proof.* $n\ge2$: $(\mathsf C^{-\nu})''=\nu^2\mathsf C^{-\nu}-\nu(\nu+1)\mathsf C^{-\nu-2}$ with $\nu=n-1$ gives $\beta_n=-\frac1{n(n-1)}(\mathsf C^{1-n})''$. $n=1$: $\beta_1=\mathsf C^{-2}$, $\hat\beta_1=F_2$. $n=0$: let $g=\mathsf C\log(2\mathsf C)-t\sinh t$. Then $g=O((1+|t|)e^{-|t|})$, $g''=g-\frac1{\mathsf C}$, so $\beta_0=-(g-\frac1{\mathsf C})=-g''$, and
$(1+\tau^2)\hat g=F_1=\pi/\cosh\frac{\pi\tau}2$. $\square$

**(5.4) Bounds.** $|B(x;y,z)|\le\frac C{p^2}\big(1+\log^+\frac pr\big)$ if $\frac1e\le\frac pq\le e$, and $|B(x;y,z)|\le\frac C{pq}(1+|t|)e^{-|t|}$ otherwise. For $|t|\le1$ this is clear from the closed formula, since $\mathsf C-\mathsf c=\frac{r^2}{2pq}$ and $\frac{\sinh^2t}{\mathsf C-\mathsf c}\le\frac{\sinh^2t}{\mathsf C-1}\le C$; for $|t|\ge1$ it follows from the series, as $|\beta_n|\le2\mathsf C^{1-n}$ for $n\geq 2$.
The same bounds hold for $\beta(t,\lambda\mathsf c)$, uniformly in $0\le\lambda\le1$ (for $|t|\le1$ note that $\mathsf C-\lambda\mathsf c\ge\min(1,\mathsf C-\mathsf c)$).

> **Proposition 5.1.** Let $\delta>0$, and for $n\ge0$ let $A_n(\tau)=A_n^{x,\delta}(\tau)=\int_{p>\delta}p^{-1-i\tau}\,\omega_y^{\otimes n}\,d\nu(y)$. Then
> $$\iint_{p,q>\delta}B(x;y,z)\,d\nu(y)d\nu(z)=\sum_{n\ge0}\frac1{2\pi}\int_{\mathbb R}\hat\beta_n(\tau)|A_n(\tau)|^2d\tau\ \ge\ c\int_{\mathbb R}\big(w_0(\tau)|A_0(\tau)|^2+w_1(\tau)|A_1(\tau)|^2\big)d\tau, \tag{5.5}$$
> $w_0(\tau)=\min(1,\tau^2)(1+|\tau|)^{-d}$, $w_1(\tau)=(1+|\tau|)^{-d}$, $c=c(d)>0$, and
> $$\int\iint_{p,q>\delta}B\,d\nu(y)d\nu(z)\,d\nu(x)=\tfrac13\mathcal C_\delta+O(\Lambda^2\nu(\mathbb R^d)). \tag{5.6}$$

*Proof.* *The identity.* Let $0<\lambda<1$. Since $\hat\beta_n\in L^1$ and $(\omega_y\cdot\omega_z)^n=\langle\omega_y^{\otimes n},\omega_z^{\otimes n}\rangle$, Fourier inversion gives $\iint_{p,q>\delta}\frac1{pq}\beta(t,\lambda\mathsf c)d\nu d\nu=\sum_n\lambda^n\frac1{2\pi}\int\hat\beta_n|A_n|^2d\tau$ (the series $\sum\lambda^n\mathsf c^n\beta_n(t)$ converges uniformly).
Let $\lambda\to1$. The right side converges by monotone convergence. On the left $\beta(t,\lambda\mathsf c)\to\beta(t,\mathsf c)$ if $y\ne z$ (the diagonal is a null set, because $\nu$ has no atoms), with the majorant (5.4), which is integrable by (1.1).

*The lower bound.* Let $d\sigma$ be the normalized surface measure of $S^{d-1}$, $e\in S^{d-1}$ and $m_n=\int(\omega\cdot e)^nd\sigma(\omega)$ for even $n$; $m_n=\frac{\Gamma(d/2)\Gamma((n+1)/2)}{\sqrt\pi\,\Gamma((n+d)/2)}\ge c\,(n+1)^{-(d-1)/2}$. For even $n$ let $T_n=\int\xi^{\otimes n}d\sigma(\xi)$. Then $\langle\omega^{\otimes n},T_n\rangle=m_n$ for all $\omega\in S^{d-1}$ and $|T_n|^2=m_n$, so
$|A_n|^2\ge|\langle A_n,T_n\rangle|^2/|T_n|^2=m_n|A_0|^2$. For odd $n$ let $T_n^i=\int\xi^{\otimes n}\xi_id\sigma(\xi)$, $i=1,\dots,d$. By symmetry $\langle\omega^{\otimes n},T_n^i\rangle=m_{n+1}\omega_i$ and $\langle T_n^i,T_n^j\rangle=m_{n+1}\delta_{ij}/d$, so $|A_n|^2\ge d\,m_{n+1}|A_1|^2$.
Next, $F_\nu(\tau)=F_\nu(0)\prod_{k\ge0}\big(1+\frac{\tau^2}{(\nu+2k)^2}\big)^{-1}\ge c\,\nu^{-1/2}\exp(-\frac{3\tau^2}{2\nu})$ for $\nu\ge1$, because $\sum_k(\nu+2k)^{-2}\le\nu^{-2}+(2\nu)^{-1}$. For $|\tau|\ge1$ there are at least $c\tau^2$ even (odd) $n$ with $\tau^2\le n-1\le4\tau^2+4$, and for them
$\hat\beta_n(\tau)m_n\ge c\,\tau^2|\tau|^{-1}|\tau|^{-4}|\tau|^{-(d-1)}$ (the same with $m_{n+1}$). Summing, we get the weight $c|\tau|^{-d}$ in both cases. For $|\tau|\le1$ use $n=2$ and $n=1$: $\hat\beta_2\ge c\tau^2$, $\hat\beta_1\ge c$.

*(5.6).* On $U_\delta$ the separate terms of $B$ are bounded ($|\log\frac qr|\le\frac{|q-r|}{\min(q,r)}\le\frac p\delta$), so (5.1) and the symmetry of $U_\delta$ give $\iiint_{U_\delta}B=\frac13\mathcal C_\delta$. If $p,q>\delta\ge r$, then $\frac12\le\frac pq\le2$, and by (5.4) and growth the integral of $|B|$ over $z$ is $\le Cp^{-2}\Lambda\delta(1+\log\frac p\delta)$; the integral
over $y$ gives $C\Lambda^2$. $\square$

---

## 6. Local averages

Let $t_i=2^{-i}$, $i\in\mathbb Z$. For an integer $N_0$ let $\mathcal B(N_0)$ be the set of $\eta\in C^{N_0}_c((\frac1{16},16))$ with $\|\eta\|_{C^{N_0}}\le1$, and $\mathcal B^0(N_0)=\{\eta\in\mathcal B(N_0):\int_0^\infty\eta(v)dv=0\}$. Put
$$U_i^*(x)=\sup_{\eta\in\mathcal B^0(N_0)}\Big|\int\frac1{t_i}\eta\Big(\frac p{t_i}\Big)d\nu(y)\Big|,\qquad V_i^*(x)=\sup_{\eta\in\mathcal B(N_0)}\Big|\int\frac1{t_i}\eta\Big(\frac p{t_i}\Big)\omega_y\,d\nu(y)\Big| .$$
By growth $U_i^*,V_i^*\le C\Lambda$.

> **Lemma 6.1.** There is $N_0=N_0(d)$ with $\displaystyle\int\sum_{i:\,t_i\ge16\delta}\big(|U_i^*|^2+|V_i^*|^2\big)d\nu\le C(\mathcal C_\delta+\Lambda^2\nu(\mathbb R^d))$ for all $\delta>0$.

*Proof.* Fix $x$ and let $\sigma$ be the image of $\mathbf 1_{p>\delta}\,p^{-1}d\nu(y)$ under $y\mapsto\log p$, a finite measure on $\mathbb R$. For a function $E$ on $\mathbb R$ with compact support let $f_E(a)=\int E(u-a)d\sigma(u)$; then $\hat f_E(\xi)=A_0(\xi)\hat E(-\xi)$.
*Let $N_1\ge\frac d2+1$, $E\in C_c^{N_1}((-4,4))$, $\int E=0$. Then $\sum_{i\in\mathbb Z}|f_E(\log t_i)|^2\le C\|E\|^2_{C^{N_1}}\int w_0|A_0|^2d\xi$.* Indeed $|\hat E(\xi)|\le C\|E\|_{C^{N_1}}\min(1,|\xi|)(1+|\xi|)^{-N_1}$, and by $|f(a)|^2\le C\int_{|a'-a|\le1/3}(|f|^2+|f'|^2)da'$ and Plancherel the sum is at most
$C\int(1+\xi^2)|\hat E(-\xi)|^2|A_0(\xi)|^2d\xi$.

Now let $\eta\in\mathcal B^0(N_0)$ and $E(w)=e^w\eta(e^w)$; $E$ is supported in $(-3,3)$, $\int E=\int\eta=0$, $\|E\|_{C^{N_0}}\le C$. If $t_i\ge16\delta$, then $\int\frac1{t_i}\eta(\frac p{t_i})d\nu(y)=f_E(\log t_i)$, because $p>\delta$ on the support of the integrand. Let $\psi,\psi_1\in C_c^\infty((-4,4))$, $\psi=1$ on $(-3,3)$,
$\int\psi_1=1$, and $\Pi f=f-(\int f)\psi_1$. The Fourier series of $E$ on $(-4,4)$ gives $E=\sum_{a\in\mathbb Z}\gamma_aE_a$, $E_a=\Pi(\psi e^{i\pi a\cdot/4})$, with $|\gamma_a|\le C(1+|a|)^{-N_0}$ and $\|E_a\|_{C^{N_1}}\le C(1+|a|)^{N_1}$, where the $E_a$ do not depend on $\eta$. So
$U_i^*\le C\sum_a(1+|a|)^{-N_0}|f_{E_a}(\log t_i)|$, and by the Cauchy–Schwarz inequality $\sum_{t_i\ge16\delta}|U_i^*|^2\le C\sum_a(1+|a|)^{2-2N_0+2N_1}\int w_0|A_0|^2$, which is $\le C\int w_0|A_0|^2$ if $N_0\ge N_1+2$. For $V_i^*$ argue in the same way with $A_1$ and $w_1$, without the condition $\int E=0$ and without $\Pi$.
Integrate over $x$ and use (5.5), (5.6). $\square$

> **Lemma 6.2 (separation of variables).** There is $N_2=N_2(N_0)$ such that for $\Gamma\in C^{N_2}(\mathbb R^2)$ supported in $[\frac18,8]^2$ with $\|\Gamma\|_{C^{N_2}}\le1$ and all $j,k\in\mathbb Z$, $x\in\mathbb R^d$:
> (a) $\displaystyle\Big|\iint\frac1{t_jt_k}\Gamma\Big(\frac p{t_j},\frac q{t_k}\Big)\cos\theta\,d\nu(y)d\nu(z)\Big|\le CV_j^*(x)V_k^*(x)$;
> (b) if $\int\Gamma(u,v)du=0$ for all $v$ and $\int\Gamma(u,v)dv=0$ for all $u$, then $\displaystyle\Big|\iint\frac1{t_jt_k}\Gamma\Big(\frac p{t_j},\frac q{t_k}\Big)d\nu(y)d\nu(z)\Big|\le CU_j^*(x)U_k^*(x)$.

*Proof.* Let $\psi\in C_c^\infty((\frac1{16},16))$, $\psi=1$ on $[\frac18,8]$. By Fourier series $\Gamma(u,v)=\sum_{a,b\in\mathbb Z}\gamma_{ab}\psi(u)e^{i\pi au/16}\,\psi(v)e^{i\pi bv/16}$ with $|\gamma_{ab}|\le C(1+|a|+|b|)^{-N_2}$. (a) follows, since $\cos\theta=\omega_y\cdot\omega_z$ and $\|\psi e^{i\pi a\cdot/16}\|_{C^{N_0}}\le C(1+|a|)^{N_0}$. In (b) apply to both
variables the projection $\Pi f=f-(\int f)\psi_1$, $\psi_1\in C_c^\infty((\frac1{16},16))$, $\int\psi_1=1$: it does not change $\Gamma$ and maps the factors to functions with integral $0$. $\square$

> **Lemma 6.3 (functions spread over all scales).** Let $g\in C^{N_2}((0,\infty)^2)$ with $|\partial_p^a\partial_q^bg(p,q)|\le(1+p+q)^{-4-a-b}$ for $a+b\le N_2$. For all $j$ and $x$:
> (a) $\displaystyle\Big|\iint\frac1{t_j^2}g\Big(\frac p{t_j},\frac q{t_j}\Big)\cos\theta\,d\nu d\nu\Big|\le C\sum_{i\in\mathbb Z}2^{-|i-j|}|V_i^*(x)|^2$;
> (b) if $\int_0^\infty g(p,q)dp=0$ for all $q$ and $\int_0^\infty g(p,q)dq=0$ for all $p$, then $\displaystyle\Big|\iint\frac1{t_j^2}g\Big(\frac p{t_j},\frac q{t_j}\Big)d\nu d\nu\Big|\le C\sum_{i\in\mathbb Z}2^{-|i-j|}|U_i^*(x)|^2$.

*Proof.* By scaling ($\nu\mapsto\lambda^{-1}\nu(\lambda\,\cdot)$ preserves growth) let $j=0$. Fix $\chi_0\in C_c^\infty((\frac12,2))$, $\chi_0\ge0$, with $\sum_{i\in\mathbb Z}\chi_0(p/t_i)=1$ for $p>0$. (a) Write $g=\sum_{i,i'}\chi_0(\frac p{t_i})\chi_0(\frac q{t_{i'}})g$. The term $(i,i')$ is $\frac1{t_it_{i'}}\Gamma_{ii'}(\frac p{t_i},\frac q{t_{i'}})$,
$\Gamma_{ii'}(u,v)=t_it_{i'}\chi_0(u)\chi_0(v)g(t_iu,t_{i'}v)$, with $C^{N_2}$ norm $\le Ct_it_{i'}(1+t_i+t_{i'})^{-4}\le C2^{-|i|-|i'|}$. Use Lemma 6.2(a) and $V_i^*V_{i'}^*\le|V_i^*|^2+|V_{i'}^*|^2$.
(b) Let $\varrho\in C_c^\infty((\frac12,2))$, $\int\varrho=1$, $\varrho_i(p)=\frac1{t_i}\varrho(\frac p{t_i})$, $m_i(q)=\int_0^\infty\chi_0(\frac p{t_i})g(p,q)dp$ and $M_i=\sum_{l\ge i}m_l$. Since $\sum_im_i=0$, summation by parts gives
$$g=\sum_ig_i,\qquad g_i(p,q)=\chi_0\Big(\frac p{t_i}\Big)g(p,q)-m_i(q)\varrho_i(p)+M_i(q)\big(\varrho_i-\varrho_{i-1}\big)(p).$$
Every $g_i$ is supported in $\{\frac{t_i}2\le p\le4t_i\}$ and satisfies $\int g_idp=0$ for all $q$ and $\int g_idq=0$ for all $p$ (because $\int m_i(q)dq=\int\chi_0(\frac p{t_i})\int g\,dq\,dp=0$). Moreover $|\partial^bm_l(q)|\le Ct_l(1+t_l+q)^{-4-b}$; therefore $|\partial^bM_i(q)|\le Ct_i(1+q)^{-4-b}$ for $i\ge0$, and, since $M_i=-\sum_{l<i}m_l$,
$|\partial^bM_i(q)|\le Ct_i^{-1}(1+q)^{-2-b}$ for $i<0$. So $g_i(p,q)=2^{-|i|}t_i^{-1}G_i(\frac p{t_i},q)$ with $|\partial_u^a\partial_q^bG_i(u,q)|\le C(1+q)^{-2-b}$. Apply the same decomposition in $q$ to every $g_i$: $g=\sum_{i,i'}g_{ii'}$, $g_{ii'}=2^{-|i|-|i'|}\frac1{t_it_{i'}}\Gamma_{ii'}(\frac p{t_i},\frac q{t_{i'}})$, $\|\Gamma_{ii'}\|_{C^{N_2}}\le C$,
supported in $[\frac12,4]^2$, with vanishing integrals in both variables. The sum converges absolutely in $L^1(\nu\times\nu)$ by growth. Use Lemma 6.2(b). $\square$

---

## 7. Directions at different scales

Fix $\tilde\rho\in C_c^\infty((\frac18,8))$, $0\le\tilde\rho\le1$, $\tilde\rho=1$ on $[\frac14,4]$, and put $\tilde\rho_i(y)=\frac1{t_i}\tilde\rho(\frac{|y-x|}{t_i})$, $n_i(x)=\int\tilde\rho_i(y)d\nu(y)$,
$$\mathcal X_{jk}(x)=\iint\tilde\rho_j(y)\tilde\rho_k(z)\sin^2\theta\,d\nu(y)d\nu(z)\qquad(\theta=\theta_x).$$
Since $\tilde\rho_{i+1}-\tilde\rho_i=\frac1{t_i}[2\tilde\rho(2\,\cdot)-\tilde\rho](\frac p{t_i})$ and $\int[2\tilde\rho(2v)-\tilde\rho(v)]dv=0$, we have $|n_{i+1}-n_i|\le CU_i^*$.

> **Lemma 7.1.** For $j<k$ and all $x$: $\displaystyle\mathcal X_{jk}(x)\le C(k-j)\sum_{i=j}^{k-1}\big(\mathcal X_{i,i+1}(x)+|U_i^*(x)|^2\big)$.

*Proof.* Clearly $\mathcal X_{jk}\le n_jn_k$. *Case 1: $n_j>0$ and $|n_i-n_j|\le\frac12n_j$ for $j\le i\le k$.* For lines $\ell,\ell'$ through $x$ the function $\sin\angle(\ell,\ell')$ is a metric (it is the norm of the difference of the orthogonal projections onto the lines). So for $y_j,\dots,y_k\ne x$,
$\sin^2\angle(y_j-x,y_k-x)\le(k-j)\sum_{i=j}^{k-1}\sin^2\angle(y_i-x,y_{i+1}-x)$. Integrate with respect to $\tilde\rho_j(y_j)d\nu\,\tilde\rho_k(y_k)d\nu\prod_{j<i<k}\frac{\tilde\rho_i(y_i)d\nu(y_i)}{n_i}$. The $i$-th term becomes $\frac{n_jn_k}{n_in_{i+1}}\mathcal X_{i,i+1}\le6\,\mathcal X_{i,i+1}$, since $n_k\le\frac32n_j$ and $n_i,n_{i+1}\ge\frac12n_j$.
*Case 2: $n_j>0$ and $|n_i-n_j|>\frac12n_j$ for some $i\in[j,k]$.* Then $n_j^2\le4\big(\sum_{l=j}^{k-1}|n_{l+1}-n_l|\big)^2\le C(k-j)\sum_l|U_l^*|^2$, and $\mathcal X_{jk}\le n_jn_k\le2n_j^2+|n_k-n_j|^2$ is bounded in the same way. If $n_j=0$, $\mathcal X_{jk}=0$. $\square$

> **Lemma 7.2.** $\displaystyle\int\sum_{i:\,t_i\ge16\delta}(\mathcal X_{ii}+\mathcal X_{i,i+1})d\nu\le C(\mathcal C_\delta+\Lambda^2\nu(\mathbb R^d))$.

*Proof.* On the support of the integrand of $\mathcal X_{ii}$ or $\mathcal X_{i,i+1}$, $p$ and $q$ are in $(\frac{t_i}{16},8t_i)$, so $p,q>\delta$, and $\sin^2\theta=\frac{r^2c^2}4\le Ct_i^2c^2$. The part with $r>\delta$ is $\le C\iint c^2$ over $\{p,q\in(\frac{t_i}{16},8t_i),r>\delta\}$; every triple occurs for a bounded number of $i$.
The part with $r\le\delta$ is at most $Ct_i^{-2}\cdot\Lambda t_i\cdot\Lambda\delta=C\Lambda^2\delta/t_i$, and $\sum_{t_i\ge16\delta}\delta/t_i\le C$. $\square$

---

## 8. A null form on the line, and what it gives for triangles

Fix $\varrho\in C_c^\infty((\frac12,2))$, $\varrho\ge0$, $\int\varrho=1$, and put $n_j^\varrho(x)=\int\frac1{t_j}\varrho(\frac p{t_j})d\nu(y)$. For $\eta\in C_c((\frac1{16},16))$ write $U_j^\eta(x)=\int\frac1{t_j}\eta(\frac p{t_j})d\nu(y)$.

> **Proposition 8.1.** There is $N_3=N_3(d)$ such that for all $\delta>0$ and all $\eta_j\in C_c^{N_3}((\frac18,8))$ with $\|\eta_j\|_{C^{N_3}}\le1$, $\int_0^\infty\eta_j=0$:
> $$\sum_{j:\,t_j\ge64\delta}\Big|\int U_j^{\eta_j}n_j^\varrho\,d\nu\Big|\le C\big(\mathcal C_\delta+\Lambda^2\nu(\mathbb R^d)\big).$$

The factor $n_j^\varrho$ is not small, so this is an estimate of a quantity that is *linear* in the averages with cancellation. On a line it holds because $\int\eta_j(|x-y|)dx=0$ for fixed $y$; the following lemma turns this into an identity for all triples.

**Lemma 8.2 (on the line).** *Let $\eta\in C_c^{N_3}((\frac18,8))$, $\|\eta\|_{C^{N_3}}\le1$, $\int_0^\infty\eta=0$, and $f(u,v)=\frac12[\eta(|u|)\varrho(|v|)+\varrho(|u|)\eta(|v|)]$ on $\mathbb R^2$. There is a real function $G\in C^{N_2+1}(\mathbb R^2)$ with*
(i) $G(u,v)=G(v,u)=G(-u,-v)$ *and* $|\partial^aG(w)|\le C(1+|w|)^{-4-|a|}$ *for* $|a|\le N_2+1$;
(ii) $\int_{\mathbb R}G(u,v)du=0$ *for all* $v$;
(iii) *for all* $X,Y,Z\in\mathbb R$: $G(Y-X,Z-X)+G(Z-Y,X-Y)+G(X-Z,Y-Z)=f(Y-X,Z-X)+f(Z-Y,X-Y)+f(X-Z,Y-Z)$.

*Proof.* Let $\hat f(\xi_2,\xi_3)=\iint f(u,v)e^{-2\pi i(u\xi_2+v\xi_3)}dudv$ and $\xi_1=-\xi_2-\xi_3$. The trilinear kernel $f(Y-X,Z-X)$ is $\int_{\xi_1+\xi_2+\xi_3=0}\hat f(\xi_2,\xi_3)e^{2\pi i(X\xi_1+Y\xi_2+Z\xi_3)}$, and the other two terms have the symbols $\hat f(\xi_3,\xi_1)$, $\hat f(\xi_1,\xi_2)$. Let
$$\hat\Theta=\hat f(\xi_2,\xi_3)+\hat f(\xi_3,\xi_1)+\hat f(\xi_1,\xi_2),\qquad W(a,b)=\frac{a^2b^2}{a^2b^2+b^2(a+b)^2+(a+b)^2a^2},\qquad\hat G(\xi_2,\xi_3)=W(\xi_2,\xi_3)\hat\Theta .$$
$\hat\Theta$ is real, even, symmetric in $\xi_1,\xi_2,\xi_3$, together with its derivatives rapidly decreasing (up to an order that grows with $N_3$), and $\hat\Theta(0)=3\hat f(0,0)=0$, so $\hat\Theta=O(|\xi|^2)$ at $0$. The denominator of $W$ vanishes only at $0$, so $W$ is $C^\infty$ off $0$ and homogeneous of degree $0$.
Hence $|\partial^a(\xi^b\hat G)|\le C|\xi|^{2+|b|-|a|}$ for $|\xi|\le1$, with rapid decrease at infinity. A dyadic decomposition of $\hat G$ near $0$ gives $|\partial^bG(w)|\le C(1+|w|)^{-4-|b|}$. The symmetries in (i) are clear. (ii): $\hat G(0,\xi_3)=0$, since $W(0,b)=0$ for $b\ne0$. (iii): the symbols of the three terms on the left are
$W(\xi_2,\xi_3)\hat\Theta$, $W(\xi_3,\xi_1)\hat\Theta$, $W(\xi_1,\xi_2)\hat\Theta$, and $W(\xi_2,\xi_3)+W(\xi_3,\xi_1)+W(\xi_1,\xi_2)=1$ on $\xi_1+\xi_2+\xi_3=0$. $\square$

**Lemma 8.3 (triangles).** *For $p,q\ge0$ let $g_e(p,q)=\frac12[G(p,q)+G(p,-q)]$, $g_o(p,q)=\frac12[G(p,q)-G(p,-q)]$, and for $x,y,z\in\mathbb R^d$*
$$\mathcal G(x;y,z)=g_e(p,q)+g_o(p,q)\cos\theta,\qquad\mathcal F(x;y,z)=f(p,q)=\tfrac12[\eta(p)\varrho(q)+\varrho(p)\eta(q)] .$$
*Then $\int_0^\infty g_e(p,q)dp=0$ for all $q$, and with the longest side $M$ of the triangle and the angle $\theta_*$ opposite to it*
$$|\operatorname{Sym}\mathcal G-\operatorname{Sym}\mathcal F|\le C(1+M)^{-4}\sin^2\theta_*=\tfrac C4(1+M)^{-4}M^2c(x,y,z)^2 .$$
*Proof.* $\int_0^\infty g_e(p,q)dp=\frac12\int_{\mathbb R}G(u,q)du=0$ by (i), (ii). For collinear triples $\operatorname{Sym}\mathcal G=\operatorname{Sym}\mathcal F$ by (iii), since $\mathcal G(x;y,z)=G(\pm p,\pm q)$ with the signs of $y-x$, $z-x$ on the line. In general let $r=M$ be the longest side, so $\theta_*=\theta_x\in[\frac\pi3,\pi]$, and compare with the collinear triple with the
distances $p,q,r_0=p+q$. Let $H_e=g_e-f$, $H_o=g_o$. The difference $\operatorname{Sym}\mathcal G-\operatorname{Sym}\mathcal F$ equals
$$H_o(p,q)(1+\cos\theta_x)+\big[H_e(p,r)-H_e(p,r_0)+H_o(p,r)\cos\theta_y-H_o(p,r_0)\big]+\big[H_e(q,r)-H_e(q,r_0)+H_o(q,r)\cos\theta_z-H_o(q,r_0)\big].$$
Here $1+\cos\theta_x=\frac{\sin^2\theta_x}{1-\cos\theta_x}\le2\sin^2\theta_x$; $\ 0\le r_0-r=\frac{2pq(1+\cos\theta_x)}{p+q+r}\le2M\sin^2\theta_x$; and $1-\cos\theta_y\le4\sin^2\theta_x$: if $\theta_x\le\frac{3\pi}4$, then $\sin^2\theta_x\ge\frac12$; if $\theta_x>\frac{3\pi}4$, then $\theta_y\le\pi-\theta_x<\frac\pi4$ and $1-\cos\theta_y\le\sin^2\theta_y\le\sin^2\theta_x$; the same for $\theta_z$.
Since $|H_e|,|H_o|\le C(1+p+q)^{-4}$ and the first derivatives are $\le C(1+p+q)^{-5}$, and $r_0\le2M$, every term is $\le C(1+M)^{-4}\sin^2\theta_x$. The last equality is $c=2\sin\theta_*/M$. $\square$

*Proof of Proposition 8.1.* Let $t=t_j\ge64\delta$, $\eta=\eta_j$, and $\mathcal F_t=t^{-2}\mathcal F(\frac\cdot t)$, $\mathcal G_t=t^{-2}\mathcal G(\frac\cdot t)$ (all distances divided by $t$). All integrals converge absolutely by growth, so
$$\int U_j^\eta n_j^\varrho d\nu=\iiint\mathcal F_td\nu^3=\tfrac13\iiint\operatorname{Sym}\mathcal F_td\nu^3=\iiint\mathcal G_td\nu^3-\tfrac13\iiint(\operatorname{Sym}\mathcal G_t-\operatorname{Sym}\mathcal F_t)d\nu^3 .$$
By Lemma 6.3 (applied to $cg_e$ and $cg_o$, whose hypotheses hold by (i) and Lemma 8.3) $|\iint\mathcal G_td\nu d\nu|\le C\sum_i2^{-|i-j|}(|U_i^*|^2+|V_i^*|^2)$. Sum over $j$ with $t_j\ge64\delta$: the terms with $t_i\ge16\delta$ are estimated by Lemma 6.1, and for $t_i<16\delta$ we use $U_i^*,V_i^*\le C\Lambda$ and $\sum_{t_j\ge64\delta}\sum_{t_i<16\delta}2^{-|i-j|}\le C$.
By Lemma 8.3 the last integral is at most $C\iiint t^{-2}(1+\frac Mt)^{-4}\sin^2\theta_*d\nu^3$. On $U_\delta$ the sum over $j$ is $\le CM^{-2}\sin^2\theta_*=\frac C4c^2$, because $\sum_j(\frac M{t_j})^2(1+\frac M{t_j})^{-4}\le C$. The triples with a side $\le\delta$ contribute at most
$Ct^{-2}\cdot\Lambda t\cdot\Lambda\delta\cdot\nu(\mathbb R^d)$, and $\sum_{t_j\ge64\delta}\delta/t_j\le C$. $\square$

---

## 9. Almost orthogonality of the scales

For odd $n\ge1$ let $P_n$ be the zonal polynomial of degree $n$ of $S^{d-1}$ with $P_n(1)=1$ (Gegenbauer polynomial; $\cos n\theta$ for $d=2$). $P_n$ is odd, $P_n(\pm1)=\pm1$, $|P_n^{(k)}|\le C_kn^{2k}$ on $[-1,1]$, and $D_nP_n(\omega\cdot\omega')=\sum_{m=1}^{D_n}Y_{nm}(\omega)Y_{nm}(\omega')$ for an orthonormal basis $(Y_{nm})$ of
the spherical harmonics of degree $n$ in $L^2(S^{d-1},d\sigma)$, $\sigma(S^{d-1})=1$. For $\kappa,\kappa'\in C_c((\frac12,2))$ let
$$W^{(n)}_{jk}[\kappa,\kappa']=\iiint\frac1{t_j}\kappa\Big(\frac p{t_j}\Big)\frac1{t_k}\kappa'\Big(\frac q{t_k}\Big)P_n(\cos\theta)\,d\nu(x)d\nu(y)d\nu(z).$$

> **Proposition 9.1.** There is $N_4=N_4(d)$ such that for all odd $n$, $m\ge0$, $\delta>0$ and all $\kappa_j,\kappa_j'\in C_c^{N_4}((\frac12,2))$ with $C^{N_4}$ norms $\le1$
> $$\sum_{j:\,t_{j+m}\ge64\delta}\big|W^{(n)}_{j,j+m}[\kappa_j,\kappa'_j]\big|\le Cn^62^{-m/2}\big(\mathcal C_\delta+\Lambda^2\nu(\mathbb R^d)\big).$$

*Proof.* Let $k=j+m$ and drop the index $j$ of $\kappa,\kappa'$.

*Case $m\le3$.* $P_n(\mathsf c)-\mathsf c$ vanishes at $\mathsf c=\pm1$, so $|P_n(\mathsf c)-\mathsf c|\le\frac12\sup|P_n''|(1-\mathsf c^2)\le Cn^4\sin^2\theta$. Hence $|W^{(n)}_{jk}|\le C\int V_j^*V_k^*d\nu+Cn^4\int\mathcal X_{jk}d\nu$. Sum over $j$ and use Lemmas 6.1, 7.1, 7.2.

*Case $m\ge4$. Step 1 (antisymmetry).* Write $P_n(\cos\theta)=D_n^{-1}\sum_mY_{nm}(\omega_y)Y_{nm}(\omega_z)$. The function $\frac1{t_k}\kappa'(\frac q{t_k})Y_{nm}(\omega_z)$ changes its sign if $x$ and $z$ are exchanged. So $W^{(n)}_{jk}=\iiint\Psi\,\frac1{t_k}\kappa'(\frac q{t_k})d\nu^3$ with
$$\Psi=\frac1{2t_j}\Big[\kappa\Big(\frac p{t_j}\Big)P_n(\mathsf c)-\kappa\Big(\frac r{t_j}\Big)P_n(\mathsf c')\Big],\qquad\mathsf c=\cos\theta,\quad r=(p^2-2pq\mathsf c+q^2)^{1/2},\quad\mathsf c'=\frac{(y-z)\cdot(z-x)}{rq}=\frac{p\mathsf c-q}r .$$
On the support of the integrand $q\in(\frac{t_k}2,2t_k)$, $2t_k\le\frac{t_j}8$, hence $p\in(\frac{t_j}4,4t_j)$ and $q/p\le8\cdot2^{-m}\le\frac12$.

*Step 2 (reduction to collinear triples).* Fix $p,q$ and regard $\Psi$ as a function of $\mathsf c\in[-1,1]$. With $\varsigma=q/p$, $\Psi(\mathsf c)=\frac1{2t_j}[H(\mathsf c,0)-H(\mathsf c,\varsigma)]$, $H(\mathsf c,\varsigma)=\kappa\big(\frac p{t_j}(1-2\varsigma\mathsf c+\varsigma^2)^{1/2}\big)P_n\big(\frac{\mathsf c-\varsigma}{(1-2\varsigma\mathsf c+\varsigma^2)^{1/2}}\big)$.
For $0\le\varsigma\le\frac12$ we have $1-2\varsigma\mathsf c+\varsigma^2\ge\frac14$, so $|\partial_{\mathsf c}^2\partial_\varsigma H|\le Cn^6$ and $|\Psi''(\mathsf c)|\le\frac{Cn^6\varsigma}{t_j}$. Therefore
$$\big|\Psi(\mathsf c)-e-o\,\mathsf c\big|\le\tfrac12\sup|\Psi''|(1-\mathsf c^2)\le\frac{Cn^62^{-m}}{t_j}\sin^2\theta,\qquad e=\tfrac12[\Psi(1)+\Psi(-1)],\quad o=\tfrac12[\Psi(1)-\Psi(-1)],$$
and, as $P_n(\pm1)=\pm1$, $e$ and $o$ do not depend on $n$:
$$e(p,q)=\frac1{4t_j}\Big[\kappa\Big(\frac{p+q}{t_j}\Big)-\kappa\Big(\frac{p-q}{t_j}\Big)\Big],\qquad o(p,q)=\frac1{4t_j}\Big[2\kappa\Big(\frac p{t_j}\Big)-\kappa\Big(\frac{p-q}{t_j}\Big)-\kappa\Big(\frac{p+q}{t_j}\Big)\Big].$$
The error contributes at most $Cn^62^{-m}\int\mathcal X_{jk}d\nu$ to $W^{(n)}_{jk}$.

*Step 3 (the odd part).* $o(p,q)\frac1{t_k}\kappa'(\frac q{t_k})=2^{-2m}\frac1{t_jt_k}\Gamma(\frac p{t_j},\frac q{t_k})$ with $\Gamma(u,v)=-\frac{2^{2m}}4[\kappa(u+2^{-m}v)+\kappa(u-2^{-m}v)-2\kappa(u)]\kappa'(v)$, whose $C^{N_2}$ norm is $\le C$ if $N_4\ge N_2+2$. By Lemma 6.2(a) its contribution (with the factor $\cos\theta$) is $\le C2^{-2m}\int V_j^*V_k^*d\nu$.

*Step 4 (the even part).* $e(p,q)\frac1{t_k}\kappa'(\frac q{t_k})=2^{-m}\frac1{t_jt_k}\Gamma(\frac p{t_j},\frac q{t_k})$, now with $\Gamma(u,v)=\frac{2^m}4[\kappa(u+2^{-m}v)-\kappa(u-2^{-m}v)]\kappa'(v)$, supported in $[\frac14,4]\times[\frac12,2]$, and $\int\Gamma(u,v)du=0$ for all $v$. Let $\bar\eta(u)=\int\Gamma(u,v)dv$; then $\int\bar\eta=0$ and
$\bar\eta/C$ is admissible in Proposition 8.1 if $N_4$ is large. The function $\Gamma(u,v)-\bar\eta(u)\varrho(v)$ has vanishing integrals in both variables; by Lemma 6.2(b) it contributes at most $C2^{-m}\int U_j^*U_k^*d\nu$. The remaining term is $2^{-m}\int U_j^{\bar\eta}\,n_k^\varrho\,d\nu$. Since $\varrho$ and $2\varrho(2\,\cdot)$ have the same integral,
$|n_{i+1}^\varrho-n_i^\varrho|\le CU_i^*$, so
$$\Big|\int U_j^{\bar\eta}n_k^\varrho d\nu\Big|\le\Big|\int U_j^{\bar\eta}n_j^\varrho d\nu\Big|+C\int U_j^*\sum_{i=j}^{k-1}U_i^*\,d\nu .$$

*Step 5 (summation).* For the $j$ in question $t_i\ge64\delta$ for all $i\le k=j+m$. By Lemma 7.1 $\sum_j\mathcal X_{j,j+m}\le Cm^2\sum_{t_i\ge64\delta}(\mathcal X_{i,i+1}+|U_i^*|^2)$, and $\sum_jU_j^*\sum_{i=j}^{j+m}U_i^*\le C(m+1)\sum_{t_i\ge64\delta}|U_i^*|^2$. Lemmas 6.1, 7.2 and Proposition 8.1 give the bound
$Cn^62^{-m}(1+m)^2(\mathcal C_\delta+\Lambda^2\nu(\mathbb R^d))$. $\square$

*Convention.* By the symmetry in $y,z$ the same bound holds for $\sum_k|W^{(n)}_{k+m,k}|$. For complex valued $\kappa,\kappa'$ apply the proposition to real and imaginary parts.

---

## 10. (iii) controls $\mathcal C_\delta$

> **Proposition 10.1.** Let $s=1$ and let $\nu$ be a finite measure with growth $\Lambda$. For all $\delta>0$: $\displaystyle\ \mathcal C_\delta\le C\Big(\int S_\nu^2d\nu+\Lambda^2\nu(\mathbb R^d)\Big)$.

*Proof.* Let $\chi_0$ be as in the proof of Lemma 6.3, $\phi(p)=\sum_{j:\,t_j\ge64\delta}\chi_0(\frac p{t_j})$; so $\phi=0$ on $(0,32\delta]$, $\phi=1$ on $[128\delta,\infty)$. Let $\tilde R\nu(x)=\int\phi(p)\mathsf K(y-x)d\nu(y)$. Then $|R_\delta\nu+\tilde R\nu|\le\int_{\delta<p<128\delta}\frac{d\nu(y)}p\le C\Lambda$, and by (1.2), (5.0)
$$\mathcal C_\delta\le6\int|R_\delta\nu|^2d\nu+C\Lambda^2\nu(\mathbb R^d)\le12\int|\tilde R\nu|^2d\nu+C\Lambda^2\nu(\mathbb R^d). \tag{10.1}$$
Let $0<\varepsilon\le\varepsilon_0$ and write $\int|\tilde R\nu|^2d\nu=I_1+I_2$,
$$I_1=\iiint\phi(p)\phi(q)\frac{\cos\theta}{pq}h\Big(\varepsilon\log\frac pq\Big)d\nu^3,\qquad I_2=\iiint\phi(p)\phi(q)\frac{\cos\theta}{pq}\Big[1-h\Big(\varepsilon\log\frac pq\Big)\Big]d\nu^3 .$$
By Lemma 3.1 (with $32\delta$ for $\delta$ and $b=4$) $I_1\le C(\varepsilon)(\int S_\nu^2d\nu+\Lambda^2\nu(\mathbb R^d))$. In $I_2$ insert the sums that define $\phi(p)$, $\phi(q)$. With $u=p/t_j$, $v=q/t_k$, $\kappa_0(v)=\chi_0(v)/v$, the $(j,k)$ term is
$\iiint\frac1{t_jt_k}\Gamma_{k-j}(\frac p{t_j},\frac q{t_k})\cos\theta\,d\nu^3$ with $\Gamma_m(u,v)=\kappa_0(u)\kappa_0(v)\big[1-h\big(\varepsilon(m\log2+\log\frac uv)\big)\big]$. By (3.1), $h'(0)=0$ and $|h^{(k)}|\le1$, every $C^A$ norm of $\Gamma_m$ is at most $C_A\varepsilon^2(1+|m|)^2$. As in Lemma 6.2 (with a cut-off supported in $(\frac12,2)$ that is $1$ on $\operatorname{supp}\chi_0$)
$\Gamma_m(u,v)=\sum_{a,b}\gamma_{ab}\alpha_a(u)\alpha_b(v)$ with functions $\alpha_a\in C_c^\infty((\frac12,2))$ that do not depend on $m$, $\varepsilon$, $\|\alpha_a\|_{C^{N_4}}\le C(1+|a|)^{N_4}$, and $\sum_{a,b}|\gamma_{ab}|(1+|a|)^{N_4}(1+|b|)^{N_4}\le C\varepsilon^2(1+|m|)^2$. By Proposition 9.1 with $n=1$
$$|I_2|\le\sum_{m\in\mathbb Z}C\varepsilon^2(1+|m|)^22^{-|m|/2}\big(\mathcal C_\delta+\Lambda^2\nu(\mathbb R^d)\big)\le C_2\varepsilon^2\big(\mathcal C_\delta+\Lambda^2\nu(\mathbb R^d)\big).$$
Choose $\varepsilon=\varepsilon(d,\varphi)$ with $12C_2\varepsilon^2\le\frac12$. As $\mathcal C_\delta<\infty$, (10.1) gives the claim. $\square$

---

## 11. $\mathcal C_\delta$ controls all odd kernels: proof of Theorems 2 and 3 for $s=1$

> **Proposition 11.1.** There is $M=M(d)$ such that for every finite $\nu$ with growth $\Lambda$, $\delta>0$ and $K\in\mathcal K(1,M)$: $\displaystyle\int|T_{K,\delta}\nu|^2d\nu\le C(\mathcal C_\delta+\Lambda^2\nu(\mathbb R^d))$.

*Proof.* Let $\phi$ be as in Section 10 and $\tilde T\nu(x)=\int\phi(p)K(y-x)d\nu(y)$; $K$ is odd, so $|T_{K,\delta}\nu+\tilde T\nu|\le C\Lambda$. Write $K(u)=|u|^{-1}\Omega(|u|,\frac u{|u|})$; $\Omega(\rho,\cdot)$ is odd. Expand $\Omega(\rho,\omega)=\sum_{n\text{ odd}}\sum_{m=1}^{D_n}\psi_{nm}(\rho)Y_{nm}(\omega)$, $\psi_{nm}(\rho)=\int\Omega(\rho,\omega)Y_{nm}(\omega)d\sigma$.
Since $\Delta_SY_{nm}=-n(n+d-2)Y_{nm}$, integration by parts on the sphere gives $|(\rho\partial_\rho)^a\psi_{nm}(\rho)|\le Cn^{-2A}$ for $a\le N_4$, if $M\ge N_4+2A$; $A=A(d)$ will be chosen. For fixed $(n,m)$ let $\kappa_j(v)=\chi_0(v)v^{-1}\psi_{nm}(t_jv)$; $\|\kappa_j\|_{C^{N_4}}\le Cn^{-2A}$. For the function
$\tilde T^{nm}\nu(x)=\int\phi(p)p^{-1}\psi_{nm}(p)Y_{nm}(\omega_y)d\nu(y)$ we get, adding the squares for all harmonics of degree $n$ with the same radial profile $\psi_{nm}$,
$$\int|\tilde T^{nm}\nu|^2d\nu\le\sum_{m'=1}^{D_n}\int\Big|\int\phi(p)p^{-1}\psi_{nm}(p)Y_{nm'}(\omega_y)d\nu(y)\Big|^2d\nu(x)=D_n\sum_{t_j,t_k\ge64\delta}W^{(n)}_{jk}[\kappa_j,\kappa_k]\le CD_nn^{6-4A}(\mathcal C_\delta+\Lambda^2\nu(\mathbb R^d))$$
by Proposition 9.1 and $\sum_m2^{-|m|/2}<\infty$. Since $D_n\le Cn^{d-2}$ and $|Y_{nm}|\le D_n^{1/2}$, for large $A$ the expansion of $\tilde T\nu$ converges absolutely and $\sum_{n,m}(D_nn^{6-4A})^{1/2}<\infty$. The triangle inequality in $L^2(\nu)$ gives the claim. $\square$

*Theorem 2 for $s=1$* follows from Propositions 11.1 and 10.1. *Theorem 3:* $\mathcal C_\delta\le6\int|R_\delta\nu|^2d\nu+C\Lambda^2\nu(\mathbb R^d)$ and Proposition 11.1. The second statement of Theorem 3 is proved in Section 12. $\square$

---

## 12. End of the proof of Theorem 1

*(b).* Let $Q$ be a cube, $\nu=\mathbf 1_Q\mu$. By (a) $\nu$ is a finite measure with growth $\Lambda=CN$, and $\int S_\nu^2d\nu=\int_Q|\mathcal S_\mu\mathbf 1_Q|^2d\mu\le N^2\mu(Q)$. Theorem 2 gives (b).

*(c).* We use the non-homogeneous $T1$ theorem of Nazarov, Treil and Volberg [NTV97, NTV03] in the following form (it is quoted and used in this form, for the Riesz kernels, in [ENV10, §5, (5.3)]). *Let $s>0$, let $\mu$ be a measure on $\mathbb R^d$ with $\mu(B(x,r))\le\Lambda r^s$, and let $k(x,y)=-k(y,x)$ satisfy $|k(x,y)|\le A|x-y|^{-s}$ and
$|k(x,y)-k(x',y)|\le A\frac{|x-x'|}{|x-y|^{s+1}}$ for $|x-x'|\le\frac12|x-y|$. If the truncated operators satisfy $\int_Q|T_\delta(\mathbf 1_Q\mu)|^2d\mu\le A\mu(Q)$ for all cubes $Q$ and all $\delta>0$, then they are bounded on $L^2(\mu)$, uniformly in $\delta$.* For $k(x,y)=K(x-y)$, $K\in\mathcal K(s,M)$, $M\ge1$, all hypotheses have been verified. $\square$

*Remark (other testing conditions).* Theorem 2 with $\nu=\mathbf 1_E\mu$ gives (b) for every bounded Borel set $E$ in place of $Q$. If $E,F$ are disjoint, then $T_{K,\delta}(\mathbf 1_F\mu)=T_{K,\delta}(\mathbf 1_{E\cup F}\mu)-T_{K,\delta}(\mathbf 1_E\mu)$, so $\int_E|T_{K,\delta}(\mathbf 1_F\mu)|^2d\mu\le CN^2(\mu(E)+\mu(F))$; for instance
$\int_{2Q}|T_{K,\delta}(\mathbf 1_Q\mu)|^2d\mu\le CN^2\mu(2Q)$. So the hypotheses of the other usual versions of the $T1$ theorem hold as well. The bound in (c) depends only on $d,s,\varphi,N$ and the kernel constants.

*Second statement of Theorem 3.* Let $N$ be a bound for the norms of $f\mapsto R_\delta(f\mu)$ on $L^2(\mu)$. In the proof of the claim in Section 2 replace $\mathcal S_\mu$ by $R_\delta$ with $\delta<\ell/m$: for $x\in Q_2$ the $i$-th component gives $|R_\delta(\mathbf 1_{Q_1}\mu)(x)|\ge\frac\ell m(\sqrt d\,\ell)^{-2}\mu(Q_1)$. So $\mu$ has growth $CN$. Then
$\int_Q|T_{K,\delta}(\mathbf 1_Q\mu)|^2d\mu\le CN^2\mu(Q)$ by the first statement with $\nu=\mathbf 1_Q\mu$, and the $T1$ theorem applies. $\square$

---

## 13. What is answered, and what is not

**The question** (source, §1.3, and the sheet): a proof of (iii)⇒(ii), or of (ii)⇒(i), that does not go through (iv). Here (i) = all singular integrals with smooth odd kernels are bounded on $L^2(\mu)$; (ii) = all singular integrals of Mattila–Preiss type $\frac{x}{|x|^{s+1}}\psi(|x|)$ are bounded; (iii) = $\mathcal S_\mu$ is bounded; (iv) = the Wolff energy condition ($s\notin\mathbb Z$) or growth and the Jones
energy condition ($s\in\mathbb Z$); $\mu$ non-atomic, locally finite.

*For $0<s\le1$ the question is answered:* Theorem 1 proves (iii)⇒(i) directly. Since (i)⇒(ii) is trivial and (ii)⇒(iii) is the random sign argument given in the source, all implications between (i), (ii), (iii) now have direct proofs, in particular (iii)⇒(ii) and (ii)⇒(i). For (ii)⇒(i) only the kernel $\psi\equiv1$ is needed (Lemmas 4.1, 4.3 for $s<1$; Theorem 3 for $s=1$).

*In which sense the proof is direct.* No energy, no $\beta$-numbers, no approximating planes or graphs, no compactness, no stopping times. What is used: Plancherel's theorem in the variable $\log|x-y|$, symmetrization over the three points of a triple, and forms whose sum over the three points vanishes or is known.
For $0<s<1$ the pointwise bound $L^{-2s}$ appears in Lemmas 4.1–4.3; its triple integral is comparable to the Wolff energy, so for $s<1$ (iv) is a by-product, but it is not used: the symmetrized kernels are compared with each other. For $s=1$ the symmetrized form of $\int|R_\delta\nu|^2$ (Menger curvature) is used as an algebraic expression; its relation to the Jones energy (a theorem of Azzam and
Tolsa) is not used.

**What stays open: $s>1$.** The following parts of the proof are special for $s=1$. (1) For $s>1$ the vertex sum of the Riesz form is not positive and does not measure the distance of a triple from an $s$-plane; for $s\ge2$ every triple lies in an $s$-plane. In Sections 7–9 the curvature absorbs all terms that vanish on collinear triples. For $s>1$ these terms have to be removed by null forms. (2) The positive form
of Section 5 has an analogue for $1<s\le3$ in all dimensions and for many other pairs (`targets/riesz-square-function/`), so the square functions with cancellation are controlled by the Riesz transform there; but the averages of degree $l\ge3$, $l$ odd, are controlled only with the condition $\int\varphi(t)t^{s-1}dt=0$. (3) The step (iii) ⇒ (boundedness of the Riesz transform) may be accessible for more $s$ by the linear
programme of `LEAD_null_forms.md` or by a perturbation argument like that of Section 10.

---

## 14. Literature

Read for this report: [JNT18] (arXiv:1612.04754, introduction); V. Chousionis, L. Prat, X. Tolsa, *Square functions of fractional homogeneity and Wolff potentials*, IMRN 2016, 2295–2319 (arXiv:1410.5272, introduction and outline); [Tol04] X. Tolsa, *$L^2$ boundedness of the Cauchy transform implies $L^2$ boundedness of all Calderón–Zygmund operators associated to odd kernels*, Publ. Mat. 48 (2004), 445–479
(introduction, §4); P. Chunaev, J. Mateu, X. Tolsa, *A family of singular integral operators which control the Cauchy transform*, Math. Z. 294 (2020), 1283–1340 (arXiv:1803.02854, introduction, §2). Also looked at: X. Tolsa's survey in the Proceedings of the ICM 2026 (vol. 2; the implication for $d-1$ dimensional measures is quoted there through square functions with $\beta$-coefficients). Five web searches (01:31–01:38 PT), after the proofs were written, found no direct proof; the sheet's list of the works citing [JNT18] was not repeated.

* **$0<s<1$.** That the Wolff energy condition characterizes the boundedness of the $s$-Riesz transform is due to Mateu, Prat and Verdera (J. Reine Angew. Math. 578 (2005), 201–223); it rests on Prat's inequality (Lemma 4.1; IMRN 2004). The implication from the square function to the Wolff energy is [JNT18, Theorem 1.1] (all $s\notin\mathbb Z$, by compactness) and, for a.e. finiteness, Mayboroda–Volberg (C. R. Math. Acad. Sci. Paris 347 (2009)).
The idea to insert a positive definite factor $h(\varepsilon\log\frac pq)$ and to symmetrize was not found; the resulting one-page proof of (iii)⇒(i) seems to be new.
* **$s=1$.** That (iii) implies the Jones energy condition is [JNT18, Theorem 1.2]; that the latter implies (i) is Girela-Sarrión's theorem (J. Anal. Math. 137 (2019)). For $d=2$ Theorem 3 is Tolsa's theorem ([Tol04, Theorem 1.1 and Main Lemma 4.1]: $\|T_\mu1\|^2_{L^2(\mu)}\lesssim\mu(\mathbb C)+c^2(\mu)$); his proof, and all others that we know, use the corona decomposition of a measure with finite curvature. The proof here does not. Comparison of
symmetrized kernels ("permutations") is the method of Melnikov, Melnikov–Verdera, Chousionis–Mateu–Prat–Tolsa and Chunaev–Mateu–Tolsa; there it is applied to kernels that are homogeneous of degree $-1$, for which the symmetrization vanishes on collinear triples. In particular [Tol04, §1] reports a simple argument of J. Verdera for Theorem 3 in the case of smooth *homogeneous* kernels. For general kernels $\frac{x}{|x|^2}\psi(|x|)$ (the class (ii) of the question) the symmetrization does not vanish on collinear triples, and this is where Sections 7–9, in particular the null form of Section 8, are needed.
* **The form $B$.** For $1<s<d$ the analogous form and its multipliers are in `targets/riesz-square-function/constructor_A.md`; the case $s=1$, with the explicit expansion (5.2)–(5.3) valid in all dimensions at once, was not there.
* **$T1$ theorem.** F. Nazarov, S. Treil, A. Volberg, IMRN 1997, no. 15, 703–726 [NTV97]; Acta Math. 190 (2003), 151–239 [NTV03]. For the form with the testing condition on $Q$ only: [Tol04, Remark 4.2], and V. Eiderman, F. Nazarov, A. Volberg, *Vector-valued Riesz potentials: Cartan-type estimates and related capacities*, Proc. Lond. Math. Soc. 101 (2010) [ENV10], §5, for the Riesz kernels in $\mathbb R^d$.

Verdicts: the equivalence of (i)–(iv): KNOWN ([JNT18] with [MPV05], [GS19]). Direct proofs of (iii)⇒(i), (iii)⇒(ii), (ii)⇒(i) for $0<s\le1$: NEW AS FAR AS WE CAN TELL. Theorem 3 as a statement: KNOWN for $d=2$ (Tolsa); for $d\ge3$ it follows from known results through the Jones energy; for homogeneous kernels a direct proof was known (Verdera). Its proof for general kernels: new as far as we can tell.

---

## 15. Steps to attack hardest

1. **(5.2), (5.3)** (explicit positive expansion; one computation, checked numerically) and the lower bound for $w_0$, $w_1$ in (5.5): polynomial decay $|\tau|^{-d}$ is obtained by summing over $n\asymp\tau^2$.
2. **Lemma 6.1:** passage from the integral over $\tau$ to the discrete scales $t_i\ge16\delta$ and to suprema over a class of bumps.
3. **Lemma 7.1:** chain of directions when the density varies; it is a pointwise inequality in $x$ for arbitrary measures.
4. **Lemma 8.2:** $W$ is smooth off the origin, $\hat\Theta(0)=0$; decay $|w|^{-4}$ of $G$. **Lemma 8.3:** the error is quadratic in the angle, uniformly in the shape of the triangle (also for one short side).
5. **Proposition 9.1, Step 2:** the terms of first order in $\sin\theta$ vanish because the whole family $(Y_{nm})_m$ is used; for a single scalar kernel this is false. **Step 4:** the linear term $\int U_j^{\bar\eta}n_j^\varrho d\nu$.
6. **Proposition 10.1:** absorption; the gain $\varepsilon^2(1+|m|)^2$ against $2^{-|m|/2}$; finiteness of $\mathcal C_\delta$.
7. **Truncations:** error terms $O(\Lambda^2\nu(\mathbb R^d))$ are uniform in $\delta$ everywhere ((1.2), (5.6), Lemma 7.2, Proposition 8.1).

---

## 16. Proposed sheet text (LaTeX)

```latex
\section{Our progress}
\textbf{Direct proofs for $0<s\le1$.} Let $d\ge2$, $0<s\le1$, and let $\mu$ be a non-atomic locally finite measure on $\R^d$.
\begin{theorem*}
If $\mathcal S_\mu$ is bounded on $L^2(\mu)$ with norm $N$, then $\mu(B(x,r))\le CNr^s$, and for every odd kernel $K$ with
$|\partial^\alpha K(x)|\le|x|^{-s-|\alpha|}$, $|\alpha|\le M(d)$, every cube $Q$ and every $\delta>0$
\[\int_Q\Bigl|\int_{Q\setminus B(x,\delta)}K(x-y)\,d\mu(y)\Bigr|^2d\mu(x)\le CN^2\mu(Q),\qquad C=C(d,s,\varphi).\]
\end{theorem*}
By the non-homogeneous $T1$ theorem this is (iii)$\Rightarrow$(i). With the trivial implication (i)$\Rightarrow$(ii) and the random sign argument (ii)$\Rightarrow$(iii)
all implications between (i), (ii), (iii) have direct proofs in this range. The energies (iv), approximation by lines and corona decompositions are not used.

\emph{Proof for $s<1$ (one page).} Let $p=|x-y|$, $q=|x-z|$, $\mathsf K(u)=u|u|^{-s-1}$, and let $h$ be positive definite, $h(0)=1$, with Fourier transform supported
near $0$, where the Mellin transform of $v^{s+1}\varphi(v)$ has no zero. By Plancherel's theorem in $\log|x-y|$ the form
$F=\mathsf K(y-x)\cdot\mathsf K(z-x)\,h(\varepsilon\log\frac pq)$ satisfies $0\le\iint F\,d\nu d\nu\le C(S_\nu^2+\Lambda^2)$. Its sum over the three points of a triple is at least
$cL^{-2s}$, $L$ the longest side (for $h=1$ this is Prat's inequality), and the corresponding sum for any odd kernel is at most $CL^{-2s}$.

\emph{Proof for $s=1$.} The sum over the three points of
$\frac1{p^2}\log\frac qr+\frac1{q^2}\log\frac pr+\mathsf K(y-x)\cdot\mathsf K(y-z)+\mathsf K(z-x)\cdot\mathsf K(z-y)$, $r=|y-z|$, is the square of the Menger curvature, and the form is positive
in every dimension: it equals $\frac1{pq}\sum_n\cos^n\theta\,\beta_n(\log\frac pq)$ with explicit $\beta_n$ whose Fourier transforms are positive. So all averages of degree $0$
(with cancellation) and $1$ are square summable over the scales, in terms of $\int|R^1\nu|^2d\nu$. For two scales $2^{-j},2^{-k}$ of an odd kernel one uses the antisymmetry in the finer scale.
Terms that vanish on collinear triples are absorbed by the curvature. What remains is a trilinear expression on the line that is linear in the averages with cancellation; it becomes
quadratic after adding a form whose sum over the three points vanishes, found by multiplying the symbol by $\frac{\xi_2^2\xi_3^2}{\xi_1^2\xi_2^2+\xi_2^2\xi_3^2+\xi_3^2\xi_1^2}$ on
$\xi_1+\xi_2+\xi_3=0$. The result is $O(2^{-|j-k|/2})$. This bounds every odd kernel by $R^1$, and, applied to $1-h(\varepsilon\log\frac pq)$, it bounds $R^1$ by $\mathcal S_\mu$.
For $d=2$ the first of these statements is Tolsa's theorem \cite{Tol04}; the proof given here has no corona decomposition.

\emph{Open:} $s>1$.
```

---

**Code** (`code_A/`, sanity checks only, one thread; no step of the proof depends on them): `check_s1_form.py` ((5.1)–(5.3)); `check_line_null_form.py` (Lemmas 8.2, 8.3: vanishing integrals, equality on collinear triples, decay, and the uniform bound $C\sin^2\theta\,(1+M)^{-4}$ for triangles);
`check_antisymmetrization.py` (Proposition 9.1: Step 1 as an identity on random point sets, Step 2 the bound $C2^{-m}\sin^2\theta$).

**Times (PT, 22 December 2026).** Lead and background read 01:02–01:17; proof for $s=1$ found 01:10–01:22; checks 01:23–01:25 and 01:38; written 01:27–01:32; re-read line by line and corrected 01:33–01:38.

---

## Errata after the audit (22 December 2026)

Added after the hostile audit (`audit_hostile_A.md`, VALID WITH FIXES) and the blind reconstruction (`blind_reconstruction_A.md`, level 1, all claims VALID). The text above is not changed; its md5 was fb9292ea41215b405debbfa1c20e5274. No estimate, constant or hypothesis changes. The corrections concern the description of the result, credits and references; where they differ from the text above, they replace it.

1. **(F1) $s<1$ and the Wolff energy** (Status, Sections 13 and 16). Let $\mathcal W(\nu)=\int\int_0^\infty\big(\frac{\nu(B(x,r))}{r^s}\big)^2\frac{dr}r\,d\nu(x)$. Then $\iiint\max(p,q)^{-2s}d\nu^3=2s\,\mathcal W(\nu)$, and $\max(p,q)\le L\le2\max(p,q)$. So $\iiint L^{-2s}d\nu^3$ is comparable to $\mathcal W(\nu)$, and for $0<s<1$ the proof compares both sides, triangle by triangle, with the density of the Wolff energy. It is at the same time a short proof of (iii)⇒(iv)⇒(i).
   The sentence "the energies (iv) are not used" is correct without a comment only for $s=1$. For $s<1$ write: the symmetrized kernels are compared with each other, and the number $L^{-2s}$ between them is the density of the Wolff energy.
2. **(F2) Two cases of (ii)⇒(i) were known.** The kernel $\psi\equiv1$ alone (the $s$-Riesz transform) implies (i) for $0<s<1$ by Mateu, Prat and Verdera (2005), through the Wolff energy, and for $s=1$, $d=2$ by Tolsa (2004), through a corona decomposition for measures with finite curvature, not through the Jones energy. New for (ii)⇒(i) is the analytic proof for $s=1$.
3. **(F3) Section 14, last paragraph.** Replace "for $d\ge3$ it follows from known results through the Jones energy" by "for $d\ge3$ we found no reference". The comparison of the curvature with the Jones energy (Azzam–Tolsa 2015, Theorem 1.4) and Tolsa's theorem of 2004 are stated for the plane.
4. **(F4) The class (ii).** The functions $\psi$ in (ii) are smooth on the open half-line $(0,\infty)$, with $|\psi^{(k)}(t)|\le C_kt^{-k}$. The source writes $C^\infty([0,\infty))$. If $\psi$ is smooth at $0$ and $\mu$ has compact support, the kernel differs from $\psi(0)x|x|^{-s-1}$ by $O(|x|^{1-s})$; so with the literal reading (ii) would only say, for such $\mu$, that the $s$-Riesz transform is bounded, while the random sign argument uses functions $\psi$ that vary on arbitrarily small scales.
   In (ii)⇒(iii) one also uses that the norms are bounded uniformly on bounded sets of $\psi$ (Banach–Steinhaus theorem). The proofs above do not depend on this point: (iii)⇒(i) is direct, and (ii)⇒(i) uses only $\psi\equiv1$.
5. **(F5) Credit.** That averages of degree $0$ with cancellation are controlled by the Cauchy transform is known in the plane: X. Tolsa, *Rectifiable measures, square functions involving densities, and the Cauchy transform*, Mem. Amer. Math. Soc. 245 (2017), no. 1158, Theorem 1.3 (for sharp balls, by a corona decomposition).
6. **(F6) The $T1$ theorem, Section 12.** Two references for the form that is used. (a) X. Tolsa, *Painlevé's problem, analytic capacity and curvature of measures*, European Congress of Mathematics (Stockholm 2004), 459–476, DOI 10.4171/009-1/28, Theorem 4, (a)⇔(c): exactly this form (growth $r^n$, testing on cubes, no doubling condition). (b) X. Tolsa, *Littlewood–Paley theory and the T(1) theorem with non-doubling measures*, Adv. Math. 164 (2001), no. 1, 57–116, arXiv:math/0006039, Theorem 1.3: every real growth exponent $0<n\le d$; its hypotheses follow from (b) of Theorem 1 for the cube $2Q$, the growth and the antisymmetry.
7. **(F7) The place of the question.** In the arXiv version it is in Section 1.4 ("Singular integrals and square functions"), after Theorem 1.3. The source truncates at $|x-y|\ge\varepsilon$; the difference to $|x-y|>\delta$ is trivial.
8. **Two known parts.** (a) For $s=1$ and kernels that are homogeneous of degree $-1$ the symmetrization is bounded pointwise by a multiple of the square of the Menger curvature. Presumably this is the simple argument for homogeneous kernels (of class $C^3$) that Tolsa (2004) attributes to J. Verdera; `blind_reconstruction_A.md`, 10.1, has a proof for class $C^2$ in all dimensions. (b) The use of Lemma 4.3 is the known symmetrization argument of Mateu, Prat and Verdera (written out in Jaye–Nazarov, J. Eur. Math. Soc. 21 (2019), Appendix A).
9. **$s>1$.** A further study, `constructor_A2.md`, has not been audited. It proves no implication of the source for $s>1$.
