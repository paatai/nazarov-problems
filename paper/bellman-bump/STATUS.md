## Version 1.1 (01:31 PT, 22 December 2026): the one-sided (separated) bump conjecture is proved; the paper stays FINAL

The introduction called the one-sided (separated) bump conjecture open in the refereed literature and Zhou's proof unchecked. Changed: the last sentences of Section 1.1, with the wording and the references of the sheets N020 and N021 (Y. Zhou; M. Pavlov; the independent proof on the sheet N020); entry [Zho] updated, entries [N020] and [Pav] added. The theorems of the paper concern the Bellman function (27); they do not depend on the status of the conjecture.
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
Acknowledgments: standard acknowledgment sentence (01:35 PT; the only difference from the first form of version 1.1, `main.tex` md5 `10faf478a3f6e4cd0f28fee89a8e3e57`, `main.pdf` md5 `8516e383c09c62cbd3a12e6b3be1b5f7`).
13 pages. `main.tex` md5 `743e804a63ddb604a182d537a571eb91`, `main.pdf` md5 `7efe0844b29d7e018706783a04fcdd72`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `44bb4d99dbfbfed8c1022edb41cc20a2`, `main.pdf` md5 `0acd347e63447ee3c46cab827e9f5d75`; its record follows.

# Status — paper/bellman-bump

- Target: bellman-bump (P087-Q3; problem N022). The question of F. Nazarov, A. Reznikov and A. Volberg in *Bellman approach to
  the one-sided bumping for weighted estimates of Calderón–Zygmund operators*, arXiv:1306.2653 (fourth version, 18 January 2014),
  §9 "Why function ε was so needed?", pp. 14–15: the properties (27) and Remark 5. It is quoted verbatim in §1.2 of the paper from
  `data/src/P087/main.tex`, lines 1051–1078, with `\eqref{intep}`, `\eqref{hypoB}`, `\eqref{glav}` and `\ref{mainineq}` rendered as
  (9), (27), (8) and Theorem 6.1, as in the compiled arXiv PDF (`data/pdf/P087_arxiv.txt`, lines 795–819, page break 14/15).
  **Answer: no such function exists** (Theorem 1.1), for all δ, P, c > 0 and 0 ≤ δ₁ < 2c, in the weakest reading of (27); this
  covers the range δ₁ < c used in the authors' argument. The paper says in the abstract, §1.4 and §8 that it says nothing about the
  one-sided bump conjecture itself. Status of the conjecture in version 1 (per the literature section of `AUDIT.md`; outdated, see the entry on version 1.1 above): open in the refereed
  literature (Lerner, PAMS 2022, quoted); an unrefereed 2026 preprint (Zhou, arXiv:2610.35949) claims a proof in L². It is cited
  neutrally ("we have not checked it, and nothing in this paper depends on it").
- Paper: `main.tex` / `main.pdf`, **13 pp.**, "Nonexistence of a Bellman function for one-sided bumps", author line
  "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`); PDF Author "Curated by Paata Ivanisvili", Creator and Producer empty
  (checked with `pdfinfo`). Three pdflatex passes, with no warnings, no undefined references and no over- or underfull boxes;
  auxiliary files removed. The only mention of companies or software agents is the required last line before the bibliography.
  Current version (after the revision): main.tex md5 44bb4d99…, main.pdf md5 0acd347e… (audited version: f25ab31f…, f44b7dcb…).
- Written from `targets/bellman-bump/` (`NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`).
  Fix A1 (interior configuration for smooth B), Fix C1 (B₁ of NRTV with N/(A+1)) and Fix D1 (case F_s = 0) are applied.
- Code: `code/check_cycles.py` (Python Fractions; sympy only for two symbolic identities), output `code/check_cycles.txt`
  (66361 exact checks, "all exact checks passed", about 70 s). It checks every identity between points, every membership of a point or
  segment in Ω°, the gain region, and the increments of the cycles of Theorems 1.1–1.3 for a range of parameters, the configuration of
  Proposition 3.1, Lemma 2.4 on random segments, identity (7.1) and the limit of ρ(d, λ_d).

## Contents and status of the results
Numbering as in the compiled paper. Theorem A, Theorem B, Propositions C, D, E and Lemma 1.1 are the names in `AUDIT.md`.

