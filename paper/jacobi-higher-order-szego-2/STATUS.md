Curated by Paata Ivanisvili

# STATUS: `paper/jacobi-higher-order-szego-2/` (problem N149, second paper)

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**Version 2.1 (21:44 PT, 29 December 2026): an exact condition for every weight is known; the paper stays FINAL.** A note at the end of Section 1.7: exact conditions for all weights of this paper and for all Jacobi matrices of the class are known now, less explicit than Theorems 1 and 2 here, in `paper/szego-all-weights` (draft, paper audits pending; problem N149, `targets/szego-all-weights/AUDIT.md`: hostile audit and two blind reconstructions passed). New references [III] and [IV]; the paper has now 27 pages. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `9f34a2e945e881d64f91abd3e53991a2`, `main.pdf` md5 `13d7a892fb2b31ec46f795cbfa7edcd2`, 27 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes.
The text before: `main.tex` md5 `6154e1c9de505107c4d39512005e54c4`, `main.pdf` md5 `db3612bdde85b55e5aed7240ec6b2450`.

**Version 2**, 22 December 2026, 13:54 PT. **Title.** A Jacobi counterpart of Simon's higher-order Szegő conjecture, II: zeros of higher multiplicity. 26 pages, 22 references, `amsart`. New in version 2: Section 8 (Theorems 5, 6, Proposition 8.1, Corollary 8.2). Version 1 (12:35 PT, subtitle "zeros of multiplicity at most four", 21 pages) is kept as `main_v1.tex`, `main_v1.pdf`. All changes: `REVISIONS.md`.

**Paper audits.** All four: ACCEPT WITH FIXES, 0 fatal, 0 major; every statement correct, every proof complete.

| Audit | Object | Minor | md5 of the report | md5 of the diff |
|---|---|---|---|---|
| `AUDIT_paper_1.md` | draft 1, whole paper | 11 | 04965c7d2720507e1b49185244e29a62 | ed4d2329de0985ba4d29f60219b1094e |
| `AUDIT_paper_2.md` | draft 1, whole paper | 6 | 6fe83c0368a0e925205434382845ac4c | 30bc9f46fcf2bae40c215b9d4d6955ef |
| `AUDIT_paper_v2_1.md` | new Section 8 | 4 | 8f9cfd5af81c11759311afd79212a3d3 | 2e3b70ba2296c2f06b097f54c6481c12 (`code_audit1/fixes_section_EF.diff`) |
| `AUDIT_paper_v2_2.md` | new Section 8 | 6 | 524a86067976bcb46a56560a1a5cf619 | 8e8c0c57fbc1e76abc0ed68bcf27aaaa (`code_audit_v2_2/fixes.diff`) |

**Deviations from the audits:** none in substance. Where two audits treat the same sentence, the text of audit 1 was taken. The title was changed, although audit 1 of version 2 says that it may stay. Read by the merger only (the author of audits 2 and v2_2): the items listed at the end of each version in `REVISIONS.md` (wording in the introduction, short remarks).

| File | md5 |
|---|---|
| `main.tex` | 9f34a2e945e881d64f91abd3e53991a2 (version 2: 6154e1c9de505107c4d39512005e54c4) |
| `main.pdf` (changes with every build) | 13d7a892fb2b31ec46f795cbfa7edcd2 (version 2: db3612bdde85b55e5aed7240ec6b2450) |
| `main_v1.tex`, `main_v1.pdf` | 4f87533b2cee0a04e7f8fdab91e70766, 36dc9904a52c93023481d59100510d29 |

**Why a second paper.** The first paper (`paper/jacobi-higher-order-szego/`, now version 1.1, `main.tex` md5 5ad688826e5865fda66e0f1215e7e064) does not contain these results, and they need about 20 pages of proofs. The second paper is self-contained; from the first one it uses only statements for comparison (Theorems 1–6, Proposition 7.2), never in a proof.

## 1. Sources (md5 when the paper was written)

