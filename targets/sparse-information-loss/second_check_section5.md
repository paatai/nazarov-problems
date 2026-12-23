Curated by Paata Ivanisvili

# Check of Section 5 of `second_check_supplements.md` (Theorem S, N028, `sparse-information-loss`)

* Checked file: `second_check_supplements.md`, md5 `4096ec9cf6d1788cc2284ec77d77eb84`, Section 5 and the credits in Section 6. It uses (B1), (B2), (B3) and the construction of `audit_hostile_A.md`, Section 5 (md5 `88b5f78341da7899306b22d02a92228d`), which its author has checked.
* Tuesday, December 22, 2026, 02:39–02:46 PT. The checker is the author of the hostile audit and of Supplements A and B, not of Section 5.
* Notation as there: Hf(x) = p.v.∫f(y)(x−y)^{-1}dy, σ = w^{-1}, [σ]_{A_∞} = sup_Iσ(I)^{-1}∫_IM(σ1_I)dx.

## 1. Result

**VALID.** All parts of Theorem S are proved. No correction is needed; two remarks on constants are in Section 3.

| Part | Verdict | How it was checked |
|---|---|---|
| Lemma S1 | VALID | line by line; a second proof of Step 2 (Section 4); numbers |
| (a) [w]_{A₂} ≤ 4‖H‖², [σ]_{A_∞}, [w]_{A_∞} ≤ C‖H‖ | VALID | line by line |
| (b) ‖𝒜_𝒮‖ ≤ CΛ‖H‖^{3/2}, ‖𝒜_𝒮‖ ≤ CΛ[w]_{A₂}^{1/4}‖H‖ | VALID | line by line |
| Lemma S2, ‖H‖²_{ρ→λ} ≤ CN | VALID | all constants and sums recomputed; the claims in (4a) also numerically |
| (c) the example | VALID | the six terms, the lower bounds and all cases for [w]_{A₂} recomputed; norms with independent code |

So for the Hilbert transform on one weight the largest loss is exactly of the order [w]_{A₂}^{1/4}.

## 2. Line by line

**Lemma S1, Step 1.** Off (−1,2) the mean value 0 gives |Hg(x)| ≤ (3/4)|x−½|^{-2}‖g‖₁. On (1,2) Hf ≥ 0 and ∫₁²Hf = ∫f(y)log((2−y)/(1−y))dy. The function ψ is Lipschitz near every y ∈ (0,1), so the integration by parts is allowed; the only boundary term is −log(1−y). The maximum over (0,1) of 3∫_{1/3}^{2/3}|log|y−x||dx is 1+log 6 = 2.79 < 3. The sign in ∫fHψ = −∫ψHf is correct for this kernel. Since ψ = 0 outside I, only ∫_I|Hf| appears. The part (−1,0) follows by reflection. *Step 2* is correct: g ∈ L² has bounded support and mean 0, so it is in H¹, and the maximal characterization of Fefferman and Stein applies.

**(a).** ⟨σ⟩_{I₋}⟨w⟩_{I₊} ≤ 4‖H‖² is correct. In ⟨σ⟩_I⟨w⟩_I = ¼Σ the two diagonal terms are at most [w]_{A₂} each, which gives ½[w]_{A₂}; since w ∈ A₂, it can be absorbed. For A_∞ the truncations f_n = min(σ,n)1_I are bounded, so Lemma S1 applies; ∫_I|Hf_n| = ∫_I|Hf_n|w^{1/2}σ^{1/2}; Mf_n increases to M(σ1_I). The adjoint of H on L²(dx) is −H, so ‖H‖_{L²(σ)} = ‖H‖_{L²(w)}.

**(b).** Pairs Q′ ⊂ Q are counted twice, Σ_{Q′⊂Q}σ_{Q′}w_{Q′}|Q′| ≤ [w]_{A₂}Λ|Q|, and Σ_{Q⊂R}σ_Q|Q| ≤ ΛΣσ_Q|E_Q|. Testing gives ‖𝒜_𝒮‖ ≤ CΛ[w]_{A₂}^{1/2}‖H‖^{1/2}; both inequalities follow with [w]_{A₂}^{1/2} ≤ 2‖H‖.

**(c), norm of H.** σ ≤ γ+N^{-1}ρ and w ≤ N²λ+Nv+w₃ hold on 𝒞_N, Z_I∖J_I, J_I and off [0,1). The six terms are at most C times N, N, 1, N, N, N^{1/2}. The fourth one, (N^{-1}N²)^{1/2}‖H‖_{ρ→λ}, needs exactly Lemma S2; with (B3) it would only be N^{3/2}.

**(c), lower bounds and [w]_{A₂}.** w(J_I) = 2N²128^{-k}, ∫(𝒜_𝒮σ)²w ≥ 2N³, σ([0,1)) ≤ 1+7/8. For an interval R with |R| < |I|/128: dist(J_I,I₁) ≥ |I|/32, so R cannot meet J_I and a child. If R meets a child I_i, then |R∩I_i| < |I_i|/8 and R∩I_i touches an end of I_i; there σ = N^{-1}8^{k+1} (or 8^N if k+1 = N). If R meets no child, the product is at most 32N^{3/2}. Intervals that leave [0,1): correct.

