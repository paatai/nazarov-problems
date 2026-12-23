Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `havin-log-integrability` (N128)

**Blindness.** Read: `RULES_BLIND.md`, `blind_statements_A.md`, `targets/ROLES.md`, the problem sheets N128, N127, N133, and third-party literature (kept in
/tmp). Nothing else in the target folder, no other target folder, no planning notes, no git history. Two disclosures: a listing of /tmp showed folder names of
other work, none was opened; one web search returned the public page of this project, of which I saw only the search excerpt (the N128 row said "No progress
yet"), and I did not open the page. The proofs of P1–P4 are my own and were complete before the literature search started. For the addition E1 I read
`blind_statements_A2.md`; my proof was saved before I opened Section 7 of `audit_hostile_A.md`, and I read only that section of that file (details in E.5).

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| P1: B₂-set, f ∈ C^∞, f ≠ 0, ∫log(1+1/\|f\|) = ∞ | **VALID** as stated, with B₂ (R(Λ) = 1), own complete proof | §§1–7, s = 2 |
| P2: φ(x) ≥ c·log x/log log log x | **VALID**; one f works for all φ and all c | §7, s = 2 |
| P3: cyclic vectors of the bilateral shift and of its inverse | **VALID**, own complete proof | §8 |
| P4: Λ(2s)-sets, log^{s−1} | **VALID**, stronger: Λ is a B_s-set, and log^{s−1}x/log log log x is enough | §§1–7, §9 |
| P5: P1–P4 are not in print | **VALID as far as I can tell**; two caveats in §12 | §12 |
| **Addition E1** (P4's statement for every real p > 2) | **VALID**, own complete proof (uses Bourgain's Λ(p)-theorem) | "Addition E1", E.0–E.4 |
| Audit of the proof of E1 in Section 7 of `audit_hostile_A.md` | **VALID**; four small additions to the text recommended | E.5 |

No correction of P1–P4 is needed. Possible strengthenings are in §10. So the answer to Havin's question for φ(x) = log(1+x) is negative.

## 1. The unified theorem

𝕋 = ℝ/2πℤ, μ = normalized Lebesgue measure. For an absolutely convergent Fourier series g put ‖g‖_A = Σ_ν|ĝ(ν)|. A set Λ ⊂ ℤ is a **B_s-set** if
λ₁+…+λ_s = λ'₁+…+λ'_s with all terms in Λ implies that the two s-tuples agree up to order. A B_s-set is a B_t-set for 1 ≤ t ≤ s (add s−t copies of one
element of Λ to both sides). For s = 2 this is the definition in the brief.

**Theorem A.** Let s ≥ 2 be an integer. There are a B_s-set Λ ⊂ ℤ and f ∈ C^∞(𝕋), f ≠ 0, spec f ⊂ Λ, such that ∫_𝕋 φ(1/|f|)dμ = ∞ for every nondecreasing
φ: (0,∞) → [0,∞) with φ(x) ≥ c(log x)^{s−1}/log log log x for all large x and some c > 0.

P1 and P2 are the case s = 2 (φ(x) = log(1+x) for P1). P4 follows because a B_s-set is a Λ(2s)-set (§9).

**Idea.** f = Σf_k, where spec f_k lies in a B_s-block Λ_k ⊂ [−N_k,N_k] with about N_k^{1/s} elements, evenly spread *on both sides of 0*. The k-th block is used
only to raise the order of the zero of f₁+…+f_{k−1} at x = 0 to m_k ≈ N_k^{1/s}. A zero of order m_k and frequencies in [−N_k,N_k] make the sum ≤ e^{−m_k} on an
arc of length ≈ m_k/N_k ≈ m_k^{−(s−1)}. So each k contributes ≈ m_k^{−(s−1)}·m_k^{s−1} = 1 to ∫log^{s−1}(1/|f|). Two things must be proved: (a) f_k can be
chosen extremely small (an inequality for polynomials on Λ_k, plus duality); (b) the union of the blocks is still a B_s-set although every block surrounds all
earlier ones (a residue condition).

## 2. The blocks and the arithmetic lemma

Fix s ≥ 2. For a prime p > s put Q = 8sp, L = sQ^{s−1}, h = Q^{s−1}/4 (an integer), N = N(p) = Lp/2 = c_sp^s with c_s = (s/2)(8s)^{s−1} ≥ 16. Let [n]_p ∈
{0,…,p−1} be the residue of n mod p. For integers a with |a| ≤ (p−1)/2 put

  λ_a = La + h + ρ_a,  ρ_a = Σ_{j=2}^{s}[a^j]_p Q^{s−j},  Λ(p) = {λ_a : |a| ≤ (p−1)/2}.

*Position.* 0 ≤ ρ_a ≤ (p−1)(Q^{s−1}−1)/(Q−1) ≤ pQ^{s−2} = Q^{s−1}/(8s), because (p−1)Q ≤ p(Q−1). So 0 ≤ h+ρ_a ≤ (5/16)Q^{s−1} ≤ (5/32)L, and hence

(2.1) λ_a ∈ [La, La+L) and |λ_a| ≤ N for |a| ≤ (p−1)/2.

So Λ(p) has p elements, exactly one in each of the p consecutive intervals [La, La+L), |a| ≤ (p−1)/2.

**Lemma 1.** Let A ⊂ [−D,D]∩ℤ be empty or a B_s-set, and let p > max(s,2D) be a prime. Then A∩Λ(p) = ∅ and A∪Λ(p) is a B_s-set.

*Proof.* If a ≥ 0, then λ_a ≥ h ≥ Q/4 = 2sp > D; if a ≤ −1, then λ_a ≤ −L+(5/16)Q^{s−1} < −Q^{s−1} < −D. So A∩Λ(p) = ∅.

Let x₁+…+x_s = y₁+…+y_s with all terms in A∪Λ(p). Let i of the x's and i' of the y's lie in Λ(p); after reordering these are x_l = λ_{a_l} (l ≤ i) and
y_l = λ_{b_l} (l ≤ i'). Then

(2.2) L(Σa_l−Σb_l) + (i−i')h + (Σρ_{a_l}−Σρ_{b_l}) = E,  |E| ≤ 2sD < sp = Q/8 ≤ Q^{s−1}/8,

where E is the difference of the sums of the terms in A. Also |Σρ_{a_l}−Σρ_{b_l}| ≤ s·Q^{s−1}/(8s) = Q^{s−1}/8.

*Case i ≠ i'.* Here Q^{s−1}/4 ≤ |i−i'|h ≤ sQ^{s−1}/4 = L/4. So the number (i−i')h+(Σρ_{a_l}−Σρ_{b_l})−E is not zero, and its absolute value is less than
L/4+Q^{s−1}/4 ≤ L/4+L/8 < L. By (2.2) it is a multiple of L: contradiction.

*Case i = i'.* By (2.2) |L(Σa_l−Σb_l)| < Q^{s−1}/4 < L, so Σa_l = Σb_l and

(2.3) Σ_{j=2}^{s}Δ_jQ^{s−j} = E,  Δ_j = Σ_{l≤i}([a_l^j]_p−[b_l^j]_p),  |Δ_j| ≤ i(p−1) < sp = Q/8.

If i = 0, all terms are in A and we are done. If i = s, then E = 0; (2.3) mod Q gives Q | Δ_s, so Δ_s = 0; divide by Q and repeat: all Δ_j = 0. So
Σa_l^j ≡ Σb_l^j (mod p) for 1 ≤ j ≤ s. If 1 ≤ i ≤ s−1 and s ≥ 3, then E−Δ_s is divisible by Q and |E−Δ_s| < Q/4, so E = Δ_s and Σ_{j=2}^{s−1}Δ_jQ^{s−1−j} = 0,
hence Δ_2 = … = Δ_{s−1} = 0 as before, and Σa_l^j ≡ Σb_l^j (mod p) for 1 ≤ j ≤ s−1. If s = 2 and i = 1, we only use Σa_l = Σb_l. In all cases the first i power
sums of (a_l)_{l≤i} and (b_l)_{l≤i} agree in 𝔽_p. Since i ≤ s < p, Newton's identities (they need division by 1,…,i only) give Π_l(X−a_l) = Π_l(X−b_l) in 𝔽_p[X].
So the a_l and the b_l agree mod p up to order, and as |a_l|,|b_l| ≤ (p−1)/2 they agree as integers up to order. Thus the terms from Λ(p) on the two sides agree up to
order. The remaining s−i terms on each side lie in A and have equal sums; A is a B_{s−i}-set, so they agree up to order. ∎

*Why the shift h.* A dense block that surrounds 0 has in general many solutions of λ+λ'−λ'' = α for a given old element α. The shift h puts all of Λ(p) into one
short residue window mod L; then all relations with i ≠ i' are impossible, and no density is lost up to a constant factor.

## 3. A polynomial inequality on the blocks

**Lemma 2.** There is an absolute constant c₀ ∈ (0,1/4) such that the following holds. Let p ≥ 17 be odd, L > 0, N = Lp/2, and let λ_a ∈ [La,La+L)∩[−N,N] for
|a| ≤ (p−1)/2. If P is a complex polynomial of degree ≤ c₀p with |P(λ_a)| ≤ 1 for all a, then |P(x)| ≤ 2 for |x| ≤ N/2.

*Proof.* Scale to N = 1; then L = 2/p. Put I_a = [2a/p,2(a+1)/p), ξ_a = λ_a/N ∈ I_a∩[−1,1]. If c₀p < 1, P is constant. Otherwise let n = ⌊c₀p⌋ ≥ 1, deg P ≤ n.

(i) *Crude bound: |P| ≤ β^n on [−1,1], β = 12e.* Put q = ⌊(p−1)/n⌋ ≥ 2, a_i = −(p−1)/2+qi and x_i = ξ_{a_i} for 0 ≤ i ≤ n (a_n ≤ (p−1)/2). For i > l,
x_i−x_l > (2/p)(q(i−l)−1) ≥ q(i−l)/p ≥ (p−1)(i−l)/(2np) ≥ (i−l)/(3n), where we used q(i−l) ≥ 2, q ≥ (p−1)/(2n), p ≥ 3. Lagrange interpolation at x₀,…,x_n gives for |x| ≤ 1

|P(x)| ≤ Σ_iΠ_{l≠i}|x−x_l|/|x_i−x_l| ≤ Σ_i 2^n(3n)^n/(i!(n−i)!) = (12n)^n/n! ≤ (12e)^n.

(ii) *Localization.* Let κ = ⌊64 log β⌋+1, |x₀| ≤ 1/2, T(x) = (1−(x−x₀)²/4)^{κn}, G = PT. Then deg G ≤ (2κ+1)n, T(x₀) = 1, 0 ≤ T ≤ 1 on [−1,1], and for 3/4 ≤ |x| ≤ 1 we have
T(x) ≤ (1−1/64)^{κn} ≤ e^{−κn/64} ≤ β^{−n}. Let M = max_{[−1,1]}|G| = |G(x₁)|. If |x₁| ≥ 3/4, then M ≤ β^nβ^{−n} = 1. If |x₁| < 3/4, then x₁ ∈ I_a with a = ⌊px₁/2⌋, and
|a| ≤ 3p/8+1 ≤ (p−1)/2 since p ≥ 12. So |ξ_a−x₁| ≤ 2/p ≤ 1/8, and the segment from x₁ to ξ_a lies in [−7/8,7/8]. There Bernstein's inequality |G'(x)| ≤ deg(G)·M/√(1−x²) gives
|G'| ≤ 2.1(2κ+1)nM. Hence M ≤ |P(ξ_a)|+(2/p)·2.1(2κ+1)nM ≤ 1+M/2, if c₀ = 1/(8.4(2κ+1)). In both cases M ≤ 2, so |P(x₀)| = |G(x₀)| ≤ 2. ∎

**Lemma 3.** Let P be a complex polynomial of degree ≤ n with |P| ≤ 2 on [−N/2,N/2]. Then |P^{(j)}(x)| ≤ 2(12n/N)^j for |x| ≤ N/4, 1 ≤ j ≤ n.

*Proof.* Scale to N = 1. By the Bernstein–Walsh inequality for [−1/2,1/2], |P(z)| ≤ 2e^{nξ}, where 2z = cosh(ξ+iη), ξ ≥ 0. Let |x| ≤ 1/4, |z−x| ≤ r ≤ 1/8, 2z = u+iv. Then |u| ≤ 3/4,
|v| ≤ 2r. From u = cosh ξ cos η, v = sinh ξ sin η we get v² = sinh²ξ(1−u²/cosh²ξ) ≥ (7/16)sinh²ξ, so ξ ≤ sinh ξ ≤ 4|v|/√7 ≤ 3.1r. Cauchy's estimate with r = j/(8n) gives
|P^{(j)}(x)| ≤ j!r^{−j}·2e^{3.1rn} ≤ 2(8n)^je^{0.39j} ≤ 2(12n)^j, since j! ≤ j^j. ∎

## 4. The correction lemma

**Lemma 4.** Let p ≥ 17 be a prime, p > s, N = N(p), and let 1 ≤ m ≤ n ≤ c₀p be integers. Let g(x) = Σ_{|ν|≤D}ĝ(ν)e^{iνx}, D ≤ N/4, have a zero of order ≥ m at x = 0. Then
there are complex numbers b_λ, λ ∈ Λ(p), such that g+Σ_λb_λe^{iλx} has a zero of order ≥ n+1 at x = 0 and

(4.1) Σ_λ|b_λ| ≤ 2(12e·Dn/(mN))^m‖g‖_A.

*Proof.* Let V be the space of complex polynomials of degree ≤ n. A trigonometric polynomial Σc_νe^{iνx} has a zero of order ≥ n+1 at 0 if and only if Σc_νP(ν) = 0 for all P ∈ V (take
P(ν) = ν^j). So we need Σ_λb_λP(λ) = ℓ(P) := −Σ_νĝ(ν)P(ν) for all P ∈ V. Let P ∈ V, |P| ≤ 1 on Λ(p). By (2.1) and Lemmas 2 and 3, |P^{(m)}| ≤ 2(12n/N)^m on [−N/4,N/4]. Since
Σĝ(ν)ν^j = 0 for j < m, the Taylor polynomial of P at 0 of degree < m does not contribute to ℓ(P), and Taylor's formula gives

|ℓ(P)| ≤ Σ_ν|ĝ(ν)|·(D^m/m!)·2(12n/N)^m ≤ 2(12eDn/(mN))^m‖g‖_A =: S.

So |ℓ(P)| ≤ S·max_{Λ(p)}|P| for all P ∈ V. In particular ℓ(P) depends only on P|_{Λ(p)}, and ℓ is a functional of norm ≤ S on the subspace V|_{Λ(p)} of ℓ^∞(Λ(p)). By the Hahn–Banach
theorem it extends to ℓ^∞(Λ(p)) with norm ≤ S: ℓ(P) = Σ_λb_λP(λ) with Σ|b_λ| ≤ S. ∎

## 5. The construction

Put K = 4c_s+40. Let p₁ be a prime, large in terms of s (finitely many conditions, stated below). By Bertrand's postulate choose primes p_k ∈ (Kp_{k−1}^s, 2Kp_{k−1}^s] for k ≥ 2. Put
Λ_k = Λ(p_k), N_k = N(p_k) = c_sp_k^s, n_k = ⌊c₀p_k⌋, m_k = n_k+1, Λ = ⋃_kΛ_k. If p₁ ≥ 17+s+3/c₀, then n_k ≥ c₀p_k/2 ≥ 1 and c₀p_k ≤ m_k ≤ 2c₀p_k.

*Λ is a B_s-set.* Λ₁∪…∪Λ_{k−1} ⊂ [−N_{k−1},N_{k−1}] and p_k > Kp_{k−1}^s > 2N_{k−1}. By Lemma 1 and induction all Λ₁∪…∪Λ_k are B_s-sets, and the blocks are disjoint. An increasing
union of B_s-sets is a B_s-set.

*The functions f_k.* Since |Λ₁| = p₁ > m₁, there is f₁ ≠ 0 with spec f₁ ⊂ Λ₁ and a zero of order ≥ m₁ at 0 (m₁ linear equations, p₁ unknowns); normalize ‖f₁‖_A = 1. Put g₁ = f₁. Given
g_{k−1} with spectrum in Λ₁∪…∪Λ_{k−1} and a zero of order ≥ m_{k−1} at 0, apply Lemma 4 with p = p_k, n = n_k, m = m_{k−1}, D = N_{k−1}. This is allowed: N_{k−1} ≤ p_k/2 ≤ N_k/4 and
m_{k−1} ≤ 2c₀p_{k−1} ≤ c₀p_k/2 ≤ n_k. We get f_k with spectrum in Λ_k such that g_k = g_{k−1}+f_k has a zero of order ≥ m_k at 0. Moreover

12e·N_{k−1}n_k/(m_{k−1}N_k) ≤ 12e·(c_sp_{k−1}^s·c₀p_k)/(c₀p_{k−1}·c_sp_k^s) = 12e(p_{k−1}/p_k)^{s−1} ≤ 12e·p_{k−1}/p_k ≤ 12e/(Kp_{k−1}) ≤ 1/p_{k−1},

because p_k > Kp_{k−1}^s ≥ Kp_{k−1}² and K ≥ 40 > 12e. So (4.1) gives, with δ_k := 2p_k^{−c₀p_k},

(5.1) ‖f_k‖_A ≤ 2p_{k−1}^{−m_{k−1}}‖g_{k−1}‖_A ≤ δ_{k−1}‖g_{k−1}‖_A  (k ≥ 2).

If p₁ is large, then δ_{k+1} ≤ δ_k/2 and Σδ_k ≤ 1/2, so ‖g_k‖_A ≤ Π(1+δ_j) ≤ e^{1/2} ≤ 2 for all k, and

(5.2) ‖f_k‖_A ≤ 4p_{k−1}^{−c₀p_{k−1}} (k ≥ 2),  Σ_{j>k}‖f_j‖_A ≤ 8p_k^{−c₀p_k} (k ≥ 1).

## 6. The function f

Let f = Σ_kf_k. By (5.2) the series converges absolutely.

* **f ∈ C^∞.** For every r ≥ 0: Σ_ν|ν|^r|f̂(ν)| ≤ Σ_kN_k^r‖f_k‖_A ≤ N₁^r+Σ_{k≥2}4(c_s(2K)^sp_{k−1}^{s²})^rp_{k−1}^{−c₀p_{k−1}} < ∞.
* **f ≠ 0, spec f ⊂ Λ.** The blocks are disjoint, so f̂ = f̂₁ on Λ₁, and f₁ ≠ 0.
* **f is small on arcs.** Let J_k = {|x| ≤ d_k}, d_k = m_k/(e²N_k). Since g_k has a zero of order ≥ m_k at 0 and |e^{iνx}−Σ_{j<m}(iνx)^j/j!| ≤ |νx|^m/m!, we have on J_k

  |g_k(x)| ≤ ‖g_k‖_A(N_k|x|)^{m_k}/m_k! ≤ 2(eN_k|x|/m_k)^{m_k} ≤ 2e^{−m_k}.

  By (5.2) |f−g_k| ≤ 8e^{−c₀p_k log p_k} ≤ e^{−c₀p_k−1} ≤ e^{−m_k} everywhere, if p₁ is large. So |f| ≤ 3e^{−m_k} ≤ e^{−c₀p_k/2} on J_k for every k ≥ 1.
* **The arcs shrink fast.** With c₁ = c₀/(e²c_s): c₁p_k^{−(s−1)} ≤ d_k ≤ 2c₁p_k^{−(s−1)}, so d_{k+1}/d_k ≤ 2(p_k/p_{k+1})^{s−1} ≤ 2/K < 1/2, J_{k+1} ⊂ J_k, and μ(J_k∖J_{k+1}) ≥ d_k/(2π).

## 7. Divergence: end of the proof of Theorem A, P1 and P2

Let φ be as in Theorem A. The sets J_k∖J_{k+1} are disjoint, φ is nondecreasing, and 1/|f| ≥ e^{c₀p_k/2} on J_k. For a suitable k₀ and some c' > 0 (depending on s and c)

∫φ(1/|f|)dμ ≥ Σ_{k≥k₀}μ(J_k∖J_{k+1})φ(e^{c₀p_k/2}) ≥ Σ_{k≥k₀}(c₁/2π)p_k^{−(s−1)}·c(c₀p_k/2)^{s−1}/log log(c₀p_k/2) ≥ c'Σ_{k≥k₀}1/log log p_k.

From p_k ≤ 2Kp_{k−1}^s we get log p_k ≤ s·log p_{k−1}+log 2K, so log p_k ≤ Cs^k and log log p_k ≤ k log s+C. So the last sum is ≥ Σ_{k≥k₀}1/(k log s+C) = ∞. ∎

The case s = 2 is P2, with one f for all φ. The function φ(x) = log(1+x) is admissible, which is P1.

## 8. P3 (cyclic vectors)

Take Λ (a B₂-set) and f from Theorem A with s = 2, and a_n = f̂(n). Then a_n = O(|n|^{−K}) for all K and {n : a_n ≠ 0} ⊂ Λ. The bilateral shift on ℓ²(ℤ) becomes multiplication by
z = e^{ix} on L²(𝕋), and a becomes f. We show that the span of {z^nf : n ≥ 0} is dense in L², and the same for {z^nf : n ≤ 0}.

**(a) f ≠ 0 a.e. (Zygmund's uniqueness theorem, with proof).** Let R(Λ) = R < ∞, h ∈ L², spec h ⊂ Λ, h = 0 a.e. on E, η = μ(E) > 0. *Then h = 0.* Choose r₀ with 2Σ_{|r|>r₀}|1̂_E(r)|² ≤ η²/(32R).
At most 2r₀R pairs in Λ have a nonzero difference in [−r₀,r₀]; let F ⊂ Λ be the finite set of all elements of these pairs, M = |F|. For small t > 0 the set G = ⋂_{j=0}^{M}(E−jt) satisfies
μ(E∖G) ≤ min(η/2,η²/(64R)), by continuity of translations in L¹; fix such a t with t/2π irrational. Then
Σ_{|r|>r₀}|1̂_G(r)|² ≤ 2Σ_{|r|>r₀}|1̂_E(r)|²+2μ(E∖G) ≤ η²/(16R). For u ∈ L² with spec u ⊂ Λ∖F the Cauchy–Schwarz inequality gives

∫_G|u|²dμ ≥ μ(G)‖u‖₂²−(Σ_{λ,λ'}|û(λ)|²|û(λ')|²)^{1/2}(RΣ_{|r|>r₀}|1̂_G(r)|²)^{1/2} ≥ (η/2−η/4)‖u‖₂²

(first for trigonometric polynomials, then for all u by density, since both sides are continuous on L²). Write Π_{λ∈F}(z−e^{iλt}) = Σ_{j=0}^{M}c_jz^j and u(x) = Σ_jc_jh(x+jt). Then
û(λ) = ĥ(λ)Π_{λ₀∈F}(e^{iλt}−e^{iλ₀t}), so spec u ⊂ Λ∖F, and u = 0 a.e. on G. Hence u = 0. As t/2π is irrational, the product is not zero for λ ∉ F, so ĥ = 0 on Λ∖F. So h is a trigonometric
polynomial that vanishes on a set of positive measure, and h = 0. ∎

**(b) Half of Szegő's theorem.** Let w ∈ L¹(𝕋), w ≥ 0, ∫log w dμ = −∞. *Then inf∫|1−q|²w dμ = 0 over analytic polynomials q with q(0) = 0.* For δ > 0 put v = w+δ, k = ∫log v dμ−log v, and
let F(z) = exp(½∫(ζ+z)/(ζ−z)k(ζ)dμ(ζ)), |z| < 1. Here k ∈ L¹ is bounded above and ∫k = 0, so |F|² = exp(Poisson integral of k) is bounded, F(0) = 1, and |F|² = e^{∫log v}/v a.e. on 𝕋. So
∫|F|²w ≤ ∫|F|²v = e^{∫log v dμ}, which tends to e^{∫log w dμ} = 0 as δ → 0 (monotone convergence). The Fejér means of F have the form 1−q, are bounded by sup|F|, and converge to F a.e., so for
them ∫|1−q|²w → ∫|F|²w. ∎

**(c) Conclusion.** ∫log|f|²dμ = −∞, since ∫log(1+1/|f|) = ∞ and f is bounded. By (b) with w = |f|², f lies in the closed span of {z^nf : n ≥ 1}. Let 𝓜 be the closed span of {z^nf : n ≥ 0}. Then
𝓜 = z𝓜, so z^{−1}𝓜 = 𝓜, and 𝓜 contains z^nf for all n ∈ ℤ. If g ⊥ 𝓜, all Fourier coefficients of fḡ ∈ L¹ vanish, so fḡ = 0 a.e. and g = 0 by (a). So 𝓜 = L². The same argument for f̄ in
place of f, followed by complex conjugation, gives the statement for the inverse shift. ∎

## 9. P4: a B_s-set is a Λ(2s)-set

Let u = Σc_λe^{iλx} be a trigonometric polynomial with spec u ⊂ Λ, Λ a B_s-set. The coefficient of e^{inx} in u^s is a sum over the s-tuples in Λ with sum n. These are the orderings of one multiset; let
κ_n ≤ s! be their number. So |(u^s)^(n)|² = κ_n²Π|c_{λ_i}|² ≤ s!Σ_{λ₁+…+λ_s=n}Π|c_{λ_i}|², and ‖u‖_{2s}^{2s} = ‖u^s‖₂² ≤ s!‖u‖₂^{2s}. For general u ∈ L² apply this to the Fejér means of u and use
Fatou's lemma. So Λ is a Λ(2s)-set with constant (s!)^{1/2s}, and Theorem A with φ(x) = log^{s−1}(1+x) proves P4. ∎

## 10. Sanity checks and remarks

1. *Not trivially true.* If Λ is bounded below (or above), then log|f| ∈ L¹ for every f ≠ 0 by Jensen's inequality. So Λ must be two-sided, and the proof uses this: 0 must lie well inside the dense part of
   every block (see also the last column of the table in §11). For Hadamard gaps P1 is false (Nazarov 1995, Theorem 2 and the remarks after it).
2. *Consistency with known bounds.* For a B₂-set every interval of length n contains O(n^{1/2}) elements, so Mandelbrojt's theorem (σ = 1/2) gives ‖f‖₂² ≤ exp(C/|J|)∫_J|f|² on arcs. Here |f| ≤ exp(−c/|J_k|)
   on J_k: the bound is attained, up to constants, on the sparse sequence of scales p_k^{−1}. Nazarov's Corollary 3.7 (log^{1/2−ε} is integrable) is not contradicted. So the best exponent valid
   for all Zygmund spectra is between 1/2 and 1, and the value 1 itself is not admissible.
3. *Real functions.* With s = 2, one of Re f, Im f is not 0; call it u. Then |u| ≤ |f|, so ∫log(1+1/|u|)dμ = ∞, spec u ⊂ Λ∪(−Λ), and R(Λ∪(−Λ)) ≤ 1+1+2+2 = 6 (differences of the four types λ−λ',
   λ'−λ, λ+λ', −λ−λ'). So the answer is negative for real C^∞ functions with R ≤ 6 as well; R = 1 is impossible for a real f with two pairs of nonzero frequencies, since λ+(−λ) = λ'+(−λ').
4. *Smoothness.* By (5.2), |f̂(ν)| ≤ C exp(−c|ν|^{1/s²}): f belongs to a Gevrey class. (For |ν| ≤ N_k one has p_{k−1} ≥ c|ν|^{1/s²}.)
5. *Meaning of P4 for N127.* For p = 2s the exponent s−1 is (p−2)/2. So for every even p ≥ 4 there is a Λ(p)-set for which (c)_p of N127 fails, even for a single C^∞ function. The loss of ε in the
   conjectured implication (b)_p ⇒ (c)_{p−ε} is necessary for these p.
6. *Not claimed.* I did not try to decide whether log log log x in P2 can be replaced by a larger function.

## 11. Numerics (evidence only) — `code_blind_A/`

* `check_arithmetic.py` (Lemma 1, brute force). s = 2, two genuine consecutive blocks (p₁,p₂) = (5,691), (7,1409): the union is a B₂-set. Random old sets A with the least prime p > max(s,2D): the union is a B_s-set in
  200/200 (s = 2), 60/60 (s = 3), 12/12 (s = 4) cases. Without the shift h, {0,α}∪Λ(p) was not a B₂-set in 45 of 45 tested cases, so the shift matters.
* `norming_lp.py` (Lemma 2, linear programming, real polynomials). M(p,n) is the maximum over |x| ≤ N/2 of sup{|P(x)| : deg P ≤ n, |P| ≤ 1 on Λ(p)}, on a grid of 21 points:

| s = 2 | n/p ≈ 0.1 | 0.2 | 0.3 | 0.45 | sup at 0 after deleting \|λ\| < N/3, n/p ≈ 0.1 → 0.45 |
|---|---|---|---|---|---|
| p = 31 | 1.006 | 1.025 | 1.058 | 1.115 | 1.4 → 89 |
| p = 61 | 1.006 | 1.026 | 1.059 | 1.144 | 5.1 → 1.9·10⁴ |
| p = 101 | 1.005 | 1.024 | 1.056 | 1.140 | 17 → 8.5·10⁶ |

  So the inequality holds with a constant close to 1 far beyond n = c₀p, and it fails exponentially if the blocks do not surround 0. The values for s = 3 are almost the same.
* `two_blocks.py` (Lemma 4 for p₁ = 5, p₂ = 691, 260 digits). For n₂/p₂ = 0.1, 0.2, 0.3 the least-norm correction has Σ|b_λ| = 4·10^{−13}, 8·10^{−12}, 5·10^{−11}, below the bound (4.1) (8·10^{−7}, 1·10^{−5},
  7·10^{−5}). At x = 0.1(n₂+1)/N₂, a point of J₂, ln|g₁| = −38, −35, −34 becomes ln|f₁+f₂| = −172, −310, −447, below −(n₂+1) = −70, −139, −208.
* `check_constants.py` re-evaluates all numerical inequalities of §§3–6 for s = 2,…,7: all hold (κ = 224, c₀ ≈ 2.65·10^{−4}).

## 12. Literature (P5)

**Verdict.** I found P1–P4 nowhere in print, and nothing that implies them. The tool (a deep zero at one point whose depth is governed by the number of frequencies) is classical (Mandelbrojt; Wiener–Mandelbrojt).

*Read in full text, or searched in full text for logarithmic integrals, deep zeros and cyclic vectors:*
* F. L. Nazarov, Zap. Nauchn. Sem. POMI 201 (1992), 117–123 (Russian original). Question 3 is posed on pp. 117–118; p. 121 gives log^{1/4−ε}. No negative statement.
* F. L. Nazarov, Algebra i Analiz 5:4 (1993), 3–66 (Russian original). Theorem 3.6, Corollary 3.7 (log^{1/2−ε}); the sharpness remark after Corollary 3.7 and §4.3 concern the constant C(E,Λ) on arcs. The random spectrum used
  there lies in ℕ, so every single f ≠ 0 with that spectrum has log|f| ∈ L¹. So this remark does not give P1.
* F. L. Nazarov, 1995 preprint (TeX source, read completely). Theorems 1 and 2, Corollaries 3–5: only positive results. It says that Theorem 1 "implies the summability of powers less than ½ only". Corollary 3 (a ∈ ℓ² supported on Λ
  is *not* cyclic if DΛ is a Λ(p)-set, p > 4) is the counterpart of P3; P3 shows that R(Λ) < ∞ alone is not enough there.
* A. S. Belov, Trudy Mosk. Mat. Obshch. 33 (1975), 107–153, and Mat. Sb. 99(141) (1976), 433–467. Uniqueness theorems of Mandelbrojt type; sharp examples for Hadamard gaps (1976, Theorem 4). The introduction of the
  1976 paper quotes the inverse theorem of Wiener and Mandelbrojt (C. R. Acad. Sci. Paris 203 (1936)): for each σ ∈ (0,1) there is f ≠ 0 whose frequencies have convergence exponent σ and which has a zero of exponential order σ/(1−σ).
  This says nothing about B₂-sets, and at σ = 1/2 it does not decide whether the logarithmic integral diverges.
* I. M. Mikheev, Mat. Sb. 98(140) (1975), 538–563 (scan, looked through): Theorem 7 (Λ(p)-sets, p > 2, are "associated" with every set of positive measure), Theorem 8. No logarithmic integrals.
* W. Rudin (1960), K. E. Hare (Pacific J. Math. 131 (1988)), J. J. F. Fournier and L. Pigno (1983), S. V. Astashkin (J. Funct. Anal. 266 (2014)), J.-P. Kahane (1962, 1964): nothing on ∫log|f| for functions with thin spectrum.
  Kahane's survey (Bull. Amer. Math. Soc. 70 (1964)) discusses functions with spectrum {λ_n} that are O(J(t)) at a point; the results quoted there are for Hadamard sequences.
* V. P. Havin's survey "On the uncertainty principle in harmonic analysis" (2001): §1.2.6 (sparse spectra) and §1.3.5 ("Deep zero & sparse spectrum") give only the uniqueness side: a zero exp(−|t|^{−1−ε}) and Σ|n|^{−1/2} < ∞ force f = 0.
* F. Nazarov, A. Nishry, M. Sodin (arXiv:1301.0529; random signs) and A. Sartori (arXiv:2101.06985; hypothesis on DΛ): only positive results. arXiv:2603.21950 (2026, lacunary spectra on ℝ) and the lecture notes
  arXiv:2604.24900 (2026): nothing on this question.
* Cyclic vectors: the criterion "f ≠ 0 a.e. and log|f| ∉ L¹" is standard (arXiv:1707.09773, introduction; arXiv:2604.24900, Theorem 2.16). The papers on lacunary cyclic vectors that I found (R. G. Douglas, H. S. Shapiro, A. L. Shields 1970;
  E. Abakumov 1995; arXiv:0712.3486) treat the *backward* shift. E. Abakumov, A. Atzmon, S. Grivaux (C. R. Acad. Sci. Paris 344 (2007)) treat weighted bilateral shifts without sparse support. I found no
  cyclic vector of the bilateral shift with support in a B₂-set or another Zygmund set.

*Seen only as abstracts (or abstract and introduction):* I. M. Mikheev (Mat. Zametki 17 (1975); Anal. Math. 9 (1983)), K. E. Hare (Colloq. Math. 67 (1994)), F. L. Nazarov and N. A. Shirokov (Zap. Nauchn. Sem. POMI 327 (2005); radial decay of power series
with n_k ≥ Ak^p, so one-sided spectra).

*Searches:* about 30 web searches in English, French and Russian, 14 structured arXiv queries, and the titles of the works citing the main sources in a bibliographic database (about 200 citing works; its list for Nazarov 1993 is short, about 20 entries, so it is
probably incomplete).

**Caveat 1 (a slip in the literature).** A. Nishry, arXiv:1310.7542, Part II, §2.3, says that Nazarov's bound exp(D/m(E)^{2+ε}) "implies the logarithmic integrability of such lacunary series for every power less than 2". The bound gives
powers less than 1/2 (as Nazarov states). Read literally, that sentence contradicts P1; a paper should mention it.
**Caveat 2 (not checked).** I had no access to the text of the book of V. Havin and B. Jöricke (1994; pp. 80–85 on Belov's proof, pp. 102–112 on Zygmund's and Mikheev's theorems, and the chapter "The logarithmic integral diverges"), to Mandelbrojt's 1935 and
1937 books, or to the "Linear and Complex Analysis Problem Book 3" (1994). The question comes from Havin himself, so his book should be looked at before novelty is claimed in a paper.

## 13. Imported results

Only textbook facts are used, all with trivially checked hypotheses.
* *Bernstein's inequality:* for a polynomial G of degree ≤ d with complex coefficients, |G'(x)| ≤ d(1−x²)^{−1/2}max_{[−1,1]}|G|, −1 < x < 1. (Apply |t'| ≤ d·max|t| for real trigonometric polynomials t of degree ≤ d to t(θ) = Re(e^{iα}G(cos θ)).)
* *Bernstein–Walsh inequality:* if deg P ≤ n and |P| ≤ M on [−1,1], then |P(w)| ≤ Me^{nξ} for w = cosh(ξ+iη), ξ ≥ 0. (Maximum principle for the subharmonic function log|P(w)|−nξ(w) off [−1,1], including ∞.)
* *Bertrand's postulate:* for real y ≥ 1 there is a prime in (y,2y]. *Newton's identities* over 𝔽_p for at most s < p elements. *Hahn–Banach theorem* in finite dimension.
* For P3: Fatou's theorem on Poisson integrals of L¹ functions and a.e. convergence of Fejér means. Zygmund's uniqueness theorem and the needed half of Szegő's theorem are proved in §8 and not imported.

---

# Addition E1 (every real p > 2) — brief `blind_statements_A2.md`

## E.0 Own verdict (level 1, written before Section 7 of `audit_hostile_A.md` was opened)

**E1 is VALID**, with the complete proof below. It uses one deep theorem (Bourgain's Λ(p)-theorem, only its existence form) and the textbook Littlewood–Paley inequality. The proof gives more:

**Theorem E.** Let p > 2 be real. There are a Λ(p)-set Λ ⊂ ℤ, f ∈ C^∞(𝕋), f ≠ 0, spec f ⊂ Λ, and c > 0 such that |f(x)| ≤ exp(−c|x|^{−2/(p−2)}) for 0 < |x| ≤ c. Hence ∫_𝕋log^{(p−2)/2}(1+1/|f|)dμ = ∞.

*(The last step: the integrand is ≥ c^{(p−2)/2}/|x| near 0. In the same way ∫φ(1/|f|)dμ = ∞ for every nondecreasing φ with ∫^∞φ(e^u)u^{−p/2}du = ∞, for example φ(x) = log^{(p−2)/2}x/log log x.)*

**What changes compared with §§2–7.** (1) For non-even p no algebraic Λ(p)-sets of maximal density are known, so the finite blocks come from Bourgain's theorem; that theorem gives no information on how the set is spread, and I spread it by a
random affine map modulo a prime. (2) The spread set misses a small proportion of the intervals of the critical length. So Lemma 2 (one point in *every* interval) is replaced by an inequality of Remez type with a loss e^{small·n}. (3) To
absorb this loss the blocks live on *all* scales ρ^k. This is allowed, since the Λ(p)-property of the union follows from the Littlewood–Paley inequality and needs no arithmetic.

**Notation.** α = 2/p ∈ (0,1). So (p−2)/2 = (1−α)/α and 2/(p−2) = α/(1−α). e(t) = e^{2πit}. ‖·‖_A as in §1. "Λ(p) with constant B" means ‖h‖_p ≤ B‖h‖₂ for all trigonometric polynomials h with spectrum in the set.

**Imported theorems.**
* **(B)** J. Bourgain, *Bounded orthogonal systems and the Λ(p)-set problem*, Acta Math. 162 (1989), 227–245, **Theorem 1** (p. 227; read in the source). *Let φ₁,…,φ_n be mutually orthogonal functions with ‖φ_i‖_∞ ≤ 1 and let 2 < p < ∞. There is
  S ⊂ {1,…,n} with |S| > n^{2/p} such that ‖Σ_{i∈S}a_iφ_i‖_p ≤ C(p)(Σ_{i∈S}|a_i|²)^{1/2} for all scalars a_i; C(p) depends only on p.* (The source adds that this holds for a generic S of size [n^{2/p}]; I do not use this. The source applies the theorem to complex exponentials itself, p. 228.)
* **(LP)** Littlewood–Paley inequality: *let 1 < p < ∞, Δ₀h = ĥ(0), Δ_ih = Σ_{2^{i−1}≤|n|<2^i}ĥ(n)e^{inx} (i ≥ 1). Then ‖h‖_p ≤ C_p‖(Σ_{i≥0}|Δ_ih|²)^{1/2}‖_p for all trigonometric polynomials h.* (Zygmund, Trigonometric Series II, Ch. XV; used in this form, for positive frequencies, in (0.4) of the
  source of (B). The two-sided form follows by adding the parts with n > 0, n = 0, n < 0.)
* Bertrand's postulate; Remez's inequality is proved in Lemma E.2.

## E.1 Finite Λ(p)-sets that meet most intervals

**Lemma E.1.** Let p > 2 and B = 3C(p). Let N ≥ 1 be an integer, C₁ ≥ 1, and let 𝓘 be a finite family of intervals such that each I ∈ 𝓘 contains at least C₁N^{1−α} integers of [−N,N]. Then there is S ⊂ [−N,N]∩ℤ such that (i) S is Λ(p) with constant B;
(ii) at most (6/C₁)|𝓘| of the intervals I ∈ 𝓘 contain no point of S.

*Proof.* Let q be a prime with 3N < q ≤ 6N. Apply (B) on ℤ_q with normalized counting measure (or, equivalently, to step functions on [0,1]) to the q functions x ↦ e(jx/q), j ∈ ℤ_q. We get S₀ ⊂ ℤ_q, |S₀| > q^α, with ‖Σ_{j∈S₀}a_je(jx/q)‖_{L^p(ℤ_q)} ≤ C(p)(Σ|a_j|²)^{1/2}. For u ∈ ℤ_q^*, v ∈ ℤ_q the set
uS₀+v has the same property with the same constant (put y = ux and note |e(vx/q)| = 1).

*(ii)* Choose (u,v) at random, uniformly. For j ≠ j' the pair (uj+v,uj'+v) is uniformly distributed on the pairs of distinct elements of ℤ_q. Let I ∈ 𝓘, let R_I ⊂ ℤ_q be the set of residues of the integers in I∩[−N,N] (they are distinct, since 2N+1 ≤ q), w = |R_I| ≥ C₁N^{1−α}, and
X = #{j ∈ S₀ : uj+v ∈ R_I}. Then EX = |S₀|w/q > q^{−(1−α)}w ≥ (6N)^{−(1−α)}C₁N^{1−α} ≥ C₁/6, and EX(X−1) = |S₀|(|S₀|−1)w(w−1)/(q(q−1)) ≤ (EX)², because (1−1/|S₀|)(1−1/w) ≤ 1−1/q. So Var X ≤ EX and by Chebyshev's inequality P(X = 0) ≤ Var X/(EX)² ≤ 1/EX ≤ 6/C₁. So the expected
number of I ∈ 𝓘 with X = 0 is ≤ (6/C₁)|𝓘|. Fix (u,v) for which this number is ≤ (6/C₁)|𝓘|, and let S be the set of all integers in [−N,N] whose residue lies in uS₀+v.

*(i)* Let h = Σ_{λ∈S}c_λe^{iλx}, x_j = 2πj/q, and V = 2F_{2N−1}−F_{N−1}, where F_M is the Fejér kernel of degree M. Then V̂(ν) = 1 for |ν| ≤ N and V̂(ν) = 0 for |ν| ≥ 2N. If |λ| ≤ N, ν ≡ λ (mod q) and ν ≠ λ, then |ν| ≥ q−N > 2N. So h(x) = q^{−1}Σ_{j∈ℤ_q}h(x_j)V(x−x_j).
Since F_M ≥ 0 has degree < q for M ≤ 2N−1, its mean over the points x−x_j is 1, so q^{−1}Σ_j|V(x−x_j)| ≤ 3 for all x; also ‖V‖₁ ≤ 3. By Hölder's inequality |h(x)|^p ≤ 3^{p−1}q^{−1}Σ_j|h(x_j)|^p|V(x−x_j)|, and integration gives ‖h‖_p^p ≤ 3^pq^{−1}Σ_j|h(x_j)|^p. Since h(x_j) = Σc_λe(λj/q) and the residues
of S lie in uS₀+v, the right side is ≤ 3^pC(p)^p(Σ|c_λ|²)^{p/2}. ∎

## E.2 Two facts on polynomials

**Lemma E.2 (Remez).** Let I be a bounded interval, P a real polynomial of degree ≤ n, 0 < σ ≤ 1/4 and |{x ∈ I : |P(x)| > 1}| ≤ σ|I|. Then |P| ≤ e^{3√σ·n} on I.

*Proof.* We may take I closed. Let x₀ ∈ I. The point x₀ cuts I into at most two intervals, and on one of them, K, of length b > 0, we have |{x ∈ K : |P| > 1}| ≤ σb. By reflection let K = [x₀,x₀+b]. Let E = {x ∈ K : |P(x)| ≤ 1} (compact) and b' = (1−σ)b ≤ |E|. For t ∈ [0,b'] let x(t) be the smallest x ∈ E with
|E∩[x₀,x]| ≥ t; then |E∩[x₀,x(t)]| = t. So x(t')−x(t) ≥ t'−t for t < t', and x(t)−x₀ ≤ t+σb. Let t₀ < … < t_n be the extremal points in [0,b'] of the Chebyshev polynomial T of degree n of the interval [0,b'], so T(t_i) = ±1 with alternating signs. By Lagrange interpolation

|P(x₀)| ≤ Σ_iΠ_{j≠i}|x(t_j)−x₀|/|x(t_i)−x(t_j)| ≤ Σ_iΠ_{j≠i}(t_j+σb)/|t_i−t_j| = |T(−σb)|,

where the equality holds because all terms in the Lagrange formula for T(−σb) have the same sign. Finally |T(−σb)| = T_n(1+2σb/b') = T_n((1+σ)/(1−σ)) ≤ ((1+√σ)/(1−√σ))^n ≤ e^{3√σ·n}. (n = 0 is trivial.) ∎

**Lemma E.3.** Let P be a real polynomial of degree ≤ n, n ≥ 1, E = {x ∈ ℝ : |P(x)| ≤ 1}, and let 𝓖 be a finite family of intervals each of which contains a point of E, such that every real number lies in at most two of them. Then at most 4n intervals of 𝓖 are not contained in E.

*Proof.* If P² ≡ 1, then E = ℝ. Otherwise P²−1 has at most 2n real zeros. An interval of 𝓖 that is not contained in E contains points with P²−1 ≤ 0 and with P²−1 > 0, hence a zero of P²−1. Each zero lies in at most two of the intervals. ∎

## E.3 The set Λ

*Parameters* (chosen in this order, depending on p only). ρ = 2^r with an integer r ≥ 2 such that 12eρ^{−(1−α)} ≤ e^{−4}; σ = 1/(9ρ^{2α}), so 3√σ = ρ^{−α} and σ ≤ 1/9; C₁ = 36/σ; c₀ = σ/(12C₁). For k ≥ k₀ put N_k = ρ^k, w_k = ⌈C₁N_k^{1−α}⌉ ≤ 2C₁N_k^{1−α}, n_k = ⌊c₀N_k^α⌋, m_k = n_k+1. The integer k₀
is so large that 4C₁N_{k₀}^{−α} ≤ σ/3, c₀N_{k₀}^α ≥ 4, c₀N_{k₀}^α(ρ^α−1) ≥ 2 and w_{k₀} ≤ N_{k₀}. Then

(E.a) c₀N_k^α ≤ m_k ≤ 2c₀N_k^α, m_{k−1} ≤ n_k < m_k, and n_k ≤ c₀ρ^αN_{k−1}^α ≤ ρ^αm_{k−1}  (k > k₀ in the last two).

*Blocks.* Put M_{k₀} = 0 and M_k = N_{k−1} for k > k₀. Let 𝓘_k be the family of the intervals [M_k+(i−1)w_k, M_k+iw_k) and (−M_k−iw_k, −M_k−(i−1)w_k], 1 ≤ i ≤ ⌊(N_k−M_k)/w_k⌋. They lie in {M_k ≤ |x| < N_k}, cover this set up to measure ≤ 2w_k, and each contains exactly w_k integers. Every real number lies in at most two intervals of
⋃_k𝓘_k (in two only if it is 0). Let S_k be the set of Lemma E.1 for N = N_k and 𝓘 = 𝓘_k, and put Λ_k = S_k∩{M_k ≤ |n| < N_k}, Λ = ⋃_{k≥k₀}Λ_k, X_k = Λ∩(−N_k,N_k) = ⋃_{k₀≤j≤k}Λ_j.

*Λ is a Λ(p)-set.* Let h be a trigonometric polynomial with spectrum in Λ. Since N_k = 2^{rk}, every dyadic block {2^{i−1} ≤ |n| < 2^i} (and {0}) lies in one of the sets {M_k ≤ |n| < N_k}. So Δ_ih has its spectrum in one S_k and ‖Δ_ih‖_p ≤ B‖Δ_ih‖₂. By (LP) and Minkowski's inequality in L^{p/2},
‖h‖_p ≤ C_p‖(Σ|Δ_ih|²)^{1/2}‖_p ≤ C_p(Σ‖Δ_ih‖_p²)^{1/2} ≤ C_pB(Σ‖Δ_ih‖₂²)^{1/2} = C_pB‖h‖₂.

**Lemma E.4.** Let k ≥ k₀ and let P be a complex polynomial of degree ≤ n_k with |P| ≤ 1 on X_k. Then |P| ≤ exp(ρ^{−α}n_k) on [−N_k,N_k].

*Proof.* Fix x₀ ∈ [−N_k,N_k]. Multiply P by a unimodular constant so that P(x₀) ≥ 0 and pass to the real polynomial x ↦ Re P(x) (x real); so we may assume that P is real. Let E = {|P| ≤ 1}. We estimate |(−N_k,N_k)∖E|. (1) The intervals of ⋃_{j≤k}𝓘_j that contain no point of Λ: an interval of 𝓘_j lies in {M_j ≤ |x| < N_j}, so if it
contains a point of S_j, it contains a point of Λ_j. By Lemma E.1(ii) the total length of these intervals is ≤ Σ_{j≤k}(6/C₁)|𝓘_j|w_j ≤ Σ_{j≤k}(6/C₁)2N_j ≤ (24/C₁)N_k. (2) The other intervals contain a point of X_k, where |P| ≤ 1. By Lemma E.3 at most 4n_k of them are not contained in E; their total length is ≤ 4n_kw_k ≤ 8c₀C₁N_k. (3) The part of
(−N_k,N_k) not covered by the intervals has measure ≤ Σ_{j≤k}2w_j ≤ 4C₁Σ_{j≤k}N_j^{1−α} ≤ 8C₁N_k^{1−α}, since ρ^{1−α} ≥ 2. So |(−N_k,N_k)∖E| ≤ 2N_k(12/C₁+4c₀C₁+4C₁N_k^{−α}) ≤ 2N_k(σ/3+σ/3+σ/3) = 2N_kσ. Lemma E.2 gives |P| ≤ e^{3√σ·n_k} = e^{ρ^{−α}n_k}. ∎

## E.4 The function f

*Start.* At least half of the ≥ N_{k₀}/w_{k₀} ≥ N_{k₀}^α/(2C₁) intervals of 𝓘_{k₀} contain a point of Λ_{k₀} (6/C₁ ≤ 1/2), and a point lies in at most two of them, so |X_{k₀}| ≥ N_{k₀}^α/(8C₁) > 2c₀N_{k₀}^α ≥ m_{k₀}. So there is g_{k₀} ≠ 0 with spectrum in X_{k₀} and a zero of order ≥ m_{k₀} at x = 0; normalize ‖g_{k₀}‖_A = 1.

*Step k−1 → k (k > k₀).* Let g_{k−1} have its spectrum in X_{k−1} and a zero of order ≥ m_{k−1} at 0. Repeat the proof of Lemma 4 with X_k instead of Λ(p), N = N_k, n = n_k, m = m_{k−1}, D = N_{k−1} ≤ N_k/4, and with the bound Γ_k = e^{ρ^{−α}n_k} of Lemma E.4 instead of the bound 2 of Lemma 2 (Lemma 3 is homogeneous in P, so |P| ≤ Γ_k on
[−N_k/2,N_k/2] gives |P^{(m)}| ≤ Γ_k(12n_k/N_k)^m on [−N_k/4,N_k/4]). We get f_k with spectrum in X_k such that g_k = g_{k−1}+f_k has a zero of order ≥ n_k+1 = m_k at 0 and, by (E.a),

(E.b) ‖f_k‖_A ≤ Γ_k(12eN_{k−1}n_k/(m_{k−1}N_k))^{m_{k−1}}‖g_{k−1}‖_A ≤ e^{m_{k−1}}(12eρ^{−(1−α)})^{m_{k−1}}‖g_{k−1}‖_A ≤ e^{−3m_{k−1}}‖g_{k−1}‖_A.

The m_k are strictly increasing integers ≥ 4, so ‖g_k‖_A ≤ Π_j(1+e^{−3m_j}) ≤ 2 and Σ_{j>k}‖f_j‖_A ≤ 2Σ_{j≥k}e^{−3m_j} ≤ 3e^{−3m_k}. Let f = g_{k₀}+Σ_{k>k₀}f_k.

* spec f ⊂ Λ, and ‖f‖_A ≥ 1−3e^{−3m_{k₀}} > 0, so f ≠ 0. (The spectra of the f_k overlap, so f ≠ 0 is proved by this norm estimate.)
* f ∈ C^∞: Σ_{k>k₀}N_k^r‖f_k‖_A ≤ Σ_{k>k₀}2N_k^r exp(−3c₀ρ^{−α}N_k^α) < ∞ for every r. (So |f̂(ν)| ≤ C exp(−c|ν|^{2/p}).)
* Let d_k = m_k/(e²N_k). As in §6, for |x| ≤ d_k: |g_k(x)| ≤ 2(N_k|x|)^{m_k}/m_k! ≤ 2e^{−m_k} and |f(x)−g_k(x)| ≤ 3e^{−3m_k} ≤ e^{−m_k}, so |f(x)| ≤ 3e^{−m_k} ≤ e^{−m_k/2}.
* The d_k decrease to 0: d_{k+1}/d_k ≤ 2ρ^{α−1} < 1. Let 0 < |x| ≤ d_{k₀} and d_{k+1} < |x| ≤ d_k. Then |x| > d_{k+1} ≥ c₀e^{−2}N_{k+1}^{−(1−α)}, so N_{k+1}^α > (c₀e^{−2}/|x|)^{α/(1−α)}, and m_k ≥ c₀ρ^{−α}N_{k+1}^α ≥ 2c|x|^{−α/(1−α)} with some c > 0. So |f(x)| ≤ exp(−c|x|^{−2/(p−2)}) for 0 < |x| ≤ d_{k₀}.

This proves Theorem E, and with it E1. ∎

*Remarks.* (1) The exponent 2/(p−2) is sharp: a Λ(p)-set Λ has O(n^{2/p}) elements in every interval of length n (Rudin 1960, Theorem 3.5), so by Mandelbrojt's theorem (as stated in Nazarov 1993, §4.3, with σ = 2/p) there is C = C(Λ) such that no f ≠ 0 with spec f ⊂ Λ satisfies |f(x)| ≤ exp(−C|x|^{−2/(p−2)}) for all small x. (2) For p = 2s, Lemma E.1 can be replaced by the algebraic
blocks of §2, so for even p Bourgain's theorem is not needed. (3) The sets here are Λ(p)-sets but in general not Zygmund sets. For even p the sets of Theorem A are even B_s-sets, at the price of the factor log log log.

*Numerics (evidence only).* `code_blind_A/check_E1.py`: a random affine image of one single cluster of about q^α residues misses 0.1%–11% of the intervals (before the map: 77%–97%), in line with the bound 1/EX; for sets that miss 7%–22% of the intervals the largest value of |P| on [−N,N]
(linear programming) is far below the bound of Lemma E.4.

## E.5 Audit of the proof in Section 7 of `audit_hostile_A.md`

*Order of work.* My proof above was saved at 16:05 PT (md5 of the report at that moment: c5d63f6c8efc1ee654f571b9f93c6d4a). After that I opened Section 7 of `audit_hostile_A.md` and nothing else in that file. Section 7 refers to "Section 5/7", "Lemma 2" and "Theorem 3" of the constructor's report, which I am not
allowed to read; I therefore re-proved the statements that it takes from there, for the blocks used in Section 7 (Lemma E.5 below).

**Verdict: VALID.** I found no gap. The four additions at the end are recommended for the text; none changes the argument.

**Line by line: the blocks.** Claim: for every M ≥ 1 there are Q with c_pM^{(p−2)/2} ≤ Q ≤ C_pM^{(p−2)/2} and 0 ≤ r_k < Q/2 (k odd, |k| ≤ 2M−1) with K({Qk+r_k}) ≤ C_p.
1. *L exists, and L ≤ 1+(2M)^{(p−2)/2}.* For L ≥ (2M)^{(p−2)/2} we have δL = (2M)^{2/p−1}L^{2/p} ≥ 1, so (1−δ)^L ≤ e^{−1} < ½. ✓
2. *L ≥ 2^{−p/2}(2M)^{(p−2)/2} if δ ≤ ½.* −log(1−δ) is convex, so it is ≤ 2δ log 2 on [0,½]; then (1−δ)^L ≤ ½ gives δL ≥ ½, that is L^{2/p} ≥ ½(2M)^{1−2/p}. ✓ Moreover δ ≤ ½ as soon as 2M ≥ 2^{p/(p−2)}; for the finitely many other M use L ≥ 1. ✓
3. *S.* The I_k are disjoint, |I_k| = L = Q/2, |⋃I_k| = 2ML = n, and the mean is δ = n^{2/p−1}. ✓
4. *𝔼K(S) ≤ C_p.* This is Talagrand, Acta Math. 175 (1995), (2.7), p. 281, checked in the source: for functions φ_i on [0,1], orthogonal in L², ‖φ_i‖_∞ ≤ 1, and i.i.d. δ_i ∈ {0,1} with 𝔼δ_i = n^{2/p−1}, 𝔼sup{‖Σδ_ia_iφ_i‖_{p,1} : Σa_i² ≤ 1} ≤ K(p), for every p > 2. The L_{p,1}-norm dominates the L_p-norm up to a
   constant. Within each of the four groups (cos λx or sin λx, λ > 0 or λ < 0) the numbers |λ| are distinct, so the functions are orthogonal and bounded by 1. (No I_k contains 0, and I_{−1} ⊂ (−∞,0).) There are n/2 functions in each group and n^{2/p−1} ≤ (n/2)^{2/p−1}; the supremum is monotone in the δ_i, so (2.7) applies. Complex coefficients cost a factor. ✓
5. *n_k is uniform on I_k and independent of {S∩I_k ≠ ∅}.* The law of S is invariant under permutations of I_k, so n_k is uniform given S∩I_k ≠ ∅, and it is uniform given S∩I_k = ∅ by definition. The pairs for different k are independent. P(S∩I_k ≠ ∅) = 1−(1−δ)^L ≥ ½. ✓
6. *Thinning.* An extra independent coin with success probability 1/(2P(S∩I_k ≠ ∅)) ≤ 1 gives 𝒦' as claimed; {n_k : k ∈ 𝒦'} ⊂ S, and K is monotone, so 𝔼K({n_k : k ∈ 𝒦'}) ≤ C_p. ✓
7. *Complement.* (𝒦'^c,(n_k)) has the same law as (𝒦',(n_k)), and K(F∪F') ≤ K(F)+K(F'). So 𝔼K({n_k}) ≤ 2C_p, and some realization has K ≤ 2C_p. ✓ This is a neat trick: it gives exactly one point in *every* interval, which my Lemma E.1 does not.

**Line by line: the construction.** The blocks lie in Q_i/2 < |n| < 2M_iQ_i. The facts needed are in the following lemma.

**Lemma E.5.** Let O_M = {k odd : |k| ≤ 2M−1}, λ_k = Qk+r_k with 0 ≤ r_k < Q/2, and let u be a trigonometric polynomial with frequencies in [−D,D], D ≤ Q/8, and a zero of order ≥ q at 0, 1 ≤ q ≤ 2M. Let g be the function with spectrum in {λ_k} for which u+g has a zero of order ≥ 2M at 0. With absolute constants C:
(a) ‖g‖_A ≤ CM²(CD log(2M+1)/Q)^q‖u‖_A;  (b) |u(x)+g(x)| ≤ CM(Q|x|)^{2M}‖u‖_A for all real x.

*Proof.* Let ℓ_k(t) = Π_{j≠k}(t−λ_j)/(λ_k−λ_j) (j ∈ O_M). Since P(ν) = ΣP(λ_k)ℓ_k(ν) for deg P < 2M, we have g = Σb_ke^{iλ_kx}, b_k = −Σ_νû(ν)ℓ_k(ν). Let |t| ≤ D. Then |t−λ_j| ≤ Q|j|(1+5/(8|j|)) for j > 0, |t−λ_j| ≤ Q|j|(1+1/(8|j|)) for j < 0, |t−λ_j| ≥ (3/8)Q|j|, and |λ_k−λ_j| ≥ Q|k−j|(1−1/(2|k−j|)), |k−j| ≥ 2 even. For r_k = 0, t = 0 the product is
Π_{j≠k}|j|/|k−j| = C(2M,M)·2M·C(2M−1,M−(k+1)/2)/(2^{4M−1}|k|) ≤ 2/(π|k|), by C(2M,M) ≤ 4^M/√(πM). The remaining factors are at most exp(⅝Σ_{j>0}1/j+⅛Σ_{j<0}1/|j|) ≤ C(2M)^{3/8} and Π(1−1/(4s))^{−1} ≤ exp(Σ1/(3s)) ≤ C(2M)^{2/3} (over |k−j| = 2s, two sides). So |ℓ_k(t)| ≤ C(2M)^{25/24}/|k|, and
|ℓ_k^{(q)}(t)| ≤ |ℓ_k(t)|(Σ_j1/|t−λ_j|)^q ≤ |ℓ_k(t)|(C log(2M+1)/Q)^q. As Σû(ν)ν^i = 0 for i < q, we may subtract from ℓ_k its Taylor polynomial of degree < q at 0: |b_k| ≤ ‖u‖_AD^q max_{|t|≤D}|ℓ_k^{(q)}(t)|. Summation over k gives (a).
For (b), e^{iνx}−Σ_kℓ_k(ν)e^{iλ_kx} is the interpolation error of s ↦ e^{isx} at s = ν. It equals Π_k(ν−λ_k) times a divided difference of order 2M, whose absolute value is ≤ |x|^{2M}/(2M)! (Hermite–Genocchi). Since Π_k|ν−λ_k| ≤ CM^{3/8}·Q^{2M}((2M−1)!!)² and ((2M−1)!!)²/(2M)! = C(2M,M)/4^M ≤ 1, summation over ν with weights û(ν) gives (b). ∎

8. *‖g_i‖_A = O(M_i^{2−q_{i−1}(p−2)/2}log^{q_{i−1}}M_i) for fixed f_{i−1}.* This is (a) with Q_i ≥ c_pM_i^{(p−2)/2}; D ≤ Q_i/8 holds for large M_i because (p−2)/2 > 0. The exponent is negative since q_{i−1} ≥ q₀ > 4/(p−2). ✓
9. *Smoothness.* ‖g_i‖_{C^r} ≤ (2M_iQ_i)^r‖g_i‖_A = O(M_i^{rp/2+2−q_{i−1}(p−2)/2}log^{q_{i−1}}M_i). As q_{i−1} = 2M_{i−1} → ∞, one can take r = r_i → ∞. ✓
10. *|f| ≤ e^{−M_i} on |x| ≤ 1/(eQ_i).* By (b), |f₀+g₁+…+g_i| ≤ CM_ie^{−2M_i}‖f_{i−1}‖_A there, and the later g_j are made smaller than e^{−M_i}/4 in total by the choice of M_{i+1},…. ✓ This needs the interpolation error (b): the crude bound ‖·‖_A(N|x|)^{2M}/(2M)! with N ≈ 2MQ gives only O(1) at |x| = 1/(eQ).
11. *Divergence.* Each i contributes ≥ c|J_i|M_i^{(p−2)/2} ≥ cM_i^{(p−2)/2}/Q_i ≥ c_p, and the arcs J_i shrink fast. ✓
12. *Λ(p)-property.* The blocks lie in annuli separated by a factor ≥ 2 (M_i → ∞ fast), so Σε_i1_{annulus i} is a Marcinkiewicz multiplier with a norm that does not depend on the signs; Khintchine's and Minkowski's inequalities (p > 2) give ‖h‖_p ≤ C_p sup_iK(Λ_i)‖h‖₂. The spectrum {0,…,q₀} of f₀ is one more finite block. ✓
13. *f ≢ 0.* f̂(0) = f̂₀(0) = 1, because no block contains 0. ✓
14. *Consequence for N127.* (c)_p fails for this Λ (normalize ‖f‖₂ = 1), while (b)_p holds. The proposed text for item (6) is correct. ✓

**Recommended additions to the text.** (i) For p ≥ 4 cite Talagrand's (2.7) as *the* source of 𝔼K(S) ≤ C_p: the 1989 paper proves a moment bound for the constant of the selector set for 2 < p < 4 (Section 3), while for p ≥ 4 (Section 5) it generates the set in several steps and states only the generic conclusion. (ii) Say that (2.7) is applied to
n/2 functions with a mean below the critical one, and use monotonicity. (iii) State that K(F) ≤ K(F') for F ⊂ F' and K(F∪F') ≤ K(F)+K(F'). (iv) In step 10 say that the bound comes from the interpolation error, not from the order of the zero and the size of the frequencies alone.

**Comparison.** The two proofs are independent. Mine uses only the existence form of Bourgain's theorem, a random affine map mod q (second moment), a Remez-type inequality and duality, with blocks on all scales; it gives |f(x)| ≤ exp(−c|x|^{−2/(p−2)}) for all small x. The auditor's uses the selector form in expectation, a coupling that puts one point
in every interval, and exact Lagrange interpolation with polynomial loss, on a sparse sequence of scales. Both give E1.
