Curated by Paata Ivanisvili

# N067(b) and N066: exponential upper bounds for basin counts by chains of slow cells, and a lower bound exp(−Cm log m) for N067(b)

Target `basin-counts-chains`. Constructor A. Started Monday 21 December 2026, 21:54 PT; this version 22:50 PT.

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
Decompose according to J = {j : X_{w_j} > Λ²}. If |J| ≥ n/2, then by Lemma 2(ii) and Chebyshev's inequality the event {X_{w_j} > Λ², j ∈ J} has probability ≤ e^{(1−λ_0Λ²)|J|} ≤ ε^{n/4}·if L is a large absolute constant. If |J| < n/2, let n' = n−|J| ≥ n/2; the probability that I_{w_j} ≤ ε and X_{w_j} ≤ Λ² for all j ∉ J is at most
 2^{n'}∫…∫P{∀j∉J ∃z∈N_{ϱ_j}(w_j) : |f♯(z)| ≤ 3C_3Λε}Πdϱ_j ≤ 2^{n'}(13/ε)^{n'}2^{n'}(3C_3Λε)^{2n'} = (468C_3²Λ²ε)^{n'},
by the union bound over the choices of the points and Lemma 1 (points in Q(w_i,3/2), Q(w_j,3/2), i ≠ j, have distance ≥ 20−5 ≥ 10). As Λ²ε ≤ C_4ε^{1/2}, this is ≤ (C_5ε^{1/2})^{n'} ≤ (C_5ε^{1/4})^{n} with C_5 ≥ 1, unless C_5ε^{1/2} > 1, in which case the claim is trivial for C_2 ≥ C_5. Summing over the ≤ 2^n sets J proves the lemma. ∎
