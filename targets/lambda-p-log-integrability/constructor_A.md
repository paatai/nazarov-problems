Curated by Paata Ivanisvili

> **Read with the corrections F1–F7 in `audit_hostile_A.md`, §2 (added after the audit; no theorem changes).** F1: for F_r as a set of integers the statement on progressions needs an extra argument, given there; without it, read "progressions of ℤ^r". F2: Hare (1988),
> Proposition 4.1, is a precedent for Remark 6. F5: the open cases are the pairs 2 < q < p. The final sheet text is the one in `problems/N127-*/problem.tex`, not Section 9 below.


# N127. Λ(p)-sets versus uniform log-integrability: reduction to finite sets, the link with the Λ(2)-set problem, and arithmetic necessary conditions

Problem id: **N127** (Kislyakov-type conjecture, red sheet: no progress before). Constructor A, fourteenth pass, area E.
Triage 12:49–13:07 PT, target chosen 13:07 PT, first complete version of this report 13:26 PT, final revision 13:38 PT, Monday 21 December 2026.

**Status: PARTIAL (the conjecture itself stays open).** Notation of the sheet: for p > 2 and Λ ⊂ ℤ,
(b)_p means that Λ is a Λ(p)-set (S_p-system), (c)_p means K_p(Λ) = sup{∫ log^{(p−2)/2}(1+1/|f|) dμ : ‖f‖₂ = 1, spec f ⊂ Λ} < ∞.
Proved below, with complete proofs:

1. **Finite form of the conjecture (Theorem 1, Corollary 1.1).** For each pair p, q > 2 separately, "(b)_p ⇒ (c)_q for every Λ ⊂ ℤ" holds if and
   only if sup{K_q(F) : F ⊂ ℤ finite, λ_p(F) ≤ C} < ∞ for every C; and "(c)_p ⇒ (b)_q for every Λ ⊂ ℤ" holds if and only if
   sup{λ_q(F) : F finite, K_p(F) ≤ C} < ∞ for every C. Here λ_p(F) is the best constant in ‖f‖_p ≤ λ‖f‖₂ on functions with spectrum in F.
   So both directions of N127 are equivalent to their uniform versions for finite sets.
2. **Direction (ii) at the endpoint q = 2, and the Λ(2)-set problem (Theorem 2).** (c)_p for one p > 2 implies that Λ is a Λ(2)-set in Rudin's
   sense (‖f‖₂ ≤ C‖f‖₁). Consequently a set with (c)_p that is not a Λ(q)-set for any q > 2 would be a Λ(2)-set that is not Λ(q) for any q > 2,
   that is, a negative answer to the open Λ(2)-set problem; and a positive answer to that problem implies a uniform weak form of direction (ii):
   K_p(Λ) ≤ C implies λ_q(Λ) ≤ C' with q > 2 and C' depending only on p and C.
3. **Arithmetic consequences of (c)_p (Theorem 3), p > 2 arbitrary.** (a) |Λ∩P| ≤ 1 + 2(πe²K_p(Λ)|P|)^{2/p} for every arithmetic progression P:
   the exponent 2/p is the one in Rudin's necessary condition for Λ(p)-sets. (b) Λ contains no Hilbert cube {a+Σε_i d_i}, d_i ≠ 0, of dimension
   k > (2/log 2)(8K_p(Λ))^{2/(p−2)}; repeated sums are allowed.
4. **The implication (c)_p ⇒ (b)_q, q > 2, is false for general orthonormal systems (Proposition 4)**, even if (c)_p holds for all p.
5. **A test family for direction (ii) (Remark 6).** Random subsets F_r of {0,1}^r with 2^{αr} points, 0.7076 < α < 1, are not uniformly Λ(4)
   (λ₄(F_r) → ∞ exponentially), but they satisfy all the necessary conditions of Theorem 3 for every p, with constants independent of r. By
   Corollary 1.1, direction (ii) for some p > 4 is refuted if K_p(F_r) stays bounded; if (ii) is true, K_p(F_r) must blow up for a reason other than
   progressions or products. We do not know which happens.

**Not claimed:** any implication (b)_p ⇒ (c)_q or (c)_p ⇒ (b)_q with p, q > 2 for sets of integers; a counterexample to N127; anything about
Havin's question N128. Item 3(a) is known in substance (Mandelbrojt's theorem for arcs plus dilations); 2(a) and 4 are short.

## 1. Claim ledger

| no. | claim | tag |
|---|---|---|
| T1 | Theorem 1 (block sets: λ_p and K_p of a sparse union of dilated translates of finite sets, all p > 2 at once) | [proved] |
| C1.1 | Corollary 1.1 (both directions of N127 ⟺ uniform statements for finite sets, pair by pair) | [proved] |
| T2a | (c)_p for some p > 2 ⇒ Λ is a Λ(2)-set, with an explicit constant | [proved] |
| T2b | a set with (c)_p that is not Λ(q) for any q > 2 is a Λ(2)-set that is not Λ(q) for any q > 2 | [proved] |
| T2c | if every Λ(2)-set is a Λ(q)-set for some q > 2, then K_p(Λ) ≤ C ⇒ λ_q(Λ) ≤ C' with q = q(p,C) > 2, C' = C'(p,C) | [conditional on a positive answer to the Λ(2)-set problem] |
| T3a | progression bound with exponent 2/p for (c)_p | [proved] (known in substance, see §7) |
| T3b | bounded Hilbert-cube dimension for (c)_p, polynomial in K_p | [proved] |
| P4 | orthonormal system with (c)_p for all p but no L^q bound, q > 2 | [proved] |
| R5 | K_4(Λ) = sup log(‖f‖₂/M(f)) + O(1), M = geometric mean (Mahler measure) | [proved] |
| R6 | random F_r ⊂ {0,1}^r: λ₄(F_r) → ∞, progressions meet F_r in ≤ 2 points, bounded Hilbert-cube dimension (with probability → 1); the transfer from ℤ^r to ℤ | [proved]; boundedness of K_p(F_r) is open |
| N | numerical sanity checks of T3, of Lemma B and the Bessel bounds, and of the block transfer (4.2) in one example (`code_A/checks.py`, output `code_A/checks_out.txt`) | [numerical] |

## 2. Setting and precise statements

𝕋 = ℝ/2πℤ, μ = normalized Lebesgue measure, ‖·‖_r = L^r(μ)-(quasi)norm. For Λ ⊂ ℤ, L²_Λ = {f ∈ L²(𝕋) : f̂(k) = 0 for k ∉ Λ}. log₊ = max(log,0).
For p > 2 put s = s(p) = (p−2)/2 > 0 and

 λ_p(Λ) = sup{‖f‖_p/‖f‖₂ : 0 ≠ f ∈ L²_Λ} ∈ [1,∞], K_p(Λ) = sup{∫_𝕋 log^s(1+1/|f|) dμ : f ∈ L²_Λ, ‖f‖₂ = 1} ∈ (0,∞].

Λ is a Λ(p)-set (S_p-system, (b)_p) iff λ_p(Λ) < ∞, and (c)_p means K_p(Λ) < ∞. A Λ(2)-set (Rudin) is a set with ‖f‖₂ ≤ C‖f‖_r for some
r < 2 and all f ∈ L²_Λ with finite spectrum; we prove it with r = 1.
A *Hilbert cube of dimension k* is H(a;d₁,…,d_k) = {a+Σ_iε_id_i : ε ∈ {0,1}^k} with a ∈ ℤ and nonzero integers d_i (the sums may coincide).

**Theorem 1.** Let F₁, F₂, … be finite nonempty subsets of ℤ and F'_j = F_j − min F_j. There are integers n_j, m_j ≥ 1 such that the sets
Λ_j = m_j + n_jF'_j are pairwise disjoint and Λ = ⋃_jΛ_j satisfies, for every p > 2 at once,
(1) sup_jλ_p(F_j) ≤ λ_p(Λ) ≤ C_p sup_jλ_p(F_j);
(2) sup_jK_p(F_j) ≤ K_p(Λ) ≤ C_p(1 + sup_jK_p(F_j)),
where C_p depends only on p (and n_j, m_j do not depend on p).

