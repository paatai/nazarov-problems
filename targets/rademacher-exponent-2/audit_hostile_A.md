Curated by Paata Ivanisvili

# Hostile audit A — target `rademacher-exponent-2` (problem N080)

Audited file: `constructor_A.md`, md5 b81f2aac68deb6edf0e0061ea90be83b (checked). Monday 21 December 2026, Pacific time.
Also read: `constructor_A2.md` (addendum of 22:00 PT: status of the sources and one heuristic remark; correct, no effect on the claims), `blind_statements_A.md`, the sheet, `paper/rademacher-exponent/main.tex`, block N080 of `catalog/recheck/sweep2_C1.md`. Sources opened: Nazarov–Nishry–Sodin, arXiv:1301.0529 (TeX and PDF, all appendices) and the journal version, Algebra i Analiz 25 (2013), no. 3, pp. 150, 169–173; Nazarov 1993 (Russian original, Chapter 3); Nazarov's 1995 preprint on lacunary series; Rudelson–Vershynin 2013. No `blind_reconstruction_*` or `code_blind_*` file was opened.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| (1) Theorem 1: ‖f‖² ≤ exp(C log²(2/ν)·max{1, log log(2/ν)})∫_E\|f−b\|² | **VALID.** Every step re-derived; no gap. |
| (2) Corollary 2: κ\* = 2 | **VALID.** |
| (3) Corollary 3: ∫\|log\|f\|\|^p ≤ (Cp)^{2p}log^p(e+p) | **VALID.** |
| Proposed sheet text (§13 of the file) | **VALID WITH FIXES** (two wording fixes, §2) |
| Novelty | κ\* = 2 is **NEW AS FAR AS WE CAN TELL**; in print the exponent is still 6 (latest use found: a preprint of 18 December 2026) |
| Does it answer the sheet? | **Yes, completely** ("Determine κ\*"). |
| Is the exponent 2 attained (no log log)? | Not decided by the audited file, which says so. **I found a short proof that it is attained** (§8, Theorem S). That proof is mine and is *not audited*. |

## 2. Required fixes (wording only; no fix in the mathematics)

- **F1** (sheet text, "Proof in brief"). "at cost exp(O(log(2/μ(E)) log log(2/μ(E))))" and "There are O(log(2/μ(E))) such steps" describe Case C only. In Case S the measure grows by the factor 2^{j/2} and the cost is exp(O(L(j+log L))), where j can be as large as 2log₂(1/μ(E)). Say: *the cost is exp(O(L log L)) per unit by which log μ(E) grows*. Text in §9.
- **F2** (same place). "measure at least μ(E)e^{−n/8}/2": Lemma 4 gives ½μ(E)e^{−h(2η)(n+1)}, and h(2η) ≤ 1/8 gives only e^{−(n+1)/8}. Write "½μ(E)e^{−cn} with a small absolute c".
- **F3** (optional, §10 of the file). "sharp … by the example in the source": the source does not state the lower bound (cp)^{2p}; it follows from its example by a one-line computation (confirmed, §6).
- **F4** (only if §8 passes its own audit). Remove "Still open: the inequality with exponent exactly 2" and the log log factors.

## 3. Line-by-line check of the proof

