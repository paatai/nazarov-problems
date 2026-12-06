# nazarov-q9 — hostile audit of the paper's additions

Auditor: hostile auditor (fresh agent), 2026-12-06.

Version audited:
- `paper/nazarov-q9/main.tex` (772 lines, md5 5bd328751d1309e55b6d01a7fc7d1948), read with `\Fonetrue`.
- The F1 material (Section 8 and the `\ifFone` passages) is excluded; it is under a separate audit.

Files read:
- `targets/ROLES.md`, `AUDIT.md`, `NOTE.md`, `audit_hostile.md`;
- `blind_reconstruction.md` (md5 507633cf733786d2f28e98b05a379617);
- `constructor_A.md` §§4–5 and §7;
- `paper/nazarov-q9/STATUS.md`, `code/README.txt` and the recorded outputs in `code/`.

Independent code is in `/tmp/haudit/` (not in the repository) and ran on at most 2 cores; see §7. Nothing in the repository was modified except this file.

## 0. Verdicts

| # | Item (paper numbering) | Verdict |
|---|---|---|
| 1 | Theorem D(ii) (l. 119) and its proof (ll. 440–448), including the applications to λ_k = k and λ_k = ϑ^{∓k} (l. 447) | **VALID** |
| 2 | Remark 5.2 (ℝ^d; balls with ω_d d^{d/2}, cubes with 2^{−d}) | **VALID** |
| 3 | Section 6: Lemma 6.1, Lemma 6.2, Theorem 6.3 (measure ≥ 3/4), Corollary 6.4 (C(K) ≥ (3/344) ln ln K − 0.03) | **VALID** |
| 4 | Proposition 7.1 (ω(λ+λ′) ≤ ω(λ)ω(λ′), dichotomy) and Corollary 7.2 | **VALID** (one optional clarification, F-a) |
| 5 | Corollary 5.1: C(K) ≥ 6.1·10⁻⁶ ln ln K − 10⁻⁴ for all K ≥ 2 | **VALID** |
| 6 | Every other statement beyond the verified list (§6 table) | **VALID**; four cosmetic wording fixes (F-b to F-e) |

**No fatal error was found, and no fix is needed for correctness.** Every inequality was re-derived by hand. Every constant was recomputed in 130-digit arithmetic. The two new probabilistic lemmas (Lemma 6.2(ii) and the steps of Proposition 7.1) were also tested exactly on concrete instances.

---

## 1. Theorem D(ii): VALID

**Statement.** Suppose there are q ∈ ℤ_{≥1} and θ ≥ 1 such that, for arbitrarily large T, there exist c_T > 0 and pairwise distinct indices k_0, …, k_T with c_T 2^{−qt} ≤ λ_{k_t} ≤ θ c_T 2^{−qt}. Then for every A there are f_k ≥ 0, finitely many nonzero, with Σ‖f_k‖₁ = 1 and |{M > A}| ≥ ½.

**Re-derivation of the proof.**
1. *Part (i) at level θA.*
   - Theorem D(i) is the verified claim C5(a). I re-read the paper's version, which uses the leading binary digit c_i of each base-2^q digit d_i.
   - Under normalized measure on a 2^q-adic atom of level j, the digits d_{j+1}, d_{j+2}, … are i.i.d. uniform. Hence c_{j+1}, c_{j+2}, … are i.i.d. fair bits, and μ′_j = Σ_{i≤j} w_i c_i is 𝓕^{(q)}_j-measurable.
   - The paper's claim that §§4.2–4.6 use only this property of (b_i, 𝓕_j) is correct. The property enters through (4.2) and the independence statement after (4.4), which describe laws under P_I on atoms, and through the conditioning on atoms in Lemmas 4.4 and 4.6. The remaining steps are deterministic, or concern the measurability of a_r and the tower property, and hold verbatim for 𝓕^{(q)}_j.
   - Transfer at s = 2^{−qa}: D^{(q)}_{t+a}(x) is half-open, has length r_t = 2^{−q(t+a)} and contains x, so it lies in (x − r_t, x + r_t).
   - So there are T_0 and a 2^q-adic partition E′_0..E′_{T_0} with |{M′ > θA}| ≥ ½, where M′ is the maximal function of (1_{E′_t}, 2^{−qt}).
