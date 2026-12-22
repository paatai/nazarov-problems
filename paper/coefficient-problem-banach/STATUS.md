Curated by Paata Ivanisvili

# STATUS: "The coefficient problem in general Banach spaces", version 2

**Status: draft 1 of version 2, before the paper audits** (22 December 2026, 09:40 PT; only this file was changed at 10:07 PT: table of origins).

- 17 pages (16 and part of the references), 18 references. Problems N141 (duality conjecture) and N142 (finite subfamilies); both stay open, and the paper says so.
- **The last checked version is version 1:** `main_v1.tex`, `main_v1.pdf` (11 pages, both paper audits passed), record in `STATUS_v1.md`. Until the audits of version 2 are done, links to the checked paper should point to `main_v1.pdf`.
- `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `code_audit1/`, `code_audit2/` and `SECOND_CHECK_optional.md` belong to version 1. Reports on version 2: please use `AUDIT_paper_1_v2.md`, `AUDIT_paper_2_v2.md`, `code_audit1_v2/`, `code_audit2_v2/`.

| File | md5 |
|---|---|
| `main.tex` (730 lines) | b9d562d57d2db19f1e43739943978545 |
| `main.pdf` (17 pages; the md5 changes with every build) | 42db68d67ae4e6e19e24c8257dfe9b86 |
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
| **Theorem 8** (dual constant 1−ε; marked) | `large-spaces-4` | hostile audit, Section 3, (S1) and (S2); the lemmas: constructor, Lemmas 3.1–3.3 |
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
| `targets/large-spaces-4/AUDIT.md` | ebee030353a7735928a05d6697e96ef3 |
| `problems/N141-…/problem.tex` | 20ce363a902ee3363ef467c455cb9270 |
| `problems/N142-…/problem.tex` | f8a86a489a8f5d501d300c26901f1473 |

## Statements and what covers them

| Paper | Record | Checks |
|---|---|---|
| Theorem 1, Theorem 2, Corollaries 3–5, Theorem 6, Proposition 7, Sections 2–5 | N141 Theorem, (a)–(c), "Related question"; N142 Theorem, (viii), (ix) | version 1; text unchanged; both paper audits of version 1 |
| Section 3.1(b) (Σa_j²(ln(ej))^γ < ∞) | `ADDENDUM_A.md` | proved completely in version 1; read by H of `large-spaces-3` and by both paper audits |
| **Theorem 8** | **not in the record** | **MARKED: H, Section 3, (S1) and (S2), one author; derived again completely by the writer, who is its first other reader; nobody else** |
| Corollary 9 | N141 (x), exact statement | the statement: H and B (level 2) VALID; **the derivation from Theorem 8(b) is the writer's**; the text also covers complex scalars |
| Proposition 10 | N141 (xi), exact statement | H and B (level 1) VALID; proof of C |
| Proposition 11 | N141 (xii), exact statement | H and B (level 1) VALID; proof common to C and B |

**About Theorem 8.** It is a small step from what both checks cover: Lemmas 6.1 and 6.2 are Lemmas 3.2 and 3.3 of C and Lemmas 2 and 3 of B, written for a Banach space, for shifts and for complex scalars, with T−t = 6ηT. New is only that the level is multiplied by 1−6η in every stage, instead of equal decrements followed by halving. This contains (x) and applies to infinite families. If the audits object: delete Theorem 8, let Corollary 9 become the theorem, and prove it with Lemma 6.2 and the levels of the sheet N141, (x) (Lemma 6.2 also holds for every t′ ≤ (1−6η)t); delete the corresponding sentence of the abstract, the two sentences on the exponent in Sections 1.5 and 1.6, and the text after Theorem 8.

## Changes against version 1

Exact old and new text: `REVISIONS.md`. Changed lines: abstract; the sentence on novelty in Section 1.4; Section 1.6 (1); a label in Section 3.2. Added: version line; Section 1.3; the last paragraph of Section 1.5; Sections 6 and 7; references [10] and [17]. `diff main_v1.tex main.tex` shows everything.

## Deviations from the reports

1. Theorem 8 and Corollary 9: see above. The value κ = ln 2/ln(3/2) in Corollary 9 is kept because it is the recorded statement; the paper says that every κ > 0 is possible.
2. H, (S3) (dual condition with every constant smaller than 1) is not a theorem here. For real scalars it is contained in Theorem 5.3 of `paper/large-spaces`, with the same constant (every C > 1; the sheet N142 (iv) has the older constant 8M). The paper says this after Theorem 8.
3. The approximation property (6.1) is derived with η = 2√ε for all spaces, not with √(2ε) for bodies.
4. The hypergraph theorem is quoted with the place (Theorem 13.3, Corollary 13.4) and with the reason why it excludes cycles of length 2.

*Not in the paper:* the better exponents in the second statement of Corollary 9 (B, Section 3.7; one reader, and the exponents do not matter); the constant 4M²/c² (H, Section 2, point 5); a form of Theorem 2 with γ = C√ε (it would follow in the same way, but nobody has claimed or checked it); the items listed in `STATUS_v1.md`.

## What a referee should check first

1. Lemma 6.1: both signs at the indices in B; the function g for complex scalars; where t−t′ = 6ηt is used.
2. Lemma 6.2: the number of steps and the use of the Cauchy–Schwarz inequality.
3. Section 6.3, (a), Step 1: the least n, (6.3), and the constants 54, 108, 29.
4. Section 6.3, (b): the start (t₀ = 1−η^{1/2}, ρ₀ = η) and the bound for n.
5. Section 6.4: the two ranges of ln(em).
6. Section 7.1: the forest, and the order in which the signs are chosen.
7. Section 7.2: Λ ≥ 2/c is used for ‖D_k‖ ≤ 3 and for the lower bound c²t(k).
8. The remark after Theorem 8 on Theorem 5.3 of `paper/large-spaces`.

## Computations (evidence only; the paper relies on none)

The writer's own tests (not kept): Lemma 6.1 on 20 000 random configurations, real and complex, η from 1/6 to 1/144, with three adversarial choices of the errors: the mean is always at most Φ(F) − w/2 − w/4. The complete iteration of Proposition 6.3 with 4000 indices, a_j down to e^{−60}, arbitrary shifts, 15 stages, η = 1/144, 1/400, 1/2000: all inequalities of Lemma 6.2, (6.2) and Step 1 hold in 18 runs. Programs of the checks: `targets/large-spaces-4/code_audit_A/` (`geometric_schedule.py`, `no_loss.py`, `signs_and_martingale.py`), `code_blind_A/`.

## Bibliography

All 18 entries are cited. New: Erdős–Hajnal 1966 (text opened: Definition 13.2, Theorem 13.3, Corollary 13.4) and Pisier 1975 (not opened; quoted without a number, as on the sheet N141). Both compared with Crossref. The numbers cited from `paper/large-spaces` (Theorem 5.3) and `paper/coefficient-problem-u` (Theorem 5) were compared with the present PDFs. For the other entries see `STATUS_v1.md`.

## After the audits

- Version line on page 1 if the date changes.
- Sheets N141 and N142: the links to this paper (now 17 pages; items (x)–(xii) have a paper); Theorem 8 can replace (x). `README.md` and `problems.yaml` name the paper only.
- `paper/large-spaces` (version 1.1), Section 7: nothing is wrong. The passage on d(K) ≥ 1−δ ("this gives no lower bound for |v_j| …") could get a dated note.
