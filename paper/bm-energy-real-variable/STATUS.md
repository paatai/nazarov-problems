Curated by Paata Ivanisvili

# STATUS: paper/bm-energy-real-variable

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- Title: *A real-variable proof of the Beurling–Malliavin energy theorem*. Version 2, 16 pages, 20 references. Merged 22 December 2026, 03:15 PT.
- Problem N151, solved. Targets: `beurling-malliavin-real-variable` (Theorems 1.1–1.5) and `bm-energy-real-variable` (Theorem 1.6, from version 1).
- Paper audits of version 2: `AUDIT_paper_1_v2.md`, `AUDIT_paper_2_v2.md` (code: `code_audit1_v2/`, `code_audit2_v2/`). FATAL 0, MAJOR 0; MINOR 7 and 5, all about credits and
  explanations. Every finding is answered in `REVISIONS.md`.
- Version 1 (*An obstruction to the two-step real-variable proof …*, final, 14 pages, `main.tex` md5 `00fea530c416f3a966f42c599a7268e9`, last commit ef79eb96)
  contained only the obstruction and called the question open. `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `code/`, `code_audit1/`, `code_audit2/` belong to version 1.

| File | md5 |
|---|---|
| `main.tex` | a47461a979730a1399e3fd8e386273bb |
| `main.pdf` (16 pages) | c044bfc81fd321d40459f40a6231e218 |
| `AUDIT_paper_1_v2.md` | 30f569dba311cf99f2952cb87cb6344a |
| `AUDIT_paper_2_v2.md` | 50c457f5e276c7bfe664e14879ab35c0 |
| audited draft of version 2, `main.tex` | 3c787c1e06275e42922874860520dbb2 |
| source: `beurling-malliavin-real-variable/constructor_A.md` | 40274c27c0fec6670e1699025f801aec |
| source: `beurling-malliavin-real-variable/blind_reconstruction_A.md` | 4169e76b3f8163d27810e138c179dd25 |
| source: `beurling-malliavin-real-variable/audit_hostile_A.md` | 96ab0d5fce16a8aa425369c3aa6bd1fe |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or
underfull boxes; auxiliary files removed. No git command that writes was run.

## Deviations from the audits
- None in the mandatory fixes. Where the two audits propose different words for the same point, one of them was taken (see `REVISIONS.md`).
- The optional theorem of the second paper audit (`code_audit2_v2/optional_growth.diff`) is in the paper as Theorem 1.7 with its proof in Section 6.4, after a complete
  line-by-line check at the merge (the auditor asked for a check by another person). It has two readers: its author, the second paper auditor, and the writer of the paper.
  It is in none of the targets and is not claimed on the sheet N151 as part of the solution.

## Statements: source and checks
"Both" = hostile audit and blind reconstruction (level 1) of the target. The column "printed proof" describes the text of the draft; both paper audits have checked every printed proof line by line
(Theorem 1.7: see the last line of the table).

| Paper | Source | Statement checked by | Printed proof |
|---|---|---|---|
| Theorem 1.1 | Theorem A; S3 | both | Section 5.2, as in constructor § 5.4, with Theorem 1.4; second proof in Section 6.3, as in constructor § 4.3 |
| Corollary 1.2 | Corollary D; S4 | both | Section 5.3: constructor § 4.4, cut-off near 0 from the reconstruction |
| Theorem 1.3 | Theorem C; S1 | both | reconstruction § 2; **one change:** Lemma 2.3(d) now follows from (c) by Jensen's inequality (so K = M+6) |
| Theorem 1.4 | Theorem B′; S5 | both, for Ω = 0 on [−1,1] | **new combination**, Section 4 (see 1. below); the hypothesis on [−1,1] is not needed |
| Theorem 1.5 | Theorem B; S2; sheet | both | constructor § 4.2, **simplified** (see 2. below) |
| Theorem 1.6 | Theorem A of version 1 | audits of the first pass and of version 1 | **new**: the upper bound is Lemma 2.1 for −Ω₁; the energy estimate (7.1) is a direct computation |
| Theorem 1.7 | second paper audit, Section 7 | its author and the writer of the paper (at the merge) | Section 6.4: the construction of Theorem 1.5 with η\|J\|^ν in place of η; the one-sided test for a phase τ |
| Lemma 2.1 | reconstruction, Lemma 1.4 | both | same proof, for u ∈ L¹(P) |
| Lemma 2.3 | reconstruction, Lemmas 1.1–1.3, 1.6 | reconstruction, read by the auditor | the approximations in (c) and (e) are shorter |
| Lemmas 5.1, 6.1 | constructor, Lemmas 3 and 4 | hostile audit (5.1: both) | same proofs |
| Lemma 6.2 | (H6) of the constructor | hostile audit | **new short proof** from (2.3) |

## New in the draft, now checked by both paper audits
1. **Section 4 (new combination).** The reconstruction applies the iteration F ↦ max(F, P_ε*F − ηε) to Ω, block by block, with
   a localization lemma. The constructor remarks (§ 5.4) that for even Ω one can minimize an energy over odd g ≥ Ω/x and then pass to xg by the commutator
   identity. Here the iteration is applied to the odd function Ω/x with the cost εη/x. No blocks, no localization and no smallness of single blocks are needed.
   Points: φ_m ∈ L² although F_m need not be in L²; the monotonicity of J_ε; (4.2), which makes the solutions increase as ε decreases; (4.8) for test functions
   that do not vanish near 0; the bound Hg ≥ −C(η+b).
2. **Section 6.2, Steps 2–5 (simplified).** The regularized partition τ_J of the constructor is gone. The measures sit on the maximal heavy cells c themselves,
   and only the truncation length r_c = ℓ(x_c) ≥ |c| is regularized. Heavy cells shorter than 2^(−n)|J| are ignored; this costs the constant 1 in (6.11).
   Points: (6.5), (6.8), (6.9), and that 𝓛 is a partition.
3. Lemma 6.2: Φ − ½log(1+x⁻²) satisfies (2.2).
4. Theorem 1.6: (hΩ₁)′ ≤ C₁ is meant in the sense of (1.2) for Ω₁ ∈ L¹(P); Remark 7.1 connects this with a Lipschitz principal value (the formulation of version 1).
5. The example after Theorem 1.1 (p = ∞, log log singularities on a dense set) is new and elementary.
6. Section 1.4: the credits, in particular Koosis 1983 (§ 2, Lemma 5; § 5), Makarov–Poltoratski (§§ 5.1–5.2), Thompson 1971 (§ 9), Cohen 2025 (Section 2.2), and
   the remark that exponents p < 1 are no restriction. The fixes F1–F3 of the hostile audit are in this section.
7. Is the proof real-variable in the sense of the source (last paragraph of Section 1.4)? Theorem 1.4 uses the approximate energy 𝓔_ε of the iterates; the
   proof through Theorem 1.5 does not. Both paper audits: yes, with this qualification, which is in the paper.

## Not in the paper
- From version 1: see `REVISIONS.md`.
- The duality proof of Theorem B′ (constructor § 5): Section 4 is shorter and does not use weak compactness.
- The results on problem N150 (majorants that vanish on a discrete set; a criterion for full admissibility of e^(−P_ε*Ω)), which were recorded while this draft was
  written. They answer two questions that one would otherwise ask at the end of Section 1. If N150 gets its own paper, a cross-reference should be added in 1.4.

## Numerical checks (evidence only, not mentioned in the paper): `code_v2/`
`check_iteration.py`: Lemmas 4.1 and 4.2 for 18 examples (J_ε never increases; (4.4); equality −1 in (4.5) up to 10⁻³; (hu)′ ≥ −1.4(η+b)).
`check_explicit.py` (with `capfun.py`): Section 6.2 on a normalized block, 12 examples (sum (6.9) ≤ 4, Ω₁ ≥ ⟨Ω⟩_I, (hΩ₁)′ ≥ −5.1η), and (6.9) for families that
accumulate on 45 scales. `check_formulas.py`: (4.3), (4.9), Lemma 6.2, (7.1), energy of log log(1/|x|).

## Outdated sentences elsewhere
No other paper of the project mentions the energy theorem. Sheet N151, catalogue and target notes are up to date (22 December 2026).
