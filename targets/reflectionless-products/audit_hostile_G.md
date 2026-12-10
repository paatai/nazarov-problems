# Hostile audit G (seventh pass) — reflectionless-products (N060)

Curated by Paata Ivanisvili

Auditor: hostile auditor, seventh pass, 2026-12-10.

Audited: `constructor_G.md` (791 lines, md5 `bf9740bdb3b502f955b068710ebef479`, checked) and `code_G/`. Compared against:
* the paper `paper/reflectionless-products/main.tex` (version 6, md5 `9c8ce8e3147f69194a8a59a2bc0d4460`, checked);
* `AUDIT.md`, `audit_hostile_E.md` and `audit_hostile_F.md`.

Code of this audit: `code_hostile_G/window_defect.py`, with output `code_hostile_G/window_defect_output.txt` (mpmath at 18 digits, one thread at
nice 10). Third-party sources were read in `/tmp` only. Following the owner directive, no constant was chased or improved; the constants that occur
were checked only for correctness. "Line n" refers to `constructor_G.md`, "main.tex n" to the paper.

STATUS: COMPLETE.

## 0. Verdict

**Overall: VALID WITH FIXES.** The main claim holds: the window arguments of the paper do not need (H1). The extended pairing (Lemma 2.1, Lemma
2.2, Proposition 2.3, Lemma 2.4) and the window identity (Proposition 2.5) use only two things: restricted growth, and the admissibility of the cut
points. Every deduction in §§3–8 invokes paper results whose hypotheses, as stated in main.tex, contain no (H1). I found no fatal, serious or moderate
error. The required fixes (§6) are:
* F1: a missing mean-zero hypothesis in one definition;
* F2: three overstated sentences about self-similar clusters;
* F3: a boundary convention in Step 4′.

None of them changes a statement that is used later.

| # | Claim in `constructor_G.md` | Verdict |
|---|---|---|
| 1 | ℓ_ν without (H1); Lemma 2.1 (absolute convergence; definition of ℓ̃_ν) | **VALID WITH FIXES** (F1) |
| 2 | Lemma 2.2 (approximation of window functions by Lipschitz functions) | **VALID** |
| 3 | Proposition 2.3 (ℓ̃_ν(G) = 0 for mean-zero G ∈ 𝒢) | **VALID** |
| 4 | Definition 2.4, Lemma 2.4 (window functionals; ℓ̃_ν(G) = −Σ_iΓ_{Ω_i}(g_i)) | **VALID** |
| 5 | Proposition 2.5 (window identity; existence and uniqueness of c) | **VALID** (optional O1: the single atom) |
| 6 | Remark 2.6 (relation with (H1)) | **VALID** |
| 7 | Lemma 3.2, Theorem 3.1 (atoms are isolated points of S), Corollary 3.3 | **VALID** |
| 8 | Theorem 4.1, Corollary 4.2 (`prob:gaps` for every k-reflectionless ν) | **VALID** |
| 9 | Theorem 4.3 (W_ν(e) = c at admissible two-sided points of S) and the paragraph after it | **VALID** |
| 10 | Theorem 5.1 (Theorem MP without (H1); Step 1′, Step 4′) | **VALID WITH FIXES** (F3) |
| 11 | Theorem 5.2, both proofs | **VALID** |
| 12 | Corollary 6.1 (`prob:full` without (H1); b·m_d in ℝ^d) | **VALID** |
| 13 | Lemma 6.3 (defect a²Θg(0) of the half-line Martin kernels), Corollary 6.2 | **VALID** |
| 14 | Corollaries 6.4, 6.5, Remark 6.6 | **VALID** (6.5 keeps the one-pass (†) mark of Corollary structure, as the constructor says) |
| 15 | Lemmas 7.2, 7.3, Proposition 7.1 (finite energy off A′) | **VALID** |
| 16 | Corollaries 7.4–7.6, Remark 7.7 | **VALID** (7.6 and 7.7 inherit the marks of the cited results, as stated) |
| 17 | Proposition 7.8, Corollary 7.9, Proposition 7.10 | **VALID**; the summary sentences about them need F2 |
| 18 | §8: Lemmas 8.1, 8.2, NS ⟺ ν(A″) = 0; Lemma H1-loc and NS correctly labelled open | **VALID** |
| 19 | §9 numerics | **VALID** (reproduced; evidence only) |
| 20 | Novelty | **NEW AS FAR AS WE CAN TELL** (§5) |

**Most dangerous step.** The most dangerous step is Lemma 2.2 together with Proposition 2.3 and Lemma 2.4(b). This is the passage from the
Lipschitz test functions of the definition to the discontinuous window functions G = Σ_ig_i1_{Ω_i}, including the bookkeeping of the
renormalization constants C_J and C_Ω. This is the place where the paper needed (H1), through `lem:pointwise` (main.tex 120, 680), and every later
result rests on it.

It survives for a structural reason. The smoothing error of G_n lives in the intervals (e, e+1/n) next to the finitely many cut points e. Every pair
(t,τ) that straddles a cut point is controlled by the cut-point inequality (1.1) and the one-sided integral ∫_{(e,e+1)}(τ−e)^{−β}dν(τ), which is
finite by the admissibility of e alone. No energy of ν near e enters.

The end-to-end test of §4 uses a measure for which (H1) fails inside the window. It reproduces the window functionals predicted by §2, constants
included, to 2·10^{−17}.

