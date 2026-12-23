Curated by Paata Ivanisvili

# constructor_A — N213 for p > 2: an expected-degree inequality, a new class with linear rate, and a sign-free reduction of the conjecture

Problem: N213 (heat smoothing conjecture of Mendel and Naor, real functions), exponents p > 2; lead 11 of the literature sweep of 21 December 2026. Times (PT, Tuesday 22 December 2026): started 00:25, first draft 01:52, extended and rewritten 02:00–03:30; the final time is in `MAIN_READY.txt`.

**STATUS: OBSTRUCTION / PARTIAL. The conjecture is neither proved nor disproved for any p > 2.** What is proved:
- **Theorem E** (main tool): if f has no terms of degree less than d and H = sgn(f)|f|^{p/2}, then E HNH + 𝔇_{2/p}(|H|) ≥ d E H², where 𝔇_s(R) = Σ_jdist(R,R^s𝒫_j)² is the "expected degree" of R in the spaces of polynomials with the weight R^s.
 Hence the conjecture for p follows from **one inequality about nonnegative functions**: (ED) 𝔇_{2/p}(R) ≤ C·E RNR.
- **Theorem F** (new class): the linear rate holds, with an explicit constant, for all tails f whose modulus is a product function ∏u_i(x_i), with arbitrary signs, and more generally for tails whose modulus is a product on the leaves of a decision tree of depth ≤ δd, δ < 2/3.
- **Theorem C**: the route proposed in lead 11 (K-closedness of tails in (L²,L^∞), uniformly in n and d) is impossible; the constant grows at least like e^{(d−1)/64}.
- Theorems A, B, D: an equivalent statement on powers of low-degree functions; the rate for tails with flat modulus; a second, weaker sign-free lemma.
Numerically (ED) holds with C = 1 in all tests; C = 1 would give the rate d/2 for E HNH, for all p > 2. Known before: rate c_pd/log²d for all tails, and no rate above (2/p + o(1))d ([Cor26], unrefereed, December 2026).

---------------------------------------------------------------------------------------------------------------------------

## 1. Claims

**Notation.** Ω_n = {−1,1}^n, uniform probability, real functions, w_S = ∏_{i∈S}x_i, Nw_S = |S|w_S, T_d = {f : f̂(S) = 0 for |S| < d}, 𝒫_m = {f : f̂(S) = 0 for |S| > m}, ‖f‖_p = (E|f|^p)^{1/p}; u_{≤m}, u_{>m} are the parts of u of degree ≤ m, > m; x^{(i)} is x with the sign of x_i changed.
2 < p < ∞, q = p/(p−1), b = 2/q = 2 − 2/p ∈ (1,2), M_β(t) = sgn(t)|t|^β. For f we write H = M_{p/2}(f); so E H² = E|f|^p.
For R ≥ 0 and 0 < s ≤ 1: R^s𝒫_j = {R^sG : G ∈ 𝒫_j}, 𝔇_s(R) = Σ_{j=0}^{n−1}dist(R,R^s𝒫_j)² (distances in L²(Ω_n); R^s = 0 where R = 0), and 𝔇_0(R) = Σ_j‖R_{>j}‖_2² = E RNR.
A decision tree T has leaves ω (disjoint subcubes covering Ω_n) and depth = largest number of queries. θ_T(f) = (E|f|^p)^{−1}Σ_ω(E1_ω|f|^{1+p/2})²/(E1_ωf²) ∈ (0,1] (leaves with f = 0 omitted); θ_T(f) = 1 iff |f| has at most one nonzero value on each leaf.

Properties of p (open):
(HS_p) E|f|^{p−2}f·Nf ≥ c d E|f|^p for all n ≥ d ≥ 1, f ∈ T_d, with some c = c(p) > 0. (By differentiation in t this is ‖e^{−tN}f‖_p ≤ e^{−cdt}‖f‖_p on T_d, form (C1) on the sheet; equivalent to the conjecture.)
(ED_s) 𝔇_s(R) ≤ C·E RNR for all n and all R ≥ 0 on Ω_n.
(ML_p) There are C ≥ 1, c > 0: for all n, k ≥ 1, W ≥ 0 with E W^{p/2} = 1, E W^{p/4}N(W^{p/4}) ≤ k there is G ∈ 𝒫_{Ck} with E WG² ≤ 1, E W^{(p+2)/4}G ≥ c.
(P_p) For every η > 0 there is C: dist_{L^q}(M_b(g),𝒫_{Ck}) ≤ η for all n, k ≥ 1, g ∈ 𝒫_k, ‖g‖_2 ≤ 1.

