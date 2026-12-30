Curated by Paata Ivanisvili

# N112: better constants for Var|X|² and for the fourth cumulant (even log-concave laws)

**Result (proved, exact certificate).** Let Y be an isotropic, even, log-concave random vector in Rⁿ, any n. Then
1. Var|Y|² ≤ 5.36 n (before: c_e = 5.568);
2. |cum₄(Y)|² ≤ 24.48 n (before: 28.223 n).

3. For every isotropic log-concave X and every symmetric M: Var⟨MX,X⟩ ≤ 8|M|² (Letwin's theorem). Section 3 contains a complete proof from published results, so the unrefereed preprint is no longer needed as an input.
4. Smaller constants for small entropy deficit (Section 4).

Not found: a new inequality for the hard region (Section 5).

1 and 2 follow from one bound: Y has a Stein kernel T′ with E|T′ − Id|² ≤ .34 n (before .39198 n). Check: `python3 code_variance/verify_J.py code_variance/cert_J.json` (only Python fractions, 0.1 s).

References "6.x" are to `PROOF_n14_n40.md`. |M| is the Hilbert–Schmidt norm, γ the standard Gaussian law, Z ~ γ.

## 1. Which laws occur, and where the constants enter
The law is X′ = X/((n+1)^{1/2}s), where X has the density proportional to exp(−‖x‖_K), i.e. X = Rρ(θ)θ, R ~ Γ(n,1), θ ~ ν. It is even, log-concave and, by (N1), isotropic. Nothing else about K is used in 6.5 and 6.6.
- c_e: only in ⟨ρ^{n+4}⟩ ≤ λ_n((n+c_e)/(n+2))s⁴/C (Corollary 6.7), i.e. E_ν ρ⁴ ≤ s⁴(1 + (c_e − 4)/n + O(n⁻²)). So the effective quantity is c_e − 4: 1.568 before, 1.36 now.
- 28.223: only in (5.9), Q_D = 28.223 n·(…). Replace 28.223 by 24.48.
- Letwin's constant 8 in the block (5.2) is not changed.
For general even laws c_e ≥ 5 (product of Laplace laws). For the product of uniform laws the true value of J := E|T′−Id|²/n is .2, for Laplace laws .25.

## 2. Proof
**2.1 Set-up.** By 6.4 let the law of Y be good. Let T = ∇φ be the Brenier map of γ onto the law of Y itself (no change of position), τ := DT = D²φ > 0, bounded, even. P_r = Gaussian averaging with correlation r, N = the number operator (N = d on Hermite degree d), β := ∫₀¹P_rτ dr = (N+1)^{-1}τ ≥ 0. So
 (a) Nβ = τ − β, Eτ = Eβ =: E₀.
 (b) T′ := βτ is a Stein kernel of Y: E Y_iψ(Y) = E Σ_j(βτ)_ij ∂_jψ(Y) (6.5(b)). With ψ(y) = y_j: E βτ = Cov Y = Id.
 (c) Id = E βτ = E₀² + Σ_{d≥2}E τ_d²/(d+1) ≥ E₀²; so 0 ≤ E₀ ≤ Id.
Let π be the measure on (0,∞)² with ∫g(x)h(y)dπ = n^{-1}E tr g(τ)h(β). (It gives the pair (τ_i,β_j) of eigenvalues the weight |u_i·v_j|²/n.) Then
 ∫1 = 1, ∫xy = 1, ∫(x−y) = 0, ∫(1−x) ≥ 0, and n^{-1}E|T′|² = n^{-1}E tr β²τ² = ∫x²y²dπ. (1)

**2.2 Energies.** ⟨DF,DG⟩ := Σ_k tr(∂_kF^T∂_kG), so E⟨DF,DG⟩ = E tr F^T NG.
 (d) Let p₁,p₂ ≥ 0, H(x) = p₁x + p₂x²/2, G(x) = p₁²x²/3 + p₁p₂x³/2 + p₂²x⁴/5. Then E|D(H(τ))|² ≤ E tr G(τ). [Proof of Lemma 6.1 with w(x) = p₁x + p₂x², which is nonnegative and nondecreasing; the additive constant of H does not matter.]
 (e) E⟨D(H(τ)),Dβ⟩ = E tr H(τ)(τ−β), E|Dβ|² = E tr β(τ−β), by (a).
 (f) Let Ψ(y) = v₀y + v₁y²/2 and Φ(y) = ∫₀^yΨ′² = v₀²y + v₀v₁y² + v₁²y³/3. Then E|D(Ψ(β))|² ≤ E tr Φ(β)(τ−β). [By (a) the right side is E⟨DΦ(β),Dβ⟩ = E Σ_kΣ_ij Φ[b_i,b_j](∂_kβ_ij)² in an eigenbasis of β, and Φ[a,b] ≥ Ψ[a,b]² for divided differences by Cauchy–Schwarz.]
 (g) If F is symmetric-matrix valued and even, then E|DF|² ≥ 2(E|F|² − |EF|²).
 (h) Upper bounds of |EF|²: if EX = EF, then |EF|² ≤ E|X|². If EF = E τW, then |EF|² ≤ E tr W^TτW. [For |K| = 1: E tr K^TτW ≤ (E tr K^TτK)^{1/2}(E tr W^TτW)^{1/2}, and E tr K^TτK = tr K^TE₀K ≤ 1.]

**2.3 Three families of inequalities.** For all real q,k₀,k₁,v₀,v₁ and all p₁,p₂ with p₁p₂ ≥ 0, with H, G, Φ, Ψ as above:
 P₁ := G + 2qH(x−y) + q²y(x−y) − 2(H+qy)² + 2(H+qy−k₀(xy−1)−k₁(x−y))², ∫P₁dπ ≥ 0;
 P₂ := Φ(y)(x−y) − 2Ψ(y)² + 2(Ψ(y)−k₀(xy−1)−k₁(x−y))², ∫P₂dπ ≥ 0;
 P₃ := G + 2qH(x−y) + q²y(x−y) − 2(H+qy−k₀)² + 2x(p₁+p₂x/2+q−k₀y)², ∫P₃dπ ≥ 0.
*P₁:* (g) for F = H(τ)+qβ, (d), (e), and (h) with X = F − k₀(βτ−Id) − k₁(τ−β).
*P₂:* the same with F = Ψ(β), (f), and X = F − k₀(βτ−Id) − k₁(τ−β).
*P₃:* F = H(τ)+qβ−k₀Id. As Eβ = Eτ and Eτβ = Id, EF = E[H(τ)+qτ−k₀τβ] = E τW with W = p₁+q+p₂τ/2−k₀β; use the second part of (h).
All traces are of the form tr g(τ)h(β): in P₁, X = A(τ)+q′β−k₀βτ, and tr X^TX = tr[A²+2q′Aβ−2k₀τAβ+q′²β²−2k₀q′β²τ+k₀²τβ²τ]; in P₃, tr WτW = tr[aτa−2k₀aτβ+k₀²βτβ], a = p₁+q+p₂τ/2; in P₂ the same with functions of β.

**2.4 Certificate.** P₁, P₂, P₃ are quadratic forms in θ₁ = (p₁,p₂,q,k₀,k₁), θ₂ = (v₀,v₁,k₀,k₁), θ₃ = (p₁,p₂,q,k₀); let 𝐏_i(x,y) be their matrices. If Q ≥ 0 is a symmetric matrix with Q₁₂ ≥ 0, then ∫tr(Q𝐏_i)dπ ≥ 0 for i = 1, 3: write Q = VV^T, rotate the columns such that the first two rows of V are (a,0,0,…), (b,c,0,…) with a,b,c ≥ 0; so Q is a sum of θθ^T with θ₁θ₂ ≥ 0. For i = 2 every Q ≥ 0 is allowed.
The file `cert_J.json` contains rational numbers a, b, δ ≥ 0 and positive definite rational matrices Q₁,…,Q₇ with (Q₁)₁₂,(Q₃)₁₂ ≥ 0 such that, with m₆ = (1,x,y,x²,xy,y²), m₃ = (1,x,y), *identically*
 1.34 − x²y² = a(xy−1) + b(x−y) + δ(1−x) + tr Q₁𝐏₁ + tr Q₂𝐏₂ + tr Q₃𝐏₃ + m₆Q₄m₆^T + x·m₃Q₅m₃^T + y·m₃Q₆m₃^T + xy·m₃Q₇m₃^T.
Integration with (1) gives ∫x²y²dπ ≤ 1.34, i.e. E|βτ|² ≤ 1.34 n and E|T′−Id|² = E|T′|² − n ≤ .34 n. ∎
`verify_J.py` builds the 𝐏_i from the formulas in 2.3, compares all 15 coefficients exactly and checks definiteness by an exact LDL^T decomposition.

**2.5 The two consequences.** (6.6(b),(c)) Var|Y|² ≤ 4E|T′|² ≤ 5.36 n. (6.5(b)) |cum₄|² ≤ 9·8·E|T′−Id|² ≤ 24.48 n. ∎

*Tests.* For the uniform law, the Laplace law and two laws between Gauss and uniform the pair (τ,β) was computed; all three forms are ≥ 0 and J = .2000, .2500, .1657, .1302 (`sanity.py`).

*Limit of the method.* With arbitrary weights w (steps, logarithms, quadratic functions) and all weights 1−c+cτ in (h) a linear program gives J = .3334, so at best c_e = 5.334 and 24.0. An entropy window (.13 ≤ e ≤ .153) does not improve it. The same program for B = E tr τ/n gives .968–.9705, so `LEMMA_29_30.md` is already optimal in this class.

**After the checks.** Section 2 was checked by reader B (`CHECK_VARIANCE_by_B.md`) and reader A (`VARIANCE_check_A.md`), each with an own program; both found it correct. p₁p₂ ≥ 0 in 2.3 includes both signs (replace H by −H), and in 2.4 only δ has to be ≥ 0. Sections 3 and 4 are newer and have not been checked by anybody else.

## 3. Var⟨MX,X⟩ ≤ 8|M|²: a complete proof from published results
All proofs for n ≥ 14 use this theorem of B. Letwin (arXiv:2607.24164, unrefereed). The proof below is his; the regularity part is shorter, and the H⁻¹ step is done directly. Outside input: (M1) existence of the moment map: Cordero-Erausquin and Klartag, J. Funct. Anal. 268 (2015), Theorem 2; (M2) its regularity: Klartag, *Logarithmically-concave moment measures I*, Lecture Notes in Math. 2116 (2014), Section 1; (M3) the Brascamp–Lieb variance inequality (1976); (M4) smooth solvability of the Neumann problem on an ellipsoid. For (M2) the paper needs K bounded and V smooth with bounded derivatives on K, which holds below; it then states that φ is smooth on Rⁿ (after Wang–Zhu, Donaldson, Berman–Berndtsson), that ∇φ is a diffeomorphism onto K, and Δφ ≤ 2 sup_K|x|² (Theorem 1.1). I compared both statements with the arXiv versions 1304.0630 and 1309.2767; I did not check their proofs.

**Theorem 3.** Let X be isotropic and log-concave in Rⁿ, M symmetric. Then Var⟨MX,X⟩ ≤ 8|M|².

**Step 0 (reductions).** Replace X by X+√ε·G (G Gaussian, independent), condition on the ball of radius ε^{−1/2}, and normalize by an affine map. All moments up to order 4 converge. So let the law μ of X have the density e^{−V} on an open ellipsoid K, V smooth and convex on Rⁿ. We may also assume that M is invertible. Put H := |M| > 0, S := sgn M; so M = SH = HS, S² = Id, |H| = |M|.

**Step 1 (moment map).** By (M1), (M2) there is a smooth convex φ: Rⁿ → R such that ∇φ: Rⁿ → K is a diffeomorphism that maps ν := e^{−φ}dy to μ, and τ := D²φ is positive definite and bounded. So log det τ = −φ + V(∇φ). Let Y ~ ν, X = ∇φ(Y), and Lu := tr(τ⁻¹D²u) − ∇V(∇φ)·∇u. Since Σ_a∂_a((τ⁻¹)_ab e^{−φ}) = −e^{−φ}Σ_d(τ⁻¹)_bd∂_d(log det τ + φ) = −e^{−φ}V_b(∇φ),
 E vLu = −E⟨τ⁻¹∇u,∇v⟩ if u or v has compact support (v Lipschitz is enough). (3.1)
Also E φ_l G = E ∂_l G for bounded G with bounded gradient (cut-off; φ_l is bounded). So Eτ = E∇φ∇φ^T = Id.

**Step 2.** Differentiate log det τ = −φ + V(∇φ) twice:
 Lτ + τ = P + Q, P = τD²V(∇φ)τ ≥ 0, Q_ij = tr(τ⁻¹∂_iτ τ⁻¹∂_jτ), Q ≥ 0. (3.2)

**Step 3.** Let F := H^{1/2}τH^{1/2}, g := |F|² = tr(HτHτ), 𝒟 := Σ(τ⁻¹)_ab tr(H∂_aτH∂_bτ) ≥ 0. By (3.2)
 Lg = 2tr(HτH·Lτ) + 2𝒟 = −2g + 2tr(HτHP) + 2tr(HτHQ) + 2𝒟. (3.3)
(a) tr(HτHP) ≥ 0. (b) tr(HτHQ) ≥ 𝒟 at every point: both sides are invariant under linear changes of y, so let τ = Id, H = diag(b_i), b_i ≥ 0, at this point. With the symmetric tensor C = D³φ the difference is Σ(b_i² − b_ib_j)C²_ijk = ½Σ(b_i − b_j)²C²_ijk ≥ 0.
(c) E Lg = 0. By (3.3) Lg + 2g ≥ 0, and g is bounded. Let ψ := φ − min φ + 1; Lψ = n − ∇V(X)·X is bounded, |Lψ| ≤ D₀. Let η be smooth and nonincreasing, η = 1 on (−∞,1], η = 0 on [2,∞), χ_R := η(ψ/R); χ_R has compact support and increases to 1. Lχ_R = η′Lψ/R + η″⟨τ⁻¹∇ψ,∇ψ⟩/R². (3.1) with u = ψ, v = (3R−ψ)₊ gives E 1_{ψ<3R}⟨τ⁻¹∇ψ,∇ψ⟩ = E(3R−ψ)₊Lψ ≤ 3RD₀. So E|Lχ_R| = O(1/R), and E χ_R(Lg+2g) = 2E χ_Rg + E gLχ_R → 2E g. By monotone convergence Lg is integrable and E Lg = 0.
So E g ≥ 2E𝒟. (d) (M3) for ν and the bounded entries of F, with EF = H: E|F − H|² ≤ E𝒟. Hence E g − |H|² ≤ ½E g, that is E|F|² ≤ 2|H|². (3.4)

**Step 4.** W := H^{1/2}X has a density e^{−V_W} on an ellipsoid K_W, V_W smooth and convex. By Step 1, E W_kψ(W) = E Σ_jF_kj∂_jψ(W) for ψ smooth on the closed ellipsoid. (3.5)
Let f(w) := ⟨Sw,w⟩ − tr M. Then f(W) = ⟨MX,X⟩ − tr M has mean 0. Let u solve Δu − ∇V_W·∇u = −f in K_W, ∂_nu = 0 on the boundary (M4). Bochner's formula with the boundary term gives E f(W)² = E|D²u|² + E⟨D²V_W∇u,∇u⟩ + ∫_{∂K_W}II(∇u,∇u)e^{−V_W} ≥ E|D²u(W)|², because K_W is convex. By (3.5)
 E f(W)² = E⟨∇f,∇u⟩(W) = 2E⟨SW,∇u(W)⟩ = 2E tr(SF D²u(W)) ≤ 2(E|F|²)^{1/2}(E f(W)²)^{1/2}.
So Var⟨MX,X⟩ = E f(W)² ≤ 4E|F|² ≤ 8|M|². ∎
(Test of 3(b): 20,000 random triples τ, H, C, no violation, `code_variance/letwin_check.py`.)

## 4. Smaller constants for small entropy deficit
Let e(Y) := (h(γ) − h(Y))/n; as Y = T(Z), e(Y) = −n⁻¹E tr log τ = −∫log x dπ. If e(Y) ≤ ē, then E|T′−Id|² ≤ J n, Var|Y|² ≤ 4(1+J)n, |cum₄(Y)|² ≤ 72J n with

| ē | .11 | .10 | .09 | .08 | .07 | .06 | .05 | .04 |
|---|---|---|---|---|---|---|---|---|
| J | .333 | .325 | .314 | .301 | .287 | .273 | .258 | .240 |
| c_e = 4(1+J) | 5.332 | 5.300 | 5.256 | 5.204 | 5.148 | 5.092 | 5.032 | 4.960 |
| 72 J | 23.976 | 23.400 | 22.608 | 21.672 | 20.664 | 19.656 | 18.576 | 17.280 |

*Proof.* For c ≥ 1, l ≥ log c and v = x/c − 1 let E_c(x) := −l − v + v²/2 − v³/3. As −log(1+v) ≥ −v + v²/2 − v³/3 for all v > −1 (the difference vanishes at 0 and has the derivative v³/(1+v)), E_c(x) ≤ −log x for x > 0; so ∫(ē − E_c(x))dπ ≥ 0. In the identity of 2.4 terms μ_c(ē − E_c(x)), μ_c ≥ 0, are added (c = 1, 11/10, 5/4). Certificates `cert_J_e*.json`, checker `verify_J2.py` (exact; it also accepts `cert_J.json`). ∎
*On a box.* For the law X′ of Section 1: e(X′) = log(sC^{1/n}) + d_n, d_n = ½log(2πe(n+1)) − 1 − n⁻¹log(n!κ_n) ≤ .152/n for 14 ≤ n ≤ 100 (computed). So one may take ē = log v + n⁻¹log H + .152/n. For ē ≥ .12 the gain is below 1 %; so this helps only for s below about 1.11, not in the hard region.

## 5. The hard region C ∈ [.96,.99], s ∈ [1.14,1.165]: no new inequality with a complete proof
What I tried, and why it does not help:
1. *Transport inequality with a non-uniform direction ω.* sX′·Z′ ≤ R₁R₂min(ρ,h(ω)) also holds if ω has a density L with respect to σ. Moving Z along the odd nonlinear part of T increases E X′·Z′. With V = ⟨(z−1)²⟩ this would give C ≥ B + tδ_n − √V·t − O(t²), δ_n ≈ .0142 (n = 57), .0123 (n = 76), t up to about .8 (estimate, not proved). For V = 0 this cuts C < .978 at n = 57, for V = 10⁻⁴ only C < .972. It never reaches C ≥ .98.
2. *B.* A linear program with all weights w gives B ≥ .968 (e ≤ .153) and .9705 (e ≤ .13); so `LEMMA_29_30.md` cannot be improved in this way. For products of one-dimensional laws the true value is about .979.
3. *J.* The optimum J = .3334 belongs to a fictitious law of τ (a pure second chaos with a nearly parabolic spectral density), which no real law has. True values: .25 (Laplace), .20 (uniform), ≤ .14 for the balls of the operator norm and of the nuclear norm (large matrices).
4. *A constant below 8 for even laws and all M.* Integrating the inequalities of 2.2 over all scales gives E tr τ⁴ ≤ 30 tr E₀⁴; at most about 4 would be useful.

**A lead for the fourth cumulant (not proved).** Let X be even, X̃ an independent copy, U, V = (X ± X̃)/√2. Then cum₄(X) = 2E[(Cov(U|V) − Id)⊗(VV^T − Id)] (symmetrized), and Var⟨QV,V⟩ ≤ 5|Q|² by Theorem 3. So |cum₄|² ≤ 20J′n with J′ := n⁻¹E|Cov(U|V) − Id|². For products of Laplace laws J′ = .647, that is 12.9 n (true value 9 n); for uniform laws J′ = .333. If J′ ≤ .7 were proved in all dimensions, 24.48 could be replaced by 14. With a Gaussian vector in the place of X̃ the same estimate is again nearly sharp for the Laplace law.
