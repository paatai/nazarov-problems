Curated by Paata Ivanisvili

# Paper audit 1 of version 2, draft 1 — `paper/coefficient-problem-banach/main.tex` (N141, N142)

22 December 2026, 10:11–10:24 PT. Final version.

**Audited version.** md5 `b9d562d57d2db19f1e43739943978545`, 17 pages, 18 references, the version named in the task; unchanged at the end of the audit. It compiles without warnings and without overfull boxes.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 3. Every statement is correct, and every proof is complete and correct as printed, in the parts of version 1 and in the new parts. This includes **Theorem 8**, which STATUS.md marks because nobody except its author and the writer had checked it.

`code_audit1_v2/fixes.diff` contains all replacements (`patch -p1` in the paper folder). After the patch: md5 `42422166de997419b3a7640ad7a49519`, 17 pages, no warnings, no overfull or underfull boxes.

## 2. MINOR

| | Place | Issue and fix |
|---|---|---|
| 1 | abstract | It has 2068 characters (version 1: 1642). arXiv accepts at most 1920. Shortened to 1907 characters, counted without private macros. No statement is dropped. |
| 2 | Section 1.3, after Theorem 8 | "the hypothesis of that theorem [LS, Theorem 5.3], with M = 1, also follows from (6.1)" is true, but the reader has to find the reason. That theorem needs a vector in the *closure* of the coefficient body that vanishes outside an interval. Added: for real scalars and a finitely supported (b_j) some (±b_j) is a limit in ℓ² of families (x_j(f))_j with ‖f‖ ≤ 1. (If the optional diff is used, this sentence is replaced.) |
| 3 | Section 1.3, before Proposition 10 | "it cannot even be taken …, not even if" → "it cannot be taken …, not even if" |

*Not in the diff:* the last sentence of Section 1.6 (1) repeats a sentence of Section 1.3 (there is no c < 1 for which we know whether L(V) is bounded). One of them can go.

## 3. Proof check

I derived every step again from the text of the paper. Before that I had read only STATUS.md, REVISIONS.md and the two AUDIT.md; the hostile audit of `large-spaces-4` (Section 3, the source of Theorem 8) I opened afterwards. "Correct" means: complete and correct as printed.

### New in version 2

| Statement | Result, and what I looked at |
|---|---|
| (6.1) | Correct with η = 2√ε, also if only every constant below 1−ε is allowed: c₀ = 1−2ε in (2.1), and the sum is at most 2−2(1−2ε). |
| **Lemma 6.1** | Correct. *In B:* φ = 1 because t−t′ = 6ηt; if \|x_j(f)\| ≥ (2/3)b_j, then \|u_j(F±h)\| ≥ ta_j for both signs; the other indices of B have mass at most 9η²w ≤ w/4. *Outside B:* g has the slopes −2(6ηta_j)^{−2}·l with l = s, ta_j, s, and l is nondecreasing, also at both corners. So g is concave and nonincreasing, and g(\|u\|) is concave on ℝ and on ℂ. The increase is at most 9t²wη²/(6ηt)² = w/4, because b_j = 0 outside B. |
| **Lemma 6.2** | Correct. Number of steps n < 2ρ^{−1/2}, Σw_i ≤ 2ρ, then the Cauchy–Schwarz inequality: 3t(2ρ^{−1/2}·2ρ)^{1/2} = 6tρ^{1/4}. |
| **Proposition 6.3, (6.3)** | Correct. 6/(1−e^{−1/8}) = 51.1 ≤ 54; (24/23)·6 = 6.26 < 16 ln(3/2) = 6.49. |
| **Theorem 8(a)** | Correct. The least n satisfies n ≥ 1; the condition 54ρ_n^{1/4} ≤ a_j/2 contains ρ_n < a_j². (3/2)^n < 6 ln(108/a_j) ≤ 29 ln(e/a_j), 29^{1/9} < 3/2, so the factor is (1/2)(2/3) = 1/3. κ′ ≥ 0.193 ≥ 1/6. The exponent is 32η = 64√ε, the norm at most 324. |
| **Theorem 8(b)** | Correct. 𝓜_{t₀}(F₀) ≤ η^{−1}η² uses b_j ≥ a_j′. The bound for n uses δ² = η^{1/4} and ln(1/η) > 4. |
| Corollary 9 | Correct. The two ranges are separated at exp(2c₀/√ε); C₁√c₀ ≤ κ/2 is used in the second one. The derivation from Theorem 8(b) needs nothing else. |
| Proposition 10 | Correct. A cycle of length k has k different vertices that lie in two of its edges, so its edges cover at most nk−k points. The incidence graph is a forest with \|B\| < 4nε^{−2}; when an edge E is reached, only its parent has a sign; partial sums stay ≤ max b_j. |
| Proposition 11 | Correct. t_τ ≤ 1 from a_j ≤ 1; {ν > k} is known at the time k−1, so D_k is predictable; Λ ≥ 2/c is used for ‖D_k‖ ≤ 3 and for 4/Λ² ≤ c². The last bound also holds if L(V) ≤ 2/c. |
| Text after Theorem 8 | Correct: C₀ ≤ 1+ε gives 1/C₀ ≥ 1−ε; the case of all constants below 1 for finite J; Theorem 5.3 of [LS] for infinite J (MINOR 2). |

