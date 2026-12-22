Curated by Paata Ivanisvili

# constructor_A — N213 for p > 2: reductions, a class of tails with linear rate, and why K-closedness cannot prove the conjecture

Problem: N213 (heat smoothing conjecture of Mendel and Naor, real functions), exponents p > 2; lead 11 of the literature sweep of 21 December 2026. Times (PT, Tuesday 22 December 2026): started 00:25, written 01:50–02:15.

**STATUS: OBSTRUCTION / PARTIAL. The conjecture is neither proved nor disproved for any p > 2.** What is proved:
- **Theorem A.** For p > 2 the conjecture is *equivalent* to a statement about low-degree functions only: the power sgn(g)|g|^{2−2/p} of a function g of degree k with ‖g‖_2 ≤ 1 can be approximated in L^{p'} by functions of degree Ck, with C independent of n, k, g.
- **Theorem B.** The linear rate holds for every tail f whose modulus is "flat" on the leaves of a decision tree of depth ≤ δd: rate ≥ (4(p−1)/p²)((1−δ)θ_T(f) − δ/2)d. For θ_T = 1 this contains (up to δ) the theorem of Heilman, Mossel and Oleszkiewicz for functions with values in {−1,0,1}.
- **Theorem C.** The route proposed in lead 11 (K-closedness of the tail spaces in (L²,L^∞) with a constant independent of n and d) is impossible: the constant grows at least like e^{(d−1)/64}.
- **Theorem D.** The conjecture for p > 2 follows from a statement (ML_p) about *nonnegative* functions W = f²; the signs of f play no role any more. (ML_p) is the smallest missing lemma I can offer.
Known before, for comparison: rate c_p d/log²d for all tails (unrefereed preprint [Cor26], December 2026); counterexamples for 1 < p < 2 [HI26]. Neither is used or affected.

---------------------------------------------------------------------------------------------------------------------------

## 1. Claims

**Notation.** Ω_n = {−1,1}^n, uniform probability, real functions, w_S = ∏_{i∈S}x_i, Nw_S = |S|w_S, T_d = {f : f̂(S) = 0 for |S| < d}, 𝒫_m = {f : f̂(S) = 0 for |S| > m}, ‖f‖_p = (E|f|^p)^{1/p}. For u on Ω_n let u_{≤m}, u_{≥m} be its parts of degree ≤ m, ≥ m.
2 < p < ∞, q = p/(p−1), b = 2/q = 2 − 2/p ∈ (1,2), M_β(t) = sgn(t)|t|^β. x^{(i)} is x with the sign of x_i changed.
A decision tree T has leaves ω (disjoint subcubes covering Ω_n) and depth = the largest number of queries. For f ≠ 0, θ_T(f) = (E|f|^p)^{−1}Σ_ω(E1_ω|f|^{1+p/2})²/(E1_ωf²) ∈ (0,1] (leaves with f = 0 are omitted); θ(f) = θ_T(f) for the trivial tree.
K(t,G;E∩L^r,E∩L^s) = min{‖A‖_r + t‖B‖_s : A, B ∈ E, A + B = G}.

(HS_p) ‖Nf‖_p ≥ cd‖f‖_p for all n ≥ d ≥ 1, f ∈ T_d, with some c = c(p) > 0. (Equivalent to the conjecture, sheet N213, item (i).)
(P_p) For every η > 0 there is C such that for all n, k ≥ 1, g ∈ 𝒫_k, ‖g‖_2 ≤ 1: dist_{L^q}(M_b(g),𝒫_{Ck}) ≤ η.

> **Theorem A.** (HS_p) ⟺ (P_p) ⟺ (P_p) for the single value η = 1/4.
>
> **Theorem B.** If f ∈ T_d, f ≠ 0, and T is a decision tree of depth ≤ δd, 0 ≤ δ < 1, then E|f|^{p−2}f·Nf ≥ (4(p−1)/p²)((1−δ)θ_T(f) − δ/2)·d·E|f|^p. Hence ‖Nf‖_p ≥ (4(p−1)/p²)((1−δ)θ_T(f) − δ/2)d‖f‖_p.
>
> **Theorem C.** If Λ_d is the K-closedness constant of (T_d∩L²,T_d∩L^∞) in (L²,L^∞), uniformly in n, then 1 + 2Λ_d ≥ ½e^{(d−1)/64}.
>
> **Theorem D.** (HS_p) follows from
> (ML_p): there are C ≥ 1, c > 0 such that for all n, k ≥ 1 and W ≥ 0 on Ω_n with E W^{p/2} = 1, E W^{p/4}N(W^{p/4}) ≤ k there is G of degree ≤ Ck with E W G² ≤ 1 and E W^{(p+2)/4}G ≥ c.

## 2. Claim ledger

| # | Claim | Tag |
|---|---|---|
| A | equivalence of (HS_p) and (P_p) | [proved]; the direction (P_p) ⟹ (HS_p) follows the argument of [Cor26, Section 4] |
| B | linear rate for tails with flat modulus on the leaves of a shallow tree | [proved] |
| C | K-closedness of tails fails exponentially in d | [proved] |
| D | (ML_p) ⟹ (HS_p) | [proved] |
| (P_p), (ML_p), (HS_p) | | [open] |
| §7, items 2–4 | why the other routes stop | [heuristic] unless a proof is given there |
| num | `code_A/check_inequalities.py` | [numerical], sanity check only |

---------------------------------------------------------------------------------------------------------------------------

## 3. Preliminaries

(3.1) E uNv = ¼Σ_iE(u(x) − u(x^{(i)}))(v(x) − v(x^{(i)})), because N = Σ_iD_i with D_iu = ½(u − u(x^{(i)})), an orthogonal projection. ‖u_{≥m}‖_2² ≤ m^{−1}E uNu for m > 0.

(3.2) *(two points)* (M_{p−1}(s) − M_{p−1}(t))(s − t) ≥ (4(p−1)/p²)(M_{p/2}(s) − M_{p/2}(t))². *Proof.* For s > t, M_{p/2}(s) − M_{p/2}(t) = ∫_t^s(p/2)|r|^{p/2−1}dr, so by Cauchy–Schwarz its square is at most (s − t)(p²/4)∫_t^s|r|^{p−2}dr = (p²/(4(p−1)))(s − t)(M_{p−1}(s) − M_{p−1}(t)). ∎

(3.3) For real f with H = M_{p/2}(f): E|f|^{p−2}fNf ≥ (4(p−1)/p²)E HNH, by (3.1) and (3.2). ‖H‖_2² = E|f|^p, Hf = |f|^{1+p/2}, M_b(H) = M_{p−1}(f) (as pb/2 = p − 1).

(3.4) If ‖u‖_2 ≤ 1 and ‖v‖_2 ≤ 1 then ‖M_b(u) − M_b(v)‖_q ≤ 4‖u − v‖_2 (also for functions on any probability space). *Proof.* |M_b(s) − M_b(t)| ≤ b|s − t|(|s| + |t|)^{b−1}. Hölder's inequality with 1/q = 1/2 + (b−1)/2 gives ‖M_b(u) − M_b(v)‖_q ≤ b‖u − v‖_2‖|u| + |v|‖_2^{b−1} ≤ 2·2^{b−1}‖u − v‖_2 (note (b−1)q·2/(2−q) = 2). ∎

(3.5) If f ∈ T_d, d ≥ 1, ‖f‖_p = 1, H = M_{p/2}(f), then E HNH ≥ 1/16. *Proof.* E f = 0, so 1 = E M_{p−1}(f)f = E(M_b(H) − M_b(E H))f ≤ 4‖H − E H‖_2 ≤ 4(E HNH)^{1/2}. ∎

(3.6) If f ∈ T_d and G has degree m < d, then fG ∈ T_{d−m} (w_Sw_U = w_{SΔU}, |SΔU| ≥ |S| − |U|).

## 4. Proof of Theorem A

**(HS_p) ⟹ (P_p).** *Decay of the semigroup.* By Stein's theorem e^{−zN} is a contraction of L^p for |arg z| ≤ ω = π/p (= π min(1/p,1/p')); Cauchy's formula on the circle of radius t sin ω about t gives ‖tNe^{−tN}‖_{p→p} ≤ 1/sin ω. For f ∈ T_m, (HS_p) applied to e^{−tN}f ∈ T_m gives cmt‖e^{−tN}f‖_p ≤ ‖f‖_p/sin ω,
so ‖e^{−tN}f‖_p ≤ ½‖f‖_p at t_0 = 2/(cm sin ω), and by iteration ‖e^{−tN}f‖_p ≤ 2·2^{−t/t_0}‖f‖_p = 2e^{−κcmt}‖f‖_p for all t ≥ 0, κ = ½(ln 2)sin ω.
*Duality.* Let g ∈ 𝒫_k, ‖g‖_2 ≤ 1, h = M_b(g), so ‖h‖_q ≤ 1, and let D ≥ 1 be an integer. dist_{L^q}(h,𝒫_D) = max{E hF : F ∈ T_{D+1}, ‖F‖_p ≤ 1}, because T_{D+1} is the annihilator of 𝒫_D. Let r = e^{−t}, t > 0, and P = e^{−tN}. Let (X,Y) be r-correlated uniform points (Y_i = X_i with probability (1+r)/2, independently), so Pu(x) = E[u(Y)|X = x].
By Jensen's inequality and (3.4) on the probability space of (X,Y), ‖h − Ph‖_q ≤ ‖M_b(g(X)) − M_b(g(Y))‖_q ≤ 4‖g(X) − g(Y)‖_2, and E(g(X) − g(Y))² = 2Σ(1 − r^{|S|})ĝ(S)² ≤ 2kt. Hence, for F as above,
 E hF = E(h − Ph)F + E h·PF ≤ 4(2kt)^{1/2} + 2e^{−κcDt} ≤ 6(kt)^{1/2} + 2e^{−κcDt}.
