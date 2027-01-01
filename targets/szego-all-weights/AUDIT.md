Curated by Paata Ivanisvili

# AUDIT: target `szego-all-weights` (problem N149; 29 December 2026, PT)

**Subject.** Nazarov, Peherstorfer, Volberg and Yuditskii (IMRN 2005, arXiv:math/0311469, Section 6.3) expect that the condition ⟨A(J₀)dj, dj⟩ < ∞ plays an important role in a counterpart of Simon's higher-order Szegő conjecture for Jacobi matrices. This target gives an exact condition on the coefficients for Λ_A(J) < ∞ for every polynomial A ≥ 0 and every J of their class, the list of all A for which the condition is "(r2) and dj ∈ ℓ^r", the new case A = (2−x)⁴, and the analogue on the circle for every weight.

## Verdict: all seven claims are valid, no fatal issue; status "solved" by the panel (3 of 3)

Audited text: `constructor_A.md`, md5 f65642c865493b4994faca8d014317b9. Statements given to the blind readers: `blind_statements_A.md`, md5 7698f8356f60edbf375d64502129ea25.

| Claim | Hostile audit | Blind reconstruction, level 1 (no hints) |
|---|---|---|
| A (minimizers) | VALID | PROVED, other proof (blind 1, Section 2) |
| B (exact condition for every A and all J) | VALID, both directions | PROVED, other proof (blind 1, Section 3) |
| C (one sufficient condition) | VALID WITH FIXES (one count, issue 5) | PROVED (blind 1, Section 5) |
| D (computation, linear part, A = x²) | VALID | PROVED (blind 1, Section 6) |
| D(3′) (the linear part is (r2) also if A(2)A(−2) = 0; not claimed by the constructor) | VALID, no gap, no fix (Section 3.4 of the audit, 21:09 PT) | this is the proof: blind 1, Section 6, D(3); no second proof |
| E (weights with an ℓ^r condition) | VALID, given the quoted theorems of [I] and [III]; it concerns only conditions with one exponent r | PROVED, partly other proof (blind 2, Sections 9–23) |
| F (one zero of multiplicity 4 at an end point) | VALID, given [III, Theorem 1.5(b)] and [II, Lemma 5.2] | PROVED, other proof of the critical step (blind 2, Sections 1–8) |
| G (circle, every weight) | VALID | PROVED (blind 1, Section 4) |

No claim is false, and no hint was used. The auditor and the two blind readers worked independently of each other; the auditor opened blind reconstruction 1 only at the end (21:05 PT), for D(3′), and no verdict on the seven claims changed after that. The auditor made fourteen numerical tests with own programs (`code_audit_A/`), the blind readers made their own tests as well.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | f65642c865493b4994faca8d014317b9 | the audited text, Parts I–IV |
| `blind_statements_A.md` | 7698f8356f60edbf375d64502129ea25 | Claims A–G |
| `blind_reconstruction_1.md` | ece4d8dc994acedec3001de9010d97a3 | Claims A, B, C, D, G: PROVED, level 1 (no hints), 19:46–20:03 PT |
| `blind_reconstruction_2.md`, `code_blind_2/` | d5e3f92b77a19fb2cc44dd146c80feac | Claims E, F: PROVED, level 1 (no hints), finished 20:08 PT |
| `audit_hostile_A.md`, `code_audit_A/` | b70658264775476a8bf1b7ae66827041 | hostile audit |

(In the exchange folder these files have the names `n149_blind_reconstruction_1.md`, `n149_blind_reconstruction_2.md`, `n149_blind_reconstruction_2_code/`, `n149_audit_hostile_A.md`, `n149_audit_code/`.)

## The two proofs, and which one is in the paper

The paper is `paper/szego-all-weights/main.tex` (new). The numbers below are those of the paper.

1. *Claims A, B, C, D (Sections 2–6).* Constructor: Krein's representation of the m-function by its argument ξ; F⁰ and its stripped version are convex in ξ; Boole's identity for the eigenvalue term. Blind reader 1: duality with G(h) = h−1−log h, the step-by-step sum rule from a contour integral, one trial measure for the upper bound, Boole's identity for the next state. **Taken: blind reconstruction 1.** It is shorter, all constants are visible, and it proves more: the linear part of Ψ_A is (r2) for every A (Theorem 1.3); the constructor has this only for A(2)A(−2) ≠ 0.
2. *Claim G (Section 7).* Both proofs have the same idea (convexity of −log(1−|f|²), telescoping). **Taken: blind reconstruction 1**, which also proves the homeomorphism completely. The linear part and the example W = 1−cos θ are the constructor's.
3. *Claim E (Section 8).* Constructor: every zero of A determines r; an interior zero of multiplicity ≥ 4 is excluded by a slowly varying part of dj that acts as a gauge potential. Blind reader 2: the same two ideas, but with periodic matrices and a separate treatment of rational and irrational angles. **Taken: the constructor's proof**, because of Lemma III.6 (Schur functions; all angles at once); the statement on slowly varying waves (Lemma 8.2) and the upper bound for r (Lemma 8.3(ii)) are from blind reconstruction 2, Sections 12–14.
4. *Claim F (Section 9).* **Taken: the constructor's proof** (gradient estimate ‖∇H_A‖² ≤ CH_A, comparison with (4−y²)⁴). Blind reader 2 has a different proof for the critical cubic term (exact formulas for periodic matrices, Sections 1–7 there); it also gives a new proof of [III, Proposition 11.2].

## Status panel: solved, 3 of 3

