Curated by Paata Ivanisvili

**Corrected copy (integrator, 30 December 2026).** The text that was audited is `audited/constructor_B.md` (md5 96a7c3026afe1f2a9f57a7cb5ef862da). The corrections of the hostile audit are carried out and marked [FIX B-...]. **Checked by both readers: Theorems 14, 15, 16 (in the reports: Claims 16, 17, 18). Checked by the hostile auditor only: Theorems 10 to 13. Not audited: Parts I to IV, except Proposition 4 and Theorem 5(a), which he read; so these parts are not claimed.** "Constructor A" is the author of `../E_two_intervals/`; `code_B/` is `code/` in this folder. See `../AUDIT.md`.

# N131, statement (D) "delays do not improve the concentration": it is false (Constructor B)

Started 6:44 PM PT, Tuesday 29 December 2026. Status: PARTS I–X complete (theorems proved as marked; not yet audited by anybody else); κ* = π for general sets remains open.
Main results (Σ ARBITRARY of finite measure, S a union of boundedly many intervals; S and Σ can be exchanged): **Theorem 16** (Part X: every component of S has length ≥ |S|/4, ARBITRARY gaps: exponent π; it contains three and four equal intervals and, for two intervals, **Theorem 13** of Part VIII: the shorter at least 1/3 of the longer, every distance); **Theorem 14** (Part IX: any number q of intervals of lengths ≤ b with gaps ≥ h: exponent κ(b,h) = 2(b+h)log cot(πh/(4(b+h))) for |Σ|, SHARP for given b, h [FIX B-2: κ(b,h) is the smallest number for which the bound holds for all q; for a fixed q the best exponent can be smaller]; so exponent π for |S||Σ| if e.g. S consists of q intervals of equal length b with gaps ≥ t_qb, t_2 = .0731, t_3 = .0123, t_4 = .0025); **Theorem 15** (Part IX: finite combs — equal lengths, equal gaps — for EVERY gap: exponent π); **Theorem 11** (Part VI: every gap at least as long as the longest interval: exponent π); **Theorem 10** (Parts V, VIII: two intervals of any lengths with gap ≥ |S|/4: exponent π; ≤ 1.1204π = 3.52 for all gaps and lengths); **Theorem 12** (Part VII: q intervals, each ≥ s_0|S|, gaps ≤ h_0(q,s_0)|S|: exponent π). Further: Theorem 1 ((D) and its weak form are false); Theorem 5 (the determinant form of the conjecture, exact, if one set is an interval). 

## 0. Setting
f^(y) = ∫ f(x)e^{−2πixy}dx, ℂ_− = {Im y < 0}, H²(ℂ_−) = {f^ : f ∈ L²(0,∞)}. "Inner" means inner in ℂ_−. J = J_1∪…∪J_M (adjacent
intervals), I an interval, λ_0(|J||I|) = ‖P_JP_I‖².
(D) for all inner matrix functions 𝒪_i and f_i ∈ L²(J_i;ℂ^N): ∫_I|Σ_i𝒪_1⋯𝒪_{i−1}f_i^|² ≤ λ_0Σ‖f_i‖².
(D_η) the same with 1−λ_0 replaced by exp(−(π+η)|J||I|), |J||I| large.

## PART I. (D) and (D_η) are false for M = 2, N = 1

**Theorem 1.** Let 0 < s < 1. There are C, b_0 depending only on s such that for b ≥ b_0, a = sb, J_1 = (−a,0), J_2 = (0,b), I = (−1,1) there
are a finite Blaschke product 𝒪 for ℂ_− and f_i ∈ L²(J_i), ‖f_1‖²+‖f_2‖² = 1, with
   ∫_I|f_1^+𝒪f_2^|²dy ≥ 1 − C b³ exp(−2π(b+√(ab))).
Here |J||I| = 2(a+b), so the exponent of (D) is at least π(1+√s)/(1+s) > π; for s = (√2−1)² it is π(1+√2)/2 = 3.79….
[For comparison 1−λ_0 = exp(−2π(a+b)+O(log b)) by Fuchs; a < √(ab).]

**Step 0 (contractions are enough).** For 𝒪 ∈ H^∞(ℂ_−), |𝒪| ≤ 1, put Q_𝒪 = ∫_I(|f_1^|²+|f_2^|²+2Re 𝒪f_2^·conj f_1^). If 𝒪 is inner,
Q_𝒪 = ∫_I|f_1^+𝒪f_2^|². By Carathéodory's theorem there are finite Blaschke products 𝒪_n → 𝒪 locally uniformly in ℂ_−; their boundary
functions converge weak-* in L^∞(ℝ), and f_2^·conj f_1^·1_I ∈ L¹. So Q_{𝒪_n} → Q_𝒪, and it is enough to find a contraction 𝒪.

**Step 1 (the solution without delay).** Let c = (a+b)/2 and f(x) = I_0(2π√((x+a)(b−x))) on (−a,b) (modified Bessel function). The classical
formula ∫_{−1}^1 I_0(β√(1−u²))e^{−iωu}du = 2 sinh√(β²−ω²)/√(β²−ω²) gives
   F_0(y) := f^(y) = e^{−πi(b−a)y} S(y),  S(y) = sin(2πc√(y²−1))/(π√(y²−1)).
Hence |F_0(y)| ≤ Cb/(1+|y|) for |y| ≥ 1, and |F_0(y)| ≤ 2c e^{2πc√(1−y²)} for |y| < 1.
Let f_1 = f1_{(−a,0)}, g_2 = f1_{(0,b)}, c_0 := f(0) = I_0(2π√(ab)) ≥ c(ab)^{−1/4}e^{2π√(ab)}.

**Step 2 (lower bound for f_1^).** Let f_1^♯(y) = conj f_1^(ȳ) = ∫_0^a g(t)e^{−2πity}dt, g(t) = f(−t) = I_0(2πR), R = √((a−t)(b+t)).
Claim: |f_1^♯(y)| ≥ c_1c_0/(1+|y|) for Im y ≤ 0, c_1 = c_1(s) > 0.
Proof. R' = −(b−a+2t)/(2R) < 0, and I_1(z)/I_0(z) ≥ z/(2+z) (r = I_1/I_0 solves r' = 1−r²−r/z, and w = z/(2+z) satisfies
w' = 2/(2+z)² ≤ (2+3z)/(2+z)² = 1−w²−w/z, w ~ r ~ z/2 at 0). So −g'/g = 2π|R'|I_1/I_0 ≥ 2π²(b−a+2t)/(2+2πR) ≥ π²(b−a)/(1+π√(ab)) ≥ κ(s) > 0.
Thus h(t) = e^{κt}g(t) decreases on [0,a) and h = ∫1_{[0,r)}dν(r) with ν ≥ 0 on (0,a]. With ζ = κ+2πiy, Re ζ ≥ κ,
   Re(ζf_1^♯(y)) = Re∫(1−e^{−ζr})dν(r) ≥ ∫(1−e^{−κr})dν(r) = κ∫_0^a g.
For t ≤ a/2: R² ≥ ab/2 and −g'/g ≤ 2π|R'| ≤ π√(2/s) =: κ', so ∫_0^a g ≥ c_0(1−e^{−κ'a/2})/κ' ≥ c_0/(2κ') for b ≥ b_0. ∎

**Step 3 (the new pair).** Let W(y) = √(y²−1), analytic off I, W ~ y at ∞; Im W ≤ Im y in ℂ_− (Im y−Im W is harmonic and bounded in ℂ_−, and
≥ 0 on ℝ). Let b_1 = b−½, K(y) = (sin(πy/2)/(πy/2))², and
   E_1 = c_0e^{−2πib_1W}K  (analytic in ℂ_−),   E(y) = c_0cos(2πb_1√(y²−1))K(y)  (entire, real on ℝ).
E is the Fourier transform of a function supported in [−b,b] (Paley–Wiener–Schwartz: type 2πb_1, bounded on ℝ; K has spectrum [−½,½]). In ℂ_−
|E_1| ≤ Cc_0/(1+|y|²). For |y| ≥ 1: Re E_1 = E. For |y| < 1, with X = 2πb_1√(1−y²): E_1 = c_0e^{−X}K (from below), E = c_0cosh(X)K.
Put F_b = −E_1/(2f_1^♯). By Step 2 F_b is analytic in ℂ_−, |F_b| ≤ C/(1+|y|), so F_b ∈ H²(ℂ_−); for |y| < 1 even |F_b| ≤ Ce^{−X}. Put
   G = g_2^+F_b ∈ H²(ℂ_−),   ρ = |g_2^|²+E+C_3K_2,   K_2(y) = (sin πy/(πy))²+(sin π(y−½)/(π(y−½)))² ≥ 1/(π(|y|+½))².
On ℝ conj f_1^ = f_1^♯, g_2^ = F_0−f_1^, so 2Re(conj g_2^·F_b) = 2Re(conj F_0·F_b)+Re E_1 and
   ρ−|G|² = (E−Re E_1) + C_3K_2 − 2Re(conj F_0·F_b) − |F_b|².                                                   (1)
E−Re E_1 = 0 for |y| ≥ 1 and = c_0K sinh X ≥ 0 for |y| < 1. If b−a ≥ 1, then c ≤ b_1 and |F_0F_b| ≤ 2cC e^{2πc√(1−y²)−X} ≤ Cb for |y| < 1;
|F_0F_b| ≤ Cb/(1+|y|)² for |y| ≥ 1. So with C_3 = C(s)b the sum of the last three terms in (1) is ≥ 0, and 0 ≤ |G|² ≤ ρ on ℝ.
ρ ∈ L¹, ρ ≥ 0, spectrum in [−b,b]; by the Fejér–Riesz theorem of Akhiezer and Krein ρ = |f_2^|² on ℝ with f_2 ∈ L²(0,b), f_2^ outer in ℂ_−
(zero-free, and inf supp f_2 = 0 after a translation, which does not change |f_2^|). So 𝒪 := G/f_2^ ∈ H^∞(ℂ_−), |𝒪| ≤ 1.

**Step 4 (computation).** conj f_1^|_ℝ = f_1^♯ and 𝒪f_2^ = G are in H²(ℂ_−), so ∫_ℝ G conj f_1^ = 0 and
∫_ℝ(|f_1^|²+ρ+2Re G conj f_1^) = ‖f_1‖²+‖f_2‖² =: 𝒩. For |y| ≥ 1 the integrand is |f_1^+G|²+(ρ−|G|²) = |F_0+F_b|²+(ρ−|G|²) ≤ Cb²/(1+|y|)².
So 𝒩−Q_𝒪 = ∫_{|y|>1} ≤ Cb². On the other hand 𝒩 ≥ ∫_Iρ ≥ ∫_IE ≥ (4/π²)c_0∫_{|y|<b^{−1/2}}cosh(2πb_1√(1−y²))dy ≥ c c_0b^{−1/2}e^{2πb}.
Hence 1−Q_𝒪/𝒩 ≤ Cb^{5/2}e^{−2πb}/c_0 ≤ Cb³e^{−2π(b+√(ab))}. With Step 0 and normalization the theorem follows. ∎

**Remarks to Theorem 1.** (a) Numerical check of the construction (code_B/thm1_check.py): s = 0.17; for b = 10 → 14 log(1−Q) goes from −77.1 to −112.1, slope
−8.74 per unit of b against −2π(1+√s) = −8.87 (intervals: −7.35); from b = 8 on the constructed pair beats two intervals. (b) Already for small areas:
disc model J = {0,…,12}, J_1 = {0,1}, |I| = 5/13, 𝒪 = one pair of zeros 0.408±0.8466i: 1−λ = 1.794·10^{−7} against 1−λ_0 = 1.144·10^{−6} (50 digits).
(c) Why it fails [proved]: put b = (ψ1_{J_2})^, a = (ψ1_{J_1})^. If b has a zero ω, Im ω < 0, then with the Blaschke factor B_ω the pair f_1 = ψ1_{J_1},
f_2^ = b/B_ω (again in PW_{J_2}) and 𝒪 = B_ω gives equality λ_0. Moving only the zero of 𝒪 changes ∫_I|·|² by 4 Im(δω·∫_I Im(bā)dy/(y−ω)) + o(δω), since B_{ω+δω}/B_ω = 1−2i Im(δω/(y−ω))+o;
so (D) fails as soon as this integral is ≠ 0. For junctions left of the centre such zeros appear for areas > 4 (numerically). For the junction in the
middle ψ decreases on J_2, b is zero-free, and (D) with M = 2 is true (Constructor A, Theorem M2). (d) Several junctions are worse: for two symmetric
junctions the same mechanism gives, heuristically (tropical computation), an exponent ≈ 1.94π; numerically 1.31–1.43 times the interval value at areas 5–6.

## PART II. What remains true, and a gap in the reduction
**Proposition 2.** (D) holds for all M, N and all inner 𝒪_i if |J||I| ≤ 1/2.
*Proof.* Let I = (−ρ,ρ), 0 < r, 2ρr ≤ 1/2, K_I(r) = ∫_Ie^{−2πiry}dy. Put h_r(z) = π^{−1}∫_I sin(2πrs)ds/(s−z), Im z < 0. h_r = O(|z|^{−2}), so h_r ∈ H¹(ℂ_−), and on ℝ
Im h_r = −1_I sin(2πry). So k_r := 1_Ie^{−2πiry}−h_r is real. For |y| > ρ: k_r(y) = π^{−1}∫_0^ρ sin(2πrs)2s ds/(y²−s²) ≥ 0. For |y| < ρ, by PV∫_ℝ sin(2πrs)ds/(y−s) = −π cos 2πry,
k_r(y) = (2/π)∫_ρ^∞ (sin(2πrs)/s)·s²/(s²−y²)ds; s²/(s²−y²) decreases, so by the second mean value theorem k_r(y) is a positive multiple of a limit of values
Si(t)−Si(2πrρ), t ≥ 2πrρ, and these are ≥ 0 because 2πrρ ≤ π/2 and Si(π/2) < 1.38 < Si(2π) = min_{[π,∞)}Si. So k_r ≥ 0 and ∫k_r = K_I(r). If Φ ∈ H^∞(ℂ_−) is matrix valued,
‖Φ‖ ≤ 1, |u|,|v| ≤ 1, then |∫_Ie^{−2πiry}⟨Φu,v⟩dy| = |∫k_r⟨Φu,v⟩| ≤ K_I(r). Hence for F = Σ𝒪_1⋯𝒪_{i−1}f_i^ and f = Σf_i: ∫_I|F|² ≤ ∬_{J×J}K_I(|x−x'|)|f(x)||f(x')| ≤ λ_0‖f‖². ∎
**Remark (gap in constructor_A.md, 1.19).** The passage from ‖P_SP_Σ‖ to (D) is correct for M = 2 (use the base point t_1 = max S_1 for S_1 and s_2 = min S_2 for S_2:
∫_{S_1}f(x)e^{−2πi(x−t_1)𝖣(y)}e_0dx and ∫_{S_2}f(x)e^{−2πi(x−s_2)𝖣(y)}e_0dx have their spectra in [−|S_1|,0] and [0,|S_2|]). For M ≥ 3 it is not: the function
e^{−2πi|S_1|𝖣(y)}∫_{S_2}f(x)e^{−2πi(x−s_2)𝖣(y)}e_0dx has spectrum in [0,|S_1|+|S_2|], not in J_2, because e^{−2πit𝖣(y)}e_0 is the transform of a measure on [0,t] and not of
δ_t (hidden states do not move the clock). What does transfer to sets for every M is a *certificate* as in A 1.20 with Φ_ij ∈ H^∞(ℂ_−) (compose with the Boole map m).
Since a certificate for M pieces contains one for every junction, by Theorem 1 it cannot exist for large areas if M ≥ 3. So (D) and its certificates are finished as a route.
So from Prop. 2 (M = 2): ‖P_SP_Σ‖ ≤ ‖P_JP_I‖ if S is a union of two intervals (any lengths), Σ any set, |S||Σ| ≤ 1/2.

