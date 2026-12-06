# five-conditions — revisions after the paper audits

- **Audits:** `AUDIT_paper_1.md` and `AUDIT_paper_2.md`, both PASS WITH MINOR REVISIONS.
- **Status:** revisions applied, awaiting confirmation by both auditors.
- **Build:** `main.tex` (758 lines) gives `main.pdf` with 15 pages. pdflatex was run three times, and the log is clean: no warnings, no overfull or underfull boxes, no undefined references. The PDF author is "Curated by Paata Ivanisvili", and Creator and Producer are empty.
- **Code:** all four scripts in `code/` were rerun, and every `.txt` output was regenerated; no check failed.

Below, "asked" is the auditor's request in brief and "done" is what was changed. Line numbers refer to the audited version.

---

## Audit 1 — required changes

### R1. Separate the arXiv preprint from the journal article; re-point the pinpoint citations

**Asked.** Split `[NTV99]` into the preprint arXiv:math/9711209 and the article J. Amer. Math. Soc. 12 (1999), 909–928. Point every pinpoint citation to the preprint. Quote, or at least report, the journal's wording of the question, and add the journal page if wanted. Optionally, cite the journal's Sections 2 and 4 in the proof of Corollary B.

**Done.**

- **Bibliography.** There are now two entries:
  - `[NTV97]`: *Bellman functions and two weight inequalities for Haar multipliers*, preprint, 1997, arXiv:math/9711209. This is the preprint's own title, without "The".
  - `[NTV99]`: *The Bellman functions and two-weight inequalities for Haar multipliers*, J. Amer. Math. Soc. 12 (1999), no. 4, 909–928.
- **Pinpoint citations.** All 22 now cite `[NTV97]`:
  - Section 1 (3×), Theorem 0.2 (2×), Theorem 0.3 (6×), Theorems 0.2 and 0.3 (1×);
  - Section 7 (2×), (7.1)–(7.3), (7.1) and (7.3), (7.2);
  - Lemma 3.3 (2×), Theorem 3.1, (3.1), Theorem 3.2.
  - The two references to "the Remark after Theorem 5.1" also name `[NTV97]`.
  - The title of Remark 2.2 is now "Comparison with [NTV97]".
- **Locator sentence.** A new sentence in §1.1 says that theorem, section, equation and page numbers of the work of Nazarov, Treil and Volberg refer to the preprint, which is longer than the journal version and numbered differently.
- **The question in the preprint.** The quotation is introduced as "In the concluding remarks of [NTV97] (Section 10, item 2, p. 35) the authors write:".
- **The question in the journal.** I read the journal article in an archived copy of the published PDF; the journal's own site refused automated downloads. The question is in Section 5, "Concluding remarks", on p. 926. The paper now quotes it verbatim:

  > Thus we have a list of five conditions in terms of v, w necessary and sufficient for the two-weight boundedness of Haar multipliers. We do not know whether these five conditions are independent. We strongly believe they are.

  It is cited as `[NTV99, Section 5, p. 926]`.
- **Correction to Audit 1.** The audit says the journal's introduction and concluding remarks are unnumbered. In the published PDF they are Section 0, "Introduction", and Section 5, "Concluding remarks". The other facts I checked agree with the journal text:
  - the sections are §1 (weighted Carleson embedding), §2 (dyadic Sawyer theorem, with the relaxed condition in §2.1), §3 (square function) and §4 (Haar multipliers, with conditions (1), (2_w), (2_v));
  - the theorems and lemmas are unnumbered;
  - for the A∞ facts the journal refers the reader to its preprint;
  - the two titles differ as stated.
- **The journal's list of five conditions.** The paper now explains the list in the following terms, all checked against the journal text:
  - Three of the conditions are (1), (2_w) and (2_v) of `[NTV99, Section 4]`. For coefficients a_J = 1 these are (1.1), (1.2) and (1.3) up to constant factors.
  - The other two are the Sawyer-type testing conditions of `[NTV99, Section 2]` for the positive operator T̃₀ of `[NTV99, Section 4.3]`. For a_J = 1 that operator corresponds to T₀. I did not claim equality, because the journal normalizes Δ_J and A_J^(w) = Δ_J w/⟨w⟩_J differently.
  - In the journal's Section 2 the testing conditions use full test functions (Verbitsky's form ∫_I |T₀(wχ_I)|² v ≤ C w(I), and Sawyer's original form over ℝ). (T1) and (T2) are the relaxed forms of `[NTV99, Section 2.1]` and `[NTV97, Theorem 0.3]`.
  - Theorem A applies to both forms (Remark 2.3(ii)), and Theorem C is proved for (T1) and (T2).
