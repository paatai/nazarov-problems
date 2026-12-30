Curated by Paata Ivanisvili

# N108, second part: statements for a blind reconstruction (level 1)

Do not open: `targets/projection-fixed-points-3/constructor_A2.md`, `EX/targets/projection-fixed-points-3/`, any file `n108_A2_*audit*`. You may read and quote the sheet `problems/N108-*/problem.tex` and the first part (`targets/projection-fixed-points-3/constructor_A.md`, AUDIT.md).

**Notation.** All bodies are origin-symmetric convex bodies in R^d, d >= 3. ΠK is the projection body, S_K the surface area measure, f_K its density. 𝒦_+^d: the bodies K for which S_K has a continuous positive density. A *solution* is a body K with Π²K = Π(ΠK) = cK for some c > 0. V mixed volume, Π(L,M) mixed projection body (d = 3), P(L) = |ΠL|/|L|^{d-1}, B the unit ball. H a hyperplane (linear), a ≠ 0 a linear form with kernel H, e a vector with a(e) = 1, K_s = {q ∈ H : q+se ∈ K} for |s| < h = h_K(a).

**Lemma 9.1.** Let K ∈ 𝒦_+^d be a solution. Let v be a function on ∂K, integrable with respect to dm = dS_{K_s}(ω)ds (the measure of the normals X = (−∂_s h_{K_s}(ω), ω) at the boundary points over the height s, ω ∈ S(H*)), and let S_t be the measure of the vectors X + t·v·a. Then the volume of the zonoid with support function ½∫|x·X|dS_t is a convex function of t; its derivative at t = 0 is c∫v(y)a(y)dm(y).

**Claim 7.** Let K, K′ ∈ 𝒦_+^d be solutions with h_K(a) = h_{K′}(a) and K′_s = K_s + τ(s) for |s| < h. Then τ(s) = sb for some b ∈ H; so K′ is the image of K under the linear shear y ↦ y + a(y)b.
**Corollary 7a.** Let g ∈ GL(H) map each section K_s of the solution K ∈ 𝒦_+^d to a translate of K_s. Then a linear map of R^d that is g on H and the identity on R^d/H maps K to K. In particular, if all sections parallel to H are centrally symmetric, their centres lie on a line. In R³: if this holds for infinitely many planes H, K is an ellipsoid.
**Claim 8.** Let K ∈ 𝒦_+^d be a solution, and let the sections of K parallel to one hyperplane be homothetic to each other. Then K is an ellipsoid. (Includes: a solution in 𝒦_+^d that is a body of revolution is an ellipsoid. Give your own proof or an exact reference.)
**Claim 10 (d = 3).** Let K ∈ 𝒦_+^3 be a solution, N = ΠK, F a GL(3)-invariant functional on convex bodies, differentiable at K and N, DF(K)[g] = V(K,g,α). If F(ΠL) ≥ F(L) for all L near K and near N, then α is in the kernel of the second variation of P at K. If this kernel contains only the directions of the orbit GL(3)K, then DF(K) = 0.

**For a body L ⊂ R³** put (minima over centred ellipsoids E)
𝔰(L) = min_E V(L,L,E)/(|L|^{2/3}|E|^{1/3}), 𝔴(L) = min_E V(L,E,E)/(|L|^{1/3}|E|^{2/3}), 𝔱(L) = min_E V(L,L,E)V(L,E,E)/(|L||E|).
**Claim 1.** 𝔴(ΠL)³ = 𝔰(L)³·P(B)/P(L) for every L. If K is a solution, then 𝔱(ΠK) = 𝔱(K).
**Claim 2.** Consider for projection bodies L ∈ 𝒦_+^3: (N) V(L,E,Π²L)·|L| ≤ V(L,L,E)·|ΠL|, E the minimizer of V(L,L,E) for fixed |E|; (S) 𝔰(ΠL) ≤ 𝔰(L); (W) 𝔴(ΠL) ≤ 𝔴(L); (T) 𝔱(ΠL) ≤ 𝔱(L). Then (W) for all L implies (S) for all L; and if one of the four holds with equality only for ellipsoids, every solution in 𝒦_+^3 is an ellipsoid.
**Claim 3.** Suppose that (W) holds for all zonotopes L ⊂ R³ (no statement on equality). Let K ∈ 𝒦_+^3 be a solution, and let E₁, E₂, |E_i| = |B|, minimize V(K,E,E) and V(K,K,E). Then f_K = 2a·s(K,E₂) − b·f_{E₁}, a = |K|/V(K,K,E₂), b = |K|/V(K,E₁,E₁) (s(K,E) the density of the mixed area measure S(K,E)); and if E₁ = E₂, then K is an ellipsoid.
**Claim 4.** For n ∈ S², |t| ≤ h_L(n), let L_n(t) ⊂ n^⊥ be the section L∩{x·n = t} translated by −tn. Then Π²L = 2∫_{S²}∫_{−h_L(n)}^{h_L(n)} L_n(t)dt dS_L(n) (Minkowski integral). So K is a solution iff the Minkowski mean of the sections K∩{x·n = s·h_K(n)}, n distributed by the cone-volume probability measure and s uniform on [−1,1], is homothetic to K; the mean is then (P(K)/12)K.
**Claim 5.** For x, n ∈ S² let a(x,n) be the area of the image of K under y ↦ (x·y/h_K(x), n·y/h_K(n)); V̄_K the cone-volume probability measure. (a) E_{n~V̄_K}a(x,n) = h_{Π²K}(x)/(3|K|h_K(x)) for every K and x, and P(K) = 3E_{x,n~V̄_K}a(x,n). (b) If K is a solution, k(x,n) = 1 − (3/P(K))a(x,n) is a positive definite kernel with k(x,x) = 1 and E_{n~V̄_K}k(x,n) = 0, and V̄_K maximizes ∬a dm dm among the probability measures m on S².
**Claim 6.** Let K ⊂ R³ be a solution and E an ellipsoid, |K| = |E|, ρ³ = P(K)/P(B). Then V(K,E,E) ≥ ρ|K| and V(K,K,E) ≥ ρ²|K|.

**Task.** Prove or refute each statement independently. Order: Lemma 9.1, Claims 7, 8, Corollary 7a, 10, 1, 2, 4, 5, 6, 3.
