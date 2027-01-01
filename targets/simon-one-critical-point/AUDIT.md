Curated by Paata Ivanisvili

# AUDIT: target `simon-one-critical-point` (problem N149; 29 December 2026, PT)

**Subject.** Nazarov, Peherstorfer, Volberg and Yuditskii (IMRN 2005, arXiv:math/0311469, Appendix) expect that the finiteness of their functional Λ_A(J) has a characterization in the spirit of Simon's higher-order Szegő conjecture on the circle. Before this target the sheet N149 had such a condition for all J only if all zeros of A in [−2,2] are double, or if A(±2) ≠ 0 and all zeros in (−2,2) have multiplicity at most 4. This target treats (a) one critical point of any order on the circle, and regular polygons of critical points with equal multiplicities, (b) Jacobi matrices for weights A whose zeros in [−2,2] are 2 and −2, with equal multiplicity.

## Verdict (29 December 2026, 1:50 PM PT): VERIFIED (hostile audit and blind reconstruction passed)

Audited text: `constructor_A.md`, md5 b3f1553dd0c0452291a3b92a82da1425.

| Claim | Hostile audit (11:25 AM to 12:34 PM PT) | Blind reconstruction, level 1 (11:22 AM to 1:50 PM PT) |
|---|---|---|
| Proposition (coercivity, circle and line) | VALID WITH FIXES F1–F4 | PROVED, other proof (Sections 1–5; 1, 4, 6, 7) |
| Theorem A, N = 1 (Simon's conjecture for one critical point of any order m) | VALID (F4 is detail) | PROVED (Section 5) |
| Theorem A, N ≥ 2 (regular N-gon, equal multiplicities) | VALID WITH FIXES F1, F4 | PROVED (Section 5) |
| Theorem B (zeros of A in [−2,2] exactly ±2, both of multiplicity 2k) | VALID WITH FIXES F1–F5 | PROVED (Section 8) |
| Corollary (spectrum [−2,2], A = (4−x²)^{m−1}U_N^{2m}) | VALID WITH FIXES F1, F6 | PROVED (Section 5), with the same correction for even m |
| Theorem C (A = (x(4−x²))^{2k}, k ≥ 2: the condition is not sufficient) | VALID WITH FIXES F7 | PROVED, other proof (Section 9) |
| Remark (b) (one edge, k ≥ 3) | true; coefficient wrong by the factor 3/2 (E1); proof by the auditor | not in the blind statements |
| Remark (c) (equal multiplicities m ≥ 3: Lukic's condition is right iff the critical points form a regular polygon) | VALID with two short additions (O4) | not in the blind statements |

No claim is false. No hint was used in the blind reconstruction.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | b3f1553dd0c0452291a3b92a82da1425 | the audited text |
| `blind_statements_A.md` | e3fc23562ad32ca65996c0f5c00e2f91 | statements given to the blind reader |
| `audit_hostile_A.md`, `code_audit_A/` | 99a706341c119e8cfa5d788cb68b7cac | hostile audit, Sections 0–12; own Lemmas 1–4; proof of Remark (b) |
| `blind_reconstruction_A.md`, `code_blind_A/` | 180fc9a6fb63d01e0ad39f5dea48e2aa | blind reconstruction; by-product in Section 12 (not integrated) |
| `code_integration/` | see `git log` | own checks of the integrator (six programs with outputs, evidence only): Proposition 8.4 of arXiv:2605.06722; Lemmas 2.3 and 2.6; normalization of the limit energies; Propositions 11.1 and 11.2; Section 12 of the blind reconstruction |

## The two proofs, and which one is in the paper

The paper is `paper/simon-one-critical-point/main.tex` (new, self-contained, 29 pages). The numbers below are those of the paper.

1. *Coercivity.* Constructor: induction on m; Hölder's inequality for one positive measure that does not depend on m, and a localization (with the audit's fixes F1–F4). Blind reader: an abstract coercivity theorem for homogeneous energies that are nonnegative and rigid, a scaling limit, and rigidity from scattering data. **Taken: the blind reconstruction.** Reasons: it needs no base case (the constructor quotes the case m = 1 from papers I and II, on the line with a computer-assisted certificate), circle and line are treated by the same two sections, and the steps with F1 and F4 do not occur. The constructor's proof is described in a remark; it is the only one that gives constants that can be computed in principle.
2. *Formula for H_A with scattering data.* **Taken: Lemma 1 of the hostile audit** (equality, one measure for all A; this is F2). It replaces Lemma 6.1 of the blind reconstruction (only a lower bound) and gives H_A ≥ 0 at the same time.
3. *Theorem A, Theorem B, Corollary.* The passage from finite sequences to α and J is the same in both texts. Taken: the blind text, which contains F5 and F6.
4. *Theorem C.* Constructor: a constant wave (−1)^n and a slow wave, with exact quartic coefficients by computer algebra (audit, 8.1). Blind reader: a slowly varying part of q acts at the interior zero as a gauge potential. **Taken: the blind reconstruction**; no computer algebra, and N(x) → 0 (F7) is automatic.
5. *Remarks (b), (c).* Taken from Section 9 of the hostile audit. The proof of (c) is the constructor's with two additions of the audit; the hostile auditor and the integrator have checked it. The proof of (b) was written by the hostile auditor (the constructor had only a numerical coefficient), and only the integrator has checked it; the paper keeps them apart from the theorems and STATUS.md says so. *(Added on 31 December 2026: both paper auditors derived the two proofs again, every step: correct. In the paper they are Propositions 11.2 (b) and 11.1 (c); it is final since 29 December 2026, 17:53 PT.)*

## Fixes of the hostile audit, and where they are carried out

| Fix | Content | Carried out |
|---|---|---|
| F1 | terms with non-resonant tuples of critical frequencies (N ≥ 2 and the line): the bound for the number of derivatives does not follow | does not occur in the proof that was taken: the sequence is split into pieces with frequencies in small arcs around the critical points, and for these pieces non-resonant terms are 0 (Section 6, term (c)) |
| F2 | proof of the formula for H_A(x) by scattering data and eigenvalues, one measure ϖ_x for all A | Lemma 2.3, complete proof (audit, Lemma 1) |
| F3 | line: two resonance sets Σφ_i ≡ 0 and Σφ_i ≡ π | Section 2.1: forms of type (R) with two resonance sets; Section 4.2 |
| F4 | localization: densities, blocks with neighbours, Lemma 4 of the audit | does not occur in the proof that was taken; Remark 11.3 only describes the idea of the second proof |
| F5 | (r2) for general A: b_*(S) is invertible on ℓ^∞ and on ℓ² | Section 9, Step 0 (Wiener's lemma) |
| F6 | Corollary, even m: the polynomial is not ≥ 0 outside [−2,2]; Λ_A(J(α)) is the integral over [−2,2] | before Corollary 1.3 and in the text after it |
| F7 | Theorem C: the finite pieces must also satisfy N(x) → 0 | automatic in the proof that was taken; written out in Section 10, Step 1 |
| E1 | Remark (b): the coefficient is (3/2)·4^{2k−6}, not 4^{2k−6} | the coefficient is not used; Proposition 11.2 has the auditor's proof, which needs only a lower bound |
| E2, E3 | numerical value for (4−x²)⁴; two omitted cases | not in the paper |
| O1 | arXiv:2605.06722 | Section 1.4, see below |
| O2 | "for N ≥ 3 the same mechanism works", "for k = 2 the condition should be right" | not claimed; A = (2−y)⁴ is named as open in Sections 1.6 and 11.2 |
| O3 | Kupin 2005: sufficient conditions are Theorem 3 and Corollary 4; Section 6.2 asks the question | Section 1.2, after Theorem 1.2 |
| O4 | Remark (c): coset argument, equilateral triangle | Proposition 11.1, Steps 1 and 2 |

## Corrections of statements

- Corollary: for even m the weight (4−x²)^{m−1}U_N(x)^{2m} is negative outside [−2,2]. The statement is correct if Λ_A(J(α)) is understood as the integral over [−2,2] (there is no other spectrum).
- Remark (b): coefficient, see E1; the case k = 2 is open.
- "⇒ is claimed in arXiv:2605.06722" is not enough: the proof there has a gap (next section but one).
- Sheet, end of (ii) in "What remains": the question "If all multiplicities are equal to μ ≥ 4, is '(r2) and dj ∈ ℓ^{μ+2}' the right condition for all J?" has the answer yes for zeros at ±2 only (Theorem B) and no for zeros at 0, ±2 (Theorem C).

## Credits to be added (Section 10.3 of the audit)

Simon (OPUC 1, Section 2.8, m = 1), Simon–Zlatoš 2005 (m = 2; N = 2, m = 1), Golinskii–Zlatoš 2007 (α ∈ ℓ⁴), Lukic 2016 ((S−1)α ∈ ℓ²; test sequences), Yan 2018 (Theorem 4: "⇐" for all m; Lemma 5: orders of vanishing for N = 1), Breuer–Simon–Zeitouni 2018 (interpolation inequality; roots of unity), Du 2023 (N = 2, m = 2 under assumptions), Kupin 2004 (k = 1, compact J − J₀), Kupin 2005 (Theorem 3, Corollary 4; the question in Section 6.2), Nazarov–Peherstorfer–Volberg–Yuditskii (sum rule and semicontinuity), Denisov, Rakhmanov (dj → 0, α → 0), Denisov–Kupin (criterion on the circle), the literature on conserved energies of the cubic Schrödinger and Korteweg–de Vries equations.

## The preprint arXiv:2605.06722 (own check of the integrator, 29 December 2026, 2:47 to 2:55 PM PT)

I read Section 8 in the source of version 1 and in the PDF (the numbers agree). Its Theorem 1.1 is "⇒" for N = 1 and all m; this statement is true (Theorem A). **Proposition 8.4 is false as stated**, for every 2 ≤ k ≤ m. For α_n = a·e^{ian} and M_n = (Δ^{m+1−k}α)_n·ᾱ_n·|α_n|^{2k−2} the product M_n does not depend on n and has the modulus |e^{ia}−1|^{m+1−k}a^{2k} ≈ a^{m+1+k}, while |Δ^mα_n|²+|α_n|^{2m+2} ≈ 2a^{2m+2}; so for small a the inequality fails as N → ∞. For 3 ≤ k ≤ m the exception "not part of the quartic block" plays no role. It also fails for sequences that tend to 0 and satisfy both conclusions of the theorem: α_n = r_ne^{iφ_n}, r_n = n^{−s}, φ_{n+1}−φ_n = r_n, 1/(2m+2) < s ≤ 1/(m+k+1); then the right side is bounded and the left side is not. The step that fails: Hölder's inequality on {0,…,N} with exponents whose reciprocals have the sum (m+1+k)/(2m+2) < 1; the "harmless constant factor" is a power N^{(m+1−k)/(2m+2)}. Theorems 8.5, 8.6 and 9.1 of the preprint use the proposition. Program and output: `code_integration/preprint_prop_8_4.py`, `…_output.txt` (30 cases of the first example, 4 cases of the second one). This confirms Section 10.1 of the hostile audit.

## Numbers

| Target | Paper | Sheet |
|---|---|---|
| Theorem A | Theorem 1.1 | Theorem 16 |
| Theorem B | Theorem 1.2 | Theorem 17 |
| Corollary | Corollary 1.3 | text after Theorem 16 |
| Theorem C | Theorem 1.4 | Theorem 18(a) |
| Proposition (coercivity) | Theorem 1.5 | Theorem 17 (line), outline (circle) |
| Remark (b), k ≥ 3 | Proposition 11.2 | Theorem 18(b) |
| Remark (c) | Proposition 11.1 | Theorem 18(c) |

## Third reading (integrator, 29 December 2026, 2:47 to 4:05 PM PT)

I took no part in the constructor's text or in the checks. I read all three texts and derived every step of the parts that are in the paper again. I found no error in the blind reconstruction and no error in the fixes of the hostile audit. Small additions: the finite-section argument for the perturbation determinant in Lemma 2.3; in Lemma 8.2 the choice η < ϰ²/2; a new proof of the two-sided Geronimus relations (Lemma 2.6), by which H_A(Γ(α)) = ½H_{W_A}(α) no longer needs the half-line sum rule; the coefficient of the third wave in Proposition 11.1 by summation by parts. Credits found in addition: the nonnegative local densities in Section 3 of Nazarov–Peherstorfer–Volberg–Yuditskii (Corollaries 3.3, 3.4) and Theorem 2.3 of Denisov–Kupin, to which the value functions of the blind reconstruction are related.

## Status of N149

Partial. What is open after this target is written on the sheet, section "What remains". The status is decided by the coordinator and by independent readers. All checks were made by automated readers.
