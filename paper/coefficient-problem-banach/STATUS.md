Curated by Paata Ivanisvili

**30 December 2026, 06:16 PT: Remark 8.2, new part (c); the paper stays FINAL.** The two sets of indices can be chosen independently of the numbers a_j, with both norms at most C′|a|. Source: Theorem 1(a) of `paper/coefficient-problem-finite-subsystems` (draft, two paper audits running; problem N142, `targets/finite-subsystems-3/AUDIT.md`). One reference added. No theorem, proof or number of a statement changed; the new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 dd10258e2cbdf3e75335281456558bec (before: 3e6e5e26a1d84cc8346894cb712eda07), `main.pdf` 18 pages.

# STATUS: "The coefficient problem in general Banach spaces", version 2.1

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

Version 2.1, 29 December 2026, 18:08 PT. Problems N141 and N142; both stay open, and the paper says so.

| | |
|---|---|
| Pages | 18, 21 references (19 before the dated note); abstract 1918 characters |
| `main.tex` | md5 `3e6e5e26a1d84cc8346894cb712eda07`, with the dated note of 30 December 2026, 01:20 PT (before this note: `28540406e268d4ff6724973d741b92bb`; audited draft of version 2.1: `7f41cdc2e9fc33ce1a128a9c475eb02e`) |
| `main.pdf` | md5 `1cc010928fa7bc20e935f61bce15f822` (changes with every build) |
| Audit 1 of version 2.1 | `AUDIT_paper_1_v2_1.md`, md5 `b716052ba67fa08683e94fa7db6cf032`: ACCEPT WITH FIXES (0 fatal, 0 major, 0 minor, 5 cosmetic) |
| Audit 2 of version 2.1 | `AUDIT_paper_2_v2_1.md`, md5 `98a10e05a7dcec1135ed56bd6b676477`: ACCEPT WITH FIXES (0 fatal, 0 major, 1 minor, 4 cosmetic) |
| Changes | `REVISIONS.md`, "Version 2.1, final version"; `code_audit1_v2_1/merged_fixes.diff` |

The audits of version 2.1 concern Section 8, the abstract and the new sentences of the introduction. The other parts passed two paper audits in version 2 (`AUDIT_paper_1_v2.md`, `AUDIT_paper_2_v2.md`). There are no programs for version 2.1: the proof of Proposition 8.1 was checked by hand by both auditors.

**Dated note (30 December 2026, 01:20 PT).** At the end of Section 1.6 there is a note on the companion papers `coefficient-problem-reduction` and `coefficient-problem-martingales`. The four theorems that it quotes passed a hostile audit and a blind reconstruction; both papers are final (version 1.1 each). **The new sentences were not read by the paper auditors.** No theorem, proof or number of a statement changed. Exact text: `REVISIONS.md`.

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, warnings, undefined references, overfull or underfull boxes.

## Fixes of the two paper audits

| Item | Place | What was done |
|---|---|---|
| Audit 2 no. 1 (minor) | paragraph after Corollary 5 | the hypotheses are written out; the condition on (a_j) of Corollary 5 is not needed |
| Audit 1 no. 4 (cosmetic) | abstract | "up to powers of logarithms" |
| Audit 1 no. 5 = audit 2 no. 5 (cosmetic) | before the proof of Proposition 8.1 | one sentence on a_j = 0 and on finite families |
| Audit 2 no. 3 (cosmetic) | before Remark 8.2 | "has a consequence for the weak* topology" |
| Audit 2 no. 4 (cosmetic, credit) | before Remark 8.2 | what Kadets' argument gives in a real Hilbert space; the merger checked the source |
| Audit 1 no. 2 = audit 2 no. 2 (cosmetic) | Remark 8.2(a), beginning | text of audit 2 |
| Audit 1 no. 1 (cosmetic) | Remark 8.2(a), end | the norms of the x_j are at least 1/C₀ |
| Audit 1 no. 3 (cosmetic) | Remark 8.2(b) | shorter verification |

All fixes of both reports are applied. No number of a statement or equation changed. Merged by paper auditor 1; every changed place was read again in the compiled PDF.

## Record of the draft of version 2.1 (15:34 PT, 29 December 2026)

