Curated by Paata Ivanisvili

# Hostile audit B of Theorem 3 (target `flotation-homothety-revolution`, problem N123)

**Audited file:** `constructor_A.md`, md5 `06c6374cdad84f79db43fbf976db91f4` (unchanged during the audit); Sections 1, 2, 7 and the parts of 8-12 that concern Theorem 3. Times in PT, 21 December 2026: started 16:33, first verdict saved 16:41, last change: see the end. No `blind_*` file and no `audit_hostile_A.md` of this target was read (`AUDIT.md` was).

**Claim.** `K` in `R^2` convex body, `K = -K`. If `K_delta = lambda K` for ONE `delta` in `(0,|K|/2)` and some `lambda > 0`, then `K` is an ellipse.

## 1. Verdict

| Claim | Verdict | Novelty |
|---|---|---|
| **Theorem 3** | **VALID.** Every step of Section 7 was re-derived; no gap. No mathematical fix is required; three wording fixes (Section 2) | NEW AS FAR AS WE CAN TELL |
| It answers the Question of the sheet | YES: the Question asks exactly this (`K^D = lambda K`, `D` in `(0,1/2)`, `lambda > 0`, `K = -K`, no closeness to the disc) | |

In addition the audit gives

* a **second, independent proof of the last part** (it replaces Steps 5-6, the arcs on which `h` is constant, by a countability argument), and a shorter proof of the regularity step and, for the plane, of the theorem of Meyer and Reisner. The complete proof has 2.5 pages and uses no external theorem: Section 6 and `code_audit_B/n123_theorem3_proof.tex`;
* a **stronger statement** with a short proof, not part of the audited claim and in need of its own check: if `K_delta` is a *linear image* of `K = -K`, then `K` is an ellipse (Section 7).

## 2. Fixes

No fix concerns the validity. Wording:

* **W1** (end of Section 7, "Where the hypotheses enter"). The sentence on non-symmetric bodies names only Step 3(ii). For the actual counterexamples a border position exists, and the step that fails is Step 4 (Section 4(a) below). Replace the first sentence by: "`K = -K`: (i) [MR91]; (ii) in Step 1(b) the function `w` is even; (iii) `h` and `Q` have period `pi`, so that on `S` the function `Q` has one maximum and one minimum (Step 4), and `SL(2)` gives four sign changes on `S` (Step 3(ii)). For bodies that are not symmetric Step 4 fails: the two ends of a chord may lie on two different increasing arcs of `Q`."
* **W2** (Section 7, before Step 1). Say which parts of [MR91, Theorem 3] are used: (a) every support line of `K_delta` cuts off area exactly `delta`, (b) `K_delta` is strictly convex, (d) its boundary points are the centroids of the sections. Its hypotheses are: `K` 0-symmetric convex body in `R^n`, `0 < delta < |K|/2`. Nothing else is assumed.
* **W3** (Section 10/12, credits). Add: J. W. Green, Pacific J. Math. 3 (1953), 393-402, for the extremal position in `SL(2)` (there: least perimeter if and only if the second Fourier coefficients of `h` vanish) and the resulting count of sign changes; K. Ball for an independent proof of the convexity in [MR91] (Remark after Theorem 3 there).

* **Recommendation for the paper and the sheet:** use the proof of Section 6 below instead of Section 7 of the report. It is shorter, needs no external theorem, and has no case distinction for the arcs of constancy.

## 3. Line-by-line check of Section 7 (and of what it uses from Sections 1, 2)

**[MR91, Theorem 3].** Opened (full text of the paper). Statement: "Let `K` be a 0-symmetric convex body in `R^n` and `0 < delta < |K|/2`. (a) There exists a 0-symmetric convex body `K_delta` contained in `K` with the following property: for every support hyperplane `H` of `K_delta` we have `|H^+ n K| = delta` [...]. (b) `K_delta` is strictly convex. (c) If, in addition, `K` is smooth and strictly convex then `K_delta` is smooth, moreover, its boundary is a surface of class `C^2`. (d) Every point `x` of the boundary of `K_delta` is the centroid of the section `H n K` for every support hyperplane `H` of `K_delta` at `x`." The hypotheses are exactly those of Theorem 3; the body in (a) is the convex floating body. An independent proof for `n = 2` is in Section 6, Step 1.

**Set-up.** `t_delta = lambda h`, `0 < lambda < 1`, `K` strictly convex (as `K_delta` is), `h` in `C^1`, midpoint `lambda X(phi)`: correct. (7.1): `|E_+|^2-|E_-|^2 = 4 l <lambda X,theta'> = 4 lambda l h'`: correct. `(TK)_delta = T(K_delta)` for `|det T| = 1`: correct.

