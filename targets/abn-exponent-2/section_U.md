Curated by Paata Ivanisvili

# N131, Theorem U: two intervals of unequal lengths against an arbitrary set — full proof

Conventions: e(x) = e^{2πix}, f^(ξ) = ∫f(t)e(−tξ)dt, G^♯(z) = conj G(z̄). For S, Σ of finite measure δ(S,Σ) = 1 − ‖P_ΣP_S‖² = min{∫_{ℝ∖Σ}|f^|² : f ∈ L²(S), ‖f‖ = 1}; the best constant in the Amrein–Berthier–Nazarov inequality satisfies 1/δ ≤ C(S,Σ) ≤ 2/δ. Letters C, c denote positive constants which may change; they depend only on the ratio d/l of the theorem.

**Theorem U.** Let J_1, J_2 be intervals of lengths l_1 ≥ l_2 > 0 at distance d > 0, l = l_1 + l_2, and assume
  d ≥ l/4 and d ≥ l·l_2/(2l_1).
Let S ⊂ J_1 ∪ J_2 be measurable and let Σ be any measurable set with 0 < |Σ| < ∞. Then with T = l|Σ|
  C(S,Σ) ≤ C(1+T)^C e^{πT},  C = C(d/l).
In particular the exponent is π if S = J_1 ∪ J_2. The second condition follows from the first one if l_2 ≤ l_1/2, and both hold if d ≥ l/2. The roles of S and Σ can be exchanged.

By dilation l = 1; write s_i = l_i, h = d, so s_1 + s_2 = 1, T = |Σ|. J_1 is to the left of J_2 (reflect otherwise). For bounded T the claim follows from Nazarov's theorem δ ≥ c e^{−66T}; so let T be large. Let f ∈ L²(S), ‖f‖ = 1, ∫_{ℝ∖Σ}|f^|² = δ, f_i = f1_{J_i}, F_i = f_i^, F = F_1 + F_2 = f^. These are entire functions, bounded by 1 on ℝ, and tend to 0 at ±∞. Let ε ∈ [δ^{1/2}, 2δ^{1/2}] (chosen later), 
  G = {ξ ∈ ℝ : |F(ξ)| > ε},  T_i = log⁺(|F_i|/ε),  Z = T_1 + T_2,  Q = |F_1|² − |F_2|²,  T_Q = log⁺(|Q|/ε²).
G is open and |G| ≤ |Σ| + δ/ε² ≤ T + 1. All these functions are ≤ C T, because log(1/ε) ≤ 33T + C.

## 1. Tools
Λφ(ξ) = (1/π) PV∫(φ(ξ) − φ(y))(ξ−y)^{−2}dy; −Λ generates the Cauchy process X_t. For an open set O of finite measure let τ_O be the exit time and u_O(ξ) = E_ξτ_O. By rearrangement (Brascamp–Lieb–Luttinger) u_O ≤ |O|/2.

**Lemma 1.** Let H ≢ 0 be the Fourier transform of a function (in L¹) which vanishes off an interval of length b, c > 0, φ = log⁺(|H|/c). Then φ is Lipschitz with compact support and Λφ ≤ πb a.e.
*Proof.* H is entire and tends to 0 on ℝ; this gives the first statement (φ is piecewise smooth, |φ′| ≤ |H′|/c). After a modulation the interval is [−b/2,b/2], so |H(z)|e^{−πb|Im z|} is bounded, and with w = log|H| on ℝ we have log|H(ξ±iy)| ≤ P_y[w](ξ) + πby, y > 0 (Poisson–Jensen inequality in both half-planes). Let H(ξ) ≠ 0. Then log|H| is harmonic near ξ; subtract log|H(ξ)|, divide by y and let y → 0: the two one-sided normal derivatives, whose sum is 0, are both ≤ −Λw(ξ) + πb. So Λw(ξ) ≤ πb. If |H(ξ)| > c, then φ − (w − log c) is ≥ 0 and vanishes at ξ, so Λφ(ξ) ≤ Λw(ξ) ≤ πb. If |H(ξ)| < c, then φ = 0 near ξ and Λφ(ξ) = −(1/π)∫φ(y)(ξ−y)^{−2}dy ≤ 0. The points with |H| = c are isolated. ∎

