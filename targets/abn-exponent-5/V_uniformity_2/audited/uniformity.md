Curated by Paata Ivanisvili

# N131, Constructor B: uniformity for all measurable sets

Wednesday 30 December 2026. First version saved at about 12:50 PM PT (the 45-minute deadline was missed: nothing had been saved before).
Notation: E(S,Σ) = log(1/δ(S,Σ)), T = |S||Σ|. (N): δ ≥ c_0e^{−C_0T}. (R): reduction of the sheet. κ* = limsup sup E/T.
Goal (U): if A(S,Σ) ≤ |S||Σ|/2 for all pairs of finite unions, then κ* = π. Status: (U) is NOT proved. Proved here (checked only by the author): Theorem U1 (localization), Proposition U2 (quantitative reduction), Theorem U4 (arbitrary dust of small measure is harmless; it uses the finite case as a hypothesis). Section 6: what is missing (state before Section 8). Section 8 (new, about 3 PM): a removal lemma for short pieces; one porous scale (Theorem U12); a tight part plus any number of isolated small pieces in BOTH sets (Theorem U13, this is case (b) at one scale). Section 9: homogeneous sets with ANY number of scales (Theorem U14). Open: sets that are inhomogeneous at many scales. Section 10: arbitrary structure inside separated cells, two-sided removal (Theorem U16). Section 11: a multiplier lemma and what remains for cells without gaps. **Section 12: closing argument (Theorem U18): uniformity follows from (FC) and ONE removal lemma (MS) with a square-root loss.**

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

## 9. Homogeneous sets with ANY number of scales
**Definition.** Let Q ≥ 2. S ∈ ℳ(Q) if there are n ≥ 0 (arbitrary), numbers 0 < b_0 ≤ b_1 ≤ … ≤ b_n, h_0,…,h_{n−1} > 0 and finite families 𝒞_0,…,𝒞_n of disjoint intervals ("clusters of level k") such that
(i) S = ∪𝒞_0, the intervals of 𝒞_0 have lengths in [b_0/Q,b_0], those of 𝒞_k have lengths ≤ b_k, 𝒞_n is one interval;
(ii) different intervals of 𝒞_k have distances ≥ h_k, and h_k ≥ b_k/Q (k < n);
(iii) every interval of 𝒞_k is contained in one of 𝒞_{k+1}, and every interval of 𝒞_{k+1} contains exactly ν_{k+1} of them, ν_{k+1} ≥ b_{k+1}/(Qh_k).
Examples: one interval, combs, combs of combs, Cantor type sets with arbitrary (also varying) ratios, hierarchical trees. Q measures the irregularity; the number of levels and the ratios b_{k+1}/b_k, h_k/b_k are arbitrary.

**Theorem U14 [proved; assumes (FC)].** For ε ∈ (0,1], Q ≥ 2 there is C such that C(S,Σ) ≤ Ce^{(π+ε)|S||Σ|} for all S, Σ ∈ ℳ(Q). More precisely (unconditional): E(S,Σ) ≤ ε|S||Σ|+C, unless the numbers of components q_0 of S and p_0 of Σ satisfy q_0p_0 ≤ C.
*Proof.* |S| = 1, |Σ| = T. Levels of Σ: g_j, G_j (j ≤ n′). q_k, p_j = numbers of clusters of level k, j. N_S(s) = |S+[0,s]|. N_S(s)/s is nonincreasing (N_S′(s) = number of components of S+[0,s) ≤ N_S(s)/s), N_S(s) ≥ max(|S|,s). If T is bounded use (N).
**Step 1 (counting).** For s > 0 and k < n: q_k min(s,h_k) ≤ N_S(s) (take one point of S in every cluster); N_S(b_k) ≤ 2q_kb_k, and q_kh_k ≥ q_{k+1}b_{k+1}/Q by (iii). Also q_0b_0 ≤ Q|S|.
*Density.* For every interval U of length r and 0 < s ≤ r: (9.1) |(Σ∩U)+[0,s]| ≤ 12Q²r·N_Σ(s)/N_Σ(r).
[Let r ≥ g_0, j maximal with g_j ≤ r. N_Σ(r) ≤ 2p_jr, and N_Σ(r) ≤ N_Σ(g_{j+1}) ≤ 2p_{j+1}g_{j+1} ≤ 2Qp_jG_j if j < n′. So at most 3r/min(r,G_j) ≤ 6Qp_jr/N_Σ(r) clusters of level j meet U (G_{n′} := ∞). Let I be one of them. If s ≥ g_0 and i ≤ j is maximal with g_i ≤ s: I contains exactly p_i/p_j clusters of level i, so |(Σ∩I)+[0,s]| ≤ 2(p_i/p_j)s, and ≤ 2(p_{i+1}/p_j)g_{i+1} ≤ 2Q(p_i/p_j)G_i if i < j;
since N_Σ(s) ≥ p_i min(s,G_i), this is ≤ 2QN_Σ(s)/p_j, unless i = j and s > G_j; in that case N_Σ(s)/N_Σ(r) ≥ 1/(2Q) and (9.1) is trivial. If s < g_0, use |(Σ∩I)+[0,s]| ≤ 2(p_0/p_j)g_0 and N_Σ(s) ≥ |Σ| ≥ p_0g_0/Q. If r < g_0, N_Σ(r) ≤ 2Q|Σ| and (9.1) is trivial.]
**Step 2 (removal at one level).** Put f(y) = log N_S(e^y), ψ(y) = log N_Σ(Te^{−y}). Then 0 ≤ f′ ≤ 1, −1 ≤ ψ′ ≤ 0, f(y) ≥ max(0,y), ψ(y) ≥ max(log T,log T−y).
*Active points.* 𝒴_S = ∪_{k<n}[log b_k,max(log b_k,log h_k)] ∪ [log b_n,∞); 𝒴_Σ = {log T−z : z active for Σ in the same sense}. For y ∈ 𝒴_S the set S is contained in intervals of length ≤ b = e^y with distances ≥ h, b/Q ≤ h ≤ b. We apply (8.3) with b′ = b, no L_i, all w, T_* = C_0T+C, and (9.1): D ≤ C_QT·N_Σ(a)/N_Σ(T/b)+C_Q log(2+T), a ≤ C_Q log(2+T)/b.
So there is θ = θ(ε,Q) such that E ≤ εT+C if N_Σ(a) ≤ θN_Σ(T/b). In this case we are done. The same with S and Σ exchanged. Otherwise, with Λ = log T−log log(2+T)−C_Q and c = log(1/θ)+log(2Q):
 (9.2) ψ(y)−ψ(y+Λ) ≤ c for y ∈ 𝒴_S;   f(y)−f(y−Λ) ≤ c for y ∈ 𝒴_Σ.
 (9.3) f increases by at most c on every interval that contains no point of 𝒴_S; ψ decreases by at most c on every interval that contains no point of 𝒴_Σ.
