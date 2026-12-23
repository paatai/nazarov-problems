Curated by Paata Ivanisvili

# STATUS — paper/saw-maximal-paths-all-dimensions

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Title:** *The number of maximal self-avoiding paths in every dimension*. **Pages:** 30, 24 references, `amsart`. **Final version:** 22 December 2026, 16:14 PT (draft: 15:45 PT; changes: `REVISIONS.md`).
- **Changed after the final version (16:23 PT, no theorem or proof touched):** one sentence in Section 1.3 on essential enhancements, and the new reference [Tom] (a preprint that announces the general theorem; abstract read, proof not checked, not used in the paper); `main.tex` md5 0ab590c70c28bc291242ee5c3b83c109.
- **Third paper audit (`AUDIT_paper_3.md`, 22 December 2026): ACCEPT, no fix required.** Reason: the author of `audit1.md` had written the source of Sections 2.3, 3, 5 and 11, so these sections had only one independent paper audit. The third auditor wrote no part of this paper or of its sources; he derived every step of these sections again, checked Sections 2.1, 2.2 and 4 line by line, and read Sections 6–10 line by line once; he found no error. His two optional wording points (one symbol in the proof of Lemma 2.2, two words in Step 2 of Section 11) are applied: 18:12 PT, 30 pages, clean build; `main.tex` md5 1539c450ba84e897f1fb95ab0a644017, `main.pdf` md5 8fe3df9c3c228d9c0f789203e057c8e4 (the table "Files" below lists the version of 16:23 PT).
- **Problem:** N210 (the non-directed case of the theorem of Duminil-Copin, Kesten, Nazarov, Peres and Sidoravicius, 2020). **Solved completely:** Theorem 1.1 holds for every d ≥ 2 and every law with finite support, by this paper together with the companion paper. The introduction says so and names the paper that proves each case.
- **Companion paper:** `paper/saw-maximal-paths-plane` (cited as [I], final version of 15:10 PT). Used from it: Theorem 1.1 (d = 2, all laws) and Theorem 1.2 (all d, P(max) < p_c). Everything else is proved here or is a named theorem.

## Theorems

| Statement | Content |
|---|---|
| Theorem 1.1 | d ≥ 2, every law with finite support: P(N_n ≤ 2^{δn}) ≤ e^{−δn} for all large n |
| Corollary 1.2 | site percolation, every d ≥ 2 and p: P(1 ≤ number of open paths with n sites from 0 ≤ 2^{δn}) ≤ e^{−δn} |
| Theorem 2.1 | the one-box property has probability close to 1: d ≥ 3 and p_c ≤ p < 1, or d = 2 and p = p_c |
| Theorem 4.1 | for p ≤ p_c + κ open paths without good edges are exponentially unlikely, every d ≥ 2 |

## Paper audits

Both audited `main.tex`, md5 2afef38f39a6989bc49d7f5c14811037 (draft of 15:45 PT).

| Audit | Verdict | FATAL / MAJOR / MINOR | md5 of the report | md5 of its `fixes.diff` |
|---|---|---|---|---|
| `audit1.md` (final 16:12 PT) | ACCEPT WITH FIXES | 0 / 0 / 13 | b3178cf3acf1efa261bf1c5f005fc184 | 97b2c6a999483f3b59f4d4d60924cef3 |
| `audit2.md` (final 16:04 PT) | ACCEPT WITH FIXES | 0 / 0 / 8 | 163dd8999ec5c44d9e9bcd99ba69f6d1 | 080424f4c2066b1f772e79e3e932f1de |

All 21 fixes are applied. Three points were found by both audits; there one of the two texts was taken (C1 for F1, F4 for C2, F12 for C3).

**Deviations from the audits**
- F3 (audit 1): the content is applied, the reason is worded differently. The old reason said that the law of the set U may depend on the position of w. In fact W is always a cube with n^d blocks, and the law of the states of the blocks is invariant under translations of the lattice of the blocks; so the probability that w is L-regular is the same for all m-boxes.
- O1 and O2 (audit 1, optional clarifications in the proofs of Lemmas 6.11 and 8.1) are not applied.
- Added at the merge: three sentences in Section 1.1 that say which case is proved in which paper; two sentences that the fixes had made unclear (Section 6.2 and the proof of Lemma 10.2) are worded again.

