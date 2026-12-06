# Constructor A — saw-maximal-paths (P121-Q1)

Status: first pass, written incrementally. Nothing here is audited.

## 0. Summary (updated at the end)
(see §9)

## 1. Setting and notation
d ≥ 2; (ω_x)_{x∈ℤ^d} i.i.d. with law ν supported on a finite set Θ, non-degenerate. WLOG min Θ = 0, max Θ = 1 (adding a constant
or scaling by a positive factor does not change any set of maximal paths, since all competitors have n+1 sites). p_θ := ν({θ}),
p_min := min_θ p_θ > 0, c_Θ := 1 − max(Θ∖{1}) > 0 (gap below the top).
SAW_n: self-avoiding nearest-neighbour paths π = (π_0,…,π_n), π_0 = 0 (n steps, n+1 distinct sites). W_π := Σ_{i=0}^n ω_{π_i},
M_n := max_{SAW_n} W, Π_max = Π^{(n)}_max := {π ∈ SAW_n : W_π = M_n}. We identify π with its site set when convenient.
Turn: π_k, 0 < k < n, with π_{k+1} − π_k ≠ π_k − π_{k−1} (then the two steps are orthogonal, since a SAW never reverses);
y* := π_{k−1} + π_{k+1} − π_k, the fourth corner of the unit square spanned by π_{k−1}, π_k, π_{k+1}.
Free turn: y* ∉ π. Closed turn: y* ∈ π. Switch at a free turn y = π_k: π^{y} := π with π_k replaced by y* (a SAW in SAW_n).
For π ∈ Π_max and y free: W_{π^y} = W_π − ω_y + ω_{y*} ≤ W_π, so ω_y ≥ ω_{y*}; y is a *bifurcation* of π if ω_y = ω_{y*}.
H(s) := −s ln s − (1−s) ln(1−s); Σ_{j ≤ sN} C(N,j) ≤ e^{N H(s)} for s ≤ 1/2; C(N,k) ≥ (N/k)^k.
Hoeffding: if X_1,…,X_N are independent with values in [0,1], then P(Σ(X_i − EX_i) ≥ t) ≤ e^{−2t²/N} and the same for ≤ −t.

## 2. Parts of DKNPS that transfer to SAWs [proved]

### 2.1 Maximal SAWs have many turns (DKNPS Prop 3, Prop 4, Cor 5)
**Prop S1.** Let Δ := E max(ω_0, ω_0') − Eω_0 > 0 (ω_0' an independent copy) and μ := Eω_0 + Δ/8. Then for n ≥ 8,
P(M_n < μn) ≤ exp(−Δ²n/16).

*Proof.* Let π° ∈ SAW_n be the staircase alternating e_1, e_2 (π°_{2i} = i(e_1+e_2), π°_{2i+1} = π°_{2i} + e_1). It is directed, so
‖π°_k‖_1 = k, and every π°_k with 0 < k < n is a turn. Let S° := {π°_k : k odd, 0 < k < n}, |S°| ≥ (n−2)/2. For y = π°_k, y* lies on
level k and differs from π°_k, so y* ∉ π° (a directed path has one site per level); distinct y ∈ S° have distinct y* (distinct
levels), and elements of S° have index gaps ≥ 2. Hence for every T ⊂ S° the path obtained by switching all y ∈ T is in SAW_n
(each switched site keeps its unswitched neighbours π°_{k±1}, which are adjacent to y*; all sites distinct). Choosing T :=
{y ∈ S° : ω_{y*} > ω_y} gives M_n ≥ Y := Σ_{y∈S°} max(ω_y, ω_{y*}) + Σ_{z∈π°∖S°} ω_z. The n+1 summands involve distinct sites, so
they are independent with values in [0,1], and EY = (n+1)Eω_0 + |S°|Δ ≥ nEω_0 + (n−2)Δ/2. For n ≥ 8, EY − μn ≥ (3n/8 − 1)Δ ≥ nΔ/4,
so by Hoeffding P(Y < μn) ≤ exp(−2(nΔ/4)²/(n+1)) ≤ exp(−Δ²n/16) (using n²/(n+1) ≥ n/2). ∎

**Prop S2.** For every μ > Eω_0 there is κ ∈ (0, ½] such that for all large n,
P(∃ π ∈ SAW_n with fewer than κn turns and W_π ≥ μn) ≤ e^{−κn}.

