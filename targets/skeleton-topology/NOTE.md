# NOTE — skeleton-topology (P037-Q6 = N068; twin P067-Q12)

Status line: locked note, first version (note-writer = constructor A); references and ledger updated 02:41 UTC (final for this session).
Nothing below is audited.

## 1. Source (verbatim)
F. Nazarov, M. Sodin, A. Volberg, *Transportation to random zeroes by the gradient flow*, GAFA 17 (2007) 887–935,
arXiv:math/0510654 (v3), §12.4 "The skeleton topology", Question 12.5 (PDF p. 53 of v3 = printed p. 51;
`data/src/P037/section12.tex` lines 84–93):

> By the *skeleton* of the gradient flow we mean the connected planar graph with vertices at local maxima of $U$ and edges
> corresponding to the boundary curves of the basins. The graph may have multiple edges and loops. Our question is
> **Question 12.5** Are there any non-trivial topological restrictions on finite parts of the skeleton that hold almost surely?

Twin: Nazarov–Sodin, ICM 2010 (arXiv:1003.4237) §2.2.3: "We do not know whether there are any non-trivial topological
restrictions on finite parts of the skeleton that hold almost surely."
Openness: `catalog/openness/C1_random_zeros.md` block "P037-Q6 / P067-Q12" — STILL OPEN (no paper addresses realizability).