**Step 1 (regularity).** (a) Both triangle arguments re-derived: for `u <= 0` the section of the triangle `E, m+-d theta` at the coordinate `l+u` has the half-length `d|u|/l`; for `u > 0` the section of the triangle `y, m+-d theta` at the coordinate `l` has the centre `vl/(l+u)` and the half-length `du/(l+u)`. Both give `|u| <= l|v|/d`. The constants are uniform (`l >= d`, compactness). So `E_+-`, `X`, `h'` are Lipschitz. (b) `<E_+-',theta> = -+l`: correct. The one-sided point is that `w` is differentiable at the level `t`: the level of `E_+(phi')` is `t-l eta+o(eta)` and continuous in `eta = phi'-phi`, so it takes all values near `t`, and the slope of the upper end is `-c_+/l`; the same for the lower end; so `w'(t) = -(c_+ +c_-)/l`. Correct. Concavity of `w` on `[0,t]` gives `-w'(t) >= (w(0)-w(t))/t`, and `w(0) > w(t)` because `E_+` and `-E_-` are different boundary points (levels `+-lambda h`) of a strictly convex body. This gives `R >= l(w(0)-w(t))/(2 lambda t)`, a positive continuous function. Correct. (c) Bi-Lipschitz, one normal at each boundary point, `sin a_+- >= d/R_0`, (7.2), `R` Lipschitz: re-derived, correct. `h` in `C^2`, `R > 0` everywhere. *Directions:* `alpha_+-' = l h(nu)/(sin a_+- |E_+-|^2) > 0`: correct; `alpha_+-(phi+pi) = alpha_+-(phi)+pi` by `K = -K`; `0 < alpha_+-alpha_- < pi` because both ends lie in the open half-plane `<x,theta> > 0`: this is where `lambda > 0` enters.

**Step 2.** `rho'/rho = tan(beta-phi(beta)) = h'/h` re-derived. `{h' = 0} = {Q' = 0}` as subsets of `S`: both inclusions checked. `phi(.)` maps each component of the complement of `Crit` onto itself, so `h'` and `Q'` have the same sign there: correct. `{D = 0} = {h' = 0}` by (7.1): correct.

**Step 3.** `G` is closed: at least four sign changes is an open condition under uniform convergence. Correct. (i) `w_mu = x_2 cos psi-mu^{-2}x_1 sin psi`: re-derived; two simple zeros of the limit; convergence in `C^1` because `X` is `C^1`. Correct. (ii) `F` is coercive on `SL(2)`, so a minimizer exists although `SL(2)` is not compact; derivative `4 int H^2 q`: re-derived (`q'' = -4q`). The comparison function `sin(phi-m)sin(M-phi)` has the right signs also in the degenerate cases `M = m`, `M = m+pi`. Correct. (iii) Only connectedness of `SL(2)` is used, not compactness. `T_0` in `G` is a limit of `T_j` not in `G`; the derivatives converge in `C^1(S)` because `h_K` is `C^2` on `R^2 \ {0}` (Step 1). If all zeros of `h'` were simple, their number would be the number of sign changes, i.e. 2, and this is stable: contradiction. So a degenerate critical point exists. Correct, also if `Crit` is infinite.

**Step 4.** Checked for an arbitrary closed set `Crit` without interior (also a Cantor set): strict monotonicity of `Q` on `[m,M]`, `[M,m+pi]` holds. Equal values at two different points of `S`: one in the open arc `A`, one in the open arc `B`; the end points `m`, `M` are excluded correctly. The bookkeeping of the translates (`j' = j` or `j' = j+1`) is correct; equivalently: `D` is strictly monotone on the interval of all `phi` with `alpha_-` in `A`, `alpha_+` in `B`, and on the interval of the other type. So `Crit = {m,M}`. The last part (`D' = 0` with two terms of the same sign) is correct; it needs `l`, `alpha_+-` in `C^1`, which Step 1 gives.

**Step 5.** `alpha_+-(P)` lies in `Crit`: the case "both positive" uses that `Q' > 0` only in `A`, that `Q` is monotone on `A`, and that the two points are different: correct. `gamma` is constant on `P` because `h = r` and `|E_+-| = r'` there: correct. The maximal length exists and is attained by finitely many components, because the components are disjoint arcs of a circle of finite length. A closed arc of maximal length inside a component is the component: correct. `P+c = P` only for `c = 0 mod pi`, since `L < pi`: correct.

**Step 6.** Each level of `rho` contains at most two elements of `PP`, in `A` and `B`; `tau` has no fixed element and preserves levels, so each occurring level has exactly two and `tau` exchanges them. Orientation: the cyclic order is `A_1,A_2,B_2,B_1`; the triple `(A_1,A_2,B_2)` is positive, its image `(B_1,B_2,A_2)` is negative: contradiction for `g >= 2`. For `g = 1` both `alpha_+(A_1)` and `alpha_-(A_1)` would be `B_1`: contradiction. Correct. (Cross-check: orientation preserving bijections of the cyclically ordered set `PP` are rotations; the two elements of the top level are neighbours; so `tau` is the rotation by one step, all elements have the same level, `|PP| = 2`.)

**Second proof of the arcs case.** If `h_{TK}` is constant on an interval, then the boundary of `K` contains an arc of the ellipse `{|Tx| = r}`. Different classes of `T` modulo rotations give different conics with centre 0, which have at most four common points; so the arcs are disjoint and there are only countably many such classes. All other elements of `G` are interior points of `G` by Step 4. `SL(2)` modulo rotations is homeomorphic to the plane, and a plane without a countable set is path-connected. So `G` is everything. Steps 5-6 of the report are not needed.

