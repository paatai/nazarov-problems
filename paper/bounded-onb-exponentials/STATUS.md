Curated by Paata Ivanisvili

## Version 3.2 (02:27 PT, 22 December 2026): the main problem is solved, with the weight 1 on 3I

Problem 1 of this paper (is there a weight w with C⁻¹1_I ≤ w ≤ C1_{3I} and a bounded orthonormal basis for every finite set of frequencies?) has a positive answer with w = 1_{3I}: Theorem U of `targets/flat-orthonormal-bases`, main theorem of `paper/bounded-onb-all-frequencies` (Theorem 1, Corollary 2 there). The abstract, comment (d) in Section 1.2, two sentences in Sections 1.3 and 1.4, Remark 8.1 and the last paragraphs of Section 8 now say so; the sentences that called the problem open for general sets are removed. What stays open here: bases in closed form and good constants beyond the sets treated in the paper.

No theorem, lemma, proof, constant, table entry or script changed; the explicit weights, bases and constants of Theorems A–H are not contained in the companion paper. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 3.2".
29 pages. `main.tex` md5 `9d84e17c5ebfac74cafae88315ecc5cc`, `main.pdf` md5 `4658a7c998825baa1255fdbe145d322a`; clean log.
**The paper cites Corollary 2 and Theorem 5 of the companion paper. If these numbers change, the citations must be changed.**
The record of version 3.1 (superseded) follows; what it says about open cases is outdated.

## Version 3.1 (00:51 PT, 22 December 2026): the question has been answered in a companion paper

The question of Nazarov, Oberlin and Thiele (N187) has a positive answer for all finite multisets of frequencies if a general perturbed inner product is admitted; for frequencies in boundedly many intervals of total length O(N), in particular for the localized case and for two polynomial clusters of any sizes at any distance, the inner product of L²(3I) itself works (`paper/bounded-onb-all-frequencies`, Theorems 1 and 4, Corollary 5; target `targets/flat-orthonormal-bases`). This paper now says so in the abstract, in Section 1.2 (new comment (d)), Section 1.3, Section 1.4 and Section 8 (new title "Two large clusters"); all sentences that called these cases open, and the passages on a "missing lemma", are removed or rewritten. What stays open: Problem 1 (a weight) for general sets, and explicit bases where only existence is known.

No theorem, lemma, proof, constant, table entry or script changed; the explicit weights, bases and constants of Theorems A–H are not contained in the companion paper. The acknowledgment is the sentence prescribed for new versions; the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 3.1".
29 pages. `main.tex` md5 `2749e3437128f8776eb0e3e5b551539a`, `main.pdf` md5 `7c6cd540e6834179322d705d4739d9b1`; clean log (no overfull boxes).
The companion paper is a draft that waits for its two paper audits. **If the numbers of its Theorems 1, 3, 4 or Corollary 5 change, the citations here must be changed.**
Version 3, the audited text: `main.tex` md5 `65bc3400fdda55a6ec4150aed4f8e71e`, `main.pdf` md5 `ae906f60d5a5ea67629b70db9efb15ad`; its record follows. Statements in this record on what is open describe the state of 9 December 2026.

# Status — paper/bounded-onb-exponentials

## Version 3: FINAL (2026-12-09 12:09 PT; both version-3 paper audits passed with fixes and both confirmed version 3, revision 1 with PASS: `AUDIT_paper_1_v3.md` and `AUDIT_paper_2_v3.md`, sections "Confirmation round (version 3, revision 1)"; `main.tex` md5 `65bc3400fdda55a6ec4150aed4f8e71e`, `main.pdf` md5 `ae906f60d5a5ea67629b70db9efb15ad`, 29 pp.)

### Version 3, revision 1 (confirmed)

- Revision (2026-12-09) of the version 3 draft after both version 3 paper audits returned PASS WITH FIXES:
  `AUDIT_paper_1_v3.md` (R1–R7, seventeen replacements) and `AUDIT_paper_2_v3.md`, §2 (R1–R8); both committed in
  479dfac4 and read in full. The audit files and `code_audit1_v3/`, `code_audit2_v3/` were not touched; `code/` was
  not changed. No git writes.
- `main.tex` md5 **65bc3400fdda55a6ec4150aed4f8e71e**, `main.pdf` md5 **ae906f60d5a5ea67629b70db9efb15ad**,
  **29 pp.** (draft: `main.tex` 2da3a2b86b75ce79c15c2a53352962f5, `main.pdf` 56d449f62bb49385d4b1ca21a49d8d0b, 28 pp.).
  The extra page comes from the proof of (1.1) in Lemma 7.1(b) and the longer evidence statements in Remark 7.20 and §8.
- Build: /tmp/v3r1build, four pdflatex passes. No undefined references or citations, no multiply defined labels and no
  LaTeX warnings. The same two overfull boxes as in the draft remain: 2.05 pt (proof of Proposition 7.14) and 2.10 pt
  (Step 4 of the proof of Proposition 7.19), none > 5 pt. One underfull vbox (badness 10000) is on p. 27, the full
  text page before Table 1; it leaves no visible gap. Only `main.pdf` was copied back.
