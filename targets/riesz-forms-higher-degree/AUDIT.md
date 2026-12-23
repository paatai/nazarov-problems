Curated by Paata Ivanisvili

# AUDIT — target `riesz-forms-higher-degree` (N037, N041, N045, N050, N056; 22 December 2026, PT)

Limits of three-point (and k-point) arguments for the s-Riesz transform. No problem is solved here for a new pair (s,d). Continuation of `targets/riesz-null-forms-integer/` (Theorems 4–6 there).

## Verdict (22 December 2026, 06:39 PT): VERIFIED (obstructions)

| Statement | Hostile audit A (06:25 PT) | Blind reconstruction A (level 1; 06:16 PT) |
|---|---|---|
| Lemma 1 = R1: testing a proof of the kind (a)–(d) with a pseudo-random measure | VALID | VALID |
| Theorem 1 = R3: for s >= 62, d-s >= 36 and for s >= 32, d-s >= 60 there are functions rho_2, rho_3 >= 0 with the properties (G), (S) for which the Riesz transforms have bounded mean square and the density oscillates at every scale | VALID; the certificates checked again with an own program | VALID, with complete own proof (the existence of the certificates was given) |
| Theorem 2 = R2: for k < s+2 and d-s >= [k/2]-1 the functions vol^(-(d-s)) have constant density and no Riesz force | VALID, with a limited scope (below) | VALID for all k, with complete own proof; also if d-s is an integer |
| Theorem 3 = R4: a non-negative remainder N in a three-point identity with positive semi-definite kernels is zero, for every 1 < s < d | VALID | VALID, with complete own proof (inversion instead of polar coordinates) |
| Section 6: consequences of Chousionis–Prat–Tolsa 2016, Theorem 1.1 | quoted correctly, checked in the source | not part of the statements |

## What the results say, and what they do not say
**They say:** (1) the symmetry, the positive definiteness about every point and the growth of the two- and three-point correlation functions do not imply a bound of the density oscillation by the Riesz transform for the pairs of Theorem 1; (2) adding a non-negative function of three points to the three-point identities of `targets/riesz-square-function/` and `targets/riesz-null-forms-integer/` never helps.
**They do not say that there is no proof with three (or k) points.** The phrase "no proof of degree three / k" of the first version is too strong. Definition 2 lists particular terms, (a)–(d). A trivial inequality with three points is missing: the square of an average around a point a, times the growth deficit Lambda r^s - mu(B(a,r)), integrated over all a in R^d. For k = 3 and 0 < d-s < 1 the functions of Theorem 2 violate it. Also not excluded: kernels whose form is non-negative for positive measures only; arguments with four or more points for the density oscillation. Nothing here is evidence against the statements of the five problems.

## Files
| File | md5 | Remarks |
|---|---|---|
| `constructor_A.md` | 90b4897d19a5d832300affc64e3478ff | audited version 665db3966a4f5d0c0fff640996122454; after that only "Errata after the audit" was added |
| `audit_hostile_A.md` | aa86396ff639ebe5e2f9f6a89be567bc | final |
| `blind_statements_A.md` | ebb587adb9a3f9fd8446eda752c344a9 | level 1: definitions and statements only; `blind_hints_A.md` was not opened |
| `blind_reconstruction_A.md` | f1f579eef1c3fc686322d64cae630fd4 | final, 06:44 PT. At the time of the record (md5 be7f4e944a4ca71b5973a10cd92c57c8) Sections 1–6 with all proofs were complete; after that Section 3.7 was extended and Section 7 (literature) was written |
| `SHEET_TEXT.tex` | 96baa1bb4717f4e603fc8c015f4ef6b9 | text for the five sheets, with instructions |
| `code_A/`, `code_audit_A/`, `code_blind_A/` | | numerical evidence; no proof depends on it |

*Input:* the exact dual certificates of `targets/riesz-null-forms-integer/` (Theorem 6; verified there twice, with independent certificates), used for Theorems 1 and 3(ii).

## Third reading of the blind reconstruction (recorder, 22 December 2026, 06:33–06:39 PT)
All sections once. No gap. Points looked at: exceptional null sets (1.3); the lift for i = 0; the Gaussian formula for integers d-s; for m >= 3 the two commuting non-negative operators on the invariant tensors (3.5), a proof without zonal polynomials; the splitting R^d = R^(d') x R^N (4.1); the variation of G (4.6); the invariance of J under inversion and J(p_s) = 0 (Section 5). The reader is also the author of the hostile audit.

## Fixes required by the audit
G1 (scope), G2 (integrals and limits belong to the class), G3 (smooth averages), G4 (superfluous hypotheses in Theorem 3), G5 (integers d-s), G6 (credit): all in the errata of `constructor_A.md`; G1 and G4 also in `SHEET_TEXT.tex`.

**One check only, not on the sheets:** Proposition 3.2 of the blind reconstruction (06:25–06:45 PT; the family of functions used for Theorem 2 has the required properties exactly if d-s >= ⌊k/2⌋-1 or d-s is a positive integer; the direction "only if" is new there and has been read by nobody else); the violation described above (found and computed by the auditor; audit, Section 3); Theorem 1 for the larger class of proofs that includes the missing terms, if s is an integer or d-s > d_0-s_0+1 (audit, Section 4).

## Known and new
- **Known:** the Wolff energy is comparable with the energy of the density differences for non-integer s (Chousionis–Prat–Tolsa, IMRN 2016, no. 8, 2295–2319, Theorem 1.1). The duality of moment sequences and sums of squares. Positivity of det(I-C^T C)^(-alpha) (Wallach set). That the symmetrized Riesz kernels are not non-negative for s > 1 (Farag 1999 for integers; Prat 2004; Mateu–Prat–Verdera 2005). For n = 2m the kernel |α∧β|^(-δ) is that of the Sin^λ-transform; all its eigenvalues are in Ólafsson–Pasquale, Adv. Math. 229 (2012), 267–293 (arXiv:1103.4557), Theorem 6.4. The duality between proofs of bounded degree and "pseudo-correlation functions" is known in other settings: de Laat–Vallentin, arXiv:1311.3789; Cohn–Salmon, arXiv:2108.10936; Kuna–Lebowitz–Speer, Ann. Appl. Probab. 21 (2011), 1253–1281, Theorem 3.2.
- **New as far as we can tell:** Theorem 1; Theorem 3(i); Theorem 2 as a statement about proofs.
- *Search:* 22 December 2026, 06:21–06:24 PT: twelve arXiv queries, two web searches, Crossref; before that three web searches of the constructor. The blind reconstruction (its Section 7, after 06:20 PT) found no source that contains one of the four statements. The sheets do not call the eigenvalues new; nothing had to be changed there.

## Open
A pair rho_1, ..., rho_k, k >= 4, with bounded Riesz energy and oscillating density; three-point proofs that use the growth condition as in (e2) for non-integer s; kernels that are non-negative for positive measures only.

## Record
Recorded on 22 December 2026, 06:39 PT. All statuses unchanged. The five sheets are edited by another worker, who has other changes in progress; at the time of this record none of them contained the text. *(Later on the same day: the sheet N041 got the complete text and N037, N045, N050 a short version. N056 was solved at 09:05 PT with kernels other than the Riesz kernels; its sheet refers to N041 for the obstruction.)*
