Curated by Paata Ivanisvili

# N105. A proof of the sharp dilation inequality through the segments of a transference plan is always a decomposition into needles

Problem: N105 (Bobkov–Nazarov 2007, §1: "It is, however, not known whether one may reach sharp dilation-type inequalities by virtue of suitable transference plans, even in dimension one. Instead, here we apply the Lovász–Simonovits localization lemma"). Known in this project (`paper/dilation-transport`, version 4): the answer is yes for n = 1 (increasing map), and for every n by Monge's map; but for n ≥ 2 the segments of Monge's map are the needles of the localization method. Panel of 22 December 2026: missing is "for n ≥ 2 a proof by a plan that is not a decomposition into needles, or a theorem that there is none". This file proves the theorem that there is none. It also answers the question "Which segments suffice?" of Problem 12.1(a) of the paper.

**Status: complete proofs of all claims** (Theorem 1, Theorem 2, Corollaries 1–4). Constructor text; checks by others follow.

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

So μ on K∖C is a superposition of measures on segments that start in C, plus a rest ν₀. Such a decomposition *proves* the bound μ(A) ≥ 1−w for all Borel A with (1) on 𝓕, needle by needle:
 μ(K∖A) = ν₀(K∖A) + ∫ν_{xz}(K∖A)dm ≤ ν₀(G) + ∫|x−z|^{−1}mes([x,z]∖A)dm ≤ ν₀(G) + δm(𝓕) = w.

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

Let 𝓝 ⊂ C×K be the set of the extremal needles. The segments [x₀,z₀], (x₀,z₀) ∈ 𝓝, are pairwise disjoint, meet C only in x₀, and cover K∖C (Lemma 5). These are the needles of the localization method: the rays from p in (E₊), the parallel lines in (E₀), the rays from 0 in (E₋).

> **Theorem 2 (in the extremal cases the needles are forced and unique).** Let (μ,C) be one of the pairs (E₊), (E₀), (E₋), and let δ ∈ (0,1). Then μ is κ-concave, C is closed, 0 < μ(C) < 1, and there is a closed set A₀ with (1) for all (x,z) ∈ C×K and μ(A₀) = φ(μ(C)). Moreover:
> (a) A set 𝓕 ⊂ C×K is sufficient if and only if its closure contains 𝓝.
> (b) A plan π is sufficient if and only if supp π contains 𝓝.
> (c) Among the needle decompositions of μ along C×K with value at most 1−φ(μ(C)) the measures ν₀ and m are unique. The measure m is carried by 𝓝, and its support contains 𝓝.

> **Corollary 3 (maps).** Let (μ,C) be as in Theorem 2, and let T: C → K be a Borel map with T_#μ_C = μ whose plan is sufficient. Then for every extremal needle (x₀,z₀) and every ε > 0 the set {x ∈ C: |x−x₀| < ε, |T(x)−z₀| < ε} has positive measure. If T is continuous at x₀, then T(x₀) = z₀.

> **Corollary 4.** Let n ≥ 2, κ ∈ (−∞,1/n], δ ∈ (0,1) and u ∈ (0,1). There are a κ-concave probability measure μ with a density on ℝⁿ and a closed set C with μ(C) = u for which every sufficient plan contains in its support all needles of a decomposition of K∖C into segments, and for which these needles are the only needles that can occur in a proof.

*Meaning.* Monge's map is sufficient for all κ-concave μ and all C (`paper/dilation-transport`, Theorem 1.7), and its segments are needles. By Theorem 1 this is not a defect of that proof: whenever the sharp inequality follows from the densities of A on the segments of a plan, the segments of the plan contain a decomposition of μ into needles that proves it. By Theorem 2 a method that works for all pairs (μ,C) must produce, in the extremal cases, exactly the needles of the localization method. So for n ≥ 2 the sharp inequality can be reached by a transference plan (Monge's), but not by a plan that avoids needles.

*What is not claimed.* (1) The needles in Theorem 1 may overlap; only in the extremal cases are they shown to be disjoint and unique. (2) A sufficient plan may contain other segments, too; the plan μ_C⊗μ is always sufficient, by the inequality itself. (3) Nothing is said about proofs that use more about A than densities on segments that start in C.

## 3. Closed sets

**Lemma 1.** Let A be closed, C ⊂ A ⊂ K. (a) The set of all (x,z) ∈ C×K with (1) is closed. (b) If (1) holds on 𝓕 ⊂ C×K, then it holds on the closure of 𝓕. (c) (I_π) holds if and only if (1) holds on 𝓕_π.

