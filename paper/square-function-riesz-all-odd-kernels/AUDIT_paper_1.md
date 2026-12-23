Curated by Paata Ivanisvili

# Paper audit 1 (hostile): `paper/square-function-riesz-all-odd-kernels`

Tuesday 22 December 2026, times in Pacific time. Audited file: `main.tex`, md5 2d6f9cfb08d85f4dda80af25f18b6549 (28 pages, 1281 lines). First version 09:25, final version 09:42.
I did not open the files of auditor 2.

## Verdict: ACCEPT WITH FIXES

**0 FATAL, 2 MAJOR, 4 MINOR.** All proofs are complete and correct. Both MAJOR points are no errors in proofs: two results that were recorded today, after the draft, make statements of the paper outdated.
- **F1:** the question of [JN16] (problem N056) is now answered for all non-integer s, by another method. Fixed in `code_audit1/fixes.diff`.
- **G1:** the range of the positive pairs in Theorem 1.2 is now larger (`targets/riesz-null-forms-integer`, Part 2, recorded 09:30). A complete new text with proofs is in `code_audit1/optional_A5_A6/`; it needs the check of auditor 2 before it is used.

`fixes.diff` contains the fixes F1–F5; it was applied to a copy and compiled (28 pages, no warnings). With `optional_A5_A6.diff`, applied after it, the paper has 30 pages, no warnings.

## A. Issues

Old and new texts are exactly those in `code_audit1/fixes.diff`; every old text occurs once.

**F1. MAJOR (status of N056, four places).** `targets/homogeneous-kernels-all-pairs` (recorded 09:05): for every non-integer s in (1,d), if all singular integrals with homogeneous odd kernels are bounded on L²(μ), then the Wolff energy condition (1.1) holds; finitely many kernels suffice. The paper with the proof is `paper/homogeneous-kernels-wolff-energy`.
- (a) Theorem 1.8(a), second sentence. Old: "… and the singular integrals with the d homogeneous kernels x_i|x|^(−s−1) are bounded on L²(μ), then (1.1) holds; here C depends also on the norms." New: "… and R^s_μ is bounded on L²(μ) with norm N, then ∫_Q W^{μ|_Q}dμ ≤ CN²μ(Q) for every cube Q ⊂ ℝ^d." (This is [RSF, Theorem 1.4(b)]; it is the statement on the Riesz transform, and C depends only on d and s, as the first line of the theorem says.)
- (b) Text after Theorem 1.8. Old: "it also answers the question of Jaye and Nazarov [JN16, p. 3] whether the boundedness of all homogeneous odd kernels implies (1.1)." New: they asked for less than what (a) gives; the question is answered for all non-integer s ∈ (1,d) in the companion paper, by another method; that proof does not decide for which pairs the Riesz kernel alone suffices.
- (c) Section 1.8. After "The statements of Theorem 1.8 are open for these pairs, too": for non-integer s the condition (1.1) is known if all homogeneous odd kernels of degree −s are used.
- (d) New reference [HKW] (form as for [RSF], [SFD]).

**F2. MINOR (credit).** Section 1.4, parts (d), (e): in codimension one, the case considered in [NV08], part (d) is a theorem of Dąbrowski and Tolsa [DT26, Theorem 1.2] (read in arXiv:2402.08615). One sentence added. (The paper [RSF] has this credit; here only [RSF] is cited for the history.)

**F3. MINOR (credit).** Section 1.6: for s = 1, d = 2 the statement "the Riesz transform alone implies (i)" is the theorem of Tolsa, Publ. Mat. 48 (2004), 445–479; his proof uses a corona decomposition and not the energies. It is the model of Corollary 1.6 and is on the sheet N058, but it was missing here. One sentence and the reference added.

**F4. MINOR (quotation).** Section 1.1 quotes [JNT18, Theorem 1.3] with ψ ∈ C^∞((0,∞)) and with the growth condition in (iv). The source has C^∞([0,∞)) and does not repeat the growth condition of its Theorem 1.2. The changes are right and are explained in [SFD, Section 1.1]; one sentence points to it.

