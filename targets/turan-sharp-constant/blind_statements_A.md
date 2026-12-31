Curated by Paata Ivanisvili

# Statements for a blind reconstruction (N129, sharp constant in Turán's lemma for intervals)

## Setting

For n ≥ 2 an exponential sum of order n is p(t) = Σ_{j=1}^n c_j e^{iλ_j t}, c_j ∈ ℂ, λ_j ∈ ℂ.

* M_n(r), r ≥ 1: the least M such that sup_I |p| ≤ M sup_J |p| for all exponential sums of order n with real frequencies λ_j and all intervals J ⊂ I with |I| = r|J|.
* ρ(r) = 2r − 1 + 2√(r² − r); T_k is the Chebyshev polynomial of degree k.
* A_n: the least A such that sup_I |p| ≤ (A|I|/|J|)^{n−1} e^{|I| max_j |Im λ_j|} sup_J |p| for all exponential sums of order n (complex frequencies allowed) and all intervals J ⊂ I. A_n^{real}: the same for real frequencies.

Known facts that may be used without proof: Turán's lemma in its classical form (for example sup_I|p| ≤ n(2e|I|/|J|)^{n−1} sup_J|p| for real frequencies), standard theorems of real, complex and harmonic analysis.

## Claims

**Claim 1.** There is an absolute constant C such that for all n ≥ 2 and r ≥ 1

  ½ρ(r)^{n−1} ≤ T_{n−1}(2r − 1) ≤ M_n(r) ≤ C n^C ρ(r)^{n−1}.

**Claim 2.** There is an absolute constant C such that for all λ_1, …, λ_n ∈ ℂ and p(t) = Σ c_j e^{iλ_j t}:

(a) if Im λ_j ≥ 0 for all j, J is an interval and t lies to the right of J at distance d, then |p(t)| ≤ C n^C ρ(1 + d/|J|)^{n−1} sup_J |p|;

(b) for all intervals J ⊂ I, sup_I |p| ≤ C n^C ρ(|I|/|J|)^{n−1} e^{|I| max_j |Im λ_j|} sup_J |p|.

**Claim 3.** lim_{n→∞} A_n = lim_{n→∞} A_n^{real} = 4, and for every fixed r > 1, M_n(r)^{1/(n−1)} → ρ(r).

**Claim 4.** If f(x) = Σ_{j=1}^n b_j e^{μ_j x} with Re μ_j ≥ 0, then |f(0)| ≤ C n^C e^{2n√a} max_{a ≤ x ≤ a+1} |f(x)| for 0 < a ≤ 1, and the constant 2 in the exponent cannot be replaced by a smaller one.
