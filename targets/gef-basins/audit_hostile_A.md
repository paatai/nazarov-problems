# Hostile audit of `constructor_A.md` (Theorem A: A1, A2, A3)

**VERDICT: VALID WITH FIXES.** I found no fatal error and no gap that needs a new idea. The four required fixes
(F1–F4 in §5) are local and fully specified, and none of them changes a statement of Theorem A, a constant or a tag. F5 lists optional
citation and wording improvements. The Melnikov identity (Lemma 3.2) was derived independently (§1.3). It was also checked
numerically on two genuinely curved, non-symmetric connections, in five polynomial directions each, with relative agreement
$\le 2.3\cdot10^{-7}$ (§1.6). The intensities of A3 were reproduced by an independent winding-number Monte Carlo (§3.5).
Abreu's normalisation was checked against his e-print source (§3.4).

* **Audited version:** `targets/gef-basins/constructor_A.md`, 788 lines, 62003 bytes, modified 2026-12-06 06:20 UTC, sha256
  prefix `4bae3531ff1f`. I did not read `constructor_A2.md` or `constructor_B.md`.
* **Sources checked:** NSV TeX in `data/src/P037/` (`intro_a.tex`, `section2.tex`, `section4_a.tex`, `section6_c.tex`,
  `section7.tex`, `section12.tex`), and Abreu's e-print source (`scratch_audit_A/abreu_src/21136FIN.tex`).
* **Scratch:** `scratch_audit_A/` (`melnikov_indep.py` with outputs `melnikov_indep_eps003.out` and
  `melnikov_indep_eps012.out`; `intensity_winding.py` with outputs `intensity_winding_seed2027.out` and
  `intensity_winding_seed2028.out`). To reproduce, run `python3 melnikov_indep.py 0.03 0`, `python3 melnikov_indep.py 0.12 1`,
  `python3 intensity_winding.py 400 2027 0.02` and `python3 intensity_winding.py 400 2028 0.02`.

## 0. Summary

| item | verdict | remarks |
|---|---|---|
| Types, Lemma 3.1 (localisation, continuity, $C^1$ in $t$) | VALID WITH FIXES (F1, F2) | Covering complete, countable. (SM4) is true and standard but cited only at chapter level. |
| Lemma 3.2 (Melnikov identity) | VALID | Independently derived; both boundary terms vanish; numerically confirmed to $\le2.3\cdot10^{-7}$. |
| Lemma 3.3 (Mergelyan) | VALID | Gives $M_f(h)<-A/2$ for a Gaussian-rational polynomial $h$, not merely a small change. |
| §3.5 (Borel, isolation, Tonelli, quasi-invariance) | VALID | Isolation needs only zeros with $g'\ne0$, and $T_f$ consists exactly of those. One value of $t$ suffices. |
| Prop. 4.1 (global separatrix structure) | VALID | NSV Thm 1.3 is orientation-free (NSV themselves use it for curves "coming from infinity"). |
| A3 (intensities) | VALID | Rice hypotheses verified; arithmetic correct; second proof (winding of $F$) correct; agrees with Abreu in $\nu$-units. |
| Lemma 6.3, Prop. 6.4, A2 | VALID WITH FIXES (F3, F4) | MTP and Palm identification correct; one measurability detail in Lemma 6.2 needs a one-line repair. |

**Most serious issues (none fatal).**
1. (SM4), the joint $C^1$ dependence of the local unstable/stable graphs on the parameter $t$, carries Lemma 3.1(ii) and
   Lemma 3.2. It is cited only at chapter level. It is true; F2 spells out the suspension/centre-unstable argument, including
   the slice identification that the file omits.
2. Lemma 3.1(ii) is stated for $f\in O_\kappa$, but §3.5 Step 3 applies it to an arbitrary $f\in H$ (with $f+t_0h\in O_\kappa$).
   This is harmless (F1).
3. In Lemma 6.2(a), the "first capture" rule for ascending branch types can pick a type whose $\epsilon$ is too large, so that
   the limit defining the endpoint is undefined. Restricting to admissible types repairs this (F3).
4. In §6.1, "replace $Q$ by any Borel set of unit area" is argued only for bounded $\varphi$. Monotone convergence covers the
   rest (F4). This is never used beyond $Q$ itself.

---

## 1. Theorem A1 (no saddle–saddle connections)

### 1.1 Localisation by types: completeness and countability

* Countability: a type is $(D_1,D_2,\ell,e_1,\sigma_1,e_2,\sigma_2)$ with rational discs, $\ell\in\mathbb Q$,
  $e_i\in(\mathbb Q+i\mathbb Q)\setminus\{0\}$ and $\sigma_i\in\{\pm1\}$, so there are countably many types.
  $\mathcal P=(\mathbb Q+i\mathbb Q)[z]$ is countable. So there are countably many pairs $(\kappa,h)$. ✔
