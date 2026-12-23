Curated by Paata Ivanisvili

# Paper audit 2: paper/busemann-petty-8-dimensions-five-six

22 December 2026 (PT). Started 15:55. **FIRST VERSION, 16:14; computations for the first proof are still running.**
Audited `main.tex`: md5 87e212088f2806bc0555cbfaa93e617a. (The task names 90c4e48123be8e0cdf6a713de4fe02c2; at 15:55:46 two sentences were changed by the writer, item (1) of Section 1.3 and the last sentence of Section 1.4. Both are correct.)
The paper was read completely, from the end to the beginning; audit 1 was not opened.

**Verdict so far: ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 6. Exact texts: `code_audit2/changes.md`.

## 1. Answers to the points of attack

1. **Theorem 2 with the larger numbers: correct.** Every step of Section 8 was derived again and all constants were recomputed with 40 digits (`code_audit2/sec8.py`): η·C_* ≤ 0.0493 for 3 ≤ n ≤ 10⁶ tested (the text proves ≤ 0.052), the contradictions in Step 4 hold in both ranges with the exact coefficients, and (b) follows from (a) for all n tested. So this proof has now three readers.
2. **Section 7.5: correct.** (7.1)–(7.4) derived again. The 105 cells were checked with own programs that solve the primal linear programs (maximum of the means over all probability measures on a grid) and do not use the stored multipliers: one cell empty, 102 cells with min E F ≥ 0.0027, both cells near the ball positive with room, and (7.1) holds in all cells.
3. **The master inequality (Proposition 2.1): correct**, with the right exponents and signs: tested on ellipsoids in ℝ⁵ and ℝ⁶, which satisfy (P8); it is almost sharp for small eccentricity (1.0153 ≤ 1.0157) and holds for three functions P and in the form of Remark 2.2(b). The degree by degree estimate ((2.2), (2.3), Lemma 3.1(f), Lemma 4.2) loses nothing that is needed later.
4. **Isotropic position:** used only through (ρ^{n+2})₂ = 0 and the second moments of the marginals. The reduction to it (Section 2.3) is complete.
5. **No smoothness is needed.** ρ is Lipschitz; (2.5) and (2.6) hold almost everywhere for every convex body; (P8) enters only as absolute continuity of S_K, in the proof of Proposition 2.1; all functions of ρ to which the spectral gap is applied are Lipschitz.
6. **Introduction.** Both quotations from the paper of 1956 (p. 92) are exact, also "ten problems on the central sections". The statements on the paper of 2021 are correct (most general sense of the equation, linear invariance in its Section 2, isotropic position, no explicit neighbourhood). The theorem numbers in the three companion papers are correct.

## 2. Issues (all MINOR)

- **F1** Abstract: "contradictory for a solution that is not a ball" is false as it stands, because all ellipsoids are solutions; it must be a solution in isotropic position.
- **F2** Section 3: the bounds of type (b), (d) in Lemma 3.1 are classical (Hensley 1980, Fradelizi 1999). The companion paper for n = 3, 4 says this, this paper does not.
- **F3** Section 1.3: the idea to remove the harmonics of degree 2 by a linear map near the ball is from Fish, Nazarov, Ryabogin and Zvavitch (2011, Section 2); it is also the idea behind the position in Theorem 2(a).
- **F4** Table 1: C = 8.71834… for n = 6, printed 8.7184.
- **F5** Section 7.1: P must be defined on (0,∞), but it is not said what P is on (0, r₀/s_b).
- **F6** Section 5.1: for the functions with A_p + l_p s_max one needs A_p + l_p s_max > 0 when λ is replaced by λ_b; this is true, but not said.

(to be completed)
