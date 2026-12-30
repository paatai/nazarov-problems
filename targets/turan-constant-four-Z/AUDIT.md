Curated by Paata Ivanisvili

# N129, the constant 4 in the lemma of Turán for measurable sets, line P, second text (small sets, Theorem Z): record of the checks

Target: the constant 4 for ALL lists of n real frequencies if |E|/|I| → 0, with a rate, uniformly in n. **The question for a fixed ratio |E|/|I| stays open.** Label of N129: partial.

| File | md5 | Time (30 December 2026, PT) |
|---|---|---|
| `constructor_Z.md` (audited text) | 30e6d3efcf335073b3c813cda879630f | finished 05:10, given to the readers 05:41 |
| `blind_statements_Z.md` | 2adb3e07919ed08798ecefb37604fc3f | 05:41 |
| `audit_hostile_Z.md` | ca879e5c227301b28ea57e0d7d7eb887 | 05:42–06:02 |
| `blind_reconstruction_Z.md` | 1e20e27763187f7df61d4b8dfc0ead0d | 05:42–06:05 |

## Claims and verdicts

| Claim | Hostile audit | Blind reconstruction |
|---|---|---|
| Lemmas 1, 2 (zeros), 3 (canonical measure) | VALID | own versions, PROVED |
| Lemma 4 (a), the key lemma: ∫log\|Σ1/(x−ζ_j) − c\| dw_E ≤ log(4N/δ + 2\|c\|) for every finite union E of intervals | VALID | PROVED, level 1; the condition Im ζ_j ≤ 0 is not needed |
| Proposition 5, removal step: S ≥ 3m, \|E\| ≤ δ_1, any E, any base point; gain 1/100 | VALID | PROVED, level 1 |
| Lemma 6, Proposition 7 (spread < 3m) | VALID | own proof by an induction with a weight (Proposition S), PROVED |
| **Theorem Z** | VALID | PROVED, level 1, with 1/100 in place of 1/200 |
| Corollary Z1: constant 4 + O((log 1/δ)^{−1/2}) for all lists | VALID; credit, see below | PROVED, level 1 |
| Corollary Z2: no factor if every block B, \|B\| ≥ 2, has spread ≥ 3(\|B\|−1)/\|I\| | VALID | PROVED, level 1 |

No step had to be changed. The hostile report covers also the second version of the text on Theorems L, L⁺ and D (`../turan-constant-four-P`): same mathematics as the audited version. The blind report proves these theorems a second time, and Proposition 3.2 there with the constant 1.31.

## Fixes and where they are carried out

`constructor_Z.md` is not changed.

| Issue of the hostile audit | Carried out |
|---|---|
| 1. Credit: the limit 4 for \|E\|/\|I\| → 0, without a rate, was proved before in this project (first report of `../turan-measurable-sharp`). New are the rate, the dependence on m_*, and Corollary Z2 | sheet N129 of 06:34 PT, Section 3.2; in the present sheet Theorem T (`../turan-constant-four-T`) replaces this statement |
| 2 (a). The exact interval theorem is used only as a growth bound; the constant 4e of Turán is enough | here |
| 2 (b). No factor already if m_* ≤ (1 − C′L^{−1/2})(n−1), L = log(\|I\|/\|E\|) | contained in the formula on the sheet |
| 2 (c). Relation to Proposition B in `../turan-constant-four-C2/constructor_C2b.md`: there the step has a gain for all ratios, but only for S ≥ Km with a large absolute K | **so the condition S ≥ 3m is proved for small sets only** |
| 3, 4. Two old texts in line P (source for h = 0; list of open cases) | already done in `paper/turan-constant-four-lists` and on the sheet |

## The sheet

The sheet N129 of 06:34 PT printed Theorem Z with 1/200, which both checks cover. Now item (a) of Section 3.2 is Theorem T (`../turan-constant-four-T`): constant 4 without a factor for |E| ≤ δ₀|I|. From the present target the sheet uses the key lemma and the removal step (Section 3.5, short proofs). Theorem Z itself, with the gain for the part of the list outside m_*, is in this folder and, with the gain 1/100, in Remark 6.7 of `paper/turan-canonical-mean` (version 1.0, final; the key lemma is Lemma 2.3 there, the removal step Proposition 3.4).

`code_constructor/`, `code_audit/`, `code_blind/`: the programs of the three readers; numerical tests, no part of a proof.

## Recorded

30 December 2026, 06:41 PT. This folder was published in commit 45dc4edc0 (06:34 PT). Entered: `problems.yaml` (N129; its target stays `turan-exact-l2`), `catalog/openness/E1_uncertainty.md` (P004-Q5), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N129 stays **partial**, literature status STILL OPEN; no count changed.
