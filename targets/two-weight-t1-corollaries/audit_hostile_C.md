Curated by Paata Ivanisvili

# N017: hostile audit C of three strengthenings, (R), (B⁺), (A⁺)

Object: Section 5 of `audit_hostile_A.md` (Lemmas R1, R2 and the proofs of A⁺ and B⁺), found by the auditor of `constructor_A.md` and read so far only by their author. Tuesday 22 December 2026, 01:53–01:57 PT; Sections 4 and 5 revised at 02:07 PT after a literature search (02:02–02:08 PT). *Correction:* the first version of this file gave wrong working times and said that a search had found no other source, although only the papers named in the task had been read; it also claimed too much novelty for (R) and A⁺. The verdicts are unchanged.
Independence: before opening Section 5 I wrote complete proofs of my own (`blind_reconstruction_C.md`, frozen 01:53 PT). For (R) they are different (Section 3 below), so the statements have now been proved twice by two readers with two methods.

## 1. Verdicts

| Claim | Verdict | Condition |
|---|---|---|
| R1: `n = 1`, `|k| >= c_0/|x-y|`, first-order bounds `⇒ (w×σ){x ≠ y in I} <= C(𝒯+𝒯^t)²|I|²` | **VALID** | none |
| R2: all `n`, non-degenerate kernel `⇒ A* <= C(𝒯²+𝔪)`, `A <= C((𝒯^t)²+𝔪)`, `𝔪 = sup_Q ℓ(Q)^{-2n}(w×σ){x ≠ y in Q}` | **VALID** | none |
| (R): `n = 1`: `𝒜_2 <= C(𝒯+𝒯^t)` | **VALID** (R1 + R2; also blind reconstruction C) | none |
| A⁺, first part: `𝒜_2 <= C(B_0+B_0^t)`, all `n` | **VALID** | none |
| A⁺: `N ∼ B_n + B_n^t` for non-degenerate `k ∈ 𝒦(C_0)`, all `n` | **VALID** | (H) |
| B⁺: `n = 1`, non-degenerate `k ∈ 𝒦(C_0)`: `N ∼ 𝒯 + 𝒯^t` | **VALID** | (H) |

"(H)" is Theorem 3.1 of arXiv:2612.32079v1 (unrefereed), checked twice elsewhere. Constants: (R), R1: `C_0, c_0`; R2, A⁺ first part: `n, C_0, c_0`; A⁺, B⁺: those of Theorems A and B (also `m`, `χ`).

**One wording correction.** In the task text the constant is written `A_2`. The correct constant is the one-tailed `𝒜_2 = A^{1/2}+(A*)^{1/2}` with integrals over the complement of the cube. With common atoms the two-sided constant is not controlled by any test: for `σ = w = δ_0` all tests and `N` vanish, but `σ(Q)w(Q)/|Q|² = ∞` is not bounded.

## 2. Line-by-line check of Section 5

**R1.**
- *Half-open intervals.* `1_{[α,β-1/i]} ↑ 1_{[α,β)}`, `k_τ(x,·)` bounded with bounded support, `σ` locally finite: pointwise convergence and Fatou. Correct.
- *Constant `Λ >= max(1,4C_0/c_0)`.* For `|x-c_J| >= Λ|J|`, `y ∈ J`: `|k(x,y)-k(x,c_J)| <= C_0(|J|/2)/((1-1/(2Λ))²|x-c_J|²) <= 2C_0/(Λ|x-c_J|) <= c_0/(2|x-c_J|)`. Correct; only first-order bounds are used.
- *Pigeonhole.* `K = 8Λ` pieces; `σ(I_j) >= σ(I)/K`, `w(I_i) >= w(I)/K`. Correct.
- *(1).* `1_{I_j} = 1_{I^-∪I_j} - 1_{I^-}` with `I^-, I^-∪I_j` intervals; this is where the line enters. On `I∖N_2` the truncation with `a <= Λℓ/4`, `b >= 2L` is inactive for `y ∈ I_j`, because `Λℓ/2 <= |x-y| <= L`. The lower bound `c_0σ(I)/(2KL)` uses `|x-c_j| <= L` and `|x-c_j| >= Λℓ`. Correct. (2) is the same for `T_τ^t` with the bound for `D_xk`.
- *Case 1.* `|i-j| >= Λ+1` gives `|x-c_j| >= (Λ+½)ℓ` on `I_i`, so `I_i ⊂ I∖N_2`, and `M(I) <= σ(I)w(I) <= Kσ(I)w(I_i) <= C𝒯²L²`. Correct.
- *Case 2.* `N_1∪N_2 ⊂ {|x-c_j| < 2Λℓ}`, a set of length `4Λℓ = L/2`, which lies in a half-open `I' ⊂ I` of length `L/2` (shift it to one end of `I` if it would stick out). The decomposition `M(I) <= w(I∖N_2)σ(I) + w(I)σ(I∖N_1) + M(I')` is correct: if neither of the first two alternatives holds, then `x ∈ N_2`, `y ∈ N_1`.
- *Iteration.* The constants do not depend on the step; `M(I^{(s)}) → (w×σ){(x,y) ∈ E×E : x ≠ y} = 0` by monotone convergence, since `E` has at most one point. The geometric series gives the claim. Correct.
- *Closed intervals.* A closed interval of length `L` lies in a half-open one of length `2L`. Correct.

