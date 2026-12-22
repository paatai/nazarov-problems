Curated by Paata Ivanisvili

# N049, Part 2. Local Tb theorem without buffering: full solution in dimensions 1 and 2, and the range 1/p + 1/q <= d/(d-1) for d >= 3

Problem: N049 (Hofmann's local Tb problem without buffering, super-duality range). Constructor A.
Started Monday 21 December 2026, 20:26 PT; Part 2 begun 20:50 PT. The discussion of the Hytönen–Nazarov hypotheses is in `constructor_A.md` (Part 1).

**Status: PROVED for `d = 1, 2` (all `p, q`), PARTIAL for `d >= 3`; plus a rigorous limit of the method for `d >= 3`.**
Theorem 1: the unbuffered conditions `b_Q ∈ L^p`, `1_Q T b_Q ∈ L^{q'}`, `b_Q ∈ L^q`, `1_Q T* b_Q ∈ L^{p'}` (one dyadic grid, usual normalizations, `K` bounded qualitatively as in the source) imply that `T` is bounded on `L^2(R^d)` if `d <= 2` (all `p, q ∈ (1,∞)`), and if `d >= 3` and `1/p + 1/q <= d/(d-1)`. So Hofmann's problem without buffering is solved affirmatively in dimensions one and two. The proof is self-contained apart from the published theorem of Hytönen and Nazarov on maximal truncations [HN, Theorem 2.13].
Proposition 4: for `d >= 3` and `1/p + 1/q > d/(d-1)` the central lemma (a cut-off adapted to the two test functions, estimated by absolute values) is false. So in that range a new idea is needed; the theorem itself is neither proved nor disproved there.

---

## Box: Claims

**Setting.** `D` = standard dyadic cubes of `R^d` (one fixed grid). `K` is a standard Calderon–Zygmund kernel with constant `C_K` and exponent `α ∈ (0,1]`:
`|x-y|^d |K(x,y)| <= C_K`, and `|x-y|^{d+α} ( |K(x,y)-K(x',y)| / |x-x'|^α + |K(x,y)-K(x,y')| / |y-y'|^α ) <= C_K` if `|x-x'| + |y-y'| < |x-y|/2`. As in Hytönen–Nazarov, `K` is bounded *qualitatively* (the number `sup|K|` enters no estimate). `T f(x) = ∫ K(x,y) f(y) dy`, and `T*` has kernel `K(y,x)`.
A *`(p,u)`-accretive system for `T` with constant `A`* is a family `{b_Q}_{Q∈D}` with `supp b_Q ⊂ Q`, `⨍_Q b_Q = 1`, `(⨍_Q |b_Q|^p)^{1/p} <= A`, `(⨍_Q |T b_Q|^u)^{1/u} <= A` (no buffer: the last average is over `Q`, not over `2Q`).

**Theorem 1.** *Let `d >= 1`, `p, q ∈ (1,∞)`, and, if `d >= 3`, let `1/p + 1/q <= d/(d-1)`. Suppose that `T` has a `(p,q')`-accretive system and `T*` has a `(q,p')`-accretive system, not necessarily buffered, both with constant `A`. Then `||T||_{L^2→L^2} <= C(d, α, p, q, C_K, A)`. In particular, for `d = 1` and `d = 2` this holds for all `p, q ∈ (1,∞)`.*

**Proposition 2 (Cotlar inequality without buffer).** *Under the same condition on `p, q, d`, let `{β_R}_{R∈D}` be a `(q,p')`-accretive system for `T*` with constant `A`. Let `Q ∈ D` and `b ∈ L^p` with `supp b ⊂ Q`. Then for every `x_0 ∈ Q`*

`T_# b(x_0) := sup_{ε>0} |∫_{|x_0-y|>ε} K(x_0,y) b(y) dy| <= C [ M_p b(x_0) + M_{q'}(1_Q T b)(x_0) ]`,   `C = C(d,α,p,q,C_K,A)`.

(`M` = maximal operator over cubes containing the point, `M_r f = (M|f|^r)^{1/r}`.)

**Lemma 3 (cut-off adapted to two functions).** *Let `d >= 1`, `p, q ∈ (1,∞)`, `1/p + 1/q > 1`, and `1/p + 1/q <= d/(d-1)` if `d >= 3`. For every `κ ∈ (0,1)` there is `C = C(d,p,q,κ)` such that the following holds. Let `R ∈ D`, `f ∈ L^p(3R)`, `g ∈ L^q(R)`, `f, g >= 0`, `⨍_{3R} f^p <= 1`, `⨍_R g^q <= 1`. Then there is a Lipschitz function `η : R^d → [0,1]` with `η = 0` outside `R`, `|{x ∈ R : η(x) ≠ 1}| <= κ|R|`, and*

`∫_{3R} ∫_R f(x) g(y) |η(x)-η(y)| |x-y|^{-d} dy dx <= C |R|`.   (1)

**Proposition 4 (limit of the method).** *Let `d >= 3` and `1/p + 1/q > d/(d-1)`. For every `M` there are `f ∈ L^p(3R)`, `g ∈ L^q(R)`, `f, g >= 0`, with normalized norms at most `1`, such that every measurable `η : R^d → [0,1]` with `η = 0` outside `R = [0,1)^d` satisfies `∫_{3R}∫_R f(x)g(y)|η(x)-η(y)||x-y|^{-d} dy dx >= M∫_R η`.*

---

## Claim ledger

| Claim | Tag |
|---|---|
| Lemma 3 | [proved] |
| Proposition 2 | [proved] |
| Theorem 1 (`d = 1, 2`: all `p, q`; `d >= 3`: `1/p+1/q <= d/(d-1)`) | [proved], given the published theorem [HN, Theorem 2.13] |
| Same statement for truncations `T_δ`, uniformly in `δ` | [proved], given [HN, Theorem 2.13] |
| Proposition 4 | [proved] |
| Theorem 1 for `d >= 3`, `1/p+1/q > d/(d-1)` | open (not claimed) |
| Behaviour of the cut-off of Lemma 3 on discretized examples in `d = 2` | [numerical], Section 9 |

---

## 1. Proof of Lemma 3

**Idea.** The left side of (1) is the capacity of the cut described by `η` in a network with conductances `f(x)g(y)|x-y|^{-d}`. A cut that separates the middle of `R` from `R^c` can go around all places where `f` and `g` are large, unless these places connect the middle of `R` with `R^c`; for that they need a total length (sum of diameters) of order one. So we measure the distance to `R^c` in the metric in which the bad places have diameter zero.

*Proof.* By translation and scaling `R = [0,1)^d` (then `D` is mapped to itself, and both sides of (1) scale like `ℓ(R)^d`). Write `σ = 1/p + 1/q > 1`, `D_k = {P ∈ D : ℓ(P) = 2^{-k}}`; for `P ∈ D` let `λP` be the *closed* cube concentric with `P` of side `λℓ(P)`. Put

`F = f^p 1_{3R} + g^q 1_R`, so `∫F <= 3^d + 1`, `f 1_{3R} <= F^{1/p}`, `g 1_R <= F^{1/q}`.

**Step 1 (bad cubes).** Let `L >= 1`, to be fixed. Call `P ∈ ∪_{k>=0} D_k` *bad* if `∫_{3P} F >= L ℓ(P)`, otherwise *good*. In each `D_k` there are finitely many bad cubes. Go through the scales `k = 0, 1, 2, …` and choose at the scale `k` a maximal family of bad cubes `P ∈ D_k` for which the cubes `3P` are pairwise disjoint and disjoint from all `3P'` with `P'` chosen before. Let `P_1, P_2, …` be all chosen cubes. The cubes `3P_i` are disjoint, so

`Σ_i diam(9P_i) = 9√d Σ_i ℓ(P_i) <= 9√d L^{-1} Σ_i ∫_{3P_i} F <= 9√d (3^d+1)/L =: ϑ`.   (2)

If `P` is bad, then `3P` meets some `3P_i` with `ℓ(P_i) >= ℓ(P)`. A point of `3P` is at distance at most `3ℓ(P) <= 3ℓ(P_i)` (in the norm `|·|_∞`) from a point of `3P_i`, hence at distance at most `4.5 ℓ(P_i)` from the centre of `P_i`. So

every bad `P` satisfies `3P ⊂ 9P_i` for some `i`.   (3)

**Step 2 (the function `η`).** Let `E = ∪_i 9P_i`. For `x ∈ R^d` let `u(x)` be the infimum of `length(γ \ E) = ∫_{γ^{-1}(E^c)} |γ'(t)| dt` over all polygonal paths `γ : [0,1] → R^d` from `x` to a point of `R^c`. Then:

(i) `|u(x)-u(y)| <= |x-y|` (add the segment `[x,y]` to a path);
(ii) `u` is constant on every `9P_i` (the segment between two points of `9P_i` lies in `E`);
(iii) `u = 0` on `R^c`;
(iv) `u(x) >= dist(x,R^c) - ϑ`.

For (iv), let `γ` be a path from `x` to `z ∈ R^c` and `h(t) = |γ(t)-x|`. The interval `[0, dist(x,R^c)]` is contained in `h([0,1])`, hence in `h(γ^{-1}(E^c)) ∪ ∪_i h(γ^{-1}(9P_i))`. The first set has measure at most `∫_{γ^{-1}(E^c)} |h'| dt <= length(γ\E)`. The set `h(γ^{-1}(9P_i))` is contained in `{|w-x| : w ∈ 9P_i}`, an interval of length at most `diam(9P_i)`. So `dist(x,R^c) <= length(γ\E) + ϑ`.

Let `η = min(1, u/ϑ)`. Then `η = 0` outside `R`, `η` is Lipschitz with constant `1/ϑ`, `η` is constant on every `3P` with `P` bad (by (3) and (ii)), and `η(x) = 1` if `dist(x,R^c) >= 2ϑ`. Hence `|{x ∈ R : η(x) ≠ 1}| <= 4dϑ`. Fix `L = L(d,κ)` so large that `4dϑ <= κ`. From now on `L` and `ϑ` are constants that depend only on `d` and `κ`.

**Step 3 (reduction of (1) to a sum over good cubes).** The pairs `(x,y)` with `|x-y|_∞ > 1` contribute at most `∫_{3R} f ∫_R g <= 3^d` to (1). Let `x ≠ y`, `2^{-k-1} < |x-y|_∞ <= 2^{-k}`, `k >= 0`, and let `P ∈ D_k` contain `x`. Then `x, y ∈ 3P`. If `P` is bad, `η(x) = η(y)`. If `P` is good, `|η(x)-η(y)| <= √d 2^{-k}/ϑ`. Therefore

`∫_{3R}∫_R f(x)g(y)|η(x)-η(y)||x-y|^{-d} dy dx <= 3^d + C Σ_{k>=0} Σ_{P∈D_k good} ℓ(P)^{1-d} ∫_{3P} F^{1/p} ∫_{3P} F^{1/q}`.   (4)

**Step 4 (one good cube).** Let `P` be good, `ℓ = ℓ(P) <= 1`, `s = ℓ^{-(d-1)}`, so `ℓ/s = ℓ^d`. For `j ∈ Z` let `E_j = {x ∈ 3P : 2^j s <= F(x) < 2^{j+1} s}`, `μ_j = ∫_{E_j} F`. Then `|E_j| <= 2^{-j}s^{-1}μ_j`, and since `|E_j| <= (3ℓ)^d` and `μ_j <= ∫_{3P}F < Lℓ`,

`|E_j| <= 3^d L ℓ^d min(1, 2^{-j})`.   (5)

Now `∫_{3P} F^{1/p} ∫_{3P} F^{1/q} <= 4 s^σ Σ_{i,j} 2^{i/p + j/q} |E_i||E_j|`. In every term we estimate one of the two measures by `2^{-i}s^{-1}μ_i` (or `2^{-j}s^{-1}μ_j`) and the other by (5). With `C = C(p,q)·3^d`:

- *`i >= 0`, all `j`:* use `μ_i`. Since `Σ_j 2^{j/q} min(1,2^{-j}) <= C`, the sum is at most `C L ℓ^d s^{-1} Σ_{i>=0} 2^{-i/p'} μ_i`.
- *`j >= 0`, `i < 0`:* use `μ_j`. The sum is at most `C L ℓ^d s^{-1} Σ_{j>=0} 2^{-j/q'} μ_j`.
- *`j <= i < 0`:* use `μ_i`. Since `Σ_{j<=i} 2^{j/q} <= C 2^{i/q}` and `1/q - 1/p' = σ-1`, the sum is at most `C L ℓ^d s^{-1} Σ_{i<0} 2^{i(σ-1)} μ_i`.
- *`i < j < 0`:* use `μ_j`. In the same way the sum is at most `C L ℓ^d s^{-1} Σ_{j<0} 2^{j(σ-1)} μ_j`.

With `c = min(1/p', 1/q', σ-1) > 0` and `ω(t) = min(t,1/t)^c` we obtain

`∫_{3P} F^{1/p} ∫_{3P} F^{1/q} <= C L ℓ^d s^{σ-1} Σ_j 2^{-c|j|} μ_j <= C L ℓ^{d-(d-1)(σ-1)} ∫_{3P} F ω(F/s)`   (`F/s = F ℓ(P)^{d-1}`).   (6)

**Step 5 (summation).** By (6) the term of `P` in (4) is at most `C L ℓ(P)^{e} ∫_{3P} F ω(F ℓ(P)^{d-1})` with `e = 1 - (d-1)(σ-1) = d - (d-1)σ`. By hypothesis `e >= 0` (for `d = 2` because `σ < 2`; for `d = 1` we have `e = 1`). The cubes `3P`, `P ∈ D_k`, cover almost every point `3^d` times. So the double sum in (4) is at most

`C L Σ_{k>=0} 2^{-ke} ∫ F(x) ω(F(x) 2^{-k(d-1)}) dx`.

If `d = 1`, then `e = 1`, `ω <= 1`, and the sum is at most `2CL∫F`. If `d >= 2`, then `2^{-ke} <= 1` and `Σ_{k∈Z} ω(t 2^{-k(d-1)}) <= C(c)` for every `t > 0`, and the sum is at most `C L ∫F`. In both cases (1) follows, since `∫F <= 3^d+1`. ∎

**Remark.** For `d >= 3` the condition `1/p + 1/q <= d/(d-1)` in Lemma 3 cannot be dropped: see Proposition 4 in Section 4. (An earlier version of this file argued with a single thin wire. That argument was wrong: a thin wire can be cut out of `R` at a small cost. The correct example in Section 4 is a dense grid of wires with a power profile around them.)

---

## 2. Proof of Proposition 2

Let `σ = 1/p + 1/q`. If `σ > 1`, put `p_1 = p`, `q_1 = q`. If `σ <= 1`, choose `p_1 ∈ (1,p]`, `q_1 ∈ (1,q]` with `1 < 1/p_1 + 1/q_1 < d/(d-1)`. Lemma 3 will be applied with the exponents `p_1, q_1`.

Fix `x_0 ∈ Q` and `ε > 0`. If `ε >= diam Q`, then `T_ε b(x_0) = 0`. Let `ε < diam Q`, and let `R ∈ D` be the cube with `x_0 ∈ R` and `ε/8 < diam R <= ε/4`. Then `ℓ(R) < ℓ(Q)`, so `R ⊂ Q`. Every point of `3R` has distance at most `2 diam R <= ε/2` from `x_0`.

**Step 1.** For every `x ∈ R`

`|T_ε b(x_0) - T(b 1_{(3R)^c})(x)| <= C M b(x_0)`.   (7)

Indeed the difference is `∫_{|x_0-y|>ε} (K(x_0,y)-K(x,y)) b(y) dy - ∫_{(3R)^c ∩ B(x_0,ε)} K(x,y) b(y) dy`. In the first integral `|x-x_0| <= ε/4 < |x_0-y|/2`, and the smoothness of `K` gives the bound `C ε^α ∫_{|x_0-y|>ε} |x_0-y|^{-d-α}|b(y)| dy <= C M b(x_0)`. In the second `|x-y| >= ℓ(R) >= ε/(8√d)`, so `|K(x,y)| <= Cε^{-d}`.

**Step 2.** Let `m = M_p b(x_0)`; we may assume `0 < m < ∞`. Put `f = |b|/m` on `3R` and `g = |β_R|/A`. Then `⨍_{3R} f^p <= 1` and `⨍_R g^q <= 1`, hence also `⨍_{3R} f^{p_1} <= 1`, `⨍_R g^{q_1} <= 1`. Let `η` be the function of Lemma 3 for `f, g`, the exponents `p_1, q_1` and a number `κ = κ(q,A)` with `A κ^{1/q'} <= 1/2`. Then `|∫_R (1-η)β_R| <= A|R|^{1/q}(κ|R|)^{1/q'} <= |R|/2`, so `|∫ηβ_R| >= |R|/2`.

Multiply (7) by `η(x)β_R(x)` and integrate over `x ∈ R`. Since `∫_R|β_R| <= A|R|`,

`(|R|/2) |T_ε b(x_0)| <= C A|R| M b(x_0) + | ∫_R ηβ_R T(b 1_{(3R)^c}) |`,   (8)

`∫_R ηβ_R T(b1_{(3R)^c}) = ∫_R ηβ_R T b - ∫_R ηβ_R T(b1_{3R}) =: I_1 - I_2`.

**Step 3.** Since `R ⊂ Q`, Hölder's inequality gives `|I_1| <= ||β_R||_q ||1_R T b||_{q'} <= A|R| M_{q'}(1_Q T b)(x_0)`.

**Step 4.** All integrals converge absolutely (`K` is bounded, `b` and `β_R` are integrable with bounded support). By Fubini's theorem

`I_2 = ∫_{3R} b(x) ∫_R K(y,x) η(y) β_R(y) dy dx = ∫_R b η T*β_R dx + ∫_{3R} b(x) ∫_R K(y,x) (η(y)-η(x)) β_R(y) dy dx`,

where we used `η = 0` outside `R` in the first term. The first term is at most `||1_R b||_p ||1_R T*β_R||_{p'} <= C m|R|^{1/p} A|R|^{1/p'}`: only the *unbuffered* testing condition for `β_R` is used. By the size condition for `K` and Lemma 3 the second term is at most

`C_K m A ∫_{3R}∫_R f(x)g(y)|η(x)-η(y)||x-y|^{-d} dy dx <= C m |R|`.

Together with (8): `|T_ε b(x_0)| <= C [M_p b(x_0) + M_{q'}(1_Q T b)(x_0)]`, with `C` independent of `ε`. ∎

---

## 3. Proof of Theorem 1

Let `{b^1_Q}` be the `(p,q')`-accretive system for `T` and `{b^2_Q}` the `(q,p')`-accretive system for `T*`. By Proposition 2 with `b = b^1_Q` and `β_R = b^2_R`,

`1_Q T_# b^1_Q <= C [ M_p b^1_Q + M_{q'}(1_Q T b^1_Q) ]`.

By the weak type inequalities of `M_p : L^p → L^{p,∞}` and `M_{q'} : L^{q'} → L^{q',∞}` and by the testing conditions, `|Q|^{-1/s} ||1_Q T_# b^1_Q||_{L^{s,∞}} <= C` with `s = min(p,q')`. So for `0 < u < s` the family `{b^1_Q}` is a `(p,u)`-accretive system for `T_#`.

The hypotheses are symmetric: `T*` has the kernel `K(y,x)`, which is standard with the same constants, `{b^2_Q}` is a `(q,p')`-accretive system for `T*`, and `{b^1_R}` is a `(p,q')`-accretive system for `(T*)* = T`. So Proposition 2 applies with `(T,p,q)` replaced by `(T*,q,p)`, and `{b^2_Q}` is a `(q,u)`-accretive system for `(T*)_#`, `0 < u < min(q,p')`.

Both families are `(min(p,q),u)`-accretive systems, for `T_#` and `(T*)_#`, with a common `u > 1`. By the main theorem of Hytönen and Nazarov [HN, Theorem 2.13] (which needs no buffer: only `1_Q T_# b^1_Q` and `1_Q (T*)_# b^2_Q` enter), `||T||_{2→2} <= C(d,α,p,q,C_K,A)`.

*Remark on the qualitative norm.* The proof of [HN, Theorem 2.13] absorbs a small multiple of `||T||_{2→2}`, so it needs `||T||_{2→2} < ∞` qualitatively. A bounded kernel does not guarantee this. As in Part 1, Remark 3, one truncates at infinity: with `χ` smooth and non-increasing, `χ = 1` on `[0,1]`, `χ = 0` on `[2,∞)`, the operators `T^N` with kernels `K(x,y)χ(|x-y|/N)` have standard kernels with constants `<= C·C_K`, are bounded on `L^2` by Schur's test, and satisfy `(T^N)_# f <= 2 T_# f` and `((T^N)*)_# f <= 2 (T*)_# f` pointwise (every truncation of `T^N` is an average of differences of two truncations of `T`). So the systems above are accretive systems for `(T^N)_#` and `((T^N)*)_#` with constants independent of `N`, Theorem 2.13 gives `||T^N|| <= C`, and `N → ∞` gives the claim (pointwise convergence on compactly supported `L^2` functions and Fatou's lemma). ∎

