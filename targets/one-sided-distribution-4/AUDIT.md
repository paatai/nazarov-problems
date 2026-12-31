Curated by Paata Ivanisvili

# Record of the checks: `targets/one-sided-distribution-4` (N130, both conditions in distribution and only on a half-line)

All times are Pacific times, 29 December 2026. Object of the checks: `constructor_A.md`, md5 `fe362b783ddf4223a02c07bb01090f82` (235 lines).

## 1. What was claimed

For f in L²(ℝ) let α_f(a) be the infimum of ∫|f|² over ℝ₋ minus a set of measure at most a, and β_f(b) the same for f̂.

| Name | Claim |
|---|---|
| **Theorem U** | There is an absolute constant C_* such that liminf_{a,b→∞} exp(exp(C_*ab))(α_f(a)+β_f(b)) = 0 implies f = 0 |
| quantitative form (remark in Section 6 of the text) | (1+A_f(M))(1+B_f(M)) ≥ c log M for all M ≥ M(f), if f ≠ 0; A_f(M), B_f(M) are the smallest measures of sets outside of which f, f̂ have norm at most e^{−M} on ℝ₋ |
| **Corollary V** | f = 0 if \|f\| and \|f̂\| are majorized in distribution on ℝ₋ by O(exp(−e^{εt^p})) and O(exp(−e^{εt^q})) with 1/p+1/q < 1 |
| **Theorem R** | If f and f̂ have norm at most e^{−M} on ℝ₋ outside of sets E, Σ with \|E\| ≤ a, \|Σ\| ≤ b, and M ≥ exp(C₁(1+ab)), then f = f₁+h, h without negative frequencies, f₁ of norm at most e^{−M′} on (−∞,−X), X ≤ C₂a, M′ = M exp(−C₁(1+ab)) |

**Not claimed:** questions (a), (b), (c) of the sheet, that is, the factor e^{Cab} and the majorants e^{−Bx^p}.

## 2. Verdicts

| Check | File, md5 | Theorem R | Theorem U | Corollary V |
|---|---|---|---|---|
| Hostile audit | `audit_hostile_U.md` (`n130_U_audit_hostile.md`), md5 `c703987e8c00f3f03f82fb8cb9eda980`, final 22:42 | **VALID** | **VALID**, also the quantitative form | **VALID** |
| Blind reconstruction, level 1 | `blind_reconstruction_U.md` (`n130_U_blind_reconstruction.md`), md5 `049a2c2b7ab398f4d3bd975a79a9221b`, proofs finished 22:59, final version 23:48 (see Section 8) | **PROVED** as stated (with C₂ = 17) | **PROVED** as stated | **PROVED** as stated |
| Third reader (integrator) | this file, Section 4 | no gap in either proof | no gap | no gap |

The auditor did not open the reconstruction, and the blind reader saw only the statements, the sheets N130 and N134 and older targets. The only quoted result that is not a textbook fact is the corona theorem for infinitely many functions with a bound that is a power of 1/δ. The auditor opened Trent's paper (Theorem A). The blind reader quotes Treil and Wick, arXiv:1208.3410, (1.1); I opened this text, and the statement is there with the bound Cδ^{−2} log(1/δ).

## 3. Remarks of the auditor, and where they are carried out

| Remark | Content | Carried out |
|---|---|---|
| I1 (recommended) | State the quantitative form next to Theorem U; add that A(M_k), B(M_k) ≤ C log M_k along a bad sequence | sheet: second part of Theorem U; paper: Theorem 1.2 with a complete proof (Section 6) |
| I2 (optional) | The border case 1/p+1/q = 1 | sheet: Corollary V(2); paper: Corollary 1.3(b), in the form B^{1/p}B′^{1/p′} > C_*, which is I2 after a dilation |
| I3 (cosmetic) | Cite Carleson 1962 and T. Wolff's method | Carleson is cited on the sheet and in the paper. Wolff is not cited, because his method is not used |
| I4 (cosmetic) | t = −∞ is allowed in Proposition 5; 𝒰 may contain points ≥ 0 | not needed: the paper uses the other proof of Theorem R, where the first step starts at −∞ explicitly and all good points are ≤ 0 |

## 4. Third reading (integrator)

I read the constructor's text and the blind reconstruction completely, line by line, and recomputed the constants. I took no part in the checks. No gap. Points that I looked at with special care:

1. *"For every point z".* The mean over the periods L of the harmonic measure of e_L is small at every point z of the half-plane; the set of the good L depends on z. This is exactly the hypothesis of the corona theorem, and nothing stronger is used.
2. *The part of E on the far left.* In the first step the part of E in (−∞, T) with measure c/b may have infinitely many pieces. Only its measure enters.
3. *The number of steps* is at most C(1+ab), because E has measure at least c/b in any two consecutive steps. It does not depend on the number of pieces.
4. *Bounded a_k or b_k.* In the quantitative form a_k = 1+A(M_k) need not tend to infinity. The proof uses only a_k, b_k ≤ log M_k.

**Two proofs of Theorem R.** Both use Nazarov's one-sided combination of translates for all periods in an interval (ℓ, 2ℓ) and glue with the corona theorem. They differ in the rest:

| | Constructor | Blind reader |
|---|---|---|
| form of the corona theorem | for H², by duality | bounded solutions g_L, and the function A = ∫ g_L O_L Φ_L dL |
| good points | points outside of the set where a two-sided maximal function of 1_E is large | points x with \|E ∩ (x−s,x)\| ≤ s/16 for all s > 0 |
| contours | sectors and triangles | vertical lines |
| iteration | f is changed in every step by a function without negative frequencies | f is fixed, only the cut moves |

The paper takes the blind reader's proof of Theorem R, which is shorter, and the constructor's proof that Theorem R implies uniqueness.

## 5. Evidence that is not part of the proofs

The auditor tested the main propositions numerically in a discrete Fourier model (largest eigenvalues); the observed exponents (0.9 to 1) are better than the claimed ones (0.6 and 0.76). A control test shows that the cut must be made at a point where E is sparse. He also compared the theorem with all examples on the sheet; there is no contradiction. The examples show that exp(exp(Cab)) cannot be replaced by e^{Cab} with C < 4π².

## 6. Novelty and credit

Searches of the auditor on 29 December 2026 found no quantitative theorem with exceptional sets for two half-lines. New as far as we can tell: Theorems U and R, Corollary V. To be credited: the question, the theorem on sets of finite measure and the one-sided combination of translates (Nazarov 1993, Section 2.5; I read this section in the author's file); the corona theorem (Carleson; for infinitely many functions Rosenblum, Tolokonnikov, Uchiyama, Trent).

## 7. Status of N130

Proposed: **partial** (strong partial result). The auditor recommends the same. Reasons for and against are in `SHEET_READY.txt` of the integration folder. A second header ("solved") is prepared.

Written by the integrator, 29 December 2026, 23:28 PT.

## 8. Added on 31 December 2026

Until this day the folder had the state of 22:59 PT of the blind reconstruction (md5 `d6027d0065b4cc975ff23cc4fca4fcb2`), which this record describes. The final version (23:48 PT, after one more reading by its author) has the same proofs. It adds what was not opened (Nazarov's paper of 1993 was known to him only from a summary in this repository, and nothing rests on it; the proofs of the corona theorem were not derived again) and Section 7 with four remarks: a bound exp(C/δ) in the corona theorem would not be enough, every power of 1/δ is; the size of the constants; the double exponential comes from the O(1+ab) portions alone; Theorem R is symmetric in f and f̂. The test programs that the hostile audit names are in `code_audit_U/`.
