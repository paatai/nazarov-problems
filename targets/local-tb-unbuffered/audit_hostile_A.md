Curated by Paata Ivanisvili

# N049, hostile audit A: the unbuffered local Tb theorem (`constructor_A.md` and `constructor_A2.md`)

Audit started Monday 21 December 2026, 21:08 PT. All times Pacific.

Versions audited:
- `constructor_A.md`: version 1, md5 `0c5eb61fa8dd79b01fb6e8008470afc0` (read first, 21:09), and version 2, md5 `886af4c809a60e1aaae291c803393457` (21:45). Version 2 withdraws Proposition B''; Lemma 1, Lemma 2, Propositions B and B' and their proofs are the same.
- `constructor_A2.md`: md5 `fd9ab0c1402893e0e6bc044ae6742c45` (21:45). It contains one finished claim, Theorem 1 with Lemma 3 and Proposition 2.
- Source used as a black box: Hytönen–Nazarov, arXiv:1206.0907v2 (TeX source, read in full), "HN" below. Numbers of HN are those of arXiv v2.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Part 1, Lemma 1 (Lipschitz cut-off, `1/p+1/q <= 1+1/d`) | VALID |
| Part 1, Proposition B (`K` bounded qualitatively) | VALID, given HN Theorem 2.10 |
| Part 1, Lemma 2 and Proposition B' (truncations `T_δ`) | VALID, given HN Theorem 2.13 |
| Part 1, case `d = 1`, all `p,q ∈ (1,∞)` | VALID |
| Part 1, Proposition B'' (version 1: `T` bounded a priori, unbounded kernel) | **INVALID as proved** (Section 3), and probably false. The constructor found the same gap and withdrew it in version 2; the withdrawal was necessary. A corrected weaker statement is in Section 3 (repair mine) |
| Part 2, Lemma 3 (cut-off adapted to two functions) | VALID |
| Part 2, Proposition 2 (Cotlar inequality without buffer) | VALID |
| Part 2, **Theorem 1**: no buffer needed for all `p,q ∈ (1,∞)` if `d = 1, 2`, and for `1/p+1/q <= d/(d-1)` if `d >= 3` | VALID, given HN Theorem 2.13 |
| Part 2, truncations `T_δ` in the range of Theorem 1 | VALID |
| Part 2, Remark "the lemma is sharp" | the **example is wrong** (its energy is zero); the conclusion is true, with another example (Section 5.4, repair mine). Not used in Theorem 1 |

Overall: **VALID WITH FIXES** (all fixes are minor; list in Section 7). Theorem 1 of Part 2 contains Proposition B, so the sheet should state Theorem 1.

Novelty: new as far as I can tell; for `d = 1` the novelty is small (Section 6).

---

## 2. Part 1 line by line

### 2.1 The hypotheses of HN
- *Which cubes, which grid.* HN Definition 2.3: "indexed by all dyadic cubes `Q`". One fixed grid; Section 5 of HN says so explicitly. The claim assumes test functions for the same cubes, and the reduction changes `b_Q` cube by cube. Correct.
- *Kernel.* HN (2.1)–(2.2): standard kernel, "also bounded, qualitatively". Same convention in the claim and on the sheet. The operator is not changed by the reduction.
- *Exponents.* HN Theorem 2.10: any `p,q ∈ (1,∞)`, buffered `(p,q')` and `(q,p')` systems. The condition `1/p+1/q <= 1+1/d` is symmetric in `(p,q)`, so Lemma 1 can be used for `T` and for `T*`. Correct.
- *Maximal truncations.* HN Theorem 2.13: `(p,u)`-accretive systems for `T_#` and `(T*)_#`, only on `Q` (no buffer), the same `p` and `u` for both, `u ∈ [0,∞)`. In B' the common exponents are `min(p,q)` and some `u ∈ (1, min{p,q,p',q'})`. Correct.
- *Version.* This matters: in arXiv **v1** the main theorem (there Theorem 2.14) has an additional hypothesis ("off-diagonal estimates"). In v2 (July 2020, the version that corresponds to the published abstract) it is gone; it is replaced by Lemma 2.18, which I checked. The citation must therefore be to the published version or to arXiv v2.
- *A priori finiteness of `||T||`.* It is used in HN only in Lemma 2.15 (absorption). Here `u > 1`, and a `(p,u)` system with `1 < u <= p` is a `(u,u)` system, so Lemma 2.15 is not needed at all. Remark 3 (truncation at infinity) is correct but not necessary: `(T^{δ,N})_ε f = ∫ (-χ'(s)) (T^δ_ε f - T^δ_{max(ε,sN)} f) ds`.
- Because everything rests on it, I also checked the proof of HN Theorem 2.13 (Sections 2–5 there): the order of the parameters `δ, τ, ε, η`, the bound of `T_Φ b` on the primary stopping cubes, Lemma 2.18, the baby `Tb` theorem (algebra of `D_Q^b`, disjoint cubes, nested cubes, paraproduct, diagonal), and the passage from `T_Φ` to `T`. I found no error. An independent (unrefereed) proof of the maximal-truncation theorem is in Merlo–Mourgoglou–Puliatti, arXiv:2610.40135v2, Theorem 1.3.