**Truncations.** The statement of Proposition B' of Part 1 (operators `T_δ` with the rough truncation of a standard kernel, constants independent of `δ`) holds in the range of Theorem 1, with the same proof: in the proof of Proposition 2 the smoothness of the kernel is used only for `|x-y| >= ℓ(R)`, and the commutator term uses only the size of the kernel. For `T_δ` one takes `ε >= 8√d δ` first, exactly as in Lemma 2 of Part 1. As explained in Part 1, Section 4, the kernel has to be bounded qualitatively (Fubini's theorem in Step 4 of the proof of Proposition 2).

---

## 4. The limit of the method: for `d >= 3` the cut-off lemma fails beyond `d/(d-1)`

**Proposition 4.** *Let `d >= 3`, `p, q ∈ (1,∞)` and `σ = 1/p + 1/q > d/(d-1)`. Let `R = [0,1)^d`. For every `M < ∞` there are `f ∈ L^p(3R)`, `g ∈ L^q(R)`, `f, g >= 0`, `⨍_{3R} f^p <= 1`, `⨍_R g^q <= 1`, such that for **every** measurable `η : R^d → [0,1]` with `η = 0` outside `R`*

`∫_{3R}∫_R f(x) g(y) |η(x)-η(y)| |x-y|^{-d} dy dx >= M ∫_R η`.   (9)

