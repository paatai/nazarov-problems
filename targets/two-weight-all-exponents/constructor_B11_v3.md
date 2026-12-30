Curated by Paata Ivanisvili

# N017, Part B11: non-degenerate kernels: the local quadratic tests on indicators characterize boundedness for ALL pairs of measures (common point masses included), all n, all 1 < p < ∞

Constructor A. Wednesday 30 December 2026. [A] = `constructor_A.md`, [B7] = `constructor_B7_v2.md` (Section B7.2a), [B8] = `constructor_B8_v2.md` (Theorem B19 and its proof). This part removes the hypothesis "no common point masses" from Theorem B19 of [B8]. *Second version* with two corrections of the hostile audit (F1: the top scale in (1.2); F2: the nodes J° in the choice of v); the repair of F1 is due to the auditor and was checked by the constructor. *Third version:* sources and small explanations added (F3, F4, C1–C5 of the audit); no change in the proofs.

## B11.0. Claim

Setting and notation of [B8]: k: {x ≠ y} → ℂ^m in a class 𝒦(C₀,C₁,…), |k(x,y)| ≥ c₀|x−y|^{−n}, k(x,x) := 0; T_{a,b} its smooth truncations; 𝒬 the best constant in the local quadratic tests [B8], (0.1), and their duals.

> **Theorem B22.** Let σ, w be ANY locally finite positive Borel measures on ℝⁿ, n ≥ 1, 1 < p < ∞. Then sup_{0<a<b}‖T_{a,b}‖_{L^p(σ)→L^p(w)} and 𝒬 are comparable, with constants that depend only on n, p, m, c₀, C₀, C₁, ….

So for every non-degenerate smooth kernel no size condition, no hypothesis on point masses and no output outside the tested cubes is needed.

*What has to be done.* Necessity: [B8]. In the converse the hypothesis on point masses was used in [B8] at the end of the proofs of Lemmas 2 and 3, in the proof of Lemma 3 (a), (b) at the top scale (Lemma 2 for G = X), and because the terms with common point masses in [A], [B7] need tails: [A], (1.1), and [A], Lemma 4.1 (c). We derive both from the local tests (Lemmas 1, 2 below). C denotes constants as in the theorem; they are not explicit (Lemma 1 of [B8] is proved by compactness), and they depend on the cut-off χ only through the constants of the class 𝒦. We may replace 𝒬 by a larger number, so 𝒬 > 0. Q(t,r) = {|x−t|_∞ ≤ r}.

## B11.1. What remains true in [B8]

(1.1) *For disjoint Borel sets E, F in a cube Q:* w(E)^{1/p}σ(F)^{1/p′} ≤ C𝒬ℓ(Q)ⁿ. This is proved in the proof of Lemma 2 of [B8] without the hypothesis (the limit point t of the procedure satisfies w(E∩{t}) = 0 or σ(F∩{t}) = 0, because E∩F = ∅).
(1.2) *With the weights u, v of [B8], 3.1, μ = u^{−1}σ, ν = vw, and disjoint E, F in a cube Q ⊂ [−3L,3L]ⁿ:* ν(E)μ(F) ≤ C𝒬²ℓ(Q)^{2n}. (If later E, F ⊂ [−2L,2L]ⁿ lie in a cube Q that is not contained in [−3L,3L]ⁿ, replace Q by [−2L,2L]ⁿ, whose side is ≤ Cℓ(Q).) For p = 2 this is (1.1). For p > 2 it is the proof of Lemma 3 of [B8], (a), (b), (c) without the last clause, with B′ := max((2n+1)/θ, 2n(p−1)+1) and with the following change. In (a) and (b) the case that no k ≤ k₁ exists was treated with Lemma 2 of [B8] for G = X, which is false if there are common point masses. Let P = Q(x₀,r), so Q∪Q(x₀,ηr) ⊂ P ⊂ X; it is enough to estimate ν(P)μ(P). By (3.1) of [B8] and Hölder's inequality
  ν(P)μ(P) ≤ Cw(P)^{2/p}σ(P)σ(X)^{1/r₀}, 1/r₀ = 1−2/p = 2/p′−1. (∗)