**Lemma 2.** If φ is Lipschitz with compact support, Λφ ≤ κ a.e. (κ ≥ 0 a constant) and O is open, |O| < ∞, then φ(ξ) ≤ E_ξφ(X_{τ_O}) + κu_O(ξ); more generally E_μφ(X_0) ≤ E_μφ(X_{τ_O}) + κE_μτ_O for every initial law μ.
*Proof.* For φ ∈ C_c^∞ this is Dynkin's formula. In general mollify: Λ(φ∗ρ_n) = (Λφ)∗ρ_n ≤ κ, and φ∗ρ_n → φ uniformly. ∎

Lemma 1 applies to F_i with b = s_i. It applies to Q with b = 2s_1: Q = F_1F_1^♯ − F_2F_2^♯ on ℝ is the transform of f_1∗f̃_1 − f_2∗f̃_2 (f̃(t) = conj f(−t)), which vanishes off [−s_1,s_1]. So
 (1.1) ΛT_i ≤ πs_i, ΛT_Q ≤ 2πs_1, hence ΛZ ≤ π, a.e. on ℝ.
Off G we have |F_1+F_2| ≤ ε. Hence there
 (1.2) |T_1 − T_2| ≤ log 2 and T_Q ≤ T_2 + 2,
since |F_1| ≤ |F_2| + ε ≤ 2max(|F_2|,ε), and |Q| = |Re(F·conj(F_1−F_2))| ≤ ε(2|F_2| + ε) ≤ 3ε·max(|F_2|,ε).

## 2. The ghost set
For K ≥ 2 let N_K = {ξ ∉ G : Z(ξ) > 2K}. For ξ ∈ N_K both |F_i(ξ)| ≥ e^{K−1}ε by (1.2), so |F/F_2| ≤ e^{1−K} < ½ and ϑ := Arg(1 − F/F_2) is smooth near N_K, |ϑ| ≤ 6e^{−K} on N_K.

**Lemma 3.** ΛZ ≤ −2πh + ϑ′ a.e. on N_K.
*Proof.* p = F_1F_2^♯ equals F_1·conj F_2 on ℝ and is the transform of a function whose exponentials are e((x_2−x_1)ξ) with x_i ∈ J_i, x_2 − x_1 ∈ [h,1+h]. So p = e(hξ)p̃(ξ), with p̃ bounded and analytic in {Im z > 0} and |p̃| = |F_1F_2| on ℝ. Let w = log|F_1F_2| on ℝ. As in Lemma 1, log|p̃(ξ+iy)| ≤ P_y[w](ξ) gives ∂_y log|p̃|(ξ) ≤ −Λw(ξ) where p̃(ξ) ≠ 0. By the Cauchy–Riemann equations ∂_y log|p̃| = −(arg p̃)′; so Λw ≤ (arg p̃)′ = (arg p)′ − 2πh. On N_K, F_1 = −F_2(1 − F/F_2), so p = −|F_2|²(1 − F/F_2) and arg p = π + ϑ mod 2π. Finally Z ≥ w − 2log ε with equality on N_K, so ΛZ ≤ Λw there. ∎

