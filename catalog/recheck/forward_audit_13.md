Curated by Paata Ivanisvili

# Forward audit 13: N002, N004, N005, N006, N012, N018, N022

22 December 2026 (PT). Started 15:26, first version 15:52. None of the seven is own work of this auditor.
Sources opened: arXiv:math/9711209 (TeX) and the published version (J. Amer. Math. Soc. 12 (1999), archived PDF); Volberg, J. Amer. Math. Soc. 10 (1997), Sections 2, 3; arXiv:1202.2406, Section 5.1; arXiv:1306.2653, Section 9;
the archived draft of "The hunt for a Bellman function"; the 31-page preprint of "Bellman function in stochastic control and harmonic analysis". All quotations on the seven sheets are exact.

| problem | verdict | question fully answered? | audit / blind files | own attack | text changes |
|---|---|---|---|---|---|
| N002 | **KEEP, TEXT** | open-ended question ("sufficient for anything"); answered in the stated sense. Both precise versions follow from published arguments; new are the sharp exponents | `targets/strong-ap0-infinite/`: `audit_hostile_A.md` VALID (credits); `blind_reconstruction_A.md` (level 1) VALID, one upper bound (its 3.6) condensed | upper bound for bases re-derived line by line; extremal Gram matrices computed for N ≤ 128: K_N/N^β constant, ‖P_m‖² below Q | credit to Volberg 1997 in `our_status`; one sentence on the sheet |
| N004 | **KEEP** | yes: every 1 < p < ∞, both forms of the copied list, for the family with coefficients ±1 | `targets/haar-lp-two-weight/`: `audit_hostile.md`, `_B`, `_C`; `blind_reconstruction.md`, `_B`, `_C` (level 1) all VALID | whole proof re-derived in one page; 3500 random pairs, no growth with the depth | optional: the published sentence that seems to contradict us is right for arbitrary coefficients (Section B) |
| N005 | **DOUBT (scope); KEEP only with the new texts** | for coefficients ±1 (arXiv version, quoted on the sheet): yes, "not independent". For the arbitrary coefficients a_I > 0 of the published version, which repeats the question: the answer is the opposite (Section A) | `targets/five-conditions/`: `audit_hostile.md`, `audit_hostile_B.md`; `blind_reconstruction_B.md` (level 2, main theorem), `blind_reconstruction.md`, `_C`, `_D` all VALID, for coefficients ±1 only | proof of (1.1)+(T0-1) ⇒ (1.2) re-derived; 4000 random trees: at most 0.37 of the bound; **counterexample for general a_I** | 10 changes: `problems.yaml`, sheet, paper |
| N006 | **KEEP** | yes: none of (8.2)–(8.6) is necessary; doubling weights are named as open | `targets/green-potential/`: `audit_hostile.md`, `_B`; `blind_reconstruction.md`, `_B` (level 1) VALID | failure of (8.2) recomputed: G(\|v′\|²w)/v ≥ c log(1/h) at height h above a narrow atom of w away from supp v, while H is trivially bounded | none |
| N012 | **KEEP** | open-ended question; yes for the reading that the source itself proposes, and this is said in the sheet, `our_status` and the README row | `targets/bellman-equation-solvability/`: `audit_hostile_A.md`, `_B`, `_C`; `blind_reconstruction_A.md`, `_B`, `_C` (level 1) VALID | Theorem 1 re-derived (restriction to lines, minimum with a test function); exponents of Theorem 3(c) recomputed for 1 < c ≤ 1000; dyadic weights μ^k recomputed | none |
| N018 | **KEEP** | yes, literal question; elementary, and the sheet says so | `targets/mini-observations/`: `audit_hostile.md` VALID WITH FIXES, `blind_reconstruction.md` (level 1) VALID | constant 3 and the divergent tail recomputed; a local version (w = 1 on [0,δ], v = 1+\|x\|/δ) also fails, so the example is not only an effect of infinity | none |
| N022 | **KEEP** | yes: no function for any δ, P, c > 0 and δ₁ < 2c, more than the source needs (δ₁ < c) | `targets/bellman-bump/`: `audit_hostile.md` VALID; `blind_reconstruction.md` (level 1) VALID | own proof found in a few lines (below), with the exact gain per cycle | none |

Exact old and new texts (all tested): `/tmp/coord/forward/13.md`.