2. *Placement.*
   - The hypothesis gives some T ≥ T_0, a constant c and distinct k_0..k_T.
   - Put f_{k_t} = 1_{E′_t} for t ≤ T_0 and f_k = 0 otherwise. This builds in the padding fix recorded for C5(b).
   - Distinctness makes the assignment well defined, and the total mass is Σ|E′_t| = 1.
3. *Comparison.*
   - For f ≥ 0 and 0 < h′ ≤ h we have (x − h′, x + h′) ⊂ (x − h, x + h). Hence A(f,x,h) ≥ (2h)⁻¹∫_{x−h′}^{x+h′} f = (h′/h) A(f,x,h′).
   - Take h = λ_{k_t}s and h′ = c2^{−qt}s. Then h′ ≤ h and h′/h ≥ 1/θ, so Σ_k A(f_k,x,λ_k s) ≥ θ⁻¹ Σ_{t≤T_0} A(1_{E′_t}, x, 2^{−qt}(cs)).
   - Since s ↦ cs is a bijection of (0,∞), taking the supremum gives M ≥ M′/θ pointwise. Hence {M > A} ⊃ {M′ > θA}. ✓

**How the transfer is "adapted to approximate dilates".**
- The paper does not redo the dyadic transfer with radii that are off by a factor ≤ θ. It compares the two *continuous* maximal functions directly, losing exactly the factor θ, and uses the transfer only inside D(i), at exact 2^q-adic radii.
- Both averages are centred at the same point x, so no shifted-grid or covering issue arises.
- The only dependence on θ is that D(i) is invoked at level θA, so T_0 and the number of functions depend on θA. This is correct, and simpler than an approximate transfer.

**Applications (l. 447).**
- *λ_k = k.* Take q = 1, θ = 1, c_T = 2^T and k_t = 2^{T−t}. Then λ_{k_t} = c_T 2^{−t} exactly, and the indices are distinct and ≥ 1. ✓
- *λ_k = ϑ^{−k}.* Take q = ⌈log₂ϑ⌉ ≥ 1, so that ϑ ≤ 2^q, and θ = ϑ, c_T = ϑ⁻¹.
  - I_t = [ϑ⁻¹2^{−qt}, 2^{−qt}) is half-open with endpoint ratio ϑ, and log_ϑ maps it onto a half-open interval of length 1. So I_t contains exactly one point of {ϑ^{−k} : k ∈ ℤ}.
  - That point satisfies c_T 2^{−qt} ≤ λ_{k_t} < θ c_T 2^{−qt} = 2^{−qt}.
  - k_t ≥ 1 because ϑ^{−k_t} < 1.
  - sup I_{t+1} = 2^{−q(t+1)} ≤ ϑ⁻¹2^{−qt} = inf I_t ⇔ ϑ ≤ 2^q. So the intervals are disjoint and the indices distinct. ✓
- *λ_k = ϑ^{k}.* Take c_T = ϑ2^{qT}. The interval [ϑ2^{q(T−t)}, ϑ²2^{q(T−t)}) has ratio ϑ, and k_t ≥ 1 because ϑ^{k_t} ≥ ϑ. Disjointness of consecutive intervals is again ⇔ ϑ ≤ 2^q. ✓

**Attacks tried, none successful.**
- ϑ an exact power of 2: then θ = 2^q, which is still valid; θ = 1 would also do.
- ϑ → 1⁺ (q = 1) and very large ϑ.
- Quantifier order: T_0 depends on θA, and the hypothesis supplies some T ≥ T_0.
- Index collisions: excluded by disjointness.
- Direction of the comparison: the windows used are *larger* than the reference windows, which is the direction that gives a lower bound.

**Numerics** (`thmD2_check.py`, evidence only).
- 217 values of ϑ ∈ (1, 1025], T = 120, 60-digit arithmetic, with k_t selected by exact comparisons: the search window around the estimated index always contains exactly one admissible index, every k_t ≥ 1, and the indices are distinct.
- Pointwise comparison on random 2^q-adic partitions (q = 1, 2, 3; 12 000 random pairs (x, s)): min(LHS − RHS/θ) = 8.3·10⁻⁴ ≥ 0.
- (A first run flagged ϑ ∈ {2, 4, 1024}. The cause was rounding in my own floor(log) index guess; with exact selection all cases pass.)

---

## 2. Remark 5.2 (higher dimensions): VALID