**Section 8 of the report.** The reformulation with the outer billiard is correct in both directions: if the chords tangent to `lambda K` are bisected by the points of contact, then the cut-off area has the derivative `w(<c,theta'>-lambda h') = 0`, so it is constant. The two other items under "Still open" on the sheet are settled by Theorem 3, as claimed.

## 4. Would the argument prove something false?

**(a) Bodies that are not origin-symmetric.** I computed a non-elliptic solution without symmetry (5-fold rotational symmetry, `h = 1+eps cos 5phi+...`): `eps = 0.005`: `lambda = 0.147745`, `D = 0.40627`, residual `2e-11`, `R >= 0.84`; and ran the proof on it (`code_audit_B/nonsymmetric_test.py`), with "at most four sign changes on `R/2pi Z`" as the analogue of "at most two on `S`". Regularity, (7.1), (7.3) hold; eccentric `T` are in `G`, `T = id` is not (10 sign changes); so a border position with a degenerate critical point `phi_0` exists. **The first step that fails is Step 4**: at the border positions `Q'(alpha_-(phi_0))` and `Q'(alpha_+(phi_0))` have the *same* sign (`+0.0681`, `+0.0674` for one axis; `+0.0762`, `+0.0754`; `+0.0712`, `+0.0704` for two others): the two ends lie on two *different increasing* arcs of `Q`, so `D'(phi_0) = 0` is no contradiction. For `K = -K` these two arcs are the same arc of `S`. So the proof uses `K = -K` in: [MR91]; Step 1(b) (`w` even); Step 3(ii); and, decisively, Step 4.

**(b) `lambda = 0`, `delta = |K|/2`.** `K_delta = {0} = 0 K` for every `K = -K`. The proof uses `lambda > 0` three times: `X = (E_+ +E_-)/(2 lambda)` in Step 1 (no regularity for `lambda = 0`); (7.1), which becomes `0 = 0`, so `{D = 0}` is everything and (7.3) fails; and `alpha_+-alpha_- < pi`: for `lambda = 0` it is `pi`, the two ends are the same point of `S`, and Step 4 has nothing to compare. For the limiting equation `h(phi)rho(phi+pi/2) = const` one gets only `Crit+pi/2 = Crit`, which allows degenerate critical points: consistent with the Radon curves.

**(c) Radon curves and other curves with invariant curves of the outer billiard.** For *every* `K = -K` that is strictly convex and `C^1`, the boundary of `K` is an invariant curve of the outer billiard about `K_delta`. So one invariant curve is no restriction, and the first statement that fails for a table that is not `lambda K` is (7.3): `{D = 0}` is the set of critical points of `h_{K_delta}`, not of `h_K`. What remains true is `G(K) minus Sigma` contained in the set of `T` for which `h_{TK_delta}` has exactly two critical points on `S`; without `G(K) = G(K_delta)` this gives no contradiction. Test: the explicit symmetric tables `e^{it}+eps e^{int}` of Bialy, Mironov and Shalom (`n = 5, 7`), whose invariant curves are of the same type with another `eps` (`code_audit_B/tables_test.py`): for all 21 directions tested the border of `G(K)` lies strictly outside the border of `G(K_delta)` (for `n = 5`: excentricity parameter 0.064-0.178 against 0.015-0.034). For Radon curves (table `R`, invariant curve `{X+Y}` of 4-periodic points, `Y` conjugate to `X`) the same holds; the curve is a multiple of `R` only for ellipses.

## 5. Search for counterexamples

**Linearization at the disc.** With `lambda = cos g` a mode `k` is resonant iff `sin(kg)/(k sin g) = cos g`. For even `k = 2j >= 4` this is `sin(jx) = j sin x`, `x = 2g` in `(0,pi)`, which is impossible as `|sin(jx)| < j sin x`. So there is no symmetric bifurcation from the disc for any `lambda` in `(0,1)`. For odd `k` there are solutions for `k = 5, 9, 13, ...`: `lambda = 0.1486, 0.0823, 0.0569, ...`, `D = 0.4058, 0.4477, 0.4638, ...` (the non-symmetric bodies of [ANRSY26]); none for `k = 3, 7, 11`. Consistent with Theorem 3.

**Newton's method away from the disc** (`newton_symmetric.py`; modes 4..32, second harmonics normalized to 0, exact Jacobian, no axis of symmetry imposed; starts: random positive `R`, smoothed polygons with 4 to 10 sides, `max|h-1|` up to 0.125, where the parallelogram has about 0.21): `lambda = 0.95, 0.85, 0.7, 0.55, 0.4, 0.25, 0.12, 0.06`, 30 runs each: 205 of 240 converged, **all to the disc**. The other 35 ran into the constraint `min R > 0.001` with residuals `>= 0.049`; they are not solutions (Step 1 gives `R > 0`).

