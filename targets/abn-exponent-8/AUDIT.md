Curated by Paata Ivanisvili

# targets/abn-exponent-8: audit record (problem N131, results of 31 December 2026, version 7c of the sheet)

Levels of a blind reconstruction: 1 = from the statements alone; 2 = also with a list of the main steps. All readers are automated readers. N131 stays **partial**: the inequality kappa(E,Sigma) <= pi|E||Sigma| for all pairs of finite unions (question (A) of the sheet) is open. Notation of the texts: S, T for E, Sigma; Q_T = the Fourier multiplier 1_T; lambda_0 >= lambda_1 >= ... = the eigenvalues of P_SQ_TP_S.

## Part A (A_theorem_A_blind): blind reconstruction of Theorem A of "finite unions are enough"
Theorem A (scales in [T^{-2/5},T^{2/5}]) is a step in the proof of kappa* = kappa_fin; text: `../abn-exponent-7/A_all_sets/ASSEMBLY_FINAL_B.md`, Part I, with its hostile audits there. The blind reading was open in one inequality when version 7b was published.

| Report | Result |
|---|---|
| assembly3_thmA_blind_reconstruction.md (first reader; Parts 1, 2: 30 and 31 December, Part 3: 31 December, 03:40 PT) | Theorem A PROVED, level 2, under (FC): own reductions (Part 2), own proof of the accounting step (Part 3: Theorem B, Proposition 4) |
| thmA_I1_blind_second_reader.md (second reader, 31 December, 03:40 PT) | Theorem A PROVED, level 2, under (FC): the reductions of the first reader checked (one small correction in the iteration), an own proof of the accounting step (Theorem 1, Proposition 2) |

Both proofs of the accounting step give a weaker statement than S4 of the text; it is sufficient. Both readers quote Nazarov's theorem and the published theorem "reductions", (i), and have the hypothesis (FC) with pi; the version with kappa_fin (Theorem K) has two hostile audits and no blind reconstruction.

## Part D (D_determinant): all eigenvalues together
Text: `DETERMINANT_v2.md` = H_D1_reflection.md (audited, md5 d597468da2c2f84779efd75553110ff7) with the fixes F1, C2, C3, C4 of the hostile audit, marked [FIX ...].

| Statement | Hostile audit (reports/D1_audit_hostile.md) | Blind reconstruction (reports/D1_blind_reconstruction.md) |
|---|---|---|
| Theorem 1: for finite unions S, T and an interval J with |J| = |S|: D(S,tT) <= D(J,tT)+o(t^2), t -> oo, where D(S,T) = -log det(1-P_SQ_TP_S) | VALID relative to the reflection theorem; in Lemma 2 the factor is 1+Ct^{-3}, the statement (2.1) was corrected (F1); C2 to C4 are cosmetic | PROVED, level 1, from three facts that were given: simple bounds, the reflection theorem and the gluing statement of `limit_theorem.md` |
| Corollary (D1): D(S,tT) <= (pi^2/8)(|S|t|T|)^2(1+o(1)) for all finite unions, with equality for two intervals | VALID | PROVED, level 1 |

*Source that is used:* the reflection theorem and the estimates of `../abn-exponent-4/R_reflection/limit_theorem.md` (with one hostile audit and a blind reconstruction at level 2 there), and the known asymptotics of D for two intervals. No computer.

*What it does not give.* The exponent of C(S,tT) is the growth rate of the largest factor 1/(1-lambda_0) of the product of all numbers 1/(1-lambda_k). The logarithm of this factor is one term of order t in the sum D, and D is of order t^2. The step from the determinant to this factor is missing. Remark 2 in the text: for finite values of |S||T| the inequality D(S,T) <= D(J,T) with the same T is false in general; only the leading order is claimed.

## Part Q (Q_one_interval): one interval, another short proof
Text: `ONE_INTERVAL_v2.md` = Sections 1 and 2 of exact_flow_C.md (audited, md5 3b66e10e1cc6be76f21d4f86735e2a36) with the fixes 1 to 3 of the hostile audit, and a second proof (Section 3).

**Credit.** The sharp theorem for one interval is Theorem 1.1 of L. D. Abreu and M. Speckbacher, arXiv:2607.19192 (July 2026, unrefereed), the conjecture of Donoho and Stark: two intervals are the extremal case. So the exponent pi for these pairs is not new. The text gives another short proof of the exponent, with an explicit constant and a weight.

| Statement | Hostile audit (reports/exactflow_audit_hostile.md) | Blind reconstruction (reports/exactflow_blind_reconstruction.md) |
|---|---|---|
| Theorem 2: S an interval, T a finite union: int over R minus S of |F|^2 >= int_T |F^|^2 e^{-2 pi|S|u} >= e^{-pi|S||T|}||F||^2 for all F with F^ = 0 outside T | VALID; the auditor wrote out the second proof (finite propagation speed) | PROVED, level 1 |
| 1-lambda_0(S,T) >= e^{-pi|S||T|} if S is a bounded interval and T is measurable with |T| < oo, or the other way round | VALID WITH FIXES: two lines for measurable T were missing; they are in the text [FIX 1] | the case of finite unions; the approximation is in the audit |
| C <= 2e^{pi|E||Sigma|} (Section 4) | follows from the line above | - |

A remark in the working text, that the comb function u_T can take the place of u, is **wrong** for N >= 4 components (counterexample in the audit, Section 2) and was removed [FIX 2]. The Sections 3 to 6 of the working text (conjectures for sets with gaps) are not published here.

## Not proved
- kappa(E,Sigma) <= pi|E||Sigma| for all pairs of finite unions (question (A)); so kappa* = pi is not proved.
- The step from the determinant to its largest factor.
- The inequality 1-lambda_0(S,T) >= e^{-pi|S||T|} for two sets with gaps in general. (If one of them is a union of two intervals of equal length, it follows from the exact inequality of the paper `abn-two-intervals` and Theorem 2 for two intervals.)

## Recorded

31 December 2026, 03:48 PT, commit bced0092e. Entered: sheet N131 (tex and pdf), `problems.yaml` (N131), `catalog/openness/E1_uncertainty.md` (P005-Q1), `PROGRESS.md`, `STATE.md`, `catalog/recheck/LOG.md`, pointer in `targets/abn-exponent-7/STATUS.md`. N131 stays **partial**, literature status STILL OPEN; no count changed.
