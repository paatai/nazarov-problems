Curated by Paata Ivanisvili

# Hostile audit A: `nodal-slit-plane` (N093, part (a), plane cut along a ray)

December 22, 2026, 01:24–01:54 PT. Two versions of `constructor_A.md` were audited completely:

- **current version** ("general version"), md5 `485c925492604885b29550541ce39068` (01:26 PT): law invariant under *one* rotation by an angle $\alpha\notin\pi\mathbb Z$;
- the version named in the task, md5 `6b0a0b489ea9f2f7373f6e1c6aab6cdf` (01:23 PT): isotropic fields, and a Theorem 4 for the symmetries of the square or the triangle under a uniqueness assumption. The current version contains it and needs no uniqueness.

No `blind_*` file was opened. Own scripts: `code_audit_A/` (no proof uses them). Section numbers without a file name refer to the current version.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1, first part: the argument is unbounded along every path to infinity in $\{F\ne0\}$ or $\{F=0\}$ (one rotation symmetry) | **VALID WITH FIXES**: one line is missing in 6.2 (F2) |
| Theorem 1, second part: winding in both directions (with a reflection; so for all isotropic fields) | **VALID**, given the first part |
| Theorem 2 (all rays, half-planes, sectors simultaneously; curves $\zeta$ with a reflection) | **VALID**, given Theorem 1 |
| Corollary 3 (spherical harmonics on the cut sphere) | **VALID** |
| Theorem 4 of the first version | **VALID**, superseded; the hypotheses of the cited uniqueness theorem are satisfied |
| Novelty | main theorems new as far as I can tell; Lemma 4.1 and the order of the lines are **known** (F1) |

I found no gap except the missing line, which I supply in F2. The other fixes concern credit and wording. No statement changes. Before I saw the current version I had found the general statement myself, with another proof of the decisive step 6.3 (Section 5). So this step has two different proofs; Sections 3–6.2 are common to both.

## 2. Required fixes

**F1 (credit for Section 4; Section 9).**
- *Lemma 4.1 is known for smooth fields:* K. S. Alexander, Ann. Probab. 24 (1996), 1653–1674, Lemma 2.6 with Remark 2.10 (read). A stationary random open set $A\subset\mathbb R^2$ whose traces on unit segments have finitely many components on average has no branch nodes; so every component of $\{F>0\}$ has at most two unbounded boundary lines. No finite energy is assumed. The proof of Lemma 4.1 in Section 4 is correct, but it is a second proof.
- *The linear order* (4.2) is the picture of R. M. Burton and M. Keane, *Topological and metric properties of infinite clusters in stationary two-dimensional site percolation*, Israel J. Math. 76 (1991), 299–316: "the lattice is divided into disjoint infinite strips, lying adjacently" (abstract; I had no access to the full text). A later paper quotes their classification by order types, such as "two-sided infinite" (*Corner percolation with preferential directions*, ALEA 22 (2025)). A note of 1997 reports a gap in the topological part of the proof, so for smooth fields Alexander is the safer reference.
- *Section 9 is wrong on one point about Alexander.* His paper does speak of winding: by Lemma 2.5(i) a unique unbounded level line "winds through every region of $\mathbb R^2$". This means that its $M$-neighbourhood has density close to 1 for large $M$. It says nothing about angles. Say so.

**F2 (independence of $R$ in 6.2).** The lifts are fixed as branches of the argument, and $R\to\infty$ is needed if $J$ is infinite. So (6.1), for given branches, must hold for all large $R$ if it holds for one. Section 4.3 gives only the cyclic order, which does not exclude shifts by $2\pi$. The missing line follows from a sharper form of Lemma 5.1, which also has a shorter proof:

> (5.1) *If $\gamma$ starts to the right of $E$, then for every $r>R$ the largest value of $\vartheta$ on $\gamma$ in the row $\{r\}$ exceeds the largest value on $E$ in this row, and the same holds for the smallest values.*

*Proof.* Largest values: otherwise the arc of $E$ up to its rightmost point $p'$ in the row, together with the half-line to the right of $p'$, does not meet $\gamma$, and it encloses the start of $\gamma$ in a region where $r$ is bounded. Smallest values: otherwise the half-line to the left of the leftmost point of $\gamma$ in the row does not meet $E$, so $\gamma$ has a point on the left side of $E$. $\square$
In rows with large $r$ a curve and its tail at $R'>R$ have the same points. So the starting points at $R'$ have the same order as those at $R$.

