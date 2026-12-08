# Constructor A — N151 / P038-Q2 (real-variable proof of the Beurling–Malliavin energy theorem)

Mechanism assigned: the real-variable (Hilbert transform) method of [MNH] and its extension [Va].
Tags: **[proved]** (complete argument here, possibly citing a stated published lemma), **[sketch]**, **[conjecture]**,
**[numerical]**, **[failed]**. Nothing here has been audited yet. The claims ledger is at the end.

## 0. Conventions

* dP = dx/(π(1+x²)); L¹(P) = L¹(ℝ, dP). For F ∈ L¹(P), hF(x) = (1/π) p.v.∫ F(t)(1/(x−t) + t/(1+t²)) dt; h(const) = 0.
  For F ∈ L¹(dx) with compact support, hF = HF + const, where HF = (1/π) p.v.∫ F(t)/(x−t) dt.
* P_y(s) = y/(π(s² + y²)), Q_y(s) = s/(π(s² + y²)); for F ∈ L¹(P), u(x,y) = P_y * F(x) and
  ṽ(x,y) = ∫F(t)[Q_y(x−t) + t/(π(1+t²))] dt. Since P_y(x−t) + iQ_y(x−t) = (i/π)/(z − t), z = x + iy, the function u + iṽ is
  analytic in ℂ₊, and differentiating under the integral sign (legitimate for F ∈ L¹(P), y > 0) gives
  ∂_y u = −∂_x ṽ, because ∂_y P_y(s) = (s² − y²)/(π(s²+y²)²) = −∂_s Q_y(s).
* Blocks (as in [Va]): J₀ = [−2, 2), J_j = [2^j, 2^{j+1}), J_{−j} = [−2^{j+1}, −2^j) for j ≥ 1; |J_j| = 2^{|j|} for j ≠ 0.
  Dyadic cells of J_j (j ≠ 0) are the intervals obtained from J_j by repeated halving.
* ω-majorant language: Ω = log(1/ω) ≥ 0. ω is *σ-admissible* if some nonzero f ∈ L² with spec f ⊂ [0, σ] has
  |f| ≤ ω; *fully admissible* if this holds for every σ > 0.
* **Theorem 1 of [MNH, §1.14] = Theorem B of [Va]** (used as a black box in §§1–3): if Ω₁ ≥ 0, Ω₁ ∈ L¹(P),
  hΩ₁ ∈ Lip(ℝ) and ‖(hΩ₁)′‖_∞ < πσ, then e^{−Ω₁} is σ-admissible.
* Ω_ε := P_ε * Ω, so ω_ε = e^{−Ω_ε}.
* References: [MNH], [Va] as in `NOTE.md`; [BH] = A. D. Baranov, V. P. Havin, *Admissible majorants for model subspaces
  and arguments of inner functions* (cited in [MNH, §3.5.4] for the necessity of their congruence (3.4); not consulted).

## 1. Lemma 1 (local Nazarov lemma without regularity) — [proved, modulo the cited geometric Lemma 3 of [Va]]

**Definitions.** Let I be a bounded interval, δ ∈ (0, 1], f ≥ 0 measurable on I. A dyadic subcell a ⊆ I is
*δ-essential* if ess sup_a f ≥ δ|a|/2. A_M(f, I, δ) denotes the set of maximal δ-essential cells (they are pairwise
disjoint).

**Lemma 1.** If ess sup_I f ≤ δ|I|, there is a locally Lipschitz F ≥ 0 on ℝ such that
1. F = 0 off (3/2)I;
2. F ≥ f a.e. on I;
3. hF is Lipschitz and ‖(hF)′‖_∞ ≤ A₀δ;
4. ∫F ≤ A₀ δ Σ_{c∈A_M} |c|² ≤ 4A₀ δ^{−1} Σ_{c∈A_M} (ess sup_c f)²,

with an absolute constant A₀.

*Proof.* This is the proof of Lemma 2 of [Va] (= main lemma of [MNH, §2.6]) stopped *before* Lemma 4 of [Va] is
invoked; we check that no step before that point uses regularity of f.
(a) *System of cells.* For a ∈ A_M let t(a) be its tail ([Va, §2]; [MNH, §2.6.5]): t₀(a) = {a}, and t_p(a) (p ≥ 1)
consists of the dyadic cells of length |a|2^{−p} filling {x : |a|/2 + |a|Σ_{q<p}(3/2)^q ≤ |x − c_a| < |a|/2 + |a|Σ_{q≤p}(3/2)^q}.
Let B = ∪_{a∈A_M} t(a) and τ = {c ∈ B^max : c ⊆ I}. The definition uses only the family A_M. Since the tails of any single
a cover ℝ, τ covers I up to a null set (if A_M = ∅, then f = 0 a.e. by the Lebesgue differentiation theorem, and F = 0
works).
(b) *Heights.* Every c ∈ τ satisfies ess sup_c f ≤ δ|c|: for c = I this is the hypothesis; otherwise, if
ess sup_c f > δ|c|, then the parent c♯ ⊆ I satisfies ess sup_{c♯} f > δ|c| = δ|c♯|/2, so c♯ is essential, is contained in
some a ∈ A_M ⊂ B, and c is not maximal in B, a contradiction.
(c) *Geometry.* [Va, Lemma 3] (proof in [MNH, §2.6.6]): if a ∈ τ, b ∈ τ ∖ N(a), where
N(a) = {b ∈ τ : d(a, b) ≤ 2|a|, 1/2 ≤ |a|/|b| ≤ 2}, then d(2a, 2b) ≥ |a|/2 when |b| ≤ 2|a|, and d(2a, 2b) ≥ 2·3^{k−2}|a| when
|b| = 2^k|a|, k ≥ 2; and #N(a) ≤ 9. This is a statement about the tail construction only, so it holds for every f.
(d) *Majorant.* Fix φ ∈ C^∞, 0 ≤ φ ≤ 1, φ = 1 on [−1/2, 1/2], φ = 0 off [−3/4, 3/4], and put
φ_a(x) = δ|a| φ((x − c_a)/|a|), F = Σ_{a∈τ} φ_a. Item 1 is clear. Item 2: for x ∈ a ∈ τ, F(x) ≥ δ|a| ≥ f(x) for a.e. x, by
(b). Item 3: (Hφ_b)′(x) = δ (Hφ)′((x − c_b)/|b|), so ‖(Hφ_b)′‖_∞ ≤ ‖(Hφ)′‖_∞ δ; the sums S₁, S₂, S₃ of [Va, p. 10] are
bounded by A δ using only (c), the bound ∫φ_b ≤ (3/2)δ|b|², and |(Hφ_b)′(x)| ≤ (1/π)∫φ_b(t)/(t − x)² dt off supp φ_b.
The series Σ(Hφ_b)′ converges absolutely and uniformly, so hF = Σ hφ_b + const is Lipschitz with the stated constant.
Item 4: ∫φ_b ≤ (3/2)δ|b|², every cell of τ is a cell of some tail t(c), c ∈ A_M, and t_p(c) has at most 2·3^p cells of
length |c|2^{−p}, so (formula (4) of [Va]) ∫F ≤ (3/2)δ Σ_{c∈A_M} |c|² (1 + 2Σ_{p≥1} 3^p 4^{−p}) = (21/2)δ Σ_{c∈A_M} |c|². Finally ess sup_c f ≥ δ|c|/2 for c ∈ A_M gives
δ|c|² ≤ 4(ess sup_c f)²/δ. ∎

*Remark.* [Va] asserts F ∈ C^∞; if cells of τ accumulate, F is only locally Lipschitz, which is all that is needed.

## 2. Lemma 2 (global criterion: the Nazarov cost) — [proved, given Lemma 1 and Theorem 1 of [MNH]]

**Definition.** For Ω ≥ 0 measurable and δ ∈ (0, 1], the *Nazarov cost* is
N_δ(Ω) = Σ_{j≠0} 4^{−|j|} δ Σ_{c∈A_M(Ω|_{J_j}, J_j, δ)} |c|²  (∈ [0, ∞]).
For c ∈ A_M with c ≠ J_j, the parent is not essential, so ess sup_c Ω ∈ [δ|c|/2, δ|c|), and
N_δ(Ω) ≍ δ^{−1} Σ_c (ess sup_c Ω / dist(c, 0))²: the cost is a square sum of the heights of k = Ω/x over the maximal
essential cells.

**Lemma 2.** Let Ω ≥ 0, Ω ∈ L¹(P) ∩ L^∞_loc(ℝ). If N_δ(Ω) < ∞ for every δ ∈ (0, 1], then for every η > 0 there is
Ω₁ ∈ L¹(P) with Ω₁ ≥ Ω a.e. and ‖(hΩ₁)′‖_∞ ≤ η. Consequently ω = e^{−Ω} is fully admissible.

