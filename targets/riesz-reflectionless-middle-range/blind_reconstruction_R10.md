Curated by Paata Ivanisvili

# Blind reconstruction of text R10 (no nonzero reflectionless measure in ℝ³ for s near 7/5)

Started 30 December 2026, 10:38 Pacific time; finished 11:13. Level: 1.
Input: blind_inputs/n047_R10_blind_statements.md (md5 d9dc4f2a…), blind_inputs/n047_R10_cert_s1400.txt (md5 d51d7a58…). Nothing else about this subject was opened.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| (B1) exact square | PROVED | §4 |
| (B2) M(p) > 0 implies Q[m] ≥ γ₀u(e₁)² | PROVED, with the explicit extra hypothesis e+j₀ < s+1 (true for the data) | §1 |
| (B3) the data: growth conditions, H > 0, M(p) > 0 everywhere | PROVED (computer-assisted, rigorous interval arithmetic, limits included) | §2 |
| (B4) theorem for |s−7/5| < ε₀ | PROVED, given Theorem R (allowed fact, not checked) | §3 |

## 1. (B2): the integral identity and positivity

**Notation.** A = s′−3 ∈ (−1,0), V = p−x, r = |V|, ∂_r = V·∇/r, V_t = t, div_aX = t^{−A}div(t^AX) in {t > 0} ⊂ ℝ⁴, N = s′+1 = 4+A, κ = s′−s, n₀ = 1−κ/2, c = U(x) = u(e₁); m(y) = |y|^{−e}ρ(y) also denotes the density. For functions f(r,|p|): on t = 0 they are the given functions of (|y−e₁|,|y|). H₀ := h₀−n₀|p|^er^{−s−1}; from h₀(y) = |y|^{e−s−1}h₁(y/|y|²) and |y/|y|²−e₁| = |y−e₁|/|y| we get H₀ = |p|^{e−s−1}H(r/|p|,1/|p|).

**1.1. Boundary behaviour of U.** U is smooth in {t > 0}, div(t^A∇U) = 0 there. Since s′ < 3, ∇φ ∈ L¹_loc, so U, ∇_yU are bounded and continuous up to t = 0, U = u, ∇_yU = ∇u on t = 0. With z = y+tζ

(1.1) −t^AU_t(y,t) = ∫(1+|ζ|²)^{−(s′+1)/2}m(y+tζ)dζ → γm(y), γ := ∫_{ℝ³}(1+|ζ|²)^{−(s′+1)/2}dζ ∈ (0,∞),

uniformly in y and boundedly; in particular |U_t| ≤ Ct^{−A}. Near x and near 0 the measure m vanishes, so U is smooth there up to t = 0 (a smooth function of y and t²). At infinity U = O(|p|^{1−s′}), ∇U = O(|p|^{−s′}) (off a neighbourhood of supp m, uniformly up to t = 0).

**1.2. The identity.** In {t > 0}, by div(t^A∇U) = 0, div(t^Ar^{−s−1}V) = (N−s−1)t^Ar^{−s−1} = κt^Ar^{−s−1} and
∇U·∇(r^{−s−1}V·∇U) = r^{−s−1}(|∇U|²+½V·∇|∇U|²)−(s+1)r^{−s−1}U_r²,

(1.2) div{t^A(−r^{−s}U_r+h₁U−h₀c)∇U+½t^Ar^{−s−1}|∇U|²V} = t^A{(s+1)r^{−s−1}U_r²−n₀r^{−s−1}|∇U|²+∇U·∇(h₁U−h₀c)}.

As h₁ = n₀r^{−s−1}+H, the braces on the right are
(s+1)r^{−s−1}U_r²−(s+1)n₀r^{−s−2}UU_r+H|∇U|²+U∇H·∇U−c∇h₀·∇U. With −c∇h₀ = −c∇(h₀−n₀r^{−s−1})+c(s+1)n₀r^{−s−3}V and Ŵ := U−c this equals

(1.3) (s+1)r^{−s−1}[Ŵ_r²−n₀ŴŴ_r/r]+H|∇U|²+U∇H·∇U−c∇(h₀−n₀r^{−s−1})·∇U.

Moreover r^{−s−1}[n₀ŴŴ_r/r−n₀²Ŵ²/r²]t^A = div(½n₀t^Ar^{−s−3}Ŵ²V), because N−s−3 = −2n₀. So the first term of (1.3), multiplied by t^A, is
(s+1)t^Ar^{−s−1}(Ŵ_r−n₀Ŵ/r)²+(s+1)div(½n₀t^Ar^{−s−3}Ŵ²V).

