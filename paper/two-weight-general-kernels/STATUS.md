Curated by Paata Ivanisvili

# STATUS — paper/two-weight-general-kernels

Status: DRAFT, paper audit pending.

Version 0.91, 30 December 2026, 00:12 PT (version 0.9: 29 December 2026, 22:39 PT). "Two-weight inequalities for Calderón–Zygmund operators with general kernels". 27 pages, 30 references, `amsart`. Problem N017. Targets: `two-weight-general-kernels` (Theorems 1.1, 1.5), `two-weight-t1-corollaries` (Theorems 1.2, 1.4), `two-weight-tests-2` (Theorem 1.3).

| File | md5 |
|---|---|
| `main.tex` | `3cba0d8b09abbad214d9b5705bc10694` |
| `main.pdf` | contains a time stamp, changes with every build |

| Source | md5 |
|---|---|
| `two-weight-general-kernels/constructor_S.md` | `cc35427a79524fd69be50a4b9f8eaa2e` |
| `two-weight-general-kernels/constructor_S2.md` | `42724b53e945be54d2a3b4ede9f43da9` |
| `n017_audit_hostile.md` | `c0406449d47efe8c7bda60e89d921607` |
| `two-weight-general-kernels/blind_reconstruction.md` | `92c6d3441d896c27511da1a55e90149f` |
| `two-weight-t1-corollaries/constructor_A.md` | `00bbf6eadfb2fb1558506a2e83b417b5` |
| `two-weight-t1-corollaries/blind_reconstruction_A.md` | `1ad930a7b42b70261b28ac5a21592363` |
| `two-weight-tests-2/constructor_A.md` | `7c488e1d4b13495f5b8ad2134e6c257f` |

Build: three runs of pdflatex, no errors, no undefined references, no overfull or underfull boxes.

## Changes against version 0.9 (md5 2efc7f0cb94f2cdb70c06e4a1a21fe4c)

Only credits and references; no statement, proof or number changed.

1. Section 1.7, "p = 2, general kernels": Corollary 5.5 of arXiv:2612.37913 (n = 1, real smooth kernels, A₂ conditions and tests on intervals) is named. It was missing. Part (b) of Theorem 1.2 is now called new "without A₂ conditions" for kernels that are not gradient elliptic.
2. Section 1.7, "p ≠ 2": reference to the new companion paper `paper/two-weight-quadratic-tests-line`, which uses Theorem 1.1.
3. Section 1.8, tests on affine functions: the same Corollary 5.5 is named.
4. One new reference, [QL].

## How often the statements were checked

| Theorem | Source | Hostile audit | Blind reconstruction |
|---|---|---|---|
| 1.1 (tests on polynomials and one-tailed A₂; all pairs of measures) | constructor_S, Theorem 1; constructor_S2, Theorem 3 | VALID WITH FIXES (one gap, repaired in Lemma 3.1(b)) | PROVED (Claim 3 there; another argument for common point masses) |
| 1.2 (characterizations), given 1.1 | t1-corollaries, Theorems A⁺, B⁺, C; tests-2, Corollary 4 | VALID | VALID |
| 1.3 (local tests and A_p) | tests-2, Theorems 1, 2, 3 | VALID | VALID |
| 1.4 (degenerate kernels) | t1-corollaries, blind reconstruction, Section 7 | VALID (another example) | this is its proof |
| 1.5 (matrix measures) | constructor_S, Theorem 1 | VALID | PROVED (Claim 1 there) |

The blind reconstruction of 1.1 and 1.5 was finished on 30 December 2026, 01:28 PT, with the statements of the key lemmas given. Hypotheses and constants of the two theorems were compared with the statements of the blind reader: no difference. The blind reader also read Lemmas 4.4, 4.6, 5.4, 5.6, 6.1, 6.2 and Proposition 6.3 of version 0.91 and found no error; this is not a paper audit.

The integrator re-derived every step of constructor_S and constructor_S2 and found no further error.

## Places where the paper differs from the audited texts (read these first; nobody but the integrator has read them)

1. **Sections 4–7: both parts of the target in one proof.** The audited text proves the case without common point masses (Part I) and then lists the changes for the general case (Part II, Section 13). The paper has one proof for a pair (μ,ν) ∈ {(σ,w), (w,σ)}, with one kind of tree and one distance d_I (Lemma 4.3). Case S is the general scalar case, Case M the matrix case. No step was dropped; the places where the two directions differ are Lemma 4.2(c), Lemma 4.5 and Lemma 4.6.
2. **Lemma 2.3 (Hardy operator in ℝⁿ):** own proof after Muckenhoupt, in place of a citation. Random numerical test for n = 1, 2: no violation.
3. **Lemma 3.1(b):** the choice of L, with the repair of the hostile audit (its issue 1).
4. **Lemma 3.3:** Lemma 10 of the target, shortened by the use of Lemma 2.3.
5. **Theorem 1.2(b):** the A₂ condition is taken from Theorem 1.3(i). The target has a separate elementary proof for n = 1 with an explicit constant (Lemmas R1, R2 of `audit_hostile_A.md`); it is not in the paper.
6. **Theorem 1.4:** the example of blind reader A, with λ_j^{-j} in place of λ_j^{-M}, so that one example serves all degrees and all orders of smoothness.

## Points that a paper auditor should attack

1. Lemma 3.1(c) and Lemma 3.2: the splitting into two halves, and the induction (3.4).
2. Lemma 4.2(c) for μ = w: common point masses t ∈ P with ℓ(P) ≤ ℓ_t.
3. Lemma 4.4(b): only separate derivatives in x and in y are assumed.
4. Lemma 4.6: discretization when singletons split off, and i₀ independent of the position of the cubes.
5. Lemmas 5.1, 5.3: the number q_P of children differs from node to node and must cancel. Lemma 5.4: the passage τ → 0 on the range of μ̂(P).
6. Proposition 6.3, Step 2: (6.2) is applied to subcubes S, but with the global matrices m̂_P.
7. Section 7: only ‖T̃‖ < ∞ is used, and no constant depends on L, M, b or sup|k|.
8. Lemma 9.1, Step 4, and Lemma 9.5 (every x lies in all cubes R_l).
9. Section 1.7: credits, in particular what is due to Li, Shen, Volberg and Wick.
