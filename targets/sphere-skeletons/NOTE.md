# NOTE — sphere-skeletons (problem N069 = P037-Q7 = ATT-nsv-allocation-maxima-graph)

Status line: locked note (note-writer = constructor A), 2026-12-07; §5 last item and §6 updated at the end of the session from
`constructor_A.md`. Nothing below is audited.

## 1. Source (verbatim)
F. Nazarov, M. Sodin, A. Volberg, *Transportation to random zeroes by the gradient flow*, Geom. Funct. Anal. 17 (2007),
no. 3, 887–935, arXiv:math/0510654 (v3), §12.4 "The skeleton topology", Question 12.6 (PDF p. 53 of v3 = printed p. 51;
`data/src/P037/section12.tex`, lines 84–106):

> By the *skeleton* of the gradient flow we mean the connected planar graph with vertices at local maxima of $U$ and edges
> corresponding to the boundary curves of the basins. The graph may have multiple edges and loops. Our question is
> **Question 12.5** Are there any non-trivial topological restrictions on finite parts of the skeleton that hold almost surely?
>
> There is an interesting finite counterpart of this question. Choose $N$ independent points $a_1,\dots,a_N$ uniformly
> distributed on the Riemann sphere $\widehat{\mathbb C}$ and consider the gradient flow of the random spherical potential
> $$V(z)=\sum_i\log|z-a_i|-\frac N2\log(1+|z|^2).$$
> **Question 12.6** Describe all possible skeletons of the gradient flow on $\widehat{\mathbb C}$ of the potential $V$ that are
> realized with positive probability.

Openness: `catalog/openness/C1_random_zeros.md` (block P037-Q7) and `OPEN_STATUS.md` (ATT-nsv-allocation-maxima-graph /
P037-Q7): STILL OPEN; the only later work on this model is Holden–Peres–Zhai (counting maxima, §3 below).

## 2. Notation and precise statement
- $S^2$ = unit sphere in $\mathbb R^3$, identified with $\widehat{\mathbb C}$ by stereographic projection; spherical metric
  $ds=2|dz|/(1+|z|^2)$, area element $dA=4\,dm(z)/(1+|z|^2)^2$, total area $4\pi$. "Uniform" = normalised area $dA/4\pi$.
  Almost surely the $a_i$ are finite and distinct; $p(z)=\prod_i(z-a_i)$.
- Chordal distance $d(z,a)=2|z-a|/\sqrt{(1+|z|^2)(1+|a|^2)}$, so $V=\sum_i\log d(\cdot,a_i)+\mathrm{const}(a)$. Hence $V$ is
  real-analytic on $S^2\setminus\{a_i\}$ (including $z=\infty$), and for every rotation $\rho$ of $S^2$,
  $V_{\rho a}\circ\rho=V_a+\mathrm{const}$.
- $\Delta_{S}V=2\pi\sum_i\delta_{a_i}-\frac N2$ on $S^2$ (flat: $\Delta V=-2N/(1+|z|^2)^2$ off the $a_i$). So off the zeros
  $V$ is strictly superharmonic: every nondegenerate critical point is a local maximum or a saddle.
- Gradient flow: of $-\nabla_SV$ (descending). For any metric conformal to the spherical one the gradient differs by a positive
  factor, so trajectories, basins and the skeleton do not depend on this choice. Basin $B(a_i)$ = $\{a_i\}\cup\{z:$ the descending
  trajectory of $z$ terminates at $a_i\}$.
- A configuration $a=(a_1,\dots,a_N)$ of distinct points is **Morse–Smale (MS)** if all critical points of $V_a$ are
  nondegenerate and no trajectory joins two saddles.
