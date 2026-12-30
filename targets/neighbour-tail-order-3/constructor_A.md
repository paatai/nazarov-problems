Curated by Paata Ivanisvili

# N066: near-connections of bounded length cost e^{-cT} each

Target `neighbour-tail-order-3`, constructor A. Started 29 December 2026, 21:30 PT; this version 30 December 2026, 01:20 PT.

**Status: PARTIAL. Question 12.4 is NOT answered; the best bound for P{N_z >= N} itself is still Ce^{-cN}.** What is treated here: near-connections between saddles whose path stays in a disc of a fixed radius D. Longer ones are not controlled.

## 1. Claims

**Notation.** As in `targets/neighbour-tail-upper/constructor_A.md` (quoted as [Up]): f the GEF, U = log|f| - |z|^2/2, X = -grad U, basins B(e), travel time T(w), N_z, saddles, T-thin saddles; P* = outer probability. S_w = w+[-1/2,1/2)^2, w in Z[i], are the unit cells, and f_w(ζ) = f(w+ζ)exp(-ζ conj(w) - |w|^2/2), so U_{f_w}(ζ) = U_f(w+ζ).

**Regular functions.** Let D >= 2, K >= 2. R(D,K) is the set of all F that are analytic in D(0,4D) and satisfy, with G_F = F' - conj(ζ)F and J_F = |F''-conj(ζ)F'|^2 - |F|^2 (the Jacobian of G_F),
 (R1) |F| <= K in D(0,4D); (R2) |F|+|F'| >= 1/K, and (R3) max(|G_F|,|J_F|) >= 1/K on the closed disc of radius 3D.
A cell S_w is (D,K)-regular if f_w is in R(D,K). Almost surely every cell is (D,K)-regular for some K (simple zeros, nondegenerate critical points).

**Thin and short.** Let s be a saddle, δ one of its descending separatrices, e the zero at which δ ends.
 (s,e) is *strongly T-thin* if T(w) >= T for all w in B(e)∩D(s,1). (The thin saddles in [Up, Theorem 1] have this property with e = e_k.)
 An *admissible arc* for (s,e) is an arc J of a level curve of U, J in D(s,1), without critical points of U, with a point y of δ in its interior, such that both components of J\{y} contain points outside B(e). Let I be the component of J∩B(e) that contains y. As in [Up, Theorem 4(a)] the two ends of I lie on ascending separatrices σ^+, σ^- of saddles p^+, p^- with U(p^±) < U(y): the ends are in the boundary of B(e), so they are in no basin and are neither zeros nor critical points, and (F1) of [Up] applies.
 (s,e) is **D-short** if for every admissible arc J at least one of the two parts of σ^± from J down to p^± is contained in D(s,D).

> **Theorem A (price).** For D, K there are C, c > 0 and R such that for all T >= 1, m >= 1 and all w_1,...,w_m in Z[i] with mutual distances >= R: the outer probability that every cell S_{w_j} is (D,K)-regular and contains a saddle s with a zero e such that (s,e) is strongly T-thin and D-short is at most (C e^{-cT})^m.
>
> **Theorem B (tame neighbours).** Let N_z^{D,K} be the largest n for which there are different zeros b_1,...,b_n ≠ a_z and saddles s_1,...,s_n in (D,K)-regular cells such that s_k has one descending separatrix that ends at a_z and one that ends at b_k, and (s_k,a_z), (s_k,b_k) are D-short. Then P*{N_z^{D,K} >= N} <= C exp(-c N^{7/5}) for all N >= 1, with C, c > 0 depending on D, K.
>
> **Theorem C (short near-connections are never cheap).** For D >= 2, A >= 1, θ in (0,1] there is C = C(D,θ,A) such that for all N >= 1 and T = c_0 N^{2/3} A^{-2/3} (c_0 from [Up, Theorem 1]): the outer probability that N_z >= N and that for some choice of s_1,...,s_N as in [Up, Theorem 1] at least θN of the s_k have an e in {a_z,b_k} with (s_k,e) strongly T-thin and D-short is at most C e^{-AN}. No regularity is assumed.

*Meaning of C.* See Corollary 1 in Section 9: if P{N_z >= N} >= e^{-AN} for infinitely many N, then for every D and every θ > 0 the typical configuration has at least (3/4-θ)N thin saddles s both of whose near-connections leave the disc D(s,D).

## 2. Claim ledger
| Claim | Status |
|---|---|
| Lemmas 0-4, Theorem A | [proof given], Sections 4-7; checked once by the author, not audited |
| Lemmas 5, 6 (irregular cells, number of saddles) | [proof given], Section 8; not audited; uses (G3) |
| Theorems B, C, Corollaries 1, 2 | [proof given], Section 9; not audited; Theorem C uses (G4), B and Corollary 1 use [Up, Theorem 1] |
| Any improvement of P{N_z >= N} <= Ce^{-cN} | NOT proved |

