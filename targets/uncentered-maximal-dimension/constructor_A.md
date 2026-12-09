# Constructor A — uncentered-maximal-dimension (N029 = P107-Q1)

Mechanisms, in the order of the brief: (1) numerics on structured families with exact low-dimensional reductions (§6);
(2) a level-set route to a sharp dimension-free lower bound for cubes, reduced to a finite combinatorial lemma and tested by
linear programming (§3), plus dimension-free natural classes (§4); (3) constructions and growth for balls (§5); (4) λ → 0 (§7).
Failed routes §8, novelty searches §9, smallest missing lemma §10. Notation as in `NOTE.md` §2; $R_p(f)=\|M_1f\|_p^p/\|f\|_p^p$,
$c_K(n,p)=\inf_f R_p(f)=(1+\varepsilon^*(n,p,1))^p$.

**Summary.**
1. **Cubes, upper bound** [proved; KNOWN in-project, monotonicity NEW AS FAR AS WE CAN TELL]. $c_{\rm cube}(n+1,p)\le c_{\rm cube}(n,p)$ and
   $c_{\rm cube}(n,p)\le\frac p{p-1}$ for all $n$, i.e. $\varepsilon^*_{\rm cube}(n,p,1)\le(\frac p{p-1})^{1/p}-1$ (Prop. 2.1). The true order is
   therefore "between exponential decay (IJN) and a constant"; growth is impossible.
2. **Cubes, conditional sharp answer** [proved conditional on (FPL$_n$); NEW AS FAR AS WE CAN TELL]. If every finite union of lattice cubes
   in $\mathbb R^n$ admits a *fractional partition* by cubes contained in it that each meet its boundary (FPL$_n$, §3.2), then
   $\int_{\{Mf>t\}}f\le t\,|\{Mf>t\}|$ for all $f\ge0$, $t>0$, hence $\|M_{\rm cube}f\|_p^p\ge\frac p{p-1}\|f\|_p^p$ and
   $\varepsilon^*_{\rm cube}(n,p,1)=(\frac p{p-1})^{1/p}-1$ **exactly, for every $n$** (Thm 3.3). A dimension-free fractional cover with
   overlap constant $C$ gives $c_{\rm cube}\ge\frac p{(p-1)C}$ (useful if $C<\frac p{p-1}$), and for indicators
   $R_p(1_E)\ge1+\frac{C^{-p}}{p-1}$ for every $C$.
3. **Evidence for FPL** [numerical; exact for 93 sets]. For all 453 tested voxel sets in $\mathbb R^2$ and $\mathbb R^3$ (discs, annuli,
   triangles, ellipses, smoothed random blobs, random pixel sets, voxel balls and shells) the LP optimum equals $|V|$ to $10^{-14}$, and
   an *exact* partition into boundary-touching cubes was found in all 93 cases where the integer program was run (§6.4). The exact local rising sun with cubes is
   false (Korenovskyy–Lerner–Stokolos 2005, KNOWN); FPL is a global statement with averages $\le t$ and is not affected (§3.5, §6.5).
4. **Dimension-free classes** [proved]. For every symmetric body $K$ and every $K$-radial non-increasing $f$: $R_p(f)\ge\frac p{p-1}$
   (reverse Hardy inequality; KNOWN ingredient, Bergh–Burenkov–Persson 1994). For cubes, functions of $k<n$ variables reduce exactly to
   $\mathbb R^k$; products $g^{\otimes n}$ have $R_p\ge\rho(g)^n$ with $\rho(1_{[0,1]})=\frac{p+3}{p+1}$ (exponential growth).
5. **Balls: every family grows** [proved for the bounds, numerical for the asymptotics; NEW AS FAR AS WE CAN TELL]. Radial non-increasing
   $f$: $R_p(f)\ge2^{n/2-p}$; slabs: $R_p\ge2^{-p}\sqrt{(n+2)/2}$, and numerically $R_p\sim C(p)\sqrt{n+2}$, $C(2)=1.4065$ (exact
   computation up to $n=800$); ball indicator: level sets $B(0,R_t)$ with $R_t\to\sqrt2$. The same slab has $R_p=\frac{p+1}{p-1}$ for cubes
   in every dimension. Conjecture: $c_{\rm ball}(n,p)\to\infty$, i.e. $\varepsilon^*_{\rm ball}(n,p,1)\to\infty$ [open].
6. **Question (b)** [proved; small, NEW AS FAR AS WE CAN TELL]. Balls, $n\ge3$, $p>\frac n{n-2}$: $M_\lambda f\le\kappa_n(\lambda)f$ for
   $f=\min(1,|x|^{2-n})$, so $\varepsilon^*(n,p,\lambda)\le\kappa_n(\lambda)-1=(n-2)\lambda+O(n^2\lambda^2)$ (the known bound is
   $(1+\lambda)^n-1$). Every $K$: $1+\varepsilon^*(n,p,\lambda)\ge(\frac{1+\lambda}2)^n(1+\varepsilon^*(n,p,1))$ (explicit only near
   $\lambda=1$). $n=1,2$: uniform in $\lambda$ [KNOWN].
7. No test function with ratio tending to 1 was found [numerical]; the smallest ratios seen are the one-dimensional values.
8. **Smallest missing lemma:** FPL$_n$ for voxel sets (§10).

## 1. Conventions
Cubes are closed and axis-parallel; $M=M_{\rm cube}$ unless stated otherwise. Averaging over closed or open cubes gives the same
maximal function. All functions are $\ge0$. $C_c^+$ = continuous, compactly supported, non-negative functions. A *voxel set* is a finite
union of closed unit cubes $z+[0,1]^n$, $z\in\mathbb Z^n$ (or a dilate of one).

## 2. Cubes: dimension-free upper bound
**Proposition 2.1** [proved]. $c_{\rm cube}(n+1,p)\le c_{\rm cube}(n,p)$ for all $n\ge1$, $p>1$. Hence
$c_{\rm cube}(n,p)\le c_{\rm cube}(1,p)=\frac p{p-1}$.

