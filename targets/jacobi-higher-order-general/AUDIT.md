Curated by Paata Ivanisvili

# AUDIT — target `jacobi-higher-order-general` (problem N149; 22 December 2026, PT)

**Subject.** F. Nazarov, F. Peherstorfer, A. Volberg and P. Yuditskii (Int. Math. Res. Not. 2005, arXiv:math/0311469) ask, in substance, for a counterpart of Simon's higher-order Szegő conjecture for Jacobi matrices: characterize Λ_A(J) < ∞ by conditions on the coefficients. This target continues `targets/jacobi-simon-counterpart`, `-2`, `-3` (Theorems 1–11 of the sheet). It treats zeros of A of multiplicity 4 for ALL J of the class (parts A, `constructor_A.md`, and A2, `constructor_A2.md`, which is stronger for the weights in question), and zeros of every multiplicity under the a priori assumption dj ∈ ℓ⁶ (part A3, `constructor_A3.md`, which uses A2).

## Verdict (22 December 2026; parts A, A2: 09:45 PT, part A3: 12:27 PT): VERIFIED — N149 stays PARTIAL
Notation: A ≥ 0 is a polynomial, 𝒥 the class of half-line Jacobi matrices with spectrum [−2,2] ∪ X, X accumulating only at ±2; x = dj, x_{2n} = 2(p_n−1), x_{2n+1} = q_n; (Sx)_j = x_{j+1}.
1. **The circle, all multiplicities at most 2** (sheet: Theorem 12; Theorem C of `constructor_A2.md`). Lukic's modified form of Simon's conjecture is true for all finite sets of critical points with multiplicities m_k ∈ {1,2} and all complex Verblunsky coefficients: ∫∏(1−cos(θ−θ_k))^{m_k}log w dθ > −∞ if and only if α = Σβ^{(k)} with (S−e^{−iθ_k})^{m_k}β^{(k)} ∈ ℓ², β^{(k)} ∈ ℓ^{2m_k+2}. In particular it is true for the matrices J(α) with spectrum [−2,2] if A(±2) ≠ 0 and all zeros in (−2,2) have multiplicity ≤ 4 (Corollary 1).
2. **The line, zeros in (−2,2) of multiplicity at most 4** (sheet: Theorem 13; Theorems D, D′ and Corollary 2 of `constructor_A2.md`). If A(±2) ≠ 0 and all zeros of A in (−2,2) have multiplicity 2 or 4, at arbitrary points, then for all J ∈ 𝒥 (eigenvalues outside [−2,2] allowed): Λ_A(J) < ∞ if and only if dj ∈ ℓ⁶, b_A(S)(dj−B(dj)) ∈ ℓ², b_2(S)(dj−B(dj)) ∈ ℓ⁴, with an explicit quadratic expression B of finite range. For one zero 2c of multiplicity 4 the condition is written out in p_n, q_n.
3. **Block Jacobi matrices** (sheet: Theorem 14; Theorems A, B of `constructor_A.md`). (a) For small finite perturbations of the free m×m block Jacobi matrix the sum rule functional of the weight x⁴ is comparable to Σ(|X_i|²+|Y_i|²+|Z_i|²+tr S_i³). (b) If the zeros of A in [−2,2] are those of T_m (multiplicity 4) and of U_m (multiplicity 2), the convergence of this sum, formed from the blocks of T_m(J), is the exact condition for all J ∈ 𝒥. These weights are covered by item 2 as well; (b) is a second form of the condition with an independent proof.
4. **A priori ℓ⁶, all multiplicities** (sheet: Theorem 15; Theorems E, F of `constructor_A3.md`). (a) *Circle.* For α ∈ ℓ⁶ (complex), every finite set of critical points and arbitrary multiplicities m_k ≥ 1: ∫∏(1−cos(θ−θ_k))^{m_k}log w dθ > −∞ if and only if ∏_k(S−e^{−iθ_k})^{m_k}α ∈ ℓ² and ∏_{m_k≥2}(S−e^{−iθ_k})^{m_k}α ∈ ℓ⁴; this is equivalent to the decomposition in Lukic's modified conjecture. ℓ⁶ cannot be replaced by ⋂_{p>6}ℓ^p (in general). (b) *Line.* If A(±2) ≠ 0, the zeros of A in (−2,2) have arbitrary multiplicities, and dj ∈ ℓ⁶ (eigenvalues outside [−2,2] allowed): Λ_A(J) < ∞ if and only if b_A(S)(dj−Q(dj)) ∈ ℓ² and b_{≥2}(S)(dj−Q(dj)) ∈ ℓ⁴, with an explicit quadratic expression Q of finite range, which takes into account the derivatives of the symbol at the zeros.
   Also verified, not on the sheet (it is not used there): the inequality for the sixth energy of the defocusing cubic Schrödinger equation (Lemma 4 of `constructor_A3.md`).

