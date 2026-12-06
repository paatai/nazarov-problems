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

## 3. Comparison identity and two box surgeries [proved]
Fix ω, π ∈ Π_max(ω), a free turn y = π_k with ω_y > ω_{y*}, and a finite box B ∋ y, y* (π_{k±1} ∈ B). For σ ∈ SAW_n put
D(σ) := W_π − W_σ ≥ 0 (deficit in ω).

**Lemma S9 (comparison identity).** If ω' = ω off a finite set U, then for all σ ∈ SAW_n
W'_σ − W'_π = −D(σ) + Δ(σ) − Δ(π), where Δ(τ) := Σ_{z∈τ∩U} (ω'_z − ω_z). (Immediate: W'_τ = W_τ + Δ(τ).) ∎

### 3.1 DKNPS's surgery
Φ^D: ω'_z := 1 on (π∩B) ∪ {y*}, ω'_z := 0 on B ∖ (π ∪ {y*}). By S9,
W'_σ − W'_π = −D(σ) + (1 − ω_{y*})1{y*∈σ} − Σ_{z∈(π∩B)∖σ}(1 − ω_z) − Σ_{z∈σ∩B∖(π∪{y*})} ω_z.
For directed paths, σ ∋ y* forces σ ∌ y, which is what makes the surgery work. A SAW can contain y, y* and all of π∩B at
the price of two extra steps, which it can recover elsewhere at zero cost. Then the second term wins, and π is no longer
maximal (Example E1 in §4).

### 3.2 Neutralising surgery
Φ^N: ω'_y := ω'_{y*} := 0; ω'_z := 1 on the corridor C := (π∩B) ∖ {y}; ω'_z := 0 on B ∖ (π ∪ {y*}). Write
g := Σ_{z∈C}(1 − ω_z) and
ℒ(σ) := Σ_{z∈C∖σ}(1 − ω_z) + ω_{y*}1{y*∈σ} + Σ_{z∈σ∩B∖(π∪{y*})} ω_z ≥ 0.