*Proof.* Parametrize: mes(A∩[x,z]) = |x−z|·∫₀¹1_A(x+t(z−x))dt. (For x = z condition (1) is empty.) Let (x_k,z_k) → (x,z) satisfy (1). If x = z, there is nothing to prove. Let x ≠ z. Since A is closed, limsup_k 1_A(x_k+t(z_k−x_k)) ≤ 1_A(x+t(z−x)) for every t. By Fatou's lemma (all functions are at most 1) ∫₀¹1_A(x+t(z−x))dt ≥ limsup_k∫₀¹1_A(x_k+t(z_k−x_k))dt ≥ 1−δ. This is (a), and (b) follows. (c) Let H be the set of all (x,y) ∈ C×K such that (1) holds for (x,z) for all z ∈ [x,y]. H is closed: if (x_k,y_k) ∈ H converges to (x,y) and z = x+τ(y−x), then z_k = x_k+τ(y_k−x_k) → z, and (a) applies. If (I_π) holds, then π(H) = 1, so supp π ⊂ H, and by (b) condition (1) holds on 𝓕_π. The converse is clear, because π(supp π) = 1. ∎

So a plan π is b-sufficient if and only if the closed set 𝓕_π is b-sufficient, and a set 𝓕 is b-sufficient if and only if its closure is. (4)

## 4. Duality

C_c(G) is the space of continuous functions with compact support in G = K∖C (G is locally compact); we extend its elements by 0 to K, and they are then continuous on K. C_c^+(G) are the nonnegative ones. For β ∈ C_c(G) and (x,z) ∈ C×K put

 Lβ(x,z) = ∫₀¹β(x+t(z−x))dt; so Lβ(x,z) = |x−z|^{−1}∫_{[x,z]}β dmes for x ≠ z, and Lβ(x,x) = β(x) = 0.

**Lemma 2.** Let 𝓕 ⊂ C×K be closed and β ∈ C_c(G). Then Lβ is continuous on 𝓕 and tends to 0 at infinity on 𝓕, that is, Lβ ∈ C₀(𝓕).

*Proof.* Continuity follows from dominated convergence. Let the support of β lie in the ball B(0,R), and let (x_k,z_k) → ∞ in 𝓕. After passing to a subsequence, either |x_k−z_k| → ∞, and then |Lβ(x_k,z_k)| ≤ 2R·max|β|/|x_k−z_k| → 0; or |x_k−z_k| stays bounded, then |x_k| → ∞ and [x_k,z_k] does not meet B(0,R) for large k. ∎

Let P(𝓕) = sup{∫β dμ: β ∈ C_c^+(G), β ≤ 1, Lβ ≤ δ on 𝓕}. Then 0 ≤ P(𝓕) ≤ μ(G) < 1.

**Lemma 3 (duality).** Let 𝓕 ⊂ C×K be closed. There is a needle decomposition of μ along 𝓕 with value at most P(𝓕).

*Proof.* Write P = P(𝓕). On Y = C₀(G)×C₀(𝓕) let q(u,v) = max{sup u⁺, δ^{−1}sup v⁺}. This is a sublinear functional (subadditive and positively homogeneous), monotone in u and in v. By the definition of P and homogeneity

 (5) ∫β dμ ≤ P·q(β,Lβ) for all β ∈ C_c^+(G)

(if q(β,Lβ) = 0, then β = 0). For (u,v) ∈ Y let

 p(u,v) = inf{P·q(u+β, v+Lβ) − ∫β dμ: β ∈ C_c^+(G)}.

By subadditivity q(β,Lβ) ≤ q(u+β,v+Lβ)+q(−u,−v), and with (5) p(u,v) ≥ −P·q(−u,−v) > −∞. Since C_c^+(G) is a convex cone, L is linear and q is sublinear, p is sublinear. By the Hahn–Banach theorem there is a linear functional Λ on Y with Λ ≤ p. Taking β = 0 we get Λ(u,v) ≤ P·q(u,v). So Λ(u,v) ≤ 0 if u ≤ 0 and v ≤ 0; that is, Λ is a positive functional, and it is bounded. By the Riesz theorem there are finite positive Borel measures γ on G and m₁ on 𝓕 with Λ(u,v) = ∫u dγ+∫v dm₁. From Λ(u,v) ≤ P·q(u,v) for 0 ≤ u ≤ 1 and 0 ≤ v ≤ δ we get γ(G)+δm₁(𝓕) ≤ P. For β ∈ C_c^+(G) we have Λ(−β,−Lβ) ≤ p(−β,−Lβ) ≤ P·q(0,0)−∫β dμ = −∫β dμ, so

 (6) ∫β dμ ≤ ∫β dγ + ∫Lβ dm₁ for all β ∈ C_c^+(G).

Let m be the restriction of m₁ to {(x,z) ∈ 𝓕: x ≠ z}; in (6) we may replace m₁ by m, because Lβ(x,x) = 0. Let ν(E) = ∫|x−z|^{−1}mes([x,z]∩E)dm(x,z) for Borel sets E ⊂ G. (The integrand is a Borel function of (x,z): it is ∫₀¹1_E(x+t(z−x))dt.) This is a finite measure on G with ν(G) ≤ m(𝓕), and ∫Lβ dm = ∫β dν. So (6) says ∫β dμ ≤ ∫β d(γ+ν) for all β ∈ C_c^+(G), hence μ ≤ γ+ν on the Borel sets of G. By the Radon–Nikodym theorem μ⌞G = θ·(γ+ν) with a Borel function θ: G → [0,1]. Put ν₀ = θγ and ν_{xz} = θ·|x−z|^{−1}mes⌞([x,z]∖C). Then (2) holds, and ν₀(G)+δm(𝓕) ≤ γ(G)+δm₁(𝓕) ≤ P. ∎

