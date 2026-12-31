Curated by Paata Ivanisvili

# N129, the constant 4 in the lemma of Turán for measurable sets, line M (few different frequencies, small groups): record of the checks

Target: sup_I|p| ≤ (4|I|/|E|)^{n−1} e^{o(n)} sup_E|p| for all sums p of n exponentials with real frequencies and all measurable E ⊂ I ("(T4)"). The target proves it if the number of different frequencies is small compared with n, up to finitely many groups of small diameter. **The question for all lists stays open.** Label of N129: partial.

| File | md5 | Time (30 December 2026, PT) |
|---|---|---|
| `constructor_M2.md` (audited text, second version with M5) | 1e27d451d0295fe12bbcaf90a794c885 | frozen 03:14 |
| first version, without M5 (not copied) | ed27c5af17ea4a8b9533de5bf0e0331a | before 02:57 |
| `blind_statements_M.md`, `blind_statements_M2.md` | 092c0284fbc1fa497654b3e09b1510fa, 658bfdcbc527aaacca1edec08df5889c | |
| `audit_hostile_M.md` | 007736c89a1d041448b81d2cc57c759b | 02:57–04:04 |
| `blind_reconstruction_M.md` | fc9d1374df69a254e05812ebb6f7b2fd | 02:57–03:28 |

## Claims and verdicts

| Claim | Hostile audit | Blind reconstruction |
|---|---|---|
| Theorem W: \|det f_i(x_j)\| ≤ \|Δ(x)\|/(0!1!⋯(k−1)!) · ∏_s max_l \|x_l − t_s\|, t_s = zeros of the Wronskian | VALID | PROVED from two published theorems, level 1 |
| Lemma J (derivatives at one point) | VALID | PROVED, level 1, better constants |
| Proposition P (passage from a to b) | VALID | part of the proof of M1 |
| Lemma 6.1 (doubling), Lemma C (product and Pólya's inequality) | VALID | PROVED, level 1 (constant 102) |
| Theorem M1 (all parameters explicit) | VALID | PROVED, level 1 (C_1 = 102) |
| Theorem M2: k ≤ n/16 different frequencies, spread ≤ sn/\|I\|: loss exp{3√(kn) + 3k log(C_2(s+4)n/(kδ))} | VALID | PROVED, level 1 (C_2 = 16) |
| Theorem M3: k fixed, any spread | VALID | PROVED, level 1 |
| Theorem M4: spread O(n/\|I\|), K short intervals contain almost all frequencies | VALID | PROVED, level 1 |
| Lemma R (room in Pólya's inequality), Theorem M5: at most κ_*n different frequencies, gain e^{−cn} | VALID | PROVED, level 1 (c_0 = δ_0²/2000) |

No error was found in the statements. Both checks quote the same two published theorems: Mukhin, Tarasov, Varchenko, J. Phys. A 41 (2008), 194017, Theorem 7.1, and Karp, Mukhin, Tarasov, Int. Math. Res. Not. 2025, no. 15, rnaf235, Theorem 4.1. The hostile auditor proved the formula (3.1) without them in two special cases and tested it numerically.

## Fixes and where they are carried out

`constructor_M2.md` is not changed. The fixes are in `paper/turan-constant-four-lists` (called "paper").

| Issue of the hostile audit (all cosmetic) | Carried out |
|---|---|
| 1. Hypotheses of the quoted theorem, coinciding zeros | paper, Section 2.1 and proof of Proposition 2.2 (different zeros first, then a limit) |
| 2. The operators T_λ are due to Alexandrov, Leurent, Tsuboi, Zabrodin | paper, Sections 1.4 and 2.1 |
| 3. Example after M2: k points with multiplicities, not k groups | paper, text after Theorem 1.1; sheet |
| 4. Centres of the K intervals | paper, Section 6.3 (midpoints of the groups themselves) |
| 5. The exact interval theorem can be replaced by the constant 4e of Turán | not necessary; the paper quotes the companion paper for intervals |
| 6. Case of one group in M3 | paper, Section 7.3: all groups are treated in the same way |
| 7. Wording on the open lists | paper, Section 1.3; sheet |
| 8. Section 10 of the text was not audited | not used anywhere |

The hostile report (Section 3.5) remarks that M3 and M4 also hold with the exact constant 4 and with a gain e^{−cn}, for |E| ≥ δ_0|I| and large n. The paper proves this.

## What the paper adds

1. **Theorem 1.2** joins M4 and M5: Λ is a union of a list with at most κ_0n *different* elements and of K groups of length ≤ κ_1n/|I|; gain e^{−cn}. This common form was written by the integrator (one proof, one reader).
2. **Theorem 1.4**: M3 for k ≤ c_1n^{1/3} different frequencies, with the exact constant 4. The first remark in Section 3.5 of the hostile report, written out by the integrator.
3. An elementary estimate replaces the inequality of Montgomery and Vaughan (blind reader).

*(Added on 31 December 2026: "one reader" in item 1 describes the draft. Both auditors of `paper/turan-constant-four-lists`, final since 30 December 2026, derived Theorems 1.2 and 1.4 again: valid.)*

`code_integration/check_paper.py` tests the printed inequalities (Theorem 2.1, Lemma 3.1, Propositions 3.2 and 8.2) with 60 digits; largest quotients 0.99999999, 0.99999998, 0.04, 0.97. This is evidence only.

## Not used

Two later theorems of this line (M6: lists inside a progression with a large step; M7: additional frequencies) have their own checks and their own folder: `../turan-constant-four-M6`.

The results of constructor B for small spread (`targets/turan-measurable-sharp-B`) are contained in Theorem 1.2 for |E| ≥ δ_0|I| (one group, K = 1). They had no audit and are not quoted.

## Recorded

30 December 2026, 06:15 PT. Published in commit 5374beaf8 (05:54 PT). Entered: `problems.yaml` (N129; its target stays `turan-exact-l2`), `catalog/openness/E1_uncertainty.md` (P004-Q5), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N129 stays **partial**, literature status STILL OPEN; no count changed.
