Curated by Paata Ivanisvili

# Paper audit 2 — `paper/lattice-lebesgue-general`, draft 1 (N223)

"Lower bounds for Lebesgue constants of planar sets with irregular boundary"

**Verdict: ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 8.

Final version, 22 December 2026, 10:39 PT.

I derived every step again. All theorems, corollaries, propositions, lemmas and remarks are correct as printed, and all proofs are complete and correct. The fixes concern two points where the text outside of the theorems says a little more than the theorems (I1, I2), three places where one sentence of a proof or of the introduction should be more precise (I3, I4, I7), credit (I5, I6), and a broken link in the PDF (I8).

| | |
|---|---|
| audited `main.tex` | md5 `63446a9d789bf26a578b7b6128eb3eff`, 872 lines, 20 pages; the file in the folder is unchanged at the end of the audit |
| fixes | `code_audit2/fixes.diff` (`patch -p1` inside the paper folder), md5 `c4f4448b182deb6f1f34818f59f70ba4`. The patched copy compiles in three runs without any warning, 20 pages; no number of a statement or of an equation changes |
| optional addition | `code_audit2/optional_cones.diff`, md5 `3e7a4d3e6cd8e92a5fb0dd609f184c78` (apply after `fixes.diff`; 21 pages, no warnings). Section 5; needs a second check |
| controls | `code_audit2/small_checks.py`, `models.py`, `halftone.py`, `transfer_check.py`, each with its output `.txt`. Evidence only; no proof uses them |

I did not open `AUDIT_paper_1.md` or `code_audit1/`. Of the target I read `AUDIT.md` before my own pass, and after it the first section of `audit_hostile_A2.md`, `READY_B.txt` and `paper_addition_B.diff`. I did not open the constructor files or any blind file.

## 1. Statements and proofs

### 1a. Statements without an earlier independent check of the proof

| Statement | Result |
|---|---|
| **Theorem 5.2** (arcs in arbitrary position) | **Complete and correct.** \|det A\| ≥ (5/6)H². (5.7): the norm of F is at most 1/H ≤ 4/M, and 4·2√2 < 12. If m is wrong for ω but k = x₀+Am is not wrong, then exactly one of T(m), T₀(m) is on the side of Ω, so T₀(m) is within 12(1+Λ)/M of the arc in the vertical direction; this gives C(1+Λ) points in each column, C(1+Λ)Mx in the band, and the share C(1+Λ)/L′ of M²xh. B(x/2,2h) ∪ B(2x,2h) covers [x/16,16x], and both bands satisfy the hypotheses (2h ≤ (x/2)², 2x ≤ s, x/2 ≥ N^{−1/2}, M ≤ N). Main term: 5εN²xh/((5/6)H²) = 6εM²xh. Each k belongs to one pair (x₀,m), so the mean over x₀ is a count over ℤ². ln²M ≥ ¼ln²N gives 2.5·10⁻⁴ ≥ 10⁻⁴. In (1) the inequality between the first and the last term does not contain x₀, so positive probability is enough |
| **Corollary 5.3(1)** (cones) | **Complete and correct.** The sets F_n, F′_n are closed because the half-cones are open and depend continuously on p; so no measurability of E is needed. (5.8): the vector y−p′ has normal part t+O(c\|t\|) and tangential part at most c\|t\|, where t = η−g(ξ), and ν(p′) → ν as r₀ → 0. The discs of radius 1/(2N) are disjoint; if \|t\| ≥ 1/(cN), then every point of the disc has its first coordinate outside of F*. The number of these k is o(1)·N²xh because F* has density 1 at 0, and the points with \|t\| < 1/(cN) are C/(cL)·N²xh in number |
| **Corollary 5.3(2)** (sections) | **Complete and correct.** E_n is measurable by Fubini's theorem. The change from the frame (τ,ν) to the frame of the tangent at p₀ costs constants that depend on g′(ξ₀) only |
| **Corollary 5.4** (discs with Σr_i < ∞) | **Correct.** One sentence of the proof is ambiguous, see I3. arcsin(1/10) < 6° and the half-angle of the cone is 26.6°, so the discs with \|p−q_i\| ≥ 10r_i near p miss the cone |
| **Proposition 5.5** (corners in arbitrary position) | **Complete and correct.** MT(m) and m−q differ by O(1), so for points at a distance ≥ 4L ln²N from both axes the quadrants agree and the coordinates agree up to a factor 2. The complement of the quadrant is treated by the symmetry of the square. The factor ¼ comes from ln²M ≥ ¼ln²N |
| **Lemma 6.1** with a general number Z | **Complete and correct**, uniformly in δ ≤ ¼. Order of the constants: C₂, then c₂, then C₁ ≥ 2C₂/c₂. In I₂ the amplitude vanishes for \|ϑ−ϑ₀\| < δ/2, and one integration by parts gives O(1/(Tδ²)) |
| **Proposition 6.2** (cusps without (C2)) | **Complete and correct.** The points of the circle within ρ of a line have length ≤ Cρ^{1/2}. With δ = c₃τ^{2A} the Kτ^{−A} longer cusps exclude at most CKc₃^{1/2}. Z = CN^{2−1/(2A)}, and δ^{3/2} gives (ln N)^{−3A}. The point p₀ depends on N, but not on b |
| **Proposition 8.1** (connected set) | **Complete and correct.** τ_i has period 1 because M₁,…,M_i are integers. For y′ near y and \|x\| ≤ \|y′+σ\| the chain χ(x)χ(y′) = χ(x) ≥ χ(y′+σ) ≥ τ_i(y′+σ) = τ_i(y′) holds, and \|u₁\| > \|u₀\| puts the segment into the interior of E_i*. ‖Θ_i‖_A ≤ B_i²+2B_i, and (B_{i+1}+1)² does not depend on M_{i+1} |