| Step | Checked | Result |
|---|---|---|
| (HW) | RV 2013, Theorem 1.1: real matrix, independent mean-zero components, two-sided tail with min(t²/(K⁴‖A‖²_HS), t/(K²‖A‖)) | quoted correctly |
| (T) | Nazarov 1993, Ch. 3, Lemma 3.3 (p. 44): order n, exponent n−½ in the L² norm, any interval, any e ⊂ I of positive measure | quoted correctly (2q−1 for the squares, q = number of terms); also re-derived from the sup version |
| Definition, (LA) | NNS Definition 2.2, Lemma 2.2, Appendices A, B re-proved line by line (list below) | correct for every n, τ, M > 1 with 1/(Mτ) ∈ ℕ, including N = 1; no hidden relation with μ(E) |
| Lemma 1 | complex matrix M = UU\*, passage to Re M, truncation, δ → 0, K_1 = max(K²,K⁴) | correct |
| Lemma 2 | strict inequality on the half-open spectral interval; ν/4 < (3/2)e^{−c_0d}; cross term ∫_E g b̄ = 0 | correct; dim V ≤ d(ν) |
| Lemma 3 | kernel exists because \|J\| > dim V_{E',b}; constant c = Σa_k; ∫_{E−kt}\|f_{kt}−b\|² = ∫_E\|f−b\|² uses b_t = b | correct |
| Lemma 4 | Σ_kΔ_{kt} ≤ nηx, Chebyshev, number of patterns ≤ e^{h(2η)(n+1)} | correct |
| Constants | order c_0 → η → B → j_0, γ_0; no circularity | correct (tested for c_0 from 1 to 10^{−4}) |
| Lemma 5 | log(6/ϱ) = L+h(2η)(n+1); \|J\| ≥ d(ϱ)+1 with margin ≥ 6; 2(n+1)/ϱ ≤ e^{3n} | correct |
| Lemma 6 | (G+s)∩J ⊂ ((G∩J)∪(G∩[a−s,a)))+s, [a−s,a) ⊂ J_{i−1} because s ≤ 1/N; count of dense J_{i−1} | correct; equality occurs, so it cannot be improved |
| Lemma 7 | n frequencies plus the frequency 0, exponent 2(n+1)−1; two uses of \|g−p_i\| ≤ M^nΦ | correct |
| Case 0 | ∫_Ω m(E_ω)(1−m(E_ω)) = ∫Δ_t dt; P(Ω') ≥ 7x/8; Parseval for a.e. ω; (19/20)²·7/8 > ½ | correct; only here is ‖b‖_∞ < ‖f‖/20 used |
| Choice of N, M | M_n ≤ M < 2M_n or N = 1, 2n ≤ M < M_n; s_0 ≤ 1/N | correct |
| Case C | losses 2·ηx/8 and (s_0N/γ_0)x = nx/(Mγ_0) ≤ ηx/4 | gain ≥ ηx/2, correct |
| Case S | weights w_j sum to 1; m(J) ≥ 2^jm(E_ω∩J); 51(1−2^{−1/4})/8 = 1.014 > 1 | gain factor ≥ 2^{j/2}, correct |
| Iteration | L_i taken at the current set; g_i ≥ log(1+η/2), resp. ≥ (j/2)log 2; Σg_iL_ilog L_i ≤ L_0²log L_0; termination because x_i ≤ 1 | correct |
| L_0 → log(2/μ(E)) | 1+log 6/log 2 = 3.585 ≤ 3.6; 1.281+log y ≤ 2.3max{1,log y} | correct |

*(LA) in detail.* Lemma A.1: Σ_{y/2<k<y}k ≤ y² holds. Lemma A.2: bad t give two of the n+1 integers in one arc, k ≥ 1 because the gaps exceed 2δ/τ, m(G) ≤ 1/(4τ). Claim A.4: at most n arcs, each of length ≤ Δ. End of Lemma 2.1: a good t_0 exists because 8δn² < 1; every progression has at most one point in S̃; |q_{t_0}| ≥ δ^nΘ on ∪I_j. Appendix B: Lemma B.1, the partition E_k, |m−λ_j| ≤ (3/τ)θ_τ(m−λ_j), the maximal function. All correct. The relation Σa_kf_{kt} may be supported on a pattern J(t) that depends on t in an arbitrary way: the definition of the class asks for coefficients for each t separately, and for t-integration the source passes to piecewise constant coefficients (a relation at t_0 persists near t_0 because the inequality is strict). Vanishing a_0 or a_n is harmless (perturb, or multiply q_t by a power of z, which does not change |q_t| on the circle).

*Measurability.* E_1, {q : J(q) = J}, W_γ, Q_j, Ẽ are measurable. No selection in t or ω is used.

## 4. The attack points of the task

**4.1 Source.** The class of sets is the same: Theorem 1.1 of the source is for all E ⊂ Q = Ω×𝕋 of positive measure, and E_N = X_N×T_N is such a set. The example proves κ\* ≥ 2 for exactly the κ\* of the sheet. Two slips of the source, both present also in the journal version (p. 169): T_N is printed as [−e^{CN}, e^{CN}], and the sign at frequency 2n is written ξ_n. The constructor's version corrects both; I recomputed it: μ(E_N) = 2^{−2N}e^{−N}, log(2/μ(E_N)) ≤ 4N for N ≥ 1, ‖f_N‖² = 2^{−4N}C(4N,2N) ≥ 1/(4N+1), energy on E_N ≤ (2πe^{−N})^{4N}. If the inequality holds with some κ, it holds with every larger one (log(2/μ) ≥ log 2), so "infimum" is unambiguous. Theorem 2.1 (random constants) is the version covered by Theorem 1. The quoted remark on the power 6 is verbatim.

**4.2 The iteration.** *Loss per step:* (C_W/γ)^{2n+1}·M^{2n}·(C_2n)^{4n}·e^{3n}, that is e^{O(n log n)} when γ is absolute and e^{O(n(j+log n))} in Case S. *Gain:* log(1+η/2), resp. (j/2)log 2; so loss/gain ≤ CL log L in all cases, and the gains add up to at most log(1/μ(E)). *Role of log log:* only M ≍ n and (C_2n)^{4n} in (LA); see §8. *ν is never divided:* the measure only grows; the exponentially small measure ϱ = (x/2)e^{−h(2η)(n+1)} of the pattern set enters only through dim V ≤ c_0^{−1}log(6/ϱ)+1 and through the factor 1/ϱ. The decisive inequality is c_0^{−1}h(2η) ≤ 1/8: the entropy of the choice of the pattern costs less dimension than the pattern supplies. It holds because η is chosen after c_0. *Random constants:* they enter only as one extra dimension and one extra frequency 0, and in Case 0. *Conditioning on signs* is not used. *Turán lemma on random sets:* applied for each fixed ω to the measurable section J∩E_ω.

**4.3 The step that could have failed.** In the earlier scheme all n+1 points of a progression had to lie in E. I tried to break the new step with sets with small Δ_s(E) for all s but no full progressions (periodic holes, Cantor sets with independent phases, sections of very different densities): Lemma 4 holds with room, and the ratio in Lemma 6 reaches 1 but never exceeds it.

**4.4 Degenerate cases.** I(E) = 0; x close to 1; N = 1; E with sections of density 0 or 1; b ≠ 0 with |b| close to ‖f‖/20; infinite series; probability spaces carrying more randomness than the ξ_k: all covered by the text.

## 5. Numerics (evidence only)

One process, `nice -n 10`; code and logs in `code_audit_A/`.

- `check_constants.py`: whole chain of constants for 7 values of c_0 and 256 values of x down to e^{−10^6}: 0 violations.
- `check_combinatorial_lemmas.py`: Lemma 6 on 57 735 exact random or structured sets, 0 violations, largest ratio 1.0000; Lemma 4 on 1 459 admissible cases, 0 violations; subset count for N < 400.
- `check_main_inequality.py`: direct search for bad pairs (E, f) with 8 signs (7 for 4^j), all sign patterns, arbitrary unions of (pattern, cell), ν = 2^{−2},…,2^{−10}, least eigenvalue with 60 digits. Values of log(‖f‖²/∫_E|f|²)/log²(2/ν):

| spectrum | 2^{−2} | 2^{−4} | 2^{−6} | 2^{−8} | 2^{−10} |
|---|---|---|---|---|---|
| progression 0,…,7 | 0.92 | 0.92 | 0.89 | 0.87 | 0.85 |
| lacunary 4^j | 0.85 | 0.67 | 0.64 | 0.56 | 0.56 |
| lacunary 2^j | 0.85 | 0.78 | 0.69 | 0.68 | 0.66 |
| squares | 0.87 | 0.71 | 0.66 | 0.65 | 0.63 |
| two distant progressions | 0.92 | 0.92 | 0.88 | 0.78 | 0.69 |
| Sidon set | 0.85 | 0.71 | 0.66 | 0.65 | 0.64 |

  The starts include functions with one or two large coefficients and binomial coefficients; the sets found are sublevel sets {|f| small} concentrated on few sign patterns. No growth is seen; the values decrease. (For ν = 2^{−4}, 2^{−6}, 2^{−8} the log ratios of the first row are 11.09, 21.01, 33.87, in agreement with the earlier paper, which has 11.10, 21.01, 33.87.) A finite model cannot refute the theorem as the number of signs grows; the proof covers that.
- `check_random_constants.py`: the same search with random constants |b| ≤ ‖f‖/20 (b chosen for each sign pattern), 6–7 signs, ν = 2^{−2},…,2^{−8}: largest value of the same quotient 1.04 (at ν = 2^{−3}), decreasing to 0.87 at ν = 2^{−8}.
- `check_dimension.py`: 318 sets; dim W_E ≤ 0.84·log(6/μ(E)), in line with Lemma 2.
- `check_corollary3.py`: §6. `check_spectrum_lemma.py`, `check_local_approx.py`: §8.

## 6. Corollaries 2 and 3

*Corollary 3.* Recomputed: y ≥ cu in both cases λ < 1 and λ ≥ 1; monotonicity of log(e+λ)/√λ; λ/log(e+λ) ≥ (λ/λ_p)^{1/2}R²; substitution λ = λ_pv⁴; Γ(4p+1) ≤ (4p)^{4p} for p ≥ ¼; cR ≥ 4p from the choice of A_1; (log u)^p ≤ (p/2e)^pu². The bound is for all real p ≥ 1, with C independent of p. Numerically, for C = 1, 3, 30, 10³, 10⁶ and p from 1 to 300 there is no violation. f = 0 has measure zero by the tail bound, so log|f| is finite a.e.
*Sharpness.* With N = ⌈p⌉ and the normalized f_N one gets ∫|log|f||^p ≥ 2^{−2N}e^{−N}(2N(N−log 2π)−½log(4N+1))^p, which is ≥ (cp)^{2p} for large p (numerically (∫)^{1/2p}/p ≥ 0.33 for p = 5 and 0.42 for p = 200).

## 7. Match, literature, novelty

*Match.* The sheet asks: "Determine κ\*; at least, prove the inequality with some exponent κ < 6." κ\* is defined as an infimum. Theorem 1 gives every κ > 2, the example excludes every κ < 2. Fully answered. The source asks no further explicit question; what it leaves open implicitly is (i) whether the exponent 2 itself is admissible (see §8), (ii) what happens "if one is ready to discard an event of small probability". Nothing is claimed on (ii); note that the extremal example lives on an event of probability 2^{−2N−1}, so it says nothing about (ii).

*Is an exponent below 6 in print?* I found none.
- Citing works (27 in one index, 7 in another, all titles read; full texts of 14 of them searched for the exponent). Those that need a rate quote (Cp)^{6p} or log⁶: Nazarov–Nishry–Sodin arXiv:1507.02340 (Lemma 1), Do–Nguyen–Vu arXiv:1507.04994, Do arXiv:1905.02101, Li–Wang–Yao–Ye arXiv:2012.07453, a 2026 preprint arXiv:2610.11324 (Theorem 3.4), and Angst–Mansanarez–Pham–Poly arXiv:2612.30202 of 18 December 2026 (Theorem A.1, Corollary A.2: again log⁶ and (Cp)^{6p}).
- Nishry's thesis, arXiv:1310.7542, Section 5: "(probably) not the best possible".
- Nazarov's 1995 preprint (reference [12] of the source; read in full in an archived copy) proves for Hadamard lacunary series the bound with log^{10} and says: "The power 10 isn't, of course, the best possible one, but it cannot be replaced by any number less than 2 even for arcs E." It uses full progressions; no relation supported on part of a progression appears there or in the 1993 paper. This is worth a line on the sheet as an older form of the same question.
- arXiv and web searches (Rademacher Fourier series; log-integrability; random Fourier series and small balls; effective Zygmund theorem for lacunary series; Turán–Nazarov inequality with random signs): nothing relevant.

*Not trivial:* the exponents 6, 4, 3 needed all n+1 shifts; the new point is the relation supported on a pattern together with the count of patterns.

*Consequences for the project's earlier text (sheet, "Our progress", and the earlier paper), to be updated together with the answer.* Theorem 1 contains the inequality with exponent exactly 3, because y²max{1,log y} ≤ 1.5y³ for y ≥ log 2. Proposition 8 gives the doubling lemma asked for in the earlier paper (label prob:DL), D(ν) ≤ exp(A_0log²(2/ν))·D(min{(1+η/2)ν, 9/10}): in Case S one has j ≤ 2log₂(1/x), so every step costs at most e^{O(L²)}, and D is non-increasing with D ≥ 1. The heuristic there that steps at a single scale cannot give a power below 3 is refuted. If Theorem S of §8 is confirmed, it also answers the questions of that paper on the exponent exactly 2, on twisted product sets with the power 2, and (by its Proposition prop:worstequiv) on the worst-rotation Turán lemma in the power-2 form; the bilinear forms stay open.

## 8. Strengthening found during the audit: the exponent 2 is attained (my own addition, NOT audited)

> **Theorem S.** There is an absolute constant C such that for f ∈ L²_RF, random constants b with ‖b‖_∞ < ‖f‖/20 and measurable E ⊂ Q with μ(E) > 0: ‖f‖² ≤ exp(C log²(2/μ(E)))∫_E|f−b|²dμ.
> Hence κ\* = 2 is a minimum. For ‖f‖ = 1 and ‖b‖_∞ < 1/20: μ{|f−b| < e^{−λ}} ≤ 2e^{−c√λ} (λ ≥ 0) and ∫_Q|log|f−b||^pdμ ≤ (Cp)^{2p} (p ≥ 1). By the example (b = 0), all three are sharp up to the values of the constants.

*Idea.* The factor log log comes only from the losses M^{2n} and (C_2n)^{4n} in (LA). Both can be replaced by e^{O(n)} if 2n+1 frequencies are allowed instead of n. The rest of the constructor's proof is unchanged.

*Notation.* θ(d) = min{1, τ|d|}; for finite Y ⊂ ℤ, Θ_Y(m) = Π_{y∈Y}θ(m−y). ℓ(u) = log⁺(1/(2|sin πu|)), C_0 = 4∫_0^1ℓ(u)du = 1.292…. W_t(d) = log⁺(θ(d)/(2|sin πtd|)) ∈ [0,∞].

**Lemma S1.** For τ > 0 and d ∈ ℤ∖{0} the mean of W_t(d) over t ∈ (τ/2, τ) is at most C_0.
*Proof.* If τ|d| ≤ ½, then t|d| ≤ ½ and 2|sin πtd| ≥ 4t|d| ≥ 2τ|d| ≥ θ(d), so W_t(d) = 0. If τ|d| > ½, then W_t(d) ≤ ℓ(td), u = td runs over an interval of length s = τ|d|/2 > ¼, and by periodicity the mean of ℓ over it is at most (⌈s⌉/s)∫_0^1ℓ ≤ 4∫_0^1ℓ. ∎

**Lemma S2.** Let n ∈ ℕ, N = 2n+2, Z ⊂ ℤ, |Z| = N. For t ∈ (τ/2, τ) let q_t(z) = Σ_{k=0}^na_k(t)z^k with measurable a_k and Σ_k|a_k(t)|² = 1, and put ρ²(m) = τ^{−1}∫_{τ/2}^τ|q_t(e(tm))|²dt. Then
  1 ≤ 4K Σ_{z∈Z} ρ²(z)/Θ_{Z∖{z}}(z)², K = 4^n(n+1)e^{8C_0(2n+1)}.
*Proof.* Let S_t(z) = Σ_{z'∈Z∖{z}}W_t(z−z'). By Lemma S1 its mean in t is ≤ C_0(N−1). Call z bad for t if S_t(z) > 4C_0(N−1). The mean number of bad points is ≤ N/4, so for all t in a set T_Z ⊂ (τ/2, τ) of measure ≥ τ/4 at most N/2 points are bad, and there is a set Y_t ⊂ Z of n+1 points that are not bad. For z ∈ Y_t, since θ ≤ 1 and W_t ≥ 0,
  Π_{z'∈Y_t∖{z}}|e(tz)−e(tz')| = Π_{z'∈Y_t∖{z}}2|sin πt(z−z')| ≥ Π_{z'∈Y_t∖{z}}θ(z−z')e^{−W_t(z−z')} ≥ Θ_{Z∖{z}}(z)e^{−4C_0(N−1)} > 0.
So the n+1 points e(tz), z ∈ Y_t, are distinct, and Lagrange's formula with these nodes represents q_t (degree ≤ n). As sup_{|ζ|=1}|q_t(ζ)| ≥ (Σ|a_k|²)^{1/2} = 1 and |ζ−e(tz')| ≤ 2,
  1 ≤ 2^nΣ_{z∈Y_t}|q_t(e(tz))|/Π_{z'∈Y_t∖{z}}|e(tz)−e(tz')| ≤ 2^ne^{4C_0(N−1)}Σ_{z∈Y_t}|q_t(e(tz))|/Θ_{Z∖{z}}(z).
Square (Cauchy–Schwarz, n+1 terms), enlarge the sum to z ∈ Z, integrate over t ∈ T_Z and divide by τ. ∎

**Proposition S3 (approximate spectrum with exponential loss).** There is an absolute C_1: if g ∈ Exp(n,τ,ε) (values in any Hilbert space), then there is a set Λ of 2n+1 integers with Σ_{m∈ℤ}‖ĝ(m)‖²Θ_Λ(m)² ≤ C_1^nε². (The source has n real frequencies and (Cn)^{4n}ε².)
*Proof.* Put w(m) = ‖ĝ(m)‖², Σw(m) = ‖g‖² < ∞. If at most 2n+1 of the w(m) are not 0, take Λ ⊃ {w ≠ 0}; the sum is 0. Otherwise let N = 2n+2 and, for finite Y ⊂ ℤ, w(Y) = Π_{y∈Y}w(y), Δ(Y) = Π_{{y,y'}⊂Y}θ(y−y'), D_r = Σ_{|Y|=r}w(Y)Δ(Y)². Then D_r ≤ ‖g‖^{2r} < ∞ and D_{N−1} > 0. Choose the coefficients a_k(t) of the definition piecewise constant in t (countably many pieces). By Parseval Σ_mw(m)|q_t(e(tm))|² = ‖Σ_ka_k(t)g_{kt}‖² < ε² for every t, so Σ_mw(m)ρ²(m) ≤ ε²/2. For z ∈ Z,
  (\*) w(Z)Δ(Z)² = w(z)Θ_{Z∖{z}}(z)²·w(Z∖{z})Δ(Z∖{z})².
Multiply the inequality of Lemma S2 by w(Z)Δ(Z)² and sum over all Z with |Z| = N; by (\*), with Y = Z∖{z},
  D_N ≤ 4KΣ_{|Y|=N−1}w(Y)Δ(Y)²Σ_{z∉Y}w(z)ρ²(z) ≤ 2Kε²D_{N−1}.
On the other hand, summing (\*) over z ∈ Z and over Z gives N·D_N = Σ_{|Y|=N−1}w(Y)Δ(Y)²F(Y) with F(Y) = Σ_mw(m)Θ_Y(m)². So the mean of F with respect to the weights w(Y)Δ(Y)² is N·D_N/D_{N−1} ≤ 2NKε², and some Λ = Y has F(Λ) ≤ 2NKε² = 4(n+1)²4^ne^{8C_0(2n+1)}ε² ≤ C_1^nε². ∎

**Proposition S4 (local approximation with exponential loss).** There is an absolute C_2': let g ∈ Exp(n,τ,ε) ⊂ L²(Q), M > 1, N = 1/(Mτ) ∈ ℕ, J_i = [i/N,(i+1)/N). There are Φ ≥ 0 with ‖Φ‖ ≤ C_2'^nε and p_i(ω,θ) = Σ_{λ∈Λ}c_{iλ}(ω)e(λθ), |Λ| = 2n+1, with |g−p_i| ≤ Me^MΦ a.e. on Ω×J_i.
*Proof.* As Appendix B of the source, with one more observation. Let Λ = {λ_1,…,λ_K}, K = 2n+1, be given by S3 and ε̃² = C_1^nε². Let I_k = (λ_k−1/τ, λ_k+1/τ), E_0 = ℝ∖∪I_k, E_k = I_k∖∪_{j<k}I_j, and let g_k be the part of g with spectrum in E_k. On E_0 we have Θ_Λ = 1, so ‖g_0‖ ≤ ε̃. For k ≥ 1 let Λ_k = Λ∩(λ_k−2/τ, λ_k+2/τ), r = |Λ_k| ∈ [1,K], h_k = Π_{λ∈Λ_k}(∂_θ−2πiλ)g_k. For m ∈ E_k one has |m−λ| ≤ (3/τ)θ(m−λ) for λ ∈ Λ_k and θ(m−λ) = 1 for λ ∈ Λ∖Λ_k, so ‖τ^rh_k‖ ≤ (6π)^rε̃. On J_i = [a, a+Mτ) let φ be the solution of Π_{λ∈Λ_k}(∂_θ−2πiλ)φ = h_k obtained by the r successive integrations ψ ↦ ∫_a^θe(λ(θ−s))ψ(s)ds. The kernels are unimodular, so
  |φ(θ)| ≤ ∫_a^θ((θ−s)^{r−1}/(r−1)!)|h_k(s)|ds ≤ (M^r/(r−1)!)·𝔐(τ^rh_k)(θ),
𝔐 the maximal function in θ; g_k−φ is an exponential polynomial with spectrum in Λ_k and coefficients depending on ω. *Here the factor 1/(r−1)!, dropped in the source, is kept:* M^r/(r−1)! ≤ Me^M. So Φ = |g_0|+Σ_{k=1}^K𝔐(τ^{r_k}h_k) works, and ‖Φ‖ ≤ (1+CK(6π)^K)ε̃. ∎

**Proof of Theorem S.** Repeat §§5–7 of the audited file with S4 in place of (LA). Lemma 7 becomes, with the same proof (p_i−b has at most 2n+2 frequencies),
  ∫_{W_γ}|g−b|² ≤ (C_W/γ)^{4n+3}[∫_E|g−b|²+M²e^{2M}C_2'^{2n}ε²].
In Proposition 8 the cases, the sets Ẽ and the gains do not change, because Lemmas 3–6 do not change. In all cases M < 2M_n = 8n/(ηγ_0), so M²e^{2M} ≤ e^{Cn}, and ε_0² = e^{3n}I(E); so (7.1) becomes I(Ẽ) ≤ γ^{−(4n+3)}e^{Cn}I(E). Hence the costs are e^{C_3L} in (0) and (C), and e^{C_3Lj} in (S), j ≥ j_0 ≥ 1. With g_i = L_i−L_{i+1} ≥ log(1+η/2), resp. ≥ (j/2)log 2, one gets log(I(E_{i+1})/I(E_i)) ≤ C_4g_iL_i in both cases, Σ_ig_iL_i ≤ L_0², and ‖f‖² ≤ e^{C_3L_0}I(E_l) ≤ exp(C_5L_0²)I(E) with L_0 ≤ 3.6log(2/μ(E)). ∎

*Tail and moments.* For F = {|f−b| < e^{−λ}}, ν = μ(F) > 0: 1 ≤ exp(C log²(2/ν))e^{−2λ}, so ν ≤ 2e^{−c√λ}, c = (2/C)^{1/2}. Then ∫(log⁺(1/|f−b|))^p ≤ 2∫_0^∞pλ^{p−1}e^{−c√λ}dλ = 2Γ(2p+1)c^{−2p} ≤ 2(2p/c)^{2p}, and the part |f−b| ≥ 1 contributes at most (p/2e)^p(21/20)². ∎

*Checks made.* `check_spectrum_lemma.py`: Lemma S1 (largest mean 0.565 ≤ 1.292); Lemma S2 with the worst polynomial for 159 581 pairs (Z, t), n ≤ 6: 0 violations, fraction of good t never below 0.995; the identities of S3 by full enumeration for n ≤ 3 (relative error 10^{−15}) and min_ΛF(Λ)/ε² < 1 for all weights tried; the bound with 1/(r−1)! in S4 with 60 digits, 60 random cases: 0 violations. `check_local_approx.py`: S4 from end to end (choice of Λ, partition of the spectrum, all intervals J_i, explicit p_i) for 120 random g with n ≤ 3: 21 560 points, 0 violations, largest |g−p_i|/(Me^MΦ) = 0.16. The tables in §5 are consistent with Theorem S.
*What its auditor should attack:* the count of good points (N = 2n+2 points, n+1 needed); that θ ≤ 1 lets one pass from Y_t to Z; the weights w(Y)Δ(Y)²; the use of 2n+1 instead of n frequencies in Lemma 7; that Lemmas 3–6 indeed never use (LA).
*Novelty of S3, S4:* not found in the 1993 and 1995 texts or in the source, which lose (20(n+1))^{4n}, resp. (Cn)^{4n}; not searched further.

## 9. Wording I accept for the sheet

*Version A (audited claims only).*
```latex
\textbf{Answer: $\kappa^*=2$.} There is an absolute constant $C$ such that for every $f\in L^2_{\tt RF}$, every random constant $b$
with $\|b\|_\infty<\frac1{20}\|f\|_2$ and every measurable $E\subset Q$ with $\mu(E)>0$,
\[
\int_Q|f|^2\,d\mu\le\exp\Bigl(C\log^2\frac2{\mu(E)}\,\max\Bigl\{1,\log\log\frac2{\mu(E)}\Bigr\}\Bigr)\int_E|f-b|^2\,d\mu .
\]
So the inequality of the Problem holds for every $\kappa>2$, and by the example in Section~4 of the source it fails for every
$\kappa<2$. Consequently $\int_Q|\log|f||^p\,d\mu\le(Cp)^{2p}\log^p(e+p)$ for $\|f\|_2=1$, $p\ge1$, instead of $(Cp)^{6p}$; the example
shows that no bound smaller than $(cp)^{2p}$ is possible.

\emph{Proof in brief.} Let $x=\mu(E)$ and $L=\log\frac{12}x$. Rademacher Fourier series that are small on a set of measure $\varrho$ form a
space of dimension $O(\log\frac2\varrho)$. Let $\eta$ be a small absolute constant and $n\asymp L$. If $\mu(E\setminus(E-kt))\le\eta x$
for $k\le n$, then by the pigeonhole principle there is a set $J$ of at least $(1-2\eta)(n+1)$ indices with
$\mu(\bigcap_{k\in J}(E-kt))\ge\frac x2e^{-cn}$, where $c$ is small; as $|J|$ exceeds the dimension of the bad space, a normalized
combination $\sum_{k\in J}a_kf(\cdot+kt)$ is small. So, at the scale at which $E$ and its shift first differ by $\eta x$, $f$ is locally
close to exponential polynomials with $n$ frequencies, and the Tur\'an-type lemma extends the estimate to a larger set: either the
measure grows by the factor $1+\frac\eta2$ at the cost $e^{O(L\log L)}$, or a fixed part of $E$ lies in intervals where $E$ is sparse,
and for some $j$ the measure grows by the factor $2^{j/2}$ at the cost $e^{O(L(j+\log L))}$. The cost is $e^{O(L\log L)}$ per unit
of $\log\mu(E)$, and there are $O(L)$ units.

\emph{Still open:} the inequality with exponent exactly $2$; the variant in which an event of small probability is discarded.
```
*Version B (only after an independent audit and a blind reconstruction of Theorem S).* Replace the display by exp(C log²(2/μ(E))), the consequence by (Cp)^{2p}, the costs by e^{O(L)} and e^{O(Lj)}, and the last line by: "The exponent 2 is attained, and both bounds are sharp up to the value of C. Still open: the variant in which an event of small probability is discarded."
Suggested addition to "Previous results" in both versions: Nazarov (preprint, 1995) for Hadamard lacunary series, exponent 10, "cannot be replaced by any number less than 2".

## 10. Points not checked

The English journal translation (St. Petersburg Math. J. 25 (2014) 467–494) was not accessible; the version in Algebra i Analiz was compared instead. One citation index was not available today; two others were used. How the improved bounds change the final statements of the papers that use (Cp)^{6p} was not examined.

Report finished Monday 21 December 2026, 22:42 PT.
