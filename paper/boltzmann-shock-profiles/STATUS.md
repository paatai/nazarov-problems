Curated by Paata Ivanisvili

# STATUS — paper/boltzmann-shock-profiles

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

## 29 December 2026, 15:10 PT: note on two later independent proofs, two references

Section 1.3 now says that Theorems 1–5 were new when they were recorded (22 December 2026) and names two later independent proofs that a profile exists for hard spheres at every Mach number: K. Jin (Hexagon 2612.07595, public since 24 December 2026) and D. Wynter (formal proof, DOI 10.5281/zenodo.25736362, public since 28 December 2026). Both are not refereed; we read the statements, not the proofs. Section 1.5 refers to Wynter for uniqueness up to translation at Mach numbers close to 1. The numbers of the later references change. No theorem, proof or number of a statement changed. **The new sentences were not read by the paper auditors.** The paper stays FINAL. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `e8a5c0d160b06400d17c607d82567d73`, `main.pdf` md5 `7326f4bb24b5e2f8c53eda478889c653`, 39 pages (as before). Build: three or more runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no errors, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The text before: `main.tex` md5 `35ac5ed83a4d203fe4a6a0a50ecfb7c5`, `main.pdf` md5 `dca65e9f43d64daa43bf38e51503456f`; the md5 sums and page numbers further below belong to it or to older versions.

## Record of the text before

- Title: "Shock profiles of the Boltzmann equation at every Mach number". 39 pages, `amsart`. Final version of 22 December 2026, 10:16 PT.
- Problem N183 (solved; sheet N183). Targets: `targets/boltzmann-shock-profiles` and `targets/boltzmann-shock-profiles-2`; records: the two files `AUDIT.md` there.
- Theorem 5 (the statement on every profile): proved; hostile audit and two independent blind reconstructions passed (22 December 2026, entry of 17:21 PT; `audit_hostile_F.md`, of `main.tex` with the md5 below, and `blind_reconstruction_F1.md`, `blind_reconstruction_F2.md`, both of level 1, in `targets/boltzmann-shock-profiles`; record: `AUDIT.md` there, "Statement F"). Before that it had one proof and three line-by-line readings. The two reconstructions do not cover the assertions of Theorem 3 for f and those of Theorem 2(d), which A.5 deduces from them: these rest on Theorem 3 in the form of Remark 10.8(i), which has its own checks (A5). `main.tex` and `main.pdf` are unchanged: they contain no remark on the checks.
- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.
- All changes, with an answer to every point of both audits: `REVISIONS.md`.

| File | md5 |
|---|---|
| `main.tex` (1712 lines) | 35ac5ed83a4d203fe4a6a0a50ecfb7c5 |
| `main.pdf` | dca65e9f43d64daa43bf38e51503456f |
| `AUDIT_paper_1_v3.md` (of draft 3) | 4a6341134040f7577f754e4712b67b7c |
| `AUDIT_paper_2_v3.md` (of draft 3) | 722752e6b2030a8ef8be1ad9f705d2fb |
| `AUDIT_paper_1.md` (of draft 1) | 0bd1bb005b399b2bdc4b2487659f0558 |
| `AUDIT_paper_2.md` (of draft 1) | 1712b429ab9f353d9182fafb0f3f067b |

Verdicts: draft 1, both audits ACCEPT WITH FIXES; draft 3 (`main.tex` md5 03a007e536143b4d3738753cb9642b74), both audits ACCEPT WITH FIXES, 0 fatal, 0 major, 3 minor each.

## What is proved, what is not

