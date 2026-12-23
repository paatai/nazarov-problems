Curated by Paata Ivanisvili

# N062 (P031-Q2): the angular-mass inequality for Bergman functions without univalence — full solution

Target `bergman-angular-mass-2`. Constructor A, Monday 21 December 2026, 21:18–21:23 PT.

**Status: PROVED (awaiting hostile audit and blind reconstruction).** The question of Marshall–Smith (1999) and Nazarov–Sodin (2004) has a positive answer: for every ε ∈ (0,π) there is δ(ε) > 0 with ∫_{f^{-1}(Σ_ε)}|f|dA ≥ δ(ε)∫_𝔻|f|dA for every holomorphic f in 𝔻 with f(0) = 0. The version with |f|^p(1−|z|²)^β holds if and only if p(2−2ε/π) < 2+β. As a corollary, the conjecture of Ortel and Smith (1988) on the arguments of extremal dilatations holds. Not claimed: explicit constants, other domains.

---

## 1. Claims

> **Notation.** 𝔻 = {|z|<1}; dA area measure; Σ_ε = {w ≠ 0 : |arg w| < ε}, arg ∈ (−π,π], 0 < ε < π; for p > 0, β > −1 and measurable E ⊂ 𝔻, m_{p,β}(f;E) = ∫_E|f|^p(1−|z|²)^βdA; A^p_β = {f holomorphic in 𝔻, m_{p,β}(f;𝔻) < ∞}; L¹_a = A¹_0.
>
> **Theorem 1.** For every ε ∈ (0,π) there is δ = δ(ε) > 0 such that ∫_{f^{-1}(Σ_ε)}|f|dA ≥ δ∫_𝔻|f|dA for every f ∈ L¹_a with f(0) = 0.
>
> **Theorem 2.** Let p > 0, β > −1, 0 < ε < π.
> (a) If p(2−2ε/π) < 2+β, there is δ = δ(p,β,ε) > 0 with m_{p,β}(f;f^{-1}(Σ_ε)) ≥ δ m_{p,β}(f;𝔻) for every f ∈ A^p_β with f(0) = 0.
> (b) If p(2−2ε/π) ≥ 2+β, no such δ exists: there are functions f_r (0<r<1), univalent and holomorphic in a neighbourhood of 𝔻̄, f_r(0) = 0, with m_{p,β}(f_r;f_r^{-1}(Σ_ε))/m_{p,β}(f_r;𝔻) → 0 as r → 1.
>
> **Corollary 3.** Let κ ∈ L^∞(𝔻), k = ‖κ‖_∞ > 0, and sup{|∫κφdA| : φ ∈ L¹_a, ‖φ‖₁ = 1} = k. Then either κ = ck|φ|/φ a.e. for some φ ∈ L¹_a∖{0} and |c| = 1, or for every nonempty open arc I of the unit circle the set {κ ≠ 0, κ/|κ| ∈ I} has positive measure.

**Remark 1.** (a) *Other sectors.* If S = e^{iθ}Σ_ε, apply Theorem 1 or 2 to e^{−iθ}f. (b) *Infinite norm.* If f is any holomorphic function in 𝔻 with f(0) = 0 and ∫|f|dA = ∞, then ∫_{f^{-1}(S)}|f|dA = ∞: for ρ < 1 apply Theorem 1 to f(ρz); this gives ∫_{f^{-1}(S)∩{|z|<ρ}}|f|dA ≥ δ∫_{|z|<ρ}|f|dA; let ρ → 1. So Theorem 1 covers "arbitrary analytic functions f in 𝔻 vanishing at the origin".

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Theorem 1 (= Theorem 2(a) for p = 1, β = 0) | [proved], §§3–6 |
| Theorem 2(a) | [proved], §§3–6 |
| Theorem 2(b) | [proved], §7 |
| Corollary 3 | [proved], §8; its reading for extremal dilatations uses the Hamilton–Krushkal–Reich–Strebel theorem |
| Explicit δ(ε) | not claimed (compactness is used in Lemma 3 and in §6) |

## 3. Set-up

Fix p > 0, β > −1, ε ∈ (0,π) with
  (H) q := αp < 2+β, where α := 2 − 2ε/π = (2/π)(π−ε) ∈ (0,2).
Put τ := 1+β−(q−1)_+ = min(1+β, 2+β−q); τ > 0 by (H). "Constant" means a positive number depending on p, β, ε only; other dependences are indicated.

**3.1. Half-plane model.** For f holomorphic in 𝔻 put F(w) = f(e^{iw}), w = u+iv ∈ ℍ = {v>0}. F is holomorphic and 2π-periodic. Since |z| = e^{−v} and dA(z) = e^{−2v}du dv,
  m_{p,β}(f;E) = ∫_{E~}|F|^p ω(v)du dv, ω(v) = (1−e^{−2v})^β e^{−2v},
where E~ is the preimage of E∖{0} in the cylinder 𝒞 = (ℝ/2πℤ)×(0,∞). For Borel sets E ⊂ 𝒞 we write m(E) = ∫_E|F|^pω du dv; so m(𝒞) = m_{p,β}(f;𝔻). There is a constant κ ≥ 1 (depending on β) with
  (3.1) κ^{−1}v^β ≤ ω(v) ≤ κv^β for 0 < v ≤ 1.

