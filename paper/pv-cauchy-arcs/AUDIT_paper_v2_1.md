Curated by Paata Ivanisvili

# Paper audit 1: paper/pv-cauchy-arcs, version 2, the new parts (N054)

**Verdict: ACCEPT WITH FIXES.** main.tex read: md5 d8f6b8c25ccf9396526559e64fafe4b4 (28 pages). Started 04:29 PT, finished 04:46 PT, December 30, 2026.

* No fatal and no major issue. Theorem 1.12, Lemma 8.1 and Corollary 1.13 are correct.
* **The new proof in Section 8.2, "Uniqueness", is correct**, including facts (i) and (ii), the case of a tip and the vertices with two folded edges. With t ∈ [0, l_e] in (a) the gap that blind reader 3 had found is closed.
* Five minor changes: V1 (wording of Theorem 1.12(b)), V2 (hypothesis of Lemma 8.1, at two places), V3 (Section 1.1), V4 (one missing verification; the simpler form O1 of the statement makes it unnecessary), V5 (credit). Three cosmetic ones: V6, V7, V8.

Audited: Section 1.7 (Definition 1.11, Theorem 1.12), Corollary 1.13, Sections 8 and 9, the sentences of the abstract, of the introduction and of Sections 1.8 to 1.10 that belong to them, and the sheet, (L)(e) and (L)(f). I did not open the report of the other auditor. I am also the author of the hostile audit 2 of the target. That audit had found that two properties were missing in (a) (the levels of the vertices and the orientation, fix G1), but it had not seen that the property is also needed for t = 0 and t = l_e; so I read this part with special care.

## 1. Table of the statements

"VALID" means: true as printed, with a complete proof. Everything was derived again.

| Statement | Result | Remark |
|---|---|---|
| Definition 1.11 | VALID | the "beginning" of a folded edge is used later and not defined (V6) |
| Theorem 1.12(a), existence | VALID WITH FIX | one easy verification is missing (V4) |
| **Theorem 1.12(a), uniqueness (Section 8.2, new text)** | **VALID** | every sentence checked, see Section 2; one remark (V8) |
| Theorem 1.12(b), existence of the tree | VALID | wording of (b): V1 |
| Theorem 1.12(b), uniqueness of the tree | VALID | Section 8.3, Step 5, checked again with the new step |
| Text after Theorem 1.12 | VALID | |
| Lemma 8.1 | VALID WITH FIX | the first statement needs h > −∞ on a dense set (V2) |
| Corollary 1.13, Section 9 | VALID | |
| Abstract, new sentence | VALID | |
| Section 1.1, last sentence | TOO GENERAL | V3 |
| Section 1.8 | VALID | fits to the new results |
| Section 1.9, last sentence | CREDIT | two cases of Theorem 1.12 are not new (V5) |
| Sheet N054, (L)(e), (L)(f) and the sentences that quote them | VALID | agree with the paper |

## 2. Section 8.2, "Uniqueness" (read first)

**Result: VALID.** I went through every sentence; the new step closes the gap that blind reader 3 had found. Notation: ν′ has the properties of (a) for T, with E′, D′; O′ = {u > H′(v)}; 𝓛 is the circle of the prime ends; over v ∈ J lies the closed arc V̂⁻¹(v) of 𝓛.

