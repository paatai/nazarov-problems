Curated by Paata Ivanisvili

# Blind reconstruction of texts R12 and R13 (no nonzero reflectionless measure in ℝ³ for s up to 1.45 and 1.471)

Started 30 December 2026, 14:43 Pacific time; finished 16:11. Level: 1 (no level 2 request).
Input: blind_inputs/n047_R12.md (md5 42fd636b…), blind_inputs/n047_R13.md (md5 41ef5886…), the data files blind_inputs/n047_R1213_data/ (md5 469b9847…, 7981d8a7…, d0aac04c…), the allowed facts in blind_inputs/n047_R11_blind_statements.md, and my own reports and programs for R10 and R11. Nothing else about this subject was opened.

## 0. Verdicts

| Claim | Verdict | Level | Where |
|---|---|---|---|
| (D1) integral criterion for positivity | PROVED | 1 | §1 |
| (D2) the two data files, s ∈ [1.40,1.4505]: growth, H > 0, G > 0, E(s) ≥ 0.0019 | PROVED (computer-assisted, rigorous interval arithmetic, limits included) | 1 | §3 |
| (D3) theorem for 1 < s < 1.45+ε₀, ε₀ = 0.0005 | PROVED, given Theorem R and the case s ≤ 7/5 (allowed facts) | 1 | §4 |
| (F1) criterion with one mode | PROVED | 1 | §2 |
| (F2) the data file, s ∈ [1.45,1.471]: growth, H > 0, G > 0, E(s) ≥ 0.0020 | PROVED (computer-assisted, rigorous interval arithmetic, limits included) | 1 | §3 |
| (F3) theorem for 1 < s < 1.471+ε₀, ε₀ = 0.0005 | PROVED, given Theorem R and the case s ≤ 1.45 (allowed facts) | 1 | §4 |

## 1. (D1): the integral criterion

**Notation.** A₀ = s′−3 ∈ (−1,0) (exponent of the weight t^{A₀}), div_aX = t^{−A₀}div(t^{A₀}X) in {t > 0} ⊂ ℝ⁴, N = s′+1, κ = s′−s, c = u(e₁), U(p) = (s′−1)^{−1}∫(|y−z|²+t²)^{(1−s′)/2}dm(z) (so U = u on t = 0 and div_a∇U = 0 for t > 0), γ = ∫_{ℝ³}(1+|ζ|²)^{−(s′+1)/2}dζ, W = U−cχ. From §1 of my R10 report I use: −t^{A₀}U_t → γm(y) for t → 0, uniformly and boundedly; U, ∇_yU are bounded and continuous up to t = 0; U is smooth up to t = 0 near x and near 0; U = O(|p|^{1−s′}), ∇U = O(|p|^{−s′}) at infinity; and the identity (1.4) there, with F_c = 0:

(1.1) div Z = t^{A₀}𝔉, Z = t^{A₀}{(−r^{−s}U_r+h₁U−h₀c)∇U+½r^{−s−1}|∇U|²P−½(s+1)n₀r^{−s−3}(U−c)²P+W²F_a+2cWF_b},

where, with the notation of the statement, 𝔉 = A∇W·∇W+2Wa·∇W+αW²+2cb·∇W+2βcW+gc². [This is the quadratic form of (B2) without F_c: expand ν r^{−ν}(W_r−n₀W/r+ck)²+H|∇W+c∇χ|²+(W+cχ)∇H·(∇W+c∇χ)−c∇q·(∇W+c∇χ)+2WF_a·∇W+(div_aF_a)W²+2cF_b·∇W+2(div_aF_b)cW and collect.]

