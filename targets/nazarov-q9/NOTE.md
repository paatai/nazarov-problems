# nazarov-q9 — Weak (1,1) for the "fancy" maximal function (W001-Q9)

Status (2026-12-06, constructor A, audit pending): **the answer to the question as posed is NO.**
- It fails already for λ_k = 2^{−k} with f_k the indicators of pairwise disjoint sets that partition [0,1).
- For every A there is such a configuration with Σ‖f_k‖₁ = 1 and |{M > A}| ≥ 1/2.
- Quantitatively, c log log K − C′ ≤ C(K) ≤ C log K, with c > 0 absolute (and tiny).
- Open: the true order of C(K).

## 1. Source
- F. L. Nazarov, "Unsolved problems" web page, University of Wisconsin–Madison, problem 9 "Fancy maximal function",
  `http://www.math.wisc.edu/~nazarov/unsolvedbody.html#pr9`.
  - The page is undated. Internet Archive captures of 2006-09-02, 2008-08-28 and 2010-06-16 are byte-identical
    (md5 c2c34084dbb3a45b258164b6d4c17050).
  - Raw HTML: `data/pdf/W001/unsolvedbody_20100616.html`, lines 151–163.
  - Catalogue entry: `catalog/papers/W001.md` (W001-Q9).
  - Openness block: `catalog/openness/W001_unsolved_page.md` (W001-Q9: STILL OPEN, no literature found, searches dated 2026-12-06).
- Verbatim:
  > 9) Fancy maximal function
  >
  > For a non-negative integrable function f, denote by A(f,x,h) the average of f over the interval (x-h,x+h). Let λ_{1},
  > λ_{2}, λ_{3},... be a sequence of positive numbers. Let f_{1},f_{2},f_{3},... be a sequence of non-negative integrable
  > functions. Consider the maximal function M(x)=sup_{t>0}∑_{k≥1}A(f_{k},x,λ_{k}t) . Is it true that the measure of the set
  > where M(x)>y does not exceed some absolute constant times the sum of the integrals of f_{k} divided by y?

## 2. Precise statement
Definitions: A(f,x,h) = (2h)^{−1} ∫_{x−h}^{x+h} f and M(x) = sup_{t>0} Σ_k A(f_k, x, λ_k t), on R.

**Q.** Is there an absolute C such that |{M > y}| ≤ (C/y) Σ_k ‖f_k‖₁ for all y > 0, all λ_k > 0 and all 0 ≤ f_k ∈ L¹(R)?

**C(K).** The best such constant over configurations with at most K nonzero f_k. Equal λ's can be merged, so K also counts
distinct λ's. By monotone convergence, Q ⟺ sup_K C(K) < ∞.

Fixed interpretation:
- "Absolute" means independent of y, (λ_k), (f_k) and K.
- Finite sequences are allowed (pad with f_k = 0).
- Whether the set is {M > y} or {M ≥ y} is immaterial.
- The question is scale invariant: replacing λ_k by cλ_k only reparametrises t.

**Dyadic model** (used for the construction):
- 𝒮(x) = sup_{a∈Z} Σ_{j≥0} dens(E_{j−a}, D_j(x)), for disjoint E_t ⊂ [0,1).
- D_j(x) is the dyadic interval of length 2^{−j} that contains x, and dens(E,I) = |E∩I|/|I|.
- With f_t = 1_{E_t} and λ_t = 2^{−t}, M ≥ 𝒮/2 pointwise (C1).

## 3. Known results before this attack
These come from the openness block and the catalogue ("mine" there). No literature on Q was found.
- Trivial bound: M ≤ Σ_k M_HL f_k, so the Stein–N. Weiss lemma gives C(K) = O(1 + log K).
- Equal λ_k: M is the Hardy–Littlewood maximal function of Σ f_k. The sharp centred constant is (11+√61)/12 ≈ 1.5675
  (A. D. Melas, Ann. of Math. 157 (2003) 647–688).