## Overlap with earlier theorems of the sheet
| Earlier | Now |
|---|---|
| Theorem 4 (circle, all m_k = 1), Theorem 9 (circle, multiplicities 2, 1 at opposite points) | contained in Theorem 12; one line each on the sheet |
| Theorem 8 (0 the only zero, multiplicity 4) | the case c = 0 of Theorem 13, and m = 1 of Theorem 14(b); the explicit form stays on the sheet |
| Theorem 2 (all zeros double) | contained in Theorem 13 if A(±2) ≠ 0; stays, because it admits double zeros at ±2 |
| Theorem 11(a) (multiplicities ≤ 4 in (−2,2), A(±2) ≠ 0, bounded variation modulo a period) | true for all real α → 0, by Theorem 12 |
| Theorem 1 (dj ∈ ℓ⁴) | contained in Theorem 15(b) if A(±2) ≠ 0; stays, because it admits zeros at ±2 |
| Theorems 12, 13 (multiplicities ≤ 2, respectively ≤ 4) | for α ∈ ℓ⁶, dj ∈ ℓ⁶ contained in Theorem 15; they stay, because they need no a priori assumption |
| Theorem 10(a) with s = 1/6 | gives the sharpness in Theorem 15(a) |
| Theorems 3, 5, 6, 7, 11 | unchanged |

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | c2fbd3816f7d83d7347292151ed3d2e4 (audited); 4eb81a07e93db71306460049afa6683d (now) | Theorems A, B, Corollaries 1–3. Since the audit only the last section, "Errata after the audit", was added |
| `constructor_A2.md` | 05340a309ce51aa41ed3104d154f8ba9 (audited); ba4abe9c352d95628b6307d2c11dd05f (now) | Theorems C, D, D′, Corollaries 1, 2. Since the audit only "Errata after the audit" was added |
| `constructor_A3.md` | d68995861563d503de4b7ddbcae9e5c9 (audited); 60e45af2cbadf2c4ef18ddf4d73855e0 (now) | Theorems E, F, Lemmas 1–4. Since the audit only "Errata after the audit" was added |
| `audit_hostile_A.md` | 0752f58545e1344ab57109e41efa9ea4 | hostile audit of A |
| `audit_hostile_A2.md` | b387db0c29e2824d3166b6814d5a0f08 | hostile audit of A2, fixes F1, F2, accepted wording |
| `audit_hostile_A3.md` | 6a9d6508e22045e662d284e5671014b2 | hostile audit of A3, fixes F1–F6, optional remarks O1–O5, accepted wording |
| `blind_statements_A.md`, `blind_statements_A2.md`, `blind_statements_A3.md` | 5a4305cd118e1656778d878b86a71ca5, 274fc3dc74bef23b8c6ded01dfe9203b, d2716f8dd14e53e27105ecb329c7144a | statements given to the blind readers |
| `blind_reconstruction_A.md` | f3b383afb90ad3481d49ebd3b5437c86 | blind reconstruction of A |
| `blind_reconstruction_A2.md` | 2e26dcea48d19457d7b74e595d439a8a | blind reconstruction of A2 |
| `blind_reconstruction_A3.md` | 1ffcfc8a50b1a4ebaccf0019586fc8dd | blind reconstruction of A3 |

`code_A/`, `code_A2/`, `code_A3/`, `code_audit_A/`, `code_audit_A2/`, `code_audit_A3/`, `code_blind_A/`, `code_blind_A2/`, `code_blind_A3/`: numerical checks. No proof depends on them.

