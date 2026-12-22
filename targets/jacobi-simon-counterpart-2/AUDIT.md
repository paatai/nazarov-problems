Curated by Paata Ivanisvili

# AUDIT — target `jacobi-simon-counterpart-2` (problem N149; December 2026, PT)

**Subject.** Nazarov, Peherstorfer, Volberg and Yuditskii (Int. Math. Res. Not. 2005, arXiv:math/0311469) believe that the condition ⟨A(J_0)dj,dj⟩ < ∞, called (r2), should play an important role in a Jacobi counterpart of Simon's higher-order Szegő conjecture. The problem on the sheet: characterize Λ_A(J) < ∞ by (r2) and ℓ^p conditions on dj, or find the condition that has to replace them. This target continues `targets/jacobi-simon-counterpart` (Theorems 1–4 of the sheet: weights with at most double zeros; failure of the expected form for interior zeros of multiplicity ≥ 4).

## Verdict: VERIFIED — N149 stays PARTIAL
Items 1–3: 22 December 2026, 00:31 PT. Items 4 and 5: 22 December 2026, 02:16 PT (extension of the record).
Notation: A ≥ 0 on ℝ is a polynomial, μ(t) the multiplicity of t as a zero of A, μ_± = μ(±2); 𝒥 is the class of half-line Jacobi matrices with spectrum [−2,2] ∪ X, X accumulating only at ±2.
1. **Differences in ℓ²** (Theorem 5 of the sheet; Theorem 1 and Corollary 1 of `constructor_A.md`). If J ∈ 𝒥 and Σ|p_{n+1}−p_n|²+|q_{n+1}−q_n|² < ∞, then Λ_A(J) < ∞ if and only if 2(p_n−1)+q_n ∈ ℓ^{μ_++2} and 2(p_n−1)−q_n ∈ ℓ^{μ_-+2}. For A = (4−x²)^{2k}: dj ∈ ℓ^{2k+2}.
2. **Bounded variation modulo a period** (Theorem 6 of the sheet; Theorem 4 of `constructor_A.md`). An exact condition for every A: a sum over the displacements of the band edges and over the gaps of the local N-periodic matrices.
3. **No exponent** (Theorem 7 of the sheet; Theorems 2 and 5 of `constructor_A.md`). If A vanishes at all 2cos(πl/N), 0 ≤ l ≤ N, and the multiplicities are not all equal, then "(r2) and dj ∈ ℓ^r" characterizes Λ_A(J) < ∞ on 𝒥 for no r. If they are all equal to μ, the condition in the class of 2 is dj ∈ ℓ^{μ+2}.
4. **A zero of multiplicity 4 at 0** (Theorem 8 of the sheet; before: (N1), (N2)). If the only zero of A in [−2,2] is the point 0, with multiplicity 4, and J ∈ 𝒥, then Λ_A(J) < ∞ if and only if p_n−1, q_n ∈ ℓ⁶, q_{n−1}+2q_n+q_{n+1} ∈ ℓ² and p_n+2p_{n+1}+p_{n+2}−4+½q_n² ∈ ℓ². For q = 0: (r2) and dj ∈ ℓ⁶ (this contains Theorem 3 of `constructor_A.md`, the former Theorem 8 of the sheet). For p = 1: (r2) and dj ∈ ℓ⁴. *Only the point 0 is covered, not other interior zeros.*
5. **The circle, critical points 0 and π with multiplicities 2 and 1** (Theorem 9 of the sheet; before: (N3)). For complex Verblunsky coefficients α: ∫(1−cos θ)²(1+cos θ)log w dθ > −∞ if and only if (S−1)²(S+1)α ∈ ℓ², (S−1)α ∈ ℓ⁴, α ∈ ℓ⁶ (Lukic's conditions).

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 2669600b730d0cdb0784d2b82c5e7e5b (audited); dde3ab42d8d810e0675428d8380e2bcc (now) | Theorems 1–5 with proofs. Since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 9f5344d0308f36a4dc4c9c131a233292 | hostile audit, with the fixes F1–F6 and the accepted wording |
| `blind_statements_A.md` | c671f159479643ee8e63186986f6fab7 | statements given to the blind readers |
| `blind_reconstruction_A.md` | 58d7b1cd97ff2bcbf35c6657098f287d | blind reconstruction A, level 1; Theorems 3′, 8.2 and Corollary 8.4 are its additions (N1)–(N3) |
| `blind_reconstruction_B.md` | 92c62ae4de22c4c090dc6a2cb8775074 | blind reconstruction B, level 1, of (N1)–(N3); Theorem A = item 4, Theorem B = item 5 |

`code_audit_A/`, `code_blind_A/`, `code_blind_B/`: numerical and exact checks. The proof of item 4 in the blind file A uses the identity (8.1), which is verified by exact computation; all other proofs can be checked by hand.

## Checks of items 1–3
- **Hostile audit A** (21 December, 23:36 PT, to 22 December, 00:18 PT, when the file was last changed; its header gives a later end): all lemmas, Theorems 1–5 and Corollary 1 VALID, no proof step needed a repair; fixes only in the proposed sheet text, in remarks and in credits. The cited theorems were compared with their sources (Theorem 1.4, formulas (9)–(11) and Corollary 2.3 of the source paper; Denisov 2004; Breuer–Simon–Zeitouni, Theorem 9.1; the Geronimus relations).
- **Blind reconstruction A** (level 1: from the statements and the source paper; 21 December, 23:41 PT; complete proofs of all claims 23:57 PT; final version 22 December): all claims VALID, own complete proofs, no correction of the statements. The reader discloses that he once listed the target folder by mistake and saw file names and sizes only.
- **Third reading** (recorder, who is the author of the hostile audit, after his verdict was on file): Sections 1–6 of the blind reconstruction A were read line by line; no error found.

**The two proofs.** Common: the energy per period of a periodic matrix (Thouless formula and the identity behind the sum rule) and its size in terms of edges and gaps.
| | constructor | blind reader A |
|---|---|---|
| from J to the coefficients | truncations of J, finite sum rule, semicontinuity (Corollary 2.3 of the source) | convergence of the series (Theorem 1.4 of the source) only |
| terms of first order in Theorem 1 | the formula for the sum and for its reflection are averaged; density ½[F_1(p_n,q_n)+F_1(p_{n+1},q_n)] | density symmetric about n, expansion at ((p_n+p_{n+1})/2, q_n); second differences and summation by parts |
| Theorem 5(a) | explicit waves ½j^{−s}cos(πlj/N); effects of second order are small enough | band edges and complex gap parameters are analytic coordinates; exactly one displacement is not zero |

The sheet follows the blind proofs for Theorems 5–7 of the sheet.

## Checks of items 4 and 5: who checked what
| Statement | Proofs | Checked by |
|---|---|---|
| Item 4, q = 0 (N1) | blind A, Theorem 3′ (by hand, Section 7); blind B, Theorem A | recorder: both proofs line by line |
| Item 4, general (N2) | blind A, Theorem 8.2 (local identity (8.1) with a remainder, Lemma 8.3); blind B, Theorem A | recorder: both proofs line by line; (8.1) with own code, exact |
| Item 5, real α, necessity (N3) | blind A, Corollary 8.4 (transfer to the line); blind B, Theorem B (directly on the circle) | recorder: B line by line; Section 8.3 of A not in detail, but a shorter derivation from Theorem 3′ with Steps 1–4 of Section 8 of `constructor_A.md` |
| Item 5, real α, sufficiency | Breuer–Simon–Zeitouni 2018, Theorem 9.1; blind A, 8.3; blind B, 4.4 | published; recorder: B line by line |
| Item 5, complex α, both directions | **blind B only** (4.1–4.4) | **recorder only:** line by line, exact and numerical checks with own code |

- **Blind reconstruction B** (level 1: only the setting and the three claims; 22 December, 01:02 PT, first version 01:29 PT, final 01:52 PT): (N1), (N2), (N3) VALID, complete proofs, no correction. The reader discloses that he once saw the list of file names of the folder.
- **Check of A, Sections 7 and 8.2, by the recorder** (22 December, 00:30 PT): read line by line, no error found; (7.1)–(7.4) recomputed by hand; the interpolation in 7.4, the positivity P_n ≥ c_0M_n, Lemma 8.3, the bound for R_n and the use of condition (iii) checked; the identity (8.1) verified with own code in exact arithmetic at 400 random rational points (`code_audit_A/check_additions.py`).
- **Critical reading of B by the recorder** (22 December, 02:02–02:15 PT): Sections 0–5 were read line by line, all formulas recomputed by hand (Lemmas 1–6, (2.1)–(2.2), (3.1)–(3.4), (4.1)–(4.3), Steps 0–4, the examples 5.2 and 5.3); no error found. The imported statements (Theorem 1.4, Lemma 2.2 and Corollary 2.3 of the source, Theorem 2.6 of Breuer–Simon–Zeitouni) agree with the sources. Own code, written from the text: `code_audit_A/check_blind_B.py`, output `.txt`: Lemma 1 for complex m, Lemma 4, (2.2), (3.3), (3.4) in exact arithmetic; the entries of E+E*, (4.2) and the trace formula for ∫W log w^{[N]} for complex α up to 10^{−14}; the difference in Lemma 5 stays bounded; Lemma 6; nine complex sequences, among them two for which only the third condition fails: Q stays bounded or grows as Theorem B predicts.
- **The two proofs of item 4 are independent and different:** A uses a local identity for the density modulo telescoping terms, up to weight 6, with a positive polynomial of degree 6 and an averaging lemma for the remainder; B uses an exact cubic trace identity for J²−2 and the sign of the cubic terms, after an interpolation inequality.

The sheet follows proof B for Theorems 8 and 9.

## Fixes of the audit
All are listed in `constructor_A.md`, "Errata after the audit". F1 (density in the "Idea"), F2 ("for all large k"), F3 (exceptional configuration in "What remains"), F4 (credits: Kupin 2003, 2004, 2005; Lukic 2013, 2016) and F5 ("for some N ≥ 1", example with N = 1) are applied on the sheet. F6 corrects a remark on the literature that is not on the sheet. Items 4 and 5 needed no fix.

## Known and new
- *Known.* Sufficiency in Corollary 1 (Kupin 2003; 2005, Theorem 3 with Corollary 4); both directions for k = 1 (Kupin 2004, Theorem 0.1); A = 1 (Killip–Simon). On the circle: the analogue of Theorem 1 for one critical point (Lukic 2016, Theorem 1.1); different multiplicities need different exponents (Lukic 2013). Item 5: sufficiency for real α (Breuer–Simon–Zeitouni 2018, Theorem 9.1); equivalence if (S²−1)α ∈ ℓ² (Lukic 2013, Theorem 1.3) or ∈ ℓ³ (Z. Du, arXiv:2312.01323, Theorem 4.19). Item 4 for q = 0 and σ(J) = [−2,2], sufficiency: corollary of Breuer–Simon–Zeitouni.
- *New as far as we can tell.* Theorem 1 for general A, the necessity in Corollary 1 for k ≥ 2, Theorems 2, 4, 5 (two independent searches, 21 and 22 December). Item 4, the necessity in item 5 and the complex case of item 5: three searches on 22 December (blind A from 00:08 PT; blind B 01:40–01:46 PT; recorder 02:07–02:11 PT: arXiv, web, works since 2019 that cite the source, Lukic 2016 and Breuer–Simon–Zeitouni; the list for Lukic 2013 could not be retrieved).
- *A withdrawn claim.* arXiv:2601.12332 (January 2026) announced Lukic's conjecture for all multiplicities, which would contain item 5; its author states that the proofs of Theorem 3.9 and Lemma 4.1 are incorrect, and the conjecture is false in general (J. Yan, arXiv:2607.26419, multiplicities (3,3)). Its Lemma 4.14, on which the necessity rests, fails for a constant sequence.

## What stays open
Characterize Λ_A(J) < ∞ for all J ∈ 𝒥 when A has a zero of multiplicity at least 4 in [−2,2] and is not as in item 4: (i) interior zeros at other points, of multiplicity ≥ 6, or several of them; there (r2) and an ℓ^r condition cannot be the answer apart from the exceptional configuration of (iii); (ii) zeros at ±2 without the assumption on the differences; (iii) the exceptional configuration A(±2) = A(±(x_0²−2)) = 0, for x_0 = 0, ±1 only in the case of equal multiplicities.

## Not recorded (one reader only)
- **(N4)** `audit_hostile_A.md`, Section 7, Proposition E: if A has an interior zero of multiplicity ≥ 4 and "(r2) and dj ∈ ℓ^r" is a characterization, then μ(2) = μ(−2) = r−2 ≥ 4, all interior zeros have multiplicity ≥ 4, and their set is mapped into the zero set of A by x ↦ ±(x²−2). It has been read by its author only. The wording of "What remains" on the sheet is true with and without it.

*Next step for a further search:* the conjecture in `catalog/recheck/sweep2_E2.md`, lead 3, for one zero 2cos θ of multiplicity 4; item 4 is its case θ = π/2.

## Record
Sheet N149: progress partial (before and after), literature status PARTIALLY SOLVED (unchanged).
- 00:31 PT: Theorems 5–8 added. Section "Previous results": Lukic 2013, Theorem 1.3; exact form of Breuer–Simon–Zeitouni, Theorem 9.1; Du, Theorem 4.19; what Kupin 2003/2005 implies for zeros at ±2; slowly varying coefficients (Kaluzhny–Shamis, Last–Lukic, Kreimer–Last–Simon). Credits for Theorems 1, 3 and 4 completed (Safronov 2026; Janas–Simonov 2010 and Lukic 2011; Du, Theorem 5.12).
- 02:16 PT: Theorem 8 replaced by the criterion of item 4 (it contains the old one), Theorem 9 added, outline of the proofs, credits and "What remains" adapted.

Openness file `catalog/openness/E2_approx_fourier.md` (P028-Q1), index entry N149. No earlier paper of the project treats this problem.

**Correction (22 December 2026, 12:44 PT).** The sufficiency in item 5 for complex α is not new: it is stated in Z. Du, arXiv:2312.01323, Corollary 4.26, without further assumptions. New as far as we can tell in item 5 remains the necessity, for real and complex α. The sheet is corrected.
