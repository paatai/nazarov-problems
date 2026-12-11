# Blind reconstruction J (N060, tenth pass) — level 1

**Role.** Blind reconstructor, level 1 (hypotheses and conclusions only, from `blind_statements_J.md`).
**Status of this file.** Final. Skeleton 04:05 UTC; full proofs 04:20 UTC; numerics (§9) and final revision 04:37 UTC
(2026-12-11).

**Files read** (all in `/tmp/n060_blindJ/`): `blind_statements_J.md`, `ROLES.md`, `NOTE.md`, `AUDIT_upto_pass9.md`,
`paper_v7_main.tex`. The paper was read in part: abstract and introduction (definitions, Theorem A, the statements of the
results of the seventh version without (H1): Proposition WI, Theorems IP\* and T\*, Corollaries AC\*, M\*, V\*, Proposition FE),
Lemma `lem:local`, Section 3 (field, pointwise criterion, periodic kernel Lemma `lem:periodic`), Section 14 (results without (H1),
Lemma `lem:Asecond`) and Section 15 (open problems, statement (NS), Problem `prob:mixed`, list of numerics). Nothing else was
opened.

---------------------------------------------------------------------------------------------------------------------------

## Status table

| item | statement | verdict | extra hypotheses | where |
|------|-----------|---------|------------------|-------|
| **R2** | for every β ∈ (0,1) there is a 1-periodic k-reflectionless ν whose support has empty interior and whose non-atomic part has positive mass in each period | **PROVED** | none | Theorem 6 (with Lemmas 1–5) |
| **R1** | there is a k-reflectionless ν with ν(A″) > 0, i.e. statement (NS) of §15 is false | **PROVED** | none | Theorem 6(v) |

In the example of Theorem 6, ν(A″ ∩ [α, α+1)) = 1 for every α (the whole non-atomic part lives on A″).

**Black boxes from the paper** (used within their exact hypotheses; none carries (†), none assumes (H1)):

* **Lemma `lem:local`(b)** (localization). For ν locally finite with restricted growth, g ∈ Lip₀(ℝ) with ∫g dν = 0, and J bounded
  open with dist(supp g, ℝ∖J) > 0: k(gν) is ν-integrable on ℝ∖J and
  ℓ_ν(g) = ½∬_{J×J} k(t−τ)[g(τ)−g(t)] dν(t)dν(τ) + ∫_{ℝ∖J} k(gν) dν, the double integral converging absolutely.
* **Theorem `thm:IPs` (IP\*)** (verified by both checks of the seventh pass, without (H1)). If ν ≠ 0 is k-reflectionless, every
  atom of ν is an isolated point of supp ν.
* For Remark 8 only: Theorem `thm:Ts`(iii) (T\*) and Corollary `cor:ACs` (AC\*), both verified by both checks of the seventh pass,
  without (H1); and Theorem A (reduction) for the statement in ℝ^d.
* The definition of the periodic kernel Φ₁ (Lemma `lem:periodic`(i)); the facts about it that are needed are re-proved in Lemma 1.

**Classical facts used:** Helly's selection theorem (a sequence of nondecreasing functions, uniformly bounded on each compact
interval, has a subsequence converging at every point of ℝ to a nondecreasing function); dominated convergence; Fubini for bounded
functions on finite measure spaces; the mean value theorem.

**Not used:** (H1) (anywhere), Lemma `lem:pointwise`, any (†) result (in particular not Lemma `lem:Asecond`, whose elementary
countability part is re-proved as Lemma 7), any numerical result.

---------------------------------------------------------------------------------------------------------------------------

## 0. Idea of the construction

Atoms are never energy minimizers for the interaction energy with the pair potential −|x−y|^{1−β} (splitting an atom lowers the
energy by ≍ δ^{1−β} at the cost O(δ)), so minimizing over *all* measures produces no atoms. Instead we minimize the periodic
interaction energy over the **monotone, period-equivariant rearrangements T#ν₀ of a fixed reference measure ν₀** that already has
atoms of prescribed weights, dense in the order structure. Three facts make this work:

1. the class {T#ν₀ : T nondecreasing, T(x+1) = T(x)+1} is invariant under all small deformations id + εG (G 1-periodic Lipschitz),
   for both signs of ε, so a minimizer is a critical point for every such deformation; its first variation is a periodic form of
   the reflectionless pairing, and Lemma 2 shows (without (H1)) that this implies k-reflectionless in the sense of the paper;
2. a monotone map cannot split an atom, so the atoms of ν₀ survive with their weights; conversely a minimizer cannot merge mass at a
   point (Lemma 5: splitting a merged point lowers the energy; isolation of atoms, Theorem IP\*, makes the computation local);
3. by IP\* every atom of the minimizer is an isolated point of its support; since every interval of positive ν₀-mass contains an
   atom of ν₀, every neighbourhood of every support point contains an atom; hence the support has empty interior, it is the closure
   of the atoms, and the surviving non-atomic mass lives on A′, hence (up to a countable set) on A″.

Existence of a minimizer is Helly's selection theorem plus continuity of the energy (the periodic kernel F is continuous, because
the kernel |x|^{1−β} is continuous — the convention k(0)=0 corresponds to F having no self-interaction singularity).

---------------------------------------------------------------------------------------------------------------------------

## 1. Notation and the periodic kernel

β ∈ (0,1), k(t) = sign(t)|t|^{−β}, k(0) = 0, and f(r) = −r^{1−β}/(1−β) for r ≥ 0, so that (d/dz) f(|z|) = −k(z) for z ≠ 0,
f′(r) = −r^{−β}, f″(r) = βr^{−1−β} for r > 0. d(z) := dist(z, ℤ). A measure ν is *1-periodic* if ν(E+1) = ν(E) for all Borel E.

**(P0)** If ν is 1-periodic and locally finite and I is a half-open interval of length 1 (I = [α, α+1) or (α, α+1]), then
∫_I φ dν = ∫_{[0,1)} φ dν for every 1-periodic Borel φ that is bounded on bounded sets. *Proof:* for I = [α,α+1) and n = ⌈α⌉,
I = [α,n) ∪ [n,α+1), and the second piece is the translate by 1 of [n−1, α); so ∫_I φ dν = ∫_{[n−1,n)} φ dν = ∫_{[0,1)} φ dν
(translate by integers). The case (α, α+1] is the same. ∎ Applied in each variable (Fubini, ν⊗ν finite on bounded sets), the same
holds for bounded Borel functions on ℝ² that are 1-periodic in each variable separately and for I×I.