Take t = η²/(144k): the first term is η/2, and the second is ≤ η/2 if D ≥ (144/(κcη²))ln(4/η)·k (η ≤ 1). So C = 1 + (144/(κcη²))ln(4/η) works (D = ⌊Ck⌋). ∎

**(P_p) for η = 1/4 ⟹ (HS_p)** (compare [Cor26, Section 4]). Let C ≥ 1 be the integer given by (P_p) for η = 1/4. Let f ∈ T_d, ‖f‖_p = 1, H = M_{p/2}(f), E = E HNH; ‖H‖_2 = 1. Let k = ⌈d/C⌉ − 1 ≥ 0, so Ck < d ≤ C(k+1), and g = H_{≤k}; ‖g‖_2 ≤ 1 and ‖H − g‖_2² ≤ E/(k+1) by (3.1). As f is orthogonal to 𝒫_{Ck},
|E M_b(g)f| ≤ dist_{L^q}(M_b(g),𝒫_{Ck}) ≤ 1/4 (for k = 0 the function g is constant and the left side is 0). With (3.4),
 1 = E M_{p−1}(f)f = E M_b(H)f ≤ 1/4 + 4(E/(k+1))^{1/2},
so E ≥ (9/256)(k+1) ≥ d/(32C). By (3.3) and Hölder's inequality (‖M_{p−1}(f)‖_q = 1), ‖Nf‖_p ≥ (4(p−1)/p²)d/(32C). ∎

