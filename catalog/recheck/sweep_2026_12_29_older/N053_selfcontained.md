Curated by Paata Ivanisvili

# N053: if T_K, K(z) = z̄/z², is bounded on L²(μ) and μ is AD-regular of dimension 1, then μ is uniformly rectifiable

Self-contained text for auditors, 29 December 2026 (searcher B, with Part I by searcher E), **version 3 (20:35 PT)**. It is the proof of `notes_O.md`, Part III, second version, with the details written out. **Status: the shorter text was derived again by the coordinator and by three hostile readers, no gap. Version 1 of this longer text was read line by line by one of them (searcher C, 20:25 PT): no error; and it was derived again completely by a fourth hostile reader, who had never seen the problem (20:33 PT): valid, no gap, both endings. The additions of these two readers are entered in versions 2 and 3; the steps of the proof and their order are the same in all versions. Not audited by the project.** Everything that is not listed in 0.3 or in Part III, list 1, is proved here.

Paragraphs marked with ★ are used only for the second proof of Section 8 (Brownian motion). A reader who wants the shortest way can omit them.

Four letters have two meanings each: K (the kernel K(z); constants), n (the unit vector in ⟨n,·⟩; the integers n_j^i), k (a running index; the number of the points ζ_j), R (a radius; the functions R^F, R_+^F and R in Part II). The context separates them.

## 0. Statement, conventions, quoted results

**0.1. Conventions.** ∂ = ∂_z, ∂̄ = ∂_{z̄}, dA = area, B(z,r) = open disc, Ĉ = ℂ∪{∞}. A measure ν on ℂ is AD-regular (with constant C_0) if C_0^{−1}r ≤ ν(B(x,r)) ≤ C_0r for all x ∈ supp ν and 0 < r ≤ diam supp ν (all r > 0 if the support is unbounded). If the support is unbounded, then ν(B(z,r)) ≤ 2C_0r for all z ∈ ℂ, r > 0. Let ν be AD-regular with unbounded support E. Put
 C_ν(z) = ∫[1/(z−w)+1_{|w|>1}/w]dν(w), u_ν(z) = ∫[K(z−w)+1_{|w|>1}K(w)]dν(w).
The integrals converge absolutely for almost all z, and locally uniformly off E, because the brackets are O(|w|^{−2}) for |w| → ∞. As distributions ∂̄C_ν = πν, ∂̄u_ν = −∂C_ν. ν *has constant densities of all orders* if there are numbers λ, γ_1, γ_2, … such that with u = u_ν−λ, C = C_ν, γ(t) = Σ_{m≥1}γ_mt^m
 (0.1) ∂̄(t u e^{tC})+∂(e^{tC}) = tγ(t)∂̄(e^{tC})
as formal power series in t, whose coefficients are distributions on ℂ. (They make sense, because C, u ∈ L^p_loc(ℂ) for all p < ∞, see (0.3).) A set is *purely unrectifiable* if it meets every rectifiable curve in a set of length 0; for uniform rectifiability see David and Semmes. *λ and γ are determined by ν:* if (0.1) also holds with λ̃ and γ̃, subtract the two equations. This gives (γ̃(t)−γ(t)−λ+λ̃)∂̄(e^{tC}) = 0, and the first coefficient of ∂̄(e^{tC}) = πtν+… is not 0. So γ̃−γ is the constant λ−λ̃; it is 0, because both series vanish at t = 0.

**0.2. Results.**
> **Theorem Y.** Let ν be AD-regular with unbounded support and with constant densities of all orders. Then γ is not an entire function.
>
> **Corollary (answer to N053: no).** Let μ be AD-regular of dimension 1 in ℂ and let T_K be bounded on L²(μ). Then μ is uniformly rectifiable. In particular there is no AD-regular μ with purely unrectifiable support for which T_K is bounded on L²(μ).
>
> **Corollary (classification).** The only AD-regular measures with unbounded support that have constant densities of all orders are the constant multiples of length on a line.

*Proof of the corollary.* Suppose that μ is not uniformly rectifiable. By (F) there is a blow-up limit ν of μ with constant densities of all orders whose support is not contained in a line; ν is AD-regular with unbounded support. By (G) γ is meromorphic in ℂ, and it has no pole, because otherwise supp ν would be a line. So γ is entire, against Theorem Y. Finally, uniformly rectifiable measures are rectifiable, and an AD-regular measure with purely unrectifiable support is not. ∎
*Proof of the classification.* Let ν be such a measure. By (G) γ is meromorphic in ℂ; by Theorem Y it is not entire, so it has a pole; by (G) ν is a constant multiple of length on a line. Conversely, by (L) these measures have constant densities of all orders. ∎

**0.3. Quoted from the sheet N053** (exact statements). (F), (G), (I) and (J) passed a hostile audit ((F) with two small fixes in its proof, entered as errata) and a blind reconstruction (the last sentence of (G), "a pole forces a line", with hints); see `targets/ad-regular-zbar-kernel-3/AUDIT.md`. (U) and (L) stand on the sheet inside the text; short proofs are given here.
- **(F)** *Let μ be AD-regular and let T_K be bounded on L²(μ). If μ is not uniformly rectifiable, then μ has a blow-up limit that has constant densities of all orders and whose support is not contained in a line.* (Blow-up limit: weak limit of A ↦ s_i^{−1}μ(x_i+s_iA), x_i ∈ supp μ, s_i/diam(supp μ) → 0. Blow-up limits of AD-regular measures are AD-regular with unbounded support; this is on the sheet, too, and the proof is that of Lemma 0.)
- **(G)** *Let ν be AD-regular with unbounded support and with constant densities of all orders. Then the power series γ converges near 0 and extends to a meromorphic function in ℂ. If this function has a pole, then ν is a constant multiple of length on a line.*
- **(I)** (Corollary I(b)) *Let ν be as in (G). If some weak limit of measures A ↦ r_i^{−1}ν(x_i+r_iA), x_i ∈ supp ν, r_i > 0, is a multiple of length on a line, then ν itself is a multiple of length on a line. This is so if some rectifiable curve meets supp ν in a set of positive length.*
- **(U)** *If ν is as in (G), then |u| ≤ A off supp ν, where A depends only on the AD-constant.* (★ only. Short proof: on B(x,2r), x ∈ supp ν, let c be the mean of C. The coefficient of t² in (0.1) gives ∂̄(u(C−c))+½∂((C−c)²) = 0. Test this with a cut-off φ of B(x,r); C−c and u−u_0, u_0 the mean of u, have bounded L² means on B(x,2r); so |u_0|π∫φdν ≤ Kr, and ∫φdν ≥ r/K, hence |u_0| ≤ K. As |∇u| ≤ K/dist(z,supp ν) off the support, u is bounded there.)
- **(J)** *If in (G) γ has no pole, then γ is an entire function of exponential type: |γ(t)| ≤ e^{A(1+|t|)}.* (By (1) below γ = −N_b/D_b is a quotient of two entire functions of exponential type. D_b ≢ 0, because D_b′(0) = ∫_bC dz = 2πi·ν(int b) ≠ 0 for a Jordan polygon b around a point of E. And a quotient of two entire functions of exponential type that is entire is of exponential type: its Nevanlinna characteristic T(r,γ) is O(r), and log max_{|t|=r}|γ| ≤ 3T(2r,γ).)
- **(L)** *For length of density D on a line of direction e^{iα}: tγ(t) = e^{−2iα}(s cot s−1), s = πDe^{−iα}t.* So this γ has poles. (For the real axis: C = c_0∓πiD, u = ∓πiD for ±Im z > 0, and (0.1) says that the jumps satisfy [tue^{tC}]−[e^{tC}] = tγ[e^{tC}], that is −2is cos s+2i sin s = −2i sin s·tγ. A rotation gives the general case.)