**1.1. Boundary terms.** Let D_ε = {t > 0, r > ε, ε < |p| < 1/ε}. *Claim:* ∫_{D_ε}t^{A₀}𝔉 dp → γQ[m] for ε → 0. The part t = 0 of ∂D_ε contributes γQ[m], as in R10 (the other terms of Z have a normal component O(t^{A₀+1}) or O(t^{1−A₀})). A half-sphere of radius ϱ has the weighted area Cϱ^{s′}.
r = ε: U−c, W, 1−χ, 1−|p|^e are O(r); h₁U−h₀c = n₀r^{−ν}(U−|p|^ec)+H(U−c)+c(H−H₀) = O(r^{−s}); W²F_a = O(r^{−s+δ}), WF_b = O(r^{−s−κ/2+δ}); the other terms are O(r^{−s}). The flux is O(ε^{κ}+ε^{κ+δ}+ε^{κ/2+δ}) → 0.
|p| = ε: O(ε^{s′−j₀}+ε^{s′−j_d}+ε^{s′−1−j₀}+ε^{s′−1−j_d}+ε^{s′}) → 0.
|p| = R = 1/ε: h₁ = O(R^{−ν}+R^{−m}), h₀ = O(R^{e−ν}+R^{e−ν+j₀}), W = O(R^{−1}); the fluxes are O(R^{1−s′−m}+R^{1−s′−ν}+R^{e+j₀−s−1}+R^{e−s−1}+R^{−s−s′}+R^{κ−2}+R^{s′−3−m}+R^{(s′−3−m)/2−δ}) → 0 (e+j₀ < s+1, κ < 2, s′ < 3). ∎

**1.2. Completion of squares.** H > 0, so A is positive definite, and with G > 0

(1.2) 𝔉 = A(∇W+A^{−1}(Wa+cb))·(∇W+A^{−1}(Wa+cb))+G(W+cG^{−1}(β−A^{−1}a·b))²+λc² ≥ λc², λ = lam.

**1.3. End of the proof.** For functions f of (a₁,b₁): ∫_{t>0}t^{A₀}f dp = C₀∬f b₁^{s′−1}da₁db₁, C₀ = 2π/(s′−2) (polar coordinates (y₂,y₃,t) = b₁θ, ∫_{θ_t>0}θ_t^{A₀}dσ = 2π/(A₀+1)). By (1.2), ∫_{D_ε}t^{A₀}𝔉 ≥ c²∫_{D_ε}t^{A₀}λ; λ is integrable, so ε → 0 gives

γQ[m] ≥ C₀E·u(e₁)², that is, **γ₀ = C₀E/γ > 0.** ∎ **Verdict (D1): PROVED.**

## 2. (F1): the criterion with one mode

**2.1. The mode.** Let (y₂,y₃,t) = b₁θ, θ ∈ Σ = {θ ∈ S²: θ_t > 0}, ⟨f⟩ = the mean over Σ with the probability measure C₀^{−1}θ_t^{A₀}dσ. Put

Y(θ) = (s′/2)θ_t²−j₁, j₁ = (s′−2)/2.

Then ⟨Y⟩ = 0, ⟨Y²⟩ = n₁ = (s′−2)/(s′+2), and ⟨∇_θY·∇_θf⟩ = 2s′⟨Yf⟩ for f ∈ C¹(Σ̄)-type functions (f and ∇_θf bounded is enough; also |f_{θ_t}| = O(θ_t^{−A₀})). *Proof.* With τ = θ_t²: the density of θ_t is proportional to θ_t^{A₀}dθ_t on (0,1) (Archimedes), so ⟨θ_t²⟩ = (A₀+1)/(A₀+3) = (s′−2)/s′, ⟨θ_t⁴⟩ = (s′−2)/(s′+2); hence ⟨Y⟩ = 0 and ⟨Y²⟩ = (s′²/4)[(s′−2)/(s′+2)−(s′−2)²/s′²] = (s′−2)/(s′+2). The function b₁²Y = (s′/2)t²−j₁b₁² satisfies div_a∇(b₁²Y) = s′(1+A₀)−j₁(4+2(1+A₀)) = s′(s′−2)−(s′−2)s′ = 0 and is homogeneous of degree 2 in (y₂,y₃,t); so −θ_t^{−A₀}div_θ(θ_t^{A₀}∇_θY) = 2(2+s′−2)Y = 2s′Y, and the boundary term at θ_t = 0 vanishes, because θ_t^{A₀}∂_{θ_t}Y = O(θ_t^{A₀+1}). ∎

