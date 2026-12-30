Curated by Paata Ivanisvili

# Hostile audit A of N028 (all m functions with the same weight): `constructor_A.md`, claims `blind_statements_A.md`

Audited versions: `blind_statements_A.md` md5 7866bbb4bc4a528dc5cfde777f0cf2c4, `constructor_A.md` md5 8bf0e039801f336754077cead527b6a8 (both sums checked, 29 December 2026, 15:18 PT). Not read: `constructor_A2.md`, `constructor_B.md`, `blind_reconstruction_*`.

**State of this file: final version, 29 December 2026, 16:20 PT. All claims and all proofs were read line by line twice; no gap was found.** Not checked: the numerical tables in Section 10 of `constructor_A.md` (not used in the proofs), the heuristic parts of Section 9 there (nothing is claimed), and the history of the older literature beyond the short search in Section 6.

## 0. Verdicts

| claim | verdict | remark |
|---|---|---|
| Claim 1 | VALID | all n ≥ 1, m ≥ 2, 1 < p < ∞; the two halves mp+1 and mp+p−1 of the exponent come from the two testing conditions |
| Claim 2 | VALID | p ≤ 2 from [SL4, Theorem 3(b)] (quoted correctly, proof reread); p ≥ 2 from the new example |
| Claim 3 | VALID | one harmless slip in the count (5.16), fix in Section 2 |
| Claim 4(a), (b) | VALID | uses only R_j^{(1)}, 1 ≤ j ≤ n, and R_1^{(2)} |
| Claim 4(c), (d) | VALID | full proof of the upper bound for all operators on all functions, not only a test |
| Claim 5(a), (b), (c) | VALID | hypotheses consistent and non-void |
| Consequences | VALID | for Λ ≥ 2; for 1 < Λ < 2 after thinning, see Section 2, issue 3 |

## 1. Table: step – what I checked – result

All exponent identities of the proof (Lemma 3, Propositions 2–5, Sections 6, 7, 7.8) were also checked in exact rational arithmetic for 952 pairs (m,p), p from 1.000001 to 50: `audit_code_A/exponents.py`, no failure.

### 1A. Tools and the condition (T2) (Sections 2, 3)

| step | what I checked | result |
|---|---|---|
| 2.1, (2.1), (2.2) | σ^rw = σ; duals L^{r′}(σ) and {ψw: ψ ∈ L^{p′}(w)}; w^{1/r}σ^{1/r′} = 1 because (r−1)r′ = r; the integral formula for T off the support for unbounded f_i (truncate, use L^r(w) and L¹ convergence, pass to a subsequence) | correct |
| 2.2 | [SL2, Lemma 1] read: sorting by the number of larger cubes; the number Λ/η+1 is right; subfamilies of thin families are thin; ½-thin ⟹ 2-Carleson | correct, quoted correctly |
| Lemma 1 | (i) different cubes of a class with the same π are disjoint, so the principal cubes over x are strictly nested, a_{P_b} ≤ 2^{−(a−b)}a_{P_a}; (ii) \|U_{P,h}\| ≤ η^h\|P\|; (iii) layer-cake with the hypothesis on the maximal cubes of {inf_PG > λ} | correct, all 1 ≤ s < ∞ |
| (2.3) | σ(E_R) ≥ c\|R\|^{r′}w(R)^{−1/(r−1)}, σ(R) = K_R^{1/(r−1)}\|R\|^{r′}w(R)^{−1/(r−1)} | correct |
| (2.4)–(2.6) | sign and size of the kernels; for (2.6): the kernel of R_1^{(2)}−R_1^{(1)} is (y_1−y_2)_1\|…\|^{−mn−1}, no x in the numerator, so the sign is the same for all x ∈ ℝⁿ and all y_3,…,y_m, and the lower bound holds for ALL x ∈ P | correct; this is the decisive new tool, see 3.1 |
| (2.7) | own computation: w(q*) ≤ CN^pσ(q)⟨σ⟩_q^{−mp}, inserted in the second inequality; needs m ≥ 2 | correct, [SL4, 5.4] quoted correctly |
| Prop. 1 | trichotomy of principal cubes: for ϖ(R) ⊂ π(R) = F one has π(ϖ(R)) = F; for π(R) = F ⊊ G = ϖ(R) one has ϖ(F) = G; each F lies in one ℱ_G; mp = r in Hölder's inequality | correct for all 1 < p < ∞ |
| Lemma 2 | S ⊂ P_R′ (nested in 𝒟^β); each S in ≤ C pairs; Σ\|S\| ≤ C\|Q\| from 5Q; ch(P_0) covers ≤ ½\|P_0\|; the count t+C+C(k+5); termination; the result is a ½-thin family of 𝒟^β, and 𝔸 is a supremum over all lattices | correct |
| Lemma 3 | x_i^{r−1}y_i = (K_{R_i}/K_{R_0})(\|R_i\|/\|R_0\|)^r; both cases p ≥ r′, p < r′ of the exponents; Hölder for Σ(·)^κy^{1−κ} with Σy_i ≤ 1; the case p < r′ occurs only for p < (m+1)/m | correct; η depends on n, m, p only |
| (3.1)–(3.3) | the cubes of ℳ_{F,l} are disjoint for fixed F, l, hence \|Σε_Rc_{F(R)}1_R\| ≤ Σ_Fc_F1_F = φ° for all signs | correct |
| (3.4) | slab \|y_1−t_R\| < ℓ/4 has measure ≤ ½\|R\|; \|E_R\| ≥ (7/8)\|R\|; one side has ≥ (3/16)\|R\|; distance ≥ ℓ/4−ℓ/16 | correct |
| Lemma 4 | (C2), (C1): own derivation in 3.1. The cross terms ε_Rε_{R′}, R ≠ R′, are functions in L^p(w), finite a.e., and have mean value 0 although the sets H_R, q_{R′} may overlap | correct |
| Prop. 2 | (3.5), (3.6), (3.7); the three estimates (i)–(iii); balance A = 2^{−lθ}; v = 2^{lθ} against N^{1/m}; the geometric sum in l | correct for all p, n ≥ 1 |
| Lemma 5 | the cubes not separated from q_1 (for w), from q_2 (for σ) lie in 3q_1∪3q_2 ⊂ 5q_1, 5/32 < 1/4; K_{P_1} ≥ 4^{nr}(3/4)^rK_P, so the process stops because w ∈ A_r | correct |
| (3.8) | K_{R^♯} ≤ CN_2^p by one test with P = R^♯ | correct |
| Prop. 3(a) | Hölder with α, t/r′, t/r; own recomputation of all exponents; use of (3.8) for both consequences | correct |
| Prop. 3(b) | (3.9): q′(R) ⊂ R, so (3.2) applies; pointwise Hölder with 4 (3) factors, sum of exponents 1; second Hölder; ∫_GS_3^{p′/2}w ≤ w(G) needs exactly p ≥ 2; p′/p ≤ 1 | correct |

### 1B. The condition (T1) (Sections 4, 5)

