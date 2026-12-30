Curated by Paata Ivanisvili

# INTEGRATION: N141 and N142, target `duality-coefficient-problem-9`

Written 03:27 PT, 30 December 2026. Both problems stay **partial**; literature status unchanged: STILL OPEN. The core FD-Q3 (a bound for L(K) by d(K) alone) is open, also for bodies with d(K) ≥ 1−ε for one fixed small ε.

**What is new for the conjecture, in one paragraph.** For d(K) ≥ 1−ε the best bound, L(K) ≤ C(ln(em))^{Cε}, comes from the method of successive corrections. In the game that describes this method the cost is between c(η)(ln m)^{η²/24} and C(ln(em))^{15η²}, η² = 2ε. So the method alone cannot answer FD-Q3. This is no lower bound for L(K): the opponent in the game sees the current vector, a body does not. With log*(m)+1 vectors in place of one there is no loss. Most sign vectors are possible if d(K) is close to 1. A composition of bodies under which L is multiplicative would prove FD-Q3.

Contents: (a) `problems.yaml`; (b) `catalog/openness`; (c) `catalog/recheck/LOG.md`; (d) `PROGRESS.md`; (e) `STATE.md`; (f) files; (g) what was not done, deviations, open points.

## (a) `problems.yaml`: complete new entries