## 5. From densities to sets

**Lemma 4.** Let 𝓕 ⊂ C×K, let β ∈ C_c^+(G) with β ≤ 1 and Lβ ≤ δ on 𝓕, and let ε ∈ (0,1). There is a finite union B of open cubes in ℝⁿ with B∩C = ∅, mes(B∩[x,z]) ≤ δ|x−z| for all (x,z) ∈ 𝓕, and μ(B) ≥ ∫β dμ−ε.

*Proof.* Let S be the support of β; we may assume S ≠ ∅. Let ρ = min{1, dist(S,C)} > 0, and let R ≥ 1 be such that all points at distance at most 1 from S lie in B(0,R). Let ω(r) = sup{|β(w)−β(w′)|: w,w′ ∈ K, |w−w′| ≤ r}; since β is continuous on K with compact support, ω(r) → 0 as r → 0. Let h > 0 be small, and consider the closed cubes Q of the grid hℤⁿ (side h, h√n ≤ ρ/2). Let 𝓠 be the finite set of those that meet S. They lie in B(0,R) and have distance at least ρ/2 from C. For Q ∈ 𝓠 let

 p_Q = (1−ε/2)·min{β(w): w ∈ Q∩K} ∈ [0,1), Q′ = {w ∈ Q: dist_∞(w,∂Q) > h²},

an open cube with side h−2h². Let ξ_Q, Q ∈ 𝓠, be independent random variables with P(ξ_Q = 1) = p_Q, P(ξ_Q = 0) = 1−p_Q, and let B be the union of all Q′ with ξ_Q = 1. Then B∩C = ∅. We show that B has the other two properties with probability tending to 1 as h → 0.

*The measure.* The expectation of μ(B) is Σp_Qμ(Q′) ≥ Σp_Qμ(Q)−μ(W), W = ∪_{Q∈𝓠}(Q∖Q′). On Q∩K we have p_Q ≥ (1−ε/2)(β−ω(h√n)), and β = 0 outside the cubes of 𝓠. So Σp_Qμ(Q) ≥ (1−ε/2)∫β dμ−ω(h√n) ≥ ∫β dμ−ε/2−ω(h√n). The Lebesgue measure of W is at most 2nh times that of B(0,R), so μ(W) → 0, because μ has a density. The variance of μ(B) is at most Σμ(Q)² ≤ max_Qμ(Q) → 0. By Chebyshev's inequality P(μ(B) < ∫β dμ−ε) → 0.

*The segments.* Let R₁ = 2R/δ. Let (x,z) ∈ 𝓕 with B∩[x,z] ≠ ∅. Then |x−z| ≥ ρ/2, because x ∈ C. If |x−z| ≥ R₁, then mes(B∩[x,z]) ≤ mes(B(0,R)∩[x,z]) ≤ 2R ≤ δ|x−z|, whatever the ξ_Q are. Let |x−z| < R₁. Then x and z lie in B(0,R+R₁). Let N be a finite set such that every point of this ball has distance at most h² from a point of N; we can take #N ≤ (c₁/h²)ⁿ, where c₁ depends on n, R, R₁ only. Choose x′,z′ ∈ N with |x−x′| ≤ h² and |z−z′| ≤ h². For t ∈ [0,1] the points x+t(z−x) and x′+t(z′−x′) have distance at most h². So if the first one is in Q′, then the second one is in the interior of Q. Since the interiors of the cubes are disjoint,

 (7) |x−z|^{−1}mes(B∩[x,z]) = |{t ∈ [0,1]: x+t(z−x) ∈ B}| ≤ Y(x′,z′) := Σ_Qξ_Qτ_Q, τ_Q = |{t ∈ [0,1]: x′+t(z′−x′) ∈ int Q}|.

If x′+t(z′−x′) ∈ int Q, then the point x+t(z−x) ∈ K has distance at most h²+h√n from every point of Q∩K, so p_Q ≤ (1−ε/2)·(β(x+t(z−x))+ω₁) with ω₁ = ω(h²+h√n). Hence the expectation of Y(x′,z′) is

 Σp_Qτ_Q ≤ (1−ε/2)(Lβ(x,z)+ω₁) ≤ (1−ε/2)δ+ω₁.

Moreover Στ_Q ≤ 1 and τ_Q ≤ h√n/|x′−z′| ≤ h√n/(ρ/2−2h²) ≤ 4h√n/ρ for small h. By Hoeffding's inequality

 P(Y(x′,z′) > E Y(x′,z′)+εδ/4) ≤ exp(−2(εδ/4)²/Στ_Q²) ≤ exp(−ε²δ²ρ/(32√n·h)).