*(a)* Now σ(X) ≥ 2^{4B′(k₁+1)}σ(P), so σ(X∖P) ≥ ½σ(X), and (1.1) for the disjoint sets P, X∖P in X gives w(P)^{1/p}σ(X)^{1/p′} ≤ C𝒬Lⁿ. By (∗)
  ν(P)μ(P) ≤ C(w(P)^{1/p}σ(X)^{1/p′})²σ(P)/σ(X) ≤ C𝒬²L^{2n}2^{−4B′k₁} ≤ C𝒬²r^{2n}, since L ≤ Cr_{k₁} = C2^{4k₁}r and B′ ≥ 2n.
*(b)* Now q := w(P)/w(X) ≤ 2^{−4B′(k₁+1)}, so w(X∖P) ≥ ½w(X), and (1.1) gives w(X)^{1/p}σ(P)^{1/p′} ≤ C𝒬Lⁿ. Let τ = σ(P)/σ(X). By (∗) ν(P)μ(P) ≤ C(w(X)^{1/p}σ(P)^{1/p′})²q^{2/p}τ^{−1/r₀} ≤ C𝒬²L^{2n}q^{2/p}τ^{−1/r₀}. If τ ≥ ½, this is ≤ C𝒬²L^{2n}q^{2/p} ≤ C𝒬²L^{2n}q^{1/(p−1)}, because p ≥ 2. If τ < ½, then σ(X∖P) ≥ ½σ(X), and as in (a) also ν(P)μ(P) ≤ C𝒬²L^{2n}τ. The minimum of τ and q^{2/p}τ^{−1/r₀} is at most τ^{1−s}(q^{2/p}τ^{−1/r₀})^s for s = r₀/(1+r₀) = p/(2p−2), and this is q^{1/(p−1)}. In both cases ν(P)μ(P) ≤ C𝒬²L^{2n}2^{−4B′k₁/(p−1)} ≤ C𝒬²r^{2n}, since B′ ≥ 2n(p−1).
(1.3) *Hence* (ν×μ){(x,y) ∈ Q×Q : x ≠ y} ≤ 4C𝒬²ℓ(Q)^{2n}. Divide Q into finitely many cells and put every cell with probability ½ into E, otherwise into F = Q∖E: two points in different cells are separated in the right order with probability ¼. Let the cells shrink.
*Finite norms.* ‖T_{a,b}‖ < ∞ for all a < b. As in [B8], Lemma 2, it is enough to show ‖1_G∫_{G∖{x}}F dσ‖_{L^p(w)} ≤ C𝒬ℓ(G)ⁿ‖F‖_{L^p(σ)} for F ≥ 0 and cubes G. If no point carries more than half of σ(G) or of w(G), then G = E₁∪E₂ as in [B8], and (1.1) gives w(G)^{1/p}σ(G)^{1/p′} ≤ C𝒬ℓ(G)ⁿ. If σ({t}) > ½σ(G), then w(G∖{t})^{1/p}σ(G)^{1/p′} and w({t})^{1/p}σ(G∖{t})^{1/p′} are ≤ C𝒬ℓ(G)ⁿ by (1.1), which settles x ≠ t and x = t. If w({t}) > ½w(G) and σ({t}) ≤ ½σ(G), use w({t})^{1/p}σ(G∖{t})^{1/p′}, σ(G) ≤ 2σ(G∖{t}) and w(G∖{t}) ≤ w({t}). ∎

## B11.2. The tail at a point, L^p

**Lemma 1.** *For every t ∈ ℝⁿ:* σ({t})^{1/p′}(∫_{x≠t}|x−t|^{−np}dw)^{1/p} ≤ C𝒬, w({t})^{1/p}(∫_{y≠t}|y−t|^{−np′}dσ)^{1/p′} ≤ C𝒬.

