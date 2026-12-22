Curated by Paata Ivanisvili

# STATUS — paper/boltzmann-shock-profiles

**Status: draft 1, before the paper audits.** Written 22 December 2026, 06:16 PT.

- Title: "Shock profiles of the Boltzmann equation at every Mach number". 26 pages, `amsart`.
- Problem N183. Targets: `targets/boltzmann-shock-profiles` and `targets/boltzmann-shock-profiles-2`.
- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.

| File | md5 |
|---|---|
| `main.tex` (1171 lines) | eaa968fa52acedb366a12fa7c5580f9f |
| `main.pdf` | fe6bf02b9852424f758a253ed92976ec |

## Sources

| Source | md5 | used for |
|---|---|---|
| `targets/boltzmann-shock-profiles-2/constructor_A.md` (second proof) | 92899fa3c773b44af874db24d82af243 | Sections 2–8 (main proof), 9.1–9.5(a)–(c) |
| `targets/boltzmann-shock-profiles/constructor_A2.md` (first proof) | c901abeb73a17991e7e731b71d69dcaa | Remark 11.1; the statement of Theorem 1 |
| `targets/boltzmann-shock-profiles/constructor_A3.md` | 7f5aa000f9332ac1f1e448bb27e1e33e | Section 10 |
| `targets/boltzmann-shock-profiles/constructor_A4.md` | 7f2f00c56f6e506a2bceca98f9e74e59 | Theorem 2 (statement of the structure, entropy bound in 9.5(d)) |
| `targets/boltzmann-shock-profiles/constructor_A.md` | 64828a200904bbf791d64a00c727ae0e | jump conditions, topological argument (Section 4, 6.2) |
| `audit_hostile_A2.md` | 384460dcd867750ce32aa8b07576b3e8 | wording W1–W5 |
| `audit_hostile_B2.md` | 24fba681dd878d62ffc2f6399afff927 | F1–F3 |
| `audit_hostile_A4.md` | 1abe88ff5d865441368d6e733da6fba0 | W1–W3 of that report, supplement S2 |

## Results and where they were checked

| Statement | Checks so far |
|---|---|
| Theorem 1 (existence for hard spheres, (a), (c), (d)) | first proof: two hostile audits VALID; the proof printed here is the second, independent one, read by the coordinator and re-derived line by line by the writer |
| Theorem 1(b) (all moments, constants independent of the Mach number) | second proof; for moments up to 7/2 also the first proof; Section 10 gives another proof for the shells |
| Theorem 2(a), (c), (d) (bounded density, continuity, strong limits, entropy) | A4: hostile audit VALID; here with the proof of the second constructor for (a), (c) |
| Theorem 2(b) (Gaussian tails, Proposition 9.5) | only in the second proof; full proof in 9.4; please check it with care |
| Theorem 3 (cut-off potentials, Maxwell molecules) | A3, audits running. The estimates of A3 are carried over to the lattice systems (Section 10); this version has not been audited |
| Proposition 11.1 (the profile is not in L^2(1/M_-) if T_+ > 2T_-) | found independently by the auditor of A4 (supplement S2) and by the writer; full proof in 11.3 |

## Deviations from the reports

1. Relaxation rate for hot states: beta = kappa + N rho chi(m_2/(rho N^2)) instead of kappa + (rho m_2)^{1/2} theta(...); it is smooth and has the same size on hot states. For the general kernels N^gamma rho.
2. Lattice spacing h = exp(-n^3) and kappa = exp(-2n^3) are fixed at once (no "small enough" clauses).
3. The bound of the mass on intervals (Proposition 5.5(ii) of the second proof) is not needed, because it follows from the bound in L log L; it is dropped.
4. Section 10: no lemma on frozen states. Hot states are excluded because their energy would sit in boundedly many shells, each of which carries at most CP.
5. Lemma 7.2 (equality in the H-theorem, functions that are only integrable) is proved in the text (fix F3).
6. The constant in Theorem 2(d) may depend on f (compactness); the other constants depend only on (j,P,E).

## If a check fails

- **Section 10 (A3)** can be removed together with Theorem 3, the paragraph before it, the last paragraph of 1.4, the sentence on general kernels in the abstract, the first paragraph of 11.1 from "The supremum argument" on, and 11.4. Nothing else depends on it.
- **Section 9 (A4)** can be removed together with Theorem 2, the paragraphs around it, the sentence in the abstract, 11.3 and the second sentence of 11.2. Nothing in Sections 2–8 and 10 depends on it.
- **9.4 (Gaussian tails)** alone can be removed: then Theorem 2(b) is dropped, and in (c) the weight exp(b|v|^2) is replaced by (1+|v|^2)^k; use Proposition 5.4 in 9.5(c).

## Points that a referee should check first

1. Lemma 3.1, (3.2)–(3.5): symmetry of the rates and exact conservation on the lattice.
2. Lemma 5.1 (hot Maxwellians) and Lemma 5.2 with the two parts of beta.
3. Proposition 5.3: (5.7), (5.8), the step from the bound in the mean to the pointwise bound; the constant must not depend on n and on the Mach number.
4. Proposition 6.2 (dense gas) and Proposition 6.3 (exactly two rest points).
5. Proposition 7.3, Steps 2 and 3; Section 8.2 (choice of the piece).
6. Section 9: Lemma 9.1, Proposition 9.3; 9.4 (bootstrap in b).
7. Section 10: Lemma 10.2 (three contributions, (10.7)), Lemma 10.3, Step 3, Proposition 10.4 (order of the choices).