**From here on ν is as in Theorem Y, E = supp ν, X = ℂ∖E, C = C_ν, u = u_ν−λ, δ(z) = dist(z,E), and we suppose that γ is entire.** The aim is a contradiction. "K" also denotes constants that depend only on C_0.

---

# Part I. Setting, compactness, lifts

## I.0. Setting

**(a) The support.** *E is purely unrectifiable:* otherwise ν is a multiple of length on a line by (I), and γ has poles by (L). E is closed, and 𝓗¹(E∩B(0,R)) < ∞ by AD-regularity; so E has area 0. *E is totally disconnected:* otherwise a component of E∩B̄(x,R), for some x, R, has more than one point (boundary bumping); it is a continuum of finite length, so it contains a rectifiable arc, a contradiction. In the same way E∪{∞} is totally disconnected. Hence:
 (a1) X is connected (the complement in Ĉ of a compact totally disconnected set is connected);
 (a2) for e ∈ E and every neighbourhood U of e there is a Jordan domain D (interior of a Jordan polygon) with e ∈ D, D̄ ⊂ U, ∂D∩E = ∅. (Take B̄(e,ρ) ⊂ U. The compact set E∩B̄(e,ρ) has a relatively open and closed subset S with e ∈ S ⊂ B(e,ρ/2). Take a tiling by regular hexagons of a diameter smaller than ½dist(S,E∖S) and ρ/8. The closed hexagons that meet S form a set whose boundary does not meet E. As three hexagons meet at every vertex, this boundary consists of disjoint Jordan polygons; one of them surrounds e.)

*Remark (of the second reader): Theorem Y does not need (F), (G) or (I); they are needed for the corollaries only.* (I) is used in the whole text only for the first sentence of (a), and this sentence can be proved directly. Suppose that a rectifiable curve Γ meets E in positive length. ν and 𝓗¹|_E are comparable. At 𝓗¹-almost every x ∈ E∩Γ the set E∖Γ has density 0 and Γ has a tangent; so every weak limit ν′ of ν_{x,r}, r → 0 (notation of (b)), is carried by a line. Let y ∈ supp ν′ be a point of density of supp ν′ in this line and a Lebesgue point of the density of ν′. Every weak limit of ν′_{y,r}, r → 0, is a multiple of length on this line. By Lemma 0 it satisfies (0.1) with the same γ, and by (L) and the uniqueness in 0.1 γ has poles, a contradiction. *There is no circle:* of Lemma 0 only one part is used here, namely that weak limits satisfy (0.1) with the same γ; the proof of this part uses AD-regularity and that supp ν′ has area 0, but not (a). The same argument applies to every ν′ ∈ 𝒦.

**(b) Blow-ups.** For x ∈ E, r > 0 let ν_{x,r}(A) = r^{−1}ν(x+rA). Let 𝒦 be the set of all weak limits of sequences ν_{x_k,r_k}, x_k ∈ E, r_k ∈ (0,∞).
**Lemma 0.** *Every ν′ ∈ 𝒦 is AD-regular with unbounded support and has constant densities of all orders with the same γ. So (a) holds for ν′. 𝒦 is compact, and ν′_{x,r} ∈ 𝒦 for x ∈ supp ν′. If ν_k → ν′ (ν_k ∈ 𝒦 or ν_k = ν_{x_k,r_k}), then the limits of points of supp ν_k lie in supp ν′, every point of supp ν′ is such a limit, and, if z_k → ζ ∉ supp ν′,*
 (0.2) C_{ν_k}−C_{ν_k}(z_k) → C_{ν′}−C_{ν′}(ζ) *and C_{ν_k}′ → C_{ν′}′, uniformly on compact subsets of ℂ∖supp ν′.*
*Proof.* Splitting the integrals at |w−x| = 2r one gets for z, z′ ∈ B(x,r)∖E, x ∈ E,
 (0.3) |C(z)−C(z′)|+|u(z)−u(z′)| ≤ K(1+log⁺(r/δ(z))+log⁺(r/δ(z′))),
and the set {z ∈ B(x,r): δ(z) < σr} has area ≤ Kσr² (cover it by K/σ discs of radius 2σr). So C, u ∈ L^p_loc for all p < ∞, with bounds that are uniform under rescaling. There are constants a, b (depending on x, r) with C_{ν_{x,r}}(z) = C_ν(x+rz)+a, u_{ν_{x,r}}(z) = u_ν(x+rz)+b. Insert x+rz in (0.1) and multiply by e^{ta}: ν_{x,r} satisfies (0.1) with λ+b in place of λ and the same γ. Let ν_k → ν′. The inequalities of AD-regularity pass to the limit (the constant may change by a factor), and with them the two statements on the supports. By a diagonal sequence every limit of elements of 𝒦 is a limit of measures ν_{x_k,r_k}; so the factor occurs only once, and all ν′ ∈ 𝒦 have the same constant. Moreover, since ν_k({R/K < |w−x_k| < R}) ≥ R/K for all R and x_k ∈ supp ν_k, supp ν′ is unbounded. (0.2) holds because (z−w)^{−1}−(z_k−w)^{−1} = O(|w|^{−2}) for |w| → ∞, uniformly for z in compact sets. In the same way u_{ν_k} converges off supp ν′ up to additive constants. By (0.3) there are constants c_k, d_k such that C_{ν_k}−c_k → C_{ν′} and u_{ν_k}−d_k → u_{ν′} also in L^p_loc(ℂ), for all p < ∞. The coefficient of t² in (0.1) is ∂̄(uC)+½∂(C²) = 0; because of ∂̄u+∂C = 0 this identity does not change if a constant is subtracted from C. So (λ_k−d_k)πν_k = ∂̄((u_{ν_k}−d_k)(C_{ν_k}−c_k))+½∂((C_{ν_k}−c_k)²) converges as a distribution, and the numbers λ_k−d_k converge, because ν′ ≠ 0. Hence all coefficients of (0.1), written with C_{ν_k}−c_k and (u_{ν_k}−d_k)−(λ_k−d_k), converge. So ν′ satisfies (0.1) with the same γ. As γ is entire, (a) applies to ν′. Compactness and invariance follow by diagonal sequences. ∎
*So every ν′ ∈ 𝒦 satisfies all assumptions made on ν, and everything that is proved below for ν (Steps 1, 2, Sections 0 and 1 of Part II) holds for ν′.* (The proof of Step 1(a), applied to a sequence ν_k ∈ 𝒦, even gives one constant c_0 for all ν′ ∈ 𝒦. This is not needed.)

**(c) The law for curves.** By the coefficient of t in (0.1), ∂̄u = −∂C. So off E the function −u−z̄C′ is holomorphic, and
 dg := −(u+z̄C′)dz
defines a single-valued holomorphic function g on X: for closed curves b in X ∫_bdg = −∫_b(u dz+z̄dC) = −∫_b(u dz−C dz̄) = 0, because u dz−C dz̄ is closed on ℂ in the sense of distributions. (A form with coefficients in L¹_loc(ℂ) that is closed on ℂ and smooth near b has the period 0 over b: its mollifications are closed on ℂ, hence exact, and converge uniformly on b.)
(0.1) says that t(u−γ(t))e^{tC}dz−e^{tC}dz̄ is closed on ℂ, for every power of t. As tue^{tC}dz−e^{tC}dz̄ = −te^{tC}dg−d(z̄e^{tC}) off E, one gets for all closed curves b in X (and for cycles)
 (1) N_b(t) = −γ(t)D_b(t), D_b(t) := ∫_be^{tC}dz, N_b(t) := ∫_be^{tC}dg,