**R2.** This is Step 2 of the proof of Lemma 2.1 of arXiv:2612.32079 (there for the Riesz kernel, with `K_0 = 2` near indices). Changes: the direction of the kernel is replaced by the base-point bound of Proposition 5.1, Step 1, which requires `K_0` near indices with `2^{K_0-1} >= Λ`.
- Near indices: at most `K_0+2` per group; `σ(P)∫_{W_k}|x-c_Q|^{-2n}dw <= (2/r)^{2n}M(P_{k+1}) <= 4^{2n}𝔪`, because `P ∩ W_k = ∅`. Correct.
- Middle indices `i+K_0 <= k <= j-2`: `3J ⊂ B∖P` (points of `3J` have `|·-c_Q|_∞ ∈ [31r/64, 65r/64]`, and `P ⊂ P_{k-2}`); bounded overlap over `J` and `k`; truncation inactive (`r/128 >= ℓ(P)/32`); `|T_τ1_P(x)| >= c r^{-n}σ(P)` on `J∩W_k`, because `|x-c_Q| > r/2 >= Λℓ(P)`; the error `C_0(128/r)^nσ(B∖P) <= Cδr^{-n}σ(P)`. Correct.
- Summation: disjoint Borel parts of the `J∩W_k`; `Σ_J 𝒯²σ(3J) <= C𝒯²σ(B)`; from group to group `σ(P)` grows by at least `1+δ`. Correct. `N → ∞` is a monotone limit.
- For `A` the roles are exchanged, and the bound for `D_xk` is used. Correct.

**A⁺.** Proposition 5.1 uses `N` only through `‖T_τ1_Q‖_{L²(w)} <= Nσ(Q)^{1/2}` (Steps 1–3) and `‖T_τ^t1_Q‖_{L²(σ)} <= √m N w(Q)^{1/2}` (Step 4). Checked line by line in `constructor_A.md`, Section 5: true. So `A* <= CB_0²`, `A <= C(B_0+B_0^t)²`. With `B_0 <= B_n`, Theorem A gives A⁺; the converse is (4.1).

**B⁺.** R1 gives `𝔪 <= C(𝒯+𝒯^t)²`, R2 gives `𝒜_2 <= C(𝒯+𝒯^t)`, Theorem B gives `N <= C(𝒯+𝒯^t)`. The reduction of polynomial tests to indicator tests (Proposition 6.1 of `constructor_A.md`) uses only the size of the kernel; I re-checked it: the far part is a Hardy operator bounded by `𝒜_2`, the near part lives on intervals `J` with `|J| <= 8θ s(x)` on which `|p|` is comparable to a constant. No gap.

**Remark after R1** ("no analogue for cubes in `R^n`, `n >= 2`"). Correct for the *device*. The *statement* is known for the vector of Riesz transforms in all dimensions (Lemma 2.1 of arXiv:2612.32079, by oddness). For general non-degenerate kernels and `n >= 2`, `𝒜_2 <= C(𝒯+𝒯^t)` is open as far as I know; by R2 it would suffice to bound `𝔪`.

## 3. The independent proof (blind reconstruction C)

It uses the same subtraction trick (tests on nested intervals), but not R1 or R2:
1. a separated `A_2` condition, `w(P)σ(P') <= CΘ dist(P,P')²` for small intervals (`Θ = (𝒯+𝒯^t)²`), by an extremal argument that decides which of the two tests to use;
2. the near part of the tail by a Whitney decomposition at the end point;
3. the far part by grouping the dyadic shells according to the dyadic levels of `w` between the interval and the shell, and by one application of the subtraction trick to each group. This replaces the grouping by `σ`-mass in R2.
Both proofs give constants that depend only on `C_0, c_0`.

**Numerics (evidence only).** `code_blind_C/r_search.py` (hill climbing over discrete pairs with common atoms; Hilbert kernel, `|x-y|^{-1}`, and vector kernels with turning direction): 24 completed runs with 12 points, four for each of the six kernels, finished 02:36 PT; the largest ratio `𝒜_2/(𝒯+𝒯^t)` is `1.98` (vector kernel, `γ = 3`, even). `r_search_2.log` also contains the first two lines of a run that was interrupted and repeated. The 118 discrete pairs of Section 10 of `audit_hostile_A.md` point the same way.

