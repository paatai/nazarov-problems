Curated by Paata Ivanisvili

# Forward audit 18: N166, N167, N170, N171, N174, N185, N204

22 December 2026, 15:26–15:48 PT (final). None of the seven problems is own work of this reader. No file was changed except this one; the exact text changes are in `/tmp/coord/forward/18.md` (the three changed sheets were compiled in /tmp: no warnings, same number of pages).

**Result: no DOUBT. Four KEEP, three KEEP, TEXT.**

| Problem | Verdict | Question fully answered? | Audit / blind files (in `targets/`) | Own attack, one line | Text changes |
|---|---|---|---|---|---|
| N166 | **KEEP** | Yes: every self-map that is not a rotation, every diagonal k | `wat-conjecture/`: `audit_hostile.md` VALID; `blind_reconstruction.md` (level 1) VALID | proof read line by line, no gap; coefficients computed for 12 maps, most with φ(0) ≠ 0 and \|φ\| = 1 on a set of positive measure: they tend to 0 | none |
| N167 | **KEEP, TEXT** | Yes: "if and only if" for every φ, and a formula for the limit | `sat-composition/`: `audit_hostile.md` VALID; `blind_reconstruction.md` (level 1) VALID | proof read line by line, no gap; limit formula tested on the same maps, among them the outer family of the sheet: threshold w = 2 confirmed | the explicit statement of the problem (Shapiro 2010) is missing on the sheet |
| N170 | **KEEP, TEXT** | Yes, but the answer depends on the class of solutions; this is said on the sheet, in `our_status` and in the README row | `rough-burgers/`: `audit_hostile_A.md`, `_B.md` VALID (fixes applied); `blind_reconstruction_A.md`, `_B.md` (level 1) VALID | identity for U derived again by hand; solution with datum U computed: bounded for t > 0, and it leaves U at once | the "no" holds also for the weak solutions that the source defines: say it |
| N171 | **KEEP** | Yes, on the circle, for all 0 < r < 1/2, no extra hypothesis | `burgers-continuity/`: `audit_hostile.md` VALID, no fixes; `blind_reconstruction.md` (level 2, own proof and constant) VALID | every inequality of Sections 5–9 derived again, constants included: correct; own solver with rough and unbounded data: convergence in H^r, seminorm ratio at most 1.001 | none |
| N174 | **KEEP** | Yes, in the sense "a proof by a supermartingale"; the restriction is said everywhere | `reverse-jensen/`: `audit_hostile_A.md` VALID; `blind_reconstruction_A.md` (level 1, another probabilistic proof) VALID | proof on the sheet checked step by step; the counterexample chain computed with 400 digits up to L = 800: E A ≤ 4ρ, E e^A → ∞ | none |
| N185 | **KEEP** | Yes, for every integer α ≥ 1 with the fair-coin condition (ii′); with the literal condition (ii) the last sentence of the conjecture is trivially false; said everywhere | `bernoulli-factory/`: `audit_hostile.md` VALID WITH FIXES (applied); `blind_reconstruction.md` (level 2, complete own proof) VALID WITH FIXES | proof read, no gap; own implementation for α = 2 up to degree 4096: the constant needed for consistency stays bounded, for the plain Bernstein operator it grows | none |
| N204 | **KEEP, TEXT** | Yes: the function M_p of the Gauss space theorem, all n, all p in (1,2), f ≥ 0 | `beckner-cube/`: `audit_hostile.md` VALID; `blind_reconstruction.md`, `_2.md` (level 1) VALID | criterion (Lemma 2) and its three hypotheses derived again; own program: two-point inequality at 400 000 random points for each of 10 values of p, cube inequality for n ≤ 5: no violation | "f ≥ 0" is missing in `our_status`, README row and head line |

All quotations were compared with the sources (authors' preprint of 2005; arXiv:0804.3549, 1403.3945, 0808.1936; the journal version for N204): correct and complete. In no case was the main theorem changed after the checks, except for the small fixes that the audits asked for.

## N166
* The conjecture excludes only rotations, and so does the theorem. No rate is claimed.
* Tried without success: points with infinite angular derivative (β is the unrestricted lower limit, so φ/z maps a full box into the disc); the set β = 1 (null by Lusin–Privalov, since the limits are nontangential at every point); measurability; a lower Lipschitz bound only at almost every point.
* For the final report: N228 (k = 0) is a special case of N166 with the same proof, and both are counted. The README row of N228 says so.

## N167
* The source has no formal question ("we have no simple alternative to offer", "interesting open problems"). A hostile reader could say that the problem was made up. It was not: Shapiro (Contemp. Math. 525, 2010, p. 137; read) writes that the problem of characterizing these maps is, "as far as I know, still open". The paper quotes this, the sheet does not.
* The criterion is a condition on φ itself (angular derivative of modulus < 1 at almost every point where |φ| = 1), so it is a characterization and not a reformulation.
* A risk of priority remains: the paper of Lindström, Miihkinen, Mleczko and Norrbo (2023) can be read only in abstract; I found no free text either. The sheet says this.

## N170
* Strongest objection: on p. 4 the source asks about "such solutions", that is, solutions that become smooth for t > 0. In this class the answer is "yes" by a standard argument, not new; the new theorem is the "no" for weak solutions. The three texts say this.
* Why the label is right: the question has no class; the source itself defines weak solutions (p. 2) and has uniqueness only in a smaller class; the counterexample is a weak solution in exactly this sense (paper, Theorem 1.3(b); hostile audit A; blind reconstruction A). `our_status` and the head line do not say so, and they should.
* Open, and said: solutions that are bounded for t > 0, and the energy class.

## N171
* The solution is the one of Theorem 5.3 of the source. Its independence of the approximation is proved, so the open part of N170 plays no role.

## N174
* A question about a method, so the label rests on a judgement. The hypotheses enter through two analytic steps, and the same supersolution also gives a proof without a process; the sheet says both. The second proof (deleting shells of the path, conditional Hölder inequality) really argues with the process. I would keep "solved" with the words "by a supermartingale" in every list.

## N185
* Later claims: Z. He (10 December, the same theorem, not checked by us) is on the sheet. C. D. Long (12 December) has a weaker theorem (Lipschitz instead of Zygmund, no gain at the end points); it is not needed on the sheet.

## N204
* "All admissible f" on the sheet means f ≥ 0, as in the Gauss space theorem that the question wants to extend. For p = 3/2 the source has the inequality for real-valued f; for other p nothing is claimed for f of variable sign.
