Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): the uncentered maximal function over Euclidean balls, sharp lower bounds in every dimension

22 December 2026. Statements: `blind_statements_A.md`, read at 01:01 PT. First version at 01:32 PT, before the literature search (01:37–01:39 PT); this final version at 01:47 PT.

**Disclosure.** The command that opened the statements file also listed the target folder, before I had read the rule against this. I saw file names, sizes and times (`constructor_A.md`, `constructor_A2.md`, `code_A`), nothing else. No other file of the folder was opened. All proofs below were found and written before any search in the literature, except Section 5.1, which was written after the search because the question treated there comes from [IJN].

## Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 (exact fractional union of balls that touch the complement) | **VALID**, complete proof, with an explicit measure; second, elementary proof | Sections 2, 6 |
| Theorem 2 (level sets, constant one) | **VALID**, complete proof | Section 3 |
| Theorem 3(a) lower bound, c_ball(n,p) ≥ p/(p−1) | **VALID**, complete proof | Section 4 |
| Theorem 3(a) sharpness | **VALID**, complete proof (from (c)) | Section 5 |
| Theorem 3(b) | **VALID**, complete proof | Sections 4, 5 |
| Theorem 3(c) | **VALID**, complete proof | Section 5 |

Corrections to the statements: none.

Additions that are not claimed in the statements file, with complete proofs (one check only, mine):
- Theorem 1 holds for every open set U, ∅ ≠ U ≠ R^n, with bounded distance function, in particular for every non-empty open set of finite measure (Section 2).
- The inequality of Theorem 2 is strict whenever 0 < |{Mf > t}| < ∞. So the infima in Theorem 3(a) and (b) are not attained (Section 7).
- For the maximal function over all parallelepipeds with sides parallel to n fixed vectors, the constant (p/(p−1))^{1/p} is the best possible in every dimension (Section 5.1). This answers a question asked after Corollary 1 of [IJN].

**The idea in two sentences.** Let d be the distance to the complement of U. The function u = d^{2−n}/(n−2) (u = −log d for n = 2, u = −d for n = 1) is a supremum of fundamental solutions with poles outside U, hence subharmonic, and its Laplacian ν ≥ 0, a measure on centres a ∈ U, satisfies ν({a : y ∈ B(a,d(a))}) = |S^{n−1}| for almost every y ∈ U; this gives Theorem 1 with dm = (d^n/n) dν.

## 0. Conventions

- σ_n = |S^{n−1}| = n|B_1|, where B_1 = B(0,1). For n = 1 we have σ_1 = 2, and an integral over S^0 = {±1} is a sum of two terms.
- F ⊂ R^n is closed, F ≠ ∅, U = R^n∖F ≠ ∅, d(x) = dist(x,F), and we assume D_0 := sup_U d < ∞. This holds if |U| < ∞, because B(a,d(a)) ⊂ U gives |B_1|d(a)^n ≤ |U|.
- Lipschitz functions are differentiable almost everywhere (Rademacher), and ∫ div X = 0 for a Lipschitz vector field X with compact support (Fubini on lines).

**(D1)** d is 1-Lipschitz and the distance is attained. So for a ∈ U the open ball B(a,d(a)) lies in U and its boundary meets F. Conversely, if ρ > 0, B(a,ρ) ⊂ U and ∂B(a,ρ) ∩ F ≠ ∅, then ρ = d(a). So the set of pairs (a,ρ) in Theorem 1 is the graph {(a,d(a)) : a ∈ U}, a relatively closed subset of U×(0,∞).

**(D2)** If d is differentiable at a ∈ U, then |∇d(a)| = 1. Indeed |∇d| ≤ 1; let z ∈ F with |a−z| = d(a) and e = (z−a)/d(a). For 0 ≤ s ≤ d(a), d(a+se) ≤ |a+se−z| = d(a)−s, so the derivative of d at a in the direction e is at most −1.

**(D3)** If Q ⊂ U is compact, then Q* := {a ∈ R^n : dist(a,Q) ≤ d(a)} is a compact subset of U. It is closed. If a ∈ Q*, there is y ∈ Q with |a−y| ≤ d(a), so d(y) ≤ |y−a|+d(a) ≤ 2d(a) and d(a) ≥ ½min_Q d > 0; hence a ∈ U and dist(a,Q) ≤ D_0, so Q* is bounded.

## 1. The measure ν

(This section does not use D_0 < ∞.) Let h(x) = |x|^{2−n}/(n−2) for n ≥ 3, h(x) = −log|x| for n = 2, h(x) = −|x| for n = 1. It is harmonic in R^n∖{0} (affine on each half-line for n = 1), it is a decreasing function of |x|, and ∇h(x) = −x|x|^{−n}. Put

u(x) := sup_{z∈F} h(x−z), x ∈ U.

The supremum is attained at the points z ∈ F nearest to x, so u is d^{2−n}/(n−2), −log d, −d respectively. In particular u is locally Lipschitz in U and ∇u = −d^{1−n}∇d almost everywhere.