* Completeness (Lemma 3.1(iv)). Let $\Gamma$ be a connection from $s_1$ to $s_2$, with all critical points nondegenerate.
  * Isolating rational discs exist: nondegenerate critical points are isolated, zeros are isolated, and critical points do
    not accumulate at zeros because $X_f\sim -k/\overline{(z-a)}$ there.
  * Since $U\circ\Gamma$ is continuous and strictly decreasing from $U(s_1)$ to $U(s_2)$, every rational
    $\ell\in(U(s_2),U(s_1))$ is attained exactly once on $\Gamma$.
  * $\langle v,e\rangle\neq0$ excludes only a line of $e$'s, so a rational $e_i$ exists.
  * $\sigma_i$ selects the branch, by Lemma 2.3.

  Every connection lies in some $C_\kappa$, and a type determines $s_1$, $s_2$ and both branches uniquely through (O1)–(O2). ✔
  I tried to find a connection that escapes every type. That would need a connection with non-compact closure, or between
  points that cannot be separated by rational discs. Neither exists: $K=\gamma(\mathbb R)\cup\{s_1,s_2\}$ is a compact arc,
  and $s_1\ne s_2$ because $U$ is strictly monotone.

### 1.2 Lemma 3.1: openness, continuity, and $C^1$ dependence on $t$

