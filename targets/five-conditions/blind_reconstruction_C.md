# Blind reconstruction C (level 1) — five-conditions

Role: blind reconstructor, **level 1** (only hypotheses + claimed conclusions). Date 2026-12-06.
Read: `targets/ROLES.md`; `NOTE.md` §§1–3 only; the source TeX `data/src/P011/main.tex` (Haar functions l. 174–184,
Thms 0.2/0.3 l. 310–372, (1.1)–(1.3) l. 425–500, §2 l. 528–740, §3 l. 756–880).
Not opened: `constructor_A.md`, `constructor_B.md`, `audit_hostile*.md`, `blind_reconstruction*.md`, `AUDIT.md`, any code
in the target folder. Scratch (not in the repo): `/tmp/brC_fivecond/{c1_check.py, bookkeeping.py, ntv_exact.py,
chain_b.py, random_tests.py}`.
Known facts used: (K1) (re-derived below for two blocks), (K2), (K3) as stated in the task.

## Verdicts

| claim | verdict |
|---|---|
| (C1) v ≡ 1, w = (3/4)x^{-1/4} has fail-set {1.1, 1.2} | **VALID** |
| (C2) mirror has fail-set {1.1, 1.3}; gluing; 13 realised / 7 impossible / 12 open | **VALID** (one caveat on how (K3) is used, §2) |
| (C3a) (N3) ⟺ {(1.1),(1.2),(T0-2)} ⇏ (T0-1) | **VALID** (uses the mirror of (K2)) |
| (C3b) (T0-2) + V < ∞ ⇒ (T0-1), constant T'(1+√(2V)+4V) | **INVALID as stated** (explicit counterexample, §4). Adding (1.2) fixes it: C_{T1} ≤ 2√(C_{1.2}·C_{T2}·V) |
| (C3c) C_{T1} ≤ 4C_{1.2} + 4√(C_{1.2}M) | **VALID**, using the definitions of x, m, s and M stated in §5; the 4C_{1.2} term is sharp |

## 0. Conventions and two identities

Dyadic intervals; ⟨f⟩_I = |I|^{-1}∫_I f; Δ_I f = ⟨f⟩_{I−} − ⟨f⟩_{I+}; v(I) = ∫_I v. Source Haar functions (TeX l. 180–183):
h_I = |I|^{-1/2}(χ_{I−} − χ_{I+}). Hence (f,h_I) = |I|^{-1/2}(f(I−) − f(I+)) = |I|^{1/2}Δ_I f/2, i.e.
|Δ_I f|²|I| = 4(f,h_I)² (checked symbolically).

Notation: a_I := |Δ_I v|/⟨v⟩_I ∈ [0,2] (because ⟨v⟩_{I±} ≥ 0 and their mean is ⟨v⟩_I); x_I := Δ_I v/(2⟨v⟩_I), so
⟨v⟩_{I±} = ⟨v⟩_I(1 ± x_I), |x_I| ≤ 1, a_I = 2|x_I|.
c_I := |Δ_I v||Δ_I w|/⟨v⟩_I = |I|^{-1}⟨w⟩_Iα_I (the (T0-1) coefficient); β_I := |Δ_I v||Δ_I w|/⟨w⟩_I = |I|^{-1}⟨v⟩_Iα_I
(the (T0-2) coefficient). Key symmetry: **c_I v(I) = β_I w(I) = |Δ_I v||Δ_I w||I| =: d_I.**
L(I) := Σ_{K⊆I} d_K; N_I := L(I) − d_I = Σ_{K⊊I} d_K (the Lemma 3.3 bilinear sum, with and without the top term K = I respectively).
C_{11}, C_{12}, C_{13}, C_{T1}, C_{T2} denote the best constants. For example (1.2) ⟺ Σ_{I⊆J}|Δ_I w|²⟨v⟩_I|I| ≤ C_{12}·w(J) for every J,
and (T0-1) ⟺ ∫_J F_J² v ≤ C_{T1}·w(J) with F_J := Σ_{I⊆J} c_I χ_I.

