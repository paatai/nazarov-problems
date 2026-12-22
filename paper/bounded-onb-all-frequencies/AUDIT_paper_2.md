Curated by Paata Ivanisvili

# Paper audit 2: "Bounded orthonormal bases for exponential sums with arbitrary frequencies"

First version 01:34 PT, final version 01:58 PT, 22 December 2026. The report and the folder of the other paper audit were not opened.

- **Audited file:** `main.tex`, md5 `bac6b093a9312d2828c2e441cb6aaf4f` (16 pages), at the start and at the end.
- **Verdict: ACCEPT WITH FIXES. 0 FATAL, 0 MAJOR, 9 MINOR.**
- All proofs were read line by line and re-derived. Every numbered statement is correct as printed, its hypotheses are stated, its proof is complete, and the constants are absolute where the paper says so.
- The nine minor points: one short argument in Lemma 2.1, two wordings (abstract, Remark 4.2), six points of credit and literature. No statement and no number of a statement changes.
- **Fixes:** `code_audit2/fixes.diff` (use `patch -p1` in the folder of the paper). Tested on a copy: 17 pages, three runs, no error, no warning, no overfull or underfull line.
- **Optional, not needed for acceptance (Section 7):** three separate diffs with complete proofs. A: Theorem 4 with the better bounds (k+log K)^{1/2} and C(1+log N)^{1/2} for every Ξ. B: Theorem 3 implies a conjecture of Shiffman (2015) on orthonormal bases of holomorphic sections. C: Theorem 3(b) is sharp in every dimension. They need a second check before they are used.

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

## 7. Optional additions (separate diffs, complete proofs, second check needed)

Each diff applies after `fixes.diff`, in any order and in any combination (all combinations compiled, 17 to 19 pages, no warning). No number of an existing statement changes. The numbers of Theorems 1, 3, 4 and Corollary 5, which the companion paper cites, stay; what it quotes from Theorem 4 stays true.

