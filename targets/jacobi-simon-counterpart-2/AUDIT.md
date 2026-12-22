Curated by Paata Ivanisvili

# AUDIT — target `jacobi-simon-counterpart-2` (problem N149; December 2026, PT)

**Subject.** Nazarov, Peherstorfer, Volberg and Yuditskii (Int. Math. Res. Not. 2005, arXiv:math/0311469) believe that the condition ⟨A(J_0)dj,dj⟩ < ∞, called (r2), should play an important role in a Jacobi counterpart of Simon's higher-order Szegő conjecture. The problem on the sheet: characterize Λ_A(J) < ∞ by (r2) and ℓ^p conditions on dj, or find the condition that has to replace them. This target continues `targets/jacobi-simon-counterpart` (Theorems 1–4 of the sheet: weights with at most double zeros; failure of the expected form for interior zeros of multiplicity ≥ 4).

## Verdict (22 December 2026, 00:31 PT): VERIFIED — N149 stays PARTIAL
Notation: A ≥ 0 on ℝ is a polynomial, μ(t) the multiplicity of t as a zero of A, μ_± = μ(±2); 𝒥 is the class of half-line Jacobi matrices with spectrum [−2,2] ∪ X, X accumulating only at ±2.
1. **Differences in ℓ²** (Theorem 1, Corollary 1; Theorem 5 of the sheet). If J ∈ 𝒥 and Σ|p_{n+1}−p_n|²+|q_{n+1}−q_n|² < ∞, then Λ_A(J) < ∞ if and only if 2(p_n−1)+q_n ∈ ℓ^{μ_++2} and 2(p_n−1)−q_n ∈ ℓ^{μ_-+2}. For A = (4−x²)^{2k}: dj ∈ ℓ^{2k+2}.
2. **Bounded variation modulo a period** (Theorem 4; Theorem 6 of the sheet). An exact condition for every A: a sum over the displacements of the band edges and over the gaps of the local N-periodic matrices.
3. **No exponent** (Theorems 2, 5; Theorem 7 of the sheet). If A vanishes at all 2cos(πl/N), 0 ≤ l ≤ N, and the multiplicities are not all equal, then "(r2) and dj ∈ ℓ^r" characterizes Λ_A(J) < ∞ on 𝒥 for no r. If they are all equal to μ, the condition in the class of 2 is dj ∈ ℓ^{μ+2}.
4. **A = x⁴, q = 0, σ(J) = [−2,2]** (Theorem 3; Theorem 8 of the sheet): (r2) and dj ∈ ℓ⁶ imply Λ_A(J) < ∞.

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 2669600b730d0cdb0784d2b82c5e7e5b (audited); 3be8ca0dc1224fd74b48f56c119f4568 (now) | Theorems 1–5 with proofs. Since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 9f5344d0308f36a4dc4c9c131a233292 | hostile audit, with the fixes F1–F6 and the accepted wording |
| `blind_statements_A.md` | c671f159479643ee8e63186986f6fab7 | statements given to the blind reader |
| `blind_reconstruction_A.md` | 58d7b1cd97ff2bcbf35c6657098f287d (final version) | blind reconstruction, level 1, and additional results |

`code_audit_A/`, `code_blind_A/`: numerical and exact checks. No proof of the recorded theorems depends on them.

## Checks
- **Hostile audit A** (21 December, 23:36 PT, to 22 December, 00:18 PT, when the file was last changed; its header gives a later end): all lemmas, Theorems 1–5 and Corollary 1 VALID, no proof step needed a repair; fixes only in the proposed sheet text, in remarks and in credits. The cited theorems were compared with their sources (Theorem 1.4, formulas (9)–(11) and Corollary 2.3 of the source paper; Denisov 2004; Breuer–Simon–Zeitouni, Theorem 9.1; the Geronimus relations).
- **Blind reconstruction A** (level 1: from the statements and the source paper; 21 December, 23:41 PT; complete proofs of all claims 23:57 PT; final version 22 December): all claims VALID, own complete proofs, no correction of the statements. The reader discloses that he once listed the target folder by mistake and saw file names and sizes only.
- **Third reading** (recorder, who is the author of the hostile audit, after his verdict was on file): Sections 1–6 of the blind reconstruction were read line by line; no error found.

**The two proofs.** Common: the energy per period of a periodic matrix (Thouless formula and the identity behind the sum rule) and its size in terms of edges and gaps.
| | constructor | blind reader |
|---|---|---|
| from J to the coefficients | truncations of J, finite sum rule, semicontinuity (Corollary 2.3 of the source) | convergence of the series (Theorem 1.4 of the source) only |
| terms of first order in Theorem 1 | the formula for the sum and for its reflection are averaged; density ½[F_1(p_n,q_n)+F_1(p_{n+1},q_n)] | density symmetric about n, expansion at ((p_n+p_{n+1})/2, q_n); second differences and summation by parts |
| Theorem 5(a) | explicit waves ½j^{−s}cos(πlj/N); effects of second order are small enough | band edges and complex gap parameters are analytic coordinates; exactly one displacement is not zero |
| Theorem 3 | transfer to the circle and Breuer–Simon–Zeitouni | on the line, by an exact identity; stronger statement, see "Not recorded" |

The sheet follows the blind proofs for Theorems 5–7 of the sheet and the constructor's proof for Theorem 8.