So no cut-off with `∫_R η >= 1/2` satisfies (1) with a constant independent of `f, g`; the same is true under the weaker requirement `∫_R η g >= c` that the proof of Proposition 2 needs (since `∫_R ηg <= (∫_R η)^{1/q'}`). Consequently, for `d >= 3` and `σ > d/(d-1)` a proof along the lines of Proposition 2 has to use the cancellation of the kernel or the testing conditions at intermediate scales, not only sizes. This is a limit of the method, **not** a counterexample to the theorem.

**Idea.** The left side of (9) is a cut in a network with conductances `W(x,y) = f(x)g(y)|x-y|^{-d}`. We take a grid of lines ("wires") that cross `R` from face to face, at mutual distance `h`, and `F = f^p = g^q ≈ (h/dist(x,wires))^a` with `d/σ < a < d-1`. Because `a < d-1`, `F` has bounded integral; because `aσ > d`, the thin core of a wire is a superconductor, so `η` must be small on it. Near a wire, `η` must then rise to `1`; the closer to the core this happens, the more it costs (short-range pairs), and the farther from the core, the more the removed tubes interact with the rest of `R` through the long-range pairs, of which there are `≈ log(1/h)` dyadic scales. The best compromise costs a positive power of `log(1/h)`. We prove this by constructing a flow (the dual problem).