**Step 4 tested on bodies that are not solutions** (`check_step4.py`): 300 random `K = -K` with one maximum and one minimum of `h` per half-turn, random `D` in `(0.01,0.49)`: in all cases `h_{K_delta}` has exactly two critical points per half-turn, both non-degenerate (`|D'| >= 0.014`), and the two ends of the chord lie on arcs of different monotonicity.

**Branches from `lambda = 0`** (`radon_continuation.py`): starts at Radon bodies made of an `l_p` arc and its conjugate arc, `p = 2.3, 3, 5, 20` (up to near the hexagon), `lambda = 0.03, 0.1, 0.2, 0.35, 0.6`: 17 of 20 runs converged, all to the disc; 3 (`p = 20`) stopped at the constraint. No sign of a branch of non-elliptic solutions that starts at a Radon body.

## 6. The proof again (complete, self-contained; the same text in LaTeX: `code_audit_B/n123_theorem3_proof.tex`)

> **Theorem.** Let $K\subset\R^2$ be a convex body with $K=-K$, let $0<\delta<\frac12|K|$, and let $K_\delta$ be the intersection of all closed half-planes whose
complements cut off from $K$ a set of area $\delta$. If $K_\delta=\lambda K$ for some $\lambda>0$, then $K$ is an ellipse.

**Notation.** $e(\phi)=(\cos\phi,\sin\phi)$, $e'(\phi)=(-\sin\phi,\cos\phi)$, $h(\phi)=h_K(e(\phi))$, $\rho(\beta)=\max\{r:re(\beta)\in K\}$,
$Q=\rho^2$. These functions have period $\pi$; we regard them as functions on the circle $S=\R/\pi\Z$. Let $t(\phi)$ be the number with
$|\{x\in K:\langle x,e(\phi)\rangle\ge t(\phi)\}|=\delta$; it is continuous and $0<t<h$. The chord $\{x\in K:\langle x,e(\phi)\rangle=t(\phi)\}$ has the ends
$E_\pm(\phi)=c(\phi)\pm\ell(\phi)e'(\phi)$, where $c$ is its midpoint and $\ell>0$; $c$ and $\ell$ are continuous.

**Step 1 (Dupin; Meyer-Reisner in the plane).** *$h_{K_\delta}(e(\phi))=t(\phi)$, $t$ is $C^1$, $K_\delta$ is strictly convex, and $c(\phi)$ is its boundary point with outer normal $e(\phi)$.*