## 3. Facts used
(F1)-(F6) and Theorems 1, 4 of [Up]; [AT] = `paper/allocation-tails/main.tex`: covariance bound (e:cov), Lemma l:size, the proof of Theorem t:chains (Steps 2, 3).
**(G1)** Stable manifold theorem with parameters, and smooth dependence of flows on parameters in a Banach space.
**(G2)** (Lavrentiev) If Γ is a compact arc in C, the polynomials are dense in C(Γ).
**(G3)** (Khavinson-Neumann, Proc. AMS 134 (2006), 1077-1085) If r is a rational function of degree d >= 2, then conj(z) = r(z) has at most 5d-5 solutions.
**(G4)** (chains) Let R_1 be an odd integer >= 101. The outer probability that a compact connected set with (K1), (K3) of [AT, t:chains] meets at least n >= 50 of the R_1-cells is at most Σ_{n'>=n} 2e^{-κ(R_1)n'}, with κ(R_1) -> infinity as R_1 -> infinity. (Read off from Step 3 there: the sum over the connected families of n' cells is at most e^{5n'}·2^{n'}·(b_1^{n'/100}+b_2^{n'/100}), where both brackets b_1, b_2 tend to 0 as R_1 -> infinity.)

## 4. The local picture for regular functions
Fix D, K. C_*, c_* > 0 depend only on D, K and may change. 𝓑 is the Banach space of bounded analytic functions in D(0,4D) with the sup norm; R(D,K) is a subset of 𝓑. For F in 𝓑 write U_F, X_F = ζ - conj(F'/F) = -conj(G_F/F). For real differentiation: DX_F(ζ)v = v - conj(b v), b = (F'/F)'(ζ). By Cauchy's estimates, if F is in R(D,K) and ||H-F|| <= c_*, then H is in R(D,2K). By Montel's theorem every sequence in R(D,2K) has a subsequence that converges locally uniformly in D(0,4D), with all derivatives, and the limit is in R(D,2K), because (R1)-(R3) are closed conditions.

**Lemma 0.** There are ρ in (0,1/20), C_*, c_* such that for every F in R(D,2K), in the disc |ζ| <= 5D/2:
(a) If the forward trajectory of ζ does not end at a zero of F, then |F(ζ)| >= c_*.
(b) At a critical point p of U_F: |F(p)| >= c_* and ||b|-1| >= c_*, b = (F'/F)'(p). DX_F(p) is symmetric with eigenvalues 1±|b|. If |b| < 1, p is a local maximum. If |b| > 1, p is a saddle; then the eigenvalues are λ >= 2+2c_* and -μ <= -2c_*. There are at most C_* critical points, with mutual distances >= 8ρ.
(c) |X_F(ζ)| >= c_* if F(ζ) ≠ 0 and the distance of ζ from every critical point is >= ρ/8.
(d) If m is a local maximum and r <= ρ, no trajectory enters D(m,r) from outside.
(e) At a saddle p there are C² coordinates (u,v) in D(p,4ρ), with C²-norms <= C_* in both directions, in which p = (0,0), {u=0} is the local stable manifold W^s(p), {v=0} the local unstable manifold W^u(p), and along trajectories (2+c_*)|u| <= |u|' <= C_*|u|, -C_*|v| <= |v|' <= -c_*|v|. For 0 < r <= 3ρ each of the two curves crosses {|ζ-p| = r} at exactly two points, at angles >= π/3.
(f) If F is in R(D,K), then for H in 𝓑, ||H-F|| <= c_*, each saddle p of F continues to a unique saddle p_H of H near p, every saddle of H in |ζ| <= 9D/4 arises in this way, and p_H and the parametrized curves W^{s}(p_H), W^{u}(p_H) (parameter: the coordinate along the eigenvector at p) are C² functions of H and the parameter, with norms <= C_*. Here ||H-F|| may be replaced by the sup norm over |ζ| <= 7D/2; so (f) also applies to locally uniform convergence in D(0,4D).

*Proof.* (a) Let |F(ζ)| = κ. By (R2) |F'(ζ)| >= 1/(2K)-κ. If κ is small, there is a simple zero a with |a-ζ| <= C_*κ, and F'/F = 1/(z-a)+O(C_*) for |z-a| <= c_*. So d|z-a|²/dt = 2Re(conj(z-a)X_F) = -2+O(C_*|z-a|) <= -1 there, and the trajectory of ζ ends at a.
(b) F(p) = 0 would give F'(p) = G_F(p) = 0, against (R2); as F'(p) = conj(p)F(p), (R2) gives |F(p)| >= c_*. With F'' - conj(p)F' = bF at p we have J_F(p) = |F(p)|²(|b|²-1), so (R3) gives the second bound. v -> v-conj(bv) is symmetric with eigenvalues 1±|b|. By (R3) the inverse of DG_F at a zero of G_F is bounded by C_*, and G_F has bounded second derivatives; so G_F is injective in a disc of fixed radius about each zero.
(c) If |G_F(ζ)| is small, then by (R3) and the inverse function theorem G_F has a zero p near ζ; as in (b) F(p) ≠ 0, so p is a critical point. Hence |G_F| >= c_* under the hypothesis, and |X_F| = |G_F|/|F|.
(d) Re(conj(v)DX_F(m)v) >= (1-|b|)|v|² >= c_*|v|², so |z-m| increases along trajectories in D(m,ρ), if ρ is small.
(e), (f) X_H(ζ) is a real analytic function of (H,ζ) where |H(ζ)| >= c_*, with bounds for all derivatives that depend on D, K only. So (G1), applied with these uniform bounds and the uniform spectral gap in (b), gives the local manifolds and their dependence on H. Straightening them (subtract the graphs) gives (u,v); u' vanishes on {u=0} and has the derivative λu at p, so u' = uA(u,v) with |A-λ| <= C_*ρ, and the same for v. The curves are C²-close to their tangents, which gives the last statement of (e). ∎

## 5. Quick connections
**Transversals.** Let F be in R(D,2K), q a saddle with |q| <= 1, δ a descending separatrix of q. Let y_δ be the first point of δ on |ζ-q| = ρ, n_δ = iX_F(y_δ)/|X_F(y_δ)|, J_δ = {y_δ+s n_δ : |s| <= ρ_1}. Here ρ_1 = ρ_1(D,K) is so small that Re(conj(X_F(y_δ))X_F(y)) >= |X_F(y_δ)|²/2 for |y-y_δ| <= ρ_1^{1/2}. *A trajectory meets J_δ at most once:* after a crossing it leaves D(y_δ,ρ_1^{1/2}) without crossing J_δ again; by then U has dropped by at least c_*ρ_1^{1/2}, more than the oscillation C_*ρ_1 of U on J_δ. For an ascending separatrix σ of a saddle p with |p| <= 9D/4 let z_σ be the point of σ∩W^s(p) on |ζ-p| = ρ.

**Definition.** Let 0 < κ < 1, S >= 1. A *(κ,S)-connection* of F is α = (q,δ,p,σ) with saddles q ≠ p, |q| <= 1, such that σ meets J_δ in a point y = y_δ+s n_δ with |s| <= e^{-S/2}, the part of σ from y down to p lies in |ζ| <= 2D+1/4, and the time from y to z_σ is at most κS. Put Δ_α(F) = s.

**Lemma 1.** For every κ there are a in (0,1), an integer L and S_*, depending on D, K, κ, such that for T >= a^{-L}S_*: let F be in R(D,K), q, δ as above, and let p' ≠ q be a saddle with an ascending separatrix σ' that meets J_δ in y_δ+s n_δ, |s| <= e^{-T}, and whose part from there to p' lies in |ζ| <= 2D. Then F has a (κ,S)-connection (q,δ,p,σ), with the same q, δ, for some S in {aT, a²T, ..., a^L T}.

*Proof.* Let γ: [0,∞) -> C be the trajectory on σ' with γ(0) = y := y_δ+s n_δ. By Lemma 0(a) |F| >= c_* on γ, so ∫|X_F|²dt = U(y)-U(p') <= C_*.
*Visits.* Near q, U(ζ) = U(q)-(λx²-μy²)/2+O(|ζ-q|³) in the eigenvector coordinates, so U > U(y) on D(q,ρ/8) and γ does not meet this disc. By Lemma 0(d) γ does not meet the discs D(m,ρ/8) about local maxima (y is outside, since |y-q| is about ρ and critical points have distances >= 8ρ). A *visit* to a saddle p is a maximal time interval on which γ is in the closed disc |ζ-p| <= ρ and which contains a time with |γ-p| <= ρ/8. Outside the visits |X_F(γ)| >= c_* by Lemma 0(c), so the total time outside the visits is <= C_*. Between two visits γ runs from a disc |ζ-p| <= ρ/8 to |ζ-p| = ρ; there |X_F| >= c_*, so U drops by at least c_*. Hence the number l of visits is at most L := L(D,K). The last visit is to p' and lasts forever.
*Choice of S.* Let τ_1,...,τ_l be the durations in their order, τ_l = ∞, and S_j = a^{L+1-j}T. Let i be the smallest index with τ_i > S_i; put S = S_i, let p be the saddle of the visit i and z the point where this visit begins (|z-p| = ρ). In the coordinates (u,v) at p, |u| grows at a rate >= 2 during the visit; so |u(z)| <= C_*e^{-2S}. As the circle crosses {u=0} at two points with angles >= π/3, |z-z_σ| <= C_*e^{-2S} for one of the ascending separatrices σ of p, if S >= S_*. The time t from y to z is at most C_*+τ_1+...+τ_{i-1} <= C_*+LS_{i-1} <= C_*+LaS.
*Going back.* In the c_*-neighbourhood of γ([0,t]) we have |F| >= c_*/2, and X_F is Lipschitz with a constant B = B(D,K) >= 1, which does not depend on κ, a. By Gronwall's inequality the backward trajectory of z_σ stays for the time t+c_* within C_*e^{-2S+B(C_*+1+LaS)} <= e^{-S} of that of z, if BLa <= 1/2 and S >= S_*. So it crosses J_δ at a time that differs from t by at most C_*e^{-S}, at a distance <= C_*e^{-S} from y; its offset is at most C_*e^{-S}+e^{-T} <= e^{-S/2}. Its path from J_δ to z_σ, and then in D(p,ρ) to p, lies in |ζ| <= 2D+2ρ+C_*e^{-S} <= 2D+1/4. The time is <= C_*+LaS+1 <= κS, if La <= κ/2 and S >= S_*. Finally p ≠ q because γ does not meet D(q,ρ/8). So a := min(κ,1/B)/(2L) works. ∎

## 6. The offset as a function of F
**Continuation.** Let α = (q,δ,p,σ) be a (κ,S)-connection of F in R(D,K). For H in 𝓑 near F the saddles q_H, p_H and their separatrices are continued by Lemma 0(f); y_δ(H), n_δ(H), z_σ(H) are defined for H as above. Δ_α(H) is the number s with y_δ(H)+s n_δ(H) in σ(H), as long as the crossing point y(H) depends continuously on H. By Section 5 a trajectory meets J_δ(H) at most once; so Δ_α(H) is determined by H and by the label α (the four objects, continued), not by the function F from which we continue. For g in 𝓑 put h = g/H and
 Λ_{α,H}(g) = -|X_H(y_δ(H))|^{-1} [ ∫_0^∞ e^{-2r} d Im h(γ_σ(r)) + ∫_{-∞}^0 e^{-2r} d Im h(γ_δ(r)) ],
where γ_σ, γ_δ are the trajectories of X_H on σ(H), δ(H) with γ_σ(0) = y(H), γ_δ(0) = y_δ(H).

**Lemma 2.** There are B >= 1 and c_* depending only on D, K, and S_* depending on D, K, κ, such that for S >= S_* and η := c_*e^{-BκS}: Δ_α is defined and C² in the ball {H : ||H-F|| <= η}, and there
 |Δ_α'(H)g| <= B||g||, |Δ_α''(H)(g,g')| <= Be^{BκS}||g|| ||g'||, |Δ_α'(H)g-Λ_{α,H}(g)| <= B|Δ_α(H)| ||g||.

