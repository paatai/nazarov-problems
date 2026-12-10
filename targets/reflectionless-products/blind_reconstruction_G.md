# Blind reconstruction G — N060: statements R1–R6 without the energy condition (H1)

- **Role:** blind reconstructor, **level 1** (packet G).
- **Date:** 2026-12-10.
- **Task:** `blind_statements_G.md`, statements R1–R6, with the energy condition (H1) dropped.
- **Files read**, all in `/tmp/n060_blindG/` and nothing else:
  - `blind_statements_G.md`, `ROLES.md`, `NOTE.md` and `AUDIT_upto_pass6.md`, all in full;
  - `paper_v6_main.tex`, lines 1–776, 869–1300, 1541–1590, 1690–1940 and 2067–2446. Keyword searches may also have shown isolated lines elsewhere, but no other passage was read. Lines 777–868, 1301–1540, 1591–1689, 1941–2066 and 2447–end were not read.
- **Literature:** none consulted (no web access). The classical facts used are named in §1.3.
- **Owner directive:** constants are not tracked. $C$ denotes a finite constant whose value does not matter, and may change from line to line.

---

## 0. Verdicts

Setting for every row: $\nu\ne0$ is locally finite, has restricted growth, and is $k$-reflectionless. **(H1) is not assumed anywhere.**

| | Statement | Verdict | Extra hypotheses |
|---|---|---|---|
| R1 | every atom of $\nu$ is an isolated point of $S$ | **proved** (§4) | none |
| R2 | every bounded component of $\mathbb R\setminus S$ has an atom at one of its endpoints | **proved** (§5) | none |
| R3 | if $J\subset S$ is an open interval, then $J$ has no atom and $\nu\vert_J=\rho\,dt$ with $\rho$ continuous and positive on $J$ | **proved** (§6) | none |
| R4 | $S=\mathbb R\Rightarrow\nu=b\,m_1$ with $b>0$ | **proved** (§7) | none |
| R5 | $S=[0,\infty)\Rightarrow\nu=b\,t_+^{\beta/2}dt$ with $b>0$ | **proved** (§7) | none |
| R6 | $\iint_{K\times K}\vert k(t-\tau)\vert\,d\nu\,d\nu<\infty$ for every compact $K\subset\mathbb R\setminus A'$ | **proved** (§8) | none |

The proofs depend on each other in this order:
- the weak identity (§2) gives the window identities (§3);
- the window identities give R1 and the endpoint lemma, Lemma 5.1 (§5);
- the endpoint lemma gives R2;
- R1 and the window identities give R3 (§6);
- R3 and the endpoint lemma give R4 and R5 (§7);
- R1, R2, R3 and the endpoint lemma give R6 (§8).

**How the pointwise criterion is replaced.** Under (H1), the paper uses `lem:pointwise` (reflectionless $\iff W_\nu=c$ $\nu$-a.e.). Here it is replaced by two steps:
- **The weak identity** (Lemma 2.1), which holds for every $g\in\mathrm{Lip}_0$ and not only for mean-zero $g$:
  $$\tfrac12\iint_{\Omega_R^2}k(t-\tau)[g(\tau)-g(t)]\,d\nu\,d\nu=\int g\,(F_R-c)\,d\nu.$$
- **Window identities** (Proposition 3.5), obtained from the weak identity by trapezoidal approximation of $v\mathbf 1_I$. An interval $I$ qualifies if each of its endpoints is either a point of finite upper density of $\nu$ (a Lebesgue-typical point) or is screened from outside by a $\nu$-null interval. For every Lipschitz $v$:
  $$\tfrac12\iint_{I\times I}k(t-\tau)[v(\tau)-v(t)]\,d\nu\,d\nu=\int_Iv\,(W^e_I-c-C_I)\,d\nu.$$

The self-interaction of the window cancels identically, because everything is derived from the antisymmetrized form. The boundary errors of the approximation vanish because the endpoints are good or screened. No Fubini argument on $I\times I$ is ever needed.

Three arguments are then rerun on top of these identities:
- **R1** is the paper's averaging argument (Theorem IP), run on windows with good endpoints.
- **The endpoint lemma** is Theorem T(i)–(ii), run on a screened window $[b,r)$. It also shows that a non-atomic screened endpoint is admissible, which excludes the boundary layer $t^{\sigma-1}$.
- **R3** is a displacement-convexity maximum principle in which only Lipschitz monotone competitors are used, so that the first variation is absolutely convergent and equals zero by the window identity. General competitors follow by weak continuity, since by R1 there are no atoms.

R6 adds a Poisson-averaging estimate at screened endpoints.

---

## 1. Setting, notation, black boxes

### 1.1 Setting

Throughout:
- $0<\beta<1$, $\sigma=\beta/2$, $k(t)=\operatorname{sign}(t)|t|^{-\beta}$ and $k(0)=0$.
- $\nu\neq0$ is a positive locally finite Borel measure on $\mathbb R$ with restricted growth: $\int(1+|t|)^{-1-\beta}d\nu<\infty$, written **(RG)**.
- $\nu$ is $k$-reflectionless: $\ell_\nu(g)=0$ for all $g\in\mathrm{Lip}_0(\mathbb R)$ with $\int g\,d\nu=0$. Here $\ell_\nu$ and $k(g\nu)(t)=\int k(t-\tau)g(\tau)\,d\nu(\tau)$ are as at lines 99–111 of the paper.
- $S=\operatorname{supp}\nu$, $A$ is the set of atoms, and $A'=\bar A\setminus A$.
- "Admissible point" and the field $W_\nu(t)=\int[k(t-\tau)-k(-\tau)\mathbf 1_{\{|\tau|>1\}}]\,d\nu(\tau)$ (eq:field) are as in the paper; the integral converges absolutely at admissible points.
- "a.e." without qualification refers to $m_1$.

Translations preserve $k$-reflectionlessness, since $\ell_\nu$ involves only differences $t-\tau$. So does the reflection $t\mapsto-t$, because $\ell_{\check\nu}(g)=-\ell_\nu(\check g)$ (`rem:K`(a); immediate from the definition).

### 1.2 Notation

For $R\ge3$ let $\Omega_R=(-R,R)$,
$$C_R=\int_{\Omega_R\cap\{|\tau|>1\}}k(-\tau)\,d\nu(\tau),\qquad F_R(t)=\int_{\mathbb R\setminus\Omega_R}[k(t-\tau)-k(-\tau)]\,d\nu(\tau)-C_R\quad(|t|\le R-1).$$

**Far bound.** For $|t|\le R-1$ and $|\tau|\ge R$,
$$|k(t-\tau)-k(-\tau)|\le\beta R^{2+\beta}|\tau|^{-1-\beta}.\tag{1.1}$$
This is the mean value theorem: points $z$ between $-\tau$ and $t-\tau$ have $|z|\ge|\tau|-R+1\ge|\tau|/R$. By (RG) and dominated convergence, $F_R$ is finite and continuous on $[-R+1,R-1]$, hence bounded there.

For Lipschitz $g$ put
$$B_R(g)=\tfrac12\iint_{\Omega_R\times\Omega_R}k(t-\tau)[g(\tau)-g(t)]\,d\nu(t)\,d\nu(\tau).$$
This converges absolutely: $|k(t-\tau)||g(\tau)-g(t)|\le\mathrm{Lip}(g)(2R)^{1-\beta}$ on $\Omega_R^2$, the integrand vanishes on the diagonal, and $\nu(\Omega_R)<\infty$.

### 1.3 Black boxes