*Proof.* **Step 0 (duality).** Let `W(x,y) = f(x)g(y)|x-y|^{-d} 1_{3R}(x) 1_R(y)`. Suppose `Φ` is a bounded function on `R^d×R^d` with bounded support, antisymmetric, with `|Φ(x,y)| <= W(x,y) + W(y,x)`, and with `∫ Φ(x,y) dy = Λ` for a.e. `x ∈ R`. Then for every measurable `η : R^d → [0,1]` that vanishes outside `R`

`2Λ ∫_R η = ∫∫ Φ(x,y)(η(x)-η(y)) dx dy <= ∫∫ (W(x,y)+W(y,x)) |η(x)-η(y)| dx dy = 2 ∫_{3R}∫_R f(x)g(y)|η(x)-η(y)||x-y|^{-d} dy dx`,   (10)

by antisymmetry and because `η = 0` where the divergence of `Φ` is not `Λ`. So it suffices to construct such a flow with `Λ >= M`.

**Step 1 (the functions).** Fix `a` with `d/σ < a < d-1` and put `A = aσ-(d-1) > 0`, `b = d-1-a/q > 0`. Let `h = 2^{-m}`; for `z ∈ Z = hZ^{d-1} + (h/2)(1,…,1)` let the wire be `R × {z}`. Write `x = (x_1,x')`, `t(x) = min_{z∈Z}|x'-z|`, and let `t_k = 2^{-k-1}h`, `δ = t_K` (`K` large, fixed last). Let `F(x) = min((h/t(x))^a, (h/δ)^a)` on `3R`. Divide space into *blocks*: in the cell `{|x'-z|_∞ <= h/2}`, level `0` is `{|x'-z| >= h/4}` with axial intervals of length `s_0 = h`; level `k`, `1 <= k < K`, is `{t_k/2 <= |x'-z| < t_k}` with axial intervals of length `s_k = t_k`; level `K` (the core) is `{|x'-z| < δ}` with axial intervals of length `s_K = δ`. Axial intervals are `[is_k,(i+1)s_k)`. The blocks inside `R` tile `R` up to a null set. A block of level `k` has diameter `<= C t_k` (`<= Ch` for `k = 0`) and volume `≈ t_k^d` (`≈ h^d` for `k=0`), and there `c F_k <= F <= C F_k`, `F_k = (h/t_k)^a` for `k >= 1`, `F_0 = 1`. Here and below `c, C` depend only on `d, p, q, a`. Since `a < d-1`, `∫_{3R} F <= C Σ_k 2^{k(a-d+1)} <= C`. Let `f = c_1 F^{1/p}` on `3R`, `g = c_1F^{1/q}` on `R`, with `c_1` so small that the norms are at most `1`.