**2.2. A null term.** Let Ĝ = (s′/2)t²ĝ (ĝ = ghat) = G_m(j₁+Y). As div_a∇U = 0, div(t^{A₀}Ĝ∇U) = t^{A₀}∇Ĝ·∇U. The flux through t = 0 vanishes, because t^{A₀}Ĝ∇U = O(t²) there; the fluxes through r = ε, |p| = ε, |p| = R are O(ε^{s′+0.8−s}), O(ε^{s′−0.4}), O(R^{1−(N+m)/2−0.05}) → 0. With 1.1: γQ[m] = lim_{ε→0}∫_{D_ε}t^{A₀}(𝔉+c∇Ĝ·∇U)dp.

**2.3. Decomposition.** W₀ = ⟨W⟩, W₂ = ⟨WY⟩/n₁ (functions of (a₁,b₁)), W = W₀+W₂Y+R; so ⟨R⟩ = ⟨RY⟩ = 0. Let ∇′ = (∂_{a₁},∂_{b₁}). All vectors of coefficients (a, b, F, ∇G_m, ∇χ) lie in the plane of e₁ and the unit vector e_b in the direction of b₁, and A = H on the directions tangential to the spheres b₁Σ. ∇′ commutes with ⟨·⟩ (note |∇′W| is bounded: θ_tU_t = O(b₁^{−1}t^{1−A₀})). By 2.1 all mixed terms vanish, and with 𝔉₀(V) = A∇′V·∇′V+2Va·∇′V+αV²

⟨𝔉+c∇Ĝ·∇U⟩ = {𝔉₀(W₀)+2cb·∇′W₀+2βcW₀+gc²+cj₁∇′G_m·∇′W₀+c²j₁∇′G_m·∇′χ}
 +n₁{𝔉₀(W₂)+2s′Hb₁^{−2}W₂²+c∇′G_m·∇′W₂+2s′ĝcW₂}+{⟨𝔉₀(R)⟩+Hb₁^{−2}⟨|∇_θR|²⟩}.

[∇Ĝ = (j₁+Y)∇′G_m+b₁^{−1}G_m∇_θY, ∇U = ∇W+c∇χ, G_m/b₁² = ĝ.] The last brace is ≥ ⟨GR²⟩ ≥ 0. The first one is ≥ c²[ĝ_c−A^{−1}b̂·b̂−t₀²/G] by (1.2), with b̂ = b+½j₁∇G_m, ĝ_c = g_c+j₁∇G_m·∇χ (these are b^, g^ of the statement).

**2.4. The field F.** Let F̃ = F−½∇G_m. For fields in the plane, div_aX = ∂_{a₁}X_a+b₁^{1−s′}∂_{b₁}(b₁^{s′−1}X_b). So ∬_{D′_ε}2c div_a(W₂F̃)b₁^{s′−1}da₁db₁ is a boundary integral. It tends to 0: at b₁ = 0 because of the factor b₁^{s′−1}; at r = ε: W₂ = O(ε), F̃ = O(r^{−s−1}), O(ε^{κ}); at |p| = ε: O(ε^{s′−1.6}); at |p| = R: cχ does not depend on θ, so W₂ = ⟨UY⟩/n₁ = O(R^{1−s′}), O(R^{1−(N+m)/2−0.05}). Adding this null term to the second brace gives

𝔉₀(W₂)+2s′Hb₁^{−2}W₂²+2cF·∇′W₂+2cβ₁W₂ ≥ −c²[A^{−1}F·F+t₁²/G₁],

since ½·2s′ĝ+div_aF̃ = div_aF−½(Lap G_m−2s′ĝ) = β₁, and G₁ = α+2s′Hb₁^{−2}−A^{−1}a·a.

