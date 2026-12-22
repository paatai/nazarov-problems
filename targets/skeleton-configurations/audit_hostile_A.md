Curated by Paata Ivanisvili

# Hostile audit A: `skeleton-configurations` (N068, finite subgraphs of the skeleton)

Tuesday, December 22, 2026, 00:13–00:50 PT. Audited file: `constructor_A.md`, md5 `3ee905906b6a3f2d53afc24db78e0235` (200 lines, 21 December, 23:46 PT). Not read: `blind_*` files. Own script: `code_audit_A/vertex_model_check.py` (floating point, evidence only).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 3 (deterministic construction) | **VALID WITH FIXES** (one definition, F1; the proof is otherwise complete) |
| Theorem 1 (positive probability) | **VALID** given Theorem 3 |
| Corollary 2 (almost surely all Γ, infinitely often) | **VALID** |
| "Complete answer in the reading *finite part = finite subgraph with its embedding*" | **VALID**: every finite plane multigraph occurs, so in this reading there is no restriction |
| "This is the complete answer to the *Precise restatement* of the sheet" | **OUTDATED** (F2): the restatement was replaced today; the sheet's problem is now the version with marked faces, which this theorem does not touch |
| Novelty | in the project: **not new** (Theorem D of the sheet, found and checked last night); in the literature: **new as far as I can tell**, with one older result that must be cited (F5) |

I tried to break the construction at every point named in the task and in Section 13 of the file. No gap was found.

## 2. Collision (reported to the coordinator at 00:20 PT)

- The sheet N068 (version of 00:13 PT) already contains Theorem 1 and Corollary 2 as **Theorem D**. Source: Theorem U in `targets/skeleton-topology-2/audit_hostile_A.md`, §7, checked line by line in `check_additions_B.md`.
- The "Precise restatement" quoted in Section 10 of the audited file is the former text. The new problem on the sheet asks for *patches* (finite sets of basins with their boundary graph, basins marked). Bare subgraphs are now only the "weaker version".
- The two proofs are different (Section 6). So this target is best used as a **second, independent proof of Theorem D**. The only addition in the statement is "at least $M$ zeros in every bounded face".

## 3. Required fixes

**F1 (definition of the cuts, Section 4).** "$C_v$ be the set of $z$ with $\xi\in C_d$" is a union of *unbounded* half-lines. They leave $D(v,2r)$ and may cross other edges and other discs. Then $G=N_0\setminus\bigcup C_v$ would not contain $|\Gamma|$, "$T_e$ has positive distance from $C_v$" (proof of Lemma 4(a)) would be false, and $(\tau-\theta)^+1_G$ would be discontinuous. Replace by
$$C_v=\{z\in D(v,2r):\xi\in C_{d_v}\}.$$
This is what the proof uses. $N_0\cap C_v$ then lies in $D(v,r)$, because near $v$ the sets $T_e$ stay within the angle $\pi/(2d_v)$ of the rays, and it is relatively closed in $N_0$; so $G$ is open. All later statements hold as written.

**F2 (relation to the sheet).** Status paragraph, Section 10 and Section 14: say that the theorem answers the version *without faces* (Theorem D of the sheet), not the problem of the sheet. The proposed text of Section 14 must not be used; see Section 8 below. In Section 10, "under review" for `skeleton-topology-2` is outdated: verified.

**F3 ("any number of zeros").** The status paragraph says "any number of zeros in every bounded face". Proved is "at least $M$". Exact numbers are not prescribed, and small numbers are impossible with this method.

**F4 (not induced).** Say explicitly that the subgraph is not claimed to be *induced*: $K_f$ may have further edges between the chosen maxima, also further loops at them. (The definition of "finite subgraph" allows this, but a reader may understand "finite part" as all edges between the chosen vertices. For that variant nothing is proved, see Section 5.)

