Curated by Paata Ivanisvili

# Hostile audit of `constructor_A6.md` (Theorem 13: all integer pairs with d ≤ 59, all real s for d ≤ 57)

- Audited file: `constructor_A6.md`, md5 `cdec3fae960b76faefb4111bd3fc7260`; data `code_A6/certificates_fd6.json`, md5 `1b76f9ff4779dd5f52d4c82dc454c7b1`.
- It uses `constructor_A.md` (`0b85293272c59f8cec96ea6f1c93fda6`), `constructor_A3.md` (`bb80e3b63cb53e2498fc6141d6200ad6`), `constructor_A4.md` (`f705cbcf31f027bd0d56bc262a8cf8cd`), `constructor_A5.md` (`2a6d49a15ef953ca0acefcdf28a8ecfe`).
- Time: Tuesday 22 December 2026, 08:57 to 09:13 PT. No `blind_*` file of the target was opened. Disclosure: I audited `constructor_A5.md`, and I wrote the blind reconstruction of the duality in `targets/square-function-sio-direct` (part 3 of its record); Theorem 13(i) uses this duality.

## 1. Verdict

| Claim | Verdict |
|---|---|
| Proposition 1 (criterion in a fixed dimension, K ≥ 0) | **VALID** |
| Proposition 2 (seven forms in dimension 60; exact computation) | **VALID**, confirmed with my own program and other algorithms |
| Theorem 13(i): (s₁,60) for s₁ = 17, 19, …, 43 | **VALID** |
| Theorem 13(ii): all integers 1 < n < d ≤ 59 | **VALID** |
| Theorem 13(iii): all real 1 < s < d ≤ 57 | **VALID** |
| The pairs (49,65), (61,76) of [A3], not audited before | **VALID**, verified here; only (49,65) is needed |
| Section 5 (sheet text) | **VALID WITH FIXES** (wording: F2, F3) |

No fatal and no major error. All fixes concern wording and references.

## 2. The proof, line by line

**Proposition 1.** Derived again.
- *Recursion.* With x = x_l and G_u = Γ(x+u+iη)/Γ(x+Δ−u−iη): G_{j+1}/G_j = (x+j+iη)(x+Δ−j−1−iη), also for negative j, and with Δ = h+1 this is x(x+h)+j(h−j)+η²+iη(h−2j) = a_j. The numerator and the denominator have no zero for τ ≠ 0. So conj(G_v)G_u = |G_{−K}|²∏_{−K≤j<v}|a_j|²∏_{v≤j<u}a_j, and (2.2) follows from (2.9) of [A].
- *Convergence.* (2.9) needs u+v < Δ = 31. The largest value of u+v in the seven forms is 18. Pairs with u+v ≤ 1 give nothing, because 1/Γ(u+v−1) = 0. r(n) is rational also for n > H.
- *Near τ = 0.* x_l−K is a pole of Γ exactly for l = 1, 3, …, 2K+1; there |Γ(x_l−K+iη)|² ≥ cη^{−2}. For the other l the limit is finite and positive, also for l = 0, 2, 4, where x_l−K is a negative half-integer. |Γ(x_l+Δ+K−iη)|^{−2} has a positive limit. So b̂_l ≥ c_lτ² and b̂_1 ≥ c > 0 for |τ| ≤ 1.
- *Large τ.* 𝒫(X_l,·) is a polynomial that is positive on [0,∞), so it is bounded below; the Gamma factor decays like a power. The constants depend on l; (A3) allows this.
- *(A2).* Lemma 2.1 of [A] covers every K. The point of (K2) with K = 2 is W_k(1,0,1) = 0: near x = y the leading part of L is a function of C and PQ only, and V annihilates it.
- "H ≥ 2 an integer" should be in the hypothesis (F4).

