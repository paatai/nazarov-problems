Curated by Paata Ivanisvili

# Paper audit 1: `paper/riesz-square-function`

"Riesz transforms of measures as sums of square functions", draft 1, 22 pages. Problems N037, N041, N045, N050, N056.
VERSION: FINAL, 22 December 2026, 04:16 PT (work from 03:35 PT).

| file | md5 |
|---|---|
| `main.tex` audited, at the start and at the end | 915cce38f10b568d82267c5c3ea8d36e |
| `main.pdf` audited | 5ef306340b3e391224c3d0a110c89852 |
| `code_audit1/fixes.diff` | 3d22eacf0062bbad15d3a0b117fdd478 |

`main.tex` was not changed. `AUDIT_paper_2.md` did not exist when this report was saved, and I have seen nothing of it.

# 0. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 1 (status of the problems, not mathematics), MINOR 7.**

- Every proof in Sections 2–10 was read line by line and re-derived. **All proofs are complete and correct**, including the parts that `STATUS.md` marks as "new" (never checked before) and those with fewer than two checks. The finite checks for the good pairs were recomputed independently.
- The one false sentence in the paper is a remark, the last sentence of Section 1.8 (m1). No theorem depends on it.
- M1: the abstract and Sections 1.4 and 1.8 call all pairs that are not good open. This was right when the draft was written. In the meantime the target `riesz-null-forms-integer` proves the same theorems for many of these pairs (all s ≤ 13 in every dimension, all d ≤ 50), and both checks of that target are positive. Before the paper is released, either the larger range has to be included or the wording has to be changed. `fixes.diff` contains a wording that is true in both cases.

# 1. Issues, with exact replacements

All 11 replacements are in `code_audit1/fixes.diff` (usable with `patch -p1` in the paper folder). Each old text occurs exactly once. All of them together were tested on a copy: three runs, no error, no warning, no overfull or underfull box, no undefined reference, 22 pages.

## MAJOR

**M1. Pairs that are called open (abstract, Section 1.4, Section 1.8).** For the pairs that are not good the text says "remain open". According to `targets/riesz-null-forms-integer/` (hostile audits A and A2 and blind reconstructions A and A2: VALID, up to one missing hypothesis s′−j < d that is supplied there) the results of the paper hold also for 1 < s ≤ 13 and every d > s, for all s ∈ (1,d) if d ≤ 50, and for some further rectangles; the kernel is B_x plus a kernel with vertex sum 0. So the sentences would be wrong as statements about what is known to the author. *Decision for the coordinator:*
 (a) include the larger range (see Section 7 of this report: I checked that Sections 5–9 of the paper use only three properties of the kernel), or
 (b) release this version with the following wording, which is true in any case.

| | old | new |
|---|---|---|
| M1a, abstract | "the form takes negative values, and the statements above remain open, except for the last one." | "the form takes negative values, and this paper contains no new result; except for the last one, the statements above are open in the literature for these pairs." |
| M1b, Section 1.4 | "For $d\ge12$ both remain open for the non-integer $s$ with $s_d<s<d-s_d$." | "For $d\ge12$ the non-integer $s$ with $s_d<s<d-s_d$ are not covered by this theorem; for them both are open in the literature." |
| M1c, Section 1.8 | "If $s$ is not an integer, these questions remain open. If $s=n$" | "If $s$ is not an integer, these questions and the intermediate problem of \cite[p.~3]{JN16} mentioned after Theorem~\ref{thm:wolff} are open in the literature. If $s=n$" |
| M1d, Section 1.8 | "but (b) and (c) in Theorem~\ref{thm:integer} remain open: (b) for sets" | "but (b) and (c) in Theorem~\ref{thm:integer} are open in the literature: (b) for sets" |

M1c also names the question of problem N056 for the pairs that are not good; the draft did not say that it is not answered for them.

## MINOR

