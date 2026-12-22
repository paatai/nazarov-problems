Curated by Paata Ivanisvili

# N067(b) and N066: exponential upper bounds for basin counts by chains of slow cells, and a lower bound exp(−Cm log m) for N067(b)

Target `basin-counts-chains`. Constructor A. Started Monday 21 December 2026, 21:54 PT; this version 23:15 PT.

**Status: PROVED (awaiting hostile audit and blind reconstruction); a partial answer to both questions.**
(N067(b)) For the number M of basins that meet at a typical local maximum, exp(−C m log m) ≤ P⁰{M ≥ m} ≤ C e^{−cm} for m ≥ 2. So −log P⁰{M ≥ m} = m^{1+o(1)}, and only a factor log m is left open. Before: exp(−Cm²) ≤ P⁰{M ≥ m} ≤ C exp(−c√m (log m)^{3/2}).
(N066) For the number N_z of neighbours of the basin of z, P{N_z ≥ N} ≤ C e^{−cN}. Before: C exp(−c√N (log N)^{3/2}). The lower bound exp(−½N² log N − 4N²) is unchanged, so the order in N066 stays open.
All constants are absolute and not explicit.

---

## 1. Claims

> **Notation.** ξ_0, ξ_1, … independent standard complex Gaussian variables (density π^{−1}e^{−|u|²}); f(z) = Σξ_kz^k/√k!; 𝒵_f its zero set; U = log|f| − ½|z|². A *gradient curve* is a maximal trajectory of dZ/dτ = −∇U(Z) in ℂ∖𝒵_f; it *starts* at p if Z → p backwards in time, and *terminates* at p if Z → p forwards. B(a) = {a} ∪ {z : the gradient curve through z terminates at a}, a ∈ 𝒵_f, is the basin of a. Two basins are neighbours if they share a boundary gradient curve; N_z is the number of basins that are neighbours of the basin containing z. For a local maximum p of U, M(p) is the number of basins B(a) with p in the closure of B(a). The local maxima form a stationary point process of intensity 1/(3π); P⁰ is its Palm probability, i.e. P⁰{M ≥ m} = 3π·E #{p ∈ [0,1)² local maximum of U : M(p) ≥ m}.
>
> **Theorem 1.** There are absolute constants C, c > 0 with P{N_z ≥ N} ≤ C e^{−cN} for all z ∈ ℂ and N ≥ 1.
>
> **Theorem 2.** There are absolute constants C, c > 0 with e^{−C m log m} ≤ P⁰{M ≥ m} ≤ C e^{−cm} for all integers m ≥ 2.
>
> **Theorem 3 (chains).** Call *gradient arc* the closure of a connected piece of a gradient curve that has limits at both ends (or a single point). Let 𝒦_N be the event that there is a compact connected set K ⊂ ℂ such that (K1) K meets [0,1]²; (K2) K contains at least N zeros of f; (K3) there is a point o ∈ K such that for every z ∈ K there are a point q and gradient arcs β_1 from z to q and β_2 from q to o. Then P*(𝒦_N) ≤ C e^{−cN} for N ≥ 1 (P* = outer probability), with absolute C, c > 0.
>
> **Proposition 4 (deterministic).** Let f be such that its zeros are simple, every basin has area π and the basins cover ℂ up to a null set. If p is a local maximum of U and A(p) is the set of points whose gradient curve starts at p, then M(p) ≥ |A(p)|/π.

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Theorem 3 | [proved], §§3–5 |
| Theorem 1 (from Theorem 3) | [proved], §6.1 |
| Theorem 2, upper bound (from Theorem 3 and a finite second moment) | [proved], §6.2 |
| Proposition 4; Theorem 2, lower bound | [proved], §7 |
| The exact order in N067(b) (between m and m log m) | not claimed; heuristics for m log m in §8 |
| The order in N066 | not claimed; heuristics for N^{3/2} in §8 |

## 3. Facts used and notation
[NSV] = F. Nazarov, M. Sodin, A. Volberg, *Transportation to random zeroes by the gradient flow*, Geom. Funct. Anal. 17 (2007) 887–935; numbers of arXiv:math/0510654v3. [Iva] = the project's paper `paper/gef-basins/main.tex`.

C, c > 0 are absolute constants that may change. ‖z‖ = max(|Re z|,|Im z|), Q(v,s) = {z : ‖z−v‖ ≤ s}, ∂Q(v,s) = {‖z−v‖ = s}. For w ∈ ℤ[i], S_w = {w+x+iy : −½ ≤ x,y < ½}; these *unit cells* partition ℂ. Two points of ℤ[i] are *adjacent* if their ‖·‖-distance is 1; *connected* subsets of ℤ[i] refer to this graph (degree 8).

