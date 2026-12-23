Curated by Paata Ivanisvili

# Second check of the optional additions, paper/weak-type-multipliers

Tuesday, 22 December 2026, 04:08–04:29 PT. The checker is the writer of draft 1; the additions are due to the two paper auditors. Checked: Section 5 of `AUDIT_paper_2.md` (md5 1ef9b115fa84c9c88cc11b481ac82381) with the four diffs `code_audit2/optional_1…4*.diff`, and the optional addition of `AUDIT_paper_1.md` (md5 e308115d86c8f429275a65d10fade396). Numbers of statements are those of the final paper.

| Addition | Source | Result | In the paper |
|---|---|---|---|
| 4: **the constants of the two classes are equal for every single weight**, one- and two-sided level sets, on dyadic intervals and on the line | audit 2 | **VALID**, complete proof | yes: Theorem 4, Section 6 |
| 1: the weight has to be rearranged also for one-sided level sets, if both means are kept | audit 2 | **VALID** | yes: Proposition 8.2 |
| 2: Theorem 3 also at the points x₃ = \|x₁\|x₅, that is, on the whole domain of the source | audit 2 | **VALID** | yes: end of Section 7 |
| 3: g_J = −V_J | audit 2 | **VALID** | yes: Remark 4.2 |
| w ≡ 1, two-sided level sets: the coincidence can be read off from a published formula | audit 1 | **VALID** | yes: one sentence in Section 1.3 |

So every addition has been checked by two readers. They were not read by a third one.

## 1. Addition 4: a single weight

**Statement.** w a weight on I, ess inf w > 0; φ, ψ step functions, ψ a transform of φ with multipliers in [−1,1]; δ > 0. Then there are φ̃, ψ̃ with multipliers ±1, ⟨ψ̃⟩ = ⟨ψ⟩, ∫|φ̃|w ≤ ∫|φ|w+δ, w{ψ̃ ∈ G} ≥ w{ψ ∈ G}−δ. The weight is the same, the mean of φ may change.

**Derived again, in my own words.** Let T = {ψ ∈ G}, m_J = ess inf_J w, R the set of positions from which the whole set can be reached at the cost m_J|φ| with signs, S the complement.

1. *End costs.* From P ∈ R a node J can be finished with signs at the cost m_J|ξ(P)|+η (one short interval where the mean of w is close to m_J). From P ∈ S a leaf J ⊂ T can be finished at the cost w_Jg₀(P)+η, g₀ = p+q or p+q−2pq. For w = 1 this is Lemma 3.1(b) or convexity in p between (0,q) and (1,q). For general w: interchanging the functions on the two halves of a dyadic interval keeps the start, the multipliers in {−1,1} and the defect. The two costs ½(c₊w₊+c₋w₋) and ½(c₋w₊+c₊w₋) have the arithmetic mean w_J⟨|φ̃|⟩_J; so one of them is not larger than that, and induction gives the claim. Correct, also if w is not constant on the leaf.
2. *Minimum.* A configuration is a finite tree 𝒯 with positions P_J at its τ ends (P_J ∈ R if J is not a leaf), all steps with Δp Δq ≤ 0, and p+q at the root prescribed. The cost bounds |ξ| at all nodes because m_J > 0; |Δp|+|Δq| = |Δξ| bounds the steps; the root lies on a line p+q = const. So minimal configurations exist and form a compact set. The given (φ,ψ) is a configuration with the cost ⟨|φ|w⟩.
3. *Smallest tree.* If an inner node had P_K ∈ R, one could stop there, at a cost that is not larger. So P_K ∈ S for all inner nodes. Then no end position is a corner φ = 0, ψ = ±1 of S: from P_K ∈ S the step to such a corner has Δp Δq = 4pq or 4(1−p)(1−q) > 0.
4. *One free direction at each end.* Interior of R, or leaf outside T: (1,1), cost constant. Boundary of S: along the side, cost |ξ| affine, because ξ ≠ 0 by 3, and the point stays in R. S: (1,1), cost g₀ affine or concave.
5. *Count.* Take a minimal configuration with the largest number of axis-parallel steps (each with a fixed choice of the common coordinate) and, among these, with the largest Σ|P_J|². If one of the τ−1 steps is not axis-parallel, there are at most (τ−2)+1 linear conditions for τ parameters. So there is a line of configurations through X. The other steps have Δp Δq < 0 and stay admissible for a short time. The cost is at most affine along the line and minimal at X, so it is constant; the number of axis-parallel steps does not decrease; but Σ|P_J|² is strictly convex along the line. Contradiction.
6. *Constants.* φ of the source enters T_ε^Iφ only through its Haar coefficients, so the mean of φ̃ is irrelevant, and ⟨ψ⟩ = 0 is kept. Passage to φ ∈ L¹(I,w): E_nw ≤ [w]w. On the line: the best constant for w is the supremum over I ∈ 𝒟 of those for w|_I; both inequalities are in Section 5, without the periodic extension.

