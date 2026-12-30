Curated by Paata Ivanisvili

# INTEGRATION: N141 and N142, targets `duality-coefficient-problem-7` and `duality-coefficient-problem-8`

Both problems stay **partial**; literature status unchanged: STILL OPEN. Neither question is answered. The core FD-Q3 (a bound for L(K) by d(K) alone) is open, even for bodies with d(K) ≥ c₁ for one fixed c₁ < 1.

Contents: (a) `problems.yaml`; (b) `catalog/openness`; (c) `catalog/recheck/LOG.md`; (d) `PROGRESS.md`; (e) `STATE.md`; (f) files; (g) what was not done, deviations, open points.

## (a) `problems.yaml`: complete new entries

The two entries below replace the present entries N141 and N142 (file `problems_yaml_N141_N142.yaml` in this folder has the same text; it was parsed without errors). Changed fields: `our_status`, `short_title`, `status_refs` (N141: one label extended, three new; N142: two new), `papers` (two new), `target`, `keywords`. The fields `recorded` and `recorded_commit` still have the old values; the coordinator enters the new ones.

```yaml
- id: N141
  slug: duality-characterization-of-large-spaces-believe
  title: Duality characterization of large spaces (believed false by the author)
  area: Uncertainty principles, exponential sums and quasianalyticity
  catalog_ids:
  - P014-Q3
  source: Nazarov, The Bang solution of the coefficient problem, St. Petersburg Mathematical Journal 9, no. 2, 1 (1998)
  source_short: Nazarov
  year: 1997
  literature_status: STILL OPEN
  solution_citation: ''
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: the conjecture is equivalent to a question on finite-dimensional convex bodies alone (30 December 2026). For a symmetric convex body K in the Euclidean unit ball of ℝ^m let d(K) be the constant in the dual condition and L(K) the best norm bound in the coefficient problem. The conjecture is true for all Banach spaces if and only if L(K) has a bound that depends only on d(K) (the core), and such a bound would also give a positive answer to N142. For the proof one passes from the unit ball of X to a norm-compact convex set on which Bessel''s inequality and the dual condition hold for slightly changed functionals; random signs remove the interaction of the blocks of indices. Without any loss the conjecture is true for every Bessel system {ψ_j} whose closed span Z in X* is a UMD space, hence for all UMD spaces X (L^p, Sobolev and Besov spaces and Schatten classes with exponents in (1,∞)); for X = C(T;Y) with a UMD space Y; for real scalars if Z embeds into the dual of a C*-algebra, for example for the self-adjoint elements of any C*-algebra, or if X is a Banach lattice whose dual has cotype 2 (29 December 2026); if Z is isomorphic to a 2-uniformly PL-convex space (complex scalars), or to a subspace of L¹ or a 2-uniformly convex space (real scalars), so for C(T), its quotients, L^p with 2 ≤ p ≤ ∞ and all complex C*-algebras; for X = U(𝕋) by the answer to N139, and for all spaces that approximate the bounded functions in L² at a power cost. For every Banach space the conjecture is true up to a logarithm: L(K) ≤ C d(K)⁻⁶ ln(em) with an absolute constant C (29 December 2026), and L(K) ≤ C (ln(em))^(Cε) if d(K) ≥ 1 − ε with a small ε (30 December 2026). For infinite systems, if the dual condition holds with constant c and γ > 2 + 4 log₂(1/c), then |(F,ψ_j)| ≥ a_j for all j is solvable in X, with a bound for the norm that depends only on c and γ, for all 0 < a_j ≤ 1 with Σ a_j² (ln(e/a_j))^γ ≤ 1, also with arbitrary shifts z_j + (F,ψ_j); and for all (a_j) with Σ a_j² ≤ 1 there is a solution outside a set of indices of mass s with norm at most C c⁻⁶ ln(e/s). New as far as we can tell in this generality. Known before: for X = U(𝕋) the class of sequences with every γ > 2 (Nazarov 1997); every Banach space if Σ a_j < ∞ (Ball''s plank theorem, 1991); von Neumann algebras with a finite trace, and a part of the framework (Lust-Piquard 1997); the first power of the logarithm in a special case (W. B. Johnson 2010). The core holds for unconditional bodies, ellipsoids, L^p-images and bodies whose norm has a bounded UMD constant; the normed-space reading is false; the signs in the dual condition cannot be taken from a bounded list, even for bodies with d(K) = L(K) = 1. Open: the core, even for bodies with d(K) ≥ c₁ for one fixed c₁ < 1, and hence the conjecture; also N142.'
  openness_file: catalog/openness/E1_uncertainty.md
  status_refs:
  - label: F. Lust-Piquard, J. Funct. Anal. 149 (1997) — restates the dual condition as ℓ² ⊂ E₀(X) and asks the per-space finite question; proves the case of a von Neumann algebra with a finite trace; does not settle the conjecture
    url: https://doi.org/10.1006/jfan.1997.3111
    locator: Thm 5; last section, Example (c), Prop. 15
  - label: 'A. Kulikov, M. Saucedo, S. Tikhonov, arXiv preprint (2026) — decides which spaces of continuous functions with spectrum in ⋃[2ⁿ − rₙ, 2ⁿ + rₙ] are large for the characters: exactly those with rₙ > ε2ⁿ'
    url: https://arxiv.org/abs/2605.06025
    locator: Cor. 1.6
  - label: K. M. Ball, Bull. London Math. Soc. 33 (2001) — complex plank theorem; it gives the finite-dimensional core for complex ellipsoids with the best constant
    url: https://doi.org/10.1017/S002460930100813X
    locator: Thm 2
  - label: W. J. Davis, D. J. H. Garling, N. Tomczak-Jaegermann, J. Funct. Anal. 55 (1984) — complex convexity of L¹, of the duals of C*-algebras and of complex Banach lattices of cotype 2, which is used here
    url: https://doi.org/10.1016/0022-1236(84)90021-1
    locator: Cor. 4.2, Thm 4.3
  - label: G. Pisier, Bull. Amer. Math. Soc. 49 (2012) — the little Grothendieck theorem, which is used here for subspaces of L¹
    url: https://doi.org/10.1090/S0273-0979-2011-01348-9
    locator: Thm 5.2
  - label: K. Ball, Invent. Math. 104 (1991) — the plank theorem for symmetric bodies; it solves the coefficient problem in every Banach space for summable sequences
    url: https://doi.org/10.1007/BF01245089
    locator: Thm 1, Thm 2
  - label: P. Erdős, A. Hajnal, Acta Math. Acad. Sci. Hungar. 17 (1966) — finite uniform hypergraphs with large chromatic number and without short cycles, which are used here
    url: https://doi.org/10.1007/BF02020444
    locator: Thm 13.3
  - label: G. Pisier, Israel J. Math. 20 (1975) — martingale cotype 2 means that there is an equivalent 2-uniformly convex norm
    url: https://doi.org/10.1007/BF02760337
  - label: T. Hytönen, J. van Neerven, M. Veraar, L. Weis, Analysis in Banach Spaces I (2016) — UMD spaces and one-sided martingale constants, which are used here
    url: https://doi.org/10.1007/978-3-319-48520-1
    locator: Section 4.2, Thm 4.3.3
  - label: U. Haagerup, Ann. of Math. 118 (1983) — the little Grothendieck inequality for C*-algebras, which is used here
    url: https://doi.org/10.2307/2007028
    locator: Thm 3.2
  - label: W. B. Johnson, answer to MathOverflow question 22587 (2010) — in a special case (equal weights, biorthogonal functionals, cotype 2) a bound with the first power of the logarithm
    url: https://mathoverflow.net/questions/22587
  papers:
  - large-spaces
  - coefficient-problem-u
  - coefficient-problem-banach
  - coefficient-problem-reduction
  - coefficient-problem-martingales
  target: duality-coefficient-problem-8
  progress: partial
  result: partial
  short_title: 'Nazarov''s duality conjecture for large spaces is a question on finite-dimensional convex bodies; it is true in every Banach space up to one logarithm, and without loss for UMD spaces, for C(T) and for C*-algebras; open in general'
  keywords:
  - finite-dimensional reduction
  - UMD spaces
  - martingales
  - large subspaces
  - Bessel systems
  - duality
  - logarithmic loss
  - finite-dimensional convex bodies
  - Banach spaces
  - complex convexity
  - plank problems
  - Bang solution
  - C*-algebras
  - cotype 2
  recorded: '2026-12-22 01:38 PT'
  recorded_commit: '31ea7873'
- id: N142
  slug: is-largeness-determined-by-finite-subsystems
  title: Is largeness determined by finite subsystems?
  area: Uncertainty principles, exponential sums and quasianalyticity
  catalog_ids:
  - P014-Q4
  source: Nazarov, The Bang solution of the coefficient problem, St. Petersburg Mathematical Journal 9, no. 2, 1 (1998)
  source_short: Nazarov
  year: 1997
  literature_status: STILL OPEN
  solution_citation: ''
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: a positive answer to the finite-dimensional question that is equivalent to N141 would give a positive answer here, too (30 December 2026). So a counterexample needs symmetric convex bodies K_n in Euclidean unit balls with dual constants d(K_n) ≥ c₀ > 0 and L(K_n) → ∞ (see N141). For every Banach space the answer is yes up to a power of the logarithm. If all finite subsystems are solvable with norm at most C₀ and γ > 2 + 4 log₂ C₀, then |(F,ψ_j)| ≥ a_j for all j is solvable in X for all 0 < a_j ≤ 1 with Σ a_j² (ln(e/a_j))^γ < ∞, in particular for all sequences in ℓ^p, p < 2 (a case of the theorem on N141; no compactness is used). With two functions in place of one nothing is lost: for every Banach space, all square-summable a_j > 0 and all ε ∈ (0,1) there are F, F′ ∈ X with max(|(F,ψ_j)|, |(F′,ψ_j)|) ≥ a_j for all j, ‖F‖ ≤ (1+ε)C₀(Σa_j²)^(1/2) + ε and ‖F′‖ ≤ ε (29 December 2026, elementary). Without any loss and with one function the answer is yes in the following cases. (1) The closed span Z of the ψ_j in X* is reflexive (29 December 2026). (2) For every target one sequence of signs from a countable list serves all finite subsystems (29 December 2026). (3) The ψ_j are eigenvectors of weakly compact operators that tend to the identity, for example eigenfunctions of the Laplacian on a closed Riemannian manifold, for all closed subspaces of the space of continuous functions that are invariant under the heat semigroup (29 December 2026). (4) X = C(T;Y) with a UMD space Y; for real scalars X a Banach lattice whose dual has cotype 2, or the self-adjoint part of any C*-algebra (29 December 2026). (5) Lattice norms, L²-closed unit balls, ℓ²-sums of finite blocks, and spaces for which all interval sections of the closed coefficient body are uniformly large. (6) Z is isomorphic to a 2-uniformly PL-convex space (complex scalars), or to a subspace of L¹ or a 2-uniformly convex space (real scalars), so for all Bessel systems if X is C(T) or a quotient of C(T), and for complex scalars if X is any C*-algebra; and for complex scalars if the finite largeness comes from uniformly bounded operators from duals of 2-uniformly PL-convex spaces. For homogeneous Banach spaces on the circle finite largeness implies largeness if it is stable under small perturbations of the system; for systems of characters the answer is yes by a known convolution argument (de Leeuw, Katznelson and Kahane; Lust-Piquard). For C(𝕋), U(𝕋) and the disc algebra it is yes for all Bessel systems in L²(𝕋) (Nazarov; N139; N140). Completeness and Bessel''s inequality cannot be omitted: there are functionals on ℝ ⊕ c₀ without that inequality for which all finite subsystems are solvable with norm at most 2 and the whole system is not (with one function; with two functions it is). New as far as we can tell, except where names are given. Open: one function for general spaces and square-summable sequences outside the logarithmic class'
  openness_file: catalog/openness/E1_uncertainty.md
  status_refs:
  - label: F. Lust-Piquard, J. Funct. Anal. 149 (1997) — the passage from bounded to continuous functions by convolution, for systems of characters
    url: https://doi.org/10.1006/jfan.1997.3111
    locator: Thm 3(d), Lemma 9
  - label: W. J. Davis, D. J. H. Garling, N. Tomczak-Jaegermann, J. Funct. Anal. 55 (1984) — complex convexity of L¹, of the duals of C*-algebras and of complex Banach lattices of cotype 2, which is used here
    url: https://doi.org/10.1016/0022-1236(84)90021-1
    locator: Cor. 4.2, Thm 4.3
  - label: K. Ball, Invent. Math. 104 (1991) — the plank theorem for symmetric bodies; it solves the coefficient problem in every Banach space for summable sequences
    url: https://doi.org/10.1007/BF01245089
    locator: Thm 1, Thm 2
  - label: B. Heiman, Proc. Amer. Math. Soc. 87 (1983) — the convolution argument for continuous functions on compact groups
    url: https://doi.org/10.1090/S0002-9939-1983-0687642-3
  - label: G. J. O. Jameson, Proc. Cambridge Philos. Soc. 72 (1972) — sets that are closed under convergent convex series, which are used here
    url: https://doi.org/10.1017/S0305004100050933
  papers:
  - large-spaces
  - coefficient-problem-u
  - coefficient-problem-banach
  - coefficient-problem-reduction
  - coefficient-problem-martingales
  target: duality-coefficient-problem-8
  progress: partial
  result: partial
  short_title: 'Finite subsystems decide Nazarov''s coefficient problem in every Banach space up to a power of a logarithm; without loss with two functions in place of one, if the span of the system in X* is reflexive or 2-uniformly PL-convex, and for systems of eigenfunctions; open in general'
  keywords:
  - finite-dimensional reduction
  - reflexive spaces
  - systems of eigenfunctions
  - large subspaces
  - finite subsystems
  - uniform norm bounds
  - logarithmic loss
  - coefficient body
  - coordinate projections
  - Banach spaces
  - homogeneous Banach spaces on the circle
  - perturbation of Bessel systems
  - complex convexity
  - C*-algebras
  recorded: '2026-12-22 01:38 PT'
  recorded_commit: 'a7c12aa6'
```