- Unchanged: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}` (pdfinfo:
  Author "Curated by Paata Ivanisvili", Creator and Producer empty), the title and the prescribed acknowledgment line. No statement or constant of a theorem changed. A search of `main.tex` and
  this file for company, product and lab names and for e-mail addresses finds only the acknowledgment line.
- Answer unchanged: N187 stays PARTIAL (stronger).

### Check of audit 1's R1 argument (done before inserting it)
- Logic. For N distinct points, H(Ξ) is N-dimensional and translation invariant. Its nonzero elements are entire, so
  they do not vanish on intervals, and ∫_{−1/2}^{1/2} u v̄ is an inner product on H(Ξ). For an orthonormal basis (v_k)
  in this inner product, ∫Σ_k|v_k|² = N, so Σ_k|v_k(y₀)|² ≤ N at some y₀ ∈ [−1/2, 1/2]. Since
  Σ_k|v_k(y₀)|² = max{|v(y₀)|² : ∫_{−1/2}^{1/2}|v|² = 1} (Cauchy–Schwarz), this gives the bound
  |v(y₀)|² ≤ N∫_{−1/2}^{1/2}|v|².
- Applying this to v(· + x − y₀) uses the window [x−y₀−1/2, x−y₀+1/2] ⊂ [x−1, x+1], which lies in 3I = [−1, 2] for
  x ∈ I = [0, 1]. The scaling y ↦ a + |I′|y maps H(Ξ) onto H(|I′|Ξ), so the bound holds for every interval. Hence
  K_{1_{3I}}(x, x) ≤ N on I, with constant 1. The argument is correct.
- Numerically (/tmp/v3r1/be_check.py, mpmath at 60 digits, kernel e*G⁻¹e with exact Gram entries; not stored in the
  repository): on four sample sets (N = 5 to 8, including two clusters of 4), max_I K_{[−1,2]}(x, x)/N is 0.24–0.36,
  and every intermediate step of the argument holds.

### Fixes: audit, item, location (compiled numbering), done

| Audit | Item | Location | Done |
|---|---|---|---|
| 1 | R1: constant 1 in (1.1); the five-line averaging and translation proof | Lemma 7.1(b), proof | yes, verbatim |
| 1 | R2: "only place" sentence | paragraph after Lemma 7.1 | yes, verbatim |
| 1, 2 | R3 (both): Muldoon removed from the fixed-argument monotonicity | §1.4, third paragraph | yes, merged; see merge decision 1 |
| 1, 2 | R4a (both): constants obtained only by a reconstruction labelled | §1.5, end | yes, merged (2.86, the bound after Lemma 6.6, 177, 10.72, T_i, 2190) |
| 1, 2 | R4b (both): the same after the proof of Theorem G | §7.6, paragraph after the proof | yes, merged |
| 1 | O5 = audit 2 O1: local labels for 2.86 and the bound after Lemma 6.6 | §1.3; after Lemma 6.6; Remark 6.10(a) | yes ("independent, unaudited … not given here") |
| 1 (R5), 2 (R6) | pass numbering | §1.5, first sentence; "In the fourth pass" | yes, merged: four passes in the record, the third not audited and not used |
| 1 (R6a), 2 (R7) | the essential open case is min(n, m) → ∞ | §8, "Two large clusters"; also §1.3 and the last paragraph of §8 | yes, merged |
| 1 (R6b), 2 (R5e) | "degrades exponentially in m" | §8, "Two large clusters" | yes, audit 1's "numerically, degrades roughly geometrically" |
| 1 (R6c), 2 (R5a–c) | "Cancellation is needed"; the n^{1/2} growth | §8, cancellation paragraph | yes, merged; factors 1.292–1.391 (merge decision 3) |
| 1 | R6d: mean of the squared diagonal coefficients | §8, cancellation paragraph | yes, 0.0067–0.153 (merge decision 4) |
| 1 (R6e), 2 (R5d) | "a proof … must use cancellation" | §8, cancellation paragraph | yes, merged |
| 1 (R6f), 2 (R5f) | "cannot be uniform in m" | Remark 7.20(c) | yes, merged; "grows exponentially" also changed to "grows rapidly in m in the computed cases" |
| 1 (R7a), 2 (R2) | C ≤ 649.49 | proof of Theorem G | yes, 649.50 |
| 2 | R1: α and C of Theorem F | §7.5, paragraph after the proof of Theorem F | yes; K_m, δ, a(δ), n₀ and (n₀+m)^{1/2} re-rounded too |
| 1 | R7b: 0.560, 2.054 | Remark 7.20(a) | yes, 0.561, 2.055 |
| 1 | R7c: 1.168 | Remark 7.20(a) | yes, 1.169 |
| 1 (R7d), 2 (R8a) | good-pair constants 1.50 → 1.503 | §1.3, last sentence of the paragraph after Theorem H | yes, merged (audit 2's two blocks; b_{1.24} < 1.6912) |
| 1 (R7e), 2 (R8b) | the same | Remark 7.20(b) | yes, merged; see merge decision 5 |
| 1 | O1: (1.1) with constant 1 versus the theorem of [BE] | §1.1, after (1.1) | yes |
| 1 | O3: cite both scripts for a₁ and Q | Remark 7.20(a) | yes |
| 1 | O4: parameter ranges; λ_min values | Remark 7.20(b) | yes (exact ranges; λ_min as ranges over n) |
| 2 | O2: "c′, c″, c_Δ cannot be improved"; "attained asymptotically" | Remark 7.10; §1.4 | yes, softened to a numerical statement; the Debye-limit proof was not added |
| 2 | O3: window values | §8, "Numerical evidence for m = n" | yes (1.70; grids described) |
| 2 | O4: "must use the structure of V" | §8 | yes ("will presumably have to use") |
| 2 | O5: "a variant of" Sonin's argument; energy probe | §1.4; proof of Lemma 7.11; after Theorem G | yes |
| 2 | O7: "concerns in particular gaps of order n_*" | §1.4, Theorem C sentence | yes |
| 2 | O8: 0.888579 → 0.888580 in the product | proof of Theorem E | yes |
| — | safe-direction rounding of every other number touched (table below) | §7.3, §7.4, §7.6, Remarks 7.10, 7.20, §8 | yes |
| 1 | O2: sharper kernel constants 6.33N, 34.5N | §8 | not applied (optional; 9.49N and 51.7N stay valid) |
| 1 | O6: the two overfull boxes of 2 pt | — | not changed (< 5 pt) |
| 2 | O6: docstrings in `code/` | `code/` | not applied (optional; outside `main.tex`; the outputs are unchanged) |

### Roundings: recomputed value, displayed value, direction
Upper bounds are rounded up, lower bounds down, attained values ("reaches", "exceeds") toward the bound they test, and
ranges outward. Values from ball arithmetic (`consts.py`, rerun in /tmp) or from the stored outputs in `code/`;
values stored with 3–4 digits are rounded outward at the next digit.

| Quantity (location) | Recomputed | Displayed | Direction |
|---|---|---|---|
| α, m = 2, 3, 4 (§7.5) | 0.1195803102, 0.0141264483, 0.0011780708 | ≥ 0.11958, 0.014126, 0.001178 | down (draft: 0.1196, 0.01413 were above) |
| K_m, m = 2, 3, 4 (§7.5) | 61.25162797, 66.63577851, 72.01992905 | < 61.252, 66.636, 72.020 | up (draft 61.25 was below) |
| δ, a(δ) for ε = 1/2 (§7.5) | 0.5512855984, 2.889908851 | 0.55128…, < 2.890 | δ truncated (defined constant); a up |
| n₀, m = 2, 3, 4 (§7.5) | 326941.879, 27727046.935, 4657117482.862 | 326942, 27727047, 4657117483 | exact ceilings (draft 2.77·10⁷ was below) |
| C for n ≥ n₀ (§7.5, proof of Theorem G) | 62.64715751, 649.4918286, 8993.000855 (8993.0096 with the coarser α of `hd3_and_sep.py`) | ≤ 62.65, 649.50, 8993.01 | up (draft 649.49 was below) |
| (n₀+m)^{1/2} (§7.5) | 571.79017, 5265.64811, 68243.07648 | < 571.8, 5265.7, 68243.1 | up (draft 6.82·10⁴ was below) |
| T₀, T₁ (proof of Theorem E) | 1.78817183192, 4.20493704201 | < 1.788172, < 4.204938 | up (draft 4.204937 was below) |
| B_V below the switch; (m_{1.24}M_{1.24})^{1/4} | 9.98593149916; 0.88857932268 | < 9.985932; 0.888580 in the product | up; 9.985932·0.888580 = 8.87329946 < 8.8733 and above C = 8.87329225 |
| λ_max(A), ‖X‖², λ_min(G) (Theorem E, above) | 4.70177970722, 0.7383287407, 0.2616712593 | < 4.701780, ≤ 0.738329, ≥ 0.261671 | up, up, down |
| 4/(3·1.755), sin(φ₀ − 0.36) | 0.7597340931, 0.7649472429 | < 0.759735, > 0.764947 | up, down |
| b₃(1 + a(0.36)) | 4.281983162 | < 4.281984 | up (draft 4.281983 was below) |
| B_V above the switch, from the displayed inputs | 2^{1/2}·4.281984·0.261671^{−1/2} = 11.8381065 (exact B_V 11.83809827) | < 11.83811; 11.83811·0.641949 = 7.5994629 < 7.5995 | up |
| r, β, c′, c_Δ, c″, a₋ (§7.3) | 0.429655958962, 1.68832756737, 0.860494551744, 0.452796673279, 3.06629906159, 0.160705715034 | < 0.4296560, 1.6883275…, < 0.8604946, < 0.4527967, < 3.066300, < 0.1607058 | up; β truncated (defined constant); draft c″ and a₋ were below |
| η̄ = (1 + a₋)/2 (Proposition 7.14) | 0.580352857517 | < 0.580353 | up |
| HD₃: T_i; B_V; C (Proposition 7.14, Theorem G) | 21.97510, 91.91229, 96.47168; 231.0269952; 205.2858109 | ≤ 21.976, 91.913, 96.472; < 231.03; ≤ 205.29 | up (unchanged; "=" became "<") |
| Remark 7.10: ratio for d_j, ratio for d_j^{(2)}, max ΛΔ_k; 1 + c_Δ | 0.999036, 0.997291, 1.4520292 (`bessel_checks.txt`); 1.452796673 | exceed 0.99903, 0.99729, 1.45202; < 1.4527967 | attained values down; bound up |
| Remark 7.20(a): actual tails, m = 2; proved | 0.56045, 2.05449; 1.78817, 4.20494 | ≤ 0.561, 2.055; 1.789, 4.205 | up (draft 0.560, 2.054 and 1.788 were below) |
| Remark 7.20(a): ‖X‖², sup of r_l; proved | 0.288903, 1.16815; 0.738329, 4.281983 | ≤ 0.289, ≤ 1.169; 0.739, 4.282 | up (draft 1.168 and 0.738 were below) |
| Remark 7.20(a): min Λ²(ω_{k+1} − ω_k); bound −a₋ | −0.156753; −0.1607057 | reaches −0.15675; −0.160706 | attained value toward 0; bound down |
| Remark 7.20(a): max τ′; bound 1 + c_Δ | 1.4470537; 1.4527967 | reaches 1.44705; 1.4528 | down; up |
| Remark 7.20(a): max modulus of a₁; max ratio for Q (`bessel_checks.txt`) | 0.19666; 0.67892 | ≤ 0.197; ≤ 0.68 | up (`worpitzky_check.txt`, boundary only: 0.1957, 0.6779, as printed) |
| Remark 7.20(b): largest second-block supremum | 1.6861 (m = 8, n = 512, D/n = 0.25) | ≤ 1.687 | up |
| b_{1.24}; Chebyshev block supremum, n ≥ 128 | 1.69118864933; 1.691188 | > 1.6911 (and < 1.6912 in §1.3); exceeds 1.6911 | down / up as compared |
| Good-pair constant b_{1.24}(m_{1.24}M_{1.24})^{1/4} | 1.502755 | < 1.503 | up |
| λ_min(G), D/n = 1.17, m = 2, 3, 4, 8, n ∈ {32, 128, 512} | 0.7030–0.7175, 0.4566–0.4767, 0.2506–0.2650, 0.005957–0.006971 | [0.70, 0.72], [0.45, 0.48], [0.25, 0.27], [0.0059, 0.0070] | outward |
| λ_min(G), D/n = 6, same m and n | 0.9976–0.9977, 0.9937–0.9943, 0.9885–0.9887, 0.9367–0.9373 | [0.997, 0.998], [0.993, 0.995], [0.988, 0.989], [0.936, 0.938] | outward |
| Remark 7.20(c): head-domination ratio, m = 2, 4, 8 | 2.139, 11.62, 349.0 | 2.14, 11.6, 349 | reported values, nearest (unchanged) |
| §1.3: second blocks; Chebyshev block; good-pair constants | 1.6861; ≤ b_{1.24} = 1.6911886; 1.502755 | ≤ 1.69; b_{1.24} < 1.6912; below 1.503 | up |
| Energy probe, m = 3, at Λ = 2.2(n+1); at the switch (after Theorem G) | 0.4803–0.6600 (n ≤ 512, increasing in n); 1.0109–1.1548 | ≤ 0.661; between 1.01 and 1.155 | up; outward |
| §8: λ_min(G), n = m = 64, L = 3, D/n = 1.5 | 2.72·10⁻³⁶ | about 2.7·10⁻³⁶ | reported, nearest (draft 3·10⁻³⁶) |
| §8: b_{1.24}²/2 | 1.43005952 | 1.430… | truncated |
| §8: kernel ranges, L = 3; L = 1.24 | 0.606–0.785; 1.326–1.505 | [0.60, 0.79]; [1.32, 1.51] | outward (unchanged) |
| §8: kernel constants; w_a | 9.4835, 51.666; 0.316339, 0.358427 | ≤ 9.49, 51.7; > 0.3163, 0.3584 | up; down (unchanged) |
| §8: ℓ¹ norms, n = 32 → 64 | 3.7533 → 4.85017 (L = 1.24, D/n = 0.6); 7.92063 → 10.94285 (L = 3, D/n = 1.5) | 3.75 → 4.85; 7.92 → 10.94 | reported, nearest |
| §8: growth factors, five cases | 1.29224, 1.35877, 1.38343 (L = 1.24, D/n = 0.6, 1.17, 1.5); 1.38156, 1.39076 (L = 3, D/n = 1.5, 2) | between 1.292 and 1.391; 2^{1/2} > 1.414 | outward; down |
| §8: mean of the squared coefficients Q_{n+j,j} | 0.006789–0.152932 | between 0.0067 and 0.153 | outward |
| §8: Gram–Schmidt with W_{1.24}, D/n ≤ 1.65, n = m ∈ {32, 64} | 1.677–1.691 | between 1.67 and 1.70 | outward (draft "1.68–1.69": the top was below) |
| §8: Gram–Schmidt, L = 3, D/n = 1.5, n = m = 16, 32, 48, 64; 192 | 1.596, 1.980, 2.076, 2.142; 2.742 | 1.60, 1.98, 2.08, 2.14; reaches 2.74 | reported, nearest; attained down |
| §8: Löwdin, L = 3, D/n = 1.5, n = m ≤ 192 | 1.562–1.915 | between 1.56 and 1.92 | outward (unchanged) |
| §8: window maxima of the smaller Gram–Schmidt supremum, n = m = 32, 64, 128 | 1.693 (L = 1.24, D/n = 1.8), 1.887 (D/n = 1.95), 2.186 (D/n = 1.9) | ≤ 1.70, 1.89, 2.19 | up (draft 1.69 was below) |

### Merge decisions and deviations from the audit texts
1. Muldoon (audit 1 R3, audit 2 R3). Audit 1's clause "which extends a result of Muldoon [Mu] for equal order and
   argument" was not used. Landau's Theorem 2 (fixed x, monotone in ν) and Muldoon's theorem (J_ν(ν)/J_{ν+1}(ν),
   argument equal to the order) are different statements, and an extension of one by the other could not be verified.
   The text reads: "it follows from a theorem of Landau [La2, Theorem 2] (Remark 7.10); Muldoon [Mu] proved a related
   monotonicity for equal order and argument." This removes the misattribution, as both audits require, and keeps [Mu]
   cited.
2. Pass numbering (audit 1 R5, audit 2 R6). The record's numbering is used: four passes, the third not audited and not
   used, and the two-cluster round is the fourth. The explanation follows audit 1. Merged R4a says "(fourth pass)".
3. Growth factors (audit 1 R6c). Audit 1's range "1.29–1.39" became "1.292–1.391", because the largest factor is
   1.39076 > 1.39. Audit 2's "1.29 and 1.38" covers two of the five computed cases; all five are now covered.
4. Mean of the squared coefficients (audit 1 R6d). The lower end "0.007" became "0.0067", because the smallest stored
   value is 0.006789 (L = 3, n = 64, D/n = 2).
5. Chebyshev block (audit 2 R8b). "Reaches 1.6912" was not used: the computed supremum 1.691188 is below
   b_{1.24} = 1.6911886 < 1.6912. Audit 1's "comes close to b_{1.24}" is used, with "(its supremum on I exceeds 1.6911 for
   n ≥ 128)".
6. §1.3 (audit 1 R7d, audit 2 R8a). Audit 2's version, which treats the two blocks separately, is used, with
   "b_{1.24} < 1.6912" instead of "= 1.6912" and "below 1.503".
7. Theorem G. "649.50" (audit 1) rather than "649.5" (audit 2); it is the same bound.
8. m = 4 in Theorem F. "8993.01" (audit 2) rather than "8993.00" (audit 1's table), because the coarser certified α of
   `hd3_and_sep.py` gives 8993.0096.
9. "Degrades". Audit 1's "numerically, degrades roughly geometrically in m" rather than audit 2's "numerically, degrades
   exponentially in m".
10. Remark 7.20(c). Audit 1's sentence is followed by the evidence: "m ≤ 8, at one value of D/n and of n for the
    head-domination ratio".
11. Essential case. Audit 2's "min(n, m) → ∞" is combined with audit 1's example m ≍ log n and its "we discuss m ≍ n,
    which contains Problem 2". The same is stated in §1.3 and in the last paragraph of §8.
12. Labels (R4). Audit 2's list (with 2.86 and the bound after Lemma 6.6, second pass) is combined with audit 1's
    "reported as independent checks … we do not claim them". Local labels were added in §1.3, after Lemma 6.6 and in
    Remark 6.10(a).

### Flagged items of the draft: status
1. Citations: as in the draft, except that both paper audits checked [La2, Theorem 2], and audit 1 checked [BE] in its
   preprint.
2. (1.1): resolved. The theorem of [BE] has the extra factor 2^{1/2} for p = 2. The constant-1 form is proved in
   Lemma 7.1(b), and §1.1 says so after (1.1).
3. The reconstruction's constants: now labelled independent, unaudited and not proved here (§1.5 and locally).
4. n_1(m), T(m) and C(m) for m ≥ 4: not explicit, as stated.
5. C(m, ε) of (7.12): checked by the hostile audit and by both paper audits in ball arithmetic.
6. Numerics: now stated as evidence (§8, Remarks 7.10 and 7.20(c)), with the computed ranges and grids.
7. Pass numbering: resolved (§1.5).

## Version 3: draft (both paper audits: PASS WITH FIXES; superseded by revision 1 above)

- Written 2026-12-09 in place of version 2 (`main.tex`, `main.pdf`). The records of version 2 (FINAL, 18 pp.) and of
  version 1 are kept below, unchanged; their numbering is that of their versions.
- `main.tex` md5 **2da3a2b86b75ce79c15c2a53352962f5**, `main.pdf` md5 **56d449f62bb49385d4b1ca21a49d8d0b**, **28 pp.**
  (version 2, final: `main.tex` 0ac9d8b1cddce863d3d1eb849e22dcd2, `main.pdf` 4d49af7d1448479df3af4734e648260a, 18 pp.).
- Answer: **N187 stays PARTIAL (stronger)**, as in `AUDIT.md`, "Coordinator's verdict, fourth pass" (10:13 PT). Open:
  the general case and two large clusters (m ≍ n); the paper says so in the abstract, §1.4 ("We do not solve
  Problem 1. …", unchanged), §8 (Problem 3, the missing lemma; last paragraph).
- Written from `targets/bounded-onb-exponentials/`: `AUDIT.md` (fourth-pass verdict; md5
  a385c974f2f561aa7bc55849ca80910b), `constructor_D.md` (md5 196a27c1d657a1a8e3b2a535fc985988), `audit_hostile_D.md`
  (md5 3b66114bb23a250bfa21946cb8ff4618; fixes M1–M4 and M6 applied, M5 concerns a coordinator file),
  `blind_reconstruction_D.md` (md5 11b286d6b1cc31cd53effcbb7661796d; levels 1 and 2), `blind_statements_D_level2.md`
  (orientation).
- Build: in /tmp, four pdflatex passes (pdfTeX, TeX Live 2023): no undefined references or citations, no multiply
  defined labels. Overfull boxes: two remain, 2.05 pt (proof of Proposition 7.14) and 2.10 pt (Step 4 of the proof of
  Proposition 7.19), none > 5 pt. A first build had five > 5 pt (54.0, 9.9, 32.0, 45.6, 86.6 pt); all were removed by
  displaying the Bell recursion and the matrix A, and by rewording three paragraphs. Only `main.pdf` was copied back.
- Unchanged: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}`, title and
  short title, and the acknowledgment line the prescribed acknowledgment sentence pdfinfo: Author
  "Curated by Paata Ivanisvili", Creator and Producer empty. A search of `main.tex`, `code/` and this file for company,
  product and lab names and for e-mail addresses finds only the acknowledgment line (the `@` in `code/` are matrix
  products). Normalisation e_D(x) = e^{iDx} throughout (§1.2 and the first paragraph of §7).

