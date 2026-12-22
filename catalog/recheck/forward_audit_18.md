Curated by Paata Ivanisvili

# Forward audit 18: N166, N167, N170, N171, N174, N185, N204

22 December 2026 (PT). Started 15:26, FIRST VERSION 15:46; the reading goes on. None of the seven problems is own work of this reader. No file was changed except this one; the exact text changes are in `/tmp/coord/forward/18.md`.

**Result: no DOUBT. Four KEEP, three KEEP, TEXT (one or two sentences each).**

| Problem | Verdict | Question fully answered? | Audit / blind files (in `targets/`) | Own attack, one line | Text changes |
|---|---|---|---|---|---|
| N166 | **KEEP** | Yes: every self-map that is not a rotation, every diagonal k | `wat-conjecture/`: `audit_hostile.md` VALID; `blind_reconstruction.md` (level 1) VALID | proof read line by line, no gap; FFT for maps with φ(0) ≠ 0 and \|φ\| = 1 on an arc or a.e.: the coefficients decay like n^{−1/2} | none |
| N167 | **KEEP, TEXT** | Yes: "if and only if" for every φ, also a formula for the limit | `sat-composition/`: `audit_hostile.md` VALID; `blind_reconstruction.md` (level 1) VALID | proof read line by line, no gap; limit formula tested on six maps: agreement to 3–4 digits | the explicit statement of the problem (Shapiro 2010) is missing on the sheet |
| N170 | **KEEP, TEXT** | Yes, but the answer depends on the class of solutions; this is said on the sheet, in `our_status` and in the README row | `rough-burgers/`: `audit_hostile_A.md`, `_B.md` VALID (fixes applied); `blind_reconstruction_A.md`, `_B.md` (level 1) VALID | identity for U derived again by hand and checked numerically; solution with datum U computed: bounded for t > 0 | the "no" also holds for the weak solutions defined in the source: say it |
| N171 | **KEEP** | Yes, on the circle, for all 0 < r < 1/2, without extra hypothesis | `burgers-continuity/`: `audit_hostile.md` VALID, no fixes; `blind_reconstruction.md` (level 2, own proof and constant) VALID | every inequality of Sections 5–9 derived again, constants included: correct | none |
| N174 | **KEEP** | Yes, in the sense "a proof by a supermartingale"; this restriction is said everywhere | `reverse-jensen/`: `audit_hostile_A.md` VALID; `blind_reconstruction_A.md` (level 1, another probabilistic proof) VALID | proof on the sheet checked step by step; the counterexample chain computed with 400 digits up to L = 800: E A ≤ 4ρ, E e^A → ∞ | none |
| N185 | **KEEP** | Yes, for every integer α ≥ 1, with the fair-coin condition (ii′); the literal condition (ii) makes the last sentence of the conjecture trivially false, and this is said everywhere | `bernoulli-factory/`: `audit_hostile.md` VALID WITH FIXES (applied); `blind_reconstruction.md` (level 2, complete own proof) VALID WITH FIXES | proof read (local polynomial, three estimates, barrier, filling, rounding): no gap | none |
| N204 | **KEEP, TEXT** | Yes: the function M_p of the Gauss space theorem, all n, all p in (1,2), f ≥ 0 | `beckner-cube/`: `audit_hostile.md` VALID; `blind_reconstruction.md`, `_2.md` (level 1) VALID | own program: two-point inequality at 400 000 random points for each of 11 values of p, cube inequality for n ≤ 5: no violation | "f ≥ 0" is missing in `our_status`, README row and head line |

All quotations were compared with the sources (authors' preprint of 2005 and arXiv:0804.3549, 1403.3945, 0808.1936; journal version for N204): correct and complete.

## N166
* The source asks only this. The answer has no exception except rotations, which the conjecture excludes. No rate is claimed.
* Weak points that I tried: points with infinite angular derivative (the lower limit β is unrestricted, so φ/z maps a full box into the disc: correct); the set β = 1 (null by Lusin–Privalov, because the limits are nontangential at every point); measurability; lower Lipschitz bound only at almost every point (enough).
* For the final report: N228 (k = 0) is a special case of N166 with the same proof. Both are counted; the README row of N228 says so.

## N167
* The source has no formal question ("we have no simple alternative to offer", "interesting open problems"). A hostile reader could say that the problem was made up. It was not: Shapiro (Contemp. Math. 525, 2010, p. 137) writes that the problem of characterizing these maps is "as far as I know, still open". The paper quotes this, the sheet does not.
* The criterion is a condition on φ itself (angular derivative of modulus < 1 a.e. where |φ| = 1), so it is a characterization and no reformulation.
* One risk of priority remains: the paper of Lindström, Miihkinen, Mleczko and Norrbo (2023) can be read only in abstract; I found no free text either. The sheet says this.

## N170
* Strongest objection: on p. 4 the source asks about "such solutions", that is, solutions that are smooth for t > 0. In this class the answer is "yes" and is a standard argument, not new; the new theorem is the "no" for weak solutions. All three texts say this.
* The label is right, because the source itself defines weak solutions (p. 2), proves uniqueness only in a smaller class, and its question is not restricted; the counterexample is a weak solution in exactly this sense (Theorem 1.1(b) of the paper, hostile audit A, blind reconstruction A). `our_status` does not say so; it should.
* Open and said: solutions that are bounded for t > 0, and the energy class.

## N171
* The solution is the one of Theorem 5.3 of the source; that it does not depend on the approximation is proved, so the open part of N170 plays no role.

## N174
* A question about a method. The hypotheses enter through two analytic steps, and iteration of the same supersolution gives a proof without a process; the sheet says both. The second proof (blind reconstruction) deletes shells of the path and is more probabilistic. I would keep "solved" with the words "by a supermartingale".

## N185
* Later claims: Z. He (10 December, same theorem, not checked by us) is on the sheet. C. D. Long (12 December) has a weaker theorem (no gain at the end points, Lipschitz instead of Zygmund); not needed on the sheet.

## N204
* "All admissible f" on the sheet is f ≥ 0, as in the theorem for Gauss space that the question wants to extend. For p = 3/2 the source has the inequality for real f; for other p nothing is claimed for f of variable sign.