*Proof.* By duality we prove the first claim. Let s := σ({t}) > 0, A_i = {2^i ≤ |x−t|_∞ < 2^{i+1}}, M_i = σ(Q(t,2^i)), i ∈ ℤ; M_i → s as i → −∞. Let λ ≥ 5 be a large integer that depends only on n, c₀, C₀, C₁; it is chosen before (2.2), where only these constants enter. The constants C in (2.1), (2.3) and in the end may depend on λ. For j ≥ 0 let I_j be the interval of the i ∈ ℤ with 4^js ≤ M_i < 4^{j+1}s, and I_j° the set of the i with [i−λ, i+2λ+1] ⊂ I_j. Every j has at most C numbers i ∈ I_j∖I_j°.
*(i) i ∈ I_j∖I_j°.* The sets A_i and Q(t,2^{i−1}) are disjoint; by (1.1) w(A_i)2^{−inp} ≤ C𝒬^pM_{i−1}^{−(p−1)}, (2.1)
so s^p2^{−inp}w(A_i) ≤ C𝒬^ps(s/M_{i−1})^{p−1}. For every l there are at most C such numbers i with 4^ls ≤ M_{i−1} < 4^{l+1}s (then i−1 ∈ I_l, so i ∈ I_l or i−1 = max I_l). So the sum over these i (all j) is ≤ C𝒬^ps.
*(ii) i ∈ I_j°.* Let i′ = sup I_j, R = Q(t,2^{i′−λ}) (if i′ = ∞, take i′ finite and let i′ → ∞ in the end); so A_i ⊂ R and σ(R) < 4^{j+1}s. For x ∈ A_i let N_i = Q(t,2^{i+λ})∖Q(t,2^{i−λ}) ⊂ R. For small a and T_a = T_{a,∞}
  T_a1_R(x) = ∫_{Q(t,2^{i−λ})}k(x,y)dσ(y)+T_a1_{N_i}(x)+∫_{R∖Q(t,2^{i+λ})}k(x,y)dσ(y).
On Q(t,2^{i−λ}) |k(x,y)−k(x,t)| ≤ C2^{−λ−in}; so the first term has absolute value ≥ 2c2^{−in}M_{i−λ} for large λ, c = c(n,c₀); the third one is ≤ C2^{−(i+λ)n}4^{j+1}s ≤ c2^{−in}M_{i−λ}, because M_{i−λ} ≥ 4^js and λ is large. Hence
  c2^{−in}4^js ≤ |T_a1_R(x)|+|T_a1_{N_i}(x)|, x ∈ A_i. (2.2)
Cover A_i by at most C cubes Q of side ρ = 2^{i−λ−3} that meet A_i; then 3Q ⊂ N_i, and by the local test and (1.1) for the disjoint sets Q, N_i∖3Q
  ∫_Q|T_a1_{N_i}|^pdw ≤ C∫_Q|T_a1_{3Q}|^pdw+Cρ^{−np}σ(N_i∖3Q)^pw(Q) ≤ C𝒬^pσ(3Q)+C𝒬^pσ(N_i) ≤ C𝒬^pσ(N_i). (2.3)
A point lies in at most 2λ of the sets N_i ⊂ R. Take the p-th power of (2.2), integrate over A_i, sum over i ∈ I_j°, and use the local test for R:
  Σ_{i∈I_j°}(4^js)^p2^{−inp}w(A_i) ≤ C∫_R|T_a1_R|^pdw+C𝒬^pσ(R) ≤ C𝒬^p4^{j+1}s
(first for finitely many i, then a → 0). So Σ_{i∈I_j°}s^p2^{−inp}w(A_i) ≤ C𝒬^ps4^{−j(p−1)}. Sum over j. ∎

So [A], (1.1), holds with 𝒜 replaced by C𝒬. With this number in the definition of ℓ_t and h, everything in [A], 1.2 (after (1.1)), Lemma 1.1 and 1.3 remains true: |T−T̃| is dominated by a positive operator of norm ≤ C𝒬, T = T_{a,b}, and T̃, T̃* satisfy the local quadratic tests with the constant C𝒬.