Let W = U−cχ; so Ŵ_r−n₀Ŵ/r = W_r−n₀W/r+c[χ_r+n₀(1−χ)/r], and with div(t^AG) = t^Adiv_aG
2WF_a·∇W+(div_aF_a)W² = div_a(W²F_a), 2cF_b·∇W+2(div_aF_b)Wc = 2c div_a(WF_b). Let 𝔉(p) be the quadratic form of the statement at (∇W,W,c). Altogether, in {t > 0},

(1.4) div Z = t^A𝔉, Z = t^A{(−r^{−s}U_r+h₁U−h₀c)∇U+½r^{−s−1}|∇U|²V−½(s+1)n₀r^{−s−3}Ŵ²V+W²F_a+2cWF_b+c²F_c}.

**1.3. Lemma.** *Besides the listed growth conditions let e+j₀ < s+1. If 𝔉 ≥ 0 everywhere, then γQ[m] = ∫_{t>0}t^A𝔉 dp.*

*Proof.* Integrate (1.4) over D_{δ,ε} = {t > δ, r > ε, ε < |p| < 1/ε}, ε small, supp m ⊂ {r > 2ε, 2ε < |y| < 1/(2ε)}; let first δ → 0, then ε → 0.
*The part t = δ* (outer normal −e_t). The t-components of V, F_a, F_b, F_c are t·f with functions f that are bounded on D_{0,ε}; tU_t = O(t^{1−A}); t^{A+1}|∇U|² = O(t^{A+1}+t^{1−A}). As 1+A = s′−2 > 0 and 1−A > 0, only the first term of Z contributes in the limit, and by (1.1) the flux tends to ∫γ{−r^{−s−1}(y−e₁)·∇u+h₁u−h₀c}m dy = γQ[m].
*The spheres.* ∫t^Adσ over a half-sphere of radius R is CR^{3+A} = CR^{N−1} = CR^{s′}; U is smooth up to t = 0 near them.
r = ε: U−c, W, Ŵ, 1−|p|^e = O(r). So h₁U−h₀c = n₀r^{−s−1}(U−|p|^ec)+H(U−c)+c(H−H₀) = O(r^{−s}), and all terms of Z/t^A are O(r^{−s}), except W²F_a = O(r^{−s+η/2}), WF_b = O(r^{−s−η₁/2}), F_c = O(r^{−s−η₁}). The flux is O(ε^{κ−η₁}) → 0, because N−1−s = κ > η₁.
|p| = ε: U, W, ∇U = O(1), H = O(|p|^{−j₀}), H₀ = |p|^{e−s−1}O(|p|^m) = O(|p|^{−j_d}); so Z/t^A = O(1+|p|^{−j₀−1}+|p|^{−j_d−1}+|p|^{c_z+1}), and the flux is O(ε^{s′−1−j₀}+ε^{s′−1−j_d}+ε^{N+c_z}+ε^{s′}) → 0.
|p| = R = 1/ε: U = O(R^{1−s′}), ∇U = O(R^{−s′}), Ŵ = O(1), W = O(R^{−1}), h₁ = O(R^{−s−1}+R^{−m}), h₀ = O(R^{e−s−1}+R^{e−s−1+j₀}). The terms of the flux are, in the order of (1.4), O(R^{−s−s′}+R^{1−m−s′}+R^{−s−s′}·R+R^{e+j₀−s−1}), O(R^{−s−s′}), O(R^{κ−2}), O(R^{s′−3−m}), O(R^{(s′−3−m−η₂)/2}), O(R^{−η₂}); all exponents are negative (κ < 4−2s < 2, s′ < 3).
So ∫_{D_{0,ε}}t^A𝔉 → γQ[m], and as 𝔉 ≥ 0, monotone convergence gives the claim. ∎

**1.4. Proof of (B2).** Let H > 0 and M(p) > 0. Put λ(p) = 1/(M(p)^{−1})_{44} > 0; this is the minimum of M(p)[(w₁,w₂,w,1)] over w₁,w₂,w, and it is continuous on {t ≥ 0}∖{0,x}. So 𝔉 ≥ λ(p)c²+H|∇_⊥W|² ≥ λ(p)c² (for a.e. p, namely off the axis b = 0). By Lemma 1.3
Q[m] ≥ γ₀u(e₁)², γ₀ = γ^{−1}∫_{t>0}t^Aλ(p)dp ≥ γ^{−1}∫_{2≤|p|≤3,t>0}t^Aλ(p)dp > 0,
and γ₀ depends only on the data (s, s′, e, H, F_a, F_b, F_c), not on m. (γ₀ < ∞ follows by taking any m with u(e₁) ≠ 0.) ∎

