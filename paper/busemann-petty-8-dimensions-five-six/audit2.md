Curated by Paata Ivanisvili

# Paper audit 2: paper/busemann-petty-8-dimensions-five-six

22 December 2026 (PT). Started 15:55, first version 16:12, final version 16:34.
Audited `main.tex`: md5 87e212088f2806bc0555cbfaa93e617a. (The task names 90c4e48123be8e0cdf6a713de4fe02c2; at 15:55:46 the writer changed two sentences, item (1) of Section 1.3 and the last sentence of Section 1.4. Both are correct.)
The paper was read completely, from the end to the beginning. Audit 1 was not opened before this report was final.

**Verdict: ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 7. Exact texts: `code_audit2/changes.md`; as a patch: `code_audit2/fixes.diff` (tested: 19 pages, no warnings).

## 1. Answers to the points of attack

1. **Theorem 2 with the larger numbers: proof complete and correct.** Every step of Section 8 was derived again, and every constant was recomputed with 40 digits (`code_audit2/sec8.py`). Largest value of eta*C_* for n ≤ 2999 and n = 10⁴, 10⁵, 10⁶: 0.0493 (the text proves ≤ 0.052 for all n). The two contradictions in Step 4 and the deduction of (b) from (a) hold for all these n. Lemma 8.2 was tested on 60 random matrices H (|H| ≤ 0.7, n = 3, 4, 5, 6, 10) for two values of tau: no violation, and the first inequality is sharp up to 10 percent. With this report the proof has three readers.
2. **Section 7.5: proof complete and correct.** (7.1)–(7.4), the formula for psi'' and the splitting in degree two were derived again. The 105 cells were checked with own programs that solve the primal linear programs (extreme values of the means over all probability measures on a grid) and do not use the stored multipliers (`second_lp.py`, `adm2.py`): one cell is empty, min E F ≥ 0.0027 in the other 102, the two cells near the ball are positive with room, and (7.1) holds in all cells. With this report the proof has three readers.
3. **Master inequality (Proposition 2.1): correct.** Tested on ellipsoids in ℝ⁵ and ℝ⁶, which satisfy (P8), for three functions P and in the form of Remark 2.2(b): it holds, and it is almost sharp for small eccentricity (1.0153 ≤ 1.0157). The estimate degree by degree ((2.2), (2.3), Lemmas 3.1(f) and 4.2) is correct: for even functions only the degrees 2 and ≥ 4 occur, and the signs of the multipliers are used only in Section 8, where they are right.
4. **Isotropic position:** it is used only through (ρ^{n+2})₂ = 0 and through the common second moment of the marginals; the reduction in Section 2.3 is complete. Lemmas 3.1, 3.2 and 4.3 were tested on 14 isotropic bodies in each dimension (ℓ_p balls, also cut by a ball; `bodies.py`): no violation; cube and cross-polytope give equality in (b), (d), (e) where they should.
5. **Theorem 1 needs no smoothness.** ρ is Lipschitz; (2.5) and (2.6) hold almost everywhere for every convex body; (P8) is used only as "S_K has the density c·A_K^{n+1}" in the proof of Proposition 2.1, where statements almost everywhere are enough; all functions to which the spectral gap or Lemma 6.1 is applied are Lipschitz.
6. **Introduction and credits.** Both quotations from the paper of 1956 are exact (p. 92), also "answer is affirmative for two dimensions" without a proof. The statements about the paper of 2021 are correct: most general sense of the equation, linear invariance with the factor |det T|^{1−n}, isotropic position, no explicit neighbourhood. Balestro–Martini–Shonoda, Theorem 6.2: correct. The theorem numbers of the three companion papers are correct. A search today found no other result on Problem 8. Two credits are missing (F2, F3).

## 2. Computations of the first proof

- All programs in `code/` were compiled and run again. `verify5.cpp`, `verify6.cpp`, `region6.cpp`, `second_n6.cpp`: outputs identical to the stored ones, apart from the header line (ALL PROVED, ALL PROVED, REGION PROVED, ALL VERIFIED). `verify_n5.py`, `verify_n6.py`, `verify_region_n6.py`, `second_n6.py`: 235 of 235 entries, 368 of 368 records, ALL VERIFIED, ALL VERIFIED.
- n = 5: all 203 cells checked with own primal linear programs, written from the text (`first_lp.py`): 43 empty, 119 by (E2), 41 by (E3); no problem; the intervals cover [1.01, 7/3], the parts cover all N. (Fewer cells need (E3) than in Table 2, because the bounds are optimal here.)
- n = 6: all 317 cells checked in the same way (`first_lp.py`, all features of Proposition 5.1: g, P, the broad function, S_omega, S_y): 12 empty, 200 by (E2), 105 by (E3); no problem; smallest margins 2.7e-5 in D_1 − D_T and 2.6e-4 in E F; the intervals cover [1.003, 8/3], the parts cover all N.
- Bodies near the ball (`near_own.py`): with own numbers in (6.3), F ≥ 0.92(x−1)² for n = 5 and F ≥ 0.82(x−1)² for n = 6; needed 0.25. Table 1 is right except F4.
- Lemma 6.1 compared with the true eigenvalues of caps for n = 4, 5, 6: correct, equality for n = 4.
- All numbers in Section 7.1 and Table 2 (cells, intervals, ranges of δ, β, C, 80 + 84 cells, 82, 152, three cells with 0.9 s_a, at most five multipliers) agree with the certificate files; the description of the rounding, of the partitions and of the number of intervals agrees with the programs.
These own programs work in floating point on grids: they confirm that text, programs and certificates agree, and are not part of the proof.

## 3. Issues (all MINOR)

- **F1** Abstract: "contradictory for a solution that is not a ball" is false as it stands, because all ellipsoids are solutions. It must be a solution in isotropic position.
- **F2** Section 3: the bounds of type (d) in Lemma 3.1 are classical (Hensley 1980, Fradelizi 1999). The companion paper for n = 3, 4 says this; here it is missing.
- **F3** Section 1.3: that the harmonics of degree 2 can be removed by a linear map near the ball was used before by Fish, Nazarov, Ryabogin and Zvavitch (2011, Section 2). It is also the idea of the position in Theorem 2(a).
- **F4** Table 1: C = 8.71834… for n = 6 is printed as 8.7184.
- **F5** Section 7.1: P must be defined on (0,∞) and nonincreasing; it is not said what P is on (0, r₀/s_b).
- **F6** Section 5.1: replacing λ by λ_b in the functions with A_p + l_p s_max needs A_p + l_p s_max > 0. This is true, but not said.
- **F7** Section 7.5: the script `convert_second_n6.py`, which `second_n6.cpp` needs, is not named.

House style: author line, acknowledgment, keywords, no overfull lines: in order.