1. **D′ = D(E′).** A vertex without folded edges has two down-edges, so two lines go down from its image, and this image is a critical point (it is not on E′, because the homeomorphism is injective). So the open vertical edges are chains of complete lines, D′ ⊂ D(E′). In the tree E′ ∪ D(E′) all points of degree 1 lie on E′. The connected set E′ ∪ D′ contains E′, hence all paths between points of degree 1, hence everything. Then every point of Z′ is a vertex of T: at least two lines go down from it, and along an edge U is strictly monotone. So the inner points of the vertical edges are not critical, and an end of a line of D(E′) on E′ is always a vertex. The proof uses this later without saying it; it is correct.
2. **Fact (i).** Theorem 3.8.3 of [Ran] says that a connected set with more than one point is non-thin at every point of its closure. For a curve that ends at p this gives U(p) = limsup U along the curve, also if the value is −∞. Correct.
3. **Fact (ii).** Let a₋ and a₊ be the upper limits of H′ at v from the left and from the right. The prime ends over v are: one at the level a₋, the points (u, v) with a₋ < u < H′(v) seen from the left, the tip (H′(v), v), the points a₊ < u < H′(v) seen from the right, and one at the level a₊. (This needs H′ > −∞ on a dense set; Lemma 7.4 gives it.) With (i) U = u at the image of each of them. So U is strictly increasing on the first part and strictly decreasing on the second one. Correct.
4. **Equation (8.2).** For 0 < t < l_e the set over v is exactly one side of the closed set e_t of all points of e at the distance t, because V̂ is monotone and the passage of e is an interval of 𝓛. Its largest value of U is H′(v), and H′(v) = H_e(t) + u₀ by (a). As t → 0 the sets e_t tend to p. So the upper limit of U along e at p, which is U(p) by (i), is limsup H_e(t) + u₀. Correct.
5. **p ≠ x, x a tip.** x is not in the support, so U is harmonic near x. If x were critical, at least two lines would go down from x, and only one of them can lie in e; the other one would belong to D(E′) and end at a tip. So exactly one line outside E′ ends at x, x is its lower end (otherwise it belongs to D(E′)), and it comes from infinity (for the same reason). Over the value of v at the tip lies the piece from p to x and back to p; the line ends at x; by (ii) U decreases from x to p. A critical point between x and p would have an odd order ≥ 3, and lines of D(E′) would start there, inside an open edge. So the line really reaches p. Cutting off the piece keeps all properties, and D(E′) does not change. Correct.
6. **p ≠ x, x not a tip.** A vertical edge ends at x, so U(x) = u(x) + u₀. By (8.2) and (H1) U(p) = U(x). A function that first increases strictly and then decreases strictly and has equal values at x and at p has its maximum strictly between them. There the line v ends, with t = 0, at a level > u(x) + u₀. This contradicts (a) for t = 0. It is also correct if u(x) = −∞. This is exactly the point where the old form of (a) (0 < t < l_e) was not enough.
7. **Conclusion.** Over v_i lie only vertical edges and vertices, so H′(v_i) is their highest level + u₀. Hence H′ = H + u₀. The map of X onto the sphere is a homeomorphism: over a gap the reflection (u, v) ↦ (u, θ − v) maps the part on which U grows on one side to the part on which U falls on the other side, with the same u, so it identifies equal points of the gap. It is conformal off analytic arcs in the charts, so everywhere. Correct.

**Attempts to refute it.** (1) A folded edge that is longer by a gap with equal levels at both ends (the example of blind reader 3): excluded by item 6. (2) A folded edge that is continued along a vertical edge up to a critical point c: then (H1) at c asks for the level U(c), but (8.2) gives a smaller one. (3) A gap at a tip on which U falls from the tip: allowed by (a), and the measure is the same; the text treats it. (4) A gap at a tip on which U grows from the tip: then the line below the tip would belong to D(E′). (5) Two folded edges at x with charge up to x on one side only: item 6 uses only the edge without charge. (6) Levels −∞. In no case I found a second measure.

## 3. The other proofs

### 3.1 Lemma 8.1

*Continuity of v.* It needs h > −∞ on a dense set (V2). Example: h = 0 for b < |v| < a and h = −∞ for |v| < b. The channel |v| < b ends at one point of (−1, 1), and v jumps there by 2b; for a model domain I checked this numerically with an explicit conformal map. In the lemma as it is used, h > −∞ almost everywhere.

*Step 1.* The function sup{h(v′) − |v′ − v| : |v′ − v| < 1/k} is a supremum of lower semicontinuous functions of v; correct. h₁ is 1-Lipschitz, h ≤ h₁ on I because the diameter of A is less than 1/k, h₁ = h on A. N₁ is a Jordan domain with rectifiable boundary, so P(A) has a positive harmonic measure. The points f(ϱs) can only tend to the one point over v: a limit on the half-circle would have its image on u = c₀ + 1 or on v = ±a. The comparison with harmonic measure gives |A′| > 0. Correct.