**Lemma 4 (counting).** Let ξ_0 ∈ ℝ. One can choose ε ∈ [δ^{1/2}, 2δ^{1/2}] and K ∈ [C log T, C log T + 1] such that the part of N_K in |ξ−ξ_0| ≤ T^{10} is a union of at most T^{C_1} intervals (C_1 does not depend on the constant C in K).
*Proof.* Let H be one of F, F_1, F_2, I an interval of length 1 with centre c_I, and c = δ^{1/2}. *Claim:* ∫_I|(log⁺(|H|/c))′| ≤ CT². If |H| ≤ c on I this is clear. Otherwise |H(ξ_1)| > c for some ξ_1 ∈ I, while |H| ≤ e^C for |z−c_I| ≤ 16 (put the origin of the t-axis into the convex hull of J_1 ∪ J_2; then |H(z)| ≤ ‖f‖_1e^{2π(1+h)|Im z|}). Let z_1,…,z_n be the zeros of H in |z−c_I| < 8 and B = ∏(z−z_j). By Jensen's formula n ≤ C log(e^C/c) ≤ CT. The function g = log|H/B| is harmonic for |z−c_I| < 8, g ≤ C there (|B| ≥ 8^n on |z−c_I| = 16), and g(ξ_1) ≥ log c − n log 9 ≥ −CT; by Harnack's inequality |g|, |g′| ≤ CT on I. If ξ ∈ I and |H(ξ)| > c, then Σ_jlog|ξ−z_j| ≥ log c − g(ξ) ≥ −CT; every term is ≤ log 9 and n ≤ CT, so |ξ−z_j| ≥ e^{−CT} for each j. Hence the integral of |(log|H|)′| over {|H| > c} ∩ I is at most Σ_j∫_{|ξ−z_j| ≥ e^{−CT}, ξ∈I}|ξ−z_j|^{−1}dξ + CT ≤ n·CT + CT ≤ CT².
By the coarea formula the number of solutions in I of |F| = ε, integrated over log ε ∈ [log δ^{1/2}, log 2δ^{1/2}], is ≤ CT²; so for a suitable ε there are at most T^{C} solutions in |ξ−ξ_0| ≤ T^{10}. For this ε ≥ c the function Z has variation ≤ CT² on every I; so for a suitable K in the given interval Z = 2K has at most T^C solutions in |ξ−ξ_0| ≤ T^{10}. The end points of the components of N_K are among all these solutions. ∎

**Lemma 5.** With ε, K as in Lemma 4 (C in K large) and ξ_0 ∈ ℝ: |N_K ∩ [ξ_0−T³, ξ_0+T³]| ≤ |G|/(2h) + C.
*Proof.* Let φ = (Z−2K)⁺. It is Lipschitz with compact support, φ ≤ CT. As in the proof of Lemma 1, Λφ ≤ ΛZ a.e. on {Z > 2K} and Λφ ≤ 0 a.e. on {Z < 2K}. Let χ_R(ξ) = χ((ξ−ξ_0)/R) with a smooth even χ, 1_{[−1,1]} ≤ χ ≤ 1_{[−2,2]}, non-increasing on [0,∞); |Λχ_R(ξ)| ≤ (C/R)min(1,R²/|ξ−ξ_0|²). Λ is symmetric, so by (1.1) on G and Lemma 3 on N_K, for T ≤ R ≤ T^9,
  ∫φΛχ_R = ∫χ_RΛφ ≤ π|G| − 2πh∫_{N_K}χ_R + ∫_{N_K}χ_Rϑ′.
By Lemma 4 and an integration by parts on each of the at most T^{C_1} intervals the last integral is at most C T^{C_1}e^{−K} ≤ 1. Let μ(R) = |{φ > 0} ∩ [ξ_0−R,ξ_0+R]|; as {φ > 0} ⊂ G ∪ N_K,
 (2.1) 2πhμ(R) ≤ (π+2πh)|G| + 1 + (CT/R)Σ_{k≥0}4^{−k}μ(2^{k+1}R).
Since μ(r) ≤ 2r, the sum is ≤ CR, so μ(R) ≤ CT for T ≤ R ≤ T^9. Put this into (2.1) for R = T³ and the terms with 2^{k+1}R ≤ T^9; the other terms contribute at most (CT/R)·Σ4^{−k}2^{k+2}R ≤ CT·T^{−5}. So |∫φΛχ_R| ≤ (CT/T³)(CT) + 1 ≤ C, and the displayed inequality gives 2πh|N_K ∩ [ξ_0−T³,ξ_0+T³]| ≤ π|G| + C. ∎

## 3. End of the proof
Since ∫_Σ|F|² = 1−δ ≥ ½ there is ξ_0 with |F(ξ_0)| ≥ (2T)^{−1/2}. Put A = log(|F(ξ_0)|/ε), so that log(1/δ) ≤ 2A + C log T. Let ε, K be as in Lemmas 4, 5, and
  O = {ξ : |ξ−ξ_0| < T³ and (|F(ξ)| > ε or Z(ξ) > 2K)}, an open set containing ξ_0 (if A > 0),
  |O| ≤ |G| + |N_K ∩ [ξ_0−T³,ξ_0+T³]| ≤ (1 + 1/(2h))T + C.