**Remark (the additional condition).** e+j₀ < s+1 is used only for the term h₀c∇U at infinity. It does not follow from the listed inequalities (example: s = 1.4, s′ = 2.59, e = 1.5, m = 0.5, j_d = 0.4, j₀ = 1). If H₀ tends to a constant h_∞ ≠ 0 at infinity (possible for e+j₀ = s+1), the identity gets the extra term γh_∞u(e₁)m(ℝ³). For the data file e+j₀ = 0.65 < 2.4, so nothing is lost. **Verdict (B2): PROVED, with the explicit extra hypothesis e+j₀ < s+1, which the data satisfy.**

## 2. (B3): the data

s = 7/5, s′ = 2.59, e = 0.11, m = 1.54, i₀ = 1.6, j₀ = 0.54, η = η₁ = 0.4, η₂ = 0.2, 309 terms; hence κ = 1.19, n₀ = 0.405, N = 3.59, j_d = 0.75, c_z = −2.96, e+j₀ = 0.65. All parameters and coefficients are rational numbers; the programs treat them exactly or enclose them.

**2.1. The matrix in polar variables at x.** ω = V/r, τ ⟂ ω in the plane of e₁ and p; w_r = p·ω = (r²+P²−1)/(2r), w_τ = p·τ, P = |p|, V·p = (r²+P²−1)/2. Variables Z = W_r−n₀W/r, T = W_τ (the component of ∇W along τ), W, c; (W₁,W₂,W,c) ↦ (Z,T,W,c) is linear and invertible for every p ≠ 0, x, so M(p) > 0 iff the matrix M′(p) in the new variables is positive definite. With χ_r = −r(1+r²)^{−3/2}, β = χ_r+n₀(1−χ)/r, G = n₀(P^e−1)r^{−s−1}+H₀ and subscripts r, τ for components of gradients and fields:
ZZ: (s+1)r^{−s−1}+H; TT: H; ZT: 0; WW: n₀²H/r²+n₀H_r/r+2n₀F_{a,r}/r+div_aF_a;
cc: (s+1)r^{−s−1}β²+Hχ_r²+χχ_rH_r−χ_rG_r+div_aF_c; ZW: n₀H/r+½H_r+F_{a,r}; TW: ½H_τ+F_{a,τ};
Zc: (s+1)r^{−s−1}β+Hχ_r+½χH_r−½G_r+F_{b,r}; Tc: ½χH_τ−½G_τ+F_{b,τ};
Wc: n₀Hχ_r/r+½χ_rH_r+½n₀χH_r/r−½n₀G_r/r+n₀F_{b,r}/r+div_aF_b.
For f = f(r,P): div_a(fV) = Nf+rf_r+(V·p/P)f_P, div_a(fp) = Nf+(V·p/r)f_r+Pf_P.
The scaling (rows and columns are multiplied by): near x (r^{1.2}, r^{0.8}, r^{2.0}, r^{1.4}); near 0 (P^{0.27}, P^{0.27}, P^{1.27}, P^{1.48}); near infinity (P^{0.77}, P^{0.77}, P^{1.77}, P^{1.895}).

**2.2. Growth conditions.** `growth.py` checks them with integers for every term (|F| is of the order r^{l+k+1}, q = 1, resp. r^{l+k}, q = 0, at x; |p|^j resp. |p|^{j+1} at 0; |p|^{l+j+g+2k+1} at infinity): F_a: −3.0 ≥ −3.2, −1.54 ≥ −1.54, −2.54 ≤ −2.54; F_b: −2.4 ≥ −2.6, −1.75 ≥ −1.75, −2.665 ≤ −2.665; F_c: −1.8 ≥ −1.8, −1.96 ≥ −1.96, −2.79 ≤ −2.79; H: −1.6 ≥ −2.4, −0.54 ≥ −0.54, −1.54 ≤ −1.54; H−H₀ = Σco r^l(P^j−P^{j′}) = O(r^{−0.6}). For these monomials the derivatives have the corresponding orders. All parameter inequalities of (B2) and e+j₀ < s+1 hold. **The growth conditions hold.**