**F5 (literature).** Add: D. Auroux, D. Gayet, J.-P. Mohsen, *Symplectic hypersurfaces in the complement of an isotropic submanifold*, Math. Ann. 321 (2001), 739–754, Section 3.5, Proposition 2: on a compact Kähler manifold, for a compact isotropic submanifold $L$ and large $k$ there are holomorphic sections $s_k$ of $\mathcal L^{\otimes k}$, zero-free on $L$, such that $L$ is contained in arbitrarily small neighbourhoods of the skeleta of $\log|s_k|^2$. In complex dimension one this covers disjoint closed curves, and the mechanism is the same: a ridge along $L$ and a gradient that points inwards on the boundary of a thin zero-free tube. It does not treat graphs, does not control vertices and incidences, and is not about random functions. Add also Theorem U of `skeleton-topology-2`.

**F6 (Section 10, remarks on marked faces).** (1) "Splitting a multiple zero … realises all patches in which every marked face receives flux from the outer boundary" is stated without proof; mark it as unproved. (2) The "smallest missing statement" (a loop saddle whose bulb contains exactly one zero) is claimed to be settled by an explicit example in `skeleton-topology-2/audit_hostile_A.md`, §6.3; a second reading of that example is pending. The remark that symmetric and low-degree searches fail agrees with that text.

**F7 (order of choices, Section 8; clarity only).** The discs $O'$ and the radius $R_1$ depend only on $\Gamma$ and must be chosen before $\delta$; only the condition $\mu(\partial O')=0$ is arranged afterwards, by a small change of the radius.

## 4. Line-by-line check