*Proof.* The path P of σ from y to z_σ needs the time <= κS and has |F| >= c_* on it (Lemma 0(a)). In the c_*-neighbourhood of P, for ||H-F|| <= c_*, X_H(ζ) is a C^∞ function of (H,ζ) with bounded derivatives. So the backward flow map (H,z,t) -> Φ_H^{-t}(z) has first and second derivatives <= Be^{BκS} for t <= κS+1, as long as the path stays in this neighbourhood; by Gronwall's inequality it does, for z = z_σ(H), if ||H-F|| <= η. z_σ(H), y_δ(H), n_δ(H) are C² with norms <= C_* by Lemma 0(f), and the final projection along the flow to J_δ(H) is C² with norm <= C_* because of the transversality. This gives the definition of Δ_α, its smoothness, and the bound for Δ_α''. (B is enlarged.)
*First derivative.* Let W be the derivative in ε of the trajectories γ_σ of H+εg (with γ_σ(0) = y(H+εg)). Since X_{H+εg} = X_H-ε conj(h')+O(ε²), W' = DX_H(γ)W-conj(h'(γ)). For complex u, v write u×v = Im(conj(u)v), and let ω(r) = W×X_H(γ). As DX_H has trace 2 off the zeros and X_H(γ)' = DX_H X_H,
 ω' = 2ω-conj(h'(γ))×X_H(γ) = 2ω-Im(h'(γ)γ') = 2ω-(Im h∘γ)'.
On σ(H), W stays bounded as r -> ∞ (Lemma 0(f): in W^s(p_H) the flow is a contraction of a curve that depends smoothly on H) and X_H(γ) -> 0; so e^{-2r}ω(r) -> 0 and ω_σ(0) = ∫_0^∞ e^{-2r} d Im h(γ_σ). On δ(H), W is bounded as r -> -∞ and |X_H(γ_δ(r))| <= C_*e^{(2+c_*)r}; so again e^{-2r}ω(r) -> 0, and ω_δ(0) = -∫_{-∞}^0 e^{-2r} d Im h(γ_δ). Now differentiate y(H) = y_δ(H)+Δ n_δ(H) and take the product × X_H(y(H)); replacing X_H(y(H)) by X_H(y_δ(H)) costs O(|Δ|), and n_δ×X_H(y_δ) = -|X_H(y_δ)|. We get -|X_H(y_δ)|Δ'g = ω_σ(0)-ω_δ(0)+O(C_*|Δ| ||g||), which is the third bound. Finally |d Im h(γ)/dr| <= |h'||X_H| <= C_*||g|| min(1,e^{(2+c_*)r}) on both trajectories, because |H| >= c_* there (Lemma 0(a) on σ(H); on δ(H), r <= 0, the point is within 2ρ of a critical point, and Lemma 0(b) applies). This gives the first bound. ∎

**Lemma 3.** There are n, c_1 > 0 and S_1, depending only on D, K, such that for S >= S_1 and every (κ,S)-connection α of an F in R(D,K), any 0 < κ < 1: |Λ_{α,F}(g)| >= c_1 for some g in {ζ^k, iζ^k : 0 <= k <= n}.

*Proof.* Otherwise there are F_j in R(D,K) with (κ_j,S_j)-connections α_j = (q_j,δ_j,p_j,σ_j), S_j -> ∞, such that |Λ_{α_j,F_j}(g)| < 1/j for g = ζ^k, iζ^k, k <= j. After passing to a subsequence F_j -> F in R(D,K) (Section 4), q_j -> q, a saddle of F, and y_{δ_j} -> y_δ for a descending separatrix δ of q. Let γ be the trajectory of X_F with γ(0) = y_δ. The trajectories γ_{σ_j} start at y_{δ_j}+O(e^{-S_j/2}) -> y_δ and stay in {|ζ| <= 2D+1/4, |F_j| >= c_*}. So they converge to γ uniformly on every interval [0,r]; γ exists for all times, and stays in the corresponding set for F. As U_F decreases on γ and is bounded there, |X_F| >= c_* away from the critical points (Lemma 0(c)), and these are isolated, γ(r) converges for r -> ∞ to a critical point p of U_F; U(p) < U(q), so p ≠ q. Also γ_{δ_j} -> γ on (-∞,0], with |X_{F_j}(γ_{δ_j}(r))| <= C_*e^{(2+c_*)r}. By dominated convergence, for every polynomial g,
 Λ(g) := ∫_{-∞}^∞ e^{-2r} d Im(g/F)(γ(r)) = 0.
Λ is continuous in the norm of C¹(|ζ| <= 3D), and polynomials are dense in this norm in the functions analytic in D(0,4D); so Λ(g) = 0 for all g analytic in D(0,4D). Take g = F·(ζ-q)³P with a polynomial P. Then h = g/F = (ζ-q)³P is O(e^{3(2+c_*)r}) on γ for r -> -∞ and bounded for r -> ∞, and an integration by parts gives
 0 = Λ(g) = 2 Im ∫_{-∞}^∞ e^{-2r}(γ(r)-q)³P(γ(r)) dr.
The same holds for iP. So the finite complex measure ν on Γ = γ(R)∪{p,q}, the image of e^{-2r}(γ(r)-q)³dr, satisfies ∫P dν = 0 for all polynomials P. Γ is a compact arc, because U is strictly monotone on γ and p ≠ q. By (G2) ν = 0. But |ν| is the image of e^{-2r}|γ(r)-q|³dr ≠ 0. ∎

*Remark.* The proof shows that for a connection between two nondegenerate saddles of U_F the first variation of the offset is never the zero functional. The constant c_1 comes from compactness and is not explicit; it depends on D, and this is the reason why the method does not reach connections of unbounded length.

## 7. Proof of Theorem A
**Lemma 4.** There is T_* = T_*(D,K) such that for T >= T_*: if S_w is (D,K)-regular, s in S_w, and (s,e) is strongly T-thin and D-short, then F = f_w, q = s-w and the separatrix δ of q that belongs to e satisfy the hypotheses of Lemma 1.

*Proof.* In D(y_δ,ρ_1^{1/2}) we have c_* <= |X_F| <= C_*. Let J_0 be the arc of the level curve of U_F through y_δ in this disc such that both components of J_0\{y_δ} have the flux ℓ_0 = c_*. It lies in D(q,1), so T(w) >= T on J_0∩B(e). By the area argument in [Up, proof of Theorem 4(a)] a component of J_0∩B(e) has flux <= 2πe^{-2T} < ℓ_0. So J_0 is admissible, and the ends y^± of I satisfy |y^±-y_δ| <= C_*e^{-2T}. By D-shortness one of the separatrices, σ', lies in D(q,D) from J_0 down to its saddle p', and D(q,D) is contained in {|ζ| <= 2D}, as |q| < 1. By transversality σ' meets J_δ at a distance <= C_*e^{-2T} from y_δ, so |s| <= e^{-T}, and the piece between J_0 and J_δ is as short. Finally U(p') < U(y_δ) < U(q). ∎

