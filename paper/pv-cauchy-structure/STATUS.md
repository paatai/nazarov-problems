Curated by Paata Ivanisvili

**Status: DRAFT, paper audit pending** (version 2, 29 December 2026, 16:02 PT; the version before was FINAL, its record follows below).

| | |
|---|---|
| Version | 2: new Section 11, solutions with atoms and an integrable maximal function (problem N054) |
| Pages | 19 (before: 17) |
| `main.tex` | md5 54b051e2e02a2a1e91cace6691cfb0c3 |
| `main.pdf` | md5 a7be78efc6f5eb43e2d62817631f830c |
| Sources | `targets/riesz-reflectionless-additions/`: `constructor_A.md` (a926d7b889a00a9a312260ff7bddbf7b), `audit_hostile_AD.md` (5c8a2034024fef560a3a2fc1261e2d48), `blind_reconstruction_AD.md` (eccb53e39c33c8e76d9447ef18129733); verdicts in `AUDIT.md` there |
| Changes | `REVISIONS.md`, section "Version 2" |

**What is new.** Proposition 11.1: if C(ν) exists |ν|-a.e. and C_*ν ∈ L¹(|ν|), then (𝒞ν)² = Σ m_j²(z−z_j)^{−2} + 2𝒞(C(ν)ν) a.e.; so ν is a solution if and only if (𝒞ν)² = Σ m_j²(z−z_j)^{−2} a.e.; then ν(ℂ)² = Σ m_j², and a positive solution is 0 or a point mass. Compact support is not needed.

**Credit (mandatory, from the hostile audit).** The proof is that of Melnikov, Poltoratski and Volberg, arXiv:0704.0621, Theorem 2.2, with atoms allowed; the statement on positive measures is in essence their Theorem 2.6 (with a correction for measures carried by a hyperplane). Both are quoted in the text and in Remark 11.2. The texts were opened by the integrator.

**Which proof.** That of the blind reader (Sections 7 and 8), in the notation of the paper.

**Points that a paper auditor should attack.**
1. Proposition 11.1(a), (b) in the general form (C(ν) not assumed to be 0; the equivalence). It is the auditor's optional strengthening S2 (Section 9 of the hostile audit); the blind reader proved the direction from solution to formula. The integrator re-derived it.
2. Proposition 11.1(c) without compact support: the means over annuli.
3. Remark 11.2: the correction to Theorem 2.6 of Melnikov, Poltoratski and Volberg.
4. Remark 11.3: the three examples.
5. Why this paper and not `paper/cauchy-pv-zero-density`: Theorem 1 and Remark 10.2 here already treat solutions with atoms, and the example of Remark 10.2 shows that the integrability is needed.

---

Record of the earlier version:

**22 December 2026, 19:37 PT: a missing credit and a note on the open questions.** (1) Section 1.3 now says that for bounded sets of positive length on a line the existence of non-zero complex solutions without atoms was known: H. Widom, Trans. Amer. Math. Soc. 97 (1960), 131–160, and K. F. Clancey, Trans. Amer. Math. Soc. 212 (1975), 347–354, Theorem 1. So Theorem 4(c) is new only for sets that are not contained in a line, and the paper says so. The credit was asked for in `targets/pv-cauchy-measures-3/audit_hostile_A.md`, F4; the sheet N054 has had it since then. (2) A dated note at the end of Section 10 states what is known now on the two open questions (sheet N054, parts (A)–(E)): an approximation theorem for the densities on a given rectifiable set, and the set of the compact sets that carry positive solutions is analytic and not Borel. New references [2], [19], [33]; the other numbers have moved, so [28], [29] in the entry below are now [30], [31]. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `8144e7a3c30b6ed319921bf1c224a300`, `main.pdf` md5 `94317f82cade6575f0f411af92821969`, 17 pages. The text before (commit 807d3bcb): `main.tex` md5 `0d2c61d0ac926ec28a315c8ef37b4276`, `main.pdf` md5 `baaa540f183a5f056dd9a0f96eff4e74`. Other md5 sums and page numbers in this file are older.

**22 December 2026, 16:56 PT: credit to earlier texts.** The paragraph after Corollary 1.2 now says that solutions with this property were given before by A. Koide (unrefereed preprint, 5 December 2026) and by A. Vázquez Velasco (two unrefereed texts, pushed on 17 December 2026, 20:12 PT, commits 0c58188e0 and 768b6b6e4). New references [28], [29]. The corollary was never called new here. No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 0d2c61d0ac926ec28a315c8ef37b4276 (798 lines), `main.pdf` md5 baaa540f183a5f056dd9a0f96eff4e74 (17 pages, 30 references). The numbers in the text below belong to the version of 06:55 PT. Exact texts: `REVISIONS.md`, last section.

# STATUS — paper/pv-cauchy-structure

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

22 December 2026, 06:55 PT.

- Title: "The structure of complex measures with vanishing principal-value Cauchy transform". 17 pages, `amsart`, 28 references.
- Problem: N054 (stays partial); target `targets/pv-cauchy-measures-2`. The paper says in the introduction and in Section 10 what remains open (the weights for a given rectifiable set; the sets that carry positive solutions).

| File | md5 |
|---|---|
| `main.tex` (792 lines) | 594d667508d281b8b3ce8ffa79666ba0 |
| `main.pdf` (17 pages) | f23e928d9cb07293db7778b0c7c41fad |
| `AUDIT_paper_1.md` (ACCEPT WITH FIXES; fatal 0, major 0, minor 13; one optional addition) | 2beb2db3dc5f0c24490f698389a5da31 |
| `AUDIT_paper_2.md` (ACCEPT WITH FIXES; fatal 0, major 0, minor 11) | 353556ca0833b205d600c62217b8e894 |