**Paper results used.** I re-read each statement; none assumes (H1) and none is marked (†).
- `lem:local`(b): the localization formula for $\ell_\nu$. Hypotheses: RG; $g\in\mathrm{Lip}_0$ with $\int g\,d\nu=0$; $J$ bounded open with $\operatorname{dist}(\operatorname{supp}g,\mathbb R\setminus J)>0$.
- `lem:derivative`(b), together with the definition of $\sigma$-harmonicity at line 1691. For RG measures, a.e. point is admissible, $W_\nu\in L^1_{loc}$, and $\int W_\nu\varphi'\,dt=-\int L\varphi\,d\nu$. Hence $\nu$ is $\sigma$-harmonic on an open interval $O$ iff $W_\nu$ is a.e. constant on $O$.
- `lem:weyl`: if $\nu$ (RG) is $\sigma$-harmonic on an open interval $O$, then $\nu|_O=\rho\,dt$ with $\rho$ continuous, and the Poisson formula (eq:Poisson) holds for every bounded open $I$ with $\bar I\subset O$. The kernel is $P_I(x,y)=c_\beta\big(\tfrac{(x-c)(d-x)}{(y-c)(y-d)}\big)^\sigma|x-y|^{-1}$ for $I=(c,d)$.
- `lem:gap`: for $\nu\ne0$ RG and $(a,b)$ a component of $\mathbb R\setminus\operatorname{supp}\nu$, every point of $(a,b)$ is admissible, and $W_\nu\in C^1(a,b)$ with $W_\nu'<0$.
- Theorem U: for RG $\nu$ with $\nu((-\infty,0))=0$, $\sigma$-harmonic on $(0,\infty)$, one has $\nu(\{0\})=0$ and $\nu=(a t_+^{\sigma-1}+b t_+^\sigma)dt$.
- Proposition M: for RG $\nu$, $W_\nu$ is a.e. constant iff $\nu=c\,m_1$.
- Theorem F (used only in Remark 9(c)3): a finite $k$-reflectionless $\nu\ne0$ is $c\,\delta_p$.

**Classical facts used:**
- the Lebesgue–Besicovitch differentiation theorem: for a Radon measure $\nu$ on $\mathbb R$, $\limsup_{h\downarrow0}\nu([x-h,x+h])/2h<\infty$ for $m_1$-a.e. $x$ (Evans–Gariepy, *Measure theory and fine properties of functions*, §1.6; Mattila, *Geometry of sets and measures in Euclidean spaces*, Thm. 2.12);
- monotone and dominated convergence, and Tonelli/Fubini;
- quantile functions;
- convexity of $r\mapsto-r^{1-\beta}$ on $[0,\infty)$;
- the Lebesgue number lemma.

**Not used.** These assume (H1) or are (†):
- `lem:pointwise` and `lem:localcrit`;
- Theorems MP, AC, T, IP and R and their corollaries;
- `lem:cusp`, `lem:dirichlet` (†), `lem:HS` and `lem:ext`.

Proposition G is quoted only in remarks and in the numerics.

---

## 2. The weak identity

**Lemma 2.1.** There is $c\in\mathbb R$ such that, for every $R\ge3$ and every $g\in\mathrm{Lip}_0(\mathbb R)$ with $\operatorname{supp}g\subset(-R+1,R-1)$,
$$B_R(g)=\int g\,(F_R-c)\,d\nu.\tag{2.1}$$

*Proof.* Put $\mathcal L_R(g)=B_R(g)-\int gF_R\,d\nu$. This is finite, since $F_R$ is bounded on $\operatorname{supp}g$.

(i) *If $\int g\,d\nu=0$, then $\mathcal L_R(g)=\ell_\nu(g)$.*
- By `lem:local`(b) with $J=\Omega_R$, $\ell_\nu(g)=B_R(g)+\int_{\mathbb R\setminus\Omega_R}k(g\nu)\,d\nu$.
- For $s\notin\Omega_R$, oddness of $k$ and $\int g\,d\nu=0$ give $k(g\nu)(s)=-\int[k(u-s)-k(-s)]g(u)\,d\nu(u)$.
- By (1.1), $|g(u)||k(u-s)-k(-s)|\le\|g\|_\infty\mathbf 1_{\operatorname{supp}g}(u)\,\beta R^{2+\beta}|s|^{-1-\beta}$. This is $\nu\otimes\nu$-integrable over $\mathbb R\times(\mathbb R\setminus\Omega_R)$ by (RG).
- Fubini then gives $\int_{\mathbb R\setminus\Omega_R}k(g\nu)\,d\nu=-\int g\,(F_R+C_R)\,d\nu=-\int gF_R\,d\nu$.