| Item | Result |
|---|---|
| Lemma 1 | Correct. After the loops all degrees are $\ge2$. The angular isotopy makes each edge smooth up to and including the straight part near $v$. Tameness: Moise, Chapter 10 ("Tame imbedding in R²"); compose with a reflection if the homeomorphism reverses the orientation. Remark on subgraphs and bounded faces: correct |
| Lemma 3(a)–(d) | Recomputed: $q'=2xy^{(d-2)/d}$, $q''=2y^{(d-2)/d}[(d-1)-(d-2)y]$; expansion $P_d-\xi_k^2=\frac2d\xi^{2-d}+\dots$ on each closed sector; for $d=2$ it is the constant 1 |
| Lemma 3(e),(f) | One-sided limits $(s^d-1)^{2/d}e^{\pm2\pi i/d}$: correct, also for $d=3$, where the cosine is negative. Numerically for $d=3,\dots,12,20,40$: minimum of $m_d$ on the cuts exceeds $\mu_d$ or equals it; the set $\{m_d<\mu_d/3\}$ stays away from the cuts (angular gap $0.30$ of $1.05$ for $d=3$, $0.025$ of $0.079$ for $d=40$) and within $|\mathrm{Im}\,\xi_k|\le0.82$ of the rays |
| (4.1)–(4.7) | Recomputed. $\theta=(\frac12-\varepsilon)\delta^2m_d$ in $D(v,r)$; $\beta_e\in[\frac38,\frac32]$; $u_v-u_e=(\frac12-\varepsilon)\delta^2\mathrm{Re}(P_d-\xi_k^2)$ with derivatives $O(\delta^2)$; Laplacian in Fermi coordinates $\varepsilon\varphi''-2b_e+O(\lvert n\rvert)$, exact on straight parts |
| Lemma 4 | (a) with F1: the preimage of $O_d$ is an open set disjoint from $A$, so $\bar A\cap C_v=\emptyset$, and $\bar A$ is a compact subset of $G$. (b) uses $m_d(x)\le0$, evenness in $\eta$, bounded second derivative. (c) correct |
| Lemma 5 | Kato's inequality $\Delta h^+\ge1_{h>0}\Delta h$ with $h=\tau-\theta$: signs correct. $\Delta\Psi\ge1_{\mathbb C\setminus A}(2+\Delta u_0)$, and on $A$ the term $2+\Delta u_1$ is cancelled by $E=\Delta p$. The potential estimate gives $\lvert\nabla p\rvert\le\lVert E\rVert_\infty(\lvert A\rvert/\pi)^{1/2}=O(\delta^{3/2})$, small against the width $\asymp\delta$ of $A$. $K_0$ does not depend on $\delta$, so the choice $K=2K_0$ is not circular |
| Prop. 6, Step 1 | Hessian $\le-2\varepsilon$ ($d=2$: $\mathrm{diag}(-2\varepsilon,-2+2\varepsilon)$); unique maximum at distance $O(\delta^{3/2})$; the disc $D(v^*,\varrho)$ is absorbing |
| Step 2 | $\mathrm{diag}(2\varepsilon,-2-2\varepsilon)+O(\delta^{3/2})$; contraction in a convex set; the cone $\lvert y\rvert\le x$ is invariant; the unstable direction lies in it |
| Step 3 | (6.5): the bracket $\delta^2q(\rho/\delta)-\rho^2$ is nonnegative and nonincreasing because $0\le q'\le2x$, so the cut-off $\chi$ has the right sign. (6.6): $\partial_n^2u_v=-1-(\frac12-\varepsilon)q''\le-1$ on the ray. (6.7): third derivatives are $O(1/\delta)$ only near $v$. Hence the strip $\lvert n\rvert\le K'\delta^{3/2}$ is invariant and $\dot t>0$ up to $\rho=O(\delta^{3/2})$. Checked numerically for $d=2,3,4,7,12$ and $\delta=r/5,r/20,r/100$ |
| Step 4 | (i) displacement with Lipschitz constant $<\frac12$; (ii) the strips $Q_e$ are disjoint closed discs also for loops and multiple edges, since $W=\frac\varrho4\sin(\pi/\hat d)$; Schoenflies in the two halves, identity on $\lvert n\rvert=W$; (iii) works also if a trajectory turned infinitely often, because the radius is preserved. $H$ is the identity off a $C\delta$-neighbourhood of $\Gamma$: so nested components, the position of components in faces and the orientation are preserved |
| Lemma 7 | The kernels $\log\lvert z-a\rvert$ are continuous in $a$ on the closed set $\bar D\setminus A$, which carries both measures; harmonicity gives $C^2$. $N_j=j/m$ need not be an integer: harmless, it is only a scale. $G_j$ is a polynomial times the exponential of a polynomial |
| Section 8 | $NU$-scaling $N u_F(z/\sqrt N)=U_f(z)$ correct; time reversal correct; Rouché on $\partial O'$; $O'=H(O')\subset H(O)$ |
| Section 9, Theorem 1 | Support argument correct. On the almost sure event the constructed curves are edges $e_s$ by definition |
| Corollary 2 | Countably many classes; $\mathcal E$ is open and invariant under unimodular factors; $\mathbb Ef(z)\overline{T_{kw}f(\zeta)}\to0$ locally uniformly, so $T_w$ is mixing for these Gaussian laws; Birkhoff gives infinitely many $k$; the discs $D(kw,R)$ are disjoint for $\lvert w\rvert>2R$ |

*Accidental saddle connections* play no role: Theorem 3 needs only that the two ascending branches of the chosen saddles end at the chosen maxima, and this is proved for every perturbation of size $\eta$, not only generically. On the random side connections are excluded almost surely.

## 5. Which question is answered?

The source (Question 12.5) does not define "finite part".

| Reading | What is known now |
|---|---|
| **(R0)** a finite set of vertices and some of the edges between them, with the embedding | Theorem 1: **every** finite plane multigraph occurs. **No restriction. Complete answer.** Planarity is the only (trivial) condition |
| **(R0′)** all edges between the chosen vertices (induced subgraph) | not covered. Theorem 1 gives $\Gamma$ inside a possibly larger induced graph. I know no restriction and no proof |
| **(R1)** as (R0), but for the vertices of a subset $W$ one records that *all* their edges are shown | restriction: no vertex of $W$ has degree one or zero (`skeleton-topology-2`, Theorem 2, verified). Degree one is topologically possible, so this restriction is not trivial. Trivial restrictions: $K_f$ is connected and infinite, so no component of the figure can consist of vertices of $W$ only |
| **(R2)** patches: finite sets of basins with marked faces (the sheet) | answered *yes* by the same theorem: a configuration with a vertex of degree one never occurs. The complete list is open |

- So Theorem 1 answers the question **completely in the reading (R0)** and only there. It is the case $W=\emptyset$ of (R1).
- The two theorems do not contradict each other, they give opposite answers to two readings. A pendant vertex in Theorem 1 has further edges in $K_f$; in the construction this is explicit, since Lemma 1 first attaches a loop to it.
- The method cannot give (R1) or (R2). A vertex $v^*$ lies in a zero-free region of width $\delta\sqrt N\gg1$; the set of points that flow up to $v^*$ contains a disc of this order, so $v^*$ meets at least $c\,\delta^2N$ basins and its degree in $K_f$ is very large. Vertices with few edges and faces with few zeros need another idea.
- Which reading is the intended one was decided for the sheet in `skeleton-topology-2` (R2). I agree with the reasons given there: the survey speaks of the topology of the random *partition*, and Question 12.6 asks for complete skeletons.

## 6. Comparison with Theorem U (read after my own check)

| | Theorem U | this target |
|---|---|---|
| zero-free neighbourhood | balayage: $\Delta q=-2\kappa$ in the neighbourhood, $q=0$ outside | maximum of two explicit potentials, plus a correction $p=O(\delta^{3/2})$ |
| vertices | radial maximum, fixed disc | conformal model $\mathrm{Re}(1+\xi^d)^{2/d}$ at scale $\delta$ |
| edge | ridge from the Poisson equation in the strip | explicit ridge $\varepsilon\varphi(t)-(1+\frac12\varepsilon\varphi'')n^2$ |
| statement | all Γ, infinitely often | the same, and at least $M$ zeros in each bounded face |

The addition follows also from the proof of Theorem U: every bounded face contains a disc on which $\kappa\ge\frac12$, and the number of zeros there tends to infinity with the scale. So Theorem D may be stated with it.

## 7. Novelty

*Project:* the statement is Theorem U/D; the present proof is an independent second one. *Literature* (own search, 22 December 2026, 00:20–00:35 PT): web searches with the wording of the question, with Morse–Smale graphs of random fields, with topological configurations of nodal sets and with skeleta of $\log|s|$; seven title and abstract searches on the preprint server; Crossref data of the source. No statement on finite configurations of the skeleton was found. The general method (approximate a deterministic pattern with positive probability) is standard for nodal sets, as the file says. The closest older result is the one in F5; it was not mentioned in this target nor on the sheet. *Verdict:* new as far as I can tell, as a theorem on the Gaussian entire function; the idea of forcing a skeleton along a given curve is from 2001. The citation index used by the project was not available (daily limit); the coverage of the 71 citing works rests on the earlier check in `skeleton-topology-2`.

## 8. Wording that I accept for the sheet

No new theorem. In Theorem D and after it:
```latex
\begin{thmD}[the version without faces]
Every finite plane multigraph is, up to an orientation-preserving homeomorphism of $\C$, a finite subgraph of $\mathcal S$ with positive
probability, and almost surely this happens for all of them, infinitely often. One can also require that every bounded face of the subgraph
contains at least $M$ zeros of $f$, for any given $M$.
\end{thmD}
```
and, where the weaker version is discussed: "The subgraph need not be induced: $\mathcal S$ may have further edges between its vertices." In the audit record: "Theorem D has two independent proofs (`targets/skeleton-topology-2`, audit, §7; `targets/skeleton-configurations`)." In the literature section: "For holomorphic sections of high powers of a positive line bundle, Auroux, Gayet and Mohsen \cite{AGM01} (Section 3.5) showed that the skeleton can be forced to contain a given isotropic submanifold in a small neighbourhood; graphs and random sections are not considered." The sentence of the audited file "In this reading the problem is completely solved" is acceptable only together with the words "without faces".