### 2.2 Lemma 1
- *Mean value.* `|{x ∈ Q : dist(x,Q^c) < θℓ}| = (1-(1-2θ)^d)|Q| <= 2dθ|Q|`; Hölder gives `|∫(1-η)b| <= A(2dθ)^{1/p'}|Q|`. With `θ` depending on `d,p,A` only, `|m-1| <= 1/2`. Controlled. `|b~| <= 2|b|`. Correct.
- *Commutator.* `|K_S(x,y)||η(x)-η(y)| <= (2C_K/(θℓ))|x-y|^{1-d}`; only the size condition is used, so the lemma applies to the rough kernel of `T_δ`.
- *Hardy–Littlewood–Sobolev.* `|x|^{1-d} * : L^{p_1} → L^s`, `1/s = 1/p_1 - 1/d`, `1 < p_1 < d`. At the endpoint `1/p+1/q = 1+1/d` we have `1/p = 1/d + 1/q' > 1/d`, so `p < d`, `p_1 = p > 1`, and `s = q'` exactly, `q' < ∞`. The strong type estimate is used at an interior exponent, so the endpoint is allowed. If `p >= d`, a `p_1 < d` with `1/p_1 <= 1/d + 1/q'` exists because `q' < ∞`. For `T*` the roles are exchanged and `s = p' < ∞`. No borderline problem.
- *Outside `Q`.* `η(y) ≠ 0` gives `dist(y,Q^c) > θℓ/2`; `|x-y| >= c(d)θ(ℓ+|x-c_Q|)`; the `L^{q'}(R^d)` norm of `(1+|x-c_Q|/ℓ)^{-d}` is finite since `q' > 1`. Correct.
- *`d = 1`.* `|x-y|^{1-d} = 1`, so `I(x) = ∫|b| <= A|Q|`, no Sobolev inequality is needed, and `1/p+1/q < 2 = 1+1/d` for all `p,q ∈ (1,∞)`. Correct.
- *Illustration of the difference between the two notions (the kernel here is unbounded, so this is not an example for Proposition B).* `T` = Hilbert transform, `b_Q(x) = |Q| π^{-1} (dist(x,a)dist(x,b))^{-1/2}` on `Q = (a,b)`: mean one, `b_Q ∈ L^p` for all `p < 2`, `Tb_Q = 0` on `Q`, but `Tb_Q ~ dist(x,Q)^{-1/2}` outside, not in `L^{q'}(2Q)` for `q' >= 2`. So for `p,q < 2` an unbuffered system need not be buffered, and Lemma 1 repairs exactly this.
- *Remark after Lemma 1 ("this cut-off cannot give more").* The failure of (4) alone does not prove this, because the lemma also uses `1_Q S b ∈ L^{q'}`. The statement is true. Example: `β, φ >= 0` even bumps, `x_0` in the layer where `η` is affine with `∇η ∥ e_1`, `K_S(x,y) = r^{-d} φ((x-x_0)/r) ((y-x_0)_1/r) φ((y-x_0)/r)` (standard, uniformly in `r`), `b = 1_Q + r^{-d/p}β((x-x_0)/r)`. Then `Sb = 0` on `Q`, but `|S(ηb)| ~ r^{1-d/p}` on a ball of radius `r`, whose `L^{q'}` norm is `r^{1-d/p+d/q'} → ∞` if `1/p+1/q > 1+1/d`. One sentence should be added.