**New in version 2.1 (problem N142).** Section 8 with Proposition 8.1: if all finite subfamilies can be solved with one constant C₀, then for all a_j > 0 with Σa_j² < ∞ and all ε ∈ (0,1) there are two elements F, F′ of X with ‖F‖ ≤ (1+ε)C₀|a|+ε, ‖F′‖ ≤ ε and max(|x_j(F)|,|x_j(F′)|) ≥ a_j for all j. Remark 8.2. One sentence each in the abstract, after Corollary 5, in Sections 1.4 and 1.6; one new reference (Kadets). The abstract was shortened at several places so that it stays below 1920 characters (1911). All numbers of version 2 are unchanged, except that the references from [12] on are shifted by one. List of changes: `REVISIONS.md`.

**Sources** (folder `targets/sidon-spectra-uniform/`): `constructor_A.md`, Part C (md5 e1336b58edd164d869075b03a0eebc67); `audit_hostile_A.md`, Section 3, VALID without fixes (md5 aca7446817cdd8bf77cf53fc860e2c26); `blind_reconstruction_A.md`, Section 12, PROVED (md5 85ef825c4a021e74dbc8d68dc0d53193). The proof is that of the blind reconstruction, written for functionals with the Bessel inequality (1.1) in place of an orthonormal system. The two checks were made for orthonormal systems; the general form uses the same two facts, Σ_j|x_j(f)|² ≤ ‖f‖² and |x_j(f)| ≤ ‖f‖.

---

Record of version 2:

# STATUS: "The coefficient problem in general Banach spaces", version 2

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

(Version 2, 22 December 2026, 10:26 PT.)

- 17 pages (16 and part of the references), 18 references. Problems N141 (duality conjecture) and N142 (finite subfamilies); both stay open, and the paper says so.
- **Paper audits of version 2:** `AUDIT_paper_1_v2.md` (md5 a709427ba42838c1b1ec81fdeda62b58) and `AUDIT_paper_2_v2.md` (md5 97fbcf9e5d9bb96b204a57c0dae18598), both ACCEPT WITH FIXES: FATAL 0, MAJOR 0, MINOR 3 and 3; patches in `code_audit1_v2/fixes.diff` and `code_audit2_v2/fixes.diff`. Audited: draft 1, `main.tex` md5 b9d562d57d2db19f1e43739943978545. Both checked every proof line by line, independently of each other, Theorem 8 included.
- **Applied:** all six fixes (abstract shortened to 1914 characters; "the signs of the x_j(f)"; the use of Theorem 5.3 of [LS]; one word before Proposition 10; w > 0 in Lemma 6.1). List: `REVISIONS.md`. No statement, proof, constant or number changed.
- Version 1 (11 pages, both paper audits passed): `main_v1.tex`, `main_v1.pdf`, `STATUS_v1.md`; its audits are `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `code_audit1/`, `code_audit2/`, `SECOND_CHECK_optional.md`.

**Deviations from the audits.**
1. Audit 1 proposes a shortened abstract with 1907 characters, audit 2 one more explanation in it. Both are done; "under the dual condition there is a solution" is now "the dual condition gives a solution", so that the abstract stays below 1920 characters.
2. Audit 1 remarks (outside its patch) that the last sentence of Section 1.6 (1) repeats a sentence of Section 1.3 and that one of them can go. Both stay: a reader looks for this open question in Section 1.6, too.
3. The optional patch of audit 1 (`code_audit1_v2/optional.diff`) is not applied: optional changes were not part of the task. It contains (i) the case of all dual constants below 1 with ‖F‖ ≤ C for every C > 1 also for complex scalars, and (ii) Theorem 2 with γ = C√ε. Its author says that (ii) needs a second check.

| File | md5 |
|---|---|
| `main.tex` (730 lines) | 8750af20b75f3cced373c3b6dfddd379 |
| `main.pdf` (17 pages; the md5 changes with every build) | 963d0193256f67cbfd31f0ccdd70f656 |
| `main_v1.tex` | 01efe5eb87d35e8f2331a753f54b27b1 |
| `main_v1.pdf` | 630cc006bdbe70d1c60ee0fc58553f03 |

Compilation: `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, warnings, undefined references, overfull or underfull boxes; auxiliary files removed.

## Why a new version and not a new paper

Three of the four results that were asked for (the theorem with γ > 2+4 log₂(1/c), the bound C(ln(em))^{γ/2} in dimension m, the version with an exceptional set) are Theorem 1, Corollary 3 and Theorem 2 of version 1. A new paper would repeat them, or it would treat only dual constants close to 1 and send the reader to version 1 for the setting, the notation and the method. In version 2 everything about general Banach spaces is in one place. The numbers of all statements, equations and sections of version 1 are unchanged, except that Sections 1.3, 1.4, 1.5 are now 1.4, 1.5, 1.6, and the references from [10] on are shifted (compared mechanically by means of the labels).