## 5. Proof of Theorem B

Let M = E|f|^p, H = M_{p/2}(f), E = E HNH, l = depth of T ≤ δd. For a leaf ω the function 1_ω has degree at most the number of queries on the path to ω, hence ≤ l.
*(i) Energy of the localized functions.* Σ_ωE(H1_ω)N(H1_ω) ≤ E + ½lM. Indeed, for x and i with x, x^{(i)} in the same leaf, Σ_ω(H1_ω(x) − H1_ω(x^{(i)}))² = (H(x) − H(x^{(i)}))². If x, x^{(i)} are in different leaves, the sum is H(x)² + H(x^{(i)})², and then i was queried on the path of x (otherwise x and x^{(i)} give the same answers); there are at most l such i for each x.
By (3.1) and the symmetry x ↔ x^{(i)}, Σ_ωE(H1_ω)N(H1_ω) ≤ E + ¼·2E H(x)²#{i : x^{(i)} not in the leaf of x} ≤ E + ½lM.
*(ii) Orthogonality.* By (3.6), f1_ω ∈ T_{d−l}. For leaves with f ≠ 0 let e_ω = E1_ωf² > 0, h_ω = E1_ω|f|^{1+p/2} = E(H1_ω)(f1_ω), and S = Σ_ωh_ω²/e_ω = θ_T(f)M. Then, with λ_ω = h_ω/e_ω,
 S = Σ_ωλ_ωE(H1_ω)(f1_ω) = Σ_ωλ_ωE(H1_ω)_{≥d−l}(f1_ω) ≤ (Σ_ω‖(H1_ω)_{≥d−l}‖_2²)^{1/2}(Σ_ωλ_ω²e_ω)^{1/2} = (Σ_ω‖(H1_ω)_{≥d−l}‖_2²)^{1/2}S^{1/2}.