**Corollary 1.1 (finite form of the conjecture).** Let p, q > 2.
(a) (b)_p ⇒ (c)_q holds for every Λ ⊂ ℤ if and only if Φ_{p,q}(C) := sup{K_q(F) : F ⊂ ℤ finite, λ_p(F) ≤ C} < ∞ for every C < ∞.
(b) (c)_p ⇒ (b)_q holds for every Λ ⊂ ℤ if and only if Ψ_{p,q}(C) := sup{λ_q(F) : F ⊂ ℤ finite, K_p(F) ≤ C} < ∞ for every C < ∞.
Hence part (i) of N127 is equivalent to: Φ_{p,q}(C) < ∞ for all 2 < q < p and all C; and part (ii) to: Ψ_{p,q}(C) < ∞ for all 2 < q < p, all C.

**Theorem 2.** Let p > 2 and K_p(Λ) < ∞.
(a) Λ is a Λ(2)-set: ‖f‖₂ ≤ 2(exp((2K_p(Λ))^{2/(p−2)}) − 1)‖f‖₁ for all f ∈ L²_Λ.
(b) If in addition Λ is not a Λ(q)-set for any q > 2, then Λ is a Λ(2)-set which is not a Λ(q)-set for any q > 2.
(c) Assume (H): every Λ(2)-set of integers is a Λ(q)-set for some q > 2. Then for every p > 2 and C < ∞ there are q > 2 and C' < ∞ such that
λ_q(Λ) ≤ C' for every Λ ⊂ ℤ with K_p(Λ) ≤ C.

Whether (H) holds is the *Λ(2)-set problem*, which is open (§7). So the weak form of (ii), "(c)_p implies Λ(q) for some q > 2", cannot be refuted
without solving the Λ(2)-set problem in the negative, and it follows, even uniformly, from a positive answer.

**Theorem 3.** Let p > 2, s = (p−2)/2 and F ⊂ ℤ.
(a) If P is an arithmetic progression with N ≥ 2 terms and |F∩P| = m ≥ 2, then K_p(F) ≥ (m−1)^{p/2}/(πe²2^s(N−1)). Consequently
|Λ∩P| ≤ 1 + 2(πe²K_p(Λ)|P|)^{2/p} for every Λ ⊂ ℤ and every finite progression P.
(b) If F contains a Hilbert cube of dimension k, then K_p(F) ≥ (1/8)((k/2)log 2)^s. Consequently every Hilbert cube contained in Λ has dimension
at most (2/log 2)(8K_p(Λ))^{2/(p−2)}.

**Proposition 4.** There is an orthonormal sequence (ψ_k) on a probability space such that for every s > 0
sup{𝔼 log^s(1+1/|f|) : f ∈ closed span of (ψ_k), ‖f‖₂ = 1} < ∞, while sup_k‖ψ_k‖_q = ∞ for every q > 2.

**Remark 5 (p = 4).** For f ≠ 0 let M(f) = exp∫log|f| dμ (0 if log|f| ∉ L¹). Since log(1+1/r) = log(1/r)+log(1+r) and 0 ≤ ∫log(1+|f|) ≤ ‖f‖₁ ≤ 1 when
‖f‖₂ = 1, |K_4(Λ) − sup{log(‖f‖₂/M(f)) : 0 ≠ f ∈ L²_Λ}| ≤ 1. So (c)_4 says exactly that ‖f‖₂ ≤ C M(f) on L²_Λ (an "L² versus L⁰" inequality), while
Λ(2) is the inequality ‖f‖₂ ≤ C‖f‖₁.

**Remark 6 (a test family for direction (ii)).** For finite F ⊂ ℤ^r define λ_p(F), K_p(F) with functions on 𝕋^r. Theorem 3 and its proof hold verbatim for
F ⊂ ℤ^r (progressions and Hilbert cubes in ℤ^r): d·y is uniform on 𝕋 when y is uniform on 𝕋^r and 0 ≠ d ∈ ℤ^r. Let
α ∈ (log₄(8/3), 1), log₄(8/3) = 0.7075…, δ = 2^{−(1−α)r}, and let F_r ⊂ {0,1}^r contain each point independently with probability δ. With probability → 1
as r → ∞:
(a) |F_r| ≤ 2·2^{αr} and λ₄(F_r)⁴ ≥ (1/16)(3·4^α/8)^r → ∞;
(b) every arithmetic progression of ℤ^r meets {0,1}^r in at most 2 points, and F_r contains no Hilbert cube of dimension k, for every integer k with
(1−α)2^k > log₂(2k+2).
So F_r satisfies the conclusions of Theorem 3 for every p > 2 with constants independent of r. A finite set F ⊂ ℤ^r can be replaced by a finite set of
integers with an arbitrarily small change of the constants: for φ(m) = Σm_jN_j with N₁, N₂/N₁, …, N_r/N_{r−1} large enough, |λ_q(φ(F))−λ_q(F)| and |K_p(φ(F))−K_p(F)| are as small as we wish.
Hence, by Corollary 1.1(b): *if for some p > 4, some α as above and some C the probability of {K_p(F_r) ≤ C} does not tend to 0 as r → ∞, then "(c)_p ⇒ (b)_4"
fails for some Λ ⊂ ℤ, so direction (ii) of N127 is false; if direction (ii) is true, then ℙ(K_p(F_r) ≤ C) → 0 for every p > 4 and every C.* For random subsets
of an interval [1,n] with n^κ points the situation is different: there the two known lower bounds, Theorem 3(a) for K_p and Rudin's bound for λ_p, blow up for
the same p, namely p > 2/κ.
*Context (cited, not used):* by Bourgain's theorem [Acta Math. 162 (1989), 227–245, Theorem 1], applied to the n = 2^r characters e^{im·y}, m ∈ {0,1}^r,
generic subsets of size about n^{2/q} are uniformly Λ(q); so one expects F_r to be uniformly Λ(q) for every q < 2/α (we have not checked that his theorem
covers the independent-selection model used here). If so, direction (i) predicts that K_p(F_r) stays bounded for p < 2/α, and direction (ii) predicts
K_p(F_r) → ∞ for p > 4.

## 3. Tools

**(P1) Invariance.** For a ∈ ℤ and n ∈ ℤ∖{0}, λ_p(a+nF) = λ_p(F) and K_p(a+nF) = K_p(F): the functions with spectrum in a+nF are exactly
f(x) = e^{iax}g(nx) with g ∈ L²_F, and |f(x)| = |g(nx)| has the same distribution as |g|, because x ↦ nx preserves μ. Both quantities are monotone in F.

**(P2) Finite sets suffice.** λ_q(Λ) = sup λ_q(F) and K_q(Λ) = sup K_q(F) over finite F ⊂ Λ (q > 2). Let f ∈ L²_Λ, ‖f‖₂ = 1, and let f_N be its
symmetric partial Fourier sums; f_N → f in L², so ‖f_N‖₂ → 1 and a subsequence converges a.e. By Fatou, ‖f‖_q ≤ liminf‖f_N‖_q, and
∫log^s(1+1/|f|) ≤ liminf∫log^s(1+‖f_N‖₂/|f_N|) (at points where f = 0 the integrand on the right tends to ∞ along the subsequence). Each f_N/‖f_N‖₂ is
an admissible function for the finite set Λ∩[−N,N]. ∎

**(P3) Turán–Nazarov inequality.** [N93, Theorem 1.4], as quoted on the sheet of N129: if P(x) = Σ_{k=1}^{N}c_ke^{iν_kx} with distinct integers ν_k and
E ⊂ 𝕋 is measurable, μ(E) > 0, then Σ|c_k| ≤ (14/μ(E))^{N−1}sup_E|P|. We use the following consequence. *If P has at most M+1 terms (M ≥ 1) and
A² = Σ_{ν_k≠0}|c_k|² > 0, then*

 (★) μ{|P| ≤ 2t} ≤ 14(2t/A)^{1/M} for every t > 0.

Proof: let E = {|P| ≤ 2t}, μ(E) > 0. Then A ≤ Σ|c_k| ≤ (14/μ(E))^{N−1}·2t ≤ (14/μ(E))^M·2t, since N−1 ≤ M and 14/μ(E) ≥ 1. ∎

