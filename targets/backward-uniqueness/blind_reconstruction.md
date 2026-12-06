# Blind reconstruction: failure of backward uniqueness for small Lipschitz $G$ (setting of Nazarov–Zumbrun, arXiv:2203.14862)

Role: blind reconstructor. **Level used: level 1** (original hypotheses and claimed conclusion only).
Sources consulted before Phase 1 was written: `targets/ROLES.md` and the source TeX `data/src/P134/main.tex`
(only for definitions: the notion of weak $L^2_{loc}$ solution in §1, and the open question at the end of §5).
No other file of `targets/backward-uniqueness/` was opened before this Phase 1 section was complete.

---

## Phase 1 — independent reconstruction

### Statement proved

**Theorem.** For every $\gamma>0$ and $\varepsilon>0$ there exist: the separable real Hilbert space $H=\ell^2(\mathbb N_0)$;
a bounded, self-adjoint, injective operator $A$ on $H$ that is not boundedly invertible; a map $G:H\to H$ with $G(0)=0$ and
$\|G(y)-G(z)\|\le 0.429\,\min(\gamma,1)\,\|y-z\|\le\gamma\|y-z\|$ for all $y,z\in H$; a finite time $t'$; and $x\in C((0,\infty);H)$ such that

* $Ax\in C^1((0,\infty);H)$ and $(d/dt)(Ax)(t)=-x(t)+G(x(t))$ for **every** $t>0$ (so $x$ is a weak $L^2_{loc}$ solution in the sense of the source: $x\in L^2_{loc}$, $Ax\in H^1_{loc}$, equation in $L^2_{loc}$);
* $\sup_{t>0}\|x(t)\|=\varepsilon$;
* $x(t)\neq 0$ for every $t\in(0,t')$, and $x(t)=0$ for every $t\ge t'$.

**[proved]** (Sections 1–8 below.) Since $x\equiv0$ is also a weak solution and the two coincide on $[t',\infty)$,
backward uniqueness of small $L^\infty$ solutions fails for Lipschitz $G$ with arbitrarily small Lipschitz constant.

Without loss of generality $0<\gamma\le 1$ (for $\gamma>1$ use the example built for $\gamma=1$).

### 0. Mechanism (heuristic only, not used in the proof)

*Inverse design.* Choose the curve $x(t)$ first and **define** $G$ on its image by $G(x(t)):=x(t)+Ax'(t)$. The equation then holds
by construction. Everything reduces to: the map $x(t)\mapsto x(t)+Ax'(t)$ must be well defined and **globally** $\gamma$-Lipschitz on
$K=\{x(t)\}\cup\{0\}$; then extend to $H$ by the Kirszbraun–Valentine theorem. Testing the pair $(x(t),0)$ gives the necessary condition
$\|x+Ax'\|\le\gamma\|x\|$: the curve must solve the free equation $Ax'=-x$ up to a relative error $\le\gamma$, and still reach $0$ in finite time.

Free modes decay like $e^{-t/a_j}$, so the free flow pushes mass toward *slow* modes. The forcing must push mass toward *fast* modes, but it is
too weak (relative size $\gamma$) to create or sustain a dominant mode decaying at a different rate. The way out is to take eigenvalues
$a_j=q^j$ with $q$ **close to 1**, so consecutive modes decay at almost the same rate. In step $j$ the state is **rotated** slowly from
$e_j$ to $e_{j+1}$ while its radius decays at the free rate. A rotation at angular speed $\omega/a_j$ costs a forcing of relative size
$\approx\omega$, and the mismatch of the two decay rates inside the plane costs $\approx 1-q$.

Step $j$ takes a time $\kappa a_j$ with $\kappa\approx1/\gamma$. These times are summable, $\sum_j\kappa q^j=\kappa/(1-q)$, and each step
multiplies the radius by at most $e^{-\kappa}$, so the radius reaches $0$ at the finite time $t'=\kappa/(1-q)$.

Two design constraints come from Lipschitz continuity of the forcing along the curve:

* the rotation speed must vanish at the junctions ($\beta'(0)=\beta'(1)=0$ below);
* the radial decay rate must interpolate continuously between $1/a_j$ and $1/a_{j+1}$ (the function $b$ below).

Without them, $x+Ax'$ jumps at the junctions while $x$ is continuous. Global (not only infinitesimal) control comes from a chord–arc
property: the curve is almost radial, so $\|x(s)-x(t)\|\ge\|x(s)\|-\|x(t)\|$ is comparable to the arc length between the two points.

### 1. Data

Fix $0<\gamma\le1$ and $\varepsilon>0$, and set
$$
p:=\gamma/4,\qquad q:=1-p\in[3/4,1),\qquad \kappa:=6\pi/\gamma,\qquad W:=\frac{3\pi}{4\kappa}=\frac{\gamma}{8}.
$$

* **Space and operator.** $H=\ell^2(\mathbb N_0)$ (real) with orthonormal basis $(e_j)_{j\ge0}$, and $Ae_j=a_je_j$ with $a_j:=q^j$.
  $A$ is bounded ($\|A\|=1$), self-adjoint, injective (all $a_j>0$), and **not boundedly invertible** ($\|Ae_j\|=q^j\to0$ with $\|e_j\|=1$).
* **Time grid.** $T_0:=0$ and $T_{j+1}:=T_j+\kappa a_j$. Hence $T_j=\kappa(1-q^j)/p\uparrow t':=\kappa/p=24\pi/\gamma^2<\infty$.
* **Profile.** $\beta(\sigma):=3\sigma^2-2\sigma^3$ on $[0,1]$. Then $\beta(0)=0$, $\beta(1)=1$, $\beta'(\sigma)=6\sigma(1-\sigma)\in[0,3/2]$,
  $\beta'(0)=\beta'(1)=0$, and $|\beta''(\sigma)|=|6-12\sigma|\le 6$.
* **Per-interval quantities.** For $t\in[T_j,T_{j+1}]$ let $\sigma=\sigma_j(t):=(t-T_j)/(\kappa a_j)\in[0,1]$ and
  $$
  \theta_j:=\tfrac{\pi}{2}\beta(\sigma),\qquad \omega_j:=\tfrac{\pi}{2}\beta'(\sigma)/\kappa\in[0,W],\qquad
  \mu_j:=\frac{1}{1-p\sin^2\theta_j}\in[1,1/q]\subset[1,4/3],
  $$
  $$
  u_j:=\cos\theta_j\,e_j+\sin\theta_j\,e_{j+1},\qquad v_j:=-\sin\theta_j\,e_j+\cos\theta_j\,e_{j+1}.
  $$
  These are $C^\infty$ functions of $t$ on the **closed** interval $[T_j,T_{j+1}]$.
* **Decay rate.** $b(t):=a_j/\mu_j(t)=a_j(1-p\sin^2\theta_j(t))$ for $t\in[T_j,T_{j+1})$. At $T_{j+1}$ the left limit is
  $a_j(1-p)=a_{j+1}$ and the value is $a_{j+1}(1-0)=a_{j+1}$. So $b$ is continuous and positive on $[0,t')$, with $q a_j\le b\le a_j$ on $[T_j,T_{j+1}]$.
* **Radius.** $R(t):=\varepsilon\exp\!\big(-\int_0^t du/b(u)\big)$ for $t\in[0,t')$. Then $R\in C^1([0,t'))$ and $R'=-R/b$.
* **Curve.** $x(t):=R(t)\,u_j(t)$ for $t\in[T_j,T_{j+1})$, $j\ge0$, and $x(t):=0$ for $t\ge t'$.

### 2. Lemma 1 (the curve) [proved]

(a) $R$ is strictly decreasing, $R(0)=\varepsilon$, $R(T_j)\le\varepsilon e^{-j\kappa}$, and $R(t)\to0$ as $t\uparrow t'$.

(b) $\|x(t)\|=R(t)$ on $(0,t')$. Hence $x(t)\ne0$ there, $t\mapsto x(t)$ is injective on $(0,t')$, $\sup_{t>0}\|x(t)\|=\varepsilon$,
and $x$ is continuous on $(0,\infty)$.

(c) On each closed interval $[T_j,T_{j+1}]$ (one-sided derivatives at the endpoints), $x=Ru_j$ is $C^\infty$ with
$$
x'=\frac{R}{a_j}\big(-\mu_j u_j+\omega_j v_j\big),\qquad \|x'\|=\frac{R}{a_j}\sqrt{\mu_j^2+\omega_j^2}.
$$
The one-sided derivatives agree at every $T_{j+1}$, so $x\in C^1((0,t');H)$.

*Proof.* (a) $b\le a_j$ on $[T_j,T_{j+1}]$ gives $\int_{T_j}^{T_{j+1}}du/b\ge\kappa a_j/a_j=\kappa$, hence $\int_0^{T_j}du/b\ge j\kappa$.
Monotonicity follows from $b>0$, and $R(t)\to 0$ because $\int_0^t du/b$ is increasing and unbounded as $t\uparrow t'$.

(b) $u_j$ is a unit vector, and injectivity follows from strict monotonicity of $\|x(t)\|=R(t)$. Continuity:

* inside $(T_j,T_{j+1})$ it is clear;
* at $T_{j+1}$ the left limit is $R(T_{j+1})(\cos\tfrac\pi2 e_j+\sin\tfrac\pi2 e_{j+1})=R(T_{j+1})e_{j+1}=x(T_{j+1})$;
* at $t'$ it follows from (a);
* on $(t',\infty)$ it is trivial.

Finally $\sup_{t>0}\|x(t)\|=\lim_{t\downarrow0}R(t)=\varepsilon$.

(c) We have $R'=-R/b=-R\mu_j/a_j$, $\theta_j'=\frac{\pi}{2}\beta'(\sigma)\frac{1}{\kappa a_j}=\omega_j/a_j$ and $u_j'=\theta_j'v_j$. The norm
formula follows from orthonormality of $u_j,v_j$. At $T_{j+1}$:

* from the left, $\omega=0$, $\mu=1/q$, $u_j=e_{j+1}$, so $x'=-\frac{R}{qa_j}e_{j+1}=-\frac{R}{a_{j+1}}e_{j+1}$;
* from the right, $\omega=0$, $\mu=1$, $u_{j+1}=e_{j+1}$, so $x'=-\frac{R}{a_{j+1}}e_{j+1}$.

A continuous function that is $C^1$ on both sides with equal one-sided derivative limits is $C^1$. ∎

### 3. Lemma 2 (the forcing along the curve) [proved]

Let $g(t):=x(t)+Ax'(t)$ for $t\in(0,t')$. On $[T_j,T_{j+1}]$ we have $g=R\,F_j$, where
$$
F_j=F_u\,u_j+F_v\,v_j,\qquad F_u=-p\,\omega_j\sin\theta_j\cos\theta_j,\qquad
F_v=p\,\mu_j\sin\theta_j\cos\theta_j+\omega_j\,(1-p\cos^2\theta_j).
$$
Consequently:

* (i) $g$ is continuous on $(0,t')$, $C^\infty$ on each closed $[T_j,T_{j+1}]$ (for $j=0$, via the interval-0 formula, which extends
  to $t=0$), and $g(T_j)=0$ for all $j\ge1$, with $g(t)\to0$ as $t\downarrow0$;
* (ii) $\|F_j\|\le|F_u|+|F_v|\le\omega_j(1+p/2)+p\mu_j/2$;
* (iii) $g(t)\to0$ as $t\uparrow t'$.

*Proof.* On $\mathrm{span}(e_j,e_{j+1})$ we have $A=a_j(I-pP)$, where $P$ is the orthogonal projection onto $e_{j+1}$ (because
$a_{j+1}=a_j(1-p)$); outside this plane $x$ and $x'$ vanish. By Lemma 1(c), dropping the index $j$:
$$
g=R\big[u+(I-pP)(-\mu u+\omega v)\big]=R\big[(1-\mu)u+\omega v-p(-\mu\sin\theta+\omega\cos\theta)\,e_{j+1}\big],
\qquad e_{j+1}=\sin\theta\,u+\cos\theta\,v .
$$
The $u$-coefficient is $1-\mu(1-p\sin^2\theta)-p\omega\sin\theta\cos\theta=-p\omega\sin\theta\cos\theta$, because $\mu(1-p\sin^2\theta)=1$.
The $v$-coefficient is $\omega+p\mu\sin\theta\cos\theta-p\omega\cos^2\theta$.

(i) At $\sigma\in\{0,1\}$ we have $\omega=0$ and $\sin\theta\cos\theta=0$, so $F=0$ from both sides. Smoothness follows from Lemma 1(c),
and $R$ is $C^\infty$ on the closed interval because $R(t)=R(T_j)\exp(-\int_{T_j}^t\mu_j/a_j)$.

(ii) Use $|\sin\theta\cos\theta|\le\frac12$, $0\le1-p\cos^2\theta\le1$ and $\omega\ge0$.

(iii) $\|g\|\le R\,(W(1+p/2)+p/(2q))\to0$ by Lemma 1(a). ∎

(The identities for $F_u,F_v$, and those for $\partial_\theta F,\partial_\omega F$ in Lemma 3, were also checked symbolically with sympy;
this is only a check, the derivation above is complete.)

### 4. Lemma 3 (infinitesimal Lipschitz bound) [proved]

On each $[T_j,T_{j+1}]$, $\|g'(t)\|\le L\,\|x'(t)\|$, where
$$
L:=W\big(1+\tfrac p2\big)+\tfrac{p}{2q}+W\Big[W\big(1+\tfrac{3p}{2}\big)+\tfrac{3p}{2q}+\tfrac{p^2}{2q^2}\Big]+\tfrac{3\pi}{\kappa^2}\ \le\ 0.4248\,\gamma .
$$

*Proof.* Write $F=\Phi(\theta,\omega)=F_u(\theta,\omega)u(\theta)+F_v(\theta,\omega)v(\theta)$, with $\mu=\mu(\theta)$,
$\partial_\theta u=v$, $\partial_\theta v=-u$ and $\partial_\theta\mu=p\mu^2\sin2\theta$. Then
$$
\partial_\theta\Phi=\Big[-p\omega\cos2\theta-\tfrac{p\mu}{2}\sin2\theta-\omega(1-p\cos^2\theta)\Big]u
+\Big[\tfrac{p^2\mu^2}{2}\sin^22\theta+p\mu\cos2\theta+\tfrac{p\omega}{2}\sin2\theta\Big]v,
$$
$$
\partial_\omega\Phi=-p\sin\theta\cos\theta\,u+(1-p\cos^2\theta)\,v,\qquad \|\partial_\omega\Phi\|^2=1-p(2-p)\cos^2\theta\le1 .
$$
Hence $\|\partial_\theta\Phi\|\le(p\omega+\frac{p\mu}{2}+\omega)+(\frac{p^2\mu^2}{2}+p\mu+\frac{p\omega}{2})=\omega(1+\frac{3p}{2})+\frac32p\mu+\frac12p^2\mu^2$.

By the chain rule, with $\theta'=\omega/a_j$ and $\omega'=\frac{\pi}{2}\beta''(\sigma)/(\kappa^2a_j)$,
$$
a_j\|F'\|\le\omega\,\|\partial_\theta\Phi\|+a_j|\omega'|\le W\Big[W\big(1+\tfrac{3p}{2}\big)+\tfrac{3p}{2q}+\tfrac{p^2}{2q^2}\Big]+\tfrac{\pi}{2}\cdot\tfrac{6}{\kappa^2},
$$
using $\omega\le W$ and $\mu\le1/q$. Next, $g'=R'F+RF'=\frac{R}{a_j}\big(-\mu F+a_jF'\big)$. By Lemma 1(c), $\|x'\|\ge R\mu/a_j$, and $\mu\ge1$, so
$$
\|g'\|\le\frac{R\mu}{a_j}\Big(\|F\|+\frac{a_j\|F'\|}{\mu}\Big)\le\big(\|F\|+a_j\|F'\|\big)\,\|x'\|\le L\,\|x'\|,
$$
by Lemma 2(ii) with $\omega\le W$, $\mu\le 1/q$.

*Numerics.* With $p=\gamma/4\le1/4$, $q\ge3/4$, $W=\gamma/8$, $\kappa=6\pi/\gamma$ and $\gamma\le1$:

| term | bound |
|---|---|
| $W(1+p/2)$ | $\le 9\gamma/64$ |
| $p/(2q)$ | $\le\gamma/6$ |
| $W^2(1+3p/2)$ | $\le 11\gamma^2/512$ |
| $3pW/(2q)$ | $\le\gamma^2/16$ |
| $p^2W/(2q^2)$ | $\le\gamma^3/144$ |
| $3\pi/\kappa^2$ | $=\gamma^2/(12\pi)$ |

So $L\le\gamma\,(0.140625+0.166667+0.021485+0.0625+0.006945+0.026526)\le0.4248\,\gamma$. The supremum over $\gamma\in(0,1]$ of the
exact expression $L/\gamma$ is also $0.42475$, attained at $\gamma=1$. ∎

### 5. Lemma 4 (chord–arc property; global Lipschitz bound along the curve) [proved]

Let $\Lambda:=L\sqrt{1+W^2}\le0.4248\,\gamma\cdot\sqrt{1+1/64}\le0.429\,\gamma$. For $0<s<t<t'$:
$$
\int_s^t\|x'\|\le\sqrt{1+W^2}\,\big(R(s)-R(t)\big)\le\sqrt{1+W^2}\,\|x(s)-x(t)\|,\qquad
\|g(s)-g(t)\|\le\Lambda\,\|x(s)-x(t)\| .
$$
Moreover $\|g(s)\|\le\Lambda\|x(s)\|$ for $0<s<t'$.

*Proof.* Since $\mu\ge1$, $\|x'\|=\frac{R}{a_j}\sqrt{\mu^2+\omega^2}\le\frac{R\mu}{a_j}\sqrt{1+W^2}=-R'\sqrt{1+W^2}$; integrate. Also
$\|x(s)-x(t)\|\ge\|x(s)\|-\|x(t)\|=R(s)-R(t)$.

The interval $[s,t]$ contains only finitely many $T_k$, since they accumulate only at $t'$. $g$ is continuous on $[s,t]$ and $C^1$ on each
closed sub-piece (Lemma 2(i)), so the fundamental theorem of calculus on each piece and the triangle inequality give
$\|g(s)-g(t)\|\le\int_s^t\|g'\|\le L\int_s^t\|x'\|$ (Lemma 3). For the last claim let $t\uparrow t'$ and use $g(t)\to0$ (Lemma 2(iii)) and
$x(t)\to0$ (Lemma 1(a)). ∎

### 6. Lemma 5 (definition of $G$ on its domain; extension to all of $H$) [proved]

Let $K:=\{x(t):0<t<t'\}\cup\{0\}$ and define $G_0:K\to H$ by $G_0(x(t)):=g(t)$ for $0<t<t'$ and $G_0(0):=0$. This is well defined by
Lemma 1(b): $t\mapsto x(t)$ is injective and never $0$ on $(0,t')$. By Lemma 4, $\|G_0(y)-G_0(z)\|\le\Lambda\|y-z\|$ for **all**
$y,z\in K$; this covers both pairs of curve points and pairs (curve point, $0$).

**Kirszbraun–Valentine theorem** (Kirszbraun 1934 for $\mathbb R^n$; F. A. Valentine, Amer. J. Math. 67 (1945), for arbitrary Hilbert
spaces; see also Benyamini–Lindenstrauss, *Geometric Nonlinear Functional Analysis*, Vol. 1, Ch. 1). Let $H_1,H_2$ be Hilbert spaces,
$S\subset H_1$ arbitrary, and $f:S\to H_2$ with $\|f(y)-f(z)\|\le\Lambda\|y-z\|$ for $y,z\in S$. Then there is $\tilde f:H_1\to H_2$
with $\tilde f|_S=f$ and $\|\tilde f(y)-\tilde f(z)\|\le\Lambda\|y-z\|$ for all $y,z\in H_1$.

Apply it with $H_1=H_2=H$, $S=K$, $f=G_0$. This gives $G:H\to H$ with $G|_K=G_0$ (in particular $G(0)=0$) and
$\mathrm{Lip}(G)\le\Lambda\le0.429\,\gamma<\gamma$. ∎

### 7. Lemma 6 ($x$ is a weak $L^2_{loc}$ solution on $(0,\infty)$) [proved]

Let $h(t):=-x(t)+G(x(t))$ for $t>0$. Then:

* $h$ is continuous on $(0,\infty)$, because $x$ is continuous and $G$ is Lipschitz;
* $h=-x+g=Ax'$ on $(0,t')$, by the definitions of $g$ and $G_0$;
* $h=0$ on $[t',\infty)$, because $x=0$ there and $G(0)=0$.

By Lemma 1(c) and boundedness of $A$, $Ax\in C^1((0,t');H)$ with $(Ax)'=Ax'=h$, so $Ax(r)-Ax(s)=\int_s^rh$ for $0<s<r<t'$.

For $0<s<t'\le t$, use $\|Ax(r)\|\le R(r)\to0$ as $r\uparrow t'$, boundedness $\|h\|\le(1+\gamma)\varepsilon$, and $h=0$ on $[t',t]$:
$$
Ax(t)-Ax(s)=-Ax(s)=\lim_{r\uparrow t'}\big(Ax(r)-Ax(s)\big)=\lim_{r\uparrow t'}\int_s^rh=\int_s^{t'}h=\int_s^th .
$$
For $t'\le s<t$ both sides vanish. Hence $Ax(t)-Ax(s)=\int_s^th$ for all $0<s<t$ with $h$ continuous. So $Ax\in C^1((0,\infty);H)$ with
$(Ax)'=h$, in particular $Ax\in W^{1,\infty}_{loc}\subset H^1_{loc}((0,\infty);H)$. The equation $(d/dt)(Ax)=-x+G(x)$ holds at every
$t>0$, a fortiori in $L^2_{loc}$. Also $x$ is continuous and bounded by $\varepsilon$, so $x\in L^2_{loc}((0,\infty);H)$. ∎

### 8. Conclusion [proved]

$H=\ell^2$ and $A=\mathrm{diag}(q^j)$ are as required (Section 1), and $G$ is as required with $G(0)=0$ and $\mathrm{Lip}(G)\le0.429\gamma$
(Lemma 5). The function $x$ is a weak $L^2_{loc}$ solution on $(0,\infty)$ (Lemma 6) with:

* $\sup_t\|x(t)\|=\varepsilon$;
* $\|x(t)\|=R(t)>0$ for $0<t<t'$, so $x$ is not identically zero on $(0,t')$;
* $x(t)=0$ for all $t\ge t'=24\pi/\gamma^2$ (Lemma 1).

The zero function is also a weak solution and agrees with $x$ on $[t',\infty)$. This proves the Theorem. ∎

### 9. Remarks

1. **Any extinction time.** If $(A,G,x)$ works with extinction time $t'$, then for every $\lambda>0$ the triple $(\lambda A,G,x(\cdot/\lambda))$
   works with extinction time $\lambda t'$, because $\frac{d}{dt}\big(\lambda A\,x(t/\lambda)\big)=(Ax)'(t/\lambda)$. So any $t'>0$ can be
   achieved; $\lambda A$ is still bounded, self-adjoint, injective, and not boundedly invertible.
2. **What the construction uses.** $A$ is positive definite; no negative spectrum and no kernel are needed. The essential spectral feature is
   that $0$ is accumulated by eigenvalues forming a geometric sequence with ratio $q=1-\gamma/4$, close to $1$. The rotation plane moves
   from $\mathrm{span}(e_j,e_{j+1})$ to $\mathrm{span}(e_{j+1},e_{j+2})$, and the forcing along the curve vanishes exactly at the junctions.
3. **Regularity.** $x\in C^1((0,\infty);H)$. On $[T_j,T_{j+1}]$, $\|x'\|\le\frac{R(T_j)}{a_j}\cdot\frac43\sqrt{1+W^2}\le1.35\,\varepsilon\,(e^{-\kappa}/q)^j\to0$,
   since $e^{-\kappa}<q$, so $x'(t)\to0=x'(t'^+)$ as $t\uparrow t'$. By the mean value inequality,
   $\|x(t)-x(t')\|/(t'-t)\le\sup_{[t,t')}\|x'\|\to0$, so the left derivative at $t'$ exists and equals $0$.
   $G$ is only Lipschitz: it is a Kirszbraun extension, and along the curve $g$ is piecewise
   $C^\infty$ with possible jumps of $g'$ at the junctions.
4. **Consistency with the source.**
   * The main theorem of the source assumes $G\in C^\infty$ with bounded derivatives and $\|DG\|\le1/4$. Its conclusions (smoothness and
     exponential decay of bounded solutions) are not contradicted by a solution that vanishes after $t'$, and our $G$ is only Lipschitz anyway.
   * Forward uniqueness of small $L^\infty$ solutions for small-Lipschitz $G$ (end of §5 of the source) is not contradicted: $x$ and $0$
     differ at early times.
   * The "preliminary question" at the end of §5 of the source is answered: backward uniqueness of small $L^\infty$ solutions fails for
     Lipschitz $G$ with any prescribed small Lipschitz constant.
5. **Not addressed.** Whether backward uniqueness can fail for $G\in C^\infty$ with bounded derivatives (or even $G\in C^1$) is not addressed
   by this construction.
6. **Numerical sanity check [numerical — evidence only, not proof].** Parameters as above with $\gamma\in\{1,0.5,0.1\}$, sampling about
   2000 points over the first one to five intervals. The empirical $\sup\|g(s)-g(t)\|/\|x(s)-x(t)\|$, including pairs with $0$, was about
   $0.25\gamma$ to $0.28\gamma$, below the proven bound $0.429\gamma$. A central-difference check of $x+Ax'-g$ gave relative residuals of
   about $10^{-8}$, which is finite-difference error. Scripts were run in a scratch shell; no files were written.

**Claim ledger (Phase 1).** Theorem: [proved]. Lemmas 1–6: [proved]. Remark 1: [proved] (one-line computation).
Remark 3: [proved]. Remark 6: [numerical].

---

## Phase 2 — comparison and verdict

**Level used: level 1.** `constructor_A.md` was opened only after the Phase 1 section above was written. No other file of the target
folder (`NOTE.md`, `AUDIT.md`, the other constructor's file, scratch code) was opened.

### What `constructor_A.md` claims

* **Theorem B1** is the claimed theorem, in a slightly stronger form. The data are $H=\ell^2$, $A=\mathrm{diag}(q^n)$, $q=1-k$,
  $k=\gamma_0/8$, $\gamma_0=\min\{\gamma,1\}$. The conclusions are $\mathrm{Lip}(\mathcal G)\le\frac38\gamma_0$,
  $t'=\frac{16\pi^2}{\gamma_0^2}(1-\frac{\gamma_0}{16})$, $x,Ax\in C^1([0,\infty);H)$, the equation at every $t\ge0$, and $\|x(0)\|=\varepsilon$
  with $\|x(t)\|$ strictly decreasing to $0$ at $t'$.
* **Extras beyond the claimed theorem:**
  * Prop N: no extension of the B1 data is Fréchet differentiable at $0$.
  * Prop V: with variable ratios $k_n=3/(n+N_0)$ there is an extension, Lipschitz with constant at most $\frac78\gamma$, that is strictly
    differentiable at $0$ with modulus $\le17(\log\frac{\varepsilon}{r})^{-1/2}$.
  * Lemma S: a segment-gluing lemma.
  * Prop H: every spiral of its "type $\mathcal C$" forces $\int_0\beta^2\,dr/r=\infty$, hence no $C^{1,\alpha}$ and no bounded $D^2\mathcal G$.
  * Missing Lemma C1, tagged [open].

### Line-by-line check of Theorem B1 (all items re-derived by hand)

| Item in `constructor_A.md` | Check | Status |
|---|---|---|
| Thm KV (§2.1) | Hypotheses correctly stated: arbitrary subset, arbitrary real Hilbert spaces, same constant. Same theorem I used in Lemma 5. | correct |
| Lemma R (§2.2) | Well-definedness follows from (R), so injectivity is indeed not needed. $g=0$ on $(t',\infty)$, and $g(t')=0$ by continuity, so $0\in S$ and $\mathcal G_0(0)=0$. Weak derivative: test-function argument with continuous classical derivative. | correct |
| Parameters (§3.1) | $L=\pi^2/(4k)=2\pi^2/\gamma_0$, $T=L(1-k/2)$, $t'=T/k=\frac{16\pi^2}{\gamma_0^2}(1-\frac{\gamma_0}{16})$. $A$ is positive, compact, injective, with $\|Ae_n\|\to0$. | correct |
| Profile facts (§3.2) | $\phi(0)=0$, $\phi(L)=\frac\pi2$, $0\le\eta\le k$, $\eta(0)=\eta(L)=0$, $\lvert\eta'\rvert\le4k^2/\pi$, $\sigma'=\eta\cos2\phi$, $a'=-2k\sigma\eta$, $\phi(L-\ell)=\frac\pi2-\phi(\ell)$. | correct |
| Lemma P (P1)–(P5) | Formulas for $dF_i/d\ell$ re-derived. Arithmetic checked: $\frac87\cdot\frac{23}{6}=\frac{92}{21}$, $\frac{64}{49}\cdot\frac32\cdot\frac18=\frac{12}{49}$, sum $\frac{680}{147}$; $\frac{680\sqrt2}{1176}=0.8177<0.818$; $\frac{12}{7}+0.818<3$. (P5) at $\ell=L/2$. | correct |
| Lemma E | $\dot E=\eta E^\perp$, and $\dot E=0$ at the nodes from both sides, so $E\in C^1$. $\Gamma$ is continuous (it is $0$ at the nodes). | correct |
| Lemma I, identity (3.2) | Re-derived both coefficients. It is exactly $g=x+Ax'$ after the time change $dt=\langle AE,E\rangle\,d\Theta$. | correct |
| Lemma T | Epoch length $q^nL(1-k/2)$, using $\int_0^L\sin^2\phi=\frac L2$ from the symmetry of the profile; $t'=T/k$. $C^1$ inverse because $\dot\tau>0$ is continuous. | correct |
| Lemma 4.1 (a)–(f) | (e): differentiability of $Ax$ at $t'$ by the mean value inequality with $\lVert(Ax)'\rVert\le(1+\frac{12}{7}k)\lVert x\rVert$. (f): $(e^{-L}/q)^n\to0$. | correct |
| Prop L (global Lipschitz) | $\dot G=\varepsilon e^{-\Theta}(\dot\Gamma-\Gamma)$, so $\lVert\dot G\rVert\le3k\,\lvert\frac{d}{d\Theta}\lVert y\rVert\rvert$ by (P4). Radial monotonicity gives $\lVert y(\Theta_1)-y(\Theta_2)\rVert\ge\varepsilon(e^{-\Theta_1}-e^{-\Theta_2})$. Finitely many nodes between $\Theta_1,\Theta_2$, with $G$ continuous there. Cases: same epoch, different epochs, $t\ge t'$ (limit $\Theta_2\to\infty$), both $\ge t'$. | correct |
| §4.3 assembly | Prop L gives (R) with $\Lambda=3k$; Lemma R then gives the equation at every $t$, $\mathcal G(0)=0$, $\mathrm{Lip}\le\frac38\gamma_0\le\gamma$. | correct |

Independent numerical re-implementation of A's formulas [numerical, evidence only]:

* $\sup\|P\|/k=1.550$, $\sup\|dP/d\ell\|/k=0.229$, $\sup\|P-dP/d\ell\|/k=1.591$ and $\|P(L/2)\|/k=1.535$ for $k=\frac18$, all within the written
  bounds $1.714$, $0.818$, $3$ and $\ge0.5$.
* The empirical Lipschitz ratio along A's curve over three epochs, including pairs with $0$, is $0.197\gamma_0$ against the proven
  $0.375\gamma_0$. This matches A's own reported $\approx0.19$–$0.20\gamma_0$.

**Conclusion on B1: the written proof is correct and complete.** It establishes every item of the claimed theorem: $H$ separable;
$A$ bounded, self-adjoint, injective, not boundedly invertible; $\mathcal G$ Lipschitz on all of $H$ with $\mathcal G(0)=0$ and
$\mathrm{Lip}\le\frac38\gamma_0\le\gamma$; a weak solution with $\sup\|x\|=\varepsilon$, nonzero on $(0,t')$ and $0$ on $[t',\infty)$.
The two points the task singled out are handled correctly:

* **Global Lipschitz bound on the domain.** All pairs are treated, including different epochs and pairs with $0$, via the derivative bound
  against the radial speed plus radial monotonicity.
* **Extension to all of $H$.** It uses Kirszbraun–Valentine with the same constant, and $G(0)=0$ is preserved because $0$ lies in the domain.

### Errors found

**None in Theorem B1.** Observations that are not errors:

1. The bound (P3) is loose (true value $\approx0.23k$ versus the written $0.818k$), and so is (P4) ($\approx1.59k$ versus $3k$).
   This is harmless: only upper bounds are used.
2. Items outside the claimed theorem were checked, but not exhaustively and not by blind reconstruction. I found no error in:
   * Prop N (node/midpoint argument, and the mismatch of one-sided derivatives at the nodes);
   * Prop V (bound $\alpha_n\le(N_0/(n+N_0))^3$, finiteness of $t'$, $3k_N$-Lipschitz tails, the gluing estimate $3+6+12=21$,
     Lemma S, and the modulus constant $18\pi/\sqrt{12}\approx16.3\le17$);
   * Prop H (Steps 0–5, including the dyadic-drop argument for $\sum b_n=\infty\Rightarrow\int\beta^2dr/r=\infty$).

   These items are **not covered** by the verdict below.
3. Missing Lemma C1 and the smooth-$\mathcal G$ question (P134-Q2) are correctly tagged [open]. A's §5.5 claims about flat profiles are
   tagged "[proved, routine]" or "[not written out]"; they are not part of B1.

### Agreement with the Phase 1 reconstruction

**Same mechanism, found independently.** The differences are only in parametrization and constants.

| Feature | Phase 1 (this file) | Constructor A |
|---|---|---|
| Operator | $A=\mathrm{diag}(q^j)$, $q=1-\gamma/4$ | $A=\mathrm{diag}(q^n)$, $q=1-\gamma_0/8$ |
| Geometry | rotation $e_j\to e_{j+1}$ in consecutive coordinate planes | same |
| Angle profile | smoothstep $3\sigma^2-2\sigma^3$ in normalized *time*, epoch $j$ lasting $\kappa q^j$, $\kappa=6\pi/\gamma$ | $\frac\pi4(1-\cos\frac{\pi\ell}{L})$ in *log-radius* $\Theta$, epoch of $\Theta$-length $L=2\pi^2/\gamma_0$ |
| Flat junctions | $\beta'(0)=\beta'(1)=0$, so the forcing vanishes at the junctions | $\eta(0)=\eta(L)=0$, same effect |
| Radial rate | $R'/R=-1/b$, $b=a_j(1-p\sin^2\theta)=\langle Au_j,u_j\rangle$ | $d\Theta/dt=1/\langle AE,E\rangle$ (identical) |
| Forcing along the curve | $g=R(F_uu+F_vv)$ (Lemma 2) | $G=\varepsilon e^{-\Theta}\Gamma$, (3.1)/(3.2); identical, since A's $\eta/a$ is my $\omega$ and A's $1/a$ is my $\mu$ |
| Global Lipschitz | $\lVert g'\rVert\le L\lVert x'\rVert$ plus chord–arc factor $\sqrt{1+W^2}$ | $\lVert\dot G\rVert\le3k\,\lvert d\lVert y\rVert\rvert$ plus radial monotonicity (no extra factor; slightly sharper) |
| Extension | Kirszbraun–Valentine | Kirszbraun–Valentine |
| Constants | $\mathrm{Lip}\le0.429\gamma$, $t'=24\pi/\gamma^2$ | $\mathrm{Lip}\le0.375\gamma_0$, $t'=\frac{16\pi^2}{\gamma_0^2}(1-\frac{\gamma_0}{16})$ |
| Empirical Lip [numerical] | $\approx0.25\gamma$ | $\approx0.197\gamma_0$ |

My Lemma 3 also gives $\|g'\|\le(\|F\|+a_j\|F'\|)\,|R'|$ directly, so the factor $\sqrt{1+W^2}$ in my Lemma 4 could be dropped in the same way.
This changes nothing of substance.

The two reconstructions agree on both delicate points:

* **Necessary design features:** eigenvalue ratio close to $1$, rotation speed vanishing at junctions, and decay rate interpolating
  continuously between $1/a_j$ and $1/a_{j+1}$.
* **Global argument:** the curve is almost radial, so $\|x(s)-x(t)\|\ge\|x(s)\|-\|x(t)\|$ controls the arc length and hence all pairs at once.

### Verdict

**VALID (level 1).** The independent reconstruction succeeded (Phase 1, complete proof with $\mathrm{Lip}(G)\le0.429\gamma$). Constructor A's
written proof of Theorem B1, which is the claimed theorem, is correct, and it uses the same mechanism as the reconstruction.

* **Scope:** Theorem B1 only. Props N, V, H and Lemma S were spot-checked with no error found, but they are outside the level-1 statement
  and are not certified here.
* **Ledger suggestion for the coordinator:** B1 [proved] — blind reconstruction VALID (level 1); still requires the hostile audit per
  ROLES.md before final status. Per the task instructions this verdict is recorded in this file; transcription into `AUDIT.md` is left to
  the coordinator.