| File | md5 |
|---|---|
| `problems/N149-…/problem.tex` (Theorems 12–14) | 63edd4ae309f3aa46b79b5b903e78c14 |
| `targets/jacobi-higher-order-general/AUDIT.md` | 82db319595f11b673c70e302799e42fc |
| … `constructor_A.md` (blocks) | 4eb81a07e93db71306460049afa6683d |
| … `constructor_A2.md` (circle, line) | ba4abe9c352d95628b6307d2c11dd05f |
| … `audit_hostile_A.md`, `audit_hostile_A2.md` | 0752f58545e1344ab57109e41efa9ea4, b387db0c29e2824d3166b6814d5a0f08 |
| … `blind_reconstruction_A.md`, `blind_reconstruction_A2.md` | f3b383afb90ad3481d49ebd3b5437c86, 2e26dcea48d19457d7b74e595d439a8a |
| Section 8: … `constructor_A3.md` | 60e45af2cbadf2c4ef18ddf4d73855e0 |
| … `audit_hostile_A3.md`, `blind_reconstruction_A3.md` | 6a9d6508e22045e662d284e5671014b2, 1ffcfc8a50b1a4ebaccf0019586fc8dd |
| draft of Section 8 that both auditors read | a392423da04b85d873624dc034c05b90 |

**`targets/jacobi-higher-order-criterion/` was not used.** At 11:40 PT the folder holds only a statements file for a blind reader (`blind_statements_A.md`, md5 2c7b4cca9a83a11259ab19d02db1fea8: a zero of multiplicity 4 at the edge 2) and test programs. There is no proof, no audit and no blind report, and nothing of it is on the sheet. The exact criterion for block matrices, which the order mentions together with this folder, is in `targets/jacobi-higher-order-general/constructor_A.md`.

## 2. Statements and their origin

| Paper | Sheet | Both checks cover it in |
|---|---|---|
| Theorem 1 (circle, multiplicities ≤ 2, complex coefficients; decomposition and explicit form) | Theorem 12 and the sentence after it | Theorem C in A2: hostile audit A2, blind A2 (explicit form: blind A2, Section 6, remark; one-line proof in the paper) |
| Theorem 2 (all J; A(±2) ≠ 0; multiplicities ≤ 4; decomposition and local form) | Theorem 13 | Theorems D, D′ in A2: hostile audit A2, blind A2 |
| Corollary 1.1 (one zero 2c of multiplicity 4) | Theorem 13, "One zero" | Corollary 2 in A2, both checks |
| Corollary 1.2 (spectrum [−2,2]) | text after (3) on the sheet | Corollary 1 in A2, both checks |
| Theorem 3 (block Jacobi matrices) | Theorem 14(a) | Theorem A in A, both checks |
| Theorem 4 (second form of the condition) | Theorem 14(b) | Theorem B in A, both checks |
| Remark 1.3 (comparison of weights) | text after Theorem 14 | Corollary in A, both checks |
| Theorem 5 (circle, α ∈ ℓ⁶, all multiplicities) | Theorem 15(a) | Theorem E in A3: hostile audit A3, blind A3 |
| Proposition 8.1 (ℓ⁶ is sharp) | Theorem 15(a), last sentence | hostile audit A3, blind A3; direct proof of the writer in the paper |
| Theorem 6 (line, dj ∈ ℓ⁶, all multiplicities) | Theorem 15(b), there with a stronger condition on R | Theorem F in A3: hostile audit A3, blind A3; the weaker condition (8.1): both audits of version 2 |
| Corollary 8.2 (A = x⁶), remark after Theorem 6 | – | both audits of version 2 |
| Proposition 9.4 (asymptotic form of F) | – | blind A, Theorem A′ (with proof there); complete proof in the paper |
| Example after Corollary 1.1 | not on the sheet | writer's; five lines, proved in the text from Theorem 2 and (7.1) |

Beyond the sheet: Proposition 9.4, the example after Corollary 1.1, the weaker condition on R in Theorem 6, Corollary 8.2. All of them are proved in the paper and checked by two paper audits.

## 3. Which proof was taken, and what is new in the presentation

