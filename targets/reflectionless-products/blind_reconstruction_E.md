# Blind reconstruction E — reflectionless-products (N060), fifth pass, **level 1**

Role: blind reconstructor (fifth pass). Input: `blind_statements_E.md` (R1–R5, level 1). Not read: `constructor_E.md`, `code_E/`,
`audit_hostile_E.md`, any fifth-pass audit. Read: `ROLES.md`, `NOTE.md`, `AUDIT.md` up to "Coordinator's verdict, fourth pass",
`paper/reflectionless-products/main.tex` (version 4; only its numbered, verified results are used), and in `constructor_D.md` only the
statement of the missing Lemma AC (§6.2). Code: `code_blind_E/` (evidence only; no proof step uses it).

## Summary

| item | verdict | remark |
|---|---|---|
| R1 maximum principle | **proved** | in a stronger form: $V(y)=\max_{\bar I}V$ for **every** $y\in\operatorname{supp}\nu\cap I$; the no-atom hypothesis is necessary |
| R2 Lemma AC on atom-free intervals | **proved** | from R1 + Lemma `lem:derivative`(b) + Lemma `lem:weyl` |
| R3 structure (a)–(d) | **proved** | (c) strengthened: near an atom in $\operatorname{int}\operatorname{supp}\nu$, $\bar A$ has **positive Lebesgue measure** |
| R4 (i)–(iii) | **proved** | (ii) holds under the weaker hypothesis $m_1(\bar A)=0$ |
| R5 polynomial lower mass bound | **not reconstructed** | R5 is equivalent to "the hypothesis excludes atoms in $J$"; proved if $J$ has no atom or $m_1(\bar A\cap J)=0$ (both without the mass bound); the atom case is open to me |

No extra hypothesis is needed for R1–R4. No statement was found false.

Mechanism of R1 (the only new idea needed): on an atom-free interval, the localized interaction energy with pair potential
$-|t-\tau|^{1-\beta}$ is convex along **monotone rearrangement** (displacement interpolation of quantile functions), because $r\mapsto-r^{1-\beta}$
is convex on $[0,\infty)$ and the pair distance $X(u)-X(v)$ of two nondecreasing quantile functions never changes sign. The reflectionless
condition $W_\nu=c$ $\nu$-a.e. says exactly that $\nu|_I$ is stationary along such rearrangements, so it is a **minimizer**. Minimality,
tested by **linear** perturbations (moving a small mass to an arbitrary point), gives the Frostman-type maximum principle. Atoms break the
first convexity: splitting an atom lowers the energy at infinite rate, and indeed $V$ has a strict local minimum at every atom.

---------------------------------------------------------------------------------------------------------------

## 0. Conventions and the results of the paper that are used

$\beta\in(0,1)$, $\sigma=\beta/2$, $k(t)=\operatorname{sign}(t)|t|^{-\beta}$, $k(0)=0$; $\nu\ge0$ Radon on $\mathbb R$ with restricted growth
$\int(1+|t|)^{-1-\beta}d\nu<\infty$; (H1): $\iint_{I\times I}|k(t-\tau)|\,d\nu\,d\nu<\infty$ for bounded intervals $I$. $W_\nu$ is eq:field,
$W_\nu(t)=\int[k(t-\tau)-k(-\tau)\mathbf 1_{|\tau|>1}]d\nu(\tau)$ at admissible $t$ ($\int_{|\tau-t|<1}|k(t-\tau)|d\nu(\tau)<\infty$). $A$ = set of atoms, $|E|$ = Lebesgue
measure, $L$ = the operator of Lemma `lem:derivative`. Results of the paper (version 4) used, each within its stated hypotheses:

* **[PW] Lemma `lem:pointwise`** (restricted growth + (H1)): $\nu$-a.e. point is admissible; $\nu$ is $k$-reflectionless iff $W_\nu=c$ $\nu$-a.e.
* **[DER] Lemma `lem:derivative`(b)** (restricted growth only): Lebesgue-a.e. point is admissible, $W_\nu\in L^1_{\rm loc}(m_1)$, $\int W_\nu\varphi'dt=-\int L\varphi\,d\nu$
  for $\varphi\in C_c^\infty$. Hence (paper, §`sec:gaps`, first paragraph) $\nu$ is $\sigma$-harmonic on an open set $O$ iff $W_\nu$ is a.e. constant on each component of $O$.
* **[WEYL] Lemma `lem:weyl`**: if $\nu$ is $\sigma$-harmonic on an open interval $O$, then $\nu|_O=\rho\,dt$, $\rho\ge0$ continuous, and
  $\rho(x)=\int_{\mathbb R\setminus\bar I}P_I(x,y)d\nu(y)$ for bounded open $I$, $\bar I\subset O$, $x\in I$; here $P_I(x,y)>0$ for $y\notin\bar I$.
* **[EDGE] Lemma `lem:edge`**: $\sigma$-harmonic on $(p,p+\ell)$ or on $(p-\ell,p)$ $\Rightarrow$ $\nu(\{p\})=0$.
* **[GAP] Lemma `lem:gap`**: on a component $(a,b)$ of $\mathbb R\setminus\operatorname{supp}\nu$, $W_\nu$ is $C^1$ with $W_\nu'<0$.
* **[T] Theorem T(iii)** ((H1), reflectionless, $\nu\ne0$): a bounded component of $\mathbb R\setminus\operatorname{supp}\nu$ has an atom at an endpoint.
* **[F] Theorem F**, **[M] Proposition M**, **[V] Theorem V**, **[W] Corollary W**, and the invariance of $k$-reflectionlessness and (H1) under translations,
  dilations and $t\mapsto-t$ (Remark `rem:dilation`, Remark `rem:K`(a)).

