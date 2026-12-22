Curated by Paata Ivanisvili

# STATUS — paper/boltzmann-shock-profiles

**Status: draft 2. Both paper audits of draft 1 (ACCEPT WITH FIXES) are applied, part A5 is added. The paper waits for the blinds of the existence theorem and for the audits of the new parts.** Written 22 December 2026, 07:26 PT.

- Title: "Shock profiles of the Boltzmann equation at every Mach number". 33 pages, `amsart`.
- Problem N183. Targets: `targets/boltzmann-shock-profiles` and `targets/boltzmann-shock-profiles-2`.
- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.
- All changes: `REVISIONS.md`.

| File | md5 |
|---|---|
| `main.tex` (1505 lines) | 88fb1e90853cec47e1b54d451094ccc9 |
| `main.pdf` | 1c10b2655746ceb042407c9877d7fce6 |
| `AUDIT_paper_1.md` | 0bd1bb005b399b2bdc4b2487659f0558 |
| `AUDIT_paper_2.md` | 1712b429ab9f353d9182fafb0f3f067b |

## What is proved, what is not

- **Proved, hard spheres:** a shock profile exists at every Mach number larger than 1 (Theorem 1); bounded density, Gaussian tails, strong convergence (Theorem 2); the profile is smooth in (x,v) and converges exponentially with all derivatives (Theorem 3).
- **Proved, other kernels:** existence at every Mach number for |v-v_*|^gamma b(cos theta), 0 <= gamma <= 1, b bounded, b not zero almost everywhere (Theorem 4). For these kernels nothing is claimed about bounded density, Gaussian tails, smoothness or rates.
- **Open, and said so in the abstract and in Section 1.5:** uniqueness, stability, monotonicity (also a temperature above T_+ inside the layer), width; a value for the rate; whether for weak shocks this profile is the one of Caflisch and Nicolaenko; unbounded b, no cut-off, soft potentials; infinite Mach number.

## The proof of the main theorem

The paper contains **one** complete proof of Theorem 1: Sections 2–8, the proof with a lattice of `targets/boltzmann-shock-profiles-2/constructor_A.md`. It was so in draft 1, and both paper audits checked this text. The other proof (part A2, two limits, no lattice) is only described in Section 12.1, with the sentence that no details are given and that nothing depends on it.

Consequence for the open checks: the blinds of part A2 confirm the existence statement by the other route. They do not cover Theorem 1(b) for all s, and they do not cover Theorem 2. For these the blind of `targets/boltzmann-shock-profiles-2/blind_statements_A.md` is the relevant one; at 07:26 PT it was running (there is a folder `code_blind_A`, but no report yet).

## Checks so far

| Statement | Checks |
|---|---|
| Theorem 1, proof in Sections 2–8 | paper audits 1 and 2: proved as printed; `audit_hostile_A.md` of the second folder (07:09 PT): VALID, no proof needs a fix. The other proof (A2): two hostile audits VALID. Blinds A2, B2 pending |
| Theorem 2, Section 9 | paper audits 1 and 2; `audit_hostile_A.md` of the second folder: VALID; A4: hostile audit VALID and blind without corrections for bounded density, continuity, strong limits, local entropy. Gaussian tails: both paper audits and the audit of the second folder, no blind yet |
| Theorem 3, Section 10 (new) | A5: hostile audit VALID with F1, F2 (both included), blind VALID (06:54 PT). **The printed text has not been audited** |
| Theorem 4, Section 11 | A3: hostile audit and blind VALID; the version on the lattice: paper audits 1 and 2 |
| Proposition 12.1 (upstream tail) | auditor of A4 (S2), writer of draft 1, paper audits 1 and 2 |

A5 was stated as conditional on the Gaussian bound in Theorem 2(b). This bound has now been checked in three audits (paper audits 1 and 2, `audit_hostile_A.md` of the second folder), so Theorem 3 is stated without a condition.

## New parts in draft 2, for the audits

1. **Section 10 (pages 20–26) and Theorem 3.** Most important: Proposition 10.1 (constants independent of delta, order of the choices); Proposition 10.2, Steps 1 and 3; Proposition 10.3, Step 1 (contact points, the left half-line) and Step 4 (gamma); Proposition 10.5 (the iteration in L^2); Proposition 10.7, (1) with the case beta = 0 (F1) and (3) (derivatives at xi = 0).
2. **Remark 10.8** (which properties of f are used; polynomial weights, F2) and the sentence after Theorem 3.
3. Section 1.3 (credits) and Section 1.5.
4. Small additions in the old part: Lemma 3.2 (hypothesis), Section 7.3, Step 3 (measurability), first paragraph of Section 8 (meaning of "dense"), Section 8.3 (representative in x), Section 9.4 (c_0 <= 1; the lattice point in Step 2), Section 11.4 (lambda).

