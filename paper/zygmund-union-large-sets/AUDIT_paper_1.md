Curated by Paata Ivanisvili

# Paper audit 1: `paper/zygmund-union-large-sets`, draft 1

22 December 2026. Final version (first version 10:35 PT). Audited file: `main.tex`, md5 `4f13929eb173be7f6bd3c7a1c800023d` (18 pages, 18 references), the same at the start and at the end.

## Verdict: ACCEPT WITH FIXES
FATAL 0, MAJOR 1 (a missing credit, no effect on the mathematics), MINOR 5.
Every numbered statement is correct as printed. Every proof is complete and correct; this includes Theorem 5 and all of Section 7, which according to STATUS.md nobody except their author had checked.

- **MAJOR M1 (credit).** For sums of exactly d terms ±N_j and for each fixed set E, the finiteness of C(E,Λ) is a theorem of A. Bonami (Ann. Inst. Fourier 20 (1970), 335–402, Chapter IV, Theorem 5, for N_{j+1} ≥ 3N_j; she writes that this chapter owes much to Y. Meyer). The Λ(p) property of these sums is there as well (Chapter II, Corollary 4), with the method of Lemma 7.2. The paper credits only Mikheev (1975). The new point of the paper, a bound through μ(E) only, is not touched.

The fixes are in `code_audit1/fixes.diff` (use: `patch -p1` in the paper folder). Tested on a copy: three pdflatex runs, 18 pages, 19 references, no warning.

## 1. Statements and proofs
"Correct" means: correct as printed, with all hypotheses. "Complete" means: I followed every line and found no gap.

| Item | Statement | Proof | What I checked in particular |
|---|---|---|---|
| Theorem 1, first part (Section 2.2) | correct | complete | Lemma 2.1: ‖A_j(S)‖ ≤ 1/(4J), at most 4R/s² eigenvalues above s/4 for each j, J(1−m′+η) = 1−c_0. Nc < m−m′ and c ≤ m′κ. Existence of the shifts. The largest k with \|a_k\| ≥ (N+1)^{−1/2}ρ^k, and k ≥ 1. The iteration |
| Theorem 1, bound (1.3) (Section 2.3) | correct | complete | Lemma 2.2 agrees with Nazarov's Corollary 3.5′ (signs of the translations, τ ≤ 1, 0 < μ(G) < 1, constant). ν_0 = s/(4N) ≤ ∫ψ. μ(E′) ≥ m′. κ_1² = (N+1)κ_2²/c_0. The numbers in (2.8), at most ⌈8N/s⌉ steps, N ≤ X², final exponent J²R²s^{−5}log(2JR/s) |
| Corollary 2 and its converse | correct | complete | |
| Section 2.4 (threshold) | correct | complete | spectrum of g(x)1_{p=0}; R(Γ×{j}) = R(Γ) |
| Theorem 3 (a), (b), (c) | correct | complete | R(Λ_1) ≤ 1 from "no 4-cycle". Count in (a): at most R′ internal edges at every vertex, every such edge is counted at both ends |
| Theorem 4 (a), (b), (c); Lemma 5.1, Proposition 5.2, Remark 5.3 | correct | complete | no hypothesis N_{j+1} ≥ (2D+2)N_j is needed in (b), (c): the ratios are used only from position J on, and one representation is chosen for every λ. (5.4), Jensen's inequality for t^{−γ/2}, choice of ε, η, J |
| Theorem 5; Lemmas 7.1–7.4, (L1)–(L4), Cases 1, 2a, 2b | correct | complete | see Section 2 |
| Corollary 6 | correct | complete | N_j = 2^{4^j}; the argument of Theorem 3(b) for the pairs of 𝒢_q; (2+κ)/κ = 1+2/κ |
| Theorem 7; Lemmas 4.1–4.4, Proposition 4.5, Remark 4.6 | correct | complete | see Section 2 |
| Corollary 8, second restriction in Section 6 | correct | complete | 8λ⁴ε^γ is [Iv2, Theorem 5] with n→b, r→n, κ→β; λ⁴ ≤ 4(1+R) |

## 2. The six items of STATUS.md that were not covered by both earlier checks
1. **Theorem 5 and Section 7: proof complete and correct.**
   - *Lemma 7.4, Step 1.* If ∫φχ_κχ̄_κ′ ≠ 0, then κ−κ′+b ∈ 𝓡 for a frequency b of φ. By (L3) the two digit vectors agree outside [−A, A′]. Below −A this uses divisibility (Lemma 7.1(b)), above it the size (Lemma 7.1(a)). The parts L_{n,η} with η ≠ 0 have at most d−1 digits, and L_{n,0} → 0 because it has finitely many frequencies. *Step 2:* the m+1 translates have a nonzero combination that is orthogonal to m given functions. If they are always dependent, the spectrum is finite, because the sets {χ^i = χ^j} have measure 0 by (L1).
   - *Blocks.* The interval (j, j′+r] has at most dr integers, so (7.8) holds. The first block may be shorter than r; then its digits are not well placed and are omitted, so Lemma 7.3 applies.
   - *Case 1.* The masses of the gaps in (r_i, r_{i+1}] add up to less than d, so one is below d/t. The distance of two clusters is larger than R_n ≥ 2ℓ, so different clusters lie in different blocks. A term with i clusters depends on exactly i variables θ_a; for i = s it lies in the tensor product of the spaces 𝓛_a. Proposition 4.5 is used with K_{d−1}, ψ_{d−1}.
   - *Case 2a.* Every block has at most W_n possible first positions, so max‖φ_a‖² → 0 and Lemma 4.1(a) applies. This case uses ‖f_n‖ → 1 (fix m1).
   - *Case 2b.* α_n(A) is small if first r and then A is large. The convergence of the laws and the bound ‖G‖² ≥ π_0 are correct. G_n and H_n depend on different variables, and the law of G̃_{n,x}(θ_a) does not depend on x.
