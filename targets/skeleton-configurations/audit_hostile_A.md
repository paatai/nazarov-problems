Curated by Paata Ivanisvili

# Hostile audit A: `skeleton-configurations` (N068, finite subgraphs of the skeleton)

December 22, 2026, 00:13–00:51 PT. Audited: `constructor_A.md`, md5 `3ee905906b6a3f2d53afc24db78e0235` (200 lines, 21 December, 23:46 PT), and the remarks `constructor_A2.md`, md5 `384f78e64e179172de7b1cad6f87306b`. Own scripts: `code_audit_A/` (floating point, evidence only). Section numbers without a file name refer to `constructor_A.md`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 3 (deterministic construction) | **VALID WITH FIXES**: one definition is wrong as written (F1); with the obvious correction the proof is complete |
| Theorem 1 (positive probability) | **VALID**, given Theorem 3 |
| Corollary 2 (almost surely all Γ, infinitely often) | **VALID** |
| "No restriction, if a finite part is a finite subgraph with its embedding" | **VALID**, a complete answer in this reading |
| "This is the complete answer to the *Precise restatement* of the sheet" | **OUTDATED** (F2): the sheet now reads a finite part as a set of basins; the theorem answers only the weaker version stated there |
| Novelty | new as far as I can tell; two older results must be cited (F5) |

I attacked every point named in the task and in Section 13. Apart from F1 there is no gap. A complete run of the construction on a computer gave the predicted graph (Section 5).

## 2. Which question is answered?

The source does not define "finite part". The answer depends on what is recorded.

| What is recorded | What is known |
|---|---|
| **Bare subgraph:** some maxima and some of the edges between them, with the embedding (the former restatement; now the "weaker version" on the sheet) | Theorem 1: **every** finite plane multigraph occurs. **Complete answer: no restriction** |
| **Induced subgraph:** some maxima and *all* edges between them | not covered. Theorem 1 gives Γ inside a possibly larger induced graph. I know neither a restriction nor a proof |
| **Complete vertices:** for some of the vertices one records that *all* their edges are shown | **There is a restriction:** such a vertex never has degree zero or one (`skeleton-topology-2`, Theorem 2, verified). It is not trivial, since degree one is topologically possible. Which figures occur is open |
| **Patches:** a finite set of basins, marked (the problem on the sheet) | the same theorem gives a restriction (Theorem B of the sheet). Which patches occur is open |

- *No contradiction.* A vertex that has degree zero or one in the subgraph of Theorem 1 has further edges in $K_f$. In the construction this is visible: Lemma 1 first attaches a loop to it.
- *Trivial restriction for complete vertices.* $K_f$ is connected and infinite, so no component of the figure can consist of complete vertices only.
- *This method cannot reach the last two rows.* The disc $D(v^*,2\varrho)$ has no zeros, and all its points flow up to $v^*$. In the original scale its area is $4\pi\varrho^2N$, and a basin has area $\pi$. So at least $4\varrho^2N\asymp\delta^2N$ basins have $v^*$ on their boundary, and the degree of $v^*$ in $K_f$ is at least this large. Vertices with few edges and faces with one zero need a different construction.
- *Which reading should the sheet use?* I agree with the present choice (patches): the survey of 2010 speaks of the topology of the random partition, and Question 12.6 asks for complete skeletons.

## 3. Required fixes

**F1 (Section 4, definition of the cuts).** "Let $C_v$ be the set of $z$ with $\xi\in C_d$" gives half-lines that run to infinity. They may cross other edges and other discs; then $G$ does not contain $|\Gamma|$, and "$T_e$ has positive distance from $C_v$" is false. Replace by
$$C_v=\{z\in D(v,2r):\ \xi\in C_{d_v}\}.$$
Then $C_v\cap N_0\subset D(v,r)$, because $T_e\cap D(v,2r)$ stays within the angle $\pi/(2d_v)$ of the rays and $C_v$ lies on the bisectors. So $C_v\cap N_0$ is closed in $N_0$, $G$ is open, and the proof of Lemma 4(a) is correct as written.

**F2 (status paragraph, Sections 10 and 14).** Say that the theorem answers the version *without marked faces*, not the problem of the sheet. Also outdated there: `skeleton-topology-2` is verified, not "under review".

