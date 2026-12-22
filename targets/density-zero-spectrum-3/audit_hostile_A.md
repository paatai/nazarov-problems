Curated by Paata Ivanisvili

# Hostile audit A — target `density-zero-spectrum-3` (problem N161), constructor A

22 December 2026, 05:18–05:49 PT. Audited: `constructor_A.md`, md5 f6318f021dd425e08c7101a9f5a1877b (the frozen version of `MAIN_READY.txt`; it differs from 82080cd3… by one remark in Section 7). Of the `blind_*` files only `blind_statements_A.md` was opened before this verdict was saved. During the audit I was told in one sentence that the reconstruction contains another proof and a stronger statement; I did not open it. Own programs: `code_audit_A/` (evidence, not proof).

[NO] = F. Nazarov, A. Olevskii, arXiv:1701.09114. [KV] = P. P. Kargaev, A. L. Volberg, Indiana Univ. Math. J. 41 (1992), 1143–1164.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 1 (pulse trains), Lemma 2 (time tails) | **VALID** |
| Lemma 3 (one stage) | **VALID** |
| Lemma 4 (geometry of the copies) | **VALID** |
| **Theorem 1**: F ∈ L¹∩L^∞, F ≢ 0, real, F = 0 off a set of measure ≤ 3, D*(spec F) = 0, spectral gap at 0 | **VALID** |
| The theorem answers the question of [NO] as it is posed there | **yes** (Section 6) |
| Novelty | new as far as I can tell (Section 5) |
| Proposed sheet text | acceptable with the fixes F1–F4 |

**Overall: VALID WITH FIXES (all minor). No gap found.** The proof is complete and self-contained; it uses only Poisson summation and integration by parts.

## 2. The points of the order

1. **Exact identity in the band.** w(Ω+1) ≤ 1/A ≤ 1, so ψ̂(wx) ≥ ½ on the supports of all pieces; the pre-division is legitimate, and the term m = 0 gives ê(x)χ(x−i_k) + ψ̂(wx)D_k(x) exactly. For |x| ≤ Ω every integer i with |x−i| < 1 is one of the i_k, so E₁ = 0 there.
2. **Uniformity of (4.5) in m.** Correct for all m ≠ 0. If x is within δ/2 of a copy and θ′(x) < 1, then |m| ≥ M+1 and w|x| ≥ wΛM = M/A ≥ T; so the factor ψ̂(wx) gives T^{−r}. All other copies of the same piece are at distance ≥ |m−m₁|Λ/4. The sum over k costs nothing, because Σ_k‖ĝ_k‖₁ ≤ 2‖ê‖₁.
3. **θ′ = 1 on supp θ.** Correct. The summand (s,I) of θ_{j−1} is supported in I+[−v_{s,j−1},v_{s,j−1}], where the summand of θ_j equals 1. All supports are disjoint (Lemma 4 (ii); 3Ω_{s+1} > 3T_s/w_s). The transition widths are at least δ_{j−1}/2; I checked this also for s = j−2 and s = j−1. The numerical test shows that the enlargement is needed: with the old cut-off the error in the old transition zone does not decrease.
4. **Exponents.** With T_{j+1} = T_j⁶, r = 130: N_j ≤ 3T_j^{11/3}, 1/w_j ≤ 270·16^jT_j^{15}, and ε_j ≤ C′L(T_j^{21−11r/12}+T_j^{17−r/2}), that is, exponents −98.2 and −48. The constant T₁ enters only through L ≤ CT₁ ≤ CT_j^{1/6} (j ≥ 2). r ≥ 116 would suffice. I ran the recursion of the bounds with C = 10³, …, 10³⁰⁰ for 8 stages: all inequalities hold for a suitable T₁.
5. **Density for all windows.** Lemma 4 (iii) is correct for every position and length, also for windows that contain several groups or meet both half-lines. Exact maximization over all windows in four toy stages gives |Q″∩W| ≤ 4.2R/T + 8. In 6.6 the supremum over x is taken for fixed R, with constants that do not depend on x; the stages s < s₀ contribute a fixed finite measure c(η). Correct, except for the factor in F1.
6. **F ≢ 0.** Correct: χ(0) = 1, so the piece i = 0 of ψ̂ has the value 1 at 0. Its first copy has the value ψ̂(w₁x₀)(1+o(1)) ≥ ½−o(1) at x₀. This also holds against copies with |m| > M₁. The later stages change F̂(x₀) by at most Σ2T_{j−1}^{−34}.
7. **Lemma 1.** wλ_k ≤ 2/A < π, so the pulses of one train are disjoint. The number of nodes in [−T,T] is ≤ λT/π+1. Pulses of different trains may overlap; only the sum of the measures is used.
8. **Lemma 2 and δ₀.** 𝔪_k = (1−θ)χ(·−i_k)/ψ̂(w·) has r-th derivative ≤ Cδ₀^{−r}, because w ≤ 1, δ₀ ≤ 1 and ψ̂(w·) ≥ ½. The loss δ₀^{−r} = 2^rT_j^{r/12} is much smaller than the gain T_j^{1−r}.
9. **Finite measure.** |S| ≤ 2+Σ_j3/a_j = 3. Every F_j vanishes off S.
10. **Closure.** Q is a locally finite union of compact intervals (stage s lies in {|x| ≥ 3Ω_s}), hence closed. F̂ = 0 off Q, so spec F ⊂ Q.

