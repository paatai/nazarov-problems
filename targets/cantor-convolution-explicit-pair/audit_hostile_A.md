Curated by Paata Ivanisvili

# Hostile audit A — a computable contraction ratio outside Shmerkin's exceptional set (N189, bears on N190(a))

**Object:** `constructor_A.md`, md5 a270417ff278b80ad96c238ccfaad805 (checked), read completely, and `code_A/`. **Time:** 2026-12-21 23:33 PT to 2026-12-22 00:02 PT. No `blind_*` file was opened.
**Read:** sheets N189 and N190; [NPS] arXiv:0905.3850 (Sections 1, 3, 4, 5 and most of 2); [Shm14] arXiv:1303.3992v2 (complete); the relevant pages of the papers in Section 7.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 1, Corollary 1 (explicit Erdős–Kahane covering) | VALID |
| Lemma 2 (good parameters) | VALID |
| Lemma 3 (measure of the coverings, all k at once) | VALID; constants recomputed independently |
| Proposition 4 (bisection) | VALID |
| **Theorem A** (computable a* ∉ E, power decay for all a*^k, irrationality) | **VALID** (in (2) add "at least two maps") |
| **Corollary A** (b = 1/3, L² density for every r ≠ 0) | **VALID** |
| **Corollary B** (b = 1/M, 3 ≤ M ≤ 536) | **VALID** |
| §4.4, digits | reproduced with an independent program |
| §4.4, heuristic on θ* = 17/4 | WRONG IN DIRECTION; remove (fix 2) |
| §9 and §11, what is new | must be corrected (fix 1) |
| **Document as a whole** | **VALID WITH FIXES**; no fix touches the theorem or its proof |
| Novelty | the statement is new as far as I can tell; the method is standard in every part (Section 7) |
| Relevance | N189 does not ask for explicit pairs; this is a side remark, not progress on the question (Section 6) |

I found no fatal error.

## 2. Required fixes

1. **Credit (mandatory, also on the sheet).** §9 says that "choosing a point outside all coverings by a convergent bisection procedure" is new. It is not.
   - C. P. Schnorr, *Eine Bemerkung zum Begriff der zufälligen Folge*, Z. Wahrscheinlichkeitstheorie verw. Geb. 14 (1969/70) 27–35 (abstract): for every total recursive null set one can give a recursive sequence in its complement. In modern terms: a Schnorr null set misses a computable point (Rute, arXiv:1812.03375, Proposition 4).
   - M. A. Lerma, *Construction of a number greater than one whose powers are uniformly distributed modulo one* (manuscript, 5 February 1996), Section 3: the same bisection with an explicit tail bound, for bad sets of α. Result: for every λ > 0 a dense set of computable α > 1 with (λα^n) uniformly distributed modulo 1. He refers for the idea to Lebesgue (1917) and Kulikova (1962).
   - V. Becher, S. Figueira, *An example of a computable absolutely normal number*, Theoret. Comput. Sci. 270 (2002) 947–958 (after Sierpiński 1917), and Becher–Figueira–Picchi, *Turing's unpublished algorithm for normal numbers*, ibid. 377 (2007) 126–138: keep the half that is least covered by a finite part of the bad set.
   
   Replace the last sentence of the credit paragraph by: "New, as far as we can tell, is only the statement: the Erdős–Kahane coverings for all families θ^{k/2} together have computable measure, so this general principle applies to the exceptional set E."
2. **§4.4, second paragraph.** Delete "we do not expect this" and the sentence that witnesses t with only O(log N) bad indices appear to exist for φ = 17/4. The bound "at least ≈ log N bad indices" is what divisibility *proves*; nothing indicates that it is attained, and the evidence says the opposite.
   - A run of L good indices that starts at s needs 4^L | m_s. After g free steps there are ≈ (17/4)^g choices, so one expects L ≲ g·log(17/4)/log 4. This gives a proportion log 4/(log 4 + log(17/4)) = 0.489 of bad indices, not O(log N)/N.
   - Exact search (Section 5, item 4): for φ = 17/4, k = 2, and 2 ≤ N ≤ 31, every t ∈ [1,φ] has at least N/3 bad indices n ≤ N. The test needs only (N+1)/1000.
   
   So the natural guess is 17/4 ∉ U. In the uniform model the expected number of further bad intervals that ever meet the J_i is below 10^{−100}. Hence one should expect **θ* = 17/4 and a* = 2/√17**. Replacement text: "We do not know whether θ* = 17/4. A probabilistic model suggests that it is; this would mean power Fourier decay of μ_{4/17}, which we cannot prove."
