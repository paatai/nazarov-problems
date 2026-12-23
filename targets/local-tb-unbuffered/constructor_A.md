Curated by Paata Ivanisvili

# N049, Part 1. Local Tb theorem without buffering for 1/p + 1/q <= 1 + 1/d

Problem: N049 (Hofmann's local Tb problem without buffering, super-duality range). Constructor A.
Started Monday 21 December 2026, 20:26 PT. This file is Part 1 only; Part 2 (larger ranges and the full question) is in `constructor_A2.md`.

**Status: PROVED (Proposition B; solves N049 completely for d = 1, partially for d >= 2).**
For a singular integral operator `T` on `R^d` with a standard Calderon–Zygmund kernel, the unbuffered testing conditions `supp b_Q ⊂ Q`, `b_Q ∈ L^p`, `1_Q T b_Q ∈ L^{q'}` and dually `b_Q ∈ L^q`, `1_Q T* b_Q ∈ L^{p'}` (one pair of test functions for each cube of one dyadic grid, usual normalizations) imply that `T` is bounded on `L^2(R^d)` whenever `p, q ∈ (1,∞)` and `1/p + 1/q <= 1 + 1/d`. The proof is a reduction, by a Lipschitz cut-off and the Hardy–Littlewood–Sobolev inequality, to the buffered theorem of Hytönen and Nazarov, which is used as a black box. No antisymmetry is assumed. The same is proved for truncated operators (uniformly in the truncation). As in the source, the kernel is assumed to be bounded *qualitatively*; the size of the bound does not enter. Not claimed in this file: anything for operators with an unbounded kernel that are only known to be bounded on `L^2` a priori (see the warning in Section 4), and anything for `1/p + 1/q > 1 + 1/d` with `d >= 2`.

---

## Box: Claims

**Setting.** `D` is the family of standard dyadic cubes of `R^d` (one fixed grid). `K` is a *standard kernel* with constant `C_K` and exponent `α ∈ (0,1]`:

`|x-y|^d |K(x,y)| <= C_K`, and `|x-y|^{d+α} ( |K(x,y)-K(x',y)| / |x-x'|^α + |K(x,y)-K(x,y')| / |y-y'|^α ) <= C_K` if `|x-x'| + |y-y'| < |x-y|/2`.   (1)

As in Hytönen–Nazarov, `K` is also bounded, *qualitatively* (`sup|K| < ∞`, a number that enters no estimate), `T f(x) = ∫ K(x,y) f(y) dy`, and `T*` is the operator with kernel `K(y,x)`.
A *`(p,u)`-accretive system for `T` with constant `A`* is a family `{b_Q : Q ∈ D}` with

`supp b_Q ⊂ Q`, `|Q|^{-1} ∫_Q b_Q = 1`, `( |Q|^{-1} ∫_Q |b_Q|^p )^{1/p} <= A`, `( |Q|^{-1} ∫_Q |T b_Q|^u )^{1/u} <= A`.   (2)

It is *buffered* if the last integral is over `2Q` (still divided by `|2Q|` or `|Q|`, which is the same up to a constant).

**Proposition B.** *Let `p, q ∈ (1,∞)` with `1/p + 1/q <= 1 + 1/d`. Suppose that `T` has a `(p,q')`-accretive system and `T*` has a `(q,p')`-accretive system, not necessarily buffered, both with constant `A`. Then `||T||_{L^2→L^2} <= C(d, α, p, q, C_K, A)`. In particular, for `d = 1` this holds for all `p, q ∈ (1,∞)`.*

**Proposition B' (truncations).** *Let `K` satisfy (1), not necessarily bounded, let `δ > 0` and `T_δ f(x) = ∫_{|x-y|>δ} K(x,y) f(y) dy`. If `1/p + 1/q <= 1 + 1/d` and `T_δ`, `(T_δ)*` have (unbuffered) `(p,q')`- and `(q,p')`-accretive systems with constant `A` (the systems may depend on `δ`), then `||T_δ||_{2→2} <= C(d, α, p, q, C_K, A)`, with no dependence on `δ`.*

(An earlier version of this file contained a third statement, B'', for operators with unbounded kernel that are bounded on `L^2` a priori. It is **withdrawn**: see the warning in Section 4.)

---

## Claim ledger

| Claim | Tag |
|---|---|
| Lemma 1 (cut-off: an unbuffered system gives a buffered one if `1/p + 1/q <= 1 + 1/d`) | [proved] |
| Proposition B | [proved], given the published theorem [HN, Theorem 2.10] |
| Lemma 2 (Cotlar inequality for `T_δ`; variant of [HN, Lemma 3.2]) | [proved] |
| Proposition B' | [proved], given [HN, Theorem 2.13] |
| Statement B'' of the first version (operators with unbounded kernel, bounded a priori) | [failed]: the proof used the Parseval formula where it can fail; withdrawn |
| The range `1/p + 1/q > 1 + 1/d`, `d >= 2` | not treated here (see `constructor_A2.md`) |

---

## 1. The theorem that is used, and the check of its hypotheses

Source: T. Hytönen, F. Nazarov, *The local Tb theorem with rough test functions*, Adv. Math. 372 (2020), 107306; arXiv:1206.0907v2 (TeX source of 9 July 2020 compiled and read in full). Numbers below are those of the arXiv version 2.

- **[HN, Definition 2.3].** "A `(p,u)`-accretive system for an operator `T` is a family of functions `b_Q`, indexed by all dyadic cubes `Q`, such that `supp b_Q ⊆ Q`, `⨍_Q b_Q = 1`, `(⨍_Q |b_Q|^p)^{1/p} ≲ 1`, `(⨍_Q |T b_Q|^u)^{1/u} ≲ 1` [...]. The family is called a buffered `(p,u)`-accretive system for `T` if [the last condition] is replaced by the stronger condition that `(⨍_{2Q} |T b_Q|^u)^{1/u} ≲ 1`."
- **[HN, Theorem 2.10].** "Let `p,q ∈ (1,∞)`. Suppose that there is a buffered `(p,q')`-accretive system for `T`, and a buffered `(q,p')`-accretive system for `T*`. Then `||T||_{L^2→L^2}` is bounded by a constant depending only on the implied constants in (2.2), (2.6) and (2.9)" (kernel constants, size of `b_Q`, buffered size of `T b_Q`; dependence on `d, α, p, q` is understood).
- **[HN, Theorem 2.13].** "Let `T` be a Calderon–Zygmund operator, and suppose that for some `p ∈ (1,∞)` and `u ∈ [0,∞)` there exist `(p,u)`-accretive systems `b^1_Q` for `T_#` and `b^2_Q` for `(T*)_#`. Then `||T||_{L^2→L^2}` is bounded by a constant depending only on the implied constants in (2.2), (2.6) and (2.7) [with `T_#`, `(T*)_#` in place of `T`]." Here `T_# f(x) = sup_{ε>0} |T_ε f(x)|`. Note that the systems are *not* buffered here and that only `1_Q T_# b_Q` enters.

Points asked for in the task:

1. *Dyadic cubes, how many grids.* One fixed system of standard dyadic cubes. The proof of [HN] says explicitly that it works "with the fixed system of standard dyadic cubes, instead of their random translation" (Section 5). So test functions are needed, and are assumed here, for one grid only.
2. *For all cubes?* Yes, for all `Q ∈ D`, in the hypothesis and in [HN]. The reduction below changes each `b_Q` separately: the new `b_Q` is built from the old `b_Q` of the same cube, no other cube is used.
3. *Kernel.* [HN, (2.1)–(2.2)]: `T f = ∫ K(x,y) f(y) dy` with a standard kernel, and "for convenience, we assume that `K` is also bounded, qualitatively, so that formulae like (2.1) are meaningful, but this will never be used in the quantitative estimates". The reduction does not change `T`, so there is nothing to check for the kernel. The qualitative boundedness makes all integrals below absolutely convergent.
4. *Normalization.* Mean value exactly one, `L^p` averages; the new functions are divided by their mean value, which is between `1/2` and `3/2` in absolute value.
5. *Constants.* The final constant depends on `d, α, p, q, C_K, A` only.
6. *The meaning of `T*`.* The pairing in [HN] is bilinear, `T*` has kernel `K(y,x)`. If one prefers the Hermitian adjoint, conjugate the functions `b^2_Q`.
7. *A priori finiteness of `||T||`.* The proof of [HN] absorbs a small multiple of `||T||` (Lemma 2.15 there), so it uses `||T|| < ∞` qualitatively. The published statement does not list this as a hypothesis. For readers who prefer to use the theorem only for operators that are bounded a priori, Section 4, Remark 3, shows that nothing is lost: the kernel can also be truncated at infinity.

---

## 2. The cut-off lemma

**Lemma 1.** *Let `p, q ∈ (1,∞)` with `1/p - 1/d <= 1/q'`. Let `S` be an operator `S f(x) = ∫ K_S(x,y) f(y) dy` with a bounded measurable kernel that satisfies the size condition `|K_S(x,y)| <= C_K |x-y|^{-d}` (no regularity). Let `Q` be a cube with side `ℓ`, and let `b` be supported in `Q` with `∫_Q b = |Q|`, `||b||_p <= A|Q|^{1/p}`, `||1_Q S b||_{q'} <= A|Q|^{1/q'}`. Then there is a function `b~` with*

`supp b~ ⊂ Q`, `∫_Q b~ = |Q|`, `|b~| <= 2|b|`, `|Q|^{-1/q'} ||1_Q S b~||_{q'} <= C`, `|S b~(x)| <= C (1 + |x-c_Q|/ℓ)^{-d}` *for all `x ∉ Q`,*

*where `C = C(d,p,q,C_K,A)`. In particular `|Q|^{-1/q'} ||S b~||_{L^{q'}(R^d)} <= C`.*

*Proof.* Fix `θ ∈ (0,1/2)` and put `η(x) = min{ 1, max{ 0, 2 dist(x,Q^c)/(θℓ) - 1 } }`. Then `0 <= η <= 1`, `η = 0` if `dist(x,Q^c) <= θℓ/2`, `η = 1` if `dist(x,Q^c) >= θℓ`, and `η` is Lipschitz with constant `2/(θℓ)`.

*Mean value.* The set `{x ∈ Q : dist(x,Q^c) < θℓ}` has measure at most `2dθ|Q|`. By Hölder's inequality `|∫_Q (1-η) b| <= ||b||_p (2dθ|Q|)^{1/p'} <= A (2dθ)^{1/p'} |Q|`. Choose `θ = θ(d,p,A)` so small that this is at most `|Q|/2`. Then `m := |Q|^{-1} ∫ η b` satisfies `1/2 <= |m| <= 3/2`. Put `b~ = η b/m`. The support, the mean value and `|b~| <= 2|b|` are clear.

*On `Q`.* All integrals converge absolutely, since `K_S` is bounded and `b ∈ L^1`. For every `x ∈ Q`

`S(ηb)(x) = η(x) S b(x) + ∫_Q K_S(x,y) (η(y) - η(x)) b(y) dy`,   (3)

and the last integral is at most `(2C_K/(θℓ)) I(x)`, `I(x) = ∫_Q |x-y|^{1-d} |b(y)| dy`. The claim is

`|Q|^{-1/q'} ||I||_{L^{q'}(Q)} <= C(d,p,q) A ℓ`.   (4)

If `d = 1`, then `I(x) = ∫_Q |b| <= A|Q| = Aℓ`, and (4) holds. Let `d >= 2`. Choose `p_1 ∈ (1,p]` with `p_1 < d` and `1/p_1 - 1/d <= 1/q'`: if `p < d` take `p_1 = p` (this is the hypothesis); if `p >= d` take `p_1 < d` so close to `d` that `1/p_1 <= 1/d + 1/q'`. Let `1/s = 1/p_1 - 1/d > 0`; then `s >= q'`. The Hardy–Littlewood–Sobolev inequality `|| |x|^{1-d} * f ||_s <= C(d,p_1) ||f||_{p_1}` (valid for `1 < p_1 < d`, `1/s = 1/p_1 - 1/d`) and Hölder's inequality on `Q` (twice) give

`|Q|^{-1/q'} ||I||_{L^{q'}(Q)} <= |Q|^{-1/s} ||I||_{L^s} <= C |Q|^{-1/s} ||b||_{p_1} <= C |Q|^{-1/s + 1/p_1} A = C A |Q|^{1/d} = C A ℓ`,

which is (4). From (3) and (4), `|Q|^{-1/q'} ||1_Q S(ηb)||_{q'} <= A + C C_K A/θ`.

*Outside `Q`.* If `x ∉ Q` and `η(y) ≠ 0`, then `|x-y| >= dist(y,Q^c) >= θℓ/2`; also `|x-y| >= |x-c_Q| - √d ℓ`. Hence `|x-y| >= c(d) θ (ℓ + |x-c_Q|)`, and `|S(ηb)(x)| <= C_K (c(d)θ)^{-d} (ℓ+|x-c_Q|)^{-d} ∫|b| <= C (1+|x-c_Q|/ℓ)^{-d}`, because `∫|b| <= A|Q| = Aℓ^d`. Dividing by `m` changes the constants by a factor at most `2`. Since `q' > 1`, `(1+|x-c_Q|/ℓ)^{-d}` has `L^{q'}(R^d)` norm at most `C|Q|^{1/q'}`. ∎

*Remark (sharpness of the lemma, not of the theorem).* The only place where the exponents enter is (4), and (4) fails for every larger `1/p + 1/q` (test `b = r^{-d/p} 1_{B(x_0,r)}` with `r → 0`). So this cut-off cannot give more; a cut-off that is adapted to the test functions gives more, see Part 2.

---

## 3. Proof of Proposition B

The condition `1/p + 1/q <= 1 + 1/d` is the same as `1/p - 1/d <= 1 - 1/q = 1/q'`, and the same as `1/q - 1/d <= 1/p'`. Let `{b^1_Q}` be the `(p,q')`-accretive system for `T` and `{b^2_Q}` the `(q,p')`-accretive system for `T*`.

Apply Lemma 1 to `S = T`, `b = b^1_Q`, for every `Q ∈ D`. The functions `b~^1_Q` form a buffered `(p,q')`-accretive system for `T`: support and mean value are right, `||b~^1_Q||_p <= 2A|Q|^{1/p}`, and `||1_{2Q} T b~^1_Q||_{q'} <= C|Q|^{1/q'}`. Apply Lemma 1 to `S = T*`, with `(p,q)` replaced by `(q,p)`, and `b = b^2_Q`. The functions `b~^2_Q` form a buffered `(q,p')`-accretive system for `T*`. All constants depend on `d, p, q, C_K, A` only. By [HN, Theorem 2.10], `||T||_{2→2} <= C(d,α,p,q,C_K,A)`.

If `d = 1`, the condition reads `1/p + 1/q <= 2`, which holds for all `p, q ∈ (1,∞)`. ∎

---

## 4. Truncations

Notation: `M` is the Hardy–Littlewood maximal operator over all cubes that contain the point, `M_r f = (M|f|^r)^{1/r}`; constants `C` depend on `d, α, p, q, C_K, A`.

**Lemma 2 (Cotlar inequality for `T_δ`; the proof is that of [HN, Lemma 3.2]).** *Let `K` satisfy (1), `δ > 0`, and let `{β_R}_{R∈D}` satisfy `supp β_R ⊂ R`, `⨍_R β_R = 1`, `||β_R||_q <= A|R|^{1/q}`, `||1_{2R} (T_δ)* β_R||_{p'} <= A|R|^{1/p'}`. Then for every `f ∈ L^p` with compact support and every `x_0`*

`sup_{ε>δ} |T_ε f(x_0)| <= C [ M_p f(x_0) + M_{q'}(T_δ f)(x_0) ]`.

*Proof.* Let first `ε >= 16√d δ`. Let `R ∈ D` be the cube with `x_0 ∈ R` and `ε/8 < diam R <= ε/4`. For `x ∈ R` and `y ∉ 2R` we have `|x-y| >= ℓ(R)/2 > ε/(16√d) >= δ`, so the kernel of `T_δ` at `(x,y)` is `K(x,y)`. Moreover `2R ⊂ B(x_0,ε)`. Hence for `x ∈ R`

`T_ε f(x_0) - T_δ(f 1_{(2R)^c})(x) = ∫_{|x_0-y|>ε} (K(x_0,y) - K(x,y)) f(y) dy - ∫_{(2R)^c ∩ B(x_0,ε)} K(x,y) f(y) dy = O(M f(x_0))`:

in the first integral `|x-x_0| <= ε/4 < |x_0-y|/2`, so (1) applies; in the second `|K(x,y)| <= C ε^{-d}`. Multiply by `β_R(x)/|R|` and integrate over `x ∈ R`:

`T_ε f(x_0) = O(A M f(x_0)) + ⨍_R β_R T_δ f - |R|^{-1} ∫_{2R} (T_δ)*β_R · f`.

By Hölder's inequality the second term is at most `A M_{q'}(T_δ f)(x_0)` and the third at most `C A M_p f(x_0)`. If `δ < ε < 16√d δ =: ε_1`, then `|T_ε f(x_0) - T_{ε_1} f(x_0)| <= C_K δ^{-d} ∫_{B(x_0,ε_1)} |f| <= C M f(x_0)`. ∎

**Proof of Proposition B'.** The kernel of `T_δ` is bounded by `C_K δ^{-d}` and satisfies the size condition, so Lemma 1 applies to `S = T_δ` and to `S = (T_δ)*`. It gives buffered systems `b~^1_Q` (exponents `(p,q')`) and `b~^2_Q` (exponents `(q,p')`), with `||T_δ b~^1_Q||_{L^{q'}(R^d)} <= C|Q|^{1/q'}`. By Lemma 2 with `f = b~^1_Q`, `β_R = b~^2_R`, and by the weak type inequalities of `M_p : L^p → L^{p,∞}` and `M_{q'} : L^{q'} → L^{q',∞}`,

`|Q|^{-1/s} || 1_Q sup_{ε>δ} |T_ε b~^1_Q| ||_{L^{s,∞}} <= C`, `s = min(p,q') > 1`.   (5)

Let `ψ : [0,∞) → [0,1]` be smooth, `ψ = 0` on `[0,1]`, `ψ = 1` on `[2,∞)`, and `K^δ(x,y) = K(x,y) ψ(|x-y|/δ)`. This is a standard kernel with constant `C(d,ψ) C_K` and the same `α`, and it is bounded by `C_K δ^{-d}`. Let `T^δ` be its operator. For `ε >= 2δ` the truncation `(T^δ)_ε` is `T_ε`; for `ε < 2δ` it differs from `T_{2δ}` by an integral over `δ <= |x-y| <= 2δ`, which is at most `C M f`. So

`(T^δ)_# f <= sup_{ε>δ} |T_ε f| + C M f`.   (6)

By (5) and (6), `{b~^1_Q}` is a `(p,u)`-accretive system for `(T^δ)_#` for every `u ∈ (0,s)`. In the same way `{b~^2_Q}` is a `(q,u)`-accretive system for `((T^δ)*)_#` for `u < min(q,p')`. Both are `(min(p,q),u)`-accretive systems for a common `u ∈ (1, min{p,q,p',q'})`, with constants independent of `δ`. By [HN, Theorem 2.13], `||T^δ||_{2→2} <= C`. Finally `|T_δ f - T^δ f| <= C_K δ^{-d} ∫_{|x-y|<=2δ} |f| <= C M f`, so `||T_δ||_{2→2} <= C`. ∎

**Remark 1 (smooth truncations).** For the smooth truncations `T^δ` Proposition B applies directly, since `K^δ` is standard with constants independent of `δ` and bounded.

**Remark 2 (rough and smooth truncations are different hypotheses).** `T_δ b - T^δ b` is bounded by `C M b`, which is only in `L^p`. For `1/p + 1/q > 1` we have `q' > p`, so the condition `1_Q T_δ b_Q ∈ L^{q'}` does not follow from the one for `T^δ`. This is why Proposition B' has its own proof.

**Remark 3 (operators bounded a priori are enough).** Let `χ = 1 - ψ` and `K^{δ,N}(x,y) = K^δ(x,y) χ(|x-y|/N)`, `N > 2δ`. The operator `T^{δ,N}` with this kernel is bounded on `L^2` by Schur's test. Since `χ(t) = ∫_0^∞ 1_{t<=s} (-χ'(s)) ds` with `-χ' >= 0` (choose `ψ` non-decreasing) and `∫(-χ') = 1`, every truncation of `T^{δ,N}` is an average of differences of two truncations of `T^δ`, so `(T^{δ,N})_# f <= 2 (T^δ)_# f` pointwise. Hence the systems above are accretive systems for `(T^{δ,N})_#` with the same constants. Theorem 2.13, applied to operators that are bounded a priori, gives `||T^{δ,N}|| <= C`, and `N → ∞` gives `||T^δ|| <= C`. The same remark applies to Proposition B: from buffered systems for `T` one first gets systems for `T_#` by [HN, Proposition 2.12], and then truncates at infinity.

