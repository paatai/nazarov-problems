Curated by Paata Ivanisvili

# Statements for a blind reconstruction (N105, needles are forced)

Only the setting and the claims. The task: prove or refute every claim without looking at any other file of this folder.

## 1. Setting

n ≥ 1. K ⊂ ℝⁿ is a closed convex set, μ is a probability measure on K that has a density with respect to Lebesgue measure, C ⊂ K is closed, 0 < μ(C) < 1, G = K∖C, δ ∈ (0,1). μ_C = μ(·∩C)/μ(C). [x,z] is the closed segment, mes is the length. A always denotes a set with C ⊂ A ⊂ K. For a pair (x,z) ∈ C×K we consider the condition

 (1) mes(A∩[x,z]) ≥ (1−δ)|x−z|.

If C is contained in the set A_δ of Bobkov and Nazarov, then (1) holds for all (x,z) ∈ C×K, and conversely (a segment in K that contains x is the union of two segments that start at x). For κ ∈ (−∞,1/n] let φ(u) = (δu^κ+1−δ)^{1/κ} if κ ≠ 0 and φ(u) = u^δ if κ = 0. The sharp dilation inequality says: if μ is κ-concave and (1) holds for all (x,z) ∈ C×K, then μ(A) ≥ φ(μ(C)).

**Plans.** A plan is a probability measure π on C×K with the marginals μ_C and μ. A map T: C → K with T_#μ_C = μ gives the plan (id,T)_#μ_C. The information of the plan about A is

 (I_π) for π-almost every (x,y): (1) holds for all pairs (x,z) with z ∈ [x,y].

Let 𝓕_π be the closure of {(x,z): (x,y) ∈ supp π, z ∈ [x,y]} in C×K.

**Sufficient families.** Let b ∈ (0,1]. A set 𝓕 ⊂ C×K is *b-sufficient* if μ(A) ≥ b for every closed A that satisfies (1) for all (x,z) ∈ 𝓕. A plan π is *b-sufficient* if μ(A) ≥ b for every closed A with (I_π). We test only closed sets A; if an implication holds for all Borel sets A, then it holds for closed ones, so the necessary conditions below hold for it, too. *Sufficient* without a number means b = φ(μ(C)), the sharp bound.

The point of the definition: if a proof uses the set A only through its densities on the segments of a plan (or of any other family), then the family is sufficient. This remains true if the plan was chosen with a view to A, as long as the last step uses only these densities.

**Needle decompositions.** Let 𝓕 ⊂ C×K be closed. A *needle decomposition of μ along 𝓕 with value w* consists of finite positive Borel measures ν₀ on G and m on 𝓕∖{x=z}, and of measures ν_{xz} on [x,z]∖C for (x,z) ∈ 𝓕, x ≠ z, of the form ν_{xz} = θ·|x−z|^{−1}mes⌞([x,z]∖C) with one Borel function θ: G → [0,1], such that

 (2) μ(E) = ν₀(E) + ∫ν_{xz}(E) dm(x,z) for all Borel sets E ⊂ G, and w = ν₀(G) + δ·m(𝓕).

So μ on K∖C is a superposition of measures on segments that start in C, plus a rest ν₀.

## 2. Claims

> **Theorem 1 (every proof is a decomposition into needles).** Let K, μ, C, δ be as in §1 (μ need not be κ-concave), let 𝓕 ⊂ C×K be closed, and let b ∈ (0,1]. The following are equivalent.
> (i) 𝓕 is b-sufficient: every closed A with (1) on 𝓕 has μ(A) ≥ b.
> (ii) Every Borel set A with (1) on 𝓕 has μ(A) ≥ b.
> (iii) There is a needle decomposition of μ along 𝓕 with value at most 1−b.
> Moreover the infimum of μ(A) over all A in (i) and over all A in (ii) is the same number, namely 1 minus the minimal value of a needle decomposition along 𝓕, and the minimum is attained.

> **Corollary 1 (plans).** A plan π is b-sufficient if and only if there is a needle decomposition of μ along 𝓕_π with value at most 1−b. In particular, if the sharp dilation inequality for (μ,C) follows from (I_π), then the segments of π contain, up to closure, needles which decompose μ on K∖C and prove the inequality.