first for every power of t, hence for all t ∈ ℂ, since D_b, N_b, γ are entire. A *branch* is a germ f of C^{−1} with values in X at a point w with C′(f(w)) ≠ 0. From C′(f)f′ = 1 we get
 (2) (g∘f)′ = −u(f)f′−f̄.
*Critical points* are the zeros of C′ in X; Σ is the set of the critical values C(z_*). C is not constant on X (otherwise πν = ∂̄C = 0, as E has area 0), so there are at most countably many critical points, and they are isolated in X.

## Step 1 (compactness)

**(a)** *There is c_0 > 0 with ∫_σ|C′||dz| ≥ c_0 for all z ∈ X and all paths σ from z to the circle |w−z| = δ(z)/4.*
*Proof.* The integral does not change if ν is replaced by ν_{x,r} and z, σ by their images. If there is no c_0, there are z_k, σ_k with integrals → 0; take x_k ∈ E nearest to z_k and r_k = δ(z_k) and rescale: now 0 ∈ supp ν_k, dist(z_k,supp ν_k) = 1 = |z_k|. For a subsequence ν_k → ν′ ∈ 𝒦, z_k → ζ, dist(ζ,supp ν′) = 1, and C_k′ → C_{ν′}′ uniformly on B̄(ζ,⅓). A path from z_k to |w−z_k| = ¼ meets all circles |w−z_k| = ϱ < ¼. So ∫_0^{1/4}min_{|w−z_k|=ϱ}|C_k′|dϱ ≤ ∫_{σ_k}|C_k′||dz| → 0. In the limit C_{ν′}′ has a zero on every circle |w−ζ| = ϱ, 0 < ϱ < ¼. So C_{ν′}′ ≡ 0 on ℂ∖supp ν′, which is connected by (a1). So C_{ν′} is constant almost everywhere and πν′ = ∂̄C_{ν′} = 0, a contradiction. ∎
(All scales r ∈ (0,∞) occur here, since z may be far away from E. This is where the unbounded support is used.)

**★(b)** *There are c_1, c_2 > 0: if Z is planar Brownian motion from z ∈ X and T its exit time from B(z,δ(z)/4), then ∫_0^T|C′(Z_θ)|²dθ ≥ c_1 with probability ≥ c_2.*
*Proof.* Again the statement is invariant under rescaling. Otherwise take z_k with failure for c_1 = c_2 = 1/k, normalise as in (a), and write Z = z_k+W with one Brownian motion W and T the exit time of W from B(0,¼). Then ∫_0^T|C_k′(z_k+W)|²dθ → ∫_0^T|C_{ν′}′(ζ+W)|²dθ, and the limit is almost surely positive, since C_{ν′}′ ≢ 0 has isolated zeros. So for some c > 0 and all large k the integral is ≥ c with probability ≥ ½, a contradiction. ∎

## Step 2 (lifts)

The *flat length* of a path κ in X is ∫_κ|C′||dz|, the length of C∘κ. (A path is a rectifiable path or a lift of a segment; for a lift the flat length is the length of its image under C.) For Q ⊂ X and L ≥ 0 let Q_L be the set of all points of X that can be joined to Q by a path of flat length ≤ L.

**(a1)** *If Q ⊂ X is compact, then the closure of Q_L is a compact subset of X.* Proof. A path of flat length ≤ L from Q passes successively through discs B(z_j,δ(z_j)/4) with |z_{j+1}−z_j| = δ(z_j)/4; by Step 1(a) there are at most 1+L/c_0 of them. In each step δ changes at most by the factors ¾, 5/4. So the points of the path stay in a bounded set, at a distance ≥ c(Q,L) > 0 from E. ∎ *So Q_L contains only finitely many critical points.*

**(a2) Lifting.** *Let z_0 ∈ X, |e| = 1, 0 < l ≤ ∞, κ(x) = C(z_0)+ex for 0 ≤ x < l (a segment or a ray). There is a continuous ℓ: [0,l) → X with ℓ(0) = z_0 and C∘ℓ = κ (a lift). If a lift ℓ from z_0 meets no critical point, it is the only one, and it is given by the continuation along κ of the branch f with f(κ(0)) = z_0. If C−C(z_0) has a zero of order m at z_0, exactly m different lifts start at z_0 for small x.*
*Proof.* Near a point z_* where C−C(z_*) has a zero of order m ≥ 1 there is a conformal coordinate τ with C−C(z_*) = eτ^m. So a ray in the direction e from C(z_*) has exactly m lifts near z_* that start at z_*, given by τ^m = x. So a lift can be started at every point. Let ℓ be a lift on a maximal interval [0,l′), and suppose that l′ < l. The flat length of ℓ on [0,x] is x; so ℓ stays in {z_0}_{l′}, a set whose closure is a compact subset of X. The set of the limit points of ℓ(x) for x → l′ is a connected subset of X on which C = κ(l′). Since C is not constant, C^{−1}(κ(l′)) is discrete, so this set is one point z_*. So ℓ extends continuously to l′, and by the first remark beyond l′, a contradiction. Uniqueness: where C′ ≠ 0, C is a local homeomorphism; so the set on which two lifts from z_0 agree is open and closed in [0,l), if one of them meets no critical point. ∎

**★(b) Brownian paths.** *Let f be a branch at η_0 and η planar Brownian motion from η_0. Almost surely f continues along the whole path η_s, 0 ≤ s < ∞, and f(η_s) converges to a point of E for s → ∞.*
*Proof.* Let Z be Brownian motion from f(η_0) and T_E its hitting time of E. T_E < ∞ almost surely, because E has positive logarithmic capacity (ν has linear growth). Let T_0 = 0 and T_{j+1} be the first time after T_j with |Z−Z_{T_j}| = δ(Z_{T_j})/4. By continuity T_j ↑ T_E. By Step 1(b), the strong Markov property and the conditional Borel–Cantelli lemma infinitely many of the integrals ∫_{T_j}^{T_{j+1}}|C′(Z)|²dθ are ≥ c_1. So the clock s(θ) = ∫_0^θ|C′(Z)|²dθ′ tends to ∞ for θ → T_E, and by conformal invariance C(Z), with the clock s, is a planar Brownian motion η̃_s defined for all 0 ≤ s < ∞. Z does not meet the countable set of critical points; so Z is the lift of η̃ given by the continuation of f, and it converges to Z_{T_E} ∈ E. The event in the statement depends only on the path, and it has probability 1 for η̃; so it has probability 1 for every Brownian motion from η_0. ∎

**★(c) Common good times.** z ∈ X is *ε-good* if |C′(z)|δ(z) ≥ ε. *Let f_1,…,f_q be branches at η_0, η as in (b), and ε² < c_1c_2/q. Almost surely there are s_n → ∞ such that all points f_i(η_{s_n}) are ε-good.*
*Proof.* We have |C′| ≤ A_1/δ on X. Fix i and use Z, T_j of (b) for f_i. Let X_j be the growth of the clock in [T_j,T_{j+1}] and Y_j the part of it that comes from times at which Z is not ε-good, 𝓕_j the past of T_j, δ_j = δ(Z_{T_j}). By Step 1(b) E[X_j|𝓕_j] ≥ c_1c_2. As δ(Z) ≥ ¾δ_j in [T_j,T_{j+1}], E[Y_j|𝓕_j] ≤ (4ε/3δ_j)²E[T_{j+1}−T_j|𝓕_j] = (4ε/3δ_j)²δ_j²/32 ≤ ε². The conditional second moments of X_j, Y_j are bounded, since X_j ≤ (4A_1/3δ_j)²(T_{j+1}−T_j). By the law of large numbers for martingale differences liminf n^{−1}Σ_{j<n}X_j ≥ c_1c_2, limsup n^{−1}Σ_{j<n}Y_j ≤ ε², and X_n = o(n). So the set of the times s at which f_i(η_s) is not ε-good has upper density ≤ ε²/(c_1c_2) < 1/q. The clock s is that of η, the same for all i. So the union of these q sets has upper density < 1. ∎