**2.3. Exact expansion.** `gen.py` expands the scaled matrix in exact rational arithmetic into 4561 monomials
co·S^E·(cos)^i(sin)^j·(powers of the regular functions), S the small variable: S = r near x (regular: P, (1+P²)/2, X = (1+r²)^{−1/2}, Y = 1/(1+(1+r²)^{1/2})), S = P near 0 (regular: r, …), S = 1/P near infinity (regular: r/P, (1+P^{−2})/2, PX, PY). All exponents E are ≥ 0, with these exceptions near x:
(i) in the entries Zc and Wc the terms ∓const·(P^e−1)r^{−s−2}: they are regular after division by r, D = (P^e−1)/r is treated as one function;
(ii) in Tc and Wc terms r^{−0.2}·g with g = 0 at r = 0, that is O(r^{0.8}). For Tc this needs Σ_{B, q=0, l=−2.4}co = n₀e/2, and the data satisfy it **exactly**: the sum is 22275000·10^{−9} = 0.405·0.11/2. (Without this exact identity M(p) would not be positive definite for r → 0.)
So the scaled matrices have limits at x (depending on the angle), at 0 and at infinity.

**2.4. The program** `cert.cpp`, `ival.h`. Own interval arithmetic in double precision with the rounding mode "upward" (intervals [−n,h]), own exp, log, cos, sin with explicit remainders (no library functions for enclosures). Charts: I: r = e^t, −80 ≤ t ≤ −0.693, angle θ ∈ [0,π] at x; 0: P = e^t, −80 ≤ t ≤ 0; ∞: P = e^{−t}, −150 ≤ t ≤ 0, angle ψ ∈ [0,π] at 0; in the last two charts boxes inside {r < ½} are skipped (chart I covers r ≤ 0.50007). On a box the entries are represented by Taylor forms of degree 7 in (t,angle): coefficients of degree < 7 at the centre, those of degree 7 enclosed over the box (Lagrange remainder), all with interval coefficients. With R = the inverse of an approximate Cholesky factor of the matrix at the centre, the program encloses RM′Rᵀ over the box and checks Gershgorin's condition E_ii > Σ_{k≠i}|E_ik|; if it fails, the box is halved. *Limits:* one additional strip per chart with S ∈ [0,e^{−80}] (resp. [0,e^{−150}]): S^E is replaced by the interval [0,S_max^E] for E > 0 and by 1 for E = 0, the terms (ii) by ±S_max^{0.8}·const; so the closed limits S = 0 are included.

| chart | boxes verified | skipped (r < ½) | failed | limit strip |
|---|---|---|---|---|
| I (near x) | 1889 | 0 | 0 | 8 of 8 |
| 0 | 2877 | 112 | 0 | 8 of 8 |
| ∞ | 4520 | 145 | 0 | 8 of 8 |

(26 s on 8 cores; with degrees 5 and 10 the result is the same: no failure.) So M′(p) > 0, hence **H > 0 (it is the entry TT) and M(p) is positive definite for all (a,b) ≠ (0,0), (1,0), b ≥ 0, and the scaled matrices are uniformly positive definite, including the limits at x, 0 and infinity.** On grids the smallest eigenvalues of the scaled matrices are 1.9·10^{−4} (chart I), 4·10^{−5} (chart 0, P ≈ 0.40, ψ ≈ 2.6), 6·10^{−5} (chart ∞).

*Reproduction* (folder code_n047_R10_blind): `python3 gen.py n047_R10_cert_s1400.txt terms.txt; g++ -O2 -march=native -frounding-math -ffp-contract=off -fopenmp -o cert cert.cpp; ./cert terms.txt 110`; logs run_deg5/7/10.log.

**2.5. Tests of the program.** (a) Interval operations and elementary functions: 4000 random cases against exact fractions and 60-digit values, no violation. (b) The monomial list against the definition of the quadratic form in the statement (fields in ℝ⁴, numerical derivatives with 60 digits, 24 random points at all scales): relative difference ≤ 2·10^{−12}. (c) 2160 random containment tests of the Taylor forms, including the limit strips: no violation. (d) Changed data (one coefficient of H by 10 %, one of F_a by 1 %) are rejected.

**What is rigorous:** everything in 2.2–2.4, provided that the processor and the compiler respect the rounding mode (tested in (a)). **Verdict (B3): PROVED (computer-assisted, rigorous interval arithmetic).**

## 3. (B4): the theorem for |s−7/5| < ε₀

**3.1. Data for s near 7/5.** Let t = 7/5−s, |t| < 1/200, and keep s′ = 2.59, m = 1.54, j₀ = 0.54, j_d = 0.75, η = η₁ = 0.4, η₂ = 0.2; put e(s) = s−1.29, so that j_d = s+1−e−m and e−s−1 = −2.29 do not depend on s; n₀(s) = (s−0.59)/2. Let H, F_a, F_b, F_c be the functions of the data file, F_b* the sum of its terms of type B with q = 0, l = −2.4 (all have k = 0), r̃ = r(1+r²)^{−1/2}, λ(s) = n₀(s)e(s)/(0.405·0.11), and

