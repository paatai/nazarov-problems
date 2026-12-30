Curated by Paata Ivanisvili

Status: DRAFT, paper audit pending

# STATUS: paper/dilation-transport

Version 5, 29 December 2026, 3:49 PM PT. Title (unchanged): "A transport proof of the one-dimensional sharp dilation inequality and an obstruction for transference plans", 49 pp. (version 4: 37 pp.). Problem N105 (Bobkov and Nazarov 2007, Section 1, p. 56). Version 4 of 22 December 2026 was final (both paper audits ACCEPT WITH FIXES, all fixes applied); its record is `STATUS_v4.md`. Everything outside the parts listed below is unchanged, and only the new parts wait for a paper audit.

| File | md5 |
|---|---|
| `main.tex` | cbb6b07102099aa45d44afae49049a4a (version 4: ed7e60a7cc77145d660262e88ac3e284) |
| `main.pdf` | e5100e92117c1b68f6580913190ebb62 (contains a time stamp) |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no undefined references, no overfull or underfull boxes; auxiliary files removed. All 157 labels of version 4 have the same numbers in version 5 (compared by a script). Abstract: 1910 characters (limit 1920).

## Sources of the new part (folder `targets/dilation-needles-forced/`)

| File | md5 |
|---|---|
| `constructor_A.md` (the audited text) | 8c08cbb1df79e2a5e71480e417b9ae20 |
| `audit_hostile_A.md` (VALID WITH FIXES, F1–F6; no error in any proof) | f27fafa1247b9d47555f24d6343e6258 |
| `blind_reconstruction_A.md` (every claim proved, level 1) | ca23b62ac03ec97e8589ef9e0642b060 |
| `blind_statements_A.md` | b5cbda174ce57660c3e8b795b5063fe9 |
| `AUDIT.md` (all fixes and where they are) | see there |

## What is new in version 5

- **Section 13** (pp. 37–48), "Which segments suffice for the sharp dilation inequality? A duality, and forced needles in the strictly convex extremal cases": Theorem 13.1 (duality), Corollaries 13.2, 13.3; Theorem 13.4 (strictly convex extremal pairs), Corollaries 13.5, 13.6; Section 13.4 (what the theorems say and what they do not say); Lemmas 13.7–13.14; Remark 13.15 (necessity by an explicit set); Remark 13.16 (Borel sets), Proposition 13.17 (needles that must cross), Proposition 13.18 (plans without extremal needles), Remark 13.19 (strict convexity), Remark 13.20 (the classical maps coincide).
- **Changed:** abstract; end of Section 1.6; Sections 1.8, 1.9; Problem 12.1; four references (AHKM, AS, Kel, Tsu24); keywords. Details in `REVISIONS.md`.

| Statement | Checked by |
|---|---|
| Theorem 13.1 for μ with a density, Corollaries 13.2, 13.3, Theorem 13.4, Corollaries 13.5, 13.6 | hostile audit and blind reconstruction |
| Theorem 13.1 for every Borel probability measure | hostile audit (another proof, in outline); the printed proof (Lemma 13.9(c)) is the integrator's |
| Remark 13.15 | hostile audit (constructor's version) and blind reconstruction, 5.6 |
| Remark 13.16 | blind reconstruction, 7.1 and 7.2; the hostile audit has another example |
| Proposition 13.17 | hostile audit, E1 (δ = 1/2 in detail); the general form and the plan with translations are the integrator's |
| Proposition 13.18 | hostile audit, E2 |
| Remark 13.19 | blind reconstruction, 7.3; hostile audit, E3 (another example) |
| Remark 13.20 | hostile audit, E4 and Section 11, item 2 |

## Points that a paper auditor should attack

1. Lemma 13.9(c) and its use in the proof of Theorem 13.1: one random shift τ replaces the absolute continuity of μ. Is the bound in (b) really uniform in τ, and is the argument right for measures with atoms and for μ(∂K) > 0?
2. Lemma 13.8: the constant 5√ε, in particular segments far from the origin and very short segments.
3. Lemma 13.13: the common formula μ({h ≤ λ}) = M_κ(u,1;1−λ); the case (E₊) with p on the boundary (j is not continuous at p), and σ > 0 on relatively open sets.
4. Theorem 13.4(b): the step from 𝓕_γ to supp γ.
5. Proposition 13.17: the plan γ (marginals, ζ ≤ qμ|_F), the list (A), (B₁)–(B₃) of the segments of 𝓕_γ that meet G, and the symmetric case at the end. Only one reader has checked this example before.
6. Section 13.4, the end of Section 1.6, the abstract and Problem 12.1: is anything claimed about proofs that is not proved? Is the wider meaning of "needle" clear at every place?
7. Remark 13.16(b): the Borel set A satisfies the condition for every x in C.
8. The sentences on the literature in Sections 1.9 and 13.2 (Kellerer: only the summary and its use in [AHKM] were read; the other three were opened in full text).

## Notes

- Section 13 stands after "Open problems", so that no number of version 4 changes.
- `paper/dilation-lifting` cites version 1 of this paper; see the last section of `STATUS_v4.md`.
- Only Proposition 8.9 depends on a computation. The programs in `targets/dilation-needles-forced/` test the statements of Section 13; no proof uses them.
- No git command that writes was run.
