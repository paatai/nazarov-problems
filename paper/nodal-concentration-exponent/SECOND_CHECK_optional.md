Curated by Paata Ivanisvili

# Second check of the optional improvement: log^{3/2} in place of log^{5/2}

22 December 2026, 04:45–04:49 PT, by the writer of the paper, who also made the merge. Object: `code_audit2/optional_log.diff` (md5 6856c4bd450d44326d3777522aeaaa32), proposed in Section 5 of `AUDIT_paper_2.md`, applied after all fixes. Paper audit 1 proposes no optional change.

| Change | Place in the final text | Verdict |
|---|---|---|
| Theorems 1 and 4 and Remark 5.1 with log^{3/2} in place of log^{5/2} | abstract, Theorems 1 and 4, (4.1), Section 4.1, Lemmas 4.2, 4.3, 4.4(d), Proposition 4.5, Section 5 | **VALID**, used as proposed |

Nothing changes in Sections 2, 3 and 6, in Lemma 4.1 and in Lemma 4.4(a)–(c). So Theorem 2 and Corollary 3 are not touched.

## Line by line

Notation of the paper: ℓ = log(1/η) ≥ 1; new: L₀ is the power of 2 with ℓ ≤ L₀ < 2ℓ, and L runs through L₀, 2L₀, 4L₀, … ≤ 2/η.

1. **L₀ is admissible.** x − 2 log x ≥ 2 − 2 log 2 > 0 for x > 0. With x = 1/η: L₀ < 2ℓ < 1/η ≤ L₁ for every η ≤ 1/e. So the sum over L₀ ≤ L ≤ L₁ is not empty, and L₁ ≥ L₀.
2. **Partition (4.2).** χ_{L₀} = χ(·/L₀) and χ_L = χ(·/L) − χ(2·/L) for L > L₀; the sum telescopes to χ(·/L₁). χ_{L₀} has the Lipschitz constant 1/L₀ and vanishes for diameters ≥ 2L₀. So a curve that counts for ψ_x^{L₀} has a diameter below 2L₀ and a distance below L₀ from x, and lies in B(x,3L₀).
3. **(4.4) for L = L₀.** At most C(3L₀)² nodal lines lie in B(x,3L₀) (Lemma 2.1(d)), whatever their diameter, each with the weight ≤ C/L₀². So 0 ≤ ψ_x^{L₀} ≤ C.
4. **Lemma 4.1.** Uses the bound CL² for the number of lines, Lipschitz constants ≤ 3/L and the lower bound cL² of the normalization. All three hold for L₀.
5. **Lemma 4.2.** Needed only for L > L₀, where χ_L ≠ 0 forces a diameter > L/2; L > L₀ ≥ 1 gives L ≥ 2. Statement and proof are those of the draft.
6. **Lemma 4.3, L = L₀.** M = A is at least the constant in (4.4), so nothing is cut.
7. **Lemma 4.3, L > L₀.** Here L ≥ 2L₀ ≥ 2ℓ and M = A/L. If ψ > A/L, then L + T_x > AL/C₂, so T_x ≥ AL/(2C₂) ≥ 6JL ≥ L (as A ≥ 12JC₂), and ψ − ψ̂ ≤ C₂L^{−2}(L + T_x) ≤ 2C₂L^{−2}T_x. On this event the largest of the 2J terms of T_x is at least 3L.
   - *Terms log⁻|f(q_j)|:* Lemma 3.2(b) with K = 0, θ = ½ gives ≤ 2(η + ∫_{|z| ≤ e^{−3L}}|z|^{−1/2}dγ₁) ≤ 2(η + 2e^{−3L/2}). Since L ≥ ℓ, e^{−3L/2} ≤ η^{3/2} ≤ η. Total ≤ 6η.
   - *Terms log⁺S_j:* for S ≥ e^{3L}, log S ≤ S ≤ e^{−3L}S². The mean of S_j² is ≤ CL²E_Q|f|²/D ≤ CL² (Lemmas 4.2, 3.2(d)). L²e^{−3L} ≤ Ce^{−L} ≤ Cη.
   - So the draft's cut at the height Aℓ/L was needed only for L < ℓ. These L are now in the first functional, where no cut is made.
8. **Number of modes.** K = ⌈C₃L⌉ ≥ C₃ℓ. Lemma 2.3 needs K ≥ C₁(3L + 4): true for C₃ ≥ 7C₁. K ≤ C/η ≤ n as before.
9. **Lemma 4.4(a)–(c).** Only K ≥ C₃L, M ≤ A, L ≤ 2/η and the powers of η in β and s₀ are used.
10. **Lemma 4.4(d).** d ≤ CL. ML = AL₀ < 2Aℓ for L = L₀, and ML = A ≤ 2Aℓ for L > L₀. Lemma 3.2(c) with p = η⁵ has the factor 2/(5ℓ). So the term with 𝒩 is ≤ (2M/5ℓ)(CLη + η^{5/2}) ≤ Cη. The last term is CAη^{−80}64^{−K} ≤ CAη^{C₃ log 64 − 80} ≤ η if C₃ log 64 ≥ 82 and η₀ is small. The constants are chosen in the order A, C₃, η₀, as in the draft.
11. **Proposition 4.5.** log(2/s₀) ≤ 91ℓ. Md ≤ CL₀ ≤ Cℓ for L = L₀, and Md ≤ (A/L)·CL = C for L > L₀. Proposition 3.3 gives Cℓ^{1/2}·ℓη and Cℓ^{1/2}·η. The term with τ is ≤ CMℓ^{1/2}η ≤ Cℓ^{1/2}η, because Dτ ≤ η does not depend on the change. The errors of Lemmas 4.3 and 4.4(d) are ≤ Cη.
12. **Theorem 4.** One scale with Cℓ^{3/2}η and at most log₂(2/η) ≤ 3ℓ scales with Cℓ^{1/2}η: the sum is ≤ Cℓ^{3/2}η. Multiply by |X| ≤ Cn². The lines longer than L₁ give Cηn², as before.
13. **Theorem 1.** η = c₂ε log^{−3/2}(1/ε). For ε ≤ ε₀(c₂), log(1/η) ≤ 4 log(1/ε), with a factor 4 that does not depend on c₂. So Cη log^{3/2}(1/η) ≤ 8Cc₂ε ≤ ε/4 for small c₂.
14. **Remark 5.1.** η^{−12} = c₂^{−12}ε^{−12}log^{18}(1/ε) ≤ ε^{−13} for small ε.

**Count of the logarithms now.** First functional: ℓ (from Md) times ℓ^{1/2} (time integral). Other scales: ℓ (their number) times ℓ^{1/2}. Both are 3/2.

**Text.** The new half-sentence in Section 1.4 ("in the proof all lines of diameter up to log(1/η) are treated together") agrees with Section 4. "We do not try to optimize the power of the logarithm" stays true. No other sentence of the paper refers to the old power.

**Level.** The improvement was found by paper auditor 2 and has this one independent check. On the sheet N087 the theorems are stated with 5/2, as in the hostile audit and in the blind reconstruction; the power of the logarithm does not matter for p_* = 1.
