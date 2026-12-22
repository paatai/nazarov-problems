Curated by Paata Ivanisvili

# Paper audit 2 — `paper/local-asymmetry-sharp/main.tex`

**Part 1: the printed version.** Audited file: `main.tex`, md5 `49ae6c610f3512c3ea1f46b71236440a` (at the start 15:31 PT and at the end 16:05 PT; it did not change).
Part 1 was written before any file of the other paper audit was opened. Part 2 ("Merged text") is at the end.

## Verdict on the printed version: ACCEPT WITH FIXES

FATAL: 0. MAJOR: 1. MINOR: 8.

Every theorem, lemma and corollary is correct as printed, and I found no gap in a proof. The one MAJOR issue is not an error in a proof. Section 1.7 says that it is not known whether Theorem C is sharp;
that sentence is false. The logarithm in Theorem C can be replaced by its square, with a proof of the same length as the printed one.

`code_audit2/fixes.diff` (md5 `17d72ee55142b90ec8e0e68c7666dffa`; 25 replacements, built by `make_fixes.py`, which checks that each old text occurs exactly once) applies with `patch -p1` in the paper folder. The result compiles in three runs
without warnings, undefined references or overfull/underfull boxes (20 pages).

**The audited file does not contain the two extensions.** `targets/local-asymmetry-sharp/AUDIT.md` (15:36 PT) says that the paper "contains both extensions". For md5 49ae6c61... this is not so: there is no log² bound, no combinatorial lemma, no
citation of Balister et al., and no statement for measurable coefficients. `STATUS.md` of the paper says this correctly. The sheet of N083 states the log² bound, so sheet and paper disagree until M1 is applied.

## Issues

### M1 (MAJOR). Section 1.7: Theorem C is not sharp, and this is easy to prove
Old text: "We do not know whether Theorem~\ref{thm:C} is sharp when $R\sqrt\lambda\to\infty$." The bound of Theorem C holds with 1 + (log min(R√λ, log λ))² in place of 1 + log min(R√λ, log λ). My derivation (made from the printed Lemmas 6.3 and 6.4 only):

Assume a_p ≤ a_* for all zeros in B(x, R/2). Take J ≥ c_g κ² points y_j in B(x, R/4) at mutual distances ≥ 14 λ^(-1/2), and the path of Lemma 6.4 from each of them, N = ⌊κ/4⌋ − 7 steps. Let A_Q be the number of paths through the cell Q.
1. Lemma 6.4(iii), summed over j: Σ_Q A_Q/a_Q ≤ 4Jℓ_max/c_0. By Cauchy–Schwarz (Σ A_Q^(1/2))² ≤ (4Jℓ_max/c_0) Σ a_Q.
2. Let A_{Q,k} count the paths that meet Q at a step in [2^k, 2^(k+1)). Then Σ_Q A_{Q,k} = 2^k J, Σ_k A_{Q,k} ≤ A_Q, and A_{Q,k} ≤ C_g 4^k by (F3). So Σ_k 2^(-k) A_{Q,k} ≤ C_g A_Q^(1/2), and Σ_Q A_Q^(1/2) ≥ c_g J log κ.
3. Hence Σ a_Q ≥ c_g J (log κ)²/ℓ_max ≥ c_g κ² (log κ)²/log λ. In the first case of the proof use (log κ)² ≤ κ ≤ (log λ)^(1/3). The threshold κ ≥ 128 need not be changed.

Step 2 is, for spanning trees of the square grid, the lower bound in Theorem 4 (d = 2, γ = 1/2) of Balister et al., *River landscapes and optimal channel networks*, PNAS 115 (2018) 6548–6553. I read the statement there: the minimum of Σ A_v^(1/2) is of order n² log n.
It must be cited. The counting cannot give more than log²: for the dyadic drainage tree `check_counting.py` finds L Σa/(κ² log² κ) between 1.36 and 1.12 for κ = 8, ..., 1024.