**Step 1: closed events.** Let B be as in Lemma 2 and κ := 1/(4B); a, L, S_* as in Lemmas 1, 2 for this κ. Let n, c_1 be as in Lemma 3, and 𝒟 = {ζ^k, iζ^k : k <= n}. For w_1,...,w_m with mutual distances >= R, u in 𝒟^m and S >= S_* let 𝒢_S(u) be the set of all entire f such that for every j: F_j = f_{w_j} is in R(D,K) and has a (κ,S)-connection α_j with |Λ_{α_j,F_j}(u_j)| >= c_1. This set is closed for local uniform convergence: limits of (κ,S)-connections are (κ,S)-connections (times <= κS, |q-p| >= 8ρ, all conditions closed), and Λ converges by dominated convergence. By Lemma 3 the union of the (2n+2)^m sets 𝒢_S(u) is the set 𝒢_S of all f for which every F_j is in R(D,K) and has a (κ,S)-connection.

**Step 2: Gaussian coordinates.** Fix u, u_j = ω_jζ^{k_j}, ω_j in {1,i}. Let G_j be the entire function with (G_j)_{w_j} = u_j/(k_j!)^{1/2}; it has norm 1 in the Fock space H, and by [AT, (e:cov)] |<G_i,G_j>| <= 5^n exp(-|w_i-w_j|²/4) for i ≠ j. So for R >= R(D,K) the matrix M = (Re<G_i,G_j>) satisfies ||M-1|| <= 1/2. The variables X_i = Re(conj(ω_i)ξ^{(w_i)}_{k_i}) have the covariance M/2. Put t = M^{-1}X and f_⊥ = f-Σt_jG_j. Then t and f_⊥ are independent, since they are jointly Gaussian and uncorrelated, and t has the covariance M^{-1}/2 and a density <= e^{-|t|²/2}.
 *Local sizes.* Let a_{ji} = ||(G_i)_{w_j}|| in 𝓑. From |g_w(ζ)|e^{-|ζ|²/2} = |g(w+ζ)|e^{-|w+ζ|²/2} we get a_{jj} <= A_0 := e^{8D²}, and a_{ji} <= C_*exp(-|w_i-w_j|²/8) for i ≠ j. So Σ_{i≠j}a_{ji} <= δ(R), and δ(R) -> 0 for R -> ∞, uniformly in m and in the points.

