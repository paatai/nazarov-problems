Curated by Paata Ivanisvili

# Paper audit 2: paper/sparse-information-loss

"On the information lost when Calderón–Zygmund operators are replaced by sparse operators", 22 pages, draft 1. Tuesday, 22 December 2026, 03:24–04:05 PT.
Audited `main.tex`: md5 62fd607aba36de1232a82e97d5b93fe9 at the start and at the end. The report of the other auditor was not opened.

## 1. Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 1, MINOR 15. All statements are correct as printed, and all proofs are complete (one missing quantifier: m9). The MAJOR issue is credit and scope: larger losses on one weight for other single operators are known and not mentioned.

`code_audit2/fixes.diff` contains all replacements (23, each old text occurs once). Applied to the audited text it compiles without errors, warnings or bad boxes (23 pages).

## 2. Proofs

I read every proof line by line and derived every estimate again.

**Statements that had been checked only once**

| Statement | Result |
|---|---|
| Theorem 5, Lemma 8.2 | **complete and correct** |
| Theorem 4(a) for the class 𝒦₀ | **complete and correct** |
| Lemma 8.1 | **complete and correct** (wording of the measurability: m12) |
| Theorem 3(c), both bounds | **complete and correct** (quantifier: m9) |
| Theorem 6(a), Lemma 9.1 | **complete and correct** |
| Theorem 6(b), Proposition 9.2 | **complete and correct** |
| Theorem 6 for M in place of 𝒜_𝒮 (not on the sheet) | **complete and correct** |

Points that I checked with special care:

- *Lemma 8.1.* A cube c+[0,2^i)^n belongs to 𝒟_u for 2^{n(i₁−i)} of the points u; so the kernel is the stated integral over c. Size, smoothness (at most three critical positions for each coordinate) and T̄1 = T̄*1 = 0 are right.
- *Lemma 8.2.* E_{k+1}−E_k is the sum of the Δ_I over the cubes inside a cube of level k and inside none of level k+1; these sets are disjoint for different k. d_k ≥ λ_{k+1}π_{k+1} − 2ⁿλ_k. With A = 2^{n+2} this gives d_{k−1} ≥ ½λ_k if π_k ≥ ¾. The proportion ¾ and the bound 2^i < ℓ_R are right. The dual inequality in Section 8.3 is legitimate, because all operators used are symmetric with bounded kernels.
- *Proposition 9.2.* The masses 2^{−k} and (7/8)(N−k)2^{−k}; the distances (9.4); the factor 2/√128 < 1 in the sums over the ancestors; m_l ≤ 4m_{l+1} only for l+1 ≤ N−1, which is all that is used; the equality of masses behind (9.7); the last sum with η² = 1/(1024N).

**New combinations listed in STATUS.md**

| Item | Result |
|---|---|
| Section 4 and Lemma 4.1 | correct; also checked in exact arithmetic for n = 1, 2 (`check_construction.py`) |
| Lemma 5.2 | correct. Both cases in (5.2), the decomposition (5.3) and the factor 4^{−n(j−i)} hold. Numerical test: `check_schur.py` |
| Lemmas 5.3, 5.4, Proposition 5.1 | correct. In (5.7) the passage from ω(t/2) to ω̃(t/3) needs t ≤ 1, which holds because no cell is near a point of F_j |
| Theorem 2(c), new proof | correct: T_𝒮 = T₀ + Π_b + Π_b*, and (a) covers T₀ and Π_b* |
| Theorem 4(b), new weight | correct: recursion for μ_j, 1 ≤ μ_j ≤ 3, and the A₂ constant in all cases |
| Lemma 7.1 | correct |
| Theorem 1, Proposition 1.1, Remark 3.3, Theorem 2(a), (b), (d), (e), Proposition 1.2, Theorem 3(a), (b), Theorem 4(a) for martingale transforms | correct |