## (b) `catalog/openness/E1_uncertainty.md`: one line at the end of each block

Block P014-Q3 (N141):

- 2026-12-30 (project results, `targets/duality-coefficient-problem-8/AUDIT.md` and `targets/duality-coefficient-problem-7/AUDIT.md`): status word unchanged, STILL OPEN. (1) The conjecture is equivalent to a finite-dimensional question: is L(K) bounded by a function of d(K) for symmetric convex bodies K in the Euclidean unit ball of ℝ^m, uniformly in m? P014-Q4 is no longer needed for this equivalence, and a positive answer would also settle P014-Q4. (2) The conjecture is true without a loss if the closed span of the ψ_j in X* is a UMD space, for X = C(T;Y) with a UMD space Y, and for real scalars for the self-adjoint part of every C*-algebra and for Banach lattices whose dual has cotype 2. (3) For every Banach space L(K) ≤ C d(K)⁻⁶ ln(em), C absolute, and L(K) ≤ C (ln(em))^(Cε) if d(K) ≥ 1 − ε, ε small. All with hostile audit and blind reconstruction (VALID; the bounds in (3): blind reconstruction with hints for the first one, two independent proofs for the second one). New as far as we can tell; known in special cases: Lust-Piquard 1997, Theorem 5 (finite trace); W. B. Johnson, MathOverflow 22587 (first power of the logarithm for equal weights). Searches of 29 December 2026 by the auditors (web and arXiv, one with about 14 queries, the others short; Verreault's survey; Lust-Piquard's paper): nothing on the conjecture. Open: the finite-dimensional question, even for one fixed dual constant c₁ < 1.

