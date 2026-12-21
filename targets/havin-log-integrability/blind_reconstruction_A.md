Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `havin-log-integrability` (N128)

**Status of this file.** First version saved Mon Dec 21 2026, 15:50 PT (proofs of P1–P4 complete; numerics and literature in progress).

**Blindness.** Read: `RULES_BLIND.md`, `blind_statements_A.md`, `targets/ROLES.md`, the problem sheets N128, N127, N133, and
third-party literature (kept in /tmp). Nothing else in the target folder, no other target folder, no planning notes, no git history.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| P1 (B₂-set, f ∈ C^∞, ∫log(1+1/\|f\|) = ∞) | **VALID**, own complete proof, with B₂ (R(Λ) = 1) as stated | §§2–7 (s = 2) |
| P2 (φ(x) ≥ c·log x/log log log x) | **VALID**, same function f as in P1, one f for all φ | §7 (s = 2) |
| P3 (cyclic vectors) | **VALID**, own complete proof | §8 |
| P4 (Λ(2s)-sets, log^{s−1}) | **VALID**, in a stronger form (Λ is a B_s-set; log^{s−1}x/log log log x) | §§2–7, §9 |
| P5 (literature) | in progress | §11 |

## 1. The unified theorem

Notation: 𝕋 = ℝ/2πℤ, μ normalized Lebesgue measure. For a trigonometric polynomial (or an absolutely convergent Fourier series) g put
‖g‖_A = Σ_ν |ĝ(ν)|. A set Λ ⊂ ℤ is a **B_s-set** if λ₁+…+λ_s = λ'₁+…+λ'_s with all terms in Λ implies that the two s-tuples are equal up to
order. A B_s-set is a B_t-set for 1 ≤ t ≤ s (add s−t copies of one element of Λ to both sides). For s = 2 this is the definition in the brief.

**Theorem A.** Let s ≥ 2 be an integer. There are a B_s-set Λ ⊂ ℤ and f ∈ C^∞(𝕋), f ≠ 0, spec f ⊂ Λ, such that ∫_𝕋 φ(1/|f|) dμ = ∞ for
every nondecreasing φ: (0,∞) → [0,∞) with φ(x) ≥ c·(log x)^{s−1}/log log log x for all large x and some c > 0.

P1 and P2 are the case s = 2 (for P1 take φ(x) = log(1+x)). P4 follows because a B_s-set is a Λ(2s)-set (§9).

**Idea.** f = Σ f_k, where f_k has its spectrum in a B_s-block Λ_k ⊂ [−N_k, N_k] with about N_k^{1/s} elements that are evenly spread *on both sides
of 0*. The k-th block is used to raise the order of the zero of f₁+…+f_{k−1} at x = 0 to m_k ≈ N_k^{1/s}. A zero of order m_k of a sum with
frequencies in [−N_k,N_k] makes the sum ≤ e^{−m_k} on an arc of length ≈ m_k/N_k ≈ m_k^{−(s−1)}. So each k contributes ≈ m_k^{−(s−1)}·m_k^{s−1} = 1 to
∫log^{s−1}(1/|f|). Two points need proof: the correction f_k can be chosen extremely small (an inequality for polynomials on Λ_k, plus duality), and the
union of the blocks stays a B_s-set although every block surrounds the earlier ones (a residue condition).

## 2. The blocks and the arithmetic lemma

Fix s ≥ 2. For a prime p > s put Q = 8sp, L = sQ^{s−1}, h = Q^{s−1}/4 (an integer), N = N(p) = Lp/2 = c_s p^s with c_s = (s/2)(8s)^{s−1} ≥ 1. Let
[n]_p ∈ {0,…,p−1} be the residue of n mod p. For integers a with |a| ≤ (p−1)/2 put

  λ_a = La + h + ρ_a,  ρ_a = Σ_{j=2}^{s} [a^j]_p Q^{s−j},  and Λ(p) = {λ_a : |a| ≤ (p−1)/2}.

*Position.* 0 ≤ ρ_a ≤ (p−1)(Q^{s−1}−1)/(Q−1) ≤ pQ^{s−2} = Q^{s−1}/(8s), since (p−1)Q ≤ p(Q−1). So 0 ≤ h+ρ_a ≤ (5/16)Q^{s−1} ≤ (5/32)L. Hence