### 2.3 Lemma 2 and Proposition B'
- `ε/8 < diam R <= ε/4`, `x ∈ R`, `y ∉ 2R`: `|x-y| >= ℓ(R)/2 > ε/(16√d) >= δ`. So the truncation in `T_δ` is not seen. `2R ⊂ B(x_0,ε)` holds (`1.5 diam R <= 3ε/8`). Regularity is used only for `|x-x_0| <= ε/4 < |x_0-y|/2`. Correct.
- The pairing `∫β_R T_δ(f1_{2R}) = ∫ f1_{2R}(T_δ)*β_R` is Fubini, because the kernel of `T_δ` is bounded and both functions are integrable with bounded support. Correct (compare Section 3).
- `δ < ε < 16√d δ`: crude bound. Correct.
- (5): weak type of `M_p` and `M_{q'}`, `s = min(p,q') > 1`; (6): for `ε >= 2δ`, `(T^δ)_ε = T_ε`; for `ε < 2δ` the difference to `T_{2δ}` is an integral over `δ < |x-y| <= 2δ`. `K^δ` is standard uniformly in `δ`. `|T_δ f - T^δ f| <= CMf`. Correct.

---

## 3. Proposition B'' (version 1): the gap

**Where.** "*Cotlar.* The proof of Lemma 2 works for all `ε > 0` with `T` in place of `T_δ`." The proof of Lemma 2 needs

`∫_R β_R T(f1_{2R}) dx = ∫_{2R} f T*β_R dx`,   `f = b~^1_Q ∈ L^p`, `β_R = b~^2_R ∈ L^q`.   (D)

If `1/p+1/q <= 1` this is ordinary duality. If `1/p+1/q > 1` and the kernel is unbounded, both sides converge absolutely (because `Tf ∈ L^{q'}`, `T*β_R ∈ L^{p'}`), but (D) can be false.

**Example (all the properties that are available at that point of the proof hold, and (D) fails).** `d = 1`. Let `h` be a smooth odd function with support in `(-log 2, log 2)` and `∫ n h(n) dn ≠ 0`, and

`K(x,y) = (xy)^{-1/2} h(log(x/y))` for `x,y > 0`, `K = 0` otherwise.

`K` is a standard kernel (`α = 1`), `K(y,x) = -K(x,y)`, and `T` is unitarily equivalent to the convolution with `h`, so it is bounded on every `L^r`, `1 < r < ∞`. Let `f(x) = x^{-1/2}F(log x)`, `F = 1` near `-∞`, `F = 0` near `+∞`. Then `f ∈ L^p` for every `p < 2`, and `Tf = x^{-1/2}(h*F)(log x)` is smooth with compact support in `(0,∞)`, since `∫h = 0`. As `T* = -T`, (D) with `β = f` would give `∫fTf = -∫fTf = 0`. But

`∫ f Tf dx = ∫ F (h*F) = (1/2) ∫ n h(n) dn ≠ 0`.

(Numerically 0.011685 against 0.011689, `code_audit_A/duality_gap.py`.) Translate the singular point to the centre of a cube and add a bump to get mean value one: then `f` is an admissible test function for `T` and for `T*` on that cube, supported well inside it. For general `1/p+1/q > 1` replace the exponents `1/2, 1/2` by `s, 1-s` with `1/q' < s < 1/p`. The example in the warning of version 2 (finite Hilbert transform) is also correct; the one here has in addition `Tf, T*f ∈ L^{q'}(R)` globally, which is what the cut-off of Lemma 1 provides.