3. **Say on the sheet what the algorithm returns.** All 150 computed steps keep the left half, so θ* ∈ [17/4, 17/4 + 2^{−151}]. This comes only from the rule "left half on ties": with a tie rule that aims at 9/2, √21, π+1.3 or 37/8+10^{−9} my program returns that number to all computed digits (Section 5, item 3). The word "explicit" must not suggest known non-trivial digits; write "computable".
4. **§8, N190(a).** For 3 ≤ M ≤ 7 the measure statement is trivial: the thickness of C_{a*} is 1/(√θ*−2) ∈ [5.57, 16.25] and that of C_{1/M} is 1/(M−2), so C_{a*}+rC_{1/M} contains an interval by Newhouse's lemma, whatever θ* is. (With the computed digits of θ* this holds up to M = 18.) Outside the thickness range for every θ* ∈ [17/4, 19/4] are exactly 19 ≤ M ≤ 536; only these pairs are of interest for N190(a).
5. **Theorem A(2):** "homogeneous self-similar measure with at least two maps" (for one map the measure is a point mass).
6. **Rational endpoints.** §1: "whenever φ_0 is rational" → "whenever φ_0 and φ_1 are rational" (A depends on φ_1). §4.1: "for k = 1, 2 the endpoints are rational" → "for k = 2" (for k = 1 they lie in ℚ(√17, √19)). Harmless, since step 2 approximates them anyway.
7. **§4.4, examples of limits.** (5+√17)/2 is not a limit of any forced sequence of the families k ≤ 5, and 2+√6 occurs only for k = 4, which the reported run does not contain. Write "(5+√13)/2 = 4.302…, 2+√7 = 4.645…".

## 3. Line-by-line check

**Lemma 1.** With X = tφ^n ≥ 1: for X < 3/2, m_{n+1}/m_n ≤ φX+½ < A; for X ≥ 3/2, (φX+½)/(X−½) decreases and equals 1.5φ+½ at 3/2. The identity for Δ_n is correct; it follows from φ − m_{n+1}/m_n = (m_nε_{n+1} − m_{n+1}ε_n)/(m_n·tφ^n). Off T all three |ε| are < ε_0 strictly, so |Δ_n| < ½ strictly and m_{n+2} is unique; ties of the nearest integer do no harm because any choice satisfies the same bounds. |T| ≤ 3β_N, and an interval of length K contains at most K+1 integers. φ ∈ F_N by the last display, with t ≥ 1.
**Corollary 1.** β_N = 0 for N ≤ 999, β_1000 = 1. For N ≥ 1000: 3β_N < 0.003(N+1) ≤ 0.003003N. (en/J)^J increases for J ≤ n, and 0.003003N ≤ N−1. The constant 0.0204448549 is right.
**Lemma 2.** (a) The count is applied to N−1 and compared with δ = 1/1000 > 1/ℓ; the liminf in Shmerkin's definition is then > 1/ℓ. (b) t = 1. (c) Correct, for all ξ with (1−1/φ)|ξ| ≥ φ^{N_0+1}.
**Lemma 3.** (a) K_k+1 = 1.5φ_1²+3.25φ_1+2.75; the case k ≥ 61 is fine. (b) The derivative of θ^{k/2} on I is at least 0.2294. (c) 2.6957·10^{−9} confirmed; the sum runs over all k ≥ 1 and all N ≥ 40, which is enough because N_0(k) ≥ 40. (d) Every pair (k,N) that is missing in U_L has N ≥ L+1, for each k, also when N_0(k) > L. This is the point where all k are handled at once, and it is correct.
**Proposition 4.** min ≤ average gives v_{i+1} ≤ v_i + 2^{−i−4}, so v_i < ¼. U is open (doubled intervals), so θ* ∈ U would force v_i = 1 for large i. All decisions of the algorithm (nearest integers, comparison with K/2, choice of L_i) are decidable, and the overestimate n_i·2^{2−p} is right.
**Theorem A.** (1) (a*^k)^{−1} = θ*^{k/2} for every k ∈ ℕ, which is exactly what a* ∉ E requires. (3) If log a*/log(1/M) = s/t, then θ*^{t/2} = M^s ∈ ℤ, against Lemma 2(b) with k = t.
**Corollary A.** The splitting identity is right ((1−a) = (1−a²)/(1+a)). [NPS, Theorem 1.1] is applied to (a*², b) and λ = r(1+a)/a. In the energy step take the decay exponent t < ½. d_{a*²} ≥ 0.444854, hence b > 0.286910 suffices; d_{1/3} = 0.6309 > 0.5552.
**Corollary B.** d_{a*} ≥ 0.889708 gives M < 536.29. For M = 536 the margin d_{a*}+d_{1/M}−1 is 9.5·10^{−6} in the worst case θ* = 19/4; for M = 537 it is negative there.

