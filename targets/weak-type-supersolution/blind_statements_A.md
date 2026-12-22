Curated by Paata Ivanisvili

# Statements only (target: weak-type-supersolution; problem N027, source (a) and weak form of source (b))

Task for the reader: prove or refute the following statements from the definitions given here. Nothing else about the origin of the function is needed.

## Definitions

log is the natural logarithm. Q ≥ 1 is a real number.

1. D_Q is the set of all V = (F,f,λ,w,m) ∈ ℝ⁵ with m > 0, F ≥ |f|m and m ≤ w ≤ Qm.
2. A triple (V,V_+,V_−) of points of D_Q is an *admissible splitting* if each of the coordinates F, f, λ, w of V is the arithmetic mean of the corresponding coordinates of V_+ and V_−, the last coordinate of V is m = min(m_+,m_−), and |λ_+−λ_−| ≤ |f_+−f_−|.
3. S = 2Q, K(Q) = 84(Q+1)log(1+Q) + 4Q,

   G(F,f,λ,w,m) = K(Q)F + (1−λ)²( 3w − (1+S|f|)w²/(S²m) − m ) − 42 m(1+S|f|)log(1+S|f|),

   B_1(F,f,λ,w,m) = min{w, G(F,f,λ,w,m)} if |f| ≤ 1/2, and B_1(F,f,λ,w,m) = w if |f| > 1/2,

   B(F,f,λ,w,m) = inf_{t>0} B_1(tF,tf,tλ,w,m).
4. Dyadic intervals, h_J the Haar function of J normalized in L²; ⟨g⟩_J = |J|^{−1}∫_J g. For a dyadic interval I, a weight w > 0 on I is in the class A_1(Q) if ⟨w⟩_J ≤ Q ess inf_J w for all dyadic J ⊂ I. w(E) = ∫_E w.

## Claims

**Theorem 1.** For every Q ≥ 1:
(i) 0 ≤ B(V) ≤ w for V ∈ D_Q, and B(V) = w if λ ≤ 0;
(ii) B(V) ≥ ½(B(V_+)+B(V_−)) for every admissible splitting;
(iii) B(V) ≤ K(Q)F/λ if λ > 0, and K(Q) ≤ 174 Q log(1+Q);
(iv) B is even in f, nonincreasing in m (as long as the point stays in D_Q), B(tF,tf,tλ,w,m) = B(F,f,λ,w,m) and B(tF,f,λ,tw,tm) = tB(F,f,λ,w,m) for t > 0.
Moreover 0 ≤ B_1 ≤ w, B_1 = w if |1−λ| ≥ 1, B_1 satisfies the inequality in (ii), and B_1(F,f,1,w,m) ≤ K(Q)F.

**Lemma (obstacle).** Let N_0(V), V ∈ D_Q, be the supremum of |I|^{−1}w{x ∈ I: ε(φ,h_I)h_I(x) > λ} over |ε| ≤ 1 and over all φ, w that are constant on each half of I, w ∈ A_1(Q), with ⟨|φ|w⟩_I = F, ⟨φ⟩_I = f, ⟨w⟩_I = w, min_I w = m. Then N_0 ≤ B on D_Q.

**Corollary 2.** Let w ∈ A_1(Q) on I, φ ∈ L¹(I,w dx), |ε_J| ≤ 1 and ψ = Σ_{J⊂I}ε_J(φ,h_J)h_J (sum over dyadic J). Then for all λ > 0

|I|^{−1} w{t ∈ I: |ψ(t)| ≥ λ} ≤ K(Q) ⟨|φ|w⟩_I / λ.

## Allowed black boxes

* Burkholder's theorem: martingale transforms (bounded multipliers) of L¹-bounded dyadic martingales converge almost everywhere.
* Fatou's lemma, elementary calculus.

## Not claimed

* that B or B_1 is the true Bellman function (the least function with these properties), or that the constants 84, 42, 4, 174 are optimal;
* the exact value of the best constant in Corollary 2;
* novelty of the estimate in Corollary 2 (it is known); only the explicit function is new.