| step | what I checked | result |
|---|---|---|
| Prop. 4(a) | Lemma 1(i) gives Σa_R^m1_R ≤ C(Σa_R^{mp}1_R)^{1/p} on one class; ⟨σ⟩_R^rw(R) ≤ [w]σ(R); no norm N enters (this is used for 𝔸 < ∞) | correct |
| Prop. 4(b) | (4.2) for ψ̃ = M_wψ; P = R^♯ ⊂ R ⊂ Q; Khinchine in L^p(w), then ‖·‖_{L^p(dε)} ≤ ‖·‖_{L^r(dε)}, then Khinchine in L^r(σ); Lemma 1(iii) with s = r/2 = mp/2 > 1; Σ_k(4/3)^k3^{−mk} < ∞ | correct for all 1 < p < ∞ |
| Prop. 4(c) | \|f_ε\| is NOT bounded by σ here (cubes overlap), so the factor m_σ^{1/2} appears, correctly; m_σ is finite for a finite family by (2.3), so the self-improvement m_σ ≤ C max(1,N^{1/m}m_σ^{1/(2m)}) is legitimate; exponent (1/m)/(1−1/(2m)) = 2/(2m−1) | correct |
| proof of Claim 4(a), (b) | N_2 dominates the N of Prop. 2, 4(c); 2mp−2 ≥ mp+2 ⟺ mp ≥ 4 (p ≥ 2, m ≥ 2); 2m−1 ≥ m+1 ⟺ m ≥ 2; p = 2 without logarithm by Prop. 3(a), whose sum in l is geometric | correct |
| 5.1 | 3R ⊂ R̂, ℓ(R̂) ≤ 18ℓ(R) ≤ 2⁵ℓ(R); a_R^m ≤ K_0^{−m}Σ_k2^{−k/2}⟨σ°⟩^m_{2^kR̂}; Lemma 2 for each k; Σ_k2^{−k/2}(k+6) < ∞. The bad cubes are removed from the ½-thin family BEFORE the splitting in η(K_0)-thin families, so C_1 does not depend on K_0 | correct |
| 5.2 | order of the constants, see the list below | consistent |
| 5.3 | dist condition gives a constant sign of (x−y)_1 on q_0(R)×q′(R) (both are connected); σ°(R̂) ≤ K_018ⁿσ(R); the passage from Σ1_{R̂} to Σ1_R by duality with M^α of the lattice of the R̂; Lemma 1 for the thin family 𝒜 with M = m_σ(𝒮) | correct |
| Lemma 6 | line by line; own derivation in 3.2; also n = 1, where S∩R is a short interval and G_d^± are intervals | correct |
| (5.9)–(5.14) | (5.9): p-th power of ‖T(σ°,…,σ°)‖, ‖σ°‖^{mp} = σ(Q); (5.10): the principal cubes lie in ℬ, so Σ_Pσ(P) ≤ CN^{1/m}σ(Q); (5.12): \|g_ε\| ≤ g because the A_R are disjoint, (2.5) with A = H_R, B = A_R ⊂ q_0(R); (5.13), (5.14) | correct |
| (5.15) | exponent of N equals 1 and of [w] equals κ_1/p = 1/(mp+p−1) | correct |
| (5.16) | the sum over the pairs with Y_1ζ_{i,h} ≤ X_1 is claimed to be ≤ CX_1; it is only ≤ CX_1 log(e+N) (issue 1) | harmless slip, the bound (5.16) stays true |
| 5.6 | C_1, C_2 independent of K_0, 𝒮, w; 𝔸 < ∞ by Prop. 4(a), (2.3), Prop. 2 (N < ∞); absorption; 2mp−2 > mp+p−1 ⟺ (m−1)p > 1 | correct for all p, all n ≥ 1 |

*Order of the constants in Section 5* (as I use it): n, m, p → C_1, C_2 (Lemma 2, Proposition 1) → K_0 with C_1C_2K_0^{−m} ≤ ½ → c_2 = c_2(n,m) → C_3 = C_3(n,m,K_0) → δ_1 → δ_2 → ε_0 = δ_2/100 → γ = 2^{−s} → θ → C_4 → η. In the text C_4 (weak type constant times powers of K_0) does not depend on θ; so θ can be chosen after it. η is chosen last and the number of η-thin parts depends on K_0 only. No circle.

### 1C. The first example (Section 6; Claims 2, 5(a))

| step | what I checked | result |
|---|---|---|
| Claim 2, p ≤ 2 | [SL4, Theorem 3(b)] read: it is stated and proved for all 1 < p < ∞, all kernels with K_i(u,…,u) = 0, both inequalities (exponent 1/((m+1)p−1) and power 1+1/m), 2-Carleson families. (m+1)p−1 = mp+p−1. I also reread its proof (6.1–6.4 there): masses, characteristic J^{p+r−1}, parts A, B1, B2, B3 | quoted correctly; the proof is correct |
| 6.1 | w_0 is continuous at \|x\| = 2^{−J} and \|x\| = 1; s_l ≈ J^{−1}+2^{−(J−l)n}; on B_i (i ≤ J−L_0) the first term of the maximum dominates; ∫g ≈ δ^{−1/2} = J^{r′}, ∫\|v\|^{r′}g < C because r′ > ½; (6.3) recomputed; w, σ bounded and bounded away from 0, so locally integrable and in A_r | correct |
| 6.2 | the three cases are exhaustive (either Q is small against one of the B_i it meets, or large against all of them); Case 2: (n+½)(r−1)−n(r−1) = (r−1)/2 > 0; Case 3: Σ_{i≥i_1}2^{−inr′} ≤ C2^{−i_1nr′}, 2^{−i_1} ≤ C min(q,1); large cubes q ≥ 1 | correct: cJ^{r+1} ≤ [w] ≤ CJ^{r+1} |
| 6.3 | position ⅓, ⅔ of 0 in all cubes ([SL3, 3.4] read); B_i ⊂ B(0,2·2^{−i}) ⊂ R_i because ⅓·8 > 2; Σ_{j≥i}\|R_j\| ≤ 2\|R_i\|; ⟨f⟩_{R_i} ≥ cJ; number of cubes J−L_0−1 ≥ J/2 | correct |
| (6.4)–(6.6) | σ_0(A_l)^{1/r′} ≈ s_l^{−1/r}2^{−ln}; second inequality of (6.5) from the r′-moment of σ; Young, Hölder with m factors in ℓ^r | correct |
| (α) | \|(x−y_1,…,x−y_m)\| ≥ c2^{−μ}: if l_j ≤ k−2 from \|y_j\|−\|x\|, if min l_j = k−1 from the separation hypothesis; grouping by μ; some \|y_j\| > 1 | correct |
| (β), (γ) | the local term is taken with unweighted bounds on A_k*, resp. on E_{k−1}∪E_k∪E_{k+1}; homogeneity c^{1−mp/r} = c⁰; (6.8): Σ_k2^{−k(r−1)/2} < ∞ and δ^{−(r−1)/2} = J^r; for ALL f_j, not only characteristic functions | correct |
| (δ1), (δ2) | the zero K(2^{−i_1}u,…,2^{−i_m}u) = 0 is used for different scales i_1,…,i_m, so the hypothesis "for all s_j > 0" is needed and satisfied by R_1^{(i)}, u = e_2; the segment stays at distance ≥ ½2^{−i_0} from 0; the levels k > J−L_0/2 | correct |
| (ε) | \|x\| > 1: Hardy's inequality for (\|x\|+\|y\|)^{−n}, 1 < r < ∞; J^{−1}J^{(1+1/r)mp} = J^{mp} | correct |
| Claim 5(a) | only used: size and C¹ smoothness of K, unweighted L^r×…×L^r → L^p, integral formula for separated points | correct for all 1 < p < ∞, all n ≥ 1 |