**m1. The last sentence of Section 1.8 is false as it stands (required).** "It is open whether one can obtain in this way, for all $1<s<d$, a form that is non-negative for every $x$." This is trivially possible: the kernel 2(s−1)K(x−y)·K(x−z) differs from B_x(y,z) by a sum of functions that change sign under the exchange of x and y or of x and z, namely the two fractions in (1.2) and (s−1)[K(y−x)·K(y−z)−K(x−y)·K(x−z)], (s−1)[K(z−x)·K(z−y)−K(x−y)·K(x−z)]; and its form is 2(s−1)|K∗μ(x)|² ≥ 0. What is meant is a form that controls the square functions of all degrees.
*New:* "For example, one obtains in this way the kernel $2(s-1)K(x-y)\cdot K(x-z)$, whose form $2(s-1)|K*\mu(x)|^2$ is non-negative but of no use here. What is needed is a form as in \eqref{eq:mellin} with multipliers that are positive for $\tau\ne0$ and satisfy lower bounds as in Lemma~\ref{lem:size}. This paper does not decide for which of the remaining pairs such a form exists."
(With the results of the target named in M1 the answer is known in part: yes for s ≤ 13 or d ≤ 50, no for s ≥ 62, d−s ≥ 36 and for s ≥ 32, d−s ≥ 60.)

**m2. The question behind Theorem 1.4(c) (N045) is not stated.** Section 1.1 states the questions of N041, N050 and, through Section 1.6, N037, and Section 1.4 the one of N056. The qualitative question appears nowhere, although (c) answers it. *Insert* after the quotation from \cite[p.~3]{JN16}: "A qualitative form of the conjecture says that $R^s_\mu$ is not bounded on $L^2(\mu)$ if $s\notin\Z$ and $\mu\ne0$ is a measure without atoms with $\cH^s(\supp\mu)<\infty$. This is known for $0<s<1$ \cite{MPV05,Pra04} and for $d-1<s<d$ \cite{ENV14}; for $s\in(1,d-1)\setminus\Z$ it ``remains an open problem'' \cite[p.~4]{JN19}."

**m3. Section 1.8 names only the first integer pair that is not good.** *Old:* "The first such pair is $n=6$, $d=12$." *New:* "By Corollary~\ref{cor:pairs}(d) the integer pairs in question are $n=6$ for $d=12$, $5\le n\le d-5$ for $13\le d\le15$, and $4\le n\le d-4$ for $d\ge16$." (Recomputed from Corollary 1.3(d) and, for d ≤ 300, numerically.)

**m4. Section 1.5, "is known for all integers $n$".** For 2 ≤ n ≤ d−2 this rests on an unrefereed text; Section 1.1 says so, this sentence does not. *New:* "… whether $(n,d)$ is good or not; for $2\le n\le d-2$ this is the result of the unrefereed preprint \cite{UR26}, see Section~\ref{ss:questions}."

**m5. Proof of Proposition 5.2, "The limit is $(M_{lm})_{l,m}$".** One clause is missing. *New:* "The limit is $(M_{lm})_{l,m}$, because $M^\eps_{lm}\to M_{lm}$ pointwise and $b_l>0$ on $\R\setminus\{0\}$ by Theorem~\ref{thm:sign}; and the squares …"

**m6. Quotation from [20, p. 3].** The source has the misprint "condion", which the draft corrects silently. *New:* "the Wolff energy [condition \eqref{eq:wolffcond}]", with the bracket around the corrected word.

**m7. Credit: Farag's second paper.** For the change of sign of the symmetrized kernels the draft cites \cite{Far99} for integers s > 1. For all real s > 1 and every L^k norm this is Theorem 12 of H. M. Farag, Pacific J. Math. 196 (2000), no. 2, 317–339 (read in full text; data compared with Crossref). *New:* "Farag proved a corresponding statement for every $L^k$ norm, first for integers $s>1$ \cite{Far99} and then for all real $s>1$ \cite[Theorem~12]{Far00}." and the new entry in the bibliography. The numbers of the later entries grow by one; `STATUS.md` quotes [34] and [39] by number.

# 2. Statement by statement

H, B, T: hostile audit, blind reconstruction, third reading, as in `STATUS.md`. "Correct" means: I derived every step again and found the proof complete.