**Warning (why the kernel has to be bounded qualitatively, or truncated).** The proofs in [HN] and here use the identity `∫_R β T f = ∫ f T*β` for `f ∈ L^p` and `β ∈ L^q` (in the Cotlar inequality, Lemma 2). If `K` is bounded and `f, β` have bounded support, this is Fubini's theorem. If `K` is unbounded and `T` is only known to be bounded on `L^2`, then for `1/p + 1/q > 1` the identity can fail even if both sides converge absolutely. Example on `(-1,1)` with the finite Hilbert transform `H f(x) = (1/π) p.v. ∫_{-1}^1 f(y)/(x-y) dy`: for `f(x) = ((1+x)/(1-x))^{1/2}` and `β(x) = (1-x^2)^{-1/2}` (both in `L^p` for every `p < 2`) one has `Hf = -1` and `Hβ = 0` on `(-1,1)`, so `∫ β Hf = -π` but `∫ f Hβ = 0`. So the statements of this file are for qualitatively bounded kernels, as in the source and in the sheet, and for the truncations `T_δ` with bounds uniform in `δ`; they are not claimed for a priori bounded operators with unbounded kernel.

---

## 5. How this bears on N049

- The sheet asks: for `p, q ∈ (1,∞)` with `1/p + 1/q > 1`, do unbuffered `(p,q')`- and `(q,p')`-accretive systems imply that `T` is bounded on `L^2`? Proposition B answers **yes** if `1/p + 1/q <= 1 + 1/d`. For `d = 1` this is the whole problem.
- The range known before (Martikainen–Mourgoglou–Tolsa for antisymmetric kernels, Merlo–Mourgoglou–Puliatti in general) is `p, q ∈ (1,2]`, `1/p + 1/q < 1 + 1/(d max{p,q})`. It is strictly contained in the present one, since `max{p,q} > 1`. New for `d = 1`: pairs with one exponent larger than `2` and `1/p + 1/q > 1`. New for `d >= 2`: for example `p = q = 2d/(d+1)`, compared with `p = q > 2 - 1/d`. Their theorems also cover non-doubling measures (with test functions for all doubling cubes with small boundary); the present statement is only for Lebesgue measure, as in the sheet.
- What stays open after this file: `d >= 2` and `1/p + 1/q > 1 + 1/d`. See `constructor_A2.md`.

