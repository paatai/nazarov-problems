Curated by Paata Ivanisvili

# N131, closing gaps (Lemma G, Lemma E) and reduction to one set (sup argument): blind reconstruction, level 1

STATUS: FINAL, 2:45 PM PT, 30 December 2026 (first part 2:06 to 2:34 PM PT; check of the BOUND rules from 2:44 PM PT). Read: `blind_inputs/n131_CLOSING_GAPS.md` (md5 9f7aa96f3a346cc6911e13150de03e6e), `blind_inputs/n131_SUP_ARGUMENT.md` (md5 96bb5231ebdf6fcb98a928855363d11e), `blind_inputs/n131_NOISE.md` (md5 1a37ed444b241d8134e452565653f829), and my own reports `n131_R_blind_reconstruction.md`, `n131_O2_blind_reconstruction.md`. For the last check also `n131_BOUND_audit_version/blind_statements_BOUND.md` and, of `BOUND_FINAL_D.md`, only the sections 0 and 1 (definitions, results); a search for the headings also showed the first lines of its Lemmas 4 to 8. The proofs there were not read. Of the other files in `blind_inputs` on N131 only the title lines were seen, when I looked for BOUND.

## 0. Verdicts
| Statement | Verdict | Level |
|---|---|---|
| Lemma G | **PROVED** (Section 1) | 1 |
| Lemma E (a) | **PROVED** from Theorem W (Section 2) | this step 1; Theorem W (own proof in [O2]) is level 2 |
| Lemma E (b) | **PROVED** from Theorem W (Section 2) | as for (a) |
| Reduction theorem (Theorem R1) | **PROVED** (Section 3); all rules, also [BOUND, Theorem 1(a)–(d)], have the property (R) (3.2, 3.5) | 1, with [BOUND, Theorem 1], [NOISE, Statement 1] and the transplantation theorem as black boxes |

## 1. Lemma G
**1.1. Attempt to refute.** `n131_A5_blind_code/martin.py`: u_T from u_T' = ±P/|∏(x−a_k)(x−b_k)|^{1/2}, P monic of degree m, ∫P/|∏|^{1/2} = 0 over each component. 4000 random pairs T, T″ (2 to 5 intervals, gaps kept, reduced or closed), 69180 points: no violation of u_T(x) ≤ u_{T″}(φ(x)).
**1.2. The equation of u_T.** For a bounded function f on ℝ with compact support that is C² near x let Λf(x) = (1/π)pv∫(f(x)−f(t))(x−t)^{−2}dt.
*Lemma 1.1.* u_T is unique, u_T(z̄) = u_T(z), and Λu_T = 1 on int T.
*Proof.* The difference of two such functions is continuous, bounded, harmonic in ℂ∖(ℝ∖int T) and 0 on ℝ∖int T, so it is 0 (maximum principle; the single point ∞ has harmonic measure 0). This gives uniqueness and the symmetry. In the upper half-plane u_T−y is bounded and harmonic with the boundary values f = u_T|_ℝ (continuous, compact support), so u_T(x+iy) = y+(P_y∗f)(x), P_y the Poisson kernel. Let x ∈ int T; u_T is harmonic near x, so f is smooth near x, and by symmetry ∂_yu_T(x) = 0. On the other hand (P_y∗f(x)−f(x))/y = (1/π)∫(f(t)−f(x))((x−t)²+y²)^{−1}dt → −Λf(x) as y → 0+. So 0 = 1−Λf(x). ∎
**1.3. One gap.** It is enough to reduce one gap, since T″ is reached (up to a translation of the whole set) by reducing the gaps one after the other; after each step the set is a finite union again, and the maps φ are composed. So let T = L∪R, max L < min R, L, R finite unions of disjoint closed intervals (intervals I_i which touch after an earlier step are united to one component), 0 < δ ≤ min R−max L, T_δ = L∪(R−δ), φ(x) = x on L, φ(x) = x−δ on R. Let u = u_T, ψ(x) = u_{T_δ}(φ(x)) for x ∈ T.
Let x ∈ int L. Put K_L(x) = (1/π)∫_{ℝ∖L}(x−t)^{−2}dt and Λ_Lf(x) = (1/π)pv∫_L(f(x)−f(t))(x−t)^{−2}dt+K_L(x)f(x). Lemma 1.1 for T and for T_δ gives (u = 0 off T, u_{T_δ} = 0 off T_δ)
Λ_Lu(x) = 1+(1/π)∫_Ru(t)(t−x)^{−2}dt, Λ_Lψ(x) = 1+(1/π)∫_Rψ(t)(t−δ−x)^{−2}dt.
Here 0 < t−δ−x ≤ t−x for t ∈ int R. So for w = ψ−u
(1.1) Λ_Lw(x)−(1/π)∫_Rw(t)(t−δ−x)^{−2}dt = (1/π)∫_Ru(t)[(t−δ−x)^{−2}−(t−x)^{−2}]dt ≥ 0, x ∈ int L,
and in the same way for x ∈ int R with L and R interchanged. Define W on ℝ by W(φ(x)) = w(x), x ∈ T, W = 0 off T_δ (at a common end point of L and R−δ, if δ is the whole gap, u = 0 from both sides, so W is well defined there: W = u_{T_δ} > 0). W is continuous on ℝ and smooth in φ(int L)∪φ(int R), and (1.1) says ΛW ≥ 0 there.
*W ≥ 0.* If not, W has a negative minimum at a point x_0. W = 0 off T_δ; at the end points of the components of L and of R−δ u∘φ^{−1} = 0, so W ≥ 0 there. So x_0 ∈ φ(int L)∪φ(int R), and ΛW(x_0) = (1/π)∫(W(x_0)−W(t))(x_0−t)^{−2}dt < 0, because the integrand is ≤ 0, and it is < 0 for large |t|. This contradicts ΛW ≥ 0. ∎
So u_T(x) ≤ u_{T″}(φ(x)) for x ∈ T, and the maxima satisfy m(T) ≤ m(T″). ∎ **Lemma G: PROVED (level 1).**
*Remark.* u_T(x) is the mean exit time from T of the Cauchy process with the generator −Λ. Closing a gap turns jumps out of T into jumps into T.