**F5. MINOR (wording).** Section 6, item 3: "All later proofs … use Proposition 5.3 and not the kernel" is too broad, since Remark 1.5 and Propositions 6.4 and 6.5 of [RSF] use the kernel. New: "The proofs of Theorems 1.4 and 1.6 of [RSF] use …". Nothing else is needed for Theorem 1.8.

*For the merger:* `STATUS.md` lists N056 as "partial"; the status of N056 is now SOLVED, by `paper/homogeneous-kernels-wolff-energy`; this paper contributes the stronger statement (Riesz kernel alone) for the positive pairs.

## B. Proofs, statement by statement

Every proof in Sections 2–10 was derived again line by line. "Complete and correct" means exactly this.

| Statement | Remarks | Result |
|---|---|---|
| Definition 2.2, Lemma 2.3 (new as a complete proof) | N_e = number of n with 0 ≤ n < 2(1−h−e), so 2e+N_e ≥ 1−s; the three cases of the shortest side; every derivative costs at most C/ℓ_i | complete and correct |
| Lemma 3.2 (new) | supports force j ≤ k; exponents s+1, s−1 after scaling (d−κ = s); both bounds; local integrability from s−1 < d, 2s < 2d | complete and correct |
| Theorem 1.3, Step 1 (new) | F₁, F₂, F₃ reduce to Lemma 3.2 with two of the three differences of 0, η, ζ; the cost of the derivatives at the common point; F₀ smooth off 0 and homogeneous of degree −2κ > −2d, its transform has no part at the origin | complete and correct |
| Regularity in (R3) (new) | Lemma 3.1 with A = s′+1, E = s′−1 > j | complete and correct |
| Lemma 2.1, Lemma 2.4, Proposition 2.5, Corollary 2.6 | Schur test, Funk–Hecke, continuation in ζ; terms with exponent 0, 1, 2, … give 0. Also tested by quadrature (Section D) | complete and correct |
| Rules (R2), (R3), duality Steps 2–4, constant in (1.4) | the maps of (a,b); the odd part; Fatou; signs in the three transforms; agrees with [RSF, (1.3)] | complete and correct |
| Proposition 4.1, Proposition 4.2, proof of Theorem 1.2 | logic of `anc/verify.py` read; certificates see Section C | complete and correct |
| Lemmas 5.1–5.3, Propositions 5.4, 5.5, Theorem 1.4 | invariance of J under permutations by v → e−v and the inversion; rigidity; passage from (s₀,d₀) to all larger s and d−s | complete and correct |
| Proposition 6.1, Theorem 1.8 | all places in [RSF] where the kernel enters were compared with [RSF], md5 b8ca2dae… (F5) | complete and correct |
| Lemmas 7.1, 7.2 | Stirling, the estimate for τ ≤ l/4 by analyticity; convex combination with B^♯ | complete and correct |
| Lemma 8.1, Proposition 8.2, Lemma 8.3, Propositions 8.4, 8.5 | the identity, the brackets and the coordinates also by computer algebra; two moments; the factor 2^(−is) at the vertices y, z | complete and correct |
| Proposition 9.1, Theorem 1.5 | antisymmetry, the three integrals, items (1)–(5), I₀ = I₁ = 0; [SFD, Lemmas 2.2, 2.3] hold for all 0 < s < d | complete and correct |
| Corollary 1.6 | growth from [SFD, Lemma 2.2]; T1 theorem as in [SFD, Section 2.3] | complete and correct |
| Lemmas 10.1–10.4, Theorem 1.7 | four cases; order of the constants λ, κ, ε; absorption | complete and correct |

Theorem 1.4 says what it should: positive semi-definite for real ρ of any sign; the paper says that this is a limit of the method and no evidence against the results.

## C. Certificates and the list of positive pairs