**(F1)** For w ∈ ℂ let T_wf(ζ) = f(w+ζ)e^{−ζw̄−|w|²/2} = Σ_kξ_k(w)ζ^k/√k!. T_wf has the law of f, so (ξ_k(w))_k are independent standard complex Gaussian for fixed w; U(w+ζ) = log|T_wf(ζ)| − ½|ζ|² ([NSV], Lemmas 2.4, 2.6). For w' ≠ w'': |E ξ_j(w')ξ̄_k(w'')| ≤ 5^{(j+k)/2}e^{−|w'−w''|²/4} ([NSV], Lemma 3.1).
**(F2)** Put f♭(z) = f(z)e^{−|z|²/2}, f♯(z) = (f'(z)−z̄f(z))e^{−|z|²/2}. Then |f♭| = e^U, and off 𝒵_f, |∇|f♭|| = e^U|∇U| = |f♯|, because ∇U = conj(f'/f) − z. Moreover |f♯(w+ζ)| = |(T_wf)'(ζ)−ζ̄T_wf(ζ)|e^{−|ζ|²/2}. For every z, f♯(z) and f♭(z) are standard complex Gaussian, |E f♭(z)conj f♭(z')| = e^{−|z−z'|²/2} and |E f♯(z)conj f♯(z')| = |1−|z−z'|²|e^{−|z−z'|²/2} ([NSV], Claim in the proof of Lemma 5.2).
**(F3)** Let β be a gradient arc. Then e^U is continuous and monotone along β, and by (F2), ∫_{β'}|f♯| dℋ¹ = |e^{U(end)}−e^{U(start)}| ≤ sup_{β'}e^U for every sub-arc β' of β.
**(F4)** Almost surely: all zeros are simple, all critical points are nondegenerate and do not accumulate, every gradient curve is bounded and has limits at both ends (critical points or zeros), there are no saddle connections, every basin is bounded by finitely many gradient curves and has area π, the basins cover ℂ up to a null set, and only finitely many ascending separatrices end at each local maximum. ([NSV], Theorem 1.2, Lemma 7.2; [Iva], Proposition "global" and §"Neighbours, sectors and bridges", where the set of such f is called 𝒫₀; it contains a Borel set of full measure.)
**(F5)** The number of connected sets of n points of ℤ[i] that contain a given point is ≤ 8^{2n} ≤ e^{5n}: such a set has a spanning tree, which is traversed by a closed walk of ≤ 2n steps from the given point.

**Lemma 1 (separated points).** Let z_1,…,z_n ∈ ℂ, |z_i−z_j| ≥ 10 for i ≠ j, a_j > 0, and g = f♭ or g = f♯. Then P{|g(z_j)| ≤ a_j, j ≤ n} ≤ 2^nΠa_j². The joint density of (g(z_1),…,g(z_n)) is at most (2/π)^n.
*Proof.* At most (2k+3)² of the points satisfy 10k ≤ |z_j−z_i| < 10(k+1) (disjoint discs of radius 5 in a disc of radius 10k+15), and t ↦ (1+t²)e^{−t²/2} decreases for t ≥ 1. So the off-diagonal row sums of the covariance matrix Γ are ≤ Σ_{k≥1}(2k+3)²(1+100k²)e^{−50k²} ≤ ½; the diagonal entries are 1. By Gershgorin's theorem all eigenvalues are ≥ ½, so det Γ ≥ 2^{−n}, and the density of a complex Gaussian vector is at most π^{−n}(det Γ)^{−1}. ∎

**Lemma 2 (sizes).** Let X_w = Σ_k9^{−k}|ξ_k(w)|². (i) |T_wf(ζ)| ≤ X_w^{1/2}e^{9|ζ|²/2}. (ii) There is λ_0 ∈ (0,1) such that E exp(λ_0Σ_{j≤n}X_{w_j}) ≤ e^n for all n and all distinct w_1,…,w_n ∈ ℤ[i].
*Proof.* (i) Cauchy–Schwarz with Σ9^k|ζ|^{2k}/k! = e^{9|ζ|²}. (ii) Consider the Gaussian vector Y = (3^{−k}ξ_k(w_j))_{j≤n,k≤k_0}. By (F1) the absolute row sums of its covariance matrix are ≤ S_0 := 1+Σ_{w∈ℤ[i]}e^{−|w|²/4}Σ_k(√5/3)^k < ∞, since √5/3 < 1; so its eigenvalues σ_i lie in [0,S_0]. For λ_0 = 1/(4S_0), E e^{λ_0|Y|²} = Π(1−λ_0σ_i)^{−1} ≤ exp(2λ_0Σσ_i) ≤ exp(2λ_0·(9/8)n) ≤ e^n. Let k_0 → ∞. ∎