H^{(s)} = r̃^tH, F_a^{(s)} = r̃^tF_a, F_c^{(s)} = r̃^tF_c, F_b^{(s)} = r̃^t(F_b+(λ(s)−1)F_b*).

(The factor r̃^t keeps the relative orders at x; λ(s) keeps the exact cancellation 2.3(ii).) These are of the form required in (B2); at x, F_a^{(s)} = O(r^{−s−1.6}), F_b^{(s)} = O(r^{−s−1}), F_c^{(s)} = O(r^{−s−0.4}), H^{(s)} = O(r^{−s−0.2}); at 0 and infinity the orders are those of the data. Since r̃(r/P) = r(P²+r²)^{−1/2}, H₀^{(s)} = (r²/(P²+r²))^{t/2}H₀, so H^{(s)}−H₀^{(s)} = O(r^{−s+0.8}) at x. All parameter inequalities hold: s′ < 4−s as s < 1.41, κ(s) = 2.59−s > 0.4, c_z = −2.96 > −3.59, e(s) > 0, e(s)+j₀ < s+1.

**3.2. Lemma.** *There is ε₀ ∈ (0,1/200) such that for |s−7/5| < ε₀ the matrix M_s(p) of these data is positive definite for all p ≠ 0, x.*

*Proof.* Let M̂_s be the scaled matrix of 2.1 (same weights as for s = 7/5), in chart I divided by r̃^t. By 2.4, M̂_{7/5} extends continuously to the closed charts and M̂_{7/5} ≥ c₀ > 0 there. We show M̂_s → M̂_{7/5} uniformly as s → 7/5. Every entry is a finite sum of terms S^{E(s)}·k_s(S,angle), S the small variable, k_s continuous on the closed chart, k_s → k_{7/5} uniformly, and E(s) → E(7/5); if E(7/5) > 0, then S^{E(s)} → S^{E(7/5)} uniformly on [0,1]. So it is enough that E(s) = 0 whenever E(7/5) = 0, and to treat the exceptional terms (i), (ii).
*Chart I.* (s+1)r^{−s−1}/r̃^t = (s+1)r^{−2.4}(1+r²)^{t/2}, G₁/r̃^t = n₀(s)(P^{e(s)}−1)r^{−2.4}(1+r²)^{t/2}, H^{(s)}/r̃^t = H, H₀^{(s)}/r̃^t = κ_sH₀ with κ_s = ((1+r²)/(P²+r²))^{t/2}, and ∇(r̃^tf)/r̃^t = ∇f+t f ω/(r(1+r²)). So all exponents of r are those of s = 7/5, and the new terms have coefficients t, λ(s)−1, … → 0. (i): (P^{e(s)}−1)/r → (P^{e}−1)/r uniformly. (ii) in Tc: the terms of order r^{−2.4} are r^{−2.4}w_τg_s, g_s = λ(s)Σco P^j((1+P²)/2)^{g/2}−½n₀(s)e(s)P^{e(s)−2}(1+r²)^{t/2}, and g_s(x) = 0 by the choice of λ(s) and Σco = n₀e/2 at s = 7/5. As g_s → g_{7/5} in C¹ near x, |g_s−g_{7/5}| ≤ o(1)r, and r^{2.2}r^{−2.4}·o(1)r → 0 uniformly. (ii) in Wc: κ_s−1 = O(|t|r), ∇κ_s = O(|t|), H−H₀ = O(r^{−0.6}); hence the changes of (½n₀χH_r−½n₀H_{0,r})/r are O(|t|r^{−2.6}), and r^{3.4−2.6} is bounded.
*Charts 0 and ∞.* r̃^t and (r²/(P²+r²))^{t/2} are smooth functions of S and the angle up to S = 0 (in the set r ≥ ½) and tend to 1 with their derivatives. The powers of P which depend on s are P^{e(s)}-terms at 0 (relative exponent e(s)+0.75 > 0) and r^{−s−1}, r^{−s−2} at infinity (relative exponents ≤ −0.8); all others are unchanged, since e−s−1 = −2.29 is fixed.
So M̂_s ≥ c₀/2 for |s−7/5| < ε₀. ∎

By (B2) (all its hypotheses, including e+j₀ < s+1, were checked in 3.1): **for |s−7/5| < ε₀ there is γ₀ = γ₀(s) > 0 with Q_s[m] ≥ γ₀u(e₁)² for all m.**

**3.3. The kernel.** Fix s with |s−7/5| < ε₀ and drop the index s. Put for x, y ≠ 0, x ≠ y

