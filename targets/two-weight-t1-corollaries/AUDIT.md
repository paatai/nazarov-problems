Curated by Paata Ivanisvili

# AUDIT — target `two-weight-t1-corollaries` (N017; 21–22 December 2026, PT)

## Object
Three characterizations of two-weight boundedness for p = 2 that follow from Theorem 3.1 of J. Li, C.-Y. Shen, A. Volberg, B. D. Wick, *Two-weight T1 theorem for the Riesz transform*, arXiv:2612.32079v1 (19 December 2026, unrefereed), called (H) below, and two unconditional negative remarks. Problem N017 (Nazarov–Treil–Volberg 2008, §0; Nazarov–Reznikov–Treil–Volberg 2013, §1.1).

## Files
- `constructor_A.md`: md5 6c73b4d44b38070c2fdf6f414520ef4d (21:53 PT, the audited version); now 00bbf6eadfb2fb1558506a2e83b417b5 with Section 15, *Errata after the audit* (E1–E9; credits and wording only).
- `audit_hostile_A.md`: md5 c3dd70e3bc487483cd54adc1cebccc43 (final version 22 December, 00:01 PT; Section 12 is an addendum written after the blind reconstruction had been opened).
- `blind_statements_A.md` (statements only), `blind_reconstruction_A.md`: md5 1ad930a7b42b70261b28ac5a21592363 (21 December, 22:26 PT).
- Checks of the source of (H): `catalog/recheck/sweep2_A.md`, block N017 (first check, 21 December, 20:47 PT; Sections 2–5 re-derived, Sections 6–10 followed); `catalog/recheck/second_check_N017.md`: md5 2d52cfc44e74900178ff423653683322 (second check, 22 December, 00:01 PT; Sections 2–10 and 11.1 re-derived completely). Both: no gap.
- `audit_hostile_C.md`: md5 7628544c14ca0f50eda672b161cd00e7 (22 December 2026; hostile audit of the strengthenings of Section 5 of `audit_hostile_A.md`; Sections 4 and 5, credits and wording, revised after a literature search at 02:02–02:08 PT).
- `blind_reconstruction_C.md`: md5 eb64d44cd76d5796f57f60db7b85cabf (22 December 2026, file time 01:53 PT, the times written in the file are approximate; level 1: only the statements of the three strengthenings and Section 1 of `constructor_A.md` were read before the proofs were written).
- `code_A/`, `code_audit_A/`, `code_blind_A/`, `code_blind_C/`: numerics, evidence only.

## Verdicts
| Claim | Hostile audit A | Blind reconstruction A (level 1) | Depends on (H) |
|---|---|---|---|
| A: non-degenerate smooth kernels, all n: N ∼ 𝒜_2 + tests on p·1_Q, deg p ≤ n | VALID | VALID | upper bound for N only |
| B: n = 1, non-degenerate kernels: N ∼ 𝒜_2 + tests on intervals | VALID | VALID | upper bound for N only |
| C: doubling measures, smooth kernels: N ≤ C(A_2^{1/2} + tests on cubes); equivalence for Stein elliptic kernels | VALID | VALID | upper bound for N only |
| D1: a zero direction ⇒ A_2 not necessary | VALID | VALID (other example) | no |
| D2: tests on p·1_Q do not suffice for general smooth kernels | VALID | VALID (other, simpler example; one kernel for all degrees) | no |
| 𝒜_2 ≤ CN; B_1 ≤ C(𝒜_2+𝒯) for n = 1; B_n ≤ C_ε(𝒜_2+𝒯)+ε‖T_τ‖ for doubling measures | VALID | VALID (own proofs) | no |

**Addition (strengthenings found by hostile audit A, Section 5; second check 22 December 2026).**

| Claim | First proof (audit A, Section 5) | Hostile audit C | Blind reconstruction C (level 1) | Depends on (H) |
|---|---|---|---|---|
| R: n = 1, non-degenerate kernels, first-order bounds: 𝒜_2 ≤ C(C_0,c_0)(𝒯+𝒯^t) | Lemmas R1, R2 | VALID | VALID (other proof) | no |
| A⁺, first part: all n, 𝒜_2 ≤ C(n,C_0,c_0)(B_0+B_0^t) | yes | VALID | VALID (own proof) | no |
| A⁺: N ∼ B_n+B_n^t for non-degenerate k ∈ 𝒦(C_0), all n | yes | VALID | VALID, given Theorem A | upper bound for N only |
| B⁺: n = 1, N ∼ 𝒯+𝒯^t for non-degenerate k ∈ 𝒦(C_0) | yes | VALID | VALID, given Theorem B and R | upper bound for N only |