The author of audit 2 made the merge and read the whole merged text once more. He is also the author of `targets/saw-maximal-paths-4/audit_hostile_A3b.md`. The author of audit 1 wrote `constructor_A2.md`, the source of Sections 2.3, 3, 5 and 11.

## State of the checks of the sources (final)

| Part of the paper | Source | First check | Second check |
|---|---|---|---|
| Sections 2.3, 3, 5, 11 (surgery, flat face, assembly) | `saw-maximal-paths-4/constructor_A2.md`; the one-box property in the form (Pl*) of `saw-maximal-paths-2/AUDIT.md` | VALID | VALID; the assembly with (Pl*): two hostile audits and `audit_hostile_A3.md`, `audit_hostile_A3b.md` |
| Section 4 (near p_c) | `saw-maximal-paths-5/constructor_A.md` | hostile audit (15:18 PT): all VALID | blind reconstruction (final 15:40 PT): all VALID, own proof. VERIFIED, 16:10 PT (`targets/saw-maximal-paths-5/AUDIT.md`) |
| Sections 6–10 (above p_c) | `saw-maximal-paths-4/constructor_A3.md` (frozen 15:14 PT) | two hostile audits (15:20 and 15:35 PT): all VALID, no fix required; also a first reader | two blind reconstructions (final 15:59 and 16:00 PT). VERIFIED, 16:10 PT (`targets/saw-maximal-paths-4/AUDIT.md`, Part A3) |
| p < p_c and d = 2 | paper [I] | final | final |

## Map of the statements

"New form" = statement or proof differs from the source. Both paper audits checked these places line by line: complete and correct.

| Item | Source | Remark |
|---|---|---|
| Lemma 2.2 (few closed sites) | A3, Lemma A; part 4, Section 2 | **new form:** one proof for all p ≥ p_c; a small increase of p gives the exponential bound directly, no concentration inequality |
| Lemma 2.3 | A2, Lemma 3.1; A3, Lemma B | |
| Lemma 3.1 | saw-5, Section 1 | two explicit passages for all three rooms |
| Lemmas 3.2, 3.3 | A2, Lemmas 4.1, 4.2 | |
| Theorem 4.1, Lemmas 4.2–4.4 | saw-5, Sections 2, 3 | |
| Lemma 5.1 | A2, Lemma 5.1 | |
| Lemma 5.2 | A2, Lemma 5.2 | **new form:** the room of Section 3 (20 sites) instead of 18 sites |
| Lemma 5.3 | A3, Lemma G | |
| Lemma 6.1 (local uniqueness) | A3, Lemma L; [I, Lemma 11.1] | text of [I] |
| Lemmas 6.2, 6.3 (good blocks) | A3, 4.1 | **new form:** only Theorem A of Grimmett and Marstrand is used |
| Lemmas 6.4–6.6 | A3, (4.1)–(4.3), Lemma 2 (a), (b) | |
| Lemmas 6.7–6.10 | A3, Lemmas 1, 2, (4.4) | **new form:** all events are stated for one cube and depend only on the sites in it; "trace" |
| Lemmas 6.11, 6.12 | A3, Lemmas 3, 4 | |
| Lemmas 7.1–7.3 | A3, Lemmas 5–7 | |
| Lemmas 8.1, 8.2 | A3, Lemmas 8, 9 | |
| Lemmas 9.1, 9.2 | A3, Lemma 10, 7.2 | **new form** of the hypotheses ("balanced", "dense") |
| Section 10 | A3, 7.3, 7.4, Lemmas H, I | **new form**, see below |
| Proposition 11.1 | A3, proof of Theorem 2 | |

## Deviations from the sources

1. **Section 10.** The notion "regular next to ξ" of A3 is not needed. A position v is regular if the cube w_v has certain properties, all of which depend only on the sites in w_v. The chain begins at the cube w_0, which lies outside of the pattern; so its regularity is independent of the pattern. The flow through the plate next to the pattern is one of these properties, (R3).
2. The local lemma of Lovász replaces the domination by product measures.
3. Sections 6–10 are for d ≥ 3 only. For d = 2 the paper cites [I]; Remark (3) says which two places would have to be changed.
4. Theorem 4.1 is needed only for p = p_c, because Sections 5–10 cover all p > p_c. It is stated for p ≤ p_c + κ, as in the source.

