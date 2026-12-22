Curated by Paata Ivanisvili

# AUDIT — target `packing-cantor-sums-2` (N191: packing measure of C_a + C_b in the subcritical case; 22 December 2026, PT)

Earlier target on the same problem: `targets/packing-cantor-sums/AUDIT.md`.

## Files
| file | md5 |
|---|---|
| `constructor_A.md`, version 1 (01:00 PT; named in the audit task) | 3ff10af84f16cfad5332bc40cf098f41 |
| `constructor_A.md`, version 2 (01:14 PT; Theorem 3 added, short proof of Theorem 1) | 2f23ef88123d9f2a98197edb0b27d184 |
| `constructor_A.md`, version 2 with the section "Errata after the audit" | abdabfc24746d10912288a043030c8d6 |
| `audit_hostile_A.md` | 543453ba414666444cc213b49d0be0a6 |
| `blind_statements_A.md` | 40d0cd68e8890da1009244c50faf0207 |
| `blind_reconstruction_A.md` (verdicts and all proofs complete; the author's sections on numerics and literature were still empty at the time of this record) | 092dbc43fa91ec99251df7378be1acde |

`code_audit_A/`, `code_blind_A/` are evidence only.

## Claims (numbering of version 2; in brackets the names in the blind statements)
s = d_a + d_b, ν^λ = law of x + λy with x ~ μ_a, y ~ μ_b independent, K_λ = C_a + λC_b.
- **Theorem 1 (R1), Corollary 2 (R2):** P^s restricted to K_λ is ν^λ divided by its lower s-density; so P^s(C_a + C_b) = 0 if and only if this density is infinite at almost every point.
- **Theorem 3 (zero–one law):** the normalised lower densities of deep pieces converge to one constant. *Not in the blind statements.*
- **Theorem 4 (R3):** irrational ratio, s < 1: P^s on K_λ is F*λ^(d_b)ν^λ for almost every λ, F* > 0.
- **Theorem 5 (R4):** for every a the set of b with P^s(C_a + C_b) > 0 is comeager in {b : s < 1}.
- **Corollary 6 (R5):** comeager many of these b have a very Liouville ratio and an unbounded correlation ratio.

## Verdict (22 December 2026, 01:47 PT): VERIFIED (partial result for N191), except Theorem 3
- **Hostile audit A** (01:07–01:37 PT): all claims of both versions VALID; no mathematical error. Fixes R1–R6 concern credit and wording. The auditor gives a second proof of the Baire step of Theorem 5.
- **Blind reconstruction A, level 1** (statements R1–R5 only, `blind_statements_A.md` of 00:59 PT): R1–R5 VALID, complete own proofs, no correction. R1: the density theorem and a lower bound at every point, as in version 2. R3 by another route: the normalised lower density decreases along the two shifts; mixing of the shifts makes it constant for almost every λ, and the irrational translation makes this constant independent of λ. R4: another form of the local count, with a bound K|J| for the upper limit of the averages over J.
- **Recorder's reading** (same agent as hostile audit A): blind reconstruction A read completely, no gap.
- **Theorem 3** has one independent check only (hostile audit A). It is not on the sheet.

## Fixes
R1–R6 of `audit_hostile_A.md`: listed in "Errata after the audit" of `constructor_A.md`; the sheet uses the wording of the audit. The novelty claim for Theorem 1 and Corollary 2 is withdrawn.

## Known and new
Known: the density theorem for packing measures (Taylor–Tricot 1985; Saint Raymond–Tricot 1988), from which Theorem 1 and Corollary 2 follow at once; P^s(K_λ) > 0 for all λ outside a set of dimension at most s (Peres–Simon–Solomyak 2000, Proposition 1.3); P^s = P^s_0 on compact sets with finite premeasure (Feng–Hua–Wen 1999; new on the sheet, in "Previous results").
New as far as we can tell: Theorem 4, Theorem 5, Corollary 6 (all short).

## Not recorded
Theorem 3 (see above). Remarks A1 (the bad dilations form a meager set) and A3 (H^s(C_a + λC_b) = 0 for every λ > 0 if the ratio is irrational) of the hostile audit: proofs of a few lines, no independent check yet. A3 contradicts Theorem 2.15 in arXiv version 1 of Eroğlu's paper, which neither the sheet nor the paper uses.

## Outdated statements in the earlier paper (not changed)
`paper/packing-cantor-sums/main.tex`, version 1.1, line 542: for the pairs with very Liouville ratio it says "we do not know the answer for any of them". By Corollary 6 the packing measure is positive for comeager many of them; no explicit one is known.

## Open
Positivity for any explicitly given pair with s < 1 and irrational ratio (for example a = 1/8, b = 8^(−golden ratio)); whether a pair with irrational ratio and s < 1 has zero packing measure.

Recorded on the sheet N191 (partial) at 01:47 PT, 22 December 2026.