**F3 (status paragraph).** "One can also ask for any number of zeros in every bounded face" should read "at least $M$ zeros". Exact numbers are not prescribed.

**F4.** State that the subgraph is not claimed to be induced.

**F5 (Section 12, literature).** Add the two items in Section 7 below, and the parallel proof (Section 6).

**F6 (Section 10, marked faces).** The unproved sentence on Newtonian graphs has been downgraded to a heuristic in `constructor_A2.md`; carry this over. The references for that flow are Shub–Tischler–Williams (polynomials) and [JJT] (rational functions), see Section 7 below. The "smallest missing statement" (a loop saddle whose bulb contains exactly one zero) is claimed to be settled by an explicit example in `skeleton-topology-2/audit_hostile_A.md`, §6.3; a second reading of that example is pending.

**F7 (Section 8, order of choices; clarity only).** The discs $O'$ depend only on Γ and are chosen before δ. Afterwards one only shrinks them slightly to get $\mu(\partial O')=0$ and no zeros on $\partial O'$.

## 4. Line-by-line check

| Item | Result |
|---|---|
| Lemma 1 | Correct. The angular isotopy leaves each edge smooth, and straight near $v$. Subgraphs and bounded faces: correct. If the homeomorphism from the tameness theorem reverses the orientation, compose with a reflection |
| Lemma 3 | Recomputed, with $q'=2xy^{(d-2)/d}$, $q''=2y^{(d-2)/d}[(d-1)-(d-2)y]$, the expansion $P_d-\xi_k^2=\frac2d\xi_k^2\xi^{-d}+\dots$ on closed sectors, and the one-sided limits $(s^d-1)^{2/d}e^{\pm2\pi i/d}$ on the cuts. (e) holds also for $d=3$, where the cosine is negative |
| (4.1)–(4.7) | Recomputed. In particular $\theta=(\frac12-\varepsilon)\delta^2m_d$ in $D(v,r)$, $\beta_e\in[\frac38,\frac32]$, and $u_v-u_e=(\frac12-\varepsilon)\delta^2\,\mathrm{Re}(P_d-\xi_k^2)$ |
| Lemma 4 | Correct with F1. $\bar A$ avoids the cuts because $m_d<\mu_d/3$ on $A\cap D(v,r)$, while $m_d>\mu_d/2$ near the cuts |
| Lemma 5 | Signs in Kato's inequality correct. On $A$ the term $2+\Delta u_1$ is cancelled by $E=\Delta p$; outside $A$ the density is at least $2+\Delta u_0\ge1$. $\lvert\nabla p\rvert\le\lVert E\rVert_\infty(\lvert A\rvert/\pi)^{1/2}=O(\delta^{3/2})$. $K_0$ does not depend on δ, so the later choice $K=2K_0$ is not circular |
| Prop. 6, Step 1 | Hessian of $u_v$ at most $-2\varepsilon$; unique maximum at distance $O(\delta^{3/2})$ from $v$; the disc around it is absorbing |
| Step 2 | Contraction, unique saddle near $s_e$, invariant cone: correct |
| Step 3 | (6.5): the bracket $\delta^2q(\rho/\delta)-\rho^2$ is nonnegative and nonincreasing, because $q\ge x^2$ and $q'\le2x$; so the cut-off helps. (6.6): $\partial_n^2u_1\le-1$ on the edge. (6.7): third derivatives are $O(1/\delta)$. So the strip $\lvert n\rvert\le K'\delta^{3/2}$ is invariant, and the branch moves on until it enters the absorbing disc |
| Step 4 | The strips $Q_e$ are disjoint closed discs, also for loops and multiple edges, because $W=\frac\varrho4\sin(\pi/\hat d)$. The map in (iii) preserves the distance to $v^*$, so it works even for a trajectory that spirals. $H$ is the identity away from Γ: orientation, loops, and the position of each component in the faces of the others are preserved |
| Lemma 7 | The kernels $\log\lvert z-a\rvert$ are continuous for $a$ in the closed set $\bar D\setminus A$, which carries both measures; harmonicity gives $C^2$. $N_j$ need not be an integer; it is only a scale |
| Section 8 | Scaling, time reversal and the count of zeros by Rouché's theorem: correct (with F7) |
| Section 9 | Support of the law: correct. $T_w^k=T_{kw}$ exactly, since the shifts are parallel. The covariances of $f$ and $T_{kw}f$ tend to 0 locally uniformly, so $T_w$ is mixing, and Birkhoff's theorem gives infinitely many $k$; the discs $D(kw,R)$ are disjoint. There are countably many classes, so all Γ and $M$ occur simultaneously |

