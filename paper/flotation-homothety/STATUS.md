## Note of 2026-12-29, 15:33 PT: a later preprint, a dead link

Section 1.1 names a later preprint of Zh. Wang (29 December 2026, DOI 10.5281/zenodo.25742452, not refereed; statement read, not checked by us): a planar convex body, symmetric or not, that is homothetic to infinitely many of its bodies of flotation is an ellipse. The public repository github.com/aadrianvv/kiwi-math-slopdrop is no longer accessible (error 404 on 28 and 29 December 2026). The reference to it now says so; commit and date are kept. Nothing else changed. No theorem, proof or number of a statement changed. **The new sentences were not read by the paper auditors.** The paper stays FINAL. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `3ca642c5b1f3061fc5bb48b496a38014`, `main.pdf` md5 `f7f064b1365916dad1aded267b3fac59`, 46 pages (as before). Build: three or more runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no errors, no undefined references, no overfull boxes, 2 cosmetic underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The text before: `main.tex` md5 `a281cfd8face4747680d06d5810d7238`, `main.pdf` md5 `87f562786e97b564af4880baad47fe00`; the md5 sums and page numbers further below belong to it or to older versions.

## Note of 2026-12-22, 16:50 PT: the first answer to the open questions of this paper is due to A. Vázquez

Every origin-symmetric planar convex body that is homothetic to its body of flotation for one density D in (0, 1/2) is an ellipse: this was proved first by A. Vázquez Velasco (public draft of 14 December 2026, commit af7a17066, unrefereed; read line by line by two readers of this project), and later, independently, in `paper/flotation-homothety-symmetric` (21 December). The results of this paper (versions 1 to 5, 8 to 10 December 2026) are older than both. Five sentences of `main.tex` (abstract and introduction) and one reference were changed; no theorem or proof. They were not read by the paper auditors. `main.tex` md5 `a281cfd8face4747680d06d5810d7238`, `main.pdf` md5 `87f562786e97b564af4880baad47fe00`, 46 pages.

## Note of 2026-12-21, 17:57 PT: three open questions of this paper have been answered

`paper/flotation-homothety-symmetric` (FINAL, both paper audits) proves that every origin-symmetric planar convex body that is homothetic to its body of flotation for one density D in (0, 1/2) is an ellipse. So the questions that this paper leaves open (one density without closeness to an ellipse,
C^2 neighbourhoods that do not shrink, non-smooth limits) have a positive answer. Ten sentences of `main.tex` say this now, with one new reference; they were written by paper audit 1 of the new paper (`paper/flotation-homothety-symmetric/code_audit1/companion_open_question.diff`). No theorem or proof was changed. `main.tex` md5 `dbc6860d8e7e8891045cbbc40e026b5e`,
`main.pdf` md5 `3a7f8123f4ab55cc5bbaea7fd0921aff`, 46 pages.

## Version 5: FINAL (2026-12-10 13:40 UTC) — both v5 auditors confirmed revision 1 (PASS, PASS)

Audit 1 confirmation (`AUDIT_paper_1_v5.md`, 'Confirmation of revision 1'): PASS — its eight replacements and the other auditor's four reproduce `main.tex`
byte for byte; nothing else changed; fresh build 46 pp., clean. Audit 2 confirmation (`AUDIT_paper_2_v5.md`): PASS — R1–R6 in place, the three other changes
correct, fresh build byte-identical with a fixed SOURCE_DATE_EPOCH. Final files: `main.tex` md5 `867f75fbdd2441e1a88525390ec90663`, `main.pdf` md5
`1b1ebb3a7959f6dca3741f74cbb75a57`, 46 pages. Title: 'Symmetric planar bodies homothetic to their convex bodies of flotation: uniform local rigidity in C³ and C²
limits as the density tends to one half'.

## Version 5, revision 1 (coordinator, 2026-12-10 13:30 UTC) (confirmed)

Both v5 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v5.md`: R1–R5; audit 2 `AUDIT_paper_2_v5.md`: R1–R6); no mathematical error. Revision 1 = 12 exact
replacements (each Old occurred once), merging both audits: K₄ printed 2.0621 (a1 R1 = a2 R6, two places); κ-sensitivity lower bounds 4.4·10⁻⁸ and 1.7·10⁻⁷
(a1 R2 = a2 R5); \onepass on Lemma 7.7 (a1 R3 = a2 R1); §1.3 outline: inversion for λ ≤ sin(κ/16), and Proposition 6.8 directly for λ > sin(κ/16) (a1 R4a, R4b);
the full one-line hint of the level-2 blind reconstruction quoted in §1.9 and the quotation dropped in Remark 7.6(iii) (a1 R5a, R5b); 'a better constant that
implies it (a smaller upper bound, or a larger radius)' (a2 R2); both checks of Proposition 7.8 take the one-pass identities of Lemma 6.2 as proved (a2 R3);
the multiplier depends on λ only through two parameters near 1 (a2 R4a, R4b). Owner directive: no new constant computations (only printed roundings corrected).
`main.tex` md5 `867f75fbdd2441e1a88525390ec90663`; `main.pdf` md5 `1b1ebb3a7959f6dca3741f74cbb75a57`, 46 pages; four pdflatex passes in `/tmp/flot_v5_rev1_133034`:
0 errors, 0 warnings, 0 overfull or underfull boxes, no undefined references, no '??'.

# Version 5

**Version 5: written, not yet audited** (2026-12-10, started 12:34 UTC and finished about 13:07 UTC by the system clock).
`main.tex` md5 d4888138dfb4da6ff20276bc8bf15f87 (1913 lines, 255 005 bytes); `main.pdf` md5
8004380a79b621b9ab9ecee8e2d854e5 (826 264 bytes); **46 pp.** It replaces version 4 (FINAL; `main.tex`
a78f135889d70d07a6a28940eb13450e, `main.pdf` 27c3f5808cfad4a59069230fea7f9b96, 37 pp.) in place.

**Title** (changed): "Symmetric planar bodies homothetic to their convex bodies of flotation: uniform local rigidity in C³
and C² limits as the density tends to one half". Version 4: "… of flotation: local rigidity and C² limits as the density
tends to one half". "Uniform local rigidity in C³" is Theorem 1.9 (a C³ neighbourhood independent of D ∈ (7/18, ½));
"C² limits" is Theorem 1.1. The title claims neither C² rigidity nor the case of a single density. Running head unchanged.

The writer performed no git write operations; only read-only commands were used (`md5sum`, `diff` against a copy of the
version-4 `main.tex` in /tmp). Files were written only inside `paper/flotation-homothety/`: `main.tex`, `main.pdf`, this
file and `code/` (eight new files and `code/README.md`). Nothing under `targets/`, no `AUDIT_paper_*.md`, no
`code_audit*` folder and not `REVISIONS.md` was changed. Everything below the line "# **VERSION 4 FINAL** …" is the
earlier record, unchanged; before this part was added the file had 1263 lines and md5 755500f55c9a319761a2e4c1e8614c5e,
and the part from that line to the end still has this md5. A diff of `main.tex` against version 4 has hunks only in the
preamble, title and abstract, Section 1, the introduction of Section 6, the paragraph after Proposition 6.10, the new
Section 7 and Section 8 (§8.5–§8.7); Sections 2–5 are unchanged.

## Version 5: files and build
- Unchanged from version 4:
  - the running head, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`;
  - the mandated acknowledgment line, now l. 1853 of `main.tex`, once in `main.tex` and once in the PDF text;
  - the bibliography (byte-identical to version 4: seventeen items, DOI links only).
- Changed: `\title` and `pdftitle` (above).
- Build (pdfTeX 1.40.25, TeX Live 2023): four passes of `pdflatex -interaction=nonstopmode -halt-on-error main.tex` in the
  fresh directory /tmp/flot_v5_build, with `SOURCE_DATE_EPOCH=1796909400` (2026-12-10 13:30:00 UTC, the PDF's
  CreationDate) and `FORCE_SOURCE_DATE=1`. Only `main.pdf` was copied back.
  - All passes exit 0. The log has no errors, no warnings, no undefined references or citations, no over- or underfull
    boxes and no rerun request; the PDF text contains no "??".
  - A second build in /tmp/flot_v5_build2 gives the same md5.
  - `pdfinfo`: Title as above; Author "Curated by Paata Ivanisvili"; Subject, Keywords, Creator and Producer empty.
  - Intermediate builds had one undefined macro (`\cD`, now `\mathcal D` as in the proof of Lemma 5.9) and two overfull
    boxes (the display for τ_σ″ in the proof of Lemma 7.2 and the display of m^{(0)}, m^{(2)} at the start of §7.4), removed
    by splitting the displays.
  - Drafts were saved during writing as /tmp/flot_v5_draft{2,…,8}_main.tex.
- Name search (case-insensitive) of `main.tex`, `code/README.md` and this part for names of companies, labs, products or
  software agents, e-mail addresses and URLs:
  - In the paper it finds only the mandated acknowledgment line and the seven DOI links of version 4.
  - The paper names no interval library; §7.7 says "interval arithmetic with outward rounding" and "ball arithmetic".
  - `code/README.md` names the Python packages used (mpmath, numpy, python-flint), as in version 4.
  - The copied scripts are byte-for-byte copies, so their comments are as written by their authors.
  - This part does not quote the acknowledgment line.

## Version 5: sources
All in `targets/flotation-homothety/`, except `targets/ROLES.md` (md5 75d172d33b685f923181b853a76e43d5, re-read for this
version; it has changed since version 4).

| File | md5 | Bytes | Used for |
|---|---|---|---|
| `constructor_E.md` | 0d6998a42ca36030e8cab710408c4821 | 43 530 | statements, proofs and constants of Section 7 (E.1–E.6); §8 "points an auditor should check first" |
| `audit_hostile_E.md` | 2b60a435f8e509bf298bfab3960111f7 | 17 692 | VALID WITH FIXES, no fatal or serious issue; six minor fixes F1–F6, all applied; its enclosures quoted in §1.9 |
| `blind_statements_E.md` | c846089cd920a3093e21b9325a28acee | 3 905 | what the level-1 blind reconstruction saw (R1–R5) |
| `blind_reconstruction_E.md` | c60948def923d77a9120e3236c2c9a88 | 26 774 | level 1: R1, R2, R4 proved, R5 proved given R3, R3 not reconstructed; Remarks 7.4, 7.9(iii); γ_u = 1.097·10⁻⁶ |
| `blind_reconstruction_E2.md` | 16fb0d38e2a4162b29d1992f3ceb2457 | 21 945 | level 2 (R3 only, given the one-line strategy as a hint): R3 proved; Remark 7.6(i), (iii) |
| `AUDIT.md` | e19c5fa33c7e4b7d170fbe262485b9a1 | 23 103 | "Fifth pass" and "Coordinator's verdict, fifth pass" (04:35 PT): VERIFIED |
| `NOTE.md` | b9082bf9e892cef5762f9511fc1f0993 | 15 155 | status line of 04:35 PT: N123 PARTIAL (stronger); open: uniform C², global case |
| `code_E/`, `code_hostile_E/`, `code_blind_E/`, `code_blind_E2/` | see "Version 5: code" | | four scripts and their outputs copied to `code/` |