Replacement (17 places, all in `fixes.diff`): abstract; Theorem C; Corollary D(i), where e^(C/b) becomes e^(√(C/b)); end of Section 1.5; credit in Section 1.6; Section 1.7; statement and proof of Proposition 6.5; Section 6.4; Section 6.5(i); Remark 6.6; new item [BBB].
If Theorem C is to stay as printed, the least that has to be done is to replace the sentence quoted above by: "Theorem~\ref{thm:C} is not sharp when $R\sqrt\lambda\to\infty$; the best possible bound is not known."

### Minor issues (exact texts; all are in `fixes.diff`)
- **m1. What is not answered (Section 1.7).** The abstract says that a question about the scale is answered. This is right for the two questions quoted in Section 1.1. The title question of NPS Section 7.2 ("At which scale does quasisymmetry break?") is a different one and stays open; the paper should say so.
  After "Its order as a function of $c$ is not known." add: "In particular, we do not answer the question in the title of \cite[\S7.2]{NPS}, at which scale quasi-symmetry breaks, that is, from which radii on the ratio is bounded from below by a positive constant. On the round sphere such a bound fails for certain radii $c_n/n$ with $c_n\to\infty$ \cite[Corollary~D]{Iv}."
- **m2. Credit (Section 1.6).** The announcements of Logunov and Nazarov go back to 2022, and nothing is known about their relation to Theorem A either.
  Old: "Lecture abstracts of Logunov (for instance, ... 16 April 2024) announce joint work with Nazarov ... how it is related to Theorem~\ref{thm:C}." New: "Lecture abstracts of Logunov since 2022 (``Sign of eigenfunctions'', University of Zurich, 2 December 2022; ``Sign of Laplace eigenfunctions'', MIT PDE/Analysis Seminar, 16 April 2024) announce joint work in progress with Nazarov on the distribution of the sign, and the second one names the question of \cite{NPS} at which scale quasi-symmetry breaks down. We have not seen this work, and we do not know how it is related to Theorems~\ref{thm:A} and~\ref{thm:C}."
- **m3. Openness is stated as a fact (Sections 1.3 and 1.7).** "but it is not known whether such a factorization exists." → "but, as far as we know, it is open whether such a factorization exists."; "Our proofs avoid the question, and it remains open; its application" → "Our proofs avoid the question. As far as we know, it is open; its application".
- **m4. Section 1.4.** "the half-plane $\{\Re G>0\}$ has to be replaced by a sector" → "is replaced by a sector". It does not have to be: see "Independent derivation" below, where the half-plane is kept.
- **m5. Unused generality (Section 7).** All lemmas are proved for arbitrary K, but only K = 2 is used. Either fix K = 2 or draw the conclusion. I propose the conclusion as Remark 7.6: the last proof uses only that Ψ is quasiregular, so |{|z| < 1/4, u > 0}| ≥ c(K)/log(3 + β_u) for every nonconstant K-quasiregular Ψ = u + iv in the disc with u(0) = 0.
  I checked the constants: Lemma 7.5 with r = l = 1/8 and Lemma 7.2 with R = 3/4, τ = 1/6 are stated for every K.
- **m6.** log⁺ is used in Remark 6.6 and Section 7 and never defined. Add to Section 2.1: ", and $\log^+t=\max\{\log t,0\}$ for $t\ge0$."
- **m7.** (Q3) has no reference, unlike (Q1) and (Q2). Insert "\emph{Analytic properties} \cite[Ch.~II]{Ahl}." after "\item[(Q3)]".
- **m8.** [Iv]: "companion paper, 2026, in this repository (\texttt{paper/quasisymmetry-scale})." → "companion paper, 2026." A reader of the paper has no repository, and the other papers of the project use the short form.

## Line-by-line check
Every numbered statement was rederived. `check_constants.py` rechecks 41 explicit constants, radii and inclusions in exact or 30-digit arithmetic; all pass.