There are at most (c₁/h²)^{2n} pairs (x′,z′), so with probability tending to 1 we have Y(x′,z′) ≤ (1−ε/2)δ+ω₁+εδ/4 for all pairs that occur. For small h we have ω₁ ≤ εδ/4, and then the right-hand side of (7) is at most δ. ∎

## 6. Proofs of Theorem 1 and Corollary 1

Let 𝓕 be closed, and let P₁ and P₂ be the suprema of μ(K∖A) over all closed A and over all Borel sets A with (1) on 𝓕 (C ⊂ A ⊂ K). Let W be the infimum of the values of needle decompositions along 𝓕. We show P(𝓕) ≤ P₁ ≤ P₂ ≤ W ≤ P(𝓕), and that W is attained.

*P(𝓕) ≤ P₁.* Let β be admissible in the definition of P(𝓕), ε ∈ (0,1), B as in Lemma 4. Then A = K∖B is closed, C ⊂ A, (1) holds on 𝓕, and μ(K∖A) = μ(B) ≥ ∫β dμ−ε.

*P₁ ≤ P₂* is clear. *P₂ ≤ W* is the computation at the end of §1, which holds for Borel sets A: for x ≠ z in 𝓕, ν_{xz}(K∖A) ≤ |x−z|^{−1}mes([x,z]∖A) ≤ δ.

*W ≤ P(𝓕)*, and there is a decomposition with value at most P(𝓕): Lemma 3. So all numbers are equal, and the minimum is attained.

Now (i) means P₁ ≤ 1−b, (ii) means P₂ ≤ 1−b, and (iii) means W ≤ 1−b. This proves Theorem 1.

Corollary 1 is Theorem 1 for 𝓕 = 𝓕_π together with (4), and Corollary 2 is Theorem 1 for 𝓕 = C×K. If the sharp inequality follows from (I_π) (for all Borel sets A or only for closed ones), then π is b-sufficient with b = φ(μ(C)). ∎

## 7. The extremal pairs

We treat the three cases together. Define a function r on K and numbers r₀ < r₁:
* (E₊) r(w) = min{ϱ ≥ 0: w ∈ p+ϱ(K−p)} (the gauge of K with respect to p), r₀ = s, r₁ = 1;
* (E₀) r(w′,t) = t+ψ(w′), r₀ = −a, r₁ = 0;
* (E₋) r(tv,t) = −tα(v), r₀ = −S, r₁ = −1.

Put r_δ = δr₀+(1−δ)r₁ ∈ (r₀,r₁) and A₀ = {w ∈ K: r(w) ≤ r_δ}. For a pair (x,z) let [x,z]_λ = x+λ(z−x), 0 ≤ λ ≤ 1.

**Lemma 5.** (a) r is a convex function on K, r ≤ r₁ on K, and C = {r ≤ r₀}. The sets K, C, A₀ are closed and convex. r is continuous on K, except possibly at p in the case (E₊), p ∈ ∂K; in this case p is an extreme point of K.
(b) For (x₀,z₀) ∈ 𝓝 the function r is affine on [x₀,z₀], with r(x₀) = r₀, r(z₀) = r₁, and z₀+τ(z₀−x₀) ∉ K for all small τ > 0. Every point of K∖C lies on exactly one of the segments [x₀,z₀], (x₀,z₀) ∈ 𝓝.
(c) If x ∈ C, z ∈ K, r is affine on [x,z], r(x) = r₀ and r(z) = r₁, then (x,z) ∈ 𝓝.
(d) There are a Borel probability measure σ on 𝓝, positive on every nonempty relatively open subset of 𝓝, and a continuous, strictly increasing, positive function g on [0,1] with
 (8) μ(E) = ∫_𝓝∫₀¹1_E([x₀,z₀]_λ)g(λ)dλ dσ(x₀,z₀) for all Borel sets E ⊂ G.
(e) μ is κ-concave, 0 < μ(C) < 1, and μ(A₀) = φ(μ(C)).

*Proof for (E₊).* The gauge of a convex set that contains 0 is convex, and K = {r ≤ 1}, C = p+s(K−p) = {r ≤ s}, A₀ = p+r_δ(K−p). *Points with r = 1.* If r(w) = 1, then w ∈ ∂K, because for w ∈ int K a point p+(1+η)(w−p) with η > 0 is in K, and so r(w) < 1. Conversely let e ∈ ∂K, e ≠ p; then r(e) = 1. Indeed, if r(e) < 1, then e is an interior point of a segment [p,k] ⊂ K, and a supporting hyperplane of K at e contains [p,k]; so ∂K contains a segment, a contradiction. In the same way: if p ∈ ∂K, then p is an extreme point of K, and for every e ∈ ∂K∖{p} the open segment (p,e) lies in int K (this is clear if p ∈ int K). *Continuity.* If p ∈ int K, then r is continuous. Let p ∈ ∂K, w_k → w ≠ p in K, and suppose that r(w_k) → ϱ (a subsequence). Since w_k ∈ p+r(w_k)(K−p) and K is compact, w ∈ p+ϱ(K−p), so r(w) ≤ ϱ. If r(w) < ϱ' < ϱ, then w = p+r(w)(e−p) with e ∈ ∂K∖{p}, and p+(w−p)/ϱ' is in the open segment (p,e) ⊂ int K; so p+(w_k−p)/ϱ' ∈ K for large k and r(w_k) ≤ ϱ', a contradiction. This proves (a).

