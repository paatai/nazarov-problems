Curated by Paata Ivanisvili

# Paper audit 1 — `paper/nodal-variance-stationary/main.tex` (N225)

22 December 2026, 07:44–08:18 PT.

**Audited version.** md5 `1624ef8a657194fa9b9d9bdb685ead3c` (07:45:27 PT, 25 pages, 23 references). The version named in the task, `9fbc9dd7f450c7d6dd7f577488df283b` (24 pages), was replaced twice during the first minutes of the audit. Everything below refers to the newest version; it did not change until the end of the audit. It compiles without warnings and without overfull boxes in both settings of the switch (25 and 11 pages).

Companion papers used for the comparison: [IvL] `44aec3703c3846aab39f7dd8218ed8f2`, [IvM] `9dc514f4613ae37faff16b9b33882f60`, [IvU] `431c47690e964bc9f092a31d2717fddf`.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 1, MINOR 8. All theorems are correct as stated and all proofs are complete and correct. The MAJOR issue is missing credit: the planar cases of Proposition 3 and (in the first moment) of Theorem 8 are known, and the paper that contains them is not cited.

`code_audit1/fixes.diff` contains all replacements (usable with `patch -p1` in the paper folder). After the patch: md5 `e0756228dafea8c864dba6fd9ab1bb5e`, 25 pages, 26 references, no warnings, no overfull or underfull boxes; with `\generalfalse` 11 pages, no warnings.

## 2. MAJOR

**MAJOR 1. Missing reference and missing credit.** D. Beliaev, M. McAuley and S. Muirhead, *On the number of excursion sets of planar Gaussian fields*, Probab. Theory Related Fields **178** (2020), no. 3–4, 655–698; arXiv:1807.10209. (Not the same paper as [BMM20]. The sheet N225 cites it as [BMM18].) I read it in the source; it contains:

- *Theorems 1.2, 1.3, 1.9*: for planar fields the mean density exists at every level, for level sets and for excursion sets, it is an integral over (ℓ,∞) of a linear combination of the densities of the local extrema and of two types of saddle points, and hence absolutely continuous in ℓ; for compactly supported spectral measures it is jointly continuous in the spectral measure and the level. This is the planar case of Proposition 3 and (4.1), and close to Lemma 6.1. *Remark 1.11* expects the extension to higher dimensions.
- *Lemma 4.5*: for a Morse function on a compact surface M with boundary the number of the four-arm saddle points is at most three times the number of the critical points along ∂M. This is the two-dimensional case of Lemma 7.2, with the same idea. In the plane "two long arms" and "four arms that all reach the distance ϱ" are equivalent (I checked this: a level arc that starts at the saddle point and does not reach the circle returns to it; then the two positive sectors are joined along it, or it encloses one of them; both are excluded). So the bound C/ϱ for the density in Theorem 8 is known in the plane; see also [BMM20], Corollary 2.12 and Remark 2.13, where E N = O(R) is quoted from there.

So "apart from the cases that we mentioned they are new as far as we know" is not right at the moment. The theorems for m ≥ 3, the second moment, and everything else are not affected.

*Fix* (new text in `fixes.diff`): (a) a paragraph after Proposition 3; (b) one sentence after Theorem 8, after "whatever the value of F is."; (c) in Section 1.5 the sentence on [KW18] ("of planar fields … who proved that it is continuous; for all levels see [Theorem 1.9]") and one sentence after [Ale95]; (d) one sentence at the beginning of Section 7.2; (e) the new reference, outside of `\ifgeneral`. The paragraph (a) also mentions [McA26, Theorem 2.2], the law of large numbers in all dimensions under a weak condition on the decay of K.

## 3. MINOR

| | Place | Old | New |
|---|---|---|---|
| 1 | after Corollary 6 | "the last statement is contained in [IvU, Theorem 1.4], which holds for all convex domains and has a better error term" | "the statements of the second paragraph are contained in [IvU, Theorem 1.4], which holds for all bounded convex domains; a better error term is given in [IvU, Remark 5.5]". Theorem 1.4 there states limits only. |
| 2 | before (1.7), Theorem 9, first line of Section 8 | 0 < α < min(2,m) | 0 < α < 2 (m ≥ 2, so the minimum is 2) |
| 3 | after Theorem 9 | "by (e) an unbounded spectral density does not exclude the volume order at the nodal level" | "… an unbounded spectral density of a planar field …". For m ≥ 3 part (e) gives R^{2m−2+ε}, which is not the volume order. |
| 4 | Section 4.2 | [NP12, Theorem 2.9.1] | [NP12, Section 2.9]. Two statements of that section are used, the integration by parts and the formula for −DL^{−1} with the semigroup. I could not open the book; the number of the second statement is not verified. |
| 5 | Section 1.5 | "contains the asymptotic formula and the central limit theorem of [McA26, Theorem 2.3]" | add "(not its almost sure version)": part (3) there is an almost sure central limit theorem. |
| 6 | Section 1.6 | "This allows to expand" | "This allows us to expand" |
| 7 | Section 1.5 | – | One sentence on local functionals (volume of level sets, number of critical points), for which the role of the lowest chaos and of the spectral measure near the origin is known: L. Gass, arXiv:2501.07356v3, Theorem 1.1 and the discussion after Theorem 1.4; for monochromatic waves in all dimensions L. Gass, G. Peccati and M. Stecconi, arXiv:2606.07842v3, Proposition 2.4.3. [IvU] cites both; here the reader of Theorem 4 and Corollary 6 should find them too. |
| 8 | Remark 7.3, second part | – | "the argument is that of [BMM20, Corollary 2.12]" (annulus near the boundary, and four arms in a smaller ball around the other points). |