### Parts of version 1

| Statement | Result |
|---|---|
| (2.1), Lemmas 2.1–2.3, Proposition 2.4 | Correct. In Lemma 2.1 the case \|x\| > t is treated separately. |
| Theorem 1 | Correct. 2 log₂(2/c²) = 2+4 log₂(1/c); C₃ covers both conditions in (2.8); n ≥ 1; the passage from 1/e to 1 scales the shifts, too. (b) follows from (a) with A_j ≥ a_j. |
| Theorem 2 | Correct. First bound 8c₀^{−3} = 9c^{−3}; in the second one e·ρ_n = exp(1−θⁿ) ≤ s. |
| Section 3.1 (a)–(c), Corollaries 3, 4, 5, the bound √m/d(V) | Correct. |
| Remark 3.1 | Correct. The Schur property of the ℓ¹-sum; the theorem of Maurey and Pisier in the form that is needed. |
| Section 3.5 | Correct. The constant 2^{−1/2} in Khinchin's inequality is also valid for complex coefficients; β/2 leaves room. |
| Theorem 6, Remark 4.1 | Correct for both kinds of scalars. Σα_j² ≤ 4/3; 2(4/3)^{1/2} < 3; reflexivity gives T_N^*x_j ∈ Y_N. |
| Proposition 7 | Correct. \|l\| ≤ r_n because r_n is an integer; sum of squares at most 7/16. |

*Programs (evidence only).* `check_constants.py`: all explicit constants of Sections 2 to 7 and of the optional diff. `adversary.py`: both iterations run literally against an adversary who chooses the numbers x_j(f), real and complex, with shifts, a_j down to about e^{−30} (Section 2) and e^{−60} (Section 6): all inequalities hold. In the worst configurations the mean decreases by 1.0001 μw in Lemma 2.2 (claim: μw) and by 0.7501 w in Lemma 6.1 (claim: w/2). So Lemma 2.2 is sharp, and there is no sign error in either lemma.

## 4. Comparison with the sheets and with the two AUDIT.md

| Paper | Record | Agreement |
|---|---|---|
| Theorem 1, Section 3.1(b), Theorem 2, Corollary 3 | N141, Theorem, (b), (c), (a) | same constants and ranges; form (a) of Theorem 1 is an equivalent form |
| Corollary 4 | N141, "Related question" | same |
| Corollary 5; Theorem 6; Proposition 7 | N142, Theorem, (viii), (ix) | same; Theorem 6 also for real scalars, proved in the paper |
| Corollary 9; Propositions 10, 11 | N141, (x), (xi), (xii) | same; Corollary 9 also for complex scalars, covered by the proof |
| **Theorem 8** | on no sheet; `targets/large-spaces-4/AUDIT.md`, "Not on the sheets", item 2 (Theorem S, parts S1 and S2) | same statement. **This audit is an independent check of it** |

