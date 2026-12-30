Curated by Paata Ivanisvili

# AUDIT — target `duality-coefficient-problem-7` (problems N141 and N142; 29 and 30 December 2026, PT)

**Subject.** Nazarov, *The Bang solution of the coefficient problem* (1997/98), Part 1 and Part 3. N141: is every Banach space X that satisfies the dual condition (D) large? N142: is a space large if all finite subsystems can be solved with one bound? Setting: X a Banach space, x_j ∈ X* with Σ|x_j(f)|² ≤ ‖f‖² (B), (D_c): sup_{‖f‖≤1}Σb_j|x_j(f)| ≥ c|b| for b ≥ 0, Z the closed span of the x_j in X*. "Solvable with the bound L" means: for all a_j ≥ 0 with Σa_j² ≤ 1 and all scalars z_j some F with ‖F‖ ≤ L has |z_j+x_j(F)| ≥ a_j for all j.

## Verdict (30 December 2026, 00:05 PT): VERIFIED (hostile audit and blind reconstruction passed), for the claims A to H3

Text: `constructor_A.md`. C is an absolute constant, κ, β, β_+ are the constants of K-convexity, UMD and one-sided randomized UMD of Z.

| Claim | Statement in short | Hostile audit | Blind reconstruction |
|---|---|---|---|
| Lemma 1 | E‖Σε_jy_jx_j‖ ≥ (c²/32)\|y\| for random signs | VALID, not new (see below) | proved (constant c²/C), level 1 |
| A | (D_c) and Z UMD: solvable with Cβ_+²c^{−4}; L(K) ≤ Cβ²d(K)^{−4} | VALID | proved, level 1 |
| B | every X: all inequalities up to the mass V, ‖F‖ ≤ Cc^{−6}ln(e/V); L(K) ≤ Cd(K)^{−6}ln(em) | VALID | proved, level 2 (with hints) |
| C | the same with Cc^{−4}κ(ln(e/V))^{1/2}; L(K) ≤ Cd(K)^{−4}κ(ln(em))^{1/2} | VALID | proved, level 2 (with hints) |
| D | Z reflexive: bounded solutions of the finite systems give a solution of the infinite one | VALID | proved, level 1 |
| E | criterion: a seminorm N with ‖Σy_jx_j‖ ≤ N(y) ≤ A‖Σy_jx_j‖^{1−θ}\|y\|^θ, θ < 1, and one of two martingale inequalities | VALID | proved, level 1 |
| F | criterion E for infinite systems, through operators T_k: V_k → X, dim V_k < ∞ | VALID for infinite J; finite J: one sentence added (issue 7) | proved, level 1 |
| G | real scalars, Z in the dual of a C*-algebra, ‖x_j‖ ≥ c: \|x_j(F)\| ≥ a_j with C·C_0^{15}c^{−6} | VALID | proved, level 1, with C·C_0^6c^{−3} |
| H1 | Z in L¹(ν;E), E UMD (finite J); X = C(T;Y), Y UMD: C(Y)c^{−8} | VALID, (b) with issue 7 | proved, level 1 |
| H2 | real lattices: Z in a lattice of cotype 2 (finite J); X with X* of cotype 2: C(X)c^{−4} | VALID, (b) with issue 7 | proved, level 1 |
| H3 | X = {f ∈ L^∞: Pf = f}, P' of weak type (1,1): C·C_1²c^{−4} | VALID | proved, level 1 |

The better constant C·C_0^6c^{−3} in G has been read by one person only (the blind reader). It is not on the sheet.