- Section 2: local terms, truncation, quartic symbol (Lemma 2.2, by residues) as in blind A2.
- **Section 3, Lemma 3.1: proof of the writer.** Both sources use long test sequences or blocks. The paper uses periodic sequences: the mean of the local terms is (2/P)∫W log r dm with the spectral radius r of the period matrix (formula (3.1)); rational angles first, then arbitrary angles by points of finite order in the closed group defined by all relations of length ≤ 6.
- Section 4: as blind A2, Sections 5 and 6, with the sharper constant of constructor A2 in Lemma 3.1.
- **Section 5, Lemmas 5.1(a) and 5.3: proofs of the writer.** H_A ≥ 0 and H_A(Γ(α)) = ½H(α) are deduced from the half-line sum rule of NPVY (their formula (10)) and the Geronimus relations. So no sum rule for two-sided matrices is needed (the sources quote one).
- Section 6: splitting x = Γ(α)+r of constructor A2 (r near the frequencies 0 and π only), written with the forms of blind A2. Lemma 6.2 has the factor δ^{1/3} instead of δ; this is enough.
- Section 7: "(ii) ⇒ (i)" by the lemma on ℓ² errors (Lemma 5.2), as blind A2.
- Section 8: Theorems E and F of constructor A3, written anew in the notation of the paper; interpolation inequality as in blind A3; Proposition 8.1 by varying a third wave (as blind A3), for the critical points ±π/4.
- Section 9: as blind A, Sections 2–5. Section 10: truncation on ℤ (Lemma 5.1(b)) instead of on the half-line; the gauge is part of the statement, so the formulas with L, R, V, N of the sources are not needed.
- Fixes F1 (credits: Golinskii–Zlatoš, Du, Yan, Piao) and the credits to Damanik–Killip–Simon and Missaoui are in Section 1.5. F2 is contained in the wording before Lemma 6.2.

## 4. Checks

| Part of the paper | Checks |
|---|---|
| Theorems 1–4, Corollaries 1.1, 1.2, Remark 1.3 | hostile audit and blind reconstruction of the target; both paper audits |
| Lemmas 3.1, 5.1(a), 5.3 (proofs of the writer), Lemma 6.2 with the factor δ^{1/3}, truncation on ℤ in Section 10 | both paper audits, line by line |
| Section 8 (Theorems 5, 6) | hostile audit and blind reconstruction of the target; both audits of version 2, line by line |
| Section 8: condition (8.1), remark after Theorem 6, Corollary 8.2, direct proof of Proposition 8.1 | both audits of version 2, line by line |
| Proposition 9.4 | blind reconstruction A (Theorem A′); both paper audits |
| Example after Corollary 1.1; example after Theorem 1 (audit 2) | first: both paper audits; second: only audit 2, one-line computation |

Numerical checks by both auditors, with separate programs: `code_audit1/`, `code_audit2/`; for Section 8 `code_audit1/check_section8.py`, `code_audit_v2_2/`.

## 5. Checks by the writer (version 1; numbers of version 1)

All formulas were derived again by hand. Numerical tests (evidence only, not part of the paper, programs in /tmp): formula (3.1) (9 digits); Lemma 2.2 against the quartic coefficient of the local terms (5 digits); Lemma 3.1 for three resonant points of type 2 and one of type 1 (the two sides approach equality as t → 0); Lemma 5.3 for A = (x−0.7)⁴(x+0.4)² (13 digits); the constants in Corollary 1.1 for c = 0.55, −0.3, 0 (H_A of wave packets of amplitude ε is of order ε⁵ with them, and of order ε³ if one constant is changed by 20 per cent); vanishing of the projections of degree 2 and 3 in Lemma 6.2, also for ω_1+2ω_2 = π; Lemma 8.1, Proposition 8.4 and (9.2) for random blocks, m = 1, 2, 3.

Bibliographic data: new entries (Damanik–Killip–Simon, Gamboa–Nagel–Rouault 2019, Missaoui, Rouault) checked with Crossref and arXiv; theorem numbers of Simon–Zlatoš, Golinskii–Zlatoš, Lukic, Du, Breuer–Simon–Zeitouni, Damanik–Killip–Simon and NPVY checked in the texts. The other entries are those of the first paper. arXiv:2601.12332 is marked as withdrawn on arXiv.

## 6. Open (Section 1.7 of the paper)

(1) A zero of A of multiplicity at least 6 in (−2,2); if A(±2) ≠ 0, only for dj ∉ ℓ⁶. (2) A(2)A(−2) = 0 and some zero of A in [−2,2] of multiplicity at least 4 (zeros at ±2 of multiplicity at least 4; multiplicity 4 in (−2,2) together with a double zero at 2 or −2). On the circle: the right condition for multiplicities at least 3 and α ∉ ℓ⁶.

## 7. The first paper

It has had a dated note since its version 1.1 (22 December 2026, 12:44 PT). The places of this paper to which the note refers (Theorem 2, Corollary 1.1, Section 1.7) have the same numbers in version 2. The case dj ∈ ℓ⁶, for which the note refers to Section 1.7, is now Theorem 6.