**Lemma 3 (zeros).** Let n_w be the number of zeros of f in the closed disc D̄(w,1) ⊃ S_w. There are λ_1 ∈ (0,1) and C_1 such that E exp(λ_1Σ_{j≤m}n_{w_j}) ≤ e^{C_1m} for all m and all distinct w_1,…,w_m ∈ ℤ[i].
*Proof.* By Jensen's formula for T_wf on |ζ| = e and Lemma 2(i), n_w ≤ log max_{|ζ|=e}|T_wf| − log|ξ_0(w)| ≤ ½X_w+34+log⁺(1/|ξ_0(w)|) (we used ½log x ≤ ½x). Let λ_1 = min(λ_0,1/200). By the Cauchy–Schwarz inequality and Lemma 2, E e^{λ_1Σn_{w_j}} ≤ e^{34m}·e^{m/2}·(E Π_jh(w_j)^{2λ_1})^{1/2}, h(w) = max(1,|ξ_0(w)|^{−1}). Split {w_j} into its intersections J_1,…,J_{100} with the classes of ℤ[i] mod 10ℤ[i]. By Hölder's inequality with 100 exponents 100 and 200λ_1 ≤ 1, E Π_jh(w_j)^{2λ_1} ≤ Π_i(E Π_{w∈J_i}h(w))^{1/100}. The points of J_i have mutual distances ≥ 10, and |ξ_0(w)| = |f♭(w)|; expanding h ≤ 1+|ξ_0|^{−1}1_{|ξ_0|≤1} and using the density bound of Lemma 1 for every subset, E Π_{w∈J_i}h(w) ≤ (1+(2/π)∫_{|u|≤1}|u|^{−1}dm(u))^{|J_i|} = 5^{|J_i|}. ∎

## 4. Slow cells
For w ∈ ℤ[i] and ϱ ∈ [½,3/2] let m_w(ϱ) = min_{∂Q(w,ϱ)}|f♯| and I_w = ∫_{1/2}^{3/2}m_w(ϱ)dϱ.

**Lemma 4 (deterministic).** If a gradient arc γ meets S_w and is not contained in Q(w,3/2), then ∫_{γ∩Q(w,3/2)}|f♯|dℋ¹ ≥ I_w.
*Proof.* γ is connected, so it meets ∂Q(w,ϱ) for every ϱ ∈ (½,3/2). The function z ↦ ‖z−w‖ is 1-Lipschitz, so by the area formula on the curve the left side is ≥ ∫_{1/2}^{3/2}Σ_{z∈γ∩∂Q(w,ϱ)}|f♯(z)|dϱ ≥ I_w. ∎

**Lemma 5 (slow cells are rare).** There is C_2 such that for ε ∈ (0,½], n ≥ 1 and w_1,…,w_n ∈ ℤ[i] with |w_i−w_j| ≥ 20 for i ≠ j, P{I_{w_j} ≤ ε for all j} ≤ (C_2ε^{1/4})^n.
*Proof.* On Q(w,3/2) ⊂ D(w,2.2), Lemma 2(i) and Cauchy's estimates for T_wf, (T_wf)', (T_wf)'' show that |f♯| is Lipschitz with constant ≤ C_3X_w^{1/2}, C_3 ≥ 1. If I_w ≤ ε, then the set of ϱ with m_w(ϱ) ≤ 2ε has measure ≥ ½, so 1{I_w ≤ ε} ≤ 2∫1{m_w(ϱ) ≤ 2ε}dϱ. Let Λ = L(1+log(1/ε)) with L ≥ 1 to be chosen. Let N_ϱ(w) be an ε-net of ∂Q(w,ϱ) with ≤ 13/ε points. If X_w ≤ Λ² and m_w(ϱ) ≤ 2ε, some point z of N_ϱ(w) has |f♯(z)| ≤ 2ε+C_3Λε ≤ 3C_3Λε.
Decompose according to J = {j : X_{w_j} > Λ²}. If |J| ≥ n/2, then by Lemma 2(ii) and Chebyshev's inequality the event {X_{w_j} > Λ², j ∈ J} has probability ≤ e^{(1−λ_0Λ²)|J|} ≤ ε^{n/4} if L is a large absolute constant. If |J| < n/2, let n' = n−|J| ≥ n/2; the probability that I_{w_j} ≤ ε and X_{w_j} ≤ Λ² for all j ∉ J is at most
 2^{n'}∫…∫P{∀j∉J ∃z∈N_{ϱ_j}(w_j) : |f♯(z)| ≤ 3C_3Λε}Πdϱ_j ≤ 2^{n'}(13/ε)^{n'}2^{n'}(3C_3Λε)^{2n'} = (468C_3²Λ²ε)^{n'},
