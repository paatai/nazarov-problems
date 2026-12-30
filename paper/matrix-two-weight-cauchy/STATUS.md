Curated by Paata Ivanisvili

# STATUS — paper/matrix-two-weight-cauchy

Status: DRAFT, paper audit pending. Two theorems of this draft go beyond the checked text (see below) and have been read by nobody except the writer.

Version 0.2, 29 December 2026, 21:55 PT. "A two-weight theorem for the Cauchy transform with matrix measures, and commutators of finite rank". 23 pages, 24 references, `amsart`. Problem N013, target `targets/almost-intertwiners-testing`; source: Nazarov–Volberg, J. Anal. Math. 87 (2002), Section 7, item 1.

| File | md5 |
|---|---|
| `main.tex` | `f0b8bfeeb7510e6a809d64aba66c24d4` |
| `main.pdf` | `f243d63c4632ab5b5b1188d3178bd041` (contains a time stamp) |

Version 0.1 (21:19 PT, 18 pages; tests on polynomials of degree one; the proof of the blind reconstruction) is kept in EX/integration/n013/work/paper_v1/. It contains only statements that were checked, and it can be used if the new parts fail.

## What is checked and what is not

| Statement | State |
|---|---|
| Theorem 1.2 with tests on 1_I times polynomials of degree at most one (weaker than printed here) | two hostile audits VALID, blind reconstruction (another proof) |
| Theorems 1.1 and 1.2 as printed: tests on 1_I e with constant vectors e | NEW, one proof, not checked by others |
| Proposition 1.3 (the A₂ condition follows from the tests) | proof of audit 1, own proof and audit of the second reader: VALID. The text combines both: Step 1 is the second reader's, Steps 2 and 3 are from audit 1 |
| Theorem 1.4 (growth log r; trace class commutators) | NEW, one proof, not checked by others. The idea is an unchecked remark of member C of the status panel |
| Lemma 2.1 and the reduction in Section 2 | same argument in all checked texts |

## Sources

| Source | md5 |
|---|---|
| `blind_reconstruction.md` (EX/n013_blind_reconstruction.md): Sections 3–5, 7, 8 follow it, except for the changes listed in `constant_tests.md` | 164e42cf1d7e2a7ca8d4492e910040e7 |
| `constructor_S.md`: Section 2 | 2de598d17cc224bfc84319bb083f2712 |
| `audit_hostile_1.md`, Supplement: Section 10, Steps 2 and 3 | 699d2259dff7d4e686ac2977cd49808d |
| EX/n013_Diii_second_reader.md, Part 1: Section 10, Step 1 | see the file |
| EX/panels/panel_C_N013.md, own remark: idea of Section 11 | see the file |

## Points for a paper auditor

1. The list "Points to attack" in `targets/almost-intertwiners-testing/constant_tests.md`.
2. Credits: Section 1.4 and 1.5. The scheme of Section 8 and the operators a_{P,Q}, b_{S,Q} are from arXiv:2612.32079 (unrefereed preprint); no result of it is used. Its description in Sections 1.4, 1.5 is based on the abstract and Sections 3–4.
3. The claim "we know of no earlier two-weight theorem for the Hilbert or Cauchy transform with two matrix measures" rests on the searches of 29 December 2026 (constructor, two auditors, panel member C).
4. Goldberg's Theorem 1 was read in the author's version of the paper (statement and proof); the paper of Nazarov, Pisier, Treil and Volberg was not opened, only its review and the introduction of arXiv:1608.06728.
5. Section 12.3 is a remark without proof.
6. Section 12.2 quotes arXiv:2402.06961 and arXiv:2605.19637 by their abstracts and by audit 2.

Not done: comparison of all references with the printed versions beyond Crossref data. Lemma 6.1 is known: it is a discrete form of Proposition 5.2 of J. Chen, arXiv:2612.22148 (14 December 2026, unrefereed; its Section 5.2 was read), with a worse constant; the paper says so and gives its own proof.
