Curated by Paata Ivanisvili

# INTEGRATION — target `packing-cantor-sums-5` (N191)

Proposals for the coordinator, 29 December 2026 (PT). None of the central files was edited. N191 keeps `literature_status: STILL OPEN`, `progress: partial`, `result: partial`.

**Form of the paper.** A separate paper, `paper/packing-cantor-sums-exceptional/` ("Packing measure of sums of Cantor sets: exceptional sets of dimension zero", 13 pages, final after two paper audits). Reasons: the first paper `paper/packing-cantor-sums` is final after two audits, its method (transversality) is different, and the new results are self-contained. The first paper is not changed; all its statements stay true.

## (a) `problems.yaml`, N191

**`our_status`** (complete new field):

> verified (passed hostile audit and blind reconstruction) — partial: for every a and almost every b with d_a + d_b < 1 (hence for almost every pair), the sum C_a + C_b has positive packing measure in its dimension (new as far as we can tell, a routine combination of the transversality method of Peres–Solomyak with the packing-measure argument of Peres–Simon–Solomyak). For every a < 1/3 much more is true: the set of all b with d_a + d_b < 1 for which this packing measure is zero has Hausdorff dimension 0 (new as far as we can tell; it contains the b with rational log a/log b, no other element is known). For a, b < 1/3 with d_a + d_b < 1 and irrational log a/log b, the set of all λ > 0 for which C_a + λC_b has zero packing measure in dimension d_a + d_b has Hausdorff dimension 0; known before was dimension at most d_a + d_b (Peres, Simon and Solomyak). Both proofs apply Shmerkin's theorem on L^q dimensions to measures with changed digit probabilities. For every a the packing measure of C_a + C_b is also positive for comeager many b, among them b for which log a/log b is very Liouville. For irrational log a/log b and almost every λ the packing measure of C_a + λC_b is F*λ^(d_b) with one constant F* > 0. By the density theorem for packing measures, the packing measure of C_a + C_b is zero if and only if the lower density of μ_a∗μ_b is infinite at almost every point (standard). There is one computable ratio log a/log b with bounded partial quotients and positive packing measure. On the critical line d_a + d_b = 1 the packing measure is zero for every pair, by the theorem of Eroğlu, so the range printed in the question is negative there; the packing measure is always finite. Open: positivity for an explicitly given pair with irrational log b/log a, e.g. a = 1/4, b = 1/5 or a = 1/8, b = 8^(-golden ratio). For a, b < 1/3 and a ratio of finite type (all algebraic pairs) this is reduced to a bound for the average number of deep near-coincidences with few nonzero digit differences. It is also open whether some pair with irrational ratio and d_a + d_b < 1 has zero packing measure

**`short_title`:** `Packing measure of C_a + λC_b: exceptional λ, and exceptional b at λ = 1, form sets of Hausdorff dimension 0 for a, b < 1/3; open for every explicit pair`

**`papers`:** `packing-cantor-sums-exceptional`, `packing-cantor-sums`. **`target`:** `packing-cantor-sums-5` (before: `packing-cantor-sums-2`).

**`status_refs`:** keep all present entries; add

```yaml
  - label: P. Shmerkin, B. Solomyak, Trans. Amer. Math. Soc. 368 (2016); counterpart for d_a + d_b > 1, C_a + λC_b has positive Lebesgue measure for all λ outside a set of Hausdorff dimension 0
    url: https://arxiv.org/abs/1406.0204
    locator: Theorem E
```

**`keywords`:** add `exceptional sets of projections`, `L^q dimension`, `linear forms in logarithms`, `near-coincidences`.

## (b) `catalog/openness/G_prob_comb.md` (one line for the block of P058-Q4; the time is to be set by the coordinator)

> - 2026-12-29 (PT): sheet N191 revised (items (11)–(13), `targets/packing-cantor-sums-5/AUDIT.md`); literature status unchanged: STILL OPEN. Own results (partial): for a, b < 1/3, d_a + d_b < 1 and irrational log a/log b the set of λ > 0 with P^s(C_a + λC_b) = 0 has Hausdorff dimension 0 (before: ≤ s, Peres–Simon–Solomyak); for every a < 1/3 the set of b with d_a + d_b < 1 and P^{d_a+d_b}(C_a + C_b) = 0 has Hausdorff dimension 0; for a given pair with a ratio of finite type the question is reduced to deep near-coincidences with few nonzero digit differences. No explicit pair is decided. Search of 29 December 2026: no newer paper on the question.

## (c) Sheets N189 and N190

Theorems E and F (F′) do not answer an open point there. Both sheets concern d_a + d_b > 1 (absolute continuity, Lebesgue measure); the new theorems concern d_a + d_b < 1. For d_a + d_b > 1 the statement "exceptional λ have dimension 0" is already on sheet N190 (Shmerkin–Solomyak, Theorem E), and what is open there are pairs with a transcendental number of Shmerkin's exceptional set and the Pisot pairs in part (b). The tilt of the digit probabilities gives nothing there: it needs s < 1. So no change is necessary. One optional cross-reference on N190, part D, consequence (1), after "the set of all null scalings has Hausdorff dimension $0$ \cite[Theorem~E]{ShSo}.":

```latex
(If $d_a+d_b<1$ and $a,b<\frac13$, the same holds for the packing measure of dimension $d_a+d_b$ in place of the Lebesgue measure; see the sheet of problem N191, item~(11).)
```

On N189: no sentence.

## (d) Files created or changed (all paths relative to `integration/n191/`)

- `problems/N191-packing-measure-of-c-a-c-b-in-the-subcritical-ca/problem.tex`, `problem.pdf` (changed; base md5 9ee3bba2…, new md5 in `SHEET_READY.txt`)
- `paper/packing-cantor-sums-exceptional/main.tex`, `main.pdf`, `STATUS.md` (new)
- `targets/packing-cantor-sums-5/`: `AUDIT.md`, `INTEGRATION.md` (new), `constructor_A.md`, `blind_statements_A.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md`, `second_reader_Fprime.md`, `code_audit_A/`, `code_blind_A/` (copies of the records, unchanged)

## (e) Open points and remarks

1. The paper needs two audits by readers who did not take part. The integrator was the hostile auditor and is the author of Theorem F′ (Theorem 1.2 of the paper). List of points to attack: `STATUS.md`.
2. The article of Peres, Simon and Solomyak was not accessible; Proposition 1.3 was checked through arXiv:1204.2121, (1.11).
3. `targets/packing-cantor-sums-4/` of the exchange folder (first text of this problem, cited by the constructor) is not in the repository. It is superseded by this target; the coordinator may add it for the record.
4. Optional later note in the first paper (Section 1, after "we do not know whether it contains any other point"): "For $a<\frac13$ this set has Hausdorff dimension $0$, see [the second paper]." Not done, because the first paper is final.
5. Possible extension, not checked by anybody: the same argument should give, for homogeneous self-similar sets in the plane of dimension s < 1 with strong separation, that the directions with zero packing measure of dimension s of the projection form a set of dimension 0 (with Hochman's theorem in place of the rotation). This would sharpen [PSS] for the self-similar sets of their title. It is outside N191.
