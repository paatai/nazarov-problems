Curated by Paata Ivanisvili

# STATUS — paper/energy-chain, version 2

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Title:** A uniform bound for Nazarov's forced energy-preserving chain. 18 pages, 28 references, `amsart`. Merged 22 December 2026, 07:04 PT.
- **Problem:** N235 (F. Nazarov, "Unsolved problems", problem 7, quoted verbatim in Section 1.1). Answer: yes, with an absolute constant. The value 100 is not proved; the abstract, Section 1.1, the text after Theorem 1 and Section 1.5 say so.
- **Version 2 replaces version 1** ("On Nazarov's L^∞ problem for a forced energy-preserving chain", 23 pages, final since 6 December 2026). Version 1 was written before the theorem. Its results remain correct; the sentences that call the question open are outdated. It is kept in `version_1/`. There only the acknowledgment sentence (`main.tex`, line 815) was replaced by the present one, and `main.pdf` was rebuilt (md5 before this change: `main.tex` 656042bd6ac81ec66360740bad0f030b, `main.pdf` 14c5b45525200f7b93fed988d51e5096).
- `AUDIT_paper_1.md`, `AUDIT_paper_2.md` and `code/` belong to version 1 (identical files are in `version_1/`). Of `code/`, only `chain_numerics.py` is used for version 2: front and largest value in Section 13.

| File | md5 |
|---|---|
| `main.tex` (1020 lines) | `8f7fd1f81f1ceb5944294b3ce3d0f0b9` |
| `main.pdf` (18 pages) | `525ae30683cea41cfc77de9bd5d57fb9` |
| `AUDIT_paper_v2_1.md` (ACCEPT WITH FIXES; 0 FATAL, 0 MAJOR, 7 MINOR) | `86367106183a37739487435fd856bd19` |
| `AUDIT_paper_v2_2.md` (ACCEPT WITH FIXES; 0 FATAL, 0 MAJOR, 8 MINOR) | `37a1bf37a212128db5d27974d65fd06d` |
| `code_audit1_v2/fixes.diff`, `code_audit1_v2/optional.diff` | `e5132a6201413fff2ef70298b055ea42`, `72513dde91ece03009496c6d5929245a` |
| `code_audit2_v2/fixes.diff`, `code_audit2_v2/optional_windows.diff` | `6575a86b02308d7af0ef73002005b3e2`, `d08ec3feeb8ca3f31a17428665b355b0` |
| audited draft 1, `main_v2.tex`, `main_v2.pdf` (in the git history: commit `d268581c`) | `328c1e6c087fa19c20bbf808199a7f37`, `3ae9908437ba8d0912d40da8feba0752` |
| `version_1/main.tex`, `version_1/main.pdf` (with the new acknowledgment sentence) | `c26a9e68c374dc3c6d4405572c6d9d6c`, `4e750d92d13ccd89f64aae38d21286d0` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The new PDF was read once from the beginning to the end as page images.

## Results, and who has checked what

| Statement | Checks |
|---|---|
| **Theorem 1** (0 ≤ u_j(t) ≤ C), **Corollary 2** (scaling, chain on ℤ), Sections 3–9 | hostile audit and blind reconstruction of the target; both paper audits, line by line |
| **Proposition 3** (ring) | target (recorded on the sheet); both paper audits |
| Lemma 2.2 (u_k(t) ≤ 1 + 1.2√(k+5); so 100 for k ≤ 6801) | version 1; the new shorter proof: both paper audits |
| **Proposition 4, Lemma 10.1** (sharp leading term: Σ u_k² ≤ n + C n^{99/100} over n sites) | Found in the hostile audit of the target (`audit_hostile_A.md`, Section 8). **Checked completely by the second paper auditor:** the lemma, and the use in the proof of the present paper. The text of Section 10 was written by the second paper auditor and has had no further reader. Theorem 1 does not depend on it. |
| Proposition 12.1 (contraction, constant forcing), Proposition 12.2 (u_j(t) ≤ 3/4 + √(9/16 + 2t); so 100 for t ≤ 4925) | Weaker than or equal to statements of version 1. The short proofs were written by the first paper auditor and checked line by line by the second (`code_audit2_v2/complements.py`: identities exact, bounds tested on computed solutions). Theorem 1 does not depend on them. |

## Paper audits and merge

Both audits: every statement of the draft is correct as printed, and every proof is complete. The merge changed no statement and no step of a proof of the draft; it removed Remark 3.2 and Remark 1.1(a) (2n + C n^{99/100}), which Proposition 4 replaces. `REVISIONS.md` lists all changes.

Deviations from the audits (all points are answered; here the text differs from a patch):
1. "No functional has to be monotone in time, and none is": the wording of audit 2 is used. Audit 1 proposed "The argument does not use a functional that is monotone in time", but (G2) uses that G(−1,·) is monotone.
2. Volterra lattice: the wording of audit 1 (the invariant sets also exhaust the positive states).
3. Goodman–Lax: the exact sentence of audit 1 on their scheme; Tadmor's terminology from audit 2.
4. Audit 1 wanted a note "superseded" at the top of `version_1/STATUS.md`. It is given above instead, because in `version_1/` only the acknowledgment was to be changed.
5. The long windows have a section of their own (Section 10; Section 9.1 in the patch). `optional_constant_forcing.diff` is not used, because Proposition 12.1(b) contains it.

Not carried over from version 1: the constant 1.12187… instead of 2 in Proposition 12.2 (it gives the value 100 for t ≤ 8779), general weights, convergence on cones as a separate statement, the wake lemma and the other structural facts. They stay in `version_1/`.

## Sources

`targets/energy-chain-2/`: `constructor_A.md` 38b65aa95ec11266d085a15616fd5f90; `audit_hostile_A.md` 08f3613d20568303296cc6770f58ab63 (VALID, no required fixes); `blind_reconstruction_A.md` 12fdbbf1c3dd3078b50d51bb35312176; `AUDIT.md` da9a3481c887d058acffcd994e0d1333. Version 1: `targets/energy-chain/AUDIT.md`.

Two proofs are combined. The frame is the one-scale proof of the constructor. The cone estimate (Proposition 5.1) has the shorter proof of the blind reconstruction (exponential kernel, two-variable function Θ). Its error is C ℓ^{23/25} instead of C ℓ^{82/100}; the later stages only need an exponent below 98/100.

## Checks by computer (evidence, not part of the proofs)

- Identities of Sections 1, 2, 5, 6 and 12: exact, residual 0 (`code_audit1_v2/check_algebra.py`, `code_audit2_v2/identities.py`, `complements.py`). (7.7) with all boundary terms on random states: relative residual at most 3·10⁻¹⁴.
- Lemma 6.1 for κ from 10¹⁰ to 10⁴⁰: ΛF₁ ≤ 4.8 for b < B (proved: 200); F ≤ 2.02 Λ𝒦b for b ≥ B (proved: 91). Lemma 10.1: `code_audit2_v2/inflow.py`.
- Section 13: front and largest value: `code/chain_numerics.py`, `code_audit2_v2/random_data.py`; window averages: `targets/energy-chain-2/code_A/window_averages.txt`, `code_audit2_v2/simulate.py`; random initial values: `code_audit2_v2/random_data.txt`.

## Open

An explicit constant of moderate size, for instance 100. For the value 100 only the sites k ≥ 6802 at the times t > 4925 are left (with version 1: t > 8779).
