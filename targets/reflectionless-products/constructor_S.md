# Constructor S (nineteenth pass): a sign argument for growth on a half-line (N060, conj:growth)

Labels are v16 labels of `paper/reflectionless-products/main.tex`. Notation: σ = β/2, ν ≠ 0 k-reflectionless,
supp ν ⊂ [0,∞), N(R) = ν([0,R]), k(t) = sign(t)|t|^{-β}. Tags: [proved] = full written proof at constructor level
(NOT yet audited / blind-reconstructed), [failed], [open]. Scratch: `code_S/`.

## 0. Summary

* **Theorem S.1 (conj:growth)** [proved, needs audit]. If N(R) = o(R^{1+σ}) as R → ∞, then ν = cδ_p.
  This contains target (A): N(R) = O(R^κ) for some κ < 1+σ ⇒ single atom (no bootstrap needed), as well as
  thm:powergrowth, the case κ < 1+σ of thm:regvar, and the critical case R^{1+σ}l(R), l → 0, of rem:logenergy(b).
* **Corollary S.2 (dichotomy)** [proved, needs audit]. If ν is not a single atom and N(R) = O(R^{1+σ}), then
  N(R) ≥ cR^{1+σ} for all large R. Hence every ν that is not a single atom has either N ≍ R^{1+σ} or
  limsup N(R)/R^{1+σ} = ∞.
* Target (B) (index 1+β in thm:regvar) [open]: not attempted; the sign argument needs N = O(R^{1+σ}) (§4).

**New mechanism.** All previous windows estimates (thm:powergrowth Steps 3–4, R.3, R.5) bound the cross term
with the inner mass in absolute value. It has a sign: the inner mass pushes outward with G > 0, and its total push
on a window is at least Φ(T_1)·J_W, where Φ(T_1) = ∫_{[1,e^{T_1})}τ^{-β}dν → ∞ by thm:K unless ν is an atom.
The window self-energy is ≥ 0 (positive semi-definiteness, valid up to and including κ = 1+σ), and the outer
mass pulls with G < 0 and is o(1) under o(R^{1+σ}). No coercivity (𝓑(κ) > 0) is used, so κ = 1+σ is allowed.

**Cited (v16).** thm:K; cor:H1all (H1 for every k-reflectionless measure); lem:pointwise; rem:dilation;
lem:kernelG; lem:symbol(b),(d); Steps 1–2 of the proof of thm:powergrowth (eq:logeq and the absolute convergence
bound), which use only an upper bound for N and whose proofs do not use κ < 1+σ (checked below).

## 1. Setting (κ = 1+σ throughout)

Let κ = 1+σ, α = κ−β = 1−σ ∈ (½,1), so 1−α = σ > 0. Assume N(R) = o(R^κ).

(a) *Reductions.* The translate ν(·−1) is k-reflectionless (rem:dilation), supported in [1,∞), its distribution
function N(R−1) ≤ N(R) is o(R^κ), and it is a single atom iff ν is. So assume supp ν ⊂ [1,∞). By thm:K it suffices
to show Φ := ∫_{[1,∞)}τ^{-β}dν(τ) < ∞. Suppose Φ = ∞; then supp ν is unbounded (ν is locally finite).

(b) *Log coordinates* (proof of thm:powergrowth, Step 2). ρ = image of τ^{-κ}dν(τ) under τ ↦ log τ (on [0,∞)),
G(u) = e^{-αu}[1+k(e^u−1)], b_n = ρ([n,n+1]) (n ∈ ℤ, b_n = 0 for n < −1). Since b_n ≤ e^{-κn}N(e^{n+1}) =
e^κ N(e^{n+1})e^{-κ(n+1)}: **b_n → 0** and B := sup_n b_n < ∞.

(c) *Facts from the proof of thm:powergrowth.*
(F1) By cor:H1all and lem:pointwise there is c_1 ∈ ℝ with ∫G(x−y)dρ(y) = c_1e^{-αx} for ρ-a.e. x ≥ 0 (eq:logeq;
  Steps 1–2: V(t) = ∫[k(t−τ)+τ^{-β}]dν(τ) = W_ν(t)+ν({1}) = c_1 ν-a.e., and V(e^x) = e^{αx}∫G(x−y)dρ(y) by
  homogeneity of k). For every L, ∫_{[0,L]}∫|G(x−y)|dρ(y)dρ(x) < ∞ (Step 2: (H1) for τ ≤ 2e^L, the bound
  β2^{1+β}e^Lτ^{-1-β} and restricted growth for τ > 2e^L). Neither argument uses the value of κ.
