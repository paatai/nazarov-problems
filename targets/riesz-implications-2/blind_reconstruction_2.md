Curated by Paata Ivanisvili

# N058: blind reconstruction no. 2 (averages with cancellation and the square function, all pairs (s,d))

Started 29 December 2026, 22:23; finished 29 December 2026, 23:37 (Pacific time). Level 1; no hints were requested. Input: `blind_inputs/n058_blind_statements.md` (md5 4343b20e8d7f50423ffa7e624af6b310), `briefs/CHECK_BRIEF.md`, and (allowed by the input) the sheet of N058 and the audited texts in `targets/square-function-sio-direct/`.

| claim | verdict | level |
|---|---|---|
| Theorem 1, all 0<s<d, all N≥4 (proof works for N≥2) | PROVED, Sections 1–6 (self-contained; no use of condition (iv)) | 1 |
| Theorem 2, all 0<s<d | PROVED from Theorem 1 and the audited texts, Section 7 (s≤1: audited text alone) | 1 |
| Corollary 3, all 0<s<d | PROVED from Theorem 2, the audited growth lemma and the T1 theorem, Section 7.3 | 1 |

*Main idea.* A local inequality for all measures (Proposition 1): at one point and one scale, A_ν² is at most M times averages of |R_τν|² at comparable places and scales plus a small multiple of weighted averages of A_ν² itself. Integration and absorption give Theorem 1; Λ²ν(ℝ^d) comes only from the ends of the range of scales. The local inequality is proved by contradiction. If the densities stay bounded, the limit is a measure with R_τ=0 on its support and almost constant density, hence a plane. If they tend to infinity, the measures are nearly flat, and one linearizes: tangential part constant, normal part harmonic with growth less than quadratic, hence affine.

## 0. Plan (saved 29 December, about 23:30 Pacific)

*Strategy 1 (chosen).* A local inequality at one point and one scale, A(x,t)² ≤ M·(averages of |R_τ|² near (x,t)) + η·(weighted averages of A² near (x,t)), for every η>0 with M=M(η), for ALL measures; then integration over x and t and absorption; the ends of the range of t give Λ²ν(ℝ^d). The local inequality is proved by compactness: bounded density (the limit is a measure with R_τ=0 on its support and slow growth, hence a plane) and unbounded density (linearisation near a plane, harmonic functions, Liouville).
*Strategy 2 (kept in reserve).* Positive quadratic forms over triples (squares of the averages with cancellation, degree one free); I expect (not proved) that it fails for large s and d-s, since the integrality of the dimension is not visible in triples.

## 1. Reduction of Theorem 1 to a local inequality

Conventions. B(x,r) is the open ball, "measure" = locally finite non-negative Borel measure. A_ν, R_tν are defined by the formulas of the input for every measure (all kernels have compact support). ϑ(λ)=min(λ,1/λ)^{2κ}, where κ=1/8 if s is an integer and κ=min(1/8,½dist(s,ℤ)) otherwise. For x∈supp ν, r>0 and a Borel function F≥0: ⟨F⟩_{x,r}=ν(B(x,r))^{-1}∫_{B(x,r)}F dν. I use only N≥2.

(1.1) *Averages.* ∫⟨F⟩_{x,r}dν(x)≤C_d∫F dν for every measure ν and r>0. Proof: by Fubini the left side is ∫F(y)∫_{B(y,r)}ν(B(x,r))^{-1}dν(x)dν(y). Cover B(y,r) by C_d balls B_i of radius r/2. For x∈B_i we have B_i⊂B(x,r), so ∫_{B_i}ν(B(x,r))^{-1}dν(x)≤1.

(1.2) *Smaller scales.* A_ν(x,λt)≤λ^{-s-N}A_ν(x,t) for 0<λ≤1. (If k∈𝒦_0, then λ^N k(·/λ)∈𝒦_0.) Hence A_ν(x,t)²≤C∫_t^{2t}A_ν(x,τ)²dτ/τ.

For M≥1, x∈supp ν, t>0 let
S_M[ν](x,t)²=∫_{t/M}^{Mt}∫_{t/M}^{Mt}⟨|R_τν|²⟩_{x,r}(dr/r)(dτ/τ),
𝐀[ν](x,t)²=∫_0^∞ϑ(τ/t)[A_ν(x,τ)²+∫_0^∞ϑ(r/t)⟨A_ν(·,τ)²⟩_{x,r}dr/r]dτ/τ.

> **Proposition 1 (local inequality).** Let 0<s<d, N≥2. For every η>0 there is M, depending only on η,s,d,N,φ, such that for every measure ν, every x∈supp ν and every t>0
> A_ν(x,t)²≤M·S_M[ν](x,t)²+η·𝐀[ν](x,t)².

No growth condition is assumed. The proof is in Sections 2–6.

**Proposition 1 implies Theorem 1.** Let ν be finite with growth Λ, m=ν(ℝ^d). As |k|≤1, A_ν(x,t)≤Λ. Let 0<δ<T<∞ and I=∫∫_δ^T A_ν(x,t)²(dt/t)dν(x)≤Λ²m log(T/δ)<∞.
(a) By (1.1), ∫∫_0^∞S_M(x,t)²(dt/t)dν≤C_d∫∫∫_{|log(τ/t)|,|log(r/t)|≤log M}(∫|R_τν|²dν)(dr/r)(dt/t)(dτ/τ)=C_d(2log M)²∫S_ν²dν.
(b) By (1.1), with ∫_0^∞ϑ(λ)dλ/λ=1/κ,
∫∫_δ^T𝐀(x,t)²(dt/t)dν≤(1+C_d/κ)∫_0^∞(∫_δ^Tϑ(τ/t)dt/t)(∫A_ν(x,τ)²dν(x))dτ/τ.
The inner integral is ≤1/κ for all τ, ≤(τ/δ)^{2κ}/(2κ) for τ<δ and ≤(T/τ)^{2κ}/(2κ) for τ>T; for τ∉[δ,T] use A_ν≤Λ. So the right side is ≤C_1(I+Λ²m), C_1=C_1(d,κ).
Integrate Proposition 1 with η=1/(2C_1): I≤C(∫S_ν²dν)+½I+½Λ²m, so I≤2C∫S_ν²dν+Λ²m. Let δ→0, T→∞. ∎

