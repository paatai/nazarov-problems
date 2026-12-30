Curated by Paata Ivanisvili

# N233 (Nazarov's problem 5): polynomials with random sparse spectrum. A positive answer for all p < 1 (route A)

Constructor A. Started Tuesday 29 December 2026, 3:52 PM PT. (Working log at the end of the file.)

**Status line: PROVED (constructor's text, not yet audited).** The answer to the question is YES for every p < 1: there is a positive function F, independent of n, such that with probability tending to 1 (so also with probability ≥ 0.99) ∫_E|P|² ≥ F(μ(E))∫_𝕋|P|² for all polynomials P with spectrum in A_n and all measurable sets E of positive measure, where E may depend on A_n and P (Theorem 1). The proof is complete in this file except for one cited theorem, Nazarov's form of Turán's lemma; Bourgain's theorem on random Λ(q) sets is used only below the critical exponent and is proved in Appendix A. F is not explicit.

## 1. Claims

**Notation.** 𝕋 = ℝ/ℤ, μ = Lebesgue measure on 𝕋, μ(𝕋) = 1, e_r(x) = e^{2πirx}, f̂(r) = ∫f e_{−r}dμ. [n] = {1,…,n}. For A ⊂ ℤ, L²_A = {f ∈ L²(𝕋) : f̂ = 0 outside A}. 0 < p < 1; A_n is a uniformly random subset of [n] with ⌊n^p⌋ elements.

**Theorem 1 (answer to the question).** *For every p ∈ (0,1) there are a function F = F_p : (0,1] → (0,∞) and numbers η_n → 0 such that for every n ∈ ℕ, with probability at least 1−η_n,*
∫_E|P|²dμ ≥ F(μ(E))∫_𝕋|P|²dμ *for all measurable E ⊂ 𝕋 with μ(E) > 0 and all trigonometric polynomials P with spectrum in A_n.*
*Consequently, for every η ∈ (0,1) (for instance η = 0.01) there is F = F_{p,η} : (0,1] → (0,∞) such that for every n ∈ ℕ this holds with probability at least 1−η.*

**Theorem 2 (compactness).** *Let p ∈ (0,1), q = min{3, 1+1/p}, C ≥ 1, δ ∈ (0,1]. There are ε > 0 and M ∈ ℕ such that, as n → ∞, the probability of the following event tends to 0: A = A_n satisfies ‖g‖_q ≤ C‖g‖_2 for all g ∈ L²_A, and there is a real measurable φ with |φ| ≤ 1, |φ̂(r)| ≤ ε for all r ∈ ℤ, such that the Hermitian matrix (φ̂(b−a))_{b,a∈A} has at least M eigenvalues ≥ δ (with multiplicities).*

**Theorem 3 (dimension bound).** *Let p ∈ (0,1), q as in Theorem 2, C ≥ 1, m ∈ (0,1]. There are c > 0 and D < ∞ such that, as n → ∞, the probability of the following event tends to 0: A = A_n satisfies ‖g‖_q ≤ C‖g‖_2 for all g ∈ L²_A, and there is a measurable Z ⊂ 𝕋 with μ(Z) ≥ m such that no subspace L ⊂ L²_A of codimension ≤ D satisfies ∫_Z|g|²dμ ≥ c‖g‖_2² for all g ∈ L.*

Not claimed: explicit F (it is obtained by compactness), and anything for p = 1 (where the statement is false).

## 2. Claim ledger

| claim | tag | where |
|---|---|---|
| Theorem 1 (answer YES) | [proved] | Section 8 |
| Theorem 2 (compactness of the uniform part) | [proved] | Section 6 |
| Theorem 3 (dimension bound) | [proved] | Section 7 |
| Lemma 1 (Λ(q), q = min{3,1+1/p} < 2/p, probability ≥ 1−2/n) | [proved], known | Appendix A |
| Lemma 2 (rows), Lemma 3 (components), Lemma 4 (prediction) | [proved] | Section 3 |
| Lemmas 5–13 | [proved] | Sections 4–6 |
| Lemmas 14–16, Proposition 17 (small shifts) | [proved], method known | Section 8 |
| Turán's lemma (Nazarov 1993, Theorem 1.4) | [cited] | Section 7 |
| "(Struct) is true" (remark in Section 9) | [remark, only sketched, not used] | Section 9 |

*Idea of the proof of Theorem 2.* M eigenvectors with eigenvalue ≥ δ form one ℂ^M-valued polynomial f = Σf_ae_a with ∫φ|f|² ≥ δ/2 and Σ_{a,b}|⟨f_a,f_b⟩|² ≤ 8/M. Insert the frequencies a in the order of decreasing |f_a| and follow the potential Ψ(|f|²) = max_φ(∫φ|f|²−½∫φ²ω) over all admissible φ. Its second-order increments are small in total. Its first-order increments are large only at frequencies b that are predicted by the frequencies inserted before; since a predicted element of A_n costs a factor n^{−(1−p)}, a set S ⊂ A_n predicts at most C_p#S elements of A_n. Far levels interact weakly for this reason, and for near levels S may be replaced by a random sample of density κ, so that only C_pκ#S elements are predicted. Hence Ψ is small, which contradicts ∫φ|f|² ≥ δ/2.

## 3. Four properties of the random set

Throughout p ∈ (0,1), q = min{3, 1+1/p} (so 2 < q < 2/p and q ≤ 3), θ = (1−p)/2, C_p = 10/(1−p), v_0 = ⌊1/(1−p)⌋, and A = A_n. For every finite Y ⊂ ℤ

(3.0) P(Y ⊂ A_n) ≤ n^{−(1−p)#Y}.

(It is 0 if Y ⊄ [n] or #Y > N := ⌊n^p⌋; otherwise it is ∏_{i<#Y}(N−i)/(n−i) ≤ (N/n)^{#Y}.) This is the only property of the distribution of A_n that is used.

**Lemma 1 (Bourgain's theorem below the critical exponent) [proved in Appendix A; known].** *There are C_0 = C_0(p) and n_0 = n_0(p) such that for n ≥ n_0, with probability at least 1−2/n,*
(3.1) ‖g‖_q ≤ C_0‖g‖_2 for all g ∈ L²_{A_n}.
(At every fixed confidence level this is contained in J. Bourgain, Acta Math. 162 (1989), Theorem 1, and M. Talagrand, Acta Math. 175 (1995), Theorem 1.1 and (2.7), because q < 2/p. With polynomial failure probability it is Corollary 1.2 of the unrefereed preprint W. Burstein, A. Iosevich, B. Krause, arXiv:2609.12566; Appendix A follows their argument, which is short in the range q < 2/p.)
*Vector form.* If ‖g‖_q ≤ C‖g‖_2 on L²_A and f = Σ_{a∈A}f_ae_a with f_a ∈ ℂ^M, then, |·| being the Hermitian norm of ℂ^M, ‖ |f| ‖_q² = ‖Σ_i|f^{(i)}|²‖_{q/2} ≤ Σ_i‖f^{(i)}‖_q² ≤ C²Σ_a|f_a|².

**Lemma 2 (rows) [proved].** *For δ_1 ∈ (0,1] there are m_0 = m_0(δ_1,p) ∈ ℕ, ε_0 = ε_0(δ_1,p) > 0 and C′ such that with probability at least 1−C′n^{−2}: for all numbers p_r ≥ 0 (r ∈ ℤ) with Σp_r ≤ 1 and max p_r ≤ ε_0², fewer than m_0 elements a ∈ [n] satisfy Σ_{r: a+r∈A_n}p_r ≥ δ_1.*

*Proof.* Let m_0 = ⌈8/((1−p)δ_1)⌉, N = ⌈4(m_0+2)(m_0²+1)/δ_1⌉, ε_0 = δ_1/N. Suppose that distinct a_1,…,a_{m_0} ∈ [n] have Σ_{r: a_i+r∈A}p_r ≥ δ_1. Only |r| < n matter; so let p_r = 0 for |r| ≥ n. Put P = Σp_r ∈ [δ_1,1], and let r_1,…,r_N be independent with P(r_k = r) = p_r/P. Let X be the number of pairs (i,k) with a_i+r_k ∈ A. Then 𝔼X ≥ δ_1m_0N, and the probability that r_1,…,r_N are not distinct is at most (N²/2)ε_0²/δ_1 = δ_1/2. As X ≤ m_0N, there are distinct r_1,…,r_N with X ≥ (δ_1/2)m_0N. Let I_k = {i : a_i+r_k ∈ A} and 𝒦 = {k : #I_k ≥ δ_1m_0/4}. Then (δ_1/2)m_0N ≤ m_0#𝒦+(δ_1/4)m_0N, so #𝒦 ≥ δ_1N/4 ≥ (m_0+2)(m_0²+1). Let B_k = {a_i+r_k : i ∈ I_k} ⊂ A, k ∈ 𝒦. If B_k∩B_{k′} ≠ ∅, then r_{k′} = r_k+a_i−a_j for some i, j; for given k this happens for at most m_0² indices k′. So (greedy choice) there are m_0+2 pairwise disjoint sets B_k, each with #I_k ≥ δ_1m_0/4 ≥ 2/(1−p) elements. The number of choices of (a_i), of m_0+2 numbers r_k and of the sets I_k ⊂ {1,…,m_0} is at most n^{m_0}(2n)^{m_0+2}2^{m_0(m_0+2)}, and by (3.0) the union of the B_k is contained in A with probability at most n^{−2(m_0+2)}. The product is C′n^{−2}. ∎

**Lemma 3 (components) [proved].** *For N_1 ∈ ℕ there are C_♭ and C″, depending on N_1 and p, such that with probability at least 1−C″/n: for every symmetric set Q ⊂ ℤ∖{0} with at most N_1 elements, at most C_♭ elements of A_n lie in connected components with more than v_0 elements of the graph on A_n in which a, a′ are joined iff a−a′ ∈ Q.*

*Proof.* Let v = v_0+1, θ_1 = (1−p)v−1 > 0, K_1 = ⌈(N_1+1)/θ_1⌉, C_♭ = K_1v²N_1^{v−1}. Suppose that for some Q more than C_♭ elements lie in such components. Let V_1,…,V_J be a maximal family of pairwise disjoint connected subsets of A with exactly v elements. Each a in a component with at least v elements lies in a connected set U_a ⊂ A with v elements; U_a meets ∪V_i, so a has graph distance at most v−1 from ∪V_i. All degrees are at most N_1, so C_♭ < Jv·vN_1^{v−1} and J ≥ K_1. Choose β_i ∈ V_i; then V_i−β_i is a v-element subset of the set of sums of at most v−1 elements of Q, which has at most (N_1+1)^{v−1} elements. So for (Q∩[−n,n], V_1,…,V_{K_1}) there are at most (2n+1)^{N_1}(n(N_1+1)^{v²})^{K_1} possibilities, and by (3.0) each one has V_1∪…∪V_{K_1} ⊂ A with probability at most n^{−(1−p)vK_1}. The product is at most C″n^{N_1+K_1−(1+θ_1)K_1} ≤ C″n^{−1}. ∎

**Codes.** For every n let ℒ_n and Π_n be finite sets with at most n elements. A *code* is a triple c = (S,λ,π) with ∅ ≠ S ⊂ [n], λ: S → ℒ_n, π ∈ Π_n.

**Lemma 4 (few elements of A_n are predicted by S) [proved].** *Let M ∈ ℕ and B ≥ 1, and let a function Z_c ∈ L²(𝕋;ℂ^M) with ‖Z_c‖_2 ≤ B be given for every code c (for every n). There is n_0 = n_0(p,B) such that for n ≥ n_0, with probability at least 1−2/n: for all codes c = (S,λ,π) with S ⊂ A_n and all t ∈ [n^{−3},B]*

(3.2) #{b ∈ A_n∖S : |Ẑ_c(b)| ≥ t} ≤ C_p#S + 12n^{−θ}‖Z_c‖_2²t^{−2}.

*Proof.* Fix a code c, s = #S, z = ‖Z_c‖_2, and ν ∈ ℤ with n^{−3}/2 ≤ 2^{−ν} ≤ B. Let Q = {b ∈ [n]∖S : |Ẑ_c(b)| ≥ 2^{−ν}}. By Bessel's inequality #Q ≤ z²4^ν. Let w be the least integer ≥ C_ps+3n^{−θ}z²4^ν. By (3.0), and because (#Q choose w) ≤ (e#Q/w)^w ≤ (en^θ/3)^w ≤ n^{θw},
P(S ⊂ A_n, #(A_n∩Q) ≥ w) ≤ Σ_{W⊂Q,#W=w}P(S∪W ⊂ A_n) ≤ n^{θw}n^{−2θ(s+w)} ≤ n^{−θw} ≤ n^{−θC_ps} = n^{−5s}.
The number of pairs (c,ν) with #S = s is at most n^s·n^s·n·n for n ≥ n_0(p,B). So the probability that S ⊂ A_n and #(A_n∩Q) ≥ w for some c, ν is at most Σ_{s≥1}n^{2s+2−5s} ≤ Σ_{s≥1}n^{−s} ≤ 2/n. If this does not happen, then #(A_n∩Q) ≤ w−1 < C_ps+3n^{−θ}z²4^ν for all c with S ⊂ A_n and all ν. For t ∈ [n^{−3},B] choose ν with t/2 < 2^{−ν} ≤ t; then 4^ν < 4t^{−2}, and (3.2) follows. ∎

(The point: a new element b of A_n which is "predicted" by S, i.e. belongs to a set of size ≪ n^{1−p}·#S that is determined by S, costs a factor n^{−(1−p)}; the choice of S costs n per element.)

## 4. Vector-valued polynomials

Let M ∈ ℕ, and let 𝒩_M be a fixed finite set of vectors v ∈ ℂ^M with ½ < |v|² ≤ 1 such that every vector u ∈ ℂ^M with ½ < |u|² ≤ 1 has distance at most 1/(4M) from 𝒩_M.

**Definition.** 𝓕_M(A) is the set of all f = Σ_{a∈A}f_ae_a, where every f_a ∈ ℂ^M is 0 or has the form f_a = 2^{−l/2}v with v ∈ 𝒩_M and an integer l = l(a), 0 ≤ l ≤ 4log_2n+1, such that
(4.1) Σ_a|f_a|² ≤ 2;  (4.2) Σ_a|⟨f_a,u⟩|² ≤ (4/M)|u|² for all u ∈ ℂ^M.
(⟨u,v⟩ is linear in u.) Put ϱ(a,b) = ⟨f_a,f_b⟩. By (4.2) with u = f_b:
(4.3) |f_b|² ≤ 4/M and Σ_{a∈A}|ϱ(a,b)|² ≤ (4/M)|f_b|².

**Lemma 5 [proved].** *Let A ⊂ [n], φ real, |φ| ≤ 1, δ ∈ (0,1], M ≥ 8/δ, n ≥ 2M. If (φ̂(b−a))_{b,a∈A} has at least M eigenvalues ≥ δ, then ∫φ|f|²dμ ≥ δ/2 for some f ∈ 𝓕_M(A).*

*Proof.* Let u_1,…,u_M ∈ L²_A be orthonormal with coefficient vectors that are eigenvectors for eigenvalues ≥ δ; ∫φ|u_i|² = Σ_{a,b}û_i(a)conj(û_i(b))φ̂(b−a) ≥ δ. Let g_a = M^{−1/2}(û_1(a),…,û_M(a)), g = Σg_ae_a. Then |g|² = M^{−1}Σ_i|u_i|², ∫φ|g|² ≥ δ, Σ_a|g_a|² = 1 and Σ_a|⟨g_a,u⟩|² = M^{−1}|u|². If |g_a|² ≤ n^{−4}, let f_a = 0. Otherwise 2^{−l−1} < |g_a|² ≤ 2^{−l} with 0 ≤ l ≤ 4log_2n, and we choose v ∈ 𝒩_M with |2^{l/2}g_a−v| ≤ 1/(4M) and put f_a = 2^{−l/2}v; then |f_a−g_a| ≤ 2^{−l/2}/(4M) ≤ |g_a|/(2M). So Σ|f_a−g_a|² ≤ 1/(4M²)+n^{−3} ≤ 1/M². Hence (4.1) holds, and the ℓ²-norm of (⟨f_a,u⟩)_a is at most (M^{−1/2}+M^{−1})|u| ≤ 2M^{−1/2}|u|, which is (4.2). Finally |∫φ(|g|²−|f|²)| ≤ ‖g−f‖_2(‖g‖_2+‖f‖_2) ≤ 3/M ≤ δ/2 (for M ≥ 8/δ). ∎

**Levels.** Let f ∈ 𝓕_M(A). For S ⊂ A let f_S = Σ_{a∈S}f_ae_a and p(S) = Σ_{a∈S}|f_a|² = ‖f_S‖_2². For l ∈ ℤ let A_l = {a ∈ A : 2^{−l−1} < |f_a|² ≤ 2^{−l}}, A_{<l} = ∪_{j<l}A_j, A_{≤l} = A_{<l+1}, f_{<l} = f_{A_{<l}}, p_l = p(A_l). Then
(4.4) Σ_lp_l ≤ 2; #A_l ≤ 2^{l+1}p_l; A_l = ∅ unless 2^{−l} < 8/M (by (4.3)) and l ≤ 4log_2n+1; #A_{≤l} ≤ 2^{l+1}w_l with w_l := Σ_{j≤l}2^{j−l}p_j, and Σ_lw_l ≤ 4.

**Lemma 6 (maximal function; the argument of Christ and Kiselev) [proved].** *Let 2 < q and let ‖g‖_q ≤ C‖g‖_2 on L²_A. Then ∫sup_l|f_{<l}|²dμ ≤ C_* for all f ∈ 𝓕_M(A), with C_* = C_*(q,C).*

*Proof.* Let a_1,…,a_N be the a with f_a ≠ 0, ordered so that the elements of A_l come before those of A_{l+1}. Let m_i = |f_{a_i}|², t_i = m_1+…+m_i, J_i = [t_{i−1},t_i), t_0 = 0, t_N =: m ≤ 2. For a Borel set I ⊂ [0,m) let F_I = Σ_i(|I∩J_i|/m_i)f_{a_i}e_{a_i}. By (3.1) in vector form (with C in place of C_0), ‖|F_I|‖_q² ≤ C²Σ_i|I∩J_i|²/m_i ≤ C²|I|. F_I is additive in I, and every f_{<l} is F_{[0,t)} for some t ∈ {t_i}. For ν ≥ 0 let 𝒟_ν be the set of the 2^ν intervals [jm2^{−ν},(j+1)m2^{−ν}). Up to a null set, [0,t) is a disjoint union of dyadic intervals with at most one from each 𝒟_ν. So |F_{[0,t)}(x)| ≤ Σ_ν(Σ_{I∈𝒟_ν}|F_I(x)|^q)^{1/q} for all t and x, and ‖sup_t|F_{[0,t)}|‖_q ≤ Σ_ν(2^νC^q(2·2^{−ν})^{q/2})^{1/q} = 2^{1/2}CΣ_ν2^{−ν(1/2−1/q)} < ∞. Finally ‖·‖_2 ≤ ‖·‖_q. ∎

## 5. A potential

Fix ε ∈ (0,1]. Let 𝒞 = 𝒞_ε be the set of all real measurable φ on 𝕋 with |φ| ≤ 1 and |φ̂(r)| ≤ ε for all r ∈ ℤ. It is convex, contains 0 and is compact in the weak-* topology of L^∞. For real g ∈ L¹ and ω ∈ L¹ with ω ≥ 1 let
J(φ;g,ω) = ∫φg dμ − ½∫φ²ω dμ, Ψ(g,ω) = max_{φ∈𝒞}J(φ;g,ω) ≥ 0.
The maximum is attained at exactly one φ ∈ 𝒞, denoted φ[g,ω]: φ ↦ ∫φg is weak-* continuous; if φ_k → φ weak-*, then φ_kω^{1/2} → φω^{1/2} weakly in L², so ∫φ²ω is weak-* lower semicontinuous on 𝒞; and J is strictly concave.

**Lemma 7 [proved].** *Let g, g′ ∈ L¹ be real, ω, ω′ ∈ L¹, ω, ω′ ≥ 1.*
*(a) (Step.) If ω′ ≥ ω, then with φ = φ[g,ω] and h ∈ L¹ real*
(5.1) Ψ(g+h,ω′) ≤ Ψ(g,ω) + ∫φh dμ + ∫s_ω(h)dμ, s_ω(h) := sup_{|Δ|≤2}(Δh−½Δ²ω) ≥ 0.
*(b) (Stability.) Let Δ = φ[g′,ω′]−φ[g,ω]. Then*
(5.2) ∫Δ²ω dμ ≤ ∫|Δ|(|g′−g|+|ω′−ω|)dμ.

*Proof.* First-order condition: if φ = φ[g,ω] and φ_1 ∈ 𝒞, then J(φ+t(φ_1−φ);g,ω) ≤ J(φ;g,ω) for t ∈ [0,1], and the derivative at t = 0+ gives
(5.3) ∫(φ_1−φ)(g−φω)dμ ≤ 0; hence J(φ_1;g,ω) = J(φ;g,ω)+∫(φ_1−φ)(g−φω)−½∫(φ_1−φ)²ω ≤ Ψ(g,ω)−½∫(φ_1−φ)²ω.
(a) Let φ′ = φ[g+h,ω′], Δ = φ′−φ. As ω′ ≥ ω, Ψ(g+h,ω′) ≤ J(φ′;g+h,ω) = J(φ′;g,ω)+∫φ′h ≤ Ψ(g,ω)−½∫Δ²ω+∫φh+∫Δh, and |Δ| ≤ 2.
(b) (5.3) for (g,ω) with φ_1 = φ′ = φ[g′,ω′], and for (g′,ω′) with φ_1 = φ, give ∫Δ(g−φω) ≤ 0 and −∫Δ(g′−φ′ω′) ≤ 0. Add, and use φ′ω′−φω = Δω+φ′(ω′−ω): ∫Δ²ω ≤ ∫Δ(g′−g)−∫Δφ′(ω′−ω). ∎

## 6. Proof of Theorem 2

p, q, C, δ are fixed; γ = (q−2)/4 ∈ (0,¼], q* = q/(q−2) ≥ 3. C_1, C_2, … are constants that depend only on p, q, C. The parameters K ∈ ℕ, i_0 ∈ ℕ, κ ∈ (0,½], δ_1 ∈ (0,1], ε, M will be chosen in this order at the end; "o(1)" is a quantity that tends to 0 as n → ∞ when these parameters are fixed, uniformly in everything else. Let A ⊂ [n] satisfy ‖g‖_q ≤ C‖g‖_2 on L²_A and let f ∈ 𝓕_M(A).

### 6.1. Weights and coarse steps
For l ∈ ℤ let ω_l = 1+max_{j≤l}|f_{<j}|² (only finitely many different functions occur) and φ_l = φ[|f_{<l}|²,ω_l] ∈ 𝒞. Then ω_l ≥ 1+|f_{<l}|², ω_l ≤ ω_{l+1}, and for large l we have f_{<l} = f, ω_l = ω_∞ := 1+max_j|f_{<j}|², ∫ω_∞ ≤ 1+C_* by Lemma 6. Let
X_l = φ_{l+1}f_{≤l}−φ_lf_{<l}. As f_{<j} = 0 for small j, (6.1) φ_lf_{<l} = Σ_{j<l}X_j.

**Lemma 8 [proved].** *(a) ‖X_l‖_2² ≤ 100p_l. (b) Let l_1 = l−i_0, A_{<l} ⊂ S ⊂ A_{≤l}, φ_S = φ[|f_S|²,ω_l], p_l^♯ = Σ_{j=l_1}^lp_j. Then ‖φ_Sf_S−φ_{l_1}f_{<l_1}‖_2² ≤ 50(i_0+1)p_l^♯.*

*Proof.* (b) Let u = |f_{<l_1}|, v_S = |f_{S∖A_{<l_1}}|, v_j = |f_{A_{<j}∖A_{<l_1}}| for l_1 < j ≤ l, v² = v_S²+Σ_jv_j², Δ = φ_S−φ_{l_1}. Then ||f_S|²−|f_{<l_1}|²| ≤ 2uv+v². As ω_l = max(ω_{l_1}, 1+max_{l_1<j≤l}|f_{<j}|²) and ω_{l_1} ≥ 1+u², also 0 ≤ ω_l−ω_{l_1} ≤ 2uv+v². By (5.2) and |Δ| ≤ 2, u² ≤ ω_{l_1},
∫Δ²ω_{l_1} ≤ ∫|Δ|(4uv+2v²) ≤ ∫(½Δ²u²+8v²)+4∫v² ≤ ½∫Δ²ω_{l_1}+12∫v², so ∫Δ²u² ≤ ∫Δ²ω_{l_1} ≤ 24∫v².
Since φ_Sf_S−φ_{l_1}f_{<l_1} = φ_Sf_{S∖A_{<l_1}}+Δf_{<l_1}, its norm squared is at most 2∫v_S²+48∫v², and ∫v² = p(S∖A_{<l_1})+Σ_jp(A_{<j}∖A_{<l_1}) ≤ (i_0+1)p_l^♯.
(a) This is the same computation with l+1, l, A_{<l+1} in place of l, l_1, S: then v_S = v_{l+1} = |f_{A_l}|, ∫v² = 2p_l, and the bound is 2p_l+96p_l. ∎

### 6.2. The basic inequality
Give every b ∈ A_l (for every l) a random label in {1,…,K}, all labels independent and uniformly distributed; 𝐄 is the expectation with respect to the labels. Let D_{l,k} be the set of the b ∈ A_l with label k, S_{l,k} = A_{<l}∪D_{l,1}∪…∪D_{l,k−1}, R_{l,k} = A_l∖S_{l,k}, r = r_k = K−k+1,
φ_{l,k} = φ[|f_{S_{l,k}}|²,ω_l], h_{l,k} = |f_{S_{l,k}∪D_{l,k}}|²−|f_{S_{l,k}}|².
By (5.1), Ψ(|f_{S_{l,k}∪D_{l,k}}|²,ω_l) ≤ Ψ(|f_{S_{l,k}}|²,ω_l)+∫φ_{l,k}h_{l,k}+∫s_{ω_l}(h_{l,k}), and Ψ(|f_{≤l}|²,ω_{l+1}) ≤ Ψ(|f_{≤l}|²,ω_l) because ω_{l+1} ≥ ω_l. We add these inequalities over k = 1,…,K and all l, start from Ψ(0,1) = 0, and take the expectation (the left side does not depend on the labels):
(6.2) Ψ(|f|²,ω_∞) ≤ 𝐄Σ_{l,k}∫φ_{l,k}h_{l,k} + 𝐄Σ_{l,k}∫s_{ω_l}(h_{l,k}).

### 6.3. Second-order terms
**Lemma 9 [proved].** 𝐄Σ_{l,k}∫s_{ω_l}(h_{l,k})dμ ≤ C_1(K^{−γ}+M^{−1}).

*Proof.* Fix l, k; write S, R, D, h, r for S_{l,k}, …, and S° = S∖A_{<l}. Let 𝐄_k be the conditional expectation given D_{l,1},…,D_{l,k−1}. Given these sets, each b ∈ R belongs to D with probability 1/r, independently. Let ξ_b = 1[b∈D], ζ_b = ξ_b−1/r; so 𝐄_kζ_b = 0, 𝐄_kζ_b² ≤ 1/r. Moreover 𝐄p(R) = (r/K)p_l. From h = 2Re⟨f_S,f_D⟩+|f_D|², |f_D|² = Σ_bξ_b|f_b|²+Σ_{b≠b′}ξ_bξ_{b′}ϱ(b,b′)e_{b−b′} and ξ_bξ_{b′} = ζ_bζ_{b′}+(ζ_b+ζ_{b′})/r+1/r² we get h = h_1+…+h_6 with
h_1 = (2/r)Re⟨f_{<l},f_R⟩, h_2 = (2/r)Re⟨f_{S°},f_R⟩, h_3 = 2ReΣ_{b∈R}ζ_b⟨f_S,f_be_b⟩, h_4 = p(D),
h_5 = Σ_{b≠b′}ζ_bζ_{b′}ϱ(b,b′)e_{b−b′}+(2/r)ReΣ_bζ_b⟨f_be_b,f_{R∖{b}}⟩, h_6 = r^{−2}(|f_R|²−p(R)).
Since s_ω(Σ_{i≤6}h_i) = sup_{|Δ|≤2}Σ_i(Δh_i−Δ²ω/12) ≤ Σ_imin(3h_i²/ω, 2|h_i|), it is enough to bound the following six quantities.

(h_1) As |f_{<l}|² ≤ ω_l, ∫3h_1²/ω_l ≤ 12r^{−2}∫|f_R|² = 12r^{−2}p(R); expectation ≤ 12p_l/(rK).
(h_3) Different exponentials are orthogonal, so by (4.3) 𝐄_k∫h_3² ≤ (4/r)Σ_{b∈R}∫|⟨f_S,f_b⟩|² = (4/r)Σ_{b∈R}Σ_{a∈S}|ϱ(a,b)|² ≤ (16/(rM))p(R).
(h_5) 𝐄_k∫h_5² ≤ 4r^{−2}Σ_{b≠b′∈R}|ϱ(b,b′)|²+8r^{−3}Σ_{b,b′∈R}|ϱ(b,b′)|² ≤ (12/r)(4/M)p(R). So 𝐄∫3(h_3²+h_5²) ≤ 192p_l/(KM).
(h_4) 3𝐄p(D)² ≤ 3p_l²/K²+3K^{−1}Σ_{b∈A_l}|f_b|⁴ ≤ 6p_l/K²+12p_l/(KM).
(h_2), (h_6): as 1 < q/2 < 2, min(3h², 2|h|) ≤ 3|h|^{q/2}. By (3.1) ∫|h_2|^{q/2} ≤ (2/r)^{q/2}‖|f_{S°}|‖_q^{q/2}‖|f_R|‖_q^{q/2} ≤ (2/r)^{q/2}C^qp_l^{q/4}p(R)^{q/4}, and 𝐄p(R)^{q/4} ≤ (rp_l/K)^{q/4} because q < 4. So 𝐄∫3|h_2|^{q/2} ≤ C_2p_l^{q/2}K^{−q/4}r^{−q/4}. In the same way ∫|h_6|^{q/2} ≤ r^{−q}2^{q/2}(C^q+1)p(R)^{q/2} ≤ C_2r^{−q}p_l^{q/2−1}p(R), with expectation ≤ C_2p_l^{q/2}r^{1−q}/K.

Now sum over r = 1,…,K: Σ1/r ≤ 1+log K, Σr^{−q/4} ≤ 4K^{1−q/4} (q ≤ 3), Σr^{1−q} ≤ 1+1/(q−2). As p_l ≤ 2, the total for the level l is at most C_3p_l((1+log K)/K+1/M+K^{1−q/2}) ≤ C_4p_l(K^{−γ}+1/M). Sum over l with Σp_l ≤ 2. ∎

(One element at a time would give second-order terms bounded by Σ_{a,b}|ϱ(a,b)|² ≤ 8/M without the Λ(q) property; the blocks are needed because the order inside a level must not be used in the union bound below.)

### 6.4. First-order terms
𝐄_kh_{l,k} = (2/r)Re⟨f_S,f_R⟩+p(R)(r^{−1}−r^{−2})+r^{−2}|f_R|², and φ_{l,k} is determined by D_{l,1},…,D_{l,k−1}. Since |φ̂_{l,k}(0)| ≤ ε, |φ_{l,k}| ≤ 1 and ∫φ⟨f_S,f_R⟩ = Σ_{b∈R}⟨(φf_S)^(b),f_b⟩,
𝐄_k∫φ_{l,k}h_{l,k} ≤ (2/r)Σ_{b∈R}|f_b||(φ_{l,k}f_S)^(b)|+(ε/r+r^{−2})p(R).
With 𝐄p(R) = rp_l/K the last term contributes at most Σ_lp_l(ε+(1+log K)/K) ≤ 2ε+2(1+log K)/K to (6.2). By (6.1), with l_1 = l−i_0,
φ_{l,k}f_{S_{l,k}} = Σ_{j<l−i_0}X_j+Y_{l,k}, Y_{l,k} := φ_{l,k}f_{S_{l,k}}−φ_{l_1}f_{<l_1}.
Let Λ_K = 2(1+log K) ≥ Σ_k2/r_k. Exchanging the sums over l and j we get
(6.3) 𝐄Σ_{l,k}∫φ_{l,k}h_{l,k} ≤ 2ε+2(1+log K)/K+Λ_K(Σ_jFar_j+Σ_lNear_l),
Far_j = Σ_{b∈A_{>j+i_0}}|f_b||X̂_j(b)|, Near_l = max Σ_{b∈R_{l,k}}|f_b||Ŷ_{l,k}(b)|,
where A_{>i} = ∪_{l>i}A_l and the maximum is over k and all values of the labels.

### 6.5. The event, and the far levels
Let 𝒱_n be the set of all vectors 2^{−l/2}v, v ∈ 𝒩_M, 0 ≤ l ≤ 4log_2n+1. For large n, 4#𝒱_n ≤ n and 4log_2n+2 ≤ n. We use codes of two kinds; the functions Z_c depend only on the parameters K, i_0, κ, ε, M and on the code.
(For the finitely many n with 4#𝒱_n > n or 4log_2n+2 > n we make no claim.)
*First kind:* Π_n = {0,…,⌊4log_2n+1⌋}, ℒ_n = 𝒱_n. If j ∈ Π_n, f ∈ 𝓕_M(A) for some A ⊂ [n] and A_{≤j} ≠ ∅, then c = (A_{≤j},(f_a),j) is a code and Z_c := X_j. This is well defined: f_{<i} (i ≤ j+1), ω_j, ω_{j+1}, φ_j, φ_{j+1} are determined by (f_a)_{a∈A_{≤j}}. For all other codes Z_c = 0. By Lemma 8, ‖Z_c‖_2 ≤ (200)^{1/2} ≤ 15.
*Second kind:* defined in 6.6, with ‖Z_c‖_2 ≤ 3/κ.
Let Ω_n be the event that (3.2) holds for both kinds of codes and that Lemma 2 holds with the parameter δ_1. For fixed parameters P(Ω_n) → 1. **From now on we assume that A = A_n and Ω_n occurs**, that A satisfies ‖g‖_q ≤ C‖g‖_2 on L²_A, and that ε ≤ ε_0(δ_1,p).

**Lemma 10 (far levels) [proved].** Σ_jFar_j ≤ C_52^{−i_0/2}+o(1).

*Proof.* Let x_j = ‖X_j‖_2 ≤ 10p_j^{1/2}; only j with A_j ≠ ∅ matter, and for these 2^{−j/2} ≥ n^{−2}/2^{1/2} by (4.4). Let t_j = n^{−θ/4}2^{−j/2} ≥ n^{−3} and W_j = {b ∈ A_{>j+i_0} : |X̂_j(b)| ≥ t_j}. The set W_j is disjoint from A_{≤j}, so by (3.2) and (4.4)
#W_j ≤ C_p#A_{≤j}+12n^{−θ}x_j²t_j^{−2} ≤ 2^{j+1}(C_pw_j+6n^{−θ/2}x_j²).
For b ∈ A_{>j+i_0} we have |f_b| ≤ 2^{−(j+i_0+1)/2}. By Cauchy–Schwarz and Bessel
Σ_{b∈W_j}|f_b||X̂_j(b)| ≤ 2^{−(j+i_0+1)/2}(#W_j)^{1/2}x_j ≤ 2^{−i_0/2}(C_p^{1/2}w_j^{1/2}x_j+3n^{−θ/4}x_j²).
Since Σw_j ≤ 4 and Σx_j² ≤ 200, the sum over j is at most C_52^{−i_0/2}+o(1).
The other b: for an integer ν ≥ 0 with 2^{−ν−1}t_j ≥ n^{−3} the elements b ∈ A_{>j} with 2^{−ν−1}t_j ≤ |X̂_j(b)| < 2^{−ν}t_j contribute to Σ|X̂_j(b)|² at most
4^{−ν}t_j²(C_p#A_{≤j}+12n^{−θ}x_j²4^{ν+1}t_j^{−2}) ≤ 4^{−ν}·2C_pn^{−θ/2}w_j+48n^{−θ}x_j²;
there are at most 3log_2n+1 such ν, and the b with |X̂_j(b)| < 2n^{−3} contribute at most n·4n^{−6}. So Σ_{b∈A_{>j+i_0}∖W_j}|X̂_j(b)|² ≤ C_6n^{−θ/2} for large n, and by Cauchy–Schwarz and (4.1) Σ_{b∈A_{>j+i_0}∖W_j}|f_b||X̂_j(b)| ≤ (2C_6)^{1/2}n^{−θ/4}. There are at most 4log_2n+2 values of j with A_j ≠ ∅; so the total is o(1). ∎

### 6.6. The near levels
Fix l with A_l ≠ ∅, values of the labels, and k. Write S = S_{l,k}, R = R_{l,k}, φ = φ_{l,k}, Y = Y_{l,k}, l_1 = l−i_0, N = S∖A_{<l_1}. By Lemma 8(b), ‖Y‖_2² ≤ 50(i_0+1)p_l^♯.

**Sampling.** Let ξ′_a, ξ″_a (a ∈ N) be independent random variables with values in {0,1} and mean κ; S′ = {a : ξ′_a = 1}, S″ = {a : ξ″_a = 1}; 𝐄′ denotes the expectation. For T ⊂ N let
g_T = |f_{<l_1}+κ^{−1}f_{S′∩T}|²−(κ^{−2}−κ^{−1})p(S′∩T).

**Lemma 11 [proved].** 𝐄′∫(g_T−|f_{<l_1}+f_T|²)²dμ ≤ 84κ^{−2}M^{−1}p(T).

*Proof.* Let ζ_a = ξ′_a/κ−1; then 𝐄′ζ_a = 0, 𝐄′ζ_a² ≤ 1/κ. Let G = f_{<l_1}+f_T. Then f_{<l_1}+κ^{−1}f_{S′∩T} = G+Σ_{a∈T}ζ_af_ae_a. In the expansion of its square the term |f_a|² has the factor (1+ζ_a)² = ξ′_a/κ², so subtracting (κ^{−2}−κ^{−1})ξ′_a|f_a|² leaves the factor 1+ζ_a. Hence
g_T−|G|² = 2ReΣ_{a∈T}ζ_a⟨f_ae_a,G−f_ae_a⟩+Σ_{a≠a′}ζ_aζ_{a′}ϱ(a,a′)e_{a−a′}+Σ_aζ_a|f_a|².
By orthogonality of the exponentials and (4.3) the expectations of the integrals of the squares of the three terms are at most (4/κ)(4/M)p(T), 2κ^{−2}(4/M)p(T) and κ^{−1}(4/M)p(T). The sum multiplied by 3 is at most (48+24+12)κ^{−2}M^{−1}p(T). ∎

Let N_j = A_{<j}∖A_{<l_1} ⊂ N for l_1 < j ≤ l; then f_{<l_1}+f_{N_j} = f_{<j} and f_{<l_1}+f_N = f_S. Put
ω′ = 1+max(max_{j≤l_1}|f_{<j}|², max_{l_1<j≤l}g_{N_j}) ≥ 1, φ′ = φ[g_N,ω′] ∈ 𝒞, f″ = f_{<l_1}+κ^{−1}f_{S″}, Y″ = φ′f″−φ_{l_1}f_{<l_1}, Y′ = φ′f_S−φ_{l_1}f_{<l_1}.
*Codes of the second kind:* Π_n as before, ℒ_n = 𝒱_n×{0,1}². The code of (A,f,l,S′,S″) is (S_c,λ,l) with S_c = A_{<l_1}∪S′∪S″ (if S_c ≠ ∅), λ(a) = (f_a,1[a∈S′],1[a∈S″]); it determines Z_c := Y″. For all other codes Z_c = 0. As ‖f″‖_2 ≤ κ^{−1}(p(A_{<l_1})+p(S″))^{1/2}, we have ‖Y″‖_2 ≤ 2^{1/2}(κ^{−1}+1) ≤ 3/κ.

**Lemma 12 [proved].** *Let τ = 84(i_0+1)²κ^{−2}M^{−1} ≤ 1. There are S′, S″ ⊂ N such that*
(i) #S′+#S″ ≤ 8κ#N; (ii) ‖Y′−Y‖_2² ≤ C_7τ^{1/q*}p_l^♯; (iii) Σ_{b∈A}|(Y″−Y′)^(b)|² ≤ 4κ^{−1}(δ_1p_l^♯+m_02^{i_0−l}), *where m_0 = m_0(δ_1,p) is the number of Lemma 2.*

*Proof.* We show that the expectations of the left sides are at most ¼ of the right sides; by Markov's inequality each of the three inequalities then fails with probability at most ¼ (if the expectation is 0, with probability 0).
(i) 𝐄′(#S′+#S″) = 2κ#N.
(ii) Let Δ = φ′−φ and e = |g_N−|f_S|²|+|ω′−ω_l|. As ω_l = 1+max(max_{j≤l_1}|f_{<j}|², max_{l_1<j≤l}|f_{<j}|²), e is at most the sum of |g_T−|f_{<l_1}+f_T|²| over the i_0+1 sets T ∈ {N, N_{l_1+1},…,N_l}. By Cauchy–Schwarz, Lemma 11 and p(T) ≤ p_l^♯, 𝐄′∫e² ≤ τp_l^♯. By (5.2) with (g,ω) = (|f_S|²,ω_l) and ω_l ≥ 1, ∫Δ²ω_l ≤ ∫|Δ|e ≤ (∫Δ²ω_l)^{1/2}(∫e²)^{1/2}; so ∫Δ²ω_l ≤ ∫e². Since |f_S|² ≤ 2|f_{<l}|²+2|f_{S∖A_{<l}}|², |f_{<l}|² ≤ ω_l, |Δ| ≤ 2, Hölder's inequality with the exponents q* and q/2 gives
‖Y′−Y‖_2² = ∫Δ²|f_S|² ≤ 2∫Δ²ω_l+2(∫|Δ|^{2q*})^{1/q*}‖|f_{S∖A_{<l}}|‖_q² ≤ 2∫e²+8(∫e²)^{1/q*}C²p_l^♯.
The expectation is at most 2τp_l^♯+8C²(τp_l^♯)^{1/q*}p_l^♯ ≤ ¼C_7τ^{1/q*}p_l^♯ (concavity of t^{1/q*}, τ ≤ 1, p_l^♯ ≤ 2).
(iii) (Y″−Y′)^(b) = Σ_{a∈N}(ξ″_a/κ−1)f_aφ̂′(b−a). φ′ depends only on S′, which is independent of S″. So the conditional expectation of Σ_{b∈A}|(Y″−Y′)^(b)|² given S′ is at most κ^{−1}Σ_{a∈N}|f_a|²Σ_{b∈A}|φ̂′(b−a)|². Here Σ_{b∈A}|φ̂′(b−a)|² ≤ ‖φ′‖_2² ≤ 1 for every a, and by Lemma 2 with p_r = |φ̂′(r)|² ≤ ε² ≤ ε_0² it is less than δ_1 except for fewer than m_0 elements a ∈ [n]. For a ∈ N we have |f_a|² ≤ 2^{−l_1} = 2^{i_0−l}. This gives the bound κ^{−1}(δ_1p_l^♯+m_02^{i_0−l}). ∎

**Lemma 13 (near levels) [proved].** *Let τ ≤ 1. Then*
Σ_lNear_l ≤ C_8(i_0+1)^{3/2}(2^{−i_0/2}+κ^{1/2})+C_8(i_0+1)(τ^{1/(2q*)}+(δ_1/κ)^{1/2})+(128m_02^{i_0}/(κM))^{1/2}+o(1).

*Proof.* Take S′, S″ from Lemma 12. By (4.4) and N ⊂ A_{≤l}∖A_{<l_1}: #A_{<l_1} ≤ 2^{l_1}w_{l_1−1}, #N ≤ 2^{l+1}p_l^♯. So #S_c ≤ 2^l(2^{−i_0}w_{l_1−1}+16κp_l^♯). Let t = n^{−θ/4}2^{−l/2} ≥ n^{−3} and W = {b ∈ R : |Ŷ″(b)| ≥ t}. R is disjoint from S_c (S_c ⊂ S). By (3.2) (if S_c = ∅, then Y″ = 0 and W = ∅)
#W ≤ C_p#S_c+12n^{−θ}(9/κ²)t^{−2} ≤ 2^l(C_p2^{−i_0}w_{l_1−1}+16C_pκp_l^♯+108κ^{−2}n^{−θ/2}).
For b ∈ R ⊂ A_l we have |f_b| ≤ 2^{−l/2}. Split Σ_{b∈R}|f_b||Ŷ(b)| into three sums.
– Σ_{b∈W}|f_b||Ŷ(b)| ≤ 2^{−l/2}(#W)^{1/2}‖Y‖_2 ≤ (C_p2^{−i_0}w_{l_1−1}+16C_pκp_l^♯+108κ^{−2}n^{−θ/2})^{1/2}(50(i_0+1)p_l^♯)^{1/2}.
– Σ_{b∈R∖W}|f_b||Ŷ″(b)| ≤ #A_l2^{−l/2}t ≤ 2p_ln^{−θ/4}.
– Σ_{b∈R}|f_b||(Y−Y″)^(b)| ≤ p_l^{1/2}((C_7τ^{1/q*}p_l^♯)^{1/2}+(4κ^{−1}(δ_1p_l^♯+m_02^{i_0−l}))^{1/2}) ≤ (C_7^{1/2}τ^{1/(2q*)}+2(δ_1/κ)^{1/2})p_l^♯+(4m_02^{i_0}/κ)^{1/2}(p_l2^{−l})^{1/2}.
In particular the maximum over k and the labels satisfies the same bound. Now sum over the at most 4log_2n+2 values of l with A_l ≠ ∅, using Σ_lp_l^♯ ≤ 2(i_0+1), Σw_l ≤ 4, Σ_{l:A_l≠∅}2^{−l} ≤ 16/M (by (4.4)) and the Cauchy–Schwarz inequality. The first sums give at most
(50(i_0+1))^{1/2}(4C_p2^{−i_0}+32C_pκ(i_0+1))^{1/2}(2(i_0+1))^{1/2}+o(1) ≤ C_8(i_0+1)^{3/2}(2^{−i_0/2}+κ^{1/2})+o(1),
the second sums o(1), and the third sums at most C_8(i_0+1)(τ^{1/(2q*)}+(δ_1/κ)^{1/2})+(4m_02^{i_0}/κ)^{1/2}(2·16/M)^{1/2}. ∎

### 6.7. End of the proof of Theorem 2
From (6.2), Lemma 9, (6.3), Lemma 10 and Lemma 13 we get, for every f ∈ 𝓕_M(A),
(6.4) Ψ(|f|²,ω_∞) ≤ C_1(K^{−γ}+M^{−1})+2ε+2(1+log K)/K+2(1+log K)·{C_52^{−i_0/2}+C_8(i_0+1)^{3/2}(2^{−i_0/2}+κ^{1/2})+C_8(i_0+1)(τ^{1/(2q*)}+(δ_1/κ)^{1/2})+(128m_02^{i_0}/(κM))^{1/2}}+o(1),
where τ = 84(i_0+1)²κ^{−2}M^{−1} and m_0 = m_0(δ_1,p).
On the other hand, suppose that (φ̂(b−a))_{b,a∈A} has at least M eigenvalues ≥ δ for some φ ∈ 𝒞_ε. By Lemma 5 there is f ∈ 𝓕_M(A) with ∫φ|f|² ≥ δ/2. For t = δ/(2(1+C_*)) ∈ (0,1] we have tφ ∈ 𝒞, so
(6.5) Ψ(|f|²,ω_∞) ≥ J(tφ;|f|²,ω_∞) ≥ tδ/2−½t²(1+C_*) = δ²/(8(1+C_*)) =: 5δ_0.
Choose successively: K with C_1K^{−γ}+2(1+log K)/K < δ_0; i_0 with 2(1+log K)(C_5+C_8(i_0+1)^{3/2})2^{−i_0/2} < δ_0/2; κ ≤ ½ with 2(1+log K)C_8(i_0+1)^{3/2}κ^{1/2} < δ_0/2; δ_1 with 2(1+log K)C_8(i_0+1)(δ_1/κ)^{1/2} < δ_0/2; ε ≤ ε_0(δ_1,p) with 2ε < δ_0/2; and M ≥ 8/δ so large that τ ≤ 1 and the terms that contain M are together < δ_0. Then the right side of (6.4) is < 4δ_0+o(1). So for n ≥ n_0 the inequalities (6.4) and (6.5) contradict each other on the event Ω_n, whose probability tends to 1. This proves Theorem 2 with these ε and M. ∎

## 7. Proof of Theorem 3

**Turán's lemma [cited].** *For N ∈ ℕ there is a nondecreasing T_N: (0,1] → (0,1] with ∫_E|P|²dμ ≥ T_N(μ(E))‖P‖_2² for all trigonometric polynomials P with at most N terms and all measurable E, μ(E) > 0.* (Nazarov 1993, Theorem 1.4: ‖P‖_∞ ≤ (c_0/μ(E′))^{N−1}sup_{E′}|P| with an absolute constant c_0. Apply it to E′ = {x ∈ E : |P|² ≤ (2/μ(E))∫_E|P|²}, which has measure ≥ μ(E)/2.)

Let c_1 = (m/2)T_{v_0}(m/2). If ψ is measurable, 0 ≤ ψ ≤ 1, ∫ψ ≥ m, and P has at most v_0 terms, then μ{ψ ≥ m/2} ≥ m/2, so
(7.1) ∫ψ|P|²dμ ≥ c_1‖P‖_2².
Let ε, M be the numbers of Theorem 2 for δ = c_1/8. Let Z be measurable, μ(Z) ≥ m.

*Decomposition of 1_Z.* Let Q_0 = {0}∪{r : |1̂_Z(r)| > ε}; Q_0 = −Q_0 and #Q_0 ≤ 1+ε^{−2}. Let B = {x : |e_r(x)−1| ≤ ε/2 for all r ∈ Q_0} = −B. Then μ(B) ≥ b_0 := ⌈4π/ε⌉^{−1−ε^{−2}}: divide the unit circle into ⌈4π/ε⌉ half-open arcs of length ≤ ε/2; for one of the products of arcs the set U of all x with (e_r(x))_{r∈Q_0} in this product has μ(U) ≥ b_0, and U−x_0 ⊂ B for x_0 ∈ U. Let H = μ(B)^{−2}1_B∗1_B. Then H ≥ 0, ∫H = 1, Ĥ(r) = (1̂_B(r)/μ(B))² ∈ [0,1] because 1̂_B is real, ΣĤ(r) = 1/μ(B) ≤ 1/b_0, and for r ∈ Q_0 we have |1̂_B(r)/μ(B)−1| ≤ ε/2, so Ĥ(r) ≥ 1−ε. Put
ψ = 1_Z∗H, φ_3 = 1_Z−ψ.
0 ≤ ψ ≤ 1, ∫ψ = μ(Z) ≥ m, Σ|ψ̂(r)| ≤ 1/b_0. φ_3 is real, |φ_3| ≤ 1, and |φ̂_3(r)| = |1̂_Z(r)|(1−Ĥ(r)) ≤ ε for r ∈ Q_0 and for r ∉ Q_0. So φ_3, −φ_3 ∈ 𝒞_ε.
For η_2 ∈ (0,1) let φ_1 = Σ_{|ψ̂(r)|≥η_2}ψ̂(r)e_r and φ_2 = ψ−φ_1; both are real. The first sum has at most N_1 := ⌊1/(b_0η_2)⌋ terms. ‖φ_2‖_∞ ≤ 1/b_0 and ‖φ_2‖_2² ≤ η_2/b_0, so with q* = q/(q−2) ≥ 3, ∫|φ_2|^{q*} ≤ η_2b_0^{1−q*}. If ‖g‖_q ≤ C‖g‖_2 on L²_A, then by Hölder's inequality |∫φ_2|g|²| ≤ C²(η_2b_0^{1−q*})^{1/q*}‖g‖_2². We fix η_2 = η_2(p,C,m) such that
(7.2) |∫φ_2|g|²dμ| ≤ (c_1/8)‖g‖_2² for g ∈ L²_A.

*The subspace.* Q = {r ≠ 0 : |ψ̂(r)| ≥ η_2} is symmetric and has at most N_1 elements. Suppose that A satisfies ‖g‖_q ≤ C‖g‖_2 on L²_A, that the event of Theorem 2 (for δ = c_1/8) does not occur, and that the property of Lemma 3 holds for N_1. By Lemma 3 there is A° ⊂ A, #A° ≤ C_♭, such that A∖A° is a union of connected components Δ with at most v_0 elements of the graph {a−a′ ∈ Q}. Let L be the space of all g ∈ L²_A with ĝ = 0 on A° that are orthogonal to the eigenvectors of (−φ̂_3(b−a))_{b,a∈A} with eigenvalues ≥ c_1/8. Its codimension is at most D := C_♭+M. For g ∈ L we have ∫φ_3|g|² ≥ −(c_1/8)‖g‖_2². Write g = Σ_Δg_Δ. If a, a′ are in different components, then φ̂_1(a−a′) = 0. So by (7.1) and (7.2)
∫φ_1|g|² = Σ_Δ∫φ_1|g_Δ|² = Σ_Δ(∫ψ|g_Δ|²−∫φ_2|g_Δ|²) ≥ (7/8)c_1Σ_Δ‖g_Δ‖_2² = (7/8)c_1‖g‖_2²,
and ∫_Z|g|² = ∫(φ_1+φ_2+φ_3)|g|² ≥ (5/8)c_1‖g‖_2². So Theorem 3 holds with c = c_1/2 and this D; ε, M, b_0, η_2, N_1, C_♭ do not depend on n or Z. ∎

## 8. Proof of Theorem 1

**8.1. Good sets.** Let C = C_0(p) (Lemma 1). For j ∈ ℕ let c^{(j)}, D^{(j)} be the numbers of Theorem 3 for m = 1/j and this C, and let π_j(n) → 0 (n → ∞) be the probability in Theorem 3 for m = 1/j. Let n(1) < n(2) < … be such that π_i(n) ≤ j^{−2} for i ≤ j and n ≥ n(j). Let 𝒢_n be the family of all A ⊂ [n] with ⌊n^p⌋ elements such that ‖g‖_q ≤ C‖g‖_2 on L²_A and, for every j with n(j) ≤ n, every measurable Z with μ(Z) ≥ 1/j has a subspace L ⊂ L²_A of codimension ≤ D^{(j)} with ∫_Z|g|² ≥ c^{(j)}‖g‖_2² on L. For n(j) ≤ n < n(j+1) and n ≥ n_0(p) we get P(A_n ∉ 𝒢_n) ≤ 2/n+Σ_{i≤j}π_i(n) ≤ 2/n+1/j. So η_n := P(A_n ∉ 𝒢_n) → 0. For m ∈ (0,1] let
F(m) = inf{∫_E|P|²dμ : n ∈ ℕ, A ∈ 𝒢_n, P ∈ L²_A, ‖P‖_2 = 1, E measurable, μ(E) ≥ m}.
The first statement of Theorem 1 follows if F(m) > 0 for every m ∈ (0,1]. (F depends only on p, via the choice of the n(j).) The second statement follows from the first one: if η_n ≤ η for n ≥ n_1, let F_{p,η}(m) be the minimum of F(m) and of the infima of ∫_E|P|² over all P with ‖P‖_2 = 1 and spectrum in [n_1], μ(E) ≥ m; the latter is positive because L²_{[n_1]} is finite-dimensional (see 8.2).

**8.2. A sequence of counterexamples.** Suppose that F(m) = 0 for some m. Then there are n_i, A_i ∈ 𝒢_{n_i}, P_i ∈ L²_{A_i}, ‖P_i‖_2 = 1, and E_i with μ(E_i) ≥ m, ∫_{E_i}|P_i|² ≤ 1/i. We may assume n_i → ∞: otherwise some set A′ occurs infinitely often as A_i, a subsequence of these P_i converges uniformly to some P ∈ L²_{A′} with ‖P‖_2 = 1 and ∫_{E_i}|P|² → 0 along it, which is impossible because |P| > 0 almost everywhere and μ(E_i) ≥ m.
Let 𝓤 be a nonprincipal ultrafilter on ℕ, lim = lim_𝓤; "for almost all i" means: for all i in some member of 𝓤.

**8.3. Limit objects.** (a) 𝓐 is the set of all sequences Z = (Z_i) of measurable subsets of 𝕋, where Z and Z′ are identified if lim μ(Z_i△Z_i′) = 0. Boolean operations are defined termwise; μ(Z) = lim μ(Z_i), and Z ⊂ Z′ means lim μ(Z_i∖Z_i′) = 0.
**Lemma 14 [proved].** *If Z^1 ⊃ Z^2 ⊃ … in 𝓐, there is Z ∈ 𝓐 with Z ⊂ Z^k for all k and μ(Z) = lim_kμ(Z^k). If Z^1 ⊂ Z^2 ⊂ …, there is Z with Z^k ⊂ Z for all k and μ(Z) = lim_kμ(Z^k).*
*Proof.* Decreasing case (the other one by complements). Replacing Z_i^k by Z_i^1∩…∩Z_i^k we may assume Z_i^1 ⊃ Z_i^2 ⊃ … for all i. Let α_k = μ(Z^k), α = lim α_k, and I_k = {i ≥ k : |μ(Z_i^j)−α_j| ≤ 1/k for j = 1,…,k} ∈ 𝓤. J_k = I_1∩…∩I_k ∈ 𝓤 decrease and have empty intersection. Put Z_i = Z_i^k for i ∈ J_k∖J_{k+1}, and Z_i = ∅ for i ∉ J_1. For i ∈ J_k we have Z_i = Z_i^{k′} with some k′ ≥ k, i ∈ J_{k′}; so Z_i ⊂ Z_i^k and |μ(Z_i)−α_{k′}| ≤ 1/k′, |μ(Z_i)−α| ≤ 1/k+α_k−α. ∎
(b) 𝓗 is the space of all sequences f = (f_i), f_i ∈ L²_{A_i}, sup‖f_i‖_2 < ∞, where f and f′ are identified if lim‖f_i−f_i′‖_2 = 0, with the inner product lim⟨f_i,g_i⟩. As A_i ∈ 𝒢_{n_i}, Hölder's inequality gives
(8.1) ∫_{Y_i}|f_i|²dμ ≤ C²μ(Y_i)^{1−2/q}‖f_i‖_2².
"f = 0 on Z" means lim∫_{Z_i}|f_i|²dμ = 0. By (8.1) this depends only on the classes of f and Z; if f = 0 on Z and Z′ ⊂ Z, then f = 0 on Z′; if f = 0 on Z and on Z′, then on Z∪Z′; if Z^k ⊂ Z, μ(Z^k) → μ(Z) and f = 0 on every Z^k, then f = 0 on Z; if f = 0 on Z and μ(Z) = 1, then f = 0. Let V(Z) = {f ∈ 𝓗 : f = 0 on Z}, a linear subspace; Z′ ⊂ Z implies V(Z) ⊂ V(Z′).
(c) For t = (t_i) ∈ 𝕋^ℕ let τ_tf = (f_i(·+t_i)), Z−t = (Z_i−t_i). The spaces L²_{A_i} are translation invariant; so τ_t is a linear isometry of 𝓗 onto 𝓗, μ(Z−t) = μ(Z) and V(Z−t) = τ_tV(Z).

**Lemma 15 [proved].** *If μ(Z) > 0, then dim V(Z) < ∞.*
*Proof.* Let 1/j < μ(Z), c = c^{(j)}, D = D^{(j)}. For almost all i we have n_i ≥ n(j) and μ(Z_i) ≥ 1/j, so there is L_i ⊂ L²_{A_i} of codimension ≤ D with ∫_{Z_i}|g|² ≥ c‖g‖_2² on L_i. If V(Z) contained orthonormal elements f^0,…,f^D, then for almost all i their i-th components would span a space W_i of dimension D+1 on which ∫_{Z_i}|g|² ≤ (c/2)‖g‖_2² (because lim⟨f_i^a,f_i^b⟩ = δ_{ab} and lim∫_{Z_i}|f_i^a|² = 0). But W_i∩L_i ≠ {0}, a contradiction. ∎

**Lemma 16 (largest zero set) [proved].** *Let V ⊂ 𝓗 be a linear subspace. Among all Z ∈ 𝓐 with V ⊂ V(Z) there is a largest one, Z[V]. We have Z[τ_tV] = Z[V]−t, and V ⊂ V′ implies Z[V′] ⊂ Z[V]. If V = V(Z) for some Z, then V(Z[V]) = V.*
*Proof.* The family of all Z with V ⊂ V(Z) contains ∅ and is closed under finite unions and under the limits of increasing sequences of Lemma 14, by 8.3(b). Let s be the supremum of μ(Z) over the family, μ(Z^k) → s, and let Z[V] be the limit of the increasing sequence Z^1∪…∪Z^k. Then μ(Z[V]) = s, and if Z is in the family, so is Z∪Z[V]; its measure is ≤ s, hence Z ⊂ Z[V]. The next two statements are clear. If V = V(Z), then Z ⊂ Z[V], so V(Z[V]) ⊂ V(Z) = V ⊂ V(Z[V]). ∎

**8.4. Small shifts (Zygmund's and Nazarov's idea). Proposition 17 [proved].** *If E ∈ 𝓐 and μ(E) > 0, then V(E) = {0}.*
*Proof.* Suppose V(E) ≠ {0}. *Step 1.* Let V_0 = V(E), Z_0 = Z[V_0] ⊃ E, κ_k = 2^{−k−2}μ(E). Suppose that Z_k and V_k = V(Z_k) with Z_k = Z[V_k], μ(Z_k) > 0 are constructed. If
(8.2) τ_tV_k = V_k for every t ∈ 𝕋^ℕ with μ(Z_k∖(Z_k−t)) ≤ κ_k,
we stop. Otherwise take t with μ(Z_k∖(Z_k−t)) ≤ κ_k, τ_tV_k ≠ V_k, and put Z′ = Z_k∩(Z_k−t), V_{k+1} = V(Z′), Z_{k+1} = Z[V_{k+1}]; by Lemma 16 V(Z_{k+1}) = V_{k+1}. V_{k+1} contains V(Z_k) = V_k and V(Z_k−t) = τ_tV_k, two different spaces of the same finite dimension (Lemma 15); so dim V_{k+1} > dim V_k. Also Z_{k+1} ⊂ Z_k and μ(Z_{k+1}) ≥ μ(Z′) ≥ μ(Z_k)−κ_k. The construction stops: otherwise the limit Z_∞ of Z_0 ⊃ Z_1 ⊃ … (Lemma 14) has μ(Z_∞) ≥ μ(E)−Σκ_k ≥ μ(E)/2 > 0 and V(Z_∞) ⊃ V_k for all k, so dim V(Z_∞) = ∞, contrary to Lemma 15.
*Step 2.* Let the construction stop at k; write Z, V, κ for Z_k, V_k, κ_k; V ⊃ V_0 ≠ {0}. If μ(Z∖(Z−t)) ≤ κ, then Z−t = Z[V]−t = Z[τ_tV] = Z[V] = Z, so μ(Z∖(Z−t)) = 0. Thus no t ∈ 𝕋^ℕ satisfies 0 < μ(Z∖(Z−t)) ≤ κ.
*Step 3.* 0 < μ(Z) < 1, since V(Z) ≠ {0}. The function b_i(s) = μ(Z_i∖(Z_i−s)) is continuous on 𝕋, b_i(0) = 0, ∫b_idμ = μ(Z_i)(1−μ(Z_i)); as 𝕋 is connected, b_i takes every value between 0 and μ(Z_i)(1−μ(Z_i)). Let c′ = min{κ, ½μ(Z)(1−μ(Z))} > 0. For almost all i there is t_i with b_i(t_i) = c′; let t_i = 0 for the other i. Then μ(Z∖(Z−t)) = c′ ∈ (0,κ], a contradiction. ∎

**8.5. End of the proof.** The sequences P = (P_i) and E = (E_i) of 8.2 satisfy P ∈ 𝓗, ‖P‖ = 1, μ(E) ≥ m > 0 and P = 0 on E. This contradicts Proposition 17. So F(m) > 0 for all m ∈ (0,1]. For P with spectrum in A_n ∈ 𝒢_n and μ(E) = m we get ∫_E|P|² ≥ F(m)‖P‖_2². ∎

## Appendix A. Proof of Lemma 1 (argument of Burstein, Iosevich and Krause, with exponent 4)

**(A.1)** *For trigonometric polynomials v, h: ½‖v+h‖_4² ≤ ½‖v‖_4²+Re∫G(v)h̄dμ+(3/2)‖h‖_4², where G(v) = ‖v‖_4^{−2}|v|²v for v ≠ 0, G(0) = 0.*
*Proof.* Let w = v+th, a(t) = ∫|w|⁴. Then a′ = 4Re∫|w|²wh̄, a″ = ∫(4|w|²|h|²+8(Re wh̄)²) ≤ 12∫|w|²|h|² ≤ 12a^{1/2}‖h‖_4². If a > 0 on [0,1], then (½a^{1/2})′(0) = Re∫G(v)h̄ and (½a^{1/2})″ = ¼a^{−1/2}a″−⅛a^{−3/2}(a′)² ≤ 3‖h‖_4², and Taylor's formula gives (A.1). If a(t_0) = 0, then v = −t_0h and (A.1) reads ½(1−t_0)² ≤ ½t_0²−t_0+3/2 (times ‖h‖_4²). ∎

**Lemma A.** *Let 0 < c < 1−p. There are C_A, n_0, depending on p and c, such that for n ≥ n_0, with probability at least 1−2/n,*
(A.2) Σ_{b∈A_n}|ĝ(b)|² ≤ C_A(‖g‖_{4/3}²+n^{−c}‖g‖_2²) for all g ∈ L²(𝕋).

*Proof.* Let J = ⌈log_2n⌉, ε_j = 2^{−j} for 1 ≤ j ≤ J, Ω = {1,i,−1,−i}. A *history* of length k is a list H of k triples (j,b,ω) ∈ {1,…,J}×[n]×Ω; v(H) = Σ_{(j,b,ω)∈H}(ε_j/(3·2^{1/2}))ωe_b. Let I(H,j) = {b ∈ [n] : |G(v(H))^(b)| > 2ε_j} and C′ = 6/(1−p−c). As in the proof of Lemma 4: if w is the least integer ≥ C′(k+1)+3n^{−c}#I(H,j), then P(#(A_n∩I(H,j)) ≥ w) ≤ (e#I(H,j)/w)^wn^{−(1−p)w} ≤ n^{−(1−p−c)w} ≤ n^{−6(k+1)}. There are at most J(4nJ)^k ≤ n^{3k+1} pairs (H,j) with H of length k. So with probability at least 1−2/n
(A.3) #(A_n∩I(H,j)) ≤ C′(k+1)+3n^{−c}#I(H,j) for all histories H of any length k and all j.
Assume (A.3), and let ‖g‖_{4/3} = 1. Start with the empty history, v = 0. For j = 1,…,J successively do the following: as long as |ĝ(b)−G(v)^(b)| > ε_j for some b ∈ [n], choose such a b and ω ∈ Ω with Re ω̄(ĝ(b)−G(v)^(b)) ≥ ε_j/2^{1/2}, add (j,b,ω) to the history, and replace v by v+ηωe_b, η = ε_j/(3·2^{1/2}). The number P(v) = ½‖v‖_4²−Re∫gv̄+½ ≥ ½(‖v‖_4−1)² ≥ 0 is ½ at the start, and by (A.1) each such step changes it by at most −ηε_j/2^{1/2}+(3/2)η² = −ε_j²/12. So the procedure ends; if n_j is the number of steps with parameter ε_j, then Σ_jn_jε_j² ≤ 6. Let H_j be the history after the steps with parameter ε_j, k_j = n_1+…+n_j its length. Then Σ_jε_j²k_j ≤ (4/3)Σ_hn_hε_h² ≤ 8, and |ĝ(b)−G(v(H_j))^(b)| ≤ ε_j on [n], so
{b ∈ [n] : |ĝ(b)| > 3ε_j} ⊂ I(H_j,j) ⊂ {b ∈ [n] : |ĝ(b)| > ε_j}.
For 0 ≤ u ≤ 1 we have u² ≤ 9ε_J²+36Σ_{j≤J}ε_j²1[u > 3ε_j] (if u > 3ε_J, let j be the least index with u > 3ε_j; j ≥ 2 and u ≤ 6ε_j). As |ĝ(b)| ≤ ‖g‖_{4/3} = 1, (A.3) gives
Σ_{b∈A_n}|ĝ(b)|² ≤ 9n·n^{−2}+36Σ_jε_j²(C′(k_j+1)+3n^{−c}#{b ∈ [n] : |ĝ(b)| > ε_j}) ≤ 9+36C′·9+144n^{−c}Σ_b|ĝ(b)|²,
because Σ_{j: ε_j<u}ε_j² ≤ (4/3)u². This is (A.2) for ‖g‖_{4/3} = 1; the general case follows by homogeneity. ∎

**Proof of Lemma 1.** Apply Lemma A with c = 3(1−p)/4; assume (A.2). Let f ∈ L²_{A_n}, ‖f‖_2 = 1. For t > 0 let E_t = {|f| > t}, F(t) = μ(E_t), g_t = (f/|f|)1_{E_t}. Then tF(t) ≤ ∫fḡ_t = Σ_{b∈A_n}f̂(b)·conj ĝ_t(b) ≤ (Σ_{b∈A_n}|ĝ_t(b)|²)^{1/2}, so t²F(t)² ≤ C_A(F(t)^{3/2}+n^{−c}F(t)) and F(t) ≤ 4C_A²t^{−4}+2C_An^{−c}t^{−2}. Since |f| ≤ (#A_n)^{1/2} ≤ n^{p/2} and q ≤ 3,
∫|f|^q = ∫_0^{n^{p/2}}qt^{q−1}F(t)dt ≤ 1+4qC_A²∫_1^∞t^{q−5}dt+2qC_An^{−c}∫_1^{n^{p/2}}t^{q−3}dt ≤ 1+4qC_A²+(2qC_A/(q−2))n^{−c+p(q−2)/2}.
Finally p(q−2)/2 ≤ (1−p)/2 < c because q−2 ≤ 1/p−1. ∎

## 9. What this means for the question of the sheet

Nazarov's problem 5 asks, for ½ < p < 1, for a positive F independent of n such that with probability 0.99 the inequality holds for every P with spectrum in A_n and every E of positive measure. Theorem 1 answers this with **yes**, for every p < 1, even with probability tending to 1. (With |E| = 2πμ(E) and the measure dt on [0,2π] only the normalization changes.) For p < ½ the answer was known (Nazarov 1993, bounded multiplicity of differences); for p = 1 the statement is false (Fejér kernels). Theorem 1 contains the qualitative parts of all earlier partial results of the sheet (sets with few arcs, fixed sets, polynomials with at most B log n terms).

*What stays open:* an explicit F (the proof is by contradiction in Section 8; Theorems 2 and 3 have in principle computable constants), the optimal behaviour of F(m) as m → 0 (the sheet has upper bounds for F), and the deterministic problems N127 and N132. The proof uses the randomness of A_n only through (3.0), that is, through Lemmas 1–4.

*Relation to the plan of the brief.* Theorem 2 is the statement (C) of the brief with "φ bounded, all |φ̂(r)| ≤ ε" in place of a truncation of φ̂. The case distinction by the size of the supports and the statement (Struct) are not needed. (Struct) itself is true and has a short proof by the same duality: if G = M^{−1}Σū_iv_i, where (u_i), (v_i) are orthonormal in L²_S, S a union of k sets with R ≤ R_0 and ‖f‖_8 ≤ C‖f‖_2 on L²_S, then the function with the coefficients |Ĝ(r)| is bounded in L⁴, and Step 1 of Proposition 2 in `targets/sidon-spectra-uniform/blind_reconstruction_A.md` applies to the part of G with small coefficients. [remark, not used]

## 10. Literature and credit

*Read for this work:* the sheet N233 and `targets/sidon-spectra-uniform/` (this project); W. Burstein, A. Iosevich, B. Krause, arXiv:2609.12566v1 (Sections 1–3; unrefereed; read after the proof of Theorem 2 was found, its title and abstract were known before from the sheet); the statements of J. Bourgain (Acta Math. 162 (1989), Theorem 1) and M. Talagrand (Acta Math. 175 (1995)) as quoted in `paper/random-sparse-zygmund`; F. Nazarov's Theorem 1.4 of the 1993 memoir as quoted there. *Searched (29 December 2026, web search and arXiv):* "polynomials with random sparse spectrum", "random Λ(p) sets, sets of positive measure, uniform", "uncertainty principle, random spectrum", "Zygmund lacunary, Logvinenko–Sereda" (the closest hits: arXiv:2603.21950 on lacunary spectra, arXiv:2509.05185, 2502.13786 on annihilating pairs for random spectra and sets E of large measure; none treats arbitrary E of small measure uniformly).
*Verdicts:* Theorem 1, 2, 3: NEW AS FAR AS WE CAN TELL. Lemma 1: KNOWN (Bourgain; the proof given is that of Burstein–Iosevich–Krause with exponent 4). Lemma 6: KNOWN (Christ–Kiselev). Section 8: the scheme "finite dimension + small shifts" is due to Zygmund and Nazarov; the form with an ultrafilter is taken from `targets/sidon-spectra-uniform/blind_reconstruction_A.md`. Lemmas 2 and 3 are routine first-moment counts; the plan of the reduction (structured part + uniform part, compactness of the uniform part) is the coordinator's brief.
*What is new in the method:* (i) the averaging over M eigenvectors, which makes the Hilbert–Schmidt norm of ϱ small and allows both the second-order bound (Lemma 9) and the sampling (Lemma 11); (ii) the potential Ψ with the increasing weights ω_l, whose maximizers depend only on the past; (iii) Lemma 4 used for functions determined by a subset of A_n itself. Union bounds over discrete histories that are controlled by a potential occur in the preprint of Burstein, Iosevich and Krause for Bourgain's theorem; union bounds with entropy estimates in Bourgain's and Talagrand's proofs.

## 11. The steps an auditor should attack hardest

1. Lemma 4 and its use: the functions X_j and Y″ must be determined by the code alone (values f_a on the set S, flags, one integer), and the predicted elements must lie outside S. The class 𝒞_ε is fixed before n → ∞.
2. (5.1) and (6.2): the weights ω_l increase with l and do not change inside a level; the expectation over the labels is taken after the inequality has been established for every value of the labels.
3. Lemma 9: the conditional expectations; the zero-order term p(D) (h_4); the exponents in (h_2), where p(R)^{q/4} is needed (with p_l^{q/4} in place of it the sum over r would not be small).
4. Lemma 8: the bound ‖X_l‖_2² ≤ 100p_l uses only (5.2) and ω_l ≥ |f_{<l}|², no L⁴ bound.
5. Lemma 11: the correction term (κ^{−2}−κ^{−1})p(S′∩T); without it the constant Fourier coefficient is wrong by about p(T)/κ.
6. Lemma 12(iii): φ′ depends on S′ only, S″ is independent of S′; Lemma 2 is applied to φ′, which belongs to 𝒞_ε.
7. The order of the parameters K, i_0, κ, δ_1, ε, M, n in 6.7.
8. Section 8: 𝒢_n contains the conditions for all j with n(j) ≤ n, so that Lemma 15 holds for every Z of positive measure.

## 12. Proposed sheet text (LaTeX)

```latex
\begin{quote}
\textbf{The answer is yes, for every $p<1$.} Let $0<p<1$, and let $\mu$ be the normalized Lebesgue measure on
$\mathbb T$. There are a function $F\colon(0,1]\to(0,\infty)$ and numbers $\eta_n\to0$ such that for every $n$, with
probability at least $1-\eta_n$,
\[
\int_E|P|^2\,d\mu\ \ge\ F(\mu(E))\int_{\mathbb T}|P|^2\,d\mu
\]
for all measurable $E\subset\mathbb T$ with $\mu(E)>0$ and all trigonometric polynomials $P$ with spectrum in $A_n$. The set $E$ may
depend on $A_n$ and on $P$. The function $F$ is not explicit.
\end{quote}
\noindent\emph{Proof in brief.} (1) For $\varepsilon>0$ let $\mathcal C_\varepsilon$ be the set of all real $\varphi$ with
$|\varphi|\le1$ and $|\widehat\varphi(r)|\le\varepsilon$ for all $r$. \emph{Compactness:} for every $\delta>0$ there are $\varepsilon>0$
and $M$ such that, with probability tending to $1$, for every $\varphi\in\mathcal C_\varepsilon$ the matrix
$(\widehat\varphi(b-a))_{a,b\in A_n}$ has fewer than $M$ eigenvalues $\ge\delta$. Indeed, $M$ eigenvectors give one
$\mathbb C^M$-valued polynomial $f=\sum_{a\in A_n}f_ae_a$ with $\int\varphi|f|^2\ge\delta$, $\sum|f_a|^2=1$ and
$\sum_{a,b}|\langle f_a,f_b\rangle|^2\le1/M$. We insert the frequencies in the order of decreasing $|f_a|$ and follow the potential
$\Psi(|f|^2)=\max_{\varphi\in\mathcal C_\varepsilon}(\int\varphi|f|^2-\frac12\int\varphi^2\omega)$ with a suitable weight $\omega$. Its
second-order increments are small by the bound for $\sum|\langle f_a,f_b\rangle|^2$ and by Bourgain's theorem on random $\Lambda(q)$ sets
($2<q<2/p$). Its first-order increments are large only at frequencies that are predicted by the frequencies inserted before. A given
set of $s$ elements of $A_n$ predicts at most $C_ps$ other elements of $A_n$, because every predicted element costs a factor
$n^{-(1-p)}$ in a union bound; after a random sampling of the earlier frequencies the number of predicted elements becomes small.
So $\Psi(|f|^2)$ is small, a contradiction for large $M$. (2) For $\mu(Z)\ge m$ let $\psi=\mathbf 1_Z*H$, where $H$ is the normalized
autocorrelation of a Bohr set, such that $\mathbf 1_Z-\psi\in\mathcal C_\varepsilon$. Up to a small error, $\psi$ is a polynomial with a
bounded number of terms, and with high probability all but boundedly many elements of $A_n$ lie in clusters of at most $1/(1-p)$ elements
with respect to its spectrum. With Tur\'an's lemma \cite[Theorem~1.4]{Naz93} on the clusters and (1) for the rest we get
$\int_Z|g|^2\ge c(m)\|g\|_2^2$ on a subspace of $L^2_{A_n}$ of codimension at most $D(m)$. (3) If the theorem were false, a sequence of
counterexamples would give, in the limit along an ultrafilter, a function $f\ne0$ that vanishes on a set of positive measure. By (2) all functions
that vanish on a given set of positive measure form a finite-dimensional space, and small shifts (the argument of Zygmund and Nazarov)
lead to a contradiction. \hfill$\square$

\noindent\emph{Novelty and credit.} New as far as we can tell. The scheme ``finite dimension and small shifts'' is due to Zygmund and
Nazarov \cite{Naz93}. Union bounds over discrete histories controlled by a potential are used for Bourgain's theorem by Burstein, Iosevich and Krause
\cite{BIK}. \emph{What remains:} an explicit function $F$ and its optimal decay as $\mu(E)\to0$.
```
(The bibliography entries Naz93, BIK, Bou are already on the sheet.)

# Working log
- 3:52 PM: start; read BRIEF, NINETEENTH_PASS_BRIEF, ROLES, sheet N233, `sidon-spectra-uniform/blind_reconstruction_A.md`, `sidon-spectra-uniform/constructor_A.md`.
- 3:55–4:31 PM: ideas tried: (i) (Struct) for sets with the rank property (true; dual function + Proposition 2 of the Sidon file); (ii) disjoint flat pairs and union bound with M′ ≪ M pairs as a code (works for one scale and disjoint supports, fails for common supports); (iii) random sampling inside the supports instead of a choice of pairs (works for one scale); (iv) all scales: strongly convex potential, elements inserted by decreasing coefficients.
- 4:31 PM: plan saved. 4:37–4:51 PM: full text of Sections 3–12 and Appendix A. First complete reading: no gap found; notation repaired.
- 4:54–4:57 PM: second reading; numerical sanity checks of the identities in Lemmas 9 and 11 and of (6.2), Lemma 8 in a toy case (the class {|φ| ≤ 1} without the Fourier condition): no discrepancy (scripts not kept in the repository; evidence only, the proof does not use them).