- **Hard spheres, every Mach number larger than 1:** a profile exists (Theorem 1); bounded density, Gaussian tails, strong convergence (Theorem 2); the profile is smooth, positive everywhere, and converges exponentially with all derivatives (Theorem 3).
- **Kernels |v-v_*|^gamma b(cos theta), 0 <= gamma <= 1, b bounded, not zero almost everywhere:** existence at every Mach number (Theorem 4). Not claimed for them: a uniform bound of the density, convergence in L^1 for every x, Gaussian tails, smoothness, rates.
- **Every axially symmetric profile for hard spheres (Theorem 5):** all moments and Gaussian tails; if the density is in L^2_loc, all properties of Theorems 1–3. (This hypothesis is not needed, see "Not in the paper".)
- **Open, and said so in the abstract and in Section 1.5:** uniqueness, stability, monotonicity, temperature overshoot, width; a value for the rate; whether for weak shocks this profile is the one of Caflisch and Nicolaenko; kernels that are not products, unbounded b, no cut-off, soft potentials; infinite Mach number.
- **On the sheet, but not in the paper:** the BGK model and the finite velocity models (Theorems 4–6 of the sheet).

## How each statement is checked

| Statement | Proofs and checks |
|---|---|
| Theorem 1, printed proof in Sections 2–8 (lattice) | read completely in the two audits of draft 1 and again in the two audits of draft 3 (audit 1: in draft 2, the text is the same); its source by `audit_hostile_A.md` of the second folder; no blind reconstruction of this proof. The theorem has three other complete proofs: `constructor_A2.md` (two hostile audits), `blind_reconstruction_A3.md`, 12.2, `blind_reconstruction_B2.md` |
| Theorem 2, Section 9 | all four paper audits; `audit_hostile_A.md` and `blind_reconstruction_A.md` of the second folder; A4: hostile audit and blind reconstruction |
| Theorem 3, Section 10 | A5: hostile audit and blind reconstruction; the printed text: both audits of draft 3 |
| Theorem 4, Section 11 | A3: hostile audit and blind reconstruction; the printed version on the lattice: all four paper audits |
| Proposition 12.1 (upstream tail) | `audit_hostile_A4.md`, S2; all four paper audits |
| **Theorem 5, Appendix A** | one proof, contained in `blind_reconstruction_A.md` of the second folder, which proves more than it was asked; three readings; the writer of draft 3 also derived every step again; hostile audit F and blind reconstructions F1 and F2, two other proofs. The "Theorem 5" in the hostile audits A2 and B2 and in the audit of the second folder is the existence theorem, not this one |

## Deviations from the audits of draft 3

1. Audit 2, m2: two references instead of one. The survey of Cuesta, Hittmeir and Schmeiser (2009), Section 4, is added, because it treats the BGK model of gas dynamics; the sentence is adapted.
2. No other deviation.

The deviations from the audits of draft 1 are unchanged: Povzner's title as on Math-Net; [ABN] with doi; two points in which the audits had proposed different sentences.

## Not in the paper: optional additions of the audits

They are not fixes, and the order for the merge names only the fixes. They can be applied to the final `main.tex` with `patch -p1` (both tested, no warnings).

