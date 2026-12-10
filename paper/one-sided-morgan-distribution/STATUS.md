# Status — paper/one-sided-morgan-distribution

**VERSION 1, written 2026-12-10, not yet audited.**

| file | md5 | size |
|---|---|---|
| `main.tex` | `c351c37e8c362a52cb99a54e1b48777b` | 93 931 bytes |
| `main.pdf` | `e7927867638357ded574d92a8b932988` | 19 pages, 767 585 bytes |
| `code/` | 28 files (14 programs, 14 outputs), see the code table | 172 KB in total, largest file 8.4 KB |

- Title: *A sharp one-sided Morgan theorem with one condition in distribution* (amsart).
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; PDF metadata: Title as above, Author "Curated by Paata Ivanisvili", Creator and Producer empty.
- The acknowledgment is the one sentence prescribed by the brief; it appears only in `main.tex`, as the last section before the bibliography.
- Subject: problem N130 (P004-Q6 / P005-Q6), the one-sided uncertainty principle for decay in distribution.
- Status of N130 as presented: PARTIAL (modest). The doubly distributional problem (a)–(c) and the localization lemma (LOC) remain OPEN. The paper says so in the abstract, in §1.2 (bold sentence after Problem 1.2), in §1.4 ("What remains open"), in §7 (Statements (LOC) and (LOC′) are labelled "open"), and in §9.

## 1. Agreement with the coordinator's verdict (`AUDIT.md`, l. 49–59)

| verdict item | place in the paper |
|---|---|
| Theorem M, every p ∈ (1,∞); one condition pointwise or as an L¹ tail, the other in distribution | Theorem M (§1.4); Theorem 4.3 (weaker hypothesis (H1)) with Lemma 4.2 |
| symmetric with f and f̂ exchanged | Corollary 1.4, proved after Remark 4.7 |
| constant sharp: nonzero examples, pointwise on both sides, for every B^{1/p}B′^{1/p′} ≤ b₂(p) | Theorem 1.3, §5 (Lemma 5.1); Proposition 3.1(ii) |
| order-level form | Corollary 4.8 (and Corollary 4.9, polynomial exceptional sets) |
| doubly distributional case with K-localized exceptional sets around finitely many centres, constant K·b₂(p) | Definition 7.1, Corollary 1.5 (proof in §7) |
| every admissible constant in the e^{Cab} form exceeds 2π | Proposition 3.1(i) |
| degenerate cases: vanishing on a left half-line; one-sided H² characterization | Propositions 3.2 and 3.3, Remark 3.4 |
| Theorem M with the sharp constant NEW AS FAR AS WE CAN TELL; non-sharp version known in substance (Dzhrbashyan 1957 + layer cake) | §1.5 "Novelty"; §1.3 "Integral conditions and Carleman's formula"; Remark 4.6 |
| N130 → PARTIAL (modest) | abstract ("partial answer"); §1.4 |
| Open: (a)–(c) without localization; (LOC) | §1.2, §1.4, §7, §9 items 1–2 |

Single-scale construction (Proposition 6.1), Remark 6.2, (O1)–(O3), Example 6.3, (LOC′) with Proposition 7.2, the Ingham obstruction (Proposition 7.3) and the atom count (Remark 7.4) are presented as in the audited write-up, with the fixes below.

Markers in the paper: (†) checked by the hostile audit only; (∗) checked by the blind reconstruction only; (‡) added by the writer, checked only by the writer; [heuristic] not proved.

## 2. Fixes applied