## 2. Notation and precise statement
$f(z)=\sum_{k\ge0}\xi_k z^k/\sqrt{k!}$ (GEF), $U=\log|f|-\frac12|z|^2$, $X=-\nabla U=z-\overline{f'/f}$, $\operatorname{div}X=2$.
$w=(f'/f)'$; a critical point is a max if $|w|<1$, a saddle if $|w|>1$ (`paper/gef-basins` (2.2)).
Basin $B(a)$ of a zero $a$ = $\{a\}\cup\{z:$ descending curve of $z$ terminates at $a\}$.

**Skeleton $K$.** Vertices = local maxima; one edge per saddle $s$, namely $e_s=\sigma_1(s)\cup\{s\}\cup\sigma_2(s)$ (the two
ascending separatrices), joining the maxima at which $\sigma_1,\sigma_2$ start (a loop if they coincide).
By `paper/gef-basins` Thm A (no saddle connections a.s.) this is well defined a.s.

**Finite part (interpretation fixed here).** For a finite nonempty set $F$ of zeros put
$\Gamma_F=\bigcup_{a\in F}\partial B(a)$ (a finite plane subgraph of $K$), and call the pair $(\Gamma_F,\{B(a):a\in F\})$ the
*patch* of $F$. A *configuration* is a pair $(\Gamma,\Phi)$: $\Gamma$ a finite plane multigraph (loops, multiple edges allowed),
$\Phi$ a nonempty set of bounded faces of $\Gamma$ ("marked faces"), considered up to orientation-preserving homeomorphisms of
$\mathbb C$. The configuration *occurs* in $f$ if it is equivalent to the patch of some finite $F$ (marked faces ↔ basins of $F$).

**Admissible** (= not excluded for trivial reasons; to be justified in constructor_A §1):
(T1) every edge and every vertex of $\Gamma$ lies on the boundary of some marked face;
(T2) every marked face is an open topological disk (equivalently, its boundary is connected).
Each marked face is meant to contain exactly one zero; this is bookkeeping, not a restriction on $(\Gamma,\Phi)$.

**Problem P (precise form).** Determine the set $\mathcal R$ of configurations that occur with positive probability.
Is $\mathcal R$ = {all admissible configurations}? If not, exhibit an admissible configuration that a.s. never occurs.

**Ambiguity note.** "Finite part" could also mean "finite subgraph" (no face data). That version is weaker (every finite
subgraph of an occurring patch occurs) and loses the information "each face is one basin"; we use patches. A third reading
(the restriction of $K$ to a disk) is equivalent for our purposes up to bookkeeping of boundary-crossing edges.

## 3. Known results (verified in the sources)
- NSV (cited by label in `data/src/P037`; printed numbers not re-checked):
  - Theorem "partition" (`th.partition`): a.s. every basin is bounded by finitely many smooth gradient curves and has area
    $\pi$, and the basins cover $\mathbb C$ up to measure zero.
  - `lemma.16` (§7): a.s. all critical points are nondegenerate and discrete.
  - Theorem "long gradient curve" (`th.longcurve`):
    $\mathbb P(\text{a gradient curve joins }\partial Q(0,R)\text{ to }\partial Q(0,2R))\le Ce^{-cR(\log R)^{3/2}}$.
- `paper/gef-basins` (FINAL): Thm A: a.s. no saddle–saddle connections; descending separatrices end at zeros, ascending ones at
  maxima; intensities zeros/saddles/maxima $=\frac1\pi,\frac4{3\pi},\frac1{3\pi}$; $\mathbb E S(a_0)=\frac83$,
  $\mathbb E^0_{\mathcal M}\deg=8$. Thm B: with positive probability a *double edge* (two saddles joining the same two zeros
  = a 2-edge cut of $K$) and a *bridge* (both ascending separatrices of a saddle at one max = a **loop of $K$**) occur
  (computer-assisted, $g_D=(z^2-\frac{41}{20})e^{z^4/5}$, $g_B=ze^z$, $\varepsilon=10^{-7}$).
  Labels in `paper/gef-basins/main.tex` (cited by label, not number):
  - `lem:sectors`(ii): every max has $\deg\ge1$.
  - `lem:bridge`(ii): the max of a bridge has $\deg\ge3$.
  - Remark after `lem:maxmod` (section "Open problems"): $\deg(m)=1\Rightarrow$ the saddle of $m$ is a *loop saddle*
    (both descending separatrices at one zero).
  - `lem:maxmod`: a loop saddle needs a point $z$ on its separatrices with $U(s)-U(z)\le\frac12|z-s|^2$.
  - Open there: "Does $U$ have a loop saddle with positive probability?"
  - `lem:support`: $\mathbb P(\sup_{|z|\le R}|f-g|\le\varepsilon)>0$ for every entire $g$.
- Numerics in `paper/gef-basins`, section "Numerical evidence" [numerical]: 0 loop saddles among 2,506,802 saddles (95% bound $1.2\cdot10^{-6}$);
  0 maxima of degree 1 among 383,906; bridges ≈ 1.95% of saddles; double edges ≈ $8\cdot10^{-7}$ per saddle;
  $\mathbb P(N=n)$, $n=1..6$: .025, .384, .491, .096, .003, $1.7\cdot10^{-5}$.
- `paper/basin-tails` (FINAL): robust "flower" $g=z(z^N-2^{-N})$: with probability $\ge e^{-\frac12N^2\log N-4N^2}$ the basin
  of the origin has $\ge N$ neighbours (so faces of $K$ with $\ge N$ sides occur).
- Abreu (JFAA 2022) densities; Holden–Peres–Zhai (AoP 2021) sphere counts only. No characterisation anywhere.

## 4. Case split
- (S1) Formalisation and the list of trivial constraints (T1)–(T2); proof that faces of $K$ are exactly the basins and that
  $K$ is a.s. locally finite and connected (needed so that patches are finite plane graphs).
- (S2) Soft realisation principle: if an entire $g$ realises $(\Gamma,\Phi)$ *stably* (nondegenerate critical points, no
  saddle connections on the relevant boundaries, all relevant separatrices compact), then $(\Gamma,\Phi)\in\mathcal R$.
- (S3) **Key test case: isthmuses.** An edge of $\Gamma$ with the same marked face on both sides = a loop saddle; a vertex of
  degree 1 inside a marked face is the simplest instance. These are the only candidates for an a.s. restriction suggested by
  the numerics. Decide them.
- (S4) General realisability: construct, for every admissible $(\Gamma,\Phi)$, a stable realisation (local surgery /
  gluing; approximation of model potentials $\Delta U=-2$ by $\log|p|-\frac12|z|^2$, $p$ polynomial).
- (S5) Remaining tests: degree-2 maxima, many loops at one max, faces with $k$ sides for all $k$, nested loops.

## 5. Forbidden / false routes
- Kupka–Smale / Baire genericity says nothing about the Gaussian measure; positivity must come from an explicit
  neighbourhood $\{\sup_{|z|\le R}|f-g|\le\varepsilon\}$ (support lemma) or quasi-invariance + Fubini.
- Euler-type relations and mean degrees (8 and 8/3) are averages, not local restrictions.
- Real-coefficient symmetry may be used to *build* a model $g$, but any feature forced only by symmetry (e.g. saddle
  connections along $\mathbb R$) is not robust; only open conditions survive.
- Do not use "faces of $G$ = maxima" (unproved in gef-basins); "faces of $K$ = basins" must be proved (S1).
- Numerical absence of loop saddles is not evidence of impossibility by itself (they could be rare: low-degree maxima are
  rare, mean degree 8).

## 6. Claims ledger (status after constructor A, see `constructor_A.md` §6; unaudited)
| id | claim | tag |
|---|---|---|
| C1 | a.s. $K$ locally finite connected plane multigraph; $\mathbb C\setminus K=\bigsqcup_a B(a)$ (faces = basins) | [proved, assembled from cited lemmas] (cA §1.1) |
| C1' | loop saddle $\iff$ isthmus of $K$; degree-1 vertex $\iff$ loop saddle with zero-free bulb | [proved] (cA §1.2–1.3) |
| C1'' | a.s. every bridge vertex has degree $\ge4$ or carries an isthmus; so "no isthmus" sharpens `lem:bridge`(ii) to $\deg\ge4$, and a robust degree-3 bridge would give an isthmus | [proved] (cA §1.3 Corollary, with audit fix F3) |
| C2 | patches satisfy (T1),(T2); `lem:bridge`(ii) is a consequence of (T1)–(T2) | [proved] / definitional |
| C3 | soft realisation principle (S2) | [proved modulo routine continuous dependence] (cA §4.1) |
| C4 | loop saddles: reduced to a Neumann "hot-spot" lemma (zero-free case: lemma ⇒ no degree-1 vertices proved modulo routine points (written out in audit_hostile §2.6); converse up to a genericity step and a corner gap); excluded for radially monotone bulbs; never seen numerically | [reduction proved modulo routine points: extension near $a_0$, trapping disc, a Melnikov sign (cA §3.3, §3.5); converse direction also needs a genericity step (audit F9)] / [proved partial] / [numerical]; UNDECIDED |
| C5 | every admissible isthmus-free configuration occurs with positive probability | [conjecture; in tension with the gef-basins open question "is $\deg(m)-M(m)$ a.s. the number of bridges at $m$?". A yes would add the restriction "cut vertices of $K$ only at loops", which excludes e.g. a digon or "theta" blob hanging at a vertex (cA §5 Caveat). Numerically 0 exceptions in 25,734 maxima (gef-basins + `code_A/cut_vertices.py`)]; realised: loop of $K$, double edge, monogons, $\ge N$-gons, vertices of degree $\ge N$ (cA §4.2), all finite patches of the three regular tilings: square, honeycomb, triangular (computer-assisted: ball-arithmetic certificates `code_A/cert_square.py`, `cert_hex.py`, `cert_tri.py 0.1 0.2`; hostile audit VALID, independently re-certified in `code_audit/`) |
| C6 | (R2) a.s. $\deg(m)-M(m)=\#$bridges at $m$ (cut vertices of $K$ only at loops); a yes refutes Conjecture A | [proved: (R2) implies that no degree-3 maximum has two bigon faces] / [numerical: 0 exceptions in 25,734 maxima; 0 thetas among 3018 fresh degree-3 maxima, where independence predicts 4.7, $P\approx0.01$ (`code_A/deg3_faces.py`, `deg3_search.txt`)]; OPEN (cA §5 Caveat) |
| H | convex (more generally Neumann-convex about the critical point) bulbs are impossible | [proved by the hostile auditor, audit_hostile §3; needs audit and blind reconstruction] |