**★(d)** *If z = f(η) is ε-good, then |f^{(k)}(η)| ≤ C(k,ε)δ(z) for k ≥ 1.* Proof. ψ(ζ) = C(z+δ(z)ζ)−C(z) satisfies |ψ′| ≤ 2A_1 for |ζ| ≤ ½ and |ψ′(0)| ≥ ε. So ψ^{−1} is holomorphic on a disc of radius ϱ(ε,A_1) with values in |ζ| ≤ ½, and f(η+w) = z+δ(z)ψ^{−1}(w). Use Cauchy's estimates. ∎

## ★Step 3 (main lemma)

*Let f_1,…,f_q be branches at w_1, N_i real numbers, Q_i polynomials, and suppose that near w_1*
 (3) ΣN_i(g∘f_i)′ = ΣQ_i(d/dw)f_i′. *Then R := ΣN_if_i ≡ 0.*
*Proof.* Let η be Brownian motion from w_1. Almost surely all f_i continue along η, and (3) continues with them. By (2), as the N_i are real, R̄ = −ΣN_iu(f_i)f_i′−ΣQ_i(d/dw)f_i′ along η. By 2(b) R(η_s) converges. At the common good times s_n of 2(c) the right side is O(Σ_iδ(f_i(η_{s_n}))) → 0, by (U) and 2(d), and because f_i(η_s) tends to a point of E. So R(η_s) → 0 almost surely. If R were not constant, then R(η_s) = W(τ_s) with a planar Brownian motion W and τ_s = ∫_0^s|R′(η_{s′})|²ds′, which is > 0 for s > 0; as R(η_s) converges, τ_∞ < ∞, and the limit is W(τ_∞). But almost surely W(τ) ≠ 0 for all τ > 0 (also if W starts at 0), a contradiction. So R is constant, and R = 0. ∎

---

# Part II. The contradiction

## 0. Directions, ascending lines, ends

Fix φ ∈ ℝ and let p = Re(e^{iφ}C) on X, the *height*. For t = re^{iφ}, r > 0, we have |e^{tC}| = e^{rp}.
φ is *generic* if Re(e^{iφ}(s−s′)) ≠ 0 and Im(e^{iφ}(s−s′)) ≠ 0 for all s ≠ s′ in Σ. Since Σ is countable, this excludes only countably many φ mod 2π. For generic φ different critical values have different heights, and no ray s+e^{−iφ}(0,∞) with s ∈ Σ meets Σ.

*Definition.* An **ascending line** from z ∈ X is a continuous ℓ: [0,∞) → X with ℓ(0) = z and C(ℓ(x)) = C(z)+e^{−iφ}x for all x ≥ 0.

(i) *From every z ∈ X there starts at least one ascending line* (Step 2(a2)). On it p(ℓ(x)) = p(z)+x, and the part between x and x′ has the flat length |x−x′|.

(ii) *Every ascending line ℓ has an end e(ℓ) = lim_{x→∞}ℓ(x) ∈ E∪{∞}.* As p(ℓ(x)) → ∞, ℓ(x) leaves every compact subset of X. So the set of its limit points in Ĉ is a connected subset of E∪{∞}, that is, one point (I.0(a)).

(iii) *Let D be a bounded Jordan domain with ∂D∩E = ∅. If ℓ(x_0) ∈ D and p(ℓ(x_0)) > max_{∂D}p, then ℓ(x) ∈ D for all x ≥ x_0, and e(ℓ) ∈ E∩D.* For p increases along ℓ, so ℓ cannot meet ∂D any more.

(iv) *Limits of ascending lines are ascending lines: if z_k → z in X and ℓ_k is an ascending line from z_k, then a subsequence converges, uniformly on [0,x_0] for every x_0, to an ascending line from z.*
Proof. Let Q be a compact neighbourhood of z in X. For large k ℓ_k([0,x_0]) lies in the compact set V = closure of Q_{x_0} (Step 2(a1)). *For every η > 0 there is θ > 0 such that every connected set Λ ⊂ V on which C has oscillation ≤ θ has diameter ≤ η:* otherwise there are continua Λ_j ⊂ V of diameter ≥ η with oscillation of C tending to 0; a subsequence converges in the Hausdorff metric to a continuum of diameter ≥ η in V on which C is constant, which is impossible, because C is not constant on the connected set X. As C moves with speed 1 along ℓ_k, |x−x′| ≤ θ implies |ℓ_k(x)−ℓ_k(x′)| ≤ η. So the ℓ_k are equicontinuous on [0,x_0]; use the theorem of Arzelà–Ascoli and a diagonal sequence. The equation C(ℓ_k(x)) = C(z_k)+e^{−iφ}x passes to the limit. ∎ (Critical points need no separate treatment here.)

(v) *Let φ be generic.* An ascending line that has met a critical point z_* meets no critical point afterwards, because C runs then through the ray C(z_*)+e^{−iφ}(0,∞). So, if C−C(z_*) has a zero of order m ≥ 2 at z_*, exactly m ascending lines ℓ_*^1,…,ℓ_*^m start from z_* (numbered in the cyclic order in which they leave z_*). If an ascending line from z meets no critical point, it is the only one from z (Step 2(a2)). If it meets z_*, then all ascending lines from z coincide up to z_* and continue there as one of the ℓ_*^i; so the ends of the ascending lines from z are the ends of the ℓ_*^i.

(i)–(iv) hold for every φ, generic or not, and for every ν′ ∈ 𝒦 in place of ν.

## 1. p is unbounded above near every point of E

*Let D be a bounded Jordan domain with ∂D∩E = ∅ ≠ D∩E. Then sup_{D∖E}p = ∞. (For every φ, and for every ν′ ∈ 𝒦.)*
*Proof.* Suppose that p ≤ M on D∖E. Let z_k ∈ D∖E be any sequence that tends to a point of E∩D. Let ℓ_k be an ascending line from z_k. As p → ∞ on ℓ_k, it leaves D; its part up to ∂D has flat length ≤ max_{∂D}p−p(z_k). So z_k ∈ (∂D)_{L_k}, L_k = max_{∂D}p−p(z_k). If L_k were bounded along a subsequence, then these z_k would stay in a compact subset of X (Step 2(a1)). So L_k → ∞, that is, p(z_k) → −∞. Hence the function F with F = exp(e^{iφ}C) on D∖E and F = 0 on E∩D is continuous on D, and it is holomorphic on the set where F ≠ 0. By Radó's theorem F is holomorphic in D. F ≢ 0, since E has area 0. So its zero set E∩D is discrete; it is compact, hence finite. But ν(E∩D) > 0 and ν has no atoms, a contradiction. ∎

## 2. Two different ends above a high level