**2.5. End.** So ∫_{D_ε}t^{A₀}(𝔉+c∇Ĝ·∇U)dp+o(1) ≥ C₀c²∬_{D′_ε}lam^ b₁^{s′−1}da₁db₁, and ε → 0 gives γQ[m] ≥ C₀E u(e₁)², **γ₀ = C₀E/γ > 0.** ∎ **Verdict (F1): PROVED.**

*Remark.* n₁t₁²/G₁ ≤ n₁t₁²/G, so the criterion also holds with the smaller number E⁻ in which G₁ is replaced by G.

## 3. (D2), (F2): the data

**3.1. Growth conditions** (`growth12.py`, exact fractions; all orders and bounds are linear in s, so the end points suffice). With i₀ = s+0.2: at x, H = O(r^{−i₀}), H−H₀ = O(r^{−s+0.8}) (both contain the common factor (G₀/(r|p|))^{s−s_m}, and |p|^j−|p|^{j′} = O(r)), F_a = O(r^{−s−1.6}); all conditions of (D1) hold with δ = 0.1, the given m, j₀, j_d, and e+j₀ < s+1. For the third file also G_m = O(r^{0.8−s}), F = O(r^{−s−1}) at x; ĝb₁² = O(|p|^{−0.311}), F = O(|p|^{−1.511}) or better at 0; G_m = O(|p|^{−1.658}) (needed −1.558), F = O(|p|^{−2.658}) (needed −2.558) at infinity. These statements were checked for s ∈ [1.40,1.43], [1.4295,1.4505] and [1.45,1.471525]. **The growth conditions hold.**

**3.2. Exact expansion** (`gen12.py`, rational arithmetic). In the variables (W_r−n₀W/r, W_τ, W, c) the quadratic form has the entries M_ik (i,k = 0,…,3; M₀₁ = 0) of §2.1 of my R10 report without F_c, with b replaced by b̂ and g by g^ for the third file; then
G = M₂₂−M₀₂²/M₀₀−M₁₂²/M₁₁, λ = M₃₃−M₀₃²/M₀₀−M₁₃²/M₁₁−(M₂₃−M₀₂M₀₃/M₀₀−M₁₂M₁₃/M₁₁)²/G,
and for the mode N₀ = F_r, N₁ = F_τ, N₂ = β₁+n₀F_r/r enter in the same way with G₁ in place of G. (β₁ is computed with b₁²Lap ĝ+4b₁∂_{b₁}ĝ = Lap G_m−2s′ĝ.) Every entry is multiplied by S^{w_i+w_k} (S = r, |p|, 1/|p| in the charts at x, 0, ∞) and expanded into monomials with exact coefficients, polynomial in z = (s−s_m)/h_m (degree ≤ 3); D = (|p|^e−1)/r is kept as one function. The weight of c is S^{N/2}, so that λ̂ = S^{N}λ is the integrand in the variables (log S, angle), up to the factor sin^{s′−1}(angle). Result (exact): all exponents of S are ≥ 0, and those of the entries with the index c are ≥ ε > 0, with ε = 0.1 at x; 0.33, 0.31, 0.35 at 0; and at infinity 0.1 for the first two files, **0.037 for the third one**. Hence |λ̂| ≤ CS^{2ε−0.016}, resp. CS^{2ε} at infinity, once Ĥ, Ĝ are bounded below; so **λ, λ^ are integrable** with the weight b₁^{s′−1}.

**3.3. Cells.** The half-plane is divided exactly into nine cells, the images of rectangles under analytic maps: Dx = {r < ½}, D0 = {|p| < ½}, D∞ = {|p| > 2} (polar coordinates with log r, log|p|); {a₁ < 0, ½ < |p| < 2} (two cells); {a₁ > 1, r > ½, |p| < 2}: r = ½(2L(θ))^λ, L = −cos θ+(cos²θ+3)^{1/2}; {0 < a₁ < 1, b₁ > 1, |p| < 2}: b₁ = (4−a₁²)^{λ/2}; {0 < a₁ < ½, |p| > ½, b₁ < 1}: a₁ = ½cos ψ, b₁ = ½(1−λ)sin ψ+λ; and its mirror image.