### 1D. The second example (7.1–7.7; Claims 4(c), 5(b))

| step | what I checked | result |
|---|---|---|
| 7.1 | D_{I±} ⊂ D_I, distances; w_0 fits across all spheres (also levels J−2, J−1, J; needs λⁿJL ≤ 1); w_0(Z_I) ≤ C2^{−k}/J; core masses; (7.2): w on D_I depends only on \|I\| and x−c_I, including the peaks, so w(D_{I+}) = w(D_{I−}) exactly; (7.3) recomputed | correct |
| 7.2 | (N1)–(N3) for the four types of nodes (I; (I,ς,3); (I,ς,a); (I,ς,L)); number of nodes over a point J+1+J(L−2) ≤ 2JL; the smallest common node gives \|(x−y_1,…)\| ≥ cϱ_ν | correct |
| (7.5)–(7.8) | Schur's test: ≤ C2^{i/L} nodes of relative size 2^{−i}; (7.8): at most 2JL terms, Hölder, w_0(D_ν) ≈ 2^{−k(ν)} | correct |
| 7.4 (a)–(e) | list of all terms, see 3.3; the case I_1,…,I_m not all equal always gains λ^{n/2} because one D_{I_j} lies strictly inside D_{I^♯}; x ∈ E_ν with ν = (I′,ς,a): w_0(E_ν) ≤ C2^{−k}/(JL) | correct |
| 7.5 | K(ςs e,…,ςs e) = ςs^{−mn}K(e,…,e) for s > 0; remainder λ+Σ\|z_j\|/ℓ_k; at most J sets D_I over a point; martingale differences by (7.2) with respect to the measure w dx on D_∅; Burkholder for 1 < p < ∞; p ≥ 2 and p < 2 | correct, see 3.3 |
| 7.6 | a cube that is small against ϱ_ν lies in E_ν* and meets no peak or is of the first kind; monotonicity of 2^{−k(ν)}ϱ_ν^{−n}; (7.10) with ((2λⁿ)^{r′}) ≤ ½ | correct: [w] ≈ JLχ^{mp} |
| 7.7 | incomparable D_I have disjoint Q_I; Σ over descendants ≤ \|Q_I\|; ‖f‖ ≤ 1; J−1 cubes over each point of the core | correct |
| (7.1) ⟹ claims | own recomputation of both inequalities in Claim 4(c), including the case t < χ^{(s+m−1)/2} | correct |

### 1E. The third example (7.8; Claims 4(d), 5(c)), general kernels, consequences

| step | what I checked | result |
|---|---|---|
| masses | roles of σ and w exchanged; σ ≤ σ_0, w ≥ w_0; (7.12) from σ_0 ≥ c(JL)^{−1}2^{−k(ν)}ϱ_ν^{−n} on all of D_ν; (7.13) with ∫g ≈ J^{p/2}, ∫\|v\|^pg < C | correct |
| characteristic | local: J^{p/2}(q′)^{1/2}; large cubes: Σ_I2^{\|I\|(r−1)}ℓ_{\|I\|}^{nr} geometric with ratio (2λⁿ)^r | correct: [w] ≈ (JL)^{r−1}J^{p/2} |
| sparse form | f = σ1_{D_∅}; Σ_{I∈𝒫}2^{−kr}ℓ_k^{−nr}w(B_I) = c(JL)^{r−1}J^{p/2}Σ2^{−\|I\|}, Σ_{I∈𝒫}2^{−\|I\|} = J−1 | correct |
| operators, (a) | w = w_0 off the balls 2B_I and w ≥ w_0 in the source norms; 2^{−k}ϱ^{−n} grows by ≥ 2 per node except once per level, where the factor is 2^{n−1} ≥ 1; so the sum over the nodes containing D_ν is ≤ C times the last term (also n = 1) | correct |
| (b) | Σ_{ς⃗}K(−ς⃗e) = 0 from K(−ς⃗e) = −K(ς⃗e) for all sign vectors; every remaining product contains some Δ_{j_0}; \|Δ_j\| = σ(D_{I+})\|d_{j,I}\|; Σ_k\|D_kφ\|^p ≤ J^{1−p/2}(Σ\|D_kφ\|²)^{p/2} needs p ≤ 2; Hölder in L^m(σ), L^{m′}(σ); Burkholder in L^{mp}(σ) | correct |
| (c) | the four kinds of terms: all y_j in the ball of radius ℓ_k/16; all y_j ∈ D_I, one in Z_I; smallest common node (I^−,ς,a), or larger; some \|y_j\| > ½. (6.8) with the weight g instead of g^{1−r}: recomputed, bound C∫g; exponents of 2^k and J recomputed (script) | correct |
| (d) | w = (JL)^{r−1} there; bound C(JL)^{r−1} | correct |
| Claim 5: kernels | see 3.4: existence, mean value 0, principal values, unweighted bounds | the hypotheses are consistent and non-void |
| Consequences | from Claims 1, 2: infimum = γ_1; from Claim 4: logarithms do not change an infimum of exponents; 2mp−2 ≥ mp+p′ ⟺ mp ≥ 2+p′; the thresholds in Section 9 (p < 2 for m = 2; 1+3^{−1/2} for m = 3; (7+√17)/8 = 1.39 for m = 4) | correct (for Λ < 2 see issue 3) |

## 2. Issues (fatal / to be fixed / cosmetic), with the full text of the fixes

No fatal issue and no gap. Issues 1–5 are cosmetic; the text of every fix is complete.