**Identity (E).** Expand the square, using χ_Iχ_K = χ_K for K ⊆ I:
∫_J (Σ_{I⊆J} c_I χ_I)² v = Σ_{I⊆J} c_I² v(I) + 2Σ_{I⊆J} c_I N_I = Σ_{I⊆J} c_I (2L(I) − d_I),
and the same with (β, w) in place of (c, v). (Checked exactly against brute-force leaf sums at every node of 300 random
trees.) In particular Σ_{I⊆J} c_I L(I) ≤ ∫_J F_J² v ≤ 2Σ_{I⊆J} c_I L(I).

**Identity (L).** Let G_I := Σ_{K⊆I} β_K χ_K. Then ∫_I G_I w = Σ_{K⊆I} β_K w(K) = L(I). By Cauchy–Schwarz and (T0-2) at J = I,
L(I) ≤ (C_{T2} v(I))^{1/2} w(I)^{1/2}. Likewise N_I = L(I−) + L(I+) ≤ √(C_{T2})(√(v(I−)w(I−)) + √(v(I+)w(I+))) ≤ √(C_{T2} v(I) w(I)).

**[0,1) versus ℝ.** For a pair on [0,1) with ⟨v⟩_{[0,1)} = ⟨w⟩_{[0,1)} = 1, extend by v = w = 1 off [0,1). Then Δ_J v = Δ_J w = 0
for every dyadic J ⊄ [0,1). For J ⊋ [0,1) each sum or integral equals its value at [0,1) while the right-hand side is
≥ its value at [0,1). So each condition holds on ℝ iff it holds for all dyadic J ⊆ [0,1). This is the normalisation
behind (K1).

## 1. (C1) — VALID

v ≡ 1, w(x) = (3/4)x^{-1/4} on [0,1). Normalisation: ⟨v⟩_{[0,1)} = 1 and ⟨w⟩_{[0,1)} = (3/4)·(4/3) = 1. Admissibility:
w ∈ L¹_loc, w > 0, and 0 < ⟨w⟩_I < ∞ for every I.

* **(1.3), (T0-1), (T0-2) hold**, with constant 0: Δ_I v = 0 for all I, so α_I = 0, c_I = β_I = 0, and every left-hand side
  is identically 0. This holds for both readings I ⊆ J and I ⊂ J.
* **(1.1) fails.** ⟨w⟩_{[0,h)} = h^{-1}(3/4)(4/3)h^{3/4} = h^{-1/4}, so ⟨v⟩_J⟨w⟩_J = 2^{n/4} → ∞ on J = [0,2^{-n}).
* **(1.2) fails.** With v ≡ 1 the (1.2) sum is S(J) := Σ_{I⊆J}|Δ_I w|²|I| = 4Σ_{I⊆J}(w,h_I)². Parseval in L²(J), with basis
  {|J|^{-1/2}χ_J} ∪ {h_I : I ⊆ J}, gives S(J) = 4(∫_J w² − |J|⟨w⟩_J²). Since ∫_0^h w² = (9/16)·2h^{1/2} = (9/8)h^{1/2},
  **S([0,h)) = 4(9/8 − 1)h^{1/2} = h^{1/2}/2 exactly**; in particular S([0,1)) = 1/2.
  The (1.2) ratio at J = [0,h) is |J|^{-1}S(J)/⟨w⟩_J = h^{-1/2}/2 / h^{-1/4} = **h^{-1/4}/2 = 2^{n/4}/2 → ∞**.
  Under the strict reading I ⊂ J the top term |Δ_{[0,h)}w|²h = (2^{5/4}−2)²h^{1/2} ≈ 0.1432h^{1/2} is removed. The ratio
  becomes ≈ 0.3568·2^{n/4}, which still diverges.