**3.4. The program** `cert12.cpp` (interval arithmetic of my R10 program, `ival.h`). On a box in (u,v) and an interval of z every entry is enclosed by a Taylor model: a polynomial of total degree 7 (3 in z) in three variables plus a remainder (Lagrange form, the top coefficients enclosed over the box). H, H+νr^{−ν}, G, sin²·G+2s′H·(…) are inverted by Taylor models; this proves at the same time that they are > 0 on the closed box. So one gets a Taylor model of the integrand (including the Jacobian and b₁^{s′−1}; near b₁ = 0 the factor (angle)^{s′−1} is integrated exactly), which is integrated exactly over (u,v). A box is halved until its remainder contributes at most 10^{−7}. *Limits:* S ∈ [0,e^{−100}] at x and 0, S ∈ [0,e^{−150}] at infinity are treated by one model of S^{−2ε}λ̂ (powers of S with positive exponents replaced by intervals, after summation of the terms with equal exponents) and ∫₀S^{2ε−1}dS. In 1176 of the 66441 models of the third file n₁t₁²/G₁ was replaced by the larger n₁t₁²/G, which only lowers E.

| file | s | models | failed | max. remainder | **E(s) ≥** |
|---|---|---|---|---|---|
| E_1400_1430 | [1.40,1.43] | 52053 | **0** | 2.3·10^{−4} | **0.0069** |
| E_1430_1450 | [1.4295,1.4505] | 51875 | **0** | 2.3·10^{−4} | **0.0019** |
| K_1450_1471 | [1.45,1.471525] | 66441 | **0** | 2.3·10^{−4} | **0.0020** |

(26–43 s on 8 cores each. For the third file z runs through [−1,1.05], a little beyond J.) With degrees 9 and 4 and the tolerance 2·10^{−8} (remainder 2.5·10^{−5}, again no failed box): E(s) ≥ 0.0071, 0.0021, 0.0022. Since no box and no limit strip failed, **H > 0 and G > 0 for all (a₁,b₁) ≠ (0,0), (1,0), b₁ ≥ 0, and all these s, and E(s) > 0.**

Values (remainder 2.5·10^{−5}): E = 0.00869, 0.00793, 0.00715 at 1.40, 1.415, 1.43 and 0.00331, 0.00274, 0.00218 at 1.4295, 1.44, 1.4505, as in the statement; E = **0.00393, 0.00314, 0.00232** at 1.45, 1.4605, 1.471. The statement says "about 0.0040, 0.0034, 0.0025"; these numbers are slightly too large. A probable reason is the slow decay |p|^{−0.074} of the integrand at infinity: the part log|p| > 60 contributes −0.0006. The sign is not affected.

**3.5. Tests.** (a) λ, λ^, G, H computed directly from the definitions in the statements (points of ℝ⁴, numerical differentiation with 70 digits) against the exact expansion, 18 resp. 12 random points at scales 10^{−6}…10^{13}: relative difference ≤ 3·10^{−46} (`check_def12.py`). (b) Taylor models against exact values of the integrand (230 digits, Jacobian by differentiation of the cell maps) at random points of random boxes, all nine cells and the limit strips, s up to 1.4715: 820 tests in 81 boxes per file (272, 264, 284), **no violation** (`test_box12.py`). (c) An independent floating point integration (`num12.py`) agrees with the midpoints cell by cell up to 10^{−6}; for the third file the part log|p| > 60 (−0.0006), where double precision fails, must be added. (c′) For signed combinations m of up to 120 spheres around e₁ the best constant in Q[m] ≥ const·u(e₁)² was computed in floating point for all three files and three values of s: 0.037–0.043, larger than γ₀ = C₀E/γ = 0.0013–0.0050, as it must be (`endtoend.py`). (d) Three altered data files (one coefficient of F_b or F by 5 %, one of H by 0.2 %) are rejected. (e) The rounding mode and the elementary functions of `ival.h` were tested for R10 (4000 random cases).