**Set-up of the proof of Proposition 1.** Suppose that it is false for some η>0. All quantities are invariant under translations and dilations and homogeneous in ν (μ(E)=cν(x+tE) has A_μ(y,τ)=ct^sA_ν(x+ty,tτ), and the same for R). So for every j∈ℕ there is a measure μ_j with 0∈supp μ_j and
(1.3) A_{μ_j}(0,1)=1, S_j[μ_j](0,1)²<1/j, 𝐀[μ_j](0,1)²<1/η.
Below C_η denotes constants that depend on η,s,d,N,φ but not on j; "j≥j(R)" means: for all j that are large enough, depending on R. Write A_j=A_{μ_j} and
𝒜_μ(y)²=∫_0^∞ϑ(τ)A_μ(y,τ)²dτ/τ, 𝒜_j=𝒜_{μ_j}.
From (1.2) and (1.3):
(1.4) A_μ(y,τ)≤C(τ+1/τ)^κ𝒜_μ(y) for all y,τ and every measure μ; 𝒜_j(0)≤C_η;
(1.5) ∫_{B(0,R)}𝒜_j²dμ_j≤C_η(R+1/R)^{2κ}μ_j(B(0,2R)) for all R>0
(∫_0^∞ϑ(r)⟨𝒜_j²⟩_{0,r}dr/r<1/η, so there is r∈[R,2R] with ⟨𝒜_j²⟩_{0,r}≤C_η(R+1/R)^{2κ});
(1.6) ∫_{τ_1}^{τ_2}∫_{B(0,R)}|R_τμ_j|²dμ_j dτ/τ≤(2/j)μ_j(B(0,2R)) if R,τ_1,τ_2∈[1/j,j/2] (choose r∈[R,2R] in the same way).

## 2. Measures with R_τμ=0 on the support

> **Lemma 2.** Let μ≠0 be a measure such that (i) R_τμ(y)=0 for all y∈supp μ, τ>0; (ii) for μ-a.e. y there is C_y with μ(B(y,τ))≤C_yτ^s(τ+1/τ)^κ for all τ>0. Then s is an integer and μ=c·H^s restricted to V, with an affine s-plane V and c>0.

*Proof.* **(a) Kernels.** Let Γ(v)=∫_0^∞|φ'(ϱ)|e^{-v/ϱ²}dϱ. The measure |φ'(ϱ)|dϱ has mass 1 and lives on [1,ϱ_0], ϱ_0=max supp φ'≤2; let θ_0=ϱ_0^{-2}. So |Γ^{(i)}(v)|≤e^{-θ_0v}, and Γ(v)≥c_εe^{-(θ_0+ε)v} for v≥0, ε>0. From φ(r/τ)=∫|φ'(ϱ)|1_{τ>r/ϱ}dϱ we get ∫_0^∞φ(r/τ)2aτe^{-aτ²}dτ=Γ(ar²). Hence, by (i) and Fubini, for all a>0
Ψ_a(x):=∫(z-x)Γ(a|z-x|²)dμ(z)=0 for x∈supp μ.
(By (ii) at one point, μ grows polynomially, so all integrals converge and may be differentiated.) Put Φ_y(a)=∫Γ(a|z-y|²)dμ(z) and
N_a(y)=(2a/Φ_y(a))∫|Γ'(a|z-y|²)|(z-y)⊗(z-y)dμ(z).
N_a(y) is symmetric, ≥0, DΨ_a(y)=Φ_y(a)(N_a(y)-Id), and tr N_a(y)=-2a∂_a log Φ_y(a).

**(b) Tangent directions.** For y∈supp μ let D_y be the set of all limits of (z_i-y)/|z_i-y|, z_i∈supp μ∖{y}, z_i→y, and T_y=span D_y. For e∈D_y: 0=(Ψ_a(z_i)-Ψ_a(y))/|z_i-y|→DΨ_a(y)e. So
(2.1) N_a(y)e=e for all e∈T_y, a>0, and tr N_a(y)≥dim T_y.

**(c) dim T_y=s almost everywhere.** Let E be the set of the y∈supp μ with (ii), and y∈E, m=dim T_y. By (2.1) a^{m/2}Φ_y(a) is non-increasing, so Φ_y(a)≥Φ_y(1)a^{-m/2} for a≤1; by (ii) Φ_y(a)≤C_y'a^{-(s+κ)/2} for a≤1. Hence m≤s+κ.
Now let m<s-κ; I show that E_m={y∈E: dim T_y=m} is a μ-null set. For y∈E_m there is r_y>0 with |P^⊥_{T_y}(z-y)|≤⅛|z-y| for z∈supp μ∩B(y,r_y) (otherwise D_y would contain a direction outside T_y). Let T run through a countable dense set of m-planes, i∈ℕ, q∈ℚ^d; the sets {y∈E_m∩B(q,1/(2i)): r_y≥1/i, ||P_{T_y}-P_T||≤⅛} cover E_m, and for two points y,z of one of them |P_T^⊥(z-y)|≤¼|z-y|. So each is contained in a Lipschitz graph G over a bounded part of T (a point if m=0), H^m(G)<∞. By (ii) lim_{τ→0}τ^{-m}μ(B(y,τ))=0 for y∈E_m. It remains to recall: if H^m(G)<∞ and Z={y∈G: τ^{-m}μ(B(y,τ))→0}, then μ(Z)=0. (For ε,δ>0 let Z_δ={y∈Z: μ(B(y,2τ))≤ετ^m for τ≤δ}; cover Z_δ by sets of diameters d_i<δ that meet Z_δ, Σd_i^m≤C(H^m(G)+1); then μ(Z_δ)≤CεΣd_i^m. For m=0 it is trivial.)
So s-κ≤dim T_y≤s+κ for μ-a.e. y. By the choice of κ, s is an integer and dim T_y=s for μ-a.e. y; in particular s≥1, and s<d.