## 4. Quoted theorems against the sources

- **[NPS, Theorem 1.1]:** "Let 0 < a, b < 1. If log b/log a is irrational, then D(ν^λ_{a,b}) = min(d_a+d_b, 1) for all λ ≠ 0." The proof is written for 0 < a < b < ½. This is our case: a*² ≤ 0.2353 < 0.2870 ≤ b. (The last lines of the proof omit the minimum with 1; harmless.)
- **[Shm14, Lemma 2.1(1)]:** ν ∈ 𝒟 and dim_2 μ = 1 imply an L² density of ν∗μ, "and even with fractional derivatives in L²". Used correctly.
- **[Shm14, Propositions 2.2, 2.3]:** the sets G_ℓ and the exceptional set are quoted exactly (min over t ∈ [1,θ], n ∈ {0,…,N−1}, "> 1/ℓ").
- **[Shm14, Theorem 1.3]:** hypotheses λ_1 ∉ E, log λ_2/log λ_1 ∉ ℚ, 𝓕_i ∈ HOM_{λ_i} with strong separation, s(𝓕_1)+s(𝓕_2) > 1, uniform measures; conclusion for all r ≠ 0. The statement does not say what E is; its proof (Section 3.2) defines E = {λ : λ^k ∈ Ẽ for some k ∈ ℕ}. The text there reads "suppose λ_1 ∈ E", an obvious misprint for ∉. The constructor uses the right set.

## 5. Computations (one process; programs in /tmp, not in the repository)

1. `code_A/check_constants.py`: all 129 certificates pass. Independent 60-digit computation for k ≤ 200: min c_k/k = 0.6945 (k = 1), max log(Q_k/4e^{3.84k}) = −0.035 (k = 1), total 2.69570·10^{−9}, 8.72·4/(1−e^{−0.69}) = 69.981.
2. Lemma 1(a) in exact rational arithmetic on 28000 random cases (random φ_0, φ_1, φ, t): identity, ratio bound, |Δ_n| ≤ K·max|ε|, location of φ. No violation.
3. Own implementation of the bisection (different data structure, 1600-bit numbers), truncation level 200: 3885 intervals and 91 steps, all left; the constructor's program gives the same numbers for this level. The counts of surviving sequences (0, 5, 80 for k = 1, 2, 3) explain the 14000 intervals of the log: 5·240 + 80·160. Other tie rules: see fix 3. For all families with N_0(k) ≤ 999 (k ≤ 5) the forced limit closest to 17/4 is at distance 4.8·10^{−5}; so even all 489 steps with L_i ≤ 999 go left (single check).
4. φ = 17/4, ε_0 = 1/(2K), K = 51.03: exhaustive search over all t ∈ [1,φ] with at most B bad indices n ≤ N (intervals of t slightly enlarged, so the values are upper bounds). For B = 0, …, 11 this forces N ≤ 1, 3, 6, 8, 11, 13, 18, 19, 21, 27, 28, 31.
5. Sanity check of the conclusion at a = 2/√17 (evidence only): ∫_R^{2R}|μ̂_a μ̂_{1/3}|² decays roughly like R^{−0.46} for 2^6 ≤ R ≤ 2^20 (heuristic exponent 1−d_a−d_{1/3} = −0.59).