## 2. Lemma E
Quoted from my own reports: [O2] = `n131_O2_blind_reconstruction.md`. **Theorem W** ([O2], 1.3; there proved with S4, that is at level 2): let S satisfy (W1), (W2) for the component [a,b], ℓ(x) = L(dist(x,[a,b])), L ≥ 0 a nonincreasing step function with bounded support. If F ∈ PW_{tΣ} and ∫_{ℝ∖S}|F|²e^{−2πtℓ} ≤ 1, then sup_S|F| ≤ exp(πt(max_{x∈[a,b]}[|Σ|u_S(x)+E_xℓ(X_τ)]+o(1))), exit from S, o(1) → 0 for t → ∞, uniformly in F.
**2.1. Numerical attempt to refute (a)** (it is enough to take T = S′): see 2.4.
**Lemma 2.1 (pointwise bounds are uniform).** Let K be a component of T and A_y(T,T′) ≤ β for every y ∈ K. Then for every ε > 0 there is C with |F(y)|² ≤ Ce^{2πt(β+ε)}∫_{ℝ∖T}|F|² for all y ∈ K, t ≥ 1, F ∈ PW_{tT′}.
*Proof.* Let E_n be the set of all y ∈ K with |F(y)|² ≤ ne^{2πt(β+ε/2)}∫_{ℝ∖T}|F|² for all t ≥ 1 and F ∈ PW_{tT′}. E_n is closed (F is continuous) and ∪E_n = K, so δ_n = |K∖E_n| → 0. Let ∫_{ℝ∖T}|F|² = 1. By Nazarov's inequality log|F|² ≤ C_1t on {dist(z,K) ≤ 1}. Let y ∈ K, r = min(1,|K|/2); one of the intervals [y,y+r], [y−r,y] lies in K, call it J. By Beurling's projection theorem a Brownian motion from y leaves B(y,r) before it hits J∩E_n with a probability ≤ C(δ_n/r)^{1/2}. As log|F|² is subharmonic, log|F(y)|² ≤ log n+2πt(β+ε/2)+C_1t·C(δ_n/r)^{1/2} ≤ log n+2πt(β+ε), if n is large enough (independently of y, t, F). ∎
**2.2. Proof of (a).** Let F ∈ PW_{tT′}, ∫_{ℝ∖T}|F|² = 1. As T ⊂ S′, ∫_{ℝ∖S′}|F|² ≤ 1. Theorem W with S = S′, Σ = T′, |T′| = 1, ℓ = 0 gives |F(x)|² ≤ e^{2πt(m(S′)+o(1))} for all x ∈ S′ ⊃ T (the maximum of u_{S′} over [a,b] is ≤ m(S′)). For bounded t ≥ 1 use Nazarov's inequality. ∎
**2.3. Proof of (b).** Let |T′| = 1, F ∈ PW_{tT′}, ∫_{ℝ∖T}|F|² = 1, 0 < ε ≤ 1. By Lemma 2.1 |F|² ≤ C_εe^{2πt(β_i+ε)} on K_i, for all i.
Let D ≥ e_* be so large that L = 0 on (D,∞) and dist(·,[a,b]) ≤ D on K. L_ε = L+2ε on [0,D], L_ε = 0 on (D,∞): a nonincreasing step function with bounded support. ℓ_ε(x) = L_ε(dist(x,[a,b])). On K_i ℓ_ε ≥ β_i+2ε. As K ⊂ ℝ∖S′ and ℝ∖(S′∪K) ⊂ ℝ∖T (T = T_0∪K ⊂ S′∪K),
∫_{ℝ∖S′}|F|²e^{−2πtℓ_ε} ≤ ∫_{ℝ∖T}|F|²+Σ_i∫_{K_i}|F|²e^{−2πt(β_i+2ε)} ≤ 1+C_ε|K|.
Theorem W (S = S′, Σ = T′) gives |F|² ≤ C exp(2πt(Q_ε+o(1))) on S′, Q_ε = max_{x∈[a,b]}[u_{S′}(x)+E_xℓ_ε(X_τ)], τ the exit time from S′.
*From the exit from S′ to the exit from [a,b].* Let τ_1 ≤ τ be the exit time of the Cauchy process from [a,b]. If X_{τ_1} ∉ S′, then τ = τ_1. If X_{τ_1} ∈ S′, then dist(X_{τ_1},[a,b]) ≤ e_*, so L(dist(X_{τ_1},[a,b])) = L(0) ≥ L(dist(X_τ,[a,b])), because L is constant on [0,e_*] and nonincreasing. So E_xℓ_ε(X_τ) ≤ 2ε+E_xL(dist(X_{τ_1},[a,b])), and by the assumption Q_ε ≤ ½+2ε.
Hence |F|² ≤ C exp(2πt(½+3ε)) on S′ ⊃ T_0 for t ≥ t_ε, and |F|² ≤ C_εexp(2πt(½+ε)) on every K_i, as β_i ≤ ½. For t ≤ t_ε use Nazarov's inequality. So A(T,T′) ≤ ½ for every T′ with |T′| = 1: T is good. ∎
**2.4. Numerics for (a), T = S′ (not a part of the proof).** Quantity: the slope of log(1/δ(S,tΣ)) in c = πt|S||Σ| between two values of c, divided by the slope for interval/interval and by the limit 2m(S)/|S| that (a) allows. First search (`lemmaE_test.py`, c from 10 to 16, 2055 random sets S with (W1), (W2), Σ with 1 to 3 intervals): the largest ratio is 1.12, so *larger than 1*; the six largest values all belong to Σ = one interval, where (a) holds with equality in the limit. For the set of the largest value, S = [0,1]∪[1.021,1.337], larger t (`lemmaE_large_t.py`) gives the slope/limit 1.068, 1.022, 0.963, 1.029, 0.983 for c in (10,16), (20,30), (40,55), (70,90), (110,140): it oscillates around 1 with a decreasing amplitude; for three Σ with 2 or 3 intervals the same quotient stays ≤ 0.72. Second search (`lemmaE_test2.py`, only Σ with 2 or 3 intervals, c from 20 to 30, 349 sets): largest ratio 0.94. So there is no sign of a counterexample; the value 1.12 is an effect of finite t.
**Lemma E: PROVED**, given Theorem W (own proof, level 2; this step itself is level 1).