> **Theorem E.** If f ∈ T_d, then E HNH + 𝔇_{2/p}(|H|) ≥ d·E H². Hence (ED_{2/p}) with constant C implies (HS_p) with c = 4(p−1)/(p²(1+C)).
>
> **Theorem F.** Let f ∈ T_d, f ≠ 0, let T be a tree of depth ≤ δd, 0 ≤ δ < 2/3, and suppose that on every leaf |f| is a product of nonnegative functions of the single free coordinates. Then E|f|^{p−2}f·Nf ≥ (2(p−1)/(p²−2p+2))(1 − 3δ/2)·d·E|f|^p. For δ = 0: this holds with 1 − 3δ/2 = 1 for all f ∈ T_d with |f(x)| = ∏u_i(x_i).
>
> **Theorem B.** If f ∈ T_d, f ≠ 0, depth of T ≤ δd, 0 ≤ δ < 1: E|f|^{p−2}f·Nf ≥ (4(p−1)/p²)((1−δ)θ_T(f) − δ/2)·d·E|f|^p.
>
> **Theorem A.** (HS_p) ⟺ (P_p) ⟺ (P_p) for the single value η = 1/4.
>
> **Theorem D.** (ED_{2/p}) ⟹ (ML_p) ⟹ (HS_p).
>
> **Theorem C.** If Λ_d is the K-closedness constant of (T_d∩L²,T_d∩L^∞) in (L²,L^∞), uniformly in n, then 1 + 2Λ_d ≥ ½e^{(d−1)/64}.
>
> **Proposition G.** Let a ≥ 5, g entire of exponential type ≤ λ, g(0) = 1, |g| ≤ 1 on ℝ, |g(x)| ≤ e^{−a|x|} for 1/a ≤ |x| ≤ a. Then λ ≥ (a log a)/5.

In each lower bound for E|f|^{p−2}f·Nf the same bound holds for ‖Nf‖_p/‖f‖_p, by Hölder's inequality E|f|^{p−2}f·Nf ≤ ‖f‖_p^{p−1}‖Nf‖_p.

## 2. Claim ledger

| # | Claim | Tag |
|---|---|---|
| E | expected-degree inequality; (ED_{2/p}) ⟹ (HS_p) | [proved] |
| F | linear rate for product moduli on the leaves of a shallow tree | [proved] |
| B | linear rate for flat moduli on the leaves of a shallow tree | [proved] |
| A | (HS_p) ⟺ (P_p) | [proved]; (P_p) ⟹ (HS_p) follows the argument of [Cor26, Section 4] |
| D | (ED) ⟹ (ML_p) ⟹ (HS_p) | [proved] |
| C, G | K-closedness fails; the log in Proposition G | [proved] |
| (ED_s), (M) with C = 1 | §9 | [numerical]; open |
| (HS_p), (P_p), (ML_p) | | open |
| level by level version of (ED), arbitrary weights | false, §9 | [proved] / [numerical] |

---------------------------------------------------------------------------------------------------------------------------

## 3. Preliminaries

(3.1) E uNv = ¼Σ_iE(u(x) − u(x^{(i)}))(v(x) − v(x^{(i)})), and E uNu = Σ_{j≥0}‖u_{>j}‖_2² ≥ m‖u_{≥m}‖_2². (N = Σ_iD_i, D_iu = ½(u − u(x^{(i)})) an orthogonal projection; |S| = Σ_{j≥0}1_{|S|>j}.) As ||s| − |t|| ≤ |s − t|: E|H|N|H| ≤ E HNH.

(3.2) *(two points)* (M_{p−1}(s) − M_{p−1}(t))(s − t) ≥ (4(p−1)/p²)(M_{p/2}(s) − M_{p/2}(t))²: for s > t the right bracket is ∫_t^s(p/2)|r|^{p/2−1}dr, and by Cauchy–Schwarz its square is ≤ (s − t)(p²/4)∫_t^s|r|^{p−2}dr = (p²/(4(p−1)))(s − t)(M_{p−1}(s) − M_{p−1}(t)).

(3.3) Hence E|f|^{p−2}f·Nf ≥ (4(p−1)/p²)E HNH. Also Hf = |f|^{1+p/2} and M_b(H) = M_{p−1}(f) (as pb/2 = p − 1).

(3.4) If ‖u‖_2, ‖v‖_2 ≤ 1 (on any probability space), then ‖M_b(u) − M_b(v)‖_q ≤ 4‖u − v‖_2: |M_b(s) − M_b(t)| ≤ b|s − t|(|s| + |t|)^{b−1}, and Hölder with 1/q = 1/2 + (b−1)/2 gives the bound b‖u − v‖_2‖|u| + |v|‖_2^{b−1} ≤ 2·2^{b−1}‖u − v‖_2.

(3.5) If f ∈ T_d, d ≥ 1, ‖f‖_p = 1, then E HNH ≥ 1/16: as E f = 0, 1 = E M_{p−1}(f)f = E(M_b(H) − M_b(E H))f ≤ 4‖H − E H‖_2 ≤ 4(E HNH)^{1/2}.

(3.6) If f ∈ T_d and G has degree at most m < d, then fG ∈ T_{d−m}, because w_Sw_U = w_{SΔU}, |SΔU| ≥ |S| − |U|.

## 4. Theorem E

Put s = 2/p, R = |H|, σ = 1 where f ≥ 0, σ = −1 where f < 0. Then f = σR^s and H = σR. Let 0 ≤ j ≤ d − 1. By (3.6) f𝒫_j ⊂ T_{d−j}, and T_{d−j} is orthogonal to 𝒫_{d−1−j}. So the squared norms of the projections of H onto f𝒫_j and onto 𝒫_{d−1−j} add up to at most ‖H‖_2².
Multiplication by σ is an isometry of L² that maps R^s𝒫_j onto f𝒫_j and R to H; so the squared norm of the first projection is ‖H‖_2² − dist(R,R^s𝒫_j)². The second one is ‖H‖_2² − ‖H_{>d−1−j}‖_2². Therefore
 dist(R,R^s𝒫_j)² + ‖H_{>d−1−j}‖_2² ≥ ‖H‖_2²,  0 ≤ j ≤ d − 1.   (4.1)
