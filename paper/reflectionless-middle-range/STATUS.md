Curated by Paata Ivanisvili

# STATUS: `paper/reflectionless-middle-range`

Status: DRAFT, paper audit pending

- **Title:** No reflectionless measures in the middle range: Riesz transforms of dimension 1 < s ≤ 7/5 in ℝ³. **Version:** draft 1, 30 December 2026, 13:44 PT. **Pages:** 13, 18 references, `amsart`.
- **Problems:** N052, part (a), and N047; **both stay partial.** Open for d = 3: 7/5 + ε₁ ≤ s ≤ 2 − η(3); for d ≥ 4 nothing new. Section 1.6 says so.
- **Target:** `targets/riesz-reflectionless-middle-range/`, texts R10 and R11, with their audits and blind reconstructions.
- `main.tex` md5 `f735696bfdb7ccae0b642996da8e1246`, `main.pdf` md5 `f8d7d769b64437a671075f84d38e943c` (changes with every build). Built with three runs of pdflatex: no errors, no undefined references, no overfull boxes. (The build program of the collection is not on the machine of the integrator.)

## Statements

| Paper | Source | Comment |
|---|---|---|
| Theorem 1.3 | R11, Theorem 3 | for 1 < s ≤ 4/3 quoted from `paper/reflectionless-cubic-identity` |
| Theorem 1.4 | R11, Corollary | argument of Eiderman and Nazarov |
| Theorem 3.5 (certificate ⇒ μ = 0) | Theorem R of `reduction_R9_S3.md` | only the two kinds of terms that are needed |
| Remark 5.9 (exact square) | R10, (3.4); blind reconstruction (B1) | |
| Theorem 5.14 (pointwise criterion) | R10, Theorem 2 | under weaker and shorter conditions, see points 2 and 3 below |
| Proposition 6.4 (matrix inequality) | R11, Section 3 | **computer-assisted** |

## The proof, and what differs from the audited texts

1. Lemma 2.6 (the Riesz transform is constant on μ) has the direct proof of the hostile auditor of R10. So no truncated transforms are needed.
2. The bounds (M) of the kernel (Lemma 4.9) follow the blind reconstruction of R10, Section 3.5, but for general numbers s′, ℓ, j₀, m. **The conditions (4.5) are an extraction by the integrator** from the two proofs; they are weaker than (H2) of the text.
3. The identity in Section 5.2 is proved in one step, with one vector field, as in the blind reconstruction. **The flux conditions (5.5) are formulated by the integrator** in place of the list (4.1) of the text; the list implies them. Proposition 5.7 is stated with a lower bound λ(p)c² of the integrand, where λ may be negative at some points; this paper uses only λ ≥ 0.
4. Notation: ℓ for the weight e of the text, **x** for the pole, 𝔮 for the integrand.
5. Points 2 and 3 were read by one author only. The paper auditors should begin there.
6. The remark at the end of Section 6.4 (ε₁ = 0.001 is possible) is a by-product of the hostile audit of R11, Step 9. One program was applied, by the auditor and by the integrator. The theorems do not use it.

## Points to attack

1. Lemma 3.9: convergence at large and at small scales; the roles of 3s < A, A < 2 + 2s, σ < 2 and of the origin.
2. Lemma 3.11: the passage from densities to μ, near the diagonal.
3. Lemma 4.9: all three cases, in particular the exponent θ in case (III), and (4.5).
4. Proposition 5.7: formula (5.8) for the field Z; the fluxes at **x**, 0 and ∞ under (5.5); the boundary t = 0.
5. (5.12) and Theorem 5.14: M(p) contains all terms; γ₀ does not depend on ρ.
6. Section 6: the conditions for all s in [1.333, 1.4]; the exact linear condition; the scaling table; the covering of the half-plane; the method of `verify_S.cpp`; the data file and its format (`code/README.md`).
7. Section 7: Lemma 7.1, and that the ranges fit together.
8. Quoted from other papers of this collection: [7, Theorems 1 and 5, Proposition 7.3, Lemma 2.2] = `reflectionless-cubic-identity` (final), [9, Theorem E] = `riesz-max-principle` (final).

## Data and programs

Folder `code/`, described in `code/README.md`.

| File | md5 | Written by | Result of the complete run of the integrator |
|---|---|---|---|
| `cert_S_1333_1400.txt` (data) | `ed21dca5ab694abe6e090a1bb18dadc4` | constructor | |
| `verify_S.cpp` (Section 6.4) | `68fe6ce17cac053748a4f063e3c7d4da` | constructor | 25,494 cells, 212,792 after divisions, 18,393,115 boxes, **0 failures**; 17 minutes |
| `second_program/cert11.cpp` | `3ffbdbb3d045727f9d183bb748737822` | blind reader, from the statement and the data only | 68,666 boxes and 116 strips, **0 failures**; 2.5 minutes |
| `third_program/indep_verify_S.cpp` | `d3839628af55bddcc551e6c85d8fa183` | hostile auditor, from (5.12) and (6.2) | 6,653 cells, 147,987 after divisions, 4,682,625 boxes, **0 failures**; 4 minutes. For s in [1.4, 1.401] (remark at the end of Section 6.4): 436,081 boxes, 0 failures |
| `check_matrix.py` | `d0b29805041bdb63964579c8e2d8cd1c` | integrator | part (a), exact: (4.1), (4.4), (4.5), (5.5) hold for all s in [1.333, 1.4]; part (b), numerical |
| `check_identity.py` | `a4b88270ec97b7ac43dfd4bede5b79b6` | integrator | numerical test of the identity in Step 1 of Proposition 5.7, relative error 10⁻⁴⁰ |

`verify_S.cpp` differs in one line from the audited version in the target folder (md5 `d959c0cbc6ea4d46d84a07c46da202ef`): Fix 1 of the hostile audit of R11, the square of the half-length of the interval of s is now an interval and not a rounded number. The numbers of the run are the same as before.

## References

Checked in the data base Crossref or on arXiv in this session or for the companion papers: all.