**Step 2 (long-range collection).** Fix `k_0 ∈ {1,…,K-2}` and put `V = (t_{k_0}/h)^{d-1}`, the volume fraction of level `k_0` up to constants. Let `𝓛` be the set of dyadic `ℓ` with `C_0h <= ℓ <= 1/8`, `L_h = |𝓛| >= log_2(1/h) - C`. For a block `B ⊂ R` and `ℓ ∈ 𝓛` let `T_ℓ(B)` be the set of blocks `B' ⊂ R` of level `k_0` with `ℓ <= dist(B,B') <= 2ℓ`. If `C_0` is large, `R` contains a cube of side `cℓ` all of whose points have distance between `5ℓ/4` and `7ℓ/4` from `B`; it contains `>= c(ℓ/h)^d` products of a cell and an axial interval of length `h`, each with level-`k_0` volume `≈ V h^d`. So `|∪T_ℓ(B)| >= cℓ^dV`. Every block `B ⊂ R` (of any level) sends, for each `ℓ ∈ 𝓛`, the amount `Λ|B||B'|/(L_h |∪T_ℓ(B)|)` to each `B' ∈ T_ℓ(B)`; so it sends `Λ|B|` in total.
For `x ∈ B`, `y ∈ B' ∈ T_ℓ(B)` we have `|x-y| <= 3ℓ`, `f(x) >= c`, `g(y) >= cF_{k_0}^{1/q}`, hence `W(x,y) >= c (h/t_{k_0})^{a/q} ℓ^{-d}`, while the density of the flow on `B×B'` is at most `Λ/(cL_hℓ^dV)` per direction and scale. Since `V (h/t_{k_0})^{a/q} = (t_{k_0}/h)^b = 2^{-(k_0+1)b}`,