**Lemma S2.** ρ(Q) = m_i, the functions Δ_Qf have ρ-mean 0, are orthogonal and sum to (f−[f]_{[0,1)})1_{[0,1)}. For x ∈ J_I the sets Z_I, Z_{I^{(l)}}, 𝒬(I) and the complement of [0,1) cover ℝ.
* (1) gives Cη^{-1}‖f‖² = CN^{1/2}‖f‖². (2): 16^l·2^{-l/2} = 128^{l/2}; the sum over the descendants converges, because 2 < 128^{1/2}.
* (3): dist(J_I,I_ν) ≥ |I_ν|/2, and |x−y| ≥ 7|Q| for the siblings. Σ_{Q′⊂Q}(|Q′|/|Q|)ρ(Q′) ≤ (16/15)m_j. Correct.
* (4a): each bracket compares two measures of the same mass (7/8)2^{-i} on Q′ ∈ 𝒞_i, so h_Q = (7/8)(N−j)g_Q+O(8^j). The weights N−j differ from N−k−1 only by k+1−l for the siblings, and Σ_l(k+1−l)8^l ≤ C8^k. This is the main point: up to O(8^k) the potential of ρ is a multiple of Hγ, which is small on J_I. The sum is C(1+log N+η²N²) ≤ CN, because η² = 1/(1024N).
* (4b): Σ_{l≤i}16^lm_l ≤ C8^i(N−i+1) ≤ 2C8^i(N−i), since N−i ≥ 1. Correct.

**Section "Why 1/4 is natural".** Correct as a heuristic remark: ⟨σ⟩_I = 8^k((7/8)τ_k+S_{k+1}).

**Credits.** Hytönen and Pérez, arXiv:1103.5562, Theorem 1.3 and (1.5), opened: inf_w‖T‖_{L²(w)}/[w]_{A₂} = 0 for every fixed T, "the 'reverse A₂ conjecture' … is false". The statement in Section 6 is correct. Fujii's paper was not accessible; secondary sources (for example Rev. Un. Mat. Argentina, DOI 10.33044/revuma.4355, Theorem 1.8 and its introduction) confirm that he characterizes A_∞ by Riesz transforms; Y. Tsutsui, Proc. Japan Acad. 90 (2014), Remark 2.3 (opened), quotes [w]_{A_∞} ≈ sup_Qw(Q)^{-1}∫_{2Q}|R_j(w1_Q)|dx from it. The passage from 2Q to Q is the new point of Lemma S1. Three searches (02:40–02:46 PT) for a lower bound of ‖H‖_{L²(w)} by A_∞ constants and for the exponents 3/2 and 1/4 found nothing.

## 3. Remarks on constants (no correction)

1. In 5.3, if M is the centred maximal function, then σ_Q ≤ 2M(σ1_R) on Q; this changes only C.
2. (a) assumes w ∈ A₂. This is no restriction, because ‖H‖_{L²(w)} < ∞ implies w ∈ A₂.

## 4. A second proof of Step 2 of Lemma S1

It avoids the theorem of Fefferman and Stein. Let 0 ≤ f be bounded with support in I = (0,1), A = ∫f > 0, F(z) = (i/π)∫f(y)(z−y)^{-1}dy for Im z > 0. Then Re F ≥ 0, and the boundary values are u+iv with u = f, v = π^{-1}Hf. The function G = (F+A)log(1+F/A)−F is analytic, and |G| ≤ C|F|²/A ≤ CA|z|^{-2} for |z| ≥ 3. By Cauchy's theorem ∫_ℝG dx = 0. The real part is (f+A)log|1+F/A|−f−vθ with θ = arg(1+F/A), |θ| ≤ min(π/2,|v|/A). Since |1+F/A| ≥ 1+f/A and (1+t)log(1+t) ≥ t,

∫_I((f+A)log(1+f/A)−f)dx ≤ ∫_ℝvθ dx ≤ ½∫_{(−1,2)}|Hf|dx+∫_{ℝ∖(−1,2)}v²A^{-1}dx ≤ ½∫_{(−1,2)}|Hf|dx+A.

By Step 1, ∫_{(−1,2)}|Hf| ≤ C(∫_I|Hf|+∫f). So ∫_If log(e+f/A) ≤ C(∫_I|Hf|+∫_If), and ∫_IMf ≤ C∫_If log(e+f/A) by the weak type (1,1) inequality for f1_{f>t/2}.

## 5. Numbers (`code_check_section5/`, evidence only)

* `steps.py`: the formula for Hψ holds up to 10^{-11}; the largest quotient in Lemma S1 over 140 functions is 0.56; for N = 2,…,9 |Σ_Qh_Q| ≤ 1.12·8^k(1+η(N−k)) and |h_Q−(7/8)(N−j)g_Q| ≤ 0.004·8^j at all test points.
* `norms.py` (matrix code of `code_audit_A/`, independent of `code_second_check/`), N = 1,…,7: ‖H‖/N decreases from 14.2 to 11.2, ‖H‖_{ρ→λ}/N^{1/2} from 15.6 to 10.3, [w]_{A₂}/N² increases from 15.5 to 23.1. The quotient ‖𝒜_𝒮‖/([w]_{A₂}^{1/4}‖H‖) is 0.081, 0.075, 0.073, 0.073, 0.073, 0.073, 0.073. For 40 other weights on the same tree it is at most 0.12.

## 6. Use on the sheet

"*One operator, one weight.* For every w ∈ A₂(ℝ) and every Λ-Carleson family 𝒮 of dyadic intervals ‖𝒜_𝒮‖_{L²(w)} ≤ CΛ[w]_{A₂}^{1/4}‖H‖_{L²(w)} and ‖𝒜_𝒮‖_{L²(w)} ≤ CΛ‖H‖^{3/2}_{L²(w)}, and neither exponent can be replaced by a smaller one." Credit: the mixed bound of Hytönen and Pérez for the upper estimate; Lacey–Sawyer–Uriarte-Tuero and Reguera–Scurry for the idea of putting mass at the zeros of Hγ. Not settled: other single operators, for example one Riesz transform for n ≥ 2, and p ≠ 2.
