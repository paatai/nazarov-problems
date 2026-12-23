Curated by Paata Ivanisvili

# Hostile audit A — N138, chains of lattice runs in arbitrary cosets at length 1

Tuesday 22 December 2026, 11:57 PT to 12:11 PT.
Audited file: `constructor_A.md`, md5 9ac9fb24d2abaa06c857befd21e2b698, the same at the start and at the end. Also read: `SKETCH.md`, `MAIN_READY.txt`, `blind_statements_A.md` (named in the task; its statements agree with the constructor's), the sheet N138, `paper/mps-inequality`, `paper/mps-critical-length`. No other `blind_*` file was opened.

## 1. Verdict

| Claim | Verdict |
|---|---|
| **Theorem 1.** Q ≥ 1, 0 < κ ≤ 1; 1-separated Λ with λ_j − λ₁ ≤ Qj; union of consecutive lattice runs in arbitrary cosets with starting ranks r_{i+1} ≥ (1+κ)r_i, i ≥ 2: ∫_{−1/2}^{1/2}\|Σa_je(λ_jt)\|dt ≥ c(Q,κ)Σ\|a_j\|/j for all complex a_j | **VALID** |
| **Corollary 2.** Absolute constant for ⋃_{i≤m}(θ_i + {2^i,…,2^{i+1}−2}), all m, all θ_i ∈ [0,1) | **VALID** |
| Lemmas 3, 4, 5 (generating function), Proposition 6 (functions T_k), Lemmas 7, 8 | **VALID** |
| Section 7, last item (periodic patterns: such T_k do not exist) | heuristic, not proved in the file; not for the sheet |

**Required fixes: none.** Optional remarks: Section 6.
**What it answers:** Question 9.2 ("dyadic twists") of `paper/mps-inequality`, the last question of `paper/mps-critical-length`, and the case that the sheet names as the simplest undecided one. All three have a positive answer.
**What it does not answer:** Nazarov's question itself. N138 stays PARTIAL.
**Novelty:** new as far as I can tell (Section 5).

## 2. Line-by-line check

**Section 0, Corollary 2.** r_i = 2^i − i, r_{i+1} − 2r_i = i − 1 ≥ 0; the gaps are 2+θ_{i+1}−θ_i > 1; λ − λ₁ ≤ j+i−1 ≤ 2j. So Q = 2 or 3 and κ = 1. Correct.

**Section 2.** (2.1): after the translation λ₁ = 1, j ≤ λ_j ≤ 1+Qj. (2.2): r_{i+1}−r_i is an integer ≥ 1 and ≥ κr_i. (2.3): p_{i+1} ≥ (1+κ₁)p_i for i ≥ 2, so all three sums are geometric; this holds for y < 0, too. q_i = ⌈G_i−5/4⌉ ≥ 0 gives g_i ∈ (¼,5/4] and α_i ∈ [−¼,¾). p_{i+1}−g_{i+1} = max Γ_i + q_{i+1} is a point of p_i+ℤ, so Γ_i ⊂ Z_i. Integer jumps give α_i = 0.

**Lemma 3.** The poles of J_m are zeros of the product of the later factors, because p_{m+1}−g_{m+1}−n runs through all points of p_m+ℤ below p_{m+1}−g_{m+1}. Reflection formula and telescoping of the sines: derived again. The errors of Stirling's formula are O(1/(1+|y−p_i|)), and their sum is bounded by (2.3) **independently of the number of junctions**. If 0 < p_{m+1}−y < 1, the function 1/(Γ(1−w−α)Γ(w)) has only the zeros w = 0 and w = g in reach, and g ≥ ¼; the compactness argument is correct. The other zeros have distance ≥ ¼, also if the run m consists of one point.

**Lemma 4** (the point named first by the constructor). For y < 0 the zeros −y_n and the poles −n near y have different indices; the proof compares each of the two sums with its own integral and never pairs −y_n with −n. The local errors are O((1+n)^{−2}+|x(n)−Y|^{−2}), since |h(s)| ≤ C/(1+s), so they are summable with a bound that does not depend on β or on s. The change of variables with x′ = 1+h is exact, and ∫_{R′}^{R′+β_∞} log|u−Y|du − β_∞ log R → 0. The replacement of |x(s)−Y| by 1+|y|+s costs ∫(1+u)^{−1}|log(|u−Y|/(1+Y+u))|du ≤ C uniformly in Y; I checked the ranges u ≤ Y/2, Y/2 ≤ u ≤ 2Y, u ≥ 2Y and Y ≤ 1.

**Lemma 5.** With ∫χ_P = 1 and ∫χ_P log s ds = log P (computed again) the compensation of (1+|y−p_i|)^{α_i} has the relative error O(min((1+|y|)/p_i,(1+p_i)/|y|)), which is summable over i. The indices with p_i < A₀ are finitely many (number depending on Q, κ). The signs of α_i play no role. The factor 2χ_{D_k} gives (1+2^{−k}|y|)^{−2}. A₀ is chosen before k and Λ. Correct.

**(3.3).** Two junctions in [y/2,2y] have distance ≥ cy, so at most one factor of w is not of order 1. w² ≤ C(1+Σ((1+y)/(1+|y−p_i|))^{1/2}) and w^{−1} ≤ C(1+Σ(…)^{3/4}) are summable. This is the only place where the range −½ < α < 1 is needed.

**Proposition 6.** E is entire; E(λ) = b_λ on J_k and E = 0 at all other zeros of S_k; Λ is contained in the zeros. Type: sin π(z−p_s) has type π, the other factors grow polynomially off the strip; so the type is exactly π and T_k lives on I. E = O(|y|^{−3}), so T_k ∈ C¹ and T_k(±½) = 0. *Far from J_k:* |y−λ| ≥ ¼(2^k+|y|) for y ∉ H holds with the constants given. *(4.1), last bound:* C2^{−2k}2^{6k}ΣR^{−6}R. *Far part near a junction:* the three groups of λ were estimated again for α > 0, α = 0 and α < 0; the bound C2^{−k}(2^k/d)^{1/3} is right, and its square is integrable over H with the integral C2^{−k}. *Near part:* d is 1-Lipschitz, so d(λ) lies between ⅜2^j and 3·2^j; w is constant up to factors on Λ_K; Lemma 7. The number of the intervals K for each j is bounded because the number of junctions in H is bounded. Correct.

**Lemma 7.** Correct (kernel p.v. 1/x ∗ φ, remainder O(1/(1+x²))).

**Lemma 8.** ‖h_l‖₂² ≤ 2‖v_l‖₂²; √2·2^{−1/2}/(1−2^{−1/2}) = 3.41… ≤ 4; the telescoping sum with x ≤ (1−e^{−εx})/(1−e^{−ε}). G_k is the exponential of an absolutely convergent series with frequencies ≥ 0, so it has the same property.

**Section 5.** *Frequencies that leave the lattice:* T_kG_k has the transform Σ_{l≥0}Ĝ_k(l)T̂_k(λ+l), and λ+l need not belong to Λ or to any zero of S_k. This is why (4.1) contains the square sum over λ+ℕ; it is applied only for 2^m ≥ (Q+1)2^{k+2}, as required. For the other k only the L² bounds are used. The errors add up to C₁ε2^{−m} ≤ 2C₁ε/r(λ): pointwise, as needed for the absorption. ε depends on Q and κ only. Correct.

## 3. The attack points of the task

1. *Exponents and compensation.* Correct, uniform in the number of junctions; see Lemmas 3–5.
2. *Short runs.* A run of one point followed by a long gap: Z_i contains the free points of p_i+ℤ up to the next junction. No lower bound for the length of a run is used.
3. *Sup bound and L² bound of T_k.* The sup bound comes from ∫_ℝ|E| ≤ C, the L² bound from (4.3). Both use |b_λ| ≤ 2^{−k}. For arbitrary ℓ² data they are false (Ingham); there is no contradiction, since a near null vector |ξ|^{−1/2} at the jump ½ has Σ_{J_k}|a_λ| ≤ C2^{k/2}‖f‖₂.
4. *Pointwise errors, summation over the blocks.* Correct; the exact zeros of T̂_k on Λ∖J_k remove all interactions between different runs, so nothing has to be absorbed by Ingham's inequality.
5. *End points t = ±½.* T_k is continuous on ℝ and vanishes there; F is a continuous function on ℝ/ℤ.
6. *Dependence on Q and κ.* Through (2.3), A₀ and M₁ only.
7. *Is it too strong?* The hypothesis of geometric growth is really used: with many junctions of comparable rank the exponents add up at intermediate scales, and the range (−½,1) of length 3/2 is no longer enough. The proof gives nothing for equal long runs, in agreement with Section 7 of the file.

## 4. Numerics (evidence only; `code_audit_A/`, own code)

`genfun.py` computes S_k from (3.1); it was compared with a 40-digit evaluation of the original formula (agreement in all printed digits).

- **Lemma 5** (`lemma5_check.py`, `lemma5_long.py`): the quotient of the two sides for up to 11 junctions and several k: between 0.12 and 62 if all exponents are −¼; 2·10⁻³ and 2·10⁴ for random cosets; 5·10⁻⁴ and 5·10⁴ if all are ½; 3·10⁻⁵ and 7·10⁵ if all are close to ¾. For up to 15 junctions and k in the middle of the chain it does not grow any more: with exponents close to ¾ the maximum is 4.6·10⁵, 4.9·10⁵, 1.0·10⁵, 4.9·10⁴ for 9, 11, 13, 15 junctions.
- **Proposition 6** (`prop6_check.py`): the samples of E on one coset θ+ℤ reproduce E at other points (this tests that the type is exactly π) and the interpolation conditions, up to the truncation error. The largest values of 2^{k/2}‖T_k‖₂ over flat data that an ascent finds do not grow with k: 1.2 to 1.8 (all exponents −¼), 55 to 120 (random cosets), 3·10³ to 1.2·10⁴ (alternating chain, A₀ = 16, k = 4 to 9; the constructor reports values between 4·10³ and 10⁴), 2·10⁶ to 1.4·10⁷ (all exponents close to ¾, A₀ = 32). The size of the constants comes from the compensation, as he says.
- **Section 5** (`dual_check.py`): the complete function F for 4 to 8 blocks: the error of the damping factors is at most 1.4·ε2^{−m} for λ ∈ J_m, without growth.
- **The inequality itself.** ρ = ∫_I|f|/Σ|a_j|/j.

| Blocks m (number of frequencies) | Method | alternating 0, ½ | random θ_i | consecutive integers |
|---|---|---|---|---|
| 2 (4) | LP, all sign patterns | 0.634 | – | 0.712 |
| 3 (11) | LP, all sign patterns | 0.561 | – | 0.596 |
| 4 (26) | LP and local search | 0.526 | 0.530 | 0.532 |
| 5 (57) | LP and local search | 0.504 | 0.491 | 0.491 |
| 6 (120) | local search | 0.482 | 0.499 | 0.457 |
| 7 (247) | local search | 0.473 | 0.484 | 0.433 |
| 8 (502) | local search | 0.465 | 0.464 | 0.419 |

  For m = 2, 3 the coefficients are real and the minimum is global (up to 2 percent). For m ≥ 4 the values are upper bounds for the minimum. The starts contain the critical profile |ξ|^{−1/2} at one junction and at all junctions. For m ≤ 4 the alternating chains are slightly worse than the integers, for m ≥ 5 they are not; the ratio of the two values increases from 0.89 (m = 2) to 1.11 (m = 8).
- *Two errors of mine, corrected:* wrong signs of S_k on a part of the positive axis (found by the interpolation test), and too few quadrature nodes in the first local search (it gave ρ = 0 for the integers, which is impossible).

## 5. Literature and novelty

Searches of 22 December 2026: seven queries to arXiv, two web searches. The survey of Jaming and Saba (arXiv:2311.17714, 2024) and Jaming–Kellay–Saba (arXiv:2303.10919) state the case of length 1 as open. Jaming–Kellay–Saba–Wang (arXiv:2409.07093) treat frequencies whose gaps tend to infinity. New papers on Littlewood's conjecture (arXiv:2612.03970, 2602.16482) concern integers and coefficients 1; arXiv:2610.14981 uses long intervals. Nothing on unions of runs in different cosets at length 1.

The dual function is that of McGehee, Pigno and Smith in Nazarov's form; interpolation by generating functions with weights |y−p|^α is standard for Paley–Wiener spaces (Lyubarskii–Seip 1997, and earlier work on exponential Riesz bases). New as far as I can tell: the theorem; the use of flat data, for which the range of the exponents is −½ < α < 1; the compensation of the junctions by zeros on the free half-axis.

## 6. Optional remarks (no change of the proof)

- O1, §7, third item: "do not exist" should read "we expect that they do not exist"; the test with |sin(πξ/ℓ)|^{−1/2} is a sketch.
- O2, §0: Q = 2 is enough in Corollary 2.
- O3, §5: say that the Fourier series of G_k−1 converges absolutely (it is the exponential of such a series); then d_k = Σω_lT̂_k(λ+l) needs no further reason.
- O4: junctions with an integer jump may be ignored (α_i = 0). So the growth condition is needed only for the junctions at which the coset changes.
- O5: a dyadic block of ranks with two changes of the coset at a distance d, 1 ≪ d ≪ rank, is not covered, even if this happens in every block only once. This is worth a sentence next to "equal long runs" in Section 7.

## 7. Accepted wording for the sheet

```latex
\begin{theoremE} For all $Q\ge1$ and $0<\kappa\le1$ there is $c=c(Q,\kappa)>0$ with the following property. Let $\lambda_1<\dots<\lambda_N$ be $1$-separated with $\lambda_j-\lambda_1\le Qj$ for all $j$. Suppose that $\{\lambda_1,\dots,\lambda_N\}$ is the disjoint union of lattice runs $\Gamma_1,\dots,\Gamma_s$, in increasing order and in arbitrary cosets of $\Z$, such that the ranks $r_i$ of $\min\Gamma_i$ satisfy $r_{i+1}\ge(1+\kappa)r_i$ for $2\le i<s$. Then
\[
\int_{-1/2}^{1/2}\Bigl|\sum_ja_je^{2\pi i\lambda_jt}\Bigr|\,dt\ge c\sum_j\frac{|a_j|}j\qquad\text{for all }a_1,\dots,a_N\in\C .
\]
The constant does not depend on $N$, on the number $s$ of the runs, on their lengths or on their cosets.
\end{theoremE}
In particular there is an absolute constant for the sets $\bigcup_{i=1}^m(\theta_i+\{2^i,\dots,2^{i+1}-2\})$ with arbitrary $m$ and $\theta_1,\dots,\theta_m\in[0,1)$, for example for $\theta_i$ alternating between $0$ and $\frac12$.
```

*Idea of the proof:* "One needs functions T_k on I with prescribed values |b_λ| ≤ 2^{−k} of T̂_k on the dyadic block of ranks 2^k ≤ j < 2^{k+1}, T̂_k = 0 at the other frequencies, |T_k| ≤ C and ‖T_k‖₂ ≤ C2^{−k/2}. They come from an entire function with zeros at the frequencies and at free points of the cosets, which behaves like |y−p|^α near a change p of the coset. For such bounded data every α ∈ (−½,1) is allowed, so α can be chosen in [−¼,¾) for every jump; for arbitrary ℓ² data the jump ½ is critical. The powers of the different junctions are compensated by moving zeros on the half-axis below λ₁, which is free. Then F = ΣT_kG_k with the damping factors of McGehee, Pigno and Smith."

*What remains open:* the last sentence of the subsection is to be replaced by: "By Theorem E a negative answer also needs, for all Q and κ, sets that violate its hypotheses: two changes of the coset at ranks r < r′ < (1+κ)r, or an element with λ_j − λ₁ > Qj. The simplest case that we cannot decide is a union of n runs of L consecutive elements, alternately in ℤ and in ½+ℤ, where n and L both tend to infinity."

*Not to be written:* that Nazarov's question is answered; that the jump ½ is not critical (for the L² inequality it is); a value of c; the statement on periodic patterns as a theorem.

## 8. Sentences that become outdated

- Sheet N138: head line (add Theorem E); "What remains open", last sentence; the sentence before it stays true.
- `problems.yaml`, N138, `our_status`: "The simplest undecided case is a chain of dyadic blocks in alternating cosets ℤ and ½ + ℤ".
- `catalog/openness/E1_uncertainty.md`: one dated line at the end of the block.
- `paper/mps-inequality/main.tex`: Question 9.2 (l. 928–930) is answered; l. 932 "This seems to be the first open case; we cannot decide it even if θ_i alternates between 0 and ½"; l. 916 and l. 941 refer to this question. Question 9.3 (l. 934–939) is not answered, but no longer needed for this purpose. l. 943 (the jump ½ is critical for L² methods) stays true.
- `paper/mps-critical-length/main.tex`: l. 168 ("We cannot decide the question for them": still true for equal long runs, no longer for dyadic chains); l. 591–597 (the question at the end) is answered; l. 601, last sentence ("it is not clear whether it is critical for the L¹ inequality"): for these sets it is not; l. 603–607 (Remark, "a plan") is superseded.