1. **Cosmetic, (5.16).** The sentence "the sum over the other pairs is ≤ CX_1" is not correct. With a = 2^{−1/p}, b = η^{1/p}, M = Y_1/X_1 ≥ 1, the sum of Ma^ib^h over the pairs with Ma^ib^h ≤ 1 is ≈ #{h ≥ 0: Mb^h ≥ 1}+O(1) ≈ 1+log M. *Fix:* replace it by: "for fixed h the terms with Y_1ζ_{i,h} ≤ X_1 form a geometric series in i with the sum ≤ C min(X_1,Y_1ζ_{0,h}); the number of h with Y_1ζ_{0,h} > X_1 is ≤ C log(e+N), and over the other h the bound is again geometric; so the sum over the other pairs is ≤ CX_1log(e+N)." Then (5.16) holds as stated, because (log(e+N))²+log(e+N) ≤ 2(log(e+N))².
2. **Cosmetic, (2.7).** R_1^{(2)} is not needed there: R_1^{(1)}(1_{q*},σ1_q,…,σ1_q) has for x ∈ q the constant sign of (x−y_1)_1 ∈ [ℓ(q),3ℓ(q)], so it is ≥ c⟨σ⟩_q^{m−1} on q, and ‖1_{q*}‖_{L^r(w)} = w(q*)^{1/r}. Hence [w] ≤ C‖R_1^{(1)}‖^{p(m+1)/m} for ONE component. So the second operator enters Claims 1 and 3 only through the condition (C1), that is, through D = R_1^{(2)}−R_1^{(1)}.
3. **Cosmetic, "Consequences".** The number Λ is not specified there. The families 𝒮_J are 2-Carleson. For 1 < Λ < 2 the lower bounds stay true: by [SL2, Lemma 1] 𝒮_J is a union of at most 2/η+1 η-thin families, an η-thin family is (1−η)^{−1}-Carleson, and with (1−η)^{−1} ≤ Λ one of the parts has at least the norm c_Λ‖A_{𝒮_J,m}‖. For Λ = 1 the cubes are disjoint, ‖A_{𝒮,m}‖ = sup_{R∈𝒮}K_R^{1/p}, and by (2.7), (3.8) the loss is at most [w]^{1/(mp+p)} against R_1^{(1)} and a constant against all R_j^{(1)}; so for Λ = 1 the infimum is smaller. *Fix:* write "for every Λ > 1" (or Λ ≥ 2).
4. **Cosmetic, 5.6.** One line is missing: τ_1 and τ_2 are subadditive in 𝒮 (for τ_2 replace 𝒮_F by 𝒮_F∩𝒮^v, v = 1, …, V, for a decomposition 𝒮 = ∪𝒮^v). So Proposition 2, proved for η-thin families, gives τ_2(𝒮) ≤ CN[w]^{1/(mp+1)} for finite ½-thin 𝒮, with C depending on η(n,m,p) only.
5. **Cosmetic, n = 1 in Claim 1.** For n = 1 the operators R_1^{(1)}, …, R_1^{(m)} are all components, and Claim 4(a) (whose proof uses only R^{(1)}, R^{(2)} for n = 1) is stronger. Claim 1 is true for n = 1, but its exponent is not sharp there; the text says so only indirectly (sharpness is claimed for n ≥ 2).
6. **Remark, "best power of the norm".** To conclude from Claim 2 that no power < 1+1/m is possible one needs N_1(w_J) → ∞. This is true: ‖A_{𝒮_J,m}‖ ≥ c[w_J]^{γ_1}N_1(w_J) → ∞, and by Claim 3 a bounded N_1 would give bounded norms of A_{𝒮_J,m}. The same for Claim 4.

## 3. The points that decide the validity: own derivations

### 3.1 Two lower bounds for the norms, and (T2) (Claims 1, 3, 4)

Fix one class ℳ = ℳ_l, F ↦ c_F, φ° = Σ_Fc_F1_F, X, G as in the text; b_R = c_{F(R)}⟨σ⟩_R. Two facts are needed: (α) Σ_{R∈ℳ}c_{F(R)}1_R ≤ φ°, and (β) each R ∈ ℳ contains a subcube q_R with σ(q_R) ≥ cσ(R) and a set H_R, |H_R| ≥ |R|/8, on one side of q_R in the direction e_1 at a distance ≥ ℓ(R)/8, and the H_R are disjoint. (α) is where Lemma 3 (removal of the nested cubes of one class) is used, (β) holds for every Carleson family with small constant and for every measure σ.

*Lower bound 1.* Let u_R = c_{F(R)}σ1_{q_R}. For x ∈ H_R all y_1 ∈ q_R lie on one side of x, so |R_1^{(1)}(u_R,φ°σ,…,φ°σ)(x)| ≥ cℓ(R)^{−mn}(c_{F(R)}σ(R))^m = cb_R^m: no cancellation in y_1, and the variables y_2,…,y_m do not enter the sign, so restricting them to R only decreases the integral. |Σε_Ru_R| ≤ φ°σ by (α). Khinchine's inequality gives Σb_R^rw(H_R) ≤ CN^pX^r.
*Lower bound 2.* D = R_1^{(2)}−R_1^{(1)} has the kernel (y_1−y_2)_1|(x−y_1,…,x−y_m)|^{−mn−1}. Take v_R = ς_Rh_Rσ1_{H_R} and u_R as before. For all x ∈ ℝⁿ D(v_R,u_R,φ°σ,…)(x) ≥ 0, and for x ∈ R it is ≥ cℓ(R)^{−mn}h_Rσ(H_R)(c_{F(R)}σ(R))^{m−1}. Let V_ε = Σε_Rv_R, U_ε = Σε_Ru_R. Then 𝔼D(V_ε,U_ε,φ°σ,…) = Σ_RD(v_R,u_R,φ°σ,…) at almost every point, because 𝔼ε_Rε_{R′} = 0 for R ≠ R′ and the family is finite. Integrating over G against w,
 cΣ_R⟨w⟩_Rb_R^{m−1}h_Rσ(H_R) ≤ 2N w(G)^{1/p′}(Σh_R^rσ(H_R))^{1/r}(2X)^{m−1}.
What could go wrong: (1) terms with R far from x could be negative – they are not, the sign is fixed by (y_1−y_2)_1; (2) V_ε could be large because of overlaps – the H_R are disjoint over the whole class ℳ_l, not only for fixed F; (3) the lower bound could fail where w has its mass – it holds on all of R, so ⟨w⟩_R appears and not an average over a part. For m = 1 there is no D, and this step has no analogue. I found no error.
*Conclusion.* As |R| ≤ 8|H_R| ≤ 8w(H_R)^{1/r}σ(H_R)^{1/r′}, Hölder's inequality with r, r′ gives
 Σ_Rb_R^mw(R) = Σ_Rb_R·b_R^{m−1}⟨w⟩_R·|R| ≤ C(CN^pX^r)^{1/r}·Nw(G)^{1/p′}X^{m−1} = CN^{1+1/m}w(G)^{1/p′}X^m.
The second estimate by powers of K = 2^l: let A ∈ (0,1]. The cubes with w(H_R) ≤ Aw(R) give at most C(AK)^{1/r}N; for the others Σw(R) ≤ A^{−1}w(G), and they give at most CK^{1/p}A^{−1/p′}. With A = K^{−1/(mp+1)} the two bounds are Nv and v^{m+1}, v = K^{1/(mp+1)}. For v^m ≤ N the first one dominates, for v^m > N the bound N^{1+1/m} ≤ Nv is better. So τ_2 ≤ CN[w]^{1/(mp+1)} for every 1 < p < ∞, and the value of p relative to 2 plays no role here. This is the first half of γ_1.

### 3.2 (T1) for two operators (Claims 1, 3): the slab