| Item | Result | Points checked |
|---|---|---|
| Lemma 2.1, (2.3) | correct | conjugate system, ∂̄w = b w̄ with b = ∂̄ log φ, constant μ; residual 10⁻⁸ in `check_similarity.py` |
| Lemma 2.2 | correct | ∣s∣ ≤ ½ from the rearrangement bound 2π; both sides of w b₁ = b w̄ vanish at zeros of w; numerically G = e^(−s)w has no negative Fourier modes, also for ∣∇ log φ∣ = ½ |
| (2.4)–(2.7), unique continuation | correct | π/3 + ½ < π/2; ŵ ≢ 0 whenever u ≢ 0 |
| Lemma 2.3 | correct | scaling of φ, u, v; Caccioppoli with slope 8; D(z,1/8) ⊂ D(0,5/8) |
| Lemma 3.1 | correct | both cases of (a); the full circle in (b), (c) |
| Lemma 3.2 | correct | m ≥ M/(16π); contradiction constant 0.016 < 1/(8π); choice of ϱ_j; k + 1 annuli |
| Lemmas 3.3, 3.4 | correct | 16/19, Harnack factors 2 and 5, 80 + 24π < 160; Bernstein–Walsh step |
| Lemma 4.1, Proposition 4.2, Lemma 4.3 | correct | Green function gradient ≤ 1/(π∣z−ξ∣); 4/15 ≤ ½ |
| Theorem B, (1.4) | correct | radii 3/4, 3/8, 3/16; log(3+β) ≤ 3 log β* |
| (F1)–(F4) | correct | Lebesgue number; j₀,₁²/16 = 0.361 < ½; 4√2 < 6. (F2) is NPS (1.6) and Theorem 4.1, proved there for smooth surfaces |
| Lemma 5.1, Theorem A | correct | four doublings; Λ; disjointness of the discs in Case 2 |
| Lemma 6.1 | correct | r₁ − r₀ ≥ 3/32; 1/32 ≤ r₀/2; 3√2/5 < 1 |
| Lemma 6.2 | correct | 1536 steps; e^(5/2); α = log(4/3)/log 18; 26t < 1/64; ¾ + 34t < 1 |
| Lemmas 6.3, 6.4, Proposition 6.5 | correct | overlap by (F3); 6.5 + N < κ/4; n ≥ ρ/2; log(κ/64) ≥ (log κ)/7 |
| Theorem C, Corollary D, Remark 6.6 | correct | R_* ≤ R/2 or not; n_i = 1 allowed; (c/n)√λ_n between c and √2 c |
| (7.1), (7.2), Lemmas 7.1–7.3 | correct | averaging of log∣ξ−iy∣; pseudohyperbolic radii θ₁, θ₂, θ'; Chebyshev on an interval of length d₀ |
| Lemma 7.4 | correct | generic level; S_i open; paths leave compact sets; Y in D(P,4ρ) with p = 2ν; the bound (7.5) does not depend on x₁, x₂, x₃ |
| Lemma 7.5, second proof of Theorem B | correct | c₂l²/a = l/(20ρ); at least l/(20ρ) doublings; ¼ < 1, 5/8 = (1−1/6)·¾ |

## Independent derivation of Theorem B (compared with the paper)
Route: work with w = φu + iv/φ itself and keep the half-plane, since {F > 0} = {Re w > 0} exactly. No holomorphic G and no sector enter the area estimate, and only the non-monotone characteristic ω is used.

*One annulus.* Let w ≠ 0 on |z| = R, let ω(R) ≤ M and ω(r) ≥ M/2 for almost every r in (τ,R), where ω(r) is the largest increment of arg w over arcs of |z| = r; w(0) = 0 gives ω ≥ 2π. Put δ = (R−τ)/2 and E = {Re w > 0} ∩ {τ < |z| < R−δ}.
On each circle arg w runs through at least cM full periods, so ∫_E |∇ arg w| ≥ cMδ. For the upper bound write w = e^(s+h) Π(z−ζ) in |z| < R with ∂̄s = b₁, |b₁| ≤ ¼, and h holomorphic.
There are at most M/2π zeros. On |z| = R the oscillation of Im h is at most M + 1, because |Im s| ≤ ½; so |∇ Im h| ≤ CM/δ on |z| < R−δ. The zeros contribute at most CM|E|^(1/2).
The new term is ∫_E |∇s| ≤ |E|^(1/2) ‖∇s‖₂, and ‖∇s‖₂ = 2‖b₁‖₂ ≤ √π/2, because the Beurling transform is an isometry of L². As M ≥ 2π, this is absorbed. So cδ ≤ C(|E|/δ + |E|^(1/2)), and |E| ≥ cδ².

