Curated by Paata Ivanisvili

# AUDIT: targets/almost-intertwine-criterion (problem N013)

Status: VERIFIED (29 December 2026, 12:06 PT), as an elementary reformulation of known facts. The status of N013 (partial) does not change.

| Item | File | md5 | Result |
|---|---|---|---|
| Constructor's text, version A | `constructor_A.md` | a792eb0be2f5668c94dbb4fd6fa118a6 | – |
| Hostile audit | `audit_hostile_A.md` | a2a21881f794c09c487e401ffc2ddd9b | Theorem 1 and Corollary 2 VALID; five fixes in the text around them (F1 overclaim, F2 credits, F3 common atoms, F4, F5 wording) |
| Blind reconstruction (from `blind_statements_A.md` only) | `blind_reconstruction_A.md` | a775a4044130ed4966dcc81261895b7a | all statements VALID, own proofs |
| Version 2 with the fixes F1–F5 | `constructor_A_v2.md` | 903808e130df7c608a6112f3967e2119 | theorem and proof unchanged |

Statement: for unitary U₁, U₂ and K = BA* of finite rank, XU₁ − U₂X = K has a bounded solution if and only if sup_nρ(T_n(M_A)T_n(M_B)) < ∞, where T_n are the block Toeplitz matrices of the matrix spectral measures; the least norm m of the solutions satisfies m² ≤ sup_nρ ≤ 4m².

Known: the equivalence with the uniform boundedness of the partial sums S_n (Lin and Sine 1983, Theorem 5; Badea 2002, Theorem 2.3; for the Abel means Rosenblum 1969). The form with matrices is an elementary reformulation. It is on the sheet N013 as part of comment (2) of Part A.

What it does not give: conditions that can be tested. This item stays open on the sheet.

Not audited: `testing_notes_A.md` (notes of the blind reader on testing conditions for matrix measures on separated trees). Nothing from these notes is used on the sheet.
