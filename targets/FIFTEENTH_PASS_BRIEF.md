Curated by Paata Ivanisvili

# Fifteenth pass: three fixed targets (launched about 14:25 PT, Monday 21 December 2026)

Rules, file conventions and report format: `targets/FOURTEENTH_PASS_BRIEF.md` (sections "Files and rules" and "Report format") and
`targets/ROLES.md`, role "Constructor". The sketches below are the coordinator's own notes. They are **unverified**; check everything.

**Timetable (Pacific Time).** Report complete by 15:35; hard deadline 15:50. The checks (hostile audit and blind reconstruction) need about
75 minutes, and nothing can be recorded after 17:30. Create the report file early and extend it as you go. A small complete theorem is
worth more than an ambitious attempt with a gap.

## Target H: N149, Jacobi counterpart of Simon's higher-order Szegő conjecture
Folder `targets/jacobi-simon-counterpart/`. Sheet: `problems/N149-*/problem.tex`. Source: arXiv:math/0311469 (v3), Appendix.

**Main claim to prove.** For the Laptev–Naboko–Safronov weights A = U², U(2cos θ) = sin(lθ)/sin θ, l ≥ 2:
Λ_A(J) < ∞ if and only if ⟨A(J_0)dj, dj⟩ < ∞ (condition (r2): sums of l consecutive dp and of l consecutive dq are in ℓ²) and dj ∈ ℓ⁴.
This is exactly the form of Simon's conjecture when all multiplicities are 1.

*Sketch.* The Appendix proposition says: Λ_A(J) < ∞ iff T(J) − T(J_0) is Hilbert–Schmidt, T(2cos θ) = 2cos(lθ). Check its exact statement
and hypotheses (one-sided or two-sided matrices, the class of J, the index of U).
- (⇐) The linear part of T(J) − T(J_0) factors through (1 + S + … + S^{l−1})dp and (1 + S + … + S^{l−1})dq (divided differences); the remaining
  terms are at least quadratic, hence in ℓ² if dj ∈ ℓ⁴.
- (⇒) Diagonal l gives Π p_i − 1 ∈ ℓ² (l consecutive edges). Diagonal l−1 gives Σ q_i ∈ ℓ² (l consecutive sites). Diagonal l−2 gives
  Σ p_i² + h_2(q) − l ∈ ℓ², with h_2 the complete homogeneous polynomial, h_2(q) = (Σq_i² + (Σq_i)²)/2. Subtract 2 Σ log p_i ∈ ℓ²: the sum of
  the nonnegative terms p_i² − 1 − 2 log p_i and h_2(q) is in ℓ², so dp, q ∈ ℓ⁴; then (r2) follows.

**Then go further, in this order, as far as complete proofs reach.**
1. All nonnegative polynomials A whose zeros in (−2, 2) are double (zeros at ±2 absent, then allowed): is Λ_A(J) < ∞ equivalent to (r2) and dj ∈ ℓ⁴? Only the
   zero set matters (A may be replaced by a comparable polynomial). For (r2) + ℓ⁴ ⇒ finiteness, the resonant cubic terms must vanish; the
   positivity of the functional on slowly modulated perturbations should force this. For the converse one needs strict positivity of the resonant quartic form.
2. A zero of higher multiplicity, or a zero at ±2: the analogue of Lukic's modified conjecture; at least one direction, or a Jacobi version of Lukic's
   counterexample that shows which formulation is wrong.
Compare with the literature on the circle: Golinskii–Zlatoš, Denisov–Kupin, Lukic (2013, 2016), Yan, Du, Piao; and Kupin, Laptev–Naboko–Safronov for Jacobi
matrices. If the main claim is already in print, say where.

## Target I: N127, direction (ii): does (c)_p imply the Λ(q) property?
Folder `targets/lambda-p-direction-two/`. Sheet: `problems/N127-*/problem.tex`. You may read `targets/lambda-p-log-integrability/constructor_A.md` (its results are
under review; do not read `blind_*` files or audits there). Its Corollary 1.1 reduces the question to finite sets, also in ℤ^r:
direction (ii) for the pair (p, q) fails if and only if there are finite sets F with K_p(F) bounded and λ_q(F) unbounded.