(ii) *$\mathcal L_R(g)$ does not depend on $R$.* Let $R<R'$ both be admissible for $g$, and $D=\Omega_{R'}\setminus\Omega_R$.
- In $B_{R'}(g)-B_R(g)$ only pairs with exactly one point in $D$ contribute, since $g=0$ on $D$.
- For $u\in\operatorname{supp}g$ and $s\in D$ we have $|u-s|\ge1$, so these integrals converge absolutely.
- Exchanging the names in one of the two mixed pieces and using oddness gives $B_{R'}(g)-B_R(g)=-\int g(u)\int_Dk(u-s)\,d\nu(s)\,d\nu(u)$.
- Since $D\subset\{|s|>1\}$, we have $C_{R'}-C_R=\int_Dk(-s)\,d\nu$, hence $F_{R'}(u)-F_R(u)=-\int_Dk(u-s)\,d\nu(s)$.
- So $\mathcal L_{R'}(g)=\mathcal L_R(g)$.

(iii) Hence $\mathcal L(g):=\mathcal L_R(g)$ is a well-defined linear functional on $\mathrm{Lip}_0$. Fix $e\in\mathrm{Lip}_0$ with $\int e\,d\nu=1$, which exists since $\nu\ne0$. For $g\in\mathrm{Lip}_0$, the function $g-(\int g\,d\nu)e$ has mean zero, so (i) and reflectionlessness give $\mathcal L(g)=(\int g\,d\nu)\,\mathcal L(e)$. Put $c:=-\mathcal L(e)$. $\square$

*Remark 2.2.* Under (H1), `lem:pointwise` gives $\mathcal L(g)=-\int gW_\nu\,d\nu$, so $c$ is "the value of the field on the support". Without (H1), (2.1) is the only consequence of reflectionlessness used below.

---

## 3. Good points, windows, window identities

**Definition 3.1.** A point $x$ belongs to $\mathcal G$, the set of **good points**, if there are $M<\infty$ and $h_0\in(0,1]$ with $\nu([x-h,x+h])\le Mh$ for $0<h\le h_0$.

**Lemma 3.2.**
- (a) $m_1(\mathbb R\setminus\mathcal G)=0$; in particular $\mathcal G$ is dense.
- (b) If $x\in\mathcal G$, then $\nu(\{x\})=0$ and $\int_{|\tau-x|<1}|\tau-x|^{-\gamma}d\nu(\tau)<\infty$ for every $\gamma\in(0,1)$. In particular $x$ is admissible.

*Proof.*
- (a) This is the Lebesgue–Besicovitch theorem.
- (b) $\nu(\{x\})\le Mh$ for every small $h$. On the shells $A_j=\{2^{-j-1}h_0\le|\tau-x|<2^{-j}h_0\}$ we have $\nu(A_j)\le M2^{-j}h_0$ and $|\tau-x|^{-\gamma}\le(2^{-j-1}h_0)^{-\gamma}$, so $\sum_j$ converges because $\gamma<1$. The region $h_0\le|\tau-x|<1$ contributes at most $h_0^{-\gamma}\nu([x-1,x+1])$. $\square$

**Definition 3.3 (windows).** A *window* is a bounded interval $I$ with endpoints $a<b$ (open, closed or half-open) such that each endpoint $e$ is one of the following:
- **good:** $e\in\mathcal G$. Whether $e\in I$ is then immaterial, since $\nu(\{e\})=0$.
- **screened:** $e\in I$, and $\nu$ vanishes on an open interval of length $\eta>0$ adjacent to $e$ outside $I$. That is, $\nu((a-\eta,a))=0$ if $e=a$, or $\nu((b,b+\eta))=0$ if $e=b$.

For a window $I$ define
$$W^e_I(t)=\int_{\mathbb R\setminus I}\big[k(t-\tau)-k(-\tau)\mathbf 1_{\{|\tau|>1\}}\big]d\nu(\tau),\qquad C_I=\int_{I\cap\{|\tau|>1\}}k(-\tau)\,d\nu(\tau).$$
$W^e_I$ is the field of $\nu|_{\mathbb R\setminus I}$, defined where the integral converges absolutely.

**Lemma 3.4 (cut interactions).** Let $I$ be a window and $R\ge3$ with $\bar I\subset(-R+1,R-1)$. Then
$$X_I:=\int_I\int_{\Omega_R\setminus I}|k(t-\tau)|\,d\nu(\tau)\,d\nu(t)<\infty.$$
Consequently $W^e_I(t)$ converges absolutely for $\nu$-a.e. $t\in I$, $W^e_I\in L^1(\nu|_I)$, and, at such $t$,
$$\int_{\Omega_R\setminus I}k(t-\tau)\,d\nu(\tau)+F_R(t)=W^e_I(t)-C_I.$$

*Proof.* Let $\delta_0>0$ be smaller than $1$, than $|I|/2$, and than the widths $\eta$ of the screened endpoints. Pairs with $|t-\tau|\ge\delta_0$ contribute at most $\delta_0^{-\beta}\nu(\Omega_R)^2$.

Now let $t\in I$, $\tau\in\Omega_R\setminus I$ and $|t-\tau|<\delta_0$. The segment between $t$ and $\tau$ contains an endpoint $e$ of $I$, with $|t-\tau|=|t-e|+|e-\tau|$ and $|t-e|,|\tau-e|<\delta_0$.
- If $e$ is screened, then $e\in I$, so $\tau\neq e$ lies in the $\nu$-null interval adjacent to $e$ outside $I$. These pairs are $\nu\otimes\nu$-null.
- If $e$ is good, then up to $\nu$-null sets $|t-\tau|\ge2|t-e|^{1/2}|\tau-e|^{1/2}$. The contribution is at most $2^{-\beta}\big(\int_{|u-e|<1}|u-e|^{-\beta/2}d\nu(u)\big)^2$, which is finite by Lemma 3.2(b).

So $X_I<\infty$. The integrand of $W^e_I$ is bounded by $|k(t-\tau)|+1$ on $\Omega_R$ and by (1.1) off $\Omega_R$, which gives the second statement. The identity follows from $C_R-\int_{(\Omega_R\setminus I)\cap\{|\tau|>1\}}k(-\tau)\,d\nu=C_I$. $\square$

**Proposition 3.5 (window identities).** Let $I$ be a window and $v:\mathbb R\to\mathbb R$ Lipschitz. Then, with both sides absolutely convergent,
$$\tfrac12\iint_{I\times I}k(t-\tau)[v(\tau)-v(t)]\,d\nu(t)\,d\nu(\tau)=\int_I v(t)\,\big[W^e_I(t)-c-C_I\big]\,d\nu(t).\tag{3.1}$$
In particular, taking $v\equiv1$,
$$\int_I\big[W^e_I-c-C_I\big]\,d\nu=0.\tag{3.2}$$
Moreover, at every admissible $t\in I$,
$$W_\nu(t)=\int_Ik(t-\tau)\,d\nu(\tau)+W^e_I(t)-C_I.\tag{3.3}$$

*Proof.* (3.3) is the splitting of the absolutely convergent integral (eq:field) into $\tau\in I$ and $\tau\notin I$.

**Setup.** For (3.1), fix $R\ge3$ with $\bar I\subset(-R+2,R-2)$. Fix $\eta_1\in(0,1)$ smaller than $|I|/4$, than half the screening widths, and than $h_0/2$ for each good endpoint. Let $M$ be a common constant in Definition 3.1 for the good endpoints. For $0<\eta<\eta_1$ let $h_\eta:\mathbb R\to[0,1]$ be the continuous piecewise-linear function that equals $1$ on $I$ minus the inner ramps, with the following ramps:
- at a *good* left endpoint $a$: $h_\eta=0$ on $(-\infty,a]$, linear on $[a,a+\eta]$. This is the inner ramp $R_a=(a,a+\eta)$.
- at a *screened* left endpoint $a$: $h_\eta=0$ on $(-\infty,a-\eta_1]$, linear on $[a-\eta_1,a]$, and $h_\eta(a)=1$. This outer ramp lies in a $\nu$-null interval.
- symmetrically at $b$, with the inner ramp $R_b=(b-\eta,b)$ if $b$ is good.

Then $g_\eta:=v h_\eta\in\mathrm{Lip}_0$ with $\operatorname{supp}g_\eta\subset(-R+1,R-1)$, and (2.1) gives
$$B_R(g_\eta)=\int g_\eta(F_R-c)\,d\nu.\tag{3.4}$$
Let $g:=v\mathbf 1_I$ and $d_\eta:=h_\eta-\mathbf 1_I$. Then $|d_\eta|\le1$, and $d_\eta=0$ $\nu$-a.e. outside the inner ramps:
- on $I$ off the ramps, and at screened endpoints, $h_\eta=1=\mathbf 1_I$;
- off $\bar I$, $h_\eta\neq0$ only on the outer ramps, which are $\nu$-null;
- good endpoints are $\nu$-null.

On $R_b$, $d_\eta(t)=-(t-b+\eta)/\eta$, and symmetrically on $R_a$.

**Right side of (3.4).** $g_\eta\to g$ $\nu$-a.e., $|g_\eta|\le\|v\|_{L^\infty(\Omega_R)}\mathbf 1_{\Omega_R}$, and $F_R$ is bounded on $[-R+1,R-1]$. By dominated convergence, the right side of (3.4) tends to $\int_Iv(F_R-c)\,d\nu$.

**Left side of (3.4).** $B_R(g)$ converges absolutely:
- on $I\times I$, by the Lipschitz bound;
- on the mixed pairs, by $\|v\|_\infty X_I<\infty$ (Lemma 3.4);
- on $(\Omega_R\setminus I)^2$ the integrand is $0$.

Write $e_\eta:=g_\eta-g=vd_\eta$. Then
$$|e_\eta(\tau)-e_\eta(t)|\le\|v\|_{L^\infty(\Omega_R)}|d_\eta(\tau)-d_\eta(t)|+|d_\eta(t)||v(\tau)-v(t)|,$$
so
$$|B_R(g_\eta)-B_R(g)|\le\tfrac12\|v\|_\infty D_\eta+\tfrac12\mathrm{Lip}(v)(2R)^{1-\beta}\nu(\Omega_R)\nu(R_a\cup R_b),$$
where $D_\eta=\iint_{\Omega_R^2}|k(t-\tau)||d_\eta(\tau)-d_\eta(t)|\,d\nu\,d\nu$. The second term tends to $0$.

**Claim: $D_\eta\to0$.** Up to $\nu\otimes\nu$-null sets, the integrand vanishes unless $t$ or $\tau$ lies in an inner ramp. So
$$D_\eta\le\sum_e\Big[\iint_{R_e\times R_e}+2\int_{t\in R_e}\int_{\tau\in\Omega_R\setminus R_e}\Big],$$
with the sum over good endpoints $e$. Take $e=b$; the left endpoint is symmetric. Note $\nu(R_b)\le M\eta$ and $\nu([b-2\eta,b])\le2M\eta$. There are three kinds of pairs:
- (α) $t,\tau\in R_b$. Here $|d_\eta(\tau)-d_\eta(t)|=|t-\tau|/\eta$, so the integrand is at most $\eta^{-\beta}$, and the total is at most $M^2\eta^{2-\beta}\to0$.
- (β) $t\in R_b$, $\tau\ge b$. Here $d_\eta(\tau)=0$ $\nu$-a.e., $|d_\eta(t)|\le1$, and $\tau-t\ge2(b-t)^{1/2}(\tau-b)^{1/2}$. The total is at most
  $$2^{-\beta}\int_{R_b}(b-t)^{-\beta/2}d\nu(t)\cdot\int_{(b,b+1)}(\tau-b)^{-\beta/2}d\nu(\tau)+\nu(R_b)\nu(\Omega_R).$$
  This tends to $0$: the first factor tends to $0$ by dominated convergence and Lemma 3.2(b).
- (γ) $t\in R_b$, $\tau\le b-\eta$. Bound $|d_\eta(\tau)-d_\eta(t)|\le|d_\eta(t)|+|d_\eta(\tau)|$.
  - The $|d_\eta(\tau)|$ part lives on $\tau\in R_a$, where $|t-\tau|\ge|I|/2$. It is at most $(|I|/2)^{-\beta}\nu(R_a)\nu(R_b)\to0$.
  - For the $|d_\eta(t)|$ part with $\tau\in(b-2\eta,b-\eta]$: $|d_\eta(t)|\le(t-\tau)/\eta$, so the integrand is at most $(2\eta)^{1-\beta}/\eta$. The total is at most $2^{2-\beta}M^2\eta^{2-\beta}\to0$.
  - For the $|d_\eta(t)|$ part with $\tau\le b-2\eta$: $t-\tau\ge(b-\tau)/2$, so the integrand is at most $2^\beta(b-\tau)^{-\beta}$. The total is at most $2^\beta\nu(R_b)\int_{\Omega_R\cap(-\infty,b)}(b-\tau)^{-\beta}d\nu\to0$, the integral being finite by Lemma 3.2(b).

Hence $B_R(g_\eta)\to B_R(g)$.

**Conclusion.** Split $B_R(g)$ into $I\times I$, the two mixed parts and $(\Omega_R\setminus I)^2$. The two mixed parts are equal after exchanging names, by oddness of $k$, and the last part vanishes. This gives
$$B_R(g)=\tfrac12\iint_{I\times I}k(t-\tau)[v(\tau)-v(t)]\,d\nu\,d\nu-\int_Iv(t)\int_{\Omega_R\setminus I}k(t-\tau)\,d\nu(\tau)\,d\nu(t),$$
with every term absolutely convergent. Letting $\eta\to0$ in (3.4) and using Lemma 3.4,
$$\tfrac12\iint_{I\times I}k(t-\tau)[v(\tau)-v(t)]\,d\nu\,d\nu=\int_I v\big[W^e_I-C_I-c\big]\,d\nu.\qquad\square$$

*Remark 3.6.*
- (a) For $v\equiv1$ the left side of (3.1) vanishes pair by pair, so the window's self-interaction cancels exactly. This is the step for which the paper needs (H1); see `rem:T`(a) at line 1904.
- (b) For $\nu=t_+^{\sigma-1}dt$, which is not reflectionless, (2.1) fails. Proposition G and the local computation on $(0,\infty)$ give $\mathcal L(g)=\Theta g(0)-\frac2\beta\int g\,d\nu$. The same approximation then shows that windows $(a,b)\subset(0,\infty)$ with good endpoints satisfy (3.2) with $c=2/\beta$. The screened window $[0,r)$, however, violates it by exactly $\Theta$, for every $r$; §10, check 1 confirms this numerically. So the window identities do see the boundary layer of the forbidden route F1, and §5 shows how reflectionlessness rules it out.

---

## 4. R1: atoms are isolated

**Theorem R1.** Every atom of $\nu$ is an isolated point of $S$.

*Proof.* Let $w=\nu(\{p\})>0$. After a translation we may take $p=0$. After a reflection (the reflected measure is $k$-reflectionless) it suffices to show that $0$ is not an accumulation point of $S\cap(0,\infty)$. Suppose it is, so that $\nu((0,r))>0$ for all $r>0$.

*Constants.* For $t\in[0,1/4]$ let
$$\tilde F(t)=\int_{|\tau|>1/2}\big[k(t-\tau)-k(-\tau)\mathbf 1_{\{|\tau|>1\}}\big]d\nu(\tau)-c.$$
For $1/2<|\tau|\le1$, $|k(t-\tau)|\le4^\beta$. For $|\tau|>1$, $|k(t-\tau)-k(-\tau)|\le\beta(4/3)^{1+\beta}|\tau|^{-1-\beta}$. Hence $C_1:=\sup_{[0,1/4]}|\tilde F|<\infty$ by (RG). For $r\in(0,1/4]$ put $\Psi(r)=\int_{(r,1/2]}(\tau-r)^{-\beta}d\nu(\tau)\in[0,\infty]$, which is Borel in $r$ by Tonelli.

*Step 1: $\Psi(r)\ge wr^{-\beta}-C_1$ for every $r\in\mathcal G\cap(0,1/4]$.* By density of $\mathcal G$ and $\nu((0,r))>0$, there is $a\in\mathcal G\cap(0,r)$ with $\nu((a,r))>0$. Then $I=(a,r)$ is a window with good endpoints and $C_I=0$. Fix a $t\in I$ at which $W^e_I(t)$ converges absolutely; this holds for $\nu$-a.e. $t\in I$. Split $\mathbb R\setminus I$ into $\{0\}$, $[-\tfrac12,a]\setminus\{0\}$, $[r,\tfrac12]$ and $\{|\tau|>\tfrac12\}$ (the indicator vanishes on $[-\frac12,\frac12]$):
$$W^e_I(t)-c=wt^{-\beta}+\int_{[-1/2,a]\setminus\{0\}}(t-\tau)^{-\beta}d\nu-\int_{[r,1/2]}(\tau-t)^{-\beta}d\nu+\tilde F(t).$$
Each integral converges absolutely, being part of $W^e_I(t)$. The four terms are bounded below as follows:
- $wt^{-\beta}\ge wr^{-\beta}$;
- the second term is $\ge0$;
- the third term is $\ge-\Psi(r)$, because $\tau-t\ge\tau-r$ and $\nu(\{r\})=0$;
- the fourth term is $\ge-C_1$.

By (3.2), $0=\int_I(W^e_I-c)\,d\nu\ge\nu(I)(wr^{-\beta}-\Psi(r)-C_1)$. Since $\nu(I)>0$, Step 1 follows; it is trivial if $\Psi(r)=\infty$.

*Step 2: averaging.* This repeats the (H1)-free `lem:average`. For $0<a\le1/8$, Tonelli gives
$$\int_a^{2a}\Psi(r)\,dr=\int_{(a,1/2]}\int_a^{\min(2a,\tau)}(\tau-r)^{-\beta}dr\,d\nu(\tau)\le\frac{(3a)^{1-\beta}}{1-\beta}\nu((a,4a])+2^\beta a\int_{(4a,1/2]}\tau^{-\beta}d\nu(\tau).$$
For $\tau\le4a$ the inner integral is at most $\int_0^{3a}u^{-\beta}du$; for $\tau>4a$ we have $\tau-r\ge\tau/2$.

By Step 1 and Lemma 3.2(a), $\Psi(r)\ge w(2a)^{-\beta}-C_1$ for a.e. $r\in(a,2a)$. Integrating over $(a,2a)$ and multiplying by $2^\beta a^{\beta-1}$:
$$w\le\frac{2^\beta3^{1-\beta}}{1-\beta}\nu((a,4a])+4^\beta\int_{(4a,1/2]}\Big(\frac a\tau\Big)^\beta d\nu(\tau)+2^\beta C_1a^\beta.$$
Now let $a\downarrow0$:
- $\nu((a,4a])\le\nu((0,4a])\to0$;
- $(a/\tau)^\beta\mathbf 1_{\{\tau>4a\}}\le4^{-\beta}$ and it tends to $0$ pointwise on $(0,1/2]$, so the middle term tends to $0$ by dominated convergence;
- the last term tends to $0$.

So $w\le0$, a contradiction. $\square$

---

## 5. The endpoint lemma and R2

**Lemma 5.1 (endpoint lemma).** Let $x\in S$ with $\nu(\{x\})=0$ and $\nu((x-\eta,x))=0$ for some $\eta>0$. Then:
- (a) $\int_{(x,x+1)}(\tau-x)^{-\beta}d\nu(\tau)<\infty$; in particular $x$ is admissible;
- (b) $W_\nu(x)\ge c$, and $W_\nu(t)\to W_\nu(x)$ as $t\uparrow x$.

*Mirror statement.* If $\nu(\{x\})=0$ and $\nu((x,x+\eta))=0$, then $\int_{(x-1,x)}(x-\tau)^{-\beta}d\nu<\infty$, $W_\nu(x)\le c$, and $W_\nu(t)\to W_\nu(x)$ as $t\downarrow x$.

*Proof.* Fix $\delta\in(0,1)$ and split $\nu=\nu_n+\nu_f$ with $\nu_n=\nu|_{[x,x+\delta]}$. Then $\nu_f((x-\eta,x+\delta])=0$. By `lem:gap` applied to $\nu_f$ (or trivially if $\nu_f=0$), every point of $(x-\eta,x+\delta)$ is admissible for $\nu_f$, and $W_{\nu_f}$ is continuous there. Let $C_n=\int_{[x,x+\delta]\cap\{|\tau|>1\}}k(-\tau)\,d\nu$.

Since $x\in S$, $\nu(\{x\})=0$ and $\nu((x-\eta,x))=0$, we have $\nu((x,r))>0$ for every $r>x$. Let $r\in\mathcal G\cap(x,x+\delta)$. Then $I=[x,r)$ is a window: $x$ is screened and $r$ is good. Split $\mathbb R\setminus I=(\mathbb R\setminus[x,x+\delta])\cup[r,x+\delta]$. For $\nu$-a.e. $t\in I$,
$$W^e_I(t)-C_I=W_{\nu_f}(t)+\int_{[r,x+\delta]}k(t-\tau)\,d\nu(\tau)-C_n.$$
For $t\in[x,r)$ and $\tau\in(r,x+\delta]$, $k(t-\tau)=-(\tau-t)^{-\beta}\le-(\tau-x)^{-\beta}$. With $P(r):=\int_{(r,x+\delta]}(\tau-x)^{-\beta}d\nu$, (3.2) therefore gives
$$0\le\int_I(W_{\nu_f}-C_n-c)\,d\nu-\nu(I)P(r),\qquad\text{so}\qquad P(r)\le\sup_{[x,r]}W_{\nu_f}-C_n-c.$$
Let $r\downarrow x$ along $\mathcal G$. By monotone convergence and continuity of $W_{\nu_f}$ at $x$,
$$\int_{(x,x+\delta]}(\tau-x)^{-\beta}d\nu\le W_{\nu_f}(x)-C_n-c<\infty.$$
This gives (a); the rest of $(x,x+1)$ contributes at most $\delta^{-\beta}\nu((x,x+1))$.

For (b): $x$ is admissible, and
$$W_\nu(x)=W_{\nu_f}(x)-\int_{(x,x+\delta]}(\tau-x)^{-\beta}d\nu-C_n\ge c.$$
For $t\in(x-\eta,x)$, the point $t$ is admissible, since $(x-\eta,x)\cap S=\emptyset$, and $W_\nu(t)=W_{\nu_f}(t)-\int_{(x,x+\delta]}(\tau-t)^{-\beta}d\nu-C_n$. As $t\uparrow x$, $(\tau-t)^{-\beta}\uparrow(\tau-x)^{-\beta}$, so monotone convergence gives $W_\nu(t)\to W_\nu(x)$.

*Mirror.* Apply the lemma to $\check\nu$. From the definitions, $F^{\check\nu}_R(t)=-F^\nu_R(-t)$ and $B^{\check\nu}_R(g)=-B^\nu_R(\check g)$, so the constant of $\check\nu$ in (2.1) is $-c$; also $W_{\check\nu}(t)=-W_\nu(-t)$. $\square$

**Theorem R2.** Every bounded component $(a,b)$ of $\mathbb R\setminus S$ has an atom of $\nu$ at $a$ or at $b$.

*Proof.* Here $a,b\in S$. Suppose $\nu(\{a\})=\nu(\{b\})=0$.
- Lemma 5.1 at $b$ (using $\nu((a,b))=0$) gives $W_\nu(t)\to W_\nu(b)\ge c$ as $t\uparrow b$.
- The mirror statement at $a$ gives $W_\nu(t)\to W_\nu(a)\le c$ as $t\downarrow a$.
- By `lem:gap`, $W_\nu$ is strictly decreasing on $(a,b)$. For $a<t_1<t_2<b$ this gives $W_\nu(a)\ge W_\nu(t_1)>W_\nu(t_2)\ge W_\nu(b)$.

So $c\ge W_\nu(a)>W_\nu(b)\ge c$, a contradiction. $\square$

Lemma 5.1 and R2 are exactly the conclusions (i)–(iii) of the paper's Theorem T, now without (H1). Lemma 5.1 does not need the gap to be bounded.

---

## 6. A maximum principle without (H1), and R3

**Proposition 6.1.** Let $I=(a,b)$ with $a,b\in\mathcal G$, $m:=\nu(I)>0$, and suppose $\nu_I:=\nu|_I$ has no atoms. Put $c'=c+C_I$ and, for $x\in\bar I$,
$$W^e(x)=\int_{\mathbb R\setminus I}\big[k(x-\tau)-k(-\tau)\mathbf 1_{\{|\tau|>1\}}\big]d\nu(\tau),\quad G(x)=\int_a^x(W^e-c')\,dt,\quad U(x)=\frac1{1-\beta}\int|x-\tau|^{1-\beta}d\nu_I(\tau),$$
and $V_0=U+G$. Then:
- $W^e$ is finite, continuous and nonincreasing on $\bar I$;
- $V_0\le\bar V:=m^{-1}\int V_0\,d\nu_I$ on $\bar I$, with equality on $\operatorname{supp}\nu_I$.

*Proof.*

*Step 0 (exterior field).* For $x\in\bar I$ we have $|x-\tau|\ge a-\tau$ when $\tau<a$, and $|x-\tau|\ge\tau-b$ when $\tau>b$. So the integrand of $W^e$ is dominated, uniformly in $x\in\bar I$, by
$$(a-\tau)^{-\beta}\mathbf 1_{\{a-1<\tau<a\}}+(\tau-b)^{-\beta}\mathbf 1_{\{b<\tau<b+1\}}+C$$
near $\bar I$, and by $C|\tau|^{-1-\beta}$ far away. This is $\nu$-integrable by Lemma 3.2(b) at $a$ and $b$ and by (RG); also $\nu(\{a\})=\nu(\{b\})=0$. Dominated convergence gives continuity on $\bar I$. Further, $W^e$ is the field of $\nu|_{\mathbb R\setminus I}$, and $I$ lies in a component of the complement of its support. So `lem:gap` makes $W^e$ decreasing on $I$ (trivially if $\nu|_{\mathbb R\setminus I}=0$), hence nonincreasing on $\bar I$. Therefore $G\in C^1(\bar I)$ with $G'=W^e-c'$ nonincreasing, i.e. $G$ is concave.

*Step 1 (Lipschitz monotone competitors).* For finite Borel $\mu\ge0$ on $\bar I$ put
$$\Phi(\mu)=-\frac1{2(1-\beta)}\iint|x-y|^{1-\beta}d\mu\,d\mu-\int G\,d\mu,\qquad\mathcal K=\{\mu:\mu(\bar I)=m\}.$$
Let $T:\bar I\to\bar I$ be nondecreasing and Lipschitz. Put $v=T-\mathrm{id}$, extended Lipschitz to $\mathbb R$, and $T_s=(1-s)\mathrm{id}+sT$ for $s\in[0,1]$. Each $T_s$ maps $\bar I$ to $\bar I$ and is nondecreasing. Let
$$f(s)=\Phi((T_s)_\#\nu_I)=\iint\varphi(|T_sx-T_sy|)\,d\nu_Id\nu_I-\int G(T_sx)\,d\nu_I,\qquad\varphi(r)=-\frac{r^{1-\beta}}{2(1-\beta)}.$$
For $x>y$, $T_sx-T_sy=(1-s)(x-y)+s(Tx-Ty)\ge0$ is affine in $s$, and $\varphi$ is convex on $[0,\infty)$. Also $s\mapsto-G(x+sv(x))$ is convex. Hence $f$ is convex and
$$f(1)-f(0)\ge\lim_{s\downarrow0}\frac{f(s)-f(0)}s.$$
The difference quotients of both integrands are nondecreasing in $s$ and bounded above by their (bounded) values at $s=1$. As $s\downarrow0$ they converge pointwise to $-\frac12k(x-y)(v(x)-v(y))$ (for $x\ne y$; $0$ on the diagonal) and to $-(W^e(x)-c')v(x)$. Both limits are bounded: $|k(x-y)(v(x)-v(y))|\le\mathrm{Lip}(v)|x-y|^{1-\beta}$. By monotone convergence,
$$\lim_{s\downarrow0}\frac{f(s)-f(0)}s=\tfrac12\iint_{I\times I}k(t-\tau)[v(\tau)-v(t)]\,d\nu\,d\nu-\int_Iv\,(W^e_I-c-C_I)\,d\nu=0$$
by (3.1); note $W^e=W^e_I$ on $I$. So $\Phi(T_\#\nu_I)\ge\Phi(\nu_I)$.

*Step 2 (all competitors).* Let $\mu\in\mathcal K$.
- $F_0(x)=\nu_I([a,x])$ is continuous, since there are no atoms, so $(F_0)_\#\nu_I=m_1|_{(0,m)}$.
- $Q(u)=\inf\{x\in\bar I:\mu([a,x])\ge u\}$ satisfies $Q_\#(m_1|_{(0,m)})=\mu$.
- So $T=Q\circ F_0:\bar I\to\bar I$ is nondecreasing with $T_\#\nu_I=\mu$.

Extend $T$ by $T(b)$ on $(b,\infty)$ and let $T_n(x)=n\int_x^{x+1/n}T$. Each $T_n$ is nondecreasing, Lipschitz with constant $n(b-a)$, and $\bar I$-valued. Moreover $T(x+)\le T_n(x)\le T(x+1/n)$, so $T_n\to T$ off the countable discontinuity set of $T$, which is $\nu_I$-null. By bounded convergence, $\Phi((T_n)_\#\nu_I)\to\Phi(\mu)$, because $|x-y|^{1-\beta}$ and $G$ are bounded and continuous on $\bar I$. Step 1 gives $\Phi(\mu)\ge\Phi(\nu_I)$.

*Step 3 (Frostman).* For $x\in\bar I$, the measures $\mu_t=(1-t)\nu_I+tm\delta_x$ lie in $\mathcal K$, and $\Phi(\mu_t)$ is a quadratic polynomial in $t$. Its derivative at $t=0$ is
$$\tfrac1{1-\beta}\iint|y-z|^{1-\beta}d\nu_Id\nu_I-mU(x)+\int G\,d\nu_I-mG(x)=\int V_0\,d\nu_I-mV_0(x),$$
which is $\ge0$ by Step 2. So $V_0\le\bar V$ on $\bar I$. Since $V_0$ is continuous and $\int(\bar V-V_0)\,d\nu_I=0$, $V_0=\bar V$ on $\operatorname{supp}\nu_I$. $\square$

**Corollary 6.2.** If, in addition, $I\subset S$, then $W_\nu=c$ a.e. on $I$.

*Proof.* Since $I\subset S$ is open, $\operatorname{supp}\nu_I\supset I$, so $V_0\equiv\bar V$ on $I$. By Tonelli, using $\int_{\bar I}\int_I|t-\tau|^{-\beta}d\nu(\tau)\,dt<\infty$ and $\int_y^xk(t-\tau)\,dt=(|x-\tau|^{1-\beta}-|y-\tau|^{1-\beta})/(1-\beta)$, we get $U(x)-U(y)=\int_y^xW^i$ with $W^i(t)=\int_Ik(t-\tau)\,d\nu(\tau)$ defined a.e. So $V_0$ is absolutely continuous and $V_0'=W^i+W^e-c'$ a.e. At a.e. $t\in I$, $t$ is admissible (`lem:derivative`(b)), and (3.3) gives $W_\nu(t)=W^i(t)+W^e(t)-C_I$. Hence $0=V_0'=W_\nu-c$ a.e. on $I$. $\square$

**Theorem R3.** Let $J\subset S$ be an open interval. Then:
- $J$ contains no atom;
- $W_\nu=c$ a.e. on $J$, and $\nu$ is $\sigma$-harmonic on $J$;
- $\nu|_J=\rho\,dt$ with $\rho$ continuous and positive on $J$, given on every bounded open $I$ with $\bar I\subset J$ by the Poisson formula.

*Proof.*
- An atom $p\in J$ would be isolated in $S$ by R1, which is impossible since $J\subset S$ is a neighbourhood of $p$. So there are no atoms in $J$.
- Every compact subinterval of $J$ lies in some $I=(a,b)$ with $a,b\in\mathcal G\cap J$. Such an $I$ has $\nu(I)>0$, no atoms, and $I\subset S$, so Corollary 6.2 gives $W_\nu=c$ a.e. on $I$. Hence $W_\nu=c$ a.e. on $J$.
- By `lem:derivative`(b), $\int L\varphi\,d\nu=-c\int\varphi'\,dt=0$ for $\varphi\in C_c^\infty(J)$. So $\nu$ is $\sigma$-harmonic on $J$.
- `lem:weyl` gives $\nu|_J=\rho\,dt$ with $\rho$ continuous, together with (eq:Poisson).
- Positivity: for $x\in J$ choose a bounded open $I'\ni x$ with $\bar I'\subset J$ and $J\setminus\bar I'\ne\emptyset$. Then $\nu(J\setminus\bar I')>0$, and $P_{I'}(x,\cdot)>0$ off $\bar I'$, so $\rho(x)=\int_{\mathbb R\setminus\bar I'}P_{I'}(x,y)\,d\nu(y)>0$. $\square$

R3 contains all conclusions of the paper's Theorem AC, without (H1) and without assuming that $J$ is free of atoms.

---

## 7. R4 and R5

**Theorem R4.** If $S=\mathbb R$, then $\nu=b\,m_1$ for some $b>0$.

*Proof.* R3 with $J=\mathbb R$ gives $W_\nu=c$ a.e. on $\mathbb R$. Proposition M gives $\nu=b\,m_1$ with $b\ge0$, and $b>0$ since $\nu\ne0$. $\square$

**Theorem R5.** If $S=[0,\infty)$, then $\nu=b\,t_+^{\beta/2}dt$ for some $b>0$.

*Proof.*
- R3 with $J=(0,\infty)$ shows that $\nu$ is $\sigma$-harmonic on $(0,\infty)$, and $\nu((-\infty,0))=0$.
- Theorem U gives $\nu(\{0\})=0$ and $\nu=(a\,t_+^{\sigma-1}+b\,t_+^{\sigma})\,dt$ with $a,b\ge0$.
- Lemma 5.1 at $x=0$ applies, since $0\in S$, $\nu(\{0\})=0$ and $\nu((-1,0))=0$. It gives $\int_{(0,1)}\tau^{-\beta}d\nu<\infty$.
- But $\int_0^1\tau^{-\beta}\,a\tau^{\sigma-1}d\tau=a\int_0^1\tau^{-\sigma-1}d\tau=\infty$ unless $a=0$. So $a=0$, and $b>0$ since $\nu\ne0$. $\square$

*Cross-check, not used.* The paper's Proposition G computation, via `lem:truncated` and constant power fields, gives $\ell_\nu(g)=a^2\Theta g(0)$ for these measures. The cross terms are $O(\varepsilon)$ and the $t^\sigma$–$t^\sigma$ term is $O(\varepsilon^{1-\beta})$. This leads to the same conclusion.

---

## 8. R6: local finiteness of the energy away from $A'$

**Lemma 8.1 (no boundary layer at screened endpoints).** Let $x\in S$ and $\varepsilon>0$ with $\nu(\{x\})=0$, $\nu((x-\varepsilon,x))=0$ and $(x,x+\varepsilon)\subset S$. Then the density $\rho$ of $\nu$ on $(x,x+\varepsilon)$ (from R3) satisfies $\rho(t)\le C(t-x)^\sigma$ for $x<t<x+\varepsilon/6$. The mirror statement also holds.

*Proof.* Take $x=0$.
- By R3, $\nu$ is $\sigma$-harmonic on $O=(0,\varepsilon)$ with continuous density $\rho$.
- By Lemma 5.1(a), $\Lambda:=\int_0^{\varepsilon}\tau^{-\beta}\rho(\tau)\,d\tau<\infty$.

Let $\varepsilon'=\varepsilon/3$, fix $t\in(0,\varepsilon'/2)$, and let $0<\eta<t/2$. Then $I_\eta=(\eta,\varepsilon')$ has $\bar I_\eta\subset O$, and (eq:Poisson) gives
$$\rho(t)=\int_{\mathbb R\setminus[\eta,\varepsilon']}P_{I_\eta}(t,y)\,d\nu(y).$$
$\nu$-almost every $y\notin[\eta,\varepsilon']$ lies in $(-\infty,-\varepsilon]\cup(0,\eta)\cup(\varepsilon',\infty)$. Using $(t-\eta)(\varepsilon'-t)\le t\varepsilon'$, the kernel is bounded in each region as follows:
- $y\le-\varepsilon$: $(y-\eta)(y-\varepsilon')\ge|y|^2$ and $|t-y|\ge|y|$, so $P\le Ct^\sigma(1+|y|)^{-1-\beta}$.
- $y>\varepsilon'$: $y-\eta\ge3y/4$ and $|t-y|\ge y/2$, so $P\le Ct^\sigma(y-\varepsilon')^{-\sigma}$ for $y<2\varepsilon'$, and $P\le Ct^\sigma y^{-1-\beta}$ for $y\ge2\varepsilon'$.
- $0<y<\eta$: $(\eta-y)(\varepsilon'-y)\ge\frac34\varepsilon'(\eta-y)$ and $|t-y|\ge t/2$, so $P\le Ct^{\sigma-1}(\eta-y)^{-\sigma}$.

$\rho$ is bounded on the compact $[\varepsilon',2\varepsilon']\subset O$. Together with (RG) this gives
$$\rho(t)\le C_2t^\sigma+Ct^{\sigma-1}b(\eta),\qquad b(\eta)=\int_0^\eta(\eta-y)^{-\sigma}\rho(y)\,dy.$$
Average over $\eta\in(s,2s)$ with $0<s<t/4$. By Tonelli, and since $[\max(s,y),2s]\subset[y,y+2s]$,
$$\frac1s\int_s^{2s}b(\eta)\,d\eta\le\frac{2^{1-\sigma}}{1-\sigma}s^{-\sigma}\int_0^{2s}\rho\le\frac{2^{1-\sigma}}{1-\sigma}s^{-\sigma}(2s)^\beta\int_0^{2s}\tau^{-\beta}\rho\,d\tau\le Cs^\sigma\Lambda\longrightarrow0\quad(s\to0).$$
Since $\rho(t)$ does not depend on $\eta$, it follows that $\rho(t)\le C_2t^\sigma$. $\square$

Lemma 8.1 replaces the paper's `lem:dirichlet` (†), which needs (H1) through Theorem F. Here the singular Martin part is killed directly: by Lemma 5.1 the endpoint is admissible, and averaging the Poisson formula over the inner endpoint then forces the boundary contribution to vanish.

**Theorem R6.** For every compact $K\subset\mathbb R\setminus A'$, $\iint_{K\times K}|k(t-\tau)|\,d\nu(t)\,d\nu(\tau)<\infty$.

*Proof.* It suffices to show that every $x\in\mathbb R\setminus A'$ has an open neighbourhood $U_x$ with $E(U_x):=\iint_{U_x^2}|k(t-\tau)|\,d\nu\,d\nu<\infty$; recall that $k(0)=0$, so the diagonal contributes nothing. There are four cases.
1. **$x\in A$.** By R1, $\nu|_{(x-\varepsilon,x+\varepsilon)}=\nu(\{x\})\delta_x$ for some $\varepsilon>0$, so $E=0$.
2. **$x\notin\bar A$ and $x\notin S$.** Then $\nu=0$ near $x$.
3. **$x\notin\bar A$ and $x\in\operatorname{int}S$.** By R3, $\nu$ has a continuous density near $x$, which is bounded by some $M$ on $[x-\varepsilon,x+\varepsilon]$. So $E\le M^2\iint_{(x-\varepsilon,x+\varepsilon)^2}|t-\tau|^{-\beta}dt\,d\tau<\infty$.
4. **$x\notin\bar A$ and $x\in S\setminus\operatorname{int}S$.** Take $U=(x-\varepsilon,x+\varepsilon)$ free of atoms.
   - $S\cap U$ is an interval. Otherwise there are $p<q$ in $S\cap U$ and $y\in(p,q)\setminus S$. The component $(\alpha,\alpha')$ of $\mathbb R\setminus S$ containing $y$ then has $p\le\alpha<\alpha'\le q$, so it is bounded, and by R2 one of $\alpha,\alpha'\in U$ is an atom: a contradiction.
   - $S\cap U\neq\{x\}$. Otherwise $\nu(U)=\nu(\{x\})>0$, and $x$ would be an atom.
   - $x$ is not interior to $S\cap U$, because $x\notin\operatorname{int}S$.

   So $x$ is an endpoint of the nondegenerate interval $S\cap U$. After a reflection, $\nu((x-\varepsilon,x))=0$ and $(x,x+\varepsilon_1)\subset S$ for some $\varepsilon_1\in(0,\varepsilon]$. Also $\nu(\{x\})=0$. Lemma 8.1 gives a bounded density on $U'=(x-\varepsilon,x+\varepsilon_1/6)$, and $E(U')<\infty$ as in case 3.

*Covering.* Cover $K$ by finitely many $U_{x_i}$ and let $\delta>0$ be a Lebesgue number of this cover of $K$. Pairs $(t,\tau)\in K^2$ with $|t-\tau|<\delta$ lie in a common $U_{x_i}$, and the other pairs contribute at most $\delta^{-\beta}\nu(K)^2$. $\square$

---

## 9. Remarks

**(a) Where the paper used (H1), and what replaces it here.**

| Paper step | Replacement here |
|---|---|
| `lem:pointwise` ($W_\nu=c$ $\nu$-a.e.) | Lemma 2.1 plus Proposition 3.5: identities on windows with good or screened endpoints, with exact antisymmetric cancellation of the self-interaction. Pointwise information on $W_\nu$ is recovered only where it is needed: a.e. on open intervals of $S$ (Corollary 6.2) and at screened endpoints (Lemma 5.1). |
| Theorem IP, the window identity | (3.2) on $(a,r)$ with $a,r\in\mathcal G$; the averaging step is unchanged. |
| Theorem T(i), first step (`rem:T`(a)) | (3.2) on the screened window $[b,r)$ with $r\in\mathcal G$. |
| Theorem MP, (EL) and the Step 4 integrability (`rem:MP`(a)) | (3.1); convexity only along Lipschitz monotone $T$, then weak continuity of $\Phi$ (Proposition 6.1, Step 2), using that there are no atoms (R1). |
| `lem:dirichlet` (†, (H1) via Theorem F) | Lemma 8.1. |
| Exclusion of $t^{\sigma-1}$ in the half-line case | Lemma 5.1(a). |

**(b) Forbidden routes and limit interchanges.**
- F1: I never infer reflectionlessness from field constancy. The screened window identity detects the $t^{\sigma-1}$ boundary layer (Remark 3.6(b), §10).
- F3: no Fourier analysis is used.
- F4: the only maximum principle is variational, on windows with good endpoints, where $W^e$ is bounded and continuous on $\bar I$ (Proposition 6.1, Step 0).
- F6: no two-dimensional Fubini on the diagonal is used. Integrals over $I\times I$ are always of the bounded form $k(t-\tau)(v(\tau)-v(t))$ with $v$ Lipschitz, or are cancelled identically.

Every interchange is justified in place:
- Fubini by (1.1) and (RG) in Lemma 2.1(i);
- absolute convergence of mixed pairs via $|t-\tau|\ge1$ or $X_I<\infty$ in Lemma 2.1(ii) and Proposition 3.5;
- dominated convergence for $g_\eta\to v\mathbf 1_I$, and the explicit estimate $D_\eta\to0$;
- monotone convergence of the convex difference quotients (Proposition 6.1);
- bounded convergence for $T_n\to T$;
- Tonelli with nonnegative integrands in R1 Step 2, Corollary 6.2 and Lemma 8.1.

**(c) Consequences, not requested.** These follow immediately from R1–R6 and are stated without (H1).
1. If the atoms have no finite accumulation point, i.e. $A'=\emptyset$, then $\nu$ satisfies (H1). In general (H1) can fail only at points of $A'$.
2. The conclusions of the paper's Theorem IP (= R1), Theorem T(i)–(iii) (= Lemma 5.1 and R2), Theorem AC (contained in R3) and the first statement of Corollary M$''$ (= R4) hold without (H1).
3. If $\nu$ is non-atomic, then $S$ has no bounded gaps by R2, so $S$ is a closed interval. It is not a point, since $\nu$ is non-atomic, and not bounded, by Theorem F. So, by R4 and R5 after translation and reflection, $\nu\in\{b\,m_1,\ b(t-p)_+^{\sigma}dt,\ b(p-t)_+^{\sigma}dt\}$: the first statement of Corollary W$'$, without (H1).

**(d) Not addressed here.** (H1) near points of $A'$ (R6 says nothing there), Problem NS, and whether equality $W_\nu(b-)=c$ holds in Lemma 5.1.

---

## 10. Numerics (evidence only)

The code is `out/code_blind_G/check_windows.py` and its output is `out/code_blind_G/check_windows.out`. It uses mpmath at 25 digits, runs in one thread, and took about 5 s. Earlier versions of the same script, with coarser quadrature, were superseded; every run took under two minutes.

**Check 1: the window defect of $t_+^{\sigma-1}dt$.** This measure is not reflectionless and violates (H1). For the screened window $[0,r)$, the computation in Remark 3.6(b) shows that the defect in (3.2) is
$$Q(r)=\int_0^r t^{\sigma-1}\int_r^\infty(\tau-t)^{-\beta}\tau^{\sigma-1}d\tau\,dt,$$
and this should equal $\Theta=\pi\cot(\pi\beta/2)B(\beta/2,1-\beta)$. Results:
- $\beta=0.3$: $Q(1)=Q(0.25)=44.749992169813=\Theta$, difference $9\cdot10^{-16}$;
- $\beta=0.5$: $Q=16.474873499707=\Theta$, difference about $10^{-24}$;
- $\beta=0.8$: $Q=6.9800805178392=\Theta$, difference about $10^{-25}$.

**Check 2: renormalization bookkeeping of Lemma 5.1 on Theorem J's measure** $\nu^C=\delta_{-1}+c_\beta t_+^{\sigma}(\frac1{1+t}+C)\,dt$. I evaluated $W(-1)$, $W(0)$, $W(0.7)$, and the split $W(0)=W_{\nu_f}(0)-C_n-\int_{(0,1/2]}\tau^{-\beta}d\nu$ for $\beta\in\{0.3,0.5,0.8\}$ and $C\in\{C^*,C^*+1\}$, where $C^*=\frac{2-\beta}{2\beta}$. Results:
- The split reproduces $W(0)$ to all digits.
- $W(0.7)-W(0)$ is below $10^{-17}$ for both values of $C$.
- $W(-1)-W(0)$ is below $10^{-18}$ for $C=C^*$, and equals $0.33$, $0.556$ and $0.853$ for $C=C^*+1$.

So in this (H1) example the inequality of Lemma 5.1 is an equality, as it must be.

These checks do not test the main implication, since no reflectionless measure violating (H1) is known. By Remark 9(c)1, such a measure would have to violate (H1) only at $A'$.

---

## 11. Access disclosure

- **Files read:** only the five packet files in `/tmp/n060_blindG/` listed in the header.
- **Shell commands:**
  - `ls` and `wc` on `/tmp/n060_blindG/` and `/tmp/n060_blindG/out/`;
  - `ls -la` on `out/` and `out/code_blind_G/`;
  - a Python, mpmath and scipy version check;
  - runs of `out/code_blind_G/check_windows.py`.

  No git command was run.
- **Directories:** nothing under `/workspace` or any other directory was opened, listed or searched.
- **Text not from the packet:**
  - The search tool's result wrapper prints a fixed metadata string `workspace_path="/workspace"`. Every search targeted files in `/tmp/n060_blindG/`, and no content from elsewhere was shown.
  - The session context supplied by the environment, which is not a file, contained a one-line repository status snapshot for `/workspace` (`## main...origin/main [ahead 1]`) and descriptions of available tools. It contained no mathematical content, and I did not act on it.
  - `ROLES.md`, an allowed file, itself mentions `/workspace` and a repository layout.
- **External text:** no web pages or literature were consulted.
- **Writes**, all in `/tmp/n060_blindG/out/`: this report, `code_blind_G/check_windows.py` and `code_blind_G/check_windows.out`.
