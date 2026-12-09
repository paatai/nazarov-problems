STATUS (2026-12-09 10:13 PT): fourth pass VERIFIED (hostile D + blind D levels 1–2): every fixed m gives a C(m)-good pair for P_{n−1} ⊕ e_D P_{m−1} uniformly in n, D (C(2) = 8.88, C(3) = 5266), hence C(min(n,m)); separated clusters explicit. N187 PARTIAL (stronger); open: m ≍ n.
STATUS (2026-12-08 20:50 PT): VERIFIED (hostile + blind), two passes: progressions, separated sets, coarse lattices, limits, clusters with large gaps (first pass); Theorem B1 — a point of multiplicity n plus one point at any distance has a 3.31-good pair — with Lemma 3.3 (Jacobi–Anger partial sums) and Proposition B2 (second pass; AUDIT.md). N187 PARTIAL; open: the general case, two clusters at D ≍ n.
# NOTE — bounded orthonormal bases of span{e^{iξ_j x}} after a bounded change of density (N187 = P054-Q1)

Status: locked note, version 1 (2026-12-08). Written from `catalog/papers/P054.md`, the openness block "### P054-Q1" in
`catalog/openness/G_prob_comb.md` (status STILL OPEN), the arXiv v1 TeX `data/src/P054/main.tex` and its text
`data/pdf/P054.txt`. Constructor A's results are in `constructor_A.md` (not yet audited). Problem A remains open; proved
(unaudited): APs of every step, separated sets, coarse-lattice subsets, polynomial clusters with gaps ≥ 7n^{9/4}.
Minimal open case: two polynomial clusters at gap ≍ cluster size (TC); numerics favour a positive answer there.

## 1. Source

F. Nazarov, R. Oberlin, C. Thiele, *A Calderón–Zygmund decomposition for multiple frequencies and an application to an
extension of a lemma of Bourgain*, arXiv:0912.3010v1 [math.CA] (15 Dec 2009); Math. Res. Lett. 17 (2010), no. 3, 529–545.
Location: §1 (Introduction), the paragraph right after Theorem 1.1; p. 2 of the arXiv v1 PDF; `main.tex` lines 169–181.
Verbatim:
> The exponents of $N$ in this theorem are optimal. The condition (\ref{meanzero}) means that the functions $f_I$ and
> $f_I-b_I$ induce the same linear functional on the subspace $H$ of $L^2(I)$ spanned by the functions $e^{i\xi_jx}$. The
> Riesz representation theorem then provides the optimal choice of $f_I-b_I$ as an element in $H$. The desired bounds for
> $f_I-b_I$ follow from an elegant estimate by Borwein and Erdelyi \cite{borwein06nti}. A different approach to proving these
> bounds is to find a perturbation of the inner product of $H$ which permits an orthonormal basis consisting of functions with
> universally bounded $L^\infty$ norm, independent of $N$. We are able to construct such a basis in the well separated case
> that is thoroughly discussed in \cite{demeter09osm}, namely $\xi_j-\xi_{j-1}>|I|^{-1}$ for all $j$, and in the well
> localized case when $\xi_N-\xi_1\le C_\epsilon N^{1-\epsilon}|I|^{-1}$. However, we do not know a construction for such a
> basis in general, and the strength of the argument by Borwein and Erdelyi is to circumvent the need for it.

Context in the source. Theorem 1.1 (`main.tex` 144–167): ξ_1 < … < ξ_N real, f ∈ L¹(ℝ), λ > 0; f = g + Σ_I b_I with
Σ|I| ≤ CN^{1/2}‖f‖_1/λ, (2) ‖g‖_2² ≤ C‖f‖_1N^{1/2}λ, (3) ‖f_I‖_1 ≤ C|I|λ, (4) ‖f_I − b_I‖_2 ≤ C|I|^{1/2}λN^{1/2},
(5) ∫ b_I e^{iξ_jx}dx = 0, supp b_I ⊂ 3I (concentric triple). The needed estimate is (9) (`main.tex` 264–266, p. 3):
‖v‖_{L^∞(I)} ≤ N^{1/2}|I|^{−1/2}‖v‖_{L²(3I)} for v ∈ span{e^{iξ_jx}} (Borwein–Erdélyi, Proc. AMS 134 (2006) 3243–3246;
proof sketched in §2: average Σ|v_j|² of an L²(I)-ONB to find x_0, then translate). Reference [4] = demeter09osm =
C. Demeter, "On some maximal multipliers in L^p", Rev. Mat. Iberoam. (to appear in 2009).
The openness block reports that the published version says the estimate would follow from an "(almost) orthonormal basis …
or an appropriate perturbation of the Hilbert space" (not checked locally: only arXiv v1 is stored).