## 3. Line-by-line check

| Item | Result |
|---|---|
| (1.1), Φ_{I;u,v}, constants | correct; no constant depends on j or T₁ |
| Lemma 1 (i)–(iii), Lemma 2 | correct |
| Lemma 3 (a)–(c), (e) | recomputed, correct |
| Lemma 3 (d), Steps 1–5 | correct. In (4.4) the minimum over m includes m = 0, as it must |
| Lemma 4 (i)–(iv) | correct. Distances of centres in one group: κ\|m\|+1 for m > 0, κ\|m\|−1 for m < 0 |
| 6.1, 6.2 | correct |
| (I1)–(I3) | correct. In (I2), ‖F_j‖₁ ≤ L needs K₀ ≥ 1; this is true: ‖g‖₁ ≤ ‖g′‖₁ for g ∈ C_c^∞(−1,1), so K₀ = ‖ψ^{(r)}‖₁ ≥ ‖ψ‖₁ = 1 |
| 6.4, 6.5 | correct |
| 6.6 | correct up to F1 |
| 6.7, 6.8 | correct |

## 4. Attempts to refute

- *Amit–Olevskii* (arXiv:1711.04131, Theorem 1): no example if S misses a periodic system of intervals. Here S meets every interval, since the pulses of stage j have distance ≤ 2π/Λ_j in [−T_j,T_j]. No conflict.
- *Benedicks:* Q+cℤ must have full measure for every c > 0. For integers c and T_j take m divisible by c: the centres are ≡ i_k = −Ω,…,Ω modulo c, so Q+cℤ = ℝ. No conflict.
- *Nazarov's inequality* ‖f‖² ≤ Ce^{C|S||Σ|}(…): stage 1 has |Σ| = 8N₁M₁ ≥ T₁⁴, so an error of size T₁^{−48} is allowed.
- *Long intervals.* Q has only intervals of length 4. The first-pass theorem on indicator functions is not touched: F is not an indicator function.
- *Energy.* ‖P_k‖₂² ≈ A‖g_k‖₂² equals the energy of about A copies of full size; consistent.

## 5. Novelty

Searches of 22 December 2026: all works that cite [NO] (7, OpenAlex and Semantic Scholar), [KV], arXiv:1711.04131, arXiv:2006.02561 and Kislyakov's paper of 2019; arXiv (26 queries: uniform density, spectrum, finite measure, thin or sparse spectrum, annihilating pairs, spectral gaps; works of A. Olevskii since 2011); Crossref (8 queries).
- No work on *uniform* density was found. The seven citing works treat Beurling–Malliavin majorants, annihilation, indicator functions with long spectral intervals, and Grassmannians.
- Kislyakov (2019) and Kislyakov–Perstneva (2021) place the spectrum in K ∪ ⋃(I_k ∪ −I_k) with |I_k| → ∞ (their Introduction, read). This never has uniform density zero.
- [KV], Theorem 3.1 (read): φ ∈ L¹ with |{φ ≠ 0}| < ∞ and |{φ̂ = 0}| = ∞, by sums of short intervals at the integers whose half-lengths are found by an implicit function theorem, then dilated and summed. The credit in Section 8 of `constructor_A.md` is accurate.