(F2) *Positive semi-definiteness at κ = 1+σ.* β < κ < 1+β, so by lem:kernelG G ∈ L¹, Ĝ(ξ) = 𝓑(κ+iξ), and
  G_e(u) = ½(G(u)+G(−u)) is continuous, bounded, with exponential decay (rate min(α,1−α) = σ). Since G is real,
  Ĝ_e(ξ) = Re𝓑(1+σ+iξ), which is 0 at ξ = 0 (lem:symbol(b)) and > 0 for ξ ≠ 0 (lem:symbol(d)). As in Step 5:
  ∫Ĝ_e(ξ)e^{-εξ²}dξ = 2π(G_e * heat kernel)(0) → 2πG_e(0) = 2π, and monotone convergence (Ĝ_e ≥ 0) gives
  Ĝ_e ∈ L¹, hence G_e(u) = (2π)^{-1}∫Ĝ_e(ξ)e^{iuξ}dξ for all u. For every finite positive Borel measure μ, Fubini
  gives ∫∫G_e(x−y)dμ(x)dμ(y) = (2π)^{-1}∫Ĝ_e|μ̂|²dξ ≥ 0.
(F3) *Signs and bounds of G.* For u > 0, k(e^u−1) = (e^u−1)^{-β} > 0, so **G(u) ≥ e^{-αu}**. For u < 0,
  k(e^u−1) = −(1−e^u)^{-β} < −1, so **G(u) < 0**. Moreover |G(u)| ≤ C_3e^{(1−α)u} for u ≤ −1 (with v = e^u ≤ e^{-1},
  (1−v)^{-β}−1 ≤ βv(1−e^{-1})^{-1-β}) and |G(u)| ≤ C_3|u|^{-β} for −1 ≤ u < 0 (1−e^u ≥ |u|/e), with
  C_3 = max(β(1−e^{-1})^{-1-β}, e^{α+β}).

## 2. The window identity with a left cut [proved]

Let 0 ≤ T_1 < T, W = [T_1,T], J_W = ∫_W e^{-αx}dρ(x) ≥ 0, Φ(T_1) = ∫_{[0,T_1)}e^{αy}dρ(y) = ∫_{[1,e^{T_1})}τ^{-β}dν.
Integrate (F1) over x ∈ W against ρ and split y ∈ [0,T_1) ∪ W ∪ (T,∞); this is legitimate since
(x,y) ↦ 1_W(x)G(x−y) ∈ L¹(ρ⊗ρ) by (F1). Then

  c_1 J_W = Main_W + X_L + X_R,
  Main_W = ∫∫_{W×W}G(x−y)dρdρ,  X_L = ∫_{x∈W}∫_{y<T_1}G(x−y)dρ(y)dρ(x),  X_R = ∫_{x∈W}∫_{y>T}G(x−y)dρ(y)dρ(x).

* Main_W ≥ 0: exchanging x and y (absolutely convergent), Main_W = ∫∫G_e(x−y)dρ_Wdρ_W with ρ_W = ρ|_W finite;
  apply (F2).
* X_L ≥ Φ(T_1)J_W: on the domain y < T_1 ≤ x, so x−y > 0 and G(x−y) ≥ e^{-αx}e^{αy} by (F3).
* X_R ≤ 0: on the domain y > T ≥ x, so G(x−y) < 0 by (F3).

Hence 0 ≤ Main_W = c_1J_W − X_L − X_R ≤ (c_1 − Φ(T_1))J_W + |X_R|, i.e.

  (★)  (Φ(T_1) − c_1) J_{[T_1,T]} ≤ |X_R(T_1,T)|   for all 0 ≤ T_1 < T.

## 3. The outer term is small at well-chosen T [proved]

Let n ≥ 1 be an integer, T ∈ [n,n+1], T > T_1. Split |X_R| ≤ X^far + X^near according to y−x ≥ 1 or 0 < y−x < 1.

*Far pairs.* x ∈ W ⊂ [0,n+1] lies in some cell [p,p+1], 0 ≤ p ≤ n; y > n lies in some [q,q+1], q ≥ n; then
y−x ≥ q−p−1, so |G(x−y)| ≤ C_3e^{1−α}e^{-(1−α)(q−p)} by (F3). Summing over cells (overcounting is harmless):
X^far ≤ C_3e^{1−α} S_−(n)S_+(n), S_−(n) = Σ_{i≥0}e^{-(1−α)i}b_{n−i}, S_+(n) = Σ_{j≥0}e^{-(1−α)j}b_{n+j}.
Since b_m → 0 and b_m ≤ B, dominated convergence gives S_±(n) → 0.

*Near pairs.* X^near ≤ C_3 Y_T, Y_T = ∫∫_{x≤T<y<x+1}(y−x)^{-β}dρ(x)dρ(y). By Tonelli, since
|{T ∈ [n,n+1] : x ≤ T < y}| ≤ y−x and the set is empty unless x ∈ (n−1,n+1], y ∈ (n,n+2):
∫_n^{n+1}Y_TdT ≤ ∫∫_{x∈(n−1,n+1], y∈(n,n+2)}(y−x)^{1−β}dρdρ ≤ (b_{n−1}+b_n)(b_n+b_{n+1}) =: ε_n → 0.
So there is T_n ∈ [n,n+1] with Y_{T_n} ≤ ε_n, and, for every T_1 < n,

  |X_R(T_1,T_n)| ≤ C_3e^{1−α}S_−(n)S_+(n) + C_3ε_n =: δ_n → 0.        (3.1)