**Ball constant.**
- Let x ∈ [0,1)^d. Then Q_j(x) = D_j(x₁) × Π_{i≥2} D_j(x_i) ⊂ [0,1)^d, so |F_t ∩ Q_j(x)| = |E_t ∩ D_j(x₁)|·2^{−j(d−1)}.
- For z ∈ Q_j(x) we have |z_i − x_i| < 2^{−j} for all i, so |z − x| < √d·2^{−j}. Hence Q_j(x) ⊂ B(x, √d 2^{−j}), an open ball of volume ω_d d^{d/2} 2^{−jd}.
- With s = √d 2^{−a}, label t has radius √d 2^{−(t+a)}. For j = t + a ≥ 0,
  A_d(f_t, x, √d 2^{−j}) ≥ |E_t ∩ D_j(x₁)| 2^{−j(d−1)} / (ω_d d^{d/2} 2^{−jd}) = dens(E_t, D_j(x₁))/(ω_d d^{d/2}).
- Sum over t, drop the labels with t + a < 0, and take the supremum over a: M_d(x) ≥ 𝒮(x₁)/(ω_d d^{d/2}).
- Consistency check: for d = 1, ω₁ = 2 recovers the factor ½ of Lemma 2.2.

**Use of the runs lemma.**
- Choose ℓ with γℓ > ω_d d^{d/2} A, and m ≥ ℓ with (1 − q₀^ℓ)^{⌊m/ℓ⌋} ≤ ½.
- Then {M_d > A} ⊃ {x ∈ [0,1)^d : 𝒮(x₁) ≥ γℓ}. By Fubini its d-dimensional measure equals |{x₁ : 𝒮(x₁) ≥ γℓ}| ≥ ½ (Lemma 4.6).
- The total mass is Σ_t|F_t| = Σ_t|E_t| = 1. ✓

**Cubes.** Use x + (−h,h)^d with s = 2^{−a}. The cube of radius 2^{−j} contains Q_j(x) and has volume 2^d 2^{−jd}, which gives the factor 2^{−d}. ✓

**Numerics** (`dim_check.py`, adaptive quadrature; evidence only).
- Setup: d = 2 (40 points) and d = 3 (6 points), levels j = 0..7, six labels.
- min(ball average − dens/(ω_d d^{d/2})) = −1.4·10⁻¹⁷ for d = 2 and 0 for d = 3, i.e. zero up to rounding.
- min(cube average − dens/2^d) = 0.
- For d = 2, the summed form along every diagonal has margin ≥ 0.0106.

---

## 3. Section 6 (second construction): VALID

I checked the paper's text independently, line by line, and only afterwards compared it with `blind_reconstruction.md` §§2–4.

**Lemma 6.1.**
- E_t = {τ = t+1} for t < N and E_N = {τ > N}. Since τ ≥ 1 (here τ ≥ 4), these partition [0,1), with {τ = t+1} ∈ 𝓕_{t+1} and {τ > N} ∈ 𝓕_N.
- For 1 ≤ v ≤ N, diagonal a = 1 − v reads label j + v − 1 at level j. For j ≤ N − v this label is E_{j+v−1} = {τ = j+v}, and dens(·, D_j(x)) = P(·|𝓕_j)(x). So Lemma 2.2 gives M ≥ ½Σ_{j≤N−v} P(τ = j+v | 𝓕_j).
- Average over v ∈ [W, 2W−1]: all such v are ≤ N because 2W − 1 ≤ N, and j ≤ N − 2W + 1 implies j ≤ N − v. Since τ is integer-valued, Σ_v P(τ = j+v | 𝓕_j) = P(τ − j ∈ [W, 2W) | 𝓕_j). ✓

**The stopping time.**
- r_k = 3k+1, so p₁ = 1/16 and W_k/W_{k−1} = 8(3k+1)/(3k−2) > 8. Hence Σ_{q≤k} W_q ≤ (8/7)W_k.
- σ_k and τ are stopping times: {σ_k = i′, G_k = g} with i′ + r_k g = i depends on the digits up to i.
- τ ≥ Σ_k r_k ≥ 4. ✓

**Lemma 6.2(i).**
- Fix (g_n, …, g_1). The blocks used by stage k start at the deterministic position Σ_{q>k} r_q g_q, so the event is an intersection of conditions on disjoint, deterministic sets of digits. This gives the product formula.
- Summing the product gives mass 1, so the G_k are a.s. finite, independent and geometric. Then E d_k = r_k/p_k = W_k and Eτ ≤ (8/7)W_n. ✓