`constructor_A_part2.md` (Theorem H: criterion E does not cover all bodies; Proposition H', Lemma I, Proposition J): hostile audit VALID, **no blind reconstruction**. It is not on the sheets. Its Section 4 is heuristic; the remark there that an exponent of order √ε is the limit of the method is contradicted by Theorem E of `targets/duality-coefficient-problem-8` (exponent of order ε, confirmed on 30 December 2026) and must not be used.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 5a9fcc44ad8df4e2a42083e38f117bbb | the audited text, complete proofs |
| `constructor_A_part2.md` | ffb67160805682d4187ac4a7b61a8d57 | part 2, see above |
| `blind_statements_A.md` | c8cb6ffcd75a436cd4d81fadc55f58f6 | statements given to the blind reader |
| `level2_hints_A.md` | (see `git log`) | hints given to the blind reader for B and C |
| `LOG_A.md` | 7acd3e42e3a5cbb9b426d48c4ca18b23 | log of the constructor |
| `audit_hostile_A.md` | fd0dcf038a329d53dbab325835226a39 | hostile audit (file n141_A7_audit_hostile.md of the exchange), issues 1 to 13 with texts |
| `blind_reconstruction_A.md` | 36816fb671c2ec35c96a391f2719d96b | blind reconstruction (file n141_A7_blind_reconstruction.md of the exchange), own proofs of A to H3 |

## Checks

- **Hostile audit** (29 December 2026, PT): every step of Sections 4.0 to 4.15 re-derived; no gap and no false claim in the statements A to H3. Thirteen issues, none fatal: the text around the theorems (comparison with older bounds, credits, one false sentence on seminorms) and one missing sentence for finite systems in Theorem F.
- **Blind reconstruction** (29 December 2026, 22:30 to 23:50 PT; statements in `blind_statements_A.md`): own proofs of all claims. Level 1 (from the statements alone): A, D, E, F, G, H1, H2, H3. Level 2: B and C, with the hints in `level2_hints_A.md`; the lemmas in the hints were proved by the reader. No claim and no hint was found to be false.
- Numerical tests in both reports are evidence only; no proof depends on them.
- All checks were made by automated readers.

## Corrections of the audit and where they were carried out

The file `constructor_A.md` was not changed. The corrections are built into the sheets and into the paper named below.

| Issue | Content | Carried out |
|---|---|---|
| 1 | Lemma 1 is not new: same constant in `targets/large-spaces-3/blind_reconstruction_A.md`, Section 10.1 (22 December 2026); related: Talagrand (1992), Junge (1993) | N141, item (xiii) and "Credits" |
| 2 | for d(K) ≥ 1−ε, ε small, the exponent C√ε of Theorem 8 in `paper/coefficient-problem-banach` is better than B | N141, item (xviii) |
| 3 | for fixed V and c → 0 the older bound 9c^{−3}V^{−1/2} is better than B | N141, item (xviii) |
| 4 | the first power of the logarithm was known in a special case (W. B. Johnson, MathOverflow 22587) | N141, "Credits" |
| 5 | Lust-Piquard (1997), Theorem 5, contains G for a finite trace and Bessel's inequality in L²(τ) | N141, item (xvi)(a) |
| 6 | correct sentence on the seminorms that a counterexample to FD-Q3 must avoid | N141, "Open" |
| 7 | Theorem F for finite systems: one operator T_m, V = V_m | N141, proof of (xiv)(c) |
| 8 | exact text for infinite systems in the criterion | N141, item (xiv)(c) |
| 9–13 | cosmetic (Example H^∞ only for complex scalars, constants, page numbers) | where the text is used |

## Known and new

*Known, with credit:* the walk on signs and the witness (this project, item (xii) of the sheet N141); the contraction principle (Ledoux–Talagrand); superreflexivity of UMD spaces (Maurey, Aldous); the change of density in L¹ (Nikishin, Maurey, Pisier); Krivine–Maurey factorization for 2-concave lattices; Haagerup's non-commutative little Grothendieck inequality; Bang's method in the form of item (ix) of the sheet N141; Nelson's hypercontractive inequality; Brouwer's theorem. *New as far as we can tell:* the combination of Lemma 1 with the walk on signs (A, E, F), the bounds B and C for all spaces, G without a trace, H1 to H3 in this generality (for X = H^∞ see the answer to N140). The search was made by two readers in December 2026 and is not a proof of novelty.

## Status of N141 and N142

Both stay **partial**. Nothing here answers the question of either sheet: A and H1 to H3 are classes, B and C lose (a power ≤ 1 of) a logarithm, D is a sufficient condition for N142. On the sheets: N141, items (xiii) to (xvii)(a) and (xviii); N142, items (xi) and (xii). Paper: `paper/coefficient-problem-martingales` (final, version 1.1; Theorems 1 to 11). The texts for the records of both problems are in `targets/duality-coefficient-problem-8/INTEGRATION.md`.
