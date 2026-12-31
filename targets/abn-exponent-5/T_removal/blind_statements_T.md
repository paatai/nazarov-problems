Curated by Paata Ivanisvili

# N131, line T: blind statements

*Definitions.* f^(ξ) = ∫f(x)e^{−2πixξ}dx; PW_Σ = {f ∈ L²(ℝ) : f^ = 0 a.e. off Σ}; δ(S,Σ) = min{∫_{ℝ∖S}|f|² : f ∈ PW_Σ, ‖f‖_2 = 1}, E = log(1/δ); E(S,Σ) = E(Σ,S). You may use Nazarov's inequality (N): δ(S,Σ) ≥ c_0e^{−C_0|S||Σ|} for all measurable S, Σ of finite measure. u_O = Martin function of ℂ∖(ℝ∖O), O a finite union of bounded open intervals (harmonic there, 0 on ℝ∖O, |Im z|+O(1) at ∞); X_O(x) = 1+π^{−1}∫_Ou_O(s)(x−s)^{−2}ds for x ∉ O. You may use: for Δ ≥ 0, s > 0: s|O|+∫_{ℝ∖O}min{s,½Δ(X_O−1)}dx ≤ (s(s+Δ))^{1/2}|O|. A, A_0, C: absolute constants.

**T1.** S = A∪B, Σ = X∪Y (disjoint), V_1 = L²(A)+PW_X, V_2 = L²(B)+PW_Y. If ‖v_1+v_2‖² ≥ e^{−D}‖v_2‖² for all v_i ∈ V_i, then E(S,Σ) ≤ max{E(A,X),E(B,Y)}+D+log 8.

**T2.** Let ℝ be divided into intervals w of length ℓ, and (frequency side) into intervals u of length r. A = union of at most n_A sets S∩w, X = union of at most n_X sets Σ∩u, B = S∖A, Y = Σ∖X, |B∩w| ≤ β, |Y∩u| ≤ υ for all w, u. If 4(1+ℓr)max{n_Aυ/r,n_Xβ/ℓ} ≤ ½e^{−2E(S,Σ)}, then E(S,Σ) ≤ max{E(A,X),E(B,Y)}+log 4.

**T4.** I_1,…,I_m intervals of lengths ≤ b with mutual distances ≥ h > 0; G ⊂ ∪I_k measurable, |G∩I_k| ≤ μ for k ∈ 𝒥; Σ^♯ a union of N ≥ 1 bounded intervals, W = |Σ^♯|. Then for f ∈ L²(G)
 ∫_{∪_{k∈𝒥}I_k}|f|² ≤ e^D∫_{ℝ∖Σ^♯}|f^|², D = C_0μ(1+2b/h)(W+A_0N log(m+1)/h)+A_0log t, t = 2+m+N+(b+h)W+b/h.

**T5.** S bounded, h > 0; the h-clusters of S are its parts in the m components of S+[−h/2,h/2], b(h) = largest hull length, S_μ = union of the h-clusters of measure ≤ μ; Σ a finite union, a = log(m+1)/h, Σ_a = Σ+[−a,a] (N components). Then E(S,Σ) ≤ E(S∖S_μ,Σ)+Cμ(1+b(h)/h)|Σ_a|+C log(2+m+N+(b(h)+h)|Σ_a|+b(h)/h).

**T6.** As T4, but with one more interval I_0 of length b_0 ≥ b, at distance ≥ h from the others, G ⊂ ∪_{k≥0}I_k, 𝒥 ⊂ {1,…,m}. Then the inequality of T4 holds with
 D = C_0μ(1+4b/h)(1+8b_0/h)^{1/2}(W+A_0N log t/h)+A_0log t, t = 2+m+N+(b_0+h)W+b_0/h.
(The dependence on the length of the one long interval is a square root.)

**T8 (main statement; contains T6 up to constants).** Long intervals I_1^l,…,I_q^l of lengths ≤ b_0 with mutual distances ≥ h_L (h_L = ∞ if q ≤ 1), short intervals I_1,…,I_m of lengths ≤ b ≤ b_0, all mutual distances ≥ h > 0, h ≤ h_L; G a measurable subset of the union, |G∩I_k| ≤ μ for k ∈ 𝒥 ⊂ {1,…,m} (short ones). Then for f ∈ L²(G) ∫_{∪_{k∈𝒥}I_k}|f|² ≤ e^D∫_{ℝ∖Σ^♯}|f^|² with
 D = Cμ(1+b_0/h_L)((1+b/h)(1+b_0/h))^{1/2}(W+N(1+b/h)log t/h)+C(1+b/h)log t, t = 2+q+m+N+(b_0+h)W+b_0/h.
