Curated by Paata Ivanisvili

# Hostile audit A — target `skeleton-topology-2` (problem N068)

FINAL version, Tuesday 22 December 2026, 00:01 PT.
Object: `constructor_A.md`, md5 2edb8324ee63c6ec35be81d88c0f107d, and `constructor_A2.md`, md5 4e0a785bd746db824cff2a4cd15385fc. No `blind_reconstruction_*` and no `code_blind_*` was read. Code of this audit: `code_audit_A/` (own programs, nothing taken from the earlier Monte Carlo study).

## 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| **Theorem 1** (one sink at a prime end, simply connected, finite area ⇒ no critical point) | **VALID** | new as far as I can tell |
| **Theorem 1′** (classical form) | **VALID** | – |
| **Theorem 2** (a.s. every vertex has degree ≥ 2; no zero-free bulb) | **VALID** | new as far as I can tell |
| **Theorem 3** (isthmuses occur; bulbs with exactly n zeros for n ≥ n_0) | **VALID** | new as far as I can tell |
| **Theorem 4** (degree exactly two occurs) | **VALID** | the statement and the mechanism were already in the project's files; the first complete analytic proof is new (F2) |
| "Question 12.5: yes" | **VALID WITH FIXES** (F1: the reading must be stated) | see §3 |
| refutation of the second half of Conjecture 1.10 of `paper/skeleton-topology` | **VALID** | – |
| `constructor_A2.md` | correct up to two small points (§8); its sentence "this reading stays open" can be replaced if §7 passes a check | – |

There is no gap in a proof. The errors are one false side remark (F3), one formula in the proposed sheet text (F4), and wording. Theorems 3 and 4, which had no other check so far, were re-derived line by line and also confirmed on explicit examples by independent programs (§6).

Additions of this audit, all of them **not yet checked by anybody else**: a sum-of-squares form of Theorem 1 (§5.1); a necessary condition on the zeros in a bulb (§5.3); bulbs with exactly 1, 2 and 4 zeros, so that Theorem 2(a) is sharp (§6.3); and **the answer in the unmarked reading: there is no restriction at all** (§7).

## 2. Required fixes (all minor, fully specified)

**F1 (reading of the question).** The answer "yes" holds for finite parts that show their faces (patches), equivalently for vertex degrees. The sheet's own "Precise restatement" uses bare finite subgraphs; for those Theorem 2 excludes nothing. The sheet must fix the reading before the word "solved" is used. Ruling and wording: §3 and §4.

**F2 (credit for Theorem 4).** The project already had explicit maxima of degree two between two saddles: `targets/gef-basins/killer.md` §1.2 (g_δ(z) = (z²+1)exp(−(½+δ)z²+z⁴), with a proof sketch and numerics), `targets/gef-basins/computation.md` §6.4 (numerics), and the certified double edge of g_D(z) = (z²−41/20)e^{z⁴/5} in `paper/gef-basins`, Theorem B(i). Say so. The sentence "We do not know a robust example" in `paper/skeleton-topology` was therefore inaccurate already when it was written. (Theorem 4 even follows from Theorem B(i) of `paper/gef-basins` and Theorem 2(b): §5.4.)

**F3 (false side remark, §9 item 1).** "|T|/2S can be arbitrarily close to 1 (φ_n equal for odd n ≤ N, 0 otherwise)": for this choice T = 0, because φ_{m+1}φ̄_m = 0 for every m. Correct example: φ_n = 1 for **all** n ≤ N, where T = N²−1, S = N(N+1)/2 and |T|/2S = 1−1/N. (Also: |T|/2S → 1 at the boundary of every smooth domain.) Not used in any proof.

**F4 (proposed sheet text, §13).** "the polynomial (z−1)∏(z−β_j)(1−β̄_jz), for which the circle |z| = 1 is invariant under the flow" is false for U = log|P|−½|z|². It must read: the polynomial g(w) = P(w/R), R² = n+½, for which the circle |w| = R is invariant. Also "approximates every entire function" → "approximates every entire function uniformly on compact sets".

**F5 (Lemma 5, one word).** h_f must be zero-free on D(a,3δ), not only on D̄(a,2δ), because D(a_f,2δ) is not contained in D̄(a,2δ). True for the δ chosen there.

**F6 (the "natural conjecture").** "Natural conjecture: exactly those without a vertex of degree one" (§10) is a guess; on the sheet it should appear as a question. The obvious candidate for a second restriction, a larger lower bound for the number of zeros in a bulb, is ruled out: exactly one zero is possible (§6.3). (My interim message of 23:20 PT said that a search had found no bulb with exactly one zero; that search was too coarse, and the remark is withdrawn.)

**F7 (attributions, wording).** (A2) is not only absent as a theorem from [NSV]: §12.3 there asserts it in passing ("since almost surely each saddle point is connected with two sinks") without proof. In §11 of the report, "the leading term of the mean first passage time has no interior critical point" should read "the leading non-constant term" (the leading term is the constant log(1/ε)). Add to the literature list the items marked * in §9.

## 3. Which reading of Question 12.5 is the faithful one?

**The texts.**
- [NSV], §12.4: "By the *skeleton* of the gradient flow we mean the connected planar graph with vertices at local maxima of U and edges corresponding to the boundary curves of the basins. The graph may have multiple edges and loops. Our question is **Question 12.5** *Are there any non-trivial topological restrictions on finite parts of the skeleton that hold almost surely?* There is an interesting finite counterpart of this question." The counterpart is **Question 12.6**: "Describe all possible skeletons of the gradient flow on Ĉ of the potential V that are realized with positive probability." (Versions 2 and 3 agree; version 1 has no such section.)
- Survey [NS10], §2.2.3: "The next question concerns the topology of our random partition of the plane. By the skeleton …. We do not know whether there are any non-trivial topological restrictions on finite parts of the skeleton that hold almost surely."

"Finite part", "topological restriction" and "non-trivial" are not defined in either text.

