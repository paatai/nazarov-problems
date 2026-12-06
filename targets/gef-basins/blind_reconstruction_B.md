# Blind reconstruction B — Theorem B (E N_0 < 8/3, Palm E M < 8)

**Role:** blind reconstructor. **Level:** 1. I used only the original hypotheses, the listed "Theorem A" facts, the claimed
conclusion, `targets/ROLES.md` and the source TeX of Nazarov–Sodin–Volberg (NSV; `data/src/P037/`, §§1, 7, 8, 12).
**Phase 1** (§§0–10) was written before I opened any other file in `targets/gef-basins/`. My own code is in `blind_code_B/`.
**Phase 2** (comparison with `constructor_B.md`) is appended at the end.

---

## 0. Outcome of Phase 1

**Theorem B** (as claimed). For the Gaussian entire function (GEF) $f$,
$\mathbb E N_0 < 8/3$ and, for the Palm distribution of local maxima, $\mathbb E^0 M < 8$.

I obtained a complete proof at level 1. It is **[proved, conditional on Theorem A as provided and on the almost-sure structure
from NSV]**. It has four parts:

1. Two deterministic inequalities hold on a full-probability event: $N(a)\le S(a)$ (Lemma 1) and $M(m)\le\deg(m)$ (Lemma 2).
   Each comes with a strictness criterion:
   * a **bigon** (two distinct saddles joining the same two zeros) forces $N\le S-1$;
   * a **loop saddle** (a saddle whose two ascending separatrices end at the same maximum) forces $\deg\ge 3$ and $M\le\deg-1$.
2. Two explicit polynomials realise these configurations robustly. For every entire $f$ with $\sup_{|z|\le R_0+1}|f-g|\le
   2^{-30}$, a computer-assisted proof in ball arithmetic certifies:
   * $g_N(z)=(z^2-d^2)(z^4+r^4)$, $d=\tfrac{287}{200}$, $r=\tfrac32$: the two saddles near $\pm 0.2925\,i$ each send one
     descending separatrix to the zero near $-d$ and one to the zero near $+d$ (a bigon);
   * $g_M(z)=(z-\tfrac3{10})\big((\tfrac{2z}5)^{12}-1\big)$: the saddle near $1.1607$ sends both ascending separatrices to
     the maximum near $-0.8612$ (a loop).
3. The GEF lies in any such neighbourhood with positive probability (support lemma). Translations $T_w$ preserve the law of
   the GEF.
4. Hence $\mathbb E N_0\le 8/3-\mathbb P(\mathcal E_N)$ and $\mathbb E^0M\le 8-\mathbb P(\mathcal E_M)/(\lambda_{\max}\pi\,0.15^2)$
   with $\mathbb P(\mathcal E_N),\mathbb P(\mathcal E_M)>0$.

---

## 1. Setting, notation, standing facts