[(9.3): such an interval lies in (log h_k,log b_{k+1}) for some k, or left of log b_0; by Step 1 N_S(b_{k+1}) ≤ 2q_{k+1}b_{k+1} ≤ 2Qq_kh_k ≤ 2QN_S(h_k), and N_S(b_0) ≤ 2q_0b_0 ≤ 2Q.]
**Step 3 (a lemma on two monotone functions).** *Let a ∈ 𝒴_S, z ∈ 𝒴_Σ, a < z, and let (9.2), (9.3) hold with Λ ≥ 32c. Then ∫_a^z(1−f′+ψ′)dy ≥ min(z−a,Λ/4)−14c.*
Write J(B) for the integral over an interval B; J(B) = |B| − (increase of f) − (decrease of ψ). If z−a ≤ Λ, both changes are ≤ c by (9.2). Let z−a > Λ. Divide [a,z] into n_1 blocks B_i = [y_i,y_{i+1}] of equal length ℓ ∈ (Λ/4,Λ/2], y_0 = a, y_{n_1} = z.
P1(i): "ψ decreases by ≤ c on B_i"; P2(i): "f increases by ≤ c on B_{i−1}". If (y_{i−1},y_i] contains a point s of 𝒴_S, then P1(i) by (9.2), as s+Λ ≥ y_{i+1}; if not, P2(i) by (9.3). If [y_i,y_{i+1}) contains a point of 𝒴_Σ, then P2(i); if not, P1(i). Moreover P1(0) and P2(n_1).
Call B_i good if P1(i) and P2(i+1); then J(B_i) ≥ ℓ−2c. There is a good block: take the largest i ≤ n_1−1 with P1(i).
Every other block has J(B_i) ≥ −2c: this is clear if P1(i) or P2(i+1) holds; if both fail, then B_i contains a last point σ of 𝒴_Σ, f increases by ≤ c on [y_i,σ] by (9.2), ψ decreases by ≤ c on [σ,y_{i+1}] by (9.3).
Consider a maximal run of blocks that are not good, and label i by 1 (only P1(i)), 2 (only P2(i)) or b (both). In the run, label(i) = 2 or label(i+1) = 1 for every block. So the labels are 2,…,2,x,1,…,1. On the part 2,…,2 there is no point of 𝒴_S, so f increases by ≤ c on the WHOLE part, and J ≥ −c there; on the part 1,…,1 there is no point of 𝒴_Σ, and J ≥ −c there. With at most two further blocks: J(run) ≥ −6c.
With g ≥ 1 good blocks: J ≥ g(ℓ−2c)−6(g+1)c ≥ ℓ−14c. ∎
**Step 4 (area).** Let a = log b_0 ∈ 𝒴_S, z = log(T/g_0) ∈ 𝒴_Σ, and suppose a < z. As f(z) ≥ z, ψ(a) ≥ log T−a, f(a) = log N_S(b_0) ≤ log(2Q), ψ(z) = log N_Σ(g_0) ≤ log(2QT):
∫_a^z(1−f′+ψ′)dy = z−a−f(z)+f(a)−ψ(a)+ψ(z) ≤ 2log(2Q). [This is where |S||Σ| = T enters.]
For large T Step 3 gives z−a ≤ C(ε,Q). So in all cases b_0g_0 ≥ T/C, and q_0p_0 ≤ Q²|S||Σ|/(b_0g_0) ≤ C. Then S, Σ have boundedly many components, and (FC) with Theorem 5(ii) of round 3 gives E ≤ (π+ε)T+C. ∎