## Deviations from the audits

1. Audit 1, minor 2 and audit 2, m3 are the same point; the sentence of audit 1 is used.
2. Audit 1, minor 5 and audit 2, m5 are combined.
3. Audit A5, W1 (state the theorem as conditional) is not needed any more, see above.
4. The title of Povzner's paper is given as on Math-Net ("On the Boltzmann equation …"); [ABN] has the doi of audit 2.
5. Not included, because they have only one check and were not asked for:
   - `code_audit1/optional_entropy.diff` (Gaussian lower bound for f; the total entropy production is exactly the difference of the entropy fluxes). With Theorem 3 there is a short proof, half a page: `targets/boltzmann-shock-profiles-2/optional_lower_bound_and_entropy.tex`. It fits after Remark 10.8, and the paper then has 34 pages. It was written by the writer of this draft and has not been audited.
   - `blind_reconstruction_A5.md`, 9.1: one rate delta for all b < b_0.

## If a check fails

- **Section 10** can be removed together with Theorem 3, the sentence before and the paragraph after it, the paragraph "Smoothness and rate of convergence" in 1.4, the clause on smoothness and exponential convergence in the abstract, the first sentence of 1.5, the last two sentences of 1.3, half a sentence in 12.3 and the entries [BD], [CIP], [Gr2], [GMM], [Li], [Wen]. In 1.5 the sentence "We do not prove pointwise bounds, smoothness or a rate of convergence for strong shocks" comes back. Nothing in Sections 2–9, 11 and 12 depends on Section 10.
- **Section 11** can be removed together with Theorem 4, the paragraph before it, the last paragraph of 1.4, the sentences on general kernels in the abstract and in 1.5, "The supremum argument is the one that extends to gamma < 1" in 12.1, and 12.4. Nothing else depends on it.
- **Section 9.4 (Gaussian tails)** alone: Theorem 2(b) is dropped, the weight in Theorem 2(c) is a power of 1+|v| (use Proposition 5.4), and Theorem 3 is stated with powers of 1+|v| as in Remark 10.8(ii).

## Sources

| Source | md5 | used for |
|---|---|---|
| `targets/boltzmann-shock-profiles-2/constructor_A.md` | 6b3b9005842b86e9eec846691e6308a6 (draft 1 was written from 92899fa3c773b44af874db24d82af243) | Sections 2–8, 9.1–9.5 |
| `targets/boltzmann-shock-profiles-2/audit_hostile_A.md` | 53251ff1807eb81f8f2ae6fcd9750612 | no change needed; its F1 is in the proof of Theorem 2(d) |
| `targets/boltzmann-shock-profiles/constructor_A2.md` | c901abeb73a17991e7e731b71d69dcaa | Section 12.1 |
| `targets/boltzmann-shock-profiles/constructor_A3.md` | 7f5aa000f9332ac1f1e448bb27e1e33e | Section 11 |
| `targets/boltzmann-shock-profiles/constructor_A4.md` | 7f2f00c56f6e506a2bceca98f9e74e59 | Theorem 2, entropy bound |
| `targets/boltzmann-shock-profiles/constructor_A5.md` | a647a4b5f42e72ae7c30cf7bf1473820 | Section 10 |
| `targets/boltzmann-shock-profiles/paper_draft2_A5.diff` | 5690e726f5cc557318a0785b99396c09 | text of Section 10 |
| `targets/boltzmann-shock-profiles/audit_hostile_A5.md` | 0db9a693c80ef0bd43c2e91aa77843e4 | F1, F2, W2–W4 |
| `targets/boltzmann-shock-profiles/blind_reconstruction_A5.md` | aaadf5a3c9906c159165e032856d2648 | VALID, no correction |
| `targets/boltzmann-shock-profiles/audit_hostile_A3.md` | fd00307084daadffd698832be874fea7 | W1 and W4 (wording) |
| `code_audit1/fixes.diff`, `code_audit2/fixes.diff` | 6041d5371d6f23e3df043122f01a14ec, 474fe117c326e4d991a7c096d221a4df | all fixes |

Deviations of the printed proofs from the reports (from draft 1, unchanged): the relaxation rate for hot states is kappa + N rho chi(m_2/(rho N^2)); h = exp(-n^3) and kappa = exp(-2n^3) are fixed at once; Section 11 has no lemma on frozen states; the constant in Theorem 2(d) may depend on f.
