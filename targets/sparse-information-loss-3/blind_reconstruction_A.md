Curated by Paata Ivanisvili

# N028, part 3: blind reconstruction A (level 1)

Statements file: `blind_statements_A.md` (md5 816e5abcf51b808fb5d32ab8c7c9aa4d), read 06:32 PT, 22 December 2026. Also read: `targets/sparse-information-loss-2/blind_statements_A.md` (statements only). The hints and all other files of both folders were not opened. All times are Pacific time.

## Verdicts

| Statement | Verdict | Where | Method |
|---|---|---|---|
| 1(a), every family, also one-sided kernels | **VALID** | Section 2 | good cubes, mixed bound, two cubes with the ℓ²-valued extension |
| 1(b) | **VALID** | Section 3 | (J) gives Carleson constants ≤ CN and [w] ≤ CN^{p(n+1)}; θ' depends only on n and p |
| 2 (common zeros, examples) | **VALID** | Section 6 | explicit weights with N ≤ CL, [w] ≈ L^{p+1}, ‖A_S‖ ≥ cL² |
| 3 (common zeros, upper bound) | **VALID** | Sections 4, 5 | cubes with large ⟨w⟩⟨σ⟩^{p−1}: local lower bound by compactness; no logarithm after summation over levels |
| 4(a), 4(b) | **VALID** | Section 5 | from 1–3, F1, F3; direct computation |
| 5(a), both inequalities | **VALID** | Section 5 | Proposition 10 |
| 5(b) | **PARTLY RECONSTRUCTED**: proved if (J) holds, if Z = ∅, and under the condition (J′) of Section 8 (for example every Riesz transform; cos 2φ). Not reconstructed for the remaining, exceptional families | Section 8 | missing: some z with ±z ∈ Z, m_j(z^⊥) = m_j(−z^⊥), m_j'(±z^⊥) = 0 for all j |
| 5(c) | **VALID** whenever 5(b) is proved here; for the exceptional families only "≥ 2" is proved | Section 8 | F1–F3, Statement 2, 5(a), 5(b) |
| 6(a), 6(b) | **VALID** | Section 7 | weights with s−1 levels; bump functions at the vertices of a simplex |

No correction of the statements is needed. I found neither a proof nor a counterexample for 5(b) in the missing case.

