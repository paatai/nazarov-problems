Curated by Paata Ivanisvili

# AUDIT — target `jacobi-simon-counterpart-3` (problem N149; 22 December 2026, PT)

**Subject.** Nazarov, Peherstorfer, Volberg and Yuditskii (Int. Math. Res. Not. 2005, arXiv:math/0311469) ask, in substance, for a counterpart of Simon's higher-order Szegő conjecture for Jacobi matrices: characterize Λ_A(J) < ∞ by conditions on the coefficients. This target continues `targets/jacobi-simon-counterpart` (Theorems 1–4 of the sheet) and `targets/jacobi-simon-counterpart-2` (Theorems 5–9). It tests the natural candidate, the analogue of Lukic's modified conjecture (Constr. Approx. 38 (2013), Conjecture 1.2): a decomposition of the coefficients into pieces that oscillate at the zeros of A.

## Verdict (05:46 PT): VERIFIED — N149 stays PARTIAL
Notation: A ≥ 0 is a polynomial, μ(x) the multiplicity of x as a zero of A. For a real sequence α → 0, |α_n| < 1, J(α) is the Jacobi matrix (spectrum [−2,2]) of the image under e^{iθ} ↦ 2cos θ of the measure on the circle with Verblunsky coefficients α. Critical points θ_k: the zeros of A(2cos θ)sin²θ, of order 2m_k; so m_k = μ/2 at interior zeros and m = μ(±2)+1 at 0, π. (LJ): Λ_A(J(α)) < ∞ if and only if α = Σβ^{(k)} with (S−e^{−iθ_k})^{m_k}β^{(k)} ∈ ℓ² and β^{(k)} ∈ ℓ^{2m_k+2}.
1. **(LJ) fails in both directions** (Theorem 10 of the sheet; Theorems 1 and 2 of `constructor_A.md`), with explicit sequences: (a) for every A with μ(√2) ≥ 6 and A(−√2) ≠ 0; (b) for every A with μ(1) ≥ 4, μ(2) ≥ 2 and A(−1) ≠ 0. So Lukic's modified conjecture on the circle is false in both directions also for real coefficients, for example with multiplicities 3, 3, 1, 1 at ±π/4, 0, π and with 3, 2, 2, 1 at 0, ±π/3, π.
2. **The corrected condition** (Theorem 11 of the sheet; Theorem 3 of `constructor_A.md`). Let the zeros of A in (−2,2) have multiplicity at most 6 and μ(±2) ≤ 2, and let Σ|α_{n+P}−α_n| < ∞ for some P. Then Λ_A(J(α)) < ∞ if and only if α = Σβ^{(k)} + 𝒩_3(β) + ℓ², with β^{(k)} as in (LJ) and an explicit cubic form 𝒩_3.
3. **When (LJ) is right or wrong in this class** (Theorem 11(a), (b); Corollaries 1 and 2). Right if Σ1/(m_{k_i}+1) ≥ 1 for all triples in 𝒩_3, in particular if all interior multiplicities are at most 4 and A(±2) ≠ 0. Wrong in both directions for every zero 2cos θ_0 of multiplicity 6, θ_0 ∈ πℚ, for which 3θ_0 is not critical, and for multiplicity 4 or 6 together with μ(2) = 2 if 2θ_0 is not critical.

For all real α → 0 the condition in 2 is a conjecture (Conjecture C). The question of the sheet (all J of the class, all A) is not answered completely.

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | ffc2c7d5a1b1d428d22d4e65e5280f51 (audited); 53fdd1a230e770597e8efd4aae4de2db (now) | Theorems 1–3, Corollaries 1, 2, Conjecture C. Since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 8976e35d70f849c161217cd5876bb5c0 | hostile audit, fixes F1–F5, accepted wording |
| `blind_statements_A.md` | c4f32480f9f826931e72f0e6a90bf457 | statements given to the blind reader |
| `blind_reconstruction_A.md` | d3b7cbabb51f4a2a8a0fda1a5734a262 | blind reconstruction, version 3 (05:47 PT) |

`code_A/`, `code_audit_A/`, `code_blind_A/`: exact and numerical checks. The proofs do not depend on them, except that the Taylor coefficients in Lemma 2 of `constructor_A.md` are computed by computer algebra (recomputed in `code_audit_A/exact_families.py`); the blind proof of the same theorem needs no computer.

## Checks
- **Hostile audit A** (05:14–05:46 PT, final version 05:50 PT): Fact 0, Theorems 1–3, all lemmas, Proposition 5, Corollaries 1 and 2 VALID; no proof changes. Lukic's conjecture was compared with its source; the Geronimus relations, the third-order formula and the exact families were derived again; own code. Test with finite sections up to N = 2²¹, without Theorem 6 of the sheet and without the Jacobi side: the functional grows for α and converges for the corrected sequences, with the predicted constants.
- **Blind reconstruction A** (level 1, from the statements only; first version before 05:38 PT): Theorems 1–3, Corollaries 1 and 2 VALID, complete own proofs, no correction of a statement.
- **Third reading** (recorder, who is the author of the hostile audit, after his verdict was on file): version 3 of the blind reconstruction read line by line, no error found.