**Truncation does not help.** In the example `Tf = 0` near `0`, but `||T_δ f||_{L^r}` near `0` grows like `δ^{1/r-1/2}` for `r > 2` (same script). So testing conditions for `T` do not pass to `T_δ`. The sheet must therefore say that in the statement about truncations the hypotheses are made on `T_δ`.

**What is true (repair mine).** *Let `T` be bounded on `L^2`, associated with a standard, possibly unbounded kernel, with unbuffered systems as in Theorem 1 of Part 2. Assume in addition, qualitatively, that `b^1_Q ∈ L^{q'}` for every `Q`, or that `b^2_Q ∈ L^{p'}` for every `Q` (no bounds). Then `||T||_{2→2} <= C(d,α,p,q,C_K,A)`.* Proof: in Proposition 2 the function `ηβ_R` is in `L^q` (or `L^{p'}`) and `b1_{3R}` is in `L^{q'}` (or `L^p`), so (D) is the duality of `T` and `T*` on `L^{q'}` and `L^q` (or on `L^p` and `L^{p'}`); the same holds for `(T*,q,p)`. The formula `T*(ηβ) = ηT*β + ∫K(y,x)(η(y)-η(x))β(y)dy` a.e. for Lipschitz `η`, and the treatment of the multiplier part `m`, are correct as written in version 1. Without such an assumption B'' would follow from the theorem claimed in arXiv:1206.2861v1 (Theorem 1.3 there: a priori bounded `T`, `(u,u)` systems), which was withdrawn because of its use of Cotlar's inequality.

**Evidence that B'' is false, not only unproved [numerical, perfect dyadic model; no verdict depends on it].**
(a) In the dyadic theorem of Auscher–Hofmann–Muscalu–Tao–Thiele replace `1_QTb^1_Q ∈ L^{q'}`, `1_QT*b^2_Q ∈ L^{p'}` by `1_QTb^1_Q ∈ L^p`, `1_QT*b^2_Q ∈ L^q`. For `p = q < 2` the statement then seems to be false: there are symmetric perfect dyadic operators of finite depth with `|K(x,y)| <= 1/|x-y|` and bounded testing constants, but with unbounded norms. For a cube `J` let `G_J(M,X)` be the smallest value of `⨍_J|f|^p + ⨍_J|X+T_Jf|^p` with `⨍_Jf = M`; testing means `G_J(1,0) <= A_0^p` for all `J`. In a suitable regime `G_J <= A|M|^p + w^{-(p-1)}|X+cM|^p`. Combining two cubes averages `A` and `w` arithmetically, and combining two copies with constants `c(1±g)` raises `w` like the power `(p-1)^{-3} > 1` of `A`. Alternating the two steps makes `w` and `c` unbounded with bounded `A` and bounded testing constants. The step costs were computed by direct minimization for `p = 1.5` (`code_audit_A/nondual_dyadic_growth.py`); with the exponent `1` of the dual case `p = 2` the same recursion stays bounded, as it must.
(b) On each finest cube `J ≅ [0,1)` of such an operator add `S_Jf = Σ_k 2^k(1_{J_k}∫_{I_{k+1}}f - 1_{I_{k+1}}∫_{J_k}f)`, `I_k = [0,2^{-k})`, `J_k = I_k∖I_{k+1}`. It is bounded on `L^2`, `S_J* = -S_J`, and `S_Jf = F_1` on `J` if `F_k = ∫_{I_k}f` satisfies `F_{k+2} = F_k/2`. So for all `m, X` there is `f ∈ L^p(J)`, `p < 2`, with mean `m` and `S_Jf = -X` on `J`. This gives a priori bounded perfect dyadic operators of infinite depth with `1_QTb^1_Q = 0`, `1_QT*b^2_Q = 0` for all `Q`, uniformly normalized in `L^p`, and with unbounded norms: the dyadic analogue of B'' fails.
Consequences: the qualitative boundedness of the kernel (or testing of `T_δ`) is essential beyond duality and must be visible on the sheet; and the reduction of Auscher and Yang (`T` = operator bounded on all `L^r` + perfect dyadic operator) cannot be used for `d >= 3` beyond `d/(d-1)`, because it would need exactly the statement in (a).

