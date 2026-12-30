Curated by Paata Ivanisvili

# INTEGRATION: target `sidon-spectra-uniform` (problems N132, N233, N127, N131, N142; constants on N130, N134; 29 December 2026, PT)

Contents: (a) proposed fields for `problems.yaml`; (b) lines for the openness blocks; (c) files changed or created; (d) what was not done, and points for the coordinator.

No status word is changed: all five problems stay `literature_status: STILL OPEN`; N132, N233, N131, N142 stay `progress: partial`, `result: partial`; N127 stays as it is.

## (a) Proposed fields for `problems.yaml`

### N132

`our_status` (complete new field; new are the block that begins with "New on 29 December 2026" and the last sentence):

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: for two spectra the answer is yes for all sets E of measure larger than 1/2. Let R(Γ) be the largest number of representations of a nonzero integer as a difference of two elements of Γ, and let C(E,Λ) be the best constant in ‖f‖² ≤ C(E,Λ)∫_E|f|² for functions f on the circle with spectrum in Λ. If Λ lies in a union of J sets Γ_j with R(Γ_j) ≤ R, then C(E,Λ) is bounded by a function of J, R and μ(E) for every measurable set E with μ(E) > 1 − 1/J. Equivalently, for every ε > 0 there is δ > 0, depending only on J, R and ε, such that |f| < δ‖f‖ on a set of measure less than 1 − 1/J + ε, for all these spectra and all f ≠ 0. New as far as we can tell for J ≥ 2, with a short self-contained proof on the sheet; J = 1 is Nazarov''s theorem. New on 29 December 2026: for all sets E of positive measure C(E,Λ) is bounded by a function of S, k and μ(E) if Λ is a union of k sets with Sidon constants at most S (in the sense of harmonic analysis: Σ|f̂(n)| ≤ S‖f‖_∞), without any condition on R; more generally by a function of k, R, a and μ(E) if Λ is a union of k sets Λ_j with R(Λ_j) ≤ R and ‖f‖_q ≤ aq‖f‖₂ for all even q. For every union of k sets with R(Λ_j) ≤ R there is such a bound if E is not rough, that is, if E lies in a fixed class of sets whose indicators can be approximated in every L^q by trigonometric polynomials φ with a bound for the L^q norm of Σ|φ̂(r)|e^(2πirx); one class contains all Boolean combinations of boundedly many dilates of arcs, another one all level sets {Re g > s} of polynomials g with bounded Sidon constant of the spectrum. The bounds are not explicit. New as far as we can tell; for each single set E finiteness was known (Bonami, Mikheev, Hare). For all sets E of positive measure a bound in terms of μ(E) was proved before if Λ lies in finitely many translates of one set Γ with R(Γ) ≤ R, uniformly in the translations; for anchored unions, including any two lacunary sequences; for every union if E is made of at most k arcs, uniformly in the spectra; and for spectra with few digits: if all elements of Λ have at most d nonzero digits, of size at most D, with respect to integers N_j with N_(j+1) ≥ (2D+2)N_j and log(N_(j+1)/N_j) ≥ κ₀ j^(d+κ), where κ₀, κ > 0, then C(E,Λ) is bounded by a function of d, D, κ₀, κ and μ(E), without any condition on R(Λ). There are unions of a lacunary sequence and a set with R = 1, built from graphs without 4-cycles, that cannot be split into clusters with bounded R and bounded interaction; so the cluster method behind the results on translates and anchored unions does not reach all unions. By the new result these unions satisfy one uniform bound if the lacunary sequence grows by factors of at least 3. The tool for spectra with few digits is a small-ball estimate that does not depend on the dimension: P(|f| ≤ ε) ≤ Cε^c for L²-normalized trigonometric polynomials f on 𝕋ⁿ with at most d active variables, of degree at most D, in every monomial, where C and c depend only on d and D. New as far as we can tell in this generality; with a power of 1/log(1/ε) in place of ε^c it follows from the inequality of Carbery and Wright (2001), and for linear sums it is due to Ullrich (1988) and Favorov (1998). The weak and the strong form of the question are equivalent; they are also equivalent to a uniform bound for the number of large singular values of the cross compression, and to the constants for unions of k arcs staying bounded as k grows. In the cube model {0,…,n−1}^r, unions of two such sets whose points differ pairwise in at least κr coordinates satisfy a power small-ball bound; for fixed n and a fixed measure level the constants are also bounded for spectra in Hamming balls of bounded radius. The results of 29 December 2026 are in the paper sidon-spectra-uniform (draft, paper audit pending), those on sets of measure larger than 1/2, on spectra with few digits and on the cube model in the paper zygmund-union-large-sets, the other ones and further results in the paper zygmund-union (version 2). Open: the question for μ(E) ≤ 1/2, already for two sets with R = 1 (B₂-sets, whose Sidon constants are not bounded); in a sequence of counterexamples the Sidon constants tend to infinity, and no subsequence of the sets E lies in one of the classes above'
```

`short_title` (complete new field):

```yaml
  short_title: 'Quantitative Zygmund theorem for a union of two spectra: the constant depends only on the measure of E if this measure is larger than 1/2, or if both spectra have bounded Sidon constants; open for general spectra and smaller sets'