### 1b. Statements from part 2 of the target (second blind reconstruction still running)

| Statement | Result |
|---|---|
| **Theorem 1.4(1)** | **Complete and correct**, for every bounded measurable W with \|W\| > 0. Order of the choices: K, ζ, δ, N; no circularity. Dominated convergence is used for π_N(u) on G_δ, a set of finite measure |
| **Theorem 1.4(2)** | **Complete and correct**; ½·(γ/4) = γ/8. The interval in the definition of ϱ is used with length ≥ δ/2 |
| **Theorem 1.4(3), (4)** | **Complete and correct**; (4) by Proposition 5.1 with ω = b |
| **Proposition 5.1** (averaged form) | **Complete and correct.** Order: θ(λ,Λ,r₀,ζ), then d₀, j₀ (also s, L), then M₀; ε depends on λ, Λ, ζ only. Condition (5.1) is used only for h ≤ ξ₀²/8; the trivial bound is used only for 2^i > 1/(8Λ²θ), and Σ4^{−i} over these i is ≤ CΛ⁴θ². Markov's inequality for each pair gives ζ/10; the expected number of bad pairs is ≤ (ζ/10)#𝒫, so more than half are bad with probability ≤ ζ/5. No independence is used. 3/(3200 ln²2) = 1.95·10⁻³ |
| **(1.4), Theorem 1.5** | **Complete and correct**, for every n ≥ 1. B_{i+1} is determined by θ_i, before M_{i+1} is chosen, because a factor e(mM_{i+1}x₁) with a linear phase does not change ‖·‖_A. Step 3 uses the lemma of Riemann and Lebesgue with the phases 0 and θ_i; 4r = 1/5 < ½. Step 4 needs M_{i+1} > sup\|∂₁θ_i\|, as written |
| **Theorem 1.5, last statement** | **Complete and correct**: at least 2N−1 nonempty columns with at least 2N−1 points each, and Σ_{j≤J}1/j ≥ ln(J+1) |
| **Proposition 1.6** | **Complete and correct**; "large" does not depend on e, since \|e\| cancels |
| Second necessary condition in Section 9 | **correct**: at most (400/3)ε_j ln²N_j pairs are excluded |
| **Proposition 9.1 and the example** | **Complete and correct.** ∫β² = 16/3, (16/3)² = 28.4 > 28. The boxes that the edge crosses are ≤ CK₀ϱ in number because the slope is matched. Discrepancy N^{−ε/(4s)} + N^{−ε/4}. For all pairs with one of the four critical ranges the number is ≤ Cε ln²N |
| **Remark 7.1** | **correct** |

### 1c. Statements that were checked twice before