**Lemma 6.2(ii).**
- *Setup on an atom.* Let I be an atom of 𝓕_j inside {σ_k ≤ j < σ_{k−1}}. Then σ_k is constant on I, because I ⊂ ⋃_{i≤j}{σ_k = i} and each of these sets lies in 𝓕_j.
- *Completed blocks.* Write j − σ_k = u r + i₀. The u completed blocks all failed, since otherwise σ_{k−1} ≤ σ_k + ur ≤ j.
- *Current block.* It occupies the positions j − i₀ + 1, …, j + ℓ, with ℓ = r − i₀. On {χ = 1} we have G_k = u + 1 + G′, so σ_{k−1} = j + ℓ + rG′ and τ − j = ℓ + rG′ + H. ✓
- *Factorization.* For fixed (g, g_{k−1}, …, g_1), the event {χ = 1, G′ = g, G_q = g_q} is an intersection of conditions on disjoint, deterministic sets of positions after j. So conditionally on χ = 1, G′ is geometric(p) and independent of H, and H has its unconditional law.
- *First factor:* P_I(χ = 1) ∈ {1, 1 − 2^{−ℓ}} ≥ ½.
- *Window.* If 2^r ≤ G′ ≤ 3·2^{r−1} − 2, then ℓ + rG′ ∈ [W+1, 3W/2 − r].
- *Second factor.* From ln(1−p) ≥ −p/(1−p) we get (1−p)^{1/p−1} ≥ e⁻¹. Also (1−p)^{g₂} ≤ e^{−3/2+2p} ≤ e^{−11/8}. So the factor is ≥ 0.11504 > 1/10.
- *Third factor.* EH ≤ (8/7)W_{k−1} < W_k/7, so Markov's inequality gives P(H ≥ W/2) ≤ 2/7.
- The product is ≥ 1/40, and P(·|𝓕_j) = P_I on I. ✓

**Theorem 6.3.**
- *Step 1.* Let τ(x) ≤ N − 2W_n. Every j ∈ [σ_k(x), σ_{k−1}(x)) satisfies j < σ_{k−1} ≤ τ ≤ N − 2W_n ≤ N − 2W_k + 1, so it is in the range of Lemma 6.1. There are d_k(x) such j, each contributing ≥ 1/40, so M(x) ≥ d_k/(80W_k) = G_k/(80·2^{r_k}).
  - This is a pointwise statement: 𝓕_j is finite, so conditional probabilities are defined on atoms, not merely almost everywhere.
- *Step 2.* G_k > ⌊80A·2^{r_k}⌋ implies G_k/(80·2^{r_k}) > A.
- *Step 3.*
  - P(τ > 10W_n) ≤ (8/7)/10 < 0.115.
  - P(G_k > g*_k) ≥ exp(−(16/15)·80A) ≥ e^{−86A}.
  - By independence, P(G_k ≤ g*_k for all k) ≤ exp(−n e^{−86A}) ≤ e^{−3} < 0.05.
  - So the measure is ≥ 1 − 0.1143 − 0.0498 = 0.836 > ¾. ✓

**Corollary 6.4.**
- *Size of the configuration.* n_A = ⌈3e^{86A}⌉ ∈ [4, 4e^{86A}] and N(A) = 24(3n+1)8^n. Since 25(3n+1) ≤ 2^{n+5} for n ≥ 3 (it fails at n = 2, which does not occur), N(A) + 1 ≤ 2^{4n+5}. Hence log₂(N(A)+1) ≤ 16e^{86A} + 5 ≤ 21e^{86A}.
- *Case K > 2^{21}.* With A = (ln log₂K − ln 21)/86 we get N(A) + 1 ≤ K and C(K) ≥ ¾A = (3/344)(ln ln K − ln(21 ln 2)) ≥ (3/344) ln ln K − 0.02336.
- *Case K ≤ 2^{21}.* The right-hand side is ≤ 0.02336 − 0.03 < 0, so the claim is trivial. ✓
- The configuration uses λ_t = 2^{−t} with t ≤ N(A) ≤ K − 1. ✓