| Statement | Earlier checks | Verdict | What was checked |
|---|---|---|---|
| Theorem 1.1, (1.4) | H, B, T | correct | bound of the four terms by products of two different p^{−s}, q^{−s}, r^{−s}; antisymmetry of each fraction; absolute convergence for each fixed x |
| Lemma 2.1 | H, B, T | correct | (2.3); 1−y·∇_y kills linear functions, so (2.4); s > 1 in (2.5); r ≤ 4p in the region (2.1); K(y)−K(z) for r ≤ p/(2e) and otherwise |
| End of Section 2 (B_x changes sign) | none | correct | both limits: s+1 = 2+(s−1), and −(s²−s+2)/2 = −s(s−1)/2−1 |
| Lemma 3.1 | H, B, T | correct | Step 1: ranges of a₁, a₂, a₁+a₂, translates in (3.4), the product of the three γ; Step 2: size of n_l at ±∞; Step 3: continuation for l ≥ 1 (simple pole for l = 1) and for l = 0 with −σ(S)/(1+ζ); quadrature test, Section 5 |
| (1.5), last part of Theorem 1.1 | H, B, T | correct | H ∈ L¹∩L², Schur test, factor 1/2π, evenness, uniform bound; a second numerical test in Section 5 |
| (3.7) and the sentence after it | none | correct | residue at l = 1; without the fractions the multiplier is −(1+ζ)c₀K_l(ζ), which gives (c₀/π)(τ Im k_l−Re k_l), and k_l(0) > 0 for l ≥ 2 |
| Lemmas 4.1, 4.2, Proposition 4.3 | H, T (B in part) | correct | a+M, a+M′, a+M+M′; Chebyshev's inequality; s₀ > 3: the two intervals of length (s₀−3)/2 and (s₀+1)/2 and their order; the strict inequality at the end |
| Proposition 4.4, Theorem 1.2 | H, B, T | correct | Θ₀ ∈ (π,2π); test density; b₀(0) = 0; weights ¼+¼ |
| Corollary 1.3 | (a), (b), (d) H, B, T; (c) H, T | correct | all closed forms; monotonicity in s and in d; the list in (d) |
| Lemma 4.5 | H, B, T | correct | Stirling: Θ_l = MM′/η+O(η^{−2}), the constant and linear terms cancel; order τ² for l ≥ 2 and l = 0, order τ⁴ if equality holds in (1.6) (needs that ψ‴/ψ′ decreases, proved as in Lemma 4.2) |
| (5.2), Proposition 5.1 | H, T | correct | U_δ is invariant, E_δ has ½ ≤ p/q ≤ 2; both error terms |
| Proposition 5.2 | H, T | correct | mollification up to {y = z}, average of \|y−z+v−w\|^{1−s}; limit in ⊕L²(b_l dτ) (m5) |
| Proposition 5.3 | H, B, T | correct | orders of vanishing of φ~ against Lemma 4.5; truncation error for g^♯ |
| Lemma 6.1 | H, B, T | correct | α′ = 0 by positivity; algebra and Stone–Weierstrass; no atoms; composition of the two dilations is z ↦ z+(1−λ^{−1})(y′−y) |
| Lemma 6.2 | H, B, T | correct | uniform convergence for compact (y,t); excluding a point mass needs s > ½ only |
| **Proposition 6.3** (this form) | **none** | **correct** | finiteness of W_δ; both domination steps (constants C₁, C₂ independent of A); measurability; normal pairs: (i)–(iii) of Lemma 6.2 for r ≥ Nδ; scales t ≥ r/N ≥ δ |
| Theorem 1.4(a) | H, B, T | correct | |
| Proposition 6.4 | H, T | correct | exponents 2^{j−k} and 2^{−\|j−k\|}; dominated convergence in (5.3), also for (5.4) |
| **Proposition 6.5** and Remark 1.5 | **none** | **correct** | the case ∫W^μ dμ = ∞ by (a); Fatou in (5.10); the first term of (6.3) is a tail of a convergent integral |
| Sentence before Proposition 6.5 (surface measures) | none | correct | the density of the error on an s-plane is a two-point integral c(s) in the plane, independent of d; for d = s+1 the pair is good, and (5.5) with b₀ > 0 gives c(s) > 0; numerically c(2) = 28.6908 |
| Lemma 7.1, Theorem 1.4(b) | H, B, T | correct | constant 2^s |
| **Theorem 1.4(c)** without "finite" | **none** | **correct** | exhaustion by cubes; Lemma 7.2 with [27, Theorem 6.9(1)] |
| Lemma 7.3, Theorem 1.4(d) | H, T | correct | F̂ integrable, F = O(\|x\|^{s−2d}), sign and scaling of ∫K(x−y)·F(x)dx = χ(y); Wolff's inequality with p = 3/2, αp = d−s |
| Theorem A, Proposition 8.1, Theorem 1.6(c) | H, B, T | correct | normalization of β and D against [23, (2.2), Theorem 3.2]; overlap of the balls AB_Q |
| Theorem 1.6(a), first proof | H, B, T | correct | cube of side 4r(B); lower bound only for r ≤ r(B) |
| Theorem B | quoted | correct quotation | [11, Theorem 2.11, U)]: μ(B₁) ≤ c(n)(ε̄_β+b+M)+Γ, Remark 2.2 for ε̄_β = 0, density (2.11) with closed balls of radius r_x/50; linear in b+M, which the proof of Lemma 8.2 needs |
| Lemma 8.2 | H, T | correct | choice of κ and r_∗; θ > κ on (ϱ(x),2R]; ϱ(x) ≤ R/50 so r_z ≤ ½; b = 2^nκ; final contradiction |
| Theorem 1.6(b) | H, B, T | correct | unbounded E by Fatou; densities 1 and 2^n in the normalization of [27]; [2, Theorem 1.1] |
| Remark 8.3 | none | correct | (1) for every power p; (2) agrees with [23, Section 1.6] |
| Section 8.3 with Lemma 8.4 | H, B, T; auxiliary plane: none | correct | auxiliary plane for bounded E: bβ for t ≤ D, D ≤ t ≤ 2D/ε and t ≥ 2D/ε; [43] assumes AD-regularity for all r > 0, as the text says; compactness; Fubini in (y,r) |
| Theorem 1.7 | H, T | correct | Theorem C in the form of [12, (5.3)] |
| Section 10 | H | correct | k_l, b_l for s = d−1; Δ(e^tf); boundary terms at ±∞; constant d/((d−2)²σ(S)), also numerically |