```

`papers`: add `sidon-spectra-uniform`. `status_refs`: keep the three present entries and add

```yaml
  - label: J. Bourgain, Bull. Soc. Math. France 111 (1983), 421–428 — every Sidon set is a finite union of sets without nontrivial relations of bounded length; used in the proof for spectra with bounded Sidon constant
    url: https://doi.org/10.24033/bsmf.1996
    locator: Propositions 3.1, 3.2
  - label: K. E. Hare, Colloq. Math. 56 (1988), 367–381 — C(E,Λ) is finite for each set E of positive measure if Λ is a uniformizable Λ(2)-set; the constant depends on E
    url: https://doi.org/10.4064/cm-56-2-367-381
    locator: Theorems A, B
  - label: M. Déchamps-Gondim, Ann. Inst. Fourier 22 (1972), no. 3, 51–79 — quotes a theorem of A. Bonami (oral communication), C(E,Λ) is finite for each set E of positive measure if Λ is a Sidon set; the constant depends on E
    url: https://doi.org/10.5802/aif.424
    locator: Remarque 6.2
  - label: Z. Wang, preprint (28 December 2026, unrefereed) — limit laws for sums over Sidon spectra; with Turán's lemma and Hare's theorem they give a second proof for spectra with bounded Sidon constant
    url: https://doi.org/10.5281/zenodo.25705938
    locator: Section 3.4, Theorem 5.1
```

### N233

`our_status` (complete new field; new are the block "Fourth pass" and the last sentences):

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: with probability → 1 the inequality of the question holds for all sets E of positive measure and all polynomials with at most B log n terms, for every p < 1 and every B (fourth pass, 29 December 2026, see below); open for polynomials with more terms. Further results: the question reduces to unions of at most n−1 arcs; arithmetic progressions in A_n force any admissible F to satisfy F(m) ≲ m^{2ℓ−1} (ℓ = ⌈2/(1−p)⌉ − 1 ≥ 4); with probability → 1 a uniform bound holds for every dilate of a union of up to ~n^{1−p−ε} arcs, with sharp exponents for arcs and periodized arcs; at fixed confidence, large sets and every fixed set (via Bourgain–Talagrand), and (Theorem 1.10 of the paper random-sparse-zygmund, checked by both paper audits) every dilate of a union of up to ~n^{2(1−p)−ε} arcs. Second pass: every fixed set chosen independently of the spectrum is controlled with high probability uniformly and at a polynomial rate without Bourgain (sharp exponent: the arc), and so are polynomial-size deterministic families; at every confidence level below one, all bounded-rank Bohr-type sets with up to ~n^((1−p−ε)/K) arcs per coordinate, which settles the open test family of rank-2 boxes in that paper (new as far as we can tell). Third pass, for polynomials with few terms (at most s_n terms, s_n → ∞ slowly): the question is equivalent, except for one value of p, to a deterministic small-ball estimate (D_β) for polynomials on tori: Laurent polynomials Q on tori of all dimensions, with exponent sets M satisfying rank Y ≥ β|Y| for every Y ⊂ M, are uniformly small only on small sets, that is, sup Haar{|Q| ≤ η‖Q‖₂} → 0 as η → 0. Fourth pass: (D_β) is true for every β > 0, because by Horn''s theorem M is a union of ⌈1/β⌉ linearly independent sets, which have Sidon constant 1, and by the uniform Zygmund theorem for Sidon sets (see N132). So for few terms the answer is yes for every p < 1. Moreover, with probability 1 − O(1/n) every subset X of A_n with at most B log n elements contains a quasi-independent set with at least α(p,B)|X| elements; by a theorem of Pisier the Sidon constants of these X are bounded, and the same theorem gives the inequality for all polynomials with at most B log n terms. The function F is not explicit. New as far as we can tell; the proof for B log n terms was found in the hostile audit and checked by one more reader, and it is in the paper sidon-spectra-uniform (draft, paper audit pending). Open: the question itself, for general (adaptive) sets and polynomials with more than B log n terms; the order log n is the limit of this method, because a subset of {1,…,n} with bounded Sidon constant has O(log n) elements. Paper random-sparse-zygmund final (version 2 with the second pass)'
```

