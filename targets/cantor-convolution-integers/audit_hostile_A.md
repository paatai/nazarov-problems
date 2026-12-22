Curated by Paata Ivanisvili

# Hostile audit A — convolutions of Cantor measures for two integer bases (N189; bears on N190(a))

**Object:** `constructor_A.md`, md5 6a96f7fe1bf3f1175b075513d102c55a (checked), read completely, and `code_A/`. **Time:** 2026-12-22 00:14 PT to 2026-12-22 00:27 PT. No `blind_*` file was opened.
**Notation** as in the report: ν^λ = μ_{1/p} ∗ (μ_{1/q} ∘ S_λ^{−1}).

## 1. Verdicts

| Claim | Proof | Novelty |
|---|---|---|
| **Theorem C** (computable λ* with ν^{λ*} ∈ L²) | **VALID** | new as far as I can tell; standard method |
| **Proposition 1** (L² criterion, digit bounds) | **VALID** | elementary |
| **Proposition 2** (decay of a digit factor forces decay along λp^n/(1−1/p)) | **VALID**; its interpretation in words is wrong as stated (fix 2) | elementary; not found elsewhere |
| **Proposition 2′** (sufficient condition for (3,4), λ = 1) | **VALID** | Shmerkin's argument made explicit |
| **Proposition 3** (non-robustness) | **VALID**; one hypothesis is superfluous (fix 5) | known ingredients |
| **Proposition 4** (identity with A_k + B_m) | **VALID** | **KNOWN**: published on 23 September 2026 (fix 1) |
| §§6–7 (analysis, missing lemmas) | commentary, not audited as a result | not for the sheets |
| §8 (numerics) | reproduced (Section 5) | evidence only |
| **Document as a whole** | **VALID WITH FIXES**; no fix touches a proof | |

The question itself (λ = 1, for example (¼, ⅓)) stays open. The report says so clearly. Status of N189 and N190: unchanged.

## 2. Required fixes