**Remarks.** (a) The number of levels does not occur anywhere. So for homogeneous sets the uniformity (U) holds, also with structure at an unbounded number of scales, and many-scale pairs are not dangerous at all: E ≤ εT+C. (b) Levels with small relative gaps h_k/b_k < 1/Q can be filled first, if Σ_kh_k/b_k over these levels is ≤ ε. (c) Homogeneity is used twice: in (9.1) (every window of Σ is as full as the average) and in the use of one pair (b,h) for the whole set S. For S it is enough that this holds in windows of length C·hT.
**What is missing now for (U):** sets that are inhomogeneous at many scales, i.e. in which pieces of very different size and spacing occur within the same window of length ≈ hT. U13 treats mixtures "long pieces + short pieces" when the short pieces have a common scale h and the long ones are at distances ≥ h; the cost there is C·b′(1+b/h)M.

## 10. Two-sided removal of dust: arbitrary structure inside separated cells
A, C: constants (C may depend on what is indicated). Notation of Section 8. The numbers of Sections 1–9 are not changed.

**Lemma R′ [proved, unconditional].** Let I_1,…,I_m be intervals of length ≤ b with mutual distances ≥ h > 0, S_k ⊂ I_k ARBITRARY measurable sets, f ∈ L²(∪S_k), Σ^♯ a union of N ≥ 1 bounded intervals, W = |Σ^♯|. Then for EVERY k
 (10.1) ∫_{S_k}|f|² ≤ e^{D_k}∫_{ℝ∖Σ^♯}|f^|², D_k = C_0|S_k|(1+2b/h)(W+AN log(m+1)/h)+A log t, t = 2+m+N+(b+h)W+b/h.
So every cell pays only for its own measure, whatever its inner structure is and whatever the other cells are.
*Proof.* Let the integral on the right be 1. Parts (a), (b) of the proof of Lemma R use only that F_k = (f1_{I_k})^ is the transform of a function supported in I_k. They give for every group 𝒢 a finite union Ω of intervals, |Ω| ≤ (1+2b/h)|Σ_4|, |Σ_4| ≤ W+8Nr, r = A_1log(m+1)/h, with Σ_{k∈𝒢}∫_{ξ−r}^{ξ+r}|F_k|² ≤ e^{2λ+2} for ξ ∉ Ω, λ ≤ A log t (for a group with one cell Ω = Σ_3).
*L² bound off Ω.* As in part (c) there, with a cut-off μ_k = 1 on I_k, = 0 at distance ≥ h/3: the integral of |F_k|² over {dist(ξ,Σ^♯) ≥ ϱ} is ≤ 4, ϱ = A(E+1+log(m+1))²/h ≤ At^A/h. The set {ξ ∉ Ω : dist(ξ,Σ^♯) < ϱ} is covered by at most At^A windows (ξ_i−r,ξ_i+r) with centres ξ_i ∉ Ω. Hence ∫_{ℝ∖Ω}|F_k|² ≤ 4+At^Ae^{2λ+2} ≤ t^{A′}.
(N) for the pair (S_k,Ω): ∫|F_k|² ≤ c_0^{-1}e^{C_0|S_k||Ω|}∫_{ℝ∖Ω}|F_k|². ∎

**Proposition U15 (removal against an arbitrary set, without a loss εT) [proved, unconditional].** Let S = ∪_kS_k, S_k ⊂ I_k as in Lemma R′, ANY number of cells, Σ measurable; ‖F‖ = 1, δ = ∫_{ℝ∖S}|F|²+∫_{ℝ∖Σ}|F^|² ≥ e^{−T_*}, T_* ≥ 1; 𝒥 a set of indices with |S_k| ≤ μ for k ∈ 𝒥. Then
 (10.2) ∫_{∪_{k∈𝒥}S_k}|F|² ≤ e^Dδ, D = Cμ(1+b/h)·|Σ+[0,a]|+C log(2+T_*+b/h+(b+h)|Σ+[0,a]|), a = C log(2+T_*)/h, C absolute.