So S ≤ Σ_ω‖(H1_ω)_{≥d−l}‖_2² ≤ (E + ½lM)/(d − l) by (3.1) and (i). As l ≤ δd < d, E ≥ (d − l)θ_TM − ½lM ≥ ((1−δ)θ_T − δ/2)dM. Now (3.3) gives the first claim (if the bracket is negative, there is nothing to prove, since E|f|^{p−2}fNf ≥ 0),
and Hölder's inequality E|f|^{p−2}fNf ≤ ‖f‖_p^{p−1}‖Nf‖_p the second. ∎

*Remarks.* (1) For the trivial tree the proof is one line: E Hf = E H_{≥d}f ≤ (E/d)^{1/2}‖f‖_2. (2) If |f| is constant on its support on each leaf, θ_T = 1. For δ = 0 these are the multiples of functions with values in {−1,0,1}, and the rate 4(p−1)d/p² is that of [HMO] for this case. (3) The same proof gives a general criterion: for arbitrary real functions χ_ω and G_ω with deg G_ω ≤ m < d,
 Σ_ωE|f|^{1+p/2}χ_ωG_ω ≤ (d − m)^{−1/2}(Σ_ωE(Hχ_ω)N(Hχ_ω))^{1/2}(Σ_ωE f²G_ω²)^{1/2}.   (5.1)
A counterexample to the conjecture must make the left side small compared with M^{1/2}(ΣE f²G_ω²)^{1/2} for *all* systems (χ_ω,G_ω) with m ≤ d/2 and energies O(E). In particular log|f| must have unbounded variance under |f|^p, also after conditioning on the leaves of any tree of depth ≤ cd.

## 6. Proofs of Theorems C and D

**Theorem C.** Let D = d − 1 ≥ 1, n = 3D, B_i = {3i−2,3i−1,3i}, y_i = 3^{−1/2}Σ_{j∈B_i}x_j, G = y_1⋯y_D ∈ 𝒫_D. |y_i| = 3^{1/2} with probability ¼ and 3^{−1/2} with probability ¾, so E y_i² = 1, E|y_i| = ½3^{1/2}, ‖G‖_2 = 1. Let t = ‖G‖_1.
*(a) K(t,G;𝒫_D∩L^1,𝒫_D∩L²) ≥ ‖G‖_1.* Let Γ be the group generated by the maps σ_i (change all three signs in B_i) and the permutations of the coordinates inside the blocks, Γ ≅ ∏_i({±1}×S_3), and χ the character with χ(σ_i) = −1, χ = 1 on permutations. The operator 𝒬F = |Γ|^{−1}Σ_γχ(γ)F∘γ is a contraction of L^1 and of L², maps 𝒫_D into itself,
and 𝒬G = G. If F' = 𝒬F with F ∈ 𝒫_D, then F'∘σ_i = −F', so F̂'(S) ≠ 0 implies that |S∩B_i| is odd for every i; as |S| ≤ D, |S∩B_i| = 1 for every i, and by invariance under the permutations all these coefficients are equal: F' is a multiple of G. If G = A + B, A, B ∈ 𝒫_D, then 𝒬A = αG, 𝒬B = βG, α + β = 1, and
‖A‖_1 + t‖B‖_2 ≥ |α|‖G‖_1 + |β|t‖G‖_2 = (|α| + |β|)‖G‖_1 ≥ ‖G‖_1.
*(b) K(t,G;L^1,L²) ≤ 2e^{−D/64}‖G‖_1.* Let Z be the number of i with |y_i| = 3^{1/2}; |G| = 3^{Z−D/2}. Under the probability |G|/‖G‖_1 the events |y_i| = 3^{1/2} are independent with probability (¼3^{1/2})/(½3^{1/2}) = ½, under G² with probability ¾. By Hoeffding's inequality, E|G|1_{Z>5D/8} ≤ e^{−D/32}‖G‖_1 and E G²1_{Z≤5D/8} ≤ e^{−D/32}.
Take A = G1_{Z>5D/8}, B = G1_{Z≤5D/8}: ‖A‖_1 + t‖B‖_2 ≤ (e^{−D/32} + e^{−D/64})‖G‖_1.
*(c) Duality.* Suppose Λ = Λ_d < ∞. Then K(t,G;𝒫_D∩L^1,𝒫_D∩L²) ≤ (1 + 2Λ)K(t,G;L^1,L²). Indeed the left side is a norm of G ∈ 𝒫_D, and by the Hahn–Banach theorem it equals φ(G) for a linear functional φ on 𝒫_D with |φ(A)| ≤ ‖A‖_1 and |φ(A)| ≤ t‖A‖_2 for A ∈ 𝒫_D. So there are u, v on Ω_n with ‖u‖_∞ ≤ 1, ‖v‖_2 ≤ t and
φ(A) = E uA = E vA on 𝒫_D. Then F = u − v is orthogonal to 𝒫_D, that is, F ∈ T_d, and K(t,F;L²,L^∞) ≤ ‖v‖_2 + t‖u‖_∞ ≤ 2t. So F = a_1 + a_2 with a_1, a_2 ∈ T_d, ‖a_1‖_2 + t‖a_2‖_∞ ≤ 2Λt. The function φ_0 = u − a_2 = v + a_1 represents φ on 𝒫_D and satisfies ‖φ_0‖_∞ ≤ 1 + 2Λ, ‖φ_0‖_2 ≤ (1 + 2Λ)t.
Hence φ(G) = Eφ_0G ≤ (1 + 2Λ)(‖A‖_1 + t‖B‖_2) for every decomposition G = A + B into arbitrary functions.
(a), (b), (c) give 1 + 2Λ ≥ ½e^{D/64}. ∎