**(P4) The Bessel function J₀.** (i) |J₀(u)| ≤ (2/(πu))^{1/2} for u > 0. Put w = u^{1/2}J₀(u). Bessel's equation gives w″ = −q w with
q(u) = 1+1/(4u²). The function 𝓔 = w² + w'²/q satisfies 𝓔' = −w'²q'/q² ≥ 0, because q' < 0. By the classical asymptotics
J₀(u) = (2/(πu))^{1/2}(cos(u−π/4)+O(1/u)), J₀' = −J₁ = −(2/(πu))^{1/2}(sin(u−π/4)+O(1/u)), 𝓔(u) → 2/π as u → ∞. Hence w² ≤ 𝓔 ≤ 2/π.
(ii) |J₀(u)| ≤ exp(−min(u²,1)/5) for u ≥ 0. For 0 ≤ u ≤ 1 the alternating series J₀(u) = Σ(−1)^k(u²/4)^k/(k!)² has decreasing terms, so
0 < 1−u²/4 ≤ J₀(u) ≤ 1−u²/4+u⁴/64 ≤ 1−(15/64)u² ≤ e^{−u²/5}. For u ≥ 1, (i) gives |J₀(u)| ≤ (2/π)^{1/2} < 0.798 < 0.818 < e^{−1/5}. ∎

**(P5) Khintchine for Steinhaus variables.** Let φ_i be independent and uniform on 𝕋, c_i ∈ ℂ, finitely many i. For integers k ≥ 1,
𝔼|Σc_ie^{iφ_i}|^{2k} ≤ k!(Σ|c_i|²)^k: the k-th power is Σ_{|α|=k}(k!/α!)c^αe^{iα·φ} and distinct α give orthogonal exponentials, so the left side is
Σ(k!/α!)²|c^α|² ≤ k!Σ(k!/α!)Π|c_i|^{2α_i} = k!(Σ|c_i|²)^k. Hence (𝔼|Σc_ie^{iφ_i}|^p)^{1/p} ≤ κ_p(Σ|c_i|²)^{1/2} for every p > 0, with
κ_p = (k!)^{1/(2k)}, k = ⌈p/2⌉. ∎

**(P6) Equidistribution, uniformly on compact sets.** Let 𝓗 ⊂ C(𝕋³) be relatively compact and ε > 0. There is R such that
|∫_𝕋H(x,m'x,n'x)dμ(x) − ∫_{𝕋³}H dμ³| ≤ ε for all H ∈ 𝓗 and all integers n' > R, m' > R(1+n').
Proof: for a trigonometric polynomial H of degree ≤ R in each variable the two integrals are equal: a frequency a+bm'+cn' with |a|,|b|,|c| ≤ R vanishes
only for a = b = c = 0 (if b ≠ 0 then |bm'| ≥ m' > R+Rn' ≥ |a+cn'|; if b = 0 ≠ c then |cn'| ≥ n' > R ≥ |a|). Cover 𝓗 by finitely many balls of radius
ε/6, approximate their centres within ε/6 by trigonometric polynomials (Weierstrass) and let R bound their degrees; then every H ∈ 𝓗 is within
ε/3 of a trigonometric polynomial of degree ≤ R, and the two integrals differ by at most 2ε/3. ∎

**Cutoff.** χ_t(r) = min(1, max(0, 2−r/t)) for r ≥ 0, t > 0: χ_t = 1 on [0,t], χ_t = 0 on [2t,∞), χ_t is 1/t-Lipschitz, and χ_{ct}(cr) = χ_t(r).

**Lemma A (one-step transfer).** Let 𝓛 ⊂ {1,2,…} be finite (possibly empty), F ⊂ {0,1,2,…} finite and nonempty, M = |𝓛|+|F|,
B = |𝓛|^{1/2}+|F|^{1/2} (so B ≤ (2M)^{1/2}) and 0 < δ < 1. There is R = R(𝓛,F,δ) such that for all integers n > R, n ≥ 1, and
m > max(R(1+n), max 𝓛), m ≥ 1, the following holds for all v ∈ L²_𝓛, g ∈ L²_F with A := (‖v‖₂²+‖g‖₂²)^{1/2} > 0, all w ∈ ℂ and all t > 0. Put
h(x) = v(x)+e^{imx}g(nx)+w, h̃(x,φ,y) = v(x)+e^{iφ}g(y)+w and e = |∫_𝕋χ_t(|h|)dμ − ∫_{𝕋³}χ_t(|h̃|)dμ³|. Then
(i) e ≤ 14(2t/A)^{1/M}; (ii) e ≤ δ; (iii) e = 0 if |w| > 2t+BA, and e = 0 if |w|+BA < t.

*Proof.* (iii) By Cauchy–Schwarz on the coefficients, ‖v‖_∞ ≤ |𝓛|^{1/2}‖v‖₂ and ‖g‖_∞ ≤ |F|^{1/2}‖g‖₂, so |h−w| ≤ BA and |h̃−w| ≤ BA everywhere. In the
first case |h|, |h̃| > 2t everywhere and both integrals are 0; in the second |h|, |h̃| < t everywhere and both are 1.
(i) For integers n' ≥ 1 and m' > max 𝓛, m' ≥ 1, the function v(x)+e^{im'x}g(n'x)+w is a trigonometric polynomial with at most M+1 terms (the
frequencies in 𝓛, those in m'+n'F, all > max 𝓛 and ≥ 1, and the constant), and the sum of the squared moduli of its coefficients at nonzero
frequencies is A². By (★), ∫χ_t(|·|) ≤ μ{|·| ≤ 2t} ≤ 14(2t/A)^{1/M} for it. This applies to h, and, letting n' → ∞ and m' → ∞ as in (P6) with the
single function H(x,φ,y) = χ_t(|v(x)+e^{iφ}g(y)+w|) ∈ C(𝕋³), it gives ∫_{𝕋³}χ_t(|h̃|) ≤ 14(2t/A)^{1/M}. Two numbers in [0,14(2t/A)^{1/M}] differ by
at most this bound.
(ii) Replacing (v,g,w,t) by (v,g,w,t)/A changes neither integral (χ_{t/A}(r/A) = χ_t(r)), so let A = 1. For t ≤ t₀ := ½(δ/14)^M use (i). For
t ≥ t₁ := 2B/δ, |χ_t(|h|)−χ_t(|w|)| ≤ |h−w|/t ≤ B/t ≤ δ/2, and the same for h̃, so e ≤ δ. Let t₀ ≤ t ≤ t₁. If |w| > 2t₁+B, then e = 0 by (iii). Otherwise
(v,g,w,t) lies in the compact set 𝒫 = {‖v‖₂²+‖g‖₂² = 1, |w| ≤ 2t₁+B, t₀ ≤ t ≤ t₁} of a finite-dimensional space, and
(v,g,w,t) ↦ χ_t(|v(x)+e^{iφ}g(y)+w|) ∈ C(𝕋³) is continuous on 𝒫 (the modulus depends continuously on (v,g,w) in the sup norm, and
χ_t(r) is jointly continuous and Lipschitz in r uniformly for t ≥ t₀). So its image 𝓗 is compact, and (P6) with ε = δ gives R. Since
χ_t(|h(x)|) = H(x,mx,nx) for the corresponding H, e ≤ δ for n > R, m > R(1+n). ∎

**Lemma B (Steinhaus small ball).** There is an absolute C₁ such that, for c_i ≥ 0 not all zero (finitely many), G = (Σc_i²)^{1/2}, independent uniform
φ_i and 0 < r ≤ G, ℙ(|Σc_ie^{iφ_i}| ≤ r) ≤ C₁(r/G)^{1/4}.