*Step 2.* Im(G − ∫log(z − s)dμ) is constant on (−1, 1), so the function is reflected. κ = T − πig with real T. The angular limit P of G equals the limit along the curve v = v₀, by the theorem of Lehto and Virtanen for normal functions. Correct.

*Step 3.* iκ = πg + iT, so |b| < π/2. The image of a cone at x contains the sector of the opening π − 2ε about the direction b, and N contains the one about the direction 0, by (8.1). The union has the opening π + |b| − 2ε > π. In it the positive function Y is at least c·s^{π/α} on the bisector (one takes a slightly smaller sector whose closure without P lies in N; then the comparison on the arc is clear). But Y ≤ 2s/|κ|. As π/α < 1, contradiction. Correct; this was the point to attack in STATUS.md.

### 3.2 Section 8.2, existence

*Comb and surface.* H is upper semicontinuous at the points v_i by (H1). By (T1) the walk at v_i goes up and then down, from the left upper limit of H to the right one. These are exactly the prime ends over v_i. The gluing of the circle along pairs that do not cross gives a sphere.

*Charts.* At a vertex with two folded edges the angle on each side is π(1 + 2b^±), so (T5) is exactly the condition that one side is the mirror image of the other one; then e₁ ∪ e₂ is a real segment in the chart. At a vertex with one folded edge f² is a chart, and the edge is the segment that ends at 0. So the arcs are real-analytic up to their ends. If u(x) = −∞, the glued neighbourhood has the form of O near a point with H = −∞ (V7).

*Measure.* The normalization is right: μ = |dv|/π on one side gives ν(e) = l_e/π and ν(ℂ) = m, because 2πm = 2Σl_e. No mass at the vertices, because v is continuous at the prime end x. U₁ − U is harmonic in ℂ and bounded.

*Solution.* By Lemma 8.1 the limits of 𝒞ν from the two sides are opposite at ν-almost every point; Lemma 2.2(ii) gives C(ν) = 0.

*The property on the lines from infinity.* For v in a passage the line ends at the level H_e + u₀. That the end is a point of the support or a critical point is not said (V4). It is true: over a gap the largest value of U is at the end of the line, and there ∇U = 0 by symmetry; if the segment over v has only one part, the line ends at an end point of the gap.

### 3.3 Section 8.3

*Good sets.* If no line of D(E) ends on a closed gap, a critical point c on the gap has U − U(c) = −Re ζ² in a coordinate that is real on the gap; so there is at most one. *Step 1:* the lines of D(E₀) are finitely many, so finitely many gaps are removed; the new lines are the removed gaps, and their ends do not lie on other closed gaps, since K has no isolated points. Correct.

*Step 2.* (8.3), the equality of H_e from both sides, (H1), (T1), (T2), (T3) and (T5) are correct. For (T5) one needs that all lines that go down from x belong to D(E); this is the definition of D(E).

*Step 3, (T4).* At x₁ only one vertical edge ends; it is the bisector of the sector, so the Schwarz reflection fixes it, and e₁ ∪ Π is a part of the analytic continuation of the arc. At c exactly two lines go down, so the order is 2 and they are opposite. The new set is good and has one arc less. Correct.

*Step 5.* I checked the four steps: γ does not meet E′ (a gap is a complete line, or a critical point with its two lines, so two gaps that meet are equal); a′ and b′ are ends of arcs of E′ (two analytic arcs with infinitely many common points near a′); by (T4) for T′ a further line λ of D(E′) ends on the closed gap; λ does not meet E and has both ends in E ∪ Z(E), so it belongs to D(E), and E would not be good. The goodness of E and E′ comes from the new step in Section 8.2: after the cutting at the tips no gap is next to a vertex, and all lines of D(E) end on E at vertices. Correct.

### 3.4 Section 9

