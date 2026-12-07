# N223 — constructor B: corners, caps, multiscale localization, and the planar case (Q$^*_2$)

Curated by Paata Ivanisvili

Version 3 (2026-12-07). Target: `targets/lattice-lebesgue`, problem (Q$^*_2$) and Example O of `constructor_A.md` §7.
Tags: [proved] = complete proof here (or a cited theorem whose hypotheses are checked); [conditional on X]; [numerical] = evidence only;
[failed] = a route that was tried and does not work, with the reason.

## 0. Summary

| # | Statement | Status | Novelty |
|---|---|---|---|
| L1 | Localization: $\|f\cdot\hat\mu(\cdot-v)\|_W\le\|f\|_W$ for a probability measure $\mu$ on $\mathbb T^2$, $v\in\mathbb Z^2$ | [proved] §1 | standard |
| TC | **Clean corners.** If near $p$ (radius $r$) the set $R$ equals the lattice points of $p+C$, or of its complement, up to boundary rays, where $C$ is a finite union of closed sectors in an open half-plane, then $\|R\|\ge\frac{C_0^2}{16}[\ln^2(c_Cr)-c'_C]-1$, $R$ arbitrary outside the ball | [proved] §2 | extends Travaglini 1993 (one angle, a remark) |
| TC′ | **Convex caps.** Same with $p+C$ replaced by a compact convex $K$ whose cap of depth $H$ in a lattice direction lies in the ball: $\|R\|\ge\frac{C_0^2}{16}[\ln^2(\lambda(H-2))-\ln^2(e+\lambda)]-1$, $\lambda$ = section length$/H$ | [proved] §2 | localized Yudin; new as far as we know |
| C2 | **Example O satisfies (C)**: $\|\mathbb Z^2\cap(NW_O+b)\|\ge\frac{C_0^2}{16}[\ln^2(0.0041N)-2.41]$, $N\ge343$, all $b\in\mathbb R^2$ | [proved] §2 | **corrects `NOTE.md` C9 and `constructor_A.md` §7: Example O is not open** (in substance Travaglini's remark) |
| C3 | **(C) holds for every bounded $W=\overline{{\rm int}\,W}\ne\emptyset$ whose boundary is a finite union of $C^2$ arcs** meeting only at endpoints (cusps allowed), uniformly in translations; more generally whenever $\partial W$ has one non-straight locally convex or locally concave arc, or $W$ is locally a finite union of sectors at an extreme point of its convex hull | [proved] §2 | new as far as we know |
| TA | **Multiscale localization:** $\|F\|_1\ge\frac14\sum_{a,b\ge1}\int_{D_{a,b}}|F*\nu_{a,b}|$, dyadic boxes, matched windows, centres free per scale pair; general form with any windows of bounded overlap | [proved] §3 | new as far as we know |
| LQ | Quadrant model: $\int_{\{1/(2L)\le\|s\|<1/L\}}|\sum_{j\ge0}\hat\beta(j/L)e(js)|ds\ge0.132$ ($L\ge8$; numerically $0.222$) | [proved] §4 | elementary |
| TB | **Perturbation theorem:** $\|R\|\ge\frac14\sum_{(a,b)}[0.0174-\delta_{a,b}(R\triangle S_{a,b})^{1/2}]_+$, $S_{a,b}$ lattice quadrants with any vertex and orientation, $\delta_{a,b}$ a weighted density at scales $(2^a,2^b)$ | [proved] §4 | new as far as we know |
| B1–B4 | Corollaries: clean right-angle corners with constants free of $C_0$; protrusions on $m$ lines; wedges and cusps at the corner; sparse protrusions | [proved] §4 | |
| D | Necessary structure of a counterexample to (Q$^*_2$) | [proved] §5 | |
| F | Fractional relaxation of (Q$^*_2$) is false: $\|f_N\|_W=O(1)$ for $f_N=\theta(\cdot/N)$ | [proved] §6 | standard |
| E | **Quasi-periodic dithering:** $R_N=\{k:\{k\cdot\alpha\}<\vartheta(k)\}\supset Q_N$ with a concave density profile $\vartheta$ (positive-density dirt at every corner, which defeats Theorem B) has $\|R_N\|\ge\frac{C_0^2}{12}\ln^2(N^{2/3}/(1344\Lambda_\alpha^2))$; cosets of a lattice of short periods undo the dithering | [proved] §6 for $\alpha=(\theta,\theta^2)$, $\theta$ real cubic (uses Proposition 3 of `constructor_A.md`); [conditional on Schmidt's theorem (S)] for the $\alpha$ of the numerics | new as far as we know |
| ML-B | Missing lemma: integrality on dyadic frequency boxes with free frequency centres | open §6 | |
| — | Routes that fail | [failed] §7 | |
| — | Numerics | [numerical] §8 | |

**Main findings.** (1) Localization at one boundary feature makes the global shape irrelevant: Example O, and every bounded planar set
with a piecewise-$C^2$ boundary, satisfies (C). So any counterexample to (C) must have a wild boundary: no non-straight locally convex or
concave arc, and no polygonal extreme point. (2) For (Q$^*_2$), the corners of $Q_N$ survive any protrusions of small weighted density at
$\gtrsim\ln^2N$ dyadic scale pairs (Theorem B). (3) Protrusions of positive density at every corner are also harmless when they are
quasi-periodic with a concave density profile (Proposition E, via cosets of a lattice of short periods).

**Main remaining gap.** (Q$^*_2$) when, near every corner of $Q_N$ and at almost all scale pairs, the protrusions $R\setminus Q_N$ have
positive weighted density, are not quasi-periodic in the sense of Proposition E, and $R$ has no clean corner or convex cap of size $N^{\varepsilon}$ anywhere. All perturbative tools here control
such protrusions only in $L^2$, and the fractional relaxation is false (Fact F). So a proof must use integrality on dyadic frequency
boxes; (ML-B) in §6 is the precise form that would suffice.

## 1. Notation and cited facts

$\mathbb T=\mathbb R/\mathbb Z$, $e(x)=e^{2\pi ix}$, $\|s\|$ is the distance from $s$ to $\mathbb Z$. For $f\in\ell^1(\mathbb Z^2)$ put
$F_f(t)=\sum_kf(k)e(k\cdot t)$ and $\|f\|_W=\int_{\mathbb T^2}|F_f|$. For finite $A\subset\mathbb Z^2$, $\|A\|=\|1_A\|_W$, and $Q_N=\{0,\dots,N-1\}^2$.
$C_0=C_{\rm MPS}\in(0,1]$ is the constant of (F3); nothing below uses its value. In all lower bounds, $\ln^2x$ stands for $(\max(\ln x,0))^2$; the
proofs below give the stated bounds when the arguments are $\ge1$, and otherwise the bounds are $\le0$.

- (F1) [standard] $\|f\|_W$ is invariant under $f\mapsto f(\cdot-u)$ ($u\in\mathbb Z^2$), $f\mapsto f\circ U^{-1}$ ($U\in GL_2(\mathbb Z)$) and
  $f\mapsto f\,e(k\cdot\theta)$ ($\theta\in\mathbb T^2$).
- (F2) [standard] Fejér: for an integer $M\ge1$ and $\Phi_M(j)=(1-|j|/M)_+$, $\sum_j\Phi_M(j)e(js)=K_M(s)=M^{-1}(\sin\pi Ms/\sin\pi s)^2\ge0$, $\int_{\mathbb T}K_M=1$.
  So $\Phi_M^{\otimes2}(k)=\Phi_M(k_1)\Phi_M(k_2)$ equals $\hat\mu(k)$ for the probability measure $\mu=K_M\otimes K_M\,ds$, and $\|\Phi_M^{\otimes2}\|_W=1$.
- (F3) [McGehee–Pigno–Smith, Ann. of Math. 113 (1981); as in `constructor_A.md` (F3)] For integers $a_1<\dots<a_m$ and $u_j\in\mathbb C$:
  $\int_0^1|\sum_ju_je(a_jt)|dt\ge C_0\sum_j|u_j|/j$. Zero coefficients are allowed (dropping them only lowers the ranks).
- (F4) [Hanson, arXiv:2003.01561, Thm 1.2; weighted form] For finitely supported $f$ on $\mathbb Z^2$ let $f_m(y)=f(m,y)$ and let $m_1<\dots<m_J$
  be the $m$ with $f_m\not\equiv0$. Then $\|f\|_W\ge C_0\sum_j\|f_{m_j}\|_W/j$.
  *Proof* [proved]. $F_f(t,y)=\sum_je(m_jt)F_{f_{m_j}}(y)$; apply (F3) in $t$ for fixed $y$ with $u_j=F_{f_{m_j}}(y)$; integrate in $y$. Nothing uses 0/1
  coefficients. ∎ If $f_m\equiv0$ for $m<m_0$, column $m_0+i$ has rank $\le i+1$, so $\|f\|_W\ge C_0\sum_{i\ge0}\|f_{m_0+i}\|_W/(i+1)$.
- (F5) [standard; Brunn's principle in the plane] If $K\subset\mathbb R^2$ is compact convex and $\sigma(s)$ is the length of $K\cap\{x_1=\mu_0+s\}$,
  $\mu_0=\min_Kx_1$, then $\sigma$ is concave on the interval where it is defined; in particular $\sigma(s)\ge\frac sH\sigma(H)$ for $0\le s\le H$.

**Lemma 1 (localization)** [proved; standard, used at polyhedral vertices by Travaglini, Colloq. Math. 65 (1993)]. Let $\mu$ be a Borel
probability measure on $\mathbb T^2$, $\hat\mu(k)=\int e(-k\cdot s)d\mu(s)$, $v\in\mathbb Z^2$, $f\in\ell^1(\mathbb Z^2)$. Then $\|f\,\hat\mu(\cdot-v)\|_W\le\|f\|_W$.

*Proof.* $\sum_kf(k)\hat\mu(k-v)e(k\cdot t)=\int F_f(t-s)\,e(v\cdot s)\,d\mu(s)$. Take absolute values, integrate in $t$, use Fubini. ∎

## 2. Clean corners and convex caps

**Definitions.** A *cone* is $C=\bigcup_{i=1}^q\Sigma_i$, with $\Sigma_i$ closed convex sectors with vertex $0$ and nonempty interior; put
$C^\circ=\bigcup_i{\rm int}\,\Sigma_i$. $C$ is *admissible* if there are a primitive $\pi\in\mathbb Z^2$ and $\gamma\in(0,1]$ with $\pi\cdot x\ge\gamma|\pi||x|$ on
$C$, i.e. $C\setminus\{0\}$ lies in an open half-plane. (Every convex sector of angle $<\pi$ is admissible: take $\pi$ in the interior of the
dual cone, which contains rational directions.) A finite $R\subset\mathbb Z^2$ has a *clean corner of type $C$ and radius $r$ at $p\in\mathbb R^2$* if,
with $B=B(p,r)$, either

- (convex type) $\mathbb Z^2\cap(p+C^\circ)\cap B\subset R\cap B\subset p+C$, or
- (complementary type) $(\mathbb Z^2\cap B)\setminus(p+C)\subset R\cap B\subset\mathbb Z^2\setminus(p+C^\circ)$.

So lattice points on the boundary rays of the $\Sigma_i$ may or may not belong to $R$. For admissible $C$ fix $U\in GL_2(\mathbb Z)$ with first row
$\pi$ (it exists because $\pi$ is primitive) and set $\kappa=\|U^{-1}\|_{\rm op}$, $\gamma'=\gamma|\pi|/\|U\|_{\rm op}$, and $\ell_C$ = the length of
$UC\cap\{x_1=1\}$.

**Theorem C** [proved]. Let $C$ be admissible and let $R\subset\mathbb Z^2$ be finite with a clean corner of type $C$ and radius $r\ge17\kappa/\gamma'$
at some $p\in\mathbb R^2$. Then
$$\|R\|\ \ge\ \frac{C_0^2}{16}\Big[\ln^2\frac{\ell_C\gamma'r}{12\kappa}-\ln^2(q+e+\ell_C)\Big]-\epsilon,$$
with $\epsilon=0$ for the convex type and $\epsilon=1$ for the complementary type.

*Proof.* (a) *Change of variables.* By (F1) replace $R,p,C$ by $UR$, $p'=Up$, $C'=UC$. Since $|U^{-1}(y-p')|\le\kappa|y-p'|$, $UB(p,r)\supset B(p',r')$
with $r'=r/\kappa$, so $UR$ has a clean corner of the same kind, of type $C'$ and radius $r'$ at $p'$. For $y=Ux\in C'$:
$y_1=\pi\cdot x\ge\gamma|\pi||x|\ge\gamma'|y|$. Hence $C'\cap\{x_1=h\}=h\,(C'\cap\{x_1=1\})$ lies in the disc of radius $h/\gamma'$ about $0$, and
$C'^\circ\cap\{x_1=h\}$ is a union of at most $q$ open segments of total length $\ell_Ch$.

(b) *Window.* Pick $v\in\mathbb Z^2$ with $|v-p'|_\infty\le\frac12$, put $M=\lfloor r'/\sqrt2\rfloor$ ($\ge12$) and $w=\Phi_M^{\otimes2}(\cdot-v)$. By (F2) and Lemma 1,
$\|R\|\ge\|w1_{UR}\|_W$. The support of $w$ is $\{|k_i-v_i|\le M-1\}\subset B(p',\sqrt2(M-\frac12))\subset B(p',r')$. Let $\Lambda=UR\cap{\rm supp}\,w$ in the convex
case and $\Lambda=(\mathbb Z^2\cap{\rm supp}\,w\cap(p'+C'))\setminus UR$ in the complementary case. In both cases
$\mathbb Z^2\cap(p'+C'^\circ)\cap{\rm supp}\,w\subset\Lambda\subset p'+C'$, and $w1_{UR}=w1_\Lambda$, resp. $=w-w1_\Lambda$. So $\|R\|\ge\|w1_\Lambda\|_W-\epsilon$.

(c) *Columns.* Columns $m<p'_1$ of $\Lambda$ are empty. Let $m_0=\lceil p'_1\rceil$, $m=m_0+i$ ($i\ge0$), $h=m-p'_1\in[i,i+1)$. An open interval of length
$\ell$ contains at least $\ell-1$ integers, so $\#\Lambda_m\ge\ell_Ch-q\ge\ell_Ci-q$. Each $k\in\Lambda_m$ has $|k-p'|\le h/\gamma'\le(i+1)/\gamma'$, so
$|k_j-v_j|\le(i+1)/\gamma'+\frac12\le M/2$ whenever $i\le I:=\lfloor\gamma'(M-1)/2\rfloor-1$; then $w(k)\ge\frac14$. By (F3) on the column (coefficients in
$[\frac14,1]$): $\|(w1_\Lambda)_m\|_W\ge\frac{C_0}4\sum_{j\le\#\Lambda_m}\frac1j\ge\frac{C_0}4\ln(1+\ell_Ci-q)\ge\frac{C_0}4\ln\frac{\ell_Ci}2$ if $\ell_Ci\ge2q$.

(d) *Hanson.* By (F4), $\|w1_\Lambda\|_W\ge\frac{C_0^2}4\sum_{i_1\le i\le I}\frac{\ln(\ell_Ci/2)}{i+1}$, $i_1=\lceil\max(2q,2e)/\ell_C\rceil\ge1$. For $x\ge i_1$, $\ln(\ell_Cx/2)/x$ decreases,
and $\frac1{i+1}\ge\frac1{2i}$, so the sum is $\ge\frac12\int_{i_1}^I\frac{\ln(\ell_Cx/2)}xdx=\frac14[\ln^2(\ell_CI/2)-\ln^2(\ell_Ci_1/2)]$, with $\ell_Ci_1/2\le q+e+\ell_C$. Finally
$I\ge\frac{\gamma'r'}{2\sqrt2}-\gamma'-2\ge\frac{\gamma'r'}6$, because $\gamma'r'\ge17$ and $\gamma'\le1$; so $\ell_CI/2\ge\ell_C\gamma'r/(12\kappa)$. ∎

*Right angle.* For $C=[0,\infty)^2$: $\pi=(1,1)$, $\gamma=2^{-1/2}$, $U=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, $\kappa=\|U\|=\frac{1+\sqrt5}2$, $\gamma'=0.618$,
$UC=\{0\le y_2\le y_1\}$, $\ell_C=1$, $q=1$: $\|R\|\ge\frac{C_0^2}{16}[\ln^2(0.0318\,r)-2.41]$ for $r\ge45$. Reflections give the other orientations.

**Theorem C′ (convex caps)** [proved]. Let $R\subset\mathbb Z^2$ be finite and $K\subset\mathbb R^2$ compact convex; let $\mu_0=\min_Kx_1$,
$K_s=\{x\in K:x_1\le\mu_0+s\}$, and $\sigma(s)$ the length of $K\cap\{x_1=\mu_0+s\}$. Suppose that for some $H\ge3$, $p\in\mathbb R^2$, $\rho\ge1$:
$K_H\subset B(p,\rho)$, and, with $B=B(p,3\rho+4)$, either $\mathbb Z^2\cap{\rm int}\,K\cap B\subset R\cap B\subset K$ (convex type) or
$(\mathbb Z^2\cap B)\setminus K\subset R\cap B\subset\mathbb Z^2\setminus{\rm int}\,K$ (complementary type). Then, with $\lambda=\sigma(H)/H$,
$$\|R\|\ \ge\ \frac{C_0^2}{16}\big[\ln^2(\lambda(H-2))-\ln^2(e+\lambda)\big]-\epsilon .$$
By (F1) the same holds with $x_1$ replaced by $\pi\cdot x$ for a primitive $\pi$, after applying $U$ (balls change by the factors $\|U\|,\kappa$).

*Proof.* Take $v\in\mathbb Z^2$ with $|v-p|_\infty\le\frac12$, $M=\lceil2\rho\rceil+2$, $w=\Phi_M^{\otimes2}(\cdot-v)$. Then ${\rm supp}\,w\subset B(p,\sqrt2(M-1)+0.71)\subset B$ (as
$M\le2\rho+3$), and $B(p,\rho)$ lies in the inner box $\{|k_j-v_j|\le M/2\}$, where $w\ge\frac14$. Define $\Lambda$ as in Theorem C(b); then
$\mathbb Z^2\cap{\rm int}\,K\cap{\rm supp}\,w\subset\Lambda\subset K$ and $\|R\|\ge\|w1_\Lambda\|_W-\epsilon$. Columns $m<\mu_0$ are empty. For $m=\lceil\mu_0\rceil+i$ with $i\le H-1$ the
depth is $h\in[i,i+1)\subset[0,H]$, the column of $K$ lies in $K_H\subset B(p,\rho)$ (so its points have weight $\ge\frac14$), and ${\rm int}\,K$ meets the column in
an open interval of length $\sigma(h)\ge\lambda h\ge\lambda i$ by (F5). So $\#\Lambda_m\ge\lambda i-1$ and $\|(w1_\Lambda)_m\|_W\ge\frac{C_0}4\ln(\lambda i)$ for $\lambda i\ge1$. By (F4) and the
estimate of Theorem C(d) with $i_1=\lceil e/\lambda\rceil$ and $I=\lfloor H\rfloor-1\ge H-2$: $\|w1_\Lambda\|_W\ge\frac{C_0^2}{16}[\ln^2(\lambda I)-\ln^2(\lambda i_1)]$, and $\lambda i_1\le e+\lambda$. ∎

Note that the bound depends on the aspect ratio $\lambda$ of the cap: for a cap of fixed shape and depth $H$ it is $\frac{C_0^2}{16}\ln^2H-O(\ln H)$; for a
long thin cap ($\lambda\gg1$) it reduces to the trivial $\asymp\ln\lambda\ln H$.

**Corollary C1 (geometric form)** [proved]. Let $W\subset\mathbb R^2$ be bounded.

(i) If for some $x_0$, $\varepsilon>0$ and admissible $C$, $(x_0+C^\circ)\cap B(x_0,\varepsilon)\subset W\cap B(x_0,\varepsilon)\subset x_0+C$ (or the complementary
version), then for all real $N\ge17\kappa/(\gamma'\varepsilon)$ and $b\in\mathbb R^2$: $\|\mathbb Z^2\cap(NW+b)\|\ge\frac{C_0^2}{16}[\ln^2\frac{\ell_C\gamma'\varepsilon N}{12\kappa}-\ln^2(q+e+\ell_C)]-1$.

(ii) If for some $x_1$, $\varepsilon>0$, a primitive $\pi$ (with $U,\kappa$ as above) and a compact convex $K$:
${\rm int}\,K\cap B(x_1,\varepsilon)\subset W\cap B(x_1,\varepsilon)\subset K$ (or the complementary version), $x_1$ minimizes $\pi\cdot x$ on $K$, and for some $s_0>0$ the cap
$\{x\in K:\pi\cdot x\le\pi\cdot x_1+s_0\}$ lies in $B(x_1,\varepsilon/(4\kappa\|U\|))$ and has a section of positive length $\sigma_0$ (measured after $U$) at depth $s_0$,
then for $N\ge\max(16\kappa/\varepsilon,3/s_0)$ and all $b$: $\|\mathbb Z^2\cap(NW+b)\|\ge\frac{C_0^2}{16}[\ln^2(\lambda_0(Ns_0-2))-\ln^2(e+\lambda_0)]-1$, $\lambda_0=\sigma_0/s_0$.

*Proof.* (i) $\mathbb Z^2\cap(NW+b)$ has a clean corner of radius $N\varepsilon$ at $Nx_0+b$; apply Theorem C. (ii) After $U$ and dilation, the cap of depth
$H=Ns_0$ of $N\,UK+Ub$ lies in $B(p,\rho)$ with $p=N\,Ux_1+Ub$, $\rho=N\varepsilon/(4\kappa)$, and $3\rho+4\le N\varepsilon/\kappa$; the dilated set agrees with $N\,UK+Ub$ on
$B(p,N\varepsilon/\kappa)$. The section at depth $H$ has length $N\sigma_0$, so $\lambda=\lambda_0$. Apply Theorem C′. ∎

**Corollary C2 (Example O)** [proved]. Let $W_O=[0,1]^2\cup T_1\cup\dots\cup T_4$ as in `constructor_A.md` §7: $T_1=\{(2-s,y):0<s\le1,|y-\frac12|\le g(s)\}$ with
$0\le g\le e^{-1}$, and $T_2,T_3,T_4$ its rotations by multiples of $\pi/2$ about $(\frac12,\frac12)$. Each $T_i$ lies outside the square, beyond one side,
within distance $e^{-1}$ of the perpendicular bisector of that side. So it stays at distance $\ge\frac12-e^{-1}>0.13$ from every corner of the
square, and $W_O\cap B(0,0.13)=[0,1]^2\cap B(0,0.13)$. By C1(i) with the right-angle constants,
$$\|\mathbb Z^2\cap(NW_O+b)\|\ \ge\ \frac{C_0^2}{16}\big[\ln^2(0.0041N)-2.41\big]\qquad(N\ge343,\ b\in\mathbb R^2).$$
So Example O satisfies (C). This contradicts its classification as open in `NOTE.md` (C9) and `constructor_A.md` §7. The fibre and coset
methods fail for $W_O$ only because they need a fat extreme of the whole set in a lattice direction; localization makes the global shape
irrelevant. (The nodes $s=1/j$ of the piecewise-linear profile $g$ are also clean corners, of convex or complementary type.)
Constructor A's numerics ($L_N(W_O)/\ln^2N\in[0.95,1.11]$ for $16\le N\le384$) are consistent with this.

**Corollary C3 (tame planar sets)** [proved]. Let $W\subset\mathbb R^2$ be bounded. Each of the following implies
$\|\mathbb Z^2\cap(NW+b)\|\ge\frac{C_0^2}{17}\ln^2N$ for all $N\ge N_0(W)$ and all $b\in\mathbb R^2$, hence (C) when $W$ contains a ball.

(a) For some open disc $B_0$ and closed convex $K$, ${\rm int}\,K\cap B_0\subset W\cap B_0\subset K$ (or $B_0\setminus K\subset W\cap B_0\subset B_0\setminus{\rm int}\,K$), and
$\partial K\cap B_0$ contains a connected arc $\Gamma$ that is not contained in a line.

(b) Some extreme point $x_0$ of ${\rm conv}\,\overline W$ has a neighbourhood $B(x_0,\varepsilon)$ in which $W$ lies between $x_0+C^\circ$ and $x_0+C$ for a cone
$C$ (a finite union of closed sectors).

(c) $W=\overline{{\rm int}\,W}\ne\emptyset$ and $\partial W$ is a finite union of $C^2$ arcs, any two of which meet only at endpoints.

*Proof.* (a) $K$ has interior points. Take a compact connected sub-arc $\Gamma'\subset\Gamma$, not contained in a line, and $\varepsilon>0$ with
$B(\Gamma',2\varepsilon)\subset B_0$. The outer unit normals of $K$ at points of $\Gamma'$ form an arc $J$ of directions with nonempty interior (otherwise $\Gamma'$ would
lie in one supporting line). For a primitive $\pi$ with $-\pi/|\pi|\in J$, let $F_\pi$ be the face of $K$ minimizing $\pi\cdot x$; it meets $\Gamma'$, and is a point or a
segment of $\partial K$. Only finitely many faces meeting $\Gamma'$ have length $\ge\varepsilon/2$. The others are disjoint segments of $\partial K\cap B_0$, whose
total length is finite. The number of primitive $\pi$ with $|\pi|\le T$ and direction in $-J$ is $\ge c_JT^2$ for large $T$, so
$\sum_\pi|\pi|^{-2}=\infty$ over these $\pi$. Hence some such $\pi$, not among the finitely many exceptions, has ${\rm length}(F_\pi)<\varepsilon/(8|\pi|^2)$.
Choose $U$ with first row $\pi$ and second row of length $\le|\pi|$, so $\kappa\|U\|=\|U\|^2\le2|\pi|^2$. Take $x_1\in F_\pi\cap\Gamma'$ and
$K'=K\cap\bar B(x_1,\varepsilon)$, whose $\pi$-face is $F_\pi\subset B(x_1,\varepsilon/(8|\pi|^2))$. The caps of $K'$ decrease to $F_\pi$ as the depth tends to
$0$, so some cap of depth $s_0>0$ lies in $B(x_1,\varepsilon/(4\kappa\|U\|))$. Its section at depth $s_0$ has positive length, because $x_1\in\partial K$ is a limit
of interior points of $K$, which have positive depth. Apply C1(ii) to $K'$.
(b) Near $x_0$, $\overline W\supset x_0+C$ (the closure of $x_0+C^\circ$). Suppose the smallest closed arc of directions containing all directions of $C$ had
length $\ge\pi$. If it has length exactly $\pi$, its two endpoints are opposite directions $\pm d$ in $C$, and then $x_0$ is the midpoint of a
segment in $\overline W$. If it is longer, $C$ lies in no closed half-plane, so $0\in{\rm int}\,{\rm conv}\,C$ and $x_0\in{\rm int}\,{\rm conv}\,\overline W$. Both contradict
extremality. So $C$ spans an arc $<\pi$, i.e. it is admissible, and C1(i) applies.
(c) If some arc has a point $x$ of non-zero curvature that is not an endpoint, then near $x$ the boundary is a strictly convex arc. Since
$W=\overline{{\rm int}\,W}$, $W$ is locally one closed side of it: both sides would make $x$ interior, and neither side would put $x$ outside
$\overline{{\rm int}\,W}$. So (a) applies. Otherwise every arc is a segment. Then ${\rm conv}\,W={\rm conv}\,\partial W$ is a polygon. Its vertices $x_0$ are
extreme points of $W$ and endpoints of boundary segments, since a point inside a boundary segment is not extreme. Near $x_0$ the segments
cut a small disc into finitely many open sectors, and $W$ is the union of the closures of those that meet ${\rm int}\,W$. So (b) applies. ∎

Examples covered by C3: $W_O$ (also covered by Travaglini's remark below); and, covered by no earlier result we know, the square with its
corners rounded by convex $C^1$ arcs of zero curvature almost everywhere and with cusps attached (by (a)), and any domain whose boundary is
piecewise $C^2$ with cusps, so not Lipschitz, and whose lattice-direction extremes are all thin cusp tips (by (c)).

*Relation to the literature.* Travaglini (Colloq. Math. 65 (1993), section "More general Dirichlet kernels") calls $V\subset\mathbb R^2$
*partially polygonal* if it is compact, the closure of an open set, contains $0$ in its interior, has boundary of finite upper Minkowski
measure, and agrees with an angle on some disc. He remarks that the Lebesgue constants of $\mathbb Z^2\cap NV$ "range from $\log^2(N)$ to
$N^{1/2}$", referring to the proof of his Theorem 1 (a smooth cut-off at a vertex, then Yudin's argument). $W_O-(\frac12,\frac12)$ is partially
polygonal, so Corollary C2 is in substance that remark. New here: complete proofs with constants; all real translations; reflex,
multi-sector and curved (cap) features; no hypothesis on $W$ away from one feature; and Corollary C3. `AUDIT.md` records the vertex
localization only for integer polyhedral sets.

**Corollary C4 (consequences for (Q$^*_2$))** [proved]. (i) If $Q_N\subset R$ and $R\setminus Q_N$ avoids $B(v,r)$ for one corner $v$ of $Q_N$, then
$\|R\|\ge\frac{C_0^2}{16}[\ln^2(0.0318r)-2.41]$ (any $C$, any $R\subset[-CN,CN]^2$). (ii) In particular the one-sided case $Q_N\subset R\subset[0,CN]^2$ holds with
$r=N$. That case is also settled by the polydisc Hardy inequality (`audit_hostile.md`, Kolomoitsev–Lomako 2018, Thm 4.2).

## 3. Multiscale localization

**Theorem A$_0$ (general form)** [proved]. Let $(D_i)_{i\in I}$ be measurable subsets of $\mathbb T^2$, $\mu_i$ probability measures and $\nu_i$ complex measures on
$\mathbb T^2$ with $|\nu_i|\le\mu_i$. If $\sum_i1_{D_i-{\rm supp}\,\mu_i}\le K$ pointwise, then $\sum_i\int_{D_i}|F*\nu_i|\le K\|F\|_1$ for every $F\in L^1(\mathbb T^2)$.

*Proof.* $\int_{D_i}|F*\nu_i|\le\int_{D_i}\int|F(t-s)|d\mu_i(s)dt=\int|F(u)|\,\mu_i(D_i-u)\,du$, and $\mu_i(D_i-u)\le1_{D_i-{\rm supp}\,\mu_i}(u)$. Sum over $i$. ∎

With $\nu_i=e(v_i\cdot s)\mu_i$ and $F=F_f$: $F*\nu_i=F_{f\cdot\hat\mu_i(\cdot-v_i)}$, and the spatial centre $v_i\in\mathbb Z^2$ is free for each $i$. Shifting the box
$D_i$ to $\theta_i+D_i$ while keeping $\mu_i$ amounts to localizing the modulated function $f(k)e(k\cdot\theta_i)$ (a *frequency centre* $\theta_i$).

**Dyadic instance.** $\beta(x)=8(1-8|x|)_+$ (a triangle of mass $1$ on $[-\frac18,\frac18]$), $\hat\beta(\xi)=\big(\frac{\sin(\pi\xi/8)}{\pi\xi/8}\big)^2\le\min(1,6.485\xi^{-2})$,
$\rho_L(s)=L\beta(Ls)$, so $\hat\rho_L(\xi)=\hat\beta(\xi/L)$ and ${\rm supp}\,\rho_L\subset[-\frac1{8L},\frac1{8L}]$. For $a,b\ge1$: $L_1=2^a$, $L_2=2^b$,
$S_a=\{2^{-a-1}\le\|s\|<2^{-a}\}$ (measure $2^{-a}$), $D_{a,b}=S_a\times S_b$, $\mu_{a,b}=\rho_{L_1}\otimes\rho_{L_2}$, $w_{a,b}(k)=\hat\beta(k_1/L_1)\hat\beta(k_2/L_2)$.

**Theorem A** [proved]. For every $f\in\ell^1(\mathbb Z^2)$ and every choice of centres $v_{a,b}\in\mathbb Z^2$,
$$\|f\|_W\ \ge\ \frac14\sum_{a,b\ge1}\int_{D_{a,b}}\Big|\sum_kf(k)\,w_{a,b}(k-v_{a,b})\,e(k\cdot t)\Big|\,dt.$$

*Proof.* $D_{a,b}-{\rm supp}\,\mu_{a,b}\subset S'_a\times S'_b$, $S'_a=\{\frac382^{-a}\le\|s\|<\frac982^{-a}\}$. For fixed $x=\|s\|$ the admissible $a$ satisfy
$\log_2\frac3{8x}\le a<\log_2\frac9{8x}$, an interval of length $\log_23<2$; so at most two $a$ qualify, and $K=4$ in Theorem A$_0$. ∎

The box $D_{a,b}$ has measure $1/(L_1L_2)$, so on it a perturbation is controlled in $L^2$ at the cost of $(L_1L_2)^{-1/2}$; and the window is
matched to the box, so the box sees only the structure of $f$ at scale $(L_1,L_2)$ around $v_{a,b}$.

## 4. The quadrant model and the perturbation theorem

**Lemma Q** [proved]. For real $L\ge8$ let $g_L(s)=\sum_{j\ge0}\hat\beta(j/L)e(js)$ and $S_L=\{\frac1{2L}\le\|s\|<\frac1L\}$. On $S_L$, ${\rm Re}\,g_L=\frac12$ and
$|{\rm Im}\,g_L|\ge\frac12\cot\frac{9\pi}{8L}\ge0.1321L$. Hence $\int_{S_L}|g_L(\pm s)|ds\ge0.1321$.

*Proof.* Let $P_L(u)=\sum_{j\in\mathbb Z}\hat\beta(j/L)e(ju)$ (absolutely convergent). By Poisson summation $P_L(u)=\sum_m\rho_L(u+m)$: $P_L\ge0$, $\int_{\mathbb T}P_L=1$, and
$P_L=0$ for $\|u\|>\frac1{8L}$. Since $\hat\beta$ is even, ${\rm Re}\,g_L=\frac12(1+P_L)=\frac12$ on $S_L$. For $0<r<1$,
$\sum_{j\ge1}r^j\hat\beta(j/L)\sin2\pi js=\frac12\int P_L(u)\tilde Q_r(s-u)du$ with the conjugate Poisson kernel $\tilde Q_r(x)=\frac{2r\sin2\pi x}{1-2r\cos2\pi x+r^2}$
(its Fourier coefficients are $-i\,{\rm sgn}(j)r^{|j|}$). As $r\to1$ the left side tends to ${\rm Im}\,g_L(s)$, and $\tilde Q_r\to\cot\pi x$ uniformly on
$\{\|x\|\ge\frac3{8L}\}\supset s-{\rm supp}\,P_L$ for $s\in S_L$. So ${\rm Im}\,g_L(s)=\frac12\int P_L(u)\cot\pi(s-u)du$. For $s\in[\frac1{2L},\frac1L)$:
$s-u\in[\frac3{8L},\frac9{8L}]\subset(0,\frac12)$, where $\cot\pi x\ge\cot\frac{9\pi}{8L}>0$; the other half of $S_L$ follows by oddness. As $x\cot x$ decreases on
$(0,\frac\pi2)$ and $\frac{9\pi}{8L}\le x_0=\frac{9\pi}{64}$: $\cot\frac{9\pi}{8L}\ge x_0\cot x_0\cdot\frac{8L}{9\pi}=0.93408\cdot0.28294L\ge0.2642L$. Finally $|S_L|=1/L$. ∎

**Model sets.** For $v\in\mathbb Z^2$, $\sigma\in\{\pm1\}^2$ let $S(v,\sigma)=\{k:\sigma_i(k_i-v_i)\ge0\}$. Then
$\sum_{k\in S(v,\sigma)}w_{a,b}(k-v)e(k\cdot t)=e(v\cdot t)g_{L_1}(\sigma_1t_1)g_{L_2}(\sigma_2t_2)$, so for $a,b\ge3$:
$T_{a,b}(S(v,\sigma),v):=\int_{D_{a,b}}|\sum_{k\in S(v,\sigma)}w_{a,b}(k-v)e(k\cdot t)|dt\ge0.1321^2\ge\tau_0:=0.0174$. [numerical] The true value is $\approx0.049$ (§8).
Also: the windowed full plane has transform $e(v\cdot t)P_{L_1}(t_1)P_{L_2}(t_2)=0$ on $D_{a,b}$, and a windowed half-plane
$e(v\cdot t)P_{L_1}(t_1)g_{L_2}(t_2)$ also vanishes there [proved, same computation]. So edges and interiors contribute nothing; only corners do.

**Weighted density.** For $E\subset\mathbb Z^2$: $\delta_{a,b}(E,v)=(L_1L_2)^{-1}\sum_{k\in E}w_{a,b}(k-v)^2$.

**Theorem B** [proved]. Let $R\subset\mathbb Z^2$ be finite and $P\subset\{3,4,\dots\}^2$. For $(a,b)\in P$ choose $v_{a,b}\in\mathbb Z^2$, $\sigma_{a,b}$, and let $S_{a,b}=S(v_{a,b},\sigma_{a,b})$. Then
$$\|R\|\ \ge\ \frac14\sum_{(a,b)\in P}\big[\tau_0-\delta_{a,b}(R\triangle S_{a,b},v_{a,b})^{1/2}\big]_+ .$$
In particular $\|R\|\ge0.00217\cdot\#\{(a,b)\in P:\delta_{a,b}(R\triangle S_{a,b},v_{a,b})\le7.5\cdot10^{-5}\}$.

*Proof.* Theorem A with $f=1_R$, dropping pairs outside $P$. For $(a,b)\in P$ write $1_R=1_S+\eta$, $|\eta|=1_{R\triangle S}$, $S=S_{a,b}$. By Cauchy–Schwarz and
Parseval, $\int_{D_{a,b}}|F_{\eta w}|\le|D_{a,b}|^{1/2}\|F_{\eta w}\|_{L^2}=(L_1L_2)^{-1/2}(\sum_{R\triangle S}w^2)^{1/2}=\delta_{a,b}^{1/2}$ ($w=w_{a,b}(\cdot-v_{a,b})$). So the $(a,b)$ term is
$\ge\tau_0-\delta_{a,b}^{1/2}$, and it is $\ge0$ anyway. If $\delta\le\tau_0^2/4$ the term is $\ge\tau_0/2$. ∎

Applying a fixed $U\in GL_2(\mathbb Z)$ first, the same holds with quadrants replaced by unimodular lattice cones $U^{-1}S(v,\sigma)$.

**Lemma W (window sums)** [proved]. With $A=(8/\pi)^4=42.05$, $\hat\beta(\xi)^2\le m(\xi):=\min(1,A\xi^{-4})$, which is even and decreasing in $|\xi|$. For $L\ge8$:
(a) $\sum_{j\in\mathbb Z}\hat\beta(j/L)^2=\frac{16}3L$; (b) $\sum_{|j|\ge T}\hat\beta(j/L)^2\le28.04(1+\frac3T)L^4T^{-3}$ ($T\ge1$); (c) $\sum_jm(j/L)\le7.2L$;
(d) $\sum_jm(j/L)|j|\le14L^2$; (e) $\sum_jm(j/L)j^2\le47L^3$.

*Proof.* (a) $\hat\beta(j/L)^2=\widehat{\rho_L*\rho_L}(j)$ and Poisson summation give $\sum_j\hat\beta(j/L)^2=(\rho_L*\rho_L)(0)=\int\rho_L^2=L\int\beta^2=\frac{16}3L$.
(b) $2AL^4\sum_{j\ge T}j^{-4}\le2AL^4(T^{-4}+\frac13T^{-3})$. (c)–(e): split at $X=A^{1/4}L=2.5465L$:
$\sum m\le2X+1+\frac{2A}3L^4(X-1)^{-3}$, $\sum m|j|\le X(X+1)+AL^4(X-1)^{-2}$, $\sum mj^2\le\frac23X^3+X^2+X+2AL^4(X-1)^{-1}$; at $L=8$ these are
$7.19L$, $13.97L^2$, $46.7L^3$, and the ratios decrease in $L$. [numerical check: $6.79L$, $12.97L^2$, $44.0L^3$ for large $L$] ∎

**Corollary B1 (clean right-angle corner, constants free of $C_0$)** [proved]. If $R\cap B(v,r)=S(v,\sigma)\cap B(v,r)$, $v\in\mathbb Z^2$, $r\ge600$, then
$\|R\|\ge0.00217\,n(r)^2$, $n(r)=\#\{a\ge3:2^a\le4.3\cdot10^{-3}r\}$; so $\|R\|\ge(0.0045-o(1))\ln^2r$.

*Proof.* $R\triangle S\subset\{|k_1-v_1|\ge T\}\cup\{|k_2-v_2|\ge T\}$, $T=r/\sqrt2$. By Lemma W(a),(b), $\delta_{a,b}\le151[(L_1/T)^3+(L_2/T)^3]$. For $L_i\le\theta T$ with
$\theta=6.2\cdot10^{-3}$ this is $\le302\theta^3\le7.2\cdot10^{-5}$. Apply Theorem B to all such pairs. ∎

**Corollary B2 (protrusions on lines)** [proved]. If $(R\triangle S(v,\sigma))\cap B(v,r)$ lies on $m$ lines (any directions), then $\|R\|\ge0.00217\,n^2$,
$n=\#\{a\ge3:1.5\cdot10^5m\le2^a\le3.4\cdot10^{-3}r\}$. So $\|R\|\ge c\,\varepsilon^2\ln^2r$ if $m\le r^{1-\varepsilon}$.

*Proof.* A line has at most one lattice point per row or at most one per column, so its weighted mass is $\le\frac{16}3\max(L_1,L_2)$ (Lemma W(a)), and
$\delta({\rm lines})\le\frac{16m}{3\min L_i}\le3.6\cdot10^{-5}$ for $\min L_i\ge1.5\cdot10^5m$. The far part is $\le3.6\cdot10^{-5}$ for $L_i\le4.9\cdot10^{-3}T$, as in B1. Add. ∎

**Corollary B3 (wedges and cusps at the corner)** [proved]. Suppose that inside $B(v,r)$ the set $R\triangle S(v,\sigma)$ lies in
$\{k:|k_2-v_2-\varphi(k_1-v_1)|\le\psi(|k_1-v_1|)\}$, $\varphi$ arbitrary, $\psi\ge0$. Column $k_1$ then contains at most $2\psi+1$ such points, so by Lemma W
$$\delta_{a,b}\le\frac{16}{3L_2}+\frac{2}{L_1L_2}\sum_j\hat\beta(j/L_1)^2\psi(|j|)+(\text{far part}).$$
For a wedge, $\psi(x)=\theta x$: $\delta\le\frac{16}{3L_2}+28\theta\frac{L_1}{L_2}+$far, harmless at all pairs with $L_2\ge\max(2.2\cdot10^5,1.2\cdot10^6\theta L_1)$ and $L_i\le3\cdot10^{-3}r$
(each of the three parts is then $\le2.5\cdot10^{-5}$);
there are still $\ge(\frac12-o(1))\log_2^2r$ such pairs for fixed $\theta$. For a lattice cusp of quadratic profile, $\psi(x)=x^2/N$:
$\delta\le\frac{16}{3L_2}+94\frac{L_1^2}{NL_2}+$far, harmless at pairs with $L_1\asymp L_2$ between $2.2\cdot10^5$ and $c\,N$. (A wedge hugging *both* edges defeats the
quadrant model at every pair, but then $R$ has a clean convex corner and Theorem C applies.)

**Corollary B4 (sparse protrusions)** [proved]. If $E=(R\triangle S(v,\sigma))\cap B(v,r)$ satisfies $\#(E\cap(v+[-\ell_1,\ell_1]\times[-\ell_2,\ell_2]))\le\varepsilon_1(2\ell_1+1)(2\ell_2+1)$
for all integers $\ell_1,\ell_2\ge0$, then $\delta_{a,b}(E)\le51.9\varepsilon_1$ for $a,b\ge3$. So for $\varepsilon_1\le7\cdot10^{-7}$ the conclusion of B1 holds with
$4.3\cdot10^{-3}$ replaced by $3.4\cdot10^{-3}$.

*Proof.* $w^2\le m_1m_2$, $m_i=m((k_i-v_i)/L_i)$, and by the layer-cake formula in each variable
$m_1m_2=\int_0^1\int_0^11\{m_1>s_1\}1\{m_2>s_2\}ds$, each set $\{m_i>s_i\}$ being a centred interval. So $\sum_Em_1m_2\le\varepsilon_1\sum_{\mathbb Z^2}m_1m_2\le\varepsilon_1(7.2)^2L_1L_2$. ∎

## 5. Necessary structure of a counterexample to (Q$^*_2$)

**Proposition D** [proved]. Fix $C\ge1$ and let $Q_N\subset R_N\subset[-CN,CN]^2$ with $\|R_N\|=o(\ln^2N)$ along an infinite set of $N$. Then:

1. (Theorems C, C′) For each fixed admissible cone, every clean corner of $R_N$ of that type has radius $N^{o(1)}$; every convex cap of $R_N$
   as in Theorem C′ with aspect ratio $\lambda\in[\lambda_0^{-1},\lambda_0]$ has depth $H=N^{o(1)}$. In particular protrusions come within distance $N^{o(1)}$ of each
   corner of $Q_N$.
2. (Theorem B, B1) At each corner $v$ of $Q_N$, with $S$ the lattice quadrant at $v$ containing $Q_N$, all but $o(\ln^2N)$ of the pairs with
   $8\le L_1,L_2\le3\cdot10^{-3}N$ have $\delta_{a,b}(R_N\setminus Q_N,v)\ge3.6\cdot10^{-5}$. This includes elongated pairs: for $L_1=8$ and every $L_2$, the
   protrusions have weighted density $\gtrsim3.6\cdot10^{-5}$ within $O(1)$ of the vertical line through $v$, along a length of order $L_2$. So they
   hug both edge lines near every corner, at every scale.
3. (Theorem B, any centres) For every fixed $U\in GL_2(\mathbb Z)$, at all but $o(\ln^2N)$ pairs, $UR_N$ is not $7.5\cdot10^{-5}$-close in weighted density
   to any lattice quadrant at any centre.
4. (`constructor_A.md` Theorems 4, 5) $R_N$ has no fat extreme in a fixed lattice direction, and its protrusions do not lie on $N^{1-\varepsilon}$ lines.

*Proof.* 1 is Theorems C, C′. For 2: $R_N\triangle S\subset(R_N\setminus Q_N)\cup(S\setminus Q_N)$ and $S\setminus Q_N$ lies outside $B(v,N)$, so its density is
$\le3.6\cdot10^{-5}$ for $L_i\le3\cdot10^{-3}N$ (B1). If $\ge\varepsilon\ln^2N$ pairs had $\delta(R_N\setminus Q_N)<3.6\cdot10^{-5}$, Theorem B would give $\|R_N\|\ge0.00217\varepsilon\ln^2N$.
3 is Theorem B again; 4 is quoted. ∎

## 6. The remaining gap and the missing lemma

**Fact F (fractional relaxation)** [proved, standard]. Let $\theta\in C_c^\infty(\mathbb R^2)$, $0\le\theta\le1$, $\theta=1$ on $[0,1]^2$, ${\rm supp}\,\theta\subset(-C,C)^2$, and
$f_N(k)=\theta(k/N)$. Then $f_N=1$ on $Q_N$, $0\le f_N\le1$, ${\rm supp}\,f_N\subset[-CN,CN]^2$, and $\|f_N\|_W\le\|\hat\theta\|_{L^1(\mathbb R^2)}=O(1)$.
*Proof.* Poisson summation: $F_{f_N}(t)=\sum_{m\in\mathbb Z^2}N^2\hat\theta(N(m-t))$, so $\int_{\mathbb T^2}|F_{f_N}|\le\int_{\mathbb R^2}N^2|\hat\theta(Nt)|dt$. ∎

Consequences. (i) A proof of (Q$^*_2$) must use that $R$ is 0/1-valued beyond $L^2$ information. In Theorems C, C′ integrality enters through
(F3) on fibres; in Theorem B only through the exact model $S$, while the perturbation is controlled by Cauchy–Schwarz on $D_{a,b}$, which cannot
tell $1_R$ from a fractional $f$. So Theorem B cannot be pushed to positive-density protrusions without a new ingredient. (ii) Positive-density
protrusions can erase a corner: if $R\supset\mathbb Z^2\cap B(v,r)$, every term $T_{a,b}$ at $v$ with $2^a,2^b\ll r$ vanishes up to tails, since the windowed
plane vanishes on $D_{a,b}$ (§4). So there is no robust single-corner lemma; the lower bound must come from other centres or other
frequency boxes. (iii) Constructor A's fibre and coset arguments lose exactly when $\gtrsim N^{1-o(1)}$ nonempty fibres precede the block $Q_N$ from
both sides (`constructor_A.md` §7).

**Missing lemma (ML-B)** [open]. *For each $C\ge1$ there are $c,K>0$ such that for every $R$ with $Q_N\subset R\subset[-CN,CN]^2$ there are at least
$c\ln^2N$ pairs $(a,b)$ with $8\le2^a,2^b\le N$ and, for each, a spatial centre $v_{a,b}\in\mathbb Z^2$ and a frequency centre $\theta_{a,b}\in\mathbb T^2$ such that
(i) $\int_{\theta_{a,b}+D_{a,b}}\big|\sum_k1_R(k)w_{a,b}(k-v_{a,b})e(k\cdot t)\big|dt\ge c$, and (ii) the enlarged boxes $\theta_{a,b}+S'_a\times S'_b$ have overlap at most $K$.*

By Theorem A$_0$, (ML-B) implies (Q$^*_2$) with $c(C)=c^2/K$. It is a local-to-global statement: the norm is certified by pieces that each see $R$
only at one scale and one place, after demodulation by one frequency. Status of the evidence:

- [proved] (ML-B) holds with $\theta=0$ whenever Theorem B applies (a corner clean or weighted-sparse at $\gtrsim\ln^2N$ pairs).
- [numerical] For the dithered halo of §8 (protrusions of density decreasing from $1$ to $0$, positive near every corner), the best
  zero-frequency terms $\max_vT_{a,b}$ for $a,b\ge3$ range from $0.007$ to $0.09$ at $N=128$ and from $0.004$ to $0.14$ at $N=256$. That is up to
  $12$ times smaller than for the square, where every pair gives $0.049$–$0.074$. Their mean over these pairs drops from $0.031$ ($N=128$, $16$ pairs) to
  $0.023$ ($N=256$, $25$ pairs), with the same sampling, while the true norm is $3.6\|Q_N\|$ at $N=256$. This suggests that frequency centres $\theta\ne0$ are needed in general, as (ML-B)
  allows. Two values of $N$ do not establish a trend.
- [numerical] No candidate counterexample: random halos have norm $\approx0.6N$; dithered halos exceed $\|Q_N\|$ by factors $2.5$ to $6$ for
  $N\le1024$; constructor A's annealing found nothing below $\|Q_N\|$.

**Proposition E (quasi-periodic dithering is undone by cosets).** Let $\varphi:\mathbb R^2\to\mathbb R$ be concave with $\varphi\ge1$ on $[0,N-1]^2$, put
$\vartheta=\min(1,\max(0,\varphi))$, and let $R_N=\{k\in\mathbb Z^2\cap[-\frac N2,\frac{3N}2)^2:\{k\cdot\alpha\}<\vartheta(k)\}$, so $Q_N\subset R_N\subset[-\frac N2,\frac{3N}2)^2$. (The halos `sturm`,
`sturm_inf` of §8 are the case $\varphi=1-2d/N$, $d$ the Euclidean or sup-distance to $[0,N-1]^2$.) Suppose
$$\text{(BA)}\qquad\|q\cdot\alpha\|\ge c_\alpha|q|^{-2}\quad(q\in\mathbb Z^2\setminus\{0\}),\qquad\text{and put }\Lambda=\max(1,(2/c_\alpha)^{2/3}).$$
Then $\|R_N\|\ge\frac{C_0^2}{12}\ln^2\frac{N^{2/3}}{1344\Lambda^2}$ for $N\ge N_0(\alpha)$. [proved, given (BA)]

(BA) holds [proved] for $\alpha=(\theta,\theta^2)$, $\theta$ a real cubic irrational. Let $a_3\theta^3+\dots+a_0=0$ be its minimal equation over $\mathbb Z$, with
conjugates $\theta=\theta_1,\theta_2,\theta_3$. For $q\ne0$ let $\xi=q_1\theta+q_2\theta^2-p$ with $|\xi|=\|q\cdot\alpha\|\le\frac12$. Then $|p|\le(|\theta|+\theta^2)|q|_1+\frac12$, so
$|q_1\theta_j+q_2\theta_j^2-p|\le C_\theta|q|$. Moreover $a_3^2\xi$ is a nonzero algebraic integer (since $a_3\theta$ is integral and $1,\theta,\theta^2$ are independent
over $\mathbb Q$), so its norm is a nonzero integer: $a_3^6|\xi|C_\theta^2|q|^2\ge1$. For $\alpha=(\sqrt2-1,\sqrt3-1)$, used in §8, (BA) is not known. The
proof below goes through with $\Lambda$ replaced by $\Lambda_T\le C_\delta T^\delta$ under (S): $\|q\cdot\alpha\|\ge c_\delta|q|^{-2-\delta}$ for all $q\ne0$ and every $\delta>0$. That gives
$\|R_N\|\ge(\frac{C_0^2}{27}-O(\delta))\ln^2N$ for large $N$. (S) follows from the linear-forms version of Schmidt's theorem (Acta Math. 125 (1970)), with Roth's theorem
when $q_1q_2=0$; we did not re-check it from the source, so this case is [conditional on (S)].

*Proof.* (1) *Two short periods.* Let $B_T=\{(k,y)\in\mathbb R^2\times\mathbb R:|k|_\infty\le T,\ |k\cdot\alpha-y|\le T^{-2}\}$, a symmetric convex body of volume $8$, with
successive minima $\lambda_1\le\lambda_2\le\lambda_3$ for $\mathbb Z^3$. If $0\ne(k,y)\in\mathbb Z^3\cap\lambda B_T$ with $\lambda<1$, then $k\ne0$ (else $0<|y|<1$), and
$c_\alpha(\sqrt2\lambda T)^{-2}\le\|k\cdot\alpha\|\le\lambda T^{-2}$, so $\lambda^3\ge c_\alpha/2$. Hence $\lambda_1\ge\Lambda^{-1/2}$, and Minkowski's second theorem ($\lambda_1\lambda_2\lambda_3\,{\rm vol}(B_T)\le8$)
gives $\lambda_3\le\lambda_1^{-2}\le\Lambda$. So there are independent $z_i=(k^{(i)},y^{(i)})\in\mathbb Z^3\cap\Lambda B_T$; put $e_i=k^{(i)}\cdot\alpha-y^{(i)}$, $|e_i|\le\Lambda T^{-2}$. The map
$(k,y)\mapsto(k,k\cdot\alpha-y)$ has determinant $-1$, so expanding along the last column,
$1\le|\det(z_1,z_2,z_3)|\le3\Lambda T^{-2}\max_{j<l}|\det(k^{(j)},k^{(l)})|$. Call the maximizing pair $u_1,u_2$, with errors $\epsilon_1,\epsilon_2$: $|u_i|\le\sqrt2\Lambda T$,
$u_i\cdot\alpha\equiv\epsilon_i\pmod 1$, $|\epsilon_i|\le\Lambda T^{-2}$, $|\det(u_1,u_2)|\ge T^2/(3\Lambda)$.

(2) *No wrap-around.* Let $U=[u_1\,u_2]$ and $\Gamma=U\mathbb Z^2$, of finite index. Since $\alpha_1\notin\mathbb Q$, there is $J_\alpha$ such that $\{x+j\alpha_1\}_{0\le j\le J_\alpha}$ meets
$[\frac14,\frac34]$ for every $x$. So we may pick $a\in\mathbb Z^2$ with $|a-(\frac N2,\frac N2)|\le J_\alpha+1$ and $c:=\{a\cdot\alpha\}\in[\frac14,\frac34]$. If $a+Uy\in[-\frac N2,\frac{3N}2]^2$ then
$|Uy|\le\sqrt2N+J_\alpha+1\le2N$ (large $N$), so by Cramer's rule $|y_i|\le2N\cdot\sqrt2\Lambda T\cdot3\Lambda/T^2$, and $|y\cdot\epsilon|\le12\sqrt2\Lambda^3N/T^3=\frac18$ for
$T:=\Lambda(96\sqrt2N)^{1/3}$.

(3) *Convexity.* For $m\in\mathbb Z^2$ with $k=a+Um\in[-\frac N2,\frac{3N}2)^2$: $k\cdot\alpha\equiv a\cdot\alpha+m\cdot\epsilon$, and $c+m\cdot\epsilon\in[\frac18,\frac78]$, so $\{k\cdot\alpha\}=c+m\cdot\epsilon$. Since
$0<c+m\cdot\epsilon<1$, $\{k\cdot\alpha\}<\vartheta(k)$ iff $\varphi(k)>c+m\cdot\epsilon$. Hence $\{m:a+Um\in R_N\}=\mathbb Z^2\cap K$ with
$K=\{y:a+Uy\in[-\frac N2,\frac{3N}2)^2,\ \varphi(a+Uy)-y\cdot\epsilon>c\}$, a bounded convex set. $K$ contains $P=\{y:a+Uy\in[0,N-1]^2\}$ (there $\varphi\ge1>c+y\cdot\epsilon$), and $P$
contains a closed disc of radius $\frac{N-1}{2\|U\|_{\rm op}}\ge\frac{N-1}{4\Lambda T}\ge\frac{N^{2/3}}{21\Lambda^2}$ ($N\ge50$), using $\|U\|_{\rm op}\le(|u_1|^2+|u_2|^2)^{1/2}\le2\Lambda T$.

(4) By Lemma 2 of `constructor_A.md`, $\|R_N\|\ge\|R_N\cap(a+\Gamma)\|$. The latter equals $\|\mathbb Z^2\cap K\|$, because the two trigonometric polynomials differ
by the factor $e(a\cdot x)$ and the substitution $x\mapsto U^{\rm T}x$, which preserves Haar measure on $\mathbb T^2$. Proposition 3 of `constructor_A.md`
($\phi_2(\rho)\ge\frac{C_0^2}{12}\ln^2(\rho/64)$, $\rho\ge64$) with $\rho=N^{2/3}/(21\Lambda^2)$ finishes the proof. ∎

So positive-density dirt near the corners that is quasi-periodic with a concave density profile is harmless, although it defeats Theorem B.
The open territory is dirt that is neither sparse (Theorem B), nor quasi-periodic with a concave profile (Proposition E), nor random (whose
norm is of order $N$). For a non-concave profile, step (3) still works, but it produces a non-convex set between $P$ and a bounded multiple
of $P$: an instance of (Q$^*_2$) at scale $N^{2/3}$ with a parallelogram core, so this reduction is self-similar but does not close.

## 7. Routes that fail

- [failed] *Fibres and cosets for $W_O$* (`constructor_A.md` §7): the fibre sum is $\asymp\ln N\ln\ln N$ in every lattice direction. Superseded by
  localization (Corollary C2).
- [failed] *Weighted-rank form of (F3)* (proposed in `constructor_A.md` §7). Even if it holds, in direction $e_1$ for $W_O$ the columns of the left cusp
  precede the square. Near its base they are intervals of length up to $0.74N$, so at every $y$ with $\|y\|\gtrsim1/N$ their transforms are as
  large as those of the square's columns. The discount is then by a factor $\asymp N$, not by the number of columns, and the sum stays
  $O(\ln N\ln\ln N)$.
- [failed] *Single-scale perturbation* $\|w1_R\|_W\ge\|w1_S\|_W-\|w1_E\|_W$: the error is only bounded by $\|w1_E\|_{\ell^2}\approx(\delta L_1L_2)^{1/2}$, which is useless.
  The dyadic boxes of Theorem A are what turn $L^2$ control into an $O(\delta^{1/2})$ error.
- [failed] *Localized Hanson at cones not in an open half-plane*, e.g. two wedges hugging one line through the vertex (the square's corners
  in the set $W_D=[0,1]^2\cup$ four diagonal cusps with wide bases). The fibres parallel to the supporting line are two opposite rays,
  truncated by the window. In either order of (F3) the inner points have rank $\approx M/2$, so each fibre contributes $O(1)$. (Such sets
  have other clean corners, at the junctions.)
- [failed] *Quadrant model for wedges hugging both edges*: one wedge needs $L_2\gg L_1$, the other $L_1\gg L_2$. (Covered by Theorem C instead.)
- [failed] *Triangle inequality against the protrusions*: their norm can be $\gg\ln^2N$ (`constructor_A.md` §6–7).
- [failed] *Fractional or $L^2$-only arguments*: Fact F.
- Observation: for a fixed $W$, a coset restriction of $\mathbb Z^2\cap NW$ modulo $q$ is a translated dilate of $W$ by $N/q$ (`constructor_A.md` §7), so cosets
  never simplify a fixed shape; they help only for lattice-level structure such as dithering (Proposition E).

## 8. Numerics [numerical]

Code in `code_B/` (one core; results printed; no data files). FFT grids as stated; grid sums are Riemann sums of $|F|$.

- `model1d.py`: $\int_{S_L}|g^{(N)}_L|$ for the truncated model $\sum_{j<N}$: $0.2250$ ($L=8$), $0.2227$ ($16$), $0.2221$ ($32$), $0.2219$ ($64,256$). Also
  $\min_{S_L}|g|/L=0.164$ to $0.160$. Lemma Q's bounds ($0.1321$) hold with room.
- `multiscale2d.py`: terms $T_{a,b}$ at the corner $v=0$ of $[0,N]^2$ and of $\mathbb Z^2\cap NW_O$, $1\le a,b\le\log_2N-1$, grid $4(3N+1)$.

| $N$ | $\|[0,N]^2\|$ | $\frac14\sum T$ (square) | $\|NW_O\|$ | $\frac14\sum T$ ($W_O$) | diagonal $T_{a,a}$ (square), $a=1,2,\dots$ |
|---|---|---|---|---|---|
| 32 | 5.795 | 0.249 | 12.160 | 0.702 | .079 .054 .053 .064 |
| 64 | 7.189 | 0.371 | 16.494 | 0.858 | .079 .055 .050 .052 .064 |
| 128 | 8.748 | 0.518 | 22.434 | 1.024 | .079 .055 .050 .049 .052 .064 |
| 256 | 10.470 | 0.690 | 30.871 | 1.227 | .079 .055 .050 .049 .049 .052 .064 |

  The middle diagonal terms equal $0.049\approx0.222^2$, the product of the two 1D model integrals. For $W_O$ at $N=256$,
  $T_{a,b}(W_O)/T_{a,b}(\text{square})=1.000$–$1.001$ for $a,b\le2$ and $\le1.5$ for $a,b\le4$; at the largest scales the window reaches the cusps and the
  ratio grows to $\approx4$. The sum $\sum T$ is $16$–$26\%$ of $\|R\|$ in these examples (before the factor $\frac14$).
- `dirty.py`: $R=Q_N\cup X$, $X\subset[-\frac N2,\frac{3N}2)^2\setminus Q_N$ with local density $\vartheta=(1-d/(N/2))_+$. `sturm`: $X=\{\{k\cdot\alpha\}<\vartheta\}$, $\alpha=(\sqrt2-1,\sqrt3-1)$,
  $d$ Euclidean; `sturm_inf`: same with $d$ the sup-distance (no curvature); `random`: independent coins of bias $\vartheta$. Grid factor 4 ($N\le512$)
  or 2 ($N=1024$); factor 2 vs 4 agree to $0.1\%$ for the halos at $N=128,256$, and underestimate the square by about $5\%$.

| $N$ | $\|Q_N\|$ | `sturm` | `sturm`$/\ln^3N$ | `sturm_inf` | `sturm_inf`$/\ln^2N$ | `random` |
|---|---|---|---|---|---|---|
| 32 | 5.64 | 14.05 | 0.337 | 13.89 | 1.157 | 20.9 |
| 64 | 7.04 | 20.80 | 0.289 | 19.88 | 1.149 | 40.2 |
| 128 | 8.58 | 29.86 | 0.261 | 27.23 | 1.157 | 79.3 |
| 256 | 10.29 | 42.56 | 0.250 | 37.13 | 1.208 | 156.6 |
| 512 | 12.14 | 59.93 | 0.247 | 48.94 | 1.258 | — |
| 1024 | 13.3 | 83.94 | 0.252 | 63.12 | 1.314 | — |

  The halos are not counterexamples: their norms exceed $\|Q_N\|$ by factors $2.5$–$6$ and grow at least like $\ln^2N$. `sturm` behaves like
  $0.25\ln^3N$ in this range (the round level sets add chirps); `random` grows like $0.6N$.
- `maxcentre.py`: $\max_vT_{a,b}(R,v)$ over all spatial centres (periodized windows, $t$ sampled on the FFT grid, $\le8$ points per half-shell and
  coordinate). Square, $N=64$: the maximum is attained at a corner at every pair, values $0.051$–$0.079$. `sturm_inf`, $N=64$ and $N=128$:
  large at small scales (up to $0.95$ at $(1,1)$), but in the bulk $3\le a,b\le6$ at $N=128$ the values are $0.007$–$0.09$ (e.g. $0.007$ at $(6,4)$,
  $0.008$ at $(4,6)$, $0.019$ at $(4,5)$). $\frac14\sum_{a,b}\max_vT=1.08$ at $N=128$, against $\|R\|=27.2$.
  $N=256$, $3\le a,b\le7$, $4$ points per half-shell and coordinate: square, values $0.049$–$0.074$, maximum at a corner (at the centre of $Q_N$
  for the largest scales), $\frac14\sum=0.356$; `sturm_inf`, values $0.004$–$0.137$ ($0.004$ at $(3,7)$ and $(4,7)$, $0.005$ at $(7,3),(7,4),(7,5)$),
  $\frac14\sum=0.147$, against $\|R\|=37.1$.
