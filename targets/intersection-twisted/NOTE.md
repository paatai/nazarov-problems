STATUS (2026-12-07 19:36 UTC): NOTE v2 (note-writer), complete for this pass. Main claim C2 (all twisted / periodic points are ellipsoids, given MSY) is [proved] in `constructor_A.md` §3; global dynamics: C5 (convex), C6/C6' (star bodies: converge or escape to infinity) [proved]; missing lemma C7 = no escape. AUDIT PENDING. Literature check of the one-step inequality and of Theorems A–D novelty PENDING.

# N107 / P068-Q1 / P076-Q1 / ATT-fnrz-intersection-body-fixed-periodic — twisted fixed and periodic points of the intersection body operator

## 1. Source

**FNRZ, arXiv version** (A. Fish, F. Nazarov, D. Ryabogin, A. Zvavitch, *The behavior of iterations of the intersection body
operator in a small neighborhood of the unit ball*, arXiv:1003.4056 (2010), §1, displayed Question, p. 2; source
`data/src/P068/main.tex`, text `data/pdf/P068_arxiv.txt`):
> Let $B_d$ be the unit Euclidean ball. We have $\rho_{\I(B_d)}(\xi)= \mbox{vol}_{d-1}(B_d\cap \xi^\bot)=\mbox{vol}_{d-1}(B_{d-1})$. Thus, $B_d$ is a fixed point of $\I$ in $\S_d$.
> **Question:** *Do there exist any other fixed or periodic points of $\I$ in $\S_d$, $d \ge 3$?*
> In this paper we show that there are no such points in a small neighborhood of the ball $B_d$.

**FNRZ, published version** (*The unit ball is an attractor of the intersection body operator*, Adv. Math. 226 (2011)
2629–2642, DOI 10.1016/j.aim.2010.07.018; `data/pdf/P076.txt`). Abstract: "E. Lutwak asked if there is any other star-shaped
body that satisfies this property." p. 2630: "Let $S_d$ be the set of all equivalence classes of star-shaped origin symmetric
bodies in $\mathbb R^d$ (two bodies are equivalent if they can be obtained from each other by a linear transformation). We endow
$S_d$ with the Banach–Mazur distance $d_{BM}(K,L)=\inf\{b/a:\exists T\in GL(d),\ aK\subseteq TL\subseteq bK\}$. We note that
$I(TL)=|\det T|(T^*)^{-1}(IL)$ … hence the action of $I$ on $S_d$ is well defined." Question (p. 2630) as above.
Theorem 1 (p. 2630): "$I^mL\to B_d$ in $S_d$ as $m\to\infty$, for all $L$ sufficiently close to $B_d$ in the Banach–Mazur
distance." Corollary (p. 2631): "If $I^mL=L$ for some $m\ge1$ and $L$ is close to $B_d$ in Banach–Mazur distance, then $L$ is
an ellipsoid." (Here $I^mL=L$ is an equality in $S_d$, i.e. $I^mL=TL$ for some $T\in GL(d)$.)

Related problem statements: Lutwak, *Selected affine isoperimetric inequalities* (Handbook of Convex Geometry, 1993), Open
Problem 12.8 (is $I^2K=cK$ only for centred ellipsoids?); Gardner, *Geometric Tomography*, Problems 8.6, 8.7 (case $i=n-1$).
Problem sheet: `problems/N107-fixed-and-periodic-points-of-the-intersection-bo/problem.tex`. Openness blocks:
`catalog/openness/D_convex.md` (P068-Q1 / P076-Q1) and `catalog/openness/ATT_attributed.md`
(ATT-fnrz-intersection-body-fixed-periodic); both rate "$m\ge3$ low, twisted $I^2K=cRK$ medium" and state "no functional is
known to be monotone along $I$-iterations" — the latter is **false** (see §3.4, §5).

## 2. Precise statement

