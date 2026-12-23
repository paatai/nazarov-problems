Curated by Paata Ivanisvili

# REVISIONS: "The separated bump theorem: a short proof and extensions"

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 (22 December 2026) | b8968efc1a730bcd394b9ee5cbadf7c6 | before the audit of the extensions |
| draft 2 (03:07 PT, 22 December 2026, 15 pages) | 5aabd6bdb5c04a1f14b0740294e820e6 | read completely by both paper auditors (0 fatal; 0 and 1 major points; 9 and 16 minor points) |
| version 1.0, final (04:43 PT, 22 December 2026, 15 pages) | 8b5f8ca3766ec71cfd491f7c9cfe2ec7 | parts A–C |
| **version 1.1, final** (20:32 PT, 22 December 2026, 15 pages) | 11c44c0c74fb53c1a029ba106ab05313 | this version: part D |

## A. Fixes of the two paper audits

A1 = `AUDIT_paper_1.md` (`code_audit1/fixes.diff`), A2 = `AUDIT_paper_2.md` (`code_audit2/fixes.diff`). All fixes are applied, with one exception in wording (B1). No statement was changed, except that the meaningless restriction N < sup Φ in Theorem 1.4 is now N ≥ 1. No proof was changed; three missing half-sentences were added (Sections 3.5, 4.1 and 5).

| Place | Change | A1 | A2 | Text used |
|---|---|---|---|---|
| **Section 7.3 (the major point)** | credit for the weights of the counterexample to Sawano, Sugano and Tanaka (2017), with Tanaka's exposition; He's result and its relation to them | F5 | **F1** | merged, see B2 |
| Section 7.3 | Rahm's conjecture "read for these operators"; convention for cubes with u(Q)v(Q) = 0; C may depend on ψ | F4 | – | A1 |
| Section 1.3 | the setting of Rahm's paper includes fractional sparse operators; the conjecture does not specify the order | F4 | – | A1 |
| Section 1.4, What is new | failure of Rahm's conjecture for positive order, "for which we use known weights" | – | F1 | A2 |
| Section 1.4, Pavlov | (A)–(C) are his Lemma 2.2 for Young functions; Lemma 3.3 is his counting argument, (13) and (24) | – | F2 | A2 |
| Section 1.4, Zhou | finite Young functions; two auxiliary estimates are proved for p = 2, the other changes are outlined; neutral wording | F3 | F3 | merged |
| Section 1.4, Partial results | Kakaroumpas (2022); locator for Lerner's bound | – | F10 | A2, see B1 |
| Section 1.4 | "Let A ∈ B_p be a Young function" | F9 | – | A1 |
| Section 1.1 | Lerner called the conjecture open in 2020 (the paper appeared in 2022) | F1 | F5 | A2 |
| Section 1.1 | the weak type inequality "is not treated" in the two preprints | F2 | F4 | A2 |
| Section 1.2 | "bounded linear operators" | F9 | – | A1 |
| Section 1.2 | Corollary 1.2 is "a consequence of" [Pa] and [LSU] | – | F7 | A2 |
| Theorem 1.4 | "for every N ≥ 1" | – | F8 | A2 |
| Section 1.3 | definition of M; neutral wording for Cen | F3 | F9 | both |
| Abstract | "The dependence of the constants on these integrals is optimal" | – | F6 | A2 |
| Section 3.5 | 𝒢 is not empty | – | F11 | A2 |
| Section 4.1 | λ_Q > 0 is proved before (4.1); u = λ_Q g Φ holds almost everywhere on the set | F6 | F12, F13 | A2 |
| Section 5 | Φ(0) = 0 follows from the hypothesis | F7 | F14 | A2 |
| Section 7.1 | what the condition on ε is used for in [NRV] | F8 | F15 | A2 |
| References | [Ka], [SST], [Tan] are new; arXiv number of [RS] | F5 | F1, F10, F16 | A2 |
| Preamble | two unused macros deleted | remark | F17 | both |

## B. Deviations and merged texts

1. **Lerner (A2, F10).** The audit credits bounds with an additional factor only to Lacey and Li. The paper keeps Lerner as well, now with the locator Section 5.1: his (5.1) is Li's result, but he states (5.2), which is also a bound of this kind, as new. This was checked in the text.
2. **Weights in Section 7.3.** A1 writes "of the kind used by", A2 "up to rounding". The final text says "a dyadic version of the weights", and that |Q|^{γ/n}w_Q is constant on the retained cubes of the original example. The source uses Cantor sets with 2ⁿ corner cubes and a ratio of side lengths that is not a power of 2 (Tanaka 2017, proof of Proposition 2.4, read at the merge).
3. **Section 7.4.** Draft 2 said twice "we do not know". Both auditors answer these questions in optional diffs (Part C), so the sentences are no longer true. They now say what the paper does not discuss.

## C. Optional results of the auditors: not included

They were not part of the order for this merge. All proofs were checked line by line at the merge; no gap was found.

- **Theorem 1.4 for every growth function with Φ(0) = 0**, with constant 1 in the bump condition and a shorter proof. Both auditors found it independently of each other (`code_audit1/optional_optimality.diff`, `code_audit2/optional_1_sharpness.diff`). It makes the last paragraph of Section 5 superfluous. The convergence of the integrals (1.6) is necessary for all growth functions with Φ(0) < 1, and not for Φ(t) = max{1,t}.
- **A sufficient condition in Section 7.3:** (7.1) holds if ∫₀^∞(ψ^{−1/p} + ψ^{−1/p′})dt/t < ∞. Both auditors, independently (`code_audit1/optional_fractional.diff`, `code_audit2/optional_2_fractional.diff`).
- **A necessary condition in Section 7.3:** if ψ(t) = ω(|log₂t|) with ω nondecreasing and doubling and ∫₀^∞ψ^{−1/q}dt/t = ∞, q = min(p,p′), then (7.1) is false. So for p = 2 and such ψ the two conditions agree. Auditor 1; checked at the merge.

A version with these results (16 pages, compiles without warnings) is prepared outside this folder.

## D. Version 1.1 (22 December 2026, 20:32 PT): reference to a companion paper

Section 1.3, after Theorem 1.6, new sentence in brackets: "For measures, with a different proof of the testing inequality, see the companion paper [5, Propositions 7.1 and 7.3]." This is `paper/bumps-for-measures`, which already cites the present paper; its paper auditor 2 asked for the reference in the other direction. New entry [5] in the list of references; the numbers of the entries after it increase by one. No statement and no proof was changed.