### 1.1 Notation
Let $f$ be entire, with zero set $Z_f$, and set $U=\log|f|-|z|^2/2$. The (descending) flow is
$\dot Z=V(Z)$ with $V:=-\nabla U$. In complex notation
$$\varphi=f'/f,\qquad \psi=\varphi'=\frac{f''}{f}-\Big(\frac{f'}{f}\Big)^2,\qquad G:=\varphi-\bar z,\qquad
V=z-\overline{\varphi}=-\overline{G},\quad |V|=|G| .$$
From $U_{zz}=\psi/2$ and $U_{z\bar z}=-1/2$ we get $D^2U(z)[h,h]=\operatorname{Re}(\psi h^2)-|h|^2$. Consequences:
* the eigenvalues of $D^2U$ are $-1\pm|\psi|$ and $\det D^2U=1-|\psi|^2$ (NSV Lemma 7.1);
* off $Z_f$ the critical points are zeros of $G$: a saddle if $|\psi|>1$, a strict local maximum if $|\psi|<1$;
  there are no local minima off $Z_f$;
* $\|D^2U\|=\|DV\|=1+|\psi|$;
* as a real-linear map, the Jacobian of $G$ is $w\mapsto\psi w-\bar w$, with singular values $|\psi|\pm1$ and determinant
  $|\psi|^2-1$.

In a rotated frame $z=s+\rho(u+iv)$ with $|\rho|=1$:
$$D^2U\cong\begin{pmatrix}\operatorname{Re}\tilde\psi-1&-\operatorname{Im}\tilde\psi\\-\operatorname{Im}\tilde\psi&-\operatorname{Re}\tilde\psi-1\end{pmatrix},\qquad\tilde\psi:=\psi\rho^2 .$$
Choosing $\rho=e^{-i\arg\psi(s)/2}$ makes $u$ the ascending direction and $v$ the descending direction at $s$.

### 1.2 Almost-sure structure (NSV; cited, not reproved)
Fix the GEF $f(z)=\sum\xi_k z^k/\sqrt{k!}$. Almost surely:

* **(N1)** (NSV Thm 1.1, *partition*). The basins $B(a)=\{z:\text{the gradient curve from } z \text{ terminates at } a\}$,
  $a\in Z_f$, are bounded, connected, open and pairwise disjoint. Each has area $\pi$, and together they cover $\mathbb C$ up to
  countably many smooth curves.
* **(N2)** (NSV Lemma 7.2). All critical points of $U$ are nondegenerate, and $\operatorname{Crit}U$ is discrete.
* **(N3)** (NSV Lemma 7.3 and the proof of Thm 1.1 in §7):
  * every gradient curve starts at a critical point and terminates at a zero or at a critical point (no escape to infinity);
  * no gradient curve terminates at a local maximum;
  * every point outside all basins is a critical point or lies on a *singular* curve, i.e. one terminating at a critical point;
  * each saddle terminates exactly two singular curves;
  * only finitely many singular curves meet any compact set.
* **(N4)** (NSV §8). For each zero $a$ there is $r>0$ with $D(a,r)\subset B(a)$, and every gradient curve meeting
  $\partial D(a,r)$ crosses it once, transversally, inward.

**Theorem A** (given):
* almost surely there are no saddle–saddle connections;
* every saddle has two descending separatrices ending at zeros and two ascending separatrices ending at local maxima;
* $\mathbb E S(a_0)=8/3$;
* $\mathbb E^0\deg=8$ (Palm distribution of local maxima).

By (N3) and Theorem A, the singular curves are exactly the ascending separatrices; each runs from a local maximum to a saddle.
Let $\Omega_0$ be the full-probability event on which (N1)–(N4) and the almost-sure parts of Theorem A hold. **All
deterministic statements in §§1.4–3 are for $f\in\Omega_0$.**

### 1.3 Definitions
* $S(a)$ is the number of descending saddle separatrices ending at $a$, with multiplicity.
* $\deg(m)$ is the number of ascending separatrices ending at $m$, with multiplicity.
* $N(a)$ is the number of basins $B(a')$ with $a'\ne a$ that share a gradient curve on the boundary with $B(a)$ (NSV §12).
  Set $N_0=N(a_0)$, where $a_0$ is the sink of the basin of the origin.
* $M(m)=\#\{a\in Z_f:\ m\in\overline{B(a)}\}$ (the basins meeting at $m$; note that $m$ lies in no basin).

### 1.4 Local saddle lemma (L0)
Let $s$ be a saddle with ascending separatrices $\gamma_1,\gamma_2$ and descending separatrices $\delta_1,\delta_2$ ending at
zeros $a_1,a_2$. The arc $\gamma_1\cup\{s\}\cup\gamma_2$ cuts a small disk $D_s$ around $s$ into two half-disks $D_s^1,D_s^2$,
with $D^j_s\supset\delta_j\cap D_s$.

**(L0)** For every $x\in\gamma_i$ there is a neighbourhood $W$ of $x$ such that $W\setminus\gamma_i=W^1\sqcup W^2$ with
$W^j\subset B(a_j)$. Here $W^j$ is the side whose forward orbits enter $D^j_s$.

*Proof.* By (N2), $s$ is a hyperbolic saddle of $V$, so by Hartman–Grobman the flow near $s$ is conjugate to a linear saddle.
* Points of $D_s$ close to the local stable arc and lying in $D_s^j$ leave $D_s$ close to $\delta_j$.
* The forward orbit of $x$ enters $D_s$ at a finite time $T$. The flow map $\Phi_T$ is a homeomorphism near $x$ that maps
  $\gamma_i$ into the local stable arc, so it carries the two sides of $\gamma_i$ to the two sides of that arc.
* After leaving $D_s$ near $\delta_j$, the orbits follow $\delta_j$, by continuous dependence on bounded time intervals, into
  $D(a_j,r)\subset B(a_j)$ (N4). $\square$

---

## 2. Lemma 1 (neighbours versus descending separatrices) — [proved]

**Lemma 1.** Let $f\in\Omega_0$ and $a\in Z_f$.
1. If $B(a)$ and $B(a')$, $a'\neq a$, share a gradient curve $\gamma$ on their boundaries, then $\gamma$ is an ascending
   separatrix of a saddle $s$ whose two descending separatrices end at $a$ and at $a'$.
2. $N(a)\le S(a)$.
3. If there are two distinct saddles $s\neq s'$ whose descending separatrices end at the same pair $\{a,a'\}$, $a'\neq a$ (a
   bigon at $a$), then $N(a)\le S(a)-1$. The same conclusion holds if some saddle has both descending separatrices ending at
   $a$ (a loop at $a$).

*Proof.*
1. Take $x\in\gamma\subset\partial B(a)$. Then $x$ lies in no basin: basins are open and disjoint, and
   $x\in\partial B(a)\setminus B(a)$. By (N3), $\gamma$ is a singular curve, hence an ascending separatrix of some saddle $s$.
   By (L0), a punctured neighbourhood of $x$ is contained in $B(a_1(s))\cup B(a_2(s))$. Since every neighbourhood of $x$ meets
   both $B(a)$ and $B(a')$, we get $\{a,a'\}\subset\{a_1(s),a_2(s)\}$, so equality holds because $a\neq a'$.
2. For each neighbour $a'$ choose a saddle $s(a')$ as in part 1. The map $a'\mapsto s(a')$ is injective, because a saddle
   determines its pair of ends. Each $s(a')$ contributes exactly $1$ to $S(a)$, since exactly one of its descending
   separatrices ends at $a$. Hence $N(a)\le S(a)$.
3. In a bigon at $a$, at most one of $s,s'$ equals $s(a')$, and no $s(a'')$ with $a''\ne a'$ equals either of them. So one of
   them contributes $1$ to $S(a)$ outside the image of the injection. A loop saddle at $a$ contributes $2$ to $S(a)$ and is not
   in the image. $\square$