**Goal.** Decide direction (ii) for some pair 2 < q < p, or prove a genuinely new implication of the type (b)_p ⇒ (c)_q for a natural class.
- *Test family.* F_r = random subset of {0,1}^r with density 2^{−(1−α)r}, log_4(8/3) < α < 1; λ_4(F_r) → ∞, but progressions and Hilbert cubes give no lower bound for
  K_p(F_r). Is sup over f with spectrum in F_r of ∫log^s(1+1/|f|), ‖f‖_2 = 1, bounded for s > 1?
- *Idea.* A counting argument suggests that every subset A ⊂ F_r with |A| ≤ c_αr contains a dissociated part of proportional size (so small subsets are uniformly Sidon, by Pisier's
  theorem). Split f into a part with few large coefficients (Sidon part) and a flat part (all coefficients ≤ Cr^{−1/2}); each has good small-ball estimates of a different kind. For u ≥ Cr log r the
  bound μ{|f| < e^{−u}} ≤ Cr e^{−u/r}-type estimates for polynomials of degree 1 in each of r variables suffice.
- *Alternatives.* Other finite sets with large values but no small values: subsets of ℤ^r with a product or chaos structure, subsets of a layer {|m| = d}. A partition of F into classes with independent phases
  does not separate the two constants (both are controlled by the classes).
- *Fallback.* Prove K_p < ∞ for all p for a class where only qualitative results are known (for example all Sidon sets, if this is not in the literature), or a quantitative bound for K_p(Λ) for general Λ(p)-sets.

## Target J: N139, is U(𝕋) large?
Folder `targets/u-large-bang/`. Sheet: `problems/N139-*/problem.tex`. Source: Nazarov, *The Bang solution of the coefficient problem* (1997).
(An older folder `targets/u-large-bessel/` may contain notes; you may read it.)

**Goal.** A yes or no answer; or a definite improvement of the known loss |log a_j|^{γ/2}, γ > 2; or the answer for a natural class of systems beyond bounded orthonormal ones.

*Sketch of Bang's argument for a general convex functional.* Let Q be convex on L²(𝕋), finite only where the maximal partial sum satisfies S*g < C, and
Φ(f) = sup_g(2(f,g) − Q(g)), with gradient map G. Choose the signs ε_j that maximize Φ(Σε_ja_jψ_j·c). Then |(G(f), ψ_j)| ≥ ca_j follows from the non-degeneracy
(DG ψ, ψ) = sup_h[2(h,ψ) − D²Q(h,h)] ≥ c, that is: for the state g one needs h with (h,ψ) ≥ c and D²Q(h,h) ≤ C. For Q(g) = ∫Ψ(S*g) this asks for ∫Ψ''(S*g)|S*h|² ≤ C. For Ψ(t) = t^p this gives
"S*F ∈ L^p for every p < ∞" (weighted Carleson estimates with the A_1 weight (M w^r)^{1/r}); check whether this statement is new, since it would already be a clean partial result.
The a priori information at the maximum: f = T*(Ψ'(S*g)) with T the linearized partial sum operator, ‖f‖_2 ≤ δ, ∫Ψ'(S*g)S*g ≤ δ‖g‖_2.
*Obstruction to understand.* Contact of S_nF with the wall at the same points for all n in a long frequency interval. One may start with bounded test functions h_0 = ψ·1_{|ψ| ≤ L}, for which S*h_0 is exponentially
integrable. The dyadic (Walsh) model is a good testing ground; a complete answer for the Walsh system would be a result.

## Correction (14:29 PT)
**Target H (N149):** the main claim planned here, for A = U_l² (condition (r2) and dj ∈ ℓ⁴), is already in the source: Theorem 6.4 of Nazarov–Peherstorfer–Volberg–Yuditskii, arXiv:math/0311469v3, Appendix. The constructor found this
at 14:26 PT and I checked it in the source. The sheet N149 had overlooked it and is corrected. The constructor continues with the other polynomials: all nonnegative A with interior double zeros at arbitrary positions, and the failure of (r2)
at zeros of higher multiplicity.