**Last assertion of Theorem C** (span bound, l. 113, proof at l. 455).
- K = ⌊log₂Λ⌋ + 1 ≥ 3, and the configurations use λ_t ∈ [2^{−(K−1)}, 1] ⊂ [λ_*, Λλ_*] with λ_* = 2^{−(K−1)}.
- ln ln is increasing on (1, ∞), and K > log₂Λ ≥ 2. ✓

**Comparison with the blind reconstruction.**
- The notation is renamed: s_k → σ_k, e_k → σ_{k−1}, D_k → d_k, K stages → n stages, β → i₀, Φ → χ, L → H.
- The paper's Lemma 6.2(ii) combines the blind reconstruction's Lemma 3.1(ii) (structure on an atom) and Lemma 3.2 (window lemma).
- All constants are identical (1/40, 86, 12W_n, 0.115, e^{−3}, 3/344, 0.0234). There is no substantive difference.

**Numerics** (evidence only).
- `stage_dp.py` is an exact dynamic program on the digit-reading automaton built from the definition. A state is (stage, digits read in the current block, all-ones flag); stages k ≤ 6 give r up to 19 and W up to 9.96·10⁶.
  - Minimum over reachable states of P(τ − j ∈ [W_k, 2W_k) | 𝓕_j): 0.1223, 0.1257, 0.1283, 0.1298, 0.1308, 0.1315 for k = 1..6. The paper uses 1/40.
  - The minimum is always attained when r_k − 1 digits of the current block have been read and all of them are 1 (so ℓ = 1). The value 0.1223 agrees with the blind reconstruction's 0.122.
  - P(H < W_k/2) = 0.9992, 0.9965, 0.9939, 0.9919, 0.9903 for k = 2..6; the paper uses 5/7.
- `submult_check.py` (toy check of Lemma 6.1): stages r = (2,3), N = 13, every admissible W and all 8192 leaves. 𝒮/2 − RHS is never negative (minimum 0.0000 to four decimals).
- `constants_check.py`: a sweep of log₂K ∈ (2, 10¹⁰⁰] with exact n_A and N(A). N(A) + 1 ≤ K always, and the margin of the bound is ≥ 0.0066.

---

## 4. Proposition 7.1 and Corollary 7.2: VALID

**Re-derivation.**
- *Rescaling.* The affine map of Q (level q) onto [0,1) sends D_j(x) to D_{j−q}, and Σ_{j≥q} becomes Σ_{j′≥0} with a′ = a − q. So only Q = [0,1) is needed. ✓
- *The stopping family.*
  - V_J is 𝓕_J-measurable and at most J+1, and V_J ↑ 𝒮 because the two suprema commute.
  - J* = min{J : V_J > λ}, and {J* < ∞} = {sup_J V_J > λ} = {𝒮 > λ}. The strict inequalities match.
  - The intervals D_{J*}(x) are nested-or-disjoint, and nested ones coincide by minimality, so they form a disjoint family with union {𝒮 > λ}.
- *The splitting step,* for x′ ∈ Q = D_{J*}(x):
  𝒮(x′) ≤ sup_a Σ_{j<J*}(…) + sup_a Σ_{j≥J*}(…) = V_{J*−1}(x′) + 𝒮_Q(x′).
  - V_{J*−1}(x′) = V_{J*−1}(x) ≤ λ, by 𝓕_{J*−1}-measurability and minimality. For J* = 0, V_{−1} = 0 ≤ λ.
  - 𝒮_Q is the quantity for the partition (E_t ∩ Q), summed over j ≥ q = J*. This is legitimate because D_j(x′) ⊂ Q for j ≥ J*. ✓
- *Counting.* {𝒮 > λ+λ′} ⊂ ⊔𝒬, and on each Q the set has measure ≤ ω(λ′)|Q|. Summing gives ≤ ω(λ′)|{𝒮 > λ}| ≤ ω(λ′)ω(λ). ✓
- *Labels.* Restriction to Q does not increase the number of labels, so the same holds for ω_K. ✓

**Comparison with the verified W(s+1+t) ≤ W(s)W(t)** (constructor_A Prop. 5.1).
- The verified proof split the sum *after* level J*, so it had to use V_{J*} ≤ V_{J*−1} + 1 ≤ s + 1; this is the source of the "+1".
- The paper splits *at* J* and moves the level-J* term into 𝒮_Q, so the bound is V_{J*−1} ≤ λ.
- Both proofs are correct. Since ω is nonincreasing, the new inequality implies the old one: ω(s+1+t) ≤ ω(s+t) ≤ ω(s)ω(t).