*Proof.* Fix η and put δ = η/(6A₀), τ₁ = πη/(32A₀). A block J_j that is itself essential contributes exactly δ to
N_δ(Ω); hence only finitely many blocks are essential, and for all other blocks ess sup_{J_j} Ω < δ|J_j|/2. Choose N such
that no J_j with |j| > N is essential and Σ_{|j|>N} 4^{−|j|} A₀δ Σ_{c∈A_M(Ω|J_j)} |c|² ≤ τ₁ (a tail of the convergent
series A₀N_δ(Ω)). Let B = ess sup_{[−2^{N+1}, 2^{N+1}]} Ω < ∞ and Ω′ = (Ω − B)₊, which vanishes a.e. on
[−2^{N+1}, 2^{N+1}]. For |j| > N let f_j = Ω′|_{J_j}. Then ess sup f_j ≤ δ|J_j|; every δ-essential cell of f_j is δ-essential
for Ω (f_j ≤ Ω), so each c′ ∈ A_M(f_j) lies in some c ∈ A_M(Ω|_{J_j}), and for pairwise disjoint c′ ⊂ c,
Σ|c′|² ≤ |c| Σ|c′| ≤ |c|². Lemma 1 gives F_j with ∫F_j ≤ A₀δ Σ_{c∈A_M(Ω|J_j)} |c|². Put Ω₁ = B + Σ_{|j|>N} F_j.
* Ω₁ ≥ Ω: on [−2^{N+1}, 2^{N+1}], Ω ≤ B a.e.; on J_j (|j| > N), Ω ≤ B + f_j ≤ B + F_j a.e.
* Ω₁ ∈ L¹(P): supp F_j ⊂ (3/2)J_j ⊂ {|x| ≥ (3/4)2^{|j|}}, so ∫F_j dP ≤ (16/(9π)) 4^{−|j|} ∫F_j, which is summable.
* Derivative: h(B) = 0 and (hF_j)′ = (HF_j)′. Fix x. At most three j satisfy x ∈ 2J_j (2J_j = concentric double); for
  them |(hF_j)′(x)| ≤ A₀δ. For the others, dist(x, (3/2)J_j) ≥ |J_j|/4, so
  |(hF_j)′(x)| = |(1/π)∫F_j(t)(x − t)^{−2} dt| ≤ (16/π) 4^{−|j|} ∫F_j. Hence
  |(hΩ₁)′(x)| ≤ 3A₀δ + (16/π)τ₁ ≤ η/2 + η/2 = η.
Full admissibility: apply Theorem 1 of [MNH] to Ω₁ (Ω₁ ≥ 0 and Ω₁ ∈ L¹(P)) with any σ > η/π; then e^{−Ω₁} ≤ ω is
σ-admissible; η > 0 is arbitrary. ∎

*Remarks.* (i) The conclusion is additive: if Ω = Ω_a + Ω_b and both satisfy the conclusion, so does Ω (add the two
majorants). So the class of Ω covered by the method is a convex cone, even though N_δ is not additive.
(ii) [MNH, §2.5.4] and [Va, Lemma 4 and (7)–(9)] are exactly proofs that N_δ(Ω) < ∞ for Lipschitz and V_β functions:
they bound (ess sup_c Ω)² by the area of Ω near c plus a regularity term. Lemma 2 isolates N_δ as the only quantity the
method needs.

## 3. Theorem A (one-sided V_β; a class strictly larger than V_β) — [proved, given Lemmas 1–2]

**Definition.** For j ≠ 0 let J_j⁺ be the block immediately to the right of J_j (J_j⁺ = J_{j+1} for j ≥ 1,
J_{−j}⁺ = J_{−j+1} for j ≥ 2, J_{−1}⁺ = J₀) and Ĵ_j = J_j ∪ J_j⁺. For β ∈ (0, 1], Ω belongs to **V_β^→** if there are
κ_j ≥ 0 with
  Ω(y) ≥ Ω(x) − κ_j (y − x)^β  for a.e. (x, y) with x ∈ J_j, y ∈ Ĵ_j, x < y,        (A1)
and S := Σ_{j≠0} 2^{−|j|} κ_j^{1/(1−β)} < ∞ if β < 1, resp. sup_j κ_j < ∞ if β = 1.
Condition (A1) bounds only how fast Ω can *decrease* to the right; Ω may increase arbitrarily fast, even jump up.
V_β ⊂ V_β^→ with κ_j^→ = 2^{1−β} max(κ_j, κ_{j⁺}) (j⁺ = index of J_j⁺): a continuous function that is β-Hölder
on J_j and on J_j⁺ satisfies |Ω(y) − Ω(x)| ≤ max(κ_j, κ_{j⁺})(a^β + b^β) ≤ 2^{1−β} max(κ_j, κ_{j⁺})(a + b)^β across the
common endpoint, and Σ 2^{−|j|}(κ_j^→)^{1/(1−β)} ≤ C_β S.

**Theorem A.** If Ω ≥ 0, Ω ∈ L¹(P) ∩ L^∞_loc and Ω ∈ V_β^→ for some β ∈ (0, 1], then N_δ(Ω) < ∞ for every δ ∈ (0, 1];
hence (Lemma 2) ω = e^{−Ω} is fully admissible. The same holds for the mirror class V_β^← (reflect x ↦ −x).

*Proof.* Write â_j = 4^{−|j|}∫_{Ĵ_j} Ω. Every point lies in at most two sets Ĵ_j and 4^{−|j|} ≤ 64/(1 + x²) on Ĵ_j, so
Σ_j â_j ≤ 128π ∫Ω dP < ∞; in particular â_j → 0.

*Step 1 (only finitely many essential blocks).* Let H = ess sup_{J_j} Ω. By Fubini, for a.e. x₀ inequality (A1) holds for
a.e. y; pick such an x₀ ∈ J_j with Ω(x₀) > 3H/4. Put ρ = min(2^{|j|−1}, (H/(4κ_j))^{1/β}); then [x₀, x₀ + ρ] ⊂ Ĵ_j and
Ω ≥ 3H/4 − κ_jρ^β ≥ H/2 a.e. on it. If ρ = 2^{|j|−1}: H 2^{|j|}/4 ≤ ∫_{Ĵ_j}Ω, i.e. H/2^{|j|} ≤ 4â_j. Otherwise
(H/2)(H/(4κ_j))^{1/β} ≤ 4^{|j|}â_j, i.e. (H/2^{|j|})^{1+1/β} ≤ 2·4^{1/β}(κ_j 2^{−|j|(1−β)})^{1/β} â_j, and
κ_j 2^{−|j|(1−β)} = (κ_j^{1/(1−β)}2^{−|j|})^{1−β} ≤ S^{1−β} (β < 1), resp. ≤ sup κ (β = 1). Either way H/2^{|j|} → 0, so
for |j| ≥ N(δ) the block J_j is not δ-essential and the parent of every c ∈ A_M(Ω|_{J_j}) lies in J_j.

*Step 2 (one-sided Hadamard–Landau).* Let |j| ≥ N(δ), c ∈ A_M(Ω|_{J_j}, δ), H_c = ess sup_c Ω, so
δ|c|/2 ≤ H_c < δ|c|. Pick x₀ ∈ c as in Step 1 with Ω(x₀) > 3H_c/4, put ρ_c = min(|c|/2, (H_c/(4κ_j))^{1/β}) and
R_c = [x₀, x₀ + ρ_c]. Then R_c ⊂ c ∪ c⁺ with c⁺ := c + |c| (a standard dyadic interval inside Ĵ_j, because |c| ≤ |J_j|/2
and |J_j⁺| ≥ |J_j|/2), and Ω ≥ H_c/2 a.e. on R_c.
* If ρ_c = (H_c/(4κ_j))^{1/β}: ∫_{R_c}Ω ≥ (H_c/2)(H_c/(4κ_j))^{1/β}, so H_c^{1+β} ≤ 8κ_j(∫_{R_c}Ω)^β, and with
  H_c^{1−β} ≤ (δ|c|)^{1−β}: H_c² ≤ 8κ_j(∫_{R_c}Ω)^β(δ|c|)^{1−β}.
* If ρ_c = |c|/2: ∫_{R_c}Ω ≥ H_c|c|/4 ≥ H_c²/(4δ).
Hence H_c² ≤ 4δ∫_{R_c}Ω + 8κ_j(∫_{R_c}Ω)^β(δ|c|)^{1−β}.        (A2)

