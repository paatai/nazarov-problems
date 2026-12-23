Curated by Paata Ivanisvili

# Deep reading A for N186: C. D. Long, "Stopping-time moments of Bernoulli factories"

22 December 2026. Started 02:05 PT. The verdicts of Parts 1 and 2 were on file at 02:15 PT (first version), before I opened the section "Our progress" of the sheet and the sweep report; Part 3 and the comparison were written afterwards. Final version: 02:20 PT.

**Independence.** I am not a blind reader. In the night of 21–22 December, for the audit of `paper/factory-moments` (version 2), I had already read this preprint and its proofs, and I had seen parts of the sweep notes, a few lines of `catalog/recheck/sweep2_G.md`, and `targets/factory-moments/AUDIT.md`, `constructor_C.md`, `constructor_D.md`. The coordinator was told at 02:05 PT. For this report I read the TeX source again from the first to the last line and derived every step myself. I have not opened the report of the second reader.

**Source.** Hexagon preprint 2612.01357, version 1, dated 11 December 2026, posted 12 December 2026, 13 pages. PDF md5 `13b6742466687d3da21b047ac5db4dd2`; `main.tex` md5 `8c7d18748a7522eb0c2018eb847fc31f` (489 lines). Versions 2 and 3 do not exist (HTTP 404 at 02:05 PT). The record shows no erratum, withdrawal or comment (checked again at 02:17 PT).

## Answers in short

1. **Every proof is complete and correct.** No gap, no false statement. Some steps are very short; I write them out in Part 1.
2. **Theorem 1.1 is a reformulation by duality, not an answer to the question of the source.** It is correct and exact, but it is the separation theorem for the convex compact set of attainable targets, together with the recursion for its support function. The preprint says itself that it "does not give a characterization by intrinsic smoothness". The rest of the preprint is a **partial answer**: necessary conditions of smoothness type, and the proof that two natural criteria of this type fail. The characterization that the source asks for stays open.
3. Contained in the preprint, mostly in a stronger form: items (3)(c), (4), (6)(b), (6)(c), (6)(d) and the fact that (B) is not necessary. Not contained: item (1), the tail bound in (3)(b), the tilt inequality (5), the explicit bounds in (6)(a) and (7). One remark on the sheet is false (C² for α = 1); see Part 3.

# Part 1. The proofs

Notation: T = number of input tosses, R_n(p) = P_p(T > n), v = p(1−p), Δ_n(p) = max{1/n, √(v/n)}, sums over n, m, k run over powers of 2 unless stated otherwise, γ = (q+1)/2 − α > 0.

| Statement | Verdict | What I checked |
|---|---|---|
| Theorem 1.1, finite horizon | VALID | recursion = minimum over all pure rules; separation; also exact computation, see "Tests" |
| Theorem 1.1, infinite horizon, (3), pointwise form | VALID | compactness with uncountably many constraints, termination, equality of the two target bounds |
| Transfer to one fair toss per round | VALID | nesting after rounding, added tail 2^{1−n}, endpoints included |
| Proposition 1.2 | VALID | all moments at each p, no Hölder order, coupling |
| Theorem 2.1 | VALID | likelihood inequality, absorption, circle bound, Taylor remainders, cusp |
| Theorem 2.2 | VALID | both examples, uniform moment, divergence at 0 for every q |
| Proposition 2.3 | VALID | strip identity, Jackson, summation (not in the task) |
| Proposition 2.4 | VALID | uniformity in p at all scales, endpoint estimate for α < 1, passage to the weighted errors |
| Section 2.5 (D1) | VALID | ratio bound, divergence of Σ1/j |
| Lemma 2.6 | VALID | every constant and its dependence; see below |
| Theorem 2.5 | VALID | charges, tree, averaging, order of quantifiers (tree before K) |
| Proposition 2.7 | VALID | interaction of overlapping trees, local version of Lemma 2.6, Baire category |
| Proposition 2.8 | VALID | upper and lower bounds of E_k, moments (not in the task) |

## 1.1. Theorem 1.1

*Finite horizon N.* A pure rule decides 1, decides 0 or continues at each word of length t < N; words of length N stay undecided. A fixed word of length t with k heads has probability p_i^k(1−p_i)^{t−k}, also for p_i ∈ {0,1} with 0⁰ = 1. Since Σ_{t<N} d_t 1_{T>t} = min(T,N)^s, a word that continues costs d_tL_{t,k}(w), a decision costs L_{t,k}(u) or L_{t,k}(v). Backward induction gives (1), and V_{0,0} is the minimum of Σ(u_iA_i+v_iB_i+w_iC_i) over all rules.

*Finite duality.* The vectors (A,B,C) of randomized rules form a polytope 𝒜, because there are finitely many pure rules. 𝒜+[0,∞)^{3l} is closed and convex. If (f, 1−f, b) is not in it, a strictly separating functional has non-negative weights (otherwise it is unbounded below on the orthant) and violates (2). The converse is trivial. So (2) for all u, v, w ≥ 0 and fixed (p_i), N is equivalent to the existence of a randomized rule with A_i ≤ f(p_i), B_i ≤ 1−f(p_i), C_i ≤ b(p_i).

