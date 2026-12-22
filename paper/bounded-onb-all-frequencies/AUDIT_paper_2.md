Curated by Paata Ivanisvili

# Paper audit 2: "Bounded orthonormal bases for exponential sums with arbitrary frequencies"

First version 01:45 PT, 22 December 2026. The report of the other paper audit was not opened.

- **Audited file:** `main.tex`, md5 `bac6b093a9312d2828c2e441cb6aaf4f` (16 pages), at the start and at the end.
- **Verdict: ACCEPT WITH FIXES. 0 FATAL, 0 MAJOR, 9 MINOR.**
- All proofs were read line by line and re-derived. Every numbered statement is correct as printed, its hypotheses are stated, its proof is complete, and the constants are absolute where the paper says so.
- The nine minor points: one short argument in Lemma 2.1, two wordings (abstract, Remark 4.2), six points of credit and literature. No statement and no number of a statement changes.
- **Fixes:** `code_audit2/fixes.diff` (use `patch -p1` in the folder of the paper). Tested on a copy: 17 pages, three runs, no error, no warning, no overfull or underfull line.

## 1. The statements

"Once" in the last column: STATUS.md lists the statement or its proof as covered by at most one earlier check. For each of these I say explicitly: proof complete and correct.

| Statement | Result | Earlier checks |
|---|---|---|
| Theorem 1 (Section 6) | correct, proof complete | twice |
| Theorem 2 (Sections 3, 4) | correct, proof complete; the constant 10 is right: (6/5)(1+π) = 4.97 ≤ 5 | twice |
| Theorem 3(a) | correct, proof complete | twice |
| Theorem 3(b), exponent 1/2 | **proof complete and correct** | once |
| Form (1.6) | correct: (1.5) gives \|a_y\| ≤ B^{1/2}, then (b) with B = 1 | twice |
| Theorem 4(a) | correct, proof complete | twice |
| Theorem 4(b), exponent 1/2 | **proof complete and correct** | once |
| Corollary 5 | correct (k = 2, K = 1) | twice |
| Lemmas 2.1, 2.2 | correct; row sums ≤ (4√2+2)A < 7.66A. One sentence of the proof needs the fix F1 | twice |
| Lemma 2.3 | correct: (a) comparison of tails; (b) 𝒵 ≥ e^{−n/27}, 3/8+1/20−log 2 < −1/4; (c) both integrations by parts are legitimate (θ is C^{1,1}, ∂²ρ = 0 a.e. outside Ω), the right side of (2.6) is ≤ (1+1/27)\|ℓ\|² | twice |
| Lemma 2.4 | correct over ℝ and ℂ: constants 32, 1/16, 96; 1/2−√3·(0.0135)^{1/2} > 1/4 | twice |
| Lemma 2.5 | correct: 48p/k_j < 1/32, m ≥ k/3, −1/96+3072/C_0 = −1/192 | twice |
| Proposition 2.6 | **proof complete and correct**: N2^{−i} ≤ k_i < N2^{−i}+1, 2^σ ≤ N, both cases N ≤ 2B and N > 2B | once |
| Remark 2.7 | **proof complete and correct** | once |
| Remark 2.8 | **proof complete and correct** | once |
| Proposition 3.1 | correct, all six steps, see 2 below | twice |
| Example after Proposition 3.1 | correct: the density is (a/π)(1−N²/(a²t²))^{1/2} and ∫η = N | – |
| Proposition 3.2 | correct: spacing ≥ π/(2a), at most 9 near cells, \|w\| ≤ 1/2 in the far cells, absolute bound for the sum | twice |
| Section 4, (4.1)–(4.6) | correct; the bound C_2 for Σ\|m_j\|² does not depend on the number r of the groups, because the sets A_j are disjoint and have equal length | twice |
| Remark 4.1 | **proof complete and correct** (K > 20 is enough for the separation) | once |
| Remark 4.2 | **proof complete and correct**; one sentence is imprecise (F7) | once |
| (5.1), (5.2) | correct also for multiple frequencies; (5.2) is proved in the text | – |
| Lemma 5.1 | **proof complete and correct**: exponent C_3T\|t\| with T = max(n, ℓ) and no factor that depends on n | once |
| Lemma 5.2 | **proof complete and correct**: (k+1)4^{−k} ≤ 1, at most 4 discs overlap, 2C_3Tρ = 1, constants independent of the number of the functionals | once |