α(x,y) = |x|^{−s−1}|y|^{−e}h₁(|x−y|/|x|,|y|/|x|), where h₁ is written as a function of (|y−e₁|,|y|),
G₂(x;y,z) = Y(y,z)·[K(y−x)−K(z−x)], Y(y,z) = ½|y|^{−e}|z|^{−e}(y−z)|y−z|^{−s′−1},
G₅(x;y,z) = Φ(x,y;z) = |z|^{−e}[α(x,y)φ(y−z)−α(y,x)φ(x−z)], b = Sym_{y,z}(G₂+G₅).

Obviously Φ(x,y;z) = −Φ(y,x;z); b is continuous in (y,z) for distinct points x, y, z, all ≠ 0; and α(e₁,y) = |y|^{−e}h₁(y), α(y,e₁) = |y|^{−s−1}h₁(y/|y|²) = |y|^{−e}h₀(y) by the definition of h₀.

*x = e₁.* With dm = |y|^{−e}ρdy, ∇u(y) = −∫(y−z)|y−z|^{−s′−1}dm(z). All integrals converge absolutely (s′ < 3), and by the antisymmetry of Y
∬G₂ρ(y)ρ(z) = ∫K(y−e₁)·∫(y−z)|y−z|^{−s′−1}dm(z)dm(y) = −∫K(y−e₁)·∇u dm, ∬G₅ρρ = ∫[h₁u−h₀u(e₁)]dm.
So ∬b(e₁;y,z)ρ(y)ρ(z)dydz = Q[m].

*General x.* Let A = 2e+s+s′. G₂ and Φ are homogeneous of degree −A in (x,y,z) and invariant under rotations. With x = ROe₁, O a rotation, ρ_R(y) = ρ(ROy), m_R = |y|^{−e}ρ_Rdy we get ∬b(x;y,z)ρρ = R^{6−A}Q[m_R] ≥ γ₀R^{6−A}(∫φ(e₁−y)|y|^{−e}ρ_R(y)dy)² = γ₀R^{s′−s−2}(∫φ(x−y)|y|^{−e}ρ(y)dy)². Hence, with

h(x,y) = γ₀^{1/2}|x|^{(s′−s−2)/2}φ(x−y)|y|^{−e} > 0,

which is **continuous** for x, y ≠ 0, x ≠ y, ∬[b(x;y,z)−h(x,y)h(x,z)]ρ(y)ρ(z)dydz ≥ 0 for all x ≠ 0, ρ ∈ C_c(ℝ³∖{0,x}).

**3.4. The parameters of Theorem R.** A = 3D with A = 2(s−1.29)+s+2.59 = 3s+0.01, so D = s+1/300 and s < D < (2+2s)/3. σ = (s+s′)/2 ∈ (s,2) (for s = 7/5: 1.995; σ < 2 because s < 1.41). b₀ = A−2σ = 2e. Choose η_R = n₀(s) = 1−(s′−s)/2 > 0 (0.405), e₀ = s′−1 = 1.59 ∈ [s,σ), τ = e+max(j₀,j_d) = s−0.54 ∈ [0,A−2s) = [0,s+0.01), and θ = s+0.3 = e+s′−1 > s. Then σ−η_R = s′−1, σ+η_R = s+1.

What we need of h₁ and h₀ (growth conditions, y in ℝ³): near 0, h₁ = O(|y|^{−j₀}), h₀ = O(|y|^{−j_d}); near e₁, h₁ = O(|y−e₁|^{−s−1}), h₁−h₀ = n₀(1−|y|^e)|y−e₁|^{−s−1}+H−H₀ = O(|y−e₁|^{−s}). In terms of α, for |x| = 1: 
(3.1) α(x,y) = O(|y|^{−e−j₀}), α(y,x) = O(|y|^{−e−j_d}) for |y| ≤ 1/2; and for 1/16 ≤ |x|,|y| ≤ 16: |α(x,y)| ≤ C|x−y|^{−s−1}, |α(x,y)−α(y,x)| ≤ C|x−y|^{−s}.

**3.5. |G₂|, |G₅| ≤ C·MM.** Both sides are homogeneous of degree −A; so let R = 1. Let {x₁,x₂,x₃} = {x,y,z}, |x₁| ≤ |x₂| ≤ |x₃| = 1. C depends on s only.

