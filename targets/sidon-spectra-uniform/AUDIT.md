Curated by Paata Ivanisvili

# AUDIT — target `sidon-spectra-uniform` (problems N132, N233, N127; N131, with N130 and N134; N142; 29 December 2026, PT)

**Subject.** Three independent parts. **A:** Zygmund's inequality ∫_G|f|² ≤ F·∫_E|f|² with a bound F that depends on the set E only through its measure, for spectra with a bounded Sidon constant and for unions of k sets with R(Λ_j) ≤ R if E is not rough. **B:** a better exponent in the Amrein–Berthier–Nazarov inequality. **C:** the coefficient problem in a Banach space, solved with two functions instead of one.

## Verdicts

Audited text: `constructor_A.md`, md5 `e1336b58edd164d869075b03a0eebc67`. Statements for the blind reader: `blind_statements_A.md`, md5 `63857fa1843f7e02ee0c4b9e263b6c81`.

- **Hostile audit** `audit_hostile_A.md`, md5 `aca7446817cdd8bf77cf53fc860e2c26` (11:45–12:51 PT): no fatal error; fixes F1–F10; two sentences of the text are wrong.
- **Blind reconstruction** `blind_reconstruction_A.md`, md5 `85ef825c4a021e74dbc8d68dc0d53193` (level 1, statements only; 11:45 AM–1:53 PM PT): every claim proved, by another method for Part A.

| Claim | Hostile audit | Blind reconstruction |
|---|---|---|
| A, Theorem 1 (Sidon constant ≤ S), A1 | VALID WITH FIXES (F3, F4, F6, F7) | PROVED (Section 7) |
| A, unions of k Sidon sets, A2 | VALID WITH FIXES (also F5) | PROVED (Section 7) |
| A, Theorem 2 (class 𝓔(A), R(Λ_j) ≤ R), A3 | VALID WITH FIXES (F4, F6) | PROVED (Sections 2–5) |
| A, consequence for N132 | VALID WITH FIXES (F1) | — (follows from A1, A2) |
| "the smallest open case of N132 is settled" | **INVALID** (F1) | — |
| A, consequence for N233, (D_β) for all β > 0, A4 | VALID (F2b: wording) | PROVED (Section 8) |
| A, consequence for N127 | VALID, decides nothing on the sheet | — |
| A, example in 𝔽_q², A5 | the computation VALID | PROVED (Section 9), with a remark on what it shows |
| "connectedness is essential" | **INVALID** for Theorem 1, unproved for Theorem 2 (F2) | the same remark |
| B, Consequence 1, B1 | VALID | PROVED (Section 10) |
| B, Consequence 2, κ* ≤ 8 log 2, B2; N130, N134 | VALID (F8, F9) | PROVED (Section 11) |
| C, N142 with two functions, C1 | VALID | PROVED (Section 12) |

## What the audit required, and where it was carried out

Paper A = `paper/sidon-spectra-uniform`; paper B = `paper/abn-constant`; paper C = `paper/coefficient-problem-banach`.

