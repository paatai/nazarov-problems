Curated by Paata Ivanisvili

# STATUS — paper/separated-bumps

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

Version 1.1, 22 December 2026, 20:32 PT (version 1.0: 04:43 PT). Problems N020 and N021. Version 1.1 has one new sentence, a reference to the companion paper `paper/bumps-for-measures` after Theorem 1.6 (`REVISIONS.md`, D); nothing else was changed.

- Title: "The separated bump theorem: a short proof and extensions". 15 pages, `amsart`, 30 references.
- `main.tex` md5 11c44c0c74fb53c1a029ba106ab05313; `main.pdf` md5 efb1f87ef4846aeea6f1e7be9ba4cd87 (version 1.0: `main.tex` md5 8b5f8ca3766ec71cfd491f7c9cfe2ec7).
- Paper audits of draft 2 (md5 5aabd6bdb5c04a1f14b0740294e820e6): `AUDIT_paper_1.md` md5 4aa60379856700123494a50e65e221e2 (fatal 0, major 0, minor 9); `AUDIT_paper_2.md` md5 c2062aaa3d41992489e51c7c2ea23c9a (fatal 0, major 1 on credit, minor 16). List of the changes in `REVISIONS.md`.
- Deviations from the audits: one in wording. Lerner stays among the authors of bounds with an additional factor, because his (5.2) is stated as new there (`REVISIONS.md`, B1).
- Optional results of the auditors are not included, because they were not part of the order: a stronger Theorem 1.4 with a shorter proof, found independently by both auditors, and the right condition on ψ in Section 7.3 for p = 2 (`REVISIONS.md`, C).
- Target: `targets/separated-bumps` (hostile audits A and A2, blind reconstructions A and A2, all positive).
- Compilation: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull boxes. No computation is used in the proofs, so there is no `code/`.

## Priority
The strong type theorem for all Young functions and all 1 < p < ∞ is **not** new. It is due to M. Pavlov (Zenodo, version 1.0, public since 20 December 2026, unrefereed, DOI 10.5281/zenodo.25449018), and so is the idea to use the entropy of ⌊log₂u⌋. The weak type theorem for Young functions follows from his Theorem 1.2 and a theorem of Lacey, Sawyer and Uriarte-Tuero. The abstract and Sections 1.1, 1.2, 1.4, 1.5 and 3.4 say so. The weights in Section 7.3 are a dyadic version of those of Sawano, Sugano and Tanaka (2017).

New as far as we can tell: the proofs in Sections 3 and 6; Theorem 1.1 for growth functions that do not come from Young functions; the additions in Theorem 1.4 to the example of Treil and Volberg; Theorem 1.5 for p ≠ 2, except for the case of Cen; Theorem 1.6 (Lerner's conjecture); the failure of Rahm's conjecture for positive order.

## Statements and checks
Both paper auditors read every proof line by line. The column lists the other checks.

| Statement | Other checks |
|---|---|
| Theorem 1.1 for Young functions; Corollary 1.3 | two independent proofs and a third reading (sheet N020); (a) also in Pavlov's preprint |
| Section 2 (testing theorems, reduction) | both first reports; the two theorems are published |
| Proposition 3.1 with Lemma 3.4 | hostile audit A2 (line by line, VALID); the blind reconstruction proves the consequences in a different way |
| Theorem 1.1 for general growth functions, the factor 1 + I_i, Corollary 1.2 | hostile audit A2 and blind reconstruction A2 (two independent proofs), third reading |
| Theorem 1.4 (optimality), with the normalization at the end of Section 5 | hostile audit A2; the final version of the blind reconstruction A2 has an independent proof of the lower bound for growth functions that vanish on [0,1) and for which Φ(t)/t is nondecreasing (its Section 8.2) |
| Theorems 1.5 and 1.6, strong and weak type | hostile audit A2 and blind reconstruction A2 (two independent proofs), third reading |
| Section 6 (Proposition 6.1) | proof of the sheet N020 |
| Section 7.1, loglog functions with σ ≤ 1 | sheet N021 |
| Section 7.3 (Rahm's conjecture for positive order) | found in the hostile audit A2, simplified and tested numerically by the writer; both paper auditors tested it numerically, too |

## Sources (md5)
`constructor_A.md` c1b95b68a908ce6ef1d558b813627d87, `audit_hostile_A.md` becdc742b25967b380d0f49ee967856a, `blind_reconstruction_A.md` cb220607b2a994f38af3f341a006fb3d, `constructor_A2.md` f63c2e2b4cca5dc234685fc7a2d9bd06 (audited version 3ee03e490d83e73cba629ecc74571124), `audit_hostile_A2.md` eb867d221bfc1d348ba49fdeabc42bbf, `blind_reconstruction_A2.md` 95b6c78dd4f3f0604cd42ac8063ae113 (final version; the version used for the record, 05b8a177eacf126d21d3723af6f7ac2f, has the same proofs of the claims, and the later text adds the exact form of the sparse domination theorem, Section 8.2, numerical tests and literature).

The main proof is that of `constructor_A2.md`. The verified proof for Young functions is Section 6. The packing inequality (3.7) is proved by counting heights (Lemma 3.3), not with the maximal operator of the sheet.