* Exact and numerical checks (`c1_check.py`). sympy gives ⟨w⟩_{[0,h)} = h^{-1/4}, ∫_0^h w² = 9√h/8, S = √h/2, and
  (w,h_I) − |I|^{1/2}Δ_I w/2 ≡ 0. Independently of Parseval, direct dyadic summation from closed-form averages
  ⟨w⟩_{[p,q)} = (q^{3/4} − p^{3/4})/(q − p) gives: levels 0–14 at 40 digits: 0.4971975176…; levels 0–24: 0.49991242…. The level
  ratios tend to 2^{-1/2} = 0.70710678…, as self-similarity predicts. Adding the geometric tail gives 0.49999999999999994.

Fail-set = {1.1, 1.2}. This is consistent with (K2), whose hypothesis (1.1) fails.

## 2. (C2) — VALID

**Mirror.** (1.1) and α_I are symmetric under v ↔ w; c_I ↔ β_I; and the (1.2) integrand/normalisation maps to the (1.3)
one, and (T0-1) to (T0-2). So (v,w) ↦ (w,v) swaps (1.2)↔(1.3) and (T0-1)↔(T0-2). Hence v = (3/4)x^{-1/4}, w ≡ 1 has fail-set
{1.1, 1.3}. Direct check: Δw ≡ 0 kills (1.2), (T0-1) and (T0-2); (1.3) and (1.1) fail by the computation of §1.

**Gluing (K1), re-derived for two blocks.** Put affine copies of two normalised pairs on [0,1/2) and [1/2,1). All five
conditions are invariant under dyadic affine maps (dilation and translation). At J = [0,1): ⟨v⟩ = ⟨w⟩ = 1 and Δ_J v = Δ_J w = 0.
So the J-term of every sum vanishes, the sums and integrals split over the two halves, and each ratio at [0,1) is ≤ the
maximum of the two blocks' constants. For (1.1), 1 ≤ each block's C_{11}, because the block's base interval has product 1.
Hence each glued constant equals the maximum over the blocks, and the fail-set of the glued pair is the union.
- {1.1,1.2,1.3} = {1.1,1.2} ∪ {1.1,1.3} (from (C1) and its mirror).
- {1.1,1.2,1.3,T1} = {1.1,1.3} ∪ {1.2,T1}.
- {1.1,1.2,1.3,T2} = {1.1,1.2} ∪ {1.3,T2}.

*Caveat (minor).* The two gluings that use (K3) need the (K3) realisations as pairs on [0,1). Normalising such a pair
by v ↦ v/⟨v⟩_{[0,1)}, w ↦ w/⟨w⟩_{[0,1)} multiplies all five constants by the same positive factor, so its fail-set does not
change. If a (K3) example lives only on ℝ, the transfer to [0,1) needs a separate check, because normalising blocks cut
from ℝ can inflate constants. I assume this is covered by "(K3) realised" plus "(K1)".

**Bookkeeping** (`bookkeeping.py`, exhaustive over all 32 subsets of {1.1, 1.2, 1.3, T1, T2}).
(K2) forbids every fail-set F with (1.2 ∈ F, 1.1 ∉ F, T1 ∉ F) or with (1.3 ∈ F, 1.1 ∉ F, T2 ∉ F).
- **Realised (13)** = the union-closure of the 8 sets in (K3) and the 2 new ones:
  ∅, {1.1}, {1.1,1.2}, {1.1,1.3}, {1.2,T1}, {1.3,T2}, {1.1,1.2,1.3}, {1.1,1.2,T1}, {1.1,1.3,T2}, {1.1,1.2,1.3,T1},
  {1.1,1.2,1.3,T2}, {1.2,1.3,T1,T2}, all five. The closure produces nothing beyond the 5 new sets listed in the claim.
- **Impossible by (K2) (7):** {1.2}, {1.3}, {1.2,1.3}, {1.2,T2}, {1.3,T1}, {1.2,1.3,T1}, {1.2,1.3,T2}. None of these is realised.
- **Open (12):** {T1}, {T2}, {T1,T2}, {1.2,T1,T2}, {1.3,T1,T2}, {1.1,T1}, {1.1,T2}, {1.1,T1,T2}, {1.1,1.2,T2}, {1.1,1.3,T1},
  {1.1,1.2,T1,T2}, {1.1,1.3,T1,T2}.

