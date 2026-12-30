Curated by Paata Ivanisvili

# N129, the constant 4 in the lemma of Turán for measurable sets, line P (blocks of one progression, symmetric lists): record of the checks

Target: sup_I|p| ≤ (4|I|/|E|)^{n−1} e^{o(n)} sup_E|p| for all sums p of n exponentials with real frequencies and all measurable E ⊂ I ("(T4)"). The target proves it for unions of o(n/log n) blocks of one progression with few exceptions, and for symmetric lists with a condition on zeros. **The question for all lists stays open.** Label of N129: partial.

| File | md5 | Time (30 December 2026, PT) |
|---|---|---|
| `constructor_P.md` (audited text) | 2e60f565fbd8a3c292616623998de4e2 | frozen 03:43 |
| `blind_statements_P.md` | 336521fb4139c6d33c65455e3d1298a6 | |
| `audit_hostile_P.md` | 4e1348f4d99735f3eebe43f21bc02506 | 03:43–04:00 |
| `blind_reconstruction_P.md` | b052967ba7b014b161194da5e50185a9 | 03:43–04:04 |

After the audit the constructor added two lines with numerical evidence to Section 8 of his text (md5 51c3296a019e6560bcece37b58f47b08). They contain no claim. The audited version is kept here.

## Claims and verdicts

| Claim | Hostile audit | Blind reconstruction |
|---|---|---|
| Proposition 2.1: the determinant inequality for spaces of polynomials and all complex points | VALID WITH A FIX (source for h = 0) | PROVED, level 1; limit of different exponents, so the source is not needed |
| Proposition 3.2: \|P(β)\| from the values at k points near α on the unit circle | VALID, constant 2.3 | PROVED, level 1, constant 1.81 |
| Lemma 4.1 (h\|I\| ≤ 5/2) | VALID | PROVED, level 1, for h\|I\| ≤ π |
| Lemma 4.2 (capacity on the circle) | VALID | PROVED, level 1 |
| Theorem L: k blocks of one progression, N elements, no condition on the step h | VALID (8, 15, 4(k−1)) | PROVED, level 1 (8, 15) |
| Theorem L⁺: in addition m_0 arbitrary frequencies | VALID | PROVED, level 1 (C = 15) |
| Theorem D: symmetric lists for which no real element of the space has more than n−1 zeros on an interval slightly longer than I; examples: unions of symmetric progressions with steps < 2π/\|I\| | VALID | PROVED, level 1, both parts |

No statement had to be changed.

## Fixes and where they are carried out

`constructor_P.md` is not changed. The fixes are in `paper/turan-constant-four-lists` (called "paper").

| Issue of the hostile audit | Carried out |
|---|---|
| 1. Proposition 2.1: the quoted theorem of Mukhin, Tarasov and Varchenko needs different exponents | paper, Proposition 2.3: limit ε → 0 of the exponents iε, …, iεk (blind reader); the theorem of Karp and Purbhoo (arXiv:2309.04645, Theorem 1.3) is named as another source |
| 2. The description of the open lists is too narrow; mixtures are open too | paper, Section 1.3; sheet |
| 3. n−k gaps of length h and k−1 longer gaps | the sentence is not used |
| 4. Credit: k = 1 is known (`targets/turan-measurable-sharp`, `paper/turan-measurable-progressions`); symmetric lists with gaps ≤ π/\|I\| are Theorem 1.2 of `paper/turan-measurable-gaps` | paper, text after Theorems 1.5 and 1.7 |
| 5. Four programs were missing | they are now in `code_constructor/` (`wpol_check.py`, `wtrig_check.py`, `wtrig2.py`, `search_exact.py`); nothing depends on them |

## What the paper adds

* Theorem 1.5 is Theorem L⁺ with the leading factor 1 in place of 8 (the constant 1.81 of the blind reader, and nodes at which the sum of the Lagrange terms is ½(4/g)^{k−1}).
* Theorem 1.7 is Theorem D with the factor c_n(|I|/|E|) of the exact L² theorem for intervals in place of (49/60)^{1/2}(4|I|/|E|)^{n−1}. This is the last step of both proofs without the final estimate.

`../turan-constant-four-M/code_integration/check_paper.py` tests Proposition 8.2 of the paper (= Proposition 3.2 here).

## The remark on lists with a large spread

Section 6, item 6 of the hostile report combines lines C2 and P: (T4) holds if no short interval contains many frequencies. The auditor asked for one more reader. The integrator read it, and `paper/turan-constant-four-sets`, Theorem 1.3 contains a complete proof in a stronger form (absolute numbers, all measurable sets). This theorem had one proof and one reader when this record was written; since 07:37 PT the paper is final (two paper audits).

Two later texts of this line have their own checks and folders: small sets with a rate (`../turan-constant-four-Z`), and Theorems T, S, Q (`../turan-constant-four-T`).

## Recorded

30 December 2026, 06:15 PT. Published in commit 5374beaf8 (05:54 PT). Entered: `problems.yaml` (N129; its target stays `turan-exact-l2`), `catalog/openness/E1_uncertainty.md` (P004-Q5), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N129 stays **partial**, literature status STILL OPEN; no count changed.