- **Other journal citations.** `[NTV99]` is otherwise cited only for:
  - the characterization and the method, together with `[NTV97]` (§1.1 and §1.3);
  - Remark 2.3(ii) ("the two forms of Sawyer's condition discussed in [NTV99, Section 2]", Audit 1 O8);
  - the proof of Corollary B ("see also [NTV99, Sections 2 and 4]", optional item R1(e)).

### R2. Integer translations do not preserve the dyadic grid

**Asked.** Correct the false statements in Remark 2.3(iv) (line 210) and in the proof of Lemma 4.2 (line 341). Translation by 1 maps [0,2) onto [1,3), which is not dyadic. Make the gluing argument use translations only where they are valid.

**Done.**

- **Remark 2.3(iv)** now states the correct invariance. Let J, J′ ∈ D and let θ be the increasing affine map of J onto J′. Then:
  - θ maps D(J) onto D(J′), and the left and right halves of each I ∈ D(J) onto those of θ(I);
  - θ preserves averages, and |θ(I)|/|θ(I′)| = |I|/|I′|.

  Hence the normalized quantities at I ∈ D(J) equal those at θ(I) of any pair that coincides with (v∘θ⁻¹, w∘θ⁻¹) on J′. The remark adds that dilations by 2^j preserve D, but integer translations preserve only the dyadic intervals of length at most 1, with [0,2) ↦ [1,3) as the counterexample.

  This general form, which is not restricted to θ(J) ∈ D, also covers Remark 5.3(iii), where an interval J is mapped onto [0,1). I used θ rather than the auditor's φ, because §7 uses φ for functions on D.
- **Proof of Lemma 4.2.**
  - "Integer translations preserve D" is replaced by: the translation t ↦ t − j maps the dyadic intervals in [j, j+1) onto those in [0,1), preserving inclusion and halves (Remark 2.3(iv) with J = [j, j+1), J′ = [0,1)).
  - In the case |J| ≥ 2, the values at the unit intervals U ⊆ J are now obtained explicitly "by the case |J| ≤ 1, applied to U".

  So no translation of an interval of length at least 2 is ever used. The rest of the argument was already correct: for |J| ≥ 2 both halves of J are unions of unit intervals with averages 1, so J does not contribute, and the left sides at J are averages of the values at the unit intervals.

### R3. Credit the earlier partial results; mark the insufficiency statement of NTV as unproved

**Asked.**

- Add the remark of [VV, §0]: (1.1) alone is insufficient [N], and (1.1) and (1.2) together are insufficient, by a Bellman function argument in [NV].
- Add the [NV] reference.
- Rewrite Remark 5.3(ii) to say that NTV state the insufficiency of (1.1)–(1.3) without proof.
- Check that [NV] contains no pair satisfying (1.1)–(1.3) with T₀ unbounded.

**Done.**

