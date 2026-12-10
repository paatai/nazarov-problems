# Blind statements D — reflectionless-products (N060), fourth pass

For the BLIND RECONSTRUCTION only. Do not read `constructor_D.md`, `code_D/`, `audit_hostile_D.md` or `code_hostile_D/`. You may
read `targets/ROLES.md`, `NOTE.md`, constructors A–C and their audit and blind-reconstruction reports, `AUDIT.md` up to and including
'Coordinator's verdict, third pass', and the final paper `paper/reflectionless-products/main.tex` (version 3).

## Notation (as in the paper, version 3)
β = s − d + 1 ∈ (0,1), σ = β/2, k(t) = sign(t)|t|^{−β}. k-reflectionless (paper, line 102), the field W_ν (line 105), condition (H1)
(line 109), restricted growth, admissible points, Lemma lem:pointwise (W_ν is ν-a.e. equal to a constant c), Lemma lem:derivative (the
operator L), Lemma lem:gap (W_ν strictly decreasing in gaps), Lemma lem:field, Proposition M, Theorem J, Problem prob:gaps,
Problem prob:full and Conjecture conj:growth. A locally finite measure ν with restricted growth is σ-harmonic on an open set O if
∫ Lφ dν = 0 for every φ ∈ C_c^∞(O) (equivalently, by lem:derivative, W_ν is Lebesgue-a.e. constant on each component of O).
m₁ is Lebesgue measure on ℝ.

## Statements
- **R1 (half-line Martin representation for measures).** Let ν ≥ 0 be locally finite with restricted growth, ν((−∞,0)) = 0, and
  σ-harmonic on (0,∞). Then ν = (a t_+^{σ−1} + b t_+^{σ}) dt for some a, b ≥ 0; in particular ν has no atom at 0. (Neither (H1) nor
  reflectionlessness is assumed.)
- **R2 (half-line classification).** Let ν be k-reflectionless with (H1), ν((−∞,0)) = 0 and m₁|_{(0,∞)} ≪ ν. Then ν = b t_+^{β/2} dt for
  some b > 0.
- **R3 (gaps under (H1)).** Let ν ≠ 0 be k-reflectionless with (H1) and c the ν-a.e. value of W_ν. Let (a,b) be a component of
  ℝ ∖ supp ν. (i) If b < ∞ and ν({b}) = 0, then b is admissible and W_ν(b−) = W_ν(b) ≥ c. (ii) If a > −∞ and ν({a}) = 0, then a is
  admissible and W_ν(a+) = W_ν(a) ≤ c. (iii) If (a,b) is bounded, then ν has an atom at a or at b; so Problem prob:gaps has a positive
  answer under (H1).
- **R4 (finitely many gaps).** Let ν be k-reflectionless with (H1), supp ν = [0,∞) minus finitely many pairwise disjoint bounded open
  intervals, and m₁|_{supp ν} ≪ ν. Then: two consecutive components of supp ν are never both nondegenerate; every degenerate component
  {p} is an atom with W_ν(p) = c; ν has no atom on a nondegenerate component, and on the unbounded component [c_n,∞) it equals the
  Poisson integral (for the half-line (c_n,∞)) of the rest of ν plus b(x − c_n)_+^{β/2} dx with b > 0; and
  ν([0,R]) = (b/(1+β/2)) R^{1+β/2} + O(R^{β/2}). Moreover, no such ν has support [0,a] ∪ [b,∞) with 0 < a < b.
- **R5 (atoms followed by a half-line).** (a) For p₀ < p₁ < q there is a threshold r_* = r_*(β) > 2 such that {p₀} ∪ {p₁} ∪ [q,∞) is the
  support of a k-reflectionless measure with (H1) and m₁|_{supp} ≪ ν if and only if (q − p₀)/(q − p₁) > r_*; the measure is then unique up
  to a positive factor. (b) For every n ≥ 1 there are such measures whose support is n atoms followed by a half-line (exactly n bounded gaps).
- **R6 (an interval, an atom and a half-line).** With p_* = 1 − 1/r_*: for every δ > 0 there is d₁ > 0 such that for every d ∈ (0, d₁)
  there is p ∈ (p_* − δ, p_* + δ) for which [0,d] ∪ {p} ∪ [1,∞) is the support of a k-reflectionless measure with (H1) and
  m₁|_{supp} ≪ ν.

## What to report
For each Ri: proved / false (counterexample) / not reconstructed; extra hypotheses; cited results with their exact hypotheses
(for example Poisson formulas and Martin kernels of the fractional Laplacian on intervals and half-lines, the Choquet–Deny theorem).
Priority: R2, R1, R3, R4, R5, R6. Numerical evidence (for example a numerical value of r_*(β) for β = 0.5) is welcome but not a proof.