**F3 (closed sets).** The status lines speak of paths "on which $F$ does not change sign"; the theorems treat $F\ne0$ and $F=0$ only. The claim that Theorem 2 contains the results of Muirhead, Rivera and Vanneuville needs the closed version, because they work with $\{F\ge0\}$. Add: since $0$ is a regular value, $\{F\ge0\}$ can be pushed into $\{F>0\}$ by a continuous map that moves points by at most 1; this changes the argument of a path to infinity by $o(1)$.

**F4 (decay; wording).** For isotropic fields "no atoms" is *equivalent* to $\kappa(x)\to0$, because $\kappa(x)=\int J_0(|x||\omega|)\,d\rho(\omega)$. Write "no assumption on the sign of the covariance or on its rate of decay" (Section 11 and status line), at least where the random plane wave is meant.

**F5 (literature).** Add C. D. Howard and C. M. Newman, Ann. Probab. 29 (2001), 577–623, Section 1.3: for the minimal spanning tree of a planar Poisson process, rotation invariance implies that the directions along the path to infinity accumulate at every point of the circle. This is the principle of 6.3 for a *unique* end. Add J. Chaika and A. Krishnan, Probab. Theory Related Fields 175 (2019), 655–675, Corollary 2.14: disjoint two-sided infinite trajectories of a stationary lattice model have a common asymptotic velocity, and by ergodicity its direction is deterministic. This is close to 5.1 with 6.3, but it gives nothing at speed 0 and does not treat winding. Add T. Garcia-Sanchez, arXiv:2604.04672 (2026), on the possible numbers of one-ended and two-ended trees in stationary planar forests. For the winding of spanning trees cite R. Kenyon, J. Math. Phys. 41 (2000), 1338–1363.

**F6 (for the sheet).** The question is about finite *volume*. For stationary fields this is the same as boundedness: almost surely every unbounded component of $\{F\ne0\}$ has infinite area (Alexander 1996, Proposition 2.7).

**F7 (small).** Section 7: no diagonal argument is needed; every unbounded component of $V\setminus\{|x|\le R\}$ contains one of $V\setminus\{|x|\le R+1\}$. Header: "general version 01:40 PT" is later than the time of the file (01:26 PT).

## 3. Line-by-line check

| Item | Result |
|---|---|
| 3.1, 3.2 | Correct. All events are measurable: a nodal line can be followed from the $k$-th zero of $F$ on a segment of the countable family and depends measurably on $F$ |
| Lemma 3.1 | Correct. The closed curve in the proof crosses $\Gamma$ exactly once, because $V$ and $B$ do not meet $\Gamma$ |
| Lemma 3.2 | Correct. Uses $-F\sim F$ and ergodicity |
| Lemma 4.1, Step 2 | Correct. The radii, the parts of the tails and the paths in $Y$ are disjoint except at the vertices, so $K_{3,3}$ would be planar. Two tails of the same line may lie in different components; this does no harm |
| Step 3 | Correct. $E'$ is finite, because $C_i\setminus T$ is adjacent to finitely many other vertices only; a cycle meets a cut in an even number of edges; so the smallest label in $E'$ is never the largest on a cycle. No finite energy of $F$ is used, only the independence of the labels |
| Step 4 | Correct. $T'$ has no leaves, so the leaves of $\mathfrak F_n$ lie outside $V_n$ |
| 4.2, 4.3 | Correct. Near infinity the sides of $L_j$ are the regions $\Pi_\nu$ (Schoenflies); a tail of $L_i$ lies eventually, hence completely, in one region |
| Lemma 5.1 | Correct, also for infinite limits |
| 6.1, 6.2 | Correct with F2. Reversal of the numbering: $(x_j,y_j)$ becomes $(y_j,x_j+2\pi)$ and $c_\pm$ are exchanged; checked |
| 6.3 | Correct. $O$ permutes $c_+,c_-$, so $O^2$ fixes both. Since $O^2$ has no fixed point on the circle, $c_\pm$ are pairs $\{a,a+\pi\}$ and $\alpha\equiv\pm\frac\pi2$. Then both widths are $\pi$, and the order $A_-\le A_+\le B_+\le B_-$ forces $c_+=c_-$, but $Oc_+\ne c_+$ |
| 6.4, 6.5 | Correct. One nodal line is enough: its lifts bound every other lifted path from both sides |
| 6.3, 6.6 of the first version | Correct. The closure of $\mathcal S$ is countable. Severo, Theorem 1.1 (arXiv:2208.04340v2), needs $\kappa\in C^8$, non-degeneracy of $(F(0),\nabla F(0))$, ergodicity, and a spectral density bounded below near 0; all hold |
| Section 7, rays | Correct. "Simultaneously" is harmless: the exceptional set is that of Theorem 1, and the rest is deterministic |
| Corollary 3 | Correct. For large $n$ the cut is a ray in the disc $\lvert x\rvert\le R+1$. The tip causes no problem: $F(0)\ne0$ almost surely, so the event is stable under small $C^1$ perturbations. The equivalence stated for the uncut sphere is correct |

