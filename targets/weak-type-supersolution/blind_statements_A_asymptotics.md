Curated by Paata Ivanisvili

# Statements only (for a blind reconstruction): leading asymptotics of the weighted weak-type constant (N027, source (b))

## Definitions
log is the natural logarithm. I is a dyadic interval, 𝒟(I) the family of its dyadic subintervals, J_± the two halves of J, h_J the Haar functions with ‖h_J‖_2 = 1, ⟨g⟩_J the mean of g over J. For a weight ω > 0 on I: ω(E) = ∫_Eω and [ω]_{A_1(I)} = sup_{J∈𝒟(I)}⟨ω⟩_J/ess inf_Jω. For φ ∈ L¹(I) and ε = (ε_J): T_εφ = Σ_{J∈𝒟(I)}ε_J(φ,h_J)h_J.

For Q ≥ 1 let C(Q) be the best constant in

(1/|I|) ω{t ∈ I: T_εφ(t) ≥ λ} ≤ C ⟨|φ|ω⟩_I/λ for all dyadic I, all ω with [ω]_{A_1(I)} ≤ Q, all φ ∈ L¹(I,ω), all |ε_J| ≤ 1, all λ > 0.

C^{(2)}(Q) is the best constant in the same inequality with |T_εφ(t)| ≥ λ instead of T_εφ(t) ≥ λ. C_±(Q) and C^{(2)}_±(Q) are the same two constants when only ε_J ∈ {−1,1} are allowed.

D_Q = {V = (F,f,λ,w,m) ∈ ℝ⁵: m > 0, F ≥ |f|m, m ≤ w ≤ Qm}. An admissible splitting is a triple V, V_+, V_− ∈ D_Q such that F, f, λ, w of V are the arithmetic means of those of V_±, m = min(m_+,m_−), and |λ_+−λ_−| ≤ |f_+−f_−|.

## Claims
**Theorem A.** lim_{Q→∞} C(Q)/(Q log Q) = 4/(8−e) = 0.757329…, where e = 2.718… The same limit holds for C^{(2)}(Q), C_±(Q) and C^{(2)}_±(Q).

**Theorem B.** For every θ > 4/(8−e) there are finite C_θ, Q_θ such that for every Q ≥ Q_θ there is a function B: D_Q → [0,∞) (in the report: given by an explicit formula) with
(i) 0 ≤ B ≤ w, and B = w if λ ≤ 0;
(ii) B(V) ≥ ½(B(V_+)+B(V_−)) for every admissible splitting;
(iii) B(F,f,λ,w,m) ≤ (θ Q log Q + C_θ Q) F/λ if λ > 0.
If θ < 4/(8−e), there are no finite C_θ, Q_θ for which such functions exist for all Q ≥ Q_θ.

## Allowed black boxes
1. C^{(2)}(Q) ≤ C Q log(1+Q) with an absolute constant C (Lerner–Ombrosi–Pérez 2009; Osękowski 2017, for |ε_J| ≤ 1 on dyadic trees).
2. C_±(Q) = C(Q) for every Q ≥ 1 (target `weak-type-multipliers`, Theorem 2); needed only for the lower bound with ε_J = ±1.
3. Almost everywhere convergence of martingale transforms of L¹-bounded martingales (Burkholder); standard facts on concave functions of one variable.

## Not claimed
The exact Bellman function or the exact value of C(Q) for a given Q; a rate of convergence or lower order terms; any statement about non-dyadic operators or martingales with continuous paths.