**Verdict: new as far as I can tell.**

## 6. Does it answer the question?

Yes. [NO], end of Section 2: "It remains an open question, however, if Q can have *uniform* density 0". Q is the spectrum of a function F ∈ L²(ℝ), F ≠ 0, that is supported on a set of finite measure; this is the setting of their Theorem ("There is a function F ∈ L²(ℝ) supported by a set S of finite measure such that …"). That F can be an indicator function is an addition ("In addition, F can be chosen as …"). So the status **solved** is right, if the sheet says clearly that the example is not an indicator function and that for indicator functions the question is open.

## 7. Required fixes (none concerns the validity)

- **F1.** 6.6, last display: a window (x−R,x+R) has length 2R, so the bound is 6η+(c(η)+64)/(2R), not 3η+…. The conclusion is the same. (Also noted in `MAIN_READY.txt`.)
- **F2.** (I2): add "K₀ ≥ 1" with the reason of Section 3 above.
- **F3 (sheet text).** Say in the first lines that F is not an indicator function and that this case is open; [NO] have F = 1_S for the centred density.
- **F4 (sheet text).** "form an arithmetic progression with step 1+T_jm" holds for m > 0; for m < 0 the step is T_j|m|−1. Write "with step at least T_j−1".

## 8. Wording that I accept

```latex
\textbf{Answer: yes.} There are a real-valued $F\in L^1(\R)\cap L^\infty(\R)$, $F\not\equiv0$, and a set $S$ of finite measure such that $F=0$ a.e.\ on
$\R\setminus S$ and the spectrum $Q$ of $F$ has uniform density zero. One can also arrange $Q\cap(-X,X)=\emptyset$ for some $X>0$. The function $F$ is
not an indicator function; for $F=1_S$ the question remains open.
```

The paragraph "Proof in brief" of Section 10 is acceptable with F4.

## 9. Numerical evidence (own code)

| File | What | Result |
|---|---|---|
| `one_stage.py` | one stage with a cut-off θ ≠ 0; 17 pieces, Λ = 4190, direct summation over all pulses, C_c^∞ functions, T = 16 to 128 | band error 8.5·10^{−2} → 2.4·10^{−3}, relative to max\|Ĝ\|; old transition zone with the enlarged cut-off 1.9·10^{−2} → 1.5·10^{−4}, with the old cut-off it stays at 6–8·10^{−2}; at distance δ/2 from the copies 4.3·10^{−3} → 2.6·10^{−7}; far copies: \|F̂\| = \|ψ̂(wx)\|·max\|Ĝ\| at most, as in (4.5) |
| `density.py` | exact maximum of \|Q″∩W\| over all windows, four toy stages | ≤ 4.2R/T+8 |
| `exponents.py` | exponents and recursion of the bounds in 6.3 | all hold |

(In a first run the values off the copies did not decrease. The reason was my quadrature for ψ̂ at large arguments; after the correction they decrease as claimed.)

## 10. Optional remarks (mine; not checked by a second reader, not needed)

1. F is continuous, as a uniform limit of functions in C_c^∞. So {F ≠ 0} is an open set of finite measure.
2. *Schwartz functions.* If the exponent r is replaced by r_j → ∞ so slowly that all constants for r_j are ≤ T_j², then ε_j ≤ T_j^{−m_j} with m_j → ∞. As |t^a∂^bP_{j,k}| ≤ C_b(T_j+1)^aA_jw_j^{−b}‖ĝ_{j,k}‖₁ and 1/w_j ≤ T_j^{16}, the sum converges in 𝒮(ℝ). So F can be a Schwartz function.
3. *Slow growth.* h*(R) = sup_x|Q∩(x−R,x+R)| can grow arbitrarily slowly also with pulse trains: at stage j encode only the unit pieces within distance T_j of the older copies with index |m| ≤ A_sT_j (their number is ≤ T_j⁴ and does not depend on the older rates), and estimate the errors in L¹ near the copies instead of with the factor 1/w. Then N_j, A_j, M_j are bounded by powers of T_j, κ_j is free, and for κ_j growing fast enough h*(R) ≤ ω(R).
