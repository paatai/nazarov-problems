# Blind reconstruction O (fifteenth pass, level 1) — reflectionless-products (N060)

Curated by Paata Ivanisvili

## Verdicts

| Statement | Verdict |
|---|---|
| R1 (atom identities) | PROVED |
| R2 (one-sided empty intervals give (H1-loc)) | PROVED (the hypothesis $x\in A'$ is not needed: the proof works at every $x$ with $\inf S<x<\sup S$) |
| R3 (one-sided gap law with $\kappa_\beta w/C_*$) | PROVED (own route: pinned discrete window problem + semi-discrete "released" problem in which the atom's mass is a continuum piece) |
| R4 (a),(b) ((H1-loc) away from the ends of the support) | PROVED (from R2 + R3, Proposition FE, Theorem IP*) |

No correction is needed. Level 1 (statements only). Nothing marked † or ‡ is used.

**Black boxes used** (all unmarked, `paper/reflectionless-products/main.tex`, version 12; Section 19 numbering = shared
theorem/equation counter): definitions of §1.2 ($k$, admissible point, $W_\nu$, (H1)); window, $W^\Omega$ (`eq:WOmega`),
$\Gamma_\Omega$ (`eq:Gamma`); Proposition WI (`prop:WI`) only for good windows (endpoints of finite upper density); Theorem IP*
(`thm:IPs`); Proposition FE (`prop:FE`); Lemma 19.1 (`lem:goodwindow`) (a),(b); Proposition 19.5 (`prop:windowdiscrete`)
(a),(c); Theorem 19.9 (`thm:mergewindow`); Lemma 19.11 (`lem:windoweq`) (a)–(d); Theorem 19.12 (`thm:densitywindow`), its
constant $C_*$ and the objects $\delta,u_1,u_2,\mathcal U,K_{\rm eq}$ defined in its proof, and the standard partitions $\mathcal P_n$
of §19.5 (`subsec:densitywindow`).
Not used: Theorem 19.13, Corollary 19.14, Theorem T*, Remark 19.16 (†, the one-sided gap law — an own version is proved in
Step 3–4 of R3), Corollary "Atoms" of §17.2 (†, R1 is proved directly), the comparison/merging lemmas of §18 (periodic; read for
orientation only, not used).

**Files read**: `targets/ROLES.md`; `targets/reflectionless-products/blind_statements_O.md`;
`paper/reflectionless-products/main.tex` (lines 1–215, 489–658, 2516–2866 = §17, 3244–3489 = §18, 3658–3939 = §19). A directory
listing of the target folder showed file names; none of the forbidden files (`constructor_O.md`, `code_O/`, `audit_hostile_O.md`,
`AUDIT.md`, `NOTE.md`, `STATE.md`) was opened, and none of `constructor_N/L/M.md`, `blind_reconstruction_N.md` was needed or
opened. Scratch code: `code_blind_O/riemann_line.py` (numerical sanity check of Lemma 0(a); evidence only, no proof uses it).

**Comparison with the written proof**: not possible at level 1 (the write-up `constructor_O.md` is forbidden to me). The
coordinator should compare the route below (Steps 1–5 of R3) with the write-up.

---

## Notation and conventions

$\nu$ is $k$-reflectionless, not a single atom, $c$ the constant of Proposition WI, $S=\operatorname{supp}\nu$, $A$ the atoms,
$A'=\bar A\setminus A\subset S$ (as $A\subset S$, $S$ closed). $\kappa(t,\tau)=k(t-\tau)-k(-\tau)\mathbf 1_{|\tau|>1}$.
$V_\beta(z)=-|z|^{1-\beta}/(1-\beta)$, $V_\beta'=-k$ off $0$, $V_\beta(0)=0$, $V_\beta$ convex on each half-line.
For a good window $\Omega=(a,b]$: $U_\Omega$, $\mathcal J$, $\mathfrak J$, $K_N$, $\mathcal J_{\mathcal P}$, forces
$f_i(q)=\sum_{l\ne i}c_lk(q_i-q_l)+W^\Omega(q_i)$ are as in §19.2. $W^\Omega$ is continuous and strictly decreasing on $[a,b]$
(Lemma 19.1(b)). Note: $k$ is strictly decreasing on $(0,\infty)$ and on $(-\infty,0)$.

## Lemma 0 (elementary inequalities)

(a) *Line Riemann inequality.* For $t\ge0$, $L>0$: $\frac1L\int_t^{t+L}s^{-\beta}\,ds\le(t+\kappa_\beta L)^{-\beta}$, $\kappa_\beta=(1-\beta)^{1/\beta}$.

*Proof.* Let $Y=t+X$, $X$ uniform on $[0,L]$, and $M(t)=(\mathbb E Y^{-\beta})^{-1/\beta}$. Then
$M(0)=(L^{-\beta}/(1-\beta))^{-1/\beta}=\kappa_\beta L$. For $t>0$,
$M'(t)=(\mathbb EY^{-\beta})^{-(1+\beta)/\beta}\,\mathbb E Y^{-1-\beta}\ge1$, by Jensen's inequality for the convex function
$z\mapsto z^{(1+\beta)/\beta}$ applied to $Z=Y^{-\beta}$. $M$ is continuous on $[0,\infty)$, so $M(t)\ge\kappa_\beta L+t$, i.e.
$\frac1L\int_t^{t+L}s^{-\beta}ds=M(t)^{-\beta}\le(t+\kappa_\beta L)^{-\beta}$. $\square$
(Equality at $t=0$; checked numerically in `code_blind_O/riemann_line.py`, evidence only.)

(b) *Bathtub.* Let $\lambda$ be a measure of mass $W$ on $(-\infty,y_+]$ with $\lambda(I)\le C|I|$ for all intervals $I$. Then for
$x\ge y_+$: $\int(x-y)^{-\beta}d\lambda(y)\le C\int_{x-y_+}^{x-y_++W/C}s^{-\beta}ds\le W\,(x-y_++\kappa_\beta W/C)^{-\beta}$; and the
barycenter $\bar y=W^{-1}\int y\,d\lambda$ satisfies $\bar y\le y_+-W/(2C)$. Mirror statements hold for a measure on $[y_-,\infty)$
and $x\le y_-$: $\int(y-x)^{-\beta}d\lambda\le W(y_--x+\kappa_\beta W/C)^{-\beta}$ and $\bar y\ge y_-+W/(2C)$.

*Proof.* $\phi(y)=(x-y)^{-\beta}$ is positive and nondecreasing on $(-\infty,y_+)$ (and $\lambda$ has no atoms). By the layer-cake
formula $\int\phi\,d\lambda=\int_0^\infty\lambda(\{\phi>\tau\})d\tau$, each $\{\phi>\tau\}\cap(-\infty,y_+]$ is an interval ending at
$y_+$, of $\lambda$-measure $\le\min(W,C\cdot\text{length})$, which is its measure for $\lambda_*=C\mathbf 1_{[y_+-W/C,y_+]}dy$. This
gives the first inequality; the second is (a) with $t=x-y_+$, $L=W/C$. For the barycenter,
$\int(y_+-y)d\lambda=\int_0^\infty\lambda((-\infty,y_+-\sigma))d\sigma\ge\int_0^\infty(W-C\sigma)_+d\sigma=W^2/(2C)$. $\square$

(c) *Jensen.* If $x<y$ for $\lambda$-a.e. $y$ (mass $W$, barycenter $\bar y$), then $\int(y-x)^{-\beta}d\lambda\ge W(\bar y-x)^{-\beta}$,
since $s\mapsto s^{-\beta}$ is convex on $(0,\infty)$; mirror: $\int(x-y)^{-\beta}d\lambda\ge W(x-\bar y)^{-\beta}$ if $y<x$ a.e.

---

## R1 (atom identities) — PROVED

Let $\Omega=(a,b]$ be a good window and $p\in(a,b)$ an atom of weight $w$. By Theorem IP* there is $\varepsilon\in(0,1)$ with
$(p-\varepsilon,p+\varepsilon)\cap S=\{p\}$; shrinking $\varepsilon$, $(p-\varepsilon,p+\varepsilon)\subset(a,b)$.

*Finiteness.* $\nu((p-\varepsilon,p))=\nu((p,p+\varepsilon))=0$, so $L(p)\le\varepsilon^{-\beta}\nu(\Omega)<\infty$ and
$R(p)\le\varepsilon^{-\beta}\nu(\Omega)<\infty$. Likewise $\int_{0<|\tau-p|<1}|p-\tau|^{-\beta}d\nu(\tau)\le\varepsilon^{-\beta}\nu((p-1,p+1))$,
so $p$ is admissible and $W_\nu(p)=\int\kappa(p,\tau)d\nu(\tau)$ converges absolutely.

*$W_\nu(p)=c$.* Take $u\in(p-\varepsilon,p)$, $v\in(p,p+\varepsilon)$. Points outside $S$ have finite upper density
($\nu([e-h,e+h])=0$ for small $h$), so $\Omega_p=(u,v]$ is a good window, with $\nu|_{\Omega_p}=w\delta_p$. Proposition WI (good
windows) with $g=1$ gives $\Gamma_{\Omega_p}(1)=cw$, and by (`eq:Gamma`) $\Gamma_{\Omega_p}(1)=wW^{\Omega_p}(p)$. By (`eq:WOmega`),
$W^{\Omega_p}(p)=\int_{\mathbb R\setminus\Omega_p}\kappa(p,\tau)d\nu(\tau)-wk(-p)\mathbf 1_{|p|>1}
=\int_{\mathbb R\setminus\Omega_p}\kappa(p,\tau)d\nu+w\kappa(p,p)=W_\nu(p)$ (as $k(0)=0$). So $W_\nu(p)=c$.

*The identity.* Splitting $\mathbb R=(\mathbb R\setminus\Omega)\cup\Omega$ in $W_\nu(p)$ (all parts absolutely convergent: Lemma 19.1(b)
for the first, $|k(-\tau)\mathbf 1_{|\tau|>1}|\le1$, and $L(p),R(p)<\infty$),
$$W_\nu(p)=\Big[\int_{\mathbb R\setminus\Omega}\kappa(p,\tau)d\nu-\int_\Omega k(-\tau)\mathbf 1_{|\tau|>1}d\nu\Big]+\int_\Omega k(p-\tau)d\nu(\tau)=W^\Omega(p)+L(p)-R(p).$$
Hence $L(p)-R(p)=c-W^\Omega(p)$. Conversely, for an admissible $p$ the display shows that this identity is equivalent to
$W_\nu(p)=c$. $\square$

---

## R2 (one-sided empty intervals give (H1-loc)) — PROVED

(The proof uses only $\inf S<x<\sup S$ and the gap hypothesis; $x\in A'$ plays no role.)

*Window.* Choose $s_1,s_2\in S$ with $s_1<x<s_2$, then $a'\in(s_1,x)$, $b'\in(x,s_2)$, and (Lemma 19.1(a)) a good window
$\Omega=(a,b]$ with $a<s_1$, $b>s_2$. Then $\nu((a,a'))>0$ and $\nu((b',b])>0$ (open neighbourhoods of $s_1,s_2$), so Theorem 19.12
gives $\nu_{\rm na}\le C\,m_1$ on $(a',b')$ for some $C<\infty$. Let $r'\in(0,r]$ with $I=(x-r',x+r')\subset(a',b')$, and
$M=\max_{[a,b]}|c-W^\Omega|<\infty$ (Lemma 19.1(b)).

*Decomposition.* With $\nu|_I=\nu_{\rm at}|_I+\nu_{\rm na}|_I$ and $k(0)=0$,
$$E(I)\le2\Sigma+C^2\iint_{I\times I}|t-\tau|^{-\beta}dt\,d\tau,\qquad \Sigma=\sum_{p\in A\cap I}w_p\int_\Omega|p-\tau|^{-\beta}d\nu(\tau)=\sum_{p\in A\cap I}w_p\,(L(p)+R(p)),$$
because the atom–atom plus atom–non-atom part and the non-atom–atom part are each $\le\Sigma$, and the non-atomic part is bounded
by the density bound. It remains to show $\Sigma<\infty$.

*Atoms.* Call $p\in A\cap I$ right-type if $\nu((p,p+\kappa w_p))=0$, left-type otherwise (then $\nu((p-\kappa w_p,p))=0$). By R1,
$L(p)+R(p)\le2R(p)+M$ for right-type and $\le2L(p)+M$ for left-type atoms. For right-type $p$ put $E_p=(p,p+\kappa w_p)$. The
$E_p$ are pairwise disjoint: if $p<p'$ and $E_p\cap E_{p'}\ne\emptyset$ then $p'\in E_p$, contradicting $\nu(\{p'\})>0=\nu(E_p)$.
Since $\nu(E_p)=0$, $R(p)=\int_{[p+\kappa w_p,b]}(y-p)^{-\beta}d\nu(y)$, and for $s\in E_p$, $y\ge p+\kappa w_p$ we have
$0<y-s<y-p$. So
$$\kappa w_pR(p)=\int_{E_p}R(p)\,ds\le\int_{E_p}\int_{(s,b]}(y-s)^{-\beta}d\nu(y)\,ds,$$
and summing (disjointness, $E_p\subset(a,\infty)$, the inner integral vanishes for $s\ge b$, Tonelli)
$$\sum_{\text{right}}w_pR(p)\le\frac1\kappa\int_{(a,b]}\int_a^y(y-s)^{-\beta}ds\,d\nu(y)\le\frac{\nu(\Omega)(b-a)^{1-\beta}}{\kappa(1-\beta)}.$$
The left-type atoms are the mirror image ($E_p=(p-\kappa w_p,p)$, $L(p)$). Hence
$\Sigma\le M\nu(\Omega)+4\nu(\Omega)(b-a)^{1-\beta}/(\kappa(1-\beta))<\infty$, and $E(I)<\infty$. $\square$