- **§1.3.** After the sentence on the exact Bellman function of [VV], the paper now says that Vasyunin and Volberg recall [VV, Section 0] that (1.1) alone does not suffice [N], and note that (1.1) and (1.2) together do not suffice either, with reference to a Bellman function argument in [NV]. It adds that this also follows from Theorem C: the fail-set {1.3, T2} gives (1.1) and (1.2) without (1.3), and symmetrically {1.2, T1} gives (1.1) and (1.3) without (1.2). I checked the [VV] wording in its text. In its notation u is our w, so (2_u) is (1.2).
- **Bibliography.** I added `[NV]` F. Nazarov and A. Volberg, *The Bellman function, the two-weight Hilbert transform, and embeddings of the model spaces K_θ*, J. Anal. Math. 87 (2002), 385–414. The data were checked against the DOI metadata.
- **Remark 5.3(ii)** now reads: "Section 1 of [NTV97] states, without proof, that in general (1.1)–(1.3) are not sufficient for the uniform boundedness of the multipliers. We know of no example showing this. By Corollary B, such an example exists if and only if one of the undecided sets {T1}, {T2}, {T1, T2} of Table 1 is a fail-set." This also covers Audit 2 O3. Section 1 of the preprint is the only place where the statement appears, and I confirmed there that no proof or example is given.
- **Checking [NV].** I could not obtain the full text of [NV]:
  - there is no preprint version;
  - the review in the standard review database is withheld for licensing reasons, and only its keywords are visible ("dyadic transform, Clark measure, Tb theorems, two-weightedness, embedding theorems, inner function, boundedness, two-weight Hilbert transform");
  - the open bibliographic metadata contain no abstract.

  The paper attributes to [NV] only what [VV, Section 0] says about it. Nothing in that description or in the keywords suggests that [NV] contains a pair satisfying (1.1)–(1.3) with T₀ unbounded, but I could not confirm this. It is listed under "Unresolved" in `STATUS.md`.

### R4. Clash of notation T′ in Corollary 3.3

**Asked.** T′ is the (T2) constant in Theorem A, §2 and §7. Rename the strict (T1) constant in Corollary 3.3.

**Done.** The statement now uses T^⊊ (`T^{\sm}`): "(1.1) with constant Q and the strict reading of (T1) with constant T^⊊ imply (1.2), in either reading, with constant (160/3)Q + 24√(QT^⊊) + 3T^⊊". The proof already used T^⊊_J. In `code/check_identities.py` the corresponding symbol `Tp` became `Ts`, and its label now names the strict (T1) constant. T′ now denotes only the (T2) constant.

---

## Audit 1 — optional suggestions

| Item | Decision |
|---|---|
| O1. Sharpen Remark 3.4; state the range of J in §6 | **Done** (see below). |
| O2. Correct the journal's A∞ remark using the spine pairs | **Not done** (see below). |
| O3. Theorem C under the journal's full testing conditions | **Not done** (see below). |
| O4. Say which A∞ is meant in Remark 5.3(i) | **Done.** The remark now says that the proof of [NTV97, Theorem 3.1] uses A∞ only through the summation condition [NTV97, (3.1)] of [FKP, B] for the weight in question. So in a pair as in Problem 5.2, neither weight satisfies this summation condition, and in particular neither is in A∞. I checked in the preprint that the proof for v ∈ A∞ uses only (3.1) (via [FKP]) and Lemma 2.1 there. |
| O5. Say how Remark 2.2 differs from NTV's (7.1), (7.3) | **Done.** "These are exact forms of the heuristic computations [NTV97, (7.1), (7.3)], where the factor K_J + m_J appears as K_J." |
| O6. Cite [VV] first after Proposition 7.7 | **Done.** "[VV] (see also [NTV97, Lemma 3.3] with α = 1)". |
| O7. Consistent spelling | **Done.** Every occurrence of realise/realised/realises/realising became the -ize form (46 occurrences, including the table, the caption and §7). The label `def:realise` became `def:realize` in all its uses. No other British spellings were found. |
| O8. Mention the journal's form in Remark 2.3(ii) | **Done.** "These are the two forms of Sawyer's condition discussed in [NTV99, Section 2]." |

**O1 in detail.** Remark 3.4 now uses the intervals J_k = [0, 2^{-k}) for all k ∈ ℤ, and computes exactly, for j ≥ 0:

P_{J_{-j}}/b_{J_{-j}} = 4(2^n − 2^{-j})/(1 + 2^j ε).

The values Q = (1−c)(2^n + ε) and T ≤ 8c²2^n are unchanged. The bound |J_k| b_{J_k} = 2^{-k}ε + 1 ≥ 1 is now stated for all k ≤ n−1, negative k included. Letting ε → 0 and then j → ∞:

- the ratio tends to 4/((16/3)(1−c) + 24c²), which is 27/34 at c = 1/9, **for every fixed n ≥ 2**;
- at c = 0 the ratio of the best (1.2) constant to Q tends to 4, so α ≥ 4 without the factor 1 − 2^{-n}.