13 + 7 + 12 = 32. ✓

*Remark (beyond the claim).* Every open set contains T1 or T2. If {T1} were realised, its mirror {T2} would be too, and gluing
would then realise **all 12** open sets (checked by machine), for example {1.1,1.3,T1,T2} = {1.1,1.3,T2} ∪ {T1}. So the whole
table reduces to (N3), i.e. to whether the fail-set {T1} is realised.

## 3. (C3a) — VALID

(N3) asserts a pair with (1.1), (1.2), (1.3), (T0-2) and not (T0-1).
- ⇒: the same pair satisfies (1.1), (1.2), (T0-2) and not (T0-1).
- ⇐: given a pair with (1.1), (1.2), (T0-2) and not (T0-1), the mirror of (K2), (1.1) + (T0-2) ⇒ (1.3), gives (1.3) for that
  pair.

Equivalently, (N3) ⟺ the fail-set {T1} is realised. (1.2) cannot also be dropped: a pair with (1.1), (T0-2), not (T0-1) and
not (1.2) has fail-set {1.2,T1}, which is already realised by (K3).

## 4. (C3b) — INVALID as stated; correct with (1.2) added

Definition used: **V := sup_J w(J)^{-1} Σ_{I⊆J} (Δ_I v/⟨v⟩_I)² ⟨w⟩_I|I| = sup_J w(J)^{-1} Σ_{I⊆J} a_I² w(I)**, and T' := C_{T2}.

### 4.1 Counterexample: (T0-2) holds and V ≤ 2/3, but (T0-1) fails

Let J_k = [0,2^{-k}) and R_k = [2^{-k-1},2^{-k}) (the right half of J_k). Take v, w constant on each R_k, with:
- t_k = 2^{-⌊k/2⌋-2}, σ_0 = 1, σ_{k+1} = σ_k(1+t_k), and v|_{R_k} = σ_k(1−t_k). This gives ⟨v⟩_{J_k} = σ_k and a_{J_k} = 2t_k.
- q_k = 1 − 1/(4(k+2)), W_0 = 1, W_{k+1} = q_kW_k, and w|_{R_k} = 2^{k+1}W_k(1−q_k). This gives w(J_k) = W_k → 0,
  ⟨w⟩_{J_k} = 2^kW_k, and b_k := |Δ_{J_k}w|/⟨w⟩_{J_k} = 2(2q_k−1) ∈ [3/2, 2).

Both weights are positive and integrable, with ⟨v⟩_{[0,1)} = ⟨w⟩_{[0,1)} = 1. Every dyadic I ⊆ [0,1) is either some J_k or lies
inside some R_k, where nothing jumps. So only J = J_m matters.

Elementary bounds:
- 1 ≤ σ_k ≤ e^{Σt_j} = e, since Σ_j t_j = 1.
- log(1−y) ≥ −y − y² for 0 ≤ y ≤ 1/2, and H_{k+1} − 1 ≤ log(k+1), give W_k ≥ e^{−(π²/6−1)/16}(k+1)^{-1/4} ≥ 0.96(k+1)^{-1/4}.
- c_{J_k} = 2^kW_k·2t_k·b_k ≥ (3/4)2^{k/2}W_k.
- β_{J_k} = σ_k·2t_k·b_k ≤ e·2^{-⌊k/2⌋}.
- v(R_k) ≥ (3/8)2^{-k}.

The conditions:
* **(T0-1) fails at every J_m.** The coefficients are nonnegative, so F_{J_m} ≥ c_{J_k} on R_k. Hence
  ∫_{J_m}F²v ≥ Σ_{k≥m}(9/16)2^kW_k²·(3/8)2^{-k} = (27/128)Σ_{k≥m}W_k² ≥ 0.194·Σ_{k≥m}(k+1)^{-1/2} = ∞.