**Theorem 13(i).** For s₁ ≤ 27 the number 60−2s₁ is even and positive, and Theorem 8(b) of [A4] gives the kernel □^{30−s₁}B of order 60−s₁. The theorem holds for every K, because its proof takes from Lemma 2.1 only that B lies in the classes 𝒯_{1−H}, 𝒯′_{1−H}. For s₁ = 31: 2·31−60 = 2 ≥ 1, so 8(a) applies. The orders are 43, 41, 39, 37, 35, 33 and 29. The kernels B are finite sums of monomials, so the same conclusion follows from the duality theorem that is already on record (`targets/square-function-sio-direct/AUDIT.md`, Part 3, Theorem 1; two independent proofs). Part (i) therefore does not depend on [A4].

**Theorem 13(ii), (iii).** Checked by hand and by program (Section 4).
- (ii), n even, 18 ≤ n ≤ 42: s₁ = n+1 ≤ 43, j = 1 ≤ 60−d. Correct for d = 59 as well.
- (iii), 14 < s ≤ 42: the intervals [s₁−3,s₁−1], s₁ = 17, 19, …, 43, cover [14,42]; j = s₁−s ∈ [1,3] is real, as Theorem 3(ii) of [A] allows; 60−d ≥ 3. For s > 42: d−s < 15, and (61,76) gives all pairs with s ≤ 60, d−s ≤ 15.

## 3. The computation

All programs read only s, d, K and the numbers β(u,v) (for [A3]: κ_t). Exact rational arithmetic. No Sturm sequences: positivity on [0,∞), also at 0 and at infinity, is proved by subdivision with Bernstein polynomials.

**The seven forms** (`aud1_forms60.py`, a few seconds). (K1) holds as an identity of Laurent polynomials with c_B = 2(s−1). For (K2) I do not use the W_k of the file; I solve the linear system for W_0, W_1, W_2 (symmetric in P and Q, degree H−1+k, W_k(1,0,1) = 0) and check the identity.

| s | coefficients | largest u+v | degree of 𝒫 | l = 0,…,59 | l ≥ 60: coefficients of 𝒫(X₆₀+X′,e) |
|---|---|---|---|---|---|
| 17 | 63 | 11 | 12 | positive | 91, all ≥ 0 (already from l = 43 on) |
| 19 | 71 | 12 | 13 | positive | with the factor (X′+e+400)⁴: 171, all ≥ 0 |
| 21 | 79 | 13 | 14 | positive | 120, all ≥ 0 (from l = 46 on) |
| 23 | 89 | 14 | 15 | positive | 136, all ≥ 0 (from l = 43 on) |
| 25 | 99 | 15 | 16 | positive | 153, all ≥ 0 (from l = 43 on) |
| 27 | 108 | 16 | 17 | positive | 171, all ≥ 0 (from l = 44 on) |
| 31 | 131 | 18 | 19 | positive | 210, all ≥ 0 (from l = 41 on) |

*A second proof for l ≥ 60* (`aud3_rays.py`): put X = X₆₀+X′ and e = Xt. Then 𝒫 = Σ_kX′^kc_k(t), and all c_k (13 to 20 for each form) are positive for t ≥ 0. This needs no factor (X′+e+c)^k.

**The pairs of [A3]** (`aud2_a3pairs.py`; K = 0). `constructor_A3.md` was never audited; `AUDIT.md` says that `code_A3/` is not part of its record. I verified all five certificates of its Table 4 with my own program and with other splittings in l: vertex sum 2(s−1)p_s, Σ_uβ(u,0) = 0, u+v ≤ H, positivity for all l ≥ 0 and e ≥ 0. (49,65): l < 24 by subdivision, for l ≥ 24 all coefficients ≥ 0. (61,76): the same with 30. (101,115), (201,214), (401,412): with 43, 55, 52.