## 6. Literature

*Read (arXiv full texts):* Hytönen–Nazarov 1206.0907v2 (all); Martikainen–Mourgoglou–Tolsa 1512.02950v1 (Introduction, Theorem 3.1 with proof, statement of Theorem 4.6); Merlo–Mourgoglou–Puliatti 2610.40135v2 (Introduction, Section 1.1, Corollaries 1.4 and 1.5); Auscher–Routin 1011.1747v2 (Theorem 3.1, Proposition 3.3, Theorems 3.5 and 3.7, remarks); Auscher–Yang math/0702282; Hofmann 0705.0840; Hytönen–Martikainen 1011.0642; Lacey–Vähäkangas 1209.4161 and 1204.6526; Lacey–Martikainen 1308.4571 and 1310.8531; Martikainen–Mourgoglou 1401.5457; Martikainen–Mourgoglou–Vuorinen 1511.00528 and 1606.04309; the multilinear papers 1509.06399 and 1506.01264. In all of them I searched for buffer, cut-off, commutator, Sobolev, fractional integral and for the exponent condition. Tan–Yan is quoted from the discussion in Auscher–Routin and Hytönen–Martikainen (sub-duality range only).

*What they say about the unbuffered problem beyond duality.* Hytönen–Nazarov, Remark 2.11: "Our argument still requires the buffering for general exponents." Martikainen–Mourgoglou–Tolsa: the buffer "is the final barrier for the full solution of S. Hofmann's problem"; their Cotlar inequality needs `1/p + 1/q < 1 + 1/(np)` and is proved by choosing cubes with small boundary for `|b_Q|^p`, not by changing the test functions. Merlo–Mourgoglou–Puliatti (October–November 2026) repeat the same range and write "We do not know whether the unbuffered fixed-truncation theorem holds in this generality for the full range". None of them multiplies the test functions by a cut-off.

