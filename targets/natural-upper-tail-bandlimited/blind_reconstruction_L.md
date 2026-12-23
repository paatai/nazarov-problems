Curated by Paata Ivanisvili

# Blind reconstruction L — every level ℓ (target `natural-upper-tail-bandlimited`, problem N095, part (b))

Level 1 (statements L1–L3 only). Monday 21 December 2026, started 17:28 PT; first version 17:37 PT, final version 17:47 PT.

**Read:** the rules, the statements file, `targets/ROLES.md`, items (8), (13), (17), (19), (27), (28) and the list "Still open" of the sheet, and the two verified reports
**[B]** = `targets/natural-upper-tail-bandlimited/constructor_A.md` (md5 44227920d6ccebdb442fa9b33c5e6baa) and **[K]** = `targets/natural-upper-tail-kostlan/constructor_A.md` (md5 eaecf64bce2bf69b608ebdd0fd7ebe5e).
Not opened: everything else under `targets/`, `paper/`, the state and progress files, the git history.

## 0. Verdicts

| Claim | Verdict | Proof | Relation to the reports |
|---|---|---|---|
| **L1** upper tail, (T) and (S), every level, speed $T^2$ | **VALID** | §4 (with §§1, 2) | the proof of [B] with a list of changes; the only new restriction is that the load constant $C_0$ depends on $\lvert\ell\rvert$ |
| **L2** lower tail, (T) and (S), every level, all coefficients of the class, speed $T^m$ | **VALID** | §5 | new, short: Gaussian isoperimetry started from $\{N\ge\mathbb EN-\eta V\}$; uses L3 for one set |
| **L3** joint tails, every level, sets in balls of radius $R/T$ (for (K): $R/\sqrt n$), multiplicity $k_0$ | **VALID** for (T), (S) | 2.3 | [B] 7.4 with $R$ and $k_0$ |
| | **VALID** for (K) | §3 | [K] 12.4 for loaded balls, and a new selection argument (deterministic balls, overlaps, antipodal caps) |
| M (extra, not a claim of the brief): $\mathbb EN(f_T-\ell)=(\nu(\ell)+o(1))\operatorname{vol}(M)T^m$ for the flat ensembles | proved | §6 | needed only to write $\nu(\ell)$ in the sheet |

In all statements the constants depend on $\ell$ only through an upper bound $\ell_0$ for $|\ell|$. Complete list of the changes to [B] and [K]: §7. Text for the sheet: §8.

## 1. Facts at level ℓ

