Curated by Paata Ivanisvili

# N131, Constructor B: uniformity for all measurable sets

Wednesday 30 December 2026. First version saved at about 12:50 PM PT (the 45-minute deadline was missed: nothing had been saved before).
Notation: E(S,Σ) = log(1/δ(S,Σ)), T = |S||Σ|. (N): δ ≥ c_0e^{−C_0T}. (R): reduction of the sheet. κ* = limsup sup E/T.
Goal (U): if A(S,Σ) ≤ |S||Σ|/2 for all pairs of finite unions, then κ* = π. Status: (U) is NOT proved. Proved here (checked only by the author): Theorem U1 (localization), Proposition U2 (quantitative reduction), Theorem U4 (arbitrary dust of small measure is harmless; it uses the finite case as a hypothesis). Section 6: what is missing (state before Section 8). Section 8 (new, about 3 PM): a removal lemma for short pieces; one porous scale (Theorem U12); a tight part plus any number of isolated small pieces in BOTH sets (Theorem U13, this is case (b) at one scale).

## 1. Localization with arbitrary sets on both sides [proved]
**Theorem U1.** For every ε ∈ (0,1] there are R, C < ∞ such that for all measurable S, Σ of finite measure, T = |S||Σ| ≥ 1, and every ℓ > 0 there is S′ ⊂ S, contained in at most C·|Σ+[0,T/ℓ]|/|Σ| intervals of length ℓ, with
  δ(S,Σ) ≥ C^{-1}e^{−εT}δ(S′,Σ).
The same with S and Σ exchanged. No numbers of components occur.
*Proof.* Let F ∈ PW_Σ be extremal, ‖F‖ = 1, ∫_{ℝ∖S}|F|² = δ. Let k = ⌈C_0T⌉+2, 0 < β ≤ 1/(4C_0+12) with kπ²β²/10 ≤ εT/2 for all T ≥ 1, and R = 4e/(πβ). Divide ℝ into intervals w of length ℓ with centres c_w, and put
  φ_w(x) = (sin(πβ(x−c_w)/ℓ)/(πβ(x−c_w)/ℓ))^k.
φ_w^ is supported in an interval of length kβ/ℓ ≤ T/ℓ. On w: |πβ(x−c_w)/ℓ| ≤ πβ/2 ≤ 1, so φ_w² ≥ e^{−2k(πβ/2)²/5} ≥ e^{−εT/2}. For |x−c_w| ≥ Rℓ/2: φ_w(x)² ≤ (πβ|x−c_w|/ℓ)^{−2k} ≤ (2e)^{−2k}(Rℓ/(2|x−c_w|))^{2k}. Hence Σ_wφ_w² ≤ C on ℝ, and Σ_wφ_w²1_{ℝ∖Rw} ≤ Ce^{−2C_0T} (Rw = the interval of length Rℓ with the same centre).
Fφ_w has its spectrum in a translate of Σ+[0,T/ℓ]. (N) for this set and S∩Rw gives
 (1.1) e^{−εT/2}∫_w|F|² ≤ c_0^{-1}exp(C_0|S∩Rw||Σ+[0,T/ℓ]|)·(∫_{ℝ∖S}|F|²φ_w²+∫_{ℝ∖Rw}|F|²φ_w²).
Call w *poor* if C_0|S∩Rw||Σ+[0,T/ℓ]| ≤ εT/2. We sum (1.1) over the poor w: Σ_{poor}∫_w|F|² ≤ Ce^{εT}(δ+e^{−2C_0T}) ≤ C′e^{εT}δ. Let S′ be the part of S in the other intervals. Then ∫_{ℝ∖S′}|F|² ≤ (1+C′)e^{εT}δ, which is the claim. Since Σ_w|S∩Rw| ≤ (R+1)|S|, the number of the other intervals is ≤ 2C_0(R+1)|S||Σ+[0,T/ℓ]|/(εT). ∎

*Consequences.* (a) If Σ lies in N intervals of length |Σ|, then S may be replaced by a set in at most C_εN intervals of length |S|. So "Σ tight ⇒ S tight", and the numbers of unit windows of the two sets are comparable up to C_ε. (b) (1.1) is a pointwise bound: log(∫_w|F|²/δ) ≤ εT+C_0|S∩Rw||Σ+[0,T/ℓ]|+C for every scale ℓ.

## 2. A refuted form of idea (1) [proved]
"Adding a set Σ′ of small measure θ|Σ| to Σ costs at most ω(θ)T, ω(0+) = 0" is FALSE. S an interval, |S| = 1, Σ_1 = comb of q teeth in (0,L), gaps of relative size τ, Σ′ = the gaps: |Σ′| ≤ τL, E(S,Σ_1∪Σ′) = πL(1+o(1)), but by Theorem 14 E(S,Σ_1) ≤ (1+η)(L/q)·2log cot(πτ/4)+C(q,η,τ). For fixed τ and large q this is a small fraction of L.
So only the form with π|S||Σ_1| in the place of E(S,Σ_1) can be true: E(S,Σ_1∪Σ′) ≤ (π+ε)|S||Σ_1|+C|S||Σ′|+C(ε).

## 3. Plan
(P1) near-optimal pairs: every part of S of measure θ|S| must contribute ≥ (κ*−ε)θT (running maximum of e(T)−(κ*−ε)T). (P2) decoupling at distance D costs only εT if |Σ+[0,AT/D]| ≤ (1+ε)|Σ|; with (P1) this forces S to be connected at the scale AT/h, h = regularity scale of Σ, and conversely. (P3) What remains are pairs with J → ∞ unit windows in both sets. For them an additional inequality is needed; to be isolated.

