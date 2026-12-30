Curated by Paata Ivanisvili

# STATUS: "Martingale methods for the coefficient problem in Banach spaces", version 1.0

**Status: DRAFT, paper audit pending**

Version 1.0, 30 December 2026, 00:30 PT. Problems N141 and N142; both stay open, and the paper says so.

| | |
|---|---|
| Pages | 19, 22 references; abstract about 1500 characters |
| `main.tex` | md5 `0a95187139530e05add63a7511327c6c` |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no undefined references, no overfull boxes |

All theorems of the paper (claims A to H3 of the working text) have passed a hostile audit and a blind reconstruction (Theorems 2 and 3: blind reconstruction of level 2, with hints). See `targets/duality-coefficient-problem-7/AUDIT.md`.

## Sources

| Text | md5 | Used for |
|---|---|---|
| `targets/duality-coefficient-problem-7/constructor_A.md` | 5a9fcc44ad8df4e2a42083e38f117bbb | all theorems and proofs |
| `audit_hostile_A.md` | fd0dcf038a329d53dbab325835226a39 | Remark 5.1(a) (finite families), comparison and credits in Section 1.3, Section 1.5 |
| `blind_reconstruction_A.md` | 36816fb671c2ec35c96a391f2719d96b | second proofs; not used for the text. Its better constant C·D⁶c⁻³ in Theorem 11 has been read by one person only and is not in the paper |

Names: Theorem 1 = A, 2 = B, 3 = C, Corollary 4 = the bounds for L(K), Theorem 5 = E, Proposition 6 = D, Theorem 7 = F, Theorem 8 = Corollary 1 (H1), Theorem 9 = Corollary 2 (H2), Theorem 10 = Corollary 3 (H3), Theorem 11 = G.

## Differences from the audited text

- Order of the sections, names of constants (the isomorphism constant is D, the mass of the exceptional set is ρ, the constants of Lemma 10.3 are H_0, H_1, H_2), introduction. The proofs follow the audited text step by step.
- Section 2.1: "indices with a_j = 0 may be dropped and the other a_j enlarged" (as in the audited text, Section 4.0).
- Theorem 11 uses the criterion of `paper/coefficient-problem-u`, Proposition 5.2, by quotation.
- Part 2 of the constructor's text (limits of the criterion) is not in the paper: it has no blind reconstruction.

## Points that a paper auditor should attack

1. Lemma 2.1: symmetrization, the contraction principle for |·|, the case of a large y_j.
2. Lemma 3.1: the separation, the stopping time σ, the limit of fine partitions in (3.3).
3. Theorem 5: the two sides of (4.1), (4.2); why θ < 1 is necessary.
4. Theorem 7: the choice of the k_i, the weights D_j, the bound 250; Remark 5.1(a).
5. Lemma 6.1 (weak compactness of the functions ψ_δ) and (6.2).
6. Lemma 7.2: Step 1 (separation with a signed measure), (iii) and the exponents 2−θ, (2−θ)/(1−θ).
7. Section 8: X as an annihilator; the case x_g = 0.
8. Proposition 9.1: Steps 3 to 5 (Schur complement, the corner of the resolvent, Minkowski's inequality with the weight R_λ).
9. Section 10: (10.3) with the matrix P, the fixed point, the hypercontractive bounds at a random time, "j is lost", passage to the limit F_∞; independence of the variables Y_j in Section 10.6.
10. Section 1.3: comparison with the older bounds and the credits (Johnson, Lust-Piquard, Talagrand, Junge).