**(d) supp μ lies in an s-plane.** Fix y_0∈E with dim T_{y_0}=s, write Φ=Φ_{y_0}, and let V be the affine hull of supp μ, n=dim V, x_1,…,x_n∈supp μ with x_i-y_0 linearly independent. By Taylor's formula and Ψ_a(x_i)=Ψ_a(y_0)=0, |DΨ_a(y_0)(x_i-y_0)|≤C sup|D²Ψ_a| over a bounded set. On this set, for a≤1, |D²Ψ_a|≤C√a∫e^{-θ_2a|z-y_0|²}dμ, with any θ_2<θ_0. Choose λ<1 with e^{-θ_2v}≤CΓ(λv). So, by Φ(λa)≤Ca^{-(s+κ)/2} and Φ(a)≥ca^{-s/2} (a≤1),
|(N_a(y_0)-Id)(x_i-y_0)|≤C√a Φ(λa)/Φ(a)≤Ca^{(1-κ)/2}→0 as a→0.
As N_a(y_0) vanishes on the orthogonal complement of V-y_0, tr N_a(y_0)→n, so Φ(a)≥c_εa^{-(n-ε)/2} for a≤1, and n≤s+κ, n≤s. Since T_{y_0}⊂V-y_0, n=s and T_{y_0}=V-y_0.

**(e) Constant density.** So supp μ⊂V, dim V=s, and for μ-a.e. y we have N_a(y)=Id on V-y, tr N_a(y)=s for all a>0, that is Φ_y(a)=Φ_y(1)a^{-s/2}. Since Γ≥Γ(1)>0 on [0,1], μ(B(y,τ))≤C_yτ^s for all τ>0, for μ-a.e. y. Hence μ is absolutely continuous with respect to H^s on V (cover a set of H^s-measure zero by small balls, as in (c)), and H^s(supp μ)>0. The map Ψ_a from V to V-y_0 is real analytic: Γ is entire, |Γ(v)|≤Γ(Re v), and μ has polynomial growth. It vanishes on supp μ, a set of positive measure; so Ψ_a=0 on V for every a>0. Let Γ_1(v)=∫_v^∞Γ. The function F_a(x)=∫Γ_1(a|z-x|²)dμ(z) has on V the gradient 2aΨ_a=0, so it is constant on V. If ψ∈C_c(V), ∫ψdH^s=0, then 0=a^{s/2}∫_VF_aψdH^s=∫[a^{s/2}∫_VΓ_1(a|z-x|²)ψ(x)dH^s(x)]dμ(z)→c∫ψdμ as a→∞, c>0. So μ is a multiple of H^s on V. ∎

> **Lemma 3.** Let μ be a measure with 0∈supp μ and A_μ(y,τ)=0 for all y∈supp μ, τ>0. Then s is an integer and μ=cH^s restricted to a linear s-plane V, c>0.

*Proof.* **The basic kernels.** Let B∈C_c^{N+1}(ℝ^d), y∈ℝ^d. The function k(u)=(u·∇+s)B(y+u) is in C_c^N, and for |ω|=1
(2.2) ∫_0^∞k(ϱω)ϱ^{s-1}dϱ=∫_0^∞∂_ϱ(ϱ^sB(y+ϱω))dϱ=0.
So a dilate of a multiple of k is in 𝒦_0. For y∈supp μ we get
τ∂_τ[τ^{-s}∫B((z-y)/τ)dμ(z)]=-τ^{-s}∫[(u·∇+s)B]_{u=(z-y)/τ}dμ(z)=0,
so μ(y+τ(F-y))=τ^sμ(F) for all Borel sets F and τ>0. In particular supp μ is invariant under all dilations about each of its points. If y,z∈supp μ, y≠z, the rays from y through z and from z through y are in supp μ, hence the line through y and z. So supp μ is a linear subspace V. The dilation about 0 with the factor 1/2, followed by the dilation about v∈V with the factor 2, is x↦x-v; so μ is invariant under the translations by vectors of V, μ=cH^n on V, n=dim V. By homogeneity n=s. ∎

## 3. The case of bounded densities

Fix χ∈C_c^∞(B(0,1)), radial, radially non-increasing, χ=1 on B(0,½), and let W_μ(y,τ)=τ^{-s}∫χ((z-y)/τ)dμ(z), W_j=W_{μ_j}. By (2.2) |τ∂_τW_μ(y,τ)|≤CA_μ(y,τ), and by (1.4)
(3.1) |W_μ(y,τ)-W_μ(y,1)|≤C𝒜_μ(y)(τ+1/τ)^κ for all y,τ and all μ.
Let w_j=W_j(0,1). By (3.1) and (1.4), |W_j(0,τ)-w_j|≤C_η(τ+1/τ)^κ.

*In this section we assume that w_j is bounded along a subsequence, and derive a contradiction.* Then μ_j(B(0,R))≤(2R)^sW_j(0,2R)≤C(R), and after passing to a subsequence μ_j→μ weakly (tested with C_c(ℝ^d)).
(1) A_μ(0,1)=1. The set 𝒦_0 is relatively compact in the space of continuous functions with support in the closed unit ball; so ∫k dμ_j→∫k dμ uniformly for k∈𝒦_0. In the same way A_j(y,τ)→A_μ(y,τ) and R_τμ_j(y)→R_τμ(y), uniformly for (y,τ) in compact subsets of ℝ^d×(0,∞), and the limits are continuous. In particular μ≠0.
(2) 𝒜_μ<∞ μ-a.e. By (1.5), ∫ψ∫_{1/T}^Tϑ(τ)A_j(·,τ)²(dτ/τ)dμ_j≤C(R) for ψ∈C_c(B(0,R)), 0≤ψ≤1; let j→∞, then T→∞. By (3.1) (ii) of Lemma 2 holds.
(3) R_τμ(y)=0 for y∈supp μ and τ>0. By (1.6), ∫∫_{τ_1}^{τ_2}ψ|R_τμ|²(dτ/τ)dμ=0 for all ψ as in (2) and 0<τ_1<τ_2; use continuity.
(4) R_τμ(0)=0 for τ>0. Let ρ>0. By (1.3) there is for large j a radius r∈[ρ,2ρ] with ∫_{τ_1}^{τ_2}⟨|R_τμ_j|²⟩_{0,r}dτ/τ≤2/j, so there is y_j∈B(0,2ρ) with ∫_{τ_1}^{τ_2}|R_τμ_j(y_j)|²dτ/τ≤2/j. A limit point y of the y_j has |y|≤2ρ and R_τμ(y)=0 for τ_1≤τ≤τ_2. Let ρ→0.
By Lemma 2, s is an integer and μ=cH^s on an affine s-plane V. If p is the point of V next to 0, then 0=-p·R_τμ(0)=|p|²τ^{-s-1}∫φ(|z|/τ)dμ(z), so p=0 for large τ, 0∈V. In polar coordinates of V, ∫k dμ=c∫_{V,|ω|=1}∫_0^∞k(ϱω)ϱ^{s-1}dϱdω=0 for k∈𝒦_0. So A_μ(0,1)=0, in contradiction to (1).
If s is not an integer, (1)–(3) and Lemma 2 are already contradictory.

