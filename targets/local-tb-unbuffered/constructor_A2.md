Curated by Paata Ivanisvili

# N049, Part 2. Local Tb theorem without buffering: full solution in dimensions 1 and 2, and the range 1/p + 1/q <= d/(d-1) for d >= 3

Problem: N049 (Hofmann's local Tb problem without buffering, super-duality range). Constructor A.
Started Monday 21 December 2026, 20:26 PT; Part 2 begun 20:50 PT. The discussion of the Hytönen–Nazarov hypotheses is in `constructor_A.md` (Part 1).

**Status of Theorem 1: PROVED.** The unbuffered conditions `b_Q ∈ L^p`, `1_Q T b_Q ∈ L^{q'}`, `b_Q ∈ L^q`, `1_Q T* b_Q ∈ L^{p'}` imply that `T` is bounded on `L^2(R^d)` if `1/p + 1/q <= d/(d-1)`. For `d = 1` and `d = 2` this is all `p, q ∈ (1,∞)`: Hofmann's problem is solved affirmatively, as it was asked, in dimensions one and two. For `d >= 3` the range is larger than that of Part 1 (`1 + 1/(d-1)` instead of `1 + 1/d`).
What happens for `d >= 3` and `1/p + 1/q > d/(d-1)` is discussed in the last sections (work in progress).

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

**Remark (the lemma is sharp).** Let `d >= 3` and `σ = 1/p + 1/q > d/(d-1)`. Let `N_δ` be the `δ`-neighbourhood of a line segment that joins `R^c` with a point near the centre of `R`, or, to defeat all cut-offs with `|{η≠1}| <= κ|R|`, of a bounded number of parallel segments that fill `R` densely enough (depending on `κ`). Let `f = c δ^{-(d-1)/p}` and `g = c δ^{-(d-1)/q}` on `N_δ`. Every admissible `η` changes from `0` to `1` along one of the segments, and the interaction of adjacent pieces of length `δ` gives a lower bound `c' δ^{d-(d-1)σ} → ∞` for the left side of (1). So for `d >= 3` the exponent `d/(d-1)` is the limit of the cut-off method.

---

## 2. Proof of Proposition 2

Let `σ = 1/p + 1/q`. If `σ > 1`, put `p_1 = p`, `q_1 = q`. If `σ <= 1`, choose `p_1 ∈ (1,p]`, `q_1 ∈ (1,q]` with `1 < 1/p_1 + 1/q_1 < d/(d-1)`. Lemma 3 will be applied with the exponents `p_1, q_1`.

Fix `x_0 ∈ Q` and `ε > 0`. If `ε >= diam Q`, then `T_ε b(x_0) = 0`. Let `ε < diam Q`, and let `R ∈ D` be the cube with `x_0 ∈ R` and `ε/8 < diam R <= ε/4`. Then `ℓ(R) < ℓ(Q)`, so `R ⊂ Q`. Also `3R ⊂ B(x_0, ε/2)`, because `diam(R) + diam(R) <= ε/2`.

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

Both families are `(min(p,q),u)`-accretive systems, for `T_#` and `(T*)_#`, with a common `u > 1`. By the main theorem of Hytönen and Nazarov [HN, Theorem 2.13] (which needs no buffer: only `1_Q T_# b^1_Q` and `1_Q (T*)_# b^2_Q` enter), `||T||_{2→2} <= C(d,α,p,q,C_K,A)`. ∎

**Truncations.** The statement of Proposition B' of Part 1 (operators `T_δ` with the rough truncation of a standard kernel, constants independent of `δ`) holds in the range of Theorem 1, with the same proof: in the proof of Proposition 2 the smoothness of the kernel is used only for `|x-y| >= ℓ(R)`, and the commutator term uses only the size of the kernel. For `T_δ` one takes `ε >= 8√d δ` first, exactly as in Lemma 2 of Part 1. As explained in Part 1, Section 4, the kernel has to be bounded qualitatively (Fubini's theorem in Step 4 of the proof of Proposition 2).