- **`code_audit2_v3/final_to_stronger_1.diff`** (39 pages): optional parts 1–3 of audit 1. Theorem 5 without the hypothesis rho in L^2_loc and with a weaker hypothesis on the energy; new Proposition 10.9 (Gaussian lower bound; the total entropy production is the difference of the entropy fluxes of M_- and M_+). Each part has two checks or more: L^2_loc: proof in `blind_reconstruction_A.md`, 6.1(b), read by the recorder (= paper auditor 1), the writer of draft 3 and paper auditor 2; energy: proof of audit 1, checked by audit 2, which had found the same step with the same test function for a slightly stronger hypothesis; Proposition 10.9: two proofs, both read by audit 1, the printed one derived again by audit 2. Audit 1 recommends parts 1 and 3, and part 2 after a second check, which it has now; audit 2 recommends all three.
- **`code_audit2_v3/final_to_stronger_2.diff`** (40 pages): the same, and Theorem 5 without the hypothesis that the total entropy production is finite. This step (Section A.5, "Dense regions near ±infinity" and the paragraphs after it) is due to audit 2. **A second reader, asked by auditor 2 and given only the text of the paper, derived this step and the energy step again: VALID, five minor remarks on the wording (`code_audit2_v3/second_reader_A5.md`), all of them applied in the two diffs. So this step has two checks, its author and this reader.**
- *Wording, not changed in the final text:* remarks M4 and M5 of `code_audit2_v3/second_reader_A5.md` also concern two sentences of the final `main.tex`: in A.5, "the proofs of Lemma 9.4 and of part (c) in Section 9.5 apply to f", one could say how the proof of Lemma 9.4, written for the finite systems, reads for f; in Theorem 5 one could begin with "Let M_± be as in Theorem 1". Both paper audits found the two places correct. Both additions are in the two diffs.
- *Wording proposed by `audit_hostile_F.md` for Appendix A, not applied (no statement changes):* C1, A.5: say that c_2 and R_1 are now the constants which the proof of Proposition 6.2 gives for f; C2, A.1(v): say that no smallness of k_theta is needed; C3: the hypothesis on the energy flux in Theorem 5 is redundant (one proof, no second check).
- *Second proof for the optional part 1 (Theorem 5 without rho in L^2_loc):* `targets/boltzmann-shock-profiles/blind_reconstruction_F1.md`, Section 8 (Theorem 14), found independently on 22 December 2026, 17:13 PT, and read line by line by the recorder of statement F. No hostile audit of this part.
- `REVISIONS.md` gives the status of Theorem 5 as the reason why the abstract does not mention it. This reason no longer exists; the abstract is unchanged.
- One check only, no text prepared: one rate delta for all b < b_0 (`blind_reconstruction_A5.md`, 9.1); convergence for every x for the kernels of Theorem 4 (`audit_hostile_A3.md`, 4(A)).

## Sources

| Source (`targets/…`) | md5 used for the text | md5 with the errata after the audit |
|---|---|---|
| `boltzmann-shock-profiles-2/constructor_A.md` (Sections 2–9) | 6b3b9005842b86e9eec846691e6308a6; draft 1 from 92899fa3c773b44af874db24d82af243 | 4a82449eecad89f3768375c382912ed0 |
| `boltzmann-shock-profiles-2/blind_reconstruction_A.md` (Appendix A) | 59725f2497044f6985321e2e1d49df3d and 42d3f073b0d4ba517e970cd54aaa75c3 | — |
| `boltzmann-shock-profiles/constructor_A2.md` (12.1) | c901abeb73a17991e7e731b71d69dcaa | 4282ec49ebe131ef9577d7495038e12d |
| `boltzmann-shock-profiles/constructor_A3.md` (Section 11) | 7f5aa000f9332ac1f1e448bb27e1e33e | 3f89320e316f4e086b8511000e00ca0e |
| `boltzmann-shock-profiles/constructor_A4.md` (Theorem 2, entropy) | 7f2f00c56f6e506a2bceca98f9e74e59 | 36d89fcf06254f335fdc2baf06c2f3cd |
| `boltzmann-shock-profiles/constructor_A5.md`, `paper_draft2_A5.diff` (Section 10) | a647a4b5f42e72ae7c30cf7bf1473820, 5690e726f5cc557318a0785b99396c09 | 5c3d53c6babda92bb02176d4b6f75529 |
| `boltzmann-shock-profiles/audit_hostile_A5.md` (F1, F2, W2–W4) | 0db9a693c80ef0bd43c2e91aa77843e4 | — |
| sheet N183, `problem.tex` (Theorem 5, positivity, open points) | 13b50c60a6634b4377ab710c70a84b6e | — |
| `code_audit1/fixes.diff`, `code_audit2/fixes.diff` | 6041d5371d6f23e3df043122f01a14ec, 474fe117c326e4d991a7c096d221a4df | — |

The errata change no proof. Deviations of the printed proofs in Sections 2–11 from the reports (since draft 1): the relaxation rate for hot states is kappa + N rho chi(m_2/(rho N^2)); h = exp(-n^3) and kappa = exp(-2n^3) are fixed at once; Section 11 has no lemma on frozen states; the constant in Theorem 2(d) may depend on f.