| Statement | Result |
|---|---|
| Lemma 2.1, Lemma 2.2, Lemma 3.1 | correct; for non-integral m′ see I4 |
| Theorem 1.1 | correct, uniform in b; 16/ln²2 = 33.3 ≤ 34 |
| Corollary 3.2 | correct; after division by N²ℓ₁ℓ₂ the sums are ≤ CK(1+ln(Nℓ₂))/(Nℓ₂), CK ln²N/(Nℓ₁) ≤ CK/L and CKe^{−1/(8ℓ₁)} |
| Proposition 4.2 | correct; for given t₁ at most two integers a, because (9/8)/(3/8) = 3 < 4 |
| Lemma 4.1 | correct. Quadrants: ln(2cos(π/2^{15}))/π = 0.2206, 0.2206² > 1/25. Edges: errors 4L₁+8L₁ and 1/L₂, together 13/L₂; ln(7/6) in all four cases; 0.0490−0.0008 > 0.048 |
| Remark 4.3 | correct |
| Theorem 1.2 | correct; M₀ does not depend on b |
| Theorem 1.3 | correct; the example after (C2) satisfies (C1) with K = 2 |

**Points of `STATUS.md` that a referee should check first:** 1–6 are answered in the tables above, 7 in Section 3 below. No open point is left.

## 2. Issues and exact replacements

All replacements are in `fixes.diff`. Every old text occurs exactly once in the audited file.

### I1 (MINOR): abstract, order of growth

Theorem 1.3 is a lower bound only.

Old: `has Lebesgue constants that grow like a power of $N$.`
New: `has Lebesgue constants that grow at least like a power of $N$.`

### I2 (MINOR): the cones in Corollary 5.3(1) are cones about the normal

The abstract and one sentence in Section 1.2 read as if arbitrary cones were allowed. The sentence in italics in Section 1.2 and the corollary are right. (Arbitrary cones are indeed enough, see the optional addition in Section 5; if it is used, the abstract may stay as it is.)

1. Abstract. Old: `It is enough that $W$ has an interior and an exterior cone at every point of a set of positive length on such an arc.` New: `It is enough that at every point of a set of positive length on such an arc $W$ has an interior and an exterior cone about the normal.`
2. Section 1.2. Old: `In other words, it is enough that $W$ has an interior cone and an exterior cone at these points.` New: `In other words, it is enough that at these points $W$ has an interior cone and an exterior cone whose axis is the normal of the arc.`

### I3 (MINOR): proof of Corollary 5.4, "the other discs"

"The other discs … are finitely many" must refer to the discs with \|p−q_i\| < 10r_i. After the sentence "If \|p−q_i\| is small …" it can be read as "the discs for which \|p−q_i\| is not small", and these can be infinitely many.

Old: `If $\abs{p-q_i}$ is small, then this direction is almost tangential to $\partial D$ at $p$. The other discs $\overline{B(q_i,r_i)}$ are finitely many, and they have a positive distance from $p$.`
New: `If $\abs{p-q_i}$ is small, then this direction is almost tangential to $\partial D$ at $p$; if it is not small, then the distance of $\overline{B(q_i,r_i)}$ from $p$ is not small either. The discs with $\abs{p-q_i}<10r_i$ are finitely many, and $\overline{B(q_i,r_i)}$ has a positive distance from $p$ for each of them.`

### I4 (MINOR): proof of Lemma 2.1(2), m′ need not be an integer

The lemma allows real m′ ≥ 0 and is used with real numbers in (7.4), in the proof of Theorem 1.4(2) and in the proof of Proposition 1.6. The step r+1 ≤ (m′+3)/2 with r = ⌈m′/2⌉ is false for m′ = 2.05 (3 against 2.525). The statement is right: replace m′ by its integral part.

Old: `For (2) let $J>m'+3$. The columns`
New: `For (2) let $J>m'+3$. We may assume that $m'$ is an integer, since otherwise we can replace it by $\lfloor m'\rfloor$. The columns`

### I5 (MINOR, credit): the localization to dyadic boxes is in version 3 of [I]

Version 3 of the companion has the inequality (4.3), even with shifts of the boxes, and the estimate of Proposition 4.2 for quadrants and their complements ("dyadic multiscale localization" and "perturbation of a quadrant"). Section 1.8 mentions version 3 only for Theorem 1.1. Version 4 describes version 3 in its Section 1.6, so this is the place that a reader can find.

Old: `Theorem~\ref{t:corner} is a geometric form of a multiscale perturbation theorem for corners in version~3 of \cite{I}, with a shorter proof and a better constant.`
New: `Theorem~\ref{t:corner} is a geometric form of a multiscale perturbation theorem for corners in version~3 of \cite{I} (see \cite[Section~1.6]{I}), with a shorter proof and a better constant. The inequality \eqref{e:overlap} and Proposition~\ref{p:local} for quadrants are also contained in version~3; matched edges do not occur there.`

### I6 (MINOR, credit): Brandolini 1993