## B11.3. The weighted tail at a point

By duality let p ≥ 2. Let D = {t : σ({t})w({t}) > 0} and ℓ_t, h as in [A], 1.2, with 𝒜 replaced by C𝒬. *Weights:* as in [B8], 3.1 (u = v = 1 if p = 2), but Lemma 2.2 of [A] is applied for w to the 3ⁿ+2 families 𝒮^α, 𝒟′ and {J° : J ∈ 𝒟′} (as in [A], 4.1), and with a longer list of pairs in Lemma 2.3 of [A]: ℱ consists of the pairs (1_R|T_{α,β}1_R|,1_R), (1_R|T̃1_R|,1_R), R ⊂ X a cube, 0 < α < β, and (σ({t})ℓ_t^{−n}1_{{t}},1_{{t}}), t ∈ D; 𝒢 of the pairs (1_R|T*_{α,β}1_R|,1_R), (1_R|T̃*1_R|,1_R). The hypothesis of that lemma holds with H = C𝒬; for the pairs with the points t it is the identity w({t})σ({t})^pℓ_t^{−np} = (C𝒬)^pσ({t}). So [B8], (3.1)–(3.4), hold, (3.2) also for T̃, T̃*, and, with μ_t = μ({t}), ν_t = ν({t}),
  ν_tμ_t = v(t)w({t})σ({t})/u(t) ≤ C𝒬²ℓ_t^{2n}, t ∈ D. (3.1)
*In this section μ, ν are restricted to [−L,L]ⁿ after the weights are chosen; in (3.2)–(3.4) of [B8] they are measures on X.*

**Lemma 2.** *For all t ∈ [−L,L]ⁿ and ϱ > 0*
  μ(Q(t,ϱ))∫_{|x−t|_∞>ϱ}|x−t|^{−2n}dν(x) ≤ C𝒬², ν(Q(t,ϱ))∫_{|y−t|_∞>ϱ}|y−t|^{−2n}dμ(y) ≤ C𝒬².

*Proof.* First claim. Let σ(Q(t,ϱ)) > 0, ϱ = 2^{i₀} (replace ϱ by a comparable number of this form; the shell that is added is estimated by (1.2)), E = Q(t,ϱ), A_i as above, i ≥ i₀, M_i = σ(Q(t,2^i)∩X), I_j = {i ≥ i₀ : 4^jM_{i₀} ≤ M_i < 4^{j+1}M_{i₀}}, I_j° as above, with [i−λ,i+2λ+1] ⊂ I_j and in addition 2^{i+2λ+1} ≤ L. Only the i with 2^i ≤ 2L matter.
*(i) i ∉ ⋃I_j°.* If i < i₀+5, then ν(A_i∖E)μ(E) ≤ C𝒬²2^{2in} by (1.2). Let i ≥ i₀+5. There is a cube S of one of the 3ⁿ systems 𝒮^α of [B8], 3.1, with Q(t,2^{i−5}) ⊂ S ⊂ Q(t,2^{i−1}). By (1.2) ν(A_i)μ(S) ≤ C𝒬²2^{2in}, and by (3.4) of [B8] and the Cauchy–Schwarz inequality
  μ(E) ≤ Cσ(E)σ(S)/u(S) ≤ C(σ(E)/σ(S))μ(S) ≤ C(M_{i₀}/M_{i−5})μ(S). (3.2)
So 2^{−2in}ν(A_i)μ(E) ≤ C𝒬²M_{i₀}/M_{i−5}. For every l there are at most C of these i with i−5 ∈ I_l (they lie at a distance ≤ C from an end of an interval I_j, or 2^i ≥ cL). So the sum over these i is ≤ C𝒬²Σ_l4^{−l}.
*(ii) i ∈ I_j°.* Let i′ = max I_j, or the largest i ∈ I_j with 2^i ≤ L, and R = Q(t,2^{i′−λ}). As in the proof of Lemma 1, now with the exponent 2, the measure ν and (3.2) of [B8],
  Σ_{i∈I_j°}(4^jM_{i₀})²2^{−2in}ν(A_i) ≤ C∫_R|T_a1_R|²dν+CΣ_iΣ_Q∫_Q|T_a1_{N_i}|²dν ≤ C𝒬²u(R);
