Curated by Paata Ivanisvili

# N131: statements for a blind reader (pairs of sets with short hulls). Prove or refute.

**Definitions.** e(s) = e^{2πis}, PW_G = {F ∈ L²(ℝ) : F^ = 0 a.e. off G}. A finite union is a finite union of disjoint compact intervals of positive length. δ(S,T) = min{∫_{ℝ∖S}|F|² : F ∈ PW_T, ‖F‖_2 = 1}, A(S,T) = limsup_{t→∞}(2πt)^{−1}log(1/δ(S,tT)) (A(S,T) = A(T,S); A(λS,μT) = λμA(S,T)). hull S = the smallest interval that contains S. u_S = the continuous function on ℂ with u_S = 0 on ℝ∖S, positive and harmonic in ℂ∖(ℝ∖S), u_S(z) = |Im z|+O(1). A window J of S is the hull of consecutive components of S.

**Statement 1 (reflection, two ranges).** Let S be a finite union, J a window of S, L = |J|; let S reach beyond J at most by α on the right and at most by β on the left, 2α+β ≤ L, α+2β ≤ L. Then 2A(S,T) ≤ 2max_J u_{S∪J} for every finite union T with |T| = 1.

**Theorem.** Let S, T be finite unions with |hull S| ≤ 1.2|S|, |hull T| ≤ 1.2|T|. Then A(S,T) ≤ ½|S||T|. (Any numbers of components, no lower bound for the gaps. A proof may use a rigorous computation.)

**Facts that may be used:** everything that is published on the sheet N131 with its targets in the repository, in particular: A(J,T) = |J| max u_T for an interval J; the theorem for hulls ≤ 1.08 (targets/abn-exponent-5) with its proof; the reflection and polarization theorems for one point; the inequality A_x(S,T) ≤ |hull T| u_S(x).