**Tests that use no formula for multipliers and no condition (K2).**
- *Quadrature of the kernels* (`aud4_quadrature.py`): b̂_l(τ) for (l,τ) = (0,½), (0,6), (1,1), (2,2), (3,½), (5,4), for the seven forms and for (49,65), (61,76). All values are positive; they agree with (2.2), absolute constants included. Relative differences: about 10⁻⁷ for s = 31, at most 2·10⁻⁹ otherwise.
- *Duality*: the same for the kernels □^{30−s}B with s = 17, 21, 25, 27 (318 to 459 monomials) at the first four points. Difference to 8(b) of [A4]: at most 10⁻⁹. The vertex sums are positive multiples of p_{60−s}.
- *Size* (`aud6_size.py`): |B|·μ^{s−1} for triangles with a short side μ = 2^{−4}, …, 2^{−32}, exact arithmetic, for all seven forms and all six kernels □^{30−s}B. The numbers converge to finite limits at both kinds of degenerate triangles, although single monomials are larger by factors up to 10⁶². This confirms (A2) and that its power of μ is attained.

The constructor's programs `verify_fd.py`, `crosscheck.py`, `ranges6.py` and `code_A3/verify_strip.py` were run on a copy: all checks pass.

## 4. The ranges, and the role of (49,65) and (61,76)

`aud5_ranges.py` closes a list of pairs under restriction, Theorem 3(ii) and the duality; for real s it uses quarter-integers, which is enough because all intervals end at integers or half-integers.

| Input | all integers | all real s |
|---|---|---|
| everything ([A], [A3], [A4], [A5], [A6]) | d ≤ 59; open at d = 60: exactly n = 18, 20, …, 42 | d ≤ 57; open at d = 58: (28.5,29), (30,31), (32,33), …, (40,41) |
| without the pairs of [A3] | d ≤ 58; open at d = 59: n = 15, 44 | d ≤ 56; open at d = 57: (42,43) |
| only min(s,d−s) ≤ 14, (49,65) and the seven forms | d ≤ 59 | d ≤ 57 |
| the same with min(s,d−s) ≤ 13 in place of 14 | d ≤ 59 | d ≤ 57 |
| without the new forms (state after [A5]) | d ≤ 53 | d ≤ 51 |

- The pair (49,65) with its dual (16,65) does all the work of [A3]: it gives all pairs with d−s ≤ 16, s ≤ 48 and with s ≤ 15, d−s ≤ 49. **(61,76) and (15,76) are not needed.**
- Theorem 13(ii), (iii) does not depend on Theorem 12.
- So the 14 pairs of Table 2 of [A] are not needed any more (all pairs that they give are contained in the new ranges): eight forms, (49,65) and the seven in dimension 60, are enough. This makes the description on the sheet N041 shorter (Section 7).
- (101,115), (201,214), (401,412) are contained in Theorem 12.

The statements of the file about the first open pairs are correct.

## 5. What is new for the problems

| Problem | New by Theorem 13 |
|---|---|
| N050 (0 < H^n(E) < ∞), N037 (both criteria) | integers n with n ≥ 15, d−n ≥ 15 and 54 ≤ d ≤ 59, as far as they were open; at d = 60 the odd n from 17 to 43 |
| N041, N045 (Riesz transform alone, s not an integer) | 52 ≤ d ≤ 57 completely |
| N058 (direct proofs) | both ranges. The file does not name N058 (F2) |
| N046 (AD-regular measures) | nothing on the problem (solved for all pairs in the literature). No number on the sheet has to be changed |
| N056 | nothing: settled for all non-integer s by `targets/homogeneous-kernels-all-pairs` |

All these problems keep their status (partial; N046, N056 solved).

## 6. Required fixes

| No. | Place | Fix |
|---|---|---|
| F1 | proof of Theorem 13(ii), (iii) | say that the pairs of [A3] were verified in this audit (they had no audit before), and that (49,65) alone is enough: for (iii), s > 42 gives d−s < 15 and s < d ≤ 57; if s ≤ 48 use (49,65); if s > 48, then d−s < 9 and min(s,d−s) ≤ 13 |
| F2 | title, Section 5 | add N058 (range as for N041, integers with the range of N050); N056 is settled by another result |
| F3 | Section 5, macros | the form of the sheets, one joint change with [A5] (Section 7) |
| F4 | Proposition 1 | add "H ≥ 2 an integer" |