Normalisation remark. Theorem 1.1 and the quoted paragraph use e^{iξ_jx}; the proof in §2 and §§3–4 use e^{2πiξ_jy} (e.g.
Prop. 4.1 assumes ξ_{j+1} > ξ_j + 1 with e^{2πiξ_jy}). For the general question this is irrelevant (all real configurations
are allowed). For the separated special case it matters: "ξ_j − ξ_{j−1} > |I|^{−1}" is Ingham-safe on 3I only in the 2π
normalisation, i.e. separation > 2π/|I| for e^{iξx}. With e^{iξx} and separation 1, {e^{iξ_jx}} is in general not a uniform
Riesz sequence on 3I (density 1 > 3/(2π)).

## 2. Precise statement (notation used by all roles)

- I = [0,1], 3I = [−1,2] (scaling x ↦ (x − a)/|I|, ξ ↦ ξ|I| reduces any I to this; the bound becomes C|I|^{−1/2}).
- Ξ = {ξ_1 < … < ξ_N} ⊂ ℝ, e_ξ(x) = e^{iξx}, H = H(Ξ) = span{e_ξ : ξ ∈ Ξ} (dimension N on every interval).
- A weight w is **C-admissible** if w is measurable and C^{−1}1_I ≤ w ≤ C1_{3I} a.e.
- A **C-good pair** for Ξ is (w, (u_1,…,u_N)) with w C-admissible, (u_j) an orthonormal basis of H in L²(w), and
  sup_{x∈I}|u_j(x)| ≤ C for all j.

**Problem A (fixed interpretation; the catalogue/openness reading).** Is there an absolute C such that every N ≥ 1 and every
Ξ admit a C-good pair?

**Problem B (weaker, "comparable inner product" / almost-ONB reading).** Is there an absolute C such that H has a basis
(u_j) with sup_I|u_j| ≤ C and C^{−1}‖Σa_ju_j‖²_{L²(I)} ≤ ‖a‖²_{ℓ²} ≤ C‖Σa_ju_j‖²_{L²(3I)} for all a ∈ ℂ^N? (Equivalently: a
Hermitian inner product on H with C^{−1}‖v‖²_{L²(I)} ≤ ‖v‖_*² ≤ C‖v‖²_{L²(3I)} that has an ONB bounded by C on I.)

**Problem A(w_0) (stronger, fixed weight).** For a fixed weight w_0 (e.g. 1_{3I}, or the semicircle weight on 3I), does
H(Ξ) have an L²(w_0)-ONB bounded by C on I, uniformly in Ξ?

Implications: A(w_0) ⟹ A ⟹ B (same C) ⟹ Nikolskii ‖v‖_{L^∞(I)} ≤ C^{3/2}N^{1/2}‖v‖_{L²(3I)} (known with constant 1, (9)).
Ambiguities fixed: (i) "perturbation of the inner product" = admissible weight (A); B is recorded as the weaker variant.
(ii) normalisation (§1). (iii) The lower bound w ≥ C^{−1} on I is not needed for the application (Theorem 1.1 only needs
w ≤ C1_{3I} and bounded u_j on I) but is part of A. (iv) Boundedness is required on I only; on 3I∖I the u_j may be large,
and must be (see §5).

## 3. Known results (exact statements)

1. (Borwein–Erdélyi; NOT (9), constant 1) ‖v‖_{L^∞(I)} ≤ N^{1/2}|I|^{−1/2}‖v‖_{L²(3I)}, v ∈ H. Equivalently the
   Christoffel function of (H, L²(3I)) satisfies K(x,x) ≤ N/|I| on I. Hence any L²(1_{3I})-ONB is bounded by √N on I:
   Problem A holds with C = √N (trivially non-uniform).
2. (NOT, claimed, proof not included) A bounded ONB for a perturbed inner product exists if (a) ξ_j − ξ_{j−1} > |I|^{−1}
   (normalisation as in §1), or (b) ξ_N − ξ_1 ≤ C_εN^{1−ε}|I|^{−1}.
3. (Ingham 1936) If ξ_{j+1} − ξ_j ≥ γ > 0 and J is an interval with |J| > 2π/γ, then
   A‖a‖² ≤ |J|^{−1}∫_J|Σa_je^{iξ_jx}|² ≤ B‖a‖² with A, B > 0 depending only on γ|J|.
4. Openness (block P054-Q1, searches 2026-12-06): STILL OPEN; none of the 34 citing works constructs such a basis.
5. Classical inputs used below: Legendre bound (sin θ)^{1/2}|P_n(cos θ)| < (2/(πn))^{1/2}, 0 < θ < π, n ≥ 1 (Szegő,
   Orthogonal Polynomials, Thm 7.3.3); Szegő recursion and Geronimus polynomials (constant Verblunsky coefficients; Simon,
   OPUC Part 1, §1.6).