(2.1) λ_a ∈ [La, La+L) and |λ_a| ≤ N for |a| ≤ (p−1)/2.

So Λ(p) has exactly p elements, one in each of the p consecutive intervals [La, La+L), |a| ≤ (p−1)/2.

**Lemma 1.** Let A ⊂ [−D,D] ∩ ℤ be empty or a B_s-set and let p > max(s, 2D) be a prime. Then A ∩ Λ(p) = ∅ and A ∪ Λ(p) is a B_s-set.

*Proof.* If a ≥ 0 then λ_a ≥ h ≥ Q/4 = 2sp > D; if a ≤ −1 then λ_a ≤ −L+(5/16)Q^{s−1} < −Q^{s−1} < −D. So A ∩ Λ(p) = ∅.

Let x₁+…+x_s = y₁+…+y_s with terms in A ∪ Λ(p). Let i of the x's and i' of the y's lie in Λ(p); reorder so that these are x_l = λ_{a_l} (l ≤ i) and
y_l = λ_{b_l} (l ≤ i'). Then

(2.2) L(Σa_l − Σb_l) + (i−i')h + (Σρ_{a_l} − Σρ_{b_l}) = E,  |E| ≤ 2sD < sp = Q/8 ≤ Q^{s−1}/8,

where E is the difference of the sums of the terms in A. Also |Σρ_{a_l} − Σρ_{b_l}| ≤ s·Q^{s−1}/(8s) = Q^{s−1}/8.

*Case i ≠ i'.* Here Q^{s−1}/4 ≤ |i−i'|h ≤ sQ^{s−1}/4 = L/4. So the number (i−i')h + (Σρ_{a_l}−Σρ_{b_l}) − E is nonzero and has absolute value
< L/4 + Q^{s−1}/4 ≤ L/4 + L/8 < L. By (2.2) it is a multiple of L. Contradiction.

*Case i = i'.* By (2.2) |L(Σa_l−Σb_l)| < Q^{s−1}/4 < L, so Σa_l = Σb_l and

(2.3) Σ_{j=2}^{s} Δ_j Q^{s−j} = E,  Δ_j = Σ_{l≤i}([a_l^j]_p − [b_l^j]_p),  |Δ_j| ≤ i(p−1) < sp = Q/8.

If i = 0, all terms are in A and we are done. If i = s, then E = 0; reducing (2.3) mod Q gives Δ_s ≡ 0 (mod Q), so Δ_s = 0; dividing by Q and repeating, all
Δ_j = 0. Hence Σa_l^j ≡ Σb_l^j (mod p) for 1 ≤ j ≤ s. If 1 ≤ i ≤ s−1 and s ≥ 3, then E−Δ_s is divisible by Q and |E−Δ_s| < Q/4, so E = Δ_s and
Σ_{j=2}^{s−1}Δ_jQ^{s−1−j} = 0, so Δ_2 = … = Δ_{s−1} = 0 as before. Hence Σa_l^j ≡ Σb_l^j (mod p) for 1 ≤ j ≤ s−1; for s = 2, i = 1 this is the equality
Σa_l = Σb_l. In all cases the first i power sums of (a_l)_{l≤i} and (b_l)_{l≤i} agree in 𝔽_p. Since i ≤ s < p, Newton's identities (they require
division by 1,…,i only) show that Π(X−a_l) = Π(X−b_l) in 𝔽_p[X]. So the a_l and the b_l agree mod p up to order, and since |a_l|,|b_l| ≤ (p−1)/2 they
agree as integers up to order. Thus the terms from Λ(p) on both sides agree up to order. The remaining s−i terms on each side lie in A and have equal sums;
A is a B_{s−i}-set, so they agree up to order. ∎

*Remark (why the shift h).* A dense block that surrounds 0 has in general many solutions of λ+λ'−λ'' = α for a given old element α (about N^{1/2} of them for
s = 2 and a random-like block). The shift h puts all elements of Λ(p) in one short residue window mod L, and then all sums with i ≠ i' stay away
from multiples of L. No density is lost up to a constant factor.

## 3. A polynomial inequality on the blocks

**Lemma 2.** There is an absolute constant c₀ ∈ (0,1/4) such that the following holds. Let p ≥ 17 be odd, L > 0, N = Lp/2, and for |a| ≤ (p−1)/2 let
λ_a ∈ [La,La+L) ∩ [−N,N]. If P is a complex polynomial of degree ≤ c₀p and |P(λ_a)| ≤ 1 for all a, then |P(x)| ≤ 2 for |x| ≤ N/2.

*Proof.* Scale to N = 1, so L = 2/p, and put I_a = [2a/p, 2(a+1)/p), ξ_a = λ_a/N ∈ I_a ∩ [−1,1]. Let n ≥ 1 be an integer with n ≤ c₀p and deg P ≤ n (if
deg P = 0 there is nothing to prove).

(i) *Crude bound: |P| ≤ B^n on [−1,1] with B = 12e.* Put q = ⌊(p−1)/n⌋ ≥ 2 and x_i = ξ_{a_i}, a_i = −(p−1)/2 + qi, 0 ≤ i ≤ n (note a_n ≤ (p−1)/2). For i > l,
x_i−x_l > (2/p)(q(i−l)−1) ≥ q(i−l)/p ≥ (p−1)(i−l)/(2np) ≥ (i−l)/(3n), where we used q(i−l) ≥ 2 and q ≥ (p−1)/(2n). By Lagrange interpolation at
x₀,…,x_n, for |x| ≤ 1,
|P(x)| ≤ Σ_i Π_{l≠i} |x−x_l|/|x_i−x_l| ≤ Σ_i 2^n(3n)^n/(i!(n−i)!) = (6n)^n 2^n/n! ≤ (12e)^n.

(ii) *Localization.* Let A be the integer part of 64 log B plus 1, |x₀| ≤ 1/2, T(x) = (1−(x−x₀)²/4)^{An} and G = PT. Then deg G ≤ (2A+1)n, T(x₀) = 1, 0 ≤ T ≤ 1 on
[−1,1], and T ≤ (1−1/64)^{An} ≤ e^{−An/64} ≤ B^{−n} for 3/4 ≤ |x| ≤ 1. Let M = max_{[−1,1]}|G| = |G(x₁)|. If |x₁| ≥ 3/4, then M ≤ B^nB^{−n} = 1. If |x₁| < 3/4, then
x₁ ∈ I_a for a = ⌊px₁/2⌋, and |a| ≤ 3p/8+1 ≤ (p−1)/2 because p ≥ 17 (p ≥ 12 is enough). So |ξ_a−x₁| ≤ 2/p ≤ 1/8, and the segment between x₁ and ξ_a lies in [−7/8,7/8], where Bernstein's inequality
|G'(x)| ≤ (1−x²)^{−1/2} deg(G)·M gives |G'| ≤ 2.1(2A+1)nM. So M ≤ |P(ξ_a)| + (2/p)·2.1(2A+1)nM ≤ 1+M/2 if c₀ ≤ 1/(8.4(2A+1)). In both cases M ≤ 2,
hence |P(x₀)| = |G(x₀)| ≤ 2. ∎

**Lemma 3.** Let P be a complex polynomial of degree ≤ n with |P| ≤ 2 on [−N/2,N/2]. Then |P^{(j)}(x)| ≤ 2(12n/N)^j for |x| ≤ N/4 and 1 ≤ j ≤ n.

*Proof.* Scale to N = 1. The Bernstein–Walsh inequality for [−1/2,1/2] says |P(z)| ≤ 2e^{nξ}, where 2z = cosh(ξ+iη), ξ ≥ 0. Let |x| ≤ 1/4, |z−x| ≤ r ≤ 1/8 and
2z = u+iv, so |u| ≤ 3/4, |v| ≤ 2r. Since u = cosh ξ cos η, v = sinh ξ sin η, we get v² = sinh²ξ(1−u²/cosh²ξ) ≥ (7/16)sinh²ξ, so ξ ≤ sinh ξ ≤ 4|v|/√7 ≤ 3.1r. By
Cauchy's estimate with r = j/(8n), |P^{(j)}(x)| ≤ j! r^{−j}·2e^{3.1rn} ≤ 2(8n)^j e^{0.39j} ≤ 2(12n)^j, where j! ≤ j^j. ∎

## 4. The correction lemma

**Lemma 4.** Let p ≥ 17 be a prime, p > s, N = N(p), and let 1 ≤ m ≤ n ≤ c₀p be integers. Let g(x) = Σ_{|ν|≤D}ĝ(ν)e^{iνx} with D ≤ N/4 have a zero of order ≥ m at
x = 0. Then there are complex numbers b_λ, λ ∈ Λ(p), such that g + Σ_λ b_λe^{iλx} has a zero of order ≥ n+1 at x = 0 and

(4.1) Σ_λ|b_λ| ≤ 2 (12e·D n/(mN))^m ‖g‖_A.

*Proof.* Let V be the space of complex polynomials of degree ≤ n. A trigonometric polynomial Σ_ν c_νe^{iνx} has a zero of order ≥ n+1 at 0 if and only if
Σ_ν c_νP(ν) = 0 for all P ∈ V (take P(ν) = ν^j and differentiate). So we need Σ_λ b_λP(λ) = ℓ(P) := −Σ_νĝ(ν)P(ν) for P ∈ V. Let P ∈ V with |P| ≤ 1
on Λ(p). By (2.1), Lemma 2 and Lemma 3, |P^{(m)}| ≤ 2(12n/N)^m on [−N/4,N/4]. Since Σĝ(ν)ν^j = 0 for j < m, we may subtract from P its Taylor polynomial of
degree < m at 0, and Taylor's formula gives

|ℓ(P)| ≤ Σ_ν|ĝ(ν)|·(D^m/m!)·2(12n/N)^m ≤ 2(12eDn/(mN))^m‖g‖_A =: B'.

So |ℓ(P)| ≤ B' max_{Λ(p)}|P| for all P ∈ V. In particular ℓ(P) depends only on P|_{Λ(p)}, and ℓ is a functional of norm ≤ B' on the subspace V|_{Λ(p)} of
ℓ^∞(Λ(p)). By the Hahn–Banach theorem it extends to ℓ^∞(Λ(p)) with the same norm, that is, ℓ(P) = Σ_λb_λP(λ) with Σ|b_λ| ≤ B'. ∎

## 5. The construction

Put K = 4c_s+40. Let p₁ be a prime, large in terms of s (conditions below), and by Bertrand's postulate choose primes p_k ∈ (Kp_{k−1}^s, 2Kp_{k−1}^s], k ≥ 2. Put
Λ_k = Λ(p_k), N_k = N(p_k) = c_sp_k^s, n_k = ⌊c₀p_k⌋, m_k = n_k+1. With p₁ ≥ 17+s+2/c₀ we have n_k ≥ 1 and c₀p_k ≤ m_k ≤ 2c₀p_k. Let Λ = ⋃Λ_k.

*Λ is a B_s-set.* Λ₁∪…∪Λ_{k−1} ⊂ [−N_{k−1},N_{k−1}] and p_k > Kp_{k−1}^s > 2c_sp_{k−1}^s = 2N_{k−1}. By Lemma 1 and induction every Λ₁∪…∪Λ_k is a B_s-set, and the
blocks are disjoint. An increasing union of B_s-sets is a B_s-set.

*The functions f_k.* |Λ₁| = p₁ > n₁+1, so there is f₁ ≠ 0 with spec f₁ ⊂ Λ₁ and a zero of order ≥ m₁ at 0 (m₁ linear equations, p₁ unknowns); normalize ‖f₁‖_A = 1. Put
g₁ = f₁. Given g_{k−1} with spectrum in Λ₁∪…∪Λ_{k−1} and a zero of order ≥ m_{k−1} at 0, apply Lemma 4 with p = p_k, n = n_k, m = m_{k−1}, D = N_{k−1}. This is
allowed: N_{k−1} ≤ p_k/2 ≤ N_k/4, and m_{k−1} ≤ 2c₀p_{k−1} ≤ c₀p_k/2 ≤ n_k. We get f_k with spectrum in Λ_k such that g_k = g_{k−1}+f_k has a zero of order ≥ m_k at 0. Moreover

12e·N_{k−1}n_k/(m_{k−1}N_k) ≤ 12e·(c_sp_{k−1}^s)(c₀p_k)/((c₀p_{k−1})(c_sp_k^s)) = 12e(p_{k−1}/p_k)^{s−1} ≤ 12e·p_{k−1}/p_k ≤ 12e/(Kp_{k−1}^{s−1}) ≤ 1/p_{k−1},

so by (4.1)

(5.1) ‖f_k‖_A ≤ 2p_{k−1}^{−c₀p_{k−1}}‖g_{k−1}‖_A  (k ≥ 2).

If p₁ is large, then δ_k := 2p_k^{−c₀p_k} satisfies δ_{k+1} ≤ δ_k/2 and Σδ_k ≤ 1/2, so ‖g_k‖_A ≤ e^{1/2} ≤ 2 for all k and

(5.2) ‖f_k‖_A ≤ 4p_{k−1}^{−c₀p_{k−1}} (k ≥ 2),  Σ_{j>k}‖f_j‖_A ≤ 8p_k^{−c₀p_k} (k ≥ 1).

## 6. The function f

Let f = Σ_kf_k; the series converges in A(𝕋) by (5.2).

* *f ∈ C^∞.* For r ≥ 0, Σ_νˆ|ν|^r|f̂(ν)| ≤ Σ_kN_k^r‖f_k‖_A ≤ N₁^r + Σ_{k≥2}4(c_s(2K)^sp_{k−1}^{s²})^r p_{k−1}^{−c₀p_{k−1}} < ∞.
  (In fact |f̂(ν)| ≤ C exp(−c|ν|^{1/s²}), so f belongs to a Gevrey class.)
* *f ≠ 0 and spec f ⊂ Λ.* The blocks are disjoint, so f̂ = f̂₁ on Λ₁, and f₁ ≠ 0.
* *f is small on arcs.* Let J_k = {|x| ≤ d_k}, d_k = m_k/(e²N_k). Since g_k has a zero of order ≥ m_k at 0, and |e^{iνx}−Σ_{j<m}(iνx)^j/j!| ≤ |νx|^m/m!,

  |g_k(x)| ≤ ‖g_k‖_A (N_k|x|)^{m_k}/m_k! ≤ 2(eN_k|x|/m_k)^{m_k} ≤ 2e^{−m_k} on J_k.

  By (5.2) |f−g_k| ≤ 8e^{−c₀p_k log p_k} ≤ e^{−m_k} everywhere if p₁ is large (m_k ≤ c₀p_k+1). So |f| ≤ 3e^{−m_k} ≤ e^{−c₀p_k/2} on J_k for all k ≥ 1.
* *The arcs shrink fast.* c₁p_k^{−(s−1)} ≤ d_k ≤ 2c₁p_k^{−(s−1)}, c₁ = c₀/(e²c_s); so d_{k+1}/d_k ≤ 2(p_k/p_{k+1})^{s−1} ≤ 2/K < 1/2 and μ(J_k∖J_{k+1}) ≥ μ(J_k)/2 = d_k/(2π).

## 7. Divergence (end of the proof of Theorem A; P1 and P2)

Let φ be as in Theorem A. The sets J_k∖J_{k+1} are disjoint and φ is nondecreasing, so for a suitable k₀ and c' > 0

∫φ(1/|f|)dμ ≥ Σ_{k≥k₀} μ(J_k∖J_{k+1}) φ(e^{c₀p_k/2}) ≥ Σ_{k≥k₀} (c₁/2π)p_k^{−(s−1)}·c(c₀p_k/2)^{s−1}/log log(c₀p_k/2) ≥ c'Σ_{k≥k₀} 1/log log p_k.

Since p_k ≤ 2Kp_{k−1}^s, we have log p_k ≤ s·log p_{k−1}+log 2K, so log p_k ≤ Cs^k and log log p_k ≤ k log s+C. So the last sum is ≥ Σ 1/(k log s+C) = ∞. ∎

For s = 2: P2 holds, with one f for all φ; and φ(x) = log(1+x) gives P1.

## 8. P3 (cyclic vectors)

Let Λ (a B₂-set) and f be from Theorem A with s = 2, and a_n = f̂(n). Then a_n = O(|n|^{−K}) for all K and {n: a_n ≠ 0} ⊂ Λ. The Fourier transform turns the
bilateral shift on ℓ²(ℤ) into multiplication by z = e^{ix} on L²(𝕋), and a into f. We need: span{z^nf: n ≥ 0} is dense in L², and the same for n ≤ 0.

**(a) f ≠ 0 a.e. (Zygmund's uniqueness theorem; proof for completeness).** Let R(Λ) = R < ∞, h ∈ L², spec h ⊂ Λ, h = 0 a.e. on E, η = μ(E) > 0. We show h = 0. Since Σ|1̂_E(r)|² < ∞ there is
r₀ with 2Σ_{|r|>r₀}|1̂_E(r)|² ≤ η²/(32R). Each r ≠ 0 has at most R representations, so there is a finite F ⊂ Λ such that no difference of two distinct elements of
Λ∖F lies in [−r₀,r₀]. Let M = |F|. For small t the set G = ⋂_{j=0}^M(E−jt) satisfies μ(E∖G) ≤ min(η/2, η²/(64R)) (continuity of translations in L¹); fix such a t > 0 with
t/2π irrational. Then Σ_{|r|>r₀}|1̂_G(r)|² ≤ 2Σ_{|r|>r₀}|1̂_E(r)|²+2μ(E∖G) ≤ η²/(16R). For u ∈ L² with spec u ⊂ Λ∖F the Cauchy–Schwarz inequality gives

∫_G|u|²dμ ≥ μ(G)‖u‖₂² − (Σ|û(λ)|²|û(λ')|²)^{1/2}(RΣ_{|r|>r₀}|1̂_G(r)|²)^{1/2} ≥ (η/2−η/4)‖u‖₂²

(first for trigonometric polynomials, then by density, since both sides are continuous in u ∈ L²). Let Π_{λ∈F}(z−e^{iλt}) = Σ_{j≤M}c_jz^j and u(x) = Σ_jc_jh(x+jt). Then
û(λ) = ĥ(λ)Π_{λ₀∈F}(e^{iλt}−e^{iλ₀t}), so spec u ⊂ Λ∖F, and u = 0 a.e. on G. Hence u = 0, and as t/2π is irrational, ĥ = 0 on Λ∖F. So h is a trigonometric polynomial that vanishes on a
set of positive measure, and h = 0. ∎

**(b) Half of Szegő's theorem.** Let w ∈ L¹(𝕋), w ≥ 0, ∫log w dμ = −∞. Then inf ∫|1−q|²w dμ = 0 over analytic polynomials q with q(0) = 0. *Proof.* For δ > 0 let v = w+δ; log v ∈ L¹. Let F be
the outer function with F(0) = 1 and |F|² = e^{∫log v}/v on 𝕋; it is bounded by (e^{∫log v}/δ)^{1/2}. Then ∫|F|²w ≤ ∫|F|²v = e^{∫log v dμ}, and this tends to e^{∫log w} = 0 as δ → 0 (monotone
convergence). The Fejér means of F have the form 1−q, are bounded by ‖F‖_∞ and converge to F a.e., so ∫|1−q|²w → ∫|F|²w. ∎

**(c) Conclusion.** Apply (b) with w = |f|²: ∫log|f|² = −∞ because ∫log(1+1/|f|) = ∞ and ∫log⁺|f| < ∞. So f lies in the closed span of {z^nf: n ≥ 1}. Let 𝓜 be the closed span of {z^nf: n ≥ 0};
then 𝓜 = z𝓜, so z^{−1}𝓜 = 𝓜 and 𝓜 contains z^nf for all n ∈ ℤ. If g ⊥ 𝓜 then all Fourier coefficients of f·ḡ ∈ L¹ vanish, so fḡ = 0 a.e. and g = 0 by (a). So 𝓜 = L². For the inverse shift apply
the same argument to the complex conjugate f̄ (|f̄| = |f|) and conjugate. ∎

## 9. P4 (Λ(2s)-sets)

**A B_s-set is a Λ(2s)-set with constant (s!)^{1/2s}.** For a trigonometric polynomial u = Σc_λe^{iλx}, spec u ⊂ Λ, the coefficient of e^{inx} in u^s is a sum over the s-tuples with sum n. These are the
orderings of one multiset; let κ_n ≤ s! be their number. So |(u^s)^(n)|² = κ_n²Π|c_{λ_i}|² ≤ s!Σ_{λ₁+…+λ_s=n}Π|c_{λ_i}|², and ‖u‖_{2s}^{2s} = ‖u^s‖₂² ≤ s!‖u‖₂^{2s}. For u ∈ L² use Fejér means
and Fatou's lemma. So Theorem A with φ(x) = log^{s−1}(1+x) proves P4, with a B_s-set Λ. ∎