*Necessity.* For an exact factory the decisions before the horizon satisfy these three inequalities. Conditionally on the auxiliary variable the truncated rule is pure, so its vector lies in 𝒜.

*Sufficiency.* A rule is a point of the compact space Ω = Π_words {(x_1,x_0,x_c) ≥ 0, x_1+x_0+x_c = 1}. A mixture of pure rules is of this form: at a word take the conditional probability, given that no decision was taken at a proper prefix of this word; this does not depend on p. For p ∈ D and N ≥ 1 the set of rules with A^N_p ≤ f(p), B^N_p ≤ 1−f(p), C^N_p ≤ b(p) is closed (finitely many coordinates, polynomial dependence). A^N, B^N, C^N increase with N, so finitely many constraints follow from the finite problem with all their biases and the largest horizon. By compactness one rule satisfies all constraints, for all p ∈ D, also if D is uncountable; no regularity of f or b is used. Then E_pT^s = lim C^N_p ≤ b(p) < ∞, hence T < ∞ almost surely, the two output probabilities add up to 1, and they are at most f(p) and 1−f(p); so they are equal to them.

*Formula (3).* For w = 0 the rule that waits has A = B = 0, so V_{0,0} = 0. For w ≠ 0 use homogeneity. With b ≡ 𝓜_s(f) < ∞ inequality (2) holds, so the infimum is attained. *Pointwise form.* If E_pT^s < ∞ on D, take D_j = {p ∈ D : E_pT^s ≤ j}; it is relatively closed because E_pT^s = sup_N C^N_p is a supremum of polynomials in p. Conversely take b(p) = min{j : p ∈ D_j}.

*Fair tosses.* Let α(n,k) be the conditional probability, given k heads in n tosses, that the output 1 has been given by time n. Put a_n(k) = ⌊2ⁿC(n,k)α(n,k)⌋, and b_n(k) in the same way for the output 0. As C(n,k)α(n,k)+C(n,k−1)α(n,k−1) ≤ C(n+1,k)α(n+1,k), the inherited number 2a_n(k)+2a_n(k−1) is an integer that is at most the real number whose integer part is a_{n+1}(k). So the decided words are nested. Each floor loses less than 1, so the tail increases by at most 2·2^{−n}Σ_kp^k(1−p)^{n−k} ≤ 2^{1−n}, for all p ∈ [0,1]. So for the model of the source, (U) is equivalent to 𝓜_α(f) < ∞, and (P) to the pointwise form.

## 1.2. Proposition 1.2

