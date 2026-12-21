# Paper audit 3 — `paper/leja-complex/` (revision 2, new §8)

Auditor: paper auditor 3 (independent of paper audits 1, 2 and of the second auditor of this round).
Started: 2026-12-20 23:29 PST. File created 2026-12-20 23:37 PST. (All times America/Los_Angeles.)

Audited files (md5 at start):
- `main.tex` 21b8131491cc2c31c848bd32bcf31fcb (860 lines; matches `REVISIONS.md`, Round 2)
- `main.pdf` c0b04691a399a0a8fd28b8a8db6e1c54
- `REVISIONS.md` 407fe5d34fea8f2692c6240e8e8106f4
- revision commit c2585b29 (diff against its parent is the scope of this audit)

Sources consulted: `targets/leja-complex/AUDIT.md` (coordinator's verdict on the separated Key Lemma),
`blind_reconstruction_B.md` (with "Errata after hostile audit C"), `audit_hostile_C.md`, `blind_reconstruction_B2.md`.

Independent code: `paper/leja-complex/code_audit3/` (run with `nice -n 10`, at most 2 cores).

Status: COMPLETE (sections were appended as the audit proceeded; verdict in §8: PASS WITH MINOR REVISIONS).

---

## 1. Scope of the revision (appended 2026-12-20, between 23:44 and 23:50 PST)

A word-level diff of `main.tex` against the parent of c2585b29 shows changes only in: the last two
sentences of the abstract; the paragraph "A missing lemma, and the failure of the Key Lemma in the
plane" and the Organization paragraph of the introduction; the paragraphs after Definition 7.1
(`def:ckl`) and after Proposition 7.2 (`prop:ckl-P`); one sentence of §7.2 (l.554); the new §8
(l.587–745); Problem 10.1 (`prob:ckl`, now restricted to τ-Leja configurations), the paragraph after
it, the localization remark (l.795), Problem 10.4 (`prob:disc`); renumbering (Numerics → §9,
Open problems → §10). The bibliography and all other text are unchanged. Everything below concerns
these changes and their consistency with the unchanged text.

## 2. Section 8, line by line (appended 2026-12-20, between 23:44 and 23:50 PST)

**Opening paragraph (l.588–590).** The attribution sentence "The proofs in this section were generated
using Grok Bot using Grok Build." is the first sentence of §8, verbatim. The summary of the section is
accurate.

**Conventions (l.592–597).** The pairing (8.1) is correct: the numerator of R_n is ∏_{j=0}^{q−1}|X_j−y_j|,
the denominator ∏_{j=0}^{q−1}|y_0−y_{j+1}|, and pairing factor j with factor j+1 is a re-indexing.
τ^{−m(n)} ≥ τ^{−1} ≥ 1 because m(n) ≥ 1, so I_τ ≥ τ^{−1}I_1 ≥ I_1. "Scale pair" is exactly the hypothesis
set of Definition 7.1 (checked against l.486). Canonical pair: Δ* ≤ |y_1−y_0| ≤ D* needs q ≥ 2 (so that
the pair (0,1) is among 0 ≤ i < j ≤ q−1); every scale pair has D ≥ D*, Δ ≤ Δ*; since A ≥ 0, C(D/Δ)^A is
smallest at (D*,Δ*). All correct.

**Definitions and (B1), (B2) (l.598–607).** 2^hθ_k = Σ_{l<h} ε_l 2^{h−1−l} is the integer obtained by
reversing the h lowest digits (the digits l ≥ h contribute 2^{h−1−l} < 1 only for k ≥ 2^h, and for
k < 2^h they vanish), so k ↦ 2^hθ_k is a bijection of {0,…,2^h−1}; hence ω_{2^h}(z) = z^{2^h} − 1. (B2):
k = 2^h + r has the extra digit ε_h = 1, contributing 2^{−h−1}; ζ_h^{2^h} = e^{iπ} = −1. Correct (also
checked exactly, §3).

**Lemma 8.1 and its citation (l.609–622).** The proof is complete: ω_k(z) = ∏_{j<2^h}(z−v_j) ·
∏_{j<r}(z−ζ_h v_j) = (z^{2^h}−1) ζ_h^r ω_r(ζ_h^{−1}z); |z^{2^h}−1| ≤ 2 on D̄; |ζ_h^{−1}z| ≤ 1; at
z = v_k = ζ_h v_r, v_k^{2^h} = −v_r^{2^h} = −1 (v_r^{2^h} = 1 since 2^hθ_r ∈ Z for r < 2^h) and
ω_r(ζ_h^{−1}v_k) = ω_r(v_r). The conclusion "(v_k) is a Leja sequence of T started at 1" follows.
*Citation verified against the arXiv sources* (downloaded to /tmp, not stored): in arXiv:1503.01731v1
(`CandS_proceeding.tex`, equations numbered within sections) the bit-reversal formula
e_k = exp(iπ Σ a_j 2^{−j}) is equation (2.4) (label `SimpleLejaSequence`, preceded by (2.1) `defLejaX`,
(2.2) `defLejaC`, (2.3) the doubling construction); in v2 (`chkifa_new_bounds.tex`, `defLejaX` commented
out) it is (2.3). In both versions §2 contains exactly two theorem-like environments, so the theorem
`TheoImplications` is Theorem 2.2; its second item is "|w_{E_k}(e_k)| = sup_{∂U}|w_{E_k}| = 2^{σ_1(k)}"
for every Leja sequence of U started on ∂U. v1 refers to [CaP1, Ch1, Ch2] for the proofs, v2 says they
"can be easily checked for the simple sequence … and are given in [CaP1, Ch1]". So "Lemma 8.1 is
[Ch15, Theorem 2.2] (see also [CP, Ch13]) for this sequence" is accurate, and the sup over ∂U equals the
max over D̄ by the maximum principle. The bibliography entry [Ch15] has the v2 title. Correct.

**Lemma 8.2 (l.624–635).** Denominator 1 since |v_j| = 1; with a_l = n_l − 1, 0 ≤ a_1 < … < a_m = q−1;
first block j ∈ [0, n_1): factor 1 at j = 0 and ∏_{i<a_1}|v_{a_1}−v_i| = |ω_{a_1}(v_{a_1})| = 2^{σ_1(a_1)}
(also for a_1 = 0); block l: ∏_{a_l≤i<a_{l+1}}|v_{a_{l+1}}−v_i| = |ω_{a_{l+1}}(v_{a_{l+1}})|/|ω_{a_l}(v_{a_{l+1}})|
with denominator ≠ 0 and ≤ 2^{σ_1(a_l)}; telescoping gives R_n ≥ 2^{σ_1(q−1)} with equality at n = (0,q),
where also τ^{−m} = τ^{−1} is smallest. q = 1 (V_1 = (0,1), I_τ = τ^{−1}) is covered. σ_1(2^p−1) = p.
Correct.

**Remark 8.3 (l.637–639).** 0, v_0, v_1, … is a Leja sequence of D̄ started at 0, because
max_{D̄}|zω_k(z)| ≤ 2^{σ_1(k)} = |v_kω_k(v_k)|. For x_0..x_{q−1} = 0, v_0..v_{q−2} and x = v_{q−1},
|L_{0,q}(x)| = ∏_{j≤q−2}|v_{q−1}−v_j|/∏_{j≤q−2}|v_j| = 2^{σ_1(q−1)} = I_1(V_q) (Lemma 8.2), so Lemma 2.2
(`lem:R1`) is an equality there. V_{2^p} satisfies the hypotheses of Theorem 2.4 (`thm:KL`, l.226:
|t_0−t_j| ≤ D for j ≤ q and ≥ Δ for j ≤ q−1) with D = Δ = 1, and I_1 = 2^p is unbounded: this gives the
qualitative content of Proposition 7.8 without (H). Canonical pair of V_{2^p}: the points y_0..y_{q−1} are
0 and the 2^p-th roots of unity except v_{2^p−1}; for p ≥ 3 the minimum distance 2 sin(π2^{−p}) < 1 is
attained by two adjacent roots among v_0..v_{2^p−2} (only one of the 2^p ≥ 8 roots is missing), so
Δ* = 2 sin(π2^{−p}), D* = 1, and D*/Δ* ≍ 2^p. The restriction p ≥ 3 is needed:
for p = 1, 2 the distances to 0 (= 1) are the smallest and Δ* = 1. Correct (checked exactly for p ≤ 3,
numerically for 4 ≤ p ≤ 12, §3).

**Stacking (l.640–645) and Lemma 8.4 (l.647–681).**
- (a): the pairs (y_0, y_i) have distance r_k ≥ r_1 (covered by the first sentence of the proof); pairs in one
  block ≥ r_k d(w) ≥ r_1 d(w); pairs in blocks k < k' ≥ r_{k'} − r_k ≥ (1−b^{−1})r_{k'} ≥ (1−b^{−1})r_1. The
  minimum of r_1, r_1d(w), (1−b^{−1})r_1 is Δ_Y because 1−b^{−1} < 1. The claim covers all 0 ≤ i < j ≤ q.
  Correct.
- Step 1: appending M+1 to a switching sequence for w^{(M−1)} (which ends at M) gives one for w^{(M)};
  only w_M gets a new reference point w_{M+1}; both denominators are 1; hence
  I_1(w^{(M)}) ≤ 2 I_1(w^{(M−1)}) and (8.2). Correct.
- Step 2: the partition {0,…,q−1} = {0,N,…,(L−1)N} ⊔ J_1 ⊔ … ⊔ J_L is correct. ξ_0 ≥ 1 because y_0 = 0 and
  |y_1| = r_1 is the smallest modulus. For j = kN: |X_j − y_j| ≥ |X_j| − r_k ≥ r_{k+1} − r_k, denominator
  r_{k+1}. For j ∈ J_k: ν(j) ≥ j+1 ≥ (k−1)N+2, so ν(j) ∈ B_k (internal, ξ_j = |w_s−w_t|) or ν(j) > kN
  (external, k ≤ L−1, ξ_j ≥ (br_k − r_k)/r_k = b−1). Correct.
- Step 3, Case 1 (no switching point in B_k): then k ≤ L−1 (B_L contains q), all N−1 indices of J_k are
  external, and I_1(w) ≤ 2^{N−1} by (8.2) with M = 0. Correct.
- Step 3, Case 2: for t ≤ M_k, j = (k−1)N+t < ν_h ≤ kN, so ν(j) ≤ ν_h is in B_k (internal); for t > M_k no
  switching point of B_k exceeds j (external). n' = (0, ν'_1, …, ν'_h) is strictly increasing with
  ν'_1 ≥ 1 and last entry M_k + 1 = length of w^{(M_k)}, so it is a switching sequence; the internal factor
  of j equals the numerator factor of t in R_{n'}(w^{(M_k)}), whose t = 0 factor and denominator are 1. Then
  ∏_{J_k}ξ_j ≥ I_1(w^{(M_k)})(b−1)^{N−1−M_k} ≥ I_1(w)((b−1)/2)^{N−1−M_k} ≥ I_1(w) for b ≥ 3; M_k = 0 is handled.
  Correct.
- Step 4: product over the partition. Correct.
I also verified the per-switching-sequence statements of Steps 2–3 (each block product ≥ I_1(w), each
ξ_{kN} ≥ 1−b^{−1}, ξ_0 ≥ 1) exactly by exhaustive enumeration on random rational configurations (§3).

**Remark 8.5 (l.683–689).** "b ≥ 3 is used only in Step 3": correct ((b−1)/2 ≥ 1 and (b−1)^{N−1} ≥ 2^{N−1};
part (a) and Steps 1, 2, 4 use only b > 1). The b = 6/5 example is checked independently in §3.

**Corollary 8.6 (l.691–703).** N = 2^p, w = V_{2^p}, d(w) = 2 sin(π2^{−p}) ≥ 4·2^{−p} (sin x ≥ 2x/π on
[0, π/2], p ≥ 1); min{d(w), 2/3} ≥ 2^{−p}; Lemma 8.4(a) gives Δ_Y ≥ 3^{1−L}2^{−p} for all pairs including
y_q; (1, Δ) is a scale pair. Upper bound with n = (0, N, …, LN): ξ_0 = 1; for j ∈ J_k, ν(j) = kN and
ξ_j = |r_kw_N − r_kw_t|/r_k; the block product is |ω_{N−1}(v_{N−1})| = 2^{σ_1(2^p−1)} = 2^p; ξ_{kN} = 2/3.
Canonical pair for L ≥ 2: distances to y_0 are r_k (minimum r_1 on B_1); same-block distances
≥ r_1d(w) with equality in B_1; cross-block distances ≥ r_{k+1} − r_k = 2r_k ≥ 2r_1; all minimizing pairs
have indices ≤ N ≤ q−1 (L ≥ 2 is needed here). Correct; checked exactly for p ≤ 3 and in ball arithmetic
beyond (§3).

**Theorem 8.7 (l.706–716).** For L > A the quotient is (2/3)^{L−1}C^{−1}3^{−A(L−1)}2^{p(L−A)} → ∞. Affine
invariance: I_τ(αy+β) = I_τ(y) for α ≠ 0 (homogeneous of degree 0), and scale pairs scale by |α|; the
copies z_0 + sY lie in the closed disc of radius s about z_0. Correct. The paragraph after it
(l.718): the configurations are separated among all of y_0,…,y_q (Lemma 8.4(a)); failure for the canonical
pair follows from the conventions; Proposition 7.3 gives q ≤ 9(D/Δ)², so a bound C(qD/Δ)^A would give
9^AC(D/Δ)^{3A}, also refuted. Correct. **The last sentence of l.718 (golden-ratio blocks under (H)) is
stated without proof; see required change R5.**

**Theorem 8.8 (l.720–730).** log I_1 = p² log 2 − (p−1) log(3/2) ≥ ½p² log 2 because
½p² log 2 − p log(3/2) + log(3/2) has discriminant log(3/2)(log(3/2) − 2 log 2) < 0;
0 < log(D/Δ) = p log 2 + (p−1) log 3 < p log 6; hence c(log(D/Δ))² < ½ p² log 2 with
c = log 2/(2(log 6)²). D*/Δ* ≤ D/Δ (canonical pair) and D*/Δ* ≥ 1, and t ↦ exp(c(log t)²) is increasing
on [1, ∞). Correct. The line after it: log q = p log 2 + log p ≤ 2p (since log p ≤ p(2 − log 2)), so
(log q)² ≤ 4p² and exp((log 2/8)(log q)²) ≤ 2^{p²/2} ≤ I_1(Y_p). Correct.

**Remark 8.9(1) (l.734–739).** The argument is correct for K = D̄: at the index k+1 of the τ-Leja condition,
|x_{k+1}−x_k|·|P(x_{k+1})| = r_1|P(x_{k+1})| ≥ τ max_{D̄}|zP(z)| = τ max_T|P| ≥ τ|P(x_{k+1})| > 0
(also for k = 0, P ≡ 1), so r_1 ≥ τ; "q ≥ 2" is what guarantees that y_1 = x_{k+1} is a node. It uses
max_{D̄}|zP| = max_T|P| and |x_{k+1}| ≤ 1, i.e. the maximum principle *for the set D̄*. The same proof
works for any K with T ⊂ K ⊂ D̄, and for similar copies z_0 + sY ⊂ D̄ (with x_k = z_0 one gets
s r_1|P(x_{k+1})| ≥ τ max_{D̄}|(z−z_0)P(z)| ≥ τ(1−|z_0|)|P(x_{k+1})| and s ≤ 1−|z_0|, so again r_1 ≥ τ).
For a general regular compact K it says nothing. **The body of the remark is correctly
restricted to "a τ-Leja sequence of D̄", but its heading, the abstract, the introduction and the paragraph
after Problem 10.1 state the conclusion without this restriction, and the sentence "It does not bear on a
Key Lemma restricted to the configurations … generated by τ-Leja sequences" asserts more than is known,
because Problem 10.1 quantifies over all regular compact K; see required changes R1–R4.**
(2) and (3) are correct: Leja sequences (τ = 1) of D̄ have x_k ∈ T for k ≥ 1 and Λ_n is a maximum over T;
CKL_sep holds on T with exponent 2κ (Prop. 7.4(ii)); on E_L the proof of Theorem 8.7 forces A ≥ L
(L = 1 included: V_{2^p} with scale pair (1, 2^{−p})); the construction uses the centre and L → ∞ circles.

**Citations of external facts in §8.** Only [Ch15, Theorem 2.2] (verified above). No other external input.

## 3. Independent computations (appended 2026-12-20 23:56 PST)

Code: `code_audit3/` (`run_all.sh`; single-threaded, `nice -n 10`, about 1.5 min in total). Written from
the definitions in §2.2 of the paper, without reusing `code/` or the sources' code. I_τ is computed by
the dynamic programme F(0) = 1, F(s) = min_{s'<s} F(s')τ^{−2}∏_{s'≤j<s}|y_s−y_j|², I_τ² = F(q)/∏|y_0−y_i|²,
cross-checked against brute force over all 2^{q−1} switching sequences. Exact arithmetic is used on
squared distances: Fractions for Gaussian-rational points, an exact ordered field Q(√2) for the
8-th roots of unity; ball arithmetic (python-flint `arb`, 256 bits, with a rigorous enclosure of the
minimum) where exact arithmetic is not available. All results: **PASS**.

| claim | check | result |
|---|---|---|
| Remark 8.5 (b = 6/5, L = 3, w as stated) | exact, all 2^8 switching sequences (and DP, brute force) | I_1(Y)²/((1−b^{−1})^{4}I_1(w)^6) = **286049569/1008189504** ≈ 0.2837 exactly as stated; unique minimizer n = (0,1,4,7,8,9); I_1(w)² = 31752/78125; hypotheses of Lemma 8.4 hold (|w_t| = 1, distinct) |
| (B1), (B2), v_{2^h+r}^{2^h} = −1 | exact (Fractions), h ≤ 12 | PASS |
| Lemma 8.1 | exact in Q(√2) for k < 8; 50 digits at v_k for k ≤ 1024; max over 2^15 points of T and 2·10^4 random points of D for k ≤ 2048 | PASS (no excess over 2^{σ_1(k)}) |
| Lemma 8.2 | exact for q ≤ 8 and τ ∈ {1, 3/5, 1/3}; 40 digits for q ≤ 400, τ ∈ {1, 0.6, 0.3}; double precision q ≤ 2048 | PASS |
| Remark 8.3 | \|L_{0,q}(v_{q−1})\| = 2^{σ_1(q−1)} for q < 300; canonical pair of V_{2^p}: exact p ≤ 3 (Δ*² = 1, 1, 2−√2), numerical p ≤ 12 | PASS (p ≥ 3 restriction is needed and correct) |
| Corollary 8.6 value I_1(Y) = (2/3)^{L−1}2^{pL} | exact in Q(√2) for p ≤ 3, L ≤ 6 (q ≤ 48); certified by ball arithmetic for p = 4 (L ≤ 5), 5 (L ≤ 4), 6 (L ≤ 3), 7, 8 (L ≤ 2), enclosure radius < 2·10^{−73}; independent 40-digit code for p = 4, 6, 7 | PASS |
| Corollary 8.6 separation and canonical pair | exact for p ≤ 3, L ≤ 6 (all pairs 0 ≤ i < j ≤ q); 40 digits for p = 4, 6, 7 | PASS |
| I_τ ≥ I_1 for stacks | exact, τ = 3/5 | PASS (in fact I_{3/5}(Y) = (5/3)^L I_1(Y) in all cases computed; not claimed in the paper) |
| Lemma 8.4(a), (b) for b ∈ {3, 7/2, 4, 10}, (8.2) | 4448 exact stacks of random Pythagorean configurations (N ≤ 6, L ≤ 3, q ≤ 15); 1610 truncation cases | PASS |
| Lemma 8.4, Steps 2–3 per switching sequence | exact, all 118440 switching sequences of the stacks with q ≤ 12 checked: ξ_0 ≥ 1, ξ_{kN} ≥ 1−b^{−1}, ∏_{J_k}ξ_j ≥ I_1(w), internal ⇔ t ≤ M_k, Case 1 ⇒ k ≤ L−1, external ξ_j ≥ b−1 | PASS |
| Theorem 8.7 | algebra of the quotient; threshold p for C = 1 and (A, L) = (0.5, 1), (1, 2), (2.5, 3), (5, 6), (7.9, 8) | PASS |
| Theorem 8.8 and the log q line | discriminant = −0.3977 < 0; for 1 ≤ p ≤ 2000 every inequality of the proof, the D*/Δ* version (using Cor. 8.6) and log q ≤ 2p | PASS |
| Ingredients of the sketch in R5 below | ‖dα‖(√5d + ½) ≥ 1 for d ≤ 2·10^5 (minimum 1.0000011); d(w) ≥ 1/F_m for m ≤ 30; F_m ≤ φ^m for m ≤ 91; Lemma 8.4(b) for golden blocks N ≤ 21, L ≤ 4 | PASS |

Conclusion on Remark 8.5: the example is **verified independently**; it does not need to be dropped.
(It comes only from blind reconstruction B2; the numbers in the paper agree with my exact
computation digit for digit.)

## 4. Claims, scope and consistency outside §8 (appended 2026-12-21 00:00 PST)

**What is proved.** CKL_sep(τ;A,C) fails on D̄ (hence on every set containing a closed disc) for all τ, A, C;
I_1 ≥ exp(c(log(D/Δ))²) for the canonical pair; separation from y_0 alone allows no bound (Remark 8.3).
The paper proves that the stacks with 3^{1−L} < τ are not of the form (x_k,…,x_{n−1},x) for a τ-Leja
sequence **of D̄** (Remark 8.9(1)); nothing is proved for other K. This matches the sources: blind
reconstruction B §5.4(1) states it only for "a τ-Leja sequence of D̄"; hostile audit C and the
coordinator's AUDIT.md use the unqualified phrase "not τ-Leja tails", which is not what was proved.

**Abstract (l.44).** Everything up to "…ratio of their diameter to their separation." is correct (the
diameter is 2D, so "faster than any power" is unaffected). The last sentence says the configurations
"are not tails of τ-Leja sequences" without the restriction to the disc, and its "so" is a non
sequitur: polynomial growth remains open because Theorem 8.7 refutes a sufficient condition, not because
of the tail property (Lemma 2.2 is only an upper bound; even tails would not refute polynomial growth).
Its last clause "a proof must use more of the τ-Leja property than separation" is true but only
meaningful for proofs through I_τ. → **R1.**

**Introduction (l.152).** The description of §8 (configuration, I_1 = (2/3)^{L−1}2^{pL},
D/Δ = 2^p3^{L−1} for the scale pair (1, 3^{1−L}2^{−p}), Theorems 8.7, 8.8) is correct, and "hence neither
does separation from y_0" is correct. The final sentence has the same two defects as the abstract. → **R2.**

**§7.1 (l.490, l.504).** Correct: Theorem 8.7 is cited for D̄ and for sets containing a closed disc; "Its proof
uses the inequality of Definition 7.1 only for the configurations (x_k,…,x_{n−1},x) of Lemma 2.2, so a bound
for these configurations would suffice (Problem 10.1)" is accurate.

**§7.2 (l.554).** Correct (Remark 8.3 gives unboundedness without (H)).

**Remark 7.10 (l.583–585, unchanged text).** Its last sentence says the computed growth "is therefore
compatible with CKL_sep(1;1,C) for a suitable C". After Theorem 8.7 this reads as evidence for a statement the
paper now refutes; only "this configuration does not contradict the inequality" is meant. → **R6**
(consistency; the revision already updated l.554 for the same reason).

**Paragraph after Theorem 8.7 (l.718).** All sentences are proved except the last ("Under (H), a second
construction, with blocks of golden-ratio rotations … also shows that CKL_sep(τ;A,C) fails for all τ, A and
C"), which is stated without proof or reference in the paper (it is Theorem 4.3 of blind reconstruction B,
whose proof uses a Diophantine lower bound for ‖dα‖ that does not appear in the paper). The claim is true:
the four-line argument in R5 uses only Lemma 8.4, Proposition 7.8 and an elementary bound, and its
ingredients are checked in `check_golden.py`. → **R5** (add the argument, or delete the sentence).

**Problem 10.1 (l.781–783).** Correctly stated; it is exactly the inequality of Definition 7.1 for the
configurations to which Lemma 2.2 is applied (k ≤ n−2; k = n−1 is the trivial term τ^{−1} in the proof of
Proposition 7.2). It asks for all scale pairs, equivalently for the canonical pair; the proof of
Proposition 7.2 uses it only with D = diam K and Δ = τδe^{−nG(δ)}, so it is a sufficient condition for
Question 1.1, slightly stronger than strictly necessary, which is what the text claims ("a positive answer
would answer Question 1.1 affirmatively"). It is not refuted by §8: for K = D̄ the stacks with
3^{1−L} < τ are excluded by Remark 8.9(1), and the stacks with 3^{1−L} ≥ τ have L ≤ 1 + log_3(1/τ), so even if
they were τ-Leja tails they would only force A_τ ≥ L (as in Remark 8.9(3)), which is no contradiction. For other K it is open whether stacks (or similar
copies) can be τ-Leja tails; the paper must not say otherwise. → **R4** (paragraph after it), **R3**
(Remark 8.9(1)). The other statements of that paragraph are correct: Proposition 7.3 gives q ≤ 9(D/Δ)², hence
the equivalence with C(qD/Δ)^A up to (A,C) ↦ (3A, 9^AC); Proposition 7.4 covers lines and circles; Corollary 7.6
and Remark 8.3 show that separation from y_0 alone does not suffice.

**Problems 10.2 and 10.3.** Still sensible after Theorem 8.7. The stacks need whole blocks of points on
circles about y_0 at an unbounded number of scales. Two disjoint circles contain at most one circle about a
point y_0 of their union, and an analytic Jordan curve or arc contains no circle about one of its points, so
the construction does not transfer, as the paragraph before Problem 10.2 and Remark 8.9(3) say. The wording
"Prove CKL_sep …" presupposes a positive answer; since the analogous planar statement is now false, a
question form would be more cautious (optional O3).

**Problem 10.4 (l.797–799).** Correctly qualified ("not tails of τ-Leja sequences of D̄"); "a proof must use the
τ-Leja property beyond the separation of Lemma 2.3" is true. No change needed.

**Localization remark (l.795).** Logically correct: a principle with bounded cost per dyadic scale would give
C(D/Δ)^A for mutually separated configurations, which Theorem 8.7 refutes; for the stacks the cost per scale
is in fact unbounded (each block contributes 2^p).

## 5. Presentation and build (appended 2026-12-21 00:00 PST)

- Attribution: "The proofs in this section were generated using Grok Bot using Grok Build." is the first
  sentence of §8 (l.588), verbatim also in the PDF text.
- Author line: "Curated by Paata Ivanisvili" (pdftotext of page 1, and PDF metadata Author).
- Names of companies or products: only l.588 (required sentence) and the acknowledgment l.806 "This work was
  done with Grok Bot and Cursor agents.", which is the disclosure line explicitly permitted by `BRIEF.md` l.26
  and was already present in the audited version. Nothing else (grep for the usual company, lab and product
  names returns only these two lines).
- Build in /tmp with `TZ=America/Los_Angeles`, three pdflatex passes: exit 0, **0 warnings**, no overfull or
  underfull boxes, no undefined or multiply defined labels, **20 pages**; PDF metadata Title "Polynomial
  Lebesgue constants for Leja points on circles and discs via a Moebius transfer", Author "Curated by Paata
  Ivanisvili", Creator and Producer empty. The text of my build is
  identical (pdftotext) to the committed `main.pdf`.
- Numbering after the renumbering (from `main.aux`): §8 = `sec:fail`, (8.1) = `eq:xi`, Lemma 8.1 `lem:binary`,
  Lemma 8.2 `lem:block`, Remark 8.3 `rem:block`, Lemma 8.4 `lem:stack`, (8.2) `eq:trunc`, Remark 8.5 `rem:b3`,
  Corollary 8.6 `cor:binstack`, Theorem 8.7 `thm:fail`, Theorem 8.8 `thm:quant`, Remark 8.9 `rem:fail-scope`,
  §9 `sec:numerics`, §10 `sec:open`, Problems 10.1–10.5. All references are `\ref`s; the only hard-coded
  numbers are citations of external works ("[AN, Lemma 2]", "formula (2.4) in arXiv:1503.01731v1 and (2.3) in
  arXiv:1503.01731v2", "[Ch15, Theorem 2.2]"), all verified.
- Bibliography: unchanged by the revision; 16 entries, all cited, none undefined; [Ch15] title agrees with
  arXiv:1503.01731v2.
- The required changes R1–R6 below were applied to a copy in /tmp (`code_audit3/required_changes.py`):
  each old text occurs exactly once in `main.tex`, and the patched copy builds with 0 warnings, no bad boxes,
  20 pages.
- Minor (no change required): in (B1) the formula 2^hθ_k = Σ_{l<h}ε_l2^{h−1−l} holds for 0 ≤ k < 2^h, which is
  the range meant ("a bijection of {0,…,2^h−1}").

## 6. Required changes (exact old and new text) (appended 2026-12-21 00:00 PST)

All texts are verbatim LaTeX from `main.tex` (md5 21b8131491cc2c31c848bd32bcf31fcb); each old text occurs
exactly once.

**R1 (abstract, l.44)** — unqualified tail claim and non sequitur.
Old:
```latex
With many circles, these configurations are not tails of $\tau$-Leja sequences, so polynomial growth on uniformly perfect subsets of the plane remains open; a proof must use more of the $\tau$-Leja property than separation.
```
New:
```latex
With many circles, these configurations are not tails of $\tau$-Leja sequences of the closed disc, and polynomial growth on uniformly perfect subsets of the plane remains open; a proof along the lines of Andrievskii and Nazarov must use more of the $\tau$-Leja property than separation.
```

**R2 (introduction, l.152, last sentence of the paragraph "A missing lemma…")** — same two defects.
Old:
```latex
For $3^{1-L}<\tau$ these configurations are not tails of $\tau$-Leja sequences (Remark~\ref{rem:fail-scope}), so Question~\ref{q:main} remains open for general regular compact sets, and a proof through Lemma~\ref{lem:R1} must use the $\tau$-Leja property beyond the separation of Lemma~\ref{lem:R2} (Problem~\ref{prob:ckl}).
```
New:
```latex
Theorem~\ref{thm:fail} refutes only a sufficient condition: Lemma~\ref{lem:R1} is only an upper bound for $|L_{k,n}(x)|$, and for $3^{1-L}<\tau$ these configurations are not tails of $\tau$-Leja sequences of $\Dbar$ (Remark~\ref{rem:fail-scope}(1)). So Question~\ref{q:main} remains open for general regular compact sets, and a proof through Lemma~\ref{lem:R1} must use the $\tau$-Leja property beyond the separation of Lemma~\ref{lem:R2} (Problem~\ref{prob:ckl}).
```

**R3 (Remark 8.9(1), l.735 and l.739)** — the heading is unqualified, and "does not bear on" Problem 10.1 is
more than is known, since Problem 10.1 quantifies over all regular compact K.
(a) Old:
```latex
(1) \emph{The configurations are not $\tau$-Leja configurations.}
```
New:
```latex
(1) \emph{The configurations are not $\tau$-Leja configurations of $\Dbar$.}
```
(b) Old:
```latex
It does not bear on a Key Lemma restricted to the configurations $(x_k,\dots,x_{n-1},x)$ generated by $\tau$-Leja sequences, which is all that Lemma~\ref{lem:R1} needs (Problem~\ref{prob:ckl}), nor on a Key Lemma that uses more of the $\tau$-Leja property than the separation of Lemma~\ref{lem:R2}.
```
New:
```latex
It does not settle a Key Lemma restricted to the configurations $(x_k,\dots,x_{n-1},x)$ generated by $\tau$-Leja sequences, which is all that Lemma~\ref{lem:R1} needs (Problem~\ref{prob:ckl}): for $K=\Dbar$ the stacks with $3^{1-L}<\tau$ are not such configurations, and for other $K$ we do not know whether they, or similar copies of them, are. Nor does it settle a Key Lemma that uses more of the $\tau$-Leja property than the separation of Lemma~\ref{lem:R2}.
```

**R4 (paragraph after Problem 10.1, l.785)** — unqualified tail claim.
Old:
```latex
and the configurations used there are not of the above form once $3^{1-L}<\tau$ (Remark~\ref{rem:fail-scope}(1)).
```
New:
```latex
and for $K=\Dbar$ the configurations used there are not of the above form once $3^{1-L}<\tau$ (Remark~\ref{rem:fail-scope}(1)).
```

**R5 (paragraph after Theorem 8.7, l.718, last sentence)** — claim stated without proof. Replace by the
following argument (or delete the sentence; either is acceptable).
Old:
```latex
Under (H), a second construction, with blocks of golden-ratio rotations as in Proposition~\ref{prop:sudler} placed on concentric circles, also shows that $\mathrm{CKL}_{\rm sep}(\tau;A,C)$ fails for all $\tau$, $A$ and $C$.
```
New:
```latex
Under (H), blocks of golden-ratio rotations give a second example. Let $m\ge2$ and let $w$ be the configuration of Proposition~\ref{prop:unbounded} with $q=N=F_m$, so that $I_1(w)\ge\rho^{\lfloor m/2\rfloor}$. If $1\le d<N$ and $n$ is the integer nearest to $d\alpha$, then $n^2+nd-d^2=(n-d\alpha)(n+d\phi)$ is a non-zero integer and $|n+d\phi|\le\sqrt5\,d+\frac12$; hence $|w_s-w_t|=2|\sin(\pi d\alpha)|\ge4|n-d\alpha|\ge4/(\sqrt5\,d+\frac12)\ge1/N$ whenever $|s-t|=d$. By Lemma~\ref{lem:stack}, $(1,3^{1-L}/F_m)$ is a scale pair for $Y=Y_{L,3}(w)$ and $I_1(Y)\ge(2/3)^{L-1}\rho^{L\lfloor m/2\rfloor}$, while $F_m\le\phi^m$. So for $L>2A\log\phi/\log\rho$ the quotient $I_\tau(Y)/(C(D/\Delta)^A)$ tends to infinity as $m\to\infty$.
```
(Check of the new text: n + dφ = (n − dα) + √5 d since α + φ = √5; the product is a non-zero integer because
α, φ are irrational and αφ = 1, φ − α = 1; |sin πx| ≥ 2‖x‖; 4N ≥ √5(N−1) + ½; Lemma 8.4(a) gives
Δ_Y ≥ 3^{1−L}min{1/N, 2/3} = 3^{1−L}/N; Lemma 8.4(b) with b = 3; F_m ≤ φ^m is in the proof of Proposition 7.8;
the quotient is at least c_L ρ^{L(m−1)/2}φ^{−Am}.)

**R6 (Remark 7.10, l.585, last sentence)** — consistency with Theorem 8.7.
Old:
```latex
the computed growth is therefore compatible with $\mathrm{CKL}_{\rm sep}(1;1,C)$ for a suitable $C$.
```
New:
```latex
the computed growth is therefore compatible with the inequality of $\mathrm{CKL}_{\rm sep}(1;1,C)$ for this configuration and a suitable $C$, although $\mathrm{CKL}_{\rm sep}(1;A,C)$ fails for all $A$ and $C$ (Theorem~\ref{thm:fail}).
```

## 7. Optional suggestions (appended 2026-12-21 00:00 PST)

- O1. Remark 8.9(1): the same proof shows that no similar copy z_0 + sY ⊂ D̄ of a stack with 3^{1−L} < τ is a
  τ-Leja tail of D̄ (with x_k = z_0: s r_1|P(x_{k+1})| ≥ τ max_{D̄}|(z−z_0)P(z)| ≥ τ(1−|z_0|)|P(x_{k+1})| and
  s ≤ 1−|z_0|), and that the conclusion holds for every K with T ⊂ K ⊂ D̄. One sentence would record this.
- O2. After Theorem 8.7: the stacks lie in E_∞ = {0} ∪ ⋃_{k≥0} 3^{−k}T, so CKL_sep also fails on this compact set
  with empty interior (uniformly perfect according to blind reconstruction B §5.2(ii); I did not re-check this).
  This would show that "contains a closed disc" is not the right dividing line.
- O3. Problems 10.2 and 10.3: "Does CKL_sep hold on …?" instead of "Prove CKL_sep on …".
- O4. Corollary 8.6 / Theorem 8.7: the exact computations give I_τ(Y) = τ^{−L}I_1(Y) for τ = 3/5 in all cases
  computed (p ≤ 3, L ≤ 6); the paper only needs I_τ ≥ I_1, so this is information only.

## 8. Verdict (appended 2026-12-21 00:00 PST)

All mathematical statements of §8 are correct and completely proved in the paper, with one exception: the
sentence about golden-ratio blocks after Theorem 8.7, which is true but unproved (R5). The citation of
Chkifa (Theorem 2.2; formula (2.4) in v1, (2.3) in v2) was checked against both arXiv sources. Remark 8.5's
b = 6/5 example was confirmed by an independent exact computation and should stay. Lemmas 8.1, 8.2, 8.4,
Corollary 8.6 and Theorems 8.7, 8.8 were re-derived line by line and checked exactly (p ≤ 3), in certified
ball arithmetic (p ≤ 8) and on random exact configurations. The build is clean. The remaining defects are
scope statements that say "not tails of τ-Leja sequences" without the restriction to the disc that the proof
needs, two "so" clauses that do not follow, and one sentence of §7 that is now inconsistent with §8.

**Verdict: PASS WITH MINOR REVISIONS** — required changes R1, R2, R3 (a, b), R4, R5, R6 as in §6.

All scripts in `code_audit3/` were rerun from a clean state at 2026-12-21 00:00–00:02 PST (`run_all.sh`):
every one ends with `RESULT …: PASS`. `main.tex` was not modified (md5 still 21b8131491cc2c31c848bd32bcf31fcb).

Final status: COMPLETE. Finished 2026-12-21 00:02 PST. (The md5 of this file is reported to the
coordinator separately, since it cannot be stated inside the file.)

## Round-3 confirmation (2026-12-21 00:35 PST)

Scope. Revision 3: `main.tex` md5 ed96ee32826670df42bff9e107350062 (860 lines), `main.pdf` md5
9cc7b1ecb00855822dc58c752284d214 (20 pp.), `REVISIONS.md` "Round 3". Line numbers below refer to revision 3.
No git was used: I compared my saved copy of revision 2 (md5 21b8131491cc2c31c848bd32bcf31fcb) with revision 3
by Python `difflib`, line by line and word by word. Exactly lines 44, 152, 584, 718, 735, 739, 782, 785, 788,
790 and 793 changed, as `REVISIONS.md` says; nothing else changed. I did not read `AUDIT_paper_4.md`. This
section is the only change I made in this round; `code_audit3/` is unchanged, and all scratch work was in /tmp.

### A. My required items

- **R1 (abstract, l.44): applied, merged with audit 4 R1.1; correct.** All three points are there: "of the
  closed disc"; a "so" that now follows from a valid reason (the quantity only bounds the Lagrange polynomials
  from above, and the configurations are not τ-Leja tails of the disc, so their failure says nothing about
  Λ_n); and the clause on proofs along the lines of Andrievskii and Nazarov.
- **R2 (§1.4, l.152): applied verbatim** (exact string match with my text).
- **R3(a) (Remark 8.9(1), heading, l.735): applied verbatim.**
- **R3(b) (Remark 8.9(1), body, l.739): superseded by audit 4 R1.3; my objection is resolved.** I objected that
  "does not bear on a Key Lemma restricted to τ-Leja configurations" was asserted for every K, while the
  non-tail property was proved only for D̄. The claim is now made only for a fixed compact K ⊃ T, and the new
  sentence extending the non-tail property to such K is correct: τ-Leja at the index k+1 gives
  r_1|P(x_{k+1})| ≥ τ max_K|zP(z)| ≥ τ max_T|zP(z)| = τ max_T|P| ≥ τ|P(x_{k+1})|, the last step by the maximum
  principle because |x_{k+1}| = r_1 < 1, and no other step depends on K. Nothing is claimed for K ⊉ T.
  "Does not bear on" is accurate in the sense of "does not refute": a stack with 3^{1−L} ≥ τ has
  L ≤ 1 + log_3(1/τ) circles, and the switching sequence (0, N, …, LN) of the proof of Corollary 8.6 (m = L)
  gives I_τ(Y) ≤ τ^{−L}(2/3)^{L−1}2^{pL}, so even if such stacks were τ-Leja tails they would only force A ≥ L.
  No change needed.
- **R4 (paragraph after Problem 10.1, l.785): subsumed by audit 4 R1.5; both of my points are met.** The
  non-tail claim is qualified ("for K = D̄, or any compact K ⊃ T", correct by l.739), and "would answer
  Question 1.1 affirmatively for every regular compact K" became "a positive answer for K would give the bound
  of Question 1.1 for K, with constants depending on τ and K, and in particular polynomial growth of Λ_n if K
  is uniformly perfect". That is exactly what the proof of Proposition 7.2 gives (it uses only the
  configurations of Lemma 2.2, with D = diam K and Δ = τδe^{−nG(δ)}). Question 1.1 asks for constants that
  depend only on τ, so the old overclaim is gone. The sentence before it has a new problem (N1 below).
- **R5 (paragraph after Theorem 8.7, l.718): applied as audit 4's proof with my Diophantine argument; correct
  and now complete.** Re-derived: (n − jα)(n + jφ) = n² + nj − j² because φ − α = 1 and αφ = 1; it is a
  non-zero integer because α is irrational; |n + jφ| = |(n − jα) + √5 j| ≤ √5 j + ½ < 3j for j ≥ 1, since
  (3 − √5)j > ½. Hence ‖jα‖ > 1/(3j), and with 2|sin πx| ≥ 4‖x‖, d(w) > 4/(3(N−1)) > 4/(3N); d(w) is the
  quantity of Lemma 8.4. Since 4/(3N) ≤ 2/3 for N ≥ 2, Lemma 8.4(a) gives the scale pair (1, 3^{−L}·4/N), with
  D/Δ = 3^L N/4. Lemma 8.4(b) (b = 3) and Proposition 7.8 give
  I_τ(Y) ≥ I_1(Y) ≥ (2/3)^{L−1}ρ^{−L/2}N^{L log ρ/(2 log φ)}. So the quotient I_τ(Y)/(C(D/Δ)^A) is at least
  c(L,A,C)·N^{L log ρ/(2 log φ) − A}, which tends to infinity as m → ∞ exactly when L > 2A log φ/log ρ, the
  threshold stated. Numerical check (60 digits, in memory): for 1 ≤ j ≤ 2·10^5 the identity holds with a
  non-zero integer, min 3j‖jα‖ = 1.1459 and min (√5 j + ½)‖jα‖ = 1.0000011; d(w)·3N/4 lies between 2.79 and
  3.41 for N = F_m, 2 ≤ m ≤ 21. The step 2|sin πx| ≥ 4‖x‖ is left implicit, as in the proof of Corollary 8.6
  (l.696); acceptable.
- **R6 (Remark 7.10, l.584): applied verbatim.**
- **O3 (Problems 10.2 and 10.3, l.788, 790, 793): applied.** Both are now questions, and "this would give"
  became "a positive answer would give".

### B. Other changed text

- **Problem 10.1 (l.782, audit 4 R1.4).** Well formed; A and C depend on τ and K. Every reference stays
  consistent: l.152 ("a proof through Lemma 2.2 must use … (Problem 10.1)"), l.504 ("a bound for these
  configurations would suffice"), l.739, and l.798 ("a positive answer to Problem 10.1 for K = D̄", which fits
  the per-K form better than in revision 2). No sentence still says that a positive answer to Problem 10.1
  answers Question 1.1, whose constants depend only on τ.
- **Audit 4 R1.6 (not applied).** I did not check this claim. Revision 3 is neutral on it: non-tail claims are
  made only for K ⊃ T, Problem 10.1 is posed for each K, and no sentence says that the variant with
  K-independent constants is open or true. Adding or omitting R1.6 later creates no conflict with the text
  checked here.
- **Remark 8.9(1).** The heading ("of D̄") is narrower than the body (every compact K ⊃ T); both are correct.
  No change needed.

### C. New problem (required)

**N1 (paragraph after Problem 10.1, l.785, second sentence).** Problem 10.1 now fixes K (audit 4 R1.4). So
"Without this restriction the answer is negative" now says that, for the given K, CKL_sep(τ;A,C) fails on K for
all A and C. That is false for K in a line or a circle (Proposition 7.4, cited later in the same paragraph),
and it contradicts Problems 10.2 and 10.3, which ask exactly this unrestricted question for two circles and for
analytic curves and leave it open. Theorem 8.7 gives a negative answer only for sets that contain a closed
disc. In revision 2 the sentence was correct, because the problem then asked for constants uniform over all K.
The justification after the colon already concerns D̄ only, so one phrase fixes it.

Old:
```latex
Without this restriction the answer is negative: $\mathrm{CKL}_{\rm sep}(\tau;A,C)$ fails on $\Dbar$
```
New:
```latex
Without this restriction the answer is negative for $K=\Dbar$: $\mathrm{CKL}_{\rm sep}(\tau;A,C)$ fails on $\Dbar$
```
The old string occurs exactly once. A copy of revision 3 with this change, built in /tmp
(TZ=America/Los_Angeles, three passes), has 0 warnings, no over/underfull boxes and 20 pp. (patched `main.tex`
md5 1eb6ff5db209c5413870086093c651c1). "for every $K$ that contains a closed disc" would also be correct
(Theorem 8.7), but then the clause after the colon would have to say so too.

### D. Build

Revision 3 built in /tmp (TZ=America/Los_Angeles, `nice -n 10`, three pdflatex passes): 0 warnings, no
undefined references, no over/underfull boxes, 20 pp.; metadata Author "Curated by Paata Ivanisvili",
Creator and Producer empty; `pdftotext` output identical to that of the committed `main.pdf`; the attribution
sentence of §8 appears once; author line unchanged; Theorem 8.7, Remark 8.9 and Problems 10.1–10.5 are
numbered as cited.

### E. Verdict

**Verdict: NOT CONFIRMED**, for N1 only. All my required items (R1, R2, R3(a), R3(b), R4, R5, R6) and O3 are
correctly applied. The merged texts at l.44, 152, 584, 718, 735 and 739 and the new Problem 10.1 (l.782)
introduce no error, overclaim or inconsistency. The one new inconsistency is the second sentence of l.785
(N1), with the one-phrase fix in §C. If N1 is applied verbatim and nothing else changes, I confirm revision 3
without a further round.

Round-3 status: COMPLETE. Finished 2026-12-21 00:36 PST. (The md5 of this file is reported to the coordinator
separately.)

## Round 3.2 confirmation (2026-12-21 01:33 PST)

Scope. Revision 3.2 as committed (commit 9a047993): `main.tex` md5 3f8c97797d026e515de1e3a17fba6508 (862 lines),
`main.pdf` md5 fb6edbec0ca595bb02ff20ea5f6fd877 (20 pp.). Revision 3.1 is commit d3516d14; its `main.tex` (md5
1eb6ff5db209c5413870086093c651c1) is byte-identical to the copy with my N1 fix that I built in round 3. I used read-only
git only. I read `REVISIONS.md` (Round 3.1, Round 3.2 and its amendments) and, after my own check, §4 and the verdicts
of `blind_T1.md`; I did not read `AUDIT_paper_4.md`. Written in this round: this section,
`code_audit3/check_remark89_4.py` (md5 786d06ba4909787c48af116bbf6a1ce2), its output `check_remark89_4.out` (md5
53004ddeb2766da06b88ca5a55b802e7), and a note in `code_audit3/README.md`.

### A. Nothing else changed

Revision 3.2 was committed as a81a9fe1 and amended in 9a047993. `git diff -U0 d3516d14 9a047993 -- main.tex` has
exactly three hunks, and they hold exactly the changes that `REVISIONS.md` lists: line 739 (Remark 8.9(1), the clause
"; for other compact sets the conclusion can fail, see (4)"), lines 744–745 (the new item (4)), and line 787
(paragraph after Problem 10.1: the R1.5 sentence "The constants must be allowed to depend on K: …" and the two O2
sentences). No other line of `main.tex` changed. In `paper/leja-complex/` the only other changed files are `main.pdf`,
`REVISIONS.md`, `STATUS.md`, `blind_T1.md` and `code_blind_T1/`.

### B. Earlier required fixes intact

Each of the following occurs exactly once in revision 3.2:
- R1 (abstract, merged text) and R2 (§1.4, verbatim);
- R3(a) (Remark 8.9(1) heading, verbatim) and the R1.3 body that resolved R3(b);
- both parts of R4 as subsumed by R1.5: the qualifier "for K = D̄, or any compact K ⊃ T", and "a positive answer for
  K would give the bound of Question 1.1 for K, with constants depending on τ and K, …";
- R5 (the Diophantine parenthesis and the threshold L > 2A log φ/log ρ) and R6 (Remark 7.10, verbatim);
- O3 (Problems 10.2 and 10.3 as questions; "a positive answer would give");
- N1 ("Without this restriction the answer is negative for $K=\Dbar$:"). The old N1 text is gone.

The new clause in Remark 8.9(1) is consistent with how R3(b) was resolved: the "does not bear on" sentence is still
limited to a fixed K ⊃ T.

### C. Remark 8.9(4): mathematics

I re-derived every step; all are correct. Notation: r_m = 3^{m−L}, P is the polynomial of (1.1) at the current step,
and the ratio is |P(x_i)|/max_K|P|. By the maximum principle, max_K|P| is a maximum over the boundary circles of the
discs.

- Set-up. The listed points and x lie in K (a_mv_t and r_mv_t are the ends of a diameter of B_{m,t}). The tail that
  starts at x_k = 0, k = (L−1)N, is Y_{L,3}(V_N) = (0, r_1v_0, …, r_Lv_{N−1}). For small parameters the discs are
  pairwise disjoint: a_m < r_{m+1}, and within a level the angular separation 2π/N beats the radii. A finite union of
  disjoint closed discs is regular.
- Outer blocks. By (B1), ∏_{s<N}(z − av_s) = z^N − a^N, so at a_mv_t the polynomial is
  ∏_{ℓ>m}(z^N − a_ℓ^N)·a_m^tω_t(z/a_m), as stated. On the discs in {|z| ≤ a_m}, Lemma 8.1 gives
  |a_m^tω_t(z/a_m)| ≤ a_m^t|ω_t(v_t)|. There z^N lies within O(Nε) of some c ∈ [0, a_m^N], so
  |z^N − a_ℓ^N| ≤ a_ℓ^N + o(1). On B_{ℓ,s}, ℓ > m, the factor z^N − a_ℓ^N is O(ε_ℓ), while the value at a_mv_t is
  bounded below by a constant depending on N and L. Hence the ratio is at least
  ∏_{ℓ>m}(1 − (a_m/a_ℓ)^N) − o(1) = ∏_{ℓ>m}(1 − 3^{−N(ℓ−m)}) − o(1). The worst level, m = 2, gives exactly
  T := ∏_{j=1}^{L−2}(1 − 3^{−jN}); for m = L the ratio is 1.
- The point 0. The polynomial is ∏_{ℓ≥2}(z^N − a_ℓ^N). On the η-disc about 0 it is at most ∏(a_ℓ^N + η^N), on the
  r_1-discs it is smaller (z^N ≈ r_1^N > 0), and the outer discs give O(ε_ℓ). The ratio is 1 − O(η^N).
- The circle of radius r_1. The polynomial is ∏_{ℓ≥2}(z^N − a_ℓ^N)·z·r_1^tω_t(z/r_1). On an unused η-disc about r_1v_s
  it is at most (1 + O(η)) times the value at r_1v_t, because Lemma 8.1 gives |ω_t(v_s)| ≤ |ω_t(v_t)|. The used η-discs
  and the disc about 0 give O(η), and the outer discs give O(ε_ℓ). The ratio is 1 − o(1).
- The points r_mv_j, m ≥ 2. The value is of order ε_m (the factor |r_m^N − a_m^N| ≈ N r_m^N ε_m). On an unused
  B_{m,t} the node a_mv_t is an end of the diameter, so |z − a_mv_t| is largest at r_mv_t. The other factors are bounded
  away from 0 there and vary by a factor 1 + O(ε_m). At the points r_mv_t they differ only through ω_j, which Lemma 8.1
  controls. A used disc B_{ℓ,s}, ℓ ≤ m, carries two nodes and gives O(ε_ℓ²); this needs ε_ℓ² ≪ ε_m for ℓ < m, and
  ε_m ≪ 1 for ℓ = m. The η-discs give O(η) ≪ ε_m, and B_{ℓ,s}, ℓ > m, give O(ε_ℓ) ≪ ε_m. These are exactly the stated
  conditions.
- The threshold is sharp for the family. For L ≥ 3: at a_2v_0 (t = 0) the polynomial is ∏_{ℓ>2}(z^N − a_ℓ^N), and the
  point z = 0 ∈ K bounds the ratio by ∏_{ℓ>2}(1 − (a_2/a_ℓ)^N) < T, since a_2/a_ℓ = 3^{2−ℓ}(1 + ε_2)/(1 + ε_ℓ) > 3^{2−ℓ}.
  For L = 2, T = 1 (empty product), and the ratio at the point 0 is already below 1: at z = ηe^{iπ/N}, in the η-disc
  about 0, the polynomial ∏_{ℓ≥2}(z^N − a_ℓ^N) has modulus ∏(a_ℓ^N + η^N), larger than at 0 (this holds for every L).
  So τ < T is necessary for this family, the threshold in the remark is exact, and the family is never 1-Leja.
- The amendments are right. "ε_2 ≪ 1" is needed for L = 2, where no other condition makes ε_2 small (in my first,
  coarse run, N = 8 with ε_2 = 10^{−2} gave minimal ratio 0.011). The dependence of the constants on τ is genuine,
  because the margin T − τ enters. "Can fail" and the index ℓ are correct.
- Conclusion. For fixed τ < 1 and L, T → 1 as p → ∞, so for large p the stack is a τ-Leja tail of a finite union of
  discs that depends on (L, p, τ). Theorem 8.7's lower bound I_τ(Y) ≥ (2/3)^{L−1}2^{pL} and its scale pair
  (1, 3^{1−L}2^{−p}) do not involve K. So with L > A, no A, C depending only on τ serve all K. Correct.

Numerical check (evidence only), `code_audit3/check_remark89_4.py`, with RESULT: PASS. Parameters: L ∈ {2,3,4},
N ∈ {2,4,8}, ε_m = s^{1+(m−2)/(L−1)} and η = sε_L, with s^{1/(L−1)} ∈ {10^{−5}, 10^{−10}, 10^{−20}, 10^{−30}}. Node data
are computed at 320 digits. Every ratio in (1.1) is bounded from below by the maximum of 2^{15} samples per boundary
circle, inflated by Bernstein's inequality (|P|² on a circle is a trigonometric polynomial of degree deg P).
- The discs are disjoint in every run.
- At the two smallest scales, for L ≥ 3, the minimal ratio over all steps occurs at a_2v_0 and is within 6·10^{−7} of
  T; all of this gap is the sampling allowance. For L = 2 it is at least 1 − 1.3·10^{−6}.
- In every run the ratio at a_2v_0 stays below the bound from z = 0, which is below T.
- At the larger scales the last point of level 2 or 3 binds instead. For N = 8 and L = 4, the ratio at r_2v_7 is
  1.4·10^{−16} at s^{1/3} = 10^{−5} and 1.4·10^{−6} at 10^{−10}. So the constants hidden in "≪" grow quickly with N
  and L. The remark allows this ("constants depending only on N, L and τ"), and the blind check's explicit parameters
  are far smaller (ϑ ≤ 3^{−4L²N}).

### D. The O2 sentences

Both are correct.
- "Which is all that the proof of Proposition 7.2 uses": that proof applies Definition 7.1 to (x_k, …, x_{n−1}, x)
  only with D = diam K and Δ = τδe^{−nG(δ)}. Lemma 2.3 separates all nodes at that scale, and the last point is exempt,
  so this is a scale pair.
- "A positive answer to this version would answer Question 1.1 as stated": with A, C depending only on τ, the proof of
  Proposition 7.2 gives Λ_n ≤ max(C, τ^{−1}) n[diam(K)e^{nG(δ)}/(τδ)]^A. That is the bound of Question 1.1, with
  A_τ = A and C_τ = max(C, τ^{−1}).
- The examples. x_0 = a_Lv_0 and r_Lv_0 are nodes (r_Lv_0 ≠ x since N ≥ 2), at distance a_L − r_L = ε_L because
  r_L = 1. So Lemma 2.3 gives τδe^{−nG(δ)} ≤ ε_L for every δ > 0, and diam K ≥ 2a_L > 2. Also I_τ(Y) does not depend on
  the parameters: for example I_τ(Y) ≤ τ^{−L}(2/3)^{L−1}2^{pL}, from the switching sequence (0, N, …, LN) of the proof
  of Corollary 8.6. Hence I_τ(Y) ≤ τ^{−1}diam(K)/(τδe^{−nG(δ)}) for every δ > 0 as soon as ε_L ≤ 2/(τI_τ(Y)). The
  sentence rightly limits itself to the tail Y_{L,3}(V_N) and to "once ε_L is small enough".

### E. New problem (required)

**N2 (paragraph after Problem 10.1, l.787, the sentence added from R1.5).** Problem 10.1 is posed for every
τ ∈ (0,1], but the new sentence opens with the unqualified "The constants must be allowed to depend on K", and its
justification, Remark 8.9(4), covers only τ < 1: that family is never 1-Leja (§C, sharpness). For Leja sequences
(τ = 1), whether constants independent of K exist is open; blind T1 §4 says so
explicitly ("The case τ = 1 stays open as far as T1/T2 go"). So the main clause overclaims for τ = 1. The qualifier
belongs in the main clause.

Old:
```latex
The constants must be allowed to depend on $K$: for $\tau<1$ and all large $p$ these configurations are of the above form
```
New:
```latex
For $\tau<1$ the constants must be allowed to depend on $K$: for all large $p$ these configurations are of the above form
```
The old string occurs exactly once. A patched copy built in /tmp (TZ=America/Los_Angeles, three passes) has 0
warnings, no over/underfull boxes and 20 pp.; its PDF text differs from the committed one only in these two lines
(patched `main.tex` md5 bfd8307bad74b214a8550e586f0183d9). Nothing else in the new text claims anything for τ = 1:
item (4), including its last sentence, is stated for τ < 1, and the clause in Remark 8.9(1) says "can fail".

### F. Build and rendering

Revision 3.2 built in /tmp (TZ=America/Los_Angeles, `nice -n 10`, three pdflatex passes): 0 warnings, no undefined
references, no over/underfull boxes, 20 pp.; Author "Curated by Paata Ivanisvili", Creator and Producer empty;
`pdftotext` output identical to that of the committed `main.pdf`; the attribution sentence of §8 appears once. I read
pages 17–19 of the committed PDF both as text and as rendered images: Remark 8.9(1) with the new clause (p. 17), item
(4) between (3) and §9 (p. 18), and the paragraph after Problem 10.1 (p. 19). All three typeset cleanly. The level
index ℓ clashes with no other notation, and the cited Lemma 8.1 (`lem:binary`) is the right lemma.

### G. Optional (no change required)

- O5. §1.4 (l.152) still ends with "(Problem 10.1)". It does not say that for τ < 1 the version of Problem 10.1 with
  constants independent of K fails (Remark 8.9(4)), nor mention the K-independent variant restricted to the scale pair
  of Lemma 2.3. A clause pointing to both would tell readers of the introduction where the route through Lemma 2.2 now
  stands. The present text is not wrong.

### H. Verdict

**Verdict: NOT CONFIRMED**, for N2 only. Revision 3.2 changes `main.tex` only at lines 739, 744–745 and 787, and all
my earlier required fixes, including N1, are intact. The mathematics of Remark 8.9(4) is correct: the threshold
∏_{j=1}^{L−2}(1 − 3^{−jN}) is exactly what the construction gives and is sharp for it, and the amendments are right.
The O2 sentences are correct. The one new problem is the unqualified "The constants must be allowed to depend on K",
with the one-phrase fix in §E. If N2 is applied verbatim and nothing else changes, I confirm revision 3.2 without a
further round.

Round-3.2 status: COMPLETE. Finished 2026-12-21 01:37 PST. (The md5 of this file is reported to the coordinator
separately.)
