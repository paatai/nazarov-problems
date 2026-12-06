# Constructor A — lpp-weights (P121-Q2)

Status: first pass complete (all sections written). Nothing here is audited yet.

## 0. Summary of claims (tags as in ROLES.md)
- **Theorem A (sufficiency)** [proved, pending audit; §3–§7]: if the law of ω_0 is purely atomic (countable Θ), non-degenerate,
  and E e^{t|ω_0|} < ∞ for some t > 0, then DKNPS Theorems 1 and 2 hold: (T1) P(|Π^{(n)}_max| ≤ 2^{δn}) ≤ e^{−δn} and
  (T2) P(|Π^{(x)}_max| ≤ 2^{δ‖x‖}) ≤ e^{−δ‖x‖} for x ∈ C_β. Covers every bounded countable Θ.
- **Prop B (necessity of an exponential upper tail)** [proved, §2]: if E|ω_0| < ∞ and E e^{tω_0^+} = ∞ for all t > 0, then
  (T1) and (T2) fail (unique maximal path with probability e^{−o(n)} along a subsequence). So "mild moment assumptions" cannot
  be polynomial moments at the exponential rate.
- **Lemma L1 (chain bound for sparse sites)** [proved, §1]; **Lemma L3 (general final surgery)** [proved, §4].
- Mechanism: split by the top of the support. Case T1 (sup Θ not an atom, e.g. any Θ unbounded above): choose atoms a < b so
  high that {ω > a} is sparse; then the local surgery (π-sites ↦ max(ω,b), other sites in the box ↦ min(ω,a), y, y* ↦ b) works
  at a positive density of turns, and DKNPS Lemmas 9, 10, 12 are not needed. Case T2 (max Θ an atom): DKNPS Lemmas 9, 10, 12
  adapted; the gap assumption in their Lemma 10 is replaced by the chain bound for near-maximal atoms.