`short_title` (complete new field):

```yaml
  short_title: 'Zygmund-type inequality for random sparse spectra: true for all sets E and all polynomials with at most B log n terms, and for all polynomials for many classes of sets E; open in general'
```

`papers` (the entry has no such field at present; `random-sparse-zygmund` is the target): if the field is added, `random-sparse-zygmund` and `sidon-spectra-uniform`. `status_refs`: keep the present entry and add

```yaml
  - label: G. Pisier, Bull. Amer. Math. Soc. 8 (1983), 87–89 — a set is a Sidon set if and only if every finite subset contains a quasi-independent set of proportional size; used for the polynomials with at most B log n terms
    url: https://doi.org/10.1090/S0273-0979-1983-15092-9
```

### N127

`our_status` (complete new field; new are the sentence "For all sets Λ with a bounded Sidon constant …" and the words "even for Sidon sets" at the end):

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — disproved as printed for every p > 4: uniform log-integrability (c)_p does not imply Λ(p−ε) if ε is small; the other implication, from Λ(p)-sets to log-integrability, is open for every pair of exponents, and so is (c)_p ⇒ Λ(q) for 2 < q ≤ 4, q < p. Here (c)_p means that the integral of log^((p−2)/2)(1 + 1/|f|) is bounded over all f with ‖f‖₂ = 1 and spectrum in Λ. The source prints one conjecture with two implications, each with a loss of ε; it is false as printed because one of them fails, and this says nothing about the other one. For every q > 4 there is a set Λ of positive integers with all differences distinct that satisfies (c)_p for every p > 2, even with μ{|f| ≤ e^(−u)} ≤ C e^(−c√u) for all these f, but is not a Λ(q)-set. There is also one Λ(4)-set that satisfies the same bound for μ{|f| ≤ e^(−u)}, hence (c)_p for every p > 2, and is not a Λ(q)-set for any q > 4 (random subsets of cubes at the critical density; the boundedness of the Λ(4)-constant of these subsets is a case of a theorem of Demeter, Jung and Ryou). Tool: a power small-ball estimate, uniform in the dimension, for polynomials on the torus whose frequencies are pairwise far apart in the Hamming distance and form a set with bounded Λ(4)-constant. In the open implication the loss of ε is necessary: for every p > 2 there is a Λ(p)-set that carries a smooth function f ≠ 0 with divergent integral of log^((p−2)/2)(1 + 1/|f|). Further results: for all p, q > 2 each implication is equivalent to a uniform statement for finite sets of frequencies; (c)_p for some p > 2 forces a Λ(2)-set; necessary conditions for (c)_p (arithmetic progressions, Hilbert cubes); for general orthonormal systems the implication from (c)_p to Λ(q) is false for all p, q > 2. For all sets Λ with a bounded Sidon constant μ{|f| ≤ η} tends to 0 with η, uniformly in f with ‖f‖₂ = 1 and spectrum in Λ and in Λ (29 December 2026, see N132); this is, as far as we can tell, the first uniform form of Mikheev''s theorem for this class, but it has no rate, so it decides none of the open implications. New as far as we can tell, with credits to Hajela, Hare, Mikheev, Fournier, Astashkin and Mandelbrojt. Open: Λ(p) ⇒ (c)_q for every pair 2 < q < p, even for Sidon sets, and (c)_p ⇒ Λ(q) for every pair 2 < q < p with q ≤ 4'
```

`short_title`: no change. `papers`: add `sidon-spectra-uniform` (item (8) of the sheet). `status_refs`: no change is necessary; optional, because item (2) of the sheet now mentions it:

```yaml
  - label: M. Lewko, preprint (28 December 2026, unrefereed) — announces a Λ(2)-set that is not a Λ(p)-set for any p > 2 (abstract read)
    url: https://hexagonmath.org/2612.10057