Both audits read draft 1 (`main.tex` d9210f8d80d42ebe313282548f62592e, 17 pages). All changes: `REVISIONS.md`. No theorem changed. One step of one proof (Lemma 5.2, Step 2) is shorter, because it now quotes Lemma 5.1.

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed. The new PDF was read once completely.

## Checks of the results

- Hostile audit (`targets/pv-cauchy-measures-2/audit_hostile_A.md`): all claims VALID.
- Blind reconstruction (`blind_reconstruction_A.md` there): all statements VALID, with a different proof of Theorem 2 that does not use a T1 theorem. The paper contains the first proof only.
- The five statements that draft 1 listed as checked once (Lemma 3.2(a) in the form S >= 0; Remarks 10.1, 10.2, 10.3, 10.4) were checked line by line by both paper audits: proofs complete and correct. For Remark 10.1 the proof of Lemma 6 in the blind reconstruction is a second proof.

## Deviations from the audits

1. *Audit 2, issue 6 (first half), not used.* It proposed to say that the hypothesis "absolutely continuous" is missing in [MPV, Theorem 5.4]. This is true only for the arXiv version. The published version (Publ. Mat. 52 (2008), p. 310) states: "If ω is absolutely continuous, then it is reflectionless." It was opened during the merge, and audit 1 reports the same. So the sentence of draft 1 was right and is kept; what follows from a missing hypothesis is said with [NVY, Theorem 1.1] (second half of issue 6, issue 7).
2. *Same point in both audits.* The wording of audit 1 is used for its fixes F2, F3, F4, F6, F7, F10 (issues 2, 9, 5, 3, 4, 8 of audit 2): it is shorter or more complete. In particular the part of zero density is now called μ° (F3), and μ₀ is only the localized measure; the renaming proposed in issue 9 of audit 2 is not needed.
3. *One change that follows from F8 of audit 1:* in the proof of Corollary 1.2, "is a relatively closed subset of a diameter of D and contains no interval".

## Not used: optional addition of audit 1

`code_audit1/optional_additions.diff`: for a bounded Borel set E of positive length on the line, ν_E is P-critical for a compact polar set P if and only if P contains the essential boundary of E in the line; so the second form of [VA, Problem 5.1] (finite sets, analytic arcs) has a negative answer too. It is a new result and was not part of the merge. (The negative answer to the second form alone is not new: Koide; the second text of Vázquez Velasco.) The merger read its proof line by line, together with [MFR, Proposition 5.23]: correct. It can be added on request.

## Errata of the target

F1, F2, F3 (credit): Section 1.3. F4 (atoms): Remark 10.2; Theorem 3 is stated for measures without atoms. F5 (numbers in the earlier paper): Theorem C quotes Theorem 1. O1: Lemma 3.2(a). Supplement S1: Remark 10.1. Supplement S3 (unbounded E of finite length in Theorem 4(a)): not in the paper.

## Map: statements of the paper → sources

| Paper | `constructor_A.md` (C), `audit_hostile_A.md` (H) |
|---|---|
| Theorem 1, Corollary 1.1 | C Theorem 3 |
| Theorem 2 | C Theorems 1 and 2 |
| Theorem 3, Lemma 8.1 | C Theorem 4, (8.1) |
| Theorem 4 | C Theorem 5 |
| Corollary 1.2 | C Corollary 6 |
| Lemma 3.1; Lemma 3.2 | C (3.1)–(3.4); C Lemma 3.1 with H O1 |
| Proposition 4.1; Lemmas 5.1, 5.2 | C Lemmas 4.1, 5.1, 5.2 |
| Lemmas 6.1, 6.2, Section 6; Proposition 7.1 | C Section 6; C Proposition 7.1 |
| Remarks 10.1, 10.2; 10.3, 10.4 | H S1, S2 with F4; C Remark 9.5 (b), (a) |

## Bibliography

27 entries plus the companion paper, all cited. New against draft 1: Li, Nazarov–Volberg–Yuditskii, Preiss. Opened by the writer, the auditors or the merger: Garcia–Mashreghi–Ross, Jaye–Nazarov, Jones–Poltoratski (Theorems 1.1, 1.4, Section 4.1), Li (Theorem 1.1), Martínez-Finkelshtein–Rakhmanov, Melnikov–Poltoratski–Volberg (both versions), Nazarov–Treil–Volberg (both papers), Nazarov–Volberg–Yuditskii (Theorem 1.1), Poltoratski–Remling, Tolsa 2007 (Theorems 1.1, 1.3), Tolsa's survey, Tolsa–Verdera, Van Assche. Koide: abstract only (on 22 December, 16:55 PT, the whole text was read by one reader: the proof is complete, no gap found; the same for the two texts of Vázquez Velasco). Not opened: Ambrosio–Fusco–Pallara, Coifman–McIntosh–Meyer, Federer, John–Nirenberg, Léger, Mattila (paper and book), Melnikov, Melnikov–Verdera, Preiss, Tolsa 2000, Volberg.

## Earlier paper `paper/cauchy-pv-zero-density`

It leaves the general complex case open in Section 1.4 (first sentence) and Section 11.2. This is now answered, and its Theorem 5 is contained in Theorem 1 here. Nothing was changed there; one sentence with a reference would be enough (for the coordinator to decide). *(Done on 22 December 2026, 19:35 PT: dated notes in the paper.)*