Two elementary inequalities, for $a,h\in\mathbb R$, $a\neq0$:
$$\text{(E1)}\quad\bigl||a+h|^{1-\beta}-|a|^{1-\beta}\bigr|\le 2^\beta|h|\,|a|^{-\beta};\qquad
\text{(E2)}\quad r\mapsto -r^{1-\beta}\ \text{is convex on }[0,\infty).$$
(E1): if $|a|\ge2|h|$, the mean value theorem gives $(1-\beta)|h|\,(|a|/2)^{-\beta}$; if $|a|<2|h|$, subadditivity of $r^{1-\beta}$ gives
$|h|^{1-\beta}=|h|\,|h|^{-\beta}\le2^\beta|h|\,|a|^{-\beta}$. (E2): the second derivative is $\beta(1-\beta)r^{-1-\beta}>0$ on $(0,\infty)$, and the function is continuous at $0$.

---------------------------------------------------------------------------------------------------------------

## 1. R1 — maximum principle on atom-free intervals: **proved** (stronger form)

**Theorem R1.** Let $\nu$ be $k$-reflectionless with (H1), $c$ the $\nu$-a.e. value of $W_\nu$, $I=(a_I,b_I)$ a bounded open interval with
$m:=\nu(I)>0$ and $\nu|_I$ non-atomic, $x_0\in I$, $V(x)=\int_{x_0}^x(W_\nu-c)\,dt$. Then $V(y)=\max_{\bar I}V$ for **every** $y\in\operatorname{supp}\nu\cap I$;
in particular for $\nu$-a.e. $y\in I$.

($V$ is well defined and continuous on $\mathbb R$ by [DER].) Notation: $\mu_0=\nu|_I$, $|I|=b_I-a_I$, $d_0=\operatorname{dist}(x_0,\mathbb R\setminus I)>0$,
$R_0=2(|a_I|+|b_I|)+4$, $I'=(a_I-1,b_I+1)$.

**Step 1 (outer potential).** For $\tau\notin I$ and $t\in\bar I$ put
$h_\tau(t)=|t-\tau|^{1-\beta}-|x_0-\tau|^{1-\beta}-(1-\beta)(t-x_0)\,k(x_0-\tau)$ and $U_{\rm out}(t)=\frac1{1-\beta}\int_{\mathbb R\setminus I}h_\tau(t)\,d\nu(\tau)$.

* *Bounds.* If $|\tau|\ge R_0$: Taylor's formula at $x_0$ gives $|h_\tau(t)|\le\frac12|I|^2(1-\beta)\beta\,(|\tau|/2)^{-1-\beta}$ (every $\xi\in\bar I$ has
  $|\xi-\tau|\ge|\tau|/2$). If $|\tau|<R_0$, $\tau\notin I$: $|h_\tau(t)|\le 2(2R_0)^{1-\beta}+(1-\beta)|I|d_0^{-\beta}$. By local finiteness and restricted
  growth, $\int\sup_{t\in\bar I}|h_\tau(t)|\,d\nu(\tau)<\infty$. Hence $U_{\rm out}$ is finite, bounded and (dominated convergence) **continuous on $\bar I$**.
* *Concavity.* For $\tau\le a_I$ the interval $\bar I$ lies in $[\tau,\infty)$, and for $\tau\ge b_I$ in $(-\infty,\tau]$; on each, $t\mapsto|t-\tau|^{1-\beta}$ is concave,
  and the other two terms of $h_\tau$ are affine in $t$. Integrating the pointwise concavity inequality, **$U_{\rm out}$ is concave on $\bar I$**.
* *Derivative.* On $[a_I+\eta,b_I-\eta]$ ($\eta>0$) we have $|\partial_th_\tau|/(1-\beta)=|k(t-\tau)-k(x_0-\tau)|\le\eta^{-\beta}+d_0^{-\beta}$, and $\le\beta|I|2^{1+\beta}|\tau|^{-1-\beta}$
  for $|\tau|\ge R_0$. So $U_{\rm out}\in C^1(I)$ with $U_{\rm out}'(t)=\int_{\mathbb R\setminus I}[k(t-\tau)-k(x_0-\tau)]\,d\nu(\tau)$.
* *Integrability.* For $t\in I$ split $\tau\notin I$ into $\{|\tau-t|<1\}$ (there $\tau\in I'$, $|\tau|<R_0$, and the integrand is $\le|t-\tau|^{-\beta}+d_0^{-\beta}$),
  $\{|\tau-t|\ge1,\ |\tau|<R_0\}$ (integrand $\le1+d_0^{-\beta}$) and $\{|\tau|\ge R_0\}$ (integrand $\le\beta|I|2^{1+\beta}|\tau|^{-1-\beta}$). So
  $|U'_{\rm out}(t)|\le\int_{I'\setminus I}|t-\tau|^{-\beta}d\nu(\tau)+C_1$, $C_1=(1+d_0^{-\beta})\nu([-R_0,R_0])+\beta|I|2^{1+\beta}\int_{|\tau|\ge R_0}|\tau|^{-1-\beta}d\nu$.
  Therefore $\int_I|U'_{\rm out}|\,d\nu\le\iint_{I'\times I'}|k(t-\tau)|\,d\nu\,d\nu+C_1m<\infty$ **by (H1)**.