*Remark.* The obstruction disappears if the degree may grow by a constant factor: in (P_p) the approximating functions have degree Ck, not k. So the correct replacement for K-closedness is a statement with loss of degree, and this is what Theorem A formulates.

**Theorem D.** Let f ∈ T_d, ‖f‖_p = 1, H = M_{p/2}(f), E = E HNH, W = f². Then E W^{p/2} = 1, W^{p/4} = |H|, and E|H|N|H| ≤ E by (3.1), as ||s| − |t|| ≤ |s − t|. Let k = max(1,E), and let G be the function given by (ML_p). *Case 1: Ck ≥ d/2.* If E ≥ 1, then E ≥ d/(2C). If E < 1, then d ≤ 2C and E ≥ 1/16 ≥ d/(32C) by (3.5).
*Case 2: Ck < d/2.* By (3.6) fG ∈ T_m with m ≥ d/2, and W^{(p+2)/4} = |f|^{1+p/2} = Hf. So c ≤ E H·fG = E H_{≥d/2}fG ≤ (2E/d)^{1/2}(E WG²)^{1/2} ≤ (2E/d)^{1/2}, that is, E ≥ c²d/2. In all cases E ≥ min(1/(32C), c²/2)d, and (3.3) with Hölder's inequality gives (HS_p). ∎

---------------------------------------------------------------------------------------------------------------------------

## 7. The obstruction: what was tried, and where it stops

1. **K-closedness of tails** (lead 11): impossible, Theorem C.
2. **One function of one complex variable.** For f ∈ T_d and h = M_b(g), P(z) = E h·T_zf (T_zw_S = z^{|S|}w_S) is a polynomial with a zero of order d at 0, and one wants |P(1−C/d)| ≤ ½. All known information about P is an upper bound for |P| near the unit circle: |P(z)| ≤ exp(2kδ) on the circles |z − 1 + δ| = δ [Cor26]; I also derived the rate d/log²d from complex interpolation between L^p and L²
   and Weissler's complex hypercontractive inequality. In the variable ζ = 1/(1−z) the bound is k/Re ζ, a subharmonic function in the half-plane. The largest subharmonic function below it with a logarithmic pole of strength d at ζ = 1 solves an obstacle problem; to leading order its "dipole moment" m(y) at distance y satisfies dm/dy = −c(km)^{1/2}/y, so √m decreases linearly in log y.
   So this information alone gives the rate d/log²d and not more. [heuristic computation] A proof of the full conjecture has to use more about h than bounds for |P|.