Φ₁(y) := lim_{n→∞} Φ^{(n)}(y), Φ^{(n)}(y) := Σ_{|m|≤n} k(y+m) (the paper's Φ_P with P = 1; the limit exists, Lemma 1(c)).

Define, for z ∈ ℝ,
 F(z) := f(|z|) + Σ_{m≥1} h_m(z),  h_m(z) := f(|z+m|) + f(|z−m|) − 2f(m),  F₀ := F − f(|·|) = Σ_{m≥1} h_m.

**Lemma 1.** (a) The series converges absolutely and locally uniformly; F is continuous, even and 1-periodic; hence
‖F‖_∞ < ∞.
(b) F₀ ∈ C¹((−1,1)).
(c) F ∈ C¹(ℝ∖ℤ), the limit Φ₁(z) exists for z ∉ ℤ, and F′ = −Φ₁ on ℝ∖ℤ.
(d) With C₀ := 1 + βζ(1+β): |Φ^{(n)}(z)| ≤ 2d(z)^{−β} + C₀ for all n ≥ 1 and z ∈ (−1,1)∖{0}; and |Φ₁(z)| = |F′(z)| ≤
2d(z)^{−β} + C₀ for all z ∈ ℝ∖ℤ.

*Proof.* (a) If m ≥ 2|z|, then m ± z ≥ m/2 > 0 and h_m(z) = f(m+z) + f(m−z) − 2f(m), so by Taylor's formula
|h_m(z)| ≤ z² sup_{[m/2,3m/2]} f″ ≤ βz²(m/2)^{−1−β}. Hence on {|z| ≤ A} the terms with m ≥ 2A are bounded by
βA²2^{1+β}m^{−1−β}, which is summable; each term is continuous, so F is continuous; each term and f(|·|) are even. For
periodicity let S_n(z) := Σ_{m=−n}^{n} f(|z+m|) − 2Σ_{m=1}^{n} f(m) = f(|z|) + Σ_{m=1}^{n} h_m(z) → F(z). Then
S_n(z+1) − S_n(z) = f(|z+n+1|) − f(|z−n|), which for n > |z|+1 equals f(n+1+z) − f(n−z) = (1+2z)f′(ξ) with
ξ > n−|z|, and |f′(ξ)| = ξ^{−β} → 0. So F(z+1) = F(z). A continuous periodic function is bounded.
(b),(c) Let K be a compact subset of (−1,1), A = max_K |z|. For m ≥ 1 and z ∈ K, z ± m ≠ 0, so h_m ∈ C¹ near K with
h_m′(z) = −k(z+m) − k(z−m); for m ≥ 2A + 2, |h_m′(z)| = |(m+z)^{−β} − (m−z)^{−β}| ≤ 2|z|β(m/2)^{−1−β}, summable uniformly on K.
Hence F₀ ∈ C¹((−1,1)), F = f(|·|) + F₀ ∈ C¹((−1,1)∖{0}), and for z ∈ (−1,1)∖{0},
F′(z) = −k(z) − Σ_{m≥1}[k(z+m) + k(z−m)] = −lim_n Φ^{(n)}(z): the limit exists and equals −F′(z). By periodicity of F, F ∈ C¹(ℝ∖ℤ)
and F′ is 1-periodic; since Φ^{(n)}(z+1) − Φ^{(n)}(z) = k(z+n+1) − k(z−n) → 0, Φ₁ exists on ℝ∖ℤ, is 1-periodic, and F′ = −Φ₁.
(d) For y ∈ (0,1) and n ≥ 1, the negative terms m = −1, …, −n of Φ^{(n)}(y) are −Σ_{l=1}^{n}(l−y)^{−β}, so
Φ^{(n)}(y) = Σ_{m=0}^{n−1}[(y+m)^{−β} − (m+1−y)^{−β}] + (y+n)^{−β}. For m ≥ 1 both arguments are ≥ m, and the mean value theorem gives
|(y+m)^{−β} − (m+1−y)^{−β}| ≤ βm^{−1−β}|1−2y| ≤ βm^{−1−β}. Hence |Φ^{(n)}(y)| ≤ y^{−β} + (1−y)^{−β} + βζ(1+β) + 1 ≤ 2d(y)^{−β} + C₀.
Φ^{(n)} is odd and d is even, which gives z ∈ (−1,0). Let n → ∞ and use periodicity. ∎

*Remark.* F″ = −Φ₁′ > 0 on (0,1) (Lemma `lem:periodic`(iii)), so F is convex on [0,1]; this is not used below (see Remark 8(e)).

---------------------------------------------------------------------------------------------------------------------------

## 2. A periodic criterion for k-reflectionlessness (no (H1))

For a 1-periodic locally finite ν and a 1-periodic Lipschitz G (constant L) put
 Π_ν(G) := ∬_{[0,1)²} Φ₁(x−y)(G(x) − G(y)) dν(x)dν(y),
with the integrand set to 0 on the diagonal x = y (for x ≠ y in [0,1), x − y ∈ (−1,1)∖{0}). The integrand is bounded: since G is
periodic, |G(x)−G(y)| = |G(x) − G(y+j)| ≤ L|x−y−j| for every j ∈ ℤ, so |G(x)−G(y)| ≤ L d(x−y), and by Lemma 1(d)
|Φ₁(x−y)(G(x)−G(y))| ≤ L(2d^{1−β} + C₀d) ≤ L(2 + C₀). Extended by 0 where x−y ∈ ℤ, the integrand is a bounded Borel function on
ℝ² that is 1-periodic in each variable; by (P0), Π_ν(G) can be computed on [a,a+1)² for any a.

**Lemma 2.** Let ν be a 1-periodic locally finite Borel measure on ℝ with Π_ν(G) = 0 for every 1-periodic Lipschitz G. Then ν is
k-reflectionless.

*Proof.* With M := ν([0,1)), ν([n,n+1)) = M for all n, so ∫(1+|t|)^{−1−β}dν ≤ M Σ_n (1+max(|n|−1,0))^{−1−β} < ∞: ν has
restricted growth. Let g ∈ Lip₀(ℝ) with ∫g dν = 0; we show ℓ_ν(g) = 0.

Fix a ∈ (0,1) with ν({a}) = 0 (the atoms are countable); then ν({a+j}) = 0 for all j. Let C_j := [a+j, a+j+1), and for t ∈ ℝ let
i(t) be the integer with t ∈ C_{i(t)}. Fix an integer R₁ ≥ 1 with supp g ⊂ (a−R₁, a+R₁), and let G(x) := Σ_{j∈ℤ} g(x+j). For x in
a bounded set only finitely many terms are non-zero; G is 1-periodic, bounded and locally Lipschitz with a uniform constant, hence
Lipschitz; let L_G be its constant. For y ∈ C₀, g(y+j) ≠ 0 forces y+j ∈ (a−R₁, a+R₁), hence j ∈ {−R₁, …, R₁−1}. For integers
N ≥ N₀ := 3R₁ + 4 let J_N := (a−N, a+N) and M_N := N − R₁ − 1 (so M_N ≥ 2R₁ + 3).

*Step 1.* By Lemma `lem:local`(b) with J = J_N (bounded, open, dist(supp g, ℝ∖J_N) ≥ N − R₁ > 0):
ℓ_ν(g) = D_N + ∫_{ℝ∖J_N} k(gν) dν, D_N := ½∬_{J_N×J_N} k(t−τ)[g(τ)−g(t)] dν(t)dν(τ) (absolutely convergent). The same lemma with
J = J_{N₀} gives k(gν) ∈ L¹(ℝ∖J_{N₀}, ν); since ℝ∖J_N ⊂ ℝ∖J_{N₀} and 1_{ℝ∖J_N} → 0 pointwise, dominated convergence gives
∫_{ℝ∖J_N} k(gν)dν → 0. So it suffices to prove D_N → 0.

*Step 2 (cells).* Since ν({a−N}) = 0, J_N = ⋃_{i=−N}^{N−1} C_i up to a ν-null set. The integrand of D_N being absolutely
integrable on J_N², D_N = Σ_{i,j=−N}^{N−1} D_N(i,j), where D_N(i,j) := ½∬_{C_i×C_j} k(t−τ)[g(τ)−g(t)] dν(t)dν(τ) converges
absolutely. Substituting t = x+i, τ = y+j (x, y ∈ C₀) and using the 1-periodicity of ν,
 D_N(i,j) = ½∬_{C₀×C₀} k(x−y+i−j)[g(y+j) − g(x+i)] dν(x)dν(y).
Group the pairs by m = i−j. For fixed m the admissible j form the integer interval Λ_m = [max(−N, −N−m), min(N−1, N−1−m)], which
contains [−N+|m|, N−1−|m|]; the corresponding i = j+m form Λ_m + m, which contains the same interval. If |m| ≤ M_N, this interval
contains [−R₁−1, R₁] ⊃ {−R₁, …, R₁−1}, so for x, y ∈ C₀, Σ_{j∈Λ_m} g(y+j) = G(y) and Σ_{j∈Λ_m} g(x+j+m) = G(x). Summing the
finitely many absolutely integrable integrands of D_N(j+m, j), j ∈ Λ_m (we never split an integrand into two pieces):
 Σ_{j∈Λ_m} D_N(j+m, j) = ½∬_{C₀²} k(x−y+m)[G(y) − G(x)] dν(x)dν(y)  (|m| ≤ M_N).
Hence D_N = ½∬_{C₀²} Φ^{(M_N)}(x−y)[G(y)−G(x)] dν(x)dν(y) + Q_N, where Q_N := Σ_{|m|>M_N} Σ_{j∈Λ_m} D_N(j+m, j) (on the
diagonal x = y the first integrand vanishes, since k(0) = 0 and G(y) − G(x) = 0).

*Step 3.* As N → ∞, Φ^{(M_N)}(x−y) → Φ₁(x−y) for x ≠ y (Lemma 1(c)), and |Φ^{(M_N)}(x−y)[G(y)−G(x)]| ≤
(2d(x−y)^{−β} + C₀)L_G d(x−y) ≤ L_G(2+C₀) (Lemma 1(d)). By dominated convergence on the finite measure space (C₀², ν⊗ν), the first
term of D_N tends to ½∬_{C₀²}Φ₁(x−y)[G(y)−G(x)]dν dν = −½Π_ν(G) = 0 (Π_ν computed on C₀², see above).

*Step 4.* Undoing the substitution, Q_N = ½∬_{P_N} k(t−τ)[g(τ)−g(t)] dν(t)dν(τ), P_N := ⋃{C_i × C_j : −N ≤ i, j ≤ N−1,
|i−j| > M_N}. On P_N, |t−τ| ≥ |i(t)−i(τ)| − 1 ≥ M_N ≥ 1, so |k(t−τ)| ≤ 1; P_N ⊂ [a−N, a+N)² has finite ν⊗ν-measure. So both
halves converge absolutely, and renaming the variables in the half containing g(t) (P_N is symmetric, k is odd):
Q_N = ∬_{P_N} k(t−τ) g(τ) dν(t)dν(τ). If g(τ) ≠ 0 then |i(τ)| ≤ R₁. Let O_N := {t ∈ [a−N, a+N) : |i(t)| > M_N + R₁}. For such τ,
the section P_N^τ = {t ∈ [a−N,a+N) : |i(t)−i(τ)| > M_N} contains O_N, and Δ(τ) := P_N^τ ∖ O_N ⊂ {t : M_N − R₁ < |i(t)| ≤ M_N + R₁},
a union of at most 4R₁ cells, so ν(Δ(τ)) ≤ 4R₁M. By Fubini (bounded integrand, finite measure),
 Q_N = ∫_{O_N} k(gν)(t) dν(t) + ∫ g(τ) ∫_{Δ(τ)} k(t−τ) dν(t) dν(τ).
The second term is at most ‖g‖_{L¹(ν)}·4R₁M·M_N^{−β} → 0. For the first, O_N ⊂ {|t−a| ≥ M_N + R₁} ⊂ ℝ∖J_{N₀} (as
M_N + R₁ = N − 1 ≥ N₀) and 1_{O_N} → 0 pointwise; since k(gν) ∈ L¹(ℝ∖J_{N₀}, ν), dominated convergence gives → 0. (This is the only
place where ∫g dν = 0 enters, through Lemma `lem:local`(b).)

So D_N → 0, and ℓ_ν(g) = 0. ∎

*Remark.* The proof never integrates |k| against ν⊗ν near the diagonal: near the diagonal the kernel only appears multiplied by a
difference G(y) − G(x) or g(τ) − g(t). No (H1) is used.

---------------------------------------------------------------------------------------------------------------------------

## 3. The rearrangement class and existence of a minimizer

Let 𝒯 := {T : ℝ → ℝ nondecreasing, T(x+1) = T(x) + 1 for all x}. For T ∈ 𝒯 and x ∈ [0,1], T(0) ≤ T(x) ≤ T(1) = T(0)+1; hence
|T(x) − x − T(0)| ≤ 1 on ℝ, T is Borel, preimages of bounded sets are bounded, and for x, y ∈ [0,1), T(x) − T(y) ∈ [−1,1].

Fix a 1-periodic locally finite Borel measure ν₀ ≠ 0, M := ν₀([0,1)) > 0.

**Lemma 3.** Let T ∈ 𝒯.
(a) T#ν₀ is 1-periodic and locally finite. For every half-open interval C of length 1, T^{−1}(C) is a half-open interval of
length 1; in particular (T#μ)(C) = μ([0,1)) for every 1-periodic locally finite μ.
(b) For every bounded Borel H : ℝ² → ℝ that is 1-periodic in each variable,
∬_{[0,1)²} H(T(x),T(y)) dν₀(x)dν₀(y) = ∬_{C×C} H(u,v) d(T#ν₀)(u) d(T#ν₀)(v) for every half-open interval C of length 1.
(c) For every q, J_q := T^{−1}({q}) is an interval (possibly empty) no two points of which are at distance ≥ 1, and
T^{−1}({q+j}) = J_q + j.

*Proof.* (a) T(x) ∈ E + 1 ⟺ T(x−1) ∈ E, so T^{−1}(E+1) = T^{−1}(E) + 1; with the periodicity of ν₀ this gives periodicity, and
local finiteness follows from the boundedness of preimages. I := T^{−1}(C) is convex (T monotone), and the sets I + j = T^{−1}(C+j),
j ∈ ℤ, partition ℝ because the C + j do; so I ≠ ∅. If sup I < inf I + 1, the points of (sup I, inf I + 1) would be covered by no
I + j; I and I + 1 are disjoint, so sup I ≤ inf I + 1; hence sup I = inf I + 1, and exactly one endpoint belongs to I (if both,
I ∩ (I+1) ≠ ∅; if neither, inf I + 1 is not covered). The last claim follows from (P0).
(b) (T#ν₀)|_C = T#(ν₀|_I) with I = T^{−1}(C), so the right side equals ∬_{I×I} H(T(x),T(y)) dν₀dν₀; the integrand is 1-periodic in
each variable because T(x+1) = T(x)+1; apply (P0) in each variable.
(c) If x < x′ are in J_q with x′ − x ≥ 1, then q = T(x′) ≥ T(x+1) = q + 1. ∎

Define 𝓔(T) := ½∬_{[0,1)²} F(T(x) − T(y)) dν₀(x)dν₀(y), T ∈ 𝒯. It is finite, |𝓔(T)| ≤ ½‖F‖_∞M², invariant under T ↦ T + c
(c ∈ ℝ), and by Lemma 3(b) it depends only on T#ν₀ (it equals ½∬_{C²}F(u−v)d(T#ν₀)² for any cell C); by (P0) it can be computed
with [0,1)² replaced by I×I for any half-open interval I of length 1.

**Lemma 3′ (existence).** There is T ∈ 𝒯 with 𝓔(T) = m\* := inf_{𝒯} 𝓔.

*Proof.* m\* ≥ −½‖F‖_∞M² > −∞. Let T_n ∈ 𝒯 with 𝓔(T_n) → m\*; replacing T_n by T_n − T_n(0) we may assume T_n(0) = 0, so
|T_n(x)| ≤ |x| + 1. By Helly's selection theorem (applied on [−k, k], k = 1, 2, …, with a diagonal argument) a subsequence converges at
every point of ℝ to a nondecreasing T, and T(x+1) = lim(T_n(x) + 1) = T(x) + 1, so T ∈ 𝒯. Since F is continuous and bounded,
F(T_n(x)−T_n(y)) → F(T(x)−T(y)) for all (x,y), with |·| ≤ ‖F‖_∞; dominated convergence on ([0,1)², ν₀⊗ν₀) gives
𝓔(T_n) → 𝓔(T). ∎

---------------------------------------------------------------------------------------------------------------------------

## 4. Minimizers are k-reflectionless

**Proposition 4.** If T ∈ 𝒯 minimizes 𝓔, then ν := T#ν₀ is k-reflectionless.

*Proof.* Let G be 1-periodic and Lipschitz with constant L > 0. For |ε| < 1/(2L), φ_ε := id + εG satisfies
φ_ε(x) − φ_ε(y) ≥ (1 − |ε|L)(x−y) > 0 for x > y and φ_ε(x+1) = φ_ε(x) + 1, so φ_ε∘T ∈ 𝒯 and e(ε) := 𝓔(φ_ε∘T) ≥ e(0).
For x, y ∈ [0,1) write z = T(x) − T(y) ∈ [−1,1] and h = G(T(x)) − G(T(y)); then e(ε) = ½∬_{[0,1)²} F(z + εh) dν₀dν₀, and
|h| ≤ L d(z) (as in §2). If d(z) = 0 then h = 0 and the difference quotient (F(z+εh) − F(z))/ε is 0. If d(z) > 0 then
z ∈ (−1,1)∖{0}, |εh| ≤ d(z)/2, every ζ on the segment [z, z+εh] satisfies d(ζ) ≥ d(z)/2 > 0 (d is 1-Lipschitz), and by
Lemma 1(c),(d) and the mean value theorem
 |(F(z+εh) − F(z))/ε| ≤ |h|·(2^{1+β}d(z)^{−β} + C₀) ≤ L(2^{1+β} + C₀),
while the quotient tends to F′(z)h = −Φ₁(z)h as ε → 0. By dominated convergence, e is differentiable at 0 and
 e′(0) = −½∬_{[0,1)²} H(T(x), T(y)) dν₀(x)dν₀(y), H(u,v) := Φ₁(u−v)(G(u) − G(v)) (H := 0 where u − v ∈ ℤ).
Since e has a minimum at the interior point ε = 0, e′(0) = 0. H is bounded, Borel and 1-periodic in each variable (§2), so by
Lemma 3(b) with C = [0,1), Π_ν(G) = ∬_{[0,1)²} H dν dν = 0. As G was arbitrary, Lemma 2 shows that ν is k-reflectionless. ∎

---------------------------------------------------------------------------------------------------------------------------

## 5. A minimizer does not merge mass at a point

**Lemma 5.** Let T ∈ 𝒯 minimize 𝓔 and ν := T#ν₀. Then for every q ∈ ℝ the restriction ν₀|_{J_q}, J_q = T^{−1}({q}), is either
0 or a single point mass.

*Proof.* Suppose not, for some q. The distribution function u(z) := ν₀(J_q ∩ (−∞, z]) is nondecreasing, right-continuous, with
limits 0 and m := ν₀(J_q) > 0; if it took only the values 0 and m, then ν₀|_{J_q} = mδ_{z₀}, z₀ := inf{z : u(z) = m}. Hence there is
z with m₁ := ν₀(D) > 0 and m₂ := ν₀(U) > 0, where D := J_q ∩ (−∞, z], U := J_q ∩ (z, ∞).

ν({q}) = ν₀(J_q) = m₁ + m₂ > 0, and ν ≠ 0 is k-reflectionless (Proposition 4; ν([0,1)) = M > 0). By **Theorem IP\***, q is an
isolated point of supp ν: there is η ∈ (0, ¼) with ν((q−η, q+η)∖{q}) = 0.

*A normalized minimizer.* I₋ := T^{−1}((q−η, q)) and I₊ := T^{−1}((q, q+η)) are intervals with ν₀(I_±) = ν((q−η,q)) resp.
ν((q,q+η)) = 0. Define T̃ := T, except T̃ := q + j − η on I₋ + j and T̃ := q + j + η on I₊ + j (j ∈ ℤ); note I_± + j =
T^{−1}((q∓η, q) + j) resp. T^{−1}((q, q+η) + j) by equivariance. The points to the left of I₋ have T ≤ q − η, those to the right of
I₊ have T ≥ q + η, and the intervals (q+j−η, q+j+η) are pairwise disjoint (η < ¼); so T̃ ∈ 𝒯. As T̃ = T outside a ν₀-null set,
T̃#ν₀ = ν and 𝓔(T̃) = m\*. Moreover, for every j, T̃(x) ∈ (q+j−η, q+j+η) ⟺ T̃(x) = q + j ⟺ x ∈ J_q + j (the modified values are
q + j ± η, and T̃^{−1}({q+j}) = T^{−1}({q+j}) = J_q + j by Lemma 3(c)). Since T̃ is nondecreasing, every x to the left of J_q + j
has T̃(x) ≤ q + j − η and every x to the right has T̃(x) ≥ q + j + η.

*The competitor.* For 0 < δ < min(η/2, ¼) let T_δ := T̃ outside ⋃_j (J_q + j), and for x ∈ J_q + j let T_δ(x) := q + j − δ if
x − j ≤ z and T_δ(x) := q + j + δ if x − j > z. Then T_δ is nondecreasing (inside each J_q + j it is a step from q+j−δ to q+j+δ, and
outside it is ≤ q+j−η resp. ≥ q+j+η) and T_δ(x+1) = T_δ(x)+1, so T_δ ∈ 𝒯.

*Energy difference.* Let C′ be a half-open interval of length 1 with J_q ⊂ C′ (C′ = [b, b+1) if b := inf J_q ∈ J_q, and
C′ = (b, b+1] otherwise; Lemma 3(c)). Then (J_q + j) ∩ C′ = ∅ for j ≠ 0. Compute 𝓔(T_δ) and 𝓔(T̃) on C′×C′ (§3), and let
R := C′∖J_q, on which T_δ = T̃. Pairs in R×R contribute equally; pairs in D×D and U×U have T_δ(x) − T_δ(y) = 0 = T̃(x) − T̃(y);
pairs in D×U and U×D have T_δ(x) − T_δ(y) = ∓2δ instead of 0; and, F being even, the pairs in J_q×R and R×J_q together contribute
∫_{J_q}[Ψ(T_δ(x)) − Ψ(q)]dν₀(x) with Ψ(w) := ∫_R F(w − T̃(y)) dν₀(y). Hence
 𝓔(T_δ) − 𝓔(T̃) = m₁m₂[F(2δ) − F(0)] + m₁[Ψ(q−δ) − Ψ(q)] + m₂[Ψ(q+δ) − Ψ(q)].
For y ∈ R, y ∉ ⋃_j(J_q + j), so T̃(y) ∉ ⋃_j(q+j−η, q+j+η); for |w − q| ≤ η/2 this gives d(w − T̃(y)) ≥ η/2, and on
{ζ : d(ζ) ≥ η/2} the function F is C¹ with |F′| ≤ 2(η/2)^{−β} + C₀ (Lemma 1(c),(d)). By the mean value theorem, for each y,
|F(q ± δ − T̃(y)) − F(q − T̃(y))| ≤ (2^{1+β}η^{−β} + C₀)δ, so |Ψ(q±δ) − Ψ(q)| ≤ ν₀(R)(2^{1+β}η^{−β} + C₀)δ. Further
F(2δ) − F(0) = f(2δ) − f(0) + F₀(2δ) − F₀(0) = −(2δ)^{1−β}/(1−β) + O(δ), by Lemma 1(b) (|F₀(2δ) − F₀(0)| ≤ 2δ·sup_{[0,1/2]}|F₀′|).
So 𝓔(T_δ) − 𝓔(T̃) ≤ −m₁m₂(2δ)^{1−β}/(1−β) + C δ with C independent of δ, which is negative for small δ > 0 because 1 − β < 1.
This contradicts 𝓔(T_δ) ≥ m\* = 𝓔(T̃). ∎

---------------------------------------------------------------------------------------------------------------------------

## 6. The main theorem (R2 and R1)

**Theorem 6.** Let β ∈ (0,1), and let ν₀ be a 1-periodic locally finite Borel measure on ℝ such that

 (★) every interval I ⊂ ℝ with ν₀(I) > 0 contains an atom of ν₀,

and whose non-atomic part (ν₀)_c is not zero. Let T ∈ 𝒯 minimize 𝓔 (Lemma 3′), ν := T#ν₀, S := supp ν, A := the set of atoms of
ν, A′ := Ā∖A, A″ := the points of A′ that are limits of atoms from the left and from the right. Then:
(i) ν is 1-periodic, locally finite and k-reflectionless.
(ii) The atoms of ν are the points T(p), p an atom of ν₀; T is injective on the atoms of ν₀; ν({T(p)}) = ν₀({p}).
(iii) The non-atomic part of ν is ν_c = T#(ν₀)_c, and ν_c([α, α+1)) = (ν₀)_c([0,1)) > 0 for every α ∈ ℝ.
(iv) Every atom of ν is an isolated point of S; every neighbourhood of every point of S contains an atom; S = Ā; int S = ∅.
(v) ν|_{A″} = ν_c; in particular ν(A″ ∩ [α, α+1)) = (ν₀)_c([0,1)) > 0 for every α, and statement (NS) fails for ν.

**Example (explicit ν₀).** Let ι : ℚ∩[0,1) → {1, 2, 3, …} be a bijection and
 ν₀ := m₁ + Σ_{n∈ℤ} Σ_{r∈ℚ∩[0,1)} 2^{−ι(r)} δ_{r+n}.
It is 1-periodic with ν₀([0,1)) = 2, its non-atomic part is m₁, and (★) holds: an interval of positive length contains a rational,
hence an atom, and a degenerate interval of positive mass is an atom. (Another admissible choice: Lebesgue measure on K + ℤ, K ⊂ [0,1)
a compact nowhere dense set of positive length, plus one atom of positive weight in each complementary interval of K + ℤ, with
summable weights per period: if ν₀(I) > 0 and I contains no atom, then |I ∩ K| > 0, so I contains two points of K, hence, K being
nowhere dense, a whole complementary interval of K, hence its atom.)

*Proof.* (i) Lemma 3(a) and Proposition 4.

(ii) If q is an atom of ν, then ν₀(J_q) = ν({q}) > 0, so by Lemma 5, ν₀|_{J_q} = wδ_p with w > 0; p is an atom of ν₀, T(p) = q
and ν({q}) = ν₀({p}). Conversely, for an atom p of ν₀, ν({T(p)}) ≥ ν₀({p}) > 0. If p ≠ p′ are atoms of ν₀ with T(p) = T(p′) = q,
then ν₀|_{J_q} is not a point mass, contradicting Lemma 5.

(iii) ν = T#(ν₀)_a + T#(ν₀)_c, where T#(ν₀)_a = Σ_p ν₀({p})δ_{T(p)} is purely atomic, and T#(ν₀)_c({q}) = (ν₀)_c(J_q) = 0 for every q,
because ν₀|_{J_q} is 0 or a point mass (Lemma 5). By uniqueness of the decomposition into a purely atomic and a non-atomic part,
ν_c = T#(ν₀)_c. (ν₀)_c is 1-periodic, so Lemma 3(a) gives ν_c([α,α+1)) = (ν₀)_c(T^{−1}([α,α+1))) = (ν₀)_c([0,1)).

(iv) By (i) and **Theorem IP\***, every atom of ν is an isolated point of S. Let x ∈ S and let U ∋ x be an open interval. Then
ν(U) > 0, so ν₀(T^{−1}(U)) > 0; T^{−1}(U) is an interval (T monotone), so by (★) it contains an atom p of ν₀, and T(p) ∈ U is an atom
of ν by (ii). Hence S ⊂ Ā, and S = Ā since A ⊂ S and S is closed. If a nonempty open interval U were contained in S, it would contain
an atom (take x ∈ U), which would then not be isolated in S. So int S = ∅.

(v) ν_c(ℝ∖S) = 0 and ν_c(A) = 0 (A is countable, ν_c has no atoms), so ν_c is carried by S∖A ⊂ Ā∖A = A′ (by (iv)). By Lemma 7 below,
A′∖A″ is countable, so ν_c(A′∖A″) = 0, and ν_c is carried by A″. Since A″ ∩ A = ∅, ν|_{A″} = ν_c|_{A″} = ν_c. By (iii),
ν(A″ ∩ [α,α+1)) = (ν₀)_c([0,1)) > 0. ∎

**Lemma 7 (elementary).** For any countable A ⊂ ℝ, the set of points of A′ = Ā∖A that are not limits of points of A from the left is
countable; likewise from the right. Hence A′∖A″ is countable.

*Proof.* For such x choose l_x < x with (l_x, x) ∩ A = ∅; the interval is open, so (l_x, x) ∩ Ā = ∅. If x < x′ are two such points,
then x ∈ Ā, so x ∉ (l_{x′}, x′), i.e. x ≤ l_{x′}, and (l_x, x) ∩ (l_{x′}, x′) = ∅. A family of pairwise disjoint nonempty open
intervals is countable. ∎

**Conclusion.** With the explicit ν₀ above, for every β ∈ (0,1), ν = T#ν₀ is a 1-periodic k-reflectionless measure; its support has
empty interior; its non-atomic part T#m₁ has mass 1 in every period [α, α+1); hence **R2**. The same ν satisfies
ν(A″ ∩ [0,1)) = 1 > 0, hence **R1**: (NS) is false. No hypothesis beyond the definitions is used.

---------------------------------------------------------------------------------------------------------------------------

## 7. Bookkeeping: every limit interchange, every Fubini/Tonelli, and where hypotheses enter

* Lemma 1: locally uniform convergence of the series for F and for F′ (explicit majorants βz²(m/2)^{−1−β}, 2|z|β(m/2)^{−1−β}).
* Lemma 2: Step 1 — dominated convergence with the ν-integrable majorant |k(gν)|1_{ℝ∖J_{N₀}} (integrability from Lemma `lem:local`(b),
  which uses only restricted growth and ∫g dν = 0). Step 2 — a finite sum of absolutely convergent integrals (absolute convergence of
  D_N is part of Lemma `lem:local`(b): |k(t−τ)||g(τ)−g(t)| ≤ Lip(g)|t−τ|^{1−β} on a bounded set); integrands are summed, never split.
  Step 3 — dominated convergence with the constant majorant L_G(2+C₀) on the finite measure space (C₀², ν⊗ν). Step 4 — Fubini for a
  function bounded by ‖g‖_∞ on a set of finite ν⊗ν-measure; dominated convergence as in Step 1.
* Lemma 3′: dominated convergence with the constant majorant ‖F‖_∞ on ([0,1)², ν₀⊗ν₀).
* Proposition 4: dominated convergence for difference quotients with the constant majorant L(2^{1+β}+C₀).
* Lemma 5: only finite sums/differences of integrals of bounded functions over ([0,1)-cells)², and a pointwise mean value estimate.
* No step integrates |k(t−τ)| against ν⊗ν over a neighbourhood of the diagonal, so (H1) is never needed; the only paper results used
  in the proofs of R1/R2 are Lemma `lem:local`(b) and Theorem IP\*, both without (H1) and without (†).

---------------------------------------------------------------------------------------------------------------------------

## 8. Remarks

**(a) Consequences in ℝ^d.** By Theorem A (verified, first pass), for s = d−1+β the product μ = m_{d−1}⊗ν with ν of Theorem 6 is a
reflectionless measure for the s-Riesz transform (diffuse, restricted growth), invariant under the translations by e_d, whose support
ℝ^{d−1}×S has empty interior, and which gives positive (indeed infinite) mass to the union of the hyperplanes ℝ^{d−1}×{x}, x ∈ A″,
at which weighted hyperplanes accumulate from both sides. The abstract of the paper lists as open "whether a reflectionless product
measure can give positive mass to the hyperplanes at which weighted hyperplanes accumulate from both sides"; by Theorem 6 it can.
Whether the part of μ carried by these hyperplanes is singular with respect to m_d, which would give a reflectionless product measure
whose singular part is not purely atomic (the remaining sub-question after Problem `prob:mixed`), is not decided here; see (d).

**(b) Periodic mixed measures (a rigorous version of the configurations behind §`subsec:mixed`).** Take ν₀ := m₁ + b Σ_{n∈ℤ} δ_{n+1/2},
b > 0. The proof of Theorem 6(i)–(iii) applies verbatim ((★) is not needed there): the minimizer ν = T#ν₀ is 1-periodic, k-reflectionless,
has exactly one atom per period, of weight b, at p_n := T(n+½), and non-atomic part T#m₁ of mass 1 per period. By IP\*, p_n is isolated
in S. Let K_n := S ∩ (p_n, p_{n+1}). If K_n contained two points with a point of ℝ∖S between them, the component of ℝ∖S containing that
point would be a bounded gap with endpoints in [min K_n, max K_n] ⊂ (p_n, p_{n+1}), neither of which is an atom — impossible by
Theorem T\*(iii). So the closure of K_n is a closed interval I_n ⊂ (p_n, p_{n+1}) (the atoms are isolated, so a gap separates I_n
from p_n and p_{n+1}); it is nondegenerate, since it carries non-atomic mass 1. By Corollary AC\*, ν|_{int I_n} = ρ dt with ρ
continuous and positive, and the endpoints of I_n are not atoms. So ν = Σ_n (b δ_{p_n} + ρ 1_{I_n} dt): **for every b > 0 there is a
periodic k-reflectionless "slab + atom" measure**, which answers the sub-question "whether there are periodic examples" of mixed
measures stated after Problem `prob:mixed` (existence only; shape and symmetry are not determined here, and I did not try to identify
these minimizers with the numerical solutions of §`subsec:mixed`). This remark uses T\*(iii) and AC\* (both verified, no (H1)).

**(c) Families.** Theorem 6 applies to every ν₀ with (★) and (ν₀)_c ≠ 0, e.g. arbitrary positive summable weights on the rationals, or
fat-Cantor reference measures; the atoms of ν keep the weights of ν₀. I make no claim about uniqueness of the minimizer, about which
reflectionless measures arise this way, or about the Lebesgue measure of S.

**(d) What is not determined.** Whether ν_c is singular or absolutely continuous with respect to m₁ (equivalently, whether S = Ā has
positive length where ν_c lives), whether ν satisfies (H1) (Lemma H1-loc of the paper stays open; it is not needed here), and the
behaviour of the field at the points of A″ are not determined by this argument.

**(e) Convexity (not used).** F is convex on [0,1] (F″ = −Φ₁′ > 0 there), and for x, y ∈ [0,1) with y ≤ x, T(x) − T(y) ∈ [0,1]
is linear along T_s = (1−s)T₀ + sT₁; hence 𝓔 is convex on 𝒯. This is the periodic, rearrangement-class form of the
displacement convexity behind Theorem `thm:MP` of the paper. The proof above uses only existence of a minimizer, its first variation and
the splitting argument; convexity would be the natural tool for uniqueness questions, which I did not pursue.

**(f) Relation to the heuristics in the audit record.** The ninth pass recorded a conditional route (finite levels of a fat Cantor set
with one atom per hole, uniform bounds "Lemma C_unif", and a weak limit). The present route needs no finite levels, no uniform bounds and
no weak-limit lemma: the minimization over the rearrangement class produces the measure directly, and the structure (gaps around atoms,
nowhere density) is forced a posteriori by Theorem IP\*. I did not consult any write-up of those passes (none is in the packet).

**(g) Points a hostile reader should check** (I checked each): (1) the minimizer may a priori collapse mass — excluded by Lemma 5, which
needs IP\* only for the already-reflectionless ν; (2) the first variation is taken in the class for both signs of ε, so it vanishes;
(3) the passage from the periodic first variation to the paper's pairing (Lemma 2) is exact, with the mean-zero condition used only
for the far field; (4) the energy is finite because F is continuous and periodic (no self-interaction singularity: F(0) is finite,
consistent with k(0) = 0); (5) atoms of ν₀ cannot be split by a monotone map and are not merged by the minimizer (Lemma 5 again).

**(h) Consistency with §15 of the paper (not used in the proofs).** For ν of Theorem 6, A is relatively open in S (atoms are isolated),
so A′ = S∖A is closed; it is nowhere dense (int S = ∅) and carries ν_c, and the atoms accumulate from both sides at ν_c-almost every
point of it. This is exactly the configuration that §15 says no result of the paper excludes ("a closed nowhere dense set, possibly of
positive length, that carries a part of ν without atoms, with isolated atoms in its complementary intervals that accumulate at each
of its points from both sides"). Also, the paper states (one-pass, Corollary `cor:structureH1free`) that (NS) is equivalent to
ν = Σ_{a∈A} ν({a})δ_a + ρ1_{int supp ν}dt; with int S = ∅ this would make ν purely atomic, whereas ν_c ≠ 0. The proof of R1 above
does not use this equivalence.

---------------------------------------------------------------------------------------------------------------------------

## 9. Numerics (evidence only; not used in any proof)

Code: `code_blind_J/rearr_min.py` (numpy, one thread, every run under 10 minutes; logs `run_a.log`, `run_b.log`, and `run0.log`).
`run0.log` is a first run of the n = 200 case with the unattainable tolerance 10⁻¹². It took 200 steps and reached residual 7.9e−11,
with the same configuration as below.

*Model.* The discrete analogue of §§3–5. Per period, the reference measure has n light atoms of weight 1/n (a discretized Lebesgue
part) and heavy atoms at the dyadic reference positions (2k−1)/2^ℓ, ℓ = 1, …, L, of weight c·2^{−ℓ}, with c = 0.4. The cyclic order
of all atoms is fixed (the discrete version of the class 𝒯). E = ½Σ_{i≠j} w_i w_j F(x_i − x_j) is minimized over ordered configurations
0 = x₀ < … < x_{n−1} < 1; E is convex there. The method is damped Newton with an order-preserving Armijo line search. Φ₁, F and F″ are
evaluated with 40 direct terms plus an Euler–Maclaurin tail. Finite differences confirm F′ = −Φ₁ and F″ = −Φ₁′, and F(u) = F(1−u)
holds to 10⁻¹⁵. The reported residual is max_i |Σ_{j≠i} w_j Φ₁(x_i − x_j)|; it vanishes exactly at a critical point, and a critical
point is k-reflectionless by Lemma 2, which reduces in this setting to the paper's Lemma `lem:periodic`(v).

| β | L | n | Newton steps | residual | light–light spacing min / median | (mean gap)/w, levels 1..L | total gap length next to heavy atoms |
|---|---|---|---|---|---|---|---|
| 0.5 | 3 | 200 | 7 | 1.4e−10 | 3.15e−3 / 3.28e−3 | 0.278, 0.292, 0.317 | 0.355 |
| 0.5 | 3 | 400 | 9 | 2.6e−12 | 1.57e−3 / 1.65e−3 | 0.271, 0.279, 0.294 | 0.338 |
| 0.5 | 3 | 800 | 120 (time cap) | 1.5e−8 | 7.87e−4 / 8.23e−4 | 0.267, 0.272, 0.281 | 0.328 |
| 0.3 | 3 | 400 | 8 | 1.7e−14 | 1.57e−3 / 1.61e−3 | 0.290, 0.296, 0.308 | 0.357 |
| 0.7 | 3 | 400 | 10 | 2.8e−14 | 1.58e−3 / 1.68e−3 | 0.252, 0.262, 0.280 | 0.318 |
| 0.5 | 4 | 400 | 200 (step cap) | 1.6e−8 | 1.40e−3 / 1.48e−3 | 0.241, 0.248, 0.261, 0.285 | 0.414 |
| 0.5 | 1 | 800 | 11 | 1.3e−14 | 1.045e−3 / 1.049e−3 | 0.355 | 0.142 |

The residuals should be read against the size of the individual terms, which is about 1–13.

*Observations.*
1. The constrained minimizers are equilibria, with residual at most 2·10⁻⁸; this is the discrete form of Proposition 4.
2. Every heavy atom sits in a two-sided gap of length about (0.24–0.36)·w, symmetric in these symmetric configurations. For fixed L the
   gap lengths are stable under refinement of the light part: at level 1 and β = ½ they are 0.0557, 0.0542 and 0.0534 for n = 200, 400
   and 800. This is consistent with Lemma 5 and Theorem IP\* in the continuum limit.
3. The light atoms keep nearly uniform spacings (min/median ≥ 0.94), so nothing collapses.
4. The case L = 1 is the discrete form of Remark 8(b): one atom per period and a single "slab" of light atoms.

*Limits of the evidence.* Each discrete model has finitely many heavy atoms per period, so in it A′ = ∅; the numerics do not probe A″,
and they say nothing about the singular or absolutely continuous character of ν_c in Theorem 6.

---------------------------------------------------------------------------------------------------------------------------

## 10. Access disclosure

* **Files opened:** only the five packet files in `/tmp/n060_blindJ/`, the paper in part (see the header).
* **Not accessed:** no file under `/workspace` or elsewhere was opened, listed or searched. No git command was run, and no web
  source was consulted; Helly's theorem and the other classical facts are textbook material.
* **Directories listed:** `/tmp/n060_blindJ/out/` and `/tmp/n060_blindJ/out/code_blind_J/` (my own output).
* **Text from outside the packet that I saw anyway:** the session context shown to me automatically, which I did not act on. It
  consisted of generic tool and skill descriptions, a one-line git status of the default workspace (branch `main`, one commit ahead of
  its remote), and a "workspace path /workspace" label printed by the search tool around its results on the packet file. No content of
  any file outside the packet was seen.
* **Writes:** only `/tmp/n060_blindJ/out/blind_reconstruction_J.md` and `/tmp/n060_blindJ/out/code_blind_J/`, which contains
  `rearr_min.py` and three run logs.