Without diff, for the final version: remove the switch `\ifgeneral` with its comment lines; the symbol 𝒯 stands for a set in Lemma 7.2 and for an operator in the proof of Lemma 8.2.

## 4. Proof check, statement by statement

Every proof was read line by line and the estimates were derived again. "Correct" means: proof complete and correct as printed.

**Statements and proofs that only the writer had checked**

| Item | Result |
|---|---|
| Condition (A) without third derivatives; Lemma 3.2 | **Correct.** (3.3): given V₁ = V₂ = z the conditional means of the Hessian entries are at most C(1+𝗊^{1/2}), the density has the factor e^{−𝗊/2}, so the product of the determinants costs (1+𝗊)^m, which is compensated. det Σ ≥ cλ²(λ+ϱ)^{2k}: smallest eigenvalue ≥ cλ² from the independent part λF″, and k eigenvalues ≥ c(λ+ϱ)² by the min–max principle on the subspace of the gradients. On the sphere e is not tangent at x, but conditioning on the full jet U(x) instead of V₁ only decreases the variance; so the bound holds there too. The Hessians are invertible at the events by Bulinskaya's lemma. Own numerical test in Section 6. |
| Proposition 4.1 | **Correct.** E\|T−T̃\| ≤ C_s ε^{1/2}β_R + o(β_R), because the semigroup average is a contraction and commutes with 𝓘; Var T̃ ≤ C_* B(R)³R^m = C_*(B(R)/R^m)β_R² = o(β_R²) by Lemma 2.1(e). Order of the limits: R → ∞, then ε → 0, then s → 1. The first order equation ∫yφ dπ = w∫φ′dπ has the only solution N(0,w), w ≥ 1−Cδ(s) > 0 for s near 1. |
| Common treatment through (3.6) | **Correct**, for bounded B(R) (convergence of W_R in L¹, S_t minus its atom has a density) and for B(R) → ∞ (convergence in measure for μ^{*q}, q ≥ 2). |
| Remark 2.2 | **Correct.** ∫\|ξ\|⁸ρ ≤ CΣ2^{−k}2^{−km}, ‖K‖₁ ≤ CΣ2^{−k}, ∫\|T\|²ρ ≥ c2^{k(m−1)}. |
| Lemma 2.3 with C¹ paths, with the claim in its proof | **Correct.** |
| (1.2) with the sum over z ∈ ℤ^m | **Correct.** |
| Remark 6.3 (mixed spectra) | **Correct.** |
| Remark 7.3, second part, and the comments on [BMM22, Conjecture 2.21] in 1.3 and 1.5 | **Correct**; compared with the wording of Assumptions 2.1, 2.5, 2.6 and of the conjecture. |
| Remark 7.3, first part; Remark 5.2 | **Correct.** |

**The other statements (printed proofs read for the first time)**

| Item | Result |
|---|---|
| Lemma 2.1(a)–(f), Lemmas 2.4, 2.5 | Correct. |
| Lemma 3.1, Lemma 3.3, Theorem 1 | Correct. The number of equations exceeds the number of variables for all excluded cases of the path, also on facets and at their relative boundary. |
| Proposition 3 | Correct. |
| Theorem 2(a)–(c) | Correct. (1.2) is used before (A) is known; its proof does not need (A). |
| Lemma 5.1, Theorem 4(a)–(c) | Correct. |
| Corollary 5, with the angular factor; Corollary 6 | Correct. The majorant Π is integrable for the cube and for the ball. |
| Theorem 7(a)–(c), Lemma 6.1, Remark 6.2 | Correct. φ⁰ = −2sν′, φ¹ = 2(1−s)ν′, constant 2s²(1−s)²ν′² confirmed. |
| Lemma 7.1 (the reduction of level sets to "good" functions is new), Lemma 7.2, Theorem 8 | Correct. |
| Section 8: (8.1), (8.2), Lemmas 8.1, 8.2, 8.3 | Correct. In Lemma 8.2 the exponent p > 1 is fixed first, then C₂(p). |
| Theorem 9(a), (b), (e) | Correct. I recomputed all exponents in (i)–(v); the monomials in (iv) are largest at (λ,n) = (1,1), (1,R), (R,R) with the values R^m, R^{2m−2α−1} and R^{2m−3α}, R^{2m−2}. |
| Theorem 9(c), (d) | Correct. Errors 2m−3α+ε and 2m−2+ε are below 2m−2α for α < 1. In (d) the bounds are uniform in λ, because only the component F is shifted; ν″(0) → (2/K(0))v′(τ) by the heat equation. |