**Lemma S10.** (a) For every σ ∈ SAW_n: W'_σ − W'_π = −D(σ) − ℒ(σ) + ω_y 1{y∉σ}.
(b) π ∈ Π_max(ω') iff D(σ) + ℒ(σ) ≥ ω_y for every σ ∈ SAW_n with y ∉ σ. (In particular every σ with σ ∩ B = ∅ must have
D(σ) ≥ ω_y − g. This holds automatically if g ≥ ω_y, e.g. if the corridor contains a site of weight 0.)
Assume now π ∈ Π_max(ω'). Then:
(c) y is a bifurcation of π in ω';
(d) every σ ∈ Π_max(ω') with y ∈ σ lies in Π_max(ω);
(e) every σ ∈ Π_max(ω') that contains π_{k−1}, y*, π_{k+1} consecutively (in either order) is either in Π_max(ω), or equals σ̃^{y}
(switch at y) for some σ̃ ∈ Π_max(ω) that passes through (π_{k−1}, y, π_{k+1});
(f) every other σ ∈ Π_max(ω') ("unexplained") satisfies y ∉ σ, does not contain (π_{k−1}, y*, π_{k+1}) consecutively, and
D(σ) + ℒ(σ) = ω_y.

*Proof.* (a) By S9 with U = B:
Δ(σ) = Σ_{z∈σ∩C}(1−ω_z) − ω_y1{y∈σ} − ω_{y*}1{y*∈σ} − Σ_{z∈σ∩B∖(π∪{y*})}ω_z, and Δ(π) = g − ω_y.
Subtracting gives Δ(σ) − Δ(π) = ω_y 1{y∉σ} − ℒ(σ).
(b) This follows from (a): for σ ∋ y the right side of (a) is ≤ 0. If σ ∩ B = ∅ then ℒ(σ) = g.
(c) y* ∉ π and ω'_y = ω'_{y*}, so W'_{π^y} = W'_π.
(d) For σ ∈ Π_max(ω'), W'_σ = W'_π. If y ∈ σ, (a) gives D(σ) + ℒ(σ) = 0, so D(σ) = 0.
(e) If y ∈ σ, use (d). If y ∉ σ, then σ̃ := σ with y* replaced by y is in SAW_n, and W_σ̃ = W_σ − ω_{y*} + ω_y. By (a),
D(σ) = ω_y − ℒ(σ) ≤ ω_y − ω_{y*}, since ℒ(σ) ≥ ω_{y*}. So D(σ̃) = D(σ) + ω_{y*} − ω_y ≤ 0, hence σ̃ ∈ Π_max(ω) and σ = σ̃^y.
(f) This follows from (d), (e) and (a). ∎

So Φ^N achieves what DKNPS need from a local surgery, except for the unexplained paths in (f). Example E2 (§4) shows they
occur even when π∩B is a single strand of π. In E2 the missing length is recovered at the far end of the path. The next
lemma shows that this particular mechanism is harmless in the point-to-anywhere problem.

### 3.3 The endpoint as a length reservoir (point-to-anywhere only)
**Lemma S11 (end reservoir).** Assume π ∈ Π_max(ω') and let σ ∈ Π_max(ω') be unexplained. Suppose:
- σ contains π_{k−1} and π_{k+1}, joined inside σ by a sub-path P of length 2 + 2s (s ≥ 1);
- the interior P° of P lies in B ∖ (π ∪ {y*});
- the endpoint σ_n admits a self-avoiding continuation E = (e_1, …, e_{2s}) that avoids (σ ∖ P°) ∪ {y}.
Let σ̃ be obtained from σ by replacing P by (π_{k−1}, y, π_{k+1}) and appending E. Then σ̃ ∈ Π_max(ω) and σ = Ψ(σ̃), where
Ψ = Ψ_{P,s} replaces the sub-path (π_{k−1}, y, π_{k+1}) by P and deletes the last 2s steps. For fixed B and k, the number of
such Ψ is at most K_B := |B| · #{paths in B}, which is finite and independent of n.

*Proof.* Since y ∉ σ, σ̃ is self-avoiding with n − 2s + 2s = n steps, and W_σ̃ = W_σ − ω(P°) + ω_y + ω(E) ≥ W_σ − ω(P°) + ω_y.
By (f), D(σ) = ω_y − ℒ(σ), and ℒ(σ) ≥ Σ_{z∈P°} ω_z = ω(P°) because P° ⊂ σ ∩ B ∖ (π ∪ {y*}). Hence
W_σ ≥ W_π − ω_y + ω(P°), and W_σ̃ ≥ W_π. So σ̃ ∈ Π_max(ω), and Ψ_{P,s}(σ̃) = σ by construction. ∎

*Consequence.* Enlarge DKNPS's family of local maps to compositions of (i) switches at sites of S, (ii) replacements of the
piece through y ∈ S by a path in B(y), and (iii) deleting or appending at most Σ_{y∈S}|B(y)| steps at the end. This family
still has size ≤ K^{|S|}, as Definition S6 (L2) requires, and it explains the competitors of Example E2. What it does **not**
cover:
- (i) unexplained σ whose passage through B is not one detour between π_{k−1} and π_{k+1}. Examples: σ crosses B several
  times, or skips corridor sites of weight 1, or P° meets π.
- (ii) trapped endpoints, where no continuation E exists.
- (iii) the abundance of free turns y at which the box is clean enough for (b) to hold (see §4, O1).
These three items are the content of the missing lemma (§6).

## 4. Obstructions
### O1. Combs: all turns closed, exponentially many [proved]
**Lemma S12.** For m ≥ 1 and a_1, …, a_m ≥ 1, let κ(a) ∈ SAW_n, n = Σa_i + m − 1, be the walk from 0 that makes a_1 steps
+e_2, one step +e_1, a_2 steps −e_2, one step +e_1, a_3 steps +e_2, and so on, ending after the m-th vertical run. Then:
- κ(a) is self-avoiding;
- every turn of κ(a) is closed;
- #{a : κ(a) has n steps} = F_n ≥ φ^{n−2}, where F_n is the Fibonacci number (F_1 = F_2 = 1) and φ = (1+√5)/2.

*Proof.* Run i lies in column i − 1, so the walk is self-avoiding. The turns are exactly the two ends of each horizontal step.
Let run i have direction v ∈ {±e_2} and end at t; run i+1 starts at t' = t + e_1 with direction −v.
- At t: y* = t − v + e_1, the second site of run i + 1 (a_{i+1} ≥ 1).
- At t': y* = t − v, the second-to-last site of run i, or the previous turn if a_i = 1.
Both lie on κ(a). The count is Σ_m C(n − m, m − 1) = Σ_j C(n − 1 − j, j) = F_n. ∎

*Consequence.* Let S_{n+1} denote a sum of n+1 i.i.d. copies of ω_0. Then
E #{combs with W ≥ μn} = F_n P(S_{n+1} ≥ μn) = e^{n(log φ − I(μ)) + o(n)}, where I is Cramér's rate function.
So a union bound over SAWs that uses only M_n ≥ μn cannot show that maximal SAWs have free turns unless I(μ) > log φ ≈ 0.481.
For Bernoulli(1/2), Prop S1 gives μ = 17/32, and I(μ) = log 2 − H(μ) < log φ for every μ ≤ 0.93. Entropy must therefore be
combined with surgery.

### O2. DKNPS's surgery destroys maximality for SAWs (Example E1) [proved; checked by `code_A/check_examples.py`]
Configuration (d = 2, n = 8, weights in {0,1}):
- π = (0,0),(1,0),(2,0),(3,0),(3,1),(3,2),(4,2),(5,2),(6,2);
- ω = 1 exactly on π_0, …, π_6, and 0 everywhere else;
- the free turn is y = π_3 = (3,0), with y* = (2,1); ω_y = 1 > 0 = ω_{y*};
- B = y + {−1,0,1}².
The ones of ω are π_0..π_6 and π collects all seven, so π ∈ Π_max(ω) and M_8 = 7.

Φ^D only changes ω_{y*} to 1. The walk σ = (0,0),(1,0),(2,0),(3,0),(3,1),(2,1),(2,2),(3,2),(4,2) collects all eight ones of ω',
so W'_σ = 8 > 7 = W'_π and π ∉ Π_max(ω'). Here σ visits y and y*, makes a two-step detour through (2,2), where ω' = 0, and
pays for it by dropping π's last two sites, which have weight 0. The only ingredients are a free turn with ω_{y*} = 0 and
two removable zero-weight sites somewhere on π, so the mechanism is generic. (Script output: |Π_max(ω)| = 19, M_8(ω') = 8.)

### O3. Neutralising surgery: a tie that is not a switch (Example E2) [proved; checked by the same script]
Configuration (n = 10):
- π = (0,0),(1,0),(2,0),(3,0),(3,1),…,(3,7);
- ω = 1 exactly on (0,0),(1,0),(2,0),(3,0),(3,2),(3,3), and 0 elsewhere (in particular ω_{(3,1)} = 0);
- y = (3,0), y* = (2,1), B = y + {−1,0,1}².
So π ∈ Π_max(ω) with M_10 = 6, π∩B = {(2,0), y, (3,1)} is a single strand, and g = 1 = ω_y.

After Φ^N the ones are (0,0),(1,0),(2,0),(3,1),(3,2),(3,3), so M_10(ω') = 6. Three walks collect all six and are ω'-maximal:
- π;
- π^y, so y is a bifurcation;
- σ = (0,0),(1,0),(2,0),(2,−1),(3,−1),(4,−1),(4,0),(4,1),(3,1),(3,2),(3,3).

σ avoids y and y*. Every ω-maximal walk visits y, so σ is not a switch of any ω-maximal walk: (L2) fails for DKNPS's
family. However σ = Ψ_{P,2}(π) in the sense of Lemma S11. (Script output: |Π_max(ω)| = 230, |Π_max(ω')| = 364, and exactly
one ω'-maximal walk avoids both y and y*.)

If π instead has a removable zero-weight bulge in the middle, the same construction gives one such σ per bulge. Each is
explained by Lemma S11 only through an ω-maximal walk that shortcuts the bulge and is extended at the end. So the end
reservoir is essential, and trapped endpoints are a genuine issue.

### O4. No-go on the tree: path counting plus independence along paths cannot suffice [proved, citing the LLN for the BRW maximum]
Let 𝕋 be the rooted tree whose root has 2d children and whose other vertices have b := 2d − 1 children each (the
non-backtracking cover of ℤ^d). Put i.i.d. weights with law ν on its vertices, with max Θ = 1 and q := ν({1}). Let
Π^𝕋_max be the set of maximal-weight paths of n steps from the root.

**Prop S13.** If bq < 1, then for every δ > 0, P(|Π^𝕋_max| > 2^{δn}) → 0.

*Proof.* Let I be Cramér's rate function of ν, and γ := sup{x : I(x) ≤ log b}. Since I(Eω) = 0 < log b < log(1/q) = I(1),
and I is convex and continuous on [Eω, 1], we get γ ∈ (Eω, 1) and I(γ) = log b.

By the law of large numbers for the maximum of a branching random walk (Hammersley 1974, Kingman 1975, Biggins 1977;
there is no extinction here), M^𝕋_n / n → γ a.s.

Fix ε > 0 with γ − 2ε > Eω, and let N := #{paths with W ≥ (γ − ε)n}. For n ≥ γ/ε, Chernoff's bound gives
E N ≤ 2d b^{n−1} e^{−(n+1) I(γ − 2ε)} ≤ C e^{η n}, with η = η(ε) := log b − I(γ − 2ε), and η(ε) → 0 as ε → 0.

Choose ε with η(ε) < (δ ln 2)/2. Then
P(|Π^𝕋_max| > 2^{δn}) ≤ P(M^𝕋_n < (γ − ε)n) + E N / 2^{δn} → 0. ∎

*Meaning.* An argument that uses only counts of paths and the independence of the weights along a path, and never the
4-cycles of ℤ^d, would apply verbatim on 𝕋, where the conclusion of Q1 is false. So any proof of Q1 must use the unit squares
of ℤ^d. This is exactly what switches and bifurcations do, and closed turns (O1) are where they are unavailable. (A no-go for
a class of arguments, not a statement about ℤ^d.)

### O5. Slab independence (DKNPS Lemma 12)
DKNPS bound the probability that a directed path has few R-good turns by a product over disjoint slabs, because a directed
path meets each slab in one connected piece. A SAW can re-enter a slab arbitrarily often, so no product structure is
available. Not a formal claim.

## 5. Partial results
### 5.1 Dominant top value in d = 2: Q1 is equivalent to the percolation statement (Sat) [proved]
Call a site *closed* if ω_z < 1 = max Θ. Sites are closed independently with probability ε := 1 − ν({1}).

**Prop S14.** Let d = 2 and ε ≤ 1/100. Then:
(a) for all n, m ≥ 1, P(M_n ≤ n + 1 − m) ≤ 40^{−(m−1)};
(b) Q1 holds for ν if and only if (Sat) holds for ν.

*Proof.* (a) For π ∈ SAW_n, W_π ≥ n + 1 − #{closed sites of π}. So {M_n ≤ n+1−m} is contained in
G_m := {every π ∈ SAW_n has ≥ m closed sites}.

For x ∈ ℤ², let T(x) be the minimum number of closed sites on a nearest-neighbour path from 0 to x, endpoints included,
and A_j := {x : T(x) ≤ j}.
- Step 1. On G_m, T(x) ≥ m whenever ‖x‖_1 ≥ n. Otherwise take a minimising path with T(x) ≤ m − 1, erase its loops (this
  does not increase the count), and keep its first n steps. This is a π ∈ SAW_n with ≤ m − 1 closed sites.
- Step 2. A_j is connected, since all sites of a minimising path to x ∈ A_j lie in A_j. On G_m, for j ≤ m − 1, A_j is finite
  and lies in {‖x‖_1 ≤ n − 1}.
- Step 3. For T(0) ≤ j ≤ m − 1, let Γ_j be the outer boundary of A_j: the sites outside A_j that are adjacent to A_j and
  connected to ∞ in ℤ² ∖ A_j.
  - Γ_j is *-connected (outer-boundary lemma: Deuschel–Pisztora 1996; Timár, Proc. AMS 2013).
  - Every nearest-neighbour path from 0 to ∞ meets Γ_j: take the first site after its last visit to A_j.
  - Each z ∈ Γ_j has a neighbour in A_j and z ∉ A_j, so z is closed and T(z) = j + 1. Hence the Γ_j are pairwise disjoint.
  So G_m ⊂ {there are ≥ m − 1 disjoint closed *-connected sets, each separating 0 from ∞}.
- Step 4 (Peierls + BK). A separating *-connected set with ℓ ≥ 4 sites meets the positive horizontal axis at some (t, 0)
  with 1 ≤ t ≤ ℓ. The number of *-connected sets of size ℓ containing a given site is ≤ (8e)^ℓ (lattice animals in a graph
  of degree 8). With x := 8eε ≤ 0.218,
  P(some closed separating set) ≤ Σ_{ℓ≥4} ℓ x^ℓ < 1/40.
  The event "k disjoint closed separating sets inside {‖x‖_1 ≤ n}" is the k-fold disjoint occurrence of an increasing event,
  so by the van den Berg–Kesten inequality its probability is ≤ 40^{−k}. With k = m − 1 this gives (a).

(b) "⇒" is trivial, since 𝒜_n ∩ {|Π_max| ≤ 2^{δn}} ⊂ {|Π_max| ≤ 2^{δn}}. For "⇐", Lemma S8 gives δ_2 > 0 with
P(M_n > (1−δ_2)n, |Π_max| ≤ 2^{δ_2 n}) ≤ e^{−δ_2 n}. By (a) with m = ⌊δ_2 n⌋ + 1 (so that n + 1 − m ≥ (1−δ_2)n),
P(M_n ≤ (1−δ_2)n) ≤ 40^{−⌊δ_2 n⌋}. Adding the two bounds gives Q1 with δ = δ_2/2 for large n. ∎

*Remarks.*
1. The threshold 1/100 is only for a self-contained Peierls bound. For d = 2 and any ν({1}) > p_c^{site}(ℤ²), (a) should
   hold with some rate by the exponential decay of subcritical closed *-clusters. For d ≥ 3 and ν({1}) > p_c^{site}(ℤ^d), it
   should follow via Grimmett–Marstrand. Neither is checked here.
2. In this regime, Q1 for **every** finite law with a dominant top value is therefore *equivalent* to a statement about open
   SAWs in highly supercritical site percolation: "an open SAW of n steps from 0 exists, but at most 2^{δn} of them, has
   probability ≤ e^{−δn}".
3. (Sat) is not a formality [heuristic]. A closed *-circuit of length ≈ 4√n enclosing a fat region of area ≈ (1+η)n around 0
   costs only e^{−O(√n)}. On that event every open SAW of n steps is confined to the region. The boustrophedon filling of a
   square region is such a SAW with no switch (all its turns are closed). An exponential count must then come either from
   *some* maximal walk with local moves (a DKNPS-type surgery) or from global counting of near-space-filling walks.

### 5.2 Small top probability: (Sat) holds, but this gives nothing new for Q1 [proved]
On 𝒜_n, an open SAW of n steps from 0 exists, so (i) P(𝒜_n) ≤ 2d(2d−1)^{n−1} q^{n+1}, and (ii) 𝒜_n ⊂ {|C(0)| ≥ n+1} in site
percolation with parameter q = ν({1}). So (Sat) holds:
- if (2d−1)q < 1, by (i);
- if q < p_c^{site}(ℤ^d), by (ii) and the exponential tail of subcritical cluster sizes (Aizenman–Newman 1984 together with
  Menshikov 1986 / Aizenman–Barsky 1987).
In these regimes Lemma S8 only covers the near-saturated event, which is itself expected to be exponentially rare. This is
recorded only to delimit where the difficulty lies.

### 5.3 What is proved for SAWs (point-to-anywhere, finite Θ, all d ≥ 2 unless stated)
- S1–S3: M_n ≥ μn, and every maximal SAW has ≥ κ_0 n turns, with exponentially small failure probability.
- S4: k bifurcations give 2^{⌈k/(2d+1)⌉} maximal SAWs.
- S5–S7: the multi-valued map principle and the counting lemma for maps that are SAW-local with K options.
- S8: Lemma 10 transfers ((Sat) ⇒ near-saturated case).
- S9–S11: comparison identity, the neutralising surgery, and the end reservoir.
- S12–S13: obstructions (combs; tree no-go).
- S14: d = 2 with a dominant top value, Q1 ⟺ (Sat).

## 6. Missing lemmas and the conditional assembly
Fix R ≥ 2. A free turn y = π_k of π ∈ SAW_n is *R-clean* if R < k < n − R and π ∩ B_R(y) = {π_{k−r}, …, π_{k+r'}} is a single
strand of π, where B_R(y) := y + {−R,…,R}^d.

**(ML-A) Abundance.** For every δ_2 > 0 there is c = c(δ_2) > 0 such that, with probability ≥ 1 − e^{−cn}, on {M_n ≤ (1−δ_2)n}
some π ∈ Π_max has ≥ cn R-clean free turns y with g_y := Σ_{z∈π∩B_R(y)∖{y}}(1 − ω_z) ≥ ω_y.

**(ML-B) Locality.** Let S be a set of such turns of π, pairwise at ℓ^∞-distance > 2R + 2, with ω_y > ω_{y*} for y ∈ S. Let
ω' be obtained by applying Φ^N in every box B_R(y), y ∈ S. Then the map (ω, π, S) ↦ ω' is SAW-local with K = K(R, d) options
(Definition S6).

**Theorem S15 (conditional).** (Sat) + (ML-A) + (ML-B) ⇒ Q1. [conditional on (Sat), (ML-A), (ML-B)]

*Proof.* The near-saturated part {M_n > (1−δ_2)n} is Lemma S8. On ℰ := {M_n ≤ (1−δ_2)n, |Π_max| ≤ 2^{δn}} ∩ {(ML-A) holds}:
1. Fix π as in (ML-A). By S4, at most (2d+1)δn of its turns are bifurcations, so at least cn/2 of its clean turns have
   ω_y > ω_{y*}. Greedily pick c'n of them that are pairwise far apart.
2. Let 𝒮(ω) := {(π, S) : |S| = δn}. Then |𝒮(ω)| ≥ C(c'n, δn) ≥ (c'/δ)^{δn}.
3. The surgery changes at most |B_R|δn sites, so ε ≥ p_min^{|B_R|δn}.
4. By (ML-B) and S7, |𝒯(ω')| ≤ 2^{(2d+3+log_2 K)δn}.
5. Lemma S5 with ℰ' = everything gives P(ℰ) ≤ [2^{2d+3}K p_min^{−|B_R|} δ/c']^{δn} ≤ e^{−δn} for δ small.

Part of (L1) holds unconditionally. Granted π ∈ Π_max(ω'), every bifurcation of π in ω' outside S is a bifurcation in ω.
Indeed, consider a free turn z ∉ S of π:
- if z ∈ C_y, then ω'_z = 1 > 0 = ω'_{z*} when z* ∈ B_y ∖ π;
- if z ∉ ∪B and z* ∈ B_y, then ω'_{z*} = 0, so ω_z = 0 = ω_{z*};
- if z ∈ C_y and z* ∉ ∪B, then ω'_{z*} = 1 forces ω_z = ω_{z*} = 1.
For the other parts (π ∈ Π_max(ω') and (L2)), S10(c)–(f) and S11 prove what concerns walks through y, switches, and
single-detour competitors with free endpoints. The rest is (ML-B). ∎

**What is known about (ML-A) and (ML-B).**
- Combs (O1) show that a SAW of high weight may have no free turn at all, and that entropy cannot rule this out. This is
  why (ML-A) is stated for *some* maximal SAW. No proof is known, and DKNPS's slab argument (O5) does not transfer.
- (ML-B) is proved in S10 and S11 for the competitors that pass through y, use the switch, or make one detour inside B with
  a free endpoint. Missing: competitors that cross B several times or skip corridor sites of weight 1, and trapped
  endpoints.

**Smallest concrete missing lemma (recommended next target).** In view of S14, the cleanest open statement is

**(ML-Sat)** d = 2, ν({max Θ}) ≥ 0.99: there is δ > 0 with
P(an open SAW of n steps from 0 exists and there are at most 2^{δn} of them) ≤ e^{−δn}, where "open" means ω = max Θ.

By S14, (ML-Sat) is *equivalent* to Q1 for all such laws. It is a statement about highly supercritical site percolation
alone, and it already contains the closed-turn difficulty (Remark 3 in §5.1).

## 7. Numerics [numerical]
Program `code_A/saw_max.c`: exact depth-first enumeration of all maximal point-to-anywhere SAWs in d = 2, with
branch-and-bound pruning. Scripts: `run_A.sh`, `run_A2.sh`, `summarize.py`; raw outputs `out_law*_n*.txt`; table
`summary_A.txt`. Turn statistics refer to the first maximal SAW found in DFS order. "maxbif" and "minbif" are the maximum
and minimum, over all maximal SAWs, of the number of bifurcations.

| law | n | samples | median log₂|Π_max|/n | P(|Π_max| = 1) | free/turns | E maxbif/n | P(maxbif = 0) | P(minbif = 0) |
|---|---|---|---|---|---|---|---|---|
| Bern(1/2) | 20 / 40 / 60 | 200 / 200 / 40 | 0.46 / 0.38 / 0.37 | 0.01 / 0.01 / 0 | 0.76 / 0.70 / 0.67 | 0.28 / 0.25 / 0.25 | 0.03 / 0.01 / 0 | 0.78 / 0.60 / 0.50 |
| Bern(0.2) | 20 / 30 / 36 | 200 / 100 / 20 | 0.30 / 0.27 / 0.28 | 0.01 / 0 / 0 | 0.81 | 0.23 / 0.22 / 0.22 | 0.02 / 0 / 0 | 0.36 / 0.22 / 0.05 |
| Bern(0.8) | 20 | 100 | 1.15 | 0 | 0.95 | 0.78 | 0 | 1.00 |
| unif{0,1,2} | 20 / 40 / 60 | 200 / 100 / 20 | 0.20 / 0.16 / 0.14 | 0.04 / 0.02 / 0 | 0.78 / 0.73 / 0.77 | 0.12 / 0.10 / 0.10 | 0.13 / 0.06 / 0 | 0.66 / 0.41 / 0.10 |
| {0:.5, 1:.3, 3:.2} | 20 / 30 / 40 | 200 / 100 / 20 | 0.13 / 0.14 / 0.11 | 0.11 / 0.02 / 0 | 0.80 / 0.82 / 0.77 | 0.09 / 0.10 / 0.08 | 0.20 / 0.06 / 0 | 0.47 / 0.29 / 0.15 |

Observations:
1. |Π_max| grows exponentially at these sizes for all five laws. The median rate decreases slowly with n, a finite-size
   effect that cannot be extrapolated reliably from n ≤ 60. Uniqueness becomes rare: P(|Π_max| = 1) → 0.
2. Some maximal SAW has linearly many bifurcations: E maxbif/n ≈ 0.08–0.28, and P(maxbif = 0) → 0. This is consistent with
   the DKNPS mechanism and with (ML-A) in its "some maximal SAW" form.
3. Many maximal SAWs have **no** bifurcation at all: P(minbif = 0) ≈ 0.1–0.8, and it equals 1 for Bern(0.8), where a straight
   all-ones segment is typically maximal. So statements about *every* maximal SAW are false at these sizes, as O1 suggests.
4. Closed turns are a minority but are not rare: 5–33% of the turns of the first maximal SAW.
5. Bern(1/2) is near-saturated at these sizes (mean M_n/n ≈ 0.985). Bern(0.8) is in the supercritical-top regime of S14
   (0.8 > p_c^{site}(ℤ²) ≈ 0.593, though not ≥ 0.99); there log₂|Π_max|/n ≈ 1.15, consistent with (Sat).
6. Bern(0.2) at n = 40 was stopped after 3 samples (about 2 minutes per sample); those values are only in `summary_A.txt`.

## 8. Ledger
| Claim | Where | Tag |
|---|---|---|
| Maximal SAWs: M_n ≥ μn, ≥ κ_0 n turns (failure ≤ e^{−κ_0 n}) | S1–S3 | [proved] |
| k bifurcations ⇒ 2^{⌈k/(2d+1)⌉} maximal SAWs | S4 | [proved] |
| Multi-valued map principle; counting for maps that are SAW-local with K options | S5–S7 | [proved] |
| (Sat) ⇒ near-saturated bound | S8 | [proved] |
| Comparison identity; neutralising surgery (c)–(f); end reservoir | S9–S11 | [proved] |
| Combs: F_n ≥ φ^{n−2} SAWs with all turns closed | S12 | [proved] |
| DKNPS surgery breaks maximality; neutralising surgery creates non-switch ties | E1, E2 | [proved] + brute-force check |
| Tree no-go when (2d−1)q < 1 | S13 | [proved] (cites the BRW LLN) |
| d = 2, ν({max}) ≥ 0.99: P(M_n ≤ n+1−m) ≤ 40^{−(m−1)}, and Q1 ⟺ (Sat) | S14 | [proved] (cites the outer-boundary lemma, BK) |
| (Sat) when (2d−1)q < 1 or q < p_c | §5.2 | [proved] (second case cites subcritical sharpness) |
| (Sat) + (ML-A) + (ML-B) ⇒ Q1 | S15 | [conditional on (Sat), (ML-A), (ML-B)] |
| Q1 | — | open |

## 9. Summary
**Statement chosen.** Q1, point-to-anywhere: for i.i.d. weights with finite support Θ on ℤ^d (d ≥ 2) and SAWs of exactly n
steps from 0, there is δ > 0 with P(|Π^{(n)}_max| ≤ 2^{δn}) ≤ e^{−δn}.

**Proved.**
1. The parts of DKNPS that transfer (S1–S8): many turns; bifurcations ⇒ exponentially many maximal SAWs; the counting
   machinery; Lemma 10.
2. The exact comparison identity and a neutralising surgery that does everything DKNPS need except locality (S9, S10).
   In the point-to-anywhere problem, the endpoint absorbs length transfer for single-detour competitors (S11).
3. Obstructions:
   - combs: φ^n SAWs whose turns are all closed (S12);
   - explicit configurations in which DKNPS's surgery destroys maximality, and the neutralising surgery creates non-switch
     ties (E1, E2);
   - a tree no-go showing that the 4-cycles of ℤ^d must be used (S13).
4. New reduction (S14): in d = 2, for laws with P(ω = max Θ) ≥ 0.99, Q1 is equivalent to the percolation statement (Sat).
5. Conditional assembly (S15): (Sat) + abundance of clean turns (ML-A) + locality of the neutralising surgery (ML-B) ⇒ Q1.

**Main gap.** Closed turns and length transfer:
- (ML-A): some maximal SAW has linearly many clean free turns; combs show this cannot come from entropy alone.
- (ML-B): locality for competitors that cross the surgery box several times, and for trapped endpoints.
- For dominant-top laws in d = 2, the single missing statement is (ML-Sat): exponentially many open SAWs, with failure
  probability e^{−δn}.