## 4. Case split / sub-questions

(a) Confluent limit (all ξ_j coalesce; H → polynomials of degree < N): Legendre ONB of L²(3I), bounded on I. Tractable.
(b) Separated: ξ_{j+1} − ξ_j ≥ γ_0 (explicit absolute γ_0): smooth weight, Gram matrix G = Id + E with Schur norm of E ≤ 1/2,
    G^{−1/2} by Neumann series in the ℓ¹-column algebra. Tractable; covers NOT's case (a).
(c) Subsets of a lattice ξ_0 + δℤ with δ ≥ 2π/3: exact orthogonality on an interval of length 2πm/δ ∈ [1,3]. Trivial.
(d) Arithmetic progressions ξ_j = ξ_0 + jδ, any δ > 0: polynomials in z = e^{iδx} on an arc of the circle; the regime
    N^{−ε} ≪ δ < 1 is covered by neither NOT case. Mechanism: Geronimus polynomials (constant Verblunsky coefficients),
    whose weight lives exactly on the arc of 3I. Tractable.
(e) Mixtures (well separated blocks, each of type (a)–(d)): gluing needs a common weight and cross-block almost
    orthogonality. A block of n frequencies of width Λ has effective bandwidth ≍ max(n, Λ) on 3I (superoscillation;
    heuristic), so the gaps must be compared with block sizes, not with 1. This is where the general problem sits.
    Done: confluent clusters with gaps ≥ 7n_*^{9/4} (constructor_A Thm 6.3; ≥ 4.6n_*² conditional on a classical Bessel
    bound, Thm 6.3'). Minimal open instance: the two-cluster space
    P_{n−1} ⊕ e^{iDx}P_{n−1} with D ≍ n (constructor_A §6.3, "TC"); a counterexample to TC would refute Problem A.
(f) Small N: C = √N by item 3.1; nothing to do.
(g) Fixed-weight version A(1_{3I}): by item 3.1 every L²(1_{3I})-ONB satisfies max_j sup_I|u_j| ≥ λ := max_I(K(x,x)/N)^{1/2}
    and λ ≤ 1, so A(1_{3I}) is a "flat basis" problem for the kernel curve (constructor_A Rem 6.6). Frequency-ordered
    Gram–Schmidt (exponential analogue of Legendre) is ≤ 1.14 on I in all tests except the two-cluster family at D = n,
    where it grows slowly (0.98 → 1.32 for N = 32 → 128); numerically optimised ONBs stay at ≈ 1.01–1.03·λ ≈ 0.49 there
    (N ≤ 128). Sub-question: construct a flat basis at the two-cluster scale.
(h) Reduction (constructor_A Cor 1.5): Problem A ⟺ the same for subsets of lattices δℤ, δ < 2π/3, i.e. lacunary polynomials
    span{z^k : k ∈ K} on circular arcs, uniformly in the arc and K.

## 5. Forbidden / false routes

- Exponentials as an (almost) orthonormal basis: impossible below separation 2π/3 on 3I (a uniform Riesz sequence of
  exponentials in L²(J) has upper density ≤ |J|/(2π)); clustered and intermediate regimes need non-exponential bases.
- Weights supported in I, or boundedness on all of supp w: impossible already in the confluent limit (for w ≤ C1_{[a,b]}
  the polynomial Christoffel function at b is ≥ N²/(C(b−a)), so some u_j has |u_j(b)| ≥ (N/(C(b−a)))^{1/2}).
- Comparing weights: w ≍ w_0 does not transfer boundedness of orthonormal polynomials (Steklov problem: Rakhmanov 1979;
  Aptekarev–Denisov–Tulyakov, JAMS 2016). Christoffel-function comparison gives only the Nikolskii level √N.
- Random unitary rotation of an ONB: only √(log of a net size) on I, and the net size grows with the bandwidth; not uniform.
- Taylor-approximating e^{iξx} by polynomials of degree ≍ bandwidth: useless when N ≫ bandwidth (the effective degree is N).
- Löwdin orthonormalisation G^{−1/2} of the exponentials: grows with N already for APs of small step (numerics).
- Frequency-ordered Gram–Schmidt for a fixed weight (1_{3I} or semicircle) as a universal construction: numerically grows in
  the two-cluster family with gap = cluster size (constructor_A §7.2). Not evidence against A(1_{3I}): optimised ONBs of
  the same spaces are flat (§7.4). Do not read GS growth as a counterexample.
- Schur-norm gluing with weights having square-root edges (Geronimus, semicircle): decoupling needs gaps ≍ n² (measured
  D* ≈ 0.4–0.7n²), far above the effective-bandwidth scale n; it cannot reach the critical regime.

## 6. Claims ledger

**Coordinator's verdict (2026-12-08 12:16 PT; `AUDIT.md`):** VERIFIED (hostile audit + blind reconstruction): Theorem 5.1 (all arithmetic
progressions; new as far as we can tell), Theorem 4.3 (the source's separated case, explicit constants), Proposition 3.1, Lemma 1.4 with
Proposition 2.1, Theorem 6.3 (unconditional); Theorem 6.3′ unconditional by Watson §13.74 (hostile + one proof). Fixes F1–F5 in `audit_hostile.md`.
**N187 PARTIAL.** The tags below are constructor A's original tags.

Tags: [proved] (pointer; all constructor A, NOT yet audited) / [conditional on X] / [numerical] / [failed] / [to prove] / [open].
- L1 [proved, constructor_A §1, Lemmas 1.1–1.4, Cor 1.5, Rem 1.6] A(w_0) ⟹ A ⟹ B ⟹ Nikolskii; rescaling lemma; good pairs
  pass to limits incl. confluent ones; reduction to lattice subsets; 3I∖I is necessary and no ONB is bounded on all of 3I.
- L2 [proved, §2 Prop 2.1] Confluent (polynomial) case, w = 1_{3I}: Legendre ONB, sup_I < 0.822, C = 1.
- L3 [proved, §4 Thm 4.3] Separation ≥ π(32/27)^{1/2} ≈ 3.42 (e^{iξx}; ≈ 0.544 in the 2π-normalisation): C = (3/2)^{1/2}.
- L4 [proved, §3 Prop 3.1] Any subset of ξ_0 + δℤ, δ ≥ 2π/3: C = 1 (w = 1_J, |J| = 2πm/δ ∈ [1,3]).
- L5 [proved, §5 Thm 5.1] **Arithmetic progressions, every step δ > 0, every N: C = (π/√3)^{1/2} ≈ 1.347** (Geronimus
  measure with Verblunsky coefficients ≡ −cos(3δ/4), transplanted to 3I; sup_I|u_n| ≤ (7/3)^{1/2}, numerically 1.06).
- L6 [proved, §6.1 Prop 6.1] Gluing principle: blocks with a common weight and cross-Gram ‖X‖_{1→1} = η < 1.
- L7 [proved given Landau's Bessel bound, §6.2 Thm 6.3, Cor 6.5] Confluent clusters ⊕e^{iη_ix}P_{n_i−1} with gaps
  ≥ 7n_*^{9/4}: C = 1.03 (semicircle weight); non-explicit small perturbations to distinct frequencies: C = 1.04.
- L7' [conditional on the Bessel-modulus bound (W) (x² − ν²)^{1/2}(J_ν² + Y_ν²) ≤ 2/π for x > ν ≥ 1, recalled from Watson
  §13.74, numerically checked; §6.2 Thm 6.3'] Same with gaps ≥ 4.6n_*².
- L8 [open, §6.3] Two-cluster lemma TC (P_{n−1} ⊕ e^{iDx}P_{n−1}, 0 < D < 7n^{9/4}); smallest missing piece. General Ξ open.
- L9 [proved, §6.3 Rem 6.6] Christoffel barrier: every L²(w)-ONB has max_j sup_I|u_j| ≥ max_I(K_w(x,x)/N)^{1/2}; for
  w = 1_{3I} the barrier is ≤ 1 (item 3.1), so A(1_{3I}) ⟺ a uniform flat-basis statement.
- N1 [numerical, §7.2] Frequency-ordered GS in L²(1_{3I}): ≤ 1.14 on I except two clusters at D = n (0.98 → 1.32, N 32 → 128).
- N2 [numerical, §7.3] Geronimus-block decoupling threshold D* ≈ 0.4–0.7n² (exponent fits 1.82–2.00).
- N3 [numerical, §7.4] Fixed weight 1_{3I}: optimised ONBs reach 1.01–1.03 × barrier (≈ 0.48–0.55) for two/three clusters,
  unequal clusters, APs, random sets, N ≤ 128 (two clusters, N = 128: GS 1.318, optimum 0.494). Evidence for TC and A(1_{3I}).
- N4 [numerical, §7.5] Block-Löwdin and reordered GS are not flat for two clusters; the cluster subspaces are nearly
  parallel in L²(3I) (edge layers of 3I), explaining heuristically the n² gluing threshold.
- F1 [failed] Löwdin of the exponentials as a universal basis (grows with N for APs of small step).