**Notation.** A star body $K\subset\mathbb R^n$ is a compact set, star-shaped w.r.t. $0$, with positive continuous radial
function $\rho_K(\theta)=\max\{r\ge0:r\theta\in K\}$; extend $\rho_K$ to $\mathbb R^n\setminus0$ as a $(-1)$-homogeneous function.
$|K|=\frac1n\int_{S^{n-1}}\rho_K^n\,d\theta$. Intersection body: $\rho_{IK}(u)=|K\cap u^\perp|_{n-1}
=\frac1{n-1}\int_{S^{n-1}\cap u^\perp}\rho_K^{n-1}(\theta)\,d\theta=\omega_{n-1}\,\mathcal R(\rho_K^{n-1})(u)$, where $d\theta$
is Hausdorff measure on the great subsphere and $\mathcal R$ is the *normalized* spherical Radon transform (average over
$S^{n-1}\cap u^\perp$; MSY's normalization). $IK$ is an origin-symmetric star body. Origin symmetry of $K$ is not assumed.

**Transformation rules** (verified, proof in `constructor_A.md` §2.1): for $A\in GL(n)$, $\lambda>0$, $U\in O(n)$:
$I(AK)=|\det A|\,A^{-t}IK$; $I(\lambda K)=\lambda^{n-1}IK$; $I(UK)=U\,IK$; $I^2(AK)=|\det A|^{n-2}A\,I^2K$;
$I^m(AK)=c\,A^{(-t)^m}I^mK$ with $A^{(-t)^m}=A$ ($m$ even), $A^{-t}$ ($m$ odd), $c=c(A,m)>0$. Hence $I$ acts on
$\mathcal S_n=\{\text{star bodies}\}/GL(n)$, and $d_{BM}(IK,IL)\le d_{BM}(K,L)^{n-1}$.

**Problem (FNRZ/Lutwak, in $\mathcal S_n$).** Let $n\ge3$. If $K$ is a star body with $I^mK=TK$ for some $m\ge1$ and
$T\in GL(n)$, must $K$ be a (centred) ellipsoid?

**Twisted equations (the target of this file).** (T1) $IK=TK$, $T\in GL(n)$ not a scalar; (T2) $I^2K=cRK$, $c>0$,
$R\in SO(n)$ (or $O(n)$), $RK\ne K$ a priori.

**Reductions** (elementary, `constructor_A.md` §2.4):
- (R1) $IK=TK\Rightarrow I^2K=|\det T|\,T^{-t}T\,K$. If $T=\pm T^t$ this is $I^2K=cK$ (MSY). If $T=\lambda U$, $U\in O(n)$:
  $I^2K=\lambda^nU^2K$.
- (R2) Under $K\mapsto AK$, $T\mapsto|\det A|A^{-t}TA^{-1}$ (congruence) and the cosquare $M=T^{-t}T\mapsto AMA^{-1}$
  (similarity). If the symmetric part of $T$ is definite, $T$ is congruent to $\bigoplus_j\begin{pmatrix}1&a_j\\-a_j&1\end{pmatrix}\oplus I$,
  and then $I^2K'=cQK'$ with $Q=\bigoplus_j\mathrm{Rot}(-2\arctan a_j)\oplus I\in SO(n)$, $K'=A^{-1}K$: (T1) $\Rightarrow$ (T2).
  If the symmetric part is indefinite/singular, $M$ may have eigenvalues off the unit circle (e.g. $T=\begin{pmatrix}1&2\\0&-1\end{pmatrix}\oplus1$,
  eigenvalues $3\pm2\sqrt2$).
- (R3) $I^2K=cRK\Rightarrow I^{2k}K=c_kR^kK$. If $R^N=\mathrm{Id}$ this is a scalar periodic point $I^{2N}K=c'K$ (open
  before this pass for $2N\ge3$); if $R$ has infinite order, $\overline{\{R^k\}}$ is a torus.
- (R4) Ellipsoid solutions: $K=AB_n$ solves $I^mK=TK$ iff $T=\lambda AVA^{-1}$ ($m$ even) resp. $T=\lambda A^{-t}VA^{-1}$
  ($m$ odd) for some $V\in O(n)$, $\lambda>0$. (T2) with $K$ an ellipsoid forces $RK=K$.

## 3. Known results (exact statements)