- **Skeleton** (for MS configurations; NSV's definition made precise as in `paper/skeleton-topology`, Def. 1.1): the graph $K$
  embedded in $S^2$ whose vertices are the local maxima of $V$ and which has one edge $e_s=\sigma_1(s)\cup\{s\}\cup\sigma_2(s)$ for
  every saddle $s$ (the two ascending separatrices of $s$ together with $s$), joining the maxima at which $\sigma_1,\sigma_2$ start
  (a loop if they coincide).
- **Skeleton type**: the pair $(S^2,K)$ up to homeomorphisms of $S^2$ (orientation is irrelevant because the law of $a$ is
  invariant under $z\mapsto\bar z$). Face labels are irrelevant by exchangeability. $\mathcal T_N$ = set of types that occur with
  positive probability.

**Fixed interpretation (Problem Q).** Determine $\mathcal T_N$: (a) necessary conditions valid for every MS configuration;
(b) sufficient conditions (constructions); (c) $\mathcal T_N$ exactly for small $N$; (d) numerics.

**Ambiguities and how they are fixed.**
1. The skeleton is only defined when the flow is MS; we prove that MS holds almost surely or isolate exactly what is missing
   (§4 (S0)). The definition of $\mathcal T_N$ ("occurs with positive probability", i.e. $\mathbb P(a\text{ MS and type}(a)=T)>0$)
   is meaningful independently of (S0).
2. "Skeleton" could carry the face data (which face contains which $a_i$); for the sphere every face is a basin and contains
   exactly one point $a_i$, so the face data are just a labelling and add nothing up to exchangeability.
3. "Describe" is not a yes/no question. The target is a characterisation; partial targets are (a)–(d).

## 3. Known results (verified in the sources)
- [NSV07, Thm 1.2] (planar GEF): basins are a.s. bounded by finitely many smooth gradient curves and have area $\pi$.
- Holden–Peres–Zhai, *Gravitational allocation for uniform points on the sphere*, Ann. Probab. 49 (2021), arXiv:1704.08238
  (v2 checked in /tmp): potential $U(x)=\sum_{z\in L}\log|x-z|$ (Euclidean distance in $\mathbb R^3$) on the sphere of area $n$,
  which equals $V$ up to an additive constant and a dilation. **Prop. 1** (deterministic, for any $n$ *distinct* points): every
  basin has area $1$ (i.e. $4\pi/N$ on the unit sphere). **Thm 4**: $n/(C\log n)\le\mathbb E[\#\text{local maxima}]\le Cn/\log n$;
  they say it "addresses a question of Nazarov, Sodin, and Volberg [NSV07, Question 12.6]". No statement on the topology of the
  skeleton; their open problems (§9) do not mention it.
- Project papers (audited, planar GEF): `paper/gef-basins` [Iva1] (a.s. no saddle connections via Melnikov + Walsh +
  quasi-invariance; loops of $K$ and double edges of the dual graph occur with positive probability; loop saddles open, its
  Question 12.1; deficit question 12.4); `paper/skeleton-topology` [Iva3] (structure theorem: $K$ connected, faces = basins,
  isthmus ⇔ loop saddle, degree one ⇒ zero-free bulb, loop vertex has degree ≥ 4 or an isthmus; soft realisation; wheels,
  monogons, tilings; hot-spot reduction; Question 12.5 open; §10(5) says its methods do not address the sphere).
- Khavinson–Neumann, *On the number of zeros of certain rational harmonic functions*, Proc. Amer. Math. Soc. 134 (2006),
  1077–1085: for rational $r$ of degree $n\ge2$, $r(z)-\bar z$ has at most $5n-5$ zeros; the proof bounds the zeros with
  $|r'|<1$ (attracting fixed points of $z\mapsto\overline{r(z)}$) by $2n-2$ via Fatou's theorem. (To be re-proved in
  `constructor_A.md` in the form needed; not taken on trust.)
- Fatou: the immediate basin of an attracting fixed point of a rational map of degree $\ge2$ contains a critical point
  (Milnor, *Dynamics in one complex variable*, 3rd ed., Thm 8.6).

## 4. Case split / sub-questions
- (S0) Almost sure MS: (i) nondegeneracy of critical points (parametric transversality + Sard); (ii) no saddle connections
  (finite-dimensional family: the GEF route via Walsh's theorem is not available; real-analytic splitting function).
- (S1) Structure theorem on $S^2$ (transfer of [Iva3, Thm 1.4] with the changes forced by finiteness): $K$ connected, faces =
  the $N$ basins (open disks), Euler relation $\#\text{saddles}=N+\#\max-2$, isthmus ⇔ loop saddle, degree-one vertex ⇒ zero-free
  bulb, loop vertex degree constraints.
- (S2) Realisation principle: the type is locally constant on the open MS set; so $T\in\mathcal T_N$ iff some MS configuration
  has type $T$.
- (S3) Bounds on the number $M$ of vertices: critical points are the fixed points of the anti-holomorphic map
  $z\mapsto\overline{R(z)}$, $R=p'/(Np-zp')$; maxima are the attracting ones; Khavinson–Neumann ⇒ $M\le2N-4$ ($N\ge3$).
- (S4) Small $N$: $N=1,2$ (unique types); $N=3$ (reduce to finitely many candidate types; decide them); $N=4$.
- (S5) Constructions: symmetric configurations (regular polygons on circles, Platonic solids, pyramids), clusters.
- (S6) The two phenomena that are open in the plane — loop saddles (isthmuses) and degree-two maxima — for finite $N$.
- (S7) Numerics $N\le7$: classify skeleton types of random configurations; frequencies; search for (S6).

Tractable: (S0)(i), (S1), (S2), (S3), (S4) for $N\le2$, the realisation half of $N=3$, (S5) for symmetric families.
Hard: (S0)(ii) (codimension-one phenomenon in a finite-parameter family), exclusion or realisation in (S6), full $N=3$.

## 5. Forbidden / false routes
- The planar bound "a loop vertex has degree ≥ 3" ([Iva1, Lemma bridge(ii)]) and Thm 1.4(d)'s proof use that $K$ is infinite;
  on $S^2$ the case $N=2$ (one vertex, one loop) is a counterexample to the first. Every planar argument using unboundedness of
  $K$ or of the outer face must be redone.
- "The GEF approximates every entire function with positive probability" has no analogue: the family has $2N-3$ real
  parameters modulo rotations, so realisability is a genuinely constrained problem; the type is not determined by local
  surgery alone (adding or splitting a point changes the background $-\frac N2\log(1+|z|^2)$ globally).
- Kupka–Smale / Baire genericity does not give measure statements; Euler-type and mean identities (HPZ, Abreu) are averages.
- A symmetric configuration realises a type with positive probability only after MS is verified (symmetry can force saddle
  connections, e.g. along an invariant great circle).
- First-order Melnikov conditions alone cannot exclude persistent saddle connections in a finite family (finitely many
  conditions); do not claim (S0)(ii) from them.

- (added after the numerics) The planar-style candidate "$\mathcal T_N$ = connected plane multigraphs with $N$ faces, minimum degree
  $\ge3$ and no isthmus" is too weak on the sphere: for $N=4$ it allows 10 maps, of which only 6 occur in $3\cdot10^4$ samples; the
  missing ones all have a doubled edge in the dual zero graph. Do not use it as the target statement.

## 6. Claims ledger (final tags of this session; proofs in `constructor_A.md`, none audited yet)
| id | claim | tag |
|---|---|---|
| L0a | a.s. all critical points of $V$ are nondegenerate (Prop 2) | [proved] |
| L0b | a.s. no saddle–saddle connection | [conditional on Lemma P: no saddle connection persists on an open set] |
| L1 | MS ⇒ $K$ connected, faces = the $N$ basins (open discs, area $4\pi/N$), $\#\text{saddles}=N+M-2$ (Thm 1) | [proved] |
| L2 | MS ⇒ isthmus ⇔ loop saddle; 2-edge cut ⇔ double edge of $G$; degree-1 vertex ⇒ zero-free bulb of area $2\theta/N$ | [proved] |
| L3 | MS ⇒ a loop vertex of degree 2 forces $N=2$; a loop vertex of degree 3 is incident to an isthmus | [proved] |
| L4 | realisation principle: $T\in\mathcal T_N$ iff $T$ is the type of some MS configuration (Prop 3) | [proved] |
| L5 | critical points = fixed points of $z\mapsto\overline{R(z)}$, $R=p'/(Np-zp')$; maxima ⇔ $\lvert R'\rvert<1$; $M\le2N-4$ ($N\ge3$), sharp for $N=3,4,6,12$ (Thm 4, Lemma 3.3) | [proved] |
| L6 | $\mathcal T_1=\{$one vertex, no edge$\}$, $\mathcal T_2=\{$one vertex with one loop$\}$ | [proved] |
| L7 | $N=3$: figure-eight, theta $\in\mathcal T_3\subset\{$figure-eight, theta, digon-with-loop, dumbbell, two lollipops$\}$ | [proved] |
| L7' | $\mathcal T_3=\{$figure-eight, theta$\}$ | [conditional on Conjecture C for $N=3$ (no loop at a maximum when $M=2$)]; [numerical] |
| L8 | $D_N$ ($N\ge3$), petals and nested chains ($N\ge3$), $K_4$, cube, dodecahedron skeletons occur | [proved] |
| L8' | $N=4$: theta-with-loop and dual of diamond occur; wheels; cube/dodecahedron zeros give octahedron/icosahedron | [numerical] |
| L9 | Conjecture C: the zero graph $G$ is simple ($K$ 3-edge-connected); $\mathcal T_N=\{G^*: G$ connected simple plane map on $N$ vertices$\}$ | [conjecture] |
| L10 | $\approx1.04\cdot10^5$ samples, $N=3..8$: no non-simple $G$, no loop saddle, no degree-2 maximum; type lists = prediction for $N=3,4$; $N=5$: 14 of 25 predicted, none outside | [numerical] |
| L11 | a.s. MS via first-order Melnikov conditions | [failed] |

## Fixes after the hostile audit and the blind reconstruction (2026-12-07 11:07 PT)
- Lemma 3.2: "a local maximum iff |R′(z₀)| < 1" holds for NONDEGENERATE critical points only (degenerate maximum at a = {±1/√3, ±i}, z = 0).
- F1, F2 (Theorem 1(e)): wording; add that distinct separatrices reach a zero from distinct directions. F3 (Lemma P): index the covering
  sentence by the saddle connection. F4 (Theorem 5(iii), petals): Lemmas 3.1–3.2 hold with a zero at ∞; petals: prove the loops are not
  nested. F6 cosmetic.
- Literature: Theorem 4 partly known (Kidambi–Newton 2000: (N−1)² + 1 critical points, = 5N − 10 for N = 3, 4); Theorem 1(c) = HPZ Prop. 1;
  Proposition 2 = Sun 2013, Thm 1.4.

