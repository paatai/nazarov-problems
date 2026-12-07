# Paper audit 2 — paper/two-point-bellman

Referee 2 of 2 (independent; the report of referee 1 was not read). Audited version: `main.tex` md5
1c77b0387ab2adfcd8e36efa62826faf, `main.pdf` md5 5ba7e7f172466fa83cfeaddbe976df63 (11 pp.). Scratch work in
`paper/two-point-bellman/code_audit2/`. No git write command was run; `main.tex` and `main.pdf` were not edited.

Status: **final**. Verdict: **PASS WITH MINOR REVISIONS** (required changes R1–R4 in §6; no mathematical error found).
Re-review (round 1) of the revised version (`main.tex` md5 04dc9894…): **PASS**, see the last section.

## 0. Procedure
For the items of duty 1 (Remark 5.1 (1)–(3); the paragraph after Theorem C; Remarks 6.3, 6.4, 6.5; §7.1 (1), (3); the bounds of
§7.3(2)) I read only the statements (the theorem statements of §1, the definitions and lemmas of §2, the definition of the split
tree in §6.1, and the summaries in `STATUS.md`), wrote the derivations of §1 below, and only then read the paper's text for these
items and compared (§1.x "Comparison").

Notation used below: ∂_jf = ½(f − f∘S_j) (main.tex l. 53), relaxed pairs as in Definition 1.2 (l. 121–131), trees as in
Definition 2.1, Y_± = √(a² + (y ± b)²) for a move (a, b) at (x, y).

## 1. Independent derivations (written before reading the paper's proofs of these items)

### 1.1 Paragraph after Theorem C (l. 149)
Statement read: 𝐌 is the least two-point supersolution above Õ; Question 1.1 has a positive answer for (Õ, F) iff the cube bound
(1.1), "which is condition (c) restricted to the pairs with G = (0, ∂_1f, …, ∂_nf)", implies (c) for all relaxed pairs;
Theorems A, B (and D) show that it does not in general.

Derivation. (i) 𝐌 > −∞ everywhere (the dimension-0 pair f ≡ x, G = (y) gives 𝐌(x, y) ≥ Õ(x, y)), so 𝐌 takes values in
(−∞, +∞]; by Theorem C(i) it is a two-point supersolution ≥ Õ and by C(ii) it lies below every other one: it is the least one.
(ii) For n ≥ 1, (f, (0, ∂_1f, …, ∂_nf)) satisfies (1.3) trivially (G_j = ∂_jf), has G_0 ≡ 0 and |G| = |∇f|. Condition (c) also
contains dimension 0 (f ≡ x, G = (0)), where it reads Õ(x, 0) ≤ F(x); this is (1.1) for a constant function on {−1,1}¹. So (1.1)
is exactly (c) restricted to cube pairs. (iii) For fixed continuous Õ and real F, "positive answer" means [(1.1) ⟹ (a)]; since
(a) ⟺ (c) by Theorem C(iii), this is [(1.1) ⟹ (c)]. (iv) Theorem A: (1.1) holds with F = 2x₊² (A(a)) and (a) fails (A(b)).
Theorem B: B_K is real (x² − K d(x) ≤ B_K ≤ x²), (1.1) holds with F = B_K by definition, and (a) fails since every real
two-point supersolution has M(1/4, 0) ≥ 1/16 > 0 = B_K(1/4). Theorem D with Λ = π/2: (1.1) with F = |x| by D(b), (a) fails by
D(a). **Verdict: VALID.**

### 1.2 Remark 5.1
(1) *𝐌(x, y) equals the supremum T(x, y) of the values E Õ(X_N, Y_N) of all finite two-point trees started at (x, y).*
T ≤ 𝐌: 𝐌 ≥ Õ is a two-point supersolution with values in (−∞, +∞] (C(i)), so Lemma 2.2 bounds the value of every tree by
𝐌(x, y). T ≥ 𝐌: T ≥ Õ (depth 0) and T > −∞. Given (x, y), a move (a, b) and trees τ_± started at (x ± a, Y_±), the tree with root
move (a, b) followed by τ_+ on the branch ε_1 = 1 and τ_− on ε_1 = −1 (the shorter one padded with stops a = b = 0, which do not
change the state) is a tree in the sense of Definition 2.1 with value ½(val τ_+ + val τ_−). Taking suprema in (−∞, +∞] gives
2T(x, y) ≥ T(x + a, Y_+) + T(x − a, Y_−), so T is a two-point supersolution ≥ Õ and T ≥ 𝐌 by C(ii). Hence T = 𝐌. (A direct proof
of T ≤ 𝐌 that avoids C(i) is the realization of a tree as a relaxed pair, see 1.5.) **VALID.**

