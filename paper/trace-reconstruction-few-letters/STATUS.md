Curated by Paata Ivanisvili

# STATUS — paper/trace-reconstruction-few-letters

Status: draft 1, before the paper audits (22 December 2026, 09:54 PT)

- Title: "Lower bounds for trace reconstruction from few letters of each trace". 11 pages, 12 references, `amsart`.
- Problem N203 (Nazarov–Peres 2017, Section 1), partial result for a restricted class of estimators. Target: `targets/trace-reconstruction-order` (part 1).
- **Nothing new is claimed on T(n) for unrestricted estimators.** The abstract, Section 1.1 and Section 1.6 say so.
- Name of the folder: "few letters" instead of "local", because in the literature "local" means consecutive letters, and the theorem is about letters at arbitrary places.

| File | md5 |
|---|---|
| `main.tex` (484 lines) | c94e8f798d99ddfd4b4ed0922a51b010 |
| `main.pdf` (11 pages) | b48fbe58a7eb51c51552add56c6c8099 |

Build: three runs of `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no warnings, no undefined references, no overfull or underfull boxes. The paper relies on no computation, so there is no `code/`.

## Sources

| Short name | File | md5 |
|---|---|---|
| C | `targets/trace-reconstruction-order/constructor_A.md` (with the errata of 09:01 PT) | 4d1b4adbbb63642483e922508ac4d21c |
| H | `targets/trace-reconstruction-order/audit_hostile_A.md` | d9692674ffaea604c34e50146bf9dd10 |
| B | `targets/trace-reconstruction-order/blind_reconstruction_A.md` | 30d61a3fe4f9a826634d36d81de1e17e |
|  | `targets/trace-reconstruction-order/AUDIT.md` | 27d0ddba0a7ee339e2e84cbb1735d75c |
|  | `problems/N203-…/problem.tex` | eec07e3039822675216b5dec70c708ca |
|  | `catalog/recheck/deep_check_N203_C.md` (power three in the upper bound) | 3548e258d55ece6230c6dd819e6b1f04 |

Read but not used in the paper: `constructor_A2.md` (84fb12078d1cf6b7b00d6a310693c084), `audit_hostile_A2.md` (d43cf824f8ae4bdb17b8e6a9b99e66fb), `blind_reconstruction_A2.md` (e288a88a1d9c3c86c04b0da7876918aa). The author of this draft wrote none of these files.

## Map: statements, sources, checks

"Both" = hostile audit and blind reconstruction.

| Paper | Source | Checked before |
|---|---|---|
| Theorem 1(a), k ≤ log n/(100 log log n), exp(−n^{1/(7k)}) | record, item 1; the sheet, part (1) | both |
| Theorem 1(b), sums, exp(−n^{1/(8k)}) | record, item 2; the sheet, part (2) | both |
| Theorem 1(c), fixed k, exponent 1/(3(2^b−1)) | C Theorem 1, "More precisely"; B Section 3.6 (same K, L, s) | both for functions of k letters; for sums it is one line, (4.3) |
| Corollary 2 (numbers of traces) | the sheet, consequence (a); H Section 7 | stated in the record as immediate; proof here, 4 lines |
| Corollary 3 (statistical queries) | C Corollary 2(a), (b) | both |
| Corollary 4 (size of the statistics) | C Corollary 2(c) | both |
| **Remark 5 and Section 6 (lengths of the traces, adaptive reading)** | H Section 8, Proposition A and Corollary B | **one author; the proof here is different (see below). Not checked by anybody else** |
| **Remark 6, first part (every γ < 1/6)** | B Section 3.6 | **B only for (a); (b) follows with the same two lines** |
| **Remark 6, second part (explicit words with the signs of Thue and Morse, bound exp(−c(log n)²))** | new here, direct consequence of Proposition 3.1 | **not checked before** |
| Lemma 2.1 (differences of ν_m) | C Lemma 4.2, B Lemma 3.2 | both |
| Lemma 2.2 (differences of the law of the places when a group is moved) | contains the end of C Lemma 4.11 and of B Section 3.5; new form with commuting translations | method: both |
| Lemma 2.3 | (a) C Lemma 4.4, B Section 3.2; (b) replaces Newton's formula (C Lemma 4.5, B Lemma 3.3) by the division by (1−X)^r | (a) both; (b) new proof, 4 lines |
| **Proposition 3.1, Lemma 3.2 (induction on the scales)** | **new proof of the combinatorial part; see the next section** | the statement of Theorem 1: both; **this proof: not checked before** |
| Section 3.2, (i)–(iii) (group, exceptional vectors, motion) | C Lemmas 4.8–4.10, B Section 3.4 | method: both |

## The main deviation from the reports

C and B expand a product of k letters in signs along the tree of the nested words and show that every term has a vertex with only one signed child. The paper uses an induction on the scales instead (Lemma 3.2): the sign of a word of scale j is invisible for statistics that have fewer than 2^j letters in it. If fewer than 2^{j+1} letters lie in a word of scale j+1, then at most one of its L subwords in the middle contains 2^j or more of them; the signs of the others are removed by the induction hypothesis, and the remaining word is moved. The words, the parameters and the analytic part are the same. The loss is (2L²)^b·2k² instead of 12^{kb} (C) or 4^{k+1}6^{kb} (B); it is harmless.
- There is no expansion of f in products of letters, no tree, no labels, and no factor for the end of the word: the word is continued by infinitely many blanks, so that Y_s = x_{ρ_s} for all s.
- If an auditor finds a gap in Lemma 3.2, it can be replaced by B Sections 3.3 and 3.4 without any change of the statements, except for the loss in Proposition 3.1.
- Tests (evidence only, not in the paper): the decomposition in the proof of Lemma 3.2 was checked exactly on four small examples with random g, and the motion (3.9) on 9945 random configurations.

Section 6: H treats the length by a separate estimate for the binomial factor. Here the event "length = m" is written as "the (m+1)-st retained place is n", up to an independent factor p. So the length is one more place, fixed at n, and Lemma 3.2 applies.

## Points that a referee should check first

1. Lemma 3.2 with its "Addition" (g may depend on the sets I_M(a)), and the step "At most one word contains many places".
2. Section 3.2 (iii): all letters agree after the motion; (iv): the passage to the sum over Λ.
3. Section 4: the constants λ(q), Q₀(q), n₀(q) do not depend on k.
4. Remark 5 with Section 6. If it is not confirmed, delete it together with Section 6 and one sentence in Section 4; nothing else depends on it.
5. Remark 6. It can be deleted without other changes.
6. Section 1.4, "The upper bound in (1.1)": the power three without the factor (log log n)^6 is not stated in the cited manuscript; it follows from its proof. The two exponents were compared again with the text (t = log₂7.98, α = 0.001).

## Corrections from the checks

- E1 (missing hypothesis in C Lemma 4.9): the sets Ω_c contain only configurations with a place in the c-th word in the middle, 0 ≤ c < L.
- E2 (meaning of "active"): not needed; there are no labels.
- E3: range k ≤ log n/(100 log log n), as on the sheet.
- E4: upper bound (log n)³ in (1.1), and C(log n)² letters after Corollary 4.
- S1: for k = 1 the stronger known bound is named in the abstract and in Section 1.4. S2: restricted class, nothing new on T(n). S3: f may depend on the pair, and |f| ≤ 1 on all of {0,1,⊥}^n. S4: numbers of traces, Corollary 2. S5: no project language.
- One credit more than in the reports: for k letters at arbitrary places the bound C_q k n^{−1/2} for the tolerance is contained in Chen–De–Lee–Servedio, Claim 24.
- De–O'Donnell–Servedio, Section 7, ask for lower bounds beyond single letters and mention covariances of pairs; this is quoted in Section 1.2.

## Not in the paper

- Part 2 of the target (two models of the construction behind the lower bound for T(n)) and Proposition 3 of part 1. They concern unrestricted estimators, the record makes no claim of novelty for them, and they would distract from the theorem. They stay on the sheet.
- The remark on small retention probability (target `trace-reconstruction-worst-case`).

## Literature opened for this draft

Nazarov–Peres (arXiv v1), De–O'Donnell–Servedio (arXiv), Chen–De–Lee–Servedio (arXiv and the published version), Cheng et al. (arXiv), Burudgunte–Valiant–Wang (arXiv v1), and the three manuscripts of September and October 2026. Quotations and theorem numbers were compared with these texts. Bibliographic data: Crossref and DataCite, 22 December 2026. New searches (6 arXiv queries, 2 web searches) found no bound for statistics of k ≥ 2 letters at arbitrary places beyond Claim 24.