(b) Every w ∈ K∖{p} has the unique representation w = p+r(w)(e−p) with e = e(w) ∈ ∂K∖{p}, and r(p+ϱ(e−p)) = ϱ for 0 ≤ ϱ ≤ 1. This gives (b); points p+ϱ(e−p) with ϱ > 1 are not in K, because their gauge is ϱ. (c) Let u = p+(x−p)/s; then r(u) = 1 and r(z) = 1, so u,z ∈ ∂K. For 0 < λ < 1 and ϱ = (1−λ)s+λ we have r([x,z]_λ) = ϱ, and p+([x,z]_λ−p)/ϱ = ((1−λ)s/ϱ)u+(λ/ϱ)z has r = 1, so it is in ∂K. If u ≠ z, then ∂K contains the segment [u,z], a contradiction. So u = z, that is, x = p+s(z−p), z ∈ ∂K and z ≠ p. (d) For Γ ⊂ K−p and 0 < ϱ ≤ 1 the substitution w = p+ϱu gives μ(p+ϱΓ) = ϱ^{1/κ}μ(p+Γ). For Borel sets E ⊂ ∂K∖{p} let σ(E) = μ({w: e(w) ∈ E}). Then μ({w: e(w) ∈ E, r(w) ≤ ϱ}) = ϱ^{1/κ}σ(E). So the image of μ under w ↦ (e(w),r(w)) is the product of σ and the measure κ^{−1}ϱ^{1/κ−1}dϱ on (0,1]. With ϱ = s+λ(1−s) this is (8), with g(λ) = κ^{−1}(1−s)(s+λ(1−s))^{1/κ−1}, which is strictly increasing because 1/κ ≥ n ≥ 2. (We identify the needle with its end point e.) If E is nonempty and relatively open in ∂K∖{p}, then {w ∈ int K∖{p}: e(w) ∈ E} is open, because e(w) = p+(w−p)/r(w) is continuous on K∖{p}, and it contains the open segments (p,e), e ∈ E, up to the point p; so it is nonempty, and σ(E) > 0. (e) If κ = 1/n, then μ is uniform on a convex body. If κ < 1/n, then the power κ/(1−nκ) > 0 of the density is a multiple of the concave function ℓ(w−p). By Borell's theorem μ is κ-concave in both cases. Moreover μ(C) = s^{1/κ} and μ(A₀) = r_δ^{1/κ} = (δs+1−δ)^{1/κ} = φ(μ(C)).

*Proof for (E₀).* (a) r is convex and continuous on D×ℝ, K = {r ≤ 0}, C = {r ≤ −a}. (b) On a vertical line r = t+const. So each w = (w′,t) ∈ K∖C lies on the needle over w′ and on no other, and the points above z₀ are not in K. (c) If r is affine on [x,z], then so is ψ on [x′,z′], hence x′ = z′ by strict convexity, and r(x) = −a, r(z) = 0 give (x,z) ∈ 𝓝. (d) With ϱ = t+ψ(w′) the density c·e^t dw′dt becomes c·e^{−ψ(w′)}dw′·e^ϱdϱ, ϱ ≤ 0. Since ∫_{−∞}^0e^ϱdϱ = 1, dσ = c·e^{−ψ}dw′ is a probability measure on D, and it is positive on nonempty relatively open subsets of the convex body D. With ϱ = −a+λa we get (8) with g(λ) = a·e^{−a(1−λ)}. (e) The density is log-concave, so κ = 0; μ(C) = e^{−a}, and r_δ = −δa gives μ(A₀) = e^{−δa} = μ(C)^δ.

