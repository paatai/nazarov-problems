Curated by Paata Ivanisvili

# INTEGRATION: target `union-two-spectra-3` (problem N132; 29 December 2026, PT)

Contents: (a) fields for `problems.yaml`; (b) line for `catalog/openness/E1_uncertainty.md`; (c) files; (d) what was not done; (e) changes of the sheet.

**Base of the sheet:** commit 258eb59da, `problem.tex` md5 be5060534218d6921aec78466635f115.

**Deviation from the task.** The task says that the open range is now μ(E) ≤ 1/3. This is true only for pairs with min{M(k),M(−k)} ≤ R for all k ≥ 1. For general pairs it is still μ(E) ≤ 1/2. All texts below say so. The status stays partial.

## (a) Fields for `problems.yaml`, entry N132
`progress: partial`, `result: partial`, `literature_status: STILL OPEN`, `solution_citation` and `target` stay as they are. `papers`: add `zygmund-union-few-scales`. New keywords: `Jensen inequality`, `two-constants theorem`.

`our_status` (complete new field; three places changed: a new passage before the results on Sidon constants, the sentence on the papers, the part "Open"):

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: for two spectra the answer is yes for all sets E of measure larger than 1/2. Let R(Γ) be the largest number of representations of a nonzero integer as a difference of two elements of Γ, and let C(E,Λ) be the best constant in ‖f‖² ≤ C(E,Λ)∫_E|f|² for functions f on the circle with spectrum in Λ. If Λ lies in a union of J sets Γ_j with R(Γ_j) ≤ R, then C(E,Λ) is bounded by a function of J, R and μ(E) for every measurable set E with μ(E) > 1 − 1/J. Equivalently, for every ε > 0 there is δ > 0, depending only on J, R and ε, such that |f| < δ‖f‖ on a set of measure less than 1 − 1/J + ε, for all these spectra and all f ≠ 0. New as far as we can tell for J ≥ 2, with a short self-contained proof on the sheet; J = 1 is Nazarov''s theorem. New on 29 December 2026: let M(k) be the number of representations k = a − b with a ∈ Λ₁, b ∈ Λ₂, and let R(Λ₁), R(Λ₂) ≤ R. For all sets E of positive measure C(E,Λ₁∪Λ₂) is bounded by a function of R, D and μ(E) if the k < 0 with M(k) > R lie in at most D dyadic intervals; there is no condition on the k > 0, and the two sides can be exchanged. This contains all pairs in which one spectrum lies to the left of the other, for example positive and negative frequencies, and all pairs whose nonzero differences of large multiplicity have comparable sizes; there is a version for J sets, in particular for J consecutive blocks. If min{M(k), M(−k)} ≤ R for all k ≥ 1, for example if a + a′ = b + b′ has no solution with a, a′ ∈ Λ₁, b, b′ ∈ Λ₂, there is a bound in terms of R and μ(E) for μ(E) > 1/3; for general pairs the threshold is still 1/2. Also new: properties of the families of functions that a counterexample would produce, and pairs of sets with R = 1 between which multipliers with small Fourier coefficients do not act almost compactly, which closes one way to a proof and is no evidence for a negative answer. New as far as we can tell; the closest older result is a theorem of Fournier (1973) for Hadamard gaps, where the first frequencies are excluded in dependence on E. Also new on 29 December 2026: for all sets E of positive measure C(E,Λ) is bounded by a function of S, k and μ(E) if Λ is a union of k sets with Sidon constants at most S (in the sense of harmonic analysis: Σ|f̂(n)| ≤ S‖f‖_∞), without any condition on R; and also by a function of k, R, a and μ(E) if Λ is a union of k sets Λ_j with R(Λ_j) ≤ R and ‖f‖_q ≤ aq‖f‖₂ for all even q (for unions of any bounded number of sets this second statement contains the first one; it is a by-product of the blind reconstruction and was checked by both paper audits). For every union of k sets with R(Λ_j) ≤ R there is such a bound if E is not rough, that is, if E lies in a fixed class of sets whose indicators can be approximated in every L^q by trigonometric polynomials φ with a bound for the L^q norm of Σ|φ̂(r)|e^(2πirx); one class contains all Boolean combinations of boundedly many dilates of arcs, another one all level sets {Re g > s} of polynomials g with bounded Sidon constant of the spectrum. The bounds are not explicit. New as far as we can tell; for each single set E finiteness was known (Bonami, Mikheev, Hare). For all sets E of positive measure a bound in terms of μ(E) was proved before if Λ lies in finitely many translates of one set Γ with R(Γ) ≤ R, uniformly in the translations; for anchored unions, including any two lacunary sequences; for every union if E is made of at most k arcs, uniformly in the spectra; and for spectra with few digits: if all elements of Λ have at most d nonzero digits, of size at most D, with respect to integers N_j with N_(j+1) ≥ (2D+2)N_j and log(N_(j+1)/N_j) ≥ κ₀ j^(d+κ), where κ₀, κ > 0, then C(E,Λ) is bounded by a function of d, D, κ₀, κ and μ(E), without any condition on R(Λ). There are unions of a lacunary sequence and a set with R = 1, built from graphs without 4-cycles, that cannot be split into clusters with bounded R and bounded interaction; so the cluster method behind the results on translates and anchored unions does not reach all unions. By the second of the new statements these unions satisfy one uniform bound if the lacunary sequence grows by factors of at least 3 (added when the paper was written, checked by both paper audits). The tool for spectra with few digits is a small-ball estimate that does not depend on the dimension: P(|f| ≤ ε) ≤ Cε^c for L²-normalized trigonometric polynomials f on 𝕋ⁿ with at most d active variables, of degree at most D, in every monomial, where C and c depend only on d and D. New as far as we can tell in this generality; with a power of 1/log(1/ε) in place of ε^c it follows from the inequality of Carbery and Wright (2001), and for linear sums it is due to Ullrich (1988) and Favorov (1998). The weak and the strong form of the question are equivalent; they are also equivalent to a uniform bound for the number of large singular values of the cross compression, and to the constants for unions of k arcs staying bounded as k grows. In the cube model {0,…,n−1}^r, unions of two such sets whose points differ pairwise in at least κr coordinates satisfy a power small-ball bound; for fixed n and a fixed measure level the constants are also bounded for spectra in Hamming balls of bounded radius. The results of 29 December 2026 on Sidon constants and on sets that are not rough are in the paper sidon-spectra-uniform (paper final), those on large multiplicities in the paper zygmund-union-few-scales (draft, paper audit pending), those on sets of measure larger than 1/2, on spectra with few digits and on the cube model in the paper zygmund-union-large-sets, the other ones and further results in the paper zygmund-union (version 2). Open: the question for general pairs and μ(E) ≤ 1/2, already for two sets with R = 1 (B₂-sets, whose Sidon constants are not bounded); for pairs with min{M(k), M(−k)} ≤ R it is open for μ(E) ≤ 1/3; in a sequence of counterexamples there are, for every R′, numbers k with M(k) > R′ in an unbounded number of dyadic intervals on both sides of 0, the Sidon constants tend to infinity, and no subsequence of the sets E lies in one of the classes above'
```

`short_title` (complete new field):

```yaml
  short_title: 'Quantitative Zygmund theorem for a union of two spectra: the constant depends only on the measure of E if this measure is larger than 1/2, or if both spectra have bounded Sidon constants, or if the differences of large multiplicity lie, on one side of 0, at few scales; open for general spectra and smaller sets'
