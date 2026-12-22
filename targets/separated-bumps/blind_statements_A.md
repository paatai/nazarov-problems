Curated by Paata Ivanisvili

# Separated (one-sided) bump theorem — statements only (level 1)

Task for the reader: prove or refute each claim below from this file alone.

## 1. Definitions and normalizations

**Cubes and averages.** A cube is a half-open cube Q = ∏_{i=1}^n [a_i, a_i+h) ⊂ R^n, h > 0. |E| is Lebesgue measure, ⟨f⟩_Q = |Q|^{-1}∫_Q f dx, and u(E) = ∫_E u dx.

**Weights.** A weight is a locally integrable function u: R^n → [0,∞). Zeros are allowed. No relation between u and v is assumed except the conditions stated in the theorems.

**Young functions.** Φ: [0,∞) → [0,∞) is a Young function if it is convex, Φ(0) = 0 and Φ is not identically 0. (So Φ is finite, continuous, nondecreasing and tends to ∞. It may vanish on an interval [0,t_0]. It is NOT assumed to be doubling, and no monotonicity of quotients such as Φ(t)/(t log t) is assumed.)

**Luxemburg norm.** ‖f‖_{Φ,Q} = inf{λ > 0 : ⟨Φ(|f|/λ)⟩_Q ≤ 1} ∈ [0,∞], inf ∅ = ∞. In products, 0·∞ = 0.

**Integrability of the bump.** For 1 < q < ∞ write Φ ∈ (I_q) if ∫_{t_0}^∞ (t/Φ(t))^{q−1} dt/t < ∞ for some t_0 > 0 with Φ(t_0) > 0. For q = 2 this is ∫^∞ dt/Φ(t) < ∞.

**Calderón–Zygmund operators.** T is a linear operator, bounded on L²(R^n), with a kernel K defined for x ≠ y such that
- |K(x,y)| ≤ C_K |x−y|^{−n};
- |K(x,y)−K(x′,y)| + |K(y,x)−K(y,x′)| ≤ ω(|x−x′|/|x−y|)|x−y|^{−n} whenever |x−y| > 2|x−x′|, where ω: [0,1] → [0,∞) is increasing, subadditive, ω(0) = 0 and ‖ω‖_Dini = ∫_0^1 ω(t)dt/t < ∞;
- Tf(x) = ∫K(x,y)f(y)dy for x ∉ supp f (f ∈ L², compactly supported).

On integrable functions with compact support T is understood through its extension L¹ → L^{1,∞}. Put C_T = ‖T‖_{L²→L²} + C_K + ‖ω‖_Dini.

Throughout, 1 < p < ∞ and p′ = p/(p−1).

## 2. Claims

**Theorem 1 (p = 2).** Let Φ_1, Φ_2 be Young functions with ∫^∞ dt/Φ_i(t) < ∞, i = 1, 2. Let u, v be weights with

  K_1 := sup_Q ‖u‖_{Φ_1,Q}⟨v⟩_Q < ∞ and K_2 := sup_Q ⟨u⟩_Q‖v‖_{Φ_2,Q} < ∞,

the suprema over all cubes. Then for every Calderón–Zygmund operator T and every bounded measurable f with compact support,

  ∫|T(fu)|² v dx ≤ C (K_1+K_2) ∫|f|² u dx,

where C depends only on n, C_T, Φ_1 and Φ_2.

(With Φ_1 = Φ_2 = Φ and u, v > 0 a.e. this is the "one-sided bump conjecture" as formulated in F. Nazarov, A. Reznikov, A. Volberg, *Bellman approach to the one-sided bumping for weighted estimates of Calderón–Zygmund operators*, arXiv:1306.2653, Section 1.2. In particular the conclusion of Theorem 3.1 of that paper holds for every Φ with ∫^∞dt/Φ < ∞, without the additional hypotheses made there on the functions called Φ_0 and ε.)

**Theorem 2 (1 < p < ∞).** Let Φ_1 ∈ (I_p) and Φ_2 ∈ (I_{p′}). Let u, v be weights with

  K_1 := sup_Q ‖u‖_{Φ_1,Q}^{p−1}⟨v⟩_Q < ∞ and K_2 := sup_Q ⟨u⟩_Q‖v‖_{Φ_2,Q}^{p′−1} < ∞.

Then for every Calderón–Zygmund operator T and every bounded measurable f with compact support,

  ‖T(fu)‖_{L^p(v)} ≤ C (K_1^{1/p} + K_2^{1/p′}) ‖f‖_{L^p(u)},

where C depends only on n, p, C_T, Φ_1 and Φ_2.

(The second condition is equivalent to sup_Q ⟨u⟩_Q^{p−1}‖v‖_{Φ_2,Q} < ∞.)

**Theorem 3 (weak type from one condition).** Let Φ_2 ∈ (I_{p′}) and let u, v be weights with K_2 = sup_Q ⟨u⟩_Q‖v‖_{Φ_2,Q}^{p′−1} < ∞. Nothing is assumed about ‖u‖_{Φ,Q}. Then for every Calderón–Zygmund operator T, every bounded measurable f with compact support and every λ > 0,

  v({x : |T(fu)(x)| > λ}) ≤ C K_2^{p−1} λ^{−p} ∫|f|^p u dx,

where C depends only on n, p, C_T and Φ_2.

## 3. What may be used

As black boxes, with their exact hypotheses:
- Pointwise sparse domination: A. K. Lerner, *On pointwise estimates involving sparse operators*, New York J. Math. 22 (2016), 341–349 (arXiv:1512.07247), Theorem 3.1. For T as above and every compactly supported f ∈ L¹(R^n) there is a family S of cubes and pairwise disjoint measurable sets E_Q ⊂ Q (Q ∈ S) with |E_Q| ≥ η_n|Q|, such that |Tf(x)| ≤ c_n C_T Σ_{Q∈S} ⟨|f|⟩_Q 1_Q(x) for a.e. x. (η_n, c_n > 0 depend only on n.)
- Two-weight testing theorems for positive dyadic operators: M. Lacey, E. Sawyer, I. Uriarte-Tuero, *Two weight inequalities for discrete positive operators*, arXiv:0911.3437; S. Treil, *A remark on two weight estimates for positive dyadic operators*, Abel Symp. 9 (2015), 185–195 (arXiv:1201.1455).
- The Carleson embedding theorem, the facts on dyadic lattices in A. Lerner, F. Nazarov, *Intuitive dyadic calculus: the basics*, Expo. Math. 37 (2019), 225–265 (arXiv:1508.05639), and textbook facts on Orlicz norms and maximal functions.

Not to be used or consulted: any paper that claims a separated bump theorem for general Young functions, in particular the unrefereed preprint arXiv:2610.35949.

## 4. What is NOT claimed

- No claim about the sharp dependence of C on Φ_1, Φ_2, p, n or C_T.
- No claim that the conditions are necessary.
- No claim about Bellman functions, or about which hypotheses the Bellman function method of arXiv:1306.2653 needs.
- No claim for p = 1 or p = ∞, for matrix weights, or for measures without densities.
- No claim of priority: the authorship of the ideas is not discussed here.