*What is rigorous:* everything in 3.1–3.4, provided that compiler and processor respect the rounding mode. The values "as in the statement" and (c) are only comparisons. **Verdicts (D2), (F2): PROVED (computer-assisted, rigorous interval arithmetic).**

## 4. (D3), (F3): the theorems

**4.1. Positivity.** By (D1), (F1) and §3 there is γ₀(s) > 0 with Q_s[m] ≥ γ₀(s)u(e₁)² for all m = |y|^{−e}ρ(y)dy, for every s ∈ I₁ = [1.40,1.43], I₂ = [1.4295,1.4505], I₃ = [1.45,1.471525] (with s′, e of the respective file).

**4.2. The kernel** (as in my R10 and R11 reports). For x, y ≠ 0, x ≠ y let α(x,y) = |x|^{−s−1}|y|^{−e}h₁(|x−y|/|x|,|y|/|x|) (h₁ as a function of (|y−e₁|,|y|)) and

G₂ = Y(y,z)·[K(y−x)−K(z−x)], Y = ½|y|^{−e}|z|^{−e}(y−z)|y−z|^{−s′−1}; G₅ = Φ(x,y;z) = |z|^{−e}[α(x,y)φ(y−z)−α(y,x)φ(x−z)]; b = Sym_{y,z}(G₂+G₅).

Φ(x,y;z) = −Φ(y,x;z), and b is continuous for distinct points. α(e₁,y) = |y|^{−e}h₁(y), α(y,e₁) = |y|^{−s−1}h₁(y/|y|²) = |y|^{−e}h₀(y), ∇u(y) = −∫(y−z)|y−z|^{−s′−1}dm(z); so by the antisymmetry of Y (all integrals converge absolutely, s′ < 3) ∬b(e₁;y,z)ρ(y)ρ(z)dydz = Q_s[m], dm = |y|^{−e}ρdy. b is homogeneous of degree −A, A = 2e+s+s′, and invariant under rotations. For x = ROe₁, ρ_R(y) = ρ(ROy) the double integral is R^{6−A}Q_s[|y|^{−e}ρ_Rdy] ≥ γ₀R^{s′−s−2}(∫φ(x−y)|y|^{−e}ρ(y)dy)². So with the **continuous** function

h(x,y) = γ₀^{1/2}|x|^{(s′−s−2)/2}φ(x−y)|y|^{−e} > 0 (x, y ≠ 0, x ≠ y)

we have ∬[b(x;y,z)−h(x,y)h(x,z)]ρ(y)ρ(z)dydz ≥ 0 for all x ≠ 0, ρ ∈ C_c(ℝ³∖{0,x}).

**4.3. Parameters of Theorem R.** D = A/3, σ = (s+s′)/2, b₀ = A−2σ = 2e, η_R = 1−(s′−s)/2, e₀ = s′−1, τ = e+j_d = s+1−m (j_d ≥ j₀), θ = s′+e−1. Then σ−η_R = s′−1, σ+η_R = s+1. Conditions (exact check in `growth12.py`):

| | s ∈ I₁ | s ∈ I₂ | s ∈ I₃ |
|---|---|---|---|
| s′, e | 2.56, 0.17 | 2.545, 0.18 | 2.523, 0.2155 |
| s < D ⇔ 2s < 2e+s′ | s < 1.45 | s < 1.4525 | s < 1.477 |
| D < (2+2s)/3 ⇔ 2e+s′ < 2+s | s > 0.90 | s > 0.905 | s > 0.954 |
| σ < 2 ⇔ s′ < 4−s | s < 1.44 | s < 1.455 | s < 1.477 |
| e₀ ∈ [s,σ) | 1.56 | 1.545 | 1.523 |
| τ ∈ [0,A−2s) | s−0.52 < 2.90−s | s−0.521 < 2.905−s | s−0.493 < 2.954−s |
| θ > s | 1.73 | 1.725 | 1.7385 |
| θ ≤ min(s+1, s+1−j₀, s+s′−j_d, s′+e) | s+1−j₀ = 1.86 | 1.87 | 1.7605 |

