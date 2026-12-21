Curated by Paata Ivanisvili

# N128. Havin's question on log-integrability for Zygmund-lacunary spectra: the answer is no, even for B₂-sets

Problem id: **N128** (red sheet). Constructor A, sixteenth pass, area E2.
Started 14:35 PT, target fixed 14:43 PT, first complete version (R(Λ) ≤ 4) 14:50 PT, this version (B₂-sets) 14:58 PT, re-read and finalized 15:00 PT, Monday 21 December 2026.

**Status: PROVED (complete answer to the open half of the question; the answer is negative).** Zygmund's condition is
R(Λ) = sup_{r≠0} #{(λ,λ') ∈ Λ² : λ−λ' = r} < ∞. Havin asked (1) whether ∫_𝕋 φ(1/|f|) < ∞ for all 0 ≠ f ∈ L²(𝕋) with spectrum in such a Λ and some fixed
φ → ∞, and (2) whether φ(x) = log(1+x) is allowed. (1) was answered positively by Nazarov (φ = log^{1/2−ε}). Here (2) is answered negatively, in the smallest
possible class R(Λ) = 1 (all nonzero differences distinct, i.e. Λ is a B₂-set, a Sidon set in the additive sense):

> **There are a B₂-set Λ ⊂ ℤ and 0 ≠ f ∈ C^∞(𝕋) with spec f ⊂ Λ such that ∫_𝕋 log(1+1/|f|) dμ = ∞.** (Theorem 1)

The function log x can even be replaced by log x/log log log x. Two consequences are recorded: a rapidly decreasing sequence supported on a B₂-set can be a cyclic
vector of the bilateral shift (Corollary 2); and, by the same construction, for every even p ≥ 4 there is a Λ(p)-set carrying a function f ≠ 0 with
∫ log^{(p−2)/2}(1+1/|f|) = ∞, so the loss of ε in part (i) of the Kislyakov-type conjecture (N127) cannot be avoided for even p (Theorem 3).

*Not claimed:* anything about log^s, 1/2 ≤ s < 1, for Zygmund spectra (this stays open, see N133); anything about direction (ii) of N127, or about part (i) with ε > 0.

## 1. Claim ledger

| no. | claim | tag |
|---|---|---|
| T1 | a B₂-set Λ, f ∈ C^∞, f ≠ 0, spec f ⊂ Λ, |f| ≤ e^{−M_i} on |x| ≤ 1/(4e p_i), M_i ≥ p_i/5, for infinitely many i; hence ∫log(1+1/|f|) = ∞ | [proved] |
| T1' | explicit primes p_{i+1} ≤ 2p_i³ are possible; then ∫φ(1/|f|) = ∞ also for φ(x) = log x/log log log x | [proved] |
| C2 | cyclic vectors of the bilateral shift supported on B₂-sets | [proved] |
| T3 | for every integer s ≥ 2 a Λ(2s)-set Λ and 0 ≠ f ∈ C^∞, spec f ⊂ Λ, ∫log^{s−1}(1+1/|f|) = ∞ | [proved] (uses the Marcinkiewicz multiplier theorem) |
| N | `code_A/verify.py`: exact checks of the lemmas for small p; two steps of the construction with 2000 digits | [exact/numerical, not used in the proofs] |

## 2. Setting and statements

𝕋 = ℝ/2πℤ, μ normalized Lebesgue measure, f̂(n) = ∫f e^{−inx}dμ, spec f = {n : f̂(n) ≠ 0}, ‖f‖_A = Σ|f̂(n)| (so ‖f‖_∞ ≤ ‖f‖_A). For a trigonometric polynomial
v we say that v has a zero of order ≥ q at 0 if v^{(j)}(0) = 0 for 0 ≤ j < q, that is, Σ_t v̂(t)t^j = 0 for 0 ≤ j < q. A set Λ ⊂ ℤ is a *B₂-set* if
λ₁+λ₄ = λ₂+λ₃ (λ_i ∈ Λ) implies {λ₁,λ₄} = {λ₂,λ₃}; equivalently, every r ≠ 0 has at most one representation r = λ−λ', i.e. R(Λ) ≤ 1.
(If λ₁−λ₂ = λ₃−λ₄ = r ≠ 0, then λ₁+λ₄ = λ₃+λ₂, so {λ₁,λ₄} = {λ₂,λ₃}; as λ₁ ≠ λ₂, λ₁ = λ₃ and λ₂ = λ₄. The converse is similar.)

**Theorem 1.** There are a B₂-set Λ ⊂ ℤ, a function f ∈ C^∞(𝕋), f ≠ 0, spec f ⊂ Λ, and primes p₁ < p₂ < … such that, with M_i = ⌊(p_i+1)/4⌋,

 (2.1) |f(x)| ≤ e^{−M_i} for |x| ≤ 1/(4e p_i), i = 1, 2, …

Consequently ∫_𝕋 φ(1/|f|) dμ = ∞ for every nondecreasing φ : (0,∞) → [0,∞) with Σ_i φ(e^{M_i})/M_i = ∞, in particular for φ(x) = log(1+x).
One can take p₁ any prime ≥ 10⁶ and p_{i+1} the least prime ≥ p_i³; then ∫φ(1/|f|)dμ = ∞ for every nondecreasing φ with
φ(x) ≥ c·log x/log log log x for all large x (c > 0).