*Which group is used where.* Translations: every 0–1 law. The rotation: only in 6.3, to move the constant $\Xi$. Reflections: only in 6.5. Sign change: only in Lemma 3.2.

## 4. Attempts to refute

| Example | Result |
|---|---|
| $\cos(\langle x,e\rangle+\phi)$, $e$, $\phi$ random | isotropic, not ergodic: $\Xi$ is random. The proof fails exactly in 6.3 |
| $g(\langle x,e\rangle)$, $e$ fixed | ergodic, invariant only under the rotation by $\pi$: the conclusion is false |
| drainage networks (Klausen–Kravitz 2026, Example 5.2) | ergodic; all paths go up or right; $S^\pm$ are finite. So the rotation symmetry cannot be dropped for general colourings |
| Poisson line process | isotropic, ergodic, and the directions of the lines *are* dense. The lines cross, so (6.2) does not hold. Disjointness is essential |
| spanning trees, also isotropic ones (Section 6) | both signs unbounded, the interface winds in both directions: consistent |
| tails that return to $\lvert x\rvert<R$, tangencies to $S_R$, one line, infinitely many lines on one side only | covered |

## 5. A second proof of the first part of Theorem 1

I wrote this at 01:43–01:45 PT for Theorem 4 of the first version, before I saw the current version (01:46 PT). It replaces 6.3; the rest is unchanged.

Suppose that $S^+$ is finite for all ends, with probability 1. Put $A_j=[x_j,y_j]$. By (6.2) $A_j\supset A_k$ for $j\le k$, and $0\le|A_j|\le2\pi$. Let $P\subset(\mathbb R/2\pi\mathbb Z)^2$ be the set of the points $(x_j,y_j)$ and $(y_j,x_j)$ mod $2\pi$, that is, of the pairs of values of $S^+$ at the two ends of a line. For open $U$ the event $\{P\cap U\neq\varnothing\}$ is translation-invariant. So $\bar P$ is almost surely a deterministic set $\Pi$, and $\Pi+(\alpha,\alpha)=\Pi$. $\bar P$ arises from $P$ by adding the limits for $j\to\pm\infty$; the enlarged family of intervals is still nested. So *two of them with the same length are equal.* (∗)
Let $0<|A_j|<2\pi$. Then $(x_j+\alpha,y_j+\alpha)$ is $(x_k,y_k)$ or $(y_k,x_k)$ mod $2\pi$ for some $k$. In the first case $|A_k|=|A_j|$, so $A_k=A_j$ and $\alpha\in2\pi\mathbb Z$, a contradiction. In the second case $|A_k|=2\pi-|A_j|$. Apply this to $k$: there is $l$ with $(x_k+\alpha,y_k+\alpha)\equiv(y_l,x_l)$ and $|A_l|=|A_j|$. So $A_l=A_j$ and $x_j\equiv y_k+\alpha\equiv x_j+2\alpha$, a contradiction.
If all lengths are $0$ or $2\pi$, then $\Pi$ has at most two points by (∗), but every orbit under $(\alpha,\alpha)$ has at least three. $\square$

Exhaustive check of this combinatorial step for angles in $\frac{2\pi}m\mathbb Z$, $m=12,15,16$, and up to 5 lines: `nested_arcs_check.py`; only $\alpha=\pi$ is possible, as it must be.

## 6. An isotropic example: these arguments cannot settle the whole plane

Section 8 uses the spanning tree of $\mathbb Z^2$, which has only the symmetries of the square. Full isotropy does not help either. Take a Poisson line process. Almost surely all cells are bounded and no three lines meet. Colour the cells black and white like a chessboard, the colour at $0$ by a fair coin. Let $G_b$ be the graph of the black cells, joined if they share a corner, and $G_w$ the same for the white cells. They are planar duals; the edges of both are the crossing points of the lines. Let $T$ be the uniform spanning tree of $G_b$. At the crossing points in $T$ join the two black cells by a small bridge, at the others the two white cells, and round off the corners.

