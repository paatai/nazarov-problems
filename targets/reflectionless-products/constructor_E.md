# Constructor E (fifth pass) — reflectionless-products (N060): Lemma AC

Curated by Paata Ivanisvili

Fifth pass, 2026-12-10. Version 2. Tags: **[proved]** (complete
proof written here; audit pending), **[conditional on X]**, **[numerical]** (evidence only), **[failed]**. "Proved" allows citing results of
the paper `paper/reflectionless-products/main.tex` (version 4) and of `constructor_D.md` that were verified in earlier passes (`AUDIT.md`).

Notation as in the paper: $\beta\in(0,1)$, $\sigma=\beta/2$, $k(t)=\operatorname{sign}(t)|t|^{-\beta}$, $k(0)=0$; restricted growth
$\int(1+|t|)^{-1-\beta}d\nu<\infty$; (H1) $\iint_{I\times I}|k(t-\tau)|\,d\nu\,d\nu<\infty$ for bounded intervals $I$; $W_\nu$ the field (eq:field).
$\nu$ is **$\sigma$-harmonic on an open set $O$** if $\int L\varphi\,d\nu=0$ for $\varphi\in C_c^\infty(O)$; by Lemma `lem:derivative`(b) this holds iff $W_\nu$
is Lebesgue-a.e. constant on each component of $O$.

## 0. Summary

**Main mechanism (new here, as far as we can tell).** In one dimension the interaction energy $-\iint|x-y|^{1-\beta}$ is *displacement
convex* (monotone transport keeps $x-y$ of one sign, and $-r^{1-\beta}$ is convex on $[0,\infty)$), and the field of the mass outside an
interval is decreasing inside it, so the exterior potential is concave there. The reflectionless condition makes the first variation of
the energy under transport vanish. A critical point of a convex functional is a minimizer. On an interval where $\nu$ has
no atoms every competitor is reached by monotone transport, so $\nu$ minimizes the energy against **all** measures of the same mass on the
interval, and the elementary Frostman inequality follows: the potential $V$ with $V'=W_\nu-c$ is maximal on the support. If the interval
lies in the support, $V$ is constant, i.e. $W_\nu=c$ Lebesgue-a.e. The argument says nothing about atoms. Splitting an atom lowers the energy
at an infinite rate, so a measure with an atom in the interval is never the minimizer over all competitors. Monotone transport cannot split atoms.

* **Theorem MP (maximum principle on atom-free intervals)** [proved, §2]. Let $\nu$ be $k$-reflectionless with (H1), $c$ the $\nu$-a.e. value
  of $W_\nu$, and $I$ a bounded open interval with $\nu(I)>0$ such that $\nu|_I$ has no atoms. Let $V(x)=\int_{x_0}^x(W_\nu-c)\,dt$ ($x_0\in I$).
  Then $V$ attains its maximum over $\bar I$ at $\nu$-a.e. point of $I$; that is, $V(y)=\max_{\bar I}V$ for $\nu$-a.e. $y\in I$. No absolute continuity, no lower
  density bound and no condition on a singular continuous part is assumed.
* **Theorem AC0 (Lemma AC on atom-free intervals)** [proved, §3]. Let $\nu$ be $k$-reflectionless with (H1) and $J\subset\operatorname{supp}\nu$ an
  open interval containing no atom of $\nu$. Then $W_\nu=c$ Lebesgue-a.e. on $J$, $\nu$ is $\sigma$-harmonic on $J$, and $\nu|_J=\rho\,dt$
  with $\rho$ continuous and **strictly positive** on $J$, given by the Poisson formula of every interval $\bar I\subset J$.
* **Theorem S (structure under (H1))** [proved, §3]. Let $\nu$ be $k$-reflectionless with (H1) and $A$ its set of atoms.
  * (a) On every component $O$ of $\mathbb R\setminus\bar A$, $\operatorname{supp}\nu\cap O$ is empty or a nondegenerate relatively closed
    subinterval $\Lambda$ of $O$, and $\nu|_O$ is absolutely continuous with a density that is continuous and positive on the interior of $\Lambda$.
  * (b) The singular continuous part of $\nu$ is carried by $\bar A$; it vanishes if $\bar A$ is countable.
  * (c) Every atom in the interior of $\operatorname{supp}\nu$ is a two-sided accumulation point of atoms. Hence, if
    $A\cap\operatorname{int}\operatorname{supp}\nu\ne\emptyset$, then $\bar A\cap\operatorname{int}\operatorname{supp}\nu$ has no isolated
    points and is uncountable.
  * (d) For an open interval $J\subset\operatorname{supp}\nu$, **Lemma AC holds on $J$ if and only if $J$ contains no atom**; in particular
    it holds whenever $\bar A\cap J$ is countable.
* **Consequences** [proved, §4; each is the conditional consequence of Lemma AC listed in `constructor_D.md` §6.2, now unconditional in the
  stated generality]:
  * **Corollary W′ (diffuse measures, unconditional).** Every non-atomic $k$-reflectionless $\nu\ne0$ with (H1) is $c\,m_1$, $c\,(t-p)_+^{\beta/2}dt$
    or $c\,(p-t)_+^{\beta/2}dt$. Equivalently, a reflectionless product measure $m_{d-1}\otimes\nu$ with (H1) that charges no hyperplane parallel to
    $\mathbb R^{d-1}\times\{0\}$ is $c\,m_d$ or a rigid image of $c\,(x_d)_+^{(s-d+1)/2}dm_d$. (Previously this needed $m_1|_{\operatorname{supp}\nu}\ll\nu$.)
  * **Problem `prob:full` under (H1)**: if $\operatorname{supp}\nu=\mathbb R$, then $\nu=c\,m_1$ unless the atoms of $\nu$ have an uncountable
    closure without isolated points. In particular `prob:full` has a positive answer under (H1) for $\nu$ without atoms, with finitely many
    atoms, with a locally finite set of atoms, or more generally whenever $\bar A$ is countable.
  * **Theorem HL′′ (half-line).** Under (H1), if $\operatorname{supp}\nu=[0,\infty)$ and $(0,\infty)$ contains no atom (e.g. $\bar A$ countable),
    then $\nu=b\,t_+^{\beta/2}dt$.
  * **Theorem G′.** Theorem X (finitely many gaps), Corollary Y (one gap), Theorem AH(a) and Theorem Z(i) of the paper hold with the
    hypothesis $m_1|_{\operatorname{supp}\nu}\ll\nu$ replaced by "no atom lies in the interior of $\operatorname{supp}\nu$" (implied by $\bar A$ countable).
  * **Corollary T′.** At an endpoint $b$ of a gap that is not an atom, $W_\nu(b-)=c$ (equality in Theorem T(i)) unless atoms accumulate at $b$ from
    inside the support. This partly answers the question of Remark `rem:T`(b).
* **Corollary AC1 (Lemma AC under a weaker hypothesis than absolute continuity)** [proved, §5.1]. If $J\subset\operatorname{supp}\nu$ and at every $x\in J$ the
  measure $\nu$, with any atom at $x$ removed, satisfies $\nu((x-s,x+s)\setminus\{x\})\ge s^a$ for some $a<\infty$ along a sequence $s\downarrow0$, then $W_\nu=c$ a.e. on $J$ and
  $\nu|_J$ has a continuous positive density. An example is $\nu(I)\ge C|I|^a$ for small intervals $I\subset J$. There is no a priori absolute continuity.
* **Finitely many atoms (perhaps the intended "$k=1$" case)** [proved, Theorem S]. If the closure of the set of atoms is countable (for example, one atom,
  or any finite number), then Lemma AC holds in full: $W_\nu$ is Lebesgue-a.e. constant on every open interval $J\subset\operatorname{supp}\nu$. All results
  hold for every $\beta\in(0,1)$ with no case distinction. The half-line case is Theorem HL′′.
* **The smallest missing lemma** (§5): **(AC-atom)** *a $k$-reflectionless measure with (H1) has no atom in the interior of its support.*
  By Theorem S this is equivalent to Lemma AC in full, and it would answer `prob:full` under (H1). Necessary properties of a counterexample are
  [proved] in §5.1:
  * every interior atom is a two-sided limit of atoms and is not an endpoint of a component of $\mathbb R\setminus\bar A$ (Theorem S(c), Proposition E);
  * the mass on each side of an atom is $O(s^a)$ for every $a$ (**Proposition TH**, window averaging);
  * near an interior atom, $\bar A$ has positive Lebesgue measure, and $W_\nu\ne c$ on a Lebesgue-positive, $\nu$-null subset of it (**Proposition FAT**).

  By Proposition TH, the sharper (AC-atom⁺), "atoms are isolated points of the support", is equivalent to a polynomial lower bound for the
  one-sided mass at an atom (§5.4).