*Regime 1: |x₂| ≥ 1/8, |x₁| ≥ 1/16.* Here MM = r₁^{−(s′−1)}r₂^{−(s+1)}, r₂ ≤ r₃ ≤ 2r₂, r₃ ≤ 2. We use |Y| ≤ C|y−z|^{−s′} and
|K(y−x)−K(z−x)| ≤ C min(|y−z|·min(|y−x|,|z−x|)^{−s−1}, |y−x|^{−s}+|z−x|^{−s}).
– r₁ = |y−z|: |G₂| ≤ Cr₁^{1−s′}r₂^{−s−1} = C·MM (|y−z| ≤ both other distances; if |y−z| ≥ ½min, use the second bound). |Φ| ≤ C[r₂^{−s−1}r₁^{1−s′}+r₂^{−s−1}r₂^{1−s′}] ≤ C·MM.
– r₁ = |x−y| or |x−z|: |G₂| ≤ Cr₂^{−s′}r₁^{−s} = C·MM·(r₁/r₂)^{s′−1−s} ≤ C·MM, since s′−1−s = 1.59−s > 0. For r₁ = |x−z|, |Φ| ≤ C[r₂^{−s−1}r₂^{1−s′}+r₂^{−s−1}r₁^{1−s′}] ≤ C·MM. For r₁ = |x−y| write Φ = |z|^{−e}{α(x,y)[φ(y−z)−φ(x−z)]+[α(x,y)−α(y,x)]φ(x−z)}; by (3.1) |Φ| ≤ C[r₁^{−s−1}·r₁r₂^{−s′}+r₁^{−s}r₂^{1−s′}] ≤ Cr₁^{−s}r₂^{−s′} ≤ C·MM.

*Regime 2: |x₂| ≥ 1/8, δ := |x₁| < 1/16.* MM = δ^{−τ}ℓ^{−e₀}, ℓ = |x₂−x₃| ≤ 2; the distances from x₁ to x₂, x₃ are ≥ 1/16.
– x₁ = z: |G₂| ≤ Cδ^{−e}ℓ^{−s}; |Φ| ≤ Cδ^{−e}(ℓ^{−s−1}·ℓ+ℓ^{−s}) (decomposition as above).
– x₁ = y: |G₂| ≤ Cδ^{−e}(1+ℓ^{−s}); by (3.1) |Φ| ≤ C(δ^{−e−j₀}+δ^{−e−j_d}ℓ^{1−s′}).
– x₁ = x: |G₂| ≤ Cℓ^{−s′}·ℓ; for Φ use Φ(x,y;z) = −Φ(y,x;z) and the case x₁ = y.
As s ≤ e₀ = s′−1 and τ = e+max(j₀,j_d) ≥ e, all these are ≤ C·MM.

*Regime 3: δ := |x₂| < 1/8.* MM = δ^{θ−A}q, q = (δ/|x₁−x₂|)^{e₀} if |x₁| ≥ δ/8, q = (δ/|x₁|)^τ if |x₁| < δ/8; always q ≥ c > 0. If |x₁| < δ/8, then |x₁−x₂| ≥ 7δ/8. So for the two small points v, w and exponents 0 ≤ a, a′ ≤ τ, 0 ≤ a″ ≤ e₀

(3.2) |v|^{−a}|w|^{−a′}|v−w|^{−a″} ≤ Cδ^{−a−a′−a″}q.

– x₃ = x (y, z small): |G₂| ≤ C|y|^{−e}|z|^{−e}|y−z|^{1−s′} ≤ Cδ^{−2e+1−s′}q. By (3.1) |Φ| ≤ C|z|^{−e}[|y|^{−e−j₀}|y−z|^{1−s′}+|y|^{−e−j_d}] ≤ C(δ^{−2e−j₀+1−s′}+δ^{−2e−j_d})q.
– x₃ = y (x, z small): |G₂| ≤ C|z|^{−e}(1+|z−x|^{−s}) ≤ Cδ^{−e−s}q; Φ(x,y;z) = −Φ(y,x;z) is estimated as in the case x₃ = x, with x in the role of y.
– x₃ = z (x, y small): |G₂| ≤ C|y|^{−e}(1+|y−x|^{−s}) ≤ Cδ^{−e−s}q. Φ = |z|^{−e}{α(x,y)[φ(y−z)−φ(x−z)]+[α(x,y)−α(y,x)]φ(x−z)}, |φ(y−z)−φ(x−z)| ≤ C|x−y|, and α is homogeneous of degree −e−s−1. If |x₁| ≥ δ/8, (3.1) gives |Φ| ≤ Cδ^{−e−s−1}(δ/|x−y|)^s ≤ Cδ^{−e−s−1}q; if |x₁| < δ/8, |Φ| ≤ Cδ^{−e−s−1}[(δ/|x₁|)^{e+j₀}+(δ/|x₁|)^{e+j_d}] ≤ Cδ^{−e−s−1}q.
Since δ < 1, it remains to compare exponents: θ−A must be ≤ −2e+1−s′, −2e−j₀+1−s′, −2e−j_d, −e−s, −e−s−1; that is (A = 2e+s+s′)
θ ≤ min(s+1, s+1−j₀, s+s′−j_d, s′+e, s′+e−1) = min(s+1, s+0.46, s+1.84, s+1.3, s+0.3) = s+0.3 = θ. ✓.