L. Brandolini (Colloq. Math. 65 (1993), 51–59, Theorem 2) proved with stationary phase that the Lebesgue constants of non-convex sets in ℝⁿ with a smooth boundary have the exact order N^{(n−1)/2}, under a condition on the normals. This is earlier than [LRZ], in the same volume as [Tr], and belongs to the paragraph on stationary phase. (Text of the introduction and of Theorem 2 read today; bibliographic data from Crossref.)

1. Section 1.8. Old: `Stationary phase for curved boundary pieces was used by Liflyand, Ramm and Zaslavsky \cite{LRZ}, see also \cite[Section~4.2]{Li}.` New: `Stationary phase was used by Brandolini \cite{Br} for non-convex sets with a smooth boundary, and by Liflyand, Ramm and Zaslavsky \cite{LRZ} for sets with one smooth curved boundary piece; see also \cite[Section~4.2]{Li}.`
2. Bibliography, new first entry: `\bibitem{Br} L.~Brandolini, \emph{Fourier transform of characteristic functions and Lebesgue constants for multiple Fourier series}, Colloq. Math. \textbf{65} (1993), no.~1, 51--59.`

### I7 (MINOR): Section 1.2, what is known without wrong points

For the arc the text cites [LRZ] and [Li, Theorem 1.3] only. As quoted in [Li], these theorems concern dilates without translations, and [Li, Theorem 1.3] is stated for domains. The case of a C² arc without wrong points is contained in [I, Theorem 1.4], too, for all bounded sets W and all translates: near p₀ the point p₀ is exposed for W or for its complement, and the side of the arc in question satisfies the corkscrew condition there.

Old: `If there are no wrong points, then both theorems are known, apart from the constants: Theorem~\ref{t:corner} is contained in \cite[Theorem~1.4]{I}, and for integers $N$ and under mild assumptions it was stated by Travaglini \cite[p.~110]{Tr}; near a clean arc that is sufficiently smooth the norms even grow at least like $N^{1/2}$ \cite{LRZ}, \cite[Theorem~1.3]{Li}.`
New: `If there are no wrong points, then both theorems are contained in \cite[Theorem~1.4]{I}, apart from the constants. In this case Theorem~\ref{t:corner} was stated by Travaglini \cite[p.~110]{Tr}, for integers $N$ and under mild assumptions, and near a clean arc that is sufficiently smooth the norms even grow at least like $N^{1/2}$ \cite{LRZ}, \cite[Theorem~1.3]{Li}.`

### I8 (MINOR): wrong link target in the PDF

The display (N) uses `equation` together with `\tag`. So hyperref creates the target `equation.1.1` twice. The third run still gives four messages "destination with the same identifier (name{equation.1.1}) has been already used", and the links to (1.1) lead to (N). `STATUS.md` says "no warnings". With `equation*` for the display (N) the messages disappear, and the label and all numbers stay the same. (The final version 4 of the companion has one message of the same kind; it is harmless.)

Old: `\begin{equation}\tag{N}\label{e:N}` … `\end{equation}` New: `\begin{equation*}\tag{N}\label{e:N}` … `\end{equation*}`

## 3. Citations

- Quotation of Liflyand (Section 4.2, p. 38): compared word by word, exact. [Li, Theorem 1.3], [Li, Lemma 4.2], [Li, Section 4.2]: compared, used correctly.
- [I], version 4: Theorems 1.4, 1.5, 1.8, 1.10, 1.11 with the sentence that follows it, and Sections 1.4, 1.5(1), 1.6 compared. All are used correctly. In Theorem 1.8 the infimum over all translates is included, as the paper needs it.
- [Ha, Theorems 1.2, 1.3], [NO] (theorem, "indicator function", final remark), [KP] (also for the result of [Ki]), [Leb]: compared with the arXiv versions.
- Crossref: the data of Ha, Ki, KP, Ko, Leb, LRZ, MPS, NO, Tr, Yu agree.
- Not opened by me: [Tr, p. 110] (its statement was compared for version 4 of the companion), [KN, Ch. 2, Theorem 2.5] (the inequality as used is the standard one), the originals of [Yu], [MPS], [Ko], [Ki], [LRZ].
- Search of 22 December 2026 (14 queries on arXiv, 3 on the web; titles and abstracts of the hits): no earlier result on Lebesgue constants of planar sets with cusps or with wrong points of small density, on typical translates, or on bounded sets for which the integral in Theorem 1.5 grows slowly. New find: I6. Burgin and Mao (arXiv:2609.26619) study finite sets with a small norm and do not consider dilates of irregular sets.