The sentence "In our numerical experiments the ratio never exceeded 0.794" had to change. The new exact window checks reach 0.794069, which exceeds 0.794 but is below 27/34 ≈ 0.794118. The sentence now reads "stayed below 27/34 ≈ 0.79412", which is true of all our data.

§6 ("Extremal family") now says that those pairs live on [0,1). The reported values 0.744485, 0.781710, 0.791016 and 0.793342 are the largest ratios over the dyadic J ⊆ [0,1), and they are attained at [0,1). The script now prints where the maximum is attained. §6 also reports the new exact window computation for the pairs of Remark 3.4 themselves.

**O2, not done.** A correct remark would need a complete proof that the glued spine pairs have v in A∞, with a constant uniform over the blocks, across the gluing, and at the intervals of length at least 2. It would also have to settle whether the journal means the dyadic or the classical A∞ class. That is a new result with its own proof, which goes beyond a minor revision. The paper does not use the journal's remark: Remark 5.3(i) relies only on the proved preprint Theorems 3.1 and 3.2, which Audit 2 O7 also notes. The point is recorded in `STATUS.md` as a possible addition.

**O3, not done.** The auditor's own estimates of the ancestor and global tails are described as rough and are not in the paper. A complete verification for the dyadic logarithm and for the spine blocks would add new proofs. As the auditor says, R1(d) suffices: the paper states that Theorem A holds for both forms (Remark 2.3(ii)) and that Theorem C is proved for (T1) and (T2).

---

## Audit 2 — required changes

### R1. Separate the preprint from the article (the locators refer to the preprint)

**Asked.** Either a combined entry with a locator sentence, or, as an "equivalent alternative", two keys with all locators on the preprint. Also introduce the quotation as coming from the preprint, and add the journal's statement of the question.

**Done.** I used the two-key alternative, as described under Audit 1 R1: `[NTV97]` and `[NTV99]`, every locator on `[NTV97]`, the locator sentence in §1.1, the quotation attributed to [NTV97] (Section 10, item 2, p. 35), and the journal's passage quoted with its location (Section 5, p. 926).

### R2. Remove the stale "under verification" labels from the code

**Asked.** Fix the label in `code/check_identities.py` (line 103) and the docstring of `code/check_pending.py`. Renaming the latter to `check_section7.py` is optional. Regenerate the outputs.

**Done.**

- `check_identities.py` now prints `== Section 7: identities`. `check_identities.txt` was regenerated: 33 + 13 = 46 identities, all verified exactly. The only other change in that output is the renamed Corollary 3.3 label (Audit 1 R4).
- `check_pending.py` was renamed to `check_section7.py`.
  - Its docstring now begins "Checks for Section 7." and its `Run:` line now writes `check_section7.txt`. It also says that Part 3 (Remark 7.6(i)) is exact.
  - The old `check_pending.txt` was deleted, and `check_section7.txt` was generated: 1608 random trees, 682800 exact checks, no failure, plus the Example 7.1 values and the Remark 7.6(i) table.
- The remaining scripts were rerun as well: `check_examples.txt` (content unchanged) and `check_theorem1.txt` (see below).

---

## Audit 2 — optional suggestions

| Item | Decision |
|---|---|
| O1. Range of ε in Remark 7.6(i) | **Done, with one correction** (see below). |
| O2. Sharpen Remark 3.4 | **Done** (same as Audit 1 O1). |
| O3. Remark 5.3(ii): no example is known | **Done** (same as Audit 1 R3). |
| O4. [VV]/[NV] remark and the t-Haar multiplier paper | **Done.** See Audit 1 R3; §1.3 mentions both fail-sets {1.3, T2} and {1.2, T1}. Added `[CHMPW]` D. Chung, W. Huang, J. C. Moraes, M. C. Pereyra, and B. D. Wick, *Weighted inequalities for t-Haar multipliers*, J. Geom. Anal. 35 (2025), no. 6, Paper No. 173; arXiv:2303.14556 (data checked against the DOI metadata). §1.3: "For the t-Haar multipliers, a two-weight characterization of the same form was proved in [CHMPW]; there, when the two weights of the problem coincide and t ∉ (0,1), the condition on the positive operator follows from the other three." I checked this against the arXiv text, which says that for u = v and t ∉ (0,1) its condition (iv) is implied by (i)–(iii). |
| O5. Form of the [N] entry | **No change**, as suggested. |
| O6. Corollary 3.3 constant not sharp | **Done.** "We did not try to optimize this constant." |
| O7. The journal's A∞ statement | **No change**, as suggested. Remark 5.3(i) relies on the proved preprint theorems. |