*Proof for (E₋).* (a) The function H(tv,t) = tα(v) on the convex cone {(tv,t): v ∈ D, t > 0} is concave: for points (t_iv_i,t_i), weights λ_i ≥ 0, λ₁+λ₂ = 1, T = λ₁t₁+λ₂t₂ and V = (λ₁t₁v₁+λ₂t₂v₂)/T we have H(λ₁(t₁v₁,t₁)+λ₂(t₂v₂,t₂)) = Tα(V) ≥ λ₁t₁α(v₁)+λ₂t₂α(v₂). For λ₁λ₂ > 0 there is equality only if v₁ = v₂, because α is strictly concave. So r = −H is convex and continuous, and K = {H ≥ 1}, C = {H ≥ S}, A₀ = {H ≥ δS+1−δ} are convex; they are closed because D is compact and α is continuous and positive. (b) On the ray through (v,1) H is linear, and beyond z₀ (towards 0) H < 1. (c) follows from the equality case in (a): v is constant on [x,z], and H(x) = S, H(z) = 1. (d) With ϱ = tα(v) and dw = t^{n−1}dvdt (w = (tv,t)) the measure c·t^{1/κ−n}dw becomes c·α(v)^{−1/κ}dv·ϱ^{1/κ−1}dϱ, ϱ ≥ 1, and ∫₁^∞ϱ^{1/κ−1}dϱ = |κ|. So dσ = c|κ|α^{−1/κ}dv is a probability measure on D, positive on nonempty relatively open sets. On the needle ϱ = S−λ(S−1), so (8) holds with g(λ) = |κ|^{−1}(S−1)(S−λ(S−1))^{1/κ−1}, which is strictly increasing. (e) The power κ/(1−nκ) < 0 of the density is a multiple of the linear function t, which is convex; and κ/(1−nκ) > −1/n. So μ is κ-concave by Borell's theorem. Moreover μ(C) = S^{1/κ} and μ(A₀) = (δS+1−δ)^{1/κ} = φ(μ(C)). ∎

By (8) and r([x₀,z₀]_λ) = r₀+λ(r₁−r₀) the set A₀∖C corresponds to 0 < λ ≤ 1−δ. Hence

 (9) μ(A₀∖C) = ∫₀^{1−δ}g dλ, 1−φ(μ(C)) = μ(K∖A₀) = ∫_{1−δ}^1g dλ.

**Lemma 6.** A₀ is closed, C ⊂ A₀ ⊂ K, and (1) holds for A₀ and all (x,z) ∈ C×K. If x ∈ C, z ∈ K, x ≠ z and mes(A₀∩[x,z]) = (1−δ)|x−z|, then (x,z) ∈ 𝓝.

*Proof.* Let x ∈ C, z ∈ K, f(λ) = r([x,z]_λ). f is convex on [0,1], f(0) ≤ r₀, f(1) ≤ r₁, so f(λ) ≤ (1−λ)f(0)+λf(1) ≤ (1−λ)r₀+λr₁ ≤ r_δ for λ ≤ 1−δ. This is (1). If there is equality in (1), then, because {f ≤ r_δ} is an interval that contains 0, f > r_δ on (1−δ,1], so f(1−δ) = r_δ by the continuity of f in (0,1). Hence f(1−δ) = δf(0)+(1−δ)f(1), f(0) = r₀ and f(1) = r₁. A convex function that coincides at an interior point with its chord is affine. By Lemma 5(c) (x,z) ∈ 𝓝. ∎

## 8. Proof of Theorem 2

The first statements are Lemma 5(e) and Lemma 6. Let b = φ(μ(C)) = μ(A₀).

**(a), "if".** Let 𝓝 ⊂ closure(𝓕), and let A be closed with (1) on 𝓕. By Lemma 1(b), (1) holds for every (x₀,z₀) ∈ 𝓝, that is, |{λ ∈ [0,1]: [x₀,z₀]_λ ∈ A}| ≥ 1−δ. Since g is increasing, the integral of g over a set of measure at least 1−δ is at least ∫₀^{1−δ}g. So by (8) and (9) μ(A∖C) ≥ ∫₀^{1−δ}g dλ = μ(A₀∖C), and μ(A) ≥ μ(A₀) = b.

**(a), "only if".** Let (x₀,z₀) ∈ 𝓝 be not in the closure of 𝓕. We construct a closed A with (1) on 𝓕 and μ(A) < b. Let w₀ = [x₀,z₀]_{1−δ}; so r(w₀) = r_δ, w₀ ∈ A₀∖C, and d = dist(w₀,C) > 0. For 0 < ε < d let U_ε be the open ball with center w₀ and radius ε, and A^ε = A₀∖U_ε. This is a closed set with C ⊂ A^ε ⊂ K. The convex set A₀ has nonempty interior (it contains C, and μ(C) > 0) and w₀ ∈ A₀, so A₀∩U_ε has nonempty interior, and μ(A^ε) < μ(A₀) = b.

*Claim.* For small ε condition (1) holds for A^ε on 𝓕.

Suppose not. Then there are ε_k → 0 and (x_k,z_k) ∈ 𝓕 with mes(A^{ε_k}∩[x_k,z_k]) < (1−δ)|x_k−z_k|. Since (1) holds for A₀, the segment [x_k,z_k] meets U_{ε_k}, and

 (10) mes(A₀∩[x_k,z_k]) < (1−δ)|x_k−z_k|+2ε_k, equivalently mes([x_k,z_k]∖A₀) > δ|x_k−z_k|−2ε_k.

Since x_k ∈ C, |x_k−z_k| ≥ d−ε_k ≥ d/2 for large k.

