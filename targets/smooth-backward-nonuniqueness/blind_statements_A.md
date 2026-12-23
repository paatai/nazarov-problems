Curated by Paata Ivanisvili

# Statements for the blind reconstruction (level 1): hypotheses and conclusions only

Allowed reading: this file, `targets/ROLES.md` (role "Blind reconstructor"), and published literature (keep downloads in /tmp).
Forbidden: every other file of this folder, the folders `targets/backward-uniqueness*`, `targets/smooth-backward-uniqueness`, `targets/nonsmooth-decay`,
the folders `paper/backward-uniqueness`, `paper/smooth-backward-uniqueness`, the sheets `problems/N180*`, `problems/N181*`, `problems/N182*`, git history, and
keyword searches of the repository.

## Setting
Let H be a separable real Hilbert space and A a bounded self-adjoint operator on H. Consider

    (1.1)   d/dt (A x) = −x + G(x),   t > 0,

and the condition

    (1.2)   G ∈ C^∞(H; H),  G(0) = 0,  sup_x ‖D_x G‖ ≤ 1/4,  sup_x ‖D_x^k G‖ < ∞ for every k ≥ 1.

Question (Nazarov–Zumbrun, Kinet. Relat. Models 15 (2022), Section 5): must two solutions in L^∞((0,∞); H) that agree on [t′, ∞) for some t′ > 0 agree on (0, ∞)?

## Claims
**Theorem 1 (linear, smooth coupling).** For every γ > 0 there are a bounded, injective, positive self-adjoint operator A on ℓ², a map P ∈ C^∞(ℝ; L(ℓ²)) which is
constant outside a compact interval and satisfies sup_t ‖P(t)‖ ≤ γ, a time t_* > 0, and a function e ∈ C^∞([0,∞); ℓ²), bounded with all its derivatives, with

    (A e)′ = −(I − P(t)) e   on [0, ∞),     e(t) ≠ 0 for 0 ≤ t < t_*,     e(t) = 0 for t ≥ t_*.

**Theorem 2 (the question).** For every γ ∈ (0, 1/4] there are a bounded, injective, positive self-adjoint operator A on ℓ² and a map G ∈ C^∞(ℓ²; ℓ²) with G(0) = 0,
sup ‖DG‖ ≤ γ and sup ‖D^k G‖ < ∞ for every k, for which (1.1) has two bounded C^∞ solutions x_1, x_2 on [0, ∞), both of class H^1(0,∞) and exponentially decaying, with
x_1(t) = x_2(t) for t ≥ t_* and x_1(t) ≠ x_2(t) for 0 ≤ t < t_*. So the answer to the question is negative.

**Theorem 3 (Gevrey classes).** For every s > 1 the maps P and G in Theorems 1 and 2 can be chosen in the Gevrey class of order s:
‖P^{(m)}(t)‖ ≤ C^{m+1} (m!)^s for all t and m, and ‖D^m G(x)‖ ≤ C^{m+1} (m!)^s for all x and m ≥ 1.

(For s = 1, that is, for real-analytic G with uniform Cauchy estimates, uniqueness is known to hold; this is not part of the claims.)

## What to deliver
Complete proofs or refutations of Theorems 1, 2, 3, in this order of priority, and a statement on the literature (is a counterexample of this kind known, for example for
abstract parabolic equations with sectorial, non-symmetric, C^∞ time-dependent forms?).