3. **Where the logarithm comes from.** The norms ‖e^{iθN}h‖_q may grow like e^{ck|θ|} for all 1/k ≤ |θ| ≤ 1, for example for h(x) = cos(νx)e^{μx} on the Gaussian line with ν ≈ μ ≈ √k: h is a sum of two wave packets, one of which moves to places where the weight is larger, for θ > 0 and for θ < 0 respectively. For such h the conjecture is nevertheless true: the two packets have to be treated separately. In general one would need a
   decomposition of M_b(g) into pieces that move with a definite rate, with a bounded sum of norms. Theorem D separates one half of this difficulty: the oscillation of g itself is harmless, because only |f|^{p/2−1}, a nonnegative function of small energy, has to be captured.
4. **Sums of squares.** For p = 4 the conjecture would follow if every W ≥ 0 with ‖W‖_2 = 1 and small energy could be approximated in L² by sums of squares of functions of degree ≤ Ck. I expect this to be false: the change-of-measure iteration of [HI26], applied to a dual functional, multiplies the necessary degree by a factor b < 2 at each step while the energy is unchanged. [heuristic] (ML_p) asks much less: one square-integrable multiplier G with a non-negligible correlation.
5. **Simple choices in (ML_p).** G = 1 works if log W has bounded variance under W^{p/2} (Theorem B with the trivial tree), leaf indicators if this holds after conditioning on a shallow tree. For p = 4 one also has G = W_{≤Ck} ≈ W; this captures W^{1/2} only if (E W^{5/2})² ≥ c E W²·E W³, again a condition of bounded variance of log W. For product functions W = ∏W_i(x_i) with k factors, products of fixed one-variable approximations lose a factor e^{−ck}, so G has to use all allocations
   of the degree among the factors.

**Smallest missing lemma:** (ML_p) for one p, for example p = 4: *for every W ≥ 0 on Ω_n with E W² = 1 and E WNW ≤ k there is G of degree ≤ Ck with E WG² ≤ 1 and E W^{3/2}G ≥ c.* In other words, W^{1/2} has a non-negligible projection on the functions of degree ≤ Ck in the space L²(W).
*Evidence for it:* it holds whenever θ_T ≥ c for a tree of depth ≤ Ck (choose G = Σ_ωλ_ω1_ω with λ_ω as in the proof of Theorem B); up to the factor log²k in the degree it is consistent with [Cor26]. *Evidence against it:* none was found; an example must contain about log k scales on which log W fluctuates, and all examples I could analyse (products, superpositions of functions with separated level sets, thin shells in R^m) satisfy it with constants. No numerical search was made: the relevant dynamic range is out of reach for small n.

## 8. Checks

* Sharp cases: for f = w_S, |S| = d, θ = 1 and Theorem B gives 4(p−1)d/p² ≤ d; correct, not sharp, because (3.2) loses the factor 4(p−1)/p².
* Theorem B cannot be true with θ_T replaced by 1 for free: for p → ∞ the rate must tend to 0 relative to d, and 4(p−1)/p² → 0.
* For 1 < p < 2 the proof of (3.3) works, but (ML_p) and (3.4) (b < 1) do not make sense or change; no conclusion is drawn there, in accordance with the counterexamples of [HI26].
* `code_A/check_inequalities.py` (output in the same folder): for 450 random tails (n ≤ 10; p = 2.5, 4, 7), including tails of products ∏(1 + a_ix_i), and greedy trees of depth ≤ 3, E HNH − ((1−δ)θ_T − δ/2)dE|f|^p ≥ 0 and (3.3) hold (up to rounding; equality occurs for characters); the K-functional in (b) is below 2e^{−D/64}‖G‖_1 for D = 32, …, 1024.

## 9. Match with the sheet, literature, novelty

The sheet lists as open: the conjecture for every p ≠ 2 (for p > 2 on levels below proportional ones for p = 6, 10, …, and on all levels for the other p). Theorems A–D do not remove an item from this list. Theorem B settles a class of functions, Theorems A and D reformulate the question, Theorem C closes the route of lead 11.
*Read:* sheet N213, `targets/heat-smoothing-real` (constructor_D, sheet items (i)–(vi)), the N213 block of the sweep of 21 December 2026, [Cor26] (all sections), [HI26]. *Not searched again today:* the sweep covered arXiv and the web up to 22 December 2026.
*Verdict:* Theorem B for non-trivial trees, Theorem C, Theorem D and the direction (HS_p) ⟹ (P_p): NEW AS FAR AS WE CAN TELL; elementary. Theorem B for the trivial tree is contained for {−1,0,1}-valued f in [HMO]; for general f it is close to known estimates that use two norms of f (for example [DDF, Proposition 1.8]). The direction (P_p) ⟹ (HS_p) is [Cor26]'s argument.