* **(T0-2) holds with C_{T2} ≤ 32e².** We have Σ_{j≥m}2^{-⌊j/2⌋} ≤ 4·2^{-⌊m/2⌋} ≤ 4√2·2^{-m/2}. So
  ∫_{J_m}G²w ≤ (Σ_{j≥m}β_j)²·w(J_m) ≤ 32e²2^{-m}W_m ≤ 32e²·v(J_m).
* **V ≤ 2/3.** w(J_m)^{-1}Σ_{k≥m}a_{J_k}²W_k ≤ Σ_k 4t_k² = 2/3. With v(J)-normalisation instead, the quantity is also bounded.
* Also: (1.3) holds with C_{13} ≤ (4/3)e²; (1.1) fails, since σ_k2^kW_k → ∞; (1.2) fails, since the single term I = J_k
  alone gives the ratio b_k²σ_k2^kW_k → ∞. The fail-set is {1.1,1.2,T1}, which is consistent with (K2)/(K3).
* The counterexample also works under the strict reading I ⊂ J.

So (T0-2) + V < ∞ does not imply (T0-1).

**No bound C_{T1} ≤ F(C_{T2}, V) exists, even among pairs satisfying all five conditions.** Truncate at depth N
(v ≡ σ_N, w ≡ 2^NW_N on J_N) to get P_N. Every P_N has all five constants finite, and the bounds C_{T2} ≤ 32e² and V ≤ 2/3 still
hold. But C_{T1}(P_N) ≥ 0.194·Σ_{k<N}(k+1)^{-1/2} ≥ 0.388(√(N+1) − 1) → ∞.

Exact rational evaluation (`chain_b.py`; all constants are suprema over all dyadic J; the identity (E) was checked against
brute force):

| N | C_{11} | C_{12} | C_{13} | C_{T1} | C_{T2} | V | T'(1+√(2V)+4V) | claimed bound |
|---|---|---|---|---|---|---|---|---|
| 8 | 3.8e2 | 1.1e3 | 1.193 | 38.94 | 18.385 | 0.5928 | 82.00 | holds |
| 16 | 8.8e4 | 3.1e5 | 1.256 | 98.90 | 23.438 | 0.5944 | 104.72 | holds |
| 32 | 4.9e9 | 1.8e10 | 1.256 | **203.82** | 24.104 | 0.5944 | 107.69 | **fails** (exact) |
| 64 | 1.8e19 | 6.9e19 | 1.256 | **376.32** | 24.108 | 0.5944 | 107.71 | fails |
| 128 | 2.8e38 | 1.1e39 | 1.256 | **658.50** | 24.108 | 0.5944 | 107.71 | fails |
| 256 | 7.9e76 | 3.1e77 | 1.256 | **1128.73** | 24.108 | 0.5944 | 107.71 | fails |

The observed growth is about N^{3/4}: the supremum sits at J_m with m ≈ N/9, giving ≈ Σ_{k=m}^N W_k²/W_m.

**Mirrored labels fail too.** The mirrored pair (w,v) has C_{T1} < ∞, V(w,v) = sup v(J)^{-1}Σ(Δw/⟨w⟩)²v(I) ≤ 8e < ∞, and
C_{T2} = ∞. So "(T0-1) + V ⇒ (T0-2)" fails as well.

V is therefore not a genuine relative-A_∞ condition in this non-doubling dyadic setting. In the example, v's relative
jumps are tiny while w(J_k)/w(J_0) ≈ k^{-1/4} against v(J_k)/v(J_0) ≈ 2^{-k}.

### 4.2 What is true (proved)

**Proposition B'.** C_{T1} ≤ 2√(C_{12}·C_{T2}·V).
*Proof.* By (E), ∫_J F_J²v ≤ 2Σ_{I⊆J} c_I L(I). By (L), this is ≤ 2√(C_{T2}) Σ_{I⊆J} c_I√(v(I)w(I)). Next,
c_I√(v(I)w(I)) = [a_I√(w(I))]·[|Δ_I w|√(⟨v⟩_I|I|)], so Cauchy–Schwarz gives Σ ≤ (V w(J))^{1/2}(C_{12} w(J))^{1/2}. ∎