## PART III. Statements that replace (D): what they imply, what is proved, what is tested
S, Σ finite unions of intervals, δ = δ(S,Σ) = 1−‖P_SP_Σ‖². C(S,Σ) = (1−‖P_SP_Σ‖)^{−1} ≤ 2/δ. f ∈ L²(S), ‖f‖ = 1, a top eigenfunction of P_SP_ΣP_S (eigenvalue λ = 1−δ),
F = f^, g = λ^{−1/2}P_Σf (‖g‖ = 1, g = √λ f on S). So δ = ∫_{Σ^c}|F|² = ∫_{S^c}|g|². α < β the outermost end points of Σ, a < b those of S;
   R_Σ = (|F(α)|²+|F(β)|²)/(2π|S|δ),   R_S = (|g(a)|²+|g(b)|²)/(2π|Σ|δ).
**(RE*)** R_Σ+R_S ≤ 2 for all finite unions of intervals S, Σ (and every top eigenfunction f).
**Proposition 3 [proved].** (RE*) implies δ(S,Σ) ≥ e^{−π|S||Σ|} for all sets of finite measure, hence C(S,Σ) ≤ 2e^{π|S||Σ|} and κ* = π.
*Proof.* Peel: Σ_t = Σ∩[α_t,β_t] with |Σ∩(−∞,α_t)| = |Σ∩(β_t,∞)| = t|Σ|/2, S_t likewise, 0 ≤ t < 1. δ_t = δ(S_t,Σ_t) is Lipschitz: λ(S,Σ) = sup∫_Σ|F|² over F ∈ PW_S, ‖F‖ = 1, and |F|² ≤ |S|, so
|λ(S,Σ)−λ(S,Σ')| ≤ |S||ΣΔΣ'|, and symmetrically in S (gaps are jumped at no cost). Let t be a point of differentiability at which no end point sits at a gap, and use the truncations f1_{S_{t+h}}, g^1_{Σ_{t+h}} as trial functions
in √λ = sup Re⟨φ,γ⟩/(‖φ‖‖γ‖), φ ∈ L²(S), γ^ ∈ L²(Σ): cutting length η at an end point e of S changes ⟨f,g⟩ = √λ by −η|g(e)|²/√λ and ‖f‖² by −η|g(e)|²/λ, so log λ by −η|g(e)|²/λ; the same for Σ with |F(e)|². Hence
δ_t' ≤ (|Σ|/2)(|F(α_t)|²+|F(β_t)|²)+(|S|/2)(|g(a_t)|²+|g(b_t)|²) = π|S||Σ|(1−t)(R_Σ+R_S)δ_t ≤ 2π|S||Σ|(1−t)δ_t. Integrate over (0,1): log δ_{1−}−log δ_0 ≤ π|S||Σ|, and δ_{1−} = 1 since λ ≤ |S||Σ|.
Sets of finite measure: approximate by finite unions in measure. ∎
[numerical] (RE*) was tested on about 10⁴ random and optimized pairs (areas 1–9, up to 5 components): the largest (R_Σ+R_S)/2 is 0.97–0.98, the value of two intervals (code_B/re2.py, resum.py, resum_rand.py). The version of Constructor C with
Boole weights (all end points, weights 1/m′) is sufficient in the same way and passes the same tests. *One* of the two terms alone is not ≤ 1: S = [−1.458,−.002]∪[−.001,1.458], Σ = three intervals with tiny gaps at ±.41, area 8.5: R_Σ = 1.2–1.6, R_S = 0.03–0.34.

**(PW)** Let Σ = m^{−1}(I), m its Boole map, |I| = |Σ|, |J| = |S|, K_{S,Σ^c}(y) = sup{|F(y)|²/∫_{Σ^c}|F|² : F ∈ PW_S}. Then K_{S,Σ^c}(y) ≤ m′(y)K_{J,I^c}(m(y)) for y ∈ Σ.
**Proposition 4 [proved].** (i) (PW) holds if S is an interval (Σ any finite union). (ii) (PW) for S, Σ implies λ(S,Σ) ≤ N·δ(S,Σ)·|S||Σ|/δ(J,I), N = number of components of Σ. So (PW) for all pairs gives C(S,Σ) ≤ C·N·(1+|S||Σ|)·e^{π|S||Σ|} (Fuchs: δ(J,I) ≥ c√T e^{−πT}, T = |S||Σ|).
*Proof.* (i) Let S = J = (0,L), Θ(v) = e^{−2πiLv}, PW_J = H²⊖ΘH² (H² = H²(ℂ_−)). m(y)−y = d−Σc_k/(y−μ_k) maps ℂ_− into its closure, so Θ∘m/Θ is inner and PW_J ⊂ H²⊖(Θ∘m)H². β = (m+i)/(m−i) is a Blaschke product of degree N in ℂ_−; let e_1,…,e_N be
an orthonormal basis of H²⊖βH² and φ_k = π^{1/2}(m−i)e_k (rational functions). The functions h_n(v) = π^{−1/2}(v−i)^{−1}((v+i)/(v−i))^n, n ≥ 0, are an orthonormal basis of H², and φ_k·(h_n∘m) = e_kβ^n is one too. So H² = ⊕φ_k·(H²∘m)
isometrically, and comparing the inner products of φ_k·h_n∘m, φ_l·h_{n'}∘m for all n, n' gives Σ_{m(y)=v}φ_k(y)conj φ_l(y)/m′(y) = δ_{kl}. Hence (Θ∘m)H² = ⊕φ_k·((ΘH²)∘m), and F ∈ PW_J is F = Σφ_k·(F_k∘m), F_k ∈ PW_J, and ∫_{m^{−1}(E)}|F|² = Σ_k∫_E|F_k|² for every E.
The matrix φ_k(y_j)/√m′(y_j), {y_j} = m^{−1}(v), is unitary, so Σ_k|φ_k(y)|² = m′(y) and |F(y)|² ≤ m′(y)Σ_k|F_k(m(y))|² ≤ m′(y)K_{J,I^c}(m(y))∫_{Σ^c}|F|². (ii) K_{J,I^c}(v) ≤ |J|/δ(J,I), and ∫_Σm′dy = N|I|; integrate |F|² ≤ δ·K_{S,Σ^c} over Σ. ∎
[numerical] (PW): 4500 random pairs (up to 4 components, areas 1, 3, 6) and pairs with S optimized: no violation (code_B/pw.py, pwopt.py).
**Statements tested and false** (so nobody need try them again; [numerical] unless said otherwise). (a) R_Σ ≤ 1 alone (see above). (b) One-sided peeling, or convexity of −log δ along the peeling (tiny gaps). (c) The "rigid gap" flow x ↦ x−εs(x), s(x) = |S∩(0,x)| (ratio up to 2.1).
(d) Monotone ratio: −log δ/(|S_t||Σ_t|) nondecreasing along the joint Boole flow S_t = M^{−1}(tJ), Σ_t = m^{−1}(tI) (S two equal halves at distance 0.006, Σ an interval, area 8: E/π|S||Σ| = 0.58 but rate 0.12; code_B/ratio.py). (e) (PW) at the level of kernels (as operators) instead of the diagonal, and its termwise
moment version for the moments n ≥ 2. (f) One elementary Boole step is monotone in (PW) for every S (false for general S; for S an interval true). (g) Packing: replacing the matrix delays of A 1.19 by constant unitaries (fails at area 3). (h) 2ρT√m′(y) ≥ T²(ρ+m(y))+ρ−m(y), T = √m′(max Σ) (a Moebius version of the Boole bound).
**[numerical] Majorization:** all Ky Fan sums of the eigenvalues of P_SP_ΣP_S are ≤ those of P_JP_IP_J (40000 trials, code_B/major.py). The exact inequality ‖P_SP_Σ‖ ≤ ‖P_JP_I‖ for sets was never violated.
**[heuristic] Semiclassical form of the problem.** Let areas → ∞ with the shapes fixed. The extremal pair (f,F) lives on a bordered Riemann surface R_+ with meromorphic functions x, ξ, real on the boundary; simple poles of ξ at the points x = e, e ∈ ∂S, simple poles of x at the points ξ = ε, ε ∈ ∂Σ; P_0 = the point where |f| is
maximal. With A = ½log(1/δ): ∂A/∂e = 2πϖ_e(P_0), ϖ_e the positive harmonic function with pole |Im ξ| at x = e, and A = 2∫_{R_+}G(P_0,·)dRe x∧dRe ξ. The conjecture κ* = π for finite unions reads A ≤ (π/2)|S||Σ|. It would follow from
(T-mono) A does not increase when a gap of S is widened (Σ fixed): closing all gaps leads to S = interval, where the theorem is known. For M = 2: ∂A/∂h = π(ϖ_a−ϖ_b)(P_0), type a = boundary arcs where F is large on Σ^c only through the main sheet, type b = arcs where the partial sum f1_{x<gap} is large on a gap of Σ ("ghost").
If Σ is an interval there is no ghost and (T-mono) holds (positivity of the jump kernel of the Cauchy process). Open: branch points off the real axis.

## PART IV. The determinant D = −log det(1−P_SP_ΣP_S): exact results, and a splitting of the problem into two inequalities
S, Σ finite unions of bounded intervals, T = |S||Σ|, K = P_SP_ΣP_S with kernel k(x−y), k(x) = ∫_Σe^{2πixξ}dξ, R = R_{S,Σ} = K(1−K)^{−1} (kernel R(x,y), defined for all real x, y), G = R+R²,
E = log(1/δ) = log‖(1−K)^{−1}‖, D = −log det(1−K). S_ab = S∩[a,b], R_ab its resolvent, Γ_ab = R_ab(a,b) for a < b in S. J, I are intervals, |J| = |S|, |I| = |Σ|. For intervals E = πT+O(log T), D = π²T²/8+O(log T).
D(S,Σ) = D(Σ,−S). Meaning: e^{−D} is the probability that the determinantal process with kernel k has no point in S.
Known formulas used below: ∂_bR_S(x,y) = R(x,b)R(b,y) if a right end b of S moves to the right, ∂_a: −R(x,a)R(a,y) for a left end; R_S(x,x) = max{|F(x)|²/∫_{S^c}|F|² : F ∈ PW_Σ} (PW_Σ = functions in L² with spectrum in Σ).

**Theorem 5 [proved, exact].** (a) R_{J,Σ}(x,x) ≤ R_{J,I}(x,x) for every interval J, every x ∈ J and every finite union Σ. (b) D(J,Σ) ≤ D(J,I) and D(S,I) ≤ D(J,I) for all S, Σ. [So for every n and every interval I the probability of no point in I is smallest for n consecutive frequencies.]
*Proof.* (a) Let x = 0. Use m, φ_k from the proof of Prop. 4 (Boole map of Σ, m^{−1}(I) = Σ) and V_kg = φ_k·(g∘m), k = 1..N. By Prop. 4: V_k are isometries of L²(ℝ) with orthogonal ranges, ΣV_kV_k* = 1, V_kH²(ℂ_−) ⊂ H²(ℂ_−), ⊕V_kH²(ℂ_−) = H²(ℂ_−),
hence also V_kH²(ℂ_+) ⊂ H²(ℂ_+). For s ≥ 0, V_k(e^{−2πisη}h) = e^{−2πis(m(ξ)−ξ)}·e^{−2πisξ}V_kh and |e^{−2πis(m−ξ)}| ≤ 1 in ℂ_−. So V_k maps {f^ : supp f ⊂ [s,∞)} into itself, and likewise (−∞,−s]. If Q is the projection to such a time set, Q V_k Q = V_kQ, so QV_k* = QV_k*Q and
Σ_k‖QV_k*g‖² ≤ Σ_k‖V_k*Qg‖² = ‖Qg‖². Let F ∈ PW_Σ and F_k^ = V_k*F^ (supported in I). Since J^c is the union of two such sets, Σ_k∫_{J^c}|F_k|² ≤ ∫_{J^c}|F|². φ_k is rational with poles only at the (simple) poles of m, so by residues Σ_{m(ξ)=v}φ_k(ξ)/m′(ξ) = φ_k(∞) for all v, and
F(0) = ∫F^ = Σ_kφ_k(∞)F_k(0); Σ|φ_k(∞)|² = m′(∞) = 1. So |F(0)|² ≤ Σ|F_k(0)|² ≤ R_{J,I}(0,0)Σ_k∫_{J^c}|F_k|² ≤ R_{J,I}(0,0)∫_{J^c}|F|². (b) d/db D([0,b],Σ) = R_{[0,b],Σ}(b,b); integrate (a). The second claim is the first one with S and Σ exchanged. ∎
(The transplantation is the one of Constructor A, third round, Theorem 4; the statement on D seems to be new. For S with gaps the inequality in (a), with x at the closed-up position in J, is open; it was not violated in about 2000 tests, code_B/padv2.py, ptiny.py.)

**Theorem 6 [proved].** If S = [a,b] is an interval, |R_{S,Σ}(a,b)| ≤ (π/2)|Σ| for every finite union Σ.
*Proof.* On L²(Σ) let k_x(ξ) = e^{−2πixξ}, A = P_ΣP_{S^c}P_Σ (0 < A ≤ 1), 𝖣 = multiplication by ξ, F(x) = ⟨F^,k_x⟩; R_S(x,y) = ⟨A^{−1}k_y,k_x⟩ and [𝖣,A] = −(1/2πi)(k_a⊗k_a−k_b⊗k_b). For λ ∉ ℝ, η = Im λ, let y = A^{−1}(𝖣−λ)^{−1}k_b, X = ⟨Ay,y⟩ ≥ 0.
Pairing (𝖣−λ)Ay = k_b with y and taking imaginary parts: |y(a)|²−|y(b)|² = 4πηX−4πIm y(b), i.e. |y(a)|² = |y(b)−2πi|²−(4π²−4πηX). If η < 0, |y(a)| ≤ |y(b)−2πi|. If η > 0: (𝖣−λ)^{−1}k_b = P_Σχ, χ = 2πi e^{2πiλ(x−b)}1_{x>b}, ‖χ‖² = π/η, supp χ ⊂ S^c, so
X = ⟨χ,y⟩ ≤ ‖χ‖X^{1/2}, X ≤ π/η, the same bound. So f(λ) = y(a)/(2πi−y(b)) is analytic in ℂ∖Σ, |f| ≤ 1, and f(λ) = iR_S(a,b)/(2πλ)+O(λ^{−2}). It remains to see that |f| ≤ 1 off Σ, f ~ α/λ implies |α| ≤ |Σ|/4 (analytic capacity of a linear set): let α > 0, replace f by (f(z)+conj f(z̄))/2;
q = (1+f)/(1−f) has Re q > 0 and is real on ℝ∖Σ, log q ~ 2α/λ, so 2πα = |∫_ℝIm log q(t+i0)dt| ≤ (π/2)|Σ|. ∎
Consequence: D(J,Σ) ≤ T+π²T²/8 for every Σ (Prop. 7(i)). *For S with gaps the bound of Theorem 6 is false* [numerical, three discretizations, code_B/gamfalse.py]: S = [0,2.9]∪[2.92,5.82], Σ = two halves of length ½ at distance 0.003: |R(min S,max S)| = 2.434·(π/2)|Σ|.

**Proposition 7 [proved, exact, all finite unions].** (i) D = T+∬_{a<b; a,b∈S}|Γ_ab|²da db.
(ii) If b = max S (or min S): R_S(b,b) ≤ |Σ|(1+log(G(b,b)/|Σ|)) ≤ |Σ|(1+log(R_S(b,b)/(δ|Σ|))). [So the diagonal of R at an outer end is at most |Σ|(E+O(log E)), never exponentially large.]
(iii) U(a,b) = log(1+tr R_ab) satisfies |Γ_ab|² ≥ ¼|∂_aU|∂_bU − ½∂_a∂_bU.
(iv) Let A be a set of M points, S_s = A+[0,s], s < min gap of A, and Z_s = [R_{S_s}(a_i,b_j)]_{i,j≤M} (left ends against right ends). Then D−T has the second derivative ‖Z_s‖²_HS in s, and E(S_s,Σ) ≤ log(1+tr R_{S_s}) ≤ log(1+T_s)+2∫_0^s‖Z_r‖_HS dr. Hence, with T_s = Ms|Σ|,
   (1/t)∫_0^tE(A+[0,s],Σ)ds ≤ (2D(A+[0,t],Σ))^{1/2}+log(1+T_t).
*Proof.* (i) ∂_bD = R(b,b) for b = max S and R_ab(b,b) = |Σ|+∫_{S∩(a,b)}|Γ_{a′b}|²da′. (ii) Φ = e_b+∫_SR(x,b)e_xdx, e_x(ξ) = e^{−2πixξ}; e^{2πibξ}Φ = 1+h, h ∈ H²(ℂ_+), 2πηh(iη) → R(b,b). 1_ΣΦ is the transform of x ↦ R(x,b), so ∫_Σ|Φ|² = R(b,b)+R²(b,b) = G(b,b), and ∫_ℝ|h|² = R²(b,b).
Jensen's inequality in ℂ_+ at iη, w = η²/(t²+η²), log|Φ|² ≤ |Φ|²−1 on Σ^c: 2πη log|1+h(iη)| ≤ ∫_Σw log|Φ|²+∫_{Σ^c}w(2Re h+|h|²). For η → ∞ (∫w h dt = πηh(iη) → R(b,b)/2) the last integral tends to R(b,b)−∫_Σ2Re h+∫_{Σ^c}|h|² = R(b,b)+|Σ|−∫_Σ|Φ|²+∫_ℝ|h|² = |Σ|.
So R(b,b) ≤ |Σ|+∫_Σlog|Φ|² ≤ |Σ|(1+log(G(b,b)/|Σ|)), and G ≤ R/δ. (iii) ρ = 1+tr R_ab: ∂_bρ = G(b,b), −∂_aρ = G(a,a), ∂_bG_ab(a,a) = 2Re Γ_abG(b,a). With f = −∂_aU, g = ∂_bU: −∂_a∂_bU = 2Re Γ_abG(b,a)/ρ−fg ≤ 2|Γ_ab|(fg)^{1/2}−fg, and (fg+y)² ≥ (fg)²+2fg·y.
(iv) ∂_s tr R = Σ_jG(b_j,b_j) = Σ_iG(a_i,a_i) =: v (translation invariance), v′ = 2Re Σ_{ij}R(a_i,b_j)G(b_j,a_i) ≤ 2‖Z‖_HS v, v(0) = M|Σ|. So tr R ≤ T_s exp(2∫_0^s‖Z‖). (D−T)′ = Σ_j(R(b_j,b_j)−|Σ|), derivative Σ_{ij}|R(a_i,b_j)|² in the same way. For the mean value use ∫_0^t(t−r)‖Z_r‖_HSdr ≤ (t²/2)^{1/2}(∫_0^t(t−r)‖Z_r‖²dr)^{1/2}. ∎

**The two inequalities.** (1) D(S,Σ) ≤ D(J,I). (2) E(S,Σ) ≤ the value of E for the pair of intervals that has the same D; for large T: E² ≤ (8+o(1))D. (1) and (2) together give ‖P_SP_Σ‖ ≤ ‖P_JP_I‖, in particular κ* = π. (The idea to use D and D ≥ E²/8 is due to Constructor A.)
*Known:* (1) if S or Σ is an interval (Theorem 5). (2), asymptotically, if S or Σ is an interval: with S = [0,L], (iv) for M = 1 gives E ≤ log(1+T)+2∫_0^L|Γ| ≤ log(1+T)+2(L·(D−T)′(L))^{1/2}, and D ~ cL² gives (D−T)′ ~ 2cL ((D−T)′ is monotone), so E ≤ (8D)^{1/2}(1+o(1)) (D/L² converges: transfinite diameter).
(1) alone gives by (iv): for every finite set A and every Σ the exponent π is correct *on the average* over the thickenings A+[0,s], 0 < s < t < min gap: ∫_0^tE(A+[0,s],Σ)ds ≤ ∫_0^tπ|A+[0,s]||Σ|ds+t log(1+T_t)+O(t).
*[numerical]* (1) and (2) hold in 3500 random pairs (≤ 4 components on each side, gaps from 10^{−4} to 3, T ≤ 8.5) and in an adversarial search (differential evolution, 2–3 components, T = 4, 7); the supremum is attained by intervals only (code_B/det2.py, det3.py, det3de.py).
*[false]* (1) for the operators of (D) with general inner delays (disc model, n = 3–8, violation 0.05–0.2 %, code_B/ddet.py); for large areas at least one of (1), (2) fails there, since E is larger than for intervals (Theorem 1), even asymptotically. So the proof of (1)+(2) must use that S and Σ are sets. False too: |1+∫_SR(x,a)e^{−2πi(x−a)β}dx|² ≤ its value for intervals
(a = min S, β = max Σ; factor 1.099 at T = 6; code_B/cornerde.py), although its mean values enter (1); ∂_bE ≤ π|Σ| at b = max S (factor 1.13, S two intervals, Σ one interval, T = 12; code_B/edge.py).

**Theorem 8 [proved; uses Theorem M2 of Constructor A only for 0.73 < l_1/l_2 < 1; as a statement on sets superseded by Theorem 10 in Part V].** Let S (or Σ) be a union of two intervals, of any lengths and at any distance, and the other set any set of finite measure. Then for every η > 0
   C(S,Σ) ≤ C_η e^{(4π/3+η)|S||Σ|},   4π/3 = 4.189 (known before for such pairs: 8 log 2 = 5.545; exponent π only for equal lengths or if one interval is very short).
More precisely, let l_1 ≤ l_2 be the lengths, s = l_1/l_2, W = |Σ|, γ(s,ℓ) = ∫_0^{min(s,ℓ)}((ℓ−x)/x)^{1/2}dx (= (s(ℓ−s))^{1/2}+ℓ arcsin(s/ℓ)^{1/2} for s ≤ ℓ). For s ≤ 2/π: E(S,Σ) ≤ π l_2W ε(s)+o(T), ε = ε(s) the solution of ε = 1+γ(s,ε/π); ε(s) = 1+2(s/π)^{1/2}+O(s).
*Proof.* Σ may be taken a finite union (approximation in measure; the constants do not depend on the number of components). By reflection and translation S_1 = [−l_1,0], S_2 = [h,h+l_2], h > 0. Let f ∈ L²(S) be extremal with ∫_{Σ^c}|f^|² = 1, ‖f‖² = 1/δ = e^E, f = f_1+f_2. E ≤ C(1+T) by Nazarov's theorem.
*Step 1 (transplantation).* With V_k, m from Theorem 5 (base point 0) let F⃗_i = (V_k*f_i^)_k, functions of time with values in ℂ^N; V = (V_k) is unitary, 1_Σ = 1_I∘m, so ∫_{I^c}|F⃗^|² = 1 for F⃗ = F⃗_1+F⃗_2, ‖F⃗_i‖ = ‖f_i‖. supp F⃗_1 ⊂ [−l_1,0], supp F⃗_2 ⊂ [0,∞) (as in Theorem 5: V maps functions
supported in x ≥ s, or x ≤ −s, into themselves). *Key:* ρ := |F⃗_2^|² has its spectrum in [−l_2,l_2]. Indeed |F⃗_2^(y)|² = Σ_{m(ξ)=y}|f_2^(ξ)|²/m′(ξ) does not change if f_2 is translated to [0,l_2], and then F⃗_2 is supported in [0,l_2]. Also |F⃗_1^|² has its spectrum in [−l_1,l_1] ⊂ [−l_2,l_2].
*Step 2.* q := ρ−|F⃗_1^|² is integrable with spectrum in [−l_2,l_2]. On I^c, F⃗_2^ = F⃗^−F⃗_1^, so |q| ≤ |F⃗^|²+2|F⃗^||F⃗_1^| and ∫_{I^c}|q| ≤ 1+2‖f_1‖. The one-interval theorem in L¹ gives ∫_I|q| ≤ C(1+l_2W)e^{πl_2W}∫_{I^c}|q|
[r = 1/l_2, Q(z) = ∫_{−r}^r|q(z+t)|dt: log Q is subharmonic, ≤ 2πl_2|Im z|+O(1), ≤ log∫_{I^c}|q| on ℝ∖I_r, I_r = I+(−r,r); so on ℝ log Q ≤ log∫_{I^c}|q|+2πl_2(W/2+r)]. Hence ‖f_2‖² = ∫ρ ≤ 2+2‖f_1‖²+‖f_1‖²+∫_I|q|, and
   e^E = ‖f_1‖²+‖f_2‖² ≤ C(1+T)(‖f_1‖²+e^{πl_2W}(1+‖f_1‖)).                                                   (2)
*Step 3 (growth from the outer end).* Let F̃ = P_IF⃗ (frequencies in I), ‖F⃗−F̃‖ ≤ 1, ‖F̃‖² ≤ e^E, ∫_{−∞}^{−l_1}|F̃|² ≤ 1. Θ(z) = ½log∫_{−r}^r|F̃(z+t)|²dt (I centred at 0) is subharmonic, ≤ πW|Im z|+O(1), ≤ 0 for real z ≤ −l_1−r, ≤ H := E/2 on ℝ. Let ℓ = 2H/(π²W) and
v(z) = πW Re∫_0^{z+l_1+r}((ℓ−x)/x)^{1/2}dx: v is harmonic off two half-lines, = 0 on the left one, = H on the right one, v = πW|Im z|+O(1). By Phragmén–Lindelöf Θ ≤ v. With r = 1/(W²ℓ) = π²/(WE) (replacing l_1+r by l_1 changes v by at most 2πW(ℓr)^{1/2} = 2π) and a covering of [−l_1,0] by ≤ 1+l_1/(2r) intervals: ‖f_1‖² = ∫_{−l_1}^0|F⃗|² ≤ 2+2∫_{−l_1}^0|F̃|² ≤ C(1+T)² e^{2v_0}, v_0 = πWγ(l_1,ℓ), ℓ = E/(π²W).   (3)
*Step 4.* Put ε = E/(πl_2W); γ is homogeneous of degree 1. (2), (3): ε ≤ max{2γ(s,ε/π), 1+γ(s,ε/π)}+τ, τ = C log(2+T)/(l_2W). Since 0 ≤ ∂_ℓγ = arcsin(s/ℓ)^{1/2} ≤ π/2, ε−1−γ(s,ε/π) has slope ≥ ½ in ε. So the second alternative gives ε ≤ ε(s)+2τ. The first one: for ε > πs, ε−2γ = 2∫_s^{ε/π}((ε/π−x)/x)^{1/2}dx ≤ τ, so
ε ≤ πs+Cτ^{2/3} ≤ ε(s)+Cτ^{2/3}, because 1+γ(s,s) = 1+πs/2 ≥ πs for s ≤ 2/π. This proves the bound for s ≤ 2/π. ε(s)/(1+s) is maximal where ε′(1+s) = ε; with s = ℓ sin²φ, ε′ = cot φ/(1−φ/π), and φ = π/4 solves: ℓ = 2s, ε = 2πs, s = (3π/2−1)^{−1} = 0.269, ε(s)/(1+s) = 4/3; ε is concave, so this is the
maximum. For s > 2/π enlarge S_1 to length l_2; Theorem M2 (two equal intervals, any distance, exponent π) gives E ≤ (2π+η)l_2W+C_η ≤ (2π+η)T/(1+2/π)+C_η, 2π/(1+2/π) = 3.84 < 4π/3. ∎
*Remarks.* (a) Without M2 the steps 1–4 give the exponent max(4π/3, π²s/(1+s)) ≤ π²/2 = 4.94. (b) Step 3 uses only F⃗ = 0 for x < −l_1. So for every S with an outermost component S_1 of length l_1: E(S,Σ) ≤ E(S∖S_1,Σ)+2πWγ(l_1,E/(π²W))+O(log(2+T)): an explicit price for removing an outer component.
The proof uses only S_1 ⊂ [−l_1,0], S_2 ⊂ [h,h+l_2], h ≥ 0: S_1, S_2 may be any measurable subsets of two windows of lengths l_1 ≤ l_2 (then |S| is replaced by l_1+l_2).
(c) Steps 1–4 hold for the operators of (D) (M = 2, all inner delays, no gap needed). There an exponent ≥ 1.207π occurs (Theorem 1), so this method cannot give π; between 1.207π and 4π/3 nothing is decided for (D). For sets the true value should be π: alternating maximization over all measurable Σ for S = two blocks of integers (n = 13–20, T = 5–7, gaps 1–45, code_B/alt.py)
always stayed below the value of two intervals. Steps 2 and 3 were also checked on 6000 random pairs (code_B/thm8_check.py). What is lost: that f vanishes in the gap, and that the ghost |f_1^| ≈ |f_2^| on Σ^c dies out at infinity.

**Proposition 9 [argument for the limit objects only; NOT a complete proof].** *Closing a gap of S (Σ fixed) does not decrease D, up to o(t²) for S → tS, t → ∞.* With Theorem 5 this would give (1) asymptotically for all fixed shapes: D(tS,Σ) ≤ (π²/8+o(1))t²|S|²|Σ|².
*Argument.* S = ∪[a_j,b_j], j = 1..M from left to right; 𝚽_jk(ξ) = δ_jke_{b_k}(ξ)+∫_{S_j}R(x,b_k)e_x(ξ)dx, 𝚿_jk(ξ) = δ_jke_{a_k}(ξ)+∫_{S_j}R(x,a_k)e_x(ξ)dx. [exact] 𝚽𝚽*−𝚿𝚿* = 4πIm ξ·𝐊(ξ) with 𝐊 > 0; so 𝚽 is invertible in ℂ_+, 𝚿 in ℂ_−, and 𝚽𝚽* = 𝚿𝚿* on ℝ. For ξ ∈ ℂ_+ compare the two metrics
𝚽(ξ)𝚽(ξ)* and 𝚿(ξ̄)𝚿(ξ̄)* on ℂ^M: let d_k(ξ) be the logarithm of the largest relative k-volume. d_k = 0 on ℝ, and at i∞ d_k = 2πσ_kη+(2πη)^{−1}Δ_k+O(η^{−2}), η = Im ξ, σ_k = Σ_{j>M−k}(a_j+b_j), Δ_k = Σ_{j>M−k}(R(b_j,b_j)−R(a_j,a_j)) = ∂D/∂h, h the gap between S_{M−k} and S_{M−k+1}. If d_k is subharmonic, then
d_k ≤ 2πσ_kη and Δ_k ≤ 0. For every vector c the functions log|𝚽*c|, log|𝚽^{−1}c|, log|𝚿*c|, log|𝚿^{−1}c| are subharmonic; near a point where the relative exponents k and k+1 differ by a multiple of t, d_k is, up to O(1), a sum of two of them (use a basis that is orthogonal for both metrics); so the limits of d_k/t are subharmonic. *Missing:* the compactness needed
for the last step (vectors c that depend on t and on the point; exceptional points). The exact inequality Δ_k ≤ 0 is false (oscillations). The argument works for general inner delays as well, so it cannot be used for E.

## PART V. Two intervals at distance ≥ |S|/4 against an ARBITRARY set: the exponent is π
C(S,Σ) = best constant in ‖f‖² ≤ C(∫_{S^c}|f|²+∫_{Σ^c}|f^|²), δ = 1−‖P_SP_Σ‖², 1/C ≤ δ ≤ 2/C. C_η: constants that depend only on η ∈ (0,1].

**Theorem 10 [proved].** Let S be contained in the union of two intervals S_1, S_2 of lengths l_1 ≤ l_2 with a gap of length h > 0 between them, L = l_1+l_2.
(a) If h ≥ L/4, then C(S,Σ) ≤ C_η e^{(π+η)L|Σ|} for every η ∈ (0,1] and EVERY measurable Σ with |Σ| < ∞. (For S = S_1∪S_2 one has L = |S|.)
(b) For every h > 0: C(S,Σ) ≤ C_η e^{(πω+η)L|Σ|}, ω = min{1+h/L, max(l_2/L+l_1/(4h), ρ(1+L/(2h)))}, ρ(X) = (1/π)(arccosh X+X arcsin(1/X)). In all cases ω ≤ (3+√3)/4 = 1.1831, i.e. exponent ≤ 3.72.
The same holds with S and Σ exchanged, since C(S,Σ) = C(Σ,−S).
*Used:* (N) δ ≥ (1/130)e^{−66|S||Σ|} (Nazarov); (Red) the reduction to finitely many intervals (sheet N131, "Reduction to finitely many intervals", q = 2, roles exchanged); (BLL) the rearrangement inequality of Brascamp–Lieb–Luttinger; for (b) also the exponent π for one interval (sheet).
*Comparison with the sheet:* there exponent π was known if the distance is ≥ K(η)·length with an enormous K; "open already for two intervals whose distance is comparable to their lengths, with an arbitrary set".
*Idea.* f = f_1+f_2. |f_2^|²−|f_1^|² has its spectrum in [−l_2,l_2] and is small off Σ, except where both parts are large and cancel ("ghost"). There f_1^ continued upwards and −f_2^ continued downwards fit together, and the gap costs 2πh per unit of height; so the ghost lives on a set of measure ≤ LW/(2h).

**Step 0 (preparations).** W = |Σ|, T = LW. If T ≤ 1 use (N). By (Red) we may assume that Σ is a union of at most N = N(η) bounded intervals (C changes at most by the factor C_ηe^{ηT}, W at most by the factor 1+η). By translation and reflection S_1 = [−l_1,0], S_2 = [h,h+l_2], S = S_1∪S_2.
In (b) we may assume h ≥ t_0L with an absolute t_0 > 0: for small h/L the minimum is 1+h/L, and this bound is the theorem for one interval applied to the hull [−l_1,h+l_2]. Let f ∈ L²(S) be extremal: ∫_{Σ^c}|f^|² = 1, ‖f‖² = 1/δ = e^E; E ≤ C(1+T) by (N).
f = f_1+f_2, f_i ∈ L²(S_i), F_i = f_i^, F = F_1+F_2 (entire functions). If one f_i is 0, use the theorem for one interval; so let f_1, f_2 ≠ 0.
Put r = ηW/(4N), Σ′ = Σ+(−2r,2r) (open, finitely many intervals), W′ = |Σ′| ≤ (1+η)W, 𝐟_i(z) = F_i(z+·) ∈ L²(−r,r) for z = ξ+iy ∈ ℂ, 𝐟 = 𝐟_1+𝐟_2, φ_i = log‖𝐟_i‖. ‖𝐟_i‖² is real analytic and never 0, so φ_i is real analytic on ℂ and subharmonic; φ_i(ξ) → −∞ for ξ → ±∞ on ℝ (F_i ∈ L²).
(1) For ξ ∈ ℝ∖Σ′ the interval (ξ−2r,ξ+2r) does not meet Σ, so ∫_{ξ−2r}^{ξ+2r}|F|² ≤ 1; in particular ‖𝐟(ξ)‖ ≤ 1.
(2) Let M = max{0, φ_i(ξ) : i = 1,2, ξ ∈ clos Σ′}. Σ is covered by at most N+W/(2r) = N(1+2/η) intervals of length 2r with centres in Σ. So e^E ≤ 1+N(1+2/η)·4e^{2M}, E ≤ 2M+C_η.

**Step 1 (one function on the line).** Λu(ξ) = (1/π)PV∫(u(ξ)−u(t))(ξ−t)^{−2}dt (= |d/dξ|; −Λ generates the Cauchy process).
*Claim.* Let 𝐠 be an entire function with values in a Hilbert space such that ⟨𝐠,e⟩ is, for every e, the Fourier transform of an integrable function (or a finite measure) supported in [a,b]; 𝐠 ≠ 0 on ℝ, φ = log‖𝐠‖. Then on ℝ
   (3)  ∂_yφ ≤ −Λφ+2πb,  −∂_yφ ≤ −Λφ−2πa,  hence Λφ ≤ π(b−a).
*Proof.* ⟨𝐠(z),e⟩e^{2πibz} is bounded and analytic in ℂ_+; so log|⟨𝐠(z),e⟩| ≤ P_y[log|⟨𝐠,e⟩|](ξ)+2πby ≤ P_y[φ](ξ)+2πby (P_y the Poisson integral; also ∫|φ|(1+t²)^{−1}dt < ∞). Take the supremum over ‖e‖ = 1: φ(ξ+iy) ≤ P_y[φ](ξ)+2πby, with equality for y = 0. Since (P_y[φ](ξ)−φ(ξ))/y → −Λφ(ξ), the first inequality follows;
the second one in the same way in ℂ_−, with e^{2πiaz}. Add them. ∎
Here: 𝐟_1 has [a,b] = [−l_1,0], 𝐟_2 has [a,b] = [h,h+l_2]. So Λφ_i ≤ πl_i on ℝ.

**Step 2 (potential theory of Λ; Ω ⊂ ℝ bounded, open, finitely many components).** u_Ω: continuous, 0 off Ω, Λu_Ω = 1 in Ω (mean exit time of the Cauchy process). G_Ω ≥ 0: Green function of Λ in Ω.
(4) *Maximum principle.* Let v be continuous on ℝ, limsup_{|ξ|→∞}v ≤ 0, v ≤ 0 off Ω, v ∈ C² in Ω and Λv ≤ 0 in Ω. Then v ≤ 0. [At a positive maximum, which lies in Ω, Λv > 0.]
(5) By (BLL), ∫_AG_Ω(ξ,t)dt ≤ ∫_{A*}G_{Ω*}(0,t)dt for A ⊂ Ω, where A*, Ω* are the intervals centred at 0 with the same measures. For Ω* = (−R,R): u(ξ) = (R²−ξ²)^{1/2}, G(0,t) = π^{−1}arccosh(R/|t|). So u_Ω ≤ |Ω|/2, and ∫_AG_Ω(ξ,t)dt ≤ |A|ρ(|Ω|/|A|); ρ is increasing, ρ(1) = ½, ρ(3) = 0.8857.
[Iterate the kernels p_{t/n}(x_j−x_{j+1})1_Ω(x_j), let n → ∞ and integrate in t; ∫_0^βarccosh(R/t)dt = β arccosh(R/β)+R arcsin(β/R).]

**Step 3 (the ghost).** Let K := 2+C_0((T+1)²/(rh)+1)/η, C_0 a large absolute constant. As rh ≥ ηt_0T/(4N) and T ≥ 1, log K ≤ log(1+T)+C_η. Let B = {ξ ∈ ℝ∖Σ′ : φ_1(ξ) > log K}.
   (6)  Λ(φ_1+φ_2) ≤ −2π(1−η)h on B.
*Proof.* Let ξ ∈ B. By (3), ∂_yφ_1 ≤ −Λφ_1 and −∂_yφ_2 ≤ −Λφ_2−2πh. So it is enough to show |∂_yφ_1−∂_yφ_2| ≤ 2πηh at ξ.
(i) ‖𝐟′(ξ)‖ ≤ C(T+1+hr)/r: by Plancherel ‖𝐟(ξ′+iy)‖ ≤ ‖e^{2πxy}f‖_2 ≤ e^{A} for |y| ≤ r, A = E/2+2π(L+h)r (Lr ≤ T). By (1) log‖𝐟‖ ≤ 0 on (ξ−r,ξ+r). So log‖𝐟(z)‖ ≤ CA|y|/r for |z−ξ| ≤ r/2 (harmonic measure of a half disc), hence ‖𝐟‖ ≤ C on |z−ξ| = r/(2A+2); Cauchy's estimate.
(ii) ‖𝐟_1′(ξ)‖ ≤ C(T+1)²r^{−1}‖𝐟_1(ξ)‖: |F_1(z)| ≤ l_1^{1/2}e^{E/2+2πl_1|y|}; let p be the Taylor polynomial of F_1 at ξ of degree < n. In |z−ξ| ≤ 2r, (2r)^{1/2}|F_1−p| ≤ 2^{1−n}(2rl_1)^{1/2}e^{E/2+8πl_1r} ≤ 1 for some n ≤ C(T+1), and then (2r)^{1/2}|F_1′−p′| ≤ 1/r on (ξ−r,ξ+r).
For polynomials of degree < n: ‖p′‖_{L²(ξ−r,ξ+r)} ≤ (n²/r)‖p‖_{L²(ξ−r,ξ+r)} [Legendre expansion, ∫_{−1}^1P_k′² = k(k+1)]. So ‖𝐟_1′‖ ≤ (n²/r)(‖𝐟_1‖+1)+1/r, and ‖𝐟_1‖ ≥ 2.
(iii) ∂_yφ_i = −Im⟨𝐟_i′,𝐟_i⟩/‖𝐟_i‖². With a = ‖𝐟_1‖ ≥ K, b = ‖𝐟_2‖, 𝐟_2 = 𝐟−𝐟_1, ‖𝐟‖ ≤ 1: |a−b| ≤ 1, b ≥ a/2, ⟨𝐟_2′,𝐟_2⟩ = ⟨𝐟_1′,𝐟_1⟩−⟨𝐟_1′,𝐟⟩+⟨𝐟′,𝐟_2⟩, so |⟨𝐟_1′,𝐟_1⟩a^{−2}−⟨𝐟_2′,𝐟_2⟩b^{−2}| ≤ ‖𝐟_1′‖(b^{−2}+(ab)^{−1}+b^{−2})+‖𝐟′‖/b ≤ 10‖𝐟_1′‖/a²+2‖𝐟′‖/a
≤ C((T+1)²/r+h)/K ≤ 2πηh by (i), (ii) and the choice of K. ∎

**Step 4 (the ghost is short).** Let w = ½(φ_1+φ_2)−log K−1, V = max(w,0), Ω = Σ′∪{V > 0}, B′ = Ω∖Σ′. Then
   (7)  |B′| ≤ LW′/(2(1−η)h),   (8)  V(ξ) ≤ (πL/2)∫_{Σ′}G_Ω(ξ,t)dt.
*Proof.* If ξ ∉ Σ′ and φ_1(ξ) ≤ log K, then ‖𝐟_2‖ ≤ K+1 and w(ξ) < 0. So B′ ⊂ B. w is real analytic and → −∞ at ±∞; so {V > 0} consists of finitely many bounded intervals, V is Lipschitz with compact support. If w(ξ) > 0, ΛV(ξ) ≤ Λw(ξ), as V−w ≥ 0 vanishes at ξ; if w(ξ) < 0, ΛV(ξ) ≤ 0. With Step 1 and (6), almost everywhere
   (9)  ΛV ≤ (πL/2)1_{Σ′}−π(1−η)h1_{B′}.
ΛV is the Hilbert transform of V′ (bounded, compact support, mean value 0), so ΛV ∈ L¹∩L² and ∫_ℝΛV = 0 (its Fourier transform is continuous and has the factor |τ|). Integrate (9): (7). V lies in the form domain of Λ on Ω (V ∈ H¹(ℝ), V = 0 off Ω), so V = ∫_ΩG_Ω(·,t)ΛV(t)dt, and (9) gives (8). ∎

**Step 5 (growth of φ_1 alone).** (10)  φ_1 ≤ log K+2+πl_1u_Ω on ℝ.
*Proof.* Off Ω: if ‖𝐟_1‖ ≥ 2, then by (1) ‖𝐟_2‖ ≥ ½‖𝐟_1‖, so φ_1 ≤ ½(φ_1+φ_2)+½log 2 ≤ log K+1+½log 2, as V = 0. In Ω: Λ(φ_1−πl_1u_Ω) ≤ 0 by Step 1. Use (4). ∎

**Step 6 (the difference of the energies).** If M = 0 we are done by (2). Let M = φ_i(ξ_0) > 0, ξ_0 ∈ clos Σ′, q = |F_2|²−|F_1|² on ℝ, χ(s) = sgn q(ξ_0+s), q_χ(z) = ∫_{−r}^rq(z+s)χ(s)ds, ψ = ½log(1+|q_χ|²).
|F_i|² is the Fourier transform of the autocorrelation of f_i, so q_χ is that of a bounded function supported in [−l_2,l_2] (here l_1 ≤ l_2 is used). ψ = log‖(1,q_χ)‖ in ℂ², so Λψ ≤ 2πl_2 on ℝ by (3); ψ → 0 at ±∞ as q ∈ L¹. Off Σ′, by (1): |q_χ| ≤ ∫_{−r}^{r}|F_1+F_2||F_2−F_1|(ξ+s)ds ≤ ‖𝐟‖‖𝐟_2−𝐟_1‖ ≤ 1+2‖𝐟_1‖, so with (10)
ψ ≤ log(2+2‖𝐟_1‖) ≤ log K+4+πl_1u_Ω. By (4) on Σ′, applied to ψ minus the right-hand side,
   (11)  ψ ≤ log K+4+2πl_2u_{Σ′}+πl_1(u_Ω−u_{Σ′}) on ℝ   [in Σ′: Λ(u_Ω−u_{Σ′}) = 0].

**Step 7 (conclusion).** |‖𝐟_2(ξ_0)‖²−‖𝐟_1(ξ_0)‖²| = |∫_{−r}^rq(ξ_0+s)ds| ≤ q_χ(ξ_0). So e^{2M} ≤ min_i‖𝐟_i(ξ_0)‖²+q_χ(ξ_0), and there are two cases.
(α) q_χ(ξ_0) ≥ ½e^{2M}. By (11), 2l_2−l_1 ≥ 0, (5) and (7): 2M ≤ log 2+ψ(ξ_0) ≤ log K+5+π(2l_2−l_1)u_{Σ′}(ξ_0)+πl_1u_Ω(ξ_0) ≤ log K+5+π(2l_2−l_1)W′/2+πl_1(W′+|B′|)/2 = log K+5+πl_2W′+πl_1|B′|/2 ≤ log K+5+πLW′(l_2/L+l_1/(4(1−η)h)).
(β) min_i‖𝐟_i(ξ_0)‖² ≥ ½e^{2M}. Then M ≤ ½(φ_1+φ_2)(ξ_0)+½log 2 [FIX B-3a] ≤ V(ξ_0)+log K+2, and by (8), (5), (7): 2M ≤ 2log K+4+πLW′ρ(1+L/(2(1−η)h)).
With (2): E ≤ πLW′max{l_2/L+l_1/(4(1−η)h), ρ(1+L/(2(1−η)h))}+2log(1+T)+C_η, W′ ≤ (1+η)W. This gives (b) (with η/C in place of η). If h ≥ L/4, then l_2/L+l_1/(4h) ≤ (l_2+l_1)/L = 1 and ρ(1+L/(2h)) ≤ ρ(3) < 1: this is (a).
The bound for ω: l_2/L+l_1/(4h) ≤ ½+L/(8h) for h ≤ L/4, and ½+1/(8t) = 1+t for t = (√3−1)/4 = 0.183; for h ≥ 0.183L also ρ ≤ ρ(3.74) < 1. ∎

**Remarks.** (a) Compared with (D): the proof uses the gap (Step 3) and that f_1^, f_2^ are functions of the true frequency; for the operators of (D) a ghost need not be short, in agreement with Theorem 1.
(b) Theorem 8 is superseded by Theorem 10 as far as exponents of sets are concerned (3.72 < 4.19); its proof remains as the bound for the operators of (D) with M = 2.
(c) *Gaps 0 < h < L/4:* see Part VIII. There (b) is improved to ≤ 1.1204π = 3.52 for all l_1, l_2, h (Theorem 10(c)), and the exponent π is proved for every gap if l_1 ≥ l_2/3 (Theorem 13).

## PART VI. Any number of intervals with gaps at least as long as the longest interval, against an ARBITRARY set: the exponent is π

**Theorem 11 [proved].** Let q ≥ 2, η, τ ∈ (0,1]. Let S be contained in the union of q intervals with mutual distances ≥ h > 0; let b be the largest and b′ the second largest of their lengths (b′ = b if two of them have length b), h ≥ τb. Then for EVERY measurable Σ with |Σ| < ∞
   C(S,Σ) ≤ C(q,η,τ)·exp((π+η)·b(1+b′/h)·|Σ|).      The same holds with S and Σ exchanged.
**Corollary.** (i) If S is a union of q intervals and every gap of S is at least as long as its longest interval, then C(S,Σ) ≤ C(q,η)e^{(π+η)|S||Σ|} for every Σ. It is enough that every gap is ≥ bb′/(|S|−b); for q intervals of equal length b: gaps ≥ b/(q−1).
(ii) If the distances are ≥ Kb, the exponent is at most π(1+1/K)b|Σ|. (Sheet N131, "Separated pieces": the same with an unspecified, enormous K(q,η).)
[(i): b(1+b′/h) ≤ b+(|S|−b) = |S|; |S|−b ≤ (q−1)b′ gives h ≥ b/(q−1), so τ = 1/(q−1).] For q = 2 Theorem 10 is stronger (gap ≥ |S|/4).
*Idea.* As in Part V, but with two different functions on the two sides of the edge of Σ: on Σ the function Φ = log(Σ|F_k|²)^{1/2}, for which only the longest single length counts (ΛΦ ≤ πb), and off Σ the partial sums G_j = F_1+…+F_j ≈ −(F_{j+1}+…+F_q), for which every gap counts (Λ ≤ −πh). Both agree up to a constant, and they can be glued.
*Used:* (N), (Red) (for q intervals), (BLL) (only for u_Ω ≤ |Ω|/2); Steps 1, 2 of Part V. C_q, C(q,η,…): constants depending only on the quantities shown; A_i absolute constants.

**Step A (preparations).** W = |Σ|, t = 1+bW. If bW ≤ A(q,η,τ) use (N); so let bW ≥ A(q,η,τ) ≥ 1, chosen below; η ≤ ¼. By (Red) Σ is a union of N = N(q,η) intervals. S = S_1∪…∪S_q from left to right. f extremal, F = f^ = ΣF_k, F_k = (f1_{S_k})^, ∫_{Σ^c}|F|² = 1, ‖f‖² = e^E, E ≤ C_qt by (N).
r = ηW/(16N), Σ_i = Σ+(−ir,ir), |Σ_i| ≤ (1+η)W for i ≤ 8. For functions G put G(z) := G(z+·) ∈ L²(−r,r), ‖G(z)‖ the norm there. M = max{0, log‖F_k(ξ)‖ : k ≤ q, ξ ∈ clos Σ_3}. As in (2): E ≤ 2M+C(q,η).
**Step B (very distant groups decouple).** Let g_0 = A_1C_q²t²/r. Cut the family S_1,…,S_q at all gaps > g_0 into groups. For a group 𝒢 let F^𝒢 = Σ_{k∈𝒢}F_k. *Claim:* ∫_{ξ−2r}^{ξ+2r}|F^𝒢|² ≤ 4 for ξ ∉ Σ_3.
*Proof.* Take μ ∈ C^∞(ℝ), 0 ≤ μ ≤ 1, μ = 1 on the hull of 𝒢, μ = 0 at distance ≥ g_0 from it, |μ^{(n)}| ≤ (A_2n²/g_0)^n (n ≥ 1). Then F^𝒢 = F∗k, k = μ^, and |2πs|^n|k(s)| ≤ ∫|μ^{(n)}| ≤ 2g_0(A_2n²/g_0)^n; with n ~ (g_0|s|/A_2)^{1/2}: |k(s)| ≤ Ag_0exp(−a(g_0|s|)^{1/2}) for |s| ≥ r.
Split F = F1_{I}+F1_{I^c}, I = (ξ−3r,ξ+3r), I∩Σ = ∅. ‖(F1_I)∗k‖_2 ≤ ‖F1_I‖_2 ≤ 1, and on (ξ−2r,ξ+2r) the other part is ≤ e^{E/2}‖k1_{|s|≥r}‖_2, so its L² norm there is ≤ Ae^{E/2}(g_0r)^{1/2}e^{−a(g_0r)^{1/2}/2} ≤ 1. ∎
Choose the group in which M is attained; drop the F_k that vanish identically; call its intervals again S_1,…,S_p, S_k = [α_k,β_k], p ≤ q, and 𝐅 = F_1+…+F_p. Gaps h_j = α_{j+1}−β_j ≥ h; hull length H ≤ C_q(b+t²/r) ≤ C_qt²/r (since br ≤ t); translate so that the hull lies in [−H,H].
If p = 1, then ‖F_1‖ ≤ 2 off Σ_3 and M ≤ log 2+πb|Σ_3|/2 by Steps 1, 2 of Part V. Let p ≥ 2.
**Step C (three functions).** d_k = centre of S_k, c_j = (β_j+α_{j+1})/2 = centre of the j-th gap, e_c(ξ) = e^{2πicξ}. G_j = F_1+…+F_j, H_j = F_{j+1}+…+F_p, 1 ≤ j ≤ p−1; G_j+H_j = 𝐅.
   Φ = log‖(e_{d_k}F_k)_{k≤p}‖, γ = log‖u‖, χ = log‖w‖, u = (e_{c_j}G_j)_{j<p}, w = (e_{c_j}H_j)_{j<p}   (norms in L²(−r,r;ℂ^p), L²(−r,r;ℂ^{p−1})), Γ = ½(γ+χ).
On ℝ the factors e_c have modulus 1: e^{2Φ} = Σ‖F_k‖², e^{2γ} = Σ‖G_j‖², e^{2χ} = Σ‖H_j‖². These functions are real analytic near ℝ and → −∞ at ±∞. e_{d_k}F_k has spectrum in [−b/2,b/2], e_{c_j}G_j in (−∞,−h_j/2] ⊂ (−∞,−h/2], e_{c_j}H_j in [h/2,∞). By (3) of Part V, on ℝ
   (12)  ΛΦ ≤ πb;      (13)  ∂_yγ ≤ −Λγ−πh,  −∂_yχ ≤ −Λχ−πh.
(14) Γ ≤ Φ+log q on ℝ, because Σ_j‖G_j‖² ≤ Σ_jjΣ_{k≤j}‖F_k‖² ≤ q²e^{2Φ}, and the same for H_j.
**Step D (off Σ).** Let K = C_qt⁴/(ηrh)+4√q+4 with a large C_q; rh ≥ ητbW/(16N), so log K ≤ 4log t+C(q,η,τ). For ξ ∉ Σ_3 with ‖u(ξ)‖ ≥ K:
   (15)  ΛΓ ≤ −π(1−η)h;      (16)  Φ ≤ Γ+2.      For ξ ∉ Σ_3 with ‖u(ξ)‖ < K: (17)  Φ ≤ log K+1, Γ ≤ log K+1.
*Proof.* Off Σ_3: w = −u+g, g = (e_{c_j}𝐅)_j, ‖g‖ ≤ 2√q. (16), (17): F_k = G_k−G_{k−1} (G_0 = 0, G_p = 𝐅) gives Σ‖F_k‖² ≤ 4‖u‖²+8, and |‖w‖−‖u‖| ≤ 2√q. (15): by (13) it is enough to show |∂_yγ−∂_yχ| ≤ 2πηh. As in Step 3 of Part V: ∂_yγ = −Im⟨u′,u⟩/‖u‖², ⟨w′,w⟩ = ⟨u′,u⟩−⟨u′,g⟩+⟨g′,w⟩, hence
|∂_yγ−∂_yχ| ≤ 20√q‖u′‖/‖u‖²+2‖g′‖/‖u‖. (i) ‖𝐅′(ξ)‖ ≤ A(t+Hr)C_q/r (interior estimate, the window of 𝐅 is 2r), so ‖g′‖ ≤ C_q(H+(t+Hr)/r). (ii) ‖u′‖ ≤ C_q(t+Hr)²r^{−1}‖u‖ (Taylor polynomials of degree ≤ C_q(t+Hr) and Markov's inequality; |x−c_j| ≤ 2H on the hull). As Hr ≤ C_qt², both give ≤ C_qt⁴/(rK) ≤ 2πηh. ∎
**Step E (gluing).** Let θ ∈ C^∞(ℝ), 0 ≤ θ ≤ 1, θ = 0 on Σ_3, θ = 1 off Σ_4, |θ′| ≤ A/r, |θ″| ≤ A/r²; then |Λθ| ≤ A_4/r. Put κ = log q+2, λ = log K+κ+2,
   V_0 = max(Φ, Γ−log q+κθ),   V = (V_0−λ)^+,   B′ = {V > 0}∖Σ_4.
*Claim:* (18)  ΛV ≤ πb1_{Σ_4}−π(1−2η)h1_{B′} almost everywhere; hence (19)  |B′| ≤ b|Σ_4|/((1−2η)h).
*Proof.* V is Lipschitz with compact support. If V(ξ) > 0 and V_0(ξ) = X(ξ), X one of the two smooth functions, then V ≥ X−λ on ℝ with equality at ξ, so ΛV(ξ) ≤ ΛX(ξ). If V(ξ) = 0, ΛV(ξ) ≤ 0.
On Σ_3: θ = 0 and (14) give V_0 = Φ: ΛV ≤ πb. Off Σ_3 with ‖u‖ < K: V_0 ≤ log K+3 < λ by (17), so V = 0. Off Σ_3 with ‖u‖ ≥ K: if X = Φ, ΛV ≤ πb (possible only in Σ_4, because off Σ_4 the second function is Γ+2 ≥ Φ by (16)); if X is the second function, ΛV ≤ −π(1−η)h+κA_4/r ≤ −π(1−2η)h by (15),
because κA_4/(rh) ≤ πη if A(q,η,τ) is large. This is (18). ∫_ℝΛV = 0 (Step 4 of Part V) gives (19). ∎
**Step F (conclusion).** Let Ω be a finite union of open intervals with Σ_4∪{V ≥ 1} ⊂ Ω ⊂ Σ_4∪{V > 0}. |Ω| ≤ |Σ_4|(1+b/((1−2η)h)), and Φ ≤ V_0 ≤ λ+1 off Ω. Let S_m be the longest interval of the group, b_1 ≤ b its length, b_2 ≤ b′ the second length, v = log‖(e_{d_k}F_k)_{k≠m}‖. By (3), Λv ≤ πb_2, and v ≤ Φ. The maximum principle (4) on Ω gives
   (20)  v ≤ λ+1+πb_2u_Ω on ℝ.
Off Σ_4: ‖F_m‖ ≤ ‖𝐅‖+Σ_{k≠m}‖F_k‖ ≤ 2+√q e^v, so φ_m := log‖F_m‖ ≤ λ+1+log(4q)+πb_2u_Ω there; and Λφ_m ≤ πb_1. The maximum principle on Σ_4 (where Λ(u_Ω−u_{Σ_4}) = 0) gives
   (21)  φ_m ≤ λ+1+log(4q)+πb_1u_{Σ_4}+πb_2(u_Ω−u_{Σ_4}) on ℝ.
With u_{Σ_4} ≤ |Σ_4|/2, u_Ω ≤ |Ω|/2, b_1 ≥ b_2: M ≤ λ+C_q+½π(b_1−b_2)|Σ_4|+½πb_2|Ω| ≤ λ+C_q+½π|Σ_4|·b(1+b′/((1−2η)h)). Hence E ≤ 2M+C(q,η) ≤ π(1+Aη)b(1+b′/h)W+8log t+C(q,η,τ). ∎

**Remarks.** (a) The number of intervals enters only through the constant (N(q,η), log q). (b) *Not covered:* gaps shorter than bb′/(|S|−b); an unbounded number of pieces. (c) A tiny interval inside a gap makes h small in the theorem, although its influence should be small; a version with weights is not worked out.

## PART VII. Very short gaps, against an ARBITRARY set: the exponent is π
**Theorem 12 [proved].** For q ≥ 2 and s_0 ∈ (0,1] there is h_0 = h_0(q,s_0) > 0 with the following property. Let S be a union of q intervals, each of length ≥ s_0|S|, whose gaps all have length ≤ h_0|S|. Then C(S,Σ) ≤ C(q,s_0,η)e^{(π+η)|S||Σ|} for every η ∈ (0,1] and EVERY measurable Σ with |Σ| < ∞. The same with S and Σ exchanged.
*Two intervals.* For a fixed ratio of the lengths the exponent π is therefore proved for all gaps ≤ h_0|S| and for all gaps ≥ |S|/4 (Theorem 10). What remains is a compact range of gaps (and ratios l_1/l_2 → 0 with short gaps, where h_0 → 0).
*Idea.* The hull of S has length H = |S|(1+O(h)); this gives the exponent π(1+O(h)), and it is attained only if Σ is an interval up to O(h^{1/4}). For Σ = interval, on the other hand, a hole of S of length h inside costs c/log(1/h) ≫ h^{1/4}.
*Used:* (N), (Red), Steps 1, 2 of Part V, conformal maps onto comb domains.

**Step 1 (stability of max u_Σ ≤ |Σ|/2).** *Lemma S.* Let Σ be a finite union of bounded open intervals, |Σ| = 1, 0 < a ≤ 1/16, max u_Σ ≥ (1−a)/2. Then there is an interval J with |J| ≤ 1+3a^{1/4} and u_Σ ≤ 2.5a^{1/4} on Σ∖J.
*Proof.* M_Σ(z) = |y|+P_{|y|}[u_Σ] is the imaginary part in ℂ_+ of a conformal map θ of ℂ_+ onto ℍ minus the vertical slits s_j = {t_j+iη : 0 < η ≤ H_j}, θ(z) = z+O(1/z) (normalized); the two sides of s_j correspond to the component Σ_j, H_j = max_{Σ_j}u_Σ, and on ℝ∖Σ
θ is real, θ′ = 1−Λu_Σ = 1+π^{−1}∫u_Σ(t)(ξ−t)^{−2}dt ≥ 1. Let s_0 be a longest slit, H = H_0 = max u_Σ. For θ ∈ ℍ∖s_0 let b(θ) be the harmonic measure of ℝ in ℍ∖s_0.
(22) *Identity:* |Σ|−2H = ∫_{Σ∖Σ_0}b(θ(ξ))dξ. Indeed β(z) = 1−b(θ(z)) is bounded and harmonic in ℂ_+, with boundary values 1 on Σ_0, 0 on ℝ∖Σ, 1−b(θ(ξ)) on Σ∖Σ_0. So yβ(iy) → π^{−1}∫_ℝβ(ξ)dξ. The map w = ((θ−t_0)²+H²)^{1/2} sends ℍ∖s_0 to ℍ and s_0 to [−H,H], so 1−b(θ) = π^{−1}·(angle under which [−H,H] is seen from w), and yβ(iy) → 2H/π.
(23) b(θ) ≥ ¼min(1,|τ|/H) for θ = t_0+τ+iη, 0 < η ≤ H. Let τ > 0, w = x+iϑ: x²−ϑ² = τ²−η²+H², xϑ = τη. πb is the sum of the two angles at −H and H in the triangle (−H,H,w). If x ≥ H, b ≥ ½. If x < H, then ϑ ≥ τη/H, H−x ≤ (H²−x²)/H ≤ η²/H, so πb ≥ arctan(ϑ/(H−x)) ≥ arctan(τ/η) ≥ arctan(τ/H).
By (22), (23) and H ≤ ½ the components with |t_j−t_0| ≥ √a have total measure ≤ a/(√a/2) = 2√a. The other ones are consecutive; let J_1 be the smallest interval that contains them. The gaps of Σ in J_1 are mapped by θ into (t_0−√a,t_0+√a), and θ′ ≥ 1; so |J_1∖Σ| ≤ 2√a, |J_1| ≤ 1+2√a, |Σ∖J_1| ≤ 2√a.
Let J be the ε-neighbourhood of J_1, ε = a^{1/4}; |J| ≤ 1+3a^{1/4}. Let p ∈ Σ∖J, N = Σ∩(p−ε,p+ε) ⊂ Σ∖J_1, T = exit time of the Cauchy process X from N, X_0 = p. ET ≤ |N|/2 ≤ √a. If X_T is in (p−ε,p+ε), then X_T ∉ Σ. So u_Σ(p) ≤ ET+½P(|X_T−p| ≥ ε).
The expected number of jumps of size ≥ ε/4 up to T is ≤ (8/πε)ET; the sum of the smaller jumps is a martingale with second moment (ε/2π)ET. So P(|X_T−p| ≥ ε) ≤ (8/π+1/(2π))ET/ε ≤ 3√a/ε, and u_Σ(p) ≤ √a+1.5√a/ε ≤ 2.5a^{1/4}. ∎

**Step 2 (a hole inside costs 1/log).** *Lemma G.* Let S be a finite union of bounded open intervals, |S| ≤ 2, with a gap of length g whose two neighbours have length ≥ s, 0 < s ≤ 1, g ≤ 2se^{−10/s}. Then 2max u_S ≤ |S|−s²/(4log(s/g)).
*Proof.* Use θ, M = M_S as in Step 1. Let x_0 be the centre of the gap, m(ρ) the mean of M over |z−x_0| = ρ. For g/2 < ρ < s+g/2 the disc meets ℝ∖S only in the gap, so ρm′(ρ) = (2π)^{−1}·2∫_{gap}θ′dx = τ_g/π, where τ_g is the length of the θ-image of the gap. Hence m(s) = m(g)+(τ_g/π)log(s/g).
m(s) ≥ 2s/π, as M ≥ |y|. With ϱ(z) = (2/g)|ζ+(ζ²−g²/4)^{1/2}|, ζ = z−x_0, log ϱ is harmonic off the gap, 0 on it, ≥ log(2s/g) on |ζ| = s, ≤ log(2+√5) on |ζ| = g; and M ≤ |y|+|S|/2 ≤ 1+s on |ζ| = s. So m(g) ≤ 1.45(1+s)/log(2s/g) by the maximum principle, and g ≤ 2se^{−10/s} gives τ_g ≥ s/log(s/g).
One neighbour of the gap, S_*, lies on the other side of the gap than the component with the longest slit; so its slit has the distance ≥ τ_g from s_0, and by (22), (23) (they do not need |Σ| = 1) |S|−2max u_S ≥ |S_*|·¼min(1,τ_g/max u_S) ≥ s²/(4log(s/g)). ∎

**Step 3 (proof of the theorem).** Let |S| = 1, W = |Σ|, h = the largest gap, H = |conv S| ≤ 1+(q−1)h. If (q−1)h ≤ η/π, the theorem for one interval applied to conv S is enough. So let η/(πq) ≤ h ≤ h_0. We may assume W ≥ 1 (else (N)) and, by (Red), that Σ is a union of N = N(q,η) intervals.
r = ηW/(4N), Σ′ = Σ+(−2r,2r), W′ = |Σ′| ≤ (1+η)W, f extremal, F = f^, ∫_{Σ^c}|F|² = 1, ‖f‖² = e^E, φ(ξ) = log‖F(ξ+·)‖_{L²(−r,r)}. φ ≤ 0 off Σ′ and Λφ ≤ πH by (3), so φ ≤ πHu_{Σ′} on ℝ by (4), and E ≤ 2πH max u_{Σ′}+C(q,η).
(i) If 2max u_{Σ′} ≤ W′/H, then E ≤ πW′+C(q,η). (ii) Otherwise 2max u_{Σ′} > (1−a)W′ with a = (q−1)h ≤ 1/16. By Lemma S (scaled) there is an interval J with |J| ≤ (1+3a^{1/4})W′, u_{Σ′} ≤ 2.5a^{1/4}W′ on Σ′∖J. So ∫_{Σ∖J}|F|² ≤ C(q,η)exp(5πHa^{1/4}W′).
Let g_J be the function with g_J^ = F1_J. As f = 0 off S, g_J = −(F1_{J^c})ˇ there, so ∫_{S^c}|g_J|² ≤ ∫_{J^c}|F|² ≤ 1+∫_{Σ∖J}|F|². By definition of E(S,J): ∫_J|F|² = ‖g_J‖² ≤ e^{E(S,J)}∫_{S^c}|g_J|². Hence
   (24)  E ≤ E(S,J)+5πHa^{1/4}W′+C(q,η).
J is an interval: for g with spectrum in J and ∫_{S^c}|g|² ≤ 1, log‖g(x+·)‖_{L²(−ρ,ρ)} ≤ π|J|u_{S_ρ}(x), S_ρ = S+(−ρ,ρ) (the same argument in the variable x). With ρ = h/8: E(S,J) ≤ 2π|J|max u_{S_ρ}+log(2+q+4/h).
S_ρ has a gap of length ¾h between two components of length ≥ s_0, and |S_ρ| ≤ 1+qh/4 ≤ 2. By Lemma G: 2max u_{S_ρ} ≤ 1+qh/4−s_0²/(4log(2s_0/h)). Altogether
   E ≤ πW′(1+10(qh)^{1/4}−s_0²/(4log(2s_0/h)))+C(q,s_0,η) ≤ πW′+C(q,s_0,η),
if h_0(q,s_0) is so small that 10(qh)^{1/4} ≤ s_0²/(4log(2s_0/h)) and the conditions of the Lemmas hold for h ≤ h_0. ∎

**Remarks.** (a) The proof gives a criterion for every finite union S: with |S| = 1, ε = |conv S|−1, the exponent is π if the exponent of S against intervals is ≤ π(1−10ε^{1/4}), i.e. 2max u_S ≤ 1−10ε^{1/4}. (b) (22) is an exact formula for the defect in max u_Σ ≤ |Σ|/2.
(c) For l_1/l_2 → 0 the slack in Lemma G is only of order l_1; there short gaps are open (see the notes in PROGRESS.md: line system, disc strategy, double scaling).

## PART VIII. Two intervals of comparable lengths at EVERY distance, against an ARBITRARY set: the exponent is π
**Theorem 13 [proved; four elliptic integrals are evaluated numerically, margins ≥ 8 %].** Let S be contained in the union of two disjoint intervals of lengths l_1 ≤ l_2 ≤ 3l_1, at ANY distance. Then C(S,Σ) ≤ C_ηe^{(π+η)(l_1+l_2)|Σ|} for every η ∈ (0,1] and EVERY measurable Σ with |Σ| < ∞. The same with S and Σ exchanged.
So for two intervals of comparable lengths the question of the sheet ("open already for two intervals whose distance is comparable to their lengths, with an arbitrary set") is answered: the exponent is π.
**Theorem 10(c) [proved].** In Theorem 10, for all l_1 ≤ l_2 and h: exponent ≤ π·max{r(h/L), l_2/L−¼+½r(h/L)}, r(t) = ((1+2t)/π)log cot(πt/(2(1+2t))); r is decreasing, r(0.0366) = 0.9995. So the exponent is π if l_2 ≤ ¾L and h ≥ 0.0366L; with the hull bound 1+h/L: exponent ≤ 1.1204π = 3.52 for all l_1, l_2, h.
*Plan.* Gaps h ≥ 0.0366L: Theorem 10(c) (optimal stopping bound for the ghost). Gaps h ≤ 0.0366L: as in Part VII, with explicit constants. S = S_1∪S_2 and L = l_1+l_2 = 1 from now on.

**Part 1 (Theorem 10(c)).** Notation of Part V. A = π/2, C = π(1−η)h, Ω = Σ′∪{V > 0} (finite union of intervals), Y = ∫_ΩG_Ω(·,t)(A1_{Σ′}−C1_{Ω∖Σ′})(t)dt. By (9), V = G_Ω(ΛV) ≤ Y.
*Lemma R.* Y ≤ Z := (πW′/2)·r((1−η)h).
*Proof.* Let X be the Cauchy process, P_δ its semigroup, ϱ = (A+C)1_{Σ′}−C, ϱ* = (A+C)1_{(−W′/2,W′/2)}−C. Y(ξ) = E_ξ∫_0^{τ_Ω}ϱ(X_s)ds is the limit for δ → 0 of Y_δ = 1_Ω(δϱ+P_δY_δ) (X leaves Ω by a jump into the interior of the complement). Y_δ = lim f_k, f_0 = 0, f_{k+1} = 1_Ω(δϱ+P_δf_k) ≤ F_{k+1}, F_0 = 0, F_{k+1} = (δϱ+P_δF_k)^+.
For g symmetric decreasing write f ≺ g if ∫_Ef ≤ ∫_{−|E|/2}^{|E|/2}g for all E. This relation is preserved by P_δ (Riesz), by sums, by subtracting constants and by f ↦ f^+; and ϱ ≺ ϱ*. So F_k ≺ G_k, G_0 = 0, G_{k+1} = (δϱ*+P_δG_k)^+, and sup F_k ≤ G_k(0). G_k increases with k; {G_{k+1} > 0} = (−ρ,ρ), and ∫G_{k+1} ≤ δ∫_{−ρ}^ρϱ*+∫G_k gives ρ ≤ (A+C)W′/(2C).
So G_k ↑ G < ∞, G = 1_{(−ρ_δ,ρ_δ)}(δϱ*+P_δG), and for δ → 0 (subsequence ρ_δ → R): limsup G(0) ≤ sup_RΨ(R), Ψ(R) = E_0∫_0^{τ_{(−R,R)}}ϱ*(X_s)ds = (A+C)(2/π)(β arccosh(R/β)+R arcsin(β/R))−CR, β = W′/2 (see (5)). Ψ′ = 0 for β/R = sin φ, φ = πC/(2(A+C)), and there Ψ = (W′/π)(A+C)log cot(φ/2) = Z. ∎
(As a maximum over R of functions that decrease in C, r is decreasing.) Now Step 7 of Part V. Case (β): 2M ≤ 2V(ξ_0)+2log K+4 ≤ 2Z+2log K+4. Case (α): off Σ′, ψ ≤ log(2+2‖𝐟_1‖) ≤ V+log K+4 (Step 5), and Λψ ≤ 2πl_2; so with P[·] = E_ξ[·(X at the exit from Σ′)]:
ψ ≤ log K+4+2πl_2u_{Σ′}+P[V] on Σ′. P[V] ≤ P[Y] = Y−Au_{Σ′} ≤ Z−(π/2)u_{Σ′} (strong Markov property). Hence 2M ≤ log 2+ψ(ξ_0) ≤ log K+5+π(2l_2−½)u_{Σ′}(ξ_0)+Z ≤ log K+5+πW′(l_2−¼)+Z. As E ≤ 2M+C_η, Theorem 10(c) follows (r is Lipschitz for h ≥ t_0; h → (1−η)h).
1+h = ¾+½r(h) for h = 0.12014; since l_2 ≤ 1 and r(h) ≤ 1.12 there, this gives the bound 1.1204. ∎ For l_2 ≤ ¾ both terms are ≤ 1 if r ≤ 1. So Theorem 13 is proved for h ≥ 0.0366.

**Part 2, Step 1 (monotonicity).** σ(l_1,h) := 1−2max u_S for S = (−l_1,0)∪(h,h+1−l_1). *Claim:* σ increases with h; for fixed h, σ(l_1,h) increases with l_1 ∈ (0,½]. So σ(l_1,h) ≥ σ_*(h′) := σ(¼,h′) for l_1 ∈ [¼,½], h ≥ h′.
*Proof.* Polarization: for c ∈ ℝ let x* = 2c−x, S^P = {x ≥ c : x ∈ S or x* ∈ S}∪{x < c : x ∈ S and x* ∈ S}. Then max u_S ≤ max u_{S^P}: let a(z) = M_S(z), b(z) = M_S(2c−z̄), p(z) = M_{S^P}(z), p̂(z) = M_{S^P}(2c−z̄) for Re z ≥ c (M subharmonic on ℂ, harmonic off ℝ∖S), α = sup(max(a,b)−p), β = sup(a+b−p−p̂) (both ≥ 0, limits 0 at ∞).
max(a,b)−p is subharmonic in {Re z > c} except at real x with x, x* ∉ S, where it is 0; on Re z = c it is ½(a+b−p−p̂). So α ≤ β/2. a+b−p−p̂ is symmetric in Re z = c and subharmonic except where it is 0 or (exactly one of x, x* in S; then p̂ = min(a,b) = 0) equal to max(a,b)−p. So β ≤ α. Hence α = β = 0.
With 2c = (h−h′)−l_1 polarization moves (−l_1,0) to the right by h−h′ < h; with 2c = l+l′+h, l < l′ ≤ ½, it moves the gap of (0,1+h) from (l′,l′+h) to (l,l+h). ∎
**Step 2 (explicit form of Lemma S).** For σ ∈ (0,1), 0 < v < σ/(2(1+h)) put g = (σ−2(1+h)v)/(2(1−σ)), H_0 = 1/(2(1+h)), G_0 = H_0+g,
   D(v,σ,h) = 2v(1−(1+2g)^{−2})^{1/2}·[1−π^{−1}arctan( v(g(2H_0+g))^{1/2}/((G_0−v²/G_0)(g−v²/G_0)) )].
*Lemma S′.* Let g > v²/G_0, g(2H_0+g) > v² and D(v,σ,h) ≥ h/(1+h). Let Σ be a finite union of bounded open intervals, |Σ| = 1, 2max u_Σ > 1/(1+h). Then there is an interval J with (1−σ)|J|+2(1+h)sup_{Σ∖J}u_Σ ≤ 1.
*Proof.* Notation of Lemma S; H = max u_Σ ∈ (H_0,½]. Let J be the smallest interval that contains all components with slit length H_j > v (among them Σ_0). u_Σ ≤ v on Σ∖J, |J| ≤ 1+g_R+g_L, g_R, g_L = total lengths of the gaps of Σ in J to the right and to the left of Σ_0. If the claim fails, one of them, say g_R, is > g.
Let s_j be the last slit with H_j > v on the right, τ = t_j−t_0. Let Y = Im z(θ) on 𝒟 = θ(ℂ_+) and Y_1 = Im((θ−t_0)²+H²)^{1/2} on ℍ∖s_0 ⊃ 𝒟. Y ≤ Y_1, so on the base line dξ = ∂_ηY dt ≤ ∂_ηY_1dt, and g_R ≤ ∫_0^τx(x²+H²)^{−1/2}dx = (τ²+H²)^{1/2}−H. So τ > τ_* := ((H+g)²−H²)^{1/2} > v.
Let 𝒟_j = ℍ∖(s_0∪s), s = {t_j+iη : 0 < η ≤ v} ⊂ s_j, and let m_0, m be the lengths that correspond to s_0, s under the normalized conformal map 𝒟_j → ℂ_+. As |Σ| = ∫_ℝ(1−∂_ηY)dt and 𝒟 ⊂ 𝒟_j, 1 = |Σ| ≥ m_0+m. By (22) for 𝒟_j: m_0+m−2H ≥ m·min_sb. So 1−2H ≥ m·min_sb.
(i) m ≥ 2ϑ, ϑ = Im((τ+iv)²+H²)^{1/2}: the map w = ((θ−t_0)²+H²)^{1/2} sends s to a curve γ that starts on ℝ and contains a point of height ϑ. γ∪γ̄ is connected, its complement is mapped conformally (derivative 1 at ∞) onto the complement of a segment of length m; so m/4 = cap(γ∪γ̄) ≥ diam/4 ≥ ϑ/2. And ϑ = τv/x with x² = τ²+H²−v²+ϑ² ≤ τ²+H², so ϑ ≥ vτ(τ²+H²)^{−1/2}.
(ii) On s: w = x+iϑ′, x² ≥ x_*² := τ²+H²−v² > H², ϑ′ ≤ τv/x_*, so [−H,H] is seen from w under an angle ≤ arctan(τv/(x_*(x_*−H))), and b ≥ 1−π^{−1}arctan(τv/(x_*(x_*−H))). For τ ≥ v the function x_*(x_*−H)/τ increases with τ [its derivative has the sign of τ²−c+Hc/x_*, c = H²−v², and c(1−H/x_*) ≤ c(τ²−v²)/(2H²) ≤ τ²/2].
So both bounds are smallest at τ = τ_*, where τ²+H² = G², G = H+g, x_* ≥ G−v²/G, x_*−H ≥ g−v²/G. Finally H/G ≤ (1+2g)^{−1}, and (G−v²/G)(g−v²/G)/(g(2G−g))^{1/2} increases with G, so H may be replaced by H_0 in the bracket. Together h/(1+h) > 1−2H ≥ D(v,σ,h), a contradiction. ∎
**Step 3 (σ is large enough).** *Claim:* for l_1 ∈ [¼,½] and 0 < h ≤ 0.0366 there is v with D(v,σ,h) > h/(1+h), σ = σ(l_1,h); the ratio of the two sides is ≥ 1.08.
D increases with σ and decreases with h (g increases with σ, decreases with h). So by Step 1 it is enough to check for the intervals (h_−,h_+] the value D(v,s,h_+) with one s ≤ σ_*(h_−):

| (h_−,h_+] | σ_*(h_−) | s | v | D(v,s,h_+) | h_+/(1+h_+) |
|---|---|---|---|---|---|
| (0.03, 0.0366] | 0.193142 | 0.193 | 0.055 | 0.03825 | 0.03531 |
| (0.02, 0.03] | 0.183878 | 0.183 | 0.053 | 0.03557 | 0.02913 |
| (0.008, 0.02] | 0.164053 | 0.164 | 0.048 | 0.03055 | 0.01961 |
| (0.0002, 0.008] | 0.108846 | 0.108 | 0.032 | 0.01677 | 0.00794 |

[σ_*(h) = 1−2max_jH_j, H_j = |∫_{a_j}^{x_j}θ′dx| over the two components (a_j,b_j) of (−¼,0)∪(h,h+¾), θ′(x) = (x−x_1)(x−x_2)∏|x−e|^{−1/2} (e = the four end points), x_1, x_2 determined by ∫_{a_j}^{b_j}θ′dx = 0. Computed with 30 digits and again with a second quadrature; code_B/thm13b.py, thm13c.py.]
For h ≤ 0.0002 a crude bound suffices. (22) and b ≥ π^{−1}arctan(τ/H) (proof of (23)) give σ ≥ (4π)^{−1}arctan(2τ_h), τ_h = the length of the θ-image of the gap, as each component has length ≥ ¼. *τ_h ≥ 1/(2log(1.025/h)):* let D_0 be the disc of radius R_0 = ¼+h/2 around the centre of the gap (D_0∩(ℝ∖S) = gap), e the arcsine
distribution of the gap, Q the Green potential of e in D_0 (ΔQ = −2πe). M_S = 0 on the gap and ΔM_S = 2θ′dx there; Green's formula gives ∫_{gap}Q·2θ′dx = 2π∫M_Sdê, ê = balayage of e onto ∂D_0. Q ≤ log(4R_0(1+4h²)/h) ≤ log(1.025/h) on the gap, M_S ≥ |y|, and ∫|y|dê ≥ (2R_0/π)(1−h²/(2R_0²)) ≥ 1/(2π) [FIX B-3b: 4h² for h², 2R_0² for 4R_0²; the constant 1.025 covers both].
So σ ≥ σ_0(h) := (4π)^{−1}arctan(1/log(1.025/h)). With v = σ_0/4: g ≥ σ_0/4 and D(v,σ,h) ≥ 0.48σ_0^{3/2} [FIX B-3e: verified in ball arithmetic by the hostile auditor for 10^{−9} ≤ σ ≤ .0094, h ≤ 2·10^{−4}; the quotient tends to ½ for σ → 0], which is 4.2·10^{−4} for h = 2·10^{−4}, and σ_0^{3/2}/h decreases in h. ∎
**Step 4 (conclusion for h ≤ 0.0366).** If h ≤ η/π, use the theorem for one interval for conv S. Let η/π ≤ h ≤ 0.0366. As in Step 3 of Part VII with H_S = 1+h: φ ≤ π(1+h)u_{Σ′}; if 2max u_{Σ′} ≤ W′/(1+h), then E ≤ πW′+C_η. Otherwise (Red), Lemma S′ (scaled by W′) and (24) give an interval J with
E ≤ E(S,J)+2π(1+h)sup_{Σ′∖J}u_{Σ′}+C_η ≤ π|J|·2max u_{S_ρ}+2π(1+h)sup_{Σ′∖J}u_{Σ′}+C_{η,ρ}. By continuity 2max u_{S_ρ} ≤ 1−σ(l_1,h)+ε(ρ) with ε(ρ) → 0 uniformly for l_1 ∈ [¼,½], h ∈ [η/π,0.0366]; the inequalities of Step 3 are strict with a margin, so for ρ = ρ(η) Lemma S′ applies with σ = σ(l_1,h)−ε(ρ). Hence E ≤ πW′+C_η. ∎

**Remarks.** (a) For l_1 < l_2/3 the exponent π is proved for h ≥ h_1(l_1/l_2)L (Theorem 10(c): r(h/L) ≤ 5/2−2l_2/L; always for h ≥ L/4) and for h ≤ h_0(l_1/l_2)L (Theorem 12); in between ≤ 1.1204π. (b) The number 1/3 comes from l_2−¼+½r ≤ 1 with r ≤ 1; at the critical gap 0.0366 Part 2 has 8 % to spare.
(c) Only here (table) numbers are used; everything else is analytic.

## PART IX. Lengths ≤ b, gaps ≥ h: the SHARP exponent for any number of intervals; finite combs for every gap
κ(b,h) := 2(b+h)·log cot(πh/(4(b+h))) = πbΘ(h/b), Θ(t) = (2/π)(1+t)log cot(πt/(4(1+t))). Θ is decreasing, Θ(1) = 1.1222, Θ(t) = 1+π²/(24(1+t)²)+O(t^{−4}) for t → ∞, Θ(t) = (2/π)log(4/(πt))+o(1) for t → 0.

**Theorem 14 [proved; sharp].** (a) Let q ≥ 2, η, τ ∈ (0,1]. Let S be contained in the union of q intervals of lengths ≤ b with mutual distances ≥ h ≥ τb. Then C(S,Σ) ≤ C(q,η,τ)e^{(1+η)κ(b,h)|Σ|} for EVERY measurable Σ with |Σ| < ∞. The same with S and Σ exchanged.
(b) For given b, h the number κ(b,h) is the smallest one for which (a) holds for all q [FIX B-2]: if S_m = ∪_{|j|≤m}[jP−b/2,jP+b/2], P = b+h, and ε > 0, then for m ≥ m(ε,h/b) and all long intervals I: −log(1−‖P_{S_m}P_I‖²) ≥ (1−ε)κ(b,h)|I|−C(m,ε,b,h)−log|I|.
[FIX B-4, credit: For Σ an interval and S the infinite comb the number κ(b,h) is known. Reznikov (2010), Theorem 2.3, reduces this case to the smallest eigenvalue of the Toeplitz matrix with the symbol 1_{arc}, and Slepian (Bell Syst. Tech. J. 57 (1978), 1371–1430) has its asymptotics 1−λ_0(N,W) ~ e^{−γN} up to powers of N, γ = log(1+2√α/(√2−√α)), α = 1−cos 2πW. For W = ½−h/(2P) this is γ = 2 log cot(πh/(4P)), and N = P|I| gives κ(b,h)|I|. New is (a): no set Σ does better than an interval.]
*Corollary.* The exponent is π for |S||Σ| as soon as Θ(h/b) ≤ |S|/b (b = longest interval, h = smallest gap). For q intervals of equal length b: gaps ≥ t_qb are enough, Θ(t_q) = q: t_2 = 0.0731, t_3 = 0.0123, t_4 = 0.00243, t_5 = 0.000497, t_q ~ (4/π)e^{−πq/2}.
[Theorem 11 (exponent πb(1+b′/h)) is better only if the second length b′ is much smaller than b.]
*Proof of (a).* Steps A–E of Part VI are used without change. By (18), ΛV ≤ A1_{Σ_4}−C1_{{V>0}∖Σ_4} a.e. with A = πb, C = π(1−2η)h. [FIX B-1: Off Σ_4 we have V = (Γ+2−λ)^+: if ‖u‖ ≥ K, then V_0 = Γ+2 by (16); if ‖u‖ < K, then V = 0 and Γ+2 ≤ log K+3 < λ by (17). Γ is real analytic and tends to −∞ at ±∞, so {V > 0}∖Σ_4 has finitely many components, and Ω := {V > 0}∪Σ_4 is a finite union of open intervals. V is Lipschitz, vanishes off Ω, and ΛV ≤ A1_{Σ_4}−C1_{Ω∖Σ_4} a.e. by (18). Hence V = G_Ω(ΛV) ≤ Y := ∫_ΩG_Ω(·,t)(A1_{Σ_4}−C1_{Ω∖Σ_4})(t)dt.]
Lemma R (Part VIII; its proof is for arbitrary A, C > 0) gives Y ≤ (|Σ_4|/π)(A+C)log cot(πC/(4(A+C))) = ½κ(b,(1−2η)h)|Σ_4|. So V ≤ ½κ(b,(1−2η)h)|Σ_4| on ℝ. As log‖F_k‖ ≤ Φ ≤ V_0 ≤ V+λ, M ≤ ½κ(b,(1−2η)h)|Σ_4|+λ and E ≤ 2M+C(q,η) ≤ (1+C_τη)κ(b,h)|Σ|+8log t+C(q,η,τ). ∎
*Proof of (b).* Let κ_0 = log cot(πh/(4P)), s(x) = cos(πx/P)/sin(πh/(2P)), so s(0) = cosh κ_0, |s| ≤ cosh κ_0, and |s| ≤ 1 on all intervals [jP+b/2,(j+1)P−b/2]. T_n(s(x)) (Chebyshev polynomial) has frequencies in [−n/(2P),n/(2P)]. φ(x) = (sin(πεx/P)/(πεx/P))^n has its spectrum in [−εn/(2P),εn/(2P)].
f = T_n(s)φ has spectrum in an interval I of length (1+ε)n/P. |f| ≤ 1 on the gaps of S_m; for |x| ≥ mP: |f| ≤ e^{nκ_0}(P/(πε|x|))^n ≤ (mP/|x|)^n if πεm ≥ e^{κ_0}. So ∫_{ℝ∖S_m}|f|² ≤ C(m,b,h). |f(0)| ≥ ½e^{nκ_0}, |f| ≤ e^{nκ_0}, and Bernstein's inequality gives ‖f‖² ≥ ce^{2nκ_0}/|I|. As 2nκ_0 = 2Pκ_0|I|/(1+ε) = κ(b,h)|I|/(1+ε), (b) follows. ∎

**Theorem 15 [proved; numerical values of two elliptic integrals].** Let S be a finite comb: q intervals of equal length b with equal gaps h, q ≥ 2, h > 0 arbitrary. Then C(S,Σ) ≤ C(q,η)e^{(π+η)|S||Σ|} for every η ∈ (0,1] and EVERY measurable Σ with |Σ| < ∞. The same with S and Σ exchanged.
*Proof.* q = 2: Theorem 13. Let q ≥ 3, |S| = 1, b = 1/q. If h ≥ t_qb: Theorem 14. Let h ≤ t_q/q (≤ 0.0041) and e = (q−1)h; |conv S| = 1+e, e ≤ 0.0082. We use Part VIII, Part 2, with the hull excess e in the place of h: Lemma S′ (where h is only the excess 1/(1+h)) and Step 4. So it is enough to find v with D(v,σ,e) > e/(1+e), σ = 1−2max u_S.
Let S′ = conv S minus the ⌊q/2⌋-th gap; S ⊂ S′, |S′| = 1+(q−2)h, both parts of S′ have length > |S′|/4. By Step 1 of Part 2: σ ≥ σ_*(h/|S′|)−(q−2)h.
• h/|S′| ≥ 2·10^{−4} (then q ≤ 4): σ ≥ 0.1088−0.0042 ≥ 0.104, and D(0.031,0.104,0.0083) = 0.01587 > 0.0083.
• 10^{−6} ≤ h/|S′| ≤ 2·10^{−4}: h ≤ t_qb means q ≤ Θ(h/b) = Θ(qh), so q ≤ 0.65log(1.3/(qh)) ≤ log(1/h) and e ≤ h log(1/h) ≤ 0.0018; σ_*(10^{−6}) = 0.07218…, σ ≥ 0.070, and D(0.02,0.066,0.0018) = 0.00823 > 0.0018.
• h/|S′| ≤ 10^{−6}: σ ≥ σ_0(h)−h log(1/h) by Step 3 of Part 2 [FIX B-3c: applied to S′, whose components have lengths ≥ ¼, so R_0 ≥ ¼; |S′| ≤ 1+h log(1/h) changes the value by less than 10^{−8}, far inside the reserve], and D ≥ 0.48(σ_0(h)−h log(1/h))^{3/2} (≥ 2·10^{−4} for h = 10^{−6}) exceeds h log(1/h) (= 1.4·10^{−5} for h = 10^{−6}); the quotient increases when h decreases. ∎

**Remarks.** (a) Θ(h/b) with b = longest interval is the exact answer to the extremal problem "lengths ≤ b, gaps ≥ h"; so on the side of S no better bound exists that uses only b and h. A further gain must use the total length |S| (Theorems 10, 13) or the individual lengths. (b) For S one interval cut into q pieces by very short gaps κ(b,h) > π|S|; there the hull is better. (c) *Open:* sets with gaps of very different size; all statements uniform in q.

## PART X. Every component of S has length ≥ |S|/4: the exponent is π for ALL gaps
**Theorem 16 [proved; uses Theorems 10(c), 13, 14, Lemma S′ and a table of numerical values with margin ≥ 5 %].** Let S be a finite union of disjoint intervals, each of length ≥ |S|/4 (so at most four of them), with ARBITRARY gaps. Then C(S,Σ) ≤ C_ηe^{(π+η)|S||Σ|} for every η ∈ (0,1] and EVERY measurable Σ with |Σ| < ∞; C_η depends only on η. The same with S and Σ exchanged.
(Two intervals: this is Theorem 13. New: three intervals with lengths in [|S|/4,|S|/2], in particular three equal intervals, and four equal intervals, with gaps of very different size.)

Let |S| = 1, let q be the number of components. q = 1 is the theorem for one interval, q = 2 Theorem 13. Let q = 3 or 4. The gaps, ordered by size: g_1 ≤ γ ≤ δ if q = 4, and γ ≤ δ, g_1 := 0 if q = 3 (their positions are arbitrary). τ := 0.00062, e := g_1+γ+δ = |conv S|−1.

**Step 1 (two lemmas on max u_S).** *Lemma C.* Let S, S_2 be finite unions of intervals, T : S → S_2 bijective up to end points, a translation on each component of S, |Tx−Ty| ≤ |x−y|. Then u_S ≤ u_{S_2}∘T on S. (Also in the text of Constructor A.)
*Proof.* Let v = u_{S_2}∘T on S, v = 0 off S. For x in the interior of S
 πΛv(x) = lim_{ε→0}[2v(x)/ε−∫_{S,|x−y|>ε}v(y)(x−y)^{−2}dy] ≥ lim_{ε→0}[2v(x)/ε−∫_{S,|x−y|>ε}v(y)(Tx−Ty)^{−2}dy] = πΛu_{S_2}(Tx) = π,
because |Tx−Ty| = |x−y| for y in the component of x. So Λ(v−u_S) ≥ 0 on S, v−u_S = 0 off S, and v ≥ u_S by the maximum principle. ∎
For 0 < λ ≤ ¼ let S(λ;α,β) be the set with the components (from left to right) of lengths λ, 1−2λ, λ and the gaps α, β.
*Lemma P.* If S has three components of lengths l_1, l_2, l_3 ≥ λ, l_1+l_2+l_3 = 1, and the gaps α (left), β (right), then max u_S ≤ max u_{S(λ;α,β)}.
*Proof.* Let S = (0,H) without A = [l_1,l_1+α] and B = [b,b+β], b = l_1+α+l_2, and l_1 > λ. Polarize as in Part VIII, Part 2, Step 1, with 2c = λ+l_1+α, x* = 2c−x (max u_S ≤ max u_{S^P}). A* = [λ,λ+α]. For x ∈ B and for x ≥ H we have x* ≤ 2c−b = λ−l_2 ≤ 0, so x* ∉ S, and B stays a gap.
In [c,∞) only the points of A∩A* and of B are missing in S^P; in (0,c) the points of A∪A* are missing (there x* ≤ 2c ≤ b). As A and A* are symmetric in c, A* to the left, S^P = (0,H)∖(A*∪B). So the lengths are now λ, l_1+l_2−λ, l_3. Do the same with the right gap (reflection). ∎
Put σ_3(α,β) = 1−2max u_{S(0.2498;α,β)} and σ_2(δ) = 1−2max u_S for two components of lengths 0.2497, 0.7503 and the gap δ. σ_3 is symmetric, increasing in α and in β (Lemma C); σ_2 is increasing (Part VIII, Part 2, Step 1).

**Step 2 (cases in which one gap is large).**
(i) q = 4 and g_1 ≥ τ: Theorem 14 with b = ¼, h = τ: κ(b,h) = 0.9962π.
(ii) g_1 < τ and γ ≥ 0.038: S ⊂ S′ := S∪(the gap of length g_1); S′ has three components of lengths ≤ ½+τ and gaps ≥ 0.038. Theorem 14: κ(½+τ,0.038) = 0.9917π.
(iii) g_1 < τ, γ < 0.038, and, with ε = g_1+γ and L = 1+ε, L·r(δ/L) ≤ 1−3ε/2 (r as in Theorem 10(c)). S ⊂ S″ := S∪(the gaps of lengths g_1, γ); S″ consists of two intervals, |S″| = L, the longer one has length l ≤ ¾+ε. By Theorem 10(c) the exponent for |Σ| is at most π·max{L·r(δ/L), l−L/4+½L·r(δ/L)}, and
 l−L/4+½L·r(δ/L) ≤ ¾+ε−(1+ε)/4+½−3ε/4 = 1.
As r is decreasing, (iii) holds for δ ≥ G(ε), G increasing: G(0.00082) ≤ 0.0369, G(0.00262) ≤ 0.0376, G(0.01062) ≤ 0.0411, G(0.03862) ≤ 0.0558.

**Step 3 (the remaining case: g_1 < τ, γ < 0.038, δ < G(g_1+γ)).** If e ≤ η/π, use the theorem for one interval for conv S. Let e > η/π; then δ ≥ η/(3π).
*Claim:* in each row of the table there are a set S^♯ ⊃ S and v > 0 such that 1−2max u_{S^♯} ≥ s and D(v,s,e⁺) ≥ 1.05·e⁺/(1+e⁺), where e ≤ e⁺ in this row, D as in Part VIII. The sets S^♯ of a row form a compact family (their gaps are ≥ c(η) > 0).
– Rows with γ⁻ = 0: S^♯ = S″. |S″| ≤ L⁺ := 1+τ+γ⁺, both components are ≥ ¼ ≥ 0.2497|S″|. So 2max u_{S″} ≤ |S″|(1−σ_2(δ/|S″|)), and 1−2max u_{S″} ≥ σ_2(δ⁻/L⁺)−(τ+γ⁺) ≥ s.
– Rows with γ⁻ > 0: S^♯ = S′, |S′| = 1+g_1 ≤ 1+τ, the components are ≥ ¼ ≥ 0.2498|S′|. By Lemmas P and C 1−2max u_{S′} ≥ σ_3(γ⁻/(1+τ),δ⁻/(1+τ))−τ ≥ s. (e⁺ = τ+γ⁺+δ⁺.)

| γ ∈ (γ⁻,γ⁺] | δ ∈ (δ⁻,δ⁺] | s | v | D(v,s,e⁺) | e⁺/(1+e⁺) |
|---|---|---|---|---|---|
| (0, .0002] | (.0313, .0369] | .193 | .055 | .03822 | .03635 |
| | (.014, .0313] | .174 | .05 | .03297 | .03112 |
| | (.0042, .014] | .150 | .045 | .02691 | .01460 |
| | (.0012, .0042] | .129 | .0375 | .02178 | .00499 |
| | (.0003, .0012] | .112 | .0325 | .01776 | .00202 |
| | (.0001, .0003] | .101 | .03 | .01531 | .00112 |
| (.0002, .002] | (.0112, .0376] | .283 | .08 | .06747 | .03867 |
| | (.0033, .0112] | .259 | .075 | .06037 | .01363 |
| | (.0009, .0033] | .238 | .07 | .05357 | .00589 |
| | (.0002, .0009] | .220 | .065 | .04777 | .00351 |
| (.002, .01] | (.0123, .0411] | .315 | .0875 | .07864 | .04918 |
| | (.0036, .0123] | .291 | .0825 | .07138 | .02241 |
| | (.002, .0036] | .281 | .0825 | .06820 | .01402 |
| (.01, .038] | (.0167, .0558] | .353 | .095 | .09061 | .08627 |
| | (.01, .0167] | .341 | .095 | .08859 | .05242 |

[σ_2, σ_3 by hyperelliptic integrals as in Part VIII, 30 digits, tanh-sinh quadrature; a second quadrature (Gauss–Chebyshev) agrees up to 2·10^{−5}; code_B/thm16b.py, chk16.py. The D-values are elementary functions.]
– δ ≤ 0.0001 (then g_1 ≤ γ ≤ δ, e ≤ 3δ): S^♯ = S″. For δ > 10^{−6}: 1−2max u_{S″} ≥ σ_2(10^{−6}/1.0002)−0.0002 ≥ 0.071, and D(0.0225,0.071,0.0003) = 0.0091 > 0.0003. For δ ≤ 10^{−6} the crude bound of Part VIII, Part 2, Step 3, gives 1−2max u_{S″} ≥ σ_0(δ)−3δ =: s (here |S″| ≤ 1+2δ, both components are ≥ ¼) [FIX B-3d: max u_{S″} ≤ ½|S″| may be slightly larger than ½; the third δ covers this] with
 σ_0(δ) = (4π)^{−1}arctan(1/log(1.025/δ)), and D(s/4,s,3δ) ≥ 0.48s^{3/2} > 6δ: at δ = 10^{−6} the values are 2.1·10^{−4} and 6·10^{−6}, and s^{3/2}/δ increases as δ decreases.
*Conclusion.* As in Part VIII, Part 2, Step 4, with the hull excess e in the place of h (in Lemma S′ the number h is only the excess): φ ≤ π(1+e)u_{Σ′}. If 2max u_{Σ′} ≤ W′/(1+e), then E ≤ πW′+C_η. Otherwise Lemma S′ gives an interval J with (1−s+ε_1)|J|+2(1+e)sup_{Σ′∖J}u_{Σ′} ≤ W′ (ε_1 > 0 small, by the margin in the table and continuity), and
 E ≤ E(S,J)+2π(1+e)sup_{Σ′∖J}u_{Σ′}+C_η, E(S,J) ≤ π|J|·2max u_{S_ρ}+C_{η,ρ}, S_ρ = S+(−ρ,ρ) ⊂ S^♯+(−ρ,ρ).
By compactness 2max u_{S_ρ} ≤ 1−s+ε_1 for ρ = ρ(η). Hence E ≤ πW′+C_η. ∎

**Remarks.** (a) The number ¼ is the ratio 1/3 of Theorem 13: with a shorter component the case "two intervals, l_1 < l_2/3" would be needed. (b) The narrowest rows are the first one (this is the critical gap of Theorem 13) and the last but one.
(c) A small gap helps: it adds only its own length to e, but about c/log(1/γ) to s. This is why gaps of very different size are not harder than equal ones here.

## Ledger
*Proved here:* **Theorem 16** (components ≥ |S|/4, all gaps, any set: exponent π; uses Theorems 10(c), 13, 14 and a table of numerical values, margin ≥ 5 %, two quadratures); **Theorem 14** (sharp exponent for lengths ≤ b, gaps ≥ h, any number q of intervals, any set); **Theorem 15** (finite combs, every gap; two more numerical values); **Theorem 13** (two intervals with l_1 ≥ l_2/3, every gap, any set: exponent π; uses four numerical values of elliptic integrals, margin ≥ 8 %, checked by two quadratures); Theorem 10(c) (explicit bound for all gaps, exponent ≤ 3.52); **Theorem 12** (q intervals with very short gaps, h_0(q,s_0) not explicit in size, against any set: exponent π); **Theorem 11** (q intervals with gaps ≥ h, longest lengths b, b′, against any set: exponent πb(1+b′/h)|Σ|; ≤ π|S||Σ| if all gaps are ≥ the longest interval; constant depends on q); **Theorem 10** (two intervals against any set: exponent π for gaps ≥ (l_1+l_2)/4, ≤ 1.184π for all gaps); Theorem 1; Remark (c) to Theorem 1 (mechanism); Prop. 2 and its consequence for two intervals; the gap in A 1.19 for M ≥ 3 (explanation, no counterexample to the final inequality); Prop. 3 ((RE*) ⇒ κ* = π); Prop. 4; Theorem 5 (R_{J,Σ}(x,x) ≤ R_{J,I}(x,x); D(S,Σ) ≤ D(J,I) if S or Σ is an interval);
Theorem 6 (|R(a,b)| ≤ (π/2)|Σ| for S = [a,b]); Prop. 7 (exact relations); Theorem 8 (exponent 4π/3 for two intervals against any set, valid for the operators of (D) with M = 2; for sets superseded by Theorem 10; for length ratios > 0.73 it uses Theorem M2 of Constructor A, without it π²/2 = 4.94).
*Theorems 10 and 11 use* (N), the reduction to finitely many intervals (sheet), Brascamp–Lieb–Luttinger, and for (b) the theorem for one interval. They do not use Constructor A's results.
*Numerical:* check of Theorem 1; disc example; (RE*), (PW), majorization; the inequalities (1), (2) of Part IV; the lists of false statements; failure of the bound of Theorem 6 for S with gaps; size of the ghost for true extremal functions (code_B/chk10.py).
*Heuristic:* exponent 1.94π for two symmetric junctions in (D); semiclassical form; (T-mono); Prop. 9 (complete only at the level of limit objects).
*Open:* κ* = π. For two intervals: only l_1 < l_2/3 with gaps between h_0(l_1/l_2)|S| and |S|/4 (there exponent ≤ 1.1204π; Constructor A works on exactly this case, abn-exponent-4/energy); for q ≥ 3 intervals: a component shorter than |S|/4 together with gaps with Θ(h/b) > |S|/b, in particular gaps of very different size; an unbounded number of intervals (constants depend on q). In general the cleanest remaining form: (1) D(S,Σ) ≤ D(J,I) and (2) E² ≤ (8+o(1))D.

## Points to attack
**Theorem 16:** (i) Lemma P: the second gap stays where it is (needs l_2 ≥ λ), overlapping A and A*. (ii) Lemma C: x in the interior, ε small. (iii) S^♯: the loss τ+γ⁺ resp. τ in s, the normalization |S^♯| ≠ 1 (0.2497, 0.2498). (iv) Step 2(iii): l−L/4+½L·r ≤ 1. (v) the values of σ_2, σ_3 and the monotonicity of D in σ and h. (vi) compactness: e > η/π, uniform in ρ, tiny gaps are filled in S^♯.
**Theorems 14, 15:** (i) (18) with Lemma R for A = πb, C = π(1−2η)h; Φ ≤ V+λ. (ii) sharpness: |f| ≤ 1 off S_m needs πεm ≥ e^{κ_0}. (iii) Theorem 15: Lemma S′ with the hull excess e = (q−1)h; S ⊂ S′; q ≤ Θ(qh) for h ≤ t_qb.
**Theorem 13:** (i) Lemma R: discrete time, the relation ≺ and the positive part; δ → 0. (ii) case (α): P[V] ≤ Y−Au_{Σ′}. (iii) polarization: subharmonicity of max(a,b)−p at real points. (iv) Lemma S′: only one side can be > g; capacity argument m ≥ 2ϑ; monotonicity in τ and H. (v) table: values of σ_*, monotonicity of D in σ and h. (vi) h ≤ 0.0002: Green's formula. (vii) Step 4: continuity in ρ, uniform for h ≥ η/π.
**Theorem 12:** (i) identity (22): asymptotics of β at i∞ and boundary values on the other slits. (ii) (23) for all heights η ≤ H. (iii) θ′ ≥ 1 on ℝ∖Σ. (iv) the exit estimate (big and small jumps). (v) Lemma G: the disc of radius s meets ℝ∖S only in the gap. (vi) (24): F1_J against S. (vii) uniformity: h ≥ η/(πq), otherwise the hull bound.
**Theorem 11:** (i) Step C: the modulations e_c do not change moduli on ℝ but shift the spectra; G_j and H_j must get the SAME c_j. (ii) Step D: w = −u+g; derivative bounds with hull length H (polynomial in 1+b|Σ| after Step B). (iii) Step E: the glued function V_0: on Σ_3 it is Φ by (14), off Σ_4 it is Γ+2 by (16); the additive constants cost only κ|Λθ| ≤ A log q/r. (iv) Step B: decoupling of groups at distance > g_0. (v) (Red) is used for S in q intervals.
**Theorem 10:** (i) Step 1: the growth −2πh|y| of φ_2 in ℂ_− (supp f_2 ⊂ [h,∞)) and 0 of φ_1 in ℂ_+ (supp f_1 ⊂ (−∞,0]); vector-valued Poisson inequality. (ii) Step 3: the derivative bounds with a sharp window (Markov inequality for 𝐟_1, interior estimate for 𝐟; Σ′ is the 2r-neighbourhood), uniformity in h → ∞. (iii) Step 4: ∫ΛV = 0; V = G_Ω(ΛV); all of Σ′ may carry the drift +πL/2, all of B′ the drift −πh.
(iv) Step 6: ψ is smooth because of the component 1; l_1 ≤ l_2. (v) Step 7(β): ρ(3) = 0.886 < 1. (vi) constants depend on N(η) only (r = ηW/(4N)).
1. Step 2 of Theorem 1: the bound I_1/I_0 ≥ z/(2+z) and the sign of R′ (needs a < b). 2. Step 3: E_1 is evaluated on ℝ from below (e^{−2πib_1W} = e^{−X} on I, not e^{X}); the bound |F_0F_b| ≤ Cb on I uses c ≤ b_1, i.e. b−a ≥ 1. 3. Spectrum of ρ in [−b,b] and the use of the Fejér–Riesz theorem of Akhiezer–Krein.
4. Step 0: weak-* convergence of boundary values. 5. Step 4: the lower bound of ∫_IE. 6. Prop. 2: the function k_r near ±ρ (bounded), h_r ∈ H¹; Φ matrix valued. 7. Prop. 3: one-sided derivative argument with trial functions (no simplicity of the eigenvalue is used).
8. Theorem 5: V maps functions supported in [s,∞) into themselves *only* for s ≥ 0 (and (−∞,−s]); φ_k has no pole except at the poles of m. 9. Theorem 6: X ≤ π/η uses A ≤ 1 and supp χ ⊂ S^c, false if S has gaps. 10. Prop. 7(ii): the limit η → ∞ with h ∈ H² only; (iv): translation invariance.
11. Theorem 8, Step 1: the spectrum of ρ (the translation of f_2 changes F⃗_2 by a unitary matrix for each y, not its modulus); Step 2: q is only L¹; Step 3: the comparison function v (two half-lines, value H on the right one) and the choice of r; Step 4: the first alternative of the maximum; uniformity in s and in the number of components of Σ.
