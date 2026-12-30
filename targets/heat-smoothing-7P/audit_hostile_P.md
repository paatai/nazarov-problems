Curated by Paata Ivanisvili

# N213, Line P: hostile audit of `n213_P_audit_version.md` (md5 304d13131928498f41028d49c25ddede)

Role: hostile auditor. 30 December 2026, 08:53 PT to 10:58 PT. No other audit and no blind reconstruction of this target was read. Code: `n213_P_audit_code/` (certificate and counterexamples: `certificate_alpha1.py`, `two_atoms.py`; searches: `core.h`, `alphacont.cpp`, `krawt2.cpp`, `c1prime.py`, `firstorder_mid.py`, `mindim.py`, `square_p1000.py`).

## 0. Verdicts

| claim | verdict |
|---|---|
| Theorem 1 / S1 (entropy inequality, Schrödinger group) | **VALID WITH FIXES** (cosmetic: F1 growth of Φ, F2 one line at time 0). Step 1 confirmed by a second proof (2.1); numerical check 1.9 |
| Theorem 2 / S2 (constant at most 1/(p−1) in flat space), Lemma 2.1 | **VALID WITH FIXES** (F3: one inequality in Lemma 2.1 has a wrong reason; complete repair in 1.2). Not new for the sheet: item (xii) |
| Theorem 3 / S3 (convexity implies (SC) and the constant 2d/p, real f with zeros) | **VALID** as an implication. Its hypothesis is false for every p > 2 (next line), so the last sentence must be changed (F4) |
| Theorem 4(a) / S4, 4(b), (c) / S5 | **VALID**; S5 also checked with 60 digits (1.8). The remark after the proof needs F6 |
| Conjecture 5 | **FALSE for every p ∈ (2,∞)** on the cube, for f = x_1⋯x_m ∈ T_m (2.7; p = 4: n = 8 is enough). Also false at α = 1 on {−1,1}² (1.7, rational certificate). The weaker statements 2M_f(σ) ≤ M_f(0)+M_f(2σ) and M_f(σ) ≤ log‖f‖_p−dσ on T_d are false for every p > 2 as well |

The counterexample in one line: p = 4, f = x_1⋯x_8, u = 1_{(1,…,1)}+1_{(−1,…,−1)}: as σ → ∞, |E f(P_σu)^{1/2}| ≈ 10.39·e^{−8σ}‖u‖_2^{1/2}, while convexity would give at most e^{−8σ}‖u‖_2^{1/2}.

## 1. Log of the steps

### 1.1 Theorem 1, read line by line (09:00 PT)

Everything below was recomputed by hand from the definitions.