## 6. Is this of interest for the question on the sheet?

- **N189 does not ask for explicit pairs.** The source asks whether μ_a∗μ_b is absolutely continuous for *all* pairs with d_a+d_b > 1 and log b/log a ∉ ℚ. Shmerkin's theorem answers "yes" for all pairs with a ∉ E or b ∉ E. The new theorem adds no pair to this set; it proves for one computable a* that it belongs to the complement of E. The open part, E×E, for example (¼, ⅓), is untouched.
- **The clause it does address** stands in "What remains open": "every explicitly given pair, since no explicit point of (0,1)∖E is known". It goes back to [Shm14, after Proposition 2.3]. Shmerkin repeats it in Ann. of Math. 189 (2019) 319–391, Section 9: "we do not know how to find even one explicit parameter which is not exceptional". So a remark on the sheet is justified.
- **It is not trivial for a silly reason:** a zero-dimensional set could contain all computable numbers. But it is a routine consequence of known facts: the Erdős–Kahane coverings show that E is a Schnorr null set, and such sets miss computable points.
- **"Computable" is weak.** Nobody can name a* beyond the digits of 2/√17, and it is not known whether a* = 2/√17. I accept "computable pair", not "explicit pair" and not "solved".

## 7. Novelty

Searches (21–22 December 2026): arXiv listings (Erdős–Kahane; Fourier decay and self-similar; Bernoulli convolutions and explicit/computable; effective and self-similar measures; Cantor measures and convolution; Rajchman and explicit), thirteen web searches, full texts of the papers below. An open citation index lists 67 citing works of [Shm14]; I screened the titles of the 55 that could be resolved, and none suggests a computable or explicit parameter outside E. (Two other citation databases gave no usable answer today.)
- **Explicit parameters with power decay** known so far are algebraic and belong to absolutely continuous measures: Garsia numbers (Dai–Feng–Wang 2007) and Streck (2026). Solomyak, arXiv:2508.14698 (August 2025): "few specific λ are known, all algebraic, for which ν_λ has power Fourier decay". Similarly the survey arXiv:2311.00585, Section 2.1.
- **Varjú (2019), Breuillard–Varjú, Hare et al., Kittle, Kittle–Kogler (arXiv:2409.18936, 2611.17277):** explicit algebraic parameters in (½,1), by entropy and Mahler measure. They say nothing on power decay for ratios below ½, nor on E.
- **Jin–Sahlsten (arXiv:2611.12607), Algom–Rodriguez Hertz–Wang (arXiv:2609.36035):** no homogeneous linear pair. A preprint of 9 December 2026 (Zenodo 25025288) on power decay for "smooth p-Cantor measures" concerns nonlinear Cantor sets.
- **Method:** see fix 1. Lerma (1996) is the closest prior work: same subject (powers of a real number modulo 1), same bisection; he fixes the multiplier λ, whereas here uniformity in t ∈ [1,φ] is needed.

**Verdict:** the statement (a computable point of (0,1)∖E; computable pairs (a*, 1/M)) is NEW AS FAR AS I CAN TELL; the proof is a combination of standard arguments.

## 8. Accepted wording

Head line: "verified (passed hostile audit and blind reconstruction) --- partial (a remark on computable parameters; the question itself is not touched)".

