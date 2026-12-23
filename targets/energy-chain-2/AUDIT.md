Curated by Paata Ivanisvili

# AUDIT — target `energy-chain-2` (N235; second pass; 22 December 2026, PT)

**Question.** F. Nazarov, "Unsolved problems" (web page), problem 7: for u_0' = f − u_0u_1, u_j' = u_{j−1}² − u_ju_{j+1} (j ≥ 1), 0 ≤ f ≤ 1, 0 ≤ u_j(0) ≤ 1, "can one conclude that u_j(t) ≤ 100, say, for all j and for all t". The sheet asks for an absolute constant.

**Claim.** Theorem 1: there is an absolute constant C with sup_{j ≥ 0, t ≥ 0} u_j(t) ≤ C for every measurable f and all such data. Corollary 2: scaling, and the two-sided chain. Proposition 3: on a finite ring every nonnegative solution converges to a constant.

## Files
| File | md5 |
|---|---|
| `constructor_A.md` (04:01 PT) | 38b65aa95ec11266d085a15616fd5f90 |
| `blind_statements_A.md` (level 1) | fe5cda389c3726af65790e014479b16b |
| `blind_statements_A_level2.md` (level 2, not opened by the reader) | 9c072af1de3fe168b171e0f2a93b6495 |
| `audit_hostile_A.md` (saved 04:35 PT) | 08f3613d20568303296cc6770f58ab63 |
| `blind_reconstruction_A.md` (final version, 05:34 PT) | 12fdbbf1c3dd3078b50d51bb35312176 |

`code_A/`, `code_audit_A/`, `code_blind_A/` are evidence, not parts of proofs.

## Verdict (22 December 2026, 05:34 PT): VERIFIED, question answered (yes, absolute constant)
- **Hostile audit A** (04:35 PT): Theorem 1, Proposition 5.1 with Lemmas 6.1, 8.1, 9.1 and Proposition 7.1, Corollary 2, Proposition 3 VALID. No required fixes. An absolute constant answers the question; the value 100 is not proved.
- **Blind reconstruction A** (level 1; proofs complete 05:28 PT, final version 05:34 PT): Theorem 1, Corollary 2 (scaling), Proposition 3 VALID, with complete own proofs. The proof of Theorem 1 is different: a bound CA² for the excess energy (A = supremum of the solution up to a time T_0) by an iteration over levels, then a weighted dissipation bound and the choice of one good scale among I dyadic scales.
- **Third reading** (recorder, also the hostile auditor): the proof of the blind reconstruction was read line by line in the version of 05:28 PT; no gap found. The final version differs from it only in notation and by a section on literature (compared word by word). So there are two independent proofs of Theorem 1.
- The two-sided chain in Corollary 2 was not part of the blind statements. Its proof is a short limiting argument (half-line chains with f = 0, Arzelà–Ascoli, uniqueness by a weighted ℓ² estimate); checked by the hostile audit.

## Errata
None required. Optional: Section 12 of the constructor, "Periodic Volterra and Toda lattices have nonconstant periodic orbits": add "with at least three sites".

## Known and new
- Known: one uniformly convex entropy suffices for a convex scalar conservation law (Panov 1994; De Lellis, Otto, Westdickenberg 2004). The constructor's proof is a quantitative version of the second proof for the discrete chain.
- New as far as we can tell (searches of 22 December 2026 in the constructor's report and in the audit): Theorem 1, the one-scale estimate, both functionals and their inequalities.
- From the first pass (`targets/energy-chain`): existence, u_0 ≤ 3/√2, and the explicit growth bounds; these stay on the sheet.

## Not recorded: an addition of the hostile audit
Section 8 of `audit_hostile_A.md` proves more: with B = ½Σ(−½)^k u_k + Σ2^{−k}(u_k − 1)² one has B' ≤ 1 − fu_0, and hence every window of n sites has energy at most n + Cn^{99/100} at all times. **This has not been checked by a second reader** and is not on the sheet.

## Open
The value 100, or any explicit bound of moderate size. The constants of both proofs are astronomically large; simulations never exceeded about 1.45.

Recorded on the sheet N235 (solved) at 05:34 PT. Paper: `paper/energy-chain` (version 1 has the explicit bounds and calls the question open; version 2, final since 22 December 2026, 07:04 PT, contains the proof of the uniform bound).

**Note (22 December 2026, 22:13 PT).** The addition in Section 8 of `audit_hostile_A.md` has been checked since: the second auditor of `paper/energy-chain`, version 2, read the lemma completely and wrote it up as Proposition 4 and Lemma 10.1 of the paper (energy of n sites at most n + Cn^{99/100}). The text of that section has had no further reader, and Theorem 1 does not depend on it.