Sum over j and use (3.1): 𝔇_s(R) + E HNH ≥ d‖H‖_2². If 𝔇_s(R) ≤ C·E RNR ≤ C·E HNH, then E HNH ≥ (d/(1+C))E|f|^p, and (3.3) gives the second claim. ∎

## 5. Theorem F

**Lemma 5.1.** Let 0 < s ≤ 1. (a) For n = 1: 𝔇_s(R) ≤ (1−s)²E RNR. (b) If R(x) = ∏R_i(x_i) with R_i > 0, then 𝔇_s(R) = Σ_i𝔇_s(R_i)∏_{l≠i}E R_l², and so 𝔇_s(R) ≤ (1−s)²E RNR. (c) Let ω be a subcube given by m fixed coordinates, R = 0 outside ω, and R_ω the restriction of R to ω, a function on Ω_{n−m}. Then 𝔇_s(R) = 2^{−m}𝔇_s(R_ω).

*Proof.* (a) If R has the values α, β > 0, then, by Lagrange's identity and α^{2s} + β^{2s} ≥ 2(αβ)^s,
 𝔇_s(R) = ½(αβ^s − βα^s)²/(α^{2s} + β^{2s}) = ½(αβ)^{2s}(α^{1−s} − β^{1−s})²/(α^{2s} + β^{2s}) ≤ ¼(αβ)^s(α^{1−s} − β^{1−s})².
With α = e^{u+v}, β = e^{u−v} the right side is e^{2u}sinh²((1−s)v) ≤ (1−s)²e^{2u}sinh²v = (1−s)²(α − β)²/4 = (1−s)²E RNR. If α or β is 0, then 𝔇_s(R) = 0.
(b) Put ρ = R^{2s} = ∏ρ_i and V = R^{1−s} = ∏V_i. Then dist(R,R^s𝒫_j) is the distance of V to 𝒫_j in L²(ρ). In L²(ρ_i) let u_i = x_i − c_i be orthogonal to 1. The products u_S = ∏_{i∈S}u_i, |S| ≤ j, span 𝒫_j, and all u_S are orthogonal in L²(ρ) = ⊗L²(ρ_i).
Write V_i = a_i + b_iu_i and A_i = a_i²‖1‖²_{ρ_i}, B_i = b_i²‖u_i‖²_{ρ_i}; so A_i + B_i = ‖V_i‖²_{ρ_i} = E R_i² and B_i = 𝔇_s(R_i). Then 𝔇_s(R) = Σ_jΣ_{|S|>j}∏_{i∈S}B_i∏_{i∉S}A_i = Σ_S|S|∏_{i∈S}B_i∏_{i∉S}A_i = Σ_iB_i∏_{l≠i}(A_l + B_l). The same computation for s = 0 gives E RNR = Σ_i(E R_iNR_i)∏_{l≠i}E R_l², and (a) gives the inequality.
(c) On ω the space R^s𝒫_j is R_ω^s times the space of all polynomials of degree ≤ j in the free coordinates; for j ≥ n − m the distance is 0. ∎

*Proof of Theorem F.* Let M = E|f|^p = E H², 𝓔 = E HNH, R = |H|, s = 2/p, l = depth of T ≤ δd < d. For a leaf ω the function 1_ω has degree ≤ l, so f1_ω ∈ T_{d−l} by (3.6), and H1_ω = M_{p/2}(f1_ω). Theorem E for f1_ω gives
 E(H1_ω)N(H1_ω) + 𝔇_s(R1_ω) ≥ (d − l)E H²1_ω.
*First terms.* Σ_ωE(H1_ω)N(H1_ω) ≤ 𝓔 + ½lM.   (5.1)
Indeed, by (3.1) consider a pair x, x^{(i)}. If both points are in the same leaf, Σ_ω(H1_ω(x) − H1_ω(x^{(i)}))² = (H(x) − H(x^{(i)}))². If they are in different leaves, the sum is H(x)² + H(x^{(i)})², and then i was queried on the path of x (otherwise x and x^{(i)} give the same answers); for each x there are at most l such i. By the symmetry x ↔ x^{(i)} the second kind of pairs contributes at most ¼·2·lE H² = ½lM.
*Second terms.* On ω the function R = |f|^{p/2} is a product. If a factor vanishes at one of the two values of its coordinate, fix this coordinate too (this gives a smaller subcube ω' ⊂ ω outside of which R1_ω = 0); then all factors are positive, or R1_ω = 0. By Lemma 5.1 (c), (b), 𝔇_s(R1_ω) ≤ (1−s)²·¼Σ_iE1{x, x^{(i)} ∈ ω'}(R(x) − R(x^{(i)}))². The sum over ω is at most (1−s)²E RNR ≤ (1−s)²𝓔.
*Sum.* (1 + (1−s)²)𝓔 + ½lM ≥ (d − l)M, so (1 + (1−2/p)²)𝓔 ≥ (1 − 3δ/2)dM. By (3.3) and (4(p−1)/p²)/(1 + (1−2/p)²) = 4(p−1)/(p² + (p−2)²) = 2(p−1)/(p² − 2p + 2) the theorem follows. ∎