Evidence only: for the weight in Theorem 6(b) a discretization gives lower bounds for ‖H‖/N that stay between 11.7 and 15.9 for N = 1,…,7, while the bound for the sparse operator divided by N grows like √N (`check_hilbert.py`).

## 3. Issues

### MAJOR

**M1. Known losses for other single operators on one weight are missing (Section 1.4; Section 10, item 1; references).**
Item 1 says that the largest loss for single operators other than H is not known. Section 1.4 mentions a loss of a power only for matrix weights. But the following is known:

1. *One-sided operators* (K(x,y) = 0 for y > x). They are bounded on L²(w) for all w in the one-sided class A₂⁻, for example for all positive nonincreasing w: Aimar, Forzani, Martín-Reyes, Proc. AMS 125 (1997), Theorem 2.1; Lerner, arXiv:2612.03762, Theorem 1.1. Averages over intervals are not. Lerner says this in Section 1 with an explicit weight; Green, Petrov and Wick (arXiv:2511.23313) say it in words. Nonzero convolution operators of this kind exist (1997 paper, Lemma 1.4), and they have multiples in 𝒦₀. So for *one* operator in 𝒦₀ and *one* weight the loss can be infinite (w = e^{−x}).
2. *Rough kernels, dependence on the kernel:* Honzík and Lerner, arXiv:2612.32143 (19 December 2026). The sharp power is [w]^{3/2}, while the sparse forms give at best the square for some Ω; for Dini continuous Ω the Dini integral can be replaced by its square root. This is on the sheet N028, but not in the paper.

One of the authors of the question is an author of two of these papers. Theorem 6 and the other theorems are not affected. *Fix:* a paragraph "Other single operators on one weight" in Section 1.4, a new first sentence in item 1, four references (seven replacements in the diff).

### MINOR (exact texts in `fixes.diff`)

| No. | Place | Problem | Fix |
|---|---|---|---|
| m1 | 1.1; Section 10 | the source asks for all m; the paper does not say that versions (2)–(4) are for m = 1 and scalar weights, nor that m ≥ 2 and matrix weights stay open | one sentence in 1.1, new item 7 in Section 10 |
| m2 | 1.1 | no place for the quotation | "Section 14, p. 42 of the arXiv version" |
| m3 | 1.4 | [Tsu14, Remark 2.3] is the number in the author's preprint | Remark 2.7 (published version) |
| m4 | [HM] | cited as a preprint | Arch. Math. (Basel) 109 (2017), no. 1, 49–58 |
| m5 | [DPTV] | the published title is shorter | "The matrix A₂ conjecture fails" |
| m6 | after Theorem 2 | [Li26, Theorem 1.2] is for kernels with a Hölder modulus; the paper has Dini moduli | condition added |
| m7 | before Theorem 4 | the three references do not give the A₂ bound with one constant for the Dini class 𝒦₀ | [HRT, Theorem 1.3] added |
| m8 | after Theorem 6 | the comparison with ‖𝒜_𝒮‖ ≤ C‖T‖² of [Nie, Theorem A] is not drawn (it is on the sheet) | one sentence |
| m9 | Theorem 3(c) | "for all weights σ, w" is missing in the upper bound | added |
| m10 | abstract, (2) | "all these operators … with one constant" holds only for normalized operators | "if they are normalized" |
| m11 | (5.2) | the letter i is used for the generation and for the shells in the proof | R ∈ ⋃_{k<K} ℛ_k |
| m12 | Lemma 8.1 | "depend measurably on u" is unclear: a fixed cube I lies in 𝒟_u only for finitely many u | measurability for I = u+2^i(z+[0,1)^n) |
| m13 | proof of (5.7) | the bound for T1_R is called "the only place" for the condition on T1, but it is used again a few lines later | wording |
| m14 | proof of Theorem 2(c) | the function in (b) has unbounded support, the norm is defined with L₀^∞ | half a sentence |
| m15 | Section 10, item 6 | the functional without (M2) is not given | given |