## 4. House style

Author line, `pdfauthor`, and the Acknowledgments subsection are as required. No internal words. All 13 entries of the bibliography are cited. The claim of novelty in Section 1.8 is limited by "as far as we know" and agrees with the theorems.

## 5. Optional addition: Corollary 5.3(1) holds for arbitrary cones

`code_audit2/optional_cones.diff` replaces Corollary 5.3(1) by a stronger statement with a complete proof. It needs a second check before it is used.

**Statement.** Let Γ be an arc of class C² with nonzero curvature, W ⊂ ℝ² bounded, and E ⊂ Γ a set of positive outer length. If every p ∈ E is the vertex of two truncated open cones, one contained in W and the other one in ℝ²∖W, then W satisfies (N) with the constant 10⁻⁴. The size, the opening and the directions of the cones may depend on p in an arbitrary way.

So the sentence of the abstract is true as it was printed in draft 1, and the criterion does not mention the normal any more.

**Proof in short.**
1. Countably many closed sets F(e,e′,n) cover E: fixed directions e, e′ that are not tangential, half-angle and radius 1/n. One of them, F, has positive length; let p₀ be a density point.
2. For a point y at the height t ≠ 0 over the arc, on the side of e, the points p(ξ′) of the arc with y ∈ C_n(p(ξ′),e) fill an interval of length ≥ \|t\|/(4n) at a distance ≤ 2n\|t\| from y (measured along the tangent at p₀).
3. If both cones were on the same side of the arc, then a point y over p₀ at a small height would belong to W and to the complement. So they are on opposite sides, and this defines the model Ω.
4. If y is a wrong point, then its interval contains no point of F. So the wrong points at heights ≥ 1/N have their first coordinates in the union of intervals J_k in which the complement of F has at least the proportion c(n) > 0. By Vitali's covering lemma this union has length o(x). The count with the disjoint discs of radius 1/(2N) is the same as in the paper.

The proof of Corollary 5.4 gets one adapted sentence. Part (2) of Corollary 5.3 does not change.

## 6. Preview of the planned Section 7.1 (not part of the verdict on draft 1)

`targets/lattice-lebesgue-general-2/paper_addition_B.diff`, md5 `a9654d969833b17eb75b2313d6ff3db8`: Theorem 7.2 (transfer from typical translates to all translates, if the boundary has upper Minkowski dimension < 2), Corollary 7.3(1)–(4), and the changes in the introduction. I read it line by line as it stands in the diff; I did not open `constructor_B.md`.

**Theorem 7.2 and Corollary 7.3(1)–(4): the proofs are complete and correct.**
- Theorem 7.2: NA⁻¹ = λ(I+F)⁻¹T with ‖F‖ ≤ C/H. For \|p′_m\| ≤ C one has \|p_m−p′_m\| ≤ C/H, and larger p′_m give no points. The excluded set of b″ has measure ≤ λ²·C H^{−γ} ≤ C N^{2κ−γ(1−κ)} → 0 exactly for κ < γ/(2+γ). The bound f(N^κ) uses that f is nondecreasing and λ ≥ N^κ. Nothing depends on b.
- Corollary 7.3(1): f = K ln N for every K. (3): {ϱ < δ} is contained in the set of the hypothesis. (4): empty columns at the beginning only improve the positions of the good columns; the sum from C′N^{1−1/(2A)}+1 to c″N is ≥ c ln N.
- The statement on general sets with interior points agrees with [I, Section 1.4]; Burgin and Mao are described correctly (abstract and introduction compared).

**One sentence to fix (MINOR).** The last sentence of Section 7.1 negates (4) incorrectly: if (N) fails, then thin sections occur at arbitrarily small distances, but not necessarily at all small distances.

Old: `By (4), if \eqref{e:N} fails for a bounded domain $W$ with a regular boundary, then in every direction $\nu\in S^1$ the domain touches its supporting line only with tips that are thinner than every power of the distance from this line.`
New: `By (4), if \eqref{e:N} fails for a bounded domain $W$ with a regular boundary, then for every $\nu\in S^1$ and every $A>0$ there are arbitrarily small $t>0$ for which the section $W\cap\{x:\nu\cdot x=u_-+t\}$ contains no segment of length $t^A$.`

For the merge: the diff applies after `fixes.diff` except for the abstract, which has to be merged by hand; then 22 pages without the optional addition of Section 5, no warnings.