1. `anc/verify.py` run again (3 min 22 s): output identical with `anc/verify.txt`, all 14 + 2 certificates verified.
2. The programs of the target folders run again in a copy: `verify_alldim.py`, `verify_fd.py` (14 kernels), `verify_dual.py` (3 certificates): all verified.
3. Own program `code_audit1/recheck.py` (written without the code of the paper: polynomials with Gaussian integer coefficients, Bernstein subdivision instead of Sturm sequences, finite differences in l and d): all 14 positive kernels, with (C1), (C2) and the divisibility by t², and both dual certificates confirmed; output `code_audit1/recheck.txt`.
4. The printed kernel for (15,56) and the two printed dual certificates agree with `anc/certificates.json`; Table 1 agrees.
5. Theorem 1.2 is the closure of the certificates under (R1)–(R3) for all integers d ≤ 60; the first open integer pairs are d = 54, 20 ≤ s ≤ 34, as stated.

## D. Numerical test of Corollary 2.6 (evidence only)

`code_audit1/multipliers.py` computes b_l(τ) from the definition (2.3) by quadrature and compares it, with all constants, with the closed formula. Kernels (15,56) and order 13 in dimension 21, (l,τ) = (0,1), (1,0.7), (2,3), (5,2): relative differences at most 7·10⁻¹⁵ (`code_audit1/multipliers.txt`).

## E. Quotations, credit, bibliography

- Read in the sources: the quotation from [JNT18, p. 6] (verbatim); [JNT18] Theorems 1.1–1.3, 3.1, 3.2, (2.3), Lemma 4.2, Section 8; [JN16, p. 3]; [NToV14b, p. 3]; [ENV10, end of Section 11]; [DT26] Theorem 1.2, Corollary 1.4; [MV09b] Theorem 1.1, Proposition 2.1; [RdVT10]; [Far99]; all quoted statements of [RSF] and [SFD].
- The six credits K1–K6 of `NOTES_FROM_AUDIT_A5.md` are in the text.
- Bibliographic data compared with Crossref: no error.
- Search on arXiv (22 December 2026; square functions, Riesz transforms, odd kernels, Wolff energy, Menger curvature): no paper that proves or weakens a statement of this paper.
- Author line, `pdfauthor`, disclosure sentence (once): right. No undefined or double labels, no unused references.

## F. Notes for the coordinator (outside this paper)

- [RSF] (`paper/riesz-square-function`), text after Theorem 1.4 and Section 1.8: "the intermediate problem of [JN16, p. 3]" is called open for the pairs that are left, and the range is the older one (d ≤ 50, s ≤ 13).
- `paper/homogeneous-kernels-wolff-energy`, Section 1.5, quotes this paper with "d ≤ 51 or min{s,d−s} ≤ 13"; if Section G is accepted: "d ≤ 58 or min{s,d−s} ≤ 14", and the open range there is d ≥ 59, 14 < s < d−14.
- Section G proves the case d = 58 for all real s; the sheets have d ≤ 57 for real s (d = 58 has one check there).

## G. The new range of positive pairs (supplements A5 and A6, recorded 09:30)

**G1. MAJOR (outdated range).** Theorem 1.2 has min(s,d−s) ≤ 13; d ≤ 51; integers with d ≤ 53; the pairs from Σ. Section 1.8 says that for the other pairs outside Theorem 1.4 "we do not know". By the record min(s,d−s) ≤ 14, d ≤ 57 for real s and d ≤ 59 for integers are also positive. The statements of the paper are still true, except this sentence of Section 1.8.

*Proposed text:* `code_audit1/optional_A5_A6/optional_A5_A6.diff`, to be applied after `fixes.diff`. New Theorem 1.2: (s,d) is positive if (a) min(s,d−s) ≤ 14; (b) d ≤ 58; (c) s is an integer and d ≤ 59; (d) s is an odd integer and d = 60. First integer pairs that are not listed: d = 60, s = 16, 18, …, 44. Eight explicit kernels replace the fourteen old ones; Σ, Table 1 and the printed example are not needed any more.