*Fix φ. There are ρ, a > 0 such that for every z ∈ X there are disjoint closed Jordan domains D_1, D_2 ⊂ B(z,ρδ(z)) with ∂D_i∩E = ∅, points z_i ∈ D_i∖E with p(z_i) > max_{∂D_i}p, and a curve c_0 ⊂ X∩B(z,ρδ(z)) from z_1 to z_2 with p ≥ p(z)−a on c_0.*
*Proof.* If the statement holds for z with ρ, a, it holds for z with all larger numbers. So, if it is false, for every k there is z^{(k)} for which this fails with ρ = a = k. Normalise as in Step 1(a): ν_k = ν_{x_k,r_k}, x_k ∈ E nearest to z^{(k)}, r_k = δ(z^{(k)}), ζ_k = (z^{(k)}−x_k)/r_k; let C_k = C_{ν_k}, p_k = Re(e^{iφ}C_k). (z ↦ x_k+r_kz does not rotate the plane, so φ is the same for all k, and p_k differs from p(x_k+r_k·) by a constant.) For a subsequence ν_k → ν′ ∈ 𝒦, ζ_k → ζ. Let E′ = supp ν′, p′ = Re(e^{iφ}C_{ν′}). Take two points of E′, by I.0(a2) disjoint closed Jordan domains D_1, D_2 around them with boundaries off E′, and by Section 1 for ν′ points z_i in the interior of D_i, off E′, with p′(z_i) > max_{∂D_i}p′. As ℂ∖E′ is connected, there is a curve c_0 ⊂ ℂ∖E′ from z_1 to z_2. By Lemma 0 the compact set S = ∂D_1∪∂D_2∪c_0 does not meet supp ν_k for large k, and p_k−p_k(ζ_k) → p′−p′(ζ) uniformly on S. So for large k the same D_i, z_i, c_0 have the required properties for ν_k and ζ_k, with fixed numbers ρ and a = 1+max_{c_0}(p′(ζ)−p′)⁺. Scale back: this contradicts the choice of z^{(k)} for k > max(ρ,a). ∎

## 3. The curve b

Let φ be generic. *Projection theorem (Besicovitch):* since E is purely unrectifiable and of σ-finite length, for almost every direction the orthogonal projection of E to a line of this direction has length 0. So for almost every unit vector n almost every line {⟨n,z⟩ = a_0} misses E.

1. Let P̃ be an open parallelogram with P̃∩E ≠ ∅ whose four sides lie on lines that miss E. Let M̃ = max_{∂P̃}p.
2. Let ρ, a be as in Section 2. By Section 1, applied to small Jordan domains around a point of E∩P̃, there is z ∈ P̃∖E with p(z) > M̃+a and δ(z) so small that B(z,ρδ(z)) ⊂ P̃. For this z take D_1, D_2, z_1, z_2, c_0 from Section 2. So c_0 ⊂ P̃∖E and **min_{c_0}p > M̃**.
3. Let ℓ_i be an ascending line from z_i. By 0(iii) its end e_i lies in E∩D_i. So e_1 ≠ e_2 are points of E∩P̃.
4. By the projection theorem there are a unit vector n and a number a_0 with ⟨n,e_2⟩ < a_0 < ⟨n,e_1⟩ such that the line {⟨n,z⟩ = a_0} misses E. Let
 H = {z: ⟨n,z⟩ > a_0}, P = P̃∩H, b = ∂P, positively oriented.
 P is a convex polygon with e_1 ∈ P, e_2 ∉ P, ∂P∩E = ∅.
5. Let ω: E∪{∞} → {0,1}, ω = 1 on E∩P, ω = 0 on E∖P, ω(∞) = 0. As P is bounded and ∂P∩E = ∅, ω is locally constant on E∪{∞}. For e ∈ E ω(e) is the winding number of b about e.

## 4. The highest pass

Let 𝒵 be the set of all critical points z_* with p(z_*) > M̃ such that ω takes both values 0 and 1 on the ends of the ascending lines from z_*. (An end may be ∞ here; ω(∞) = 0.)

**(a) 𝒵 is finite.** Let z_* ∈ 𝒵. Two of the lines ℓ_*^i, joined at z_*, form a connected set whose closure contains a point of E∩P and a point of (E∖P)∪{∞}. So it meets b = ∂P, at a point q with p(q) ≤ max_bp. The part of the line between z_* and q has flat length p(q)−p(z_*) ≤ max_bp−M̃ =: L. So z_* ∈ b_L, and b_L contains only finitely many critical points (Step 2(a1)).

**(b) For z_* ∈ 𝒵 all ends lie in E∩P̃.** One of the ends lies in E∩P ⊂ P̃. On all lines ℓ_*^i p ≥ p(z_*) > M̃, so they do not meet ∂P̃. So z_* ∈ P̃, all ℓ_*^i stay in P̃, and their ends lie in E∩P̃ (E does not meet ∂P̃, and P̃ is bounded). Since P = P̃∩H and E misses the line ∂H:
 (4.1) *for the ends e of the lines from z_* ∈ 𝒵: ω(e) = 1 if and only if ⟨n,e⟩ > a_0, and ω(e) = 0 if and only if ⟨n,e⟩ < a_0.*

**(c) A lemma on ω̃.** For s > M̃ let X_s = {z ∈ X∩P̃: p(z) ≥ s}. As in (b), all ascending lines from points of X_s stay in P̃ and have ends in E∩P̃.
**Lemma 4.2.** *Let s > M̃ and W ⊂ X_s, and suppose that no ascending line from a point of W meets 𝒵. Then for z ∈ W ω has the same value at the ends of all ascending lines from z. Call it ω̃(z). The function ω̃ is locally constant on W.*
*Proof.* If there is only one ascending line from z, there is nothing to prove. Otherwise, by 0(v), the lines from z meet a critical point z_* (possibly z_* = z), and their ends are those of the lines from z_*. We have p(z_*) ≥ p(z) ≥ s > M̃ and z_* ∉ 𝒵, so ω is constant on these ends.
Now let z_k → z in W. We show ω̃(z_k) = ω̃(z) for all large k. It is enough to find in every subsequence a further subsequence for which this is true. Let ℓ_k be an ascending line from z_k. By 0(iv) a subsequence converges locally uniformly to an ascending line ℓ from z. Let e = e(ℓ) ∈ E∩P̃; so ω(e) = ω̃(z). By I.0(a2) there is a Jordan domain D around e with ∂D∩E = ∅ and with ω constant on E∩D. As ℓ(x) → e and p(ℓ(x)) → ∞, there is x_0 with ℓ(x_0) ∈ D, p(ℓ(x_0)) > max_{∂D}p. For large k the same is true for ℓ_k(x_0). By 0(iii) e(ℓ_k) ∈ E∩D, so ω̃(z_k) = ω(e(ℓ_k)) = ω(e) = ω̃(z). ∎
*(If the lines from z meet a critical point z_* ∉ 𝒵, then the lines from the neighbours of z pass z_* on different sides and may follow different lines ℓ_*^i. Their limit ℓ depends on the subsequence, but it is always one of the ascending lines from z, and ω has the same value at all their ends. So there is no jump. A jump can occur only at lines that meet 𝒵.)*

**(d) 𝒵 is not empty.** Suppose that no point of 𝒵 has a height ≥ s := min_{c_0}p. We have s > M̃ and c_0 ⊂ X_s. An ascending line from a point of X_s meets only points of height ≥ s, so no points of 𝒵. By Lemma 4.2, with W = X_s, ω̃ is locally constant on X_s, hence constant on c_0. But ω̃(z_1) = ω(e_1) = 1 and ω̃(z_2) = ω(e_2) = 0, a contradiction.

So M_0 := max_𝒵p exists and **M_0 > M̃**. Let ζ_1,…,ζ_k be all points of 𝒵 of height M_0. As φ is generic, they have the same critical value: C(ζ_j) = w_0, Re(e^{iφ}w_0) = M_0. Let m_j ≥ 2 be the order of the zero of C−w_0 at ζ_j, ℓ_j^1,…,ℓ_j^{m_j} the ascending lines from ζ_j in positive (counterclockwise) cyclic order, e_j^i = e(ℓ_j^i) ∈ E∩P̃ their ends. The index i is taken mod m_j.

## 5. Pushing b down

**5.1. Coordinates.** There are neighbourhoods of the ζ_j in P̃, with pairwise disjoint closures that do not meet E, and conformal coordinates τ on them, τ(ζ_j) = 0, |τ|^{m_j} < 2ε, in which
 C−w_0 = e^{−iφ}τ^{m_j}, so p = M_0+Re τ^{m_j}.