## Sources

The order first named `targets/large-spaces-3/` together with the md5 d276c163…; the coordinator corrected this at 10:05 PT: the main source is `targets/large-spaces-4/` (hostile audit bc-5715312b, blind reconstruction bc-d1ee2fda). Both folders were used from the beginning, so the text did not change. **Both are needed:** the theorem with the logarithm and the bound C(ln(em))^{γ/2} are proved in `large-spaces-3`; `large-spaces-4/constructor_A.md`, Section 1, quotes this bound as known ("large-spaces-3, Corollary 3") and proves the items (x)–(xii) of the sheet N141.

### Which theorem comes from where

| Paper | Target | Statement there |
|---|---|---|
| Theorem 1 (conjecture up to a power of the logarithm) | `large-spaces-3` | constructor, Theorem 1; proof and the range γ > 2+4 log₂(1/c): blind reconstruction, Sections 1–3 and Remark 3.3, checked in the hostile audit, Section 10. Form (a): written for version 1 |
| Theorem 2 (exceptional set) | `large-spaces-3` | first bound: blind reconstruction, Lemma 3 with F = 0; second bound: its inequality (i)_s, and hostile audit, Section 7 |
| Corollary 3 (L(V) ≤ C(ln(em))^{γ/2}) | `large-spaces-3` | constructor, Corollary 3 |
| Corollary 4 (cotype 2) | `large-spaces-3` | constructor, Corollary 4 |
| Corollary 5 (finite subfamilies) | `large-spaces-3` | constructor, Corollary 2 |
| Section 3.1(b) | `large-spaces-3` | `ADDENDUM_A.md`, Corollary 2′ |
| Theorem 6 (operators) | `large-spaces-3` | constructor, Theorem 5 (complex scalars; real scalars: version 1) |
| Proposition 7 (Bessel inequality) | `large-spaces-3` | constructor, Proposition 6 |
| **Theorem 8** (dual constant 1−ε) | `large-spaces-4` | hostile audit, Section 3, (S1) and (S2); the lemmas: constructor, Lemmas 3.1–3.3 |
| Corollary 9 (d(V) ≥ 1−ε) | `large-spaces-4` | constructor, Theorem 1 (a), (b); sheet N141, (x) |
| Proposition 10 (signs) | `large-spaces-4` | constructor, Theorem 2; sheet N141, (xi) |
| Proposition 11 (martingale) | `large-spaces-4` | constructor, Proposition 3; sheet N141, (xii) |

Everything from `large-spaces-3` is in version 1 (both paper audits passed) and is unchanged; everything from `large-spaces-4` is new in version 2.

### Files

| File | md5 |
|---|---|
| `targets/large-spaces-3/constructor_A.md` | 749067c3a479561318bb5c4c88b89a27 |
| `targets/large-spaces-3/audit_hostile_A.md` | 73a547fd046b036a10f635023c19f8aa |
| `targets/large-spaces-3/blind_reconstruction_A.md` | bd332f94b9e63026b43c09d213d8b323 |
| `targets/large-spaces-3/AUDIT.md` | 96d971c911dc00da2804f5d47ea15a67 |
| `targets/large-spaces-3/ADDENDUM_A.md` | 4d5b9109fb363228d1315ae18b696e49 |
| `targets/large-spaces-4/constructor_A.md` (C) | d276c16303c727d5fe1ee88ef47ed539 |
| `targets/large-spaces-4/audit_hostile_A.md` (H) | b0070dcd9b18bb193871c7898c609f29 |
| `targets/large-spaces-4/blind_reconstruction_A.md` (B) | 6efc0a75df82b581cb6dd718f90f968e |
| `targets/large-spaces-4/AUDIT.md` (without the note added on 31 December 2026) | ebee030353a7735928a05d6697e96ef3 |
| `problems/N141-…/problem.tex` (before the change of the paper line) | 20ce363a902ee3363ef467c455cb9270 |
| `problems/N142-…/problem.tex` (before the change of the paper line) | f8a86a489a8f5d501d300c26901f1473 |

## Statements and what covers them