No gap found. The proof uses from Sections 2–4 only positions, regions, Lemma 2.2(a), Lemma 3.1(b) and the convexity of g_J in p; it does not use Theorem 1.

**What I tried to break.** Trees with one end; T = ∅; end positions at the corners (1,0), (0,1), at the corners O, O′, and on the boundary of S for leaves in and outside T; a step that is trivial (both ends equal); weights that are not constant on leaves; the case that the minimal tree is not unique; S unbounded (one-sided); [w]_{A₁} finite only on I.

**The count explains the examples.** If the mean of φ is prescribed too, there are two conditions at the root. Then the same argument shows that at most one step is not axis-parallel: with two such steps there would be at most 2+(τ−3) conditions for τ parameters. (Trees without a configuration are left out; the tree of all nodes has one.) In Propositions 8.1 and 8.2 one such step is needed. The paper says this in one paragraph after Proposition 6.2; auditor 2 has the same count in Section 5 of his report.

**Numerical control, own program** (`code_second_check/single_weight_enumeration.py`, output `.txt`; exact integers, all configurations on a lattice; 184 random weights with 4 or 8 pieces and random sets T; not used in the proof).
- Two-sided level sets: 3236 pairs (weight, ⟨ψ⟩). Multipliers in [−1,1] with positions in (1/N)ℤ², N = 2 or 4, are never better than signs with positions in the lattice of step 1/24 or 1/48.
- One-sided level sets: 3236 pairs, no case where multipliers are better, if one uses that the costs are homogeneous.
- A warning for a later reader: with the *same* coarse lattice for both classes the signs look worse in several hundred cases. This is an effect of the lattice. Steps with signs satisfy linear equations, and the best positions have larger denominators. My first run was of this kind and seemed to contradict the theorem; the differences disappear on finer lattices, and in the one-sided case by homogeneity.
- Positive control: with both means prescribed the program finds a difference for 34 of 92 weights (two-sided) and 81 of 92 weights (one-sided).

**Literature.** Three web searches of 22 December 2026 for exactly this statement (one fixed weight, signs against multipliers in [−1,1], weak type) gave nothing. The works that compare the classes ([NRVV15], [NRVV18], [RV]) speak of suprema over weights or of w ≡ 1. "As far as we know" is adequate.

**Changes against the diff of the auditor.** Same proof. The function g is called g₀ (g_J has another meaning), the reduction to a constant weight in Lemma 6.1(ii) is written out, the boundedness of the configurations uses γ_J ≥ m_J|ξ| explicitly, the proof of the statement on constants is a little longer, and the abstract and Sections 1.1, 1.2, 1.4, 1.5 are adapted.

## 2. Addition 1: one-sided example (Proposition 8.2)

