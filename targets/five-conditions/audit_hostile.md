# five-conditions — hostile audit with literature duty (P011-Q2)

Role: hostile auditor (with literature check). Date 2026-12-06.
Version audited: `constructor_A.md` at commit 69b38ba (md5 ff3f7960…; §1–§6: Lemmas 1.1, 1.2, 3.1, 5.1, 5.2, Corollaries 1.3,
1.4, 4.2, 5.3, Remark 1.5, Theorem 2.1, Proposition 4.1, §5.4–5.7, §6 table) with `code_A/*.py`, and `NOTE.md` at the same commit.
`constructor_B.md`, `AUDIT.md`, `blind_reconstruction.md` were not read.
Scratch code (outside the repository, evidence only): `/tmp/audit_fc/` — `brute.py` (exact brute force over the full dyadic tree,
T_0 integrals cell by cell, both readings), `spine.py` (exact evaluator for weights constant on rings), `spine_full.py` (three forms of
the T_0 testing conditions), `n1_check.py`, `n1_cross.py`, `prop41_glue.py`, `forms_check.py`, `pub_remark.py`, `lemmas_num.py`,
`ident_check.py`, `spine_opt.py`, `spine_opt2.py`, `lit/`.
Conventions as in `constructor_A.md` (R_k = [2^{-k-1},2^{-k}), J_k = [0,2^{-k}), a_I = ⟨v⟩_I, b_I = ⟨w⟩_I, p_I, q_I, f_I, g_I, X(I)).
Two readings of the sums are checked throughout: "⊆" (I ⊆ J) and "⊊" (I ⊊ J).

## 0. Verdicts

