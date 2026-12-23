Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `bernstein-extremal-structure`, problem N155)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N155-*/problem.tex`;
- the literature: Nazarov–Peherstorfer–Volberg–Yuditskii (NPVY), arXiv:0903.3652; Bernstein; Lubinsky, *On the Bernstein constants of polynomial
  approximation*, Constr. Approx. 25 (2007), and *Scaling limits of polynomials and entire functions of exponential type* (2017);
  Eremenko–Yuditskii, and anything else in print. Keep third-party sources in /tmp.

**Forbidden:**
- every other file in `targets/bernstein-extremal-structure/` (constructor report, code, audits, `AUDIT.md`);
- every other folder under `targets/`; `STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`, and the git history of this target.

**Write only** `targets/bernstein-extremal-structure/blind_reconstruction_A.md` and code in `targets/bernstein-extremal-structure/code_blind_A/`.

## Setting
- p > 0 is not an even integer, s = sin(πp/2) ≠ 0, σ = (−1)^{[p/2]} (so σs = |s|). ℍ = {Im z > 0}. z^p is the principal branch on Re z ≥ 0, 0^p = 0.
- E_n(p) is the error of best uniform approximation of |x|^p on [−1, 1] by polynomials of degree ≤ n, P_n the best polynomial.
- A(p) is the error of best uniform approximation of |x|^p on ℝ by entire functions of exponential type ≤ 1.
- For ψ on the closed upper half-plane write ψ(x) = u(x) + iv(x) for real x. The corrected form of equation (7.6) of NPVY is

  (EQ)  L sin v(x) sinh u(x) = sgn(x)|x|^p, x ∈ ℝ.

  (NPVY print x on the right-hand side. In their Conjecture 7.1 the letter φ stands for the map called ψ here; in their (7.1) φ is a function on Re z > 0,
  and the two are related by ψ(λ) = iφ(−iλ).)

## Claims
**B1 (known; may be cited or proved).** μ(p) = lim n^pE_n(p) exists, 0 < μ(p) < ∞, μ(p) = A(p); there is exactly one entire function F of exponential type ≤ 1 with
sup_ℝ||x|^p − F| = A(p), and n^pP_n(z/n) → F(z) locally uniformly in ℂ.

**B2 (Conjecture 7.1 of NPVY with the corrected right-hand side).** There is a univalent analytic ψ: ℍ → ℍ, continuous on the closed half-plane, with ψ(0) = 0 and
ψ(−z̄) = −conj ψ(z), such that with φ(z) = −iψ(iz)
  F(z) = z^p + (−1)^{[p/2]}μ(p)cos φ(z), Re z ≥ 0,
and (EQ) holds with L = L_0 := μ(p)/|sin(πp/2)|. For x > 0: u(x) > 0 and 0 < v(x) < π. γ = ψ(ℝ) is a simple curve, tending to ∞ at both ends, contained in {0 ≤ Im w < π}, and
ψ(ℍ) is the component of ℂ∖γ that contains {Im w ≥ π} ("the region above γ"). For p = 1 this is the printed conjecture.

**B3 (monotonicity, normalization, asymptotics).** For the ψ of B2: v is strictly increasing on [0, ∞) from 0 to π; ρ = π − v satisfies
ρ(x) = (2/L_0)|x|^pe^{−|x|}(1 + O(1/|x|)) as x → ±∞; and
  ψ(z) = z + iπ − (1/π)∫_ℝ ρ(t)dt/(t − z) = z + iπ + c_1/z + O(|z|^{−3}), c_1 = (1/π)∫_ℝρ > 0,
uniformly for z → ∞ in the closed upper half-plane. In particular ψ(z) ~ z there.

**B4 (uniqueness).** Let L > 0 and let ψ: ℍ → ℍ be analytic, continuous on the closed half-plane, ψ(0) = 0, ψ(iy)/(iy) → 1 as y → +∞, and suppose that (EQ) holds and
v(x) → π as x → ±∞. (No symmetry and no univalence are assumed.) Then L = L_0 and ψ is the map of B2.

**B5 (the condition v → π cannot be dropped).** Consider the maps ψ: ℍ → ℍ, analytic, continuous on the closed half-plane, ψ(0) = 0, ψ(−z̄) = −conj ψ(z), ψ(z)/z → 1 as
z → ∞ in the closed half-plane, with (EQ) for a given L > 0. (i) For L < L_0 there is none. (ii) For L = L_0 there is exactly one, the map of B2. (iii) For every L > L_0 there is
exactly one; it is univalent and maps ℍ onto the region above the simple curve ψ(ℝ), but v(x) → 0 as x → ±∞.

**B6 (the printed equation).** Let p ≠ 1. There are no real L and no φ, analytic in Re z > 0 and continuous on Re z ≥ 0, such that
F(z) = z^p + (−1)^{[p/2]}μ(p)cos φ(z) and L sin v(x) sinh u(x) = x for all x > 0, where u + iv = ψ(x) = iφ(−ix).

**B7 (alternation does not characterize the extremal function).** For L > L_0 and the map ψ_L of B5(iii), F_L(z) = z^p + (−1)^{[p/2]}L|s|cos(−iψ_L(iz)) extends to an even entire
function of exponential type 1; ‖|x|^p − F_L‖_ℝ = L|s| < ∞; and there are 0 = y_0 < y_1 < y_2 < … with y_j ∈ ((j−1)π, jπ) for j ≥ 1 and
|y_j|^p − F_L(±y_j) = (−1)^{j+[p/2]+1}‖|x|^p − F_L‖_ℝ for all j ≥ 0. So the conditions (1.6)–(1.8) in Theorem 1.2(b) of Lubinsky's 2007 paper hold for F_L although F_L is not the best
approximant. (Compare with the exact text of that theorem and with his Remark (b).) If in addition limsup(y_j − (j−1)π) < π/2, then such conditions do characterize F.

**B8 (alternation points of F).** The points of [0, ∞) at which ||x|^p − F| = μ(p) are 0 = x_0 < x_1 < …; the gaps x_{k+1} − x_k increase strictly to π, x_k − π(k−1) decreases
strictly to 0 for k ≥ 1, and x_k = π(k−1) + c_1/(π(k−1)) + O(k^{−3}).

**B9 (literature).** B2–B8 are not in print. Check NPVY, Lubinsky's papers, Eremenko–Yuditskii ("Comb functions"; "Uniform approximation of sgn(x) by polynomials and entire functions"),
and the works that cite them; say precisely what is known.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise
  missing step). Order of priority: B2, B3, B4, B5, B7, then B6, B8, B9.
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- For B9: exact citations of anything that implies B2–B8, or say that none was found, with the searches done.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