*Proof.* ℓ = hT_*, k = ⌈T_*⌉+2, β = ¼, R_0 = 4e/(πβ). Divide ℝ into intervals w of length ℓT_*^{−1/2} with centres c_w, φ_w(x) = sinc(β(x−c_w)/ℓ)^k. Then φ_w² ≥ c on w (c absolute, since k/T_* ≤ 4), Σ_wφ_w² ≤ CT_*^{1/2}, and the sum of φ_w²(x) over the w with |x−c_w| ≥ R_0ℓ/2 is ≤ CT_*^{1/2}e^{−2T_*}. φ_w^ lives on [−1/(2h),1/(2h)], up to a constant factor that is absorbed in a.
Let V_w = {|x−c_w| < R_0ℓ/2}, G = Fφ_w, j = G1_{S∩V_w}, g = G−j; at most R_0T_*+2 cells meet V_w. Lemma R′ for j and Σ^♯ = Σ+[−a,a], which has N ≤ |Σ^♯|/(2a) components, so N log(m+1)/h ≤ C|Σ^♯|: ∫_{∪_𝒥S_k}|j|² ≤ m e^{D′}·2(∫_{ℝ∖Σ^♯}|G^|²+‖g‖²).
Off Σ^♯ we have G^ = (F^1_{ℝ∖Σ})∗φ_w^, so the first integral is ≤ ‖φ_w·(F^1_{ℝ∖Σ})^∨‖²; ‖g‖² ≤ ∫_{ℝ∖S}|F|²φ_w²+∫_{ℝ∖V_w}|F|²φ_w². Sum over w: the right side is ≤ CT_*^{3/2}e^{D′}(δ+e^{−2T_*}) ≤ CT_*^{3/2}e^{D′}δ, the left side is ≥ c∫_{∪_𝒥S_k}|F|². ∎
*Consequence.* If S_𝒥 = ∪_{k∈𝒥}S_k: (10.3) E(S,Σ) ≤ E(S∖S_𝒥,Σ)+D+C (as in the proof of U13). The same with S and Σ exchanged.

**Theorem U16 (long parts plus dust in both sets, cells with gaps) [proved; the last step assumes (FC)].** For ε ∈ (0,1], K ≥ 1 there are c, C > 0: let |S| = 1, |Σ| = T ≥ C, a = K²log T, and
(i) S = ∪S_k, S_k ⊂ I_k, the intervals I_k have lengths ≤ K and mutual distances ≥ 1/K;
(ii) Σ = Σ_1∪∪Σ_j, Σ_1 is contained in K intervals L_i of length ≤ KT; Σ_j ⊂ J_j, the J_j have lengths ≤ Ka, mutual distances ≥ a/K and distances ≥ T/K from ∪L_i;
(iii) |S_k| ≥ e^{−c√T}, |Σ_j| ≥ e^{−c√T}.
S_k, Σ_1, Σ_j are otherwise ARBITRARY measurable sets; the numbers of cells, the hulls and the measures of the dust are arbitrary. Then C(S,Σ) ≤ C(ε,K)e^{(π+ε)|S||Σ|}.
*Proof.* Class j ≥ 0 of S: the S_k with 2^{−j−1} < |S_k| ≤ 2^{−j}, total measure m_j, at most 2^{j+1}m_j cells; position j. Class i of the dust of Σ: T2^{−i−1} < |Σ_j| ≤ T2^{−i}, total measure Tμ_i, at most 2^{i+1}μ_i cells; position i−½log_2T. Σm_j ≤ 1, Σμ_i ≤ 1. Let p_0 = p_0(ε,K) ≥ 1.
Remove the classes of both sets one after the other, always one with the largest position p, as long as p ≥ p_0. What is left of the other set then has only positions ≤ p (and Σ_1). E ≤ C_0T+C for all pairs that occur.
*A class of S at the position p.* |Σ_{left}+[0,C_Ka]| ≤ C_KT+C_Ka·Σ_{i−½log_2T≤p}2^{i+1}μ_i ≤ C_KT+C_KaT^{1/2}Σ_{q≤p}2^qμ_{(q)}. By (10.3) the cost is ≤ C_KT2^{−p}+C_KaT^{1/2}Σ_{q≤p}2^{−(p−q)}μ_{(q)}+C_K(p+log T).
*A class of Σ at the position p.* First we separate Σ_1. Let f ∈ L²(S_{left}) be extremal, ‖f‖ = 1, ∫_{ℝ∖Σ_{left}}|f^|² = δ; k = ⌈C_0T+C⌉; χ = the k-fold convolution of the normalized indicator of an interval of length T/(4Kk), 1−μ_D = 1_{\{dist(ξ,∪L_i) ≤ T/(2K)\}}∗χ. So μ_D = 0 on Σ_1, μ_D = 1 on the dust, 0 ≤ μ_D ≤ 1.
1−μ_D is the transform of a function κ_1 with |κ_1(x)| ≤ C_KT·|sinc(Tx/(4Kk))|^k ≤ C_KTe^{−2k}(R_1/|x|)^k for |x| ≥ R_1, where R_1 = R_1(K), because k/T is bounded. Let u = f−f∗κ_1, u^ = μ_Df^.
Then u^ = f^ on the dust, ∫_{ℝ∖Σ_D}|u^|² ≤ δ (Σ_D = the dust that is left), and off S^+ = S_{left}+[−R_1,R_1] we have u = −f∗(κ_11_{|x|≥R_1}), so ∫_{ℝ∖S^+}|u|² ≤ C_KT²e^{−4k} ≤ δ. Hence u is a function with leak ≤ 2δ for the pair (S^+,Σ_D), and Σ_D has separated cells (b = Ka, h = a/K).
Proposition U15 with exchanged roles (homogeneous in u; the fattening is C log T/(a/K) ≤ C_K): ∫_{class}|f^|² ≤ e^Dδ, D = C_KT^{1/2}2^{−p}·|S^++[0,C_K]|+C_K(p+log T), and |S^++[0,C_K]| ≤ C_KΣ_{j≤p}2^{j+1}m_j. The cost is ≤ C_KT^{1/2}Σ_{j≤p}2^{−(p−j)}m_j+C_K(p+log T).
*Sum.* The main terms, summed over all p ≥ p_0, give ≤ C_K2^{−p_0}T+C_KT^{1/2}log T, for ANY number of classes, because the masses add up to at most 1. By (iii) p ≤ Cc√T+log_2T, so the sum of the last terms is ≤ C_K(c²T+√T log T+log²T). For large p_0, small c and large T everything together is ≤ εT/2.
What remains of S are at most 2^{p_0} cells: S′ is contained in 2^{p_0} intervals of length ≤ K. If |S′| < ε/(4C_0), (N) finishes; otherwise Proposition 13(b) of A (S′ lies in K′ intervals of length ≤ K′|S′|, K′ = K′(ε,K)) gives E(S′,Σ′) ≤ (π+ε/2)T+C. ∎