**Ruling.** The words alone allow both readings. The context favours the reading with faces:
1. the survey says that the question is about "the topology of our random *partition*"; a finite part of a partition is a finite set of cells with their boundaries;
2. the finite counterpart asks for *complete* skeletons, where the degree of every vertex and all faces are known; statements on degrees and faces are exactly the restrictions one can meet there, and Question 12.5 is the local version;
3. a restriction on bare subgraphs can only be of the form "this graph never appears"; it cannot even express a statement on degrees or on faces.
4. the other natural readings of "finite part" (what one sees of 𝒮 in a bounded window; the neighbourhood of a vertex; a finite set of cells) all show the degree of an interior vertex. Only the bare-subgraph reading forgets it.

So **patches with marked faces (the reading of `paper/skeleton-topology`) are the faithful formalisation**, and the "Precise restatement" of the sheet, which is the project's own text and not the source's, is too weak and should be replaced. The unmarked version is a natural second question and should be recorded next to it.

**What is answered.**

| Reading | Status after this target |
|---|---|
| Degrees of vertices ("every vertex of the skeleton has degree at least two") | **answered: yes, there is a restriction** (Theorem 2(b)) |
| Patches (finite sets of basins, faces marked, admissible = (T1), (T2)) | **answered: yes.** *Every admissible configuration whose graph has a vertex of degree one is excluded almost surely.* Proof: by (T1) the only face at such a vertex v is marked, so v is interior, and deg_K(v) = 1 by Lemma 4.1 of the earlier paper. Example: a loop with a pendant edge inside, inner face marked. Isthmuses and degree two are **not** excluded (Theorems 3, 4). The full list stays open. |
| Unmarked finite subgraphs (the sheet's present restatement) | Theorem 2 excludes nothing. §7 below shows that **nothing is excluded: every finite plane multigraph occurs.** Until §7 has an independent check, write "open". |

The restriction is non-trivial in the marked reading: the excluded configurations satisfy (T1), (T2); the analogous statement fails for two sinks (§8 of the report), for a domain with one hole (my control in §6.1 finds an interior critical point with one sink), for general positive densities (`constructor_A2.md`), and on the sphere (for one point a the potential log|x−a| has a maximum at the antipode and no saddle).

## 4. Status word and wording for the sheet

**Status word: SOLVED (answer: yes), with the reading in the same line**; "complete description of the possible finite parts: open". Use "verified" only when the blind reconstruction is finished as well.

Header lines:
```latex
\textbf{Literature status:} not answered in the literature (searches up to 21 December 2026; see Section~\ref{sec:prev}).\\
\textbf{Our progress:} [verified (passed hostile audit and blind reconstruction)]; \textbf{Question~12.5 is answered: yes}, when a
finite part is a finite set of basins together with the graph formed by their boundaries (Section~1): almost surely every vertex of the
skeleton has degree at least two. Isthmuses and vertices of degree exactly two do occur. Open: the complete list of finite parts.
```

Replacement for "Precise restatement" (from "A \emph{finite part} of …" to the end of the subsection):
```latex
The source does not say what a finite part is, nor which restrictions count as trivial. The survey \cite{NS10} introduces the question as
one on ``the topology of our random partition of the plane'', and its finite counterpart, Question~12.6 of \cite{NSV07}, asks for all
complete skeletons that occur on the sphere. We therefore read a finite part as a \emph{patch}: for a finite set $F$ of zeros, the plane
graph formed by the boundaries of their basins, with the local maxima on it as vertices and the basins of the zeros in $F$ as marked faces, up
to orientation-preserving homeomorphisms of $\C$. A configuration is \emph{admissible} if every edge and every vertex lies on the boundary
of a marked face and every marked face is simply connected; almost surely every patch is admissible, so these are the trivial restrictions.
\begin{problem*}
Is some admissible configuration almost surely not a patch of $\mathcal S$? Describe the configurations that occur with positive
probability.
\end{problem*}
\noindent A weaker version forgets the faces: which finite plane multigraphs are, up to homeomorphism, finite subgraphs of $\mathcal S$ with
positive probability?
```

Answer (replaces the opening "Answer (partial): Question~12.5 remains open …"):
```latex
\textbf{Answer to Question~12.5: yes.} Almost surely every vertex of $\mathcal S$ has degree at least two; equivalently, the bulb of every
loop saddle contains a zero of $f$. Hence every admissible configuration whose graph has a vertex of degree one is excluded almost surely, for
example a loop with a pendant edge inside whose inner face is marked. On the other hand, with positive probability, hence almost surely
infinitely often, $\mathcal S$ has isthmuses and vertices of degree exactly two; so exactly the degrees $d\ge2$ occur, and the absence of cut
edges is not a restriction. The restriction concerns finite parts whose faces are known: a vertex of degree one of a finite subgraph may have
further edges in $\mathcal S$, so nothing is excluded in the version for unmarked subgraphs, [which stays open.]
[If Section 7 of the audit is confirmed: and there every finite plane multigraph occurs with positive probability.]

\emph{Proof in brief.} In a zero-free bulb $\Omega$ the potential solves $\Delta U=-2$ with zero normal derivative and a point sink at one
boundary point. Let $D=\Phi(\mathbb D)$ be simply connected of finite area, $\Phi(\zeta)=z_0+\sum_{n\ge1}\varphi_n\zeta^n$, with the sink at
the prime end $\Phi(s_0)$. The solution $V$ satisfies
\[
2\,\partial_zV(z_0)\,\Phi'(0)=\sum_{n\ge1}(2n+1)\varphi_{n+1}\overline{\varphi_n}-2\overline{s_0}\sum_{n\ge1}n|\varphi_n|^2 ,
\]
and the Cauchy--Schwarz inequality with the parallelogram identity shows that the right-hand side never vanishes. So $U$ has no critical
point in $\Omega$, although an ascending separatrix of the loop saddle must come from a local maximum in $\Omega$. A vertex of degree one
would lie in a zero-free bulb. An isthmus is realised by $g(w)=P(w/R)$, $P(z)=(z-1)\prod_{j=1}^n(z-\beta_j)(1-\bar\beta_jz)$, $R^2=n+\frac12$,
for which the circle $|w|=R$ is invariant under the flow, with $n$ large and suitably distributed $\beta_j\in\mathbb D$; a vertex of degree
two by $(2-z^2)\exp(\delta z^2/2+3z^4/16)$ with small $\delta>0$. Both configurations are stable under small perturbations, and the Gaussian
entire function approximates every entire function uniformly on compact sets with positive probability.

\emph{Credit.} The configuration for degree two is that of the double edge in \cite{Iva1}, two saddles with a maximum between them.

\emph{Still open:} a complete description of the configurations that occur; in particular, whether every admissible
configuration without a vertex of degree one occurs.
```
In the itemised list, (iv) becomes unconditional (the hot-spot property holds for every pair in the class), and the paragraph "Still open" and the sentence on Conjecture 1.10 must be deleted or replaced by the text above.

**One dependent sheet:** N065 says that the question "whether loop saddles … occur with positive probability" remains open: now answered yes (Theorem 3), which gives a second reason for E N_z < 8/3.

## 5. Line-by-line audit

### 5.1. Theorem 1
- *(3.1), existence, uniqueness, regularity.* Checked: normal derivative of log|ζ−η|+log|1−ζη̄| on 𝕋 is 1; Δ(|ζ|²/4π) = 1/π; the supremum over η of ∫|∇_ζN|dA is finite, so v_0 ∈ W^{1,1}. In the uniqueness step ϕ = r^{|n|}e^{−inθ} is an admissible test function and dominated convergence applies because ∇u ∈ L¹, ∇ϕ is bounded. No property of ∂D is used, so infinite perimeter, slits (two prime ends at one point) and unbounded domains of finite area are covered.
- *Invariance.* A Möbius map of the disc is smooth up to 𝕋, so it preserves W^{1,1} and the class C¹(𝔻̄) of test functions; the sink moves to A^{−1}(s_0). Fine.
- *Lemma 1.* Re-derived twice. Second derivation (no Neumann function): with Φ(0) = 0 the function A = 2∂_ζv+Φ'Φ̄ is holomorphic in 𝔻, because ∂_ζ̄(2∂_ζv) = ½Δv = −|Φ'|²; on 𝕋, Re(ζA) = Re(ζΦ'Φ̄)−2πSδ_{s_0} since Re(2ζ∂_ζv) = ∂_rv; reading off the first Fourier coefficient gives A(0) = T−2s̄_0S. Numerically (`formula_check.py`): v computed by exact radial integration of the Fourier modes, 200 random polynomials Φ, random points and sinks: relative error ≤ 10^{−15}.
- *Lemma 2.* The coefficient of |φ_m|² in Σn(|φ_{n−1}|²+|φ_{n+1}|²) is 2m also for m = 1 (2+0). Equality analysis correct.
- **Sum-of-squares form (addition).** With a_n = s_0^nφ_n, a_0 = 0,
  2S−Re(s_0T) = Σ_{n≥1} n|a_n−½(a_{n−1}+a_{n+1})|²+¼Σ_{n≥1} n|a_{n−1}−a_{n+1}|² > 0
  (expand; if both sums vanish then a_2 = a_0 = 0 and a_1 = ½(a_0+a_2) = 0, and so on). The left side is −d/dr v(rs_0)|_{r=0}. Since every point of a geodesic can be the base point: **V is strictly decreasing along every hyperbolic geodesic of D that ends at the sink.** This is stronger than Theorem 1 and holds for every non-constant holomorphic Φ in the Dirichlet space, and with |Φ'|² replaced by a sum Σ_k|Φ_k'|². So Remark (1) of the report is true without "Φ'(0) ≠ 0".

### 5.2. Theorem 1′
Step 1: Kellogg–Warschawski is applied to a C^{1,α} Jordan subdomain G with a common boundary arc; Pommerenke, Theorems 3.5 and 3.6, have these hypotheses. χ = Φ^{−1}∘g is injective on the arc by Carathéodory's theorem, so χ' ≠ 0. The gradient kernel satisfies |ζ−1/η̄| ≥ |ζ−η| for |ζ| ≤ 1, |η| < 1, so the C¹ statement for v_0 up to the boundary is right. Step 2: |Φ(ζ)−a_0| ≥ dist(Φ(ζ),∂D) ≥ c(1−|ζ|)² by Koebe; this is the only place where ∂D near a_0 enters. Step 3: ||ζ|−1| ≥ (r/3)|2cos ψ+r| for r < ½ is correct (|ζ|+1 < 3), ∫|log|2cos ψ+r||dψ is bounded uniformly in r, so the Laurent coefficients B_k vanish. The class 𝒟 of the earlier paper is covered, so its property (H) holds for every pair in 𝒟.

### 5.3. Theorem 2
- *Lemma 4* handles m with no ascending separatrix as well (then W(m) = ℂ∖{a}, impossible since W(m) is bounded), and it is applied to every maximum, also to maxima inside bulbs that contain zeros. The domain to which Theorem 1′ is applied is the interior of the Jordan curve J_s: it is simply connected, its boundary consists of two trajectories, the saddle s and the zero a; J_s passes through a once, so the sink sits at one prime end; s is the only saddle on the boundary, and J_s is smooth there because it is the unstable manifold.
- *Conventions.* A loop of K counts twice in deg; for the statement deg ≥ 2 this makes no difference, since a vertex whose only edge is a loop does not exist (deg ≥ 3 at a loop, `paper/gef-basins`, Lemma 7.5).
- *Where (A2) is used:* the descending separatrices of a saddle end at zeros. It is a theorem of `paper/gef-basins`. (A1), (A3): checked against [NSV], Lemmas 7.2, 7.3, Theorem 1.4.
- **A necessary condition on bulbs that contain zeros (addition).** *Let s be a loop saddle at a with bulb Ω, and let b_1,…,b_n be the zeros in Ω. Then some b_j has hyperbolic distance greater than log(1+√2) in Ω from the geodesic that joins s to a.* Proof. Let Ψ : ℍ → Ω be conformal with Ψ(0) = a, Ψ(∞) = s, ω_j = p_j+iq_j = Ψ^{−1}(b_j), w_j(z) = log|z−ω_j|+log|z−ω̄_j|−2log|z|. Then v = U∘Ψ−Σw_j is the solution of Theorem 1 for Ω with the sink at a (uniqueness as in Theorem 1′), so y ↦ v(iy) is strictly increasing by 5.1. As y → ∞, U(Ψ(iy)) = U(s)+c/y²+o(y^{−2}) with c > 0, because the normal direction at s is ascending and Ψ(−1/·) is smooth at 0 with non-zero derivative; and w_j(iy) = ½log(1+2(p_j²−q_j²)/y²+(p_j²+q_j²)²/y⁴) = (p_j²−q_j²)/y²+O(y^{−4}). So c ≤ Σ(p_j²−q_j²), and some |p_j| > q_j, i.e. sinh dist > 1. ∎ For n = 0 this is Theorem 2(a). If Ω is symmetric about a line through s and a (for example f real and s, a real), a single zero would lie on the geodesic: impossible.

### 5.4. Theorem 4
All estimates of §8 re-derived: U_x(x,0) = −x[2/(2−x²)+1−δ−¾x²]; U_y(0,y) = y[y²(¾−1/(2+y²))−δ]; κ' = 2y(¾−2/(2+y²)²) ≥ y/2; y_δ ≤ 2√δ. (log y)' = −k_δ/(xℓ_δ) ≤ C_1x where y > y_δ, by evenness of k_δ in x. r_1, x_1, y_1, C_1 are chosen before δ and uniformly for δ ∈ [0,δ_1]: correct. The curve leaves 𝓡 at (x_1,y), 0 < y < y_1 < r_1/2, a point of D(√2,r_1). D ⊂ 𝓡∪(−𝓡)∪D(±√2,r_1) and ℓ_δ ≥ 1 exclude other critical points. The perturbation step uses only C²-closeness on a compact set outside the two trapping discs. *"Small δ" is needed:* numerically the statement holds for δ ≤ 0.03 and fails for δ ≥ 0.04 (then the separatrices miss ±√2 and 0 has degree 6).
*Second route (addition).* Let s_± be a double edge between zeros a_± whose four descending separatrices bound a zero-free region D. Then K∩D̄ is a path from s_+ to s_−, and every maximum in D has degree exactly two. Indeed K∩D̄ has no cycle (a cycle encloses a basin), so it is a forest; every component has two leaves; no maximum is a leaf by Theorem 2(b). So Theorem 4 also follows from Theorem B(i) of `paper/gef-basins`.

### 5.5. Theorem 3
- (a) K∩J_s = {s}, and σ_1, σ_2 leave s to different sides: correct; "isthmus" is then immediate and does not need the connectedness of K.
- (b) For |z| = 1 each factor (z−β_j)(1−β̄_jz) contributes 1 to Re(zP'/P) and z−1 contributes ½, so R² = n+½ makes 𝕋∖{1} invariant for **every** choice of β_j ∈ 𝔻. (7.1): signs checked. h'(π) = −rF'(−r), F'(−r) = (1+r)^{−3/2}(1−r)^{−1/2}: correct; c(r) > 2 needs r > 0.9692. (7.2) correct. Quadrature: Σ_je^{2πim(j−½)/n} = (−1)^ln for m = ln: correct; the Fourier coefficients of G_z∘Ψ decay uniformly for |z| ≤ 1+κ; ĉ_0 = H(ρz) = F(rz) by the Schwarz–Herglotz formula. {β_j} is invariant under conjugation, so E_n is real on ℝ and e_n vanishes at 0 and π; this is what makes |e_n| ≤ C n e^{−κn} sin θ. At s = −1: ∂_θ²u = −¼−nc+o(1), Δ_zu = −(2n+1), ∂_ru = ∂_θ∂_ru = 0, hence ∂_r²u = n(c−2)−¾−o(1) > 0. The bulb is the inside {|w| < R}, and 1/β̄_j lie outside.
- *Lemma 5*: correct with F5. The two winding-number steps (homotopy outside N; zeros of f near zeros of g) are right; multiplicities are allowed. *Lemma 6*: covariance and the powers T_w^k = T_{kw} checked; mixing ⇒ ergodic ⇒ infinitely many disjoint translates. (c) correct.
- *Size of the effect.* On the circle the flow is transversally expanding, so the radius ε of Lemma 5 is exponentially small in n (for n = 300 the loop survives relative perturbations 10^{−11} of the zeros and is destroyed by 10^{−7}). The probability in Theorem 3 obtained this way is positive but absurdly small; this is consistent with the absence of loop saddles in all samples.

## 6. Independent computations

All programs were written for this audit; one process, `nice -n 10`.

### 6.1. The Neumann problem on explicit domains (`domains_fd.py`)
Finite volumes on unions of square cells (slits have zero width), no conformal map, no formula of the report. A critical point is detected by the winding number of the gradient around every dual cell.
- *Positive controls.* Two sinks on a square: interior critical point found (symmetric and asymmetric fluxes). One sink on a domain with **one hole** (a chamber on a ring corridor): interior saddle found. So the hypotheses "one sink" and "simply connected" are both needed.
- *One sink, simply connected:* 62 pairs (domain, sink): rectangles 400×40 and 800×20, L-shape, square with a slit of depth 50 %, 90 %, 98 % (sink on either side of the slit, at its mouth, opposite), two rooms joined by a corridor (sink in the middle, at the ends and at ¼ of the corridor, in the rooms, beside the mouth), a big room with a long blind corridor and the sink **in the corridor** (at the mouth, at 1/10, in the middle, at the end), serpentine channels. **No interior critical point**; |∇V| at distance ≥ 6 cells from the boundary is at least 0.039·|D|^{1/2}.
- 3000 random simply connected polyominoes with one random sink each: no hit at distance ≥ 3.5 cells.

For the corridor question: there is no interior critical point. The flow of the room runs to the sink from one side, that of the blind end from the other side; the watershed point lies on the wall of the corridor.

### 6.2. The formula (`formula_check.py`)
See 5.1. Largest |T|/2S for sequences of length d: 0.530, 0.885, 0.9913, 0.99965 for d = 2, 5, 20, 100; (1−max)d² ≈ 3.3–3.5, so the supremum 1 is approached and not attained.

### 6.3. Loop saddles (`isthmus_poly.py`, `cert_isthmus.c`, `isthmus_trace*.c`, `small_bulb.py`)
- *The report's polynomial.* For r = 0.975, ρ = 0.985 and n = 500, 1000, …, 8000 the circle is invariant to 10^{−12}, q > 0 on (0,π), ∂_r²u(−1) > 0, and q'(π)/n → −c(r) = −2.222 (−2.2404 at n = 8000), as predicted. n = 200 is too small for these parameters; n = 300 works with ρ = 0.98.
- *Verified instance.* For the 300 explicit zeros in `beta300.txt` the two inequalities q > 0 on (0,π) and −q'(π) = 868.85 > 2n+1 = 601 are verified with Lipschitz bounds and an a-priori rounding error bound (529 steps). Since the invariance of the circle is an exact identity for every symmetric set {β_j}, this proves Theorem 3(b) for n = 300 without the asymptotic argument.
- *Tracing without using the invariance:* both descending separatrices of the saddle end at the zero 1 and enclose exactly the 300 zeros β_j. In extended precision the loop survives when all 601 zeros are moved by up to 10^{−11} and the polynomial is multiplied by a random exponential of that size (Lemma 5).
- **Few zeros (addition).** The construction is not tied to a disc. Let Φ(ζ) = Σ_{j≤d}φ_jζ^j be univalent on 𝔻̄, S = Σj|φ_j|² = n+½, β_1,…,β_n ∈ 𝔻, T_m = Σ_b(2b+m)φ_{b+m}φ̄_b, G_0(ζ) = (ζ−1)∏_j(ζ−β_j)(1−β̄_jζ)·exp(Σ_{m≥1}T_mζ^m/m) and g = G_0∘Φ^{−1}. On |ζ| = 1, Re(ζG_0'/G_0) = n+½+Re ΣT_mζ^m = Re(ζΦ'Φ̄), so U_g has zero normal derivative on ∂Φ(𝔻) (Φ(ζ) = Rζ is the report's case). Suppose that q := ∂_θ(U_g∘Φ)(e^{iθ}) has exactly one zero σ in (0,2π), is positive before it and negative after it, and −q'(σ) > 2|Φ'(e^{iσ})|². Then Φ(e^{iσ}) is a loop saddle at the simple zero Φ(1) with bulb Φ(𝔻), which contains exactly n zeros. g is holomorphic near the closed bulb; by Runge's theorem and the (local) proof of Lemma 5 the same holds for entire functions, hence with positive probability for the GEF. In t = cot(θ/2), q is a rational function with coefficients that are rational in the data. For explicit rational data the conditions are verified in exact arithmetic (number of real zeros by Sturm sequences or isolation of roots, the inequality at σ in ball arithmetic; univalence by a grid with a Lipschitz bound):
  - **n = 1** (`one_zero_check.py`, `bulb1.txt`; degree 42, complex coefficients; ∂_r²U(s) = 0.00207 > 0);
  - n = 2 (`small_bulb.py`, `bulb2.json`; degree 14, real coefficients) and n = 4 (`bulb4.json`; degree 10). n = 3 was found numerically.

  **So Theorem 2(a) is sharp: a bulb can contain exactly one zero.** In the example with n = 1 the bulb contains one maximum and one saddle, so inside the bulb the skeleton is a loop around one basin, attached to the isthmus: the inner part of Figure 1(c) of the earlier paper. For symmetric bulbs one zero is impossible (5.3); this is why low-degree and symmetric searches fail (a semidefinite relaxation, `one_zero_sdp.py`, gives a negative global maximum of ∂_r²U(s) for degrees 10 and 14). All these loops are extremely unstable (for n = 2 a deviation from the boundary is amplified by about e^{2000} along it): positive probability, but hopeless in a simulation.

### 6.4. Degree two (`models.c`)
g_δ for δ = 0.003, …, 0.03: 0 is a maximum of degree exactly two, with saddles ±iy_δ (for example y_δ = 0.27319 for δ = 0.02) whose separatrices end at ±√2; for δ ≥ 0.04 the degree is 6. For f = g_{0.02}+η·(GEF sample), 40 samples each: degree two in 40, 40, 40, 37 cases for η = 10^{−5}, 10^{−4}, 10^{−3}, 3·10^{−3} (in the other three cases the maximum has disappeared). No maximum of degree one in any run.

### 6.5. Monte Carlo for the GEF (`sim.c`)
Own code: local Taylor expansions of f, all critical points and zeros found by subdivision and checked by winding numbers in every unit cell, separatrices by an embedded Runge–Kutta 5(4) scheme. 1000 samples, saddles in |z| < 15, maxima in |z| < 10.5:

| | this run | theory / earlier study |
|---|---|---|
| saddles per zero | 1.3344 | 4/3 |
| saddles (loop saddles) | 300 209 (**0**) | earlier study: 0 of 2 506 802 |
| zero-free bulbs | **0** | 0 (Theorem 2) |
| maxima in the window | 36 669 | |
| maxima of degree 0, 1 | **0, 0** | 0, 0 (Theorem 2) |
| maxima of degree 2 | 0 | positive density (Theorem 4); earlier study: about 10^{−6} per saddle |
| maxima of degree 3, 4, 5, 6, 7, 8 | 1456, 2869, 4129, 4881, 4947, 4454 | |
| mean degree; mean number of saddles per basin | 8.005; 2.6665 | 8; 8/3 |
| loops of K among the edges | 1.95 % | earlier study: 1.95 % |
| double edges | 0 | earlier study: 2 of 2 506 802 |

One descending separatrix of 600 418 was not resolved; no unit cell failed the winding number test. So the run agrees with Theorem 2; isthmuses (Theorem 3) and vertices of degree two (Theorem 4) are too rare to be seen, as expected from §6.3. In 250 further samples 523 loops of K were examined (`pendant.c`): 507 enclose one zero, 16 enclose two, none has a vertex inside.

## 7. Supplement: in the unmarked reading there is no restriction

*[proved by the auditor; needs an independent check before use]*

**Theorem U.** *Let Γ_0 be any finite plane multigraph (loops, multiple edges, isolated vertices, vertices of degree one allowed). With positive probability there are finitely many vertices and closed edges of K whose union is equivalent to Γ_0 (image of Γ_0 under an orientation-preserving homeomorphism of ℂ, vertices to vertices). Almost surely this happens at infinitely many places.*

So the graph "loop with a pendant edge inside" is excluded as a patch and occurs as an unmarked subgraph: the two readings have opposite answers.

*Idea.* Spread zeros with a smooth density κ/π such that the averaged potential G has its maxima at the vertices of Γ_0 and one minimum along every edge. Then sweep the zeros out of a thin neighbourhood of the graph. This creates a ridge along every edge; the ascending flow is trapped on the ridge and runs from the saddle in the middle of the edge to the maxima at its ends.

*Step 0 (normal form).* Plane graphs are tame, so Γ_0 may be replaced by an equivalent Γ with ρ > 0 such that: the discs D(v,4ρ), v a vertex, are disjoint; Γ∩D(v,4ρ) consists of v and deg(v) radii; each edge is a smooth arc e : [0,ℓ_e] → ℂ in arclength; on its tube {e(t)+iye'(t) : ρ ≤ t ≤ ℓ_e−ρ, |y| ≤ y_0}, (t,y) are coordinates, and the tubes are disjoint.

*Step 1 (density).* For small ε > 0 there is G ∈ C^{1,1}(ℂ) such that κ := 1+½ΔG satisfies:
(a) G = −½|z−v|² in D(v,ρ), so κ = 0 there; in D(v,2.5ρ), G is a function of |z−v| with negative derivative for |z−v| > 0;
(b) κ ≥ ½ off ∪D(v,ρ), κ bounded and smooth up to the circles |z−v| = ρ;
(c) in the tubes y∂_yG ≤ 0, in particular ∂_yG = 0 on Γ;
(d) t ↦ G(e(t)) has exactly one critical point t_e in (0,ℓ_e), and it is a non-degenerate minimum.
Construction: G = γ(|z−v|) with γ(r) = −r²/2 on [0,ρ], (rγ')' ≥ −ε on [ρ,3ρ], γ' = −ε on [2ρ,3ρ] (possible, since rγ' has to grow from −ρ² to −2ρε); off ∪D(v,2ρ) put G = γ(2ρ)−εF with a fixed smooth F, F = |z−v|−2ρ near ∂D(v,2ρ), F = φ_e(t) in the tubes for t between 3ρ and ℓ_e−3ρ, where φ_e(2ρ) = φ_e(ℓ_e−2ρ) = 0, φ_e' = 1 at the start, −1 at the end, with a single non-degenerate maximum (between 2.5ρ and 3ρ interpolate between |z−v| and t with a cut-off in t). Then |ΔG| ≤ Cε ≤ 1 there. Fix ε.

*Step 2 (sweeping).* For small η > 0 let O_η = ∪_vD(v,ρ)∪∪_e{e(t)+iye'(t) : ρ/2 < t < ℓ_e−ρ/2, |y| < η}, and let q_η be continuous on ℂ with Δq_η = −2κ in O_η, q_η = 0 off O_η. Then q_η ≥ 0, and Δq_η ≥ −2κ1_{O_η} on ℂ (Kato's inequality for (q_η−ε')_+, ε' ↓ 0). So W_η := G+q_η satisfies ΔW_η = −2 in O_η and ΔW_η ≥ −2 on ℂ; ν_η := (ΔW_η+2)/2π is a positive measure with ν_η(O_η) = 0.

*Step 3 (estimates; C independent of η).*
(i) 0 ≤ q_η ≤ Cη². q_η is harmonic in D(v,ρ), so its maximum M is attained in a closed strip, at z_0; Brownian motion from z_0 leaves O_η before leaving D(z_0,4η) with probability ≥ p_0 > 0, so M ≤ Cη²+(1−p_0)M.
(ii) |∇q_η| ≤ Cη at points of O_η at distance ≥ η/8 from ∂O_η (interior gradient estimate).
(iii) Let 0 < ς < 1 be fixed. For ρ(1+ς) ≤ t ≤ ℓ_e−ρ(1+ς), |y| ≤ 3η/4: q_η = κ(e(t))(η²−y²)+r_η with |r_η| ≤ C_ςη³, |∇r_η| ≤ C_ςη², D²r_η → 0 uniformly. Indeed Δr_η = O(η) is bounded in C¹, r_η = 0 on |y| = η, and the ends contribute O(η²e^{−cςρ/η}); then interior estimates on discs of radius η/8.

*Step 4 (flow of W_η near Γ, ascending direction).*
In D(v,ρ), W_η = −½|z−v|²+q_η with q_η harmonic and O(η²); so W_η is strictly concave in D(v,ρ/2) with a unique maximum m_v there, and ∂_rW_η < 0 for ρ/2 ≤ |z−v| ≤ 2ρ at the points of (ii). So every ascending trajectory that enters D(v,ρ−η/2) converges to m_v.
In the strips of (iii), at η/8 ≤ |y| ≤ η/2: y∂_yW_η ≤ −2κy²+Cη²|y| < 0, so |y| ≤ η/8 is preserved; ∂_tW_η = ∂_tG+O(η²) has the sign of t−t_e for |t−t_e| ≥ Cη². In the box |t−t_e| ≤ c_1, |y| ≤ η/2: W_tt ≥ c, W_yy = −2κ+o(1), W_ty = o(1), so there is exactly one critical point s_e', a non-degenerate saddle, whose two ascending branches run along ±t (invariant cone |y−y'| ≤ |t−t'|), stay in |y| ≤ η/8 and reach t = ρ(1+ς) and t = ℓ_e−ρ(1+ς).
Between t = ρ(1+ς) and t = ρ−η the inward speed is ≥ c and |∂_yq_η| ≤ Cη, so |y| grows by at most C'(ς+η)η; choose ς with C'ς ≤ 1/16, then η small: the branch enters D(v,ρ−η/2) with |y| ≤ η/4 and converges to m_v.
So {m_v}∪{s_e' and its ascending branches} is a plane graph Γ_η in a compact subset E of O_η. Its edges are graphs over t in the strips, cross ∂D(v,ρ/2) within O(η) of the radii of Γ, and inside D(v,ρ/2) approach m_v with decreasing |z−m_v|; so Γ_η is equivalent to Γ. The structure is stable under C²-small perturbations of W_η near E (finitely many hyperbolic points and finite pieces of trajectories).

*Step 5 (zeros).* Let D_0 = D(0,r_0) ⊃ Ō_η, ν = ν_η|_{D_0}. W_η+½|z|²−∫log|z−w|dν(w) is harmonic in D_0 (Weyl), so on a smaller disc it is a C²-limit of functions Re h, h polynomial. Choose w_1,…,w_M ∈ supp ν with (ν(D_0)/M)Σδ_{w_j} → ν weakly; the potentials converge in C²(E) because E∩supp ν = ∅. With R² = M/ν(D_0) and g_M(w) = e^{R²h(w/R)}∏_j(w/R−w_j) one gets R^{−2}U_{g_M}(Rz) → W_η in C²(E). So for large M the potential U_{g_M} has the structure of Γ on R·E, where g_M has no zero.

*Step 6 (GEF).* If f is close to g_M on a large disc, R^{−2}U_f(R·) is C²-close to W_η on E; for f in the almost sure set the maxima and the saddles with their ascending separatrices are vertices and edges of K. By Lemma 6 of the report this has positive probability and happens infinitely often. ∎

*Illustration* (`ridge_demo.c`, η = 0.1, ρ = 0.3). (1) A 4-cycle with a pendant edge pointing outwards, weighted point masses: the zero-free set contains exactly 10 critical points, 5 maxima within 0.004 of the vertices and 5 saddles near the midpoints. (2) A **6-cycle with a pendant edge pointing inwards**: exactly 14 critical points, 7 maxima within 0.006 of the vertices and 7 saddles; the same with weighted masses and with **unit zeros, that is for an explicit polynomial of degree 40 960** (R² = 4000). In all cases the ascending separatrices realise exactly the prescribed incidences, at distance < 0.005 from the edges. As a patch with its inner face marked, graph (2) is excluded almost surely by Theorem 2; as an unmarked subgraph it occurs.

## 8. Check of `constructor_A2.md`

- *Sources.* (A3) = [NSV], Lemma 7.3(i) plus the remark after Lemma 7.4 ("a gradient curve cannot terminate at a local maximum"): correct. (A1) = Lemma 7.2; simplicity of zeros is proved in the report: correct. "(A2) does not occur in [NSV]": as a statement with proof, yes; but see F7.
- *What does not depend on (A2):* correct. (A2) is also used in the definition of the edges of K and in Lemmas 3, 4.
- *Reading list:* the correction is right (arXiv:2610.12622 is a reduction of the hot-spots conclusion on arbitrary bounded simply connected domains with simple eigenvalue to the smooth case; no point sinks).
- *Reading of the question:* the analysis is right; my ruling is §3. "This reading stays open" → to be replaced by §7 after a check.
- *"Why the restriction is not a topological or flux effect":* correct. More precisely, Lemma 2 needs that the density is a sum of squared moduli of holomorphic functions; this also covers domains in the hyperbolic plane, but not large domains on the sphere, where the conclusion is false (complement of a small disc around the sink). So the method does not transfer to N069.
- *Second example g(z) = (z²−1)exp((21/40)z²+(7/10)z⁴):* confirmed by my tracer: 0 is a maximum with |w| = 0.95, the saddles are ±0.23508i (the equation 0.05−0.75t−2.8t² = 0 for t = y²), all four descending separatrices end at ±1, degree 2. It is close to the threshold: it survives random perturbations of size 10^{−4} (40 of 40), but only 18 of 40 at 10^{−3}; g_δ with δ = 0.02 survives 40 of 40 at 10^{−3}.

## 9. Novelty (own search, 21 December 2026)

- *Question 12.5.* No answer, partial answer or discussion found in: web searches with the wording of the question and with "skeleton", "degree one", "isthmus", "loop saddle", "Gaussian entire function"; arXiv listings (abstract search for "Gaussian entire function" + gradient, "gravitational allocation", "random zeros" + basins). OpenAlex: all 71 works citing [NSV] (titles read; none concerns the skeleton, apart from the works already on the sheets). A deposit of 9 December 2026 on the mean number of neighbouring basins (Question 12.3), since removed by the repository, does not concern Question 12.5.
- *Theorem 1.* The problem is the Neumann (surface) Green's function with pole on the boundary. Known and to be cited: D. S. Grebenkov, Phys. Rev. Lett. 117 (2016) 260201, arXiv:1612.05889* (exact formula for the mean first passage time to a connected window in terms of the conformal map with φ(0) = x_0; critical points are not discussed); S. Pillay, M. J. Ward, A. Peirce, T. Kolokolnikov (2010) and A. Singer, Z. Schuss, D. Holcman (2006) (asymptotics; no statement on critical points). For the first Neumann eigenfunction: a manuscript of 24 September 2026 (smooth simply connected domains), Y. Li, arXiv:2611.29324, K. Burdzy, arXiv:2610.12622, R. Bañuelos, arXiv:2611.41068* and arXiv:2611.41035*. I searched these texts for point sinks, passage times and Green functions with boundary pole: nothing. Their proofs (reciprocal kernels, multipliers) are much heavier. *Verdict: new as far as I can tell.*
- *Theorem 3:* nothing found; the project had it as an open question. *Theorem 4:* F2.

## 10. `paper/skeleton-topology/main.tex` (md5 dfc8bf41a9472a4df3626cd78c689622): what must change

"Wrong" = false after this target; "outdated" = no longer the state of knowledge; "empty" = true, but about objects that almost surely do not exist. Theorem numbers as in the compiled paper.

| Line | Sentence | Status and change |
|---|---|---|
| 55 (abstract) | "This question remains open." | **wrong**: answered, in the reading of Question 1.3 |
| 55 (abstract) | "We reduce the absence of vertices of degree one to a hot-spot problem … and prove partial results on this problem." | outdated: the hot-spot property holds for all these domains, so there is no vertex of degree one |
| 77 | "We have not found later work that answers it." | outdated |
| 79 | "*Question 12.5 remains open*: we neither find a non-trivial almost sure restriction nor show that there is none." | **wrong** |
| 107 | "An almost sure restriction on finite subgraphs … in that weaker reading as well." | true; add that Question 1.3 has an affirmative answer, which says nothing about unmarked subgraphs (for them see §7) |
| 147 | "Two cases of small degree are not covered." … "We do not know a robust example." | **wrong**: degree two occurs, degree one never; the last sentence was already inaccurate (F2) |
| 150, 153 | "Whether this happens with positive probability is [Iva1, Question 12.1]"; Question 1.7 | answered: yes |
| 156 | "the answer is negative if and only if almost surely no patch has a cut edge; then the absence of cut edges is a non-trivial almost sure restriction …" | the equivalence stays true, the alternative does not occur; delete |
| 160, 162 | Theorem 1.8(a), (c) | **empty**: no zero-free bulb exists |
| 161 | Theorem 1.8(b) "If every pair in the class 𝒟 … has the hot-spot property" | hypothesis always true: state it without the hypothesis |
| 166 | "it asks that no such V has a critical point in D" | now a theorem |
| 206 | caption (c): "it occurs only if K has an isthmus" | true; K has isthmuses with positive probability; whether this whole configuration occurs is not known, but its inner part (a loop attached to an isthmus, a bulb with exactly one zero) does (§6.3) |
| 217 | "All configurations that we can realise have no cut edges, and this suggests the following." | outdated; delete |
| 220 | Conjecture 1.10: "… and almost surely K has no isthmus" | **false** (Theorem 3); only the first half remains a conjecture |
| 223 | "If Conjecture 1.10 holds, then the absence of cut edges is the only non-trivial almost sure restriction" | void: hypothesis false; a different restriction exists |
| 233 | "Theorem 1.11 is consistent with Conjecture 1.10, which remains open, and it does not answer Question 1.3" | **wrong** as to the conjecture (second half false) |
| 236 | "an almost sure restriction for the GEF would have to come from the analytic structure of U" | true; replace "would have to come" by "comes" and cite the new theorem |
| 692 | "a vertex of degree one exists if and only if some loop saddle has a zero-free bulb. We study such bulbs …" | empty |
| 742 | Remark 7.3(ii), last sentence: "every convex pair in 𝒟 has (H)" | superseded: every pair has (H) |
| 744 | Remark 7.3(iii): "We have not found (H) in the literature." | add: it is now proved for all simply connected domains of finite area |
| 746 | Remark 7.3(iv): "We do not know whether the converse of Theorem 1.8(b) holds …" | void: no pair without (H) exists |
| 749–807 | §§7.2, 7.3 (Propositions 7.4, 7.6, Corollary 7.5, proof of Theorem 1.8(c)) | correct but superseded or empty; can be cut |
| 1062 | "none of 2 506 802 saddles was a loop saddle …, none of 383 906 local maxima had degree one" | data unchanged; the second observation is now a theorem, the first is a matter of rarity, not of impossibility |
| 1074 | "*Question 12.5 of [NSV07] remains open.* We have neither found a non-trivial topological restriction …, nor shown that there is none." | **wrong** |
| 1077 | item (1) "Isthmuses … Does every pair in 𝒟 have (H)?" | both questions answered (isthmuses occur; yes) |
| 1079 | item (3) "Do vertices of degree two occur with positive probability?" | answered: yes |
| 1080 | item (4) "This would prove the first half of Conjecture 1.10. … we do not know a construction that glues local models" | reword; §7 is such a construction for unmarked graphs |

Unchanged: Theorems 1.4–1.6, 1.11, Proposition 1.9, Corollary 1.12, Sections 2–6 and 8, items (2) and (5) of Section 10.

*Same corrections elsewhere:* `paper/gef-basins/main.tex`: line 155 ("We do not know whether (L) does"), line 166 (fine, data), lines 877–881 (the question "Does U have a loop saddle with positive probability?" and "but we did not find one"), line 892 (remark on deg(m) = 1: empty), line 910 ("every local maximum has degree at least 1": now at least 2; the last clause is void). `problems/N065-…/problem.tex`: lines 125–126. `paper/sphere-skeletons`: nothing becomes wrong, since Theorem 1 does not hold on the sphere.

## 11. Files

`code_audit_A/` (each program has its `.out` file): `formula_check.py`, `domains_fd.py` (Theorem 1); `isthmus_poly.py`, `cert_isthmus.c` with `beta300.txt`, `isthmus_trace.c`, `isthmus_trace_ld.c` (Theorem 3); `one_zero_check.py` with `bulb1.txt`, `small_bulb.py` with `bulb2.json`, `bulb4.json`, `one_zero_sdp.py`, `one_zero_refine.py` (bulbs with few zeros); `models.c` (Theorem 4 and the second example of `constructor_A2.md`); `sim.c`, `pendant.c` (Monte Carlo); `ridge_demo.c` (§7).
