Curated by Paata Ivanisvili

# AUDIT — target `two-weight-t1-corollaries` (N017; 21–22 December 2026, PT)

## Object
Three characterizations of two-weight boundedness for p = 2 that follow from Theorem 3.1 of J. Li, C.-Y. Shen, A. Volberg, B. D. Wick, *Two-weight T1 theorem for the Riesz transform*, arXiv:2612.32079v1 (19 December 2026, unrefereed), called (H) below, and two unconditional negative remarks. Problem N017 (Nazarov–Treil–Volberg 2008, §0; Nazarov–Reznikov–Treil–Volberg 2013, §1.1).

## Files
- `constructor_A.md`: md5 6c73b4d44b38070c2fdf6f414520ef4d (21:53 PT, the audited version); now 00bbf6eadfb2fb1558506a2e83b417b5 with Section 15, *Errata after the audit* (E1–E9; credits and wording only).
- `audit_hostile_A.md`: md5 c3dd70e3bc487483cd54adc1cebccc43 (final version 22 December, 00:01 PT; Section 12 is an addendum written after the blind reconstruction had been opened).
- `blind_statements_A.md` (statements only), `blind_reconstruction_A.md`: md5 1ad930a7b42b70261b28ac5a21592363 (21 December, 22:26 PT).
- Checks of the source of (H): `catalog/recheck/sweep2_A.md`, block N017 (first check, 21 December, 20:47 PT; Sections 2–5 re-derived, Sections 6–10 followed); `catalog/recheck/second_check_N017.md`: md5 2d52cfc44e74900178ff423653683322 (second check, 22 December, 00:01 PT; Sections 2–10 and 11.1 re-derived completely). Both: no gap.
- `code_A/`, `code_audit_A/`, `code_blind_A/`: numerics, evidence only.

## Verdicts
| Claim | Hostile audit A | Blind reconstruction A (level 1) | Depends on (H) |
|---|---|---|---|
| A: non-degenerate smooth kernels, all n: N ∼ 𝒜_2 + tests on p·1_Q, deg p ≤ n | VALID | VALID | upper bound for N only |
| B: n = 1, non-degenerate kernels: N ∼ 𝒜_2 + tests on intervals | VALID | VALID | upper bound for N only |
| C: doubling measures, smooth kernels: N ≤ C(A_2^{1/2} + tests on cubes); equivalence for Stein elliptic kernels | VALID | VALID | upper bound for N only |
| D1: a zero direction ⇒ A_2 not necessary | VALID | VALID (other example) | no |
| D2: tests on p·1_Q do not suffice for general smooth kernels | VALID | VALID (other, simpler example; one kernel for all degrees) | no |
| 𝒜_2 ≤ CN; B_1 ≤ C(𝒜_2+𝒯) for n = 1; B_n ≤ C_ε(𝒜_2+𝒯)+ε‖T_τ‖ for doubling measures | VALID | VALID (own proofs) | no |

The blind reader saw only the statement of Theorem 3.1. The one point that he could not check (that 𝒫(Q) is the space of all polynomials of degree ≤ n and that 𝒜_2 is the one-tailed constant if d = n, t ≡ 0) is checked in Section 2 of the hostile audit.

## Fixes
Required by the hostile audit: wording and credits only (its Section 8, items 1–5, and Section 12). Applied as errata E1–E8 at the end of `constructor_A.md` and on the sheet N017.

## Known and new
- Known: (H) (Li–Shen–Volberg–Wick), and the argument for B_1 ≤ C(𝒜_2+𝒯) for the Hilbert kernel (their Section 10); B for the Hilbert transform and for gradient elliptic kernels (Sawyer–Shen–Uriarte-Tuero 2021, Theorem 5); C for the vector of Riesz transforms (Lacey–Wick); C for all smooth kernels was announced in 2023 (Alexis–Sawyer–Uriarte-Tuero) and weakened by a corrigendum in 2024; for doubling measures the passage from polynomials to indicators (Sawyer 2019) and the necessity of A_2 (Lemma 10 of arXiv:2111.06277v4); D1 in substance (Sawyer–Shen–Uriarte-Tuero, arXiv:1310.4484, Remark 1).
- New as far as we can tell: A; B without gradient ellipticity; the conditional proof of C; D2.

## Not recorded on the sheet
Strengthenings found during the hostile audit (its Section 5): A⁺, the term 𝒜_2 in A is redundant; B⁺, N ∼ 𝒯+𝒯^t for n = 1 and all non-degenerate kernels. Second check requested (21 December, 23:48 PT); they stay off the sheet until it has passed.

## Open
p ≠ 2; tests on indicators in A for n ≥ 2 and arbitrary measures; degenerate kernels and arbitrary measures (one Riesz transform); an analogue of the Cotlar–Sadosky criterion; a refereed proof of (H).

## Recorded
Sheet N017 (partial; literature status PARTIALLY SOLVED), 22 December 2026, 00:05 PT.