**Remarks.** (a) This is the two-sided argument of the coordinator (N131_X2_BRIEF.md, Section 6) for cells with gaps. Compared with U13 the dust need not be small at its own scale, and hypothesis (H) is replaced by (iii).
(b) *What is missing for the general case.* (i) Cells without gaps: light cells next to heavier or to equally light cells, and dust of Σ at distances between a and T from the long parts. (ii) Condition (iii): the term C log|Σ+[0,a]| in (10.2) is C·p at the position p. In a finite model (line M: Z_M with M = T/α²) all these logarithms are ≤ C log(T/α), and (iii) is not needed.
(c) By (10.1) the inner structure of a cell plays no role. So (i) is a question about the boundaries of the cells only.

## 11. Cells without gaps: a tool, and what it does and does not give
**Lemma M (effective gap of a thin set) [proved, unconditional].** Let I_j (j = 0,1,…,q) be intervals of length ≤ b with centres z_j and mutual distances ≥ h > b, L = log(2A/b), 0 < A, πA/h ≤ L/2. Let H_j ≥ 0 (j ≥ 1). There is a function m, analytic in the strip |Im z| < A, with
 |m| ≥ ½ on I_0, |m| ≤ 4e^{−H_j} on I_j (j ≥ 1), |m(x+iy)| ≤ 4e^{B−x_0²/A²} in the strip (x_0 = |x−z_0|), B = (2/L)Σ_{j≥1}H_jw_j, w_j = −log tanh(π·dist(z_j,I_0)/(4A)), Σ_jw_j ≤ πA/h.
It is the transform of κ with |κ(s)| ≤ CAe^{B−2πA|s|}. If all H_j ≤ H, then B ≤ 2πAH/(hL).
*Proof.* z_0 = 0. β(z) = tanh(πz/(4A)) maps the strip onto the unit disc, |β| ≤ 1 there. Let n_j = (H_j+B)/L (rounded up; this changes the constants only), m(z) = e^{B}e^{−z²/A²}Π_{j≥1}β(z−z_j)^{n_j}. On I_j: |β(z−z_j)| ≤ πb/(8A) ≤ e^{−L}, so |m| ≤ e^{B−n_jL} ≤ e^{−H_j}. On I_0: |z−z_j| ≥ dist(z_j,I_0), so log|m| ≥ B−Σ_jn_jw_j−b²/A² = B(1−Σw_j/L)−(1/L)ΣH_jw_j−… ≥ −log 2 by the choice of B.
−log tanh is decreasing and ∫_0^∞(−log tanh) = π²/8, and at most two of the z_j have a distance in [ih,(i+1)h) from I_0; so Σw_j ≤ 2(4A/(πh))(π²/8) = πA/h. |e^{−z²/A²}| ≤ e·e^{−x²/A²} in the strip. The bound for κ: move the line of integration to Im z = ±A. ∎
*Use.* For f ∈ L²(∪I_j), F = f^, the function mf is ½|f| or more on I_0, ≤ 4e^{−H_j}|f| on I_j, and (mf)^ = F∗κ. So a part of F of size e^{y/2} on a set Σ_i reaches (mf)^ only up to the distance ≈ (y/2+B)/(2πA) from Σ_i. With a cut-off in the gap one gets the same with A ≈ h, B = 0. If b/h → 0, A = hL^{1/2} is allowed with B ≤ 2πH/L^{1/2}: the effective gap is larger than the gap by the factor L^{1/2}.