**Used without proof** (apart from the results that the statements file allows: Janson–Uchiyama, the A_p theorem for sparse operators, the testing theorems for positive dyadic operators and maximal operators, F1–F3): Marcinkiewicz–Zygmund (a bounded linear operator on L^p(w) has a bounded ℓ²-valued extension); Cascante–Ortega–Verbitsky (∫(Σλ_R1_R)^pw ≤ CΣλ_Rw(R)(w(R)^{−1}Σ_{R'⊂R}λ_{R'}w(R'))^{p−1}); Kolmogorov's inequality; weak type (1,1) of T_j for measures; Carleson families of dyadic cubes are sparse, and a Λ-Carleson family is the union of C_Λ families that are 2-Carleson; random dyadic lattices; reverse Hölder inequality for A_p weights. No lemma of part 2 was used.

## 0. Conventions

N = N_p(w). a_R = ⟨w⟩_R⟨σ⟩_R^{p−1} = w(R)σ(R)^{p−1}/|R|^p, so a_R ≤ [w]_{A_p} and, by Hölder, a_R ≥ 1. A = ‖A_S‖_{L^p(w)}. Families S may be assumed finite. λR is the cube with the centre of R and side λl(R). C, c depend only on n, p, T, Λ. As w ∈ A_p, all quantities below are finite.

**Duality.** T_j^t has the kernel K_j(−x). For the pairing ∫fg the spaces L^p(w) and L^{p'}(σ) are dual, so N_{p'}(σ; T^t) = N_p(w; T), and A_S has the same norm on L^{p'}(σ). The family T^t has the zero set −Z and satisfies (J) iff T does. [σ]_{A_{p'}} = [w]_{A_p}^{1/(p−1)}, and θ_p, μ_p for p ≤ 2 are θ_{p'}/(p−1), μ_{p'}/(p−1). So **upper bounds of Statements 1 and 3 need a proof only for p ≥ 2**, and an example for p' and T^t gives one for p and T. We often use

(0.1) ∫_E|G| ≤ (∫_E|G|^{p'}σ)^{1/p'}w(E)^{1/p}, ‖w1_E‖_{L^{p'}(σ)}^{p'} = w(E), ‖σ1_E‖_{L^p(w)}^p = σ(E).

**Two cubes.** Call v ∈ ℤⁿ *admissible* if for some j, K_j(v) ≠ 0 and |K_j(v+z)−K_j(v)| ≤ ½|K_j(v)| for all z ∈ [−1,1]ⁿ. Since K_j is homogeneous of degree −n and smooth, every rational vector in C(T) has an admissible multiple, and then all larger integer multiples are admissible. If v is admissible, R a cube, R⁺ = R+l(R)v and f ≥ 0 lives on R, then |T_jf| ≥ c⟨f⟩_R on R⁺. With f = σ1_R and f = 1_R:

(0.2) ⟨w⟩_{R⁺}⟨σ⟩_R^{p−1} ≤ CN^p, w(R⁺) ≤ CN^pw(R).

Letting R shrink to a Lebesgue point in (0.2) gives 1 = wσ^{p−1} ≤ CN^p, so **N ≥ c**.

## 1. Good cubes and the mixed bound

**Lemma 1 (good cubes).** Fix r ≥ r_0(n). Let sup′ be the supremum of ‖A_{S'}‖_{L^p(w)} over all lattices 𝓓 and all CΛ-Carleson S' ⊂ 𝓓 that consist of *good* cubes: for R ∈ S' and all Q ∈ 𝓓 with Q ⊃ R, l(Q) ≥ 2^rl(R), dist(R,∂Q) ≥ (l(R)l(Q))^{1/2}. Then ‖A_S‖ ≤ C sup′. In the same way ‖M‖ ≤ C sup_𝓓‖M^{𝓓,good}‖, where M^{𝓓,good}f(x) is the supremum of ⟨|f|⟩_R over the good R ∈ 𝓓 with x ∈ R.
*Proof.* Take the usual random dyadic lattices 𝓓^ω (independent shifts at all scales; for finite S only finitely many scales matter). For R ∈ S let R̃ ∈ 𝓓^ω be the cube of side 4l(R) that contains the centre of R. With probability ≥ c, R ⊂ R̃. This event and the position of R̃ depend on the shifts at scales ≤ 4l(R); whether R̃ is good depends on the shifts at larger scales. These are independent, and P(R̃ bad) ≤ Σ_{i≥r}C2^{−i/2} ≤ ½. So with probability ≥ c, R ⊂ R̃ and R̃ is good, and then ⟨f⟩_R1_R ≤ 4ⁿ⟨f⟩_{R̃}1_{R̃} for f ≥ 0. Taking expectations, A_Sf ≤ C E_ωA_{S_ω}f with S_ω = {R̃ : R ∈ S, R ⊂ R̃, R̃ good}, which is CΛ-Carleson because each R̃ comes from at most 4ⁿ cubes R. For M choose for x a cube R ∋ x with ⟨|f|⟩_R ≥ ½Mf(x) and argue in the same way. ∎

From now on S ⊂ 𝓓 consists of good cubes; r = r(T) is fixed later. Put

X(S) = sup_{Q∈𝓓}w(Q)^{−1}Σ_{R∈S,R⊂Q}w(R), Y(S) = sup_{Q∈𝓓}σ(Q)^{−1}Σ_{R∈S,R⊂Q}σ(R).

**Proposition 2 (mixed bound).** If a_R ≤ a for all R ∈ S, then ‖A_S‖_{L^p(w)} ≤ Ca^{1/p}(X(S)^{1/p'}+Y(S)^{1/p}).
*Proof.* By the testing theorem for positive dyadic operators it suffices to bound 𝔗^p = sup_Qσ(Q)^{−1}∫(Σ_{R⊂Q}⟨σ⟩_R1_R)^pw by CaY(S); the dual constant is the same statement for (σ, p'), where the level is a^{p'−1}, which gives (a^{p'−1}X)^{1/p'} = a^{1/p}X^{1/p'}. It is known (Cascante, Ortega, Verbitsky) that for λ_R ≥ 0
 ∫(Σλ_R1_R)^pw ≤ CΣ_Rλ_Rw(R)·(w(R)^{−1}Σ_{R'⊂R}λ_{R'}w(R'))^{p−1}.
Let λ_R = ⟨σ⟩_R and choose u with 1/p < u ≤ min(1,1/(p−1)). Then ⟨σ⟩_{R'}⟨w⟩_{R'} ≤ a^u⟨w⟩_{R'}^{1−u}⟨σ⟩_{R'}^{1−(p−1)u} with nonnegative exponents of sum 2−pu < 1. S is Carleson with respect to Lebesgue measure, so by Kolmogorov's inequality Σ_{R'⊂R}⟨w⟩_{R'}^{1−u}⟨σ⟩_{R'}^{1−(p−1)u}|R'| ≤ C⟨w⟩_R^{1−u}⟨σ⟩_R^{1−(p−1)u}|R|. Hence the summand is at most
 C⟨σ⟩_R⟨w⟩_R|R|·(a^u⟨w⟩_R^{−u}⟨σ⟩_R^{1−(p−1)u})^{p−1} = Ca^{u(p−1)}⟨w⟩_R^{1−u(p−1)}⟨σ⟩_R^{p−(p−1)²u}|R| ≤ Ca⟨σ⟩_R|R|,
where we used ⟨w⟩_R ≤ a⟨σ⟩_R^{−(p−1)} once more. The sum over R ⊂ Q is ≤ CaΣσ(R) ≤ CaY(S)σ(Q). ∎

**Deep cubes.** Let K ≥ 1. For a cube P (of any position) let 𝒮_K(P) be the set of all Λ-Carleson families of cubes R ⊂ P with l(R) ≤ l(P)/K, of one lattice.

**Lemma 3.** For every K there is r(K) such that for r ≥ r(K) the following holds. If Σ_{R∈S'}w(R) ≤ X_0w(2P) for all P and all subfamilies S' of S with S' ∈ 𝒮_K(P), then X(S) ≤ C(r+1+X_0). The same holds for σ, Y, and for sums with nonnegative coefficients β_R ≤ β: if Σ_{S'}β_Rw(R) ≤ X_0w(2P), then Σ_{R∈S,R⊂Q}β_Rw(R) ≤ C((r+1)β+X_0)w(Q).
*Proof.* Let Q ∈ 𝓓. The cubes R ⊂ Q with l(R) ≥ 2^{−r}l(Q) contribute at most (r+1)w(Q). For the others dist(R,∂Q) ≥ 2^{r/2}l(R). Let P run through the maximal cubes of 𝓓 in Q with 2P ⊂ Q. They are disjoint, cover the interior of Q up to a null set, l(P) ≥ c dist(P,∂Q), and Σ1_{2P} ≤ C1_Q. If R meets P, then l(P) ≥ c2^{r/2}l(R) ≥ Kl(R), so R ⊂ P. Sum X_0w(2P) over P. ∎

## 2. Carleson constants for every family; Statement 1(a)

**Lemma 4.** For every family T there is K such that for all S' ∈ 𝒮_K(P): Σ_{S'}σ(R) ≤ CN²σ(2P) and Σ_{S'}w(R) ≤ CN²w(2P).
*Proof.* By duality we prove the first inequality, for all p. Fix an admissible v (there is one for every T) and K ≥ 4|v|. R⁺ = R+l(R)v is a cube of the same lattice in 2P. The family {R⁺} is C_vΛ-Carleson, so there are disjoint E(R) ⊂ R⁺ with |E(R)| ≥ c|R|. Let b = Σ_{S'}1_R, Σ = ∫bσ = Σσ(R), F = Σ⟨σ⟩_R1_{E(R)}. Then, as σ^{1/p'}w^{1/p} = 1,
 Σ = Σ_R⟨σ⟩_R|R| ≤ C∫F ≤ C(∫F^pw)^{1/p}σ(2P)^{1/p'}.
*p ≥ 2.* By (0.2), ∫F^pw ≤ Σ⟨σ⟩_R^pw(R⁺) ≤ CN^pΣ⟨σ⟩_R|R| = CN^pΣ. So Σ ≤ CN^{p'}σ(2P), and p' ≤ 2, N ≥ c.
*p ≤ 2.* By the theorem of Marcinkiewicz and Zygmund, ‖(Σ|T_jf_R|²)^{1/2}‖_{L^p(w)} ≤ C_pN‖(Σ|f_R|²)^{1/2}‖_{L^p(w)}. Take f_R = σ1_R. As |T_jf_R| ≥ c⟨σ⟩_R on R⁺ and the E(R) are disjoint, ∫F^pw ≤ CN^p∫b^{p/2}σ^pw = CN^p∫b^{p/2}σ ≤ CN^pΣ^{p/2}σ(2P)^{1−p/2}. So Σ ≤ CNΣ^{1/2}σ(2P)^{1/2}. ∎

**Statement 1(a).** Let p ≥ 2. If [w]_{A_p} ≤ N², then A ≤ C[w]_{A_p} ≤ C[w]_{A_p}^{1/2}N by the A_p theorem for sparse operators. Let [w]_{A_p} ≥ N². By Lemmas 1, 3, 4 and Proposition 2 with a = [w]_{A_p}, A ≤ C[w]^{1/p}(N^{2/p'}+Y^{1/p}), and Y ≤ CN^{p'} by the proof of Lemma 4. Now [w]^{1/p}N^{2/p'} = [w]^{1/2}N·(N²/[w])^{1/2−1/p} ≤ [w]^{1/2}N, and [w]^{1/p}N^{p'/p} ≤ C[w]^{1/2}N because p'/p = 1/(p−1) ≤ 1, [w] ≥ 1 and N ≥ c. ∎ No condition on T was used; one-sided kernels are included.

## 3. Condition (J); Statement 1(b)

**Lemma 5.** If (J) holds, there is K with Σ_{S'}σ(R) ≤ CNσ(2P), Σ_{S'}w(R) ≤ CNw(2P) for all S' ∈ 𝒮_K(P).
*Proof.* We prove the second inequality. Let φ_R ∈ C_c^∞(2R), 0 ≤ φ_R ≤ 1, φ_R = 1 on R, |∇φ_R| ≤ C/l(R), and b = Σ_{S'}φ_R. Then ‖b‖_{BMO} ≤ CΛ, and b lives in (5/4)P if K ≥ 8. Let χ ∈ C_c^∞((7/4)P), χ = 1 on (3/2)P, |∇χ| ≤ C/l(P), and g = w1_{2P}. Let h = χw−c_0χ with c_0 = ∫χw/∫χ, so ∫h = 0; h ∈ L^{1+ε} has compact support, so h ∈ H¹. As ∫b ≤ C|P| and c_0 ≤ Cw(2P)/|P|,
 Σw(R) ≤ ∫bw = ∫bχw ≤ Cw(2P)+|∫bh| ≤ Cw(2P)+C‖h‖_{H¹} ≤ Cw(2P)+CΣ_j‖T_j^th‖_1,
by (J) for T^t and the theorem of Janson and Uchiyama. Outside 4P, |T_j^th(x)| ≤ Cl(P)‖h‖_1|x−c_P|^{−n−1}. On 4P, T_j^t(χw) = χT_j^tg+O(∫l(P)^{−1}|x−y|^{1−n}g(y)dy), and the L¹(4P) norm of the last term is ≤ Cw(2P); also ‖c_0T_j^tχ‖_{L¹(4P)} ≤ Cw(2P). Finally ∫_{2P}|T_j^tg| ≤ N‖g‖_{L^{p'}(σ)}w(2P)^{1/p} = Nw(2P) by (0.1). ∎

So under (J), for p ≥ 2, by Proposition 2 and Lemmas 1, 3:

(3.1) if a_R ≤ a for all R ∈ S (good cubes), then ‖A_S‖ ≤ Ca^{1/p}N^{1/p'}.

**Lemma 6.** If (J) holds, then [w]_{A_p} ≤ CN^{p(n+1)}. If C(T) ∩ −C(T) ≠ ∅, in particular if |Z| = 0, then [w]_{A_p} ≤ CN^{2p}.
*Proof.* m_j(ξ)−m_j(−ξ) = −πi∫_{S^{n−1}}Ω_j(u)sgn(u·ξ)du. If C(T) were contained in a half-space {v·ξ ≥ 0}, the right side would be −πi∫Ω_j = 0 for all j, against (J). So the convex cone generated by C(T) is ℝⁿ. Let v_0 ∈ C(T) be rational. By Carathéodory's theorem for cones −v_0 = v_1+…+v_s with s ≤ n, v_i ∈ C(T), and since C(T) is open the v_i can be chosen rational; after multiplication by an integer v_0,…,v_s are admissible. Going from R_0 = R+l(R)v_0 to R in the s steps l(R)v_i, (0.2) gives w(R) ≤ (CN^p)^sw(R_0) and ⟨w⟩_{R_0}⟨σ⟩_R^{p−1} ≤ CN^p, so a_R ≤ (CN^p)^{s+1}. If v and −v are admissible, then ⟨w⟩_{R⁺}⟨σ⟩_R^{p−1} ≤ CN^p, ⟨w⟩_R⟨σ⟩_{R⁺}^{p−1} ≤ CN^p, and a_{R⁺} ≥ 1; multiply. ∎

**Statement 1(b).** Let p ≥ 2. By (3.1), A ≤ C[w]^{1/p}N^{1/p'}. For p > 2 this is ≤ C[w]^{1/p}N, and 1/p < 1/2. For p = 2, N^{1/2} = N·N^{−1/2} ≤ CN[w]^{−1/(4(n+1))} by Lemma 6, so θ' = 1/2−1/(4(n+1)) works. For p < 2 use duality: θ'_p = θ'_{p'}/(p−1) < θ_p. ∎

## 4. Heavy cubes

In this section (J) holds and |Z| = 0. Z̄ = {ru : r ≥ 0, u ∈ Z} is a closed cone of Lebesgue measure 0. Let κ = ⌈n·max(p,p')⌉.

**Lemma 7 (rigidity).** Let ν ≥ 0 be a finite measure with compact support and B a bounded open set. Suppose that for every j the function T_j^tν, which exists almost everywhere, is integrable on compact subsets of B. Then ν is absolutely continuous on B.
*Proof.* Let ζ ∈ C_c^∞(B), 0 ≤ ζ ≤ 1, μ = ζν. Almost everywhere T_j^tμ = ζT_j^tν+∫K_j(y−x)(ζ(y)−ζ(x))dν(y), and the last kernel is O(|x−y|^{1−n}). So g_j := T_j^tμ ∈ L¹_loc(ℝⁿ). Let T_{j,ε}^t have the smoothly truncated kernel (K_j(1−ϕ(·/ε)))(y−x), ϕ = 1 on B(0,1), supp ϕ ⊂ B(0,2), let μ_ε = μ*φ_ε with a radial bump φ ∈ C_c^∞(B(0,1)), and P_ε(x) = ∫ε(ε+|x−y|)^{−n−1}dμ(y), so ‖P_ε‖_1 ≤ C‖μ‖. Then |T_j^tμ_ε−T_{j,ε}^tμ| ≤ CP_ε, and |T_{j,ε}^tμ(x)−T_{j,ε}^tμ(y)| ≤ CP_ε(x) if |x−y| ≤ ε. For such y the difference T_j^tμ(y)−T_{j,ε}^tμ(y) depends only on μ|_{B(x,4ε)} and is given by an operator of weak type (1,1), uniformly in ε. Hence there is y ∈ B(x,ε) for which this difference is ≤ Cε^{−n}μ(B(x,4ε)) ≤ CP_ε(x) and |g_j(y)| ≤ 4⟨|g_j|⟩_{B(x,ε)}. So |T_j^tμ_ε(x)| ≤ CP_ε(x)+4⟨|g_j|⟩_{B(x,ε)}, and the norms of T_j^tμ_ε in L¹(B_1) are bounded for ε ≤ 1 and every ball B_1. With a fixed bump ψ, ∫ψ = 1, the functions h_ε = μ_ε−‖μ‖ψ have mean 0 and a common compact support; so |T_j^th_ε(x)| ≤ C|x|^{−n−1} for large x, and ‖h_ε‖_1+Σ_j‖T_j^th_ε‖_1 ≤ C. By (J), ‖h_ε‖_{H¹} ≤ C. Hence the maximal functions sup_tφ_t*μ_ε are bounded in L¹(B_1), and by Fatou's lemma sup_{0<r≤1}r^{−n}μ(B(x,r)) is integrable on B_1. If the singular part μ_s were not 0, then for large t the Vitali covering lemma would give |{x : sup_{r≤1}r^{−n}μ(B(x,r)) > ct}| ≥ c‖μ_s‖/t (at μ_s-almost every x the density is infinite; take the largest radius with density ≥ t). This is not integrable in t, a contradiction. ∎

For a cube R, y_0 ∈ R and δ > 0 let G_δ(R,y_0) be the set of all x ∈ 4R with |x−y_0| ≥ δl(R) such that (x−y_0)/|x−y_0| has distance ≥ δ from Z.

**Lemma 8 (local lower bound).** For every C_1 there are δ, η, c > 0 such that the following holds. Let λ = g dx with 0 ≤ g ∈ L^{1+ε} of compact support, let R be a cube, y_0 ∈ R, and
(i) 0 < λ(2^iR) ≤ C_12^{(n+κ)i}λ(R) for all i ≥ 0; (ii) λ(G_δ(R,y_0)) ≤ ηλ(R).
If |V| ≤ η|R|, then Σ_j∫_{G_δ(R,y_0)∖V}|T_j^tg|dx ≥ cλ(R).
*Proof.* Otherwise, after scaling, there are measures λ_i with l(R) = 1, R = R_0 = [0,1]ⁿ, λ_i(R_0) = 1, points y_i and sets V_i that violate the claim with δ = η = c = 1/i. Let χ be a cut-off function, χ = 1 on 6R_0, supp χ ⊂ 8R_0. For x ∈ 4R_0 expand the kernel in ∫K_j(y−x)(1−χ(y))dλ_i(y) at the centre of R_0 up to the order κ. By (i), Σ_i'2^{−i'(n+κ+1)}2^{(n+κ)i'} < ∞, so this function is P_{j,i}+E_{j,i} with a polynomial P_{j,i} of degree ≤ κ, whose coefficients need not be bounded, and functions E_{j,i} that are bounded in C¹(4R_0). Pass to a subsequence: χλ_i → ν weakly, y_i → y_0, E_{j,i} → E_j uniformly. If x is in the interior of 4R_0 and x ∉ y_0+Z̄, a small ball around x lies in G_{1/i}(R_0,y_i) for large i, so ν has no mass there. Hence ν restricted to the interior of 4R_0 lives on the null set y_0+Z̄, and ν(R_0) ≥ 1. Let B be a closed ball in the interior of 4R_0 that does not meet y_0+Z̄, and B' ⊃ B a slightly larger one. As λ_i(B') → 0, T_j^t(λ_i|_{B'}) → 0 in measure by the weak type (1,1) inequality, and T_j^t(χλ_i|_{(B')^c}) → T_j^tν on B. So T_j^t(χλ_i) → T_j^tν in measure on B, while T_j^tλ_i → 0 in measure on B, because B ⊂ G_{1/i}(R_0,y_i) for large i and |V_i| → 0. Therefore the polynomials P_{j,i} converge in measure on B, hence with all coefficients, to a polynomial P_j that does not depend on B, and T_j^tν = −P_j−E_j almost everywhere on 4R_0. By Lemma 7, ν is absolutely continuous in the interior of 4R_0. This contradicts ν(R_0) ≥ 1. ∎

**Lemma 9 (little mass in good directions).** For δ > 0 there is C_δ such that for every cube R there is y_0 ∈ R with w(G_δ(R,y_0)) ≤ C_δ(N^p/a_R)w(R).
*Proof.* Divide R into Mⁿ equal cubes; one of them, R_*, has σ(R_*) ≥ M^{−n}σ(R). Let y_0 be its centre. For x ∈ G_δ(R,y_0) let Q_x be the cube with centre x and side l(R)/M. There is j with |K_j(x−y_0)| ≥ c_δl(R)^{−n}, and for M ≥ M(δ), K_j(x'−y) differs from K_j(x−y_0) by at most half of this for x' ∈ Q_x, y ∈ R_*. So |T_j(σ1_{R_*})| ≥ c_δσ(R_*)/|R| on Q_x, and (σ(R_*)/|R|)^pw(Q_x) ≤ C_δN^pσ(R_*). Hence w(Q_x) ≤ C_δN^p|R|^pσ(R)^{1−p} = C_δN^pw(R)/a_R. Cover G_δ(R,y_0) by C(M) such cubes. ∎

**Proposition 10.** There are K, a_0, C with the following property. Let S' ∈ 𝒮_K(P) and a_R ≥ a_0N^p for all R ∈ S'. Then
 (4.1) Σ_{S'}a_R^{p'−1}w(R) ≤ CN^{2p'}w(2P), (4.2) Σ_{S'}a_Rσ(R) ≤ CN^{2p}σ(2P).
*Proof.* (4.2) is (4.1) for (σ, p', T^t): the level of R for σ is ⟨σ⟩_R⟨w⟩_R^{p'−1} = a_R^{p'−1}. So we prove (4.1). Let β_R = a_R^{p'−1}, β_R ≤ CN^{2p'} by Lemma 6. It suffices to consider 2-Carleson families, since a Λ-Carleson family is the union of C_Λ such families (Lerner and Nazarov). Let 𝒵 be the supremum of w(2P)^{−1}Σ_{S'}β_Rw(R) over all P and all such 2-Carleson S' of all lattices; it is finite by Lemma 5. Let g = w1_{2P}, λ = g dx.

*Bad cubes.* Let R ∈ S' be such that λ(2^iR) > C_12^{(n+κ)i}w(R) for some i ≥ 1. There is a cube R̃ ⊃ 2^iR of one of 3ⁿ fixed lattices with l(R̃) ≤ 6·2^il(R). Then w(R) ≤ C_1^{−1}2^{−(n+κ)i}w(R̃∩2P), and a_{R̃} = w(R̃)σ(R̃)^{p−1}|R̃|^{−p} ≥ c C_12^{(n+κ−np)i}a_R ≥ a_R if C_1 is large. For a given cube there are at most C2^{ni} cubes R with R̃ equal to this cube and the same i. If l(R̃) is not small compared with l(P), then 2^il(R) ≥ cl(P), and the sum of β_Rw(R) over all such R is at most CN^{2p'}Σ_iC_1^{−1}2^{−(n+κ)i}2^{ni}w(2P) ≤ CN^{2p'}w(2P). The other R̃ with a given i are heavy cubes in (9/8)P; they form a C2^{ni}-Carleson family, because each contains some R ∈ S' with |R| ≥ c2^{−ni}|R̃|, so they are the union of C2^{ni} families that are 2-Carleson. Cover (9/8)P by cubes P' of side l(P)/16 with bounded overlap of the 2P' ⊂ 2P, such that every small cube in (9/8)P lies in one P'. We get
 Σ_{bad}β_Rw(R) ≤ CN^{2p'}w(2P)+Σ_iC2^{ni}C_1^{−1}2^{−(n+κ)i}·C2^{ni}𝒵w(2P) ≤ CN^{2p'}w(2P)+(C/C_1)𝒵w(2P),
since κ ≥ np > n and κ−n ≥ n(p−1) > 0; if C_1 is large, the last term is at most ½𝒵w(2P).

*Good cubes.* Fix C_1, and let δ, η, c be as in Lemma 8. For the good cubes (i) holds for λ (all 2^iR, since λ lives on 2P). By Lemma 9, (ii) holds with y_0 = y_0(R) if a_0 = C_δ/η. Distribute the cubes of S' into m = m(η) classes such that in each class, for every R, the cubes R' ≠ R of the class with R' ⊂ 10R, l(R') ≤ l(R) have total measure ≤ 8^{−n}η|R|: go through the cubes in the order of increasing side; the sum of |R'| over all R' ∈ S' with R' ⊂ 10R, l(R') ≤ l(R) is ≤ C_n|R|, so if m ≥ 8ⁿC_n/η there is a class where the cubes already placed have measure ≤ 8^{−n}η|R|; put R there. (Two cubes of the same size in 10R cannot be in one class.) For R in a class let V_R be the union of all 8R', R' ≠ R in the class, l(R') ≤ l(R), 8R'∩4R ≠ ∅; then R' ⊂ 10R and |V_R| ≤ η|R|. The sets E_R = G_δ(R,y_0(R))∖V_R ⊂ 4R ⊂ 2P are disjoint within the class: if x ∈ E_R∩E_{R'}, l(R') ≤ l(R), then x ∈ 4R', so x ∈ V_R. By Lemmas 8 and 9 and (0.1), for the good R of one class,
 Σβ_Rw(R) ≤ CΣ_jΣ_Rβ_R∫_{E_R}|T_j^tg| ≤ CΣ_jΣ_Rβ_R(∫_{E_R}|T_j^tg|^{p'}σ)^{1/p'}(N^pa_R^{−1}w(R))^{1/p}.
As β_Ra_R^{−1/p} = β_R^{1/p} (because p'−1−1/p = (p'−1)/p), Hölder's inequality gives
 Σβ_Rw(R) ≤ CN(Σβ_Rw(R))^{1/p}Σ_j(∫|T_j^tg|^{p'}σ)^{1/p'} ≤ CN(Σβ_Rw(R))^{1/p}·Nw(2P)^{1/p'},
that is Σβ_Rw(R) ≤ CN^{2p'}w(2P). Together: 𝒵 ≤ CN^{2p'}+½𝒵. ∎

**Corollary 11.** Let S be a family of good cubes with a ≤ a_R < 2a for all R, a ≥ a_0N^p. Then ‖A_S‖_{L^p(w)} ≤ CN².
*Proof.* By Proposition 10 and Lemma 3 (β = a^{p'−1} ≤ CN^{2p'} by Lemma 6), a^{p'−1}X(S) ≤ CN^{2p'} and aY(S) ≤ CN^{2p}. In Proposition 2, a^{1/p}X^{1/p'} = (a^{p'−1}X)^{1/p'} ≤ CN² and a^{1/p}Y^{1/p} ≤ CN². ∎

## 5. Statements 3, 4 and 5(a)

**Statement 3.** By duality let p ≥ 2. By Lemma 1 let S consist of good cubes. As N ≥ c, a_1 := max(a_0N^p, N^{p+1}) ≤ CN^{p+1}. The cubes with a_R ≤ a_1 satisfy a_R ≤ b := min([w],a_1), and by (3.1) they contribute at most Cb^{1/p}N^{1/p'} ≤ C[w]^{1/(p+1)}a_1^{1/p−1/(p+1)}N^{1/p'} ≤ C[w]^{1/(p+1)}N^{1/p+1/p'} = C[w]^{1/(p+1)}N. If [w] > a_1, the cubes with a_R > a_1 are divided into at most 1+log_2([w]/a_1) dyadic levels; by Corollary 11 they contribute at most CN²(1+log_2([w]/a_1)) ≤ CN²([w]/a_1)^{1/(p+1)} ≤ C[w]^{1/(p+1)}N, because a_1 ≥ N^{p+1}. So A ≤ C[w]^{1/(p+1)}N. ∎

**Statement 4(a).** If (J) fails, 1(a) and (F3) give θ_p. If (J) holds and Z = ∅, (F1) gives λ_p. If (J) holds and Z ≠ ∅, Statements 3 and 2 give μ_p. In the lower bounds the families are C_n- or 2-Carleson and [w_i] → ∞, so no smaller γ is possible. If all Ω_j are real-analytic, |Z| = 0: Z is empty for n = 1, and for n ≥ 2 the sphere is connected and some Ω_j does not vanish identically. ∎

**Statement 4(b).** Ω_j(u) = u_1²u_j is odd, so it has mean 0, and m_j(ξ) = −(πi/2)∫Ω_j(u)sgn(u·ξ)du is odd. For a unit vector ξ, Σ_jξ_j∫u_1²u_jsgn(u·ξ)du = ∫u_1²|u·ξ|du > 0. So some m_j(ξ) ≠ 0, and m_j(ξ) ≠ m_j(−ξ): (J) holds. Z = S^{n−1}∩{u_1 = 0}, which is not empty for n ≥ 2 and has measure 0. For n = 2, Ω = Ω_1+iΩ_2, m = m_1+im_2 with m_1, m_2 ∈ iℝ odd and not both 0; so m(ξ) ≠ 0 and m(ξ) ≠ m(−ξ). ∎

**Statement 5(a), sparse operators.** Good cubes with a_R ≤ a_0N^p contribute at most CN(X^{1/p'}+Y^{1/p}) ≤ CN^{1+max(1/p,1/p')} ≤ CN² by Proposition 2 and Lemma 5. By Lemma 6, a_R ≤ CN^{2p}; so the other cubes have at most C log(e+N) dyadic levels, each of which contributes ≤ CN² by Corollary 11. ∎

**Statement 5(a), maximal function.** By Lemma 1 and the testing theorem for dyadic maximal operators it is enough that for every 𝓓 and Q ∈ 𝓓, ∫(M^{𝓓,good}_Q(σ))^pw ≤ CN^{2p}σ(Q), where M^{𝓓,good}_Q(σ) is the supremum of ⟨σ⟩_R1_R over the good R ⊂ Q (finitely many, without loss of generality). Let S be the family of principal cubes: start with the maximal cubes and pass from R to the maximal R' ⊂ R with ⟨σ⟩_{R'} > 2⟨σ⟩_R. S is 2-Carleson, and the supremum at x is at most 2⟨σ⟩_R for the smallest R ∈ S that contains x. So the integral is ≤ CΣ_{R∈S}⟨σ⟩_R^pw(R) = CΣ_{R∈S}a_Rσ(R). The cubes with a_R ≤ a_0N^p give ≤ CN^p·Y(S)σ(Q) ≤ CN^{p+1}σ(Q) ≤ CN^{2p}σ(Q) by Lemma 5; the others give ≤ CN^{2p}σ(Q) by (4.2) and Lemma 3. ∎

## 6. Statement 2: the example

Z ≠ ∅ forces n ≥ 2 (for n = 1, Ω_j(1) = −Ω_j(−1), so a common zero would make all Ω_j vanish). Let u ∈ Z. We construct for 1 < p < ∞ and large integers L weights w with

(6.1) N_p(w) ≤ CL, cL^{p+1} ≤ [w]_{A_p} ≤ CL^{p+1}, ‖A_S‖_{L^p(w)} ≥ cL² for a 2-Carleson S.

Then ‖A_S‖ ≥ cN² and ‖A_S‖ ≥ cL·N ≥ c[w]^{1/(p+1)}N. For p ≥ 2 this is Statement 2. For p < 2 take the example for p' > 2 and the family T^t, which has the common zero −u: if ω is this weight and w = ω^{1−p}, then N_p(w; T) = N_{p'}(ω; T^t), the norm of A_S is the same, and [ω]_{A_{p'}}^{1/(p'+1)} = [w]_{A_p}^{1/((p−1)(p'+1))} = [w]_{A_p}^{1/(2p−1)}.

**The weight.** Let R_i be the standard dyadic cubes of side 2^{−i} that contain x_0 = (1/3,…,1/3); dist(x_0,∂R_i) ≥ 2^{−i}/3. Translate so that x_0 = 0. For 0 ≤ i ≤ L let s_i = 2^{−i}/8, y_i = −s_iu, B_i = B(y_i,s_i/8), U_i = {¾s_i < |x| ≤ (3/2)s_i} ⊃ B_i; then B_i ⊂ R_i. Let i_0 be the least integer with 2^{i_0} ≥ L, L' = L−i_0 (≥ L/2 for large L), κ = L^{−2}. Let B_* = B(0,s_L/4) (the core) and
* w = s_L^{−n} on B_*;
* w = w_0 := L^{−1}min(1,max(|x|,s_L))^{−n} outside B_* and outside the balls B_i, i ≤ L';
* on B_i, i ≤ L': w = w_0ϱ^{n(p−1)+p/2}, that is σ = w_0^{1−p'}ϱ^{−(n+p'/2)}, with ϱ(x) = max(8|x−y_i|/s_i, κ).

w is bounded and bounded away from 0. Let B_{i,m} = {x ∈ B_i : 2^{−m−1} < ϱ ≤ 2^{−m}} for 2^{−m} > κ, the ball {ϱ = κ} being added to the last one; so 2^m ≤ CL². Let E_i = U_i∖B_i for i ≤ L' and E_i = U_i for L' < i ≤ L; add {s_L/4 < |x| ≤ ¾s_L} to E_L; let E_∞ = {|x| > (3/2)s_0}, where w ≈ L^{−1}. Directly from the definition

(6.2) w(E_i) ≈ L^{−1}, σ(E_i) ≈ L^{1/(p−1)}s_i^{np'}, w(B_*) ≈ 1, σ(B_*) ≈ s_L^{np'}, w(B_{i,m}) ≈ L^{−1}2^{−m(np+p/2)}, σ(B_{i,m}) ≈ 2^{mp'/2}L^{1/(p−1)}s_i^{np'}, σ(B_i) ≈ L^{p'+1/(p−1)}s_i^{np'}.

**Lower bound for A_S.** S = {R_i : 0 ≤ i ≤ L'} is 2-Carleson. On L^{p'}(σ) test A_S with g = w1_{B_*}, ‖g‖^{p'} = w(B_*) ≈ 1. On B_i ⊂ R_i, A_Sg ≥ ⟨g⟩_{R_i} ≥ cs_i^{−n}. So ‖A_Sg‖^{p'}_{L^{p'}(σ)} ≥ cΣ_{i≤L'}s_i^{−np'}σ(B_i) ≥ c(L/2)L^{p'+1/(p−1)} = cL^{2p'}, because 1+1/(p−1) = p'.

**The characteristic.** Let Q be a cube of side l. (i) If w varies on Q by at most a factor CL, the product is ≤ CL. This covers all Q with l ≤ c_0d(x) for some x ∈ Q, where d is the function defined below and d(x) = |x| for |x| > (3/2)s_0. If l > c_0d on Q, then (ii), (iii) or (iv) applies. (ii) If Q meets B_i, l ≤ cs_i and Q ⊂ {ϱ ≤ C2^{−m}}, l ≈ 2^{−m}s_i, then ⟨w⟩_Q ≤ CL^{−1}s_i^{−n}2^{−m(n(p−1)+p/2)}, ⟨σ⟩_Q ≤ C2^{mn}s_i^{−n}σ(B_i), and the product ⟨w⟩_Q⟨σ⟩_Q^{p−1} is ≤ CL^p. (iii) If Q ⊂ B(0,Cs_i), l ≈ s_i, then w(Q) ≤ C(1+L·L^{−1}) and σ(Q) ≤ CL^{p'+1/(p−1)}s_i^{np'}, so the product is ≤ Cs_i^{−n}(L^{p'+1/(p−1)}s_i^{n/(p−1)})^{p−1} = CL^{p+1}. (iv) For l ≥ 1, ⟨w⟩_Q ≤ C(l^{−n}+L^{−1}), ⟨σ⟩_Q ≤ C(l^{−n}L^{p'+1/(p−1)}+L^{1/(p−1)}), and the product is ≤ CL^{p+1}. For Q = R_i, i ≤ L', the estimate in (iii) can be reversed. So [w]_{A_p} ≈ L^{p+1}.

**Upper bound for N_p(w).** Let T = T_j, K = K_j, ‖f‖_{L^p(w)} = 1, F = |f|. Let d(x) = |x−y_i|+κs_i on B_i (i ≤ L') and d(x) = max(|x|,s_L) elsewhere in {|x| ≤ (3/2)s_0}. We split Tf(x) for |x| ≤ (3/2)s_0 into the part over |x−y| < c_0d(x) (local) and the rest, c_0 small.

*Local part.* Cover {|x| ≤ (3/2)s_0} by balls D_k of radius ≈ c_0d on D_k, such that the 4D_k have bounded overlap and w varies on 4D_k at most by a factor C, or CL if 4D_k meets B_*. For x ∈ D_k the local part is at most |T(f1_{4D_k})(x)|+C⟨F⟩_{4D_k}, and T is bounded on the unweighted L^p; so the local part has norm ≤ C(CL)^{1/p} ≤ CL. The same argument gives ‖1_{E_∞}T(f1_{E_∞∪E_0})‖_{L^p(w)} ≤ C, since w ≈ L^{−1} on E_∞∪E_0.

*Notation for the rest.* Let e_i, b_i, b_{i,m}, e_*, e_∞ be the L^p(w) norms of f on E_i, B_i, B_{i,m}, B_*, E_∞. By Hölder's inequality and (6.2),

(6.3) s_i^{−n}∫_{E_i}F ≤ CL^{1/p}e_i, s_i^{−n}∫_{B_{i,m}}F ≤ C2^{m/2}L^{1/p}b_{i,m}, s_i^{−n}∫_{B_i}F ≤ CL^{1+1/p}b_i, s_L^{−n}∫_{B_*}F ≤ Ce_*, ∫_{E_∞}F(y)|y|^{−n}dy ≤ CL^{1/p}e_∞.

(In the third one Σ_m2^{m/2}b_{i,m} ≤ CLb_i because 2^m ≤ CL².)

*The zero of K.* K(−y_k) = K(s_ku) = 0 and |∇K(z)| ≤ C|z|^{−n−1}. So for |x| ≤ s_k/4 and y ∈ B_{k,m}: |K(x−y)| ≤ C(|x|/s_k+2^{−m})s_k^{−n}. With (6.3),

(6.4) |∫_{B_k}K(x−y)f(y)dy| ≤ C(|x|/s_k)L^{1+1/p}b_k+CL^{1/p}Σ_m2^{−m/2}b_{k,m} ≤ C(|x|/s_k)L^{1+1/p}b_k+CL^{1/p}b_k.

*x ∈ E_i.* The non-local part is at most C times
 Σ_{k≥i}2^{−n(k−i)}(L^{1/p}e_k+L^{1+1/p}b_k)+2^{−n(L−i)}e_*+Σ_{k<i}L^{1/p}(e_k+b_k)+Σ_{k<i}2^{−(i−k)}L^{1+1/p}b_k+L^{1/p}e_∞
(for k = i−1, i−2 the plain bound |K| ≤ Cs_k^{−n} is included in the fourth sum). Take the ℓ^p norm in i, 0 ≤ i ≤ L, and multiply by w(E_i)^{1/p} ≈ L^{−1/p}. The first, second and fourth terms are convolutions with summable sequences and give ≤ C(1+L). The third is the summation operator on L+1 points, whose norm on ℓ^p is ≤ L+1; it gives ≤ CL^{−1/p}L^{1/p}L = CL. The last one gives ≤ CL^{−1/p}L^{1/p}L^{1/p} ≤ CL.

*x ∈ B_*.* Here w(B_*) ≈ 1. The non-local part is at most C times Σ_{k≤L}L^{1/p}e_k+Σ_{k≤L'}L^{1/p}b_k+Σ_{k≤L'}(s_L/s_k)L^{1+1/p}b_k+L^{1/p}e_∞. The first two sums are ≤ CL^{1/p}L^{1/p'} = CL. In the third s_L/s_k ≤ 2^{−i_0} ≤ L^{−1}, with geometric decay, so it is ≤ CL^{1/p}.

*x ∈ B_{i,m}, i ≤ L'.* The contributions from outside B_i are bounded as for x ∈ E_i, and w(B_i) ≤ Cw(E_i). From inside B_i we get at most C(2^{mn}s_i^{−n}∫_{B_i}F+Σ_{m'<m}2^{m'n}s_i^{−n}∫_{B_{i,m'}}F). By (6.2), (6.3) the p-th power of the norm of the first term is ≤ CΣ_mL^{−1}2^{−m(np+p/2)}2^{mnp}L^{p+1}b_i^p ≤ CL^pb_i^p, and that of the second is ≤ CΣ_m(Σ_{m'<m}2^{−(m−m')(n+1/2)}b_{i,m'})^p ≤ Cb_i^p. Sum over i.

*x ∈ E_∞, y ∉ E_∞∪E_0.* |K(x−y)| ≤ C|x|^{−n}, and the integral of F over {|y| ≤ (3/2)s_0} is ≤ CΣ_ks_k^nL^{1+1/p}+Cs_L^n ≤ CL^{1+1/p}; since ‖|x|^{−n}1_{E_∞}‖_{L^p(w)} ≤ CL^{−1/p}, the norm is ≤ CL.

So N_p(w) ≤ CL, and (6.1) is proved. ∎

## 7. Statement 6

**(b)** Let v_0,…,v_n be the vertices of a regular simplex with centre 0, |v_i| = 1, ψ_i ≥ 0 a C^∞ function on S^{n−1} that is positive exactly in the cap of radius ε around v_i, ∫ψ_i = 1, and Ω_i = ψ_i−ψ_0, i = 1,…,n. The kernels are real, smooth and have mean zero. *(J):* m_i(ξ)−m_i(−ξ) = −πi(g_i(ξ)−g_0(ξ)) with g_i(ξ) = ∫ψ_i(u)sgn(u·ξ)du. By compactness there is c > 0 such that for every unit vector ξ some v_i·ξ ≥ c and some v_{i'}·ξ ≤ −c; for ε < c this gives g_i(ξ) = 1, g_{i'}(ξ) = −1, so the numbers g_0(ξ),…,g_n(ξ) are not all equal. *Hypothesis of (a) with s = n:* C(T) is the union of the cones over the caps (disjoint for small ε). Sums of at most n−1 vectors of C(T) lie in the ε-neighbourhoods (in the sense of directions, up to a constant factor) of the finitely many cones generated by at most n−1 of the v_i. These cones are closed and have dimension ≤ n−1; so for small ε a non-empty open set of unit vectors remains. (For n = 2 the condition only says that Z has interior points.) ∎

**(a)** Let C_k be the set of all sums of at most k vectors of C(T) (k ≥ 1). These are open cones, C_1 ⊂ C_2 ⊂ …, C_k+C_l ⊂ C_{k+l}. Let the ball of radius δ around u in S^{n−1} be disjoint from C_{s−1}, U = {x ≠ 0 : |x/|x|−u| < δ}; so U∩C_{s−1} = ∅. We construct for 1 < p < ∞ and large L weights with

(7.1) N_p(w) ≤ CL, [w]_{A_p} ≈ L^{p(s−1)+1}, ‖A_S‖_{L^p(w)} ≥ cL^s, S 2-Carleson.

This gives ‖A_S‖ ≥ cN^s and ‖A_S‖ ≥ cL^{s−1}N ≥ c[w]^{(s−1)/(p(s−1)+1)}N, the claim for p ≥ 2. For p < 2 use the example for p' and T^t (with C(T^t) = −C(T) and −u), as in Section 6: ((s−1)/(p'(s−1)+1))/(p−1) = (s−1)/(ps−1).

*The weight.* Take R_i, s_i, y_i, U_i, B_* as in Section 6, B_i = B(y_i,ηs_i) with η ≤ min(δ/8,1/8), κ = L^{−2}, i_0 the least integer with 2^{i_0} ≥ L^s, L' = L−i_0. For x ≠ 0 let k(x) be the least k ≥ 1 such that x−y ∈ C_k for some y ∈ B_i, i ≤ L', with s_i ≤ (4/δ)|x| (k(x) = ∞ if there is none), and k̂(x) = min(k(x),s−1). Points of B_i, i ≤ L', have k = 1. Let ω_0 = L^{−1−p(s−2)} and
 w = s_L^{−n} on B_*, w(x) = ω_0L^{p(k̂(x)−1)}min(1,max(|x|,s_L))^{−n} outside B_* and the B_i (i ≤ L'), w = ω_0|x|^{−n}ϱ^{n(p−1)+p/2} on B_i (i ≤ L'), ϱ = max(|x−y_i|/(ηs_i),κ).
So w ≈ L^{−1}|x|^{−n} where k̂ = s−1, and w is smaller by a factor L^{−p} for each lower level. For s = 2 there is one level and w is the weight of Section 6.

*Three facts.* Let K_j(x'−x) ≠ 0 for some j, that is x'−x ∈ C(T).
(P1) k̂(x') ≤ k̂(x)+1. This is clear if k(x) ≥ s−1. Let k = k(x) ≤ s−2, y ∈ B_i as in the definition. Then x'−y ∈ C_{k+1} ⊂ C_{s−1}. If s_i ≤ (4/δ)|x'|, then k(x') ≤ k+1. Otherwise |x'| < δs_i/4, and x'−y differs from s_iu by less than (δ/4+η)s_i, so x'−y ∈ U, a contradiction.
(P2) If x ∈ B_i, i ≤ L', then s_i ≤ (4/δ)|x'| and k(x') = 1. Otherwise x'−x ∈ U as before, but C_1∩U = ∅.
(P3) If k̂(x) ≤ s−2, then −x ∉ C(T): otherwise −y = −x+(x−y) ∈ C_{s−1} with −y ∈ U. Hence K_j(−x) = 0 for all j and |K_j(x'−x)| ≤ C|x'||x|^{−n−1} for |x'| ≤ |x|/2.

*Volumes.* Let E_{i,k} be the part of U_i∖B_i with k̂ = k (E_{L,s−1} includes the shell around B_*). If it has positive measure, s_i^{−n}∫_{E_{i,k}}|f| ≤ C(ω_0L^{p(k−1)})^{−1/p}e_{i,k}, e_{i,k} the norm of f on E_{i,k}, and w(E_{i,k}) ≤ Cω_0L^{p(k−1)}. As in Section 6, with κ^{−p/2} = L^p,
 σ(B_i)^{p−1} ≈ L^ps_i^{np}/ω_0 = L^{p(s−1)+1}s_i^{np}, s_i^{−n}∫_{B_i}|f| ≤ CLω_0^{−1/p}b_i.
For |x| < δs_{L'}/4 there is no admissible i in the definition of k, so k̂ = s−1 there.

*Lower bound for A_S and the characteristic.* w(R_i) ≈ 1, since the part outside B_* has mass ≤ CL·L^{−1}. With g = w1_{B_*} as in Section 6, ‖A_S‖^{p'} ≥ cΣ_{i≤L'}s_i^{−np'}σ(B_i) ≥ cL·L^{(p(s−1)+1)/(p−1)} = cL^{p's}. For [w]_{A_p}: cubes on which |x| is almost constant and that do not come near the centre of a B_i have product ≤ CL^{p(s−2)+1}; cubes of side ≈ 2^{−m}s_i inside B_i around y_i have product ≤ C2^{−mp/2}L^p; cubes of side ≤ Cs_i that contain a B_i but stay away from 0, ≤ CL^{−1}L^{p(s−1)+1}; cubes of side ≈ s_i in B(0,Cs_i), ≤ CL^{p(s−1)+1}, with equality up to constants for R_i, i ≤ L'; cubes of side ≥ 1 as in Section 6.

*Upper bound for N_p(w).* We follow Section 6 and split f into its parts on the level sets, on the B_i, and on B_*; there are s−1 levels.
1. *Local part and E_∞.* On a ball 4D_k consider f1_{k̂=k} and the output on {k̂ = k'}. By (P1) it vanishes unless k' ≤ k+1, and then the unweighted L^p bound gives the norm ≤ C(L^{p(k'−k)})^{1/p} ≤ CL. Output outside B_i of f1_{B_i} lives on level 1 by (P2), where the weights are comparable near ∂B_i; output on B_i has the lowest level. B_* and its neighbourhood: factor CL, as before. On E_∞ the same argument is used on dyadic shells for |x−y| ≤ c|x|, and w ≈ ω_0L^{p(k̂−1)} there; the parts |y| ≪ |x| and |y| ≫ |x| are estimated as in 2 and 3, with weights that do not decay: for |y| ≪ |x| the kernel |x|^{−n} gives a Hardy operator on L^p(|x| > c, dx), bounded on L^p since p > 1, and for |y| ≫ |x| the kernel |y|^{−n} gives its adjoint, bounded since p < ∞; together with (P1) the norm is ≤ CL.
2. *From small to large |x|* (y ∈ U_m, x ∈ U_i, m ≥ i−2, not local): the kernel is ≤ Cs_i^{−n}. From level k to level k' ≤ k+1 we get L^{k'−k}·2^{−n(m−i)}, summable, ≤ CL. From B_m only level 1 is reached, and Lω_0^{−1/p}·ω_0^{1/p} = L with the same geometric factor. From B_*: ≤ C as before.
3. *From large to small |x|* (y ∈ U_m, x ∈ U_i, m < i−2). From B_m: zero by (P2) if s_m > (4/δ)|x|; the finitely many other m (for given i) give ≤ CL as in 2. From level s−1 of U_m: the kernel is ≤ Cs_m^{−n} and the output weight is at most that of level s−1; the summation operator on L+1 points gives ≤ C(L+1). From a level k ≤ s−2 of U_m to level k' ≤ k+1: by (P3) there is the additional factor Cs_i/s_m, so the sum over m is geometric and gives ≤ CL^{k'−k} ≤ CL. The part of f on E_∞ is treated in 3 and 4 like one more shell: from level s−1 as the term with e_∞ in Section 6, and from the levels k ≤ s−2 with the factor C|x| from (P3).
4. *Output on B_*.* From level s−1: ≤ CΣ_mL^{1/p}e_{m,s−1} ≤ CL. From a level k ≤ s−2 of U_m, which only exists for s_m ≥ cs_{L'} ≥ cL^ss_L: by (P3), ≤ CΣ_m(s_L/s_m)ω_0^{−1/p}e_{m,k} ≤ CL^{−s}L^{1/p+s−2} ≤ C. From B_m: zero by (P2). From B_* and its neighbourhood: local.
5. *Output on B_{i,m}.* From outside B_i as for level 1 points of U_i, since w ≤ Cω_0s_i^{−n} there. From inside B_i as in Section 6; the common factor ω_0 cancels.
So N_p(w) ≤ CL, and (7.1) is proved. ∎

## 8. Statements 5(b) and 5(c)

Let n = 2 and let all Ω_j be real-analytic, so Z is finite. If (J) holds, 5(b) is 5(a). If Z = ∅, 5(b) follows from (F2), because Mf ≤ CΣ_{i≤C}A_{S_i}|f| with Carleson families S_i that depend on f. Let Z ≠ ∅. For z ∈ S¹ let z^⊥ be the rotation of z by 90°, and let m_j' be the derivative of m_j along the unit circle. I can prove 5(b) under the condition

**(J′)** for every z ∈ Z there is j with m_j(z^⊥) ≠ m_j(−z^⊥) or m_j'(z^⊥) ≠ 0 or m_j'(−z^⊥) ≠ 0.

In angles, m_j(ψ) = ∫Ω_j(φ)(−log|cos(φ−ψ)|−(πi/2)sgn cos(φ−ψ))dφ, so m_j'(z^⊥)−m_j'(−z^⊥) = ±2πi(Ω_j(z)−Ω_j(−z)). Hence (J′) can fail only at a z ∈ Z with −z ∈ Z. It holds if (J) holds, for every Riesz transform (m(z^⊥) ≠ m(−z^⊥)), and for Ω(φ) = cos 2φ, where (J) fails (m is a multiple of cos 2ψ and Z = {±45°,±135°}, so m'(z^⊥) ≠ 0). It fails for Ω(φ) = cos 2φ−cos 4φ at z = ±e_1.

*Notation.* Φ(R) = a_R^{p'−1}w(R) = w(R)^{p'}σ(R)|R|^{−p'}. A cube R is of *type G(η)* if there are cubes R_* ⊂ R, R_{**} ⊂ 5R, an index j and a number k_0 with |k_0| ≥ ηl(R)^{−2} such that σ(R_*) ≥ ησ(R), w(R_{**}) ≥ ηw(R) and |K_j(x−y)−k_0| ≤ ½|k_0| for x ∈ R_{**}, y ∈ R_*. Then |T_j(σ1_{R_*})| ≥ c_η⟨σ⟩_R on R_{**}, so a_R ≤ C_ηN^p. Hence **a cube with a_R > C_ηN^p is not of type G(η)**. For given δ let y_0(R) be the point of Lemma 9.

**Lemma 12 (dichotomy).** Let n = 2, Z finite, and let (J′) hold. For C_1 and M_0 there are ε ∈ 2^{−ℕ} and δ, η, c > 0 with the following property. Let g = w1_{2P}, let R ⊂ P, l(R) ≤ l(P)/K, satisfy (i) of Lemma 8 for λ = g dx, and let R not be of type G(η). Then
 (I) Σ_j∫_{G_δ(R,y_0(R))∖V}|T_j^tg| ≥ cw(R) for all V with |V| ≤ η|R|, or
 (II) there is a cube R' ⊂ 2R of one of finitely many fixed lattices with l(R') = εl(R) and Φ(R') ≥ M_0Φ(R).
*Proof.* ε will be chosen depending only on M_0 and T. If the claim fails for δ = η = c = 1/i, we normalize l(R) = 1, R = R_0 as in Lemma 8 and pass to weak limits ν of χg dx/w(R), τ of σ1_R/σ(R), and y_0 of the points y_0(R); ν(R_0) ≥ 1, τ(R_0) = 1. Let D be the interior of 4R_0. As R is not of type G(1/i), small cubes around x and y show that
 (8.1) x−y ∈ Z̄ for all y ∈ supp τ, x ∈ supp ν∩D.
Fix y_* ∈ supp τ. So ν|_D lives on the finitely many rays y_*+ℝ_+z, z ∈ Z. As in Lemma 8, now with balls B in D that meet neither y_0+Z̄ nor supp ν, we get T_j^tν = F_j almost everywhere on D with F_j ∈ C^∞(D). (The part of T_j^tg that comes from the complement of 6R_0 is a polynomial of degree ≤ κ plus a function all of whose derivatives are bounded.)

*Step 1.* Let x_1 ∈ D have a neighbourhood in which supp ν lies on the line x_1+ℝz, z ∈ Z; there ν is a measure ν_1 on this line. For a test function η_1 supported near 0, A_j(h) = ∫T_j^tν(x_1+tz+hz^⊥)η_1(t)dt, h ≠ 0 small, extends continuously to h = 0. On the other hand A_j(h) = ∫I_j(t',h)dν_1(t')+(continuous function), I_j(t',h) = ∫K_j((t'−t)z−hz^⊥)η_1(t)dt, which is T_j(η_1⊗δ_0) at t'z−hz^⊥. For |ξ_2| ≥ |ξ_1|, m_j(ξ_1z+ξ_2z^⊥) = m_j(±z^⊥)+(±ξ_1/|ξ_2|)m_j'(±z^⊥)+O(ξ_1²/ξ_2²), ± = sgn ξ_2 (the sign in front of ξ_1 plays no role). The last term gives a continuous function of h. So for h ≠ 0
 I_j(t',h) = c(m_j(z^⊥)−m_j(−z^⊥))η_1(t')/h+η_1'(t')E_j(h)+(continuous function, uniformly in t'),
where E_j is a combination of log|h| and sgn h that vanishes only if m_j'(z^⊥) = m_j'(−z^⊥) = 0. If m_j(z^⊥) ≠ m_j(−z^⊥) for some j, continuity of A_j at 0 gives ∫η_1dν_1 = 0 for all η_1, so ν = 0 near x_1. Otherwise (J′) gives ∫η_1'dν_1 = 0 for all η_1: ν_1 has constant density near x_1.

*Step 2.* So on every ray ν has constant density ϑ_z ≥ 0 in D∖{y_*}. A ray with ϑ_z > 0 has m_j(z^⊥) = m_j(−z^⊥), that is ∫_ℝK_j(sz∓z^⊥)ds = 0, for all j, and then T_j^t of this ray is O(|x−y_*|^{−1}) off the ray. So an atom of ν at y_*, which contributes a multiple of K_j(y_*−x) to the bounded function F_j, is impossible. Hence ν|_D = Σ_zϑ_z·(length on y_*+ℝ_+z), and Σϑ_z ≥ c because ν(R_0) ≥ 1.

*Step 3.* Let ϑ_z > 0. By (8.1) supp τ ⊂ ℓ = y_*+ℝz, because for y ∉ ℓ the points x of a segment of ℓ give infinitely many directions x−y. If supp τ = {y_*}, let y = y_*; then τ({y}) = 1 and ν(B(y,ε/8)) ≥ cε. If supp τ contains y' ≠ y_*, every ray with ϑ_{z'} > 0 lies on ℓ; so ν lives on ℓ near y_*, Step 1 applies at x_1 = y_*, and ν has one constant density ϑ ≥ c on ℓ∩D. As supp τ ⊂ ℓ∩R_0 is covered by C/ε balls of radius ε/16 with centres in supp τ, there is y ∈ supp τ with τ(B(y,ε/8)) ≥ cε, and ν(B(y,ε/8)) ≥ cε. In both cases some cube R' of side ε of one of the lattices contains B(y,ε/8) in its interior. For large i, w(R') ≥ cεw(R), σ(R') ≥ cεσ(R), so Φ(R') ≥ cε^{p'+1−2p'}Φ(R) = cε^{1−p'}Φ(R), where c depends only on T and p. If ε was chosen with cε^{1−p'} ≥ M_0, (II) holds, a contradiction. ∎

**Proposition 13.** Let n = 2, Z finite, and let (J′) hold. There are K, a_0, C such that for all Λ-Carleson S' ∈ 𝒮_K(P)
 (8.2) Σ_{S'}Φ(R) ≤ CN^{2p'}w(2P), if a_R ≥ a_0N^p on S', or if p > 2 and a_R ≥ N² on S'.
*Proof.* As in Proposition 10 let 𝒵 be the best constant for 2-Carleson families of such cubes; it is finite by Lemma 4 and a_R ≤ CN^{2p} (Lemma 6; |Z| = 0). Bad cubes are treated as there (a_{R̃} ≥ a_R). Fix C_1, then M_0 ≥ C_12^{n+κ} large, then ε, δ, η from Lemma 12, and a_0 ≥ C_η, a_0 ≥ C_δ/η.
*Case (II).* As w(R') ≤ λ(2R) ≤ C_12^{n+κ}w(R), Φ(R') ≥ M_0Φ(R) gives a_{R'} ≥ a_R; so R' ⊂ 2R ⊂ (9/8)P is an admissible cube, and the R' are distributed to cubes P' of side l(P)/16 as in the case of bad cubes. A given cube is R'(R) for at most C cubes R, since l(R')/l(R) is fixed. The cubes R' form a C-Carleson family with C independent of ε: for a cube Q the R ⊂ 3Q contribute ≤ Cε²|Q|, and for the other R with R' ⊂ Q we have cl(Q) ≤ l(R) ≤ l(Q)/ε, boundedly many of each size, so the sum of the |R'| over R' ⊂ Q is ≤ C|Q|. So these R contribute ≤ (C/M_0)𝒵w(2P) ≤ ¼𝒵w(2P).
*Case (I).* Choose disjoint E_R ⊂ 4R as in Proposition 10. If a_R ≥ a_0N^p, then w(E_R) ≤ C(N^p/a_R)w(R) by Lemma 9, and the proof is as in Proposition 10. If a_R ≤ a_0N^p, use w(E_R) ≤ λ(4R) ≤ Cw(R): with β_R = a_R^{p'−1}, β_R^{p−1} = a_R,
 Σβ_Rw(R) ≤ CNw(2P)^{1/p'}(Σβ_R^pw(R))^{1/p} ≤ CN(a_0N^p)^{1/p}w(2P)^{1/p'}(Σβ_Rw(R))^{1/p}, so again Σβ_Rw(R) ≤ CN^{2p'}w(2P).
*Type G(η); this occurs only for p > 2, N² ≤ a_R ≤ C_ηN^p.* For the cubes with a_R ∈ [a,2a) apply the ℓ²-valued extension to f_R = ⟨σ⟩_R^{−1}σ1_{R_*}: ∫(Σ1_{R_{**}})^{p/2}w ≤ CN^p∫(Σ⟨σ⟩_R^{−2}1_R)^{p/2}σ. The left side is ≥ c(Σw(R))^{p/2}w(2P)^{1−p/2}. On the right ⟨σ⟩_R^{−2}σ(R) = |R|⟨σ⟩_R^{−1} ≈ |R|(⟨w⟩_R/a)^{1/(p−1)} with 1/(p−1) < 1, so by Kolmogorov's inequality its sum over R'' ⊂ R is at most C times its value for R, and by the inequality of Cascante, Ortega and Verbitsky (exponent p/2 > 1) the right side is ≤ CN^pΣ⟨σ⟩_R^{−p}σ(R) ≤ CN^pΣw(R)/a. Hence Σw(R) ≤ C(N^p/a)^{2/(p−2)}w(2P) and ΣΦ(R) ≤ Ca^{1/(p−1)}(N^p/a)^{2/(p−2)}w(2P). The exponent of a is negative, so the sum over dyadic a ≥ N² is ≤ CN^{2/(p−1)+2}w(2P) = CN^{2p'}w(2P). Together 𝒵 ≤ CN^{2p'}+¾𝒵. ∎

**5(b) under (J′).** S consists of good cubes. *(α)* If a_R ≤ a on S, then X(S) ≤ Ca and Y(S) ≤ Ca^{1/(p−1)}: with F = Σ⟨w⟩_R1_{E(R)}, E(R) ⊂ R disjoint, Σw(R) ≤ C∫_QF ≤ C(Σ⟨w⟩_R^{p'}σ(R))^{1/p'}w(Q)^{1/p}, and ⟨w⟩_R^{p'}σ(R) = a_R^{p'−1}w(R).
*A_S, p ≥ 2.* The cubes with a_R ≤ N² (for p = 2: a_R ≤ a_0N²) contribute ≤ CN² by (α) and Proposition 2. On a level a above this, a^{1/p}X^{1/p'} ≤ CN² by (8.2) and Lemma 3. For Y: if a ≤ a_0N^p, Y(S) ≤ CN^{p'} by the proof of Lemma 4, so a^{1/p}Y^{1/p} ≤ CN^{1+p'/p} ≤ CN²; if a ≥ a_0N^p, aY(S) ≤ CN^{2p} by (8.2) for (σ,p',T^t), which satisfies the same hypotheses. So each of the ≤ C log(e+N) levels contributes ≤ CN². For p < 2 use duality.
*M.* As in 5(a) it suffices that Σ_{R⊂Q}a_Rσ(R) ≤ CN^{2p}σ(Q). For a_R ≥ a_0N^p this is (8.2) for (σ,p'). If p ≥ 2 and a_R ≤ a_0N^p, the sum is ≤ CN^pY(S)σ(Q) ≤ CN^{p+p'}σ(Q). If p < 2, let α_R = a_R^{p'−1} be the level for (σ,p'), p' > 2. For α_R ≥ N² use (8.2) for (σ,p'); on a level α ≤ N², (α) gives ≤ Cα^{p−1}·α·σ(Q), with sum ≤ CN^{2p}σ(Q). ∎

**What is missing in 5(b):** the case that for some z ∈ Z∩(−Z) all m_j satisfy m_j(z^⊥) = m_j(−z^⊥) and m_j'(±z^⊥) = 0. Then the limit measure can have a non-constant density on the line, for example one that vanishes where σ is concentrated, and Step 3 gives no gain. (The argument of Step 1, applied to the first derivative of the m_j that does not vanish at ±z^⊥, only shows that the density is a polynomial of bounded degree. This was not enough for a proof.) I have no example that contradicts 5(b).

**Statement 5(c).** *(J) and Z = ∅:* (F1) gives the exponent 3/2, and it is optimal. *All other cases, lower bound:* by (F3) or Statement 2 there are examples with ‖A_{S_i}‖ ≥ cN_i² and ‖A_{S_i}‖ ≥ c[w_i]^γN_i, γ > 0, [w_i] → ∞. So ‖A_{S_i}‖ → ∞, and a bound CN^β implies N_i → ∞ and β ≥ 2. *Upper bound:* 5(b) gives CN²log(e+N) ≤ C_βN^β for every β > 2. So 5(c) is proved whenever 5(b) is: if (J) holds, if Z = ∅, or if (J′) holds. In the remaining case the infimum is ≥ 2.

## 9. Special cases and checks

* **Statement 1(a) for one-sided kernels.** For w = e^{−λx_1} on the unit ball (extended to an A_p weight) and kernels that live in the cone {x_1 > c|x|}, N stays bounded and [w] grows like e^{cλ}. For p = 2 one cube has norm (⟨w⟩⟨σ⟩)^{1/2} ≈ [w]^{1/2}, so 1(a) is sharp there. The Fujii–Wilson constants of such weights are unbounded although N is bounded; this is why only cubes deep inside a cube are used in Lemma 4.
* **Consistency for p = 2.** Light cubes, a_R ≤ N³: ‖A_S‖ ≤ Ca^{1/2}N^{1/2} ≤ C[w]^{1/3}N. In the example a_R ≈ N³ for ≈ N nested cubes, X(S) ≈ N, and Σa_Rw(R) ≈ N⁴w(R_0), so (4.1) is sharp for a_R ≈ N³.
* **|Z| = 0 is needed in Section 4:** Lemma 7 excludes singular measures only, and with |Z| > 0 the limit measure ν may have a density on y_0+Z̄. This agrees with Statement 6, where larger powers of N are lost.
* **n = 1:** Z is always empty, so Statements 2, 3, 5(a) with Z ≠ ∅ and 6 concern n ≥ 2 only.
* **Discrete model** (`code_blind_A/discrete_model.py`, evidence only; p = 2, n = 2, L = 16, 32, 64, 128): with the kernel bounds of Section 6 the matrix norm is 7.40, 7.58, 7.62, 7.62 times L, ‖A_S‖/L² = 0.0358–0.0381, [w]/L³ (over the R_i) = 0.00151–0.00156.

## 10. Literature (07:55, after the first complete version of Sections 1–8 was on file)

Two searches. Upper bounds for singular integrals and sparse operators in terms of [w]_{A_p} and of mixed A_p–A_∞ constants are well known; Proposition 2 is the localized form of the mixed bound of Lacey, Hytönen–Lacey and Li. For the opposite comparison, ‖A_S‖ or ‖M‖ in terms of the norm of a family of singular integrals on the same weight, I found no source in this short search. No text from a copy of this repository was shown. The searches did not change any proof.

## 11. Disclosure

Level 1. The routes for Statements 1–4 and 5(a) were found before 07:37, the first file was saved at 07:38 (late; the plan was 07:20); Statements 1, 3, 4, 5(a) were on file at 07:43, Statement 2 at 07:45, Statement 6 at 07:50, a first form of Section 8 at 07:55 and the present, more general one at 08:01. No git command was used.