*Induction.* The class of w is invariant under w(z) → w(rz), so the induction of NPS (proof of Theorem 2.3) applies word for word: A_k ≥ min_δ {c₃δ² + (1−2δ)²A_(k−1)} gives A_k ≥ c/k. With ω(r₁,w) ≤ Ω(r₁,G) + 1 ≤ C(1+β_u) from Lemma 4.1 this is Theorem B.

*Comparison.* Same statement, same order, constants again absolute. The derivation confirms Theorem B and shows that the passage to a sector of opening less than π is a convenience, not a necessity (m4).

## The source questions and what the paper answers (NPS, arXiv:math/0402412v2, read in full)
- Section 1 and 7.1: the double logarithm. Removed (Theorem A). The question asked there, a bi-Lipschitz factorization, is not answered; the paper says so.
- Section 7.2: slowest rate of decay of r_i, and whether r_i ~ λ_i^(−1/2) is possible. Both answered on the round sphere; the necessity is proved on every surface. The title question is not answered (m1).
- Sections 7.3 (statistics of the doubling exponent) and 7.4 (higher dimensions): not touched; the paper claims nothing there.
- Quotations, theorem numbers (1.4, 1.5, 2.2, 3.2, 3.3, 4.1, 6.1), formula (1.6), the footnote on p. 3 and the section numbers were compared with the compiled source; all are right. So is Theorem 1.5 of Nazarov–Sodin.

## Sharpness examples
- **NPS Theorem 6.1** (polynomials P_N, fraction ≤ c/log N): rederived. |∂̄-correction| ≤ c₄, Re G ≤ −1 off the strip, |a_n| ≤ (c₆/log n)^n, remainder ≤ 2^(−N) for r ≤ (log N)/(2c₆). Since β* ≤ CN for degree N, the order in (1.4) is sharp for q = 0, as the paper says.
- **NPS Theorem 1.5**: the transplantation with δ_N → 0 is correct; log λ_N ~ 2 log N gives (1.2).
- **Wavelength scale, [Iv, Theorem B_k]** (the "if" part of Corollary D(ii)): the statement is quoted correctly, with the same quantifiers. I followed its proof: integral formula, kernel bound with 2√(2λ_nε²) ≤ 2c, sign off the strips, area 4k(1+ε²)/log n, and 4.04k/log n ≤ 8.1k/log λ_n if n log n ≥ 202. No error.
  Independent numerics with my own jump function in multiple precision (`check_sharp_sphere.py`), k = 1: the whole positivity set lies in the predicted strip, and fraction · log λ_n = 2.55 (n = 10³, c = 2), 2.48 (n = 10³, c = 3.5 > j₀,₁), 2.90 (n = 10⁴, c = 2); the bound is 8.1. Evidence only.

## Literature
- **No source found that contains Theorem A, B (q ≠ 0), C or the necessity in Corollary D.** Searched: arXiv (author and phrase queries), the web, and the papers below.
- **arXiv:2609.11444**, v1 and v2 (no v3 exists): v1 has only the nodal volume; the positivity set was added in v2. Both treat harmonic functions in Rⁿ, n ≥ 3, and v2 says that no result for variable coefficients is asserted. No overlap. The paper cites v2 and describes it correctly.
- **Donnelly–Fefferman**: quasi-symmetry (p. 182, quoted as in NPS) and the doubling estimate. I had no access to the article itself; both uses are covered by NPS. **Nadirashvili 1991, Jakobson–Nadirashvili 2002**: compactness lemma and Lᵖ variants; credited.
- **Mangoubi 2008**: lower bound C λ^(−(n−1)/2) for balls whose half meets the nodal set; described correctly. **Hall–Hayman–Weitsman 1991** concerns the Fraenkel asymmetry of sets and capacity; it is unrelated, and its absence is right.
- **Logunov**: abstracts of 2022 (Chicago; Zurich, 2 December 2022), 2023 (Zurich) and 2024 (MIT), and slides of July 2021 which announce quasi-symmetry on smooth surfaces as work in progress with Nazarov. None states a bound of the type of Theorems A or C. See m2.
- **Logunov–Malinnikova, Section 3.7**, **Muirhead–Wigman, Section 1.1**, **Kenig–Silvestre–Wang, Section 2**, **Logunov–Malinnikova–Nadirashvili–Nazarov**, **Kukavica–Xu**: compared with the arXiv sources; quoted correctly.
- **Balister et al., PNAS 2018**: not used and not cited in the audited version; needed as soon as M1 is applied.
- Bibliographic data: all 16 DOIs were checked in Crossref; no error. Section numbers of books and surveys (checked at 16:11 PT, after the verdict): Bers Section 10 ("Similarity principle"), Ahlfors Chapters II.B, III.C and V, and Astala–Iwaniec–Martin Section 5.5 ("Stoilow Factorization") are right; Vekua's Chapter III has the right title, its text was not opened; Hayman was not opened.