## 4. Proof of Theorem S.1 [proved, needs audit]

Under §1(a), Φ(T_1) ↑ Φ = ∞; fix T_1 with Φ(T_1) ≥ c_1 + 1. For integers n > T_1, (★) with T = T_n and (3.1) give
J_{[T_1,T_n]} ≤ δ_n → 0. J_{[T_1,T]} is nondecreasing in T, so J_{[T_1,∞)} = 0, i.e. ρ([T_1,∞)) = 0, i.e.
ν([e^{T_1},∞)) = 0, contradicting the unboundedness of supp ν. Hence Φ < ∞, and thm:K gives ν = cδ_p. ∎

**Target (A).** If N(R) = O(R^κ) with κ < 1+σ, then N(R) = o(R^{1+σ}) and Theorem S.1 applies. [proved, needs audit]

**Remarks.** (i) Only B < ∞ and b_n → 0 are used; b_n → 0 ⇔ ν([R,eR]) = o(R^{1+σ}) ⇔ N(R) = o(R^{1+σ}).
(ii) Sanity [numerical, evidence only; `code_S/check_star.py`, mpmath 30 digits]: for t_+^σdt, ρ = Lebesgue on ℝ
and c_1 = 0 (V is homogeneous of degree α > 0 and constant); as T−T_1 → ∞, X_L → ∫_0^∞sG(s)ds,
|X_R| → ∫_0^∞s|G(−s)|ds, Main_W → |X_R|−X_L, and Φ(T_1)J_W → 1/α². For β = 0.2, 0.5, 0.8: X_L = 2.13, 2.61, 3.63
≥ 1/α² = 1.23, 1.78, 2.78; |X_R| = 20.1, 8.38, 5.67; Main_W > 0; Re𝓑(1+σ+iξ) ≈ 0 at ξ = 0 and > 0 at
ξ = 0.5, 1, 3. So (★) holds there with b_n ≡ 1 (not → 0), as it must.
For κ > 1+σ, (F2) fails (Ĝ_e(0) = 𝓑(κ) < 0, lem:symbol(b)), consistent with the measures of thm:L.
(iii) The argument does not use R.3/rem:logenergy(a), coercivity, regular variation, or any lower bound for N.

## 5. Corollary S.2 (dichotomy) [proved, needs audit]

*Statement.* If ν is not a single atom and N(R) ≤ C_0R^{1+σ} for R ≥ 1, then N(R) ≥ cR^{1+σ} for large R.

*Proof.* Everything in §§1–3 except b_n → 0 holds (B < ∞), and (★), the bound for X^far and the averaging bound
hold verbatim. By thm:K, Φ = ∞ and supp ν is unbounded; choose T_1 with Φ(T_1) ≥ c_1+1 and ρ([T_1,T_1+1]) > 0, and
put j_0 = J_{[T_1,T_1+1]} > 0. For integers n ≥ T_1+1, (★) and §3 give
j_0 ≤ C_3e^{1−α}S_−(n)S_+(n) + C_3ε_n. Let s = 1−α = σ, and for J ≥ 1 put m_n(J) = max_{|m−n|≤J}b_m. Then
S_±(n) ≤ (m_n(J) + Be^{-sJ})/(1−e^{-s}) and ε_n ≤ 4m_n(J)². Fix J with C_3e^{s}(2Be^{-sJ})²/(1−e^{-s})² < j_0/2,
then η ∈ (0, Be^{-sJ}] with 4C_3η² < j_0/2. If m_n(J) ≤ η, the bound gives j_0 < j_0/2 + j_0/2, absurd. Hence
m_n(J) > η for every n ≥ T_1+1: some m ∈ [n−J,n+J] has ν([e^m,e^{m+1}]) ≥ e^{κm}b_m > ηe^{κ(n−J)}. So, for
n ≥ max(T_1+1, J), N(e^{n+J+1}) ≥ ηe^{κ(n−J)}, and by monotonicity N(R) ≥ ηe^{-κ(2J+2)}R^κ for all large R. ∎

## 6. What is not done

* Target (B) [open]: excluding index 1+β in thm:regvar. Theorem S.1 does not apply (N ≠ O(R^{1+σ})), and the
  sign argument at κ = 1+σ then gives only (Φ(T_1)−c_1)J ≤ |X_R| with both sides of order l(R)² × powers. Not
  attempted further.
* Stronger question of conj:growth for ν with limsup N/R^{1+σ} = ∞ (is liminf N/R^{1+σ} > 0?) [open].
* Audit points: (1) (F2) at the endpoint κ = 1+σ (lem:kernelG requires β < κ < 1+β: satisfied; lem:symbol(d)
  gives Re𝓑 > 0 only for ξ ≠ 0, which suffices for ≥ 0); (2) eq:logeq at κ = 1+σ (Steps 1–2 of thm:powergrowth
  are stated for β ≤ κ < 1+σ, but their proofs never use κ < 1+σ); (3) the Fubini splittings in §2 (covered by
  the L¹ bound of (F1) since W ⊂ [0,T]).