The second candidate is Step 4′ of Theorem 5.1 (convexity, monotone convergence, the direction of Fatou's lemma). It also survives. Moreover, the
main consequences do not need it: Theorem 5.2 and Corollary 6.1 also follow from Theorem 4.3, whose proof is a short one-sided kernel comparison.

**Novelty: NEW AS FAR AS WE CAN TELL** (§5). The searches found no prior answer to `prob:full` or `prob:gaps` without growth or energy conditions.
The closest results assume s-growth, minimality, or a bounded density.

## 1. Section 2: the extended pairing and the window identity

**1.1 The pairing needs no (H1).** In the paper (main.tex 101–110), ℓ_ν(g) = B_ν(g,ψ) + ∫k(gν)(1−ψ)dν for g ∈ Lip₀(ℝ) with ∫g dν = 0.
* B_ν converges absolutely for every locally finite ν, because |k(t−τ)H_{g,ψ}(t,τ)| ≤ C|t−τ|^{1−β} and H_{g,ψ} has compact support.
* The far part converges absolutely by restricted growth and ∫g dν = 0 (mean value theorem, eq:farbound).
* The value does not depend on ψ (`lem:local`, main.tex 551; restricted growth only).

So "k-reflectionless" (main.tex 110) is defined without (H1). (H1) enters only through `lem:pointwise` (main.tex 120 and 680). **Holds.**

**1.2 Lemma 2.1 (lines 132–149).**

(a) The cells are left-open and right-closed. So two points in different cells are separated by a cut point e with min(t,τ) ≤ e < max(t,τ), and
(1.1) gives |k(t−τ)| ≤ (max(t,τ)−e)^{−β}. Only the right half of the admissibility integral at e is used (Lemma 1.1(c)).
* An atom at a cut point e belongs to the cell on the left of e. Its straddling partners lie in (e,R), where the bound (x−e)^{−β} is
  ν-integrable.
* The resulting bound I_G ≤ L(2R)^{1−β}ν(J)² + 4‖G‖_∞ν(J)Σ_e∫_{(e,R)}(τ−e)^{−β}dν is correct.

(b) For R ≤ |t| < 2R, |t−τ| ≥ 1 on supp H. For |t| ≥ 2R and |τ| < R, every point between t−τ and t has modulus at least |t|/2, which gives the
mean value bound β2^{1+β}R|t|^{−1−β}. So C_R < ∞ by restricted growth. **Holds.**

**F1 (line 137).** As written, ℓ̃_ν(G) is defined for every G ∈ 𝒢, but (b) controls the far integral only for mean-zero G. When ∫G dν ≠ 0, the far
integral can diverge:
* k(Gν)(t) = k(t)∫G dν + O(|t|^{−1−β}) as |t| → ∞;
* restricted growth gives ∫_{|t|≥2R}|t|^{−1−β}dν < ∞, but not ∫_{|t|≥2R}|t|^{−β}dν < ∞ (for instance for ν = m₁).

Every later use has ∫G dν = 0: the functions G_n − λ_nψ_0 and H_n of Proposition 2.3, Lemma 2.4(b), and Proposition 2.5. So nothing downstream
changes.

The value of ℓ̃_ν does not depend on R either. For R < R′, compare the two near terms on (−R′,R′)² and (−R,R)². They differ by the two mixed blocks
(R ≤ |t| < R′)×J and J×(R ≤ |t| < R′). These blocks are equal by the oddness of k, converge absolutely because |t−τ| ≥ 2 on them, and together
give ∫_{R≤|t|<R′}k(Gν)dν. That is exactly the difference of the two far terms. Each proof uses a single R, so this is a remark, not a gap.

**1.3 Lemma 2.2 (lines 151–172): every limit interchange.**

*Setup.* With 2/n_0 smaller than the distances between cut points, each (e, e+2/n) lies in one cell. G_n interpolates linearly on [e, e+1/n]
between G(e) and G(e+1/n). Here G(e) is the value from the cell on the left of e, where g_i is Lipschitz up to and including e. Then:
* G_n ∈ Lip₀ and |G_n| ≤ ‖G‖_∞;
* G_n → G pointwise;
* ν({G_n ≠ G}) ≤ Σ_eν((e, e+1/n)) → 0, by continuity from above. The intervals are open at e, so an atom at e is not counted.

h_n = G_n − G is supported in U_n and is Lipschitz on (e, e+2/n) with constant L_n ≤ 2n‖G‖_∞ + L: h_n = 0 on [e+1/n, e+2/n), and h_n is
continuous at e+1/n.

*The three regions.* Fix τ ∈ (e, e+1/n).
* (i) t ≤ e. (1.1) with t ≤ e < τ gives |k(t−τ)| ≤ (τ−e)^{−β}. The contribution is at most 4‖G‖_∞ν(J)η_e(1/n), which tends to 0 by dominated
  convergence (Lemma 1.1(b)).
* (ii) e < t < e+2/n. Both points lie in (e, e+2/n), so |Δh_n| ≤ L_n|t−τ| and the integrand is at most L_n(2/n)^{1−β}. Lemma 1.1(b), used
  one-sidedly, gives ν((e, e+2/n)) ≤ (2/n)^βη_e(2/n). Since (2/n)^{1−β}(2/n)^{2β} = (2/n)^{1+β}, the contribution is at most
  2^{1+β}(2‖G‖_∞ + L/n)n^{−β}η_e(2/n)², which tends to 0.
* (iii) t ≥ e+2/n. Here t−τ ≥ t−e−1/n ≥ (t−e)/2. The contribution is at most 4‖G‖_∞2^βν((e, e+1/n))∫_{(e,R)}(t−e)^{−β}dν, which tends to 0.

*Coverage.* The integrand is symmetric and vanishes unless t or τ lies in U_n, and (e, e+2/n) ∩ U_n = (e, e+1/n). So the three regions cover all
pairs.

The only limits taken are the dominated and monotone convergences named above, and none of them involves an energy of ν. **Holds.**

**1.4 Proposition 2.3 (lines 174–184).**
* Lip₀ ⊂ 𝒢: a support can be enclosed in a window, since admissible points are dense. So ℓ̃_ν = ℓ_ν on mean-zero Lip₀ functions by
  `lem:local`(b), and ℓ̃_ν is linear on the mean-zero elements of 𝒢.
* λ_n = ∫G_n dν → 0 by dominated convergence: the functions are bounded, have a common compact support, and converge pointwise.
* For H_n = h_n − λ_nψ_0, the near part of ℓ̃_ν(H_n) is at most ½δ_n + ½|λ_n|I_{ψ_0}.
* The far part is at most C_R(2‖G‖_∞ν(U_n) + |λ_n|‖ψ_0‖_{L¹(ν)}), by Lemma 2.1(b): H_n is bounded, has mean zero, and is supported in
  (−R+1, R−1).

Only the identity ℓ_ν(G_n − λ_nψ_0) = 0 uses reflectionlessness. The convergence ℓ̃_ν(G_n − λ_nψ_0) → ℓ̃_ν(G) holds for every ν with restricted
growth and admissible cut points. That continuity statement is what §4 tests on a measure that is not reflectionless. **Holds.**

**1.5 Definition 2.4 and Lemma 2.4 (lines 186–215).**

(a) Let t ∈ Ω = (a,b] and τ ∉ Ω.
* The far part is bounded by eq:farbound.
* If τ ≤ a < t, then |k(t−τ)| ≤ (t−a)^{−β}; an atom at a contributes ν({a})(t−a)^{−β}.
* If t ≤ b < τ, then |k(t−τ)| ≤ (τ−b)^{−β}, which is ν-integrable by the admissibility of b.

So W^Ω(t) converges absolutely at every t ∈ Ω, including t = b. The integrated bound ν((−R,a])∫_Ω(t−a)^{−β}dν(t) < ∞ uses the right-admissibility
of a. The stated bound Lip(g)|Ω|^{1−β}ν(Ω)² on the self-interaction is true; it loses a factor ½, which is irrelevant.

(b) I re-derived the algebra:
* the split of J×J into four blocks, and the equality of the two mixed blocks by the oddness of k;
* N_i = −½∬_{Ω_i²}k(t−τ)(g_i(t)−g_i(τ)) − ∫_{Ω_i}g_i(t)∫_{J∖Ω_i}k(t−τ)dν(τ)dν(t);
* the combination −∫_{J∖Ω_i}k(−τ)1_{|τ|>1}dν − C_{Ω_i} = −C_J;
* Fubini on (supp G)×(ℝ∖J), with the bound ‖G‖_∞βR^{2+β}|τ|^{−1−β}.

The C_J terms cancel because ∫G dν = 0. This cancellation is where the global mean-zero condition is used, and it is why c is one constant rather
than one constant per window. §4 checks this bookkeeping on windows that carry mass in {|τ| > 1}, where C_Ω ≠ 0. **Holds.**

**1.6 Proposition 2.5 (lines 217–229).**
* *Far windows.* Theorem F (main.tex 200; it assumes only that ν ≠ 0 is finite and k-reflectionless) shows that ν is infinite. So every set {|t| > R} carries mass, and
  admissible endpoints exist in every interval (Lemma 1.1(a)).
* *Independence of c.* Apply (2.1) with (Ω, g) = (Ω′_j, 1) and a far window Ω″ disjoint from Ω̄′_1 ∪ Ω̄′_2. This gives c(Ω′_1) = c(Ω″) = c(Ω′_2).
  Disjoint closures are needed only to place both windows in one function of 𝒢.
* *Uniqueness.* Some window has positive mass. Windows of zero mass satisfy the identity trivially.
* *The single atom (excluded by hypothesis).* For ν = wδ_p the identity also holds, with c = W_ν(p) = −wk(−p)1_{|p|>1}. If p ∈ Ω, then
  W^Ω(p) = −C_Ω = −wk(−p)1_{|p|>1}, and the self-interaction vanishes since k(0) = 0. If p ∉ Ω, both sides vanish. This is optional remark O1; the
  constructor's statement is correct as it stands.

**Holds.**

**1.7 Remark 2.6 (lines 231–241).**
* If E(Ω) < ∞, Tonelli gives ν-a.e. admissibility in Ω, and the field splits as W^i + W^Ω.
* Fubini and antisymmetrization give ∫_Ω gW^i dν = ½∬k(t−τ)(g(t)−g(τ)).
* The π-λ argument for (W_ν − c)ν|_O = 0 is correct: μ is a finite signed measure on each compact interval of O, and windows approximate (a,b] from
  above.

**Holds.**

**1.8 An attack that fails: a measure with a pairing defect.**

Let ν_λ = t_+^{β/2−1}dt. For this measure:
* 0 is not admissible, and (H1) fails at 0;
* ν_λ is not reflectionless: Proposition G (main.tex 204) gives ℓ(g) = Θg(0), with Θ = π cot(πβ/2)B(β/2, 1−β) > 0.

Lemmas 2.1, 2.2 and 2.4 and the continuity half of Proposition 2.3 do not use reflectionlessness. Combine them with Proposition G, and with Remark
2.6 on a reference window inside (0,∞), where (H1) holds and W_ν = c₀. They then predict that for every window Ω not having 0 as an endpoint,

Γ_Ω(g) = c₀∫_Ω g dν_λ − Θg(0)1[0 ∈ Ω], with c₀ = 2/β the field of ν_λ on (0,∞).

In other words, the defect of the window identity sits exactly at the non-admissible point. It is invisible to windows that do not contain that point,
and it is the full defect Θ for windows that do. For Ω = (−1,1] this gives F(Ω) = 4/β² − Θ. Computed directly by quadrature, F agrees with this to
18 digits (for β = ½: F = −0.47487349970749 = 16 − Θ).

The test shows two things:
* §2 does not secretly rely on (H1): the identity fails for ν_λ by exactly the defect of the pairing, no more and no less;
* the admissibility of the cut points is used in an essential way: a "window" (0,b] with the non-admissible cut point 0 would carry the defect.

For a reflectionless ν there is no defect anywhere, so non-admissible interior points are harmless, as the constructor claims. Mixtures with the
reflectionless density t_+^{β/2}dt are in §4.

## 2. Sections 3–6: the deductions and the cited results

**2.1 Lemma 3.2, Theorem 3.1, Corollary 3.3 (lines 243–287).**

*Lemma 3.2.* Ω = (a,r] ⊂ (0,¼], so C_Ω = 0. Split ℝ∖Ω into {0}, P = [−½,a]∖{0}, (r,½] and {|τ| > ½}:
* L_a ≥ 0, because τ ≤ a < t on P;
* 0 ≤ R_r(t) ≤ Ψ(r) < ∞, because the cut point r is admissible;
* |F_far| ≤ C_F on [0,¼]. I re-derived this bound: 4^β + 1 on ½ < |τ| ≤ 2, and β·¼·(|τ|/2)^{−1−β} = β2^{β−1}|τ|^{−1−β} for |τ| > 2. It needs
  restricted growth only.

Integrating against ν|_Ω and dividing by ν(Ω) > 0 gives Ψ(r) ≥ wr^{−β} − C_F − c ≥ wr^{−β} − C_1. The atom stays outside the window, so its term
wt^{−β} ≤ wa^{−β} is integrable for each fixed a, and a^{−β} never enters the result.

*Theorem 3.1.* The reductions (translation, and reflection by Lemma 1.2) are valid. Then:
* An admissible a ∈ (0,r) with ν((a,r]) > 0 exists, by continuity from below and density of admissible points.
* Integrating over (s,2s) gives ∫_s^{2s}Ψ ≥ ws(2s)^{−β} − C_1s.
* I re-derived `lem:average` by Tonelli: the inner integral is at most (3s)^{1−β}/(1−β) for τ ∈ (s,4s], and at most 2^βsτ^{−β} for τ > 4s.
* The rearranged inequality w ≤ (2^β3^{1−β}/(1−β))ν((s,4s]) + 4^β∫_{(4s,1/2]}(s/τ)^βdν + 2^βC_1s^β is correct.
* All three terms tend to 0: the first by continuity from above (the atom is at 0 and is excluded), the second by dominated convergence (the bound is
  4^{−β} on a finite measure), the third trivially.

The paper's two uses of (H1) (Remark IPhyp(a), main.tex 2289) are both replaced by Proposition 2.5.

*Corollary 3.3.* (a) uses κ(p,p) = −k(−p)1_{|p|>1} and C_Ω = w_pk(−p)1_{|p|>1}, so W_ν(p) = W^Ω(p) and F(Ω) = w_pW_ν(p). (b) and (c) are
immediate.

**All hold.**

**2.2 Theorem 4.1 and Corollary 4.2 (lines 291–328).**

(i) b ∈ S and ν((a,b]) = 0 force m_y > 0 for every y > b. ν_f ≠ 0 by Theorem F: if ν_f = 0, then ν is a single atom in (b, b+δ], and then b ∉ S.
* ν_f vanishes on (a, b+δ], so `lem:gap` (main.tex 2405; ν ≠ 0 and restricted growth only) makes Φ of class C¹ there.
* I re-derived the decomposition W^{Ω_y}(t) = ∫_{(y,b+δ]}k(t−τ)dν + Φ(t) − C′, using C_{Ω_y} = ∫_{(b,y]}k(−τ)1_{|τ|>1}dν.
* The sign bound k(t−τ) ≤ −(τ−b)^{−β} for b < t ≤ y < τ is correct.
* Monotone convergence applies as y ↓ b. The average of Φ over (b,y] tends to Φ(b) by continuity, with no measure-theoretic subtlety, since
  m_y > 0.
* The splitting of eq:field at b gives W_ν(b) ≥ c, and the left limit follows by monotone convergence.

(ii) Reflection gives the mirror statement. The identity č = −c uses windows whose endpoints are non-atoms. Then the reflected window [−v,−u) and the
ν̌-window (−v,−u] differ by a null set, and κ̌(−t,−τ) = −κ(t,τ) gives F_ν̌ = −F_ν.

(iii) c ≤ W_ν(b−) < W_ν(a+) ≤ c is a contradiction, by the strict monotonicity in `lem:gap`.

Corollary 4.2 matches the wording of `prob:gaps` (main.tex 2399). The ℝ^d statement follows from Theorem A (main.tex 127; local finiteness only).
**All hold.**

**2.3 Theorem 4.3 (lines 330–355).** Let t ∈ Ω_y = (e,y] and τ ∉ Ω_y with τ ≠ e.
* κ(t,τ) ≤ κ(e,τ): if τ < e, then t−τ > e−τ > 0; if τ > y, then 0 < τ−t < τ−e; and the compensator is the same for t and e.
* The hypothesis ν({e}) = 0 is necessary. At τ = e the inequality fails, since k(t−e) > 0 = k(0).
* Both integrals converge absolutely, by Lemma 2.4(a) and the admissibility of e.
* Subtracting C_{Ω_y} gives W^{Ω_y}(t) ≤ W_ν(e) + η⁺(y), and η⁺(y) ≤ η_e(y−e) → 0. Proposition 2.5 then gives c ≤ W_ν(e).
* (b) follows by reflection, with č = −c.
* The consequence uses that a point of S∖A that fails (a) or (b) is an endpoint of a gap, and gap endpoints are countable.

The paragraph after the theorem is also valid. Under (H1) it recovers `lem:pointwise`. Off A′ it uses Proposition 7.1, whose proof does not use
Theorem 4.3, so there is no circularity. Tonelli on E(K) < ∞ gives ν-a.e. admissibility.

Observation: even under (H1), the paper had W_ν = c only ν-a.e. (and on int S by Remark AC). Theorem 4.3 gives the value at every admissible two-sided
point, hence Lebesgue-a.e. on S. This is consistent with Proposition FAT and Theorem IP. **Holds.**

**2.4 Theorem 5.1 (lines 357–405).**

*Step 1′.* ν^e ≠ 0 by Theorem F. W^e is C¹ on I by `lem:gap`. W^e ∈ L¹(ν_I) follows from W^e = W^Ω + C_I on I (Ω = (a,b], ν({b}) = 0) and Lemma
2.4(a). The paper's (EL) is indeed not used.

*Step 4′, checked against the paper's Step 4 (main.tex 2093–2101).*
* *Convexity.* φ(s) = Φ(μ_s) is convex: Q_s(u) − Q_s(v) ≥ 0 is affine in s, r ↦ −r^{1−β}/(2(1−β)) is convex on [0,∞), and −G is convex. So the
  difference quotients (φ(s)−φ(0))/s are nondecreasing in s, and they decrease as s ↓ 0.
* *Monotone convergence.* The integrands D_s and E_s decrease to D_0 and E_0 and are bounded above by their bounded values at s = 1. Monotone
  convergence, applied to (bound − D_s) ↑ (bound − D_0) ≥ 0, gives φ(1)−φ(0) ≥ ∬D_0 + ∫E_0 ∈ [−∞,∞).
* *The limit.* With g = (T − id)∘Q_0 and T nondecreasing, ΔT has the sign of Δ_0, so sign(Δ_0)(g(u)−g(v)) = |ΔT| − |Δ_0|. Hence
  D_0 = −½|Δ_0|^{−β}|ΔT| + ½|Δ_0|^{1−β}. The second part is integrable, so the split is legitimate. The image of du dv under (Q_0,Q_0) is ν_I⊗ν_I,
  and the diagonal is null. This gives 𝒟(T).
* *Approximation.* T_n(x) = n∫_x^{x+1/n}T → T(x+), so T_n → T at continuity points of T, hence ν_I-a.e. T_n is nondecreasing, Lipschitz, and has
  values in Ī.
* *Fatou.* The integrands of A are nonnegative and converge ν_I⊗ν_I-a.e., so A(T) ≤ liminf A(T_n). A enters 𝒟 with the factor −½, so
  𝒟(T) ≥ limsup 𝒟(T_n). This is the favourable direction, as the constructor says. The linear term converges by dominated convergence, with the bound
  |W^e − c′|·|I| ∈ L¹(ν_I).
* *The identity 𝒟(T_n) = 0.* For nondecreasing Lipschitz T_n, k(t−τ)(g_n(t)−g_n(τ)) = |t−τ|^{−β}|T_n(t)−T_n(τ)| − |t−τ|^{1−β}. Together with
  W^e − c′ = W^Ω − c on I, this gives 𝒟(T_n) = −[Γ_Ω(g_n) − c∫g_n dν] = 0 by Proposition 2.5.
* So 𝒟(T) ≥ 0. A posteriori A(T) < ∞, so the bound ∈ [−∞,∞) is never −∞.

F3: the paper defines Q_μ(u) only for 0 < u < m (main.tex 2093). So T = Q_1∘F_0 is undefined where F_0 ∈ {0, m}. This set is ν_I-null, but it can
contain intervals of I, and T is needed there because T_n averages T against dt. The fix is a convention (§6).

*Step 5 and the exhaustion* are unchanged. The exhaustion uses the continuity of V.

**Holds with F3.**

**2.5 Theorem 5.2 (lines 407–423), both proofs.**

*First proof.* J ⊂ S has no atom by Corollary 3.3(b). Subintervals I with admissible endpoints have ν(I) > 0, and Theorem 5.1 makes V constant on I.
Exhaustion gives W_ν = c a.e. on J. Then ∫Lφdν = −∫W_νφ′dt = 0 by `lem:derivative`(b), and `lem:weyl` applies. Positivity follows from the Poisson
formula on I and ν(J∖Ī) > 0, with P_I(x,·) > 0 off Ī.

*Second proof.* Points of J are not gap endpoints, so Theorem 4.3 gives W_ν = c at every admissible non-atom point of J, hence Lebesgue-a.e. Then
∫Lφdν = 0 by `lem:derivative`(b), and `lem:weyl` gives a continuous density, hence no atoms in J. The second proof is independent of Step 4′ and of
Theorem 5.1, as claimed.

**Both hold.**

**2.6 Section 6 (lines 425–487).**

*Corollary 6.1.* Proposition M (main.tex 274) assumes only local finiteness and restricted growth. Both routes to W_ν = c Lebesgue-a.e. on ℝ are
valid: Theorem 5.2 with J = ℝ, or Theorem 4.3 directly, since S = ℝ has no gap endpoints and no isolated points. b > 0 because ν ≠ 0. The ℝ^d
statement follows by Theorem A. **Holds.**

*Lemma 6.3.* I checked every estimate.
* The fields: ∫k(t−τ)τ^λdτ = 0 (Proposition G(i)), so the renormalized field of t^λ on (0,∞) is ∫_1^∞τ^{λ−β}dτ = 2/β. The field of t^σ is constant
  by `lem:powerfield`.
* The scaling exponents: 2−β+2λ = 0, 2−β+λ+σ = 1, and 2−β+2σ = 2.
* The bounds: 0 < e_1 ≤ C min(1, x^{λ−1}) (from Proposition G); |e_2| ≤ 2·3^σ/(1−β) on (0,2); and |e_2(x)| ≤ Cx^{σ−1} for x ≥ 2, where the mean value
  bound uses x − v ≥ x/2.
* The terms: the cross term is O(ε), since both of its integrands are integrable on (0,∞) (exponents λ > −1 at 0 and β−2 < −1 at ∞). The b² term is
  O(ε^{2−β}).
* A cross-check: the cross energy ∬_{(0,1)²}|t−τ|^{−β}t^{σ−1}τ^σ dtdτ is finite (scaling degree 1 > 0). So the cross part of ∫gE_εdν, an integral
  over {|t−τ| < ε}, also tends to 0 by dominated convergence.
* §4 confirms ℓ_ν(g) = a²Θg(0) numerically, cross term included.

**Holds.**

*Corollary 6.2.* Theorem U (main.tex 331) assumes restricted growth, ν((−∞,0)) = 0, and σ-harmonicity on (0,∞), and it gives ν({0}) = 0. Lemma 6.3
then gives a = 0. In (b), Theorem 5.2 supplies σ-harmonicity on (0,∞). **Holds.**

*Corollary 6.4.* Atoms are isolated (Theorem 3.1). There is no bounded gap (Theorem 4.1(iii)), so S is a closed interval. A bounded S makes ν finite,
hence a single atom (Theorem F). **Holds.**

*Corollary 6.5.* The paper's proofs of Theorem R(a) and of Corollary structure (main.tex 2317–2336) use exactly Theorem T(iii), Theorem AC, Theorem IP,
Corollary AC′, and the fact that an isolated point of S is an atom. Each has an (H1)-free replacement here: Theorem 4.1(iii), Theorem 5.2, Theorem 3.1
and Corollary 3.3(b). The one-pass (†) mark of Corollary structure is kept, as the constructor says. **Holds.**

*Remark 6.6.* Gap points are admissible (`lem:gap`). For admissible r ∈ (g,¼], the interval (a,r) is a neighbourhood of g ∈ S, so ν((a,r]) > 0, and
Lemma 3.2 applies. **Holds.**

**2.7 Cited results: hypotheses as stated in main.tex.**

| Paper result (main.tex) | Used in | Stated hypotheses | (H1)? |
|---|---|---|---|
| `lem:local` (551) | 2.1, 2.3 | restricted growth, g ∈ Lip₀, ∫g dν = 0 | no |
| `lem:truncated` (660), `lem:field`(a) (648) | 6.3 | restricted growth | no |
| `lem:derivative`(b) (1010) | 1.1(a), 4.3, 5.1, 5.2 | restricted growth (Tonelli) | no |
| `lem:gap` (2405) | 4.1, 5.1, 6.6, 3.3 | ν ≠ 0, restricted growth | no |
| `lem:weyl` (1735), `lem:edge` (1763) | 5.2, 7.2, 7.7 | σ-harmonic on an open set | no |
| Theorem U (331) | 6.2 | restricted growth, ν((−∞,0)) = 0, σ-harmonic on (0,∞) | no |
| Theorem F (200) | 2.5, 4.1, 5.1, 6.4 | finite, k-reflectionless | no |
| Proposition M (274) | 6.1 | restricted growth | no |
| Proposition G (204), `lem:powerfield` (1043) | 6.3, §4 | explicit measures | no |
| `lem:window` far bound, eq:CF (2236–2259) | 3.2 | restricted growth (the far bound only) | no |
| `lem:average` (2261) | 3.1, 6.6 | Tonelli | no |
| `lem:Qmoment` (1167) | 7.8, 7.9 | ∫(1+\|τ\|)^{−β}dν < ∞, two-sided | no |
| Theorem S (310), `lem:selfsim`(b) (1546) | 7.5, 7.9 | (H1) only if κ ≥ β | supplied by Proposition 7.1 when A′ ⊂ {0}; used without it only for κ < β |
| `lem:cusp` (2118) | §8 observations | restricted growth, admissible atom | no |
| Theorem A (127) | 4.2, 6.1 | local finiteness | no |

## 3. Sections 7–8

**3.1 Lemma 7.2 (lines 493–500).** The Poisson ratio has two factors:
* the first is at most ((|I|²/4)/(θ(1−θ)|I|²))^σ ≤ (2θ)^{−σ}, using θ ≤ ½;
* the second, |x′−y|/|x−y|, is at most 1 + θ^{−1}, because |x−y| ≥ θ|I| for y ∉ Ī.

So C_H(θ) = (2θ)^{−σ}(1+θ^{−1}) is correct. **Holds.**

**3.2 Lemma 7.3 (lines 502–518).**
* Admissibility of b comes from Theorem 4.1(i), and the density on (b, b+δ) from Theorem 5.2.
* (7.1) follows from (τ−b)^{−β} ≥ (2^{−j}δ′)^{−β} on I_j.
* *Separated pairs.* t − τ > 2^{−j−2}δ′. Summing gives at most 2·4^βMN.
* *Neighbouring pairs.* |Ĩ_j| = (15/8)2^{−j}δ′, and the distance of D̄_j from ℝ∖Ĩ_j is exactly 2^{−j−3}δ′ = |Ĩ_j|/15 at the left end (2^{−j}δ′ at the
  right end). So θ = 1/15 is admissible in Lemma 7.2.
* Since I_j ⊂ D_j, inf_{D_j}ρ ≤ m_j/|I_j|. With ∬_{D_j²}|t−τ|^{−β} = 2ℓ_j^{2−β}/((1−β)(2−β)), this gives m_j²(2^{−j}δ′)^{−β} up to a constant. Each
  D_j² serves at most three pairs, so the neighbouring pairs contribute at most 3CMN.

**Holds.**

**3.3 Proposition 7.1 (lines 520–534).** For x ∉ A′ = Ā∖A, the four cases are exhaustive: x ∉ S; x ∈ A; x ∈ int S; or x ∈ S∖(Ā ∪ int S).

In the last case:
* O is open and Λ = O ∩ S is a nondegenerate interval (Corollary 6.5(a)).
* x is an endpoint of Λ inside O, because int Λ ⊂ int S.
* On the side away from Λ there is an interval in ℝ∖S; on the other side there is an interval in int Λ; and ν({x}) = 0.
* These are exactly the hypotheses of Lemma 7.3.

The globalization is valid. Any two points of K closer than the Lebesgue number lie in a common U_{x_i}, and the remaining pairs contribute at most
λ^{−β}ν(K)². **Holds.**

**3.4 Corollaries 7.4–7.6 and Remark 7.7 (lines 548–581).**
* *7.4.* The scaling degree of the energy is 2−2α−β ≤ 0 for α ≥ 1−β/2, and A′ is closed. The singular continuous part is carried by A′ (Corollary
  6.5(c)).
* *7.5.* Theorem S needs (H1) only for κ ≥ β. There `lem:selfsim`(b) reduces (H1) to the off-diagonal energy on [1,λ²)², which is at most
  E([1,λ²]) < ∞ by Proposition 7.1.
* *7.6.* A′ = ∅ gives (H1) by Proposition 7.1. For a half-line minus finitely many intervals, the atoms are the finitely many degenerate components.
* *7.7.* U ∩ Ā = ∅, and an endpoint of O outside U is a gap endpoint that is not an atom (`lem:edge`, or Theorem 3.1), with no atoms accumulating on
  either side. So Ō ∩ A′ = ∅ and E_{ν_0}(O) ≤ E_ν(Ō) < ∞. The rest of `lem:dirichlet` and Corollary T′ keeps its one-pass (†) status, as stated.

**All hold.**

**3.5 Proposition 7.8 (lines 585–623).**
* *Shell bound.* T(R) ≤ C_βη(R)R^{−β/2}, so `lem:Qmoment` applies.
* *(7.2) and (7.3).* I re-derived both sign splits, including the pairs with t = 0 or τ = 0: g_±(0) = 0, and those pairs fall into C_R or C′_R with
  the correct sign.
* *A_1 ≤ 0.* ψ_R is nondecreasing on (0,R].
* *The tail bound |A_2| ≤ C_0Sε(R).* In case (i), t − τ ≥ t/2. In case (ii), ψ_R is (S/R)-Lipschitz on [R/2,∞), and the integrand vanishes unless
  t, τ < 3R. In case (iii), v − u > R > u/2 gives v − u > v/3.
* *ε(R) → 0.* ε(R) ≤ C′_βη(R)², and the value of C_0 is irrelevant.
* *Conclusion.* The three cases Λ > 0, Λ < 0 and Λ = 0 each give a contradiction, with a, a′, c_1 > 0 fixed by R_0.

**Holds.**

**3.6 Corollary 7.9 and Proposition 7.10 (lines 625–668).**

*Corollary 7.9.* I checked all cases:
* κ < 0 gives ν = 0.
* κ = 0 gives a multiple of δ_0.
* 0 < κ < β/2: Proposition 7.8 applies, and the scaling of a single atom forces p = 0, which is excluded.
* κ = β/2, scaling: Q_ν(g(·/λ)) = λ^{2κ−β}Q_ν(g), and κ ≠ β gives Λ = 0.
* κ = β/2, one-sided: Theorem S excludes it (κ < β, no (H1) needed).
* κ = β/2, two-sided: ε(R) = O(1), C_R ↑ C_∞, and every scale with λ^j ≥ S contributes S(2λ)^{−β}a⁺a⁻. So C_∞ = ∞, a contradiction.
* *(H1).* E(λ^jK_0) = λ^{j(2κ−β)}E(K_0). K_0 is compact in ℝ∖{0} ⊂ ℝ∖A′. Neighbouring shells lie in K_{max(j,j′)}, separated shells have
  |t−τ| ≥ λ^{j−1}(1−λ^{−1}), and ν({0}) = 0 justifies the shell decomposition.

*Proposition 7.10.*
* The mixed blocks give C(S).
* κ(t,τ) ≥ κ(b,τ) for t ∈ Ω and τ ∉ Ω, so W^Ω ≥ W^Ω(b) on Ω.
* Monotone convergence gives C(S)/S ↑ X as S ↓ 0.
* W^Ω(b) = W_ν(b) − ∫_{(a,b)}(b−τ)^{−β}dν, since κ(b,τ) + k(−τ)1_{|τ|>1} = k(b−τ) and k(0) = 0.
* The second proof of κ > β/2 in the two-sided case (X = ∞ when κ ≤ β/2) is valid.

**Both hold.**

**F2 (wording).** Corollary 7.9 proves (H1) only when A′ ⊂ {0}. Three sentences state more:
* line 54: "So self-similar clusters, symmetric or not, never violate (H1)";
* line 545: "no self-similar cluster, one-sided or two-sided, violates (H1)";
* lines 647–648: "their asymmetric versions with any number of atoms per scale period".

A cluster with infinitely many atoms in a scale period {1 ≤ |t| < λ} has accumulation points of atoms away from 0, so A′ ⊄ {0}, and Corollary 7.9
says nothing about (H1) for it. The texts of Corollaries 7.5 and 7.9 themselves are correct.

**3.7 Section 8 and the open claims (lines 538–546, 670–708).**
* *Lemma 8.1.* The intervals (l_x, x) are pairwise disjoint. If x < x′, then x ∈ Ā cannot lie in the atom-free interval (l_{x′}, x′), so the intervals
  are disjoint, and there are countably many such x. A′ has no atoms (Corollary 6.5(b)). So ν(A′∖A″) = 0.
* *Lemma 8.2.* Valid.
* *NS ⟺ ν(A″) = 0.* Proved, by Corollary 6.5(c) and Lemma 8.1.
* *The reduction "(H1) ⟺ H1-loc at every point of A′".* Valid, by Proposition 7.1 and compactness.
* *Lemma H1-loc and NS.* Both are correctly marked **[failed]**, with no proof and no counterexample claimed.
* *The two heuristics* (lines 670–673 and 701–706). Correctly marked [heuristic]. Nothing in them is used.
* *The observations at lines 695–699.* V is constant on the components of int S, strictly concave in gaps, and has a strict local minimum at atoms:
  `lem:cusp` with W_ν(p) = c from Corollary 3.3(a). Valid without (H1).

## 4. Numerics (evidence only)

**Reproduction of `code_G/`.** Rerun with one thread at nice 10:
* `sym_cluster.py` (3.6 s) and `two_atom.py` (2.3 s): output identical to the stored files. In `two_atom.py`, the zeros with w > 0 have
  κ ∈ (1, 1+β), and none has κ ≤ β/2.
* `check_prop78.py`: "200 trials done; max |A_2|/(C_0 S eps) = 0.0333", as stored.

**Independent end-to-end test of §2 without (H1)** (`code_hostile_G/window_defect.py`).

*The measures.* ν = A t_+^{β/2−1}dt + B t_+^{β/2}dt, for β ∈ {0.3, 0.5, 0.8} and (A,B) ∈ {(1,0), (0,1), (1,1), (1,3), (2,1)}.
* For A > 0, 0 is not admissible and (H1) fails at 0.
* For A = 0, ν is k-reflectionless.
* The field is constant on (0,∞), equal to c = 2A/β − 2B/(2−β).

*The windows.* (−1,1], (−0.5,0.7], (−1,2.5], (0.25,1], (0.5,2], (1.5,3]. Three of them, (−1,2.5], (0.5,2] and (1.5,3], carry mass in
{|τ| > 1}, so C_Ω ≠ 0 for them.

*The test functions.* g = 1 throughout, and g = t, t² for (A,B) ∈ {(1,0), (1,1)} on the windows with b ≤ 1. Here g(0) = 0, so these test the
self-interaction term with no defect.

*Method.* Γ_Ω(g) is computed directly from Definition 2.4 by iterated quadrature, with no use of Lemma 2.2, Proposition 2.3 or Lemma 6.3. Two
numerical devices are used:
* the substitution τ = s^{2/β} at 0;
* a tail substitution τ = Mv^{−2/β}, which makes the leading term τ^{−1−β/2}dτ constant. A first run without it lost accuracy in the slowly decaying
  exterior tail, giving errors of 10^{−5}–10^{−3} for B > 0; the rerun recorded here uses it.

*The prediction.* Γ_Ω(g) = c∫_Ω g dν − A²Θg(0)1[0 ∈ Ω]. It follows from Lemmas 2.1–2.4 combined with Lemma 6.3; the cross term AB is absent.

*Results.* 126 evaluations, about 11 minutes on one core. The maximum relative error is 1.6·10^{−17}.

| Measures | Evaluations | With defect (0 ∈ Ω, A > 0) | Max relative error |
|---|---|---|---|
| t_+^{β/2−1}dt alone, (A,B) = (1,0); (H1) fails at 0 | 36 (18 with g = t or t²) | 9 | 4.3·10^{−18} |
| t_+^{β/2}dt alone, (A,B) = (0,1); reflectionless | 18 | 0 | 1.5·10^{−18} |
| mixtures (1,1), (1,3), (2,1); (H1) fails at 0 | 72 (18 with g = t or t²) | 27 | 1.6·10^{−17} |

*The size of the defects.* A²Θ is 44.75 and 179.0 at β = 0.3, 16.47 and 65.90 at β = 0.5, and 6.98 and 27.92 at β = 0.8. So the predicted defect is
confirmed with a margin of about fifteen orders of magnitude.

*The cross term.* If the cross term of Lemma 6.3 did not vanish, the mixtures would deviate from the prediction by a multiple of AB of order one.

*Two instances.*
* β = ½, (A,B) = (1,3): here c = 0, and Γ_{(−1,2.5]}(1) = −16.474873499707 = −Θ. The window functional is the defect alone.
* β = 0.8, (A,B) = (0,1), Ω = (−1,1]: Γ = −1.1904761904762 = cν(Ω), with c = −2/1.2 and ν(Ω) = 1/1.4.

*Imaginary parts.* Some entries print imaginary parts of size 10^{−23}–10^{−43}. They come from rounding in the substitutions and are negligible.

No verdict above rests on these numerics.

## 5. Novelty: NEW AS FAR AS WE CAN TELL

**The question.** Is `prob:full` (full support forces b·m₁, hence b·m_d for product measures) or `prob:gaps` (every bounded gap has an atom at an
endpoint) known without growth or energy conditions beyond restricted growth?

**Searches.** These were done in this pass, in addition to those recorded in `audit_hostile_E.md` §4 and `audit_hostile_F.md` §4.
* arXiv API:
  * abstracts containing "reflectionless" and "measure" (47 records);
  * abstracts containing "reflectionless" and one of Riesz, Calderon, Cauchy, singular (50);
  * all fields containing "reflectionless" and "Riesz" (4).
* OpenAlex:
  * search "reflectionless measures", 2024 onward (847 records, mostly physics; the top-ranked records were screened);
  * search "reflectionless Riesz transform" (92);
  * lists of citing works for the Jaye–Nazarov–Reguera–Tolsa memoir (14), Jaye–Nazarov II (15), Jaye–Nazarov I (11) and Prat–Tolsa (1).
* Four web searches:
  * classification of reflectionless measures for the s-Riesz transform in codimension below one without growth conditions, and full-support
    rigidity;
  * one-dimensional Riesz equilibrium measures whose potential is constant on the support, with gaps and atoms;
  * Liouville theorems for the fractional Laplacian with measure data;
  * classifications of reflectionless measures that are hyperplane, product or periodic.

**Findings.** None of these overlaps with the claims.
* *Jaye–Nazarov–Reguera–Tolsa*, memoir (arXiv:1602.02821). The full description of reflectionless measures "remains an interesting open problem"
  (the passage quoted at main.tex 75). Their examples, m_d, a hyperplane, and periodic stacks of hyperplanes, are all products. No growth-free rigidity
  statement is made.
* *Jaye–Nazarov II*, Proposition 3.3. For s ∈ (d−1,d), the only nice reflectionless measure (μ(B(x,r)) ≤ Λr^s) is zero. Niceness excludes m_d and
  every measure considered here.
* *Prat–Tolsa* (arXiv:1502.01483). Nonexistence for s ∈ (0,1) under L²(μ)-boundedness, hence under s-growth, which excludes b·m₁.
* *A 2026 preprint on Riesz transforms of integer order* (arXiv:2609.32179). Lipschitz graphs, with polynomial growth.
* *A 2026 preprint on reflectionless measures in the spectral-theory sense* (arXiv:2609.27133). Cauchy kernel (β = 1), Widom sets, and an a.e.
  condition on a set of positive length; it constructs such measures with singular continuous components. The kernel and the notion are different.
  It is relevant only as an analogy for Lemma NS, since in that setting the analogue of NS fails. A related spectral-theory preprint
  (arXiv:2610.18259) is also different.
* *An unrefereed 2026 preprint (A. Koide) on critical measures for the logarithmic energy*, via the Cauchy transform. Different kernel and problem.
* *Riesz equilibrium problems.* Chafaï–Saff–Womersley (arXiv:2108.00534); Dragnev–Orive–Saff–Wielonsky (arXiv:2104.03733); point-mass external
  fields (arXiv:1905.03618). These concern finite measures and energy minimizers, not infinite measures with a weak constant-field condition.
* *Liouville theorems.* Fall (Proc. AMS 2016); Alibaud–del Teso–Endal–Jakobsen (arXiv:1807.01843); Kim–Lee (arXiv:2507.09587). These are about
  functions, not measures whose field is constant only on their support. Proposition M of the paper is the Liouville step, and it is credited there.
* *The window and antisymmetrization device* is standard, and the paper credits it for Theorem T. Using it to remove an energy hypothesis is new as
  far as we can tell.

**Conclusion.** The positive answers to `prob:full` and `prob:gaps` for every k-reflectionless measure (Corollaries 6.1, 4.2), and the (H1)-free
Theorems 3.1, 4.3, 5.2 and Proposition 7.8, are **NEW AS FAR AS WE CAN TELL**. The caveat is unchanged from the sixth pass: a statement about
critical points of one-dimensional Riesz energies with negative exponent could exist under a different name. The closest results found assume
minimality, a bounded density, or s-growth.

## 6. Required fixes (all minor, fully specified)

* **F1 (Lemma 2.1, line 137).**
  * Replace "We put ℓ̃_ν(G) = …" by "For G ∈ 𝒢 with ∫G dν = 0 we put ℓ̃_ν(G) = …; the far integral converges absolutely by (b)".
  * Add: "(For ∫G dν ≠ 0 the far integral may diverge. The value does not depend on R: enlarging R moves ∫_{R≤|t|<R′}k(Gν)dν from the far term to
    the near term.)"
  * Replace "If moreover G ∈ Lip₀" by "If moreover G ∈ Lip₀ (still with ∫G dν = 0)".