**Dichotomy.**
- (a) and (b) are complementary because ω ≤ 1.
- In (a), λ₁ > 0 automatically, since ω(0) = 1: 𝒮_Q ≥ dens(E_t, Q) > 0 on Q, for any label t with |E_t| > 0 and a = q − t. The paper does not say this, but ⌊λ/λ₁⌋ needs λ₁ > 0 (optional fix F-a).
- From ω(iλ₁) ≤ ω(λ₁)^i and monotonicity, ω(λ) ≤ ω(λ₁)^{⌊λ/λ₁⌋}. The layer-cake formula then gives the average bound λ₁/(1 − ω(λ₁)). ✓
- Alternative (b) holds by Lemma 4.6: for every λ, |{𝒮 > λ}| ≥ 1 − (1 − q₀^ℓ)^{⌊m/ℓ⌋} → 1 as m → ∞. ✓
- The remark after the proof (l. 591) is correct: unbounded averages exclude (a), so (b) holds, and the transfer gives the negative answer.

**Corollary 7.2.**
- M^d on [0,1) (levels j ≥ 0) has weak (1,1) constant 1, by the maximal dyadic intervals.
- 𝒮 ≤ Σ_t M^d 1_{E_t}, because j ↦ j − a is injective.
- Lemma 3.1 then gives ω_K(λ) ≤ (1 + (4/3)ln 4K)/λ. With λ_K = 2(1 + (4/3)ln 4K) this means ω_K(λ_K) ≤ ½ exactly.
- Hence ω_K(λ) ≤ 2^{−⌊λ/λ_K⌋} ≤ 2·2^{−λ/λ_K}, and ∫𝒮 ≤ 2λ_K/ln 2. ✓
- The verified version (constructor_A §7, where s₁ = λ_K) had 2·2^{−λ/(λ_K+1)}; the improvement is exactly the removal of the "+1".

**Numerics** (`submult_check.py`, exact; evidence only).
- Test set: ten random labelled partitions at depth 10, six with uniform labels (3 to 9 labels) and four with digit-sum labels. The levels below the leaves are included exactly.
- Splitting inequality 𝒮 ≤ V_{J₀−1} + 𝒮_{D_{J₀}}, at every leaf and every level J₀: maximum violation 0.
- Stopping-interval structure (disjointness, union = {𝒮 > λ}, V_{J*−1} ≤ λ), for λ ∈ {0, 0.25, …, 2, 2.5, 3}: 0 violations.
- Counting inequality |{𝒮 > λ+λ′}| ≤ Σ_Q |{𝒮_Q > λ′}| over the grid of (λ, λ′): never violated (minimum margin 0.0000 to four decimals).

---

## 5. Corollary 5.1: VALID

**Re-derivation.**
- *Case log₂K < 245.* RHS ≤ 6.1·10⁻⁶ ln(245 ln 2) − 10⁻⁴ = 3.13·10⁻⁵ − 10⁻⁴ < 0 < C(1) ≤ C(K).
- *Choice of m.* m is the largest integer with 6m + 29 ≤ log₂K, so m > (log₂K − 35)/6. This is ≥ log₂K/7 ⇔ log₂K ≥ 245, and then in fact m ≥ 36. Hence ln m ≥ ln ln K − (ln 7 + ln ln 2) = ln ln K − 1.5794.
- *Case ℓ = 0.* Then m ≤ 450² − 1, so log₂K < 6(m+1) + 29 ≤ 6·450² + 29. Hence RHS < 8.33·10⁻⁵ − 10⁻⁴ < 0.
- *Case ℓ ≥ 1.*
  - ℓ ≤ m, q₀^ℓ ≥ m^{−1/2} and ⌊m/ℓ⌋ ≥ m/(2ℓ).
  - √m/ln m ≥ e/2 (minimum at m = e²), and (e/2) ln 450 = 8.30 > ln 2. So (1 − q₀^ℓ)^{⌊m/ℓ⌋} < ½.
  - Lemma 4.6 and the transfer give M ≥ γℓ/2 on a set of measure ≥ ½. Hence C(K) ≥ sup_{y<γℓ/2} y/2 = γℓ/4.
