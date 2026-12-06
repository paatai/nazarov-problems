# Constructor A — lpp-weights (P121-Q2)

Status: written incrementally. Section 0 states what is claimed; later sections contain the proofs.

## 0. Summary of claims (tags as in ROLES.md)
- **Prop B (necessity of an exponential upper tail)** [proved, §2]: if E|ω_0| < ∞ and E e^{tω_0^+} = ∞ for all t > 0, then
  (T1) and (T2) of NOTE §2 fail (unique maximal path with probability e^{−o(n)} along a subsequence).
- **Lemma L1 (chain bound for sparse sites)** [proved, §1].
- **Theorem A (sufficiency)**: purely atomic non-degenerate law with E e^{t|ω_0|} < ∞ ⇒ (T1), (T2). Proof plan: §3 (many turns),
  §4 (general final surgery lemma L3), §5 (Case T1: top of support not an atom), §6 (Case T2: top of support an atom), §7 ((T1) from (T2)).
  Tags are given in §8 once the sections are written.

Notation. d ≥ 2; ν = law of ω_0; Θ = set of atoms, p_θ = ν({θ}); ν(Θ) = 1. For x ∈ ℤ_+^d, n = ‖x‖, a directed path from 0 to x
is π = (π_0, …, π_n) with π_0 = 0, π_n = x, π_{k+1} − π_k ∈ {e_1,…,e_d}; hence ‖π_k‖ = k ("level k") and ‖π_i − π_j‖ = |i − j|.
Λ_N := {z ∈ ℤ_+^d : ‖z‖ ≤ N}; |Λ_N| = C(N+d, d) ≤ (N+1)^d. z ≤ z' means coordinatewise. H(s) = −s ln s − (1−s) ln(1−s);
C(N,k) ≤ e^{N H(k/N)}, Σ_{k ≤ sN} C(N,k) ≤ e^{N H(s)} for s ≤ 1/2, C(N,k) ≥ (N/k)^k. c_d := e^{2+1/d}/d.

## 1. Lemma L1 (chain bound) [proved]
A *chain* of length k in Λ_N is z_1 < z_2 < … < z_k in Λ_N with z_{i+1} − z_i ∈ ℤ_+^d ∖ {0}. The sites of any directed path
contained in Λ_N, listed in path order, form a chain.

