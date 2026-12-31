Curated by Paata Ivanisvili

# N131, two classes of measurable sets with the exponent pi (Theorem C): blind reconstruction

Reader: blind reconstructor, own machine. Started Thu Dec 31, 2026, 12:32 AM PST. Input: `blind_inputs/N131_theoremC_level1.md`, md5 309abd75ca8abd02e48312afb9aabec8 (verified). Level 1: statements only.
**STATE: finished Thu Dec 31, 2026, 12:55 AM PST. Statements 1, 2, 3 proved at level 1; tool (R) is needed in a uniform form (Section 0), which is proved as Lemma 1.**

*What I read for this task:* only the input file. *Earlier knowledge:* my own work of 30 and 31 December on other parts of N131 (headers of my reports); on 30 December I also read an older version of the sheet (lines 60 to 130) and parts of the published targets abn-exponent-2 and -3. I opened none of these again.

| claim | verdict | tools | constant depends on | level |
|---|---|---|---|---|
| Statement 1(a) | **PROVED** | (N), (H), Lemma 1 (= uniform (R), from (N) and Nazarov's Turán lemma) | ε only | 1 |
| Statement 1(b) | **PROVED** | (N), (L), (P), Lemma 1 | ε only | 1 |
| Statement 2 | **PROVED** | (N), Lemma 1, hypothesis | ε, H only (not κ) | 1 |
| Statement 3 | **PROVED** | (N), Nazarov's Turán lemma, Langer's lemma, Statement 1(b) | ε only (θ too) | 1 |

## 0. First: a missing uniformity in tool (R)

In (R) as listed, c_0 may depend on b·|E|, which is of the size of T. The proofs below need a number of cells that does not depend on T; with c_0 depending on T the constants would depend on T. So (R) is needed in the form "c_0 = c_0(q,η,κ′)". This form is true; I prove it as Lemma 1 from (N) and
(TN) [Nazarov 1993, Theorem 1.5]: if P(x) = Σ_jp_j(x)e^{2πiμ_jx} has at most ν coefficients (all polynomials p_j together), I is an interval, D ⊂ I, |D| > 0, then sup_I|P| ≤ (C_T|I|/|D|)^{ν−1}sup_D|P|; C_T ≥ 1 is absolute.
(As far as I remember, the published reduction in the sheet already has this uniform form; the proof of Lemma 1 follows the idea of that proof, Taylor polynomials and Turán's lemma on the cells, which I had read on 30 December.) I use Lemma 1 in the place of (R). With this reading Statements 1 and 2 are correct as stated.

## 1. Two lemmas

δ(B,E) = inf{∫_{ℝ∖E}|f^|² : f ∈ L²(B), ‖f‖ = 1}, because ‖P_BQ_E‖ = ‖Q_EP_B‖. If B or E is a null set, E(B,E) = 0.

**Lemma 1 (uniform reduction).** For q ∈ ℕ, η > 0, κ′ ∈ (0,½) there are c_1 > 0 and C, depending only on q, η, κ′, such that: let B, E be measurable, of finite positive measure, B contained in at most q intervals of length ≤ b; let 0 < c ≤ c_1, divide ℝ into cells of length c|E|, and let E* be the union of the cells I with |E∩I| > (1−κ′)|I|. Then |E*| ≤ |E|/(1−κ′) and E(B,E) ≤ E(B,E*)+ηb|E|+C.
*Proof.* The first claim is clear. Let t = b|E|, δ = δ(B,E) ≥ e^{−C_0qt−C_0} by (N), f ∈ L²(B), ‖f‖ = 1, ∫_{ℝ∖E}|f^|² ≤ 2δ. Divide B into q parts B_j in intervals of length ≤ b with centres a_j. Then f^(ξ) = Σ_je^{−2πia_jξ}G_j(ξ), G_j has its spectrum in [−b/2,b/2], Σ‖G_j‖² = 1. Put Λ = log(2C_T/κ′) ≥ 1, m = ⌊ηt/(4qΛ)⌋+1.
On a cell I let P_I be the sum with G_j replaced by its Taylor polynomial of degree < m at the centre of I. The remainder is at most ((c|E|)^{m−1}/(m−1)!)∫_I|G_j^{(m)}| on I, and ‖G_j^{(m)}‖ ≤ (πb)^m‖G_j‖. With (m−1)! ≥ (m/e)^m/m this gives
 Σ_I∫_I|f^−P_I|² ≤ q((πct)^m/(m−1)!)² ≤ qm²(πect/m)^{2m}.
As t/m ≤ 4qΛ/η, the bracket is ≤ e^{−x} if c ≤ c_1 := (η/(4πeqΛ))e^{−x}, x := 1+4q²ΛC_0/η. Since mx ≥ m+C_0qt, the sum is ≤ qm²e^{−2m}e^{−2C_0qt} ≤ qe^{C_0}δ.
If I is not in E*, then |I∖E| ≥ κ′|I|. Let D be the part of I∖E where |P_I|² is at most twice its mean over I∖E; |D| ≥ κ′|I|/2. (TN) with ν ≤ qm gives ∫_I|P_I|² ≤ Λ_1∫_{I∖E}|P_I|², Λ_1 = (2/κ′)e^{2qmΛ} ≤ (2/κ′)e^{2qΛ}e^{ηt/2}. So ∫_I|f^|² ≤ 4Λ_1∫_{I∖E}|f^|²+6Λ_1∫_I|f^−P_I|². Summation over these I: δ(B,E*) ≤ ∫_{ℝ∖E*}|f^|² ≤ Λ_1(8+6qe^{C_0})δ. ∎
As E(S,Σ) = E(Σ,−S), Lemma 1 may be applied to either of the two sets.

**Lemma 2 (finitely many shapes).** Let 𝒫 be a finite set of pairs (X,Y) of finite unions and η > 0. There is C(𝒫,η) with E(X,tY) ≤ 2π(A(X,Y)+η)t+C(𝒫,η) for all t > 0, (X,Y) ∈ 𝒫. *Proof.* Definition of A for t ≥ t_0(X,Y), (N) for t < t_0(X,Y). ∎

## 2. Statement 2 and Statement 1(a): PROVED

**Statement 2.** *Tools: (N), Lemma 1, the hypothesis. C(ε,H) depends on ε and H only, not on κ.*
By a dilation |S| = 1, |Σ| = T. S ⊂ J_S, Σ ⊂ J_Σ, |J_S| = H, |J_Σ| = HT. If κ ≥ C_0, the claim is (N). Let κ < C_0. Constants in the order of their choice: κ′ = min(¼,ε/(20C_0)), η = ε/(20H), c = the largest number ≤ min(κ′,c_1(1,η,κ′)) such that H/c is an integer.
*Step 1.* Lemma 1 for E = S, B = Σ (q = 1, b = HT), cells of length c such that J_S is a union of H/c cells: E(S,Σ) ≤ E(S*,Σ)+ηHT+C, S* ⊂ J_S, |S*| ≤ 1+2κ′. If |S*| < 1, add cells of J_S, one after another, until the measure is ≥ 1; this is possible because |J_S| = H ≥ 1. (S* can be much smaller than S, even empty; so this step is needed for the condition on the hull.) We get a union of cells S_1, S* ⊂ S_1 ⊂ J_S, 1 ≤ |S_1| ≤ 1+2κ′, so |hull S_1| ≤ H ≤ H|S_1|.
*Step 2.* Lemma 1 for E = Σ, B = S_1 (q = 1, b = H), cells of length cT, J_Σ = a union of H/c cells: E(S_1,Σ) ≤ E(S_1,Σ*)+ηHT+C. As before enlarge Σ* inside J_Σ to a union of cells Σ_1 with T ≤ |Σ_1| ≤ (1+2κ′)T, |hull Σ_1| ≤ HT ≤ H|Σ_1|.
*Step 3.* Up to translations S_1 and Y = T^{−1}Σ_1 belong to the finite set 𝒲 of the unions of the H/c cells of [0,H] that have measure ≥ 1; 𝒲 depends only on ε, H. By hypothesis A(S_1,Y) ≤ (κ/2π)|S_1||Y|. Lemma 2 for 𝒲×𝒲:
 E(S_1,TY) ≤ κT|S_1||Y|+2πηT+C(ε,H).
Altogether E(S,Σ) ≤ [κ(1+2κ′)²+(2H+2π)η]T+C(ε,H) ≤ (κ+ε)T+C(ε,H), because κ((1+2κ′)²−1) ≤ 5C_0κ′ ≤ ε/4 and (2H+2π)η < ε/2. Finally C(S,Σ) ≤ 2e^{E(S,Σ)}. ∎

**Statement 1(a)** is Statement 2 with H = 1.2, κ = π; the hypothesis is (H). *Tools: (N), (H), Lemma 1. C depends on ε only.* ∎

## 3. Statement 1(b): PROVED

*Tools: (N), (L), (P), Lemma 1. C depends on ε only.*
By a dilation |S| = 1, |Σ| = T. |K| ≤ 1; adding the two conditions gives α+β ≤ ⅔|K|, so S ⊂ J = [a−β,b+α], |J| ≤ 5/3. Constants in the order of their choice: κ′ = ε/100, η = ε/40; c = c_1(1,η,κ′); M = ⌊2/c⌋; c′ = min(κ′,c_1(M,η/c,κ′)); ε′ = c′κ′/2; L = L(M,ε′) from (L).
*Step 1 (Σ becomes a union of ≤ M cells).* Lemma 1 for E = Σ, B = S (q = 1, b = 5/3), cells of length cT: E(S,Σ) ≤ E(S,Σ*)+(5/3)ηT+C. Σ* consists of at most M cells, because each has |Σ∩I| > cT/2; |Σ*| ≤ (1+2κ′)T. If Σ* = ∅, we are done.
*Step 2 (S becomes a union of cells).* Lemma 1 for E = S, B = Σ* (q = M intervals of length b = cT, η/c in the place of η), cells of length c′: E(S,Σ*) ≤ E(S*,Σ*)+ηT+C, |S*| ≤ 1+2κ′, S* ⊂ [a−β−c′,b+α+c′].
*Step 3 (the long component).* Let [a_0,b_0] be the union of the cells that meet K, K_1 = [a_0−c′,b_0+c′], S_1 = S*∪K_1. |S_1| ≤ 1+2κ′+4c′ ≤ 1+6κ′. Since K_1 ⊃ [a−c′,b+c′], S_1 reaches at most α beyond K_1 on the right and at most β on the left. S_1 is a union of cells with a hull ≤ 5/3+6c′ ≤ 2; so it has at most 2/c′ components.
*Step 4 (far parts of Σ*).* (L) for S_1, Σ*, ε′: there is a union Σ_1 of components of Σ* with |hull Σ_1| ≤ 2LT and
 E(S_1,Σ*) ≤ E(S_2,Σ_1)+ε′|S_1||Σ*|+C(M,ε′), S_2 = S_1+[0,s], s = ε′|S_1|.
|S_2| ≤ |S_1|(1+2ε′/c′) = |S_1|(1+κ′). The component of S_2 that contains K_1+[0,s] is at least as long as K, and S_2 reaches at most α (right) and β (left) beyond it. So (P) applies to S_2: A(S_2,Y) ≤ ½|S_2||Y| for every finite union Y.
*Step 5 (finitely many shapes).* Up to translations S_1 is one of finitely many unions of cells of length c′ in an interval of length 2, S_2 is determined by S_1, and Y = T^{−1}Σ_1 is a union of cells of length c in an interval of length 2L+2c. So the pairs (S_2,Y) belong to a finite set that depends only on ε. By Lemma 2
 E(S_2,TY) ≤ π|S_2||Y|T+2πηT+C(ε).
Sum: E(S,Σ) ≤ [π(1+κ′)(1+6κ′)(1+2κ′)+(8/3+2π)η+κ′]T+C(ε) ≤ (π+ε)T+C(ε), as the bracket is ≤ π+.30ε+.23ε+.01ε. ∎

## 4. Statement 3, first part: S regular at a fixed scale (Section 5 treats every S)

**Proposition 3.** For ε, g_0 ∈ (0,1] there are θ > 0 and C, depending only on ε, g_0, such that: let S be as in (b), |S+[−g_0|S|/2,g_0|S|/2]| ≤ (1+ε/100)|S|, S_2 an ARBITRARY measurable set with |S_2| ≤ θ|S|, Σ ANY measurable set of finite measure. Then C(S∪S_2,Σ) ≤ Ce^{(π+ε)|S||Σ|}.
(A union of at most N intervals satisfies the condition with g_0 = ε/(100N). For S = K an interval, θ depends on ε only.)
*Tools: (N), (TN), Statement 1(b). Idea: a random lattice (Nazarov) turns S_2 into few single frequencies; these are removed by difference operators; one window brings the problem back to the line.*

*Constants, in the order of their choice:* κ′ = ε/100, η = ε/40, Λ = log(2C_T/κ′); c = (η/(20πeΛ))e^{−1−50Λ/η}; M = ⌊4/c⌋, ε′ = κ′/M; A = 100/g_0; B = log(3e(1+2A/ε′)); θ = η/(200AB(Λ+1)). By (N) we may assume T ≥ T_0(ε,g_0). |S| = 1, |Σ| = T, S∩S_2 = ∅, J = hull S, |J| ≤ 5/3. f ∈ L²(S∪S_2), ‖f‖ = 1, ∫_{ℝ∖Σ}|f^|² ≤ 2δ, δ = δ(S∪S_2,Σ).

*Step 1 (the lattice).* Let v be uniformly distributed in [V,2V], V = AT. For every x the mean number of the n ≠ 0 with x+n/v ∈ S_2 is ≤ 6V|S_2|. [For n > 0, y = n/v: Σ_nP(n/v ∈ B) = ∫_B(Vy²)^{−1}Σ_{Vy≤n≤2Vy}n dy, and the sum is 0 if 2Vy < 1 and ≤ (Vy+1)2Vy ≤ 6V²y² otherwise.] So, with N_* = 1+24AθT, the x with #(S_2∩(x+ℤ/v)) > N_* have on average at most ¼ of the mass of |f|². Fix a v for which this is true. For Γ = x_0+ℤ/v, 0 ≤ x_0 < 1/v, let P_{x_0}(t) = Σ_{y∈Γ}f(y)e^{−2πiyt}; |P_{x_0}| has the period v. By Parseval Σ_j|f^(t+jv)|² = v^{−1}∫_0^{1/v}|P_{x_0}(t)|²dx_0 and ∫_0^v|P_{x_0}|²dt = vΣ_{y∈Γ}|f(y)|². Let Σ_v ⊂ [0,v) be Σ mod v, |Σ_v| ≤ T. If t ∉ Σ_v, then no t+jv is in Σ. So ∫_0^{1/v}∫_{[0,v)∖Σ_v}|P_{x_0}|²dt dx_0 ≤ 2vδ, while the x_0 with #(Γ∩S_2) ≤ N_* have ∫‖P_{x_0}‖²dx_0 ≥ ¾v. So there is one Γ with #(Γ∩S_2) ≤ N_* and
 (4.1) λ := ∫_{[0,v)∖Σ_v}|P|² ≤ 3δ‖P‖², P = P_{x_0} ≠ 0, ‖·‖ = norm of L²(0,v).
P = P_0+P_2 (frequencies in Γ∩S and in Γ∩S_2), ‖P‖² = ‖P_0‖²+‖P_2‖².

*Step 2 (Σ_v becomes a union of ≤ M cells).* Divide [0,v) into cells I of equal length ℓ ∈ [cT/2,cT]; Σ′ = union of the cells with |Σ_v∩I| > (1−κ′)|I|: at most M cells, |Σ′| ≤ (1+2κ′)T. As in Lemma 1 (one interval J, b = 5/3) replace P_0 on I by a polynomial of degree < m = ⌊ηT/(4Λ)⌋+1 times an exponential; the sum of the errors is ≤ m²(πebcT/m)^{2m}‖P_0‖² ≤ e^{−12T}‖P_0‖². P_2 is a sum of ≤ N_* exponentials. (TN) with ν ≤ m+N_* on the cells not in Σ′ gives, since N_*Λ ≤ Λ+ηT/8,
 (4.2) ∫_{[0,v)∖Σ′}|P|² ≤ C(ε)e^{ηT}(λ+e^{−12T}‖P_0‖²).

*Step 3 (P_2 is removed).* Let y_1,…,y_r, r ≤ N_*, be the points of Γ∩S_2, τ_0 = ε′T/N_*, τ_k independent and uniform in [0,τ_0], and H = Π_k(1−e^{−2πiy_kτ_k}T_{τ_k})P, (T_τP)(t) = P(t−τ). The coefficient at y is multiplied by μ(y) = Π_k(1−e^{2πi(y−y_k)τ_k}); μ(y_k) = 0, so H has frequencies in Γ∩S only.
*Claim: for T ≥ T_0 one can choose the τ_k such that |μ| ≥ e^{−ηT} on Γ∩S.* For d > 0 and u = dτ_k, |1−e^{2πiu}| ≥ 4dist(u,ℤ) gives E|1−e^{2πidτ_k}|^{−1/2} ≤ 3max(1,(dτ_0)^{−1/2}). For y ∈ Γ∩S the numbers |y−y_k| are, on each side of y, different multiples of 1/v. So E|μ(y)|^{−1/2} ≤ 3^{N_*}Π_{j≤N_*}max(1,w/j), w = v/τ_0, and this is ≤ (3e(1+w/N_*))^{N_*} ≤ (3e(1+2A/ε′))^{N_*} = e^{BN_*}. As BN_* ≤ B+.12ηT and #(Γ∩S) ≤ 5AT, the probability that |μ(y)| < e^{−ηT} for some y ∈ Γ∩S is ≤ 5AT·e^{BN_*−ηT/2} < 1. ∎(Claim)
So ‖P_0‖² ≤ e^{2ηT}‖H‖². H(t) is a sum of ≤ 2^{N_*} unimodular multiples of values P(t−s), 0 ≤ s ≤ ε′T. So with Σ″ = Σ′+[0,ε′T] (mod v), |Σ″| ≤ |Σ′|+Mε′T ≤ (1+3κ′)T,
 (4.3) ∫_{[0,v)∖Σ″}|H|² ≤ 4^{N_*}∫_{[0,v)∖Σ′}|P|² ≤ Ce^{ηT/10}∫_{[0,v)∖Σ′}|P|².

*Step 4 (back to the line).* Let n = ⌈12T⌉, φ(t) = (sin(πg_0t/n)/(πg_0t/n))^n; its spectrum is in [−g_0/2,g_0/2]. φ ≥ 5/6 for |πg_0t/n| ≤ n^{−1/2} and |φ| ≤ (n/(πg_0|t|))^n give ∫_{|t|>v/4}|φ|² ≤ e^{−12T}‖φ‖², because v/4 ≥ 25T/g_0 ≥ en/(πg_0). For 0 ≤ a < v let H_a = Hφ(·−a), W_a = [a−v/4,a+v/4], Σ_a = (Σ″+vℤ)∩W_a; |Σ_a| ≤ |Σ″| as |W_a| < v. Since |H| has the period v, ∫_0^v‖H_a‖²da = ‖φ‖²‖H‖² (norm of L²(ℝ) for H_a, φ), and ∫_0^v∫_{ℝ∖Σ_a}|H_a|²dt da ≤ ‖φ‖²(∫_{[0,v)∖Σ″}|H|²+e^{−12T}‖H‖²). H_a is the transform of a function in L²(S^♯), S^♯ = S+[−g_0/2,g_0/2]. So for some a
 δ(S^♯,Σ_a) ≤ ‖H‖^{−2}∫_{[0,v)∖Σ″}|H|²+e^{−12T}.
S^♯ satisfies the hypothesis of (b) with K+[−g_0/2,g_0/2] in the place of K and the same α, β; |S^♯| ≤ 1+κ′. By Statement 1(b) with ε/4: δ(S^♯,Σ_a) ≥ C^{−1}e^{−(π+ε/4)(1+κ′)(1+3κ′)T} ≥ C^{−1}e^{−(π+ε/2)T}, which is ≥ 2e^{−12T} for T ≥ T_0. So ‖H‖² ≤ Ce^{(π+ε/2)T}∫_{[0,v)∖Σ″}|H|². With (4.2), (4.3)
 ‖P_0‖² ≤ Ce^{(π+ε/2+4η)T}(λ+e^{−12T}‖P_0‖²), so (4.4) ‖P_0‖² ≤ Ce^{(π+ε/2+4η)T}λ for T ≥ T_0.

*Step 5 (P_2).* |[0,v)∖Σ_v| ≥ v/2 and P_2 is a sum of ≤ N_* exponentials; (TN) gives ‖P_2‖² ≤ 4(4C_T)^{2N_*}∫_{[0,v)∖Σ_v}|P_2|² ≤ Ce^{ηT}(2λ+2‖P_0‖²). So ‖P‖² ≤ Ce^{(π+ε/2+5η)T}λ ≤ 3Cδe^{(π+ε/2+5η)T}‖P‖² by (4.1), and δ ≥ C^{−1}e^{−(π+ε)T}. ∎

## 5. Statement 3 for every S as in (b): PROVED

**Theorem 3.** For ε ∈ (0,1] there are θ > 0, C, depending on ε only: S as in (b), S_2 measurable, |S_2| ≤ θ|S|, Σ measurable of finite measure ⟹ C(S∪S_2,Σ) ≤ Ce^{(π+ε)|S||Σ|}.
*Tools: (N), (TN), Langer's lemma [an exponential polynomial ≢ 0 with ν coefficients and real frequencies λ_j has ≤ ν−1+(λ_max−λ_min)Δ/2π real zeros in an interval of length Δ], Statement 1(b), Section 4.*
*What is new against Section 4:* the window of Step 4 needs a regular set. A wild S is first replaced, on the lattice, by a union of cells. This needs a period v for which Σ mod v lies in a short arc.

Notation of Section 4: |S| = 1, |Σ| = T ≥ T_0(ε), κ′, η, Λ, c, M, J. *Further constants, in the order of their choice:* ϵ_3 = κ′/200, η_3 = η/(8M log(4C_T/κ′)), c′ = min(κ′,(η_3/πe)e^{−7/η_3}), g_0 = c′κ′/3. For κ_i ∈ (0,1): M_1 = 1/(cκ_i), γ = 1−cos2πϵ_3, R = ⌈4M_1/γ⌉, κ_{i+1} = κ′³c/(10⁵R^{M_1}); κ_1 = ½; 1 ≤ i ≤ i_max = ⌈8/(κ′c)⌉+1. All constants below depend on ε only, because i ≤ i_max.

*Step 0.* f, δ as in Section 4, f_S = f1_S, f_2 = f−f_S. (N) for (S_2,Σ): e^{−C_0θT−C_0}‖f_2‖² ≤ ∫_{ℝ∖Σ}|f_2^|² ≤ 4δ+2‖f_S‖². So either δ ≥ C^{−1}e^{−C_0θT} and we are done, or (θ ≤ η/C_0) ‖f_S‖² ≥ C^{−1}e^{−ηT}, which we assume.

*Step 1 (heavy cells).* Divide the ξ-line into cells I of length cT, d_I = |Σ∩I|/(cT). For some i ≤ i_max the cells with κ_{i+1} ≤ d_I < κ_i contain at most κ′cT/8 of the measure of Σ ("middle part"). Fix this i. Cells with d_I ≥ κ_i are heavy, there are at most M_1 of them, with centres s_1,s_2,…; by a translation s_1 = 0. The part of Σ in the cells with d_I < κ_{i+1} is the light part.

*Step 2 (the period).* F_R(θ) = Σ_{|k|<R}(1−|k|/R)e^{2πikθ} ∈ [0,R], Q(θ) = Π_iF_R(θ_i)·(1−γ^{−1}Σ_i(1−cos2πθ_i)), Q_+ = max(Q,0) ≤ R^{M_1}. If Q_+(θ) > 0, all θ_i are within ϵ_3 of integers. All Fourier coefficients of Q are ≥ 0 and Q̂(0) ≥ ¾: with G(k) = Π(1−|k_i|/R)_+ the coefficient of ΠF_R·(1−cos2πθ_i) at k is G(k)−½G(k+e_i)−½G(k−e_i), which is G(k)/R if k_i = 0 and ≤ 0 otherwise; and M_1/(Rγ) ≤ ¼.
For V = AT let w be uniform in [1/(2V),1/V], v = 1/w, Q_+(w) := Q_+(s_1w,s_2w,…).
**Lemma 3.** For every A_0 there is a finite list of numbers A ≥ A_0, depending on ε, i, A_0 only, such that for T ≥ T_0 and all s_1,s_2,… one A of the list satisfies
(i) EQ_+ ≥ ½; (ii) E[Q_+(w)·w·#{n ≠ 0 : nw ∈ B}] ≤ (|B|+κ′/4)EQ_+ for all measurable B ⊂ [−2,2].
*Proof.* Q_+ is a fixed continuous function on the torus 𝕋^{M_1}; let q = Σ_{|k|≤R_1}q_ke^{2πik·θ} (|k| = max|k_i|) with |Q_+−q| ≤ κ′/1000. Let y_1 = κ′/(1000R^{M_1}), then ϵ_8, then ϵ_7 small. The intervals (ϵ_7A_lT,A_lT/ϵ_7), A_l = A_0ϵ_7^{−2l}, l ≥ 0, are disjoint, and there are at most (2max(R,R_1)+1)^{M_1} numbers D_k = Σk_is_i with |k| ≤ max(R,R_1). So for one A = A_l of a finite list every D_k satisfies |D_k| ≤ ϵ_7V or |D_k| ≥ V/ϵ_7. In the first case |e^{2πiD_kw}−1| ≤ 2πϵ_7, in the second |Ee^{2πiD_kw}| ≤ ϵ_7.
(i) As Q̂ ≥ 0, EQ_+ ≥ EQ = ΣQ̂(k)Re Ee^{2πiD_kw} ≥ Q̂(0)−ϵ_7ΣQ̂(k) = Q̂(0)−ϵ_7Q(0) ≥ ¾−ϵ_7R^{M_1} ≥ ½.
(ii) Let B ⊂ (0,2]; the other side is the same. With y = nw the left side is ∫_BE_ydy, E_y = 2VΣ_{Vy≤n≤2Vy}Q_+(y/n)y/n². Since 2VΣ_{Vy≤n≤2Vy}y/n² is ≤ 3 and equals 1+O(1/(Vy)), E_y ≤ 3R^{M_1} and E_y = Σq_ke_k(y)+O(3κ′/1000), e_k(y) = 2VΣ_{Vy≤n≤2Vy}e^{2πiD_ky/n}y/n². If |D_k| ≤ ϵ_7V, then e_k(y) = 1+O(ϵ_7+1/(Vy)). If |D_k| ≥ V/ϵ_7, then ∫_{y_1}^2|e_k|²dy = 4V²Σ_{n,n′≤4V}∫e^{2πiD_k(1/n−1/n′)y}y²(nn′)^{−2}dy over the y ∈ [y_1,2] with n,n′ ∈ [Vy,2Vy]. One term is ≤ 8/(Vy_1)², and by partial integration ≤ 2/(|D_k||n−n′|). We use the first bound for |n−n′| ≤ ϵ_8V and the second one for the other pairs: ∫_{y_1}^2|e_k|² ≤ 64(ϵ_8+1/V)y_1^{−2}+16ϵ_7(1+log(4/ϵ_8)). As EQ_+ is, up to κ′/1000+Cϵ_7, the sum of the q_k with |D_k| ≤ ϵ_7V, we get ∫_{y_1}^2|E_y−EQ_+|dy ≤ κ′/50 for small ϵ_8, ϵ_7 and V ≥ V_0; and ∫_0^{y_1}E_ydy ≤ κ′/300. So the left side of (ii) is ≤ |B|EQ_++κ′/10 ≤ (|B|+κ′/4)EQ_+. ∎

*Step 3 (choice of v and of a class).* Let A_0 be the maximum of 100/g_0, 3c/ϵ_3, 100M²η_3/(κ′c′), 10⁶R^{M_1}/(κ′³c), and A as in Lemma 3. Let P′ be the law of w with density Q_+/EQ_+ with respect to P; P′ ≤ 2R^{M_1}P, and P′-almost surely all s_i/v are within ϵ_3 of integers.
(a) *With P′-probability ≥ 1−κ′/100 every cell I of [0,v) (length ℓ ∈ [cT/2,cT]) with |Σ_v∩I| > (1−κ′)ℓ lies within 3cT/2 of some s_i mod v.* Let φ be the sum of the translates by vℤ of the indicator of the light part Σ_l. Σ_I(∫_Iφ)² ≤ |{(s,s′) ∈ Σ_l² : s−s′ ∈ vℤ+[−ℓ,ℓ]}|. For |s−s′| > ℓ this event has P-probability ≤ 18c/A; the pairs with |s−s′| ≤ cT have measure ≤ T·3κ_{i+1}cT. So the P-probability that ∫_Iφ ≥ κ′ℓ/4 for some I is ≤ 64(3κ_{i+1}c+18c/A)/(κ′c)², and the P′-probability is ≤ κ′/100 by the choice of κ_{i+1} and A_0. Otherwise a cell I with |Σ_v∩I| > (1−κ′)ℓ contains less than κ′ℓ/4 of the light and at most κ′cT/8 ≤ κ′ℓ/4 of the middle part mod v, so it meets a heavy cell mod v.
(b) *For every x, P′(#{n ≠ 0 : x+nw ∈ S_2} > K_2AθT) ≤ κ′/100, K_2 = 800R^{M_1}/κ′*, because the P-mean is ≤ 4V|S_2| [E#{n ≥ 1 : nw ∈ B} = 2V∫_BΣ_{Vy≤n≤2Vy}n^{−1}dy ≤ 4V|B|].
(c) *For x ∈ S, P′(w#(S∩(x+wℤ)) ≤ 1+κ′) ≥ κ′/2*: by Lemma 3(ii) with B = S−x the P′-mean is ≤ 1/V+1+κ′/4 ≤ 1+κ′/3; Markov.
So for some w (a) holds and the x ∈ S with (b), (c) carry at least (κ′/5)‖f_S‖² of the mass of f_S. These conditions depend only on the class x+ℤ/v. As in Section 4, Step 1, there is a class Γ with #(Γ∩S_2) ≤ N_* := 1+K_2AθT, #(Γ∩S) ≤ (1+κ′)v and
 (5.1) λ ≤ Cδ‖f_S‖^{−2}‖P_0‖² ≤ Cδe^{ηT}‖P_0‖², P_0 ≠ 0.

*Step 4 (S_2 is removed).* ε′ := min(κ′/M,c), θ := η/(200K_2AB(Λ+1)+C_0) with B as in Section 4 and the largest values of A, K_2, B (finitely many); so θ depends on ε only. Steps 2 and 3 of Section 4 hold with the new N_*: we get Σ′, Σ″ = Σ′+[0,ε′T] (≤ M intervals B_1,B_2,…, |Σ″| ≤ (1+3κ′)T ≤ 2T) and H = Σ_{y∈Γ∩S}h(y)e^{−2πiyt} with e^{−2ηT}‖P_0‖² ≤ ‖H‖² ≤ Ce^{ηT}‖P_0‖²,
 (5.2) λ_H := ∫_{[0,v)∖Σ″}|H|² ≤ Ce^{2ηT}(λ+e^{−12T}‖P_0‖²).
By (a) and A ≥ 3c/ϵ_3, Σ″ ⊂ [−2ϵ_3v,2ϵ_3v] mod v. (If Σ′ = ∅, (4.2) gives ‖P_0‖² ≤ Ce^{ηT}λ, and (5.1) gives the claim.)

*Step 5 (thin cells).* Divide the x-line into cells I of length c′. For y ∈ Γ write h(y) = u(y)+r(y), u(y) = v^{−1}∫_{Σ″}H(t)e^{2πiyt}dt with Σ″ ⊂ [−2ϵ_3v,2ϵ_3v] ⊂ ℝ, r = the same integral over the rest of the period; Σ_Γ|r|² = λ_H/v. On I replace the part of u from B_q (centre s′_q, length ≤ 2T) by e^{2πiys′_q} times its Taylor polynomial of degree < m_1 = ⌈η_3T⌉ at the centre of I. The error is ≤ (πec′T/m_1)^{m_1}‖H‖v^{−1/2} ≤ e^{−7T}‖H‖v^{−1/2}. So u = p_I+error on I, p_I has at most Mm_1 coefficients and frequencies |s′_q| ≤ 2ϵ_3v.
Call I thin if Z := (Γ∩I)∖S has at least κ′#(Γ∩I) points. Let t_0² = 2(#Z)^{−1}Σ_Z|p_I|², Y = {y ∈ I : |p_I(y)| ≤ t_0}. Y contains at least ½#Z ≥ ½κ′(c′v−1) points of Γ. |p_I|²−t_0² is an exponential polynomial with ≤ 2M²m_1+1 coefficients and frequencies in [−4ϵ_3v,4ϵ_3v]; by Langer's lemma Y is a union of at most 2M²m_1+8ϵ_3vc′+1 intervals. (Here the short arc is used.) An interval of length l contains ≤ lv+1 points of Γ. So v|Y| ≥ ½κ′(c′v−1)−2M²m_1−.04κ′c′v−1 ≥ ¼κ′c′v by the choice of A_0. (TN): sup_I|p_I| ≤ (4C_T/κ′)^{Mm_1}t_0 ≤ Ce^{ηT/8}t_0, hence Σ_{Γ∩I}|p_I|² ≤ Ce^{ηT/4}Σ_Z|p_I|². On Z h = 0, so |p_I| ≤ |r|+error there. Let H′ be the part of H with frequencies in cells that are not thin. Summation over the ≤ 3/c′ thin cells that meet S gives
 (5.3) ‖H−H′‖² = vΣ_{thin}|h|² ≤ Ce^{ηT}(λ_H+e^{−13T}‖H‖²).

*Step 6 (a tame set).* Let S′ be the union of the cells that meet S and are not thin, and of K_1 = [a_0−c′,b_0+c′] as in Section 3, Step 3. Cells inside K are not thin. A cell that is not thin has more than (1−κ′)(c′v−1) points of Γ∩S; as #(Γ∩S) ≤ (1+κ′)v, |S′| ≤ (1+κ′)(1−κ′)^{−1}(1−1/(c′v))^{−1}+4c′ ≤ 1+7κ′. S′ has at most 3/c′ components and reaches at most α, β beyond K_1. So S^♯ = S′+[−g_0/2,g_0/2], g_0 = c′κ′/3, satisfies the hypothesis of (b), and |S^♯| ≤ 1+8κ′.

*Step 7 (end).* Section 4, Step 4, for H′, S′, g_0 (A ≥ 100/g_0) and Statement 1(b) with ε/4:
 C^{−1}e^{−(π+.64ε)T} ≤ δ(S^♯,Σ_a) ≤ ‖H′‖^{−2}∫_{[0,v)∖Σ″}|H′|²+e^{−12T}, as (π+ε/4)(1+8κ′)(1+3κ′) ≤ π+.64ε.
So ‖H′‖² ≤ Ce^{(π+.64ε)T}(2λ_H+2‖H−H′‖²), and with (5.3) ‖H‖² = ‖H′‖²+‖H−H′‖² ≤ Ce^{(π+.64ε+η)T}(λ_H+e^{−13T}‖H‖²). For T ≥ T_0 the last term is absorbed. With (5.2), again after absorbing,
 ‖P_0‖² ≤ e^{2ηT}‖H‖² ≤ Ce^{(π+.64ε+5η)T}λ ≤ Ce^{(π+.64ε+6η)T}δ‖P_0‖² by (5.1).
As 6η = .15ε, δ ≥ C^{−1}e^{−(π+ε)T}. ∎

## 6. Summary of tools and constants; what was not checked

- (R) was replaced by Lemma 1 everywhere, because the proofs need c_0 independent of b·|E| (Section 0). Lemma 1 uses (N) and Nazarov's Turán lemma (TN).
- Statement 1(a): (N), (H), Lemma 1. Statement 1(b): (N), (L), (P), Lemma 1. Statement 2: (N), Lemma 1 and its hypothesis. Statement 3: (N), (TN), Langer's lemma, and Statement 1(b) for finite unions S^♯.
- C depends on ε only in Statements 1 and 3, on ε and H only in Statement 2 (not on κ, because one may assume κ < C_0). θ in Statement 3 depends on ε only; the value from the proof is extremely small (the numbers κ_i are iterated exponentials).
- In Statement 1(a) and 2 the reduced set S* may be much smaller than S; it must be enlarged inside the interval before the hypothesis on the hull can be used (Section 2, Step 1).
- Statement 3 does not follow from (R) directly: S∪S_2 is not contained in boundedly many intervals, and Σ is arbitrary. This is why a random lattice is used.
- *Not checked:* (N), (L), (H), (P), (TN) and Langer's lemma were taken as given. The proofs have had only my own check. No computation is part of a proof (one estimate in Section 4, Step 3, was also tested numerically).