## 4. Novelty and credit (revised 02:07 PT)

- **Hilbert transform.** That the two local tests alone characterize boundedness is due to Sawyer and Wick; reported in E. T. Sawyer, *An optimal reprise of the NTV conjecture for the Hilbert transform*, arXiv:2302.13920v14 (6 December 2026): Lemma 3 (`A_2` for adjacent intervals from the two local tests, by subtraction of tests) and Corollary 4. It is also the case `n = 1` of Theorem 1.1 of arXiv:2612.32079. So **for the Hilbert kernel, (R) and B⁺ are known**. (Automated assistance disclosed by the authors of both papers; this does not change the credit.)
- **Real-valued kernels on the line.** A real-valued non-degenerate kernel is continuous off the diagonal and has no zero, so it has a constant sign on `{x < y}` and on `{x > y}`. The proof of Sawyer's Lemma 3 uses only this sign and the size of the kernel, so it holds verbatim. Summing over dyadic pairs of adjacent intervals gives the conclusion of R1, and the tails follow as in Step 2 of Lemma 2.1 of arXiv:2612.32079. So **for real-valued kernels (R) is a direct combination of known arguments.** The pieces and the iteration in R1 are needed only for vector-valued kernels whose direction turns.
- **Vector of Riesz transforms, all `n`.** One-tailed `𝒜_2` from the two local cube tests: Lemma 2.1 of arXiv:2612.32079.
- **Global tests ⇒ `A_2`.** Hilbert transform: Hytönen, arXiv:1312.0843, Lemma 2.1. Kernels on `R^n` elliptic in the sense of Stein, arbitrary measures: tests with output in the tripled cube imply an `A_2` condition for separated cubes, Sawyer and Wick, arXiv:2211.01920 (J. Geom. Anal. 35 (2025), 44), Theorem 1(1) and Section 4; for `p = 2` the quadratic conditions there are the scalar ones. So **the first part of A⁺ is a routine extension.**
- **T1 theorems for other elliptic kernels on the line.** Sawyer–Shen–Uriarte-Tuero, arXiv:1607.06071v3, Theorem 5: elliptic and gradient elliptic kernels, with the four Muckenhoupt conditions as hypotheses. Versions 3–7 of arXiv:2302.13920 (12 March – 19 April 2023), Theorem 11 (v3–v5) or 12 (v6, v7), state the same with the `A_2` condition for adjacent intervals only; the extension is missing from v8 (30 April 2023) on. I do not know why, so it is cited on the sheet as stated in those versions, not as a theorem.
- **Verdict.** New as far as I can tell: (R) for vector-valued kernels on the line whose direction turns; B⁺ for kernels that are not gradient elliptic; A⁺ (the characterization by polynomial tests alone). B⁺ and A⁺ are conditional on (H).
- **Searches (22 December 2026, 02:02–02:08 PT).** Seven web searches (testing implies Muckenhoupt conditions; offset conditions; polynomial tests; convex elliptic kernels; fractional Riesz transforms; Cauchy transform; elliptic but not gradient elliptic kernels; survey of two-weight testing); four queries to the arXiv listing; versions 3–14 of arXiv:2302.13920; arXiv:2211.01920, 2610.16123, 2610.15002, and Section 11 of 2612.32079. The works citing the main papers could be listed only in part (about 100; the index refused further queries). No other source for the three items called new was found.

## 5. Wording for the sheet (LaTeX)

```latex
\item \emph{The $A_2$ conditions are redundant.} For a non-degenerate kernel on the line ($|k(x,y)|\ge c_0|x-y|^{-1}$,
first-order bounds, values in $\R^m$) the two one-tailed $A_2$ conditions follow from the two local tests on intervals,
uniformly over truncations; common point masses are allowed. Hence, conditional on \cite[Theorem~3.1]{LSVW}, for all such
kernels with two derivatives the two local tests alone characterize the two-weight inequality. In $\R^n$ the tests on
$p\mathbf 1_Q$, $\deg p\le n$, alone characterize it for non-degenerate kernels with $n+1$ derivatives (conditional on the
same theorem). For the Hilbert transform the statements on the line are due to Sawyer and Wick \cite[Lemma~3, Corollary~4]{S26},
and for real-valued kernels the first one follows from the same argument.
```

The sheet N017 uses this content as Theorem 1(a), (b), Theorem 2(i) and the paragraph *Credits and novelty*.
Status of N017 after the addition: unchanged (PARTIALLY SOLVED); the main result remains conditional on the unrefereed (H).

## 6. What remains

Nothing in Section 5 of `audit_hostile_A.md` needs a correction. Open: (H) unrefereed; the bound for `𝔪` for general non-degenerate kernels in `n >= 2`; degenerate kernels; `p ≠ 2`.