**Corollary 2.** There is a sequence a = (a_n)_{n∈ℤ} with a_n = O(|n|^{−K}) for every K, supported on a B₂-set, which is a cyclic vector for the bilateral
shift on ℓ²(ℤ) and for its inverse. (By Nazarov's 1995 preprint, Corollary 3, this is impossible if R(Λ) < ∞ and the difference set of Λ is a Λ(p)-set for some p > 4.)

**Theorem 3.** For every integer s ≥ 2 there are a Λ(2s)-set Λ ⊂ ℤ (that is, ‖h‖_{2s} ≤ C‖h‖₂ whenever h ∈ L², spec h ⊂ Λ) and f ∈ C^∞(𝕋), f ≠ 0, spec f ⊂ Λ, with
∫_𝕋 log^{s−1}(1+1/|f|) dμ = ∞.

*Why the counterexample must be two-sided.* If Λ is bounded below, then e^{iNx}f ∈ H² for some N and log|f| ∈ L¹. In the construction the blocks of Λ are symmetric about 0 up to
a small perturbation; this is what keeps the Lagrange coefficients in Lemma 1(c) bounded by 2M (for one-sided blocks they are exponentially large).

## 3. Two lemmas on interpolation

**Lemma 1 (perturbed symmetric progressions).** Let Q ≥ 2, M ≥ 1 be integers, 𝒦 = {k odd : |k| ≤ 2M−1} (2M elements), and F = {n_k : k ∈ 𝒦}, n_k = Qk + r_k with integers 0 ≤ r_k < Q/2.
For n ∈ F let ℓ_n(t) = Π_{l∈F, l≠n}(t−l)/(n−l), and S = Σ_{n∈F}1/|n|. Then
(a) Q(|k|−½) < |n_k| < Q(|k|+½) and |n_k−n_l| > Q(|k−l|−½) for k ≠ l; so |F| = 2M and |n| > Q/2 on F;
(b) S ≤ (5+log M)/Q;
(c) |ℓ_n(0)| ≤ 2M for all n ∈ F;
(d) |e^{itx} − Σ_{n∈F}ℓ_n(t)e^{inx}| ≤ (|x|^{2M}/(2M)!)·Π_{n∈F}|t−n| for all real t, x.

*Proof.* (a) follows from 0 ≤ r_k < Q/2 and |r_k−r_l| < Q/2. (b) By (a), S ≤ (2/Q)Σ_{h=1}^M1/(2h−3/2) = (1/Q)Σ_{h=1}^M1/(h−¾) ≤ (1/Q)(4+Σ_{h=2}^M1/(h−1)) ≤ (5+log M)/Q.
(c) Let n = n_k. By (a), |ℓ_n(0)| = Π_{l∈𝒦,l≠k}|n_l|/|n_l−n_k| ≤ Π_{l∈𝒦, l≠k}(|l|+½)/(|l−k|−½). The last product is invariant under (k,l) → (−k,−l), so let k > 0. The product of the
numerators is [Π_{h=1}^M(2h−½)]²/(k+½) = 4^M(Γ(M+¾)/Γ(¾))²/(k+½). When l runs over 𝒦∖{k}, l−k runs over the nonzero even integers from −2b to 2a, where a = (2M−1−k)/2, b = (2M−1+k)/2,
a+b = 2M−1; so the product of the denominators is Π_{j=1}^a(2j−½)·Π_{j=1}^b(2j−½) = 2^{2M−1}Γ(a+¾)Γ(b+¾)/Γ(¾)². The function log Γ is convex, so
Γ(a+¾)Γ(b+¾) ≥ Γ((a+b)/2+¾)² = Γ(M+¼)² and Γ(M+¾)² ≤ Γ(M+¼)Γ(M+5/4) = (M+¼)Γ(M+¼)². Hence
|ℓ_n(0)| ≤ 2Γ(M+¾)²/((k+½)Γ(a+¾)Γ(b+¾)) ≤ 2(M+¼)/(k+½) ≤ (4/3)(M+¼) ≤ 2M.
(d) Fix t, x and let E be the expression inside the modulus. If t ∈ F, then E = 0. Let t ∉ F and choose α ∈ ℝ with e^{iα}E = |E|. Since the numbers ℓ_n(t) are real,
|E| = h(t) − Σ_nℓ_n(t)h(n) with the real function h(u) = cos(ux+α). By the classical remainder formula for Lagrange interpolation at the 2M nodes F,
|E| = h^{(2M)}(ξ)/(2M)!·Π_{n∈F}(t−n) for some real ξ, and |h^{(2M)}| ≤ |x|^{2M}. ∎

**Lemma 2 (one correction step).** Let v be a trigonometric polynomial with spec v ⊂ [−D,D], D ≥ 1, with a zero of order ≥ q ≥ 1 at 0, and let F be as in Lemma 1 with Q ≥ 2D. Put

 g(x) = −Σ_{n∈F}(Σ_t v̂(t)ℓ_n(t))e^{inx}.

Then spec g ⊂ F and
(i) ‖g‖_A ≤ 4M²‖v‖_A(DS)^q e^{DS}/q!;
(ii) v+g has a zero of order ≥ 2M at 0;
(iii) |v(x)+g(x)| ≤ ‖v‖_A(2M+1)e^{−2M} for |x| ≤ 1/(eQ).

*Proof.* (i) ℓ_n(t) = ℓ_n(0)P_n(t) with P_n(t) = Π_{l∈F,l≠n}(1−t/l) = Σ_ja_jt^j, where |a_j| is at most the j-th elementary symmetric function of the numbers 1/|l|, so |a_j| ≤ S^j/j!. As
Σ_tv̂(t)t^j = 0 for j < q, Lemma 1(c) gives
|Σ_tv̂(t)ℓ_n(t)| = |ℓ_n(0)|·|Σ_tv̂(t)Σ_{j≥q}a_jt^j| ≤ 2M‖v‖_AΣ_{j≥q}(DS)^j/j! ≤ 2M‖v‖_A(DS)^qe^{DS}/q! (because j! ≥ q!(j−q)!). Sum over the 2M elements n ∈ F.
(ii), (iii) v+g = Σ_tv̂(t)E_t with E_t(x) = e^{itx}−Σ_nℓ_n(t)e^{inx}. By Lemma 1(d) every E_t is O(|x|^{2M}) at 0, which gives (ii). For |t| ≤ D ≤ Q/2, Lemma 1(a) gives
|t−n_k| ≤ Q(|k|+1), so Π_{n∈F}|t−n| ≤ Q^{2M}[Π_{h=1}^M2h]² = Q^{2M}4^M(M!)². Since 4^M(M!)²/(2M)! = 4^M/C(2M,M) ≤ 2M+1,
|E_t(x)| ≤ (2M+1)(Q|x|)^{2M}, and this is at most (2M+1)e^{−2M} for |x| ≤ 1/(eQ). ∎

## 4. The blocks and the B₂-property

Let D ≥ 6 be an integer and p > 4D a prime (so p ≥ 29). Let M = ⌊(p+1)/4⌋, 𝒦 = {k odd : |k| ≤ 2M−1}, let [k²]_p ∈ {0,…,p−1} be the residue of k² mod p, and

 F = F(p,D) = {n_k : k ∈ 𝒦}, n_k = 4pk+u_k, u_k = [k²]_p+D+1.

This is a set as in Lemma 1 with Q = 4p: 0 < D+1 ≤ u_k ≤ p+D < 2p = Q/2. Note 2M−1 ≤ (p−1)/2 < p/2 and M ≥ (p−2)/4 ≥ p/5, M ≥ 7. By Lemma 1(a), 2p < |n| < 4p(2M−½) ≤ 2p² on F.

**Lemma 3.** Let D ≥ 6, let Λ' ⊂ [−D,D] be a B₂-set and p > 4D a prime. Then Λ'∩F(p,D) = ∅ and Λ'∪F(p,D) is a B₂-set.

*Proof.* |n| > 2p > D on F, so the sets are disjoint. More precisely |n_k| ≥ 4p−(p+D) = 3p−D for all k. Let λ₁+λ₄ = λ₂+λ₃ with λ_i ∈ Λ'∪F; let a and b be the numbers of indices in {1,4} and {2,3} with λ_i ∈ F.
We may assume a ≥ b. If a = 0, use that Λ' is a B₂-set.
* a = 1, b = 0: then some n ∈ F satisfies |n| ≤ 3D; but |n| ≥ 3p−D > 3D. Impossible.
* a = 2, b = 0: |n_k+n_l| ≤ 2D for some k, l ∈ 𝒦. The number k+l is even. If k+l = 0, then n_k+n_l = u_k+u_l ≥ 2D+2. If k+l ≠ 0, then |n_k+n_l| ≥ 8p−2(p+D) > 2D. Impossible.
* a = b = 1: n_k−n_l = d−c with c, d ∈ Λ', |d−c| ≤ 2D. If k ≠ l, then |k−l| ≥ 2 and |n_k−n_l| ≥ 8p−(p−1) > 2D, impossible. So n_k = n_l, c = d, and {λ₁,λ₄} = {λ₂,λ₃}.
* a = 2, b = 1: n_k+n_l−n_j = c ∈ Λ'. Here k+l−j is odd, so |4p(k+l−j)| ≥ 4p, while −(p+D) < u_k+u_l−u_j < 2p+D. Hence |n_k+n_l−n_j| > 4p−(2p+D) = 2p−D > D. Impossible.
* a = b = 2: n_k+n_l = n_{k'}+n_{l'}. Then |4p(k+l−k'−l')| = |[k'²]_p+[l'²]_p−[k²]_p−[l²]_p| ≤ 2(p−1) < 4p, so k+l = k'+l' and k²+l² ≡ k'²+l'² (mod p). Hence 2kl ≡ 2k'l' (mod p), so
 (X−k)(X−l) = (X−k')(X−l') in 𝔽_p[X] and {k,l} = {k',l'} modulo p; as all these numbers have modulus < p/2, {k,l} = {k',l'} in ℤ. ∎

## 5. Proof of Theorem 1

**Construction.** Let f₀(x) = 5−8e^{ix}+5e^{4ix}−2e^{6ix}, Λ₀ = {0,1,4,6}, D₀ = 6, M₀ = 0, q₀ = 3. The differences of Λ₀ are ±1,…,±6, each once, so Λ₀ is a B₂-set; ‖f₀‖_A = 20; and f₀ has a zero of
order ≥ 3 at 0: 5−8+5−2 = 0, −8+20−12 = 0, −8+80−72 = 0. Let i ≥ 1 and suppose that a B₂-set Λ_{i−1} with max_{λ∈Λ_{i−1}}|λ| = D_{i−1} ≥ 6 and a trigonometric polynomial f_{i−1} with spec f_{i−1} ⊂ Λ_{i−1},
‖f_{i−1}‖_A ≤ 21 and a zero of order ≥ q_{i−1} ≥ 3 at 0 are given. For a prime p_i > 4D_{i−1} let M_i = ⌊(p_i+1)/4⌋, F_i = F(p_i,D_{i−1}), S_i = Σ_{n∈F_i}1/|n|; by Lemma 1(b) with Q = 4p_i and
M_i ≤ (p_i+1)/4 ≤ p_i/e, S_i ≤ (4+log p_i)/(4p_i). Choose p_i so large that

 (A1) p_i > 4D_{i−1};
 (A2) 84M_i²(D_{i−1}S_i)^{q_{i−1}}e^{D_{i−1}S_i} ≤ 2^{−i−1}e^{−M_{i−1}};
 (A3) D_{i−1}S_i ≤ p_i^{−1/5}.

This is possible: for fixed D_{i−1} and q_{i−1} ≥ 3 the left side of (A2) is O(p_i^{2−q_{i−1}}(log p_i)^{q_{i−1}}) → 0. Apply Lemma 2 with v = f_{i−1}, D = D_{i−1}, F = F_i, Q = 4p_i
(≥ 2D_{i−1} by (A1)), and let g_i be the resulting polynomial, f_i = f_{i−1}+g_i, Λ_i = Λ_{i−1}∪F_i (a B₂-set by Lemma 3), q_i = 2M_i ≥ 14, D_i = max_{λ∈Λ_i}|λ|; by Section 4, 2p_i < D_i ≤ 2p_i². By Lemma 2(i) and (A2)

 (5.1) ‖g_i‖_A ≤ 84M_i²(D_{i−1}S_i)^{q_{i−1}}e^{D_{i−1}S_i} ≤ 2^{−i−1}e^{−M_{i−1}},

so ‖f_i‖_A ≤ 20+Σ_{j≤i}2^{−j−1} ≤ 21. By Lemma 2(ii), f_i has a zero of order ≥ q_i at 0. By Lemma 2(iii), |f_i(x)| ≤ 21(2M_i+1)e^{−2M_i} ≤ ½e^{−M_i} for |x| ≤ 1/(4ep_i), because
42(2M+1) ≤ e^M for M ≥ 7. So the induction continues.

**The function f.** Let Λ = ⋃Λ_i and f = f₀+Σ_{i≥1}g_i. The set Λ is an increasing union of B₂-sets, hence a B₂-set. The series converges absolutely by (5.1), spec f ⊂ Λ, and f̂(0) = f̂₀(0) = 5, because 0 ∉ F_i for all i; so
f ≠ 0. For i ≥ 1 and |x| ≤ 1/(4ep_i), by (5.1) (M_{j−1} ≥ M_i for j > i),
|f(x)| ≤ |f_i(x)|+Σ_{j>i}‖g_j‖_A ≤ ½e^{−M_i}+Σ_{j>i}2^{−j−1}e^{−M_{j−1}} ≤ e^{−M_i}, which is (2.1).
*Smoothness.* Let K ≥ 1. By (5.1), (A3), M_i ≤ p_i and |n| ≤ 2p_i² on F_i, Σ_{n∈F_i}|n|^K|f̂(n)| ≤ (2p_i²)^K‖g_i‖_A ≤ 84e2^K·p_i^{2K+2−q_{i−1}/5}. Since q_{i−1} → ∞, the exponent is ≤ −2 for all large i, and
Σ_ip_i^{−2} < ∞. So Σ_n|n|^K|f̂(n)| < ∞ for every K and f ∈ C^∞(𝕋).

**Divergence.** Let J_i = {|x| ≤ 1/(4ep_i)}, μ(J_i) = 1/(4πep_i). By (A1) and D_i > 2p_i, p_{i+1} > 4p_i, so μ(J_i∖J_{i+1}) ≥ ¾μ(J_i). The sets J_i∖J_{i+1} are disjoint, and on J_i∖J_{i+1} we have 1/|f| ≥ e^{M_i} by (2.1)
(put φ(∞) = sup φ if f(x) = 0). Also p_i ≤ 5M_i. Hence, for nondecreasing φ ≥ 0,

 (5.2) ∫_𝕋φ(1/|f|)dμ ≥ Σ_iφ(e^{M_i})·3/(16πep_i) ≥ (3/(80πe))Σ_iφ(e^{M_i})/M_i.

For φ(x) = log(1+x) every term φ(e^{M_i})/M_i is ≥ 1, and the integral is infinite.

**Explicit primes.** Let p₁ ≥ 10⁶ be a prime and let p_{i+1} be the least prime ≥ p_i³; by Bertrand's postulate p_{i+1} ≤ 2p_i³. We check (A1)–(A3). The functions (4+log u)³/u and (4+log u)/u are decreasing for u ≥ 1.
* (A1): p₁ > 24 = 4D₀, and p_{i+1} ≥ p_i³ > 8p_i² ≥ 4D_i.
* i = 1. D₀S₁ ≤ 6(4+log p₁)/(4p₁) = 1.5(4+log p₁)/p₁ ≤ 2.7·10^{−5} ≤ p₁^{−1/5} (the quotient p₁^{4/5}/(4+log p₁) increases): (A3). The left side of (A2) is at most
 84·((p₁+1)²/16)·(1.5(4+log p₁)/p₁)³·1.001 ≤ 17.8(4+log p₁)³/p₁ ≤ 17.8·(17.82)³/10⁶ < 0.11 < 1/4 = 2^{−2}e^{−M₀}.
* i ≥ 2. Let P = p_{i−1} ≥ 10⁶. Then D_{i−1} ≤ 2P², p_i ≥ P³ and D_{i−1}S_i ≤ 2P²(4+log P³)/(4P³) = (4+3log P)/(2P) ≤ P^{−3/4}, because 2+1.5log P ≤ P^{1/4} for P ≥ 10⁶ (22.8 ≤ 31.6 at P = 10⁶, and the
 derivative 1.5/P of the left side is smaller than that of the right side, P^{−3/4}/4). Since p_i ≤ 2P³, P^{−3/4} ≤ (2P³)^{−1/5} ≤ p_i^{−1/5}: (A3). Moreover M_i ≤ (2P³+1)/4 ≤ 0.6P³ and q_{i−1} = 2M_{i−1}, so the left side of (A2) is at most
 84e(0.36P⁶)P^{−(3/2)M_{i−1}} ≤ 83P⁶e^{−20M_{i−1}} (log P > 13.8) and, since M_{i−1} ≥ P/5, this is ≤ 83P⁶e^{−3.8P}e^{−M_{i−1}} ≤ 2^{−i−1}e^{−M_{i−1}}, because i ≤ P and 83P⁶e^{−3.8P}2^{P+1} ≤ 1 for P ≥ 10⁶.

From p_{i+1} ≤ 2p_i³ we get log p_{i+1}+½log 2 ≤ 3(log p_i+½log 2), so log M_i ≤ log p_i ≤ 3^{i−1}(log p₁+1) and log log M_i ≤ C i with C depending on p₁ only. If φ is nondecreasing and φ(x) ≥ c log x/log log log x for large x, then
φ(e^{M_i})/M_i ≥ c/log log M_i ≥ c/(Ci) for large i, and (5.2) gives ∫φ(1/|f|)dμ = ∞. ∎

## 6. Proof of Corollary 2

Let f be the function of Theorem 1 and a_n = f̂(n); the decay of a_n is the smoothness of f. Under the Fourier isomorphism ℓ²(ℤ) → L²(𝕋) the shift becomes multiplication by e^{ix}, and we have to show that the functions e^{inx}f, n ≥ 0,
span a dense subspace of L²(𝕋). Let g ∈ L²(𝕋) be orthogonal to all of them and put h = f·ḡ ∈ L¹(𝕋). Then ∫e^{inx}h dμ = 0 for all n ≥ 0, so h ∈ H¹. If h ≠ 0, then log|h| ∈ L¹, and
∫log|f| ≥ ∫log|h|−∫log⁺|g| > −∞, while ∫log⁺|f| < ∞; so log|f| ∈ L¹, a contradiction to Theorem 1. Hence h = 0 a.e. Since R(Λ) < ∞, Zygmund's theorem (quoted on the sheet) shows that f ≠ 0 a.e., so g = 0. For the inverse shift
apply the same argument to the complex conjugate of f, whose spectrum −Λ is again a B₂-set. ∎

## 7. Proof of Theorem 3

**The blocks.** Let s ≥ 2, let p > max(s,28) be a prime, M = ⌊(p+1)/4⌋, 𝒦 = {k odd : |k| ≤ 2M−1}, b = 4sp, Q = b^{s−1}, and let [m]_p ∈ {0,…,p−1} be the residue of m mod p. Put r_k = Σ_{j=2}^s[k^j]_pb^{s−j} and
F = {Qk+r_k : k ∈ 𝒦}. Then 0 ≤ r_k ≤ (p−1)(b^{s−1}−1)/(b−1) < Q/(4s), so F is as in Lemma 1.
*F is a B_s-set:* let Σ_{i=1}^sn_{k_i} = Σ_{i=1}^sn_{l_i}. Then Q|Σ(k_i−l_i)| = |Σ(r_{l_i}−r_{k_i})| < Q/4, so Σk_i = Σl_i and Σr_{k_i} = Σr_{l_i}, i.e. Σ_{j=2}^sd_jb^{s−j} = 0 with d_j = Σ_i([k_i^j]_p−[l_i^j]_p),
|d_j| ≤ s(p−1) < b. Reducing mod b gives d_s = 0; dividing by b and repeating, all d_j = 0. Thus Σ_ik_i^j ≡ Σ_il_i^j (mod p) for 1 ≤ j ≤ s, and, since p > s, Newton's identities give Π(X−k_i) = Π(X−l_i) in 𝔽_p[X]. So the multisets
{k_i} and {l_i} agree mod p, and, because |k_i|,|l_i| < p/2, they agree. Hence every integer has at most s! representations as an ordered sum of s elements of F, and for spec g ⊂ F the Cauchy–Schwarz inequality gives

 (7.1) ‖g‖_{2s}^{2s} = ‖g^s‖₂² = Σ_N|Σ_{n₁+…+n_s=N}ĝ(n₁)⋯ĝ(n_s)|² ≤ s!‖g‖₂^{2s}.

**The construction** is that of Section 5 with these blocks: f₀, Λ₀, D₀, M₀, q₀ as before, and F_i built from a prime p_i > max(s,28), Q_i = (4sp_i)^{s−1}, S_i ≤ (5+log M_i)/Q_i, with the conditions
(A1') Q_i > 8D_{i−1}; (A2) unchanged; (A3') D_{i−1}S_i ≤ p_i^{−1/2}. They can be satisfied, since Q_i ≥ 8p_i and q_{i−1} ≥ 3. Now Q_i/2 < D_i < Q_i(2M_i−½) ≤ C_sp_i^s, and D_i ≥ |n_1| ≥ Q_i. As in Section 5 (M_i ≥ 7): f = f₀+Σg_i satisfies ‖f‖_A ≤ 21, f̂(0) = 5,
|f(x)| ≤ e^{−M_i} for |x| ≤ 1/(eQ_i), and f ∈ C^∞ (Σ_{n∈F_i}|n|^K|f̂(n)| ≤ D_i^K‖g_i‖_A ≤ C_{s,K}p_i^{sK+2−q_{i−1}/2}, q_{i−1} → ∞). (0 ∉ F_i and F_i∩Λ_{i−1} = ∅, because |n| > Q_i/2 > D_{i−1} on F_i.)
*Divergence.* The arcs J_i = {|x| ≤ 1/(eQ_i)} have μ(J_i) = 1/(πeQ_i), and μ(J_{i+1}) ≤ ¼μ(J_i), since Q_{i+1} > 8D_i ≥ 8Q_i. With M_i ≥ p_i/5,
∫log^{s−1}(1+1/|f|)dμ ≥ Σ_iM_i^{s−1}·¾·1/(πe(4sp_i)^{s−1}) ≥ Σ_i(3/(4πe))(20s)^{−(s−1)} = ∞.

**Λ = Λ₀∪⋃F_i is a Λ(2s)-set.** Q_i/2 < |n| ≤ D_i for n ∈ F_i, and Q_{i+1}/2 > 4D_i for i ≥ 0. Put a_i = ⌊log₂(Q_i/2)⌋, i ≥ 1. Then 2^{a_i} ≤ Q_i/2 and 2^{a_{i+1}} > Q_{i+1}/4 > 2D_i for i ≥ 0. So a₁ < a₂ < …,
F_i ⊂ {2^{a_i} ≤ |n| < 2^{a_{i+1}}} and Λ₀ ⊂ {|n| < 2^{a₁}}. Let h be a trigonometric polynomial with spec h ⊂ Λ, h = Σ_{i≥0}h_i with spec h₀ ⊂ Λ₀, spec h_i ⊂ F_i. For signs ε = (ε_i) let T_ε be the multiplier that equals
ε_i on {2^{a_i} ≤ |n| < 2^{a_{i+1}}} and ε₀ on {|n| < 2^{a₁}}. It is bounded by 1 and constant on the dyadic blocks ±[2^j,2^{j+1}), so by the Marcinkiewicz multiplier theorem [Zyg, Vol. II, Ch. XV, §4]
‖T_ε‖_{L^{2s}→L^{2s}} ≤ C_s, uniformly in ε. As T_ε²h = h, ‖h‖_{2s} ≤ C_s‖Σε_ih_i‖_{2s} for every ε; averaging the 2s-th power over independent signs, Khintchine's inequality gives
‖h‖_{2s} ≤ C_s'‖(Σ|h_i|²)^{1/2}‖_{2s} ≤ C_s'(Σ‖h_i‖_{2s}²)^{1/2} (Minkowski's inequality in L^s). Finally ‖h_i‖_{2s} ≤ (s!)^{1/(2s)}‖h_i‖₂ for i ≥ 1 by (7.1), and ‖h₀‖_{2s} ≤ ‖h₀‖_A ≤ 2‖h₀‖₂. So
‖h‖_{2s} ≤ C_s''‖h‖₂, first for polynomials and then, by Fatou's lemma, for all h ∈ L² with spec h ⊂ Λ. ∎

## 8. Meaning for the sheets

* **N128 is settled:** the first half of Havin's question has a positive answer (Nazarov: φ = log^{1/2−ε}(1+x)), the second half a negative one, already for B₂-sets. What remains is the exact range of φ: between log^{1/2−ε} (allowed)
  and log x/log log log x (not allowed); in particular whether log^s, 1/2 ≤ s < 1, is allowed.
* **Consistency with the known positive results.** The 2M_i(2M_i−1) ≥ c p_i² differences of F_i are distinct and lie in [−4p_i²,4p_i²], so the difference set of Λ is not a Λ(p)-set for any p > 2 (Rudin's bound 4B²N^{2/p} for the number
  of points in progressions of length N). So there is no conflict with the positive theorem of Nazarov (1995) and Sartori (2023) for spectra with R(Λ) < ∞ whose difference set is a Λ(p)-set, p > 4. On the arcs J_i the smallness e^{−M_i}, M_i ≍ 1/|J_i|, is the
  largest allowed, up to constants, by Mandelbrojt's theorem (with α = 1/2). For s < 1 the arcs J_i contribute only Σ_iM_i^sμ(J_i) ≍ ΣM_i^{s−1} < ∞ to ∫log^s(1/|f|).
* **N133.** The exponent s = 1 cannot be reached in the log^s-summability of Nazarov's Corollary 3.7, not even for individual functions. Also, with one and the same Λ, R(Λ) = 1, C(J_i,Λ) ≥ exp(c/μ(J_i)) for a sequence of arcs shrinking to a point. (Whether every s < 1 is
  allowed is open; it would follow from β* = 1.)
* **N127.** By Theorem 3, (b)_p does not imply (c)_p for p = 4, 6, 8, …; so the ε in part (i) of the "cautious version" is necessary for even p. (Even a single function violates (c)_p.)

## 9. Literature

*Read in this session, in the parts named here (keyword search elsewhere).* F. Nazarov's 1995 preprint "Summability of large powers of logarithm of classic lacunary series and its simplest consequences" (source file from a web archive): it proves log-integrability when the difference set is a Λ(p)-set, p > 4, mentions that
Theorem 3.6 of [N93] gives log^s, s < 1/2, for general Zygmund spectra, and contains no statement about the failure of log-integrability. V. P. Havin's survey "On the uncertainty principle in harmonic analysis" (2000/2001), §§1.2.6, 1.3.5, 2.4: the theorem of Mandelbrojt on "deep zero & sparse
spectrum" and its sharpness (Levin's construction with infinite products), no statement on log-integrability for Zygmund spectra. A. Sartori (arXiv:2101.06985v3) and F. Nazarov, A. Nishry, M. Sodin (arXiv:1301.0529): keyword search for remarks on sharpness or failure, none found. The sheets N127, N128, N133,
the openness notes `catalog/openness/E1_uncertainty.md` (searches of 6 December 2026) and the source summaries P004, P005.
*Not checked against the originals in this session:* [N92] and [N93] (used as quoted on the sheets); the location of the Marcinkiewicz multiplier theorem in Zygmund's book (Vol. II, Ch. XV, §4, from memory). An auditor should confirm the latter; it is used only in Theorem 3.

*Searched, 21 December 2026.* Web: "Havin question … Zygmund lacunary spectrum … log|f| not integrable"; "Nazarov Summability of large powers … not summable"; "cyclic vectors bilateral shift … sparse support, Sidon set, Zygmund lacunary, logarithmic integral diverges"; "Mandelbrojt theorem
lacunary Fourier series deep zero … sharpness … Belov Miheev"; "function with spectrum in B₂ sequence, zero of infinite order, logarithm not integrable, Erdős Turán set". arXiv listing: "log-integrability"; "logarithmic integral" with "lacunary" or "spectrum"; Zygmund + lacunary (math.CA); "sparse
spectrum" (math.CA); cyclic vectors + bilateral shift. No citation search was made in this pass (the database was rate-limited earlier today); the openness check of 6 December covers the citing works. No paper answering the question, or stating the existence of such an f, was found.

*Verdict:* T1, T1', C2 and T3: NEW AS FAR AS WE CAN TELL.
*Credit for the method.* Deep zeros of functions with sparse spectra are classical: Mandelbrojt's theorem (1935–37), its sharpness, Belov, Miheev, Levin. For regular spectra with about N^{1/2} points in [−N,N] for all N one expects from the sharpness constructions zeros of size
exp(−c/|x|), hence log|f| ∉ L¹ (we know these constructions only from §§1.3.5 and 2.4 of Havin's survey and did not check the exact statements). But no B₂-sequence A is so dense at all scales: lim inf |A∩[1,N]|(log N/N)^{1/2} < ∞ (Erdős, Stöhr; read in the 2026 survey "Sidon sets from
Erdős and Turán to yesterday", J. London Math. Soc.). The new points are that a sparse sequence of critical scales suffices, that at each scale the correction can be made small in every norm because the spectrum is two-sided, and
that the B₂-property can be kept. The sets [k²]_p+2pk are those of Erdős and Turán (1941), who also note that an infinite B₂-sequence can have lim sup |A∩[1,N]|N^{−1/2} > 0. Interpolation with a zero of high order is the standard way to prove lower bounds for C(E,Λ) on arcs.

## 10. Steps an auditor should attack hardest

1. Lemma 1(c): the Gamma-function bookkeeping and the role of the two-sidedness (𝒦 symmetric, 0 ∉ 𝒦).
2. Lemma 2(i): the zero of order q of v at 0 against the factor M²; q₀ = 3 is used in the first step.
3. (5.1) and the order of choices: p_i is chosen after f_{i−1}, and later corrections must not spoil (2.1).
4. Lemma 3: the five cases, in particular (2,0) (this is why D+1 is added to the residues) and (2,1) (this is why k is odd).
5. The numerical inequalities for the explicit primes (not needed for ∫log(1+1/|f|) = ∞).
6. Theorem 3: the B_s-property and the use of the Marcinkiewicz multiplier theorem for the coarse blocks.

## 11. Other targets considered

(From the sheets read in the fourteenth-pass triage. None of these was attempted in this pass, because an approach to N128 appeared at once.)

* N133 (β*, the exponent of C(E,Λ)): worked twice; no new idea for general sets E. Its lower-bound side is touched by Theorem 1.
* N125, N129, N138, N223, N234: several passes each; the remaining questions are uniform statements for unbounded complexity.
* N130, N134, N131: the missing lemmas concern arbitrary sets of small measure; no approach in sight.
* N132, N141, N142, N144, N145, N147, N151, N161, N162, N233: the remaining parts need a new construction or a new lemma; N128 was preferred because it is red and a counterexample was in sight.

## 12. Proposed sheet text (LaTeX, for `problems/N128-*/problem.tex`)

Keep the line "Literature status". Replace `\textbf{Our progress:} No progress yet.` by `\textbf{Our progress:} Solved: the second half of the question has a negative
answer (see the last section).` and the section "Our progress" by:

```latex
\section{Our progress}
[status line to be set after the audits] --- \textbf{the second half of Havin's question has a negative answer.}

\begin{quote}
\textbf{Theorem.} There are a set $\Lambda\subset\Z$ with $R(\Lambda)=1$ (all differences $\lambda-\lambda'$, $\lambda\ne\lambda'$, are distinct) and a function $f\in C^\infty(\mathbb T)$, $f\not\equiv0$, with
$\mathrm{spec}\,f\subset\Lambda$ and
\[
\int_{\mathbb T}\log\Bigl(1+\frac1{|f|}\Bigr)d\mu=\infty .
\]
More generally $\int_{\mathbb T}\varphi(1/|f|)\,d\mu=\infty$ for every nondecreasing $\varphi$ with $\varphi(x)\ge c\log x/\log\log\log x$ for large $x$.
\begin{itemize}
\item[(1)] So $\varphi(x)=\log(1+x)$ is not allowed in Havin's question, while $\varphi=\log^{1/2-\varepsilon}(1+x)$ is \cite[Corollary~3.7]{N93}.
\item[(2)] \emph{Cyclic vectors.} The sequence $(\hat f(n))$ is rapidly decreasing, supported on $\Lambda$, and cyclic for the bilateral shift on $\ell^2(\Z)$ and for its inverse. This cannot happen when $D\Lambda$ is a $\Lambda(p)$-set, $p>4$ \cite{N95}.
\item[(3)] \emph{Even exponents.} For every integer $s\ge2$ there are a $\Lambda(2s)$-set $\Lambda$ and $f\in C^\infty(\mathbb T)$, $f\not\equiv0$, $\mathrm{spec}\,f\subset\Lambda$, with $\int\log^{s-1}(1+1/|f|)\,d\mu=\infty$. So the loss of $\varepsilon$ in part~(i) of the
conjecture in N127 is necessary for $p=4,6,8,\dots$
\end{itemize}
\end{quote}
\emph{Proof in brief.} For a prime $p$ and $D<p/4$ let $F=\{4pk+[k^2]_p+D+1:\ k\text{ odd},\ |k|\le2M-1\}$, $M=\lfloor\frac{p+1}4\rfloor$ (a two-sided variant of the Erd\H{o}s--Tur\'an sets \cite{ET}); if $\Lambda'\subset[-D,D]$ has distinct differences, so has $\Lambda'\cup F$. Let $v$ be a
trigonometric polynomial with spectrum in $[-D,D]$ and a zero of order $q\ge3$ at $0$. Interpolate $\xi\mapsto e^{i\xi x}$ at the nodes $F$: with the Lagrange polynomials $\ell_n$ put $g=-\sum_{n\in F}\bigl(\sum_t\hat v(t)\ell_n(t)\bigr)e^{inx}$. Then $v+g$ has a zero of order $2M\approx p/2$ at
$0$, and the remainder formula gives $|v+g|\le C(v)(2M+1)e^{-2M}$ for $|x|\le1/(4ep)$. Because $F$ is a small perturbation of a symmetric progression, $|\ell_n(0)|\le2M$, and because $v$ has a zero of order $q$ and $\sum_{n\in F}1/|n|=O(\log p/p)$, $\sum_n|\hat g(n)|=O(p^{2-q}\log^qp)\to0$ as
$p\to\infty$. Iterate along a fast growing sequence of primes $p_i$, starting from $5-8e^{ix}+5e^{4ix}-2e^{6ix}$: the limit $f\not\equiv0$ satisfies $|f|\le e^{-M_i}$ on $|x|\le1/(4ep_i)$ for every $i$, and each of these arcs contributes at least a constant to the integral. For (3) replace $[k^2]_p$ by the
digits $([k^2]_p,\dots,[k^s]_p)$ in base $4sp$.

\emph{Novelty and credit.} New as far as we can tell. Deep zeros of functions with sparse spectra are classical (Mandelbrojt \cite{Man}, Belov \cite{Bel}, Miheev, Levin); the new points are that a sparse sequence of critical scales suffices and that the corrections are small because the spectrum is
two-sided (for $\Lambda$ bounded below $\log|f|\in L^1$ always).

\noindent\emph{What remains:} the exact range of $\varphi$, between $\log^{1/2-\varepsilon}$ and $\log x/\log\log\log x$; in particular whether $\log^s(1+1/|f|)$ is integrable for every $s<1$ (see N133).

% bibliography entries (to be added; [N92], [N93], [N95] are already on the sheet)
\bibitem{ET} P.~Erd\H{o}s, P.~Tur\'an, \emph{On a problem of Sidon in additive number theory, and on some related problems}, J.\ London Math.\ Soc.\ \textbf{16} (1941), 212--215.
\bibitem{Man} S.~Mandelbrojt, \emph{Quasianalytic classes of functions}, GIITL, Moscow--Leningrad, 1937 (Russian).
\bibitem{Bel} A.~S.~Belov, \emph{Quasianalyticity of the sum of a lacunary series}, Math.\ USSR-Sb.\ \textbf{28} (1976), no.~3, 389--419.
```

*For the coordinator (other sheets, one sentence each, after the audits).* N133: "By N128 the exponent s = 1 is impossible even for individual functions." N127: "For even p the ε in part (i) is necessary (N128, item (3))."