## 2. Points that I tried to break

- **Multiplicities.** A multiple point lies in one group, because groups are cut only at gaps between different points. (4.3) gives the jets of m_j up to the order m(ξ), and the formula for κ_j∗(x^q e^{iξx}) uses exactly the orders q < m(ξ). Turán's lemma for multiple points follows by the approximation in the text, with at most n simple frequencies.
- **Very close or equal frequencies.** No gap enters any constant. The only place where the set itself enters is C_Λ in Lemma 5.2; it changes the number of the functionals and not the constants.
- **One frequency, dimension one.** N = 1 in Theorems 1–4 and in Proposition 2.6 (then σ = 0 and nothing is chosen) and D = 1 in Lemma 2.1 are covered. With one group (r = 1) the sets A_0 and A_1 still exist, because E′ has infinite length on each half-line. diam Ξ = 0 is covered: T = max(n, ℓ) ≥ 1.
- **Vanishing cut-offs and zero vectors.** The density ρ vanishes outside Ω; its gradient is Lipschitz and vanishes there too, so no boundary term is lost in Lemma 2.3(c). Vectors b_z = 0 contribute nothing (ψ″(0) = 0, and the products in (b) run over b_z ≠ 0). In Lemma 2.5 a vector with P_{G_j}b_y = 0 is treated separately.
- **E could be empty.** It is not, by Proposition 3.1(d); Step 5 treats this case separately, so there is no circle.
- **Step 4 of Proposition 3.1.** The mean of V is at most 2ar/π, the Poisson–Herglotz representation gives at least (2r/π)Q(r), so Q(r) ≤ a for every r > 0, and r → 0 gives V(b+iy) ≤ a|y|. Correct, also when α > 0.
- **Step 6.** The comparison function log|F/P| gives a bound for the circular means of V that does not depend on r ≥ N/a; so ∫η ≤ N, not only ≤ CN.
- **Independence of the number of groups.** Theorem 2 uses no factor r; Theorem 4(a) has the factor k^{1/2} only from the Cauchy–Schwarz inequality over the merged groups.
- **Uniformity in ε.** All of Sections 3 and 4 is homogeneous under scaling; ε enters only through a = ε/2.
- **Merging in Section 7.** The end points of a gap between two intervals Q_j are consecutive points of Ξ, so a group that contains points on both sides contains both. The bridged gaps lie in disjoint convex hulls of groups. Correct.

## 3. Citations

Opened and compared: [NOT] (published version p. 530 and arXiv version, both quotations are exact); [LTY] Theorem 1.1; [Pi] Remark 3.7; [KS1] Lemma 3; [KS2]; [Ka]; [BP] (preprint); [CCSW] Theorem 5.2 and Claim 5.4; [AI]; [BE] (Theorem for shift invariant spaces, p ≤ 2; the text proves the case p = 2 with the constant 1); [Ga] Section 9 (marginals of log-concave functions). The use of all of them is correct, except for the points F2, F3 below.

Not opened, only data and standard content: [Ko], [OP] (Theorem 2 of the seminar version seen), [Gar] I.3, [Ra], [Pr], [Tu], [Na] (its Turán lemma seen through two later sources), [Ru] 19.3.

## 4. Issues and replacements

Each old text occurs exactly once in `main.tex`.

**F1 (MINOR, Lemma 2.1).** The reason given for orthogonality does not cover the first column against the column (0,0), which have the same support, and it does not say why "contained in a half" gives orthogonality.
Old: `They are pairwise orthogonal, because of two different supports either both are disjoint or one is contained in a half of the other. So the matrix is orthogonal.`
New: `They are pairwise orthogonal. Indeed, a column $(s,l)$ has mean zero, so it is orthogonal to the first column; and for two different columns $(s,l)$ and $(s',l')$ with $s\le s'$ either the supports are disjoint, or the support of $(s',l')$ is contained in a half of the support of $(s,l)$, where the column $(s,l)$ is constant. So the matrix is orthogonal.`

**F2 (MINOR, Section 1.1).** The arXiv entry has only one version.
Old: `In the first arXiv version (arXiv:0912.3010v1, p.~2) the wording is`
New: `In the arXiv version (arXiv:0912.3010v1, p.~2) the wording is`

