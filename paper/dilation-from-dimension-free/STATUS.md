Curated by Paata Ivanisvili

# STATUS: "From the dimension-free dilation inequality to the sharp one: an obstruction and a sufficient property", version 1.1

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)

**Later result (30 December 2026, 07:01 PT; the paper stays FINAL and is not changed).** The sharp inequality follows from the dimension-free one for all convex bodies in all dimensions, already from the one for discs in the plane (`paper/dilation-averages`, version 1.0, final; `targets/dilation-averages/AUDIT.md`). In this derivation the dimension-free inequality only returns averages of the definition of A_δ, and it can be left out; the exponent 1/n comes from the known proof by localization in dual form. N104 was labelled solved, as a remark about a method, from 06:53 PT to 10:26 PT on 30 December 2026; then it was set back to partial, because this derivation does not need the dimension-free inequality; since 12:21 PT it is solved by another derivation, see the last note of this file. The question at the end of Section 1.4 is answered only in part: the derivation applies (1.1) to other bodies, but one that does not repeat a known proof of (1.3) is still not known.

- **Date:** 23:10 PT, 29 December 2026. **Pages:** 13, `amsart`, 14 references. **Problem:** N104 (Bobkov and Nazarov 2007, Section 1, p. 55). The paper presents a PARTIAL result (N104 is solved since 30 December 2026, 12:21 PT by another paper, see the note at the end). It does not claim to answer the question of Bobkov and Nazarov for A -> A_delta and n >= 2.
- **Audits.** Version 1.0 (10 pages): `AUDIT_paper_1.md` (md5 c3372bf7afde4f08168dc65ecd961e88), `AUDIT_paper_2.md` (md5 49a98bf750f976b21e250b142a6e26ba); both ACCEPT WITH FIXES, 0 fatal, 0 major. Additions of version 1.1: `AUDIT_paper_v1.1_1.md` (md5 c6bf164870c6970eaa903024c5d7306f; 2 minor, 4 cosmetic), `AUDIT_paper_v1.1_2.md` (md5 78dec450dbea1d5c75e06072994f4c80; 1 minor, 3 cosmetic); both ACCEPT WITH FIXES, 0 fatal, 0 major. All fixes are applied.
- **md5:** `main.tex` 245b622e1932af6b1fb7d9856a2ac65b, `main.pdf` 0b326ab088162ca02deb3b28f3de2821 (the md5 of the PDF changes with every build). Draft of version 1.1: `main.tex` d40664d063a7a4eba59505930c5a2699 (12 pages). Version 1.0: f161e92aab79110cdac5b593064abed9.
- **Compilation:** `TZ=America/Los_Angeles nice -n 10 pdflatex -interaction=nonstopmode main.tex`, four runs; no errors, no warnings, no undefined references, no overfull boxes. All theorem, equation and section numbers are unchanged (compared label by label). The changed places were read again in the PDF (pages 3, 10 to 12).

## Fixes of the audits of version 1.1

| Item | Place | Done |
|---|---|---|
| A1-F1, A2-3 | Section 7.2, last paragraph | credit to Bobkov-Nazarov, Section 3; the sentence on the lemma for two integrals replaced |
| A1-F2, A2-1 | Section 1.4, first paragraph of Section 7 | only (1.3) is proved without quotation |
| A2-2 | Section 7 | "slightly different summation" |
| A1-C1, C2, C4 | Sections 7.2, 7.3 | s = 0; references in the head of Theorem 7.2; the lines P(L) |
| A1-C3, A2-O2 | Remark 7.4 | C = 1 - delta |
| A2-4, A2-O1 | Proposition 7.3 | (1.3) is false for every n >= 1 in all four cases; new example without (P) for n = 1 |

A2-O1 is optional. It is included, because its proof is complete in audit 2 and the merger (auditor 1) checked every step: (M); the inclusion in the operation # for n = 1, which gives (1.1); (E) to the right; the sets of Section 5.5. Not applied: the proposal of A1 to drop the first sentence of Section 7 (optional).