### Changes from version 2
1. Abstract: two sentences on the two-cluster results (constant depending only on min(n, m); 8.88 for m = 2, 5266 for
   m = 3; explicit for |D| ≥ (1+ε)(n+m)/√2; the tools) and one on the open case (the missing lemma, the kernel
   condition, slow numerical growth). MSC: 30B70 added; keywords: "Bessel functions, continued fractions".
2. §1.3: Ξ_{n,m,D}; Theorems E, F, G, H (H(b) = Corollary 4′); a paragraph on the constructions and the method.
3. §1.4: a credit and novelty paragraph (classical ingredients with references: DLMF 10.6.1–2, 10.10.2, Worpitzky [LW],
   Sonin [Sz, §7.31]; monotonicity in the order known: Muldoon [Mu], Landau [La2, Theorem 2]; new as far as we can
   tell: Lemma 7.4, the upper constants of Lemma 7.9, the polydisc bounds of Lemma 7.15, head domination).
4. §1.5: "three passes"; the third pass (= the fourth pass of `AUDIT.md`) with the hostile audit and the blind
   reconstruction at levels 1 and 2, the independent constants 177, 10.72, 2190 and T_i ≤ 2.62, 13.39, 18.57, and the
   hypothesis ρ ≤ (1−θ)/2. §1.6: §7, the new scripts, the remarks with numerics.
5. §7 (new), "Two clusters, one of them of fixed size": §7.1 Lemma 7.1 (reductions; (b) the N^{1/2}-good pair from
   (1.1)), the construction and (7.2), Lemma 7.3 (λ_min and dual-vector criteria); §7.2 Lemma 7.4 (structure, Bell
   polynomials), (7.5), Proposition 7.6 (moved from version-2 §7, Proposition 7.2, and extended from l < n to all
   l ≥ 0); §7.3 (7.8), Lemma 7.9 (node spacing), Remark 7.10 (monotonicity; near-sharpness), Lemma 7.11 (Sonin);
   §7.4 proof of Theorem E; §7.5 proof of Theorem F, (7.12); §7.6 Lemma 7.13, Proposition 7.14 (HD₃), proof of
   Theorem G, the independent constants and the energy probe; §7.7 DLMF (10.10.2) and Worpitzky's theorem stated,
   Lemma 7.15 (with 0 < ρ ≤ (1−θ)/2; ρ = (1−θ)/3 used), Lemmas 7.16, 7.17, Proposition 7.19 (HD_m), proof of Theorem H,
   Remark 7.20 (numerics).
6. §8 (was §7; Remark 7.1 → 8.1, Problem 2 and Table 1 keep their numbers): the definition of r_l now refers to §7 and
   the copy of Proposition 7.2 is removed; "What is known" adds Theorems D–H and C̃(n); new paragraphs "Two large
   clusters: what is missing" with Problem 3 (flat basis of the remainder space), the proved kernel bounds 9.49N and
   51.7N, the numerical kernel ranges [0.60, 0.79] (L = 3, fixed per M1) and [1.32, 1.51] (L = 1.24); "Cancellation is
   needed" (ℓ¹ norms roughly like n^{1/2}); "Numerical evidence for m = n" (1.60 → 2.74 for GS, 1.56–1.92 Löwdin,
   1.68–1.69 with W_{1.24}, window maxima 1.69/1.89/2.19). Last paragraph: Problem 3 and the constants C(m).
7. Bibliography: [La2], [LW], [Mu], [Sz] added.
8. `code/`: copied from `code_D/` (`fixed_m_scan.py`, `equal_kernel.py`, `equal_l1.py`, `m2_checks.py`,
   `hd3_and_sep.py`, `worpitzky_check.py`, `lemma_z_check.py`, `energy_m3_probe.py` and their 20 `.txt` outputs) and
   from `code_hostile_D/` (`bessel_checks.py`, `consts.py`, `dual_gram.py` and their `.txt` outputs; not the `.log`
   files); 46 files, 276 KB in total, all text, largest 16 KB. `consts.py`, `m2_checks.py` and `hd3_and_sep.py` were
   re-run from a /tmp copy of `code/`; their outputs agree with the copied `.txt` files.

### Numbering map (constructor_D → paper)
Theorem 1 → Theorem E; Theorem 2 → Theorem F; Theorem 3 → Theorem G; Theorem 4 → Theorem H(a); Corollary 4′ →
Theorem H(b); R0–R3 and the swap → Lemma 7.1 and the construction ((7.2)); Lemma H → Lemma 7.3(b); Lemma S → Lemma 7.4;
`prop:remainders` → Proposition 7.6; R1 → Lemma 7.9; R2 → Lemma 7.11; Lemma E → Lemma 7.13; HD₃ → Proposition 7.14;
Lemma A → Lemma 7.15; Lemma T → Lemma 7.16; Lemma Z → Lemma 7.17; HD_m → Proposition 7.19; numerics N, N′ → Remark 7.20
and §8.

### Items: checked by both / hostile only / blind only / new in the paper

| Item (paper numbering) | Checked by |
|---|---|
| Theorem E (m = 2), qualitative; Theorem F, qualitative; Theorem G (m = 3) with some explicit constant; Theorem H(a), (b) | both |
| Lemmas 7.3(b), 7.4, 7.9, 7.13, 7.15, 7.16, 7.17; Propositions 7.14, 7.19 | both (blind at level 2, from the statements) |
| Lemma 7.1(a) and the construction (7.2); Lemma 7.3(a) | both (the blind used its own equivalent λ_min criterion) |
| The constants 8.88 (Theorem E), 5266 (Theorem G), T_i ≤ 21.976, 91.913, 96.472 (Proposition 7.14) and the explicit C(m, ε) of (7.12) | hostile only |
| Lemma 7.11 (Sonin) and its use in the proof of Theorem E; the kernel bounds 9.49N and 51.7N (§8); all numerics | hostile only |
| The constants 177, 10.72 (m = 2, ε ≥ 0.6541), 2190, T_i ≤ 2.62, 13.39, 18.57 (quoted in §1.5 and after the proof of Theorem G, without proofs) | blind only |
| The hypothesis ρ ≤ (1−θ)/2 in Lemma 7.15 | blind only (found there; stated in the paper) |
| Lemma 7.15(b) at every point where all a_j have modulus ≤ 1/4 (not only on the polydisc), so that (d) applies at (μ+1, Λ′); holomorphy of Q via Montel/Vitali | new in the paper |
| Lemma 7.15(c): identification of the limit with the Bessel ratio by a contraction argument (idea from the blind) | new in the paper (as written) |
| Proposition 7.6 for all l ≥ 0 (version 2: l < n); Lemma 7.1(b) (N^{1/2}-good pair via (1.1), (2.1), Proposition 2.8) | new in the paper |
| Remark 7.10: the fixed-argument monotonicity attributed to Landau [La2, Theorem 2], Muldoon's theorem stated as equal order and argument | new in the paper (correction of M3) |
| Problem 3 (from the constructor's "missing lemma") | new in the paper (a question, nothing to verify) |

### Flagged items
1. Citations not read in the original: Muldoon [Mu] (statement quoted from [La2, §2]; bibliographic data from the
   hostile audit, issue number omitted); Landau [La2, Theorem 2] read from a garbled text extraction and checked
   numerically; Worpitzky's theorem cited as [LW, pp. 35–36] from secondary sources; Szegő [Sz, Theorem 7.31.1] from an
   OCR copy; DLMF (10.17.3) not re-fetched. M3's attribution of the fixed-argument monotonicity to Muldoon was wrong:
   Muldoon's theorem is about J_ν(ν)/J_{ν+1}(ν).
2. The inequality (1.1) of [BE] now enters proofs (Lemma 7.1(b): finitely many n in Theorems F, G, H, and the overall
   constant 5266 of Theorem G); [BE] was not read, its statement is taken from [NOT, (9)] as in version 2.
3. The independent constants (177, 10.72, 2190, T_i ≤ 2.62, 13.39, 18.57) are quoted without proofs.
4. n_1(m), T(m) and C(m) for m ≥ 4 are not explicit (stated in Remark 7.20(a) and §1.3).
5. The explicit C(m, ε) of (7.12) was checked by the hostile audit only; the blind reconstruction gave it qualitatively.
6. Numerics: the ℓ¹ growth "roughly like n^{1/2}" rests on n = m = 32, 64 only; the L = 3 kernel range uses one entry
   at n = 192; the n = 128 window grid is incomplete (both as in `constructor_D.md`).
7. The paper's "third pass" (§1.5) is the fourth pass of `AUDIT.md` (the third pass, `constructor_C.md`, was not audited
   and is not used).