- Equal f_k: M is a maximal function for dilates of one even kernel that decreases on (0,∞), so M ≤ M_HL f.
- Point-mass numerics never exceeded a ratio of 1.52 (`data/pdf/W001/q9_probe.py`).
- The openness block suggested "look for a counterexample with geometric λ_k whose level sets overlap". The counterexample
  here has λ_k = 2^{−k}.

## 4. Case split and status
- (a) Q as posed: **false** (C3).
- (b) Special λ:
  - lacunary λ_k = 2^{−Lk}, for every L ≥ 1: false (C3, C5);
  - arithmetic λ_k = k: false, because it contains the powers of 2 (C5).
- (c) Growth:
  - c log log K − C′ ≤ C(K) ≤ C_HL(1 + (4/3) ln 4K) (C2, C4);
  - by span: C ≤ 2 C_HL(1 + (4/3) ln(4(log₂Λ + 1))) when λ_max/λ_min ≤ Λ (C2).
- (d) Bounded data: in C3, Σ f_k = 1_{[0,1)} while |{M > A}| ≥ 1/2. Hence no bound L^p(ℓ¹) → L^{p,∞} holds uniformly in K,
  for any 1 ≤ p ≤ ∞ (C6).
- (e) Open:
  - the order of C(K) between log log K and log K;
  - the order in terms of the span Λ (between log log log Λ and log log Λ);
  - lacunary ratios that are not powers of 2. The same proof with biased digits is expected to work, but this is not written.

## 5. Forbidden and false routes
- **No proof of Q is possible** (C3). Every route that would give a K-independent bound is dead, including:
  - covering lemmas for {(x_k − λ_k t, x_k + λ_k t)}_k;
  - vector-valued Calderón–Zygmund arguments from L^q(ℓ¹) → L^q;
  - restricted weak type for families of disjoint indicators;
  - proving uniform local exponential integrability of the dyadic quantity 𝒮 (alternative (α) of constructor_A §5).
- Small-K numerics are uninformative. The proved obstruction is a log log K effect, driven by the longest run of
  "successful phases" (constructor_A §3). The constants in the proof are tiny (gain γ = 3·10⁻⁴ per phase, success
  probability ≥ 1/450).
  - Exact dyadic LP optima reach only 1.69, 1.75 and 1.80 at depths 6, 8 and 10 (C8).
  - The 1.52 of the openness check is consistent with this.
- Superseded routes, explored before the counterexample: the Calderón–Zygmund reduction to bounded data, the LP duality,
  self-duality, and per-offset John–Nirenberg. None is needed now.

## 6. Claims ledger
"[proved — §k]" means: full written proof in `constructor_A.md` §k by constructor A, with **hostile audit and blind
reconstruction pending** (ROLES.md).
- **C1** [proved — §1] Transfer. Suppose E_t ⊂ R (t ∈ Z) have finite measure and finitely many are nonempty, and put
  f_t = 1_{E_t} and λ_t = 2^{−t}. Then M(x) ≥ ½ sup_a Σ_{j≥0} dens(E_{j−a}, D_j(x)) for x ∈ [0,1).
- **C2** [proved — §2] Upper bounds:
  - C(K) ≤ C_HL(1 + (4/3) ln 4K);
  - if λ_max/λ_min ≤ Λ, the constant is ≤ 2 C(⌊log₂Λ⌋ + 1).
- **C3** [proved — §3] **Main theorem.** For every A > 0 there are T ∈ N and a partition [0,1) = E_0 ⊔ … ⊔ E_T into finite
  unions of dyadic intervals such that, with f_t = 1_{E_t} and λ_t = 2^{−t}, |{x ∈ [0,1) : M(x) > A}| ≥ 1/2.
  - Construction: labels τ(x) = Σ_i w_i b_i(x), a weighted sum of the binary digits of x, and E_t = {τ = t}.
  - Weights: m phases with n_k = s_k² digits of weight 2s_k, where s_k = 1000·2^{2m−k}; then L = (18 s_1)² digits of weight 1.
  - Mechanism: in each phase, with conditional probability ≥ 1/450, the conditional law of τ moves with one fixed
    diagonal. That diagonal then gains ≥ 3·10⁻⁴. Long runs of such phases occur with probability → 1 as m → ∞.
  - Tools: Berry–Esseen with C₀ ≤ 0.7975 (van Beek 1972; any C₀ ≤ 1 suffices for the local bound), an elementary
    binomial local bound, and Kolmogorov's maximal inequality.
  - Every numerical inequality in constructor_A §3–4 is machine-checked by `code_A/verify_constants.py` (371 checks,
    output in `code_A/verify_constants_out.txt`). This checks the arithmetic only, not the logic.