```

### N131

`our_status` (complete new field; new are the second sentence and the last part):

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: the printed inequality (exponent π/2) is false, by the classical asymptotics for two intervals (essentially known: Reznikov 2010); the open question is whether the exponent π is right for all sets E, Σ of finite measure. For two arbitrary sets of finite measure the exponent is at most 8 log 2 = 5.545…: for every δ > 0 there is A_δ with C(E,Σ) ≤ A_δ·exp((8 log 2+δ)|E||Σ|) (29 December 2026; the source has 10.6). The proof is Nazarov''s, with a theorem of Akhtari and Vaaler (2019) on Mahler measures of sparse polynomials in place of his Turán lemma; new as far as we can tell. In the same way the constants 66 and 33 in his theorem on the distribution of |f| and |f̂| are replaced by 8 log 2+δ and 4 log 2. For special sets the exponent π is proved: if Σ lies in boundedly many intervals that are far apart compared with their length, then for every q and every η ∈ (0,1] there are K and C, depending only on q and η, such that C(E,Σ) ≤ C·exp((π+η)·b·|E|) for every measurable E of finite measure whenever Σ is contained in at most q intervals of length at most b with mutual distances of at least K·b (the exponent π·b·|E| is best possible if Σ contains an interval of length b; the K of the proof is enormous). For boundedly many intervals at arbitrary positions there is a reduction: if Σ is contained in at most q intervals of length at most b, then every E with 0 < |E| < ∞ can be replaced by a union E* of at most Q₀(q,η,κ) intervals with |E*| ≤ |E|/(1−κ) at the cost of a factor C(q,η,κ)·exp(η·b·|E|). Both statements hold with E and Σ exchanged and are new as far as we can tell. Earlier result: the exponent is π if one of the two sets is an interval (short corollary of Tikhonov–Yuditskii 2020; for these pairs an unrefereed 2026 preprint of Abreu and Speckbacher gives more: two intervals are exactly the worst case). Open: two general sets, where only π ≤ optimal exponent ≤ 8 log 2 is known; already the case that Σ consists of two intervals whose distance is comparable to their lengths'
```

`short_title` (complete new field):

```yaml
  short_title: 'Exponent in the Amrein–Berthier–Nazarov uncertainty inequality: the printed value π/2 is false; at most 8 log 2 for all sets; π is right if one set is an interval or a union of few, far apart intervals; open for two general sets'
```

`status_refs`: keep the three present entries and add

```yaml
  - label: S. Akhtari, J. D. Vaaler, Int. J. Number Theory 15 (2019) — |c_j| ≤ binom(N,j)·M(f) for polynomials with N+1 terms; the tool for the exponent 8 log 2
    url: https://arxiv.org/abs/1810.12413
    locator: Theorem 1.1, Corollary 1.1
```

### N142

`our_status`: complete new field; new is the second sentence (and "with one function" in the third and in the last one).

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: for every Banach space the answer is yes up to a power of the logarithm. If all finite subsystems are solvable with norm at most C₀ and γ > 2 + 4 log₂ C₀, then |(F,ψ_j)| ≥ a_j for all j is solvable in X for all 0 < a_j ≤ 1 with Σ a_j² (ln(e/a_j))^γ < ∞, in particular for all sequences in ℓ^p, p < 2 (a case of the theorem on N141; no compactness is used). With two functions in place of one nothing is lost: for every Banach space, all square-summable a_j > 0 and all ε ∈ (0,1) there are F, F′ ∈ X with max(|(F,ψ_j)|, |(F′,ψ_j)|) ≥ a_j for all j, ‖F‖ ≤ (1+ε)C₀(Σa_j²)^(1/2) + ε and ‖F′‖ ≤ ε (29 December 2026, elementary; new as far as we can tell). Without any loss and with one function the answer is yes for lattice norms, L²-closed unit balls, ℓ²-sums of finite blocks, and whenever all interval sections of the closed coefficient body are uniformly large (e.g. uniformly bounded coordinate projections); if the closed span of the ψ_j in X* is isomorphic to a 2-uniformly PL-convex space (complex scalars), or to a subspace of L¹ or a 2-uniformly convex space (real scalars), because then inf_j ‖ψ_j‖_{X*} > 0 alone implies largeness (see N141), so for all Bessel systems if X is C(T) or a quotient of C(T), and for complex scalars if X is any C*-algebra; and for complex scalars if the finite largeness comes from uniformly bounded operators from duals of 2-uniformly PL-convex spaces. For homogeneous Banach spaces on the circle finite largeness implies largeness if it is stable under small perturbations of the system; for systems of characters the answer is yes by a known convolution argument (de Leeuw, Katznelson and Kahane; Lust-Piquard). For C(𝕋), U(𝕋) and the disc algebra it is yes for all Bessel systems in L²(𝕋) (Nazarov; N139; N140). Completeness and Bessel''s inequality cannot be omitted: there are functionals on ℝ ⊕ c₀ without that inequality for which all finite subsystems are solvable with norm at most 2 and the whole system is not (with one function; with two functions it is). New as far as we can tell. Open: one function for general spaces and square-summable sequences outside the logarithmic class'
```

`short_title` (complete new field):

```yaml
  short_title: 'Finite subsystems decide Nazarov''s coefficient problem in every Banach space up to a power of a logarithm, without loss with two functions in place of one, and without loss if the span of the system in X* is 2-uniformly PL-convex; open in general'