**3.2. Boxes.** Let ℓ_n = 2π2^{−n}. The boxes of generation n ≥ 0 are Q_{n,j} = [jℓ_n,(j+1)ℓ_n)×[ℓ_n,2ℓ_n) ⊂ 𝒞, 0 ≤ j < 2^n. Boxes of generations ≥ n_1 tile {0 < v < 2ℓ_{n_1}}. For a box Q of generation n and k ≥ 1, D_k(Q) is the union of the 2^k boxes of generation n+k whose u-projection lies in that of Q; if k ≤ n, Q^{(k)} is the box of generation n−k whose u-projection contains that of Q. Thus Q' ⊂ D_k(Q) if and only if Q = Q'^{(k)}.

**3.3. Rescaling.** Let T_Q(w) = jℓ_n+ℓ_nw for Q = Q_{n,j}. T_Q maps Q_0 = [0,1)×[1,2) onto Q, D_k^0 = [0,1)×[2^{−k},2^{1−k}) onto D_k(Q), and one of the 2^k boxes P_i = [−i,2^k−i)×[2^k,2^{k+1}), 0 ≤ i < 2^k, onto Q^{(k)}. Put
  B_0 = B_0(k) = (−2^{k+1},2^{k+1})×(2^{−k−2},2^{k+2}), B(Q) = T_Q(B_0).
B_0 is an open rectangle that contains the closures of Q_0, D_k^0 and all P_i. If
  (3.2) 2^{k+2}ℓ_n ≤ 1,
then B(Q) ⊂ {v < 1} and the u-width of B(Q) is ≤ 1 < 2π, so B(Q) is embedded in 𝒞.

