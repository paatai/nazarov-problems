Curated by Paata Ivanisvili

# Dense random spectra in the cube: the small-ball lemma of N127 (constructor A)

First version 22 December 2026, 04:45 PT. **Main problem: N127**, through the small-ball lemma below; second choice N233 (Section 6).

## 0. The lemma

F = F_r ⊂ {0,1}^r contains each point independently with probability ρ = 2^{−εr}, 0 < ε < log₄(3/2) = 0.2925 (where λ₄(F_r) → ∞). The functions are f(z) = Σ_{m∈F} c_m z^m on T^r, with Haar probability P. They are multilinear. M(f) = exp E log|f| is the Mahler measure.

- **(SB_ε)** (note of the third pass, Section 3): with probability ≥ 1/2, P(|f| ≤ e^{−u}‖f‖₂) ≤ C(ε) u^{−s} for all u > 0 and all f ∈ L²_F, for some s > (p(ε) − 2)/2.
- **(M_ε)** (weakest form that already refutes direction (ii) of N127 for p(ε) < q < 4): log(‖f‖₂/M(f)) ≤ G(ε) for all f ∈ L²_F, uniformly in r.
- **(Q_ε)** (qualitative form): sup_r sup_f P(|f| ≤ δ‖f‖₂) → 0 as δ → 0.

The weak form P(|f| > δ‖f‖₂) ≥ c(ε) > 0 is easy. Bourgain's theorem gives λ_q(F_r) ≤ C(q) at q = 2/(1−ε), and then the Paley–Zygmund inequality applies. The decay in δ is the open point.

## 1. Idea A (refutation by sparse configurations): only bounded cubes, no counterexample

- *Push-forward.* For f with spectrum in a finite S ⊂ Z^r, the law of (z^m)_{m∈S} under P is Haar measure on a subtorus. It depends only on the affine lattice type of S (its "intrinsic configuration"). So M(f)/‖f‖₂ is an invariant of that type.
- *Availability.* A copy of a configuration Q in {0,1}^r is a choice, for each of the r coordinates, of one of the N(Q) affine functionals with values 0, 1 on Q. So F_r contains copies of Q roughly when N(Q)^r ρ^{|Q|} → ∞, that is, log₂ N(Q) > ε|Q|; this must hold for every sub-configuration (as for subgraphs of random graphs). For the k-cube, N = 2k+2 and |Q| = 2^k. So cubes up to dimension k*(ε) ≈ log₂(1/ε) + log₂log₂(1/ε) occur, and G(ε) ≥ (log 2/2) k*(ε).
- *Cube with free points added.* It has many functionals, but its sub-configuration (the cube itself) is not available. Ruled out.
- *Loss of sparse functions.* If f is multilinear with s terms, then |c_m| ≤ M(f) for every coefficient (Jensen, one variable at a time). So log(‖f‖₂/M(f)) ≤ ½ log s, and a d-dimensional affine section of the cube has at most 2^d points. Near-cubes (a cube minus a few points) keep almost the whole loss but are no more available than cubes. Quadratic twists x ↦ (x, x_i x_j) only add juntas (Boolean functions of degree 2 depend on ≤ 4 variables), so they are not available beyond bounded dimension either.

Outcome: every sparse mechanism found is a bounded cube in disguise. No counterexample.

## 2. Idea B (refutation by dense functions): fails

The restriction of a structured g to F is ρ g plus noise of L² norm about √ρ‖g‖, so it is dominated by the noise, whose small-ball behaviour is Gaussian-like. Taking the worst of the 2^{r−t} independent fibres reproduces the same problem in dimension t.

## 3. Idea C (proof through the chain identity): stops at the marginals

The note of the third pass, Section 2.3(b), gives log(1/M(f)²) ≤ (2.3/η) Ent(|f|²) + log 2 · Σ_j P(V_{≤j} < η). The entropy is bounded by λ_{q₀} for q₀ < p(ε). V_{≤j} = Σ_{a∈{0,1}^j} |f_a|², where the fibre functions f_a have spectra in independent random sets. So the missing piece: functions with spectra in independent random sets do not have a common large hole.

The same appears in the one-coordinate induction. For f = g₀ + u g₁, Jensen's formula in u gives the identity log M(f) = E log max(|g₀|,|g₁|) = ½(log M(g₀) + log M(g₁)) + ½ E|log|g₀| − log|g₁||. If ‖g₀‖ = ‖g₁‖ and log|g₀|, log|g₁| behave like independent copies of the logarithm of a complex Gaussian, then E|log|g₀| − log|g₁|| = log 2 exactly (half the mean of |logistic|). This exactly compensates the ½ log 2 lost by halving the mass, so the Gaussian loss γ/2 is a fixed point. So (M_ε) needs a *decorrelation* of the log-moduli of functions with independent random spectra. Exact alignment |g₁| = |g₀| forces a translate or a reflection of the spectrum (factorization of polynomials), and that costs density ρ² per level (the cube recursion). The stable version of this phase-retrieval statement is the missing lemma.

## 4. Idea D (proof by nets, chaining, restricted isometry): stops at adaptive sets

- A union bound over sparse supports S ⊆ F is the first moment of Idea A. It needs an inverse theorem: few s-point sets carry a bad function.
- A net over L²_B (dimension 2^r) needs deviation probabilities e^{−C2^r}. Talagrand's convex-distance inequality gives only about e^{−cδ²ρ2^r}, short by the factor ρ.
- Random principal submatrices (Tropp) handle one fixed set E. The term log N · max|1̂_E| with N = 2^r forces E to be nearly uniform in Fourier.
- **Equivalence (elementary):** (Q_ε) holds iff C(E,F_r) ≤ Φ(μ(E)) for every measurable E, uniformly in r, with high probability. This is the cube analogue of the adaptive-set core of N233 (ML-3 in its note).

## 5. Idea E (codes): the finite-group analogue is false, so the torus must be used

On the group (Z/2)^r, functions with Walsh spectrum in F form a linear code. The function χ_m − χ_{m+e_1} = χ_m(1 − χ_{e_1}) vanishes on half of the group as soon as m, m+e_1 ∈ F, and such pairs occur with high probability. An affine subspace of dimension k in F gives a function supported on a fraction 2^{−k}. So the finite analogue fails at once. On T^r the same function is |1 − z_1|, which is small only near z_1 = 1. Any proof must use the continuous geometry (Remez/Turán in each variable), not only counting.

## 6. Second choice N233

The adaptive-set core is the same as in Section 4. No new idea yet.

## 7. Outcome (05:01 PT)

OBSTRUCTION, written up in `NOTE.md`. Neither a proof nor a refutation of the lemma. New since the first version of this sketch:

- **Reduction (NOTE, Proposition 7).** Item (6b) of the sheet works with λ₄ replaced by a truncation level T, provided the peak (|f|² − T)_+ has small Fourier content at frequencies with fewer than κr nonzero coordinates. For this method this low-degree content is the only missing input. The missing lemma (LD_ε) is stated in NOTE, Section 3, with evidence: zero for cube functions, exponentially small for the flat function.
- Rigorous lower bound G(ε) ≥ ½ log 2 · (log₂(1/ε) − 1) via faces (second moment).
- Equivalence of the qualitative lemma with the cube analogue of N233.
- The finite-group analogue is false.
- Criticality of the Gaussian law in the one-coordinate recursion.

No `constructor_A.md`, blind files or `MAIN_READY.txt`: no main theorem is claimed. The literature search (arXiv, web) found no uniform small-ball or Mahler bound for spans of random sets of characters. The closest result is Nazarov–Nishry–Sodin 2013 (Rademacher series, a Λ(4) system).