| claim (constructor's tag) | verdict | novelty |
|---|---|---|
| Thm 2.1, (N1): (1.2)+(1.3)+(T0-1)+(T0-2) ⇏ (1.1), v = w = W [proved] | **VALID** | **NEW AS FAR AS WE CAN TELL** |
| Lemma 3.1, gluing [proved] | **VALID** | routine technique |
| Prop 4.1 + Cor 4.2 [proved] | **VALID WITH FIXES** (F1, cosmetic) | **NEW AS FAR AS WE CAN TELL** |
| §6: 8 of 32 fail-sets realised, union closure [proved] | **VALID** | **NEW AS FAR AS WE CAN TELL** |
| Lemma 1.1 [proved] | **VALID** | elementary |
| Lemma 1.2, (1.2.1), Cor 1.3, Cor 1.4 [proved] | **VALID** | routine Bellman bookkeeping |
| Remark 1.5 [conditional on FKP/Buckley] | **VALID**, the tag can be dropped (F4, proof in §3.3) | KNOWN (Fefferman–Kenig–Pipher 1991, Buckley 1993) |
| Lemma 5.1 [proved] | **VALID** | new as far as we can tell (simple) |
| Lemma 5.2 [conditional on P011 Lemma 3.3] | **VALID**, can be made unconditional (F2): Lemma 3.3 (α = 1) is true with C(1) ≤ 12√2, but P011's proof has a gap, repaired in §3.5 | new as far as we can tell (simple) |
| Cor 5.3 | **VALID** (unconditional once F2 is accepted) | — |
| §5.4 identities [proved]; consequences [heuristic] | **VALID**; heuristic correctly tagged | — |
| §5.5(a) exact spines, v-spines [proved for the degenerate limit] | **VALID WITH FIXES** (F3: say what "exact spine" means at finite depth; admissibility caveat) | — |
| §5.5(b) formulas [proved], impossibility [heuristic] | formulas **VALID** (checked numerically) | — |
| §5.6 numerics, §5.7 (M2), (M3), (M3') | numerics evidence only; reformulations **VALID** (sufficiency direction) | — |
| (N2), (N3) [OPEN] | agree: **OPEN**; not settled in the literature (§6) | — |

Additional findings (no change to the constructor's conclusions):
- **(A) Three readings of the T_0 testing conditions.** The NOTE uses the "relaxed" form (sum over I ⊆ J). The journal version states
  Conditions 1, 2 in the local full-operator form ∫_I |T_0(wχ_I)|² v ≤ C ∫_I w (and its adjoint), with the relaxed form as Condition 1';
  Sawyer's original form integrates over ℝ. All of A's examples hold in all three forms (§1.4, §2.3).
- **(B) The journal remark is false as stated.** The concluding remark of the journal version says: "if either weight w or weight v
  satisfy the A_∞ condition, then only (1) is enough for two-weight boundedness". Prop 4.1's blocks refute it: v is uniformly in
  dyadic A_3, (1.1) holds with constant 1, and (1.2) is unbounded (§5).
- **(C) Proof gap in P011 Lemma 3.3 (α = 1).** The domain {xy ≤ 1} is not convex, and the Bellman function is claimed concave
  where it is not. The statement survives; a corrected proof with C(1) ≤ 12√2 is in §3.5.

## 1. (N1) — Theorem 2.1

### 1.1 Line-by-line check
(a) ⟨W⟩_{J_k} = k+2, and ⟨W⟩_{[0,2^m)} = 2 for m ≥ 1. The jumps are Δ_{J_k}W = 2 and Δ_{[0,2^m)}W = 0. Every other dyadic I lies in
(−∞,0), in [1,∞) or in one R_k, so Δ_I W = 0. No dyadic interval has 0 in its interior. The only dyadic intervals with 1 in their
interior are [0,2^m), m ≥ 1: if [j2^m,(j+1)2^m) ∋ 1 with m ≥ 1, then j = 0. So the intervals "straddling 0 or 1" are covered by the
case J = [0,2^m). (b), (c), (d) are correct: Σ_{j≥1} j³2^{-j} = 26, n+1+i ≤ (n+2)(i+1), and 416/(n+2)² ≤ 104. Remark (i) (strict
reading) is correct.

### 1.2 Exact closed forms (auditor's derivation; H_n = harmonic numbers)
- (1.1): ⟨W⟩_{J_n}² = (n+2)²; it is 4 on [0,2^m) and on every J outside (0,1), and (k+1)² on subintervals of R_k.
- (1.2) = (1.3): at J_n the value is 8(n+3)/(n+2) for ⊆ and 4(n+4)/(n+2) for ⊊; at [0,2^m), m ≥ 1, it is 12·2^{-m} in both readings.
- (T0-1) = (T0-2), relaxed form, ⊆: at J_n the value is (2^n/(n+2)) Σ_{m≥n} 2^{-m-1}(m+1)·16(H_{m+2} − H_{n+1})².
  At J_0 this equals 96 ln 2 − 48 = 18.5421293337547… (checked to 25 digits); at [0,2^m) it is 2^{-m}(96 ln 2 − 48).
  For ⊊ the maximum is at J = [0,2): 48 ln 2 − 24 = 9.2710646668…

| reading | (1.1) | best (1.2) = (1.3) | best (T0-1) = (T0-2), relaxed | local form | global form |
|---|---|---|---|---|---|
| ⊆ | ∞ | 12, at J_0 (A's 12 is sharp) | 96 ln 2 − 48 ≈ 18.542, at J_0 (A's 104 valid, loose) | ≈ 18.9728 (J_1) | ≈ 19.7228 (J_1) |
| ⊊ | ∞ | 8, at J_0 | 48 ln 2 − 24 ≈ 9.271, at [0,2) | n/a | n/a |

### 1.3 Exact numerics
- Rational brute force over every dyadic J ⊆ [−8,0) ∪ [0,8), with W truncated at depth 11 (cells of length 2^{-11}), agrees exactly
  with the spine evaluator. Every J other than [0,2^m) has all four sums equal to 0.
- Spine evaluator at depths 10, 20, 30, in exact rationals. The truncation sets W = N+2 on J_N, which keeps ⟨W⟩_{J_k} = k+2 for k ≤ N;
  the truncated values increase to the limits. At depth 30: (1.2) → 12 and (T0-1) = 18.542129, against the limit 18.5421293.
  This reproduces `code_A/check_examples.py` (depth 10: 18.4754).

### 1.4 Robustness under the local and global forms
On J_n, T_0(Wχ_{J_n}) = F_n + A_n, where F_n is the relaxed function and A_n = 4(n+2)Σ_{k<n} 2^{k−n}/(k+2)² is the ancestor part,
constant on J_n. Exactly, max_n A_n = 17/9 (attained at n = 2), and A_n → 0. By Minkowski in L²(W dx/W(J_n)), the local value is at
most (√(96 ln 2 − 48) + 17/9)² ≤ 38.4. The global form adds (1/W(J_n))∫_{[0,1)∖J_n} T²W, which is at most 3.66 (exact maximum, at
n = 4) and tends to 0; nothing is added outside [0,1). For J inside a ring R_m the local value is at most
(m+1)²2^{-2m-2}(Σ_{k≤m}c_k2^k)² ≤ 1.18, and the global value is at most 4.07 (exact maxima over m). For J = [0,2^m) all forms equal
2^{-m}(96 ln 2 − 48). So (T0-1) and (T0-2) hold in all three forms, with constant ≤ 43 (numerically 19.73). **N1 is robust.**

## 2. Gluing lemma, Proposition 4.1, fail-sets

### 2.1 Lemma 3.1
The proof is correct. The lemma also holds verbatim for the local and global T_0 forms: every interval with α_I ≠ 0 lies inside one
block, all intervals with |I| ≥ 2 have α_I = 0, and for J ⊇ blocks, T_0(wχ_J) = Σ_{B⊆J} T_0^{(B)}(wχ_B) is supported in J.
Exact brute-force check: 4 different blocks on [0,8), cells of length 2^{-7}, every dyadic J. The glued sups equal the maximum over
the blocks: (16, 13.5569, 13.5569, 27.2467, 27.2467) for ⊆ and (16, 10.7791, 10.7791, 20.5032, 20.5032) for ⊊. Every J with |J| ≥ 2
obeys each condition with the blocks' constant.

### 2.2 Proposition 4.1
I re-derived every formula: averages, jumps, products, (1.2) at J_n, (1.3) ≤ 8/3, (T0-2) ≤ 16, and the diagonal of (T0-1).
Exact checks were run for η = 1/L, L ∈ {4,8,12,16,24,32,48,64}, plus a sweep over L ∈ {1,2,3,5,8,13} and η ∈ [1/1000, 1/2]:
- (1.1) = 1 exactly; max (1.3) = 1.3322 (the claim is 8/3); max (T0-2) = 15.9508 (the claim is 16).
- (1.2)(J_0) equals the closed form 8(1−η)²(1−(1−η/2)^L)/η exactly: 7.4487, 19.7607, 44.8076, 95.1051, 195.8002 at L = 4, 8, 16,
  32, 64.
- (T0-1)(J_0) = 11.80, 44.41, 117.44, 267.26, 568.80 at L = 4, 8, 16, 32, 64, and 1172.85 at L = 128 (≈ 9.2 L).

**F1 (cosmetic).** In the (T0-1) display, Σ_{m<L}(1−η/2)^m = 2(1−(1−η/2)^L)/η, so the diagonal equals
16(1−η)⁴(3−2η)(2−η)^{-3}(1−(1−η/2)^L)/η. The stated bound, with 8 in place of 16, is half of it: still true, only weaker.
Correct "≥ 0.3 L" to "≥ 0.6 L", or leave it. Nothing depends on this.

### 2.3 Robustness of Proposition 4.1 under the local and global forms
On J_n, c_k = |p_kq_k| = 4(1−η)²/(2−η) ≤ 2, so the ancestor part of T_0(vχ_{J_n}) is a_nΣ_{k<n}c_k2^{k−n} ≤ 2a_n. Then
T_0(vχ_{J_n}) ≤ 6a_n on J_n and the local (T0-2) value is ≤ 36 a_nb_n = 36. On R_m with m < n, T ≤ 4a_n2^{m−n}, which adds ≤ 8η ≤ 4
to the global value. For J inside a ring or inside J_L, the local value is ≤ |J|²⟨v⟩_J⟨w⟩_J(Σ_{k≤m}c_k2^k)² ≤ 4 and the global value
is < 10. So (T0-2) holds with constant 36 (local) and 40 (global). Numerics at L = 128: 35.18 (local) and 35.20 (global).
(T0-1) fails a fortiori, since relaxed ≤ local ≤ global.

### 2.4 The 8 fail-sets
Exact constants (1.1, 1.2, 1.3, T0-1, T0-2), ⊆ reading, for the three normalized families at L = 8, 16, 32, 64:
- {1.1}, from W_L/2: (25, 2.96, 2.96, 4.57, 4.57) at L = 8; (1089, 3.00, 3.00, 4.64, 4.64) at L = 64.
- {1.2, T0-1}, from Prop 4.1: (1, 19.76, 1.19, 44.41, 10.82) at L = 8; (1, 195.80, 1.32, 568.80, 15.30) at L = 64.
- {1.3, T0-2}: the mirror of the previous family.

Union closure follows from Lemma 3.1, so ∅ (v = w = 1) and the 7 nonempty unions in §6 are realised. Under ⊊ the failing sums stay
unbounded; for example, strict (1.2) at J_0 ≥ (1 − η/2)·(1.2)(J_1). **Each of the 8 patterns is realised. The claim is correct.**

## 3. Necessary features

### 3.1 Lemma 1.1
Correct. The identity was verified exactly (rationals) on 6 random pairs at depth 4, for every J.

### 3.2 Lemma 1.2, (1.2.1), Cor 1.3, Cor 1.4
Correct. (1.2.1) was verified exactly, for every J, on the same random pairs with random Q. Cor 1.3 uses 0 ≤ B ≤ 4Qb at every node
below J, which needs (1.1) with constant Q on all I ⊆ J; this holds.

### 3.3 Remark 1.5 — the needed direction of FKP/Buckley, unconditionally
For f(t) = t log t, one has (f(b+t) + f(b−t))/2 − f(b) ≥ t²/(4b) for |t| ≤ b. With t = |Δ_I w|/2 this gives q_I²b_I/16. Telescoping
and Jensen give Σ_{I⊆J} q_I²b_I|I| ≤ 16∫_J w log(w/⟨w⟩_J).

The dyadic maximal function satisfies |{M_J w > λ}| ≥ w({w > λ})/(2λ) for λ ≥ ⟨w⟩_J (maximal intervals have ⟨w⟩ ≤ 2λ). Hence
∫_J M_J w ≥ w(J) + ½∫_J w log⁺(w/⟨w⟩_J). So the dyadic Fujii–Wilson condition ∫_J M_J(wχ_J) ≤ [w] w(J) gives
Σ_{I⊆J} q_I²b_I|I| ≤ 32([w] − 1) w(J).

Every standard dyadic A_∞ class (∪_p A_p^d, Hruščev, Fujii–Wilson) lies in Fujii–Wilson's, and no doubling is needed. **F4:** replace
"[conditional on …]" by this proof. The same argument covers P011's citation of [FKP] at TeX l. 772.

### 3.4 Lemma 5.1
Correct (algebra re-derived). On 300 random pairs at depths 3–8, max (1.2)/[4Q(1+√K)²] = 0.16.

### 3.5 P011 Lemma 3.3 (α = 1): exact hypotheses, the gap, and a complete proof
**Statement** (TeX l. 863–877, normalized). If ⟨v⟩_I⟨w⟩_I ≤ 1 for all I, then X(J)/|J| ≤ C√(⟨v⟩_J⟨w⟩_J) for all J. The proof uses
(1.1) only on subintervals of J. After rescaling: if a_Ib_I ≤ Q for all I ⊆ J, then X(J) ≤ C√Q·√(a_Jb_J)|J|. This is the form used in
Lemma 5.2.

**Defects of the proof** (TeX l. 1139–1220, B = (xy)^{1/2} − (xy)/4 on D = {x, y ≥ 0, xy ≤ 1}):
- (i) "b is concave, because B is concave in {x ≥ 0, y ≥ 0}" is false. The Hessian form is
  H(ξ,η) = −¼√(xy)(ξ/x − η/y)² − ξη/2, and at (3,3) in direction (1,−1) it equals 1/6 > 0. B is concave on D, but
- (ii) D is not convex, and the segment between admissible children leaves D. Example: P = (1,1), P_± = (1 ± 0.9, 1 ∓ 0.5). Both
  children are in D (products 0.95 and 0.15), yet the product reaches 1.089 on the segment. In the degenerate limit
  P_± = (1,1) ± (1, −½) it reaches 9/8.
- (iii) Sign slip at l. 1204–1210: the decomposition must read −(1−ρ)(ξ/x − η/y)² − (ρ − r)((ξ/x)² + (η/y)²). The "+" version is
  not an identity. The bound still needs ρ = √(xy) ≤ 1, which fails off D.
- (iv) b(0) − (b(1) + b(−1))/2 = −½∫_{−1}^{1}(1−|t|)b''(t)dt; the factor ½ is missing.
- (v) The Hessian bound is proved only for t ∈ [−½, ½]; the rest of the segment relies on (i).

The α ∈ (½, 1) case has the same gap; it is not used here.

**Complete proof (α = 1).**
1. Let P, P_± ∈ D with P = (P_+ + P_−)/2 and h = (ξ, η) = (P_+ − P_−)/2. The quadratic g(τ) = (x+τξ)(y+τη) has g(0), g(±1) ≤ 1
   and g(∓1) ≥ 0. Lagrange interpolation at τ ∈ {−1, 0, 1} then gives g(τ) ≤ 1 + |τ|/2 − τ²/2 ≤ 9/8 on [−1, 1]. So the segment lies in
   {xy ≤ 9/8}, and 9/8 is sharp.
2. Take B_c = √(xy) − c·xy with c = √2/6. Then −H_{B_c}(h) = ¼(xy)^{−1/2}(ξ√(y/x) − η√(x/y))² + 2cξη. For ξη ≥ 0 drop the square;
   for ξη < 0 use (…)² ≥ 4|ξη|. This gives −H ≥ min(2c, (xy)^{−1/2} − 2c)|ξη| ≥ min(2c, 2√2/3 − 2c)|ξη| = (√2/3)|ξη| on the whole
   segment.
3. Hence B_c(P) − ½(B_c(P_+) + B_c(P_−)) ≥ (√2/6)|ξη| = (√2/24)|Δv||Δw|.
4. On D, 0 ≤ B_c ≤ √(xy), because √(xy) ≤ 1 < 1/c. Summing over generations gives X(J) ≤ 12√2·√(a_Jb_J)|J|.

So **C(1) ≤ 12√2**. With the paper's c = ¼ the same argument gives 8/(2√2/3 − ½) ≈ 18.07.

Numerics:
- Two-point inequality: over 4·10⁶ random admissible triples, min of LHS/((√2/6)|ξη|) = 1.0000.
- Lemma 3.3 ratio X(J)/(|J|√(Q_J a_Jb_J)): ≤ 7.15 on random pairs. Adversarial L-BFGS search at depths 3, 5, 7 finds 7, 7.75,
  7.9375, which suggests the sharp constant is 8 (not needed).

### 3.6 Lemma 5.2 and Cor 5.3
Lemma 5.2 is correct, and unconditional with C(1) = 12√2: (T0-1) ≤ 24√2·√(Q C_12 K). With Lemma 5.1 this becomes
(T0-1) ≤ 48√2·Q√K(1+√K). On random pairs, max ratio to the bound = 0.18. **F2:** retag Lemma 5.2 and the second bullet of Cor 5.3 as
[proved via §3.5 of audit_hostile.md], pending the blind reconstruction that ROLES.md requires.

Note for Cor 5.3: the proof of P011 Thm 3.1 (TeX l. 772–815) uses only v ∈ A_∞ and (1.2). It does not use (1.1) or (1.3). So
"(N3) needs v ∉ A_∞ and w ∉ A_∞" is correct.

### 3.7 §5.4 and §5.5
- 5.4: E_0[s_child] = s(1 + pq/4), E_w[s_child] = s(1 + q²/4 + pq/2), and the Lebesgue identity were re-derived; correct.
- 5.5(a): re-derived (1.2)(J_n) = 4Σ_{k≥n} s_k, (T0-1) ≤ 16·(1.2), (1.2) ≤ 8Q + 12·(T0-1) (via the set G and telescoping), and, for
  v-spines, (T0-1) ≤ 256Q; all correct. **F3:** an exact spine of infinite depth has w(J_k) = w(J_n) for all k ≥ n, i.e. a point
  mass at 0 (or w ≡ 0). The statements should be phrased for finite depth L: w = 0 on R_0, …, R_{L−1}, mass b_L on J_L, constants
  uniform in L. Such w vanishes on a set of positive measure, so these configurations are admissible only if weights may vanish
  (they are limits of admissible ones). The sentence "on spines (1.2) and (T0-1) fail or hold together" (§4 and the end of 5.5(a))
  is proved only for this degenerate class; for genuine spines it is heuristic, as tagged.
- Hostile test of that heuristic: an optimizer over genuine spines (jump ratios p_k, q_k ∈ (−2,2), all five constants exact, smooth
  soft-max objective, warm starts, 6–8 starts per depth) finds:

  | L | 8 | 16 | 32 | 64 |
  |---|---|---|---|---|
  | (1.2) / max(others), (N2)-type | 4.24 | 4.95 | 5.48 | 5.61 |
  | (T0-1) / max(others), (N3)-type | 2.42 | 3.52 | 3.56 | 3.56 |

  Both saturate, consistent with the heuristic. This is evidence only.
- 5.5(b): the formulas for (1.2)(J) and max_{|J|=2^{-n}} s_J were checked against brute force on 20 random Riesz products at depth 8
  (max relative error 2·10⁻¹⁵).

### 3.8 §5.7 and §6
(M2) ⇒ (N2) via Cor 1.3 and Lemma 3.1, and (M3) ⇒ (N3) via Lemma 1.1 and Lemma 3.1: correct. "With normalized blocks, independence
and strong independence are equivalent" (given (M2), (M3) and mirrors): correct, since every subset is a union of singletons.

## 4. Which reading of the T_0 testing conditions

For a positive dyadic operator the pairs {relaxed (T0-1), (T0-2)}, {local}, {global} are equivalent: each is equivalent to the
boundedness of T_0 (the journal's dyadic Sawyer theorem, with relaxed conditions sufficient). But the independence question concerns
single conditions, and a single relaxed condition is weaker than its local or global version. This matters for the fail-sets in which
exactly one of (T0-1), (T0-2) fails, and for (N3). A's examples were checked individually (§1.4, §2.3) and are robust. **NOTE should
record which form is meant.** I suggest keeping the relaxed form and adding the remark that all proven patterns hold in all three
forms.

## 5. Side finding: the journal's A_∞ remark

Journal version, concluding remarks: "We do not know whether these five conditions are independent. We strongly believe they are.
However if either weight w or weight v satisfy the A_∞ condition, then only (1) is enough for two-weight boundedness! The same is true
if the weights are mutually A_∞. These facts are well-known to experts. The reader can find the proofs in [NTV1]." Here [NTV1] is the
1997 preprint, i.e. P011.

The first claim is false:
- In Prop 4.1 (η = 1/L), v is comparable to max(x, 2^{-L}) on [0,1) with absolute constants. Its dyadic A_3 constant is 1.82, 1.91,
  1.93 at L = 16, 64, 256 (sup over all dyadic J ⊆ [0,1), floating point). The glued v is in dyadic A_3 with constant ≤ 1.94.
- (1) holds with constant 1, but (2_w) = (1.2) is unbounded. (2_w) is necessary for uniform boundedness of the multipliers (journal
  proof, averaging over signs), so the multipliers are not uniformly bounded.
- If a classical, non-dyadic A_∞ is meant: glue each block next to its mirror image x ↦ 1 − x, which has the same five constants.
  The glued v is then comparable to max(dist(x, 2ℤ), 2^{-L_j}) near each even integer, which is uniformly in classical A_3.
- What P011 actually proves (Thm 3.1, plus Remark 1.5 here): with v ∈ A_∞, the conditions (1.1)+(1.2) suffice; with w ∈ A_∞,
  (1.1)+(1.3); with both, (1.1) alone.
- The "mutually A_∞" sentence matches P011 Thm 3.2, which assumes doubling, and is not contradicted.

## 6. Literature (job 4)

Sources:
- P011 = arXiv:math/9711209 (1997 preprint), the same as `data/src/P011/main.tex`.
- Journal version: F. Nazarov, S. Treil, A. Volberg, J. Amer. Math. Soc. 12 (1999), 909–928, DOI 10.1090/S0894-0347-99-00310-0.
  The text was obtained through a general web search, not a PDF. The journal version omits P011 §3–4 (Theorems 3.1, 3.2, Lemma 3.3)
  and restates the independence question as unknown (quote in §5).

Searches done:
- **Citing works.** OpenAlex `filter=cites:W1842691486`: 272 works retrieved (2001–2026, 181 with abstracts; the index now reports
  277). Keyword scan of titles and abstracts:
  - "independen": 6 hits, none about these conditions;
  - "five conditions": 0;
  - "Haar multiplier": 12 hits: NTV 2008; Beznosova 2008; Pereyra 2009; Huang–Wang 2011, 2012; Moraes–Pereyra 2011, 2013;
    Bickel–Sawyer–Wick 2015; Osękowski 2017; Hung–Shen 2020; Chung–Huang–Moraes–Pereyra–Wick 2025; Chung–Moraes–Pereyra–Wick 2025;
  - "testing condition/test function": 19; "positive (dyadic) operator / positive kernel": 16; "martingale transform": 10;
    "Sarason": 1; "joint A_2": 1.
  None addresses whether the five conditions are independent.
- **Full texts grepped** for "independ…", "five conditions", the N1 weight and spine blocks:
  - Nazarov–Treil–Volberg, arXiv:math/0702758 (individual Haar multipliers);
  - Lacey–Sawyer–Uriarte-Tuero, arXiv:0911.3437 (discrete positive operators);
  - Treil, arXiv:1201.1455 (positive dyadic operators);
  - Beznosova–Chung–Moraes–Pereyra, arXiv:1602.02084;
  - Pereyra, lecture notes, arXiv:1812.00850;
  - Chung–Huang–Moraes–Pereyra–Wick, arXiv:2303.14556;
  - Chung–Moraes–Pereyra–Wick, arXiv:2501.16272;
  - Chung, arXiv:2611.20497 (2026).

  None states or settles the independence, or contains the N1 weight or the spine blocks. Every occurrence of "independent" is
  unrelated (constants independent of parameters, independent random dyadic grids, independence of a basis choice).
- **arXiv API abstract queries:**
  - abs:"Haar multipliers" AND abs:"two weight": 4 (math/9711209, math/0702758, 2303.14556, 2011.01769);
  - abs:"Haar multipliers" AND abs:independent: 0;
  - abs:"five conditions": 77, none in harmonic analysis;
  - abs:Sarason AND abs:Toeplitz AND abs:"two weight": 1 (1304.1750, Bergman space);
  - abs:"martingale transforms" AND abs:"two-weight": 3 (1602.02084, 2303.14556, one unrelated 2026 preprint).
- **[N]** (Nazarov's counterexample to Sarason's problem) was not obtained. P011 and the NOTE quote it for (1.1) ⇏ (1.2), (1.3).
  Context: joint A_2 does not imply boundedness of Haar multipliers ([N]), and testing characterizations of positive dyadic operators
  exist (NTV 1999, Lacey–Sawyer–Uriarte-Tuero, Treil). These concern boundedness ⇔ testing, not independence of the five conditions.

Novelty verdicts:
- **N1 (Thm 2.1): NEW AS FAR AS WE CAN TELL.** It is an elementary "dyadic logarithm" example, so experts may consider it folklore,
  but it is not in print, and the original authors still list independence as unknown in 1999.
- **Partial table (Prop 4.1, Cor 4.2, the 8 fail-sets): NEW AS FAR AS WE CAN TELL.** It strengthens [N]'s (1.1) ⇏ (1.2), (1.3).
- Lemmas 1.1, 1.2, 5.1, 5.2 and Cor 1.3, 1.4, 5.3: new as stated as far as we can tell, but routine consequences of known
  techniques. Remark 1.5: KNOWN.
- The gap in P011 Lemma 3.3 and the error in the journal's A_∞ remark: not discussed in any source found.
- (N2), (N3): **OPEN**. Nothing in the literature settles them.

## 7. Fixes (all minor)
- **F1** Prop 4.1: the (T0-1) diagonal constant is 16, not 8, and "≥ 0.3 L" should read "≥ 0.6 L" (the stated bound remains true).
- **F2** Lemma 5.2 and Cor 5.3: drop "[conditional on P011 Lemma 3.3]" and cite the repaired proof (§3.5, C(1) ≤ 12√2), pending blind
  reconstruction.
- **F3** §5.5(a): state exact spines at finite depth with the admissibility caveat. Keep "genuine spines" tagged [heuristic].
- **F4** Remark 1.5: replace the conditional tag by the proof in §3.3 (dyadic Fujii–Wilson A_∞, constant 32([w] − 1)).
- **F5** (NOTE) Record (i) the form of the T_0 testing conditions and that all proven patterns hold in all three forms, and (ii) that
  the journal's A_∞ remark is false as stated (§5), so it must not be used as a known result.