Block P014-Q4 (N142):

- 2026-12-30 (project results, `targets/duality-coefficient-problem-8/AUDIT.md` and `targets/duality-coefficient-problem-7/AUDIT.md`): status word unchanged, STILL OPEN. A positive answer to the finite-dimensional question named in the last line of P014-Q3 would give a positive answer here, too. The answer is yes without a loss, with one function, if the closed span of the ψ_j in X* is reflexive; if for every target one sequence of signs from a countable list serves all finite subsystems; for systems of eigenvectors of weakly compact operators that tend to the identity (for example eigenfunctions of the Laplacian on a closed manifold and closed subspaces of C(T) that are invariant under the heat semigroup); and for the spaces in (2) of that line. Hostile audit and blind reconstruction VALID; new as far as we can tell, by extension of known arguments (convergent convex series; multipliers with slowly decreasing coefficients). Open for general spaces, for instance for C_Λ ⊂ C(𝕋) with systems whose elements mix infinitely many frequencies.

## (c) `catalog/recheck/LOG.md`: one entry

- 2026-12-30, 00:35 PT: **N141 and N142 stay partial: the duality conjecture is a finite-dimensional question; new classes without a loss; one logarithm for all Banach spaces.** No label and no count changed.
  *N141:* (1) The conjecture holds for all Banach spaces if and only if L(K) is bounded by a function of d(K) for symmetric convex bodies in all dimensions (FD-Q3); before, N142 was needed, too. (2) No loss if the span Z of the system in X* is a UMD space, for C(T;Y) with Y UMD, and for real scalars for duals of C*-algebras and 2-convex lattices. (3) L(K) ≤ C d(K)⁻⁶ ln(em); L(K) ≤ C (ln(em))^(Cε) for d(K) ≥ 1 − ε.
  *N142:* follows from FD-Q3; no loss for reflexive Z, for signs from a countable list, for systems of eigenvectors.
  *Checks:* targets `duality-coefficient-problem-7` and `duality-coefficient-problem-8`: hostile audit and blind reconstruction of every theorem, VALID or PROVED. Two statements with other checks are marked on the sheet N141, item (xix): the exponent Cε has two independent proofs, both read by a third reader; the additional statements of the second proof (factor 1 + Cε^(1/4), all Banach spaces, shifts) were read by one further reader, without blind reconstruction. The bound with ln(em) for all bodies: blind reconstruction with hints.
  *Corrected:* sheet N141, item (i) and "Open" (N142 is no longer an independent part); the self-adjoint compact operators, named there as a natural open case, are settled.
  *Papers:* two new drafts, `coefficient-problem-reduction` (13 pages) and `coefficient-problem-martingales` (19 pages); paper audits pending.