τ is determined up to a factor e^{2πil/m_j}, l ∈ ℤ; we take the coordinate for which the line ℓ_j^1 begins on τ > 0. Let z_j(τ) be the point with the coordinate τ. Choose ε ∈ (0,½) so small that this is true, and that for
 s := M_0−ε+ε² we have s > M̃, and ζ_1,…,ζ_k are the only points of 𝒵 of height ≥ s.
Let N_j = {|τ|^{m_j} < ε} and ϑ_j = e^{2πi/m_j}. For 0 ≤ x < 2ε the ascending line ℓ_j^i starts as the "hill line"
 ℓ_j^i(x) = z_j(x^{1/m_j}ϑ_j^{i−1}) (here p = M_0+x),
and between ℓ_j^i and ℓ_j^{i+1} there is the "valley line"
 v_j^i(x) = z_j(x^{1/m_j}ϑ_j^{i−1}e^{πi/m_j}) (here p = M_0−x, C = w_0−e^{−iφ}x).

**5.2. The set Y.** Let W = X_s∖∪_jN_j. *No ascending line from a point z ∈ W meets 𝒵.* It could meet only a ζ_j, because it runs through heights ≥ s. Suppose it does, at the parameter x_1. Then x_1 = M_0−p(z) ≤ M_0−s < ε. Run backwards from ζ_j, the line is a lift of the segment w_0−e^{−iφ}x, 0 ≤ x ≤ x_1, that starts at ζ_j. In the coordinate τ it satisfies τ^{m_j} = −x as long as it stays in the coordinate neighbourhood; there |τ|^{m_j} = x ≤ x_1 < ε, so it does not leave it. So it is one of the valley lines, and z = v_j^i(x_1) ∈ N_j, a contradiction. So Lemma 4.2 applies to W and gives a locally constant function ω̃ on W. Let
 Y = (E∩P̃)∪W, and ω̃ = ω on E∩P̃.
*Y is compact.* Let y_k ∈ Y, y_k → y; then y lies in the closure of P̃. If y ∈ E, then y ∈ E∩P̃, as E∩∂P̃ = ∅. If y ∈ X, then y_k ∈ W for large k, so p(y) ≥ s > M̃, y ∉ ∂P̃, y ∈ X_s, and y ∉ N_j because N_j is open; so y ∈ W.
*ω̃ is locally constant on Y.* On W, which is relatively open in Y, this is Lemma 4.2. Let e ∈ E∩P̃. Take a Jordan domain D with e ∈ D ⊂ P̃, ∂D∩E = ∅, and ω constant on E∩D. Let z ∈ D∩W and let ℓ be an ascending line from z. If ℓ leaves D, its part up to ∂D has flat length ≤ max_{∂D}p−s =: L, so z ∈ (∂D)_L. The closure of (∂D)_L is a compact subset of X, so it does not contain e. Hence for all z ∈ W near e the line ℓ stays in D, and ω̃(z) = ω(e(ℓ)) = ω(e). So ω̃ = ω(e) on Y near e.
So Y_1 = {ω̃ = 1} and Y_0 = {ω̃ = 0} are disjoint compact sets with union Y.

**5.3. The cycle b′.** The set Y_1 is a compact subset of the open set P̃∖Y_0. So there is a cycle b′ of finitely many closed polygons in P̃∖Y with winding number 1 about every point of Y_1 and 0 about every point outside P̃∖Y_0, in particular about the points of Y_0. For e ∈ E the winding numbers of b and b′ are both equal to ω(e) (for e ∈ E∖P̃ both are 0). So the cycle b−b′ has winding number 0 about all points of ℂ∖X = E, and by Cauchy's theorem (homology form)
 ∫_bG dz = ∫_{b′}G dz for every holomorphic function G on X.
Since b′ does not meet Y, all points of b′ of height ≥ s lie in ∪N_j: **b′ ⊂ {p < s}∪∪_jN_j.**

**5.4. Windows, and the integers.** On ∂N_j write τ^{m_j} = εe^{iϑ}. The condition p < s is cos ϑ < −1+ε. So {p < s}∩∂N_j consists of m_j open arcs, the *windows*; the window i contains the point v_j^i(ε). The rest of ∂N_j lies in W ⊂ Y and is not met by b′. After a perturbation inside the open set P̃∖Y, so small that the winding numbers about the points of Y do not change, b′ meets ∂N_j in finitely many points, transversally. Let n_j^i be the number of times b′ leaves N_j through the window i, minus the number of times it enters N_j through the window i. *Then*
 (5.1) n_j^i = ω(e_j^{i+1})−ω(e_j^i).
Proof. Let h_j^i = ℓ_j^i(ε) ∈ ∂N_j ("hill points"; height M_0+ε). They lie in W, the ascending line from h_j^i is a part of ℓ_j^i, so ω̃(h_j^i) = ω(e_j^i), and this is the winding number of b′ about h_j^i. Go along ∂N_j counterclockwise from h_j^i to h_j^{i+1} (τ is a conformal coordinate, so it preserves the orientation). On this way b′ is met only in the window i. Where b′ leaves N_j, its direction points out of N_j, and our direction is this one turned by +90°. So we cross b′ from its right side to its left side, and the winding number of b′ increases by 1. Where b′ enters N_j it decreases by 1. ∎
Note that Σ_in_j^i = 0 for each j, and n_j^i ∈ {−1,0,1}.

**5.5. The formula.** Let F be z or g (or any holomorphic function on X) and
 R^F(x) = Σ_jΣ_in_j^iF(v_j^i(x)), 0 ≤ x < 2ε.
*For t = re^{iφ}, r → ∞:*
 (A) ∫_be^{tC}dF = e^{tw_0}∫_0^εe^{−rx}dR^F(x)+O(e^{sr}), |e^{tw_0}| = e^{M_0r}.
Proof. Replace b by b′. The part of b′ outside ∪N_j is a fixed compact set in {p < s}; it contributes O(e^{sr}). The part in N_j consists of finitely many arcs (and closed curves, which contribute 0, since N_j is simply connected). An arc from a point of the window i to a point of the window i′ may be replaced by this path in the closure of N_j: along ∂N_j inside the window i to v_j^i(ε), along the valley line i up to ζ_j, along the valley line i′ down to v_j^{i′}(ε), along ∂N_j inside the window i′ to the end point. The two parts in the windows contribute O(e^{sr}). With
 J_j^i = ∫ of e^{tC}dF along v_j^i(x), 0 ≤ x ≤ ε, = ∫_0^εe^{t(w_0−e^{−iφ}x)}dF(v_j^i(x)) = e^{tw_0}∫_0^εe^{−rx}dF(v_j^i(x))
the arc contributes −J_j^i+J_j^{i′}+O(e^{sr}). The sum over all arcs is Σ_in_j^iJ_j^i+O(e^{sr}). ∎
In particular ∫_be^{tC}dF = O(e^{M_0r}).

## 6. R^z does not vanish identically (the decisive step)

Let R_+^F(x) = Σ_jΣ_in_j^iF(ℓ_j^i(x)), 0 ≤ x < ∞.

**6.1. From the valley lines to the hill lines.** Let m be a common multiple of the m_j, and for small complex y
 ℛ^F(y) = Σ_jΣ_in_j^iF(z_j(y^{m/m_j}ϑ_j^{i−1})).
This function is holomorphic near y = 0, ℛ^F(0) = Σ_jF(ζ_j)Σ_in_j^i = 0, and by 5.1, for small x ≥ 0,
 (6.1) R_+^F(x) = ℛ^F(x^{1/m}), R^F(x) = ℛ^F(e^{πi/m}x^{1/m}).