*Step 3 (the sets R_c overlap at most twice).* The cells of A_M are pairwise disjoint, so a point lies in at most one c.
Suppose y ∈ (R_{c₁} ∖ c₁) ∩ (R_{c₂} ∖ c₂) with c₁ ≠ c₂. Then y ∈ c₁⁺ ∩ c₂⁺; these are standard dyadic intervals, so
WLOG c₁⁺ ⊊ c₂⁺ (equality would force c₁ = c₂), whence |c₁| ≤ |c₂|/2. Let a = right end of c₂ and b = right end of c₁.
Since R_{c₂} ⊂ [a − |c₂|, a + |c₂|/2), y < a + |c₂|/2. If b = a then c₁ ⊂ c₂, impossible; so b > a, and b, a are
multiples of |c₁|, so c₁ ⊂ [a, y) ⊂ R_{c₂}. Thus Ω ≥ H_{c₂}/2 ≥ δ|c₂|/4 a.e. on c₁. The dyadic cell d ⊃ c₁ with
|d| = |c₂|/2 is the left half [a, a + |c₂|/2) of c₂⁺, and ess sup_d Ω ≥ δ|c₂|/4 = δ|d|/2. The block J_{j₁} ∋ c₁ contains d
(otherwise J_{j₁} ⊊ d, and ess sup_{J_{j₁}} Ω ≥ ess sup_{c₁} Ω ≥ δ|c₂|/4 = δ|d|/2 > δ|J_{j₁}|/2, so J_{j₁} would be
essential, contrary to Step 1); so d is an essential cell of J_{j₁}; maximality of c₁ forces c₁ = d, hence b = a + |c₂|/2 ≤ y, a
contradiction. So the sets R_c ∖ c are pairwise disjoint and Σ_c ∫_{R_c}Ω ≤ 2∫ (over the union), with R_c ⊂ Ĵ_j for
c ⊂ J_j.

*Step 4 (summation).* Summing (A2) over c ∈ A_M(Ω|_{J_j}), using Step 3 and Hölder's inequality
Σ a_c^β b_c^{1−β} ≤ (Σa_c)^β(Σb_c)^{1−β} with Σ_c δ|c| ≤ δ2^{|j|}:
Σ_c H_c² ≤ 8δ∫_{Ĵ_j}Ω + 16κ_j(∫_{Ĵ_j}Ω)^β(δ2^{|j|})^{1−β}.
With δ|c|² ≤ 4H_c²/δ this gives
4^{−|j|} δ Σ_c |c|² ≤ 32 â_j + 64 δ^{−β} κ_j 2^{−|j|(1−β)} â_j^β.
For β < 1, Hölder's inequality over j gives
Σ_j κ_j2^{−|j|(1−β)}â_j^β ≤ (Σ_j â_j)^β (Σ_j κ_j^{1/(1−β)}2^{−|j|})^{1−β} = (Σâ_j)^β S^{1−β} < ∞.
For β = 1 the right side is (32 + 64κ_j/δ)â_j, summable since sup κ_j < ∞. Each of the finitely many blocks with
|j| < N(δ) contributes at most 4^{−|j|}δ|J_j|² = δ. So N_δ(Ω) < ∞. ∎

**Corollary A′ (cone).** e^{−Ω} is fully admissible whenever Ω = Σ_{i=1}^m Ω_i with each Ω_i ≥ 0 in
L¹(P) ∩ L^∞_loc ∩ (V_{β_i}^→ ∪ V_{β_i}^← ∪ V_{β_i}) (Remark (i) after Lemma 2). [proved]

**Examples showing that Theorem A goes beyond Lipschitz and V_β.**
* (E1) Discontinuous Ω [proved]: Ω = Σ_{n≥n₀} T_n, T_n(x) = (H_n − (x − x_n))₊ 1_{x≥x_n}, x_n = (3/2)2^n, H_n = 2^n/n
  (each tooth: vertical rise, slope −1 fall, support inside J_n). ∫T_n dP ≤ H_n²/(2πx_n²)·(1+o(1)) = O(n^{−2}), so
  Ω ∈ L¹(P); (A1) holds with β = 1, κ_j = 1; Ω is not continuous, so Ω ∉ V_β for every β. (E(Ω/x) = ∞ here.)
* (E2) Continuous, finite energy, not in any V_β [proved]: replace the vertical rise of T_n by a linear ramp on
  [x_n − w_n, x_n], w_n = H_n e^{−√n} (support still inside J_n for n ≥ 4). Ω is absolutely continuous with Ω′ ≥ −1, so
  (A1) holds with β = 1, κ = 1. Its β-Hölder constant on J_n is ≥ H_n/w_n^β = H_n^{1−β}e^{β√n}, so
  2^{−n}κ_n^{1/(1−β)} ≥ (1/n)e^{β√n/(1−β)} → ∞ and Ω ∉ V_β for each β ∈ (0, 1); also Ω ∉ Lip.
  *Energy.* E(λF(·/λ)) = λ²E(F), so E(T_n) = H_n²E(F_ρ) with ρ = w_n/H_n = e^{−√n}, where F_ρ rises linearly from 0 to 1
  on R = [−ρ, 0] and falls as (1 − x)₊ on [0, 1]. Split the pairs (x, y):
  (1) both in R: (F(x) − F(y))² = (x − y)²/ρ², total 1;
  (2) x ∈ R, y < −ρ: ∫_R F(x)²/(x + ρ) dx = ∫_0^ρ t/ρ² dt = 1/2;
  (3) x ∈ R, y > 0: |F(x) − F(y)| ≤ min(1, |x|/ρ + y), and ∫_R∫_{y>0} min(1, 2x²/ρ² + 2y²)(|x| + y)^{−2} dy dx ≤ 1 + 3ρ;
  (4) y < −ρ < 0 < x: ∫_0^1 F(x)²/(x + ρ) dx ≤ log((1 + ρ)/ρ);
  (5) both > 0 (resp. both < −ρ): at most E((1 − |x|)₊) < ∞ (resp. 0).
  Counting both orders, E(F_ρ) ≤ C + 2 log(1/ρ), so E(T_n) ≤ H_n²(C + 2√n). With a smooth g_n supported in J_n,
  g_n = 1/x on supp T_n, |g_n| ≤ 2^{−n}, |g_n′| ≲ 4^{−n}, as in (B1)(ii):
  E(T_n/x) ≤ 2·4^{−n}E(T_n) + C2^{−3n}∫T_n² ≲ (1 + √n)n^{−2} + n^{−3}.
  For nonnegative functions with disjoint supports the cross terms of E are ≤ 0 (since (f(x)−f(y))(g(x)−g(y)) =
  −f(x)g(y) − f(y)g(x)), so by Fatou E(Ω/x) ≤ Σ_n E(T_n/x) < ∞.
So Theorem A gives full admissibility of ω itself (not only of ω_ε) for finite-energy Ω outside Lip ∪ ⋃_β V_β.
Novelty: not checked against the literature (needs a `literature.md` pass); Vasilyev's open question asks for
Orlicz-type weakenings of V_β, not one-sided ones.

## 4. Lemma N (Poisson upper bound for majorants with upper-Lipschitz Hilbert transform) — [proved, citing the classical fact (F)]

**(F)** (M. Riesz–Smirnov, transported from the disc to ℂ₊ by the Cayley map, under which dP becomes normalized arc
length): if G ∈ L¹(P) and hG ∈ L¹(P), then the conjugate Poisson integral of G equals the Poisson integral of hG up to an
additive constant: ṽ_G(·, y) = P_y * hG + const.

**Lemma N.** Let Ω₁ ∈ L¹(P) with hΩ₁ Lipschitz on ℝ and (hΩ₁)′ ≤ C₁ a.e. Then for every y > 0,
Ω₁(x) ≤ P_y * Ω₁(x) + C₁ y for a.e. x. If moreover ‖(hΩ₁)′‖_∞ ≤ C₂, then |P_y * Ω₁ − Ω₁| ≤ C₂ y a.e.

*Proof.* Fix a > 0 and set G = Ω₁(· + a) − Ω₁ ∈ L¹(P). The change of variables t ↦ t + a shows
h(Ω₁(· + a)) = (hΩ₁)(· + a) + c_a and ṽ_{Ω₁(·+a)}(x, y) = ṽ(x + a, y) + c_a′ (the kernel differences are O((1+t²)^{−1}),
so the constants are finite). Hence hG = D_a + c_a with D_a(x) = hΩ₁(x + a) − hΩ₁(x), |D_a| ≤ Lip(hΩ₁)·a, so
hG ∈ L^∞ ⊂ L¹(P), and (F) gives ṽ(x + a, y) − ṽ(x, y) = P_y * D_a(x) + α(a, y). The left side minus P_y * D_a is harmonic
in (x, y) and independent of x, hence α(a, y) = α₀(a) + α₁(a)y; ∂_x ṽ → 0 as y → ∞ (dominated convergence) while
P_y * D_a stays bounded, so α₁ = 0; letting y → 0 at a common Lebesgue point gives α₀ = 0. Since D_a ≤ C₁a and P_y is a
probability density, ṽ(x + a, y) − ṽ(x, y) ≤ C₁a, so ∂_x ṽ ≤ C₁ in ℂ₊. By §0, ∂_y u = −∂_x ṽ ≥ −C₁, so for 0 < y₀ < y,
u(x, y) ≥ u(x, y₀) − C₁(y − y₀); letting y₀ → 0 at Lebesgue points of Ω₁ gives the first claim. The second follows in the
same way from |∂_x ṽ| ≤ C₂. ∎