| finding (hostile audit) | where in the paper |
|---|---|
| **F1** (LOC′) needs f₁, f₂ ∈ L²(ℝ) supported in (−∞,0]; without it the split f₁ = −fχ_(0,∞), f₂ = f makes (LOC′) trivial and Prop. 4.2 would assert (b); replace the wrong third bullet by the majorant of f̂ from the hypothesis of (b) + Lemma R with w = 1/(1+ξ²), ψ = max{0, B′s^{p′} − log C₀}·1[s ≥ t₀] | §7: Statement (LOC′) (support hypothesis); the paragraph after it (why it is essential); proof of Proposition 7.2 (new argument); §1.5 (first paragraph) |
| **F2** Example 3.3: r₀ = √(log(4/3)/π) ≈ 0.3026, X₀(δ); t₁ = (9 log 2/π)^{1/2} sentence; "for L ≥ 1/(2r₀)"; smaller L escape but e = I once E ⊃ (−2L,0) | Example 6.3, items (ii), (iii) and the closing sentence. In (ii) the union bound is stated for 0 < s < 2 instead of 0 < s < 1 as in the write-up, which proves the audit's remark (checked there numerically) that the majorant holds for all t > 0; the t₁ sentence is kept |
| **F3** Ingham constant is (1/L)cot(π/(2L\|J\|))(1+Σ\|c_j\|²) ≥ \|J\|·c̃(L\|J\|), c̃(u) = cot(π/(2u))/u; "once ρ² < c̃(L\|J\|)"; gap bullets g < L heuristic | Proposition 7.3 (statement and full proof with the cosine weight); the paragraph on gaps g < L is labelled [heuristic] and says "if Σ contains intervals of length ≍ b" and "upper bound" |
| **F4** Remark 4.4: consequences only uniformly in positions and for near-side atoms; fixed configurations fail (φ(x)+φ(x+10)); far-side atoms reach √(BB′) = π; all consistent with (LOC), K = 1 | Remark 7.4 [heuristic]; the false claims ("a configuration with one far atom needs ≤ π/2", "only the centred Gaussian reaches π") are removed |
| **F5** (minor, collected): rename the localization exponent and the Gaussian; Remark 2.7 wording; Lemma 2.2(ii) "for r ≥ r₀"; Prop. 1.3(i) for arbitrary ψ; P005 caveat (row 2b); asymmetric kernel tests and stronger Lemma R tests | exponent ν in Corollary 4.9, Gaussian φ in Example 6.3 and Remark 7.4; Remark 4.5 (arc term exactly 0, ray and negative axis ±(log U − ½) + O(U⁻²)); Lemma 4.2(ii); Remark 3.4 (†); §1.3 (passage F → f only sketched, l. 2196–2227; typo at l. 2222); §8 items 1 and 3 report the asymmetric tests (h1) and the equality/sharpness tests (h2) |
| **F6** prior art: Dzhrbashyan 1957, Theorem 1 and the remark after its proof; Havin §2.2; Havin–Jöricke pp. 128–137; "this is Dzhrbashyan's threshold" | §1.3 "Integral conditions and Carleman's formula" (with a quotation from Havin §2.2); §1.5 "Novelty" and "What we could access"; Remark 4.6 (last sentence); bibliography [Dz] |
| **F7** Example 3.3 closing paragraph: keep the first two sentences, replace the rest by the [heuristic] paragraph (φ + Σ φ(X_j/2)φ(·+X_j), X_j = 2^j, constant slightly below π/5, [−2.24T, 0], "(O1) obstructs the route of Prop. 3.1, not the localization lemma") | Example 6.3, last two paragraphs; (O1) in §6.1 no longer identifies (O1) with a failure of (LOC) |
| Ingham constant (verdict item) | = F3, Proposition 7.3 |
| row 10 (ledger #10: "for L ≥ 1/(2r₀)"; #14 rephrased per F4) | Example 6.3(iii) and closing sentence; Remark 7.4 |
| §7 item 1 (novelty wording; check Havin–Jöricke and Levin) | §1.5 (modest new result, non-sharp version known in substance); access report in §1.5; §9 item 5 |
| §7 item 2 (optional log-integral strengthening) | Remark 4.4 (†), only as a remark: it states that Steps 1–5 do not use (H2) and that (H2) enters only in Step 6 |

Writer's corrections made while writing (not audit findings): in Remark 4.4 the sparse bumps change the log-integral up to R by o(log R) (each bump costs O(1), O(log log R) bumps below R), not by O(1); in Proposition 3.1(iii) the tail bounds need a, b ≥ max{1, t₀}; in Step 5 the null-set argument is stated for the inverse map ξ ↦ −|ξ|^q; the quoted line ranges of P005 are l. 2339–2344 and 2374–2378; in §8 two numbers are quoted exactly as the programs print them (9.25·10⁻¹³ in item 1, and 0.3491, 0.7854, 2.4053, 2.9865, 3.1207 in item 11(d)), because rounding them further would have been ambiguous.

## 3. Label map (write-ups → paper)

| construction write-up | paper |
|---|---|
| Lemma R | Lemma R (§2.2), applied form (2.2) |
| half-disc kernel (§2) | Lemma 2.1 |
| Prop. 1.1, 1.2, 1.3, 1.4 | Prop. 3.1, 3.2, 3.3 (+ Remark 3.4), 3.5 |
| Theorem 2.1 (Theorem M), Lemma 2.2, Lemma 2.3 | Theorem M / Theorem 4.3, Lemma 4.2, Lemma 4.1 |
| Cor. 2.4, 2.5 | Cor. 1.4, 4.8 |
| Cor. 2.6 (one centre at 0; polynomial localization) | Cor. 1.5 (case N = 1, y₁ = 0); Cor. 4.9 |
| Remarks 2.7, 2.8, 2.9 | Remarks 4.5, 4.6, 4.7 and §1.3 |
| Prop. 3.1, Remark 3.2, Example 3.3, (O1)–(O3) | Prop. 6.1, Remark 6.2, Example 6.3, §6.1 |
| Definition (§4), Prop. 4.1, Prop. 4.2 | Definition 7.1, Corollary 1.5 (proved in §7), Prop. 7.2 |
| Remark 4.3, Remark 4.4 | Prop. 7.3 with the heuristic paragraph after it, Remark 7.4 |
| hostile audit §3 (log-integral form) | Remark 4.4 |
| blind reconstruction: threshold construction (R2), Ingham (R6), Runge necessity | Theorem 1.3 / Lemma 5.1, Prop. 7.3, paragraph after Prop. 7.3 |

## 4. Sources read

| source | md5 |
|---|---|
| `targets/ROLES.md` | `29591905c29f7e8ce274ec770f358e29` |
| `targets/one-sided-distribution-uncertainty/AUDIT.md` | `4abf40cceba1f58f3d61fcb5c320c8e2` |
| `targets/one-sided-distribution-uncertainty/audit_hostile_A.md` | `36d7cc453546fa3786bc69dc177cf5b3` |
| `targets/one-sided-distribution-uncertainty/blind_reconstruction_A.md` | `e285f16a2e670fb7aedc0589478c85eb` |
| `targets/one-sided-distribution-uncertainty/blind_statements_A.md` | `175d8ca220fd4018a1211243e8fd7031` |
| `targets/one-sided-distribution-uncertainty/constructor_A.md` | `f7ea61fb1c91328ff54a8925e66893bf` |
| `targets/one-sided-distribution-uncertainty/NOTE.md` | `00c7e808011e1aa9323121da2bdf73e7` |
| `problems/N130-one-sided-uncertainty-principle-for-decay-in-dis/problem.tex` | `93c3dfa77c2d0351b3b74579023adee3` |
| `catalog/papers/P004.md` | `8cf288ab47f355132487254440a7bad5` |
| `catalog/papers/P005.md` | `dbde48c7f9c2db48191ce1b6363e4735` |
| `data/pdf/P004.txt` (OCR of the Russian original) | `5a59892bda8ea4c960c9b770137ed325` |
| `data/pdf/P004_hi-5.png` (page image of p. 121, used to check the Russian quotation) | `3c4f8859755c1c7f7a665b12281ed15e` |
| `data/pdf/arch_paper.tex` (archived English file of P005, quoted by line number) | `347f6f8b717c4c5e0c658726c2e49bb3` |
| `paper/semi-one-sided/main.tex` (format, bibliography style) | `5082bc3013f94738230855b9a402ee97` |
| `paper/uncentered-maximal-dimension/main.tex` (format) | `512dbe8c52cf0969084da84646d5708d` |
| Dzhrbashyan 1957, scanned copy from the Pan-Armenian Digital Library (third-party file, kept in `/tmp`, not copied into the repository) | `302a718a89e0a0053eb3229523e90eab` |
| Havin's survey §2.2 and the publisher's pages of Havin–Jöricke and Levin (read online, not stored) | — |

## 5. Code

All files in `code/` are byte-identical copies of the originals (programs) or outputs of reruns made for this paper from copies in `/tmp` (Python 3.12.3, NumPy 2.5.5, SciPy 1.18.1, SymPy 1.14.0, mpmath 1.3.0). The construction and hostile-audit folders contain no stored outputs; the reruns reproduce the numbers quoted in `constructor_A.md` §5 and in `audit_hostile_A.md`. The five blind-reconstruction outputs are byte-identical to the stored `.out` files. Every computed value quoted in §8 of the paper (about 85 values; the other numbers there are input parameters of the programs) was checked against the rerun output named there, at the quoted precision, and so were the qualitative statements of §8 (bounds attained, monotonicity, "holds for all t ∈ (0,12]", agreement with b₂(p)). The ratios 1.7069, 1.4850, 1.2929 (p = 3, 5, 10) in §8 item 8 were recomputed by the writer with a direct quadrature, which is not in `code/`; Remark 4.6 quotes them as 1.71, 1.49, 1.29, the hostile audit's values.

| program | md5 | origin | output (md5) | runtime | used in |
|---|---|---|---|---|---|
| `check_halfdisc_kernel.py` | `21992634b5d16126efe3e6804d768133` | construction | `0bfd0e78c57a90205fbcbb03fab5c50a` | < 10 s | Lemma 2.1 |
| `check_theorem_M_constants.py` | `c810665100669e7cb750de7932298998` | construction | `cb12ad5fc9e94460882249e0f9b723a7` | < 10 s | Lemma 4.1, Step 6, Remark 4.5, Lemma R, Example 6.3(ii) |
| `h1_kernel_and_constants.py` | `db4d4a60a03ba4beb5f8e20a4f5e6860` | hostile audit | `d2a1056a4a6c32c620ffe735991ebc46` | < 10 s | Lemma 2.1, Lemma 4.1, b₂, Remark 4.6 |
| `h2_lemma_R_adversarial.py` | `8bda3518d3a7a4c7484421813951985e` | hostile audit | `6ade36e0defeaf9563fcb77ebf601a7e` | < 10 s | Lemma R, Step 6 |
| `h3_theorem_M_chain.py` | `96570abbe66987a49eb7802a927d413c` | hostile audit | `cb386f178e3502477b51588e5604e909` | < 10 s | Steps 3–5 at p = 2 |
| `h4_morgan_extremal.py` | `9feb6c2b74d9351582e9f9898e8383b8` | hostile audit | `6e15ca72d6aa580f3d70e5074f80be2f` | ≈ 38 s | Morgan's extremal function, (2.3) |
| `h5_example_3_3.py` | `f244143be81ca318f6cb2fd22a9e4f6d` | hostile audit | `bfb4f1512ed7f0c3b61f91812e2ab7ca` | ≈ 66 s | Example 6.3 |
| `h6_ingham.py` | `37eb6769776ee4eb1bde87ff126c0403` | hostile audit | `62ba3699d4d20f91a4ad2777f406e114` | < 10 s | Proposition 7.3 |
| `h7_counterexample_attempts.py` | `7a5d32a7546421cba2ff45ea58c55ca4` | hostile audit | `05d41183fd69c43e20dbf5badc7af88d` | < 10 s | Remarks 4.4, 7.4; Example 6.3 (last paragraph) |
| `lemma_r_and_spread.py` | `0035a2d13d786ab3105f13c138491288` | blind reconstruction | `bc4fc7dbd983987362d5a24a72e2034a` | < 10 s | Lemma R, Poisson–Jensen identity, spread-out bumps |
| `r1_harmonic_measure.py` | `da633ad51b201d1f93473cbdb76136c1` | blind reconstruction | `d7c80204c54af7b84473c4ce16f98f39` | < 10 s | Lemma 2.1, log R asymptotics |
| `r1_kernel_symbolic.py` | `0f0b5862509331e2cd6a1272dd5736e4` | blind reconstruction | `30342f0773177657352db582a3a71422` | < 10 s | Lemma 2.1 (symbolic) |
| `r2_extremal.py` | `e192ecb16d4a75943ac7aae80abf9135` | blind reconstruction | `168fe0586409c942efcdfd4176a1792f` | < 10 s | Theorem 1.3, Lemma 5.1 |
| `r6_ingham.py` | `a8327722f017fddfd8f2fa2436478c10` | blind reconstruction | `42caf901a42f9831a06e259ebd23c46d` | < 10 s | Proposition 7.3, necessity of L\|J\| > 1 |

Output files are named `<program>_output.txt`. Comments inside the programs use the numbering of the write-ups for which they were written (see the label map).

## 6. Build report

- Fresh scratch directory `/tmp/osdu_v1b_7vfr`; pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian).
- Four passes of `pdflatex -interaction=nonstopmode -halt-on-error main.tex`: all four exit 0.
- Final log: no errors, no LaTeX or package warnings (in particular no undefined references or citations), no overfull or underfull boxes, no rerun request.
- `pdftotext main.pdf - | grep -c '??'` → 0.
- `pdfinfo`: 19 pages; Title and Author as above; Creator and Producer empty.
- Only `main.pdf` was copied back; `main.tex` in the repository is byte-identical to the built copy.
- Packages: amsart, fontenc (T2A, T1), inputenc, babel (russian, english), amsmath, amssymb, amsthm, array, geometry, hyperref.
- Scan of `main.tex`, `STATUS.md` and `code/` for company names, tool names and e-mail addresses: the only hit is the prescribed acknowledgment sentence in `main.tex`.

