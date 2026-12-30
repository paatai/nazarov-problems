Curated by Paata Ivanisvili

# Revisions — paper/square-function-direct

## Final version (22 December 2026, 05:53 PT): fixes of the two paper audits

From draft 1, the audited text (`main.tex` md5 c1622ab8d073ffb257bb3296e0a6b90c, 752 lines, 14 pages, 24 references), to the final text (md5 9f276f10134c521d265dbf98b37691e7, 768 lines, 15 pages, 28 references).
Audit 1: ACCEPT WITH FIXES, fatal 0, major 0, minor 10 (M1–M10). Audit 2: ACCEPT WITH FIXES, fatal 0, major 0, minor 8 (m1–m8). All 18 points are applied. No theorem, constant or number of a statement or equation changed. In the proofs three places changed, all of them small: M7 = m7, M8, M9.

"1-M5" is point M5 of audit 1, "2-m6" is point m6 of audit 2.

| Request | Place | Change |
|---|---|---|
| 1-M1, 2-m1 | title, `pdftitle` | "a direct proof for **kernels** of dimension at most one"; before: "for measures of dimension at most one". See below |
| 1-M2, 2-m2 | abstract, last sentence | "the boundedness of the one-dimensional Riesz transform alone implies (i)" (text of audit 1; (i) contains the smoothness that was missing) |
| 2-m2 | abstract | "For s < 1 the proof is short"; before: "takes one page" (2.1–2.4 are needed too) |
| 2-m3 | Section 1.1, before the list | the equivalence of (i)–(iv) is stated for the smooth non-increasing φ of [JNT18]; "Our results hold for all φ as above" |
| 2-m4 | Section 1.1, after the list | the growth condition in (iv) for integers s is needed, but is not repeated in [JNT18, Theorem 1.3] |
| 2-m5 | Section 1.2, after Theorem 1.1 | the kernel with ψ = 1 is enough for 0 < s ≤ 1; so (ii) ⇒ (i) also holds with ψ smooth on [0,∞), as the source writes it |
| 1-M3 | Section 1.2, end | for s = 1 the proof of (iv) ⇒ (i) in [GS19] needs only two derivatives of the kernel |
| 1-M4 | Section 1.3 | [AT15, Theorem 1.4] is for measures with compact support and linear growth and for the integral over all triples |
| 1-M5, 2-m6 (a) | Section 1.4, new paragraph; the sentence on d ≥ 3; the novelty sentence | credit: for Ahlfors–David regular measures a theorem of this kind is due to David and Semmes, and Theorem 1.2 was known in every dimension (Mattila, Melnikov and Verdera, with David and David–Semmes). The first half is from audit 2, the second from audit 1. The novelty sentence has the text of audit 1: "its statement for general measures if d ≥ 3" |
| 2-m6 (b) | Section 1.4, One kernel | second proof for s = 1, d = 2 through the Jones energy, by [AT15, Theorem 1.4] and [GS19]; "Tolsa mentions" in place of "he mentions" |
| 2-m6 (c) | Section 1.4, One kernel | d−1 ≤ s < d: the Riesz kernel alone implies (i), through the energies (Jaye, Nazarov, Reguera and Tolsa; Dąbrowski and Tolsa) |
| 2-m6 (d) | Section 1.4, Other square functions | Chousionis, Garnett, Le and Tolsa for integers s and regular measures |
| 1-M6, 2-m8 | Section 1.5 | the integral is one third of the integral of the symmetrization (text of audit 1, which is more accurate) |
| 1-M7, 2-m7 | Section 2.3 (c) | the BMO condition of the T1 theorem also for the adjoint operator, T*_{K,δ}1 = −T_{K,δ}1 (text of audit 1, which is shorter) |
| 1-M8 | Lemma 2.3 | b > 1; before: b ≥ 1. The lemma is used with b = 2 and b = 4 |
| 1-M9 | proof of Proposition 6.1 | reason for the bound of I₁: the restrictions of ϱ′ and H to (0,∞) are multiples of functions in 𝓗 |
| 1-M10 | Section 8 | title "The case s > 1", neutral text: "In this paper we do not treat the implications …"; before: "As of 22 December 2026 we know of no proof …". See below |
| 1-M5, 2-m6 | bibliography, preamble | new: [CGLT16], [DT26], [JNRT20], [MMV96]; `\usepackage[T1,OT1]{fontenc}` and the macro `\Dabr`, only for the letter ą |

**The title.** Both audits propose the same one, and it is used. The hypothesis 0 < s ≤ 1 concerns the homogeneity of the kernel. The measure only has growth of order s; this bounds its dimension from below, not from above: for s = 1 the area on a square satisfies all hypotheses. In the abstract, too, s is the dimension of the kernels.

**Section 8.** Audit 2 had no objection to the old sentence. The text of audit 1 is used, because proofs for s > 1 are being checked in the target folder at the time of the merge. The paper contains nothing about them. When they are recorded, a reference can be added.

**What was checked during the merge.** The three changed places in the proofs were derived again (M7: K is odd; M8: at b = 1 the two conditions on ϕ contradict each other at ρ; M9: ϱ′ and H restricted to (0,∞) have support in [1/8,8] and bounded C^{N₀} norms, H by the vanishing integral of η_j). The new credits were compared with [JNT18, pp. 2–3], [Tol04, pp. 446–447], [GS19, Theorem 1], arXiv:1401.3382 (Theorem 1.1), arXiv:1602.02821 (Theorem 1.1) and arXiv:2402.08615 (Corollary 1.4), the data of the four new references with a public database. The final PDF was read once from beginning to end.

**Not applied (optional, not part of the order).**

| Patch | Content | State |
|---|---|---|
| `code_audit1/optional_1.diff` | remark after Lemma 5.1: the one-dimensional Riesz transform bounds the square functions of the smooth averages with integral 0, in every dimension | second check done during the merge: statement and proof correct |
| `code_audit2/optional.diff` | Theorem 1.2 with the norm bound CN | proved in `AUDIT_paper_2.md`, Section 2; not checked by a second reader |

A misprint in `AUDIT_paper_2.md`, Section 3, row "Lemma 5.3": the number (5.3) there means (5.4).

## Draft 1 (22 December 2026, 05:02 PT)

First complete version; its sources are listed in `STATUS.md`.

## Dated note, 2026-12-30, 00:56 PT

Inserted at the end of Section 8 ("The case s > 1"): `\emph{Note added on 30 December 2026.} For $1<s<d$ see now the companion papers \emph{Square functions, Riesz transforms and all odd kernels of dimension greater than one} (direct proofs for many pairs) and \emph{From a square function to singular integrals: averages with cancellation in place of energies} (all pairs, by compactness).` From `main.tex` md5 9f276f10134c521d265dbf98b37691e7 to 8769482bb2deb591159ae1dd8000bbb0. Nothing else changed.