**A. `optional_A.diff`: better bounds in Theorem 4 for the inner product of L²(3I).**
- (a) C(k+log K)^{1/2} in place of C(Kk)^{1/2}. Proof: put all merged groups on one common interval by modulations, use the functionals of Lemma 5.2 for v_ω = Σ_l ω_l e^{−ic_l x} v_(l) with ω ∈ {1,i,−1,−i}^k, and apply Theorem 3(b). The norms are ≤ (CN)^{1/2}, the Bessel constant is ≤ C4^kK after normalization, and Σ_l|v_(l)(x)| ≤ √2 max_ω|v_ω(x)|. The case k = 1 contains the old part (b).
- (b) C(1+log⁺min{N, diam Ξ/N})^{1/2}, hence C(1+log N)^{1/2} for every Ξ, without the diameter. Proof: a new Lemma 5.3 (|f(x)| ≤ Cn‖f‖_{L²(3I)} up to the distance c/n² outside 3I, by the inequality |h(0)|² ≤ 2ΣRe μ_j‖h‖² for exponential sums on a half-line and Turán's lemma); a new Lemma 7.1 (two parts of Ξ on the two sides of a gap longer than 10N/ε have cosine at most CεN² in L²(3I), by the multipliers of Section 4); then cut at the gaps longer than CN⁵, use the first bound in each part, and orthonormalize symmetrically.
- This also improves the sentence in Section 1.5 on what is known for the weight 1_{3I}.

**B. `optional_B.diff`: new Section 8 with Proposition 8.1 and Theorem 6.** Form (1.6) gives: if finitely many functionals ψ satisfy sup_X|f| ≤ A max|ψ(f)| and Σ|ψ(f)|² ≤ BN‖f‖² on an N-dimensional space of bounded functions, then there is an orthonormal basis bounded by CAB^{1/2}. For H⁰(M, L^k), L a positive line bundle over a compact Kähler manifold, the values at a net of mesh ck^{−1/2} have this property (sub-mean value inequality, Cauchy's estimates, dim H⁰(M, L^k) ≥ ck^m). So these spaces have orthonormal bases that are bounded uniformly in k. Shiffman conjectured this in Contemp. Math. 644 (2015); I found proofs only for projective space (Rudin's problem, F6) and for a proportion less than 1 of the dimension. This may deserve an entry of its own. If B is used, one sentence should be added to the abstract by hand.

**C. `optional_C.diff`: Remark 2.7.** With orthogonal sums of the example, the order ((1+log B)/N)^{1/2} in Theorem 3(b) is best possible for all N ≥ log_5 B, not only for one N.

`code_audit2/checks.py` (output `checks.txt`) contains numerical sanity checks of Lemmas 2.1 and 2.3, of the cut-off function, of the example after Proposition 3.1, and of Lemmas 5.3 and 7.1 of part A. They are evidence only.

## 8. Files (md5)

- `main.tex` (audited): bac6b093a9312d2828c2e441cb6aaf4f
- `code_audit2/fixes.diff`: 999ae9143ef0be5a77772ec02948a431 (gives `main.tex` with md5 df61983cff1f5a52e4b081b9372e1f6a)
- `code_audit2/optional_A.diff`: f4d30b95f61272583ab715fcdbee0f46
- `code_audit2/optional_B.diff`: 5eacaea8796902dcbc50e670771054b7
- `code_audit2/optional_C.diff`: c292360bae4b9f0f1a184f3375e06bfd
- `code_audit2/checks.py`: 1fc2f3dcd469d3093b2040d981d72101

## 9. Cross-check of the optional additions of paper audit 1 (02:14–02:21 PT, 22 December 2026)

Order of the coordinator. Files read: `AUDIT_paper_1.md` (md5 143996844e44aa348addcb55dc776f57), `code_audit1/optional_1.diff` (48906ee1216c91c624636e692f9da24b), `code_audit1/optional_2.diff` (0114d38c6d11c3380996f06b926ca074). I derived every step again. I had found the same statements independently (`optional_A`, `optional_B`, `optional_C`), partly with other proofs. The two diffs apply to the audited text after `code_audit1/fixes.diff`, alone and together in both orders, and compile without warnings (18, 18 and 20 pages).

| Statement | Verdict |
|---|---|
| `optional_1`: Theorem 4(a) with C(k+log K)^{1/2} | **VALID**, no change needed |
| `optional_1`: Lemma `lem:endpoint` (Nikolskii inequality up to c/n² beyond the end points of 3I) | **VALID** |
| `optional_1`: Lemma `lem:biggap` (cross terms ≤ CN²(1/g + e^{−g/N³})) | **VALID** |
| `optional_1`: Theorem 4(b) with C(1+log⁺min{diam Ξ/N, N})^{1/2} | **VALID**, no change needed |
| `optional_2`: Remark 2.7, sharpness for all B ≥ 1 and N ≥ 1+log B | **VALID** |
| `optional_2`: new remark on subspaces of 𝔽ⁿ, with the negative answer to the question of 2014 | **VALID**; not new, see below |
| `optional_2`: Proposition `prop:spaces` (norming set with a Bessel inequality ⇒ bounded orthonormal basis) | **VALID** |
| `optional_2`: Proposition `prop:sections` (holomorphic sections; contains the conjecture of Shiffman) | **VALID** |

**Theorem 4(a).** Lemma 5.2 allows every ℓ ≥ diam Λ_l, so T = (K+41)N may be used for all l, with one ρ and one net 𝒩; n_l ≤ N ≤ T and diam Λ_l ≤ (K+40)N ≤ T. Norm of a functional: |Φ|² ≤ C_4(Σn_l)(Σ‖v_(l)‖²) ≤ C_5N‖v‖². Bessel sum: the mean over ω of |Σω_lc_l|² is Σ|c_l|², because E ω_lω̄_l′ = 0; so the sum is ≤ 4^{k″}C_4T·C‖v‖² ≤ C4^kKN‖v‖², and B = C4^kK, 1+log B ≤ C(k+log K). The number q_0 enters no constant. Norming: a value c can be turned by some ω ∈ {1,i,−1,−i} into the sector |arg| ≤ π/4, hence s_{p,q} ≤ √2 max_ω|Φ|; the tail Σ_{q>q_0}4^{−q}C_Ξ ≤ 1/2 is absorbed; result 4√2.

**Lemma `lem:endpoint`.** W = e^{σy}H(Λ) ⊂ L²(−∞,0) is invariant under D = d/dy, the eigenvalues are σ+iλ with the multiplicities of λ, and Σ_j|g_j(0)|² = 2Re tr D = 2nσ for every orthonormal basis; so |g(0)|² ≤ 2nσ‖g‖². With σ = C′n: the part in 3I gives 2C′n²‖f‖², the part in (2, 2+c_1n^{−2}] gives 2C′c_1S² = S²/8, and the part x−s < −1 has s ≥ 3/2 and gives at most 2C′n²S²∫_{3/2}^∞e^{−C′ns}ds = 2ne^{−3C′n/2}S² ≤ 2e^{−3}S² < S²/8. So S² ≤ (8/3)C′n²‖f‖². (My `optional_A` has the same inequality on a half-line with explicit rational functions; the trace is shorter.)

**Lemma `lem:biggap`.** On ℝ, v·ū = e^{−igx}G_1G_2; the exponents in G_1 and G_2 are ≤ 0, so both are bounded, up to polynomials, in the lower half-plane, where |e^{−igz}| = e^{−gs}. The Poisson majorant at x−is, −1 ≤ x ≤ 2, s ≤ N^{−3}: log M from |t−x| ≤ c_1N^{−2}, and at most log M + CsN·N² from the rest. Contour: two vertical segments ≤ 1/g each, the horizontal one ≤ 3e^{−g/N³}. The bound N²/g is better by a factor N than my Lemma 7.1; numerically the norm of the cross terms is between 0.09 and 0.41 times N²/g.

**Theorem 4(b).** Parts between gaps ≥ R = C_8N⁶ have diameter ≤ R·#Λ_i; the cross terms are ≤ C_7N²(R^{−1}+e^{−R/N³}) ≤ N^{−4}/2; ‖Γ−Id‖ ≤ N^{−3}/2; |(1+t)^{−1/2}−1| ≤ |t| for |t| ≤ 1/2; so the entries of Γ^{−1/2} differ from δ_ij by at most N^{−3}/2, and the bounds on I at most double.

**Remark 2.7.** N_0 ≤ log_5B ≤ N, M = ⌊N/N_0⌋ ≥ N/(2N_0), trace MN_0 ≥ N/2, one projection of norm ≥ (2M)^{−1/2}, a net vector with the factor 7/8. The case B < 5 (an orthonormal basis as family) is right.

**Remark on subspaces.** γ^{−1/2}a_k and B = 1/γ satisfy the hypotheses of Theorem 3(b). Counterexample: the completed family has Σb_k⊗b_k = M·Id, γ = 1/M, max_k|w(k)|² ≥ (7/8)²γ for every unit vector w ∈ W, so the sum is ≥ (49/64)Nγ. *Credit:* the same counterexample, a fine net on the sphere, is on a public web page about this question (reviewed 5 December 2026; found in my search at 01:20 PT). The remark claims no novelty; it should stay so.

**Proposition `prop:sections`.** The linear part of φ is the real part of a holomorphic polynomial, so the frame exists, with constants uniform by compactness. |f| ≤ CS for |z| ≤ rk^{−1/2}; Cauchy's estimates for |z| ≤ (r/2)k^{−1/2}; |e^{−kφ/2}−1| ≤ Cδ². A point q with d(p,q) < r/C lies in the chart, because a path that leaves {|z| < r} meets {|z| = r}. The net gives S ≤ 2max_Y|s|, and disjoint balls give Σ_Y|s(y)|² ≤ Ck^m‖s‖² ≤ (C/c_L)·dim H⁰·‖s‖². The metric of L need not be positive; only the lower bound for the dimension is used. This is more general than my `optional_B`. My searches (01:20–01:55 PT) found no proof of Shiffman's conjecture outside projective space; I agree that a separate literature check is advisable before it is claimed.

**Which text to use.** `optional_1` or `optional_A`, not both; the same for `optional_2` and `optional_B`, `optional_C`. For (b) and for the sections I recommend the versions of audit 1. If the decision is to include the theorem on L²(3I) with an absolute constant (STATUS.md, "Theorem U"), then `optional_1` and `optional_A` are superseded and should be dropped.

**Revision 1** (`main.tex` md5 549b102c60c9370409dd01cd7f608efa) was compared word by word with the audited text: F1–F9 are applied (F6 in the wording of audit 1, which is correct), the other changes are those of audit 1, and nothing else changed. **Confirmed.**