- Start: φ = 2, ψ = −3 is (p,q) = (1,3); ψ ≥ 1 means p+q ≤ 0. Correct.
- f₁ is continuous (a = 0, b = 1, a = b), it is ≥ 1−|ξ| for p+q ≤ 0 and ≥ −|ξ| otherwise. Slopes in p: q ≤ 0: ±1. 0 < q ≤ 1: 1, −(1−q), −1+q/p², and −1+q at p = 1+. q > 1: 1, 1−1/q, −1+q/p², which is −1+1/q at p = q+. Nonincreasing in all cases. Correct.
- A₁ = −3/2 on [−2,−1]. B₁ = −1/2−t/4−3/(4t)−1/(2(6−t)); tangent of 1/(6−t) at t = 2; 2√(27/128) = 3√6/8 = 0.91856; 73/80 = 0.9125, 15/16 = 0.9375. B₁(0), B₁(1), B₁(2) = −5/3, −3/2, −8/5. Correct.
- (ii): midpoint, multiplier 1/3, values −5/2, −3/2, 0; the sum is −5/4−9/40 = −59/40. Correct.
- `code_second_check/onesided_example.py`: exact arithmetic for all of this (37249 second differences of f₁, no violation). Independently of f₁, the smallest biconcave majorant on a lattice of step 1/8 gives the best first step with signs −1.48207 and the best first step with |ε| < 1 exactly −1.475.

## 3. Addition 2: the points x₃ = |x₁|x₅ (Section 7)

- |φ|w−φx₅ ≥ 0 with integral 0, so φ ≥ 0 and w = x₅ on {φ > 0}. For large n the triple with E_nw has the same five data (the minimum is x₅, because φ ≠ 0) and the same level set. Correct.
- β(r,s) = b(r,s,rx₅,x₄,x₅) is finite and between 0 and x₄; data exist also at these points. Two sets of data with equal s−r or s+r can be put on the two halves with the multiplier ±1. So β is concave in s−r and in s+r, hence continuous for r > 0. Correct.
- The identity for 2x₅∫φ̃⁻+∫|φ̃|(w̃−x₅) is correct. As w̃ takes only values of w, w̃−x₅ is 0 or at least a positive number that does not depend on δ. So ∫|φ̃−φ₀| ≤ Cδ. The triple (φ̂,ψ̂,w̃) has the data x. Correct.
- Weak type for the Lebesgue measure: |ψ̂−ψ̃| ≥ √δ on a set of measure at most C√δ. For [0,∞) add √δ to ψ̂; for |ψ| ≥ 1 divide both functions by 1−√δ, which also gives x₃ = rx₅ for the new r. Let δ → 0. Correct.
- For x₁ = 0 both classes have only φ = 0. In (2) and (3) the condition x₃ > |x₁|x₅ is now stated. Correct.

## 4. Addition 3: g_J = −V_J (Remark 4.2)

Induction on the length of the strategy. Constant strategy: J is a leaf by Lemma 2.1(i); the cost is −V_J(P), or P ∈ S, J ∈ T, the defect is 1 and −V_J(P) ≤ m_J ≤ m. Otherwise split: rule (S) with W_J ≤ V_J, or rule (W) with the biconcavity of V_J; the defects average. So g_J^η ≥ −V_J−mη. Correct. It justifies the words "value functions" in the abstract.

## 5. Sentence of audit 1 on w ≡ 1 and two-sided level sets

Formula (4.1) of [Os14], read in the text of the paper; F = ⟨φ⟩, G = ⟨ψ⟩, M = ⟨|φ|⟩. Along (1,ε,m) with |ε| ≤ 1: on D₃ the second derivative of 2M−F²+G² is −2+2ε² ≤ 0. On D₂ we have G ≠ 0, and B is the one-sided function of [NRVV18, Theorem 2.4] at (F,|G|−1,M), whose quadratic form is negative there if Δp Δq ≤ 0. B is C¹ between D₂ and D₃, and it reaches its maximum 1 at the boundary of D₁. The point (0,±1,0), where B is not continuous, can only be an end point of a segment in the domain, and for |ε| ≤ 1 such a segment runs in D₁. So B is concave along all these steps, and it is also the Bellman function for multipliers in [−1,1]. Correct.

## 6. Files

| File in `code_second_check/` | md5 |
|---|---|
| `single_weight_enumeration.py` | 5303760db4c84e94b292f93f8122962f |
| `single_weight_enumeration.txt` | ee1eb9ffc413e820ea90a60cb16cccbf |
| `onesided_example.py` | 76555b9e592db56146592993752cc04d |
| `onesided_example.txt` | eac6d59bc99ef151a387304d7b4a200a |