## 4. Quantitative form of the reduction (R) [proved]
**Proposition U2.** For ε ∈ (0,1] there are c > 0, C < ∞: let T = |S||Σ| ≥ C, and let Σ lie in N ≤ cT intervals of length ≤ B|Σ|, B ≥ 1. Then there is a union S* of at most CBTe^{CN} intervals with |S*| ≤ (1+ε)|S| and δ(S,Σ) ≥ C^{-1}e^{−εT}δ(S*,Σ). (Also with S, Σ exchanged.)
*Proof.* F extremal, ‖F‖ = 1, F = ΣF_j over the N intervals (made disjoint), G_j = F_j up to a modulation, spectrum in [−B|Σ|/2,B|Σ|/2]. θ = ε/4, Λ = log(2C_1/θ) (C_1 from (TN)), X = 16C_0ΛN/ε, M = ⌈2C_0T/X⌉, windows w of length ℓ = e^{−X}/(πeB|Σ|), S* = union of the w with |S∩w| > (1−θ)|w|.
Taylor polynomials of degree < M on w: the sum over w of the errors is ≤ NM²(πeB|Σ|ℓ/M)^{2M} ≤ NM²e^{−2XM} ≤ e^{−2C_0T}. The sum p_w of the N polynomials times exponentials has NM ≤ 2C_0TN/X+N coefficients. If |w∖S| ≥ θ|w|, (TN) gives ∫_w|p_w|² ≤ (2/θ)e^{2ΛNM}∫_{w∖S}|p_w|², and 2ΛNM ≤ εT/4+2ΛN ≤ εT/2 for N ≤ εT/(8Λ).
Summation over these w: ∫_{ℝ∖S*}|F|² ≤ C_εe^{εT/2}(δ+e^{−2C_0T}) ≤ C′e^{εT/2}δ. The number of windows is ≤ 2|S|/ℓ = 2πeBTe^X. ∎
*Consequence.* If both sets lie in at most c(ε)T intervals of length ≤ e^{εT} times their measure, both may be replaced by unions of at most e^{3εT} intervals.

## 5. Dust of small measure is harmless [proved, if the finite case is known]
(FC) A(S,Σ) ≤ |S||Σ|/2 for all finite unions of intervals S, Σ. By Theorem 5(ii) of round 3, (FC) gives δ(S,Σ) ≥ c(M,N,ε)e^{−(π+ε)|S||Σ|} if S, Σ have at most M, N components.
**Theorem U4.** Assume (FC). For all ε ∈ (0,1], K ≥ 1 there are θ > 0, C < ∞: if Σ = Σ_1∪Σ′, Σ_1 is contained in K intervals of length ≤ K|Σ| (any positions) and |Σ′| ≤ θ|Σ|, Σ′ measurable and otherwise ARBITRARY, then C(S,Σ) ≤ Ce^{(π+ε)|S||Σ|} for EVERY measurable S of finite measure. The same with S and Σ exchanged.
*Used:* (N), (TN); (NT) ∫_{𝕋∖E}|p|² ≥ e^{−C_N|E|·n}∫_𝕋|p|² for trigonometric polynomials p with n terms and |E| ≤ 2/3, C_N = 9log 2 (paper abn-constant, Prop. "largeF"); (Z) an exponential sum ΣP_j(z)e^{ω_jz} ≢ 0 of order N′ = Σ(deg P_j+1), |ω_j| ≤ Ω, has at most 3(N′−1)+4rΩ zeros in a disc of radius r (Tijdeman).

**5.0 Constants**, in the order of choice; none depends on a later one: ε_1, κ, θ_1 (from ε); μ = ε_1/(8KΛ_1), Λ_1 = log(2C_1/θ_1); A = 18log 2; c_1 = (μ/(2πeK))e^{−(A+1)/(2μ)}; Q = 4/c_1, Q_2 = 32/c_1; η_5 = θ_1/(200π); q_1 = ⌈1/η_5⌉^{Q_2}; η_3 = 1/(8q_1); η_2 = κ²η_3/(384Q_2²q_1); σ = η_2/(4η_5); C_5 = C_5(θ_1,σ) in (5.5);
μ′ = ε_1/(8Q log C_5); c_3 = (μ′/(2πec_1))e^{−(A+4)/(2μ′)}; B_* = K(8K/c_3+2); at last α, then θ, then n_0. So α is small compared with all the other numbers.

