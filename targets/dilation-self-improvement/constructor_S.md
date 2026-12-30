Curated by Paata Ivanisvili

# N104: the dimension-free dilation inequality implies the sharp one

Scout C as constructor S. Started Tuesday 29 December 2026, 9:05 PM PT.

**Status.** PROVED (Theorem 1). It answers the printed remark in the literal sense: one *can* go from (1.1) to (1.3), for every n, by an argument that uses about A ↦ A_δ only three formal properties and never its definition. Theorem 2 (audited earlier, sheet N104) shows that one of the three properties cannot be dropped. The reduction to dimension one is by the localization theorem; this is not claimed to be avoidable.

## Claims

Fix 0 < δ < 1. A *core operation* ♭ assigns to every n ≥ 1, every non-empty open convex K ⊂ ℝⁿ and every Borel set A ⊂ K a universally measurable set A♭ ⊂ A (computed in K) such that
- **(M)** A ⊂ A' ⊂ K implies A♭ ⊂ (A')♭;
- **(P)** if P: ℝᴺ → ℝⁿ is affine, K̃ ⊂ ℝᴺ is open and convex, P(K̃) ⊂ K, x ∈ K̃ and P(x) ∈ A♭, then x ∈ (K̃ ∩ P⁻¹(A))♭, computed in K̃.

It has the *prolongation property* if
- **(E)** for every bounded interval K = (y,z), every A ⊂ K and every x ∈ A♭ with [x,z) ⊂ A, and for every z' > z: all points of [x,z') belong to (A ∪ [z,z'))♭, computed in (y,z').

**Theorem 1.** Let ♭ be a core operation with (E) such that
 |A| ≥ |A♭|^δ |K|^(1−δ) for all bounded open intervals K ⊂ ℝ and all Borel A ⊂ K. (1.1)
Then for all n ≥ 1, all bounded open convex K ⊂ ℝⁿ and all Borel A ⊂ K with |A♭| > 0
 |A|^(1/n) ≥ δ|A♭|^(1/n) + (1−δ)|K|^(1/n). (1.3)

**Corollary.** The operation A ↦ A_δ has (M), (P), (E). So for it (1.1), even only for intervals, implies (1.3) in every dimension.

**The hypotheses are needed.** Without (1.1): A♭ = A has (M), (P), (E), and (1.3) fails for it if |A| < |K|. Without (P): take A♭ = A_δ for n = 1 and A♭ = A for n ≥ 2. Without (E): there is a core operation ♯ with A_δ ⊂ A♯ for which the dimension-free inequality holds for all log-concave measures in all dimensions, and (1.3) fails in every dimension (Theorem 2 = sheet N104, Theorem 2; paper `dilation-from-dimension-free`, Theorem 1.3; both checks passed).

## Ledger
Theorem 1, Corollary, Lemmas 1–4: [proved] below. Theorem 2: [proved], quoted. Localization theorem of Fradelizi–Guédon: [cited].

## Proof of the Corollary (A_δ has the three properties)

(M) is clear. (P): let P(x) ∈ A_δ and let Δ ⊂ K̃ be a segment with x ∈ Δ. If P is constant on Δ, then Δ ⊂ P⁻¹(P(x)) ⊂ P⁻¹(A). Otherwise P is injective and affine on Δ, P(Δ) ⊂ K contains P(x), and proportions are preserved. (E): let q ∈ [x,z') lie in a segment [c,d] ⊂ (y,z'), and A' = A ∪ [z,z'). If c ≥ x, then [c,d] ⊂ A'. If c < x, then |[c,d] ∖ A'| = |[c,x] ∖ A| ≤ δ(x−c) ≤ δ(d−c), because x ∈ A_δ. ∎

## Step 1: a change of scale gives the inequality on every segment

**Lemma 1.** Let ♭ be as in Theorem 1, K ⊂ ℝⁿ, x ∈ A♭ and y ∈ K, y ≠ x. Then |[x,y] ∖ A| ≤ δ|x−y| (length on the line).