| Reader | Vote | Report (md5) |
|---|---|---|
| A | solved, 55 to 45 | `catalog/recheck/panel_N149_A.md` (f8cb3e2f87ad8621eb8327b63cf8a8d8) |
| B | solved, 65 to 35 | `catalog/recheck/panel_N149_B.md` (0fa23b48409c24fd0e7656285474c144) |
| C | solved, 70 to 30 | `catalog/recheck/panel_N149_C.md` (484d7194c1acea00d9c9738734afa450) |

It is a judgement call: the source states a belief and no precise conjecture. All three readers made it a condition that the reservation stands next to the label: for many weights, for example (x−√2)⁶ and (2−x)⁴(2+x)², a condition as explicit as Simon's is not known. It is the second sentence of the header of the sheet, and it is in the abstract of the paper. Their other conditions are met as well: the final verdict of the hostile audit agrees with the interim one; D(3′) was read by the auditor; "with one exponent r" stands next to "exactly four kinds of weights"; Yuditskii (arXiv:1505.00972) and the introduction of the printed version of the source are quoted literally; Byrnes, Lindquist, Gusev and Matveev (1995) are credited.

The strongest objection of the readers: the authors had an exact criterion for every A already and still spoke of a counterpart to come, so that they may mean an explicit one. It is on the sheet (Section 3, comparison with the source).

## Fixes of the hostile audit, and where they are carried out

No fatal issue. Issues 1–4 of the audit are to be fixed, 5–9 are cosmetic, 10 is a strengthening. All are carried out.

| Issue | Content | Carried out |
|---|---|---|
| 1 | Claim E excludes only the form "(r2) and dj ∈ ℓ^r" with one exponent r; conditions (r2) and b_i(S)dj ∈ ℓ^(r_i) are not excluded | paper: abstract, text after Theorem 1.5, Section 10, item 1 (with the auditor's scaling heuristic, called "not a proof"); sheet: header, comparison with the source, remark after Theorem 20, "What remains" (i); yaml text |
| 2 | "explicit" is too strong for Ψ_A and g_A; the local criterion of NPVY has to be named next to the main theorem | paper: abstract, text after Theorem 1.2; sheet: header, text after Theorem 19; yaml text |
| 3 | Credit: Georgiou; Byrnes, Lindquist, Gusev, Matveev; Byrnes, Lindquist, McGregor (the recursion on the circle is known as a fast filtering algorithm); Karlsson, Lindquist, Ringh (point masses at zeros of the denominator) | paper: Section 1.5; sheet: credits to Theorems 19–21. The references were checked with Crossref and, for Karlsson–Lindquist–Ringh, with the text on arXiv |
| 4 | Ψ_A and g_A are defined only near the free coefficients | paper: after Theorem 1.2; sheet: Theorem 19(a), "sums over all large n" |
| 5 | Theorem II.12: at most k+1 different zeros, not k | does not occur: Lemma 5.1 uses at most 2k zeros and the moments of order less than 2k |
| 6 | Theorem III.9, Step 4: the measure is carried by [−3,3], not by the spectrum | paper: Section 9.2, lower bound |
| 7 | Prop. II.9(ii), "both matrices have norm ≤ 3" | does not occur: Lemma 4.2 has the direct bound ‖J‖ ≤ 5 |
| 8 | the quotients 0.3–1.5 are only sample values (the infimum of H_A/N_6 is at most 0.0066) | no such numbers in the paper or on the sheet |
| 9 | order of sections in the constructor's text | not relevant |
| 10 | the linear part is (r2) for every A, also if A(2)A(−2) = 0 | paper: Theorem 1.3 and the text after it; sheet: header, comparison, Theorem 19(b), outline |

**Recommendation of the auditor on the status** (Section 5 of the audit): the formulation "exact condition for all weights (algebraic recursion up to an ℓ² error)" is justified; "complete solution" should be used only with this explanation, because the search for ℓ^p-type forms stays open for many weights.

## Remarks of the integrator

- I read the constructor's text and both blind reconstructions completely (a third reading of every proof) and found no error.
- Theorem 1.3 for A(2)A(−2) = 0 has one proof only (blind reconstruction 1, Section 6, D(3)). It was read line by line by the hostile auditor (VALID, no gap), by two readers of the panel (B and C) and by me. All four tested it with own programs for A = (2−x)², I also for A = (4−x²)² (`paper/szego-all-weights/code/check_formulas.py`, `check_linear_part.py`): the error of the linear part, divided by |s−s⁰|, goes to 0 like |s−s⁰|^(1/3).
- Written by the integrator: Lemma 6.4 and the present form of the proof of Corollary 6.5 (the theorem of Laptev, Naboko and Safronov from the local condition), Lemma 8.1(b), the last sentence of (F1), the uniform convergence in Lemma 8.3(iii). A paper auditor should read these places first. *(Added on 31 December 2026: auditor 2 of the paper lists all these places as correct, and auditor 1 derived the lemmas and the corollary again: valid. The paper is final since 29 December 2026, 11:15 PM PT.)*
- Not in the paper: the constructor's formulas (9.4), (9.5) for one double zero, Remark 2 in II.8 (the infimum of Λ_A itself as a potential), and Sections 21–23 of blind reconstruction 2 (proofs without [I, Theorem 2] and [I, Proposition 7.2]).

**31 December 2026, 05:27 PT: the label of N149 goes back from "solved" to "partial" (commit 94675a022).** No claim of this target and no check changes. Two new readers, who applied the stricter rule of 30 December (an earlier objection must be removed by a theorem), voted for "partial", 65:35 each: `catalog/recheck/strict_1231_3.md`, `catalog/recheck/strict_1231_7.md`. The strongest objection of the first panel (section "Status panel" above), that an explicit condition may be meant, was outvoted and not removed. Open: such a condition for all J for many weights, for example (x−√2)⁶ and (2−x)⁴(2+x)².
