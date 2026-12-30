Curated by Paata Ivanisvili

# L¹ norms of exponential sums over dilated definable sets: statement for a blind reconstruction (level 1)

This statement belongs to the sheet `problems/N223-*`. Do not open: this sheet, `catalog/recheck/sweep_2026_12_29_older/`, `older_texts/` in the exchange folder, or any other file on this problem.

**Setting.** n ≥ 2 is an integer and e(t) = e^{2πit}. For a finite set A ⊂ ℤⁿ let
‖A‖ = ∫_{[0,1)ⁿ} |Σ_{k∈A} e(k·x)| dx, ‖∅‖ = 0.
For W ⊂ ℝⁿ, a real number N > 0 and b ∈ ℝⁿ let NW+b = {Nw+b : w ∈ W}. A bounded set W ⊂ ℝⁿ *satisfies (N) with the constant c > 0* if there is N₀ such that
(N) ‖ℤⁿ∩(NW+b)‖ ≥ c (ln N)ⁿ for all real N ≥ N₀ and all b ∈ ℝⁿ.
(N₀ may depend on W, but not on b.)

A *polyhedron* is a finite Boolean combination of open or closed half-spaces of ℝⁿ. It need not be convex, closed or connected.

An *o-minimal expansion of the real field* is a structure on the ordered field ℝ in which every definable subset of ℝ is a finite union of points and intervals. "Definable" means definable with parameters in this structure, and dim is the usual dimension of definable sets. It is not assumed that the structure is polynomially bounded (examples that are not: the real field with the exponential function, also together with the restricted analytic functions; the Pfaffian closure).

**Theorem.** Let W ⊂ ℝⁿ, n ≥ 2, be a bounded set with interior points that is definable in some o-minimal expansion of the real field. Then at least one of the following two statements holds.
(α) There are c > 0 and N₀ such that ‖ℤⁿ∩(NW+b)‖ ≥ c N^{1/2} for all real N ≥ N₀ and all b ∈ ℝⁿ. (Here c and N₀ depend on W.)
(β) There is a bounded polyhedron P ⊂ ℝⁿ with interior points such that the symmetric difference W△P has dimension at most n−1.
In both cases W satisfies (N) with a constant c = c(n) > 0 that depends only on n.

**Known before, and what may be used.** (N) holds with a constant c(n) if W itself is a bounded polyhedron with interior points; this may be quoted. For sets that are definable in a *polynomially bounded* structure (N) is known, with a constant that depends on W. The new points are: no growth condition on the structure, the dichotomy, and the constant c(n). The standard theory of o-minimal structures (cell decomposition, also of class C^p; dimension; uniform finiteness) and published theorems on exponential sums may be used if they are cited with their exact statements.

**Task.** Decide whether the Theorem is true, and prove or refute it independently. If only a part can be proved (for example n = 2, or only (N) without the dichotomy, or a constant that depends on W), say exactly which one.