*Remarks.* (1) *Example.* Let a = √2 − 1 and g(x,y) = ±(1 + ax)(1 + ay) on Ω_2 with the sign + only at (1,1). As (1+a)² = 2, E g = 0. So f(x) = ∏_{i=1}^dg(x_{2i−1},x_{2i}) ∈ T_d on Ω_{2d}, and |f| is a product. The variance of log|f| is of order d, so |f| is far from flat. (2) For d = 1 the constant 2(p−1)/(p²−2p+2) is that of [HMO, Theorem 1.2], which holds for all f of mean 0. For large d it is not valid for all tails: at p = 6 it is 10/26, and this fails (sheet, item (v)).

## 6. Theorem B

Let M, 𝓔, H, l be as in §5. For leaves with f ≠ 0 on ω put e_ω = E1_ωf², h_ω = E1_ω|f|^{1+p/2} = E(H1_ω)(f1_ω), λ_ω = h_ω/e_ω, S = Σ_ωh_ω²/e_ω = θ_T(f)M. As f1_ω ∈ T_{d−l},
 S = Σ_ωλ_ωE(H1_ω)_{≥d−l}(f1_ω) ≤ (Σ_ω‖(H1_ω)_{≥d−l}‖_2²)^{1/2}(Σ_ωλ_ω²e_ω)^{1/2} = (Σ_ω‖(H1_ω)_{≥d−l}‖_2²)^{1/2}S^{1/2}.
So S ≤ (𝓔 + ½lM)/(d − l) by (3.1) and (5.1), and 𝓔 ≥ (d − l)θ_TM − ½lM ≥ ((1−δ)θ_T − δ/2)dM. Use (3.3); if the bracket is negative there is nothing to prove. ∎

*Remark.* The same proof gives, for arbitrary functions χ_ω and G_ω with deg G_ω ≤ m < d, Σ_ωE|f|^{1+p/2}χ_ωG_ω ≤ (d − m)^{−1/2}(Σ_ωE(Hχ_ω)N(Hχ_ω))^{1/2}(Σ_ωE f²G_ω²)^{1/2}. For {−1,0,1}-valued f (θ = 1, δ = 0) the estimate is trivial, since |f|^{p−2}f = f; this is the class of [HMO, Theorem 1.3].

## 7. Theorem A

**(HS_p) ⟹ (P_p).** (HS_p) gives ‖e^{−tN}F‖_p ≤ e^{−cmt}‖F‖_p for F ∈ T_m, since (d/dt)E|u|^p = −pE|u|^{p−2}u·Nu for u = e^{−tN}F. Let g ∈ 𝒫_k, ‖g‖_2 ≤ 1, h = M_b(g), so ‖h‖_q ≤ 1; let D ≥ 1 be an integer. As T_{D+1} is the annihilator of 𝒫_D, dist_{L^q}(h,𝒫_D) = max{E hF : F ∈ T_{D+1}, ‖F‖_p ≤ 1}. Let t > 0, r = e^{−t}, P = e^{−tN},
and let (X,Y) be r-correlated uniform points, so that Pu(x) = E[u(Y)|X = x]. By Jensen's inequality and (3.4), ‖h − Ph‖_q ≤ ‖M_b(g(X)) − M_b(g(Y))‖_q ≤ 4‖g(X) − g(Y)‖_2 and E(g(X) − g(Y))² = 2Σ(1 − r^{|S|})ĝ(S)² ≤ 2kt. Hence
 E hF = E(h − Ph)F + E h·PF ≤ 6(kt)^{1/2} + e^{−cDt}.
For 0 < η < 1 take t = η²/(144k): the sum is ≤ η if D ≥ (144/(cη²))ln(2/η)·k. So C = 1 + (144/(cη²))ln(2/η) works. ∎

**(P_p) for η = 1/4 ⟹ (HS_p)** (compare [Cor26, Section 4]). Let C ≥ 1 be an integer that works for η = 1/4. Let f ∈ T_d, ‖f‖_p = 1, 𝓔 = E HNH, k = ⌈d/C⌉ − 1 ≥ 0, so Ck < d ≤ C(k+1), and g = H_{≤k}; ‖H − g‖_2² ≤ 𝓔/(k+1). As f is orthogonal to 𝒫_{Ck}, |E M_b(g)f| ≤ dist_{L^q}(M_b(g),𝒫_{Ck}) ≤ 1/4 (for k = 0 the left side is 0).
With (3.4), 1 = E M_b(H)f ≤ 1/4 + 4(𝓔/(k+1))^{1/2}, so 𝓔 ≥ (9/256)(k+1) ≥ d/(32C). Use (3.3). ∎

## 8. Theorems D and C

