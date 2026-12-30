Curated by Paata Ivanisvili

Status: DRAFT, paper audit pending

# STATUS of the paper `riesz-comparable-balls`

*The Riesz transform of a measure whose balls have comparable masses* (N041, N045, N050; Theorem 1.8 also N052).

- Version 1.0 (first complete version), 30 December 2026, 05:12 PT, 33 pages, md5 of `main.tex`: 23dfeea21c0bfa26762b94289dda09c3.
- No pending mark: all three sources have passed a hostile audit (VALID) and a blind reconstruction (PROVED, level 1); see `targets/riesz-all-dimensions-5/AUDIT.md`. **The paper itself has not been read by anybody but its author:** two independent paper audits are needed. It is not a copy of the sources; the points where it differs are listed below.
- The final result is Theorem 1.1: for every s in (0, d), every d and every finite non-atomic measure whose small balls of equal radius have comparable masses. The case s ≤ 1 is from the literature (Remark 12.1). Nothing new is claimed for Ahlfors–David regular sets (Section 1.5).

## Sources (md5)

| Text | md5 |
|---|---|
| D (s not an integer), constructor / blind report / hostile audit | 7c08f44964dbf8061d12b28e6c381050 / 9b39e108fd276dc68b9bf80bbe5246d0 / 1342e651dea3842f79d5bb0515137f5f |
| D2 (s = n with (L)), constructor / blind report / hostile audit | 0d10ebc386c87b3f55457e4f242b2dd5 / 52ee4d617792d1a35826d4999d36f739 / 9f3e646c1c362db2cb1c9e0fb9ffed60 |
| D3 (s = n without (L)), constructor / blind report / hostile audit | f540c1c5dab9e4a0c4333381aa7f780e / 3d7064526af1ee2a37ff234a001b12d0 / 32e9c748b3a81dcb8641488418ecdcb7 |

## Where the proofs come from, and what is new in the paper

| Section | Source | New in the paper (please read these places with special care) |
|---|---|---|
| 2 (tools) | blind D, Section 0 | the growth condition (2.1) with an arbitrary exponent a in (0, 1] |
| 3 (small scales, s not an integer) | blind D, Section 1 | – |
| 4 (large scales, all s) | blind D, 1.3; blind D2, Lemmas 1.2–1.4 | one proof for all s, without (L): the quantity b = max(γ, P/r²), Lemmas 4.3, 4.4, 4.6. (Blind D3, Section 6, has another way to avoid (L).) |
| 5 (local dimensions) | blind D, 1.5–1.6 | – |
| 6 (rigidity, all s) | blind D2, Section 2 | the same proof is used for non-integer s; it replaces the longer proof in D and blind D |
| 7, 8 (estimates, s not an integer) | blind D, Sections 3, 4 | first inequality of Theorem 1.2 for infinite measures (the auditor of D has another proof); Corollaries 1.4(ii) and 1.5 |
| 9 (improvement of flatness) | blind D2, Section 4; blind D3, Section 7(3) | formulation with a top scale r̄; (9.4) replaces (L) |
| 10 (rectifiability) | blind D2, Sections 3, 5; blind D3, Section 7 | growth of μ by the argument in Section 8 |
| 11 (small scales, integers) | constructor D3, Sections 1–7 | rewritten with integrals and first order Taylor expansions (g♭; this also covers point C1 of the audit); Lemma 11.5 under the weaker condition (2.1); Lemma 11.10 is Lemma 1.1 of blind D3 and replaces Lemma 6.1 of D3 |
| 12 (remarks) | – | Remark 12.1 (s = 1 from the theorem of Léger); the remark on restrictions |

Quoted theorems: Edelen–Naber–Valtorta, Corollary 2.13(U), and Azzam–Tolsa, Theorem 1.1, compared with arXiv:1612.08052 and arXiv:1501.01572 on 30 December 2026. The identities in Lemma 6.2 and in Step 2 of the proof of Lemma 11.8 were also checked numerically.

## Points to attack

1. Lemma 4.3 (one constant C₉ for all M), Lemma 4.5 (induction up to i_*), Lemma 4.6 (both bounds for γ on the long range).
2. Lemma 4.4 for integers: W_j is invariant under A_j; the sign in (4.2); boundedness of B_j and c_j.
3. Lemma 6.3: both ends r → 0 and r' → ∞, two cases each. Lemma 6.5: limits of translates, not of dilates.
4. (9.8) for all i, also beyond the top scale; the cancellation in Lemma 9.5; the end of the proof of Proposition 9.2.
5. Proposition 10.5: order of the constants (c₇ before ε_F; C₁₂ does not depend on κ₁); the hypotheses of Theorem 10.3.
6. Lemma 11.4: C_a does not depend on B_a. Lemma 11.5: the procedure stops under (2.1) for every a > 0.
7. Lemma 11.6: number of steps against the length of the range; the upper bound for ϑ.
8. Lemma 11.8, Step 3: the function b on the support, the pairs with |y−z| ≥ M' (factor log A). Lemma 11.12: three iterations of the bound for m_l; use of S_l ≥ A^(−3/4).
9. Theorem 1.2 for infinite measures; Corollaries 1.4(ii), 1.5; Remark 12.1; the claims of novelty and the credits in Section 1.5.
