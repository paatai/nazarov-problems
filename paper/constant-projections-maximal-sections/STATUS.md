Curated by Paata Ivanisvili

# STATUS: `paper/constant-projections-maximal-sections`

Status: draft 1, before the paper audits

- **Title:** Convex bodies with constant projections and constant maximal sections in most directions. **Pages:** 25, 25 references, `amsart`. **Date:** 22 December 2026, 13:18 PT.
- **Problem:** N110 (Bonnesen's question on constant M_K and P_K; Problem 1 of the survey of Alfonseca, Nazarov, Ryabogin and Yaskin). **The question stays open**; the paper says so in the abstract, in Section 1.1 and in Section 9.
- **Targets:** `targets/maximal-sections-projections/` (Theorems 1, 2), `targets/maximal-sections-cartan/` (Theorems 3, 4).
- **md5:** `main.tex` 9831fecc2c22613aff2730b6287d9a1e, `main.pdf` 0fe65b574e265b2e1d004d831096a4a2.
- **Build:** pdfTeX, three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull or underfull boxes. No git command that writes was run.

## Statements and checks

| Statement | Source | Checks before this draft |
|---|---|---|
| Theorem 1 for 3 ≤ d ≤ 6; Theorem 2 for k ≤ 5 | `constructor_A2.md` | hostile audit A2, blind reconstruction A2; on the sheet |
| **Theorem 1 for d ≥ 7 and Theorem 2 for k ≥ 6, with the explicit set a₀ ≤ abs⟨u,e⟩ ≤ a₁** | `audit_hostile_A3.md`, Section 6 ("Theorem A"); `addendum_one_interval.md` | **not on the sheet; `AUDIT.md`, Section 12, calls the cross-check pending.** Two proofs by two readers. The sheet has the weaker form (finitely many intervals of directions, small exceptional set), checked twice (audit A3, blind A3). Section 4 of the paper contains a complete proof for all d ≥ 3 |
| Theorem 3 (a), (b); Propositions 7.4, 7.6, 7.9 | `constructor_A.md`, `constructor_A2.md` (Cartan) | hostile audits A, A2, blind reconstructions A, A2 |
| Theorem 4 (dimension 8, no closeness), Section 8 | `constructor_A3.md` (Cartan) | hostile audit A3 (12:41 PT) and blind reconstruction A3 (12:54 PT): all claims VALID. The form "P_K − M_K constant near one orbit" is stated and proved by both checkers |

## Proofs that differ from the reports: please check these first

1. **Lemma 4.2 (positive kernel), all d ≥ 3.** The identity is reduced to the moments (4.3). For d ≥ 4 the kernel is that of audit A3, Section 6, but positivity is read off from (4.6), and the product formula (4.8) is proved with Gaussian vectors. For d = 3 the kernel is an image measure. No inverse of the averaging operator and no upper bound for the kernel is needed.
2. **Lemma 4.3 and Section 4.3.** The formula for 𝓔[G] gives the upper bound for G by a maximum principle; smoothness follows from the implicit function theorem with the dilatation parameter. The start is a cut-off logarithm with f ≥ 0, so the power series near 0 (Lemma 6 of A2) and the perturbation argument (Lemma 8 of A2) are not needed.
3. **Proposition 7.2.** The cosine transform of the spectral width is computed from the Laplace transform of the cone of positive definite matrices, in place of Saalschütz's sums (constructor) or of the invariance argument (blind reader).
4. **Proposition 7.5.** The constants for m = 2, 4, 8 are obtained by hand from the closed form (7.10); both reports used a computer for m = 4, 8. The constants are not optimal.
5. **(7.16) for m = 4, 8.** The Radon transform estimate is proved for integer orders, with derivatives in u. This is fix G1 of the audit of `constructor_A2.md` (Cartan).
6. Lemma 3.1 uses the exact formula for P_K minus a section from the blind reconstruction A2; Lemma 5.3 is a shorter version of the weighted estimate in both reports; the appendix is `supplement_A2.md`; Section 8 follows the blind reconstruction A3.

Corrections demanded by the audits: A2 R1, R2 (wording "outside a set of positive, arbitrarily small measure") after Theorem 1; A2 R4 in the appendix; Cartan F1 (t > 2 for m = 1) in Section 7.3, F3 in Proposition 7.5, F4 in the citation of both parts of Münzner's paper, G1 as above. The passages of A2 R3 and A3 R3 are not used.

## Section 8 can be removed

All passages on dimension 8 are marked with `%R8`. `code/without_section8.diff` removes them (`patch -p1` inside this folder). Tested: 22 pages, no warnings.

## Overlap with other papers

Nothing is proved twice except the formulas of Section 2 and Lemma 5.1, which are in `paper/bonnesen-counterexample` ([BQ]) and are credited there; the short proofs are repeated so that the paper can be read alone. `paper/bonnesen-sections` ([CS]): Theorem A is used for bodies of revolution, Theorems B and C are quoted. `paper/ball-chords-brightness` ([BC]): other pairs of functions, quoted only.

## Scripts (evidence only, no proof uses them)

`code/check_kernel.py` (Lemma 4.2), `check_volterra.py` (Section 4 from end to end, d = 5, 7, 10), `check_width.py` (Proposition 7.2 for all four m), `check_spectral.py` (Proposition 7.5, exact arithmetic), `check_r8.py` (identities of Section 8, symbolic); outputs in the `.txt` files. The exact equation of Section 6 was not tested again; see the programs of the audits in the target folder.

## Not included, not seen

- `constructor_A4.md` and `constructor_A5.md` (dimensions 14 and 26 without closeness) are not used. If they are recorded, the last sentence of Section 1.3 and item (3) of Section 9 have to be changed.
- Not seen in the original: Saint Raymond 1989 (hence the proof in the appendix), Cartan 1939, Münzner 1980 and 1981, Harish-Chandra 1957, Itzykson–Zuber 1980, Faraut–Korányi 1994, Gardner's book. The theorem numbers in Hamilton 1982 and the sections of Schneider's and Groemer's books are those of the companion paper [BQ]. Bibliographic data of the journal articles: Crossref and arXiv (Saint Raymond: from secondary sources).
- *Before an announcement:* the report of the workshop 26w5574 (2026) names "the Klee and Bonnesen problems" as resolved, without a reference. Section 1.4 quotes it together with Gardner's update of September 2026 ("appear to be open"). Asking one of its authors is still recommended.

## Sources (md5)

`maximal-sections-projections`: `constructor_A2.md` eae139f61492100accced8907c0dc64d, `supplement_A2.md` b504721ed978bcffdea54f170d558a8e, `constructor_A3.md` 500c74150f61f2905b4a219ae578f45e, `audit_hostile_A2.md` cde37f9e598036091d5c3cdb31b1ee0f, `audit_hostile_A3.md` bddfb31d0f6063271eb02b3abcf5de37, `blind_reconstruction_A2.md` fa245e32a53a42abe1b20ff4efdbf4c3, `blind_reconstruction_A3.md` 504d2116f8ab9f08d0d89f096ac2aa68, `addendum_one_interval.md` b53d1ff3f63f876a6116b648dfe41267.
`maximal-sections-cartan`: `constructor_A.md` 832951492ca7398cd0c36d4324e37073, `constructor_A2.md` 0e0177aacc8d85c78c97429bca66650f, `constructor_A3.md` 78b3e41c85d063d587dee40191745677, `audit_hostile_A.md` 9d59f02c6bc3504e4b9729a6c42c626e, `audit_hostile_A2.md` 817c4cd6d92a78fd046e0bd6512e11f2, `audit_hostile_A3.md` c5904cfbeb389159e0764077c1ac94e2, `blind_reconstruction_A.md` 0494054f888db09695773073e23edb1e, `blind_reconstruction_A2.md` 021287b7666e9291b9541272bb5264f6, `blind_reconstruction_A3.md` 83805b9fee15888b67a9509ebd0d8bbb.