*Numerical sanity check* [numerical]: `code/check_lemmaN.py` (FFT, 20 random sums of smooth bumps, y ∈ [0.01, 10])
finds max over the grid of (F − P_yF − C₁y)/(1 + max F) and of (|P_yF − F| − C₂y)/(1 + max F) equal to −1.1·10^{−6}
(no violation).

*Meaning.* A majorant usable in Theorem 1 of [MNH] can only exceed its Poisson average by C₁y at height y. A tall
peak of height H must therefore carry mass ≳ H²/C₁ within distance H/C₁: this is the "height² ≲ area" mechanism of
(U3), now as a property of *every* admissible majorant, not of the construction.

## 5. Proposition B (the two-step method cannot prove the energy theorem) — [proved, given Lemma N]

**Construction.** For L ≥ 1 let ψ_L(r) = min(1, L^{−1} log₊(1/r)), r ≥ 0. Fix ρ = 1/4 and, for j ≥ j₀,
X_j = 2^j, x_j = (3/2)X_j, ℓ_j = ρX_j, h_j = j^{−1/2}, L_j = j/4, H_j = X_j h_j, and
  Ω = Σ_{j≥j₀} Ω_j,  Ω_j(x) = H_j ψ_{L_j}(|x − x_j|/ℓ_j).
Ω_j ≥ 0 is supported in [x_j − ℓ_j, x_j + ℓ_j] ⊂ J_j, equals H_j on |x − x_j| ≤ r_j := ℓ_j e^{−L_j} ≥ 2^{0.63j−2}, and has
the logarithmic profile (H_j/L_j) log(ℓ_j/|x − x_j|) for r_j ≤ |x − x_j| ≤ ℓ_j ("log-spike"). Ω is continuous and locally
Lipschitz but not globally Lipschitz.

**Proposition B.** (B1) L(Ω) < ∞ and E(Ω/x) < ∞.
(B2) For every ε ∈ (0, 1] and all C₀, C₁ < ∞ there is no Ω₁ ∈ L¹(P) with Ω₁ ≥ Ω_ε − C₀ a.e. such that hΩ₁ is Lipschitz
with (hΩ₁)′ ≤ C₁ a.e. The same holds with Ω_ε replaced by Ω.
(B3) Consequently neither Theorem 1 of [MNH] nor its one-sided refinement [MNH, §1.11] (which still needs
(hΩ₁)′ ≤ C) applies to any minorant of e^{C₀}ω_ε or of e^{C₀}ω; in particular no analogue of Nazarov's Theorem 2 or of
[Va, Lemma 1] holds for this finite-energy Ω, and N_δ(Ω) = N_δ(Ω_ε) = ∞ for all δ (directly: for large j every
dyadic cell of J_j containing x_j and of length ≤ H_j/δ is essential, so the maximal essential cell containing x_j has
length ≥ H_j/(2δ) and contributes ≥ h_j²/(4δ); Σ h_j² = ∞). Yet ω_ε is fully admissible for every
ε > 0 by the classical energy theorem (and, by a real-variable argument, by Example C below).

*Proof of (B1).* L(Ω): ∫ψ_L(|s|/ℓ) ds = 2ℓ∫₀¹ψ_L ≤ 2ℓ/L (as ∫₀¹ log(1/r) dr = 1), and 1 + x² ≥ (5/4)²X_j² on supp Ω_j,
so ∫Ω_j dP ≤ H_j·2ℓ_j/(L_j π (25/16) X_j²) ≤ h_j/L_j = 4j^{−3/2}, summable.
Energy: (i) E(ψ_L(|·|)) ≤ 2π²/L. Indeed E(u) = 4π²∫|ξ||û(ξ)|²dξ = 2π·D(Pu), where D is the Dirichlet integral of the
harmonic extension (Fourier computation: ∫|e^{2πihξ} − 1|²h^{−2}dh = 4π²|ξ| and ∫₀^∞|∇(û e^{−2π|ξ|y}e^{2πixξ})|² dy =
2π|ξ||û|²); by Dirichlet's principle D(Pu) ≤ D(U) for the radial extension U(z) = ψ_L(|z|) on ℂ₊, and
D(U) = π∫_{e^{−L}}^1 (Lr)^{−2} r dr = π/L. (Dirichlet integrals are used only to *verify a property of this example*.)
By scale invariance E(Ω_j) ≤ 2π²H_j²/L_j. [numerical] `code/check_energy_logspike.py` (FFT on periods 16 and 32,
which differ by < 0.5%) gives E(ψ_L)·L/(2π²) = 0.45, 0.63, 0.79, 0.89 for L = 1, 2, 4, 8: the bound holds and is
asymptotically sharp.
(ii) Let g_j ∈ C^∞ be supported in [X_j, 2X_j], g_j(x) = 1/x on supp Ω_j, |g_j| ≤ 1/X_j, |g_j′| ≤ C/X_j². Then
Ω_j/x = Ω_j g_j and, from (fg)(x) − (fg)(y) = g(x)(f(x) − f(y)) + f(y)(g(x) − g(y)),
E(Ω_j/x) ≤ 2X_j^{−2}E(Ω_j) + 2∫Ω_j(y)²∫(g_j(x) − g_j(y))²(x − y)^{−2}dx dy ≤ 4π²h_j²/L_j + C′X_j^{−3}∫Ω_j²,
and ∫Ω_j² ≤ H_j²·2ℓ_j∫₀¹ψ_L² ≤ 4ℓ_jH_j²/L_j² (∫₀¹log²(1/r)dr = 2), so E(Ω_j/x) ≤ C″(h_j²/L_j + h_j²/L_j²) = O(j^{−2}).
(iii) The Ω_j/x are nonnegative with disjoint supports, so all cross terms in E are ≤ 0 (§3, Example E2), and by
Fatou E(Ω/x) ≤ Σ_j E(Ω_j/x) < ∞.

*Proof of (B2).* Suppose Ω₁ exists; replacing Ω₁ by Ω₂ = Ω₁ + C₀ (h(const) = 0) we may assume Ω₂ ≥ Ω_ε ≥ 0, and
WLOG C₁ ≥ 1. For |x − x_j| ≤ 1 we have Ω_ε(x) ≥ H_j P_ε([−r_j + 1, r_j − 1]) ≥ H_j/2 for j large (r_j → ∞). By Lemma N
choose ξ_j with |ξ_j − x_j| ≤ 1 such that Ω₂(ξ_j) ≥ Ω_ε(ξ_j) ≥ H_j/2 and Ω₂(ξ_j) ≤ P_{y}Ω₂(ξ_j) + C₁y for all rational y > 0
(a countable family of null sets; then all y by continuity of y ↦ P_yΩ₂(ξ_j)). Take y_j = H_j/(4C₁), so
P_{y_j}Ω₂(ξ_j) ≥ H_j/4. Split ℝ into N_j = [x_j − X_j/8, x_j + X_j/8] and its complement. On the complement
|t − ξ_j| ≥ X_j/10 for large j, and one checks 1/(t − ξ_j)² ≤ 1700/(1 + t²) there (separately for |t| ≤ 4X_j and
|t| > 4X_j), while 1/(t − ξ_j)² → 0 pointwise; by dominated convergence
T_j := ∫_{ℝ∖N_j} Ω₂(t)(t − ξ_j)^{−2}dt → 0. The far part of P_{y_j}Ω₂(ξ_j) is ≤ (y_j/π)T_j ≤ H_j/8 once T_j ≤ πC₁/2.
Hence the near part is ≥ H_j/8, and since P_{y_j} ≤ 1/(πy_j),
∫_{N_j}Ω₂ ≥ πy_jH_j/8 = πH_j²/(32C₁). On N_j, 1 + t² ≤ 3X_j², so ∫_{N_j}Ω₂ dP ≥ h_j²/(96C₁) = 1/(96C₁ j). The N_j are
pairwise disjoint, so ∫Ω₂ dP = ∞, a contradiction. The same proof works with Ω in place of Ω_ε (Ω = H_j near x_j). ∎