3.1 **MSY** (E. Milman, S. Shabelman, A. Yehudayoff, Invent. Math. 241 (2025) 509–558, arXiv:2408.08171; source in
`/tmp/msy/noc2-I2K.tex`). Thm 1.1: "Let $K$ be a star body in $\mathbb R^n$, $n\ge3$. Then $I^2K=cK$ for some $c>0$ iff $K$ is
a centered ellipsoid." Cor 1.2: $IK=cK$ iff $K$ is a centred ball. Remark 1.4: both hold for star-shaped bounded Borel sets
up to null sets. Cor 1.5: for $0\le\rho\in L^\infty(S^{n-1})$, $\mathcal R(\rho^{n-1})=c\rho$ iff $\rho$ is constant. They write:
"The authors of [FNRZ] also asked what the periodic points of $I$ are, and Theorem 1.1 provides a partial answer in this
direction." Method (numbering of the arXiv v4 source): (i) Prop 6.2 (first variation): for an admissible radial
perturbation with $f=\dot\rho$, $\frac{d}{dt}|IK_t|=(n-1)\int\rho_{I^2K}\rho_K^{n-2}f$, so $I^2K=cK$ iff $K$ is stationary for
$|IK|-(n-1)c|K|$; (ii) continuous Steiner symmetrization $S^t_uK$ is an admissible, volume-preserving radial perturbation of a
Lipschitz star body for a.e. $u$ (Prop 6.3, Cor 4.12); (iii) Thm 1.13: $t\mapsto|I(S_u^tK)|$ is non-decreasing, with an
equality analysis (rectangles $R_{\mathbf y}$, three cases; uses $B^n_\infty\not\subset 2B^n_1$ for $n\ge3$); (iv) Lemma 1.14
(= 7.6), Thm 7.5: midpoints of chords near $0$ lie on hyperplanes; Thm 7.8 (after Soltan) $\Rightarrow$ ellipsoid; (v) Thm A.1:
solutions of $I^2K=cK$ (and of $I^\ell K=cK$) are $C^\infty$. The equation enters only through (i)+(ii):
$\frac d{dt}|I(S^t_uK)|=0$ (Cor 6.4).

3.2 **FNRZ** (Adv. Math. 2011): Theorem 1 and Corollary as quoted in §1 — local, but **in $S_d$, i.e. modulo $GL(d)$**; so the
*local* twisted problem (every $L$ near $B_d$ with $I^mL=TL$ is an ellipsoid) is already settled there. Multipliers: with
$\mathcal R$ normalized, $\mathcal RH_k=(-1)^{k/2}v_{d,k}H_k$ ($k$ even), $v_{d,k}=\frac{1\cdot3\cdots(k-1)}{(d-1)(d+1)\cdots(d+k-3)}$,
$(d-1)v_{d,2}=1$, $(d-1)v_{d,2l}\le\frac3{d+1}\le\frac34$ ($l>1$); the $H_2$ part is removed by a linear map.

3.3 **Classical tools.** Lutwak, *Intersection bodies and dual mixed volumes*, Adv. Math. 71 (1988) 232–261:
$\tilde V_1(K,L)=\frac1n\int\rho_K^{n-1}\rho_L$; Lemma (8.9): $\tilde V_1(K,IL)=\tilde V_1(L,IK)$; dual Minkowski inequality (4.2):
$\tilde V_1(K,L)^n\le|K|^{n-1}|L|$, equality iff $K,L$ are dilates. Busemann intersection inequality (Busemann; star bodies:
Petty, Gardner): $|IK|\le\frac{\omega_{n-1}^n}{\omega_n^{n-2}}|K|^{n-1}$, equality ($n\ge3$) iff $K$ is a centred ellipsoid.
Busemann's theorem: $K$ origin-symmetric convex $\Rightarrow IK$ convex (Gardner, GT Thm 8.1.10).

3.4 **Lyapunov functional (Lin).** Y. Lin, *Fixed and periodic points of bi-dual intersection operators*, arXiv:2611.23812
(Nov 2026, unrefereed), Theorem 1.2 (stated for $n\ge2$, $1\le m<n$): $\mathcal E_m(\mathbb I_mK)\ge\mathcal E_m(K)$ with
equality iff $\mathbb I_mK=cK$; "every periodic point up to dilation is already a fixed point up to dilation". By their (1.6),
$\mathbb I_{n-1}=\frac{n-1}{\sigma_n}I^2$ and $\mathcal E_{n-1}\propto(|IK|/|K|^{n-1})^{1/n}$. Lin does **not** draw the
consequence for $I$ (he only remarks the ellipsoidal endpoint). Combined with MSY this already gives the *scalar* periodic
case $I^mK=cK$ (all $m$). Not covered there: the $GL$-twisted case (needs $GL$-invariance), odd $m$ directly.

3.5 **Others.** Spektor, arXiv:2607.09412 (2026): local quantitative stability of $I^2$, gap $(n-2)(n+4)/(n+1)^2$; states
"$I^mK=cK$ for $m\ge3$ … remains open". Lin–Xiong, arXiv:2510.26381: $I_i^2K=cK$ iff ball ($1\le i\le n-2$). For $n=2$:
$IK=2UK$ ($U$ = rotation by $\pi/2$) for origin-symmetric $K$, so every point of $\mathcal S_2$ is fixed.

## 4. Case split
- (a) scalar periodic $I^mK=cK$, $m\ge3$; (b) twisted $m=1,2$: $T=\lambda U$; $T$ with definite symmetric part
  ($\Rightarrow$ (T2)); $T$ with indefinite symmetric part (hyperbolic cosquare possible); (c) general $I^mK=TK$.