*Remark on Section 4 (not used, marked numerical):* "almost exhausted" is an impression. Infinitely many pairs are undecided, for example every order from 15 to 30 with all large d. Keep this sentence out of the sheets.

## 7. Accepted wording, joint with [A5] (after the order of the coordinator)

*Macros.*
- N041, N045: `\provedrange` = "if $d\le57$, and for $d\ge58$ if $s\le14$ or $d-s\le14$ (and for some further pairs)"; `\openrange` = "$d\ge58$, $s>14$ and $d-s>14$ (some of these pairs are also settled)".
- N050: "if $d\le59$, and for $d\ge60$ if $n\le14$ or $d-n\le14$ (and for some further pairs)"; "$d\ge60$, $n\ge15$ and $d-n\ge15$ (some of these pairs are also settled; the first open ones are $d=60$, $n=18,20,\dots,42$)". N037: the same with $(m,n)$ in place of $(n,d)$.
- N058: "for every $s\in(0,d)$ if $d\le57$, and in every dimension for $s\le14$ and for $s\ge d-14$ (and for some further pairs)"; `\openrange` as for N041. For integers $s$ also $d=58,59$; this may be added in one clause.

*Outside the macros.* The numbers in the headers of N041, N045, N050 ("answered completely for …, in every dimension for …"); the sentence on the positive pairs in N058; in N041 the items (β), (γ), (δ) of the description of the kernels:
- (β), end: "We found such an $L$ for $s=13$. In a fixed dimension the multipliers $b_l$ are Gamma factors times one polynomial in $(l-1)(l+d-1)$ and $\tau^2$; so we found kernels for eight more pairs $(s_1,d_1)$: $(49,65)$ and $(s_1,60)$ with $s_1=17,19,21,23,25,27,31$. The positivity of the polynomials was proved in exact rational arithmetic, with two programs written independently of each other."
- (γ), end: "In this way $s=13$ gives all real $s\in(1,13]$ in every dimension $d>s$, and each of the eight pairs $(s_1,d_1)$ gives the pairs with $s=s_1$, $d\le d_1$ and those with $s\le s_1-1$, $d-s\le d_1-s_1$."
- (δ), end: "The kernel for $s=13$ gives in this way the pairs $(d-13,d)$, $d\ge15$, and then (γ) gives all pairs with $d-s\le13$. The eight pairs of (β) give $(16,65)$ and $(60-s_1,60)$; so $(s,60)$ is positive for all odd $s$ from $17$ to $43$. Together with (γ) this covers all $d\le57$, and for integers $s$ all $d\le59$."
- then the paragraph "Order 14" of `audit_hostile_A5.md`, Section 7.

*Other files with the old range:* as listed in `audit_hostile_A5.md`, Section 7 (`problems.yaml`; the description of the remaining pairs in `riesz-square-function` and in the draft `square-function-riesz-all-odd-kernels`).

## 8. Novelty

*Inside the project:* new for the pairs of Section 5. *Literature:* new as far as I can tell. The searches for the audit of [A5] were supplemented by two web searches (22 December 2026, 09:08 PT). For non-integer s ∈ (1,d−1) and for sets of finite measure without regularity in higher codimension the sources state the questions as open; for integers the AD-regular case is solved in a preprint of 2026 that is quoted on the sheet N046. Nothing on positive three-point kernels for Riesz transforms was found.

## 9. Files (`code_audit_A6/`)

`lib6.py` (exact tools), `aud1_forms60.py` (Proposition 2), `aud2_a3pairs.py` (the pairs of [A3]; argument 401 for all five), `aud3_rays.py` (second proof for l ≥ 60), `aud4_quadrature.py` (kernels and duality by quadrature), `aud5_ranges.py` (ranges), `aud6_size.py` (size); outputs in the files `.txt`. The first four programs and `aud5_ranges.py` belong to the proof check; the other two are numerical tests. They need python-flint.