- *Both colours are connected.* $G_b$ and $G_w$ are recurrent: the function $\min(1,(\operatorname{dist}(0,\cdot)/R-1)^+)$ has mean energy $O(1)$, and the averages of these functions over $R=2^k,\dots,2^{2k}$ have energy $O(1/k)$. So $T$ is a tree that spans $G_b$, and its dual is the uniform spanning tree of $G_w$ (Benjamini, Lyons, Peres, Schramm 2001; from memory). The interface is one unbounded line.
- *Symmetries.* The law is invariant under all isometries and under the exchange of the colours.
- *Ergodicity.* The line process is mixing. An invariant function that is odd in the coin would give $(-1)^{N_x}=h\cdot h\circ\tau_x$ with $h=\pm1$, where $N_x$ is the number of lines between $0$ and $x$. Approximate $h$ by a function of the lines that meet a fixed disc: for large $|x|$ the right side hardly depends on the many other lines between $0$ and $x$, but the left side does. So there is none. Given the lines and the coin, $T$ has a trivial tail, and ergodicity follows by approximation with local events.

So stationarity, ergodicity, all isometries, symmetry of the signs and planarity do not exclude unbounded domains of both signs. By the remark in Section 7 the interface winds infinitely often in both directions. In this sense Theorem 1 is the best that the method can give. This example is an addition of mine; if it is used on the sheet, a second reader should check it. (Alexander's Example 1.1, from the minimal spanning tree of a Poisson process, is isotropic too, but not symmetric in the signs.)

## 7. Relation to earlier results; novelty

- *Muirhead–Rivera–Vanneuville 2023* (read): Lemma 4.5 (slabs), Lemma 4.6 (quarter-planes), Proposition 4.8 and Corollary 4.11 (half-planes); in the last two cases only components that meet the boundary; symmetries of the square, $\kappa\to0$. Their Assumption 1.1 implies (R) for these fields: $F\in C^3$ gives six spectral moments, and $\kappa\to0$ excludes atoms. So all of this is contained in Theorem 2 (with F3). Theorem 2 also confirms their belief in Remark 4.7 that a quarter-plane contains no unbounded component of $\{F=0\}$ at all. The quotation on the three-quarter plane is correct (Section 1.5.4 there).
- *Klausen–Kravitz* (arXiv:2602.12261v2, 7 August 2026) and *Timár* (arXiv:2603.13642v2) (read): half-planes, under finiteness or tolerance assumptions. No winding, no slit plane.
- *`nodal-half-plane`:* half-planes for fields with a rotation symmetry are contained in Theorem 2, and for all half-planes at once. The reduced version of that target (no symmetry but finitely many unbounded domains; rates) is not contained and remains a separate result.

*Searches* (22 December 2026, 01:27–01:45 PT): full texts of the papers above, of Alexander 1996 and Severo, parts of Garcia-Sanchez and of Chaika–Krishnan; titles of the works that cite the papers of 1991, 1996, 2009 and 2023 (27, 31, 9 and 34 titles); 12 arXiv queries (winding, asymptotic direction, slit, two-ended, treelike, nodal lines in half-planes); five web searches; three Zenodo queries. Nothing on winding or slit planes for unbounded nodal domains or for infinite clusters of stationary processes. For the random plane wave in the whole plane the question is still open.

*Verdict:* Theorems 1 and 2 and Corollary 3 are **new as far as I can tell**. Known ingredients: at most two boundary lines (Alexander 1996), strips (Burton–Keane 1991), no direction for a unique end (Howard–Newman 2001), common directions of disjoint trajectories (Chaika–Krishnan 2019). New: the comparison of the arguments of disjoint curves, infinitely many ends, winding in both directions, the slit plane.

## 8. Wording that I accept for the sheet

Status word: *partial*. The text of Section 11 is acceptable after F1 and F4. Proposed form:
```latex
\begin{theorem*}[the plane cut along a ray]
Let $F$ be a centred stationary Gaussian field on $\R^2$ whose spectral measure $\rho\ne0$ has no atoms and satisfies $\int|\lambda|^6d\rho<\infty$. Assume that the law
of $F$ is invariant under the rotation by some angle that is not a multiple of $\pi$. This holds for isotropic fields, for instance the random plane wave, and
for fields with the symmetries of the square. Then almost surely, simultaneously for all rays $r\subset\R^2$, all connected components of $\{x\notin r:F(x)\ne0\}$
are bounded; in particular all nodal domains of $F$ in half-planes and in sectors of angle less than $2\pi$ are bounded. If the law of $F$ is also invariant under a
reflection, then almost surely every path to infinity on which $F\ne0$, and every unbounded nodal line, winds around every point infinitely often in both
directions: the upper limit of its argument is $+\infty$ and the lower limit is $-\infty$.
\end{theorem*}
No assumption is made on the sign of the covariance or on its rate of decay. So for these fields the answer to (a) is yes if the plane is cut along a ray. In the
whole plane the question remains open for the random plane wave: an unbounded nodal domain, if there is one, has the winding property of the theorem. The proof uses only
stationarity, ergodicity and symmetry. Such arguments cannot settle the whole plane: the uniform spanning tree of $\Z^2$ and its dual are both infinite.

\emph{Proof in brief.} (1) An unbounded nodal domain has at most two unbounded boundary lines (Alexander \cite[Lemma~2.6 and Remark~2.10]{Ale96}). So the unbounded nodal lines are
ordered like an interval of $\Z$, and their ends have a cyclic order at infinity. (2) If two disjoint curves go to infinity, then for suitable branches of the
argument the upper limits satisfy $S^+(E)\le S^+(E')\le S^+(E)+2\pi$, and the same holds for the lower limits. So $S^+$ is finite for all ends or for none.
(3) Suppose that it is finite. By (1) and (2) the values of $S^+$ form two bounded monotone sequences, whose extreme values or limits give two pairs of directions $c_+$, $c_-$. The
configuration $\{c_+,c_-\}$ is invariant under translations of the field; since the translations are ergodic, it is deterministic. So it is invariant under the given
rotation, and by the order of the ends this is impossible. (4) So $S^+$ and $S^-$ are infinite for all ends, and by (2) for every path to infinity in a nodal domain.
But a path that avoids a ray has a bounded argument. (5) If all arguments tended to $+\infty$, or all to $-\infty$, then with a reflection symmetry two disjoint
invariant events would have the same positive probability, which contradicts ergodicity.

\emph{Credit and novelty.} New as far as we can tell (searches of December 2026). For fields with the symmetries of the square and covariance tending to $0$,
Muirhead, Rivera and Vanneuville \cite[Section~4.2]{MRV23} proved that slabs contain no unbounded nodal line and that no unbounded component in a half-plane or a
quarter-plane meets the boundary. For percolation on $\Z^2$ with finitely many infinite clusters, primal and dual infinite clusters do not coexist in a half-plane
(Klausen and Kravitz \cite{KK26}). That the infinite clusters of stationary planar processes form adjacent strips is due to Burton and Keane \cite{BK91}.
```
Add to the restatement of (a): "(For stationary planar fields an unbounded component has infinite area \cite[Proposition~2.7]{Ale96}, so (a) asks whether $G_0$ is bounded.)" In Section 2 of the sheet, "prove only the versions for half-planes, slabs and quarter-planes" must become more precise: in half-planes and quarter-planes they treat only components that meet the boundary. Corollary 3 in one sentence: "For random spherical harmonics of degree $n$ on the sphere cut along an arc of a great circle, the nodal domain next to the tip of the cut has diameter $O(1/n)$ in probability."

**Not acceptable:** "part (a) is answered for the random plane wave"; "the answer to (a) is yes in the cut plane" without the rotation symmetry, because (a) assumes none; credit for the order of the lines; "no assumption on the decay" for isotropic fields.

## 9. Numerics and disclosures

`slit_arm.py` (random plane wave, 6000 samples, distances up to 80, illustration only): probability that the nodal domain of a point next to the origin reaches distance $R$.

| $R$ | 5 | 10 | 20 | 40 | 80 | slope of $-\log P$ in $\log R$, 10 to 80 |
|---|---|---|---|---|---|---|
| plane | 0.964 | 0.918 | 0.855 | 0.788 | 0.722 | 0.115 |
| slit plane | 0.963 | 0.911 | 0.836 | 0.746 | 0.654 | 0.159 |
| half-plane | 0.841 | 0.727 | 0.584 | 0.453 | 0.352 | 0.349 |

The slopes are close to the exponents of critical percolation, $5/48\approx0.10$, $1/6\approx0.17$ and $1/3$. The decay is slow; this says nothing about infinity.

Not checked against the source: Burton–Keane 1991 (abstract only), Kenyon 2000 (abstract only), Benjamini–Lyons–Peres–Schramm 2001. In the folder of `nodal-half-plane` I read the constructor's file and the audit.