## Remarks
**N002.** The hostile point is not the mathematics but the count. The question fixes no target. Volberg proves the reverse Hölder inequality (his (3.13)) from (2.1) and (2.3) without the dimension, one year after the question; the failure of the imbedding theorem follows from the weights of Gillespie, Pott, Treil and Volberg. The own part is
quantitative and strong (sharp exponents, bases, power growth in n). With the credit in `our_status` the entry is honest. If the final report wants only precise questions in the main count, N002 and N012 should be counted separately as "open-ended questions, answered in a stated reading".

**N004.** For p > 2 the steps are: (B1), (B3), (B5) give ∫_J(M_Jv)^{p′}w ≤ Cv(J) (Doob decomposition of ⟨v⟩_I under w); this and (B1) give the quadratic A_p condition by duality and Sawyer's theorem; with the potential ⟨v⟩^{1+2/p}⟨w⟩^{2−2/p} it gives Σq_I²⟨v⟩^{1+2/p}⟨w⟩^{2−2/p}|I| ≤ Cv(J), and expanding the r-th power, r = p/(p−2), gives the adjoint
testing condition. The four standard sums are then bounded. Every step uses a_I = 1 (or bounded a_I) once: the Doob decomposition needs all increments of ⟨v⟩_I. This is exactly where arbitrary coefficients fail.

**N005.** The paper knows the published version (it quotes p. 926) but compares the conditions only for a_J = 1 and does not say that the coefficients there are arbitrary. A reader who opens the journal would find our title false for the list printed there. The sheet's problem "for each of the five conditions …" is also stronger than the source and only answered for three of
the five; the new text removes this.

**N006.** The known pair for (8.4) rests on the published two-weight theorem; (8.2), (8.3), (8.5), (8.6) need only smeared atoms. The answer "no" does not depend on (8.4).

**N012.** In (P) every solution is a supersolution, so sufficiency on convex domains is the old observation of the source; the new part is that the Bellman function itself, smooth or not, is a solution, and the failure in general. The sheet says this in the credits.

**N022.** Own proof: let D = (u, v, L, 1) with uv = L = s small. From D go to (u2^{−m}, v2^m, 2^{−m}s, 2^{−m}) in m steps; each step is the midpoint with a point where u = 0, so B/u does not decrease. Raise L to s (cost at most δ₁s(1−4^{−m})/2), then A to 1 (gain cs(1−2^{−m})). This is a rescaled copy of D, and B/u has grown by a fixed positive amount if δ₁ < 2c.

## A. N005 for arbitrary coefficients (own; needs a second reader)
Setting of the published version, Section 4: fixed a_J > 0, Δ_Jf = ½(⟨f⟩_{J₊}−⟨f⟩_{J₋}), A^w_J = Δ_Jw/⟨w⟩_J. Conditions: (1) a_J²⟨v⟩_J⟨w⟩_J ≤ C; (2_w) Σ_{J⊂I}a_J²|Δ_Jw|²⟨v⟩_J|J| ≤ Cw(I); (2_v) dual; (S_w), (S_v) testing of T̃₀f = Σa_J|A^w_JA^v_J|⟨f⟩_Jχ_J on w and v: ∫_I(Σ_{J⊂I}a_J|A^w_JA^v_J|⟨w⟩_Jχ_J)²v ≤ Cw(I) and dual.

*Example 1: (2_w) fails alone.* v = 1; w = 2^n on [0,2^{−n}), 0 on the rest of [0,1); a_J = ⟨w⟩_J^{−1/2} if ⟨w⟩_J > 0, else 1. Then (1) holds with C = 1, and (2_v), (S_w), (S_v) with C = 0, since Δ_Jv = 0. Each J = [0,2^{−k}), k < n, has ⟨w⟩_J = |Δ_Jw| = 2^k and contributes 1 to (2_w) at I = [0,1), w(I) = 1. So C ≥ n.