**F3 (MINOR, Section 1.4).** "Theorem 3" is the number in the preprint of [BP]; the bibliography gives the journal version, whose numbers are different according to [LTY].
Old: `(a) follows from \cite[Theorem~3]{BP} with the constant $1$:`
New: `(a) follows from \cite{BP} with the constant $1$:`

**F4 (MINOR, Remark 2.7).** The argument with nets is known; credit.
Old: `\emph{The order in $B$.} Let $B\ge5$ and let $N\ge1$ be the integer`
New: `\emph{The order in $B$.} Nets on spheres are used in the same way in \cite[Lemma~3]{KS1} and \cite{KS2}. Let $B\ge5$ and let $N\ge1$ be the integer`

**F5 (MINOR, Section 1.4).** The companion paper [P] treats many clusters only with large gaps, and otherwise two clusters. The sentence claims more.
Old: `for well separated frequencies, and for polynomial clusters that are far from each other or of which all but one have bounded size.`
New: `for well separated frequencies, for polynomial clusters that are far from each other, and for two polynomial clusters of which one has bounded size.`

**F6 (MINOR, Section 1.4 and bibliography).** A closely related subject is missing: uniformly bounded orthonormal bases of finite-dimensional spaces of polynomials and sections (Rudin's problem; Bourgain 1985 and 2016; Shiffman 2015; Marzo and Ortega-Cerdà 2015; two preprints of October 2026 that settle Rudin's problem). A referee will ask for the relation to Theorem 3. New paragraph before `The use of Haar matrices in Section~\ref{ss:absorption} is due to Olevskii;` and six new items in the bibliography; the texts are in `fixes.diff`. The new items change the numbers in the printed bibliography, not the numbers of the statements.

**F7 (MINOR, Remark 4.2).** The gap has the fixed length 2^{j_0}, so it is not long compared with the number of the points in a very large interval around it. What is true and used: the points are sparse at every scale.
Old: `So, if $K$ is large, the gap to the right of $0$ is long compared with the number of the points around it, at every scale.`
New: `So, if $K$ is large, the points of $\Xi_M$ are sparse around the gap to the right of $0$ at every scale: for all $R\ge2^{j_0}$, at most $CR/K$ of them have a distance at most $R$ from this gap.`

**F8 (MINOR, Section 1.4).** The grouping of close frequencies goes back to Vasyunin (1978), as [AI] says; he is also cited on the problem sheet.
Old: `are classical in nonharmonic Fourier analysis and in control theory; see Avdonin and Moran \cite{AM},`
New: `are classical in nonharmonic Fourier analysis and in control theory. To treat a group of close frequencies as a whole is an idea of Vasyunin \cite{Va}; see also Avdonin and Moran \cite{AM},` (and the item `Va`).

**F9 (MINOR, abstract).** The source does not pose a question; it says that such a perturbation would be another approach and that no construction is known in general. The introduction quotes this correctly, the abstract should agree with it.
Old: `Nazarov, Oberlin and Thiele asked for a perturbation of the inner product of $H$ that permits an orthonormal basis of functions with a uniform bound independent of $N$, and they mentioned that they could construct such a basis if the frequencies are well separated or well localized. We prove that such a perturbation always exists:`
New: `Nazarov, Oberlin and Thiele considered perturbations of the inner product of $H$ that permit an orthonormal basis of functions with a uniform bound independent of $N$. They could construct such a basis if the frequencies are well separated or well localized, but not in general. We prove that such a perturbation always exists:`

Remark without a change: some letters have two meanings in different sections (Ψ, ψ, Θ/θ, T, G, D, p). This is not ambiguous where they are used.

## 5. House style

Author line and `pdfauthor` are exactly as required. There is one unnumbered Acknowledgments subsection with exactly the required sentence. No other name of a member of the project, no company, no tool, no e-mail address, no internal word. Abstract and introduction claim nothing beyond the theorems; "existence, not explicit" is said in the abstract and in Section 1.5. The claim of novelty is hedged ("As far as we know").

## 6. Novelty

Searches for: flat orthonormal bases of subspaces, uniformly bounded orthonormal bases of finite-dimensional spaces, bounded Christoffel function and bounded bases, partitions of frequency sets into almost orthogonal clusters, papers that cite [NOT]. I found no earlier proof of Theorems 1–4 and Corollary 5. The nearest results are those in F6 (all for special spaces, by explicit functions), [LTY] (one representation by functions on (0,1), no orthonormal basis), and random bases with a logarithmic loss.