* **Numerics** [numerical, §6]. Periodic equilibria with one heavy atom (weight $W_0$) and $N\le512$ light atoms per period keep a gap of size
  $\approx0.40\,W_0$ ($\beta=\frac12$, light density $1$) around the heavy atom as $N\to\infty$. The light atoms form a slab whose edge behaves like a density
  $(x-g)^{\beta/2}$.

---

## 1. Facts used

From the paper (version 4; all verified in earlier passes, `AUDIT.md`):
* **`lem:pointwise`.** Under (H1), $\nu$-a.e. point is admissible, $W_\nu\in L^1_{\rm loc}(\nu)$, and $\nu$ is $k$-reflectionless iff $W_\nu=c$
  $\nu$-a.e. for a constant $c$.
* **`lem:field`(b).** For admissible $p,q$: $W_\nu(p)-W_\nu(q)=\int[k(p-\tau)-k(q-\tau)]\,d\nu(\tau)$, absolutely convergent.
* **`lem:derivative`(b).** Lebesgue-a.e. point is admissible, $W_\nu\in L^1_{\rm loc}(m_1)$, $\int W_\nu\varphi'\,dt=-\int L\varphi\,d\nu$.
* **`lem:gap`.** On a component $(a,b)$ of $\mathbb R\setminus\operatorname{supp}\nu$, $W_\nu$ is $C^1$ with $W_\nu'(t)=-\beta\int|t-\tau|^{-1-\beta}d\nu(\tau)<0$.
  (The proof only uses that $\operatorname{dist}(t,\operatorname{supp}\nu)>0$ locally uniformly; we apply it to $\nu|_{\mathbb R\setminus I}$ on $I$.)
* **`lem:weyl`** (= Lemma P of `constructor_D.md`; fractional Weyl lemma, known for functions [BB99, FW16, Fa16]) and **`lem:edge`**
  (no atom at an edge of an interval of $\sigma$-harmonicity).
* **Proposition M** ($W_\nu$ constant Lebesgue-a.e. on $\mathbb R$ $\Rightarrow$ $\nu=c\,m_1$), **Theorem F** (finite $\Rightarrow$ single atom),
  **Theorem T** (= Theorem GAP: under (H1) every bounded gap has an atom at an endpoint), **Theorem U** (= HL′: half-line Martin representation)
  with Remark `rem:V`(b) (= Remark (b) after Theorem HL in `constructor_D.md`): under (H1), $\nu((-\infty,0))=0$ and $W_\nu$ Lebesgue-a.e. constant on $(0,\infty)$
  imply $\nu=b\,t_+^{\beta/2}dt$; **Theorem X** (= Theorem G) and Corollary Y (= G1), whose proofs use $m_1|_{\operatorname{supp}\nu}\ll\nu$ only to
  obtain $\sigma$-harmonicity on the interiors of the nondegenerate components.

Elementary facts:
* **(Q) Quantile functions.** For a finite measure $\mu\ge0$ on a compact interval $\bar I$ with $m=\mu(\bar I)>0$, let $F(x)=\mu((-\infty,x]\cap\bar I)$ and
  $Q(u)=\inf\{x:F(x)\ge u\}$, $u\in(0,m)$. Then $Q$ is nondecreasing with values in $\bar I$ and $Q_*(\mathcal L|_{(0,m)})=\mu$. If $\mu$ has no atoms,
  $F$ is continuous, $F(Q(u))=u$, and $Q$ is strictly increasing.
* **(C) Convexity.** $\phi(r)=-\frac1{2(1-\beta)}r^{1-\beta}$ is continuous and convex on $[0,\infty)$, $C^\infty$ on $(0,\infty)$ with $\phi'(r)=-\frac12r^{-\beta}$.
  For a convex function $f$ on an interval and points $x,x+h$ of it, $s\mapsto(f(x+sh)-f(x))/s$ is nondecreasing on $(0,1]$.

---

## 2. Theorem MP

**Setting.** $\nu$ is $k$-reflectionless with (H1); $c$ is the $\nu$-a.e. value of $W_\nu$ (`lem:pointwise`). $I=(a,b)$ is a bounded open interval with
$m:=\nu(I)>0$ and $\nu(\{x\})=0$ for all $x\in I$. Put $\nu_I=\nu|_I$ and $\nu^e=\nu|_{\mathbb R\setminus I}$ (the exterior; it may have atoms at $a$ or $b$).

**Step 1 (splitting the field).** For $x\in I$ put
$$W^e(x)=\int_{\mathbb R\setminus I}\big[k(x-\tau)-k(-\tau)\mathbf 1_{\{|\tau|>1\}}\big]\,d\nu(\tau),\qquad W^i(x)=\int_Ik(x-\tau)\,d\nu(\tau),\qquad C_I=\int_Ik(-\tau)\mathbf 1_{\{|\tau|>1\}}d\nu(\tau).$$
* $W^e=W_{\nu^e}$ on $I$, and it is finite and $C^1$ on $I$ with $(W^e)'(x)=-\beta\int_{\mathbb R\setminus I}|x-\tau|^{-1-\beta}d\nu(\tau)\le0$: $\nu^e$ has restricted
  growth and $\operatorname{supp}\nu^e\subset\mathbb R\setminus I$ (a closed set), so $I$ lies in a component of $\mathbb R\setminus\operatorname{supp}\nu^e$ and `lem:gap` applies to $\nu^e$
  (if $\nu^e=0$, $W^e\equiv0$). In fact $\nu^e\ne0$: otherwise $\nu=\nu_I$ would be finite and, by Theorem F, a single atom.
* $C_I$ is finite: $|k(-\tau)|\le1$ for $|\tau|>1$ and $\nu(I)<\infty$.
* At every admissible $x\in I$ the integral (eq:field) splits into absolutely convergent pieces: $W_\nu(x)=W^i(x)+W^e(x)-C_I$.
* By (H1) and Tonelli, $\int_I|W^i|\,d\nu\le\iint_{I\times I}|x-\tau|^{-\beta}d\nu\,d\nu<\infty$. Since $W_\nu\in L^1(\nu_I)$ (`lem:pointwise`), also
  $\int_I|W^e|\,d\nu<\infty$.

Put $c'=c+C_I$. Then for $\nu$-a.e. $x\in I$:
$$W^i(x)+W^e(x)-c'=W_\nu(x)-c=0.\qquad(2.1)$$