Notation and natural units of [B] §1: $X$, $d$, $v$, $V=v(X)\asymp T^m$, $F$, $H$, charts $\chi_c$, $\Phi_c$, constants $\varrho=c_1T$, $c_0,A,L,C_3,c_4,c_7,\dots$. ([B] also uses the letter ℓ for degrees on the sphere and for the logarithms $\ell_r(s,s')$; here $\ell$ *without arguments* is always the level.)
The ensembles (T), (S) of the brief are those of [B] §0.1 with $\sigma_k^2=T^{-m}g_T(k)$, $\sigma_j^2=T^{-m}g_T(j)$ (decrease $\delta_0$ and increase $\Lambda_0$ if necessary, so that $\delta_0\le1\le\Lambda_0$); (K) is the ensemble of [K].
Fix $\ell_0\ge0$ and let $|\ell|\le\ell_0$. For a function $g$: $N(g)$ is the number of components of $Z(g)=\{g=0\}$, $\Omega(g)$ the number of components of $\{g\ne0\}$. $\mathcal P_\ell$ is the set of peaks of $F-\ell$: one point $x_U$ in every component $U$ of $\{F\ne\ell\}$ with $|F-\ell|$ maximal on $\bar U$.
Since $F-\ell=0$ on $\partial U$: $x_U\in U$, $F(x_U)\ne\ell$, $\nabla F(x_U)=0$, and different peaks lie in different components of $\{F\ne\ell\}$. These are the only properties of peaks that [B] uses.

**1.1 Number of components [proved].** *With the constant $C_3$ of [B] (G4): if $f\in H$, $f\not\equiv\ell$, then $\{f\ne\ell\}$ has at most $C_3T^m$ components. If moreover $\ell$ is a regular value of $f$, then $N(f-\ell)\le\Omega(f-\ell)+m-1\le C_3T^m+m-1$.*
*Proof.* Torus: with $x_j/T=2\arctan t_j$, $n_0=\lfloor\Lambda_0T\rfloor$, $f=P(t)\prod_j(1+t_j^2)^{-n_0}$, $\deg P\le2mn_0$. So $f-\ell=\big(P-\ell\prod_j(1+t_j^2)^{n_0}\big)\prod_j(1+t_j^2)^{-n_0}$, and the bracket is again a polynomial of degree $\le2mn_0$, not identically $0$.
Sphere: in the stereographic coordinate $(f-\ell)(1+|t|^2)^{\lfloor T\rfloor}$ is a polynomial in $t$ of degree $\le2T$. The rest of the proof of (G4) ([B] §§3, 9: density of the chart, [B] Lemma 4.1(ii)) does not change, so the bound is the same.
*Second claim* (this is [BL] Lemma 12.1 as quoted in [B] 8.5; it is stated there for every regular function on a closed manifold; short proof). Every component $\Gamma$ of $Z(f-\ell)$ is a closed two-sided hypersurface. Let $\mathcal G$ be the graph whose vertices are the components of $\{f\ne\ell\}$ and whose edges are the $\Gamma$'s, each joining the two components (one in $\{f>\ell\}$, one in $\{f<\ell\}$) that contain its half collars.
Collapsing the components of the complement of the collars to vertices and projecting each collar $\Gamma\times(-1,1)$ to its edge gives a continuous map $X\to\mathcal G$; choosing a point in every vertex component and an arc across every $\Gamma$ gives a map $\mathcal G\to X$ whose composition with it is homotopic to the identity. So $\mathcal G$ is connected and $H_1(X;\mathbb F_2)\to H_1(\mathcal G;\mathbb F_2)$ is onto: $0\le N-\Omega+1=b_1(\mathcal G)\le b_1(X;\mathbb F_2)\le m$. $\square$
(For $T<T_0$ the claims L1, L2 only need $\mathbb EN(f_T-\ell)<\infty$: $\{f_T=\ell\}$ is, in the charts above, a real algebraic set of bounded degree, so $N\le C(T_0)$, and $C$ can be enlarged.)

**1.2 One point [proved].** *In the setting of [B] Lemma 5.5 ($T\ge T_0$, $u=F\circ\psi$ on $\bar B_k(y_0,1)$, $1\le k\le m$):*
(iii$_\ell$) $\mathbb P\{\exists y\in\bar B_k(y_0,\frac12):|u(y)-\ell|\le\mu,|\nabla u(y)|\le\mu\}\le\epsilon(\mu)$ *with the same function $\epsilon(\mu)\to0$ for all $\ell\in\mathbb R$;* (iv$_\ell$) *almost surely there is no $y\in\bar B_k(y_0,\frac12)$ with $u(y)=\ell$, $\nabla u(y)=0$; and $\mathbb P\{F(x)=\ell\}=0$ for every $x\in X$.*
*Proof.* Let $\mathsf K\ge1\ge\mu$, $\|u\|_{C^3}\le\mathsf K$. If $|u(y)-\ell|,|\nabla u(y)|\le\mu$, then $|\nabla u|\le2\mu$, $|u-\ell|\le3\mu$ on the ball of radius $c\mu/\mathsf K$ about $y$. By [B] Lemma 5.5(ii) the vector $(u(y),\nabla u(y))$ has a density bounded by a constant, *at all values*; so $\mathbb E\operatorname{vol}\{y:|u-\ell|\le3\mu,|\nabla u|\le2\mu\}\le C\mu^{k+1}$ uniformly in $\ell$.
By Markov the probability is $\le C\mathsf K^k\mu+C\mathsf K^{-2}$; optimize over $\mathsf K$. (iv$_\ell$): let $\mu\to0$ in (iii$_\ell$); $F(x)$ is a non-degenerate Gaussian variable by [B] Lemma 5.5(i). $\square$

**1.3 Deterministic lemmas.** [B] Lemma 4.0 and Lemmas 8.2, 8.3 are statements about an arbitrary $C^2$ function whose zeros are regular; we apply them to $f-\ell$, $f\circ\psi_j-\ell$. [B] Lemmas 4.2–4.4 are statements about a function $f$ which is holomorphic near $\{|s|\le\rho_*\}$, real at real points, with $\mathsf M=\sup_{|s|\le\rho_*}|f(s)|e^{-A|\operatorname{Im}s|}\le\mathsf M_*$, and about points $y$ with $f(y)\ne0$, $\nabla f(y)=0$ that lie in different components of $\{f\ne0\}$. (Lemma 4.2 uses:
Cauchy's estimates for $f$; the count of components of $\{\pm P>\tau\}$ for the Taylor polynomial $P$ of $f$; $\nabla f(y)=0$ and a zero of $f$ on the segment between two peaks in case 2. Lemmas 4.3, 4.4 use only the conclusion of Lemma 4.2 and $G\ge0$.) So they hold for $f=F\circ\chi_c-\ell$ and $\mathcal P_\ell$ with the same constants $C_H,c_3,C_0^*,c_4$.

**1.4 Measurability.** ($T\ge T_0$.) Call $a\in H$ *regular* (at level $\ell$) if $\ell$ is a regular value of $a$ and of $a_j|_{\operatorname{aff}\sigma}$ on $\overline{\sigma^+}$ for all $j$, $K\in\mathcal D_j$ and faces $\sigma$ of $K$ of dimension $\ge1$ ([B] 8.1), and $a_j\ne\ell$ at all vertices of these $K$. By compactness the regular functions form an open subset of $H$ (norm of $C^1$); by 1.2, $F$ is a.s. regular. On this set the number of components of a level set contained in a given relatively open set $O$ is lower semicontinuous in $a$:
the components counted are compact, and the proof of [B] Lemma 8.3 with a small $\mu$ gives them disjoint tubes inside $O$ in which every nearby function has a component. So all counts below (they refer to open sets) are measurable, and $\{a:\text{tile }j\text{ is not }\mu\text{-good}\}$ is closed.

## 2. Loaded boxes at level ℓ; proof of L3 for (T) and (S)

**2.1 Proposition ([B] Proposition 6.2 at level ℓ) [proved].** *There is $C_0^{**}=C_0^{**}(\mathfrak p,\ell_0)$ such that for $C_0\ge C_0^{**}$, $|\ell|\le\ell_0$, $T\ge T_0$ and every finite family $(c_i,r_i,\mathcal K_i)_{i\in I}$ with $1\le r_i\le c_0T$, $d(c_i,c_{i'})\ge L(r_i+r_{i'})$ $(i\ne i')$ and integers $C_0r_i^m\le\mathcal K_i<C_0(3r_i)^m$, $\mathcal K_i\le C_3T^m$:*
$$\mathbb P^*\{\#(\mathcal P_\ell\cap B_X(c_i,r_i))\ge\mathcal K_i\ \forall i\in I\}\le\prod_{i\in I}2e^{-\mathsf Y_i/8},\qquad\mathsf Y_i=c_4r_i\mathcal K_i^{1/m}\log C_0,$$
*where $L,c_0,c_4,C_3$ are the constants of [B]; they do not depend on $\ell$.*
*Proof.* The proof in [B] with the following changes. *Setup.* $F_i=F\circ\chi_{c_i}$, $F_i^\ell=F_i-\ell$, $\mathsf M_i^\ell=\sup_{|s|\le\rho_i}|F_i^\ell(s)|e^{-A|\operatorname{Im}s|}$; $\rho_i$, $k_i$, $C_5$, $c_7$, $\mathsf M_{*,i}=\exp(c_7\mathcal K_i^{1/m})$ as in [B]. Obviously $\mathsf M_i^\ell\le\mathsf M_i^0+|\ell|$. By 1.2 and [B] Lemma 5.5(iv) almost surely $\ell$ is a regular value of $F$ and all critical points of $F$ are non-degenerate.
*Step 1.* If $\mathsf M_i^\ell<\mathsf M_{*,i}$, 1.3 gives $S_i\subset Y_i$, $|S_i|=k_i$, with (4.4) for $G_i(s)=\log(\mathsf M_{*,i}/|F_i(s)-\ell|)$; $\nabla F_i=0$ on $S_i$; $\|D^2F_i\|=\|D^2F_i^\ell\|<K_0\mathsf M_{*,i}$ on $B(r_i)$ by Cauchy's estimate for $F_i^\ell$. So the event lies in the same union over $J\subset I$, with $\mathcal N_J$ defined by $0<|F_i(s_b^i)-\ell|<\mathsf M_{*,i}$ and with this $G_i$.
*Step 2.* $Z(\mathbf s)=(\nabla F_i(s_b^i))$, $DZ$ and the bound for $|\det DZ|$ do not change. The vector $(F_i(s_b^i)-\ell,\nabla F_i(s^i_b))_{i,b}$ is a translate of the vector of [B] Lemma 5.4, so its density has the same upper bound ($(2\pi)^{-n/2}(\det\Gamma)^{-1/2}$ bounds a Gaussian density with any mean). The region $\mathrm{Reg}(\mathbf s)$ for the values $v_b=F_i(s_b^i)-\ell$ is the same set. Hence (6.2): $\mathbb E\mathcal N_J\le\prod_Je^{-\mathsf Y_i/4}$.
*Step 3.* Let $C_0$ be so large that $\exp(c_7C_0^{1/m})\ge2\ell_0$. As $\mathcal K_i\ge C_0$, $\mathsf M_{*,i}\ge2|\ell|$, so $\{\mathsf M_i^\ell\ge\mathsf M_{*,i}\}\subset\{\mathsf M_i^0\ge\frac12\mathsf M_{*,i}\}$. With $\theta_i$, $\Psi$, $C_8$, $\mathsf Z=\sum_{J'}\theta_i\mathsf M_{*,i}^2$ of [B]: $\Psi(F)^2=\sum_{J'}\theta_i(\mathsf M_i^0)^2\ge\frac14\mathsf Z$ on the event in question, and $(\mathbb E\Psi(F))^2\le\sum_{J'}\theta_i\mathbb E(\mathsf M^0_i)^2\le\frac1{16}\mathsf Z$ for large $C_0$, because
$\mathbb E(\mathsf M_i^0)^2\le C\mathsf X_i^{2m}\le\frac1{16}e^{2c_7\mathsf X_i}$, $\mathsf X_i=\mathcal K_i^{1/m}\ge C_0^{1/m}$. By Borell–TIS the probability is at most $\exp(-\mathsf Z/(32C_8^2))\le\prod_{J'}e^{-\mathsf Y_i}$, since $\theta_i\mathsf M_{*,i}^2\ge C_{16}^{-m}\mathsf X_i^{-m-1}e^{2c_7\mathsf X_i}\ge32C_8^2\mathsf Y_i$ for large $C_0$ ($\mathsf Y_i\le C\mathsf X_i^2$).
*Step 4* does not change. $\square$

**2.2 Core estimate at level ℓ ([B] Theorem 4(i)) [proved].** *For $\eta>0$ there are $M_0,c,C,T_0$ depending on $\eta,\mathfrak p,\ell_0$ with $\mathbb P^*\{\sum_{a\in\mathcal C}(\kappa_a-M_0)_+\ge\eta V\}\le Ce^{-cV^{2/m}}$ for $T\ge T_0$, $\kappa_a=\#(\mathcal P_\ell\cap a)$.*
*Proof.* [B] 7.1–7.3 use about the peaks only $|\mathcal P|\le C_3T^m$ (now 1.1) and Proposition 6.2 (now 2.1). The constants $L$, $C_L$, $c_4$, $C_3$, $c_0$ and the bound $|\mathcal C|\le CV$ do not depend on $\ell$ or $C_0$, and $C_0=C_0(\eta)$ is chosen *large* at the end; the additional requirement $C_0\ge C_0^{**}(\mathfrak p,\ell_0)$ is harmless. $\square$

**2.3 Proof of L3 for (T) and (S) [proved].** Let $\mathcal B\ne\varnothing$, $E=\{\kappa_a\ge n_a\ \forall a\in\mathcal B\}$. In natural units every $a$ lies in a closed $d$-ball of radius $R$; replacing $R$ by $\lceil R\rceil+1$ we assume $R\in\mathbb N$ and $a\subset B_X(c_a,R)$ (open ball).
Let $L$ be the constant of 2.1, and fix an integer $C_0\ge C_0^{**}(\mathfrak p,\ell_0)$ with $C_0>C_3c_0^{-m}$ and $c_6C_0^{2/m}\ge\log2$, where $c_6=\frac{c_4}{48}C_0^{-1/m}\log C_0$. Put $\bar C_0=2^mk_0C_0$ and $\mathcal B_0=\{a\in\mathcal B:n_a\ge\bar C_0R^m\}$.
*Large $T$ ($T\ge T_0$). Deterministic boxes.* For $a\in\mathcal B_0$ let
$$\mathsf L(a,r)=\sum\{n_b:b\in\mathcal B_0,\ d(c_a,c_b)<r\},\qquad r_a=\max\{r\in R\,3^{\mathbb N_0}:\mathsf L(a,r)\ge\bar C_0r^m\}.$$
$r=R$ qualifies since $\mathsf L(a,R)\ge n_a$, and the set is finite since $\mathsf L\le\sum n_b$. Go through $\mathcal B_0$ in the order of decreasing $r_a$ and select $a$ if $d(c_a,c_i)\ge2L(r_a+r_i)$ for all $i$ selected before; $I$ is the set of selected indices. For $i\in I$ put $r_i'=2r_i$, $\mathcal K_i'=\lfloor\mathsf L(i,r_i)/k_0\rfloor$. By maximality $\bar C_0r_i^m\le\mathsf L(i,r_i)<\bar C_0(3r_i)^m$. Divide by $k_0$; as $C_0r_i'^m$ is an integer,
$$C_0r_i'^m\le\mathcal K_i'<C_0(3r_i')^m,\qquad d(c_i,c_{i'})\ge L(r_i'+r_{i'}').\tag{2.1}$$
*Load on $E$.* The sets $b\in\mathcal B_0$ with $d(c_i,c_b)<r_i$ lie in $B_X(c_i,r_i+R)\subset B_X(c_i,r_i')$, and every peak lies in at most $k_0$ of them. So on $E$
$$k_0\,\#(\mathcal P_\ell\cap B_X(c_i,r_i'))\ge\sum_{b}\kappa_b\ge\mathsf L(i,r_i),\qquad\text{hence }\#(\mathcal P_\ell\cap B_X(c_i,r_i'))\ge\mathcal K_i'\quad\forall i\in I.$$
If some $\mathcal K_i'>C_3T^m$, then $E$ is empty by 1.1 (up to $\{F\equiv\ell\}$, on which there are no peaks). Otherwise $C_0r_i'^m\le C_3T^m$ gives $r_i'\le c_0T$ for all $i$, and 2.1 applies. By (2.1) $r_i'>\frac13C_0^{-1/m}\mathcal K_i'^{1/m}$, so $\frac18\mathsf Y_i'\ge2c_6\mathcal K_i'^{2/m}$ ([B] (7.2)), and $2e^{-2c_6\mathcal K_i'^{2/m}}\le e^{-c_6\mathcal K_i'^{2/m}}$. As $2/m\le1$, $\sum x_i^{2/m}\ge(\sum x_i)^{2/m}$, and
$$\mathbb P^*(E)\le\exp\Big(-c_6\sum_I\mathcal K_i'^{2/m}\Big)\le\exp\Big(-c_6\big(\sum_I\mathcal K_i'\big)^{2/m}\Big).\tag{2.2}$$
*Covering.* For $a\in\mathcal B_0$ there is $i=i(a)\in I$ with $r_i\ge r_a$ and $d(c_a,c_i)<4Lr_i$ ($i(a)=a$ if $a\in I$). Let $r''\in R\,3^{\mathbb N}$, $4Lr_i\le r''<12Lr_i$; $r''>r_i$, so by maximality $\sum_{a:i(a)=i}n_a\le\mathsf L(i,r'')<\bar C_0r''^m\le(12L)^m\mathsf L(i,r_i)\le(12L)^m2k_0\mathcal K_i'$ ($\lfloor x\rfloor\ge x/2$ for $x\ge1$). Hence $\sum_{\mathcal B_0}n_a\le2k_0(12L)^m\sum_I\mathcal K_i'$, and (2.2) gives $\mathbb P^*(E)\le\exp(-c(\sum_{\mathcal B_0}n_a)^{2/m})$ (trivially true if $\mathcal B_0=\varnothing$).
*The other sets.* $(\sum_{\mathcal B}n_a)^{2/m}\le(\sum_{\mathcal B_0}n_a)^{2/m}+(\bar C_0R^m|\mathcal B|)^{2/m}\le(\sum_{\mathcal B_0}n_a)^{2/m}+\bar C_0R^m|\mathcal B|$. So $\mathbb P^*(E)\le C^{|\mathcal B|}\exp(-c(\sum_{\mathcal B}n_a)^{2/m})$ with $C=e^{c\bar C_0R^m}$.
*Small $T$ ($1\le T<T_0$).* By 1.1, $\sum_{\mathcal B}\kappa_a\le k_0C_3T_0^m$. So $E$ is empty or $\sum_{\mathcal B}n_a\le k_0C_3T_0^m$, and then the right side is $\ge1$ if $C\ge\exp(c(k_0C_3T_0^m)^{2/m})$. $\blacksquare$

**2.4 Corollary (second moments of local counts) [proved].** *Let $s\ge8$ and let $\psi_j$, $\mathsf U_j$ be the tiles of [B] (G5). There is $C(s)=C(s,\mathfrak p,\ell_0)$ with $\mathbb E\,\mathsf n(F_j-\ell;\mathsf U_j)^2\le C(s)$ for all $j$, $T\ge T_0(s)$, where $\mathsf n(u;\sigma)$ is the number of components of $Z(u)$ contained in $\sigma$.*
*Proof.* By [B] Lemma 4.0 for $F_j-\ell$ and the convex set $\mathsf U_j$ every component counted has its own component $\Omega_\Gamma$ of $\{F_j\ne\ell\}$ with $\overline{\Omega_\Gamma}\subset\mathsf U_j$; $\psi_j(\Omega_\Gamma)$ is a component of $\{F\ne\ell\}$ ($\psi_j$ is a diffeomorphism near $\mathsf U_j$), so its peak lies in $Q_j=\psi_j(\mathsf U_j)$. $Q_j$ lies in a ball of radius $C(s)$. By L3 for the single set $Q_j$: $\mathbb P\{\mathsf n(F_j-\ell;\mathsf U_j)\ge k\}\le C(s)e^{-c(s)k^{2/m}}$; sum $\sum_k2k\,\mathbb P\{\cdot\ge k\}$. $\square$

## 3. Proof of L3 for Kostlan's ensemble

Notation of [K] §§1, 6: projective angle $\delta(x,y)=\arccos|x\cdot y|\le d(x,y)$ ($d$ the geodesic distance), double caps $\mathfrak B_r(c)=\{\sqrt n\tan\delta(x,c)\le r\}=\mathfrak B_r^+(c)\cup\mathfrak B_r^+(-c)$, $\mathfrak B_r^+(c)=\psi_{c,O}(\bar B(0,r))$, constants $L=L(m)$, $\gamma_2=\gamma_2(m)<\frac1{16}$, admissible families. $Y_\ell\subset\mathbb S^m$ is the set of peaks of $f_n-\ell$, one for every component of $\mathbb S^m\setminus\{f_n=\ell\}$ (also for $\ell=0$; no antipodal identification).

**3.1 Loaded caps at level ℓ ([K] 12.4(a)–(e); every change checked) [proved].** *There are $c_3>0$ (depending on $m$) and $C_9,n_2$ (depending on $m,\ell_0$) such that for $n\ge n_2$, $C_0\ge C_9$, $|\ell|\le\ell_0$ and every admissible family $(c_i,r_i)_{i\in I}$, with $\Lambda=C_0^{1/m}\log C_0$:*
$$\mathbb P^*\{\#(Y_\ell\cap\mathfrak B^+_{r_i}(c_i))\ge C_0r_i^{2m}\ \forall i\in I\}\le\prod_{i\in I}\exp(-c_3\Lambda r_i^4);\qquad\text{moreover }|Y_\ell|\le(10n)^m\text{ a.s.}\tag{3.1}$$
*Proof.* I went through §§2–7 of [K]. (1) *Charts.* $f^{c,O}-\ell=\varrho\,g_c$ on $\mathbb R^m$, $g_c(u)=P_{c,O}(u)-\ell(1+|u|^2/n)^{n/2}$, $0<\varrho\le1$. Points $y$ of a cap have a chart point $u\in\bar B(0,r)$ with $\psi_{c,O}(u)=y$ itself, $f^{c,O}(u)\ne\ell$, $\nabla f^{c,O}(u)=0$, and different peaks lie in different components of $\{g_c\ne0\}$, because $\psi_{c,O}$ is continuous.
(2) *Number.* Every component of $\{f_n\ne\ell\}$ is open, so it meets $\{x\cdot c>0\}\cup\{x\cdot c<0\}$ and contains the image of a component of $\{g_{\pm c}\ne0\}$. The polynomial $p=P_{c,O}^2-\ell^2(1+|u|^2/n)^n=g_c\cdot(P_{c,O}+\ell(1+|u|^2/n)^{n/2})$ has degree $\le2n$ and is a.s. not $0$; $\{p\ne0\}$ is dense and contained in $\{g_c\ne0\}$, so every component of $\{g_c\ne0\}$ contains one of $\{p\ne0\}$. [K] Lemma 1.1: $|Y_\ell|\le2(1+4n)^m\le(10n)^m$.
(3) *Growth.* $g_x$ is holomorphic for $|w|<\sqrt n$ and $|1+w\cdot w/n|^{n/2}\le e^{|w|^2/2}$, so $|g_x(w)|\le(M_x+|\ell|)e^{4|w|^2}$ for $|w|\le\alpha_0\sqrt n$; the Cauchy integrals in the proof of [K] Lemma 3.3(c) are over $|w|\le\sqrt D\le\alpha_0\sqrt n$, so this lemma holds for $g_x$ with $M_x+|\ell|$ in place of $M_x$. [K] Lemma 3.3(a), (b) concern second derivatives, which are the same for $f^{c,O}-\ell$. [K] Lemmas 3.1, 3.2 concern $f_n$ itself.
(4) *[K] Lemma 4.1* for chart points of $Y_\ell\cap\mathfrak B_r^+(c)$, with $M_*\ge M(\mathfrak B_r(c))+|\ell|$ and $G=\log(M_*/|f^{c,O}-\ell|)$: re-centring gives $f^{c,O}-\ell=(f^{\hat x,O'}-\ell)\circ T'$. Case 1 with $g_{\hat x}$ for $P$: $|f(y)-\ell|\le|g_{\hat x}(u)|$ because $\varrho\le1$, the count of the points with $|g_{\hat x}(u)|>2\tau$ uses only $|g_{\hat x}-T_D|\le\tau$, (1) and [K] Lemma 1.1 for $(T_D^2-\tau^2)(9\rho^2-|u|^2)$. The condition $D\le\alpha_0^2n$ needs $q\le(10n)^m$, so $c_0=\min(\frac1{18},\frac{\alpha_0^2}{10})$. Case 2: $f^{\hat x,O'}-\ell$ vanishes somewhere on $[u,u']$ and has gradient $0$ at $u$.
(5) *[K] Lemma 5.1, Corollary 5.2, Lemmas 6.1–6.4, Proposition 6.5* do not see the level: the first two are combinatorial, the others concern $\mathcal H$ and give a bound for the density of $(P_{c_i,O_i},\nabla P_{c_i,O_i})(x_{i,b})$ at *all* values. (6) *[K] Lemma 7.1* for $f_i-\ell$ with the hypothesis $M(\mathfrak B_{r_i}(c_i))+|\ell|\le M_i$: then $|f_i-\ell|\le M_i$ and $\|D^2f_i\|\le C_2'M_i$ on $\bar B(0,r_i)$; the density of $(f_i-\ell,\nabla f_i)(x_{i,b})$ is a translate of that of $(f_i,\nabla f_i)$; the proof does not change.
(7) *[K] Proposition 7.2.* $\alpha_i=\{M(\mathfrak B_{r_i}(c_i))+|\ell|>M_i\}\subset\{M(\mathfrak B_{r_i}(c_i))>\frac12M_i\}$ if $M_i=\exp(C_0^{1/m}r_i^2)\ge2\ell_0$; [K] Lemma 3.2(b) with $t_i=\frac12M_i\ge2C_1'r_i^m$ gives $\prod e^{-M_i^2/64}\le\prod e^{-\mathsf Y_i}$ for $C_0\ge C_9(m,\ell_0)$. The second estimate and the summation over $I'\subset I$ do not change. $\square$

**3.2 Proof of L3 for (K) [proved].** Let $\mathcal B\ne\varnothing$, $a\subset\bar B_d(c_a,R/\sqrt n)$, $E=\{\kappa_a\ge n_a\ \forall a\in\mathcal B\}$, $\kappa_a=\#(Y_\ell\cap a)$. *(The boxes are again deterministic. New points: overlaps; the centres $c_a$ may be close to each other or nearly antipodal, whereas (3.1) needs separated projective angles; so one works with double caps and keeps the fuller cap.)*
Fix $C_0\ge C_9(m,\ell_0)$ with $C_0\ge(10/\gamma_2^2)^m$, $128c_3\Lambda\ge\log2$, and put $\bar C_0=2\cdot4^{2m}k_0C_0$, $\mathcal B_0=\{a\in\mathcal B:n_a\ge\bar C_0R^{2m}\}$. Let first $n\ge n_2$. For $a\in\mathcal B_0$ let
$$\mathsf L(a,r)=\sum\{n_b:b\in\mathcal B_0,\ \delta(c_a,c_b)\le r/\sqrt n\},\qquad r_a=\max\{r\in R\,3^{\mathbb N_0}:\mathsf L(a,r)\ge\bar C_0r^{2m}\}\ (\ge R).$$
*Size.* On $E$, $\sum_{\mathcal B_0}n_b\le\sum_{\mathcal B_0}\kappa_b\le k_0|Y_\ell|\le k_0(10n)^m$ a.s. So either $\mathbb P^*(E)=0$ or $\bar C_0r_a^{2m}\le k_0(10n)^m$ for all $a\in\mathcal B_0$, that is $(4r_a)^{2m}\le(10n)^m/(2C_0)$, hence $4r_a\le\gamma_2\sqrt n$. Assume the latter.
*Selection.* Go through $\mathcal B_0$ in the order of decreasing $r_a$; select $a$ if $\delta(c_a,c_i)\ge4L(r_a+r_i)/\sqrt n$ for all $i$ selected before. Then $(c_i,4r_i)_{i\in I}$ is admissible, and so is $(\sigma_ic_i,4r_i)_{i\in I}$ for all signs $\sigma_i=\pm1$, because admissibility involves only projective angles.
*Load on $E$.* If $b\in\mathcal B_0$, $\delta(c_i,c_b)\le r_i/\sqrt n$ and $x\in b$, then $\delta(x,c_i)\le(R+r_i)/\sqrt n\le2r_i/\sqrt n$, and $2r_i\le\sqrt n$, so $x\in\mathfrak B_{4r_i}(c_i)$ by [K] (1.1). Every peak lies in at most $k_0$ of these sets, so
$$\#(Y_\ell\cap\mathfrak B_{4r_i}(c_i))\ge\mathsf L(i,r_i)/k_0\ge2C_0(4r_i)^{2m}.$$
Hence for every $i\in I$ one of the two caps $\mathfrak B^+_{4r_i}(\pm c_i)$ contains at least $C_0(4r_i)^{2m}$ points of $Y_\ell$. By (3.1) and a union bound over the $2^{|I|}$ choices of signs,
$$\mathbb P^*(E)\le2^{|I|}\prod_I\exp(-256c_3\Lambda r_i^4)\le\exp\Big(-128c_3\Lambda\sum_Ir_i^4\Big)\le\exp\Big(-128c_3\Lambda\big(\sum_Ir_i^{2m}\big)^{2/m}\Big).\tag{3.2}$$
*Covering.* Every $a\in\mathcal B_0$ has $i(a)\in I$ with $r_{i(a)}\ge r_a$, $\delta(c_a,c_{i(a)})\le8Lr_{i(a)}/\sqrt n$. With $r''\in R\,3^{\mathbb N}$, $8Lr_i\le r''<24Lr_i$ (so $r''>r_i$), maximality gives $\sum_{i(a)=i}n_a\le\mathsf L(i,r'')<\bar C_0r''^{2m}\le(24L)^{2m}\bar C_0r_i^{2m}$. So $\sum_{\mathcal B_0}n_a\le(24L)^{2m}\bar C_0\sum_Ir_i^{2m}$ and by (3.2) $\mathbb P^*(E)\le\exp(-c(\sum_{\mathcal B_0}n_a)^{2/m})$.
The sets of $\mathcal B\setminus\mathcal B_0$ are treated as in 2.3 ($\bar C_0R^{2m}$ in place of $\bar C_0R^m$). For $n<n_2$: $\sum_{\mathcal B}\kappa_a\le k_0(10n_2)^m$ and the claim holds for a large $C$, as in 2.3. $\blacksquare$

*Remark 3.3 (component counts).* If $a$ is a closed geodesic ball of radius $R/\sqrt n<\pi/2$ about $x$, it is the image under $\psi_{x,O}$ of a centred Euclidean ball, which is convex. By [K] Lemma 2.1(a) at level $\ell$ the number of components of $\{f_n=\ell\}$ contained in $a$ is at most $\kappa_a$. So L3 bounds the joint tails of the numbers of components in geodesic balls of radius $R/\sqrt n$, at every level, if every point lies in at most $k_0$ of the balls (for $\sqrt n\le2R/\pi$ all counts are bounded by a constant). Centres with $\delta(x_i,x_j)\ge2/\sqrt n$ satisfy this with $k_0=C_m(1+R)^m$ ([K] (1.2)), so this contains the statement on the sheet.

## 4. Proof of L1

[B] §8 at level $\ell$. $T\ge T_0$; for smaller $T$ enlarge $C$. (G5) and the cubes $\mathsf U_j$, $\mathsf U_j^-$, $\mathcal Q_j$, $\mathcal D_j$ do not change; "regular" is 1.4; $\mathsf n(f_j;\sigma)$ is replaced by $\mathsf n(f_j-\ell;\sigma)$, the number of components of $Z(f_j|_{\operatorname{aff}\sigma}-\ell)$ contained in $\sigma$.
*Topology.* [B] Lemma 8.2 for $f-\ell$: at most $\mathsf n(f_j-\ell;K)$ components $U$ of $\{f\ne\ell\}$ satisfy $U\subset\psi_j(\operatorname{int}K)$, and at most $2^m+\sum_{1\le\dim\sigma\le m-1}\mathsf n(f_j-\ell;\sigma)$ of them meet $\psi_j(\partial K)$.
*Good tiles.* Tile $j$ is $\mu$-good for $a$ if for no $K\in\mathcal D_j$, face $\sigma$ of $K$ ($\dim\ge1$), $y\in\overline{\sigma^+}$ one has $|a_j(y)-\ell|\le2\mu$ and $|\nabla(a_j|_{\operatorname{aff}\sigma})(y)|\le8\mu$. If $j$ is $\mu$-good for $a$, $f=a+h$ and $|h_j|<\mu$, $|\nabla h_j|<4\mu$ on $\mathsf U_j^{+1}$ ("$h$ is small on $j$"), then [B] Lemma 8.3 with $u=f_j|_{\operatorname{aff}\sigma}-\ell$, $g=-h_j$ gives $\mathsf n(f_j-\ell;\sigma)\le\mathsf n(a_j-\ell;\sigma^+)$ for all $\sigma$. With
$$\mathsf R_j(f)=\sum_{K\in\mathcal D_j}\Big(2^m+\sum_{\dim\sigma\ge1}\mathsf n(f_j-\ell;\sigma)\Big),\qquad\mathsf B_j(a)=2^m|\mathcal D_j|+\sum_{K\in\mathcal D_j}\ \sum_{(K,\sigma)\ne(\mathsf U_j^-,\mathsf U_j^-)}\mathsf n(a_j-\ell;\sigma^+)$$
and $\mathsf n_j(f)$ the number of peaks of $f-\ell$ assigned to $j$, [B] (8.1)–(8.3) hold: $\mathsf n_j(f)\le\mathsf R_j(f)$; $\mathsf R_j(f)\le\mathsf n(a_j-\ell;\operatorname{int}\mathsf U_j)+\mathsf B_j(a)$ for good $j$ and small $h$; $\sum_j\mathsf n(a_j-\ell;\operatorname{int}\mathsf U_j)\le N(a-\ell)$.
*Means.* (8.4) $\mathbb EN(F-\ell)\le C_NV$: every component of $\{F\ne\ell\}$ contains a critical point of $F$ (the maximum of $|F-\ell|$), [B] Lemma 5.5(v), and 1.1. (8.5) $\mathbb E\mathsf B_j(F)\le Cs^{m-1}$: for $\dim\sigma\ge2$, $\mathsf n(a_j-\ell;\sigma^+)$ is at most the number of critical points of $a_j|_{\operatorname{aff}\sigma}$ in $\sigma^+$; for $\dim\sigma=1$ at most this number plus one (Rolle). Critical points do not depend on $\ell$, so $C_N$ and $C$ are those of [B].
*Perturbations.* [B] (8.6) concerns $h\in H$ only: at most $C_{17}\|h\|^2/\mu^2$ tiles have $h$ not small.
*Choice of the parameters* as in [B] 8.7 ($0<\eta\le1$, $p=\eta/(C_N+\eta)$): $s$; the cells $\mathcal C$, $M_0$ from 2.2 for $\eta/C_{18}$ and level $\ell$, $M\ge C(s)M_0$; $\beta=\eta/M$; $\mu$ with $\mathbb P\{j\text{ not }\mu\text{-good for }F\}\le\frac p4\beta$ by 1.2 (iii$_\ell$); $\epsilon_1$ with $C_{17}\epsilon_1^2V/\mu^2\le\beta|J|$; $T_0$. Let $\mathcal A$ be the set of regular $a\in H$ with
(A1) $N(a-\ell)\le\mathbb EN(F-\ell)+\eta V$; (A2) $\sum_j\mathsf B_j(a)\le\eta V$; (A3) at most $\beta|J|$ tiles are not $\mu$-good for $a$. By Markov's inequality $\mathbb P\{F\in\mathcal A\}\ge p/2$. By the Gaussian isoperimetric inequality $F\in\mathcal A+\epsilon_1V^{1/2}B_H$ outside an event of probability $\le e^{-\epsilon_1^2V/8}$ (large $T$).
*Conclusion.* Let $F=a+h$ be regular, $a\in\mathcal A$, $\|h\|^2\le\epsilon_1^2V$, and let $\sum_{\mathcal C}(\kappa_{a'}-M_0)_+<\eta V/C_{18}$ (true outside an event of outer probability $\le Ce^{-cV^{2/m}}$ by 2.2). At most $2\beta|J|$ tiles are not good for $a$ or have $h$ not small, and $\mathsf n_j\le\min(\mathsf R_j(F),M)+(\mathsf n_j-M)_+$. So
$$\Omega(F-\ell)=\sum_j\mathsf n_j(F)\le N(a-\ell)+\sum_j\mathsf B_j(a)+2\beta M|J|+\sum_j(\mathsf n_j-M)_+\le\mathbb EN(F-\ell)+5\eta V,$$
and $N(F-\ell)\le\Omega(F-\ell)+m-1$ by 1.1. Hence $\mathbb P\{N(F-\ell)\ge\mathbb EN(F-\ell)+6\eta V\}\le Ce^{-cV^{2/m}}+e^{-\epsilon_1^2V/8}\le C'e^{-c'T^2}$. Choose $\eta$ with $6\eta V\le\varepsilon T^m$. $\blacksquare$

*Remark 4.1 (nodal domains).* The same bound holds for $\Omega(f_T-\ell)$, since $\Omega-1\le N\le\Omega+m-1$.
*Remark 4.2 (case (R), not a claim of the brief).* The same changes apply to stationary fields with (E$_R$): $\mathbb P\{N(F-\ell;R)\ge\mathbb EN(F-\ell;R)+\varepsilon R^m\}\le Ce^{-cR^2}$, and $\mathbb EN(F-\ell;R)\le\nu(\ell)R^m$ by superadditivity.

## 5. Proof of L2

Objects of §4. Two further deterministic facts, for a regular function $a$ (1.4).

**5.1 [proved].** $\displaystyle N(a-\ell)\le\sum_j\mathsf n(a_j-\ell;\mathsf U_j^-)+\sum_j\mathsf B_j(a).$
*Proof.* The sets $\psi_j(K)$, $K\in\mathcal D_j$, $j\in J$, cover $X$ and the open sets $\psi_j(\operatorname{int}K)$ are disjoint. So a component $\Gamma$ of $Z(a-\ell)$ either lies in one of the sets $\psi_j(\operatorname{int}K)$ or meets some $\psi_j(\partial K)$. *First case:* $\Gamma'=(\psi_j|_K)^{-1}(\Gamma)$ is a compact connected subset of $\operatorname{int}K$, relatively open in $Z(a_j-\ell)$ ($\psi_j$ is a diffeomorphism near $K$), so it is a component of $Z(a_j-\ell)$ contained in $K$: at most $\mathsf n(a_j-\ell;K)$ such $\Gamma$ for each $K$.
*Second case:* let $\sigma$ be a face of $K$ of minimal dimension with $\Gamma\cap\psi_j(\sigma)\ne\varnothing$. As $a_j\ne\ell$ at the vertices, $1\le\dim\sigma\le m-1$. Let $y\in\sigma$, $\psi_j(y)\in\Gamma$, and let $\Gamma_\sigma$ be the component of $Z(a_j|_{\operatorname{aff}\sigma}-\ell)$ containing $y$ (the point $y$ itself if $\dim\sigma=1$). $\psi_j$ is defined on all of $\mathbb R^m$, so $\psi_j(\Gamma_\sigma)$ is a connected subset of $Z(a-\ell)$ that meets $\Gamma$: $\psi_j(\Gamma_\sigma)\subset\Gamma$. The relative boundary of $\sigma$ consists of faces of smaller dimension, so by minimality $\Gamma_\sigma$ misses it; being connected and containing a point of $\operatorname{relint}\sigma$, $\Gamma_\sigma\subset\operatorname{relint}\sigma$. $\Gamma$ is determined by $(\sigma,\Gamma_\sigma)$: at most $\sum_{1\le\dim\sigma\le m-1}\mathsf n(a_j-\ell;\sigma)$ such $\Gamma$ for each $K$.
Sum over $K\in\mathcal D_j$ and $j$; all terms except $\mathsf n(a_j-\ell;\mathsf U_j^-)$ are contained in $\mathsf B_j(a)$, since $\sigma\subset\sigma^+$. $\square$

**5.2 [proved].** *If $j$ is $\mu$-good for $a$ and $h$ is small on $j$, then $\mathsf n(a_j-\ell;\mathsf U_j^-)\le\mathsf n(a_j+h_j-\ell;\operatorname{int}\mathsf U_j)$. For every $f$ with regular level $\ell$ and every $J'\subset J$: $N(f-\ell)\ge\sum_{j\in J'}\mathsf n(f_j-\ell;\operatorname{int}\mathsf U_j)$.*
*Proof.* [B] Lemma 8.3 with $u=a_j-\ell$, $g=h_j$, $\sigma=\mathsf U_j^-$; goodness (for $K=\sigma=\mathsf U_j^-$) says that no $y\in\sigma^+$ has $|u(y)|\le\mu$ and $|\nabla u(y)|\le4\mu$; and $(\mathsf U_j^-)^+\subset\operatorname{int}\mathsf U_j$. Second claim: $\psi_j$ maps $\operatorname{int}\mathsf U_j$ diffeomorphically onto open sets that are disjoint for different $j$, so components of $Z(f_j-\ell)$ contained in $\operatorname{int}\mathsf U_j$ go to different components of $Z(f-\ell)$. $\square$

**5.3 A set of probability bounded below.** Let $0<\eta\le1$. By 1.1, $N(F-\ell)\le C_3'V$ a.s. with a constant $C_3'\ge1$. So $\mathbb EN(F-\ell)\le(\mathbb EN(F-\ell)-\eta V)+C_3'V\,\mathbb P\{N(F-\ell)\ge\mathbb EN(F-\ell)-\eta V\}$ if $\mathbb EN(F-\ell)\ge\eta V$ (otherwise the event is certain), and
$$\mathbb P\{N(F-\ell)\ge\mathbb EN(F-\ell)-\eta V\}\ge p':=\eta/C_3'.\tag{5.1}$$
Choose, in this order: $s\ge8$ with $\mathbb E\sum_j\mathsf B_j(F)\le C's^{-1}V\le\frac{p'}4\eta V$ and $|J|\le V$; $M\in\mathbb N$ with $|J|C(s)/M\le\frac{p'}4\eta V$, $C(s)$ from 2.4; $\beta=\eta/M$; $\mu\in(0,1]$ with $\mathbb P\{j\text{ is not }\mu\text{-good for }F\}\le\frac{p'}4\beta$ for all $j$ and $T\ge T_0(s)$ (1.2); $\epsilon_1>0$ with $C_{17}\epsilon_1^2V/\mu^2\le\beta|J|$ (possible as $|J|\ge cs^{-m}V$); $T_0$. Let $\mathcal A'$ be the set of regular $a\in H$ with
(A1$'$) $N(a-\ell)\ge\mathbb EN(F-\ell)-\eta V$; (A2) $\sum_j\mathsf B_j(a)\le\eta V$; (A3) at most $\beta|J|$ tiles are not $\mu$-good for $a$; (A4) $\sum_j(\mathsf n(a_j-\ell;\operatorname{int}\mathsf U_j)-M)_+\le\eta V$.
(A2), (A3), (A4) fail with probability at most $\frac{p'}4$ each by Markov's inequality; for (A4) use $(x-M)_+\le x^2/M$ and 2.4. With (5.1), $\mathbb P\{F\in\mathcal A'\}\ge p'/4$, for all $T\ge T_0$.

**5.4 Conclusion.** By the Gaussian isoperimetric inequality $\mathbb P_*\{F\in\mathcal A'+\epsilon_1V^{1/2}B_H\}\ge\Phi(\Phi^{-1}(p'/4)+\epsilon_1V^{1/2})\ge1-e^{-\epsilon_1^2V/8}$ as soon as $\epsilon_1V^{1/2}\ge2|\Phi^{-1}(p'/4)|$. Let $F=a+h$ be regular with $a\in\mathcal A'$, $\|h\|^2\le\epsilon_1^2V$, and let $J_{\rm bad}$ be the set of tiles that are not $\mu$-good for $a$ or on which $h$ is not small; $|J_{\rm bad}|\le2\beta|J|$ by (A3), (8.6). By 5.2, 5.1, (A1$'$), (A2), (A4) and $\beta M=\eta$, $|J|\le V$,
$$N(F-\ell)\ \ge\sum_{j\notin J_{\rm bad}}\mathsf n(F_j-\ell;\operatorname{int}\mathsf U_j)\ \ge\sum_{j\notin J_{\rm bad}}\mathsf n(a_j-\ell;\mathsf U_j^-)\ \ge\ N(a-\ell)-\sum_j\mathsf B_j(a)-\sum_{j\in J_{\rm bad}}\mathsf n(a_j-\ell;\operatorname{int}\mathsf U_j)$$
$$\ge\ \mathbb EN(F-\ell)-\eta V-\eta V-\Big(2\beta|J|M+\sum_j(\mathsf n(a_j-\ell;\operatorname{int}\mathsf U_j)-M)_+\Big)\ \ge\ \mathbb EN(F-\ell)-5\eta V.$$
So $\mathbb P\{N(F-\ell)<\mathbb EN(F-\ell)-5\eta V\}\le e^{-\epsilon_1^2V/8}$ for $T\ge T_0$. Choose $\eta\le1$ with $5\eta V<\varepsilon T^m$; $V\asymp T^m$; for $T<T_0$ enlarge $C$. $\blacksquare$

*Remarks.* (a) No covariance decay, no spectral split, no limit field and no law of large numbers is used; the only non-elementary input is the uniform integrability 2.4. The proof gives the lower tail at the speed of the volume for all coefficients of the class, also where $\mathbb EN(f_T)/T^m$ has no limit. (b) For $\ell=0$ and flat coefficients this is a second proof of the lower tails in (13) and (19) ($V=0$, $\mathbb T^m$ and $\mathbb S^m$). (c) L1 and L2 together: $\mathbb P\{|N(f_T-\ell)-\mathbb EN(f_T-\ell)|\ge\varepsilon T^m\}\le Ce^{-cT^2}$; for $m=2$ this is the natural speed in both directions, at every level.

## 6. Means at level ℓ for the flat ensembles (used only in the text for the sheet)

Let $\mathfrak F$ be a stationary field on $\mathbb R^m$ satisfying (E$_R$) and $\nu(\ell):=\sup_{b>0}b^{-m}\mathbb E\mathsf n(\mathfrak F-\ell;(0,b)^m)=\lim_{b\to\infty}$ (superadditivity and stationarity, as in [K] Lemma 12.4), finite by [B] Lemma 5.5(v): the mean number of components of $\{\mathfrak F=\ell\}$ per unit volume.

**Proposition M [proved].** *Let $f_T$ be one of the ensembles of items (13), (14) or of item (19) with $V=0$ on $\mathbb T^m$, $\mathbb S^m$ ($0\le\alpha<1$), normalized to variance $1$, and $\mathfrak F$ its limit field (spectral density constant on the cube, the ball or the annulus, total mass $1$). Then $\mathbb EN(f_T-\ell)=(\nu(\ell)+o(1))\operatorname{vol}(M)T^m$ for every $\ell\in\mathbb R$.* (The same on $\mathbb T^m$ for $g_T(k)=g(k/T)$, $g$ as in [B] Corollary 1(ii).)
*Proof.* For large $T$ these ensembles satisfy (E$_T$), (E$_S$) with fixed constants. *Local limit.* For every $x\in X$ the field $F\circ\chi_x$ converges in law in $C^2_{loc}(\mathbb R^m)$ to $\mathfrak F$, uniformly in $x$ (its law does not depend on $x$, by translation resp. rotation invariance): it is tight in $C^2$ by [B] (2.3) (the same proof gives this bound on every ball $\{|s|\le S\}$, with a constant depending on $S$), and the covariances converge: on $\mathbb T^m$ they are Riemann sums ([B] Lemma 11.1); on $\mathbb S^m$ the covariance at two points at angle $\theta$ is $D_T^{-1}\sum_j\dim H_j\,G_j(\cos\theta)$, the sum over the band,
and with $T\theta\to|w|$ the Mehler–Heine formula (G. Szegő, *Orthogonal Polynomials*, AMS 1975, Theorem 8.1.1, checked in the source: $j^{-\alpha}P_j^{(\alpha,\beta)}(\cos\frac zj)\to(\frac z2)^{-\alpha}J_\alpha(z)$ for all real $\alpha,\beta$, uniformly in bounded regions; here $\alpha=\beta=\frac m2-1$) $G_j(\cos(z/j))\to\Gamma(\frac m2)(2/z)^{\frac m2-1}J_{\frac m2-1}(z)$, locally uniformly in $z$, together with $|G_j|\le1$, $\dim H_j\sim\frac{2j^{m-1}}{(m-1)!}$, gives the Fourier transform of the normalized Lebesgue measure on $\{\alpha\le|\xi|\le1\}$.
*Tiles.* Fix $s\ge8$. By (8.3) and 5.1, $0\le N(F-\ell)-\sum_j\mathsf n(F_j-\ell;\operatorname{int}\mathsf U_j)\le\sum_j\mathsf B_j(F)$, so by (8.5)
$$\Big|\mathbb EN(F-\ell)-\sum_j\mathbb E\mathsf n(F_j-\ell;\operatorname{int}\mathsf U_j)\Big|\le Cs^{-1}V.$$
Let $y_j$ be the centre of $\mathsf U_j$, $A_j=D(\Phi_{\psi_j(y_j)}\circ\psi_j)(y_j)$; its singular values lie in a fixed compact subset of $(0,\infty)$, and $\Phi_{\psi_j(y_j)}\circ\psi_j(y_j+y)=A_jy+O(s^2/T)$ in $C^2$ for $|y|\le2\sqrt ms$ (on the torus $A_j=I$). Along any sequence $T\to\infty$, $j=j_T$ with $A_{j_T}\to A_*$ (and $s_T\to s_*$) the fields $F_j(y_j+\cdot)$ converge in law in $C^2$ on compact sets to $\mathfrak F\circ A_*$; realize this almost surely. The limit has almost surely no point with value $\ell$ and gradient $0$ (bounded density, as in 1.2).
So [B] Lemma 8.3 (for $u=F_j(y_j+\cdot)-\ell$, resp. $u=\mathfrak F\circ A_*-\ell$, and $g$ the difference) gives a.s. for large $T$, with $q(b)=(-\frac b2,\frac b2)^m$,
$$\mathsf n(\mathfrak F\circ A_*-\ell;q(s_*-1))\le\mathsf n(F_j-\ell;\operatorname{int}\mathsf U_j)\le\mathsf n(\mathfrak F\circ A_*-\ell;q(s_*+1)).$$
By 2.4 the middle terms are uniformly integrable, so limits of their expectations lie between $\mathbb E\mathsf n(\mathfrak F-\ell;A_*q(s_*-1))$ and $\mathbb E\mathsf n(\mathfrak F-\ell;A_*q(s_*+1))$. The latter is $\le\nu(\ell)|\det A_*|(s_*+1)^m$ ([K] Lemma 12.4(ii); the proof is superadditivity). The former is $\ge(\nu(\ell)-\omega(s))|\det A_*|s_*^m$ with $\omega(s)\to0$ as $s\to\infty$, uniformly in $A_*$: put disjoint cubes of side $\sqrt s$ into $A_*q(s_*-1)$; they fill it up to a proportion $O(s^{-1/2})$.
Since $v(Q_j)=|\det A_j|s_T^m(1+O(s/T))$ and $\sum_jv(Q_j)=V$, summation over $j$ gives $\limsup_T|\mathbb EN(F-\ell)/V-\nu(\ell)|\le\omega(s)+Cs^{-1}$ (with another $\omega$). Let $s\to\infty$. $\square$

**Corollary.** For these ensembles, every $\ell$ and $\varepsilon>0$: $\mathbb P\{|N(f_T-\ell)-\nu(\ell)\operatorname{vol}(M)T^m|>\varepsilon T^m\}\le Ce^{-cT^2}$ for all $T\ge1$ with non-empty band; the lower tail alone has probability $\le Ce^{-cT^m}$.

## 7. Complete list of the changes

**[B].** §0.1, §1 (ensembles, $H$, natural units): none. §2: (G1)–(G3), the choice of $A$, (2.1)–(2.3): none; (G4) → 1.1, same $C_3$. §3, §9: (G1)–(G3), (G5): none; (G4) → 1.1. §4: Lemma 4.1 none; Lemmas 4.0, 4.2–4.4 are applied to $F\circ\chi_c-\ell$ (1.3). §5: Lemmas 5.1–5.4 none; Lemma 5.5(iii) and the first claim of (iv) → 1.2; (i), (ii), (v), second claim of (iv) none.
§6: Lemma 6.1 none; Proposition 6.2 → 2.1 (values shifted by $\ell$; $\mathsf M_i\le\mathsf M^0_i+|\ell|$; factor $\frac14$ and $C_0\ge C_0^{**}(\mathfrak p,\ell_0)$ in Step 3). §7: $\mathcal P\to\mathcal P_\ell$, $C_0\ge C_0^{**}(\mathfrak p,\ell_0)$ (2.2); 7.4 → 2.3. §8: definition of regular (1.4); $f\to f-\ell$ in 8.1–8.5; Lemma 8.3, (8.6) none; (A1) for $N(a-\ell)$; $M_0,\mu$ depend on $\ell_0$ (§4). §11 → §6.
**[K].** §1: (T3) for the level $\ell$ (bounded density). §2: $Y\to Y_\ell\subset\mathbb S^m$, $|Y_\ell|\le(10n)^m$. §3: Lemma 3.3(c) for $g_x$. §4: $c_0=\min(\frac1{18},\frac{\alpha_0^2}{10})$, $M_*\ge M+|\ell|$. §§5, 6: none. §7: $f_i-\ell$, $M_i\ge2\ell_0$. §9 → 3.2. (This agrees with [K] 12.4(a)–(e).)

## 8. Text for the sheet

(`code_blind_L/apply_sheet_text.py` applies exactly this text to a copy of the sheet: variant 8.4$'$ by default, 8.4 with the option `--with-M`.) Sheet `problems/N095-*/problem.tex`, version with md5 c324c125133ad5f7781a9bbb24040cc8. Every replaced passage occurs there exactly once. The text uses only macros of the preamble; in a copy under `/tmp` the sheet compiles with these changes without errors, undefined references or overfull boxes (three versions: with 8.4, with 8.4$'$, and with the optional paragraph 8.7). Sentences not mentioned stay as they are.

**8.1 Item (27), from "For $m=2$ this is the natural speed $n^{m/2}$, and with (8)" to "for Kostlan's ensemble on $\mathbb S^2$."** — the two-sided statement at every level. This needs no new proof: the upper tail at every level is in (27), the lower tail is (17) with $U=\mathbb S^2$ and $\kappa=\nu_{BF}(\ell)-\varepsilon/(4\pi)$ (nothing to prove if $\kappa\le0$; for $n<n_0$ enlarge $C$).

```latex
For $m=2$ this is the natural speed $n^{m/2}$, and with (17), applied with $U=\mathbb S^2$, it gives at every level $\ell$
\[
\P\bigl\{\bigl|N(f_n-\ell)/n-4\pi\nu_{BF}(\ell)\bigr|>\varepsilon\bigr\}\le Ce^{-cn}\qquad(m=2,\ n\ge1),
\]
which for $\ell=0$ is the statement of part (b) for Kostlan's ensemble on $\mathbb S^2$.
```

**8.2 Item (27), from "The counts in separated discs have joint tails" to "about $x_i$ satisfy"** (the display after it and the words "for $m=2$ these are joint exponential tails" do not change) — L3 for (K) with Remark 3.3; it contains the old statement.

```latex
The counts in small balls have joint tails, at every level and without any separation of the balls: for all $\ell\in\R$, $R\ge1$ and
$k_0\in\N$ there are $c,C>0$, depending only on $m$, $\ell$, $R$ and $k_0$, such that for all $n\ge1$, all $x_1,\dots,x_k\in\mathbb S^m$ for which every
point of $\mathbb S^m$ lies in at most $k_0$ of the geodesic balls of radius $R/\sqrt n$ about $x_1,\dots,x_k$, and all integers
$\kappa_1,\dots,\kappa_k\ge1$, the numbers $X_i$ of components of $\{f_n=\ell\}$ contained in the ball about $x_i$ satisfy
```

**8.3 Item (28), the title** (from `\emph{Part (b): the upper tail for` to `Let`).

```latex
\emph{Part (b): the trigonometric and band-limited ensembles, at every level: the upper tail at speed $T^2$, the natural speed in dimension two,
and the lower tail at speed $T^m$.} Let
```

**8.4 Item (28), from "$\mathbb S^m$, $0\le\alpha<1$. For every $\varepsilon>0$" to "of nodal domains."** — L1, L2, Remark 4.1, Proposition M. The next sentence ("Similarly, for a stationary Gaussian field on ...", level $0$) does not change; at other levels it is Remark 4.2, which is not among the claims.

```latex
$\mathbb S^m$, $0\le\alpha<1$. For $\ell\in\R$ let $N(f_T-\ell)$ be the number of components of $\{f_T=\ell\}$. For every $\ell\in\R$ and
$\varepsilon>0$ there are $c,C>0$, depending only on $m$, $\ell$, $\varepsilon$ and the constants above, such that for all $T\ge1$
\begin{gather*}
\P\{N(f_T-\ell)\ge\E N(f_T-\ell)+\varepsilon T^m\}\le Ce^{-cT^2},\\
\P\{N(f_T-\ell)\le\E N(f_T-\ell)-\varepsilon T^m\}\le Ce^{-cT^m}.
\end{gather*}
For $m=2$ both speeds are the natural speed $T^m$. Let now $f_T$ be one of the ensembles of (13), (14) and (19) just named, multiplied by a
constant so that $f_T(x)$ has variance one, let $F$ be the stationary field on $\R^m$ in the definition of its Nazarov--Sodin constant $\nu_B$ or
$\nu_\alpha$, and let $\nu(\ell)$ be the mean number of components of $\{F=\ell\}$ per unit volume, so that $\nu(0)$ is $\nu_B$ or $\nu_\alpha$. Then
$\E N(f_T-\ell)=(\nu(\ell)+o(1))\operatorname{vol}(M)T^m$, and
\[
\P\{|N(f_T-\ell)-\nu(\ell)\operatorname{vol}(M)T^m|>\varepsilon T^m\}\le Ce^{-cT^2}
\]
for all $T\ge1$ for which the band is non-empty. So for $m=2$ part (b) holds, at every level and at the natural speed, for random trigonometric
polynomials on $\mathbb T^2$ and for the band-limited ensembles on $\mathbb T^2$ and $\mathbb S^2$. The same holds for the number
of components of $\{f_T\ne\ell\}$, for $\ell=0$ the number of nodal domains.
```

**8.4$'$ Variant of 8.4 that uses only L1, L2 and what is already on the sheet** (to be taken as long as Proposition M, which is not among the claims L1–L3, has not been checked by somebody else).

```latex
$\mathbb S^m$, $0\le\alpha<1$. For $\ell\in\R$ let $N(f_T-\ell)$ be the number of components of $\{f_T=\ell\}$. For every $\ell\in\R$ and
$\varepsilon>0$ there are $c,C>0$, depending only on $m$, $\ell$, $\varepsilon$ and the constants above, such that for all $T\ge1$
\begin{gather*}
\P\{N(f_T-\ell)\ge\E N(f_T-\ell)+\varepsilon T^m\}\le Ce^{-cT^2},\\
\P\{N(f_T-\ell)\le\E N(f_T-\ell)-\varepsilon T^m\}\le Ce^{-cT^m}.
\end{gather*}
For $m=2$ both speeds are the natural speed $T^m$: at every level the number of components concentrates exponentially around its mean, at the natural
speed, for every ensemble of this class on $\mathbb T^2$ and $\mathbb S^2$. Let $\nu$ be the Nazarov--Sodin constant $\nu_B$ or $\nu_\alpha$ of the
ensembles of (13), (14) and (19) just named. For these, with (13) and (19),
\[
\P\{|N(f_T)-\nu\operatorname{vol}(M)T^m|>\varepsilon T^m\}\le Ce^{-cT^2}
\]
for all $T\ge1$ for which the band is non-empty. For $m=2$ this is the natural speed $T^m$, in both directions: part (b) holds for random trigonometric
polynomials on $\mathbb T^2$ and for the band-limited ensembles on $\mathbb T^2$ and $\mathbb S^2$. The same holds for the number
of components of $\{f_T\ne\ell\}$, for $\ell=0$ the number of nodal domains.
```

**8.5 Item (28), from "\emph{Joint tails.}" to "(outer probability)."** (the last sentence, "For $m\ge3$ the same holds with the right side ...", does not change) — L3 for (T), (S).

```latex
\emph{Joint tails.} Let $\ell\in\R$, $R\ge1$, $k_0\in\N$, and choose in every component of $\{f_T\ne\ell\}$ a point where $|f_T-\ell|$ is maximal, a
\emph{peak}. Let $\mathcal B$ be a finite family of sets $a\subset M$, each contained in a geodesic ball of radius $R/T$, such that every point of $M$
lies in at most $k_0$ of them; no separation of the sets is needed. For $m=2$ the numbers $\kappa_a$ of peaks in the sets $a$ satisfy
$\P\{\kappa_a\ge n_a\ \forall a\in\mathcal B\}\le\prod_{a\in\mathcal B}Ce^{-cn_a}$ for all $T\ge1$ and all integers $n_a\ge1$ (outer probability), where
$c,C$ depend only on $m$, $\ell$, $R$, $k_0$ and the constants of the ensemble.
```

**8.6 "Still open"**: "for $V\ne0$, for windows and at non-zero levels" becomes "for $V\ne0$ and for windows" (one line changes).

```latex
for the band-limited ensembles of (19): the upper tail on other manifolds, for $V\ne0$ and for windows, the optimality of the speed $D_T$ in (19) for $0<\alpha<1$ and for
```

**8.7 Optional, for the paragraph with the proofs of (27), (28)** (I have not read that paragraph; it is not in my list of allowed items, and it or the summary at the top of the sheet may still say "level $0$"):

```latex
At a level $\ell\ne0$ the argument for the upper tail in (28) is applied to $f_T-\ell$: this is still a trigonometric (spherical) polynomial of
the same degree, the bounds for the densities of $(f_T,\nabla f_T)$ hold at all values, and the local suprema grow by at most $|\ell|$. For the lower tail, the
bound $O(T^m)$ for the number of components shows that $N(f_T-\ell)\ge\E N(f_T-\ell)-\eta T^m$ with probability at least $c\eta$. Start Gaussian
isoperimetry from this event: after a shift of norm at most $\epsilon_1T^{m/2}$ in the Cameron--Martin space the components contained in one cube of side
$s/T$ survive for all but a small proportion of the cubes, by the stability of regular level sets, and the counts in the exceptional cubes are
controlled by their second moments, which are finite by the joint tails for one set. For Kostlan's ensemble the balls in the proof of the joint tails
are chosen from the given numbers $\kappa_i$ and have separated projective centres, and in each pair of antipodal caps the one with more peaks is used.
```

## 9. Checks, literature

*Numerics* (`code_blind_L/levels_check.py`, output `levels_check.out`, 45 s on one core; evidence only). $m=2$, torus, flat bands $\alpha=0,\frac12$, $T=8,16,32$, levels $0,\frac12,1,2$, 1200 fields: no violation of $0\le N-\Omega+1\le2$ (1.1) and of $\sum_j(\text{components inside tile }j)\le N\le\sum_j(\ldots)+\#(\text{zeros on the sides of the tiles})$ (5.1, 5.2). The means $\mathbb EN/(2\pi T)^2$ stabilize (for $\alpha=0$: $0.0030,0.0071,0.0096,0.0043$ at the four levels), and the standard deviation of $N/(2\pi T)^2$ times $T$ stays between $0.006$ and $0.011$ at every level and every $T$.
The number of peaks in one disc of radius $6/T$ ($T=16$, $\ell=\frac12$, 4000 discs): $\mathbb P\{\kappa\ge1,2,3\}\approx0.65,0.17,0.013$, never more than $3$.

*Degenerate cases considered.* $\{f=\ell\}=\varnothing$ ($N=0$, $\Omega=1$); $f\equiv\ell$ (no peaks); $\mathbb EN(f_T-\ell)<\eta V$ in 5.3; balls of radius $R/T$ larger than the manifold (then $\mathcal B_0=\varnothing$ or $E$ is empty in 2.3); equal or antipodal centres $c_a$ in 3.2; $\ell=0$ for (K), where peaks come in antipodal pairs (double caps); components that are not contractible or not contained in one tile (they meet some $\psi_j(\partial K)$ and are counted in $\mathsf B_j$).

*Imported theorems.* Those of [B] and [K]; in addition the Mehler–Heine formula (only in §6) and Skorokhod's representation theorem (only in §6). The Gaussian isoperimetric inequality is used as in [B] 8.7, here in the finite-dimensional space $H$.

*Literature (three web searches, 17:38 PT).* Exponential concentration of the number of components is known for Laplace eigenfunctions only, at level $0$: Nazarov–Sodin (Amer. J. Math. 2009, arXiv:0706.2409), Rozenshein (arXiv:1604.00638), Lakshmi Priya (arXiv:2012.10302). Beliaev–McAuley–Muirhead (arXiv:2303.07823v2, after (3)) write about the variance bound that Lakshmi Priya deduces from exponential concentration at level $0$ for the random plane wave: "the proof does not extend to general levels/fields".
At all levels there are central limit theorems (Beliaev–McAuley–Muirhead, arXiv:2205.09085) and weaker concentration for stationary fields with decaying covariance (McAuley, arXiv:2601.04002), which do not cover the sharp bands. Nothing found implies L1, L2 or L3. **L1–L3: new as far as we can tell.**
*Credits.* The use of isoperimetry and stability of components goes back to Nazarov and Sodin (2009). Finiteness of all moments of the number of critical points, which could replace 2.4 where uniform non-degeneracy is available: Gass–Stecconi (arXiv:2305.17586), Ancona–Letendre (arXiv:2307.10659). Everything on peaks is from [B] and [K], with the credits given there.

*Not claimed.* The natural speed $T^m$ or $n^{m/2}$ of the upper tail for $m\ge3$; lower bounds for the tails at levels $\ell\ne0$; other manifolds, $V\ne0$, windows; ensembles with degrees of one parity.