* **F2 (lines 54, 545, 647–648).**
  * Line 54: replace "So self-similar clusters, symmetric or not, never violate (H1)." by "So self-similar clusters whose atoms accumulate only at
    0 (A′ ⊂ {0}), symmetric or not, never violate (H1)."
  * Line 545: replace "no self-similar cluster, one-sided or two-sided, violates (H1)" by "no self-similar cluster with A′ ⊂ {0}, one-sided or
    two-sided, violates (H1)".
  * Lines 647–648: replace "with any number of atoms per scale period" by "with finitely many atoms per scale period (more generally, with
    A′ ⊂ {0})".
* **F3 (Step 4′, line 380).** After "With F_0, Q_0 and Q_1 as in the paper", add: "extend Q_1 to [0,m] by Q_1(0) := Q_1(0+) and Q_1(m) := Q_1(m−),
  which lie in Ī". Then T = Q_1∘F_0 is defined and nondecreasing on all of I, as the approximation step needs, and the sets {F_0 = 0} and
  {F_0 = m} are ν_I-null, so nothing else changes.

**Optional.**
* O1 (Proposition 2.5): the identity also holds for a single atom wδ_p, with c = W_ν(p) = −wk(−p)1_{|p|>1}, so the hypothesis "not a single
  atom" could be dropped there.
* O2 (Lemma 2.4(a)): the factor ½ in the self-interaction bound is lost; harmless.
* O3 (Lemma 6.3): the cross term also vanishes by dominated convergence, since the cross energy is finite near 0.

## 7. Status for the ledger

`constructor_G.md`: **VALID WITH FIXES** (F1–F3, all minor). This is one hostile pass; two-pass status awaits the blind reconstruction of this
round. The following are proved without (H1):
* Proposition 2.5 (window identity), Theorems 3.1, 4.1, 4.3, 5.1 and 5.2, and Corollaries 4.2 and 6.1;
* Proposition 7.1, Proposition 7.8 and Corollary 7.9.

Corollary 6.5 and Remark 7.7 keep the one-pass (†) marks of the paper results they extend. Lemma H1-loc and Lemma NS (equivalently ν(A″) = 0)
remain open. Novelty: new as far as we can tell.