Both questions are called open in the abstract and in Sections 1.1 and 1.6, as on the sheets. The sheets still describe the paper with 11 pages, and N141 does not name it for (x)–(xii).

## 5. Credits, references, numbers

- *Opened by me:* Nazarov's text (both quotations word for word; definition, conjecture, the class Σa_j²\|log a_j\|^γ with γ > 2 for U(𝕋), Part 5 on Ball's theorem); Erdős–Hajnal, Definition 13.2, Theorem 13.3, Corollary 13.4 (every edge size k ≥ 2, any number of colours); Kislyakov 1988 (it confirms what is said about his paper of 1981 and U(𝕋), and the general form of the scheme in Part II); Johnson's answer (norm of order log n); Verreault's survey, Section 5.3 (it treats Nazarov's theorem). All are quoted correctly.
- *Companion papers,* compared with their present versions: [LS] Question 1.4, Theorem 1.5, Proposition 3.7, Theorem 5.3; [CP] Theorems 1, 3, 5, 8(a), Corollaries 4, 6, Propositions 4.2, 5.1, (1.7), Sections 1.5, 5.4, 8 (2); [HI] Corollary 1.5, Lemma 2.2. All numbers and statements are right.
- *Not opened:* Ball's chapter (the wording of his question agrees with the record in `targets/large-spaces/audit_hostile.md`, the section number with the review of the chapter), Maurey–Pisier (the form of Theorem 1.1 is recorded in `SECOND_CHECK_optional.md`), Lust-Piquard, Pisier 1975, Davis–Garling–Tomczak-Jaegermann, Kislyakov 1981, de Leeuw–Katznelson–Kahane.
- Crossref agrees for the ten journal articles that I looked up, except that it gives issue 1 instead of 3 for Ball 1991, with the same pages.
- All 18 references are cited, no reference is missing, and "new as far as we know" is limited correctly.

House style: author line and `pdfauthor` are exact, the disclosure sentence occurs exactly once, no internal jargon.

## 6. Optional: `code_audit1_v2/optional.diff` (after `fixes.diff`)

Two small additions with complete proofs, both from Section 6 without a new idea; 17 pages, no warnings, md5 after both diffs `36d6a151b434cc91cfd51083f8802c7e`.

1. *All constants below 1.* If the dual condition holds with every c < 1, the coefficient problem with z_j = 0 can be solved with ‖F‖ ≤ C for every C > 1, **for real and for complex scalars** (new Remark 6.4). The paper has this only for real scalars, by Theorem 5.3 of [LS]. The statement is part (S3) of Theorem S in the hostile audit of `large-spaces-4`; I checked it and wrote the proof in the notation of the paper. So its proof has an author and one independent reader.
2. *Theorem 2 for constants close to 1.* Its second bound holds with γ = C√ε, too. **This needs a second check;** STATUS.md mentions the statement, but nobody had proved it.

## 7. Files and independence

| File in `code_audit1_v2/` | md5 |
|---|---|
| `fixes.diff` | 0edac50ffceecbb40697710766874c43 |
| `optional.diff` | 48eddad676770889249ee49d433f2deb |
| `check_constants.py`, `check_constants.txt` | 4fb80d1f68cb8fb403b9650fbfcffd5f, ee2e0c8641b2ea9116647b12fcc266db |
| `adversary.py`, `adversary.txt` | 488d348193e707bca782b62058375cb4, 4bb83a53ee5bd606cc2b436d23b44af7 |

No file of the second auditor of version 2 was opened. The two audits of version 1 were not read either; I know their findings only from the list in `REVISIONS.md`.