- local (near $B_n$, settled by FNRZ in $\mathcal S_n$) vs global; $n=3$ vs general $n$ (no difference below).
- Beyond the question: global dynamics of $[K]\mapsto[IK]$ on $\mathcal S_n$ (is $B_n$ a global attractor?): convex bodies
  (compact orbit closure by John + Busemann) vs star bodies (no a priori compactness).
- Tractability after this pass: (a)–(c) are reduced to MSY Thm 1.1 by the one-step monotonicity of the $GL$-invariant
  Busemann ratio $\beta(K)=|IK|/|K|^{n-1}$ (C1, C2). Global attraction: convex case done (C5); star-body case reduced to a
  no-escape lemma (C6', C7).

## 5. Forbidden / false routes
- $n=2$: everything fails (every origin-symmetric body is fixed in $\mathcal S_2$); any proof must use $n\ge3$ (here only
  through MSY).
- "No functional is monotone along $I$-iterations" (openness blocks): false; $\beta(IK)\ge\beta(K)$ is a two-line
  consequence of Lutwak's Lemma 8.9 and Hölder (C1).
- Direct rerun of MSY's variational step for (T2): with $I^2K=cRK$ the first variation is
  $\frac d{dt}|I(S^t_uK)|=(n-1)c\int\rho_K(R^{-1}\theta)\rho_K^{n-2}(\theta)f_u(\theta)\,d\theta$, which has no reason to vanish;
  (T2) is not an Euler–Lagrange equation (the map $\rho\mapsto(\rho\circ R^{-1})\rho^{n-2}$ has a non-symmetric derivative
  unless $R^2=I$ and $\rho\circ R=\rho$). Not needed (C3 gives $RK=K$ directly). [failed as stated]
- Linearization at the ball cannot see global orbits; the $H_2$ multiplier is exactly $\pm1$ (neutral, $GL$ directions).
- A lower bound on $\beta$ does not control $d_{BM}(\cdot,B_n)$, even after one step (thin-spike example,
  `constructor_A.md` §6.4, [proved]), so the star-body global-attractor question needs a genuine compactness input.
- Stability of the equality case of Lemma 1 ("small increment of $\beta$ $\Rightarrow$ near an ellipsoid") fails far from the
  ball. The ball ∪ thin cylinder / ball ∪ thin disc shapes form approximate 2-cycles of $I$ at Banach–Mazur distance $\to\infty$
  (`constructor_A.md` §6.5) [conditional on a leading-order model; numerically confirmed in §7.2(c)]. So no-escape cannot come from
  $\beta$ plus local information.
- Busemann's convexity theorem is for origin-symmetric convex bodies; do not apply it to non-symmetric $K$.

## 6. Claim ledger
| id | claim | tag | where |
|---|---|---|---|
| C0 | transformation rules of §2, reductions R1–R4 | [proved] | constructor_A §2 |
| C1 | for every star body $K$: $|IK|^n\le|K|^{n-1}|I^2K|$, i.e. $\beta(IK)\ge\beta(K)$, equality iff $I^2K=cK$; $\beta$ is $GL(n)$-invariant (ingredients classical; explicit statement likely known — literature check pending) | [proved] | constructor_A §2.3, §3 |
| C2 | Theorem A: $n\ge3$, $K$ star body, $I^mK=TK$ ($m\ge1$, $T\in GL(n)$) $\Rightarrow K$ is a centred ellipsoid; same for Borel star-shaped sets up to null sets. Covers (T1), (T2), all periods | [proved] modulo MSY Thm 1.1 (published); AUDIT PENDING | constructor_A §3 |
| C3 | (T2) with $R\in O(n)$ $\Rightarrow RK=K$ and $R\,IK=IK$, without MSY, any $n\ge2$ | [proved]; audit pending | constructor_A §4.1 |
| C4 | admissible $T$: $I^mK=TK$ has a star-body solution iff $T=\lambda AVA^{-1}$ ($m$ even) / $\lambda A^{-t}VA^{-1}$ ($m$ odd), $V\in O(n)$; e.g. no solution if the cosquare $T^{-t}T$ has an eigenvalue off the unit circle ($m$ odd) | [proved] modulo MSY; audit pending | constructor_A §4.2 |
| C5 | Theorem B: $n\ge3$, $K$ origin-symmetric convex body $\Rightarrow d_{BM}(I^jK,B_n)\to1$ (global version of FNRZ Thm 1 for convex bodies) | [proved] modulo MSY + Busemann + John + Blaschke; audit pending | constructor_A §5 |
| C6 | Theorem C: for every star body $K$ ($n\ge3$), either $d_{BM}(I^jK,B_n)\to1$ or $([I^jK])_j$ has no accumulation point in $(\mathcal S_n,d_{BM})$ | [proved] modulo MSY + FNRZ Thm 1; audit pending | constructor_A §6.1 |
| C6' | Theorem D: for every star body ($n\ge3$), either $d_{BM}(I^jK,B_n)\to1$ or $d_{BM}(I^jK,B_n)\to\infty$; key step Lemma 6.1: $I^3$ maps $\{B_n\subseteq L\subseteq MB_n\}$ into a uniformly Hölder family (Funk–Hecke decay $k^{-(n-2)/2}$, Sobolev) | [proved] modulo MSY + FNRZ Thm 1 + standard Sobolev facts; audit pending | constructor_A §6.2 |
| C7 | missing lemma (no escape): $\liminf_jd_{BM}(I^jK,B_n)<\infty$ for every star body; equivalent to $B_n$ being a global attractor in $\mathcal S_n$ | open; [numerical] evidence in constructor_A §7.2 | constructor_A §6.3 |
| C8 | MSY's first-variation argument rerun verbatim for (T2) | [failed] (not an E–L equation; superseded by C2/C3) | constructor_A §4.3 |
| C9 | numerics: $\beta(K)<\beta(IK)<\beta(I^2K)<3\pi^2/4$ for 6 non-ellipsoidal bodies in $\mathbb R^3$; Lutwak identity to $10^{-9}$–$10^{-13}$; orbits of non-convex (spiky, random, non-symmetric) bodies all converge in $\mathcal S_3$ | [numerical] | constructor_A §7; code_A/ |
| C10 | ball ∪ thin cylinder $\leftrightarrow$ ball ∪ thin disc: exact sections and $d_{BM}$ bounds [proved]; approximate 2-cycles with $V\mapsto\kappa^{n(n-1)}V^{(n-1)^2}$, unstable fixed point $V^*$, $d_{BM}\to\infty$ | [conditional on leading-order error bounds]; [numerical] lingering confirmed for $n=3$ | constructor_A §6.5, §7.2(c) |

Novelty (to be checked by the literature role): the scalar periodic case is implicit in Lin (2026, Thm 1.2 at $m=n-1$) +
MSY but not stated for $I$; the $GL$-twisted case (C2 in full), C4, C5, C6, C6', C10 were not found in MSY, FNRZ, Spektor,
Lin, Lin–Xiong. Side remark: for $f=\rho_K^{n-1}\ge0$, $\beta(K)$ is, up to a constant, $(\|\mathcal Rf\|_n/\|f\|_{n/(n-1)})^n$, so the Busemann
intersection inequality for star bodies is the sharp $L^{n/(n-1)}\to L^n$ bound for the spherical Radon transform on non-negative
functions. Under central projection ($d=n-1$; the weight $(1+|x|^2)^{-d/2}$ corresponds to the constant function on the sphere)
this should match the endpoint inequality $L^{(d+1)/d}(\mathbb R^d)\to L^{d+1}$ whose extremizers M. Christ identified
(*Extremizers of a Radon transform inequality*, arXiv:1106.0719, Thm 1.2: $c(1+|\phi(x)|^2)^{-d/2}$, $\phi$ affine, matching the
centred ellipsoids). The transfer of measures was not checked here. Compactness of
extremizing sequences modulo symmetries, if available in the literature, would concern only orbits with $\beta_j\to\beta(B_n)$; it
is not used here.

## Fixes after the hostile audit and the blind reconstruction (2026-12-07 12:28 PT)
- F1: Remark 3.1 needs a line showing that I respects null sets. T4 (blind): Proposition 4.2's solution-set clause — the ellipsoid AB_n solves
  I^m K = TK only if λ = c_m(A), which fixes its volume (for even m, λ = |det T|^{1/n}).
- F2, F3 (novelty): Lemma 1 is known in substance (Wei–Wang–Lu, Ann. Polon. Math. 113 (2015), Thm 4.2 at i = 0, index misprint; Lin,
  arXiv:2611.23812, inequality (7.3)); the scalar periodic case follows at once from Lin 2026 + MSY; new as far as we can tell: the explicit full
  answer including GL twists, and Theorems B–D.
- F4: §6.5(c)–(d) and ledger C10 are [heuristic] (the model's hypothesis is false; constants wrong at leading order). F5: §7 wording.