*A withdrawn claim.* M. Lacey, A. Vähäkangas, *On the local Tb theorem under minimal integrability*, arXiv:1206.2861v1 (13 June 2012), claimed boundedness from `(u,u)`-accretive systems for all `u ∈ (1,∞)`, which would contain everything here. It was withdrawn on 17 June 2012: "The argument fails, due to a casual use of the classical Cotlar inequality". So it is not a proof of any part of the present statement.

*Searches:* arXiv `all:"local Tb"` (29 items, all titles read), `abs:"local T(b)"` (7), `abs:"Hofmann problem"` (1); citation lists of 1206.0907 (29) and 1011.1747 (38) in a citation index, titles read; two web searches on the removal of the buffer. The most recent relevant item is 2610.40135.

*Verdict:* Propositions B and B': **NEW AS FAR AS WE CAN TELL**. The proof is a short combination of two known results: the commutator with a Lipschitz function is a fractional integral of order one, and the buffered theorem of Hytönen and Nazarov. The credit for the depth belongs to Hytönen–Nazarov; the observation that a cut-off removes the buffer was first written down in `catalog/recheck/sweep2_B.md`, Section 0.2, of this project.

## 7. What an auditor should attack hardest

1. The use of [HN, Theorem 2.10] as a black box: exactly the hypotheses of Section 1, with the *same* operator `T` and one dyadic grid.
2. Estimate (4), in particular the case `p >= d` and the endpoint `1/p + 1/q = 1 + 1/d` (there `p_1 = p < d` because `1/p = 1/d + 1/q' > 1/d`, and the Hardy–Littlewood–Sobolev inequality is used at its exact exponent, which is allowed since `p > 1`).
3. In Proposition B': Lemma 1 for the rough kernel `K 1_{|x-y|>δ}` (only the size condition is used), and the passage from `T_δ` to `T^δ` through maximal truncations, not through testing conditions (Remark 2).
4. The use of Fubini's theorem in Lemma 2 and in (3): the kernel is bounded, and `b_Q` is integrable with bounded support.