# 3. The five sheets

| Sheet | Question | Answer in the paper | Remark |
|---|---|---|---|
| N041 | necessity of the Wolff condition for non-integer s; comparison of the capacities | Theorem 1.4(a), (b), (d) for good pairs | exact; range and remaining pairs as on the sheet |
| N045 | R^s_μ unbounded if H^s(supp μ) < ∞, s ∉ ℤ | Theorem 1.4(c) and the end of (d) | exact; state the question (m2) |
| N050 | H^n(E) < ∞ and R^n bounded imply rectifiability | Theorem 1.6(b) | exact; Section 1.8 says that only sets with vanishing lower density remain |
| N037 | geometric criterion, also of curvature type | Theorem 1.6(c) (Jones energy) and Theorem 1.7 | exact; the sufficiency in (c) is credited to Girela-Sarrión |
| N056 | all homogeneous odd kernels imply the Wolff condition | paragraph after Theorem 1.4 | exact for good pairs; the other pairs are named by M1c |

The paper says which pairs are not covered: abstract, Sections 1.4 and 1.8. With m3 the integer pairs are listed completely.

# 4. Sources

Read in the original (arXiv version, or full text where there is none) and compared with the text, hypotheses and numbering included; all quotations are exact except for m6:
[12] Corollary 11.4, the end and the first remark of Section 11 (growth from a bounded potential), Section 5; [13] p. 2, Section 22; [22] Theorem 1.1, Theorem 4.1, Lemmas 3.5, 3.6, C.2; [20] p. 3, Section 2.3, the scheme of the proof; [21] Section 1.2, p. 4, Lemma A.2, Appendix A; [23] Section 1.1 (name of the conjecture), Theorems 1.1–1.3, 3.1, 3.2, Theorem D, (2.2), Section 1.6, the sentence on the Riesz transform question; [24]; [26] (its arXiv version: main theorem, change of sign for s > 1, growth); [30] Theorem 1.1 and the sentence on the problem of Guy David; [29]; [6] Theorem 1.1, p. 3; [34] Main Lemma 2.1 with its proof (the codimension is not used); [11]; [2] Theorems 1.1, 7.1; [43]; [44] Section 4; [7] Theorem 1.2; [16] through [23, Theorem D]; [39] Theorem 1.3 and its plan (the description of the method in Section 1.7 is fair); abstracts of [4], [5], [14], [15], [18], [19]; a review of [3].
*Credit.* Mateu–Prat–Verdera: 0 < s < 1, sufficiency for all s, the conjecture. Mayboroda–Volberg: square function implies rectifiability. Eiderman–Nazarov–Volberg: capacities from below, qualitative theorem for d−1 < s < d. Jaye–Nazarov–Volberg: exponential potential. Jaye–Nazarov–Reguera–Tolsa: the conjecture for d−1 < s < d, the capacity inequality there, Lemma 7.1. Dąbrowski–Tolsa: Theorem 1.6(c) for n = d−1. Entry [39]: Theorem 1.6(a) for 2 ≤ n ≤ d−2, marked as unrefereed. All of this is stated correctly.
*Not available to me in full text:* [1], [3], [8]–[10], [17], [27], [35], [36], [45]; their statements are quoted through the papers named in the text, or are textbook facts. The page of [37] agrees with the sheet N037. The other entries are cited for history; for them I compared only the bibliographic data.
*Bibliography:* compared with Crossref and arXiv; no wrong data. For [9], [32], [35], [38] Crossref has no usable title.