**Contents.** Let ∫_{ℝ∖Σ}|F|² = δ, x_J = log(∫_J|f|²/δ), y_i = log(∫_{Σ_i}|F|²/δ). If J ⊂ S has distance ≥ h from S∖J, then with (N) for (J,Ω)
 (11.1) x_J ≤ C_0|J∩S|·Σ_i|Σ_i+[−Cy_i^+/h,Cy_i^+/h]|+C log(2+N) (N = number of the Σ_i), and the same with S and Σ exchanged.
There is NO condition on the lengths of the other parts of S. [Here Σ_i is fattened by its own content. In U1 it is E/h for all i, in Lemma R log T/h, but there all lengths must be ≤ Ch.]

**What this gives for (i).** (a) *Only cuts between light cells are needed.* At the position p one may keep the light unit cells next to the cells of measure > 2^{−p}; their number is ≤ 2·2^{p}, so the counting in U16 does not change. So the square-root law for a light piece that touches a heavy interval plays no role for uniformity.
(b) *If mN ≤ T^{−c}* (m = measure of S in every unit cell of a region, N = number of pieces of Σ at the resolution a), the content in the region is ≤ C_c(m|Σ+[0,a]|+1): iterate t ↦ Cm(|Σ|+N·t) in 1/c nested windows (U1 with the local maximum of the content in the place of E).
(c) *What fails.* The system (11.1) for two sets that are dusty at dual scales h, g closes if gh ≥ C_1T, and for gh ≤ ηT one of the two contents is ≤ Cη^{1/2}T; at gh ≈ T it closes only up to a constant factor (observed also by line M). Lemma M improves the constant if the pieces are much shorter than the gaps, but NOT for Cantor type sets with bounded ratios (their hulls and the sets have comparable capacity). For these the logarithmic fattening of Lemma R is needed; it works for them, because all clusters at the resolution h have length ≤ Ch (Theorem U14).
(d) *The remaining configuration:* at one resolution h, short clusters (length ≤ Kh, small measure) and long clusters (length ≫ h, thin or not) within the same window of length hT, critical against Σ. The bound of Lemma R has the factor 1+(longest cluster)/h.

## 12. The loss next to a long cluster counts only on the true measure of Σ; a closing argument
Texts used: line T (abn-exponent-5/T/constructor_T.md, called [T]): Theorems T6, T8; Lemma 8 of BOUND_FINAL_D.md (called [B]). Line C: rule of payment (LOG_common.md, 17:01).

**Lemma U17 (T6 with the true measure) [proved; a variant of the proof of T6].** I_0 an interval of length b_0; I_1,…,I_m intervals of lengths ≤ b ≤ b_0; all mutual distances ≥ h; G ⊂ ∪_{k≥0}I_k measurable; Σ a union of N intervals, W = |Σ|. For f ∈ L²(G) and every k ≥ 1
 (12.1) ∫_{I_k}|f|² ≤ e^D∫_{ℝ∖Σ}|f^|², D = C|G∩I_k|(1+b/h){|Σ_a|+(1+b_0/h)^{1/2}|Σ|}+C log t, a = C log t/h, Σ_a = Σ+[−a,a], t ≥ 2+m+N+(b_0+h)|Σ_a|+b_0/h+N/(h|Σ|).
[T6 has (1+b_0/h)^{1/2}|Σ_a|.]
*Proof.* Two lengths are used: windows r′ = |Σ|/(8N) for all norms ‖F_k(ξ)‖ = ‖F_k(ξ+·)‖_{L²(−r′,r′)}, and r = A_1log t/h only in the gluing function. O′ = Σ+(−4r′,4r′), |O′| ≤ 2|Σ|. The facts (i)–(iv) in the proof of T6 hold for ξ ∉ Σ+[−3r′,3r′]; the small window enters only through K ≤ t^A/(r′h), so log K ≤ A log t.
Hence L ≤ M+c off O′. With w̄ = M+c off O′, Λw̄ = πb in O′ we get as there M+c ≤ w̄, L ≤ w̄+πΔu_{O′} on ℝ, Λw̄ ≤ πb a.e. Let Q = {ξ ∉ O′ : Δ(X_{O′}−1) > h/4}; by Lemma 8 of [B] |O′∪Q| ≤ (1+8Δ/h)^{1/2}|O′|.
θ = 0 on O′∪Q, θ = 1 at distance ≥ r from it, |Λθ| ≤ A_4/r; Y = Γ−πΔu_{O′}−c′+κθ, V_0 = max(w̄,Y), V = (V_0−λ)^+ as in T6; O″ = (O′∪Q)+(−r,r). The argument there gives ΛV ≤ πb on O″, ΛV ≤ −¼πh on {V > 0}∖O″, so |Ω| ≤ (1+4b/h)|O″|, Ω = O″∪{V > 0}, and Φ_s ≤ λ off Ω.
A component of O′∪Q of length ≤ r lies in O′+(−r,r); for the longer ones the fattening by r costs a factor 3. So |O″| ≤ |O′+(−2r,2r)|+3|O′∪Q| ≤ |Σ_a|+C(1+b_0/h)^{1/2}|Σ|. The end is as in T6 ((N) for the pairs (G∩I_k,Ω)). ∎
*Meaning.* Off Σ a long cluster is as loud as the dust; it can be louder only on Σ itself. So dust of Σ (which makes |Σ_a| large) does not multiply the loss.