**Lemma 1.** There is exactly one Radon measure ν ≥ 0 on U with

(1.1)  ∫_U d^{1−n}∇d·∇η da = ∫_U η dν

for all Lipschitz functions η with compact support in U.

*Proof.* Let \bar B(x,r) ⊂ U and let z ∈ F be a nearest point to x. The function h(·−z) is harmonic in a neighbourhood of \bar B(x,r) (affine for n = 1), so u(x) = h(x−z) is the mean of h(·−z) over B(x,r), which is at most the mean A_r u(x) of u over B(x,r). Hence A_r u ≥ u. Let 0 ≤ η ∈ C_c^∞(U). For small r, ∫u(A_rη−η) = ∫η(A_ru−u) ≥ 0, and r^{−2}(A_rη−η) → Δη/(2(n+2)) uniformly as r → 0. So ∫uΔη ≥ 0. Thus Δu is a non-negative distribution on U, that is, a Radon measure ν ≥ 0, and ∫η dν = ∫uΔη = −∫∇u·∇η = ∫d^{1−n}∇d·∇η for η ∈ C_c^∞(U). For Lipschitz η with compact support apply this to the mollifications η_ε: they have supports in a fixed compact subset of U, η_ε → η uniformly and ∇η_ε → ∇η in L^1, while d^{1−n}∇d is bounded on compact subsets of U. ∎

## 2. The key identity and Theorem 1

**Proposition 2.** For every φ ∈ C_c^∞(U),

(2.1)  σ_n ∫_U φ dy = ∫_U ( ∫_{B(a,d(a))} φ(y) dy ) dν(a).

*Proof.* Extend φ by 0 to R^n. For a ∈ R^n and ρ ≥ 0 let

A(a,ρ) := ∫_{S^{n−1}} φ(a+ρω) dω,  G(a,ρ) := ρ∫_{B_1} (∇φ)(a+ρz) dz,  V(a,ρ) := ∫_{B(a,ρ)} φ = ρ^n∫_{B_1} φ(a+ρz) dz.

These functions are smooth, and

(2.2)  ∂_ρA = div_a G,  ∂_ρV = ρ^{n−1}A,  ∇_aV = ρ^{n−1}G.

The last two are clear. For the first, by the divergence theorem in z,
∂_ρA(a,ρ) = ∫_{S^{n−1}} ω·(∇φ)(a+ρω) dω = ∫_{B_1} div_z[(∇φ)(a+ρz)] dz = ρ∫_{B_1} (Δφ)(a+ρz) dz = div_a G(a,ρ).

Let Q = supp φ. If 0 ≤ ρ ≤ d(a) and one of A(a,ρ), G(a,ρ), V(a,ρ) is not 0, then the closed ball of centre a and radius d(a) meets Q, so a ∈ Q*. By (D3), all functions of a below vanish outside the fixed compact set Q* ⊂ U.

For 0 ≤ s ≤ 1 and a ∈ U put X_s(a) := d(a)G(a,s d(a)), a Lipschitz vector field with compact support in U, and at the points where d is differentiable

f_s(a) := A(a,s d(a)) + s∇d(a)·G(a,s d(a)).

Differentiating with respect to s and using ∂_ρA = div_aG,

∂_s f_s = d (div_aG)(a,sd) + ∇d·G(a,sd) + s d ∇d·(∂_ρG)(a,sd) = div X_s(a).

Since ∫_U div X_s da = 0 for every s, ∫_U f_1 da = ∫_U f_0 da = ∫_U A(a,0) da = σ_n∫_Uφ.

On the other hand let v(a) := V(a,d(a)). This is a Lipschitz function with compact support in U, and by (2.2), almost everywhere ∇v = d^{n−1}(G(a,d)+A(a,d)∇d). Since |∇d| = 1 by (D2), d^{1−n}∇d·∇v = ∇d·G(a,d)+A(a,d) = f_1. With (1.1),

σ_n∫_Uφ = ∫_U f_1 da = ∫_U d^{1−n}∇d·∇v da = ∫_U v dν. ∎

**Corollary 3.** For y ∈ U let Ω_y := {a ∈ U : |a−y| < d(a)}. Then ν(Ω_y) = σ_n for almost every y ∈ U.

*Proof.* The set {(a,y) : |a−y| < d(a)} is open, so y ↦ ν(Ω_y) is measurable; it is bounded on compact sets Q ⊂ U, because Ω_y ⊂ Q* for y ∈ Q. By Fubini's theorem (2.1) says ∫_U φ(y)(ν(Ω_y)−σ_n) dy = 0 for all φ ∈ C_c^∞(U). ∎

**Theorem 1 (for all open sets with sup_U d < ∞).** Let m be the image of the measure (1/n)d^n ν on U under a ↦ (a,d(a)). It is carried by the set of Theorem 1, ∫ 1_{B(a,ρ)}(y)|B(a,ρ)|^{−1} dm = 1 for almost every y ∈ U, and m has total mass |U|.

