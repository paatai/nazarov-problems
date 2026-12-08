# N089 = P067-Q14 — maximal number of nodal components of spherical harmonics (locked note)

## 0. Openness (checked 2026-12-08)
STILL OPEN. The openness block `catalog/openness/C2_nodal.md` (P067-Q14, searches of 2026-12-06) is confirmed. New searches
(2026-12-08): arXiv API listings sorted by date for `all:"nodal domains" AND all:sphere`, `all:"nodal set" AND all:"spherical harmonic"`,
`all:Leydold`, `all:Pleijel`, `all:"nodal components"`, `ti:nodal AND ti:"spherical harmonics"` (8 newest each; newest relevant
items are 2026 Pleijel-type papers for other operators, nothing on the maximal component count on S²); one web search
("maximal number of nodal components spherical harmonics ... n^2/4 improvement 2026"): no improvement of the Eremenko–Jakobson–
Nadirashvili bound found.

## 1. Source
F. Nazarov, M. Sodin, *Random complex zeroes and random nodal lines*, Proc. ICM 2010 (Hyderabad), Vol. III, 1450–1484;
arXiv:1003.4237 (v1 PDF; page numbers = printed pages). Local copies: `data/pdf/P067.txt`, `data/src/P067/ICM2010-final.tex`.
- Definition, §5.1 "Length of the nodal set", p. 21: "The basic characteristics of the nodal set of a spherical harmonic $g$ are
  its length $L(g)$ and the number $N(g)$ of connected components (which is one less than the number of nodal domains)."
- Statement, §5.2 "The number of connected components", p. 23:
  > The celebrated Courant nodal domain theorem yields **Theorem 5.6** For every $g\in\mathcal H_n$, $N(g)\le n^2$.
  > For large $n$, this upper bound was improved by Pleijel to $0.69n^2$. Apparently, the sharp asymptotic upper bound is not
  > known yet. Simple examples show that it cannot be less than $(\tfrac12+o(1))n^2$.

## 2. Precise statement
$\mathcal H_n$ = real spherical harmonics of degree $n$ on $\mathbb S^2$ (restrictions of real homogeneous harmonic polynomials of
degree $n$ on $\mathbb R^3$; $\dim\mathcal H_n=2n+1$, $\Delta_{\mathbb S^2}g=-n(n+1)g$). For $g\in\mathcal H_n\setminus\{0\}$:
$Z(g)=g^{-1}(0)$; $N(g)$ = number of connected components of $Z(g)$; $D(g)$ = number of connected components of
$\mathbb S^2\setminus Z(g)$ (nodal domains). $g$ is *nonsingular* if $\nabla g\neq0$ on $Z(g)$ (then $Z(g)$ is a disjoint union of
smooth Jordan curves, "ovals").

**Ambiguity.** The paper's parenthetical "$N=D-1$" holds only for nonsingular $g$. In general $D(g)\ge N(g)+1$ (Alexander duality:
$D=1+b_1(Z)$, and every component of $Z$ contains a cycle since all vertices of the nodal graph have even degree $\ge 4$), with
equality iff $g$ is nonsingular. The "simple examples" (separable harmonics $P_n^m(\cos\theta)\cos m\varphi$, $m\approx n/2$) have
$D\approx n^2/2$ but a *connected* nodal set ($N=1$), so the paper's $\tfrac12$ is a statement about $D-1$, not about components.

**Fixed interpretation (main target, literal definition):**
$$c_N:=\limsup_{n\to\infty}n^{-2}\max_{g\in\mathcal H_n}N(g).$$
Since $N\le D-1$ always and $N=D-1$ for nonsingular $g$, and nonsingular $g$ are dense,
$\max_{g\in\mathcal H_n}N(g)=\max\{D(g)-1:\ g\in\mathcal H_n\ \text{nonsingular}\}$ (max over all $g$ of $N$ is attained by
nonsingular ones: a small perturbation does not decrease $N$; ledger C0).
Companion (not the main target): $c_D:=\limsup n^{-2}\max_{g\in\mathcal H_n}D(g)$.