Consequences:
* In the reduced (N3) setting, where (1.1), (1.2), (T0-2) hold, any witness must have V = ∞.
* Since 2√V ≤ 4√V ≤ 1 + 4V, we have 2√(C_{12}C_{T2}V) ≤ T'(1+√(2V)+4V) with **T' := max(C_{12}, C_{T2})**. So the stated constant
  is correct only if (1.2) is a hypothesis and T' includes C_{12}.
* Random exact tests: B' held in all 1,493 trees, with maximum ratio 0.586.

## 5. (C3c) — VALID, with these definitions

For a dyadic J, write E_w[φ] = w(J)^{-1}∫_J φ w, and let Σ denote the pointwise sum Σ_{I∋x, I⊆J}. Define:
- **x_I = Δ_I v/(2⟨v⟩_I)** (half relative jump of v);
- **m_I = |I|^{-1}N_I = |I|^{-1}Σ_{K⊊I}|Δ_K v||Δ_K w||K|**;
- **s_I = ⟨v⟩_I⟨w⟩_I**.

Then E_wΣx²m²/s = w(J)^{-1}Σ_{I⊆J} x_I²N_I²/v(I), and **M := sup_J w(J)^{-1}Σ_{I⊆J} x_I²N_I²/v(I)**.
Other natural choices give the same M: m_I = N_I/v(I) with s_I = ⟨w⟩_I/⟨v⟩_I, or m_I = N_I/w(I) with s_I = ⟨v⟩_I/⟨w⟩_I.

**Proposition C.** C_{T1} ≤ 4C_{12} + 4√(C_{12}M).
*Proof.* Use (E): ∫_J F_J²v = Σ c_I²v(I) + 2Σ c_I N_I.
- Diagonal: c_I²v(I) = a_I²|Δ_I w|²⟨v⟩_I|I| ≤ 4|Δ_I w|²⟨v⟩_I|I|, because a_I ≤ 2. So the diagonal is ≤ 4C_{12} w(J).
- Off-diagonal: c_I N_I = [|Δ_I w|(⟨v⟩_I|I|)^{1/2}]·[a_I N_I (v(I))^{-1/2}] and a_I² = 4x_I². By Cauchy–Schwarz,
  Σ c_I N_I ≤ (C_{12}w(J))^{1/2}(4M w(J))^{1/2}, so 2Σ c_I N_I ≤ 4√(C_{12}M)·w(J). ∎

Remarks:
* **Sharpness.** The 4C_{12} term is sharp. Take a one-level pair with ⟨v⟩_{J±} = 1 ± (1−δ): then M = 0 and
  C_{T1}/(4C_{12}) = a²/4 → 1. Random tests reached a ratio of 0.99999.
* **Variant.** If m_I includes the top term (L(I) instead of N_I), the same argument gives C_{T1} ≤ 4√(C_{12}M̃) with no linear term.
* **Link to (b).** By (L), M ≤ C_{T2}V/4. So C gives C_{T1} ≤ 4C_{12} + 2√(C_{12}C_{T2}V), which is weaker than B'. In the (N3)
  setting a witness must have M = ∞, and M = ∞ forces V = ∞.
* **Exact checks.** (c) and M ≤ C_{T2}V/4 held in all 1,493 random trees and in every P_N of §4.1.

## 6. Discrepancies

1. (C3b): the hypotheses "(T0-2) + V" are insufficient. The chain of §4.1 has C_{T2} ≤ 32e², V ≤ 2/3 and C_{T1} = ∞, and its
   truncations satisfy all five conditions while C_{T1} → ∞. The fix is to add (1.2): C_{T1} ≤ 2√(C_{12}C_{T2}V). Calling V
   "relative A_∞" is misleading.
2. (C3c): the claim's x, m, s were not available to me; the definitions in §5 reproduce the stated constants exactly.
3. (C2): the (K3) realisations must be usable as normalised pairs on [0,1) (minor).