- *Relation between K and the construction depth.*
  - The configuration has T + 1 ≤ 2^{6m+29} ≤ K labels, by (4.1). (4.1) is verified for all m, and I recomputed it exactly for m ≤ 59 (the ratio (T+1)/2^{6m+29} lies between 0.503 and 0.534).
  - The labels are λ_t = 2^{−t} with t ≤ T ≤ K − 1. The number D of binary digits plays no role in K.
  - So "realized by configurations with λ_t = 2^{−t}, 0 ≤ t ≤ K − 1" is correct. ✓
- *Constant.* With 2 ln 450 = 12.2185 ≤ 12.22, and using ln ln K > 0 in this case,
  γℓ/4 ≥ 7.5·10⁻⁵((ln ln K − 1.58)/12.22 − 1) = 6.1375·10⁻⁶ ln ln K − 8.470·10⁻⁵ ≥ 6.1·10⁻⁶ ln ln K − 10⁻⁴. ✓

**Numerics.**
- `constants_check.py`: sweep of log₂K ∈ [2, 10¹⁰⁰], about 4800 values including the ℓ = 0/1 transition at 6·450² + 29, implementing the exact case logic. The margins are ≥ 1.68·10⁻⁵ in every case.
- The paper's `verify_constants_extra.py` was re-run from a copy in /tmp: 35/35 OK, output identical to the recorded `verify_constants_extra_out.txt`.
- `verify_constants.py` was re-run: 371/371 OK.

**Remark l. 434** ("non-trivial only for K ≥ 2^{6·450²}"). This is true as a necessary condition but loose: the right-hand side is positive only for log₂K > 1.90·10⁷. Optional fix F-e.

---

## 6. Other statements beyond the verified list (whole-paper scan)

The verified list (AUDIT.md) is: Theorem A, the transfer, Theorem B, C4, C5, C6, C7. The table covers everything else outside the F1 passages.

| Location | Statement | Verdict |
|---|---|---|
| l. 81 | {M > y} or {M ≥ y} is immaterial | VALID: {M ≥ y} ⊂ ⋂_{y′<y}{M > y′}, so the constant is the same |
| l. 83 | equal λ_k ⇒ M = M_HL(Σf_k); C_HL = (11+√61)/12 ≈ 1.5675 (Melas) | VALID (value checked: 1.56752) |
| l. 83 | K equal nonzero f_k ⇒ M ≤ K·M_HL f, constant C_HL | VALID: the summed kernel is K times an even density, nonincreasing on (0,∞), which is a mixture of normalized centred intervals; Σ‖f_k‖₁ = K‖f‖₁. (NOTE §3 omits the factor K; the paper is correct.) |
| l. 83 | Σ_k M_HL 1_{[(k−1)/K,k/K)} ≥ ½ ln(K/2) on [0,1) | VALID: for x ∈ I_i, M_HL 1_{I_k}(x) ≥ 1/(2(\|k−i\|+1)) (take the window reaching the far endpoint of I_k), so the sum is ≥ ½(H_{K−i+1} + H_i − 1) ≥ ½H_K ≥ ½ ln(K+1). Check for K ∈ {2,…,59, 100, 257, 1000} at 5K sample points each: minimum margin 0.635; the value at x = 0 is exactly H_K/2 |
| l. 96 | (a): the answer is negative even if C may depend on (λ_k) | VALID: λ_t = 2^{−t} is the same for every A |
| l. 97 | (b): restricted weak type fails; "so does every estimate for bounded data (Theorem D(iii))" | VALID; the second clause is imprecise (cosmetic fix F-c) |
| l. 113 | Theorem C, span consequence | VALID (§3) |
| l. 124 | dichotomy paragraph; negative answer in ℝ^d | VALID (§§2, 4) |
| l. 159 | M is lower semicontinuous, {M > y} is open; C(1) = C_HL | VALID |
| ll. 377–379 | Remark 4.5: c* = 0.82233…, fails at C₀ = 1 | VALID: recomputed c* = 0.8223306; at C₀ = 1 the product is 0.002046 < 1/450 |
| l. 434 | bound non-trivial only for K ≥ 2^{6·450²} | VALID, loose (§5) |
| ll. 436–438 | Theorem D(i), the paper's leading-digit write-up | VALID (verified as C5(a); re-read in §1) |
| l. 591 | unbounded ∫𝒮 would suffice; bounded for a bounded number of labels | VALID (§4) |
| §9 | numerical statements (evidence only) | VALID: every figure matches the recorded outputs (Table 1 vs `cascade_mc_rerun.txt` and `mc_N1024_c1.txt`; LP values "about 1.70/1.76/1.80" vs the `s2_*`, `s3_*` files; block Monte Carlo 2.09, 0.34, 0.017/0.058/0.075 vs `block_mc_rerun.txt`; "371 checks" re-run). Cosmetic fix F-d: the N = 10 enumeration check used other weights |
| Q10.2 (l. 712) | B(ii) gives a constant for bounded span; D(ii) excludes sequences with long approximate geometric progressions, including ϑ^{±k}; 2^{−2^k} has no such progressions | VALID. For 2^{−2^k}, the T+1 distinct numbers 2^{k_t} would lie in an interval of length qT + log₂θ above 2, which contains at most log₂(1 + (qT + log₂θ)/2) + 1 powers of 2 |
| Q10.3 (l. 716) | "How do the best constants depend on d?" | Wording: by Remark 5.2 the best constant in the d-dimensional (1.1) is +∞. Fix F-b |
| Q10.1, non-F1 form (l. 707, `\else` branch) | order between log log K and log K; span between log log log Λ and log log Λ | VALID |
| §1.3 | heuristic description | consistent with the proofs (0.98 ≤ 0.984375, γ, 1/450, n_{k+1} = n_k/4, s_k√n_k = n_k) |
| §1.4 | novelty sentence | not re-audited; the literature verdict is on record in `audit_hostile.md` §9 |
| bibliography | journals, volumes, pages, years; van Beek C₀ ≤ 0.7975; Durrett §2.5 | no issue found |
| F1 passages (Section 8 and the `\ifFone` blocks) | — | out of scope (separate audit) |
| acknowledgments section (l. 719–721) | not a mathematical statement | no verdict |