**(ED_{2/p}) ⟹ (ML_p).** Let W, k be as in (ML_p), s = 2/p, R = W^{p/4}; so R^{2s} = W, E R² = 1, E RNR ≤ k. Let J = ⌈2Ck⌉. The distances decrease in j, so (J+1)dist(R,R^s𝒫_J)² ≤ 𝔇_s(R) ≤ Ck (for J ≥ n the distance is 0), and dist(R,R^s𝒫_J)² ≤ ½. Let R^sG_0 be the projection of R onto R^s𝒫_J. Then E WG_0² = E R·R^sG_0 = E W^{(p+2)/4}G_0 ≥ ½, and G = G_0/(E WG_0²)^{1/2}, of degree J ≤ (2C+1)k, has the required properties with c = 2^{−1/2}.
**(ML_p) ⟹ (HS_p).** Let f ∈ T_d, ‖f‖_p = 1, 𝓔 = E HNH, W = f²; so W^{p/4} = |H|, E|H|N|H| ≤ 𝓔. Let k = max(1,𝓔) and G as in (ML_p). If Ck ≥ d/2, then either 𝓔 ≥ 1 and 𝓔 ≥ d/(2C), or 𝓔 < 1, d ≤ 2C and 𝓔 ≥ 1/16 ≥ d/(32C) by (3.5).
If Ck < d/2, then fG ∈ T_m with m ≥ d/2 by (3.6), W^{(p+2)/4} = |f|^{1+p/2} = Hf, and c ≤ E H·fG = E H_{≥m}·fG ≤ (2𝓔/d)^{1/2}(E WG²)^{1/2}, so 𝓔 ≥ c²d/2. Use (3.3). ∎

**Theorem C.** Let D = d − 1 ≥ 1, n = 3D, B_i = {3i−2,3i−1,3i}, y_i = 3^{−1/2}Σ_{j∈B_i}x_j, G = y_1⋯y_D ∈ 𝒫_D. |y_i| = 3^{1/2} with probability ¼ and 3^{−1/2} with probability ¾, so E y_i² = 1, E|y_i| = ½3^{1/2}, ‖G‖_2 = 1. Let t = ‖G‖_1.
*(a) K(t,G;𝒫_D∩L¹,𝒫_D∩L²) ≥ ‖G‖_1.* Let Γ be the group generated by the maps σ_i (change the three signs in B_i) and the permutations inside the blocks, and χ the character with χ(σ_i) = −1, χ = 1 on permutations. 𝒬F = |Γ|^{−1}Σ_γχ(γ)F∘γ is a contraction of L¹ and of L², maps 𝒫_D into itself, and 𝒬G = G. Let F' = 𝒬F, F ∈ 𝒫_D. As F'∘σ_i = −F', F̂'(S) ≠ 0 implies that |S∩B_i| is odd for every i;
as |S| ≤ D, |S∩B_i| = 1 for every i, and by the invariance under permutations F' is a multiple of G. If G = A + B with A, B ∈ 𝒫_D, then 𝒬A = αG, 𝒬B = βG, α + β = 1, and ‖A‖_1 + t‖B‖_2 ≥ |α|‖G‖_1 + |β|t ≥ ‖G‖_1.
*(b) K(t,G;L¹,L²) ≤ 2e^{−D/64}‖G‖_1.* Let Z = #{i : |y_i| = 3^{1/2}}. Under |G|/‖G‖_1 the events |y_i| = 3^{1/2} are independent with probability ½, under G² with probability ¾. By Hoeffding's inequality E|G|1_{Z>5D/8} ≤ e^{−D/32}‖G‖_1 and E G²1_{Z≤5D/8} ≤ e^{−D/32}. Split G at Z = 5D/8.
*(c) Duality.* Suppose Λ = Λ_d < ∞. The left side of (a) is a norm of G ∈ 𝒫_D, so it equals φ(G) for a functional φ on 𝒫_D with |φ(A)| ≤ min(‖A‖_1,t‖A‖_2). By Hahn–Banach there are u, v with ‖u‖_∞ ≤ 1, ‖v‖_2 ≤ t, φ(A) = E uA = E vA on 𝒫_D. Then F = u − v ∈ T_d and K(t,F;L²,L^∞) ≤ 2t, so F = a_1 + a_2 with a_1, a_2 ∈ T_d, ‖a_1‖_2 + t‖a_2‖_∞ ≤ 2Λt.
φ_0 = u − a_2 = v + a_1 represents φ on 𝒫_D, ‖φ_0‖_∞ ≤ 1 + 2Λ, ‖φ_0‖_2 ≤ (1 + 2Λ)t. So φ(G) = Eφ_0G ≤ (1 + 2Λ)(‖A‖_1 + t‖B‖_2) for every decomposition G = A + B into arbitrary functions. With (a) and (b): 1 + 2Λ ≥ ½e^{D/64}. ∎

---------------------------------------------------------------------------------------------------------------------------

## 9. The open inequality (ED), and the smallest missing lemma

> (ED_s), 0 < s < 1: Σ_{j≥0}dist(R,R^s𝒫_j)² ≤ C_s·Σ_{j≥0}dist(R,𝒫_j)² for all n and all R ≥ 0 on Ω_n.