## Writing and form
Clear and self-contained. Author line, metadata and acknowledgment are as required; no other tool, company or e-mail address occurs. No undefined or missing reference, no uncited item. The committed PDF agrees with the source. Title and abstract are accurate.

---

# Part 2. Merged text

Audited: `main.tex` (md5 49ae6c61...) with `code_audit1/fixes.diff` (md5 `7f751f0928f465940e8196438271d4ac`) applied in a copy under /tmp. The patch applies without offsets or rejects; merged md5 `b801845b9f34f7cedbcf57c22bb5cba3`.
It compiles in three runs without warnings, undefined references or bad boxes (21 pages). Written 16:13 PT.

## Verdict on the merged text: ACCEPT WITH FIXES

FATAL: 0. MAJOR: 0. MINOR: 9 (seven carried over from Part 1, two new). All new statements are correct and completely proved. My MAJOR issue M1 is settled by the patch.
The fixes are in `code_audit2/fixes_after1.diff` (md5 `1e69168474cbbb663018ba45ab01da07`, 10 replacements).

## The new and changed text, line by line

| Item | Result | What was checked |
|---|---|---|
| Theorem C for all λ ≥ 3 | correct | μ = min(κ, log λ) ≥ 1, so log²μ is monotone; for λ < λ_* or κ < 64 it is at most C_g and Theorem A suffices; b depends only on g |
| Corollary D(i), e^(√(C/b)) | correct | from 1 + log²(r√λ) ≤ C/b; also if C/b < 1 (then r_i√λ_i < 1 for large i) |
| (1.4) with β* = ∞; text after Corollary D | correct | the second now has the quantifiers of [Iv, Theorem B_k] (the harmonic depends on r) |
| (N1), (N2) | correct | ρ + 3/8 ≤ 2ρ; 6.5 < 7 ≤ κ/8 for κ ≥ 64; different x_i give different cells |
| paths, 𝗇(Q), monotonicity | correct | no cell is repeated because ℓ increases; Q_(m+1) contains a zero, so "not in 𝒬" does mean p(Q_(m+1)) ∉ B(x, R/2) |
| Lemma 6.4 (duality) | correct | interchange of sums, telescoping, #𝒬 ≤ C_g κ², Cauchy–Schwarz |
| Lemma 6.5 (forests) | correct | exit indices also when e = m; (6.8) needs ρ ≥ 4; type (A): disjoint index intervals, factor 1/8; type (B): 2ρ ≤ κ/4, more than ρ cells for each element of 𝒯, disjoint discs; at least two admissible j at κ = 64 |
| Proposition 6.6, Sections 6.5, 6.6, Remark 6.7 | correct | 𝒬 is not empty by (N2); log²κ ≤ κ for κ ≥ 64; factor 1/18; threshold 64 is used consistently |
| Theorem E(i) | correct | Lemmas 7.2 and 7.5 hold for every K; r + l = 1/4 < 1; β_u < ∞ |
| Theorem E(ii) | correct | J = ⟨A∇u,∇u⟩; K + 1/K = Λ + Λ³ is equivalent to the distortion bound; symmetry is not used; v ∈ W^(1,2)_loc by Poincaré; continuity from W^(1,2)_loc |
| Theorem E(iii) | correct | ‖T_A‖ ≤ Λ/2: isoperimetric constant 1/(2√π), I(0) ≤ πΛ/4, rate √(π/Λ); norm 1/3, φ in [1/2, 3/2]; symmetry cancels η(⟨A∇F,∇φ⟩ − ⟨A∇φ,∇F⟩); φ² in [1/4, 9/4], hence 4Λ; ratio of maxima ≤ 3 |
| "(iii) contains Theorem B" | correct | for Λ = 1 the hypotheses force A = I, and 2/3 ≥ 1/8 |
| second proof of Theorem B | correct | now a special case of E(i) with K = 2 |