## Version 2: FINAL (2026-12-08 23:07 PT; both version-2 paper audits passed with fixes and both confirmed version 2, revision 1 with PASS: `AUDIT_paper_1_v2.md` and `AUDIT_paper_2_v2.md`, sections "Confirmation round (version 2, revision 1)"; `main.tex` md5 0ac9d8b1cddce863d3d1eb849e22dcd2, `main.pdf` md5 4d49af7d1448479df3af4734e648260a, 18 pp., source commit 6489b1d1). History: Version 2, revision 1 — awaiting confirmation by both paper auditors (2026-12-08 23:04 PT, revision by the coordinator: both v2 audits PASS WITH FIXES; applied audit 2's R1 (Remark 6.10(b) numerical), R2 (abstract and §1.3: complement of the first cluster), R3 (the eight n values), audit 1's fix 1b ("appears to be needed"), fix 2 (r_θ = 0.4296559…, product 3.709798…) and fix 4 (§7, bound not uniform in D/n; none for l = n−1 when D ≤ √2 n); `main.tex` md5 0ac9d8b1cddce863d3d1eb849e22dcd2, `main.pdf` md5 4d49af7d1448479df3af4734e648260a, 18 pp., four pdflatex passes, no warnings; see REVISIONS.md "Version 2, revision 1"). History: Version 2: draft (awaiting two paper audits)

- Written 2026-12-09 in place of version 1 (`main.tex`, `main.pdf`). The record of version 1 (FINAL, 13 pp.) is kept
  below, unchanged except that its section headings now say "Version 1"; its numbering is that of version 1.
- `main.tex` md5 **1fd31ffc0eb9e04f2ab5704e88c31a77**, `main.pdf` md5 **ba44e979cc3e6a4b73788f7afd840b74**, **18 pp.**
  (version 1, final: `main.tex` 294b91b8c3804a7ecb828d002659f1e2, `main.pdf` 5ee41c453300803c76b3bce33ba244b6, 13 pp.).
- Answer: **N187 stays PARTIAL (stronger)**, as in `AUDIT.md`, "Coordinator's verdict, second pass" (20:50 PT). The
  general case and Problem 2 (two clusters at distance D ≍ n) remain open, and the paper says so: abstract (last
  sentence), §1.4 ("We do not solve Problem 1. …", unchanged), §7 (last paragraph, list of open questions).
- Build: in /tmp, four pdflatex passes (pdfTeX 1.40.25, TeX Live 2023): no warnings, no undefined references or
  citations, no overfull or underfull boxes. A first build had two overfull boxes (10.5 pt in the proof of Lemma 6.9(a),
  45.1 pt in a display of the proof of Theorem D); both were removed (an abbreviation β_ν for the power-series constant;
  the display split in two). Only `main.pdf` was copied back.