here ∫_Q|T_a1_{3Q}|²dν ≤ C𝒬²u(3Q), and for F = N_i∖3Q, ρ^{−2n}σ(F)²ν(Q) ≤ ρ^{−2n}μ(F)ν(Q)u(F) ≤ C𝒬²u(F) by (1.2). Let S be a cube of one of the systems 𝒮^α with R ⊂ S, ℓ(S) ≤ 12·2^{i′−λ}; since λ ≥ 5, S ⊂ Q(t,2^{i′}), so σ(S) < 4^{j+1}M_{i₀}. By (3.4) of [B8] μ(E)u(R) ≤ Cσ(E)σ(S)u(R)/u(S) ≤ CM_{i₀}·4^{j+1}M_{i₀}. Hence μ(E)Σ_{i∈I_j°}2^{−2in}ν(A_i) ≤ C𝒬²4^{−j}. Sum over j.
*Second claim.* The same proof with T*, w, v^{−1}, ν in place of T, σ, u, μ. Instead of (3.2) use ν(E) ≤ C(w(E)/w(S))^θν(S) ([B8], (3.3)), and in (ii) ν(E)v^{−1}(S) ≤ C(w(E)/w(S))^θν(S)·w(S)²/ν(S) = C(w(E)/w(S))^θw(S)². So the factors 4^{−l}, 4^{−j} become 4^{−θl}, 4^{−θj}. (In (ii) w(E)/w(S) ≤ C4^{−j}, because R ⊂ S and w(R) ≥ 4^jw(E).) ∎

## B11.4. End of the proof

