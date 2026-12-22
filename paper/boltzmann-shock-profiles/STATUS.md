Curated by Paata Ivanisvili

# STATUS — paper/boltzmann-shock-profiles

**Status: draft 3. The results are verified and N183 is recorded as solved (sheet N183, 22 December 2026); one statement, Theorem 5, has one proof and one reader, as on the sheet. The paper waits for audit 1 and audit 2 of the parts that no paper audit has seen: Section 10 and Appendix A.** Written 22 December 2026, 09:11 PT.

- Title: "Shock profiles of the Boltzmann equation at every Mach number". 39 pages, `amsart`.
- Problem N183. Targets: `targets/boltzmann-shock-profiles` and `targets/boltzmann-shock-profiles-2`; records: the two files `AUDIT.md` there.
- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.
- All changes: `REVISIONS.md`.

| File | md5 |
|---|---|
| `main.tex` (1705 lines) | 03a007e536143b4d3738753cb9642b74 |
| `main.pdf` | f484d88bc299d32a2d0865a41108bc12 |
| `AUDIT_paper_1.md` (of draft 1) | 0bd1bb005b399b2bdc4b2487659f0558 |
| `AUDIT_paper_2.md` (of draft 1) | 1712b429ab9f353d9182fafb0f3f067b |

## What is proved, what is not

- **Hard spheres, every Mach number larger than 1:** a profile exists (Theorem 1); bounded density, Gaussian tails, strong convergence (Theorem 2); the profile is smooth, positive everywhere, and converges exponentially with all derivatives (Theorem 3).
- **Kernels |v-v_*|^gamma b(cos theta), 0 <= gamma <= 1, b bounded, not zero almost everywhere:** existence at every Mach number (Theorem 4). Not claimed for them: a uniform bound of the density, convergence in L^1 for every x, Gaussian tails, smoothness, rates.
- **Every profile for hard spheres (Theorem 5):** all moments and Gaussian tails; if the density is in L^2_loc, all properties of Theorems 1–3.
- **Open, and said so in the abstract and in Section 1.5:** uniqueness, stability, monotonicity, temperature overshoot, width; a value for the rate; whether for weak shocks this profile is the one of Caflisch and Nicolaenko; kernels that are not products, unbounded b, no cut-off, soft potentials; infinite Mach number.
- **On the sheet, but not in the paper:** the BGK model and the finite velocity models (Theorems 4–6 of the sheet).

## How each statement is checked

| Statement | Proofs and checks |
|---|---|
| Theorem 1, printed proof in Sections 2–8 (lattice) | the printed text was read completely by paper audits 1 and 2, the report from which it was written by `audit_hostile_A.md` of the second folder; no blind reconstruction of this proof. The theorem has three other complete proofs: `constructor_A2.md` (two hostile audits), `blind_reconstruction_A3.md`, 12.2, `blind_reconstruction_B2.md`. Part (b) for all s is also proved in `blind_reconstruction_A.md` of the second folder |
| Theorem 2, Section 9 | paper audits 1 and 2, `audit_hostile_A.md` and `blind_reconstruction_A.md` of the second folder; A4: hostile audit and blind |
| Theorem 3, Section 10 | A5: hostile audit and blind. Its hypothesis, the Gaussian bound, is verified. **The printed text has not been audited.** Positivity everywhere: argument of the sheet, after Theorem 1 there |
| Theorem 4, Section 11 | A3: hostile audit and blind; the printed version on the lattice: paper audits 1 and 2 |
| Proposition 12.1 (upstream tail) | `audit_hostile_A4.md`, S2; paper audits 1 and 2 |
| **Theorem 5, Appendix A** | **one proof, one reader** (next section). **The printed text has not been audited** |

## Statements with one proof and one reader

1. **Theorem 5 (every profile); this is part (2) of the sheet.** Statement as on the sheet; in the text after it: "Theorem 5 has one proof, which was checked line by line by a second reader." Proof: `targets/boltzmann-shock-profiles-2/blind_reconstruction_A.md`; second reader: the recorder (`targets/boltzmann-shock-profiles/AUDIT.md`, "Statements for every solution"). The printed proof compared with that text:
   - A.1–A.4 (moments, Gaussian bound) follow its Sections 1, 3, 4. Lemma 1.4 there is replaced by Lemmas 2.1(iii) and 2.2 of the paper.
   - A.5 (density) is the argument of its Section 6.1 in the version of 07:27 PT, with Proposition 6.2, Section 9.5 and Lemma 9.2 of the paper in place of its 5.2, 5.3 and Lemma 1.4.
   - The inequality for the total entropy production is proved with Theorem 3; this is shorter than its 6.4 and 6.5 and is new here.
