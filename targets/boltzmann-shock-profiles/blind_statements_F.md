Curated by Paata Ivanisvili

# Statements for a blind reconstruction (N183, statement F: every shock profile for hard spheres)

Written 16:25 PT, 22 December 2026. Statements only; no proofs, no hints.

**Do not open:** the sheet N183, the folder `paper/boltzmann-shock-profiles/`, all other files of `targets/boltzmann-shock-profiles/` and `targets/boltzmann-shock-profiles-2/`, `catalog/`, `REPORT.md`, `PROGRESS.md`, `problems.yaml`, and (before you have fixed your own approach in writing) `blind_hints_F.md`.

## Setting

Hard spheres in ℝ³. Write v = (ξ, v_⊥) ∈ ℝ × ℝ², e = the unit vector of the ξ-axis. dσ is the normalized surface measure on S²,
v' = (v+v_*)/2 + |v−v_*|σ/2, v_*' = (v+v_*)/2 − |v−v_*|σ/2,
Q(f,f)(v) = ∫∫ |v−v_*| (f(v')f(v_*') − f(v)f(v_*)) dσ dv_*,
D(f) = ¼ ∫∫∫ |v−v_*| (f'f_*' − f f_*) log(f'f_*'/(f f_*)) dσ dv dv_* ∈ [0,∞].

M_± are Maxwellians with densities ρ_± > 0, mean velocities u_± e and temperatures T_± > 0 that satisfy the Rankine–Hugoniot conditions, with u_− > 0 and u_−² > (5/3) T_−, and M_+ ≠ M_−. Their common fluxes are
j = ∫ξ M_± dv, P = ∫ξ² M_± dv, E = ∫ξ|v|² M_± dv, and a = P/j.
(Useful elementary facts: a² ≤ (64/25) u_−², u_±² + 3T_± ≤ 3a². The substitution v = a v̂, x = (a²/P) x̂, f = (P/a⁵) f̂ reduces everything to a = P = j = 1.)

A *mild solution* of ξ ∂_x f = Q(f,f) on ℝ × ℝ³ is a measurable f ≥ 0 such that for almost every v the gain term and the loss term of Q(f,f)(·,v) are in L¹_loc(ℝ), f(·,v) is (after a change on a null set) locally absolutely continuous, and the equation holds for almost every x. *Symmetric* means invariant under rotations about the ξ-axis. ρ(x) = ∫ f(x,v) dv.

## Hypotheses (H) on f

f is a symmetric mild solution, and
1. for almost every x the fluxes ∫ξ(1, ξ, |v|²) f(x,v) dv are (j, P, E);
2. ∫|v|² f(x,v) dv ≤ C₂ P for almost every x, with an absolute constant C₂;
3. ρ ∈ L¹_loc(ℝ) and ∫_ℝ D(f(x,·)) dx < ∞;
4. f → M_± as x → ±∞ in the following weak sense (continuous representative of f(·,v)): ∫ψ f(x,v) dv → ∫ψ M_± dv for every continuous ψ with compact support in {ξ ≠ 0}, and for every ε > 0 the measure of {x ∈ [y,y+1] : ‖f(x,·) − M_±‖_{L¹(ℝ³)} > ε} tends to 0 as y → ±∞.

## Claims

**F1 (moments).** Under (H), after a change on a null set: for every s ≥ 2 there is C_s, depending only on s and C₂, with ∫|v|^s f(x,v) dv ≤ C_s P a^{s−2} for **every** x ∈ ℝ. (The hypothesis 1 contains the moment of order 3 only in the form of the flux ∫ξ|v|² f dv = E; no moment of order > 2 is assumed to be finite with a bound.)

**F2 (Gaussian bound).** Under (H) there are constants c₀, C > 0, depending only on C₂, with ∫(exp(c₀|v|²/a²) − 1) f(x,v) dv ≤ C j²/P for every x ∈ ℝ.

**F3 (collision frequency).** Under (H) there is c > 0, depending only on (j,P,E) and C₂, with ∫|v−v_*| f(x,v_*) dv_* ≥ c(1+|v|) for almost every x and all v.

**F4 (density).** Under (H), if in addition ρ ∈ L²_loc(ℝ), then ρ is bounded on ℝ. Moreover ∫_{ℝ²} f(x,ξ,v_⊥) dv_⊥ ≤ R for almost every ξ and all x; ‖f(x,·) − f(x',·)‖_{L¹(ℝ³)} ≤ C'|x−x'|^{1/2} for |x−x'| ≤ 1; and ∫ e^{b|v|²} |f(x,v) − M_±(v)| dv → 0 as x → ±∞ for every b < c₀/a².

**F5 (constants).** In F4 the bound of ρ and the constants R, C' can be chosen depending only on (j,P,E) and C₂. In particular ∫_ℝ D(f(x,·)) dx ≤ ∫ξ M_− log M_− dv − ∫ξ M_+ log M_+ dv.

**May be used without proof.** (K) If f is a symmetric mild solution with the fluxes (j,P,E), bounded density, the bounds of F1–F3 and the properties in the second sentence of F4, then f ∈ C^∞(ℝ×ℝ³) after a change on a null set, f > 0, and all derivatives of f − M_± are O(e^{−δ|x|−b|v|²}) for ±x ≥ 0 and each b < c₀/a² (some δ > 0). Also standard facts from the literature on the Boltzmann equation, with exact references (for example inequalities of Povzner type, estimates of the gain term, the inequality of Bobylev, Gamba and Panferov for sums of moments).

**Priority.** F1 and F2 are the main claims, then F4, F3, F5. **Not claimed:** uniqueness; that ρ ∈ L²_loc follows from (H).
