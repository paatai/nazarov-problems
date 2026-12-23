## Version 1.1 (21:10 PT, 22 December 2026): a note on what a later paper proves about the open questions; the paper stays FINAL

Section 8 (open questions) has a dated note. The later paper `paper/coefficient-problem-banach` solves the coefficient problem in every Banach space with the dual condition up to a power of the logarithm. So both general questions of Nazarov and question (2) have positive answers up to such a power; the bound in Theorem 8(a) is improved, and there is a bound for the finite-dimensional question in (4). The questions (2)–(4) themselves stay open. The later paper is added to the references as [10]; the entries after it have moved by one.
No theorem, proof or number of a statement changed. The author line is unchanged. The first page carries no version line. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
Acknowledgments: standard acknowledgment sentence.
18 pages. `main.tex` md5 `510c1730a87fd66f16ec9481ae6bc767`, `main.pdf` md5 `90b8ee6a6bf93b40ab25c0066ee6a4fd`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here.
The version before: `main.tex` md5 `e8d28f9f336520196417da8989250cbf`, `main.pdf` md5 `fd851e700f1c1fe44254a5472dbe535e`; its record follows.

Curated by Paata Ivanisvili

# STATUS: "Large spaces and the coefficient problem for uniformly convergent Fourier series"

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Date:** 04:01 PT, 22 December 2026. **Pages:** 17. **Problems:** N139 (F. Nazarov, *The Bang solution of the coefficient problem*, Algebra i Analiz 9 (1997), no. 2, 272–287; question on U(𝕋), pp. 283 and 286): solved. N141 (duality, p. 273) and N142 (finite subfamilies, p. 282): partial results; both questions stay open in general, and the paper says so in the abstract, in Section 1.3 and in Section 8.
- **Targets:** `targets/coefficient-problem-u/` (Sections 3, 4), `targets/large-spaces-2/` (Sections 5–7). Verdicts: `AUDIT.md` in both folders.
- **md5:** `main.tex` e8d28f9f336520196417da8989250cbf, `main.pdf` fd851e700f1c1fe44254a5472dbe535e. The md5 of the PDF changes with every build.
- **Paper audits:** `AUDIT_paper_1.md` 5508976a3dd6ce9ac5563f0102257b8a (ACCEPT WITH FIXES, 0 fatal, 0 major, 4 minor); `AUDIT_paper_2.md` 829e7968b0dab211f7d5f8782519e40e (ACCEPT WITH FIXES, 0 fatal, 0 major, 1 minor). Both read all of draft 1, `main.tex` de680d32e9b07348304bdd64c14ab4c6, and found all proofs complete and correct.
- **Changes against draft 1:** four places, see `REVISIONS.md`.
- **Compilation:** `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed.
- The paper relies on no computation; there is no folder `code/`.
- **Scope.** One paper, as the coordinator preferred: N139 is the main theorem, the general theorems of N141 and N142 are the second part. All proofs fit in 17 pages.

## Results

1. **Theorem 1, Corollary 2.** U(𝕋) is large for every Bessel family with ∫|ψ_j| ≥ β; ‖F‖_U ≤ C₀β⁻³log(2/β). Under the Bessel inequality: large if and only if inf ∫|ψ_j| > 0.
2. **Theorem 3.** The same for every Banach space in which the bounded functions are approximated in L² with error δ at a cost A·exp(bδ^(−α)), α < 2/3; for a cost Aδ^(−θ) the constant is C(θ)β^(−3−3θ)A. **Corollary 4.** For these spaces, if ‖f‖_X ≥ c₀‖f‖_p with p > 2: large ⟺ dual condition ⟺ finite subfamilies ⟺ inf ∫|ψ_j| > 0. **Proposition 4.2.** Arbitrary finite cost: solution for all sequences in ℓ^p, p < 2, and characterization of these spaces.
3. **Theorem 5, Corollary 6.** Condition on the closed span Z of the functionals in X*: convex of order 2 (complex scalars: 2-uniformly PL-convex; real scalars: 2-uniformly convex), or, for real scalars, isomorphic to a subspace of L¹(ν). **Proposition 5.1** (dual spaces, explicit constant kβ²/M). **Proposition 5.3** (Theorem 5 does not contain Theorem 1).
4. **Theorem 7.** Homogeneous spaces on 𝕋: finite largeness that is stable under small perturbations implies largeness.
5. **Theorem 8.** Consequences of the dual condition: (a) largeness outside a set of small mass; (b) hereditary dual condition implies largeness, constant 32c⁻³.

## Which checks cover what

CA, HA, RA = `constructor_A.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md` in `targets/coefficient-problem-u/`; ca, ha, ra, rb, rc, hc = `constructor_A.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md`, `_B.md`, `_C.md`, `audit_hostile_C.md` in `targets/large-spaces-2/`. **Both paper auditors read every row of the table line by line and found it complete and correct**, apart from the missing step in Section 8, (2); the last column lists the checks before the paper. So the statements that had at most one independent check before (in bold) now have at least two.

| Paper | Proof used | Checks before the paper |
|---|---|---|
| Theorem 1, Corollary 2, Section 3 | RA, Sections 2–4 (text of the sheet N139) | RA is a blind reconstruction, read line by line by the auditor; CA has a different proof, hostile audit HA: VALID |
| Theorem 3, cost Aδ^(−θ), θ < 1 | as in the next line | two proofs (CA with HA; RA, Section 5) |
| Theorem 3, every θ and exp(bδ^(−α)); Lemma 4.1 | RA, Section 7 | **one proof and one independent line-by-line check** (`AUDIT.md`, "Level of verification of the additions"); simulation by the auditor |
| Corollary 4 | HA, Section 4 | auditor, recorder; short |
| **Proposition 4.2** | RA, Section 7 (Remark 2) and Section 8 | **one proof and one independent line-by-line check**; the text is condensed |
| Remark 3.1 | HA, S1 and S2, with the reductions written out | **auditor only** |
| Remark 3.2 | sheet N139; in substance Nazarov's Remark 1 | auditor; computed again and tested numerically for n = 2, 3, 5, 10 |
| Proposition 5.1 | rb, Section 2 | ca (constant kβ²/(2M)), ha, rb, ra; here one argument for both scalar fields |
| Proposition 5.2, Theorem 5, Corollary 6 | sheet N141 (ix) | two independent proofs (ha, Section 6; rc), hostile audit hc: VALID; **the condensed text of the sheet had been read by its writer only**; the change of density (5.4) is written out here with two citations |
| Section 5.4 | hc, Sections 2, 3 | hc |
| **Proposition 5.3** | hc, Section 4.1, and Remark 2 of `AUDIT.md` | **its author only**; the last step is new in form (test function (1−|w|²)^(1+τ) instead of Green's formula) |
| Theorem 7, Lemmas 6.1, 6.2 | rb, Sections 5, 7, 10 | general statement: rb and ra (Proposition K), independent of each other; (a), (b) also ca, ha |
| Remark 6.3 | rb, Section 6 | ca, ha, rb, ra (as Theorem 4 there); here derived from Lemma 6.2 |
| Theorem 8(a) | rb, Section 4 | ca, ha, rb, ra; the finite and the countable case are treated together, other numerical constants |
| Theorem 8(b), Remark 7.1 | rb, Section 3; Section 9, item 5 | ca, ha, rb, ra |
| Section 8, (2) and (3) | HA, Section 4 (general remark); sheet N141 | auditor; short. **The last step of (2) is new in the final version** (`REVISIONS.md`): idea of both paper auditors, text of the merge, first read by its writer only. *Second reading (coordinator, 22 December 2026, 19:55 PT): correct, no change* |
| Section 8, (4) | ha, Section 4; ra, Section 6 | with Proposition 3.5 of `paper/large-spaces` |

## Deviations from the audits

- Section 8, (2): the texts of the two audits are merged into one, which is more general than that of audit 2 and more explicit than that of audit 1 (`REVISIONS.md`). Everything else is applied in the words of audit 1.
- The optional additions S1 and S2 of audit 1 are not included (`REVISIONS.md`).

## Deviations from the reports and from the sheets

- All theorems are stated for real and for complex scalars together; "convex of order 2" is the common name for the condition (1.7).
- Lemma 2.3 gives trigonometric polynomials (Fejér means instead of Poisson means).
- Fixes of HA: F1 (meaning of uniform convergence) in Section 1.1; F2 ("a variant of Nazarov's form of Bang's argument") in Section 1.5; F3 in Section 8. Fixes of ha and hc: F1–F5, C1–C5, C7 where the statements are used; C6 (matrix units of K(ℓ²)) does not occur.
- *Not in the paper:* `extension_predual_of_Hinfty.md` (Theorem B; not checked by a second person); ra, Section 4.3 (better constant in Theorem 8(a) for complex scalars; one reader); Theorem 7 of ca (from countable to finite families for U(𝕋)), because Theorem 1 answers the question; hc, Sections 4.2 and 4.3 (Theorem 3 does not contain Theorem 5; the L¹ case of Theorem 5 follows from Theorem 3 with a worse power of β), one check only.

## Sources and bibliography

- *Nazarov 1997.* The passages quoted or cited were read in the machine-read full text of the Russian original at Math-Net.Ru (aa774): p. 272 (definition, one constant for all sequences), 273 (conjecture; U(𝕋) as an exception; bounded orthonormal families), 282 (finite subfamilies), 283–284 (U(𝕋)), 286 (concluding remarks). Printed page heads are visible in that text only for 273, 282, 284 and 287. Pages 283 and 286 are inferred: the passages stand directly before the heads of 284 and 287. Paper audit 1 read the same full text and found all six numbers right; paper audit 2 had no access to it. The English quotation is from the author's file `coe.tex` (archived copy); it agrees in content with the Russian text. The page numbers of the English translation (407–419) were not accessible.
- *Kislyakov 1995:* Theorem 1 with A1 and A2 (p. 179), Corollary 1 (p. 181), Theorem 4 (p. 183) were read. *Kislyakov 1988:* introduction and Part II, Theorem 4 with the remark at the end of Section 1. *Ball, Handbook:* Theorems 12, 16 and Section 3.4 (author's version). *Pisier:* Theorem 5.2 (arXiv version). *Bourgain–Davis:* pp. 511–512; their (3.2) is our (1.7), and they quote Davis–Garling–Tomczak-Jaegermann for L¹, for the duals of C*-algebras and for L¹/H¹.
- *Not seen by the writer:* Davis–Garling–Tomczak-Jaegermann 1984 (quoted from Bourgain–Davis and from arXiv:1701.03823, Section 2, with the numbers 4.2 and 4.3); Lee 2005 (quoted from arXiv:1701.03823); Lust-Piquard 1997 (not seen by the writer; Theorems 5 and 3(d) were compared with the original by both paper auditors); Yosida–Hewitt 1952 (standard decomposition); S. V. Kislyakov, *Banach spaces and classical harmonic analysis*, Handbook of the Geometry of Banach Spaces, Vol. 1 (2001), 871–898. The review of this chapter in zbMATH lists its subjects; the coefficient problem is not among them. The hostile auditor of the target and paper auditor 2 had no access to it either; paper audit 1 does not mention it. Its preprint version (Erwin Schrödinger Institute, Vienna, Preprint ESI 711, June 1999, 23 pages) was searched on 22 December 2026: no mention of the coefficient problem or of Nazarov's paper; U(𝕋) occurs only in Section 24, with the weak sequential completeness of its dual. The printed version was not seen.
- Bibliographic data compared with Crossref on 22 December 2026, Nazarov's paper with Math-Net.Ru. Kislyakov 1981 and de Leeuw–Katznelson–Kahane 1977 are not recorded there; the paper auditors compared them with Math-Net.Ru and with the reference lists of Nazarov and of Kislyakov 1988, and found no error.

## Relation to other papers of this repository

- `paper/large-spaces` (reduction of N141 to N142 and a finite-dimensional question) is cited as [8]; Proposition 3.5 there is used in Section 8, (4). `paper/hinf-large` (N140) is cited as [9]; since its version 2.1 it cites Theorem 1 of this paper, whose number has not changed. **If it changes, `paper/hinf-large` must be changed too.**

## md5 of the sources (state of draft 1, 03:23 PT)

| File | md5 |
|---|---|
| `targets/coefficient-problem-u/AUDIT.md` | 0516459b6c364e9945f5c5a8c44bfddd |
| `targets/coefficient-problem-u/constructor_A.md` | 8e4c0abd8b24e3183ee506b82a629e8e |
| `targets/coefficient-problem-u/audit_hostile_A.md` | 27c52a4ce9bc188ffbfcb8e79099c63b |
| `targets/coefficient-problem-u/blind_reconstruction_A.md` | f8ff6c5a06bdf626d9f3ea7c7ad2aca6 |
| `targets/coefficient-problem-u/blind_statements_A.md` | 9111085b7c80be41265f61f663bcbe73 |
| `targets/large-spaces-2/AUDIT.md` | a411cf75a82155dbdb8658f460236946 |
| `targets/large-spaces-2/constructor_A.md` | 38afa9a17a31c8ae2d2bb3b6f9a86145 |
| `targets/large-spaces-2/audit_hostile_A.md` | 9754edd8842b541754f14767432975a6 |
| `targets/large-spaces-2/blind_reconstruction_A.md` | 5538f1d5acdcfc69cc50da1ffdf9b92b |
| `targets/large-spaces-2/blind_reconstruction_B.md` | b740d16df7fc597c5aeba6ea906b6812 |
| `targets/large-spaces-2/blind_reconstruction_C.md` | 87f528a582f4fc5f105c10a3952e1426 |
| `targets/large-spaces-2/audit_hostile_C.md` | eaa34d1ff933e4fa799440433be32aab |
| `problems/N139-is-u-large-for-bessel-systems-with-j/problem.tex` | 918362a9f22848752bee2550345baa28 |
| `problems/N141-duality-characterization-of-large-spaces-believe/problem.tex` | 1cfe55c13e542437763138fd63e90886 |
| `problems/N142-is-largeness-determined-by-finite-subsystems/problem.tex` | 3314eae1aedcf557e39442a31c8a4b5f |