Let σ and w in R both have a fixed part of their mass in the slab {|x_1−t_R| ≤ 2ε_0ℓ} and let R̂∖S carry σ-mass ≤ (small)·σ(R). Beside the slab, at the distance d = δℓ, the part I of T(σ°,…,σ°) with y_1 ∈ S has a fixed sign and c_2δ^{−m}a_R^m ≤ |I| ≤ C_3δ^{−mn}a_R^m; the part V with y_1 ∉ R̂ varies on R by at most C_3a_R^m. If |I+V| < a_R^m at one point at the distance δ_1ℓ, then |V| ≤ (C_3δ_1^{−mn}+1+C_3)a_R^m on R, and this is beaten by |I| ≥ c_2δ_2^{−m}a_R^m at the distance δ_2ℓ. So for one of the two distances |I+V| ≥ a_R^m on a set of measure ≥ c|R| in R. I checked: the lower bound of I needs all m variables in one cube q_d of side d that contains the proportion (d/ℓ)^{n−1} of σ(R) (pigeonhole in the slab; for n = 1 there is only one such interval); the upper bound of I and the oscillation of V use only (5.1), with Σ_k2^{−k}2^{(k+1)/2} < ∞, and for the error E in I′ Σ_k2^{−kn}2^{(k+1)(m−1)/(2m)} < ∞ also for n = 1, because (m−1)/(2m) < 1; the weak type inequality L¹×…×L¹ → L^{1/m,∞} is applied to one function of small mass, and gives an exceptional set of measure C(γ^{−n}θ)^{1/m}|R|. So |T(σ°,…,σ°)| ≥ ½a_R^m on H_R ⊂ E_R, |H_R| ≥ c|R|.
Consequences: Σ_{ℬ}a_R^rw(H_R) ≤ CN^pσ(Q) with NO loss from the overlap of the cubes (no random signs are used); by |R| ≤ C w(H_R)^{1/r}σ(H_R)^{1/r′} the packing constant of ℬ is ≤ CN^{1/m}; and testing the adjoint with Σε_Rg1_{A_R}, A_R disjoint, gives (5.12). Then W ≤ CN^{1+1/m} and W ≤ C([w]N^{1/m}2^{−i}η^h)^{1/p}; the interpolation exponent κ_1 = p/(mp+p−1) makes the power of N equal to 1. This is the second half of γ_1, the exponent 1/(mp+p−1).
The two operators: R_1^{(1)} is used for (C2), Lemma 6, (5.3), (5.12); R_1^{(2)} is used only in D (condition (C1)) and in (2.7), and in (2.7) it can be avoided (issue 2). One of them alone would not be enough for this proof (3.5); Claim 1 is stated with both.

### 3.3 The examples: a budget for ‖T‖ in which the size of the peaks is a free parameter (Claims 2, 4(c), (d), 5)

I recomputed the norms with a free size of the peaks; the choices in the text then come out as the optimal ones, and an error in one of the terms would show.
*Second example.* Let the peaks of σ have ∫g ≈ χ^{r′} with a free χ ≥ 1 (δ = χ^{−2r′}), and ‖f_j‖_{L^r(w)} = 1. On a node ν with k = k(ν) the background part of f_j has the mean ≤ C(JL)^{1/r}2^{k/r}â_ν over D_ν, the peak part the mean ≤ C(JL)^{1/r}χ2^{k/r}ê_ν, but the first moment of a peak about its centre is only ≤ C(JL)^{1/r}2^{k/r}e_I. Every term of T(f_1,…,f_m) is of one of the following types (norms in L^p(w)):

| type | bound | source of the powers |
|---|---|---|
| all y_j near x, off the peaks | C | unweighted bound, w_0 ≈ const |
| all y_j and x near one peak | Cχ^m | power weight truncated at δ, (6.8): δ^{−(r−1)/(2p)} |
| separated, at least one background function | CJLχ^{m−1} | (JL)^{m/r} from Hölder, (JL)^{1−1/p} from ≤ 2JL nodes over x |
| separated, peaks not all equal | Cλ^{n/2}JLχ^m | one peak is λ times smaller than the common node |
| one peak I, x ∈ Z_I or x ∉ D_I | C(L^{1/p}+1)χ^m | the annuli carry only w_0(Z_I) ≤ C2^{−k}/J |
| one peak I, x ∈ D_{I±}, remainder | CJL^{1/p}(λχ^m+χ^{m−1}) | first moments; ≤ J sets D_I over x |
| one peak I, x ∈ D_{I±}, main part Σq_I(1_{D_{I+}}−1_{D_{I−}}) | CL^{1/p}J^{1/min(2,p)}χ^m | martingale differences for w dx, Burkholder; Σ_I2^{−k}\|q_I\|^p ≤ CJLχ^{mp} |

So max_i‖T_i‖ ≤ C(JLχ^{m−1}+L^{1/p}J^{1/min(2,p)}χ^m), and ‖A_{𝒮,m}‖ ≥ cJL^{1/p}χ^m, [w] ≈ JLχ^{mp}. The quotient is ≥ cL^{−1/p′}min(χ,J^{1−1/min(2,p)}), so χ = J^{1/s}, 1/s = 1−1/min(2,p), s = max(2,p′), is the best choice, and gives [w]^{1/(mp+s)} up to logarithms. This is Claim 4(c). The upper bound for ‖T‖ is proved for all f_j ∈ L^r(w): the only estimates used are Hölder's inequality on the sets E_ν, B_I, Schur's test, the unweighted theorem, and Burkholder's inequality. The points at which a hidden loss could sit are (i) nodes (I,ς,a), 3 ≤ a ≤ L, between two levels: there are L of them per level and they carry w_0-mass 2^{−k}/(JL) each, which is why JL and not J appears; (ii) x in one half D_{Iς} and all y_j on B_I: the value of the kernel depends on x only through ς up to the factor λ, because D_{Iς} has the diameter λℓ_k; (iii) (7.2) must hold for w, not only for w_0, and it does: w on D_I is a function of |I| and x−c_I.
*The two estimates that carry the table, written out.* (A) *Positive part.* Let F_j ≥ 0 on D_∅ with ∫_{E_ν}F_j ≤ S_j2^{k(ν)/r}ϱ_νⁿb_ν^{(j)}, Σ_ν(b_ν^{(j)})^r ≤ 1; for the background S_j = C(JL)^{1/r}, for the peaks S_j = C(JL)^{1/r}χ. Then M_ν(F_j) = ϱ_ν^{−n}∫_{D_ν}F_j ≤ S_j2^{k(ν)/r}b̂_ν^{(j)}, b̂_ν = Σ_{ν′⊂ν}(ϱ_{ν′}/ϱ_ν)ⁿ2^{(k(ν′)−k(ν))/r}b_{ν′}. The matrix has row sums ≤ CΣ_i2^{i/L}·2^{−in}2^{i/(Lr)} and column sums ≤ CΣ_i2^{−in}2^{i/(Lr)}, both bounded for L ≥ 12; so ‖b̂‖_{ℓ^r} ≤ C (Schur). At most 2JL nodes contain a given x, and ∫_{D_ν}w_0 ≈ 2^{−k(ν)}; so
 ∫_{D_∅}(Σ_{ν∋x}Π_jM_ν(F_j))^pw_0 ≤ (2JL)^{p−1}Σ_νw_0(D_ν)2^{k(ν)mp/r}Π_j(S_jb̂_ν^{(j)})^p ≤ C(JL)^{p−1}Π_jS_j^p·Σ_νΠ_j(b̂_ν^{(j)})^p,