---

## 4. Does Part 1 answer the sheet?

Yes, for `1/p+1/q <= 1+1/d`, in particular completely for `d = 1`. It is superseded by Part 2. I see no contradiction with known examples. Auscher–Routin (p. 2 of arXiv:1011.1747v2) wrote that they think Hofmann's statement "is not correct for exponents close to 1, due to the inapplicability of Hardy inequalities, without a further hypothesis". The claims show that this expectation is wrong for `d = 1, 2`, so I looked at this point with special care: Hardy's inequality is not used beyond duality anywhere; it is replaced by the gain of one derivative in the commutator (Part 1) and by a cut that avoids the places where both functions are large (Part 2).

---

## 5. Part 2: Theorem 1

### 5.1 Lemma 3
- *Step 1.* `Σ diam(9P_i) <= 9√d L^{-1} Σ∫_{3P_i}F`, the `3P_i` are disjoint. Correct. By maximality every bad `P` has `3P ∩ 3P_i ≠ ∅` with `ℓ(P_i) >= ℓ(P)`, and `3ℓ(P) + 1.5ℓ(P_i) <= 4.5ℓ(P_i)`, so `3P ⊂ 9P_i`. Correct.
- *Step 2.* (i)–(iii) are clear. (iv): `|h(B)| <= ∫_B |h'|` for the Lipschitz function `h(t) = |γ(t)-x|`, and `h(γ^{-1}(9P_i))` lies in an interval of length at most `diam 9P_i`. Correct, also for infinitely many `P_i`. `η = min(1,u/ϑ)` is Lipschitz, zero off `R`, constant on `3P` for bad `P`, and `|{η≠1}∩R| <= 4dϑ`. Correct.
- *Step 3.* `x ∈ P ∈ D_k`, `2^{-k-1} < |x-y|_∞ <= 2^{-k}` implies `y ∈ 3P`. Bad `P` contribute zero; for good `P` the factor is `C ℓ(P)·ℓ(P)^{-d}`. Correct.
- *Step 4.* (5) uses both `|E_j| <= (3ℓ)^d` and `μ_j < Lℓ`, `s = ℓ^{1-d}`. The four cases cover all `(i,j)`; exponents `-1/p'`, `-1/q'`, `σ-1`, `σ-1`. Correct.
- *Step 5.* Exponent `e = (1-d) + d - (d-1)(σ-1) = d-(d-1)σ`. `e >= 0` iff `σ <= d/(d-1)`; at the endpoint `e = 0` the sum over `k` converges because of `ω` (this needs `σ > 1`, `p,q > 1`). For `d = 2`, `e = 2-σ > 0` for all `p,q > 1`. Correct.
- *Numerics.* `code_audit_A/good_cube_sum.py`: the sum over good cubes stays bounded for cascades of increasing depth, `d = 2` with `σ` up to 1.96 and `d = 3` at the endpoint `σ = 3/2`, and grows for `d = 3`, `σ = 1.8`. `code_audit_A/lemma3_spikes.py` carries out the construction for spikes in the transition layer: the energy of the plain Lipschitz cut-off grows like `n^{2σ-3}` (836 at `n = 64`, `σ = 1.905`), the adapted one drops to 2 to 9 as soon as the spikes are bad cubes.

### 5.2 Proposition 2
- `R ∈ D`, `x_0 ∈ R`, `ε/8 < diam R <= ε/4 < diam(Q)/4`, so `R ⊂ Q`; `3R ⊂ B(x_0,ε/2)`; for `x ∈ R`, `y ∉ 3R`: `|x-y| >= ℓ(R)`. (7) is correct.
- `⨍_{3R}f^p <= 1` because `3R` contains `x_0`; for `σ <= 1` lower exponents `p_1,q_1` with `1 < σ_1 < d/(d-1)` are used. Correct.
- `κ = κ(q,A)`: `|∫_R(1-η)β_R| <= Aκ^{1/q'}|R| <= |R|/2`. `η` depends on `x_0, ε, b, β_R`; this is harmless, since the inequality is proved for each `x_0, ε` separately and the constant does not depend on them.
- `I_1` uses `1_RTb ∈ L^{q'}` with `R ⊂ Q`; `I_2` uses `T*β_R` only on `R`, because `η = 0` off `R`. **The buffer is really not used, neither for `b` nor for `β_R`.** The remaining term is bounded by Lemma 3 and the size of `K`. Fubini is legitimate for bounded kernels. Correct.