**The two proofs are different.**
| | constructor | blind reader |
|---|---|---|
| from α to periodic matrices | Theorem 6 of the sheet (sum rule of the source paper) for the matrices J(α) | on the circle, without a sum rule: ∫W_A log\|φ_N\|² is a sum of local terms; Jensen's inequality and semicontinuity of the entropy |
| Theorems 1 and 2 (sheet: Theorem 10) | exact characteristic polynomials for periods 4 and 3 | special case of the general third-order formula |
| the cubic form | normal form of the product of the transfer matrices, with mean one | expansion of the product at the displaced point θ_h*; the terms that only shift the gap cancel |
| the condition (C) | difference operators that vanish to third order | the same idea, with the Chinese remainder theorem |

The sheet follows the constructor for Theorem 10 and mentions the second proof.

## Fixes of the audit
All are listed in `constructor_A.md`, "Errata after the audit", and applied on the sheet: F1 ("in general" false, not for every A with a zero of multiplicity 6), F2 (a condition on α, for matrices with spectrum [−2,2], proved only for bounded variation modulo a period), F3 (credit to Lukic, who foresaw the mechanism; what Yan's preprint proves), F4 (no claim on the form of the condition for higher multiplicities), F5 (rotation and a constant phase).

## Known and new
- *Known.* The failure of sufficiency on the circle: J. Yan, arXiv:2607.26419 (July 2026, unrefereed; automated assistance disclosed by the author), critical points 0, π/2 with multiplicities 3, 3; his sequence is α of item 1(a) up to a rotation and a constant phase. The mechanism: M. Lukic, Comm. Math. Phys. 306 (2011), Theorem 1.1, and the introduction of the 2013 paper, where he doubts his conjecture. (LJ) for α ∈ ℓ⁴: Golinskii–Zlatoš 2007.
- *New as far as we can tell* (three searches on 22 December: constructor; blind reader 05:38–05:46 PT; auditor 05:20–05:45 PT: arXiv, web, works that cite Lukic 2013 and 2016, Breuer–Simon–Zeitouni 2018, Yan 2018 and 2026, Golinskii–Zlatoš 2007, Simon–Zlatoš 2005 and the source): the failure of necessity, on the line and on the circle; the statements for Jacobi matrices; item 1(b); the term 𝒩_3 and items 2 and 3.
- arXiv:2601.12332, which claimed Lukic's conjecture for all multiplicities, was withdrawn by its author in January 2026.

## What stays open
The condition for all α → 0 (Conjecture C), even for one zero of multiplicity 4 at a point other than 0; a formulation in terms of p_n and q_n; multiplicities larger than 6 in (−2,2) or larger than 2 at ±2; matrices with eigenvalues outside [−2,2]; the points (ii) and (iii) of "What remains" on the sheet.

## Not recorded on the sheet (no second check of a complete proof)
- **Multiplicities larger than 6** (`audit_hostile_A.md`, F4): for A = x²(x−√2)⁸ the condition of item 2 is not sufficient, because the gap at the critical energy 0 is shifted. The short proof uses Lemmas 1 and 3 of `constructor_A.md`; the blind reader noticed the same obstruction (remark at the end of 6.1).
- **Complex coefficients on the circle** (`audit_hostile_A.md`, end of Section 5; `blind_reconstruction_A.md`, end of Section 11): with β^{(i)}·conj β^{(j)}·β^{(k)} in 𝒩_3 the same theorem should hold for all symmetric or non-symmetric sets of critical points with m_k ≤ 3. Then Lukic's conjecture would fail in both directions already for two points with multiplicities 3, 2. Both readers have numerical evidence, and the cubic form agrees with the sextic coefficient computed by Yan; the proof is only sketched.

## Disclosures
The constructor once opened the statements file of another target (`jacobi-higher-order-criterion`) by mistake; nothing from it is used. The auditor saw the file name of the blind reconstruction in a folder listing before his verdict was saved, not its content.

## Record
05:55 PT. Sheet N149: progress partial (before and after), literature status PARTIALLY SOLVED (unchanged). New: Theorems 10 and 11 with an outline of the proofs, credits, item (i) of "What remains", the remark on Lukic's doubt and the exact content of Yan's preprint in "Previous results". Openness file `catalog/openness/E2_approx_fourier.md` (P028-Q1), index entry N149. No paper of the project treats this problem so far, so no earlier statement is outdated.