## Fixes of the audit
All are listed in `constructor_A.md`, "Errata after the audit". F1 (density in the "Idea"), F2 ("for all large k"), F3 (exceptional configuration in "What remains"), F4 (credits: Kupin 2003, 2004, 2005; Lukic 2013, 2016) and F5 ("for some N ≥ 1", example with N = 1) are applied on the sheet. F6 corrects a remark on the literature that is not on the sheet.

## Known and new
- *Known.* Sufficiency in Corollary 1 (Kupin 2003; 2005, Theorem 3 with Corollary 4); both directions for k = 1 (Kupin 2004, Theorem 0.1); A = 1 (Killip–Simon). On the circle: the analogue of Theorem 1 for one critical point (Lukic 2016, Theorem 1.1); different multiplicities need different exponents (Lukic 2013). Theorem 3 is a corollary of Breuer–Simon–Zeitouni 2018, Theorem 9.1.
- *New as far as we can tell* (two independent searches, 21 and 22 December 2026): Theorem 1 for general A, the necessity in Corollary 1 for k ≥ 2, Theorems 2, 4, 5.

## What stays open
Characterize Λ_A(J) < ∞ for all J ∈ 𝒥 when A has a zero of multiplicity at least 4 in [−2,2]: (i) interior zeros, where (r2) and an ℓ^r condition cannot be the answer apart from the exceptional configuration of (iii); (ii) zeros at ±2 without the assumption on the differences; (iii) the exceptional configuration A(±2) = A(±(x_0²−2)) = 0, for x_0 = 0, ±1 only in the case of equal multiplicities.

## Not recorded: additional results with one check
They are not on the sheet, because the rule asks for a hostile audit *and* an independent reconstruction. The wording of "What remains" on the sheet is true with and without them.
- **(N1)** `blind_reconstruction_A.md`, Theorem 3′: for A = x⁴ and J ∈ 𝒥 with q = 0, Λ_A(J) < ∞ if and only if (r2) holds and dj ∈ ℓ⁶ (no assumption on the spectrum, both directions).
- **(N2)** *ibid.*, Theorem 8.2: let 0 be the only zero of A in [−2,2], with multiplicity 4, and J ∈ 𝒥. Then Λ_A(J) < ∞ if and only if p_n−1, q_n ∈ ℓ⁶, q_{n−1}+2q_n+q_{n+1} ∈ ℓ² and p_n+2p_{n+1}+p_{n+2}−4+½q_n² ∈ ℓ². This would be the first complete answer to N149 for a weight with an interior zero of multiplicity ≥ 4; it has the form that Theorem 3 of the sheet suggests ((r2) with a quadratic correction), and it proves the case A = x⁴ of the conjecture in `catalog/recheck/sweep2_E2.md`, lead 3.
- **(N3)** *ibid.*, Corollary 8.4: on the circle, for real Verblunsky coefficients and critical points 0, π with multiplicities 2, 1, Lukic's conditions are also necessary. Known: sufficiency (Breuer–Simon–Zeitouni), necessity under a priori assumptions (Lukic 2013, Theorem 1.3; Z. Du, arXiv:2312.01323, Theorem 4.19).
- **(N4)** `audit_hostile_A.md`, Section 7, Proposition E: if A has an interior zero of multiplicity ≥ 4 and "(r2) and dj ∈ ℓ^r" is a characterization, then μ(2) = μ(−2) = r−2 ≥ 4, all interior zeros have multiplicity ≥ 4, and their set is mapped into the zero set of A by x ↦ ±(x²−2).

*Check of (N1)–(N3) by the recorder (22 December, 00:30 PT).* Sections 7 and 8.2 were read line by line, no error found: (7.1)–(7.4) recomputed by hand; the interpolation in 7.4, the positivity P_n ≥ c_0M_n, Lemma 8.3, the bound for R_n and the use of condition (iii) checked. The identity (8.1) was verified with own code in exact arithmetic: all coefficients of weight ≤ 6 vanish at 400 random rational points (`code_audit_A/check_additions.py`); H_A grows with the predicted leading term Σq_n⁶/16 when q ∉ ℓ⁶ and settles when (i)–(iii) hold.
For (N3) there is a shorter proof of "only if": Theorem 3′ gives (r2) and dj ∈ ℓ⁶, and Steps 1–4 of Section 8 of `constructor_A.md` turn this into Lukic's conditions. Section 8.3 of the blind file itself was not checked in detail. (N4) has been read by its author only.

*Recommended:* a blind reconstruction of (N1)–(N3) from the statements and a longer literature search. Then (N2) and (N3) can be recorded, and part (i) of "What remains" can be made more precise.

## Record
Sheet N149: progress partial (before and after), literature status PARTIALLY SOLVED (unchanged). Section "Previous results": Lukic 2013, Theorem 1.3; exact form of Breuer–Simon–Zeitouni, Theorem 9.1; Du, Theorem 4.19; what Kupin 2003/2005 implies for zeros at ±2; slowly varying coefficients (Kaluzhny–Shamis, Last–Lukic, Kreimer–Last–Simon). Credits for Theorems 1, 3 and 4 completed (Safronov 2026; Janas–Simonov 2010 and Lukic 2011; Du, Theorem 5.12). Openness file `catalog/openness/E2_approx_fourier.md` (P028-Q1), index entry N149. No earlier paper of the project treats this problem.
