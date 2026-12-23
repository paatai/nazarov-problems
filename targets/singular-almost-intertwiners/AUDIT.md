Curated by Paata Ivanisvili

# AUDIT — target `singular-almost-intertwiners` (N013; sixteenth pass; 21 December 2026, PT)

## Constructor A (delivered 15:20 PT)
`constructor_A.md` (md5 3df0b55655405a8236ed15e35098aa13 at 15:55 PT); `code_A/` (evidence, unless the report says otherwise).

Kapustin's conjecture on finite-rank almost intertwiners of singular unitary operators is false for every rank ≥ 3; an example of rank at most 4 in which the averaged wave operator exists in one direction of time only.

**Launched 15:20–15:30 PT:** hostile audit A (bc-35a5769d) and blind reconstruction A at level 1 (bc-6d96890a; claims in `blind_statements_A.md`). Nothing is recorded before both have passed.

## Hostile audit A (bc-35a5769d; 16:00 PT; `audit_hostile_A.md`, md5 a9217c94d6bc3bd4df51e6d93c480e75)
**Theorems 1 and 2, the Corollary, the Remarks and Proposition 7 VALID; no mathematical fix needed.** The auditor opened the source of the conjecture (Kapustin, Zap. Nauchn. Sem. POMI 376 (2010), Conjecture 1.2; Abel means); the theorem refutes that form too. Fixes F1–F5: credits (Bessonov's formula for the difference of the averages; rank one is known, Kapustin 2005 and
2010) and wording. Supplements: S1, the rank in Theorem 2 is exactly 4; S2, in the first example neither averaged wave operator exists. Recommendation: partial progress, because the question of the source has no fixed target.

## Blind reconstruction A, level 1 (bc-6d96890a; 16:01 PT; `blind_reconstruction_A.md`, md5 05e113415df39e03f65242cc7854435c)
**P1–P4 VALID, each with a complete independent proof** (a gluing theorem for finite "blocks" with zero row and column sums on a product space; for rank 3 an explicit 4-point block, checked in exact arithmetic; the limit along a subsequence is the operator −(9/(2π))U^{−1}). P5: P1–P3 not found in print; rank one known in substance.

## Coordinator's verdict (16:03 PT)
**VERIFIED.** Recorded on N013 as a partial result (half), with literature status PARTIALLY SOLVED instead of UNCLEAR. The supplements S1 and S2 were checked by hand by the coordinator and are on the sheet.

## Theorem S (one-sided averages in rank three, Rajchman measure): coordinator's verdict (2026-12-21 17:48 PT): VERIFIED

Statement: there are a singular probability measure μ on the circle whose Fourier coefficients tend to zero and, for every r ≥ 3, a bounded X on L²(μ) with rank(XU − UX) = r such that the averages of U^(−n)XU^n (future) tend weakly to zero, while those of U^nXU^(−n) (past) do not converge.

- Source: paper audit 2 of `paper/almost-intertwiners-singular`, Section 7. Complete proof: `supplement_S.md` (md5 e6081fac413c2e40a94827d8dd9cefb5).
- Hostile audit S (`audit_hostile_S.md`, md5 f8ce7122610f08d2fe1f495dd36a98f7): VALID, no mathematical fix.
- Blind reconstruction S, level 1 (`blind_reconstruction_S.md`, md5 b91c7da28200db2df71fd7435c364887 at the time of the verdict): S1 and S2 VALID with a different construction (absolutely continuous densities that converge to a singular Rajchman measure, and a pattern of three functions with a one-sided product of Fourier coefficients). It gives a little more: the future converges without averages.
- It answers items (c) and (d) of the list "Open" of the sheet. Recorded on N013 (stays partial).