**Step 2 (inner potential).** $U_{\rm in}(t)=\frac1{1-\beta}\int_I|t-\tau|^{1-\beta}d\nu(\tau)$ is continuous on $\mathbb R$. With $W_{\rm in}(t)=\int_Ik(t-\tau)d\nu(\tau)$
(absolutely convergent at every admissible $t$, and for a.e. $t$), Fubini's theorem — justified by $\int_I\int_{t_1}^{t_2}|t-\tau|^{-\beta}dt\,d\nu(\tau)<\infty$ —
gives $U_{\rm in}(t_2)-U_{\rm in}(t_1)=\int_{t_1}^{t_2}W_{\rm in}\,dt$: $U_{\rm in}$ is absolutely continuous with $U_{\rm in}'=W_{\rm in}$ a.e.
(By (E1) and dominated convergence, $U_{\rm in}$ is even differentiable at every admissible non-atom $t$, with derivative $W_{\rm in}(t)$; not needed below.)

**Step 3 (identification with $V$).** At every admissible $t\in I$ all integrals below converge absolutely, and splitting eq:field gives
$$W_\nu(t)=W_{\rm in}(t)+U'_{\rm out}(t)+C_I,\qquad C_I=\int_{\mathbb R\setminus I}\bigl[k(x_0-\tau)-k(-\tau)\mathbf 1_{|\tau|>1}\bigr]d\nu(\tau)-\int_Ik(-\tau)\mathbf 1_{|\tau|>1}d\nu(\tau),$$
where $C_I$ is finite ($|x_0-\tau|\ge d_0$ for $\tau\notin I$; $|k(x_0-\tau)-k(-\tau)|\le\beta|x_0|(|\tau|/2)^{-1-\beta}$ for large $|\tau|$; $|k(-\tau)|\le1$ on $|\tau|>1$).
Put $c'=c-C_I$ and $V_*(t)=U_{\rm in}(t)+U_{\rm out}(t)-c't$ on $\bar I$. Then $V_*'=W_\nu-c$ a.e. on $I$, and $W_{\rm in}+U'_{\rm out}-c'=W_\nu-c$ at **every**
admissible point of $I$. Since $W_\nu-c$ and $W_{\rm in}$ are in $L^1(I)$, so is $U'_{\rm out}$, and $V_*(x)-V_*(x_0)=V(x)$ for $x\in I$, hence for $x\in\bar I$ by continuity.
So it suffices to prove the theorem for $V_*$.

**Step 4 (energy).** Let $\mathcal M$ be the set of positive Borel measures of total mass $m$ on $\bar I$, and for $\mu\in\mathcal M$
$$E(\mu)=-\frac1{1-\beta}\iint|t-\tau|^{1-\beta}d\mu(t)\,d\mu(\tau)-2\int U_{\rm out}\,d\mu+2c'\int t\,d\mu(t).$$
All integrands are bounded on $\bar I$, so $E$ is finite. For a finite signed measure $\eta$ on $\bar I$ with $\mu_0+\eta\in\mathcal M$, expanding the quadratic form,
$$E(\mu_0+\eta)=E(\mu_0)-2\int V_*\,d\eta+Q(\eta),\qquad Q(\eta)=-\frac1{1-\beta}\iint|t-\tau|^{1-\beta}d\eta\,d\eta,\qquad|Q(\eta)|\le\frac{|I|^{1-\beta}}{1-\beta}\|\eta\|^2,\tag{1.1}$$
where $\|\eta\|$ is the total variation (the cross term is $-\frac2{1-\beta}\int\bigl(\int|t-\tau|^{1-\beta}d\mu_0(\tau)\bigr)d\eta(t)=-2\int U_{\rm in}d\eta$).

**Step 5 (displacement convexity and stationarity $\Rightarrow$ minimality).** *Claim: $E(\mu_1)\ge E(\mu_0)$ for every $\mu_1\in\mathcal M$.*
For $\mu\in\mathcal M$ let $X_\mu(u)=\inf\{t:\mu([a_I,t])\ge u\}$, $u\in(0,m)$: nondecreasing, $\bar I$-valued, and $(X_\mu)_\#(du|_{(0,m)})=\mu$. Put
$X_0=X_{\mu_0}$, $X_1=X_{\mu_1}$, $g=X_1-X_0$ ($|g|\le|I|$), $X_\theta=X_0+\theta g$ ($\theta\in[0,1]$, values in $\bar I$), and
$$f(\theta)=-\frac1{1-\beta}\iint_{(0,m)^2}|X_\theta(u)-X_\theta(v)|^{1-\beta}du\,dv-2\int_0^mU_{\rm out}(X_\theta(u))\,du+2c'\int_0^mX_\theta(u)\,du .$$
By change of variables, $f(0)=E(\mu_0)$ and $f(1)=E(\mu_1)$.

