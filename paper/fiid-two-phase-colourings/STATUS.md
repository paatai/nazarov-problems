Curated by Paata Ivanisvili

# STATUS: paper/fiid-two-phase-colourings

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Title:** *Factor of i.i.d. colourings of the regular trees of degree 7 and 10*. **Pages:** 16, 21 references. **Final version:** 22 December 2026, 09:31 PT.
- **Problem:** N193 (target `fiid-colouring-2`, first report). In the literature the question of Lyons and Nazarov is solved asymptotically: (1+o(1)) d/log d colours (Bernshteyn; Rahman and Virág). This paper is about exact values and says so in the abstract and in Section 1.2. Exact values are known for d = 3, 4, 6, 7, 10; they are open for d = 5, 8, 9 and all d ≥ 11.
- **Companion paper:** `paper/fiid-three-colouring` (final), cited as [C]. This paper uses its Theorem 1.5 (lower bounds for all groups Γ, also for approximate colourings).

| file | md5 |
|---|---|
| `main.tex` | 2427a0379b62cf3be4ccb3639ed6ea81 |
| `main.pdf` | b340cc7cfb5eb8a99ae28780b598fc0f (changes with every build) |
| `REVISIONS.md` (all changes since draft 1) | 7a6f4e5cf236f02e32dd1c004d1e78cb |
| `AUDIT_paper_1.md` (ACCEPT WITH FIXES: 0 fatal, 1 major, 7 minor; final version of the report, its first version had the md5 4b4a627ba3cce89800222920e2e3f911) | 029b5475bae931a12f5cc7941de4071a |
| `AUDIT_paper_2.md` (ACCEPT WITH FIXES: 0 fatal, 2 major, 6 minor) | 9f9464da96c5b18451470079b9a929c6 |
| `code/certificate.cpp` | ca482c484f0e23e4e13ba1eb3b820b90 |
| `code/phase1.py` | 1131ebc30d1f82e858209c7a6635c059 |
| `code/second_check.py` | fa1607228c882716a3b25da963c98d90 |

Both audits read draft 1 (`main.tex` md5 d5da459501dd2bca76713a83376aa5f6). They found no error in a statement or a proof. Audit 1 also read the final text (md5 2427a0379b62cf3be4ccb3639ed6ea81), with all differences to draft 1: ACCEPT, no further fix needed (Section 9 of its report; added to this file at 22:34 PT). All major points concern the introduction (status in the literature, list of the exact values) and a missing warning for simulations.

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed.

## Deviations from the audits
1. *Scope (d = 4, 6; F₂, F₃).* Audit 1, Section 6, wants to leave these results to the companion paper; audit 2, M1, proposes a corollary for F₂, F₃, F₅ and a second proof of the colourings for d = 4 and d = 6. The final text lies between them. Corollary 1.2 stays a statement on F₅. The other values are listed with their sources (abstract, Section 1.1, table (1.3)). Remark 3.3 shows that the criterion of the companion paper is a special case of Theorem 3.2; the polynomial inequality for (4,3) and (6,4) is quoted from there and not proved again.
2. *Random 7-regular graphs.* The two references of audit 1 (B7) and the text of audit 2 (m4) are combined in question (2). Table I of Krząkała, Pagnani and Weigt lists four colours for the degrees 8 and 9 (checked in the source), so the text says "even for the degrees 8 and 9".
3. *Largest spectral radius.* Audit 1 proposes the upper bounds 0.945 and 0.977, audit 2 the rounded values 0.944 and 0.976. The text gives the rounded values, as the sheet does.
4. *Density for d = 10.* "0.24959…" (audit 1: "0.2495…", audit 2: "about 0.2496"), so that it does not seem to contradict the rounded value 0.2496 in Section 1.4.
5. Not used: `code_audit2/optional.diff` (remark on two colour classes, Theorem 1 of the second report of the target). It is verified, but the paper does not need it.

## Statements and how they were checked

| Item | Checked by |
|---|---|
| Theorem 3.2 (criterion), Sections 2–4 | `audit_hostile_A.md`; `blind_reconstruction_A.md` (another proof); both paper audits line by line. The proofs of Lemmas 2.1 and 2.2 and Lemma 5.2 are written differently from the report of the target; both paper auditors checked them completely |
| Proposition 5.1 (the cases (7,3) and (10,4)) | six programs with rigorous arithmetic by five authors: the two of the paper, one in the hostile audit, one in the blind reconstruction, one in each paper audit (`code_audit1/check_paper.py`, `code_audit2/arb_check.py`) |
| Theorem 1.1, Corollary 1.2 | as above; the proof of the lower bound in the companion paper was checked again by audit 1 |
| Remark 3.3 (case without a first phase) | audit 2 (by hand, with computer algebra and numerically); audit 1 (by hand, Section 9 of its report); observed before in `audit_hostile_A.md`, Section 2 (2). The values for d = 4 and d = 6 do not depend on it; they are proved in the companion paper |
| Paragraph on simulations after Table 2 | both paper audits (`code_audit1/phase1_simulation.py`, `phase2_simulation.py`; `code_audit2/two_phase_*`, `amplification.py`) |
| Numerical statement in question (1) (failure for (8,4) and (11,5)) | audit 1, Section 4, no. 4; audits of the target. It concerns the rule of this paper only (see `NOTES_FROM_AUDIT_A2.md`, Section 4) |

## Programs (folder `code`)
Commands, for d = 7 (for d = 10 replace 7 by 10 and 3 by 4):

    g++ -O2 -ffp-contract=off -o certificate certificate.cpp
    python3 phase1.py 7 thresholds_7.txt enclosures_7.txt
    ./certificate 7 3 thresholds_7.txt enclosures_7.txt grid_7.txt
    OPENBLAS_NUM_THREADS=1 python3 second_check.py 7 3 thresholds_7.txt grid_7.txt

The outputs of the last two commands are in `certificate_7.out` and `second_check_7.out`.

## Names in the paper and in the report of the target
The types a_n, b_n, c_n, d_n, L of the report are r_n, b_n, c_n, s_n, e in the paper; the numbers φ_n are ν_n; the polynomials B_n(i) are R_n(i); the thresholds c_n are θ_n. The comments in `certificate.cpp` use φ_n for ν_n.

## Outdated elsewhere
`paper/fiid-three-colouring` (final) lists in its open question (2) the values for 7 ≤ d ≤ 12 as unknown. For d = 7 and d = 10 they are now known. No change was made there. *(Done on 22 December 2026, 19:35 PT: dated note in question (2).)*