*Proof.* Dividing by G, let G = 1, r ≤ 1, Z = Σc_ie^{iφ_i} (viewed in ℝ²), Φ(ξ) = 𝔼e^{iξ·Z} = Π_iJ₀(c_i|ξ|).
*Smoothing.* Let ψ be the indicator of {|ξ| ≤ 1/2} ⊂ ℝ² and k = |ψ̂|², ψ̂(z) = ∫ψ(ξ)e^{−iξ·z}dξ. Then k ≥ 0 is continuous and integrable (Plancherel), and
k̂ = (2π)²ψ∗ψ is supported in {|η| ≤ 1} and bounded by (2π)²π/4. For |z| ≤ 1, ψ̂(z) = ∫ψ(ξ)cos(ξ·z)dξ ≥ (π/4)cos(1/2), so
k ≥ κ₀ := ((π/4)cos(1/2))² > 0 there. By Fourier inversion (k̂ ∈ L¹) and Fubini,
ℙ(|Z| ≤ r) ≤ κ₀^{−1}𝔼k(Z/r) = κ₀^{−1}(2π)^{−2}r²∫k̂(rξ)Φ(ξ)dξ ≤ κ₀^{−1}(π/4)r²∫_{|ξ|≤1/r}|Φ(ξ)|dξ.
*Case 1: c := max c_i ≥ r^{1/2}.* By (P4)(i), |Φ(ξ)| ≤ |J₀(c|ξ|)| ≤ (2/(πc|ξ|))^{1/2}, so the integral is at most (2/(πc))^{1/2}·2π·(2/3)r^{−3/2} and
ℙ(|Z| ≤ r) ≤ C r^{1/2}c^{−1/2} ≤ C r^{1/4}.
*Case 2: all c_i < r^{1/2}.* For |ξ| ≤ 1/r put u_i = c_i|ξ| < r^{−1/2}. Then min(u_i²,1) ≥ r u_i² (if u_i ≤ 1 because r ≤ 1; if u_i > 1 because u_i² < 1/r). By
(P4)(ii), |Φ(ξ)| ≤ exp(−(r/5)|ξ|²Σc_i²) = exp(−r|ξ|²/5), whose integral over ℝ² is 5π/r. So ℙ(|Z| ≤ r) ≤ C r ≤ C r^{1/4}. ∎

**Lemma C (independent block sums).** Let p > 2, s = (p−2)/2, I finite, F_i ⊂ ℤ finite nonempty, g_i ∈ L²_{F_i} with Σ_{i∈I}‖g_i‖₂² = 1, (φ_i,y_i)
independent and uniform on 𝕋², X = Σ_ie^{iφ_i}g_i(y_i). Then
(a) 𝔼|X|^p ≤ (κ_p sup_iλ_p(F_i))^p; (b) 𝔼log₊^s(1/|X|) ≤ C_p(1+sup_iK_p(F_i)).

*Proof.* (a) Conditionally on y = (y_i), (P5) gives 𝔼_φ|X|^p ≤ κ_p^p(Σ|g_i(y_i)|²)^{p/2}. By Minkowski's inequality in L^{p/2} (p/2 ≥ 1),
𝔼(Σ|g_i(y_i)|²)^{p/2} ≤ (Σ‖g_i‖_p²)^{p/2} ≤ sup_iλ_p(F_i)^p(Σ‖g_i‖₂²)^{p/2}.
(b) Discard the zero g_i. Let w_i = ‖g_i‖₂² (Σw_i = 1) and h_i = g_i/‖g_i‖₂; h_i has spectrum in F_i and norm 1, so ∫log₊^s(1/|h_i|)dμ ≤ K := sup_iK_p(F_i).
Conditionally on y, X has the law of Σc_ie^{iφ_i} with c_i = |g_i(y_i)| (absorb the arguments of g_i(y_i) into the independent uniform phases). Let
G² = Σc_i² = Σw_i|h_i(y_i)|². Let 0 < r ≤ 1. On {G ≥ r^{1/2}} we have r ≤ G, and Lemma B gives ℙ(|X| ≤ r | y) ≤ C₁(r/G)^{1/4} ≤ C₁r^{1/8}. If G² < r, then
2rΣ_{i:|h_i(y_i)|²≥2r}w_i ≤ G² < r, so Σ_{i:|h_i(y_i)|<(2r)^{1/2}}w_i > 1/2. Therefore
ℙ(|X| ≤ r) ≤ 2Σ_iw_iμ{|h_i| < (2r)^{1/2}} + C₁r^{1/8} (0 < r ≤ 1). (3.1)
Now 𝔼log₊^s(1/|X|) = ∫₀^∞ℙ(|X| < e^{−u})su^{s−1}du. Insert (3.1) with r = e^{−u}. The second term contributes C₁∫₀^∞e^{−u/8}su^{s−1}du < ∞. For the first,
{|h_i| < √2e^{−u/2}} = {2log(√2/|h_i|) > u}, so it contributes 2Σw_i∫(2log₊(√2/|h_i|))^sdμ ≤ 2·4^sΣw_i[(log√2)^s+∫log₊^s(1/|h_i|)dμ] ≤ C_p(1+K),
using (a+b)^s ≤ 2^s(a^s+b^s). ∎

## 4. Proof of Theorem 1

**Choice of the integers.** M_j := Σ_{i≤j}|F_i| ≥ j and δ_j := 2^{−j}e^{−M_j}. Let Λ_{<j} = ⋃_{i<j}Λ_i be already chosen, a finite set of positive integers
with |Λ_{<j}| = M_{j−1} (M₀ = 0). Apply Lemma A with 𝓛 = Λ_{<j}, F = F'_j (so M = M_j) and δ = δ_j, and choose n_j > R, n_j ≥ 1, and then
m_j > max(R(1+n_j), max Λ_{<j}), m_j ≥ 1. Then Λ_j = m_j+n_jF'_j ⊂ (max Λ_{<j},∞) is disjoint from Λ_{<j} and consists of positive integers.
Nothing in this choice depends on p.

**Lower bounds.** Λ_j ⊂ Λ, so by (P1) λ_p(F_j) = λ_p(Λ_j) ≤ λ_p(Λ) and K_p(F_j) = K_p(Λ_j) ≤ K_p(Λ).