## 3. Known results (exact constants)
- Courant: $D(g)\le n^2+1$, hence $N(g)\le n^2$ (paper's Thm 5.6). Karpushkin (quoted in EJN, Remark 1.2): $N\le n^2-2n+2$
  ($n$ even), $\le(n-1)^2+3$ ($n$ odd).
- Pleijel (Comm. Pure Appl. Math. 9 (1956)), via Faber–Krahn on $\mathbb S^2$: $D(g)\le(4/j_{0,1}^2+o(1))n^2$,
  $4/j_{0,1}^2=0.69166\ldots$ ($j_{0,1}=2.40483$), uniformly in $g\in\mathcal H_n$ (each nodal domain has
  $\lambda_1=n(n+1)$, so area $\ge(\pi j_{0,1}^2+o(1))/n^2$). Hence $c_N\le c_D\le0.6917$.
  Improvement by a tiny absolute $\delta>0$: Bourgain (IMRN 2015) and Steinerberger (2014) for planar domains, transplanted to
  closed manifolds by Donnelly (Ann. Global Anal. Geom. 46 (2014) 57–61) — per the openness block; not re-verified here.
- Lower bound for components, **$c_N\ge\tfrac14$**: Eremenko–Jakobson–Nadirashvili, *On nodal sets and nodal domains on $S^2$ and
  $\mathbb R^2$*, Ann. Inst. Fourier 57 (2007) 2345–2360, arXiv:math/0611627, §2 "Number of ovals", Theorem 2.1 (verified in the
  TeX source): $\mathrm{ov}(Y_n^{[n/2]}+\epsilon\,Y_n^{n-1}\circ R_n)\sim n^2/4$ ($n$ odd),
  $\mathrm{ov}(Y_n^{n/2}+\epsilon\,Y_n^{n}\circ R_n)\sim n^2/4$ ($n$ even). Exact counts in the proof: $n=2m$: $m(m+1)$ ovals;
  $n=4k+3$: $(k+1)(4k+2)+1$; $n=4k+1$: $\ge4k^2+1$. Mechanism: all crossings of the separable grid of $Y_n^m$ are resolved with the
  same sign (the perturbing harmonic $\propto\sin^n\theta\cos(n\varphi)$ has constant sign at all crossing longitudes), so every
  cell of one sign becomes an oval. EJN: "It seems difficult to determine the largest possible number of components of the nodal
  set of a spherical harmonic of given degree."
- Lower bound for domains, $c_D\ge\tfrac12$: separable $Y_n^m$, $D=2m(n-m+1)$, max $\lfloor (n+1)^2/2\rfloor$-type at
  $m\approx n/2$. Leydold's conjecture: $\max D=\tfrac12(n+1)^2$ ($n$ odd), $\tfrac12n(n+2)$ ($n$ even); verified only for
  $n\le6$ (Leydold 1993/96; Badger–Jeznach, Ann. H. Lebesgue 2026, state it is open for $d\ge7$).
- Random harmonics: $\mathbb EN(f_n)\sim a n^2$ (Nazarov–Sodin), $a\approx0.0589$ numerically — irrelevant for the maximum.
- Real algebraic geometry (Harnack, via $Z(g)\subset\mathbb{RP}^2$ for even $n$): $\le(n-1)(n-2)+2$ components — weaker than Pleijel.

**Summary:** $c_N\in[\tfrac14,\,0.6917-\delta]$, $c_D\in[\tfrac12,\,0.6917-\delta]$ (literature). Conditional improvement
$c_N\ge0.251082$: ledger C3.

## 4. Case split / sub-questions
(A) **Lower bound $c_N>\tfrac14$** (most tractable side).
- (A1) Small perturbations of a separable harmonic $Y_n^m$: count all resolutions of the nodal graph. Expected: at most
  $\max(\#\text{positive cells},\#\text{negative cells})+O(1)\le\lfloor(n+1)^2/4\rfloor+O(1)$, i.e. EJN is optimal in this family.
- (A2) Use the *wasted* parts of the EJN harmonic: for $m=n/2$ the polar caps $\{\sin\theta<\tfrac12\}$ (13.4% of the area) lie in
  the forbidden (evanescent) region of $Y_n^{m}$ and carry no ovals. Two-scale perturbation $Y+\epsilon E+t h$ with $h$ dominating
  in small polar caps; gain is $\Theta(n^2)$ but with a small constant.
- (A3) Singular harmonics whose checkerboard-coloured nodal graph is *unbalanced* (faces of one colour with few corners, e.g.
  triangles): resolving can keep up to $\approx\max(\#\text{faces of one colour})$ faces as ovals, which exceeds $F/2$ when the
  colour classes are unbalanced.
- (A4) Numerical optimization over $\mathcal H_n$ for moderate $n$ (evidence only).
(B) **Upper bound for components below the domain constant.** Any such argument must use nonsingularity (for nonsingular $g$,
$N=D-1$; the domain tree has $D$ vertices and $N$ edges). Looks hard: it amounts to a Pleijel improvement for nonsingular harmonics.
(C) Companion $c_D$ (Leydold): not attacked.

## 5. Forbidden / false routes
- Faber–Krahn/Pleijel-type area counting alone cannot separate $N$ from $D-1$ (equal for nonsingular $g$, which are dense).
- Small perturbations of separable harmonics cannot beat $\tfrac14$: $N(g)\le m(n-m+1)\le\lfloor(n+1)^2/4\rfloor$ for all $g$ in a
  neighbourhood of $Y_n^m$ (ledger C2, Theorem 3). (Coordinator's correction, 2026-12-08 12:34 PT, after the hostile audit: the neighbourhood is
  not quantified and must be at most exponentially small in $n$; the two-scale perturbation of size $n^{-6}$ of Theorem 4 is claimed to beat
  $\tfrac14$, conditional on Lemma T. So this route is closed only for very small perturbations.) Lamé (sphero-conal) separable harmonics: same
  expected (balanced checkerboard), heuristic only.
- Planar heuristic: a *bounded* (non-evanescent) Helmholtz perturbation has zero mean on the crossing lattice of a rectangular grid
  unless the aspect ratio is $\sqrt3$, so it cannot resolve all crossings with one sign; EJN works because the perturbation is
  evanescent in the relevant region. Any construction must use evanescent perturbations or accept sign blocks.
- Random/Gaussian ensembles give $\approx0.06n^2$; not a route to the maximum.

## 6. Claims ledger
Tags below follow ROLES.md; "[proved]" means a full written proof exists, pending audit and blind reconstruction.
- C0 [proved] (`constructor_A.md` §2, Prop. 1) $N$ is lower semicontinuous on $\mathcal H_n\setminus\{0\}$ and
  $\max_{\mathcal H_n}N=\max\{D-1: g\ \text{nonsingular}\}$.
- C1 [proved] (§3, Prop. 2) Resolution formula: for nonsingular $g$ near a singular $Y$ with checkerboard nodal graph,
  $D(g)=c(M_+)+1+\mathrm{cyc}(M_+)=1+f_++\sum_K(|E_K|-2|V_K|+2)$ ($M_+$ = merge graph of the positive faces).
- C2 [proved] (§4, Thm 3) For $1\le m\le n$ there is a neighbourhood $U$ of $Y_n^m$ in $\mathcal H_n$ with $N(g)\le m(n-m+1)$ for
  all $g\in U$ (no $O(1)$ error); hence EJN ($n=2m$, $m(m+1)$ ovals) is exactly optimal near separable harmonics.
- C3 [conditional on Lemma T, `constructor_A.md` §5.4 (2D tube bookkeeping, written in outline only)] (§5, Thm 4)
  $c_N\ge\tfrac14+c_0(\tfrac1{28})=0.251082\ldots$, via $g=Y_n^{n/2}+n^{-6}E+2^{-n}n^{-10}Y_n^{n/28}$, $n\equiv0\pmod{28}$, where
  $c_0(\mu)=\frac{2\mu}\pi\int_{\arcsin\mu}^{\theta_1}\sqrt{1-\mu^2/\sin^2\theta}\,d\theta$, $S(\theta_1)=\log2$, $\theta_1=0.097063$.
  The 1D lemmas (forbidden-zone decay, Prüfer/Sonin–Pólya bounds) and the crossing-resolution lemma are proved there in full.
- C4 [numerical] (§6) Grid counter reproduces EJN for $n=4,6$ and fails for $n\ge8$ (EJN harmonics are nearly singular);
  the 1D inputs of C3 match the proof at $n=2016,8064$. No numerical maximisation of $N$ was feasible.