*Proof.* The first claim is (D1). Since |B(a,d(a))| = |B_1|d(a)^n and n|B_1| = σ_n,

∫ 1_{B(a,ρ)}(y)|B(a,ρ)|^{−1} dm(a,ρ) = ∫_U 1_{|a−y|<d(a)} (1/(|B_1|d^n))(d^n/n) dν(a) = ν(Ω_y)/σ_n = 1

for almost every y ∈ U. Integrating over y ∈ U and using B(a,d(a)) ⊂ U and Tonelli's theorem, |U| = ∫dm. For bounded U this is Theorem 1 of the statements file. ∎

**Explicit form.** By the product rule for the Lipschitz function d, d^nν = (n−1)da − dΔd =: λ, a non-negative measure, where Δd is the distributional Laplacian (a signed Radon measure on U). So m is the image of λ/n. Examples: for n = 1 and an interval of length ℓ, m = ℓ·δ at the midpoint. For the unit ball of R^n, n ≥ 2, dm = (n−1)/(n|a|) da; this is not the obvious solution m = |B_1|δ_{(0,1)}, so m is not unique. For the square (−1,1)², m = ½da plus (1−|x|)dx on each diagonal. For the unit disc without its centre, m = da/(2|a|) on ½ < |a| < 1 plus half of the arc length on |a| = ½, and m = 0 on |a| < ½.

## 3. Theorem 2

Let 0 ≤ f ∈ L^1_loc, t > 0 and U = {Mf > t}.

*U is open.* If x ∈ U, there is a closed ball \bar B(a,ρ) ∋ x with ∫_{\bar B(a,ρ)}f > t|B(a,ρ)|. For ρ' > ρ close to ρ the average over \bar B(a,ρ') is still > t, and this ball contains a neighbourhood of x.

*The case |U| = ∞* is trivial, and so is U = ∅. *Let 0 < |U| < ∞.* Then F = R^n∖U ≠ ∅ and sup_U d < ∞. For a ∈ U the closed ball of centre a and radius d(a) contains a point z ∈ F, and Mf(z) ≤ t, so ∫_{B(a,d(a))}f ≤ t|B(a,d(a))|. By Theorem 1 and Tonelli's theorem

∫_U f dy = ∫_U f(y) ∫ 1_{B(a,ρ)}(y)|B(a,ρ)|^{−1} dm dy = ∫ ( |B(a,ρ)|^{−1}∫_{B(a,ρ)}f ) dm ≤ t m(total) = t|U|. ∎

(With Theorem 1 for bounded sets only: apply this to f_k = f1_{B(0,k)}. The set U_k = {Mf_k > t} is bounded, because a ball with average > t has measure at most ||f_k||_1/t and meets B(0,k). The sets U_k increase to U, since every ball is contained in B(0,k) for large k, and monotone convergence gives ∫_Uf ≤ t|U|.)

## 4. Theorem 3: the lower bounds for Euclidean balls

*(a)* Let 0 ≤ f ∈ L^p, f ≠ 0. Then f ∈ L^1_loc, and Mf ≥ f almost everywhere by the Lebesgue differentiation theorem. By Theorem 2 and Tonelli's theorem

||Mf||_p^p = ∫_0^∞ p t^{p−1}|{Mf > t}| dt ≥ ∫_0^∞ p t^{p−2} ∫_{{Mf>t}} f dx dt = (p/(p−1)) ∫ f (Mf)^{p−1} dx ≥ (p/(p−1)) ||f||_p^p.

*(b)* Let 0 < |E| < ∞ and 0 < t < 1. Since M1_E ≥ 1 almost everywhere on E, E ⊂ {M1_E > t} up to a null set, and Theorem 2 gives |E| ≤ t|{M1_E > t}|. ∎

## 5. Theorem 3(c), and with it the upper bounds in (a) and (b)

Let K be a centrally symmetric convex body and M = M^K. We write S for the sets a+rK, r > 0, and κ := |K|/(diam K)^n, so |S| = κ(diam S)^n. Let 𝒢 be the class of sets G = A×(0,1)^{n−1}, where A ⊂ (0,1) is a non-empty finite union of disjoint open intervals (G = A for n = 1). For θ ∈ (0,1) and δ > 0 let P_δ := {x ∈ R^n : x_1 ∈ δ(k,k+θ) for some k ∈ Z}. If G ∈ 𝒢, then G∩P_δ ∈ 𝒢 (for small δ it is not empty).

**Lemma 4.** If G ∈ 𝒢, then {M1_G ≥ 1} is contained in \bar G. So |{M1_G ≥ 1}| = |G|.