* *$X_0$ is strictly increasing*: if $X_0(u_1)=X_0(u_2)=t^*$ with $u_1<u_2$, then $\mu_0(\{t^*\})\ge u_2-u_1>0$; but $\mu_0$ has no atom.
* *$f$ is convex.* For $u>v$, $r_\theta:=X_\theta(u)-X_\theta(v)=(1-\theta)r_0+\theta r_1$ with $r_0>0$, $r_1\ge0$, so $r_\theta\ge0$ on $[0,1]$, and
  $\theta\mapsto-r_\theta^{1-\beta}$ is convex by (E2) (symmetrically for $u<v$). $\theta\mapsto-U_{\rm out}(X_\theta(u))$ is convex because $-U_{\rm out}$ is convex on $\bar I$ (Step 1)
  and $X_\theta(u)$ is affine in $\theta$. The last term is affine. All integrands are bounded, so $f$ is a finite convex function.
* *Right derivative at $0$.* For each integrand the difference quotient $q(\theta)=(\phi(\theta)-\phi(0))/\theta$ is nondecreasing in $\theta$ (convexity), bounded
  above by $q(1)$, which is bounded, and decreases as $\theta\downarrow0$ to $\phi'(0+)$. By monotone convergence (applied to $q(1)-q(\theta)\uparrow q(1)-\phi'(0+)$),
  $\int q(\theta)\to\int\phi'(0+)$ whenever the latter is absolutely integrable. The limits are:
  (i) pair term, $u\ne v$: $\phi'_{u,v}(0+)=-k(X_0(u)-X_0(v))\,(g(u)-g(v))$, with $|\phi'_{u,v}(0+)|\le2|I|\,|X_0(u)-X_0(v)|^{-\beta}$ and
  $\iint_{(0,m)^2}|X_0(u)-X_0(v)|^{-\beta}du\,dv=\iint_{I\times I}|k(t-\tau)|d\nu\,d\nu<\infty$ **by (H1)** (the diagonal is $\mu_0\times\mu_0$-null);
  (ii) outer term: $X_0(u)\in I$ for a.e. $u$ (because $\mu_0(\bar I\setminus I)=0$), where $U_{\rm out}$ is differentiable, so $\phi'_u(0+)=-2U'_{\rm out}(X_0(u))g(u)$, with
  $\int_0^m|U'_{\rm out}(X_0(u))|du=\int_I|U'_{\rm out}|d\nu<\infty$ (Step 1, **(H1)**); (iii) linear term: $2c'\int g$.
  Using Fubini (allowed by (i)) and the antisymmetry of $k$, $\iint k(X_0(u)-X_0(v))(g(u)-g(v))\,du\,dv=2\int_0^mg(u)\,W_{\rm in}(X_0(u))\,du$, since
  $\int_0^mk(X_0(u)-X_0(v))dv=\int_Ik(X_0(u)-\tau)d\nu(\tau)$. Altogether
  $$f'(0+)=-2\int_0^mg(u)\bigl[W_{\rm in}+U'_{\rm out}-c'\bigr](X_0(u))\,du=-2\int_0^mg(u)\bigl[W_\nu(X_0(u))-c\bigr]du=0,$$
  because, by [PW], the set $N$ of points of $I$ that are not admissible or where $W_\nu\neq c$ is $\nu$-null, and $|\{u:X_0(u)\in N\}|=\mu_0(N)=0$ (Step 3 gives the middle equality off this set).
* Convexity gives $f(1)-f(0)\ge(f(\theta)-f(0))/\theta\to f'(0+)=0$. So $E(\mu_1)\ge E(\mu_0)$.

**Step 6 (linear perturbation $\Rightarrow$ maximum principle).** Let $y\in\operatorname{supp}\nu\cap I$ and $z\in\bar I$. For $r>0$ with $B_r=(y-r,y+r)\subset I$ put
$\varepsilon_r=\nu(B_r)>0$ and $\mu_1=\mu_0-\nu|_{B_r}+\varepsilon_r\delta_z\in\mathcal M$, $\eta=\mu_1-\mu_0$, $\|\eta\|\le2\varepsilon_r$. By Step 5 and (1.1),
$$0\le E(\mu_1)-E(\mu_0)=-2\Bigl[\varepsilon_rV_*(z)-\int_{B_r}V_*\,d\nu\Bigr]+Q(\eta)\ \Longrightarrow\ V_*(z)\le\sup_{B_r}V_*+\frac{2|I|^{1-\beta}}{1-\beta}\,\varepsilon_r .$$
As $r\downarrow0$, $\sup_{B_r}V_*\to V_*(y)$ (continuity) and $\varepsilon_r\to\nu(\{y\})=0$. Hence $V_*(z)\le V_*(y)$ for all $z\in\bar I$, i.e. $V(y)=\max_{\bar I}V$. $\blacksquare$

