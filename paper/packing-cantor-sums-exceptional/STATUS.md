Curated by Paata Ivanisvili

# STATUS — paper/packing-cantor-sums-exceptional

Status: DRAFT, paper audit pending

Version 1.0, 29 December 2026, 23:34 PT. "Packing measure of sums of Cantor sets: exceptional sets of dimension zero". 12 pages, 19 references, `amsart`. Problem N191 (F. Nazarov, Y. Peres, P. Shmerkin, arXiv:0905.3850, Section 5). The problem stays PARTIAL. This is a second paper on N191; the first one, `paper/packing-cantor-sums` (final, version 1.2), is not changed.

| File | md5 |
|---|---|
| `main.tex` | `691eb3e314bbb581d44f1eb12f72661a` |
| `main.pdf` (contains a time stamp) | `33c5170aaf0450960b6012ff4a8f26d4` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull or underfull boxes.

## Sources
`targets/packing-cantor-sums-5/`: `constructor_A.md` (md5 f0d7654d…), `audit_hostile_A.md` (d252de59…), `blind_reconstruction_A.md` (d08c01e1…), `second_reader_Fprime.md` (20082b75…). Where the two texts differ, the shorter proof was taken, mostly the one of the blind reconstruction (see `AUDIT.md`).

## What is new
- Theorem 1.1: for a, b < 1/3 (more generally under a separation condition), s < 1, log b/log a irrational, the set of λ > 0 with P^s(C_a + λC_b) = 0 has Hausdorff dimension 0. Known: ≤ s.
- Theorem 1.2: for every a < 1/3 the set of b with d_a + d_b < 1 and P^{d_a+d_b}(C_a + C_b) = 0 has Hausdorff dimension 0. Known: Lebesgue measure 0 (for all a < 1/2).
- Theorem 1.5 (criterion), Theorem 1.6 (algebraic pairs: sparse near-coincidences are rare), Theorem 1.7 (what remains for a given pair).
- Not claimed: positivity for any explicit pair.

## Points that a paper auditor should attack
1. Lemma 3.1: the direct estimate of ∫N_{jk} by S_λ(j,m) (exponents k(n) - k - m'), uniform for λ in compact sets, all j ≥ 0.
2. Lemma 4.2: use of [Sh, Theorem 1.11] for the model of [Sh, Lemma 7.1] with digit probabilities p, (1-p)/2, (1-p)/2; uniformity in y; the transfer from the fundamental domain Y to compact sets (atom of mass p^{l'}).
3. Lemma 4.1(ii): Hochman's Theorem 1.8 gives infinitely many n for b; for a < 1/3 the bound holds for all n, so the same n serve both numbers.
4. Section 6.3: the Borel set E, the sets G_τ, the choice of A before ρ, the loss of the factor j in Lemma 6.3 and why it is harmless for m > A log N; Proposition 6.2 uniform in b ∈ G_τ.
5. Lemma 6.3: monotonicity of F for large k; the number of values of ⌈mα(b)⌉.
6. Lemma 8.2: C_5 does not depend on C_M; the case Rγ = 1.
7. Theorem 1.7, second part: H(n) and the exceptional n.
8. References: page and theorem numbers of [KN], [BG], [Ma], [TT] are quoted from memory; [PSS, Prop. 1.3] was checked only through arXiv:1204.2121, (1.11). [H1, Lemma 4.3] is quoted as in `paper/cantor-sums-algebraic`.

The integrator was the hostile auditor of the target and found Theorem 1.2 in its present form. The two paper auditors should be other readers.