## Version 5: changes
- Title and `pdftitle` (above).
- Abstract:
  - adds the C³ radius 1.87·10⁻⁹ to the uniform result;
  - says that the quadratic-level obstruction indicates that a uniform result below C⁴ must use the equation on |k| ≳ 1/λ,
    and that the C³ proof does so, through its three ingredients (key identity giving the tame bound; inversion on
    |k| > κ/λ by Poisson summation and Carlson's inequality on the classes mod 4; two-scale expansion step);
  - keeps the shrinking radii 3.3·10⁻⁶(½ − D) and 1.37·10⁻³(½ − D)² and the loss of one factor λ;
  - what is new: the explicit sizes and, in C³, the uniformity;
  - open: uniform C², a single density, non-smooth Radon limits.
- §1.3: new Theorem 1.9 after Theorem 1.8 (statements 1.1–1.8 keep their numbers), followed by an outline of its proof.
  The sentence on Problem 1 now cites Theorem 1.9(b) (m = 3, ε = 1/9, γ = 1.87·10⁻⁹), and the obstruction sentence after
  Theorem 1.8 now says that the fifth version does this in C³. Two (‡) sentences follow the outline (see the auditors'
  items).
- §1.4: the key identity and the idea of Proposition 7.5.
- §1.5: a novelty paragraph for Section 7.
- §1.6 (Scope): rewritten.
- §1.7: five passes; the markers cover the fourth and fifth passes; the rule for the two-stage blind check.
- §1.8: the last sentence now says that the fifth version proves uniform C³ rigidity.
- New §1.9 "Results added in version 5": what the hostile audit, the level-1 blind reconstruction and the level-2 blind
  reconstruction each verified; the fixes; which items are (†); which constants the main statements use. Old §1.9 is
  now §1.10 (organisation), which now mentions Section 7 and §7.7.
- Section 6: one sentence in the introduction and one after Proposition 6.10 now point to Section 7.
- New Section 7 "Uniform local rigidity in C³" (ll. 1430–1757):
  - an introduction relating the section to the obstruction, and the definition of N_λ(f);
  - §7.1: Lemma 7.1 (key identity), then a (†) remark (rotation interpretation);
  - §7.2: Lemma 7.2 (endpoint maps, †);
  - §7.3: Theorem 7.3 (tame remainder; it answers Problem 8.6) and Remark 7.4 (†, blind constants);
  - §7.4: Proposition 7.5 (inversion on high frequencies) and Remark 7.6 (size of C_L);
  - §7.5: Lemma 7.7 ((E3″), (E4″), †), Proposition 7.8 (two-scale expansion step; its constants †) and Remark 7.9 (†);
  - §7.6: the constants B_<, B_>, K_Σ, γ_u and the proof of Theorem 1.9(a)–(b), followed by a paragraph relating the proof
    to Section 6.4 and to Remark 8.7, with the choice of κ (computed only by the write-up's script, as the paper says)
    and a (†) sentence on the blind γ_u;
  - Table 3 (constants of Section 7);
  - §7.7: the four new scripts.
- Section 8 (was Section 7):
  - the paragraph after Problem 8.3 adds that Theorem 1.9(b) answers it with m = 3;
  - the paragraph after Problem 8.4 adds that the C³ answer is positive and that Theorem 1.8(b) gives C² neighbourhoods
    that shrink, plus one (‡) sentence;
  - Remark 8.5 is retitled ("why the proof of Theorem 1.5 stops at m = 4"), and its sentence "might close this gap; we
    could not prove it" is replaced by a pointer to Section 7;
  - new §8.6 "The tame estimate and the conditional route of the fourth version": Problem 8.6 is kept with its v4 wording,
    followed by "Theorem 7.3 answers Problem 8.6 positively for λ₀ = 2/5, with C_N ≤ 5.9276; (†) … C_N ≤ 4.0788" and the v4
    evidence; the first sentences of Remark 8.7 are rewritten (Section 7 proves (T2a), (T1), and (T2b) only for κ ≤ ½ and
    λ ≤ sin(κ/16), and proves the conclusion directly; the implication is kept for the record);
  - new §8.7 "Non-smooth limits and open problems": "C² but not in C⁴" became "C² but not in C³", and a new closing summary
    lists uniform C² (Problem 8.4), a single density, and non-smooth Radon limits.
- Unchanged: Sections 2–5, Section 6 apart from the two sentences, Tables 1–2, the bibliography and the acknowledgment.

**Numbering, version 4 → version 5.**
- Unchanged: Theorems 1.1–1.8, Sections 1–6 and Tables 1–2.
- New: Theorem 1.9, §1.9, Section 7 (7.1–7.9, §§7.1–7.7, eq. (7.1), (7.2)) and Table 3. Old §1.9 is now §1.10.
- Old Section 7 is now Section 8: Remark 7.1 → 8.1, Remark 7.2 → 8.2, Problem 7.3 → 8.3, Problem 7.4 → 8.4, Remark 7.5 →
  8.5, Problem 7.6 → 8.6, Remark 7.7 → 8.7, and §7.k → §8.k for k = 1, …, 5.
- New §8.6 and §8.7.
- `code/README.md` is renumbered accordingly.

## Version 5: hostile fixes (`audit_hostile_E.md`), all applied
- F1: the fourth entry of γ_u is 2.2993·10⁻⁷, not 2.29935·10⁻⁷ (enclosure 2.2993495…·10⁻⁷); γ_u = 2.29·10⁻⁷ stands.
  Applied in §7.6, Table 3, §1.9 and §7.7.
- F2: the bound for λ in the proof of Theorem 1.9(b) is 0.349067, not 0.349066 (enclosure 0.34906617…). Applied in §7.6,
  §1.9 and §7.7.
- F3: C_L(κ) = 36.95κ⁻²(1 + O(κ²)) + O(κ^{−1/4}), not (1 + O(κ³)). Applied in Remark 7.6(ii) (†; the coefficient 36.9515
  is from the hostile audit).
- F4: (T2b) is proved only for λ ≤ sin(κ/16), not for all λ ≤ κ/2. Applied at the end of §7.6, in Remark 8.7 and in §1.9.
- F5: Theorem 1.9(b) assumes h_{AK} ∈ C³(T). Applied in the statement.
- F6: the constant of Proposition 6.7 is called C_A′. Applied in §1.9 and §7.7.
- The audit also observed that Lemma 7.1(c) holds for all λ ∈ (0, 1). Lemma 7.1(c) is stated in that form, and §1.9
  mentions the observation.

## Version 5: statements and their verification
Markers (§1.7): (†) checked by only one of the two fifth-pass verifications; (‡) written for this paper and checked by
neither; [numerical] numerical evidence only (no new numerical statements in version 5). Under the rule of §1.7, an item
counts as checked by both if the hostile audit and one of the two blind stages checked it, and a constant counts as
checked by both if each certified it or a smaller constant that implies it.

| Paper | Content | Hostile audit | Blind (level 1 / level 2) | Marker |
|---|---|---|---|---|
| Theorem 1.9(a) | disc, C³, 2.29·10⁻⁷, λ ≤ 2/5 | yes | level 1 given R3 (γ_u = 1.097·10⁻⁶); R3 by level 2 | none |
| Theorem 1.9(b) | D ∈ (7/18, ½), h_AK ∈ C³, 1.87·10⁻⁹ | yes (F5) | level 1 given R3 (8.97·10⁻⁹) | none |
| Lemma 7.1 | key identity | yes | level 1 | none |
| after Lemma 7.1 | rotation interpretation | yes | no | (†) |
| Lemma 7.2 | endpoint maps, δ̄, κ_t, c_τ | yes | no | (†) |
| Theorem 7.3 | tame bound, C_N ≤ 5.9276 | yes (5.92751) | level 1 (C_N ≤ 4.0788, implies it) | none |
| Remark 7.4 | blind constants, cancellation | no | level 1 | (†) |
| Proposition 7.5 | C_L(0.091) ≤ 4478.3 | yes (4478.21) | level 2 (1016.58, implies it; given the hint) | none |
| Remark 7.6(i) | order κ⁻² optimal; ≥ 6/κ² | yes (order) | level 2 (exact form, 724.85) | exact form (†) |
| Remark 7.6(ii) | 36.95κ⁻²(1 + O(κ²)) | yes | no | (†) |
| Remark 7.6(iii) | level-2 route, 1016.58, 9.557/κ² | no | level 2 | (†) |
| Lemma 7.7 | (E3″), (E4″), e-constants | yes | no (own two-scale forms) | (†) |
| Proposition 7.8 | two-scale step | yes | level 1 (other constants) | constants (†) |
| Remark 7.9(i)–(ii) | 193.2, 79.6; (T1) constants | yes | no | (†) |
| Remark 7.9(iii) | blind constants | no | level 1 | (†) |
| §7.6 | B_<, B_>, K_Σ, entries of γ_u, Γ′, 0.349067 | yes (F1, F2) | level 1 (own chain) | none |
| §7.6 | choice of κ; γ_u at κ = 0.02–0.08 | no (only the write-up's script) | no | none; the paper says in words that neither checked it and that it is not used in the proofs |
| §7.6 | blind γ_u = 1.097·10⁻⁶, γ_u′ = 8.97·10⁻⁹ | no | level 1 | (†) |
| §1.3 | 1.87·10⁻⁹ beats 3.3·10⁻⁶(½ − D) iff ½ − D < 5.6·10⁻⁴ | no | no | (‡) |
| §1.3 | Corollaries 1.6, 1.7 with m = 3 and C³ | no | no | (‡) |
| after Problem 8.4 | C³ convergence suffices | no | no | (‡) |
| §8.6 | blind C_N ≤ 4.0788 | no | level 1 | (†) |

## Version 5: code
Eight files added to `code/`, byte for byte from `targets/flotation-homothety/`. The blind reconstruction's pair was
renamed (`constants_E.py` → `constants_blind_E.py`, `constants_E_output.txt` → `constants_blind_E_output.txt`) because
the write-up's script has the same name; the content is unchanged.

| File in `code/` | md5 | Bytes | Source | Paper |
|---|---|---|---|---|
| `constants_E.py` | 3714d17cb9e49a3b251b8e71ab13fbef | 10 991 | `code_E/constants_E.py` (write-up) | Table 3, §7.6, §7.7 |
| `constants_E_output.txt` | 5d2ca35752e8b6e54322afc17bb4381c | 3 820 | `code_E/` | ends with "all checks passed" |
| `constants_hostile_E.py` | c5913af295dc178b1124e6194e8200ef | 16 401 | `code_hostile_E/` (hostile audit) | independent enclosures, §1.9, §7.7 |
| `constants_hostile_E_output.txt` | d46bb24b178df713821b613e189d8fb4 | 9 911 | `code_hostile_E/` | "86 OK, 3 FAIL" (the FAILs are F1, F2) |
| `constants_blind_E.py` | 5f1eaa6b6067d1f059f041b8f3200df1 | 5 622 | `code_blind_E/constants_E.py` (level-1 blind; renamed) | Remarks 7.4, 7.9(iii); blind γ_u |
| `constants_blind_E_output.txt` | 259ad2b19d3fe74d5aeefd58ad87ed84 | 1 568 | `code_blind_E/constants_E_output.txt` (renamed) | |
| `certify.py` | c91766cac4b4ecff4cd372bb00f35349 | 7 970 | `code_blind_E2/` (level-2 blind) | Remark 7.6(i), (iii) |
| `certify_output.txt` | 2615c5786143e301802aed3f6e2cd47e | 1 896 | `code_blind_E2/` | C_L(0.091) ≤ 1016.5737; 724.8502 |

- Reruns (2026-12-10 12:36:08–12:36:18 UTC): each script was run twice from fresh copies in /tmp, once from copies of the
  source folders and once from a copy of `code/`. One thread (every thread-count variable set to 1), 15-minute limit.
  - Every run exited 0 with empty standard error, and every output was byte-identical to the recorded file.
  - Wall-clock times (source copy, `code/` copy): `constants_E.py` 0.21 s, 0.20 s; `constants_hostile_E.py` 0.15 s,
    0.14 s; `constants_blind_E.py` 0.07 s, 0.07 s; `certify.py` 4.80 s, 4.50 s.
  - Python 3.12.3, mpmath 1.3.0, numpy 2.5.5, python-flint 0.9.0.
  - `constants_E.py` writes its own output file; the other three were run as `python3 X.py > X_output.txt`.
- `code/README.md`: md5 1231974a41170b4675401034dd98046a (14 084 bytes; version 4: 6e7b558e262fa806e4feb3e5f0b41977,
  9 769 bytes). It has a new section "Scripts added in version 5 (Section 7)" with the table, the FAIL lines, the closed
  form in `certify.py`, the commands, the rerun record and the script-to-paper notation, and its version-4 and
  version-3 references are renumbered (Section 7 → 8).
- `code/` now has 38 files; the largest is 16 401 bytes, so every file is under 1 MB.

## Version 5: items for the paper auditors
1. Rounding. `constants_E_output.txt` prints γ_u ≥ 2.299350e-07 and λ ≤ 0.349066, rounded to nearest. The paper uses
   2.2993·10⁻⁷ and 0.349067 (F1, F2), and §7.7 explains this. The hostile output's "86 OK, 3 FAIL" is expected: the three
   FAIL lines are the write-up's 2.29935·10⁻⁷ and 0.349066.
2. Constants used. The main statements use the write-up's constants as re-enclosed by the hostile audit (C_N ≤ 5.9276,
   C_L(0.091) ≤ 4478.3, γ_u = 2.29·10⁻⁷, γ_u′ = 1.87·10⁻⁹). The better blind constants (C_N ≤ 4.0788, C_L(0.091) ≤ 1016.58)
   are (†) remarks with attribution. γ_u was not recomputed with 1016.58: no new constant computations were run, per the
   owner directive in ROLES.md.
3. One-pass items. Please check that the (†) list in the table above, and the rule of §1.7 for "checked by both", are
   right. In particular: C_N and C_L count as checked by both because the blind constants are smaller; the blind γ_u
   chain used the write-up's C_L = 4478.3, which the level-2 blind implies; Lemma 7.2, Lemma 7.7 and the constants of
   Proposition 7.8 are (†). The choice of κ and the values of γ_u at κ = 0.02–0.08 (end of §7.6) were computed only by
   the write-up's script and checked by neither verification. They fit neither marker, so the paper says this in words
   (they are not used in any proof).
4. Independence. The level-2 blind reconstruction was given the strategy of Proposition 7.5 as a hint, so its check is
   less independent; §1.9 says so.
5. Range of (T2b). Proposition 7.5 holds only for λ ≤ sin(κ/16) ≈ 5.69·10⁻³. The case sin(κ/16) < λ ≤ 2/5 uses
   Proposition 6.8 (the entry Γ₃λ₁ of γ_u). Remark 8.7 is kept for the record, with corrected first sentences.
6. (‡) additions:
   - the comparison 1.87·10⁻⁹ > 3.3·10⁻⁶(½ − D) for ½ − D < 5.6·10⁻⁴ (1.87/3.3·10⁻³ = 5.67·10⁻⁴);
   - Corollaries 1.6 and 1.7 with m = 3 and C³ (same proofs, with Theorem 1.9(b) in place of Theorem 1.5(b); for
     Corollary 1.7, [ANRSY] needs only Hausdorff closeness);
   - "convergence in C³ suffices" after Problem 8.4.
7. Title. Check that "uniform local rigidity in C³ and C² limits" is accurate and not overstated.
8. Transcriptions. The formulas of Lemma 7.2 (c_τ, κ_t, the bound for b_σ″), the n-constants of Proposition 7.5 and
   the a- and e-constants of Lemma 7.7 were transcribed from `constructor_E.md`. The writer re-derived the steps of
   Theorem 7.3, the n-formulas, Lemma 7.7 and §7.6, but did not re-run any computation beyond the four scripts.
9. No λ₀ = ½ claim: Theorem 1.9(b) is stated for D > 7/18 only, as in the write-up.
10. Renamed file: `code/constants_blind_E.py` is `code_blind_E/constants_E.py` (identical md5).
11. Question (Q) and uniform C² remain open; the abstract, §1.6, §1.9 and §8.7 say so.

# **VERSION 4 FINAL** (2026-12-10 12:15 UTC): both v4 paper audits confirmed revision 1 (PASS, PASS); `main.tex` md5 `a78f135889d70d07a6a28940eb13450e`,
# `main.pdf` md5 `27c3f5808cfad4a59069230fea7f9b96`, 37 pages; main.pdf committed.

## Version 4, revision 1 (coordinator, 2026-12-10 12:09 UTC) — confirmed by both v4 auditors (PASS, PASS)

Both v4 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v4.md`: fixes 1a, 1b, 2, 3a–3c; audit 2 `AUDIT_paper_2_v4.md`: R1–R7); no mathematical error.
Revision 1 = 11 exact replacements (each Old occurred once), merging both audits: Lemma 6.4 rounding caveat for both λ₀ (audit 1 1a = audit 2 R6; audit 1's
wording); Table 2 caption (audit 1 1b = audit 2 R7; audit 1's wording, with the C_A′ ≤ 100.7514 example and Γ₃, γ₃, γ₂ unaffected); §1.8 blind bullet (audit 1 fix 2:
the order λ cannot be improved to λ²; Prop. 6.8 for λ₀ = 2/5 with Γ₃ = 2.58·10⁻⁴); markers after Problem 7.6 (audit 1 3a–3c); abstract, §1.3 and §1.8 now say
that (T1) and (T2b) of Remark 7.7 were only sketched (audit 2 R1–R3; R2 and R4 are in §1.3, l. 165); the quadratic-level obstruction is described as heuristic in §1.3 and at the opening of
Section 6 (audit 2 R4–R5). STATUS: the description of hostile fix m1 corrected (the hostile called the linearisation, not the quadratic part, 'only C¹').
`main.tex` md5 `a78f135889d70d07a6a28940eb13450e`; `main.pdf` md5 `27c3f5808cfad4a59069230fea7f9b96`, **37 pages**; four pdflatex passes in
`/tmp/flot_v4_rev1_120853`: 0 errors, 0 warnings, 0 overfull or underfull boxes, no undefined references, no '??'.

# Status — paper/flotation-homothety

# Version 4

**Version 4: written, not yet audited** (2026-12-10, started 11:03 UTC and finished 11:41 UTC by the system clock).
`main.tex` md5 21a9479bf3dfbb3d61e4827e45dfe361 (1557 lines, 201 979 bytes); `main.pdf` md5
fcd99a9bac240cb8d342745ec52d3221 (734 022 bytes); **36 pp.** It replaces version 3 (FINAL; `main.tex`
abbcc99a2476c24970b0ffb612e66b9b, `main.pdf` dda3b16f1dc5921607d0362f96b3a06b, 27 pp.) in place.

The writer performed no git write operations. Only read-only git commands were used, such as `git show` to extract the
version-3 `main.tex` into /tmp. Files were written only inside `paper/flotation-homothety/`: `main.tex`, `main.pdf`,
this file and `code/`. Nothing under `targets/`, no `AUDIT_paper_*.md` and no `code_audit*` folder was changed.
Everything below the heading "# Version 1" is the earlier record, unchanged. Before this part was added the file had
1028 lines and md5 31ff1f1f8a59a68cbf3749f3f66a374c; the only change to the earlier record is that heading line.

## Version 4: files and build
- Unchanged from version 3:
  - the title and the running head;
  - `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`;
  - the mandated acknowledgment line, now l. 1497 of `main.tex`. It occurs once in `main.tex` and once in the PDF
    text.
- Build (pdfTeX 1.40.25, TeX Live 2023):
  - four passes of `timeout 600 nice -n 10 pdflatex -interaction=nonstopmode main.tex` in a fresh /tmp directory, with
    `SOURCE_DATE_EPOCH=1796902620` (2026-12-10 11:37:00 UTC, the PDF's CreationDate) and `FORCE_SOURCE_DATE=1`;
  - only `main.pdf` was copied back, so there are no auxiliary files in the paper directory.
  - All four passes exit 0. The log has no errors, no warnings, no undefined references or citations, no over- or
    underfull boxes and no rerun request. The PDF text (from pdftotext) contains no "??".
  - A second build in another fresh directory with the same epoch gives the same md5.
  - `pdfinfo`: Title unchanged; Author "Curated by Paata Ivanisvili"; Subject, Keywords, Creator and Producer empty.
  - Intermediate builds had four overfull boxes (4–78pt): Table 2, the displays for ξ₃′ (Lemma 6.4) and for 𝓑_λ
    (Lemma 6.9), and one sentence of Proposition 6.10(iv). Splitting rows and displays, `\tabcolsep` 4pt in Table 2
    and rephrasing removed them.
- Bibliography: seventeen inline items, so no bibtex run. One item is new: [Sh], a recorded lecture, cited by its DOI.
  In [RMS] the repository URL is replaced by "eprint 997132", so the paper has no URLs other than DOI links in
  citations.
- Name search: a case-insensitive search of `main.tex`, the PDF text, the new files in `code/` and this part, for names
  of companies, labs, products or software agents and for e-mail addresses and URLs.
  - In the paper it finds only the mandated acknowledgment line and DOI links.
  - Nothing is found in the new code files. Tool names were also removed from §5.10 ("in interval arithmetic with
    outward rounding", "by symbolic computation").
  - In this part the only hit is the phrase "software agents" in this description. This part does not quote the
    acknowledgment line.
- `code/`: see "Version 4: code" below.

## Version 4: sources
All in `targets/flotation-homothety/`, except `targets/ROLES.md` (md5 19bba85be9265b89591eacf5ef1875fc):

| File | md5 | Used for |
|---|---|---|
| `AUDIT.md` | 0708457cdaa42ff6437871befcef3e20 | "Fourth pass" and "Coordinator's verdict, fourth pass" (10:33 PT): what is verified, the incremental novelty, N123 stays PARTIAL |
| `constructor_D.md` | 2d8395a401d69e3d7c1f7eafe53a6ae1 | statements, proofs and constants of Section 6; §8 for Remark 7.7 and Problem 7.6 |
| `audit_hostile_D.md` | e24702d5a7ce61b63983f12a1427ebb7 | VALID WITH FIXES, no fatal or serious issue; eight minor fixes m1–m8, all applied (m1 and m8 with corrections, see below) |
| `blind_statements_D.md` | d44a325df7f5c80eb7c0160123e001ed | what the blind reconstruction saw (§1.8 of the paper) |
| `blind_reconstruction_D.md` | bd7c0120e3c49a7be31d11310638d6c4 | Lemma 6.5, the explicit bounds of Proposition 6.6, the (†) constants |
| `NOTE.md` | 29a5293a360062e12df2ea1b586bfaa8 | the fourth-pass note |
| `code_D/`, `code_blind_D/`, `code_hostile_D/` | see "Version 4: code" | copied to `code/` |

## Version 4: statements and their verification
Markers in the paper (§1.7): (†) checked by only one of the two fourth-pass verifications; (‡) written for the paper and
checked by neither; [numerical] numerical evidence only. They are used only in the version-4 material.

| Paper | Content | Hostile audit | Blind reconstruction | Marker |
|---|---|---|---|---|
| Theorem 1.8(a) | C³, 3.3·10⁻⁶(½ − D), D ∈ (7/18, ½) | yes (thresholds re-enclosed) | yes (proved with 5.3·10⁻⁶) | none |
| Theorem 1.8(a), better constant | 5.3·10⁻⁶ | no | yes | (†) |
| Theorem 1.8(b) | C², 1.37·10⁻³(½ − D)² | yes | yes (proved with 1.5·10⁻³) | none |
| Theorem 1.8(b), better constant | 1.5·10⁻³ | no | yes | (†) |
| Theorem 1.8(c) | D ∈ (0.348, ½), 1.59·10⁻⁶, 1.14·10⁻³ | yes | no | (†) |
| §6 introduction | C⁴ enters only through (E3), (E4) | yes | yes (R1) | none |
| Lemma 6.1 | chord identities (i)–(v) | yes (symbolic) | no | (†) |
| after Lemma 6.1 | midpoint-property reading of Lemma 6.1(iv) | no | no | (‡) |
| after Lemma 6.1 | F ∈ C³ when h ∈ C³ (fix m1) | yes | no | (†) |
| Lemma 6.2 | second-order identities, 𝓡 | yes (symbolic) | no | (†) |
| Lemma 6.3 | w₀ ≤ 2.6058, 3.0451 | yes (intervals) | no | (†) |
| Lemma 6.4 | (E3′), (E4′) with 1.6348/1.7023 and 2.0027/3.1634 | yes (intervals) | yes (better constants) | none; the constants 0.6357/0.9770 and 0.8477/1.7423 (†) |
| Lemma 6.5 | once-integrated form | no | yes | (†) |
| Proposition 6.6 | order λ sharp, 0.1215λ and 0.0139λ | no | yes | (†) |
| after Proposition 6.6 | asymptotic ratios 1/π and 2(π²/6 − 1)/π³, from the linearised computation of Remark 7.5 (version-3 material) | – | – | none |
| after Proposition 6.6 | 𝓔 − Ψ₂ need not be C² when f ∈ C³ | no | yes | (†) |
| Proposition 6.7 | C′_A ≤ 100.75 (λ₀ = 2/5), 174.59 (λ₀ = ½) | yes (100.05, 173.30) | yes (72.33, 123.18) | none; 72.33 and 123.18 (†) |
| Proposition 6.8 | Γ₃ = 2.58·10⁻⁴ (λ₀ = 2/5) | yes | yes (3.5·10⁻⁴) | none |
| Proposition 6.8, other cases | Γ₃ = 3.5·10⁻⁴; Γ₃ = 1.244·10⁻⁴ for λ₀ = ½ | the second | the first | (†) |
| §6.3 | C₂(0.01) ≤ 46.50, C₃(0.01) ≤ 122.24, monotonicity in η | yes (incl. a proof of monotonicity) | yes | none |
| §6.3 | C₂(1.9·10⁻⁵) ≤ 41.384, C₃(6·10⁻⁷) ≤ 102.772 | no | yes | (†) |
| Lemma 6.9 | bilinear symbol 𝔟_{j,l}, 𝔟_{2,2} = m₄ | yes (symbolic) | no | (†) |
| after Lemma 6.9 | λ → 0 limit, ellipse check with ⅛ (fix m3), size bound | yes | no | (†) |
| Proposition 6.10(i)–(iii) | obstruction | yes | no | (†) |
| Proposition 6.10(iv) | table values, relative errors 4.6·10⁻⁷, 8.7·10⁻⁶ | – | – | (†) [numerical] |
| after Proposition 6.10 | interpretation, labelled heuristic (fix m5) | – | – | not proved |
| Problem 7.6 | tame estimate (T2a′) | – | – | open |
| after Problem 7.6 | coefficient-wise bound | yes | no | (†) |
| after Problem 7.6 | slaving test, max ratio 0.2127 in 40 cases, 35 round-off-controlled cases to 4.3·10⁻³ | – | – | [numerical] |
| Remark 7.7 | conditional route (T1), (T2a), (T2b) ⇒ uniform C³ rigidity | yes (the implication) | no | (†); (T1), (T2b) only sketched |
| §1.5 | the abstract of the lecture [Sh] | no | no | (‡) |

## Version 4: what changed and where
- Abstract: sentences on Theorem 1.8 (explicit shrinking neighbourhoods in C³ and C², incremental with respect to
  [ANRSY], the loss of one factor λ, the open tame estimate); the open-problem sentence now asks for a neighbourhood
  that does not shrink as D → ½.
- §1.3: Theorem 1.8 and a paragraph on its proof, its relation to [ANRSY, Theorem 1.1] and Problems 7.4, 7.6.
- §1.4: a paragraph on the idea of the C³ proof (chord identities, Lemmas 6.1, 6.2, 6.4).
- §1.5: a paragraph on novelty: Theorem 1.8 is incremental; qualitative local rigidity in C² and C³ at fixed D is known
  from [ANRSY, Theorem 1.1]; new are the explicit neighbourhoods; Theorem 1.8(b) is a direct consequence of
  Proposition 5.12; the lecture [Sh] on the body of buoyancy (‡).
- §1.6: scope updated (Theorem 1.8; Problems 7.4, 7.6; Remarks 7.5, 7.7; the numerical items of Section 6 and 7).
- §1.7: "four passes"; the fourth pass and what it gave; "The first three versions of this paper were also read by two
  independent auditors each"; the paragraph explaining the markers.
- §1.8 (new) "Results added in version 4": the hostile audit (what it re-derived and re-enclosed, its verdict and the
  eight fixes), the blind reconstruction (what it saw and proved), which items were checked by both or by one, and the
  incremental novelty.
- §1.9 (was §1.8) Organisation: mentions Section 6 and §6.5.
- §5.10: tool names removed.
- Section 6 (new) "Local rigidity below C⁴": §6.1 Lemmas 6.1–6.3 and two unnumbered paragraphs; §6.2 Lemma 6.4, Lemma 6.5,
  Proposition 6.6 and a paragraph; §6.3 Propositions 6.7, 6.8, the paragraph on C_M(η*), the proof of Theorem 1.8 and
  Table 2; §6.4 Lemma 6.9, a paragraph, Proposition 6.10 and the heuristic interpretation; §6.5 the five scripts.
- Section 7 (was Section 6): after Problem 7.4, a sentence noting that Theorem 1.8's neighbourhoods shrink; in Remark 7.5
  the heuristic part that is now proved is replaced by references to Lemma 6.4 and Propositions 6.6, 6.7, and the
  two-scale sentence refers to Remark 7.7; new Problem 7.6 with the paragraph of evidence; new Remark 7.7; the final
  summary sentence.
- Bibliography: [Sh] added; [RMS] URL replaced by "eprint 997132".

## Version 4: numbering map
- Version 3 → version 4: Section 6 → Section 7; §6.1–§6.4 → §7.1–§7.4; Remarks 6.1, 6.2 → 7.1, 7.2; Problems 6.3, 6.4
  → 7.3, 7.4; Remark 6.5 → 7.5; §1.8 → §1.9. Sections 1–5 and their statements keep their numbers; Theorem 1.8 is new
  and follows Corollary 1.7.
- `constructor_D.md` → paper: Lemma D.1 → the introduction of Section 6; Lemma D.2 → Lemma 6.1 and the paragraph after
  it; Lemma D.3 → Lemma 6.2; Lemmas D.4–D.6 → Lemmas 6.3 and 6.4; Proposition D.7 → Proposition 6.7; Theorem D.8 →
  Proposition 6.8 and Theorem 1.8(a); Theorem D.9 → Theorem 1.8(b) (its normalised part is Proposition 5.12);
  the λ₀ = ½ versions → Theorem 1.8(c) and the λ₀ = ½ case of Proposition 6.8; Lemma D.10 → Lemma 6.9;
  Proposition D.11 → Proposition 6.10; Theorem D.12 → Remark 7.7; (T2a′) → Problem 7.6.
- `blind_reconstruction_D.md` → paper: R1 → the introduction of Section 6; R2 → Lemma 6.5, Proposition 6.6 and the
  (†) constants of Lemma 6.4; R3 → the (†) constants of Propositions 6.7, 6.8 and Theorem 1.8(a); R4 → the (†)
  constant of Theorem 1.8(b).

## Version 4: hostile-audit fixes (`audit_hostile_D.md`), all applied
- m1: Φ₀(K) = F is C³ when h ∈ C³ (Lemma D.2's corollary said only C²). Applied in the (†) paragraph after Lemma 6.1
  and in the sentence after Problem 7.6. **Correction:** the audit's suggested text says L₀f = f + (f + f″)(· + π/2)
  and that this linearisation is "only C¹"; by Lemma 5.4(c), L₀f = f + f(· + π/2), which is C³ (the audit's remark on the quadratic part, whose third derivative contains f′f⁗, is right and was used). Only the correct part was used:
  F ∈ C³, and the quadratic part f·f(· + π/2) − ½f′(· + π/2)² has a third derivative containing (f′f⁗)(· + π/2), so
  it is not tame in C³.
- m2: the three bounds for Γ′ in the proof of Theorem 1.8 are rounded up (4.49·10⁻⁵, 7.87·10⁻⁴, 1.23·10⁻³; the
  (†) bullets 6.2·10⁻⁵, 7.9·10⁻⁴; part (c) 2.96·10⁻⁵).
- m3: the factor ⅛ in the ellipse-family check after Lemma 6.9.
- m4: the matching upper bounds in Proposition 6.10(ii).
- m5: the interpretation after Proposition 6.10 is labelled "Heuristic interpretation (not proved)".
- m6: γ_u ≤ η₁ added in Remark 7.7.
- m7: Theorem 1.8(b) is presented as a direct consequence of Proposition 5.12 (§1.3, §1.5).
- m8: the lecture [Sh] is mentioned in §1.5. **Correction:** the audit calls the DOI 10.14288/1.0452427 a thesis; its
  metadata describe a recorded lecture by V. Shaw (2026), so it is cited as a lecture, and the sentence that reports its
  abstract is marked (‡).

## Version 4: items flagged for the paper audits
1. The m1 and m8 corrections above.
2. ξ₃′ ≤ 15.9295 for λ₀ = 2/5 (Lemma 6.4, Table 2) is computed from the unrounded enclosures; adding the rounded table
   entries 4.2245 + 1.5011 + 9.2884/S₋ gives 15.92954, which rounds up to 15.9296. The paper says "computed from the
   unrounded enclosures"; the hostile audit's own enclosure is 15.6724, and C′_E3, C′_E4 have ample margin.
3. Rounding in the proof of Theorem 1.8. With R/r and r/R evaluated at the rounded-up Γ′ (fix m2), I recomputed every
   printed bound in 30-digit arithmetic and loosened six that were rounded to nearest: λ-bounds 0.34915 → 0.34916
   ((a), (†) constants), 0.35017 → 0.35018 ((b), (†) constants), 0.47987 → 0.47988 ((c), C²); 0.025317 → 0.025318;
   the middle terms of two chains 6.3750·10⁻² → 6.3749·10⁻² ((b)) and 5.3094·10⁻² → 5.3091·10⁻² ((c), C²). All
   conditions still hold with margin (for instance C₂γ = 5.3010·10⁻² against 5.3091·10⁻²). The sentence before the
   list now says that R/r is evaluated at the stated upper bound for Γ′. Recomputed values: (a) 0.3491285, 4.0519267·10⁻⁴;
   (a, †) 0.3491524, 3.4684745·10⁻⁴; (b) 0.3501664, 6.3749794·10⁻²; (b, †) 0.3501706, 0.02531796; (c, C³) 0.4775786,
   1.9538393·10⁻⁴; (c, C²) 0.4798773, 5.3091625·10⁻².
4. Proposition 6.8 for λ₀ = ½: the blind reconstruction's C′_A ≤ 123.18 (and its script's Γ₃ ≥ 1.764·10⁻⁴) implies
   the case Γ₃ = 1.244·10⁻⁴, but the blind write-up does not state it; the paper counts it as hostile-only and says so
   in §1.8.
5. The paragraph after Proposition 6.6 no longer quotes the blind reconstruction's numerical suprema (0.309–0.314 and
   0.0435–0.0471), because `code_blind_D/numeric_checks.py` is not in `code/`. No statement depends on it.
6. Remark 7.7 is conditional: (T1) and (T2b) are only sketched (constants not computed), and Problem 7.6 is open. The
   implication was checked by the hostile audit only.
7. Problem 7.6's evidence: the coefficient-wise bound (†) does not give the supremum-norm bound; the slaving test is
   numerical (in 5 of the 40 cases round-off was not controlled, so the nonlinear comparison uses 35 cases).
8. The (‡) items: the midpoint-property paragraph after Lemma 6.1, and the description of [Sh] in §1.5.
9. §1.7 says "The first three versions of this paper were also read by two independent auditors each."; version 4
   has not been audited.
10. During this work `targets/flotation-homothety/constructor_E.md` and `code_E/` appeared (written by another process).
    They were not read and are not used; version 4 contains the fourth pass only.

## Version 4: code (`code/`)
Five scripts and their recorded outputs were added, copied byte for byte from `targets/flotation-homothety/` (md5s
checked against the sources); `README.md` was updated (version-4 table, commands, run times; version-3 references
renumbered). All other files in `code/` are unchanged. Every file in `code/` is below 17 kB.

| File | Source | md5 | Bytes |
|---|---|---|---|
| `constants_D.py` | `code_D/` | c5e3169e679a349e926f79056ef2aa3d | 12437 |
| `constants_D_output.txt` | `code_D/` | 27579a6b77745f9b997d863c955f40ae | 3619 |
| `intervals_D.py` | `code_hostile_D/` | eff57a3e46994eb986210712676d493f | 10657 |
| `intervals_D_output.txt` | `code_hostile_D/` | eeb3db9c98cbb3e363a53e177203d643 | 4569 |
| `constants_interval.py` | `code_blind_D/` | a3326405f791a5ea6d06c5201bb483d4 | 15533 |
| `constants_interval_output.txt` | `code_blind_D/` | 23d75f7c1a0a6326847e226e5a801d46 | 6588 |
| `bilinear_D.py` | `code_D/` | 4909f4c865c8cc0e9a738efa4b2a5437 | 5336 |
| `bilinear_D_output.txt` | `code_D/` | 3ea2842a07e8710ccb2e1d56b6624f11 | 2985 |
| `slaving_D.py` | `code_D/` | c4ec5cea083fabbacfff30e39bb39d52 | 6267 |
| `slaving_D_output.txt` | `code_D/` | 9e563dc39b7fd3c4aae6ac8009ece916 | 7465 |
| `README.md` | updated | 6e7b558e262fa806e4feb3e5f0b41977 | 9769 |

- `nb.py` (md5 e43b6584b6c5cb3645de441522a7b8aa) is identical to `code_B/nb.py`; `bilinear_D.py` and `slaving_D.py`
  insert `../code_B` into the import path and, run from `code/`, import `nb.py` from `code/`.
- Reruns, 2026-12-10: each script was run twice from a fresh /tmp copy with one thread (every thread-count environment
  variable of the numerical libraries set to 1; the first rerun also pinned to one CPU) and `timeout 900`: once from
  copies of the source folders containing only the script (and `nb.py`), once from a copy of `code/`. Each script
  writes its own `*_output.txt` and prints the same text. In both reruns the file written by the script was
  byte-identical to the recorded output, and every run exited 0. Wall-clock times (source copy, `code/` copy):

| Script | Times | Result |
|---|---|---|
| `constants_D.py` | 0.33 s, 0.32 s | "all checks passed" |
| `intervals_D.py` | 6.00 s, 6.21 s | "all independent checks passed: True" |
| `constants_interval.py` | 0.73 s, 0.75 s | 23 checks, all [OK] |
| `bilinear_D.py` | 0.31 s, 0.30 s | numerical only (Lemma 6.9 check, Proposition 6.10(iv)) |
| `slaving_D.py` | 28.90 s, 28.52 s | numerical only (max ratio 0.2127) |

- Not copied: `code_D/e3e4_check_D.py` (a floating-point check of Lemma 6.4, rerun with identical output but not cited),
  `code_blind_D/numeric_checks.py` and `code_hostile_D/symbolic_D.py` (not cited in the paper).

## Version 4: status
Written, not yet audited. Two paper audits of version 4 are needed. N123 stays PARTIAL; uniform C³ and C² rigidity
(Problems 7.4, 7.6) remain open.

# Version 1

Written 2026-12-08. Version 1 was finished at 17:07 UTC and revision 1 at 17:46 UTC, by the system clock (see
`REVISIONS.md`). The writer performed no git write operations; only the read-only `status`, `log`, `show`, `diff`,
`ls-files` and `check-ignore` were used.

- Target: flotation-homothety (P144-Q1; problem N123, `problems/N123-restricted-versions-of-the-homothety-conjecture/`).
  - Source: M. A. Alfonseca, F. Nazarov, D. Ryabogin, A. Stancu and V. Yaskin, *Two results on the homothety conjecture for
    convex bodies of flotation on the plane*, Rev. Un. Mat. Argentina 69 (2026), no. 1, 93–108, doi:10.33044/revuma.5089
    ([ANRSY]; journal version, published online 9 December 2025). Text checked in `data/pdf/P144.txt`.
  - §1.1 quotes the question verbatim from [ANRSY, p. 94] (lines 63–70 of `P144.txt`, from "The homothety conjecture in R²
    says" to "and/or λ."). The quote is followed by "Here [5] is [SW2] in our list"; [5] of [ANRSY] is Schütt–Werner 1994.
  - Also taken from the journal version and checked there:
    - the definitions of body, W^±, t(θ) and K^D, and K^D = ∅ for D ∈ (½, 1) (pp. 93–94);
    - K_δ = K^D (p. 94);
    - Theorems 1.1 and 1.2 (p. 94), quoted;
    - c(α) = min_{k≥4 even}(cos α − sin(kα)/(k sin α))² (p. 101, line 501);
    - the multiplier μ_k(α) of the quasi-differential of F_α(ρ) = cos α ρ − ρ_δ (p. 103, lines 606–610).
- Answer and scope, as in the coordinator's verdict in `targets/flotation-homothety/AUDIT.md` (2026-12-08 07:48 PT):
  **N123 is PARTIAL.**
  - Proved: C² limits, after linear normalisation, of origin-symmetric solutions of K^D = λK with D → ½ are ellipses
    (Theorem 1.1), with Corollaries 1.2–1.4.
  - Open:
    - the symmetric case for a single D without closeness to the disc (Question (Q));
    - local rigidity near ellipses uniform as D → ½ (Problem 6.3, the constructor's Lemma L*);
    - solutions with non-smooth Radon limits, such as the affine-regular hexagon.
  - The abstract (last sentence), §1.6 (Scope) and §6.5 (first and last paragraphs) say this. The numerics of §6.4 are
    evidence only, and §1.6 and §6.4 say so.
- Paper: `main.tex` / `main.pdf`, **13 pp.**
  - Title: "Symmetric planar bodies homothetic to their convex bodies of flotation: C² limits as the density tends to one
    half are ellipses". Running head: "Symmetric flotation homotheties near density one half".
  - **md5 (revision 1): `main.tex` fc13e059a9ea1c62dd4c1ab99892e919 (607 lines); `main.pdf`
    0e79ef47eaa0e0cfceb559ba99c8df5d.**
  - The audited version 1 had `main.tex` 4e5ed65a249a6401f3552b3717a6ce6a and `main.pdf` 487fa72627ae46d7a65dc917c5d7dd69,
    also 13 pp.
  - Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (amsart), with no affiliation, address or e-mail.
    `\NoCaseChange` is the LaTeX kernel command (defined in `latex.ltx`), as in the companion, so no local definition is
    needed.
  - PDF metadata:
    - Title is the title above (`C\texttwosuperior{}` in `pdftitle` gives "C²");
    - Author is "Curated by Paata Ivanisvili";
    - Subject, Keywords, Creator and Producer are empty;
    - `\pdfsuppressptexinfo=-1`.
  - The preamble is that of `paper/flotation-continuum/main.tex` (hyperref with `hidelinks`), plus this paper's macros.
  - Build (pdfTeX 1.40.25, TeX Live 2023):
    - revision 1: four pdflatex passes in /tmp with `SOURCE_DATE_EPOCH=1796751699` (2026-12-08 17:41:39 UTC, the PDF's
      CreationDate) and `FORCE_SOURCE_DATE=1`; version 1 used `SOURCE_DATE_EPOCH=1796748884`;
    - no warnings, no undefined references, no over- or underfull boxes;
    - two independent pinned builds give the same md5;
    - no auxiliary files in the directory.
  - The directory contains the writer's `main.tex`, `main.pdf`, `STATUS.md`, `REVISIONS.md` and `code/`. It also contains
    the auditors' `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `code_audit1/` and `code_audit2/`.
  - The only mention of companies or software agents is the required last line before the bibliography (unnumbered
    Acknowledgments subsection), in the required wording. A case-insensitive search of `main.tex`, the PDF text, `code/`,
    `REVISIONS.md` and this file for company, lab and product names finds nothing else; this file does not repeat the line.
- Companion: `paper/flotation-continuum/main.tex` (N124) is cited as [Iv]: "Curated by Paata Ivanisvili, *A continuous
  family of pairwise affinely non-equivalent planar bodies homothetic to their convex bodies of flotation*, companion
  preprint, 2026".
  - The bibliography entries [ANRSY], [BL], [SW1], [SW2], [St] and [WY] are copied verbatim from the companion.
  - So is the §1.1 sentence on the known results of [SW2], [St] and [WY]. The [FRSY] sentence after it is the writer's.
- Structure:
  - §1:
    - 1.1: definitions, the quote, known results, [ANRSY] Theorems 1.1–1.2 quoted, [Iv], Question (Q);
    - 1.2: the regime D → ½ and Radon bodies;
    - 1.3: Theorem 1.1 and Corollaries 1.2–1.4;
    - 1.4: idea of the proof;
    - 1.5: relation to earlier work (credits);
    - 1.6: Scope;
    - 1.7: organisation and conventions, including which versions of [ANRSY], [BMT], [FRSY] and [Za] the page and
      statement numbers refer to.
  - §2: Lemmas 2.1–2.2, Proposition 2.3 (planar Meyer–Reisner), Proposition 2.4 (reformulation), Remark 2.5,
    Proposition 2.6 (limits), Definition 2.7, Remark 2.8.
  - §3: (S1)–(S3), the class 𝒦 with (K1)–(K3), Lemmas 3.1–3.4.
  - §4: Lemma 4.1, Lemma 4.2, Remark 4.3, Lemma 4.4, Example 4.5.
  - §5: proofs of Theorem 1.1 and Corollaries 1.2–1.4.
  - §6:
    - 6.1: the heuristic solvability condition;
    - 6.2: Remark 6.1, on the multipliers of [ANRSY];
    - 6.3: Remark 6.2, the quadratic defect;
    - 6.4: numerical evidence;
    - 6.5: open problems, with Problem 6.3, and the scope restated.
- Sources in `targets/flotation-homothety/`: `NOTE.md`, `constructor_A.md` (statements and proofs), `audit_hostile.md`
  (fixes F1–F3, simplifications R1–R2, literature), `blind_reconstruction.md` (G1–G6, independent proofs and constants),
  and the coordinator's verdict in `AUDIT.md`. The script in `code/` is from `code_hostile/`.

## Main results (numbering of the compiled paper)
- **Theorem 1.1** (constructor's Theorem 9). Let K_n be origin-symmetric with K_n^{D_n} = λ_nK_n, D_n → ½. If, for some
  A_n ∈ GL(2), ‖h_{A_nK_n} − h_{K_0}‖_{C²} → 0 for a convex body K_0, then K_0 is an ellipse centred at the origin. No
  curvature hypothesis on K_0 (R2).
- **Corollary 1.2** (the hostile's "single-body corollary"). If K is origin-symmetric, h_K ∈ C², and K^{D_n} = λ_nK with
  D_n → ½, then K is an ellipse.
- **Corollary 1.3** (constructor's Corollary 10(a), with F2 and F3). For a non-elliptic origin-symmetric K_0 with
  h_{K_0} ∈ C², there exist η > 0 and ε > 0 such that no origin-symmetric solution with D ∈ (½ − ε, ½) is C²-η-close to
  K_0 modulo GL(2). In particular this holds for the smooth non-elliptic Radon bodies of Example 4.5, so the continuation
  route fails in the C² topology.
- **Corollary 1.4** (constructor's Corollary 10(b), compactness form). In the class rB ⊂ K ⊂ RB, ‖h_K‖_{C^{m,α}} ≤ M
  (m ≥ 2), solutions with D close to ½ are C^m-close to ellipses.

## Numbering map (constructor_A.md → paper)
| constructor_A.md | paper |
|---|---|
| Lemma 1(a) (0 < t_δ < h, t_δ(θ + π) = t_δ(θ)) | §2, text before Lemma 2.1 |
| Lemma 1(b) (planar Meyer–Reisner) | Lemmas 2.1, 2.2 and Proposition 2.3 (proof of blind G1) |
| Lemma 1(c) (reformulation) | Proposition 2.4 |
| Lemma 1(d) (midpoint characterization, "iff") | Remark 2.5: only the direction K^D = λK ⟹ midpoint λx(θ), via Proposition 2.3; not used. The constructor's formula for d/dθ A(θ, λh(θ)) and the converse are not included |
| Proposition 2 | Proposition 2.6 (blind G2 constants), Definition 2.7, Remark 2.8 |
| Lemma 3 | Lemma 3.1 (and (S1)–(S3), (K1)–(K3)) |
| Ψ₂ (§3) | (3.3) and Lemma 3.2 |
| Lemma 4 (expansion) | Lemma 3.3 (first claim only; the derivative estimate is not needed by R1) |
| "common modulus" (proof of Theorem 9) | Lemma 3.4 |
| Lemma 5(i) and the lower bound of Lemma 8 | Lemma 4.1 and (3.2) |
| Lemma 5(ii) (F ∈ C¹, F' = det(x, y')) | proof of Remark 6.2 |
| Lemma 5(iii) | Lemma 4.2(i)–(ii) |
| R2 (hostile) | Lemma 4.2(iii) |
| Lemma 7 | Lemma 4.2(iv)–(v) and Remark 4.3 |
| Lemma 6 (linearization) | §6.1 (heuristic, not used) |
| Lemma 8 (quadratic defect) | Remark 6.2 (not used) |
| Theorem 9, Step 6 (Hill equation) | Lemma 4.4 (Ermakov–Pinney, as in blind G6) |
| Theorem 9 | Theorem 1.1, proved in §5 (Steps 1–6) |
| Corollary 10(a), (b); single-body corollary | Corollaries 1.3, 1.4; Corollary 1.2 |
| §6 (Lyapunov–Schmidt picture, multipliers) | §6.1 and Remark 6.1 |
| Lemma L* (§7) | Problem 6.3 |
| Radon manifold, quarter-arc completion (§6) | Example 4.5 |
| §7 (what remains for (Q+)), item (i) | §1.6 and §6.5, reworded as suggested by the hostile audit |

The script `code/test_radon.py` prints the constructor's labels: "Lemma 5(iii)" is Lemma 4.2(i)–(ii), "Lemma 7" is
Lemma 4.2(iv)–(v) with Remark 4.3, and "Lemma 4" is Lemma 3.3.

## Fixes and simplifications, and where they are applied
- **F1** (Lemma 1(b), uniform slope bound in the approximation step): moot.
  - Proposition 2.3 is proved directly for every origin-symmetric convex body, by the reflected-cap argument of blind G1
    (Lemmas 2.1–2.2); there is no approximation step.
  - The fact behind F1 (ℓ(θ, ·) is even and concave, hence non-increasing on [0, h(θ)]) is stated at the start of §2 and
    used in Proposition 2.6(a).
- **F2**: Corollary 1.3 reads "There exist η > 0 and ε > 0 such that no origin-symmetric convex body K with K^D = λK for some
  D ∈ (½ − ε, ½) and λ > 0 satisfies h_{AK} ∈ C²(T) and ‖h_{AK} − h_{K_0}‖_{C²} < η for some A ∈ GL(2)". The false
  sentence "every C² neighbourhood …" does not appear.
- **F3**: "fails in the C² topology" appears in three places:
  - the abstract;
  - the last sentence of §1.2;
  - the paragraph after Corollary 1.3: "Thus the continuation route described in Section 1.2 fails in the C² topology
    (modulo GL(2)). Solutions that converge to K_0 only in a weaker topology are not excluded."
- **R1** (adopted, with proof):
  - Step 4 of the proof of Theorem 1.1 uses only Lemma 4.1 (F ≥ F∘ψ for every K ∈ 𝒦), and Step 5 the involution
    ψ_0∘ψ_0 = id + π (Lemma 4.2(ii)).
  - The sentence after the proof says that the quantitative form (Remark 6.2) is not needed.
  - §1.4 describes the proof this way.
- **R2** (adopted, with proof):
  - Theorem 1.1 assumes only h_{K_0} ∈ C², and the paragraph after it says so.
  - Step 2 obtains 𝗋_0 > 0 from Lemma 4.2(iii), 𝗋(θ)𝗋(ψ(θ)) = c|x(θ)|³/h(θ)³. This is proved for every Radon body with
    C² support function (flagged item 1).
  - Corollaries 1.2–1.4 assume only C² (respectively C^{m,α}) support functions.
- **Blind G1 note** ("the parenthetical needs λ ∈ (0, 1)"): Proposition 2.4 states "K^D = λK if and only if λ < 1 and …".
- **Hostile note on constructor §7** (the ℓ_p/ℓ_q curves have neither corners nor segments; suggested wording):
  - §1.6 and §6.5 say that the results say nothing about solutions whose normalised support functions are not precompact
    in C², nor about non-elliptic solutions that converge in C² to an ellipse. Since revision 1 (audit 1, Fix D, and
    audit 2, Fix 3), §6.5 says that the last case would be excluded by a positive answer to Problem 6.3 with m = 2.
  - The constructor's "corner ↔ flat piece" degeneration and "only remaining room" are not used.
  - See flagged item 12 for the description of the ℓ_p/ℓ_q curves.

## Contents and status of the results
"VERIFIED" means in the coordinator's verified list of `AUDIT.md` (hostile audit and blind reconstruction). "BEYOND" means
beyond that list; these items are flagged in the next section.

| Item | Statement | Source | Status |
|---|---|---|---|
| §1.1 | quote of [ANRSY, p. 94]; [ANRSY] Theorems 1.1, 1.2; known results ([SW2], [St], [WY]; [FRSY, Thm 5.2]) | `P144.txt`; companion wording ([SW2], [St], [WY]); FRSY arXiv text | checked against the sources |
| Thm. 1.1 | C² limits (mod GL(2)) of origin-symmetric solutions with D_n → ½ are ellipses; no curvature hypothesis on K_0 | constructor Thm 9 with R1, R2 | VERIFIED (hostile VALID; blind G6 VALID); NEW as far as we can tell |
| Cor. 1.2 | single body with h_K ∈ C² and D_n → ½ is an ellipse | hostile ("single-body corollary") | VERIFIED; NEW as far as we can tell |
| Cor. 1.3 | isolation in C² mod GL(2) of non-elliptic K_0 with h_{K_0} ∈ C² (F2); route fails in C² (F3) | constructor Cor 10(a) | VERIFIED WITH FIXES; NEW as far as we can tell |
| Cor. 1.4 | compactness form for C^{m,α}-bounded classes, m ≥ 2, conclusion in C^m | constructor Cor 10(b) | VERIFIED (compactness form); the general-m statement is BEYOND (item 5) |
| Lemmas 2.1, 2.2 | reflected cap stays in K; every half-plane through the chord midpoint cuts off ≥ δ | blind G1 | VERIFIED (blind G1) |
| Prop. 2.3 | h_{K_δ} = t_δ; chord midpoints in K_δ | constructor Lemma 1(b); blind G1 | KNOWN (Meyer–Reisner 1991); VERIFIED (F1 moot) |
| Prop. 2.4 | K^D = λK ⟺ λ < 1 and Φ_λ ≡ (½ − D)\|K\|/(2λ) | constructor Lemma 1(a), (c) | VERIFIED |
| Remark 2.5 | midpoint (Dupin) property, as used in [FRSY, proof of Thm 5.2] | constructor Lemma 1(d) | not used |
| Prop. 2.6 | (a) 0 ≤ Φ_0 − Φ_λ ≤ (λ/2)Φ_0 ≤ λR²/2 for every λ ∈ (0, 1]; (b) ‖Φ_0 − c‖ ≤ λR²/2, r²/2 ≤ c ≤ R², (r²/(πR²))λ ≤ ½ − D ≤ (2R²/(πr²))λ; (c) Hausdorff limits are Radon; (2.3) | constructor Prop 2, constants of blind G2 | KNOWN in substance (Zawalski 2025, §3.3); VERIFIED (blind G2); (c) with general r ≤ R and (2.3) are item 4 |
| Def. 2.7, Remark 2.8 | Radon bodies; JK = cK°; IK = 2JK; GL(2) invariance; ellipses and the hexagon; Radon curves | Zawalski; [BP], [Ra], [Day], [MS] | classical; the hexagon computation is item 11 |
| (S1)–(S3), (K1)–(K3) | support-function facts; the class 𝒦 | — | elementary |
| Lemma 3.1 | chord endpoints β_+, b; ∂_uβ_+, ∂_ub, ∂²_ub; sin(β_+ − θ) ≥ r/(2R) for \|u\| ≤ r/2 | constructor Lemma 3 | VERIFIED; the global form and the last bound are item 2 |
| Lemma 3.2 | Ψ_2 = h³∂²_uℓ(θ,0)/12 = −F³/(6(𝗋h³)∘ψ) | constructor §3 | VERIFIED |
| Lemma 3.3 | ‖Φ_λ − Φ_0 − λ²Ψ_2‖ ≤ (R³/6)λ²ω(Rλ) for λ ≤ r/(2R) | constructor Lemma 4, blind G3 reading and constant | VERIFIED (blind G3) |
| Lemma 3.4 | C²-convergent sequences: common class, F_n → F_0, ψ_n → ψ_0, Ψ_2 and Ψ_2∘ψ converge; explicit common ω | constructor (proof of Thm 9) | VERIFIED in substance; the explicit form is item 2 |
| Lemma 4.1 | F = max_{p∈K} det(y, p); F∘ψ ≤ F | constructor Lemma 5(i), Lemma 8 (lower bound); hostile R1 | VERIFIED |
| Lemma 4.2 | (i), (ii) conjugacy, ψ∘ψ = id + π; (iii) 𝗋·𝗋∘ψ = c\|x\|³/h³ > 0; (iv) q·q∘ψ = c⁴; (v) Ψ_2 = −q/(6c), Ψ_2∘ψ = −c³/(6q) | constructor Lemmas 5(iii), 7; hostile R2 | (i)–(ii) classical (Radon, Day, Martini–Swanepoel), VERIFIED; (iii) is R2, proof written here (item 1); (iv)–(v) VERIFIED (Lemma 7) |
| Remark 4.3 | centro-affine form; c⁴k(x)k(x*) = 1 from [BMT, Thms 5.4, 5.5] | constructor Lemma 7 proof; hostile literature | VERIFIED; the identity follows in one line from BMT (cited, not claimed); item 10 |
| Lemma 4.4 | 𝗋h³ ≡ c² ⟹ K = TB | blind G6 (Ermakov–Pinney) | classical; VERIFIED (blind G6) |
| Example 4.5 | smooth non-elliptic Radon bodies (quarter arc completed by rotated polarity) | Radon's construction; constructor §6; hostile code | classical construction; the written verification is item 6 |
| §6.1 | ∂_sΦ_0 = c(g + g∘ψ); Ψ_2 must be ψ-even | constructor Lemma 6, §6 | heuristic, labelled "not used in the proofs" |
| Remark 6.1 | μ_k expansions; c(α) ≤ (256/9)β⁶(1 + O(β²)) → 0 | constructor §6; [ANRSY, pp. 101, 103] | BEYOND (item 8) |
| Remark 6.2 | 0 ≤ F − F∘ψ ≤ C_*(F')², with the constructor's C_* | constructor Lemma 8 | VERIFIED (hostile; blind G5); not used |
| §6.4 | numerical evidence (`code/test_radon.py`) | hostile `code_hostile/` | evidence only (item 9) |
| Problem 6.3 | uniform local rigidity near ellipses as D → ½ | constructor Lemma L* | open |

## Items beyond the verified list (flagged for the paper auditors)
1. **Lemma 4.2(iii) (proof of R2).** On a Radon body with h ∈ C², comparing |y'| from y = (c/h)e' with y = x∘ψ gives
   𝗋(θ)𝗋(ψ(θ)) = c|x(θ)|³/h(θ)³ > 0. Hence 𝗋 > 0, K ∈ 𝒦(min h, max h, min 𝗋, max 𝗋) and ψ = ψ_K. Lemma 4.2(i)–(ii) are
   proved for h ∈ C² only, without the constructor's C²_+ assumption. The hostile states R2 without proof.
2. **Lemmas 3.1 and 3.4 (explicit common modulus).**
   - Lemma 3.1 defines β_+ on the whole range |u| < h(θ) and proves sin(β_+ − θ) ≥ r/(2R) for |u| ≤ r/2.
   - Lemma 3.4(c) gives ω(s) = L_1ω_𝗋(L_βs) + L_2L_βs, with L_1 = (2R/r)³𝗋_−^{−2}, L_2 = 3(2R/r)⁴𝗋_−^{−1} and
     L_β = 2R/(𝗋_−r).
   - This is the blind's reading of the constructor's "common modulus" (a modulus of ∂²_ub on |u| ≤ r/2 with
     λ ≤ r/(2R)); the constants are written here. Only ∂²_ub is needed, not the constructor's ∂_θ∂_uw (R1).
3. **The constant R³/6** in Lemma 3.3 (blind G3/G6), and the resulting −(R³/3)ω(Rλ_n) in Step 4 of Theorem 1.1.
4. **Proposition 2.6.**
   - (a) and (b) are the blind G2 constants; (a) is stated for every λ ∈ (0, 1].
   - (c) uses arbitrary bounds r ≤ R instead of the John position.
   - The radial bound (2.3), ‖ρ_L − ρ_{L'}‖ ≤ (R/r)‖h_L − h_{L'}‖, comes from L' ⊂ L + εB ⊂ (1 + ε/r)L.
5. **Corollary 1.4 in general form.**
   - The constructor states the compactness form for classes relatively compact in C² with C²_+ limits.
   - The paper states it for m ≥ 2 and α ∈ (0, 1], with rB ⊂ K ⊂ RB, ‖h_K‖_{C^{m,α}} ≤ M and conclusion
     ‖h_K − h_E‖_{C^m} < η.
   - Proof: Arzelà–Ascoli and Theorem 1.1. C²_+ limits are not needed, by R2.
   - The John-position remark after it (r = 1, R = √2) uses John's theorem without a citation.
   - The paragraph after Problem 6.3 says that a positive answer would give rigidity in these classes after a linear
     change of variables. In version 1 this was an unproved implication, worded as "would show". Revision 1 (audit 1,
     Fix E) adds the auditor's proof after it; the writer checked it (`REVISIONS.md`, change 4).
6. **Example 4.5 (written verification).**
   - With g supported in [π/8, 3π/8], h_1 = 1 + εg, the completed radial function ρ is C^∞.
   - u = 1/ρ satisfies (u + u'')(φ_1(s)) = ρ_1³/(𝗋_1h_1³) > 0 on [0, π/2] and u + u'' = 𝗋_1(· − π/2) on [π/2, π]. So
     K = L° is convex by (S3).
   - h_K = h_1 on [0, π/2] and h_K(ν) = 1/ρ_1(ν − π/2) on [π/2, π]; Φ_0 ≡ 1.
   - K is not an ellipse, because ∂K contains a unit-circle arc and K ≠ B.
   - The classical formulas for the curvature and the tangent distance of φ ↦ e(φ)/u(φ) are used without citation.
7. **Lemma 4.4.** u = h² solves u'' + 4u = 2E, so h = |M^{1/2}e|. The proof follows blind G6, written out here; it
   replaces the constructor's Hill-equation Step 6.
8. **Remark 6.1.**
   - For kβ ≤ 1, with absolute constants: μ_k = (k² − 4)β³/6 + O(k⁴β⁵) for k ≡ 2 (mod 4), and μ_k = 2β + O(k²β³) for
     k ≡ 0 (mod 4).
   - c(α) ≤ μ_6² = (256/9)β⁶(1 + O(β²)), and ½ − D = (β + sin β cos β)/π.
   - "μ_k is of order λ³ for fixed k ≥ 6, k ≡ 2 (mod 4), while μ_2 ≡ 0."
   - The attribution of μ_k is to [ANRSY, p. 103] (the quasi-differential of F_α), and of c(α) to the proof of
     [ANRSY, Theorem 1.1] (p. 101).
9. **§6.4 (numerics).**
   - The body of `code/test_radon.py` has h_1 = 1 + 0.05 sin⁴(2s)(1 + 0.7 cos 2s). This h_1 − 1 is not compactly supported
     in (0, π/2) as in Example 4.5.
   - Version 1 said only that h_1 − 1 vanishes to fourth order at 0 and π/2 instead of near them. Revision 1 (audit 1,
     Fix B) adds the expansions of the two expressions for h_K at the junctions, up to O(t⁶): 1 + 1.36t⁴ and 1 − 0.24t⁴
     near 0, and 1 + 0.24t⁴ and 1 − 1.36t⁴ near π/2. It also says that h_K is C³ but not C⁴, which suffices for
     Lemmas 3.3 and 4.2. Both audits confirmed the C³ count, and the writer checked the expansions with sympy.
   - Every number quoted is copied from `code/test_radon_output.txt`: min 𝗋_1 ≈ 0.0817; 23 grid angles; 2.2·10⁻¹⁶, 2.2·10⁻¹⁵,
     1.0·10⁻¹⁰; k ∈ [0.157, 10.49] at 200 points; max|Ψ_2 − Ψ_2∘ψ| = 1.11; the values at θ = 0.3.
   - The methods are read from `code/geom.py`: Brent's method, 48-point Gauss–Legendre quadrature, and central
     differences with step 10⁻⁵.
10. **[BMT] numbering and reading.**
    - Theorems 5.4 and 5.5 are numbered as in arXiv:1809.02975v1. In its source each environment type has its own counter,
      numbered within sections (`\numberwithin{teo}{section}`), so §5 has Theorems 5.1–5.5.
    - Thm 5.4 states u'(t) = u(t + g(t)). Its proof, using that the unit circle and the unit anti-circle coincide, derives
      u'(t) = u(t + m(t)), i.e. g = m.
    - Thm 5.5 states that m(t) + m(t + m(t)) is constant, equal to l(∂B_a)/2.
    - The identification of BMT's normalisation (arc length in the norm; norm = anti-norm) with det(X, X') ≡ 1 at c = 1 is
      the paper's reading.
    - The numbering of the journal version was not checked; the bibliography entry says that theorem numbers refer to
      the arXiv version.
11. **Remark 2.8(ii) (by hand).**
    - For the regular hexagon H with vertices e(kπ/3), JH has vertices e(π/6 + kπ/3), and H° has vertices
      (2/√3)e(π/6 + kπ/3); so JH = (√3/2)H°.
    - GL(2) invariance follows from A^{−T} = (det A)^{−1}JAJ^{−1}.
12. **ℓ_p/ℓ_q Radon curves (§6.5).**
    - That the regular (4n+2)-gons and the mixed ℓ_p-ℓ_q norms are Radon norms is from Martini–Swanepoel, checked in the
      arXiv source of [MS].
    - The quadrant convention (ℓ_p where ξ_1ξ_2 ≥ 0) is that of [MS].
    - "C¹ and strictly convex, curvature tending to 0 on one side and to ∞ on the other at the points where the arcs
      meet" is the writer's computation, not taken from [MS]. Near (1, 0) the ℓ_p arc is
      ξ_1 = (1 − |ξ_2|^p)^{1/p} ≈ 1 − |ξ_2|^p/p, whose curvature tends to 0 if p > 2 and to ∞ if p < 2.
    - The hostile's parenthetical ("curvature 0 at one point and ∞ at its conjugate") is imprecise and was not used.
    - Revision 1 (audit 1, Fix C) rewrote the sentence that introduces these examples. It no longer suggests that
      non-C² limits of solutions are known to exist; the examples are now offered as Radon bodies without C² support
      functions.
13. **Zawalski citations** (numbering of arXiv:2507.11850v1).
    - §3.3: the rescaled floating bodies converge to (IK)*; the paper says "showed", since the text says "It is not
      difficult to see" and gives a short argument.
    - The remark after Theorem 4.19: homothetic to I*K ⟺ Radon curve; the answer to the limiting problem is negative;
      [BP, Problem 5].
    - Theorem 4.17 (body of buoyancy; symmetric, C² boundary, δ = ½ vol₂).
14. **Radon 1916.**
    - The title and pages follow the zbMATH/JFM record 46.1114.08: "Über eine besondere Art ebener konvexer Kurven",
      Leipz. Ber. 68, 123–128 (1916). That record's review (by Blaschke) describes the curves invariant under polarity in
      a circle composed with a right-angle rotation.
    - [MS] cites the paper as "… ebener Kurven", 68 (1916), 23–28, and Zawalski as "… ebener Kurven", 68 (1916), 131–134.
    - Audit 1 resolved the conflict in favour of the paper's entry. JFM 46.1111.01 places Blaschke's paper in the same
      volume at pp. 129–136, and the record of the Saxon Academy archive gives pp. 123–128.
    - The paper itself was not read. Remark 2.8(iii) and Example 4.5 rely on the JFM review and on [MS].
    - [MS] (arXiv source, line 359) states that Radon constructed the norms for which normality is symmetric and proved
      that his construction gives all of them. It adds that Birkhoff and Day (the cited [Day]) gave later constructions,
      all formulated in terms of polarity and a 90° rotation.
15. **Rodriguez Marcondes–Stancu.**
    - §1.5 quotes one sentence of the abstract verbatim and says nothing more.
    - The writer obtained the manuscript text from the repository record (kept in /tmp only). It concerns the regime of
      small δ for smooth bodies with positive Gauss curvature, not the regime D → ½.
16. **Not cited, or cited without a reference.**
    - Florentin–Schütt–Werner–Zhang 2022 (named by the hostile as quoting Meyer–Reisner; not read).
    - Schneider's book: John's theorem, Blaschke's selection theorem and the Arzelà–Ascoli theorem are used without
      citation.
    - Danskin's theorem is named without citation in the heuristic §6.1.
    - Busemann–Petty Problem 5 is cited in Remark 2.8(i) and §1.5. It was read on p. 91 of the scanned journal PDF (kept
      in /tmp only): "Are the ellipsoids characterized by the property that C(u) is constant (i.e. independent of u for
      fixed K)?".
    - Here C(u) is the maximal cone with base the central section K(u) and apex in K. In the plane its area is
      h(θ)ρ(θ + π/2) = Φ_0(θ), so the condition is that K is a Radon body, as Remark 2.8(i) says. The comment after
      Problem 5 relates it to Radon's curves. This identification is the writer's, consistent with [Za].
17. **Text.** The following are the writer's formulations:
    - the abstract;
    - the title;
    - §1.2–§1.6;
    - the paragraph after Theorem 1.1 (Hausdorff limits of linear images exist along subsequences and are Radon bodies);
    - the "idea of proof" (§1.4);
    - the open-problem paragraphs of §6.5.
    - Since revision 1, some passages are in the auditors' words: the second sentence of the last paragraph of §1.2
      (audit 2, Fix 2), the regularity sentences of §6.4 (audit 1, Fix B), and the proof after Problem 6.3 and two phrases
      of the last paragraph of §6.5 (audit 1, Fixes C–E, and audit 2, Fix 3).

## Weakened or not included
- Nothing verified is weakened.
- Not included:
  - the constructor's Lemma 1(d) derivative formula and its converse direction, and its formula (1.4) (t + t'' > 0);
  - the derivative estimate in Lemma 4 (not needed, R1);
  - the constructor's numerics of §8 (Levenberg–Marquardt solves, frozen slice) and the hostile's other scripts
    (Lemma 1 on polygons, the Lemma 4 trigonometric check, Lemma 8);
  - the constructor's remark on the eighth Busemann–Petty condition;
  - the formal Lyapunov–Schmidt claims beyond §6.1 (multiplier (k² − 4)/3 of the reduced map, "square system");
  - the constructor's sketch for Lemma L* (only Problem 6.3, posed as a question).
- Corollary 1.3 is the F2 form, not the constructor's "every C² neighbourhood" sentence.

## Credits (as printed in the paper, §1.5 and elsewhere)
- Proposition 2.3: planar case of Meyer–Reisner 1991 (title of Proposition 2.3 and the sentence after its proof).
- Proposition 2.6: known in substance (Zawalski 2025, §3.3, and the remark after his Theorem 4.19); "Only the explicit
  bounds in Proposition 2.6 are added here."
- Lemma 4.2(i)–(ii): classical (Radon 1916, Day 1947, Martini–Swanepoel 2006).
- Lemma 4.2(iv): "follows in one line from Theorems 5.4 and 5.5 of Balestro, Martini and Teixeira [BMT] (Remark 4.3); we
  did not find it stated explicitly."
- Lemma 4.4: classical.
- Theorem 1.1 and Corollaries 1.2–1.4: "new as far as we can tell".
- Corollary 1.2 compared with [FRSY, Theorem 5.2] ("not comparable"); [FRSY, Theorem 5.1] and [Za, Theorem 4.17]
  mentioned.
- Rodriguez Marcondes and Stancu: abstract quoted, neutrally.
- The paper does not cite internal documents. Recorded here:
  - R1 and R2 are the hostile auditor's;
  - Lemmas 2.1–2.2, the constants of Proposition 2.6, the R³/6 and the reading of the common modulus, and the
    Ermakov–Pinney proof of Lemma 4.4 follow the blind reconstruction.

## References
Sixteen items. Each was checked against a primary record (Crossref, zbMATH, the arXiv source or PDF, a journal scan, or the
repository page), or copied verbatim from the audited companion.
- [ANRSY]:
  - from the companion;
  - Crossref (doi:10.33044/revuma.5089: pp. 93–108);
  - `P144.txt` header (Vol. 69, No. 1, 2026; published online 9 December 2025).
- [BL], [SW1], [SW2], [St], [WY]: copied verbatim from the companion's bibliography.
- [BMT]: Crossref (doi:10.1007/s00605-019-01291-9: Monatsh. Math. 190 (2019), no. 2, 213–236), and the source of
  arXiv:1809.02975v1 (title "A new geometric viewpoint on Sturm–Liouville eigenvalue problems"; Theorems 5.4 and 5.5
  checked).
- [BP]: Crossref (doi:10.7146/math.scand.a-10457: Math. Scand. 4 (1956), from p. 88), zbMATH Zbl 0070.39301 (pp. 88–94),
  and Problem 5 on p. 91 of the journal scan (item 16).
- [Day]: Crossref (doi:10.1090/S0002-9947-1947-0022312-9: Trans. Amer. Math. Soc. 62 (1947), 320–337). [MS] cites it, as
  MR9:192c, for a later construction of Radon norms.
- [FRSY]: arXiv:2610.10229v1 text; Theorems 5.1 and 5.2 and the Dupin-property step of the proof of 5.2 checked.
- [Iv]: the companion; exact title from `paper/flotation-continuum/main.tex`.
- [MR]: Crossref (doi:10.1007/BF00181409: Geom. Dedicata 37 (1991), no. 3), and zbMATH Zbl 0731.52002 (pp. 327–337).
  Content as in the hostile's literature report.
- [MS]: Crossref (doi:10.1007/s00010-006-2825-y: Aequationes Math. 72 (2006), no. 1–2, 110–138); content checked in the
  arXiv source (math/0409200), kept in /tmp only.
- [Ra]: zbMATH/JFM 46.1114.08, "Über eine besondere Art ebener konvexer Kurven", Leipz. Ber. 68, 123–128 (1916); review
  signed by Blaschke (item 14).
- [RMS]: the Spectrum Research Repository record (Concordia University, eprint 997132). It lists the item as an article
  dated 11 February 2026; its citation ends "(Unpublished)", and it shows "Refereed: No". Title and authors are from the record; the
  abstract is quoted.
- [Za]: arXiv:2507.11850v1 text. Checked:
  - §3.3 ("It is not difficult to see that lim d_H(ε⁻¹F_δ(K), I*K) = 0");
  - Theorem 4.17;
  - the remark after Theorem 4.19 ("the answer to the limiting case of Question 1 is negative").

## Code (`code/`)
- `code/geom.py`, `code/test_radon.py` and `code/test_radon_output.txt` are byte-identical copies of
  `targets/flotation-homothety/code_hostile/`:
  - md5 134ba50aa0dd1f943d4fa2a287f128b9 (`geom.py`), c0e551444312a193b81b0858eae70233 (`test_radon.py`) and
    261cb2823850c5972aba6899c0dee9c5 (`test_radon_output.txt`; in `code_hostile/` the same file is `test_radon.out`);
  - `python3 test_radon.py` (numpy, scipy and sympy; about one second) prints, byte for byte, the content of
    `test_radon_output.txt`. The writer re-ran it in /tmp, and both auditors did too;
  - the folder is 20 KB.
- Evidence only; §6.4 is the only place that refers to it, and since revision 1 it names `code/test_radon_output.txt`.
- All three files are tracked in git. The coordinator renamed the output file, so the `*.out` rule of `.gitignore` no
  longer applies.

## Paper audits and revision 1
Both audits covered version 1 (`main.tex` 4e5ed65a…, `main.pdf` 487fa726…). Neither found a mathematical error; each
rebuilt the PDF byte for byte and checked every flagged item.

- **Paper audit 1** (`AUDIT_paper_1.md`, 17:06–17:39 UTC; scratch `code_audit1/`): PASS WITH FIXES.
  - Required fixes A–E: the file name in §6.4 (A); the regularity of the numerical body in §6.4 (B); the overstatement on
    non-C² limits in §6.5 (C); "with m = 2" in §6.5 (D); a proof of the implication after Problem 6.3 (E).
  - Optional suggestions: O1 (the §1.2 sentence on [ANRSY]) and O2 (citations of standard results).
  - Audit 1 also resolved the Radon 1916 page conflict in favour of the paper's entry (flagged item 14).
- **Paper audit 2** (`AUDIT_paper_2.md`, 17:06–17:33 UTC; independent numerics in `code_audit2/`): PASS WITH FIXES.
  - Required fixes 1–3: the file name in §6.4 (1); the §1.2 sentence on [ANRSY] (2); "with m = 2" in §6.5 (3).
  - One optional suggestion: a C³ sentence in §6.4.
  - Audit 2 also noted the stale `test_radon.out` references in this file, now corrected.
- **Revision 1** (writer, finished 17:46 UTC; details in `REVISIONS.md`):
  - Every required fix was applied with the auditor's exact text. The changes are on §1.2 line 90 (audit 2, Fix 2), §6.4
    line 536 (A = 1 and B), §6.5 line 545 (E) and §6.5 line 547 (C, and D = 3).
  - Where both audits fixed the same passage (A and 1, D and 3), their texts are identical and were applied once.
  - O1 and audit 2's optional sentence are covered by Fix 2 and Fix B respectively. O2 was not adopted.
  - No other statement, proof or constant changed; a word diff against version 1 shows changes on those four lines only.
  - New md5 values: `main.tex` fc13e059a9ea1c62dd4c1ab99892e919, `main.pdf` 0e79ef47eaa0e0cfceb559ba99c8df5d; 13 pp.

## Status
**FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS on `main.tex` md5 fc13e059…, `main.pdf` md5 0e79ef47…, 13 pp.;
the added proof after Problem 6.3 checked by both). Credit as recorded in `targets/flotation-homothety/AUDIT.md`: Theorem 1.1 (= Theorem 9) and its corollaries
new as far as we can tell; N123 PARTIAL. Marked final 2026-12-08 09:51 PT.

(History) Version 1: awaiting two independent paper audits (finished 17:07 UTC). Both audits returned PASS WITH FIXES.

(Coordinator, 2026-12-08: `code/test_radon.out` renamed `code/test_radon_output.txt` so that it is tracked (project rule: paper outputs are .txt); content unchanged.)

(History) Revision 1 was awaiting confirmation by both paper auditors; both re-reviews returned PASS.

# Version 2

**Version 2: FINAL** (2026-12-08 16:17 PT; both version-2 paper audits passed with the same single fix and both confirmed version 2, revision 1 with PASS: `AUDIT_paper_1_v2.md` and `AUDIT_paper_2_v2.md`, sections "Confirmation round (version 2, revision 1)"; `main.tex` md5 1b12e5b8b302a2c87c28ec92af044cb5, `main.pdf` md5 b735ff4080ed49bac4fbb146d51a9540, 22 pp., commit 914bc551). (History:) Version 2, revision 1 was awaiting confirmation by both paper auditors.

Written 2026-12-08, from 22:56 to 23:28 UTC by the system clock. The writer performed no git write operations; only the
read-only `status`, `log`, `diff` and `check-ignore` were used. The two new files in `code/` are not git-ignored. Everything above this heading (the version-1 record, 415 lines, md5
b2fec6052578df270d31a0a00737043b before this part was appended) is unchanged. Revision 1 was written on 2026-12-09, from
00:00 to 00:13 UTC by the system clock, also without git write operations (only the read-only `status`, `log` and `diff`);
see "Version 2: paper audits and revision 1" below and the part "Version 2, revision 1" of `REVISIONS.md`.

- Files:
  - **Revision 1: `main.tex` md5 1b12e5b8b302a2c87c28ec92af044cb5 (990 lines); `main.pdf` md5 b735ff4080ed49bac4fbb146d51a9540;
    22 pp.**
  - The audited version 2 (commit c2d59a59) had `main.tex` 75b718102ca59a6f1a7abc1e4306610e (990 lines) and `main.pdf`
    2fee416f9074125b1614ec20154bceac, also 22 pp.
  - Version 1 (FINAL, revision 1): `main.tex` fc13e059a9ea1c62dd4c1ab99892e919 (607 lines), `main.pdf`
    0e79ef47eaa0e0cfceb559ba99c8df5d, 13 pp. The part "Revision 1" of `REVISIONS.md`, `AUDIT_paper_1.md`, `AUDIT_paper_2.md`,
    `code_audit1/` and `code_audit2/` are unchanged and refer to version 1.
  - New in `code/`: `constants_local.py` (md5 78232b2691bc5e0435f6ecc066f6939a) and `constants_local_output.txt` (md5
    4f4b5c08cb342a98683ee42070d40284). Revision 1 added the checks for M = 8 (§6.5); the new md5 values are
    4cc6249f91f81a5122016db47ca1a937 (138 lines) and af1135098e98a8ee0fb8fd0ec9756f2e. The three version-1 files in `code/`
    are unchanged.
- Title: "Symmetric planar bodies homothetic to their convex bodies of flotation: local rigidity and C² limits as the density
  tends to one half" (version 1: "… C² limits as the density tends to one half are ellipses"). The running head ("Symmetric
  flotation homotheties near density one half"), the author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, the
  acknowledgment line and the bibliography (sixteen items, none new) are unchanged.
- Build (pdfTeX 1.40.25, TeX Live 2023): four passes of `timeout 600 nice -n 10 pdflatex -interaction=nonstopmode main.tex` in a
  fresh /tmp directory, with `SOURCE_DATE_EPOCH=1796772190` (2026-12-08 23:23:10 UTC, the PDF's CreationDate) and
  `FORCE_SOURCE_DATE=1`; only `main.pdf` was copied back, so there are no auxiliary files in the paper directory.
  - The log has no warnings, no undefined references or citations, no over- or underfull boxes and no rerun request.
  - A second build in another fresh directory with the same epoch gives the same md5.
  - `pdfinfo`: Title as above (`C\texttwosuperior{}` in `pdftitle`), Author "Curated by Paata Ivanisvili", and Subject,
    Keywords, Creator and Producer empty.
  - An intermediate build had one underfull vbox (p. 4). Joining the new credit sentences of §1.5 to the preceding paragraph
    removed it.
  - Revision 1: the same procedure with `SOURCE_DATE_EPOCH=1796774703` (2026-12-09 00:05:03 UTC). All four passes exit 0,
    the log is as clean as above, a second build gives the same md5, and the PDF has 22 pages. Before any edit, a rebuild of
    the audited `main.tex` with `SOURCE_DATE_EPOCH=1796772190` reproduced the audited `main.pdf` byte for byte.
- Search for names and e-mail addresses: clean.
- Answer and scope, as in the coordinator's verdict, second pass (`targets/flotation-homothety/AUDIT.md`, 14:52 PT): **N123
  stays PARTIAL (stronger).**
  - New and verified: Theorem 1.5 (= Theorem B), Corollary 1.6 (= (C1)) and Corollary 1.7 (= (C2)). Problem 6.3 of version 1
    is answered positively.
  - Open:
    - the symmetric global case for a single D (Question (Q));
    - smaller m, in particular m = 2 (Problem 6.4, new);
    - non-smooth Radon limits such as the affine-regular hexagon.
  - The abstract (last sentence), §1.6 (Scope) and the last paragraph of §6.5 say this.

## Version 2: sources
All in `targets/flotation-homothety/`:
- `AUDIT.md` (md5 08023cdf0f2d6984203f8631847c23ef): the parts "Second pass" and "Coordinator's verdict, second pass" (14:52 PT),
  followed for the scope.
- `constructor_B.md` (md5 607831ba831a06ef4fd184e898af675e, commit 9e47c29f): the statements, the proofs (Lemmas B0–B6,
  Theorem B, (C1), (C2)) and the constant ledger.
- `audit_hostile_B.md` (md5 8ba79e306ae74d1c0fd85788705c1f4c): VALID WITH FIXES. Fixes F1–F4 and the optional sentence on the
  sum norm are applied (see below).
- `blind_reconstruction_B.md` (md5 6f9bf95083f93c49350f02dd5b095015): VALID by a different route, with m = 5. It is one proof
  only, so it is used only for Remark 6.5, which is labelled an outline that the paper does not claim.
- `code_B/constants.txt` (md5 eb4a651b5d00dbb6ace985d94bb6921d) and `code_hostile_B/constants_hostile.txt` (md5
  a0b42f2bf0bb5fae9a008e2fe86f900b). Every value in Table 1 agrees with both files to the printed digits.

## Version 2: new results and their status
"Verified" means in the coordinator's second-pass verified list (hostile audit B and blind reconstruction B). The proofs in
§§5.2–5.9 are the writer's write-up of constructor B §§3–10, with the constructor's constants, chosen in the same order.

| Item | Statement | Source | Status |
|---|---|---|---|
| Theorem 1.5(a) | h_K = 1 + f, f ∈ C⁹, f̂_0 = f̂_{±2} = 0, ‖f‖_{C⁹} ≤ 2·10⁻⁶, K^D = λK with D ∈ (0, ½), λ ∈ (0, 1/5] ⟹ K = B | constructor B Theorem B(a) | verified (hostile B VALID; the blind proves (b) by another route, not (a) with these constants: item 2); NEW as far as we can tell |
| Theorem 1.5(b) | absolute γ > 0: origin-symmetric, K^D = λK with D ∈ (23/50, ½), ‖h_{AK} − 1‖_{C⁹} < γ ⟹ ellipse; γ = min{0.06, 2·10⁻⁶/C₉}, not explicit | constructor B Theorem B(b), with F1 | verified (hostile B VALID WITH FIXES; blind B H1 VALID); NEW as far as we can tell |
| Corollary 1.6 | rigidity in the C^{9,α}-bounded classes of Corollary 1.4 for D ∈ (½ − ε, ½) | constructor B (C1), with F1, F2 | verified (hostile B VALID WITH FIXES); NEW as far as we can tell; item 2 |
| Corollary 1.7 | for every D₀ ∈ (0, ½), one C⁹-neighbourhood γ(D₀) of the ellipses for all D ∈ [D₀, ½) | constructor B (C2); ANRSY Thm 1.1 | verified (hostile B VALID; blind B H2 VALID); NEW as far as we can tell |
| Lemma 5.1 | the segment h_s = 1 + sf stays in 𝒦(7/8, 9/8, 7/8, 9/8), resp. 𝒦(9/10, 11/10, 9/10, 11/10) | constructor B Lemma B0 | hostile B VALID |
| Lemma 5.2, Table 1 | chord endpoints along the segment: regularity, angles σ₀ = 3/5, σ* = 9/11, formulas, bounds c₁–c₉, Ξ₀–Ξ₂ | constructor B Lemma B2 | hostile B VALID; constants recomputed (`code/constants_local.py`) |
| Lemma 5.3 | (a) Φ_λ − Φ₀ = λ²𝓔_λ exactly; (b)–(e) bounds uniform in λ ≤ 1/5 | constructor B Lemma B3 | hostile B VALID; (a) generalised (item 4) |
| Lemma 5.4 | m_k = cot β·μ_k(π/2 − β); m_k ≥ √3/2 − 1/3 (k ≡ 0 mod 4), m_k ≥ 16λ²/π² (k ≡ 2 mod 4, \|k\| ≥ 6) for λ ≤ ½; the linearisation 𝓛_λ | constructor B Lemma B1; [ANRSY, p. 103] | hostile B VALID (independent numerics in `code_hostile_B/multipliers_hostile`) |
| Lemma 5.5 | ∫𝒢ψ′ = ∫(𝓔 − 𝓔(θ₀))(1 − ψ′); 𝒢 ≥ 0 for solutions (Lemma 4.1); ‖𝒢‖_{L¹} ≤ C_𝒢a₂a₃, C_𝒢 < 1359 | constructor B Lemma B4, with F4 | hostile B VALID |
| Lemma 5.6 | normalisation: ‖Y‖ ≤ 3η, f̂_0 = f̂_{±2} = 0, ‖f‖_{C^M} ≤ C_Mη; C_M not computed | constructor B Lemma B5, with F3 | hostile B VALID; standard |
| Lemma 5.7 | interpolation: ‖f‖_{C³} ≤ 8(2 + 1/(M − 4))a^{1−4/M}Γ^{4/M} | constructor B Lemma B6 | hostile B VALID; standard |
| Problem 6.4 | Theorem 1.5(b) with C² instead of C⁹? | verdict ("smaller m (m = 2)") | open |
| Remark 6.5 | outline of the blind route to m = 5, with the identity q·(q∘ψ) = F⁴/(1 + e₁) | blind B Lemma I and §§4–5 | one proof only; outline, not claimed (item 6) |

## Version 2: what changed and where
Line numbers refer to version 2 of `main.tex` (md5 75b71810…). Sections 2–4 are unchanged, apart from one sentence in Lemma 3.1.
§§6.1–6.4 are unchanged apart from the two additions listed below. The version-1 proofs of §5 and the bibliography are unchanged.
- Preamble: the title and `pdftitle` (l. 6, 42); new macros `\cE`, `\cG`, `\cL` (l. 33–35).
- Abstract (l. 49–51):
  - New sentences on Theorem 1.5 and Corollaries 1.6–1.7, and one on the mechanism of the second proof.
  - The last sentence now lists the open problems as in the verdict.
  - Dropped from the version-1 abstract: "whereas k(x)k(x*) is constant on every smooth Radon curve". It is still in §1.4.
- §1.3 (l. 124–145), after the version-1 text:
  - an introductory sentence and the Fourier convention;
  - Theorem 1.5;
  - a paragraph on the constants: those of (a) are explicit, C₉ is not computed, so γ is not explicit, and "The proof of
    Theorem 1.5 does not use Theorem 1.1" (F2); it also says that Problem 6.3 is answered;
  - Corollaries 1.6 and 1.7;
  - a paragraph saying that Corollary 1.6 uses Theorem 1.1 through Corollary 1.4 (F2), that [ANRSY, Theorem 1.1] covers
    D ≤ 23/50, and what is new.
- §1.4 (l. 153): a new paragraph on the idea of the proof of Theorem 1.5.
- §1.5 (end of l. 156): new sentences:
  - what the earlier version contained;
  - the multipliers credited to [ANRSY, p. 103], times cot β;
  - Corollary 1.7 uses [ANRSY, Theorem 1.1] exactly as stated;
  - Lemmas 5.6 and 5.7 are standard;
  - "Theorem 1.5 and Corollaries 1.6–1.7 are new as far as we can tell".
- §1.6 Scope (l. 159), rewritten:
  - local rigidity uniform as D → ½ is now proved, in C⁹;
  - whether C² suffices is open (Problem 6.4);
  - solutions with D → ½ that converge to an ellipse in C² but not in C⁹ are not excluded.
  The version-1 sentence "So does local rigidity near ellipses … (Problem 6.3)" is removed, and "closeness to the disc" is
  now "closeness to an ellipse".
- §1.7 (l. 162): the organisation now names §5.1 and §§5.2–5.9.
- Lemma 3.1 (l. 323): the statement records sin(β₊ − θ) ≥ (r − |u|)/R. The last line of the version-1 proof already gives this
  (r ≤ |u| + R sin(β₊ − θ)). The version-1 bound r/(2R) for |u| ≤ r/2 is kept as a special case. It is used in Lemma 5.2(b).
- §5:
  - The version-1 §5 is now §5.1, with a heading added (l. 481) and the text unchanged.
  - New §§5.2–5.9 (l. 523–858): the set-up with the sum-norm sentence, the Fourier bound (5.1) and the standing assumptions;
    Lemmas 5.1–5.7; Table 1; (5.2) = the definition of 𝓔_λ; the proofs of Theorem 1.5 and Corollaries 1.6–1.7.
- §6.1 (l. 867): one sentence added at the end. The proof of Theorem 1.5 uses Lemma 4.1 on the solution itself.
- Remark 6.1 (l. 873–886): the version-1 text is kept. A new paragraph explains that m_k = cot β·μ_k, that a direct inversion
  loses λ⁻² on k ≡ 2 (mod 4), and how the proof of Theorem 1.5 avoids it.
- §6.5 (l. 905–930):
  - The first paragraph says "closeness to an ellipse" and ends "An earlier version of this paper therefore asked the
    following question."
  - Problem 6.3 is unchanged.
  - The version-1 paragraph after Problem 6.3 is replaced by four paragraphs:
    - Problem 6.3 is answered, and every ε ∈ (0, ½) is admissible for m = 9 by Corollary 1.7;
    - the reduction is Corollary 1.6;
    - the method of [ANRSY] does not give it;
    - why the proof needs M ≥ 8 in Lemma 5.7 (so C⁸ also suffices; corrected after paper audit 2 v2).
    That version-1 paragraph was the reduction to C^{m,α} classes with audit 1's Fix E proof.
  - New: Problem 6.4 and the paragraph after it (what a positive answer would exclude; the C⁹ case), and Remark 6.5.
  - In the last paragraph, the text up to "not of class C²" is unchanged. Its last two sentences now read "converge to an
    ellipse in C² but not in C⁹", refer to Problem 6.4 and give the summary of open problems.
- Revision 1 (the required fix of both version-2 paper audits, audit 1 Fix 1 = audit 2 R1, with audit 2's exact texts):
  - §6.5, l. 914: the interpolation of Lemma 5.7 closes exactly when M ≥ 8; for M = 8, Step C gives a ≤ 324·C_F·Γ·a and
    324·1416·2·10⁻⁶ < 0.92, so Theorem 1.5 and Corollaries 1.6–1.7 remain true with C⁸ in place of C⁹ (with C₈ in place of C₉,
    and m = 8 in Corollary 1.6). The theorems are still stated with C⁹.
  - §6.5, l. 920 and l. 930: "m < 9" became "m < 8".
  - Optional corrections on l. 50 (abstract), l. 153 (§1.4), l. 747 (after Lemma 5.5) and l. 857 (proof of Corollary 1.7).
  - Every change stays within one source line, so the line numbers in this section hold for both versions. See "Version 2:
    paper audits and revision 1" below.

## Version 2: numbering map
Every version-1 number is kept.

| Version 1 | Version 2 |
|---|---|
| Theorem 1.1, Corollaries 1.2–1.4; §2 (Lemma 2.1 to Remark 2.8); §3 (Lemmas 3.1–3.4); §4 (Lemma 4.1 to Example 4.5); equations (2.1)–(3.x); §§6.1–6.4 with Remarks 6.1, 6.2; Problem 6.3; subsection numbers of §§1–4 and §6 | same numbers |
| §5 (proofs of Theorem 1.1 and Corollaries 1.2–1.4) | §5.1, same text |
| §6.5, the paragraph after Problem 6.3 (reduction to C^{m,α}-bounded classes; audit 1, Fix E) | first paragraph of the proof of Corollary 1.6 (§5.9), for C⁹; §6.5 now points to it |
| — | Theorem 1.5, Corollaries 1.6, 1.7 (§1.3); §§5.2–5.9: Lemmas 5.1–5.7, Table 1, equations (5.1), (5.2); Problem 6.4, Remark 6.5 (§6.5) |

| constructor_B.md | paper |
|---|---|
| §3 standing assumptions (SA), (3.1), facts (P1)–(P10) | §5.2 (standing assumptions, (5.1)); (P5) = Lemma 3.1, (P7) = Lemma 3.2, Lemma lem:FFpsi = Lemma 4.1 |
| Lemma B0 | Lemma 5.1 |
| Lemma B1 (multipliers) | Lemma 5.4 |
| Lemma B2 (chord endpoints along the segment) | Lemma 5.2 and Table 1 |
| Lemma B3 (the functionals) | Lemma 5.3 |
| Lemma B4 (sign condition, integral identity) | Lemma 5.5 |
| Lemma B5 (normalisation) | Lemma 5.6 |
| Lemma B6 (interpolation) | Lemma 5.7 |
| Theorem B(a), (b) | Theorem 1.5(a), (b); proofs in §5.8 (Steps A–C) |
| (C1), (C2) | Corollaries 1.6, 1.7; proofs in §5.9 |
| constant ledger | Table 1, `code/constants_local.py` |

Notation changed from constructor B: ω → ζ (ω is a modulus in Lemma 3.3); Λ = ∂²_uℓ is written out; the integration variable
σ → v; ρ₊ → 11/10; in Lemma B5, S, S_z → Y, Y_z (S = sin(β − θ) in §5.3), Γ, Γ₀ → Υ, Υ₀ (Γ = ‖f‖_{C⁹} in §5.8), γ₂ → g₂, ρ → ϱ,
and A, B → cosh 2ν, sinh 2ν. C_* of the ledger is C_F.

## Version 2: hostile-audit fixes (`audit_hostile_B.md`), all applied
- **F1** (range): Theorem 1.5(b) has D ∈ (23/50, ½), and the abstract and §1.3 agree. The proof of (b) uses ½ − D < 1/25, so
  λ ≤ π(11/9)²(½ − D) < 121π/2025 < 0.188 < 1/5. Corollary 1.6 takes ε = min{ε₁, 1/25}. Version 1's Problem 6.3 is answered "with
  m = 9 and ε = 1/25".
- **F2** ("Theorem thm:main is not used" is false for (C1)): §1.3 and §5.2 say that the proof of Theorem 1.5 does not use
  Theorem 1.1. §1.3 says that the proof of Corollary 1.6 uses Corollary 1.4, and hence Theorem 1.1.
- **F3** (‖S‖ ≤ 3η): Lemma 5.6 states ‖Y‖ ≤ 3η, with Y = 0 if f₁ = 0. The proof gives ‖Y‖ < 3‖f₁‖ ≤ 3η otherwise.
- **F4** (ledger value): Lemma 5.5(c) states C_𝒢 = (11π²/18)c′_𝓔c_ψ1 < 1359 (≈ 1358.04, Table 1).
- **Optional** (sum norm): §5.2 recalls the sum norm of §1.3 and says that several bounds depend on it.

## Version 2: items flagged for the paper audits
1. **Title.** "… are ellipses" no longer describes the whole paper. The new title is the writer's; the running head is
   unchanged.
2. **Checked by one verifier only.**
   - Theorem 1.5(a) with its explicit constants (2·10⁻⁶, λ ≤ 1/5, C_F < 1416, threshold ≈ 2.28·10⁻⁶) and Lemmas 5.1–5.7 were
     checked by hostile B (with its independent `code_hostile_B/`). Blind B proves Theorem 1.5(b) and Corollary 1.7 by another
     route, with non-explicit constants.
   - Corollary 1.6 ((C1)) was checked by hostile B only. Its reduction step is the version-1 paragraph after Problem 6.3, which
     both version-1 paper audits checked. It is now inside the proof of Corollary 1.6, for C⁹, with the quantifiers in this order:
     η < min{r/2, γ/C}, then ε₁ from Corollary 1.4, then ε = min{ε₁, 1/25}.
3. **§§5.2–5.9 are the writer's write-up** of constructor B, with the notation changes listed above. The mathematics and the
   constants are the constructor's; the writer re-derived every formula and constant. Points worth rechecking:
   - Lemma 5.2(d), steps 2–8: each step uses a₀ ≤ … ≤ a₃ ≤ 1/10 and Lemma 5.1(ii);
   - the boundary terms and |λv| ≤ u₀ in Lemma 5.3(b)–(d);
   - Lemma 5.4(b) (the sinc argument) and (c) (Fubini and translation invariance);
   - osc 𝓔 ≤ (π/2)‖𝓔′‖ in Lemma 5.5(c);
   - the coefficient identity (i^k − 1)𝓔̂_k = −2λ⁻²m_kf̂_k − 2(N_𝓔)^_k for k ≡ 2 (mod 4) in Step B;
   - the degree argument in Lemma 5.6;
   - the arithmetic of Step C.
4. **Generalised or added statements (not in constructor B as written).**
   - Lemma 5.3(a) is stated for every K ∈ 𝒦(r, R, 𝗋₋, 𝗋₊) and λ ∈ (0, 1), instead of along the segment. The proof is the same:
     Taylor's formula with ℓ(θ, ·) ∈ C² on (−h, h), from Lemma 3.1. Its last sentence (𝓔_λ → Ψ₂ as λ → 0) is marked as not used.
   - The extension of Lemma 3.1 (see above).
   - The remark after Lemma 5.5 is the writer's, deduced from Step B. It says that without the sign condition ∫𝒢ψ′ does not
     bound ‖𝒢‖_{L¹}, because the linear part of 𝒢 has the coefficients −2λ⁻²m_kf̂_k on k ≡ 2 (mod 4).
   - The sentence after the proof of Theorem 1.5(a) states the threshold 1/(17.6²C_F) ≈ 2.28·10⁻⁶ (the constructor's Γ₀
     critical value).
   - "Fact (a) quantitatively" in §1.4, the sentence added to §6.1, and the new paragraph of Remark 6.1 are the writer's wording
     of constructor B §2. That paragraph includes the conditional "loses a factor λ⁻² … unless the quadratic remainder carries a
     factor λ²".
5. **Deduced claims beyond the verdict's wording.**
   - §6.5: "every ε ∈ (0, ½) is admissible for m = 9, with γ depending on ε". This is Corollary 1.7 with D₀ = ½ − ε; blind B H2
     says the same.
   - §6.5, the paragraph after Problem 6.4, and §1.6:
     - a positive answer to Problem 6.4 would exclude non-elliptic solutions with D → ½ that converge in C² modulo GL(2);
     - if the convergence in Theorem 1.1 holds in C⁹, Theorems 1.1 and 1.5(b) show that K_n is an ellipse for all large n;
     - hence the remaining gap is convergence in C² but not in C⁹.
   - The proof of Corollary 1.7 is written by the writer. In the case D₀ > 23/50 it takes γ(D₀) = γ. It also uses the step from
     ‖h_{K′} − 1‖ < γ_I to (1 − γ_I)B ⊂ K′ ⊂ (1 + γ_I)B.
6. **Remark 6.5 (blind route to m = 5).**
   - It rests on blind B only, so it is one proof.
   - The identity q·(q∘ψ) = F⁴/(1 + e₁), with e₁ = (2hF′² − hFF″ − 2h′FF′)/(F²𝗋), was checked by the writer by hand (through
     det(y, y′) = g² and det(y′, y″) = g² + 2g′² − gg″ with g = F/h), and by blind B numerically. The claim that F ∈ C² when
     h ∈ C³ is the writer's (ψ ∈ C² because φ ∈ C²).
   - The rest of the route is summarised from blind B §§4–5 and is labelled as an outline that the paper does not claim. This
     covers the bound ‖f‖_{C²} ≤ Cλ²(‖f‖_{C⁴} + ‖f‖²_{C³}), the stability of 𝗋h³ = const off the modes 0, ±2, the different
     normalisation (blind B: mean 1 and P_{±2}(h⁻⁴) = 0), the step to ‖f‖_{C²} ≤ Cγλ³, and the final inversion with
     m_k ≥ cλ².
7. **C₉ is not explicit.** Lemma 5.6 does not compute C_M, so γ in Theorem 1.5(b) is not explicit, and the paper says so (§1.3,
   after Lemma 5.6). The hostile's numerics (`code_hostile_B/normalise_hostile`) suggest C₉ of order 1 on test bodies. This is
   evidence only and is not in the paper.
8. **"An earlier version of this paper"** (§1.3, §1.5, §6.5) refers to version 1, which posed Problem 6.3. Problem 6.3 is
   kept, with its version-1 statement, so the answer can be read in place.
9. **Citations not fully checked by the writer in this pass.**
   - [ANRSY, Theorem 1.1] (p. 94) is quoted in §1.1, as in version 1, where it was checked against `data/pdf/P144.txt`. Hostile B
     checked the quote again against the same text (its (P10)). Blind B (H2) notes that Corollary 1.7 uses it exactly as stated
     (sup-norm closeness, compact D-interval). The writer did not reopen `P144.txt` in this pass.
   - The attribution of μ_k to [ANRSY, p. 103] is as in version 1. The relation m_k = cot β·μ_k(π/2 − β) is computed in Lemma
     5.4(a).
   - Novelty ("new as far as we can tell") follows hostile B. Hostile B could not access the survey by Alfonseca, Ryabogin,
     Stancu and Yaskin, "On flotation, stability and related questions: a survey" (Bolyai Society Mathematical Studies 32, 2026),
     and judged it very unlikely to contain Theorem B. This is a residual novelty risk.
   - No reference was added. John's theorem, Blaschke selection, Arzelà–Ascoli, Faà di Bruno and Leibniz are used without
     citation, as in version 1.
10. **Interaction with the version-1 audit trail.** The version-1 paragraph after Problem 6.3, which contained audit 1's Fix E
    proof, is no longer in §6.5; its argument is the first paragraph of the proof of Corollary 1.6. The audit-2 Fix 3 phrase
    "with m = 2" is replaced by a reference to Problem 6.4. The other revision-1 fixes (§1.2, §6.4) are unchanged.

## Version 2: code (`code/`)
- `code/constants_local.py` uses only the standard library: `fractions` and `math`. Run it as
  `python3 constants_local.py > constants_local_output.txt`; it takes under a second. Its output is byte-identical to
  `constants_local_output.txt`, and it was run at `nice -n 10`.
- It computes every constant of Table 1 in exact rational arithmetic, except C_𝒢, C_A, C_B, C_F and the threshold, which
  involve π or √3. It then checks every numerical inequality that the paper states:
  - σ₀ ≤ 34/55;
  - λH < 7/8;
  - C_𝒢 < 1359 and C_F < 1416;
  - 309.76·1416·2·10⁻⁶ < 0.88, and threshold > 2·10⁻⁶;
  - √3/2 − 1/3 > 0.53 ≥ 2.12λ² for λ ≤ ½, and 2.12 > 16/π²;
  - 121π/2025 < 0.188;
  - e^{0.36} < 1.5, e^{−0.18}·0.94 > 0.78, 1/0.78 < 1.29.
  All checks pass. Values: C_𝒢 = 1358.04, C_F = 1415.17, threshold 2.2812·10⁻⁶.
- The script is new code in the paper's folder, not a copy of `code_B/constants.py`. Its output agrees with
  `code_B/constants.txt` and `code_hostile_B/constants_hostile.txt` in every common constant.
- Table 1's caption names the script. The numerics of §6.4 (`code/test_radon.py`) are unchanged.
- Revision 1 added the case M = 8 of §6.5: two table rows (C_int8 = 8(2 + 1/4) = 18 and thresh8 = 1/(324·C_F) =
  2.1809·10⁻⁶), three checks (18² = 324; 324·1416·2·10⁻⁶ < 0.92 < 1, in exact rationals; thresh8 > 2·10⁻⁶) and one printed
  value (324·C_F·2·10⁻⁶ = 0.9170331053). The rest of the output is unchanged, and all checks pass. The script was rerun at
  `nice -n 10`; `test_radon.py`, rerun from a copy in /tmp, reproduces `test_radon_output.txt` byte for byte.

## Version 2: paper audits and revision 1
Both audits covered version 2 (`main.tex` 75b71810…, `main.pdf` 2fee416f…, 22 pp., commit c2d59a59). Each rebuilt the PDF
byte for byte, reran `code/` byte for byte and re-derived the new proofs. Both found Theorem 1.5 and Corollaries 1.6–1.7
correct as stated.

- **Paper audit 1 v2** (`AUDIT_paper_1_v2.md`, md5 81835d931494ed31d6e0c5b4441f7ca8; scratch `code_audit1_v2/`): PASS WITH
  FIXES.
  - Required Fix 1: §6.5 said that the interpolation closes only for M > 8 (l. 914) and called m = 8 open (l. 920, l. 930).
    It also closes for M = 8.
  - Optional suggestions 1–6: state the results with C⁸ (1); the abstract sentence on Corollary 1.6 (2); a non-degenerate
    interval in the proof of Corollary 1.7 (3); "for |k| ≥ 6" in §1.4 (4); records outside the paper (5); the 2026 survey (6).
- **Paper audit 2 v2** (`AUDIT_paper_2_v2.md`, md5 2c8da507e469970a7d43522da9294a96; scratch `code_audit2_v2/`): PASS WITH
  FIXES.
  - Required R1: the same error as Fix 1, with exact texts for l. 914, l. 920 and l. 930 and for this file (l. 538 of the
    audited version, now l. 548).
  - Optional O1–O6: "C² but not C⁸" in §1.6 and §6.5 (O1); restate the results with C⁸ (O2); the sentence after Lemma 5.5
    (O3); the abstract sentence (O4, the same text as audit 1's item 2); the two meanings of M (O5); no change to Remark 6.5
    (O6).
- **Revision 1** (writer, 2026-12-09; details in `REVISIONS.md`, part "Version 2, revision 1"):
  - The required fix was applied with audit 2's exact texts, on l. 914, l. 920 and l. 930 of `main.tex` and on l. 548 of this
    file. Audit 1's texts for l. 920 and l. 930 are the same; its text for l. 914 has the same content in other words.
  - The theorems keep the C⁹ norm. That the proof gives C⁸ is stated in the last sentence of audit 2's text for l. 914.
  - Adopted optional corrections: l. 50 (audit 1 item 2 = audit 2 O4), l. 153 (audit 1 item 4), l. 747 (audit 2 O3) and l. 857
    (audit 1 item 3).
  - Not adopted:
    - audit 1 item 1 and audit 2 O2, which change the stated results;
    - audit 2 O1, which changes the scope statements; they remain true with C⁹;
    - audit 2 O5, which is cosmetic;
    - audit 1 item 5, second half: `targets/flotation-homothety/AUDIT.md` l. 47 ("Gaps: m < 9 (m = 2)") is outside the files of
      this revision and is left to the coordinator;
    - audit 1 item 6: the survey is not yet released.
  - A diff against the audited `main.tex` shows changes on l. 50, 153, 747, 857, 914, 920 and 930 only. All labels keep their
    numbers and pages (compared in the `.aux` files).
  - A case-insensitive search of `main.tex`, the PDF text and the two changed files in `code/` for names of companies, labs,
    products or software agents and for e-mail addresses finds only the mandated acknowledgment line (l. 933). The author line
    and `pdfauthor` are unchanged.
  - New md5 values: `main.tex` 1b12e5b8b302a2c87c28ec92af044cb5, `main.pdf` b735ff4080ed49bac4fbb146d51a9540; 22 pp.
- Records:
  - Flagged item 5: the paper still says "converge to an ellipse in C² but not in C⁹" (§1.6 and §6.5). This remains true;
    after Fix 1 the sharp form is C⁸ (audit 2 O1, not adopted).
  - Flagged item 9 (the survey): audit 1 reports that the publisher lists the volume as series volume 33, to be released on
    12 April 2027; item 9 and the authors' pages say 32. The paper does not cite the survey. Neither audit could read it, so the
    residual novelty risk remains; re-check when the volume appears (audit 1 item 6).

## Version 2: status
**Version 2: FINAL** (2026-12-08 16:17 PT; both version-2 paper audits passed with the same single fix and both confirmed version 2, revision 1 with PASS: `AUDIT_paper_1_v2.md` and `AUDIT_paper_2_v2.md`, sections "Confirmation round (version 2, revision 1)"; `main.tex` md5 1b12e5b8b302a2c87c28ec92af044cb5, `main.pdf` md5 b735ff4080ed49bac4fbb146d51a9540, 22 pp., commit 914bc551). (History:) Version 2, revision 1 was awaiting confirmation by both paper auditors.

(History) Version 2: awaiting two independent paper audits (finished 23:28 UTC). Both audits returned PASS WITH FIXES, with
one required fix, the same in both.

# Version 3

**Version 3: FINAL** (2026-12-08 20:53 PT; both version-3 paper audits passed with fixes and both confirmed version 3, revision 1 with PASS: `AUDIT_paper_1_v3.md` and `AUDIT_paper_2_v3.md`, sections "Confirmation round (version 3, revision 1)"; `main.tex` md5 abbcc99a2476c24970b0ffb612e66b9b, `main.pdf` md5 dda3b16f1dc5921607d0362f96b3a06b, 27 pp., source commit 40ddfec3). History: **Version 3, revision 1 — awaiting confirmation by both paper auditors (2026-12-08 20:47 PT, revision by the coordinator: audit 1 Fixes 1–3 (§1.7 replaced by auditor 1's paragraph; (SA) as equation*; abstract hypothesis) and audit 2 R1–R4 (C₄ ≤ 357.5728; the same equation* fix; the abstract with auditor 2's wording "every origin-symmetric convex body with a C³ support function and positive radius of curvature"; the 10⁻³⁵ widening inside mp.workdps(60) in code/chain_interval.py, output unchanged); `main.tex` md5 abbcc99a2476c24970b0ffb612e66b9b, `main.pdf` md5 dda3b16f1dc5921607d0362f96b3a06b (27 pp.; four pdflatex passes with SOURCE_DATE_EPOCH=1796791200 and FORCE_SOURCE_DATE=1; log clean); see REVISIONS.md, "Version 3, revision 1". History: Version 3: draft (awaiting two paper audits)**

Written on 2026-12-09, finished 04:20 UTC by the system clock. The writer performed no git write operations. Only the
read-only `status`, `log` and `show` were used; `git show` extracted the version-2 `main.tex` into /tmp to read its label
numbers. Everything above this heading is unchanged: the version-1 and version-2 record, 738 lines, md5
e9171417fc19849b9cfb20e34f1e1152 before this part was appended.

## Version 3: files and build
- **`main.tex` md5 460cec3527d33559dbd5f120512d4703 (1166 lines); `main.pdf` md5 066a07cd064b806c1e226700d8c02c0e;
  27 pp.**
- Version 2 (FINAL, revision 1), which this draft replaces in place: `main.tex` 1b12e5b8b302a2c87c28ec92af044cb5,
  `main.pdf` b735ff4080ed49bac4fbb146d51a9540, 22 pp., commit 914bc551.
- Unchanged from version 2:
  - the title and the running head;
  - the author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`;
  - the mandated acknowledgment line (l. 1109);
  - the bibliography: sixteen inline items, none new, so no bibtex run.
- Build (pdfTeX 1.40.25, TeX Live 2023):
  - four passes of `timeout 600 nice -n 10 pdflatex -interaction=nonstopmode main.tex` in a fresh /tmp directory, with
    `SOURCE_DATE_EPOCH=1796789400` (2026-12-09 04:10:00 UTC, the PDF's CreationDate) and `FORCE_SOURCE_DATE=1`;
  - only `main.pdf` was copied back.
  - All four passes exit 0. The log has no errors or warnings, no undefined references or citations, no over- or
    underfull boxes (so none above 5pt) and no rerun request.
  - A second build in another fresh directory with the same epoch gives the same md5.
  - `pdfinfo`: Title as in version 2, Author "Curated by Paata Ivanisvili"; Subject, Keywords, Creator and Producer are
    empty.
  - Intermediate builds had five overfull boxes (9–54pt): three in displays of §§5.5–5.6 and two in sentences that end
    with a script name. Splitting the displays and rephrasing the sentences removed them.
- Search for names and e-mail addresses: clean.
- `code/`: see "Version 3: code" below.

## Version 3: sources
All in `targets/flotation-homothety/`, except `targets/ROLES.md` (md5 29591905c29f7e8ce274ec770f358e29):
- `AUDIT.md` (md5 00344c11573822f04452c3ecbbac37eb): the parts "Third pass" and "Coordinator's verdict, third pass"
  (19:17 PT). They were followed for what is verified, hostile-only and blind-only, and for the scope.
- `constructor_C.md` (md5 c3362979bd3b9b75232202b28a1bbf2f): the statements, the proofs of §§2–8, the constants and the
  m = 3, m = 2 analysis of §9. The paper uses its constants.
- `audit_hostile_C.md` (md5 db8343e491428dab03ae8b9dcbdd2934): VALID WITH FIXES, with thirteen minor fixes. All are
  applied; see "Version 3: hostile-audit fixes" below.
- `blind_reconstruction_C.md` (md5 20108239c8af29feef8e3914ccd2f7cc): proves all the statements, with better constants.
  It is used only in Remark 6.2(iii) and in the wording of §1.7. None of its constants is used.
- `code_C/` (`constants_C.py` md5 8546af508b1a0a957b1fbe1f6fb9bab9) and, from the hostile audit,
  `code_hostile_C/hostile_chain.py` (8bb71f629569a31379acb3314dc2ceeb) and `hostile_normalise.py`
  (82f7a20f3eaa79c2e23cdd4837b32807).

## Version 3: statements and their verification
Legend:
- **both**: in the coordinator's third-pass VERIFIED list (hostile audit C and blind reconstruction C);
- **hostile-only** / **blind-only**: checked by that verifier alone;
- **new in the paper**: not checked in this form by any pass.

For lemmas, the column lists what each third-pass verifier did with that step. P1 and P2 are the first and second passes.

| Paper item | Statement | Source | Verification |
|---|---|---|---|
| Theorem 1.1, Corollaries 1.2–1.4, §§2–4, §5.1 | unchanged from version 1 | constructor A | P1 (both), version-1 paper audits |
| Theorem 1.5(a) | (N), f ∈ C⁴, ‖f‖_{C⁴} ≤ 1.37·10⁻⁴, D ∈ (0, ½), λ ∈ (0, 2/5] ⟹ K = B | constructor C Theorem C4(a) | **both** |
| Theorem 1.5(b) | D ∈ (7/18, ½), ‖h_{AK} − 1‖_{C⁴} < 3.8·10⁻⁷ ⟹ ellipse centred at 0 | Theorem C4(b) | **both**; the paper's proof uses C₄ = 357.6, which is hostile-only (Lemma 5.13 below) |
| Theorem 1.5(c) | λ ≤ ½: 7.0·10⁻⁵ in (a); D ∈ (0.348, ½) and 1.95·10⁻⁷ in (b) | the variant λ ≤ ½, with fix m1 (C_A ≤ 310.1, c₀′ = 0.02173) | **both** |
| sentence after Theorem 1.5 | the theorem holds verbatim with C^m, m ≥ 4 | Theorem C5, first closing (monotonicity of the norms) | **both** (Theorem C5 is VERIFIED); the second closing of C5 is not in the paper |
| Corollary 1.6 | C⁴ form: rigidity in the C^{4,α}-bounded classes for D ∈ (½ − ε, ½) | (C1) of P2 with Theorem 1.5(b) | **new in the paper**; the C⁹ form was checked by hostile B only (P2) |
| Corollary 1.7 | C⁴ form: γ(D₀) for all D ∈ [D₀, ½) | "the C⁴ statement on (D₁, ½)" | **hostile-only**; the C⁹ form was checked by both in P2 |
| Lemma 5.1, rules (5.2) | elementary chord bounds; derivative rules | constructor C §3 | hostile C; blind C uses equivalent bounds (§§3.1, 4.1, 4.4) |
| Lemma 5.2 | Φ_λ − Φ₀ = λ²𝓔_λ, 𝓔_λ π-periodic | version-2 Lemma 5.3(a) | hostile B (P2), hostile C; cited, not reproved, by blind C |
| Lemma 5.3 | first variation under (SA), with the C² argument | constructor C Lemma L, fix m6 | hostile C; blind C Lemma L [proved] |
| Lemma 5.4 | m_k = cot β₀·μ_k, lower bounds, linearisation 𝓛_λ | version-2 Lemma 5.4; constructor C §7 | hostile B (P2), hostile C; blind C Lemma M [proved] |
| Lemma 5.5 | q·(q∘ψ) = F⁴/(1 + e₁) for h ∈ C³ | constructor C Lemma I | hostile C; blind C Lemma I [proved]; `code/identity_symbolic.py` |
| Lemma 5.6 | 0 ≤ F − F∘ψ ≤ C_*F′², C_* ≤ 0.6069 | constructor C Lemma D (version-2 Remark 6.2) | hostile C; blind C Lemma D [proved] (C_* ≤ 0.6067) |
| Lemma 5.7 | stability, C_S ≤ 7.8273, hypothesis d₀ ≤ η₀ | constructor C Lemma S, fix m5 | hostile C; blind C Lemma S [proved] |
| Lemma 5.8 | bounds for Ξ, computer-assisted | constructor C Lemma X, fix m7 | hostile C (own interval code); blind C has its own analytic bounds (§4.4) |
| Lemma 5.9 | (E2)–(E4) | constructor C Lemma E, fixes m9, m10 | hostile C; blind C has its own bounds (§§4.4–4.5) |
| Proposition 5.10 | d₂ ≤ C_Aλ²d₄, C_A ≤ 189.3 (λ₀ = 2/5), ≤ 310.1 (λ₀ = ½) | constructor C Proposition A, fix m1 | **both** (blind: C_A = 15.36, 22.21) |
| Lemma 5.11 | endpoint geometry | constructor C Lemma R′ | hostile C; blind C has its own (§3.5) |
| Proposition 5.12 | d₂ ≤ c₀′λ² ⟹ f = 0, c₀′ = 0.026 or 0.02173 | constructor C Proposition C′ | **both**, new (blind: c₀′ = 0.63, 0.42) |
| Lemma 5.13 | normalisation for η ≤ 0.01; C₄ = 357.6, C₉ = 1.739·10⁸ | constructor C §8.3, fix m12 | **hostile-only** (blind: C₄ ≤ 117.2 for η ≤ 10⁻², by a different argument; 357.6 on η ≤ 0.06 not reached) |
| Table 1 | all constants of §§5.2–5.8 | constructor C ledger; `code/chain_interval.py` | hostile C (independent chain); the rounding is the writer's, checked by the script |
| §5.10 | description of the interval computations | constructor C §10, hostile C §3 | writer's text |
| Remark 6.1 | multipliers as D → ½ | versions 1–2 | P1/P2; one paragraph adapted to version 3 |
| Remark 6.2(i) | explicit γ = 2·10⁻⁶/C₉ ≥ 1.15·10⁻¹⁴ for the version-2 C⁹ theorem | constructor C §8.3, fix m12 | **hostile-only** |
| Remark 6.2(ii) | the version-2 outline of a route to C⁵ | version-2 Remark 6.5 | outline, not claimed |
| Remark 6.2(iii) | the blind's better constants (Γ = 10⁻², γ = 10⁻⁴) | blind C §0 | **blind-only**; the text says "not checked by a second pass, and we do not use them" |
| Problem 6.3 | as in version 1; now answered with m = 4, ε = 1/9 (ε = 0.152 by (c), every ε by Corollary 1.7) | — | follows from the rows above |
| Problem 6.4 | C² in place of C⁴ (C³ also open) | verdict | open |
| Remark 6.5, first paragraph | linearised at the disc, (E3) and (E4) with d₃ need a constant ≍ 1/λ | constructor C §9.2; `code/numerics_c4.py` N3 | **new in the paper**: the writer's derivation, with explicit asymptotics; N3 agrees numerically |
| Remark 6.5, rest | why m = 3 fails by 1/λ; m = 2 | constructor C §§9.2–9.3 | heuristic, labelled "heuristic and not proved" |
| §1.7 | verification paragraph | the three verdicts | **new in the paper** (writer's text) |

## Version 3: what changed and where
- Preamble: the macro `\cG` was removed, and `\Slow`, `\Shigh` were added.
- Abstract:
  - local rigidity in C⁴ with D ∈ (7/18, ½) and 3.8·10⁻⁷;
  - rigidity in every C^{4,α}-bounded class;
  - the mechanism of the second proof;
  - "Two families of constants are certified by interval arithmetic";
  - the open problems: "local rigidity in C^m with m < 4".
- §1.3:
  - Theorem 1.5 is replaced by (a)–(c), and the paragraph after it is new.
  - Corollaries 1.6 and 1.7 now use C⁴. The paragraph after them uses m = 4 and D ≤ 7/18.
- §1.4: the paragraph on the proof of Theorem 1.5 is rewritten (the expansion step and the linear step).
- §1.5: the credit sentences after "An earlier version …" are rewritten.
  - Lemma 5.5: the classical polar formula and the version-2 remark (fix m8).
  - Lemma 5.6: from the earlier remarks.
  - Lemma 5.13: standard, with the explicit constant computed here.
  - The multipliers times cot β₀.
  - "Propositions 5.10 and 5.12, Theorem 1.5 and Corollaries 1.6–1.7 are new as far as we can tell."
- §1.6 (Scope):
  - local rigidity is proved in C⁴, and C² or C³ is open (Problem 6.4, Remark 6.5);
  - "in C² but not in C⁴";
  - the interval computations of §5.10 are part of the proof, while the numerics are evidence only.
- §1.7 (Verification) is new. The former §1.7 (Organisation) is now §1.8 and mentions §5.10.
- §5.1: one reference changed, to Lemma 5.6 in place of the version-2 Remark 6.2. The text is otherwise unchanged.
- §§5.2–5.10 are new and replace the version-2 §§5.2–5.9:
  - §5.2: the set-up with (SA) (η₀ = 0.01, λ₀ ∈ {2/5, ½}), Lemma 5.1, the derivative rules (5.2) and Table 1;
  - §5.3: Lemmas 5.2–5.4;
  - §5.4: Lemmas 5.5–5.7;
  - §5.5: Lemmas 5.8–5.9 and Proposition 5.10;
  - §5.6: Lemma 5.11 and Proposition 5.12;
  - §5.7: Lemma 5.13;
  - §5.8: the proofs of Theorem 1.5(a)–(c);
  - §5.9: the proofs of Corollaries 1.6–1.7;
  - §5.10: the computer-assisted steps.
- §6:
  - The last sentence of §6.1 now refers to Lemmas 5.5 and 5.6.
  - The last paragraph of Remark 6.1 is adapted.
  - §6.3 is new and holds Remark 6.2 on earlier proofs and constants. The version-2 Remark 6.2 (the quadratic defect) is now
    Lemma 5.6.
  - §6.4 gains one paragraph (`code/numerics_c4.py`, N1).
  - §6.5:
    - the paragraph after Problem 6.3 now uses m = 4 and ε = 1/9 (and 0.152);
    - Problem 6.4 uses C⁴, with a sentence on C³;
    - Remark 6.5 is new; the version-2 Remark 6.5 is now Remark 6.2(ii);
    - the last paragraph says "C² but not in C⁴" and "m < 4 (in particular m = 2 and m = 3)".
- Not kept, because version 3 supersedes them:
  - the version-2 Lemmas 5.1, 5.2, 5.5 and 5.7 and the version-2 Table 1;
  - the version-2 statement in C⁹, which is recorded in Remark 6.2(i);
  - the revision-1 sentence on C⁸, whose content ("closes only for C^M with M ≥ 8") is in Remark 6.2(i).

## Version 3: numbering map
| Version 2 | Version 3 |
|---|---|
| Theorem 1.1, Corollaries 1.2–1.4; §§2–4; §5.1; Remark 6.1; Problems 6.3, 6.4 | same numbers |
| Theorem 1.5, Corollaries 1.6, 1.7 (C⁹) | Theorem 1.5, Corollaries 1.6, 1.7 (C⁴); the C⁹ statement is in Remark 6.2(i) |
| Lemma 5.1 (segment), Lemma 5.2 (chord endpoints), Table 1 | Lemma 5.1, (5.2), Lemma 5.8, a new Table 1 |
| Lemma 5.3 (functionals) | Lemma 5.2 (its part (a)); the rest is superseded by Lemma 5.9 |
| Lemma 5.4 (multipliers) | Lemma 5.4, with the linearisation as part (c) |
| Lemma 5.5 (sign condition), Lemma 5.7 (interpolation) | removed (Remark 6.2(i)) |
| Lemma 5.6 (normalisation, η ≤ 0.06, C_M not computed) | Lemma 5.13 (η ≤ 0.01, C₄ and C₉ computed) |
| Remark 6.2 (quadratic defect) | Lemma 5.6 |
| Remark 6.5 (route to C⁵) | Remark 6.2(ii); its identity is Lemma 5.5 |
| — | Lemmas 5.3, 5.5–5.11, Propositions 5.10, 5.12, Remark 6.2 (new), Remark 6.5 (new), §1.7, §5.10 |

| constructor_C.md | paper |
|---|---|
| §3 (setting, elementary bounds) | §5.2: (SA), Lemma 5.1, (5.2) |
| Lemma I | Lemma 5.5 |
| Lemma D, Lemma S | Lemmas 5.6, 5.7 |
| Lemma X, Lemma E | Lemmas 5.8, 5.9 |
| Proposition A | Proposition 5.10 |
| Lemma L, the multipliers (§7), Lemma R′ | Lemmas 5.3, 5.4, 5.11 |
| Proposition C′ | Proposition 5.12 |
| Proposition C (blind route) | not stated; mentioned in Remark 6.2(ii) and after Proposition 5.12 |
| Theorem C4, the variant λ ≤ ½ | Theorem 1.5(a)–(c) |
| Theorem C5 | the sentence after Theorem 1.5 (first closing only) |
| §8.3 (C₄, C₅, C₉; γ for m = 9) | Lemma 5.13 (C₄, C₉), Remark 6.2(i); C₅ only in `code/` |
| the C⁴ statement on (D₁, ½) | Corollary 1.7 |
| §9.2, §9.3 | Remark 6.5 |

Notation changed from constructor C:
- v → f;
- c₉, c₁₀, c₁₁ → ξ₁, ξ₂, ξ₃, and Ξ₀ → ξ₀;
- the expansion constants C₂, C₃, C₄ → C_E2, C_E3, C_E4 (fix m9), so that C₄ is only the normalisation constant;
- C_A′ → C_A;
- K_low, K_high → Θ_low, Θ_high;
- C_a, C_aw → C_α, C_αω.

## Version 3: hostile-audit fixes (`audit_hostile_C.md` §2), all applied
- **m1** (variant constants): C_A ≤ 310.1 and c₀′ = 0.02173 in Proposition 5.10, Proposition 5.12, Table 1 and the proof
  of Theorem 1.5(c). The script checks 310.1·7.0·10⁻⁵ < 0.02173.
- **m2** (C₅ at s = 2.742): C₅ is not quoted in the paper. Both scripts print C₅ ≤ 1393.89 at s = 2.742.
- **m3** (γ₅′ from rounded numbers): γ₅′ is not in the paper; Theorem C5 is stated only through monotonicity. The γ₅ line of
  `code/constants_c4.py` is relabelled ("γ₅ = γ₄ by monotonicity; weaker routes: …").
- **m4** (Proposition C needs d₂ ≤ η₀): Proposition C is not stated. Every statement of §5.6 assumes (SA), which contains
  d₂ ≤ η₀.
- **m5** (Lemma S hypothesis): Lemma 5.7 assumes d₀ ≤ η₀, and Step 4 of Proposition 5.10 says "note d₀ ≤ η₀".
- **m6** (Lemma L at C²): the proof of Lemma 5.3 shows, by the implicit function theorem under (SA) alone, that β₊ᵗ and b_t
  are C¹ in (θ, u, t) and that ∂_t b_t = f(β)/sin(β − θ).
- **m7** (interval gaps):
  - the α-range is widened outward by 10⁻¹² (proof of Lemma 5.8 and `code/constants_c4.py`);
  - the whole chain is evaluated in intervals by `code/chain_interval.py`, which is adapted from `hostile_chain.py`.
- **m8** (credit for Lemma I): §1.5 credits the classical polar formula and the version-2 remark, and calls the complete
  proof new.
- **m9** (notation): C_E2, C_E3, C_E4 for the expansion constants; C₄ is the normalisation constant only; ξ₁, ξ₂, ξ₃ for
  c₉, c₁₀, c₁₁. The version-2 Table, whose c₉ and C_A clashed, is gone.
- **m10** ((E3) is conservative): the proof of Lemma 5.9 integrates exactly, notes that the bracket is below 1.676 for
  λ₀ = 2/5, and keeps the larger C_E3 with which the chain was checked.
- **m11** (N2 outside (SA)): Remark 6.5 says that the N2 test function has d₂ = 0.15, outside (SA), so it tests only the
  scaling in λ.
- **m12** (C₉ for η ≤ 0.01): Lemma 5.13 is stated for η ≤ 0.01. Remark 6.2(i) says the minimum with 0.06 is inactive.
- **m13** (λ-bound line): `code/constants_c4.py` also prints the bound with (1 + Γ)/(1 − Γ) (0.3493, 0.4777), as in the
  proof of Theorem 1.5(b). `chain_interval.py` checks the same values.
- Out of scope in the audit: the acknowledgment line names products. It is kept exactly as the task and `targets/ROLES.md`
  require.

## Version 3: code (`code/`)
- New files: `README.md` (md5 7637550fb8a043c27f8fbcd56116bf1a; commands, the file → output → statement map, provenance,
  notation).

  | File | md5 | Output | md5 |
  |---|---|---|---|
  | `constants_c4.py` | c12a305079b26958e8d572c14d336cf9 | `constants_c4_output.txt` | ee3235e7ec8025ddddfba7574d7b8c23 |
  | | | `constants_c4_lam05_output.txt` | 29668bf94817a768870d439609310dc3 |
  | `chain_interval.py` | 81acd1ab082d882bab0817413c232be8 | `chain_interval_output.txt` | b55057a220fc6f6fdcedc79201a8113b | (revision 1; before: 8220895b2648478d67b2e5d087c542ab)
  | `identity_symbolic.py` | a9f386b2a72de378bbf012578dbee070 | `identity_symbolic_output.txt` | 67c7914b63d3bfe6536d703b278601f3 |
  | `xi_fd_check.py` | dd5b79124010c6b8cba04d371618960f | `xi_fd_check_output.txt` | eb65f78f05f92815324e9b88dccf0312 |
  | `xi_sampling_check.py` | 59d6edaaff82afe6fd4553aa6ef6d482 | `xi_sampling_check_output.txt` | d1f91d51c00390fb3c90e95b3050ef86 |
  | `numerics_c4.py` | 5ddbab9bc8f93e76dbdbfa0812aeca2a | `numerics_c4_output.txt` | c94e927841406ab43d1ee513a335a81a |
  | `nb.py` | e43b6584b6c5cb3645de441522a7b8aa | (imported) | |

- Unchanged: `constants_local.py`, `constants_local_output.txt` (version 2, not used by version 3), `geom.py`,
  `test_radon.py`, `test_radon_output.txt` (§6.4).
- Rerun on 2026-12-09 from a copy in /tmp: every script reproduces its recorded output byte for byte, including the three
  unchanged ones. Each takes at most about 3 s. `chain_interval.py` ends with "all checks passed".
- Library versions: Python 3.12.3, mpmath 1.3.0, sympy 1.14.0, numpy 2.5.5, scipy 1.18.1.
- Key computed values:
  - C₄ ≤ 357.5727 (s = 2.65), C₉ ≤ 1.738959·10⁸ (s = 2.80), γ ≥ 1.150086·10⁻¹⁴, C₅ ≤ 1393.8879 (s = 2.742);
  - C_A ≤ 189.2138 and 310.0226;
  - contraction factors 0.49869 and 0.49640;
  - the λ-bounds 0.34926 and 0.47766.
- The new files are not git-ignored; `git status` lists them as untracked.

## Version 3: items flagged for the paper audits
1. **Hostile-only labels.**
   - C₄ = 357.6 and C₉ (Lemma 5.13) are labelled hostile-only in §1.7, as in the verdict. On the paper's range η ≤ 0.01,
     the blind's bound C₄ ≤ 117.2 implies 357.6, but by a different argument. §1.7 says exactly this; an auditor may
     prefer "both" for C₄.
   - Corollary 1.7 in C⁴ is hostile-only.
   - Corollary 1.6 in C⁴ is not in the verdict at all. Its proof is the C⁹ proof with m = 4, ε = min{ε₁, 1/9} and
     Theorem 1.5(b). §1.7 says it was not checked by a separate pass.
2. **Range of Lemma 5.13.** Version 2 stated the normalisation for η ≤ 0.06, with C_M not computed. Version 3 states it for
   η ≤ 0.01, the range on which C₄ and C₉ are certified (fix m12). Step 2 now uses e^{0.06} < 1.5. Nothing in the paper
   needs η > 0.01.
3. **C₉ is quoted as 1.739·10⁸, not 1.74·10⁸.** 2·10⁻⁶/1.74·10⁸ = 1.1494·10⁻¹⁴ falls below the audit's
   1.15·10⁻¹⁴. The enclosure 1.738959·10⁸ supports both 1.739·10⁸ and γ ≥ 1.150086·10⁻¹⁴.
4. **Remark 6.5.**
   - The linearised statements for (E3) and (E4) are the writer's derivation from Lemmas 3.2, 5.2 and 5.4(c), with the
     asymptotics (1 + O(λ))/(πλ) and (2(π²/6 − 1) + O(λ))/(π³λ) at the even k with kβ₀ ∈ [π − 2β₀, π].
   - The Ψ₂ linearisation −(3 + i^k(k² − 1))/6 agrees with the formula in N3 and with the cases k = 0 and k = 2.
   - Everything after "The rest of this remark is heuristic and not proved" is heuristic, from constructor C §§9.2–9.3.
5. **Theorem C5** is included only as the sentence "holds verbatim with the C^m norm for every m ≥ 4" (γ₅ = γ₄). The
   constructor's second closing is not included, and neither are Proposition C, Γ₅, γ₅′ and C₅ (fixes m2–m4 are
   therefore applied only in `code/`).
6. **Scripts as certificates.**
   - `chain_interval.py` is adapted from the hostile audit's own code (`hostile_chain.py`, `hostile_normalise.py`), so the
     certificate for Table 1 and for C₄, C₉ is now the hostile's implementation, with the paper's quoted values. A paper
     auditor should check it independently.
   - The ξ-suprema come from the constructor's script, with the m7 widening.
7. **The verification paragraph (§1.7)** describes the process inside the paper: three passes, hostile and blind, the
   hostile-only items, and the auditors of versions 1–2. The wording is the writer's. It names no product or company, but
   it may be more detail than the paper needs.
8. **Novelty.** "New as far as we can tell" (§1.5) follows the verdict, which re-checked openness on 2026-12-09. The 2026
   survey of Alfonseca, Ryabogin, Stancu and Yaskin is still unread (see version-2 item 9).
9. **Software names.** §5.10 and the remark after Lemma 5.5 name the open-source Python libraries mpmath and sympy, as
   needed for reproducibility. They are not companies; this is flagged in case the naming rule is read more broadly.
10. **Removed material.** The version-2 C⁹ proof (Lemmas 5.1, 5.2, 5.5, 5.7, Table 1) is removed. It survives as Remark
    6.2(i), with the explicit γ (hostile-only) and the statement that its interpolation closes only for M ≥ 8. The
    version-2 revision-1 sentence on C⁸ is subsumed there.
11. **Writer's choices in the proofs.** Points worth rechecking:
    - the Schur-test column bound in Proposition 5.12(i), "by the argument in the proof of Lemma 5.11(e)";
    - the adjoint computation in Proposition 5.12(iii);
    - the use of the sum norm in Lemma 5.1(i) and in Lemma 5.13 (β_M, L_M);
    - the convexity argument for κ₃ in Proposition 5.10, Step 2.
12. **Table 1** quotes C_A as 189.3 and 310.1, the values used in the proofs, not the enclosures 189.22 and 310.03. The
    caption says so.

## Version 3: status
**Version 3: FINAL (see the status line above).** N123 stays **PARTIAL (stronger)**, as in the coordinator's third-pass
verdict.
- New and verified: Theorem 1.5 in C⁴ (both), with explicit constants.
- Open:
  - the symmetric case for a single D (Question (Q));
  - local rigidity in C^m with m < 4 (m = 2, 3: Problem 6.4, Remark 6.5);
  - non-smooth Radon limits such as the affine-regular hexagon.

**Acknowledgments (22 December 2026, 00:26 PT).** The earlier acknowledgment sentence is replaced by the standard one, "The proofs in this paper were generated using Grok Bot using Grok Build." Nothing else changed. `main.tex` md5 7b28ca818da457da97091436ce3757a5, `main.pdf` 46 pages, md5 fdb201991676cd4851891225dd99bfec; four runs, clean log. The paper stays FINAL.