### 5.3 Theorem 1 and truncations
- `1_QT_#b^1_Q` is in `L^{s,∞}(Q)`, `s = min(p,q') > 1`, normalized; the same for `(T*)_#`. Both are `(min(p,q),u)` systems, `u > 1`. HN Theorem 2.13 applies directly; HN Theorem 2.10 is not needed. Correct.
- For `T_δ`: `|x-y| >= ℓ(R) > ε/(8√d) >= δ` if `ε >= 8√d δ`; the other `ε` by the crude bound; then (6) of Part 1 and HN Theorem 2.13 for `T^δ`. Correct.
- *Second source for the last step.* By Hardy's inequality `T_#b_Q ∈ L^p(3Q∖Q)` always holds, so a dyadic system for `T_#` gives, after choosing a dyadic cube of comparable size inside each ball, a system for balls as required in arXiv:2610.40135v2, Theorem 1.3. So the conclusion does not depend on HN alone.

### 5.4 The remark "the lemma is sharp"
The example is wrong. `f` and `g` vanish off the `δ`-neighbourhood `N_δ` of boundedly many segments. Take a Lipschitz `η` that is `0` on a small fixed neighbourhood of the segments and off `R`, and `1` elsewhere up to small layers. It is admissible (`|{η≠1}| <= κ|R|`), and the left side of (1) is `0`, because `η = 0` wherever `f` or `g` is not `0`. So it is false that "every admissible `η` changes from `0` to `1` along one of the segments".

*The conclusion is true (repair mine).* Let `d >= 3`, `σ > d/(d-1)`. Choose `a` with `d/σ < a < d-1` and `γ > 1/(aσ-d)`, let `r` be small, `ρ = r^{1+γ}`, let `t(x)` be the distance of `x = (x_1,x')` to the lines `{x' ∈ rZ^{d-1}}`, and `F = (r/max(t,ρ))^a`, `f = c_0F^{1/p}`, `g = c_0F^{1/q}1_R`, `R = [0,1)^d`. Then `⨍_{3R}F <= C(a,d)` and `F >= c(a,d) > 0`. By the coarea formula it is enough to bound from below, for every `U ⊂ R` with `V = R∖U`, `|V| <= κ_0(d)`, the cut `P(U) = ∫∫ f(x)g(y)|1_U(x)-1_U(y)||x-y|^{-d}`.
(a) Suppose that half of the lines in the middle of `R` have a core piece (`t < ρ`, length `ρ`) that lies mostly in `U`. Pieces outside `R` do not. So on each such line two adjacent pieces are separated, at a cost `cρ^d(r/ρ)^{aσ}`. In total `P(U) >= c r^{1-d}ρ^d(r/ρ)^{aσ} = c r^{1-γ(aσ-d)} → ∞`.
(b) Otherwise on half of the lines all core pieces lie mostly in `V`, although most of `R` lies in `U`. In most `r`-cells around these lines there is, for each position `x_1`, a first dyadic distance `t* = τr` at which the share of `V` drops below `1/4`. The pairs at that distance cost `cτ^{-(aσ-d+1)}` per unit volume. The part of `V` inside has `∫g >= cτ^{d-1-a/q}` per unit volume, and it is separated from `U` at all scales between `r` and `1/8` (in all cells that contain a point with `M1_V <= ε_d`; by the maximal theorem these are most cells), which costs `cτ^{d-1-a/q}log(1/r)`. The minimum over `τ` of the sum is at least a positive power of `log(1/r)`, so `P(U) → ∞` as `r → 0`.
So for `d >= 3` no cut-off can give (1) beyond `d/(d-1)`. This is a statement about (1), where absolute values are taken, not about the theorem. (The number of lines must tend to infinity; a bounded number of tubes can always be cut out cheaply.)