**3.4. Two standard tools.** *Hyperbolic metrics* are normalized to curvature −1: |dw|/Im w on ℍ, |dw|/Re w on the right half-plane ℍ_r. (S) If Ω is a simply connected domain, Ω ≠ ℂ, with hyperbolic distance d_Ω, and φ : Ω → ℍ_r is holomorphic, then |φ(w)| ≤ e^{d_Ω(w,w')}|φ(w')|. Indeed by the Schwarz–Pick lemma d_{ℍ_r}(φ(w),φ(w')) ≤ d_Ω(w,w'), and |dζ|/Re ζ ≥ |d log|ζ||. (H1) *Harnack's inequality:* a positive harmonic function u in a disc D(w,R) satisfies u(w') ≤ 3u(w) for |w'−w| ≤ R/2.

**3.5. A half disc.** Let HD = {|w| < 3/2, Im w > 0}. (i) The Poisson kernel of HD at the point 3i/4 for boundary points x ∈ [−½,½] is (1/π)[h/(x²+h²) − ρ²h/(x²h²+ρ⁴)] with h = ¾, ρ = 3/2; it is ≥ (1/π)(0.92−0.34) > 1/6. (Green's function with pole ih is log|(w+ih)(w−iρ²/h)/((w−ih)(w+iρ²/h))|.) (ii) For 0 < h_1 ≤ ½: d_{HD}(ih_1, 3i/4) ≤ log(1/h_1). Indeed w ↦ −(w/ρ+ρ/w) maps HD conformally onto ℍ and ih to i(ρ/h−h/ρ), so the distance is log[(ρ/h_1−h_1/ρ)/(3/2)] ≤ log(ρ/(3h_1/2)) = log(1/h_1).

## 4. Functions that omit the sector

**Lemma 1.** Let k ≥ 1 and let G ≢ 0 be holomorphic in B_0(k) with G^{-1}(Σ_ε) = ∅. Then
 (i) ∫_{D_k^0}|G|^pv^β du dv ≤ C_1(k+1)2^{−kτ}∫_{Q_0}|G|^pv^β du dv, where C_1 does not depend on k or G;
 (ii) ∫_{P_i}|G|^pv^β du dv ≥ c(k)∫_{Q_0}|G|^pv^β du dv for 0 ≤ i < 2^k, where c(k) > 0 depends on k (and p,β,ε) only.

*Proof.* **Step 0 (a function of positive real part).** G has no zeros: a zero of a nonconstant holomorphic function is an interior point of the image by the open mapping theorem, and every neighbourhood of 0 meets Σ_ε; if G is constant, G ≠ 0. Since G ∉ Σ_ε, −G takes values in {w ≠ 0 : |arg w| ≤ π−ε}, on which the principal logarithm is continuous. So φ := exp(α^{−1}Log(−G)) is holomorphic in B_0, |arg φ| ≤ (π−ε)/α = π/2, i.e. Re φ ≥ 0, and |G| = |φ|^α, |G|^p = |φ|^q. If Re φ vanishes at a point, φ is an imaginary constant by the minimum principle, |G| is constant, and (i), (ii) are obvious (∫_{D_k^0}v^β ≤ C2^{−k(1+β)}). From now on Re φ > 0 in B_0.

**Step 1 (proof of (ii)).** The union L of the closures of Q_0 and of all P_i is a compact subset of B_0. By (S), |φ(w)| ≤ C(k)|φ(w')| for w, w' ∈ L. This gives (ii).

**Step 2 (comparison on Q_0, with constants independent of k).** Let w_0 = ½+(3/2)i and b = |φ(w_0)|. For every k ≥ 1, B_0(k) contains the rectangle R = (−4,4)×(1/8,8). Applying (S) in R we get an absolute constant C_2 with
  (4.1) C_2^{−1}b ≤ |φ(w)| ≤ C_2b for w ∈ [0,1]×[3/4,2].
Hence ∫_{Q_0}|G|^pv^β ≥ cb^q.

**Step 3 (pointwise bound).** For x ∈ [0,1] and 2^{−k} ≤ y ≤ 1:
  (4.2) |φ(x+iy)| ≤ 2C_2b/y.
The half disc HD+x+iy/2 lies in B_0, because y/2 ≥ 2^{−k−1} > 2^{−k−2}. By 3.5(ii) with h_1 = y/2 the distance in it from x+iy to x+i(y/2+¾) is ≤ log(2/y). By (S), |φ(x+iy)| ≤ (2/y)|φ(x+i(y/2+¾))|, and y/2+¾ ∈ [¾,5/4]; use (4.1).

**Step 4 (Kolmogorov's weak-type bound).** For 2^{−k} ≤ y ≤ 1 and λ > 0:
  (4.3) |{x ∈ [0,1] : |φ(x+iy)| > λ}| ≤ C_3b/λ, C_3 absolute.
For ζ ∈ ℍ_r let H_λ(ζ) = (1/π)∫_{|t|>λ}Re ζ/|ζ−it|²dt, the harmonic measure of {it : |t|>λ}. It is harmonic, 0 < H_λ < 1; H_λ(ζ) = 1−(1/π)·(angle under which the segment [−iλ,iλ] is seen from ζ), so H_λ(ζ) ≥ ½ for |ζ| ≥ λ (Thales). Moreover H_λ(ζ) ≤ (8/π)|ζ|/λ: for |ζ| ≤ λ/2 use |ζ−it| ≥ |t|/2, for |ζ| > λ/2 use H_λ < 1. The function u = H_λ∘φ is positive and harmonic in B_0. The half disc HD+½+iy has its closure in B_0, so by 3.5(i)
  ∫_0^1u(x+iy)dx ≤ 6u(½+i(y+¾)).
The point ½+i(y+¾) and w_0 have heights in [¾,7/4]; discs of radius ½ about points of the segment between them lie in {v > ¼}∩R ⊂ B_0, so three applications of (H1) give u(½+i(y+¾)) ≤ 27u(w_0) ≤ 27(8/π)b/λ. Finally |{x : |φ(x+iy)| > λ}| ≤ 2∫_0^1u(x+iy)dx.

**Step 5 (proof of (i)).** By (4.2) and (4.3), for 2^{−k} ≤ y ≤ 1,
  ∫_0^1|φ(x+iy)|^qdx = ∫_0^{2C_2b/y}qλ^{q−1}|{x:|φ(x+iy)|>λ}|dλ ≤ ∫_0^{2C_2b/y}qλ^{q−1}min(1,C_3b/λ)dλ.
The right-hand side is ≤ Cb^qy^{−(q−1)} if q > 1, ≤ Cb(1+log(1/y)) if q = 1, and ≤ Cb^q if q < 1. Multiply by y^β and integrate over 2^{−k} ≤ y ≤ 2^{1−k}: the result is ≤ Cb^q(k+1)2^{−k(1+β)+k(q−1)_+} = Cb^q(k+1)2^{−kτ}. With Step 2 this is (i). ∎

**Choice of k.** Fix k ≥ 1 with C_1(k+1)2^{−kτ} ≤ 1/(4κ²), κ from (3.1). From now on k is a constant.

## 5. No escape of mass to the boundary

**Lemma 2 (perturbation of Lemma 1).** For every A ≥ 1 there is δ' = δ'(A) ∈ (0,1) such that the following holds. Let G be holomorphic in B_0 = B_0(k), I(E) := ∫_E|G|^pv^βdu dv, I(B_0) ≤ A·I(Q_0) < ∞ and I(B_0∩G^{-1}(Σ_ε)) ≤ δ'I(Q_0). Then I(D_k^0) ≤ (2κ²)^{−1}I(Q_0), and I(P_i) ≥ ½c(k)I(Q_0) for all i.

*Proof.* If G ≡ 0 there is nothing to prove. Otherwise, if the lemma fails for A, there are G_j ≢ 0 with I_j(Q_0) = 1 (multiply by positive constants; this does not change G_j^{-1}(Σ_ε)), I_j(B_0) ≤ A, I_j(B_0∩G_j^{-1}(Σ_ε)) ≤ 1/j, for which one of the finitely many conclusions fails, the same one for all j after passing to a subsequence. Since v^β is bounded below on B_0 and |G_j|^p is subharmonic, the G_j are locally bounded in B_0; by Montel's theorem a subsequence converges locally uniformly to a holomorphic G. The closures of Q_0, D_k^0, P_i are compact subsets of B_0, so I_j → I on these sets; in particular I(Q_0) = 1 and G ≢ 0. *G omits Σ_ε:* otherwise the open set G^{-1}(Σ_ε) contains a closed disc L; G(L) is a compact subset of the open set Σ_ε, so G_j(L) ⊂ Σ_ε for large j, and I(L) = lim I_j(L) ≤ lim 1/j = 0, although G ≠ 0 on L. So Lemma 1 applies to G and gives I(D_k^0) ≤ 1/(4κ²), I(P_i) ≥ c(k). For large j, I_j(D_k^0) < 1/(2κ²) and I_j(P_i) > c(k)/2 for all i, a contradiction. ∎

**Constants.** Let n_0 be the least n ≥ k with (3.2), i.e. 2^{k+2}ℓ_{n} ≤ 1. A point of 𝒞 lies in at most N := (2k+5)(2^{k+2}+1) of the sets B(Q), Q of generation ≥ n_0: if (u,v) ∈ B(Q) and Q has generation n, then 2^{−k−2}ℓ_n < v < 2^{k+2}ℓ_n, which leaves at most 2k+5 values of n, and for given n at most 2^{k+2}+1 values of j. Put
  C' := 2κ²/c(k), η := 1/(8(2^kC'+1)), A := κ²N/η, δ' := δ'(A) (Lemma 2), δ_1 := ηδ'/(κ²N), ρ_0 := exp(−2ℓ_{n_0+k}) < 1.
All these numbers are constants, chosen in the order k, c(k), C', N, n_0, η, A, δ', δ_1; no choice depends on a later one.

**Proposition 3.** Let f ∈ A^p_β and m_{p,β}(f;f^{-1}(Σ_ε)) ≤ δ_1m_{p,β}(f;𝔻). Then m_{p,β}(f;{|z| ≤ ρ_0}) ≥ ¼m_{p,β}(f;𝔻). (No assumption on f(0).)

*Proof.* Let M = m(𝒞) = m_{p,β}(f;𝔻) < ∞ and S = F^{-1}(Σ_ε) ⊂ 𝒞. Call a box Q of generation ≥ n_0 *bad* if m(B(Q)) > (N/η)m(Q) or m(B(Q)∩S) > (δ'/κ²)m(Q), and *good* otherwise.

*Bad boxes carry little mass:* Σ_{Q bad}m(Q) ≤ Σ_Q[(η/N)m(B(Q)) + (κ²/δ')m(B(Q)∩S)] ≤ ηM + (κ²N/δ')m(S) ≤ 2ηM, by the overlap bound and the choice of δ_1.

*Good boxes:* let Q be good, of generation n, and G = F∘T_Q on B_0. For Borel E ⊂ B_0, m(T_Q(E)) = ∫_E|G|^pω(ℓ_nv)ℓ_n²du dv lies between κ^{−1}ℓ_n^{2+β}I(E) and κℓ_n^{2+β}I(E), by (3.1) and (3.2). Hence I(B_0) ≤ κℓ_n^{−2−β}m(B(Q)) ≤ κℓ_n^{−2−β}(N/η)m(Q) ≤ κ²(N/η)I(Q_0) = A·I(Q_0), and in the same way I(B_0∩G^{-1}(Σ_ε)) ≤ κ²(δ'/κ²)I(Q_0) = δ'I(Q_0). By Lemma 2,
  (5.1) m(D_k(Q)) ≤ κℓ_n^{2+β}I(D_k^0) ≤ κℓ_n^{2+β}(2κ²)^{−1}I(Q_0) ≤ ½m(Q),
  (5.2) m(Q) ≤ κℓ_n^{2+β}I(Q_0) ≤ κℓ_n^{2+β}(2/c(k))I(P_i) ≤ C'm(Q^{(k)}), where P_i is the box with T_Q(P_i) = Q^{(k)}
(Q^{(k)} exists since n ≥ n_0 ≥ k).

*Summation.* Let Q' run over all boxes of generation ≥ n_0+k and Q = Q'^{(k)}, of generation ≥ n_0. The total mass of the Q' with Q good is at most Σ_{Q good}m(D_k(Q)) ≤ ½M by (5.1). The total mass of the Q' that are good with Q bad is at most Σ_{Q bad}2^kC'm(Q) ≤ 2^{k+1}C'ηM by (5.2). The total mass of the bad Q' is at most 2ηM. Together the boxes of generation ≥ n_0+k carry at most (½+2η(2^kC'+1))M = ¾M. They cover {0 < v < 2ℓ_{n_0+k}}, which corresponds to {ρ_0 < |z| < 1}. ∎

## 6. Proof of Theorem 2(a) and Theorem 1
If Theorem 2(a) fails for (p,β,ε), there are f_j ∈ A^p_β with f_j(0) = 0, m_{p,β}(f_j;𝔻) = 1 and m_{p,β}(f_j;f_j^{-1}(Σ_ε)) → 0. For large j Proposition 3 gives m_{p,β}(f_j;{|z|≤ρ_0}) ≥ ¼. As in Lemma 2 the f_j are locally bounded, and a subsequence converges locally uniformly in 𝔻 to a holomorphic f with f(0) = 0 and m_{p,β}(f;{|z|≤ρ_0}) ≥ ¼. So f is not constant, f(𝔻) is a neighbourhood of 0 by the open mapping theorem, and f^{-1}(Σ_ε) is a nonempty open set; let L be a closed disc in it. For large j, f_j(L) ⊂ Σ_ε, so m_{p,β}(f_j;f_j^{-1}(Σ_ε)) ≥ m_{p,β}(f_j;L) → m_{p,β}(f;L) > 0, a contradiction. This proves Theorem 2(a). For p = 1, β = 0 condition (H) reads 2−2ε/π < 2 and holds for every ε > 0: Theorem 1. ∎

(The hypothesis f(0) = 0 is used only here: it excludes nonzero constants as limits.)

## 7. Proof of Theorem 2(b)
Let q = αp ≥ 2+β. For 0 < r < 1 put ζ = 1−rz and f_r(z) = 1−ζ^{−α} (principal branch; Re ζ > 0 for |z| < 1/r). f_r is holomorphic for |z| < 1/r, f_r(0) = 0, and f_r is univalent there: ζ ↦ ζ^{−α} is injective on ℍ_r since α·π < 2π. Constants c, C below do not depend on r ∈ [½,1).

Let w = −ζ^{−α}, f_r = 1+w. Since |arg ζ| < π/2, |arg w| = π−α|arg ζ| > π−απ/2 = ε. *If f_r(z) ∈ Σ_ε and |w| ≥ 2, then |arg ζ| > π/2−C_4|ζ|^α, C_4 = π/α.* Indeed the angle θ between w and 1+w satisfies Re((1+w)w̄) = |w|²+Re w > 0 and sin θ = |Im w|/(|w||1+w|) ≤ 1/|1+w| ≤ 2/|w|, so θ ≤ (π/2)sin θ ≤ π/|w|; hence π−α|arg ζ| = |arg w| < ε+π/|w| = ε+π|ζ|^α, and (π−ε)/α = π/2.

In polar coordinates ζ = ρe^{iφ}, dA(z) = r^{−2}ρdρdφ, and 1−|z|² = r^{−2}y with y = r²−|1−ζ|² = 2ρcos φ−ρ²−(1−r²). Fix ρ_1 ∈ (0,0.4] with ρ_1^{−α} ≥ 2 and C_4ρ_1^α ≤ π/6.

*Lower bound for the total mass.* For 2(1−r²) ≤ ρ ≤ ρ_1 and |φ| ≤ π/4: y ≥ (√2−½−ρ_1)ρ ≥ ρ/2 and y ≤ 2ρ, so 1−|z|² ≍ ρ; and |f_r| ≥ |w|−1 ≥ ½ρ^{−α}. Hence m_{p,β}(f_r;𝔻) ≥ cI_r, I_r := ∫_{2(1−r²)}^{ρ_1}ρ^{β+1−q}dρ, and I_r → ∞ as r → 1 because q ≥ 2+β.

*Upper bound for the mass of the sector.* Points with ρ ≥ ρ_1 contribute at most C, since |f_r| ≤ 1+ρ_1^{−α} and ∫_𝔻(1−|z|²)^βdA < ∞. A point of 𝔻 with ρ < ρ_1 and f_r(z) ∈ Σ_ε has |w| = ρ^{−α} ≥ 2, so |φ| > π/2−C_4ρ^α ≥ π/3; moreover y > 0 forces 2ρ > 1−r². For fixed ρ use y as a variable instead of φ (separately for φ > 0 and φ < 0): |dy/dφ| = 2ρ|sin φ| ≥ ρ, and 0 < y ≤ 2ρcos φ ≤ 2C_4ρ^{1+α}. As β > −1, ∫(1−|z|²)^βdφ ≤ Cρ^{−1}∫_0^{2C_4ρ^{1+α}}y^βdy = Cρ^{−1+(1+α)(1+β)} = Cρ^{β+α(1+β)}. With |f_r|^p ≤ 2^pρ^{−q} the contribution is at most C∫_{(1−r²)/2}^{ρ_1}ρ^{β+1−q}ρ^{α(1+β)}dρ.

*Conclusion.* Given θ > 0 choose ρ_2 ∈ (0,ρ_1) with ρ_2^{α(1+β)} ≤ θ. The last integral is ≤ θ∫_{(1−r²)/2}^{ρ_1}ρ^{β+1−q}dρ+C(θ), and ∫_{(1−r²)/2}^{2(1−r²)}ρ^{β+1−q}dρ ≤ C(1−r²)^{β+2−q} ≤ C(1+I_r) for r close to 1 (for q > 2+β because I_r ≥ c(1−r²)^{β+2−q}, for q = 2+β because the left side is bounded). So m_{p,β}(f_r;f_r^{-1}(Σ_ε)) ≤ CθI_r+C'(θ), and limsup_{r→1} of the ratio is ≤ Cθ for every θ > 0. ∎

## 8. Proof of Corollary 3
Choose φ_n ∈ L¹_a, ‖φ_n‖₁ = 1, with ∫κφ_ndA → k (multiply by unimodular constants). The φ_n are locally bounded; pass to a subsequence with φ_n → φ locally uniformly; φ ∈ L¹_a by Fatou's lemma.

*Case φ ≢ 0.* Since ||φ_n|−|φ_n−φ|| ≤ |φ|, dominated convergence gives ‖φ_n−φ‖₁ → 1−‖φ‖₁. So k = ∫κφ+lim∫κ(φ_n−φ) and Re∫κφ ≥ k−k(1−‖φ‖₁) = k‖φ‖₁. As |κφ| ≤ k|φ|, this forces κφ = k|φ| a.e.: the first alternative.

*Case φ ≡ 0.* Suppose that an open arc I ≠ ∅ satisfies κ/|κ| ∉ I a.e. on {κ ≠ 0}. We may shrink I to {e^{it} : |t−t_0| < 2ε_1}, 0 < ε_1 < π/4. Put ψ_n = φ_n−φ_n(0); then ψ_n(0) = 0, ‖ψ_n‖₁ → 1, ∫κψ_n → k. Let S_1 = e^{−it_0}Σ_{ε_1}. By Theorem 1 (Remark 1(a)), ∫_{ψ_n^{-1}(S_1)}|ψ_n| ≥ δ(ε_1)‖ψ_n‖₁. At a point of ψ_n^{-1}(S_1) with κ ≠ 0 the argument of κψ_n is not in (−ε_1,ε_1) modulo 2π, for a.e. such point: otherwise arg κ would be within 2ε_1 of t_0. So Re(κψ_n) ≤ k|ψ_n|cos ε_1 a.e. on ψ_n^{-1}(S_1) (also where κ = 0). Therefore k‖ψ_n‖₁−Re∫κψ_n ≥ k(1−cos ε_1)δ(ε_1)‖ψ_n‖₁. The left side tends to 0, the right side to k(1−cos ε_1)δ(ε_1) > 0, a contradiction. ∎

*Reading for extremal dilatations.* Theorem (Hamilton 1969, Krushkal 1969: necessity; Reich–Strebel 1974: sufficiency): a Beltrami coefficient κ on 𝔻, ‖κ‖_∞ < 1, is extremal in the class of coefficients whose normalized quasiconformal maps have the same boundary values if and only if sup{|∫κφ| : φ ∈ L¹_a, ‖φ‖₁ = 1} = ‖κ‖_∞. With it Corollary 3 is the conjecture of M. Ortel and W. Smith (PAMS 104 (1988) 498–502): the arguments of an extremal dilatation not of the form k|φ|/φ are dense in the circle. (Marshall–Smith, §1, show that the conjecture is equivalent to Theorem 1; only the direction used here is proved above.)

## 9. Edge cases and sanity checks
1. *ε close to π:* α → 0, φ = (−G)^{1/α}; nothing changes (α > 0). *ε > π/2:* Σ_ε is not convex; convexity is never used.
2. *p < 1:* |f|^p is subharmonic for every p > 0, so the local bounds and normal-family arguments hold; no triangle inequality for m_{p,β} is used.
3. *q ≤ 1:* then τ = 1+β; condition (H) holds automatically.
4. *Constants are excluded* only by f(0) = 0: for f ≡ −1 the sector mass is 0, and Proposition 3 is consistent with this.
5. *Known cases reproduced:* for p > 1, β = 0 the inequality fails for ε ≤ π(1−1/p) and holds for larger ε; the failure for p > 1 (small sectors) is Marshall–Smith, Example 4.3. For p = 1, −1 < β < 0 it fails exactly for ε ≤ −πβ/2.
6. *Sharpness of Lemma 1:* for G(w) = −(w/i)^{−α} on ℍ, |φ| = 1/|w|, and the mass of generation k above [0,1) is ≍ 2^{−k(2+β−q)}: the rate in (i) cannot be improved when q > 1, and the mass does not decay when q ≥ 2+β, in agreement with (b).
7. *Where f(0) = 0 and the disc enter:* §§4–5 are local and hold for any f ∈ A^p_β.
8. *Numerical check (evidence only, made during the sweep):* for f_r with p = 1.5, ε = 0.4 (q = 2.62 > 2) the ratio in (b) tends to 0; for p = 1 it stays bounded below.

## 10. Match with the sheet
Verbatim question (Nazarov–Sodin 2004, §1): "It remains an open question whether (1.6) persists for arbitrary analytic functions f in 𝔻 vanishing at the origin", (1.6) being ∬_{f^{-1}S}|f|dArea ≥ κ(α)∬_𝔻|f|dArea for every sector S of opening α, κ depending only on α. **Answered completely, positively:** "arbitrary analytic functions" — Theorem 1 and Remark 1(b) (no integrability needed); "any sector S of opening α" — Remark 1(a), all openings 2ε ∈ (0,2π); "κ depends only on α" — δ(ε). The precise restatement of the sheet is Theorem 1 word for word. The equivalent conjecture of Ortel–Smith is Corollary 3. Nothing of the question remains open. Not addressed: the size of δ(ε) as ε → 0 (not asked).

## 11. Literature and novelty
*Read:* D. E. Marshall, W. Smith, Rev. Mat. Iberoam. 15 (1999) 93–116 (§1, §3, Example 4.3); M. Ortel, W. Smith, PAMS 104 (1988) 498–502; J. C. Ramos Fernández, F. Pérez-González, Divulg. Mat. 12 (2004) 65–86 (weighted univalent case); F. Nazarov, M. Sodin, arXiv:math/0410341.
*Searched (21 December 2026):* all works citing Marshall–Smith (13) and Ortel–Smith (10) in OpenAlex; full-text searches "extremal dilatation" "Ortel", "argument of an extremal dilatation", "Hamilton sequence" "argument" "Teichmüller mapping"; arXiv abstracts (Bergman space and sector; Hamilton sequence and extremal); MathOverflow, Mathematics Stack Exchange; general web searches. No proof or disproof of the question or of the Ortel–Smith conjecture was found.
*Verdict:* Theorem 1, Theorem 2 for non-univalent f, the sharp threshold and Corollary 3: NEW AS FAR AS WE CAN TELL. *Credit:* the question and the equivalence with the Ortel–Smith conjecture are Marshall–Smith's; the idea that a function omitting a sector is a power of a function of positive real part is classical; Kolmogorov's inequality (1925) gives the decay in Lemma 1. The functions in (b) are modifications of standard examples.

## 12. Steps an auditor should attack hardest
1. Lemma 1(i): the constant must not depend on k (Steps 2–4 use only the fixed rectangle R and half discs with base above height 2^{−k−2}); the exponent 1 of 1/y in (4.2).
2. Lemma 2: both hypotheses are needed; the limit function must omit Σ_ε; closures of Q_0, D_k^0, P_i lie in B_0.
3. Proposition 3: the circularity test for the constants; the treatment of good boxes with bad ancestors.
4. §7 at the threshold q = 2+β and for −1 < β < 0.

## 13. Proposed sheet text
```latex
\textbf{Answer: yes.} For every $\varepsilon\in(0,\pi)$ there is $\delta(\varepsilon)>0$ such that
$\int_{f^{-1}(\Sigma_\varepsilon)}|f|\,dA\ge\delta(\varepsilon)\int_{\mathbb D}|f|\,dA$ for every holomorphic $f$ in $\mathbb D$ with
$f(0)=0$. More generally, for $p>0$ and $\beta>-1$ the inequality with $|f|^p(1-|z|^2)^\beta$ in place of $|f|$ holds, with a constant
depending on $p,\beta,\varepsilon$ only, if and only if $p(2-2\varepsilon/\pi)<2+\beta$; for $p(2-2\varepsilon/\pi)\ge2+\beta$ it fails even for
univalent $f$. Consequently the conjecture of Ortel and Smith holds: the arguments of an extremal dilatation which is not of the form
$k|\varphi|/\varphi$, $\varphi\in L^1_a$, are dense in the unit circle.

\emph{Proof in brief.} A function $G$ that omits $\Sigma_\varepsilon$ is $-\varphi^\alpha$ with $\operatorname{Re}\varphi\ge0$ and
$\alpha=2-2\varepsilon/\pi<2$; by Kolmogorov's weak-type inequality its mass $k$ dyadic generations below a Whitney box is at most
$C(k+1)2^{-k\tau}$ times the mass of the box, $\tau>0$. By normal families this persists, for one fixed $k$, when the sector carries a very
small part of the mass near the box. Counting the boxes where this fails shows that a function with small sector mass keeps a quarter of its
mass in a fixed disc $\{|z|\le\rho_0\}$. A sequence violating the inequality would therefore converge to a non-zero limit vanishing at $0$,
whose preimage of the sector is open and non-empty, a contradiction. The examples are $1-(1-rz)^{-\alpha}$, $r\to1$.
```

## 14. Errata after the audit (22 December 2026; credits, references, wording and two remarks; no statement and no proof is changed)

The hostile audit (`audit_hostile_A.md`) and the blind reconstruction (`blind_reconstruction_A.md`) found Theorems 1 and 2 and Corollary 3 correct as stated. The following texts replace or complete the places named in them.

**E1 (Section 7, Section 9, item 5, and Section 11: credit for Theorem 2(b)).** For p ≥ 1 and β > −1 part (b) is in print, with the same range of ε and with equality: F. Pérez-González, J. C. Ramos Fernández, Rev. Colombiana Mat. 38 (2004), 17–25, p. 18, formula (2). They take the Riemann maps f_n onto ℂ∖(1+Σ_{ε_n}),
ε_n = π(p−1)/p − πβ/(2p) + 1/n, and state without details that for 0 < ε ≤ ε_∞ = π(p−1)/p − πβ/(2p) the integrals over the inverse images of the sectors stay bounded while the norms tend to infinity; ε ≤ ε_∞ is the condition p(2−2ε/π) ≥ 2+β. New in Section 7: the complete proof, functions that are holomorphic across the closed disc, and the range ½ < p < 1.
In Section 11 replace "the sharp threshold … NEW" by "Theorem 2(a), hence the threshold, is new; Theorem 2(b) is known for p ≥ 1".

**E2 (Section 11: known cases of Theorem 2(a), and open questions that it answers).** Known for univalent f and every ε: 0 < p ≤ 1, β ≥ 0 (Pérez-González, Ramos Fernández, J. Aust. Math. Soc. 86 (2009), 233–247, Theorem 1.2 with φ(t) = t^p; for p = 1 already Divulg. Mat. 12 (2004), 65–86, Theorem 1.2), and p ≥ 1, β > 2p−1 (Rev. Colombiana Mat. 38 (2004), Teorema 1.1; also Contemp. Math. 404 (2006), 175–185).
Known without univalence: for p = 1 and every β > −1, some angle ε_0 < π/2 that depends on β (Contemp. Math. 404 (2006), as quoted in Castillo, Ramos Fernández 2007, Theorem 5; for β = 0 already Marshall–Smith, (1.2)); and for every ε, functions with |f′(0)| ≥ c‖f‖, with a constant that depends on c (Rev. Colombiana Mat. 38 (2004), Observación 3.2). Questions stated as open: for given ε, which α > −1 and p ≥ 1 are such that the inequality holds for every f ∈ A^p_α with f(0) = 0 (2004, p. 18); the range 2p−2 ≤ β ≤ 2p−1 for univalent f, and whether univalence can be dropped
(2009, p. 234; repeated in Castillo, Ramos Fernández, Bull. Belg. Math. Soc. Simon Stevin 14 (2007), 303–310, and Bol. Mat. 18 (2011), 39–54). Theorem 2 answers all of them: for β ≥ 2p−2 one has p(2−2ε/π) < 2p ≤ 2+β for every ε > 0.

**E3 (Section 13, "Proof in brief").** After "a very small part of the mass near the box" add: "and the mass near the box is at most a fixed multiple of the mass of the box" (hypothesis I(B_0) ≤ A·I(Q_0) of Lemma 2). The text of Section 13 is replaced by the text on the sheet N062.

**E4 (Section 13, weighted statement; Remark 1(b)).** The weighted inequality is stated for f ∈ A^p_β with f(0) = 0. Remark 1(b) (functions of infinite norm) extends word for word to β ≥ 0, since the weights (1−|z|²/ρ²)^β increase to (1−|z|²)^β as ρ → 1. For −1 < β < 0 it needs one more step: (1−|z|²/ρ²)^β ≥ (1−|z|²)^β, and the mean over ρ ∈ [1−2s,1−s] of (1−|z|²/ρ²)_+^β
is at most C(β)(1−|z|²)^β; so if the sector mass of f were finite and its total mass infinite, some dilates f(ρz), ρ → 1, would violate Theorem 2(a).

**E5 (Section 8: references for the theorem on extremal dilatations).** Necessity: R. S. Hamilton, Trans. Amer. Math. Soc. 138 (1969), 399–406, Theorem 1; found independently, for dilatations of constant modulus, by S. L. Krushkal, *Extremal quasiconformal mappings*, Siberian Math. J. 10 (1969), 411–418 (so E. Reich, Handbook of Complex Analysis, Geometric Function Theory 1 (2002), 75–136, Section 2.1, footnote 6). The corollary uses Hamilton's theorem. (The reference to Dokl. Akad. Nauk SSSR 187 in `blind_statements_A.md` is wrong.) Sufficiency: E. Reich, K. Strebel,
Contributions to Analysis, Academic Press, 1974, 375–391. Corollary 3 needs only the necessity, for dilatations whose modulus need not be constant.

**E6 (Section 8: the printed text of Marshall and Smith).** In the printed paper (pp. 94–95) the first alternative is κ = k·f̄/|f|, with the pairing ∫f_nκ dA in the second one; this is k|f|/f, as in Corollary 3. The bar is lost in the text layer of the PDF. The conjecture is on p. 499 of Ortel–Smith: "it is easy to conjecture that the number π/2 + arctan(1/2C(B)) may be replaced by π in Theorem 1,
but a proof of this is not known to us"; Marshall and Smith (p. 95) restate it as density of the arguments.

**E7 (notation).** κ stands for the density constant in (3.1)–(5.2) and in the choice of k, and for a dilatation in Section 8. In a text that contains both, rename the first one.

**Complement 1 (stronger form of Corollary 3; two independent proofs: `audit_hostile_A.md`, Section 5, and the second audit of the paper `paper/bergman-angular-mass-sectors`).** If the first alternative fails, then the essential range of κ contains the whole circle {|w| = k}. Proof: suppose |κ − ke^{it_0}| ≥ ϱ a.e., 0 < ϱ < k. Then Re(κe^{−it_0}) ≤ k − ϱ²/(2k) a.e.
In Case φ ≡ 0 of Section 8 take ε_1 = ϱ²/(4k²) and S_1 = e^{−it_0}Σ_{ε_1}. On ψ_n^{-1}(S_1) we have |ψ_n − |ψ_n|e^{−it_0}| ≤ ε_1|ψ_n|, so Re(κψ_n) ≤ (k − ϱ²/(4k))|ψ_n|, and Theorem 1 gives k‖ψ_n‖₁ − Re∫κψ_n ≥ (ϱ²/(4k))δ(ε_1)‖ψ_n‖₁, a contradiction.

**Complement 2 (small sectors; second audit of the paper, checked by the recorder).** δ(ε) ≤ 24ε² for 0 < ε ≤ 1/8, even for univalent functions: f(z) = 1 − (1−z)^{−α}, α = 2 − 2ε/π, has norm ≥ 1/ε, and the sector carries at most 24ε.