**4.4. |G₂|, |G₅| ≤ C·MM.** From the growth conditions, for |x| = 1: α(x,y) = O(|y|^{−e−j₀}), α(y,x) = O(|y|^{−e−j_d}) for |y| ≤ ½, and for 1/16 ≤ |x|,|y| ≤ 16: |α(x,y)| ≤ C|x−y|^{−s−1}, |α(x,y)−α(y,x)| ≤ C|x−y|^{−s}, because h₁−h₀ = n₀(1−|y|^e)|y−e₁|^{−s−1}+H−H₀ = O(|y−e₁|^{−s}) near e₁. We use |Y| ≤ C|y|^{−e}|z|^{−e}|y−z|^{−s′}, |K(y−x)−K(z−x)| ≤ C min(|y−z|min(|y−x|,|z−x|)^{−s−1}, |y−x|^{−s}+|z−x|^{−s}) and

(∗) Φ = |z|^{−e}{α(x,y)[φ(y−z)−φ(x−z)]+[α(x,y)−α(y,x)]φ(x−z)}.

By homogeneity let R = |x₃| = 1.

*Regime 1* (|x₂| ≥ 1/8, |x₁| ≥ 1/16; MM = r₁^{1−s′}r₂^{−s−1}, r₂ ≤ r₃ ≤ 2r₂). r₁ = |y−z|: |G₂| ≤ Cr₁^{1−s′}r₂^{−s−1}, |Φ| ≤ Cr₂^{−s−1}(r₁^{1−s′}+r₂^{1−s′}). r₁ = |x−z|: |G₂| ≤ Cr₂^{−s′}r₁^{−s}, |Φ| ≤ Cr₂^{−s−1}(r₂^{1−s′}+r₁^{1−s′}). r₁ = |x−y|: |G₂| ≤ Cr₂^{−s′}r₁^{−s}, and by (∗) |Φ| ≤ C(r₁^{−s−1}·r₁r₂^{−s′}+r₁^{−s}r₂^{1−s′}) ≤ Cr₁^{−s}r₂^{−s′}. As r₁^{−s}r₂^{−s′} = MM·(r₁/r₂)^{s′−1−s} and s ≤ s′−1, all are ≤ C·MM.

*Regime 2* (|x₂| ≥ 1/8, ϱ = |x₁| < 1/16; MM = ϱ^{−τ}ℓ^{1−s′}, ℓ = |x₂−x₃| ≤ 2). x₁ = z: |G₂|, |Φ| ≤ Cϱ^{−e}ℓ^{−s} (Φ by (∗)). x₁ = y: |G₂| ≤ Cϱ^{−e}(1+ℓ^{−s}), |Φ| ≤ C(ϱ^{−e−j₀}+ϱ^{−e−j_d}ℓ^{1−s′}). x₁ = x: |G₂| ≤ Cℓ^{1−s′}; Φ by antisymmetry as for x₁ = y. Since s ≤ s′−1 and e, e+j₀, e+j_d ≤ τ: ≤ C·MM.