2. **Bound (1.3): proof complete and correct** (table above).
3. **Section 4: proof complete and correct.** In Proposition 4.5 a set S that misses a group B_i gives the same value at ξ^T and ξ^{T′}, so it cancels in Δ. A set with \|S\| ≤ s that meets every group has \|S\| = s and one element in each group. The constants √2K, ψ(√2u), c_s² = 2^s s! s^{−s} are correct. Lemma 4.2: 2e ≤ 6, 2√2 ≤ 3, 1−e^{−4} ≥ 1/2. The case τ < ε^{1/2} in the proof of Theorem 7 is correct.
4. **Theorem 4(b), (c) without N_{j+1} ≥ (2D+2)N_j: proof complete and correct.**
5. **Section 6, second restriction: correct;** statement and constants compared with [Iv2, Theorem 5].
6. **Lemma 7.2: proof complete and correct.** ν_ω has integral 1 because the frequencies k·N are different. The L⁴ bound is Weissler's theorem with r = 3^{−1/2} and degree at most dD.

## 3. Comparison with the sheet N132 and the targets
- Theorem 1, Corollary 2, Section 2.4: as in `zygmund-union-2` (fix F1 is respected: the threshold concerns the counting step only). The sheet says that the logarithm of the second bound is at most a power of JR/s; (1.3) is more precise, with a proof.
- Theorem 3: (a) is item (x) of the sheet; (b), (c) are in Theorem 1 of `union-two-spectra-2`. Theorem 4(a), (c), Corollary 6, Theorem 7: items (xi), (xii); Theorem 4(b) is Theorem 4 of the target. Corollary 8: with the quantifiers of fix F3.
- Theorem 5 is on the sheet only as an unchecked remark; STATUS.md gives the reason why it is in the paper. The AUDIT.md of the target asks for a blind reconstruction and a hostile reading of it; this audit is a line-by-line reading of the proof in the paper.
- The paper says in the abstract and in Sections 1.1, 1.2, 1.8 that the question stays open for μ(E) ≤ 1/2. It claims nothing beyond its theorems.
- All 13 md5 values in STATUS.md agree with the files.

## 4. Citations
**Compared with the text of the source.** [N93]: (3.1), (3.2), Mikheev's theorem, Theorem 3.6, the remark after Corollary 3.7, Theorem 1.4 (constant 16e/π ≤ 14), Corollary 3.5′ with the definition of its class of functions and the corrections τ ≤ 1, μ < 1, all in the Russian original. The quotation in Section 1.1 agrees with the original in content (p. 48); its English wording is that of the sheet, and I did not see the printed translation. [Aud]: (5), which itself quotes [HJ, p. 217, Problem 22]. [CW]: Theorem 2 and its corollary. [Fav], [Fou, Section 1, Remark 5], [Kov, Theorem 2], [Sar, Theorem 4.3], [ST, Theorem 1.4], [Ull], [Zel, Remarks 3, 4, 7]. [Iv1]: Theorems 1.1, 1.2, 1.3, Corollary 1.4, Lemma 2.2. [Iv2]: Theorem 5. All locators are right.
**Bibliographic data** of [Aud], [CW], [CTV], [Fav], [Fou], [Hare], [Kov], [Mik], [Sar], [ST], [Ull], [Wei], [Zel]: agree with Crossref.
**Not opened by me:** [CTV], [Hare], [HJ], [Mik], [Wei], [Zyg]. [Mik] was seen through [N93]. For [Hare] I saw parts of her thesis on the same subject, whose main theorem extends the result to other compact abelian groups.

**The logarithmic form of Theorem 7 from [CW]** (Section 1.6) is correct, but one has to use their inequality with q = 1: with the L² norm the constant contains the degree, and then the argument fails. Sketch: replace e(κθ) by its Taylor polynomial of degree L minus the mean; the error is C(d,D)(πD)^{L+1}/(L+1)! in L², without dependence on n, because parts with different active variables stay orthogonal. By hypercontractivity the new polynomial is, for large L, at least 1/4 in modulus on a set of measure ≥ c(d,D). Then [CW] with q = 1 gives the bound C(8ε)^{1/(dL)} plus a small error, and L of order log(1/ε)/log log(1/ε) gives a power of 1/log(1/ε). Fix m4 adds a few words.