Dependence of constants: C_2, C_4, c_0, a_* absolute; b, b_1, λ_*, ℓ_max only on g; c(K) only on K; (ii), (iii) only on Λ. Consistency: abstract, Sections 1.2, 1.4–1.8, the remarks and the proofs state the same bounds. No reference to the removed Lemma "paths of cells" or to the old threshold 128 is left.

`check_merged.py` (evidence only): for four very different forests on discs of the grid, κ = 64, ..., 1024, the ratio Σ√𝗇/(κ² log κ) stays above 0.56 and is constant for the dyadic one; the distortion bound of (ii) holds for random non-symmetric A; max T_A 1 stays below Λ/2 for oscillating A.

**Credits.** Alessandrini–Nesi, Section 1.3: opened; it states for non-symmetric matrices that u and its stream function form a quasiregular map. Balister et al., Theorem 4: opened; minimum of order n² log n for d = 2, exponent 1/2, edges at ℓ^∞-distance 1, and the lower bound is proved for forests rooted at the boundary, as the text says.
Data of both are right. I found no earlier source for Theorem E beyond harmonic functions.

## Fixes on top of the merged text

| Fix | Status after audit 1 |
|---|---|
| M1 (log² in Theorem C) | **dropped**: done by audit 1, same statement and same consequences; the proofs differ (weighted dyadic count there: Part 1, step 2; types (A)/(B) here) and confirm each other |
| m5 (unused K) | **dropped**: Theorem E(i) is the statement that I proposed as a remark |
| m1, m2, m3, m4, m6, m7, m8 | **kept**, texts as in Part 1; none of these places was changed by audit 1 |
| **n1** (new) | abstract: "bounded measurable coefficients" → "bounded measurable, uniformly elliptic coefficients"; the hypothesis is missing there and only suggested by "depends only on the ellipticity" |
| **n2** (new) | log² is used from Theorem C on and is ambiguous next to log log. Before "Together with the examples of \cite{Iv}, this determines" insert "Here and below $\log^2x=(\log x)^2$." |

The two sets of fixes do not contradict each other. `code_audit2/fixes.diff` is for the printed version only and must **not** be applied after audit 1.

**Order of application (tested on a clean copy, no fuzz):**
1. in `paper/local-asymmetry-sharp`: `patch -p1 < code_audit1/fixes.diff` → md5 `b801845b9f34f7cedbcf57c22bb5cba3`;
2. in the root of the repository: `patch -p1 < paper/local-asymmetry-sharp/code_audit2/fixes_after1.diff` → md5 `28dca3496fe02f93c9da15c80cfd4ed8`.

The result compiles in three runs without warnings, undefined references or bad boxes (21 pages). Afterwards `STATUS.md` has to be updated: it still says that the two extensions are not in the draft.

## Optional (not in the patch; nothing is wrong without them)
- **Shorter abstract.** It now has about 340 words and 2238 characters; arXiv accepts 1920. The passages on where the loss came from and on the representation f = Re(e^s G) are repeated in Sections 1.3 and 1.4 and can go.
- **Shorter proof of Lemma 6.5.** After (6.8) let 𝗇_j(Q') be the number of Q ∈ 𝒬_in with Q' = Q_i for some i in (e_(ρ/2), e_ρ], ρ = 2^j. Then Σ_j 𝗇_j ≤ 𝗇; Σ_Q' 𝗇_j(Q') ≥ (ρ/4)#𝒬_in ≥ c_g ρκ² by (6.8) and (N2); and 𝗇_j ≤ C_g ρ² by (N1).
  So Σ_j 2^(−j) 𝗇_j(Q') ≤ C_g √𝗇(Q') (split at 2^j = √𝗇(Q')), and summation over Q' gives the lemma. The types (A) and (B) and the monotonicity of 𝗇 are then not needed.