## Checks
- **Hostile audit A** (bc-bada25ea; 08:54–09:25 PT): Theorem A, gauge and local form, Lemmas 6, 7, Theorem B, Corollaries 1–3 VALID; no change required, three optional remarks. Includes an independent proof of a special case (m = 2, q = 0) from Theorem 8 of the sheet.
- **Blind reconstruction A** (bc-3c41b338; level 1; 08:55–09:34 PT): Theorems A, B and the corollaries VALID, own complete proofs, no correction.
- **Hostile audit A2** (09:08–09:40 PT): Theorems C, D, D′, Corollaries 1, 2 and all lemmas VALID; two editorial fixes (credits, one phrase). Attacks: resonances ω_1+ω_4 = ω_2+ω_3 in general position, triples of critical frequencies with sum in πℤ, eigenvalues outside [−2,2], direct minimization. All apparent failures were traced to errors of the test programs or to rounding; they are listed in the report, Section 3.
- **Blind reconstruction A2** (bc-0b761883; level 1; first version 09:30 PT, final 09:35 PT): Theorems C, D, D′, Corollaries 1, 2 VALID, own complete proofs, no correction.
- **Hostile audit A3** (11:57–12:20 PT): Theorems E and F, the sharpness (given Theorem 10(a) of the sheet), Lemmas 1–4, Propositions 1, 2 VALID; six fixes, all on credits or wording. Attacks: which quartic terms are controlled by ℓ⁶, the symbols of the quadratic part of the gradient for unequal multiplicities (from the definition of H_A), the pointwise correction of A2 against Q for multiplicity 6, compatibility of E and F at the critical points 0 and π.
- **Blind reconstruction A3** (bc-0b761883; level 1; first version 12:07 PT, final 12:15 PT): Theorems E, F, the sharpness and the energy inequality VALID, own complete proofs, no correction. It quotes four facts from the same reader's reconstruction of A2 and checks that they do not use m_k ≤ 2.
- **Third reading, A3** (recorder, who is the author of the hostile audits A2 and A3, after his verdict was on file): `blind_reconstruction_A3.md` was read completely; the interpolation exponents, the argument for the sharpness and the identity for the energy were recomputed. No error and no contradiction found.
- **Third reading, A and A2** (the same recorder, after his verdict on A2 was on file): `constructor_A.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md` and `blind_reconstruction_A2.md` were read completely; no error and no contradiction found. The formulas of `constructor_A2.md` were derived again for the audit; those of the other files were not all recomputed.

**The proofs are different.**
| | constructor | blind reader |
|---|---|---|
| Part A, order of the steps | exact relations between the blocks, interpolation, then a pointwise identity for the cubic terms | classes of sequences in ℓ⁶, ℓ³, ℓ²; all identities modulo ℓ² |
| Part A, sign of the cubic terms | identity (7): the term without a sign is absorbed in \|(B+iD)(v+iu)\|² | the Hermitian matrix −2u−ia equals ½qq* up to higher order, q = B±2i(A−I) |
| Part A2, quartic symbol | combinatorial kernel, geometric sums | residues of log 𝔞 |
| Part A2, sextic lower bound | test sequences of length R/ε, limit ε → 0 and then R → ∞ | frozen waves, growth of the transfer matrices in blocks |
| Part A2, the line | splitting x = Γ(α)+r, r near the frequencies 0 and π only; ∇H_A∘Γ is small there | splitting x = G(α)+r, r away from all zeros of A; the mixed cubic term is kept and completed to a square; ℓ² errors by a general lemma |
| Part A3, quartic terms for m_k ≥ 2 | interpolation on ℝ with exponents that depend on the term, sum of the reciprocals 1 | the end points of a discrete interpolation inequality, sum of the reciprocals ≥ 1 |
| Part A3, the line | splitting as in A2, r near 0 and π; Taylor coefficients of the symbol of the quadratic part of the gradient | r away from the zeros of A; explicit formula for this quadratic part as a sum of differences |
| Part A3, sharpness | Theorem 10(a) of the sheet (gaps of periodic matrices) | direct: the sextic mean of the periodic wave is positive, by varying a third wave |
| Part A3, energy inequality | integration by parts and three quadratic forms, constant 0.16 | one completed square, constants 0.28 and 5 |