| Item | Statement | Status |
|---|---|---|
| Def. 2.1, Lemma 2.2 | the weak reading (W) of (27)_K: classes 𝒲_K, 𝒲_K^b on the interior Ω° ((a), (b), (c_K), (d) in integrated form, (e) concavity on closed segments in Ω°), closed classes on Ω̂; (i) smooth (27)_K at every point of Ω° ⟹ 𝒲_K; (ii) restriction from Ω̂ to Ω°; (iii) B(z + t(y − z)) ≥ tB(y) along half-open segments in Ω° | VERIFIED (the interpretation (W) and Lemma 1.1: smooth (27) ⟹ (W)). The classes are defined on Ω° itself, so the boundary segment behind Fix A1 cannot occur |
| Thm. 1.1 | 𝒲₁(δ, P, c, δ₁) = ∅ for 0 ≤ δ₁ < 2c, without (b); in particular no B ∈ C²(Ω°) with (27) in Ω°, and (Lemma 2.2(ii)) no B on Ω̂ in the weak sense | VERIFIED (Theorem A with Fix A1: covers every B ∈ C²(int Ω̂)). The proof in the paper is the cycle of the blind reconstruction (T1), written with θ < 1 so that all points and the half-open segment (Z_w, Y_w] lie in Ω°; it replaces the constructor's dyadic chain and the interior chain of Fix A1. Exact checks in `code/` |
| Thm. 1.3 | 𝒲_K^b = ∅ for K ≥ 1 and 0 ≤ δ₁ < 3Kc/(K+½)²; uses (b) once | VERIFIED (Theorem B). Same points and recursion as constructor_A §5, written for g = B/u with θ < 1 so that every point is interior; Lemma 5.1 (memberships) and the choice 2^d > max{t, 1/t} were written for the paper. Exact checks in `code/` |
| Thm. 1.2 | 𝒲_K = ∅ for K > 0 and 0 ≤ δ₁ < 4c/K, without (b) | **beyond the verified list, needs checks by the paper audits** (Theorem S of the blind reconstruction; blind only, never hostile-checked). Full proof in §4; exact checks in `code/` |
| Cor. 1.4 | 0 < K ≤ 4, 0 ≤ δ₁ < c: 𝒲_K = ∅ | **beyond the verified list, needs checks by the paper audits** (follows from Thm. 1.2). From Thms. 1.1 and 1.3 alone it holds for K ≤ 1 + √3/2 (with (b) when K > 1); the paper says so in §1.3 |
| Remark 2.3, Lemma 2.4 | Ω̂ is not convex (explicit points); uv ≤ max{p₁p₂, q₁q₂, 2m₁m₂} on a segment | **beyond the verified list, needs checks by the paper audits** (elementary; written for the paper) |
| Lemma 2.5, (2.5) | integrated form of the authors' inequality (B'_A + uv B'_L) ≥ (c − δ₁)uL at Bellman points | **beyond the verified list, needs checks by the paper audits** (written for the paper) |
| Prop. 3.1, Remark 3.2 | dyadic example: joint A₂, charged Bellman points on L = uv, unbounded sum in (2.3), unbounded bump constant; it gives \ocW₁ = ∅ for δ₁ < c | **beyond the verified list, needs checks by the paper audits** (constructor_A §3, claim A3, not in the verdict). Exact checks in `code/` |
| Remarks 3.3, 4.1, 5.2 | relations between the cycles; K = 1 values | remarks, no new claims beyond the theorems |
| Prop. 6.1, Remark 6.2 | the argument of NRV, Theorems 6.1–6.2, works with B in \ocWb_K for every K > 0, with NRTV's B₁ (Fix C1); the normalizations (rescaling v, NRV Lemma 6.4, the map B(u, v/t, L/t, A)) | **beyond the verified list, needs checks by the paper audits** (Proposition C, hostile only). The proof is rewritten: derivative-free gain estimate for B₁ and convexity of the perspective T without derivatives |
| Prop. 7.1, Remark 7.2 | a nonempty class contains a function uF(uv, L, A); Hessian criterion for such functions, with the case F_s = 0 (Fix D1); F = A shows that case (2) cannot be dropped | **beyond the verified list, needs checks by the paper audits** (Proposition D, hostile only). Identity (7.1) checked symbolically in `code/` |
| Prop. 7.3 | no function Cu − h(L, A)/v (the form of NRV's B₂) satisfies (a), (c_K), (e), for any K > 0 | **beyond the verified list, needs checks by the paper audits** (Proposition E; hostile VALID, not blind-checked). The proof (bootstrap h(L,1) ≥ jcL²/K) was rewritten for the paper |
| §8, Questions 8.1–8.3 | open: K > 4 with 4c/K ≤ δ₁ < c; the range δ₁ ≥ 4c/K (δ₁ ≥ 4c for K = 1); NRV Theorem 9.1 without hypothesis (31) | open; the paper settles none of them |

If the paper audits reject Theorem 1.2, these statements depend on it and must be cut back: the abstract, §1.3 (Cor. 1.4 would hold
only for K ≤ 1 + √3/2), §1.4, Remark 6.2 (last sentence) and Questions 8.1–8.2. The open ranges would then be δ₁ ≥ 2c for K = 1,
and 3Kc/(K+½)² ≤ δ₁ < c for K > 1 + √3/2, as in `AUDIT.md`.

Novelty: the paper says "the results are new as far as we can tell" (§1.6), following `AUDIT.md` (NRV was never published beyond
arXiv; none of its citing works treats (27)).

## References
Ten items. DOIs, volumes, issues and pages were checked on Crossref for [CRV], [La], [LS], [Le13], [Ler22], [NRTV], [RS] and [TV]
([LS] has no page range on Crossref and none is given). Sources read (kept in `/tmp`, not in the repository): NRTV arXiv source
(the B₁ with T(M+1, N), §§ on Ψ and on the normalization ∫ ds/(sΨ) = 1); Lerner's arXiv source of [Ler22] (the sentence "This
conjecture is still open." in the subsection "On the separated bump conjecture"); Zhou's arXiv abstract page (title, year,
claim). [NRV] is cited from `data/src/P087/main.tex` and `data/pdf/P087_arxiv.txt` (fourth arXiv version), including Theorems 3.1,
5.1, 5.2, 6.1, 6.2, Lemmas 2.1 and 6.4, (8), (9), (27), (31), §7 (the formula for B₂) and §8 (the formula for B₁). Neither the full
text of [LS], [RS], [TV], [La] nor that of Zhou's preprint was read; they are cited only for what their titles and abstracts state.