the flow uses at most a fraction `C Λ 2^{k_0 b}/L_h` of the capacity.   (11)

The total inflow into a block `B'` of level `k_0` is at most `Σ_{ℓ∈𝓛} Λ|B'|·Cℓ^d/(L_h c ℓ^d V) <= CΛ|B'|/V`. Per unit axial length of a wire this is at most `CΛ t_{k_0}^{d-1}/V = CΛh^{d-1}`.

**Step 3 (radial transport).** Every block of level `k_0` passes the inflow from Step 2 to the blocks of level `k_0+1` of the same wire whose axial intervals lie in its own, in proportion to their length; every block of level `k`, `k_0 < k < K`, passes what it receives from level `k-1` on to level `k+1` in the same way. By conservation the flow from level `k` to level `k+1` is at most `CΛh^{d-1}` per unit axial length for all `k_0 <= k < K`. For `x` in a block of level `k >= 1` and `y` in an adjacent block of level `k+1` we have `|x-y| <= 3t_k`, `W(x,y) >= cF_k^σ t_k^{-d}`, and the flow density is at most `CΛh^{d-1}s_{k+1}/(|B||B'|) <= CΛh^{d-1}t_k^{1-2d}`. The ratio is at most `CΛ (t_k/h)^{aσ-(d-1)} <= CΛ 2^{-k_0A}`:

the flow uses at most a fraction `CΛ2^{-k_0A}` of the capacity.   (12)

**Step 4 (axial transport in the cores).** The core blocks of a wire inside `R` pass everything they receive in the direction of decreasing `x_1`, from one core block to the next, and the last one (at `x_1 = 0`) passes it to the core block `{x_1 ∈ [-δ,0)}` of the same wire, which lies in `3R \ R`. The flow through each of these steps is at most `CΛh^{d-1}`. For `x, y` in adjacent core blocks, at least one of them in `R`, `|x-y| <= 4δ` and `W(x,y) + W(y,x) >= c(h/δ)^{aσ}δ^{-d}`; the flow density is at most `CΛh^{d-1}δ^{-2d}`. So the flow uses at most a fraction `CΛ h^{d-1-aσ} δ^{aσ-d}` of the capacity, which tends to `0` as `δ → 0` with `h` and `k_0` fixed, because `aσ > d`.   (13)

**Step 5 (conclusion).** Every block in `R` sends `Λ|B|` in Step 2 and passes on whatever it receives, so its net outflow is `Λ|B|`: `∫Φ(x,y)dy = Λ` for a.e. `x ∈ R`, where `Φ` is the sum of all flows, spread uniformly over pairs of blocks and antisymmetrized. The pairs of blocks used in Step 2 are at distance `>= C_0h > 0`, those used in Steps 3 and 4 are adjacent and of different types, so the three kinds of flow do not share pairs. Hence `|Φ| <= W(x,y) + W(y,x)` if `Λ = c_0 min(L_h 2^{-k_0b}, 2^{k_0A})` with `c_0` small, by (11), (12), and if `δ` is small enough, by (13). Choose `k_0` with `2^{k_0(A+b)} ≈ L_h`. Then `Λ >= c L_h^{A/(A+b)} → ∞` as `h → 0`. By (10), `∫_{3R}∫_R f(x)g(y)|η(x)-η(y)||x-y|^{-d} dy dx >= Λ∫_Rη` for all admissible `η`. ∎

*Check against Lemma 3.* For `σ <= d/(d-1)` there is no `a` with `d/σ < a < d-1`, so the construction is impossible, as it must be. For `d = 2` the condition `σ > 2` never holds.

---

## 5. How this bears on N049