## Fixes of the audits
All are listed in the "Errata after the audit" of the three constructor files. F1 (credits: Golinskii–Zlatoš, Du, Yan, Piao) and the credit to Damanik–Killip–Simon, Theorem 10.1, and to Missaoui for blocks with weight 1 are on the sheet. F2 and the remark on the constant ⅛ concern the constructor files only.

## Known and new
- *Known.* Theorem 12 for Σm_k ≤ 2 (Simon; Simon–Zlatoš 2005), for α ∈ ℓ⁴ (Golinskii–Zlatoš 2007, Theorem 1.4), for multiplicities 2, 1 at opposite points and real α in one direction (Breuer–Simon–Zeitouni 2018, Theorem 9.1), and in some cases under a priori assumptions (Lukic 2013, Theorem 1.3; Z. Du, arXiv:2312.01323, Theorems 4.19, 4.52, 5.12). The sum rule for block Jacobi matrices with weight 1 (Damanik–Killip–Simon 2010, Theorem 10.1; B. Missaoui, arXiv:2612.15714). The use of T_m(J) (source paper; Damanik–Killip–Simon).
- *New as far as we can tell* (four searches on 22 December, 09:03–09:34 PT: arXiv, web, works that cite the source, Lukic 2013 and 2016, Breuer–Simon–Zeitouni 2018, Yan 2018, Golinskii–Zlatoš 2007, Simon–Zlatoš 2005, Kupin 2005, Damanik–Killip–Simon 2010): Theorem 12 beyond these cases, Theorem 13 beyond Theorems 2 and 8 of the sheet, Theorem 14.
- *Theorem 15, known before.* α ∈ ℓ⁴ (Golinskii–Zlatoš, Theorem 1.4); α ∈ ℓ⁶ with an additional assumption on differences (Lukic 2013, Theorem 1.3; Du, Theorems 4.19, 4.45, 4.49, 4.52, 4.60, 4.68, 5.9, 5.12; Theorem 5.9 is for all even weights with a zero of order ≥ 4 at θ = 0); the equivalence of the two forms of the condition (Lukic 2013, Theorem 2.1; Breuer–Simon–Zeitouni, Theorems 2.1, 2.4); one critical point, in part (Simon–Zlatoš, Theorem 1.4; Yan 2018, Theorem 4; Piao 2026, unrefereed); that the decomposition is not sufficient outside ℓ⁶, with the threshold 1/6 for powers (Yan 2026).
- *Theorem 15, new as far as we can tell* (two further searches on 22 December, 12:02–12:13 PT, by the auditor and by the blind reader independently): part (a) without an assumption on differences for general points and multiplicities; part (b) for multiplicities ≥ 6; the end point 1/6.
- arXiv:2601.12332, which claimed Lukic's conjecture for all multiplicities, is withdrawn; its author states that the proofs of Theorem 3.9 and Lemma 4.1 are incorrect. It was not used.

## What stays open
Real zeros of A ≥ 0 have even multiplicity. For all J ∈ 𝒥 the problem is open exactly for the weights that are covered neither by Theorem 2 nor by Theorem 13:
(i) a zero of multiplicity ≥ 6 in (−2,2); if A(±2) ≠ 0, only for dj ∉ ℓ⁶ (then a cubic correction is needed; for J(α) and multiplicities ≤ 6, ≤ 2 at ±2 the conjectured condition is that of Theorem 11);
(ii) A(2)A(−2) = 0 and some zero in [−2,2] of multiplicity ≥ 4: zeros of multiplicity ≥ 4 at ±2, and mixed cases (multiplicity 4 inside, double zero at ±2). The exceptional configuration of Theorem 3 belongs to (ii). For these weights the condition is known if dj ∈ ℓ⁴ (Theorem 1).
On the circle: critical points of multiplicity ≥ 3 and α ∉ ℓ⁶, where Lukic's condition is false in general (Theorem 10; Yan, arXiv:2607.26419).
One-sided conditions for all these weights follow by comparison (Theorem 14, last paragraph on the sheet).