*Proof.* Let M1_G(x) = 1 (always M1_G ≤ 1). There are S_i = a_i+r_iK ∋ x with |S_i∩G|/|S_i| → 1. So |S_i| ≤ 2|G| for large i, and after passing to a subsequence r_i → r ≥ 0 and a_i → a. If r = 0, then x ∈ \bar G, because S_i meets G and diam S_i → 0. If r > 0, let S = a+rK. Then x ∈ S and |S∩G| = |S|, so the open set int S∖\bar G has measure 0 and is empty, and S, the closure of its interior, lies in \bar G. The last claim follows because |\bar G∖G| = 0 and M1_G ≥ 1 on the open set G. ∎

**Lemma 5.** Let G ∈ 𝒢, 0 < s ≤ 1 and G_δ = G∩P_δ. As δ → 0, |G_δ| → θ|G| and

limsup |{M1_{G_δ} ≥ θs}| ≤ |{M1_G ≥ s}|.

*Proof.* Let G = A×(0,1)^{n−1}, where A has L components. The function 1_{P_δ}−θ depends only on x_1, is periodic with period δ, has mean 0 and is bounded by 1. So its integral over any interval is at most δ in absolute value. If S is convex, then for each x' ∈ (0,1)^{n−1} the set {x_1 ∈ A : (x_1,x') ∈ S} is a union of at most L intervals. Hence

(5.1)  | |S∩G_δ| − θ|S∩G| | ≤ Lδ.

(For S ⊃ G this gives |G_δ| → θ|G|.) Let ε > 0 and dist(x,\bar G) > ε. If x ∈ S and S meets G, then diam S > ε and |S| ≥ κε^n. By (5.1), M1_{G_δ}(x) ≤ θM1_G(x) + Lδ/(κε^n). So

{M1_{G_δ} ≥ θs} ⊂ {x : dist(x,\bar G) ≤ ε} ∪ {M1_G ≥ s − Lδ/(θκε^n)}.