---

## 7. Independent code (`/tmp/haudit/`, not in the repository; evidence only)

- `thmD2_check.py`: index choices for ϑ^{∓k} and k, and the pointwise comparison M ≥ M′/θ. ALL OK.
- `dim_check.py`: ball and cube constants for d = 2, 3, by quadrature. ALL OK.
- `stage_dp.py`: exact window probabilities for Lemma 6.2(ii), stages k ≤ 6. Minimum 0.1223 against 1/40.
- `submult_check.py`: exact test of every pathwise step of Proposition 7.1, and a toy check of Lemma 6.1. ALL OK.
- `constants_check.py`: 130-digit re-derivation of all constants in Corollaries 5.1 and 6.4, Theorem 6.3, the Theorem C span bound, Corollary 7.2, Remark 4.5 and l. 83 (sum of maximal functions), with sweeps over K. ALL OK.
- `papercode/`: re-runs of the paper's `verify_constants.py` (371/371) and `verify_constants_extra.py` (35/35, identical output).

## 8. Fixes (all cosmetic; none affects a claim)

- **F-a** (Proposition 7.1(a)): write "ω(λ₁) < 1 for some λ₁ > 0", or add "(ω(0) = 1, since 𝒮_Q > 0 on Q)".
- **F-b** (Q10.3): "How do the best constants C_d(K) for configurations with at most K functions depend on d (and on K)?"
- **F-c** (§1.2(b)): replace "every estimate for bounded data" by "every estimate L^p(ℓ¹) → L^{p,∞}, 1 ≤ p ≤ ∞".
- **F-d** (§9, cascades, l. 683): the agreement "for N = 8 and N = 10 … to within 0.012" was checked with the weights of the text (c = 1) only at N = 8. At N = 10, `check_mc.py` used weights scaled by c = 0.5 and c = 2 (`check_mc_out.txt`: differences 0.0038, 0.0088, 0.0116). Either say so or add a c = 1, N = 10 run.
- **F-e** (optional, l. 434): the right-hand side of Corollary 5.1 is positive only for log₂K > 1.9·10⁷.

**Conclusion.** Theorem D(ii) (including λ_k = k and ϑ^{∓k}), Remark 5.2, Section 6 (Theorem 6.3 and Corollary 6.4), Proposition 7.1 with Corollary 7.2, and Corollary 5.1 with its explicit constants are VALID as written in `main.tex` (md5 5bd32875…). Together with a VALID blind reconstruction, they can enter the verified record.