## Points that a referee should check first (both audits did)

1. Lemma 8.1, Steps 2–6: the two kinds of crossings, the pieces that cross the plate, the count (8.4); Lemma 8.2.
2. Section 10.4, Steps 1–5, and Lemma 10.3 (new form).
3. Section 6.4, 6.5: (6.7), Lemmas 6.8–6.10 (new form).
4. Lemma 9.1: the order of the limits.
5. Lemma 7.2: the exchange through the reservoir.
6. Lemma 4.2, Steps 3 and 5.
7. Lemma 2.2 (new short proof).

If a check demands a change: Sections 4 and 6–10 are independent of each other. Without Sections 6–10 Theorem 1.1 would hold for P(max) ≤ p_c + κ(d) and, with `constructor_A2.md`, for P(max) close to 1.

## Tests (evidence only, not mentioned in the paper)

`code/local_check.py` (written from the text of the paper), output `local_check.txt`: number of longest passages of the three rooms (6, 4, 6); Lemma 5.2 for d = 2, 3, 4; Lemmas 4.3 and 4.4 for all pairs of contacts of three boxes in d = 2 and for random pairs in d = 3, 4. No failure. The tests of the sources for Sections 6–9 are in `targets/saw-maximal-paths-4/code_audit_A3/` and `code_audit_A3b/`.

## Citations

Compared with the source or with a second source: [GM, Theorem A] (text), [Ti, Lemma 2] (text), [BL, Theorem 3], [AFP, Proposition 3.38 and Theorem 3.59], [BBR] and [Ha] (abstract, Theorem 1.1), [DKNPS] (text). [Pe, Lemma 3.4] was opened only by the author of `audit_hostile_A3.md`; the paper does not depend on it. Opened by the paper audits in addition: [EL], pp. 616–617; [Pe, Lemma 3.4]; [Ti, Lemma 2]; [Ce]; [BL, Theorem 3] is quoted word for word in two later papers. Not opened: [AB], [Me], [AV], [BK85], [ES] (named theorems, standard).

## Files

| File | md5 |
|---|---|
| `main.tex` | 0ab590c70c28bc291242ee5c3b83c109 |
| `main.pdf` | 966182d75a87d9075348264b1ae3da9a |
| `REVISIONS.md` | list of all changes since the draft |
| `code/local_check.py` | 7743927ec9623a744545fcd17f6cff6a |
| `targets/saw-maximal-paths-4/constructor_A2.md` | 715ce314a25120b5c0987390402833e8 |
| `targets/saw-maximal-paths-4/constructor_A3.md` | 4c52391051dd5d65213fe21b9e245a00 |
| `targets/saw-maximal-paths-4/audit_hostile_A3.md`, `audit_hostile_A3b.md`, `reader_A3.md` | fa8c4740704a4e87f1a0d8b6d7d4f865, f01669a1a51742298b4f203aa4ed4702, 77135e5e82a2fb90d5ab6a132d6ad917 |
| `targets/saw-maximal-paths-5/constructor_A.md` | 2d772d50e5c75bb44c006a1423897fdb |
| `targets/saw-maximal-paths-5/audit_hostile_A.md`, `blind_reconstruction_A.md` | 2bd847ec9cb9c7846a801995e2d6efb3, 8924fa994b0c24436c23c130aec5da83 |
| `targets/saw-maximal-paths-2/constructor_A_part4.md`, `constructor_A_part5.md`, `AUDIT.md` | 17777dbda2e5e15d6be280b265a5b542, b6df467f3baf2aca59ebb23735cdac9c, 57631983ef13420d5b33c9c1d921f85e |
| `paper/saw-maximal-paths-plane/main.tex` | d475afc023d91ff6691195e13e8b6632 |

Build: three runs of `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed.

## Companion paper

`paper/saw-maximal-paths-plane` was adapted at 16:20 PT: its Sections 1.2 and 1.6 now say that the cases d ≥ 3, P(max) ≥ p_c are settled in this paper.