2. **Remark 10.8(ii)** (powers of 1+|v| instead of the Gaussian weight): F2 of `audit_hostile_A5.md`, checked by the writer of drafts 2 and 3.

**The hypothesis "rho in L^2_loc" can probably be dropped.** The recorder read the version of 07:27 PT of `blind_reconstruction_A.md` (md5 59725f2497044f6985321e2e1d49df3d, in git). The version of 07:31 PT (md5 42d3f073b0d4ba517e970cd54aaa75c3, the one listed in `AUDIT.md`) proves the statement without this hypothesis, in 6.1(b). The writer of this draft read the new step line by line and found no gap. Because the paper follows the sheet, Theorem 5 keeps the hypothesis, and the text does not say that its necessity is unknown. Ready to apply (tested, 39 pages): `targets/boltzmann-shock-profiles-2/every_profile_without_L2.diff`. Decision: coordinator.

## For the two audits

No paper audit has seen:
1. **Section 10** (pages 20–26) with Theorem 3. Check first: Proposition 10.1 (constants independent of delta); Proposition 10.2, Steps 1 and 3; Proposition 10.3, Step 1 (contact points, the left half-line) and Step 4 (gamma); Proposition 10.5 (iteration in L^2); Proposition 10.7, (1) with beta = 0 and (3); the paragraph "Positivity" in 10.6; Remark 10.8.
2. **Theorem 5 and Appendix A** (pages 3 and 32–37). Check first: (A.4) and Duhamel's formula (A.5) for a solution with unknown moments; Lemma A.1, Steps 2–4 (the moving level, the sign of D, both ends); the recursion in A.4, (3) and (4); A.5: the transfer of Proposition 6.2, the iteration of (A.20), and the inequality H_f <= H_infinity.
3. Sections 1.3 (credits), 1.4 (last paragraph) and 1.5.
4. Small changes in the old part since draft 1: see `REVISIONS.md`, draft 2, items 4–28 and draft 3, items 5–9.

The proofs in Sections 2–9 and 11 and Proposition 12.1 are those of draft 1 with the fixes of its two audits.

## Deviations from the audits of draft 1

1. Audit 1, minor 2 and audit 2, m3 are the same point; the sentence of audit 1 is used.
2. Audit 1, minor 5 and audit 2, m5 are combined.
3. The title of Povzner's paper is given as on Math-Net ("On the Boltzmann equation …"); [ABN] has the doi of audit 2.
4. Not included, one check only, not on the sheet: the Gaussian lower bound for f and the exact value of the total entropy production (`code_audit1/optional_entropy.diff`; shorter: `targets/boltzmann-shock-profiles-2/optional_lower_bound_and_entropy.tex`); one rate delta for all b < b_0 (`blind_reconstruction_A5.md`, 9.1); convergence for every x for the kernels of Theorem 4 (`audit_hostile_A3.md`, 4(A)).

## If a check fails

- **Appendix A** can be removed together with Theorem 5 and the text around it, the last paragraph of 1.4, "and Theorem 5 in Appendix A" in 1.4, the mention in 1.5, and "; see also Theorem 5" after Theorem 3. Nothing else depends on it.
- **Section 10** can be removed only together with Appendix A.5, (b) of Theorem 5, Theorem 3, the text around it, the paragraph "Smoothness and rate of convergence" in 1.4, the clauses on smoothness and exponential convergence in the abstract and in 1.5, the last two sentences of 1.3, half a sentence in 12.3 and the entries [BD], [CIP], [Gr2], [GMM], [Li], [Wen].
- **Section 11** can be removed together with Theorem 4, the paragraph before it, the paragraph "Other kernels" in 1.4, the sentences on general kernels in the abstract and in 1.5, one sentence in 12.1, and 12.4. Nothing else depends on it.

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