(H1): {H_e ≥ −1 + s} is finite for s > 0. (H2): for almost every t only finitely many k have |t − t_k| < s_k^{1/2}, and the quotients of the others are at most s_k^{1/2} → 0. The numbers θ: the passages of the edges begin at v = 0, 2b₁, 2l₁, 2l₁ + 2b₂; so θ₁ = 2b₁, θ₂ = 4b₁ + 2a₁, θ₃ = 4l₁ + 2b₂, θ₄ = 4l₁ + 4b₂ + 2a₂, θ₂ − θ₁ = 2l₁, θ₄ − θ₃ = 2l₂, and 2πm = 2(l₁ + l₂). The quotient l₁/(l₁ + l₂) is irrational. Proposition 1.10 applies, because the four edges are the arcs e_a of Section 7.2.

No arc is a segment: the two identities hold on connected sets {v in the passage, u > H(v)}, hence near infinity, and Ψ is injective. No p⁻¹(I): for two different I′ ⊂ I the pull-backs have different supports; at most one of them can charge both arcs; every other one charges a single arc, which would be a segment by Corollary 1.9. Correct.

The support is a Cantor set: no atoms, so no isolated points; the t_k are dense, so it contains no arc; ν has a density, so the length is positive.

### 3.5 Rules of Definition 1.11

(T1), (T2) and (T3) give: a vertex of degree 1 is a tip; a vertex without folded edges has two down-edges; every vertex that is not a tip has a vertical edge. A path as in (T4) has one edge or two edges with a common upper end, as the paper says. The rules do not contradict each other: one folded edge with two tips is the case of a segment; on pull-backs under z² of measures on three intervals I determined the good set with the smallest number of arcs, the critical points and the rules by hand, for zeros in the middle gap on both sides of 0 and at 0; everything agrees, with s + l ≤ n − 1.

## 4. Necessary changes

All old texts occur exactly once in main.tex. All new texts were applied to a copy: it compiles without warnings, 28 pages, and no number changes.

### V1 (minor). Theorem 1.12(b), line 234

nu_T is one fixed measure for each T; a measure in the class is in general only an affine image of it. (The same correction as in Theorem 1.5(c) in version 1.1. The proof, Steps 4 and 5, and the sheet, (L)(e), have it right.)

Old:

```latex
\item[(b)] Every measure in $\mathcal A$ is $\nu_T$ for exactly one decorated plane tree $T$.
```

New:

```latex
\item[(b)] For every $\nu\in\mathcal A$ there is exactly one decorated plane tree $T$ such that $\nu$ is the image of $\nu_T$ under a map $z\mapsto az+b$, $a\ne0$.
```

### V2a (minor). Lemma 8.1, hypotheses, line 732

The first statement (v extends continuously, mu has no atoms) is made before anything is assumed about the values -infinity. If h = -infinity on an interval, it is false: then the whole channel over this interval ends at one point of (-1,1), and v jumps there. In the applications h > -infinity almost everywhere, so nothing else changes.

Old:

```latex
Let $h:(-a,a)\to[-\infty,\infty)$ be upper semicontinuous, $h<c_0$, and
\[
```

New:

```latex
Let $h:(-a,a)\to[-\infty,\infty)$ be upper semicontinuous, $h<c_0$, and $h>-\infty$ on a dense set. Let
\[
```

### V2b (minor). Lemma 8.1, first lines of the proof, line 744

Goes with V2a. "The impression lies on {v = v_0}" is no proof at prime ends whose impression contains the point at infinity.

Old:

```latex
The impression of a prime end of $N$ over $v_0$ lies on $\{v=v_0\}$. So $v$ is continuous on $(-1,1)$.
```

New:

```latex
Suppose that $\Im G(z)$ has two limit values $v_1<v_2$ as $z$ tends to a point $x_0$ of $(-1,1)$. We choose $v_1<v'<v''<v_2$ with $h(v')>-\infty$ and $h(v'')>-\infty$. There are half-circles about $x_0$, with radii that tend to $0$, whose images under $G$ have spherical diameters that tend to $0$. These images separate points of $N$ with imaginary parts close to $v_1$ and close to $v_2$ from the line $u=c_0+1$. So they meet the half-lines $\{v=v',\ u>h(v')\}$ and $\{v=v'',\ u>h(v'')\}$, and their diameters cannot tend to $0$. This is a contradiction. So $v$ is continuous on $(-1,1)$.
```

