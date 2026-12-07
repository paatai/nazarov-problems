# Paper audit 2 — paper/two-point-bellman

Referee 2 of 2 (independent; the report of referee 1 was not read). Audited version: `main.tex` md5
1c77b0387ab2adfcd8e36efa62826faf, `main.pdf` md5 5ba7e7f172466fa83cfeaddbe976df63 (11 pp.). Scratch work in
`paper/two-point-bellman/code_audit2/`. No git write command was run; `main.tex` and `main.pdf` were not edited.

Status: **in progress** (report saved incrementally).

## 0. Procedure
For the items of duty 1 (Remark 5.1 (1)–(3); the paragraph after Theorem C; Remarks 6.3, 6.4, 6.5; §7.1 (1), (3); the bounds of
§7.3(2)) I read only the statements (the theorem statements of §1, the definitions and lemmas of §2, the definition of the split
tree in §6.1, and the summaries in `STATUS.md`), wrote the derivations of §1 below, and only then read the paper's text for these
items and compared (§1.x "Comparison").

Notation used below: ∂_jf = ½(f − f∘S_j) (main.tex l. 52), relaxed pairs as in Definition 1.2 (l. 121–131), trees as in
Definition 2.1, Y_± = √(a² + (y ± b)²) for a move (a, b) at (x, y).

## 1. Independent derivations (written before reading the paper's proofs of these items)

### 1.1 Paragraph after Theorem C (l. 148)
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
Pending: (1) requires the proofs of Theorems A(b), B(b), D(a), which are checked in §2; (3) requires the statement.