```

`papers`, `status_refs`: no change (the new section is in `coefficient-problem-banach`).

### N130 and N134 (constants only; the sheets were not in this task)

No change of the fields is proposed. Suggested additions to the two sheets, for the helpers who work on them:

- N130, "Previous results", item "Two-sided decay in distribution", at the end: "The constants $66$ and $33$ can be replaced by $8\log2+\delta$ (with $\frac1{130}$ replaced by a constant $A_\delta^{-1}$) and by $4\log2=2.772\ldots$; see problem N131 and Section~6 of \texttt{paper/abn-constant}."
- N134, "Previous results", item "In the source", after the sentence on the two-sided analogue: the same sentence.

## (b) Lines for `catalog/openness/*`

`E1_uncertainty.md`, block P005-Q3 (N132), at the end:

- 2026-12-29 (project result, `targets/sidon-spectra-uniform/AUDIT.md`): status word unchanged, STILL OPEN; the open part is still μ(E) ≤ 1/2, already for two B₂-sets (R = 1). New for all E of positive measure (hostile audit and blind reconstruction VALID): C(E, Λ) is bounded by a function of S, k and μ(E) if Λ is a union of k sets with Sidon constants at most S (Σ|f̂(n)| ≤ S‖f‖_∞), without a condition on R; and for all unions of k sets with R(Λ_j) ≤ R if E lies in a fixed class of sets that are not rough. With fewer checks (by-product of the blind reconstruction, and one corollary of the paper): the same if R(Λ_j) ≤ R and ‖f‖_q ≤ aq‖f‖₂ for all even q; so the unions built from graphs without 4-cycles satisfy one uniform bound for all r_v that grow by factors of at least 3. No explicit bounds. Literature (searches of 2026-12-29): no uniform estimate of this kind in print; Z. Wang, DOI 10.5281/zenodo.25705938 (28 December 2026, unrefereed) has limit laws for Sidon sums from which a second proof follows. Sheet N132, items (xiii)–(xv); paper `paper/sidon-spectra-uniform` (draft).

`E1_uncertainty.md`, block P004-Q3 (N127), at the end:

- 2026-12-29 (project result, `targets/sidon-spectra-uniform/AUDIT.md`): status word unchanged. For all Λ with a bounded Sidon constant C(E, Λ) is bounded by a function of μ(E), uniformly in Λ; no rate, so no implication of the conjecture is decided, and K_q(Λ) < ∞ is not known for Sidon sets (unless R(Λ) < ∞ and q < 3). Literature: M. Lewko, Hexagon 2612.10057 (28 December 2026, unrefereed, abstract read) announces a Λ(2)-set that is not a Λ(p)-set for any p > 2; line added to item (2) of the sheet N127.

`E1_uncertainty.md`, block P005-Q1 (N131), at the end:

- 2026-12-29 (project result, `targets/sidon-spectra-uniform/AUDIT.md`): status word unchanged, STILL OPEN in the corrected form. For all sets of finite measure C(E, Σ) ≤ A_δ e^{(8 log 2+δ)|E||Σ|}, so π ≤ κ* ≤ 8 log 2 = 5.545 (before: 10.6); hostile audit and blind reconstruction VALID; new as far as we can tell. Tool: S. Akhtari, J. D. Vaaler, Int. J. Number Theory 15 (2019), Theorem 1.1. The same constants, 8 log 2+δ and 4 log 2, replace 66 and 33 in P005, Corollary 2.3. Paper: `paper/abn-constant`, version 2.0, Section 6 (paper audit pending).

`E1_uncertainty.md`, block P014-Q4 (N142), at the end:

- 2026-12-29 (project result, `targets/sidon-spectra-uniform/AUDIT.md`): status word unchanged, STILL OPEN. For every Banach space finite largeness gives two functions F, F′ with max(|(F, ψ_j)|, |(F′, ψ_j)|) ≥ a_j for all j, the second one with arbitrarily small norm (hostile audit and blind reconstruction VALID; elementary; new as far as we can tell). Open: one function. Sheet N142, item (x); paper `paper/coefficient-problem-banach`, version 2.1, Section 8 (paper audit pending).

`W001_unsolved_page.md`, block W001-Q5 (N233), at the end:

- 2026-12-29 (project result, `targets/sidon-spectra-uniform/AUDIT.md`): status word unchanged, STILL OPEN. The small-ball estimate (D_β) is true for every β > 0 (hostile audit and blind reconstruction VALID), so for polynomials with few terms the answer is yes for every p < 1. With probability 1 − O(1/n) the inequality holds for all E of positive measure and all polynomials with at most B log n terms, for every B (proof of the hostile auditor, checked by one more reader). Open: polynomials with more terms. Sheet N233, item (x).

## (c) Files changed or created

Created:
- `paper/sidon-spectra-uniform/main.tex`, `main.pdf`, `STATUS.md`
- `targets/sidon-spectra-uniform/AUDIT.md`, `targets/sidon-spectra-uniform/INTEGRATION.md`

Changed:
- `paper/abn-constant/main.tex`, `main.pdf`, `STATUS.md`, `REVISIONS.md` (version 2.0, new Section 6)
- `paper/coefficient-problem-banach/main.tex`, `main.pdf`, `STATUS.md`, `REVISIONS.md` (version 2.1, new Section 8)
- `problems/N132-quantitative-zygmund-theorem-for-a-union-of-two/problem.tex`, `problem.pdf`
- `problems/N233-uniform-zygmund-type-inequality-for-random-spars/problem.tex`, `problem.pdf`
- `problems/N127-kislyakov-type-conjecture-p-sets-versus-uniform/problem.tex`, `problem.pdf`
- `problems/N131-sharp-exponent-in-the-amrein-berthier-nazarov-in/problem.tex`, `problem.pdf`
- `problems/N142-is-largeness-determined-by-finite-subsystems/problem.tex`, `problem.pdf`

Not touched: `targets/union-two-spectra-3`, `targets/semi-one-sided-7`, `problems.yaml`, `README.md`, `REPORT.md`, `OPEN_STATUS.md`, `PROGRESS.md`, `STATE.md`, `catalog/openness/*`, the sheets N130 and N134.

## (d) What was not done, and points for the coordinator

1. **Paper audits are pending** for `paper/sidon-spectra-uniform` (whole paper), for Section 6 of `paper/abn-constant` and for Section 8 of `paper/coefficient-problem-banach`. The points to attack are in the three STATUS files.
2. **Statements with fewer readers.** Not in the audited text, but in the paper and on the sheets, with a remark there: Theorem 1.2(a) in the general form (by-product of the blind reconstruction), Corollary 1.4 with B log n terms (from Section 1.9 of the hostile audit), Proposition 7.1(b) for all Sidon spectra, Corollary 1.5 (sums of two elements of a dissociate set; items (xv) of N132), Section 9.3 (second proof through Wang's preprint, with "no elements of small order" in place of connectedness). A short second check of Corollary 1.5 and of Proposition 7.1(b) would be useful before the status panel reads N132.
3. **No explicit function F** (no rate). Not tried, by the rule on constants.
4. The sheets N130 and N134 were not changed; the proposed sentence is under (a).
5. The companion papers `zygmund-union-large-sets`, `zygmund-union`, `random-sparse-zygmund` and `large-spaces`, `coefficient-problem-u` say in their "open" paragraphs what was open on 22 December. They could get one sentence each with a pointer to the new results (for example `zygmund-union-large-sets`, "What remains open": the pairs of its Theorem 2 are now settled for all sequences with ratio at least 3; `random-sparse-zygmund`: polynomials with at most B log n terms). Not done, because these papers are final and were not in the task.
6. For the sheet N127 the TeX package for Cyrillic had to be installed on this machine (`texlive-lang-cyrillic`).