The sets {M1_G ≥ s'}, s' > 0, are bounded: if S contains x and meets G, then |S| ≥ κ dist(x,G)^n, so M1_G(x) ≤ |G|/(κ dist(x,G)^n). Let δ → 0 and then ε → 0. By continuity of the measure from above, the limsup is at most |\bar G ∪ {M1_G ≥ s}| = |{M1_G ≥ s}|, because M1_G ≥ 1 ≥ s on G and |\bar G∖G| = 0. ∎

**Lemma 6.** Let θ ∈ (0,1), N ≥ 1 and τ > 0. There is E ∈ 𝒢 with |{M1_E ≥ θ^k}| ≤ (1+τ)θ^{−k}|E| for k = 0,1,…,N.

*Proof.* Choose ε ∈ (0,1) with ((1+ε)/(1−ε))^N ≤ 1+τ. Let E_0 = (0,1)^n. If E_{j−1} ∈ 𝒢 has been chosen, let E_j = E_{j−1}∩P_δ with δ = δ_j so small that

|E_j| ≥ (1−ε)θ|E_{j−1}|,  |{M1_{E_j} ≥ θ^k}| ≤ (1+ε)|{M1_{E_{j−1}} ≥ θ^{k−1}}| for k = 1,…,j.

This is possible by Lemma 5 with s = θ^{k−1}, since the right sides are at least (1+ε)|E_{j−1}| > 0 and |{M1_{E_{j-1}} ≥ θ^{k-1}}| is finite. Let E = E_N. For 0 ≤ k ≤ N, k steps and Lemma 4 give |{M1_E ≥ θ^k}| ≤ (1+ε)^k|{M1_{E_{N−k}} ≥ 1}| = (1+ε)^k|E_{N−k}| ≤ (1+ε)^k((1−ε)θ)^{−k}|E| ≤ (1+τ)θ^{−k}|E|. ∎

**Sets.** Given t ∈ (0,1), use Lemma 6 with θ = t, N = 1: |{M1_E > t}| ≤ (1+τ)t^{−1}|E|. As τ > 0 is arbitrary, the infimum is at most 1/t.

**L^p.** Let 1 < p < ∞, q = (1+p)/2 ∈ (1,p), and let C be the q-th power of the norm of M on L^q. For E from Lemma 6 let g(t) = |{M1_E > t}|; g(t) = 0 for t ≥ 1. If θ^N ≤ t < 1, choose k ∈ {1,…,N} with θ^k ≤ t < θ^{k−1}; then g(t) ≤ |{M1_E ≥ θ^k}| ≤ (1+τ)θ^{−k}|E| ≤ (1+τ)θ^{−1}t^{−1}|E|. For 0 < t < θ^N, g(t) ≤ Ct^{−q}|E| by Chebyshev's inequality. Hence

||M1_E||_p^p/|E| ≤ ((1+τ)/θ)∫_0^1 p t^{p−2} dt + C∫_0^{θ^N} p t^{p−1−q} dt = ((1+τ)/θ)·p/(p−1) + (Cp/(p−q))θ^{N(p−q)}.

Choose first θ close to 1, then N large, then τ small. The right side is as close to p/(p−1) as we like. So c_K(n,p) ≤ p/(p−1). This proves (c), and with Section 4 also (a) and (b). ∎

### 5.1. Addition (not claimed in the statements file): parallelepipeds

Let v_1,…,v_n be a basis of R^n, let 𝒬 be the family of all parallelepipeds with sides parallel to v_1,…,v_n, and M_𝒬f(x) = sup{⟨f⟩_R : x ∈ R ∈ 𝒬}. By [IJN, Corollary 1], ||M_𝒬f||_p ≥ (p/(p−1))^{1/p}||f||_p for f ≥ 0, and the authors ask whether this constant is the best possible.

**Proposition.** It is, for every n and every p ∈ (1,∞). Moreover inf_E |{M_𝒬1_E > t}|/|E| ≤ 1/t for 0 < t < 1.

*Proof.* By a linear change of variables let v_i = e_i. The strips x_1 ∈ δ(k,k+θ) are not good here, because a thin box inside a strip can leave the unit cube. We use oblique strips, P_δ := {x : x_1+…+x_n ∈ δ(k,k+θ) for some k ∈ Z}, and we replace 𝒢 by the class of non-empty finite unions G of disjoint open convex polytopes C_1,…,C_L ⊂ (0,1)^n; it is stable under G ↦ G∩P_δ. Only three points of the proof above have to be checked.

(i) *Instead of (5.1).* Let R be a box with side lengths a_1,…,a_n and let a_i be the largest. A line parallel to e_i meets every R∩C_l in an interval, and on it 1_{P_δ}−θ is periodic with period δ, has mean 0 and is bounded by 1. So | |R∩G∩P_δ| − θ|R∩G| | ≤ Lδ|R|/a_i. If R contains x with dist(x,\bar G) > ε and meets G, then a_i ≥ ε/√n. Hence M_𝒬1_{G∩P_δ}(x) ≤ θM_𝒬1_G(x) + Lδ√n/ε for these x.

(ii) *Boundedness of {M_𝒬1_G ≥ s'}, s' > 0.* If dist(x_j,[0,1]) = D > 0 and the box R contains x and meets G, then its j-th side I contains x_j and a point of (0,1), so |I∩(0,1)|/|I| ≤ 1/(1+D). So M_𝒬1_G(x) ≤ 1/(1+D).

(iii) *Lemma 4.* Let dist(x,\bar G) > ε, 0 < ε ≤ 1. If x ∉ [0,1]^n, then M_𝒬1_G(x) < 1 by (ii). Let x ∈ [0,1]^n, let R be a box that contains x and meets G, and r = ε/√n. If some a_i > 2, then |R∩G|/|R| ≤ 1/a_i < 1/2. Otherwise R∩(x+[−r,r]^n) does not meet G, and its sides are at least min(a_i,r), so |R∩G|/|R| ≤ 1−(r/2)^n. Hence M_𝒬1_G(x) < 1, and {M_𝒬1_G ≥ 1} ⊂ \bar G.

With these facts Lemmas 4, 5, 6 and the end of the proof hold word for word, since |\bar G∖G| = 0 and M_𝒬 is bounded on L^q for 1 < q < ∞ (it is dominated by the composition of the one-dimensional maximal operators in the n directions). ∎

## 6. A second proof of Theorem 1 (elementary, by reflection)

This proof uses no wave-type identity. It is independent of Section 2 except for Lemma 1.

**Step 1: finite sets.** Let F = {z_1,…,z_N}, d = dist(·,F), and let C_i be the closed Voronoi cell of z_i. On C_i, u = h(·−z_i). Green's formula on the cells shows that ν = Δu on R^n∖F is the surface measure on the common facets C_i∩C_j with the density |z_i−z_j|d^{−n}: on such a facet the outward normal of C_i is e_{ij} = (z_j−z_i)/|z_j−z_i|, and ∇h(a−z_i)·e_{ij} = −(a−z_i)·e_{ij}|a−z_i|^{−n} = −½|z_i−z_j|d(a)^{−n}; the two sides add up.

*Claim.* If y ∉ F and Ω_y = {a : |a−y| < d(a)} is bounded, then ν(Ω_y) = σ_n.

*Proof.* Ω_y is the intersection of the open half-spaces {|a−y| < |a−z_i|}; it is an open convex polytope that contains y, and its closure is {|a−y| ≤ d(a)}. Let D_i = \bar Ω_y∩C_i, a convex polytope with z_i ∉ D_i. We consider only those i for which D_i has interior points; the other D_i meet ∂Ω_y and the facets C_i∩C_j in sets of dimension at most n−2, for the following reason. A point a ∈ ∂Ω_y that lies on only one of the hyperplanes {|·−y| = |·−z_i|} has |a−z_i| < |a−z_j| for j ≠ i, and a point of Ω_y in the relative interior of a facet C_i∩C_j has interior points of D_i and of D_j in every neighbourhood. The field w_i(a) = (a−z_i)|a−z_i|^{−n} is divergence-free on D_i, so its flux through ∂D_i is 0. The boundary of D_i consists of parts of the facets C_i∩C_j, where the outward flux density is ½|z_i−z_j|d^{−n}, and of T_i := D_i∩{|a−y| = |a−z_i|}, where the outward normal is N = (z_i−y)/|z_i−y| and w_i·N = −½|z_i−y||a−z_i|^{−n}. On T_i the field w_y(a) = (a−y)|a−y|^{−n} has w_y·N = +½|z_i−y||a−y|^{−n}, which is −w_i·N. So the flux of w_y through T_i is the sum over j of the integrals of ½|z_i−z_j|d^{−n} over \bar Ω_y∩C_i∩C_j. Sum over i: the sets T_i cover ∂Ω_y up to a set of dimension n−2, every facet is counted twice, and the flux of w_y through ∂Ω_y is σ_n. The boundary ∂Ω_y carries no ν-mass: a point of ∂Ω_y∩C_i∩C_j lies on the bisector of y and z_i and on the bisector of y and z_j, and these are different hyperplanes because z_i ≠ z_j. ∎

(In words: a ray from z_i that enters Ω_y∩C_i enters through the bisector of y and z_i and leaves through a facet of C_i; the first kind of face is seen from z_i and from y under the same solid angle.)

**Step 2: bounded open U.** Let F = R^n∖U, U ⊂ B(0,R), and let F_k ⊂ F∩\bar B(0,R) be finite sets such that every point of F∩\bar B(0,R) is at distance less than 1/k from F_k. Let d_k = dist(·,F_k), and u_k, ν_k as in Step 1. For x ∈ U a nearest point of F lies in \bar U, so d ≤ d_k ≤ d+1/k on U. Let φ ∈ C_c^∞(U), Q = supp φ, η = min_Q d and k > 4/η. If y ∈ Q and |a−y| < d_k(a), then a ∈ U: otherwise the segment [y,a], which lies in the convex set {a' : |a'−y| < d_k(a')}, contains a point a' ∈ ∂U ⊂ F∩\bar B(0,R), and η ≤ |a'−y| < d_k(a') < 1/k, a contradiction. Moreover η ≤ d_k(y) ≤ 2d_k(a), so d(a) ≥ η/2−1/k ≥ η/4. So these a lie in the compact set Q' = {a : d(a) ≥ η/4} ⊂ U. In particular the sets Ω_y for F_k are bounded, and Step 1 and Fubini's theorem give σ_n∫φ = ∫v_k dν_k with v_k(a) = ∫_{B(a,d_k(a))}φ, supp v_k ⊂ Q'. As k → ∞, v_k → v uniformly, u_k → u locally uniformly in U, so ν_k → ν weakly, and ν_k(Q') is bounded. Hence σ_n∫φ = ∫v dν, which is (2.1). ∎

## 7. Addition (not claimed in the statements file): strict inequality, no extremizers

**Theorem 7.** Let 0 ≤ f ∈ L^1_loc and t > 0 with 0 < |{Mf > t}| < ∞. Then ∫_{{Mf>t}} f < t|{Mf > t}|. Consequently, for Euclidean balls the infima in Theorem 3(a) and (b) are not attained. (M is the maximal function over Euclidean balls, n ≥ 1.)

*Step 1: a second identity.* Let U be open with D_0 = sup_U d < ∞ and λ = d^nν = (n−1)da − dΔd ≥ 0. Then, for almost every y ∈ U,

(7.1)  λ(Ω_y) = 2n|Ω_y|.

Proof. With the notation of Proposition 2 and φ ∈ C_c^∞(U), the equation (2.2) gives ∂_ρ(ρ∂_ρV − nV) = ρ∂_ρ²V − (n−1)∂_ρV = ρ·ρ^{n−1}∂_ρA = div_a(ρ∇_aV). As in the proof of Proposition 2, for 0 < s ≤ 1 let

k_s(a) := [ρ∂_ρV − nV](a,sd) + s∇d·[ρ∇_aV](a,sd),

so ∂_sk_s = div(d·[ρ∇_aV](a,sd)) and ∫_U k_s da does not depend on s. As s → 0 it tends to 0. So 0 = ∫_Uk_1 = ∫_U(d∇d·∇v − nv) da, because ∇d·∇v = ∇d·∇_aV+∂_ρV at ρ = d(a). Since ½Δ(d²) = 1+dΔd, integration by parts gives ∫_U v d(n+1+dΔd) = 0, that is ∫_U v dλ = 2n∫_U v da. Fubini's theorem gives (7.1) as in Corollary 3. ∎

*Step 2: a representing measure with full support.* Let 0 < ε ≤ D_0^{−n} and μ := (ν − ελ + 2nε da)/σ_n. By Corollary 3 and (7.1), μ(Ω_y) = 1 for almost every y ∈ U. Since ν − ελ = (d^{−n}−ε)λ ≥ 0, we have μ ≥ (2nε/σ_n)da on U.

Now let U = {Mf > t}, φ = (f−t)1_U ∈ L^1 (Theorem 2) and v(a) = ∫_{B(a,d(a))}φ. As in Section 3, v ≤ 0 on U, and ∫_U(f−t) = ∫_Uv dμ. If the left side is 0, then v = 0 almost everywhere on U, and, since v is continuous, everywhere on U.

*Step 3: v = 0 on U implies φ = 0.* Let φ ∈ L^1(U), extended by 0, V(a,ρ) = ∫_{B(a,ρ)}φ and Γ = {(a,ρ) : a ∈ U, 0 < ρ < d(a)}. Let P = ∂_ρ² − ((n−1)/ρ)∂_ρ − Δ_a and let P*w = ∂_ρ²w + ∂_ρ(((n−1)/ρ)w) − Δ_aw be its formal adjoint. Let w ∈ C_c^∞(R^n×(0,∞)).

First let φ ∈ C_c^∞(U). By (2.2), PV = 0. We have wPV − VP*w = ∂_ρ(wV_ρ − w_ρV − ((n−1)/ρ)wV) − div_a(w∇_aV − V∇_aw). We integrate this over Γ, the region under the graph of the Lipschitz function d (w = 0 near ρ = 0). Since ∇d·∇v = ∇d·∇_aV+V_ρ at ρ = d(a),

(7.2)  −∫_Γ V P*w = ∫_U [ w̃ ∇d·∇v − v( w_ρ + ((n−1)/d)w + ∇d·∇_aw )(a,d(a)) ] da,  w̃(a) := w(a,d(a)).

The function w̃ is Lipschitz with compact support in U, and Δd is a Radon measure on U, so ∫w̃∇d·∇v da = −∫v w̃ d(Δd) − ∫v∇w̃·∇d da. So the right side of (7.2) is an integral of v against a finite signed measure with compact support in U that depends only on w and U. Both sides are continuous in φ for the norm of L^1, since |V| ≤ ||φ||_1. Therefore (7.2), in this form, holds for all φ ∈ L^1(U).

If v = 0, then ∫_ΓVP*w = 0 for all w. So Ṽ := V1_Γ, a bounded function that vanishes for ρ > D_0, satisfies PṼ = 0 in the sense of distributions in R^n×(0,∞). The equation is invariant under translations in a. Moreover, Ṽ is continuous in ρ for fixed a, because V = v = 0 at ρ = d(a). For η ∈ C_c^∞(R^n) the convolution g = Ṽ*_aη is therefore a solution that is smooth in a, and all its derivatives in a are continuous. By the equation, ∂_ρ(ρ^{1−n}∂_ρg) = ρ^{1−n}Δ_ag, so g is of class C² in (a,ρ). Fix (a_0,ρ_0) and for ρ_0 ≤ ρ ≤ D_0+1 let e(ρ) be the integral of g_ρ²+|∇_ag|² over B(a_0,ρ−ρ_0). Then

e'(ρ) = ∫_{∂B(a_0,ρ−ρ_0)} (g_ρ²+|∇_ag|²+2g_ρ∂_Ng) dσ + (2(n−1)/ρ)∫_{B(a_0,ρ−ρ_0)} g_ρ² da ≥ 0

for ρ_0 < ρ < D_0+1, and e(D_0+1) = 0. So e = 0, g is constant on the cone |a−a_0| < ρ−ρ_0, ρ < D_0+1, and equal to 0 there because it vanishes for ρ > D_0; hence g(a_0,ρ_0) = 0. As η, a_0, ρ_0 are arbitrary, V = 0 on Γ, and φ(a) = lim_{ρ→0}V(a,ρ)/|B(a,ρ)| = 0 for almost every a ∈ U. ∎

*Step 4: conclusion.* If equality holds in Theorem 2 for a set U = {Mf > t} with 0 < |U| < ∞, then f = t almost everywhere on U by Steps 2 and 3, and f ≤ Mf ≤ t almost everywhere outside U. So f ≤ t almost everywhere, Mf ≤ t everywhere and U = ∅, a contradiction. For (b) apply this to f = 1_E: {M1_E > t} has positive and finite measure for 0 < t < 1. For (a): if 0 ≤ f ∈ L^p, f ≠ 0, then 0 < |{Mf > t}| < ∞ for 0 < t < ||Mf||_∞, so the first inequality in Section 4 is strict. ∎

## 8. Checks

*Special cases.* n = 1: Theorem 1 is trivial (each component is a ball that touches the complement), and the proof gives this measure. U a ball, a square, a punctured disc: see the formulas in Section 2. U = R^n∖{0}, n ≥ 2: d = |x| is unbounded, ν = 0, and the identity fails; so the hypothesis sup_U d < ∞ (here: U bounded) cannot be dropped completely. U a half-space {x_n > 0}: d is unbounded, but the identity holds; for y = (0,…,0,1), and by scaling and translation for all y, ν(Ω_y) = (n−1)|B^{n−1}|∫_{1/2}^∞ s^{−n}(2s−1)^{(n−1)/2} ds = σ_n, where |B^{n−1}| is the volume of the unit ball of R^{n−1}.

*Numerics* (`code_blind_A/`, one process, `nice -n 10`; evidence only, not used in the proofs).
- `check_thm1.py`: ν(Ω_y)/σ_n for random finite sets F in dimensions 2, 3, 4, 5: 1.00000 in dimension 2 (quadrature); in dimensions 3–5 (random directions) all 16 values are within 2.5 standard errors of 1, the standard error being about 0.002. Square, unit ball (n = 2, 3, 5) and punctured disc with the explicit measures: 1 up to the quadrature error (at most 0.0006 for the square near its boundary, 10^{−6} for the others).
- `check_thm2_3.cpp`: for sums of point masses in the plane μ(U)/(t|U|) ≤ 1 in 155 configurations; for lattice patches with 7, 19, 37, 91, 241 points the ratio increases (0.45, 0.57, 0.64, 0.74, 0.82). For the sets of Lemma 6 in dimension 1, |{M1_E ≥ θ^k}|θ^k/|E| lies between 1.000 and 1.017, and ||M1_E||_p^p/|E| approaches p/(p−1) as N → ∞, θ → 1 as predicted.
- `check_extra.py`: λ(Ω_y)/(2n|Ω_y|) for random finite sets, see (7.1): 1.0000 in dimension 2 (quadrature), between 0.992 and 1.005 in dimensions 3 and 4 (random directions, error bars not computed); Theorem 3(b) for discs in the plane and t = ½, unit square with strips of period 1/8, 1/16, 1/32: 2.285, 2.148, 2.076, so the ratio decreases to 2.
- `check_strong.cpp`: Section 5.1 in the plane, t = ½, all rectangles with sides parallel to the axes: oblique strips of period 1/4, 1/8, 1/16 give 2.402, 2.202, 2.101; strips parallel to an axis give about 5.

## 9. Literature

Searched 01:37–01:39 PT, after the proofs had been written down: web search (nine queries), the arXiv interface (nine queries, newest first) and the listing of classical analysis on a second preprint server. No text from a copy of this repository appeared.

- **n = 1.** A. K. Lerner, *Some remarks on the Fefferman–Stein inequality*, J. Anal. Math. 112 (2010), Section 4: ||Mf||_p ≥ (p/(p−1))^{1/p}||f||_p on R, by the rising sun lemma. (Read on the author's page.)
- **All n, not sharp for balls.** [IJN] P. Ivanisvili, B. Jaye, F. Nazarov, *Lower bounds for uncentered maximal functions in any dimension*, Int. Math. Res. Not. 2017, no. 8, 2464–2479, arXiv:1602.05895. Theorem 1: for every centrally symmetric convex body some constant A(p,n) > 1; the proof for the uncentered operator gives (1+1/((p−1)B(n)))^{1/p} with the Besicovitch constant B(n), and "we do not know what the true dependence should be". Corollary 1: the constant (p/(p−1))^{1/p} for the family of all parallelepipeds with parallel sides; the question whether it is the best possible is asked there (see Section 5.1).
- *Lower bounds for uncentered maximal functions on metric measure space*, arXiv:2210.00526: general measures, again with covering constants, for example (1+1/(5(p−1)))^{1/p} for measures in the plane.
- arXiv:2609.07880 studies the supremum, not the infimum, of |{M1_E > α}|/|E| for Euclidean balls. arXiv:2610.10247 studies upper bounds.
- **The measure ν.** That d^{2−n} (or −log d) is subharmonic is elementary. The analogous measure for the distance to the farthest point has been studied, also with solid angles for polytopes: R. S. Laugesen, I. E. Pritsker, Canad. Math. Bull. 46 (2003), 373–387; S. J. Gardiner, I. Netuka, J. Anal. Math. 101 (2007), 163–177. I found no source for ν(Ω_y) = σ_n, for Theorem 1 or for Theorem 2 in dimension n ≥ 2.

**Verdict:** for n ≥ 2 I found neither the sharp constant for Euclidean balls nor Theorems 1 and 2 in the literature. They are new as far as I can tell. For n = 1 the lower bound in Theorem 3(a) is Lerner's.

## 10. What a second reader should check first

1. The identity ∂_sf_s = div X_s and the compact support (D3) in the proof of Proposition 2, and |∇d| = 1 in its last step.
2. The sign in Lemma 1: u is a supremum of harmonic functions, so Δu ≥ 0, and ∇u = −d^{1−n}∇d.
3. In Lemma 5, the order of the limits (δ → 0 first, then ε → 0).
4. In Section 7, that the right side of (7.2) depends on φ only through v.

## Files

`code_blind_A/`: `check_thm1.py` (with `check_thm1_lib.py`), `check_thm2_3.cpp`, `check_extra.py`, `check_strong.cpp`, each with its output in a file `.out`.