We follow [B8], B8.4, and [B7], Section B7.2a, with Λ := 𝒬. The facts used there are now available:
– *[A], Lemma 4.1 (b)* is (1.3).
– *[A], Lemma 4.1 (a):* ν{x : |x−c_I| ≤ λ₀ℓ(I), h(x) < ℓ(I)}μ(I) ≤ C𝒬²ℓ(I)^{2n}: the pairs x ≠ y give (1.3), the pairs x = y give Σν_tμ_t over the t ∈ D∩I with ℓ_t < ℓ(I). By (3.1) and because by [A], (1.2), the t with 2^{−i−1}ℓ(I) ≤ ℓ_t < 2^{−i}ℓ(I) have mutual distances ≥ c2^{−i}ℓ(I), this sum is ≤ C𝒬²Σ_i2^{in}2^{−2in}ℓ(I)^{2n} ≤ C𝒬²ℓ(I)^{2n}.
– *[A], Lemma 4.1 (c)* follows from Lemma 2, and from (1.2) for the points between the ball and the cube (the two sets of points are disjoint). For ϱ → 0 Lemma 2 gives μ_t∫_{x≠t}|x−t|^{−2n}dν ≤ C𝒬², ν_t∫_{y≠t}|y−t|^{−2n}dμ ≤ C𝒬²; these are the second integrals of [A], (4.1), (4.2), for the "cube" {t}: multiply the first one by σ({t})²/μ_t = u(t)σ({t}), the second one by w({t})²/ν_t = v(t)^{−1}w({t}).
– *[A], (P3), case (F):* A_P²b(P) = σ(P)²ν(P°)/(𝒬²ℓ(P)^{2n}) ≤ u(P)μ(P)ν(P°)/(𝒬²ℓ(P)^{2n}) ≤ Cu(P) by (a). (P4), and (P3) in case (B), as in [A].
– *Tests on the nodes:* [B7], B7.2a, Step 1 uses the local tests for T̃* and [A], Lemmas 4.1 (b), (c), 4.2; Lemma 4.2 (Hardy's inequality) needs only Lemma 4.1 (c). Step 2, [A], 7.3 (ii), uses the second integral for {t} and Lemma 4.1 (a). Step 3 uses (1.3) and the tests.
The other places where 𝒜 occurs in [A], Sections 1–8, and [B7] are those of the table in [B8], B8.4 (Lemmas 4.1 (a), (b), (P3), (P4), finiteness of the norm; see 1.1 above), and |T−T̃| (Lemma 1). So ‖T̃‖ ≤ C𝒬 and ‖T_{a,b}‖ ≤ ‖T̃‖+C𝒬 ≤ C𝒬, uniformly in a, b. ∎

## B11.5. Text for the sheet, ledger

```latex
\begin{theorem}[non-degenerate kernels, all $p$, arbitrary measures]\label{t:locall}
Let $1<p<\infty$, let $k$ satisfy \eqref{e:size} with derivatives of all orders and $|k(x,y)|\ge c_0|x-y|^{-n}$ (values in $\C^m$ are allowed), and let $\sigma,w$ be any positive locally finite measures; common point masses are allowed. Then $N_p=\sup_{a,b}\|T_{a,b}\|_{L^p(\sigma)\to L^p(w)}$ is comparable with the least constant $C$ such that for all finite families of cubes $Q_i$, numbers $c_i$ and $0<a_i<b_i$
\[
\Big\|\Big(\sum_i|c_i|^2\mathbf 1_{Q_i}|T_{a_i,b_i}\mathbf 1_{Q_i}|^2\Big)^{1/2}\Big\|_{L^p(w)}\le C\Big\|\Big(\sum_i|c_i|^2\mathbf 1_{Q_i}\Big)^{1/2}\Big\|_{L^p(\sigma)}
\]
and the dual inequality for $T'_{a_i,b_i}$, $(w,\sigma,p')$ hold. For $p=2$ it is enough to take one cube at a time.
\end{theorem}
```

(If the sheet has already the version without common point masses with further parts, it is enough to replace there "without common point masses" by "common point masses are allowed"; parts that follow from [B7], Theorem B16 (local tests together with the two-weight A_p condition for general kernels), hold for all pairs of measures too.)

*Sources.* The method of Lemmas 1 and 2 (groups of scales according to the size of σ(Q(t,2^i)), the local test on the largest cube of a group and on small cubes with bounded overlap, a geometric series over the groups) is that of J. Li, C.-Y. Shen, A. Volberg, B. Wick, arXiv:2612.32079, proof of Lemma 2.1, Step 2 (p = 2), and of J. Li, E. T. Sawyer, C.-Y. Shen, B. Wick, arXiv:2612.37913, Section 2.3 (p ≠ 2), both for the vector of the Riesz transforms; these articles are unrefereed and are not used here. In the present case the direction of k(x,t) is not known; therefore the masses in the neighbouring scales are not made small but are estimated by local tests on small cubes, and this works for every non-degenerate kernel. For the vector of the Riesz transforms the theorem is known for all pairs of measures, with the same truncation in all terms (arXiv:2612.37913, Theorem 1.1).

| Claim | Status | Rests on |
|---|---|---|
| Lemma 1 (tail at a point in L^p from local tests) | proved | (1.1), that is Lemma 2 of [B8] |
| Lemma 2 (weighted tail at a point) | proved | (1.2), [B8], (3.2)–(3.4) |
| Theorem B22 | proved | [A], [B7] (B7.2a), [B8] |

*Points to attack.* (1) (2.2): the masses between the scales 2^{−λ+i} and 2^{λ+i} are not small, they are moved to the other side and estimated by local tests on small cubes, (2.3). (2) The count of the exceptional scales i. (3) (3.2): the comparison of μ(E) with μ(S) uses (A₁) on S only, S disjoint from A_i. (4) The list of the uses of tails at common point masses in [A] and [B7]. (5) p = 2: u = v = 1, θ = 1.