**Step 3: small cubes.** *Claim: P(𝒢_S(u)) <= (C_*e^{-S/4})^m for S >= S_*, R >= R(D,K).* Fix f_⊥ and let Σ = {t in R^m : f_⊥+Σt_iG_i in 𝒢_S(u)}, F_j^t = (f_⊥+Σt_iG_i)_{w_j}. Tile R^m by cubes of side η' = c_*e^{-BκS}, and let Q be a cube that meets Σ. For t, t' in Q, ||F_j^t-F_j^{t'}|| <= η'(A_0+δ(R)) <= 2A_0η' <= η, with η from Lemma 2, if c_* in η' is small. So, by Lemma 0(f), the saddles in |ζ| <= 9D/4 of the functions F_j^t, t in Q, are continuations of each other, and for each j there are at most C_* labels α = (q,δ,p,σ).
 For a vector (α_1,...,α_m) of labels let Σ_α be the set of all t in Σ∩Q for which the connections in the definition of 𝒢_S(u) can be chosen with these labels. Suppose t° is in Σ_α. By Lemma 2 at F = F_j^{t°} the function Φ_j(t) = Δ_{α_j}(F_j^t) is defined and C² on Q, and |Φ_j(t)| <= e^{-S/2} for all t in Σ_α, because Δ_α(H) depends only on H and the label. Its derivatives are ∂_iΦ_j(t) = Δ'_{α_j}(F_j^t)(G_i)_{w_j}.
 *Diagonal.* At t°: |∂_jΦ_j| >= (n!)^{-1/2}(c_1-Be^{-S/2}A_0(n!)^{1/2}) >= c_3 := c_1/(2(n!)^{1/2}) for S >= S_*. On Q it changes by at most Be^{BκS}·2A_0η'·A_0 <= c_3/2, if c_* in η' is small. So ∂_jΦ_j has a constant sign on Q and absolute value >= c_3/2.
 *Off the diagonal.* Σ_{i≠j}|∂_iΦ_j| <= BΣ_{i≠j}a_{ji} <= Bδ(R) <= c_3/4, by the choice of R = R(D,K). **The couplings are compared with c_3, a constant, and not with e^{-S}.**
 Let t, t' be in Σ_α, and let j be such that |t_j-t'_j| = |t-t'|_∞. By the mean value theorem (c_3/4)|t-t'|_∞ <= |Φ_j(t)-Φ_j(t')| <= 2e^{-S/2}. So Σ_α is contained in a cube of side 8e^{-S/2}/c_3, and summing over at most C_*^m label vectors, |Σ∩Q| <= (C_*e^{-S/2})^m.
 The density of t is at most e^{-|t|²/2}, and the sum over the cubes Q of sup_Q e^{-|t|²/2} is at most (C/η')^m. Hence P{𝒢_S(u) | f_⊥} <= (C_*e^{-S/2}/η')^m = (C_*e^{BκS-S/2})^m = (C_*e^{-S/4})^m. Take the mean over f_⊥. Summing over u we get P(𝒢_S) <= (C_*e^{-S/4})^m, with a new C_*.

**Step 4: conclusion.** Let T >= T_*+a^{-L}(S_*+S_1). On the event of Theorem A, Lemmas 4 and 1 give for each j a number S in {aT,...,a^LT} such that F_j has a (κ,S)-connection. For some S this holds for at least m/L indices j. So the outer probability is at most Σ_S Σ_{|J| = ⌈m/L⌉} (C_*e^{-S/4})^{|J|} <= L·2^m(C_*e^{-a^LT/4})^{m/L}, if C_*e^{-a^LT/4} <= 1. This is at most (Ce^{-cT})^m with c = a^L/(4L). For the other T >= 1 enlarge C until the bound exceeds 1. ∎

## 8. Irregular cells and the number of saddles in a cell
For z in C let ξ_k^{(z)} be the coefficients of f_z. If F = f_w and z = w+ζ, then F(ζ+x)exp(-x conj(ζ)-|ζ|²/2) = θf_z(x) with |θ| = 1. Comparing the coefficients of 1, x, x² we get
(8.1) |F(ζ)| = |ξ_0^{(z)}|e^{|ζ|²/2}, |G_F(ζ)| = |ξ_1^{(z)}|e^{|ζ|²/2}, J_F(ζ) = e^{|ζ|²}(|2^{1/2}ξ_2^{(z)}+conj(ζ)ξ_1^{(z)}|²-|ξ_0^{(z)}|²).
By [AT, (e:cov)] and Gershgorin's theorem there is an absolute R_0 such that for points z_1,...,z_m with mutual distances >= R_0
(8.2) the vector (ξ_k^{(z_j)})_{j<=m, k<=2} has a density at most C^m exp(-½Σ|ξ_k^{(z_j)}|²).
As in [AT, Lemma l:size] let X_w = Σ9^{-k}|ξ_k^{(w)}|². Then |f_w(ζ)| <= X_w^{1/2}e^{9|ζ|²/2} and
(8.3) P{X_{w_j} > x_j, j <= m} <= exp(Σ_j(1-λ_0x_j)) for different w_j in Z[i], with an absolute λ_0 > 0.

**Lemma 5.** For D >= 2 there are C_D, c_D > 0 such that for K >= 2 and different w_1,...,w_m in Z[i]: P{no S_{w_j} is (D,K)-regular} <= (C_DK^{-c_D})^m.

*Proof.* The points w_j split into ℓ_D classes with mutual distances >= R_0+6D inside a class; take a class with m' >= m/ℓ_D points. Let M = K^{1/10}, K large. If X_w <= M², then (R1) holds, and |F|,|F'|,|F''|,|F'''| <= C_DM for |ζ| <= 3D, F = f_w. If moreover (R2) or (R3) fails at a point, let ζ' be a point of a (1/K)-net of the disc |ζ| <= 3D, with at most C_DK² points, at distance <= 1/K from it. By (8.1), with z' = w+ζ': either |ξ_0|,|ξ_1| <= C_DM/K at z', or |ξ_1| <= C_DM/K and | |2^{1/2}ξ_2+conj(ζ')ξ_1|²-|ξ_0|² | <= C_DM²/K. In the second case, for given ξ_0, ξ_1, ξ_2 lies in a set of area <= C_DM²/K. So by (8.2), for given net points at m'' of the cells, the probability is at most (C_DM⁴K^{-3})^{m''}, and with the choice of the net points (C_DM⁴K^{-1})^{m''} = (C_DK^{-3/5})^{m''}. In each of the m' cells this happens or X_w > M². There are 2^{m'} ways to distribute the two cases, and one of them occurs in m'' >= m'/2 cells. With (8.3) we get at most 2^{m'}[(C_DK^{-3/5})^{m'/2}+e^{(1-λ_0K^{1/5})m'/2}] <= (C_DK^{-1/4})^{m'}. ∎

**Lemma 6.** Let ν_w be the number of critical points of U in S_w. For every β > 0 there is C_β such that E exp(βΣ_{j<=m}ν_{w_j}) <= C_β^m for all m and all different w_1,...,w_m in Z[i].

*Proof.* *(a) Deterministic part.* Let F = f_w, X_w <= M², M >= 1, let P be the Taylor polynomial of F of degree d >= 2, and suppose that P has d simple zeros (this holds almost surely for all d, w). Let 0 < κ < 1 and suppose |J_F(p)| >= κ at every critical point p with |p| <= 1. For |ζ| <= 2 the derivatives of F of order <= 3 are <= CM. So |DG_F(p)v| >= cκM^{-1}|v|, and |G_F(ζ)-G_F(ζ')| >= cκM^{-1}|ζ-ζ'| in D(p,r), r = cκM^{-2}. Hence the discs D(p,r/2) are disjoint, |G_F| >= cκ²M^{-3} on their boundaries, and G_F has the degree ±1 on them. If C sup_{|ζ|<=3}|F-P| < cκ²M^{-3}, then G_P has a zero in each of these discs. At a zero ζ of G_P we have P(ζ) ≠ 0 (else P'(ζ) = 0), so conj(ζ) = P'(ζ)/P(ζ), and P'/P is a rational function of degree d. By (G3) ν_w <= 5d-5.
*(b) Choice.* sup_{|ζ|<=3}|F-P| <= M(Σ_{k>d}81^k/k!)^{1/2} <= M(C/d)^{d/2}. Let κ_d = d^{-d/5}, M_d = d^{d/100}. Then the condition at the end of (a) holds for d >= d_0. So if ν_w > 5d, d >= d_0, then either X_w > M_d², or X_w <= M_d² and |J_F(p)| < κ_d for a critical point p, |p| <= 1. In the second case there is a point of a κ_d-net of the unit disc (at most Cκ_d^{-2} points) at which |ξ_1| <= CM_dκ_d and | |2^{1/2}ξ_2+conj(ζ')ξ_1|²-|ξ_0|² | <= CM_d²κ_d.
*(c) Joint bound.* Let w_1,...,w_m have mutual distances >= R_0+2 and d_j >= d_0. Distribute the two cases of (b) (2^m ways), use the Cauchy-Schwarz inequality for the intersection, (8.3) for the first case and (8.2) for the second one, where the single factor is Cκ_d^{-2}(M_dκ_d)²M_d²κ_d = CM_d⁴κ_d <= Cd^{-d/10}. So P{ν_{w_j} > 5d_j for all j} <= Π_j Cd_j^{-d_j/20}.
*(d)* e^{βν} <= e^{5βd_0}+Σ_{d>=d_0}e^{5β(d+1)}1{ν > 5d}. Multiply over j and use (c): E exp(βΣν_{w_j}) <= (e^{5βd_0}+CΣ_d e^{5β(d+1)}d^{-d/20})^m for points as in (c). For general points use Hölder's inequality over a bounded number of classes. ∎

## 9. Proofs of Theorems B and C
**Theorem B.** Let N be large, Y = N^{2/5}, so T = c_0N^{2/3}Y^{-2/3} = c_0N^{2/5}. Suppose N_z^{D,K} >= N, and take s_k, b_k (k <= N) from its definition. By [Up, Theorem 1] and its proof, outside an event of outer probability <= C_0e^{-NY} = C_0exp(-N^{7/5}), all s_k lie within distance N² of z, and for at least 3N/4 of the k there is e_k in {a_z,b_k} such that (s_k,e_k) is strongly T-thin. These pairs are D-short, and the cells of the s_k are (D,K)-regular, so by Lemma 0(b) each of them contains at most C_* saddles. Hence these s_k lie in at least cN cells, and among these there are m = ⌈c'N⌉ cells S_w whose points w have mutual distances >= R, where R is from Theorem A and c' = c'(D,K) > 0. There are at most (CN⁴)^m choices of these cells. By Theorem A
 P*{N_z^{D,K} >= N} <= C_0exp(-N^{7/5}) + (CN⁴)^m(Ce^{-cT})^m <= C exp(-cN^{7/5}),
because log N is small compared with T. For bounded N enlarge C. ∎

**Theorem C.** The event does not refer to cells, so its probability does not depend on z; let z = 0. Let N be large (depending on D, θ, A) and suppose that the event occurs. Let 𝒦 be the union of the closures of the descending separatrices of s_1,...,s_N that end at a_0 and at the b_k, and of the gradient curve from 0 to a_0. By [AT, proof of the upper bounds] 𝒦 is compact and connected and has the properties (K1), (K3); it contains all s_k.
 *1. Few large cells.* Choose R_1 = R_1(A) with κ(R_1) >= A+1. By (G4), outside an event of outer probability <= Ce^{-AN}, 𝒦 meets n < N of the R_1-cells. The set 𝒰 of these cells is connected and contains 0, so there are at most Ce^{5N} possibilities for it. Let 𝒲 be the set of the unit cells in the cells of 𝒰; |𝒲| <= R_1²N, and every s_k lies in a cell of 𝒲.
 *2. The thin short saddles use many cells.* Let 𝒲_1 be the set of those cells of 𝒲 that contain a saddle s_k with an e such that (s_k,e) is strongly T-thin and D-short. Then Σ_{𝒲_1}ν_w >= θN. Put β = (A+8)/θ and choose θ' = θ'(A,θ) in (0,1) with θ'(log(eR_1²/θ')+log C_β) <= 1, C_β from Lemma 6. By Lemma 6 and Chebyshev's inequality the probability that for some 𝒰 there is a subset 𝒲' of 𝒲 with |𝒲'| <= θ'N and Σ_{𝒲'}ν_w >= θN is at most Ce^{5N}(eR_1²/θ')^{θ'N}C_β^{θ'N}e^{-βθN} <= Ce^{-AN}. So |𝒲_1| > θ'N outside this event.
 *3. Most of these cells are regular.* By Lemma 5 the probability that for some 𝒰 at least θ'N/2 cells of 𝒲 are not (D,K)-regular is at most Ce^{5N}2^{R_1²N}(C_DK^{-c_D})^{θ'N/2}. Choose K = K(D,θ,A) such that this is <= Ce^{-AN}. Here it is used that c_D does not depend on K.
 *4. Theorem A.* Outside these events at least θ'N/2 cells of 𝒲_1 are (D,K)-regular. At least m = ⌈c'N⌉ of them have mutual distances >= R(D,K), where c' = c'(D,θ,A) > 0. By Theorem A the probability that such cells exist for some 𝒰 is at most Ce^{5N}2^{R_1²N}(C'e^{-c''T})^{m}, with C', c'' depending on D, K. As T = c_0N^{2/3}A^{-2/3} -> ∞, this is <= e^{-AN} for N >= N_0(D,θ,A). For N < N_0 enlarge C. ∎

**Corollary 1 (what a cheap configuration must look like).** Let A >= 1 and let 𝒩 be an infinite set of N with P{N_z >= N} >= e^{-AN}. For all D and θ > 0, conditionally on N_z >= N, N in 𝒩, the following has probability -> 1 (in the sense of outer probability for the complement): for every choice of s_1,...,s_N at least (3/4-θ)N of the pairs (s_k,e_k) are strongly T-thin, T = c_0N^{2/3}(A+1)^{-2/3}, and not D-short, i.e. for some admissible arc both near-connections leave D(s_k,D).
 *Proof.* [Up, Theorem 1] with Y = A+1 and Theorem C with A+1 in place of A. ∎

**Corollary 2 (D may grow slowly).** There are sequences D_N -> ∞, A_N -> ∞, θ_N -> 0 such that, with T_N = c_0N^{2/3}A_N^{-2/3}, the outer probability p_N that N_z >= N and that for some choice of the s_k at least θ_N N of them have an e with (s_k,e) strongly T_N-thin and D_N-short satisfies -(1/N) log p_N -> ∞.
 *Proof.* For i = 2, 3, ... let C_i be the constant of Theorem C for D = i, θ = 1/i, A = i, and choose N_2 < N_3 < ... with C_i <= e^{N_i}. For N_i <= N < N_{i+1} put D_N = A_N = i, θ_N = 1/i. Then p_N <= C_ie^{-iN} <= e^{-(i-1)N}. ∎ (Nothing is claimed about the speed of D_N.)

## 10. What is not proved
1. *No bound for N_z.* Theorem C concerns thin saddles with a near-connection inside D(s,D), D fixed. The constant C(D,θ,A) is not explicit and may grow fast with D, since c_1 in Lemma 3 comes from compactness. The case that most near-connections leave every fixed disc is open; there P{N_z >= N} <= Ce^{-cN} remains the best bound.
2. *Theorem B is one-sided.* A lower bound exp(-CN^{7/5}) for N_z^{D,K} with suitable D, K is not claimed. In the construction of `targets/neighbour-tail-lower` most forks have small scale, so it is plausible, but the regularity (R1)-(R3) of the cells was not checked there.
3. *Obstacles of the older notes.* (O2) of `neighbour-tail-upper` (joint estimate for many near-connections, and degenerate first variation) is removed for paths of bounded length: the first variation is never zero there (Lemma 3), and the couplings have to be small only against a constant (Section 7, Step 3). For long paths both points are open.
4. *Heuristic only (see `log_A.md`, Steps 11-15), not used above:* a counting argument that forces ε-precise near-hits within C(A)(log 1/ε)^{1/2+o(1)} cells for every ε, and a possible way to treat long paths by first and second variations. Neither is proved.

## 11. Literature
[NSV] F. Nazarov, M. Sodin, A. Volberg, Geom. Funct. Anal. 17 (2007) 887-935, arXiv:math/0510654v3: Question 12.4 and the numbers of Lemmas 4.1, 4.2, Theorems 1.2, 1.4, 4.3 were compared with the arXiv text on 30 December 2026. D. Khavinson, G. Neumann, *On the number of zeros of certain rational harmonic functions*, Proc. Amer. Math. Soc. 134 (2006), arXiv:math/0401188: the bound 5n-5 for degree n > 1 was compared with the arXiv abstract; the journal pages 1077-1085 are from memory. Lavrentiev's theorem: a special case of Mergelyan's theorem (Rudin, *Real and Complex Analysis*, Theorem 20.5). No new literature search was made for this text. The first variation of the offset is the Melnikov-type formula that [Up] quotes from `paper/gef-basins`.

## 12. Steps an auditor should attack hardest
1. Lemma 1: the choice of the visit i, the number L of visits, and that B (Lipschitz constant) does not depend on κ, a.
2. Lemma 2: B independent of κ; the vanishing of e^{-2r}ω(r) at q uses λ > 2 strictly; the formula for Δ'.
3. Lemma 3: the limit of the paths when S_j -> ∞ (the limit path may stop at the first saddle that it meets; only the leg from q to this saddle enters), the integration by parts at q, and that Γ is an arc.
4. Section 7, Step 3: that Δ_α(F_j^t) does not depend on the function from which the label is continued; that the cube is convex and the diagonal derivative keeps its sign on it; that R depends on D, K only.
5. Lemma 5: that the exponent c_D does not depend on K (used in Section 9, step 3 of Theorem C).
6. Lemma 6: degree argument for G_P, exclusion of double zeros of P, and that all exponential moments are finite.
7. (G4): κ(R_1) -> ∞, read off from the proof in [AT], not from the statement.
8. Order of the constants in Theorem C: A, θ -> R_1 -> β -> θ' -> K (with D) -> R -> N_0.