*Proof.* Let ℓ = |x−y|, e = (x−y)/ℓ, P(t) = y + te. As K is open, P((0,ℓ+ε)) ⊂ K for some ε > 0. By (P), ℓ belongs to the ♭-core of A₁ = (0,ℓ+ε) ∩ P⁻¹(A) in (0,ℓ+ε). By (M) the same holds for A₂ = A₁ ∪ [ℓ,ℓ+ε). Let R > ℓ+ε. By (E) all points of [ℓ,R) belong to the ♭-core of A₃ = A₂ ∪ [ℓ+ε,R) in (0,R). So (1.1) gives |A₃| ≥ (R−ℓ)^δ R^(1−δ). Since (0,R) ∖ A₃ = (0,ℓ) ∖ P⁻¹(A),
 |[x,y] ∖ A| = R − |A₃| ≤ R(1 − (1−ℓ/R)^δ) → δℓ (R → ∞). ∎

This is the only place where (1.1) and (E) are used, and (1.1) is used for sets that are not lifted from A.

## Step 2: dimension one with weights

Let m = n−1, J = (α,β) a bounded interval, φ > 0 concave on J, V(dr) = φ(r)^m dr, and Φ(u) = (δu^(1/n) + 1−δ)ⁿ for 0 ≤ u ≤ 1. Φ is increasing and concave (Φ'(u) = δ(δ+(1−δ)u^(−1/n))^(n−1) decreases), Φ(1) = 1. So χ(v) = 1 − Φ(1−v) is convex with χ(0) = 0, and Σχ(v_k) ≤ χ(Σv_k) if v_k ≥ 0, Σv_k ≤ 1.

**Lemma 2.** Let G(x) = V((x,β)). Then g = G^(1/n) is concave and strictly decreasing on J.

*Proof.* G' = −φ^m is locally Lipschitz. At a point x where φ is differentiable, with a = φ(x), s = φ'(x): (G^(1/n))'' ≤ 0 is equivalent to nGG'' ≤ (n−1)G'², that is, to −nsG ≤ aⁿ. This is clear for s ≥ 0. For s < 0 we have φ(t) ≤ a − |s|(t−x) for t > x, so G(x) ≤ ∫₀^(a/|s|) (a−|s|r)^m dr = aⁿ/(n|s|). ∎

**Lemma 3 (a gap on one side).** Let b ∈ J and let B' ⊂ (α,b) be a Borel set with |B' ∩ (y,b)| ≤ δ(b−y) for all y ∈ (α,b). Then V(B') ≤ V(J)·(1 − Φ(V((b,β))/V(J))). The mirror image holds as well.

*Proof.* Let Y = V(J)^(1/n) and η_b = g(b). The inverse h of g maps (0,Y) onto J; it is decreasing and concave (Lemma 2). So −h' = w is positive and nondecreasing. V((x,β)) = g(x)ⁿ, so in the variable η = g(x) the measure V has the density nη^m. Let B'' = g(B') ⊂ (η_b,Y). For θ ∈ (η_b,Y) the hypothesis with y = h(θ) says
 ∫_{B''∩(η_b,θ)} w dη ≤ δ ∫_{η_b}^θ w dη.
The function k = 1/w is positive, bounded and nonincreasing on (η_b,Y), so it is a mixture (with positive weights) of the functions 1_(η_b,θ), θ ≤ Y. Hence |B''| = ∫_{B''} kw dη ≤ δ ∫_{η_b}^Y kw dη = δ(Y−η_b). As the density nη^m is nondecreasing, a set of this length has at most the mass of the interval of the same length at the end Y:
 V(B') ≤ Yⁿ − (Y − δ(Y−η_b))ⁿ = Yⁿ − (δη_b + (1−δ)Y)ⁿ. ∎

**Lemma 4.** Let V(J) = 1, let D ⊂ A ⊂ J be Borel sets with V(D) > 0, and suppose |[x,y] ∖ A| ≤ δ|x−y| for all x ∈ D, y ∈ J. Then V(A) ≥ Φ(V(D)).

*Proof.* Let B = J ∖ A and let D̄ be the closure of D in J. By continuity the hypothesis holds for x ∈ D̄. So B has upper density at most δ < 1 at every point of D̄, and |B ∩ D̄| = 0 by Lebesgue's theorem. Let J_k be the components of J ∖ D̄. We show V(B ∩ J_k) ≤ χ(V(J_k)). Then V(B) ≤ Σχ(V(J_k)) ≤ χ(1−V(D̄)) = 1 − Φ(V(D̄)), and Φ is increasing.
(i) J_k = (α,b), b ∈ D̄. The hypothesis at x = b is that of Lemma 3, and V((b,β)) = 1 − V(J_k). The case J_k = (a,β) is symmetric.
(ii) J_k = (a,b) with a,b ∈ D̄. Put u = V((α,a)) > 0, v = V((b,β)) > 0, s = u+v = 1−V(J_k) < 1. As V((α,a)) = u < u/s and V((α,b)) = 1−v > u/s (because s(1−v)−u = v(1−s) > 0), there is z ∈ (a,b) with V((α,z)) = u/s, V((z,β)) = v/s. Lemma 3 on (z,β) with the point b, and its mirror image on (α,z) with the point a, give
 V(B∩(z,b)) ≤ (v/s)(1−Φ(s)), V(B∩(a,z)) ≤ (u/s)(1−Φ(s)).
The sum is 1−Φ(s) = χ(V(J_k)). ∎

(Lemma 3 and the choice of z are the argument of `paper/dilation-transport`, §§4–5, there with the increasing map from the extremal measure; for κ = 1/n this map is the function h.)

## Step 3: reduction to dimension one, end of the proof of Theorem 1

*Theorem [FG] (Fradelizi and Guédon, Discrete Comput. Geom. 31 (2004), 327–335; quoted as in Fradelizi, arXiv:0807.0080, §4).* Let K₀ ⊂ ℝⁿ be compact and convex, s ∈ [−∞,½], f: K₀ → ℝ upper semicontinuous, P_f the set of the s-concave probability measures λ on K₀ with ∫f dλ ≥ 0, and Ψ a convex upper semicontinuous function on the probability measures on K₀. Then sup_{P_f} Ψ is attained at a point mass at some x with f(x) ≥ 0, or at a measure on a segment [a,b] with ∫f dν = 0 whose density ψ is such that ψ^γ is affine on [a,b], γ = s/(1−s).

For n = 1 Theorem 1 is Lemma 1 with Lemma 4 for V = normalized length. Let n ≥ 2 and let μ be the normalized volume on K; it is 1/n-concave (Brunn–Minkowski). Suppose that μ(A) < Φ(μ(A♭)). Since A♭ is universally measurable and Φ is continuous, there is a compact set D₀ ⊂ A♭ with λ₀ = μ(D₀) > 0 and μ(A) < Φ(λ₀), and then an open set G with A ⊂ G ⊂ K and μ(G) < Φ(λ₀). Apply [FG] with K₀ = closure of K, s = 1/n, f = 1_{D₀} − λ₀ (upper semicontinuous, because D₀ is compact) and Ψ(ν) = −ν(G) (affine and upper semicontinuous, because G is open). As μ ∈ P_f, the extremal measure ν satisfies ν(G) ≤ μ(G) < Φ(λ₀) ≤ 1.

If ν is the point mass at x, then x ∈ D₀ ⊂ A ⊂ G and ν(G) = 1, a contradiction. So ν lives on a segment [a,b], has there the density ℓ^(n−1) with an affine function ℓ > 0 on (a,b), and ν(D₀) = λ₀. The segment contains a point of D₀ ⊂ K and a, b lie in the closure of K; so I = (a,b) ⊂ K. By Lemma 1 (in K) the sets D = D₀ ∩ I and A ∩ I satisfy the hypothesis of Lemma 4 on I. Hence ν(G) ≥ ν(A ∩ I) ≥ Φ(ν(D)) = Φ(λ₀), a contradiction. ∎

*Remark (other measures).* The same proof with s = κ ∈ (0,½] gives ν(A) ≥ (δν(A♭)^κ + 1−δ)^(1/κ) for every κ-concave probability measure ν on K. For κ ≤ 0 replace g = G^(1/n) by log G or −G^κ.

## What this says about the printed sentence

1. The source: "it is not clear whether one can go in the opposit direction", from (1.1) to (1.3). Theorem 1 goes this way for all n, and it is an implication with a truth value: it holds for a class of operations, A ↦ A_δ is one of them, and the proof never uses the definition of A_δ. Without (1.1) the conclusion is false (A♭ = A), so (1.1) is used in an essential way.
2. The other direction of the answer is Theorem 2: monotonicity, affine maps, restrictions and liftings together with the inequality for all log-concave measures are not enough; one more property is needed, and (E) is one.
3. The analogy of the source with Brunn–Minkowski is visible in Step 1: as there, the dimension-free inequality is applied after a change of scale (R → ∞), and only its linear part survives.

## Literature and credit
(1.1): Nazarov–Sodin–Volberg. (1.3) and its κ-concave forms: Bobkov–Nazarov 2007, Theorem 1.1; Fradelizi 2009, Theorem 1. The reduction to dimension one by [FG] is Fradelizi's. Definition of core operations, property (E), the step A♭ ⊂ A_δ and Theorem 2: `paper/dilation-from-dimension-free` (there (1.3) was quoted for the last step). Lemma 3 with the interior splitting: `paper/dilation-transport`, §§4–5. New here: the implication as one statement with a self-contained proof that does not quote (1.3); the needed-hypotheses list. No earlier derivation of (1.3) from (1.1) was found by the project (searches of December 2026).

## Where an auditor should attack
1. Lemma 1: (P) is applied to an interval mapped into K; (E) prolongs by R; (1.1) is applied to A₃, whose core contains [ℓ,R).
2. Lemma 3: monotonicity of w and the mixture representation of 1/w (direction!). Test: n = 2, φ(r) = 1−r, B' = (0,δb): equality.
3. Lemma 4(ii): the choice of z.
4. Step 3: semicontinuity of f and Ψ; segment inside K; Lemma 1 is used in K, not on the segment.

## Strongest objections (for the status panel)
(a) For A♭ = A_δ Lemma 1 is the definition of A_δ, so for this operation Steps 2 and 3 are a proof of (1.3) without (1.1). Reply: the question is whether (1.1) implies (1.3); an implication is tested on everything that satisfies the hypothesis, and there it is true and not void.
(b) The proof uses localization, as all known proofs do; a reader who wants only a change of scale, as for Brunn–Minkowski, does not get it for n ≥ 2. Reply: the source does not exclude localization (compare N105).

## Proposed sheet text (LaTeX)
\begin{theorem} Let $0<\delta<1$, and let $A\mapsto A^\flat$ be a core operation (monotone, compatible with affine maps into $K$) with the prolongation property (E). If $|A|\ge|A^\flat|^\delta|K|^{1-\delta}$ holds for bounded intervals $K$, then $|A|^{1/n}\ge\delta|A^\flat|^{1/n}+(1-\delta)|K|^{1/n}$ holds in every dimension whenever $|A^\flat|>0$. In particular \textup{(1.1)} implies \textup{(1.3)} for $A\mapsto A_\delta$, by an argument that uses only these formal properties. Without \textup{(E)} the implication is false in every dimension (Theorem~2). \end{theorem}
Status line: "Answered in the literal sense: yes. The dimension-free inequality implies the sharp one for every operation that has the formal properties of $A\mapsto A_\delta$ and is stable under prolongation of intervals; the formal properties without this stability are not enough. For $n\ge2$ the proof uses localization; a derivation by a change of scale alone, as for Brunn--Minkowski, is not known."
