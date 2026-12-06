# AUDIT — target burgers-continuity (P046-Q4, problem N171)

Claim (constructor_A.md, [claimed — audit pending]): Theorem A — for every real u_0 ∈ H^r(𝕋), 0 < r < 1/2 (no L^∞ assumption), the KNS
Theorem 5.3 solution (shown to be the L¹-limit of the smooth Theorem 3.1 solutions, independent of the approximation, Prop. 6) satisfies
u ∈ C([0,∞); H^r) and sup_t [u(t)]_r² ≤ K_r [u_0]_r², K_r = 2^{1+2r} + 3^{1+2r}/(2(1−2r)) + 2^{3+4r}/3. Answer to KNS Remark 1: YES.
Tools: Galilean-boosted L¹-comparison (Lemma 7), Oleinik bound u_x ≤ 1/t, layer-cake split of the Gagliardo seminorm into a rarefaction
half (non-increasing, Prop. 8) and a compression half (subdivision Lemma 9, Theorem 11).

## Hostile audit (+ literature)
- Launched 2026-12-06 12:05 PT; finished 12:37 PT (`audit_hostile.md`). Theorem A **VALID**, no fixes required.
- VALID line by line: Lemmas 1–5, Proposition 6, Lemma 7, (5.1)–(5.2), Proposition 8, Lemma 9, Corollary 10, Theorem 11 (constants), Theorem A(a)–(c).
  Remark 10.4 (extensions: line, W^{r,q}, other dissipations) labelled as sketches, not audited.
- Identification: the limit does not depend on the KNS subsequence, the approximation or p; the open uniqueness question N170 does not affect it.
- Numerics: independent solver, no violations (rough, multi-scale and shock-forming data); constructor's code reproduces all quoted numbers.
- Novelty: Theorem A, Proposition 8, Corollary 10, Theorem 11 NEW AS FAR AS WE CAN TELL; Lemmas 1–5 and Proposition 6(a)–(c) KNOWN.
- Optional: each error term is ≤ ½C(u_0), giving [u(t)]_r² ≤ R(u_0) + K_r C(u_0); A_2 can be made smaller.

## Blind reconstruction (level 2)
- Launched 2026-12-06 12:05 PT (bc-b9af6034…, `blind_reconstruction.md`). Pending.