In both cases the point C(z_j(…)) belonging to y is w = w_0+e^{−iφ}y^m. (This is a half turn of w around w_0.) So R^F ≡ 0 near 0 if and only if ℛ^F ≡ 0, if and only if R_+^F ≡ 0 near 0. Moreover **R^F(0) = R_+^F(0) = 0.**

**6.2. The value at infinity.** For x > 0 the points ℓ_j^i(x) are not critical (0(v)). So ℓ_j^i(x) = f_j^i(w_0+e^{−iφ}x) with a branch f_j^i of C^{−1} that continues along the whole ray, and R_+^F is real-analytic on (0,∞). By the definition of the ends
 lim_{x→∞}R_+^z(x) = Σ_jΣ_in_j^ie_j^i.
Since Σ_in_j^i = 0,
 ⟨n, lim_{x→∞}R_+^z(x)⟩ = Σ_jΣ_i(ω(e_j^{i+1})−ω(e_j^i))(⟨n,e_j^i⟩−a_0).
Look at one term. If n_j^i = −1, then ω(e_j^i) = 1, so ⟨n,e_j^i⟩−a_0 > 0 by (4.1). If n_j^i = +1, then ω(e_j^i) = 0, so ⟨n,e_j^i⟩−a_0 < 0. So **every term with n_j^i ≠ 0 is negative**, whatever the number of the critical points ζ_j and their orders are. There are such terms, because ζ_j ∈ 𝒵: ω is not constant on e_j^1,…,e_j^{m_j}. Hence
 (6.2) ⟨n, lim_{x→∞}R_+^z(x)⟩ < 0.
R_+^z is real-analytic on (0,∞) and equal to ℛ^z(x^{1/m}) for small x > 0. If it were ≡ 0 near 0, it would vanish on (0,∞), against (6.2). So **R_+^z ≢ 0, and R^z ≢ 0.**
(*Remark.* The result does not depend on the choice of the half turn: with the other one n_j^i would belong to ℓ_j^{i+1}, and all terms (ω(e_j^{i+1})−ω(e_j^i))(⟨n,e_j^{i+1}⟩−a_0) with n_j^i ≠ 0 would be positive.)

## 7. γ is a polynomial

By (6.1) R^z(x) = Σ_{l≥1}A_lx^{l/m}, convergent for small x; let A_{l_0} be the first coefficient ≠ 0 and κ = l_0/m > 0. By Watson's lemma ∫_0^εe^{−rx}dR^z(x) = A_{l_0}Γ(1+κ)r^{−κ}(1+o(1)). (If the series does not converge up to ε, split the integral; the rest is O(e^{−ε′r}).) So by (A), as s < M_0,
 |D_b(re^{iφ})| = (c+o(1))r^{−κ}e^{M_0r}, c > 0, and |N_b(re^{iφ})| = O(e^{M_0r}).
By (1) |γ(re^{iφ})| = |N_b(re^{iφ})|/|D_b(re^{iφ})| = O(r^κ) for r → ∞.
This is true for every generic φ, with a curve b and numbers M_0, κ that depend on φ. Choose generic φ_1 < … < φ_5 such that the five rays divide the plane into sectors of opening < π, and let κ_0 be the largest of the exponents. γ is entire of exponential type by (J), and |γ(t)| ≤ K(1+|t|)^{κ_0} on the five rays. By the theorem of Phragmén and Lindelöf, applied in each sector to γ(t)(1+te^{−iβ})^{−κ_0} with β the direction of the bisector, |γ(t)| ≤ K′(1+|t|)^{κ_0} in ℂ. So **γ(t) = Σ_{k=0}^dγ_kt^k is a polynomial.**

## 8. γ is not a polynomial

**(a) A property of almost all directions.** *For almost every φ: if ζ is a critical point and ℓ an ascending line from ζ that does not meet other critical points and has a finite end, then*
 (8.1) ∫_0^∞|u(ℓ(x))|²|ℓ′(x)|²x dx < ∞.
*Proof.* Fix ζ and N ∈ ℕ. Consider, for all generic φ, all ascending lines from ζ that stay in the closed disc B̄(0,N) (for each φ at most m of them, m the order of ζ; each of the m lines is a real-analytic function of (x,φ) on an open set, and "stays in B̄(0,N)" is the intersection of the closed conditions |ℓ(x)| ≤ N over all rational x > 0; so all sets here are measurable). The map (x,φ) ↦ ℓ(x), x > 0, taken over all these lines, is injective: C(ℓ(x)) = C(ζ)+e^{−iφ}x determines x and φ; and if two lines with the same φ have the same point at x, then they coincide on [0,x] by uniqueness of the lifts backwards (no critical points for 0 < x′ ≤ x), hence everywhere. In terms of the branch f with ℓ(x) = f(w), w = C(ζ)+e^{−iφ}x, the Jacobian of the map is |f′(w)|²x = |ℓ′(x)|²x. So
 ∬|u(ℓ(x))|²|ℓ′(x)|²x dx dφ ≤ ∫_{B(0,N)}|u|²dA < ∞,
because u ∈ L²_loc(ℂ) (Lemma 0). By Fubini's theorem (8.1) holds for almost every φ and all these lines. Take the union over N ∈ ℕ and over the countably many ζ; a line with a finite end is bounded. ∎

**(b) The relation.** Let φ be generic and as in (a). For this φ take b, M_0, ζ_j, w_0 from Sections 3–6. Let γ = Σ_{k≤d}γ_kt^k. By (1) and (A), after division by e^{tw_0},
 (8.2) ∫_0^εe^{−rx}dR^g(x)+Σ_kγ_ke^{ikφ}r^k∫_0^εe^{−rx}dR^z(x) = O(r^de^{−(M_0−s)r}).
Near x = 0 we have R^z = Σ_{l≥1}A_lx^{l/m}, R^g = Σ_{l≥1}B_lx^{l/m}. Put A_l = B_l = 0 for l ≤ 0. *Here R^z(0) = R^g(0) = 0 is used (6.1).* As ∫_0^εe^{−rx}d(x^β) = Γ(1+β)r^{−β}+(exponentially small) for β > 0, the left side of (8.2) has an asymptotic expansion in powers of r^{1/m}. A finite sum of powers of r with a remainder of lower order is not exponentially small, unless all its coefficients are 0. So all coefficients of the expansion vanish. The coefficient of r^{−β}, β = l/m, l ∈ ℤ, gives
 (8.3) B_lΓ(1+β)+Σ_kγ_ke^{ikφ}A_{l+km}Γ(1+β+k) = 0 for l ≥ 1, and Σ_kγ_ke^{ikφ}A_{l+km}Γ(1+β+k) = 0 for l ≤ 0
(in the sums only the k with l+km ≥ 1 occur, so the arguments of Γ are > 1).
*Claim:*
 (8.4) R^g+Σ_kγ_ke^{ikφ}(d/dx)^kR^z ≡ 0 for small x > 0.
The coefficient of x^β on the left side is B_l+Σ_kγ_ke^{ikφ}A_{l+km}c_k(β), where (d/dx)^kx^{β+k} = c_k(β)x^β.
 – β > 0: c_k(β) = Γ(1+β+k)/Γ(1+β), and the first equation of (8.3) gives 0.
 – β = 0: c_k(0) = k! = Γ(1+k), so by the second equation with l = 0 the sum over k ≥ 1 is 0. The remaining terms are B_0 = R^g(0) = 0 and γ_0A_0 = γ_0R^z(0) = 0. (The integrals in (8.2) contain only dR^g and dR^z and do not see the constant terms. This is why R^g(0) = 0 is needed.)
 – β < 0, not an integer: c_k(β) = Γ(1+β+k)/Γ(1+β) with 1/Γ(1+β) ≠ 0; the second equation gives 0.
 – β < 0, an integer: β+k ∈ {0,1,…,k−1} for the k with β+k ≥ 0, so (d/dx)^kx^{β+k} = 0, and nothing has to be shown.