## (d) `PROGRESS.md`: entries for the section "Fourth run"

- 2026-12-30 00:35 PT — **N141 (stays partial): the duality conjecture for large spaces is a finite-dimensional question.** It is true for all Banach spaces if and only if, for symmetric convex bodies K in the Euclidean unit ball of ℝ^m, the best bound L(K) in the coefficient problem is bounded by a function of the dual constant d(K), uniformly in m. Without a loss it is true for UMD spaces, for C(T;Y) with a UMD space Y and, for real scalars, for the self-adjoint part of every C*-algebra and for Banach lattices whose dual has cotype 2. For every Banach space the loss is at most one logarithm, L(K) ≤ C d(K)⁻⁶ ln(em), and a power Cε of it if d(K) ≥ 1 − ε. `targets/duality-coefficient-problem-8/AUDIT.md`, `targets/duality-coefficient-problem-7/AUDIT.md`. New papers `coefficient-problem-reduction` (13 pages) and `coefficient-problem-martingales` (19 pages), drafts. Open: the finite-dimensional question.
- 2026-12-30 00:35 PT — **N142 (stays partial): finite subsystems and the finite-dimensional question.** A positive answer to the finite-dimensional question of N141 would settle N142, too. Without a loss the answer is yes if the closed span of the system in X* is reflexive, if for every target one sequence of signs from a countable list serves all finite subsystems, and for systems of eigenfunctions, for example of the Laplacian on a closed manifold, in invariant subspaces of C(T). Open for general spaces. Same targets and papers.