**The removal lemma that is needed.** |S| ≤ 1, |Σ| ≤ T; A(h) = |S+[0,h]|, B(g) = |Σ+[0,g]|/T, n_S(h), n_Σ(g) = numbers of h-clusters of S, g-clusters of Σ; so A′ = n_S, TB′ = n_Σ. All lengths, gaps and hulls lie between e^{−R} and e^{R}, 1 ≤ R ≤ T^{c}; ε, w ∈ (0,1]; p = (R/(εw))^{C}, T ≥ p^{40}; D_0 = εwT/(CR⁴). f = extremal function, contents = log of the energy on a cluster divided by δ.
**(MS)** *For every dyadic h all h-clusters K of S, except at most (ε/R)A(h)/h of them, satisfy*
 (12.2) content(K) ≤ p|S∩K|·Σ_σ(σ/h)^{1/2}|Σ+[0,p/σ]|+D_0/2, sum over the dyadic σ ∈ [h,A(h)];
*and the same with S and Σ exchanged (sum over τ ∈ [g,TB(g)], sets S+[0,p/τ]).* [Every h-cluster has length ≤ A(h). A class of clusters of length σ sees Σ only fattened by p/σ, and costs the square root of σ/h.]
Known: if the clusters have lengths ≤ ph or in [σ,pσ], the long ones with distances ≥ σ/p: Lemma U17 for one long cluster; in general Theorem T8 with two different gluing lengths (short clusters: C log t/h, long ones: C log t/h_L; to be written). Not known: long clusters of many different lengths. The exceptions are needed: for a cluster in the middle of a small hole of a dense set the loss is larger than the square root.

**Step 1 (payment; rule of line C) [proved].** Starting from (S,Σ) remove parts as long as possible: (P) if for a dyadic h and some D ≥ D_0 the h-clusters of content ≤ D carry a relative measure ≥ 4D/(wT), remove them; (F) if for a dyadic h the h-clusters of content ≤ D_0 carry at least the part ε/R of |S+[0,h]|, remove them; the same for Σ. (Contents for the extremal function of the current pair.)
One step costs ≤ D+C log t ≤ 2D. The steps (P) cost together ≤ wT. A step (F) multiplies A(h) by ≤ 1−ε/R, no step increases A(h), and A(h) ≥ e^{−R}; so there are ≤ CR³/ε steps (F), of total cost ≤ wT. Let (S*,Σ*) be the final pair: E(S,Σ) ≤ E(S*,Σ*)+2wT. If |S*| ≤ w or |Σ*| ≤ wT, then E ≤ (C_0+2)wT+C, and we are done. Otherwise write S, Σ for S*, Σ* (so |S| ≥ w, |Σ| ≥ wT). For every dyadic h
 (12.3) ∫dx/content(K_h(x)) ≤ C log(R/(εw))/(wT) over the x ∈ S whose h-cluster K_h(x) has content > D_0; the other h-clusters are at most (ε/R)A(h)/h in number.
**Step 2 (causes of growth) [proved, given (MS)].** Call a dyadic h a *growth scale* of S if hn_S(h) ≥ 4(ε/R)A(h). Then at least (ε/R)A(h)/h clusters K have content > D_0 and satisfy (12.2); for them 1/|S∩K| ≤ 2pΣ_σ(σ/h)^{1/2}|Σ+[0,p/σ]|/content(K). As 1 = ∫_{S∩K}dx/|S∩K|, summation and (12.3) give
 (12.4) if h is a growth scale of S: there is σ ∈ [h,A(h)] with B(p/σ) ≥ p^{−2}A(h)(hσ)^{−1/2};
 (12.5) if g is a growth scale of Σ: there is τ ∈ [g,TB(g)] with A(p/τ) ≥ p^{−2}TB(g)(gτ)^{−1/2}.