1. **Proposition 4 is known.** The identity is Theorem 3.7(ii) of "A moving target for Erdős problem 125" (web publication signed MrlyProd, first published 23 September 2026, unrefereed, https://mrly.net/research/papers/erdos-125-upper-density/): "At every tau = 4^m/3^k, leb(C_3 + tau C_4) = 3^(-k) card(A_k + B_m) leb(C_3 + C_4)." Its proof is the same. Replace "NEW AS FAR AS WE CAN TELL as an identity" in §11 by this citation. The same text shows (Theorem 3.7(i)) that Leb(C_3+τC_4) ≥ 1/h(τ), where h is the limit of the increasing L² energies and ∫_1^4 h ≤ 190.
2. **Interpretation of Proposition 2** (Status, §1 item 1, remark in §3). The report says that exponential decay of μ̂_{1/q} along λp^n/(1−1/p) "says that" a positive proportion of the base-q positions is non-trivial. It is implied by this, but it is weaker:
   - *Even q.* A digit q/2 followed by R zeros gives alone a factor ≈ q^{−R}. Example: |μ̂_{1/4}| ≈ 4^{−101} for the number 2·4^{100}+1/5, with one non-trivial position.
   - *Odd q.* A run of R digits (q−1)/2 gives q^{−R²/2}. Example in base 3: 15 digits 1 followed by zeros give 3^{−114}. So a run of length ≈ √n is enough.
   - *q = 2* (allowed in the proposition): the decay is trivial, because |μ̂_{1/2}(x)| ≤ 1/(π|x|). So "no result of this kind is known for any pair" is false without q ≥ 3.
   - *q = 4:* |μ̂_{1/4}(x)·μ̂_{1/4}(2x)| = |sin 3πx|/(3π|x|). So for every x at least one of |μ̂_{1/4}(x)|, |μ̂_{1/4}(2x)| is at most (3π|x|)^{−1/2}. At x = (3/2)3^n the decay can fail for λ = 1 or for λ = 2, but not for both at the same n.
   - For almost every λ, and for λ* of Theorem C, the decay does hold (step (2) of its proof).
   
   Correct wording: "For λ = 1 and the three pairs of Theorem C no such estimate is known. It would follow if a positive proportion of the base-q digits of the numbers p(q−1)p^n/((p−1)q) were different from 0 and q−1, which is open."
3. **Bounds for digits of powers.** For the pair (3,6) Stewart's bound is no longer the best: D. G. Radcliffe (preprint aiXiv 2612.02954, December 2026, unrefereed) gets ≫ log n·log log n/log log log n non-zero digits of a^n in base b if the ratios ν_ℓ(a)/ν_ℓ(b), ℓ | b prime, are not all equal; this covers 3^n in base 6, not the bases 3, 4, 5. The statement that a positive proportion is open is right.
4. **Theorem C, scope and wording.**
   - The hypotheses hold for exactly three pairs up to order: {3,4}, {3,5}, {3,6} (d_3+d_7 = 0.987, d_4+d_5 = 0.931).
   - Add what is known: ν^λ ∈ L² for all λ outside a set of Hausdorff dimension 0 (Shmerkin–Solomyak, Trans. AMS 368 (2016), Theorem D(ii)), and singular ν^λ for a dense set of λ (NPS, Theorem 4.1). New is only that one such λ can be computed.
   - "Computable", not "concrete" or "explicit": the algorithm returns simple rational numbers as far as one can follow it. Exact simulation for (3,4) (Section 5, item 3): 3/2 for [1,2], 1/2 for [½,1], 2/3 for [⅔,4/3], in each case up to 2^{−668}.
   - *Remark on λ = 1.* With [λ_0, λ_1] = [1,2] the algorithm leaves the left end point in its first step, because a bad interval around 1.42 lies in the left half. Take [1, 21/20] instead; there it stays at 1 in all 667 steps that I could follow. The conclusion of the remark (if it never leaves, then ν^1 ∈ L²) is correct.
5. **Proposition 3.** For multiplicatively independent p, q ≥ 3 one always has 1/(p−1)+1/(q−1) ≤ 1/2+1/3 < 1; delete this hypothesis. The first consequence needs only (i), not (iii). What (iii) adds: {λ : ν^λ ∈ L²} is an F_σ set of first category, although its complement has dimension 0.
6. **Remark after Proposition 4, last sentence.** "A_k + B_m has density → 0 along every sequence with 4^m/3^k → τ_0, g(τ_0) = 0" does not follow from the identity if g(1) = 0. It is true for another reason: A_k + B_m + [0,1) has measure #(A_k+B_m) and lies in the 1-neighbourhood of 3^k(C_3 + τC_4), τ = 4^m/3^k; divide by 3^k and use that the δ-neighbourhoods of C_3+τ_0C_4 have measure → g(τ_0) = 0. Also, A_k + B_m need not lie in [0, 3^k].
7. **Theorem C, step (4).** Define U with the open intervals (inf J/sup I, sup J/inf I), before intersecting with [λ_0, λ_1]. Since I and J are half-open, λ = η/ξ always lies in the open interval. Then no doubling is needed, and the case in which an interval meets [λ_0, λ_1] in one point causes no trouble.
8. **Proposition 1, n odd.** Say that the factor j = 1 is at most 0.854 < 0.974², which pays for the fractional digit and for f_0.

## 3. Line-by-line check

**Proposition 1.** ν has no atoms and lives on [0,2], so it is determined by its image on ℝ/2ℤ; square-summable coefficients give an L² density there. |ν̂(n/2)|² = F_p(n)F_q(n). Base 3: |y_j| ∈ [1/6, 1/2) at a non-zero digit. Base 4: every integer has a unique finite expansion with digits −1, 0, 1, 2, since the only fixed point of x ↦ (x−d)/4 in ℤ is 0; ‖y_j‖ ≥ 1/12, and ≥ 1/12−1/32 for n odd, j ≥ 2. Remark: F_4(n) = 0 if and only if v_2(n) is even and ≥ 2.
**Proposition 2.** At ξ_n = p^n/(1−1/p) the factors with j ≤ n have modulus 1, the others multiply to at least c_p > 0 (p ≥ 3). |ρ̂'_T| ≥ |μ̂_{1/q}| because all factors are ≤ 1. Correct, also for S or T empty.
**Proposition 2′.** Strong separation, uniform weights, irrational ratio and (8/9)(d_3+d_4) = 1.0053 > 1 are verified; k = 9 is the smallest possible k. [Shm14, Theorem 3.2] is stated in the source as an extension of [NPS, Theorem 1.1] to more than two maps; this project has checked the extension (blind reconstruction for `cantor-convolution-explicit-pair`, Section 7a).
**Proposition 3.** (i), (ii) as quoted (the change λ ↔ 1/λ for the order of a, b is right); (iii) is the usual duality argument.
**Proposition 4.** Correct: 3^kC_3 = A_k + C_3, 4^mC_4 = B_m + C_4, and the integer translates of C_3+C_4 ⊂ [0, 5/6] are disjoint.
**Lemma C1.** At a good position i ≥ 2 the digits y_{i−1}, y_{i−2} are both 0 or both B−1. With at most g bad positions among 2, …, L+1 there are at most g+1 runs and at most g+1 unlinked digits (index m unlinked forces m+2 bad or m = L). So (2B)^{g+1} choices for each bad set. Correct.
**Theorem C, (1)–(3).** The splitting and the separation constants are right for all three pairs (k = 9, 18, 58 are minimal). *Covering:* if cξ is structured in base P and c′λξ in base Q, then ξ ∈ I_N, λξ ∈ J_{N′} and λ lies in the listed interval; otherwise one of the two factors is at most cos(π/P²)^{γL} or cos(π/Q²)^{γL′}. *Length:* |J|/inf I + (sup J/sup I)|I|/inf I ≤ (3/2)(λ_1+2)P^{−L}. *Measure:* the bracket is 9.577, 19.27, 62.3 (recomputed). So the bad sets have an explicit summable bound.
**Theorem C, (4).** The bisection uses only that U is open, that |U ∩ J_0| ≤ |J_0|/8, and the tail bound; then the relative measure stays below 1/8+1/8 < 1. Correct.

## 4. The implications with open statements

- "Power decay of a digit factor ⟹ exponential decay of μ̂_{1/q} along λp^n/(1−1/p)": proved. The consequence is open for λ = 1 (fix 2). So Shmerkin's argument cannot be completed for these pairs without a new input. This is a correct and useful observation.
- "ML-S ⟹ L² density for (3,4), λ = 1": correct. "ML-S ⟹ at least γ·9n·log 3 bad positions of (9/8)3^{9n} in base 4^9": correct, and this *is* a statement on a positive proportion, so it is open. ML-S and ML-J are correctly marked as conditional.
- **Erdős problem 125.** The problem page (last edited 20 December 2026) records that the lower density of A+B is 0. Whether the upper density is positive is open; it is a case of Glasscock–Moreira–Richter, Question 5.1. Leb(C_3+C_4) > 0 is a case of a question of Hochman (ICM 2018 survey, Problem 4.10) in the form quoted there, Section 5.1. In the notation of N190 this is λ = 2/3, not λ = 1. The report describes all this correctly.

## 5. Computations (one process, own programs in /tmp)

1. Lemma C1 by brute force with exact rationals, B ∈ {3,4,5,6}, L ≤ 7, g ≤ 4: always far below the bound; for g = 0 the only structured interval is [B^{L+1}−1, B^{L+1}).
2. Digit bounds for all n ≤ 200000; the zeros of F_4; the product formula for q = 4. The criterion was tested for p = 2, q = 3, where the density is known: both sides are 1.200000.
3. Exact simulation of the algorithm of Theorem C for (3,4) as long as only levels L ≤ 99 are needed (fix 4).
4. Independent computation of the series for n < 2^{24}: the values B_13, …, B_23, S(2^{24}) = 0.5297 and F_3F_4(2187) = 1.6406·10^{−2} agree with the log in all digits shown.
5. Decay in Proposition 2 for λ = 1 and the three pairs in both orders, 20 ≤ n ≤ 200: |μ̂_{1/q}(p^n/(1−1/p))| ≤ p^{−0.21n} (evidence only).

## 6. Literature (22 December 2026)

Six web searches and full texts: problem page 125; the web publication of fix 1; Glasscock–Moreira–Richter (arXiv:2007.05480v3, Section 5); Shmerkin–Solomyak (arXiv:1406.0204, Theorem D); the anonymous preprint 2612.02339; papers of 2026 on digits of powers (arXiv:2607.14774, 2608.23017; aiXiv 2612.02954).
- For the three pairs I found no paper that proves absolute continuity of ν^λ, or Leb(C_{1/p}+λC_{1/q}) > 0, for a specified λ; also none that computes such a λ.
- An unrefereed preprint (Zenodo 24701352, 1 December 2026; read in its abstract only) bounds the L² energy of A_k+B_m by 3^{−k}exp(Ck/log k). If correct, it proves more than the "expected" strip estimate of §6(a) for the unweighted case. It should be cited there.
- Newhouse's condition: the product of the thicknesses is 1/2, 1/3, 1/4 for the three pairs, for every λ. So it never applies.

## 7. What deserves a place on the sheets

| Item | Place | Form |
|---|---|---|
| Theorem C | N189, "Our progress", second theorem; one sentence on N190 | theorem with a short proof |
| Propositions 2, 2′ | N189, a remark after Theorem C | 4–6 lines: why Shmerkin's method does not reach λ = 1 |
| Proposition 3 | N189, one clause in the same remark | singular λ are dense, so a proof must use λ = 1 |
| Proposition 1 | no, or one line | equivalent form of the question |
| Proposition 4 | N190, "Previous results", as a **known** identity | 3 lines with the open questions behind it |
| §§6–8 | no | stays in the target folder |

The status word of N189 stays **partial**, that of N190 stays partial. A result for λ = 1 and one pair of integers would be partial as well, since the source asks about all pairs.

## 8. Accepted wording

**N189:**

```latex
\begin{theorem*}
Let $\{p,q\}$ be one of the pairs $\{3,4\}$, $\{3,5\}$, $\{3,6\}$; these are the pairs of multiplicatively
independent integers $p,q\ge3$ with $d_{1/p}+d_{1/q}>1$. For all rational numbers $0<\lambda_0<\lambda_1$ there
is an algorithm that computes a number $\lambda^*\in[\lambda_0,\lambda_1]$ such that $\nu^{\lambda^*}_{1/p,1/q}$ has a
density in $L^2(\R)$. In particular $\mathrm{Leb}(C_{1/p}+\lambda^*C_{1/q})>0$.
\end{theorem*}
For these pairs $\frac1p,\frac1q\in E$, so the first theorem does not apply. For all $\lambda$ outside a set of Hausdorff dimension $0$ the density is in $L^2$ by
\cite[Theorem~D]{ShSo}, while $\nu^\lambda$ is singular for a dense set of $\lambda$ \cite[Theorem~4.1]{NPS}; new is
only that one good $\lambda$ can be computed. The theorem says nothing about $\lambda=1$, and no non-trivial digits of
$\lambda^*$ are known.
\emph{Why this does not reach $\lambda=1$.} The proof writes $\nu^\lambda$ as a convolution in which one factor $\sigma$
consists of some of the digits of both measures and has power Fourier decay. If $|\hat\sigma(\xi)|\le C|\xi|^{-\alpha}$,
then $|\hat\mu_{1/q}(\lambda p^n/(1-\frac1p))|\le C'p^{-\alpha n}$ for all $n$, since at these frequencies the base-$p$
factors have a product bounded from below. For $\lambda=1$ no such estimate is known. It would follow if a positive
proportion of the base-$q$ digits of $\frac{p(q-1)}{(p-1)q}\,p^n$ were different from $0$ and $q-1$, which is open.
```

**N190**, under "Previous results": "For $\tau=4^m/3^k$ one has $\mathrm{Leb}(C_3+\tau C_4)=3^{-k}\,\#(A_k+B_m)\,\mathrm{Leb}(C_3+C_4)$, where $A_k$, $B_m$ are the elements of $A$, $B$ with at most $k$, $m$ digits (web publication of September 2026, Theorem 3.7(ii)); the translates $s+C_3+C_4$, $s\in\mathbb Z$, are disjoint. So $\mathrm{Leb}(C_{1/3}+\lambda C_{1/4})>0$ holds for all $\lambda=\frac23\,4^m3^{-k}$ or for none; which of the two is open (a case of a question of Hochman). It is also open whether $A+B$ has positive upper density." And one sentence: "In every rational interval one can compute a $\lambda^*$ with $\mathrm{Leb}(C_{1/3}+\lambda^*C_{1/4})>0$ (sheet N189)."

## 9. Where I am least sure

- "Open" for the decay along p^n/(1−1/p) at λ = 1: I found no result and no paper that states exactly this question. Since it is weaker than the digit statement, someone may know an argument.
- The web publication of fix 1 and the preprints of fix 3 and Section 6 are unrefereed. I checked only the identity.
- §§6–7 were read, not verified.