So |G₂|, |G₅| ≤ C·MM in all regimes.

**Numbers for s = 7/5:** A = 4.21, D = 1.40333… (needed: 1.4 < D < 1.6), σ = 1.995 (< 2), b₀ = 0.22, η_R = 0.405, e₀ = 1.59 ∈ [1.4,1.995), τ = 0.86 ∈ [0,1.41), θ = 1.70 > 1.4. (The margins of D and of σ are small, but strict; the choice e(s) = s−1.29 keeps D−s = 1/300 for all s near 7/5.)

**3.6. Conclusion.** For |s−7/5| < ε₀ (ε₀ < 1/200 from Lemma 3.2) all hypotheses of Theorem R hold: 1 < s < σ < 2, s < D < (2+2s)/3, A = 3D, b₀ = A−2σ (3.4); the form of b with G₂, G₅ and the antisymmetry of Φ, the continuity of b in (y,z), the continuous h > 0 and the inequality for all x ≠ 0 (3.3); the bounds by MM (3.5). Therefore the only reflectionless μ ≥ 0 with μ(B(x,r)) ≤ r^s is μ = 0. ∎
**Verdict (B4): PROVED, given Theorem R** (allowed fact, not checked here) and (B3) (rigorous computation of §2). ε₀ is not computed; it exists by compactness.

## 4. (B1): the exact square

Let e = 0, H = 0, 1 < s < 2, 2 < s′ < 4−s. Then h₁ = h₀ = n₀r^{−s−1}, and with F_a = F_b = F_c = 0, Ŵ = U−U(x), the computation of 1.2 gives in {t > 0}
div{t^A[(−r^{−s}U_r+n₀r^{−s−1}Ŵ)∇U+½r^{−s−1}|∇U|²V−½(s+1)n₀r^{−s−3}Ŵ²V]} = (s+1)t^Ar^{−s−1}(U_r−n₀Ŵ/r)².
Integrate over {t > δ, ε < r < 1/ε} and let δ → 0, ε → 0. The flux through t = δ tends to γQ[m] by (1.1) (as in Lemma 1.3; near 0 nothing is singular). Near x, U is smooth and Ŵ = O(r), so the field is O(t^Ar^{−s}) and the flux through r = ε is O(ε^{s′−s}) → 0. At r = R → ∞, U = O(R^{1−s′}), ∇U = O(R^{−s′}), Ŵ = O(1): the flux is O(R^{−s−s′}+R^{−s−1}+R^{s′−s−2}) → 0, since s′−s < 4−2s < 2. The right side is ≥ 0, so monotone convergence gives

**γQ[m] = (s+1)∫_{t>0}t^{s′−3}r^{−s−1}(∂_rU−n₀(U−U(x))/r)²dydt ≥ 0, γ = ∫_{ℝ³}(1+|ζ|²)^{−(s′+1)/2}dζ > 0.** ∎

Numerical test (s = 1.4, s′ = 2.59, m = f(|y−e₁|)dy, f(r) = (r−1)²(2−r)² on (1,2)): left side 1.42405456, right side 1.42405458. **Verdict (B1): PROVED.**

## 5. Summary of remarks for the authors

1. (B2) needs the additional hypothesis e+j₀ < s+1 (decay of h₀ at infinity); it does not follow from the listed inequalities, and it holds for the data (0.65 < 2.4). See the remark after 1.4.
2. The data satisfy Σ_{B, q=0, l=−2.4}co = n₀e/2 exactly. This is necessary for (B3) near x. For s ≠ 7/5 the same fields do **not** satisfy the matrix inequality near x; the perturbation argument in (B4) needs the corrected fields of 3.1 (factor r̃^{7/5−s} and factor λ(s) for the terms F_b*). A text that keeps the fields fixed for s near 7/5 would have a gap here.
3. e must vary with s (here e = s−1.29), or D−s must be kept positive in another way: with e = 0.11 fixed, A = 2.81+s, and A > 3s is equivalent to s < 1.405; this also works for |s−7/5| < 1/200, but then j_d varies.
4. Not checked: Theorem R. Not computed: ε₀, γ₀.