*Regime 3* (ϱ = |x₂| < 1/8; MM = ϱ^{θ−A}q). For the two small points v, w and 0 ≤ a, a′ ≤ τ, 0 ≤ a″ ≤ e₀: |v|^{−a}|w|^{−a′}|v−w|^{−a″} ≤ Cϱ^{−a−a′−a″}q (if |x₁| < ϱ/8, then |v−w| ≥ 7ϱ/8; and q ≥ c > 0 always). x₃ = x: |G₂| ≤ C|y|^{−e}|z|^{−e}|y−z|^{1−s′} ≤ Cϱ^{−2e+1−s′}q, |Φ| ≤ C|z|^{−e}(|y|^{−e−j₀}|y−z|^{1−s′}+|y|^{−e−j_d}) ≤ C(ϱ^{−2e−j₀+1−s′}+ϱ^{−2e−j_d})q. x₃ = y: |G₂| ≤ C|z|^{−e}|z−x|^{−s} ≤ Cϱ^{−e−s}q, Φ by antisymmetry. x₃ = z: |G₂| ≤ C|y|^{−e}|y−x|^{−s} ≤ Cϱ^{−e−s}q; α is homogeneous of degree −e−s−1 and |φ(y−z)−φ(x−z)| ≤ C|x−y|, so by (∗) |Φ| ≤ Cϱ^{−e−s−1}(ϱ/|x−y|)^s if |x₁| ≥ ϱ/8, and |Φ| ≤ Cϱ^{−e−s−1}(ϱ/|x₁|)^{e+j_d} if |x₁| < ϱ/8, in both cases ≤ Cϱ^{−e−s−1}q. As ϱ < 1, all this is ≤ C·MM if θ−A ≤ −2e+1−s′, −2e−j₀+1−s′, −2e−j_d, −e−s, −e−s−1, that is, θ ≤ min(s+1, s+1−j₀, s+s′−j_d, s′+e, s′+e−1), and this holds by 4.3.

**4.5. Conclusions.** For s ∈ I₁ ∪ I₂ ∪ I₃ all hypotheses of Theorem R hold; so 0 is the only reflectionless μ ≥ 0 with μ(B(x,r)) ≤ r^s.
*(D3).* Known: 1 < s ≤ 7/5. I₁ ∪ I₂ = [1.40,1.4505]. So the claim holds for 1 < s < 1.45+ε₀ with the explicit **ε₀ = 0.0005**. **Verdict (D3): PROVED, given Theorem R and the case s ≤ 7/5.** ∎
*(F3).* Known: 1 < s ≤ 1.45. I₃ = [1.45,1.471525]. So the claim holds for 1 < s < 1.471+ε₀ with the explicit **ε₀ = 0.0005**. **Verdict (F3): PROVED, given Theorem R and the case s ≤ 1.45** (which is (D3)). ∎

No compactness argument in s is needed, because the computations cover closed intervals that go beyond 1.45 and 1.471.

## 5. Remarks for the authors

1. *Values for the third file.* E(1.45), E(1.4605), E(1.471) = 0.00393, 0.00314, 0.00232 instead of "about 0.0040, 0.0034, 0.0025" (3.4). A numerical integration that stops at log|p| ≈ 60 gives values that are too large, and double precision is no longer sufficient for the scaled integrand at log|p| ≈ 100. The limit at infinity has to be treated analytically.
2. *Sensitivity.* A change of one coefficient of F_b by 5 % changes E from 0.003 to −1200; one coefficient of F: to −2.5. The data must be used with all digits.
3. The term 2s′H/b₁² in G₁ is essential: with G in place of G₁ the third file gives E ≈ −0.26.
4. ε₀ is explicit (0.0005 in both theorems); a continuity argument in s is not needed.
5. Not checked here: Theorem R and the case s ≤ 4/3 (allowed facts).

*Reproduction* (folder code_n047_R1213_blind): `python3 gen12.py certK_1450_1471.txt tK.txt; g++ -O2 -march=native -frounding-math -ffp-contract=off -fopenmp -o cert12 cert12.cpp; ./cert12 tK.txt -1 1.05 5 1e-7` (for the other two files `-1 1 4 1e-7`). Logs with the list of all boxes: run_deg7_*.log; second runs (compile with -DDEG=9 -DLZ=4, arguments `-1 1 3 2e-8`, resp. `-1 1.05 4 2e-8`): run_deg9_*.summary.log.