References. [HMO] S. Heilman, E. Mossel, K. Oleszkiewicz, Strong contraction and influences in tail spaces, Trans. AMS 369 (2017), 4843–4863. [DDF] K. Domelevo et al., Dimension-free estimates for low degree functions on the Hamming cube, Studia Math. 280 (2025), 161–173. [Cor26] B. Cortooms, Almost linear heat smoothing on the Hamming cube for exponents at least two, preprint of 17 December 2026, unrefereed.
[HI26] S. Heilman, P. Ivanisvili, Markov–Bernstein inequalities and heat smoothing below L², note of 18 November 2026, unrefereed.

## 10. Steps an auditor should attack hardest

1. Theorem B (i): the claim that x^{(i)} lies in another leaf only if i was queried on the path of x; and the factor ½.
2. Theorem B (ii): all functions H1_ω are paired with f1_ω at levels ≥ d − l; the choice of λ_ω.
3. Theorem A, first part: Jensen's inequality and (3.4) on the space of pairs (X,Y); the order of the choices t, D.
4. Theorem C (a): the group average maps 𝒫_D into the multiples of G; (c): the functional has two representations u, v whose difference is a tail.
5. Theorem D, case 1 with E < 1.

## 11. Proposed sheet text (LaTeX; to be added to "Our progress" of N213)

```latex
\item[(vii)] \emph{Exponents $p>2$: reductions and a class of functions.} Let $2<p<\infty$, $q=p'$, $b=2-\frac2p$, $M_b(t)=\operatorname{sgn}(t)|t|^b$. \textbf{(a)} The conjecture for $p$ is equivalent to the following statement on functions of low degree: for every $\eta>0$ there is $C$ such that for all $n,k$ and all $g$ of degree
$\le k$ with $\|g\|_2\le1$ the function $M_b(g)$ is within $\eta$ in $L^{q}$ of a function of degree $\le Ck$. \textbf{(b)} Let $f$ be a tail function of level $d$, and let $T$ be a decision tree of depth at most $\delta d$ with leaves $\omega$. With
$\theta_T=\bigl(\mathbb E|f|^p\bigr)^{-1}\sum_\omega(\mathbb E1_\omega|f|^{1+p/2})^2/\mathbb E1_\omega f^2\in(0,1]$,
\[
\|\Delta f\|_p\ \ge\ \tfrac{4(p-1)}{p^2}\bigl((1-\delta)\theta_T-\tfrac\delta2\bigr)\,d\,\|f\|_p .
\]
So the linear rate holds for all tails whose modulus is flat on the leaves of a shallow tree; for functions with values in $\{-1,0,1\}$ and the trivial tree this is the theorem of \cite{HMO}. \textbf{(c)} The tail spaces of level $d$, with the norms of $L^2$ and $L^\infty$, are not $K$-closed in $(L^2,L^\infty)$ uniformly in $d$: the constant is at least
$\frac14e^{(d-1)/64}-\frac12$. So the conjecture cannot be proved by exact interpolation between $L^2$ and $L^\infty$ on tails. \textbf{(d)} The conjecture for $p$ follows from a statement on nonnegative functions: there are $C,c>0$ such that for every $W\ge0$ with $\mathbb EW^{p/2}=1$ and $\mathbb EW^{p/4}\Delta W^{p/4}\le k$, $k\ge1$, some $G$ of
degree $\le Ck$ has $\mathbb EWG^2\le1$ and $\mathbb EW^{(p+2)/4}G\ge c$. This statement is open.

\emph{Proof of (b) for the trivial tree.} Let $H=\operatorname{sgn}(f)|f|^{p/2}$. As $f$ has no terms of degree less than $d$, $\mathbb E|f|^{1+p/2}=\mathbb EHf\le(\mathbb EH\Delta H/d)^{1/2}\|f\|_2$, and $\mathbb E|f|^{p-2}f\Delta f\ge\frac{4(p-1)}{p^2}\mathbb EH\Delta H$. For a tree, apply this to $H1_\omega$ and $f1_\omega$: the indicator of a leaf has degree
at most $\delta d$, and $\sum_\omega\mathbb E(H1_\omega)\Delta(H1_\omega)\le\mathbb EH\Delta H+\frac12\delta d\,\mathbb EH^2$.
```
