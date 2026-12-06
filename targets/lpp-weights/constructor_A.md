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

## 3. Many turns under exponential moments (DKNPS Prop 3, Prop 4, Cor 5) [proved]
Standing assumption from here on: ν purely atomic, non-degenerate, E e^{t_0|ω_0|} < ∞ for some t_0 > 0.

*Chernoff bound (standard).* If X_1,…,X_N are independent, each distributed as ω_0 or as max(ω_0, ω_0') (ω_0' an independent
copy; E e^{t_0|max(ω_0,ω_0')|} ≤ 2E e^{t_0|ω_0|}), then for every τ > 0 there is c(τ) > 0 with
P(Σ(X_i − EX_i) ≥ τN) ≤ e^{−c(τ)N} and P(Σ(X_i − EX_i) ≤ −τN) ≤ e^{−c(τ)N}. (Proof: e^u ≤ 1 + u + ½u²e^{|u|} gives
E e^{λ(X−EX)} ≤ 1 + Cλ² for |λ| ≤ t_0/4, C = C(t_0, E e^{t_0|ω_0|}); then Markov with λ = min(τ/2C, t_0/4).)

**Prop 3'.** For every β > 0 there are μ > Eω_0 and c > 0 such that P(W^{(x)}_max < μ‖x‖) ≤ e^{−c‖x‖} for x ∈ C_β, ‖x‖ large.
*Proof.* n = ‖x‖, β' = min(β, 1/d). Let x_{i_0} = max_i x_i ∈ [n/d, (1−β)n] and r = n − x_{i_0} ≥ βn, ℓ = min(x_{i_0}, r) ≥ β'n.
Let π° be the path whose first 2ℓ steps alternate e_{i_0} and steps ≠ e_{i_0} (any admissible order), followed by the remaining
steps. Then π°_1,…,π°_{2ℓ−1} are turns; let S° be every other one of them, |S°| ≥ β'n/2 − 1, at pairwise index distance ≥ 2.
Replacing any subset of the y ∈ S° by y* gives a directed path from 0 to x (each π°_{i±1} adjacent to a modified site is
unmodified). Hence W^{(x)}_max ≥ Y := Σ_{y∈S°} max(ω_y, ω_{y*}) + Σ_{z∈π°∖S°} ω_z. The sites involved are distinct (y* ∉ π°,
and distinct y lie on distinct levels), so Y is a sum of n+1 independent terms and EY = (n+1)Eω_0 + |S°|Δ with
Δ := E max(ω_0,ω_0') − Eω_0 = ½E|ω_0 − ω_0'| > 0. With μ := Eω_0 + β'Δ/8 we get EY − μn ≥ β'Δn/4 for n large, and the
Chernoff lower-tail bound gives P(Y < μn) ≤ e^{−cn}. ∎

**Prop 4'.** For every μ > Eω_0 there is κ ∈ (0, ½] with P(∃ path π: 0 → x with < κ‖x‖ turns and W_π ≥ μ‖x‖) ≤ e^{−κ‖x‖}
for all x ∈ ℤ_+^d with ‖x‖ large.
*Proof.* For a fixed path, W_π is a sum of n+1 i.i.d. copies of ω_0, so P(W_π ≥ μn) ≤ e^{−c'n} (Chernoff upper tail, n large).
A path with j turns is determined by its first step and the j (position, new direction) pairs: at most d(d−1)^j C(n−1, j)
paths. So the number of paths with < κn turns is ≤ d (d−1)^{κn} e^{nH(κ)}; choose κ ≤ ½ with κ ln(d−1) + H(κ) ≤ c'/2 and
κ ≤ c'/4 and take a union bound. ∎

**Cor 5'.** For every β > 0 there is κ = κ(β) > 0 with P(∃ π ∈ Π^{(x)}_max : |turn_π| < κ‖x‖) ≤ e^{−κ‖x‖} for x ∈ C_β,
‖x‖ large. (Combine Prop 3' and Prop 4'; κ := ½ min(c, κ_0).) ∎

## 4. The general final surgery (replaces DKNPS Claim 2) [proved]
### 4.1 Tools from DKNPS that do not use finiteness of Θ
All events below depend on ω restricted to the finite set V_x := {z : dist_1(z, [0,x]) ≤ R+3}, [0,x] := {z : 0 ≤ z ≤ x};
the configuration space Θ^{V_x} is countable and P(ω) = Π_z ν({ω_z}) > 0. DKNPS Lemma 6 (multi-valued map principle) is a
statement about a discrete probability space and its proof (a rearrangement of nonnegative countable sums) holds verbatim:
*if 𝒮: ℰ → 𝔓(ℱ), T: {(ω,F): F ∈ 𝒮(ω)} → ℰ' satisfy P(ω') ≥ ε P(ω ∈ ℰ: F ∈ 𝒮(ω), T(ω,F) = ω') for all ω' ∈ ℰ', F ∈ ℱ,
then P(ℰ) ≤ max_{ω'}|𝒯(ω')| · P(ℰ') / (ε min_{ω∈ℰ}|𝒮(ω)|), 𝒯(ω') := {F : ∃ω ∈ ℰ, F ∈ 𝒮(ω), T(ω,F) = ω'}.*
DKNPS Def 7 (local map) and Lemma 8 (*if T is local, |Π^{(x)}_max(ω)| ≤ 2^{δn} and |S| ≤ δn for all ω ∈ ℰ and (π,S) ∈ 𝒮(ω),
then |𝒯(ω')| ≤ 2^{5δn}*) also use no property of Θ: the proof only uses (a) every maximal path of ω' is obtained from a maximal
path of ω^0 by switching y → y* at some y ∈ S^0 (from item 2 of locality: replace each {y*}-excursion by y; the other
excursions have the same ω^0-weight as the corresponding piece of π^0), and (b) a maximal path with k bifurcations yields
≥ 2^{⌈k/2⌉} maximal paths (switch independently at bifurcations on levels of equal parity). Locality (Def 7): for every
ω' = T(ω,π,S): (1) π ∈ Π_max(ω') and the bifurcations of π in ω' are S ∪ (a subset of the bifurcations of π in ω);
(2) for every π' ∈ Π_max(ω') and every excursion π'(z_0,z_1) (z_0,z_1 ∈ π, π'(z_0,z_1) ∩ π = ∅) either
W_{π'(z_0,z_1)} = W_{π(z_0,z_1)} (weights in ω) or π'(z_0,z_1) = {y*} for some y ∈ S.

Two geometric facts used repeatedly: (G-a) if z is a turn of π and w ∈ π∖{z}, then ‖w − z‖ = ‖w − z*‖ (w ≥ succ(z) ≥ z, z*
or w ≤ pred(z) ≤ z, z*). (G-b) If z_0 ∈ π, y is a turn of π and σ is a directed path from z_0 to y*, every site u ≠ z_0 of σ
satisfies z_0 < u ≤ y*, hence ‖u − y‖ ≤ ‖y* − u‖ + ‖y* − y‖ = (‖y*‖ − ‖u‖) + 2 ≤ (‖y‖ − ‖z_0‖) + 1. Symmetrically, every site
u ≠ z_1 of a directed path from y* to z_1 ∈ π satisfies ‖u − y‖ ≤ (‖z_1‖ − ‖y‖) + 1.

### 4.2 Statement
Fix atoms a < b (p_a, p_b > 0), a real D_0 ≥ 0 and an integer R ≥ 1; p_min := min(p_a, p_b), L := 2R + 5.
For π ∈ Π^{(x)}_max (n = ‖x‖) a turn y = π_k is **good** if
- (g1) R + 3 ≤ k ≤ n − R − 3;
- (g2) ω_y ≤ b and ω_y − ω_{y*} ≤ D_0;
- (g3) Σ_{i=k−R}^{k−1} (b − ω_{π_i})^+ > D_0 and Σ_{i=k+1}^{k+R} (b − ω_{π_i})^+ > D_0.

**Lemma L3.** For every δ_3 > 0 there is δ_4 = δ_4(δ_3, R, d, p_min) > 0 such that for all x ∈ ℤ_+^d with ‖x‖ large,
  P(|Π^{(x)}_max| ≤ 2^{δ_4‖x‖} and some π ∈ Π^{(x)}_max has ≥ δ_3‖x‖ good turns) ≤ e^{−δ_4‖x‖}.

### 4.3 Proof
Let δ > 0 (fixed below), n = ‖x‖, k_n := ⌊δn⌋. Apply Lemma 6 with
- ℰ := {|Π^{(x)}_max| ≤ 2^{δn}} ∩ {some maximal path has ≥ δ_3 n good turns}, ℰ' := everything;
- 𝒮(ω) := {(π,S) : π ∈ Π^{(x)}_max(ω), S ⊂ good turns of π, |S| = k_n, ‖y − y'‖ ≥ L for distinct y, y' ∈ S};
- T(ω,π,S) =: ω', with boxes B(y) := {z : ‖z − y‖ ≤ R+2} (pairwise disjoint since ‖y − y'‖ ≥ 2R+5):
  ω'_z = b for z ∈ {y, y*}; ω'_z = max(ω_z, b) for z ∈ (π ∩ B(y)) ∖ {y}; ω'_z = min(ω_z, a) for z ∈ B(y) ∖ (π ∪ {y*});
  ω'_z = ω_z for z ∉ ∪_{y∈S} B(y).
(y* ∈ B(y) as ‖y* − y‖ = 2; π ∩ B(y) = {π_{k−R−2},…,π_{k+R+2}} if y = π_k.)

*Monotonicity.* (F1) ω'_z ≤ ω_z for z ∉ π ∪ {y* : y ∈ S}. (F2) ω'_z ≥ ω_z for z ∈ π (for z = y ∈ S use ω_y ≤ b from (g2)).

**Claim L3.1. T is local.** Let ω' = T(ω,π,S), π' ∈ Π_max(ω'), and π'(z_0,z_1) an excursion of π' off π.
*(i) No y* in the excursion.* By (F1), maximality of π in ω (π[z_0,z_1] is maximal between z_0 and z_1) and (F2):
W'_{π'(z_0,z_1)} ≤ W_{π'(z_0,z_1)} ≤ W_{π(z_0,z_1)} ≤ W'_{π(z_0,z_1)}. If the middle inequality were strict, replacing π'(z_0,z_1)
by π(z_0,z_1) would strictly increase the ω'-weight of π'; so W_{π'(z_0,z_1)} = W_{π(z_0,z_1)} and W'_{π'(z_0,z_1)} ≤ W'_{π(z_0,z_1)}.
*(ii) Some y* in the excursion.* Let y_0* be the first such site on π', y_0 = π_k, u_0 = π_{k−1}, v_0 = π_{k+1}.
Since z_0 < y_0* coordinatewise, ‖z_0‖ < ‖y_0‖, so z_0 = π_{k−j} for some j ≥ 1. Suppose j ≥ 2. Let π'' be π' with π'(z_0, y_0*)
replaced by π(z_0, y_0) = (π_{k−j+1},…,π_{k−1}); this is a directed path because u_0 → y_0* is a unit step
(y_0* − u_0 = v_0 − y_0). Both replaced pieces have j − 1 sites. We show W'_{π(z_0,y_0)} > W'_{π'(z_0,y_0*)}, contradicting
maximality of π'.
- If j ≤ R+1: by (G-b) every site of π'(z_0,y_0*) is within distance j+1 ≤ R+2 of y_0, is off π, is not y_0*, and is not
  y* for y ∈ S∖{y_0} (those lie in B(y), disjoint from B(y_0)); so its ω'-weight is ≤ a. The sites of π(z_0,y_0) are π-sites of
  B(y_0)∖{y_0}, with ω'-weight ≥ b. Hence W'_{π(z_0,y_0)} − W'_{π'(z_0,y_0*)} ≥ (j−1)(b−a) > 0.
- If j ≥ R+2: π(z_0,y_0) contains the window π_{k−R},…,π_{k−1}. The path π'[z_0,y_0*] followed by v_0 goes from z_0 to v_0
  (y_0* → v_0 is a unit step), so maximality of π in ω gives W_{π'(z_0,y_0*)} + ω_{y_0*} ≤ W_{π(z_0,y_0)} + ω_{y_0}. The sites of
  π'(z_0,y_0*) satisfy (F1) (off π, and no y* before y_0*). Therefore
  W'_{π'(z_0,y_0*)} ≤ W_{π'(z_0,y_0*)} ≤ W_{π(z_0,y_0)} + (ω_{y_0} − ω_{y_0*}) ≤ W_{π(z_0,y_0)} + D_0 (g2),
  while, by (F2) and since the window sites lie in B(y_0)∩π∖{y_0} where ω' − ω = (b − ω)^+,
  W'_{π(z_0,y_0)} − W_{π(z_0,y_0)} ≥ Σ_{i=k−R}^{k−1}(b − ω_{π_i})^+ > D_0 (g3).
So j = 1, i.e. z_0 = u_0. Symmetrically (paths from y_1* to z_1, the after-window, and the path u_1 → π'[y_1*, z_1]) the
excursion ends at z_1 = v_1, where y_1* is the last y*-site of the excursion.
Finally y_0 = y_1. Otherwise take two consecutive y*-sites y_2*, y_3* on the excursion (y_2 = π_{k_2}, y_3 = π_{k_3},
k_3 − k_2 ≥ L). Replace π'(y_2*, y_3*) by π(y_2,y_3) = π[π_{k_2+1}, π_{k_3−1}] (unit steps y_2* → π_{k_2+1}, π_{k_3−1} → y_3*).
The path π_{k_2−1} → π'[y_2*,y_3*] → π_{k_3+1} and maximality of π give W_{π'(y_2*,y_3*)} ≤ W_{π(y_2,y_3)} + (ω_{y_2} − ω_{y_2*})
+ (ω_{y_3} − ω_{y_3*}) ≤ W_{π(y_2,y_3)} + 2D_0; (F1) gives W' ≤ W on π'(y_2*,y_3*); and π(y_2,y_3) contains the disjoint windows
after y_2 and before y_3, so W'_{π(y_2,y_3)} > W_{π(y_2,y_3)} + 2D_0. Contradiction again.
Hence the excursion goes from u_0 to v_0 through y_0*; as ‖v_0‖ − ‖u_0‖ = 2 it equals {y_0*}, and its ω'-weight is
b = ω'_{y_0}.
*Conclusion.* Every excursion of any π' ∈ Π_max(ω') has ω'-weight ≤ that of the corresponding piece of π, so W'_π ≥ W'_{π'}
and π ∈ Π_max(ω'); and item (2) of locality holds. For item (1): every y ∈ S is a bifurcation of π in ω' (ω'_y = ω'_{y*} = b).
Let z ∉ S be a turn of π. If z ∉ ∪B(y) then, by (G-a), z* ∉ ∪B(y) and nothing changed at z, z*. If z ∈ B(y)∖{y}, then by (G-a)
z* ∈ B(y); z* ∉ π, and z* ≠ y'* for all y' ∈ S (z* is on level ‖z‖ ≠ ‖y‖, and other y'* lie in other boxes), so
ω'_{z*} = min(ω_{z*}, a) ≤ a < b ≤ ω'_z. Hence the bifurcations of π in ω' are S ∪ (bifurcations of π in ω not touched). ∎

*Cost.* Fix ω' and F = (π,S). Any ω with T(ω,F) = ω' agrees with ω' off ∪B(y), and at z ∈ ∪B(y) the value ω_z lies in a set
A_z with ν(A_z) ≤ ν({ω'_z})/p_min: for z ∈ {y,y*}, ω'_z = b and ν(A_z) ≤ 1; for π-sites, ω'_z = b allows ω_z ≤ b (ν ≤ 1)
and ω'_z > b forces ω_z = ω'_z; for off-π sites, ω'_z = a allows ω_z ≥ a and ω'_z < a forces ω_z = ω'_z. Since
|∪B(y)| ≤ k_n(2R+5)^d, condition (6) of Lemma 6 holds with ε := p_min^{(2R+5)^d k_n}.
*Counting.* For ω ∈ ℰ, take π with ≥ δ_3 n good turns and keep every L-th of them (in path order); this gives
≥ δ_3n/L good turns at pairwise distance ≥ L (distance along a directed path = index difference), so
|𝒮(ω)| ≥ C(⌈δ_3n/L⌉, k_n) ≥ (δ_3/(Lδ))^{k_n}. By Claim L3.1 and DKNPS Lemma 8, |𝒯(ω')| ≤ 2^{5δn} ≤ 32·2^{5k_n}.
*Conclusion.* Lemma 6 with P(ℰ') ≤ 1 gives P(ℰ) ≤ 32 [32 p_min^{−(2R+5)^d} Lδ/δ_3]^{k_n}. With
δ = δ_4 := δ_3 p_min^{(2R+5)^d}/(32e²L) the bracket equals e^{−2}, so P(ℰ) ≤ 32e^{2}e^{−2δn} ≤ e^{−δn} for n large. ∎