because mp/r = 1, and the last sum is ≤ Π_j(Σ_ν(b̂_ν^{(j)})^{mp})^{1/m} ≤ C. With |𝒥| peak functions the p-th root is ≤ C(JL)^{1−1/p}(JL)^{m/r}χ^{|𝒥|} = CJLχ^{|𝒥|}. No property of T was used except |K| ≤ C|·|^{−mn}, so nothing can be hidden in the choice of the f_j.
(B) *Signed part.* For I ∈ 𝒫 put u_I = q_I(1_{D_{I+}}−1_{D_{I−}}), |q_I| ≤ Cℓ_k^{−mn}Π_j∫_{B_I}|f_j| ≤ C(JL)^{1/p}χ^m2^{k/p}Π_je_I^{(j)}. In (D_∅,w dx) the functions d_{k+1} = Σ_{|I|=k}u_I are martingale differences: ∫_{D_I}u_Iw = q_I(w(D_{I+})−w(D_{I−})) = 0 and d_{k+1} is constant on each D_{I±}. Burkholder: ‖Σd_k‖_p ≤ C_p‖(Σ_{I∋x}q_I²)^{1/2}‖_p. For p ≥ 2, (Σ_{I∋x}q_I²)^{p/2} ≤ J^{p/2−1}Σ_{I∋x}|q_I|^p; for p < 2 it is ≤ Σ_{I∋x}|q_I|^p. As w(D_I) ≤ C2^{−k}, Σ_I|q_I|^pw(D_I) ≤ CJLχ^{mp}Σ_IΠ_j(e_I^{(j)})^p ≤ CJLχ^{mp}. So the norm is ≤ CJ^{1/2−1/p}(JL)^{1/p}χ^m = CL^{1/p}J^{1/2}χ^m, resp. ≤ CL^{1/p}J^{1/p}χ^m. The measure space is finite, not a probability space; this does not matter.
*First example.* The same table with one chain (no tree, no L), peaks ∫g ≈ χ^{r′}: background terms Jχ^{m−1}, one or several peaks χ^m (here the zero of K on {(s_1u,…,s_mu)} replaces λ, and w(A_k) ≤ C/J replaces w_0(Z_I)), the core sees the peaks only through first moments: Jχ^{m−1}. So ‖T‖ ≤ C(Jχ^{m−1}+χ^m), ‖A_{𝒮,m}‖ ≥ cJχ^m, [w] ≈ Jχ^{mp}; best choice χ = J: exponent 1/(mp+1), power (m+1)/m of the norm. This is (6.1).
*Third example.* Peaks of w with ∫g ≈ P: ‖T‖^p ≤ C((JL)^r+(JL)^{r−1}PJ^{1−p/2}) for p ≤ 2, ‖A_{𝒮,m}‖^p ≥ c(JL)^{r−1}PJ, [w] ≈ (JL)^{r−1}P; best choice P = J^{p/2} up to logarithms: exponent (1/2)/(r−1+p/2) = 1/(2mp+p−2). This is Claim 4(d).
*[SL4] example* (Claim 2, p ≤ 2): the same without a tree and with a zero of K in place of the martingale: ‖T‖^p ≤ C(J^r+J^{r−1}P·J^{1−p}), ‖A_{𝒮,m}‖^p ≥ cJ^{r−1}PJ, [w] ≈ J^{r−1}P; P = J^p: exponent 1/(r−1+p) = 1/(mp+p−1). For p < 2 it beats the first example, for p > 2 the first example is better, for p = 2 they agree. So Claim 2 is right for all p.

### 3.4 General kernels (Claim 5)

*Existence.* Let K ∈ C¹(ℝ^{mn}∖{0}) be homogeneous of degree −mn. If the mean of K over S^{mn−1} is 0, then p.v.∫K(x−y_1,…,x−y_m)Πf_i(y_i)dy defines an m-linear Calderón–Zygmund operator: size and gradient bounds are clear, T(e^{iξ_1·},…,e^{iξ_m·})(x) = K̂(ξ_1,…,ξ_m)e^{i(ξ_1+…+ξ_m)·x} with a bounded K̂, so the m-linear T1 theorem of Grafakos and Torres gives L^{s_1}×…×L^{s_m} → L^s for 1 < s_i < ∞, 1/s = Σ1/s_i; the principal values exist a.e. by their maximal theorem. Conversely, for an operator with this kernel the truncations are uniformly bounded, and T_ε(1_B,…,1_B) = (∫_{S^{mn−1}}K)log(1/ε)+O(1) near the centre of B; so the mean is 0. An operator with the kernel K is then the principal value operator plus b(x)f_1(x)…f_m(x), b ∈ L^∞; the proofs in Sections 6, 7 use only the kernel for separated points and the unweighted theorem for the local terms, so they cover this case, too.
*Non-void.* (a): R_1^{(i)}, n ≥ 2, u = e_2; for n = 1 every K with mean 0 on S^{m−1} and support off the open positive orthant. (b), (c): all odd kernels, in particular all R_j^{(i)}. In (b) only the diagonal value matters, because all y_j sit on the same peak and x−y_j ≈ ±(ℓ_k/4)e for all j. In (c) x is at the peak and the y_j can be in different halves, so all sign vectors are needed. The hypotheses are used exactly as stated.

### 3.5 The role of the two operators in Claim 1

I tried to run the proof with T = R_1^{(1)} alone. As a form Λ(g,f_1,…,f_m) = ∫gT(f_1,…,f_m) it has the kernel (x−y_1)_1|…|^{−mn−1}; so the pair of variables whose order fixes the sign is (x,y_1), that is (g,f_1), while for D it is (y_1,y_2), that is (f_1,f_2). With T alone the same trick (equal random signs on two functions) gives Σ_R⟨w1_{q_R}⟩_Rb_R^{m−1}h_Rσ(H_R) ≤ CN‖Σε_Rw1_{q_R}‖_{(L^p(w))′}(…), where q_R now has to be a heavy cube of w. The functions Σε_R1_{q_R} are not bounded by 1: the cubes of ℳ_{F,l} are disjoint for one F, but cubes for different, nested F overlap, and on the side of w there is no geometrically growing coefficient c_F that absorbs the overlap (on the side of σ there is, this is (3.2)). For D both functions with random signs live on the side of σ, one on the disjoint sets H_R and one with the coefficients c_F. So the second operator is really used, exactly at this point. (T1) needs only R_1^{(1)}: there T(σ°,…,σ°) is used without signs, and the adjoint is tested with disjoint pieces A_R. The claims say nothing about one component alone; for m = 1 one Riesz transform loses more ([SL2]).

### 3.6 Attempts to refute the statements