At the time τ_O either |X−ξ_0| ≥ T³, which has probability ≤ C E τ_O/T³ ≤ C/T² (Dynkin's formula for 1−χ_{T³/2}), or T_2(X_{τ_O}) ≤ 2K. As T_2 ≤ CT,
 (3.1) E_{ξ_0}T_2(X_{τ_O}) ≤ 2K + C ≤ C log T.
*Case 1:* ||F_1(ξ_0)| − |F_2(ξ_0)|| ≥ ¼|F(ξ_0)|. Then |Q(ξ_0)| = (|F_1|+|F_2|)·||F_1|−|F_2|| ≥ ¼|F(ξ_0)|², so T_Q(ξ_0) ≥ 2A − 2. Let τ_G ≤ τ_O be the exit time from G ∩ (ξ_0−T³,ξ_0+T³). Lemma 2 for T_Q (κ = 2πs_1), (1.2) (outside G; the exit from the window is treated as in (3.1), T_Q ≤ CT), and then Lemma 2 for T_2 (κ = πs_2) from the time τ_G to τ_O give
  2A − 2 ≤ 2πs_1E τ_G + E T_2(X_{τ_G}) + C ≤ 2πs_1E τ_G + πs_2E(τ_O − τ_G) + C log T.
Here E τ_G ≤ |G|/2 and E τ_O ≤ |O|/2; the coefficient 2s_1 − s_2 of E τ_G is positive, so
  2A ≤ ½π(2s_1−s_2)|G| + ½πs_2|O| + C log T ≤ ½π(2s_1 + s_2/(2h))T + C log T ≤ π(s_1+s_2)T + C log T, because h ≥ ¼.
*Case 2:* ||F_1(ξ_0)| − |F_2(ξ_0)|| < ¼|F(ξ_0)|. As max|F_i(ξ_0)| ≥ ½|F(ξ_0)|, we get |F_2(ξ_0)| ≥ ¼|F(ξ_0)|, T_2(ξ_0) ≥ A − 2, and by Lemma 2 for T_2 and (3.1)
  A − 2 ≤ ½πs_2|O| + C log T ≤ ½πs_2(1 + 1/(2h))T + C log T ≤ ½πT + C log T,
because h ≥ s_2/(2s_1) means s_2(1+1/(2h)) ≤ s_2 + s_1 = 1.
In both cases log(1/δ) ≤ 2A + C log T ≤ πT + C log T. ∎

## 4. Smaller distances
For h > 0 put V(h) = (1+2h)·artanh sin(π/(2(1+2h))); V is decreasing, V(h) → π/2 as h → ∞, V(h) = log(2/(πh)) + o(1) as h → 0.

**Theorem U′.** Let J_1, J_2, S, Σ, l, T be as in Theorem U (l_1 ≥ l_2, any distance d > 0), s_2 = l_2/l, h = d/l. If
 (4.1) V(h) ≤ ½π(1+4s_2) and V(h) ≤ π(1 + (½−s_2)/(1+h)),
then C(S,Σ) ≤ C(1+T)^Ce^{πT}, C = C(h).
**Corollary.** The same conclusion holds for ALL l_1 ≥ l_2 > 0 as soon as d ≥ l/4. (If s_2 ≤ 1/3, then s_2/(2s_1) ≤ 1/4 and Theorem U applies; if s_2 > 1/3, then V(h) ≤ V(1/4) = 1.975… < π, and (4.1) holds, since ½π(1+4/3) = 3.66… and s_2 ≤ ½.)

Notation and normalization (l = 1, T large) as before; ε = δ^{1/2}, K = C log T, W_r = (ξ_0−r, ξ_0+r). For open G of finite measure let f_G = π1_G − 2πh1_{ℝ∖G} and v_G(ξ) = sup_τE_ξ∫_0^τf_G(X_t)dt (τ = stopping times with E_ξτ < ∞).

**Lemma 6.** v_G ≤ V(h)|G|.
*Proof.* Let P_t be the semigroup of X, w_0 = 0, w_{n+1} = (P_tw_n + ∫_0^tP_rf_Gdr)⁺; w_n increases with n, and w_n → v_G as n → ∞ and then t = 2^{−k} → 0. Let G* = (−|G|/2,|G|/2), and w_n* the functions for G*; they are symmetric and non-increasing on [0,∞). By induction ∫_Ew_n ≤ ∫_{E*}w_n* for every E of finite measure, E* = (−|E|/2,|E|/2): ∫_Ew_{n+1} is the supremum of ∫_{E′}(P_tw_n + ∫_0^tP_rf_Gdr) over E′ ⊂ E; f_G = π(1+2h)1_G − 2πh; by Riesz' inequality ∫_{E′}P_r1_G ≤ ∫_{E′*}P_r1_{G*}, and ∫_{E′}P_tw_n = ∫w_nP_t1_{E′} ≤ ∫w_n^{sym}P_t1_{E′*} ≤ ∫w_n*P_t1_{E′*} (w^{sym} = symmetric rearrangement; P_t1_{E′*} is symmetric and decreasing, so the induction hypothesis applies). Letting |E| → 0 we get sup w_n ≤ w_n*(0) and v_G ≤ v_{G*}(0).
For G = (−b,b), b = |G|/2: let ρ = b/sin(πh/(1+2h)) and v(ξ) = E_ξ∫_0^{τ}f_G, τ = exit time of (−ρ,ρ), v = 0 outside. The Green function of (−ρ,ρ) at 0 is π^{−1}arcosh(ρ/|y|), so v(0) = 2(1+2h)∫_0^b arcosh(ρ/y)dy − 2πhρ = 2(1+2h)[b·arcosh(ρ/b) + ρ arcsin(b/ρ)] − 2πhρ = 2b(1+2h)arcosh(ρ/b) = |G|V(h) (arcosh(1/cos x) = artanh sin x). The choice of ρ makes the coefficient of (ρ−|ξ|)^{1/2} at ±ρ vanish (∫_{−ρ}^{ρ}f_G(y)(ρ²−y²)^{−1/2}dy = 2π(1+2h)arcsin(b/ρ) − 2π²h = 0). So v is continuously differentiable, v′ = 0 outside (−ρ,ρ), and Λv′ = −π(1+2h)(δ_b − δ_{−b}) in (−ρ,ρ); hence v′(ξ) = −π(1+2h)(g(ξ,b) − g(ξ,−b)) ≤ 0 for ξ > 0 (g = Green function of (−ρ,ρ)), and v ≥ 0. Moreover Λv ≥ f_G on ℝ (outside [−ρ,ρ] one has Λv = −π^{−1}∫v(y)(ξ−y)^{−2}dy, increasing in |ξ|, and continuous at ±ρ with value −2πh). By Dynkin's formula E∫_0^τf_G ≤ E∫_0^τΛv = v(0) − Ev(X_τ) ≤ v(0) for every τ. ∎

**Lemma 7.** Z(ξ) ≤ v_G(ξ) + C log T for ξ ∈ W_{T³/2}, where G = {|F| > ε}.
*Proof.* Let κ_1, κ_2, κ_3 be smooth with values in [0,1]: κ_1(r) = 1 for r ≤ 0, = 0 for r ≥ log 2; κ_2(r) = 0 for r ≤ 0, = 1 for r ≥ 2; κ_3 = 1 on [−1,1], = 0 off [−2,2]; and
  χ_N(ξ) = κ_1(log(|F|/ε))·κ_2(Z−2K)·κ_3((ξ−ξ_0)/T³).
On {χ_N > 0} we have |F| ≤ 2ε and Z > 2K, so |F_i| ≥ e^{K−2}ε, |F/F_2| ≤ 2e^{2−K}, |ϑ| ≤ Ce^{−K}, and Lemma 3 holds with the same proof. Together with ΛZ ≤ π this gives a.e. on W_{2T³}
 (4.2) ΛZ ≤ (1−χ_N)π + χ_N(−2πh + ϑ′) ≤ f_G + ϑ′χ_N on {Z ≥ 2K+2} ∩ W_{T³},
because χ_N = 1 there if |F| ≤ ε. Put q = ϑχ_N, a Lipschitz function with support in W_{2T³}, |q| ≤ Ce^{−K}, |q′| ≤ e^{CT} (on {χ_N>0} the |F_i| are ≥ ε ≥ e^{−CT}). Let ζ_1 = −𝓗q, 𝓗 = Hilbert transform; as Λ = 𝓗∂ and 𝓗² = −1, Λζ_1 = q′; and |ζ_1| ≤ C sup|q|·(1 + log(T³ sup|q′|/sup|q|)) ≤ CTe^{−K} ≤ ¼. Let ζ_2 be the Green potential of |ϑχ_N′| in W_{2T³}: Λζ_2 = |ϑχ_N′| in W_{2T³}, ζ_2 = 0 outside. By the claim in the proof of Lemma 4 (for F, F_1, F_2, on 4T³ intervals of length 1) ∫|ϑχ_N′| ≤ Ce^{−K}T^5; since |ϑχ_N′| ≤ e^{CT} and the Green function is ≤ C + log⁺(T³/|ξ−y|), 0 ≤ ζ_2 ≤ CT·e^{−K}T^5 + e^{−T} ≤ ¼ if K = C log T with C large. So φ = Z − ζ_1 − ζ_2 satisfies on O′ = {Z > 2K+2} ∩ W_{T³}
  Λφ ≤ f_G + ϑ′χ_N − (ϑχ_N)′ − |ϑχ_N′| ≤ f_G.
Dynkin's formula (φ is Lipschitz near O′, Λφ ∈ L²_loc, and the occupation density of X up to τ_{O′} is in L²; mollify) gives φ(ξ) ≤ E_ξφ(X_{τ_{O′}}) + E_ξ∫_0^{τ_{O′}}f_G ≤ E_ξφ(X_{τ_{O′}}) + v_G(ξ). At τ_{O′} either Z ≤ 2K+2, or X has left W_{T³}. The second event has probability ≤ CT^{−3}E_ξτ_{O′}, and Z ≤ CT. Finally E_ξτ_{O′} ≤ CT: applying the last inequality with φ ≥ −1, 0 ≤ C log T + 1 + CT·CT^{−3}E τ_{O′} + π(1+2h)E|{t<τ_{O′}: X_t ∈ G}| − 2πhE τ_{O′}, and the time spent in G before leaving W_{T³} has mean ≤ C|G| log T (Green function of W_{T³}). So E τ_{O′} ≤ C T log T, which is enough. ∎

**End of the proof of Theorem U′.** Let ξ_0, A be as in Section 3 (with ε = δ^{1/2}), τ_G = exit time of G ∩ W_{T³}, u = E_{ξ_0}τ_G ≤ |G|/2. As in (3.1), X_{τ_G} ∈ W_{T³/2} up to probability C/T². The strategy "continue at least until τ_G" gives v_G(ξ_0) ≥ πu + E v_G(X_{τ_G}). By (1.2) 2T_2 ≤ Z + 1 off G, so with Lemma 7
 (4.3) E T_2(X_{τ_G}) ≤ ½E v_G(X_{τ_G}) + C log T ≤ ½(v_G(ξ_0) − πu) + C log T.
*Case 1* of Section 3: 2A ≤ 2πs_1u + E T_2(X_{τ_G}) + C ≤ ½v_G(ξ_0) + π(2s_1−½)u + C log T. Here 2s_1 − ½ > 0, u ≤ |G|/2, |G| ≤ T+1, and by Lemma 6 2A ≤ ½T[V(h) + π(2s_1−½)] + C log T ≤ πT + C log T by the first condition in (4.1) (2π − π(2s_1−½) = ½π(1+4s_2)).
*Case 2:* T_2(ξ_0) ≥ A − 2, so by Lemma 2 and (4.3) A ≤ ½v_G(ξ_0) − π(½−s_2)u + C log T. Moreover log⁺(|F|/ε) vanishes off G and F has its spectrum in an interval of length 1+h, so Lemmas 1, 2 give A ≤ π(1+h)u + CT·CT^{−2}. Hence A(1 + (½−s_2)/(1+h)) ≤ ½V(h)T + C log T, and A ≤ ½πT + C log T by the second condition in (4.1). ∎