| New statement | Content | Relation to the record |
|---|---|---|
| Lemma 4.2 | if all coefficients m_n(τ) in the expansion of a kernel in powers of P+Q−R are ≥ 0, then b_l ≥ (positive number)·m_{l+2k} in every dimension d > s, for every k ≥ 0 | shorter than A5, Proposition 2.1: the double series is not needed, and no condition d > 2s |
| Lemma 4.3 | m_n(τ) for monomial kernels, with a bound for the power series | the analogue of Proposition 2.5 and Corollary 2.6 |
| Proposition 4.4 | the kernel of order 15 of A5, written with monomials (95 terms) | exact computation |
| Proposition 4.5 | (14,d) for every d ≥ 15: integration over one variable, series for m_n, signs, lower bounds | A5, Theorem 12, for the order 14 and j = 1 only; all other s ≤ 14 and all d−s ≤ 14 follow from (R1), (R3) |
| Proposition 4.6 | eight kernels in dimension 60, orders 15, 17, 19, 21, 23, 25, 27, 31 | A6, Proposition 2, written with monomials; new: the kernel of order 15 satisfies (C3) for d = 60, so the pairs (15,76), (16,65), (49,65), (61,76) are not needed |
| Theorem 1.2(b) for d = 58 | if [s+1,s+2] contains no odd integer, then the interval for 58−s does, and (R1) applies to the kernel of (58−s,58) | the record has d ≤ 57 for real s, and most of d = 58 with one check |

*Checked by me:* every step of the new proofs. `anc/verify.py` in this folder (new version, exact, about 3 minutes; output `anc/verify.txt`): all verified. Own second programs with other methods: `../recheck.py anc/certificates.json` (Bernstein subdivision and finite differences instead of Sturm sequences and shifted coefficients; output `recheck_dim60.txt`) confirms the eight kernels and the dual certificates; `check_order15.py` (output `check_order15.txt`) confirms Proposition 4.4 ((iii) for n ≥ 322 already with the exponent 31). Numerical test of formula (4.3) by a triple integral, `test_series.py`: relative differences at most 2·10⁻⁶ (evidence only).

*For auditor 2, what to check first:* (1) Lemma 4.3(a), the bound of the power series for |w| > 2, which uses (C2); (2) in the proof of Proposition 4.5 the majorant ρ^(−4)e^(−|u|) (11 < 15 is used) and formula (4.3); (3) Step 3 for l = 1; (4) the end of the proof of Theorem 1.2, d = 58 and 59.

*If the new text is used:* copy `optional_A5_A6/anc/` over `anc/`, update `STATUS.md` (sources, md5, range). If it is not used, at least the sentence "for the others we do not know" in Section 1.8 has to be changed, for example into "some further pairs are known to be positive; for most of the others we do not know."

## H. Files (md5)

| File | md5 |
|---|---|
| `main.tex` (at the end of the audit, unchanged) | 2d6f9cfb08d85f4dda80af25f18b6549 |
| `code_audit1/fixes.diff` | adff3fa55116545bec2662620b6048d6 |
| `code_audit1/recheck.py` | 2950f841387c66dc90b04a11353f433f |
| `code_audit1/recheck.txt` | 7325d8a2d35e3399d72369bb9fcfdfd4 |
| `code_audit1/multipliers.py` | ab594bf0fdd41452098b3b7e5fcfa92a |
| `code_audit1/multipliers.txt` | e9b779f7cbd915e4ae53759048813993 |
| `code_audit1/optional_A5_A6/optional_A5_A6.diff` | 56dbb7d6554d80aface5732bb20b1bc8 |
| `code_audit1/optional_A5_A6/anc/certificates.json` | 646a40aae99896870e1978cc11a9cd47 |
| `code_audit1/optional_A5_A6/anc/verify.py` | c4be5c09e691ec13205aecfe1b9243fb |
| `code_audit1/optional_A5_A6/anc/verify.txt` | 9692ccfe643df9b2c40cc8a93938090a |
| `code_audit1/optional_A5_A6/recheck_dim60.txt` | 2128a5d26e9f87516131a4e0718d844e |
| `code_audit1/optional_A5_A6/check_order15.py` | a4a2a8ba4acebe3131c901c406e72e9e |
| `code_audit1/optional_A5_A6/check_order15.txt` | dc94a470e398592df5629199141a5254 |
| `code_audit1/optional_A5_A6/test_series.py` | 6335a87a5a6dcd2e12108cb81b2eab9e |
| `code_audit1/optional_A5_A6/test_series.txt` | f8c21825064efb481315eda5fe8898cb |