*Proof.* Fix π ∈ SAW_n. W_π is a sum of n+1 i.i.d. copies of ω_0 ∈ [0,1]. For n ≥ 2/(μ − Eω_0), μn − (n+1)Eω_0 ≥ (μ − Eω_0)n/2,
so Hoeffding gives P(W_π ≥ μn) ≤ exp(−2((μ−Eω_0)n/2)²/(n+1)) ≤ e^{−c'n}, c' := (μ − Eω_0)²/4. A SAW with exactly j turns is
determined by its first step (2d choices), the set of turn indices (C(n−1, j) choices) and the new direction at each turn
(at most 2d − 2 choices: neither the current direction nor its reverse). Hence #{π ∈ SAW_n : < κn turns} ≤
2d (2d−2)^{κn} Σ_{j<κn} C(n−1, j) ≤ 2d exp(n[κ ln(2d−2) + H(κ)]) for κ ≤ ½. Choose κ ≤ min(½, c'/4) with
κ ln(2d−2) + H(κ) ≤ c'/2; the union bound gives ≤ 2d e^{−c'n/2} ≤ e^{−κn} for n large. ∎

**Cor S3 (many turns).** There is κ_0 > 0 such that for all large n,
P(∃ π ∈ Π^{(n)}_max with fewer than κ_0 n turns) ≤ e^{−κ_0 n}.
*Proof.* With μ from S1 and κ = κ(μ) from S2, the event is contained in {M_n < μn} ∪ {∃π with < κn turns, W_π ≥ μn}; take
κ_0 := ½ min(Δ²/16, κ). ∎

### 2.2 Bifurcations produce exponentially many maximal SAWs (replaces "2^{k/2}" in DKNPS Lemma 8)
**Lemma S4.** Let π ∈ SAW_n and let B be a set of free turns of π. There is B' ⊂ B with |B'| ≥ |B|/(2d+1) such that for every
T ⊂ B' the path π^T (switch every y ∈ T) belongs to SAW_n. Consequently, if π ∈ Π_max has k bifurcations, then
|Π_max| ≥ 2^{⌈k/(2d+1)⌉}; equivalently, |Π_max| ≤ 2^{δn} implies that every maximal SAW has at most (2d+1)δn bifurcations.

*Proof.* Conflict graph on B: y = π_k ~ y' = π_{k'} if |k − k'| = 1 or y* = y'*. Fix y = π_k. At most 2 elements of B have index
k ± 1. If y'* = y* =: w, then π_{k'−1}, π_{k'+1} are π-neighbours of w; list the π-neighbours of w (at most 2d sites) by increasing
index m_1 < … < m_r; then k' − 1 and k' + 1 are two of the m_i, at index distance 2, so k' − 1 = m_i, k'+1 = m_{i+1} for some i,
giving at most r − 1 ≤ 2d − 1 values of k', one of which is k. So the degree is ≤ 2 + (2d − 2) = 2d; a greedy colouring uses
≤ 2d + 1 colours and the largest colour class B' has |B'| ≥ |B|/(2d+1). For T ⊂ B': each switched site π_k is replaced by y*,
whose neighbours π_{k±1} are not switched (index gaps ≥ 2), so consecutive sites stay adjacent; the unswitched sites are distinct
sites of π, the y* (y ∈ T) are not on π (free) and pairwise distinct. So π^T ∈ SAW_n. If all y ∈ B' are bifurcations of a maximal
π, then W_{π^T} = W_π for all T, giving 2^{|B'|} distinct maximal SAWs. ∎

### 2.3 Multi-valued map principle and counting (DKNPS Lemma 6, Lemma 8)
For a fixed n only the weights in Λ_n := {z : ‖z‖_1 ≤ n+2} matter for all events below; the configuration space Θ^{Λ_n} is finite.
DKNPS Lemma 6 is a statement about a finite probability space and holds verbatim:

**Lemma S5 (DKNPS Lemma 6).** If 𝒮 : ℰ → 𝔓(ℱ) and T : {(ω,F) : F ∈ 𝒮(ω)} → ℰ' satisfy
P(ω') ≥ ε P(ω ∈ ℰ : F ∈ 𝒮(ω), T(ω,F) = ω') for all ω' ∈ ℰ', F ∈ ℱ, then
P(ℰ) ≤ max_{ω'} |𝒯(ω')| · P(ℰ') / (ε · min_{ω∈ℰ} |𝒮(ω)|), with 𝒯(ω') := {F : ∃ω ∈ ℰ, F ∈ 𝒮(ω), T(ω,F) = ω'}.

**Definition S6 (SAW-local map with K local options).** Let 𝒮(ω) consist of pairs F = (π, S) with π ∈ Π_max(ω) and S a set of
free turns of π. T is *SAW-local with K options* if for every ω' = T(ω, π, S):
(L1) π ∈ Π_max(ω'), every y ∈ S is a bifurcation of π in ω', and every bifurcation of π in ω' outside S is a bifurcation of π
in ω;
(L2) there is a set 𝔐(ω,π,S) of at most K^{|S|} maps from SAW_n to SAW_n such that every σ ∈ Π_max(ω') equals Ψ(σ̃) for some
σ̃ ∈ Π_max(ω) and some Ψ ∈ 𝔐(ω,π,S).
(DKNPS's local maps satisfy this with K = 2: Ψ ranges over "switch at a subset of S".)

**Lemma S7 (DKNPS Lemma 8, SAW version).** Let δ > 0. Assume that for every ω ∈ ℰ, |Π_max(ω)| ≤ 2^{δn} and |S| ≤ δn for all
(π,S) ∈ 𝒮(ω). If T is SAW-local with K options, then |𝒯(ω')| ≤ 2^{(2d+3+log_2 K)δn} for every ω'.

*Proof.* Fix ω' and one preimage (ω^0, π^0, S^0). By (L2) for this preimage, |Π_max(ω')| ≤ K^{|S^0|}|Π_max(ω^0)| ≤ K^{δn}2^{δn}.
By (L1), any (π, S) ∈ 𝒯(ω') has π ∈ Π_max(ω'): at most K^{δn}2^{δn} choices. Fix such π and one preimage (ω^1, π, S^1). By (L1)
for (ω^1, π, S^1), the bifurcations of π in ω' are contained in S^1 ∪ bif(π, ω^1); |S^1| ≤ δn and, by Lemma S4 (π ∈ Π_max(ω^1),
|Π_max(ω^1)| ≤ 2^{δn}), |bif(π, ω^1)| ≤ (2d+1)δn. By (L1) for any other preimage (ω, π, S), S ⊂ bif(π, ω'), a set of size
≤ (2d+2)δn, so there are at most 2^{(2d+2)δn} choices of S. Multiply. ∎

### 2.4 Near-saturated case reduces to the saturated case (DKNPS Lemma 10)
Let 𝒜_n := {M_n = n+1} (some SAW of n steps has all weights equal to max Θ = 1). Consider the hypothesis
(Sat) there is δ_1 > 0 with P(𝒜_n ∩ {|Π_max| ≤ 2^{δ_1 n}}) ≤ e^{−δ_1 n} for all large n.

**Lemma S8.** (Sat) implies: there is δ_2 > 0 with P(M_n > (1−δ_2)n and |Π_max| ≤ 2^{δ_2 n}) ≤ e^{−δ_2 n} for all large n.

*Proof.* Let δ ∈ (0, δ_1] (fixed below) and ℰ := {M_n > (1−δ)n} ∩ {|Π_max| ≤ 2^{δn}}, ℰ' := 𝒜_n ∩ {|Π_max| ≤ 2^{δn}},
𝒮(ω) := {(π, S_π) : π ∈ Π_max(ω)}, S_π := {z ∈ π : ω_z < 1}, and T(ω, π, S) := ω with all weights on S set to 1.
(i) For π ∈ Π_max(ω), ω ∈ ℰ: Σ_{z∈π}(1 − ω_z) = n + 1 − M_n < δn + 1 and each z ∈ S_π contributes ≥ c_Θ, so
|S_π| ≤ s_n := (δn + 1)/c_Θ.
(ii) For every σ ∈ SAW_n: W'_σ = W_σ + Σ_{z∈S∩σ}(1 − ω_z) ≤ M_n + Σ_{z∈S}(1 − ω_z) = W'_π = n + 1, with equality iff W_σ = M_n and
S ⊂ σ. Hence Π_max(ω') = {σ ∈ Π_max(ω) : S ⊂ σ}, so ω' ∈ ℰ'. (No length or geometric argument is needed: the comparison is
global.)
(iii) Cost: preimages of (ω', F) differ from ω' only on S, where ω' = 1; P(ω') ≥ p_1^{|S|} P(preimages), so ε := p_1^{s_n}.
(iv) |𝒮(ω)| ≥ 1; |𝒯(ω')| ≤ |Π_max(ω')| · #{S ⊂ π : |S| ≤ s_n} ≤ 2^{δn} e^{(n+1)H(s_n/(n+1))} for some π ∈ Π_max(ω') (π is
determined among Π_max(ω'), then S ⊂ π).
(v) P(ℰ') ≤ e^{−δ_1 n} by (Sat) (δ ≤ δ_1).
Lemma S5 gives P(ℰ) ≤ 2^{δn} e^{(n+1)H(2δ/c_Θ)} p_1^{−(δn+1)/c_Θ} e^{−δ_1 n} for n large (s_n/(n+1) ≤ 2δ/c_Θ). Choose δ so small that
δ ln 2 + H(2δ/c_Θ) + (δ/c_Θ) ln(1/p_1) ≤ δ_1/4; then P(ℰ) ≤ e^{−δ_1 n/2} for n large. Take δ_2 := min(δ, δ_1/2). ∎

*Remark.* In DKNPS the analogous lemma also treats endpoints outside a cone by counting; the point-to-anywhere SAW problem has
no cone, so that part is not needed.