The two entries replace the present entries N141 and N142 (the same text is in `problems_yaml_N141_N142.yaml`; it was parsed without errors). Changed fields: `our_status`, `papers` (one new), `keywords`; for N141 also `short_title`, `target`, `status_refs` (two new). `recorded` and `recorded_commit` have the old values.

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
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: the conjecture is equivalent to a question on finite-dimensional convex bodies alone (30 December 2026). For a symmetric convex body K in the Euclidean unit ball of ℝ^m let d(K) be the constant in the dual condition and L(K) the best norm bound in the coefficient problem. The conjecture is true for all Banach spaces if and only if L(K) has a bound that depends only on d(K) (the core), and such a bound would also give a positive answer to N142. For the proof one passes from the unit ball of X to a norm-compact convex set on which Bessel''s inequality and the dual condition hold for slightly changed functionals; random signs remove the interaction of the blocks of indices. Without any loss the conjecture is true for every Bessel system {ψ_j} whose closed span Z in X* is a UMD space, hence for all UMD spaces X (L^p, Sobolev and Besov spaces and Schatten classes with exponents in (1,∞)); for X = C(T;Y) with a UMD space Y; for real scalars if Z embeds into the dual of a C*-algebra, for example for the self-adjoint elements of any C*-algebra, or if X is a Banach lattice whose dual has cotype 2 (29 December 2026); if Z is isomorphic to a 2-uniformly PL-convex space (complex scalars), or to a subspace of L¹ or a 2-uniformly convex space (real scalars), so for C(T), its quotients, L^p with 2 ≤ p ≤ ∞ and all complex C*-algebras; for X = U(𝕋) by the answer to N139, and for all spaces that approximate the bounded functions in L² at a power cost. For every Banach space the conjecture is true up to a logarithm: L(K) ≤ C d(K)⁻⁶ ln(em) with an absolute constant C (29 December 2026), and L(K) ≤ C (ln(em))^(Cε) if d(K) ≥ 1 − ε with a small ε (30 December 2026). The last bound comes from successive corrections, and its exponent has the right order for this method: in the game that describes the method an opponent who sees the current vector forces a cost of at least c(ε)(ln m)^(ε/12). So this method alone cannot settle the core, also not for d(K) close to 1; about L(K) itself this says nothing. With log*(m)+1 vectors in place of one, each index being served by one of them, there is no loss (30 December 2026); so the difficulty is to add the corrections without destroying what has been reached. For infinite systems, if the dual condition holds with constant c and γ > 2 + 4 log₂(1/c), then |(F,ψ_j)| ≥ a_j for all j is solvable in X, with a bound for the norm that depends only on c and γ, for all 0 < a_j ≤ 1 with Σ a_j² (ln(e/a_j))^γ ≤ 1, also with arbitrary shifts z_j + (F,ψ_j); and for all (a_j) with Σ a_j² ≤ 1 there is a solution outside a set of indices of mass s with norm at most C c⁻⁶ ln(e/s). New as far as we can tell in this generality. Known before: for X = U(𝕋) the class of sequences with every γ > 2 (Nazarov 1997); every Banach space if Σ a_j < ∞ (Ball''s plank theorem, 1991); von Neumann algebras with a finite trace, and a part of the framework (Lust-Piquard 1997); the first power of the logarithm in a special case (W. B. Johnson 2010). The core holds for unconditional bodies, ellipsoids, L^p-images and bodies whose norm has a bounded UMD constant; the normed-space reading is false; the signs in the dual condition cannot be taken from a bounded list, even for bodies with d(K) = L(K) = 1. Open: the core, even for bodies with d(K) ≥ c₁ for one fixed c₁ < 1, and hence the conjecture; also N142'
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
  - label: M. Junge, J. Parcet, Duke Math. J. 141 (2008) — an interpolation theorem for intersections of noncommutative L_p spaces, which is used here for finite systems of functionals on a C*-algebra
    url: https://doi.org/10.1215/S0012-7094-08-14112-2
    locator: Thm 1.1
  - label: S. Mendelson, R. Vershynin, Invent. Math. 152 (2003) — entropy and combinatorial dimension, used here for random signs
    url: https://doi.org/10.1007/s00222-002-0266-3
    locator: Thm 1
  - label: J. Spencer, J. Combin. Theory Ser. B 23 (1977) — balancing games, the model of the correction game used here
    url: https://doi.org/10.1016/0095-8956(77)90057-0
  papers:
  - large-spaces
  - coefficient-problem-u
  - coefficient-problem-banach
  - coefficient-problem-reduction
  - coefficient-problem-martingales
  - coefficient-problem-corrections
  target: duality-coefficient-problem-9
  progress: partial
  result: partial
  short_title: Nazarov's duality conjecture for large spaces is a question on finite-dimensional convex bodies; it is true in every Banach space up to one logarithm, and without loss for UMD spaces, for C(T) and for C*-algebras; the method of successive corrections cannot remove the logarithm; open in general
  keywords:
  - finite-dimensional reduction
  - successive corrections
  - balancing games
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
  recorded: '2026-12-30 00:46 PT'
  recorded_commit: '9477d62a'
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
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: a positive answer to the finite-dimensional question that is equivalent to N141 would give a positive answer here, too (30 December 2026). So a counterexample needs symmetric convex bodies K_n in Euclidean unit balls with dual constants d(K_n) ≥ c₀ > 0 and L(K_n) → ∞ (see N141). For every Banach space the answer is yes up to a power of the logarithm. If all finite subsystems are solvable with norm at most C₀ and γ > 2 + 4 log₂ C₀, then |(F,ψ_j)| ≥ a_j for all j is solvable in X for all 0 < a_j ≤ 1 with Σ a_j² (ln(e/a_j))^γ < ∞, in particular for all sequences in ℓ^p, p < 2 (a case of the theorem on N141; no compactness is used). If C₀ ≤ 1/(1 − ε) with a small ε, then γ = Cε is enough (30 December 2026). With two functions in place of one nothing is lost: for every Banach space, all square-summable a_j > 0 and all ε ∈ (0,1) there are F, F′ ∈ X with max(|(F,ψ_j)|, |(F′,ψ_j)|) ≥ a_j for all j, ‖F‖ ≤ (1+ε)C₀(Σa_j²)^(1/2) + ε and ‖F′‖ ≤ ε (29 December 2026, elementary). Without any loss and with one function the answer is yes in the following cases. (1) The closed span Z of the ψ_j in X* is reflexive (29 December 2026). (2) For every target one sequence of signs from a countable list serves all finite subsystems (29 December 2026). (3) The ψ_j are eigenvectors of weakly compact operators that tend to the identity, for example eigenfunctions of the Laplacian on a closed Riemannian manifold, for all closed subspaces of the space of continuous functions that are invariant under the heat semigroup (29 December 2026). (4) X = C(T;Y) with a UMD space Y; for real scalars X a Banach lattice whose dual has cotype 2, or the self-adjoint part of any C*-algebra (29 December 2026). (5) Lattice norms, L²-closed unit balls, ℓ²-sums of finite blocks, and spaces for which all interval sections of the closed coefficient body are uniformly large. (6) Z is isomorphic to a 2-uniformly PL-convex space (complex scalars), or to a subspace of L¹ or a 2-uniformly convex space (real scalars), so for all Bessel systems if X is C(T) or a quotient of C(T), and for complex scalars if X is any C*-algebra; and for complex scalars if the finite largeness comes from uniformly bounded operators from duals of 2-uniformly PL-convex spaces. For homogeneous Banach spaces on the circle finite largeness implies largeness if it is stable under small perturbations of the system; for systems of characters the answer is yes by a known convolution argument (de Leeuw, Katznelson and Kahane; Lust-Piquard). For C(𝕋), U(𝕋) and the disc algebra it is yes for all Bessel systems in L²(𝕋) (Nazarov; N139; N140). Completeness and Bessel''s inequality cannot be omitted: there are functionals on ℝ ⊕ c₀ without that inequality for which all finite subsystems are solvable with norm at most 2 and the whole system is not (with one function; with two functions it is). New as far as we can tell, except where names are given. Open: one function for general spaces and square-summable sequences outside the logarithmic class'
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
  - coefficient-problem-corrections
  target: duality-coefficient-problem-8
  progress: partial
  result: partial
  short_title: Finite subsystems decide Nazarov's coefficient problem in every Banach space up to a power of a logarithm; without loss with two functions in place of one, if the span of the system in X* is reflexive or 2-uniformly PL-convex, and for systems of eigenfunctions; open in general
  keywords:
  - finite-dimensional reduction
  - successive corrections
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
  recorded: '2026-12-30 00:46 PT'
  recorded_commit: '9477d62a'