**Step 2 (potentials).** Fix $x_0\in I$ and define on $\bar I$
$$U^i(x)=\frac1{1-\beta}\int_I|x-\tau|^{1-\beta}d\nu(\tau),\qquad G(x)=\int_{x_0}^x\big(W^e(t)-c'\big)\,dt .$$
* $U^i$ is continuous on $\mathbb R$ (bounded continuous integrand on compacts, $\nu(I)<\infty$). By Fubini (the integrand $|t-\tau|^{-\beta}$ is integrable on
  $\bar I\times I$ against $dt\,d\nu$), $U^i(x)-U^i(y)=\int_y^xW^i(t)\,dt$ for $x,y\in\bar I$, using $\frac{d}{dt}\frac{|t-\tau|^{1-\beta}}{1-\beta}=k(t-\tau)$ for $t\ne\tau$ and the absolute
  continuity of $t\mapsto|t-\tau|^{1-\beta}$. So $U^i$ is absolutely continuous on $\bar I$ with $(U^i)'=W^i$ a.e.
* $G$ is $C^2$ on $I$ with $G'=W^e-c'$ and $G''=(W^e)'\le0$, so $G$ is **concave** on $I$. $G$ extends continuously to $\bar I$: $W^e$ is integrable on $I$,
  because $W^e=W_\nu-W^i+C_I$ a.e. on $I$ and both $W_\nu$ (`lem:derivative`(b)) and $W^i$ (Fubini, as above) are in $L^1(I)$. A concave function on $I$ with a
  continuous extension to $\bar I$ is concave on $\bar I$.
* $V_0:=U^i+G$ is absolutely continuous on $\bar I$ with $V_0'=W^i+W^e-c'=W_\nu-c$ a.e. on $I$. Hence $V_0-V$ is constant, where $V(x)=\int_{x_0}^x(W_\nu-c)\,dt$
  is the function in the statement.

**Step 3 (the functional).** For finite measures $\mu\ge0$ carried by $\bar I$ put
$$\Phi(\mu)=-\frac1{2(1-\beta)}\iint|x-y|^{1-\beta}\,d\mu(x)\,d\mu(y)-\int G\,d\mu .$$
Both terms are finite ($|x-y|^{1-\beta}\le|I|^{1-\beta}$ and $G$ is bounded on $\bar I$). Let $\mathcal K=\{\mu\ge0:\mu(\mathbb R\setminus\bar I)=0,\ \mu(\bar I)=m\}$; then $\nu_I\in\mathcal K$.

**Step 4 ($\nu_I$ minimizes $\Phi$ on $\mathcal K$).** Let $\mu_1\in\mathcal K$. Let $Q_0$, $Q_1$ be the quantile functions (Q) of $\nu_I$ and $\mu_1$, and for $s\in[0,1]$
$$Q_s=(1-s)Q_0+sQ_1,\qquad \mu_s=(Q_s)_*\big(\mathcal L|_{(0,m)}\big)\in\mathcal K .$$
($Q_s$ is nondecreasing with values in the convex set $\bar I$.) By (Q), $\mu_0=\nu_I$, and since $\nu_I$ has no atoms, $Q_0$ is strictly increasing; moreover
$Q_0(u)\in I$ for every $u\in(0,m)$: $F_0(x)=\nu((a,x])\to0$ as $x\downarrow a$ and $\to m$ as $x\uparrow b$. Put $g=Q_1-Q_0$, so $|g|\le|I|$. Then
$$\Phi(\mu_s)=\int_0^m\!\!\int_0^m\phi\big(|Q_s(u)-Q_s(v)|\big)\,du\,dv-\int_0^mG(Q_s(u))\,du .$$

*(a) Convexity in $s$.* For $u>v$ both $Q_0(u)-Q_0(v)$ and $Q_1(u)-Q_1(v)$ are $\ge0$, so $|Q_s(u)-Q_s(v)|=Q_s(u)-Q_s(v)=:D_s(u,v)$ is an affine function of $s$ with
values in $[0,\infty)$; the same holds for $u<v$ with the roles exchanged. By (C), $s\mapsto\phi(D_s(u,v))$ is convex. Also $s\mapsto-G(Q_s(u))$ is convex, since
$-G$ is convex on $\bar I$ and $Q_s(u)$ is affine in $s$. Integrating, $s\mapsto\Phi(\mu_s)$ is convex on $[0,1]$. Hence
$$\Phi(\mu_1)-\Phi(\mu_0)\ \ge\ \lim_{s\downarrow0}\frac{\Phi(\mu_s)-\Phi(\mu_0)}s\qquad(\text{the limit exists in }[-\infty,\infty)).\qquad(2.2)$$

*(b) The right derivative.* Write the difference quotient as the integral of
$$q_s(u,v)=\frac{\phi(D_s(u,v))-\phi(D_0(u,v))}s\quad\text{on }(0,m)^2,\qquad r_s(u)=-\frac{G(Q_s(u))-G(Q_0(u))}s\quad\text{on }(0,m).$$
By (C) both are nondecreasing in $s\in(0,1]$, hence bounded above by their values at $s=1$, which are bounded functions
($|q_1|\le\frac1{1-\beta}|I|^{1-\beta}$, $|r_1|\le2\sup_{\bar I}|G|$). As $s\downarrow0$ they decrease to the pointwise derivatives:
* for $u\ne v$, $D_0(u,v)>0$ ($Q_0$ strictly increasing), so $q_s(u,v)\to\phi'(D_0)\,\frac{d}{ds}D_s=-\frac12k\big(Q_0(u)-Q_0(v)\big)\big(g(u)-g(v)\big)$ (for $u<v$ use $|D_s|$ and the oddness of $k$);
* $Q_0(u)\in I$, where $G$ is differentiable, so $r_s(u)\to-G'(Q_0(u))\,g(u)=-\big(W^e(Q_0(u))-c'\big)g(u)$.