## 4. Unbounded densities: approximating planes

From now on w_j→∞. Let ν̃_j=μ_j/w_j. By (3.1) and (1.4) W_{ν̃_j}(0,τ)→1 for every τ>0; so
(4.1) c R^sw_j≤μ_j(B(0,R))≤C R^sw_j for R≥1, j≥j(R) (c, C depend only on s and χ).
Pass to a subsequence with ν̃_j→ν̃ weakly. A_{ν̃_j}(0,τ)=A_j(0,τ)/w_j→0, and by (1.5) ∫_{B(0,R)}𝒜_{ν̃_j}²dν̃_j=w_j^{-3}∫_{B(0,R)}𝒜_j²dμ_j≤C(R)w_j^{-2}→0. As in Section 3, (1),(2): A_ν̃(y,τ)=0 for ν̃-a.e. y and all τ, hence for all y∈supp ν̃. Moreover W_ν̃(0,τ)=1 for all τ, so 0∈supp ν̃. By Lemma 3, s is an integer (**so Proposition 1 is proved if s is not an integer**) and ν̃=c_0H^s on a linear s-plane V, where c_0 depends only on s and χ. Let e_1,…,e_s be an orthonormal basis of V.

**4.1. Differences of centres.** Let R≥1. I call B∈C_c^{N+1}(B(0,2R)) *R-normalized* if R^m|D^mB|≤1 for 0≤m≤N+1. For such B and |y|≤2R, (2.2) and the definition of A give
|∫[(z-y)·∇B(z)+sB(z)]dμ_j(z)|≤CR^sA_j(y,4R)≤CR^{s+κ}𝒜_j(y)
(the kernel (u·∇+s)B(y+u) lives in |u|<4R; rescaled to the unit ball it is bounded in C^N). Subtract this for y and for 0:
(4.2) |∫y·∇B dμ_j|≤C_ηR^{s+κ}(1+𝒜_j(y)) for y∈supp μ_j∩B(0,2R), B R-normalized.
This is the main tool: *a difference of two centres is a derivative in the direction of a chord of the support.*

**4.2. The planes V_{j,R}.** Let δ=δ(s,d,χ,ψ)>0 be small (ψ is the cut-off in 4.3), R=2^i, i=0,1,2,…, j≥j(R). By weak convergence μ_j(B(Re_l,δR))≥c_δR^sw_j, and by (1.5), (4.1) ∫_{B(0,2R)}𝒜_j²dμ_j≤C_ηR^{2κ+s}w_j. So there are y_l=y_l^{j,R}∈supp μ_j∩B(Re_l,δR), l=1,…,s, with 𝒜_j(y_l)≤C_ηR^κ. Let V_{j,R}=span(y_1,…,y_s). Then ||P_{V_{j,R}}-P_V||≤C_dδ, and every v∈V_{j,R} with |v|≤2R is Σc_ly_l with |c_l|≤4. By (4.2)
(4.3) |∫v·∇B dμ_j|≤C_ηR^{s+2κ} for v∈V_{j,R}, |v|≤2R, B R-normalized.

**4.3. Distance to the planes.** *For R=2^i, j≥j(R) and all y∈supp μ_j∩B(0,2R)*
(4.4) dist(y,V_{j,R})≤(C_η/w_j)R^{1+κ}(R^κ+𝒜_j(y)).
Proof. Let y^⊥ be the component of y orthogonal to V_{j,R}, y^⊥≠0, e=y^⊥/|y^⊥|, ψ∈C_c^∞(B(0,2)), 0≤ψ≤1, ψ=1 on B(0,1), B(z)=c_1R^{-1}(z·e)ψ(z/R), R-normalized for small c_1=c_1(d,N). By (4.2) and (4.3), |∫y^⊥·∇B dμ_j|≤C_ηR^{s+κ}(R^κ+𝒜_j(y)). On the other hand
y^⊥·∇B=c_1R^{-1}|y^⊥|[ψ(z/R)+R^{-1}(z·e)(e·∇ψ)(z/R)].
The integral of ψ(z/R) is ≥cR^sw_j by (4.1). The integral of |R^{-1}(z·e)(e·∇ψ)(z/R)| is at most C_dδR^sw_j for j≥j(R), uniformly in e⊥V_{j,R}: on V one has |z·e|≤C_dδ|z|, and ν̃_j→c_0H^s|_V. For small δ the sum is ≥½cR^sw_j, and (4.4) follows.