# 5. Numerical tests (evidence only; the proofs do not use them)

| Script | Content | Result |
|---|---|---|
| `multipliers.py` | Lemma 3.1 against direct quadrature of the kernel (120 values) | largest relative error 5·10⁻⁴ |
| | b_l > 0 for d = 3, …, 11, 79 values of s each, l ≤ 40, 10⁻³ ≤ τ ≤ 300 | positive |
| | 4000 random pairs with d ≤ 40: sign of min b_l against (1.6) | no mismatch |
| | s_12, …, s_16 = 5.354713, 4.584709, 4.276030, 4.083648, 3.947502; list of Corollary 1.3(d) for all d ≤ 300 | as in the paper |
| | −D₁₁(11/2) = 0.104806, D₁₂(6) = 0.016167; limits in Lemma 4.5, also the order τ⁴ for s = s_12 | as in the paper |
| `plane_constant.py` | (5.3), (5.5) and (1.3) together, for H² on a plane in ℝ^d, d = 3, 4, 5, 7, 11 | direct 28.69076; sums 28.69135 to 28.69137 |
| `extra_checks.py` | (1.5) for the unit ball and x = 0, six pairs, among them (6,12); the formula of Section 10 for d = 3, 4, 6 | equal to 8 digits |

# 6. Novelty and house style

*Novelty.* Searches on arXiv (titles and abstracts, until 21 December 2026), DataCite and Crossref for the Wolff energy with Riesz transforms, the Mateu–Prat–Verdera conjecture, symmetrization of Riesz kernels, rectifiability and Riesz transforms since June 2026: nothing beyond the entries of the paper, except m7. The sentence "As far as we know, the following is new" is right in all its parts.
*House style.* Author line and pdfauthor correct; one unnumbered subsection Acknowledgments with the prescribed sentence, which occurs once; no other product, company or assistant, no e-mail address; no internal jargon; the abstract claims nothing beyond the theorems.

# 7. If the larger range is included

I read Sections 5–9 again with a general kernel in place of (1.2). They use only the following, so the insertion plan in `STATUS.md` is right.
1. B is a continuous function of the three distances, symmetric in y and z, and its sum over the three vertices is c_B times K(x−y)·K(x−z)+K(y−x)·K(y−z)+K(z−x)·K(z−y), c_B > 0. (Proposition 5.1: the integral over the invariant set U_δ is one third of the integral of the vertex sum. Then 2(s−1) becomes c_B in (1.4), (5.3), (6.5), Theorem 1.7(a).)
2. |B_x(y,z)| ≤ C·M^{−s−1}·m^{1−s}, M and m the largest and the smallest of the three distances; this is (2.1) and (2.2) together. (Used in (5.2), on E_δ, in Proposition 5.2 for |y−x|, |z−x| ≥ δ/2, and in Proposition 6.4.)
3. (1.5) with even, continuous, bounded b_l, with b_l(τ) ≥ c_lτ² for |τ| ≤ 1 (b₁ ≥ c₁ there; b₀ ≥ c₀τ⁴ is enough) and at most polynomial decay of b_l from below. (Used only in Propositions 5.2 and 5.3.)
Sections 6 (except Proposition 6.4), 7 and 8 do not contain the kernel. To change: the definition of "good" (end of Section 1.3), the lists in Theorem 1.6 and Section 1.5, the abstract, the paragraph after Theorem 1.4, Section 1.8, and Theorem 1.7, where the kernel is then the one of the pair (s,d) and not (1.2). Theorems 1.1, 1.2 and Corollary 1.3 stay as they are.

# 8. Suggestion (no fix needed)

The earlier proofs for d−1 < s < d use a maximum principle for the Riesz transform that is not available for s < d−1; [24] says this. One sentence in Section 1.7 would explain to the reader why the range d−1 < s < d was special and that no such principle is used here.