**O1 in detail.** I added: "Since 1 + √(2V) + 4V < 5 + √2 for V < 1, the strict reading of Proposition 7.5 fails for every ε < 1/(5 + √2)." The second half of the suggested sentence said that the constant of (T1) "is not bounded by any function of V times the constant of (T2)". That is stronger than the example shows. In the example V = (1−ε)² → 1 as ε → 0, so a function ψ that blows up at V = 1 is not excluded; ψ(V) = 1/(1 − √V) = 1/ε is an instance. The paper now says that the constant of (T1) is not bounded by ψ(V) times the constant of (T2) "for any function ψ that is bounded on [0,1)".

In `check_section7.py`, Part 3 now decides exactly, for each ε in its list, whether the ratio 1/ε exceeds 1 + √(2V) + 4V. The answer is no for ε = 1/2, and yes for ε = 1/10, 1/1000 and 10⁻⁶. The script also prints the ε < 1/(5 + √2) ≈ 0.1559 remark.

**Window check for O2, and a note on Audit 2's number.** `check_theorem1.py` has a new exact check of Remark 3.4 itself. The pair is placed on the window [0, 2^m), rescaled to [0,1) using Remark 2.3(iv), with ε = 2^{-30}. The script asserts:

- the formula for P/b at every J_k, −m ≤ k ≤ n;
- that the suprema of s_I and M_I/b_I over the window are Q = (1−c)(2^n + ε) and 8c²2^n/(1 + 2^{1−n}ε).

For c = 1/9 and n = 6, the largest ratio over the dyadic J ⊆ [0, 2^m) is attained at [0, 2^m). It equals 0.781710, 0.792567, 0.793924 and 0.794069 for m = 0, 3, 6 and 8. For n = 2 and m = 12 it is 0.794066. At c = 0 the ratio of C_{1.2} to Q approaches 4.

Audit 2 reports 0.792567 for "the window [0,64)" at n = 6. That is our value for the window [0,8). For [0,64) we get 0.793924, which equals the closed form (27/34)(1 − 2^{-12}) to six digits. Audit 1's example, 0.7879 at n = 2, ε = 2^{-14}, j ≤ 7, also agrees with the closed form, whose maximum over j ≤ 7 is attained at j = 6.

The random-tree part of `check_theorem1.txt` is unchanged, since it uses the same seed: 4446 trees, of which 3300 were compared with the brute-force evaluation; 513102 identities and 3471030 inequalities; no failure; largest ratio 0.74677. This agrees with the counts reported by both audits.

---

## Other changes

- **References.** There are now 14 items. Three were added: `[NTV97]`, `[NV]` and `[CHMPW]`. `[NTV99]` is now the journal article only, and the label width is set by `[CHMPW]`.
- **Abstract and §1.2/§1.4.** "realises/realised" became "realizes/realized" (part of Audit 1 O7).
- **Remark 3.4.** The bound for c = 0 is written with a slash, for readability.
- **Files changed.**
  - `main.tex`, `main.pdf` and `STATUS.md`.
  - In `code/`: `check_identities.py`, `check_identities.txt`, `check_theorem1.py`, `check_theorem1.txt` and `check_examples.txt` (regenerated, content unchanged).
  - `code/check_pending.py` and `code/check_pending.txt` were replaced by `code/check_section7.py` and `code/check_section7.txt`.
  - This file is new.
- **No mathematical result changed.** The statements of Theorems A and C, Corollary B, the table and all constants are as audited, except that Remark 3.4 is sharper.