**4.4. Comparison of the planes.** (4.4) for 2R and y=y_l^{j,R} gives dist(y_l^{j,R},V_{j,2R})≤(C_η/w_j)R^{1+2κ}, so ||P_{V_{j,R}}-P_{V_{j,2R}}||≤(C_η/w_j)R^{2κ}. Sum over 1,2,4,…,R: with V_j:=V_{j,1}
(4.5) dist(y,V_j)≤(C_η/w_j)R^{1+κ}(R^κ+𝒜_j(y)) for y∈supp μ_j∩B(0,2R), R=2^i, j≥j(R);
(4.6) ∫_{B(0,2R)}dist(y,V_j)²dμ_j(y)≤(C_η/w_j)R^{s+2+4κ}, R=2^i, j≥j(R) (by (1.5), (4.1)).
From (4.6) and ν̃_j→c_0H^s|_V we get V_j→V. Choose rotations Θ_j→Id with Θ_jV_j=V and replace μ_j by its image under Θ_j. All quantities in (1.3) are invariant under rotations, and all statements above stay true. **So we assume V_j=V=ℝ^s×{0}**, write z=(z',z''), z'∈ℝ^s, z''∈ℝ^{d-s}, dist(z,V)=|z''|, and have the points y_l=y_l^{j,1}∈V∩supp μ_j close to e_l.

## 5. Unbounded densities: the linear limit problem

Let χ_0∈C_c^∞(ℝ^{d-s}), 0≤χ_0≤1, χ_0=1 for |z''|≤1, χ_0=0 for |z''|≥2. By (4.6), μ_j({z∈B(0,R): |z''|≥1})≤C(R)/w_j; such error terms are always covered by ∫_{B(0,R)}|z''|²dμ_j≤C(R)/w_j. Put f_j(z)=w_jz''; by (4.6)
(5.1) ∫_{B(0,2R)}|f_j|²dν̃_j≤C_ηR^{s+2+4κ} for R=2^i, j≥j(R).

**5.1. The tangential distributions G_j.** Fix ϕ_0∈C_c^∞((-1,1)^s) of product form with ∫ϕ_0=1. For ϕ∈C_c(ℝ^s) let L_j(ϕ)=∫ϕ(z')χ_0(z'')dμ_j(z), c_j=L_j(ϕ_0), G_j(ϕ)=L_j(ϕ)-c_j∫ϕ dz'. So G_j(ϕ_0)=0. If ϕ∈C_c^∞((-R,R)^s), then ϕ-(∫ϕ)ϕ_0=Σ_l∂_lβ_l with β_l∈C_c^∞((-R,R)^s), ||β_l||_{C^{N+1}}≤C(R)||ϕ||_{C^{N+1}} (integrate the variables one after the other). By (4.2) with y=y_l∈V, 𝒜_j(y_l)≤C_η, applied to multiples of B(z)=β(z')χ_0(z''),
(5.2) |∫∂_v(βχ_0)dμ_j|≤C(R)||β||_{C^{N+1}} for v∈V, |v|≤1; hence |G_j(ϕ)|≤C(R)||ϕ||_{C^{N+1}}, j≥j(R).
Here C(R) does not depend on j. So a subsequence converges to a distribution G on ℝ^s, uniformly on bounded subsets of C_c^{N+2}((-R,R)^s).

**5.2. G=0.** For u'∈ℝ^s let K'_τ(u')=τ^{-s-1}u'φ(|u'|/τ). φ(√v) is a smooth function of v≥0 with bounded support, so |φ(|x-z|/τ)-φ(|x'-z'|/τ)|≤C(τ)|x''-z''|², and both terms vanish for |x'-z'|≥2τ. Therefore, for x∈B(0,R)∩supp μ_j and τ_1≤τ≤τ_2, the component of R_τμ_j(x) along V is
(5.3) ∫K'_τ(x'-z')χ_0(z'')dμ_j(z)+O(|x''|²μ_j(B(0,R'))+∫_{B(0,R')}|z''|²dμ_j)=G_j(K'_τ(x'-·))+O(w_j^{-1}(1+|f_j(x)|²)),
R'=R'(R,τ_2), because ∫K'_τ=0. By (1.6) divided by w_j, ∫_{τ_1}^{τ_2}∫_{B(0,R)}|R_τμ_j|²dν̃_jdτ/τ→0. With (5.1): ∫_{τ_1}^{τ_2}∫_{B(0,R)}|G_j(K'_τ(x'-·))|dν̃_j(x)dτ/τ→0. The integrand converges to |G(K'_τ(x'-·))| uniformly on compact sets, and ν̃_j→c_0H^s|_V. So G(K'_τ(x'-·))=0 for all x'∈ℝ^s, τ>0. Now K'_τ=-∇Φ_τ, Φ_τ(u')=τ^{1-s}Φ_1(u'/τ), Φ_1(u')=∫_{|u'|}^∞ϱφ(ϱ)dϱ∈C_c^∞(ℝ^s), Φ_1≥0, ∫Φ_1>0. Hence ∇(Φ_τ*G)=0. For ϕ∈C_c^∞ with ∫ϕ=0 this gives G(Φ_τ*ϕ)=0, and τ→0 (after division by ∫Φ_τ) gives G(ϕ)=0. As G(ϕ_0)=0, G=0.

**5.3. The normal functions.** By (5.1) the vector measures f_jν̃_j have locally bounded variation, and (subsequence) f_jν̃_j→f·c_0H^s|_V weakly, with f∈L²_loc(ℝ^s;ℝ^{d-s}) and
(5.4) ∫_{|z'|<2R}|f|²dz'≤C_ηR^{s+2+4κ}, R=2^i.
The normal component of R_τμ_j(x) is τ^{-s-1}∫(f_j(x)-f_j(z))φ(|x-z|/τ)dν̃_j(z), since x''-z''=(f_j(x)-f_j(z))/w_j. Replace φ(|x-z|/τ) by φ(|x'-z'|/τ)χ_0(z''). For x∈B(0,R), |x'-z'|<2τ and |z''|≤2 the difference is ≤C|x''-z''|²≤C|x''-z''|=Cw_j^{-1}|f_j(x)-f_j(z)|; for |z''|>1 use 1≤|z''|. The error is O(w_j^{-1}(1+|f_j(x)|²)). As in 5.2,
∫_{τ_1}^{τ_2}∫_{B(0,R)}|f_j(x)a_j(x',τ)-b_j(x',τ)|dν̃_j(x)dτ/τ→0,
a_j=∫φ(|x'-z'|/τ)χ_0(z'')dν̃_j(z)→a(τ)=c_0∫_{ℝ^s}φ(|u'|/τ)du', b_j=∫φ(|x'-z'|/τ)χ_0(z'')f_j(z)dν̃_j(z)→b(x',τ)=c_0∫φ(|x'-z'|/τ)f(z')dz', uniformly on compact sets. Multiply by ψ_1(x')χ_0(x'')ψ_2(τ) with continuous ψ_1,ψ_2 of compact support and pass to the limit: a(τ)f(x')=b(x',τ) for a.e. (x',τ). So f is (a.e.) equal to its mean f*φ(|·|/τ)/∫φ(|·|/τ), for a.e. τ, then for all τ by continuity. Hence f∈C^∞, and Taylor's formula as τ→0 gives Δf=0. By (5.4), |D²f(x')|≤CR^{-2}(R^{-s}∫_{B(x',R)}|f|²)^{1/2}≤C_ηR^{-1+2κ}→0. So f(z')=Lz'+f_0 with a linear map L.

## 6. High frequencies and the end of the proof of Proposition 1

**6.1. Expansion of a kernel.** Let k∈𝒦_0, 0<τ≤1. Taylor's formula in z'' (N≥2) and k(z/τ)=k(z/τ)χ_0(z'') give, with ∂''k·f=Σ_l∂_{z''_l}k f^{(l)},
(6.1) ∫k(z/τ)dμ_j=G_j(k(·/τ,0))+τ^{-1}∫∂''k(z'/τ,0)·f_j(z)χ_0(z'')dν̃_j(z)+O(C(τ)∫_{B(0,3)}|z''|²dμ_j),
because ∫_{ℝ^s}k(z'/τ,0)dz'=0 (polar coordinates). The error is O(C(τ)/w_j), uniformly in k.
*(i) For every linear L: ∫∂''k(z',0)·Lz'dz'=0.* For ε∈ℝ, ∫k(z',εLz')dz'=∫_{S^{s-1}}∫_0^∞k(ϱ(ω,εLω))ϱ^{s-1}dϱdω=0, since the inner integral vanishes along every ray. Differentiate at ε=0.
*(ii) f_0=0.* Suppose f_0≠0, e=f_0/|f_0|∈V^⊥, and take k(z)=ε_0(e·z)g(|z|), g∈C_c^∞((0,1)), ∫gϱ^sdϱ=0, ∫gϱ^{s-1}dϱ=1, ε_0>0 so small that k∈𝒦_0. Here k(·,0)=0 and ∂''k(z',0)=ε_0g(|z'|)e. By (6.1), 5.3 and (i), τ^{-s}∫k(z/τ)dμ_j→c_0ε_0|S^{s-1}||f_0|τ^{-1} as j→∞. By (1.4) the left side is ≤A_j(0,τ)≤C_ητ^{-κ}. So |f_0|≤C_ητ^{1-κ} for all τ∈(0,1], a contradiction.
*(iii)* By (i), (ii) and 5.3, sup_{k∈𝒦_0}|∫∂''k(z',0)·f_jχ_0dν̃_j|→0: the functions ∂''k(·,0), k∈𝒦_0, are relatively compact in C_c (N≥2), and f_jν̃_j→f c_0H^s|_V weakly.

**6.2.** > **Lemma 4.** There are C_η, j_0 with |G_j(ϕ)|≤C_η||ϕ||_{C^1} for all ϕ∈C_c^1(ℝ^s) with support in {|x|≤2} and all j≥j_0.

**6.3. End of the proof, given Lemma 4.** The functions k(·,0), k∈𝒦_0, are supported in the unit ball of ℝ^s and relatively compact in C^1. G_j→0 on C_c^∞ by 5.2, and by Lemma 4 G_j→0 uniformly on this set (approximate it up to ε in C^1 by finitely many ϕ∈C_c^∞ with support in {|x|≤2}). So all terms of (6.1) with τ=1 tend to 0 uniformly in k∈𝒦_0, that is A_j(0,1)→0. This contradicts (1.3). ∎ (Proposition 1, Theorem 1)

**6.4. Proof of Lemma 4: decomposition.** Let w=w_j, μ=μ_j, ||ϕ||_{C^1}=1; by mollification (G_j is a finite measure on bounded sets) we may assume ϕ∈C_c^∞, |x|<3 on supp ϕ. All constants are ≤C_η. Let R_1=R_1(d) be a large power of 2 (R_1≥16√d+64 is enough). We know for j≥j_0:
(6.2) ∫_{B(0,R_1)}(1+𝒜_j)²dμ≤Cw, ∫_{B(0,R_1)}|z''|²dμ≤C/w, |W_j(y,τ)-w|≤C(1+𝒜_j(y))τ^{-κ} for y∈supp μ∩B(0,R_1), 0<τ≤1 (and for 1≤τ≤R_1, without the factor τ^{-κ}).
For the last one: W_j(y,1)-W_j(0,1)=-∫_0^1∫y·∇χ(z-θy)dμ(z)dθ=O(1+𝒜_j(y)) by (4.2), and (3.1).
Let ρ∈C_c^∞(B^s(0,1)) be radial, ρ≥0, ∫ρ=1, ρ_τ=τ^{-s}ρ(·/τ). As ∂_τρ_τ=-div(q_τ), q_τ(x)=τ^{-1}xρ_τ(x), with τ_0=1/w
ϕ=ρ_1*ϕ+∫_{τ_0}^1div Q_τdτ+(ϕ-ρ_{τ_0}*ϕ), Q_τ=q_τ*ϕ.
q_τ is odd with ||q_τ||_1≤C; so |∇^mQ_τ|≤C_mτ^{1-m} for m≥0 (m=0: ∫q_τ=0; m≥1: Q_τ's derivatives of order m are (∇^{m-1}q_τ)*∇ϕ).
|G_j(ρ_1*ϕ)|≤C by (5.2). ∫(ϕ-ρ_{τ_0}*ϕ)=0, |ϕ-ρ_{τ_0}*ϕ|≤Cτ_0, so |G_j(ϕ-ρ_{τ_0}*ϕ)|=|L_j(·)|≤Cτ_0w=C. It remains to show
(6.3) |L_j(div Q_τ)|≤C(τ^{-κ}+τ^{-2}w^{-1}) for 1/w≤τ≤1,
because ∫_{1/w}^1(τ^{-κ}+τ^{-2}w^{-1})dτ≤C.

**6.5. Proof of (6.3): localization.** Fix τ∈[1/w,1]. Let {η_ℓ}_{ℓ∈ℤ^s} be a smooth partition of unity on ℝ^s, supp η_ℓ⊂Q_ℓ=τ(ℓ+(-1,1)^s), |∇^mη_ℓ|≤C_mτ^{-m}, and β_ℓ=η_ℓQ_τ (vector valued), |∇^mβ_ℓ|≤C_mτ^{1-m}. Let p_ℓ=(τℓ,0)∈ℝ^d, K=4√d+8, U_ℓ=B(p_ℓ,Kτ), U_ℓ°=B(p_ℓ,Kτ/2); so Q_ℓ×{|z''|≤2τ}⊂U_ℓ°. Only the ℓ with Q_ℓ∩supp Q_τ≠∅ are used; then U_ℓ⊂B(0,R_1). The U_ℓ overlap at most C_d times. Put
m_ℓ=τ^{-2}∫_{U_ℓ}|z''|²dμ, so Σm_ℓ≤Cτ^{-2}w^{-1} by (6.2).
First replace χ_0(z'') by χ_0(z''/τ): since |div Q_τ|≤C and the difference vanishes unless τ≤|z''|≤2,
L_j(div Q_τ)=Σ_ℓI_ℓ+O(τ^{-2}∫_{B(0,R_1)}|z''|²dμ), I_ℓ=∫div β_ℓ(z')χ_0(z''/τ)dμ(z); the error is O(τ^{-2}w^{-1}). Trivially |I_ℓ|≤Cμ(U_ℓ°).

*Two centres.* Let b be a component of β_ℓ, B(z)=b(z')χ_0(z''/τ), M=∫∇'b(z')χ_0(z''/τ)dμ∈ℝ^s, and y_1,y_2∈supp μ∩U_ℓ. As in 4.1 (at the scale τ; |B|≤Cτ, and the kernels live in |u|<2Kτ)
|∫(y_2-y_1)·∇B dμ|≤Cτ^{s+1}(A_j(y_1,2Kτ)+A_j(y_2,2Kτ)),
(y_2-y_1)·∇B=(y_2'-y_1')·∇'b(z')χ_0(z''/τ)+b(z')τ^{-1}(y_2''-y_1'')·(∇χ_0)(z''/τ), and the last term is O(τ) and vanishes unless |z''|≥τ, z∈U_ℓ. So
(6.4) |(y_2'-y_1')·M|≤Cτ[τ^s(A_j(y_1,2Kτ)+A_j(y_2,2Kτ))+m_ℓ].

*Good ℓ.* Let c_1,c_2>0 be small (fixed below). Call ℓ good if μ(U_ℓ)≥c_1wτ^s and ∫∫_{U_ℓ×U_ℓ}|(y_2'-y_1')·e|dμ(y_1)dμ(y_2)≥c_2τμ(U_ℓ)² for all unit vectors e∈ℝ^s. Integrate (6.4) over U_ℓ×U_ℓ and divide by c_2τμ(U_ℓ)²:
|M|≤C[τ^sμ(U_ℓ)^{-1}∫_{U_ℓ}A_j(y,2Kτ)dμ+m_ℓ]≤C[w^{-1}∫_{U_ℓ}A_j(y,2Kτ)dμ(y)+m_ℓ].
Since |I_ℓ|≤Σ_b|M|, A_j(y,2Kτ)≤Cτ^{-κ}𝒜_j(y) and ∫_{B(0,R_1)}𝒜_jdμ≤Cw (6.2),
Σ_{ℓ good}|I_ℓ|≤C(τ^{-κ}+τ^{-2}w^{-1}).

*Bad ℓ.* Let 𝒯 be the set of all y∈supp μ∩B(0,R_1) with ½w≤W_j(y,τ')≤2w for c_2τ≤τ'≤4K. By (6.2) and Chebyshev's inequality, μ(B(0,R_1)∖𝒯)≤C(c_2)w^{-1}τ^{-κ}∫_{B(0,R_1)}(1+𝒜_j)dμ≤C(c_2)τ^{-κ}. **Claim:** if ℓ is bad, then
(6.5) μ(U_ℓ°)≤8μ(U_ℓ∖𝒯)+C(c_2)m_ℓ.
Then Σ_{ℓ bad}|I_ℓ|≤CΣ_{ℓ bad}μ(U_ℓ°)≤C(τ^{-κ}+τ^{-2}w^{-1}), and (6.3) is proved.
*Proof of the claim.* Suppose μ(U_ℓ°)>8μ(U_ℓ∖𝒯) and m_ℓ≤(c_2²/8)μ(U_ℓ°). There is y∈𝒯∩U_ℓ°, and B(y,Kτ/2)⊂U_ℓ gives μ(U_ℓ)≥(Kτ/2)^sW_j(y,Kτ/2)≥c_1wτ^s if c_1=c_1(s,d). If ℓ were bad, there would be a unit vector e and then y_1∈U_ℓ with ∫_{U_ℓ}|(y'-y_1')·e|dμ(y)<c_2τμ(U_ℓ). Let Y be the set of the y∈U_ℓ∩𝒯 with |(y'-y_1')·e|<4c_2τ and |y''|≤c_2τ. Then
μ(U_ℓ∖Y)≤¼μ(U_ℓ)+c_2^{-2}m_ℓ+μ(U_ℓ∖𝒯)≤(¼+⅛+⅛)μ(U_ℓ), so μ(Y)≥½μ(U_ℓ)≥½c_1wτ^s.
But Y is covered by C_dc_2^{-(s-1)} balls of radius c_2τ that meet Y; such a ball has the measure ≤μ(B(y,2c_2τ))≤(4c_2τ)^sW_j(y,4c_2τ)≤C(c_2τ)^sw, y∈Y⊂𝒯. So μ(Y)≤C_dc_2wτ^s, a contradiction if c_2 is small, depending on d and s only. ∎ (Lemma 4)

## 7. Theorem 2 and Corollary 3

[A], [A2], [A3], [AUDIT] are `constructor_A.md` (md5 2a324db2…), `constructor_A2.md` (2e1548fb…), `constructor_A3.md` (a0a61009…) and `AUDIT.md` (b28d7582…) in `targets/square-function-sio-direct/`. I use them as audited texts; I have not checked their proofs again.

**7.1. 0<s≤1.** Theorem 2 is Theorem 2 of [A] (all d≥2; [AUDIT], Part 1: valid, two proofs).

**7.2. 1<s<d.** Let t_i=2^{-i}, let Y_{lm}, m≤D_l, be an orthonormal basis of the real spherical harmonics of degree l, and
𝒰_{l,i}(x)=sup_η|(∫t_i^{-s}η(|x-y|/t_i)Y_{lm}((y-x)/|y-x|)dν(y))_m|,
the supremum over η∈C_c^{N_0}((1/16,16)), ||η||_{C^{N_0}}≤1, ∫_0^∞ηϱ^{s-1}dϱ=0 ([A2], 4.1). We may take N_0≥4 (a larger N_0 makes 𝒰_{l,i} smaller, and [A2], 7.2 needs only some N_0).
*Input from [A3].* In [A3] positivity of (s,d) is used only through Lemma 2 there, that is for the bound of Σ_{t_i≥16δ}∫𝒰_{l,i}²dν. This is recorded as erratum 3 (G3) of [A3]: Proposition 3 and Steps 1–6 of the proof of Proposition 4 hold for all 1<s<d and every A, if Q_δ is replaced by
Q'_δ=Λ²ν(ℝ^d)+Σ_l(1+l)^{-A}Σ_{t_i≥16δ}∫𝒰_{l,i}²dν
(the constants, and the number M of derivatives of K, depend on A). With this change, Section 5(a) of [A3] gives
(7.1) ∫|T_{K,δ}ν|²dν≤C_A Q'_δ for all δ>0, K∈𝒦(s,M), M=M(s,d,A).
Section 5(b) of [A3] is not needed.
*Theorem 1 bounds Q'_δ.* For η as above let k(z)=η(16|z|)Y_{lm}(z/|z|). It is supported in the unit ball, ∫_0^∞k(ϱω)ϱ^{s-1}dϱ=16^{-s}Y_{lm}(ω)∫ηϱ^{s-1}dϱ=0, and ||k||_4≤C(1+l)^{C_0}, C_0=C_0(d). So c(1+l)^{-C_0}k∈𝒦_0 (with N=4), and with D_l≤C(1+l)^{d-2} and (1.2)
𝒰_{l,i}(x)²≤C(1+l)^{C_1}A_ν(x,16t_i)²≤C(1+l)^{C_1}∫_{16t_i}^{32t_i}A_ν(x,τ)²dτ/τ.
Sum over i∈ℤ, integrate, and use Theorem 1: Σ_i∫𝒰_{l,i}²dν≤C(1+l)^{C_1}(∫S_ν²dν+Λ²ν(ℝ^d)). Take A=C_1+2. Then Q'_δ≤C(∫S_ν²dν+Λ²ν(ℝ^d)), and (7.1) is Theorem 2. ∎
So no absorption argument for the Riesz transform is needed any more, and no condition on the pair (s,d).

**7.3. Corollary 3.** *Growth.* μ(B(x,r))≤C𝒩r^s for all x, r: [A], Section 2. (Its proof is written for 0<s≤1, but it uses only φ≥1 on [0,1), an integer m≥6 with (m/3)^s≥4, and that μ has no atoms; so it holds for every s>0, see also [AUDIT], Part 1.) If 𝒩=0, then μ=0.
*Testing.* Let Q be a cube, ν=1_Qμ. It is finite with growth C𝒩, and S_ν=𝒮_μ1_Q, so ∫S_ν²dν≤∫|𝒮_μ1_Q|²dμ≤𝒩²μ(Q). By Theorem 2, ∫_Q|T_{K,δ}(1_Qμ)|²dμ≤C𝒩²μ(Q) for all cubes Q, all δ>0, K∈𝒦(s,M).
*T1.* K is odd, |K(u)|≤|u|^{-s}, |∇K(u)|≤C|u|^{-s-1}. By the T1 theorem for measures with growth and without doubling condition (Nazarov–Treil–Volberg; in the form "growth and testing on all cubes": Tolsa, Eur. Math. Soc. 2005, Theorem 4; for all real s: Tolsa, Adv. Math. 164 (2001), Theorem 1.3; these are the references of the sheet) the operators f→T_{K,δ}(fμ) are bounded on L²(μ) uniformly in δ. For 𝒩=1 the bound is a constant C(s,d,φ); the general case follows by applying this to μ/𝒩 (𝒮_{cμ} on L²(cμ) has the norm c𝒩, and T_{K,δ} scales in the same way). ∎

## 8. Remarks

**8.1. Condition (iv).** The proof of Theorem 1 uses neither the Wolff energy nor the Jones energy, and no other result of the source; Theorem 2 and Corollary 3 use in addition only the audited texts (none of which uses (iv) in the parts quoted) and the T1 theorem. For full disclosure: (a) the proof of Proposition 1 is by contradiction and compactness at one point and one scale, so the constant C in Theorem 1 is not explicit; (b) planes do occur: as the limits in Sections 3, 4 and as approximating planes at one scale in Section 4. The quantity ∫|z''|²dμ_j in (4.6) is a β-number of the measure μ_j at one scale; such numbers are only used to pass to the limit, they are never summed over scales and points, and no estimate for their sum is proved or used.

*Consequence for the question of the source.* (iii)⇒(i) holds for all 0<s<d by Corollary 3, (i)⇒(ii) is trivial, and (ii)⇒(iii) is the known argument with random signs; so (i), (ii), (iii) are equivalent without passing through (iv). Whether a proof by compactness counts as the direct proof that the authors have in mind is a matter of taste; I state it openly.

**8.2. What is used of the hypotheses.** Only N≥2 is needed (relative compactness of {k(·,0)} in C^1, Taylor's formula with a quadratic remainder). Proposition 1 holds for all locally finite measures; the growth of ν enters only through the ends of the range of t. In Theorem 1 the averages A_ν can be replaced by the weighted averages 𝐀[ν] of Section 1.

**8.3. Why the η-term in Proposition 1 is necessary.** (1) Parallel s-planes with equal distances: S_ν=0, but A_ν≈1 at the scale of the distance; the density is not bounded at one of the two ends of the scales, and there A_ν is large. (2) s=2, d=3, ν= the surface measure on the graph of εx_1x_2, |x|<1/ε: R_tν=O((εt)^3) at 0, but A_ν(0,t)≈εt (kernels of degree 3), since x_1x_2 is harmonic. In both cases A_ν grows at least like t^{±1}, and this is the reason for the weights ϑ with the exponent 2κ<2.

**8.4. Simple cases, tested before the proof** (`n058_blind_code_2/simple_cases.py`, floating point; lower bound I_A of the left side with 5 kernels, d=2, discrete measures). The ratio I_A/(∫S_ν²dν+Λ²ν) was between 0.001 and 0.03 for: a segment, two crossing segments, 8 and 24 parallel segments, a graph with zigzags at 6 scales, the 4-corner Cantor set (s=1) with 3, 4, 5 generations, the Cantor set with ratio 0.4 (s=1.51), a segment and a square with s=1.5. For the Cantor sets both sides grow linearly in the number of generations. No sign of a counterexample.

**8.5. Not done.** No explicit constant. No proof of Theorem 1 without compactness. The proofs of the quoted parts of [A], [A2], [A3] and of the T1 theorem were not checked again. The bound of ∫∫A_ν² by ∫|T_{K,δ}ν|²dν (K the Riesz kernel) instead of ∫S_ν²dν is not treated: the argument uses |R_τν|² at every single scale.