| Fix | Content | Carried out |
|---|---|---|
| F1 | Delete "They settle what the sheet N132 calls 'the smallest open case'". Theorem 1 is about bounded Sidon constants; the smallest open case is that of two B₂-sets (R ≤ 1) | Paper A, Section 1.2 (last paragraph, terminology), Sections 1.3 and 1.7; sheet N132, new items and "What remains open" |
| F2 | The example in 𝔽_q² concerns the theorem for one spectrum only; delete "connectedness is essential" | Paper A, Section 9.2 (Example 9.1 and the paragraph after it) and Section 9.3 |
| F2b | N233: add "with probability tending to 1"; optional: B log n terms (audit, 1.9) | Paper A, Corollary 1.4 and Section 8.2 (B log n terms); sheet N233 |
| F3 | (K2) excludes 0; correct reference in Bourgain 1985 | Not needed any more: the paper uses the decomposition of Bourgain 1983 for Λ∖{0} (Lemma 6.3). In Section 8.2 the elements of A_n are different from 0. The theorem of 1985 is quoted there as "[B85, Section 2]" |
| F4 | (K3): reduction from G to 𝕋 through π: G → 𝕋^d and cosets of one-parameter subgroups of 𝕋^d | Paper A, Lemma 2.1 (proof of the blind reconstruction) |
| F5 | (K4) for k sets: n = C₁kS² | Not needed: Lemma 6.2 is applied to each of the k sets |
| F6 | ε₁ = min(η⁴, m'/4) | Paper A, Lemma 4.3 (κ and m = μ(Z)/4 leave room for the limits) |
| F7 | Write out the limit κ → 0 in Step 2(b) | Not needed: the dimension bound is now a statement for finite sets with explicit constants (Proposition 3.1), without that limit |
| F8 | Quote Nazarov 2000 and say that its constant gives no better exponent | Paper B, new section |
| F9 | N130, N134: 1/130 becomes 1/A_δ | Paper B, new section |
| F10 | Cite Nazarov–Nishry–Sodin 2014; say what follows from Wang's preprint | Paper A, Sections 1.5 and 9.3 |

## Which proof was taken

- **Dimension bound.** From the blind reconstruction (its Proposition 2): a statement for finite spectra with explicit constants, shorter than Step 2 of the constructor (no Loeb measure, no overspill, no internal families).
- **Limit objects.** From the blind reconstruction (sequences modulo an ultrafilter, no nonstandard analysis). The proof that the metric space of sets is complete is a shorter version of its Lemma 3.
- **Small shifts.** From the constructor (Step 3, with the largest approximable zero set of f): shorter than Theorem 7 of the blind reconstruction, because the dimension bound is uniform for all Z' ⊂ Z with small Z∖Z'. This uniformity is proved in Lemma 4.3 of the paper.
- **Sidon sets.** From the blind reconstruction (Rudin's inequality, counting lemma, Bourgain's argument of 1983, R ≤ 2). It gives a finite decomposition, which the dimension bound needs.
- **General form.** Theorem 1.2(a) (Λ(q)-constants O(q) instead of a bounded Sidon constant) is by-product 6 in Section 13 of the blind reconstruction, with a proof in one real variable.
- **Part B.** Proof of the blind reconstruction (its Section 11), written with C′ and the notation of the paper; the remark on Nazarov's paper of 2000 from the hostile audit.
- **Part C.** Proof of the blind reconstruction (its Section 12), for functionals with the Bessel inequality.

## Corrections of statements

1. "The smallest open case of N132 is settled": false, deleted (F1). On the sheet "Sidon set" means R ≤ 1 (a B₂-set). The theorem is about sets with a bounded Sidon constant.
2. "Connectedness is essential": deleted (F2). The example in 𝔽_q² refutes, for groups without elements of small order, only the theorem for one spectrum with R(Λ) ≤ R. Theorem 1.1 is even true for groups whose dual has no elements of small order (Section 9.3 of the paper; it depends on an unrefereed preprint). For Theorem 1.2(b) nothing is known.
3. For k = 1 the class 𝓔(A) in Theorem 2 is superfluous (blind reconstruction, Section 13, item 1): Section 9.1 of the paper.
4. The decomposition of a Sidon set into boundedly many sets without short relations is in Bourgain's paper of **1983** (Propositions 3.1, 3.2). The paper of 1985 has the theorem on quasi-independent subsets; it is used only for random spectra.
5. N233: B log n terms in place of (log n)^(1/3), with probability 1 − O(1/n) (hostile audit, 1.9; re-derived by the integrator).
6. **New correction, found during the integration (Part B, N130, N134).** The constructor says only that 66 can be replaced by 8 log 2 + δ "in the same way". The hostile audit derives this from the main theorem with E = {|f| > Φ(a)}, Σ = {|f̂| > Ψ(b)}. This is not enough: E can have measure less than a, and then ∫_(ℝ∖E)|f|² need not be bounded by ∫_a^∞Φ² (example: Φ and the decreasing rearrangement of |f| are both equal to 1 near a). One has to take a set E of measure exactly a on which |f| is largest, and Σ in the same way. The statement is right; the proof of Corollary 6.5(a) of `paper/abn-constant` does it this way. One reader only.

## Credits added

**Found at the end of the integration:** for Sidon sets and connected groups the finiteness of C(E,Λ) for each E of positive measure is a theorem of A. Bonami, quoted as an oral communication by M. Déchamps-Gondim, Ann. Inst. Fourier 22 (1972), Remarque 6.2; her Lemmes 6.1–6.3 use, for a fixed set, clusters with a bounded number of points and a lower bound for polynomials with few terms. Neither the constructor nor the two checks mention this. It does not touch the uniform statement; it is quoted now in the paper and on N132. Also Fan–Zhang 2005 (inequalities on compact sets; abstract and review read) and Hare 1994 (open sets; abstract read).

Rudin 1960; Bourgain 1983, 1985; Pisier 1983; Kahane 2007 (arXiv:0709.4386); Drury 1970; Hare 1988 and Fournier 1987; Bonami 1970 (hypercontractivity; sums of two terms; the qualitative theorem for such sums); Bonami–Révész 2008; Bonami–Demange 2006; Nazarov–Nishry–Sodin 2014 (uniform estimate with a rate for Rademacher Fourier series); Nazarov 1995 (unpublished) and `paper/rademacher-fourier-exponent-two`, Theorem 3 (uniform estimates with a rate for Hadamard gaps); Offord, Ullrich, Favorov (independent characters); Asmar–Montgomery-Smith 1993; Wang 2026 (unrefereed; second proof). Part B: Akhtari–Vaaler 2019, Dobrowolski–Smyth 2017, Mahler, Nazarov 2000. Part C: V. Kadets 2004.

## Additions of the integrator (one reader only, marked in STATUS and on the sheets)

Corollary 1.5 (sums of at most two elements of a dissociate set; it settles the pairs of item (x) of N132 for all sequences with ratio at least 3), Proposition 7.1(b) for all Sidon spectra, the one-variable form of the density argument, Remark 8.2 in `paper/coefficient-problem-banach`. A numerical check of the example (incidence graphs of the projective planes of order 2 and 3, ratios 3, 4 and 10) gave R(Λ₁) = R(Λ₂) = 1.

## What is settled on the sheets, what stays open

| Sheet | New | Still open |
|---|---|---|
| N132 | (xiii) bounded Sidon constants, or R(Λ_j) ≤ R and Λ(q)-constants O(q): all E; (xiv) all unions if E is not rough; (xv) the pairs in (x) | μ(E) ≤ 1/2 for general spectra, already two B₂-sets |
| N233 | (x) (D_β) for every β > 0; all E and all polynomials with at most B log n terms | polynomials with more terms |
| N127 | (8) uniform estimate for Sidon sets, no rate | all implications that were open |
| N131 | exponent at most 8 log 2 for all sets | is the exponent π? |
| N142 | (x) two functions suffice | one function |

No label is changed by this record; the status is decided later by independent readers.

**Times (PT, 29 December 2026).** Target opened 11:43; hostile audit finished 12:51; blind reconstruction finished 13:53; this file: first version 14:56, last version 16:55. Paper C (new Section 8) 15:34, paper B (new Section 6) 15:42, paper A 16:52, sheets 16:48. All checks were made by automated readers.
