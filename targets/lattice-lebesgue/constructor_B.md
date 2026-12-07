# N223 — constructor B: corners, multiscale localization, and the planar case (Q$^*_2$)

Curated by Paata Ivanisvili

Version 1 (2026-12-07). Target: `targets/lattice-lebesgue`, problem (Q$^*_2$) and Example O of `constructor_A.md` §7.
Tags: [proved] = complete proof here (or a cited theorem whose hypotheses are checked); [conditional on X]; [numerical] = evidence only;
[failed] = a route that was tried and does not work, with the reason.

## 0. Summary

| # | Statement | Status | Novelty |
|---|---|---|---|
| L1 | Localization: $\|f\cdot\hat\mu(\cdot-v)\|_W\le\|f\|_W$ for every probability measure $\mu$ on $\mathbb T^2$ and $v\in\mathbb Z^2$ | [proved] §1 | standard |
| TC | **Clean corner theorem.** If near a point $p$ (radius $r$) the set $R$ coincides with the lattice points of $p+C$, or with those of the complement of $p+C$, where $C$ is a finite union of closed sectors lying in an open half-plane, then $\|R\|\ge\frac{C_0^2}{16}[\ln^2(c_Cr)-c'_C]-1$; $R$ is arbitrary outside the ball, $p\in\mathbb R^2$ arbitrary | [proved] §2 | extends Travaglini 1993 (one convex angle, a remark without proof) to reflex and multi-sector corners, arbitrary positions and arbitrary sets outside the ball |
| C2 | **Example O satisfies (C)**: $\|\mathbb Z^2\cap(NW_O+b)\|\ge\frac{C_0^2}{16}[\ln^2(0.0041N)-2.41]$ for $N\ge323$, all $b\in\mathbb R^2$ | [proved] §2 | **corrects `NOTE.md` C9 and `constructor_A.md` §7: Example O is not open.** In substance it is Travaglini's remark on "partially polygonal sets" |
| C3 | Every bounded $W$ with one isolated corner (two boundary segments meeting at an angle $\neq\pi$) satisfies (C), uniformly in translations | [proved] §2 | partly known (Travaglini, convex angles) |
| TA | **Multiscale localization:** $\|F\|_1\ge\frac14\sum_{a,b\ge1}\int_{D_{a,b}}|F*\nu_{a,b}|$ with dyadic frequency boxes $D_{a,b}$ and matched windows whose spatial centres may depend on $(a,b)$; general form with any windows of bounded overlap | [proved] §3 | new as far as we know |
| LQ | Quadrant model: $\int_{\{1/(2L)\le\|s\|<1/L\}}\big|\sum_{j\ge0}\hat\beta(j/L)e(js)\big|ds\ge0.132$ for $L\ge8$ (numerically $0.222$) | [proved] §4 | elementary |
| TB | **Perturbation theorem:** $\|R\|\ge\frac14\sum_{(a,b)}[\,0.0174-\delta_{a,b}(R\triangle S_{a,b})^{1/2}]_+$, $S_{a,b}$ a lattice quadrant with any vertex and orientation, $\delta_{a,b}$ a weighted density at scales $(2^a,2^b)$ | [proved] §4 | new as far as we know |
| B1–B4 | Corollaries: explicit constants for clean right-angle corners without the MPS constant; protrusions on $m$ lines; wedges and cusps at the corner; sparse protrusions | [proved] §4 | |
| D | Necessary structure of a counterexample to (Q$^*_2$) | [proved] §5 | |
| ML-B | Missing lemma: an integrality-based lower bound on dyadic frequency boxes | open, §6 | |
| — | Routes that fail | [failed] §7 | |
| — | Numerics | [numerical] §8 | |

**Main finding.** The obstruction behind Example O (no fat extreme in any lattice direction, so no fibre or coset argument) is
irrelevant once one localizes: a window at a corner of the square sees only the corner. Example O and all sets with an isolated corner
satisfy (C).

**Main remaining gap.** (Q$^*_2$) for sets $R$ in which, near every corner of $Q_N$ and at almost all dyadic scale pairs, the protrusions
$R\setminus Q_N$ have positive weighted density, and which have no clean corner of radius $N^{\varepsilon}$ anywhere. Every tool used
here (and in `constructor_A.md`) controls positive-density perturbations only in $L^2$, and the fractional relaxation of (Q$^*_2$) is
false. A proof must use integrality on dyadic frequency boxes (§6).

## 1. Notation and cited facts

$\mathbb T=\mathbb R/\mathbb Z$, $e(x)=e^{2\pi ix}$, $\|s\|$ is the distance from $s$ to $\mathbb Z$. For $f\in\ell^1(\mathbb Z^2)$ put
$F_f(t)=\sum_kf(k)e(k\cdot t)$ and $\|f\|_W=\int_{\mathbb T^2}|F_f|$. For finite $A\subset\mathbb Z^2$, $\|A\|=\|1_A\|_W$, and $Q_N=\{0,\dots,N-1\}^2$.
$C_0=C_{\rm MPS}\in(0,1]$ is the constant of (F3).

- (F1) [standard] $\|f\|_W$ is invariant under $f\mapsto f(\cdot-u)$ ($u\in\mathbb Z^2$), $f\mapsto f\circ U^{-1}$ ($U\in GL_2(\mathbb Z)$) and
  $f\mapsto f\,e(k\cdot\theta)$ ($\theta\in\mathbb T^2$).
- (F2) [standard] Fejér: for an integer $M\ge1$ and $\Phi_M(j)=(1-|j|/M)_+$, $\sum_j\Phi_M(j)e(js)=K_M(s)=M^{-1}(\sin\pi Ms/\sin\pi s)^2\ge0$ and
  $\int_{\mathbb T}K_M=1$. Hence $\Phi_M^{\otimes2}(k)=\Phi_M(k_1)\Phi_M(k_2)$ is $\hat\mu(k)$ for the probability measure $\mu=K_M\otimes K_M\,ds$.
- (F3) [McGehee–Pigno–Smith, Ann. of Math. 113 (1981); as stated in `constructor_A.md` (F3)] For integers $a_1<\dots<a_m$ and $u_j\in\mathbb C$:
  $\int_0^1|\sum_ju_je(a_jt)|dt\ge C_0\sum_j|u_j|/j$. (Zero coefficients are allowed: dropping them only lowers the ranks.)
- (F4) [Hanson, arXiv:2003.01561, Thm 1.2; weighted form, proved here] For finitely supported $f$ on $\mathbb Z^2$ let $f_m(y)=f(m,y)$ and let
  $m_1<\dots<m_J$ be the $m$ with $f_m\not\equiv0$. Then $\|f\|_W\ge C_0\sum_{j}\|f_{m_j}\|_W/j$.
  *Proof.* $F_f(t,y)=\sum_je(m_jt)F_{f_{m_j}}(y)$. Apply (F3) in $t$ for fixed $y$ with $u_j=F_{f_{m_j}}(y)$ and integrate in $y$. Nothing uses
  0/1 coefficients. ∎ In particular, if $f_m\equiv0$ for $m<m_0$, then $\|f\|_W\ge C_0\sum_{i\ge0}\|f_{m_0+i}\|_W/(i+1)$, because column
  $m_0+i$ has rank at most $i+1$.

**Lemma 1 (localization)** [proved; standard, used at polyhedral vertices by Travaglini, Colloq. Math. 65 (1993)]. Let $\mu$ be a Borel
probability measure on $\mathbb T^2$, $\hat\mu(k)=\int e(-k\cdot s)d\mu(s)$, $v\in\mathbb Z^2$, $f\in\ell^1(\mathbb Z^2)$. Then
$\|f\,\hat\mu(\cdot-v)\|_W\le\|f\|_W$.

*Proof.* $\sum_kf(k)\hat\mu(k-v)e(k\cdot t)=\int F_f(t-s)\,e(v\cdot s)\,d\mu(s)$. Take absolute values, integrate in $t$ and use Fubini. ∎

## 2. Clean corners; Example O

**Definitions.** A *cone* is $C=\bigcup_{i=1}^q\Sigma_i$, with $\Sigma_i$ closed convex sectors with vertex $0$ and nonempty interior. $C$ is
*admissible* if there are a primitive $\pi\in\mathbb Z^2$ and $\gamma\in(0,1]$ with $\pi\cdot x\ge\gamma|\pi||x|$ for all $x\in C$, i.e.
$C\setminus\{0\}$ lies in an open half-plane. Every convex sector of angle $<\pi$ is admissible: take $\pi$ in the interior of the dual
cone, which contains rational directions. A finite $R\subset\mathbb Z^2$ has a *clean corner of type $C$ and radius $r$ at $p\in\mathbb R^2$* if,
with $B=B(p,r)$,

- (convex type) $\mathbb Z^2\cap(p+{\rm int}\,C)\cap B\subset R\cap B\subset p+C$, or
- (complementary type) $(\mathbb Z^2\cap B)\setminus(p+C)\subset R\cap B\subset\mathbb Z^2\setminus(p+{\rm int}\,C)$.

Lattice points on the boundary rays of $p+C$ may or may not belong to $R$.

For admissible $C$ fix $U\in GL_2(\mathbb Z)$ with first row $\pi$ (it exists because $\pi$ is primitive) and set $\kappa=\|U^{-1}\|_{\rm op}$,
$\gamma'=\gamma|\pi|/\|U\|_{\rm op}$, and $\ell_C$ = the length of $UC\cap\{x_1=1\}$.

**Theorem C** [proved]. Let $C$ be admissible, $R\subset\mathbb Z^2$ finite with a clean corner of type $C$ and radius $r\ge16\kappa/\gamma'$ at
some $p\in\mathbb R^2$. Then
$$\|R\|\ \ge\ \frac{C_0^2}{16}\Big[\ln^2\frac{\ell_C\gamma'r}{12\kappa}-\ln^2(q+e+\ell_C)\Big]-\epsilon,$$
with $\epsilon=0$ for the convex type and $\epsilon=1$ for the complementary type.

*Proof.* (a) *Change of variables.* By (F1) replace $R,p,C$ by $R'=UR$, $p'=Up$, $C'=UC$. Since $|U^{-1}(y-p')|\le\kappa|y-p'|$,
$UB(p,r)\supset B(p',r')$ with $r'=r/\kappa$, so $R'$ has a clean corner of the same kind, type $C'$ and radius $r'$ at $p'$. For
$y=Ux\in C'$: $y_1=\pi\cdot x\ge\gamma|\pi||x|\ge\gamma'|y|$. Hence $C'\cap\{x_1=h\}=h\,(C'\cap\{x_1=1\})$ is a union of at most $q$
closed segments of total length $\ell_Ch$, contained in the disc of radius $h/\gamma'$ about $0$.

(b) *Window.* Pick $v\in\mathbb Z^2$ with $|v-p'|_\infty\le\frac12$, let $M=\lfloor r'/\sqrt2\rfloor$ ($\ge11$) and $w=\Phi_M^{\otimes2}(\cdot-v)$. By (F2) and
Lemma 1, $\|R'\|\ge\|w1_{R'}\|_W$ and $\|w\|_W=1$. The support of $w$ is $\{|k_i-v_i|\le M-1\}\subset B(p',\sqrt2(M-1)+1/\sqrt2)\subset B(p',r')$.
Let $\Lambda=(R'\cap{\rm supp}\,w)$ in the convex case and $\Lambda=({\rm supp}\,w\cap\mathbb Z^2\cap(p'+C'))\setminus R'$ in the complementary case. In
both cases $\mathbb Z^2\cap(p'+{\rm int}\,C')\cap{\rm supp}\,w\subset\Lambda\subset p'+C'$, and $w1_{R'}=w1_\Lambda$, resp. $w1_{R'}=w-w1_\Lambda$. So
$\|R\|\ge\|w1_\Lambda\|_W-\epsilon$.

(c) *Columns.* Columns $m<p'_1$ of $\Lambda$ are empty. Let $m_0=\lceil p'_1\rceil$, $m=m_0+i$ ($i\ge0$), $h=m-p'_1\in[i,i+1)$. The open
segments of $(p'+{\rm int}\,C')\cap\{x_1=m\}$ have total length $\ell_Ch$ and number at most $q$; an open interval of length $\ell$ contains at
least $\ell-1$ integers; so the column $\Lambda_m$ has at least $\ell_Ci-q$ points. Each $k\in\Lambda_m$ has $|k-p'|\le h/\gamma'\le(i+1)/\gamma'$, so
$|k_j-v_j|\le(i+1)/\gamma'+\frac12\le M/2$ whenever $i\le I:=\lfloor\gamma'(M-1)/2\rfloor-1$, and then $w(k)\ge\frac14$. By (F3) on the column (the
coefficients are in $[\frac14,1]$): $\|(w1_\Lambda)_m\|_W\ge\frac{C_0}{4}\sum_{j\le\#\Lambda_m}\frac1j\ge\frac{C_0}4\ln(1+\ell_Ci-q)\ge\frac{C_0}{4}\ln\frac{\ell_Ci}{2}$ if
$\ell_Ci\ge2q$.

(d) *Hanson.* By (F4), $\|w1_\Lambda\|_W\ge\frac{C_0^2}{4}\sum_{i_1\le i\le I}\frac{\ln(\ell_Ci/2)}{i+1}$ with $i_1=\lceil\max(2q,2e)/\ell_C\rceil\ge1$. For $x\ge i_1$
the function $\ln(\ell_Cx/2)/x$ decreases, and $\frac1{i+1}\ge\frac1{2i}$, so the sum is at least
$\frac12\int_{i_1}^{I}\frac{\ln(\ell_Cx/2)}{x}dx=\frac14[\ln^2(\ell_CI/2)-\ln^2(\ell_Ci_1/2)]$, and $\ell_Ci_1/2\le\max(q,e)+\ell_C/2\le q+e+\ell_C$.
Finally $I\ge\frac{\gamma'r'}{2\sqrt2}-\gamma'-2\ge\frac{\gamma'r'}{6}$ because $\gamma'r'\ge16$ and $\gamma'\le1$, so $\ell_CI/2\ge\ell_C\gamma'r/(12\kappa)$. ∎

*Right angle.* For $C=[0,\infty)^2$: $\pi=(1,1)$, $\gamma=2^{-1/2}$, $U=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, $\kappa=\|U\|=\frac{1+\sqrt5}2$,
$\gamma'=0.618$, $UC=\{0\le y_2\le y_1\}$, $\ell_C=1$, $q=1$. Theorem C reads $\|R\|\ge\frac{C_0^2}{16}[\ln^2(0.0318\,r)-2.41]$ for $r\ge42$.
By reflections ($\in GL_2(\mathbb Z)$) the same holds for the other three orientations.

**Corollary C1 (geometric form)** [proved]. Let $W\subset\mathbb R^2$ be bounded and suppose that for some $x_0$, $\varepsilon>0$ and admissible
$C$, $(x_0+{\rm int}\,C)\cap B(x_0,\varepsilon)\subset W\cap B(x_0,\varepsilon)\subset x_0+C$, or the complementary version holds. Then
for every real $N\ge16\kappa/(\gamma'\varepsilon)$ and every $b\in\mathbb R^2$, $\mathbb Z^2\cap(NW+b)$ has a clean corner of the same type and
radius $N\varepsilon$ at $Nx_0+b$, so $\|\mathbb Z^2\cap(NW+b)\|\ge\frac{C_0^2}{16}[\ln^2(\ell_C\gamma'\varepsilon N/(12\kappa))-\ln^2(q+e+\ell_C)]-1$.
No other regularity of $W$ is used. In particular, if $W$ also contains a ball, then $W$ satisfies (C) for $n=2$.

Instances: a boundary point near which $\partial W$ consists of two segments meeting at an angle in $(0,\pi)$ (convex type) or in $(\pi,2\pi)$
(complementary type, the complement being a convex sector); every vertex of a polygon; finitely many sectors with a common vertex inside
an open half-plane, and their complements.

**Corollary C2 (Example O)** [proved]. Let $W_O=[0,1]^2\cup T_1\cup\dots\cup T_4$ as in `constructor_A.md` §7, so $T_1=\{(2-s,y):0<s\le1,
|y-\frac12|\le g(s)\}$ with $0\le g\le e^{-1}$, and $T_2,T_3,T_4$ are its rotations by multiples of $\pi/2$ about $(\frac12,\frac12)$.
Each $T_i$ lies in the outer strip on one side of the square, within distance $e^{-1}$ of that side's midpoint line, so it stays at
distance at least $\frac12-e^{-1}>0.13$ from every corner of the square. Hence $W_O\cap B(0,0.13)=[0,1]^2\cap B(0,0.13)$, a clean
right-angle corner of radius $0.13$, and by Corollary C1
$$\|\mathbb Z^2\cap(NW_O+b)\|\ \ge\ \frac{C_0^2}{16}\big[\ln^2(0.0041N)-2.41\big]\qquad(N\ge323,\ b\in\mathbb R^2).$$
So Example O satisfies (C). This contradicts the classification of Example O as open in `NOTE.md` (C9) and `constructor_A.md` §7. The
fibre and coset methods fail for $W_O$ only because they need a fat extreme of the whole set in a lattice direction; localization makes
the global shape irrelevant. Constructor A's numerics ($L_N(W_O)/\ln^2N\in[0.95,1.11]$, $16\le N\le384$) are consistent with this.

*Relation to the literature.* Travaglini (Colloq. Math. 65 (1993), section "More general Dirichlet kernels") calls $V\subset\mathbb R^2$
*partially polygonal* if it is compact, the closure of an open set, contains $0$ in its interior, has boundary of finite upper Minkowski
measure, and agrees with an angle $W$ on some disc $B(a,\varepsilon)$. He remarks that the Lebesgue constants of $\mathbb Z^2\cap NV$ "range
from $\log^2(N)$ to $N^{1/2}$", referring to the proof of his Theorem 1 (a smooth cut-off at a vertex, then Yudin's argument). $W_O-(\frac12,\frac12)$
is partially polygonal, so the conclusion of Corollary C2 is, in substance, that remark. What is new here: a complete proof with
constants; uniformity in all real translations, so the vertex need not be a lattice point and dilation about any centre is allowed;
reflex and multi-sector corners; and no hypothesis on $W$ away from the corner (no Minkowski condition, no ball, no compactness). Note
that `AUDIT.md` records the vertex localization only for integer polyhedral sets.

**Corollary C3 (for (Q$^*_2$))** [proved]. If $Q_N\subset R$ and the protrusions $R\setminus Q_N$ avoid $B(v,r)$ for one corner $v$ of $Q_N$, then
$\|R\|\ge\frac{C_0^2}{16}[\ln^2(0.0318r)-2.41]$, for any $C$ and any $R\subset[-CN,CN]^2$. In particular (Q$^*_2$) holds for every family in
which some corner of $Q_N$ is clean up to radius $N^{\varepsilon}$, with constant $\varepsilon^2C_0^2/16\cdot(1-o(1))$.

## 3. Multiscale localization

**Theorem A$_0$ (general form)** [proved]. Let $(D_i)_{i\in I}$ be measurable subsets of $\mathbb T^2$, $\mu_i$ probability measures on $\mathbb T^2$
and $\nu_i$ complex measures with $|\nu_i|\le\mu_i$. If $\sum_i1_{D_i-{\rm supp}\,\mu_i}\le K$ pointwise, then for every $F\in L^1(\mathbb T^2)$,
$\sum_i\int_{D_i}|F*\nu_i|\le K\|F\|_1$.

*Proof.* $\int_{D_i}|F*\nu_i|\le\int_{D_i}\int|F(t-s)|d\mu_i(s)dt=\int|F(u)|\,\mu_i(D_i-u)\,du$, and $\mu_i(D_i-u)\le1_{D_i-{\rm supp}\,\mu_i}(u)$. Sum
over $i$. ∎

With $\nu_i=e(v_i\cdot s)\mu_i$ and $F=F_f$, $F*\nu_i=F_{f\cdot\hat\mu_i(\cdot-v_i)}$; the spatial centre $v_i\in\mathbb Z^2$ is free for each $i$.
Frequency centres are also allowed: replacing $\mu_i$, $\nu_i$ by translates moves the boxes.

**Dyadic instance.** Let $\beta(x)=8(1-8|x|)_+$ (a triangle of mass $1$ on $[-\frac18,\frac18]$), $\hat\beta(\xi)=\big(\frac{\sin(\pi\xi/8)}{\pi\xi/8}\big)^2$,
$\rho_L(s)=L\beta(Ls)$, so $\hat\rho_L(\xi)=\hat\beta(\xi/L)$ and ${\rm supp}\,\rho_L\subset[-\frac1{8L},\frac1{8L}]$. For $a,b\ge1$ let $L_1=2^a$, $L_2=2^b$,
$S_a=\{2^{-a-1}\le\|s\|<2^{-a}\}$ (measure $2^{-a}$), $D_{a,b}=S_a\times S_b$, $\mu_{a,b}=\rho_{L_1}\otimes\rho_{L_2}$, and
$w_{a,b}(k)=\hat\beta(k_1/L_1)\hat\beta(k_2/L_2)$.

**Theorem A** [proved]. For every $f\in\ell^1(\mathbb Z^2)$ and every choice of centres $v_{a,b}\in\mathbb Z^2$,
$$\|f\|_W\ \ge\ \frac14\sum_{a,b\ge1}\int_{D_{a,b}}\Big|\sum_kf(k)\,w_{a,b}(k-v_{a,b})\,e(k\cdot t)\Big|\,dt.$$

*Proof.* $D_{a,b}-{\rm supp}\,\mu_{a,b}\subset S'_a\times S'_b$, $S'_a=\{\frac38 2^{-a}\le\|s\|<\frac98 2^{-a}\}$. For fixed $x=\|s\|$ the admissible
$a$ satisfy $\log_2\frac{3}{8x}\le a<\log_2\frac{9}{8x}$, an interval of length $\log_23<2$, so at most two $a$ qualify. Hence $K=4$ in
Theorem A$_0$. ∎

The point of Theorem A: the box $D_{a,b}$ has measure $1/(L_1L_2)$, so on it any perturbation is controlled in $L^2$ at the cost of a
factor $(L_1L_2)^{-1/2}$, and the window is matched to the box (uncertainty principle), so the box sees only the structure of $f$ at
scale $(L_1,L_2)$ around $v_{a,b}$.

## 4. The quadrant model and the perturbation theorem

**Lemma Q** [proved]. For real $L\ge8$ let $g_L(s)=\sum_{j\ge0}\hat\beta(j/L)e(js)$ and $S_L=\{\frac1{2L}\le\|s\|<\frac1L\}$. On $S_L$:
${\rm Re}\,g_L=\frac12$ and $|{\rm Im}\,g_L|\ge\frac12\cot\frac{9\pi}{8L}\ge0.1321L$. Hence $\int_{S_L}|g_L(\pm s)|ds\ge0.1321$.

*Proof.* Let $P_L(u)=\sum_{j\in\mathbb Z}\hat\beta(j/L)e(ju)$. By Poisson summation (the series converges absolutely, $\hat\beta(\xi)\le6.485\xi^{-2}$),
$P_L(u)=\sum_m\rho_L(u+m)$: $P_L\ge0$, $\int_{\mathbb T}P_L=1$, and $P_L=0$ for $\|u\|>\frac1{8L}$. Since $\hat\beta$ is even,
${\rm Re}\,g_L=\frac12(1+P_L)=\frac12$ on $S_L$. For $0<r<1$, $\sum_{j\ge1}r^j\hat\beta(j/L)\sin(2\pi js)=\frac12\int P_L(u)\,\tilde Q_r(s-u)\,du$ with the conjugate Poisson
kernel $\tilde Q_r(x)=\frac{2r\sin2\pi x}{1-2r\cos2\pi x+r^2}$ (compare Fourier coefficients: $\hat{\tilde Q}_r(j)=-i\,{\rm sgn}(j)r^{|j|}$). Let $r\to1$. The left side tends to
${\rm Im}\,g_L(s)$, and $\tilde Q_r\to\cot(\pi x)$ uniformly on $\{\|x\|\ge\frac3{8L}\}$, which contains $s-{\rm supp}\,P_L$ for $s\in S_L$. So
${\rm Im}\,g_L(s)=\frac12\int P_L(u)\cot\pi(s-u)\,du$. For $s\in[\frac1{2L},\frac1L)$, $s-u\in[\frac3{8L},\frac9{8L}]\subset(0,\frac12)$, where $\cot\pi x\ge\cot\frac{9\pi}{8L}>0$;
the negative half of $S_L$ follows by oddness. Since $x\cot x$ decreases on $(0,\frac\pi2)$ and $\frac{9\pi}{8L}\le x_0=\frac{9\pi}{64}$,
$\cot\frac{9\pi}{8L}\ge x_0\cot x_0\cdot\frac{8L}{9\pi}=0.93408\cdot0.28294\,L\ge0.2642L$. Finally $|S_L|=1/L$. ∎

[numerical] $\int_{S_L}|g_L|=0.2219$ to $0.2250$ and $\min_{S_L}|g_L|/L\approx0.16$ for $8\le L\le256$ (§8). This is close to the heuristic value
$\frac1\pi\ln2=0.2206$ from $|g_L(s)|\approx\frac1{2\pi|s|}$.

**Model sets.** For $v\in\mathbb Z^2$ and $\sigma\in\{\pm1\}^2$ let $S(v,\sigma)=\{k:\sigma_i(k_i-v_i)\ge0,\ i=1,2\}$ (a closed lattice quadrant). Then
$\sum_{k\in S(v,\sigma)}w_{a,b}(k-v)e(k\cdot t)=e(v\cdot t)\,g_{L_1}(\sigma_1t_1)\,g_{L_2}(\sigma_2t_2)$, so for $a,b\ge3$, by Lemma Q,
$$T_{a,b}(S(v,\sigma),v):=\int_{D_{a,b}}\Big|\sum_{k\in S(v,\sigma)}w_{a,b}(k-v)e(k\cdot t)\Big|dt\ \ge\ 0.1321^2\ \ge\ \tau_0:=0.0174.$$
[numerical] The true value is about $0.049$ (§8).

**Weighted density.** For $E\subset\mathbb Z^2$: $\delta_{a,b}(E,v)=(L_1L_2)^{-1}\sum_{k\in E}w_{a,b}(k-v)^2$.

**Theorem B** [proved]. Let $R\subset\mathbb Z^2$ be finite and $P\subset\{3,4,\dots\}^2$. For each $(a,b)\in P$ choose $v_{a,b}\in\mathbb Z^2$, $\sigma_{a,b}$, and let
$S_{a,b}=S(v_{a,b},\sigma_{a,b})$. Then
$$\|R\|\ \ge\ \frac14\sum_{(a,b)\in P}\big[\tau_0-\delta_{a,b}(R\triangle S_{a,b},v_{a,b})^{1/2}\big]_+ .$$
In particular $\|R\|\ge0.00217\cdot\#\{(a,b)\in P:\delta_{a,b}(R\triangle S_{a,b},v_{a,b})\le7.5\cdot10^{-5}\}$.

*Proof.* Apply Theorem A with $f=1_R$ and drop the pairs outside $P$. For $(a,b)\in P$ write $1_R=1_{S}+\eta$ with $|\eta|=1_{R\triangle S}$
($S=S_{a,b}$; $\eta w_{a,b}(\cdot-v)\in\ell^1\cap\ell^2$). By Cauchy–Schwarz and Parseval, $\int_{D_{a,b}}|F_{\eta w}|\le|D_{a,b}|^{1/2}\|F_{\eta w}\|_{L^2}=(L_1L_2)^{-1/2}(\sum_{R\triangle S}w^2)^{1/2}=\delta_{a,b}^{1/2}$. So the
$(a,b)$ term is at least $\tau_0-\delta_{a,b}^{1/2}$, and it is $\ge0$ anyway. For the last claim, $\delta\le\tau_0^2/4$ gives a term $\ge\tau_0/2$. ∎

Applying a fixed $U\in GL_2(\mathbb Z)$ first, the same holds with quadrants replaced by unimodular lattice cones $U^{-1}S(v,\sigma)$.

**Lemma W (window sums)** [proved]. Let $A=(8/\pi)^4=42.05$, so $\hat\beta(\xi)^2\le m(\xi):=\min(1,A\xi^{-4})$, which is even and decreasing in $|\xi|$. For $L\ge8$:
(a) $\sum_{j\in\mathbb Z}\hat\beta(j/L)^2=\frac{16}3L$ exactly; (b) $\sum_{|j|\ge T}\hat\beta(j/L)^2\le28.04(1+\frac3T)L^4T^{-3}$ for $T\ge1$;
(c) $\sum_jm(j/L)\le7.2L$; (d) $\sum_jm(j/L)|j|\le14L^2$.

*Proof.* (a) $\hat\beta(j/L)^2=\widehat{\rho_L*\rho_L}(j)$, and by Poisson summation $\sum_j\widehat{\rho_L*\rho_L}(j)=\sum_m(\rho_L*\rho_L)(m)=\int\rho_L^2=L\int\beta^2=\frac{16}3L$
(the support of $\rho_L*\rho_L$ is in $[-\frac1{4L},\frac1{4L}]$). (b) $2A L^4\sum_{j\ge T}j^{-4}\le2AL^4(T^{-4}+\frac13T^{-3})$. (c), (d): with $X=A^{1/4}L=2.5465L$,
$\sum_jm(j/L)\le2X+1+\frac{2A}3L^4(X-1)^{-3}$ and $\sum_jm(j/L)|j|\le X(X+1)+AL^4(X-1)^{-2}$; at $L=8$ these are $7.19L$ and $13.97L^2$, and the ratios decrease in $L$. ∎

**Corollary B1 (clean right-angle corner, constants free of $C_0$)** [proved]. If $R\cap B(v,r)=S(v,\sigma)\cap B(v,r)$ with $v\in\mathbb Z^2$, $r\ge600$,
then $\|R\|\ge0.00217\,n(r)^2$ with $n(r)=\#\{a\ge3:2^a\le4.4\cdot10^{-3}r\}$, i.e. $\|R\|\ge(0.0045-o(1))\ln^2r$.

*Proof.* $R\triangle S\subset\{|k-v|\ge r\}\subset\{|k_1-v_1|\ge T\}\cup\{|k_2-v_2|\ge T\}$, $T=r/\sqrt2$. By Lemma W(a), (b),
$\delta_{a,b}\le\frac{16}{3}\cdot28.04(1+\frac3T)[(L_1/T)^3+(L_2/T)^3]\le151[(L_1/T)^3+(L_2/T)^3]$. If $L_1,L_2\le\theta T$ with $\theta=6.2\cdot10^{-3}$, then
$\delta\le302\theta^3\le7.2\cdot10^{-5}$. Apply Theorem B with $P$ = all such pairs. ∎

**Corollary B2 (protrusions on lines)** [proved]. If $(R\triangle S(v,\sigma))\cap B(v,r)$ lies on $m$ lines (any directions), then
$\|R\|\ge0.00217\,n^2$ with $n=\#\{a\ge3:1.5\cdot10^5m\le2^a\le3.4\cdot10^{-3}r\}$. So $\|R\|\ge c\,\varepsilon^2\ln^2r$ when $m\le r^{1-\varepsilon}$.

*Proof.* A line contains at most one lattice point in each row or at most one in each column, so by Lemma W(a) its weighted mass is at
most $\frac{16}3\max(L_1,L_2)$: $\delta_{a,b}({\rm lines})\le\frac{16m}{3\min(L_1,L_2)}\le3.6\cdot10^{-5}$ when $\min L_i\ge1.5\cdot10^5m$. The far part is at most
$3.6\cdot10^{-5}$ when $L_i\le\theta T$, $\theta=4.9\cdot10^{-3}$, as in B1. Add. ∎

**Corollary B3 (wedges and cusps at the corner)** [proved]. Suppose that inside $B(v,r)$ the set $R\triangle S(v,\sigma)$ lies in
$\{k:|k_2-v_2-\varphi(k_1-v_1)|\le\psi(|k_1-v_1|)\}$ for some function $\varphi$ and some $\psi\ge0$ with $\psi(x)\le\theta x$. Then
$\delta_{a,b}\le\frac{16}{3L_2}+28\,\theta\frac{L_1}{L_2}+(\text{far part})$. Hence a wedge of any fixed angle hugging the $e_1$-edge is harmless at all
pairs with $L_2\ge4\cdot10^5\,\theta L_1$; there are still $\gtrsim\frac12\log_2^2r$ such pairs. Cusps ($\psi(x)=o(x)$ at the relevant scales, e.g.
lattice cusps $\psi(x)=x^2/N$) are harmless at all pairs with $L_1\asymp L_2$ in a range $[C,cN]$.

*Proof.* Column $k_1$ contains at most $2\psi(|k_1-v_1|)+1$ points of the set, so
$\sum w^2\le\sum_{k_1}m((k_1-v_1)/L_1)(2\theta|k_1-v_1|+1)\le28\theta L_1^2+7.2L_1$ by Lemma W(c), (d), and $\frac{7.2}{L_2}$ can be replaced by
$\frac{16}{3L_2}$ using (a) for the $+1$ part. Divide by $L_1L_2$. ∎

(Wedges hugging *both* edges make the quadrant model fail at every pair, but then $R$ has a clean convex corner of angle
$<\pi$ and Theorem C applies. See §7 for what is not covered.)

**Corollary B4 (sparse protrusions)** [proved]. If $E=(R\triangle S(v,\sigma))\cap B(v,r)$ satisfies $\#(E\cap(v+[-\ell_1,\ell_1]\times[-\ell_2,\ell_2]))\le
\varepsilon_1(2\ell_1+1)(2\ell_2+1)$ for all integers $\ell_1,\ell_2\ge0$, then $\delta_{a,b}(E)\le51.9\,\varepsilon_1$ for all $a,b\ge3$. So for
$\varepsilon_1\le7\cdot10^{-7}$ the conclusion of B1 holds with $4.4\cdot10^{-3}$ replaced by $3.4\cdot10^{-3}$.

*Proof.* $w^2\le m_1m_2$ with $m_i=m((k_i-v_i)/L_i)$, and by the layer-cake formula in each variable
$m_1(k_1)m_2(k_2)=\int_0^1\int_0^11\{m_1>s_1\}1\{m_2>s_2\}ds$, where each set $\{m_i>s_i\}$ is a centred interval. So
$\sum_Em_1m_2\le\varepsilon_1\sum_{\mathbb Z^2}m_1m_2\le\varepsilon_1(7.2)^2L_1L_2$ by Lemma W(c). ∎

## 5. Necessary structure of a counterexample to (Q$^*_2$)

**Proposition D** [proved]. Fix $C\ge1$ and let $Q_N\subset R_N\subset[-CN,CN]^2$ with $\|R_N\|=o(\ln^2N)$ along an infinite set of $N$. Then:

1. (Theorem C) For each fixed admissible cone $C'$ (fixed $U$, $\gamma$, $q$), every clean corner of $R_N$ of type $C'$ has radius
   $N^{o(1)}$. In particular each corner of $Q_N$ is touched by protrusions within distance $N^{o(1)}$.
2. (Theorem B, B1) At each corner $v$ of $Q_N$, with $S$ the lattice quadrant at $v$ containing $Q_N$, all but $o(\ln^2N)$ of the pairs
   $(a,b)$ with $8\le L_1,L_2\le3\cdot10^{-3}N$ satisfy $\delta_{a,b}(R_N\setminus Q_N,v)\ge3.6\cdot10^{-5}$. This includes very elongated pairs:
   for $L_1=8$ and every $L_2$, the protrusions must have weighted density $\gtrsim3.6\cdot10^{-5}$ within distance $O(1)$ of the
   vertical edge line through $v$, along a length of order $L_2$. So they hug both edges near every corner, at every scale.
3. (Theorem B with arbitrary centres) More generally, for every fixed $U\in GL_2(\mathbb Z)$, at all but $o(\ln^2N)$ pairs $(a,b)$ the set $UR_N$
   is not $7.5\cdot10^{-5}$-close in weighted density to any lattice quadrant, at any centre.
4. (`constructor_A.md` Theorem 4, 5) $R_N$ has no fat extreme in any fixed lattice direction, and its protrusions do not lie on
   $N^{1-\varepsilon}$ hyperplanes.

*Proof.* 1 is Theorem C and Corollary C3. For 2, $(R_N\triangle S)\subset(R_N\setminus Q_N)\cup(S\setminus Q_N)$, and $S\setminus Q_N$ lies outside
$B(v,N)$, so its density is $\le3.6\cdot10^{-5}$ for $L_i\le3\cdot10^{-3}N$ (B1). Then $\delta(R_N\triangle S)\le\delta(R_N\setminus Q_N)+3.6\cdot10^{-5}$ (the two sets are
disjoint), and Theorem B gives $\|R_N\|\ge0.00217\cdot\#\{\text{good pairs}\}$. 3 is Theorem B again. 4 is quoted. ∎

## 6. The missing lemma (ML-B)

(To be completed in version 2: the formulation, why $L^2$ control is the bottleneck, and evidence.)

## 7. Routes that fail

(To be completed in version 2.)

## 8. Numerics

Code in `code_B/` (single core, outputs printed, no data files).

- `model1d.py` [numerical]: $\int_{S_L}|g^{(N)}_L|$ for the truncated model $\sum_{j<N}$; values $0.2250$ ($L=8$), $0.2227$ ($16$), $0.2221$ ($32$), $0.2219$
  ($64,256$); $\min_{S_L}|g|/L=0.164$ to $0.160$. Lemma Q's bound $0.1321$ holds with room to spare.
- `multiscale2d.py` [numerical]: the terms $T_{a,b}$ at the corner $v=0$ of the closed square $[0,N]^2$ and of $\mathbb Z^2\cap NW_O$, all
  $1\le a,b\le\log_2N-1$, grid Riemann sums of size $4(3N+1)$.

| $N$ | $\|[0,N]^2\|$ | $\frac14\sum T$ (square) | $\|NW_O\|$ | $\frac14\sum T$ ($W_O$) | $T_{a,a}$ (square), $a=1..$ |
|---|---|---|---|---|---|
| 32 | 5.795 | 0.249 | 12.160 | 0.702 | .079 .054 .053 .064 |
| 64 | 7.189 | 0.371 | 16.494 | 0.858 | .079 .055 .050 .052 .064 |
| 128 | 8.748 | 0.518 | 22.434 | 1.024 | .079 .055 .050 .049 .052 .064 |
| 256 | 10.470 | 0.690 | 30.871 | 1.227 | .079 .055 .050 .049 .049 .052 .064 |

  The middle diagonal terms equal $0.049\approx0.222^2$, the product of the two 1D model integrals, as predicted. For $W_O$ at $N=256$,
  $T_{a,b}(W_O)/T_{a,b}({\rm square})=1.000$ or $1.001$ for $a,b\le2$ and stays within $1.2$ for $a,b\le4$; at the largest scales the
  window reaches the cusps and the ratio grows to about $4$. Theorem A's sum captures $17$–$26\%$ of $\|R\|$ before the factor $\frac14$.