## (e) `STATE.md`: text for the paragraph on the new partial results of the fourth run

`targets/duality-coefficient-problem-8` and `targets/duality-coefficient-problem-7` (N141, N142; 30 December, 00:35 PT): the duality conjecture for large spaces is equivalent to the finite-dimensional question FD-Q3, which would also settle N142; no loss for UMD spaces, C(T;Y), real duals of C*-algebras, 2-convex lattices (N141) and for reflexive spans, countably many signs, systems of eigenfunctions (N142); one logarithm for all Banach spaces, a power Cε of it for dual constants 1 − ε. Papers `coefficient-problem-reduction` and `coefficient-problem-martingales`: drafts, two paper audits each pending. *Next steps:* (1) FD-Q3 for one fixed dual constant c₁ < 1; the corrections in the proof of the exponent Cε have no known lower bound; (2) spaces for which Z has cotype 2; (3) C_Λ ⊂ C(𝕋) with systems that mix infinitely many frequencies; (4) a blind reconstruction of Theorem E⁺ in `targets/duality-coefficient-problem-8/audit_hostile_E.md`, Section 4 (γ = Cε for all Banach spaces), which would improve Theorem 8 of `paper/coefficient-problem-banach`.

## (f) Files (all in `EX/integration/n141/`, with the relative paths of the repository)

