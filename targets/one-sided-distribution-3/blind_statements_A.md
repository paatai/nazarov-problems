Curated by Paata Ivanisvili

# Statements for the blind reconstruction (N130, target `one-sided-distribution-3`)

Prove or refute each statement. Nothing else about the proof is given here.

## Setting

f^(ξ) = ∫ f(x) e^{−2πixξ} dx on L²(R); R_− = (−∞,0); |S| is the Lebesgue measure of S ⊂ R; ‖·‖ is the norm of L²(R); log is the natural logarithm.
For measurable E ⊂ R_−, a > 0 and 0 ≤ T ≤ ∞ let

  J_E(a,T) = 1 + #{ i ∈ {0,1,2,…} : 2^i a ≤ T and |E ∩ [−2^{i+1}a, −2^i a)| > 0 }.

A decreasing Φ : (0,∞) → [0,∞] majorizes |f| in distribution on R_− if |{x<0 : |f(x)| > y}| ≤ |{t>0 : Φ(t) > y}| for all y > 0.

A result that may be used without proof (it is proved in another report of this project): there is an absolute constant C_A ≥ 1 such that the following holds. Let h ∈ H²(D) (Hardy space of the unit disc, normalized measure on the
circle T), ‖h‖₂ ≤ 1, let N ≥ 0 be an integer such that at most n of the coefficients h^(k), 0 ≤ k < N, are nonzero, let F ⊂ T be measurable, |F| ≥ 1 − β, and ∫_F |h|² ≤ ρ², 0 < ρ ≤ 1. Then |h^(N)| ≤ e^{C_A(n+1)} ρ^{1 − C_Aβ}.

## Claims

**Theorem 1.** There are absolute constants c_0, c_1 ∈ (0,1) and C_0 ≥ 1 with the following property. Let M ≥ 1, a, b > 0, f ∈ L²(R), ‖f‖ ≤ 1, and let E, Σ ⊂ R_− be measurable, |E| ≤ a, |Σ| ≤ b,

  ∫_{R_−∖E} |f|² dx ≤ e^{−2M},  ∫_{R_−∖Σ} |f^|² dξ ≤ e^{−2M}.  (1.1)

Let J ≥ 1 be a number for which at least one of the following conditions holds:

* (T1) J ≥ J_E(a,∞);
* (T2) Σ is contained in a union of at most N intervals (N ≥ 1) of total length at most b, and J ≥ J_E(a,T) with T = C_0 N M log(2+M)/b.

If J log(2+M) ≤ c_0 M and J ab log²(2+M) ≤ c_0 M, then there is a function w : R → [0,1], which depends only on M and b, with w ≥ 1 − e^{−c_1M} on {|x| ≤ c_1M/b}, w ≤ e^{−c_1M} on {|x| ≥ M/b}, and

  ∫_{−b}^{b} |(wf)^(ξ)|² dξ ≤ e^{−2c_1M}.  (1.3)

(It is enough to prove this with some absolute constants; a fixed larger power of log(2+M) in the hypotheses would be a weaker but still useful result.)

**Theorem 2.** Let p, q > 1, δ = 1 − 1/p − 1/q > 0, ε > 0, 0 < κ < δ, K ≥ 1. Let f ∈ L²(R), and let |f| and |f^| be majorized in distribution on R_− by functions Φ, Ψ with Φ(t) = O(e^{−εt^p}), Ψ(t) = O(e^{−εt^q}). Suppose that
for a sequence M_k → ∞ at least one of these conditions holds:

* (i) there is E_k ⊂ R_−, |E_k| ≤ K M_k^{1/p}, ∫_{R_−∖E_k} |f|² ≤ e^{−2M_k}, which has positive measure in at most M_k^κ of the intervals [−2^{i+1},−2^i), i = 0,1,2,…;
* (ii) there is Σ_k ⊂ R_−, |Σ_k| ≤ K M_k^{1/q}, ∫_{R_−∖Σ_k} |f^|² ≤ e^{−2M_k}, which has positive measure in at most M_k^κ of these intervals;
* (iii) there is Σ_k as in (ii), but, instead of the condition on the intervals, Σ_k is a union of at most exp(M_k^κ) intervals;
* (iv) there is E_k as in (i), but, instead of the condition on the intervals, E_k is a union of at most exp(M_k^κ) intervals.

Then f = 0. In particular f = 0 if ∫_{−∞}^{−R} |f|² dx = O(exp(−(log R)^A)) as R → ∞ for some A > 1/δ.

**Corollary 3.** Let α_f(a) = inf{ ∫_{R_−∖E} |f|² : E ⊂ R_−, |E| ≤ a }, β_f(b) = α_{f^}(b). Let κ > 0, f ∈ L²(R), f ≠ 0, and ∫_{−∞}^{−R} |f|² = O(exp(−R^κ)) as R → ∞ (or the same for f^ instead of f). Then there is C = C(κ) with

  liminf_{a,b→∞} e^{C ab log³(ab)} (α_f(a) + β_f(b)) > 0.
