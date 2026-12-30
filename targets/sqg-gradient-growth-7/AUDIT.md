Curated by Paata Ivanisvili

# AUDIT: targets/sqg-gradient-growth-7 (N165, every exponent below 1)

Written by the integrator, 30 December 2026, 02:09 PT. He is the author of the blind reconstruction, so the two count as one reader.

| file | md5 |
|---|---|
| proof_A.tex (audited text, 14 pages) | c21b921b956a8ccd98573608d59ad23e |
| audit_hostile_A.md (30 December 2026, 00:58 to 01:29 PT) | 667a802dff37c3af3251fa78c34e812d |
| blind_statements_A.md, blind_hints_A.md | 1704c44cae7791920fafa64fda0fc8f1, 07eea4111a550e8e58d4a99a5dca702a |
| blind_reconstruction_A.md (01:16 to 01:58 PT) | 5d33788cfbbe77dd8eb5084c2f422c2f |

## Verdicts
| claim (numbers of proof_A.tex) | hostile audit | blind reconstruction |
|---|---|---|
| Theorem 7.1: G(M) ≥ c_α M^α for every α < 1, torus and plane | VALID | PROVED, level 2 |
| Theorem 1.1: gradient ≥ κ^(−1+3ε) before the time C log(1/κ) | VALID | PROVED, level 2; at level 1 only the implication Theorem 1.1 ⇒ Theorem 7.1 |
| Prop. 2.1, Lemmas 2.2, 2.3, 3.1, Prop. 3.2, Lemma 4.1, Lemmas 5.1–5.3, Prop. 5.4, Lemmas 6.1–6.3, Prop. 6.4 | VALID, every line derived again | PROVED, own proofs, no error found in the statements |

**Level 2** means: the reader knew the definitions and the statements of all key lemmas, but no proofs. This is weaker than a reconstruction from the theorem alone. The strategy of the proof has not been found independently.

## Where the two proofs differ
| step | proof_A.tex | blind reconstruction | used in the paper |
|---|---|---|---|
| Lemma 2.2 | L² estimate with the killing rate e ≥ c log D | contraction d ≤ Cδ sup d on the strip of width δ = C/log D | A |
| Lemma 2.3 | weighted L² estimate | pointwise estimate with an exponential weight | A |
| Lemma 3.1, Prop. 3.2 | pair inequality; duality | the same idea, found separately | A |
| Lemma 4.1 | levels (2+i)b, start m₀ ≤ D^C, n ≥ C/ε steps | one level; the start is already small by the Fenchel gap; 48/ε steps; C = 7 | A |
| Lemma 5.1 | scaled 2×2 system | scalar equations for each derivative | A (cleaner) |
| Lemma 6.1 | comparison of 𝒢 at two points | bathtub principle, only monotonicity of 𝒢/ρ | **B** (shorter; issue 5 of the audit does not arise) |
| Lemma 6.2 | constant C₃ | constant 1, from the signs of ∂₁u₁ on both axes | **B** |
| Lemma 6.3 | decomposition into strips | A₂ theorem (quoted) | A (no quotation needed) |
| end of proof | point with Ξ = r | point x₁ = h | A |

## Issues of the hostile audit (none fatal)
1 (wording: no statement on data bounded in C¹(𝕋²)): paper, after Theorem 1.2; sheet, Theorem A. 2, 3, 4, 6 (cosmetic): carried out in the paper with his texts. 5: does not arise any more. Credits (his Section 7): in the paper and on the sheet; the data of the references were checked in Crossref and on the arXiv.
**One more correction:** proof_A.tex quotes the comparison theorem as "Theorem 1.3" of `paper/sqg-gradient-growth`; in version 3 it is Theorem 3.
**Found in the paper audits (30 December 2026), corrected in the paper, not in proof_A.tex:** (1) proof of Lemma 2.3: a function q with q ≤ e^{2μ(2R+1−x₂)} for x₂ ≥ R and |q″| ≤ Cμ²q does not exist for large D; q ≤ Ce^{2μ(2R−x₂)} is possible and is enough, because the bound is used only for convergence. (2) Lemmas 2.2 and 2.3: the estimate ψ ≥ cx₁ log D is needed, and true, for x₁ ≤ A, not only for x₁ ≤ A/2. (3) Lemma 4.1: {ψ_b ≤ 7/8} in place of {ψ_b ≤ 1}. (4) The sentence on Chen and Zhang in the first version of the paper and on the sheet mixed two of their theorems; the description in the hostile audit is right.

## Not checked by anybody
The A₂ theorem is not used in the paper. Standard facts are quoted (global regularity, heat kernels in strips, L² bounds of Riesz transforms). The two changes marked **B** in the paper were derived again by both paper auditors on 30 December 2026 and are correct; the paper is final (version 1.1). No simulation of the whole evolution exists; the programs in `code_A/` and `code_audit/` are illustrations.