* *Single cubes.* ‖A_{{R},m}‖ = K_R^{1/p}. Claim 1 then says K_R^{1/p−γ_1} ≤ CN. From (2.7) N ≥ cK_R^{m/(p(m+1))}, and 1/p−γ_1 ≤ m/(p(m+1)) ⟺ mp+min(1,p−1) ≤ mp+p. True, no contradiction; for the family (M2) N_2 ≥ cK_R^{1/p}, no loss at all.
* *Power weights* |x|^{−n+ε}, |x|^{(n−ε)(r−1)}: test functions |x|^{−ε′}1_B restricted to a half ball {x_1 > 0} are seen by R_1^{(1)} from the other half without cancellation, and the norms of T and of the sparse operators have the same order. No loss.
* *Weights that depend on x_2 only* (n ≥ 2; these give the logarithmic loss with one weighted function in [SL4, Theorem 2(b)]): the masses of σ and w in a cube are spread in the direction e_1, so every cube is of type A in 5.2 and (T1) costs only m_σ^{1/2}; no contradiction with γ_1.
* *Both testing conditions are separately sharp:* the example of [SL4] has the loss J with [w] ≈ J^{mp+p−1}, the first example the loss J with [w] ≈ J^{mp+1}, for every p. So neither of the exponents of (T1), (T2) could have been computed too large, and by 3.1, 3.2 not too small.
* *Combination of the examples.* The upper bound is a sum of separate estimates for (T1) and (T2) (Proposition 1), so a weight that combines a core of σ and a core of w cannot lose more than the larger of the two exponents; I found no mechanism that would use both at once.
* *Limits:* p → 1: γ_1 → 1/m, and 2mp−2 → 2m−2 ≥ m; p = r′ (change of the case in Lemma 3); p = 2 (both branches of all formulas agree); m → ∞; n = 1. No contradiction.
* *Numbers:* for n = 1 I computed sup_QK_Q over all intervals between the breakpoints of the example weights (`audit_code_A/characteristic.py`; examples 2, 3 through the exact self-similarity, so that large J can be reached; ρ = 1/10 instead of 1/100, so that the asymptotic range starts earlier). Quotient [w]/(claimed size):

| example, claimed size | (m,p) | J: quotient |
|---|---|---|
| 1, J^{r+1} | (2,2) | 32: 0.129, 64: 0.139, 128: 0.146, 256: 0.151 |
| 1 | (2,3), (3,3/2) | 32, 64, 128: 0.035, 0.026, 0.019 (and 0.020 for 256); 0.075, 0.083, 0.087 |
| 2, JLχ^{mp} | (2,2) | 2⁶: 0.87, 2⁸: 1.41, 2¹⁰: 1.79, 2¹²: 2.00, 2¹⁴: 2.13 |
| 2 | (2,3/2) | 0.90, 1.52, 2.01, 2.37, 2.61 |
| 2 | (2,3), (3,1.7) | 0.21, 0.50, 0.76, 0.97, 1.10; 0.22, 0.51, 0.83, 1.10, 1.31 |
| 3, (JL)^{r−1}J^{p/2} | (2,2), (2,3/2) | 88, 102, 108, 111, 112; 14.0, 17.6, 19.4, 20.4, 20.8 |
| 3 | (3,1.2) | 27, 40, 48, 52, 55 |

 The quotients flatten while J grows by the factor 256 (the increments decrease geometrically; the corrections are powers of δ/ρ and 1/L). This agrees with 6.2, 7.6, 7.8. (The values for J = 256 in example 1 are from a first run, before coinciding grid points were removed; for J ≤ 128 this changed nothing.) It is a test of the bookkeeping, not a part of the proof.

## 4. Consistency checks (m = 1; m = 2, p = 2, n = 1, 2)

**4.1 m = 1, formally.** Known values ([SL2, Theorems 1, 2], [SL3, Corollary 3], both read): common zeros and Hardy space property μ_p = 1/(p+1) (p ≥ 2), 1/(2p−1) (p ≤ 2), power 2 of the norm; no common zeros λ_p = 1/(p+2) (p ≥ 2), 1/(3p−2) (p ≤ 2), power 3/2.

| formula of the claims | m = 1 | known |
|---|---|---|
| γ_1 = 1/(mp+min(1,p−1)), power 1+1/m | 1/(p+1), 1/(2p−1); 2 | μ_p; 2 |
| 1/(mp+2), power 1+1/(m+1), p ≥ 2 | 1/(p+2); 3/2 | λ_p; 3/2 |
| 1/(2mp+p−2), power 1+1/(2m), p ≤ 2 (7.8) | 1/(3p−2); 3/2 | λ_p; 3/2 |

A sharper test for m = 1 is duality (p → p′, [σ]_{A_{p′}} = [w]^{p′−1}): it must exchange the exponents coming from (T1) and (T2). (T2) gives 1/(p+1); its dual is (p′−1)/(p′+1) = 1/(2p−1), the exponent 1/(mp+p−1) of (T1) at m = 1. In the same way the dual of 1/(p+2) (example 2, p ≥ 2) is (p′−1)/(p′+2) = 1/(3p−2) (example 3, p ≤ 2). All four agree. For m = 1 the upper bound of Claim 1 is false for one Riesz transform (exponent ½ for p = 2); the proof breaks at the right place, because D does not exist and 2mp−2 < mp+p−1 for m = 1.

**4.2 m = 2, p = 2: the upper bounds by hand.** r = 4, r′ = 4/3, σ = w^{−1/3}, K_R = ⟨w⟩_R⟨σ⟩_R³.
(T2), K_R ≈ K: with b_R = c_F⟨σ⟩_R, X⁴ = Σc_F⁴σ(F):
 Σb_R⁴w(H_R) ≤ CN²X⁴, Σ(⟨w⟩_Rb_R)^{4/3}σ(H_R) ≤ C(Nw(G)^{1/2}X)^{4/3},
 Σb_R²w(R) ≤ 8Σb_R·⟨w⟩_Rb_R·w(H_R)^{1/4}σ(H_R)^{3/4} ≤ C(N²X⁴)^{1/4}·Nw(G)^{1/2}X = CN^{3/2}w(G)^{1/2}X².
By K: the cubes with w(H_R) ≤ Aw(R) give (AK)^{1/4}N, the others K^{1/2}A^{−1/2}; A = K^{−1/5} gives NK^{1/5} and K^{3/5} = (K^{1/5})³. So the exponent 1/5 and the power 3/2 come out.
(T1): type A: Nm_σ^{1/2} ≤ CN[w]^{1/6}; type B: W ≤ CN^{3/2} and W ≤ C([w]N^{1/2})^{1/2}; with the weights 3/5, 2/5: N^{9/10+1/10}[w]^{1/5} = N[w]^{1/5}.
All components: (T1) Nm_σ^{1/2} ≤ CN[w]^{1/6} and ≤ CN^{1+1/3}; (T2), Proposition 3(a): α = 1/3, [w]^{1/3}N^{2/3} with [w] ≤ CN² gives N[w]^{1/6} and N^{4/3}. So for m = 2, p = 2 both conditions give the same exponents 1/6 and 4/3.