(Remark: this shows that the sentence in NSV §12, "Clearly, $N_z$ equals the number of saddle points connected with the sink
$a_z$", holds only in the absence of bigons and loops.)

---

## 3. Lemma 2 (basins at a maximum versus degree) — [proved]

Let $m$ be a local maximum. For small $\eta>0$ let $C_m$ be the component around $m$ of $\{U=U(m)-\eta\}$ inside a Morse
chart. It is a smooth Jordan curve transversal to $V$, and every orbit emanating from $m$ crosses it exactly once, because $U$
is strictly monotone along orbits. Let $B_m\subset C_m$ be the set of points lying on ascending separatrices that end at $m$.
By (N3), $|B_m|=\deg(m)<\infty$.

Every point $p\in C_m\setminus B_m$ lies in a basin: otherwise it would lie on a singular curve, which (coming from $m$) is an
ascending separatrix ending at $m$. The sink map $\zeta:C_m\setminus B_m\to Z_f$ is locally constant, because basins are open.

**Lemma 2.** Let $f\in\Omega_0$ and let $m$ be a local maximum.
1. $\deg(m)\ge1$ and $M(m)=\#\zeta(C_m\setminus B_m)\le\deg(m)$.
2. **(Loop criterion)** If both ascending separatrices of a saddle $\sigma$ end at $m$, then $\deg(m)\ge3$ and
   $M(m)\le\deg(m)-1$.

*Proof of part 1.*

*$M(m)=\#\zeta$.* Every arc $A$ of $C_m\setminus B_m$ lies in $B(\zeta(A))$, and backward orbits from $A$ converge to $m$, so
$m\in\overline{B(\zeta(A))}$. Conversely, if $x_n\in B(a)$ and $x_n\to m$, then for large $n$ the point $x_n$ lies inside
$C_m$ and its orbit crosses $C_m$ at some $p_n\in B(a)$. Then $p_n\notin B_m$ and $\zeta(p_n)=a$.

*$\deg(m)\ge1$.* Suppose $\deg(m)=0$. Then $\zeta\equiv a$ on the connected set $C_m$. Let $Y=\{m\}\cup\{\text{orbits through
} C_m\}\cup\{a\}$.
* $Y$ is compact: it is a continuous image of $C_m\times[-\infty,+\infty]$, since orbits converge uniformly to the source
  $m$ backwards and the arrival time at $a$ is continuous by (N4).
* $Y$ is open:
  * $W^u(m)$ is open;
  * the crossing map $C_m\to\partial D(a,r)$ is continuous and injective, so its image is a closed subset of the circle
    homeomorphic to a circle, i.e. the whole circle;
  * hence every orbit entering $D(a,r)$ comes from $m$, and $D(a,r)\subset Y$.

So $Y$ is a nonempty proper clopen subset of $\mathbb C$, which is impossible. Hence $\deg(m)\ge 1$, so $C_m\setminus B_m$ has
exactly $\deg(m)$ arcs and $M(m)\le\deg(m)$.

*Proof of part 2.*

*Setup.* Let $\gamma_1,\gamma_2$ be the ascending separatrices of $\sigma$ (both ending at $m$). Then
$\Gamma=\gamma_1\cup\gamma_2\cup\{\sigma,m\}$ is a Jordan curve, and it is invariant under the flow. Near $\sigma$ the four
separatrices alternate, so the descending separatrices $\delta_1,\delta_2$ start on opposite sides of $\Gamma$. Since they
cannot cross $\Gamma$, we may label them so that $\delta_1\cup\{a_1\}\subset\operatorname{int}\Gamma$ and
$\delta_2\cup\{a_2\}\subset\operatorname{ext}\Gamma$; in particular $a_1\ne a_2$.

$C_m$ meets $\Gamma$ exactly in $b_i=\gamma_i\cap C_m$, transversally. So $C_m\setminus\{b_1,b_2\}=I\sqcup O$ with
$I\subset\operatorname{int}\Gamma$ and $O\subset\operatorname{ext}\Gamma$.

*Corner arcs.* Apply (L0) at $b_1$ and $b_2$. Since the flow preserves $\operatorname{int}\Gamma$ and $\operatorname{ext}\Gamma$:
* the arcs of $C_m\setminus B_m$ in $I$ adjacent to $b_1$ and to $b_2$ both have sink $a_1$;
* the arcs in $O$ adjacent to $b_1$ and to $b_2$ both have sink $a_2$.

*Step 1: $\deg(m)\ne2$.* If $\deg(m)=2$, then $O$ is a single arc with sink $a_2$. Let $\Omega$ be the union of the orbits
through $O$, with the endpoints $m$ and $a_2$ removed.
* $\Omega$ is open and connected, and it is disjoint from $\Gamma\cup\delta_2\cup\{a_2\}$.
* Its frontier lies in $\Gamma\cup\delta_2\cup\{a_2\}$. Indeed, take limits of points on orbits through $p_n\to p\in\bar O$.
  For $p\in O$ the limit lies in $\Omega\cup\{m,a_2\}$. For $p=b_i$ the limit lies on $\gamma_i\cup\{\sigma\}\cup\delta_2\cup
  \{a_2,m\}$, by the saddle picture.
* Let $K=\overline{\operatorname{int}\Gamma}\cup\delta_2\cup\{a_2\}$. This compact set is contractible, so by Borsuk's
  separation theorem $X:=\mathbb C\setminus K$ is connected.
* $\Omega\subset X$, and $\Omega$ is open and relatively closed in $X$, so $\Omega=X$ is unbounded.
* But $\Omega\subset B(a_2)$, which is bounded by (N1). This is a contradiction.

*Step 2: conclusion.* So $k:=\deg(m)\ge3$ (and $k\ge2$ trivially because $b_1\ne b_2$). The $k$ arcs split as $p\ge1$ arcs in
$I$ and $q\ge1$ arcs in $O$, with $p+q=k\ge3$. If $p\ge2$, the two corner arcs in $I$ are distinct and both have sink $a_1$;
symmetrically if $q\ge2$. So the $k$ arcs carry at most $k-1$ distinct sinks, and $M(m)\le k-1$. $\square$

---

## 4. Probabilistic reduction — [proved]

**Support lemma.** For every polynomial $g$, every $R>0$ and every $\varepsilon>0$,
$\mathbb P\big(\sup_{|z|\le R}|f-g|<\varepsilon\big)>0$.

*Proof.* Write $g=\sum_{k\le n}g_kz^k$ and take $K\ge n$ with
$\sum_{k>K}\mathbb E|\xi_k|R^k/\sqrt{k!}<\varepsilon/4$. Consider the events
* $A_1=\{|\xi_k-\sqrt{k!}\,g_k|<\delta\ \text{for all } k\le K\}$;
* $A_2=\{\sup_{|z|\le R}|\sum_{k>K}\xi_kz^k/\sqrt{k!}|<\varepsilon/2\}$.

They are independent, $\mathbb P(A_1)>0$, and $\mathbb P(A_2)\ge1/2$ by Markov's inequality. For $\delta$ small, $A_1\cap A_2$
implies $\sup_{|z|\le R}|f-g|<\varepsilon$. $\square$

**Stationarity.** Set $T_wf(z)=f(z+w)e^{-z\bar w-|w|^2/2}$. Then $T_wf$ is again a GEF (its covariance is $e^{z\bar z'}$), and
$U_{T_wf}(z)=U_f(z+w)$. So the whole gradient-flow picture of $T_wf$ is that of $f$ translated by $-w$: zeros, critical
points with their types, separatrices, basins, $S$, $N$, $\deg$ and $M$ all move with it.

**Proposition R.** Let $g$ be a polynomial, $R_0>0$, $\varepsilon>0$, and
$\mathcal F_\varepsilon(g,R_0)=\{f \text{ entire}:\sup_{|z|\le R_0+1}|f-g|\le\varepsilon\}$.
1. Suppose that for every $f\in\mathcal F_\varepsilon\cap\Omega_0$, some point $\zeta_0$ (independent of $f$) lies in the basin
   of a zero $a_f$ at which there is a bigon. Then $\mathbb EN_0\le\frac83-\mathbb P(f\in\mathcal F_\varepsilon)<\frac83$.
2. Suppose that for every $f\in\mathcal F_\varepsilon\cap\Omega_0$ there is a local maximum $m_f$ in a fixed disk $D$ that is
   the endpoint of both ascending separatrices of some saddle. Then
   $\mathbb E^0M\le 8-\mathbb P(f\in\mathcal F_\varepsilon)/(\lambda_{\max}|D|)<8$, where
   $\lambda_{\max}\in(0,\infty)$ is the intensity of local maxima.

*Proof.*
1. Let $\mathcal E_N=\{T_{-\zeta_0}f\in\mathcal F_\varepsilon\}$; by stationarity and the support lemma,
   $\mathbb P(\mathcal E_N)=\mathbb P(f\in\mathcal F_\varepsilon)>0$. On $\mathcal E_N\cap\Omega_0$ the origin corresponds to
   $\zeta_0$ for $h=T_{-\zeta_0}f$, so Lemma 1 gives $N_0=N_h(a_h)\le S_h(a_h)-1=S(a_0)-1$. Everywhere on $\Omega_0$,
   $N_0\le S(a_0)$. Integrate and use $\mathbb ES(a_0)=8/3$.
2. By the Campbell–Mecke formula, $\mathbb E^0[\deg-M]=\mathbb E\big[\sum_{m\in D}(\deg(m)-M(m))\big]/(\lambda_{\max}|D|)$.
   All terms are $\ge0$ (Lemma 2), and on $\{f\in\mathcal F_\varepsilon\}\cap\Omega_0$ at least one term is $\ge1$
   (Lemma 2, loop criterion). Then use $\mathbb E^0\deg=8$.

The intensity is finite: Kac–Rice, or from the saddle density $4/(3\pi)$ minus the zero density $1/\pi$, which gives
$1/(3\pi)$. $\square$

---

## 5. Certification toolkit (uniform over $\mathcal F_\varepsilon(g,R_0)$) — [proved]

Throughout, $g$ is a polynomial of degree $n$ with exact rational coefficients, and $f\in\mathcal F_\varepsilon(g,R_0)$ is
arbitrary.

**E (enclosures).** For $|c|+r<R_0$, $z\in \bar D(c,r)$ and $j\le2$:
$$|f^{(j)}(z)-g^{(j)}(c)|\le \sum_{k=j+1}^{n}\frac{|g^{(k)}(c)|\,r^{k-j}}{(k-j)!}+j!\,\varepsilon .$$
This follows from the exact finite Taylor expansion of $g$ plus Cauchy's estimate for $f-g$ on $D(z,1)\subset D(0,R_0+1)$.
Ball arithmetic then yields enclosures of $\varphi,\psi,G,V,U$, uniformly in $f$. Mean-value forms on $D(c,r)$:
* $|V(z)-V(c)|\le(1+\sup|\psi|)r$;
* $|U(z)-U(c)|\le|G(c)|r+\frac12(1+\sup|\psi|)r^2$;
* *clean test:* if $|G(c)|>(1+\sup|\psi|)r$, then there is no critical point in $D(c,r)$.

**K (Krawczyk).** Take $X$ a square and $J(X)$ the interval Jacobian of $G$ from the $\psi$-enclosure on $X$.
If $K(X)=\tilde x-YG(\tilde x)+(I-YJ(X))(X-\tilde x)\subset\operatorname{int}X$, then $G$ has exactly one zero in $X$.
Its type is decided by $|\psi|>1$ or $|\psi|<1$ on $X$.

**Uq (uniqueness on convex sets).** Let $Q$ be convex. If $\sup_Q|\psi|<1$, or if $\operatorname{Re}(\psi\rho^2)>1$ on $Q$,
then $U$ has at most one critical point in $Q$; in the second case it is a saddle.
*Proof:* $G(x)-G(y)=(\bar\psi w-\bar w)$ with $w=x-y$ and $\bar\psi$ the average of $\psi$ on $[y,x]$. This average lies in
the closed convex hull of the enclosures, so $|\bar\psi|\ne1$ and the real-linear map $w\mapsto\bar\psi w-\bar w$ is
invertible.

**Cone (descending branch confinement).** Use the frame $z=\tilde s+\rho(u+iv)$ and the block $B=\{|u|\le\alpha,|v|\le\beta\}$.
Suppose that on $B$ we have $f\neq0$ and $\tilde\psi\in H_\kappa=\{x+iy: x>1,\ 4\kappa^2(x^2-1)>(1-\kappa^2)^2y^2\}$. This set
is convex, because $\sqrt{x^2-1}$ is concave. Suppose also that $U_f$ has a critical point $s_f\in B$ with
$|u(s_f)|\le\sigma_u$, $|v(s_f)|\le\sigma_v$, and that $w_J:=\sigma_u+\kappa(\beta+\sigma_v)<\alpha$. Then:
* $s_f$ is the unique critical point in $B$, and it is a saddle;
* the descending separatrix starting into $\{v>v(s_f)\}$ leaves $B$ through $J_+=\{v=\beta,|u|\le w_J\}$;
* symmetrically, the other descending separatrix leaves through $J_-$.

*Proof.* With $D=\operatorname{diag}(1,-\kappa^2)$ and $\bar A$ the averaged $DV$ on a segment in $B$ (it has the form
$\big(\begin{smallmatrix}1-\bar x&\bar y\\ \bar y&1+\bar x\end{smallmatrix}\big)$ with $\bar x+i\bar y\in H_\kappa$), the matrix
$D\bar A+\bar A^TD$ is negative definite. This gives:
* uniqueness, because $V(x)=V(y)$ forces $(x-y)^TD\bar A(x-y)=0$;
* $\frac{d}{dt}Q(w)<0$ for $Q(w)=w_u^2-\kappa^2w_v^2$ and $w=x(t)-s_f$.

As $t\to-\infty$, $w/|w|$ tends to the unstable eigenvector $e$ (eigenvalue $1+|\psi|>0$), and $Q(e)<0$. So $Q<0$, i.e.
$|w_u|<\kappa|w_v|$, holds while the separatrix stays in $B$. By (N3) the separatrix must leave the compact set $B$: $U$
decreases along it, $B$ contains no zero, and $s_f$ is the only critical point. It leaves through $v=\beta$ with
$|u|<w_J<\alpha$. $\square$

**Trap (target disks).** Suppose:
* Rouché holds on $\partial D(c,r)$: $|g(c)|+\sum_{k\ge2}|g^{(k)}(c)|r^k/k!+\varepsilon<|g'(c)|r$;
* $\operatorname{Re}(\overline{(z-c)}V)<0$ on $\partial D(c,r)$;
* $D(c,r)$ passes the clean test (allowing $f'-\bar zf\neq0$ on cells that may contain the zero).

Then $D(c,r)$ contains exactly one zero $b_f$ and no critical point, and every forward orbit entering it terminates at $b_f$.

**Tube.** Let $P$ be a simple closed polygon with $\partial P=T_0\cup W_R\cup T_K\cup W_L$ (consecutive). Suppose:
* $V\cdot n_{\rm in}>0$ on every edge of $T_0\cup W_R\cup W_L$;
* $f$ has no zero in $P$;
* $T_K\subset D(c,r)$, where $D(c,r)$ is a target disk as in **Trap**.

Then every descending separatrix that enters $P$ through $T_0$ terminates at $b_f$.

*Proof.* At every boundary point outside $T_K$ (corners included) $V$ points strictly into $P$, so an orbit in $P$ can only
leave through $T_K\subset D$, after which it is trapped and ends at $b_f$. If it never leaves, then by Theorem A it terminates
at a zero in $P$, and there is none. $\square$

"No zero in $P$" is certified by the **argument principle**: $f\ne0$ on $\partial P$, and the total change of $\arg f$ along
$\partial P$, summed over pieces whose $f$-image lies in a narrow sector, is enclosed in $(-\pi,\pi)$, hence equals $0$.

**Flood.** Fix grid squares of side $h$ and a level $c$. Let $\mathcal K$ be the set of squares produced by an 8-connected
breadth-first search from seed squares. Suppose:
* every square adjacent to $\mathcal K$ (sharing at least one point) but not in $\mathcal K$ is *low*: $\sup U<c$ for all $f$;
* every square of $\mathcal K$ is, after at most 3 dyadic subdivisions, a union of sub-squares each of which is low, clean,
  or contained in an *allowed* region $R_i$ (a region in which **K** and **Uq** certify exactly one critical point, of known
  type).

Then the component of $\{U>c\}$ containing a seed point lies in $\bigcup\mathcal K$. Every critical point of $U$ in that
component lies in some $R_i$.

*Proof.* If the component left $\bigcup\mathcal K$, some point $y$ of it would lie in a square $Q\in\mathcal K$ and in a closed
adjacent square $Q'\notin\mathcal K$. Then $U(y)<c$, which is a contradiction. $\square$

**Sym (symmetry).** If $g(\bar z)=\overline{g(z)}$, then $f\mapsto\overline{f(\bar z)}$ maps $\mathcal F_\varepsilon$ onto
itself and $U$ transforms by $z\mapsto\bar z$. If moreover $g$ is even, then $f\mapsto\overline{f(-\bar z)}$ maps
$\mathcal F_\varepsilon$ onto itself and $U$ transforms by $z\mapsto-\bar z$. Certified statements therefore transfer to the
mirrored configurations.

**Implementation (code in `blind_code_B/`, python-flint 0.9.0 arb/acb at 128 bits, Python 3.12).**
* Candidates are computed in floating point: approximate critical points by Newton, and tube walls by integrating the tilted
  field $e^{\pm i\alpha_w}V/|V|$.
* Every certified inequality is decided in ball arithmetic, or in exact rational arithmetic for polygon simplicity, orientation
  and endpoint-in-disk tests.
* Centres are exact binary numbers and radii are rigorous upper bounds. Edge subdivisions use exact dyadic points of the
  original edge and keep that edge's normal.
* Negative controls in `test_core.py` must and do fail: a bow-tie polygon, a winding test around a zero (gives $2\pi$), wrong
  wall orientation, Krawczyk at a non-critical point, Rouché at a non-zero, and an oversized cone block.

---

## 6. Proposition N (bigon) — [proved, computer-assisted: `python3 cert_N.py`, < 1 s, output `cert_N.out`, `cert_N_log.json`]

**Parameters:** $g_N=(z^2-d^2)(z^4+r^4)$ with $d=287/200$, $r=3/2$; $R_0=5/2$; $\varepsilon=2^{-30}$;
$y_\sigma=0.29250763618\ldots$.

For every $f\in\mathcal F_\varepsilon(g_N,5/2)$:

1. **Saddle.** $U_f$ has exactly one critical point $\sigma_f$ in $X=iy_\sigma+[-10^{-6},10^{-6}]^2$ (Krawczyk). It is a
   saddle with $|\psi|\in[1.060219,1.060227]$.
2. **Cone block.** On $B=\{|x|\le0.03,\ |y-y_\sigma|\le0.03\}$, with frame $\rho=-i$ (exact; $\tilde\psi=-\psi$) and
   $\kappa=1/2$, the cone condition holds with $\min(\operatorname{Re}\tilde\psi-1)\ge0.0372$ (24×24 cells). So $\sigma_f$ is
   the only critical point in $B$, and its right descending separatrix leaves $B$ through
   $J_+=\{x=0.03,\ |y-y_\sigma|\le0.015002\}$.
3. **Tube.**
   * Entrance: $T_0=\{x=0.03,|y-y_\sigma|\le0.017002\}$ with $V\cdot e_x>0$ on $T_0$ (margin $\ge0.061$).
   * Walls: left 676 vertices, right 562 vertices, tilt $\alpha_w=0.04$; $V\cdot n_{\rm in}/|{\rm edge}|\ge2.16\times10^{-3}$
     on every edge.
   * Polygon: 1238 vertices, simple (exact test), positive area $0.140$.
   * Winding: the argument change of $f$ along $\partial P$ is enclosed in $[-4.6\cdot10^{-7},4.6\cdot10^{-7}]$, so it is $0$.
   * Both wall endpoints lie in $D(1.435,0.1)$ (exact test).
4. **Target disk.** In $D(1.435,0.1)$: Rouché holds with $0.4825<2.670$, so there is exactly one zero $b_f$; $V$ points
   strictly inward on the circle (256 arcs, margin $0.92$); there is no critical point.

**Conclusion.** The right descending separatrix of $\sigma_f$ ends at $b_f$. By **Sym** ($g_N$ is even with real
coefficients, and $X$, $B$ are symmetric):
* the left separatrix ends at the unique zero $a_f\in D(-1.435,0.1)$, which is again a clean trapping disk;
* the unique critical point $\sigma'_f\in\bar X$ is a saddle, distinct from $\sigma_f$, with the same two ends.

So **$\{\sigma_f,\sigma'_f\}$ is a bigon at $a_f\neq b_f$**. The point $\zeta_0=-1.435$ (the centre of the clean trapping disk)
lies in $B(a_f)$ or equals $a_f$. Robustness: the certificate also passes with $\varepsilon=2^{-20}$.

## 7. Proposition M (loop saddle) — [proved, computer-assisted: `python3 cert_M.py 0.02 0.1`, ≈ 6 s, output `cert_M.out`, `cert_M_log.json`]

**Parameters:** $g_M=(z-\frac3{10})\big((\frac{2z}{5})^{12}-1\big)$; $R_0=3$; $\varepsilon=2^{-30}$;
$\tilde m=-0.86116509074$, $\tilde\sigma=1.16074568697$.

For every $f\in\mathcal F_\varepsilon(g_M,3)$:

1. **Maximum.** Krawczyk on $\tilde m+[-10^{-6},10^{-6}]^2$ gives a local maximum $m_f$, and $\sup|\psi|\le0.9839$ on
   $D(\tilde m,0.15)$. By **Uq**, $m_f$ is the only critical point in $D(\tilde m,0.15)$.
2. **Saddle.** Krawczyk gives a saddle $\sigma_f\in\tilde\sigma+[-10^{-6},10^{-6}]^2$ with $|\psi|\in[1.35957,1.35958]$, and
   $\operatorname{Re}(-\psi)-1\ge0.0766$ on the block $\{|x-\tilde\sigma|\le0.08,\ |y|\le0.12\}$. By **Uq**, $\sigma_f$ is
   the only critical point there.
3. **Flood.** Set $c:=U_{g_M}(\tilde\sigma)-0.1=-0.92372\ldots$; then $U_f(\sigma_f)>c$ is certified. The flood at level $c$
   seeded at $\sigma_f$, with $h=0.02$:
   * terminates without escaping, staying inside $|z|\le1.88$;
   * consists of 21 242 squares (22 110 examined);
   * contains only clean sub-squares besides those in the two allowed regions, and it meets both.

**Conclusion.** Both ascending separatrices of $\sigma_f$ start at level $U(\sigma_f)>c$ and $U$ increases along them, so they
lie in the component of $\{U>c\}$ that contains $\sigma_f$. By Theorem A they terminate at local maxima, which by **Flood**
lie in an allowed region, and the only maximum there is $m_f$. **So $\sigma_f$ is a loop saddle at $m_f\in D(\tilde m,0.15)$.**

Robustness checks: the result also passes with $h=0.01$ (83 970 squares), with level $U-0.3$, and with $\varepsilon=2^{-20}$.

Note: Lemma 2(2) shows that a third ascending separatrix at $m_f$ is automatic, from bounded basins, so it needs no
certificate.

---

## 8. Proof of Theorem B — [proved, conditional on Theorem A + NSV (N1)–(N4)]

* **$N$.** Apply Proposition R(1) with $g_N$, $R_0=5/2$, $\varepsilon=2^{-30}$, $\zeta_0=-1.435$, and the bigon of
  Proposition N. This gives $\mathbb EN_0\le\frac83-\mathbb P(f\in\mathcal F_{2^{-30}}(g_N,\frac52))<\frac83$.
* **$M$.** Apply Proposition R(2) with $g_M$, $D=D(\tilde m,0.15)$, and the loop saddle of Proposition M. Lemma 2(2) gives
  $\deg-M\ge1$ at $m_f$, hence
  $\mathbb E^0M\le8-\mathbb P(f\in\mathcal F_{2^{-30}}(g_M,3))/(\lambda_{\max}\pi\,0.15^2)<8$. $\blacksquare$

The deficits are not quantified: the probabilities are positive but astronomically small.

## 9. Claim ledger
| Claim | Tag |
|---|---|
| Lemma 1 ($N\le S$; bigon or loop gives $N\le S-1$) | [proved] (uses NSV (N1)–(N4) and Theorem A) |
| Lemma 2 ($\deg\ge1$, $M\le\deg$; loop gives $\deg\ge3$ and $M\le\deg-1$) | [proved] (same) |
| Support lemma, stationarity, Proposition R | [proved] |
| Toolkit E, K, Uq, Cone, Trap, Tube, Flood, Sym | [proved] |
| Proposition N (bigon for all $f$ within $2^{-30}$ of $g_N$) | [proved, computer-assisted, interval arithmetic] |
| Proposition M (loop for all $f$ within $2^{-30}$ of $g_M$) | [proved, computer-assisted, interval arithmetic] |
| **Theorem B** | **[proved at level 1, conditional on Theorem A as provided]** |
| Bigons and loops are rare in samples (0 zeros with $N<S$ among 10 497 zeros in 956 GEF samples) | [numerical] (non-rigorous skeleton extraction) |

## 10. Caveats
* The proof uses Theorem A only as stated: no saddle–saddle connections, separatrix endpoints, and the two means. It also uses
  the almost-sure structure (N1)–(N4) from NSV. I did not re-verify Theorem A.
* $M(m)$ is read as "basins whose closure contains $m$", and neighbours as in NSV §12. Lemma 2(1) shows that this equals the
  number of distinct sinks around $m$.
* The certificates are uniform over the whole sup-norm ball $\mathcal F_\varepsilon(g,R_0)$, not just generic $f$. Theorem A is
  invoked only for the GEF realisation, which lies in $\Omega_0$ almost surely.
* Measurability of $N_0$ and of $m\mapsto M(m)$ is taken for granted, in the same framework in which Theorem A treats $S$ and
  $\deg$.

---

## Phase 2 — comparison with `constructor_B.md`

I opened `constructor_B.md` only after §§0–10 above were written. I compared it with my reconstruction, re-ran its certificates
on a copy in `/tmp` so that its folders were not modified, and traced its configurations in floating point with my own code.

### P2.1 Agreement on the architecture
The written proof has the same four-part structure as my reconstruction:

| Step | `constructor_B.md` | blind reconstruction |
|---|---|---|
| $N\le S$, strict at a double edge (bigon) | Lemma 7.2 | Lemma 1 |
| $M\le\deg$ | Lemma 7.4 | Lemma 2(1) |
| bridge (loop saddle at a maximum) gives $\deg\ge3$ and $M\le\deg-1$ | Lemma 7.5 | Lemma 2(2) |
| robust bigon | Prop. D: $g_D=(z^2-\frac{41}{20})e^{z^4/5}$, $\varepsilon=10^{-7}$ on $\lvert z\rvert\le3$ | Prop. N: $g_N=(z^2-d^2)(z^4+r^4)$, $\varepsilon=2^{-30}$ on $\lvert z\rvert\le\frac72$ |
| robust bridge | Prop. B: $g_B=ze^z$ | Prop. M: $g_M=(z-\frac3{10})((\frac{2z}5)^{12}-1)$ |
| support lemma, translations $T_p$, Palm | §§1.2, 6, 8 | §4 |

In both, the bigon mechanism is a pitchfork of the saddle on the imaginary axis between two real zeros. The functions and
margins differ, but the geometry is the same. In both, the bridge is a saddle whose two ascending separatrices wrap around a
zero to the same maximum.

### P2.2 Differences (none affecting validity)
1. **$\deg(m)\ge3$ at a bridge.**
   * Constructor: uses (S0), "infinitely many saddles", together with the topology of the ascending basin $A(m)$.
   * Mine: uses NSV boundedness of basins. If $\deg(m)=2$, the outer sector would be an unbounded subset of one basin.

   Both arguments are correct. This step matters for the constructor, since $g_B=ze^z$ itself has $\deg(m)=2$; the third
   separatrix exists only for $f$ in the full-probability event. My $g_M$ already has $\deg=14$.
2. **$\deg(m)\ge1$.**
   * Constructor: basins are increasing unions of disks, hence simply connected.
   * Mine: a compact clopen set argument.

   Both are correct.
3. **Lemma 7.2 is slightly sharper** than my Lemma 1: it counts only saddles with exactly one descending separatrix at $a$.
4. **Certification machinery** (independent implementations). Constructor:
   * degree-theory saddle boxes with $\operatorname{Re}w<-1$, with exits obtained from convexity of $U$ in the ascending
     direction;
   * wall-and-arc trap regions (Lemmas 2.2 and 2.7);
   * covers of the trap interior by grid cells with $f\neq0$ and $\nabla U\ne0$.

   Mine:
   * Krawczyk boxes, plus convexity (cone) blocks;
   * tubes whose zero-freeness comes from the argument principle on the boundary;
   * superlevel floods.

   Its saddle-box condition $\operatorname{Re}w<-1$ is exactly my condition $\operatorname{Re}\tilde\psi>1$ (with $\kappa=1$).
5. **Hypotheses.** Both proofs rely on the same inputs:
   * Theorem A: no saddle–saddle connections, separatrix endpoints, $\mathbb ES_0=8/3$, $\mathbb E^0\deg=8$;
   * NSV Thm 1.1 and Lemmas 7.2–7.3.

   The constructor also uses $\lambda_{\max}=1/(3\pi)$, but only for the explicit constant $3\pi$ in
   $\mathbb E^0M\le8-3\pi\,\mathbb P(A_B)$; strictness does not depend on it. It also makes measurability of $N_0$ and $M$
   explicit, resolved by cross-reference to a lemma in `constructor_A.md`, which I did not check. My Phase 1 took measurability
   for granted, as Theorem A does for $S$ and $\deg$. I add this to my caveats.

### P2.3 Checks performed in Phase 2
* **Constructor's certificates re-run.** On a `/tmp` copy, `verify_D.py --load` reports ALL CHECKS PASSED (5 095 boxes,
  5.7 s), and `verify_B.py --load` reports ALL CHECKS PASSED (9 157 boxes, 38.6 s).
* **Independent floating-point traces** (`/tmp/cbcheck/float_check.py`, RK4, not rigorous):
  * $g_D$: saddle $0.267767\,i$ with $|w|=1.05101$; its two descending separatrices reach $+1.4318$ and $-1.4318$.
  * $g_B$: saddle $-0.618034$ with $|w|=2.618$; both ascending separatrices reach the maximum $1.618034$ with $|w|=0.382$.
* **Line-by-line reading** of Lemmas 2.1–2.7, Props. D and B, Lemmas 7.1–7.5 and §8. The orientation and normal conventions in
  (D3) and (B2) agree with the derived traversal directions. The trap $T'$ in Prop. D receives both right separatrices through
  $L$, which contains the right sides of $Q_\pm$. The translations in §8 put the origin inside a clean zero disk (bigon) and
  the maximum inside $[0,1)^2$ (bridge).

### P2.4 Minor remarks (not errors)
* **(m1)** The polyline simplicity, wall disjointness and cover selection in Props. D and B use double-precision geometry with
  margins $\ge10^{-9}$, far above rounding error ($\sim10^{-15}$) on exact double inputs. This is acceptable. It could be made
  fully exact cheaply, as in my implementation (rational arithmetic, plus the argument principle instead of interior covers).
* **(m2)** The explicit constant $3\pi$ depends on the value of $\lambda_{\max}$; the qualitative conclusion does not.
* **(m3)** Measurability is handled through a document outside this comparison.

### P2.5 Verdict
**VALID (level 1).** My blind reconstruction proves Theorem B independently, with different explicit functions and an
independent certification pipeline. It agrees with `constructor_B.md` on every essential step:
* the two deterministic inequalities and their strictness criteria;
* robust certified double-edge and bridge configurations;
* the support lemma, stationarity and the Palm argument.

I found no gap in the constructor's proof. Its computer-assisted propositions re-run successfully, and independent numerics
confirm both configurations. Both proofs are conditional on Theorem A as provided and on the NSV almost-sure structure, which
are hypotheses of the task.
