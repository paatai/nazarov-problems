Curated by Paata Ivanisvili

# AUDIT — target `nodal-concentration-exponent` (N087: the power of ε in the exponential concentration of the number of nodal domains)

**Problem.** N087 (catalog ids P040-Q1 and P067-Q15). Nazarov and Sodin (Amer. J. Math. 131 (2009), Theorem 1.1): P{|N(f_n)/n² − a| > ε} ≤ C(ε)e^(−c(ε)n) for the random spherical harmonic f_n of degree n, with c(ε) ≳ ε^15; "it would be nice to reduce the power 15 of ε to something more reasonable". The sheet asks in addition for the optimal exponent p_*.

**Files** (md5 at the time of the record, 22 December 2026, 03:07 PT)
- `constructor_A.md` 479e412e8611cf9109a8bc2b212df520 (with the section "Errata after the audit"; the audited version was 48223b161b2221c7a4430d0bf5717ac1, 02:18 PT; nothing else was changed)
- `audit_hostile_A.md` d5fe5ad90f019cdae1fb7cae42c409b1, code and output in `code_audit_A/`
- `blind_statements_A.md` 106b948dd366440c957967209cd9dba5, `blind_hints_A.md` e7d18ec69268581ac41d2e4a374ef888 (not opened by the reconstructor)
- `blind_reconstruction_A.md` ee3da2a620507c8d55d260b9a96f8698 (final version, 03:22 PT; the version at the time of the record was 9bbc0a141d6bb709d9f9513c35f9bfb8, since then only the simulation in Section 7 was added), code in `code_blind_A/`
- Quoted: `targets/nodal-variance-cubic/constructor_A.md`, Lemmas 3.2, 4.2–4.4, Corollaries 3.3, 4.5 and the bound for the total length (its own audit and blind reconstruction are VALID). The blind reconstruction does not use this file.

## Claims
- **Theorem 1.** There are absolute constants c, ε₀ > 0 with P{|N(f_n)/n² − a| > ε} ≤ 2 exp(−cεn/log^(5/2)(1/ε)) for 0 < ε ≤ ε₀ and n ≥ n₀(ε).
- **Theorem 2.** P{N(f_n)/n² < a − ε} ≥ exp(−Cεn) for 0 < ε ≤ ε₀ and n ≥ n₀(ε), C absolute.
- **Corollary 3.** Theorem 1.1 of Nazarov and Sodin holds with c(ε) = c_p ε^p for every p > 1 and for no p < 1: p_* = 1.
- **Theorem 4.** If the relative entropy of a law Q on the spherical harmonics of degree n with respect to the law of f_n is at most η(2n+1), then |E_Q N − E N(f_n)| ≤ Cη log^(5/2)(1/η) n² for 0 < η ≤ η₀, n ≥ n₁(η).

## Verdict (22 December 2026, 03:07 PT): VERIFIED, N087 SOLVED
| Statement | Hostile audit A (02:26–02:55 PT) | Blind reconstruction A, level 1 (02:30–02:50 PT) |
|---|---|---|
| Theorem 1 | VALID | VALID, own complete proof |
| Theorem 2 | VALID | VALID, own complete proof |
| Corollary 3 | VALID | VALID |
| Theorem 4 | VALID | not among the statements given to it, but proved there as Proposition 5.1 (put ε = 3η) for laws with a bounded density; the general case follows by cutting the density at a large height |

- No fix was needed. Editorial points E1–E6 and two simplifications S1, S2 are in the errata of `constructor_A.md`.
- **Third reading** by the recorder: both proofs read in full; no error found.
- *The two proofs of Theorem 1* were found independently and have the same architecture: Föllmer drift of the conditional law, decomposition by the diameter of the components, vanishing of the first two orders by invariance and scaling, small third derivative because a spherical harmonic has few parameters and many places. They differ in the local functionals (weights by the distance to the nodal line, against weights by arc length with a cut-off of the local nodal length), in the treatment of the high angular modes and of the end of the path. *The two proofs of Theorem 2* use the same change of the law; the constructor counts points of the band by the Kac–Rice formula, the reconstructor uses the areas of the nodal domains and Markov's inequality.
- *Numerics* (`code_audit_A/`, n = 40 and n = 100, 300 samples per law; `code_blind_A/`, n = 60, 120, 240; both agree; evidence only): the change of the law of Theorem 2 lowers the mean by a proportion close to sin ϱ at a cost proportional to ϱn; a change of variances with entropy η(2n+1) changes the mean by about 0.02 to 0.05 times ηn², so not more than linearly in η.

## Why "solved"
The printed question asks for a smaller power than 15; the power 3 + γ was recorded on 6 December 2026. Now the best power is known, p_* = 1, with proofs in both directions. The restatement on the sheet ("ideally determine the optimal exponent p_*") is answered completely.

## Known and new
- Known: exponent 15 (Nazarov–Sodin 2009; Rozenshein for arithmetic random waves: (d+2)² − 1), 16 for local versions (Priya 2026); P{N < κn²} ≥ e^(−C(κ)n) without a rate for κ → a (Nazarov–Sodin). Exponent 3 + γ, uniform in n: this project, `targets/nodal-concentration/`. Tools: Föllmer drift, local entropies (Lehec; Carlen–Cordero-Erausquin), second-order concentration for smooth functions (Adamczak–Wolff); the vanishing of the first two chaoses of the count (Gass–Marinucci–Peccati–Pistolato–Stecconi 2025).
- New as far as we can tell: Theorems 1, 2 and 4, the second-order entropy inequality for averages of discontinuous local functionals (Proposition 3.4), and the change of the law in Theorem 2.
- Searches: Section 6 of the hostile audit, Section 8 of the blind reconstruction, Section 11 of the constructor's report.

## What stays open
- p = 1 itself (removal of the logarithm); a lower bound e^(−Cεn) for the upper tail; the limit of −(1/n) log P.
- Uniformity in n. Theorem 1 says nothing for n < n₀(ε), so no bound for the variance follows. The auditor (alone) checked that n₀(ε) = ε^(−5) suffices if a n² is replaced by the mean.
- The random plane wave (N225): Remark 7.5 of the constructor is a plan and not a proof. Nothing was recorded there; the exponent on that sheet stays 3 + γ.

Recorded on the sheet N087. The earlier theorem (`targets/nodal-concentration/AUDIT.md`, paper `paper/nodal-concentration`) stays on the sheet, because it is uniform in n.

**Paper.** `paper/nodal-concentration-exponent` (final, version 1.1, 22 December 2026, 04:50 PT; both paper audits ACCEPT WITH FIXES, all fixes applied): complete proofs, Section 4 of the constructor with simplification S1, lower bound from the blind reconstruction (S2). Theorems 1 and 4 have the power 3/2 of the logarithm there, in place of 5/2 (proposed by paper auditor 2, one independent check: `SECOND_CHECK_optional.md` in that folder).