* **Step 1** (saddles move continuously).
  * $f\mapsto X_f|_{\bar D_i}\in C^1(\bar D_i)$ is continuous on $\{f\neq0$ on $\bar D_i\}$, by the Cauchy estimates.
  * The contraction $z\mapsto z-DX_0(s)^{-1}X(z)$ has Lipschitz constant $\le\frac14+O(\|X-X_0\|_{C^1})$ on the convex
    ball $\bar B(s,\delta)$, and it maps the ball into itself. I checked both bounds.
  * $DX_f=-\mathrm{Hess}\,U_f$ is symmetric with eigenvalues $1\pm|(f'/f)'|$, so at a saddle the eigenvalues are simple
    and real, and the eigenlines vary continuously. ✔
* **Step 2** (point $q(f)$ on the selected branch). The direction of increasing $x$ along the graph at $s_1(f)$ is
  $\propto e_u+(\psi^u_{X_f})'(x_{s_1(f)})e_s$. By (SM3) this tends to $e_u=w(f_0)$. The selected direction $w(f)$ also
  tends to $w(f_0)$, because $\sigma_1\langle w,e_1\rangle>0$ fixes the sign continuously on $O_\kappa$. So for $f$ near
  $f_0$, $q(f)$ lies on $b_1(f)$. ✔
* **Step 3** (flow to the level).
  * Gronwall (R6(b)) requires only the limit field to be Lipschitz.
  * Strict monotonicity of $U$ along the trajectory turns uniform convergence into convergence of the unique crossing time. ✔
* **Regularity of $U$ at the crossing** (a question raised in the task). At every point $p$ of a nonconstant trajectory,
  $\nabla U(p)=-X(p)\neq0$. So $\{U=\ell\}$ is a real-analytic curve near $p$, and the separatrix crosses it orthogonally,
  hence transversally. In (ii), $\Xi(t,\tau)=U_{f+th}(\Phi^\tau_t(q(t)))-\ell$ is $C^1$ with
  $\partial_\tau\Xi=-|\nabla U|^2\neq0$, and the implicit function theorem gives $\tau_c\in C^1$. ✔
* **Which theorem gives joint $C^1$ dependence.** Three facts combine:
  * R6(a): the flow of a $C^1$ family is $C^1$ in $(t,\tau,z)$.
  * (SM4): the local unstable/stable graphs are $C^1$ in $(t,x)$.
  * The implicit function theorem, for the crossing time.

  The field $X_{f+th}(z)=z-\overline{(f'+th')/(f+th)}$ is real-analytic in $(t,z)$ wherever $f+th\neq0$, so every
  smoothness hypothesis is satisfied with room to spare. (SM4) is correct, but the file only names references; F2 supplies
  the argument.
* (ii) is stated for $f\in O_\kappa$ but used for arbitrary $f$ (F1).

### 1.3 Lemma 3.2 (Melnikov identity): independent derivation

Notation: $X_t=X_{f+th}$, $Y=\partial_tX_t|_{0}=-\overline{(h/f)'}$. Let $\gamma^u_t$ (for $\tau\le0$) and $\gamma^s_t$ (for
$\tau\ge0$) be the perturbed descending branch of $s_1(t)$ and ascending branch of $s_2(t)$. Normalise both so that they meet
$\{U_t=\ell\}$ at $\tau=0$. Put $\xi^{u,s}=\partial_t\gamma^{u,s}_t|_{t=0}$.

1. Differentiating $\partial_\tau\gamma=X_t(\gamma)$ in $t$ (Schwarz's theorem applies since $\partial_t\partial_\tau\gamma$ is
   continuous) gives $\xi'=DX(\gamma)\xi+Y(\gamma)$.
2. For $2\times2$ matrices, $Aa\wedge b+a\wedge Ab=(\operatorname{tr}A)\,a\wedge b$. Hence $\vartheta=X(\gamma)\wedge\xi$
   satisfies $\vartheta'=(\operatorname{div}X)\vartheta+X\wedge Y$. Since $\operatorname{div}X=-\Delta U=2$ off the zeros,
   $(e^{-2\tau}\vartheta)'=e^{-2\tau}X\wedge Y$.
3. **Boundary term at $-\infty$.** For $\tau\ll0$, $\gamma^u_t(\tau)$ lies on the graph
   $s_1+xe_u+\psi^u(t,x)e_s$. Hence $\xi^u=\partial_tx\cdot(\text{tangent to }W^u)+\partial_t\psi^u\,e_s$, and since
   $X(\gamma)$ is tangent to $W^u$, $|\vartheta_u|\le K|X(\gamma(\tau))|$. Along $W^u$ we have
   $|X(\gamma(\tau))|\le Ce^{(\lambda_u-\eta)\tau}$. So $e^{-2\tau}\vartheta_u=O(e^{(\lambda_u-2-\eta)\tau})\to0$, because
   $\lambda_u-2=-\lambda_s=\mu_+>0$ at **every** nondegenerate saddle (trace of $DX$ equals 2). The same bound makes
   $e^{-2\tau}|X\wedge Y|$ integrable on $(-\infty,0]$.
4. **Boundary term at $+\infty$.** Here $|\vartheta_s|\le K'|X(\gamma)|\to0$, and $e^{-2\tau}\to0$. The integrand is
   $O(e^{-2\tau})$.
5. **Conclusion.** Integrating,
   $\vartheta_u(0)-\vartheta_s(0)=X(p)\wedge D_h\Delta=\int_{\mathbb R}e^{-2\tau}X\wedge Y\,d\tau$. With $\bar X=-G$, this is
   $\int e^{-2\tau}\operatorname{Im}(G\,\overline{(h/f)'})\,d\tau$, i.e. (3.1). ✔

The connection takes infinite time at both ends. The integral still converges at both ends: the weight $e^{-2\tau}$ grows at
$-\infty$, but it is beaten by $|G|\sim e^{\lambda_u\tau}$ with $\lambda_u>2$, and at $+\infty$ both factors decay.

Two consistency checks:
* Changing the time normalisation (for example, moving the level $\ell$) changes $\xi$ by a multiple of $X(\gamma)$, which
  the wedge kills.
* Because $p^u,p^s\in\{U=\ell\}$, $D_h\Delta$ is tangent to the level curve, i.e. orthogonal to $X(p)$. So the wedge loses
  no information: $|X(p)\wedge D_h\Delta|=|X(p)||D_h\Delta|$. Numerically $|\cos\angle(X(p),D_h\Delta)|\le1.1\cdot10^{-7}$.

### 1.4 Lemma 3.3 (Mergelyan)

* $K$ is an arc. The map $u\mapsto\gamma(\operatorname{artanh}u)$ extended to $[-1,1]$ is a continuous injection from a
  compact space, hence an embedding. $K\cap Z_f=\emptyset$, and $\mathbb C\setminus K$ is connected (R9). Mergelyan applies
  to the continuous function $iG$, since $\operatorname{int}K=\emptyset$. ✔
* $A=\int e^{-2\tau}|G|^2\in(0,\infty)$ and $B=\int e^{-2\tau}|G|<\infty$, both by (3.3) and $\lambda_u>2$.
  $\operatorname{Im}(G\,\overline{iG})=-|G|^2$. So $M_f(h)\le-A+B\|(h/f)'-iG\|_K$. ✔
* The passage from $P\approx iG$ to $(h/f)'\approx P$ is legitimate:
  * Take $Q'=P$ and Taylor polynomials $T_n$ of $fQ$. Then $(T_n/f)'\to Q'$ uniformly on $K$, since $f\neq0$ on $K$.
  * The coefficients can then be moved to Gaussian rationals, by finite-dimensional continuity.

  The result is a strictly negative value $M_f(h)<-A/2$, not merely a small perturbation, attained at a countable family of
  directions. ✔
* Conceptually, $\{(h/f)'|_K:h\in\mathcal P\}$ is dense in $C(K)$, and $M_f$ is a nonzero continuous real-linear functional
  of $(h/f)'$.

### 1.5 §3.5: Borel sets, isolation, Fubini, quasi-invariance

* **Step 1** (measurability).
  * $C_\kappa$ is relatively closed in the open set $O_\kappa$.
  * $D_h\Delta_\kappa=\lim_nD_n$ is a pointwise limit of Borel maps, each continuous on $O_\kappa\cap(O_\kappa-h/n)$.
  * $f\mapsto X_f(p^u(f))$ is continuous.

  So $C_{\kappa,h}$ is Borel. $\{(f,t):f+th\in C_{\kappa,h}\}$ is Borel in $H\times\mathbb R$, and
  $\mathcal B(H\times\mathbb R)=\mathcal B(H)\otimes\mathcal B(\mathbb R)$ because $H$ is Polish. ✔
* **Step 3** (isolation).
  * Take $t_0\in T_f$ and $g(t)=\Delta_\kappa(f+th)$. Then $g'(t_0)=D_h\Delta_\kappa(f+t_0h)$, by the chain rule along the
    same line.
  * The wedge of $g'(t_0)$ with $X(p^u)$ is nonzero, so $g'(t_0)\neq0\in\mathbb R^2$. Hence $g(t)\neq0$ for
    $0<|t-t_0|<\delta$.

  Only zeros with $g'\neq0$ need to be isolated, and $T_f$ consists exactly of such zeros. This is because the
  transversality in $C_{\kappa,h}$ is taken in the **same** direction $h$ as the line. A discrete subset of $\mathbb R$ is
  countable. ✔ (This step uses (ii) for arbitrary $f$; see F1.)
* **Step 4** (Fubini and quasi-invariance).
  * Tonelli gives $\int_{\mathbb R}\gamma(C_{\kappa,h}-th)\,dt=\mathbb E\,\mathrm{Leb}(T_f)=0$. Hence
    $\mathbb P(f+th\in C_{\kappa,h})=0$ for a.e. $t$; one such $t$ suffices.
  * Lemma 3.4: $f+th=f_{\xi+ta}$ with $a$ finitely supported. A shift of finitely many Gaussian coordinates gives an
    equivalent law. $\Omega_0$ is invariant, and push-forward preserves equivalence. So the law of $f+th$ is equivalent
    to $\gamma$, and therefore $\gamma(C_{\kappa,h})=0$. ✔
  * Polynomials are finite combinations of the Fock basis $z^k/\sqrt{k!}$, so they lie in the Cameron–Martin space. The
    general Cameron–Martin theorem is not needed. ✔
* **Step 2** (covering): every $f\notin N_0$ with a connection lies in some $C_{\kappa,h}$. This uses Lemma 3.1(iv), Lemma
  3.2 and Lemma 3.3, with $M_f$ independent of the time origin up to a positive factor. $N_0$ is contained in a Borel null
  set, by R3. ✔

I re-checked R3 (NSV Lemma 7.2, `section7.tex`) line by line:
* For $|w|\ne1$ and $h''(w)\neq0$, the set of $\xi_1$ with $\Delta_1(w)=0$ is a circle or a line, by Möbius.
* For $h''(w)=0$ the expression is $1-|w|^4\neq0$.
* The map $w\mapsto g'(w)/\bar w-g(w)$ is real-analytic on $\mathbb C\setminus\{0\}$, so it maps null sets to null sets.

Correct. The printed Lemma 7.1 indeed omits the square, as the file notes.

### 1.6 Numerical check N-A1 [numerical]: Melnikov identity on curved, non-symmetric connections

Script: `scratch_audit_A/melnikov_indep.py`. It is independent of the constructor's scripts and does not import them.

**Construction.**
1. Start from a real random polynomial $f_0$ (degree 30, coefficients $x_k/\sqrt{k!}$) with an exact real-axis connection
   $s_1\to s_2$.
2. Add a fixed complex perturbation $\varepsilon g$, where $g$ is a random complex polynomial of degree 4. This breaks the
   connection.
3. Restore a connection inside the family $f_0+\varepsilon g+s\cdot iz$ by Brent root-finding of the signed splitting in $s$.
   At the root $s^*$, the connection is a curved non-real arc and the saddles are off the real axis.

**Left side.** $X(p)\wedge D_h\Delta$, by central differences with $\delta=10^{-5}$. A second value with $\delta=2\cdot10^{-5}$
is shown in brackets.

**Right side.** The Melnikov integral in the time domain. The unstable half is generated by **forward** integration from
$s_1+10^{-8}w_u$ and the stable half by **backward** integration from $s_2+10^{-8}w_s$; both are numerically stable along the
respective manifolds. The weighted integrand is carried as an extra ODE component (DOP853, rtol $10^{-13}$). The tails beyond
the starting points are added from the linearisation: the unstable tail is $\lambda_u\epsilon\,\operatorname{Im}(w_uF'(s_1))e^{-2\tau_0}/(\lambda_u-2)$, with $F=h/f$, $\epsilon=10^{-8}$, and $\tau_0$ the (negative) time at which the unstable half starts at $s_1+\epsilon w_u$.

Configuration 1: $\varepsilon=0.03$, $s^*=-0.0386787627$, level $\ell=-0.690185$, $|p^u-p^s|=4\cdot10^{-16}$,
$s_1=0.18107-0.00032i$, $s_2=-0.37845+0.00828i$, $p=-0.10924+0.00455i$, $\lambda_u=3.1232$, $\lambda_s=-3.8382$.

| $h$ | splitting $X\wedge D_h\Delta$ | Melnikov integral | rel. diff. |
|---|---|---|---|
| $iz$ | $-2.215534074$ ($-2.215533902$) | $-2.215534248$ | $7.9\cdot10^{-8}$ |
| $1$ | $0.009010186$ ($0.009010187$) | $0.009010187$ | $3.5\cdot10^{-8}$ |
| $(0.3-0.8i)+(0.5+0.2i)z-0.4iz^2$ | $-0.817378985$ | $-0.817379042$ | $7.0\cdot10^{-8}$ |
| $e^{i\pi/5}z^3$ | $-0.088310454$ | $-0.088310457$ | $4.5\cdot10^{-8}$ |
| random complex, degree 6 | $-2.542965064$ | $-2.542965288$ | $8.8\cdot10^{-8}$ |

An earlier version of the script evaluated this same connection at a different level, crossing at $p=0.00002+0.00280i$.
There, both sides of all five rows were smaller by one common factor, $1.591517$ (agreeing to about $10^{-7}$; for example,
$-1.392089628$ for $h=iz$). This is the predicted time-origin factor $e^{2c}$, and it confirms that the sign of $M_f(h)$ does
not depend on the choice of $\ell$ (used in §3.5 Step 2).

Configuration 2: $\varepsilon=0.12$, $s^*=-0.1358624884$, level $\ell=-1.415831$, $|p^u-p^s|=8\cdot10^{-17}$,
$s_1=0.00284+0.00951i$, $s_2=-0.39981+0.05243i$, $p=-0.19189+0.03040i$ (strongly curved), $\lambda_u=4.7722$,
$\lambda_s=-4.7238$.

| $h$ | splitting $X\wedge D_h\Delta$ | Melnikov integral | rel. diff. |
|---|---|---|---|
| $iz$ | $-2.137743077$ ($-2.137742886$) | $-2.137743155$ | $3.7\cdot10^{-8}$ |
| $1$ | $0.050666662$ ($0.050666688$) | $0.050666650$ | $2.3\cdot10^{-7}$ |
| $(0.3-0.8i)+(0.5+0.2i)z-0.4iz^2$ | $-0.992690449$ | $-0.992690425$ | $2.4\cdot10^{-8}$ |
| $e^{i\pi/5}z^3$ | $-0.069195034$ | $-0.069195035$ | $8.8\cdot10^{-9}$ |
| random complex, degree 6 | $-4.426499136$ | $-4.426499361$ | $5.1\cdot10^{-8}$ |

The residual differences are at the level of the finite-difference error, as the spread between $\delta=10^{-5}$ and
$2\cdot10^{-5}$ shows. The sign convention, the weight $e^{-2\tau}$ and the normalisation of (3.1) are confirmed on
non-symmetric connections and generic complex directions, which the constructor's real-axis test with $h=iz^j$ did not
cover. A third configuration ($\varepsilon=0.2$, `melnikov_indep_eps020_discarded.out`) was discarded: Newton's method
jumped to a different, distant critical point.

---

## 2. Prop. 4.1 and the long gradient curve theorem for ascending curves

* **R4 is orientation-free.** NSV define a "gradient curve" as *any integral curve* of $\dot Z=-\nabla U(Z)$
  (`intro_a.tex`). The event in Thm 1.3, "there exists a gradient curve joining $\partial Q(0,R)$ with $\partial Q(0,2R)$",
  concerns point sets. An ascending separatrix of a saddle is an integral curve like any other. The proof in
  `section6_c.tex` uses four things, none of which depends on orientation:
  * Lemma 4.1: $U\le R^\delta$ on $Q(0,2R)$.
  * The point of $\Gamma$ with $U=-R^\delta$ is unique, by monotonicity of $U$ along an integral curve.
  * Thm 4.3, a statement about arbitrary curves $\gamma$, applied to the subarc with $U<-R^\delta$.
  * $\int_\Gamma|\nabla U||dz|=\operatorname{Var}(U|_\Gamma)\le2R^\delta$; after this, NSV write "We will not use anymore
    that $\Gamma$ is a gradient curve".

  Most tellingly, NSV themselves use the theorem in both directions. In the proof of Lemma 7.3(i) (`section7.tex`): "almost
  surely, gradient curves cannot escape to or come from infinity". In the proof of Thm 1.1: "all gradient curves intersecting
  $K$ are contained in $\tilde K$". ✔
* **Borel–Cantelli with outer measure** ($\mathbb P^*(\limsup E_n)\le\sum_{n\ge N}\mathbb P^*(E_n)$), and the "last visit
  before first visit" arc argument, are correct. ✔
* **(i) Descending separatrices.**
  * If $\inf U\circ b=-\infty$: by boundedness, a subsequence converges to a point $a_*$ with $U(a_*)=-\infty$, so
    $a_*\in Z_f$, and Lemma 2.2 gives termination at $a_*$.
  * If $\inf U\circ b=c>-\infty$: the forward orbit stays in the compact set $\{U\ge c\}\cap\overline{b}$, which avoids
    $Z_f$ and contains finitely many critical points. So $b$ converges to a critical point $p$. $p$ is not a maximum by Lemma
    2.1(c), so it is a saddle, which (d) excludes. ✔
* **(ii) Ascending separatrices.**
  * The backward orbit lies in $\{U\ge U(b(0))\}$, which is compact and avoids $Z_f$.
  * Its $\alpha$-limit is a critical point $m$ with $U(m)>U(s)$.
  * If $m$ were a saddle, we would have a connection, excluded by (d). So $m$ is a maximum. ✔

## 3. Theorem A3 (intensities)

### 3.1 Rice hypotheses (Azaïs–Wschebor Thm 6.2)
The hypotheses are: (i) Gaussian; (ii) a.s. $C^1$; (iii) $\operatorname{Var}Z(t)\succ0$; (iv) a.s. no zero with
$\det Z'=0$.

* For $F=f'-\bar zf$:
  * I recomputed $\mathbb EF(z)\overline{F(w)}=(\partial_z-\bar z)(\partial_{\bar w}-w)e^{z\bar w}=(1-|z-w|^2)e^{z\bar w}$.
    The real covariance $\frac12e^{|z|^2}I_2$ is nondegenerate.
  * For (iv), a zero of $F$ with $\det DF=0$ is either a degenerate critical point (R3) or a multiple zero of $f$
    (Lemma 1.1).
  * $F^{-1}(0)=\operatorname{Crit}$ a.s. ✔
* There are no further hypotheses in Thm 6.2: no continuity of densities is needed beyond (iii) in the Gaussian case.
* The weighted version (AW Thm 6.4, with $W$ a point and $Y^t=Z'(t)$, $(Z(s),Z'(t))$ jointly Gaussian, $g$ bounded
  continuous) is used correctly with $g_k=\min(1,k(\det)_+)\uparrow\mathbf 1_{\det>0}$, a.s. on zeros by (iv). ✔
* Translation identity: $F_f(z+w)=e^{w\bar z+|z|^2/2}F_{T_zf}(w)$. I re-derived it; the extra term $c\,\bar zv\,F_g(0)$
  vanishes at zeros. So the Rice densities are constant. ✔

### 3.2 Computation
* At $z=0$: $F(0)=\xi_1$, $\partial F(0)=\sqrt2\xi_2$, $\bar\partial F(0)=-\xi_0$, independent.
  $\det DF(0)=2|\xi_2|^2-|\xi_0|^2$.
* Saddles correspond to $\det DF>0$, by (5.1): $\det DF=-|f|^2\det\mathrm{Hess}\,U$, re-derived via
  $f(f'/f)'=f''-\bar z^2f=\partial F$ at critical points.
* $\mathbb P(2E_2-E_0>x)=\frac23e^{-x/2}$, which gives $\mathbb E(\cdot)_+=\frac43$, $\mathbb E(\cdot)_-=\frac13$,
  $\mathbb E|\cdot|=\frac53$. Hence saddles $\frac4{3\pi}$, maxima $\frac1{3\pi}$, zeros $\frac1\pi$. Euler: $\frac13-\frac43+1=0$. ✔

### 3.3 Second proof (§5.3)
* $\mathbb E\#(\operatorname{Crit}\cap\partial Q_R)=0$, so $F\ne0$ on $\partial Q_R$ a.s.
* Degree formula: $W_R=\#S-\#M$.
* $\partial_s\log F_f(z)=\bar zu+(\sqrt2\xi_2'u-\xi_0'\bar u)/\xi_1'$, with $\mathbb E|1/\xi_1'|=\sqrt\pi$. The mean of the
  second term is $0$ by independence, and Fubini is justified.
* $\operatorname{Im}\oint\bar z\,dz=2|Q_R|$, so $\mathbb EW_R=4R^2/\pi$ and $\lambda_S-\lambda_M=1/\pi$. ✔
  This proof avoids the weighted Rice formula entirely.

### 3.4 Consistency with Abreu 2022 (checked in the e-print source, `21136FIN.tex`)
* Lines 383–407: $\mathbb E\mathcal X(\Omega)=\int_\Omega\mathcal N^{\mathcal X}d\nu$ with $d\nu=\frac1\pi dz$, and
  $\mathcal N^{zer}=1$.
* Theorem 1 (lines 433–440): $\mathcal N^{crit}=5/3$, $\mathcal N^{\max}=1/3$, $\mathcal N^{sadd}=4/3$. In Lebesgue units
  this is exactly A3.
* Lines 442–447 state $\mathbb E\mathcal X_{\max}(\Omega)=\frac13|\Omega|$, which is inconsistent with his own definition by
  a factor $\pi$. The constructor's remark is correct.
* His proof (lines 920–1075) uses $(\nabla'F,\nabla'\nabla'F,\nabla''\nabla'F)$ with normalised covariance
  $\operatorname{diag}(1,2,1)$, where $\nabla'=\partial_z-\bar z$ and $\nabla''=\partial_{\bar z}$ (his lines 352–356 and
  697–705). Maxima correspond to $|u|^2>|v|^2$, where $u=\nabla''\nabla'F=-F$ identically (variance 1; his line 1132) and
  $v=\nabla'\nabla'F$, which equals $\partial(\nabla'F)$ at critical points (variance 2). At $z=0$ this is
  $|\xi_0|^2>2|\xi_2|^2$, the same sign split as A3. His integrals give $1/3$ and $4/3$.
* He invokes AW Thm 6.2 (line 935) without verifying hypothesis (iv), as the constructor says.
* His Remark (lines 623–625) confirms that NSV's identities were left open.

### 3.5 Numerical check N-A3 [numerical]: winding numbers on a grid
Script: `scratch_audit_A/intensity_winding.py`. It counts zeros of $F$ in grid cells by winding number, with index $+1$ for
saddles and $-1$ for maxima. This is independent of the constructor's Newton-based count. Setup: truncation degree 110,
window $[-3.5,3.5]^2$ (area 49), grid step 0.02. No cell had $|\text{winding}|\ge2$.

| batch | saddles | maxima | saddles − maxima | zeros |
|---|---|---|---|---|
| seed 2027, 400 samples | $0.42648\pm0.00193$ | $0.10607\pm0.00153$ | $0.32041\pm0.00213$ | $0.31571\pm0.00125$ |
| seed 2028, 400 samples | $0.42291\pm0.00190$ | $0.10786\pm0.00149$ | $0.31505\pm0.00206$ | $0.31770\pm0.00131$ |
| pooled, 800 samples | $0.42470\pm0.00135$ | $0.10697\pm0.00107$ | $0.31773\pm0.00148$ | $0.31671\pm0.00091$ |
| exact | $4/(3\pi)=0.42441$ | $1/(3\pi)=0.10610$ | $1/\pi=0.31831$ | $1/\pi=0.31831$ |

The pooled deviations are $+0.2\sigma$, $+0.8\sigma$, $-0.4\sigma$ and $-1.8\sigma$, all consistent with A3. (Errors are one
standard error. The zero density is classical; its $1.8\sigma$ deficit is not significant, and the method conserves interior
counts.) The test also checks the sign convention in (5.1). With the sign reversed (saddles $\leftrightarrow\det DF<0$), the
maxima would have density $4/(3\pi)=0.424$, about 300 standard errors away from the measured $0.107$; and saddles minus
maxima would be $-1/\pi$ instead of the measured $+0.318$.

---

## 4. Theorem A2 (mass transport)

* **MTP (Lemma 6.3).** The telescoping
  $\sum_k\mathbb E\mu_f(Q\times(Q+k))=\sum_k\mathbb E\mu_{T_kf}((Q-k)\times Q)=\sum_k\mathbb E\mu_f((Q-k)\times Q)$ needs only:
  * covariance under $T_k$, $k\in\mathbb Z[i]$;
  * $\gamma\circ T_k^{-1}=\gamma$;
  * measurability;
  * nonnegativity (monotone convergence in $[0,\infty]$).

  No integrability is needed. The Weyl phases ($T_{w'}T_{w''}=e^{-i\operatorname{Im}w'\overline{w''}}T_{w'+w''}$) are
  irrelevant: every object is a function of $|f|$, i.e. of $U_f$, and only single operators $T_k$ are applied. I checked
  covariance of $\mu^{SZ}$, $\mu^{SM}$ and of the basin measure of Prop. 6.4 directly from §1.4. ✔
* **Prop. 6.4 (law seen from $a_0$ is the Palm law).**
  * $\mu_f(Q\times\mathbb C)=\pi\sum_{a\in Q}\varphi(T_af)$ uses that **every** basin has area exactly $\pi$ (R5, NSV Thm 1.1).
  * $\mu_f(\mathbb C\times Q)=\int_Q\varphi(T_{a_z}f)\,dz$ uses that a.e. $z$ lies in a basin.
  * $a_0(T_zf)=a_z(f)-z$ together with phase invariance and stationarity give
    $\mathbb E\varphi(T_{a_z}f)=\mathbb E\varphi(T_{a_0}f)$.

  With unequal areas the law at $a_0$ would be area-biased; equality of areas is exactly what removes the bias. The
  conclusion $\mathbb E\varphi(T_{a_0}f)=\pi\lambda_Z\mathbb E^0_Z\varphi=\mathbb E^0_Z\varphi$ is correct, also for unbounded
  $\varphi$. ✔
* **A2.** We have $\mathbb ES(a_0)=\pi\,\mathbb E\mu^{SZ}(\mathbb C\times Q)=\pi\,\mathbb E\mu^{SZ}(Q\times\mathbb C)$. By
  Prop. 4.1(iii) this equals $2\pi\lambda_S=8/3$. Also $\lambda_M\mathbb E^0_{\max}\deg=2\lambda_S$, so
  $\mathbb E^0_{\max}\deg=8$. ✔
  * Loop saddles (both descending separatrices at the same zero) are counted twice in $S$, through $n(s,a)=2$, consistent
    with NOTE.md's definition. The MTP handles multiplicities.
  * Double adjacencies are irrelevant for $S$ and $\deg$. They matter only for $N\le S$, $M\le\deg$ (Theorem B, not audited).
* **Lemma 6.2 (measurability)** is a sketch. Everything is correct except one detail, fixed by F3. The remark in §6.1 needs
  F4.

---

## 5. Fixes (minor, fully specified)

* **F1 (Lemma 3.1(ii), statement).** Replace "For $f\in O_\kappa$ and $h\in H$" by "For all $f,h\in H$". The proof is
  unchanged: near each $t_1\in I$, apply Steps 2–3 at $f+t_1h\in O_\kappa$. This is the form used in §3.5 Step 3 ("any
  $f\in H$").
* **F2 ((SM4), explicit argument).** Add after R7:
  > The field $X_t=X_{f+th}$ is real-analytic in $(t,z)$ near $(t_1,s_1)$, $s_1=s_1(f+t_1h)$. The suspended field
  > $V(t,z)=(0,X_t(z))$ on $\mathbb R\times\mathbb R^2$ has at $(t_1,s_1)$ the eigenvalues $0,\lambda_u,\lambda_s$. By the
  > centre–unstable manifold theorem (Kelley 1967), $V$ has a local $C^1$ invariant manifold $W^{cu}$. It is tangent at
  > $(t_1,s_1)$ to a plane that projects isomorphically onto the $(t,x)$-plane, so near that point it is a graph
  > $y=\Psi(t,x)$ with $\Psi\in C^1$. It contains every point whose backward $V$-orbit stays in a small neighbourhood $N$
  > of $(t_1,s_1)$. For $|t-t_1|$ and $r'$ small, the points of $W^u_{B'}(X_t)$, with $B'$ the box of size $r'$, have
  > backward orbits in $\{t\}\times B'\subset N$. Hence the slice $\{y=\Psi(t,x)\}$ contains the graph of
  > $\psi^u(t,\cdot)|_{[-r',r']}$, and both are graphs over $x$, so $\psi^u(t,x)=\Psi(t,x)$ for $|x|\le r'$. Therefore
  > $(t,x)\mapsto\psi^u(t,x)$ is $C^1$. Apply the same argument to $-V$ for $W^s$.

  Lemmas 3.1(ii) and 3.2 only need the graphs on a neighbourhood of the saddle, so $r'$ may replace $r$ there; the choice of
  $x_*$ in Step 2 is then made in $(0,r')$.
* **F3 (Lemma 6.2(a), ascending branches).**
  * Call a branch type $\rho=(D,e,\sigma,\epsilon)$ *admissible at $f$* if $f\in O_\rho$ and $b'_\rho(f)$ contains a point
    at level $U_f(s)+\epsilon$. Admissibility is an open condition: argue as in Lemma 3.1(i), Step 3, with the flow run
    upward.
  * Define first captures among admissible types only: $I'_j(f)=1$ iff $\rho_j$ is admissible at $f$, and no admissible
    $\rho_i$ with $i<j$ has the same located saddle and the same branch sign
    $\operatorname{sign}(\sigma\langle v_s,e\rangle)$.
  * For $f\in P$, every ascending branch is captured by some admissible type: take $\epsilon<U(m)-U(s)$. On admissible
    types, $P'_{\rho,k}(f)\to E'_\rho(f)$.
  * Hence $\mu^{SM}_f(E)=\sum_jI'_j(f)\,\mathbf 1_E(x^S_{D_j}(f),E'_{\rho_j}(f))$ on $P$, and the right side is Borel.

  Without this restriction, a first capture by a type with $\epsilon\ge U(m)-U(s)$ leaves $P'_{\rho,k}$ undefined, and that
  branch would be dropped. (The descending side needs no such care, since $P_{\rho,k}$ exists for all $k$ on $P$.)
* **F4 (§6.1).** After "So $Q$ may be replaced by any Borel set of unit area", add "(for unbounded $\varphi\ge0$, by monotone
  convergence from $\varphi\wedge n$)".
* **F5 (optional, citations and wording; not required for validity).**
  * In R4, quote NSV's own use in the proof of Lemma 7.3(i), "gradient curves cannot escape to or come from infinity". This
    is cleaner than the four-fact paraphrase.
  * In R10, state the hypotheses of AW Thm 6.4 as used: $W$ a point, $Y^t=Z'(t)$, $(Z(s),Y^t)$ jointly Gaussian, $g$
    bounded continuous.

## 6. Attack log (what was tried and did not break the proof)

1. **Covering gaps.** Connections between nearby saddles, connections passing near zeros, several connections of the same
   type. All are handled: rational discs can be shrunk, $K$ is a compact arc in $\mathbb C\setminus Z_f$, and a type pins
   down both saddles and both branches uniquely.
2. **Non-unique level crossings, and $\nabla U=0$ on the level.** Neither can happen: $U$ is strictly monotone along
   trajectories, and $\nabla U\ne0$ on nonconstant trajectories.
3. **Degenerate transversality.** A zero of $g$ with $g'=0$ is never in $T_f$, by the definition of $C_{\kappa,h}$ with the
   same $h$. Every connection lies in some $C_{\kappa,h}$ by Lemma 3.3. No claim of isolation for all zeros is made or
   needed.
4. **Divergence of the Melnikov integral at $-\infty$.** This would happen if $\lambda_u\le2$. But
   $\lambda_u=2-\lambda_s>2$ at every nondegenerate saddle. Numerically, the unstable tail beyond $|z-s_1|=10^{-8}$ is at
   most $3\cdot10^{-3}$ of the total, and the identity holds to $10^{-7}$.
5. **Mergelyan yielding only small values.** No: the bound $M_f(h)<-A/2$ is quantitative, and $h$ ranges over a countable
   set.
6. **Fubini direction and measurability.** The product set is Borel; the slices are countable for every $f$; one good $t$
   suffices through equivalence of laws.
7. **Orientation in NSV Thm 1.3.** Orientation-free (§2).
8. **Palm versus $a_0$, and Weyl phases.** Equal areas; phase invariance (§4).
9. **Loop saddles and multiplicities.** Counted with multiplicity, consistently (§4).
10. **Rice hypothesis (iv), the sign split, and normalisation against Abreu.** All verified (§3). A second proof avoids the
    weighted formula.
11. **Measurability (Lemma 6.2).** One defect found (F3), repaired.