*Why it looks right.* (i) Both sides are additive for products (Lemma 5.1), so it is stable under tensor powers, as a proof of the conjecture has to be. (ii) It is an identity for s = 0 (C = 1), trivial for s = 1 (𝔇_1 = 0), and true for products with C = (1−s)². (iii) *[numerical]* A local search over all R > 0 for n ≤ 6 gives at s = ½ the largest ratios 0.25, 0.258, 0.276, 0.304, 0.329, 0.350 for n = 1,…,6.
For symmetric R of the form R² = 1 − η + η∏(1 + βx_i) the ratio reaches 0.373, 0.463, 0.562 for n = 10, 20, 40, with log η ≈ −1.7, −5.9, −16.5. A large-deviation computation indicates that the supremum over all n is exactly 1 for every 0 < s < 1. *[heuristic]*
(iv) *[numerical]* Even more seems to be true: **(M)** s ↦ 𝔇_s(R) is nonincreasing on [0,1]. For R > 0 let P_j = P_j(s) be the projection onto R^s𝒫_j. As dP_j/ds = (1−P_j)φP_j + P_jφ(1−P_j) with φ = log R, (M) says Σ_j⟨(log R)P_jR,(1−P_j)R⟩ ≥ 0. In the search (n ≤ 4, s = 0, ¼, ½, ¾) the quotient (d𝔇_s/ds)/𝔇_s never exceeded −1.45. The largest value increases with n: it was −1.03 for symmetric R, n = 16, s = 0, in a separate run (not included). If the supremum in (iii) is 1, it has to tend to 0 as n → ∞, so (M) has no uniform margin.
*What C = 1 would give.* E HNH ≥ (d/2)E H² and (HS_p) with c = 2(p−1)/p², for all p > 2. By [Cor26, Theorem 5] c cannot exceed 2/p; the quotient of the two is (p−1)/p, so this would be sharp as p → ∞.
*What is false.* The inequality for single j: for R = 1 + a(x_1 + x_2), 0 < a < ½, dist(R,𝒫_1) = 0, but dist(R,R^s𝒫_1) > 0 for 0 < s < 1, since R^{1−s} has degree 2. In (M) the weight R^{2s} cannot be replaced by an arbitrary weight: then the sum takes negative values. *[numerical]* So a proof has to use the sum over j and the relation between the weight and the function.
**Smallest missing lemma:** (ED_s) for one s ∈ (0,1), with any constant C; it gives the conjecture for p = 2/s. Logically weaker, and still sufficient, is (ML_p): for p = 4, *for every W ≥ 0 with E W² = 1, E WNW ≤ k there is G of degree ≤ Ck with E WG² ≤ 1, E W^{3/2}G ≥ c.*