## 8. Proposed sheet text (LaTeX)

```latex
\section{Our progress}
\begin{theorem*}
Let $T$ be as above and let $p,q\in(1,\infty)$ with $\frac1p+\frac1q\le 1+\frac1d$. If $T$ has a $(p,q')$-accretive system and
$T^*$ has a $(q,p')$-accretive system, not necessarily buffered, then $T$ is bounded on $L^2(\R^d)$, with norm controlled by
$d,\alpha,p,q$ and the implied constants. For $d=1$ this covers all $p,q\in(1,\infty)$. The same holds for the truncations
$T_\delta f(x)=\int_{|x-y|>\delta}K(x,y)f(y)\,dy$, uniformly in $\delta>0$.
\end{theorem*}
\begin{proof}[Proof in brief]
Let $\eta$ be a Lipschitz function with $\eta=0$ on $\{\operatorname{dist}(x,Q^c)\le\theta\ell(Q)/2\}$, $\eta=1$ on
$\{\operatorname{dist}(x,Q^c)\ge\theta\ell(Q)\}$ and $|\nabla\eta|\le 2/(\theta\ell(Q))$. For small $\theta$ the mean value of $\eta b_Q$
is at least $\frac12$. On $Q$ we have $|T(\eta b_Q)-\eta Tb_Q|\lesssim\ell(Q)^{-1}\int_Q|x-y|^{1-d}|b_Q(y)|\,dy$, and by the
Hardy--Littlewood--Sobolev inequality the normalized $L^{q'}(Q)$ norm of the right side is $O(1)$ as soon as
$\frac1p-\frac1d\le\frac1{q'}$. On $2Q\setminus Q$ the function $T(\eta b_Q)$ is bounded, because $\eta b_Q$ vanishes near
$\partial Q$. So $\eta b_Q$, divided by its mean value, is a \emph{buffered} accretive system, and
\cite[Theorem~2.10]{HN20} applies.
\end{proof}
\noindent\textbf{Novelty and credit.} We found no earlier removal of the buffer in this range. The range known before was
$p,q\in(1,2]$, $\frac1p+\frac1q<1+\frac1{d\max\{p,q\}}$ \cite{MMT18,MMP26}. The proof uses the buffered theorem of Hyt\"onen and
Nazarov \cite{HN20} as a black box.

\noindent\textbf{What remains.} $d\ge2$ and $\frac1p+\frac1q>1+\frac1d$.
```