n_S is nonincreasing, so A(2h) ≤ A(h)+hn_S(h) ≤ 2A(h) always, and A(2h) ≤ (1+4ε/R)A(h) if h is not a growth scale. If there is no growth scale in [h,h′], then A(h′) ≤ e^{Cε}A(h) ≤ 2A(h); the same for B.
**Step 3 (no loops) [proved].** *Claim: every growth scale of S satisfies A(h) ≤ p^8h, every growth scale of Σ satisfies TB(g) ≤ p^8g.*
*Proof.* Let h_1 be a growth scale of S with A(h_1) > p^8h_1, Q(h) := A(h)h^{−1/2}. Take σ_1 from (12.4). As σ_1 ≤ A(h_1), B(p/σ_1) ≥ p^{−2}(A(h_1)/h_1)^{1/2} ≥ p². So Σ has a growth scale ≤ p/σ_1; let g_2 be the largest one, B(g_2) ≥ ¼B(p/σ_1). Take τ_2 from (12.5). Since g_2 ≤ p/σ_1,
 TB(g_2)/g_2 ≥ ¼Tp^{−3}A(h_1)(σ_1/h_1)^{1/2} ≥ ¼Tp^{−3}w, and, as τ_2 ≤ TB(g_2), A(p/τ_2) ≥ p^{−2}(TB(g_2)/g_2)^{1/2} ≥ T^{1/2}p^{−5} ≥ p². So S has a growth scale ≤ p/τ_2; let h_3 be the largest one, A(h_3) ≥ ¼A(p/τ_2). Then
 Q(h_3) ≥ ¼A(p/τ_2)(τ_2/p)^{1/2} ≥ ¼p^{−5/2}TB(g_2)g_2^{−1/2} ≥ (1/16)p^{−3}T·B(p/σ_1)σ_1^{1/2} ≥ (1/16)p^{−5}T·Q(h_1) ≥ T^{1/2}Q(h_1).
Moreover A(h_3) > p^8h_3: otherwise Q(h_3) ≤ p^8h_3^{1/2} ≤ p^8(p/τ_2)^{1/2} ≤ p^8(p/g_2)^{1/2}, and with Q(h_3) ≥ ¼p^{−5/2}TB(g_2)g_2^{−1/2} we get wT ≤ TB(g_2) ≤ 4p^{11}, a contradiction. So the argument can be repeated with h_3 in the place of h_1, again and again, and Q would become arbitrarily large; but Q ≤ e^{3R}. For Σ the loop is entered at (12.5): if TB(g_1) > p^8g_1, then A(p/τ_1) ≥ p^2 gives a growth scale h of S, and A(h) ≤ p^8h would give wT ≤ 4p^{11} as before. ∎
**Step 4 (conclusion) [proved, given (MS) and (FC)].** Since A ≥ w and TB ≥ wT, there are no growth scales h < wp^{−8} of S, g < wTp^{−8} of Σ. Hence
 (12.6) |S+[0,h]| ≤ e^{Cε}|S| for h ≤ wp^{−8}, |Σ+[0,g]| ≤ e^{Cε}|Σ| for g ≤ wTp^{−8}.
Replace S by S+[0,wp^{−8}], Σ by Σ+[0,wTp^{−8}] (the area grows by the factor e^{Cε}). Fill the gaps shorter than p^{−30}, Tp^{−30}. Now S and Σ consist of at most p^{10} intervals of lengths ≥ wp^{−8}, ≥ wTp^{−8}. By U7, applied to S with ℓ = p^{20} and then to Σ, both may be put into windows of relative length p^{C}: the fattening (E+1)/ℓ ≤ CTp^{−20} changes |Σ| by a factor ≤ 1+p^{−5}. So the logarithm of the range of scales is now ≤ R_1 = C log p = C′log(R/(εw)) in the place of R.
Repeat with R_1, and so on, with ε_j = w_j = ε2^{−j}, the rounds being numbered from the last one (as long as R_j ≥ C_j; (MS) is used in every round). [R_{j−1} = C(log R_j+2log(1/ε)+2j); if K = K(ε) is large, y_0 = K, y_j = exp(y_{j−1}/C−2log(1/ε)−2j) increases like a tower, and the number of rounds is the first J with y_J ≥ R; then R_0 ≤ K.] At the end S and Σ consist of at most K(ε) intervals, and the total loss is ≤ CεT. (FC) with Theorem 5(ii) of round 3 finishes.
**Theorem U18 [proved].** (MS) and (FC) together imply: for every ε > 0 there are c, C > 0 with C(S,Σ) ≤ Ce^{(π+ε)|S||Σ|} for all S, Σ whose lengths, gaps and hulls (for |S| = 1) lie between e^{−R} and e^{R}, R ≤ |Σ|^{c}.
*Remarks.* (a) No order of the removal steps is needed, and no logarithms: factors T^{small} could be lost in (MS) in the first round. (b) The exponent ½ in (12.2) is exactly what makes the loop increase Q. With an exponent ω ∈ (½,1) the same computation (Q = Ah^{−ω}, p a power depending on ω) gives the factor T(σ_1/h_1)^{−(2ω−1)}; this is enough if the scales of S lie in a range of ratio ≤ T^{1/(2ω−1)−c}. For ω = 1 (the linear loss of Lemma R, T4) (12.4) is empty, because σ = A(h) is allowed; so some gain over the linear loss is needed, and any gain is enough for sets with a polynomial range of ratio ≤ T. (c) Pairs with R > T^{c}: line M.