- Lower tail: turns with ω_{y*} < −K are sparse (chain bound), which bounds ω_y − ω_{y*} by a constant D_0. The lower exponential
  moment is used only in Prop 3' (§10: main remaining gap).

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
|∪B(y)| ≤ k_n(2R+5)^d, condition (2.6) of Lemma 6 holds with ε := p_min^{(2R+5)^d k_n}.
*Counting.* For ω ∈ ℰ, take π with ≥ δ_3 n good turns and keep every L-th of them (in path order); this gives
≥ δ_3n/L good turns at pairwise distance ≥ L (distance along a directed path = index difference), so
|𝒮(ω)| ≥ C(⌈δ_3n/L⌉, k_n) ≥ (δ_3/(Lδ))^{k_n}. By Claim L3.1 and DKNPS Lemma 8, |𝒯(ω')| ≤ 2^{5δn} ≤ 32·2^{5k_n}.
*Conclusion.* Lemma 6 with P(ℰ') ≤ 1 gives P(ℰ) ≤ 32 [32 p_min^{−(2R+5)^d} Lδ/δ_3]^{k_n}. With
δ = δ_4 := δ_3 p_min^{(2R+5)^d}/(32e²L) the bracket equals e^{−2}, so P(ℰ) ≤ 32e^{2}e^{−2δn} ≤ e^{−δn} for n large. ∎

## 5. Case T1: the top of the support s* := sup Θ ∈ (−∞, +∞] is not an atom [proved]
Then atoms accumulate at s* from below and P(ω_0 > a) → P(ω_0 ≥ s*) = 0 as a ↑ s*.

**Lemma L4 (good turns are abundant).** Fix β > 0, κ = κ(β) from Cor 5', ε := min(κ/20, 1/(4d)). Choose K ≥ 0 with
P(ω_0 < −K) ≤ (ε/2c_d)^d; then s* > −K (otherwise ν would have an atom at s* = −K). Choose a_0 ∈ [−K, s*) with
P(ω_0 > a_0) ≤ (ε/c_d)^d, an atom a ∈ (a_0, s*), and an atom b ∈ (a, s*). Put D_0 := a + K ≥ 0,
m := ⌊D_0/(b−a)⌋ + 1 (so m(b−a) > D_0), R := 2m, and define good turns by §4.2 with these a, b, D_0, R. Then for x ∈ C_β,
‖x‖ = n large: P(∃ π ∈ Π^{(x)}_max with < κn/2 good turns) ≤ e^{−κn} + e^{−εn} + e^{−εn/2}.

*Proof.* G_1 := {every maximal path has ≥ κn turns}: P(G_1^c) ≤ e^{−κn} (Cor 5').
G_2 := {every directed path 0 → x has ≤ εn sites with ω > a}: paths from 0 to x lie in Λ_n, so L1(a) with ξ_z = 1{ω_z > a},
q ≤ (ε/c_d)^d, s = ε ≤ 1/(2d) gives P(G_2^c) ≤ e^{−εn}.
G_3 := {every directed path π: 0 → x has ≤ εn turns y with ω_{y*} < −K}: if π has more than εn such turns, more than εn/2 of
them lie on levels of one parity; for two of them y, y' (y' later) we have ‖y'‖ − ‖y‖ ≥ 2 and y* < succ(y) ≤ pred(y') < y'*, so
their y*'s form a chain in Λ_n of sites with ω < −K; L1(a) with s = ε/2, q ≤ (ε/2c_d)^d gives P(G_3^c) ≤ e^{−εn/2}.
On G_1 ∩ G_2 ∩ G_3 fix π ∈ Π^{(x)}_max and A := {i : ω_{π_i} > a}, |A| ≤ εn. Among its ≥ κn turns discard
(1) those with ω_y > a (≤ εn), (2) those with ω_{y*} < −K (≤ εn), (3) those violating (g1) (≤ 2R+6),
(4) those at index k with |A ∩ [k−R, k−1]| > R − m = m: since each i ∈ A lies in ≤ R such windows, there are
≤ R|A|/m = 2|A| ≤ 2εn of them, and (5) likewise ≤ 2εn for the after-windows.
A remaining turn has ω_y ≤ a < b, ω_y − ω_{y*} ≤ a + K = D_0 (g2), and each window contains ≥ m indices with ω ≤ a, each
contributing (b − ω)^+ ≥ b − a, so each window sum is ≥ m(b−a) > D_0 (g3). So there are ≥ κn − 6εn − 2R − 6 ≥ κn/2 good
turns for n large. ∎

**Theorem A-T1.** In Case T1 (and under the standing assumption of §3), (T2) holds. *Proof.* Given β, take a, b, D_0, R
from L4, δ_3 := κ/2, δ_4 from L3, δ := ½ min(δ_4, ε/4). Then P(|Π^{(x)}_max| ≤ 2^{δn}) ≤ [L3] e^{−δ_4n} + [L4]
(e^{−κn} + e^{−εn} + e^{−εn/2}) ≤ 4e^{−2δn} ≤ e^{−δn} for n large. ∎
*Remark.* Case T1 contains every law unbounded above (e.g. geometric, Poisson) and bounded laws whose supremum is not an
atom. In this case the "saturated" regime of DKNPS (Lemmas 9, 10, 12) disappears: one can always pick the level a so high
that sites above a are a sparse, greedy-path-controlled set, while an atom b > a still exists.

## 6. Case T2: s* = max Θ is an atom [proved]
Adding a constant to all weights does not change Π_max (all competing paths have the same number of sites), so assume
max Θ = 1; p_1 := ν({1}) ∈ (0,1). Fix an atom a < 1. All three lemmas below are DKNPS Lemmas 9, 10, 12 with the uses of
finiteness removed.

**Lemma 9' (all weights maximal).** For every β > 0 there is δ_1 > 0 such that for x ∈ C_β, ‖x‖ = n large,
P(∃ path 0 → x all of whose weights equal 1, and |Π^{(x)}_max| ≤ 2^{δ_1n}) ≤ e^{−δ_1n}.
*Proof.* κ = κ(β) (Cor 5'), k_n := ⌊δn⌋, ε_1 := p_1(p_a/(p_a+p_1))^{2d−2}, δ := κε_1/(64e²). Lemma 6 with
ℰ := {∃ all-1 path} ∩ {|Π_max| ≤ 2^{δn}} ∩ {all maximal paths have ≥ κn turns}, ℰ' := everything,
𝒮(ω) := {(π,S): π ∈ Π_max, S ⊂ turn_π, |S| = k_n, pairwise distance ≥ 2}, and T(ω,π,S) =: ω' given by ω'_{y*} := 1 (y ∈ S);
for z ∈ shield(y) := {w ∉ π : ‖w − y*‖ = 1}: ω'_z := a if ω_z = 1 and ω'_z := ω_z if ω_z < 1; ω' := ω elsewhere.
Consistency: shield(y') lies on levels ‖y'‖ ± 1, so it never contains y* (y ∈ S), by the separation; shields lie off π and
y* ∉ π, so π is unchanged and is an all-1 path of ω'. As ω' ≤ 1, Π_max(ω') = {all-1 paths of ω'}.
*Locality.* (1) π ∈ Π_max(ω'). If z ∉ S is a turn with ω'_z = ω'_{z*} (= 1): z* ≠ y* for y ∈ S (levels), and z* is not in a
shield (shield sites have ω' < 1), so ω'_{z*} = ω_{z*}: z was already a bifurcation. (2) Let π' ∈ Π_max(ω') (an all-1 path of
ω') and π'(z_0,z_1) an excursion. As π(z_0,z_1) is all-1 in ω and ω ≤ 1, W_{π'(z_0,z_1)} ≤ W_{π(z_0,z_1)}. If equality fails, the
excursion has a site u with ω_u < 1 = ω'_u; the only increased sites are the y*, so u = y* for some y ∈ S. The neighbours of u
on π' have ω' = 1, while the neighbours of y* off π form shield(y) where ω' < 1; so both neighbours of u on π' lie on π, i.e.
they are z_0 and z_1 and π'(z_0,z_1) = {y*}.
*Cost.* For y*: ω'_{y*} = 1 from any value (ratio p_1); for a shield site with ω'_z = a the preimage is {a, 1} (ratio
p_a/(p_a+p_1)); other shield values are unchanged. |shield(y)| ≤ 2d−2 (y* has 2d neighbours, two of them pred(y), succ(y) ∈ π).
So ε := ε_1^{k_n}. *Counting.* Every other turn of a maximal path gives ≥ κn/2 turns at pairwise distance ≥ 2, so
|𝒮(ω)| ≥ (κ/(2δ))^{k_n}; DKNPS Lemma 8 gives |𝒯(ω')| ≤ 2^{5δn} ≤ 32·2^{5k_n}. Hence
P(ℰ) ≤ 32[64δ/(κε_1)]^{k_n} = 32e^{−2k_n} ≤ e^{−δn}, and with Cor 5', P(all-1 path, |Π| ≤ 2^{δn}) ≤ e^{−δn} + e^{−κn}.
Take δ_1 := δ/2. ∎

**Lemma 10' (near-maximal weight; no gap assumption).** Write W̃^{(x)}_max := W^{(x)}_max − ω_x (the n sites other than x).
There are δ_2 > 0 and n_0 such that for every x ∈ ℤ_+^d with ‖x‖ = n ≥ n_0,
P(W̃^{(x)}_max ≥ (1−δ_2)n and |Π^{(x)}_max| ≤ 2^{δ_2n}) ≤ e^{−δ_2n}.
*Constants.* η_0 ∈ (0,1) with ρ_0 := P(ω_0 > 1 − η_0) < 1 (possible: P(ω_0 > 1−η) ↓ p_1 < 1); λ := ln(1/ρ_0).
β_* ∈ (0, ½] with H(β_*) + β_* ln(d−1) ≤ λ/4; δ_1 := δ_1(β_*) (Lemma 9'). s_0 ∈ (0,½] with H(s_0) + s_0 ln(1/p_1) ≤ δ_1/4;
s_1 := min(s_0/2, 1/(2d)); η ∈ (0, η_0] with q'(η) := P(1−η < ω_0 < 1) ≤ (s_1/c_d)^d (possible: q'(η) ↓ 0).
δ > 0 with δ ≤ min(ηs_0/4, δ_1/4, η_0/4) and H(δ/η_0) ≤ λ/4. Finally δ_2 := min(δ, s_1/2, λ/16, δ_1/4).
*(i) x ∉ C_{β_*}.* Then some x_i > (1−β_*)n, so a path from 0 to x has < β_*n steps ≠ e_i and there are at most
e^{n(H(β_*) + β_* ln(d−1))} paths. For a fixed path π, with π̃ := π∖{x}: W_{π̃} ≥ (1−δ)n forces Σ_{π̃}(1−ω) ≤ δn, hence at most
δn/η_0 sites of π̃ with ω ≤ 1 − η_0, hence at least n − δn/η_0 sites with ω > 1 − η_0; probability ≤ e^{nH(δ/η_0)}ρ_0^{n(1−δ/η_0)}.
Union bound: P(W̃ ≥ (1−δ)n) ≤ exp(n[λ/4 + λ/4 − 3λ/4]) = e^{−λn/4}.
*(ii) x ∈ C_{β_*}.* Let H_η := {every directed path 0 → x has ≤ s_1n sites with ω ∈ (1−η, 1)}; P(H_η^c) ≤ e^{−s_1n} by L1(a).
Apply Lemma 6 with ℰ := {W̃ ≥ (1−δ)n} ∩ {|Π_max| ≤ 2^{δn}} ∩ H_η, ℰ' := {∃ all-1 path} ∩ {|Π_max| ≤ 2^{δn}},
𝒮(ω) := {(π,S): π ∈ Π_max(ω), S = {z ∈ π : ω_z < 1}}, T(ω,π,S) := ω with all weights in S set to 1.
- For maximal π, W_{π̃} = W̃_max ≥ (1−δ)n, so |S| ≤ δn/η + s_1n + 1 ≤ s_0n (n large): sites of π̃ with ω ≤ 1−η number
  ≤ δn/η ≤ s_0n/4, sites with ω ∈ (1−η,1) number ≤ s_1n ≤ s_0n/2 on H_η, plus possibly x.
- ω' ∈ ℰ': for any path π'', W'_{π''} = W_{π''} + Σ_{z∈S∩π''}(1−ω_z) ≤ W_max + Σ_{z∈S}(1−ω_z) = W'_π, with equality iff
  π'' ∈ Π_max(ω) and S ⊂ π''. So Π_max(ω') = {π'' ∈ Π_max(ω): S ⊂ π''} has ≤ 2^{δn} elements, and π is all-1 in ω'.
- Cost: preimages differ from ω' only on S, where ω' = 1 (prob. p_1) and ω ∈ Θ∖{1}; ε := p_1^{s_0n}.
- |𝒮(ω)| ≥ 1; |𝒯(ω')| ≤ |Π_max(ω')| · #{S ⊂ π, |S| ≤ s_0n} ≤ 2^{δn} e^{(n+1)H(s_0)}.
- P(ℰ') ≤ e^{−δ_1n} by Lemma 9' (x ∈ C_{β_*}, δ ≤ δ_1).
Hence P(ℰ) ≤ 2^{δn}e^{(n+1)H(s_0)} p_1^{−s_0n} e^{−δ_1n} ≤ e·exp(n[δ_1/4 + δ_1/4 − δ_1]) = e^{1−δ_1n/2}, and
P(W̃ ≥ (1−δ)n, |Π| ≤ 2^{δn}) ≤ e^{1−δ_1n/2} + e^{−s_1n}. Together with (i), and since the event shrinks when δ is replaced by
δ_2 ≤ δ, the claim follows for n large. ∎ (The only change from DKNPS: their bound |S| ≤ δn/c + 1 used the gap c between
max Θ and the second largest atom; here the near-maximal sites are controlled by the chain bound, at no cost in the rate.)

**Lemma 12' (abundant good turns).** For every β > 0 there are K ≥ 0, R ≥ 1, δ_3 > 0 such that, with b := 1, D_0 := 1 + K
and good turns as in §4.2 (a the fixed atom < 1), for x ∈ C_β, ‖x‖ = n large:
P(|Π^{(x)}_max| ≤ 2^{δ_3n} and some π ∈ Π^{(x)}_max has < δ_3n good turns) ≤ e^{−δ_3n}.
Note (g2) here reads ω_{y*} ≥ ω_y − 1 − K, implied by ω_{y*} ≥ −K; and (g3) reads Σ_{window}(1 − ω) > D_0.
*Constants.* κ = κ(β) (Cor 5'); δ_2, n_0 (Lemma 10'); ε := min(κ/8, 1/(4d)); K with P(ω_0 < −K) ≤ (ε/2c_d)^d; D_0 := 1 + K;
r an integer ≥ max(D_0/δ_2, n_0) with 2(r+1)^{d−1}e^{−δ_2rκ/4} ≤ e^{−1}; R := 2r;
δ_3 := min(κ/8, δ_2κ/32, 1/(4r), ε/4).
*Slab event.* m := ⌊n/r⌋; slab j (1 ≤ j ≤ m) := levels [(j−1)r, jr−1]. 𝒳 := {(x_0,…,x_m): x_0 = 0, x_j − x_{j−1} ∈ ℤ_+^d,
‖x_j − x_{j−1}‖ = r}, |𝒳| ≤ (r+1)^{(d−1)m}. For such y, y' let A(y,y') := {|Π^{(y→y')}_max| ≤ 2^{δ_2r}} ∩
{max_{σ: y→y'} W_{σ∖{y'}} ≥ r − D_0}; it depends only on weights on levels [‖y‖, ‖y'‖−1] (neither Π^{(y→y')}_max nor
W_{σ∖{y'}} depends on ω_{y'}), and P(A(y,y')) ≤ e^{−δ_2r} by translation invariance and Lemma 10' (r − D_0 ≥ (1−δ_2)r).
ℰ_slab := ∪_{(x_j)∈𝒳} ∪_{J⊂[m], |J|>κm/4} ∩_{j∈J} A(x_{j−1},x_j). For fixed (x_j), J the events are independent (disjoint
levels), so P(ℰ_slab) ≤ |𝒳| 2^m e^{−δ_2rκm/4} ≤ e^{−m}.
*Deterministic part.* Let G_1 (≥ κn turns on every maximal path) and G_3 (as in L4, with this ε, K) hold, ℰ_slab fail and
|Π^{(x)}_max| ≤ 2^{δ_3n}. Fix π ∈ Π_max, x_j := π_{jr}. Call slab j saturated if Σ_{i=(j−1)r}^{jr−1}(1 − ω_{π_i}) ≤ D_0.
Since π[x_{j−1},x_j] is maximal between its endpoints, a saturated slab with |Π^{(x_{j−1}→x_j)}| ≤ 2^{δ_2r} realises
A(x_{j−1},x_j); as ℰ_slab fails there are ≤ κm/4 of them. Concatenating maximal pieces gives
|Π^{(x)}_max| ≥ Π_j |Π^{(x_{j−1}→x_j)}|, so at most δ_3n/(δ_2r) ≤ 2δ_3m/δ_2 ≤ κm/16 slabs have > 2^{δ_2r} maximal pieces.
So at most 5κm/16 slabs are saturated. A turn π_k in slab j, 2 ≤ j ≤ m−1, with slabs j±1 unsaturated satisfies (g3), because
{k−R,…,k−1} ⊃ slab j−1 and {k+1,…,k+R} ⊃ slab j+1 (R = 2r) and all terms 1 − ω are ≥ 0. Discarding turns in slabs adjacent to
saturated ones (≤ 2r·5κm/16 ≤ 5κn/8), in slabs 1, m and beyond level mr (≤ 3r), violating (g1) (≤ 4r+6), or with
ω_{y*} < −K (≤ εn ≤ κn/8), leaves ≥ κn/4 − 7r − 6 ≥ δ_3n good turns for n large.
Hence the probability in the lemma is ≤ e^{−⌊n/r⌋} + e^{−κn} + e^{−εn/2} ≤ e^{−δ_3n} for n large. ∎

**Theorem A-T2.** In Case T2, (T2) holds. *Proof.* Given β: K, R, δ_3 from Lemma 12'; δ_4 from L3 (atoms a < b = 1,
D_0 = 1 + K, this R, this δ_3); δ := min(δ_3, δ_4). Then P(|Π^{(x)}_max| ≤ 2^{δn}) ≤ P(|Π| ≤ 2^{δn}, some maximal path has
≥ δ_3n good turns) + P(|Π| ≤ 2^{δ_3n}, some maximal path has < δ_3n good turns) ≤ e^{−δ_4n} + e^{−δ_3n} ≤ 2e^{−δn}, so (T2)
holds with δ/2 for n large. ∎

## 7. (T1) from (T2) (DKNPS §2.2) [proved]
Take μ, c from Prop 3' with β = 1/3, κ := κ(μ) from Prop 4', β := κ/4, and δ' := δ(β) from (T2). If x ∉ C_β then some
x_i > (1−β)‖x‖, a path from 0 to x has < β‖x‖ steps ≠ e_i, and each turn is adjacent to such a step, so every path from 0 to
x has < 2β‖x‖ < κ‖x‖ turns. Let n be large and x_n ∈ C_{1/3} with ‖x_n‖ = n−1 (e.g. (⌈(n−1)/2⌉, ⌊(n−1)/2⌋, 0, …)).
If |Π^{(n)}_max| ≤ 2^{δn} with δ ≤ δ'/2, then one of the following holds:
(a) W^{(n)}_max < μ(n−1); (b) some x ∉ C_β with ‖x‖ = n−1 has W^{(x)}_max ≥ μ‖x‖; (c) some x ∈ C_β with ‖x‖ = n−1 has
|Π^{(x)}_max| ≤ 2^{δ'‖x‖}. Indeed, if (a) fails, the endpoint x of any π ∈ Π^{(n)}_max has W^{(x)}_max = W^{(n)}_max ≥ μ‖x‖ and
Π^{(x)}_max ⊂ Π^{(n)}_max. Now P(a) ≤ P(W^{(x_n)}_max < μ‖x_n‖) ≤ e^{−c(n−1)}; P(b) ≤ n^{d−1}e^{−κ(n−1)} by Prop 4' (all paths to
such x have < κ‖x‖ turns); P(c) ≤ n^{d−1}e^{−δ'(n−1)} by (T2). So (T1) holds with δ := min(c, κ, δ')/4. ∎

**Theorem A (assembled).** If ν is purely atomic, non-degenerate and E e^{t|ω_0|} < ∞ for some t > 0, then (T1) and (T2)
hold. *Proof.* Case T1: Theorem A-T1; Case T2: Theorem A-T2; (T1) from (T2): §7. ∎

## 8. Claims ledger (constructor A, first pass)
| Claim | Where | Tag |
|---|---|---|
| L1 chain bound (a) tail, (b) expectation; L1' greedy functional | §1 | [proved] |
| Prop B: E|ω_0| < ∞ and no exponential upper moment ⇒ (T1), (T2) fail | §2 | [proved] |
| Prop 3', Prop 4', Cor 5' under two-sided exponential moments | §3 | [proved] (standard Chernoff) |
| L3 general final surgery (monotone maps; locality; e^{−δn} bound) | §4 | [proved] (uses DKNPS Lemmas 6, 8, re-checked to be Θ-free) |
| L4 + Theorem A-T1 (top of support not an atom) | §5 | [proved] |
| Lemmas 9', 10', 12' + Theorem A-T2 (top of support an atom; no gap needed) | §6 | [proved] |
| (T1) from (T2) | §7 | [proved] |
| Theorem A (countable Θ, two-sided exponential moments) | §7 | [proved, pending audit] |
| Lower exponential moment necessary? | §10 | open (NOTE sub-question C); smallest missing lemma stated; local segment route [failed] |
| Polynomial moments, conclusion without rate | — | open (NOTE sub-question D) |
| Numerics (d = 2) consistent with Theorem A | §9 | [numerical] |

## 9. Numerics (evidence only) [numerical]
`code_A/count_paths.py`: d = 2, x = (n/2, n/2), exact integer weights (ties exact), dynamic programming for the number C of
maximal point-to-point paths, B independent samples (one core); outputs `code_A/out_small.txt` (n ≤ 40, B = 4000) and
`code_A/out_large.txt` (n ≥ 80, B = 2000). Laws: `bern` = {0,1} fair (DKNPS setting); `geom` = P(ω = k) = 2^{−k−1}
(Case T1, unbounded); `nonatomic_sup` = P(ω = 1 − 2^{−k}) = 2^{−k}, k ≥ 1 (Case T1, bounded, sup not an atom; scaled by 2^{50},
k truncated at 50); `poly3` = P(ω ≥ k) = (k+1)^{−3} (no exponential moment, regime of Prop B).

| law | n | E[log₂C]/n | P(C = 1) | P(log₂C ≤ 0.05n) |
|---|---|---|---|---|
| geom | 40 / 80 / 160 / 320 | 0.1057 / 0.1006 / 0.0960 / 0.0946 | 0.02675 / 0 / 0 / 0 | 0.1855 / 0.0930 / 0.0395 / 0.0040 |
| nonatomic_sup | 40 / 80 / 160 / 320 | 0.0812 / 0.0752 / 0.0715 / 0.0685 | 0.0485 / 0.0035 / 0.0005 / 0 | 0.3345 / 0.2555 / 0.1580 / 0.1005 |
| bern | 40 / 80 / 160 / 320 | 0.2507 / 0.2457 / 0.2388 / 0.2342 | 0.00025 / 0 / 0 / 0 | 0.0045 / 0.0005 / 0 / 0 |
| poly3 | 10 / 20 / 40 | 0.3618 / 0.3137 / 0.2864 | 0.0953 / 0.0250 / 0.0015 | 0.0953 / 0.0458 / 0.0065 |

Reading: E[log₂C]/n decreases slowly and seems to level off at a positive value (≈ 0.09 for `geom`, ≈ 0.065 for
`nonatomic_sup`), and the lower tail at the fixed level 0.05 decreases with n, consistent with Theorem A; for
`nonatomic_sup` the level 0.05 is close to the mean, hence the slower decay. Prop B is not testable at these sizes: its
lower bound for `poly3` (d = 2) is P(A ≤ a)·P(ω_0 > a) with a ≥ 2n, i.e. below (2n+1)^{−3} ≈ 1.5·10^{−5} already at n = 20,
far below what B ≤ 4000 samples resolve; the observed fast decay of P(C = 1) for `poly3` at n ≤ 40 does not contradict it.

## 10. Remaining gaps, and what an auditor should attack
**Main remaining gap (sub-question C, lower tail).** The lower exponential moment is used only in Prop 3' (lower-tail Chernoff
bound for Y), hence in Cor 5'. Everything else needs only: purely atomic law, E e^{tω_0^+} < ∞, and P(ω_0 < −K) → 0 (automatic).
Smallest missing lemma: *Cor 5' (every maximal path to x ∈ C_β has ≥ κ‖x‖ turns, with probability ≥ 1 − e^{−κ‖x‖}) under
E e^{tω_0^+} < ∞ and E ω_0^− < ∞ only.* Absolute statements like Prop 3' are false then (ω_0 and the sites at level 1 can be very
negative with polynomial probability), so a relative comparison is needed. A purely local comparison along straight segments
(the ℓ parallel shifted detours of a straight run of length ℓ ending at a turn) only gives a persistence probability ≈ ℓ^{−1/2}
per segment, i.e. a rate (ln ℓ)/(2ℓ) per unit length, which does not beat the entropy κ ln(1/κ) of paths with κn turns
(ℓ ≈ 1/κ): this route fails as stated.
**Sub-question D** (polynomial moments, no rate) is untouched; Prop B shows only that the rate must then be slower than
P(ω_0 > Cn)^{d−1}.

**Audit checklist (the points most likely to hide an error).**
1. Claim L3.1 (ii): the two sub-cases j ≤ R+1 (box argument, needs (G-b) with radius R+2) and j ≥ R+2 (window argument);
   the multi-y* case; the use of (F1) for excursion sites that lie in other boxes.
2. DKNPS Lemma 8 is applied as a black box; check that its proof uses only Def 7 (no property of Θ) — sketched in §4.1.
3. Lemma 10' (ii): |S| ≤ s_0 n uses H_η (chain bound for near-maximal atoms); the event ℰ is intersected with H_η and
   P(H_η^c) is added back.
4. Lemma 12': the slab events must be measurable w.r.t. disjoint level sets (endpoint weights excluded via W̃).
5. Case T1 parameter order: κ → ε → K → a_0, a → b → D_0 → m → R → δ_4; none depends on n or on later choices.
6. Prop B: (2.1) needs A to be independent of the corner weights (A uses only sites off C).