(2) *Concatenation.* Relaxed pairs concatenate: for pairs (f_s, G^s) (s = ±1, same dimension n after padding with dummy last
coordinates, G_j = 0 there) with E f_s = x + sa and E G^s_0 = Y_s, put on {−1,1}^{1+n}, with the new coordinate s first,
f(s, x') = f_s(x'), G_1 = s a G^s_0/Y_s, G_0 = (y + sb) G^s_0/Y_s, G_{j+1}(s, x') = G^s_j(x') (j ≥ 1); if Y_s = 0 then a = 0 =
y + sb and one puts G_1 = 0, G_0 = G^s_0. Then E[G_1|𝓕_1] = sa = d_1f = E[∂_1f|𝓕_1], the constraints for j ≥ 2 are those of
(f_s, G^s), E f = x, E G_0 = ½Σ_s(y + sb) = y, |G(s, x')| = |G^s(x')|, so E Õ(f, |G|) = ½Σ_s E Õ(f_s, |G^s|), which gives (29)
for 𝐌. The point is that G_0 is constrained only through its mean, so the scalar G^s_0 can be "rotated" into the plane of
(G_1, G_0). For functions on the cube the same f has ∂_1f(s, x') = ½(f_s(x') − f_{−s}(x')), so
|∇f|²(s, x') = |∇f_s(x')|² + ¼(f_s(x') − f_{−s}(x'))²: the new direction contributes a function coupling both halves pointwise,
equal to a² only on average (E_{x'}[½(f_+ − f_−)] = a); this is the failure of concatenation mentioned at the end of the quotation.

(3) *Values of 𝐌.* Theorem A: 𝐌 is a two-point supersolution ≥ Õ_c (C(i)), hence ≡ +∞ by A(b). Theorem D: 𝐌(x, 0) = +∞ for all
x by D(a), and then 𝐌(x, ·) ≡ +∞ by Lemma 2.4(a) (Õ is continuous). Theorem B: x² − y² is a two-point supersolution above Õ_K
(direct check: the right side of (29) equals 2(x² − y²) − 2b²), so 𝐌 ≤ x² − y² by C(ii); in particular 𝐌 is real-valued, hence a
real dyadic supersolution ≥ Õ_K, and B(b) gives 𝐌(1/4, 0) ≥ 1/16; with 𝐌(1/4, 0) ≤ 1/16 this gives 𝐌(1/4, 0) = 1/16. **VALID.**

### 1.3 Remark 6.3 (dyadic threshold s₁)
Statement read (from `STATUS.md` and the Mechanisms paragraph, l. 167): for Λ > 0 there is a dyadic supersolution U ≥ |x| − Λy with
U(x, 0) ≤ |x| for all x iff Λ ≥ s₁ = 1.3069297… (smallest positive zero of ₁F₁(−½; ½; x²/2); recomputed:
s₁ = 1.30692972771928…), with a "dyadic truncation argument" for the sharpness.

Known input (K): [INV, p. 3, (5) with p = 1 and the sentence after (4)–(5)]: for every integrable g on [0, 1] with mean zero,
‖g‖₁ ≤ s₁‖S(g)‖₁, and s₁ is sharp in this class (credited there to Davis [Da]; see also Wang [Wa]).

Remark: U(x, 0) ≤ |x| < ∞ already forces U to be real-valued: for y > 0, (25) at (z − y, 0) with a = y gives
U(z, y) ≤ 2U(z − y, 0) − U(z − 2y, y) < ∞.

"If" (Λ ≥ s₁): let U(p, q) = sup{E[|g| − Λ√(S(g)² + q²)] : g finite dyadic martingale, E g = p} ([INV, (27)] for this obstacle).
U ≥ |p| − Λq (constant g). Writing g = p + h, E h = 0, S(g) = S(h): E[|g| − Λ√(S(g)² + q²)] ≤ |p| + E|h| − ΛE S(h) ≤ |p| by (K),
so U is real and U(p, 0) = |p|. Inequality (25): for g_± with E g_± = p ± a on the same cube (pad by dummy coordinates), g(x_1, x') =
g_{x_1}(x') has E g = p, d_1g = a x_1, S(g)² = a² + S(g_{x_1})², so the integrand for (p, q) is the integrand of g_{x_1} for
(p ± a, √(a² + q²)); average over x_1 and take suprema. So the non-centred bound follows from the centred one by the triangle
inequality alone.

"Only if": if U is such a dyadic supersolution, Corollary 2.3 gives E|g| − ΛE S(g) ≤ U(0, 0) ≤ 0 for every finite dyadic
martingale with E g = 0, so Λ ≥ sup E|g|/E S(g) over such g. Truncation: by (K), for Λ < s₁ there is an integrable g on [0, 1]
with mean zero and ‖g‖₁ > Λ‖S(g)‖₁ (S(g) ∈ L¹). Let g_N = E[g|𝓕_N]. Then S(g_N) ≤ S(g), and g_N → g in L¹ (Lévy's upward theorem;
the dyadic σ-algebras generate the Borel sets), so E|g_N| − ΛE S(g_N) ≥ E|g_N| − ΛE S(g) → ‖g‖₁ − Λ‖S(g)‖₁ > 0. Hence some finite
dyadic martingale g_N violates E|g_N| ≤ ΛE S(g_N), and no such U exists. **VALID** (relying on the cited sharpness (K)).

### 1.4 Remark 6.4
(a) *If Õ ≥ κ|x| − Λy − C with κ > 0, there is no real-valued two-point supersolution M ≥ Õ.* WLOG Λ > 0 (enlarging Λ lowers the
minorant). Inequality (29), and each of its two instances (1.4), is invariant under M ↦ (M + C)/κ, and (M + C)/κ ≥ |x| − (Λ/κ)y,
so Theorem D(a) with Λ/κ gives M(x, 0) = +∞ for all x. **VALID.**

(b) *Continuous, positively 1-homogeneous Õ with Õ(±1, 0) > 0.* Õ(0, 0) = 0. Put h(θ) = Õ(cos θ, sin θ), θ ∈ [0, π], and
κ = ½ min(h(0), h(π)) > 0. By continuity there is δ ∈ (0, π/2) with h(θ) ≥ κ|cos θ| on [0, δ] ∪ [π − δ, π]. Let H = max(−min h, 0)
and Λ = (H + κ)/sin δ. On [δ, π − δ], κ|cos θ| − Λ sin θ ≤ κ − (H + κ) ≤ h(θ); on the end arcs κ|cos θ| − Λ sin θ ≤ κ|cos θ| ≤ h(θ).
By homogeneity Õ ≥ κ|x| − Λy on ℝ × [0, ∞), and (a) applies with C = 0. **VALID.** (Optional: since M ↦ M − βx preserves (29),
the hypothesis can be weakened to Õ(1, 0) + Õ(−1, 0) > 0; e.g. Õ = x₊ − Λy is covered.)

(c) *Real-analytic example* Õ_η = √(x² + η²) − (π/2)y, η > 0: Õ_η ≥ |x| − (π/2)y, so (a) applies; and since φ(x) = √(x² + η²) is
1-Lipschitz, E φ(f) − (π/2)E|∇f| ≤ φ(E f) + E|f − E f| − (π/2)E|∇f| ≤ φ(E f) by Theorem D(b), with equality for constants. So
Question 1.1 has a negative answer for (Õ_η, φ), with the best possible F = φ, and Õ_η is real-analytic on ℝ². **VALID.**

### 1.5 Remark 6.5 (T₁(4, 2) as a relaxed pair)
Using the definition of T_t(m, k) in §6.1 (l. 417) only, I computed the states, checked Lemma 6.1 for (m, k) = (4, 2) by hand
(alive branches after round j have |X| ≥ t2^{k(j−1)} − t(2^{k(j−1)} − 1)/(2^k − 1) > 0 with the sign of the last dyadic sign,
so E|X_N| = t[(m − 1)(1 − 2^{−k}) + 1] and E Y_N = t√m), and realized the tree as a relaxed pair by the concatenation of 1.2(2),
in exact arithmetic (`code_audit2/relaxed_tree.py`, output `relaxed_tree.out`, run with `taskset -c 0`, 6 s):
dimension 10 (= depth), f = X_N, |G| = Y_N pointwise, all ten constraints (1.3) hold exactly, E f = 0, G_0 ≡ 0 (the root move is
dyadic at y = 0), E|f| = 13/4, E|G| = 2, max |f| = 85 = 1 + 4 + 16 + 64, relaxed value 13/4 − 2Λ; for the same f,
E|∇f| = 8.26551423610…, cube value at Λ = π/2: −9.73343940114 (≈ −9.733); E S(f) = 3.33037209237…, dyadic value −1.98133624955.
**VALID.**

### 1.6 §7.3(2) (bounds for the L^p obstacles), derived from the source before reading §7.3
For 1 < p < 2 let Λ_2pt(p) = inf{Λ : there is a real-valued two-point supersolution M ≥ |x|^p − Λy^p with M(x, 0) ≤ |x|^p} (my
reading; checked against the paper below) and let c_p be the best constant in [INV, (41)], c_p(E|f|^p − |E f|^p) ≤ E|∇f|^p.
Upper bound: [INV, Lemma 2.2] with α = p' and β = p gives a real M with M ≥ C(|x|^p − s_{p'}^{−p}y^p), equality at y = 0, and (17) =
(29) for all x, a, b ∈ ℝ, y ≥ 0, where C = (α − 1)/α^β > 0; M/C is admissible for Λ = s_{p'}^{−p}. Lower bound: if M is admissible
for Λ, then (30), valid for every real two-point supersolution (Remark 2.5, [IV]), gives E|f|^p − ΛE|∇f|^p ≤ |E f|^p, so
1/Λ ≤ c_p. Hence 1/c_p ≤ Λ_2pt(p) ≤ s_{p'}^{−p}, consistent with c_p ≥ s_{p'}^p [INV, p. 11, after (41)]. The admissible set is an
up-ray in Λ. As p → 1+, s_{p'} → 0 [INV, p. 3], while c_p ≥ (2/π)^p/2 by [INV, (3)] and E|f|^p − |E f|^p ≤ 2E|f − E f|^p
[INV, (43)], so the two bounds separate; whether Λ_2pt(p) → ∞ is open (for p = 1 Theorem D(a) gives "Λ_2pt(1) = ∞").
**VALID** (under this reading of Λ_2pt).

### 1.7 §7.1 (1), (3)
(1) *Restricted moves* (statement from `STATUS.md`: the negative results use only moves with b = 0 or |b| = y, so they hold if
(29) is required only for |b| ≤ y, also with M required non-increasing). Derived after checking the proofs of A(b), B(b), D(a)
(§2 below). The non-existence statements use: A(b) — Corollary 2.3 only (b = 0); B(b) — Corollary 2.3 only (b = 0), and x² − y²
satisfies (29) for all b; D(a) — Lemma 2.2 with dyadic moves, splits (|b| = y) and stops; Remark 6.2 — in addition the move
(a, b) = (x, −y), |b| = y; Remark 6.3 — b = 0; Remark 6.4 — via D(a). Lemma 2.2 needs (29) only at the moves used. Adding
"M non-increasing" shrinks the class, so negative results persist trivially. **However**, the last sentence of Theorem A(b)
(l. 100: every two-point supersolution M ≥ Õ_c is identically +∞) is deduced at l. 315 from Lemma 2.4(a), whose proof uses (29)
with a = 0, y = |t|, b = h sgn t and arbitrary h, i.e. moves with |b| > y (already "a = y = 0, b ≠ 0" for M(x, |b|) ≤ M(x, 0)).
So "the proofs of all negative results above use only moves with b = 0 or |b| = y" is not literally true for this sentence. (The
analogous sentence for Theorem D, l. 442, is explicitly restricted to M satisfying (29) "in full", and Theorem D(a) itself only
asserts M(x, 0) = +∞, so it is not affected.) The assertion nevertheless remains true for |b| ≤ y: started at (p, y), the dyadic
martingales of the proof of A(b) give a tree with Y_N = √(S(g)² + y²), so M(p, y) ≥ E Õ_c(g, S(g)) − y² → ∞. (Likewise for
Theorem D: started at (x_0, y_0), the tree T_t(m, 2) has alive-branch states Y_j² = 4^{k(j−1)}(jt² + y_0²), hence
E Y_N = √(mt² + y_0²) ≤ t√m + y_0 and value ≥ tV − |x_0| − Λy_0 → ∞, so M ≡ +∞ also holds under restricted moves.) The conclusion of
§7.1(1) is correct, but its justification misses the last sentence of A(b). **VALID WITH FIXES** (R2).

(3) *Smooth obstacles* (statement l. 490: Remarks 3.3(2) and 6.4 give real-analytic obstacles with a negative answer). Remark 3.3(2):
with ψ(t) = ¼(t + √(t² + 1))², for t ≥ 0, ψ(t) − t² = ¼ + (t/2)/(√(t² + 1) + t) ∈ [¼, ½], and for t < 0, ψ(t) = 1/(4(√(t² + 1) − t)²)
∈ (0, ¼]; so 0 ≤ (5/4)ψ − (5/4)t₊² ≤ 5/8, the cube bound holds with the real F(x) = 2x₊² + 5/8 by Proposition 3.2 (c = 5/4), and Õ ≥ Õ_{5/4} excludes
real dyadic supersolutions. Remark 6.4: 1.4(c) above. Both obstacles are real-analytic on ℝ². **VALID.**

### 1.8 Comparison with the paper (read after 1.1–1.7 were written)
- *Paragraph after Theorem C* (l. 149): same argument; the paper states the reduction without the dimension-0 remark, which is
  harmless (constant functions on {−1,1}¹ give it). VALID.
- *Remark 5.1* (l. 404–410): (1) is my argument verbatim (Lemma 2.2 for 𝐌; T ≥ Õ, T satisfies (29) by grafting padded trees, T ≥ 𝐌
  by C(ii)), and the last sentence ("the proof of (i) converts every two-point tree into a relaxed pair with the same value") is
  what my script does. (2) agrees with mine (the paper writes |∇f|²(ε, z) = ¼(f_+(z) − f_−(z))² + |∇f_ε(z)|², which is correct
  with ε as first coordinate, and notes that G_1 can be chosen proportional to G^ε_0, exactly my "rotation"). (3) is **stated
  without any justification** in the paper; the statement is true by the two-line deduction in 1.2(3) (for Theorem D it needs
  Lemma 2.4(a) to pass from 𝐌(·, 0) ≡ +∞ to 𝐌 ≡ +∞). VALID WITH FIXES (R1).
- *Remark 6.3* (l. 471–473): same proof in both directions, including the non-centred step |g| ≤ |x| + |g − E g| and the truncation
  (∫|g_n| → ∫|g|, S(g_n) ≤ S(g)); the paper even shows U(0, 0) = +∞ for Λ < s₁ by scaling g. The citation "[INV, (5) and the
  following sentence]" is accurate in substance (the relevant sentence is the second one after (5), p. 3). Minor imprecision: the
  first sentence "The obstruction in Theorem D(a) is caused by the moves with b ≠ 0" holds for Λ ≥ s₁ only (for Λ < s₁ the dyadic
  moves alone obstruct, by the remark itself); the Mechanisms paragraph (l. 167) states it correctly. VALID (O4).
- *Remark 6.4* (l. 475–477): (a) same scaling argument, but stated for "κ > 0 and Λ, C ≥ 0", while Theorem D(a) is stated for Λ > 0;
  for Λ = 0 the obstacle |x| − (Λ/κ)y = |x| is not literally covered (it is trivially, since |x| ≥ |x| − y). (b) same compactness
  argument on {|x| + y = 1, y ≥ 0} instead of my half circle. (c) the paper gives the weaker but sufficient cube bound
  E Õ_η(f, |∇f|) ≤ |E f| + η (from √(f² + η²) ≤ |f| + η); my bound √((E f)² + η²) is sharp (constants). VALID WITH FIXES (R3; O1, O2).
- *Remark 6.5* (l. 479–481): all values agree with my independent construction and computation (1.5). VALID.
- *§7.1* (l. 485–490): see 1.7. (1) VALID WITH FIXES (R2); (3) VALID.
- *§7.3(2)* (l. 506): the paper's definition of Λ_2pt(p) is exactly my reading (real-valued two-point supersolution M ≥ Õ_p with
  M(x, 0) ≤ |x|^p), and it also defines Λ_cube(p) and identifies it with 1/c_p. The upper bound is credited to [INV, Lemma 2.2] (correct: α = p', β = p,
  (16)–(17) on p. 5); the lower bound "thus 1/c_p ≤ Λ_2pt(p)" uses Λ_cube ≤ Λ_2pt, i.e. (30) for real-valued two-point
  supersolutions (Remark 2.5), which the paper leaves implicit. The p = 2 and p = 1 statements are correct (x² − y² is a two-point
  supersolution and Var f ≤ E|∇f|² is sharp; Theorem D). The two questions are presented as open, and the remark that a split
  multiplies the average of y^p by 2^{p−1} is correct. VALID (O3).

### 1.9 Per-item verdicts (duty 1)
| Item | Verdict |
|---|---|
| Remark 5.1 (1) | VALID |
| Remark 5.1 (2) | VALID |
| Remark 5.1 (3) | VALID WITH FIXES (R1: add the one-line justification) |
| Paragraph after Theorem C | VALID |
| Remark 6.3 (dyadic threshold s₁, truncation) | VALID (optional O4) |
| Remark 6.4 | VALID WITH FIXES (R3: range Λ > 0); 1-homogeneous statement and real-analytic example VALID |
| Remark 6.5 | VALID (all numbers reproduced independently) |
| §7.1 (1) | VALID WITH FIXES (R2: the last sentence of Theorem A(b) is proved via Lemma 2.4(a), which uses moves with \|b\| > y) |
| §7.1 (3) | VALID |
| §7.3(2) bounds 1/c_p ≤ Λ_2pt(p) ≤ s_{p'}^{−p} | VALID (consequences of [INV, (41), Lemma 2.2, Theorem 1.1] and (30); optional O3) |

## 2. Line-by-line check of the other proofs (duty 2)
All checked line by line; every inequality and constant recomputed. No error found.
- **§1.1 / §2 notation**: (2.1) E[∂_kf|𝓕_k] = d_kf (both sides are w_S iff k = max S); (2.2) decomposition; dyadic identification
  t_x = Σ2^{−k}(1 − x_k)/2; (2.3) E S(g)² = Var g. Correct.
- **Lemma 2.2**: averaging the node inequalities in (−∞, +∞]. Correct. **Corollary 2.3**: d_{k+1}g = x_{k+1}a_k by (2.2), states of
  the tree (a_k, 0) from (E g, 0), (X_N, Y_N) = (g, S(g)). Correct.
- **Lemma 2.4**: (a) a = y = 0 gives M(x, |b|) ≤ M(x, 0); ||t| ± h sgn t| = |t ± h| (with sgn 0 = 1) gives midpoint concavity of
  φ(t) = M(x, |t|); +∞ propagates via h = t_0 − t; the recalled Bernstein–Doetsch argument (dyadic Jensen, the two-sided bound
  |φ(t_0 + u) − φ(t_0)| ≤ 2^{−m}(φ(t_0) − L) for |u| ≤ 2^{−m}δ, continuity, concavity) and the monotonicity of an even concave function
  are correct. (b) Y = ½(u_+ + u_−) ≥ ‖𝐲‖, |B| ≤ Y, then (a). Correct.
- **Lemma 3.1, Proposition 3.2**: E|∇f|² ≥ 2 Var f − W_1; E ℓ₊² = E ℓ₋² = W_1/2; fℓ ≤ f₊ℓ₊ + f₋ℓ₋; Cauchy–Schwarz gives
  W_1 ≤ ½(U + W)²; for μ ≥ 0, (c − 3/2)U² + UW − (3/2)W² + 2μ² ≤ −(1/6)(U − 3W)² + 2μ² (c ≤ 4/3); for μ < 0 the shift g = f − μ
  (f₊ ≤ g₊, c ≥ 0). Correct.
- **Theorem A**: (a) is the inequality of Proposition 3.2. (b) E g = p; E Õ_c(g, S(g)) = (c − 1)E g₊² − E g₋² + p²; on A_k, g ≥ K2^{k−1} since K(2^{k−1} − 1) ≥ K ≥ |p|
  (k ≥ 2); off A_k, g₋ = K − p ≤ 2|p| + 1; lower bound (c − 1)K²2^{k−2} − (2|p| + 1)² → ∞ (c > 1); Corollary 2.3; Lemma 2.4(a). Correct.
- **Lemma 4.1**: E f² − E|∇f|² ≤ x² − E r²; ψ(h + r) − r² ≤ Ψ(h) pointwise; symmetry of ℓ. Correct (Ψ may be +∞; harmless).
- **Theorem B**: (a) x² − K d(x) ≤ B_K(x) ≤ x²; f = 1_{x_1=x_2=1} = ¼(1 + x_1)(1 + x_2) has four Walsh coefficients ¼, so
  E|∇f|² = (1 + 1 + 2)/16 = ¼ and B_K(¼) ≥ 0; the Huber function H_K (minimum
  of K(δ − u) + u² at u = min{K/2, δ}; H_K(δ) = δ² for δ ≤ ½ when K ≥ 1), the three cases v ∈ [0, ¼], [¼, ¾], [¾, ∞) (d values
  ¼ ± v; ¾ − v and v − ¼ with sum ½; v − ¼ ≥ ½), so ½(Ψ(¼ + v) + Ψ(¼ − v)) ≤ −1/16 and B_K(¼) ≤ 0. (b) right side of (29) for
  x² − y² is 2x² − 2y² − 2b²; dyadic value of 1_{A_2}: ¼ − 3/16 = 1/16. Correct.
- **Theorem C**: padding and the dummy coordinate (2 conditions each), concatenation in (i) ((G_0, G_1) = G^ε_0(y + εb, εa)/y_ε,
  the y_ε = 0 case, E G_0 = y, the j = 1 and j = 1 + i constraints), (ii) (𝐘_k, ‖𝐘_k‖² = ‖𝐘_{k−1} + x_k𝐛‖² + a², Lemma 2.4(b)
  on each atom, iteration in (−∞, +∞]), (iii) all four implications. Correct.
- **Lemma 6.1**: P(A_j) = 2^{−k(j−1)}, Y_{j+1}² = t²4^{kj}(j + 1), independence of dyadic and split signs, E|X_j| = tα_j via
  |X_{j−1}| ≤ tΣ_{i<j}α_i < tα_j and ½(|z + s| + |z − s|) = s for |z| ≤ s. Correct.
- **Theorem D(a)**: m > 16Λ²/9 gives V > √m(¾√m − Λ) > 0; translation invariance of the tree parameters; |x_0 + X| ≥ |X| − |x_0|;
  stops are identities; Lemma 2.2. Correct. (For (m, k) = (4, 2) and Λ = π/2 the sufficient condition m > 16Λ²/9 ≈ 4.39 fails,
  but V = 13/4 − π > 0 directly, as the paper says at l. 442.)
- **Remark 6.2** (not in my share, checked anyway): cycle children, probabilities 1 − 2^{−k}, 2^{−k−1}, 2^{−k−1}, recursion
  T_N = α + ρT_{N−1}, closed form, α ≥ ¾τ, ρ − 1 ≤ ½τ²(1 + 4^{−k−1}) ≤ (5/8)τ², α/(ρ − 1) ≥ (12/5)Λ; T_10 = 0.657… (code). Correct.
- **Theorem D(b)**: P_tw_S = ρ^{|S|}w_S; the kernel formula ∂_jP_tg(x) = ρ(1 − ρ²)^{−1}E_ξ[(ξ_j − ρ)g(xξ)] (rechecked on w_S:
  E[(ξ_j − ρ)ξ_j] = 1 − ρ²); |∇P_tg| ≤ ρ(1 − ρ²)^{−1/2}‖g‖_∞ (Cauchy–Schwarz, Var ξ_j = 1 − ρ²); h = Σ|S|^{−1}ĝ(S)w_S;
  E|f − E f| = Σ_jE[∂_jf ∂_jh] ≤ E|∇f||∇h|; ∫_0^∞e^{−t}(1 − e^{−2t})^{−1/2}dt = π/2. Correct.
- **Remarks 3.3, 4.2, Proposition 7.1, §7.1(2)** (other referee's share, checked lightly): f = x_1 + x_2 + ½x_1x_2 gives E f = 0,
  E f₊² = 25/16, E|∇f|² = 5/2; |∇1_A|² = ¼w_A and the density-¼ edge count 2^{n−1}; Proposition 7.1 from f(x_1) = x + ax_1; the
  bounded-range tree T_t(4, 2) with 85t < dist(0, ℝ∖J). No problem found.
- **Code**: `taskset -c 0 python3 code/exact_checks.py` ran in 4.9 s, ended with "all assertions passed", and its output is
  byte-identical to the committed `code/exact_checks.txt`. The script is not vacuous (exact ℚ(√2, √3) arithmetic for the relaxed
  pair, symbolic Λ for the trees, assertions on every claimed value; grid checks are labelled as such). My independent script
  `code_audit2/relaxed_tree.py` (different construction code, sympy) reproduces section 2 of it.

## 3. Wording versus verification status (duty 3)
- Verified items (Lemmas 2.2–2.4, 3.1, 4.1, Proposition 3.2, Theorems A, C, D) are stated exactly as proved; nothing is overstated
  (Theorem A uses the sharper 2(E f)₊² of the blind reconstruction, which is proved in Proposition 3.2).
- Items beyond the verified list: all are proved in the paper except Remark 5.1(3), which has no justification (R1); the
  justification in §7.1(1) misses the last sentence of Theorem A(b), which is proved via Lemma 2.4(a) (R2); Remark 6.4 cites Theorem D(a) outside its range Λ > 0 for Λ = 0
  (R3). Theorem B, Remarks 3.3, 4.2, 6.3, 6.5, §7.1(2), (3), Proposition 7.1 and §7.3(2) are fully proved or correctly reduced to
  the cited sources.
- Credits: Ben-Efraim–Lust-Piquard (l. 164, 170, 454), Bernstein–Doetsch (l. 245), Davis and Wang (l. 170, 472), Harper (l. 362),
  [INV, Corollary 2.3] (l. 81, 259) and [INV, Lemma 2.2] (l. 81, 506) are all credited where used.
- Novelty: the blanket sentence at l. 170 ("The results of this paper are new as far as we can tell, except for Theorem D(b) and the
  facts quoted from [BD, Da, Wa]") is broader than the verification record supports: `audit_hostile.md` (table at lines 50–66, rows at lines 51 and 56; list in §4.3) rates
  the Walsh–Fourier identity (Lemma 3.1) KNOWN and the general principle of Theorem C (least supersolution = value function)
  "standard", with only the relaxed-cube realization new; Lemma 2.4(b) is [INV, Corollary 2.3] once 2.4(a) is known (as l. 81
  says), Lemma 2.2 and Corollary 2.3 are the standard Bellman induction (the dyadic sufficiency recalled at l. 60), and the Harper
  inequality of Remark 4.2 is quoted. R4 adjusts the sentence. The novelty of the negative answer and of Theorems A, B,
  C (relaxed-pair form), D(a) is supported by the record (no citing work of [INV] or [INVc] addresses necessity).
- Question 1.1 is a faithful reading of the quoted passage (the cube analogue of the dyadic converse; the added continuity of Õ
  only strengthens negative answers, and by Lemma 2.4 neither the footnote's monotonicity nor any regularity of M matters). The
  answer is stated exactly as proved: negative for (Õ_c, 2x₊²), (Õ_K, B_K) and (|x| − (π/2)y, |x|), and Theorem C identifies the
  extremal problem. The open questions of §7.3 are presented as open.

## 4. Citations (duty 4)
- Quotation and footnote 1 (l. 67–79 and l. 81) compared word by word with `data/src/P120/ivanisvili2017.tex` (l. 506–516): verbatim, the
  only changes being "[11]" for `\cite{IVVO}` (as printed in the journal PDF), "Corollary 2.3" for `\ref{selfimpr}`, "(29)" for
  `\ref{opa22}`, and `\bigl(`/`\bigr)` sizes. [11] of the source is Ivanisvili–Volberg, "Poincaré inequality 3/2 on the Hamming
  cube" = [IV]. The paraphrase of the dyadic theory (l. 57–65) is faithful to the source's §3.1 (24)–(27).
- Pinpoints checked in the official PDF text (`data/pdf/P120.txt`, page footers): Theorem 1.1 p. 2; (3) p. 2; (4), (5) and the
  sharpness sentence p. 3; Lemma 2.2 (x, a, b ∈ ℝ, y ≥ 0) p. 5; Corollary 2.3 (vector form) p. 6; Section 3.1 starts p. 7; (27),
  (28)–(30) and footnote 1 p. 8; "(29) clearly implies (25)" p. 9; Theorem 3.1 (intervals I, J) pp. 8–9; (41) and "c_p ≥ s_{p'}^p"
  p. 11. All correct.
- [INVc, Theorem 2.3] (`data/pdf/P117.txt`): the vector two-point inequality (14) for the dual function. Correct.
- [ILvHV, Sections 2–3] (arXiv abstract page fetched): §2 "Dual problem", §3 "Integral operator" contain the duality and kernel
  argument with ∫e^{−t}(1 − e^{−2t})^{−1/2}dt = π/2; the abstract says the constant π/2 is improved. Correct.
- [DIRX, Theorem 1.3] (arXiv page fetched): ‖∇f‖₁ ≥ ‖f − E f‖₁ for Boolean f with the same gradient normalization; it is deduced from
  their (2.5), proved by the Kahn–Park induction with a one-variable Bellman function B and the two-point inequality G[B] ≥ 0. The
  paper's description is accurate.
- Bibliographic data of all ten items agree with the source's bibliography where they overlap ([BELP], [Da], [IV], [Wa]) and with
  the fetched pages ([ILvHV], [DIRX]); [BD], [Ha], [INVc] data are the standard ones. I could not open [Da] and [Wa] themselves
  (the publisher site refused automated access); the dyadic sharpness of s₁ used in Remark 6.3 is stated explicitly in [INV, p. 3],
  which the paper cites.

## 5. Build and hygiene (duty 5)
- Three `pdflatex` passes on a copy in `/tmp`: exit 0, no warnings, no undefined references or citations, no over- or underfull
  boxes; 11 pages. The rebuilt PDF has the same size (399469 bytes) and is identical to the committed `main.pdf` after removing the
  creation/modification dates and the document ID; `pdftotext` outputs are identical. The committed PDF is current. The scratch
  directory was deleted.
- `pdfinfo main.pdf`: Author "Curated by Paata Ivanisvili", Creator and Producer empty, Title correct.
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, rendered "Curated by Paata Ivanisvili" on p. 1 and in the
  running heads. The acknowledgment (l. 511) is exactly the project's standard closing line (character for character identical to
  the closing line of 38 other papers of the repository; not reproduced here because of the writing rule); no other company or
  product name appears in `main.tex`.

## 6. Verdict and required changes
**PASS WITH MINOR REVISIONS.** No mathematical error; every proof is correct, and every number was recomputed. The required
changes are wording-level.

- **R1** (l. 409, Remark 5.1(3)): add the justification. Replace the line by: "(3) In Theorems~\ref{thm:A} and~\ref{thm:D},
  $\bM\equiv+\infty$, by (i), Theorem~\ref{thm:A}(b), Theorem~\ref{thm:D}(a) and Lemma~\ref{lem:structure}(a). In
  Theorem~\ref{thm:B}, $\bM\le x^2-y^2$ by (ii), so $\bM$ is a real-valued dyadic supersolution above $\Ot_K$;
  Theorem~\ref{thm:B}(b) gives $\bM(\frac14,0)\ge\frac1{16}=(\frac14)^2$, hence $\bM(\frac14,0)=\frac1{16}$, while the
  corresponding cube value is $B_K(\frac14)=0$."
- **R2** (l. 486, §7.1(1)): the last sentence of Theorem A(b) (l. 100, "Every two-point supersolution $M\ge\Ot_c$ is identically
  $+\infty$") is proved at l. 315 via Lemma 2.4(a), whose proof uses moves with |b| > y, so the claim that all negative results use
  only moves with b = 0 or |b| = y is not literally true. The sentence does persist. After "use only moves with $b=0$ or $|b|=y$"
  insert ", except for the last sentence of Theorem~\ref{thm:A}(b), which uses Lemma~\ref{lem:structure}(a); that sentence
  persists as well, since the martingales $g$ of its proof, started at $(p,y)$ instead of $(p,0)$, give
  $M(p,y)\ge\E\,\Ot_c(g,S(g))-y^2$". (Optionally add that the same holds for Theorem D: started at $(x,y)$, the trees $T_t(m,2)$
  have $\E Y_N=\sqrt{mt^2+y^2}$ and lose at most $|x|+\Lambda y$.)
- **R3** (l. 476, Remark 6.4): Theorem D(a) is stated for Λ > 0. Replace "with $\kappa>0$ and $\Lambda,C\ge0$" by "with $\kappa>0$,
  $\Lambda>0$ and $C\ge0$" (no loss: the hypothesis with Λ ≤ 0 implies the one with Λ = 1).
- **R4** (l. 170, novelty sentence): replace "The results of this paper are new as far as we can tell, except for
  Theorem~\ref{thm:D}(b) and the facts quoted from \cite{BD,Da,Wa}." by "The results of this paper are new as far as we can tell,
  except for Lemma~\ref{lem:tree} and Corollary~\ref{cor:dyadic} (the standard Bellman induction), Lemma~\ref{lem:fourier},
  Lemma~\ref{lem:structure}(b) (which is \cite[Corollary~2.3]{INV} once (a) is known), Theorem~\ref{thm:D}(b) and the facts
  quoted from \cite{BD,Da,Ha,Wa}; in Theorem~\ref{thm:C} the principle that the least supersolution is the value function of an
  extremal problem is the standard Bellman principle, and the new part is its realization by relaxed pairs."

Optional suggestions:
- **O1** (l. 476): the bound in Remark 6.4 can be sharpened to $\E\,\Ot_\eta(f,|\nabla f|)\le\sqrt{(\E f)^2+\eta^2}$, attained by
  constants, because $\sqrt{x^2+\eta^2}$ is 1-Lipschitz; then, as in Theorem D, the bound $F$ is the best possible one.
- **O2** (l. 476): since $M\mapsto M-\beta x$ preserves (29), the hypothesis $\Ot(\pm1,0)>0$ can be weakened to
  $\Ot(1,0)+\Ot(-1,0)>0$ (e.g. $x_+-\Lambda y$).
- **O3** (l. 506): say where the lower bound comes from: "thus, by \eqref{eq:30} (Remark~\ref{rem:structure}),
  $1/c_p\le\Lambda_{\rm 2pt}(p)\le s_{p'}^{-p}$".
- **O4** (l. 472): begin Remark 6.3 with "For $\Lambda\ge s_1$ the obstruction in Theorem~\ref{thm:D}(a) is caused by the moves
  with $b\ne0$";
  cite "[INV, (5) and the paragraph following it]"; add "(martingale convergence in $L^1$)" after "$\int_0^1|g_n|\to\int_0^1|g|$";
  mention padding to a common dimension in the concatenation.

## Re-review (round 1)
Audited version: `main.tex` md5 04dc9894d11d5ad07aee0f1585b45408, `main.pdf` md5 dea744187b57ba67cc71ebddcf84f37f (12 pp.), with
`REVISIONS.md` and the updated `STATUS.md`. No git write command was run; `main.tex` and `main.pdf` were not edited.

Status: **final**. Verdict: **PASS** (no required change remains).

### RR1. Independent derivations of the two strengthened statements (written before reading the revised text)
**(S1) Theorem D under restricted moves: M ≡ +∞ when (29) is required only for |b| ≤ y.** Claim: if
M: ℝ × [0, ∞) → (−∞, +∞] satisfies M ≥ |x| − Λy (Λ > 0) and the two instances of (29) used in Theorem D(a) (b = 0, and
(a, b) = (0, y)) for all x, a ∈ ℝ, y ≥ 0, then M(x_0, y_0) = +∞ for every x_0 ∈ ℝ, y_0 ≥ 0. (Every M satisfying (29) for |b| ≤ y
satisfies these instances.)
Proof. Run the tree T_t(m, k) of §6.1 from (x_0, y_0) instead of (0, 0): the same moves (round j: a dyadic move with a = tα_j,
α_j = 2^{k(j−1)}, then, for j < m, k splits (a, b) = (0, y) on the surviving branch; the branch sent to y = 0 by a split is stopped
by moves a = b = 0). Dyadic moves and splits do not depend on x except through the state, and splits do not change x, so the
x-coordinates are x_0 + X with X exactly as for the start (0, 0). For the y-coordinates, by induction on j: after the dyadic move of
round j the surviving branch has Y² = 4^{k(j−1)}(jt² + y_0²). Indeed, for j = 1, Y² = t² + y_0²; k splits multiply Y by 2^k on the
surviving branch (Y > 0 there since t > 0); and the dyadic move of round j + 1, a = t2^{kj}, gives
Y² = 4^{kj}t² + 4^{kj}(jt² + y_0²) = 4^{kj}((j + 1)t² + y_0²). Stopped branches have Y = 0 (a split sends (x, y) to (x, 2y) and
(x, |y − y|) = (x, 0)). The surviving branch after round m has probability 2^{−k(m−1)}, so E Y_N = √(mt² + y_0²) ≤ t√m + y_0,
while E|x_0 + X_N| ≥ E|X_N| − |x_0| = t((m − 1)(1 − 2^{−k}) + 1) − |x_0| by Lemma 6.1. Hence the value of the tree is at least
tV − |x_0| − Λy_0 with V = (m − 1)(1 − 2^{−k}) + 1 − Λ√m. Every move used is a dyadic move (b = 0), a split (|b| = y) or a stop
(an identity), so Lemma 2.2 (whose proof only uses the node inequalities at the moves of the tree) gives
M(x_0, y_0) ≥ tV − |x_0| − Λy_0 for all t > 0. For k = 2 and an integer m > 16Λ²/9, V > 0 (as in the proof of Theorem D(a)), so
M(x_0, y_0) = +∞. Lemma 2.4(a), which needs moves with |b| > y, is not used. **The strengthened statement is true.**

**(S2) Remark 6.4: sharp cube bound for Õ_η(x, y) = √(x² + η²) − (π/2)y, η > 0.** Claim: E Õ_η(f, |∇f|) ≤ √((E f)² + η²) for all
n and f, with equality for constant f; hence F(x) = √(x² + η²) is the least function F for which the cube bound holds.
Proof. φ(x) = √(x² + η²) satisfies |φ'(x)| = |x|/√(x² + η²) < 1, so φ(f) ≤ φ(E f) + |f − E f| pointwise. By
E|f − E f| ≤ (π/2)E|∇f| (Theorem D(b) applied to f − E f, or its proof), E φ(f) − (π/2)E|∇f| ≤ φ(E f). For f ≡ x both sides equal
φ(x). Any admissible F must satisfy F(x) ≥ E Õ_η(x, 0) = φ(x) (constants), so φ is the least admissible F. Since Õ_η ≥ |x| − (π/2)y,
Remark 6.4's first sentence (κ = 1, Λ = π/2, C = 0) and Theorem D(a) exclude any real-valued two-point supersolution above Õ_η, so
Question 1.1 has a negative answer for (Õ_η, φ). Õ_η is real-analytic on ℝ² (η > 0). **The strengthened statement is true.**

### RR2. Comparison with the revised text of the two strengthenings
The changed lines were identified by a line diff and a word diff against the audited version (`git show` of the earlier
commit into `/tmp`, read-only): exactly l. 91, 170, 303, 305, 311, 313, 321, 374, 376, 381, 383, 407, 409, 472, 476, 486, 488,
494, 498, 501, 506 changed (547 lines before and after), as listed in `REVISIONS.md`. The author line (l. 35) and the
acknowledgment (l. 510–511) are unchanged.
- **(S1), §7.1(1), l. 486.** The new text names both exceptions (the last sentence of Theorem A(b), and the conclusion
  M ≡ +∞ after the proof of Theorem D(a), l. 442), says that they use Lemma 2.4(a), whose proof uses |b| > y, and shows that
  they persist. Theorem A(b) part: the tree of the proof of Corollary 2.3 started at (p, y) has parameters (a_k, 0) and states
  (E[g|𝓕_k], (y² + Σ_{i≤k}(d_ig)²)^{1/2}), ends at (g, (S(g)² + y²)^{1/2}), and Õ_c(x, (s² + y²)^{1/2}) = Õ_c(x, s) − y²
  (Õ_c = cx₊² − y²), so Lemma 2.2 gives M(p, y) ≥ E Õ_c(g, S(g)) − y² → +∞. Correct. Theorem D part: the stated
  E Y_N = √(mt² + y²) ≤ t√m + y and the value bound tV − |x| − Λy agree with my derivation (S1). The split is defined in §6.1
  (l. 416) as the move (a, b) = (0, y) with the current y, so b_k(ε') = Y_k(ε') is a function of the past signs (Definition 2.1),
  and the tree runs unchanged from (x, y): the alive/dead pattern and the x-increments do not depend on the start, and Y > 0
  after every dyadic move. Lemma 2.2 is stated node by node (l. 212: (29) is only needed at the moves of the tree), so it
  applies under restricted moves. The other negative results do use only b = 0 or |b| = y. I rechecked Remark 6.2 ("for the
  full condition (29)", l. 445): its extra move (a, b) = (x, −2^kcY), taken at the state (x, 2^kcY), has |b| = y. So the
  sentence "The proofs of all negative results above use only moves with b = 0 or |b| = y, except for …" is now accurate.
  **(S1) VALID: fully justified.** (Optional: §6.1 defines T_t(m, k) "started at (x_0, 0)"; writing "(x_0, y_0)" there, or adding
  "by the recursion in the proof of Lemma 6.1, now with Y_1² = t² + y²" after E Y_N = √(mt² + y²) in l. 486, would make the
  extension explicit. Not required: the moves are state-relative, and the computation is one line.)
- **(S2), Remark 6.4, l. 476.** The new text is "E Õ_η(f, |∇f|) ≤ √((E f)² + η²), with equality for constant functions,
  because √(f² + η²) ≤ √((E f)² + η²) + |f − E f| and E|f − E f| ≤ (π/2)E|∇f| (Theorem D(b))". This is my derivation (S2). The
  pointwise inequality is the 1-Lipschitz property, and E|f − E f| ≤ (π/2)E|∇f| is Theorem D(b) (l. 159) applied to f − E f
  (mean zero, same gradient), and also the first line of its proof (l. 454). The equality case is correct. **(S2) VALID: fully
  justified.**

### RR3. Required changes of both reports
- **Audit 2 R1** (l. 409): my replacement text, verbatim. Each step is correct ((ii) gives 𝐌 ≤ x² − y², so 𝐌 is real-valued;
  by (i), it is a dyadic supersolution above Õ_K; Theorem B(b) gives ≥ 1/16 = (1/4)²). Applied correctly and completely.
- **Audit 2 R2** (l. 486): applied, extended to the second exception (correctly, see RR2). Complete.
- **Audit 2 R3** (l. 476): "with $\kappa>0$, $\Lambda>0$ and $C\ge0$". Applied.
- **Audit 2 R4 merged with audit 1 R2** (l. 170): the new sentence excepts the sufficiency direction (the standard Bellman
  induction of Lemma 2.2 and Corollary 2.3, and the estimate (30) in Remark 2.5, with [IV, INV]); Lemma 2.4(b) as
  [INV, Corollary 2.3] once part (a) is known; the standard Lemma 3.1; Theorem D(b); the facts quoted from [BD, Da, Ha, INV, Wa];
  and it adds the sentence on the Bellman principle behind Theorem C. Every item of my R4 is present. The reviser's choice to
  except only "the estimate (30)" from Remark 2.5 is sound: the remark (l. 258–259) otherwise consists of a restatement of Lemma
  2.4(a), which is new, and the identification of (vector) with [INV, Corollary 2.3], which is excepted as Lemma 2.4(b). Adding
  [INV] to the quoted sources only narrows the claim. Applied correctly.
- **Audit 1 R1** (l. 488): referee 1's replacement text (read only for this check, after my round-1 report was final) is used,
  with its parenthetical moved into a separate sentence after the tree argument ("Part (a) of Theorem D itself does not persist
  if J is bounded, since then the constant $\sup_{x\in J}|x|$ is a real-valued two-point supersolution above $|x|-\Lambda y$").
  Content identical. Verified: the constant C = sup_J |x| satisfies (29) with equality and C ≥ |x| ≥ |x| − Λy on J × [0, ∞). With
  85t < dist(0, ℝ∖J), every state of T_t(4, 2) from (0, 0) has |x| ≤ 85t, so both children x ± a lie in J. Lemma 2.2 then gives
  M(0, 0) ≥ t(13/4 − π) > 0 = F(0), and Theorem D(b) gives the cube bound for J-valued f. No overfull box (RR6). Applied correctly
  and completely.

### RR4. Other applied optional changes
All are correct and add no claim beyond the following, each verified:
- l. 91 (audit 1 O2): "for every real-valued M ≥ Õ satisfying (29), y ↦ M(x, y) is continuous and non-increasing (Lemma 2.4)".
  This is exactly the second case of Lemma 2.4(a) (l. 236) and is weaker than the old wording.
- l. 303–313, 321, 374–383, 407, 472, 494–501 (audit 1 O3): K → R in the proof of Theorem A (R is used elsewhere only as a
  local constant in Remark 6.2, l. 445); f_± → f^{(±)}, g_± → g^{(±)}; \phi → \varphi. Purely notational; I rechecked every
  edited formula.
- l. 488 (audit 1 O4): "Theorem A(b) fails if J is bounded, since then c sup_J x₊² − y² is a real-valued two-point supersolution
  above Õ_c". Verified: with C = c sup_J x₊², 2(C − y²) minus the right side of (29) equals 2a² + 2b² ≥ 0, and C − y² ≥ Õ_c on
  J × [0, ∞).
- l. 494 (audit 1 O1): "if φ is continuous" only adds a hypothesis.
- l. 472 (my O4): s₁ is now defined before "For Λ ≥ s₁ the obstruction … is caused by the moves with b ≠ 0", which the colon
  ties to the existing "if and only if Λ ≥ s₁". The citation is now "[INV, (5) and the paragraph following it]" (correct: the
  sharpness sentence is the second sentence of that paragraph, p. 3). "(martingale convergence in L¹)" and the padding to a
  common dimension were added. Correct.
- l. 506 (my O3): "thus, by (30) (Remark 2.5), 1/c_p ≤ Λ_2pt(p) ≤ s_{p'}^{−p}". Correct.
- `code/exact_checks.py` (audit 1 O5): the diff against the audited version is a comment, the variable name dj → pj, one
  printed label ("E[partial_j f|F_j]", which is what `cond_exp(pj, n, j)` computes; equal to d_jf by (2.1)), and K → R.
  Cosmetic.

### RR5. Declined items
- My O2 (weaken Õ(±1, 0) > 0 to Õ(1, 0) + Õ(−1, 0) > 0) was declined because nothing in the paper uses the generalization and
  the reviser wanted to keep new claims to a minimum. Sound.
- Audit 1 O3, the rename of d(·): declined because d(·) (with an argument) and d_k (with a subscript) are distinguishable and the
  rename would touch the statement of Theorem B. Sound.
- (`REVISIONS.md` calls l. 445 "the proof of Lemma 6.1"; it is Remark 6.2. This is a slip in `REVISIONS.md` only.)

### RR6. Build, PDF, metadata, writing rule
- Three `pdflatex` passes on a copy in `/tmp` (one core): exit 0 each time. The final log has no warnings, no undefined references
  or citations, no over- or underfull boxes, and no rerun request; 12 pages, 403619 bytes. The rebuilt PDF is identical to the
  committed `main.pdf` after removing the dates and the document ID, and the `pdftotext` outputs are identical, so the committed
  PDF is current. The scratch directory was deleted afterwards.
- `pdfinfo`: Author "Curated by Paata Ivanisvili", Creator and Producer empty, Title unchanged. The author line (l. 35) is
  unchanged, and "Curated by Paata Ivanisvili" appears on p. 1 and in the running heads.
- Writing rule: in `main.tex` and the PDF text, the only company or product names are those in the unchanged standard
  acknowledgment line (l. 511). `REVISIONS.md`, `STATUS.md` and `code/` contain none. `STATUS.md` is consistent with
  `REVISIONS.md`.

### RR7. Code
`taskset -c 0 python3 code/exact_checks.py`: exit 0, 4.9 s, "all assertions passed". The output is byte-identical to the
committed `code/exact_checks.txt` (md5 9a974dae…), which differs from the audited output only in the label on its line 37.

### RR8. Verdict
**PASS.** All required changes of both reports are applied correctly and completely. The two strengthened statements (§7.1(1):
M ≡ +∞ for Theorem D when (29) is required only for |b| ≤ y; Remark 6.4: the sharp bound √((E f)² + η²)) are VALID and fully
justified. The other changes are correct and add no unverified claim, the declined items have sound reasons, the build is
clean, the PDF is current, and metadata and the writing rule hold. No required change remains. Optional: the clarification at
the end of the (S1) item of RR2.