## Not recorded
- Equality in Lemma 4 of `constructor_A2.md` (the sextic form of frozen waves is exactly 2ΣD_k|ζ_k|⁶): numerically confirmed in both checks, not proved in the files.
- Remark 3 of `audit_hostile_A.md`, Section 7 (a necessary condition for one zero at a zero of T_m): superseded by Theorem 13.
- Remarks O1–O5 of `audit_hostile_A3.md` (a simpler last condition in Theorem 15(b); R needs to be exact only to the order m_ω/2; the explicit condition for A = x⁶; the exponent 6 on the line; a sharper test for the sixth energy). They come from the auditor and have no second check yet. *Update (22 December 2026, 23:18 PT):* O1, O2 and O3 have been checked since then. They are the remark after Theorem 6, condition (8.1) and Corollary 8.2 of version 2 of `paper/jacobi-higher-order-szego-2`; both audits of that version found them correct, with complete proofs. O4 and O5 rest on numerical tests of the auditor only.
- The inequality for the sixth energy (Lemma 4 of `constructor_A3.md`): verified by both checks, not needed for the sheet.

## Outdated statements elsewhere (not changed)
`paper/jacobi-higher-order-szego/main.tex` (md5 46313e319d855798f3564dbb7a6d77b7): lines 211–212, 1078, 1080 call open: general J for one zero of multiplicity 4 at a point different from 0, general α → 0 for this weight, a formulation in p_n and q_n, and eigenvalues outside [−2,2]. For weights with A(±2) ≠ 0 and multiplicities ≤ 4 this is now settled. The sheet says so in its sentence on the paper. `constructor_A.md`, Section 10, "Other weights with zeros of multiplicity 4", is outdated in the same way (see its errata).

After Theorem 15 the same lines of this paper are incomplete also for multiplicities ≥ 6: if A(±2) ≠ 0, the case dj ∈ ℓ⁶ is settled (line 1080 stays correct for α ∉ ℓ⁶).
`paper/jacobi-higher-order-szego-2/main.tex` (md5 8b283bcc60ddac63974eb207359e5f0b, of 11:43 PT; under revision at the time of this record): "What is open", lines 228–234, kind (1) and the last paragraph; and line 214 (credits: Theorem 5.9 of Du is missing). Theorem 15 is planned as a new section of this paper.

## Record
09:45 PT. Sheet N149: progress partial (before and after), literature status PARTIALLY SOLVED (unchanged). New: Theorems 12–14 (stated first), outline of their proofs, credits, new list "What remains"; Theorems 4, 8, 9 shortened; the outline for Theorems 8 and 9 replaced by the one for Theorem 14; two citations made precise as in the paper (Kupin 2003 and 2005; Safronov 2004). Openness file `catalog/openness/E2_approx_fourier.md` (P028-Q1), index entry N149.

12:27 PT, second record. Sheet N149: Theorem 15 added after Theorem 13, with an outline of the proof and credits; changed accordingly: head, introduction of "Our progress", "Previous results" (Du, Theorem 5.9; fifth search), one sentence after Theorem 11, "What remains"; 16 pages. Progress partial and literature status PARTIALLY SOLVED (both unchanged). Openness file `catalog/openness/E2_approx_fourier.md` (P028-Q1), index entry N149.

## Corrections after the record (22 December 2026, 12:44 PT)
- **Credit.** For multiplicities 2, 1 at opposite points the sufficiency (Lukic's conditions imply that the integral is finite) is stated for complex α, without further assumptions, in Z. Du, arXiv:2312.01323, Corollary 4.26. "Real α" in the list "Known" above concerns only Breuer–Simon–Zeitouni. Noticed by paper audit 1 of `paper/jacobi-higher-order-szego-2`; read again at the source for this correction. The other claims of novelty for Theorem 12 do not change. Corrected on the sheet in three places ("Previous results", credits of Theorems 5–9, credits of Theorems 12–14).
- **Wording.** "A quadratic correction of dj is not enough" (sheet, "What remains" (i)) and "a cubic correction is needed" (above, "What stays open" (i)) were not proved. Sheet now: "so terms of degree three have to be taken into account".
- **Papers.** The passages of `paper/jacobi-higher-order-szego/main.tex` listed above under "Outdated statements" now have a dated note (version 1.1). `paper/jacobi-higher-order-szego-2` (version 1, final) mentions Theorem 15 in Section 1.7; version 2 (final since 22 December 2026, 13:54 PT) has the proof in Section 8.