- **C4** [proved — §4.1] C(K) ≥ c ln ln K − C′, with c = 6·10⁻⁶. The bound is non-vacuous only for astronomically large K.
- **C5** [proved — §4.2] C3 also holds:
  - for λ_t = 2^{−Lt}, any L ≥ 1, via base-2^L digits;
  - inside any family of λ's that contains c_T·{1, 2, 4, …, 2^T} for arbitrarily large T (for example λ_k = k).
- **C6** [proved — §4.3] For every 1 ≤ p ≤ ∞, sup ‖M‖_{L^{p,∞}}/‖Σ_k f_k‖_{L^p} = ∞ over finite configurations.
- **C7** [proved — §5] Dichotomy for the local dyadic quantity.
  - Define W(s) = sup |{𝒮_Q > s}|/|Q| over labelled partitions of dyadic Q.
  - Then W(s+1+t) ≤ W(s)W(t) for all s, t ≥ 0. Hence either W ≡ 1, or sup ⨍_Q 𝒮_Q < ∞.
  - The proof of C3 shows W ≡ 1.
  - With at most K labels: |{𝒮 > s}| ≤ 2·2^{−s/(3 + (8/3) ln 4K)} (constructor_A §7).
- **C8** [numerical — §6]
  - Exact dyadic LP and alternating search (`code_A/dyadic_lp.py`, `search2.py`, `search3.py`): best weak ratios 1.691 (D=6),
    1.748 (D=8), 1.800 (D=10).
  - Monte Carlo of the square-root-weight cascade (`code_A/cascade_mc.py`, checked against brute force in `check_mc.py`):
    - at c = 1, the mean of 𝒮 is 2.09, 2.22, 2.36, 2.57 and 2.69 for N = 64, 128, 256, 512 and 1024;
    - at N = 1024, P(𝒮 > 2) = 0.79 (c = 1) and 0.91 (c = 2);
    - the steady increase per doubling of N looks more like log K than log log K growth, but the range is too short to
      tell.
  - Phase construction (`code_A/block_mc.py`): per-phase occupation ≈ 0.34; success frequencies 0.017–0.075.
- **C9** [to prove] The order of C(K), which lies between Θ(log log K) and Θ(log K). The cascade numerics (C8) mildly suggest
  Θ(log K). A proof of any o(log K) upper bound, or of any ω(log log K) lower bound, would be new.
  - Smallest missing lemma on the lower side: a mechanism that re-captures a single diagonal after a failed phase with
    probability bounded below, for example through past-dependent digit weights (constructor_A §7).

## 7. Ledger updates (coordinator)
- 2026-12-06 05:40 PT — hostile audit (`audit_hostile.md`) and blind reconstruction (`blind_reconstruction.md`, own different counterexample):
  C1–C7 VALID (C5 with a one-line padding fix) ⇒ **verified (passed hostile audit and blind reconstruction)**: the answer to Q is NO.
  New claim F1 (hostile auditor, `audit_hostile.md` §6): C(K) ≥ 1.9·10⁻⁸ ln K − 10⁻⁵, hence C(K) ≍ log K — audit and blind reconstruction
  launched. If F1 holds, C9 and the "log log K" heuristic (status bullet, §4(c), §4(e), §5) are superseded.
- 2026-12-06 06:22 PT — F1 hostile audit VALID WITH FIXES (cosmetic decimals) + blind VALID ⇒ **C(K) ≍ log K verified**; span order log log Λ.
  C9 and the log log K heuristic are superseded. Paper additions (ϑ^{±k} criterion, ℝ^d, second construction, sharpened submultiplicativity,
  explicit constants) under hostile audit + blind reconstruction.