by the union bound over the choices of the points and Lemma 1 (points in Q(w_i,3/2), Q(w_j,3/2), i ≠ j, have distance ≥ 20−5 ≥ 10). As Λ²ε ≤ C_4ε^{1/2}, this is ≤ (C_5ε^{1/2})^{n'} ≤ (C_5ε^{1/4})^{n} with C_5 ≥ 1, unless C_5ε^{1/2} > 1, in which case the claim is trivial for C_2 ≥ C_5. Summing over the ≤ 2^n sets J proves the lemma. ∎

## 5. Proof of Theorem 3
Let R ≥ 101 be an odd integer, to be fixed below as an absolute constant. For u ∈ ℤ[i] let S^R_u = Ru+[−R/2,R/2)² (coordinates), the *R-cell* of u; it is the union of the R² unit cells S_w with ‖w−Ru‖ ≤ (R−1)/2. Let W_u = ℤ[i]∩Q(Ru,2R), |W_u| = (4R+1)². Let K be a set as in 𝒦_N, and 𝒰 = {u : K∩S^R_u ≠ ∅}, a finite set. **𝒰 is connected:** otherwise 𝒰 = 𝒰_1⊔𝒰_2 without adjacent pairs, and the closures of the unions of the R-cells of 𝒰_1 and of 𝒰_2 are disjoint compact sets that cover K and both meet K. By (K1), 𝒰 contains one of the 9 points u with ‖u‖ ≤ 1. Put n = |𝒰|.

**Step 1: 𝒰 is not small.** The N zeros in K lie in the n R² unit cells contained in the R-cells of 𝒰. By (F5), Lemma 3 and Chebyshev's inequality, for given n the probability that such a set 𝒰 exists is ≤ 9e^{5n}e^{−λ_1N+C_1R²n}. Let η = λ_1/(2(C_1R²+5)). Summing over n ≤ ηN we get: outside an event of probability ≤ Ce^{−λ_1N/2}(1+ηN) one has n > ηN.

**Step 2: slow or high cells.** Let u ∈ 𝒰 with ‖o−Ru‖ > 2R; this excludes at most 25 points u. Choose z ∈ K∩S^R_u and q, β_1, β_2 as in (K3). If ‖q−Ru‖ ≥ R, then β_1 contains a sub-arc in {R/2 ≤ ‖·−Ru‖ ≤ R} that joins the two boundary squares. If ‖q−Ru‖ < R, then β_2 contains a sub-arc in {R ≤ ‖·−Ru‖ ≤ 2R} that joins the two boundary squares. In both cases there is a gradient arc γ_u ⊂ Q(Ru,2R) along which ‖·−Ru‖ varies by at least R/2. So one of the two coordinates varies by at least R/2 on γ_u, and the set 𝒞(γ_u) = {w ∈ ℤ[i] : S_w∩γ_u ≠ ∅} ⊂ W_u, which is connected by the argument above, has at least p := ⌈R/2⌉ elements. Let 𝒞_u be a connected subset of 𝒞(γ_u) with exactly p elements (remove leaves of a spanning tree). As the ‖·‖-diameter of γ_u is ≥ R/2 > 3, γ_u is not contained in any Q(w,3/2). By Lemma 4 and (F3), and since a point lies in at most 16 of the squares Q(w,3/2), w ∈ ℤ[i],
 Σ_{w∈𝒞_u}I_w ≤ 16∫_{γ_u}|f♯|dℋ¹ ≤ 16E_u, E_u := sup_{Q(Ru,2R)}e^U.
Put ε = 64(log R)/R. *If E_u ≤ log R,* then at most 16E_u/ε ≤ R/4 ≤ p/2 of the w ∈ 𝒞_u have I_w > ε, so at least R/4 of them satisfy I_w ≤ ε; call u *slow*. *If E_u > log R,* call u *high*; then there is z ∈ Q(Ru,2R) with |f♭(z)| > log R; let z ∈ S_w, so that w ∈ W_u^+ := ℤ[i]∩Q(Ru,2R+1) and |z−w|² ≤ ½. By Lemma 2(i), |f♭(z)| = |T_wf(z−w)|e^{−|z−w|²/2} ≤ e²X_w^{1/2}, so X_w ≥ e^{−4}log²R.

**Step 3: union bound.** Fix a connected 𝒰 with |𝒰| = n ≥ 50, and suppose that at least n−25 ≥ n/2 of its elements are slow or high. One of the 25 classes of ℤ[i] mod 5ℤ[i] contains at least n/50 of these, and at least half of these are slow, or at least half of these are high. So with n_1 = ⌈n/100⌉ there is 𝒰_1 ⊂ 𝒰, |𝒰_1| = n_1, contained in one class mod 5ℤ[i] and consisting of slow points only or of high points only. For u ≠ u' in 𝒰_1, ‖Ru−Ru'‖ ≥ 5R, so the squares Q(Ru,2R+1), Q(Ru',2R+1) have distance ≥ R−2 ≥ 20.
*High points.* There are w_u ∈ W_u^+ (u ∈ 𝒰_1), pairwise distinct, with X_{w_u} ≥ e^{−4}log²R. For given w_u this has probability ≤ exp(n_1−λ_0e^{−4}(log R)²n_1) by Lemma 2(ii). The number of choices is ≤ 2^n(4R+3)^{2n_1}.
*Slow points.* For u ∈ 𝒰_1 there is a connected set 𝒞_u ⊂ W_u of p points and a subset of ≥ R/4 points with I_w ≤ ε; one of the 400 classes mod 20ℤ[i] contains at least p_1 := ⌈R/1600⌉ of these. The number of choices of 𝒰_1, of the sets 𝒞_u and of p_1 such points in each is ≤ 2^n((4R+1)²e^{5p}2^p)^{n_1}. For given choices we have n_1p_1 points of ℤ[i] with mutual distances ≥ 20 and I_w ≤ ε at each of them; by Lemma 5 this has probability ≤ (C_2ε^{1/4})^{n_1p_1}.
Altogether, for fixed 𝒰 the probability is at most
 2^n[(4R+3)²e^{1−λ_0e^{−4}(log R)²}]^{n_1}+2^n[(4R+1)²e^{6R}(C_2(64(log R)/R)^{1/4})^{R/1600}]^{n_1}.
The logarithm of each bracket tends to −∞ as R → ∞: the first because λ_0e^{−4}(log R)² dominates 2 log(4R+3); the second because R^{−1}log[…] ≤ 7+(1/1600)(log C_2−¼log(R/(64 log R)))+o(1) → −∞. **Fix R** such that both brackets are ≤ e^{−1000}. Then the probability is ≤ 2·2^ne^{−10n} ≤ 2e^{−9n}. By (F5) the probability that a connected 𝒰 exists that contains one of 9 given points, has n elements and the property above is ≤ 18e^{−4n}.

**Step 4: conclusion.** Let 𝒦_N occur, N ≥ N_0 := 50/η. By Step 1, n > ηN ≥ 50 outside an event of probability ≤ Ce^{−cN}; by Steps 2 and 3 the rest has probability ≤ Σ_{n>ηN}18e^{−4n} ≤ 20e^{−4ηN}. All events in the union bounds are measurable (they involve X_w, n_w, I_w only) and contain 𝒦_N up to a null set, so P*(𝒦_N) ≤ Ce^{−cN}; for N < N_0 enlarge C. ∎

## 6. Upper bounds

### 6.1 Theorem 1
The law of N_z does not depend on z; let z = 0. Let f be as in (F4) and let 0 lie in a basin B(a), as is the case almost surely. Suppose that B(a) has N distinct neighbours B(b_1),…,B(b_N). By [Iva], Lemma "NS", for every k there is a saddle s_k of U such that one of the two nonconstant gradient curves that start at s_k terminates at a and the other one at b_k. Let K be the union of the closed arcs from s_k to a and from s_k to b_k (k ≤ N) and of the closed arc from 0 to a. K is compact, connected, contains 0 and the N distinct zeros b_k. With o = a, (K3) holds: a point of the arc from s_k to b_k is joined to s_k by one gradient arc and s_k to a by another one; all other points are joined to a by one gradient arc. So {N_0 ≥ N} ⊂ 𝒦_N up to a null set, and Theorem 3 gives Theorem 1. ∎

### 6.2 Theorem 2, upper bound
Let f be as in (F4), p ∈ [0,1)² a local maximum and M(p) ≥ m. For small η let V_η be the component of {U > U(p)−η} that contains p. By [Iva], Lemma "sectors", a basin has p in its closure if and only if it contains one of the finitely many sectors into which the ascending separatrices ending at p divide V_η, and every gradient curve through a point of V_η∖{p} starts at p. So there are m distinct zeros a_1,…,a_m and gradient curves that start at p and terminate at a_i. The union K of their closures is compact and connected, meets [0,1]² and contains m zeros of f; (K3) holds with o = p and one gradient arc. Hence, with Y_m = #{p ∈ [0,1)² local maximum : M(p) ≥ m} and X = #{local maxima in [0,1)²}, Y_m ≤ X·1_{𝒦_m}, and for a measurable set A ⊃ 𝒦_m with P(A) = P*(𝒦_m)
 P⁰{M ≥ m} = 3πE Y_m ≤ 3π(E X²)^{1/2}P(A)^{1/2} ≤ C e^{−cm},
because E X² < ∞: the critical points of U are zeros of the Gaussian field f'−z̄f: ℝ² → ℝ², and Theorem 1.1 of L. Gass, M. Stecconi, Probab. Theory Related Fields 190 (2024) 1167–1197, applies (its hypotheses are checked in the project's record `targets/maxima-basin-tails`, Lemma 4.2). ∎

## 7. Lower bound in Theorem 2

**Proof of Proposition 4.** A(p) is measurable (it is open, or see [Iva], §"Gradient curves"). Almost every z ∈ A(p) lies in a basin B(a), z ≠ a. The gradient curve through z lies in B(a) and starts at p, so p is in the closure of B(a). Hence A(p) is covered, up to a null set, by the M(p) basins whose closure contains p. Each has area π. ∎

Let R be a large integer, n = R², d = (log R)^{1/2}, D = d+1 (so D² ≤ 4 log R), and
 F(z) = (n!)^{−1/2}z^ne^{z/R}, 𝒜 = {R−D ≤ |z| ≤ R+D}, S = {R−d ≤ |z| ≤ R+d, |arg z| ≤ π−1/10}.

**Lemma 6 (a robust maximum with a large ascending set).** Let R ≥ R_1 and let f be an entire function with |f/F−1| ≤ R^{−3} on 𝒜. Then U = log|f|−½|z|² has exactly one critical point p in S. It is a nondegenerate local maximum, |p−R| ≤ ½, and S ⊂ A(p)∪{p}.
*Proof.* Let h = f/F−1. By Cauchy's estimates with radius 1, |h'| ≤ R^{−3}, |h''| ≤ 2R^{−3} on S. So with g = log(1+h) (locally), |g'| ≤ 2R^{−3} and |g''| ≤ 5R^{−3} on S. f has no zeros in S and ∇U = n/z̄−z+1/R+conj(g'). At z = re^{iθ} write ∇U = G_re^{iθ}+G_θie^{iθ}. As 1 = cosθ·e^{iθ}−sinθ·ie^{iθ},
 (7.1) G_r = (R²−r²)/r+(cosθ)/R+O(2R^{−3}), G_θ = −(sinθ)/R+O(2R^{−3}).