Σ_{j≥3}2^{−j²} < 1, so the mixture exists and f ∈ [1/2,3/4]. Gate j is the interval ½+[¾2^{−j}, (5/4)2^{−j}]. For p = ½ and for p < ½ its distance to p is at least ¾2^{−j}; for p > ½ it tends to p−½ > 0. So the distance is at least 2^{−j−1} for large j, and Hoeffding's inequality gives G_j(p) ≤ 2exp(−2·2^{4j}·2^{−2j−2}) = 2exp(−2^{2j−1}). Since 2^{2j−1} exceeds every fixed multiple of j⁴ for large j, Σa_jG_j(p)n_j^s < ∞ for every s. For the lower bound: with x = x_j^−, x' = x_j^+,
Σa_i(G_iH_i(x')−G_iH_i(x)) = Σa_iG_i(x')(H_i(x')−H_i(x)) + Σa_iH_i(x)(G_i(x')−G_i(x)) ≥ (7/8)a_jG_j(x') − (x'−x)Σa_im_i,
because the H_i are non-decreasing. Here x'−x = 4·2^{−j⁴/2} and a_j = 2^{−j²}, so no Hölder order survives. The coupling bound |f(q)−f(p)| ≤ E_p min(1, T(q−p)/(1−p)) ≤ M^{a/s}((q−p)/(1−p))^a, a = min(1,s), is correct (Jensen, a ≤ s). It uses exactness only on [1/3,2/3].

## 1.3. Theorem 2.1

*Likelihood inequality.* y²/p+(1−y)²/(1−p) = 1+(y−p)²/v, so E_p[1_{T>n}Λ²] = (1+(y−p)²/v)ⁿR_n(z) with the stated z, and Cauchy–Schwarz gives the inequality. With h = y−p, z−p = (2h+(1−2p)h²/v)/(1+h²/v), hence |z−p| ≤ 3|h| if |h| ≤ v. For |h| ≤ AΔ_n(p) and n large the factor is at most e^{A²/2}, and |z−p| ≤ 3AΔ_n(p) ≤ AΔ_{n/16}(p). So M_n ≤ C(R_n(p)M_{n/16})^{1/2}, and the absorption works on finite sums, where all terms are finite.

*Circle bound.* For c_k ≥ 0, |Σc_kz^k(1−z)^{m−k}| ≤ s^mP_m(|z|/s) with s = |z|+|1−z|. For z = p+ξ+iη, |z| ≤ p+ξ+η²/(2(p+ξ)), and the same for 1−z, so s ≤ 1+C_{p,H}/m on the circle of radius ρ_m = 2(1+H)Δ_m(p). The point |z|/s has distance at most 2ρ_m ≤ AΔ_{m/2}(p) from p, because A > 8(1+H). This is the reason for this choice of A. So |P_m| ≤ CM_{m/2} on the disc.

*Summation.* On |x−p| ≤ HΔ_n(p), n ≥ m, the Taylor remainder of degree q is at most CM_{m/2}(m/n)^{(q+1)/2}, because HΔ_n/ρ_m ≤ ½(m/n)^{1/2}. The finitely many remaining blocks and the output by time one are fixed polynomials and give O(n^{−(q+1)/2}). Outputs after time n are at most R_n ≤ M_n. Multiplied by n^α and summed over n ≥ m the middle term gives CΣm^αM_{m/2} < ∞, because γ > 0. *Cusp.* The error on [p−HΔ_n, p+HΔ_n] is |c|(HΔ_n)^{2α}E_q(|t|^{2α};[−1,1]), and n^αΔ_n^{2α} = v^α for large n; the terms do not tend to 0 if 2α ∉ 2ℕ.

## 1.4. Theorem 2.2

*Non-integral α = d+β.* P(K = k) are the coefficients of 1−(1−z)^β, positive with sum 1; P(K > n) = Π_{j≤n}(1−β/j) ≤ exp(−βΣ_{j≤n}1/j) ≤ (n+1)^{−β}; and 1−E(1−p)^K = p^β. The α-moment beyond the gate is at most CΣ_n(n+1)^{α−1}p^d(1−p)ⁿ(n+1)^{−β} = CΣ_n(n+1)^{d−1}p^d(1−p)ⁿ ≤ C(d−1)!. At p = 0, Δ_n = 1/n, the weight on [0,1/n] is at least 2^{−2q−2}, and n^αE_q(p^α;[0,1/n]) = E_q(t^α;[0,1]) > 0.
*Integral α = d.* k ∈ S if and only if k/n ∈ U for n = 4^ℓ, k ≥ 1; the sum is a Riemann sum with the integrable majorant e·e^{−tu}. F(4t) = 4^dF(t) follows from 4U = U. If F is a polynomial on (0,1), it is one on (0,∞) by analyticity, the functional equation leaves only ct^d, and ∫_Ue^{−tu}du = c/t gives 1_U = c almost everywhere, a contradiction. A sequence in Π_q that converges at q+1 points converges in Π_q, so the errors at the scales n = 4^ℓ stay away from 0. The same f works for every q.

## 1.5. Proposition 2.4

This is the step where uniformity matters. I checked all scales separately, with H = 1, A = 32.
- *nv ≥ A² = 1024.* Then |h| ≤ AΔ_n(p) = A(v/n)^{1/2} ≤ v, the factor is at most e^{A²/2}, and the constants in M_n ≤ C(R_n(p)M_{n/16})^{1/2} do not depend on p. For 1 ≤ nv < 1024 there are at most 10 values of n and n^αM_n ≤ K.
- *nv < 1, p ≤ ½.* Then p ≤ 2v < 2/n, Δ_n = 1/n and y ≤ (A+2)/n. On {first head at time i}, i ≤ n, the event T > n is contained in {T > i−1}, which is determined by the auxiliary variable and i−1 zeros. So R_n(y) ≤ R_n(0)+yΣ_{i<n}R_i(0). For α < 1, Σ_nn^{α−1}Σ_{i<n}R_i(0) ≤ CΣ_i(i+1)^{α−1}R_i(0) ≤ CK. For α ≥ 1 the inner sum over n diverges; this is where the restriction to nv ≥ 1 enters, in agreement with Theorem 2.2.
- *Circle |z−p| = 4Δ_m(p), all m, all p ∈ [0,1].* If mv < 64, then Δ_m ≤ 8/m, s ≤ 1+2|z−p| ≤ 1+64/m, and ||z|/s−p| ≤ 3|z−p| = 12Δ_m. If mv ≥ 64, then |z−p| ≤ v/2, both real parts are at least half of p and of 1−p, s ≤ 1+|z−p|²/v = 1+16/m, and ||z|/s−p| ≤ 6Δ_m. In both cases |z|/s lies in the window 32Δ_{m/2}(p). (The preprint does not say this explicitly.) So the bound for b_n holds with constants that depend only on q.
- *Double sum for mv < 2.* By Markov's inequality n^α(m/n)^{(q+1)/2}M_{m/2} ≤ 2^αK(m/n)^γ; the sum over m < 2/v is at most C(nv)^{−γ}, and the sum over nv ≥ 1 converges. Also sup n^αb_n ≤ CK.
- *From b_n to e_n.* For fixed x let j ≤ n be the largest scale with |x−p| ≤ Δ_j(p); it exists because Δ_1 = 1. For j ≤ m < n we have |x−p| > Δ_{2m} ≥ Δ_m/2, and
b_m(|x−p|/Δ_m)^q(Δ_n/|x−p|)^{2q+2} ≤ 2^{q+2}b_m(Δ_n/Δ_m)^{2q+2} ≤ Cb_m(m/n)^{q+1}.
The interval for the scale 2m contains, on one side of p, an interval of length at least Δ_m/4, so the equivalence of norms on Π_q is uniform also near the endpoints. Since q+1 > α, the sum over n converges; coarse scales with mv < 1 are controlled by sup m^αb_m ≤ CK.

## 1.6. Lemma 2.6

w√n_L = 1/L and Aw^{−2α} = 1. In the coordinate θ(x) = log(x/(1−x)), 4 ≤ θ' ≤ 4.5 on [1/3,2/3].
1. *A point with large survival.* By the uniform circle bound the block at m contributes an error at most CKm^{−α}(w√m)^{q+1} on [z−w,z+w]. The sum over m ≤ n_L is at most CKw^{q+1}n_L^γ = CKAr^{−γ}. The output by time one is affine and q ≥ 1. As E_q(½+b;[z−w,z+w]) = AE_q(ψ;[−1,1]) and 0 ≤ f−P ≤ R_{n_L}, some u has R_{n_L}(u) ≥ c_0A with c_0 = ½E_q(ψ), if L ≥ L_0(K).
2. *Upper bound at time n_0.* x^k(1−x)^{n−k} = e^{kθ−nB(θ)}, so e^{n_0B}R_{n_0} is log-convex in θ. Interpolation between the two witnesses p_0^±, at distance at most 2.5n_0^{−1/2} from each other, costs a factor at most exp(n_0·(1/8)·(1/4)·6.25/n_0). So R_{n_0}(u) ≤ CLA, unless one of the witnesses already gives the claim.
3. *Entropy.* Q = P_0(·|T > n_L), so D(Q‖P_0) = log(R_{n_0}(u)/R_{n_L}(u)) ≤ log(CL/c_0). Under P_0 the tosses after n_0 are fresh. The chain rule gives Ση_j ≤ log(CL/c_0).
4. *Two-sided likelihood.* λ_± = ±D/√n_j+O(1/(D√n_j)); the error comes from the radius 1/(4D√n_j) and from |θ(u)−θ(z)| ≤ 5/(L√n_j). n_j(B(θ_u+λ)−B(θ_u)−uλ) ≤ v(D²+2+D^{−2})/2+O(D³/√n_j), and D³/√n_0 ≤ D³/L → 0. For the sign that matches S_j, λS_j ≥ a|S_j|/√n_j with a = D−1/D. As |S_j| ≥ σ_jS_j ≥ σ_j(S_j−S_{j−1}) for σ_j = sign S_{j−1}, the past can be discarded.
5. *First and second moment.* log E(Y_j|past) = ½v((1−1/r)a²−D²)+o(1) = −½v(2−D^{−2})+o(1). The second moment is at most exp(a²/2) ≤ e^{2D²} = L^{1/32}. Truncation at L^{1/4} costs L^{1/32−1/4}.
6. *Change of measure.* By Pinsker's inequality, Jensen's inequality and Cauchy–Schwarz, Σ_jE_QY_j ≥ c_2L − L^{1/4}(LΣη_j/2)^{1/2} = c_2L − O(L^{3/4}(log L)^{1/2}).
7. R_{n_j}(p_j^±) = E_u[1_{T>n_j}Λ_j^±] ≥ R_{n_L}(u)E_QΛ_j^±. So the sum is at least c_0A·c_1c_3L. The constant c depends on ψ and q only; K enters only through "L large".

## 1.7. Theorem 2.5

*Charge (\*).* e_n(b;p) ≤ A always; e_n(b;p) ≤ CA(w√n)^{−(q+1)} by the Taylor polynomial at p, because the weight exponent 2q+2 is at least q+1; and for |p−z| ≥ 2w the zero polynomial gives CA(1+√n|p−z|)^{−(2q+2)}. The three sums are geometric because 0 < 2α < q+1.

*Tree.* An_j^α = r^{−(L+1−j)α} is independent of n_0. So the charges are fixed before n_0 is chosen, all are positive, and the depth is bounded for fixed L. A_node = (r^{L+1}n_0)^{−α} can be made as small as needed after the host has been fixed, so Σ A_node|I_node|^{−2α} < 1 can be reached. The host is an interval in x and z is its midpoint, so |p−z| ≥ |I_node|/2 for p outside. The hosts that contain p form a chain; every active host of the chain except the last one contributes at most a constant times the charge of the edge used, the last one at most a constant. So the condition holds with a constant that does not depend on L. Countable subadditivity of e_n holds because the minimizing polynomials converge absolutely in the finite-dimensional space Π_q.

*Contradiction.* For an active node, the expected value of n_j^αR_{n_j}(p) over the random edge is (1/Z)Σ_{j,±}E[R_{n_j}(p_j^±)], where p_j^± is a random terminal point below the child (j,±). Lemma 2.6 holds for every choice of these points, so this is at least cLA/Z. The expected charge is 2A(1+LD^{−2α})/Z. The quotient is at least c'D^{2α}, since LD^{−2α} → ∞. Summation over the tree gives E Σ n_j^αR_{n_j}(p) ≥ c'D^{2α}, because every path has charge at least 1. The times on a path are different powers of 2, so the left side is at most C_αK. *Quantifiers:* f contains trees for an unbounded sequence of L and is fixed before the factory and K are given; L is then chosen depending on K. This is correct.

## 1.8. Proposition 2.7

For a node of tree i with height a_iA the three contributions to the error on its central interval are: its own bump, c_ψa_iA; the earlier trees, a fixed smooth function when n_0 of the node is chosen, C_iw^{q+1} = o(w^{2α}); the later trees, of sup norm at most Σ_{k>i}2^{i−k}c_ψa_iA/4. So E_q(f; central interval) ≥ ½c_ψa_iA. If the moment is at most K_V on an open interval V, then for m ≥ m_V the windows lie in V, and the blocks with m < m_V are polynomials of bounded degree that are bounded by 1, with remainder C_Vw^{q+1} ≤ C_VAr_i^{−γ}, because w^{−2} = N ≥ r_i. As r_i^{−γ} = o(a_i), R_{n_L}(u) ≥ ¼c_ψa_iA for large i. Steps 2–7 of Lemma 2.6 are homogeneous in A. The comparison along the tree gives C_αK_V ≥ c'a_iD_i^{2α} → ∞ along the infinitely many trees in a basis interval inside V, a contradiction. The set {p ∈ [1/3,2/3] : E_p(1+T)^α ≤ j} is closed by lower semicontinuity and has empty interior, so the set of finite moment is of first category. In particular the local condition does not imply (P).

## 1.9. The other statements

*Proposition 2.3.* |cos²(θ/2)|+|sin²(θ/2)| = cosh(Im θ), so |G_m| ≤ e^{1/2}B_m in the strip |Im θ| ≤ m^{−1/2}, and ||G_m^{(s)}|| ≤ s!e^{1/2}m^{s/2}B_m. Jackson's inequality and Σ_kk^{2α}min{1,(√m/k)^s} ≤ Cm^α for s > 2α give the claim.
*Section 2.5.* (m_j/n_j)^{−M/2} ≤ Cj^{−M/(2α)} is summable for M > 2α, and (n_j/m_j)^α ≥ 2^{−α}/j is not. The argument of Theorem 2.1 uses only non-negative coefficients and monotonicity in m.
*Proposition 2.8.* The intervals of radius 2δ_j about z_j are disjoint: 0.0533 < 0.0732 in units of 2^{−j/2}. The pilot fails to exclude a distant point with probability at most 2e^{−j²/2048}. F_j(z_j+t2^{−j}) → Φ(2t), which is not a polynomial. The other terms have s-th derivatives bounded by ΣC_s2^{sℓ}e^{−ℓ²/2048}. The lower bound for E_k follows from Taylor's theorem at the scale 2^{j−h}. All correct, for all α > 0.

## 1.10. Cited theorems

- Hoeffding 1963, Theorem 1, (2.3): opened; used with the correct constant.
- Fractional powers (cited from a paper on power series factories): not needed as a citation; the proof above is self-contained.
- Chain rule for relative entropy and Pinsker's inequality (textbook; not opened): used on finite spaces, with natural logarithms and total variation = half of the ℓ¹-distance, for which TV ≤ (D/2)^{1/2} is the correct form.
- Periodic Jackson inequality for functions with s derivatives, and the interior Bernstein inequality (textbook of DeVore and Lorentz; not opened): standard, hypotheses satisfied. They are used only in Propositions 2.3 and 2.8.
- Theorem A of the manuscript of 8 December is used only for the converse in Proposition 2.3.
- No formalization and no computation is used in the proofs.

## 1.11. The weakest points, and why they hold

1. *Lemma 2.6, step 6.* The change from fresh tosses to the law conditioned on survival costs the truncation level L^{1/4} times a total variation distance, summed over j. This has to be o(L). It is: the sum is O(L^{3/4}(log L)^{1/2}). This is why D has to be as small as (1/8)(log L)^{1/2}; D² ≤ c log L with small c is needed for the second moment.
2. *Lemma 2.6 for arbitrary witness points.* The averaging over descendants needs the lemma for every tuple. The proof uses only |λ_± ∓ D/√n_j| ≤ 1/(D√n_j), which holds on the whole witness intervals.
3. *Theorem 2.5, the bound independent of L.* The path sum of the charges is at most 1 plus one more charge, and the constant in (\*) does not depend on L.
4. *Proposition 2.4 near the endpoints.* The window for |z|/s and the equivalence of norms have to be uniform in p; see 1.5.
5. *Theorem 1.1, passage to the infinite horizon.* A limit of factories could lose mass at infinity. It does not, because b(p) < ∞ forces termination; for infinite budgets the statement would fail. Example: b ≡ ∞. Then only the tests with w = 0 remain, they are trivial because V_{0,0} = 0, and every f passes them; but a discontinuous f has no exact factory (f and 1−f are suprema of polynomials, hence lower semicontinuous).

## 1.12. Attempts to refute

- *Theorem 2.5 against Proposition 2.4 (α < 1):* the first says that the local condition is not sufficient, the second that it is necessary. No conflict.
- *Theorem 2.1 for polynomials:* for 2α ∈ 2ℕ the cusp is a polynomial and has a bounded factory; the obstruction vanishes because E_q(|t|^{2α}) = 0 for q ≥ 2α. Correct.
- *Theorem 2.2 for α < 1:* p^α needs no gate, and the local condition at 0 fails for g = p^α. If (U) held, Proposition 2.4 would be violated. The factory "at least one head among K tosses" has E_pT^α of order Σn^{α−1}(1−p)ⁿn^{−α} ~ log(1/p), so (U) fails by a logarithm. Consistent.
- *Theorem 1.1 with b(p) unbounded:* the target of Proposition 1.2 has a finite budget at every p, but 𝓜_s(f) = ∞ for all s. Consistent.
- *Single bump:* a target with one tree of parameter L has local sum O(1) and moment at least cD^{2α} ~ (log L)^α, while 1/w ≥ L^{L+1}. The gain is only a power of log log(1/w), so there is no conflict with the sufficient conditions for smooth targets. The order is also the right one: for a bump of width w an explicit construction has the cost (w/δ)^{2α}(log log(δ/w))^α at distance δ (Proposition 7.9 of `paper/factory-moments`, version 2).

## 1.13. Places where the text is too short

None of these is a gap; the missing lines are given above. (a) Theorem 1.1: a mixture of pure rules is a point of the product space, and the constraints for uncountably many p. (b) Proposition 2.4: the location of |z|/s for A = 32, for mv < 64 and for mv ≥ 64, and the uniform equivalence of norms near the endpoints. (c) Theorem 2.5: countable subadditivity of e_n. (d) Proposition 2.7: comparison of C_Vw^{q+1} with Ar_i^{−γ}.

## Tests

Own programs, one process. (a) Recursion (1) equals the minimum over all pure rules: exact rational arithmetic, 12 random tests, N ≤ 4 (15131 pure rules), biases 0 and 1 included. (b) Linear programs for the least max_iE_{p_i}min(T,N)^s with N ≤ 14 and up to 7 biases: the optimum equals the expression in (3) at the dual weights up to 3·10^{−13}. (c) The likelihood inequality, the formula for z, |z−p| ≤ 3|h|, the circle bounds of 1.5 for all p and m, and the strip identity: 2000 random tests each, no violation.

# Part 2. What the source asks, and whether Theorem 1.1 answers it

**The question** (Holtz, Nazarov, Peres, arXiv:0808.1936v3, Section 7, last paragraph): "it is natural to ask which functions f can be simulated with a finite α moment, i.e., when is there a simulation algorithm for an f(p)-coin such that the number N of tosses of p-coins and fair coins it uses satisfies E_p(N^α) < ∞. We suspect that the precise criterion should involve the Besov smoothness of f, with proper attention to boundary effects."

**Theorem 1.1** (quoted): "For any finite-valued b: D → [0,∞), one exact randomized factory has E_pT^s ≤ b(p) for all p ∈ D if and only if every such test satisfies V_{0,0} ≤ Σ_i[u_if(p_i)+v_i(1−f(p_i))+w_ib(p_i)]."

**Match, point by point.**

| Source | Theorem 1.1 | Comparison |
|---|---|---|
| f: [0,1] → (0,1) | f: D → [0,1], any D ≠ ∅ | more general |
| N counts rounds with one p-toss and one fair toss | T counts p-tosses, free randomness | finiteness of moments is the same, for (P) and for (U), endpoints included (1.1 above) |
| any α > 0 | any s > 0 | same |
| finite moment, uniformity not specified | any finite budget b(p) | covers (P) and (U) |
| "which functions f", "the precise criterion", expected in terms of Besov smoothness | inequalities between values of f, with constants V_{0,0} that are values of optimal stopping problems | **not of the kind asked for** |

**What it says.** Fix s and K, and let 𝓕_K be the set of targets f: D → [0,1] that have a factory with sup_pE_pT^s ≤ K. Randomization shows that 𝓕_K is convex, and compactness of the space of rules shows that it is closed for pointwise convergence. A closed convex set in the product space R^D is the intersection of the closed half-spaces that contain it, and each half-space involves finitely many points p_i. This is Theorem 1.1, once the support function of 𝓕_K is written, with multipliers w for the moment constraint, as the supremum of V_{0,0} − KΣw_i, where V_{0,0} is the value of a finite optimal stopping problem. The proof uses convexity, compactness, separation in finite dimension and dynamic programming, and nothing else. The preprint notes that the theorem holds for every increasing unbounded cost. It holds as well for dice, for any family of laws on a finite alphabet, and for any set D. No property of polynomials, of the scale Δ_n or of the smoothness of f enters.

**Why this is not the criterion asked for.**
1. *The source starts from an equivalent form.* Its Result 3 (due to Nacu and Peres) says that a factory with tails P_p(N > n) = h_n(p)−g_n(p) exists if and only if there are polynomials g_n ≤ f ≤ h_n with conditions on their Bernstein coefficients. The authors write: "This result reduces the original simulation question to a problem in approximation theory, which we address in this paper." With the moment condition this is an infinite system of linear inequalities for the coefficients. Theorem 1.1 is the dual form of the same system. The source had the primal form and still asked for "the precise criterion".
2. *The model of an answer* is Theorem 8 of the source: P_p(N > n) = O(Δ_n(p)^β) if and only if f ∈ C^β[0,1]. There the left side is replaced by a condition on f that does not mention algorithms, stopping or optimization over them. In Theorem 1.1 the number V_{0,0} is the value of an optimization over all stopping rules.
3. *It does not decide examples.* The preprint never uses (2) or (3) to show that a given f has, or does not have, a finite moment. All results of its Section 2 are proved directly from the tails R_n. To prove 𝓜_α(f) < ∞ from (3) one has to bound V_{0,0} for all tests, that is, to give a good rule for every test; this is the original problem. One violated test disproves only one value of K.
4. *For the pointwise version (P)* the theorem says "there is a function b: [0,1] → [0,∞) such that all tests hold". This is an existence statement over an arbitrary function b, of the same kind as "there is a factory".
5. *The author says so:* "It does not give a characterization by intrinsic smoothness", and "This is a characterization by inequalities on target values. It need not yield a terminating membership algorithm."

**What speaks for the other view.** The theorem is an exact "if and only if", it gives a finite certificate for every violated budget, and it shows that the least uniform moment is attained. Read literally, "which functions" is answered by "those with 𝓜_α(f) < ∞". I do not follow this reading, because then Result 3 of the source would already be an answer to the source's own question.

**Verdict as a referee.** Theorem 1.1: **reformulation** (correct, useful, of a classical type in sequential decision theory). The preprint as a whole: **partial answer**. Its contributions towards the question are:
- (P) at one point p ∈ (0,1) forces a summable bound for local polynomial approximation at p, for every α > 0 (Theorem 2.1);
- (U) forces it uniformly, away from the endpoints for every α, and on [0,1] for α < 1 (Proposition 2.4);
- this condition is not necessary at the endpoints for α ≥ 1 (Theorem 2.2) and not sufficient for any α, neither for (U) nor for (P) (Theorem 2.5, Proposition 2.7);
- the Besov-type condition Σk^{2α−1}E_k(f) < ∞ is equivalent to the stronger requirement Σn^{α−1}sup_pP_p(N > n) < ∞ (Proposition 2.3 with the sufficiency proved elsewhere).

**What stays open:** a characterization of (U), or of (P), by a condition on the smoothness or on approximation numbers of f, with the boundary taken into account. This is the question of the source. The preprint restricts the possible answers. For (P), the target of Proposition 1.2 satisfies (P) for all α and is not Hölder continuous of any order near ½, so the constants in a criterion for (P) cannot be locally uniform in p; and by Proposition 2.7 even uniformly bounded local sums do not suffice.

# Part 3. Statements on our sheet that are contained in the preprint

Sheet: md5 `e0ca29f84fca982929d37127f02e56f3`. (B), (L), (P), (U) and the item numbers are those of the sheet.

| Sheet | In the preprint? | Where, and differences |
|---|---|---|
| Section "Previous results": dual characterization | **yes** | Theorem 1.1; same content, with truncated rules and a recursion for the minimum. The description on the sheet is correct |
| "Previous results": (P) for all α does not imply (U) for any α | **yes** | Proposition 1.2; quoted correctly |
| (1) (B) ⇒ (U), explicit uniform tail | **no** | only cited (for the converse in Proposition 2.3). The preprint adds the converse: (B) holds if and only if some factory has Σn^{α−1}sup_pP_p(N > n) < ∞ |
| (2) (B) is not necessary for (U), all α > 0 | **yes, for another function** | Proposition 2.8, f_1: (U) and E_k ≍ k^{−2α}. The function f_ε and the localized sandwich are not there |
| (3)(a) E_k ≍ k^{−2α} for the cusp | only for the one-sided cusp | Proposition 2.8; standard |
| (3)(b) P_{1/2}(N > 2^J) ≥ c'2^{−Jα} for every J | **no** | the consequence E_{1/2}N^α = ∞ is contained, without the hypothesis on the tails (Theorem 2.1) |
| (3)(c) the cusp fails (U), α < 1 | **yes, stronger** | Theorem 2.1: fails (P), all α > 0 with 2α ∉ 2ℕ |
| (4) no characterization by (E_k), α < 1 | **yes, stronger** | Proposition 2.8: every α > 0, with E_k(f_0) ≤ E_k(f_1) for all k ≥ 0 |
| (B) ⇒ (L); (L) for f_ε | no | |
| (L) fails for the cusp | implicitly | last lines of the proof of Theorem 2.1 |
| (i) (U) does not imply (L), α ≥ 1 | **yes** | Theorem 2.2, credited. The algorithm on the sheet is the one of the preprint, since P(K = j given K ≥ j) = β/j |
| (ii) (L) does not imply (U) | **yes** | Theorem 2.5, credited |
| (U) ⇒ (L) on [0,1], α < 1 | **yes** | Proposition 2.4, credited |
| (5) tilt inequality and the bound for e(f;x_0;σ) | **no** | the preprint compares biases by Cauchy–Schwarz for the tails R_n, not for the output probabilities |
| (6)(a) Σ2^{jα}e(f;x_0;2^{−j/2}) ≤ C_α(1+E_{x_0}N^α) | finiteness yes, bound no | finiteness follows from Theorem 2.1 with q = 1 and the last step of the proof of Proposition 2.4. A bound for one point with a constant independent of x_0 is not stated |
| (6)(b) even cusp and kink fail (P), α < 1 | **yes, stronger** | Theorem 2.1, all α with 2α ∉ 2ℕ |
| (6)(b) odd cusp | immediate consequence | Theorem 2.1, because E_q(\|t\|^{2α}sgn t;[−1,1]) > 0 |
| (6)(c) (4) for (P) | **yes, stronger** | Proposition 2.8, every α > 0 |
| (6)(d) (L) is necessary on compact subintervals, α < 1; one-point version | **yes, stronger** | Proposition 2.4, every α > 0. One point: Theorem 2.1 and the last step of the proof of Proposition 2.4 |
| (7) \|Φ(θ+v)+Φ(θ−v)−2Φ(θ)\| ≤ v²E_xN/4 | **no** | |
| (7) sup_pE_pN < ∞ ⇒ C^{1,1} on compact subintervals | consequence, not stated | Proposition 2.4 with α = 1, q = 2: nb_n ≤ CK, and the quadratic coefficients of the best local polynomials change by at most Cnb_n per scale, so they stay bounded by CK and \|Δ_h²f\| ≤ CKh² |

**In the preprint, but not on the sheet:** (L) does not imply (P) (Proposition 2.7); for α ≥ 1, (U) still implies (L) on compact subintervals (Proposition 2.4); the converse for the supremum inside the sum (Proposition 2.3).

**Corrections that the sheet needs.**
1. *Paragraph "Credit" of the second pass: "and $C^2$ instead of $C^{1,1}$" is false.* The preprint does not claim it, and for α = 1 condition (U) does not imply f ∈ C²(0,1). Item (2) of the sheet with α = 1 is a counterexample: f_ε''(ξ_j+2^{−j}t) = εψ''(t) for all j, while f_ε''(½) = 0, because |f_ε'(x)| ≤ C|x−½|² near ½. (Also Proposition 2.8 with α = 1: E_k(f_1) ≍ k^{−2}; f_1 is smooth away from ½, so f_1 ∈ C²(0,1) would give E_k(f_1) = o(k^{−2}).) The remark seems to come from `targets/factory-moments/audit_hostile_B.md`, line 345, which says that Proposition 2.4 "implies" C²(0,1); it does not, because bounded sums need not have uniformly small tails. What follows from Theorem 2.1 with α = 1, q = 2 is: *at every p ∈ (0,1) with E_pN < ∞, f has a second-order Taylor expansion with error o(|y−p|²)*. (The best quadratic polynomials at consecutive scales differ by at most 2b_n, and Σnb_n < ∞.)
2. *Head of the sheet: "which claims a full solution".* The preprint does not claim this. It says that Theorem 1.1 "does not give a characterization by intrinsic smoothness".
3. *"What remains true":* add that (U) implies (L) on compact subintervals for every α > 0, and that (L) does not imply (P).

# Provenance and reception

One named author. The record says that the text is primarily machine-generated, that the author checked and understood the statements and results but not every step of the proofs, and that independent review of the proofs is pending (automated assistance disclosed by the author). Not refereed. The preprint answers questions of the manuscript of 8 December 2026 of this project and cites it. I found no objection, no published check and no later version (web search 02:16 PT). An encyclopedia page reports Theorem 1.1 and Proposition 1.2 without comment. The online list of open questions on Bernoulli factories, in its version of 16 December 2026, still lists the question and does not mention the preprint.

# Comparison with the earlier check

I opened the block on N186 in `sweep2_G.md` after the verdicts were on file (see also "Independence"). It comes to the same conclusions: Theorems 1.1, 2.1, 2.2, 2.5 and Proposition 2.4 correct, Theorem 1.1 a dual description that also follows from Le Cam's theorem of 1955, an intrinsic criterion open. Differences: Propositions 1.2, 2.3, 2.7, 2.8 and Section 2.5 are checked here and not there. The sweep proves that (U) with an integer α = k gives f^{(2k−1)} locally Lipschitz; this agrees with correction 1.

# Proposal for the sheet

**Status:** PARTIALLY SOLVED (preprint, not refereed), if the second reader also finds no gap. Not "solved": the characterization by smoothness is open.

```latex
\item \emph{Preprint of C.~D.~Long, 12~December 2026} \cite{Lon} (not refereed, automated assistance disclosed by the author; all proofs read line
by line in this project). Theorem~1.1: a factory with $\E_pN^\alpha\le b(p)$ exists if and only if certain linear inequalities between finitely many
values of $f$ hold (free randomness; for finiteness of moments the count of fair tosses does not matter). This is the dual form of the reformulation
above; the constants are values of optimal stopping problems, and it is not a condition on the smoothness of $f$. Smoothness: if $\E_pN^\alpha<\infty$
at one $p\in(0,1)$ and $q+1>2\alpha$, then $\sum_n n^\alpha E_q(f;[p-H\Delta_n(p),p+H\Delta_n(p)])<\infty$ over $n=2^\ell$ (Theorem~2.1); (U) implies
(L) on compact subintervals of $(0,1)$ for all $\alpha$, and on $[0,1]$ for $\alpha<1$ (Proposition~2.4), but not on $[0,1]$ for $\alpha\ge1$
(Theorem~2.2); (L) implies neither (U) nor (P) (Theorem~2.5, Proposition~2.7). A characterization of (U) or (P) by the smoothness of $f$ is open.
```

Bibliography entry (unchanged): C. D. Long, *Stopping-time moments of Bernoulli factories*, Hexagon preprint 2612.01357v1 (12 December 2026), https://hexagonmath.org/abs/2612.01357v1; not refereed; automated assistance disclosed by the author.