## 7. Items for the paper auditors to check specially

1. **Literature not accessible.** Havin–Jöricke pp. 128–137 and Levin, *Lectures on Entire Functions*, Lectures 24–25, could not be read; only the publisher's abstract of the Havin–Jöricke chapter (pp. 119–195) and Levin's table of contents were accessible. A sector version with the sharp constant could be there (§1.5, §9 item 5).
2. **Dzhrbashyan [Dz].** The writer read Theorem 1 (p. 9) and the remark after its proof (pp. 10–11) in the scan, partly through a poor OCR. The OCR puts the one-sided hypotheses on (0,+∞) (e.g. (15′), (24′)), while the hostile audit's F6 text writes (−∞,0); the paper says only "a half-line". The identification of the half-plane constant of Remark 4.6 with the threshold of Dzhrbashyan's theorem combined with Lemma R is the hostile audit's (marked † in §1.5); the writer checked the statements, not that computation. The Russian title in the bibliography is from the scan's first page; the page range 7–24 from the scan's 18 pages.
3. **Single-pass results** (marked in the paper): (†) Proposition 3.5, Proposition 6.1, Remark 6.2, Example 6.3, Remark 4.6, Remark 4.4, Remark 3.4; (∗) Theorem 1.3 at the threshold for p ≠ 2 (§5, Lemma 5.1) and the necessity of L|J| > 1 (Runge, paragraph after Proposition 7.3).
4. **Remark 4.4 (log-integral form).** The derivation in the paper (the two lower bounds for m_R, the choice R̃ = R^{1/(1−η)}, the dilation invariance and the case of an infinite integral) was expanded by the writer from the hostile audit's sketch; please recheck it line by line.
5. **Writer-only statements** (‡): Remark 5.2 on Demange's critical case is hedged; please check it against Demange §1.6. Also writer-only: the union bound of Example 6.3(ii) for 0 < s < 2 (the write-up had 0 < s < 1), the rewritten proof of Proposition 7.2 (F1 merged into one argument), and Remark 6.2 (the reference to Nazarov's normalization and to l. 2677–2694 and 2880–2902 of the English file).
6. **Theorem M proof text.** The proof (§4, Steps 1–7) is the audited proof rewritten for the paper; please recheck the explicit constants in Steps 4a–4c and 6 (e.g. y_u^q ≤ u sin^qγ + q2^{q−1}u^{1−1/q}, the bound ∫ sin τ log(π/(π−τ)) dτ ≤ π, r^{q−1}/(1+r^{2q}) ≤ 1, the Bernoulli step and the constant q/2 + 1 + 1/(2q) in Step 6).
7. **Heuristic text.** Remark 7.4 (F4) and the last paragraph of Example 6.3 (F7) are labelled [heuristic]; the paragraph on gaps g < L after Proposition 7.3 and (O2) as well.
8. **Quotations.** The Russian passage of P004 p. 121 was checked against the page image; apart from macro names it differs from the catalog transcription only by the comma between the two O-conditions, which the original does not have. The English quotations of P005 (l. 1689–1693, 2100–2111, 2142–2158, 2339–2344, 2374–2378) were checked against `data/pdf/arch_paper.tex`. The Havin quotation (§1.3) was taken from the online survey and is not stored.
9. **Bibliography data.** No DOI is given for [BD], [BDJ], [In], [LL], [Ru] (none confirmed by the writer) or for [N93] (Zbl number instead). The arXiv items are cited with the titles given in `problem.tex`. Dzhrbashyan's Russian title is from the first page of the scan, and the page range 7–24 is inferred from the scan's 18 pages.