*Saddle connections.* Theorem 3 does not need their absence. It needs that both ascending branches of each chosen saddle end at the chosen maxima, and this is proved for **every** perturbation of size η, not only for generic ones. In Theorem 1 one intersects with the almost sure event without saddle connections.

## 5. Numerical checks

1. `vertex_model_check.py`, $d=2,\dots,12,20,40$. On the cuts $m_d\ge\mu_d$, with equality for $d=3,4$. The set $\{m_d<\mu_d/3\}$ keeps a positive angular distance from the cuts (0.30 of 1.05 for $d=3$; 0.025 of 0.079 for $d=40$). The inequalities for $\partial_\rho u_1$ and $\partial_n^2u_1$ hold in the gluing zone for $d=2,3,4,7,12$ and three values of δ.
2. `end_to_end_check.py`, log in `end_to_end_output.txt`: the whole construction for one graph. Two vertices of degree 3 joined by three edges; in one bounded face a vertex with one loop, in the other a vertex with two loops. $\varepsilon=0.045$, $\delta=0.05$. The measure is replaced by equal zeros, and critical points and trajectories are computed for the resulting polynomial.

| | $N=40\,000$ (249 981 zeros) | $N=20\,000$ (124 975 zeros) |
|---|---|---|
| distance of the 4 maxima from the vertices | $\le0.002$ | $\le0.004$ |
| the 12 ascending branches of the 6 saddles | all end at the right maxima | all end at the right maxima |
| distance of the branches from Γ (nearest zero) | $\le0.0018$ (0.0186) | $\le0.0034$ (0.0189) |
| zeros in the five bounded faces | 3833 to 43 902 | 1917 to 21 953 |

The Hessians agree with the prediction, about $-I$ for degree 3 and 4 and about $(-0.1,-1.9)$ for degree 2. The first full run had unsuitable input: edges bent too sharply and too large a range of $\varphi$, so that $2+\varepsilon\Delta u_0>0$ failed badly. It gave no graph. This condition is now asserted in the script (minimum 0.73), and all later runs succeeded.

## 6. Relation to `skeleton-topology-2`

The same statement is Theorem U in `skeleton-topology-2/audit_hostile_A.md`, §7 (the number of zeros is not stated there, but follows from the proof). It was written on the same evening, as far as I can see independently, and a second reader found no error (`check_additions_B.md`). I read that proof only after my own check of this one. The proofs differ. Theorem U sweeps the zeros out of a neighbourhood of Γ (balayage), and each vertex is a radial maximum in a zero-free disc of fixed size. Here two explicit potentials are glued by a maximum, with a conformal model at the vertices.

*State of the sheet.* At 00:13 PT the statement was on the sheet as Theorem D, and I reported a collision. Since 00:22 PT it is absent, the weaker version is called "not settled", and the audit record of `skeleton-topology-2` refers for it to this target. So the collision is resolved, and Theorem D now has two different proofs.

## 7. Literature and novelty