| step | what I checked | result |
|---|---|---|
| set-up | ∂_z𝓡 = Σ∂_{ζ_j}²𝓡 (both are multiplication of R̂ by −\|ξ\|²); ∬ρ_z = 1; ∫\|η\|²e^{−2ξ·η}γ_σ = e^{2σ\|ξ\|²}(nσ+4σ²\|ξ\|²), hence (1.1); (1.2) by inserting log γ_σ | correct |
| (1.3), first derivative | ∂_z̄γ_σ = ½∂_σγ_σ = ¼Δ_ηγ_σ. ∂_{η_j}² = −(∂_{y_j}−2∂_{ζ̄_j})² = −∂_{y_j}²+4∂_{y_j}∂_{ζ̄_j}−4∂_{ζ̄_j}², and γ_σ does not depend on y, so ¼Δ_η ≡ −Σ∂_{ζ̄_j}² under ∬…γ_σ. Σ∂_{ζ̄_j}²Φ = Φ_{𝓡̄𝓡̄}q̄+Φ_{𝓡̄}conj(Σ∂_j²𝓡). The first-order terms cancel: ∂_z̄F = −∬Φ_{𝓡̄𝓡̄}q̄γ_σ | correct |
| (1.3), second derivative | q̄ is antiholomorphic in z and in ζ; ¼Δ_η ≡ −Σ∂_{ζ_j}²; ∂_𝓡²∂_𝓡̄²Φ(\|𝓡\|²) = 2Φ''+4UΦ'''+U²Φ'''' = (U²Φ'')'' | correct |
| convergence of all integrals | \|𝓡\| ≤ C_M(1+\|y\|)^{−M}e^{C\|η\|} for z in compact subsets of {Re z ≥ 0}, also for derivatives (R̂ ∈ C_c^∞, integrate by parts in ξ); against γ_σ this is enough if Φ and its derivatives grow at most polynomially. The text says only "Φ smooth on [0,∞), Φ(0) = 0" | cosmetic fix F1 |
| Φ_ε | Φ_ε'' = 1/(U+ε), U²/(U+ε) = U−ε+ε²/(U+ε), second derivative 2ε²/(U+ε)³ ≥ 0 | correct |
| ε → 0 | Φ_ε(U)−U log U = U log(1+ε/U)+ε log(1+U/ε), and log(1+x) ≤ √x, so 0 ≤ Φ_ε(U)−U log U ≤ 2(εU)^{1/2}; ∬\|𝓡\|γ_σ is locally bounded in z. So F_ε → 𝐇 locally uniformly, 𝐇 is continuous and subharmonic | correct (even better bound than in the text) |
| boundary values | η = σ^{1/2}η', U\|log U\| ≤ C(U^{1/2}+U²), majorant (1+\|y\|)^{−M}e^{C\|η'\|}γ_1(η') with M > n | correct, 𝐄 is continuous on {Re z ≥ 0}, 𝐄(iτ) = S_τ |
| lower bound | \|𝓡(z,y+iη)\|² ≤ (2π)^{−n}‖R̂‖_1²e^{\|η\|²/2σ} from \|ξ\|\|η\|−σ\|ξ\|² ≤ \|η\|²/4σ; with (1.1) 𝐄 ≥ −log C_R−n/2, uniformly in the half plane | correct |
| minimum principle | w = 𝐄−P[min(S,M)]+δ log\|z+1\| is superharmonic, liminf ≥ 0 at finite boundary points (S−min(S,M) ≥ 0, \|z+1\| ≥ 1), → +∞ at ∞ since 𝐄 is bounded below; so w ≥ 0; δ → 0, then M → ∞ by monotone convergence | correct |
| y-marginal | 𝓡(σ,y+iη) = (4πσ)^{−n/2}e^{\|η\|²/4σ}∫R(x)e^{−\|y−x\|²/4σ}e^{−iη·(y−x)/2σ}dx; Plancherel in η gives (2πσ)^{−n/2}∫\|R(x)\|²e^{−\|y−x\|²/2σ}dx | correct |
| h(H) | second moment nσ(1+4σ‖∇R‖²/n), Gaussian maximum | correct |
| Costa + de Bruijn | concavity of e^{2h(X+√tZ)/n} on (0,∞), continuity of h at t = 0, I(X+√εZ) ≤ I(X): h(Y) ≤ S_0+(n/2)log(1+σI/n), I = 4‖∇\|R\|‖² ≤ 4‖∇R‖² | correct (at t = 0 one needs the limit ε → 0, one line, F2 cosmetic) |
| equality case | \|R\|² = N(0,vI): variance v(1+τ²/v²) at time τ; log\|1+z/v\|² is harmonic with logarithmic growth, so its Poisson integral at σ is 2log(1+σ/v); ‖∇R‖² = n/4v | equality, correct |
| approximation | R_k → R in 𝒮 with R̂_k ∈ C_c^∞, ‖R_k‖_2 = 1; ∫\|x\|²\|e^{iτΔ}R_k\|² ≤ (‖∇R̂_k‖+2\|τ\|‖∇R_k‖)², so S_τ(R_k) ≤ C log(2+\|τ\|) and S_τ(R_k) ≥ −2log‖R̂_k‖_1+n log 2π uniformly in k: dominated convergence | correct |

Consistency test at σ → ∞: S_τ = S(\|R̂\|²)+n log(2\|τ\|)+o(1), so Theorem 1 divides out to S(\|R̂\|²) ≤ S_0+n log(2‖∇R‖²/n). This is exactly the sum of the Gaussian maximum of entropy for \|R̂\|² and of the Euclidean logarithmic Sobolev inequality. So the theorem interpolates between a trivial statement (σ → 0) and a sharp known one (σ → ∞). No contradiction.

### 1.2 Theorem 2 and Lemma 2.1, read line by line (09:02 PT)

| step | what I checked | result |
|---|---|---|
| G entire, \|G(x+iy)\| ≤ Ce^{\|y\|} | G ∈ L^{p'} with compact spectrum is bounded (Nikolskii); on the line through x in direction y the spectrum is in [−1,1] (Bernstein) | correct |
| v = log\|g\|+m log\|z\|, M = ∫e^{p'v} | mp' = n−1, M(θ) < ∞ for a.e. θ, ∫M(θ)dθ = 2∫\|G\|^{p'}; if g ≡ 0 the claim for θ is empty | correct |
| "e^{p'(v−Im z)} is subharmonic of polynomial growth, hence ≤ the Poisson integral" | **the reason is not sufficient**: Im z is harmonic, ≥ 0, of polynomial growth, with boundary values 0. The growth of e^{p'(v−Im z)} is of the order \|z\|^{n−1}, not o(\|z\|) | the inequality is true; repair F3 below |
| sup bound v ≤ C_2 on ℝ | mean value of e^{p'v} over unit discs, ∫e^{p'v(t+is)}dt ≤ e^{p'\|s\|}M: C_2 = 1+(1/p')log(2M/π) | correct |
| comparison function U_m | on D the number m²−z² is never in (−∞,0], so Re√ > 0 and m+√(m²−z²) ≠ 0; U_m harmonic in D∖{0}; on ∂D: √ is imaginary, \|m+i√(x²−m²)\| = \|x\|, so U_m = 0; at ∞ √(m²−z²) = −iz(1+O(m²/\|z\|²)) for Im z > 0, so U_m = \|Im z\|+O(1); at 0 U_m = m log\|z\|+O(1) | correct |
| maximum principle in D∖{0} | v−C_2−U_m is bounded above near 0 and near ∞, limsup ≤ 0 on ∂D (v u.s.c., U_m continuous); isolated point {0} is removable, ∞ is one boundary point of a domain with non-polar complement | correct |
| sign of U_m | φ(s) = arccosh(1/s)−√(1−s²), φ' = −√(1−s²)/s < 0, φ(1) = 0; κ = φ(1−δ_2) | correct |
| quotient of F | exponents of r: (n−1)−(n−1)(p−2)/p−2(n−1)/p = 0; (n−1)/(pr) → 1/((p−1)(1−2δ_1)); limit (p−1)·((p−1)(1−2δ_1))^{−2} | correct |
| distance to X | X^⊥ ⊂ {supp Ĝ ⊂ closed unit ball}; dist = sup over the unit ball of X^⊥ of \|∫_{supp F}FG\| ≤ (C_pm)^{1/p'}e^{−κm}‖F‖_p; supp F ⊂ {\|x\| ≤ (1−δ_1)m} for √n ≤ δ_1m | correct |
| smoothing | ‖∇e^{sΔ}‖_{p→p} ≤ (n/2s)^{1/2}; ‖ΔF‖_p, ‖∇ΔF‖_p ≤ C(p,χ)‖F‖_p since n/r, 1/L = O(1) on supp F; total relative error ≤ C n^{1/2}ε_n^{1/2} → 0; the real part keeps the spectral condition | correct |
| last step | (g,G) ↦ \|g\|^{p−2}\|G\|² is uniformly continuous on bounded sets of L^p×L^p → L¹ (p > 2), with a modulus independent of n | correct |

**Repair F3 (complete text).** *In the upper half plane w(z) = v(z)−Im z is subharmonic and w(z) ≤ m log⁺|z|+C, so w grows more slowly than |z|. By the Phragmén–Lindelöf principle for the half plane w ≤ P[v|_ℝ], the Poisson integral of the boundary values (take continuous b_k ↓ v on ℝ with −k ≤ b_k(t) ≤ m log⁺|t|+C+1; the function w−P[b_k]−δ Re(1−iz)^{1/2} has limsup ≤ 0 on ℝ and tends to −∞ at ∞, because Re(1−iz)^{1/2} ≥ |1−iz|^{1/2}/√2 for Im z > 0; so it is ≤ 0; let δ → 0, then k → ∞). By Jensen's inequality e^{p'w} ≤ e^{p'P[v]} ≤ P[e^{p'v}]. Integration over t ∈ ℝ gives ∫e^{p'v(t+is)}dt ≤ e^{p's}M for s > 0; the lower half plane is the same.* The rest of the proof is unchanged.

*Order of the constants.* p, δ → δ_1 with 1/((p−1)(1−2δ_1)²) < 1/(p−1)+δ/2 → χ (depends on p) → κ = κ(δ_1) → n (large: √n ≤ δ_1m, supp F away from 0, quotient of F within δ/4 of its limit, relative error C n^{1/2}ε_n^{1/2} small) → ε_n → h → s = ε_n. Consistent; n ≥ 2 is needed (m > 0) and harmless. In Theorem 1: R̂ ∈ C_c^∞ fixed → ε → 0 for z in compact sets; then δ → 0, then M → ∞ in the minimum principle; at the end R_k → R. In Theorem 3: n, f → r_n → C(n,f), then σ → ∞ for the comparison and σ → 0 for the derivative; no uniformity in n is used.

Comparison with the sheet: item (xii) has the lower bound 1/(p−1) for the constant in flat space and already states that it is best possible for all dimensions together. Theorem 2 is this optimality statement. No contradiction with (x)–(xii); the two results together give the exact constant 1/(p−1).

### 1.3 Theorem 3, read line by line (09:03 PT)

| step | what I checked | result |
|---|---|---|
| (a) M_f(0) | exponents p, 2/α, 2 sum to 1; f\|R\|^αR = \|f\|^p, ‖R‖_2^{1+α} = (E\|f\|^p)^{1/p'} | correct |
| (a) decay | E u ≥ 2^{−n/2}‖u‖_2 for u ≥ 0; \|û(S)\| ≤ û(∅) (this is where u ≥ 0 is used); Σ_{S≠∅}ρ^{\|S\|} = (1+ρ)^n−1 ≤ ½ for \|ρ\| ≤ r_n; the product is holomorphic and bounded by (3/2)^α2^{n/2} in \|ρ\| ≤ r_n; the coefficient of ρ^l has degree ≤ l in x; the first d coefficients of the pairing with f vanish; Schwarz lemma: ≤ B(ρ/r_n)^d, uniformly in u, v | correct |
| (b) convexity | M_f(σ)+dσ is convex on [0,∞) and bounded above, so it is non-increasing | correct |
| (b) insertion, **f with zeros** | f(P_σ\|R\|)^αP_σR = 0 where f = 0. Where R ≠ 0: f\|R\|^αR(1−σN\|R\|/\|R\|+O(σ²))^α(1−σNR/R+O(σ²)) with f\|R\|^αR = R². At zeros of R also \|R\|N\|R\| = R·NR = 0. So the first order term is −σ(αE\|R\|N\|R\|+E RNR) for every real f, with or without zeros | correct; the zeros make no problem |
| (b) edge inequality, equal signs | (a−b)(a^{p−1}−b^{p−1}) ≥ (4(p−1)/p²)(a^{p/2}−b^{p/2})², (2/p)(1+α) = 4(p−1)/p²; b = 0 included | correct |
| (b) edge inequality, opposite signs | a^{p−2}+b^{p−2} ≥ 2(ab)^{(p−2)/2}; (2/p)[(A+B)²+α(A−B)²] = (4(p−1)/p²)(A²+B²)+(8/p²)AB; difference ≥ ((p−2)²/p²)(A²+B²)+(2−8/p²)AB ≥ 0 for p ≥ 2 | correct |
| conclusion | d/dt E\|f_t\|^p = −pE\|f_t\|^{p−2}f_tNf_t ≤ −2dE\|f_t\|^p, so ‖P_tf‖_p ≤ e^{−(2/p)dt}‖f‖_p; convexity is needed for every f_t, i.e. for all of T_d | correct |

So S3 is true as stated, with the constant 2d/p, for every real f. The proof uses convexity only through M_f(σ) ≤ M_f(0)−dσ. Hence it is enough to have this inequality, called (C1') below. (It is false in general, see 2.7.)

### 1.4 Theorem 4, read line by line

| step | what I checked | result |
|---|---|---|
| (a) reducible N | sup of Σw_ie^{M_i}a_i^αb_i under Σw_ia_i² = Σw_ib_i² = 1 is (Σw_ie^{pM_i})^{1/p} (Hölder with p, 2/α, 2), a maximum for α = 1; log Σw_ie^{pM_i} is convex if all M_i are; components with f_i = 0 drop out | correct |
| (a) holomorphy | σ_0 > 0, N irreducible: P_{σ_0}u > 0, so (P_zu)^α is holomorphic near σ_0; φ(σ_0) = e^{M_f(σ_0)} > 0 | correct |
| (a) domination | \|P_{σ+iτ}u\| ≤ P_σ\|e^{−iτN}u\|, e^{−iτN} unitary on L²(π); f ≥ 0 and α ≥ 0 are used here | correct |
| (a) conclusion | log\|φ\| harmonic, ≤ M_f(Re z), equality at σ_0: sub-mean value inequality on small circles; M_f(Re z) is continuous and does not depend on Im z, so it is subharmonic, i.e. M_f convex on (0,∞), and on [0,∞) by continuity | correct |
| (b) second variation at 0 | −½E r²[α(2−α)ξ²−2αξη+η²], determinant 2α(1−α) > 0; uniqueness in Hölder's inequality needs f ≠ 0 everywhere, not irreducibility | correct |
| (b) expansion | with X = ξ−A+⟨A⟩, Y = ζ−B+⟨B⟩ (a, b = centred A, B) the bracket is ⟨−αa²−b²−2αaX−2bY−½α(2−α)X²−½Y²+αXY⟩; max over Y at Y = αX−2b, then over X at X = −(a+b)/(1−α): value ⟨(αa+b)²⟩/(1−α). The terms with ⟨A⟩, ⟨B⟩ cancel | correct, M_f''(0) = 2Var(𝓔)/(1−α) |
| (c) | for αa+b = 0 the maximizers are ξ = ζ = 0; the value at (r,sr) differs from M_f(σ) by O(σ⁴) (gradient zero at the maximizer); third order coefficient ⅓[α(⟨AA_2⟩−⟨A³⟩)+⟨BB_2⟩−⟨B³⟩]; ground state substitution for N and for N_s (only the off-diagonal entries enter) | correct, M_f'''(0) as stated |

### 1.5 Conjecture 5: preliminary finding (09:11 PT), to be certified below

**Conjecture 5 seems to be false in the stated generality ("every finite X, every N").** Four-point space, π = ¼, s = (+,+,−,−), Ns = ls, f = s(1+εg), ε = 0.005, α ≈ 0.65: the second difference of M_f at σ = 0.97, step 0.02, is −8.1e−11 (rounding errors about 1e−15). At this σ the pair (1,s) is still the global maximizer for f = s, but the local branch is not convex. This contradicts the sentence "in all examples found (1,f_0) had stopped being the global maximizer before that" in the remark of Section 4. The cube is not affected by this example. Next: a larger and cleaner violation, certification, and the question whether anything of this kind exists on {−1,1}^n.

### 1.6 Conjecture 5 fails already on the square {−1,1}² (09:32 PT; certificate follows)

α = 1, f = (−0.99847, 1, 0.99681, −0.99847) on {−1,1}² (order (+,+), (−,+), (+,−), (−,−)), σ = 3.346, h = 0.122: M_f(σ−h)+M_f(σ+h)−2M_f(σ) ≈ −2.8e−5; the constrained maximum is computed exactly there (all supports, eigenvalues of principal submatrices). The same with α = 1−1e−5 near σ = 0.26 (exact second derivative and finite differences agree). So the conjecture is false in the case that matters (cube), at least for α = 1 and for α < 1 near 1.

**It is false also for f ∈ T_d, for every d ≥ 1** (α = 1): for f on {−1,1}^n and the new variable y put F(x,y) = f(x)y. Write U(x,y) = U_0(x)+yU_1(x) and T_f = P_σfP_σ (in x). Then P_σ(F·P_σU) = e^{−σ}(y·T_fU_0+T_fU_1), so ‖P_σ(F·P_σU)‖² = e^{−2σ}(‖T_fU_0‖²+‖T_fU_1‖²) = e^{−2σ}·½(‖T_fU_+‖²+‖T_fU_−‖²) with U_± = U_0±U_1 ≥ 0. This is ≤ e^{−2σ}e^{2M_f(σ)}‖U‖², with equality for a maximizer U_0 of f and U_1 = 0. Hence M_F(σ) = M_f(σ)−σ exactly. Multiplication by d new variables gives tail functions of level d with the same second differences.

### 1.7 Conjecture 5 is FALSE: complete proof for α = 1 on {−1,1}² (09:38 PT)

**Proposition A.** Let X = {−1,1}², N as in the text, α = 1, and f_ε(x) = x_1x_2−ε(3(x_1+x_2)+1). For all small ε > 0 the function M_{f_ε} is not convex. More exactly, with C = cosh σ,
   M_{f_ε}(σ) = −2σ+ε·m(σ)+O(ε²), locally uniformly in σ, m(σ) = max(6C−C², 2C²−1),
and near σ_0 = arccosh 2 one has m = 6C−C² (8 > 7 at C = 2) with m''(σ_0) = 6C−4C²+2 = −2 < 0.

*Proof.* Put r = e^{−σ}, u = a+b_1x_1+b_2x_2+c·x_1x_2, T_σu = P_σ(f_εP_σu), R_σ = r^{−2}T_σ. The matrix of T_σ in the Walsh basis is r^{|A|+|B|}f̂_ε(A△B). So R_σ = R_0+εR_1(σ), where R_0(a,b_1,b_2,c) = (c,b_2,b_1,a) is an isometry of L². Hence ‖R_σu‖² = ‖u‖²+2ε⟨R_0u,R_1u⟩+O(ε²‖u‖²), and M = −2σ+ε·m+O(ε²) with m(σ) = max{⟨R_0u,R_1(σ)u⟩ : u ≥ 0, ‖u‖_2 = 1}. Reading off the entries of R_1,
   ⟨R_0u,R_1u⟩ = −[2ac·cosh 2σ+2b_1b_2]−6C(a+c)(b_1+b_2).
Let 2p, 2m_1, 2m_2, 2w be the values of u at (−,−), (+,−), (−,+), (+,+), so p²+m_1²+m_2²+w² = 1. Then a+c = p+w, b_1+b_2 = w−p, 4ac = (p+w)²−(m_1+m_2)², 4b_1b_2 = (p−w)²−(m_1−m_2)², and
   ⟨R_0u,R_1u⟩ = ½[(m_1+m_2)²cosh 2σ+(m_1−m_2)²]−½[(p+w)²cosh 2σ+(p−w)²]+6C(p²−w²).
Since cosh 2σ ≥ 1 the first bracket is ≤ 2(m_1²+m_2²)cosh 2σ. Since p, w ≥ 0 (here u ≥ 0 is used) the second one is ≥ (p²+w²)(1+cosh 2σ) = 2C²(p²+w²). So the form is ≤ (2C²−1)(m_1²+m_2²)+(6C−C²)p²−(6C+C²)w² ≤ max(6C−C², 2C²−1), and both values are attained (u = 2·1_{(−,−)}, u = √2·1_{x_1x_2=−1}). ∎

**Exact certificate** (rational arithmetic, `n213_P_audit_code/certificate_alpha1.py`): ε = 1/1000, e^{−σ} = 7/25, 4/15, 16/63 (three points in arithmetic progression in σ, middle point σ_0 = log(15/4)): M(σ_−)+M(σ_+)−2M(σ_0) ≤ −3.45·10^{−6} < 0. Lower bound at σ_0 by an explicit u ≥ 0; upper bounds at σ_± by L·I−T² = (positive definite)+(entrywise nonnegative).

**Consequences.**
1. (POS) (the case α = 1) is false, and so is (DISC)-type midpoint convexity between interior points. (The special midpoint inequality 2M(σ) ≤ M(0)+M(2σ) is not refuted by this example.)
2. For α < 1: if ‖u‖_2 = 1 on 4 points then 0 ≤ u ≤ 2, and |t^α−t| ≤ C(1−α) on [0,2]; so M^{(α)}_f → M^{(1)}_f uniformly in σ. Hence **for every small ε there is p_0 < ∞ such that M_{f_ε} is not convex for all p > p_0.** Conjecture 5 is false for all large p, on the square.
3. For f ∈ T_d: F(x,y) = f_ε(x)y_1⋯y_d is a tail function of level d on {−1,1}^{d+2}, and M_F = M_{f_ε}−dσ for α = 1 (computation in 1.6). So **convexity fails also on T_d, for every d ≥ 1 and all p > p_0(d)**. The hypothesis of Theorem 3(b) "for all f, n" can therefore not be proved for large p; Theorem 3 itself (an implication) stays correct.

### 1.8 S5 (Theorem 4(b), (c)) checked numerically (09:58 PT)

`check_S5.py` (60 digits, Newton iteration for the maximizer, central differences): random chains with 3 and 4 states, random f, α = 0.12, 0.59, 0.76, 0.87: M_f'(0) and M_f''(0) agree with the formulas to 8 digits. Four chains with constant 𝓔 (weights fitted by nonnegative least squares), α = 0.50, 0.61, 0.72, 0.79: M'' = 0 up to 1e−13 and M'''(0) agrees to 8 digits. So S5 is correct also numerically. It is a statement at σ = 0 only and does not support convexity for larger σ.

### 1.9 Theorem 1 checked numerically (10:10 PT)

`check_theorem1.py` (n = 1, 40 random real and complex combinations of the first 10 Hermite functions, σ = 0.01, 0.05, 0.2, 1, 5; the free evolution is explicit in this basis): RHS−LHS ≥ 5.8e−8 > 0 in all 200 cases; for the Gaussian RHS−LHS = 0 to 12 digits.

### 1.10 Conjecture 5 for finite p: numerical results (10:33 PT)

*Square {−1,1}², p = 1000* (α = 0.998): f = x_1x_2−0.001822x_1−0.001808x_2−0.000127, σ = 2.7525, h = 0.02: second difference −4.9e−7, M''/M'² = −3.1e−4; two independent programs (exact second derivative by Schur complement; finite differences of global maxima with 280 starts). For p = 2000, 6667, 20000, 2·10⁵ the minimum of M''/M'² is −5.4e−4, −6.9e−4, −7.3e−4, −7.3e−4. For p ≤ 667 I found no negative value on the square.

*p = 4, general chain* (`chain_p4.py`): 4 states, uniform measure, rates J_13 = J_24 = 15, J_14 = J_23 = 1, J_12 = 3/4, J_34 = 0, s = (+,+,−,−), Ns = 32s. For σ ≤ 0.100 the pair (1,s) is the global maximizer for f = s; there the matrix (Q^{−1})'' of the remark in Section 4 has the eigenvalue −0.21 (σ = 0.095) and −1.3 (σ = 0.1). For f = s(1+εg), ε = 0.006, σ = 0.097, h = 0.002 the second difference of M_f is −7.3e−11 (predicted by the second order formula −8.8e−11, rounding 1e−15). So for general chains the conjecture fails also at p = 4; similar examples exist for α between 0.46 and 0.95. The sentence of the remark "in all examples found (1,f_0) had stopped being the global maximizer before that" is not a general fact.

*Cube, moderate p.* Near a character, and near every ±1-valued homogeneous f_0 of level l, the local branch is convex for all σ and all α < 1 (proof in 2.3 below), so the mechanism of the chain example does not exist there. Direct search (minimization of M''/M'² over the region where the maximizer has an active constraint or is not stable under complex variations; acceptance test with at least 800 starts and finite differences): {−1,1}^n, n = 2, 3, all f and f ∈ T_1, and symmetric f for n ≤ 8, α = 0.3–0.97: no negative value. Several apparent violations (for example n = 3, α = 0.9) disappeared when more starts were used. So these searches did not refute the restriction of Conjecture 5 to cubes for p ≤ 60. (Superseded: 2.7 refutes it for every p > 2 in higher dimension, for example n = 8 for p = 4.)

### 1.11 Which weaker statement survives (10:43 PT)

At α = 1 and first order near W_[n] (f = W_[n](1+εg), M = −nσ+ε·k_g(σ)+O(ε²), k_g(σ) = max_{u≥0,‖u‖=1}E g·P_σu·P_{−σ}u) I minimized over all g, with exact constrained maxima: the convexity quotient is clearly negative (−0.012, −0.041, −0.085 for σ = 0.3, 0.6, 1.0, n = 2; negative also for n = 3), but the *midpoint inequality at 0*, 2k_g(σ) ≤ k_g(0)+k_g(2σ), has a positive minimum (0.007, 0.069, 0.37 for n = 2; positive for n = 3). Near sign functions of 4-state chains the midpoint inequality also holds (2·10⁶ random parameters). So
   (MID) 2M_f(σ) ≤ M_f(0)+M_f(2σ)
is not refuted by these first order tests (but see 2.7: it is false for every p > 2 in higher dimension); it would be enough for Theorem 3(b): iterate, M_f(σ)−M_f(0) ≤ 2^{−k}(M_f(2^kσ)−M_f(0)) ≤ 2^{−k}(C−d2^kσ) → −dσ.

### 1.12 The inequality that the application needs (10:48 PT)

(C1') |E f(P_σu)^αP_σv| ≤ e^{−dσ}‖f‖_p‖u‖_2^α‖v‖_2 for f ∈ T_d, u ≥ 0. Joint maximization over f ∈ T_d and u (n = 2,…,5, all d, α = 0.1–0.98, σ = 0.06–3.2, 45 000 runs of a quasi-Newton method): the maximum of the logarithm of the quotient is 0 up to rounding. No violation for n ≤ 5 at these exponents. **In dimension n ≥ 6 (C1') is false, see 2.7.**

## 2. The points that decide the validity: own derivations

**2.1 Theorem 1, Step 1, second proof (powers in place of Φ_ε).** For s > 1 let G_s(z) = ∬|𝓡|^{2s}γ_σ. With Φ(U) = U^s one has (U²Φ'')'' = s²(s−1)²U^{s−2}, so (1.3) gives ∂_z∂_z̄G_s = s²(s−1)²∬|q|²|𝓡|^{2s−4}γ_σ ≥ 0 (for s < 2 first with (U+ε)^s−ε^s−sε^{s−1}U, then ε → 0; |𝓡|^{2s−4} is locally integrable near the zero set for s > 1). As G_1 = 1 and s ↦ (U^s−U)/(s−1) is increasing, 𝐇 is the decreasing limit of the subharmonic functions (G_s−1)/(s−1), s ↓ 1. So 𝐇 is subharmonic. This confirms (1.3) and the limit independently. It also shows where equality comes from: ∂_z∂_z̄𝐇 lives on the zeros of 𝓡; for Gaussians there are none and 𝐇 is harmonic.

**2.2 Theorem 1, Step 3 and item (xii).** The weaker bound 𝐄(σ) ≤ S_0+4σ‖∇R‖² is the derivative at p = 2 of step (2) of (xii) (∬|K_σ|^rγ_σ ≤ ∫|G|^r, K_σ = extension of e^{(p/2)σΔ}G, r = p'): with r = 2−ε, p/2 = 1+ε/2+O(ε²) the first order in ε reads −½𝐇(σ)−σ‖∇R‖² ≤ ½S_0. So the two lines agree. New in Theorem 1 are complex z (the Schrödinger times) and the sharp form n log(1+4σ‖∇R‖²/n).

**2.3 Lemma (local convexity for homogeneous ±1-valued f_0; not in the text).** Let f_0 = ±1, Nf_0 = lf_0, and E f_0e_ie_j = 0 for eigenfunctions e_i, e_j of N with λ_i+λ_j < l. (On the cube: every ±1-valued homogeneous f_0 of degree l.) Then for all σ > 0, 0 ≤ α < 1 the matrix Q(σ) of the remark in Section 4 is positive on 1^⊥ and σ ↦ ⟨g,Q(σ)^{−1}g⟩ is convex.
*Proof.* A = N, B = f_0Nf_0−l; both kill 1. ⟨e^{−zB}e^{−zA}a,b⟩ = Σ_{i,j}e^{(l−λ_i−λ_j)z}(…) contains only exponents ≤ 0, so it is bounded in Re z ≥ 0 and ≤ ‖a‖‖b‖ there (Phragmén–Lindelöf; unitary for Re z = 0). So e^{−2σB} ≤ e^{2σA}; also 1 ≤ e^{2σA}; hence (∗) αe^{−2σB}+1−α ≤ e^{2σA} on 1^⊥, in particular Q > 0. Further ⟨g,(Q^{−1}−½)g⟩ is the maximum over real ξ, η ⟂ 1 of Re h(σ)−(α/2)‖ξ‖²−½‖η‖² (second order expansion of log E f(P_σu)^αP_σv for f = f_0(1+εg), u = 1+εξ, v = f_0(1+εη); this also proves the formula of the remark), where h(z) = α⟨g,e^{−zA}ξ⟩+⟨g,e^{−zB}η⟩+α⟨e^{−zA}ξ,e^{−zB}η⟩−½α(1−α)⟨e^{−zA}ξ,e^{−zA}ξ⟩ (bilinear forms). By (∗) imaginary parts of ξ, η do not increase it, so the maximum over complex ξ, η is the same. For a real maximizer at σ_0, Re h(z) is harmonic and h(σ+iτ;ξ,η) = h(σ;e^{−iτA}ξ,e^{−iτB}η), with unitary factors. This is the sub-mean value inequality. ∎

**2.4 Proposition B (zero-free moduli; auditor's addition, needs its own audit).** Let u ≥ 0 on {−1,1}^n, u ≠ 0, and suppose that for every x the polynomial Σ_hA_h(x)q^h, A_h(x) = Σ_{dist(x,y)=h}u(y), has no zero with Re q > 0. Then (C1') holds for this u, for all f ∈ T_d, v, 0 ≤ α ≤ 1. Consequently, if f ∈ T_d is real, p > 2 and u = |f|^{p/2} has this property, then E|f|^{p−2}fNf ≥ (2d/p)E|f|^p.
*Proof.* For complex |ρ| ≤ 1 let P_ρ be multiplication of W_S by ρ^{|S|}. P_ρu(x) = 2^{−n}Σ_yu(y)Π_j(1+ρx_jy_j) = 2^{−n}(1+ρ)^nΣ_hA_h(x)q^h, q = (1−ρ)/(1+ρ), and |ρ| < 1 ⇔ Re q > 0. So P_ρu(x) ≠ 0 for |ρ| < 1, and (P_ρu(x))^α is holomorphic there (positive at ρ = 0) and continuous for |ρ| ≤ 1. Its ρ^l-coefficient is a polynomial in x of degree ≤ l, as in Theorem 3(a). So φ(ρ) = E f(P_ρu)^αP_ρv has a zero of order ≥ d at 0. For |ρ| = 1 the operator P_ρ is unitary, and |φ(ρ)| ≤ ‖f‖_p‖P_ρu‖_2^α‖P_ρv‖_2 = ‖f‖_p‖u‖_2^α‖v‖_2. The Schwarz lemma gives |φ(ρ)| ≤ |ρ|^d‖f‖_p‖u‖_2^α‖v‖_2. The last statement follows as in Theorem 3(b). ∎
The class is closed under products of functions of disjoint sets of variables. It contains every u ≥ 0 on {−1,1} and on {−1,1}² (a_0+a_1q+a_2q² with a_i ≥ 0 has no root with Re q > 0), hence all products of functions of disjoint pairs of variables; indicators of Hamming spheres; for n = 3 exactly the u with A_1A_2 ≥ A_0A_3 at each x. It does not contain 1_{(+,+,+)}+1_{(−,−,−)} (1+q³ = 0 at q = e^{iπ/3}). So on {−1,1}² (C1') is a theorem for all f, u, although convexity fails there. For moduli that are products of functions of single coordinates the sheet, (vii)(b), has a better constant.

**2.5 (MID) at α = 1 if no constraint is active.** Let T = P_σfP_σ, u ≥ 0 a unit maximizer of ‖Tu‖ with T²u = λ²u, λ = e^{M_f(σ)}. Put w = P_σu ≥ 0, v = fP_σu. Then E f·P_{2σ}w·P_{2σ}v = ⟨P_{2σ}u,T²u⟩ = λ²‖P_σu‖², while ‖w‖‖v‖ ≤ ‖f‖_∞‖P_σu‖². So 2M_f(σ) ≤ M_f(0)+M_f(2σ). With an active constraint T²u = λ²u−μ, μ ≥ 0, there is the loss ⟨P_{2σ}u,μ⟩, and the argument stops.

**2.6 "Errors are allowed" (end of Section 5, notes 49.7).** Checked, correct. Let ‖f‖_p = 1, D_i = −M_f(2^ic/k). The assumption gives D_{i+1} ≤ 2D_i+C2^{i(1−ε)}, so D_i ≤ 2^i(D_0+C_ε). With R = |f|^{p/2}sgn f and k' = E RNR ≤ (p²/(4(p−1)))k one has ‖P_σR−R‖_2² ≤ σk' and the same for |R|, so E f(P_σ|R|)^αP_σR ≥ 1−(σk')^{1/2}−(σk')^{α/2} ≥ ½ for σ = c/k, c = c(p) small, i.e. D_0 ≤ log 2. Hence M_f(σ) ≥ −C'kσ along σ = 2^ic/k, and Theorem 3(a) gives d ≤ C'k. (The implication is correct. Its hypothesis, for all i, fails for f = x_1⋯x_m and large m: at σ = (3/2)log m+C the bound of 2.7 is still valid (the correction terms are of the size (τ²m³)^i/i!, τ ≈ ρ) and gives M_f(σ) ≥ −½m log m−C'm, while Theorem 3(a) with r_m ≈ 0.4/m gives M_f(2σ) ≤ −2m log m+C''m; the defect m log m is larger than C(m log m)^{1−ε}.)

### 2.7 MAIN FINDING: Conjecture 5, (MID) and (C1') are false for EVERY p ∈ (2,∞), already for characters

This supersedes "not refuted" in 1.10–1.12 (those searches used n ≤ 5, or p ≤ 60 with symmetric f and starts near u = 1).

**Proposition C.** Let 0 < α < 1, m even, f = x_1x_2⋯x_m on {−1,1}^m (a tail function of level m, ‖f‖_p = 1 for all p). Then liminf_{σ→∞}(M_f(σ)+mσ) ≥ log c_m(α), where
   c_m(α) = m!·|[t^m](cosh t)^α|·2^{−α(m−1)/2},
and c_m(α) → ∞ as m → ∞, for every α ∈ (0,1). If c_m(α) > 1, then M_f is not convex, (MID) 2M_f(σ) ≤ M_f(0)+M_f(2σ) fails for some σ, and (C1') M_f(σ) ≤ M_f(0)−mσ fails for all large σ.
Exact values: p = 4: c_8 = 10.39 (so n = 8 is enough); p = 3: c_6 = 1.43; p = 2.5: c_6 = 1.50; p = 6, 8, 10: c_8 = 4.70, 2.79, 1.91; p = 20, 100: c_10 = 9.08, 1.32.
*Proof.* Let S = x_1+…+x_m and u = 1_{(1,…,1)}+1_{(−1,…,−1)} ≥ 0. With ρ = e^{−σ} = tanh τ the kernel of P_σ gives
   P_σu = 2^{−m}[Π(1+ρx_j)+Π(1−ρx_j)] = 2^{1−m}(1−ρ²)^{m/2}cosh(τS).
Expand (cosh τS)^α in powers of τS. f is orthogonal to all polynomials of degree < m, and E x_1⋯x_mS^m = m!. So E f(P_σu)^α = 2^{α(1−m)}·m!·[t^m](cosh t)^α·ρ^m(1+O_m(ρ²)). Take v = ±1 and divide by ‖u‖_2^α = 2^{α(1−m)/2}: this is the first claim. (cosh t)^α has its nearest singularities at ±iπ/2, of the type (t∓iπ/2)^α with α ∉ ℤ, so |[t^m](cosh t)^α| ~ C_α(2/π)^mm^{−1−α} for even m, and m! wins. Now M_f(0) = 0 and M_f(σ) ≤ −mσ+C(m) for large σ (Theorem 3(a)). Convexity, or (MID) for all σ (iterate: M_f(σ) ≤ 2^{−k}M_f(2^kσ)), would give M_f(σ) ≤ −mσ for all σ. This contradicts c_m > 1. ∎

*Other u.* u = S² (degree 2, no large values) also works: P_σu = m+ρ²(S²−m), constant |binom(α,m/2)|·m!·m^{−m/2}(3−2/m)^{−α/2}, > 1 for p = 4 from m = 12 on. For every *fixed* σ > 0: m ≡ 0 mod 4, u = 1−cos(θS), cos θ+iρ sin θ = re^{iφ}, P_σu = 1−r^mcos(φS); since (1−y)^α = 1−Σ_{k≥1}|binom(α,k)|y^k and E f e^{iaS} = sin^m a ≥ 0 there is no cancellation, and
   −E f(P_σu)^α ≥ |binom(α,k)|2^{1−k}(r^k|sin kφ|)^m for every k ≥ 1.
k = 3, sin²θ = 1/(3+ρ²) gives M_f(σ) ≥ −mσ+m·log(2/√(3+ρ²))+log(α(1−α)(2−α)/24)−(α/2)log 2, and 2/√(3+ρ²) > 1 for all ρ < 1. Large k: choose θ with kφ = π/2, i.e. tan θ = t/ρ, t = tan(π/2k) ≤ 2/k; then r² = (1+t²)/(1+t²/ρ²), −km·log r ≤ ½kmt²(ρ^{−2}−1) ≤ 2m(e^{2σ}−1)/k, and k ≈ √(mσ) gives M_f(σ) ≥ −C_α√(mσ) for 1/m ≤ σ ≤ 1: the true decay is at most a stretched exponential.
*Checks* (`two_atoms.py`: exact Taylor coefficients, and all 2^n points with the best v, no symmetry used; `direct_check_m12.py`, `smallest_dimension.py`, `character_counterexample.py`): ‖P_σ(f(P_σu)^α)‖_2/(ρ^m‖u‖_2^α) for p = 4, n = 8, ρ = 0.05, 0.1, 0.2, 0.3: 10.2, 8.1, 3.9, 1.7. For p = 3 and p = 4 it fails already at n = 6 (factors 1.80 and 1.38 at ρ = 0.05); for p = 8 a search over symmetric u finds a small failure (factor 1.005) at n = 5; for n ≤ 4 I found none, and for n = 2 there is none by 2.4.
This is exactly the simplest function that is not zero-free in 2.4 (1+q^m has zeros in Re q > 0 for m ≥ 3). At α = 1 the inequality (C1') is true (three lines theorem); there convexity fails only through the cone constraint (1.7).

**What this means for Section 3 of the text.** Theorem 3 is a correct implication, but its hypothesis is false for all p > 2, and so is the only consequence of convexity that its proof uses. The table entry "decay E f(P_ρu)^αP_ρv ≤ ρ^d…, n ≤ 6 and symmetric n ≤ 40: log of the maximal quotient = 0" is wrong: the search did not find the maximizers, which are concentrated at two antipodal points. The inequality (SC) itself (derivative at σ = 0, u = |R|) is not refuted.

### 2.8 What would still suffice

(DEC) There is C = C(p) with |E f(P_σu)^αP_σv| ≤ ½‖f‖_p‖u‖_2^α‖v‖_2 for σ = C/d, all n ≥ d ≥ 1, f ∈ T_d, u ≥ 0, v.
**(DEC) is equivalent to the conjecture for p** (constants change). (⇒) Let ‖f‖_p = 1, R = |f|^{p/2}sgn f, k = E RNR. As in 2.6, ½ ≥ E f(P_σ|R|)^αP_σR ≥ 1−(σk)^{1/2}−(σk)^{α/2} at σ = C/d, so k ≥ c_αd/C, and E|f|^{p−2}fNf ≥ (4(p−1)/p²)k. (⇐) Let (C1) hold with rate c_0. Put U = P_σu, V = P_σv, G = U^αV. For x, y correlated by P_t: |G(x)−G(y)| ≤ |U(x)−U(y)|^α|V(x)|+U(y)^α|V(x)−V(y)| and E|U(x)−U(y)|² ≤ 2tE UNU ≤ (t/eσ)‖u‖_2², the same for V. Hölder: ‖G−P_tG‖_{p'} ≤ 2(t/eσ)^{α/2}‖u‖^α‖v‖ for t ≤ eσ. So |E fG| ≤ ‖G−P_tG‖_{p'}+‖P_tf‖_p‖G‖_{p'} ≤ 2(t/eσ)^{α/2}+e^{−c_0dt} (norms 1); take t = η_ασ, then σ = C/d. ∎
So the functional is a natural one, but only with an unspecified decay function of dσ; no exact exponent and no convexity.

## 3. Issues, with the complete text of each fix

| no. | place | issue | weight |
|---|---|---|---|
| I1 | Conjecture 5; title and status lines of the text; last sentence of Theorem 3(b) | false for every p > 2 (2.7), also for f ∈ T_d; false at α = 1 on {−1,1}² (1.7) | **fatal for the conjecture**; Theorem 3 stays a correct implication |
| I2 | table in Section 5, rows "decay", "M_f'' …", "α = 1 exact", "active constraint" | the tests missed all counterexamples; the row "decay" is wrong for n = 6 and for symmetric functions | to be fixed |
| I3 | Lemma 2.1, upper half plane | wrong reason (polynomial growth is not enough) | to be fixed (F3 in 1.2) |
| I4 | remark at the end of Section 4 | "in all examples found (1,f_0) had stopped being the global maximizer before that" is not a general fact (`chain_p4.py`) | to be fixed |
| I5 | Theorem 2 | already on the sheet, item (xii) | credit |
| I6 | (1.3): growth of Φ | needed for convergence | cosmetic |
| I7 | de Bruijn's identity at time 0 | one line missing | cosmetic |
| I8 | "Meaning for N213" after Theorem 1 | a derivative at α = 0 for one fixed R gives no bound for k_p with p > 2; heuristic only, and superseded in flat space by (xii) | wording |

**F1 (I6).** After "Let Φ(U) be smooth on [0,∞), Φ(0) = 0" add: "and let Φ and its derivatives up to the order 4 grow at most polynomially". All integrals, also those of the derivatives in z, then converge locally uniformly in {Re z > 0}.
**F2 (I7).** Add: "Costa's theorem says that N(t) = exp(2h(X+√t·Z)/n) is concave for t > 0; N is continuous at 0, and for ε > 0 the derivative of N at ε is N(ε)I(X+√ε·Z)/n ≤ N(ε)I(X)/n. So N(σ) ≤ N(ε)(1+(σ−ε)I(X)/n), and ε → 0 gives N(σ) ≤ N(0)(1+σI(X)/n)."
**F3 (I3).** See 1.2.
**F4 (I1).** Delete Conjecture 5. Replace the last sentence of Theorem 3(b) by: "For every p > 2 the hypothesis is false in general, even for the characters x_1⋯x_m with m large (Proposition C)." Insert Proposition C with its proof. Keep as a sufficient condition only (DEC) of 2.8.
**F5 (I2).** Replace these rows by: "Numerical searches up to n = 6 that start near u = 1 do not see the failure; the maximizers are concentrated at two antipodal points."
**F6 (I4).** Replace the last sentence of the remark by: "If E f_0e_ie_j = 0 for λ_i+λ_j < l, then Q(σ) > 0 and the local branch is convex for all σ (Lemma 2.3 of the audit). In general it can be non-convex while (1,f_0) is still the global maximizer: 4 states, rates J_13 = J_24 = 15, J_14 = J_23 = 1, J_12 = 3/4, p = 4, σ = 0.095 (numerical)."
**F7 (I8).** Replace "so to first order in p−2 there is no logarithmic loss and the constant is the sharp one" by: "heuristically this corresponds to the constant 1−(p−2)+o(p−2), in agreement with 1/(p−1) in (xii); it is not a proof, because R depends on p".

## 4. Closing remarks

**4.1 Does it answer the question of the sheet?** No. Theorems 1–4 do not prove the conjecture for any p > 2, and the text says so. The route proposed in Section 3 (convexity of M_f, exact decay e^{−dσ} of E f(P_σu)^αP_σv) is closed for every p > 2 by Proposition C. Still open, exactly as on the sheet: the conjecture on the cube for p > 2, with any constant; also (SC), that is E RNR+αE|R|N|R| ≥ dE R² for R = |f|^{p/2}sgn f, f ∈ T_d (it would give the best constant 2/p; it is not refuted here), and the equivalent form (DEC).

**4.2 What is new for the sheet.** (a) The negative result: the "convexity" functional fails for every p > 2 (Proposition C, two lines; also 1.7 for α = 1). It belongs next to item (xi) ("which weights cannot work"). (b) Theorem 1, as a side result without direct consequence for the cube. (c) Theorem 3(b) without convexity: (C1') for u = |f|^{p/2} implies (W) with 2/p; together with 2.4 this gives the inequality E|f|^{p−2}fNf ≥ (2d/p)E|f|^p for all f ∈ T_d whose modulus has the zero-free property, for example |f| = product of functions of disjoint pairs of variables (needs its own audit). (d) (DEC) ⇔ conjecture. Theorem 2 is not new for the sheet (item (xii)); its proof (Lemma 2.1: a function in L^{p'} with spectrum in the unit ball has almost no mass in |x| ≤ (1−δ)(n−1)/p') is a clean statement of its own. I did not compare it with the proof behind (xii). Theorem 4(a) has no application to T_d (a tail function of level ≥ 1 is not ≥ 0).

**4.3 Novelty and credit (short search, 30 December 2026).** Theorem 1: ρ_σ(y,η) = |𝓡(σ,y+iη)|²γ_σ(η) is the Husimi function of R for coherent states of width σ, and 𝐄(σ) is, up to a constant, its Wehrl entropy; complex z is a complex squeezing parameter. So Step 1 says that the Wehrl entropy is superharmonic in the squeezing parameter. I found neither this statement nor the inequality of Theorem 1 in the literature. To be cited as related: E. H. Lieb, Commun. Math. Phys. 62 (1978), 35–41 (Wehrl's conjecture); E. A. Carlen, J. Funct. Anal. 97 (1991), 231–249 (entire functions, logarithmic Sobolev inequality, coherent state transform); R. L. Frank, Sharp inequalities for coherent states and their optimizers, Adv. Nonlinear Stud. (2023); Hirschman 1957 and Beckner 1975 (entropic uncertainty: a lower bound for S(|R|²)+S(|R̂|²), a different inequality); Costa 1985. The growth of S_τ for the free evolution is discussed in the physics literature (Garbaczewski, arXiv:quant-ph/0408192, for Gaussian packets). The limit σ → ∞ of Theorem 1 is a combination of two known sharp inequalities (1.1). Theorem 2: optimality of 1/(p−1) is due to the earlier line (xii) of this project. Theorem 4(a), α = 0, 1 without the cone: classical three lines argument. The class in 2.4 for homogeneous generating polynomials contains the strongly Rayleigh measures of Borcea, Brändén and Liggett.

**4.4 Ideas.** (1) *Why it fails:* (P_σu)^α contains arbitrarily high powers of P_σu−E u; each of them pays the decay e^{−σ} per level, but with a combinatorial factor (m! = E x_1⋯x_mS^m) that is larger than the loss in the Taylor coefficients of t^α and in ‖u‖_2. In tensor powers f^{⊗m} one can even use u = 1+δRe ω^{⊗m}, |ω| ≤ 1: this produces the quantities E f·(P_σω)^k for every k, and as k → ∞ all phases e^{iλ(x)}, with no loss. So no statement of the type "E f(P_σu)^αP_σv decays exactly like e^{−dσ}" can tensorize. (2) *What can be used:* restrict u to the zero-free class of 2.4; there the exact decay holds. The problem is then to approximate G = |R|^αR in L^{p'} by few functions (P_σu_j)^αP_σv_j with zero-free u_j; "few" means a bounded total mass at the scale σ ~ C/k, k = E RNR. Approximating |R|^α alone in L^{2/α} is impossible in general: by duality this is the failure of heat smoothing below L² [HI26]. (3) *Convexity that does hold:* f ≥ 0 (Theorem 4(a)); α = 1 without the cone; the local branch near homogeneous ±1-valued functions (2.3).

**4.5 Not checked.** The "notes" (sections 39–49) quoted in the text, remark (a) after Theorem 2 ("exactly neutral"), the programs of the constructor, [Cort26, Theorem 5] and [HI26] (quoted as on the sheet). The numerical statements in 1.10 for general chains are not proofs. Propositions A and C and the bounds in "Other u" are proved (A also certified in rational arithmetic); the factors for n = 5 and n = 6 are numerical.
