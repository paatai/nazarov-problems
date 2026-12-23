Curated by Paata Ivanisvili

# AUDIT — target `trace-reconstruction-worst-case` (N203; 22 December 2026, PT)

**Subject.** Worst-case trace reconstruction with small retention probability p = 1 − q, and its relation to the deck problem. Problem N203 (source: Nazarov–Peres 2017, Section 1).

## Files

| File | md5 |
|---|---|
| `constructor_A.md` (audited: b8153fbdc8bb078d5c8db6a2bd50abb5; earlier version c66a919478dbc7ad42f15cec105aec75, which differs only by the credit to Manvel et al.; now with errata) | 9936c5c69dcbcc80976fc8203b19a762 |
| `blind_statements_A.md` | 14f22b4b78350da01b03d0fedeb1afc8 |
| `audit_hostile_A.md`, `code_audit_A/` | 43f5bb208d486e11bf0cf811f6b4acf2 |
| `blind_reconstruction_A.md`, `code_blind_A/` | 0b10ee44ec3971792338029918ef05e1 |

## Verdicts

- **Hostile audit A** (verdicts saved 04:22 PT, before the blind file was opened; final 04:24 PT). Theorem 1, Corollaries 1 and 2, Theorem 2, Theorem 3, Corollary 3: VALID. Theorem 2(b) uses Theorem 4 of Dudík and Schulman (statement compared with the original). Fixes: two credits and two wordings, no change of an argument.
- **Blind reconstruction A** (level 1; final 04:16 PT). All claims VALID, with own complete proofs. No correction needed. In Theorem 3(i) the constant depends only on C.

The audit and the record on the sheet were made by the same reader. The blind reconstruction is by another reader.

## Fixes (all applied: errata at the end of `constructor_A.md`, sheet)

1. Credit for the mechanism of Theorem 3(i): Z. Chase (slides of 11 July 2022, p. 26; STOC 2021, Section 2).
2. Credit for the upper bound of Theorem 1: McGregor–Price–Vorotnikova 2014, Section 4; Krishnamurthy–Mazumdar–McGregor–Pal 2019, Theorem 16; Ban et al. 2019, Theorem 4.
3. Theorem 3 is one implication (large deck threshold forces many traces), not an equivalence.
4. The result is a remark. It is not partial progress on the question.

## What is known and what is new

- Known: short traces carry only decks (Kalashnik 1973; Dudík–Schulman 2003, p. 337); this argument for approximate reconstruction from few traces (Chen et al. 2023, Claim 21); decks from traces (the three papers in fix 2); one case of Theorem 3(i) (Chase); the bounds for κ(n) (Manvel et al. 1991, Dudík–Schulman 2003, Krasikov–Roditty 1997).
- New as far as both readers can tell: the order p^(−κ(n)) for fixed n (Theorem 1, Corollaries 1 and 2); the lower bounds of Theorem 2 for p = n^(−a); the general form of Theorem 3. The proofs are short, and experts may know the lower bound.

## Decision on the status of N203

The question of the source is for a constant deletion probability q, and the restatement on the sheet fixes q. For fixed q nothing new is proved. So the status stays PARTIALLY SOLVED (literature), without progress by this project. The theorem is on the sheet as a remark, with a complete proof.

## What stays open

The order of log T(n) for fixed q, between a multiple of (log n)(log log n) and (log n)³(log log n)⁶; the order of log T for p = n^(−a), 0 < a < 1; the order of κ(n).

Optional statements in Section 6 of the audit (dependence on δ; a version of Theorem 3(i) with a power of n; the case p = n^(−a), a > 1): A and B have one reading only and are not on the sheet. C is on the sheet, because it follows from Theorem 1 and the proof of Corollary 2, which passed both checks.
