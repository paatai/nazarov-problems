# Paper audit 4 — `paper/leja-complex/` (revision 2), problem N162

Auditor: paper auditor 4 (second referee for revision 2), independent.
Started: 2026-12-20 23:39 PST.

## Scope and sources

Read: `main.tex` (md5 21b8131491cc2c31c848bd32bcf31fcb, 860 lines), `main.pdf` (md5 c0b04691a399a0a8fd28b8a8db6e1c54),
`REVISIONS.md` (md5 407fe5d34fea8f2692c6240e8e8106f4), and the cited literature (see §6 below).
The md5s of `main.tex` and `main.pdf` agree with those recorded in `REVISIONS.md`, Round 2.
Not read: anything in `targets/leja-complex/`, `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `STATUS.md`, `code/`, `code_audit1/`.
Scripts for this audit: `code_audit4/` (single-threaded, run under `nice -n 10`).

Focus: the new §8 ("The separated Key Lemma fails in the plane", `main.tex` lines 587–745), and the revised abstract,
introduction (§1.4, §1.6), §7.1–7.2 paragraphs, Remark 7.10, and §10.

## Log

- 23:39 PST. Read the whole of `main.tex` and `REVISIONS.md`. Started the line-by-line re-derivation of §8.
- 23:43 PST. Literature (Chkifa v1/v2, Calvi–Phung), build, metadata and name checks done (§§5–6 below). Re-derivation of §8
  done on paper (§1 below). Next: computations in `code_audit4/`.
- 23:47 PST. `check_binary.py`, `check_block.py`, `check_stacks.py`, `check_b65.py` run (outputs `*.out`); all identities
  reproduced (§2). Next: random tests of Lemma 8.4, Theorem 8.8 inequalities, the (H) remark, scope.
- 23:59 PST. `check_lemma84_random.py`, `check_quant.py`, `check_sudler_stack.py` run; no violations. Scope check: the
  non-tail claim of Remark 8.9(1) is proved for τ-Leja sequences of 𝔻̄ (and of any compact K ⊇ T) only. For other compact
  sets it is false: `check_scope_tail.py` builds, for L ≤ 6 and small p, a finite union of discs K_{L,p} in which the stack
  Y_{L,3}(V_{2^p}) is the tail of a τ-Leja sequence with τ ≈ 0.88–1. With Theorem 8.7 this answers Problem 10.1 *as stated*
  (constants independent of K) negatively for τ < 1 (finding F1, §3). Next: §§2–7 and the verdict.
- 00:06 PST. §2 (computations) and §3 (scope, with the construction of F1 confirmed for L ≤ 6) written.
- 00:12 PST. §§4–8 written; proposed text verified by `apply_required_changes.py` (builds clean). Verdict: PASS WITH
  MINOR REVISIONS (required R1.1–R1.6, R2). Audit complete.

## 1. Re-derivation of §8 from the text alone

Notation as in the paper: R_n = numerator/denominator of (2.1)–(2.2), X_j the reference point of y_j, ν(j) the smallest switching
point > j.

**Conventions paragraph (lines 592–596).**
- Pairing (8.1): the denominator of (2.2) is ∏_{j=1}^q |y_0 − y_j| = ∏_{j=0}^{q−1} |y_0 − y_{j+1}|, so R_n = ∏_{j<q} ξ_j. Correct.
- I_τ ≥ τ^{−1} I_1 ≥ I_1: every switching sequence has m ≥ 1, so τ^{−m} ≥ τ^{−1} ≥ 1. Correct.
- Scale pairs: for q ≥ 2 the minimum defining Δ* is over a non-empty set, Δ* ≤ |y_1 − y_0| ≤ D*, and every scale pair has
  D ≥ D*, Δ ≤ Δ*. Hence D/Δ ≥ D*/Δ*, and for A ≥ 0 the inequality I_τ ≤ C(D/Δ)^A fails for some scale pair iff it fails for
  (D*, Δ*). Correct (the restriction q ≥ 2 is stated).

**Binary blocks (B1), (B2).** For k < 2^h the digits ε_l vanish for l ≥ h, so 2^h θ_k = Σ_{l<h} ε_l 2^{h−1−l} is the
h-digit bit reversal of k, a bijection of {0,…,2^h−1}; hence v_0,…,v_{2^h−1} are the 2^h-th roots of unity and
ω_{2^h} = z^{2^h} − 1 (also for h = 0). For 0 ≤ r < 2^h, k = 2^h + r has ε_h = 1 and the low digits of r, so
θ_k = θ_r + 2^{−h−1}, v_k = ζ_h v_r with ζ_h = e^{iπ/2^h}, ζ_h^{2^h} = −1. v_0..v_3 = 1, −1, i, −i. All correct.

**Lemma 8.1.** With k = 2^h + r (h = ⌊log_2 k⌋), ω_k(z) = (z^{2^h} − 1) ∏_{j<r}(z − ζ_h v_j) = ζ_h^r (z^{2^h} − 1) ω_r(ζ_h^{−1} z).
On |z| ≤ 1: |z^{2^h} − 1| ≤ 2 and |ζ_h^{−1}z| ≤ 1, so induction (r < k) gives the bound. At z = v_k: v_k^{2^h} = −v_r^{2^h} = −1
(v_r is a 2^h-th root of unity by (B1) since r < 2^h), and ζ_h^{−1} v_k = v_r. Base case k = 0 trivial. Correct. The
consequence "(v_k) is a Leja sequence of T started at 1" follows because v_k ∈ T attains the maximum over the closed disc.
Attribution checked against the source (§6): correct.

**Lemma 8.2.** Denominator 1. Block 0 ≤ j < n_1: reference v_{a_1}; factor j = 0 is |v_{a_1}| = 1; factors j ≥ 1 are
|v_{a_1} − v_i|, 0 ≤ i < a_1; product |ω_{a_1}(v_{a_1})| = 2^{σ_1(a_1)}. Block n_l ≤ j < n_{l+1} (l ≥ 1): factors
|v_{a_{l+1}} − v_i|, a_l ≤ i < a_{l+1}; product = |ω_{a_{l+1}}(v_{a_{l+1}})| / |ω_{a_l}(v_{a_{l+1}})| ≥ 2^{σ_1(a_{l+1}) − σ_1(a_l)}
(denominator ≠ 0 by distinctness, ≤ 2^{σ_1(a_l)} by Lemma 8.1 since |v_{a_{l+1}}| = 1). Telescoping gives R_n ≥ 2^{σ_1(q−1)},
equality for n = (0,q); with τ^{−m} ≥ τ^{−1} (equality for m = 1) this gives I_τ(V_q) = τ^{−1}2^{σ_1(q−1)}. q = 1 consistent
(I_τ = 1/τ). Correct.

**Remark 8.3.** Leja property of 0, v_0, v_1, … in the closed disc: max_{|z|≤1}|z ω_k(z)| ≤ 2^{σ_1(k)} = |v_k ω_k(v_k)|. Correct.
|L_{0,q}(v_{q−1})| for the nodes 0, v_0, …, v_{q−2}: = ∏_{i<q−1}|v_{q−1} − v_i| / ∏_{i<q−1}|v_i| = 2^{σ_1(q−1)} = I_1(V_q), so
Lemma 2.2 is an equality. Correct. Canonical pair of V_{2^p}: y_0..y_{q−1} are 0 and 2^p − 1 of the 2^p-th roots of unity
(all but v_{2^p−1}); for p ≥ 2 an adjacent pair remains, so Δ* = min{1, 2 sin(π 2^{−p})}, which is 2 sin(π2^{−p}) iff p ≥ 3
(p = 2 gives √2 > 1). Statement "for p ≥ 3" correct. Checked numerically (§2).

**Lemma 8.4(a).** Same block: ≥ r_k d(w) ≥ r_1 d(w). Blocks k < k′: ≥ |y_j| − |y_i| = r_{k′} − r_k ≥ r_{k′} − r_{k′−1}
= (1 − b^{−1}) r_{k′} ≥ (1 − b^{−1}) r_1. Pairs with y_0: r_k ≥ r_1. Since 1 − b^{−1} < 1, min{r_1, r_1 d, r_1(1 − b^{−1})}
= Δ_Y. Note that the separation holds for all pairs including y_q. Correct.

**Lemma 8.4(b).**
- Step 1, (8.2): appending M+1 to a switching sequence of w^{(M−1)} (q-value M) gives one of w^{(M)}; reference points of
  w_0..w_{M−1} unchanged, w_M gets w_{M+1}; both denominators are 1; so I_1(w^{(M)}) ≤ 2 I_1(w^{(M−1)}), iterated from M to N−1.
  Correct (τ = 1, so the extra switching point costs nothing).
- Step 2: the partition {0,…,q−1} = {0, N, …, (L−1)N} ⊔ J_1 ⊔ … ⊔ J_L has L + L(N−1) = q elements. Correct. Bullets:
  ξ_0 ≥ 1 (|y_1| = r_1 is the smallest modulus); ξ_{kN} ≥ (r_{k+1} − r_k)/r_{k+1}; internal ξ_j = |w_s − w_t| (both moduli r_k);
  external: ν(j) ∈ B_{k″}, k″ ≥ k+1, so ξ_j ≥ (r_{k″} − r_k)/r_k ≥ b − 1, and k ≤ L − 1 because ν(j) ≤ q. Correct.
- Step 3, Case 1 (empty block, no switching point in B_k): all j ∈ J_k external; (b−1)^{N−1} ≥ 2^{N−1} ≥ I_1(w) by (8.2) with
  M = 0. Correct. (Case 1 can only occur for k ≤ L−1, since q ∈ B_L is always a switching point; the argument does not need
  this.)
- Step 3, Case 2: t ≤ M_k ⇒ j < ν_h ≤ kN, so ν(j) = min{ν_i > j} ∈ B_k (internal); t > M_k ⇒ j ≥ ν_h, no switching point of B_k
  exceeds j (external); #external = N − 1 − M_k. n′ = (0, ν′_1, …, ν′_h) is a switching sequence of w^{(M_k)} (ν′_1 ≥ 1,
  ν′_h = M_k + 1), and for internal j the reference point is w_{ν′_i}, i minimal with ν′_i > t, which is exactly the reference
  point of t in R_{n′}(w^{(M_k)}); the factor of t = 0 and the denominator equal 1. Hence the internal product equals
  R_{n′}(w^{(M_k)}) ≥ I_1(w^{(M_k)}); M_k = 0 handled. With (8.2) and b ≥ 3 the block product is ≥ I_1(w)((b−1)/2)^{N−1−M_k}
  ≥ I_1(w). Correct. This covers the end blocks (B_1 through ξ_0 and its J_1; B_L, which always contains q).
- Step 4: all factors positive, product of the lower bounds, minimum over n. Correct. L = 1 is consistent (Y = w).

**Remark 8.5.** Recomputed exactly (§2): the stated ratio is reproduced.

**Corollary 8.6.** d(w) = 2 sin(π2^{−p}) ≥ 4·2^{−p} (sin x ≥ 2x/π on [0, π/2], valid for p ≥ 1), 2/3 ≥ 2^{−p}, so Δ_Y ≥ Δ;
I_1(w) = 2^p (Lemma 8.2); lower bound from Lemma 8.4(b). Upper bound with n = (0, N, …, LN): ξ_0 = 1; internal block product
∏_{t<N}|w_N − w_t| = |ω_{N−1}(v_{N−1})| = 2^{σ_1(2^p−1)} = 2^p; ξ_{kN} = (r_{k+1} − r_k)/r_{k+1} = 2/3. So I_1(Y) =
(2/3)^{L−1}2^{pL}. Canonical pair for L ≥ 2: cross-block distances ≥ r_{k+1} − r_k ≥ 2r_1 > r_1; minimum r_1 min{1, d(w)}
attained by pairs with indices ≤ N ≤ q − 1. Correct. (For L = 1 the same formula happens to hold too, but it is not claimed.)

**Theorem 8.7.** All hypotheses of Definition 7.1 hold for (1, 3^{1−L}2^{−p}); the displayed ratio is
(2/3)^{L−1} C^{−1} 3^{−A(L−1)} 2^{p(L−A)} → ∞ as p → ∞ because L > A (A = 0 included). The similarity argument for discs
z_0 + s𝔻̄ is correct. Correct.

**Paragraph after Theorem 8.7.** Separation of all of y_0..y_q: Lemma 8.4(a). Canonical pair: by the conventions paragraph.
Packing form: Proposition 7.3 turns a bound C(qD/Δ)^A into CKL_sep(τ;3A,9^AC), which fails. Correct. The last sentence
("Under (H), a second construction, with blocks of golden-ratio rotations …, also shows …") is stated without proof; see
finding F2 below (the claim is true, by Lemma 8.4(b), Proposition 7.8 and d(w) ≥ c/N).

**Theorem 8.8.** log I_1 = p² log 2 − (p−1) log(3/2) ≥ ½p² log 2 since ½p² log 2 − p log(3/2) + log(3/2) has discriminant
log(3/2)(log(3/2) − 2 log 2) < 0. 0 < log(D/Δ) = p log 2 + (p−1) log 3 < p log 6, so c(log D/Δ)² < ½p² log 2. Canonical pair:
1 ≤ D*/Δ* ≤ D/Δ (q = p2^p ≥ 2). log q = p log 2 + log p ≤ 2p since log p ≤ p − 1 < (2 − log 2)p. All correct; constants
c = log2/(2(log 6)²) ≈ 0.10795 and log2/8 checked numerically (§2).

**Remark 8.9.** (1) With P = ∏_{j<k}(z − x_j): r_1|P(x_{k+1})| ≥ τ max_{𝔻̄}|zP| = τ max_T|P| ≥ τ|P(x_{k+1})| > 0, so
r_1 ≥ τ. Correct for τ-Leja sequences of 𝔻̄; the argument uses only max_K |zP| ≥ max_T |P|, so it holds verbatim for every
compact K ⊇ T, but not for an arbitrary compact K containing the points of Y (see finding F1). The q ≥ 2 proviso is needed
(y_1 must be a node) and holds. (2) Correct (subharmonicity of the Lebesgue function; Proposition 7.4(ii) on T; Theorem C and
[Ou] cover a ∈ 𝔻 and a ∈ T). (3) For fixed L the ratio in Theorem 8.7 → ∞ iff A < L; stacks lie in E_L. Correct.

## 2. Computations (`code_audit4/`, single-threaded, `nice -n 10`; outputs in `*.out`)

All identities requested by the task are reproduced, exactly wherever exact arithmetic is feasible.

| Script | What is checked | Result |
|---|---|---|
| `check_binary.py` | (B1) for h ≤ 12; (B2) v_{2^h+r} = ζ_h v_r exactly for h ≤ 10; Lemma 8.1 equality \|ω_k(v_k)\| = 2^{σ1(k)} exactly in ℤ[ζ_{256}] for all k < 256; max over a 2^16-point grid of T of log(\|ω_k\|/2^{σ1(k)}) | (B1), (B2) hold; 0 failures; grid maximum 6.1e−14 (rounding) |
| `check_block.py` | Lemma 8.2: I_τ(V_q) = τ^{−1}2^{σ1(q−1)}, τ ∈ {1, 0.6, 0.25} | error in log 1.3e−49 (mpmath, 50 digits, q ≤ 256); ≤ 2.9e−13 (double, q ≤ 1024); ≤ 8.9e−16 (brute force over all switching sequences, q ≤ 14); exact in ℚ(√2) for q ≤ 8 |
| `check_stacks.py` (S1) | Corollary 8.6: **I_1(Y_{L,3}(V_{2^p})) = (2/3)^{L−1}2^{pL}** | error in log ≤ 5.0e−47 (mpmath, p ≤ 6, L ≤ 10/8/7/6); ≤ 3.7e−11 (double, p = 7, 8); brute force q ≤ 16; **exact** in ℚ for p = 1 (L ≤ 8) and p = 2 (L ≤ 6), in ℚ(√2) for p = 3 (L ≤ 4). Also log I_{1/2} − log I_1 = L log 2 in every case |
| `check_stacks.py` (S2)–(S4) | **(D, Δ) = (1, 3^{1−L}2^{−p})** is a scale pair; Δ* = 3^{1−L}min{1, 2 sin(π2^{−p})}; Remark 8.3 canonical pairs of V_{2^p} | min distance/Δ = 2.000 over p ≤ 8, L ≤ 6 (so separation ≥ Δ, with a factor 2 to spare); Δ* formula: relative error 9.2e−15, exact for p ≤ 3; Remark 8.3: Δ* = 1 for p ≤ 2 and 2 sin(π2^{−p}) for p ≥ 3, D*/Δ* = 1.00, 1.00, 1.31, 2.56, …, 162.97 (p = 10) |
| `check_b65.py` | Remark 8.5: b = 6/5, w = (0, 1, i, −1), L = 2, by exact rationals over all 256 switching sequences | I_1(w)² = 31752/78125, I_1(Y)² = 14016428881/953674316406250; I_1(Y)²/[(1−1/b)^{2(L−1)}I_1(w)^{2L}] = 286049569/1008189504 = (16913/31752)², exactly as stated; minimizer (0,1,4,7,8,9) |
| `check_lemma84_random.py` | Lemma 8.4 (a), (8.2), (b) for 3000 random (w, L, b ≥ 3); dynamic program vs brute force on 200 random stacks | 0 violations; smallest log-margin in (b) −1.4e−13 (rounding). For 1 < b < 3 (information only): b = 1.2 fails (margin −0.586), b ∈ {1.5, 2, 2.5, 2.9} showed no failure in 1500 trials each, so b ≥ 3 is a sufficient, not a sharp, hypothesis — as the paper says |
| `check_quant.py` | Theorems 8.7 and 8.8: c = log2/(2(log 6)²) = 0.10795; discriminant log(3/2)(log(3/2) − 2 log 2) = −0.3977 < 0; the four inequalities of Theorem 8.8 and the sentence after it, for p = 1..2000; first p at which I_1 > C(D/Δ)^A | all margins positive (minimum 0.347, 0.641, 0.652); 1 ≤ D*/Δ* ≤ D/Δ and log q ≤ 2p for all p ≤ 2000; e.g. (A, C) = (2.5, 10^3), L = 3 → p = 39 |
| `check_sudler_stack.py` | The (H) sentence after Theorem 8.7 (see F2): N·d(w) for the golden rotation; Lemma 8.4(b) for golden blocks N = F_m ≤ 89, L ≤ 4 | min over 2 ≤ N ≤ 10^6 of N·d(w) = 2.81 (≥ 4/3); Lemma 8.4(b) margins ≥ 0; log I_1(Y)/log(D*/Δ*) increases with L for N ≥ 21 (1.35 → 2.45 at N = 89) |
| `check_scope_tail.py` | Scope of Remark 8.9(1) for compact sets other than 𝔻̄ (F1) | see §3: stacks are τ-Leja tails of suitable finite unions of discs, τ up to ≈ 0.88–1 |

The three identities singled out in the task are therefore confirmed: the block value **I_1 = 2^{s(q−1)}** (Lemma 8.2:
I_1(V_q) = 2^{σ1(q−1)}, σ1 = s the binary digit sum), **the stack value (2/3)^{L−1}2^{pL}** (Corollary 8.6), exactly for
(p, L) ∈ {1}×[1,8] ∪ {2}×[1,6] ∪ {3}×[1,4], and **Δ = 3^{1−L}2^{−p}** as a valid scale (Corollary 8.6).

## 3. Scope statements

### 3.1 What Remark 8.9(1) proves

For a τ-Leja sequence of 𝔻̄ with x_k = 0, x_{k+1} = r_1 w_1: r_1|P(x_{k+1})| ≥ τ max_{𝔻̄}|zP| = τ max_T |P| ≥ τ|P(x_{k+1})|,
so r_1 = 3^{1−L} ≥ τ. Correct. The only property of 𝔻̄ used is max_K |zP| ≥ max_T |P|, so the conclusion holds verbatim
for τ-Leja sequences of **every compact K ⊇ T**. Problem 10.4 and Remark 8.9(1) itself state it for 𝔻̄, which is right.

### 3.2 For other compact sets the non-tail claim is false (finding F1)

The abstract (line 44), the introduction (line 152) and the paragraph after Problem 10.1 (line 785) state it without the
restriction to 𝔻̄, and Remark 8.9(1) (line 739) says that Theorem 8.7 "does not bear on a Key Lemma restricted to the
configurations generated by τ-Leja sequences". For general compact sets this is false, and Problem 10.1, which asks for
constants independent of K, has a **negative** answer for every τ ∈ (0, 1).

**Construction.** Let L ≥ 2, p ≥ 1, N = 2^p, r_m = 3^{m−L}, v_t the bit-reversal points, ω_t as in §8. Choose
0 < η < ε_L < … < ε_2 < 1 and put a_m = r_m(1 + ε_m) (2 ≤ m ≤ L). Let K be the union of the closed discs of radius η
about 0 and about r_1v_t (0 ≤ t < N), and of the closed discs B_{m,t} with diameter [r_m v_t, a_m v_t] (2 ≤ m ≤ L,
0 ≤ t < N). These finitely many discs are pairwise disjoint, so K is regular and uniformly perfect. Take the sequence

  a_L v_0, …, a_L v_{N−1}, a_{L−1} v_0, …, a_2 v_{N−1} ("shadows"), 0, r_1 v_0, …, r_1 v_{N−1}, …, r_L v_0, …, r_L v_{N−2},

and x = r_L v_{N−1}. From the index k = (L−1)N on, (x_k, …, x_{n−1}, x) = Y_{L,3}(V_N) exactly.

**Claim.** If τ < τ_{L,N} := ∏_{j=1}^{L−2}(1 − 3^{−jN}), the parameters can be chosen so that the sequence is τ-Leja in K. For
L = 2 this means every τ < 1. In general τ_{L,N} ≥ ∏_{j≥1}(1 − 3^{−jN}), which is 0.8766 for N = 2, 0.9875 for N = 4, and tends
to 1 as N → ∞.

**Proof sketch.** All constants below depend only on N and L. Maxima over K are attained on the boundary circles.
- *Shadows of block m (after the blocks k > m).* The polynomial is Q(z)·a_m^t ω_t(z/a_m) with Q(z) = ∏_{k>m}(z^N − a_k^N).
  - On the discs contained in {|z| ≤ a_m} (the blocks ≤ m and the small discs), Lemma 8.1 gives |a_m^t ω_t(z/a_m)| ≤ a_m^t 2^{σ1(t)}, with equality at a_m v_t.
  - On the same discs z^N is within o(1) of a non-negative real number below a_k^N, so |Q(z)| ≤ (1 + o(1))∏_{k>m} a_k^N, while |Q(a_m v_t)| = ∏_{k>m}(a_k^N − a_m^N).
  - The discs B_{k,t}, k > m, contribute O(ε_k).
  - So the ratio in (1.1) is ≥ ∏_{k>m}(1 − 3^{−N(k−m)}) − o(1). For m = L it is exactly 1 (Leja).
- *The centre 0.* |P(0)| = ∏ a_m^N. On the discs of radius η, |P| ≤ |P(0)|(1 + o(1)); on the B_{m,t} it is O(ε_m). Ratio 1 − o(1).
- *First circle.* The value at r_1 v_j is |P(r_1 v_j)| r_1^{j+1} 2^{σ1(j)}.
  - |P| depends only on z^N, so it is the same at all r_1 v_t, and Lemma 8.1 compares the r_1 v_t.
  - The used small discs contribute O(η), and the B_{m,t} contribute O(ε_m). Ratio 1 − o(1).
- *Circle m ≥ 2, point j.* The value at r_m v_j is of order ε_m, because the node a_m v_j is at distance r_m ε_m.
  - On an unused disc B_{m,t}, the point r_m v_t is the point farthest from the node a_m v_t, and every other factor varies by a factor 1 + O(ε_m) over the disc; Lemma 8.1 again compares the points r_m v_t.
  - The used discs B_{k,t} (k ≤ m) contain two nodes at distance r_k ε_k, so they contribute O(ε_k²).
  - The small discs contribute O(η), and the unused B_{k,t} (k > m) contribute O(ε_k).
  - So the ratio is 1 − o(1) provided η ≪ ε_L, ε_k ≪ ε_m and ε_m² ≪ ε_k for m < k. For instance ε_m = δ^{1+(m−2)/L} and η = δ² with δ → 0.

**Numerical confirmation** (`code_audit4/check_scope_tail.py`):
- Geometry is in mpmath at 320 digits, with δ = 10^{−60} or 10^{−140}.
- The maximum over K is taken on 4096 points per boundary circle, refined by golden-section search.
- The table gives the minimum over all indices 1 ≤ i ≤ n−1 of ∏_{j<i}|x_i − x_j| / max_K ∏_{j<i}|z − x_j|. The tail was checked to equal Y_{L,3}(V_N) exactly.

| L | N | 3^{1−L} | min ratio | predicted τ_{L,N} |
|---|---|---|---|---|
| 2 | 2, 4, 8, 16 | 0.333 | 1.000000 | 1 |
| 3 | 2, 4, 8 | 0.111 | 0.888889, 0.987654, 0.999848 | 1 − 3^{−N} |
| 4 | 2, 4, 8 | 0.037 | 0.877915, 0.987504, 0.999848 | (1 − 3^{−N})(1 − 3^{−2N}) |
| 5 | 2, 4 | 0.012 | 0.876711, 0.987502 | ∏_{j≤3} |
| 6 | 4 | 0.004 | 0.987502 | ∏_{j≤4} |

(For L = 5, N = 4, the value δ = 10^{−60} is not small enough; the ratio is 0.115 there and 0.987502 with δ = 10^{−140},
as the sketch predicts.) So the stacks are tails of τ-Leja sequences with τ far above 3^{1−L}.

**Consequence for Problem 10.1.** Let τ ∈ (0, 1), A ≥ 0 and C > 0.
1. Take L > A and p so large that τ < ∏_{j≥1}(1 − 3^{−j2^p}), and so large that the ratio in the proof of Theorem 8.7 exceeds 1.
2. Then Y = Y_{L,3}(V_{2^p}) is (x_k, …, x_{n−1}, x) for a τ-Leja sequence in a regular compact K, with k ≤ n − 2.
3. The pair (1, 3^{1−L}2^{−p}) satisfies the hypotheses of Definition 7.1 (Corollary 8.6), and I_τ(Y) ≥ I_1(Y) > C(D/Δ)^A.

So Problem 10.1 *as stated* (A_τ, C_τ independent of K) has a negative answer for every τ < 1; the case τ = 1 is not
settled by this construction. Problem 10.1 must therefore be reformulated. Two natural versions are not affected:
- **(A)** A and C may depend on τ and K. This is what Proposition 7.2 needs to give the bound of Question 1.1 for a fixed K with K-dependent constants, and hence Λ_n = O(n^A) on uniformly perfect K.
- **(B)** Uniform constants, but only for the scale pair (D, Δ) = (diam K, τδe^{−nG(δ)}) of Lemma 2.3. This is what Proposition 7.2 uses, and a positive answer would give Question 1.1 in its uniform form. Here e^{nG(δ)} is enormous for the small discs above, so the construction does not refute (B).

The required change R1 in §7 gives the exact text for (A), the smallest edit; (B) is an acceptable alternative.

### 3.3 What remains open (these statements are correct)

- **Question 1.1** (both forms). The construction does not bear on it: K_{L,p} depends on L and p, and Lemma 2.2 only
  bounds |L_{k,n}| from above. Theorem 8.7 is a statement about I_τ, not about Λ_n. Correct.
- **Problem 10.4** (τ-Leja sequences of 𝔻̄, τ < 1). By Remark 8.9(1), in 𝔻̄ only stacks with 3^{1−L} ≥ τ, that is with
  boundedly many circles, can be tails. The argument of Theorem 8.7 needs L > A, so it refutes no exponent A ≥ 1 + log_3(1/τ).
  A large I_τ would not imply a large Λ_n in any case. The construction of §3.2 does not apply (K_{L,p} ⊅ T). The text of
  Problem 10.4 is correctly qualified ("of 𝔻̄"). Correct.
- **Problems 10.2 and 10.3, and the localization remark.** The stacks need the common centre and L → ∞ concentric circles. On
  E_L every admissible exponent is ≥ L (Remark 8.9(3)). Nothing is claimed for two circles or a single analytic curve.
  Correct.
- **Remark 8.9(2)** (Leja sequences of 𝔻̄, τ = 1): k ≥ 1 points lie on T and CKL_sep holds on T. Correct, and consistent
  with Remark 6.1(2) and Theorem C.

## 4. Consistency of §8 with §§1–7 and §10; cross-references

**Numbering after the renumbering** (from `main.aux` of my build):
- **§7:** Definition 7.1, Propositions 7.2–7.5, Corollary 7.6, Lemma 7.7, Proposition 7.8, Remarks 7.9 and 7.10.
- **§8:** Lemma 8.1 (binary), Lemma 8.2 (block), Remark 8.3, Lemma 8.4 (stack), Remark 8.5 (b = 6/5), Corollary 8.6, Theorem 8.7 (failure), Theorem 8.8 (quantitative), Remark 8.9 (scope).
- **§§9–10:** §9 is the numerics; Problems 10.1–10.5 are `prob:ckl`, `prob:2c`, `prob:curve`, `prob:disc`, `prob:exp`.

All `\ref`s resolve: the log of my build has no undefined or multiply defined labels, and no warnings. Every forward or
backward reference into §8 that I followed points to the right statement:

| Place | Reference | Check |
|---|---|---|
| abstract (44) | the binary stacks, their numbers | I_1 = (2/3)^{L−1}2^{pL}, D/Δ = 2^p3^{L−1}, growth exp(c log²) correct; "not tails of τ-Leja sequences" see F1 |
| §1.4 (152) | Theorems 8.7, 8.8; Remark 8.9; Problem 10.1 | statements match; the non-tail sentence needs "of 𝔻̄" (F1) |
| §1.6 (165) | §8 shows CKL_sep fails on the closed unit disc | correct |
| §7.1 (490) | Theorem 8.7 | correct ("fails on 𝔻̄ for all τ, A, C") |
| §7.1 (504) | Theorem 8.7; Problem 10.1 | correct; "a bound for these configurations would suffice" stays correct after R1 (for the given K) |
| §7.2 (554) | Remark 8.3 | correct: V_{2^p} has D = Δ = 1 and I_1 = 2^p, without (H) |
| Remark 7.10 | CKL_sep(1;1,C) "compatible" | logically correct (this family alone), see optional O1 |
| after Theorem 8.7 | (H), Proposition 7.5 | claim true but unproved in the text, see F2 |
| Remark 8.9(2) | Remark 6.1(2), Theorem C, Proposition 7.4(ii) | correct |
| Remark 8.9(3) | Proposition 7.4(ii); Problems 10.2, 10.3 | correct |
| Problem 10.1 + paragraph (781–785) | Theorem 8.7, Remark 8.9(1), Propositions 7.2–7.4, Theorem 2.4, Corollary 7.6, Remark 8.3, Proposition 7.8, Remark 8.9(3) | references correct; the problem as stated is answered negatively for τ < 1 and one clause is false (F1) |
| localization remark (795) | Theorem 8.7 | correct: a bounded cost per dyadic scale would give C(D/Δ)^A on 𝔻̄ |
| Problem 10.4 (798) | Remark 6.1(2), Theorem 8.7, Lemma 2.3, Problem 10.1, Remark 8.9(1) | correct and correctly qualified ("of 𝔻̄") |

**Mathematical consistency.**
- §8 uses only §2 (I_τ, Lemmas 2.2 and 2.3), Definition 7.1, Proposition 7.3 and the cited Lemma 8.1. The proofs I
  re-derived in §1 do not depend on anything in §§3–6.
- Theorems A–C and the numerics of §9 are untouched.
- The only inconsistencies are those of F1: the claim that the stacks are "not tails of τ-Leja sequences" in general
  (abstract, §1.4, Problem 10.1 paragraph, Remark 8.9(1) last sentences), and Problem 10.1 itself.
- `REVISIONS.md` Round 2 matches the text: lines, md5s (main.tex 21b8131491cc2c31c848bd32bcf31fcb, main.pdf
  c0b04691a399a0a8fd28b8a8db6e1c54), 860 lines, 20 pp.

## 5. Attribution, author line, names, build

- **Attribution.** Line 588, immediately after `\section{The separated Key Lemma fails in the plane}`, reads exactly "The
  proofs in this section were generated using Grok Bot using Grok Build." Present and in the right place.
- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 38). The PDF metadata has Author "Curated by
  Paata Ivanisvili" and empty Creator and Producer.
- **Names.** A case-insensitive search of `main.tex` for company, lab and product names finds only two lines:
  - line 588, the prescribed attribution above;
  - line 806 (Acknowledgments): "This work was done with Grok Bot and Cursor agents." This line names a company product. It is
    the repository-wide convention (96 of the 98 `paper/*/main.tex` contain it verbatim), it was already present in the FINAL
    version audited twice, and revision 2 did not touch it. I therefore record it as a note for the coordinator (N1), not as a
    required change of this round.
  - No other company, lab or product name occurs, including in the bibliography and metadata.
- **Build.** Run in /tmp with `export TZ=America/Los_Angeles`, three pdflatex passes: 20 pages, no warnings, no undefined
  references, no over- or underfull boxes. The text extracted from my PDF is identical to that of the committed `main.pdf`
  (103049 bytes each).

## 6. Literature checked

- **Chkifa, arXiv:1503.01731.**
  - v1, formula (2.4), and v2, formula (2.3), define e_k = exp(iπ Σ a_j 2^{−j}) for k = Σ a_j 2^j: the bit-reversal sequence, as
    the paper says (line 613).
  - v2, Theorem 2.2: "Let E be a Leja sequence on U initiated at e_0 ∈ ∂U. … For any k ≥ 1, |w_{E_k}(e_k)| =
    sup_{z∈∂U}|w_{E_k}(z)| = 2^{σ_1(k)}." With the maximum principle (sup over ∂U = sup over the closed disc) and the trivial
    case k = 0, this is exactly Lemma 8.1 for the bit-reversal sequence. The attribution is correct, and the paper also gives a
    complete proof, which I re-derived (§1).
  - The bibliography title ("… on the unit disc and on ℜ-Leja sequences") is the v2 title; v1 has "… and their projections
    ℜ-Leja sequences".
- **Calvi–Phung.** CP 2011 (J. Approx. Theory 163) was not accessible from this environment (publisher 403, no open copy). Their
  companion preprint "Lagrange interpolation at real projections of Leja sequences for the unit disk" (arXiv:1102.3629)
  points to "[4, Lemma 2]", with [4] = CP 2011, for explicit Leja sequences of the disc. This supports the "see also [CP, Ch13]"
  pointer. Nothing in §8 depends on CP 2011.
- **(H) and Hauke [Ha].** Not used in §8 except in the one sentence of F2.

## 7. Findings and required changes

**F1 (required; scope of Remark 8.9(1), Problem 10.1).**
- The non-tail property of the stacks is proved for τ-Leja sequences of 𝔻̄, and the proof works for every compact K ⊇ T.
  For other compact sets it is false (§3.2).
- Together with Theorem 8.7, this gives a negative answer to Problem 10.1 *as stated*, with A_τ, C_τ independent of K, for
  every τ < 1.
- Four places state the non-tail property, or its consequence, without the restriction: the abstract, §1.4, the end of
  Remark 8.9(1), and the paragraph after Problem 10.1.
- Changes: R1.1–R1.6. R1.4 makes the constants of Problem 10.1 depend on K (version (A) of §3.2). R1.6 records the
  construction as Remark 8.9(4).
- If the authors prefer not to add R1.6, they must instead delete "; for other compact sets the conclusion fails, see (4)"
  from the new text of R1.3, and the sentence "The constants must be allowed to depend on $K$: … no $A,C$ serve all $K$ at
  once." from the new text of R1.5. I recommend keeping R1.6: otherwise the reformulation of Problem 10.1 is unexplained.
- Version (B) of §3.2 (uniform constants, scale pair of Lemma 2.3) is an acceptable alternative to R1.4; O2 mentions it.

**F2 (required, minor; paragraph after Theorem 8.7).** The sentence "Under (H), a second construction … also shows that
CKL_sep(τ;A,C) fails for all τ, A and C" is stated without proof in a section of proofs. The claim is true: Lemma 8.4(b)
with b = 3, Proposition 7.8, and d(w) ≥ 4/(3N), because ‖jα‖ > 1/(3j) for the golden ratio (min_{j≥1} j‖jα‖ = 0.382 at
j = 1). Numerically, min N·d(w) = 2.81 for N ≤ 10^6 (`check_sudler_stack.py`). Change R2 adds the one-line justification.

**O1, O2 (optional).**
- O1 rewords the last sentence of Remark 7.10. "Compatible with CKL_sep(1;1,C)" can be read as suggesting that CKL_sep(1;1,C)
  might hold, which Theorem 8.7 now excludes.
- O2 records version (B) of Problem 10.1.

**N1 (note for the coordinator, not a required change).**
- The Acknowledgments line "This work was done with Grok Bot and Cursor agents." (line 806) names a company product.
- Literally, the rule "no names of companies, AI labs or their products" excludes it.
- However, it is the repository-wide convention (96 of 98 papers), it was in the FINAL version audited twice, and revision 2
  did not change it. The decision is left to the coordinator.

**Verification of the proposed text.**
- `code_audit4/apply_required_changes.py` asserts that every old string below occurs exactly once in `main.tex`
  (md5 21b8131491cc2c31c848bd32bcf31fcb).
- It applies the required changes (R) and the required plus optional changes (RO) to copies in `/tmp/audit4_revised/`.
- Both copies build with three pdflatex passes (TZ=America/Los_Angeles): 20 pages, no warnings, no undefined references.
- The rendered text of R1.4 and R1.6 was read in the PDF.
- `main.tex` itself was not modified; its md5 is unchanged after the run.
- The pairs below are generated by that script (`code_audit4/required_changes.md`) and copied here verbatim.

**R1.1** (required; abstract (line 44)).

Old:

```latex
With many circles, these configurations are not tails of $\tau$-Leja sequences, so polynomial growth on uniformly perfect subsets of the plane remains open; a proof must use more of the $\tau$-Leja property than separation.
```

New:

```latex
With many circles, these configurations are not tails of $\tau$-Leja sequences of the disc, and the quantity only bounds the Lagrange polynomials from above, so polynomial growth on uniformly perfect subsets of the plane remains open; a proof must use more of the $\tau$-Leja property than separation.
```

**R1.2** (required; §1.4, line 152).

Old:

```latex
For $3^{1-L}<\tau$ these configurations are not tails of $\tau$-Leja sequences (Remark~\ref{rem:fail-scope}), so Question~\ref{q:main} remains open for general regular compact sets,
```

New:

```latex
For $3^{1-L}<\tau$ these configurations are not tails of $\tau$-Leja sequences of $\Dbar$ (Remark~\ref{rem:fail-scope}), and Lemma~\ref{lem:R1} only bounds $|L_{k,n}|$ from above, so Question~\ref{q:main} remains open for general regular compact sets,
```

**R1.3** (required; Remark 8.9(1), line 739 (end of item (1); the last sentence of (1), "Question~\ref{q:main} and Problem~\ref{prob:disc} remain open.", is kept)).

Old:

```latex
Theorem~\ref{thm:fail} refutes the separated Key Lemma as a statement about all mutually separated configurations. It does not bear on a Key Lemma restricted to the configurations $(x_k,\dots,x_{n-1},x)$ generated by $\tau$-Leja sequences, which is all that Lemma~\ref{lem:R1} needs (Problem~\ref{prob:ckl}), nor on a Key Lemma that uses more of the $\tau$-Leja property than the separation of Lemma~\ref{lem:R2}.
```

New:

```latex
The argument uses only $\max_K|zP(z)|\ge\max_\T|P|$, so the same holds for $\tau$-Leja sequences of every compact set $K\supset\T$; for other compact sets the conclusion fails, see (4). Theorem~\ref{thm:fail} refutes the separated Key Lemma as a statement about all mutually separated configurations. It does not bear on a Key Lemma restricted to the configurations $(x_k,\dots,x_{n-1},x)$ generated by $\tau$-Leja sequences of a fixed compact set $K\supset\T$, which is all that Lemma~\ref{lem:R1} needs for such $K$ (Problem~\ref{prob:ckl}).
```

**R1.4** (required; Problem 10.1, line 782 (the rest of the statement is unchanged)).

Old:

```latex
Let $\tau\in(0,1]$. Are there $A_\tau,C_\tau$ such that $I_\tau(y)\le C_\tau(D/\Delta)^{A_\tau}$ for every regular compact $K\subset\C$, every $\tau$-Leja sequence
```

New:

```latex
Let $\tau\in(0,1]$ and let $K\subset\C$ be a regular compact set. Are there $A,C$, depending only on $\tau$ and $K$, such that $I_\tau(y)\le C(D/\Delta)^{A}$ for every $\tau$-Leja sequence
```

**R1.5** (required; paragraph after Problem 10.1, line 785 (the text before and after is unchanged)).

Old:

```latex
and the configurations used there are not of the above form once $3^{1-L}<\tau$ (Remark~\ref{rem:fail-scope}(1)). By the proof of Proposition~\ref{prop:ckl-P}, a positive answer would answer Question~\ref{q:main} affirmatively for every regular compact $K\subset\C$, and by
```

New:

```latex
and for $K=\Dbar$, or any compact $K\supset\T$, the configurations used there are not of the above form once $3^{1-L}<\tau$ (Remark~\ref{rem:fail-scope}(1)). The constants must be allowed to depend on $K$: for $\tau<1$ and all large $p$ these configurations are of the above form for suitable finite unions of discs, which depend on $L$ and $p$ (Remark~\ref{rem:fail-scope}(4)), so by Theorem~\ref{thm:fail} no $A,C$ serve all $K$ at once. By the proof of Proposition~\ref{prop:ckl-P}, a positive answer for $K$ would give the bound of Question~\ref{q:main} for $K$, with constants depending on $\tau$ and $K$, and in particular polynomial growth of $\Lambda_n$ if $K$ is uniformly perfect; by
```

**R1.6** (required; Remark 8.9, new item (4) after item (3), lines 743–744).

Old:

```latex
it does not bear on two circles or on a single analytic curve (Problems~\ref{prob:2c} and~\ref{prob:curve}).
\end{remark}
```

New:

```latex
it does not bear on two circles or on a single analytic curve (Problems~\ref{prob:2c} and~\ref{prob:curve}).

(4) \emph{Other compact sets.} The argument of (1) uses $\T\subset K$, and without it the conclusion fails. Let $L\ge2$, $p\ge1$, $N=2^p$ and $\tau<\prod_{j=1}^{L-2}(1-3^{-jN})$; for $L=2$ every $\tau<1$ is allowed. Choose $0<\eta<\eps_L<\dots<\eps_2<1$, put $a_m=r_m(1+\eps_m)$ for $2\le m\le L$, and let $K$ be the union of the closed discs of radius $\eta$ about $0$ and about the points $r_1v_t$, and of the closed discs $B_{m,t}$ with diameter $[r_mv_t,a_mv_t]$, $2\le m\le L$, $0\le t<N$. These discs are pairwise disjoint, so $K$ is regular. Consider the sequence $a_Lv_0,\dots,a_Lv_{N-1},a_{L-1}v_0,\dots,a_2v_{N-1},0,r_1v_0,\dots,r_1v_{N-1},\dots,r_Lv_0,\dots,r_Lv_{N-2}$ and $x=r_Lv_{N-1}$, so that $(x_k,\dots,x_{n-1},x)=Y_{L,3}(V_N)$ for $k=(L-1)N$. It is $\tau$-Leja in $K$ if $\eta\ll\eps_L$, and $\eps_{m'}\ll\eps_m$ and $\eps_m^2\ll\eps_{m'}$ for $m<m'$, with constants depending only on $N$ and $L$. Indeed, at the point $a_mv_t$ the polynomial in \eqref{eq:tauleja} is $\prod_{k>m}(z^N-a_k^N)\cdot a_m^t\omega_t(z/a_m)$. On the discs in $\{|z|\le a_m\}$, Lemma~\ref{lem:binary} bounds the second factor by its value at $a_mv_t$, and $z^N$ is within $o(1)$ of a non-negative number below $a_k^N$; the discs $B_{k,t}$, $k>m$, contribute $O(\eps_k)$. So the ratio in \eqref{eq:tauleja} is at least $\prod_{k>m}(1-3^{-N(k-m)})-o(1)$. At $0$ and on the circle of radius $r_1$ the ratio is $1-o(1)$, because apart from the factors controlled by Lemma~\ref{lem:binary} the polynomial depends only on $z^N$ and $|z|$. At $r_mv_j$, $m\ge2$, the value is of order $\eps_m$, because the node $a_mv_j$ is at distance $r_m\eps_m$. On an unused disc $B_{m,t}$ the point $r_mv_t$ is the point farthest from the node $a_mv_t$, the other factors vary by a factor $1+O(\eps_m)$ on it, and Lemma~\ref{lem:binary} compares the points $r_mv_t$. The used discs contribute $O(\eps_k^2+\eta)$, and the discs $B_{k,t}$, $k>m$, contribute $O(\eps_k)$. Hence, for $\tau<1$, every $L$ and all large $p$, the stack $Y_{L,3}(V_{2^p})$ is a tail $(x_k,\dots,x_{n-1},x)$ of a $\tau$-Leja sequence of a regular compact set that depends on $L$ and $p$. By Theorem~\ref{thm:fail}, the inequality of Definition~\ref{def:ckl} for such tails cannot hold with constants independent of $K$ (Problem~\ref{prob:ckl}).
\end{remark}
```

**R2** (required; paragraph after Theorem 8.7, line 718).

Old:

```latex
Under (H), a second construction, with blocks of golden-ratio rotations as in Proposition~\ref{prop:sudler} placed on concentric circles, also shows that $\mathrm{CKL}_{\rm sep}(\tau;A,C)$ fails for all $\tau$, $A$ and $C$.
```

New:

```latex
Under (H), a second construction, with blocks of golden-ratio rotations as in Proposition~\ref{prop:sudler} placed on concentric circles, also shows that $\mathrm{CKL}_{\rm sep}(\tau;A,C)$ fails for all $\tau$, $A$ and $C$: if $w$ is the configuration of Proposition~\ref{prop:sudler} with $\alpha=(\sqrt5-1)/2$ and $q=N=F_m$, then $I_1(w)\ge\rho^{-1/2}N^{\log\rho/(2\log\phi)}$ by Proposition~\ref{prop:unbounded}, and $d(w)\ge4/(3N)$, because the distance from $j\alpha$ to the nearest integer exceeds $1/(3j)$ for every integer $j\ge1$. So Lemma~\ref{lem:stack} with $b=3$ and $L>2A\log\phi/\log\rho$ applies as in the proof of Theorem~\ref{thm:fail}, with $m\to\infty$.
```

**O1** (optional; Remark 7.10, last sentence, line 585).

Old:

```latex
the computed growth is therefore compatible with $\mathrm{CKL}_{\rm sep}(1;1,C)$ for a suitable $C$.
```

New:

```latex
the computed growth is therefore compatible with the inequality of Definition~\ref{def:ckl} with $A=1$ for this family, although $\mathrm{CKL}_{\rm sep}(1;A,C)$ fails on $\Dbar$ for all $A$ and $C$ (Theorem~\ref{thm:fail}).
```

**O2** (optional; paragraph after Problem 10.1, line 785).

Old:

```latex
Proposition~\ref{prop:ckl-known} gives a positive answer for sets $K$ contained in a line or a circle.
```

New:

```latex
Proposition~\ref{prop:ckl-known} gives a positive answer for sets $K$ contained in a line or a circle. One may instead keep $A,C$ independent of $K$ and restrict to the scale pair $(D,\Delta)=(\diam(K),\tau\delta e^{-nG(\delta)})$, $\delta>0$, of Lemma~\ref{lem:R2}, which is all that the proof of Proposition~\ref{prop:ckl-P} uses; a positive answer to this version would answer Question~\ref{q:main} as stated. The sets of Remark~\ref{rem:fail-scope}(4) have very large $G(\delta)$, so they do not answer it.
```

## 8. Verdict

**PASS WITH MINOR REVISIONS.**

- **§8 is correct.**
  - Every proof was re-derived from the text alone (§1), including empty blocks, end blocks, the choice of the scale pair,
    and the requirement b ≥ 3; the b = 6/5 counterexample is reproduced exactly.
  - The key identities are reproduced (§2), exactly where feasible: I_1(V_q) = 2^{σ1(q−1)}, I_1(Y_{L,3}(V_{2^p})) =
    (2/3)^{L−1}2^{pL}, Δ = 3^{1−L}2^{−p} is a valid scale, and the canonical pair is as stated.
  - Theorems 8.7 and 8.8 and their constants are right.
- **The rest is in order.** Cross-references, numbering, the attribution sentence, the author line and the build are fine
  (§§4–5), and the literature attributions are accurate (§6).
- **Required changes: R1 (R1.1–R1.6) and R2**, with the exact old and new text in §7.
  - R1 is not cosmetic. As written, the paper states without restriction to 𝔻̄ that the stacks are not tails of τ-Leja
    sequences. It also poses Problem 10.1 in a form that Theorem 8.7, together with the construction of §3.2, answers
    negatively for every τ < 1.
  - The edits are local and do not affect any theorem. Without R1 the verdict would be FAIL.
  - R2 adds the missing one-line justification of the (H) sentence after Theorem 8.7.
- Question 1.1 (in both forms) and Problem 10.4 remain open (§3.3).
- Optional: O1 and O2. Note N1 for the coordinator (the Acknowledgments line).

## Round-3 confirmation (2026-12-21 00:32 PST)

**Verdict: CONFIRMED.** No required changes.

**Sources.**
- `main.tex` (md5 ed96ee32826670df42bff9e107350062, 860 lines), `main.pdf` (md5 9cc7b1ecb00855822dc58c752284d214,
  20 pp.) and `REVISIONS.md` "Round 3".
- The revision was compared with my saved copy of revision 2 (`/tmp/audit4_build/main.tex`, md5
  21b8131491cc2c31c848bd32bcf31fcb) using `diff`, without git.
- Changed lines: 44, 152, 584, 718, 735, 739, 782, 785, 788, 790 and 793, exactly as listed in `REVISIONS.md`. Nothing else
  changed.

**My applied items.**
- **R1.1 (l.44, merged with audit 3 R1).** Correct.
  - "of the closed disc" replaces my "of the disc", and "a proof along the lines of Andrievskii and Nazarov" is more precise
    than my "a proof".
  - Each clause is supported: the non-tail property for 𝔻̄ by Remark 8.9(1), and the upper bound by Lemma 2.2. The
    conclusion "remains open" already follows from the upper-bound clause.
- **R1.2 (l.152, audit 3 R2 text).** Correct.
  - Both of my points are present: Lemma 2.2 is only an upper bound for |L_{k,n}(x)|, and the stacks are not tails "of 𝔻̄",
    now with the precise pointer to Remark 8.9(1).
  - "Theorem 8.7 refutes only a sufficient condition" is accurate: CKL_sep on E gives the bound of Question 1.1 on every
    regular compact K ⊂ E (Proposition 7.2).
- **R1.3 (l.739, applied without the clause pointing to item (4)).** Correct; this is the fallback specified in §7 (F1).
  - The remark now claims the non-tail property only for 𝔻̄ and for compact K ⊃ T, and says nothing about other K.
  - Re-check for K ⊃ T: r_1|P(x_{k+1})| ≥ τ max_K|zP| ≥ τ max_T|zP| = τ max_T|P| ≥ τ|P(x_{k+1})| > 0. The last inequality
    uses only |x_{k+1}| = r_1 < 1 and the maximum principle, not K.
  - The new heading at l.735 (audit 3 R3(a)) is consistent with this.
- **R1.4 (l.782).** Applied verbatim. Correct.
- **R1.5 (l.785, applied without the sentence on K-dependence).** Correct; this is again the fallback of §7.
  - The proof of Proposition 7.2 applies the inequality only with (D, Δ) = (diam K, τδe^{−nG(δ)}). So a positive answer for
    K gives the bound of Question 1.1 for K, with constants depending on τ and K.
  - It also gives Λ_n = O(n^{1+A/β}) if K is uniformly perfect (Lemma 2.7).
  - The equivalence with the bound C(qD/Δ)^A (Proposition 7.3) holds for each fixed K.
- **R2 (l.718, my text plus audit 3's parenthesis).** Consistent and correct.
  - (n − jα)(n + jφ) = n² + (φ − α)nj − αφj² = n² + nj − j², because φ − α = αφ = 1. This integer is non-zero for j ≥ 1,
    since the roots (−1 ± √5)/2 of t² + t − 1 are irrational.
  - Since n ≤ jα + ½, we get 0 < n + jφ ≤ (α + φ)j + ½ = √5 j + ½ < 3j.
  - Hence ‖jα‖ = |n² + nj − j²|/(n + jφ) ≥ 1/(√5 j + ½) > 1/(3j). Audit 3's bound is the sharper intermediate step, and
    "exceeds 1/(3j)" is what is used afterwards. The two agree.
  - The block w of Proposition 7.5 with q = N is (0, e^{2πi(t−1)α})_{1≤t≤N}, exactly the format of l.640. So
    d(w) = min_{1≤j≤N−1} 2 sin(π‖jα‖) > 4/(3(N−1)) > 4/(3N), using sin x ≥ 2x/π as in l.696.
  - Lemma 8.4(a) with b = 3 gives D = 1 and Δ_Y ≥ 3^{1−L}·4/(3N), since 4/(3N) ≤ 2/3.
  - Lemma 8.4(b) with Proposition 7.8 gives I_1(Y) ≥ (2/3)^{L−1}ρ^{−L/2}N^{βL}, where β = log ρ/(2 log φ).
  - So I_τ(Y)/(C(D/Δ)^A) ≥ c_{L,A,C}N^{βL−A} → ∞ as m → ∞ when L > 2A log φ/log ρ, as stated.
  - Numerical check, in exact integer arithmetic for 1 ≤ j ≤ 10^6:
    - n² + nj − j² ≠ 0 throughout;
    - min j‖jα‖ = 0.381966, at j = 1;
    - ‖jα‖(√5 j + ½) ≥ 1, tending to 1 from above along j = F_k;
    - for N = F_m ≤ 832040, min N·d(w) = 3.728 ≥ 4/3.

**The other changes of revision 3.**
- **l.584 (audit 3 R6).** Correct. By Definition 7.1, "fails" without a set means "fails on ℂ", as in Theorem 8.7. This
  supersedes my O1.
- **l.788, 790 and 793 (audit 3 O3).** Wording only. The questions mean what the former imperatives meant. "A positive
  answer would give …" after Problem 10.2 is right, by Proposition 7.2 and the maximum principle.

**No new error, overclaim or inconsistency.**
- **Non-tail property.** Every statement of it is now restricted. No sentence asserts it for other compact sets:
  - abstract: "of the closed disc";
  - l.152: 𝔻̄;
  - Remark 8.9(1): 𝔻̄, and compact K ⊃ T;
  - l.785: K = 𝔻̄ or compact K ⊃ T;
  - Problem 10.4: 𝔻̄.
- **Problem 10.1.** The K-dependent version is consistent with the rest of the paper:
  - l.504: "a bound for these configurations would suffice";
  - l.798: "Problem 10.1 for K = 𝔻̄";
  - l.152;
  - Question 1.1, with uniform constants, which remains the target of CKL_sep through Proposition 7.2.
- **The construction of §3.2.** It uses a different compact set for each (L, p), so it does not refute the revised problem.
  Until R1.6 is added, the paper does not say why the constants depend on K. That is a matter of exposition, not an
  error.
- **Open questions.** Question 1.1 and Problem 10.4 are still correctly stated as open (abstract, l.152, Remark 8.9(1)).
- **Numbering and cross-references.** I compared `main.aux` with revision 2 label by label, and no number changed. The
  pointers in the merged texts resolve to the intended statements: Lemmas 2.2 and 2.3, Propositions 7.5 and 7.8, Lemma 8.4,
  Theorem 8.7, Remark 8.9(1), and Problems 10.1 and 10.4.
- **Build.** Three pdflatex passes in /tmp with TZ=America/Los_Angeles:
  - 0 warnings, no undefined references, no overfull or underfull boxes, 20 pp.;
  - the `pdftotext` output is identical to that of the committed `main.pdf`;
  - metadata: Author "Curated by Paata Ivanisvili", Creator and Producer empty;
  - the attribution sentence (l.588) and the author line are unchanged;
  - N1 (l.806) is unchanged by the coordinator's decision.

**R1.6 (deferred, pending a blind check).**
- Its absence is not a defect of revision 3: the paper now makes no claim about compact sets that do not contain T.
- If R1.6 is added, two pieces should be added with it, as in `code_audit4/required_changes.md`:
  - the clause "; for other compact sets the conclusion fails, see (4)" of R1.3;
  - the sentence "The constants must be allowed to depend on $K$: … no $A,C$ serve all $K$ at once." of R1.5.
- I will check that addendum when it is ready.

## Round 3.2 confirmation (2026-12-21 01:26 PST)

**Verdict: CONFIRMED.** No required changes. One optional clarification (O3) is given at the end.

**Sources.**
- Revision 3.2 as committed: `main.tex` md5 3f8c97797d026e515de1e3a17fba6508 (862 lines, commit 9a047993) and
  `main.pdf` md5 fb6edbec0ca595bb02ff20ea5f6fd877 (20 pp.).
- `REVISIONS.md`: "Round 3.1", "Round 3.2" and "Round 3.2, amendments".
- `blind_T1.md`, read now as permitted.
- The diffs were read from the git history (read-only): revision 3 (c787679b, md5 ed96ee32…), then 3.1 (d3516d14, md5
  1eb6ff5d…), then 3.2 (a81a9fe1, md5 8a3701a7…), then the amended 3.2 (9a047993).

**Nothing else changed.**
- **3 → 3.1.** One phrase at l.785: "the answer is negative:" became "the answer is negative for $K=\Dbar$:". This is
  correct and more precise, because the unrestricted inequality holds on lines and circles (Proposition 7.4).
- **3.1 → 3.2 (amended).** Hunks only at l.739, l.744–745 (a blank line and the new item (4)) and l.787. The amendment
  itself (a81a9fe1 → 9a047993) touches only l.739 and l.745.
- **Comparison with my texts.** I compared each insertion token by token with the new texts of §7, imported from
  `code_audit4/apply_required_changes.py`. The only differences are deviations 1–5:
  - item (4): "fails" became "can fail"; "\eps_2<1" became "\eps_2\ll1"; "$N$ and $L$" became "$N$, $L$ and $\tau$";
    "$L$ and $p$" became "$L$, $p$ and $\tau$"; and there are 12 replacements of k by ℓ. Only level indices changed; the
    k of "(x_k,…,x_{n−1},x)" and of "k=(L−1)N" is kept;
  - l.739: the clause of R1.3, with "can fail";
  - l.787: the sentence of R1.5, with "$L$, $p$ and $\tau$"; the first sentence of O2 verbatim; and a replaced last
    sentence of O2.
- **Numbering.** I compared `main.aux` with revision 2 label by label, and no number changed. In §§8–10, ℓ occurs only in
  item (4).

**Rendered text and build.**
- I read pp. 17–19 of the committed PDF with `pdftotext`:
  - Remark 8.9(1), p. 17, ends "… every compact set K ⊃ T; for other compact sets the conclusion can fail, see (4).";
  - item (4) is on p. 18, after item (3);
  - in the paragraph after Problem 10.1 (p. 19), the R1.5 sentence follows "(Remark 8.9(1))", and O2 follows "… a line or
    a circle.".
- All of this reads correctly, and the references resolve: Remark 8.9(4), Lemma 2.3, Theorem 8.7, Proposition 7.2 and
  Question 1.1.
- Build in /tmp (TZ=America/Los_Angeles, three passes):
  - 0 warnings, no undefined references, no overfull or underfull boxes, 20 pp.;
  - `pdftotext` output identical to that of the committed `main.pdf`;
  - Author "Curated by Paata Ivanisvili", Creator and Producer empty.

**Deviations (all correct and justified).**
1. **τ-dependence.** The constants now depend "only on N, L and τ", and K "depends on L, p and τ", also in the R1.5
   sentence. This is necessary, and my texts were wrong here.
   - The shadow step gives a ratio of at least ∏_{ℓ>m}(1 − 3^{−N(ℓ−m)}) − o(1) ≥ T − o(1). The o(1) must be below T − τ,
     so the smallness depends on τ; blind T1 uses ϑ ≤ (1 − τ/T)/(12LN).
   - No single K serves all τ < T. For fixed parameters, the ratio at a_2v_0 (L ≥ 3), or at 0 (L = 2), is strictly
     below T (blind §2.9).
   - In Problem 10.1, τ is fixed before K, so a τ-dependent K is harmless for the R1.5 sentence.
2. **The L = 2 gap ("ε_2 ≪ 1").** Necessary; my text had this gap. For L ≥ 3, the conditions ε_2² ≪ ε_3 < ε_2 force
   ε_2 ≪ 1, but for L = 2 nothing did. My own numerics used ε_2 = δ ≪ 1, so they did not detect it.
   - Independent check: numpy in /tmp, η = 10^{−9}, 20000 points per boundary circle. The minimal ratio in (1.1) is
     always at the last point on the circle of radius r_1:

     | N | ε_2 | minimal ratio |
     |---|---|---|
     | 2 | 0.5 | 0.2375 |
     | 2 | 0.1 | 0.8721 |
     | 2 | 10^{−3} | 1 − O(10^{−9}) |
     | 4 | 0.2 | 0.0558 |
     | 4 | 10^{−4} | 1 − O(10^{−9}) |

   - For N = 2 and ε_2 = 0.5 the maximum is on B_{2,1}: |P| ≈ 2.0 near −1.25 + 0.25i, against 0.475 at −1/3.
   - Disjointness also fails without the fix. For N ≥ 3, the closed discs B_{m,t}, 0 ≤ t < N, are pairwise disjoint if and
     only if ε_m < 2 sin(π/N)/(1 − sin(π/N)): the centres are 2r_m(1 + ε_m/2) sin(π/N) apart and the radii are r_mε_m/2.
     The bound is 4.83, 1.24, 0.485 and 0.217 for N = 4, 8, 16 and 32, so "ε_2 < 1" does not give disjointness for N ≥ 16.
   - The reviser's table is reproduced exactly.
3. **"can fail".** Correct. Item (1) proves the conclusion for K ⊃ T, and (4) shows that it fails for some other K;
   "fails" would claim this for every K ⊅ T.
4. **k → ℓ.** Correct and consistent: 12 replacements, all of them level indices. ℓ is new in §§8–10, so it clashes with
   nothing. j keeps two local meanings in (4), the index of the threshold product and the position index; both are bound
   locally and read unambiguously.
5. **O2, last sentence.** Correct.
   - Lemma 2.3 gives |x_i − x_j| ≥ τδe^{−nG(δ)} for all 0 ≤ i < j ≤ n − 1. Both x_0 = a_Lv_0 and r_Lv_0 are nodes (N ≥ 2),
     at distance a_L − r_L = ε_L because r_L = 1. So Δ_δ ≤ ε_L for every δ > 0.
   - diam K ≥ 2a_L > 2, and I_τ(Y_{L,3}(V_N)) is a fixed finite number: Y depends on neither η nor the ε_m. So
     I_τ(Y) ≤ τ^{−1}diam(K)/Δ_δ for every δ once τε_L I_τ(Y) ≤ 2.
   - That is achievable within the family of (4): take ϑ → 0 in blind T1's parameters.
   - The sentence is limited to the tail Y_{L,3}(V_N), which is what blind T1 §4 checked. It shows that these examples do
     not refute the K-uniform scale-pair version, and claims nothing more. This agrees with version (B) in §3.2.

**The inserted text as a whole.**
- Item (4) with the deviations states satisfiable conditions:
  - η ≪ ε_L; ε_{m′} ≪ ε_m and ε_m² ≪ ε_{m′} for m < m′; ε_2 ≪ 1;
  - constants depending on N, L and τ.
- Blind T1's family satisfies all of them: ε_m² = ϑ^{2L−4+2m} ≪ ϑ^{L−2+m′} = ε_{m′}, since L − 2 + 2m > m′. The conditions
  make the discs disjoint and are exactly those used in the case analysis.
- The threshold T = ∏_{j=1}^{L−2}(1 − 3^{−jN}) is the case m = 2 of the shadow bound. It is sharp for the family (blind
  §2.9), consistent with my round-2 table, where the minimal ratios sat just below T.
- The last two sentences of (4) and the R1.5 sentence are qualified by τ < 1. The case τ = 1 is untouched (blind T3), and
  no inserted sentence claims otherwise.
- Remark 8.9(1) for K ⊃ T, the K-dependent Problem 10.1, the abstract and §1.4 are unchanged and consistent with (4).

**Optional (O3, not required).**
- The sketch in (4) does not say why the discs B_{ℓ,t} are harmless at the point 0 and on the circle of radius r_1, which is
  exactly where the L = 2 gap showed up.
- Each such disc contains one node a_ℓv_t, within r_ℓε_ℓ of all its points, and the other factors are bounded in terms of N
  and L. So it contributes O(ε_ℓ).
- The old string below occurs once in `main.tex`, and a /tmp copy with the change builds cleanly (20 pp., 0 warnings).

Old:

```latex
At $0$ and on the circle of radius $r_1$ the ratio is $1-o(1)$, because apart from the factors controlled by Lemma~\ref{lem:binary} the polynomial depends only on $z^N$ and $|z|$.
```

New:

```latex
At $0$ and on the circle of radius $r_1$ the ratio is $1-o(1)$, because apart from the factors controlled by Lemma~\ref{lem:binary} the polynomial depends only on $z^N$ and $|z|$, and the discs $B_{\ell,t}$ contribute $O(\eps_\ell)$.
```

## Round 3.3 check (2026-12-21 01:39 PST)

**Verdict: CONFIRMED.**

- **The change.** Revision 3.3 (commit a40d4b95) has `main.tex` md5 bfd8307bad74b214a8550e586f0183d9 and `main.pdf`
  md5 bbb21ad829e37d8df48e588fb9d50d74 (20 pp.). The read-only `git diff 9a047993 a40d4b95 --
  paper/leja-complex/main.tex` shows a single hunk at l.787, and the word diff is exactly the stated change: "The" became
  "For $\tau<1$ the", and "$\tau<1$ and" was removed after "for". The committed `main.tex` equals the working copy.
- **Correctness.** The new sentence is correct, and it is the precise form of the claim:
  - for each τ < 1 and each L, the threshold ∏_{j=1}^{L−2}(1 − 3^{−jN}) exceeds τ for all large p, so Remark 8.9(4) applies;
  - with Theorem 8.7, this excludes K-independent constants;
  - for τ = 1 the sequences of (4) are never 1-Leja (blind T1 §2.9: at a_2v_0 if L ≥ 3, at 0 if L = 2), so nothing is
    claimed there, and τ = 1 stays open.
- **Consistency.** This removes the residual ambiguity I had accepted in round 3.2, where the qualifier τ < 1 sat only
  inside the justification. The sentence agrees with:
  - Remark 8.9(4) ("Hence, for τ < 1, …"; "constants independent of K");
  - Problem 10.1, which still allows A and C to depend on τ and K for every τ ∈ (0,1]: a weaker question, not a claim;
  - O2, whose examples satisfy the scale-pair version, so it is unaffected;
  - Problem 10.4, which concerns 𝔻̄ and is unaffected.
- **Build.** Rebuilt in /tmp (TZ=America/Los_Angeles, three passes): 0 warnings, no undefined references, no overfull or
  underfull boxes, 20 pp.
  - The `pdftotext` output is identical to that of the committed `main.pdf`.
  - Against my revision-3.2 build, the PDF text differs only in these words.
  - No label number changed, and the metadata is unchanged.
- **O3.** It remains optional, and not applying it does not affect the verdict.