*Step 1: the sequence (x_k,z_k) is bounded.* In the case (E₊) K is compact. In the case (E₀) let t(w) be the last coordinate. On K it is bounded from above, and w′ ∈ D is bounded. Suppose that t(z_k) → −∞ for a subsequence. Then r(z_k) → −∞, so z_k ∈ A₀ for large k, and [x_k,z_k] ⊂ A₀ by convexity; this contradicts (10), because δ|x_k−z_k|−2ε_k ≥ δd/2−2ε_k > 0. So t(z_k) is bounded. Suppose that t(x_k) → −∞ for a subsequence. Then r(x_k) → −∞, and r([x_k,z_k]_λ) ≤ (1−λ)r(x_k) because r(z_k) ≤ 0. So a point of [x_k,z_k] outside A₀ has 1−λ < |r_δ|/|r(x_k)|, and mes([x_k,z_k]∖A₀) ≤ |r_δ||x_k−z_k|/|r(x_k)|, which stays bounded, while δ|x_k−z_k| → ∞; this contradicts (10). In the case (E₋) let again t be the last coordinate and H = −r. On K we have t ≥ 1/max α, |w| ≤ c₂t and H(w) ≥ c₃t with positive constants. If t(z_k) → ∞ for a subsequence, then H(z_k) → ∞, z_k ∈ A₀, and [x_k,z_k] ⊂ A₀, a contradiction as before. If t(z_k) is bounded and t(x_k) → ∞, then H([x_k,z_k]_λ) ≥ (1−λ)H(x_k), so mes([x_k,z_k]∖A₀) ≤ |r_δ||x_k−z_k|/H(x_k) stays bounded, while δ|x_k−z_k| → ∞, a contradiction.

*Step 2: the limit.* After passing to a subsequence x_k → x ∈ C and z_k → z ∈ K. Then w₀ ∈ [x,z] and |x−z| ≥ d. For every λ ∈ (0,1) the function r is continuous at [x,z]_λ: in the case (E₊), p ∈ ∂K, the point p is an extreme point of K, so p ≠ [x,z]_λ. Hence r([x_k,z_k]_λ) → r([x,z]_λ) for 0 < λ < 1, and by Fatou's lemma

 liminf_k|{λ: r([x_k,z_k]_λ) ≤ r_δ}| ≥ |{λ: r([x,z]_λ) < r_δ}| = |{λ: r([x,z]_λ) ≤ r_δ}|.

The last equality holds because the convex function f(λ) = r([x,z]_λ) has f(0) ≤ r₀ < r_δ and so takes the value r_δ at most once. With (10) we get mes(A₀∩[x,z]) ≤ (1−δ)|x−z|. By Lemma 6 there is equality and (x,z) ∈ 𝓝. Since w₀ ∈ [x,z]∩[x₀,z₀] and w₀ ∈ K∖C, Lemma 5(b) gives (x,z) = (x₀,z₀). So (x₀,z₀) is a limit of points of 𝓕, a contradiction. This proves the claim and (a).

**(b).** *"If".* Let 𝓝 ⊂ supp π. Then 𝓝 ⊂ 𝓕_π, so 𝓕_π is sufficient by (a), and π is sufficient by (4).

*"Only if".* Let (x₀,z₀) ∈ 𝓝∖supp π. There is an open neighbourhood V of (x₀,z₀) with π(V) = 0. Let 𝓕 be the set of all (x,z) with z ∈ [x,y] for some (x,y) ∈ (C×K)∖V. We show that (x₀,z₀) is not in the closure of 𝓕. Suppose that (x_k,z_k) → (x₀,z₀) with z_k ∈ [x_k,y_k], (x_k,y_k) ∈ (C×K)∖V. For large k we have x_k ≠ z_k and y_k = z_k+τ_k(z_k−x_k) with τ_k ≥ 0. If τ_k → 0 for a subsequence, then (x_k,y_k) → (x₀,z₀), so (x_k,y_k) ∈ V for some k, a contradiction. Otherwise there is τ₀ > 0 with τ_k ≥ τ₀ for all large k. Then for every τ ∈ (0,τ₀] the points z_k+τ(z_k−x_k) ∈ [z_k,y_k] are in K, and so is their limit z₀+τ(z₀−x₀); this contradicts Lemma 5(b). So (x₀,z₀) is not in the closure of 𝓕, and by (a) 𝓕 is not sufficient: there is a closed A ⊃ C with (1) on 𝓕 and μ(A) < b. Since π((C×K)∖V) = 1, (I_π) holds for A. So π is not sufficient.

**(c).** *Existence.* By (8) the measures m = g(1−δ)σ on 𝓝, ν₀ = the image of (g(λ)−g(1−δ))⁺dλ dσ under ((x₀,z₀),λ) ↦ [x₀,z₀]_λ, and the function θ([x₀,z₀]_λ) = min{1, g(λ)/g(1−δ)} form a needle decomposition: on the needle (x₀,z₀) the density of ν₀+∫ν_{xz}dm with respect to dλ dσ is (g(λ)−g(1−δ))⁺+g(1−δ)min{1,g(λ)/g(1−δ)} = g(λ). Its value is ∫_{1−δ}^1(g(λ)−g(1−δ))dλ+δg(1−δ) = ∫_{1−δ}^1g dλ = 1−φ(μ(C)).