*Proof.* Since $M$ is sublinear and bounded on $L^p$, $|\|Mf\|_p-\|Mg\|_p|\le\|M(f-g)\|_p\le C_{n,p}\|f-g\|_p$, so $R_p$ is continuous
on $L^p\setminus\{0\}$ and the infimum may be taken over bounded $g\ge0$ with compact support, $\operatorname{supp}g\subset[-\rho,\rho]^n$.
For such $g$, $M^{(n)}g(x)\le A_g(1+|x|_\infty)^{-n}$ for some $A_g$ (a cube containing $x$ and meeting the support has side
$\ge|x|_\infty-\rho$). Let $f_R(x,s)=g(x)1_{[0,R]}(s)$ on $\mathbb R^{n+1}$. A cube containing $(x,s)$ is $Q'\times I$ with $Q'\ni x$ a cube
of side $\ell$ in $\mathbb R^n$ and $I\ni s$ an interval of length $\ell$, and
$\langle f_R\rangle_{Q'\times I}=\langle g\rangle_{Q'}\cdot|I\cap[0,R]|/\ell$. Hence

(a) $M^{(n+1)}f_R(x,s)\le M^{(n)}g(x)$ everywhere;

(b) if $d={\rm dist}(s,[0,R])>0$, only $\ell\ge d$ contributes and $\langle g\rangle_{Q'}\le\|g\|_1\ell^{-n}$, so
$M^{(n+1)}f_R(x,s)\le\min\{A_g(1+|x|_\infty)^{-n},\|g\|_1d^{-n}\}$.

(c) every cube containing $(x,s)$ and meeting $\operatorname{supp}f_R$ has side $\ell\ge\max(d,|x|_\infty-\rho)$, and
$\langle f_R\rangle_Q\le\|f_R\|_1\ell^{-n-1}=R\|g\|_1\ell^{-n-1}$.

Split $\mathbb R^{n+1}$ into three regions. The slab $\{0\le s\le R\}$ contributes at most $R\|M^{(n)}g\|_p^p$ by (a). For $0<d\le1$ use (a):
at most $2\|M^{(n)}g\|_p^p$. For $1<d\le R$ use (b): splitting at $|x|_\infty=d$,
$\int\min\{A_g(1+|x|_\infty)^{-n},\|g\|_1d^{-n}\}^pdx\lesssim d^{\,n}d^{-np}+\int_{|x|_\infty>d}|x|_\infty^{-np}dx\lesssim d^{\,n(1-p)}$, and
$\int_1^Rd^{\,n(1-p)}dd=O(R^{1-n(p-1)}+\log R+1)=o(R)$. For $d>R$ use (c):
$\int_{d>R}\int(R\|g\|_1)^p\max(d,|x|_\infty-\rho)^{-(n+1)p}dx\,dd\lesssim R^p\int_R^\infty d^{\,n-(n+1)p}dd\lesssim R^{p+(n+1)(1-p)}=R^{1-n(p-1)}=o(R)$.
Hence $\|M^{(n+1)}f_R\|_p^p\le R\|M^{(n)}g\|_p^p+o(R)$ while $\|f_R\|_p^p=R\|g\|_p^p$, so $c_{\rm cube}(n+1,p)\le R_p(g)$. Take the infimum over $g$.
The value $c_{\rm cube}(1,p)=\frac p{p-1}$: "$\ge$" is Lerner (2010, §4, rising sun), "$\le$" is the one-dimensional construction of the
project paper `paper/maximal-lower-bound` (sets $E_{m,K}$, verified in-project). $\square$

*Remarks.* (i) The bound $c_{\rm cube}(n,p)\le\frac p{p-1}$ also follows from $M_{\rm cube}\le M_S$ and the project theorem
$\inf R_p^{M_S}=\frac p{p-1}$ (KNOWN in-project); Prop. 2.1 additionally gives monotonicity in $n$. (ii) The same argument gives exact
reduction for functions of fewer variables: if $f(x,y)=g(x)$ (truncated in $y$ at scale $R\to\infty$), then $R_p(f)\to R_p(g)$, because
$M^{(n)}(g\otimes1)=M^{(k)}g\otimes1$ (the projection of an $n$-cube onto $\mathbb R^k$ is a $k$-cube with the same side and the uniform
measure projects to the uniform measure). (iii) The argument fails for balls: marginals of balls are not uniform on balls.

## 3. The level-set route for cubes
### 3.1 From a level-set inequality to the norm bound
**Lemma 3.1** [proved; KNOWN technique: Lerner 2010 §4, IJN §2]. Let $f\in C_c^+(\mathbb R^n)$, $C\ge1$, and suppose
(LSA$_C$) $\int_{\{Mf>t\}}f\le C\,t\,|\{Mf>t\}|$ for every $t>0$. Then $\|Mf\|_p^p\ge\frac p{(p-1)C}\|f\|_p^p$.

*Proof.* Layer cake and Tonelli:
$\|Mf\|_p^p=\int_0^\infty pt^{p-1}|\{Mf>t\}|dt\ge\frac pC\int_0^\infty t^{p-2}\int f1_{\{Mf>t\}}\,dx\,dt=\frac p{C(p-1)}\int f(Mf)^{p-1}\ge
\frac p{C(p-1)}\int f^p$, using $Mf\ge f$ pointwise ($f$ continuous). $\square$

For indicators one also has $|\{M1_E>t\}|\ge|E|$ for $t<1$, so (LSA$_C$) for $1_E$ gives
$R_p(1_E)\ge\int_0^1pt^{p-1}\max(1,\frac1{Ct})dt=1+\frac{C^{-p}}{p-1}$ (direct computation, $C\ge1$).

### 3.2 The fractional partition lemma
**Definition.** For a voxel set $V\subset\mathbb R^n$ let $\mathcal Q(V)$ be the set of closed cubes $Q$ (any position and size) with
$Q\cap(\mathbb R^n\setminus{\rm int}V)\ne\emptyset$ (i.e. $Q\not\subset{\rm int}V$). Say that V satisfies

- (FPL$_C$) if for every $\eta>0$ there are $Q_i\in\mathcal Q(V)$ and $\lambda_i>0$ with $\sum_i\lambda_i1_{Q_i}\ge1$ a.e. on $V$ and
  $\sum_i\lambda_i|Q_i|\le(C+\eta)|V|$;
- (FPL) = (FPL$_1$). If the bound $|V|$ is attained (as in the finite LPs of §6.4), then $\sum\lambda_i1_{Q_i}\ge1_V$ with total mass $|V|$
  forces $\sum\lambda_i1_{Q_i}=1_V$ a.e., hence $Q_i\subset V$ (closed cubes, $V$ closed) and $Q_i\cap\partial V\neq\emptyset$: a fractional
  partition of $V$ by cubes contained in $V$, each meeting $\partial V$;
- (PL) if there is an exact partition: closed cubes $Q_i\subset V$ with disjoint interiors, $\bigcup Q_i=V$, each $Q_i\cap\partial V\ne\emptyset$.

(FPL$_{n,C}$) means: every voxel set in $\mathbb R^n$ satisfies (FPL$_C$). Note (PL) $\Rightarrow$ (FPL) $\Rightarrow$ (FPL$_C$).

### 3.3 FPL implies the sharp bound
**Theorem 3.3** [proved, conditional on FPL$_{n,C}$; NEW AS FAR AS WE CAN TELL]. Assume (FPL$_{n,C}$). Then (LSA$_C$) holds for every
$f\in C_c^+(\mathbb R^n)$ and every $t>0$; consequently $\|M_{\rm cube}f\|_p\ge(\frac p{(p-1)C})^{1/p}\|f\|_p$ for all $0\le f\in L^p$,
and $|\{M1_E>t\}|\ge|E|/(Ct)$ for all measurable $E$ of finite measure and $t\in(0,1)$. In particular (FPL$_n$) implies
$c_{\rm cube}(n,p)=\frac p{p-1}$, i.e. $\varepsilon^*_{\rm cube}(n,p,1)=(\frac p{p-1})^{1/p}-1$, for every $p>1$.

*Proof.* Step 1 ($Mf$ is uniformly continuous for $f\in C_c^+$). Lower semicontinuity: if $\langle f\rangle_Q>s$ and $x\in Q$, a slightly
larger cube $Q'\supset Q$ with $x\in{\rm int}Q'$ still has $\langle f\rangle_{Q'}>s$, so $\{Mf>s\}$ is open. Upper semicontinuity: let
$x_k\to x$, $Q_k\ni x_k$, $\langle f\rangle_{Q_k}\ge s-\frac1k$, $s>0$. Sides $\ell_k\to\infty$ is impossible ($\langle f\rangle_{Q_k}\le
\|f\|_1\ell_k^{-n}$). If $\ell_k\to0$ along a subsequence then $\langle f\rangle_{Q_k}\to f(x)$ by continuity, so $Mf(x)\ge f(x)\ge s$.
Otherwise a subsequence of $Q_k$ converges to a cube $Q\ni x$ with $\langle f\rangle_Q\ge s$. So $Mf$ is continuous; it tends to $0$ at
infinity, hence it is uniformly continuous with some modulus $\omega$.

Step 2 (LSA$_C$). Fix $t>0$ and $U=\{Mf>t\}$, a bounded open set. Let $U_k$ be the union of the closed dyadic cubes of side $2^{-k}$ contained
in $U$; $U_k\uparrow U$. Apply (FPL$_C$) to the voxel set $U_k$ (rescaled): cubes $Q_i\not\subset{\rm int}U_k$, $\lambda_i>0$,
$\sum\lambda_i1_{Q_i}\ge1$ on $U_k$, $\sum\lambda_i|Q_i|\le(C+\eta_k)|U_k|$ with $\eta_k\to0$. Pick $y_i\in Q_i\setminus{\rm int}U_k$. Either $y_i\notin U$, so
$Mf(y_i)\le t$; or $y_i\in U\setminus{\rm int}U_k$, and then the closed dyadic cube of side $2^{-k}$ containing $y_i$ in its closure that is not
contained in $U$ provides $z\notin U$ with $|y_i-z|\le\sqrt n2^{-k}$ (if all dyadic cubes of side $2^{-k}$ whose closures contain $y_i$ were
inside $U$, they would be in $U_k$ and $y_i$ would be interior to $U_k$). In both cases $Mf(y_i)\le t+\omega(\sqrt n2^{-k})=:t+\omega_k$,
so $\int_{Q_i}f\le(t+\omega_k)|Q_i|$ (as $y_i\in Q_i$). Therefore
$\int_{U_k}f\le\sum_i\lambda_i\int_{Q_i}f\le(t+\omega_k)\sum_i\lambda_i|Q_i|\le(C+\eta_k)(t+\omega_k)|U_k|$. Let $k\to\infty$
(monotone convergence on the left): $\int_Uf\le Ct|U|$.

Step 3 (all $f\in L^p$). Lemma 3.1 gives the norm inequality on $C_c^+$; for general $0\le f\in L^p$ take $f_j\in C_c^+$, $f_j\to f$ in $L^p$,
and use $\|Mf_j-Mf\|_p\le\|M|f_j-f|\|_p\le C_{n,p}\|f_j-f\|_p$.

Step 4 (indicators). If $E$ is open, choose $f_j\in C_c^+$ with $f_j\uparrow1_E$; then $Mf_j\uparrow M1_E$ pointwise (monotone convergence in each
average), so $\{Mf_j>t\}\uparrow\{M1_E>t\}$ and Step 2 passes to the limit: $|E\cap\{M1_E>t\}|\le Ct|\{M1_E>t\}|$, and $E\subset\{M1_E>t\}$
for $t<1$ ($E$ open). For measurable $E$ take open $G\supset E$ with $|G\setminus E|<\eta$; $M1_G\le M1_E+M1_{G\setminus E}$ and the weak
(1,1) bound give $|\{M1_E>t-\delta\}|\ge|G|/(Ct)-3^n\eta/\delta$; let $\eta\to0$, then $\delta\to0$ and use $|\{M1_E\ge t\}|\ge|E|/(Ct)$ for all
$t$ to get the strict level sets by letting $t'\downarrow t$. The constant $\frac p{p-1}$ is attained in the limit by Prop. 2.1, so (FPL$_n$)
gives equality. $\square$

*Remarks.* (i) Only sets of the form $\{Mf>t\}$ and their dyadic inner approximations are used, so (FPL) for those sets suffices.
(ii) Conversely (LP duality, not written out) failure of (FPL) for some bounded open $U$ produces $f\ge0$ with all averages over cubes
meeting $U^c$ at most $t$ and $\int_Uf>t|U|$; then (LSA$_1$) fails for $f$. So (LSA$_1$) for all $f$ and (FPL) for all bounded open sets are
equivalent [heuristic: the infinite-dimensional duality step has not been checked].
(iii) For the strong maximal function (LSA$_1$) holds by slicing (KNOWN in-project), and the Korenovskyy–Lerner–Stokolos lemma provides
exact rising-sun decompositions into rectangles (KNOWN).

### 3.4 Status of (FPL$_n$)
- $n=1$: true (each component interval is itself a piece) [proved].
- Hand constructions in $n=2$ for the square, right isosceles triangle (self-similar squares with corners on the hypotenuse), disc
  (inscribed square, then recursive caps), L-shapes and polyominoes [heuristic constructions, not written out].
- LP certificates for 453 voxel sets in $n=2,3$, and exact partitions (PL) for the 93 of them where the MILP was run (§6.4)
  [numerical; the exact partitions are exact certificates for those sets].
- General $n$: open. The Besicovitch route gives (FPL$_C$)-type covers only with $C=C(n)$ exponential, and even the cover needed in
  (FPL$_C$) — cubes not contained in ${\rm int}V$ covering $V$ with total mass $\le C|V|$ — is not obvious with $C$ independent of $n$.

### 3.5 Relation to the Korenovskyy–Lerner–Stokolos counterexample
KLS (Proc. AMS 133 (2005) 1437–1440, arXiv:math/0308211) note that for cubes the *exact local* rising sun fails: for $Q_0=[0,1]^2$,
$f=1-\chi_{[1/2,1]^2}$, $A=7/8$ there are no disjoint subcubes of $Q_0$ with averages exactly $A$ covering $\{f>A\}$ [KNOWN]. Our (PL)
differs in two ways: averages only need to be $\le t$, and cubes may leave $Q_0$ (global operator). For the local operator the analogous
partition does appear to fail for this example (the cubes covering the corners $(0,0)$ and $(1,0)$ of $Q_0$ must have sides $\ge0.67$ and
$\ge0.56$ and therefore overlap) [heuristic], but the local level-set inequality still holds there: $t|\{M_{Q_0}1_E>t\}|/|E|\ge1.026$–$1.035$
for $t\in\{0.8,0.875,0.95\}$ (lower bounds), and $\ge1.27$–$1.43$ for the global operator [numerical, §6.5]. Consequently we make no claim
about Lerner's local constant $C_n(\lambda)$ beyond the global statement of Thm 3.3.

## 4. Dimension-free natural classes
### 4.1 K-radial non-increasing functions (any K)
**Proposition 4.1** [proved; reverse Hardy inequality KNOWN — Bergh–Burenkov–Persson, Acta Sci. Math. (Szeged) 59 (1994) 221–239; Renaud,
Bull. Austral. Math. Soc. 34 (1986); application to $M_K$ NEW AS FAR AS WE CAN TELL, elementary]. Let $K$ be any symmetric convex body,
$f(x)=\varphi(\|x\|_K)$ with $\varphi\ge0$ non-increasing, $f\in L^p$. Then $\|M_1f\|_p^p\ge\frac p{p-1}\|f\|_p^p$.

*Proof.* Let $g=f^*$ (decreasing rearrangement on $(0,\infty)$), so $g(v)=\varphi((v/|K|)^{1/n})$, and $Hg(V)=\frac1V\int_0^Vg$. For $x\ne0$
put $r=\|x\|_K$; the body $rK\in\mathcal K$ contains $x$, and since the sets $\{f>s\}$ are dilates of $K$ (up to boundaries),
$\langle f\rangle_{rK}=Hg(|rK|)$. The map $x\mapsto V=\|x\|_K^n|K|$ pushes Lebesgue measure to
Lebesgue measure on $(0,\infty)$, so $\|M_1f\|_p^p\ge\int_0^\infty(Hg)^p\,dV$ and $\|f\|_p^p=\int_0^\infty g^p$. For non-increasing
$g\in L^p$, $Hg$ is continuous, non-increasing, tends to $0$, and $Hg\ge g$. For $t<g(0+)$ let $V_t$ be the point with $Hg(V_t)=t$; then
$\{Hg>t\}=(0,V_t)$ and $\int_0^{V_t}g=tV_t$ exactly. Layer cake:
$\int(Hg)^p=\int_0^\infty pt^{p-1}V_tdt=\int_0^\infty pt^{p-2}\int_{\{Hg>t\}}g\,dV\,dt=\frac p{p-1}\int g(Hg)^{p-1}\ge\frac p{p-1}\int g^p$. $\square$

(For $\lambda<1$ the centred body $\frac r\lambda K$ has $x\in\lambda S$ and gives only $\int(Hg(\lambda^{-n}V))^pdV=\lambda^n\int(Hg)^p$,
i.e. the bound $\lambda^n\frac p{p-1}$; we claim only $\lambda=1$. For $\lambda=0$ there is no gain in general: the superharmonic fixed
points of §7 are radial.)

### 4.2 Functions of fewer variables (cubes)
Exact reduction to $\mathbb R^k$ (Remark 2.1(ii)) [proved]. In particular the slab $1_{[0,1]}(x_1)$ (truncated far away) has
$R_p\to\frac{p+1}{p-1}$ for cubes in every dimension.

### 4.3 Products (cubes): exponential growth
**Proposition 4.3** [proved; elementary, NEW AS FAR AS WE CAN TELL]. For $g\ge0$ on $\mathbb R$ and $s>0$ let
$m_sg(y)=\sup\{\langle g\rangle_I:|I|=s,\ y\in I\}$ and $\rho(g)=\sup_s\|m_sg\|_p^p/\|g\|_p^p$. Then $R_p(g^{\otimes n})\ge\rho(g)^n$ for cubes.
For $g=1_{[0,1]}$, $\rho=\frac{p+3}{p+1}$, so $\|M1_{[0,1]^n}\|_p^p\ge(\frac{p+3}{p+1})^n$.

*Proof.* Cubes of side $s$ containing $x$ are products of intervals $I_j\ni x_j$ of length $s$, and
$\langle g^{\otimes n}\rangle_{\prod I_j}=\prod\langle g\rangle_{I_j}$; maximise each factor: $Mg^{\otimes n}(x)\ge\prod_jm_sg(x_j)$; integrate.
For $g=1_{[0,1]}$ and $s\le1$: $m_sg=1$ on $[0,1]$ and $(s-d)/s$ at distance $d<s$, so $\|m_sg\|_p^p=1+\frac{2s}{p+1}$; for $s\ge1$:
$\|m_sg\|_p^p=(2s-1+\frac2{p+1})s^{-p}$, whose derivative at $s=1$ is $\frac{2-p-p^2}{p+1}<0$ and which is decreasing for $s\ge1$ (derivative
$s^{-p-1}((2-2p)s+p(1-\frac2{p+1}))<0$). The maximum is $\frac{p+3}{p+1}$ at $s=1$. $\square$

Numerically $\rho=1.693$ (Gaussian) and $1.642$ ($e^{-|y|}$) at $p=2$ (§6.3).

### 4.4 Cross-polytope indicator (cube basis)
[heuristic, routine to make rigorous (law of large numbers plus Hoeffding); threshold confirmed by Monte Carlo] Let $E=\{\|x\|_1\le1\}$.
For a typical point $x$ of the sphere $\|x\|_1=\rho$ the numbers $A_j=n|x_j|/\rho$ are approximately i.i.d. ${\rm Exp}(1)$ (exact
representation by normalised exponentials). Take the cube $Q=x-\frac{c\rho}n\,{\rm sgn}(x)[0,1]^n$ (corner at $x$, pointing to the
origin). For $y=x-\frac{c\rho}n{\rm sgn}(x)U$, $U$ uniform in $[0,1]^n$, $\|y\|_1=\frac\rho n\sum_j|A_j-cU_j|$ is a sum of independent
terms of size $O(1/n)$, so it concentrates (fluctuations $O(n^{-1/2})$) at $\rho(1+\phi(c))+o(1)$, where, using
$E_U|A-cU|-A=-\frac c2$ for $A\ge c$ and $=\frac{2A^2-4Ac+c^2}{2c}$ for $A<c$,
$\phi(c)=-\frac c2e^{-c}+\frac1{2c}\int_0^c(2a^2-4ac+c^2)e^{-a}da$. Hence $|Q\cap E|/|Q|\to1$ whenever $\rho(1+\phi(c))<1$. The minimum
is $\phi(1.0916)=-0.23705$, so the threshold is $\rho^*=1/(1-0.23705)=1.3107$. Monte Carlo (`crosspolytope_cube.py`): at $n=1600$ the
mean density of $Q\cap E$ is $0.99996/0.986$ for $\rho=1.25/1.28$ and $0.135/0.0001$ for $\rho=1.33/1.36$. So
$|\{M1_E>t\}|\ge(1.3107-o(1))^n|E|$ for each fixed $t<1$, and $R_p(1_E)\ge(1.31-o(1))^n$: exponential growth.

## 5. Balls
### 5.1 Radial non-increasing functions
**Proposition 5.1** [proved; NEW AS FAR AS WE CAN TELL, elementary]. If $f(x)=\varphi(|x|)$ with $\varphi\ge0$ non-increasing, then
$M_{\rm ball}f(x)\ge\frac12f(x/\sqrt2)$, hence $R_p(f)\ge2^{n/2-p}$; combined with Prop. 4.1, $R_p(f)\ge\max(\frac p{p-1},2^{n/2-p})$.

*Proof.* The ball $B=B(x/2,|x|/2)$ contains $x$. For $Y=x/2+\frac{|x|}2W$, $W$ uniform in the unit ball,
$|Y|^2=\frac{|x|^2}4(1+2\hat x\cdot W+|W|^2)\le\frac{|x|^2}2(1+\hat x\cdot W)$. On $\{\hat x\cdot W\le0\}$ (probability $\frac12$),
$|Y|\le|x|/\sqrt2$ and $f(Y)\ge f(x/\sqrt2)$. So $\langle f\rangle_B\ge\frac12f(x/\sqrt2)$, and
$\int(Mf)^p\ge2^{-p}\int f(x/\sqrt2)^pdx=2^{n/2-p}\|f\|_p^p$. $\square$

### 5.2 Slabs
**Proposition 5.2** [proved]. Let $f_R=1_{[0,1]}(x_1)1_{B'(0,R)}(x')$ in $\mathbb R^n$. Then
$\liminf_{R\to\infty}R_p(f_R)\ge2^{-p}\sqrt{(n+2)/2}$ for balls.

*Proof.* Let $V$ be the first coordinate of a uniform point of the unit ball; $EV^2=\frac1{n+2}$. For $x=(x_1,x')$ with
$|x'|\le R-r$ and $|x_1-\frac12|\le r$, the ball $B((\frac12,x'),r)$ contains $x$ and
$\langle f_R\rangle_B=P(|rV|\le\frac12)\ge1-4r^2EV^2$, which is $\ge\frac12$ for $r=r_0=\sqrt{(n+2)/8}$. So $Mf_R\ge\frac12$ on a set of measure
$2r_0\omega_{n-1}(R-r_0)^{n-1}$, while $\|f_R\|_p^p=\omega_{n-1}R^{n-1}$. $\square$

Exact level sets (per unit cross-section, $R\to\infty$): $\{Mf>t\}=\{|x_1-\frac12|<R_t\}$ with $R_t=\sup\{c+r:P(|c+rV|\le\frac12)>t\}$
(the centre can be moved freely in $x'$), so $R_p=\int_0^1pt^{p-1}2R_tdt$. As $n\to\infty$, $rV\approx N(0,r^2/(n+2))$ and
$R_t=\frac{\sqrt{n+2}}{2z_t}(1+o(1))$ with $z_t=\Phi^{-1}(\frac{1+t}2)$, giving $R_p/\sqrt{n+2}\to C(p)=\int_0^1pt^{p-1}/z_t\,dt$:
$C(1.5)=2.2278$, $C(2)=1.4065$, $C(4)=0.8186$ [heuristic asymptotics; confirmed numerically at $n=800$ to $0.06\%/0.04\%/0.3\%$ for $p=1.5/2/4$, §6.2].

### 5.3 Ball indicator
$\{M1_B>t\}=B(0,R_t)$, $R_t=\sup\{a+r:|B(ae_1,r)\cap B|>t|B(ae_1,r)|\}$ (rotation invariance; balls of positive density meet $B$, so the union
of their rotations is a ball), and $R_p(1_B)=\int_0^1pt^{p-1}R_t^ndt$ [proved formula]. Numerically $R_{1/2}\to\sqrt2$ ($1.4159$ at $n=320$)
and $R_p(1_B)\ge2^{n/2-p}$ holds with room (§6.1). Heuristic: concentration puts the mass of $B(c,r)$ near $|y|^2=|c|^2+r^2$, so density
$\approx1$ iff $|c|^2+r^2\le1$, and $\max(a+r)$ under $a^2+r^2\le1$ is $\sqrt2$.

### 5.4 Conjecture and obstacle
**Conjecture 5.4** [open]. $c_{\rm ball}(n,p)\to\infty$ as $n\to\infty$, for every fixed $p>1$.
Evidence: §5.1–5.3 and all numerics. Mechanism: a ball of radius $r$ reaches distance $r$ from its centre but its one-dimensional marginals
have width $r/\sqrt n$ (reach/width $=\sqrt n$; for cubes in coordinate directions this ratio is $1$, which is why slabs are extremal-like
for cubes). Obstacle to a proof: turning local gains ($e^{c\sqrt n}$ volume gain around each density ball) into a global bound requires a
covering argument with overlap $o(\text{gain})$; Vitali/Besicovitch lose $5^n$ or $B(n)$.

## 6. Numerics (code in `code_A/`, details in `code_A/README.md`)
### 6.1 Ball indicator, ball basis (`ball_indicator.py`, exact lens volumes)
| n | $R_{1/2}$ | $R_{1/10}$ | $R_p$, p=1.5 | $R_p$, p=2 | $R_p$, p=4 | $2^{n/2-2}$ |
|---|---|---|---|---|---|---|
| 1 | 2.962 | 18.52 | 5.001 | 3.000 | 1.671 | 0.35 |
| 5 | 1.567 | 2.480 | 24.5 | 10.95 | 4.23 | 1.41 |
| 20 | 1.448 | 1.724 | 2.29e4 | 4.47e3 | 554 | 256 |
| 80 | 1.422 | 1.537 | 4.5e16 | 4.4e14 | 1.3e12 | 2.7e11 |
| 320 | 1.416 | 1.470 | 1.8e66 | 2.1e59 | 2.2e51 | 3.7e47 |
($n=1$: exact value $\frac{p+1}{p-1}$ reproduced.)

### 6.2 Slab, ball basis (`ball_slab.py`, exact Beta marginal)
$R_p/\sqrt{n+2}$ at $p=1.5/2/4$: $n=10$: $2.20/1.40/0.82$ (raw $R_p$: 7.6, 4.8, 2.8); $n=100$: $2.2242/1.4054/0.8226$; $n=800$:
$2.2264/1.4059/0.8211$; limits $C(p)=2.2278/1.4065/0.8186$. $n=2$: $R_2=2.98<3$ — in the plane, discs do slightly worse than squares on slabs.
Cubes: exactly $\frac{p+1}{p-1}=5/3/1.667$ in every $n$.

### 6.3 Cubes (`cube_products.py`)
$\rho(g)$ at $p=1.5/2/4$: indicator $1.800/1.667/1.400$ (exact $\frac{p+3}{p+1}$; numerics within $0.15\%$); Gaussian $1.768/1.693/1.604$;
$e^{-|y|}$: $1.714/1.642/1.563$. So $R_p(g^{\otimes n})\ge\rho^n$ grows exponentially.

### 6.4 FPL / PL for voxel sets (`fpl_lp_2d.py`, `fpl_lp_nd.py`)
LP: minimise $\sum\lambda_Q|Q|$ over grid-aligned cubes $Q\subset V$ touching $\partial V$, subject to coverage $\ge1$ on every voxel; MILP
with equality constraints for exact partitions. Results: 33 planar sets on a $24\times24$ grid; 10 large planar sets on $48\times48$
(disc of radius 23.4, annulus, triangle, ellipse, 6 smoothed random blobs); 10 sets in $10^3$ (voxel balls of radius 3.5–4.6, a shell,
6 random blobs); 300 random planar sets ($14\times14$) and 100 random 3D sets ($7^3$). In every case the LP optimum equals $|V|$ to
$10^{-14}$, and every MILP run (all 53 structured sets and every tenth random set: 93 runs) found an exact partition. Since grid-aligned
cubes are admissible cubes, the 0/1 solutions are exact certificates of (PL) for those 93 sets; for the remaining 360 sets (FPL) holds up
to the LP tolerance.

### 6.5 KLS set, local versus global (`kls_local_vs_global.py`)
Lower bounds for $t|\{M1_E>t\}|/|E|$, $E=[0,1]^2\setminus[\frac12,1]^2$: local operator (squares inside $[0,1]^2$): $1.026$ ($t=0.8$),
$1.035$ ($t=0.875$), $1.027$ ($t=0.95$); global operator: $1.430$ ($t=0.8$), $1.271$ ($t=0.875$), $1.144$ ($t=0.95$).

### 6.6 Question (b) (`lambda_newton.py`)
$\kappa_n(\lambda)$ at $\lambda=0.01/0.1/0.3$: $n=3$: $1.0100/1.1016/1.3140$; $n=5$: $1.0303/1.3345/2.2396$; $n=10$: $1.0829/2.151/8.367$.
Compare $(1+\lambda)^n$ at $\lambda=0.1$: $1.331$ ($n=3$), $1.611$ ($n=5$), $2.594$ ($n=10$). For $n=3$ the full ratio gives
$\|M_\lambda f\|_p/\|f\|_p-1=0.0136/0.0453/0.154$ at $p=4$ and $\lambda=0.03/0.1/0.3$, versus $(1+\lambda)^3-1=0.093/0.331/1.197$; the
pointwise sup of $M_\lambda f/f$ on the grid equals $\kappa_3(\lambda)$ to $5\cdot10^{-6}$.

## 7. Question (b): λ → 0
**7.1** [KNOWN] $n=1,2$, any $K$: $M_\lambda\ge M_0$, and the centered inequality holds (Zbarsky, J. Geom. Anal. 31 (2021); explicit on
$\mathbb R$: Ivanisvili–Zbarsky, C. R. Math. 357 (2019), $\|M_0f\|_p\ge(\frac p{2(p-1)})^{1/p}\|f\|_p$ for $p<2$; Pérez Lázaro, JMAA 486
(2020)). So $\varepsilon^*(n,p,\lambda)\ge\varepsilon^*(n,p,0)>0$ uniformly in $\lambda$.

**7.2 Lemma** [proved; standard]. For every $K$ and $\lambda\in[0,1]$: $M_\lambda f\ge(\frac{1+\lambda}2)^nM_1f$. Hence
$1+\varepsilon^*(n,p,\lambda)\ge(\frac{1+\lambda}2)^n(1+\varepsilon^*(n,p,1))$.
*Proof.* Let $S=c+rK\ni x$, so $\|x-c\|_K\le r$. Put $s=\frac{1-\lambda}{1+\lambda}r$, $\tau=\min(s,\|x-c\|_K)$,
$c'=c+\tau\frac{x-c}{\|x-c\|_K}$ ($c'=c$ if $x=c$) and $S'=c'+(r+s)K$. Then $S'\supset S$ since $\|c-c'\|_K\le s$, and
$\|x-c'\|_K=\max(\|x-c\|_K-s,0)\le r-s=\lambda(r+s)$, so $x\in\lambda S'$, and
$\langle f\rangle_{S'}\ge(\frac r{r+s})^n\langle f\rangle_S=(\frac{1+\lambda}2)^n\langle f\rangle_S$. $\square$
With IJN this is explicit but positive only for $\lambda>1-O(\frac1{np^2B(n)})$; with Thm 3.3 (conditional) for cubes, for
$\lambda>2(1-\frac1p)^{1/(np)}-1\approx1-\frac2{np^2}$.

**7.3 Proposition** [proved; NEW AS FAR AS WE CAN TELL]. Balls, $n\ge3$, $f=\min(1,|x|^{2-n})$, $\lambda\in[0,1]$. Let
$\kappa_n(\lambda)=\max\big\{\max_{\lambda\le v\le1+\lambda}\tfrac12v^{n-2}(n-(n-2)(v-\lambda)^2),\ \tfrac n2\lambda^{n-2}\big\}$.
Then $M_\lambda f\le\kappa_n(\lambda)f$ pointwise, hence $\varepsilon^*(n,p,\lambda)\le\kappa_n(\lambda)-1$ for every $p>\frac n{n-2}$, and
$\kappa_n(\lambda)=1+(n-2)\lambda+O(n^2\lambda^2)$.
*Proof.* Newton: $f(x)=\int_{S^{n-1}}|x-z|^{2-n}d\sigma(z)$ ($\sigma$ normalised surface measure). For a point charge,
$\langle|\cdot-z|^{2-n}\rangle_{B(c,r)}=g(|c-z|,r)$ with $g(a,r)=a^{2-n}$ for $a\ge r$ and $g(a,r)=\frac12r^{2-n}(n-(n-2)a^2/r^2)$ for
$a<r$ (mean value property outside; explicit potential of a uniform ball inside). Fix $x$, $z$ and a ball $B(c,r)$ with $|x-c|\le\lambda r$;
put $\rho=|x-z|$, $u=r/\rho$. Since $g$ is non-increasing in $a$ and $a=|c-z|\ge\max(\rho-\lambda r,0)$, the ratio
$g(|c-z|,r)/\rho^{2-n}$ is at most $(1-\lambda u)^{2-n}$ if $1-\lambda u\ge u$, at most $\frac12u^{2-n}(n-(n-2)(u^{-1}-\lambda)^2)$ if
$\lambda u<1<(1+\lambda)u$, and at most $\frac n2u^{2-n}$ if $\lambda u\ge1$. With $v=1/u$ the first expression is $\le(1+\lambda)^{n-2}$,
which is the value of the second at $v=1+\lambda$, and the third is $\le\frac n2\lambda^{n-2}$; so the ratio is $\le\kappa_n(\lambda)$.
Integrating in $\sigma(dz)$: $\langle f\rangle_{B(c,r)}\le\kappa_n(\lambda)f(x)$. Expansion: the interior maximiser is
$v=1+\frac{n-1}n\lambda+O(\lambda^2)$ with value $1+(n-2)\lambda+O(n^2\lambda^2)$. $\square$
Since the gain is attained only as $|x|\to\infty$ and $f^p$ has heavier tails as $p\downarrow\frac n{n-2}$, the bound should be sharp for
this $f$ in that limit [heuristic; the grid supremum of $M_\lambda f/f$ matches $\kappa_3(\lambda)$, §6.6].

**7.4** Balls, $n\ge3$, $p<\frac n{n-2}$ ("below the fixed-point range"): uniformity in $\lambda$ is equivalent to $\varepsilon^*(n,p,0)>0$
(centered inequality, P089-Q1, open). Known: true for $p<p_1(n)$, where $1+\frac1{(p_1-1)B(n)}=2^{np_1}$ (from $M_0\ge2^{-n}M_1$ and IJN)
[KNOWN, openness file]. Prop. 4.1 does not help here (it uses non-centred bodies at $x$, and radial functions include the fixed
points). No new explicit $\lambda$-dependence for general $f$ is obtained [open]; IJN's compactness argument (Lemma 1) remains the only
route to $\varepsilon^*(n,p,\lambda)>0$ for small $\lambda$, $p\ge p_1(n)$.

## 8. Failed or excluded routes
- [failed] One-sided corner cubes $M^{++}f(x)=\sup_s\langle f\rangle_{x+[0,s]^n}$: for $f=1_{[0,1]^2}$ and $t\to1$, the level set is $E$ plus two
  strips $\{d<(1-t)(1-y)\}$ of area $\frac{1-t}2$ each plus a corner of area $\frac{(1-t)^2}2+O((1-t)^3)$, so
  $t|\{M^{++}1_E>t\}|=1-\frac{(1-t)^2}2+O((1-t)^3)<1=|E|$: the rising-sun inequality fails for corner cubes.
- [failed] Bellman function route (IJN Thm 2) with cube families: dyadic-type cube families are at best $2^n$-dense, giving the constant
  $\frac{2^{np}-1}{2^{np}-2^n}\to1$.
- [failed] Centred-kernel minorants $M_1f\ge\sup_rk_r*f$ with radial $k_r$: superharmonic $f$ are fixed points for $p>\frac n{n-2}$.
- [failed for balls, heuristic] The ball analogue of (PL): curvilinear triangles between three mutually tangent discs have no boundary
  arc of $U$, so they cannot be covered by discs touching $\partial U$ without overlap; the level-set route does not transfer to balls.
- [heuristic] The local version of (PL) (cubes inside $Q_0$, meeting $Q_0\setminus U$) fails for the KLS set (§3.5); Thm 3.3 is global.
- [failed] Product test functions, cube indicators and cross-polytope indicators as candidates for ratio $\to1$ (cube basis): all grow
  exponentially (§4.3, §4.4, §6.3).

## 9. Novelty searches (2026-12-09)
- OpenAlex `cites:W2277224243` (IJN): 5 works — Lerner 2026 (BLMS, restricted reverse weak type, constant via Besicovitch),
  Ivanisvili–Zbarsky 2019, Zbarsky 2019/21, Pérez Lázaro 2020, an Orlicz-space paper. None addresses the dimension dependence.
- arXiv API: "uncentered maximal" + lower; "reverse weak" + maximal; maximal function + lower bound + dimension; uncentered + maximal +
  dimension. Abstract pages checked: 2601.19272 (Lerner; states that the behaviour of $C_n(\lambda)$ as $\lambda\to1^-$ "has not been
  investigated, even in the cubic case"), 2210.00526 (Pan–Dong, Besicovitch spaces), 1009.1359 (Aldaz–Colzani–Pérez Lázaro, moduli of
  continuity), 2008.07810 (sunrise strategy, regularity).
- zbMATH API: "uncentered maximal function" (55 hits, none on lower $L^p$ bounds besides IJN), "reverse weak type maximal operator"
  (48; only Lerner 2026 relevant), "Lerner inequality maximal function lower bound", "maximal function lower bound dimension",
  "Ivanisvili Jaye Nazarov".
- Web: reverse Hardy inequality for monotone functions (sharp constant $\frac p{p-1}$: Bergh–Burenkov–Persson 1994, Renaud 1986) — KNOWN;
  partition of open sets into cubes touching the boundary / rising sun for cubes — found KLS 2005 (exact local version false for cubes,
  true for rectangles) and the Whitney/Calderón–Zygmund decompositions; no statement of (FPL)/(PL) or of Thm 3.3 found.
- Labels: Prop. 2.1 monotonicity, Thm 3.3 (reduction and the voxel formulation), Props 4.3, 5.1, 5.2, 7.3 and the numerics:
  NEW AS FAR AS WE CAN TELL (4.3, 5.1, 5.2 are elementary). Lemma 3.1 technique, Prop. 4.1 ingredient, 7.1: KNOWN. Lemma 7.2: standard
  (not searched separately).

## 10. Smallest missing lemma
**Lemma (FPL$_n$).** Every finite union $V$ of closed unit cubes of the lattice $\mathbb Z^n$ admits a fractional partition by cubes
contained in $V$ and meeting $\partial V$: there are cubes $Q_i\subset V$, $Q_i\cap\partial V\ne\emptyset$, and $\lambda_i>0$ with
$\sum_i\lambda_i1_{Q_i}=1$ a.e. on $V$.

By Thm 3.3 this gives $c_{\rm cube}(n,p)=\frac p{p-1}$ for that $n$, i.e. the sharp dimension-free answer to (a) for cubes. Restricted to
cubes aligned with the grid $2^{-j}\mathbb Z^n$ it becomes a finite LP for each $V$ and $j$ (a sufficient condition). It is true for $n=1$;
in $n=2,3$ the lattice-cube LP certifies it for all 453 tested sets, with exact partitions in all 93 integer-program runs. Weaker versions that still
answer (a) for cubes positively: (FPL$_{n,C}$) with $C$ independent of $n$ (covers by cubes $Q_i\not\subset{\rm int}V$ with
$\sum\lambda_i1_{Q_i}\ge1_V$, $\sum\lambda_i|Q_i|\le C|V|$) gives a dimension-free bound for indicators for any $C$ and for all $f$ when
$C<\frac p{p-1}$; alternatively, an IJN-type cover of $\{f>t\}$ by cubes with averages exactly $t$ whose overlap on $\{f<t\}$ is at most $B$
independent of $n$ gives $c_{\rm cube}\ge1+\frac1{(p-1)B}$.