Claims in the abstract and in the introduction: covered by the theorems. Question 2 is not called solved, and the open cases are named.

## 5. Citations

- *Companion papers.* All quoted numbers were compared with the compiled final versions: [IvL] (2.1), Section 2.2, Lemmas 2.2–2.4, Theorems 2, 4, 6, Corollary 5; [IvM] Section 2.5, (2.2), Definition 2.2, Lemmas 2.1, 2.3, 2.7, (4.2), Remark 4.5; [IvU] Theorem 1.1, Theorem 1.4. All are right and state what is used, except MINOR 1.
- *Opened in the source, statements and quotations right:* [Sod16] (Theorem 1; Question 2 is quoted verbatim), [BMM25] (Theorems 3, 4, Corollary 2, Question 1, Lemma 13, Section 1.2.1), [BMM22] (Assumptions 2.1, 2.5, 2.6, Conjectures 2.21, 2.22, Questions 2.23–2.25), [BMM20] (Theorem 2.11, Corollary 2.12, Remark 2.13), [McA26] (Theorems 2.2, 2.3, Lemma 4.4), [MM25], [HLR26].
- *Bibliographic data* of the journal articles agree with the Crossref records. [Sod16] and the books are not in them.
- *Not opened:* the books [AW09], [BGT87], [NP12]; the numbers of theorems in them are not verified by me.
- *Search for overlooked work* (arXiv, about 20 queries, some without results): only MAJOR 1 and MINOR 7.

House style: author line, `pdfauthor` and the acknowledgment sentence are exactly as required; no internal jargon.

## 6. Numerical tests (evidence only)

- `check_lemma32.py`, `.txt`: Lemma 3.2 for m = 2, the uniform measure on the unit disc, ℓ = 0, 1.5, 3, ϱ from 1 to 10^{−3}, λ from 0.9 to 10^{−4}. The quotient of E ϑ_t(x)ϑ_t(y) and λ^{−1}(λ+ϱ)^{−2} stays bounded; largest values 1.2·10^{−3}, 5.5·10^{−4}, 1.5·10^{−4}.
- `slow_oscillation.py`, `.txt`: the leading term in the optional remark, R from 10 to 10^{300}.

## 7. Optional, needs a second check: `code_audit1/optional.diff`

To be applied after `fixes.diff` (md5 after both: `862747ef4fb48dcd4f2ad96d7cc3ad42`, 25 pages, no warnings). New Remark 4.2 with a complete proof: for the bounded radial density with compact support and ρ(ξ) = 2+cos log(1+log(1/|ξ|)) near 0, R^{−m}V_R = (2π)^m|W|(2+cos log(1+log R)) + o(1), so by Theorem 2(a) R^{−m}Var N_R does not converge at the levels with c_⋆(ℓ) ≠ 0, and these levels have positive measure for both counts. In the plane these fields satisfy all hypotheses of [BMM22, Conjecture 2.21]. So this conjecture needs a condition at the origin even for bounded densities with compact support; the paper shows at present only that it needs a condition away from the origin.

## 8. Files

| File in `code_audit1/` | md5 |
|---|---|
| `fixes.diff` | 29d541d23a0e727bde751dbc169a5e77 |
| `optional.diff` | 0f2732af4a222d7bbfbbf6762bea0c0b |
| `check_lemma32.py`, `check_lemma32.txt` | 775f3534a86cb353ee65376064c5629d, 677d7355dff7c3b58556547876dc4858 |
| `slow_oscillation.py`, `slow_oscillation.txt` | 0f26b7f24176947c9f53df1a8275fea0, eece3e9acb28ad1a203c0558204c5902 |

**Independence.** The files of the second auditor were not opened. At about 08:10 PT a text search over `/tmp` that was too broad displayed one line (the citation of [NP12]) from each of four compiled copies of this paper there and one line from a copy of [IvM]; the number of this reference shows that two of the copies have three more references. Nothing else was read. MAJOR 1 and MINOR 1–6, 8 were in the diff before that. MINOR 7 was found afterwards, from the companion paper [IvU] and the two sources.