### V3 (minor). Section 1.1, last sentence, line 59

Too general. The two theorems describe the solutions that fill finite unions of arcs, and those that are carried by finitely many disjoint real-analytic arcs. Solutions that are only carried by C^1 arcs, or by analytic arcs that meet, are not described (Section 1.8 says so).

Old:

```latex
Here we give such a description for the positive solutions on finite unions of arcs.
```

New:

```latex
Here we give such a description for the positive solutions that fill finite unions of arcs, and for those that are carried by finitely many disjoint real-analytic arcs.
```

### V4 (minor). Section 8.2, "nu is a solution", line 774

Theorem 1.12(a) follows the lines until they reach the support or a critical point. The proof shows only where the half-lines of O end. One sentence is missing (it is easy).

Old:

```latex
if this vertex is an end $x$ of a folded edge, then $t=0$ or $t=l_e$, and the level is $u(x)+u_0$.
```

New:

```latex
if this vertex is an end $x$ of a folded edge, then $t=0$ or $t=l_e$, and the level is $u(x)+u_0$. All these end points belong to the support of $\nu$ or are critical points of $U$. Indeed a vertex off $E$ has at least two down-edges. The vertices on $E$ belong to the support, because every piece of a folded edge at one of its ends has a positive measure. An end point $z\in E$ outside the support is an inner point of a gap of the support; $U$ has at $z$ its largest value on this gap, and $\nabla U(z)=0$ by the symmetry of $U$.
```

### V5 (minor (credit)). Section 1.9, last sentence, line 260

Theorem 1.12 contains two cases for which earlier results are named in the same section: the combs on a line, and the solutions that fill their arcs. The sentence should not claim these cases.

Old:

```latex
or of Theorems~\ref{thm:unique}, \ref{thm:circles}, \ref{thm:rigid} and~\ref{thm:decorated}.
```

New:

```latex
or of Theorems~\ref{thm:unique}, \ref{thm:circles}, \ref{thm:rigid} and~\ref{thm:decorated}. (Two special cases of Theorem~\ref{thm:decorated} are discussed above: for one interval it is the description by combs, and for solutions that fill their arcs it is contained in Theorem~\ref{thm:trees}.)
```

### V6 (cosmetic). Definition 1.11, line 216

Theorem 1.12 uses "the beginning" of a folded edge, which is not defined.

Old:

```latex
where $t\in(0,l_e)$ is the distance from one end of $e$, such that
```

New:

```latex
where $t\in(0,l_e)$ is the distance from one end of $e$, the \emph{beginning} of $e$, such that
```

### V7 (cosmetic). Section 8.2, "Vertices with two folded edges", line 765

If there is an up-edge at x, the glued neighbourhood is not a piece of O.

Old:

```latex
then $\mathcal N^\pm$ is a piece of $O$.)
```

New:

```latex
then $\mathcal N^\pm$, in the coordinate $W$ continued across this edge, looks like $O$ near a point $v$ with $H(v)=-\infty$.)
```

### V8 (cosmetic). Section 8.2, "Uniqueness", first paragraph, line 776

Used in the case of a tip and in Step 5 of Section 8.3, but not said.

Old:

```latex
As in Section~\ref{ss:bijection} it follows that $D'=D(E')$, and the lines from infinity fill $\C\setminus(E'\cup D')$.
```

New:

```latex
As in Section~\ref{ss:bijection} it follows that $D'=D(E')$, and the lines from infinity fill $\C\setminus(E'\cup D')$. Every point of $Z'$ is the image of a vertex, because at least two lines of $D'$ go down from it, while $U$ is strictly monotone along a vertical edge. So every vertical edge is one line, and the ends of the lines of $D'$ are the images of the ends of the vertical edges.
```

## 5. Abstract, introduction, Sections 1.8 to 1.10, references, sheet

*Abstract.* The new sentence is Theorem 1.12 in words; "such arcs" are finitely many disjoint real-analytic arcs. Correct. The other sentences are those of version 1.1.

*Section 1.1.* The last sentence is too general (V3).