**To be cited (neither is in this target, on the sheets N064–N069, or in the two papers on the skeleton):**
- **[JJT]** H. Th. Jongen, P. Jonker, F. Twilt, *On the classification of plane graphs representing structurally stable rational Newton flows*, J. Combin. Theory Ser. B 51 (1991), 256–270, Theorems A and B. This is the same question for $\log\lvert h\rvert$, $h$ rational, *without* the term $-\frac12\lvert z\rvert^2$ and with every bounded face the basin of one zero. The graphs that occur are characterised by $n(C)<r(C)<n(C)+l(C)$ for every cycle $C$ (vertices inside, faces inside, vertices on $C$); in particular loops never occur. For polynomials: M. Shub, D. Tischler, R. F. Williams, SIAM J. Math. Anal. 19 (1988), 246–256. For elliptic functions: G. F. Helminck, F. Twilt, Eur. J. Math. 3 (2017), 691–727. These results are also relevant for `skeleton-topology-2` and N069.
- **[AGM]** D. Auroux, D. Gayet, J.-P. Mohsen, *Symplectic hypersurfaces in the complement of an isotropic submanifold*, Math. Ann. 321 (2001), 739–754, Section 3.5, Proposition 2. For a compact isotropic submanifold $L$ of a compact Kähler manifold there are holomorphic sections of high powers of the line bundle, without zeros on $L$, such that $L$ lies in arbitrarily small neighbourhoods of their skeleta. In complex dimension one this covers disjoint closed curves, with the same mechanism (a ridge in a thin zero-free tube). No graphs, no control of vertices, no random functions. (The literature sweep `catalog/recheck/sweep2_C1.md` names the paper as a related tool, but not this statement.)

**Searches** (December 22, 2026, 00:20–00:45 PT): nine web searches and seven abstract searches on arXiv, on the wording of the question, separatrix graphs of random fields, skeleta of $\log\lvert s\rvert$, and Newton flows. No statement on finite configurations of this skeleton was found. The citation index was not available (daily limit); for the 71 works that cite the source I rely on the check of titles recorded in `skeleton-topology-2`. *Verdict:* Theorems 1 and 3 and Corollary 2 are **new as far as I can tell**. Realising a local pattern by a function in the support of a Gaussian law is standard, as Section 12 says.

## 8. Wording that I accept for the sheet

To be used only when the blind reconstruction has also confirmed the theorem. The text of Section 14 must not be used: it claims the answer to the precise restatement, and its proof sketch omits that all degrees must first be made at least two.

**(a) Theorem**, after Theorem C:
```latex
\begin{thmD}[finite subgraphs without marked faces]
Let $\Gamma$ be a finite plane multigraph; loops, multiple edges, isolated vertices and several components are allowed. With positive probability
$\mathcal S$ has a finite subgraph that is the image of $\Gamma$ under an orientation-preserving homeomorphism of $\C$, and for every given $M$ one can
require that each bounded face of this subgraph contains at least $M$ zeros of $f$. Almost surely, for every $\Gamma$ and every $M$ there are infinitely
many pairwise disjoint subgraphs of this kind.
\end{thmD}
So in the weaker version of the question at the end of Section~1 there is no restriction. This does not contradict Theorem~B: a vertex that has degree zero
or one in the subgraph has further edges in $\mathcal S$. The subgraph need not be induced: $\mathcal S$ may have further edges between its vertices.
```