Fix $\phi$ and write $K=\{se(\phi)+ye'(\phi):|s|\le h,\ -f(-s)\le y\le f(s)\}$, where $f$ is concave on $[-h,h]$; the lower bound for $y$ comes from $K=-K$. Then
$c=te+\frac12(f(t)-f(-t))e'$. Let $t\le s\le h$. By concavity
$$
f(s)+f(-t)\le f(t)+f(s-2t),\qquad f(t)+f(-s)\le f(-t)+f(2t-s),
$$
because in both cases the arguments on the left are the outer ones and the sums of the arguments agree. This says that the reflection $x\mapsto2c-x$ maps the chord of $K$ at the
level $s$ into the chord at the level $2t-s$. So the cap $U=\{x\in K:\langle x,e(\phi)\rangle\ge t\}$ satisfies $2c-U\subset K$. Let $\psi\in\R$ and
$H=\{x:\langle x,e(\psi)\rangle\ge\langle c(\phi),e(\psi)\rangle\}$. Up to null sets the reflection maps $U\setminus H$ into $(K\cap H)\setminus U$; hence $|K\cap H|\ge|U|=\delta$,
that is,
(P1) $$
\langle c(\phi),e(\psi)\rangle\le t(\psi)\qquad\text{for all }\phi,\psi,\text{ with equality for }\psi=\phi.
$$
So $c(\phi)\in K_\delta$ and $h_{K_\delta}(e(\phi))=t(\phi)$. By (P1), used twice,
$\langle c(\phi),e(\psi)-e(\phi)\rangle\le t(\psi)-t(\phi)\le\langle c(\psi),e(\psi)-e(\phi)\rangle$. As $c$ is continuous, $t\in C^1$ and $t'=\langle c,e'\rangle$, which gives the rest.

From now on $K_\delta=\lambda K$. Then $t=\lambda h$, $0<\lambda<1$, $K$ is strictly convex, $h\in C^1$, and with the boundary point $X=he+h'e'$ of $K$ with normal $e$ we have $c=\lambda X$,
(P2) $$
E_\pm=\lambda X\pm\ell e',\qquad |E_+|^2-|E_-|^2=4\lambda\ell h'.
$$
Since $(TK)_\delta=T(K_\delta)$ for $T\in SL(2)$, every body $TK$ satisfies the hypotheses with the same $\delta$ and $\lambda$.

**Step 2 (regularity).** *$\partial K$ is a $C^1$ curve, $h\in C^2$, $h+h''>0$, and $\ell\in C^1$. The polar angles $\alpha_\pm(\phi)$ of $E_\pm(\phi)$ with $\phi-\frac\pi2<\alpha_-<\alpha_+<\phi+\frac\pi2$ are $C^1$ functions with $\alpha_\pm'>0$ and $\alpha_\pm(\phi+\pi)=\alpha_\pm(\phi)+\pi$.*

(a) Suppose that a boundary point $p$ of $K$ has more than one outer unit normal. Then $X=p$ on an interval $I$ of positive length, so $-E_-(\phi)=E_+(\phi)-2\lambda p$ for $\phi\in I$.
Hence $\partial K$ contains the arc $\Gamma=\{E_+(\phi):\phi\in I\}$ and its translate $\Gamma-2\lambda p$; $\Gamma$ is not a point, because $E_+(\phi)-\lambda p$ has the direction $e'(\phi)$. Let
$y$ be a point in the relative interior of $\Gamma$ at which $K$ has only one outer unit normal $n$. As $\Gamma$ contains no segment, $K$ near $y-2\lambda p$ is the translate of $K$ near
$y$. So $n$ is also an outer normal at $y-2\lambda p\ne y$, which is impossible for a strictly convex body. So every boundary point has one normal, and $\partial K$ is $C^1$.

(b) The line $\{\langle x,e(\phi)\rangle=\lambda h(\phi)\}$ is a $C^1$ function of $\phi$, and it is not tangent to $\partial K$ at $E_\pm(\phi)$, as it meets the interior of $K$. By the
implicit function theorem $E_\pm\in C^1$. So $X=(E_++E_-)/(2\lambda)$, $h'=\langle X,e'\rangle$ and $\ell$ are $C^1$, $h\in C^2$, and $X'=(h+h'')e'$.

(c) Fix $\phi$ and let $f$ be as in Step 1; now $f$ is $C^1$ in $(-h,h)$ and strictly concave. From $\langle E_\pm,e\rangle=\lambda h$ we get $\langle E_\pm',e\rangle=\lambda h'-\langle E_\pm,e'\rangle=\mp\ell$.
As $E_\pm'$ is tangent to $\partial K$ at $E_+=te+f(t)e'$ and $E_-=te-f(-t)e'$, we have $E_+'=-\ell(e+f'(t)e')$ and $E_-'=\ell(e+f'(-t)e')$. Adding, $2\lambda(h+h'')=\ell(f'(-t)-f'(t))>0$.

(d) $\alpha_\pm$ exist, as $\langle E_\pm,e\rangle=t>0$. By $\langle E_\pm',e\rangle=\mp\ell\ne0$ both ends move counterclockwise along $\partial K$ with non-zero speed; so $\alpha_\pm'>0$. The last
claim follows from $E_\pm(\phi+\pi)=-E_\pm(\phi)$.

In particular $0<\alpha_+-\alpha_-<\pi$: *$\alpha_+(\phi)$ and $\alpha_-(\phi)$ are different points of $S$.* By (P2)
(P3) $$
D(\phi):=Q(\alpha_+(\phi))-Q(\alpha_-(\phi))=4\lambda \ell(\phi)h'(\phi).
$$

**Step 3 (critical points).** Let $N(\beta)$ be the normal angle of $K$ at $\rho(\beta)e(\beta)$, an increasing homeomorphism of $\R$ with $N(\beta+\pi)=N(\beta)+\pi$. The tangent at this
point has the direction $e'(N)$, and $X(N)=h(N)e(N)+h'(N)e'(N)$ has the polar angle $\beta$; so
$$
\frac{\rho'(\beta)}{\rho(\beta)}=\tan(\beta-N(\beta))=\frac{h'(N(\beta))}{h(N(\beta))}.
$$
Thus $Q'(\beta)$ and $h'(N(\beta))$ have the same sign, and if they vanish, then $N(\beta)=\beta$. Consequently $\mathrm{Crit}:=\{h'=0\}=\{Q'=0\}$ on $S$, $N$ maps each component of $S\setminus\mathrm{Crit}$ onto
itself, and $h'$ and $Q'$ have the same sign there.

**Step 4 (main step).** *Suppose that $h$ is not constant, that $h'$ has at most two sign changes on $S$, and that $\mathrm{Crit}$ contains no interval. Then $\mathrm{Crit}$ consists of two points of $S$, and $h''\ne0$ at both.*

There are $m<M<m+\pi$ in $\mathrm{Crit}$ with $h'\ge0$ on $[m,M]$ and $h'\le0$ on $[M,m+\pi]$. By Step 3 the same holds for $Q'$, and $Q$ is strictly increasing on $[m,M]$ and strictly decreasing on
$[M,m+\pi]$. So if $Q$ takes the same value at two different points of $S$, then one of them is in $(m,M)$ and the other in $(M,m+\pi)$ modulo $\pi$. Let $\phi\in\mathrm{Crit}$. By (P3) this applies to
$\alpha_-(\phi)$ and $\alpha_+(\phi)$. After adding a multiple of $\pi$ to $\phi$ we have, as $0<\alpha_+-\alpha_-<\pi$, either
$$
\text{(I)}\ \ \alpha_-(\phi)\in(m,M),\ \alpha_+(\phi)\in(M,m+\pi),\qquad\text{or}\qquad\text{(II)}\ \ \alpha_-(\phi)\in(M-\pi,m),\ \alpha_+(\phi)\in(m,M).
$$
As $\alpha_\pm$ are increasing, the $\phi\in\R$ with (I) form an interval, and $D$ is strictly decreasing on it; so this interval contains at most one zero of $D$. In the same way the $\phi$ with (II) form
an interval on which $D$ is strictly increasing. So $\mathrm{Crit}$ has at most two points in $S$, i.e. $\mathrm{Crit}=\{m,M\}$. Hence $Q'>0$ on $(m,M)$ and $Q'<0$ on $(M,m+\pi)$, and
for $\phi\in\mathrm{Crit}$ the derivative $D'(\phi)=Q'(\alpha_+)\alpha_+'-Q'(\alpha_-)\alpha_-'$ is negative in case (I) and positive in case (II). By (P3), $D'(\phi)=4\lambda\ell(\phi)h''(\phi)$ for
$\phi\in\mathrm{Crit}$.

**Step 5 (the action of $SL(2)$).** Suppose that $K$ is not an ellipse; then no $h_{TK}$, $T\in SL(2)$, is constant (here $h_{TK}(\phi)$ means $h_{TK}(e(\phi))$). Let $G$ be the set of
$T\in SL(2)$ for which $h_{TK}'$ has at most two sign changes on $S$, and $\Sigma$ the set of $T$ for which $h_{TK}$ is constant on some interval. As $h_{TK}(\phi)=h_K(T^{t}e(\phi))$ and
$h_K\in C^2(\R^2\setminus\{0\})$, the map $T\mapsto h_{TK}\in C^2(S)$ is continuous. So $G$ is closed, and *every $T\in G\setminus\Sigma$ is an interior point of $G$*: by Step 4, applied to $TK$,
$h_{TK}'$ has exactly two zeros on $S$, both simple, and this persists for all $T'$ near $T$.

(a) *$G\setminus\Sigma\ne\varnothing$.* Let $T=\mathrm{diag}(\mu^{-1/2},\mu^{1/2})$, and let $\psi$ be the polar angle of $(\cos\phi,\mu\sin\phi)$; $\phi\mapsto\psi$ is a diffeomorphism of $S$. With
$X=(x_1,x_2)$, $h_{TK}'(\phi)$ is a positive multiple of $w_\mu(\psi)=x_2(\psi)\cos\psi-\mu^{-2}x_1(\psi)\sin\psi$. As $\mu\to\infty$, $w_\mu\to w=x_2\cos\psi$ in $C^1(S)$. On
$[-\frac\pi2,\frac\pi2]$ the function $x_2$ increases from $-h(\frac\pi2)$ to $h(\frac\pi2)$, and $x_2'=(h+h'')\cos\psi$. So $w$ has exactly two zeros on $S$: $\frac\pi2$, where $w'=-h(\frac\pi2)<0$, and the zero $\psi_1$
of $x_2$, where $w'=(h+h'')\cos^2\psi_1>0$. Both are simple; so for large $\mu$ also $w_\mu$, and hence $h_{TK}'$, has exactly two zeros, both simple.

(b) *$G\ne SL(2)$.* The perimeter $\int_0^{\pi}h_{TK} d\phi$ of $TK$ (up to a factor) is continuous in $T$ and tends to infinity with $\|T\|$; let $T$ be a minimiser and $H=h_{TK}$. For a symmetric matrix $A$ with
trace $0$ put $q(\phi)=\langle Ae(\phi),e(\phi)\rangle$; then $q''=-4q$, and differentiating at $\exp(sA)T$, $s=0$, we get
$0=\int_0^\pi\langle He+H'e',Ae\rangle d\phi=\int_0^\pi(Hq+\frac12H'q') d\phi=3\int_0^\pi Hq d\phi$. So $H$, and therefore $H'$, is orthogonal to $\cos2\phi$ and $\sin2\phi$; $H'$ is also orthogonal to $1$. If $T$ were in $G$,
there would be $m\le M\le m+\pi$ with $H'\ge0$ on $[m,M]$ and $H'\le0$ on $[M,m+\pi]$; but
$\sin(\phi-m)\sin(M-\phi)=\frac12(\cos(2\phi-m-M)-\cos(M-m))$ has the same signs and is orthogonal to $H'$. So $H'=0$, a contradiction.

(c) *Modulo rotations $\Sigma$ is countable.* $G$ and $\Sigma$ are invariant under $T\mapsto UT$, $U\in SO(2)$; so they are described by subsets $G'$, $\Sigma'$ of the set $\mathcal P$ of positive definite
matrices $P=T^{t}T$ of determinant $1$, which is homeomorphic to the plane. If $h_{TK}=r$ on an interval, then $\partial(TK)$ contains an arc of the circle $|x|=r$, i.e. $\partial K$ contains an arc of the ellipse
$\langle Px,x\rangle=r^2$. Different $P\in\mathcal P$ give different ellipses, and two different ellipses with centre $0$ have at most four common points. So the open arcs that belong to different $P\in\Sigma'$ are disjoint, and
$\Sigma'$ is countable.

*End of the proof.* Let $P_0\in G'\setminus\Sigma'$ and $P_1\in\mathcal P\setminus G'$, by (a) and (b). There are uncountably many arcs in $\mathcal P$ from $P_0$ to $P_1$ that are pairwise disjoint except for their end points;
so one of them, $P(s)$, $0\le s\le1$, does not meet $\Sigma'$ for $0<s<1$. Let $s^*$ be the largest number with $P([0,s^*])\subset G'$; it exists, as $G'$ is closed, and $s^*<1$. Then $P(s^*)\in G'\setminus\Sigma'$ is an interior point of
$G'$, which contradicts the choice of $s^*$. So $K$ is an ellipse. []

**Where the hypotheses are used.** $K=-K$: in Step 1; in Step 2(a) and (c); and through the period $\pi$ in Step 4 (on the circle $S$ the function $Q$ has one maximum and one minimum) and in Step 5(b) (four sign
changes on $S$). Without symmetry $Q$ is a function on $\R/2\pi\Z$ with two maxima and two minima for eccentric $T$, and the two ends of the chord at a critical point can lie on two different increasing arcs; then Step 4 breaks
down, and non-elliptic solutions exist (Alfonseca, Nazarov, Ryabogin, Stancu and Yaskin). $\delta<\frac12|K|$, i.e. $\lambda>0$: in Step 2 (division by $\lambda$) and for $\alpha_+\ne\alpha_-$ on $S$; for $\lambda=0$ the two ends are
opposite points and (P3) is empty. $K_\delta=\lambda K$, and not only $K_\delta=L$ for some $L$: in (P3) together with Step 3, i.e. the critical points of $h$ are the zeros of $D$. This cannot be dropped: if
$K=-K$ is strictly convex with $\partial K$ of class $C^1$, then $\partial K$ is an invariant curve of the outer billiard about each $K_\delta$.

## 7. A stronger statement found by the audit (not part of the audited claim; it needs its own check)

> **Theorem 3'.** Let `K = -K` be a convex body in `R^2`, `0 < delta < |K|/2`. If `K_delta = SK` for some `S` in `GL(2)`, then `K` is an ellipse.

*Proof.* Notation of Section 6; replace `SL(2)` by `{|det T| = 1}` (the set `P` of matrices `T^tT` is the same). Write `S = sS_1`, `s > 0`, `|det S_1| = 1`.
*Steps 1-3.* `K_delta = SK` is strictly convex, so `K` is. If `K` has a corner, so has `K_delta`, hence `c` is constant on an interval and Step 2(a) applies. As `t = h_{K_delta}` is `C^1`, the ends `E_+-` and `c = (E_+ +E_-)/2` are `C^1`; so the support functions of `K_delta` and of `K` are `C^2`, with positive radii of curvature by Step 2(c). (P3) becomes `D = 4 l h_{K_delta}'`.
*Step 4.* Let `T` be in `G` and not in `Sigma`. The zeros of `h_{TK_delta}'` on `S` are the zeros of `D` for `TK`; they are of type (I) or (II), so there are exactly two (`K_delta` is not an ellipse); and they are simple if `h_{TK}'` has exactly two zeros. As `TK_delta = s TS_1K`: `TS_1` is in `G` and not in `Sigma`, and `h_{TS_1K}'` has exactly two zeros. Applying the same to `TS_1`: the two zeros of `h_{TS_1^2K}'` are simple, so `TS_1^2` is an interior point of `G`.
*Step 5.* `T -> TS_1^2` induces an isometry `g` of the hyperbolic plane `P`, and `g(G' \ Sigma')` is contained in the interior of `G'`. Let `W` be the complement of `G'` in `P`: open, and bounded, because Step 5(a) is uniform for all rotations of `K` and every `T` is a product rotation, diagonal matrix, rotation. Taking complements, `closure(W)` is contained in `g(W)` united with the countable set `g(Sigma')`. As `g` preserves the area, `g(W) \ closure(W)` is an open set of area 0, i.e. empty; so `closure(g(W))` is contained in `closure(W)`, hence in `g(W)` united with a countable set, and the boundary of `W` is countable. A plane without a countable closed set is connected, and `W` is bounded; so `W` is empty, `G` is everything, and Step 5(b) gives a contradiction. []

(Linear check at the disc: `K_delta = lambda RK` with a rotation `R` would need `|sin(kg)|/(k sin g) = cos g` for an even `k >= 4`, which is impossible. Newton's method for `K_delta = lambda RK`, `R` the rotation by `pi/k0`, `K` with `k0`-fold symmetry, `k0 = 4, 6`, `lambda = 0.85, 0.6, 0.35, 0.12`: 79 of 80 runs converged, all to the disc; `linear_image_test.py`.)

## 8. Literature

**Searches (16:37-17:00 PT).** arXiv API (abstracts): "homothety conjecture", "body/bodies of flotation", "flotation", "floating body" (all of math.MG) and with "homothetic", "ellipse"; "outer billiard(s)" with "ellipse", "rigidity", "invariant curve"; "dual billiard(s)"; "characterization(s) of ellipses"; "equiaffine" with "ellipse". OpenAlex: works citing [MR91] (47), Schuett-Werner 1994 (41), Werner-Ye 2011, Jeronimo-Castro 2015, Kim-Kim 2007. OpenAlex refused the list for [ANRSY26]; Semantic Scholar gives three citing works, all known. About twenty web searches: one density/symmetric bodies, chords tangent to a homothetic copy, invariant curves homothetic to the table, illumination bodies, affine images of floating bodies, extremal positions in `SL(2)`.

**Verdict: Theorem 3 is NEW AS FAR AS WE CAN TELL.** Openness is confirmed by four 2026 texts: [ANRSY26]; the report of the BIRS workshop 26w5574 (April 2026; it describes the symmetric case as known only near the disc); Fish-Ryabogin-Sun-Yaskin, arXiv:2610.10229; and Rodriguez Marcondes-Stancu (Concordia repository, February 2026; the passages on the homothety conjecture were read): "In its larger generality, the conjecture remains open for centrally-symmetric convex bodies."

**Nearest results (checked at the source where stated).**
* Zawalski, arXiv:2507.11850 (introduction read): no result on Question 1 for special classes; Theorem 3 there needs `F_delta(K)` homothetic to `B_delta(K)`.
* Shaw, DOI 10.14288/1.0452427 (abstract): body of buoyancy, near the disc.
* Jeronimo-Castro, Elem. Math. 70 (2015), 95-102 (read): *all* illumination bodies homothetic => ellipse; the introduction lists the property "the midpoint of every chord of `E'` tangent to `E` belongs to `E`" and knows only the homothety conjecture for it.
* D.-S. Kim, Y. H. Kim, Amer. Math. Monthly 114 (2007), 66-70: the title fits, but the theorem is the characterization of centred ellipses and hyperbolas by `curvature = c h^3` (as quoted in Mathematics 7 (2019), 391, Proposition 3; the Monthly paper itself was not accessible). Theorem 3 of the 2019 paper needs all levels.
* Bialy, J. Mod. Dyn. 20 (2024), 51-65: the *whole* exterior foliated by invariant curves of the outer billiard => ellipse. Arnold-Tabachnikov, Arnold Math. J. 7 (2021), 483-491 (Poritsky property): *all* small chord parameters. Bialy-Mironov-Shalom, Exp. Math. 30 (2021), 469-474: explicit tables with invariant curves (used in test (c)). arXiv:2501.12165: Radon curves as tables with an invariant curve of 4-periodic orbits. None treats one invariant curve homothetic to the table.
* Alfonseca-Ryabogin-Stancu-Yaskin, *On Croft, Falconer and Guy questions of uniqueness for bodies of revolution*, Pure Appl. Funct. Anal. 10 (2025), 1133-1159 (introduction read): floating bodies and bodies of centers that are balls; no homothety result. Their survey *On flotation, stability and related questions* (New Probes into Discrete and Convex Geometry, Springer, September 2026) is not freely accessible and was **not read**.
* Jeronimo-Castro, Monatsh. Math. 160 (2010), 73-80, and Guerrero-Zarazua, Jeronimo-Castro, Aequationes Math. 92 (2018), 211-222 (abstracts): other questions.

**Credits that sheet and paper must give.** Dupin and [MR91] (K. Ball independently) for the first step; Green 1953 for the extremal position; the classical sign-change argument (Sturm-Hurwitz); [ANRSY26] for the question, the local theorem and the counterexamples without symmetry; [WY11], [Sta06], [Sta09], [SW94], [FRSY26] for small `D` and for intervals.

## 9. Sheet text

`code_audit_B/n123_plane_text.tex`: seven blocks (literature status; "Our progress" on the first page; last sentence of the restatement; a new item for "Previous results"; new beginning of the section "Our progress" with statement, outline in five steps, what was known, credit, what is open; heading for the old items (1)-(11), which are now special cases; bibliography). Places for the theorems on bodies with rotational symmetry are marked `[REVOLUTION]`, the place for the disclosure sentence `[DISCLOSURE]`. Test build in a copy of the sheet under /tmp: 8 pages, no overfull lines, no undefined references. The status words are written for the time after the blind reconstruction has passed.

## 10. What was not done

The Monthly paper of Kim and Kim (2007) and the two papers of the last item of Section 8 were not accessible in full; the first of these, and the 2026 survey of Alfonseca, Ryabogin, Stancu and Yaskin, should be looked up in a library before a paper is submitted. Theorem 3' has no second reader. The numerical part is evidence only.

## 11. Files in `code_audit_B/`

| File | md5 | Contents |
|---|---|---|
| `n123_plane_text.tex` | 1daadb549ad25ce8a45afaa6cef715ca | text for the sheet N123 |
| `n123_theorem3_proof.tex` | a24481341b87c78849affcd318fb2510 | complete proof, compiles alone (3 pages) |
| `results.txt` | c5f9fd3893e6f540c47049df8d946b1d | outputs of the scripts; odd counts of sign changes at `axis 0.00` come from a grid point that is an exact zero |
| `common.py`, `newton_symmetric.py`, `radon_continuation.py`, `check_step4.py`, `nonsymmetric_test.py`, `tables_test.py`, `linear_image_test.py` | | scripts |

---

Last change: 17:04 PT.