*S is invariant for the ascending flow dz/dt = ∇U.* On |z| = R+d: G_r ≤ −d+2/R < 0. On |z| = R−d: G_r ≥ 2d−2/R > 0. On arg z = ±(π−1/10): ±G_θ ≤ −(sin 0.1)/R+2R^{−3} < 0. So ∇U points strictly into S at every boundary point (at the corners for both sides), and an ascending curve that meets S stays in S.
*Critical points in S.* If G_θ = 0, then |sinθ| ≤ 2R^{−2}, hence |θ| ≤ 3R^{−2} and cosθ ≥ 0.99. If also G_r = 0, then r²−R² = r(cosθ/R+O(2R^{−3})) ∈ [0.98r/R, 1.02r/R]; so 0 < r−R ≤ 1.02/R, |p−R| ≤ 1.02/R+3(R+1)/R² ≤ ½, and n/r² = 1−(r²−R²)/r² ≤ 1−0.98/(rR) ≤ 1−0.9/R². The eigenvalues of the Hessian of U are −1±|(f'/f)'| ([NSV], §7), and |(f'/f)'| = |−n/z²+g''| ≤ 1−0.9/R²+5R^{−3} < 1. So every critical point in S is a nondegenerate local maximum. In particular critical points are isolated and their number in S is finite.
*Conclusion.* An ascending curve in the compact set S, which contains no zeros of f, exists for all times, and its limit set is a non-empty connected set of critical points in S, i.e. one point. So S is the union of the sets of attraction of the critical points in S; these are disjoint, relatively open and there is at least one. S is connected, so there is exactly one. ∎

**Lemma 7 (probability).** There is C with P{|f/F−1| ≤ R^{−3} on 𝒜} ≥ exp(−C R(log R)^{3/2}) for large integers R.
*Proof.* F = Σ_{j≥0}a_je_{n+j}, e_k = z^k/√k!, a_j = R^{−j}(j!)^{−1}((n+j)!/n!)^{1/2} ≤ (1+j/n)^{j/2}/j! ≤ 2 for all j (for j ≤ n it is ≤ 2^{j/2}/j! ≤ 2; for j > n it is ≤ (2j/n)^{j/2}(e/j)^j ≤ 1). Put a_j = 0 for j < 0, δ_k = ξ_k−a_{k−n}. For z ∈ 𝒜, r = |z|, |F(z)| ≥ e^{−2}r^n/√n!, so
 (7.2) |f/F−1| ≤ e²Σ_k|δ_k|q_k(r), q_k(r) = (n!/k!)^{1/2}r^{k−n}.
*Bounds for q.* Let 1 ≤ m ≤ n. For k = n+m, q_k(r) = (r/R)^mΠ_{i≤m}(1+i/n)^{−1/2} ≤ e^{mD/R−m²/(8R²)}, because log(1+x) ≥ x/2 on [0,1]. For k = n−m, q_k(r) = (R/r)^mΠ_{i<m}(1−i/n)^{1/2} ≤ e^{2mD/R−m(m−1)/(4R²)}. So in both cases q_k(r) ≤ exp(3mD/R−m²/(8R²)) ≤ e^{18D²} ≤ R^{72}, and q_k(r) ≤ e^{−m²/(16R²)} if m ≥ 48DR. For k = n+m, m > n, q_k(r) ≤ q_{2n}(r)(r/(√2R))^{m−n} ≤ e^{−R²/16}(0.8)^{m−n}. Let K_1 = ⌈100R(log R)^{1/2}⌉ ≥ 48DR. Then Σ_{|k−n|≥K_1}sup_{|r−R|≤D}q_k(r) ≤ R^{−100}.
*The event.* Let E_1 = {|δ_k| ≤ R^{−80} for |k−n| < K_1} and E_2 = {Σ_{|k−n|≥K_1}|δ_k|sup_rq_k(r) ≤ (2e²)^{−1}R^{−3}}. These are independent. On E_1∩E_2 the right side of (7.2) is ≤ e²·2K_1R^{72−80}+½R^{−3} ≤ R^{−3}. Since P{|ξ−a| ≤ η} ≥ η²e^{−(|a|+η)²}, P(E_1) ≥ (R^{−160}e^{−9})^{2K_1} ≥ exp(−C R(log R)^{3/2}). As E|δ_k| ≤ 3, Markov's inequality gives P(E_2) ≥ ½. ∎

**Proof of the lower bound.** Let R ≥ R_1, m' = ⌊3R(log R)^{1/2}⌋, and let f satisfy (F4) and the event of Lemma 7. By Lemma 6 and Proposition 4 the maximum p has M(p) ≥ |S|/π = (2−1/(5π))·2Rd ≥ 3Rd ≥ m'. Moreover p ∈ v+[0,1)² for v = R−½−½i. By the translation invariance of the law of U,
 P⁰{M ≥ m'} = 3πE#{p ∈ v+[0,1)² local maximum : M(p) ≥ m'} ≥ 3π exp(−C R(log R)^{3/2}).
Given m ≥ 2 choose the smallest integer R ≥ R_1 with 3R(log R)^{1/2} ≥ m+1. Then R ≤ C(1+m/(log m)^{1/2}) and R(log R)^{3/2} ≤ C(1+m log m), so P⁰{M ≥ m} ≥ exp(−C'm log m). ∎

*Remark.* The set S is the crest of [NSV], §9, with the flow read upwards. Only its area and the constancy of the areas of the basins are used: no zero of f is located and no separatrix is followed. The cost per unit of area is log R; this is why the bound is m log m and not m(log m)^{3/2}.

## 8. What is lost, and heuristics for the true orders (not claimed)
1. *N067(b), the factor log m.* The construction of §7 pays log R per unit of area. A cheaper structure would need a tree of short crests. Along a gradient curve that is flat (|∇U| ≤ m^{−c}) over a length m^c, U is close to −(distance)² near the curve, so one can leave it sideways only by a drop of order log m; and each branching of a crest seems to cost a drop bounded below. This suggests that most of the m zeros are reached either along long flat pieces (cost log m per unit of area) or at depth of order log m (cost log m per unit of area), i.e. that −log P⁰{M ≥ m} is of order m log m. A proof would need a bound e^{Ch} for the number of branches that can be reached with a drop h; this is not proved here.
2. *N066.* In a basin of area π the set of points with travel time > t has area πe^{−2t} ([NSV], §8). N saddles with mutual distances ≳ 1 that are joined to one zero lie mostly at distance ≳ √N from it, and on a region where U ≥ −H the travel time from there is ≳ N/H. If each of the N separatrices has to hit a strand of width about e^{−2N/H}, the cost is about N²/H, and depth H on N unit cells costs about HN; the balance is N^{3/2}. So the truth may be exp(−N^{3/2+o(1)}), between the present bounds e^{−cN} and exp(−½N² log N(1+o(1))). This is a heuristic only.

## 9. Edge cases and sanity checks
1. *Small N, m:* the constant C takes care of N < N_0; for m ≥ 2 bounded, P⁰{M ≥ m} ≥ P⁰{M ≥ m_1} > 0 for m ≤ m_1 by the lower bound at m_1.
2. *Overcrowding* (many zeros in few cells, as in the flower z(z^N−2^{−N}) of the project's N066 paper) is covered by Step 1 of §5; the bound e^{−cN} is far from sharp there.
3. *A point o inside a visited R-cell:* at most 25 cells are lost; for n ≥ 50 this is harmless.
4. *Loops* (a saddle with both descending separatrices ending at the same zero) and *double edges* do not matter: only distinct zeros b_k are counted, and a saddle is chosen for each of them.
5. *Consistency of Theorem 3 with [NSV], Theorem 1.4:* a single gradient curve of diameter N is a chain of ≥ cN unit cells; Theorem 3 (with zeros replaced by cells) would give e^{−cN}, weaker than exp(−cN(log N)^{3/2}). The gain is that K may be a tree.
6. *Consistency with simulations:* the project's simulation gives P⁰{M > m+1}/P⁰{M > m} decreasing slowly from 0.56 to 0.49 for m = 15,…,20, which fits both e^{−cm} and exp(−cm log m).
7. *Numerics* (`code_A/check_crest.py`, output `check_crest.txt`; evidence only): for f = F(1+h) with a random Laurent polynomial h of size ≤ R^{−3} on the annulus and R = 8, 12, 16, the ascending curves from 420 points of a grid of S (d = √log R) all approach one maximum p with |p−R| ≈ 1/(2R), as in Lemma 6.

## 10. Match with the sheets
*N067.* [NSV], §12.3: "It is also interesting to look at the decay of the tails of M." The sheet asks to "Determine the order of decay of P⁰{M > m} as m → ∞". **Answered up to a factor log m in the exponent:** e^{−Cm log m} ≤ P⁰{M > m} ≤ Ce^{−cm}. This replaces e^{−Cm²} ≤ … ≤ C exp(−c√m(log m)^{3/2}) of the sheet; in particular the exponent is m^{1+o(1)}. *Open:* the exact order (m or m log m or between).
*N066.* Question 12.4: "Find the order of decay of P{N_z > N} as N → ∞." **Partial:** P{N_z > N} ≤ Ce^{−cN} instead of C exp(−c√N(log N)^{3/2}). *Open:* the order; the exponent lies between cN and ½N² log N(1+o(1)).

## 11. Literature and novelty
*Read:* [NSV] in full; the project's papers `gef-basins`, `basin-tails`, `gradient-curve-tail` and the constructor files of `basin-tails`, `maxima-basin-tails`. *Searches:* those of the project of 6 and 21 December 2026 (works citing [NSV] and Abreu 2022; "connectivity of the cosmic web", vertex degrees of Morse–Smale complexes, Weinstein skeleta; arXiv, OpenAlex, web); no tail bound for N_z or M in print.
*Verdict:* Theorems 1–3 and Proposition 4: NEW AS FAR AS WE CAN TELL. *Credit:* the idea that ∇U must be small on a long gradient curve and that this is unlikely at separated points is that of [NSV], §6; here it is used with |∇e^U| = |f♯| in place of |∇U|, which makes the estimate stable near zeros and lets it be applied in every cell of a tree with constant cell size; the exponential moments of X_w replace the almost-independence theorem of [NSV], §3. The crest z^ne^{z/R} and the pinning of coefficients are from [NSV], §9. Proposition 4 (number of basins ≥ area of the ascending set divided by π) seems not to have been used before.

## 12. Steps an auditor should attack hardest
1. §5, Step 2: the choice of γ_u from (K3) (two arcs), the lower bound for the number of unit cells it meets, and Σ_{w∈𝒞_u}I_w ≤ 16E_u.
2. §5, Step 3: the entropy count against (C_2ε^{1/4})^{n_1p_1}; the order of the constants (first C_2, λ_0, then R, then η).
3. Lemma 5: the union bound over nets for different radii ϱ_j, the use of Lemma 1 for f♯ at points of different squares.
4. Lemma 2(ii): operator norm of the covariance by absolute row sums, weights 3^{−k} against 5^{k/2}.
5. Lemma 3: Hölder's inequality with 100 classes and the negative moments of |ξ_0(w)|.
6. §6.1: that K for N_0 is compact and connected and that (K3) holds with at most two gradient arcs; the use of Lemma "NS" of [Iva].
7. Lemma 6: uniqueness of the maximum; the Hessian bound 1−0.9/R²+5R^{−3} < 1.
8. Lemma 7: the bounds for q_k(r) for k < n and k > 2n.
9. The Palm formula in §7 for the shifted unit square.

## 13. Proposed sheet text
For N067:
```latex
\textbf{Part (b): the exponent is $m^{1+o(1)}$ (second pass).} There are absolute constants $C,c>0$ such that for every $m\ge2$
\[
e^{-Cm\log m}\ \le\ \P^0\{M\ge m\}\ \le\ Ce^{-cm}.
\]
\emph{Proof in brief.} \emph{Upper bound.} The gradient curves from the maximum to the $m$ zeros form a connected set $K$. If $K$ meets few unit
cells, these contain too many zeros, which has probability $e^{-cm}$. Otherwise $K$ meets $n\ge\eta m$ cells of a large constant side $R$, and each of them is
crossed by a gradient curve $\gamma$ of diameter $R/2$. Since $|\nabla e^U|=|f'-\bar zf|e^{-|z|^2/2}$ and $e^U$ is monotone on $\gamma$, the function
$|f'-\bar zf|e^{-|z|^2/2}$ is at most $C(\log R)/R$ on a suitable set of radii in half of the $\ge R/2$ unit cells that $\gamma$ meets. This has
probability at most $(C(\log R)/R)^{1/4}$ per cell, with independence up to constants for separated cells, and beats the number of lattice animals if
$R$ is large. \emph{Lower bound.} If $p$ is a maximum and $A(p)$ the set of points whose gradient curve starts at $p$, then $M(p)\ge|A(p)|/\pi$,
because all basins have area $\pi$. If $f$ is close to $z^{R^2}e^{z/R}$ up to a relative error $R^{-3}$ on $\{||z|-R|\le\sqrt{\log R}+1\}$, then $A(p)$ contains
most of the annulus $\{||z|-R|\le\sqrt{\log R}\}$, of area about $4\pi R\sqrt{\log R}$; this event has probability at least $\exp(-CR(\log R)^{3/2})$.
```
For N066:
```latex
\textbf{Upper bound (second pass).} $\P\{N_z\ge N\}\le Ce^{-cN}$ for all $N\ge1$ with absolute constants $C,c>0$. (The $N$ separatrices from the
saddles on the boundary of $B_z$ to its zero and to the zeros of the $N$ neighbours form a connected set with $N+1$ zeros in which every point is joined to the
zero of $B_z$ by at most two gradient curves; the chain argument of N067(b) applies.) So
$cN-C\le-\log\P\{N_z\ge N\}\le\frac12N^2\log N+4N^2$ for $N\ge100$; the order is open.
```

## Errata after the audit
(Appended by the recorder on 22 December 2026, 00:19 PT. The text above is the audited version, md5 ddfc799fa34a3dc466bced4eaace1ba7; it is not changed.)
1. *Credit (audit, W1).* Section 11: the function F(z) = (n!)^{−1/2}z^ne^{z/R} is, up to the constant factor e, the function (n!)^{−1/2}z^n exp(zR^{δ−1}−R^δ), n = R², of [NSV], Section 9.2, taken with δ = 0 (there 0 < δ < 1). Section 9.1 of [NSV] uses (n!)^{−1/2}z^n(1+z/(10R)). Lemma 7 is the analogue of [NSV], Lemma 9.1, on a wider annulus.
2. *Time (W2).* The header gives 23:15 PT for this version; the file was written at 23:10 PT on 21 December 2026.
3. *Section 8* contains heuristics only (W3). They are not on the sheets.