## 3. The reduction theorem
**3.1. What has to be made precise.** The theorem speaks of "the numbers that these rules give if ½θ|C_j| is replaced by ½|C_j|". At first sight this is not enough: for the proof one needs to know how the *true* bounds (with θ) are related to the *formal* ones (with 1). The following property of the rules is exactly what is used.
*Statements.* 𝒰(T,K,β): β is a universal bound for the union K of components of T, that is A_y(T,S) ≤ β|S| uniformly for y ∈ K, for every finite union S. 𝒫(T,κ,β): (κ,β) is an admissible pair of T, that is A_x(S,T) ≤ κu_S(x)+β|S| uniformly for x ∈ S, for every finite union S. A *rule* deduces one such statement from finitely many others.
**(R)** *The numbers κ and the conditions under which the rule may be applied do not depend on the numbers β_i of the inputs; the β of the output is f(β_1,…,β_k), where f ≥ 0 is nondecreasing in each β_i and f(θβ_1,…,θβ_k) ≤ θf(β_1,…,β_k) for θ ≥ 1.* (Conditions that are invariant under β ↦ θβ are allowed as well.)
**Lemma 3.1.** Suppose that θ ≥ 1 and that all rules satisfy (R). If β is a formal bound for K ⊂ T, then θβ is a universal bound for K ⊂ T; if (κ,β) is a formal pair of T, then (κ,θβ) is an admissible pair of T.
*Proof.* A universal bound or the second entry of a pair may be increased. Use induction on the number of rules in the derivation. Start: (|hull T|,0) is an admissible pair. (E): the true bound is θ times the formal one, by the definition of "formal". Any other rule: by induction it may be applied to the inputs θβ_i, and it gives f(θβ_1,…) ≤ θf(β_1,…), with the same κ. ∎
**3.2. The rules.** (R) holds for the rules whose statements I have:
| Rule | f | κ |
|---|---|---|
| start | 0 | \|hull T\| |
| (S1) | b | \|J\| |
| (Rem), bounds | b+β | – |
| (Rem), pairs | b+β | unchanged |
| (E) | ½\|C_j\|V(0)(g(0)+M)/g(0) (formal), θ times this (true) | – |
| [NOISE, Statement 1] | ν = ½V(τ+ρM), no inputs; ν ≤ θν | – |
| [NOISE, Statement 2] as a bound for K_1 | ½h_1+½V(h(M)+ρ_hM), no inputs | – |
| monotonicity T ⊂ T_1 | identity | unchanged |
| [BOUND, Theorem 1(a)] | ½∫_0^{σ_i}V(τ)(g(τ)+M)/(g(τ)+τ)dτ, no inputs | – |
| [BOUND, Theorem 1(b)] | β(τ_*), no inputs | – |
| [BOUND, Theorem 1(c)] | β(τ_*), no inputs | h_1−M |
The last three lines were added at 2:45 PM PT, when the BOUND statements were available; see 3.5.
**3.3. Uniformity, symmetry, scaling.** (i) A(S,Σ) = λμA(S/λ,Σ/μ) for |S| = λ, |Σ| = μ (dilation x = λx′ and t ↦ λμt). So θ = sup 2A(T,T′) over |T| = |T′| = 1. (ii) A(S,Σ) = A(Σ,S): δ(S,Σ) = 1−‖1_SQ_Σ‖², Q_Σ the projection onto PW_Σ; the adjoint Q_Σ1_S has the same norm and is by the Fourier transform (and a reflection) 1_ΣQ_S; and δ(tΣ,S) = δ(Σ,tS). (iii) If |F(x)|² ≤ Ce^{2πt(B+ε)}∫_{ℝ∖S}|F|² for x ∈ S, then 1 = ‖F‖² ≤ (1+C|S|e^{2πt(B+ε)})∫_{ℝ∖S}|F|²; so A(S,Σ) ≤ B if A_x(S,Σ) ≤ B for all x ∈ S (by Lemma 2.1 pointwise bounds are uniform). (iv) By Nazarov's inequality θ < ∞.
**3.4. Proof of the theorem, if all rules satisfy (R).** Suppose θ > 1. I show that for all T, T′ with |T| = |T′| = 1
(3.1) A(T,T′) ≤ ½θ−(θ−1)c_0.
Then ½θ = sup A(T,T′) ≤ ½θ−(θ−1)c_0, which is a contradiction. So θ ≤ 1, and this is the assertion.
*Case 1: T satisfies (G1).* By Lemma 3.1 the numbers θβ_j are universal bounds for the components K_j of T outside of B. For x ∈ K_j A_x(T,T′) ≤ θβ_j ≤ ½θ−θc_0. For x ∈ T∩B (S2) with the bounds θβ_j gives, since the outward majorant is homogeneous,
A_x(T,T′) ≤ u_B(x)+θE_xβ̃(X_τ) = θ(u_B(x)+E_xβ̃(X_τ))−(θ−1)u_B(x).
If u_B(x) ≥ c_0, this is ≤ ½θ−(θ−1)c_0. If u_B(x) ≤ c_0, it is ≤ θ(½−c_0) = ½θ−θc_0. As θc_0 ≥ (θ−1)c_0, (3.1) follows with 3.3(iii).
*Case 2: T satisfies (G3).* By Lemma 3.1 (κ,θβ) is an admissible pair of T, and u_{T′} ≤ ½. So A(T,T′) = A(T′,T) ≤ ½κ+θβ = (½κ+β)+(θ−1)β ≤ ½+(θ−1)(½−c_0) = ½θ−(θ−1)c_0.
*Case 3: T′ satisfies (G1) or (G3).* Interchange T and T′ (3.3(ii)).
*Case 4: T and T′ satisfy (H)* with the formal pairs (κ,β) of T and (κ′,β′) of T′. The condition on d(T) = 1−2m(T) says κm(T) ≤ ½−β; in the same way κ′m(T′) ≤ ½−β′. By symmetry let m(T′) ≤ m(T). By Lemma 3.1 (κ,θβ) is an admissible pair of T, so
A(T,T′) = A(T′,T) ≤ κm(T′)+θβ ≤ κm(T)+θβ ≤ ½−β+θβ = ½+(θ−1)β ≤ ½θ−(θ−1)c_0.
Every pair T, T′ is in one of the four cases. ∎
*Remarks.* (1) The proof uses only c_0 > 0; c_0 ≤ ¼ is needed so that an interval T satisfies (G1): B = T, u_B ≤ c_0 ≤ ½−c_0 at the points of the second kind. (2) It is essential that the c_0 is the same for all T, and that (H) is assumed for *both* sets of the pair; one set with (H) alone gives nothing if m of the other one is larger. (3) *The two further conditions of the full text* are covered by the same computation: (reflection) S′ ⊃ T_0 and L as in Lemma E(b), with formal bounds β_i ≤ ½−c_0, u_{S′}+E_xL ≤ ½ on [a,b] and ≤ ½−c_0 where u_{S′} ≤ c_0: the proof in 2.3 with θβ_i, θL instead of β_i, L gives A(T,T′) ≤ max{max_{[a,b]}(u_{S′}+θE_xL), θmax_iβ_i} ≤ ½θ−(θ−1)c_0. (removal) a formal bound b ≤ ½−c_0 for T_b ⊂ T, and for T∖T_b u_B+E_xβ̃+b ≤ ½ on B, ≤ ½−c_0 where u_B ≤ c_0, b+β_j ≤ ½−c_0: the same with θ(b+E_xβ̃) in place of θE_xβ̃.
**3.5. The rules [BOUND, Theorem 1(a)–(d)] have the property (R).** (Files `blind_statements_BOUND.md`, md5 4888cf1923173ebaaac10cd95a30dbe4, and `BOUND_FINAL_D.md`, md5 ccfd41e94a2de12bdfe7d1784dcee6d8; the statement of Theorem 1 is the same in both.) Setting there: Σ = K_1∪…∪K_P, clusters with disjoint hulls, h_1 the length of the hull of K_1, σ_i that of K_i (i ≥ 2), M = max σ_i ≤ h_1; A(τ), X(τ), g(τ), V(τ) are defined by lengths and distances of the hulls only.
– *Applicability:* the only conditions are P ≥ 2, disjoint hulls and M ≤ h_1. No bound β occurs in them.
– *(a), (b):* the outputs are numbers which depend only on the geometry of Σ (and on the free parameter τ_* ∈ [0,M]). They are ≥ 0 and finite: for τ < M A(τ) is not empty, 0 < g(τ) ≤ X(τ) < ∞, V(τ) ≥ 1; and 0 < π(g+τ_*)/(4(g+M)) ≤ π/4, so log cot(…) ≥ 0. A constant f = c ≥ 0 is nondecreasing and satisfies c ≤ θc for θ ≥ 1.
– *(c):* the pair is (h_1−M,β(τ_*)). κ = h_1−M ≥ 0 depends only on the geometry, β(τ_*) is as in (b).
– *(d) gives (E):* by the definition of θ A*(K) ≤ ½θ|K| for every finite union K; |K+[−h,h]| → |K| for h → 0+, so A*_+(K_i) ≤ ½θ|K_i|, and (d) says that ½θ|K_i|V(0)(g(0)+M)/g(0) is a universal bound for K_i. The formal bound is the same number with θ = 1, so "true = θ·formal" holds exactly, as used in Lemma 3.1.
So **all** rules named in the theorem satisfy (R), Lemma 3.1 applies to every formal bound and to every formal pair, and the proof in 3.4 is complete. ∎ **Reduction theorem (Theorem R1): PROVED.**
*Suggestion for the text:* say explicitly that in every rule κ and the conditions are geometric and that the bound is nondecreasing and subhomogeneous in the bounds that are put in (property (R)), and quote Lemma 3.1; the phrase "the numbers that these rules give" alone does not contain this. A rule that is added later has to be checked for (R); it would fail for a rule with a hypothesis like β ≤ ½ or with an output that is superlinear in β.
*Black boxes of the theorem:* [BOUND, Theorem 1] (its part (d) quotes a lemma of another file of the project), [NOISE, Statement 1], the transplantation theorem in (S2), Nazarov's inequality.
**3.6. The quoted facts (S1), (Rem), (S2): short proofs, as a check of the quotation.** Two tools. (α) For an interval J of frequencies A_x(S,J) ≤ |J|u_S(x) uniformly on S (subharmonicity of log|F|; [R] = `n131_R_blind_reconstruction.md`, Lemmas 3.1, 3.2 with N = 1). (β) *Splitting:* let T = T_1∪T_2 (disjoint unions of components), b a universal bound for T_2 ⊂ T, F ∈ PW_{tT}, ∫_{ℝ∖S}|F|² = 1, f = F1_S. Off tT f^ = −(F1_{ℝ∖S})^, so ∫_{ℝ∖tT}|f^|² ≤ 1, and by the dual form of the universal bound |f^|² ≤ Ce^{2πt(b|S|+ε)} on tT_2. For every set J ⊃ T_1 that is disjoint from T_2 and G = (f^1_{tJ})^∨ we get ‖f−G‖² ≤ N² := 1+Cte^{2πt(b|S|+ε)}. So ∫_{ℝ∖S}|G|² ≤ N², and F−G = F1_{ℝ∖S}+(f−G) has the norm ≤ 1+N and a spectrum in a bounded set times t, so |F−G|² ≤ Ct(1+N)² everywhere.
*(S1):* J the hull, T_2 = T∖J: |G(x)|² ≤ Ce^{2πt(|J|u_S(x)+ε)}N² by (α), so A_x(S,T) ≤ |J|u_S(x)+b|S|. ∎ *(Rem) for pairs:* T_2 = T_b, J = T_1 = T∖T_b with the pair (κ,β): |G(x)|² ≤ Ce^{2πt(κu_S(x)+β|S|+ε)}N²; so (κ,b+β) is a pair of T. ∎ *(Rem) for bounds:* F ∈ PW_{tS}, ∫_{ℝ∖T}|F|² = 1: |F|² ≤ Ce^{2πt(b|S|+ε)} on T_b, so ∫_{ℝ∖(T∖T_b)}|F|² ≤ Ce^{2πt(b|S|+ε)}, and the bound β for T∖T_b gives b+β. ∎
*(S2):* F ∈ PW_{tT′}, ∫_{ℝ∖T}|F|² = 1. By Lemma 2.1 ∫_{ℝ∖B}|F|²e^{−2πt(β̃+2ε)1_{hull T}} ≤ C (β̃(y) is the largest β_j of the components on the same side of B that reach at least as far as y, 0 if there is none). The weight, put equal to 0 on B, does not decrease when one moves away from x ∈ B; so by the transplantation theorem quoted in [NOISE] it is enough to prove the estimate for one interval of frequencies of the length t instead of tT′. There log|F| is subharmonic, and (α) with a weight gives A_x ≤ u_B(x)+E_xβ̃(X_τ)+2ε. ∎
So the quoted facts are correct as they are used here ((S2) with the transplantation theorem as a black box).

**3.7. Reading of the references.** "[NOISE, Theorem 1]" is taken as Statement 1 of the file `n131_NOISE.md`; (R) holds for its Statement 2 as well. "Formal bounds β_j outside of B" is read as: every component of T outside of B has a formal bound ≤ ½−c_0.

End: 2:45 PM PT, 30 December 2026.