---

## 6. Literature and novelty

*Read:* HN v1 and v2; Martikainen–Mourgoglou–Tolsa (MMT) arXiv:1512.02950 in full; Merlo–Mourgoglou–Puliatti (MMP) arXiv:2610.40135v2, Introduction and Section 3.1; Auscher–Routin (AR) arXiv:1011.1747v2, Sections 1–4, 8.2, 9, their erratum (J. Geom. Anal. 23 (2013), 375–376: two technical points in Section 7, nothing on exponents), and Routin's thesis (2011, chapter on local Tb); arXiv:1206.2861v1 (withdrawn; the quoted comment is correct); Hofmann–McIntosh, survey 2011, Section 5.1.2 (the open problem is stated there with dual exponents `p, p'`, `1 < p < 2`); arXiv:1511.00528, 1209.4161, 1401.5457, 1606.04309, 1506.01264, 2606.26401 (relevant parts); lecture notes of a 2013 summer school (summary of HN: "whether the word 'buffered' can be removed ... remains open"). *Searched:* all works citing HN, MMT, AR, Auscher–Yang, Hofmann 2010, Auscher–Hofmann–Muscalu–Tao–Thiele in a citation index (125 different works, all titles read, abstracts or texts of the relevant ones); arXiv title and abstract searches ("local Tb", "local T(b)", "Tb theorem", Cotlar with testing conditions; the newest relevant item is MMP); eight web searches (buffer, unbuffered, super-duality, cut-off of test functions, improved Cotlar inequality, dimension two, the survey, the thesis).

*Exact comparison.*
- **AR.** Hardy's inequality for two disjoint dyadic cubes and **dual** exponents (Lemmas 2.4, 2.5); from it, for `1/p+1/q <= 1`, the buffer is automatic (Proposition 3.3). For `1/p+1/q > 1` their Theorem 3.1 assumes the buffered condition (3.3) *and* the extra conditions (3.4), (3.5). In the proof of Theorem 3.7 they replace `b_Q` by the function of a subcube far from the boundary; this needs `Tb_Q ∈ L^{q'}` on the whole space. No cut-off of a test function, no commutator.
- **MMT, MMP.** `p,q ∈ (1,2]`, `1/p+1/q < 1+1/(d max{p,q})`; the cube `R` is chosen with small boundary for `|b_Q|^p`; the test functions are not changed. MMT needs antisymmetric kernels for the final theorem, MMP does not. MMP: "We do not know whether the unbuffered fixed-truncation theorem holds in this generality for the full range".
- **For `d = 1` the result was within reach.** For `p,q <= 2` it is known (MMT, antisymmetric; MMP, general; test functions on all intervals or balls). The restriction `p,q <= 2` in MMT, Theorem 3.1, is not needed for Lebesgue measure: by Hölder on each cube `P` of side `2^{-k}ℓ(R)` near `∂R` and `Σ_P ||p_R1_P||_q ||b_Q1_{5P}||_p <= C||p_R||_q (∫_{layer}|b_Q|^p)^{1/p}` (true for `1/p+1/q >= 1`) the scale `2^{-k}` contributes `2^{k(d(1/p+1/q-1)-1/p)}`, so the condition is `1/p+1/q < 1+1/(dp)` for all `p,q ∈ (1,∞)`, and for `d = 1` it always holds. Together with HN Theorem 2.13 (case `u = 0`, which absorbs the layer `Q∖(1-τ)Q`) this gives `d = 1` for all exponents, if test functions are given on all intervals. I found this nowhere in print, but the sheet should not present `d = 1` as the main novelty. New for `d = 1`: pairs with `max(p,q) > 2`, one dyadic grid, and the very short proof.
- **`d = 2`, all exponents, and `d >= 3`, `1/p+1/q <= d/(d-1)`:** I found nothing of this kind. The known range is strictly smaller for every `d >= 2`.

**Novelty verdict: NEW AS FAR AS I CAN TELL** (Theorem 1 of Part 2; Lemma 3 is the new idea). Part 1 is a two-line reduction, also new as far as I can tell.

---

## 7. Required fixes

1. *Part 1, B''.* Stay withdrawn (done in version 2), or state it with the extra qualitative assumption of Section 3. Nothing on the sheet about "a priori bounded" operators with unbounded kernel.
2. *Part 2, Remark after Lemma 3.* Replace the example by the one in Section 5.4, or delete the remark. Say that it concerns the inequality (1), not the theorem.
3. *Part 1, Remark after Lemma 1.* Add the example of Section 2.2, or write "estimate (4) cannot give more".
4. *Citation of HN.* Give the version ("numbering of arXiv v2"), since v1 has a weaker main theorem (extra hypothesis). On the sheet the same results are called Theorem 2.2, Theorem 2.6 and Remark 2.3, also inside the verbatim quotation; in arXiv v2 they are Theorem 2.10, Theorem 2.13 and Remark 2.11. Use one numbering. (I could not open the publisher's file.)
5. *Sheet.* State Theorem 1 of Part 2, not Proposition B; cite HN Theorem 2.13, not 2.10.
6. *Sheet.* Keep the qualitative boundedness of `K` in the statement; for truncations say that the hypotheses are made on `T_δ`, `(T_δ)*`.
7. *Sheet, credit.* Say that for `d = 1` the case `p,q <= 2` was known.
8. *Part 2, status line.* "Hofmann's problem is solved affirmatively, as it was asked, in dimensions one and two": add "in the setting of HN (kernel bounded qualitatively, or truncations uniformly)". By Section 3 this is a real restriction beyond duality: for an unbounded kernel, testing conditions on `T` itself are a different hypothesis.

## 8. Wording that I accept for the sheet

```latex
\begin{theorem*}
Let $T$ be as in the restatement above (standard kernel $K$, bounded qualitatively), and let $p,q\in(1,\infty)$; if $d\ge3$, let
also $\frac1p+\frac1q\le\frac d{d-1}$. If $T$ has a $(p,q')$-accretive system and $T^*$ has a $(q,p')$-accretive system, not
necessarily buffered, then $T$ is bounded on $L^2(\R^d)$, with norm controlled by $d,\alpha,p,q$ and the implied constants.
In particular, for $d=1$ and $d=2$ the answer to the problem is yes for all $p,q\in(1,\infty)$.
The same holds for the truncations $T_\delta f(x)=\int_{|x-y|>\delta}K(x,y)f(y)\,dy$ (with $K$ not necessarily bounded) if
$T_\delta$ and $(T_\delta)^*$ have such systems; the bound does not depend on $\delta$.
\end{theorem*}
\noindent\textbf{Credit and novelty.} The proof replaces the Cotlar inequality of Hyt\"onen and Nazarov by one that needs no
buffer, and then uses their local $Tb$ theorem for maximal truncations \cite[Theorem~2.13 in arXiv~v2]{HN20} as a black box.
Known before without buffer: $p,q\in(1,2]$, $\frac1p+\frac1q<1+\frac1{d\max\{p,q\}}$ (\cite{MMT18} for antisymmetric kernels,
\cite{MMP26}, unrefereed, in general); for $d=1$ this is all $p,q\le2$. We found no earlier result in the larger range.
\noindent\textbf{What remains.} $d\ge3$ and $\frac1p+\frac1q>\frac d{d-1}$.
```

"Solved" may be used only in the form "solved for `d = 1` and `d = 2`; partial for `d >= 3`".

## 9. Code (`code_audit_A/`)

`duality_gap.py` (failure of (D)), `nondual_dyadic_growth.py` (Section 3, evidence (a)), `good_cube_sum.py` (Steps 3–5 of Lemma 3), `lemma3_check.py` and `lemma3_spikes.py` (the construction of `η` in the plane against the Lipschitz cut-off). Numerics are sanity checks or evidence only; no verdict depends on them.
