Curated by Paata Ivanisvili

# N234, small exceptional sets in Turán's lemma: Setting and Claims (for a blind reconstruction)

## Setting
I = [0,1]; |·| is Lebesgue measure on the line. For n ≥ 1 an *n-term sum* is a function P(t) = Σ_{k≤n} c_k e^{iρ_k t} with real frequencies ρ_k (arbitrary, no condition on their size or on
their gaps) and complex coefficients c_k. G always is a measurable subset of I. The suprema are over sets of positive measure, and P is continuous.

*Quoted theorems that may be used.*
**(N)** (F. Nazarov 1993, Theorem 1.5) There is an absolute constant A ≥ 2 such that for every m-term sum p with real frequencies, every interval J and every measurable E ⊂ J with |E| > 0
 sup_J |p| ≤ (A|J|/|E|)^{m−1} sup_E |p|.
**(H)** (G. Halász 1983, Theorem 1) For f(x) = Σ_{j≤n} b_j e^{λ_j x} with Re λ_j ≥ 0 and 0 < a ≤ 1: |f(0)| ≤ 30 n² e^{6n√a} max_{[a,a+1]} |f|.
**(Ni)** (Nikolskii type inequality for exponential sums, see T. Erdélyi 2017, Theorem 2.1.3) sup_I |P| ≤ (πn/2) ‖P‖_{L²(I)} for all n-term sums P.

## Claims
**Theorem 1.** For every β ∈ (0,1) there are x(β) > 0 and n(β) such that for all n ≥ n(β), every n-term sum P and every measurable G ⊂ I with |G| ≤ x(β):
 sup_I |P| ≤ e^{5βn} sup_{I∖G} |P|.

**Theorem 2.** There are a nondecreasing function B : (0,1) → (0,∞) with B(x) → 0 as x → 0+ and numbers ε_n → 0 such that for all n ≥ 1, all n-term sums P and all measurable G ⊂ I with
0 < |G| < 1:
 sup_{I∖G} |P| ≥ e^{−B(|G|)n − ε_n n} sup_I |P|.

**Corollary 3.** For every q ∈ (0,∞) there are ε_{n,q} → 0 (n → ∞) such that for all n-term sums P and all measurable G ⊂ I with 0 < |G| < 1/2:
 ‖P‖_{L^q(I)} ≤ e^{B(2|G|)n + ε_{n,q} n} ‖P‖_{L^q(I∖G)}.

**Remark (rate; second priority).** There is an absolute constant C such that for 0 < x ≤ 1/10
 limsup_{n→∞} (1/n) log sup{ sup_I|P| / sup_{I∖G}|P| : P an n-term sum, P ≢ 0, |G| ≤ x } ≤ C (log log(1/x) / log(1/x))^{1/2}.