Fixes required: none in `constructor_A.md` or `audit_hostile_A.md`. Correction of wording: in R and A⁺ the constant is the one-tailed 𝒜_2 (integrals over the complement of the cube); with common atoms the two-sided A_2 is not controlled by any test (σ = w = δ_0).

The blind reader saw only the statement of Theorem 3.1. The one point that he could not check (that 𝒫(Q) is the space of all polynomials of degree ≤ n and that 𝒜_2 is the one-tailed constant if d = n, t ≡ 0) is checked in Section 2 of the hostile audit.

## Fixes
Required by the hostile audit: wording and credits only (its Section 8, items 1–5, and Section 12). Applied as errata E1–E8 at the end of `constructor_A.md` and on the sheet N017.

## Known and new
- Known: (H) (Li–Shen–Volberg–Wick), and the argument for B_1 ≤ C(𝒜_2+𝒯) for the Hilbert kernel (their Section 10); B for the Hilbert transform and for gradient elliptic kernels (Sawyer–Shen–Uriarte-Tuero 2021, Theorem 5); C for the vector of Riesz transforms (Lacey–Wick); C for all smooth kernels was announced in 2023 (Alexis–Sawyer–Uriarte-Tuero) and weakened by a corrigendum in 2024; for doubling measures the passage from polynomials to indicators (Sawyer 2019) and the necessity of A_2 (Lemma 10 of arXiv:2111.06277v4); D1 in substance (Sawyer–Shen–Uriarte-Tuero, arXiv:1310.4484, Remark 1).
- New as far as we can tell: A; B without gradient ellipticity; the conditional proof of C; D2; R for vector-valued kernels whose direction turns; B⁺ for kernels that are not gradient elliptic; A⁺ (its first part is a routine extension).
- Known for the addition: for the Hilbert transform the two local tests alone characterize boundedness (Sawyer and Wick; E. T. Sawyer, arXiv:2302.13920v14, 6 December 2026, Lemma 3 and Corollary 4; automated assistance disclosed by the author); the proof of Lemma 3 uses only sign and size of the kernel, so with the grouping of tails in Step 2 of Lemma 2.1 of the preprint it gives R for every real-valued non-degenerate kernel; 𝒜_2 from the local tests for the vector of Riesz transforms in every dimension (Lemma 2.1 of the preprint); A_2 conditions from tests with larger output: Hytönen, arXiv:1312.0843, Lemma 2.1 (Hilbert transform), Sawyer–Wick, arXiv:2211.01920, Theorem 1(1) (Stein elliptic kernels in ℝⁿ); the T1 theorem for gradient elliptic kernels with A_2 conditions as hypotheses (Sawyer–Shen–Uriarte-Tuero, IMRN 2021, Theorem 5; with the A_2 condition for adjacent intervals only in versions 3–7 of arXiv:2302.13920, not in the later versions). Details: `audit_hostile_C.md`, Section 4. The first record of this addition (02:00 PT) claimed more.

## Addition recorded
Strengthenings of Theorems A and B found by hostile audit A (its Section 5): the term 𝒜_2 is redundant in A and B. Second check passed on 22 December 2026 (hostile audit C and blind reconstruction C); recorded on the sheet N017 as Theorem 1(a), (b) and Theorem 2(i).

## Open
p ≠ 2; tests on indicators in A for n ≥ 2 and arbitrary measures; for n ≥ 2 and non-degenerate kernels other than the Riesz vector, whether the local tests on cubes imply the A_2 conditions; degenerate kernels and arbitrary measures (one Riesz transform); an analogue of the Cotlar–Sadosky criterion; a refereed proof of (H). **Note of 30 December 2026, 02:04 PT:** (H) has a new complete proof now, for all pairs of locally finite measures (it does not rely on results of the preprint but takes several ideas from it; `targets/two-weight-general-kernels/AUDIT.md`; hostile audit and blind reconstruction passed); the statements that depend on (H) are therefore unconditional.

*Addition, 22 December 2026, 11:47 PT.* The third item is answered: for every non-degenerate kernel and every n the one-tailed A_2 conditions follow from the two local tests on cubes (`targets/two-weight-tests-2/AUDIT.md`, Theorem 1, unconditional). By Theorem 3 there the term A_2^{1/2} in the equivalence of Theorem C can be omitted for Stein elliptic kernels; this equivalence stays conditional on (H).

## Recorded
Sheet N017 (partial; literature status PARTIALLY SOLVED), 22 December 2026, 00:05 PT. Addition (R, A⁺, B⁺): 22 December 2026, 01:59 PT; credits corrected 02:08 PT.
