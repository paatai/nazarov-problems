Curated by Paata Ivanisvili

# STATUS — paper/bumps-for-measures

**Status: draft 1, before the paper audits** (22 December 2026, 03:15 PT). Sections 1–6 rest on results that passed a hostile audit and a blind reconstruction. **Sections 7 and 8 contain new statements that only the writer has checked** (see the table).

- Title: "Bump conditions for arbitrary measures in the two-weight problem". 18 pages, 33 references, `amsart`.
- Target: `targets/bumps-for-measures` (problem N019; source: Nazarov–Reznikov–Treil–Volberg, J. Anal. Math. 121 (2013), arXiv:1202.2406, Section 5.2, p. 22 of the arXiv version; quotation compared with the arXiv PDF).
- `main.tex` md5 `0defab31ca602c30a0960071da03ed80`; `main.pdf` md5 `aa2fa58ca255d966ca89b72a02d7e532`.
- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The PDF contains a time stamp, so its md5 changes with every build.

## Reports used (md5)
| File | md5 |
|---|---|
| `targets/bumps-for-measures/constructor_A.md` | `0947e4b061c18990439e53c1e42a0e24` |
| `targets/bumps-for-measures/audit_hostile_A.md` | `295cf578860a239ce380f613c659a0b9` |
| `targets/bumps-for-measures/blind_reconstruction_A.md` | `8435bbc518d4ea5e717ba509c8a3372c` |
| `targets/bumps-for-measures/blind_reconstruction_A2.md` | `f3cb42a740048c74cfc8c08cbd1a700c` |
| `targets/bumps-for-measures/AUDIT.md` | `ddd1fa63658ee64788b46c38057b676f` |
| sheet N019, `problem.tex` | `7cfb42425bf9c54f8b9ed6edbb4a8a2d` |
| `targets/separated-bumps/audit_hostile_A2.md` (remark R1, for Proposition 7.3) | `eb867d221bfc1d348ba49fdeabc42bbf` |

## What has been checked, and how often
"Both" = hostile audit and blind reconstruction of the target.

| Statement in the paper | Checks |
|---|---|
| Theorem 1.1 | both ((A3) of the audit). Proof: by levels of the product, as in the blind report |
| Theorem 1.2 | both (Theorems 1, 2 of the constructor) |
| Theorem 1.3 | both ((A1) of the audit). Proof: blind report A2, 2.2, and blind report A, Lemma 3 |
| Theorem 1.4(a) | both for ν = v dx and for the atomic ν in (6.1); the formulation for all ν with ν({0}) = 0 is the writer's (same proof) |
| Theorem 1.4(b), (c), (d) | both (Theorem 3 of the constructor; (A2)) |
| Lemma 2.5 (testing) | published theorem; written proof: blind report A2 for p = 2, extended to 1 < p < ∞ by the writer |
| Lemma 2.2 (splitting) | writer; replaces the citation of Lerner–Nazarov, Lemmas 6.3, 6.6 |
| (1.5); Section 6.3, densities; last paragraph of Example 6.1 | **writer only** |
| Section 6.3, singular measures | recorder (sheet N019) and writer |
| Example 6.1, first part | **blind report only** (9.7) |
| Example 6.2 | both |
| Example 6.3, Remark 6.4 | **audit only** (3.7) |
| Remark 3.2 (p ≠ q) | **writer only** |
| **Proposition 7.3** | **one reader**: remark R1 of the audit of `separated-bumps`, there for densities. For densities the statement is Theorem C of `targets/separated-bumps/constructor_A2.md` (another proof; hostile audit VALID, blind reconstruction pending) |
| **Propositions 7.1, 7.2, Remark 7.4** | **writer only.** Remark 7.4 also uses that the proof of Pavlov's Theorem 1.2 needs the bump condition only for the cubes of the sparse family (checked in his Section 4, (23)) |
| **Section 8 (Propositions 8.1, 8.3, Corollary 8.2, the paragraph on the Cantor measure)** | **writer only** |

Numerical sanity checks were made for Section 7 (the function ψ̃, condition (7.2), the example in the proof of Proposition 7.2, one-sided conditions for atomic and cascade measures) and for Example 6.1. They are not part of any proof and are not mentioned in the paper.

## What a referee should check first
1. Proposition 7.1(b): one bumped measure is enough (p ≤ 2: μ; p ≥ 2: ν). The function ψ̃, inequality (7.6), and the claim that this is not in the literature.
2. Proposition 7.3: classes 𝒞_{j,s}, estimate (7.5), the distinct numbers i(F).
3. Proposition 7.2: the equivalence with ∫_1^∞ dt/(tθ(t)) < ∞.
4. Proposition 8.1: C_{T_S} ≤ C(n) for the smooth sparse operators, and the gluing argument.
5. Section 3.3: the passage from the cubes Q to Q^♯ and R_Q, and the Carleson constant of 𝓡^t.
6. Section 1.4 (credits), in particular the paragraphs on doubling measures and on what is new.

## Deviations from the reports
- The proofs of the uniform L² bound (Lemma 3.1) and of the regularization are those of the blind reports, not those of the constructor. The theorem of Liaw and Treil is cited, but not used.
- "Sparse" means that the strict subcubes cover at most half of each cube; one pair (ψ, A) serves both measures (F9 of the audit).
- All fixes F1–F9 of the audit are taken into account: credits to Li, Lerner, Liaw–Treil and Rahm; sharpness only for regular ν; "contains" instead of "reduces to".
- Section 8.1 sharpens the remark of the sheet on the pairs of Lacey–Sawyer–Uriarte-Tuero: for these pairs not all Calderón–Zygmund operators are bounded, whatever the position of the point masses.

## If something fails, or is confirmed
- Sections 7 and 8 are not used in Sections 1–6. To remove Section 7, delete also: the last sentence of the abstract (in part), the first paragraph after Theorem 1.1 (second sentence), the clause on Section 7 in "What is new", the last sentence of Section 1.5 (in part), and items (1), (2) of Section 8.3 (in part).
- If both paper audits confirm Section 7, Proposition 7.2 and the case p = 2 of Proposition 7.1(b) are the better main result. Then I suggest to state them as theorems in Section 1.3 and to change the abstract. The sheet N019 could then be supplemented, too.
- Reference [4] is the companion draft `paper/separated-bumps` (not final). If its theorem on bumps by averages is dropped or its title changes, adapt Section 7 and the reference.

## Literature checked for this draft (22 December 2026)
Sources opened: all papers for which a theorem or section number is given in the text (arXiv versions), except Zygmund's book and Hytönen (2018, abstract only). Data of the journal references: Crossref. Searches: arXiv (two-weight and doubling measures, general measures, bump conditions), web.
- The T1 theorem for doubling measures in J. Funct. Anal. 285 (2023), 110139, was weakened by a corrigendum (2024). The paper cites the corrected version, arXiv:2111.06277v5, Theorem 2.
- For weights the equivalence "all Calderón–Zygmund operators ⇔ all sparse operators" is Theorem D in Lacey's paper of 2016; this is cited at Theorem 1.3 and in Section 8.1.