- The sheet asks: let `p, q ∈ (1,∞)` with `1/p + 1/q > 1`; do unbuffered `(p,q')`- and `(q,p')`-accretive systems for `T` and `T*` imply that `T` is bounded on `L^2(R^d)` with norm controlled by the implied constants? **Theorem 1 answers yes for `d = 1` and `d = 2`, for all exponents, and for `d >= 3` when `1/p + 1/q <= d/(d-1)`.**
- *What was known.* Sub-duality `1/p + 1/q <= 1`: Auscher–Yang, Auscher–Routin. Beyond duality without buffer: Martikainen–Mourgoglou–Tolsa (antisymmetric kernels) and Merlo–Mourgoglou–Puliatti (general kernels), for `p, q ∈ (1,2]` and `1/p + 1/q < 1 + 1/(d max{p,q})`. Merlo–Mourgoglou–Puliatti describe this as solving Hofmann's problem "in `R` for `p,q ∈ (1,2]`".
- *What is new.* For `d = 1`: pairs with `max{p,q} > 2` and `1/p + 1/q > 1` (for `p, q <= 2` the range agrees with theirs; the proof is new and works with one dyadic grid). For `d = 2`: everything outside `p, q <= 2`, `1/p + 1/q < 1 + 1/(2 max{p,q})`; for example all `p = q` in `(1, 3/2]`. For `d >= 3`: the known range is strictly inside `1/p + 1/q <= d/(d-1)`, because `1/(d max{p,q}) < 1/d < 1/(d-1)`.
- *Part 1.* Proposition B (range `1 + 1/d`) is contained in Theorem 1, since `d/(d-1) = 1 + 1/(d-1) > 1 + 1/d`. Its proof is shorter and uses the buffered theorem [HN, Theorem 2.10] instead of [HN, Theorem 2.13].
- *What stays open:* `d >= 3` and `1/p + 1/q > d/(d-1)` (for `p = q` this means `p < 2(d-1)/d`, so `p < 4/3` for `d = 3`). By Proposition 4 the present method stops exactly there.

## 6. Literature

*Read:* as in Part 1, Section 6 (Hytönen–Nazarov, Martikainen–Mourgoglou–Tolsa, Merlo–Mourgoglou–Puliatti v2, Auscher–Routin, Auscher–Yang, Hofmann, Hytönen–Martikainen, Lacey–Vähäkangas, Lacey–Martikainen, and others). *Additional searches for Part 2:* web searches for the removal of the buffer in dimension two, for a Cotlar inequality without buffer beyond duality, and for the exponent `d/(d-1)` in local Tb theorems. No paper with the statement of Theorem 1, Proposition 2 or Lemma 3 was found. The withdrawn preprint Lacey–Vähäkangas, arXiv:1206.2861, claimed the unbuffered statement for all exponents; it was withdrawn because of "a casual use of the classical Cotlar inequality", which is exactly the point where Proposition 2 is needed.

*Relation to earlier methods.* Martikainen–Mourgoglou–Tolsa also prove a Cotlar inequality without buffer, by choosing the cube with a small boundary for `|b_Q|^p`; the test functions must then exist for all cubes, and the cube is chosen for `b_Q` only. Here the cube is fixed (one dyadic grid) and the cut-off inside it is adapted to *both* test functions. The distance with free travel through the bad cubes is, as far as we know, new in this context.

*Verdicts:* Lemma 3, Proposition 2, Theorem 1, Proposition 4: **NEW AS FAR AS WE CAN TELL**. *Credit:* the reduction to maximal truncations and the local Tb theorem for them are due to Hytönen and Nazarov; the idea to replace the buffer by a Cotlar inequality with modified data goes back to Martikainen, Mourgoglou and Tolsa.

## 7. What an auditor should attack hardest

1. The black box [HN, Theorem 2.13]: the hypotheses are `(p_0,u)`-accretive systems for `T_#` and `(T*)_#` without buffer, one dyadic grid, kernel bounded qualitatively; the truncation at infinity in Section 3 supplies the qualitative `L^2` bound.
2. Lemma 3, Step 2 (iv): `u(x) >= dist(x,R^c) - ϑ` (the paths may enter and leave the bad set many times; only the sum of the diameters matters).
3. Lemma 3, Steps 4 and 5: the case `e = 0` (the endpoint `1/p+1/q = d/(d-1)`, `d >= 3`), where summability over scales comes only from the factor `ω`; and `d = 2` with `1/p + 1/q` close to `2`.
4. Proposition 2, Step 4: only the unbuffered testing condition for `T*β_R` on `R` is used; `b` may live outside `R` but inside `3R`.
5. Theorem 1: the exchange of `T` and `T*` (the condition on `p, q` is symmetric).
6. Proposition 4: the capacity estimates (11)–(13), in particular that the long-range pairs are `>= C_0h` apart and are not used elsewhere, and that `δ` is chosen after `h` and `k_0`.

## 8. Proposed sheet text (LaTeX)