## Status
**FINAL** (passed two independent paper audits; both re-reviews PASS on main.tex md5 44bb4d99…, main.pdf md5 0acd347e…; `REVISIONS.md`).

## Audits
- 2026-12-06 22:13 PT: paper audit 1 (bc-b85dd173…) and paper audit 2 (bc-6ecec683…) launched (time box ~2.5 h). Theorem 1.2 / Corollary 1.4 (blind-derived, never
  hostile-checked) get a hostile line-by-line check from audit 1 (and a second reading from audit 2); audit 2 re-derives Proposition 3.1, Proposition 6.1 and
  Propositions 7.1, 7.3 before reading the proofs; audit 1 also checks Remark 2.3 and Lemmas 2.4, 2.5.
- 2026-12-06 22:55 PT: paper audit 1 finished (`AUDIT_paper_1.md`): **PASS WITH MINOR REVISIONS**. Hostile check of Theorem 1.2 and Corollary 1.4: **VALID, no fixes**
  (B evaluated only in Ω°; every use of (a), (c_K), (d), (e) legitimate; the final constant check is the exact identity τ²(20−τ)/64 ≥ 0; its own exact check of
  the chain on 20 parameter sets down to τ = 1/2000 below 4/K; `check_cycles.py` reproduced). Theorems 1.1, 1.3, Lemma 2.2, Remark 2.3, Lemmas 2.4–2.5, (2.5) and
  the quotation correct; build clean, PDF current. Required (wording only): R1 (l. 113), R2 (l. 587) for K > 4, 'δ₁ ≥ 4c/K not useful' is false — use
  δ₁ ≥ max{c, 4c/K}; R3 (l. 57) '[NRV] proves it' → 'the unrefereed preprint [NRV] gives a proof'. Paper audit 2 pending.
- 2026-12-06 23:02 PT: paper audit 2 finished (`AUDIT_paper_2.md`): **PASS WITH MINOR REVISIONS** — Theorems 1.1, 1.3 valid (46,615 exact checks); beyond the list all
  VALID (Theorem 1.2 / Cor. 1.4 no problem found; Prop. 3.1; Remark 3.2 except one clause; Prop. 6.1 / Remark 6.2; Props. 7.1, 7.3); build, metadata,
  references fine; script reproduces byte for byte. Required: R1 (l. 271) Remark 3.2(2): delete 'the condition (b) is not used', 'three respects' → 'two respects'.
- 2026-12-06 23:02 PT: revisions applied by the coordinator (`REVISIONS.md`): audit 1 R1–R3 and audit 2 R1, verbatim; main.tex md5 44bb4d99…, main.pdf md5 0acd347e…,
  13 pp., clean 3-pass build; status: revisions applied, awaiting confirmation by both auditors.
- 2026-12-06 23:05 PT: paper audit 1 re-review (round 1, md5 44bb4d99…): **PASS** — exactly four lines changed (57, 113, 271, 587), each verbatim and correct (audit 2's l. 271 fix confirmed); clean rebuild, PDF current, metadata and acknowledgment unchanged. Paper audit 2 re-review pending.
- 2026-12-06 23:06 PT: paper audit 2 re-review (round 1, md5 44bb4d99…): **PASS** — exactly four lines changed (57, 113, 271, 587), each verbatim and correct; clean rebuild bit-identical to the committed PDF; metadata unchanged. Status: **FINAL** (passed two independent paper audits).