```

`status_refs` (one new entry; the present ones stay):

```yaml
  - label: J. J. F. Fournier, J. Math. Anal. Appl. 42 (1973), 255–270 — polynomials with frequencies ≤ 0 plus a part with Hadamard gaps, estimate on a fixed set E of positive measure; the first frequencies are excluded in dependence on E
    url: https://doi.org/10.1016/0022-247X(73)90137-6
    locator: Theorem 6
```

## (b) Line for the block of N132 (P005-Q3) in `catalog/openness/E1_uncertainty.md`

- 2026-12-29 (project result, `targets/union-two-spectra-3/AUDIT.md`): status word unchanged, STILL OPEN; for general pairs the open part is still μ(E) ≤ 1/2, already for two B₂-sets (R = 1). New (hostile audit and blind reconstruction VALID), with M(k) = number of representations k = a − b, a ∈ Λ₁, b ∈ Λ₂, and R(Λ₁), R(Λ₂) ≤ R: (1) for all E of positive measure C(E, Λ₁∪Λ₂) is bounded by a function of R, D and μ(E) if the k < 0 with M(k) > R lie in at most D dyadic intervals, without a condition on the k > 0; in particular if one spectrum lies to the left of the other; version for J sets. (2) If min{M(k), M(−k)} ≤ R for all k ≥ 1, there is a bound for μ(E) > 1/3; for these pairs the open part is μ(E) ≤ 1/3. (3) Necessary properties of the families of functions that a counterexample would produce; multipliers with small Fourier coefficients need not act almost compactly between two sets with R = 1. Literature (searches of 2026-12-29): no uniform bound of this kind in print, also not for positive and negative frequencies; closest is J. J. F. Fournier, J. Math. Anal. Appl. 42 (1973), Theorem 6 (Hadamard gaps, first frequencies excluded in dependence on E). Sheet N132, items (xvi)–(xix); paper `paper/zygmund-union-few-scales` (draft, paper audit pending).

## (c) Files (under `integration/n132/`, same relative paths as in the repository)
| File | State |
|---|---|
| `problems/N132-quantitative-zygmund-theorem-for-a-union-of-two/problem.tex`, `problem.pdf` | new version of the sheet (15 pages) |
| `paper/zygmund-union-few-scales/main.tex`, `main.pdf`, `STATUS.md`, `code/` | new paper, draft 1 (14 pages) |
| `targets/union-two-spectra-3/AUDIT.md`, `INTEGRATION.md` | new |

To be copied by the coordinator from the shared folder to `targets/union-two-spectra-3/`: `n132_audit_hostile_A.md` as `audit_hostile_A.md`, `n132_blind_reconstruction.md` as `blind_reconstruction_A.md`, `n132_audit_code/` as `code_audit_A/`. The other files of the target are in the repository.

## (d) What was not done
1. No paper audit. Proposition 8.3, Remark 8.2 and the stronger form of Proposition 8.4 have been read by the writer only.
2. The integrator is hostile auditor A, so there is no independent third reader so far (see AUDIT.md, "Independence").
3. J. J. F. Fournier's Theorem 6 (1973) was read only in a scan with a gap in the statement; a paper auditor should look at the printed article.
4. Not used: Lemma A (false hypothesis), Proposition D (no application), the explicit bound for separated spectra (no work on constants).
5. No change in the older papers `zygmund-union`, `zygmund-union-large-sets`, `sidon-spectra-uniform`: their sentences "open for μ(E) ≤ 1/2" are still correct. A dated pointer to the new paper in their sections "What remains open" is possible, but they are final, so this is left to the coordinator.

## (e) Changes of the sheet
1. Header, "Our progress": one passage added (items (xvi), (xvii); "For general pairs the threshold is still 1/2").
2. New subsection "All sets of positive measure: large multiplicities at few scales" after item (xv): items (xvi)–(xix), outlines of the proofs, example, credit.
3. "What remains open": first paragraph replaced by a list of what is known for which pairs and which sets; the sentences on a sequence of counterexamples extended by (xvi) and (xvii). Everything else in this section is unchanged.
4. Audit records, list of papers (fourth paper), one reference (Fournier 1973).
No result of the old sheet was removed.