## What is new in version 1.1
Section 7 and the sentences that refer to it (list in `REVISIONS.md`).
- Lemma 7.1, Theorem 7.2: a proof of the sharp inequality (1.3) for A -> A_delta by localization. NOT new as a result (Bobkov-Nazarov 2007, Fradelizi 2009) and close to Fradelizi's proof. Together with Section 6.1 it gives (1.3) in the second statement of Theorem 1.4 without quoting it.
- Proposition 7.3: none of the assumptions (M), (P), (E), (1.1) of Theorem 1.4 can be dropped, in any dimension. New as far as we know.
- Remark 7.4: (1.1) can be replaced by a much weaker inequality.

## Which part was checked by whom
| Part | Checks |
|---|---|
| Sections 1-6 (except the new sentences) | version 1.0, two paper audits |
| Lemma 7.1, Theorem 7.2 | constructor's text and blind reconstruction of N104, hostile audit; both paper audits of version 1.1 |
| Proposition 7.3, without (M) | written by auditor 1 in the hostile audit; checked by the integrator and by auditor 2, who also found an own example before reading it |
| Proposition 7.3, without (P), n = 1 | written by auditor 2, checked by auditor 1 at the merge |
| Remark 7.4 | stated in the hostile audit; both paper audits of version 1.1 |

## Sources (md5)
| File | md5 | used for |
|---|---|---|
| `targets/dilation-self-improvement/constructor_S.md` | e20eeb8038fa53283797ae41119b6885 | the use of the localization theorem in Theorem 7.2 |
| `n104_audit_hostile.md` | 1993279ea06a48c1c8602c20b7c9409c | Proposition 7.3 (its F2), Remark 7.4 (its Section 8), credits (F1, F3), C1, C2 |
| `n104_blind_reconstruction.md` | 6bd99b5bcc47505908b4e603b5b3520e | the computation at the end of the proof of Lemma 7.1 |

**Later result (30 December 2026, 12:21 PT; the paper stays FINAL).** N104 is **solved, the answer is yes**, since 30 December 2026, 12:21 PT (commit d4d7849f9; votes 3 of 3, `catalog/recheck/panel_N104_v4_A.md` to `panel_N104_v4_C.md`), by a new theorem: `targets/dilation-self-improvement-3/AUDIT.md`. (1.1), used for half-space cuts of convex bodies in all higher dimensions, gives the Brunn–Minkowski inequality for convex bodies with the exponent 1/n, by a change of scale; the known reduction to segments then gives (1.3). For the volume alone the Brunn–Minkowski inequality can take the place of (1.1); for homogeneous measures on cones (1.1) in all dimensions is necessary and sufficient. New paper: `paper/dilation-homogeneous` (final, version 1.0). The statement that no derivation is known for A ↦ A_δ and n ≥ 2 in which (1.1) does more than return the definition of the core is out of date. No theorem of this paper changes: formal properties of the core do not suffice, and the new derivation uses the definition of the core in its last part. *Dated note in the printed text (12:29 PT):* The end of Section 1.4 says now that the question on a direct derivation is answered in part, by `dilation-homogeneous`, Theorem 1.1: (1.1) is applied to other convex bodies, but the last step is the known reduction to segments, so a derivation that does not repeat a known proof is still not known. The new sentences were not read by the paper auditors. No theorem, no proof and no number of a statement changed; version number and status stay. `main.tex` md5 f0fae4c4085b9a741f6abfdee80519ef (before: 245b622e1932af6b1fb7d9856a2ac65b), `main.pdf` 13 pages. Exact old and new text: `REVISIONS.md`.

**Dated note (30 December 2026, 12:48 PT; version number and status unchanged).** `paper/dilation-homogeneous` is final (version 1.0, two independent paper audits, commit feecf0353). In the bibliography entry [Hom] the word "(draft)" is removed; nothing else in the text changed. `main.tex` md5 7293a2f1b5705ff6c26be8b1e38b4945 (before: f0fae4c4085b9a741f6abfdee80519ef), `main.pdf` 13 pages. Old and new text: `REVISIONS.md`.