Base of the two sheets: branch `cursor/nazarov-48h-hunt-3ca5`; both files are the same in the commits 9d196bcca, 320ce5820 and f2feac670.

| File | State | md5 |
|---|---|---|
| `problems/N141-duality-characterization-of-large-spaces-believe/problem.tex`, `problem.pdf` (21 pages) | changed; base md5 3ebfb780d11e9e9aed43e8cd38598b77 | 91edde6dbfd4f60a0cbf3e8a37359440 |
| `problems/N142-is-largeness-determined-by-finite-subsystems/problem.tex`, `problem.pdf` (11 pages) | changed; base md5 9f6890642650f33d4f21cb1f827dae1d | 132126e75b9af6fc571bd4f7e0b2fa26 |
| `paper/coefficient-problem-reduction/main.tex`, `main.pdf` (13 pages), `STATUS.md` | new, draft | e85806c71d56366b2e11f03e7ef97c93 |
| `paper/coefficient-problem-martingales/main.tex`, `main.pdf` (19 pages), `STATUS.md` | new, draft | 0a95187139530e05add63a7511327c6c |
| `targets/duality-coefficient-problem-7/` | new folder: AUDIT.md, constructor_A.md, constructor_A_part2.md, LOG_A.md, blind_statements_A.md, level2_hints_A.md, audit_hostile_A.md, blind_reconstruction_A.md, audit_code/ | AUDIT.md 1dbe5ea04da9128c858e6920860bccc8 |
| `targets/duality-coefficient-problem-8/` | new folder: AUDIT.md, INTEGRATION.md (copy of this file), constructor_A.md, log_A.md, three files with statements for the blind readers, audit_hostile_A.md, audit_hostile_main.md, audit_hostile_E.md, blind_reconstruction_A.md, blind_reconstruction_main.md, blind_reconstruction_E.md, second_reading_E.md, audit_code/, audit_code_main/, audit_code_E/, second_reading_code/ | AUDIT.md 695744c8211e26283183c91f081617f9 |
| `problems_yaml_N141_N142.yaml` | the two entries of part (a) | 276c6e43cdf3a6fe776b772f036f3f4f |

## (g) What was not done, deviations, open points

1. **Not done, on purpose:** no change of `problems.yaml`, README, REPORT, OPEN_STATUS, PROGRESS, STATE or `catalog/`; no git write command. Both papers need two independent paper audits; until then the sheets call them drafts.
2. **Statements with other checks than "hostile audit and blind reconstruction".** Sheet N141, item (xix): the exponent Cε has two independent proofs, both read by a third reader (the integrator); the additional statements of the second proof (Theorem E⁺: factor 1 + Cε^(1/4), all Banach spaces, γ = Cε) have one proof and one further reader. The sheet says so. If only fully checked statements are wanted, delete in item (xix) the sentence that begins "A second proof" and the last sentence in the brackets; nothing else depends on it.
3. **Paper `coefficient-problem-reduction`, read only by the integrator so far:** the lower bound for corrections with b_j = 0 or b_j ≥ |w_j| (Remark 6.1(a)), the remark on completeness after Theorem 2 (Baire's theorem), Section 4.1 in its present long form. They are named in its STATUS.md. None of them is on the sheets.
4. **Deviations from the audited texts:** listed in the two STATUS.md files. On the sheets the proofs of (xiii) to (xix) are given as main steps; the Reduction Theorem and the items (xi), (xiii), (xiv) of N142 have full proofs.
5. **Not used:** `constructor_A_part2.md` of target 7 (limits of the criterion; no blind reconstruction), the better constant C·C₀⁶c⁻³ for duals of C*-algebras (one reader), Propositions 3 and 4 of target 8 on the sheets (Proposition 4 is in the paper, with the corrected interpretation).
6. **Older papers, all final and not changed here:** `large-spaces` says that the conjecture is equivalent to the finite-dimensional question together with N142; `coefficient-problem-banach` has the exponent C√ε in Theorem 8 and the power of the logarithm in Corollary 3. All this stays true, but it is no longer the best that we know. A short note in the next version of each paper would be useful.