**Comparison with the independent model.** By (P2) it suffices to consider f ∈ L²_Λ with finite spectrum and ‖f‖₂ = 1. Write f = Σ_{j≤N}f_j,
f_j(x) = e^{im_jx}g_j(n_jx), g_j ∈ L²_{F'_j} (possibly 0); then Σ‖g_j‖₂² = 1. Let (φ_j,y_j), j ≤ N, be independent and uniform on 𝕋² and put
X_j = e^{iφ_j}g_j(y_j), W_j = Σ_{j<i≤N}X_i (so W_N = 0), X = W₀, A_j = (Σ_{i≤j}‖g_i‖₂²)^{1/2} ≤ 1, B_j = |Λ_{<j}|^{1/2}+|F_j|^{1/2} ≤ (2M_j)^{1/2}. For t > 0 let

 T_j = 𝔼∫_𝕋χ_t(|Σ_{i≤j}f_i(x)+W_j|)dμ(x), 0 ≤ j ≤ N, so T_N = ∫χ_t(|f|)dμ and T₀ = 𝔼χ_t(|X|).

Fix j ≥ 1. Since W_{j−1} = e^{iφ_j}g_j(y_j)+W_j and (φ_j,y_j) is independent of W_j, T_{j−1} is the average over W_j of
∫_{𝕋³}χ_t(|v(x)+e^{iφ}g_j(y)+W_j|)dμ³ with v = Σ_{i<j}f_i ∈ L²_{Λ_{<j}}, and T_j is the average over W_j of ∫χ_t(|v(x)+e^{im_jx}g_j(n_jx)+W_j|)dμ. If
A_j > 0, Lemma A (with w = W_j and A = A_j; its conclusions hold for every fixed value of w) gives |T_j−T_{j−1}| ≤ 𝔼e_j, where

 (4.1) e_j ≤ min(δ_j, 14(2t/A_j)^{1/M_j}), e_j = 0 if |W_j| > 2t+B_jA_j or |W_j|+B_jA_j < t.

If A_j = 0, then v = 0 = g_j and T_j = T_{j−1}. Summing,

 (4.2) |∫χ_t(|f|)dμ − 𝔼χ_t(|X|)| ≤ Σ_{j≤N,A_j>0}𝔼e_j.

**Upper bound in (1).** Let λ = sup_jλ_p(F_j) ≥ 1 (assume it is finite), R > 0 and t = R/2. Since 1−χ_t = 1 on [R,∞) and 1−χ_t = 0 on [0,t], (4.2) gives
μ{|f| > R} ≤ ℙ(|X| > R/2) + Σ𝔼e_j. If t ≥ 2B_j, then by (4.1) and A_j ≤ 1 the variable e_j vanishes unless |W_j| ≥ t−B_j ≥ t/2, so
𝔼e_j ≤ δ_jℙ(|W_j| ≥ R/4). If t < 2B_j, then t² < 8M_j, M_j > t²/8 = R²/32 and 𝔼e_j ≤ δ_j ≤ 2^{−j}e^{−R²/32}. Hence

 μ{|f| > R} ≤ ℙ(|X| > R/2) + Σ_jδ_jℙ(|W_j| ≥ R/4) + e^{−R²/32} for every R > 0.

Multiply by pR^{p−1} and integrate over R ∈ (0,∞): ‖f‖_p^p ≤ 2^p𝔼|X|^p + 4^pΣ_jδ_j𝔼|W_j|^p + p∫₀^∞R^{p−1}e^{−R²/32}dR. By Lemma C(a) (for W_j apply it to
W_j/(Σ_{i>j}‖g_i‖₂²)^{1/2}, unless W_j = 0), 𝔼|X|^p and 𝔼|W_j|^p are at most (κ_pλ)^p, and Σδ_j ≤ 1. So ‖f‖_p ≤ C_pλ, because λ ≥ 1.

**Upper bound in (2).** Let K = sup_jK_p(F_j) < ∞ and 0 < t ≤ 1/4. Since χ_t ≥ 1_{[0,t)} and χ_t(r) = 0 for r ≥ 2t, (4.2) gives
μ{|f| < t} ≤ ℙ(|X| < 2t) + Σ𝔼e_j. Put ℓ = (log(1/(2t^{1/2})))^{1/2} (well defined, since 2t^{1/2} ≤ 1).
*Case 1: A_j ≥ t^{1/2}.* Then 2t/A_j ≤ 2t^{1/2} ≤ 1. If M_j ≤ ℓ, then 14(2t^{1/2})^{1/M_j} = 14exp(−ℓ²/M_j) ≤ 14e^{−ℓ}, and there are at most ℓ such j, because
M_j ≥ j. If M_j > ℓ, then δ_j ≤ 2^{−j}e^{−ℓ}. The total over Case 1 is at most (14ℓ+1)e^{−ℓ}.
*Case 2: 0 < A_j < t^{1/2}* (then j < N, since A_N = 1). Let σ_j² = 𝔼|W_j|² = 1−A_j² > 1−t ≥ 3/4 and Z_j = W_j/σ_j. If M_j > t^{−1/2}, then
𝔼e_j ≤ δ_j ≤ 2^{−j}exp(−t^{−1/2}). If M_j ≤ t^{−1/2}, then B_jA_j ≤ (2M_j)^{1/2}t^{1/2} ≤ 2^{1/2}t^{1/4} and 2t ≤ 2(1/4)^{3/4}t^{1/4} < 0.71t^{1/4}, so by (4.1)
𝔼e_j ≤ δ_jℙ(|W_j| ≤ 2.13t^{1/4}) ≤ δ_jℙ(|Z_j| ≤ 3t^{1/4}). Altogether, for 0 < t ≤ 1/4,

 (4.3) μ{|f| < t} ≤ ℙ(|X| < 2t) + (14ℓ+1)e^{−ℓ} + exp(−t^{−1/2}) + Σ_jδ_jℙ(|Z_j| ≤ 3t^{1/4}),

where the last sum runs over j with A_j < t^{1/2} and each Z_j is an independent block sum as in Lemma C (normalized, built from the F_i, i > j).
Now ∫log₊^s(1/|f|)dμ = ∫₀^∞μ{|f| < e^{−u}}su^{s−1}du. For u ≤ log 4 bound the measure by 1. For u > log 4 use (4.3) with t = e^{−u}, ℓ² = u/2−log 2:
* ∫ℙ(|X| < 2e^{−u})su^{s−1}du ≤ 𝔼log₊^s(2/|X|) ≤ 2^s((log 2)^s+𝔼log₊^s(1/|X|)) ≤ C_p(1+K) by Lemma C(b);
* the second and third terms give finite constants depending on s only (as u → ∞ they decay like u^{1/2}e^{−(u/2)^{1/2}} and exp(−e^{u/2}));
* ∫ℙ(|Z_j| ≤ 3e^{−u/4})su^{s−1}du ≤ 𝔼(4log₊(3/|Z_j|))^s ≤ C_p(1+K) by Lemma C(b), and Σδ_j ≤ 1.
Hence ∫log₊^s(1/|f|)dμ ≤ C_p(1+K), and, since log(1+1/r) ≤ log 2+log₊(1/r), ∫log^s(1+1/|f|)dμ ≤ C_p(1+K). ∎

*Remarks.* (1) The order of the replacement matters: the last block is replaced first, so that at step j everything already replaced is a constant W_j and
everything below is slow. (2) In (4.1), e_j is not small in t uniformly in j; the bound e_j ≤ δ_j with δ_j ≤ e^{−M_j}, together with the small-ball
estimate for the tail sums W_j, is what makes the total error integrable against d(log^s(1/t)).

**Proof of Corollary 1.1.** (a) If Φ_{p,q}(C) < ∞ for all C and Λ is a Λ(p)-set, then every finite F ⊂ Λ has λ_p(F) ≤ C := λ_p(Λ), so
K_q(F) ≤ Φ_{p,q}(C), and (P2) gives K_q(Λ) ≤ Φ_{p,q}(C) < ∞. Conversely, if Φ_{p,q}(C) = ∞ for some C, choose finite F_j with λ_p(F_j) ≤ C and K_q(F_j) ≥ j. The
set Λ of Theorem 1 has λ_p(Λ) ≤ C_pC < ∞ and K_q(Λ) ≥ sup_jK_q(F_j) = ∞. (b) is the same with the roles of λ and K exchanged (K_p(Λ) ≤ C_p(1+C)). The last
sentence of the corollary is the quantifier structure of N127: (i) is "(b)_p ⇒ (c)_{p−ε}" for all 2 < p < ∞ and 0 < ε < p−2, i.e. all pairs
2 < q < p, and (ii) is "(c)_p ⇒ (b)_{p−ε}" for the same pairs. ∎

## 5. Proofs of Theorems 2, 3 and Proposition 4

**Theorem 2.** (a) Let K = K_p(Λ) (> 0) and let t₀ be defined by log^s(1+1/t₀) = 2K, that is 1/t₀ = exp((2K)^{1/s})−1 with 1/s = 2/(p−2). Let f ∈ L²_Λ,
‖f‖₂ = 1. By Chebyshev's inequality μ{|f| ≤ t₀} ≤ K/log^s(1+1/t₀) = 1/2, so ‖f‖₁ ≥ t₀/2, which is the claim. (b) is immediate from (a).
(c) Suppose (H) holds and the conclusion fails for some p > 2 and C < ∞. Then for every n ≥ 1 (with q = 2+1/n and C' = n) there is Λ_n with K_p(Λ_n) ≤ C and
λ_{2+1/n}(Λ_n) > n; by (P2) there is a finite F_n ⊂ Λ_n with λ_{2+1/n}(F_n) > n, and K_p(F_n) ≤ C. Let Λ be the set of Theorem 1 built from F₁, F₂, …; by
Theorem 1(2), K_p(Λ) ≤ C_p(1+C) < ∞. By (a), Λ is a Λ(2)-set, so by (H) it is a Λ(q)-set for some q > 2, and λ_q(F_n) ≤ λ_q(Λ) =: D < ∞ for all n by
Theorem 1(1). If n ≥ 1/(q−2), then r = 2+1/n ≤ q and Hölder's inequality ‖f‖_r ≤ ‖f‖₂^{1−θ}‖f‖_q^θ (0 < θ ≤ 1) gives λ_r(F_n) ≤ λ_q(F_n)^θ ≤ λ_q(F_n) ≤ D
(note λ_q ≥ 1). For n > max(D,1/(q−2)) this contradicts λ_r(F_n) > n. ∎

**Theorem 3(a).** Let P = {a+db : 0 ≤ b ≤ N−1}, d ≥ 1, J = {b : a+db ∈ F}, |J| = m ≥ 2. The m−1 linear conditions Σ_{b∈J}c_bb^i = 0, 0 ≤ i ≤ m−2, have a
solution c ≠ 0; normalize Σ|c_b|² = 1 and put G(θ) = Σ_{b∈J}c_be^{ibθ}. Then G^{(i)}(0) = 0 for i ≤ m−2, ‖G‖_∞ ≤ m^{1/2}, and by Bernstein's inequality
‖G^{(m−1)}‖_∞ ≤ (N−1)^{m−1}m^{1/2}. Taylor's formula at 0 with integral remainder and (m−1)! ≥ ((m−1)/e)^{m−1} give, for |θ| ≤ π,
|G(θ)| ≤ m^{1/2}((N−1)|θ|)^{m−1}/(m−1)! ≤ m^{1/2}(e(N−1)|θ|/(m−1))^{m−1}. If |θ| ≤ θ₀ := (m−1)/(e²(N−1)) (≤ e^{−2} < π), then |G(θ)| ≤ m^{1/2}e^{−(m−1)}, and since
m−1 ≥ log m, log(1/|G(θ)|) ≥ (m−1)−½log m ≥ (m−1)/2. The function f(x) = e^{iax}G(dx) has spectrum in F, ‖f‖₂ = 1, and |f| has the distribution of |G| (P1). So
K_p(F) ≥ (θ₀/π)((m−1)/2)^s = (m−1)^{s+1}/(πe²2^s(N−1)), and s+1 = p/2. For the consequence apply this to F = Λ∩P (nothing to prove if |Λ∩P| ≤ 1) and use
2^{2s/p} = 2^{(p−2)/p} ≤ 2. ∎

**Theorem 3(b).** Let H = H(a;d₁,…,d_k) ⊂ F, f(x) = e^{iax}Π_i(1+e^{id_ix}) ∈ L²_F and η(θ) = log|1+e^{iθ}|. Then η ∈ L²(𝕋) with η(θ) = Σ_{n≥1}(−1)^{n−1}cos(nθ)/n,
so ∫η dμ = 0 and ∫η²dμ = Σ1/(2n²) = π²/12. Put Y_i(x) = η(d_ix), which has the distribution of η (d_i ≠ 0), and S = log|f| = ΣY_i. So ∫S dμ = 0 and
‖S‖₂ ≤ k(π²/12)^{1/2}. The coefficients of f are r(h) = #{ε : a+ε·d = h} ≥ 0 with Σ_hr(h) = 2^k and at most 2^k nonzero terms, so ‖f‖₂² = Σr(h)² ≥ 2^k
(Cauchy–Schwarz) and L := log‖f‖₂ ≥ (k/2)log 2. Let Z = log₊(‖f‖₂/|f|) = (L−S)₊. Then ∫Z ≥ ∫(L−S) = L and
∫Z² ≤ ∫(L−S)² = L²+‖S‖₂² ≤ L²(1+(π²/12)(2/log 2)²) ≤ 8L² (the bracket is 7.85). If s ≥ 1, Jensen gives ∫Z^s ≥ (∫Z)^s ≥ L^s. If 0 < s < 1, Hölder's inequality
with exponents 2−s and (2−s)/(1−s), applied to Z = Z^{s/(2−s)}Z^{(2−2s)/(2−s)}, gives ∫Z ≤ (∫Z^s)^{1/(2−s)}(∫Z²)^{(1−s)/(2−s)}, hence
∫Z^s ≥ L^{2−s}/(8L²)^{1−s} ≥ L^s/8. Since log(1+‖f‖₂/|f|) ≥ Z, K_p(F) ≥ L^s/8 ≥ ((k/2)log 2)^s/8 in both cases. The dimension bound follows. ∎
(For p = 4 the argument is exact: ∫log(‖f‖₂/|f|)dμ = L, so K_4(F) ≥ (k/2)log 2.)

**Proposition 4.** Let z_k be independent and uniform on the unit circle, A_k independent events with ℙ(A_k) = 4^{−k}, independent of (z_k), b_k = 1+2^k1_{A_k},
c_k = (𝔼b_k²)^{−1/2} and ψ_k = c_kz_kb_k. Then 𝔼b_k² = 2+2^{1−k} ∈ (2,3], so c_k² ≥ 1/3; since 𝔼z_k = 0 and 𝔼|ψ_k|² = 1, (ψ_k) is orthonormal. Let
f = Σa_kψ_k be a finite sum with Σ|a_k|² = 1. Conditionally on (A_k), |f| has the law of |Σ|a_k|c_kb_ke^{iφ_k}| with G ≥ (Σ|a_k|²c_k²)^{1/2} ≥ 3^{−1/2} (as b_k ≥ 1), so
Lemma B gives ℙ(|f| ≤ r) ≤ C₁(3^{1/2}r)^{1/4} for 0 < r ≤ 3^{−1/2}. Hence 𝔼log^s(1+1/|f|) ≤ C_s for every s > 0, and by Fatou the same holds on the closed
span. But ‖ψ_k‖_q^q ≥ c_k^q2^{kq}ℙ(A_k) ≥ 3^{−q/2}2^{k(q−2)} → ∞ for every q > 2. ∎
(The proof of Theorem 2(a) works for every subspace of L², so on this span ‖f‖₂ ≤ C‖f‖₁ does hold. By Proposition 4 the special structure of the
characters must be used for the implication (c)_p ⇒ (b)_q, q > 2.)

**Remark 6.** (a) Let E(F) = #{(a,b,c,d) ∈ F⁴ : a+b = c+d} = ‖Σ_{m∈F}e^{im·y}‖₄⁴, so λ₄(F)⁴ ≥ E(F)/|F|². In one coordinate a+b = c+d has 6 solutions in {0,1}⁴,
so E({0,1}^r) = 6^r. Let 𝒬 be the set of solutions in {0,1}^r with a,b,c,d distinct. A solution with a coincidence has {a,b} = {c,d} (if a = b then
c+d = 2a forces c = d = a; if a = c then b = d, etc.), so |𝒬| ≥ 6^r−2·4^r. Let X be the number of q ∈ 𝒬 contained in F = F_r. Then 𝔼X = |𝒬|δ⁴ ≥ ½6^rδ⁴ for large r and
Var X ≤ Σδ^{|q∪q'|} over pairs q, q' ∈ 𝒬 with q∩q' ≠ ∅ (as point sets).
* Pairs sharing exactly one point: by the symmetries m_j ↦ 1−m_j every point lies in the same number 4|𝒬|/2^r ≤ 4·3^r of q's, so there are at most
  2^r(4·3^r)² such pairs; contribution ≤ 16·18^rδ⁷.
* Pairs sharing exactly two points x ≠ y: if x, y are on the same side of the equation, the other two points c, d satisfy c+d = x+y, which has
  2^{#{i:x_i≠y_i}} solutions; if they are on opposite sides, b−d = y−x has 2^{#{i:x_i=y_i}} solutions. With at most 12 choices of positions, at most
  N_{xy} ≤ 12·2^r elements of 𝒬 contain x and y, and ΣN_{xy}² ≤ 12·2^r·ΣN_{xy} ≤ 144·12^r; contribution ≤ 144·12^rδ⁶.
* Pairs sharing three or four points: given q, at most 4·24 = 96 elements q' share at least three points with q (choose the three points and their
  positions in q'; the equation a+b = c+d determines the fourth), so there are at most 96|𝒬| ≤ 96·6^r such pairs; contribution ≤ 96·6^rδ⁴.
For r ≥ 4, |𝒬| ≥ ½6^r, and dividing by (𝔼X)² ≥ 36^rδ⁸/4 gives at most 64·2^{−r}δ^{−1} + 576·3^{−r}δ^{−2} + 384·6^{−r}δ^{−4} = 64·2^{−αr} + 576(4^{1−α}/3)^r + 384(16^{1−α}/6)^r → 0, since 1−α < 0.3. By Chebyshev,
X ≥ ½𝔼X ≥ 6^rδ⁴/4 with probability → 1, and also |F| ≤ 2δ2^r = 2·2^{αr}. Then λ₄(F)⁴ ≥ X/|F|² ≥ (6^rδ⁴/4)/(4·4^{αr}) = (1/16)(6·2^{4α−4}·2^{−2α})^r = (1/16)(3·4^α/8)^r.
(b) If a+jd ∈ {0,1}^r for three distinct integers j, then in each coordinate an affine function of j takes values in {0,1} at three points, so its slope is 0;
hence d = 0. Now let H = H(a;d₁,…,d_k) ⊂ {0,1}^r with d_i ≠ 0. In a coordinate in which two of the d_i are nonzero, a = 0 forces both to be 1 and the sum
2 occurs, and a = 1 forces both to be −1 and −1 occurs; so in every coordinate at most one d_i is nonzero. Hence the d_i have disjoint nonempty supports, H has
2^k distinct points, and there are at most (2k+2)^r such cubes (each coordinate: in no support, 2 values of a; or in the support of one d_i, 2 signs).
ℙ(H ⊂ F) = δ^{2^k}, so the expected number of cubes of dimension k in F is at most (2k+2)^rδ^{2^k} = 2^{r(log₂(2k+2)−(1−α)2^k)} → 0.
*Transfer to ℤ.* If N₁, N₂/N₁, …, N_r/N_{r−1} are large enough, then φ is injective on F, and, by equidistribution of (N₁x,…,N_rx) (argue as in (P6)) uniformly over
compact families, ‖f‖_q for f(x) = g(N₁x,…,N_rx) is close to ‖g‖_{L^q(𝕋^r)} uniformly over the unit sphere of L²_F, and so is
∫log^s(1+1/max(|f|,τ))dμ to ∫_{𝕋^r}log^s(1+1/max(|g|,τ)) for every τ > 0. By (★) (at most |F| terms, and if 0 ∈ φ(F) multiply by a character first), the parts of
∫log^s(1+1/|f|) and ∫log^s(1+1/|g|) over {|·| < τ} tend to 0 as τ → 0, uniformly over the sphere (for g by the limit argument in the proof of Lemma A(i)). ∎

## 6. How this bears on N127, and what stays open

* *Direction (ii)* had no known instance. Now: (c)_p gives Λ(2) (T2a) and Rudin's progression bound with the exponent of Λ(p) (T3a); going beyond q = 2 by
  a counterexample would produce a "true" Λ(2)-set (T2b), and the implication "(c)_p ⇒ Λ(q) for some q > 2" follows, uniformly, from a positive answer to
  the Λ(2)-set problem (T2c).
* *Finite form.* By Corollary 1.1 a counterexample to (ii) for the pair (p,q) is the same as a sequence of finite sets F_j with K_p(F_j) bounded and λ_q(F_j) → ∞;
  by Theorem 3 such sets have |F_j∩P| ≤ C|P|^{2/p} for all progressions and Hilbert cubes of bounded dimension only. A counterexample to (i) for (p,q) is a
  sequence of finite sets with λ_p(F_j) bounded and K_q(F_j) → ∞. Since a uniform bound C(E,Λ) ≤ F(μ(E)) follows from K_q(Λ) < ∞, a negative answer to the
  union question N132 would refute (i) for p = 4 and every q > 2 (this link is recorded on the N132 sheet).
* *Still open:* both directions of N127 for p, q > 2, in particular the finiteness of Φ_{p,q} and Ψ_{p,q} for every pair 2 < q < p; whether (c)_p for some
  p > 2 already implies Λ(q) for some q > 2 unconditionally.

## 7. Literature

*Read (local copies in the session, not saved in the repository).*
* W. Rudin, *Trigonometric series with gaps*, J. Math. Mech. (now Indiana Univ. Math. J.) 9 (1960), 203–227: Definition 1.5 (Λ(s)), Theorem 3.5 (Λ(q), q > 2, with
  ‖f‖_q ≤ B‖f‖₂ ⇒ at most 4B²N^{2/q} elements in every N-term progression).
* K. E. Hare, *Arithmetic properties of thin sets*, Pacific J. Math. 131 (1988), 143–155: Theorem 1.2 (Λ(p)-sets, any p > 0, contain no parallelepipeds,
  i.e. Hilbert cubes with 2^N distinct elements, of arbitrarily large dimension N) and Corollary 2.4 (progression bound N^ε with some ε < 1, for all p > 0); both
  credited for ℤ to I. M. Miheev (Anal. Math. 9 (1983), 43–55). So, via T2a, (c)_p already implies these two statements qualitatively; T3 gives the exponent
  2/p in the progression bound, a bound of the cube dimension polynomial in K_p, and cubes with repeated sums.
* S. V. Astashkin, *Λ(p)-spaces*, J. Funct. Anal. 266 (2014), 5174–5198: "the question whether any Λ(2)-set is a Λ(q)-set for some q > 2 remains still open (the
  so-called Λ(2)-set problem)"; Example 2 (independent functions |f_k| = 2^{k/2} on sets of measure 2^{−k−1}, 1 elsewhere, spanning a Λ(2)-space not embedded in
  any rearrangement-invariant space strictly inside L²). Proposition 4 is a variant with Steinhaus phases.
* J. J. F. Fournier, *Uniformizable Λ(2) sets and uniform integrability*, Colloq. Math. 51 (1987), 119–129, and H. and M. Queffélec, *Diophantine approximation and
  coboundary equations*, Graduate J. Math. (2019): "Whether there exist 'true' Λ(2)-sets is an open question". A. Bonami, B. Demange, *A survey on uncertainty
  principles related to quadratic forms* (2006): "there is no example of a Λ(2) set that is not a Λ(2+ε) for some ε > 0"; Fournier: "Every set that is known to be a
  Λ(2) set is, however, known to be a Λ(4) set too". Whether the inclusions between the classes Λ(p) are proper is a question of Rudin (1960), solved by Bourgain for
  p > 2 (Acta Math. 162 (1989), 227–245); the case p = 2 is the open Λ(2)-set problem.
* F. Nazarov, A. Nishry, M. Sodin, *Log-integrability of Rademacher Fourier series* (arXiv:1301.0529): the system ξ_ke^{2πikθ} on Ω×𝕋; not a statement about
  Λ(p)-sets, but the nearest log-integrability result found.
* [N92] F. L. Nazarov, *On the theorems of Turán, Amrein–Berthier, and Zygmund* (the source of N127) and [N93] F. L. Nazarov, *Local estimates for
  exponential polynomials …* (St. Petersburg Math. J. 5 (1994), 663–717) are used as quoted on the project's sheets (not re-read in this session).
* The sheets N127, N128, N129, N132, N133 and the notes of `targets/zygmund-exponent/` (for the statements of [N93] and of Mandelbrojt's theorem).

*Searched, 21 December 2026.* Web searches: "Λ(p) sets … parallelepipeds Miheev", "Nazarov Kislyakov conjecture Λ(p) log-integrability", "Mahler measure versus
L² norm, spectrum in a Λ(p)/Sidon set", "Λ(2)-set problem open", "logarithmic integral, small values, spectrum, Λ(p)/Sidon set", "uniform lower bound of
|{|f|>t}|, spectrum, logarithmic integrability, Λ(2)". arXiv API: lacunary + log-integrability, Λ(p)-sets, Zygmund + lacunary + uniqueness, Sidon sets + logarithm.
OpenAlex: the source [N92] has one recorded citing work; full-text search was rate-limited. No statement of T1, C1.1, T2b–c or T3b was found.

*Verdicts and credit.*
* T1/C1.1: NEW AS FAR AS WE CAN TELL. Gluing finite sets along sparse sequences is a standard device for Λ(p)-sets (the Λ(p)-half alone also follows from
  Littlewood–Paley theory); the log-integrability half (transfer to independent blocks with Nazarov's Turán lemma, Steinhaus small balls) and the finite form of
  N127 are new.
* T2a: elementary (Chebyshev), not found stated; T2b–c: NEW AS FAR AS WE CAN TELL.
* T3a: KNOWN IN SUBSTANCE: K_p(Λ) < ∞ gives ‖f‖₂² ≤ exp(C|J|^{−2/(p−2)})∫_J|f|² for all arcs J, and with α = 2/p this is condition (c) of Mandelbrojt's
  theorem quoted on the sheet, whose condition (a) is the bound for intervals; dilations give progressions. The proof here (a zero of maximal order) is direct and
  explicit; the coordinator suggested it. T3b: NEW AS FAR AS WE CAN TELL in this form (qualitatively, for distinct sums, a consequence of T2a and Miheev/Hare).
* P4: new as stated, a variant of Astashkin's Example 2. R6: NEW AS FAR AS WE CAN TELL (the ingredients, additive energy and random subsets of the cube, are
  standard).

## 8. Steps an auditor should attack hardest

1. Lemma A(ii): uniformity in (v,g,w,t) for all t ∈ (0,∞) after scaling; the choice of R before n and m; that Lemma A holds for each fixed value w = W_j.
2. The telescoping (4.2): the last block is replaced first; at step j the later blocks are the constant W_j, and v+e^{im_jx}g_j(n_jx) uses only blocks ≤ j.
3. Case 2 in the proof of Theorem 1(2): A_j < t^{1/2}, the tail sum W_j carries almost all of the L² norm and its small-ball bound is used at the scale t^{1/4}.
4. Lemma C(b): the averaging argument (if G² < r, more than half of the weight sits on small |h_i(y_i)|) and the change of variables in (3.1).
5. Lemma B, Case 2, and the bound (P4)(ii) for u ≥ 1.
6. Remark 6(a): the count of pairs sharing two points and the second-moment exponents.
7. Theorem 2(c): the choice of q_n = 2+1/n and the use of Theorem 1 with the no-loss bound K_p(Λ) ≤ C_p(1+C).

## 9. Proposed sheet text (LaTeX, for `problems/N127-*/problem.tex`)

Replace the line `\textbf{Our progress:}` by `\textbf{Our progress:} Partial (finite form of the conjecture, link with the $\Lambda(2)$-set problem, arithmetic
necessary conditions); see the last section.` and the section "Our progress" by:

```latex
\section{Our progress}
[status line to be set after the audits] --- partial result; the conjecture remains open.

\begin{quote}
\textbf{Notation.} $s=(p-2)/2$; $\lambda_p(F)$ is the best constant in $\|f\|_p\le\lambda\|f\|_2$ for $\mathrm{spec}\,f\subset F$, so $\Lambda$ is a
$\Lambda(p)$-set iff $\lambda_p(\Lambda)<\infty$; a Hilbert cube of dimension $k$ is a set $\{a+\sum_{i\le k}\varepsilon_id_i:\varepsilon\in\{0,1\}^k\}$ with
nonzero integers $d_i$.
\begin{itemize}
\item[(1)] \emph{Finite form.} For $p,q>2$: (b)$_p$ $\Rightarrow$ (c)$_q$ holds for every $\Lambda\subset\Z$ if and only if
$\sup\{K_q(F):F\subset\Z\text{ finite},\ \lambda_p(F)\le C\}<\infty$ for every $C$; and (c)$_p$ $\Rightarrow$ (b)$_q$ holds for every $\Lambda$ if and only if
$\sup\{\lambda_q(F):F\text{ finite},\ K_p(F)\le C\}<\infty$ for every $C$. So both directions of the conjecture are equivalent to their uniform versions for
finite sets.
\item[(2)] \emph{Direction (ii) and the $\Lambda(2)$-set problem.} If $K_p(\Lambda)<\infty$ for some $p>2$, then $\Lambda$ is a $\Lambda(2)$-set:
$\|f\|_2\le2(\exp((2K_p(\Lambda))^{2/(p-2)})-1)\|f\|_1$ for $\mathrm{spec}\,f\subset\Lambda$. Hence a set with (c)$_p$ that is not a $\Lambda(q)$-set for any $q>2$
would be a $\Lambda(2)$-set that is not $\Lambda(q)$ for any $q>2$, i.e.\ a negative answer to the open $\Lambda(2)$-set problem \cite{Ast}. Conversely, if every
$\Lambda(2)$-set is a $\Lambda(q)$-set for some $q>2$, then for all $p>2$ and $C$ there are $q>2$ and $C'$ with $\lambda_q(\Lambda)\le C'$ whenever
$K_p(\Lambda)\le C$.
\item[(3)] \emph{Arithmetic necessary conditions.} For every $p>2$ and every finite arithmetic progression $P$,
$|\Lambda\cap P|\le1+2(\pi e^2K_p(\Lambda)|P|)^{2/p}$ (the exponent of Rudin's necessary condition for $\Lambda(p)$-sets \cite[Theorem~3.5]{Rud}), and
$\Lambda$ contains no Hilbert cube of dimension larger than $\frac2{\log2}(8K_p(\Lambda))^{2/(p-2)}$.
\item[(4)] \emph{General orthonormal systems.} There is an orthonormal system whose span satisfies the analogue of (c)$_p$ for every $p$, but no inequality
$\|f\|_q\le C\|f\|_2$ with $q>2$; so (c) $\Rightarrow$ (b) must use the structure of the characters.
\item[(5)] \emph{A test family for direction (ii).} For $\log_4(8/3)<\alpha<1$ let $F_r$ be a random subset of $\{0,1\}^r$ of about $2^{\alpha r}$ points, regarded
as a set of integers through $m\mapsto\sum_jm_jN_j$ with $N_j$ growing fast. With probability tending to $1$, $\lambda_4(F_r)\to\infty$ exponentially, while
all conclusions of (3) hold for $F_r$ for every $p$ with constants independent of $r$. By (1), if $K_p(F_r)$ stays bounded with positive probability for some
$p>4$, then direction (ii) is false; if direction (ii) is true, $K_p(F_r)$ must tend to $\infty$ for every $p>4$.
\end{itemize}
\end{quote}
\emph{Proof in brief.} (1) Given finite sets $F_j$, take $\Lambda=\bigcup_j(m_j+n_jF_j)$ with $n_1,m_1,n_2,m_2,\dots$ growing very fast. Replacing the blocks one
after another, the last first, by independent copies $e^{i\varphi_j}g_j(y_j)$ changes the distribution function of $|f|$ by a controlled amount: the errors are
estimated with Nazarov's form of Tur\'an's lemma \cite[Theorem~1.4]{N93} and compactness, and the independent model is handled by a small-ball estimate for sums
$\sum c_je^{i\varphi_j}$ (small values) and by Khintchine's inequality (large values). Hence $K_p(\Lambda)\le C_p(1+\sup_jK_p(F_j))$ and
$\lambda_p(\Lambda)\le C_p\sup_j\lambda_p(F_j)$ for all $p>2$ at once. (2) By Chebyshev's inequality $|f|\ge t_0(p,K_p(\Lambda))$ on a set of measure $\ge\frac12$; the
converse part applies (1) to finite sets with $K_p\le C$ and $\lambda_{2+1/n}\to\infty$. (3) A function with spectrum in $\Lambda\cap P$ and a zero of order
$|\Lambda\cap P|-1$; and $\prod_i(1+e^{id_ix})$, whose logarithm has mean zero while its $L^2$ norm is at least $2^{k/2}$. (4) Independent functions
$z_k(1+2^k\mathbf 1_{A_k})$ with $\mathbf P(A_k)=4^{-k}$ and independent uniform unimodular $z_k$ (a variant of \cite[Example~2]{Ast}).

(5) A second-moment computation for the additive energy of $F_r$, and a union bound over the at most $(2k+2)^r$ Hilbert cubes of dimension $k$ in $\{0,1\}^r$.

\emph{Credit.} The progression bound in (3) is known in substance: $K_p(\Lambda)<\infty$ implies condition (c) of Mandelbrojt's theorem (quoted above) with
$\alpha=2/p$, and dilations pass from intervals to progressions. That $\Lambda(p)$-sets, $p>0$, contain no large parallelepipeds is due to Miheev \cite{Mih} ($\Z$) and
Hare \cite{Hare}. Gluing finite sets is a standard device for $\Lambda(p)$-sets. (1), the second half of (2), the cube bound in (3) and (5) are new as far as we can tell.

\noindent\emph{Still open:} both directions for $p,q>2$; whether (c)$_p$ for some $p>2$ implies $\Lambda(q)$ for some $q>2$ unconditionally.

% (coordinator: add the project's disclosure sentence here, as required by targets/ROLES.md)

% bibliography entries
\bibitem{Rud} W.~Rudin, \emph{Trigonometric series with gaps}, J.\ Math.\ Mech.\ \textbf{9} (1960), 203--227.
\bibitem{Mih} I.~M.~Miheev, \emph{Trigonometric series with gaps}, Anal.\ Math.\ \textbf{9} (1983), 43--55.
\bibitem{Hare} K.~E.~Hare, \emph{Arithmetic properties of thin sets}, Pacific J.\ Math.\ \textbf{131} (1988), 143--155.
\bibitem{Ast} S.~V.~Astashkin, \emph{$\Lambda(p)$-spaces}, J.\ Funct.\ Anal.\ \textbf{266} (2014), 5174--5198.
```