## 5. Search for earlier work
Six web searches by topic: unions of spectra with constants through μ(E); small balls on 𝕋ⁿ; sums of k elements of a lacunary sequence; k-lacunary series on sets of positive measure; Sidon sets from graphs without 4-cycles; local Khintchine inequalities. I found no earlier uniform result for unions, for sums with few digits, or for Theorem 7 with a power of ε. Found and missing in the paper: Bonami 1970 (M1). In her words, every set E of positive measure is "associated" to the k-lacunary set {±λ_{n_1}±…±λ_{n_k}} if λ_{n+1} ≥ 3λ_n (p. 399), and to {(n_i): Σ|n_i| = k} on 𝕋^∞ (p. 400); "associated" means ‖f‖² ≤ C∫_E|f|² for all polynomials f with this spectrum. The Λ(p) property is on p. 361 (for λ_{n+1} ≥ 2λ_n), its proof with Riesz products and phases on p. 360. I read these pages in the scan of the journal. The constant depends on E: it comes from the tail of the Fourier series of 1_E and from a compactness argument.

## 6. Issues
Each old text occurs exactly once. Full texts are in `fixes.diff` and `mkfix.py`.

**M1 (MAJOR, credit). Section 1.6, paragraph "Theorems 4 and 5", and the bibliography.**
Old: "For $d\ge2$ the sets $\Lambda$ in Theorem~\ref{thm:chain} are $\Lambda(4)$-sets (Lemma~\ref{lem:four}), and for each fixed $E$ the finiteness of $C(E,\Lambda)$ follows from Mikheev's theorem; …"
New: before this sentence, five sentences on Bonami's results (Chapter II, Corollary 4; Chapter IV, Theorems 5 and 6), on the contribution of Y. Meyer, and on the common pattern of the proofs of Lemmas 7.2 and 7.4. New reference [Bon].

**m1 (MINOR). Section 7.3, after (7.6).** Case 2a uses ‖f_n‖ → 1.
Old: `In the sequel we use only \eqref{eq:keep} and $\|f_n\|\le1$.`
New: `In the sequel we use only \eqref{eq:keep}, $\|f_n\|\le1$ and $\|f_n\|\to1$.`

**m2 (MINOR, credit). Section 1.6, Theorem 7.** Ullrich's theorem is exp E log‖S‖ ≥ c(E‖S‖²)^{1/2}, a logarithmic form. The power of ε comes from Favorov's negative moments.
Old: `… also with vectors $a_j$ (Ullrich \cite{Ull}, Favorov \cite{Fav}). Ullrich also noted a logarithmic form for sums`
New: `… also with vectors $a_j$: Ullrich \cite{Ull} proved a logarithmic form, and Favorov \cite{Fav} bounded negative moments, which gives a power of $\eps$. Ullrich also noted the logarithmic form for sums`

**m3 (MINOR). Section 1.5, first sentence.** The proof of Theorem 5 does not use Theorem 7; it uses Proposition 4.5.
Old: `Theorems~\ref{thm:digits} and~\ref{thm:chain} are based on an estimate for polynomials in many independent variables.`
New: `Theorem~\ref{thm:digits} is based on an estimate for polynomials in many independent variables, and the proof of Theorem~\ref{thm:chain} uses a more general form of it (Proposition~\ref{prop:top}).`

**m4 (MINOR). Section 1.6, Theorem 7.** Say which case of [CW] is needed (Section 4 above): `\cite[Theorem~2]{CW}` and `(one uses the case $q=1$, in which the constant does not grow with the degree)`.

**m5 (MINOR). Section 1.1.** "Λ(4)-set" is used without a definition. New sentence in parentheses after the reference to [N93, Section 3.4].

## 7. Numerical checks (`code_audit1/`)
No proof depends on them; they found no exception.
- `check_exact.py` (integers and fractions): all inequalities between the parameters of Section 2 for 1404 triples (J,R,m); Theorem 3 (a), (b) for 7 graphs with random partitions and maps; Lemma 7.1 for 43104 digit families; Lemma 5.1 and the block version in Lemma 7.3 in 300 random cases each; the criterion and the count for (7.8) for 2880 clusters.
- `check_float.py`: (4.2) and (5.4) for random polynomials and for polynomials with a zero of order n−1; the bound for A(g)² in Lemma 4.2; the formula for Δ in Proposition 4.5 with s = 2; the coefficient identity in Lemma 7.2 and the ratio ‖f‖_4/(K_d‖f‖) ≤ 0.38; the first inequality in the proof of Proposition 5.2 for three sequences.

## 8. Form
Author line and pdfauthor are right. The disclosure sentence occurs exactly once, in the Acknowledgments. No names of project members, companies or products elsewhere, no addresses, no internal jargon. All 18 references are cited. The macro `\tr` is not used (harmless). Build of the draft: 18 pages, no warning.

## 9. For the coordinator
- The sheet N132 and `targets/union-two-spectra-2/AUDIT.md` also credit only Mikheev for fixed E. Bonami's theorem should be added on the sheet, in "Previous results" and in the credit of (xi).
- After `fixes.diff` the number of references in STATUS.md is 19.
