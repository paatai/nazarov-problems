Curated by Paata Ivanisvili

# Status — paper/uniform-density-zero-spectrum

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Title:** *A function with support of finite measure and spectrum of uniform density zero*. **Pages:** 19, 22 references. **Final version:** 22 December 2026, 09:00 PT.
- **Problem:** N161 (target `density-zero-spectrum-3`). The question of Nazarov and Olevskii is answered as it is posed (F in L²(ℝ)). For indicator functions it stays open, and the paper says so in the abstract, in Section 1.4 and in Section 8.
- **Paper audits** (both read draft 1, `main.tex` md5 f62bc7b28ce7e754944c16a339c26422): `AUDIT_paper_1.md` b9cb0ed3a7541feced6e0844aeb6a3b7 (ACCEPT WITH FIXES, 0 fatal, 0 major, 13 minor); `AUDIT_paper_2.md` e61bc11f56dfdce68164fc96dcefcfa6 (ACCEPT WITH FIXES, 0 fatal, 0 major, 6 minor).
- **Checks of the target for the stronger statements** (Theorems 1, 2, 3, Proposition 5.1): `audit_hostile_A3.md` 7459119fbc780189c13afee248156799 (VALID, with the fixes F1–F4), `blind_reconstruction_A3.md` b3e7fad4c8e1812435dd8652a3e4fbca (VALID; Theorem 3(b) from the statement alone, the others with the file of the base theorem and a hint of one sentence). Record: third part of `AUDIT.md` of the target.
- **Applied fixes:** nos. 1–13 of audit 1, M1–M6 of audit 2, F1, F2 and F4 of audit A3 (F3 concerns only a statement file of the target). Complete list: `REVISIONS.md`.

## Deviations from the audits
1. Problem number in the companion paper: audit 1, Section 4, says that Problem 3 is right. The printed number is 2 (M2); checked in the PDF of the companion paper.
2. Audit 1 no. 1 and M4 correct the same sentence. The final text is a shorter combination of both.
3. Audit 1 no. 5: the words "but we do not need it" are omitted, because Section 6.1 uses that the function f in Theorem 3(a) is a Schwartz function.
4. F1: one more sentence. In Kargaev's construction, too, the sizes and the numbers of points added to the spectrum are fixed before the frequencies. This was checked in his Section 6 (English translation, p. 137), and it is close to an idea on which our proof rests.
5. Remark 8.4 is new. Both paper auditors proposed it independently of each other, each with a proof. The author of audit A3 read the final text of the remark and found it correct (record of the target, 09:02 PT). It can be removed without any other change.
6. Not used: a further reference for Remark 8.2 that audit A3 calls optional (Olevskii–Ulanovskii, Israel J. Math. 246 (2021), Section 6).

`AUDIT_paper_2.md`, Section 7, speaks of "Problem 4"; this is Problem 3.

## Statements and how they were checked

| Item | Checked by |
|---|---|
| Theorem 1 (every measurable f; statement A) | audit A3; blind reconstruction A3 (with a different proof); both paper audits |
| Theorem 2 (Schwartz f, arbitrarily slow growth; statement B) | audit A3; blind reconstruction A3; both paper audits. For f ≠ 0 with compact support also `audit_hostile_B.md` and the blind reconstructions A and B |
| Proposition 5.1 (small changes, almost indicator functions; statement C) | audit A3; blind reconstruction A3; both paper audits |
| Theorem 3(a) (power of log R; statement D) | audit A3; blind reconstruction A3 (different bookkeeping, exponent 100); both paper audits |
| Theorem 3(b) (lower bound; statement E) | audit A3; blind reconstruction A3; both paper audits. Direct consequence of Nazarov's inequality, and so credited |
| Theorem 4, Corollary 7.2, Proposition 7.1 (indicator functions) | `audit_hostile_A2.md`; `blind_reconstruction_A2.md`; both paper audits |
| Remarks 7.3, 8.1, 8.2 | both paper audits |
| Remark 8.3 | a sketch without proof; nothing depends on it |
| Remark 8.4(a) (f in C⁴ with compact support) | audit 2 (`code_audit2/optional_1.diff`). Second proof: Theorem MR in Section 4.2 of blind reconstruction A3 covers all f with Σ\|c_(j,m)(f)\|^(1/3) < ∞. Audit 1 has the case of 24 derivatives |
| Remark 8.4(b), (c) (F̂ integrable; impossible for some continuous f) | proved independently by both paper auditors (`code_audit1/optional_which.diff`, `code_audit2/optional_1.diff`); third reading by the author of audit A3. (c) uses Olevskii 1985, Theorem 2.1; audit 2 and the author of audit A3 compared it with the source |

## Files

| File | md5 |
|---|---|
| `main.tex` | 8b0baae7143930867a965993da13abd3 |
| `main.pdf` | 888e8f94e70b3de1e4f77bd703da6211 (changes with every build) |
| `REVISIONS.md` | 0e6008c5c5cafc7d7dec22c75d25ef9f |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The PDF was read once completely, and all pages were looked at. The scripts in `code_audit1/` and `code_audit2/` are evidence only; the paper does not mention them.

Sources of draft 1: `blind_reconstruction_A.md` (md5 a9a6df81a8eb49b9e12fdcd86b668825), `AUDIT.md`, `audit_hostile_B.md` (credits), `constructor_A.md` (Remark 8.3), `constructor_A2_v2.md` with its errata (md5 5fa027772d16130ddcbd5c68307db2fa) and `audit_hostile_A2.md` (Section 7).

## Literature
Opened by at least one auditor: 16 of the 21 references besides the companion paper. Not opened: Benedicks 1985, Amrein–Berthier 1977, Arutyunyan 1984, Kislyakov 1984, Kargaev 1982 (quoted after papers that were opened). Kargaev 1985 was read in the English translation by the auditor A3 and again at the merge.

## Changes elsewhere
- **`paper/density-zero-spectrum`, version 2.2** (`main.tex` md5 20b905e00238bcbee22d275cbf3a9b2c, 22 pages): dated note that the question is answered, in the abstract and in Sections 1.1, 1.4 and 9. No theorem, proof or number changed.
- **Sheet N161:** the two paper lines (this paper: 19 pages, final; the companion paper: version 2.2). `problem.tex` md5 42aca750da397922354f5bbf1c277e1f, 10 pages. The sheet does not contain Remark 8.4.
- **`problems.yaml`:** field `papers`, see `/tmp/coord/yaml/N161_paper.yaml`.