```

## (b) `catalog/openness/E1_uncertainty.md`: one line at the end of each block

Block P014-Q3 (N141):

- 2026-12-30 (project result, `targets/duality-coefficient-problem-9/AUDIT.md`): status word unchanged, STILL OPEN. The bound L(K) ≤ C(ln(em))^(Cε) for d(K) ≥ 1−ε comes from successive corrections; the game that describes this method costs at least c(ε)(ln m)^(ε/12), so the method alone cannot answer the finite-dimensional question, even for dual constants close to 1 (no lower bound for L(K) follows). If each index may be served by one of log*(m)+1 vectors, there is no loss. If d(K) is close to 1, most sign vectors are close to a fixed multiple of K. d(K₁∘K₂) ≥ d(K₁)d(K₂) for a composition of bodies, and a tensor power principle. Hostile audit VALID, blind reconstruction PROVED at level 1; new as far as we can tell (balancing games: Spencer 1977; entropy: Mendelson and Vershynin 2003). Open: the finite-dimensional question, also for one fixed dual constant c₁ < 1.

Block P014-Q4 (N142):

- 2026-12-30 (project result, `targets/duality-coefficient-problem-8/AUDIT.md` and `targets/duality-coefficient-problem-9/AUDIT.md`): status word unchanged, STILL OPEN. If all finite subsystems are solvable with norm at most C₀ ≤ 1/(1−ε), ε small, then the whole system is solvable in X for all (a_j) with Σ a_j² (ln(e/a_j))^(Cε) < ∞, for every Banach space; before, the exponent had to be greater than 2. For no C₀ > 1 it is known whether every such space is large.

## (c) `catalog/recheck/LOG.md`: one entry

- 2026-12-30, 03:27 PT: **N141 and N142 stay partial: the exact strength of successive corrections for FD-Q3.** No label and no count changed.
  *N141:* items (xx)–(xxiii): lower bound for the correction game, log*(m)+1 vectors, random signs, compositions; item (xix): checks updated (exponent Cε found three times; second proof read by two readers). *N142:* item (xv), finite largeness with a constant close to 1.
  *Checks:* target `duality-coefficient-problem-9`: hostile audit VALID for all claims, blind reconstruction PROVED at level 1.
  *Paper:* new draft `coefficient-problem-corrections` (10 pages); two paper audits pending. Its Theorem 3 (all Banach spaces, exponents 33ε and 66ε) was put together by the integrator and needs the paper audit.

## (d) `PROGRESS.md`: entry for the section "Fourth run"

- 2026-12-30 03:27 PT — **N141, N142 (stay partial): what successive corrections can give.** For symmetric convex bodies K in the Euclidean unit ball of ℝ^m with dual constant d(K) ≥ 1−ε the bound L(K) ≤ C(ln(em))^(Cε) has the right order for its method: the corresponding game costs at least c(ε)(ln m)^(ε/12). So a proof or a counterexample for the finite-dimensional question FD-Q3 needs another idea, also for d(K) near 1. Without adding the corrections there is no difficulty: log*(m)+1 vectors reach every coordinate at a bounded cost. For N142: finite largeness with a constant close to 1 gives largeness up to a power Cε of the logarithm. `targets/duality-coefficient-problem-9/AUDIT.md`. New paper `coefficient-problem-corrections` (10 pages), draft. Open: FD-Q3.

## (e) `STATE.md`: text for the paragraph on the new partial results of the fourth run

`targets/duality-coefficient-problem-9` (N141, N142; 30 December, 03:27 PT): two-sided bound for the method of successive corrections, exponent of the order ε for d(K) ≥ 1−ε; log*(m)+1 vectors without a loss; random signs; tensor power principle. Paper `coefficient-problem-corrections`: draft, two paper audits pending. *Next steps for FD-Q3:* (1) an argument that treats several corrections by one vector, or uses that a body does not see the current vector (information game, `targets/duality-coefficient-problem-8/second_reading_E_2.md`, Part II); (2) condition (S) in `targets/duality-coefficient-problem-9/note_auditor_theorem_C.md`: a loss of level per stage that is summable; (3) a composition under which L is multiplicative.

## (f) Files (all in `EX/integration/n141B/`, with the relative paths of the repository)

| File | State | md5 |
|---|---|---|
| `problems/N141-duality-characterization-of-large-spaces-believe/problem.tex`, `problem.pdf` (23 pages) | changed; base md5 cd2f0e3d690895aa2e7c4993d819af84 | 88fcd9532756ecc09945664af4c6a6e3 |
| `problems/N142-is-largeness-determined-by-finite-subsystems/problem.tex`, `problem.pdf` (11 pages) | changed; base md5 c6dcb8501dc51e25a4afeb247d359185 | e05b3ab12624f85c96d00ec619c74913 |
| `paper/coefficient-problem-corrections/main.tex`, `main.pdf` (10 pages), `STATUS.md`, `code/` | new, draft | f1b4f29cc23fbd0a0829a866453f55f4 |
| `targets/duality-coefficient-problem-9/` | new folder: AUDIT.md, INTEGRATION.md, constructor_A.md, log_A.md, blind_statements_A.md, audit_hostile_A.md, blind_reconstruction_A.md, note_auditor_theorem_C.md, code/ | AUDIT.md fd83e97561c830abd949ebe4c586f8ae |
| `targets/duality-coefficient-problem-8/second_reading_E_2.md`, `second_reading_E_2_notes.md` | two new files for the existing folder | c3c7e92040df48aa648db057ba73be24 |
| `problems_yaml_N141_N142.yaml` | the two entries of part (a) | d473fa72946230895370322c4a77c92d |

## (g) What was not done, deviations, open points

1. **Not done, on purpose:** no change of `problems.yaml`, README, REPORT, OPEN_STATUS, PROGRESS, STATE or `catalog/`; no git write command.
2. **Paper in its own folder,** because all four earlier papers on these problems are final. Proofs from the blind reconstruction, which are shorter; list in `STATUS.md`. **Theorem 3 was in none of the checked files in this form** and needs the two paper audits. On the sheets the weaker, checked form is used (exponents Cε); the numbers 33ε and 66ε appear only with the word "draft".
3. **The two changes from the second reader** (`second_reading_E_2.md`, Section 5, joint form): I read them as (1) for N141, item (xix), all Banach spaces and the factor 1+Cε^(1/4), now with two readers; (2) for N142, the new item (xv).
4. **Modular text:** the new parts of the sheets stand between the comment lines `% BEGIN target 9` and `% END target 9` and can be exchanged alone if FD-Q3 is settled. The header of N141 has two sentences on this target, that of N142 two.
5. **Not used:** Proposition 6 of the target (linear noise; no blind reconstruction), the remarks marked as heuristic, the sketch on small d(K) in the second reader's Part II.