**Remarks on R1.**
1. *Where the hypotheses enter.* (H1): in [PW], in (i) (finite first variation of the self-energy) and in Step 1 (integrability of $U'_{\rm out}$ against $\nu|_I$).
   No atom in $I$: strict monotonicity of $X_0$ (otherwise $\phi'_{u,v}(0+)=-\infty$ on the flat part of $X_0$: splitting an atom lowers $E$ at infinite rate), and $\varepsilon_r\to0$.
   Atoms of $\nu$ at $a_I$ or $b_I$ are allowed (they sit in $\nu|_{\mathbb R\setminus I}$; $U_{\rm out}$ stays concave and continuous on $\bar I$).
2. *The no-atom hypothesis is necessary.* If $p\in I$ is an atom of mass $w$, then $p$ is admissible by (H1) ($w\int_{I'}|k(p-\tau)|d\nu\le$ the (H1) integral), and
   by (E1) and dominated convergence the potential of $\nu-w\delta_p$ is differentiable at $p$; so $V(t)-V(p)=\frac w{1-\beta}|t-p|^{1-\beta}+O(|t-p|)$: $V$ has a
   **strict local minimum** at $p$, and $V(p)<\max_{\bar I}V$ on the $\nu$-positive set $\{p\}$. Numerically (evidence, `code_blind_E/check_thmJ_V.py`, output `.out`):
   for $\nu^{(2-\beta)/(2\beta)}$ of Theorem J, $W-c$ is $<0$ just left of the atom $-1$, $>0$ on $(-1,0)$, and $\approx0$ ($|\cdot|\le3\cdot10^{-5}$, quadrature error) on $[0,\infty)$,
   for $\beta=0.3,0.5,0.8$: $V$ has a local minimum at the atom and is maximal on the support of any atom-free window, as R1 predicts.
3. *R1 re-proves the gap part of R3(a) without Theorem T.* If $(a,b)$ is a gap with $a,b\in I$ ($I$ atom-free), then $V(a)=V(b)=\max_{\bar I}V$, while $V$ is
   strictly concave on $[a,b]$ ($V''=W_\nu'<0$ by [GAP]); then $V>\max_{\bar I}V$ on $(a,b)$, absurd.
4. *Credit.* Step 5 is displacement convexity in the sense of R. J. McCann (A convexity principle for interacting gases, Adv. Math. 128 (1997)), in one
   dimension, for an interaction potential convex on the half-line; Step 6 is the Frostman characterization of energy minimizers. The combination with the
   pointwise criterion is, as far as I can tell, the new point (literature check not done in this pass).

---------------------------------------------------------------------------------------------------------------

## 2. R2 — Lemma AC on atom-free intervals inside the support: **proved**

**Theorem R2.** Let $\nu$ be $k$-reflectionless with (H1), and $J\subset\operatorname{supp}\nu$ a nonempty open interval (bounded or not) with $J\cap A=\emptyset$.
Then $W_\nu=c$ Lebesgue-a.e. on $J$, $\nu$ is $\sigma$-harmonic on $J$, and $\nu|_J=\rho\,dt$ with $\rho$ continuous and $\rho>0$ on $J$.

*Proof.* Let $J'\subset J$ be a bounded open interval. Since $J'$ is a nonempty open subset of $\operatorname{supp}\nu$, $\nu(J')>0$, and $\nu|_{J'}$ has no atom.
By R1 (strong form), $V=\max_{\overline{J'}}V$ at every point of $\operatorname{supp}\nu\cap J'=J'$, so $V$ is constant on $J'$ and $W_\nu-c=V'=0$ a.e. on $J'$.
Exhausting $J$ by countably many such $J'$: $W_\nu=c$ a.e. on $J$. For $\varphi\in C_c^\infty(J)$, [DER] gives $\int L\varphi\,d\nu=-\int W_\nu\varphi'dt=-c\int\varphi'dt=0$,
so $\nu$ is $\sigma$-harmonic on $J$, and [WEYL] gives $\nu|_J=\rho\,dt$ with $\rho\ge0$ continuous. *Positivity:* for $x\in J$ choose $r>0$ with
$\bar I\subset J$, $I=(x-r,x+r)$. Since $J$ is open and $\bar I\subset J$, $J\setminus\bar I$ contains a nonempty open interval, which has positive
$\nu$-measure because $J\subset\operatorname{supp}\nu$. As $P_I(x,\cdot)>0$ on $\mathbb R\setminus\bar I$, the Poisson formula of [WEYL] gives $\rho(x)>0$. $\blacksquare$

Consequently, by Lemma `lem:contfield`, $W_\nu$ is continuous on $J$ (locally bounded density), so in fact $W_\nu\equiv c$ **everywhere** on $J$.

---------------------------------------------------------------------------------------------------------------

## 3. R3 — structure: **proved** (with a strengthening of (c))

Throughout, $\nu\ne0$ is $k$-reflectionless with (H1).

**(a)** Let $O$ be a component of $\mathbb R\setminus\bar A$ (an open interval, possibly unbounded); $\nu|_O$ has no atom. Suppose $S:=\operatorname{supp}\nu\cap O\ne\emptyset$.
*$S$ is an interval.* If $x<z$ lie in $S$ and $y\in(x,z)\setminus\operatorname{supp}\nu$, the component $(a,b)$ of $\mathbb R\setminus\operatorname{supp}\nu$ containing $y$ satisfies
$x\le a<y<b\le z$, so $a,b\in\operatorname{supp}\nu\cap[x,z]\subset O$ are not atoms; this bounded gap contradicts [T] (or Remark 3 after R1, with an
atom-free $I\supset[a,b]$ inside $O$). So $S=\Lambda$ is an interval, relatively closed in $O$ because $\operatorname{supp}\nu$ is closed.
*$\Lambda$ is nondegenerate.* If $\Lambda=\{p\}$, then $\nu|_O$ is carried by $\{p\}$ and $\nu(\{p\})=0$, so $\nu(O)=0$, contradicting $p\in\operatorname{supp}\nu\cap O$ ($O$ is a neighbourhood of $p$).
*Density.* $\operatorname{int}\Lambda$ is a nonempty open interval contained in $\operatorname{supp}\nu$ without atoms; by R2, $\nu|_{\operatorname{int}\Lambda}=\rho\,dt$ with $\rho$ continuous
and positive. Finally $\nu(O\setminus\Lambda)=0$ ($O\setminus\Lambda$ is open and misses $\operatorname{supp}\nu$) and $\Lambda\setminus\operatorname{int}\Lambda$ consists of at most two
non-atoms, so $\nu|_O=\rho\mathbf 1_{\operatorname{int}\Lambda}dt$ is absolutely continuous. If $S=\emptyset$, $\nu|_O=0$. $\blacksquare$

**(b)** $\mathbb R\setminus\bar A$ is a countable union of components $O$, so by (a) $\nu|_{\mathbb R\setminus\bar A}\ll m_1$. Let $\nu=\nu_{ac}+\nu_{pp}+\nu_{sc}$ be the Lebesgue
decomposition ($\nu_{pp}=\sum_{a\in A}\nu(\{a\})\delta_a$). Restricting to $\mathbb R\setminus\bar A$ and using uniqueness of the decomposition of the absolutely continuous
measure $\nu|_{\mathbb R\setminus\bar A}$, we get $(\nu_{pp}+\nu_{sc})(\mathbb R\setminus\bar A)=0$; so $\nu_{sc}$ is carried by $\bar A$. If $\bar A$ is countable,
$\nu_{sc}(\bar A)=\sum_{x\in\bar A}\nu_{sc}(\{x\})=0$. $\blacksquare$

**(c)** Let $p\in A\cap\operatorname{int}\operatorname{supp}\nu$. If $p$ were not a limit of atoms from the right, there would be $\delta>0$ with $(p-\delta,p+\delta)\subset\operatorname{supp}\nu$ and
$(p,p+\delta)\cap A=\emptyset$; by R2, $\nu$ is $\sigma$-harmonic on $(p,p+\delta)$, and [EDGE] gives $\nu(\{p\})=0$, a contradiction. The left side is symmetric.
*No isolated points.* Let $P=\bar A\cap\operatorname{int}\operatorname{supp}\nu$ and $x\in P$. If $x\in A$, $x$ is a limit of atoms $a_n\ne x$; if $x\in\bar A\setminus A$, also. For large $n$,
$a_n\in\operatorname{int}\operatorname{supp}\nu$ (an open neighbourhood of $x$), so $a_n\in P\setminus\{x\}$: $x$ is not isolated in $P$.
*Uncountable.* $P$ is the intersection of a closed and an open subset of $\mathbb R$, hence a nonempty Polish (locally compact) space; if it were countable, it would be
a countable union of singletons, each closed with empty interior in $P$ (no isolated points), contradicting the Baire category theorem. $\blacksquare$

**(c$'$) Strengthening.** *If $p\in A\cap\operatorname{int}\operatorname{supp}\nu$, then $|\bar A\cap(p-\delta,p+\delta)|>0$ for every $\delta>0$.* Indeed, take $\delta$ so small that
$J:=(p-\delta,p+\delta)\subset\operatorname{supp}\nu$ and suppose $|\bar A\cap J|=0$. The open set $J\setminus\bar A$ is a countable union of open intervals contained in
$\operatorname{supp}\nu$ and free of atoms; by R2, $W_\nu=c$ a.e. on each, hence a.e. on $J$. By [DER] $\nu$ is $\sigma$-harmonic on $J$, and by [WEYL] $\nu|_J$ has a density,
so $\nu(\{p\})=0$: contradiction. (Larger $\delta$ only enlarges the set.) $\blacksquare$
More generally: *for every open interval $J\subset\operatorname{supp}\nu$, $W_\nu=c$ a.e. on $J\setminus\bar A$; if $|\bar A\cap J|=0$, then $J$ contains no atom.*

**(d)** Let $J\subset\operatorname{supp}\nu$ be an open interval. If $J\cap A=\emptyset$, R2 gives $W_\nu=c$ a.e. on $J$. Conversely, if $W_\nu$ is a.e. constant on $J$, then by [DER]
$\nu$ is $\sigma$-harmonic on $J$ and by [WEYL] $\nu|_J\ll m_1$, so $J\cap A=\emptyset$ (this direction needs neither (H1) nor $J\subset\operatorname{supp}\nu$). $\blacksquare$

---------------------------------------------------------------------------------------------------------------

## 4. R4 — consequences: **proved** ((ii) under a weaker hypothesis)

Let $\nu\ne0$ be $k$-reflectionless with (H1).

**(i) No atoms.** By [W] (first statement: non-atomic, (H1)), $\operatorname{supp}\nu$ is $\mathbb R$ or a closed half-line. (Directly: by R3(a) with $\bar A=\emptyset$, $\operatorname{supp}\nu$ is
a nondegenerate closed interval; a bounded one would make $\nu$ finite, and [F] would give an atom.) Its interior $J$ is an atom-free open interval contained in
$\operatorname{supp}\nu$, so by R2 $\nu|_J$ has a positive continuous density; since $\operatorname{supp}\nu\setminus J$ has at most one point, $m_1|_{\operatorname{supp}\nu}\ll\nu$. The second
statement of [W] gives $\nu=c\,m_1$, $c\,(t-p)_+^{\beta/2}dt$ or $c\,(p-t)_+^{\beta/2}dt$, $c>0$. (Equivalently: [M] when $\operatorname{supp}\nu=\mathbb R$, since $W_\nu=c$ a.e. on $\mathbb R$ by R2;
[V] after a translation, or after $t\mapsto-t$, for half-lines.) $\blacksquare$

**(ii) Full support.** Let $\operatorname{supp}\nu=\mathbb R$ and $\bar A$ countable. If $A\ne\emptyset$, any atom lies in $\operatorname{int}\operatorname{supp}\nu=\mathbb R$, and by R3(c) $\bar A$ is uncountable;
so $A=\emptyset$, and by (i) (the half-line cases have $\operatorname{supp}\nu\ne\mathbb R$) $\nu=c\,m_1$. $\blacksquare$
**(ii$'$) Weaker hypothesis.** The same holds if only $|\bar A|=0$: by R3(c$'$) with $J=\mathbb R$, $W_\nu=c$ a.e. on $\mathbb R\setminus\bar A$, hence a.e. on $\mathbb R$, and [M] gives
$\nu=c\,m_1$. So **a counterexample to Problem `prob:full` under (H1) must have atoms, and $\bar A$ must have positive Lebesgue measure in every neighbourhood of each atom**
(and its singular continuous part lives on $\bar A$, by R3(b)).

**(iii) Half-line.** Let $\operatorname{supp}\nu=[0,\infty)$ with no atom in $(0,\infty)$. By R2 on $J=(0,\infty)$, $m_1|_{(0,\infty)}\ll\nu$; also $\nu((-\infty,0))=0$. By [V],
$\nu=b\,t_+^{\beta/2}dt$ with $b>0$ (an atom at $0$ is excluded by [V] itself, through Theorem U and [EDGE]). $\blacksquare$
**(iii$'$)** The conclusion of (iii) also holds if only $|\bar A\cap(0,\infty)|=0$: by the general form of R3(c$'$) with $J=(0,\infty)$, $(0,\infty)$ then contains no atom,
and (iii) applies.

---------------------------------------------------------------------------------------------------------------

## 5. R5 — polynomial lower mass bound: **not reconstructed** (exact reduction given)

Statement: $J\subset\operatorname{supp}\nu$ open interval; at every $x\in J$ there are $a<\infty$ and $s_n\downarrow0$ with $\nu((x-s_n,x+s_n)\setminus\{x\})\ge s_n^a$.
Claim: $W_\nu=c$ a.e. on $J$ ($\nu$ $k$-reflectionless with (H1)).

**Reduction.**
* If $J\cap A=\emptyset$, the conclusion holds by R2, **without** the mass bound. So, read for atom-free $J$, R5 is a weaker form of R2.
* If $J\cap A\ne\emptyset$, the conclusion is **false** by R3(d) ([DER] + [WEYL]: an a.e. constant field on $J$ forces $\nu|_J\ll m_1$).
* Hence R5 is **equivalent** to the missing lemma
  **(MA)** *if $\nu$ is $k$-reflectionless with (H1), $J\subset\operatorname{supp}\nu$ is an open interval and the mass bound holds at every $x\in J$, then $J$ contains no atom.*
* (MA) holds, without the mass bound, whenever $|\bar A\cap J|=0$ (R3(c$'$)). So a counterexample to (MA) needs an atom $p\in J$ with $|\bar A\cap(p-\delta,p+\delta)|>0$
  for all $\delta$. In that case $P=\bar A\cap J$ is perfect (R3(c)); on each component of $J\setminus P$, $\nu$ has a positive continuous $\sigma$-harmonic density, $W_\nu\equiv c$ and
  $V$ is constant (R2); the endpoints of these components are non-atoms ([EDGE]); $V$ has a strict local minimum at every atom (Remark 2 after R1); and
  $\{W_\nu\neq c\}$ is, up to a null set, a subset of $P\cap\{\text{density of }\nu_{ac}=0\}$ of positive Lebesgue measure (on $\{\text{density}>0\}$, $W_\nu=c$ $\nu$-a.e. means a.e.).

**What I tried (none of it uses the mass bound to exclude an atom).**
1. *R1's method with atoms.* The quantile interpolation from $\nu|_I$ to $\mu_1$ splits an atom of $\nu|_I$ unless $\mu_1=T_\#\nu|_I$ with $T$ nondecreasing. Steps 4–5
   go through for such $\mu_1$ (each atom moves rigidly, so its self-term stays $0$), and give minimality only among monotone images. The comparison measure of Step 6
   moves mass across an atom and is not a monotone image, so the maximum principle is lost — consistently with the strict local minima of $V$ at atoms.
2. *Window averages* (the argument of Theorem T, with the atom $p$, of mass $w$, in place of the gap): on $(p,p+\varepsilon]$ the self-interaction cancels and the atom adds
   $w(t-p)^{-\beta}$, which gives $c\le w\cdot\mathrm{avg}_\nu(t-p)^{-\beta}+O(1)$; on $[p-\varepsilon,p)$ the mirror inequality. Both are consistent; no contradiction.
3. *Second differences at touching points* (a viscosity-type argument, where an "at every $x$" mass bound would enter). With
   $V(x+h)+V(x-h)-2V(x)=\frac{|h|^{1-\beta}}{1-\beta}\int\delta\bigl(\tfrac{x-\tau}h\bigr)d\nu(\tau)$, $\delta(s)=|s+1|^{1-\beta}+|s-1|^{1-\beta}-2|s|^{1-\beta}$ (positive near $0$,
   negative for $|s|\ge1$, $\sim-\beta(1-\beta)|s|^{-1-\beta}$; $\delta\ge c_1>0$ on $[-s_1,s_1]$ for some $s_1\in(0,1)$): at a local maximum $x$ of $V-\psi$ ($\psi$ smooth;
   never an atom) one gets only the doubling-type bound
   $\nu(B(x,s_1h))\lesssim\nu(\{s_1h\le|\tau-x|\le h\})+h^{1+\beta}\int_{|x-\tau|>h}|x-\tau|^{-1-\beta}d\nu+Ch^{1+\beta}$, compatible with any lower bound $s^a$; at a local
   minimum (where atoms sit) the inequality has the other sign and gives nothing.

**No counterexample either.** It would be a $k$-reflectionless measure with (H1), an atom in the interior of its support, $\bar A$ of positive Lebesgue measure near it
and the mass bound everywhere on $J$. I know none (in every example of the paper the atoms are isolated points of the support or the support has empty interior), and
constructing one is beyond this pass. **Verdict for R5: not reconstructed (neither proved nor refuted); smallest missing lemma: (MA).**

*Flag for the coordinator and the auditor.* Since the conclusion of R5 forces "no atom in $J$", any proof of R5 must contain a step that excludes atoms in $J$ under the
mass bound. That step proves more than R4(ii): it would answer Problem `prob:full` under (H1) for every $\nu$ satisfying the mass bound on $\mathbb R$, with no condition on $\bar A$.
It should be checked line by line, in particular how "$\nu$ with any atom at $x$ removed" is treated at an atom, where $V$ has a strict local minimum and is not differentiable.
If R5 is meant only for atom-free $J$, it is correct but contained in R2.

**The paper's missing statement.** Version 4 (after Problem `prob:full`) asks for $W_\nu$ a.e. constant on **every** open interval $J\subset\operatorname{supp}\nu$. By R2 and R3(d), this is
equivalent to
**(MA$_0$)** *no $k$-reflectionless measure with (H1) has an atom in the interior of its support,*
and (MA$_0$) would give a positive answer to Problem `prob:full` under (H1), by R2 and Proposition M. By R3(c), (c$'$), a counterexample to (MA$_0$) must have $\bar A$ perfect
near the atom and of positive Lebesgue measure in each of its neighbourhoods.

---------------------------------------------------------------------------------------------------------------

## 6. Numerics (evidence only)

`code_blind_E/check_thmJ_V.py` (mpmath, 30 digits, one thread, under 3 s; output `check_thmJ_V.out`). For $\nu=\delta_{-1}+c_\beta t_+^{\beta/2}\bigl(\frac1{1+t}+\frac{2-\beta}{2\beta}\bigr)dt$
(Theorem J), it computes $W_\nu(t)-W_\nu(1)=\int[k(t-\tau)-k(1-\tau)]d\nu(\tau)$, that is, $V'(t)$, for $\beta\in\{0.3,0.5,0.8\}$:
$|V'|\le3\cdot10^{-5}$ at $t=0.3,2,5$ (quadrature error of the slowly decaying tail; $10^{-9}$ for $\beta=0.5$); $V'>0$ at $t=-0.99,\dots,-0.01$; $V'<0$ at $t=-1.01,-1.1,-1.5$.
So $V$ increases across the gap up to the support, is constant on the support, and has a local minimum at the atom: the sign conventions of R1, and the necessity of
its no-atom hypothesis, are consistent with an exact example. No proof uses this.

---------------------------------------------------------------------------------------------------------------

## 7. Verdicts (level 1)

* **R1: proved**, in the stronger form "$V(y)=\max_{\bar I}V$ for every $y\in\operatorname{supp}\nu\cap I$". Extra hypotheses: none. The no-atom hypothesis is necessary (Remark 2).
* **R2: proved** (and $W_\nu\equiv c$ everywhere on $J$, by Lemma `lem:contfield`). Extra hypotheses: none.
* **R3: proved**: (a), (b), (c), (d) as stated; (c) strengthened to positive Lebesgue measure of $\bar A$ near every atom in $\operatorname{int}\operatorname{supp}\nu$ (R3(c$'$)).
* **R4: proved**: (i), (ii), (iii) as stated; (ii) also holds with "$\bar A$ countable" replaced by "$|\bar A|=0$" (R4(ii$'$)), and (iii) with "no atom in $(0,\infty)$"
  replaced by "$|\bar A\cap(0,\infty)|=0$" (R4(iii$'$), which in fact forces no atom in $(0,\infty)$).
* **R5: not reconstructed.** It is equivalent to (MA). I proved it when $J$ has no atom, and when $|\bar A\cap J|=0$, in both cases without the mass bound. For $J$ with an atom its
  conclusion is false, so the mass bound would have to exclude atoms, which I can neither prove nor refute.

Discrepancies with the statements: none for R1–R4. For R5, the statement silently entails the absence of atoms in $J$ (see the flag in §5). Comparison with the constructor's
written proofs is left to the coordinator: by the access rules I did not read them.