*Why V_β and Lipschitz do not contain this Ω (consistency check).* Lipschitz plus L¹(P) forces Σ_j h_j² < ∞
([MNH, (2.14)]: height² ≤ 2k·area); here Σ_j h_j² = Σ 1/j = ∞. Likewise the β-Hölder constant of Ω on J_j is
≳ (H_j/L_j) r_j^{−β}, and 2^{−j}κ_j^{1/(1−β)} → ∞.

*Interpretation.* The only obstruction is the logarithmic profile: the Nazarov cap over a peak of height H costs
≈ H²/δ, while the energy of a log-spike of height H spread over L log-scales is ≈ H²/L and its area is ≈ Hℓ/L. By
Cauchy–Schwarz (Σ_{scales} osc)² ≤ (#scales)·Σ osc², so this logarithmic loss is the *only* way finite energy can defeat the
cap construction. Lemma N shows the loss is unavoidable for every majorant with (hΩ₁)′ bounded above, not just for
Nazarov's caps.

## 6. Theorem 1′ (quantized admissibility test) — [proved; a verbatim modification of [MNH, §§1.9–1.13]]

**Theorem 1′.** Let Ω₁ ≥ 0, Ω₁ ∈ L¹(P), σ > 0. Suppose there is a Lipschitz function g with ‖g′‖_∞ < πσ such that
hΩ₁ − g ∈ πℤ a.e. Then e^{−Ω₁} is σ-admissible.

(Theorem 1 of [MNH] is the case g = hΩ₁. In Theorem 1′, hΩ₁ may jump by integer multiples of π; at a jump of size πN
the function Ω₁ has a singularity N·log(1/|x − x₀|), i.e. ω₁ = e^{−Ω₁} has a zero of order N, and so does the function
f produced by the proof. Credit: [MNH, §3.5.4] state that admissibility is *equivalent* to solvability of their
congruence (3.4), which contains an integer-valued unknown k; Theorem 1′ is a special case of the sufficiency direction,
written in the form needed for Theorem D. What is new here is Proposition B, which shows that this extra freedom is
indispensable for the energy theorem.)

*Proof.* Run [MNH, §§1.10–1.13] with the phase φ := πσx + g instead of πσx + hΩ₁.
(a) Put s = φ − π⌊φ/π⌋ − π/2 ∈ [−π/2, π/2), M = h(s), m = e^{−M}. Since φ′ = πσ + g′ > 0, φ is Lipschitz and increasing,
so k = ⌊φ/π⌋ is nondecreasing and s = (Lipschitz) − (nondecreasing). The estimate of [MNH, §1.11] (J₂, J₃ bounded by
O(log(|x| + 2)); J₁ ≥ −(2/π)Lip(φ)) uses only these two properties of s, so log m = −M ≤ c₁ + c₂ log(|x| + 2).
(b) Congruence [MNH, §1.10]: one needs −hM ≡ πσx + hΩ₁ + const (mod π). By the inversion formula
h(h(s)) = −s + const for bounded s [MNH, §3.6.2], −hM = s + const ≡ φ = πσx + g ≡ πσx + hΩ₁ (mod π) a.e., because
hΩ₁ − g ∈ πℤ. Hence m²e^{−2Ω₁}e^{2πiσx} is outer.
(c) Polynomial correction [MNH, §1.13]: replace Ω₁ by Ω₀ = Ω₁ + γ, γ = A log(x² + k²); γ ∈ C¹, γ ∈ L¹(P) and
‖(hγ)′‖_∞ ≤ Const·A/k [MNH, §3.6.3]. Then hΩ₀ − (g + hγ) = hΩ₁ − g ∈ πℤ and ‖(g + hγ)′‖_∞ < πσ for k large, so (a)–(b)
apply to Ω₀, and the end of §1.13 gives f = Ext(m₀e^{−Ω₀}) ∈ H²_σ, f ≠ 0, |f| ≤ Const·e^{−Ω₁}. ∎

## 7. Theorem D (log-spike superpositions; finite-energy weights beyond every non-quantized majorant) — [proved, given Lemma 2 / Theorem A, Lemma N, Theorem 1′ and Kolmogorov's weak-type (1,1) theorem]

Fix χ ∈ C_c^∞, 0 ≤ χ ≤ 1, χ = 1 on [−1, 1], supp χ ⊂ [−2, 2], and put Φ(s) = χ(s) log(4/|s|) ≥ 0. Facts:
(Φ1) h(log(1/|x|)) = π·1_{(0,∞)} + const (log z has imaginary part π·1_{(−∞,0)} on ℝ; MNH, §3.6.1, identify h with
the boundary conjugate function).
(Φ2) Ψ := Φ − log(1/|s|) is C^∞ (= log 4 near 0) with Ψ′ ∈ L^∞, Ψ′(s) = 1/s for |s| ≥ 2; hence (hΨ)′ = H(Ψ′) is bounded,
so R := hΦ − π·1_{(0,∞)} is continuous with |R′(s)| ≤ C_Φ min(1, s^{−2}) (for |s| ≥ 4, (hΦ)′(s) = −(1/π)∫Φ(t)(s − t)^{−2}dt).

**Theorem D.** Let Ω ≥ 0 be measurable with
  Ω ≤ C + Ω_a + Σ_n min(H_n, θ_n log₊(ℓ_n/|x − x_n|)),
where Ω_a is a finite sum of nonnegative functions in L¹(P) ∩ L^∞_loc ∩ (V_β^→ ∪ V_β^← ∪ V_β) (any β's), H_n < ∞, θ_n > 0,
0 < ℓ_n ≤ (1 + |x_n|)/4, {x_n} has no finite accumulation point, and with N_n := ⌈θ_n⌉:
(D1) Σ_n N_n ℓ_n/(1 + x_n²) < ∞;
(D2) D(n₀) := sup_x Σ_{n>n₀} (N_n/ℓ_n) min(1, ℓ_n²/(x − x_n)²) → 0 as n₀ → ∞.
Then e^{−Ω} and, for every ε > 0, ω_ε = e^{−P_ε*Ω} are fully admissible.

*Proof.* Write Φ_n(x) = Φ((x − x_n)/ℓ_n) and m_n(x) = min(1, ℓ_n²/(x − x_n)²). Since D(0) ≤ Σ_{n≤n₀}N_n/ℓ_n + D(n₀) < ∞
and the n-th term of D(0) at x = x_n is N_n/ℓ_n ≥ 1/ℓ_n, we have ℓ_n ≥ 1/D(0) for all n.
Given η > 0, take Ω₁^a ≥ Ω_a with Ω₁^a ≥ 0, Ω₁^a ∈ L¹(P), ‖(hΩ₁^a)′‖_∞ ≤ η/2 (Corollary A′ / Lemma 2), choose n₀
with C_Φ D(n₀) ≤ η/2, put B = C + Σ_{n≤n₀} H_n and
  Ω₁ = B + Ω₁^a + Σ_{n>n₀} N_n Φ_n ≥ 0.
(a) *Ω₁ ≥ Ω.* For |x − x_n| ≤ ℓ_n, χ = 1, so N_nΦ_n(x) = N_n log(4ℓ_n/|x − x_n|) ≥ min(H_n, θ_n log₊(ℓ_n/|x − x_n|)); for
|x − x_n| > ℓ_n the n-th term of the hypothesis vanishes; the terms n ≤ n₀ are ≤ H_n; and Φ ≥ 0.
(b) *Ω₁ ∈ L¹(P).* On supp Φ_n, |x − x_n| ≤ 2ℓ_n ≤ (1 + |x_n|)/2, hence 1 + x² ≥ (1 + x_n²)/10, and
∫Φ_n dP ≤ (10/π)‖Φ‖₁ ℓ_n/(1 + x_n²) with ‖Φ‖₁ ≤ 4(1 + log 2); sum with (D1).
(c) *The phase.* By (Φ1), (Φ2) and the invariance of H under translations and dilations (h = H + const on compactly
supported functions), hΦ_n = π step_n + R((· − x_n)/ℓ_n) + c_n, where step_n = 1_{(x_n,∞)} if x_n ≥ 0 and
step_n = −1_{(−∞,x_n)} if x_n < 0 (both jump by +1 at x_n and vanish near 0; the constants c_n are absorbed). For the
partial sums S_M = B + Ω₁^a + Σ_{n₀<n≤M} N_nΦ_n put g_M = hS_M − π Σ_{n₀<n≤M} N_n step_n. Then g_M is Lipschitz and
|g_M′(x)| ≤ η/2 + C_Φ Σ_{n>n₀} (N_n/ℓ_n) m_n(x) ≤ η/2 + C_Φ D(n₀) ≤ η, uniformly in M. As M → ∞, S_M → Ω₁ in L¹(P)
(monotone convergence), so hS_M → hΩ₁ in P-measure by Kolmogorov's weak-type (1,1) theorem for the conjugate function
(transported by the Cayley map, under which dP becomes normalized arc length and h the circle conjugation up to an
additive constant). Along a subsequence hS_M → hΩ₁ a.e., and the step sums converge pointwise because they are locally
finite ({x_n} has no finite accumulation point). So g_M → g := hΩ₁ − π Σ_{n>n₀} N_n step_n a.e. along that
subsequence. The g_M are η-Lipschitz and converge at some point, so by Arzelà–Ascoli a further subsequence converges
locally uniformly to an η-Lipschitz function, which equals g a.e. Hence hΩ₁ − g ∈ πℤ a.e. with ‖g′‖_∞ ≤ η.
(d) *ω.* Theorem 1′ (σ > η/π) shows that e^{−Ω₁} ≤ e^{−Ω} is σ-admissible; η is arbitrary.
(e) *ω_ε.* By positivity, P_εΩ ≤ P_εΩ₁ = B + P_εΩ₁^a + Σ_{n>n₀} N_n P_εΦ_n (monotone convergence). Lemma N (two-sided)
gives P_εΩ₁^a ≤ Ω₁^a + ηε/2. Write Φ_n = log(ℓ_n/|· − x_n|) + Ψ_n with Ψ_n = Ψ((· − x_n)/ℓ_n). First,
P_ε * log(ℓ_n/|· − x_n|)(x) = log(ℓ_n/|x − x_n + iε|) ≤ log(ℓ_n/|x − x_n|). Second, Ψ_n ∈ L¹(P), hΨ_n is Lipschitz and
|(hΨ_n)′| ≤ C_Φ ℓ_n^{−1} m_n by (Φ2), so the proof of Lemma N (∂_y P_yΨ_n = −P_y * (hΨ_n)′) gives
|P_εΨ_n − Ψ_n| ≤ ε sup_{y≤ε} P_y * |(hΨ_n)′| ≤ εC_Φ ℓ_n^{−1}(4 + (16/π)ε/ℓ_n) m_n. The last step splits P_y * m_n(x) at
|u| = |x − x_n|/2 and uses ∫m_n = 4ℓ_n. With ℓ_n ≥ 1/D(0) this gives
Σ_{n>n₀} N_n|P_εΨ_n − Ψ_n| ≤ εC_Φ(4 + 6εD(0))D(n₀) =: C₂(ε, η). Hence P_εΩ ≤ Ω₁ + ηε/2 + C₂, and Theorem 1′ applied to
Ω₁ + ηε/2 + C₂ (same h) shows that ω_ε is σ-admissible for every σ > η/π. ∎

**Example C (the weight of Proposition B is reached).** [proved, given Theorem D] The weight of Proposition B is
Ω = Σ_j min(H_j, θ_j log₊(ℓ_j/|x − x_j|)) with θ_j = H_j/L_j = 4·2^j j^{−3/2}, ℓ_j = X_j/4 ≤ (1 + x_j)/4, C = 0, Ω_a = 0.
N_j = ⌈θ_j⌉ ≤ 4·2^j j^{−3/2} + 1.
(D1): N_jℓ_j/(1 + x_j²) ≤ (4·2^j j^{−3/2} + 1)(2^j/4)/(2.25·4^j) ≤ j^{−3/2} + 2^{−j}, summable.
(D2): a_j := N_j/ℓ_j ≤ 16 j^{−3/2} + 4·2^{−j} → 0. Fix x and let x_J be the point x_j nearest to x. For j < J,
|x − x_j| ≥ (3/8)2^J; for j > J, |x − x_j| ≥ (3/8)2^j. So m_j(x) ≤ (4/9)4^{j−J} for j < J and m_j(x) ≤ 4/9 for j > J, and
D(j₀) ≤ 2 sup_{j>j₀} a_j + (4/9)Σ_{j>j₀} a_j → 0.
So ω and every ω_ε are fully admissible **by a real-variable argument** (Theorem 1′ plus an explicit majorant), although
by Proposition B no majorant with (hΩ₁)′ bounded above exists.

*What Theorem D adds.* Combined with Proposition B: the real-variable method with the quantized test reaches
finite-energy weights that are out of reach of every majorant-plus-Theorem-1 argument (in particular of [MNH] and
[Va] and of Theorem A). The zeros of f sit at the centres of the log-spikes, with multiplicity ⌈θ_n⌉; the drift
condition (D2) is the real-variable form of "zeros of a function in PW_σ have density ≲ σ".

## 8. The missing lemma and the reduction

**Lemma (QN) — quantized Nazarov lemma under finite energy.**
Let Ω ≥ 0 with L(Ω) < ∞ and E(Ω/x) < ∞, and let ε > 0. For every η > 0 there are C < ∞, Ω₁ ∈ L¹(P) and a Lipschitz
function g with ‖g′‖_∞ ≤ η such that
  Ω₁ ≥ P_ε * Ω − C a.e.  and  hΩ₁ − g ∈ πℤ a.e.
*Status.* (QN) is **equivalent** to the p = ∞ energy theorem (Theorem R), so it is true by the classical theorem. What
is missing is a **real-variable proof** of (QN); that proof is the missing lemma.
Structured form (implies (QN) by the proof of Theorem D): P_ε * Ω ≤ C + Λ + Σ_n N_n Φ((x − x_n)/ℓ_n) with Λ ≥ 0,
Λ ∈ L¹(P), ‖(hΛ)′‖_∞ ≤ η/2, N_n ∈ ℕ, {x_n} locally finite, (D1) and (D2) with D(0) ≤ η/(2C_Φ).

**Theorem R (reduction).** (i) [proved, given Theorem 1′] (QN) implies the p = ∞ part of the Beurling–Malliavin
energy theorem: for every ε > 0, ω_ε is fully admissible.
(ii) [sketch; cites the necessity part of the criterion in [MNH, §3.5.4], proved in [BH]] Conversely, if ω_ε is fully
admissible then (QN) holds, even with g linear.
*Proof.* (i) Given σ > 0 take η < πσ and Ω₁, g, C from (QN). Then Ω₁ + C ≥ P_ε*Ω ≥ 0, h(Ω₁ + C) = hΩ₁, so Theorem 1′
shows that e^{−Ω₁−C} ≤ ω_ε is σ-admissible.
(ii) In [MNH, §3.5.4], θ-admissibility of ω is *defined* by the existence of m ∈ L^∞, m ≥ 0, m ≢ 0, with mω = |f| for
some f in the model space K_θ, and it is stated that admissibility forces solvability of their congruence (3.4) with
log m ∈ L¹(P) and an integer-valued unknown (necessity: [BH], where the inner factor is removed). For θ = e^{2πiσx},
(3.4) reads h(Ω_ε − log m) ∈ −πσx + πℤ + const (their conjugate functions written h). Put Ω₁ = Ω_ε − log m and
g = −πσx + const: then Ω₁ ≥ Ω_ε − log‖m‖_∞, Ω₁ ∈ L¹(P), and ‖g′‖ = πσ ≤ η once σ ≤ η/π. ∎
(Not re-verified here: that the m produced in [BH] after removing the inner factor is still bounded. MNH's formulation
asserts it, because boundedness of m is part of their definition of admissibility.)

**Why (QN) is the right missing lemma.**
1. *The quantization is necessary* [proved]: (QN) with the extra requirement hΩ₁ = g (no jumps), which is exactly what
   Theorem 2 of [MNH] and Lemma 1 of [Va] provide in their classes, is false for some finite-energy Ω (Proposition B).
   So no strengthening of Nazarov's or Vasilyev's majorant lemma can prove the energy theorem through Theorem 1; the
   test itself must be changed, and Theorem 1′ is the change.
2. *(QN) loses nothing* (Theorem R): every real-variable proof of the p = ∞ energy theorem along these lines amounts to a
   proof of (QN), and conversely. The content of such a proof is to build Ω₁ by local real-variable operations (caps and
   integer logarithmic pieces), as Lemma 1 does with caps only.
3. *Where the logarithm goes* [proved for the examples]: a cap over a peak of height H costs ≈ H²/δ (forced by Lemma N);
   a log-spike of height H spread over L log-scales has energy ≈ H²/L and area ≈ Hℓ/L; integer log pieces cost
   ≈ ⌈H/L⌉·max(ℓ, ⌈H/L⌉/δ) ≲ area + (energy/δ)/L + max(ℓ, 1/δ) (Example C, Theorem D). The extra max(ℓ, 1/δ) per
   rounded spike is affordable when spikes are essentially disjoint: their supports in a block have total length
   ≤ |J_j|, and Σ_j |J_j|/4^{|j|} < ∞.

**Local form.** Call (Λ, {(x_n, ℓ_n, N_n)}) a *K-covering* of f on I (parameters δ ∈ (0, 1], K ≥ 1) if Λ ≥ 0 is
supported in (3/2)I with ‖(hΛ)′‖_∞ ≤ Kδ, finitely many x_n ∈ I, ℓ_n ≤ |I|/4, N_n ∈ ℕ, the drift
sup_x Σ_n (N_n/ℓ_n) min(1, ℓ_n²/(x − x_n)²) is ≤ Kδ, and Λ + Σ_n N_nΦ((· − x_n)/ℓ_n) ≥ f a.e. on I. Its *cost* is
∫Λ + Σ_n N_nℓ_n. Write E_{2I}(f) = ∬_{2I×2I} (f(x) − f(y))²/(x − y)² dx dy.

(QN-loc), the first version of this note: there is an *absolute* A₁ such that for all I, δ, ε ≤ |I| and every
f = P_ε * v (v ≥ 0) with ess sup_I f ≤ δ|I|, f has an A₁-covering on I of cost ≤ A₁(∫_{2I} f + δ^{−1}E_{2I}(f) + |I|).
**[failed: false, Proposition F].**

**Proposition F (dense fractional log-spikes defeat absolute constants).** [proved] For every A₁ ≥ 1 there are δ, ε, I
and f = P_ε * v as in (QN-loc) such that every A₁-covering of f on I costs more than A₁(∫_{2I}f + δ^{−1}E_{2I}(f) + |I|).

*Construction.* Let c = 1/38400, K₀ = 8π²/c, δ ∈ (0, 1] arbitrary, s = 1/(100A₁δ), θ = δs/(K₀A₁), H′ = 6A₁/c,
L = H′/θ, ε = (s/2)e^{−L}, I = [0, Ts] with T = ⌈10H′/(δs)⌉, y_m = ms, and
v = Σ_{m: y_m ∈ 3I} v_m, v_m(x) = θ min(L, log₊(s/(2|x − y_m|))), f = P_ε * v.
(f1) 0 ≤ f ≤ θL = H′ ≤ δ|I|.
(f2) ∫_{2I} f ≤ ∫v ≤ (3T + 1)θs ≤ 4θ|I|, since ∫ log₊(s/(2|t|)) dt = s.
(f3) E_{2I}(f) ≤ E(f) ≤ E(v) (Jensen: E is convex and translation invariant) ≤ Σ_m E(v_m) (disjoint supports
|x − y_m| < s/2, cross terms ≤ 0 as in §3) and E(v_m) = θ²L²E(ψ_L) ≤ 2π²θ²L = 2π²θH′ by (B1)(i); so
E_{2I}(f) ≤ 8π²θH′|I|/s.
(f4) For y_m ∈ I and |x − y_m| ≤ w := (s/2)e^{−L/2}: v ≥ θ(L/2 − log 2) on [x − w, x + w], and P_ε([−w, w]) ≥ 1 − 2ε/(πw),
so f(x) ≥ θ(L/2 − 1) ≥ 3H′/8.
Right-hand side: by (f2), (f3) and θ/(δs) = 1/(K₀A₁),
A₁(∫_{2I}f + δ^{−1}E_{2I}(f) + |I|) ≤ A₁|I|(4θ + 1) + 8π²H′|I|/K₀ ≤ 5A₁|I| + cH′|I| < 2cH′|I|, because cH′ = 6A₁.

*Lower bound: every A₁-covering costs ≥ 2cH′|I|.* There are T spike positions y_m in I.
(i) Total charge: integrating the drift over I and using ∫_I min(1, ℓ_n²/(x − x_n)²) dx ≥ ℓ_n (x_n ∈ I, ℓ_n ≤ |I|) gives
Σ_n N_n ≤ A₁δ|I| = |I|/(100s) ≤ T/100. So at most 2T/100 indices m have a centre x_n with |x_n − y_m| < s/2.
(ii) Far pieces: Φ(t) ≤ log₊(4/|t|); if |x_n − y_m| ≥ s/2 and x ∈ W_m := [y_m − w, y_m + w], then
|x − x_n| ≥ |y_m − x_n|/2, so N_nΦ((x − x_n)/ℓ_n) ≤ N_n log₊(8ℓ_n/|y_m − x_n|). Let G_m be the sum of these bounds over
such n. Comparing a decreasing sum with an integral,
Σ_m G_m ≤ Σ_n N_n · 2(log₊(16ℓ_n/s) + s^{−1}∫_0^∞ log₊(8ℓ_n/t) dt) ≤ (48/s) Σ_n N_nℓ_n.
(iii) If #{m : G_m ≥ H′/8} ≥ T/50, then Σ_n N_nℓ_n ≥ (s/48)(H′/8)(T/50) ≥ H′|I|/19200 = 2cH′|I|. Otherwise at least
0.96T indices m ("good") have no centre within s/2 and G_m < H′/8; for them, by (f4), Λ ≥ 3H′/8 − H′/8 = H′/4 a.e. on
W_m. Lemma N (two-sided, C₂ = A₁δ) with y = H′/(8A₁δ) gives P_yΛ ≥ H′/8 a.e. on W_m, and Harnack's inequality for
the Poisson kernel (P_y(x′ − t) ≥ P_y(x − t)/3 when |x − x′| ≤ y) gives P_yΛ ≥ H′/24 on [x − y, x + y] for a.e.
x ∈ W_m, hence on [y_m − s/2, y_m + s/2] (y = 12.5H′s ≥ s + w). These intervals are disjoint for distinct m, so
∫Λ = ∫P_yΛ ≥ (H′/24)(0.96Ts) ≥ H′|I|/26 > 2cH′|I|. ∎

*Meaning.* At spacing s ≪ 1/δ the drift bound (the real-variable "zero density ≲ σ") lets only a fraction ≈ δs of
the fractional spikes receive their own integer piece. The rest must be lifted to height ≈ θ log(s/ε) over all of I,
while area and energy are only O(θ|I|) and O(θ²log(s/ε)|I|/s). For fixed δ, ε the construction needs
L = H′/θ ≤ log(s/(2ε)), i.e. A₁³ ≲ log(1/(δε)) up to absolute factors. So **any** local covering lemma of this type
needs a constant K ≳ (log(1/(δε)))^{1/3}. A constant of order log(1/(δε)) is harmless for the global argument, as below.

**Lemma H (Hardy-type comparison).** [proved for Ω; the version for Ω_ε is a routine sketch] Let Ω ≥ 0, L(Ω) < ∞,
k = Ω/x, E(k) < ∞. Then
(a) ∫_{|x|≥2} k(x)² dx/|x| ≤ E(k) + (25π²/2) L(Ω)²;
(b) Σ_{|j|≥2} 4^{−|j|} E_{2J_j}(Ω) ≤ (75/2) E(k) + 30 ∫_{|x|≥2} k² dx/|x| < ∞;
(c) Σ_{|j|≥3} 4^{−|j|} E_{2J_j}(Ω_ε) ≤ C(1 + ε)(E(k) + L(Ω)² + ∫_{|x|≤2} k²) < ∞ (finite energy implies k ∈ L²_loc).
*Proof.* (a) For |j| ≥ 1 let a_j be the mean of k over J_j. Since ∬_{J×J}(k(x) − k(y))² = 2|J|∫_J|k − a_j|² and
(x − y)² ≤ |J|², ∫_{J_j}|k − a_j|² ≤ (|J_j|/2)E_{J_j}(k). On J_j, 1/|x| ≤ 2^{−|j|}, so
∫_{J_j} k²/|x| ≤ 2^{−|j|}·2(∫_{J_j}|k − a_j|² + 2^{|j|}a_j²) ≤ E_{J_j}(k) + 2a_j². Also
|a_j| ≤ 2^{−|j|}∫_{J_j}Ω/|x| ≤ 2∫_{J_j}Ω/x² ≤ (5π/2)∫_{J_j}Ω dP, so Σ_j a_j² ≤ (Σ_j|a_j|)² ≤ (25π²/4)L(Ω)². Sum over j.
(b) For x, y ∈ 2J_j (where 2^{|j|−1} ≤ |x| ≤ 5·2^{|j|−1}), Ω(x) − Ω(y) = x(k(x) − k(y)) + (x − y)k(y), so
4^{−|j|}E_{2J_j}(Ω) ≤ (25/2)E_{2J_j}(k) + 4·2^{−|j|}∫_{2J_j}k² ≤ (25/2)E_{2J_j}(k) + 10∫_{2J_j}k²/|x|; every point and
every pair lies in at most three of the sets 2J_j, resp. 2J_j × 2J_j.
(c) Jensen gives E_{2J_j}(Ω_ε) ≤ ∫P_ε(s)E_{2J_j − s}(Ω) ds. Shifts |s| ≤ 2^{|j|−3} keep 2J_j − s inside an interval
comparable to J_j away from 0, so (b) applies. For |s| > 2^{|j|−3} use P_ε(s) ≤ ε/(πs²), the identity of (b), the bound
∫E_{2J_j−s}(k) ds ≤ |2J_j|E(k), and Σ_j min(4^{−|j|}, (t − c_j)^{−2}) ≲ (1 + log₊|t|)/(1 + t²), c_j = centre of 2J_j. ∎

**Corrected local form (the single estimate to attack).** [conjecture]
(QN-loc′) For every ε > 0 there is K_ε : (0, 1] → [1, ∞) with δK_ε(δ) → 0 as δ → 0 (K_ε(δ) = C log(2/(δε)) is the
expected size; Proposition F forces K_ε(δ) ≳ (log(1/(δε)))^{1/3}) such that for every interval I with |I| ≥ ε, every δ, and every f = P_ε * Ω restricted to 2I with ess sup_I f ≤ δ|I|,
f has a K_ε(δ)-covering on I of cost ≤ K_ε(δ)(∫_{2I} f + δ^{−1}E_{2I}(f) + |I|).
*(QN-loc′) ⇒ (QN) when ess sup_{J_j} Ω_ε = o(2^{|j|}).* [sketch] Given η, choose δ with 3K_ε(δ)δ ≤ η/(4C_Φ) and apply
(QN-loc′) on every block J_j, |j| > N, to f_j = Ω_ε (allowed for |j| large by the growth assumption). By Lemma H(c),
L(Ω_ε) ≲ L(Ω) and Σ_j 4^{−|j|}|J_j| < ∞, the weighted costs Σ_j 4^{−|j|}cost_j converge; choose N with tail ≤ τ. Put
B = max_{[−2^{N+1}, 2^{N+1}]} Ω_ε and Ω₁ = B + Σ_{|j|>N}(Λ_j + Σ_{n∈j} N_nΦ((· − x_n)/ℓ_n)). Near field (at most three
blocks with x ∈ 2J_j): |(hΛ_j)′| ≤ K_εδ and drift ≤ K_εδ each. Far field (x ∉ 2J_j, so |x − t| ≥ |J_j|/4 on the
supports): |(hΛ_j)′(x)| ≤ (16/π)4^{−|j|}∫Λ_j, and the drift from block j is ≤ 16·4^{−|j|}Σ_{n∈j}N_nℓ_n. So
‖(hΛ)′‖ ≤ 3K_εδ + (16/π)τ and D(0) ≤ 3K_εδ + 16τ, both small; Ω₁ ∈ L¹(P); the proof of Theorem D (Theorem 1′) then
gives σ-admissibility of ω_ε for every σ > η/π.
For general finite-energy Ω the growth assumption can fail (log-spikes with h_j = 1, L_j = j² have L(Ω) < ∞,
E(Ω/x) < ∞ and ess sup_{J_j}Ω_ε ≍ 2^{|j|}); such tall spikes are logarithmic and must be removed first by integer
pieces, as in Theorem D. This tall-spike extraction is **not done** in general.

**Evidence for (QN-loc′).** Without log pieces, Lemma 1 gives cost ≲ δ^{−1}Σ_{c∈A_M}(ess sup_c f)²; a peak whose
drop happens within O(1) dyadic scales (Lipschitz tents, V_β^→ teeth) has local energy ≳ (height)², so caps suffice.
Log pieces handle long logarithmic profiles at scales ≥ 1/δ (Theorem D, Example C). Below scale 1/δ a logarithmic
profile from scale ε has height ≤ θ log(1/(δε)): if θ ≳ δs (dense, heavy spikes) the energy term pays for a uniform
lift; otherwise the lift costs ≤ log(1/(δε))|I|, which is absorbed by the K_ε(δ)|I| term. Proposition F shows that this
dichotomy is sharp up to the power of the logarithm. No other obstruction was found.

## 9. What failed or was not done

* [failed] Proving N_δ(P_ε*Ω) < ∞ (the hypothesis of Lemma 2) from finite energy: false in general (Proposition B).
  The direct route "split Ω into a V_β part plus a part of small energy", suggested in `OPEN_STATUS.md`, fails for the
  same reason: the small-energy part can be a sum of log-spikes with Σ h_j² = ∞, and no majorant with (hΩ₁)′ bounded
  above exists for it.
* [failed] The first local form (QN-loc) with an absolute constant is false (Proposition F). The corrected form
  (QN-loc′) is unproved, and so is the tall-spike extraction needed to reach Ω without sublinear growth.
* The p < ∞ part of the energy theorem (L^p_ω) was not addressed.
* Novelty of Theorems A, D, 1′ and of Proposition B: not checked (needs a `literature.md` pass). Theorem 1′ is a
  special case of the sufficiency direction of the admissibility criterion of [MNH, §3.5.4] (their congruence (3.4)
  with an integer-valued unknown), so it is essentially known; the content claimed here is Proposition B (that the
  integer part is indispensable) and Theorem D (an explicit class where it is used).

## 10. Claims ledger

| # | Claim | Status | Where |
|---|---|---|---|
| 1 | Lemma 1: Nazarov–Vasilyev local majorant without regularity, cost ≲ δ^{−1}Σ_{A_M}(ess sup f)² | [proved] (cites [Va, Lemma 3]/[MNH, §2.6.6] for the cell geometry) | §1 |
| 2 | Lemma 2: N_δ(Ω) < ∞ ∀δ ⇒ majorant with ‖(hΩ₁)′‖ ≤ η ⇒ ω fully admissible | [proved] (uses Theorem 1 of [MNH]) | §2 |
| 3 | Theorem A: Ω ∈ L¹(P) ∩ V_β^→ (one-sided β-Hölder, summable constants) ⇒ ω fully admissible; V_β ⊊ V_β^→ | [proved] | §3 |
| 4 | Example E1: discontinuous Ω ∈ V_1^→ ∖ ⋃V_β | [proved] | §3 |
| 5 | Example E2: continuous finite-energy Ω ∈ L¹(P) ∩ V_1^→ ∖ (Lip ∪ ⋃_β V_β) | [proved] | §3 |
| 6 | Lemma N: (hΩ₁)′ ≤ C₁ ⇒ Ω₁ ≤ P_yΩ₁ + C₁y | [proved] (cites classical fact (F)); [numerical] check passed | §4 |
| 7 | Proposition B: finite-energy log-spike Ω with no majorant Ω₁ ≥ Ω_ε − C₀ in L¹(P) having (hΩ₁)′ ≤ C₁; so the two-step method (any majorant + Theorem 1) cannot prove the energy theorem | [proved]; the energy bound (B1)(i) also checked [numerical] | §5 |
| 8 | Theorem 1′: quantized test (hΩ₁ ∈ Lip(<πσ) + πℤ ⇒ σ-admissible) | [proved] | §6 |
| 9 | Theorem D: log-spike superpositions plus V_β^→ parts satisfying (D1)–(D2) ⇒ ω and ω_ε fully admissible | [proved] (uses Theorem 1′, Lemma N, Corollary A′, Kolmogorov's weak-type (1,1) theorem) | §7 |
| 10 | Example C: the weight of Proposition B is fully admissible by a real-variable argument | [proved] given Theorem D | §7 |
| 11 | Missing lemma: a real-variable proof of (QN) | open; (QN) itself is true via the classical theorem (row 12) | §8 |
| 12 | Theorem R: (QN) ⟺ energy theorem, p = ∞ | ⇒ [proved] given Theorem 1′; ⇐ [sketch] citing [MNH, §3.5.4] and [BH] (boundedness of m not re-verified) | §8 |
| 13 | (QN-loc) with an absolute constant | [failed] (false, Proposition F) | §8 |
| 14 | Proposition F: dense fractional log-spikes force local constant K ≳ (log(1/(δε)))^{1/3} | [proved] | §8 |
| 15 | Lemma H: Hardy-type comparison Σ4^{−\|j\|}E_{2J_j}(Ω) ≲ E(k) + L(Ω)², and the same for Ω_ε | (a), (b) [proved]; (c) [sketch] | §8 |
| 16 | (QN-loc′) (constant K_ε(δ) with δK_ε(δ) → 0) | [conjecture] | §8 |
| 17 | (QN-loc′) ⇒ (QN) under sublinear growth ess sup_{J_j}Ω_ε = o(2^{\|j\|}) | [sketch]; general case needs a tall-spike extraction (not done) | §8 |
| 18 | Finite energy ⇒ N_δ(Ω_ε) < ∞ | [failed] (false, Proposition B) | §9 |