The limits are integrable: $\iint|k(Q_0(u)-Q_0(v))|\,du\,dv=\iint_{I\times I}|x-y|^{-\beta}d\nu\,d\nu<\infty$ by (H1), and $\int_0^m|W^e(Q_0(u))-c'|\,du=\int_I|W^e-c'|\,d\nu<\infty$
(Step 1). By monotone convergence (applied to the nondecreasing families $q_1-q_s$, $r_1-r_s$),
$$\lim_{s\downarrow0}\frac{\Phi(\mu_s)-\Phi(\mu_0)}s=-\frac12\iint k\big(Q_0(u)-Q_0(v)\big)\big(g(u)-g(v)\big)\,du\,dv-\int_0^m\big(W^e(Q_0(u))-c'\big)g(u)\,du .$$
Change variables $x=Q_0(u)$, $y=Q_0(v)$ (push-forward of $\mathcal L$ is $\nu_I$) and put $\tilde g=g\circ F_0$, a bounded Borel function on $I$ with $\tilde g(Q_0(u))=g(u)$
(as $F_0(Q_0(u))=u$). The double integral converges absolutely ($|\tilde g|\le|I|$ and (H1)), so by the antisymmetry of $k$ and Fubini
$$-\frac12\iint k(x-y)\big(\tilde g(x)-\tilde g(y)\big)\,d\nu_I\,d\nu_I=-\int_I\tilde g(x)W^i(x)\,d\nu(x).$$
Hence, by (2.1), the right derivative equals $-\int_I\tilde g\,(W^i+W^e-c')\,d\nu=0$. With (2.2): $\Phi(\mu_1)\ge\Phi(\nu_I)$.

**Step 5 (Frostman inequality).** Let $x\in\bar I$ and $\mu_1=m\,\delta_x\in\mathcal K$. For $t\in[0,1]$, $(1-t)\nu_I+t\mu_1\in\mathcal K$ and $\Phi((1-t)\nu_I+t\mu_1)$ is a quadratic
polynomial in $t$ whose derivative at $t=0$ is
$$-\frac1{1-\beta}\iint|y-z|^{1-\beta}d\nu_I(z)\,d(\mu_1-\nu_I)(y)-\int G\,d(\mu_1-\nu_I)=-\int V_0\,d(\mu_1-\nu_I)=-\Big(mV_0(x)-\int_IV_0\,d\nu\Big).$$
By Step 4 the polynomial is minimal at $t=0$, so the derivative is $\ge0$: $V_0(x)\le\bar V:=\frac1m\int_IV_0\,d\nu$ for every $x\in\bar I$.

**Conclusion.** $V_0\le\bar V$ on $\bar I$ and the $\nu_I$-average of $V_0$ is $\bar V$, so $V_0=\bar V$ $\nu_I$-a.e. Thus $\max_{\bar I}V_0=\bar V$ is attained at $\nu$-a.e.
point of $I$. Since $V-V_0$ is constant, the same holds for $V$. This proves:

**Theorem MP** [proved]. *Let $\nu$ be $k$-reflectionless with (H1), $c$ the $\nu$-a.e. value of $W_\nu$, and $I$ a bounded open interval with $\nu(I)>0$ such that
$\nu$ has no atom in $I$. Let $V(x)=\int_{x_0}^x(W_\nu-c)\,dt$. Then $V(y)=\max_{\bar I}V$ for $\nu$-a.e. $y\in I$. Moreover $\nu|_I$ minimizes $\Phi$ on $\mathcal K$,
uniquely (Remark (ii)).*

*Remarks.*
* (i) **Where the hypotheses enter.** (H1): `lem:pointwise` (the identity (2.1) and $W_\nu\in L^1(\nu_I)$) and integrability of the right derivative. No atoms in $I$:
  $D_0(u,v)>0$ off the diagonal. For an atom, $D_s=s|g(u)-g(v)|$ on the atom's square and $\phi(s r)/s\to-\infty$: splitting an atom lowers $\Phi$ at an infinite rate.
  Accordingly the conclusion fails for intervals containing an atom: at an atom $p$ the function $V$ has a strict local minimum (Lemma 3.1 below); for the
  lattice, $I=(-\frac12,\frac12)$ gives $V(0)<V(x)$ for small $x\ne0$.
* (ii) **Uniqueness** [proved; not used below]. Let $\mu_1\in\mathcal K$ with $\Phi(\mu_1)=\Phi(\nu_I)$. The convex function $s\mapsto\Phi(\mu_s)$ is minimal at $s=0$ and
  takes the same value at $s=1$, so it is constant on $[0,1]$. Since $\phi$ is strictly convex on $[0,\infty)$, $s\mapsto\phi(D_s(u,v))$ is strictly convex unless
  $D_1(u,v)=D_0(u,v)$; as all the terms are convex, $D_1=D_0$ for a.e. $(u,v)$, so $Q_1=Q_0+h$ a.e. for a constant $h$. If $h\ne0$, the term $-\int_0^mG(Q_0(u)+sh)\,du$ is
  strictly convex in $s$, because $G''=(W^e)'<0$ on $I$ ($\nu^e\ne0$, Step 1); a contradiction. So $h=0$ and $\mu_1=\nu_I$.
* (iii) **Physical reading.** $\Phi$ is the energy of a repulsive one-dimensional gas (pair interaction $-|x-y|^{1-\beta}$) in the convex well $-G$ created by the
  exterior mass. Reflectionless = force-free; displacement convexity turns force-free into minimal, and a minimizer sits where its total potential energy
  $-V_0$ is smallest.
* (iv) **Credits.** Displacement convexity of interaction energies is due to McCann (R. J. McCann, *A convexity principle for interacting gases*, Adv. Math.
  128 (1997) 153–179). In one dimension only convexity of the pair potential on $(0,\infty)$ is needed, because monotone rearrangement preserves order.
  For *periodic discrete* measures, the same convexity in the positions of the atoms, on the chamber of a fixed cyclic order, was used in the
  hostile audit of the first pass (`audit_hostile.md`, "Theorem 3.4 holds globally, by convexity") to show that for every choice of positive weights
  there is exactly one reflectionless $N$-periodic configuration up to translation. For equal weights this is classical (Ventevogel 1978;
  Sandier–Serfaty 2015, Prop. 2.3). Steps 3–4 are the analogue for arbitrary measures on an interval in an exterior field. The new ingredients
  are the concave exterior potential from `lem:gap` and the passage from transport-criticality to the Frostman inequality.
  The Frostman inequality for constrained minimizers is classical (Frostman 1935; for external fields see Saff–Totik,
  *Logarithmic Potentials with External Fields*, 1997, Ch. I); Step 5 is the elementary proof of the direction used. The application to reflectionless
  measures (Steps 1–4: the reflectionless identity as the vanishing first variation, the concave exterior potential) is new as far as we can tell.

---

## 3. Lemma AC on atom-free intervals; structure

**Theorem AC0** [proved]. Let $\nu$ be $k$-reflectionless with (H1), and let $J$ be an open interval with $J\subset\operatorname{supp}\nu$ and $\nu(\{x\})=0$ for every $x\in J$.
Then $W_\nu=c$ Lebesgue-a.e. on $J$. Consequently $\nu$ is $\sigma$-harmonic on $J$, and $\nu|_J=\rho\,dt$ with $\rho$ continuous and strictly positive on $J$, satisfying
$\rho(x)=\int_{\mathbb R\setminus\bar I}P_I(x,y)\,d\nu(y)$ for every bounded open interval $I$ with $\bar I\subset J$ and $x\in I$.

*Proof.* Let $I$ be a bounded open interval with $\bar I\subset J$. Every point of $I$ lies in $\operatorname{supp}\nu$, so every open subinterval of $I$ has positive
$\nu$-measure; in particular $\nu(I)>0$, and $\operatorname{supp}(\nu|_I)=\bar I$. By Theorem MP, $E=\{x\in\bar I:V(x)=\max_{\bar I}V\}$ has full $\nu|_I$-measure. $E$ is closed
($V$ is continuous), so $E\supseteq\operatorname{supp}(\nu|_I)=\bar I$. Thus $V$ is constant on $\bar I$, and $W_\nu-c=V'=0$ a.e. on $I$. Exhausting $J$ by such $I$ gives
$W_\nu=c$ a.e. on $J$, hence $\sigma$-harmonicity (`lem:derivative`(b)), the continuous density and the Poisson formula (`lem:weyl`). Positivity: for $x\in I$,
$\bar I\subset J$, the kernel $P_I(x,y)$ is positive for $y\notin\bar I$, and $\nu(J\setminus\bar I)>0$ because $J\setminus\bar I$ contains an open interval inside
$\operatorname{supp}\nu$. $\square$

**Lemma 3.1 (strict local minimum at an atom)** [proved]. Let $\nu$ satisfy (H1) and restricted growth, let $p$ be an atom of weight $w>0$, admissible, with
$W_\nu(p)=c$ (true for every atom of a $k$-reflectionless $\nu$ with (H1), by `lem:pointwise`). Then
$V(t)-V(p)=\frac w{1-\beta}|t-p|^{1-\beta}(1+o(1))$ as $t\to p$, where $V=\int(W_\nu-c)\,dt$. In particular $p$ is a strict local minimum of $V$.

*Proof.* Let $\nu'=\nu-w\delta_p$. Then $W_\nu=w\,k(\cdot-p)+W_{\nu'}+{\rm const}$ a.e., and at $p$ (convention $k(0)=0$) $W_\nu(p)=W_{\nu'}(p)+{\rm const}$. Admissibility of $p$ gives
$\int_{|\tau-p|<1}|p-\tau|^{-\beta}d\nu'<\infty$. With $r=|t-p|\le\frac12$ and `lem:field`(b),
$$\int_p^t\big(W_{\nu'}(s)-W_{\nu'}(p)\big)\,ds=\int\Big[\int_p^t\big(k(s-\tau)-k(p-\tau)\big)ds\Big]d\nu'(\tau)$$
(Fubini: the absolute integrand is bounded by the three terms below). For $|\tau-p|\le2r$ the inner integral is at most $\frac2{1-\beta}(3r)^{1-\beta}+r|p-\tau|^{-\beta}$; for
$2r<|\tau-p|\le1$ it is at most $\beta r^2(|p-\tau|/2)^{-1-\beta}\le 2^{1+\beta}\beta\,r\,(r/|p-\tau|)|p-\tau|^{-\beta}$; for $|\tau-p|>1$ it is $O(r^2(1+|\tau|)^{-1-\beta})$. Hence the integral is
$$O\big(r^{1-\beta}\nu'(B(p,2r))\big)+O\Big(r\!\int_{B(p,2r)}\!|p-\tau|^{-\beta}d\nu'\Big)+O\Big(r\!\int_{2r<|\tau-p|\le1}\!\tfrac r{|p-\tau|}|p-\tau|^{-\beta}d\nu'\Big)+O(r^2)=o(r^{1-\beta}),$$
using $\nu'(B(p,2r))\to0$ ($\nu'$ has no atom at $p$), admissibility, and dominated convergence for the third term. Since $W_{\nu'}(p)+{\rm const}=W_\nu(p)=c$,
$V(t)-V(p)=w\int_p^tk(s-p)\,ds+o(r^{1-\beta})=\frac w{1-\beta}r^{1-\beta}+o(r^{1-\beta})$. $\square$

**Theorem S (structure)** [proved]. Let $\nu$ be $k$-reflectionless with (H1), $A$ its (countable) set of atoms, $\bar A$ its closure.
* (a) Let $O$ be a component of $\mathbb R\setminus\bar A$. Then $\operatorname{supp}\nu\cap O$ is empty or a nondegenerate interval $\Lambda$, relatively closed in $O$; $\nu|_O$ is
  absolutely continuous; its density is continuous and positive on $\operatorname{int}\Lambda$, and $W_\nu=c$ a.e. on $\Lambda$.
* (b) The singular continuous part $\nu_{sc}$ of $\nu$ satisfies $\nu_{sc}(\mathbb R\setminus\bar A)=0$. If $\bar A$ is countable, $\nu_{sc}=0$.
* (c) Every atom $p\in\operatorname{int}\operatorname{supp}\nu$ is a limit of atoms from the left and from the right. If $A\cap\operatorname{int}\operatorname{supp}\nu\ne\emptyset$, the set
  $F=\bar A\cap\operatorname{int}\operatorname{supp}\nu$ is relatively closed in $\operatorname{int}\operatorname{supp}\nu$, has no isolated points, and is uncountable.
* (d) For an open interval $J\subset\operatorname{supp}\nu$: $W_\nu$ is Lebesgue-a.e. constant on $J$ iff $J\cap A=\emptyset$. In general $\nu$ is $\sigma$-harmonic on $J\setminus\bar A$.

*Proof.* (a) *Connectedness.* Suppose $x<y<z$ in $O$ with $x,z\in\operatorname{supp}\nu$, $y\notin\operatorname{supp}\nu$. Let $(a',b')$ be the component of $\mathbb R\setminus\operatorname{supp}\nu$
containing $y$; then $x\le a'<b'\le z$, so $(a',b')$ is a bounded gap whose endpoints lie in $O$ and are therefore not atoms. This contradicts Theorem T
(= Theorem GAP(iii)). (Alternatively: Theorem MP on a bounded interval $I\Subset O$ containing $[x,z]$ gives $V(a')=V(b')=\max_{\bar I}V$, while $V''=W_\nu'<0$ on $(a',b')$
by `lem:gap`, so $V>\max V$ inside the gap.) So $\Lambda=\operatorname{supp}\nu\cap O$ is an interval (relatively closed). If $\Lambda=\{x\}$, then $\nu|_O=\nu(\{x\})\delta_x=0$
(no atom in $O$), contradicting $x\in\operatorname{supp}\nu$; so $\Lambda$ is empty or nondegenerate.
*Absolute continuity.* $\nu(O\setminus\Lambda)=0$; $\operatorname{int}\Lambda$ is an open interval contained in $\operatorname{supp}\nu$ without atoms, so Theorem AC0 gives a continuous
positive density there and $W_\nu=c$ a.e. there; the at most two endpoints of $\Lambda$ in $O$ are not atoms, so they carry no mass.
(b) By (a), $\nu|_{\mathbb R\setminus\bar A}$ is absolutely continuous, so $\nu_{sc}(\mathbb R\setminus\bar A)=0$; a continuous measure gives zero mass to a countable set.
(c) Let $p\in A\cap\operatorname{int}\operatorname{supp}\nu$ and suppose $(p,p+\varepsilon)\cap A=\emptyset$ with $(p,p+\varepsilon)\subset\operatorname{supp}\nu$ (shrink $\varepsilon$). By Theorem AC0, $\nu$ is
$\sigma$-harmonic on $(p,p+\varepsilon)$, and `lem:edge` gives $\nu(\{p\})=0$, a contradiction. The left side is symmetric. Hence $p$ is a two-sided limit of atoms, which
lie in $\operatorname{int}\operatorname{supp}\nu$ when close to $p$. So $F$ is the closure in $\operatorname{int}\operatorname{supp}\nu$ of $A\cap\operatorname{int}\operatorname{supp}\nu$. An isolated point of
$F$ would be an atom (isolated points of the closure of a set belong to the set) that is not a limit of atoms, which was just excluded. A nonempty locally
compact space without isolated points is uncountable (Baire).
(d) If $J\cap A=\emptyset$, Theorem AC0. If $p\in J\cap A$ and $W_\nu$ were a.e. constant on $J$, then $\nu$ would be $\sigma$-harmonic on $J$, so $\nu|_J$ would have a
continuous density (`lem:weyl`), contradicting $\nu(\{p\})>0$. For the last claim, every $x\in J\setminus\bar A$ has an atom-free open neighbourhood inside $J$, on which
Theorem AC0 applies; a partition of unity gives $\int L\varphi\,d\nu=0$ for $\varphi\in C_c^\infty(J\setminus\bar A)$. $\square$

---

## 4. Consequences

**Corollary W′ (diffuse reflectionless measures)** [proved]. Let $\nu\ne0$ be $k$-reflectionless, non-atomic, with (H1). Then $\nu$ is $c\,m_1$, $c\,(t-p)_+^{\beta/2}dt$
or $c\,(p-t)_+^{\beta/2}dt$ ($c>0$, $p\in\mathbb R$). Equivalently (Theorem A), a reflectionless product measure $m_{d-1}\otimes\nu$ for $R^s$, $s\in(d-1,d)$, with $\nu$
satisfying (H1) and giving zero mass to every point (i.e. no hyperplane $\mathbb R^{d-1}\times\{t\}$ carries a multiple of its surface measure), is $0$, $c\,m_d$, or a rigid
image of $c\,(x_d)_+^{(s-d+1)/2}dm_d$.

*Proof.* By Corollary W (= GAP2, first part: Theorem T excludes bounded gaps, Theorem F excludes compact support), $\operatorname{supp}\nu$ is $\mathbb R$ or a closed
half-line. Its interior contains no atom, so Theorem AC0 gives $W_\nu=c$ a.e. on the interior. If $\operatorname{supp}\nu=\mathbb R$, Proposition M gives $\nu=c\,m_1$. If
$\operatorname{supp}\nu=[p,\infty)$, translate to $p=0$: $\nu((-\infty,0))=0$ and $W_\nu=c$ a.e. on $(0,\infty)$; by Theorem U (= HL′) $\nu=(a\,t_+^{\sigma-1}+b\,t_+^{\sigma})dt$ and (H1)
forces $a=0$ (Remark G(a)), exactly as in Theorem HL. The case $(-\infty,p]$ follows by reflection ($\check\nu(E)=\nu(-E)$ is $k$-reflectionless with (H1)). $\square$

**Corollary FS (full support under (H1))** [proved]. Let $\nu$ be $k$-reflectionless with (H1) and $\operatorname{supp}\nu=\mathbb R$. Then either $\nu=c\,m_1$, or the closure of the set
of atoms of $\nu$ is a nonempty closed set without isolated points (hence uncountable), every atom being a two-sided limit of atoms. In particular
**Problem `prob:full` has a positive answer under (H1) whenever $\bar A$ is countable** (e.g. finitely many atoms, a locally finite set of atoms, or atoms
accumulating at countably many points).

*Proof.* If $A=\emptyset$, Corollary W′. Otherwise Theorem S(c) with $\operatorname{int}\operatorname{supp}\nu=\mathbb R$. $\square$

**Theorem HL′′ (half-line)** [proved]. Let $\nu$ be $k$-reflectionless with (H1), $\operatorname{supp}\nu=[0,\infty)$, and suppose $\nu$ has no atom in $(0,\infty)$ (by Theorem S(c) it
suffices that the closure of $A\cap(0,\infty)$ is countable). Then $\nu=b\,t_+^{\beta/2}dt$, $b>0$.

*Proof.* Theorem AC0 on $J=(0,\infty)$, then Theorem U and (H1) as in Corollary W′. $\square$

**Corollary T′ (the field at a gap endpoint)** [proved]. Let $\nu$ be $k$-reflectionless with (H1), let $(a,b)$ be a bounded or unbounded component of
$\mathbb R\setminus\operatorname{supp}\nu$ with $b<\infty$ and $\nu(\{b\})=0$, and suppose that some interval $(b,b+\delta)$ contains no atom. Then $W_\nu$ is continuous on a
neighbourhood of $b$, and $W_\nu(b-)=W_\nu(b)=c$: equality holds in Theorem T(i). The same holds at a left endpoint $a$ if $(a-\delta,a)$ contains no atom. So
equality in Theorem T(i),(ii) can fail only at an endpoint that is a one-sided limit of atoms from inside the support. The paper leaves this question
open (Remark `rem:T`(b)). This is case (e1) of `constructor_D.md` §6.1, made unconditional by Theorem AC0.

*Proof.* First, $(b,b+\delta')\subset\operatorname{supp}\nu$ for some $\delta'\in(0,\delta]$. Otherwise there are points of $\mathbb R\setminus\operatorname{supp}\nu$ in $(b,b+\varepsilon)$ for every
$\varepsilon>0$, and then there is a component $(a'',b'')$ of $\mathbb R\setminus\operatorname{supp}\nu$ with $b<a''<b''<b+\delta$. (Take a point $y\in(b,b+\delta/2)$ outside the support. If its
component reaches $b+\delta$, then a point outside the support between $b$ and the left endpoint of that component gives a component inside $(b,b+\delta/2)$.
Such components have left endpoints $>b$: an endpoint equal to $b$ would make $b$ an isolated point of $\operatorname{supp}\nu$, hence an atom.) Neither $a''$ nor $b''$ is
an atom, which contradicts Theorem T(iii). By Theorem AC0, $\nu$ is $\sigma$-harmonic on $U=(b,b+\delta')$.
`lem:dirichlet`(c), with $O=(b,b+\delta'/2)$, gap endpoint $b$ and $U$ as above, gives the continuity of $W_\nu$ near $b$ and $W_\nu(b)=$ the a.e. value of $W_\nu$ on $U$,
which is $c$ by Theorem AC0. Then $W_\nu(b-)=W_\nu(b)$ by continuity. The left endpoint follows by reflection. $\square$

**Theorem G′ (finitely many gaps)** [proved]. The conclusions (i)–(v) of Theorem X (= Theorem G of `constructor_D.md`), Corollary Y (= G1), Theorem AH(a)
and Theorem Z(i) hold with "$m_1|_{\operatorname{supp}\nu}\ll\nu$" replaced by "no atom of $\nu$ lies in the interior of $\operatorname{supp}\nu$" (implied by: the closure of the
atoms is countable). In Theorem Z(i) the support is $\{p_0,p_1\}\cup[q,\infty)$, so the hypothesis is "no atom in $(q,\infty)$". The equivalence in Z(i), with
$r_*$, and the uniqueness up to a positive factor remain as stated.

*Proof.* In the paper's proof of Theorem X (l. 1816–1825), absolute continuity is used only at the start of (ii): "Since $m_1|_{K_j}\ll\nu$, $W_\nu=c$
Lebesgue-almost everywhere on the interior of $K_j$, so $\nu$ is $\sigma$-harmonic there". For $K_n$ with $n=0$ it is used through Theorem V. The interior of a
nondegenerate component is an open interval contained in $\operatorname{supp}\nu$ without atoms, so Theorem AC0 gives the same conclusion; for $n=0$ use Theorem HL′′.
The rest of the proof (`lem:weyl`, `lem:edge`, `lem:HS`, `lem:ext`, `lem:dirichlet`, `lem:contfield`, Theorem K, Theorem T) does not use absolute continuity. The
proof of Corollary Y (l. 1828–1830) uses only Theorem X and Theorem J. The necessity part of Theorem AH(a) (l. 1880) uses only Theorem X(i),(ii) and
`lem:SA`. Its converse produces measures with a positive continuous density on $(0,\infty)$, hence without atoms there. Theorem Z(i) is derived from
Theorem AH(a) and the rank computation (l. 1897–1903), which does not involve the hypothesis. $\square$

*Remark.* In $\mathbb R^d$ these say: for reflectionless product measures with (H1) that charge no hyperplane in the interior of their support, the support
determines the measure as in Theorems V, X, Corollaries W, Y of the paper, without any absolute continuity assumption.

---

## 5. The smallest missing lemma

**(AC-atom).** *Let $\nu$ be $k$-reflectionless with (H1). Then no atom of $\nu$ lies in the interior of $\operatorname{supp}\nu$.*

By Theorem S(d), (AC-atom) is equivalent to Lemma AC (for all $\nu$ and $J$). With Corollary FS it would answer `prob:full` positively under (H1), and with
Corollary W′, Theorem HL′′ and Theorem G′ it would remove every remaining regularity assumption except (H1) from the half-line and finite-gap classifications.

### 5.1 What a counterexample must look like [proved]

Throughout, $\nu$ is $k$-reflectionless with (H1), $c$ is the $\nu$-a.e. value of $W_\nu$, $A$ is the set of atoms, and $V=\int(W_\nu-c)\,dt$.

**Proposition TH (thin one-sided mass at an atom)** [proved]. Let $p$ be an atom and $m(s)=\nu((p,p+s])$. If $m(s)>0$ for every $s>0$, then $m(s)=o(m(2s))$ as
$s\downarrow0$; consequently $m(s)=O(s^{a})$ for every $a>0$. The same holds for $\nu([p-s,p))$.

*Proof.* Translate so that $p=0$ (translations preserve $k$-reflectionlessness and (H1)); let $w=\nu(\{0\})$, $\nu'=\nu-w\delta_0$. The point $0$ is admissible
(`lem:pointwise`; it carries positive mass). Fix $r\in(0,\frac18)$ and $\Omega=(0,r]$. For $\nu'$-a.e. $q\in\Omega$, $q$ is admissible, $W_\nu(q)=c$, and (eq:field) splits into
absolutely convergent parts:
$$W_\nu(q)=w\,q^{-\beta}+S(q)+L(q)-R_r(q)+F(q),$$
$S(q)=\int_\Omega k(q-\tau)\,d\nu'(\tau)$, $L(q)=\int_{[-1/2,0)}(q-\tau)^{-\beta}d\nu'(\tau)\ge0$, $R_r(q)=\int_{(r,1/2]}(\tau-q)^{-\beta}d\nu'(\tau)\ge0$, and
$F(q)=\int_{|\tau|>1/2}[k(q-\tau)-k(-\tau)\mathbf 1_{\{|\tau|>1\}}]\,d\nu'(\tau)$. (The atom contributes $wk(q)$, and its normalising term vanishes.) For $q\in[0,\frac14]$ and $|\tau|>\frac12$, $|q-\tau|\ge\frac14$,
so $|F|\le C_F$ on $[0,\frac14]$ by restricted growth, as in the proof of `lem:derivative`(b). By (H1), $\iint_{\Omega\times\Omega}|k|\,d\nu'd\nu'<\infty$, so $\int_\Omega S\,d\nu'=0$ by Fubini and
antisymmetry; $\int_\Omega q^{-\beta}d\nu'<\infty$ by admissibility of $0$; and $L,R_r\in L^1(\nu'|_\Omega)$ by (H1). Integrating $W_\nu-c=0$ against $\nu'|_\Omega$ and dropping
$L\ge0$:
$$\int_{(0,r]}R_r\,d\nu'\ \ge\ w\int_{(0,r]}q^{-\beta}d\nu'(q)-C_1m(r)\ \ge\ w\,r^{-\beta}m(r)-C_1m(r),\qquad C_1=|c|+C_F.\qquad(5.1)$$
Let $0<s<\frac1{16}$ and average (5.1) over $r\in[s,2s]$. By Tonelli, the average of the left side is
$\iint_{0<q<\tau\le1/2}(\tau-q)^{-\beta}\,\frac1s\big|\{r\in[s,2s]:q\le r<\tau\}\big|\,d\nu'(q)\,d\nu'(\tau)$, where the length is at most $\min(s,\tau-q)$ and vanishes unless $q\le2s$ and $\tau>s$.
Pairs with $\tau\le4s$ contribute at most $s^{-1}(4s)^{1-\beta}m(2s)m(4s)$, since $(\tau-q)^{-\beta}\min(s,\tau-q)\le(\tau-q)^{1-\beta}$. Pairs with $\tau>4s$, $q\le2s$, have $\tau-q\ge\tau/2$ and
contribute at most $2^\beta m(2s)N(4s)$, $N(t):=\int_{(t,1/2]}\tau^{-\beta}d\nu'(\tau)$. The average of the right side is at least $w(2s)^{-\beta}\bar m(s)-C_1m(2s)$ with
$\bar m(s)=\frac1s\int_s^{2s}m(r)\,dr\ge m(s)$. Hence
$$m(s)\le\bar m(s)\le\varepsilon(s)\,m(2s),\qquad \varepsilon(s)=\frac{2^\beta}w\Big[4^{1-\beta}m(4s)+2^\beta s^\beta N(4s)+C_1s^\beta\Big].$$
Here $m(4s)\to0$ ($\nu'$ has no atom at $0$), and for $0<4s<\delta$, $s^\beta N(4s)\le4^{-\beta}m(\delta)+s^\beta\delta^{-\beta}\nu'((0,\frac12])$, so $\limsup_{s\to0}s^\beta N(4s)\le4^{-\beta}m(\delta)$ for every $\delta$, i.e.
$s^\beta N(4s)\to0$. So $\varepsilon(s)\to0$. Given $a>0$, choose $s_a$ with $\varepsilon\le2^{-a}$ on $(0,s_a]$; then $m(2^{-j}s_a)\le2^{-ja}m(s_a)$, which gives $m(s)=O(s^a)$. The left side
follows by reflection. $\square$

*Reading.* The atom pushes nearby mass away with force $w\,q^{-\beta}$; on average over a window the self-interaction cancels, so the push must be balanced by mass
further out, and this forces the mass to thin out faster than any power towards the atom. In the paper's examples every atom is an isolated point of the
support, which is consistent with this.

**Corollary AC1 (Lemma AC under a lower mass bound)** [proved]. Let $J\subset\operatorname{supp}\nu$ be an open interval. Suppose that for every $x\in J$ there are
$a<\infty$ and $s_n\downarrow0$ with
$$\nu\big((x-s_n,x+s_n)\setminus\{x\}\big)\ \ge\ s_n^{a},$$
i.e. the lower local dimension at $x$ of $\nu$, with its atom at $x$ removed, is finite. Then $J$ contains no atom. Hence $W_\nu=c$ Lebesgue-a.e. on $J$, and $\nu|_J$ has a
continuous positive density (Theorem AC0). The hypothesis holds, for instance, if $\nu(I)\ge C|I|^a$ for all intervals $I\subset J$ of small length. It is much weaker
than a lower density bound $\nu\ge c\,m_1$ on $J$; it does not presuppose that $\nu$ is absolutely continuous; and it is not comparable with $m_1|_J\ll\nu$.

*Proof.* Let $p\in J$ be an atom. Since $p\in\operatorname{int}\operatorname{supp}\nu$, both one-sided masses $\nu((p,p+s])$ and $\nu([p-s,p))$ are positive for every $s>0$. By
Proposition TH, both are $O(s^{a+1})$, so $\nu((p-s,p+s)\setminus\{p\})=O(s^{a+1})$. This contradicts the hypothesis at $x=p$ along $s=s_n$ for large $n$. $\square$

**Proposition FAT** [proved]. Let $p\in A$ and let $J'$ be an open interval with $p\in J'\subset\operatorname{supp}\nu$. Then $\{x\in J':W_\nu(x)\ne c\}$, a $\nu$-null set
(`lem:pointwise`), has positive Lebesgue measure, and up to a Lebesgue-null set it is contained in $\bar A$. In particular $|\bar A\cap J'|>0$; and if
$J\subset\operatorname{supp}\nu$ is an open interval, then $\bar A\cap J$ has positive Lebesgue measure in every open interval that meets it.

*Proof.* By Theorem S(d), $W_\nu=c$ a.e. on $J'\setminus\bar A$. If $W_\nu=c$ a.e. on $J'$, then the absolutely continuous function $V$ is constant on $J'$, contradicting Lemma 3.1
at $p$. For the last claim: an open interval $J''$ meeting $\bar A\cap J$ gives an open interval $J''\cap J$ meeting $\bar A$, hence containing an atom; apply the first part to
$J''\cap J$. $\square$

**Proposition E (atoms are not endpoints)** [proved]. If $p\in A\cap\operatorname{int}\operatorname{supp}\nu$, then $p$ is not an endpoint of a component of
$\mathbb R\setminus\bar A$.

*Proof.* If $(p,e)$ were a component of $\mathbb R\setminus\bar A$, then for small $\ell$ the interval $(p,p+\ell)$ would be atom-free and contained in $\operatorname{supp}\nu$, so
$\nu$ would be $\sigma$-harmonic there (Theorem AC0), and `lem:edge` would give $\nu(\{p\})=0$. Same on the left. $\square$

So a counterexample to (AC-atom) has, inside an interval $J\subset\operatorname{supp}\nu$: a closed set $\bar A\cap J$ without isolated points, of positive Lebesgue
measure in every open interval meeting it, in which the atoms are dense, with no atom an endpoint of a complementary interval; on each
complementary interval a continuous positive density; mass decaying faster than any power on each side of every atom; and a Lebesgue-positive,
$\nu$-null set on which $W_\nu\ne c$. Correspondingly, $V$ has a strict local minimum at a dense set of points of $J$ (Lemma 3.1), and $V'=W_\nu-c$ is
supported, up to null sets, in a fat $\nu$-null subset of $\bar A$.

### 5.2 Evidence for (AC-atom)

* **No example.** In all known $k$-reflectionless measures (Theorems C, D, J, L, X, Z, AH and Proposition B of the paper), every atom is an isolated point
  of the support. In Theorem L the atoms accumulate at $0$, which is not an atom. The list of necessary properties in 5.1 is long and rigid.
* **Chain heuristic** [heuristic, not a proof]. Consider a one-sided chain of atoms $q_n\downarrow p$ with weights $w_n$, near an atom $p$ of weight $w$, and keep only
  nearest-neighbour forces. The atom pushes $q_n$ to the right with force $\approx w\,(q_n-p)^{-\beta}$. Mass to the left of $q_n$ also pushes right, so only the neighbour
  $q_{n-1}$ pulls back, with force $\approx w_{n-1}(q_{n-1}-q_n)^{-\beta}$. Balance gives $(q_{n-1}-q_n)/(q_n-p)\approx(w_{n-1}/w)^{1/\beta}$, and $q_n\to p$ forces
  $\sum_n(w_n/w)^{1/\beta}=\infty$. This is incompatible with $\sum w_n<\infty$, because $1/\beta>1$. Proposition TH is a rigorous, weaker form of this.
* **Numerics** (§6) [numerical]: periodic equilibria with one heavy atom and $N$ light atoms per period keep a gap around the heavy atom that does not
  close as $N$ grows. The light atoms form a slab, and the heavy atom stays at the edges of gaps, as in Theorem T.

### 5.3 Evidence against, and why the present methods stop

* **Monotone competitors cannot see atoms.** Steps 3–4 apply verbatim to $\mu_1=T_\#\nu_I$, for any nondecreasing $T:\bar I\to\bar I$, *even if $\nu_I$ has atoms*.
  On the square of an atom, $Q_0(u)=Q_0(v)$ and $Q_1(u)=T(Q_0(u))=Q_1(v)$, so $D_s=0$ there for every $s$; elsewhere $D_0>0$. Hence every $k$-reflectionless measure with (H1)
  minimizes $\Phi$ among its monotone rearrangements [proved, same proof]. A proof of (AC-atom) therefore needs competitors that split atoms. For those
  competitors $s\mapsto\phi(|D_s|)$ is not convex: $-|x|^{1-\beta}$ has a cusp maximum at $0$. Or it needs another mechanism.
* **No contradiction from the potential alone.** An absolutely continuous $V$ with strict local minima at a dense set, and with $V'$ supported in a fat
  nowhere dense set, exists. For example, $\sum_jw_j|x-q_j|^{1-\beta}$ with rapidly decaying weights has strict cusp minima at the $q_j$. So the qualitative
  information on $V$ in 5.1 is consistent.
* **Finite-level constructions.** Theorem AH(b) adds atoms one at a time next to an edge, and Theorem D perturbs lattices by the implicit function
  theorem. Iterating infinitely often could, in principle, produce accumulating atoms. Nothing controls the limit, but nothing excludes it either,
  apart from the constraints in 5.1.

### 5.4 A sharper form and a reduction

**(AC-atom⁺)** *Every atom of a $k$-reflectionless $\nu$ with (H1) is an isolated point of $\operatorname{supp}\nu$.* This holds in every known example and
implies (AC-atom). By Proposition TH, (AC-atom⁺) is equivalent to a **polynomial lower bound**: whenever an atom $p$ is a limit of $\operatorname{supp}\nu$
from the right, $\nu((p,p+s])\ge s^{a}$ for some $a$ and a sequence $s\downarrow0$ (and likewise from the left). So the missing input is a quantitative lower bound
for the mass near an atom. Window averaging gives an upper bound but no lower bound.

---

## 6. Numerics [numerical]

Evidence only; no statement above uses it. Scripts and outputs are in `code_E/`: `periodic_gap.py`, `periodic_gap_output.txt`, `extrapolate.py`,
`extrapolate_output.txt`, `gap_vs_weight.py`, `gap_vs_weight_output.txt`. Each run took less than one minute in a single process.

**Model.** The period is $1$. A heavy atom of weight $W_0$ sits at $0$, and $N$ light atoms of weight $M/N$ sit at $0<x_1<\dots<x_N<1$, symmetric under $x\mapsto1-x$.
A periodic discrete measure is $k$-reflectionless iff $\sum_jw_j\Phi(x_i-x_j)=0$ at every atom (summing this against the weights shows that the common value
must be $0$), with $\Phi(y)=\zeta(\beta,y)-\zeta(\beta,1-y)$ on $(0,1)$ (`lem:periodic`, `cor:periodic`). For a fixed cyclic order the energy with pair potential
$\Psi$, $\Psi'=-\Phi$, $\Psi''=\beta(\zeta(\beta+1,y)+\zeta(\beta+1,1-y))>0$, is convex in the positions (as in the hostile audit of the first pass). So the
equilibrium is unique once the heavy atom is fixed. It is
computed by damped Newton iteration. The Hurwitz zeta function is evaluated by Euler–Maclaurin and agrees with mpmath to relative error $\le4\cdot10^{-15}$.
In every run the residual is at most $10^{-13}$, and the solution is symmetric to $2\cdot10^{-16}$.

**Results.** These are the gap $x_1$ between the heavy atom and the nearest light atom, with $M=1$. The extrapolated value fits $x_1(N)=g+CN^{-\gamma}$ through
$N=128,256,512$.

| $\beta$ | $W_0$ | $x_1(8)$ | $x_1(64)$ | $x_1(512)$ | fitted $\gamma$ | $1/(1+\beta/2)$ | extrapolated $g$ |
|---|---|---|---|---|---|---|---|
| 0.3 | 1.0 | 0.26918 | 0.23411 | 0.22846 | 0.871 | 0.870 | 0.2274 |
| 0.3 | 0.2 | 0.13441 | 0.08449 | 0.07683 | 0.877 | 0.870 | 0.0754 |
| 0.5 | 1.0 | 0.26119 | 0.22058 | 0.21309 | 0.803 | 0.800 | 0.2113 |
| 0.5 | 0.2 | 0.13369 | 0.08078 | 0.07169 | 0.811 | 0.800 | 0.0696 |
| 0.8 | 1.0 | 0.24934 | 0.19965 | 0.18871 | 0.715 | 0.714 | 0.1855 |
| 0.8 | 0.2 | 0.13254 | 0.07495 | 0.06349 | 0.728 | 0.714 | 0.0603 |

For $\beta=0.5$, $M=1$, the extrapolated gap $g$ divided by $W_0$ is $0.279,\ 0.348,\ 0.379,\ 0.397,\ 0.406,\ 0.403$ for $W_0=0.5,\ 0.2,\ 0.1,\ 0.05,\ 0.02,\ 0.01$. So
$g\approx0.40\,W_0$ as $W_0\to0$, while the light atoms are spaced at about $1/N$.

**Reading.**
* The light atoms do not approach the heavy atom as $N\to\infty$. They converge, in these runs, to a slab with an edge at distance $g>0$ from the heavy atom.
  The limit configuration "atom, gap, slab, gap" has the heavy atom at the endpoint of two gaps, as Theorem T requires, and not in the interior of the
  support.
* Two observations agree with a slab density vanishing like $(x-g)^{\beta/2}$ at the slab edge, which is the behaviour at a gap endpoint that is not an atom
  in the half-line and finite-gap theorems:
  * $x_1(N)-g$ decays like $N^{-1/(1+\beta/2)}$;
  * the second spacing $x_2-x_1$ decays with exponents $0.873$, $0.806$, $0.727$ (for $W_0=1$), against $1/(1+\beta/2)=0.870$, $0.800$, $0.714$.
* The gap is linear in the weight of the atom. A crude balance gives $g\approx(1-\beta)2^{\beta-1}W_0/\rho\approx0.35\,W_0$ for $\beta=0.5$ and local density
  $\rho\approx1$: the push $W_0g^{-\beta}$ of the atom against the pull $(2g)^{1-\beta}/(1-\beta)$ of the missing mass of the gap. So any atom of positive weight
  clears a neighbourhood of size comparable to its weight divided by the local density. This is the behaviour predicted by Proposition TH and the chain
  heuristic.
* Caveat: this is one symmetric periodic family with a single heavy atom. A counterexample to (AC-atom) would need atoms at all scales (§5.1), which these
  runs do not explore. Hierarchical configurations were not attempted.

---

## 7. Novelty and relation to known work

* **Displacement convexity** is due to McCann (Adv. Math. 128 (1997) 153–179). That critical points of displacement convex functionals are minimizers is
  standard in optimal transport (for instance in the monograph of Ambrosio, Gigli and Savaré on gradient flows). In one dimension, monotone
  rearrangement preserves order, so only convexity of the pair potential on $(0,\infty)$ is needed.
* **Discrete periodic analogue.** For periodic discrete measures, convexity in the positions of the atoms (equal weights: Ventevogel 1978,
  Sandier–Serfaty 2015, Prop. 2.3; arbitrary positive weights: the hostile audit of the first pass, `audit_hostile.md`) gives uniqueness of the balanced
  configuration. That audit also lists recent work on one-dimensional periodic Riesz gases with potential $-|x|^a$, $0<a<1$, including an unrefereed 2026
  preprint. Theorem MP is the continuous, localized version of this argument: arbitrary measures on an interval, with the exterior mass acting through
  a concave potential. Its use to prove absolute continuity (Theorem AC0) appears to be new. The numerics of §6 use the discrete periodic convexity
  directly.
* **Frostman-type inequalities** for minimizers with external fields are classical (Frostman 1935; Saff–Totik 1997, Ch. I). The kernel $-|x-y|^{1-\beta}$ is
  conditionally positive definite, so $\Phi$ is also convex under linear interpolation. But the linear first-order condition is the Frostman inequality
  itself, which is what has to be proved. The reflectionless identity $W_\nu=c$ $\nu$-a.e. is a first-order condition for transport, not for linear
  interpolation. Displacement convexity is what converts it into minimality.
* **New here, as far as we can tell:**
  * reading $k$-reflectionlessness under (H1) as criticality for transport;
  * Theorem MP, Theorem AC0, Theorem S, Lemma 3.1, and Propositions TH, FAT and E;
  * the unconditional Corollary W′;
  * the removal of absolute continuity from Theorems V, X, Z(i), AH(a) and Corollary Y, under "no interior atoms".

  No literature search was done in this pass beyond the references of the paper; "new" is relative to the paper and to the earlier passes in this
  directory.
* **Known results, credited as such:**
  * `lem:weyl` (Lemma P) is the fractional Weyl lemma (Bogdan–Byczkowski, Fall–Weth, Fall).
  * Theorem U is known in substance (Martin representation for functions, Bogdan–Kulczycki–Kwaśnicki, together with `lem:weyl` and `lem:edge`), as the
    hostile audit of the fourth pass noted.
  * The window-averaging device in Proposition TH is the one in the proof of Theorem T, which the paper attributes to the blind reconstruction of
    the fourth pass.

---

## 8. Ledger

| Item | Statement (short) | Status |
|---|---|---|
| Theorem MP | atom-free $I$, $\nu(I)>0$: $V=\max_{\bar I}V$ at $\nu$-a.e. point of $I$; $\nu_I$ minimizes $\Phi$ | [proved] §2 |
| MP Rem. (ii) | the minimizer is unique | [proved] §2 |
| Theorem AC0 | Lemma AC on every open $J\subset\operatorname{supp}\nu$ without atoms; $\rho>0$ continuous | [proved] §3 |
| Lemma 3.1 | $V(t)-V(p)\sim\frac w{1-\beta}\lvert t-p\rvert^{1-\beta}$ at an atom | [proved] §3 |
| Theorem S (a)–(d) | structure: a.c. off $\bar A$; singular continuous part on $\bar A$; interior atoms are two-sided limits of atoms; AC on $J$ iff $J\cap A=\emptyset$ | [proved] §3 |
| Lemma AC, finitely many atoms | holds on every $J\subset\operatorname{supp}\nu$ if $\bar A$ is countable (e.g. one atom, $k$ atoms) | [proved] Thm S |
| Corollary W′ | non-atomic + (H1): $c\,m_1$ or $c(t-p)_\pm^{\beta/2}$; no AC hypothesis | [proved] §4 |
| Corollary FS | `prob:full` under (H1) if $\bar A$ is countable | [proved] §4 |
| Theorem HL′′ | $\operatorname{supp}=[0,\infty)$, no atom in $(0,\infty)$: $b\,t_+^{\beta/2}$ | [proved] §4 |
| Theorem G′ | Theorems X, AH(a), Z(i), Corollary Y with "no interior atom" in place of AC | [proved] §4 |
| Corollary T′ | $W_\nu(b-)=c$ at a non-atom gap endpoint $b$ with an atom-free one-sided neighbourhood (partial answer to `rem:T`(b)) | [proved] §4 |
| Proposition TH | one-sided mass at an atom is $o(m(2s))$, hence $O(s^a)$ for all $a$ | [proved] §5.1 |
| Corollary AC1 | Lemma AC on $J\subset\operatorname{supp}\nu$ if the punctured mass at every point of $J$ is $\ge s^a$ along some $s\to0$ (finite lower local dimension) | [proved] §5.1 |
| Proposition FAT | near an interior atom, $\{W_\nu\ne c\}$ is Lebesgue-positive, $\nu$-null, inside $\bar A$ | [proved] §5.1 |
| Proposition E | interior atoms are not endpoints of components of $\mathbb R\setminus\bar A$ | [proved] §5.1 |
| Monotone minimality | every reflectionless $\nu$ with (H1) minimizes $\Phi$ among monotone rearrangements | [proved] §5.3 |
| (AC-atom) | no atom in $\operatorname{int}\operatorname{supp}\nu$ $\Leftrightarrow$ Lemma AC | **open** (missing lemma) |
| (AC-atom⁺) | atoms isolated in the support $\Leftrightarrow$ polynomial lower bound at atoms | open |
| Chain heuristic | one-sided chains cannot accumulate at an atom | heuristic only (no claim) §5.2 |
| Gap persistence | periodic heavy atom + $N$ light atoms: gap does not close | [numerical] §6 |
| Full Lemma AC | for all $\nu$ with (H1) | [failed] (reduced to (AC-atom)) |