---

## R3 (one-sided gap law) — PROVED

**Setting.** $\Omega=(a,b]$ good, $a<a'<b'<b$, $\delta>0$ with $\nu((a,a'-\delta))>0$, $\nu((b'+\delta,b])>0$; as in the proof of
Theorem 19.12, $u_1=F_\Omega(a'-\delta)>0$, $u_2=F_\Omega(b'+\delta)<m_\Omega$, $\mathcal U=[u_1/4,(u_2+3m_\Omega)/4]$,
$K_{\rm eq}=Q_{\rm eq}(\mathcal U)$, $C_*=\max_{K_{\rm eq}}f_{\rm eq}$. Let $p=p_{j_0}\in(a',b')$ be an atom of weight $w$ and
$J_{j_0}=(F_\Omega(p-),F_\Omega(p))$. Since $a'-\delta<p<b'+\delta$, $u_1\le F_\Omega(p-)$ and $F_\Omega(p)\le u_2$, so
$\bar J_{j_0}\subset[u_1,u_2]\subset\operatorname{int}\mathcal U$.

**Key density fact.** For $u<u'$ in $\mathcal U$: $Q_{\rm eq}(u')-Q_{\rm eq}(u)\ge(u'-u)/C_*$. Indeed, by Lemma 19.11(a),(b)
$\mu_{\rm eq}([Q_{\rm eq}(u),Q_{\rm eq}(u')])=u'-u$, and $[Q_{\rm eq}(u),Q_{\rm eq}(u')]\subset K_{\rm eq}$, where
$\mu_{\rm eq}=f_{\rm eq}dx\le C_*dx$ (Lemma 19.11(c)).

Let $\mathcal P_n$ be the standard partitions of §19.5 (Theorem 19.12), $n\ge j_0$ so large that the atom cell
$I_s:=J^{(n)}_{j_0}$ ($|J^{(n)}_{j_0}|-w<2m_n$) satisfies $\bar I_s\subset\operatorname{int}\mathcal U$ and $\mathcal P_n$ has
$N\ge3$ cells $I_1<\dots<I_N$; put $W=W_n=|I_s|\ge w$, and let $c_i=|I_i|$ (so $c_s=W$). Fix such $n$ for Steps 1–4.

### Step 1: the pinned discrete problem
For $\zeta\in(a,b)$ let $K_N(\zeta)=\{q\in K_N:q_s=\zeta\}$ (nonempty, compact, convex). $\mathcal J_{\mathcal P_n}$ is strictly convex on
$K_N$ (the differences $q_l-q_i$, $l>i$, are nonnegative linear functions, $V_\beta$ is convex on $[0,\infty)$, and
$\sum_ic_iU_\Omega(q_i)$ is strictly convex since $U_\Omega'=c-W^\Omega$ is strictly increasing), so it has a unique minimizer
$q(\zeta)$ on $K_N(\zeta)$.

(1a) *$q(\zeta)$ is strictly ordered.* Take a maximal group $q_i=\dots=q_{i+k}$, $k\ge1$. If $s$ is not in it, split it exactly as in
the proof of Proposition 19.5(a). If $s$ is in it (common value $\zeta\in(a,b)$): if $s\ne i$ move $q_i$ to the left by $\epsilon$,
otherwise move $q_{i+k}\ne q_s$ to the right by $\epsilon$; this stays in $K_N(\zeta)$ for small $\epsilon$. The pairs of the moved
particle with the rest of the group change the energy by $-C\epsilon^{1-\beta}/(1-\beta)$, $C>0$; all other changes are $O(\epsilon)$
($V_\beta\in C^1$ off $0$, $U_\Omega\in C^1[a,b]$). Contradiction.

(1b) *Force balance off the pin.* At the strictly ordered minimizer, $\partial_{q_i}\mathcal J_{\mathcal P_n}=c_i(c-f_i)$, and for
$i\ne s$ the coordinate $q_i$ moves freely inside $K_N(\zeta)$ except at the walls: $f_i(q(\zeta))=c$ if $a<q_i<b$,
$f_1\le c$ if $q_1=a$, $f_N\ge c$ if $q_N=b$ (only $q_1$ can equal $a$ and only $q_N$ can equal $b$).

(1c) *Pinned comparison.* Let $\rho\in K_N$ be strictly ordered with $\rho_s=\zeta$. (i) If $f_i(\rho)\ge c$ for every $i\ne s$ with
$\rho_i>a$, then $\rho\le q(\zeta)$. (ii) If $f_i(\rho)\le c$ for every $i\ne s$ with $\rho_i<b$, then $\rho\ge q(\zeta)$.
*Proof of (i).* Let $q=q(\zeta)$, $D=\rho-q$, $D_s=0$. If $\max D>0$, it is attained at some $i\ne s$. Then $\rho_i>q_i\ge a$, so
$f_i(\rho)\ge c$; and $q_i<\rho_i\le b$, so $f_i(q)\le c$ by (1b). For $l\ne i$, $\rho_i-\rho_l\ge q_i-q_l$ with the same sign, so
$k(\rho_i-\rho_l)\le k(q_i-q_l)$; and $W^\Omega(\rho_i)<W^\Omega(q_i)$. Hence $f_i(\rho)<f_i(q)\le c$, a contradiction. (ii) is the
same at $\min D<0$. $\square$

(1d) *Monotonicity in the pin.* For $a<\zeta_1<\zeta_2<b$: $0\le q(\zeta_2)-q(\zeta_1)\le\zeta_2-\zeta_1$ componentwise.
*Proof.* $D=q(\zeta_2)-q(\zeta_1)$, $D_s=\zeta_2-\zeta_1>0$. If $\min D<0$, at $i\ne s$: $q(\zeta_2)_i<q(\zeta_1)_i$, so by (1b)
$f_i(q(\zeta_2))\le c\le f_i(q(\zeta_1))$, while (same-sign comparison as in (1c), and $W^\Omega$ strictly decreasing)
$f_i(q(\zeta_2))>f_i(q(\zeta_1))$. If $\max D>D_s$, at $i\ne s$ with $D_i>0$: $f_i(q(\zeta_2))\ge c\ge f_i(q(\zeta_1))$ while
$f_i(q(\zeta_2))<f_i(q(\zeta_1))$. Both are contradictions. $\square$
Consequently the right gap $g_+(\zeta)=q(\zeta)_{s+1}-\zeta$ is nonincreasing and the left gap $g_-(\zeta)=\zeta-q(\zeta)_{s-1}$ is
nondecreasing in $\zeta$ (here $1<s<N$: since $\bar I_s\subset\operatorname{int}\mathcal U\subset(0,m_\Omega)$, there are cells of
$\mathcal P_n$ on both sides of $I_s$).

(1e) The unpinned minimizer $q^n=q^{\mathcal P_n}$ (Proposition 19.5(a)) lies in $K_N(z_n)$, $z_n=q^n_s$, and minimizes there, so
$q^n=q(z_n)$; $z_n\in(a,b)$ for large $n$ since $z_n\to p$ (Proposition 19.5(c)).

### Step 2: the semi-discrete released problem (the atom's mass as a continuum piece)
Let $\mathcal A=\{R:(0,m_\Omega)\to[a,b]$ nondecreasing, constant on every $I_i$, $i\ne s\}$ ($R$ is free on $I_s$).

(2a) *Existence and uniqueness.* $\mathcal A$ is convex and closed under pointwise limits; $\mathfrak J$ is continuous under bounded
pointwise convergence (dominated convergence; $V_\beta,U_\Omega$ continuous on compacts). Helly's theorem gives a minimizer. Along
$R_\theta=(1-\theta)R_0+\theta R_1$ the pair term is convex ($R_\theta(u)-R_\theta(v)$ is affine with the sign of $u-v$) and the
$U_\Omega$-term is strictly convex unless $R_0=R_1$ a.e.; so the minimizer $R^\sharp$ is unique a.e. Write $x_i$ for its value on
$I_i$ ($i\ne s$), $\lambda=R^\sharp_\#(m_1|_{I_s})$ (mass $W$), $y_-=R^\sharp(\inf I_s+)$, $y_+=R^\sharp(\sup I_s-)$, so that
$x_1\le\dots\le x_{s-1}\le y_-$, $y_+\le x_{s+1}\le\dots\le x_N$ and $\operatorname{supp}\lambda\subset[y_-,y_+]$.

(2b) *Density bound: $\lambda(I)\le C_*|I|$ for every interval $I$.* For $K\ge3$ let $\mathcal P^{(K)}$ be $\mathcal P_n$ with $I_s$ split
into $K$ equal cells, and $\mathcal P^{(K,0)}$ be $\mathcal P^{(K)}$ with every cell other than these $K$ cells split into cells of length
$\le W/K$. Let $q^{(K)}$, $q^{(K,0)}$ be the minimizers (Proposition 19.5(a)). $\mathcal P^{(K)}$ arises from $\mathcal P^{(K,0)}$ by merging,
one pair of adjacent cells at a time, the pieces of the cells $I_i$, $i\ne s$; two consecutive small cells of $I_s$ are never a
merging pair and are never merged. By Theorem 19.9 (each step has $\ge3$ cells), every gap between consecutive small cells of
$I_s$ never decreases along the chain, so for small cells $i<i'$ of $I_s$:
$q^{(K)}_{i'}-q^{(K)}_i\ge q^{(K,0)}_{i'}-q^{(K,0)}_i$.
- As $K\to\infty$, the largest cell of $\mathcal P^{(K,0)}$ tends to $0$, so $R_{q^{(K,0)}}\to Q_{\rm eq}$ uniformly on compacts of
  $(0,m_\Omega)$ (Lemma 19.11(d)).
- $R_{q^{(K)}}\to R^\sharp$ at every continuity point of $R^\sharp$: the competitor equal to $R^\sharp$ on the cells $I_i$, $i\ne s$,
  and to $R^\sharp$ at the midpoint of each small cell of $I_s$, is admissible for $\mathcal P^{(K)}$ and converges to $R^\sharp$ a.e.,
  so $\limsup\mathfrak J(R_{q^{(K)}})\le\mathfrak J(R^\sharp)$; by Helly every subsequence has a further subsequence converging
  pointwise to some $R\in\mathcal A$ with $\mathfrak J(R)\le\mathfrak J(R^\sharp)$, hence $R=R^\sharp$ a.e. by (2a), and two
  nondecreasing functions equal a.e. agree at the continuity points of $R^\sharp$.
So for continuity points $u<u'$ of $R^\sharp$ in $\operatorname{int}I_s\subset\mathcal U$ (taking $i,i'$ the small cells containing them),
$R^\sharp(u')-R^\sharp(u)\ge Q_{\rm eq}(u')-Q_{\rm eq}(u)\ge(u'-u)/C_*$ by the key density fact. For an interval $I$, the set
$\{u\in I_s:R^\sharp(u)\in I\}$ is an interval $(v,v')$ up to endpoints, and letting continuity points $u\downarrow v$, $u'\uparrow v'$
gives $\lambda(I)=v'-v\le C_*|I|$. In particular $\lambda$ has no atoms and $y_+-y_-\ge W/C_*$; $x\mapsto\int V_\beta(x-y)d\lambda(y)$ is
$C^1$ with derivative $-\int k(x-y)d\lambda(y)$ (convolution of $V_\beta\in W^{1,1}_{\rm loc}$ with a bounded compactly supported
density).

(2c) *The discrete particles are strictly ordered.* (Two particles on opposite sides of $I_s$ cannot coincide since $y_-<y_+$.) Let
$G=\{i,\dots,i+k\}$, $k\ge1$, be a maximal group of coinciding discrete particles at $X$, say left of $I_s$ (the right case is the
mirror image). If $X>a$, move $x_i$ to the left by $\epsilon$. If $X=a$, move $x_{i+k}$ to the right by $\epsilon$; if moreover
$i+k=s-1$ and $y_-=a$, replace $R^\sharp$ on $I_s$ by $\max(R^\sharp,a+\epsilon)$ (*compression*). The pairs inside $G$ gain
$-C\epsilon^{1-\beta}/(1-\beta)$, $C>0$. The other first-order changes are $O(\epsilon)$ (the moved particle's energy is $C^1$ in its
position by (2b) and maximality). The compression moves the mass $\mu_\epsilon=\lambda([a,a+\epsilon))\le C_*\epsilon$ by at most
$\epsilon$: its self-pairs change by $O(\mu_\epsilon^2\epsilon^{1-\beta})$, its pairs with the moved particle by
$O(\mu_\epsilon\epsilon^{1-\beta})=O(\epsilon^{2-\beta})$ (they end at $V_\beta(0)=0$, and $|V_\beta|\le\epsilon^{1-\beta}/(1-\beta)$ there), its
pairs with the rest of $\lambda$ by $\le\mu_\epsilon\epsilon\sup_x\int|k(x-y)|d\lambda(y)=O(\epsilon^2)$, and its pairs with the other
particles and the $U_\Omega$-term by $O(\mu_\epsilon\epsilon)$. Net change $<0$ for small $\epsilon$: contradiction.

(2d) *Force balance at the discrete particles.* For $i\ne s$ let
$f^\sharp_i=\sum_{l\ne i,s}c_lk(x_i-x_l)+\int k(x_i-y)d\lambda(y)+W^\Omega(x_i)$. Then $f^\sharp_i=c$ if $a<x_i<b$, $f^\sharp_i\le c$ if
$x_i=a$, $f^\sharp_i\ge c$ if $x_i=b$. *Proof.* By (2b),(2c) the energy of particle $i$ is $C^1$ in its position, with derivative
$c_i(c-f^\sharp_i)$ ($U_\Omega'=c-W^\Omega$, $V_\beta'=-k$). Moving $x_i$ by $\pm\epsilon$ is admissible except at a wall and except
when it touches $I_s$ ($x_{s-1}=y_-$ moving right, or $x_{s+1}=y_+$ moving left); in the touching cases use the compression
$\max(R^\sharp,x_{s-1}+\epsilon)$, resp. $\min(R^\sharp,x_{s+1}-\epsilon)$, on $I_s$, which costs $o(\epsilon)$ exactly as in (2c).
So $\mathfrak J$ changes by $\pm\epsilon c_i(c-f^\sharp_i)+o(\epsilon)\ge0$ for each admissible direction. $\square$

### Step 3: barriers
Let $\zeta_R=y_+-\kappa_\beta W/C_*$ and $\zeta_L=y_-+\kappa_\beta W/C_*$. Since $y_+-y_-\ge W/C_*$ and $\kappa_\beta<\frac12$ (as
$\log(1-\beta)<-\beta$, $\kappa_\beta<e^{-1}$): $y_-<\zeta_L\le\zeta_R<y_+$; and by Lemma 0(b), $\zeta_L\le\bar y\le\zeta_R$, where
$\bar y$ is the barycenter of $\lambda$. Let $\rho^R$ ($\rho^L$) be the configuration for $\mathcal P_n$ with $\rho_i=x_i$ for $i\ne s$
and $\rho_s=\zeta_R$ ($\zeta_L$). Both are strictly ordered elements of $K_N$ (by (2c), $x_{s-1}\le y_-<\zeta_{L,R}<y_+\le x_{s+1}$).
For $i\ne s$,
$$f_i(\rho^R)=f^\sharp_i+\Delta_i,\qquad\Delta_i=Wk(x_i-\zeta_R)-\int k(x_i-y)\,d\lambda(y).$$
- $x_i\ge y_+$: by Lemma 0(b) (with $C=C_*$, using (2b)), $\int(x_i-y)^{-\beta}d\lambda\le W(x_i-y_++\kappa_\beta W/C_*)^{-\beta}=W(x_i-\zeta_R)^{-\beta}$, so $\Delta_i\ge0$.
- $x_i\le y_-$: by Lemma 0(c), $\int(y-x_i)^{-\beta}d\lambda\ge W(\bar y-x_i)^{-\beta}\ge W(\zeta_R-x_i)^{-\beta}$ since $\zeta_R\ge\bar y$; so
  $\Delta_i=-W(\zeta_R-x_i)^{-\beta}+\int(y-x_i)^{-\beta}d\lambda\ge0$.

With (2d) ($f^\sharp_i\ge c$ whenever $x_i>a$): $f_i(\rho^R)\ge c$ for every $i\ne s$ with $\rho^R_i>a$. By (1c)(i), $\rho^R\le q(\zeta_R)$,
so $q(\zeta_R)_{s+1}\ge x_{s+1}\ge y_+$ and $g_+(\zeta_R)\ge y_+-\zeta_R=\kappa_\beta W/C_*$. Symmetrically (mirror inequalities of
Lemma 0(b),(c), $\zeta_L\le\bar y$, and $f^\sharp_i\le c$ whenever $x_i<b$), $f_i(\rho^L)\le c$ for every $i\ne s$ with $\rho^L_i<b$, so
$\rho^L\ge q(\zeta_L)$ by (1c)(ii), and $g_-(\zeta_L)\ge\zeta_L-y_-=\kappa_\beta W/C_*$.

### Step 4: the gap law at level $n$
By (1e), $q^n=q(z_n)$. If $z_n\le\zeta_R$, then by (1d) $q^n_{s+1}-q^n_s=g_+(z_n)\ge g_+(\zeta_R)\ge\kappa_\beta W/C_*$. Otherwise
$z_n>\zeta_R\ge\zeta_L$ and $q^n_s-q^n_{s-1}=g_-(z_n)\ge g_-(\zeta_L)\ge\kappa_\beta W/C_*$. Since $W=W_n\ge w$: in the discrete minimizer
$q^n$, at least one of the two gaps next to the particle of $J^{(n)}_{j_0}$ is $\ge g:=\kappa_\beta w/C_*$.

### Step 5: the limit
One side, say the right, occurs for infinitely many $n$. Along them, $q^n_s\to p$ and $\mu_n=\sum_ic_i\delta_{q^n_i}\to\nu|_\Omega$ weakly
on $[a,b]$ (Proposition 19.5(c), whose hypothesis holds for the standard partitions). As $q^n_{s+1}\le b$, $g\le b-q^n_s\to b-p$. For
$\eta>0$ and large $n$, no $q^n_i$ lies in the open set $U_\eta=(p+\eta,p+g-\eta)\subset(a,b)$ (particles $\le q^n_s<p+\eta$, or
$\ge q^n_s+g>p+g-\eta$), so $\nu(U_\eta)\le\liminf\mu_n(U_\eta)=0$; letting $\eta\to0$, $\nu((p,p+\kappa_\beta w/C_*))=0$. The left case
gives $\nu((p-\kappa_\beta w/C_*,p))=0$. $\square$

*Remarks.* (i) The proof gives the gap law with $C_*$ replaced by any $C\ge\sup f_{\rm eq}$ on $Q_{\rm eq}(\bar J_{j_0})$ (plus an
arbitrarily small enlargement), a local constant. (ii) No individual-gap control of discrete minimizers is needed: keeping the atom's
mass as a continuum piece $\lambda$ makes the density bound exact ($\lambda\le C_*m_1$, no additive error), which is what the
bathtub/Riemann step needs at outside particles arbitrarily close to $\lambda$. (iii) The pinned comparison (1c) and the
monotonicity (1d) replace the translation invariance used in the periodic merging lemma; they need no pinning of $q$ itself.

---

## R4 ((H1-loc) away from the ends of the support) — PROVED

(a) Let $x\in A'$, $\inf S<x<\sup S$. Choose $s_1,s_2\in S$ with $s_1<x<s_2$, then $\delta>0$, $a',b'$ with
$s_1<a'-\delta<a'<x<b'<b'+\delta<s_2$, and a good window $(a,b]$ with $a<s_1$, $b>s_2$ (Lemma 19.1(a)). Then $\nu((a,a'-\delta))>0$
and $\nu((b'+\delta,b])>0$, so R3 applies: every atom $p\in(a',b')$ has $\nu((p,p+\kappa w_p))=0$ or $\nu((p-\kappa w_p,p))=0$ with
$\kappa=\kappa_\beta/C_*>0$. R2 with $r=\min(x-a',b'-x)$ gives (H1-loc) at $x$.

(b) Let $K\subset\mathbb R\setminus(A'\cap\{\inf S,\sup S\})$ be compact. Every $y\in K$ has an open neighbourhood $U_y$ with
$E(U_y)<\infty$: if $y\in A$, Theorem IP* gives $\varepsilon$ with $\nu|_{(y-\varepsilon,y+\varepsilon)}=w_y\delta_y$, and $E=0$
($k(0)=0$); if $y\notin\bar A$, some $[y-\varepsilon,y+\varepsilon]$ is a compact subset of $\mathbb R\setminus A'$ and Proposition FE
applies; if $y\in A'\subset S$, then $y\notin\{\inf S,\sup S\}$, so $\inf S<y<\sup S$ and (a) applies. Cover $K$ by finitely many
$U_{y_1},\dots,U_{y_m}$ with Lebesgue number $\ell>0$; pairs $(t,\tau)\in K^2$ with $|t-\tau|<\ell$ lie in a common $U_{y_i}$, so
$E(K)\le\sum_iE(U_{y_i})+\ell^{-\beta}\nu(K)^2<\infty$. If $S$ is unbounded above and below, or if $\inf S,\sup S\notin A'$, then
$A'\cap\{\inf S,\sup S\}=\emptyset$ and every bounded interval has compact closure in the allowed set, so (H1) holds. $\square$

---

## Status
All four statements reconstructed at level 1 with complete proofs from the listed unmarked black boxes. Points the coordinator may
wish to check against the write-up: the semi-discrete problem of Step 2 (in particular the compression variations in (2c),(2d)
when a discrete particle touches the continuum piece, and the passage $K\to\infty$ in (2b), which uses Theorem 19.9 and
Lemma 19.11(d) with the small cells of $I_s$ kept fixed on both sides of the chain), and the pinned comparison (1c)–(1d).