*Example 2: (S_w) fails alone.* L ≥ 2, n = L², I_k = [0,2^{−k}), σ_k = 2^{−k/L}; w = 2^n on I_n and 0 elsewhere; v has mass σ_k on I_k and is constant on I_k∖I_{k+1} (k < n) and on I_n; a_{I_k} = (1/L)(⟨v⟩⟨w⟩)^{−1/2} for k < n, and (1) with C = 1 for the other a_J. Only the I_k, k < n, have Δw ≠ 0, with A^w = 1 and A := A^v = 2^{1−1/L}−1 ≥ 0.41 (up to sign).
(1): C = 1. (2_w) at I_m: Σ_{k≥m}L^{−2} ≤ 1 = w(I_m). (2_v) at I_m: ≤ L^{−2}Σ_{k≥m}σ_k ≤ (2/L)σ_m. (S_v) at I_m: w sits on I_n, and the value there is (A/L)Σ_{k≥m}σ_k^{1/2} ≤ 4σ_m^{1/2}; so C = 16. With the full test functions the intervals I_k, k < m, add at most (1/L)σ_mΣ_{k<m}σ_k^{−1/2} ≤ 4σ_m^{1/2}, so C = 64.
(S_w) at I_0: on I_j∖I_{j+1} with iL ≤ j < (i+1)L, i ≥ 1, the sum is (A/L)Σ_{k≤j}σ_k^{−1/2} ≥ A2^{(i−1)/2}, and these sets have v-mass 2^{−i−1}. So the integral is at least A²(L−1)/4, while w(I_0) = 1.

*Conclusion.* Translates of the blocks with n, L = 2, 3, …, and small a_J for |J| > 1, give single examples. With the pair for (1.1) on the sheet (a_J = 1) and v ↔ w, each of the five conditions can fail alone. So for arbitrary coefficients the five conditions are independent, as the authors believed; for a_J = 1, or 0 < inf a_J ≤ sup a_J < ∞, they are not.
Both examples were also checked by brute force on explicit step functions, with all dyadic test intervals: example 1 for n ≤ 9, example 2 for L ≤ 3; the closed formulas of example 2 for L ≤ 64: (S_w) = 21, 63, 154, 338 for L = 8, 16, 32, 64, the other four at most 1, 1, 0.2, 8 (32 with full test functions).

## B. N004 for arbitrary coefficients (own; needs a second reader)
The published version says (p. 911) that its Sawyer type theorem fails in L^p, p ≠ 2. For its families Σσ_Ja_J(Δ_Jf)h_J with arbitrary a_J this is right. Let p > 2, v = 1, 2^M > N. [0,1) is an interval of phase 0 with ⟨w⟩ = 1. If J has phase i < N and ⟨w⟩_J = y = 2^{−i}, put R_0 = J; for m = 1,…,M the left half of R_{m−1} is an interval of phase i+1 with average y/2, the right half R_m has the average (1+2^m)y/2;
w is constant on R_M and on the intervals of phase N. a_J = ⟨w⟩_J^{−1/p′} for the phases i < N, all other a_I tiny. Let F_i be the union of the intervals of phase i; |F_i| = (1−2^{−M})^i ≥ 1/e.
*Testing.* a_J|Δ_Jw| = ½y^{1/p}. So for every I with least phase i inside: (Σ_{J⊂I}a_J²|Δ_Jw|²χ_J)^{p/2} ≤ C2^{−i} and ⟨w⟩_I ≥ 2^{−i}, which gives ∫ ≤ Cw(I). The intervals J ⊋ I add at most Σa_Jw(I)|J|^{−1/p′} = w(I)Σw(J)^{−1/p′} ≤ Cw(I)^{1/p}, because w(J) at least doubles from one phase to the previous one. For the dual condition Δ_Jχ_I ≠ 0 only for J ⊋ I, and Σ_{J⊋I}a_J(|I|/|J|)w(J)^{1/p′} ≤ C|I|^{1/p′}.
*Norm.* f = 2^{i/p} on F_i∖F_{i+1} (and on F_N for i = N): ‖f‖^p_{L^p(w)} ≤ Σ|F_i| ≤ N+1, and a_J|Δ_J(fw)| ≥ c for all phases i < N (M ≥ 4), so the square function of fw is at least c√N on F_N. By Khintchine the uniform bound is at least c(N/(N+1)^{2/p})^{1/2} ≥ c′N^{1/2−1/p}. For p < 2 exchange v and w.
Numerically ‖S_a(fw)‖_p/‖f‖ = 0.62·N^{1/3−…}: for p = 3, N = 4096 it is 2.48 = 0.619·N^{1/6}, and for p = 4 it is 4.65 = 0.582·N^{1/4}, with bounded testing constants. So our theorem (coefficients ±1) and the published sentence are both right.
