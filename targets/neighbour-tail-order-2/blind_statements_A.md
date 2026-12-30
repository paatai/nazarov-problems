Curated by Paata Ivanisvili

# Blind statements A: target `neighbour-tail-order-2` (problem N066). Setting and claims only, no proofs

**Setting.** f(z) = Σ ξ_k z^k/√k!, ξ_k independent standard complex Gaussian variables (density π^{-1}e^{-|u|²}) (Gaussian entire function, GEF). U = log|f| − |z|²/2, X = −∇U = z − conj(f'/f), D(w,r) = disc, P* = outer probability. Trajectories: dz/dr = X(z) off the zeros of f; div X = 2 there.
The life τ_w ∈ (0,∞] of a point w is the time after which its trajectory reaches a zero. A saddle s of U has two descending separatrices (trajectories that start at s for r → −∞). *Clock at ϱ:* a descending separatrix γ of s is parametrized by the time of the flow so that r = 0 is the first time with |γ − s| = ϱ; τ(γ) is the life of γ(0).
F = (f'/f)'; the eigenvalues of the Hessian of −U are 1 ± |F|.
Norm on entire functions: ‖Σ c_k z^k/√k!‖² = Σ|c_k|². For entire g let N_a(f,γ;g) = ∫_{−∞}^{a} e^{−2r} d[(g/f)(γ(r))] and let ν_a(f,γ) be the norm of the functional g ↦ N_a(f,γ;g), i.e. ν_a² = E_g|N_a(f,γ;g)|² for a GEF g.

**Facts that may be used.** (1) Almost surely all zeros are simple, all critical points of U are nondegenerate (saddles or local maxima) and do not accumulate, all trajectories are bounded, there are no saddle connections, almost every point has a finite life.
(2) f_w(ζ) = f(w+ζ)exp(−ζ conj(w) − |w|²/2) is again a GEF for fixed w. (3) P{τ_w > t} = e^{−2t}. (4) [NSV] = Nazarov, Sodin, Volberg, GAFA 17 (2007), 887–935, arXiv:math/0510654v3: Theorem 1.4 (no gradient curve joins ∂Q(0,R) with ∂Q(0,2R), outside probability C exp(−cR(log R)^{3/2})), Lemma 4.1, Theorem 4.3.
(5) For independent GEFs f, g the pair (cos θ·f + sin θ·g, −sin θ·f + cos θ·g) has the law of (f,g). (6) The Gaussian correlation inequality and Šidák's inequality.

**Claim 1 (Theorem 1).** For every q ≥ 1 there is A = A(q) ≥ 1, and for all p, q ≥ 1 there are K, C such that for 0 < v < 1/2, L = log(1/v): the outer probability that some saddle s ∈ D(0,1) has a descending separatrix γ, clock at v^8, with
 (i) |∇U(γ(r))| ≥ v^p for 0 ≤ r ≤ AL, (ii) ν_{AL}(f,γ) ≥ v^q, (iii) τ(γ) > KL, is at most Cv.

**Claim 2 (Corollaries 2, 3).** For q ≥ 2, (ii) may be replaced by |V_{AL}| ≥ v^{q−1}, V_a = ∫_{−∞}^{a} e^{−2r} dγ(r). And (ii) may be dropped if γ − s has a nonnegative inner product with a fixed unit vector e on [0,AL] and ⟨γ(0)−s,e⟩ ≥ v^8/2, or if arg(γ − s) is monotone on (−∞,AL].

**Claim 3 (Theorem 2).** There are c_0, c_1 ∈ (0,1) and C such that for t ≥ 1, N = t^{c_0}, the outer probability of the following event is at most C exp(−t^{c_1}): some saddle s ∈ D(0,1) has a descending separatrix γ (clock at N^{−1/2}), and there are a saddle s_1 and times 0 ≤ r_1 < r_2 < τ(γ) with
 (a) |∇U(γ(r))| ≥ 1/N for 0 ≤ r ≤ r_1; (b) γ([r_1,r_2]) ⊂ D(s_1,N^{−1/2}), |γ(r_2)−s_1| ≤ e^{−t}, |F(s_1)| ≥ 1+N^{−1/20}; (c) diam γ([r_2,τ(γ))) ≥ 1.

**Claim 4 (Theorem 3, the main new claim).** There are absolute constants c_3 ∈ (0,1) and C such that for T ≥ 1 the outer probability that some saddle s ∈ D(0,1) has a descending separatrix γ, clock at exp(−T^{c_3}), with diam γ([T,τ(γ))) ≥ 1, is at most C exp(−T^{c_3}).

**Claim 5 (Corollary 4).** Let (SB) be the statement: there are p, q ≥ 1 and c, C > 0 such that for all 0 < v < 1/2, with A, K from Claim 1, the outer probability that some saddle s ∈ D(0,1) has a descending separatrix γ (clock at v^8) with τ(γ) > KL and [|∇U(γ(r))| < v^p for some r ∈ [0,AL], or ν_{AL}(f,γ) < v^q] is at most Cv^c.
(SB) is equivalent to (L1): there are c, C > 0 such that for all T ≥ 1 the outer probability that some saddle s ∈ D(0,1) has a descending separatrix that lives longer than T after it has left D(s,e^{−cT}) for the first time is at most Ce^{−cT}. *Neither (SB) nor (L1) is claimed.*

**Claim 6 (Corollary 5).** Let D_z be the largest distance |b − a_z| over the zeros b whose basins are neighbours of the basin of a_z that contains z. If (SB) holds, then P{D_z ≥ R} ≤ C exp(−cR^{8/5}) for R ≥ 1.

**Claim 7 (Corollary 6).** There are A, C such that for T ≥ 1, L = T^{1/7}, the outer probability that some saddle s ∈ D(0,1) has a descending separatrix γ (clock at e^{−8L}) with diam γ([T,τ(γ))) ≥ 1 and ν_{AL}(f,γ) ≥ e^{−L} is at most Ce^{−L}.