## 4. What is answered, and what stays open

The quotation is verbatim (compared with arXiv:1508.05639, p. 42). The paper says correctly that the question fixes neither operators nor inequalities nor a measure of the loss, and that Theorem 1 is known in substance. Versions (1)–(4) agree with the sheet N028.

- More than the sheet: Theorem 4(a) for 𝒦₀, Theorem 5, Theorem 6 for the maximal function. The proofs are complete, see Section 2.
- On the sheet, not in the list of open points: matrix weights (m1).
- In neither: m ≥ 2 for versions (2)–(4), and one-sided operators. **The sheet needs the same additions as M1(1) and m1.**

## 5. Citations

Statement and number compared with the source, all in order unless an issue is listed: [LN] (Definition 2.1, Theorem 3.1, Section 6.1, Lemma 6.6, Section 8, Theorem 13.2 with 14·3ⁿ, Section 14); [Lac13] Theorem D; [Ler13b] Theorem 1.1; [NTV99] Theorems 0.1, 0.2; [Nie] Theorems 1.2, A; [FHF] Section 2.3; [RS] Theorem 1.9; [LSU12] Section 10; [HM]; [Kak22] Proposition 1.8; [HP13] Theorem 1.3 and (1.5), also in the journal version; [HRT] Theorems 1.3, 2.4; [Ler16] Theorem 3.1; [Li26] Theorem 1.2; [Ler26], [Tre15], [BCMP] (introductions); [Cen26], [CLR], [DiP26], [DP26] (abstracts).
[Tsu14]: preprint read; the number in the published version is taken from the text of the publisher's page as shown by a search engine.
Bibliographic data: 26 of the 35 entries compared with Crossref or zbMATH (m4, m5), seven preprints with arXiv, [Ler16] with the journal's file; [Fuj78] only with the reference list of [Tsu14].
Not opened: [Fuj78] (quoted through [Tsu14]), [Rut16] (quoted through [Nie]), [BB18] (through [Ler26]), [DJ84], [FS72], [Hyt12], [Ler13a], [Pet07], [Saw82]. The 1997 paper on one-sided operators was read in extracts (abstract, Lemma 1.4, text on Theorem 2.1).

## 6. Novelty

Searches on 22 December 2026: arXiv (19 queries, with the listings since September 2026), Crossref, zbMATH, HAL, DataCite with Zenodo, Hexagon, World Research State (complete index: 12,195 papers, 17,678 question records), three web searches. Terms: sparse operators or domination with martingale transforms, Haar multipliers, two weights, T1, cancellation, Hilbert transform, A₂, lower bounds.
No source for Theorems 2–6 or Proposition 1.2 was found. "As far as we know … new" is justified. Found: the papers in M1.

## 7. House style

Author line and pdfauthor correct; the disclosure sentence occurs exactly once; no other product, company, model or assistant names, no e-mail addresses. All 35 references are cited, no undefined references. The language is clear and neutral.

## 8. Optional addition (needs a second check before use)

`code_audit2/optional_onesided.diff` (to be applied after `fixes.diff`; compiles without warnings): a remark with a complete proof. For a one-sided operator T and w = A on (−∞,0), w = 1 on [0,∞): ‖T‖_{L²(w)} ≤ √2‖T‖_{L²→L²}, while one average has the norm [w]_{A₂}^{1/2}. So for one-sided operators the factor [w]^{1/4} of Theorem 6(a) must be replaced by at least c_T[w]^{1/2}, also for weights in A₂. The weight is Lerner's (arXiv:2612.03762, Section 1).

## 9. Files

| File in `code_audit2/` | md5 |
|---|---|
| `fixes.diff` | 15224376ff011bf5133d9436d650538a |
| `optional_onesided.diff` | 7dec85edcb5db36281343ee0fb5c4ad5 |

`check_construction.py`, `check_schur.py`, `check_hilbert.py`, `results.txt`: tests, not used in any proof.