> **Corollary 2 (the full information).** For fixed (μ,C) and b the following are equivalent: every Borel set A with C ⊂ A_δ, that is, with (1) on C×K, has μ(A) ≥ b; there is a needle decomposition of μ along C×K with value at most 1−b. So the sharp dilation inequality itself, for a given closed C, is equivalent to the existence of a needle decomposition with value at most 1−φ(μ(C)).

Now let n ≥ 2 and κ ∈ (−∞,1/n]. (For κ > 1/n there is no κ-concave probability measure with a density on ℝⁿ.) In the following pairs (μ,C) the sharp inequality is an equality.
* **(E₊)** 0 < κ ≤ 1/n. K is a convex body whose boundary contains no segment, p ∈ K, C = p+s(K−p) with 0 < s < 1. If κ = 1/n, then μ is the uniform measure on K. If κ < 1/n, then p ∈ ∂K, and the density of μ is c·ℓ(w−p)^{1/κ−n}, where ℓ is a linear functional with ℓ > 0 on (K−p)∖{0}. *Extremal needles:* the pairs (x₀,z₀) = (p+s(e−p), e), e ∈ ∂K, e ≠ p.
* **(E₀)** κ = 0. D ⊂ ℝ^{n−1} is a convex body, ψ: D → ℝ is continuous and strictly convex, K = {(w′,t): w′ ∈ D, t ≤ −ψ(w′)}, the density of μ is c·e^t, C = {(w′,t): w′ ∈ D, t ≤ −ψ(w′)−a} with a > 0. *Extremal needles:* (x₀,z₀) = ((w′,−ψ(w′)−a), (w′,−ψ(w′))), w′ ∈ D.
* **(E₋)** κ < 0. D as before, α: D → (0,∞) is continuous and strictly concave, K = {(tv,t): v ∈ D, t ≥ 1/α(v)}, the density of μ is c·t^{1/κ−n}, C = {(tv,t): v ∈ D, t ≥ S/α(v)} with S > 1. *Extremal needles:* (x₀,z₀) = ((S/α(v))(v,1), (1/α(v))(v,1)), v ∈ D.

Let 𝓝 ⊂ C×K be the set of the extremal needles. The segments [x₀,z₀], (x₀,z₀) ∈ 𝓝, are pairwise disjoint, meet C only in x₀, and cover K∖C. These are the needles of the localization method: the rays from p in (E₊), the parallel lines in (E₀), the rays from 0 in (E₋).

> **Theorem 2 (in the extremal cases the needles are forced and unique).** Let (μ,C) be one of the pairs (E₊), (E₀), (E₋), and let δ ∈ (0,1). Then μ is κ-concave, C is closed, 0 < μ(C) < 1, and there is a closed set A₀ with (1) for all (x,z) ∈ C×K and μ(A₀) = φ(μ(C)). Moreover:
> (a) A set 𝓕 ⊂ C×K is sufficient if and only if its closure contains 𝓝.
> (b) A plan π is sufficient if and only if supp π contains 𝓝.
> (c) Among the needle decompositions of μ along C×K with value at most 1−φ(μ(C)) the measures ν₀ and m are unique. The measure m is carried by 𝓝, and its support contains 𝓝.

> **Corollary 3 (maps).** Let (μ,C) be as in Theorem 2, and let T: C → K be a Borel map with T_#μ_C = μ whose plan is sufficient. Then for every extremal needle (x₀,z₀) and every ε > 0 the set {x ∈ C: |x−x₀| < ε, |T(x)−z₀| < ε} has positive measure. If T is continuous at x₀, then T(x₀) = z₀.

> **Corollary 4.** Let n ≥ 2, κ ∈ (−∞,1/n], δ ∈ (0,1) and u ∈ (0,1). There are a κ-concave probability measure μ with a density on ℝⁿ and a closed set C with μ(C) = u for which every sufficient plan contains in its support all needles of a decomposition of K∖C into segments, and for which these needles are the only needles that can occur in a proof.