```latex
\begin{quote}\textbf{Theorem.} There is an algorithm that computes nested rational intervals
$J_m\subset[\frac{17}4,\frac{19}4]$, $|J_m|=2^{-m-1}$, whose common point $\theta^*$ satisfies
$\theta^{*k/2}\in\bigcup_\ell G_\ell$ for every integer $k\ge1$, with the sets $G_\ell$ of
\cite[Prop.~2.2]{Shm14}. Let $a^*=\theta^{*-1/2}\in(0.458,0.486)$. Then $a^*\notin E$; for every
$k\ge1$ the measure $\mu_{a^{*k}}$ has power Fourier decay; and $\log a^*/\log M\notin\mathbb Q$ for
every integer $M\ge2$. Consequently, if $0<b<\frac12$, $\log b/\log a^*\notin\mathbb Q$ and
$d_{a^*}+d_b>1$, then $\mu_{a^*}*(\mu_b\circ S_r^{-1})$ is absolutely continuous with a density in
$L^2(\mathbb R)$ for every $r\neq0$. This applies to $b=1/M$, $3\le M\le536$.\end{quote}
\emph{What it says and what it does not say.} Absolute continuity for all pairs with $a\notin E$ is
Shmerkin's theorem; new is only that one computable number is proved to lie outside $E$. No closed
formula for $a^*$ is known. The first $150$ steps of the algorithm give
$\theta^*\in[\frac{17}4,\frac{17}4+2^{-151}]$, and it is not known whether $\theta^*=\frac{17}4$, that
is, $a^*=2/\sqrt{17}$.
\emph{Credit.} The covering is the Erd\H{o}s--Kahane argument \cite{PSS00}. That a null set with
effective coverings of computable measure misses a computable point is a theorem of Schnorr (1969); the
bisection was used for powers of real numbers modulo one by Lerma (1996) and for normal numbers by
Turing and by Becher and Figueira (2002). The absolute continuity is \cite[Theorem~1.3]{Shm14}; for
$b=\frac13$ it follows already from \cite[Theorem~1.1]{NPS} and \cite[Lemma~2.1]{Shm14}.
\emph{What remains open.} All pairs in $E\times E$, in particular all pairs of reciprocals of Pisot
numbers such as $(\frac14,\frac13)$; and every pair in closed form, for example every pair of algebraic
numbers, since no such number is known to lie outside $E$.
```

For N190, "What remains open", one sentence: "The pairs (a*, 1/M), 19 ≤ M ≤ 536, of N189 are pairs of computable numbers between d_a+d_b > 1 and the thickness condition with Leb(C_a+λC_b) > 0 for every λ ≠ 0; no such pair in closed form is known." The status of N190 does not change.

## 9. Optional strengthening (mine; nobody else has checked it)

**Claim.** One can compute θ° ∈ [17/4, 19/4] that is *transcendental* and has all properties of Theorem A. Then log b/log a° ∉ ℚ for every algebraic b ∈ (0,1), where a° = θ°^{−1/2}. So Corollary B holds for the pair (a°, b) with every algebraic b ∈ [1/536, ½), and θ° ≠ 17/4.

*Proof.* Let ζ_1, ζ_2, … be a computable enumeration of the real algebraic numbers in I (integer polynomial and isolating interval), W_j = (ζ_j − 2^{−j−6}, ζ_j + 2^{−j−6}), V = ∪W_j. Then Leb(V) ≤ 2^{−5} and Leb(V ∖ ∪_{j≤n}W_j) ≤ 2^{−n−5}. Run §4.1 with U ∪ V instead of U and with the finite sets U_{L_i} ∪ ∪_{j≤n_i}W_j, where L_i and n_i are chosen such that τ̄(L_i) + 2^{−n_i−5} ≤ 2^{−i−6}|J_i|. Proposition 4 works with v_0 ≤ 2(2.7·10^{−9} + 2^{−5}) < 0.063, so v_i < 0.063 + 1/8 < ¼. Hence θ° ∉ U ∪ V, and θ° is not algebraic. If b is algebraic and log b/log a° = p/q with p, q ≥ 1, then a°^p = b^q, so a° and θ° are algebraic, a contradiction. □

This version would remove fixes 2 and 3, because the question whether θ* = 17/4 disappears. It is not needed for the verdict.

## 10. Where I am least sure

- Novelty in the computability literature, where such effectivizations are often made without the word "Fourier"; the list of citing works was screened by title only.
- I rely on [NPS, Theorem 1.1] as a refereed theorem; I read its proof but did not reprove it.
- The statements on θ* = 17/4 in fix 2 are heuristics, supported by a small exact search; they prove nothing in either direction.