**5.1 Periodization.** Dilate so that |S| = α; n := |Σ| = T/α ≥ n_0 (for smaller n use (N)). Let f ∈ L²(S), ρ² = ∫_{ℝ∖Σ}|f^|². We show |f^(ξ)|² ≤ Ce^{(π+ε/2)T}ρ² for all ξ; integration over Σ finishes the proof. By a modulation ξ = 0. For v ∈ [1,1+κ] (uniformly distributed) let G_v(t) = v^{1/2}Σ_kf(v(t+k)), E_v = S/v mod 1, |E_v| ≤ α,
Ĝ_v(m) = v^{−1/2}f^(m/v), Λ_v = {0}∪{m : m/v ∈ Σ}, P_v the part of G_v with frequencies in Λ_v, R_v = G_v−P_v; P_v = −R_v off E_v. Λ′_v = the m ∈ Λ_v with m/v ∉ Σ_1. ℓ = 1/⌈1/(c_1α)⌉; windows = the arcs [iℓ,(i+1)ℓ) of 𝕋; a window w is *dense* if |E_v∩w| > (1−θ_1)ℓ.
There is a v with the following properties.
(V1) #Λ_v ≤ (1+κ)³n+C_κ. (V2) ‖R_v‖² ≤ C_κρ². (V3) #Λ′_v ≤ C_κ(θn+1).
(V4) For every dense window w there is ONE k with |S∩v(w+k)| ≥ (1−2θ_1)vℓ.
(V5) Let 𝒥 be the set of intervals J = [jℓ/4,(j+1)ℓ/4) with |S∩J| ≥ ℓ/16 (#𝒥 ≤ Q_2), y_J their centres. For J, J′ ∈ 𝒥 with |y_J−y_{J′}| > η_3 and 1 ≤ q ≤ q_1: ‖q(y_J−y_{J′})/v‖ ≥ η_2.
*Proof.* As in the proof for two general sets (paper, Section 6): (V1) has probability > κ/2 (Markov, mean ≤ (1+κ)²n), and (V2), (V3) fail with probability ≤ κ/16 each (Markov for the means 3ρ²/κ and (1+κ)²θn). For y ≠ 0 and 0 < η < 1/4 the substitution u = |y|/v gives
 (5.1) P(‖y/v‖ < η, y/v not within η of 0) ≤ (8η/κ)(κ+2/|y|), and the event is empty for |y| < 1/2.
(V4): let w be dense and ρ_k = |S∩v(w+k)|/(vℓ) < 1−2θ_1 for all k. Σρ_k > 1−θ_1, so Σ_{k≠k′}ρ_kρ_{k′} ≥ Σρ_k(Σρ_k−max ρ_k) ≥ θ_1/2. The points x ∈ v(w+k), x′ ∈ v(w+k′) satisfy ‖(x−x′)/v‖ < ℓ, and (x−x′)/v is near k−k′ ≠ 0. So by (5.1) the expected number of such w is ≤ α²(40ℓ/κ)/(½θ_1ℓ²) ≤ 160α/(κθ_1c_1) ≤ κ/16.
(V5): by (5.1) with qy fails with probability ≤ Q_2²q_1·24η_2/(κη_3) ≤ κ/16. Since κ/2 > 4κ/16, a good v exists. ∎
Fix it; E = E_v, Λ = Λ_v, Λ′ = Λ′_v, Λ_1 = Λ∖Λ′ (in K intervals of length ≤ 2Kn), P = P_v/‖P_v‖, δ = ∫_{𝕋∖E}|P|². As |f^(0)|² ≤ 2‖P_v‖² ≤ 2δ^{−1}‖R_v‖², it is enough to show δ ≥ ce^{−(π+ε/2)T}. By (NT) δ ≥ e^{−AT}. We may assume that δ ≤ c′e^{−5ε_1T}.

**5.2 Dense windows.** Let w be not dense. P = P_1+P′ (frequencies in Λ_1, Λ′). On w replace the K parts of P_1, up to modulations, by Taylor polynomials of degree < M = ⌈μT⌉; the sum over all w of the errors is ≤ KM²(2πeKnℓ/M)^{2M} ≤ KM²e^{−(A+1)T}. With the terms of P′ we get exponential polynomials of order KM+#Λ′, so by (TN), summed over all w that are not dense,
 (5.2) ∫_{𝕋∖E*}|P|² ≤ Ce^{ε_1T}δ, E* = union of the dense windows, |E*| ≤ (1+2θ_1)α, at most Q windows,
because 2Λ_1(KM+#Λ′) ≤ ε_1T/4+2Λ_1C_κ(θT/α+1)+C ≤ ε_1T/2+C for small θ. (Here θ ≪ α is needed.)

**5.3 Elimination of the far frequencies.** Λ′_f = {m ∈ Λ′ : dist(m,Λ_1) > n} = {m_1,…,m_b}, b ≤ C_κ(θn+1). Let h_j be independent, uniform on [1/n,2/n], τ_h g(t) = g(t+h), 𝒬 = Π_{j≤b}(1−e(−m_jh_j)τ_{h_j}). 𝒬 multiplies e(mt) by 𝔮(m) = Π_j(1−e((m−m_j)h_j)); so it kills all m_j.
For m ∈ Λ_1 the number (m−m_j)h_j is uniform on an interval of length > 1; since ∫_0^1log|1−e(x)|dx = 0, the mean of log|𝔮(m)|² is ≥ −C_2b, and log|𝔮(m)|² ≤ 2b log 2. By Markov |𝔮(m)|² ≥ e^{−C_3b} with probability ≥ 3/4. So for some choice of the h_j: ‖𝒬P‖² ≥ ½e^{−C_3b}‖P_1‖².
𝒬P(t) is a sum of 2^b terms ±P(t+s), 0 ≤ s ≤ 2b/n. With E^♭ = E*+[−2b/n,0]: ∫_{𝕋∖E^♭}|𝒬P|² ≤ 4^b∫_{𝕋∖E*}|P|².
*‖P_1‖ is not too small:* let x = exp(−C_Nα#Λ′) ≥ ce^{−ε_1T/2}. If ‖P_1‖² < x/4, then (NT) for P′ gives ¾x ≤ ∫_{𝕋∖E}|P′|² ≤ 2δ+x/2, so δ ≥ x/8, which was excluded. Hence, for θ small, P_2 = 𝒬P/‖𝒬P‖ satisfies
 (5.3) ∫_{𝕋∖E^♭}|P_2|² ≤ δ_2 := Ce^{2ε_1T}δ; |E^♭| ≤ (1+3θ_1)α, E^♭ consists of at most Q arcs of length ≤ 2ℓ; the frequencies of P_2 lie in Λ_a = Λ∖Λ′_f, which is contained in K intervals of length ≤ 4Kn.

**5.4 Position of the arcs.** Let a run through the arcs of E^♭ (at most Q), t_a ∈ 𝕋 the centres, g = 1_{E^♭}P_2 = Σ_ag_a, g_a supported on the arc a. By (V4) the interval v(w+k) belonging to a dense window meets some J ∈ 𝒥 (otherwise |S∩v(w+k)| < (4v+2)ℓ/16 < ½vℓ); hence ‖t_a−y_J/v‖ ≤ 4ℓ for some J = J(a) ∈ 𝒥.
By Dirichlet's theorem there is 1 ≤ q ≤ q_1 with ‖qy_J/v‖ ≤ η_5 for all J ∈ 𝒥. As ℓ is small, t_a = (j_a+β_a)/q mod 1 with j_a ∈ ℤ/q, |β_a| ≤ 2η_5.
 (5.4) If j_a ≠ j_{a′}, then |β_a−β_{a′}| ≥ η_2/2.
*Proof.* Let J = J(a), J′ = J(a′). If |y_J−y_{J′}| ≤ η_3, then ‖(j_a−j_{a′})/q‖ ≤ η_3+8ℓ+4η_5/q < 1/q, so j_a = j_{a′}. If |y_J−y_{J′}| > η_3, then |β_a−β_{a′}| = ‖q(t_a−t_{a′})‖ ≥ η_2−8qℓ ≥ η_2/2 by (V5). ∎
(Here the randomness of v is used. Without it the lemma below is false: p(m) = 1−(−1)^m vanishes on half of the integers.)

**5.5 Lemma D (Turán's lemma on blocks of integers).** M′ = ⌈μ′T⌉, N_0 = QM′, b_3 = ⌊c_3n⌋. Let p(m) = Σ_ae(−mt_a)p_a(m), p_a polynomials of degree < M′, u a block of b_3 consecutive integers, Z ⊂ u, #Z ≥ θ_1b_3. Then Σ_{m∈u}|p(m)|² ≤ C·C_5^{2N_0}Σ_{m∈Z}|p(m)|².
*Proof.* (i) *One class.* Some class r mod q contains ≥ θ_1b_3/q points of Z. Its elements in u are m_r+qk, 0 ≤ k ≤ b_4, b_4 ∈ [b_3/q−2,b_3/q]. For integers k, p(m_r+qk) = 𝔭(k) := Σ_ae(−kβ_a)p̃_a(k), p̃_a(k) = e(−m_rt_a)p_a(m_r+qk); 𝔭 is defined for real k and has order ≤ N_0.
Let λ² be twice the mean of |p|² over these points of Z; at least half of them satisfy |𝔭(k)| ≤ λ. |𝔭|²−λ² has order ≤ 2Q²M′ and Ω ≤ 8πη_5; by (Z) the set {k ∈ [0,b_4] : |𝔭(k)| ≤ λ} has at most 6Q²M′+16πη_5b_4+2 components, so its measure is ≥ θ_1b_3/(2q)−(6Q²M′+16πη_5b_4+2) ≥ θ_1b_4/4,
since 16πη_5 = .08θ_1 and Q²M′ is small compared with θ_1b_3/q ≥ θ_1c_3T/(2αq_1) (α small). By (TN), used twice, |𝔭| ≤ (8C_1²/θ_1)^{N_0}λ on I = [−2,b_4+2].
(ii) *Separation.* 𝔭_j = Σ_{a:j_a=j}e(−kβ_a)p̃_a(k), j ∈ ℤ/q. Let h = 1/(8η_5), z_a = e(−β_ah). For j_a ≠ j_{a′}: |z_a−z_{a′}| ≥ 4|β_a−β_{a′}|h ≥ η_2/(4η_5) = σ by (5.4). Let W(z) = Π_a(z−z_a)^{M′}, Γ_j the boundary of the union of the discs |z−z_a| < σ/3 with j_a = j, and
 L_j(z) = (2πi)^{−1}∮_{Γ_j}(W(ζ)−W(z))/(W(ζ)(ζ−z))dζ = Σ_{i<N_0}λ_iz^i.
L_j ≡ 1 to the order M′ at the z_a with j_a = j, and ≡ 0 to the order M′ at the others. So 𝔭_j(k) = Σ_iλ_i𝔭(k+ih). On Γ_j |W| ≥ (σ/3)^{N_0}, and Σ|λ_i| ≤ QN_0(12/σ)^{N_0}. For k in the right half of I use −h instead of h. As 2N_0h ≤ b_4 (α small), |𝔭_j| ≤ QN_0(12/σ)^{N_0}sup_I|𝔭| on I.
(iii) *The other classes.* For m ∈ u let k′ = (m−m_r)/q ∈ I. Since t_a = (j_a+β_a)/q mod 1, p(m) = Σ_{j∈ℤ/q}e(−(m−m_r)j/q)𝔭_j(k′). So |p(m)| ≤ q max_jsup_I|𝔭_j|. This proves the lemma with
 (5.5) C_5 = e·(12/σ)(8C_1²/θ_1). ∎

**5.6 Dense blocks.** Divide ℤ into blocks u of b_3 integers; u is dense if #(Λ_a∩u) > (1−θ_1)b_3; Λ* = union of the dense blocks. #Λ* ≤ (1+2θ_1)#Λ, and there are at most B_* dense blocks (B_* does not depend on α).
On u: g_a^(m) = e(−mt_a)H_a(m), H_a(s) = ∫g_a(t)e(−s(t−t_a))dt with |t−t_a| ≤ ℓ. Replace H_a by its Taylor polynomials of degree < M′; the sum over all blocks of the squares of the errors is ≤ QM′²(2πeℓb_3/M′)^{2M′} ≤ QM′²e^{−(A+4)T}, because ℓb_3 ≤ c_1c_3T.
For m ∉ Λ_a, g^(m) = −(1_{𝕋∖E^♭}P_2)^(m), so Σ_{m∉Λ_a}|g^(m)|² ≤ δ_2. If u is not dense, Lemma D applies to Z = u∖Λ_a. Since 2N_0log C_5 ≤ ε_1T/2+C, the sum over these u gives
 (5.6) Σ_{m∉Λ*}|g^(m)|² ≤ δ_3 := Ce^{3ε_1T}δ.

**5.7 Back to ℝ.** P_3 = Σ_{m∈Λ*}g^(m)e(mt). ‖P_3‖² ≥ ½, ∫_{𝕋∖E^♭}|P_3|² ≤ δ_3 (δ_3 is small, as δ ≤ c′e^{−5ε_1T}). The complement of E^♭ has measure ≥ ½ and at most Q components; so it contains an arc of length d ≥ 1/(2Q), and after a rotation E^♭ ⊂ [d/2,1−d/2].
Let k_d ≥ 0, ∫k_d = 1, k_d = const·(sin(πκ_0x)/(πκ_0x))^{2j}, κ_0 = 4e/(πd), j = ⌈(A+2)T⌉; ∫_{|x|≥d/4}k_d ≤ Ce^{−(A+1)T}. φ = 1_{[0,1]}∗k_d has its spectrum in [−b_φ/2,b_φ/2], b_φ = 2jκ_0 ≤ C_6QT; φ ≥ ½ on [d/2,1−d/2], 0 ≤ φ ≤ 1, and off [−d/4,1+d/4] φ is ≤ Ce^{−(A+1)T} with a rapid decay.
F(x) = P_3(x)φ(x) on ℝ: its spectrum lies in Σ^♯ = Λ*+[−b_φ/2,b_φ/2], a union of at most B_* intervals, |Σ^♯| ≤ #Λ*+B_*(C_6QT+1) ≤ (1+2θ_1)#Λ+2θ_1n, because T = αn and α ≤ θ_1/(B_*C_6Q). With S^♯ = E^♭ ⊂ [d/2,1−d/2] (at most Q intervals): ‖F‖² ≥ 1/20 and ∫_{ℝ∖S^♯}|F|² ≤ 2δ_3+Ce^{−(A+1)T} ≤ Cδ_3.
By (FC) and Theorem 5(ii) of round 3: Cδ_3 ≥ δ(S^♯,Σ^♯) ≥ c(Q,B_*,ε_1)e^{−(π+ε_1)|S^♯||Σ^♯|}, and |S^♯||Σ^♯| ≤ (1+3θ_1)α·((1+2θ_1)((1+κ)³n+C_κ)+2θ_1n) ≤ (1+ε/20)T+C for small θ_1, κ. Hence δ ≥ ce^{−(π+ε/2)T} for ε_1 ≤ ε/20. ∎

**Remarks.** (a) θ depends on K, and it is extremely small. So U4 does not cover sets whose tail outside K intervals of length K|Σ| tends to 0 slowly as K → ∞. (b) Nothing is assumed on the position or on the number of pieces of Σ′. (c) (FC) is used only for the numbers Q, B_* of components.

**Proposition U5 (θ independent of K) [proved, conditional].** Consider the finite case on the circle:
(FC_𝕋) for every ε there is α_0 > 0 such that for α ≤ α_0, every union E of Q arcs with |E| ≤ α and every Λ ⊂ ℤ with #Λ ≤ n that lies in K intervals of length Kn: ∫_𝕋|p|² ≤ C(ε,α,Q,K)e^{(π+ε)αn}∫_{𝕋∖E}|p|² for all p with frequencies in Λ.
If (FC_𝕋) holds, then Theorem U4 is true with a number θ = θ(ε) that does not depend on K.
*Proof.* Fix α = α(ε) and use only (V1)–(V3), 5.2 and 5.3. The numbers θ ≤ c(ε)α and ε_1, θ_1, κ depend only on ε; ℓ = c_1(K)α, so Q = Q(K). In 5.3 call m far if dist(m,Λ_1) > Dn, take h_j ∈ [1/(Dn),2/(Dn)] and D = D(K,ε) so large that the arcs of E* grow by at most Q·2b/(Dn) ≤ θ_1α. Then P_2 has its frequencies in K intervals of length ≤ (2K+2D)n, and it is small off Q arcs of total length ≤ (1+3θ_1)α. Apply (FC_𝕋). ∎
In (FC_𝕋) the order of the constants is what matters: α depends on ε only, not on Q and K. For α ≤ α_0(ε,Q,K) and arcs in general position it follows from (FC) (this is 5.4–5.7). For fixed α it is a statement about periodic sets S, and Λ may have an arithmetic structure (it contains pairs on ℝ×ℤ/q). It is a question about fixed shapes, but not a consequence of (FC).

## 6. What is settled, and what is missing
Assume (FC). Then the exponent is π, with a constant C(ε,K), for all pairs of measurable sets such that ONE of them lies in K intervals of length K times its measure, up to a part of relative measure θ(ε,K). (θ = 0: Proposition 13(b) of A.)
*Not settled:* pairs for which BOTH sets, for every K, have a part of relative measure > θ(ε,K) outside any K intervals of length K times the measure.
**Sufficient additional statements** (each one, together with (FC) where indicated, gives κ* = π).
(X1) [with (FC)] *Tightness:* for every ε there are K, C such that every pair with T ≥ C and E(S,Σ) ≥ (π+ε)T can be replaced, at the cost e^{εT/4}, by a pair as in Theorem U4 with |S′||Σ′| ≤ (1+ε/16)T. [Then E ≤ (π+ε/4)(1+ε/16)T+εT/4+C < (π+ε)T for large T.]
(X2) [alone] *Sharp Turán lemma for small sets:* for every ε there are α > 0, C with ∫_𝕋|p|² ≤ Ce^{(π+ε)αn}∫_{𝕋∖E}|p|² for all n, all trigonometric polynomials p with n terms and all E ⊂ 𝕋, |E| ≤ α. [By 5.1 with κ small: only the number of terms and |E_v| ≤ α enter. Known: the constant 9log 2 in the place of π+ε.] Section 5 proves (X2), given (FC), for the spectra that occur there.
In (X2) spread spectra cannot be excluded by a compactness argument: (E,Λ) → (q^{−1}E,qΛ) is an exact symmetry.

## 7. Localization inequality, and spread pairs
**Theorem U7 (localization inequality) [proved].** For every ε ∈ (0,1] there are R, C such that for all measurable S, Σ of finite measure, E := E(S,Σ), and every ℓ > 0
 (7.1) E(S,Σ) ≤ (1+ε)·max_{|W|=Rℓ}E(S∩W, Σ+[0,(E+1)/ℓ])+C (maximum over intervals W),
and the same with S and Σ exchanged: E(S,Σ) ≤ (1+ε)·max_{|U|=Rr}E(S+[0,(E+1)/r], Σ∩U)+C for every r > 0.
*Proof.* Take the functions φ_w of Section 1 with k = ⌈E⌉+2 in the place of ⌈C_0T⌉+2, β ≤ 1/4 with π²β² ≤ ε, R = 4e/(πβ). φ_w^ lives on an interval of length kβ/ℓ ≤ (E+1)/ℓ, φ_w² ≥ e^{−kε/10} on w, Σ_wφ_w² ≤ C, Σ_wφ_w²1_{ℝ∖Rw} ≤ Ce^{−2E}. Let D be the largest number 1/δ(S∩Rw,Σ+[0,(E+1)/ℓ]). By the definition of δ for these pairs,
e^{−kε/10}∫_w|F|² ≤ D(∫_{ℝ∖S}|F|²φ_w²+∫_{ℝ∖Rw}|F|²φ_w²); summation over ALL w gives e^{−kε/10} ≤ CD(e^{−E}+e^{−2E}), so E ≤ log D+εE/10+C. ∎
*Remarks.* (a) No a-priori estimate is used, not even (N). The cost is εE, not εT. (b) If Σ+[0,(E+1)/ℓ] is not much larger than Σ, (7.1) says that far parts of S do not add up: only the best window counts.

**Corollary U8 [proved, assumes (FC)].** For ε, K there is C: if for some ℓ > 0 the set Σ^+ = Σ+[0,T/ℓ] lies in K intervals of length ≤ K|Σ^+|, then E(S,Σ) ≤ (π+ε)·max_{|W|=Rℓ}|S∩W|·|Σ^+|+εT+C, R = R(ε). So the exponent is π whenever in addition |S∩W||Σ^+| ≤ (1+ε)|S||Σ| for all W of length Rℓ; also with S, Σ exchanged.
*Proof.* As for U7 with k = ⌈C_0T⌉+2 (Section 1), and Proposition 13(b) of A (Theorem U4 with Σ′ = ∅) for the pairs (S∩W,Σ^+). ∎
*Example (spread pairs of unbounded complexity).* S = J intervals of length |S|/J with gaps ≥ |S|, Σ = J intervals of length |Σ|/J with gaps ≤ |Σ|, J arbitrary, also J → ∞ with T. Let ℓ = |S|/(2R). A window W of length |S|/2 meets one interval of S, so |S∩W| ≤ |S|/J; Σ^+ = Σ+[0,2R|Σ|] is an interval of length ≤ (J+1+2R)|Σ|.
So |S∩W||Σ^+| ≤ (1+(1+2R)/J)T: exponent π+2ε, uniformly in J ≥ J_0(ε); for J ≤ J_0 use Proposition 13(b).

**Theorem U9 (coarse–fine area) [proved, unconditional].** There are absolute constants R, C such that: if for some r > 0, s ≥ 1 the number G = |S+[0,s/r]|·max_{|U|=Rr}|Σ∩U| satisfies s ≥ 2C_0G+C, then E(S,Σ) ≤ 2C_0G+C. The same with S and Σ exchanged.
*Proof.* Let S_x = S∩(−∞,x), E_x = E(S_x,Σ). (7.1) with ε = 1 and exchanged roles, and (N): E_x ≤ 2C_0|S_x+[0,(E_x+1)/r]|·max_U|Σ∩U|+C′. So if E_x+1 ≤ s, then E_x ≤ 2C_0G+C′. Hence E_x never lies in the interval (2C_0G+C′,s−1], which is not empty if C ≥ C′+2. E_x is continuous in x, because ‖(P_{S_x}−P_{S_y})P_Σ‖² ≤ |S∩(x,y)||Σ| for x < y, and E_x → 0 for x → −∞. So E_x ≤ 2C_0G+C′ for all x; let x → ∞. ∎
*Meaning.* T does not occur. If at some scale the coarse version of S and the fine structure of Σ have a bounded product G, then E is bounded, however large T is (for instance S and Σ dual combs with few teeth on one side).

**Theorem U10 (any number of separated pieces) [proved, unconditional].** For every ε ∈ (0,1] there is C(ε) such that: if S, |S| < ∞, is contained in a union of intervals of length ≤ b with mutual distances ≥ τb (ANY number of them, also infinitely many), Σ is a union of N intervals and τ ≥ C(ε)N, then C(S,Σ) ≤ C(ε)e^{(π+ε)b|Σ|}. The same with S and Σ exchanged.
*Proof.* Use (7.1) with Rℓ = τb/2. A window W of length τb/2 meets at most one of the intervals; so by the theorem for one interval (O) E(S∩W,Σ^+) ≤ (π+ε)b|Σ^+|+C(ε), Σ^+ = Σ+[0,2R(E+1)/(τb)], |Σ^+| ≤ |Σ|+2RN(E+1)/(τb). Hence E ≤ (1+ε)(π+ε)(b|Σ|+2RN(E+1)/τ)+C(ε). If (1+ε)(π+ε)2RN/τ ≤ ε, this gives (1−ε)E ≤ (1+ε)(π+ε)b|Σ|+C(ε). ∎
*Comparison.* Sheet N131, "Separated pieces": the same bound for q pieces and every measurable Σ, but with distances ≥ K(q,ε)b; "an unbounded number of pieces" is listed there as open. In U10 the number of pieces of S plays no role; instead the number N of components of Σ enters, linearly.
*The condition is sharp up to a logarithm.* S = ∪_{i<q}[i,i+ρ], Σ = ∪_{m<N}[m,m+½], b = ρ ≤ 1/2, τ = (1−ρ)/ρ. Let p be a polynomial with frequencies 0, …, N−1 that is extremal for the arc [0,ρ] of 𝕋, and φ ∈ PW_{[0,1/2]} extremal for [0,q]. F = pφ ∈ PW_Σ gives for q → ∞ the bound E(S,Σ) ≥ πρ(N−1)−C log(2+N), whereas πb|Σ| = πρN/2.
So for τ ≤ cN/log N (N large, c small) the conclusion is false for small ε. This also shows that for arbitrary measurable Σ a term with the number of pieces is necessary, as in (TB) below.

**A numerical observation, and why it matters.** (code_B/blocks.py, |E| = .4) q blocks of B consecutive frequencies with gaps ≥ B: the largest exponents found are
(q,B): (3,3) 4.4 [9 consecutive: 9.2]; (4,4) 7.2 [18.3]; (5,5) 10.4 [26.4]; (6,3) 10.1 [21.0]; they are ≤ 1.27(q+B−1), i.e. they grow like the SUM q+B, not like the product qB.
**Conjecture (TB).** If X is a union of q intervals of length ≤ b with gaps ≥ τb and Y is measurable, then E(X,Y) ≤ C(τ)(b|Y|+q+1).
[For two variables, ∫∫|Σ_{k<q}e(ks)p_k(t)|², deg p_k < B, sets of measure ≤ 1/2 in 𝕋², the bound e^{C(q+B)} follows from Turán's lemma in s and then in t. The general case is open; Theorem 14 gives E ≤ C(τ)b|Y| for fixed q.]
(TB) would show that S is harmless (E ≤ ε′T) as soon as S lies in m ≤ c(ε′,τ)T intervals of length ≤ c(ε′,τ)|S| with relative gaps ≥ τ, for every Σ. It would exclude the purely spread pairs that have an isolated scale. It says nothing sharp about sets with one long cluster and a spread rest; for these one needs the constant π and a cost of the rest that is proportional to its measure.

## 8. Removal of short pieces: a tool for sets with many pieces in BOTH sets
A, A_0, A_1, …: absolute constants. Λ = |d/dξ|, u_Ω, (3), (4) as in Part V of constructor_B.md: (3) if 𝐠 is the transform of a (vector) function supported in [α,β], then ∂_ylog‖𝐠‖ ≤ −Λlog‖𝐠‖+2πβ, −∂_ylog‖𝐠‖ ≤ −Λlog‖𝐠‖−2πα on ℝ; (4) maximum principle; u_Ω ≤ |Ω|/2.

**Lemma R [proved, unconditional].** Let L_1,…,L_p,J_1,…,J_q be bounded intervals with mutual distances ≥ h > 0, |L_i| ≤ b, |J_i| ≤ b′ ≤ b, m = p+q ≥ 1; Σ^♯ a union of N ≥ 1 bounded intervals, W = |Σ^♯|. For every f ∈ L²(∪L_i∪∪J_i)
 (8.1) ∫_{∪J_i}|f|² ≤ e^D∫_{ℝ∖Σ^♯}|f^|², D = πb′(1+2b/h)(W+A_0N log(m+1)/h)+A_0log t, t = 2+m+N+(b+h)W+b/h.
*Proof.* This is the method of Part VI of constructor_B.md (Theorem 11) with η = ¼ and with explicit constants. Let ∫_{ℝ∖Σ^♯}|f^|² = 1, ‖f‖² = e^E; E ≤ At² by (N). S_1,…,S_m: the intervals from left to right, F_k = (f1_{S_k})^, F = ΣF_k. r = A_1log(m+1)/h, Σ_i = Σ^♯+(−ir,ir), so |Σ_i| ≤ W+2iNr; ‖G(ξ)‖ = norm of G(ξ+·) in L²(−r,r).
(a) *Distant groups.* Cut the family at all gaps > g_0 = A_2(E+1)²/r. As in Step B there (its constants do not depend on the number of intervals), ∫_{ξ−2r}^{ξ+2r}|F^𝒢|² ≤ 4 for ξ ∉ Σ_3 and every group 𝒢. Fix a group, call its intervals again S_1,…,S_{m′}, 𝐅 = F^𝒢; hull ⊂ [−H,H], H ≤ m(b+g_0), Hr ≤ At^A.
(b) *Ghosts.* Let m′ ≥ 2. d_k = centre of S_k, c_j = centre of the j-th gap, G_j = F_1+…+F_j, H_j = 𝐅−G_j, e_c(ξ) = e^{2πicξ}, Φ = log‖(e_{d_k}F_k)_k‖, γ = log‖u‖, χ = log‖w‖, u = (e_{c_j}G_j)_j, w = (e_{c_j}H_j)_j, Γ = ½(γ+χ). On ℝ: ΛΦ ≤ πb, ∂_yγ ≤ −Λγ−πh, −∂_yχ ≤ −Λχ−πh, Γ ≤ Φ+log m.
Off Σ_3 we have w = −u+g, ‖g‖ ≤ 2√m. Let K = A_3√m(E+1+Hr+log(m+1))²(1+1/(rh)); log K ≤ A log t. If ‖u(ξ)‖ ≥ K, then |∂_yγ−∂_yχ| ≤ (π/2)h (Step D: ‖u′‖ ≤ An²r^{−1}‖u‖ with n ≤ A(E+1+Hr+log(m+1)), ‖g′‖ ≤ A√m(E+1+Hr)/r), so ΛΓ ≤ −¾πh, and Φ ≤ Γ+2. If ‖u(ξ)‖ < K, then Φ, Γ ≤ log K+1.
Let θ be smooth, θ = 0 on Σ_3, θ = 1 off Σ_4, |Λθ| ≤ A_4/r; κ = log m+2, λ = log K+κ+2, V_0 = max(Φ,Γ−log m+κθ), V = (V_0−λ)^+, B′ = {V > 0}∖Σ_4. As κA_4/r ≤ (π/4)h for large A_1, ΛV ≤ πb1_{Σ_4}−(π/2)h1_{B′} a.e. (Step E). ∫ΛV = 0 gives |B′| ≤ 2b|Σ_4|/h.
So there is a finite union Ω of open intervals with |Ω| ≤ (1+2b/h)|Σ_4| and Φ ≤ λ+1 off Ω. For v = log‖(e_{d_k}F_k)_{k : S_k is one of the J_i}‖ we have Λv ≤ πb′ and v ≤ Φ, so by (4)
 (8.2) v ≤ λ+1+(π/2)b′(1+2b/h)|Σ_4| on ℝ. For m′ = 1 this follows from (4) on Σ_3.
(c) *L² norm on ℝ.* Let F_J = (f1_{∪J_i})^. μ ∈ C^∞, 0 ≤ μ ≤ 1, μ = 1 on ∪J_i, μ = 0 on ∪L_i and at distance ≥ h/3 from ∪J_i, |μ^{(n)}| ≤ (An²/h)^n. Then F_J = F∗k, k = μ^, |k(s)| ≤ Amh·exp(−a(h|s|)^{1/2}) for |s| ≥ 1/h (as in Step B; μ′ lives on at most 2m intervals of length ≤ h).
The part F1_{ℝ∖Σ^♯} contributes at most 1 to the L² norm of F_J; the part F1_{Σ^♯} contributes at most e^{E/2}∫_{|s|≥ϱ}|k| ≤ 1 on the set {dist(ξ,Σ^♯) ≥ ϱ}, ϱ = A_5(E+1+log(m+1))²/h. The set {dist(ξ,Σ^♯) < ϱ} is covered by At^A intervals of length 2r. There are at most m groups. With (8.2): ∫_ℝ|F_J|² ≤ 4+At^A exp(2λ+2+πb′(1+2b/h)|Σ_4|). Since |Σ_4| ≤ W+8Nr, this is (8.1). ∎

**Proposition U11 (removal against an ARBITRARY set) [proved, unconditional].** For ε ∈ (0,1] there are R, C (depending on ε) such that: let S, Σ be measurable, F ∈ L²(ℝ), ‖F‖ = 1, δ = ∫_{ℝ∖S}|F|²+∫_{ℝ∖Σ}|F^|² ≥ e^{−T_*}, T_* ≥ 1. Let h > 0, b ≥ b′ > 0, b″ = min(b′,h/2). Let 𝓌 be a set of intervals w of the partition of ℝ into intervals of length hT_*, such that S∩Rw is contained in a union of intervals L_i^w, J_i^w with mutual distances ≥ h, |L_i^w| ≤ b, |J_i^w| ≤ b′. Then
 (8.3) Σ_{w∈𝓌}∫_{w∩∪_iJ_i^w}|F|² ≤ C exp(εT_*+D)·δ, D = C·b′(1+b/h)(M+a)+C log(2+T_*+(b+h)/b″),
a = C log(2+T_*)/h, M = max|(Σ∩U)+[0,a]| over all intervals U of length RT_*/b″.
*Proof.* k = ⌈T_*⌉+2, β ≤ ¼, π²β² ≤ ε, sinc y = sin(πy)/(πy), R_0 = 4e/(πβ), R = 2R_0; u: the intervals of a partition of the frequency line into intervals of length r_1 = T_*/b″; φ_w(x) = sinc(β(x−c_w)/(hT_*))^k, ψ_u(ξ) = sinc(β(ξ−c_u)/r_1)^k. As in Sections 1, 7: φ_w² ≥ e^{−kε/10} on w, Σφ_w² ≤ C, Σφ_w²1_{ℝ∖R_0w} ≤ Ce^{−2T_*}, the same for ψ_u;
φ_w^ lives on [−1/(2h),1/(2h)], and ψ_u is the transform of a function supported in [−b″/2,b″/2], because kβ ≤ T_*.
Fix w. G = Fφ_w = j+l+g with j = G1_{S∩R_0w∩∪J_i}, l = G1_{S∩R_0w∩∪L_i}, g = the rest. f_u := the function with f_u^ = ψ_u·(j+l)^; it is supported in the b″/2-neighbourhoods of the L_i, J_i, which have distances ≥ h/2 and lengths ≤ 2b, 2b′; the part of f_u in the neighbourhoods of the J_i is the function with the transform ψ_uj^. At most R_0T_*+2 of these intervals meet R_0w.
Let Σ_u^♯ = (Σ∩U)+[−a,a], U = the interval of length RT_*/b″ with centre c_u; it contains (Σ+[−1/(2h),1/(2h)])∩R_0u and has at most |Σ_u^♯|/(2a) components, |Σ_u^♯| ≤ 2M. Lemma R gives ‖ψ_uj^‖² ≤ e^{D}∫_{ℝ∖Σ_u^♯}|f_u^|², and |f_u^| ≤ ψ_u(|G^|+|g^|). Summation over u:
e^{−kε/10}‖j‖² ≤ Ce^D(∫_{ℝ∖Σ^+}|G^|²+e^{−2T_*}‖G‖²+‖g‖²), Σ^+ = Σ+[−1/(2h),1/(2h)]. Off Σ^+ G^ = (F^1_{ℝ∖Σ})∗φ_w^, so the first integral is ≤ ‖φ_w·(F^1_{ℝ∖Σ})^∨‖². Now sum over w: the right side is ≤ Ce^D(δ+e^{−2T_*}) ≤ 2Ce^Dδ, and ‖j‖² ≥ e^{−kε/10}∫_{w∩S∩∪J_i}|F|². ∎
*Compare* with U1: there the set that counts is Σ+[0,T/ℓ]. Here Σ is enlarged only by log T/h instead of T/h, and only the part of Σ in one window of length CT/b″ counts.

**Theorem U12 (one porous scale) [proved, unconditional].** Let τ ∈ (0,1], and let S be contained in a union of intervals (ANY number) of lengths ≤ b with mutual distances ≥ τb. Then for EVERY measurable Σ with |Σ| < ∞, E = E(S,Σ):
 (8.4) E ≤ C(τ)[b·max_U|(Σ∩U)+[0,a]|+log(2+E)], a = C(τ)log(2+E)/b, U: intervals of length C(τ)(E+1)/b. The same with S and Σ exchanged.
*Proof.* (8.3) with T_* = E+1, ε = ¼, h = τb, b′ = b, no L_i, F extremal, all w: 1−δ ≤ Ce^{(E+1)/4+D}δ, so E ≤ C+E/4+D. ∎
*Corollaries.* (a) If Σ is a union of N intervals, E(S,Σ) ≤ C(τ)(b|Σ|+N log(2+N+b|Σ|)). The number of pieces of S plays no role. [This is (TB) with the number of components of Σ in the place of q, up to a logarithm. Kovrijkine's theorem for N intervals has a constant that is doubly exponential in N; here it is e^{C(N log N+b|Σ|)}, but only for sets S of this form.]
If S consists of Q pieces of length b, this is ≤ C(τ)(T/Q+N log(2+T)): o(T) for Q → ∞, N = o(T/log T).
(b) *A porous scale against a set that is not full.* There are θ(τ) > 0, X_0(τ) such that: if for ONE number X ≥ X_0(τ) every interval U of length C(τ)X/b satisfies |(Σ∩U)+[0,C(τ)log X/b]| ≤ θ(τ)|U|, then E(S,Σ) ≤ X, for every T. [If E > X, choose x such that E(S∩(−∞,x),Σ) = X−1 (continuity, as in U9) and use (8.3) with T_* = X: X−1 ≤ C+X/4+C(τ)θ(τ)X+C(τ)log X, a contradiction.]
So a set with one porous scale b and a set that is porous (on the average) between the scales log X/b and X/b have a bounded constant. This covers Cantor type sets of every dimension < 1 in both variables, although T may be arbitrarily large.

**Theorem U13 (a tight part plus isolated pieces, in both sets) [proved; assumes (FC)].** For ε ∈ (0,1], K ≥ 1 there are θ > 0, C < ∞ such that: let |S| = 1, |Σ| = T ≥ 1, S = S_1∪S″, S_1 contained in K intervals I_i of length ≤ K, S″ contained in intervals J_i (ANY number) of length ≤ b′, whose distances from each other and from ∪I_i are ≥ h; h ≤ 1, e^{−θT} ≤ b′ ≤ h/2. Let Σ be measurable with
 (H) |(Σ∩U)+[0,C log(2+T)/h]| ≤ θh|U| for all intervals U of length CT/b′.
Then E(S,Σ) ≤ E(S_1,Σ)+εT+C ≤ (π+2ε)T+2C. Nothing is assumed on |S″|. The same with S and Σ exchanged.
*Proof.* Fill the gaps < h between the I_i: intervals L_i of length ≤ b = 2K² with distances ≥ h. (8.3) with T_* = C_0T+C, F extremal, all w: M ≤ θh·CT/b′, and a ≤ M if Σ ≠ ∅, so D ≤ C_KθT+C log(2+T)+CθT. Hence ∫_{S″}|F|² ≤ e^{D′}δ, D′ ≤ εT+C for small θ. For f = F1_{S_1}: ∫_{ℝ∖Σ}|f^|² ≤ ‖F−f‖² ≤ (1+e^{D′})δ, and ‖f‖² ≥ ½ unless E ≤ D′+log 4. So E(S,Σ) ≤ E(S_1,Σ)+D′+log 16. For E(S_1,Σ) use Proposition 13(b) of A (S_1 lies in K intervals of length ≤ (KC_0/ε)|S_1|) if |S_1| ≥ ε/C_0, and (N) if |S_1| < ε/C_0. ∎
**Example (case (b): long clusters and spread rests of ANY measure in both sets).** S = S_1∪S″, Σ = Σ_1∪Σ″; S_1 in K intervals of length ≤ K|S|, Σ_1 in K intervals of length ≤ K|Σ|; S″ in intervals of length ≤ c|S| with distances ≥ |S|/K from each other and from S_1's intervals, Σ″ in intervals of length ≤ c|Σ| with distances ≥ |Σ|/K; ANY numbers of pieces. If c ≤ c(ε,K), then C(S,Σ) ≤ C(ε,K)e^{(π+ε)|S||Σ|}.
[|S| = 1, h = 1/K, b′ = c, a = CK log(2+T). An interval U of length CT/c contains at most K|U|/T+1 pieces of Σ″, so |(Σ∩U)+[0,a]| ≤ K²T+Ka+(K|U|/T+1)(cT+a) ≤ θh|U| for small c and T ≥ C(ε,K); for smaller T use (N).]
**Numerical checks** (code_B/u13test.py, code_B/cantor.py). (i) S = [0,1] ∪ (q short intervals, total length 1, distances ≈ 1), Σ = [0,w] ∪ (N short intervals, total length w, distances ≈ w), so |S||Σ| = 4w: for w = 3 E = 6.94, 6.94, 6.89 for q = N = 3, 4, 6 and 6.92, 6.89 for (q,N) = (8,3), (3,8) with random gaps; for comparison E([0,1],[0,3]) ≈ 6.9, π|S||Σ| = 37.7. The rests cost nothing.
(ii) Cantor type sets with n levels (2^n intervals, ratio 3 or 4 in both sets): for T = 4, 16, 64, 256 and ratio 3: E = 9.77, 11.72, 12.63, 12.87; for T = 2, 8, 32, 128: 3.97, 5.14, 5.36, 5.39 (ratio 3), 3.97, 4.37, 4.40, 4.40 (ratio 4). E stays bounded, as Corollary (b) says.