**4.3 m = 2, p = 2, n = 2: the first example by hand.** w_0 = 4^J on |x| ≤ 2^{−J}, max(J^{−1}|x|^{−2},4^{−J}|x|^{−4}) on the annuli; peaks at −2^{−i}e_2, g = (|v|/ρ)^{−5/2} cut at δ = J^{−8/3}, ∫g ≈ J^{4/3}. Then σ(B_i) ≈ (J4^{−i})^{1/3}4^{−i}J^{4/3} = J^{5/3}4^{−4i/3}; K_{[−1,1]²} ≈ 1·σ(B_2)³ ≈ J⁵. For f = Σφ_iσ1_{B_i} with ‖f1_{B_i}‖_{L⁴(w)} = J^{−1/4}: ∫_{B_i}f ≈ J^{−1/4}σ(B_i)^{3/4} = J4^{−i}, ⟨f⟩_{R_i} ≈ J, A_{𝒮,2}(f,f) ≈ J·J² on the core: J³. The operator: R_1^{(1)}(f,f)(0) = Σ_{i_1,i_2}∫∫(−y_1)_1|(y_1,y_2)|^{−5}f f, and (y_1)_1 = (z_1)_1 is the horizontal coordinate relative to the peak; the first moments ∫_{B_i}2^i|z|f ≤ CJ^{1/4}4^{−i}·J^{−1/4} = C4^{−i} are smaller than the masses by the factor J. Since |K| ≤ C2^{4i_0}·2^{i_1}|z_1| for peaks at the scales i_1, i_2 ≥ i_0, |R_1^{(1)}(f,f)| ≤ CΣ_{i_0}Σ_{i_1,i_2≥i_0}2^{4i_0}4^{−i_1}J4^{−i_2} ≤ CJ·J = CJ² on the core. The other component R_2^{(1)} has (y_1)_2 = −2^{−i}+…, no gain, and is ≈ J·J² = J³. This agrees with the general bound (J² for R_1^{(i)}, J³ for R_2^{(i)}) and shows that the example is an example only for (M1). Exponents: J = (J⁵)^{1/5}, J³ = (J²)^{3/2}.

**4.4 m = 2, p = 2, n = 1: the second example by hand.** χ = J^{1/2}. K(z_1,z_2) = z_1(z_1²+z_2²)^{−3/2}, K(±s,±s) = ±2^{−3/2}s^{−2}. For f of 7.7 F_I = ∫_{B_I}f ≈ L^{1/4}ℓ_kχ, and this mass sits at the centre c_I up to first moments that are smaller by the factor 1/χ. So for x in the half D_{Iς}, R^{(1)}(f1_{B_I},f1_{B_I})(x) = ς2^{−3/2}(4/ℓ_k)²F_I²(1+O(1/χ+λ)), of the size L^{1/2}χ² and with the sign ς; the sparse form has the term ⟨f⟩²_{Q_I} ≈ L^{1/2}χ². On the core the signs ς_1,…,ς_{J−1} are independent for the probability measure w/w(core). So the sum of the J−1 terms has the L²(w) norm ≈ J^{1/2}L^{1/2}χ² for R^{(1)} and ≈ JL^{1/2}χ² for the sparse form. With one of the two functions in the background: JL nodes, each with (JL)^{1/2}χ·2^{k/2}ê_νâ_ν, norm ≤ JLχ. Hence N_2 ≤ C(JLχ+J^{1/2}L^{1/2}χ²) = CJ^{3/2}L, ‖A‖ ≥ cJ²L^{1/2}, [w] ≈ JLχ⁴ = J³L, and J^{1/2}L^{−1/2} = [w]^{1/6} up to logarithms; J² = (J^{3/2})^{4/3}. This agrees with 1/(2m+2) = 1/6 and 1+1/(m+1) = 4/3.

## 5. Does the theorem answer the question of the sheet? What is open?

The question of Lerner and Nazarov ("How much information will be lost on this way?") has no single precise form. The sheet names one missing case as the main reason for the status "partial": all m functions carry weights (item "m-linear operators with weights on all functions": best exponent in Theorem t:mlin(c), all components together, different weights). For one weight (diagonal case p_1 = … = p_m = mp) the claims settle the first item for all m ≥ 2, 1 < p < ∞, n ≥ 2: the exponent is 1/(mp+min(1,p−1)), attained; and the second item for p ≥ 2 and for p < 2, mp ≥ 2+p′: the inequality holds with the exponent 1/(mp+2), resp. 1/(mp+p′), without a logarithm (Claim 4(a)), and with no smaller one. *Still open:* (i) all components together for p < 2 and mp < 2+p′ (for m = 2 this is every p < 2); (ii) different weights for the different functions, which is the natural case of the theory of multiple weights; (iii) the logarithms: the factor (log(e+[w]))^{−1} in Claim 4(c), (log)² in Claim 3, log in Claim 4(b) for p > 2; (iv) other families: one component R_1^{(1)} alone (see 3.5), and for p > 2 families whose kernels vanish at (u,…,u) but not at all points (s_1u,…,s_mu) (then only the lower bound 1/((m+1)p−1) of [SL4] is known). So the sheet can say: the one-weight case is solved for R_1^{(1)},…,R_1^{(m)}, and for all R_j^{(i)} if p ≥ 2. It should not say that the m-linear case is solved.

## 6. Novelty and credit

*Search* (29 December 2026, 15:36–15:40 PT; web search and the full texts of the hits): no paper was found in which the norm of m-linear sparse operators is bounded by the norms of given m-linear operators with a power of the characteristic, or in which such a power is shown to be necessary. Quotations of the text that I compared with the sources: Cao, arXiv:2610.35364, Theorem 1.4 (the qualitative equivalence for products of Banach function spaces; quoted correctly, no dependence of constants is given); Kakaroumpas–Nieraeth, arXiv:2412.15026, Theorem 6.13, Example 6.19 ([w⃗] ≤ C‖T‖² for Σ_iR_1^{(i)}, in the diagonal case [w] ≤ C‖T‖^{2p}; quoted correctly; only the scalar version, Definition 6.14 and Proposition 6.15 there, is relevant here); Li–Moen–Sun, arXiv:1212.1054 (sharp powers of the characteristic).
*To be added to the credits:* A. Meskhi, *Essential norm estimates for multilinear singular and fractional integrals*, Comment. Math. 59 (2019), 81–93, Theorem 3.2: a lower bound of the norm (even of the essential norm) of Σ_iR_1^{(i)} by a two-weight characteristic over neighbouring cubes. This is the first step in (2.7). Papers of 2026 on refined sparse domination (arXiv:2605.25919, 2610.09771, 2611.33783) treat other aspects of the lost information (oscillation of the input), not weights on all functions.
*Own part of the project:* the two decisive ideas (condition (C1) with the same signs on two functions and the kernel (y_1−y_2)_1|…|^{−mn−1}; Hölder's inequality on hidden sets) are, as far as I can tell, new for this question. The kernel (y_i−y_k)_1|…|^{−mn−1} was used in [SL4, Theorem 1] for functions without weight.
