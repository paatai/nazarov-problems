Curated by Paata Ivanisvili

# AUDIT — target `almost-intertwiners-rank-r` (N013, item (c) of the list "Open"; 22 December 2026, PT)

## Object
Unitary operators U₁, U₂, a bounded X, K = XU₁ − U₂X (Nazarov–Volberg 2002, §7, item 1). Structure of X for compact K; an exact criterion for the existence of X with a given commutator of finite rank r; a canonical form for finite rank; necessary conditions; counterexamples to Kapustin's conjecture with X = I. The earlier results on N013 (Kapustin's conjecture is false for every rank ≥ 3; one averaged wave operator without the other) have their own record: `targets/singular-almost-intertwiners/AUDIT.md`.

## Files
- `constructor_A.md`: md5 726c8017fdecf4002d0a8dd0760f6063 (the audited version); now fec4f6f044001aceedb8c614ffbb2b87 with Section 13, *Errata after the audit* (E1–E12: wording, credits, one overclaim).
- `audit_hostile_A.md`: md5 8ac3ab816b7787181445ca5a38d10aed (00:41 PT).
- `blind_statements_A.md` (statements only): md5 a1fecdd81bcaa923d2ab22c7371660d5. `blind_reconstruction_A.md`: md5 ac9430de19ece09712ebd5045ca01275 (00:30 PT).
- `code_A/`, `code_audit_A/`: numerics, evidence only. `code_audit_A/check_sheet_formulas.py` checks the formulas as they are printed on the sheet.

## Verdicts
| Claim | Hostile audit A | Blind reconstruction A (level 1) |
|---|---|---|
| Theorem 1: X = c·J₂*J₁, W₁ − W₂ compact, same rank and Schatten classes as K; W₁, W₂ singular if U₁, U₂ are singular and K ∈ S₁ | VALID | VALID (own proof) |
| Theorem 2: ‖X‖ ≤ 1, XU₁ − U₂X = BA* exists iff there is F with Re F ≥ P[M_A], 4 Re F⁻¹ ≥ P[M_B] | VALID | VALID |
| Theorem 3 (a), Lemma 1: pairs of unitary operators with a difference of rank r | VALID | VALID |
| Theorem 3 (b): X = Y + c·T₂*T₁ | VALID for 1 ≤ r < ∞ (F4) | VALID with C1, C2 |
| Corollary 4: matrix Poisson-A₂ condition; m₁ + m₂ ≤ r on the singular part | VALID | VALID; (a) from an identity |
| Corollary 5: Kapustin's conjecture fails with X = I | VALID | VALID |
| Remark on Clark operators and model spaces (Section 6 of `constructor_A.md`) | correct, also checked numerically | not in the statements file |

The two proofs of Theorem 1 are different. The constructor extends an isometry to a unitary colligation on 𝒢 ⊕ 𝒦 and closes the loop in two ways. The reconstruction works in 𝒢 only: U₁ ⊕ U₂ is isometric on two subspaces of codimension r, and W₁, W₂ are two extensions of these restrictions; for infinite rank it uses polar decompositions. The sheet gives the second proof, because it is shorter. The reconstruction also proves Pearson's theorem in the form that is used.

## Third reading (recorder)
The reconstruction was read completely, with its Appendices A and B: correct. The remark on model spaces was checked again: T = W₁(I − 2𝔞(F₀* + I)⁻¹𝔞*) is a contraction with I − T*T = 𝔞g*g𝔞*, g = 2(F₀* + I)⁻¹. On a reducing subspace on which T is unitary, 𝔞* = 0 and T = W₁, so in L²(Σ) this subspace is zero, and T is completely non-unitary. Its characteristic function is Φ (checked numerically), which is inner if Σ is singular, and W₁, W₂ are unitary perturbations of T of rank r.

## Fixes
F1–F10 of the audit and C1, C2 of the reconstruction concern wording and credits. All are applied: errata E1–E12 at the end of `constructor_A.md`, and the text of the sheet.

*Found while recording:*
- Corollary 4 (b) is in substance a theorem of Kapustin (Zap. Nauchn. Sem. POMI 376 (2010), Theorem 6.1; seen in the original). The audit calls it new for general X; this is corrected in E10 and on the sheet.
- The equality of the norms of the Cauchy transform and of the embedding of K_θ is already in the source (Nazarov–Volberg 2002, §1, (1.1)–(1.4)). The audit quotes only arXiv:1310.4820 for it; that paper has five authors (Lacey, Sawyer, Shen, Uriarte-Tuero, Wick), and the theorem is Theorem 1.10 in version 7 (1.15 in version 5).
- The sheet quoted Theorem 1.1 of Kapustin 2015 for all finite measures. If μ has atoms, one has to assume in addition that the kernel vanishes at the points (ζ, ζ), ζ an atom (example: μ = δ₁, k = 1). The paper `almost-intertwiners-singular` was corrected on 21 December (correction K1 in its `CONFIRM.md`); the sheet is corrected now.

## Known and new
- Known: the coupling space (Adamyan–Arov) and the method of the abstract interpolation problem (Katsnelson–Kheifets–Yuditskii), to which Theorem 2 is close; Lemma 1 and Theorem 3 (a) (matrix form of Clark's theory: Kapustin–Poltoratski 2006, Martin 2013, Liaw–Treil 2019, Liaw–Martin–Treil 2021); Theorem 2 for r = 1 and singular U₁ (from Clark 1972, Aleksandrov 1998 and Baranov–Bessonov–Kapustin 2011, Theorem 2.1); Corollary 4 (b) (Kapustin 2010); Corollary 4 for X = I (Liaw–Treil 2020 for self-adjoint operators; Liaw–Martin–Treil 2021, part (b) for unitary operators).
- New as far as we can tell: Theorem 1; Theorem 2 for r ≥ 2 and its symmetric form for arbitrary unitary operators; Theorem 3 (b); Corollary 5 for the ranks 3, 4, 5. An example with X = I and rank six is in Remark 4.2 of `paper/almost-intertwiners-singular`; there the operators have no eigenvalues and are unitarily equivalent, which is not claimed in Corollary 5.
- Not checked: the complete text of D. Z. Arov, H. Dym, *J-Contractive Matrix Valued Functions and Related Topics* (2008), which contains a matrix theory of isometric inclusions of de Branges spaces and could contain a matrix version of the criterion.

## Not recorded on the sheet
A strengthening of Theorem 1 (`audit_hostile_A.md`, 4.1, statement (4′)): if U₁, U₂ are singular, then for *every* compact K the operators W₁, W₂ can be chosen singular, with (1)–(3) unchanged. The proof uses the theorem of Weyl, von Neumann and Kuroda. The reconstruction does not treat this statement, so it has been read by its author only. It stays off the sheet until a further reader has confirmed it.

## Open
Testing conditions, or other conditions on the spectral measures, for the existence of X when r ≥ 2. Items (a) and (b) of the sheet are not affected.

## Recorded
Sheet N013, Part A (stays partial; literature status PARTIALLY SOLVED), 22 December 2026, 01:14 PT.