This proves (8.4). On the valley lines w = w_0−e^{−iφ}x, so d/dw = −e^{iφ}d/dx, and (8.4) says R^g+γ(−d/dw)R^z = 0. In terms of y, w = w_0+e^{−iφ}y^m, this is ℛ^g(y)+γ(−d/dw)ℛ^z(y) = 0, d/dw = e^{iφ}(my^{m−1})^{−1}d/dy, on a segment of the ray arg y = π/m. The left side is meromorphic near y = 0. So it vanishes for all small y ≠ 0, in particular for y = x^{1/m} > 0. This is the ascending ray:
 (8.5) R_+^g+γ(−d/dw)R_+^z = 0, w = w_0+e^{−iφ}x, d/dw = e^{iφ}d/dx,
first for small x > 0, and then for all x > 0, since both functions are real-analytic there. In terms of the branches, with n_j^i ∈ ℤ, R := R_+^z = Σn_j^if_j^i and R_+^g = Σn_j^ig(f_j^i). Differentiate (8.5) with respect to w and use (2); the n_j^i are real, so Σn_j^i·conj(f_j^i) = R̄:
 (B) R̄ = −Σ_jΣ_in_j^iu(f_j^i)(f_j^i)′+γ(−d/dw)R′ for w = w_0+e^{−iφ}x, 0 < x < ∞.
*Remark on (8.4) (searcher C; not needed).* The cases β ≤ 0 do not really occur. If γ ≢ 0, let γ_d ≠ 0. The second equations in (8.3), taken for l = 1−dm, 2−dm, …, 0 in this order, give A_1 = A_2 = … = A_{dm} = 0. So R^z = O(x^{d+1/m}), and only exponents β > 0 occur in (8.4). (The reason: D_b = −N_b/γ is smaller than N_b by the factor r^{−d}.) For γ ≡ 0 (8.4) says R^g ≡ 0.

**(c) Averaging.** Let χ ≥ 0 be a smooth function with support in [1,2] and ∫χ = 1. Multiply (B) by X^{−1}χ(x/X), integrate over x, and let X → ∞.
 – Left side: it tends to the conjugate of lim_{x→∞}R(x) = Σn_j^ie_j^i.
 – First sum on the right: |(f_j^i)′(w)| = |(ℓ_j^i)′(x)|. By the Cauchy–Schwarz inequality and ∫_X^{2X}dx/x = log 2 each term is at most
 (max χ)X^{−1}∫_X^{2X}|u(ℓ_j^i)(ℓ_j^i)′|dx ≤ (max χ)X^{−1}(∫_X^{2X}|u(ℓ_j^i)(ℓ_j^i)′|²x dx)^{1/2} → 0
 by (8.1); the lines ℓ_j^i have finite ends by 4(b).
 – The other terms: γ(−d/dw)R′ = Σ_kγ_k(−1)^kR^{(k+1)}, and after k+1 integrations by parts ∫(d/dx)^{k+1}R·χ(x/X)dx/X = (−1)^{k+1}X^{−k−1}∫R(x)χ^{(k+1)}(x/X)dx/X = O(X^{−k−1}), because R is bounded for x ≥ 1.
So **Σ_jΣ_in_j^ie_j^i = 0.** This contradicts (6.2). ∎ (Theorem Y)

**★ Second proof of the end (Brownian motion).** Differentiated, (8.5) is Σn_j^i(g∘f_j^i)′ = −γ(−d/dw)Σn_j^i(f_j^i)′, that is (3) with real N_i = n_j^i and polynomials Q_i(·) = −N_iγ(−·). The f_j^i (with n_j^i ≠ 0) are finitely many branches at a point w_1 of the ray. By Step 3 R = Σn_j^if_j^i ≡ 0 near w_1, so R_+^z ≡ 0 on (0,∞), against (6.2). This works for every generic φ and does not use (a).

---

# Part III. Lists

## 1. Classical theorems used
1. A continuum of finite length contains rectifiable arcs; boundary bumping; the complement in Ĉ of a compact totally disconnected set is connected; each point of a compact totally disconnected set has arbitrarily small relatively open and closed neighbourhoods (I.0). In the remark after I.0(a): Lebesgue's density theorem, and rectifiable curves have tangents at almost every point.
2. Weak compactness of locally bounded measures; Vitali's convergence theorem (Lemma 0).
3. Hausdorff limits of continua are continua; Arzelà–Ascoli (0(iv)).
4. Radó's theorem: a continuous function on a domain that is holomorphic where it is ≠ 0 is holomorphic (Section 1).
5. **Besicovitch's projection theorem** for purely unrectifiable sets of σ-finite length (Section 3, twice: for the sides of P̃ and for ∂H).
6. For a compact subset Y_1 of an open set Ω there is a cycle in Ω∖Y_1 with winding number 1 about Y_1 and 0 about the complement of Ω; Cauchy's theorem in the homology form (Section 5).
7. An entire function that is a quotient of two entire functions of exponential type is of exponential type (in (J)); Watson's lemma (Sections 7, 8); Phragmén–Lindelöf in sectors of opening < π (Section 7); Fubini's theorem and the area formula for injective holomorphic maps (Section 8).
8. ★ only: conformal invariance of planar Brownian motion, points are polar, sets of positive capacity are hit, strong Markov property, conditional Borel–Cantelli lemma, law of large numbers for martingale differences (Steps 1(b), 2(b), 2(c), 3).
9. In the first corollary: uniformly rectifiable sets are rectifiable. Inside the quoted Theorem F: the theorem of David and Semmes that a Carleson condition for the β_1-numbers implies uniform rectifiability.

## 2. Order of the choices
1. ν, γ, 𝒦 and the constant c_0 of Step 1(a).
2. φ: generic; in Section 8 also outside the null set of 8(a). (In Section 7 one φ after the other, five in all.)
3. ρ, a from Section 2; they depend on ν and φ only.
4. The parallelogram P̃, then M̃ = max_{∂P̃}p.
5. z ∈ P̃∖E near E with p(z) > M̃+a and B(z,ρδ(z)) ⊂ P̃.
6. D_1, D_2, z_1, z_2, c_0 for this z; the lines ℓ_1, ℓ_2 and their ends e_1 ≠ e_2.
7. The unit vector n and a_0, that is, the half-plane H. **H is chosen after P̃ and after e_1, e_2.** Then P = P̃∩H, b = ∂P, ω.
8. 𝒵, M_0 > M̃, the points ζ_j, w_0, the ends e_j^i.
9. ε, then s = M_0−ε+ε², the discs N_j, the set Y, the cycle b′, the integers n_j^i.
10. r → ∞ in Sections 5–8(b) with everything else fixed; then X → ∞ in 8(c).

## 3. Where the hypotheses are used
- *AD-regularity:* in (F) and (G); compactness of 𝒦 and the bounds in Lemma 0; ν has no atoms and charges every disc around a point of E (Section 1).
- *Unbounded support:* all scales are allowed in Step 1(a).
- *γ entire:* pure unrectifiability of E and of all supp ν′, ν′ ∈ 𝒦 (I.0), by (I) and (L), or by the remark after I.0(a); Section 7.
- *Pure unrectifiability:* ℂ∖supp ν′ is connected (Step 1(a), Section 2); small Jordan domains (I.0(a2)); lines that miss E (Section 3).
- *The real structure:* the conjugation in (2) and (B) needs real (here integer) coefficients n_j^i.

*Numerical check (not used in the proof):* formula (A) with the integers (5.1) was compared with direct integration, by several readers independently, for functions C with a few poles in the place of E, also for two critical points with the same critical value and for critical points of higher order; the leading terms agree (numbers in `notes_O.md`, Part III).