*Uniqueness.* Let (ν₀,m,θ) be a needle decomposition along C×K with value at most 1−φ(μ(C)) = μ(K∖A₀). By Lemma 6

 μ(K∖A₀) = ν₀(K∖A₀)+∫ν_{xz}(K∖A₀)dm ≤ ν₀(G)+∫|x−z|^{−1}mes([x,z]∖A₀)dm ≤ ν₀(G)+δm(C×K) ≤ μ(K∖A₀).

So there is equality everywhere: ν₀(A₀∖C) = 0; for m-almost every (x,z) we have θ = 1 almost everywhere on [x,z]∖A₀; and mes([x,z]∖A₀) = δ|x−z|, so (x,z) ∈ 𝓝 by Lemma 6. Hence m is carried by 𝓝, and (2) and (8) say: for Borel sets M ⊂ 𝓝 and J ⊂ (0,1]

 σ(M)∫_Jg dλ = ν₀({[x₀,z₀]_λ: (x₀,z₀) ∈ M, λ ∈ J}) + ∫_M∫_Jθ([x₀,z₀]_λ)dλ dm.

For J ⊂ (0,1−δ] the first term on the right vanishes and θ ≤ 1, so σ(M)∫_Jg ≤ |J|m(M); with J = (1−δ−η,1−δ], η → 0, we get g(1−δ)σ(M) ≤ m(M). For J ⊂ (1−δ,1] we have θ = 1 and ν₀ ≥ 0, so σ(M)∫_Jg ≥ |J|m(M); with J = (1−δ,1−δ+η], η → 0, we get g(1−δ)σ(M) ≥ m(M). So m = g(1−δ)σ. For J ⊂ (1−δ,1] the first term on the right is then σ(M)∫_J(g−g(1−δ))dλ, so ν₀ is determined, too. Since σ is positive on nonempty relatively open subsets of 𝓝, supp m ⊃ 𝓝. ∎

## 9. Proofs of Corollaries 3 and 4

*Corollary 3.* The plan of T is the image π of μ_C under x ↦ (x,T(x)). By Theorem 2(b) (x₀,z₀) ∈ supp π, so π({|x−x₀| < ε, |y−z₀| < ε}) > 0; this is the first claim. If T is continuous at x₀, then the points x of these sets give T(x₀) = z₀ as ε → 0. ∎

*Corollary 4.* If κ > 0, take (E₊) with s = u^κ, for example with a ball K, with p the center if κ = 1/n, and p a boundary point and ℓ the inner normal at p if κ < 1/n. If κ = 0, take (E₀) with a = −log u, for example with D a ball and ψ(w′) = |w′|². If κ < 0, take (E₋) with S = u^κ, for example with D a ball of radius 1 and α(v) = 2−|v|². Then μ(C) = u by Lemma 5(e). The rest is Theorem 2(b),(c). ∎

## 10. Remarks

1. *The problem of the paper.* `paper/dilation-transport`, Problem 12.1, asks for a proof by transference plans that does not decompose μ into needles, and in part (a) which segments suffice. Theorem 1: a family of segments suffices if and only if it contains, up to closure, a needle decomposition with the right value. Theorem 2: in the extremal cases a family suffices if and only if it contains all needles, up to closure. In dimension one every segment is a piece of the line, and Theorem 1 is the description of all proofs by one plan there; Theorem 1.2 of the paper gives such a plan for every (μ,C).

2. *Monge's map.* For κ-concave μ, Theorem 1.7 of the paper and Theorem 1 give a needle decomposition along the transport rays. In the extremal cases Monge's map from μ_C to μ moves the points along the needles (in (E₊) T(x) = p+(x−p)/s, in (E₀) T(w′,t) = (w′,t+a), in (E₋) T(w) = w/S), in agreement with Corollary 3.

3. *Whole segments.* The information that is used in Bobkov's argument, the density of A on the whole segments [x,T(x)] only, is the information (1) on the family supp π, which is contained in 𝓕_π. So Theorem 1 with 𝓕 = supp π applies to it, too: if it gives the sharp bound, then supp π itself contains the needles.

4. *Theorem 1 without convexity.* Theorem 1 uses only that μ has a density. It is a statement about the method: a lower bound for μ(A) that follows from densities on segments with an end point in C follows from integration over needles.

5. *What is standard.* Lemma 3 is linear programming duality (Hahn–Banach), and Lemma 4 is a standard random construction. The needles in the extremal cases are those of the localization method (Lovász–Simonovits, Klartag). New, as far as we know, are the statements of Theorems 1 and 2 for the dilation inequality.