- Unchanged: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}`, title and
  short title, MSC, and the required acknowledgment line before the bibliography (same wording). pdfinfo: Author
  "Curated by Paata Ivanisvili", Creator and Producer empty. A search of `main.tex`, `code/` and this file for company,
  product and lab names and for e-mail addresses finds only the acknowledgment line (the `@` in `code/` are matrix
  products). Only text files were diffed or searched; the PDF was not text-processed. Keywords: "Jacobi–Anger expansion"
  added.
- Written from `targets/bounded-onb-exponentials/`: `AUDIT.md` (second-pass verdict), `constructor_B.md` (md5
  023a6f14f732e6adfde739d9aebb81e0; §3, §4.1), `audit_hostile_B.md` (md5 30b8ee51d975cf9c17f56c5a005c1bf5; all fixes
  applied, list below), `blind_reconstruction_B.md` (md5 2d5c77a63b8673fee546a440f62528a7; its constant 2.86 and its
  sharper form of Lemma 6.6 appear only as "an independent proof gives"), `blind_statements_B.md` (orientation).
  `constructor_C.md` (third pass, unaudited) was read; nothing from it is used.

### Changes from version 1
1. Abstract: a sentence on Theorem D (constant 3.31; a semicircle law on an interval whose length depends on D/n;
   partial sums of the Jacobi–Anger expansion by a contour shift) and one on Proposition 7.2 (for D ≥ 1.56n a bounded
   basis of the second cluster orthogonal to the first, without control of its orthonormalisation).
2. §1.3: Theorem D, and a paragraph (the basis; why two weights; Lemma 6.6; 3.31 not sharp, "an independent proof gives
   2.86", numerically about 1.50; modulation; Proposition 7.2 and what is missing).
3. §1.4: a credit paragraph for Theorem D, Lemma 6.6 and Proposition 7.2.
4. §1.5 Verification (new). §1.6 Organisation (was §1.5): §§6–7, the scripts, the ball-arithmetic check.
5. §6 (new), "A point of multiplicity n and one more point": §6.1 semicircle weights W_L, (6.1), (6.2), Lemma 6.3;
   §6.2 Lemmas 6.5, 6.6 ((6.7), (6.8)) and a comment (numerical ratio; the sharper independent bound); §6.3 Lemma 6.9;
   §6.4 proof of Theorem D; Remark 6.10.
6. §7 (was §6; Remark 6.1 → 7.1; Problem 2 and Table 1 keep their numbers): the sentence before Problem 2 rewritten (its
   version-1 parenthetical "already the point 0 with multiplicity n ≥ 2 together with the single point D = n is not
   covered" removed); "What is known" extended (Theorem D, Proposition 7.2); new paragraph "The second cluster at
   distance D ≥ 1.56n" with Proposition 7.2, (7.3) and what is missing (Gram matrix Id − X^*X, numerics); last paragraph:
   "with bases that are flat on I" → "with bases whose supremum on I is close to the barrier" (same content, opt/λ ≤ 1.023
   in Table 1), and in the open list the further test case (0 with multiplicity n plus one point) is removed, since
   Theorem D settles it, and Problem 2 is refined (D ≥ 1.56n: orthonormalise the remainders; D < 1.56n: no bound).
7. `code/`: `check_one_point.py` and `two_cluster_semicircle.py` with outputs (new); the four version-1 scripts and their
   outputs are unchanged.
- Numbering of §§1–5 is unchanged apart from §1.5 → §1.6. Coinciding numbers (as in version 1): §6.1 and (6.1), §6.2 and
  (6.2), §6.3 and Lemma 6.3, §6.4 and (6.4).

### Numbering map (constructor B → paper)
- Theorem B1 → Theorem D (statement §1.3, proof §6.4); reductions D = 0, D < 0, n = 1 as in hostile M6, M7.
- Constructor §1 (semicircle weights on intervals of length L, b_L, m_L, M_L, rescaling) → §6.1, (6.1), (6.2).
- Lemma 3.1 → Lemma 6.3 with (6.4); the description of c_m as Fourier and Laurent coefficients in (a) is the writer's,
  from [DLMF, (10.9.2)] (as in the proof of Lemma 5.2(b)).
- Lemma 3.2 → Lemma 6.5. Lemma 3.3 → Lemma 6.6 (hypothesis reduced to Λ sin ψ ≥ −p, hostile M8; indices p ≤ q).
- B1, below regime, steps 1–2 (Bessel positivity by the Sturm argument; ratio bound by downward induction) → Lemma
  6.9(a), (b). The two regimes of B1 → §6.4 with hostile S1, M1–M5.
- N1(a), N1(b) → Remark 6.10(b), (a) (hostile M9, M11); "Lemma 3.3 is 4× too large" → the comment after Lemma 6.6
  (about 0.33; hostile M10).
- Proposition B2 → Proposition 7.2 with the projection formula (7.3), written along blind Lemmas 1.1–1.2 and R3.
- §4.4 (M1, what is missing) → the paragraph after Proposition 7.2 (hostile M13). N2 → the Gram–Schmidt numbers for
  W_0 at the end of that paragraph (hostile S2).
- Not used: constructor §2 (phase-space heuristic) beyond the labelled heuristic of Remark 6.10(b), §2.3, §4.2–§4.3
  (Conjecture B3), §5; all of constructor C.

### Hostile fixes (audit_hostile_B.md) and where they are applied
- S1 (δ = 0.625 violates (3.1)): §6.4 (i), δ = 0.62, sin(φ_0 − 0.62) = 0.57365… > 1/1.755, a(0.62) < 2.86.
- S2 (N2 flatness is a grid artifact): §7, values 1.307, 1.321, 1.354 (D = 3n), 1.229, 1.240, 1.248 (4n), 1.154, 1.166,
  1.171 (6n) for n = 64, 128, 256; "These values increase with n, and the data do not show whether they stay bounded";
  grid maxima are called lower bounds. No flatness is claimed.
- M1–M3: §6.4 (ii)–(iv): 3.6738; 0.17573 and ‖R‖² > 0.82427; 5.1480; C < 3.3048. M4: v < 1/1.755.
- M5: Watson [Wa, §13.74, inequality (1)] cited directly in §6.4 (ii) (pointer to the proof of Lemma 5.4).
- M6: D = 0 via Proposition 3.1. M7: n = 1 via Proposition 4.10. M8: hypothesis (6.7) is Λ sin ψ ≥ −p only.
- M9: Remark 6.10(a): bases bounded on I by 1.70, constants at most 1.503; above the switch sup_I|g| ≤ 1.21, ‖R‖² ≥ 0.911.
- M10: worst ratio about 0.33 (comment after Lemma 6.6). M11: Remark 6.10(b) "with one fixed semicircle weight W_L".
- M12: not applicable (the constructor's §2.2 table is not used). M13: §7, "which suggests growth like log n", with the
  computed values.

### Contents and status of the new items
"Both" = confirmed by the hostile audit and the blind reconstruction (`AUDIT.md`, second pass). "Hostile only" = VALID
in the hostile audit, not reconstructed in this form. "Blind only" = from the blind reconstruction only. "New" = written
for the paper.

| Item | Statement | Source in target files | Status |
|---|---|---|---|
| Thm D | Ξ_{n,D} has a 3.31-good pair, all n ≥ 1, D ∈ ℝ | constructor B1; hostile S1, M1–M7; blind R1 (C = 2.86) | both (verified); new as far as we can tell (hostile §5) |
| §6.1, (6.1), (6.2) | W_L, b_L, m_L, M_L; C by Lemma 2.2; the values for L = 1.24, 3 | constructor §1; blind §0 | both; decimals certified by `check_one_point.py` (1) |
| Lemma 6.3 | (a) c_m as Fourier and Laurent coefficients, c_{−m} = c_m; (b) cross entries c_{k−l} − c_{k+l+2}, γ_k, Σ\|γ_k\|² = 1; (c) S_n, R, ‖R‖² > 0 | constructor Lemma 3.1; blind Lemma 1.2(a),(c) | both; (a) arranged by the writer from DLMF (10.9.2) |
| Lemma 6.5 | identity for S_n(cos φ) | constructor Lemma 3.2; hostile §4.2 | hostile only; checked numerically (part (2)) |
| Lemma 6.6 | \|A_{p,q}(φ)\| ≤ a(δ) under (6.7); a(0.62) < 2.86 | constructor Lemma 3.3; hostile §4.3, M8; blind R2 | both (verified); new as far as we can tell |
| after Lemma 6.6 | worst ratio about 0.33; sharper bound (2/π)[log cot(δ/4) + 2 + δ] | hostile M10; blind R2 | ratio: evidence (part (3)); sharper bound: blind only, mentioned |
| Lemma 6.9(a) | J_ν > 0 on (0, (ν² − 1/4)^{1/2}] (Sturm) | constructor B1; blind Lemma 4.1 | both |
| Lemma 6.9(b) | q_ν ≤ r_θ for ν ≥ n + 1 (downward induction), 0 < θ ≤ 0.98 | constructor B1; hostile §4.1 | hostile only (blind: another ratio bound, Lemma 4.2 / Cor. 4.3, by a Riccati comparison) |
| §6.4, D ≤ 1.17(n+1) | L = 1.24: B_g < 3.7098, C < 3.2965 | constructor; hostile M3; blind Step 2 (2.635) | both for the regime; the written chain hostile only |
| §6.4, D > 1.17(n+1) | L = 3: steps (i)–(iv), C < 3.3048 | constructor (S1, M1–M4 errors); hostile §6 drop-in | hostile (corrected chain); the blind proves this regime by another route (Prop. 7.2 with l = 0; C ≤ 2.852) |
| §6.4 (iii) | Σ_{k<n}\|γ_k\|² ≤ (4/π)(arcsin v − v(1 − v²)^{1/2}) | constructor; blind Lemma 4.4 | both |
| Rem. 6.10(a) | 3.31 not sharp; 2.86 by an independent proof; 1.70, 1.503, 1.21, 0.911 | blind R1; hostile M9 | 2.86: blind only, mentioned; numbers: evidence (part (5), = hostile `switched_bases.py`) |
| Rem. 6.10(b) | fixed semicircle weight: sup_I\|g\| grows like n^{1/6}; windows; heuristic | constructor §2, N1(a); hostile §4.5, M11 | evidence (part (6), = hostile `window_growth.py`); heuristic labelled "which we do not prove" |
| Rem. 6.10(c) | modulation | — | new; Lemma 2.5(i) |
| Prop. 7.2 | sup_{\|t\|≤1/3}\|Π(e^{iΛt}U_l)\| ≤ b_3 a(δ); D ≥ 1.56n: \|r_l\| ≤ 4.5696 < 4.6 | constructor B2; hostile §4.4; blind R3 | both (verified) |
| (7.3) | projection formula | blind Lemma 1.2(b); constructor §4.1 (sketch) | both |
| §7, what is missing | Gram matrix Id − X^*X; ‖X^*X‖_{1→1} = 1.40 … 3.47 at D = 3n, n = 16 … 1024; > 1 at D/n = 1.56, 2, 3, 4 for n ≥ 16 and at 6 for n ≥ 32 | constructor §4.4; hostile M13 | evidence (part (7)); "suggests growth like log n" is a reading of the numbers |
| §7, remainder sizes | max_l sup_{\|t\|≤1/3}\|r_l\| ≤ 1.20 | — | new numerics (part (4)) |
| §7, Gram–Schmidt for W_0 | the nine values of S2 | constructor N2; hostile S2 (`finegrid.py`) | evidence; recomputed by `two_cluster_semicircle.py`, equal to the hostile's values to the printed digits |
| §1.3 paragraph, §1.4 credits | — | `AUDIT.md`; hostile §5 | new (writer); credits as in `AUDIT.md` and hostile §5 |
| §1.5 | verification paragraph | `AUDIT.md` (both passes); version-1 record below | new (writer) |
| §7 lead-in, "What is known", open list | — | `AUDIT.md` | new (writer) |

### Items flagged for the paper auditors (version 2)
1. **One check only.** Lemma 6.5 and Lemma 6.9(b) were checked by the hostile audit only; the blind reconstruction avoids
   them (above the switch it uses the projection formula (7.3) with l = 0, below it a Riccati comparison for
   J_{ν+1}/J_ν). The written chain of constants in §6.4 is the hostile's corrected chain (its §6 drop-in). Every decimal
   inequality in §6.4 and Proposition 7.2 is certified by `check_one_point.py` part (1) (17 certified comparisons, all
   True); the paper states the needed values to the printed digits.
2. **Choice of route.** The paper keeps the constructor's route with the verified constant 3.31. The blind's 2.86 (2.64
   with its sharper bound) is mentioned only as "an independent proof gives" (§1.3, Remark 6.10(a)), and the sharper
   bound for Jacobi–Anger partial sums only in the comment after Lemma 6.6.
3. **Written for the paper** (not in the target files in this form): Lemma 6.3(a) from DLMF (10.9.2); the identification
   of the Chebyshev series with R on [−1/L, 1/L] by L² convergence and an almost everywhere convergent subsequence
   (§6.4, below the switch); Lemma 6.9(b) stated for 0 < θ ≤ 0.98 (used with θ = 0.7254); the arrangement of the proof of
   (7.3); Remark 6.10(c); the verification paragraph; the lead-in, "What is known" and the open list of §7.
4. **Citations.** Newly used: [DLMF, (10.2.1)] (Bessel's equation) and [DLMF, (10.2.2)] (power series), read on the
   DLMF pages on 2026-12-09. [Wa, §13.74, inequality (1)] is now cited directly in §6.4 (ii); it was checked for version 1
   against a scan of the 1922 edition (version-1 item 4). DLMF (10.9.2) and (10.6.1) as in version 1.
5. **Numerical statements** (evidence; no proof uses them): Remark 6.10(a),(b), the comment after Lemma 6.6 and the
   numbers of §7, from `check_one_point.py` (parts (3)–(7)) and `two_cluster_semicircle.py`. They reproduce the hostile's
   values (`switched_bases.py`: 1.6912 and C = 1.503; `window_growth.py`: 3.2456 at n = 4096; `finegrid.py`: 1.3543 at
   n = 256, D = 3n). Grid maxima are lower bounds for suprema. The log n growth of ‖X^*X‖_{1→1} (about +0.35 per doubling
   of n for n = 16 … 1024) is a numerical observation and is presented as a suggestion; the n^{1/6} growth of Remark
   6.10(b) is numerical (n ≤ 4096), with a labelled heuristic. The stated ranges ("for n ≤ 1024 and grids of D", "near the
   window", the D/n values) are exactly the computed cases.
6. **Constructor C** (third pass, unaudited) is not used; the paper contains no statement from it.
7. **Novelty.** "New as far as we can tell" for Theorem D and Lemma 6.6 rests on hostile §5 (web searches of
   2026-12-09). The paper says only that the truncation bounds "that we found concern the opposite regime" and cites none
   of them; they were not read for the paper.
8. **Version-1 wording changed** without change of content: the lead-in to Problem 2, and "flat on I" → "whose supremum
   on I is close to the barrier" in the last paragraph of §7.

### Reproducibility (`code/`, version 2)
Python 3.12.3 with numpy 2.5.5, scipy 1.18.1, mpmath 1.3.0 and python-flint 0.9.0; the directory is 104 KB. Each script
`X.py` writes `X_output.txt` next to it. Runtimes are wall clock as printed.
- `check_one_point.py` (md5 829278e09a1c83201c5bcf6819f1fa4d, output md5 d80e5ebc0025f47533094d4ad5eef0d3; 123.9 s;
  linear algebra single-threaded): (1) arb (200 bits) enclosures of b_L, (m_LM_L)^{1/4}, θ, r_θ, the tail factor
  2.193604456, a(0.62) = 2.859956802, the Watson term 0.3835856002, 3.673738484, 0.1757207181, a(0.2) = 3.308236900,
  b_3(1 + a(0.2)) = 4.569575291, and the admissible window 0.6199 ≤ δ < 0.62469626 of the above regime, with 17
  certified comparisons (all True); (2) Lemma 6.5 at 50 digits (max difference 1.37e−49); (3) worst ratio
  |A_{a,b}|/a(δ) over all admissible ranges (0.3345), Bessel values checked against arb; (4) (7.3) against the cross-Gram
  matrix (differences ≤ 1.7e−14), sizes of projections and remainders; (5) the bases of Theorem D, n ≤ 1024 (largest
  sup on I 1.6912, C = 1.5028); (6) one fixed W_L, n ≤ 4096; (7) ‖X^*X‖_{1→1}, n = 8 … 1024, D/n ∈ {1.56, 2, 3, 4, 6}.
  Adapted from `code_hostile_B/` (verify_constants.py, check_lemma33.py, switched_bases.py, window_growth.py) and
  `code_B/check_identity_JA.py`. The docstring was updated to the final numbering after the run (output unaffected).
- `two_cluster_semicircle.py` (md5 4b3a0e03797122c24ee1bd58a51b0522, output md5 0ab4dd05de00c0aff07bad4acfb1382a;
  305.1 s wall with 6 single-threaded worker processes): Gram–Schmidt of 1, …, x^{n−1}, e_D, …, e_Dx^{n−1} in L²(W_0)
  in 1500-bit ball arithmetic (acb), maximum over 4801 points of I, n ∈ {32, 64, 128, 256}, D/n ∈ {3, 4, 6}; largest
  ball radius ≤ 1.9e−261. Adapted from `code_B/two_cluster_flint.py` and `code_hostile_B/finegrid.py`.

## Version 1 (FINAL, 13 pp.) — record, with the numbering of version 1

- Target: bounded-onb-exponentials (P054-Q1; problem N187).
  - The source is F. Nazarov, R. Oberlin and C. Thiele, *A Calderón Zygmund decomposition for multiple frequencies and an
    application to an extension of a lemma of Bourgain*, Math. Res. Lett. 17 (2010), no. 3, 529–545
    (doi:10.4310/MRL.2010.v17.n3.a11), arXiv:0912.3010v1. The passage is in §1, the paragraph immediately after
    Theorem 1.1, p. 530 of the published version (arXiv TeX source `data/src/P054/main.tex`, l. 169–181, with a different
    wording).
  - §1.1 quotes the whole paragraph verbatim from the published version, from "The exponents of N in this theorem are
    optimal." to "… and the strength of the argument by Borwein and Erdelyi is to circumvent the need for it." (checked
    against the publisher's open-access PDF, kept in /tmp only). §1.1 then records how the arXiv version differs (H regarded
    as a subspace of L²(I); "a perturbation of the inner product of H which permits an orthonormal basis consisting of
    functions with universally bounded L^∞ norm, independent of N"; the factor N^{1/2} sits in the bound for ‖f_I − b_I‖₂
    of its Theorem 1.1 instead of the factor N^{−1/2} in the bound for ‖f_I‖₁), checked against `data/src/P054/main.tex`.
  - Every number cited from [NOT] is a printed number of the published version, and the bibliography entry says so:
    Theorem 1.1 with conditions (2)–(5), p. 530, the Borwein–Erdélyi estimate (9) (= (1.1) of the paper; TeX l. 264–266,
    same number), §3 after (13) (estimate the L² norm "by the norm L²(w) for some appropriate smooth weight supported on a
    larger interval than [0, 1] and use almost orthogonality of the exponential functions in the space L²(w)"), and
    §§2–5 (where the exponentials are e^{2πiξx}; "§§2–4" in revision 0, completed in revision 1 after paper audit 1, O4;
    §5 of the arXiv source, "The L^p bound", uses e^{−2πiξy} as well). The references [1] and [4] of the quoted passage are [BE] and [De].
- Answer, with the scope of `targets/bounded-onb-exponentials/AUDIT.md` (coordinator's verdict, 2026-12-08 12:16 PT,
  commit 95065593): **N187 is PARTIAL.**
  - The question is STILL OPEN, and the paper says so: abstract (last sentence: "The general question remains open."),
    §1.4 (last paragraph: "We do not solve Problem 1. Its general case, the localized case of [NOT] beyond arithmetic
    progressions, and the two-cluster case of Problem 2 below remain open."), §6 (last paragraph: Problem 1 in general, the
    localized case beyond progressions, separated sets with separation between 1 and γ_0, Problem 2, and, as a further
    test case that is not an instance of Problem 2, the point 0 with multiplicity n ≥ 2 together with one point at
    distance of order n, are listed as the open questions).
  - Proved: Theorem A (every arithmetic progression ξ_0 + jδ, 0 ≤ j < N, every δ > 0 and N, has a C-good pair with
    C = (π/√3)^{1/2} ≈ 1.3468; C = (9/8)^{1/4} ≈ 1.0299 by Proposition 4.10; the weight depends only on δ); Theorem B (the
    separated case of [NOT] with γ_0 = π(32/27)^{1/2}, C = (3/2)^{1/2}); Theorem C (polynomial clusters with gaps
    ≥ 4.6 n_*², C = (9/8)^{1/4}, and non-explicit neighbourhoods of distinct frequencies with C = 1.04); the reductions of §2.
    Problem 2 (two clusters of n frequencies at distance D ≍ n) has numerical evidence only (§6, Table 1).
  - The reading of the passage as Problem 1 (C-good pairs) is that of NOTE §2 (Problem A); §1.2 explains it in comments
    (a)–(c) and points to the weaker and stronger variants (Lemma 2.4, Remark 2.3).
- Paper: `main.tex` / `main.pdf`, **13 pp.**, titled "Bounded orthonormal bases of exponential sums after a change of
  density: arithmetic progressions" (short title "Bounded orthonormal bases of exponential sums").
  - Revision 1: `main.tex` md5 **294b91b8c3804a7ecb828d002659f1e2**, `main.pdf` md5 **5ee41c453300803c76b3bce33ba244b6**
    (revision 0: `main.tex` f22458014a4df7d41ef8b71992c1bff0, `main.pdf` acb2bf8fe593d7e49be9d59e1bf52c09, commit
    187843e7). The changes are listed in `REVISIONS.md`.
  - The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (amsart), with no affiliation, address or
    e-mail. The PDF Author is "Curated by Paata Ivanisvili"; Creator and Producer are empty; Title is the paper title.
    hyperref is loaded with `hidelinks` and `hypertexnames=false`. Preamble: amsart, one shared counter for theorem-like
    environments and equations, a lettered environment `thmL` (Theorems A–C), a `problem` environment with its own counter
    (Problems 1, 2), `definition` and `remark` styles, notation macros; MSC 2020 Primary 42C05, Secondary 42A05, 33C10, 42B20.
  - Built in /tmp with four pdflatex passes (pdfTeX 1.40.25, TeX Live 2023; revision 1 rebuilt the same way): no warnings,
    no undefined references or citations, no over- or underfull boxes. Only `main.pdf` was copied back; the directory contains no auxiliary files. A second build from
    the same `main.tex` in another /tmp directory gives a PDF that is identical after masking /CreationDate, /ModDate and
    /ID.
  - The only mention of software agents is the required unnumbered acknowledgment line before the bibliography, in the
    required wording. A search of `main.tex`, the PDF text, `code/` and this file for company, product and lab names and
    for e-mail addresses finds nothing else.
  - Numbering: Theorems A–C are lettered (stated in §1.3, proved in §§3–5). Everything else is numbered by section with
    one shared counter (equations included); Problems 1–2 and Table 1 are numbered separately. Some section and item
    numbers coincide: §1.1 and (1.1), §1.2 and Definition 1.2, §4.1 and Lemma 4.1, §4.2 and (4.2), §4.3 and (4.3).
  - Structure:
    - §1: the question (Theorem 1.1 of [NOT], verbatim quote, (1.1) = [NOT, (9)], the arXiv wording), formulation
      (Definition 1.2, Problem 1, comments (a)–(c)), results (Theorems A–C), what is new and what is known (§1.4),
      organisation (§1.5);
    - §2: (2.1), Lemma 2.2, Remark 2.3, Lemmas 2.4, 2.5, Remark 2.6, Lemma 2.7, Proposition 2.8, Corollary 2.9,
      Remark 2.10;
    - §3: Propositions 3.1, 3.2, proof of Theorem B, Remark 3.3;
    - §4: setup; §4.1 Lemma 4.1 ((4.2)–(4.4)) and the normalisation paragraph; §4.2 Lemma 4.5 ((4.6), (4.7)), the
      comparison with [Sm, Theorem 3.1], Lemma 4.8; §4.3 Lemma 4.9, proof of Theorem A, Proposition 4.10, Remark 4.11;
    - §5: Proposition 5.1, Lemma 5.2 ((5.3)), Lemma 5.4, proof of Theorem C, Remark 5.5, Lemma 5.6, Corollary 5.7;
    - §6: Remark 6.1, Problem 2, the gluing-barrier paragraph (with a labelled heuristic), Table 1, open questions;
      acknowledgment; 12 references.
- Written from `targets/bounded-onb-exponentials/`: `NOTE.md`, `AUDIT.md`, `constructor_A.md` (md5
  3a1b2ea576b92794fbd0b369f482336a, commit ab08ea2), `audit_hostile.md` (md5 2abf73ac43ab74ac410dba567b68b8e2),
  `blind_reconstruction.md` (md5 8375535a7bf079f7b734c634cef5ff34). The scripts in `code/` are new; the optimisation
  method of Table 1 is that of `code_A/tc_optimize.py`. Numbering map (constructor → paper):
  - Lemma 1.1 → Lemma 2.4 (consequences of a C-good pair) and Remark 2.3 (fixed weights; F1). Lemma 1.2 → Lemma 2.2.
    Lemma 1.3 → Lemma 2.5. Lemma 1.4 → Proposition 2.8, proved along blind H4 (ODE parametrisation Φ_η of H(η) and weak
    compactness of the admissible weights in L²(3I)) instead of the constructor's Newton basis. Corollary 1.5 →
    Corollary 2.9 (F2). Remark 1.6 → Remark 2.10.
  - Proposition 2.1 → Proposition 3.1 (F3). Proposition 3.1 → Proposition 3.2. Lemma 4.1 and Corollary 4.2 → Lemma 2.7.
    Theorem 4.3 → Theorem B (proof in §3). The constructor's comment after Theorem 4.3 (separation 1 is below the threshold
    2π/3) → Remark 3.3, with an explicit eigenvalue bound.
  - Theorem 5.1 → Theorem A, and Proposition 4.10 for the constant (9/8)^{1/4} (blind §3.4). Lemma 5.2 → Lemma 4.1.
    Lemma 5.3 → Lemma 4.5. Lemma 5.4 → Lemma 4.8(a); Lemma 4.8(b) is blind Lemma P, and (c) is its consequence on the
    middle third. Lemma 5.5 → Lemma 4.9(i)–(iii); Lemma 4.9(iv) is from blind §3.4. The consistency remarks of constructor
    §5 and blind §3.4 → Remark 4.11(a).
  - Proposition 6.1 → Proposition 5.1. Lemma 6.2 → Lemma 5.2 and the Bessel bounds of Lemma 5.4. Theorem 6.3′ →
    Theorem C (F5). Theorem 6.3 → Remark 5.5(a) (F4). Lemma 6.4 → Lemma 5.6, with the parametrisation Φ_η in place of the
    Newton basis. Corollary 6.5 → Corollary 5.7 and the last sentence of Theorem C. Remarks after Theorem 6.3′: (a) → the
    gluing-barrier paragraph of §6; (b) → the sentence after Corollary 5.7.
  - The two-cluster lemma (TC) of §6.3 → Problem 2. Remark 6.6 → Remark 6.1.
  - §7 numerics: §7.1 → Remark 4.11(b) (recomputed by `check_ap_construction.py`); §7.2 → the GS column of Table 1;
    §7.3 (Geronimus blocks) → replaced in §6 by the analogous numbers for the Chebyshev blocks of Lemma 5.2
    (`check_clusters.py`, part (6)); §7.4 → Table 1 (recomputed by `two_cluster_evidence.py`); the "further families" of
    §7.4 and the block schemes of §7.5 → not included; the heuristic reading at the end of §7.5 → the labelled heuristic in
    §6.
  - Not included: blind H5's self-contained version with gaps ≥ 8 n_*² (Theorem C is stronger); the constructor's
    geometric test family (its coarse-grid optimum did not survive refinement, constructor §7.4).

## Version 1: audit fixes and where they are applied
- F1 (Lemma 1.1: a fixed weight w_0 with m1_I ≤ w_0 ≤ M1_{3I} and bound B gives C-good pairs with
  C = max{(M/m)^{1/2}, B(mM)^{1/4}}, the same C when w_0 = 1_{3I}): Remark 2.3, with the semicircle weight as an example
  of a non-admissible w_0 (0.400 < W_0 ≤ 0.425 on I, so W_0 is C-admissible only for C > 2.49, while Theorem C gives
  (9/8)^{1/4}-good pairs after rescaling); §1.2 comment (b). Lemma 2.4 states only consequences of a C-good pair.
- F2 (Corollary 1.5: the arc reformulation holds up to absolute factors): Corollary 2.9(b) says "equivalent, up to a factor
  3 in the constants", with w dx ↔ 3w dσ (σ the normalised arc length), C′ = 3C and C = 3C′ in the proof.
- F3 (Proposition 2.1: citation of the Legendre inequality; optional sharper form): Proposition 3.1 cites
  [DLMF, (18.14.7)] with λ = 1/2 (an inequality of Lorch; C_n^{(1/2)} = P_n), i.e.
  (n + 1/2)^{1/2}(1 − t²)^{1/4}|P_n(t)| < (2/π)^{1/2}, read on the DLMF page (Release 1.2.8), and gives the sharper bound
  sup_I|u_n| < (√2/π)^{1/2} < 0.671. Szegő's book is not cited.
- F4 (Theorem 6.3 unconditional, citing Landau): Lemma 5.4(b) cites [La] (abstract: for all positive ν and real x,
  |J_ν(x)| ≤ c|x|^{−1/3}, c = 0.7857468704…, best possible); Remark 5.5(a) states the 7n_*^{9/4} version without conditions.
- F5 (Theorem 6.3′ unconditional, citing Watson §13.74 (1) and Schafheitlin): Theorem C is stated and proved
  unconditionally; Lemma 5.4(a) cites [Wa, §13.74, inequality (1), p. 447], with the monotonicity argument by Nicholson's
  integral, the limit 2/π, and Schafheitlin's elementary proof as attributed there. No statement calls the n_*² threshold
  conditional; §6 says only that the scale n² cannot be lowered within the gluing method.
- F6 (constructor §0 wording: Theorem 5.1 contains only the progression sub-case of the coarse-lattice result): §4, first
  sentence ("For δ ≥ 2π/3, Theorem A with C = 1 is a special case of Proposition 3.2"); Remark 4.11(a) ("Theorem A contains
  Proposition 3.2 only for progressions, not for subsets of lattices with gaps"). In the same spirit §1.4 says that the
  localized case claimed in [NOT] contains a progression of step δ only when (N − 1)δ ≤ C_ε N^{1−ε}, and §§1.4 and 6 list
  the localized case beyond progressions as open.

## Version 1: contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to `AUDIT.md` (hostile audit + blind reconstruction H1–H5 +
coordinator's verdict). "Hostile only" means VALID in the hostile audit but not among H1–H5. "Blind only" means proved in
the blind reconstruction only, after the constructor's version was audited.

| Item | Statement | Source in target files | Status |
|---|---|---|---|
| §1.1 | Theorem 1.1 of [NOT] with (2)–(5); verbatim quote (p. 530); (1.1) = [NOT, (9)]; arXiv wording | published PDF (in /tmp), `data/src/P054/main.tex` l. 169–181, 264–266; NOTE §1; hostile B.1 | checked against the source |
| §1.2 | Definition 1.2, Problem 1, comments (a)–(c) | NOTE §2 (Problems A, B, A(w_0)); hostile F1 | reading of NOTE §2; comments by the writer, each backed by a result of §2 or §3 |
| Thm A | every progression, C = (π/√3)^{1/2}; weight depends only on δ; Gram–Schmidt up to unimodular factors; C = 1 if δ ≥ 2π/3 | constructor Thm 5.1; blind H1; hostile | verified; new as far as we can tell |
| Thm B | γ_0 = π(32/27)^{1/2}, C = (3/2)^{1/2} | constructor Thm 4.3; blind H2; hostile | verified; the separated case of [NOT], only the constants are new |
| Thm C | gaps ≥ 4.6 n_*², C = (9/8)^{1/4}; neighbourhoods with C = 1.04 | constructor Thm 6.3′, Lemma 6.4, Cor. 6.5; hostile F5 | one proof plus the hostile check, as recorded in `AUDIT.md` (item 1); new as far as we can tell, modest |
| Lemma 2.2 | rescaling the weight | constructor Lemma 1.2; blind (T2); hostile | verified |
| Remark 2.3 | fixed weights; semicircle example | hostile F1 | F1; the example by the writer |
| Lemma 2.4 | norm equivalence and the Nikolskii inequality with C^{3/2} | constructor Lemma 1.1; hostile F1 | verified with F1 |
| Lemma 2.5 | translation, reflection, affine change of interval | constructor Lemma 1.3; hostile | hostile; elementary |
| Remark 2.6 | the route indicated in [NOT]: a C-good pair for −\|I\|Ξ gives the bound for ‖f_I − b_I‖₂ with C^{3/2} | — | writer's addition, elementary (item 3) |
| Lemma 2.7 | symmetric orthonormalisation, ‖G^{−1/2}‖_{1→1} ≤ (1 − η)^{−1/2} | constructor Lemma 4.1, Cor. 4.2; blind §0; hostile | verified (part of Theorem B in both checks); known |
| Prop. 2.8 | closure under limits, multisets included | constructor Lemma 1.4; blind H4 | verified; written along blind H4 |
| Cor. 2.9 | reduction to δK, δ < 2π/3; the arc picture up to a factor 3 | constructor Cor. 1.5; hostile F2 | verified with F2 |
| Remark 2.10 | the margin 3I∖I is necessary | constructor Remark 1.6; hostile | hostile |
| Prop. 3.1 | Legendre basis on 3I, 1-good, sup_I < 0.671 | constructor Prop. 2.1; blind H4; hostile F3 | verified with F3; known |
| Prop. 3.2 | subsets of ξ_0 + δℤ, δ ≥ 2π/3: 1-good | constructor Prop. 3.1; blind H3; hostile | verified; known |
| Remark 3.3 | normalisation of the separated case; Gram eigenvalue ≤ 3C/(N cos²(3σ/4)) for σ < 2π/3 | constructor comment after Thm 4.3; NOTE §5 | the explicit bound by the writer (item 3); `check_separated.py` part (4) |
| Lemma 4.1 | Geronimus measure, density (4.2) with the factor (1 − a)^{−1} | constructor Lemma 5.2; blind Lemma G; hostile B.3 (GNV normalisation) | verified; classical |
| Lemma 4.5 | recursion (4.6), formula (4.7) | constructor Lemma 5.3; blind Lemma P; hostile B.3 (= [Sm, Theorem 3.1]) | verified; classical |
| Lemma 4.8(a) | \|φ_n\|² ≤ 7/3 on the middle third | constructor Lemma 5.4; hostile | constructor and hostile (blind used (b)) |
| Lemma 4.8(b) | \|φ_n\|² ≤ (1 − a)s/(s − a) on the open arc | blind Lemma P | blind only (item 1) |
| Lemma 4.8(c) | B_δ² = (1 − a)c/(c − a) = ½(sin(3δ/8)/sin(δ/4))² < 9/8 | blind §3.4 (the value (1 − a)c/(c − a)) | closed form and the bound 9/8 by the writer (item 3) |
| Lemma 4.9(i)–(iii) | transplant; W ≤ 4/(3π); m_δ > 4√3/(3π²) | constructor Lemma 5.5; blind §3.4; hostile | verified |
| Lemma 4.9(iv) | M_δ/m_δ < (9/8)^{1/2}; B_δ²M_δ < π/(3√3) | blind §3.4 | blind only (item 1) |
| Prop. 4.10 | C_δ < (9/8)^{1/4} | blind §3.4 | blind only; `AUDIT.md`: "needs a check by the paper audits" (item 1) |
| Remark 4.11 | (a) limits δ → 0, 2π/3; (b) sharpness within the construction, numerics (revision 1: C_δ "tends to 1 as δ → 2π/3", audit 2 S3); (c) mechanism | constructor §5, blind §3.4 (consistency checks); hostile F6 | (a) constructor and blind, with F6; (b) first sentence by the writer, numbers from `code/`; (c) writer's (item 3) |
| Prop. 5.1 | gluing | constructor Prop. 6.1; hostile | hostile; known |
| Lemma 5.2 | Chebyshev blocks; cross terms (5.3) | constructor Lemma 6.2; blind H5 (Lemma U); hostile | verified; (5.3) also checked against quadrature (`code/`) |
| Lemma 5.4 | (a) Watson's inequality for \|Λ\| ≥ 2ν; (b) Landau's bound | hostile F4, F5 | cited theorems (item 4) |
| Remark 5.5 | (a) gaps ≥ 7 n_*^{9/4} via Landau; (b) exact column sums | constructor Thm 6.3; blind H5 (Landau variant); hostile F4 | (a) verified; (b) evidence (`check_clusters.py`) |
| Lemma 5.6, Cor. 5.7 | openness for fixed N; 1.04 | constructor Lemma 6.4, Cor. 6.5; hostile | hostile; proof rewritten with Φ_η (item 3) |
| Remark 6.1 | Christoffel barrier; for the fixed weight 1_{3I}, flat bases suffice (revision 1, audit 1 R1: the converse would need inf_Ξ λ_{1_{3I}}(Ξ) > 0, not proved; (1.1) bounds the barrier by 1) | constructor Remark 6.6; hostile | hostile; known |
| Problem 2 | two clusters of multiplicity n at distance D; n = 1 is a progression (Theorem A); further test case: the point 0 with multiplicity n ≥ 2 and one point at distance of order n (revision 1, audit 2 G1, S4, S5) | constructor §6.3 (TC); `AUDIT.md` ("Open") | open |
| §6, gluing barrier | η(D) at D = n and D_* for Chebyshev blocks (corrected in revision 1, audit 1 R2); heuristic | constructor §7.3 (Geronimus blocks), §7.5 (heuristic); hostile A.8 | writer's numerics (item 3); heuristic labelled, not used |
| Table 1 | Gram–Schmidt, optimised bases, barrier λ for w = 1_{3I}, N ≤ 128 | constructor §7.2, §7.4 (`code_A/tc_opt.txt`, `tc_opt128.txt`) | evidence only; recomputed (item 6) |

## Version 1: items flagged for the paper auditors
1. **One proof only.**
   - Proposition 4.10 (the constant (9/8)^{1/4} in Theorem A), Lemma 4.8(b) and Lemma 4.9(iv): blind reconstruction §§3.3–3.4
     only; `AUDIT.md` says that the better constant "has one independent proof only and needs a check by the paper
     audits". The proofs in the paper are written out in full (Lemma 4.8(b): λ_max of a 2 × 2 matrix; Lemma 4.9(iv): the
     substitution y = c², a = c(4c² − 3), and concavity of the sine). Theorem A as stated, with (π/√3)^{1/2}, uses only
     Lemmas 4.8(a) and 4.9(i)–(iii) (constructor and hostile) and does not depend on these items.
   - Theorem C (gaps ≥ 4.6 n_*²): the constructor's Theorem 6.3′ with the hostile check (F5); the blind reconstruction
     proved gaps ≥ 8 n_*² with a different Bessel bound. The constant chain is 4K_Wζ(3/2)(2/3)^{3/2} < 4.877 with
     K_W < 0.857383, ζ(3/2) < 2.61238, (2/3)^{3/2} < 0.544332, and 4.877/4.6^{3/2} < 0.4944 with 4.6^{3/2} > 9.8659
     (`check_clusters.py` part (3): 4.876783, 0.494307). The weaker statement with gaps ≥ 7 n_*^{9/4} (Remark 5.5(a)) is
     verified.
   - Lemma 4.8(a): constructor and hostile only (the blind proof of Theorem A used (b)).
2. **Hostile only:** Lemma 2.5, Remark 2.10, Proposition 5.1, Lemma 5.6 / Corollary 5.7, Remark 6.1. Each has a short
   proof in the paper.
3. **Writer's additions**, each proved in the paper: Remark 2.6 (and §1.2 comment (c)); the semicircle example in
   Remark 2.3; the explicit eigenvalue bound of Remark 3.3; the closed form and the bound 9/8 in Lemma 4.8(c); the first
   sentence of Remark 4.11(b) (rescaling a fixed weight W cannot give C < (max W/min_I W)^{1/2}) and Remark 4.11(c); the
   write-up of Proposition 2.8 from the outline of blind H4 and the proof of Lemma 5.6 with the same parametrisation (the
   constructor used a Newton basis and the Hermite–Genocchi formula); the gluing-barrier numbers of §6 for Chebyshev blocks
   (revision 1, after paper audit 1, R2: η(D) at D = n equals 1.040, 1.496, 1.983, 2.720, 3.669 and D_* = 0.905, 0.840,
   0.733, 0.714, 0.698 times n² for n = 2, 4, 8, 16, 32; revision 0 printed values read off a coarse D-grid; the
   constructor's §7.3 numbers, D_* ≈ 0.4–0.7 n², are for Geronimus blocks, and the hostile audit reproduced those);
   the formulation of Problem 2 and of the closing list of open questions. The heuristic in §6 is the constructor's
   (§7.5), rewritten and labelled "a heuristic explanation, which we do not prove".
4. **Citations checked only partly or indirectly:**
   - [Ge, (XI.26)–(XI.27)]: only through [GNV, p. 7], which displays the density with this reference; Geronimus' text was
     not accessed. The density in [GNV, p. 7] lacks the factor (1 − a)^{−1} (hostile B.3: total mass 1 − a); the paper says
     so after Lemma 4.1 and derives the normalisation from F(0) = 1.
   - [Si1]: (1.3.30) checked in the §1.3 excerpt of the book (kept in /tmp only). Theorem 1.7.11 (Verblunsky's theorem),
     §3.1 (Geronimus' theorem), Example 1.6.12 (Geronimus polynomials) and §1.6 are checked only through [Si2], which cites
     them with these numbers.
   - [Si2]: (2.2), (2.4), (2.6), (2.9), (2.17), (2.20), (3.2), Theorems 2.3 and 3.1 checked in arXiv:math/0502485 (kept in
     /tmp only); the journal version was not compared.
   - [La]: the inequality is checked against the publisher's abstract (read through an open bibliographic database,
     since the publisher's page was not reachable) and against Landau's survey in Electron. J. Differential Equations
     Conf. 04 (2000), 147–154, inequality (10), which attributes the proof to [La]. The body of [La] was not accessed. The
     abstract also says that [La] points out errors in work of Watson; which statements are concerned was not checked.
     The paper uses Watson only for §13.74 (1), see the next item.
   - [Wa]: §13.74 and inequality (1) checked in a scan of the 1922 edition (p. 446–447: monotonicity of
     (x² − ν²)^{1/2}(J_ν² + Y_ν²) for x > ν > 0, inequality (1) for x ≥ ν ≥ 1/2, Schafheitlin's elementary proof; kept in
     /tmp only). The page number of the 1944 edition was not checked; since revision 1 the citation in Lemma 5.4(a) reads
     "p. 447 of the 1922 edition" (audit 2 S1, audit 1 O5). `check_clusters.py` part (2) checks the inequality
     numerically (maximum of (π/2)(x² − ν²)^{1/2}(J_ν² + Y_ν²) is 0.999999999992 on the grid, increasing along every grid).
   - [GNV]: p. 7 and (21)–(22) checked in arXiv:math/9510211 (the entry says so): |φ̂_n| ≤ C min(n, v_α(θ)) with
     v_α(θ) = sin(θ/2)|cos α − cos θ|^{−1/2}, which on the middle third is of order δ^{−1}; this is the basis of the
     sentence in §1.4.
   - [Sm]: §3 and Theorem 3.1 checked in arXiv:1708.05781v1 (the entry says so); the translation of its formula into (4.7)
     is in the paragraph after Lemma 4.5.
   - [DLMF]: (18.14.7), (10.9.2), (10.6.1) read on the DLMF pages, Release 1.2.8 of 2026-09-15.
   - [BE], [De]: cited only as the references [1] and [4] of the quoted passage, and the estimate of [BE] in the form
     [NOT, (9)]; [Go]: cited without numbers ("studied in"). None of these three was read for this paper.
5. **Interpretation and novelty statements.** Problem 1 is a reading of an informal passage (NOTE §2), discussed in §1.2.
   "New as far as we can tell" for Theorems A and C, the statement that the arc-uniform bound of Lemma 4.8 was not found
   in the literature, and the credit for Theorem B rest on hostile §B (literature search and novelty table) and on the
   writer's check of [GNV] and [Sm].
6. **Numerical evidence (Table 1).** The numbers are those of the constructor (`code_A/tc_opt.txt`, `tc_opt128.txt`),
   recomputed by `two_cluster_evidence.py`; all agree to the printed digits except the coarse-grid optimum at N = 128
   (0.4933 here, 0.4934 there; the fine-grid value 0.4939 used in Table 1 agrees). The "opt" column is the fine-grid
   value. Table 1 shows evidence for N ≤ 128 only, and the paper says that it says nothing about N ≫ 128 and suggests no
   construction.

## Version 1: credits (as printed in §1.4)
As in `AUDIT.md` and hostile §B: Theorem A new as far as we can tell; the Geronimus measure and its orthonormal polynomials
classical ([Ge], [GNV], [Go], [Si1, Example 1.6.12], [Sm]; formula [Sm, Theorem 3.1]); new, as far as we can tell, are the
choice of the arc so that the support is exactly the image of 3I, the bound on the middle third uniform in the arc length
(Lemma 4.8; [GNV, (21)] has an unspecified constant and a majorant of order δ^{−1} there), and the observation that this
answers the question for all progressions. The localized case of [NOT] contains a progression of step δ only when
δ ≲ C_ε N^{−ε}, the separated case only when δ > 2π (or δ > 1 in the literal reading). Theorem B is the separated case of
[NOT], which they call easy, proved by the method that [NOT, §3, after (13)] indicates for a related estimate; only the
explicit constants are new. Theorem C new as far as we can tell but modest. Propositions 3.1 and 3.2, Lemma 2.7,
Proposition 5.1 and Remark 6.1 known or standard; Proposition 2.8 a routine compactness argument.

## Version 1: audit record
- Before the paper: `targets/bounded-onb-exponentials/AUDIT.md` (hostile audit with fixes F1–F6, blind reconstruction
  H1–H5, coordinator's verdict 2026-12-08 12:16 PT): N187 PARTIAL. All six fixes are applied (section above).
- Paper audits of revision 0 (both independent, both of commit 187843e7):
  - `AUDIT_paper_1.md` (md5 38be2e03858ee6047fd4996dfa88478a): PASS WITH FIXES, 2 required fixes (R1: Remark 6.1 stated
    as an equivalence what needs a lower bound on the barrier; R2: five of the ten gluing-scale numbers of §6 wrong in the
    third digit because of the D-grid in `check_clusters.py` part (6)) and 5 optional suggestions (O1–O5).
  - `AUDIT_paper_2.md` (md5 479790dd11369c3d879dd80a390784b6): PASS WITH FIXES, 1 required fix (G1: "smallest open
    case" at three places) and 5 optional suggestions (S1–S5).
- Revision 1 (this version): R1, R2 and G1 applied with the auditors' texts; adopted suggestions O1 (first part), O2, O4,
  O5 = S1, S2, S3, S4, S5; not adopted: O1 (second part), O3, the optional addition in S3, and a global renaming of η
  (reasons in `REVISIONS.md`). No theorem, proof or constant changed.

## References (version 1; the same twelve entries in version 2)
Twelve items. Each DOI was checked against its Crossref record (2026-12-08): title, journal, volume, issue, pages and year
agree with the entries. Each arXiv identifier and version was checked against the arXiv API (2026-12-08). The cited numbers
of [GNV], [Sm] and [NOT] refer to the versions named in the entries.
- [BE] Proc. Amer. Math. Soc. 134 (2006), no. 11, 3243–3246, doi:10.1090/S0002-9939-06-08533-9.
- [De] Rev. Mat. Iberoam. 26 (2010), no. 3, 947–964, doi:10.4171/RMI/622.
- [DLMF] Release 1.2.8 of 2026-09-15 (the release named on the DLMF citation page when it was read).
- [Ge] Amer. Math. Soc. Transl. (2) 108 (1977), 37–130, doi:10.1090/trans2/108/02.
- [GNV] J. Approx. Theory 83 (1995), no. 3, 392–422, doi:10.1006/jath.1995.1128; arXiv:math/9510211 (cited page numbers).
- [Go] Methods Appl. Anal. 6 (1999), no. 4, 421–436, doi:10.4310/MAA.1999.v6.n4.a1.
- [La] J. London Math. Soc. (2) 61 (2000), no. 1, 197–215, doi:10.1112/S0024610799008352.
- [NOT] Math. Res. Lett. 17 (2010), no. 3, 529–545, doi:10.4310/MRL.2010.v17.n3.a11; arXiv:0912.3010v1 (cited numbers
  refer to the published version).
- [Si1] Amer. Math. Soc. Colloq. Publ. 54, Part 1 (2005), doi:10.1090/coll054.1.
- [Si2] Bull. Amer. Math. Soc. (N.S.) 42 (2005), no. 4, 431–460, doi:10.1090/S0273-0979-05-01075-X; arXiv:math/0502485.
- [Sm] Proc. Amer. Math. Soc. 146 (2018), no. 9, 3995–4007, doi:10.1090/proc/14085 (Crossref lists the online date
  2018-04-26); arXiv:1708.05781v1 (cited numbers).
- [Wa] Cambridge University Press, 1922; 2nd ed., 1944 (no DOI; page 447 refers to the 1922 edition, as the citation in
  Lemma 5.4(a) now says; item 4).

## Version 1: reproducibility (`code/`)
Python 3.12 with numpy 2.5, mpmath 1.3 and scipy 1.18; each script `X.py` writes `X_output.txt` next to it; the directory is
64 KB. Evidence only; no proof uses it. Each script sets the thread count of the linear-algebra libraries to 1 and was run
with `nice -n 10`; runtimes are wall clock as printed by the scripts.
- `check_ap_construction.py` (4.3 s; §4, Remark 4.11): for eleven steps δ from 10^{−4} to 2π/3, mass and first moment of
  μ_a (errors ≤ 6.5e−14), orthonormality of φ_n, n < 60 (≤ 6.5e−14), formula (4.7) against the recursion (4.6) for
  n ≤ 300; on the middle third, sup over n < 3000 and 2001 points of |φ_n| against B_δ (difference < 4e−5, the
  ratio to the bound of Lemma 4.8(b) is 1 to twelve digits), max |cos κ| ≤ 1/2; m_δ, M_δ, (M_δ/m_δ)², B_δ², B_δ²M_δ and C_δ
  against the closed forms (C_δ from 1.029884 at δ = 10^{−4} to 1.000000 at the largest step δ = 2.09439 < 2π/3); the
  limits of Remark 4.11(a).
- `check_separated.py` (0.9 s; Theorem B, Remark 3.3): the Fourier transform of w_T; γ_0, 16π²/(27γ_0²) = 1/2,
  C = max{1.224745, 1.043390}; Löwdin bases of γ_0-separated sets (progression N = 400, three random sets N = 200): column
  sums ≤ 0.224, sup_I ≤ 1.032; the Gram eigenvalues of step-one progressions against the bound of Remark 3.3 (5.6036/N
  times ‖w‖_∞).
- `check_clusters.py` (79.3 s in revision 1, 63.0 s in revision 0; Lemma 5.2, Lemma 5.4, Theorem C, Remark 5.5, §6):
  (5.3) against quadrature (≤ 2.2e−16); Watson's inequality and its consequence (ratio ≤ 0.98908 to the bound), Landau's
  constant 0.785746870499; the constants 4.876783 and 6.591282 of the column-sum bounds; exact column sums for 41 equally
  spaced clusters (≤ 0.195 at gap 4.6n²); end-to-end Löwdin bases (sup_I ≤ 1.0551); the gluing barrier of §6, part (6).
  Part (6) was rewritten in revision 1 (paper audit 1, R2; method of `code_audit1/audit1_gluing_scale.py`): η is evaluated
  at D = n itself; D_* is the last crossing of 1/2 on a scan of [0.02, 3] n² with step 0.01, where every local maximum of
  the scan above 0.45 after the last sampled crossing is refined by bounded Brent and the crossing is located by
  bisection (η at D = n: 1.040, 1.496, 1.983, 2.720, 3.669; D_* = 0.905, 0.840, 0.733, 0.714, 0.698 times n²; largest
  local maximum after D_*: 0.3656, 0.4247, 0.4976, 0.4964, 0.4989); it also checks that the scan extends past
  Dg = (2/3)(2K_W n²(n+1))^{2/3}, beyond which the estimate in the proof of Theorem C gives η ≤ 1/2. Parts (1)–(5) of
  the output are unchanged.
- `two_cluster_evidence.py` (166.2 s; §6, Table 1): Gram–Schmidt, optimised and barrier values for w = 1_{3I} with 300 or
  420 digits; a precision check with 420 and 540 digits gives identical values. Method of `code_A/tc_optimize.py`
  (Riemannian gradient descent with Cayley retraction on L^p norms, p = 8 to 64, coarse grid, then evaluation on a finer
  grid), rewritten as one self-contained script.

## Version 1: status
**FINAL** (2026-12-08 14:39 PT; passed two independent paper audits: both PASS WITH FIXES on revision 0, and both confirmed revision 1 with PASS — `AUDIT_paper_1.md` and `AUDIT_paper_2.md`, sections "Confirmation round (revision 1)"; the (9/8)^{1/4} constant, Lemmas 4.8(b), 4.9(iv) and Theorem C now have an independent second check by paper audit 2; commit of revision 1: d89c7c5b). (History) Revision 1 was awaiting confirmation by both paper auditors (revision 1: `main.tex` md5
294b91b8c3804a7ecb828d002659f1e2, `main.pdf` md5 5ee41c453300803c76b3bce33ba244b6, 13 pp.; revision 0: `main.tex` md5
f22458014a4df7d41ef8b71992c1bff0, `main.pdf` md5 acb2bf8fe593d7e49be9d59e1bf52c09, 13 pp., written 2026-12-08 13:20 PT;
both paper audits of revision 0: PASS WITH FIXES; changes in `REVISIONS.md`). Credit as recorded in `AUDIT.md`: Theorem A new as far
as we can tell (verified with C = (π/√3)^{1/2}; the constant (9/8)^{1/4} has one proof); Theorem B the separated case of
[NOT] with new constants; Theorem C new as far as we can tell but modest. The general question remains open: N187 PARTIAL.