| Paper | Record | Checks |
|---|---|---|
| Theorem 1, Theorem 2, Corollaries 3–5, Theorem 6, Proposition 7, Sections 2–5 | N141 Theorem, (a)–(c), "Related question"; N142 Theorem, (viii), (ix) | version 1; text unchanged; both paper audits of version 1 |
| Section 3.1(b) (Σa_j²(ln(ej))^γ < ∞) | `ADDENDUM_A.md` | proved completely in version 1; read by H of `large-spaces-3` and by both paper audits |
| **Theorem 8** | not on the sheets as a result (named in the paper line of both sheets) | H, Section 3, (S1) and (S2) (author); derived again completely by the writer; **checked line by line by both paper audits of version 2** |
| Corollary 9 | N141 (x), exact statement | the statement: H and B (level 2) VALID; the derivation from Theorem 8(b) is the writer's and was checked by both paper audits; the text also covers complex scalars |
| Proposition 10 | N141 (xi), exact statement | H and B (level 1) VALID; proof of C |
| Proposition 11 | N141 (xii), exact statement | H and B (level 1) VALID; proof common to C and B |

**About Theorem 8.** It is a small step from what both checks cover: Lemmas 6.1 and 6.2 are Lemmas 3.2 and 3.3 of C and Lemmas 2 and 3 of B, written for a Banach space, for shifts and for complex scalars, with T−t = 6ηT. New is only that the level is multiplied by 1−6η in every stage, instead of equal decrements followed by halving. This contains (x) and applies to infinite families.

## Changes against version 1

Exact old and new text: `REVISIONS.md`. Changed lines: abstract; the sentence on novelty in Section 1.4; Section 1.6 (1); a label in Section 3.2. Added: version line; Section 1.3; the last paragraph of Section 1.5; Sections 6 and 7; references [10] and [17]. `diff main_v1.tex main.tex` shows everything.

## Deviations from the reports

1. Theorem 8 and Corollary 9: see above. The value κ = ln 2/ln(3/2) in Corollary 9 is kept because it is the recorded statement; the paper says that every κ > 0 is possible.
2. H, (S3) (dual condition with every constant smaller than 1) is not a theorem here. For real scalars it is contained in Theorem 5.3 of `paper/large-spaces`, with the same constant (every C > 1; the sheet N142 (iv) has the older constant 8M). The paper says this after Theorem 8.
3. The approximation property (6.1) is derived with η = 2√ε for all spaces, not with √(2ε) for bodies.
4. The hypergraph theorem is quoted with the place (Theorem 13.3, Corollary 13.4) and with the reason why it excludes cycles of length 2.

*Not in the paper:* the better exponents in the second statement of Corollary 9 (B, Section 3.7; one reader, and the exponents do not matter); the constant 4M²/c² (H, Section 2, point 5); a form of Theorem 2 with γ = C√ε (proved in `code_audit1_v2/optional.diff`; no second check); the items listed in `STATUS_v1.md`.

## Computations (evidence only; the paper relies on none)

The writer's own tests (not kept): Lemma 6.1 on 20 000 random configurations, real and complex, η from 1/6 to 1/144, with three adversarial choices of the errors: the mean is always at most Φ(F) − w/2 − w/4. The complete iteration of Proposition 6.3 with 4000 indices, a_j down to e^{−60}, arbitrary shifts, 15 stages, η = 1/144, 1/400, 1/2000: all inequalities of Lemma 6.2, (6.2) and Step 1 hold in 18 runs. Programs of the checks: `targets/large-spaces-4/code_audit_A/` (`geometric_schedule.py`, `no_loss.py`, `signs_and_martingale.py`), `code_blind_A/`.

## Bibliography

All 18 entries are cited. New: Erdős–Hajnal 1966 (text opened: Definition 13.2, Theorem 13.3, Corollary 13.4) and Pisier 1975 (not opened; quoted without a number, as on the sheet N141). Both compared with Crossref. The numbers cited from `paper/large-spaces` (Theorem 5.3) and `paper/coefficient-problem-u` (Theorem 5) were compared with the present PDFs. For the other entries see `STATUS_v1.md`.

## After the merge

- Sheets N141 and N142: the lines on this paper are changed (version 2, 17 pages; (x)–(xii); Theorem 8 is named with its content). Theorem 8 is not entered as a result of its own.
- `paper/large-spaces` (version 1.1), Section 7: nothing is wrong. The passage on d(K) ≥ 1−δ ("this gives no lower bound for |v_j| …") could get a dated note.