```latex
\section{Our progress}
\begin{theorem*}
Let $T$ be as above and let $p,q\in(1,\infty)$; if $d\ge3$, assume moreover $\frac1p+\frac1q\le\frac d{d-1}$. If $T$ has a
$(p,q')$-accretive system and $T^*$ has a $(q,p')$-accretive system, not necessarily buffered, then $T$ is bounded on
$L^2(\R^d)$, with norm controlled by $d,\alpha,p,q$ and the implied constants. In particular, for $d=1$ and $d=2$ the
buffering is redundant for all $p,q\in(1,\infty)$. The same holds for the truncations $T_\delta$, uniformly in $\delta>0$.
\end{theorem*}
\begin{proof}[Proof in brief]
By \cite[Theorem~2.13]{HN20} it suffices to show the Cotlar-type inequality
$1_QT_\#b^1_Q\lesssim M_pb^1_Q+M_{q'}(1_QTb^1_Q)$ on every dyadic cube $Q$ and the dual one. Fix $x_0\in Q$ and a truncation
level comparable to $\ell(R)$, $x_0\in R\subset Q$ dyadic, and test with $\eta b^2_R$ instead of $b^2_R$, where $0\le\eta\le1$
vanishes outside $R$ and equals $1$ on most of $R$. The testing condition for $T^*b^2_R$ on $R$ controls everything except
$\int_{3R}\int_R|b^1_Q(x)||b^2_R(y)||\eta(x)-\eta(y)||x-y|^{-d}dy\,dx$. Let $F=|b^1_Q|^p1_{3R}+|b^2_R|^q1_R$ (normalized), and call
a dyadic cube $P$ bad if $\int_{3P}F\ge L\ell(P)$. The bad cubes are contained in cubes whose diameters have sum $\lesssim\ell(R)/L$.
Let $\eta$ be a small multiple (cut off at $1$) of the distance to $R^c$ measured along paths that may pass through the bad cubes
for free. Then $\eta$ is constant on bad cubes, and the good cubes at scale $2^{-k}\ell(R)$ contribute at most
$2^{-ke}\int F\,\omega(2^{-k(d-1)}F)$, $e=d-(d-1)(\frac1p+\frac1q)\ge0$, with $\omega(t)=\min(t,1/t)^c$; the sum over $k$ is bounded.
\end{proof}
\noindent\textbf{Limit of the method.} For $d\ge3$ and $\frac1p+\frac1q>\frac d{d-1}$ there are $b^1_Q,b^2_R$ (concentrated near a fine
grid of lines) for which every cut-off $\eta$ makes the double integral arbitrarily large. So a further idea is needed there.

\noindent\textbf{Novelty and credit.} We found no earlier result without buffering beyond $p,q\in(1,2]$,
$\frac1p+\frac1q<1+\frac1{d\max\{p,q\}}$ \cite{MMT18,MMP26}. The proof uses the theorem for maximal truncations of
Hyt\"onen and Nazarov \cite{HN20} as a black box.

\noindent\textbf{What remains.} $d\ge3$ and $\frac1p+\frac1q>\frac d{d-1}$.
```

Bibliography entries needed: [HN20], [MMT18], [MMP26], all already in `problem.tex`.

## 9. Numerical check (evidence only)

Script `code_A/lemma3_check.py`, logs `code_A/lemma3_check_concentrated_p115.log`, `code_A/lemma3_check_concentrated_p140.log` (first runs with less informative examples: `code_A/lemma3_check_p115.log`). In `d = 2`, on an `n×n` grid in `R`, the script computes the left side of (1) (coarea formula with 24 levels, FFT convolutions) for the plain cut-off `min(1, dist(x,R^c)/θ)` of Part 1 and for the cut-off of Lemma 3 (bad cubes with `L = 150`, Dijkstra's algorithm for the path distance, the same `θ = 0.1` in both).

Example "balls": `f` and `g` are concentrated on two touching balls of radius `4/n` on the two sides of one boundary point (the obstruction to Part 1 when `1/p+1/q > 1+1/d = 3/2`).

| `p = q` | `1/p+1/q` | `n` | plain cut-off | cut-off of Lemma 3 |
|---|---|---|---|---|
| 1.15 | 1.739 | 64 / 128 / 256 | 86 / 123 / 144 | 0.001 / 0.002 / 0.005 |
| 1.40 | 1.429 | 64 / 128 / 256 | 15.7 / 14.5 / 11.1 | < 0.001 |

So for `1/p+1/q > 3/2` the plain cut-off grows with the resolution, as Part 1 predicts, and the cut-off of Lemma 3 does not; for `1/p+1/q < 3/2` both stay bounded. Example "wirew" (a wire of width `8/n` that crosses the boundary) gives bounded values for both cut-offs in `d = 2` (for `p = q = 1.15` and `n = 32, …, 256` between 22.8 and 31.5 with decreasing increments; for `p = q = 1.40` decreasing), as it should, since `e = 2 - 1/p - 1/q > 0`. Limitations: finite grids, a discretized kernel near the diagonal, only 24 levels; the values are not used anywhere in the proofs.


---

## Errata after the audit (21 December 2026, Pacific time)

The text above is unchanged. Source: `audit_hostile_A.md`, Section 7. No statement and no proof in Sections 1–4 is affected. Items 1–5 concern the proposed sheet text in Section 8; they are corrected on the sheet.

1. *Proof in brief.* `η` is not a "small multiple" of the path distance `u` but a large one: `η = min(1, u/ϑ)` with `ϑ = C_d/L` small.
2. *Proof in brief.* The condition `∫_{3P} F >= L ℓ(P)` for bad cubes is for `ℓ(R) = 1`; in general the right side is `L ℓ(P) ℓ(R)^{d-1}`. "Normalized" means: scale to `ℓ(R) = 1` and divide `b^1_Q` by `M_p b^1_Q(x_0)`. If `1/p + 1/q <= 1`, the exponents are lowered first.
3. *Truncations.* The testing hypotheses are made on `T_δ` and `(T_δ)*`, not on `T`. For `1/p + 1/q > 1` these are different hypotheses.
4. *Credit.* "Beyond duality" has to be added: for `1/p + 1/q <= 1` the buffer was known to be automatic. For `d = 1` the range known before is all `p, q ∈ (1,2]`.
5. *Limit of the method.* Proposition 4 gives nonnegative functions with normalized norms at most one, not test functions `b^1_Q, b^2_R` of an operator, and it concerns cut-offs with `∫_R η >= |R|/2`.
6. *Section 9, table.* The measure of `{η ≠ 1}` belongs to the table: it is 0.49–0.51 for the cut-off of Lemma 3 and 0.34 for the plain one. The parameter `θ = 0.1` of the script is not the `ϑ` of the lemma (0.85 for `L = 150`).
7. *Numbers of theorems in [HN]* are those of arXiv version 2.