*Section 1.8.* "Theorems 1.5 and 1.12 describe all positive solutions of the two kinds", the two kinds being "filled" and "carried" by disjoint real-analytic arcs: correct. The two kinds of solutions that are not described are named correctly. That there is no test for given arcs if dim N(E) ≥ 2 is still true: Theorem 1.12 lists all solutions, but it does not tell which arcs belong to a tree.

*Section 1.9.* (H2) is the condition of [N054, part (C)(b)]: correct. For the last sentence see V5. I found no earlier statement of Theorem 1.12 for supports with infinitely many gaps off a line.

*Section 1.10* is correct. The remark after Theorem 1.1 ("Sections 7 to 9") is correct.

*References.* [LV] and [Ran] agree with the DOI registry. Theorem 3.8.3 of [Ran] is quoted in several articles in exactly the form that is used here (I did not open the book). For [LV]: a normal function that has a limit along a curve that ends at a boundary point has the same angular limit there; this is the known theorem of that article (not opened).

*Versions.* The paper differs from version 1.1 only at the places that REVISIONS.md names, and all old numbers are unchanged, except that Sections 1.7 and 1.8 are 1.8 and 1.9 now, as REVISIONS.md says (compared by program).

*Sheet N054 (md5 dfd4713bd561a492882b9ac4885bba86).* (L)(e) has the rules (R4), (R5) = (T4), (T5), "up to maps z ↦ az+b" in the right place, and t ∈ [0, l_e] with the levels of the ends. It follows the lines only until they reach E; this is also correct and a little simpler (see O1). (L)(f) is Corollary 1.13. The proof in brief is right. No necessary change; after the audits only the state of the paper in the last paragraph of "Our progress". Cosmetic: in (R4) "belongs into the function" should be "belongs to the function".

*Formal points.* First page, pdfauthor, acknowledgment sentence: as prescribed. No names of companies or products except there, no e-mail address, no undefined reference, no overfull box.

## 6. Optional improvements

**O1. A simpler form of (a).** If the lines are followed only until they reach E, as on the sheet, V4 is not needed: a half-line of O ends on E or at a vertex off E, which is critical. The case of a tip becomes a contradiction, and Step 5 needs no cutting. Nothing is lost for (b). I prefer this to V4. The three changes (tested, compiles):

O1a, Theorem 1.12(a), line 233. Old:

```latex
we follow these lines until they reach the support of $\nu_T$ or a critical point of $U$.
```

New:

```latex
we follow these lines until they reach $E$ or a critical point of $U$.
```

O1b, Section 8.2, "Uniqueness", the case of a tip, line 787. Old:

```latex
So exactly one line outside $E'$ ends at $x$; it comes down from infinity, and by (ii) it continues along $e$ down to $p$. Therefore we may replace $e$ by its part from $p$ on: the properties in (a) remain true, for $t=0$ by \eqref{eq:Up}.
```

New:

```latex
So exactly one line outside $E'$ ends at $x$, and it comes down from infinity. By (a) for $t=0$ and by \eqref{eq:Up} we get $U(x)=U(p)$. But by (ii) $U$ is strictly decreasing on $e$ from $x$ to $p$, because the line from infinity ends at $x$. This is a contradiction.
```

O1c, Section 8.3, Step 5, line 821. Old:

```latex
By the proof of the uniqueness in (a) no folded edge has a piece without charge at one of its ends, if we shorten the folded edges at the tips as there; this changes neither $\nu$ nor $T$ nor the vertical edges. So no gap of $E$ is next to a vertex.
```

New:

```latex
By the proof of the uniqueness in (a) no folded edge has a piece without charge at one of its ends. So no gap of $E$ is next to a vertex.
```

**O2.** Section 8.2, "The measure": h is the harmonic function there and the upper semicontinuous function in Lemma 8.1; write h₀ for the harmonic one.

**O3.** After Definition 1.11 one small example would help: two intervals [a, b], [c, d] on a line are one folded edge, and H_e has one jump or one peak at the point t that belongs to the gap.

**O4.** After Theorem 1.12: "with prescribed upper limits at the ends that are not tips".

**O5.** A figure of the tree of Section 9 with the four folded edges.