*A candidate for the polynomials.* Let P be the orthogonal projection onto 𝒫_j, T = PM_{R²}P the compression of the multiplication by R² to 𝒫_j, and G = T^{(1−s)/2}1 ∈ 𝒫_j, 0 < s ≤ 1. Since x^s is operator concave, PM_{R^{2s}}P ≤ T^s (Hansen's inequality), so E R^{2s}G² ≤ ⟨T^{(1−s)/2}1,T^sT^{(1−s)/2}1⟩ = ⟨1,T1⟩ = E R². So the weighted norm of G is controlled for free, for every j, and no "spill" to the region of large weight can occur. *[proved]* With s = 2/p, W = R^{2s} this is the first condition in (ML_p). What is missing is the second one, E R^{1+s}G ≥ c·E R² for j ≥ C·E RNR/E R²; it is an equality with c = 1 for s = 1.

## 10. Where other routes stop

1. **K-closedness of tails** (lead 11): impossible, Theorem C. The proof uses that the degree must not grow at all; in (P_p) it may grow by a constant factor, and Theorem A shows that this version is equivalent to the conjecture.
2. **One function of one complex variable.** For f ∈ T_d and h = M_b(g), P(z) = E h·T_zf (T_zw_S = z^{|S|}w_S) has a zero of order d at 0, and [Cor26] uses |P(z)| ≤ exp(2kδ) on the circles |z − 1 + δ| = δ. In the variable 1/(1−z) the best consequence of this information is an obstacle problem for subharmonic functions; its solution gives the rate d/log²d and not more. *[heuristic]*
3. **Weights whose logarithm is Lipschitz.** Proposition G is the reason for the two logarithms: near a minimum of the weight e^{2a|x|} on |x| ≤ a (frequencies √k = a), a band-limited function that is 1 at the minimum and is not larger than the inverse square root of the weight needs frequencies ≥ (a log a)/5, that is, a "degree" of order k log²k. So an approximation argument that treats R^{2s} as an arbitrary weight with |∇log R|² ≤ k loses log²k.
In (ED) such minima carry little mass, and the sum over j weighs them by their mass; this is what a proof has to exploit.

*Proof of Proposition G.* Let y = min(1/(4λ),1/a), so λy ≤ ¼. By Bernstein's inequality |g(iy)| ≥ 1 − λye^{λy} ≥ 0.67, so −0.41 ≤ log|g(iy)| ≤ λy + (y/π)∫log|g(x)|/(x²+y²)dx. The integrand is ≤ 0, and for 1/a ≤ |x| ≤ a it is ≤ −a|x|/(2x²). So −0.41 ≤ ¼ − (y/π)·2a log a, that is, y a log a ≤ 1.04.
For y = 1/a this gives log a ≤ 1.04, which is false. So y = 1/(4λ) and λ ≥ (a log a)/4.16. ∎

4. **What a counterexample must look like.** Suppose E HNH ≤ εd·E H² for f ∈ T_d. By Theorem B, θ_T(f) ≤ (ε + δ/2)/(1−δ) for every tree T of depth ≤ δd; so |f| is not flat, also after conditioning on the leaves of any shallow tree. By Theorem F, |f| is not a product on the leaves of a tree of depth ≤ δd if (1 + (1−2/p)²)ε < 1 − 3δ/2. By Theorem E, 𝔇_{2/p}(|H|) ≥ (1−ε)d·E H², so the ratio 𝔇_{2/p}(R)/E RNR at R = |H| is at least (1−ε)/ε: every counterexample to the conjecture is one to (ED).

## 11. Checks

* Characters: for f = w_S, |S| = d: E HNH = d, 𝔇_{2/p}(1) = 0; equality in Theorem E. For p = 2, Theorem F gives the constant 1, which is sharp.
* `code_A/check_expected_degree.py`: Theorem E for 480 random tails (n ≤ 7; p = 2.5, 4, 7, 20): the smallest value of E HNH + 𝔇_{2/p}(|H|) − d is 0 up to rounding; Lemma 5.1 (a), (b), (c); the search in §9 (iii). `code_A/search_expected_degree.py`: the family with n ≤ 40, (M), and arbitrary weights.
* `code_A/check_inequalities.py`: Theorem B with greedy trees of depth ≤ 3 for 450 random tails (n ≤ 10; p = 2.5, 4, 7), (3.3), and the decay in Theorem C (b) for D ≤ 1024.
* For 1 < p < 2 one has 2/p > 1 and none of the arguments applies, in accordance with the counterexamples of [HI26].
* No conflict with the sheet: at p = 6 (sheet, item (v)) no constant above 0.3673 is possible; (ED) with C = 1 would give 10/36 = 0.277….

## 12. Match with the sheet, literature, novelty

The sheet lists the conjecture for every p > 2 as open. The theorems above do not remove an item from this list; Theorem F settles a class of functions, Theorems A, D, E reformulate the question, Theorem C closes the route of lead 11.
*Read:* sheet N213; `targets/heat-smoothing-real/constructor_D.md` (beginning); the N213 block of the sweep of 21 December 2026; [Cor26]; [HI26]; the introduction of [HMO]. *Searched* (22 December 2026, web and arXiv, three queries): heat smoothing for p > 2 and special classes; sums of weighted distances to low-degree polynomials; K-closedness of tail spaces. Found, besides the texts above, [DDF], work on distances to tail spaces by Eskenazis and Zhang (arXiv:2311.09021), and general work on K-closed subspaces; of these I saw only abstracts and introductions, and none of them contains the statements above.
*Verdict:* Theorems E, F, C, D, Theorem B for non-trivial trees, and (HS_p) ⟹ (P_p): **NEW AS FAR AS WE CAN TELL**; all are elementary. (P_p) ⟹ (HS_p) is the argument of [Cor26]. Proposition G is a routine application of the log-integral. Theorem B for the trivial tree is close to known estimates that use two norms of f ([DDF, Proposition 1.8]).

References. [HMO] S. Heilman, E. Mossel, K. Oleszkiewicz, Strong contraction and influences in tail spaces, Trans. AMS 369 (2017), 4843–4863. [DDF] K. Domelevo et al., Dimension-free estimates for low degree functions on the Hamming cube, Studia Math. 280 (2025), 161–173. [Cor26] B. Cortooms, Almost linear heat smoothing on the Hamming cube for exponents at least two, preprint of 17 December 2026, unrefereed.
[HI26] S. Heilman, P. Ivanisvili, Markov–Bernstein inequalities and heat smoothing below L², note of 18 November 2026, unrefereed.

## 13. Steps an auditor should attack hardest

1. (4.1): the orthogonality of f𝒫_j and 𝒫_{d−1−j} for every 0 ≤ j ≤ d − 1, and the role of σ at the zeros of f.
2. Lemma 5.1 (b): the products u_S with |S| ≤ j span 𝒫_j and are orthogonal in L²(ρ); (c) when R vanishes on part of ω.
3. (5.1): x^{(i)} lies in another leaf only if i was queried on the path of x; the factor ½.
4. Theorem F: the localized functions f1_ω are tails of level d − l, and the energies inside the leaves are not counted twice.
5. Theorem C (a): the group average maps 𝒫_D into the multiples of G; (c): the difference of the two representations is a tail.

## 14. Proposed sheet text (LaTeX; to be added to "Our progress" of N213)

```latex
\item[(vii)] \emph{Exponents $p>2$: a sign-free reduction and a class with linear rate.} Let $2<p<\infty$, let $\mathcal P_j$ be the space of functions of degree at most $j$, and for $R\ge0$ on $\{-1,1\}^n$ and $0<s\le1$ put $\mathfrak D_s(R)=\sum_{j=0}^{n-1}\operatorname{dist}_{L^2}(R,R^s\mathcal P_j)^2$; for $s=0$ this is $\mathbb E\,R\Delta R$.
\textbf{(a)} If $f$ is a tail function of level $d$ and $H=\operatorname{sgn}(f)|f|^{p/2}$, then
\[
\mathbb E\,H\Delta H+\mathfrak D_{2/p}(|H|)\ \ge\ d\,\mathbb E H^2 .
\]
So the conjecture for $p$ follows from the inequality $\mathfrak D_{2/p}(R)\le C\,\mathbb E\,R\Delta R$ for all $n$ and all $R\ge0$, in which the signs of $f$ play no role. This inequality is open; it holds with $C=(1-\frac2p)^2$ for products $R=\prod R_i(x_i)$, and numerically with $C=1$, which would give (C1) with $c=2(p-1)/p^2$.
\textbf{(b)} If $f$ is a tail function of level $d$ and $|f(x)|=\prod_iu_i(x_i)$ (no condition on the signs), then $\|\Delta f\|_p\ge\frac{2(p-1)}{p^2-2p+2}\,d\,\|f\|_p$. The same holds with the additional factor $1-\frac32\delta$ if $|f|$ is a product on every leaf of a decision tree of depth at most $\delta d$, $\delta<\frac23$.
\textbf{(c)} The conjecture for $p$ is equivalent to: for every $\eta>0$ there is $C$ such that for all $n,k$ and all $g$ of degree $\le k$ with $\|g\|_2\le1$ the function $\operatorname{sgn}(g)|g|^{2-2/p}$ is within $\eta$ in $L^{p'}$ of a function of degree $\le Ck$.
\textbf{(d)} The tail spaces of level $d$ are not $K$-closed in $(L^2,L^\infty)$ uniformly in $d$: the constant is at least $\frac14e^{(d-1)/64}-\frac12$. So the conjecture cannot be proved by exact real interpolation between $L^2$ and $L^\infty$ on tails.

\emph{Proof of (a).} Let $\sigma=\pm1$ be the sign of $f$ and $R=|H|$, so $f=\sigma R^{2/p}$ and $H=\sigma R$. For $0\le j<d$ the space $f\mathcal P_j$ consists of tail functions of level $d-j$ and is orthogonal to $\mathcal P_{d-1-j}$. Hence $\operatorname{dist}(H,f\mathcal P_j)^2+\operatorname{dist}(H,\mathcal P_{d-1-j})^2\ge\|H\|_2^2$.
The first distance equals $\operatorname{dist}(R,R^{2/p}\mathcal P_j)$. Sum over $j$ and use $\sum_{i\ge0}\operatorname{dist}(H,\mathcal P_i)^2=\mathbb E\,H\Delta H$. \emph{Proof of (b) without tree.} $\mathfrak D_s$ and $\mathbb E\,R\Delta R$ are additive for products, and for two points $\mathfrak D_s(R)\le(1-s)^2\mathbb E\,R\Delta R$; use (a) and
$\mathbb E|f|^{p-2}f\Delta f\ge\frac{4(p-1)}{p^2}\mathbb E\,H\Delta H$.
```

---------------------------------------------------------------------------------------------------------------------------

## Errata after the audit (22 December 2026)

The text above is unchanged (md5 cb1ba6763e1a3de1908dad1b553edf84). No proof is affected. E1–E4 are the fixes of `audit_hostile_A.md`; E5 lists stronger forms proved in `blind_reconstruction_A.md`.

- **E1 (Section 14, part (d), last sentence).** "So the conjecture cannot be proved by exact real interpolation between L² and L^∞ on tails" does not follow. K-closedness is sufficient for interpolation on the subspaces T_d, but it is not known to be necessary for one fixed exponent. Correct: "So K-closedness, the usual sufficient condition for real interpolation on a pair of subspaces, is not available for tails."
- **E2 (Theorems F and B, status paragraph, Section 14, part (b)).** "Linear rate" means the lower bound for E|f|^{p−2}f·Nf, and so for ‖Nf‖_p, for the given function f. The modulus of e^{−tN}f need not be a product or flat, so no decay ‖e^{−tN}f‖_p ≤ e^{−cdt}‖f‖_p for all t follows.
- **E3 (status paragraph, §9 and Section 14, part (a): "numerically with C = 1").** What was tested: local searches over all R for n ≤ 6, and the family R² = 1−η+η∏(1+βx_i) (here n ≤ 40, in the audit n ≤ 160). The ratio stayed below 1, but in this family it increases with n; at s = ½ the maximum is 0.654 for n = 80 and 0.733 for n = 160. A constant C < 1−2/p is impossible in (ED_{2/p}), by [Cor26, Theorem 5]. So the tests do not decide whether C = 1 is correct. For n = 160 double precision gives false values; use at least 120 digits.
- **E4 ((ML_p)).** k ≥ 1 is a real number; the proof of (ML_p) ⟹ (HS_p) uses k = max(1,𝓔). With integers only the constants change.
- **E5 (stronger forms).** Theorem F holds with d−D in place of (1−3δ/2)d for every tree of depth D < d. One uses the space of all functions that have degree at most j on every leaf, instead of the localized functions f1_ω. Theorem B holds with θ_T(f)(d−D) in place of ((1−δ)θ_T(f)−δ/2)d. Proposition G holds with (2/π)a log a, for every a > 1.