Bibliography entries (checked against arXiv and Crossref data already in the sheet): [HN20], [MMT18], [MMP26] as in `problem.tex`. No new entries are needed.

---

## Errata after the audit (21 December 2026, Pacific time)

The text above is unchanged. Source: `audit_hostile_A.md`, Section 7.

1. *Section 2, remark after Lemma 1.* That estimate (4) fails for larger `1/p + 1/q` does not yet show that this cut-off cannot give more, because Lemma 1 also uses `1_Q S b ∈ L^{q'}`. The statement of the remark is true. Example: let `φ, β >= 0` be even bumps, let `x_0` lie in the layer where `η` is affine with gradient parallel to `e_1`, and let `K_S(x,y) = r^{-d} φ((x-x_0)/r) ((y-x_0)_1/r) φ((y-x_0)/r)` (a standard kernel, uniformly in `r`) and `b = 1_Q + r^{-d/p} β((x-x_0)/r)`. Then `S b = 0` on `Q`, but `|S(ηb)| ≈ r^{1-d/p}` on a ball of radius `r`, and the `L^{q'}` norm of this is of order `r^{1-d/p+d/q'}`, which is unbounded as `r → 0` if `1/p + 1/q > 1 + 1/d`.
2. *Section 8 (sheet text).* Superseded. The sheet states Theorem 1 of `constructor_A2.md`, which contains Proposition B.
3. *Numbers of theorems in [HN]* are those of arXiv version 2. In version 1 the main theorem has an additional hypothesis.