**(b) Proof**, after the proof of Theorem C:
```latex
\emph{Theorem~D.} Add a loop at every vertex of degree at most one; so we may assume that all degrees are at least two. After a homeomorphism the edges are
smooth, straight near their ends and near one inner point $s_e$, and leave each vertex in equally spaced directions. It is enough to find an entire
function $G$ and a large $N$ such that $\frac1N\log|G|-\frac12|z|^2$ has the required maxima, saddles and separatrices in a stable way: then
$G(z/\sqrt N)$ has them for the original potential, and one concludes as for Theorem~C.

Fix a small $\varepsilon>0$ and let $\delta\to0$. On an edge with arc length $t$ ($t=0$ at $s_e$) and normal coordinate $n$ choose a smooth $\varphi(t)$ that
increases from $s_e$ to both ends, with $\varphi=-1+t^2$ near $s_e$ and $\varphi=-\rho^2$ near the ends, $\rho$ being the distance from the end. Let
\[
u_1=\varepsilon\varphi-\bigl(1+\tfrac\varepsilon2\varphi''\bigr)n^2\ \text{ along the edge},\qquad
u_1=\delta^2\Bigl(-\tfrac12|\xi|^2+\bigl(\tfrac12-\varepsilon\bigr)\operatorname{Re}\,(1+\xi^d)^{2/d}\Bigr),\quad \xi=\frac{z-v}\delta,
\]
near a vertex $v$ of degree $d$, where one edge leaves in the direction $\xi>0$. Where the two formulas are joined by a cut-off, they differ by $O(\delta^2)$ together with
their derivatives. So $\Delta u_1=-2+O(\delta)$ at distance $O(\delta)$ from $\Gamma$, and $\Delta u_1=-2$ near the vertices and near the points $s_e$. Let $u_0$ be smooth
with compact support, equal to $\varphi-n^2$ near the edges and to $-|z-v|^2$ near the vertices, and let $\varepsilon|\Delta u_0|\le1$. Put
$u=\max(u_1,\varepsilon u_0-c\delta^2)$ near $\Gamma$ and $u=\varepsilon u_0-c\delta^2$ elsewhere. For small $c$ the set $A=\{u_1>\varepsilon u_0-c\delta^2\}$ is a neighbourhood
of $\Gamma$ of width comparable to $\delta$, and the branch cuts of $(1+\xi^d)^{2/d}$ stay outside $A$. Let $\Delta p=2+\Delta u_1$ in $A$ and $\Delta p=0$ elsewhere; since
$|A|=O(\delta)$, we have $|\nabla p|=O(\delta^{3/2})$; near the vertices and the points $s_e$ the function $p$ is harmonic, so its second derivatives have this size there too. The measure $\frac1{2\pi}\Delta(\frac12|z|^2+u-p)$ is positive and vanishes in $A$. We replace it on a large disc by
many equal point masses outside $A$ and obtain entire functions $G_N$ without zeros in $A$ such that $\frac1N\log|G_N|-\frac12|z|^2\to u_1-p$ in $C^2$ near $\Gamma$.

For $u_1$ the vertices are nondegenerate maxima, the points $s_e$ are nondegenerate saddles, and the edges are their ascending separatrices; the second derivative
across an edge is at most $-1$. So a perturbation with gradient $O(\delta^{3/2})$ moves the separatrices by $O(\delta^{3/2})$ only, which is much less than the width of $A$, and they
still end at the maxima near the ends of the edge. The new graph is the image of $\Gamma$ under a homeomorphism that is the identity outside a small neighbourhood
of $\Gamma$. The number of zeros in each bounded face tends to infinity with $N$.
```

**(c) Other places.** Preamble: `\newtheorem*{thmD}{Theorem~D}`. In the progress paragraph at the top, replace the last sentence by: "In the weaker version of the question, for finite subgraphs without the information which faces are basins, there is no restriction: every finite plane multigraph occurs (Theorem~D)." In *What remains open*, delete the sentence on the weaker version. Under *Credit and novelty*: "Theorem~D is new as far as we can tell (searches of December 2026)." Under *Audit records*, add this target.

**(d) Previous results**, two new items (bibliographic data in Section 7):
```latex
\item \emph{The flow without the quadratic term.} Let $h$ be a generic rational function with $h(\infty)=0$. For the flow of $-\nabla\log|h|$ the boundaries of the
  basins form a connected plane graph; its vertices are the poles of $h$, and its bounded faces are the basins of the finite zeros. Jongen, Jonker and Twilt
  \cite[Theorems~A and~B]{JJT91} determined the graphs that occur: a connected plane multigraph with more than two vertices occurs if and only if every cycle $C$ satisfies
  $n(C)<r(C)<n(C)+l(C)$, where $n(C)$ and $r(C)$ are the numbers of vertices and faces inside $C$, and $l(C)$ is the number of vertices on $C$. In particular, loops never occur.
\item \emph{Skeletons near a given curve.} For high powers of a positive line bundle over a compact K\"ahler manifold, Auroux, Gayet and Mohsen \cite[Proposition~2]{AGM01}
  constructed holomorphic sections whose skeleton comes arbitrarily close to every point of a given compact isotropic submanifold. Graphs and random sections are not considered there.
```

**Not acceptable:** any sentence that Theorem D answers Question 12.5 or the problem of the sheet, unless the words "without marked faces" stand next to it.

## 9. Disclosures

- No `blind_*` file of the target was opened. A blind reconstruction appeared in the folder at 00:40 PT; I saw only its name.
- One web search returned, without being asked for it, a line of a public copy of the project's progress log on another target, and the search summary attributed the statement of Theorem 1 to that log. I did not open it. It is not an independent source.
- [JJT] was read in a scanned text of the published version. Of the papers on polynomials and elliptic functions I read only the abstracts and excerpts.
