Curated by Paata Ivanisvili

# AUDIT — target `nodal-variance-power` (problems N096, N225; also N091; 29 December 2026, PT)

**Subject.** Var N(f_n) for the number N(f_n) of nodal components of the random spherical harmonic of degree n. Conjecture (Bogomolny, Schmit): n^{2+o(1)}. Before this target: c·n ≤ Var N(f_n) ≤ C·n^{5/2}.

## Verdict: VERIFIED (hostile audit and blind reconstruction passed)

π₄(r) is the probability that a saddle with the value 0 has four arms to the distance r (unit 1/n; Palm law).
1. **Theorem 1.** π₄(r) ≤ Cr^{−a} for some a > 0, for f_n (1 ≤ r ≤ κ₀n) and for the random plane wave (all r ≥ 1).
2. **Theorem 2.** Var N(f_n) ≥ cn^{1+κ} and Var N(R;F) ≥ cR^{1+κ} for some κ > 0.
3. **Theorem 3.** Var N(f_n) ≥ c_ε n^{2−ε}/max{L·π₄(L) : 1 ≤ L ≤ κ₀n}.

*Not claimed:* explicit exponents (the audit: a ≤ 1/4000, κ < 1/20000), the order n², an upper bound, a central limit theorem. The conjecture stays open; the sheets stay "partial".

## Checks

| Claim | Hostile audit, 23:18 to 23:48 | Older text (`older/`), hostile audit 23:05–23:16 | Blind reconstruction |
|---|---|---|---|
| Theorem 1 | VALID | VALID WITH FIXES (F1, F2: two points written out) | **PROVED** at level 2 (00:34, 30 December), with (Q4) quoted; level 1 (until 23:45) gave only partial results |
| Theorem 2 | VALID | VALID, given Theorem 1 | **PROVED** from Theorem 1; sphere at levels 1 and 2, plane at level 2 |
| Theorem 3 | VALID | VALID, one sentence missing (F3) | **PROVED** at level 2; Theorem 1 is used only to fix Y₀ |
| (Q4), number of long nodal arcs (`paper/nodal-domains-bounded`, Theorem 8) | proof read again: VALID | quoted (audited before) | not part of the task |

*Level 2* means: the reader received the plan, the definitions and the statements of the lemmas, and found all proofs himself. He found no false statement in the two input files, some proofs are different (term A7 with a stronger bound; B4 without an exceptional event; non-degeneracy on the sphere by the Mason–Stothers theorem), and he checked the inequalities of the linear algebra and of the graph lemma on random examples. (Q4) was quoted by him; it is Theorem 8 of a paper that has passed two paper audits, and the hostile auditor read its proof again.

No reader found an error or a contradiction. The older text and the text of the constructor are two versions of the same method; they do not count as two independent proofs.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor.md` | 36e687e9b7b96684889c6b1d3a728729 | the audited text (23:22 PT) |
| `errata.md` | ad3cc0e1f37ad17c8b47b4b5a644c549 | one definition made precise ((Q3): marks for fields without a zero at the point) |
| `code/` | | complete proof of (Q4) (excerpt of the paper, 7 pages); an illustration |
| `blind_statements.md` | | statements for the blind reader |
| `audit_hostile.md`, `code_audit/` | d6fc4f04a739c6e93eb700982ad8fa3d | hostile audit, three programs; it also checked `errata.md` (correct) |
| `older/variance_text.md` | 64a87a1786a50cd61ddd936d2e2e2f13 | older text, with repairs in an appendix |
| `older/audit_hostile.md` | 605356fcbde887d25777a33c61fc3cd6 | its audit |
| `blind_reconstruction.md`, `code_blind/` | da0c99f0d15e623e6060c812fa075683 | blind reconstruction, levels 1 and 2, two programs |
| `blind_hints_level2.md` | d361fbf32596d26bdab68b835b195dd6 | what the reader received at level 2: definitions and statements of the lemmas, no proofs |

## Remarks of the audit (all cosmetic), and where they are carried out

C1 (the pair (Γ,σ) takes finitely many values), C2 (compactness of the support), C3 (small n in Lemma 8.2), C4 (credit to Nazarov–Sodin and to Beliaev–McAuley–Muirhead), C5 (size of a and κ). C4 is on the sheet N096 (credit paragraph). C1 to C3 and C5 belong into the paper. The constructor's file is not changed.

## Known and new

Known: the splitting f = αu+δv and the near-critical saddles (Nazarov, Sodin 2020); four-arm saddles in component counts (Beliaev, McAuley, Muirhead 2020, 2022); π₄(r) → 0 for the plane wave, without a rate, and the method of the proof of Theorem 1 (B. Chen, 26 December 2026, not refereed; nothing is quoted from it); exploration of clusters (Aizenman, Kesten, Newman 1987). New as far as the auditors could see: the rate, the uniform version for f_n, the identity with the fifth Hermite polynomial, Theorems 2 and 3. The searches were short.

## Independence

Constructor, two hostile auditors and two blind readers are different automated readers. The integrator read the constructor's text completely as a further reader and found no error.

## Paper

`paper/nodal-four-arms/` (version 1.1, 26 pp., 30 December 2026, FINAL, passed two independent paper audits): Theorems 1.1, 1.2, 1.3 = Theorems 1, 2, 3 of the text, for f_n and for the random plane wave, with complete proofs. C1 to C5 and `errata.md` are built in (C1: Section 4, Application; C2: Section 5.3; C3: Section 8.3; C4: Section 1.4; C5: Section 7.3). (Q4) is quoted from `paper/nodal-domains-bounded`, Theorem 8.