**Lemma L1.** Let (ξ_z)_{z∈ℤ^d} be independent {0,1}-valued with P(ξ_z = 1) ≤ q, and M_N := max{k : ∃ chain z_1<…<z_k in Λ_N
with ξ_{z_i} = 1 ∀i}. (a) If 0 < s ≤ 1/(2d) and q ≤ (s/c_d)^d, then P(M_N ≥ sN) ≤ e^{−sN} for every N ≥ 1.
(b) E M_N ≤ (C_d + 2) q^{1/d} (N+1) for every N ≥ 1, with C_d := max(c_d, q_d'^{−1/d}), q_d' := min((2d c_d)^{−d}, 2^{−3d}e^{−1}).
In particular every directed path in Λ_N has at most M_N sites with ξ = 1.

*Proof.* Counting. Map a chain to (v_1,…,v_k), v_1 = z_1, v_i = z_i − z_{i−1}; this is injective and Σ_i ‖v_i‖ = ‖z_k‖ ≤ N.
With a_m := #{v ∈ ℤ_+^d : ‖v‖ = m} = C(m+d−1, d−1) and Σ_m a_m x^m = (1−x)^{−d}, for every x ∈ (0,1)
  #chains of length k ≤ Σ_{m_1+…+m_k ≤ N} Π a_{m_i} ≤ x^{−N} Π_{i=1}^k Σ_m a_m x^m = x^{−N}(1−x)^{−dk},
using 1{Σm_i ≤ N} ≤ x^{Σ m_i − N}. A chain has k distinct sites, so by independence and a union bound
  P(M_N ≥ k) ≤ q^k x^{−N} (1−x)^{−dk}.                                                   (1.1)
(a) Let k = ⌈sN⌉ (so N ≤ k/s) and x = 1 − ds ∈ [1/2, 1). Since −ln(1−u) ≤ u/(1−u) ≤ 2u for u ∈ [0,1/2],
−N ln x ≤ 2dsN ≤ 2dk, so ln P(M_N ≥ k) ≤ k[ln q + 2d − d ln(ds)] = k ln(q e^{2d}(ds)^{−d}) ≤ −k ≤ −sN, because
q ≤ (s/c_d)^d = (ds)^d e^{−2d−1}.
(b) First let q ≤ q_d'. Put s_q := c_d q^{1/d} ≤ 1/(2d). For integers k with s_q ≤ k/N ≤ 1/(2d), (a) with s = k/N gives
P(M_N ≥ k) ≤ e^{−k}. For k/N > 1/(2d), (1.1) with x = 1/2 and N < 2dk gives P(M_N ≥ k) ≤ q^k 2^{2dk} 2^{dk} = (2^{3d} q)^k ≤ e^{−k}.
Hence E M_N = Σ_{k≥1} P(M_N ≥ k) ≤ ⌈s_q N⌉ + Σ_{k≥1} e^{−k} ≤ c_d q^{1/d} N + 2. If q > q_d', then trivially
E M_N ≤ N+1 ≤ (q/q_d')^{1/d}(N+1) (a chain in Λ_N has ≤ N+1 sites, its levels being distinct). So E M_N ≤ B + 2 with
B := C_d q^{1/d}(N+1). Also E M_N ≤ E #{z ∈ Λ_N : ξ_z = 1} ≤ A := q(N+1)^d. Hence
E M_N ≤ min(A, B+2) ≤ B + min(A, 2) ≤ B + 2A^{1/d} = (C_d + 2) q^{1/d}(N+1), using min(1, A) ≤ A^{1/d}. ∎

**Corollary L1' (greedy functional, layer cake).** Let ω_z i.i.d. with I := ∫_0^∞ P(ω_0^+ > s)^{1/d} ds < ∞, and let
G_N := max over directed paths π ⊂ Λ_N of Σ_{z∈π} ω_z^+. Then E G_N ≤ (N+1)[1 + 2(C_d + 2) I].
*Proof.* ω^+ ≤ 1 + Σ_{k≥0} 2^k 1{ω^+ > 2^k} (if 2^K < ω^+ ≤ 2^{K+1} the right side is 2^{K+1}). Apply L1(b) to
ξ^{(k)}_z = 1{ω_z^+ > 2^k}, q_k = P(ω_0^+ > 2^k): E G_N ≤ (N+1) + Σ_k 2^k E M_N^{(k)} ≤ (N+1)[1 + (C_d+2)Σ_k 2^k q_k^{1/d}],
and 2^{k−1} q_k^{1/d} ≤ ∫_{2^{k−1}}^{2^k} P(ω^+ > s)^{1/d} ds, so Σ_k 2^k q_k^{1/d} ≤ 2I. ∎
(This is the easy half of the linear-growth theory of greedy lattice paths/animals, cf. Cox–Gandolfi–Griffin–Kesten 1993,
Martin 2002; for directed paths the chain bound gives it directly, so no citation is needed.)

## 2. Proposition B (an exponential upper tail is necessary) [proved]
**Proposition B.** Let ν be any law on ℝ (atomic or not) with E|ω_0| < ∞ and E e^{tω_0^+} = ∞ for every t > 0. Then:
(i) for every δ > 0 there are infinitely many n with P(|Π^{(n)}_max| = 1) ≥ e^{−δn};
(ii) for every β ∈ (0, 1 − 1/d) and δ > 0 there are x ∈ C_β with ‖x‖ arbitrarily large and P(|Π^{(x)}_max| = 1) ≥ e^{−δ‖x‖}.
Hence (T1) and (T2) fail for every δ > 0. (Example: Θ = ℕ, P(ω_0 = k) ∝ e^{−√k}; all polynomial moments are finite.)

*Proof of (ii).* Let n be large, x ∈ ℤ_+^d with ‖x‖ = n, all x_i ≥ 1 and |x_i − n/d| ≤ 1 (then x ∈ C_β for n large, as
β < 1 − 1/d). Corners c_j := x_1e_1 + … + x_je_j (1 ≤ j ≤ d−1), C := {c_1,…,c_{d−1}}, and L the staircase path that goes
x_1 steps e_1, then x_2 steps e_2, …, then x_d steps e_d. A directed path from c_{j−1} to c_j (c_0 = 0, c_d = x) is unique
(the two points differ by x_j e_j), so **L is the only directed path from 0 to x through all of C.** Put
  A := max_{π: 0→x} Σ_{z∈π∖C} ω_z^+ + Σ_{z∈L∖C} ω_z^−,
a function of (ω_z)_{z∉C} only, A ≥ 0. On {ω_c > A ∀c ∈ C}, for every path π ≠ L from 0 to x some corner is missed, so
  W_L − W_π = Σ_{c∈C∖π} ω_c + W_{L∖C} − W_{π∖C} > A − Σ_{L∖C} ω^− − Σ_{π∖C} ω^+ ≥ 0
(all ω_c > A ≥ 0, C∖π ≠ ∅). So L is the unique maximal path and, by independence, for every a ≥ 0
  P(|Π^{(x)}_max| = 1) ≥ P(A ≤ a) · P(ω_0 > a)^{d−1}.                                       (2.1)
Paths from 0 to x lie in Λ_n, so A ≤ G_n + Σ_{L} ω^−.
*Case I < ∞* (I as in L1'). E A ≤ (n+1)C_1 with C_1 := 1 + 2(C_d+2)I + E ω_0^−, so P(A ≤ 2C_1(n+1)) ≥ 1/2 (Markov).
Since E e^{tω^+} = ∞ for all t > 0, for every c > 0 the bound P(ω_0 > s) ≤ e^{−cs} fails for arbitrarily large s
(otherwise E e^{tω^+} < ∞ for t < c). Pick s_k → ∞, c_k → 0 with P(ω_0 > s_k) ≥ e^{−c_k s_k} and set n_k := ⌊s_k/(2C_1)⌋ − 1.
Then 2C_1(n_k+1) ≤ s_k < 2C_1(n_k+2), and (2.1) gives P(|Π^{(x_k)}_max| = 1) ≥ ½ e^{−(d−1)c_k 2C_1(n_k+2)} = e^{−o(n_k)}.
*Case I = ∞.* Crudely A ≤ Σ_{z∈Λ_n} ω_z^+ + Σ_L ω^−, so E A ≤ (n+1)^d E|ω_0| =: (n+1)^d C_2 and P(A ≤ 2C_2(n+1)^d) ≥ 1/2.
If P(ω_0^+ > s) ≤ e^{−cs^{1/d}} for all large s with some c > 0, then I < ∞; hence there are s_k → ∞, c_k → 0 with
P(ω_0 > s_k) ≥ e^{−c_k s_k^{1/d}}. With n_k + 1 := ⌊(s_k/2C_2)^{1/d}⌋, (2.1) gives
P(|Π^{(x_k)}_max| = 1) ≥ ½ exp(−(d−1)c_k (2C_2)^{1/d}(n_k+2)) = e^{−o(n_k)}.
In both cases, for any δ > 0, P(|Π^{(x_k)}_max| ≤ 2^{δn_k}) ≥ e^{−o(n_k)} > e^{−δ n_k} for large k.
*Proof of (i).* Same with c := (n−1)e_1 and L the straight path of length n from 0 to c: a path of length n from 0 contains c
iff it ends at c iff it equals L. With A := max_π Σ_{π∖{c}} ω^+ + Σ_{L∖{c}} ω^− (max over paths of length n from 0), on
{ω_c > A} we get W_L − W_π ≥ ω_c − Σ_{L∖c} ω^− − Σ_π ω^+ > 0 for π ≠ L, so P(|Π^{(n)}_max| = 1) ≥ P(A ≤ a) P(ω_0 > a), and the
two cases above apply verbatim (exponent 1 instead of d − 1). ∎

*Remarks.* (1) The obstruction is a single large weight: (T1)/(T2) force P(ω_0 > Cn) ≤ e^{−δ'n}, i.e. an exponential upper
tail. With E e^{tω_0^+} < ∞ the same construction only shows δ ≲ t·const, consistent with Theorem A. (2) The authors'
"mild moment assumptions" must therefore refer to a weaker conclusion (e.g. probability → 1, NOTE sub-question D) or to
exponential moments.
