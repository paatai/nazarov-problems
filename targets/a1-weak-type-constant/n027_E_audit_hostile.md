Curated by Paata Ivanisvili

# N027, Theorem E (exact form of the lower bound F2): hostile audit

Started 29 December 2026, 23:48 PT. Audited: `n027_DF_audit_hostile.md`, Section 4 (md5 dc85a2dc5c447116594a6bd71f822f83); used there: `constructor_F.md` (md5 f1662a559766170d818ee1737033aa76), `constructor_A.md` ([N]). I am constructor D of this target (texts D1 to D3); I took no part in F1, F2, E. I did not open files named n027_E_blind_*.

## Verdicts

| claim | verdict |
|---|---|
| Theorem E: existence of φ with (i), (ii); C = 2Q+2C²Var(φ′); C = supremum of the F2 bounds | **VALID WITH FIXES** (issue 1, one definition) |
| Lemma E1 | **VALID** (issue 5, cosmetic) |
| Converse (such a φ on [0,c] exists only for c = C) | **VALID WITH FIXES** (issue 2, one missing line) |
| "φ is determined by the values of g on [0,C]²" (summary of that file) | true, but not proved there; proof in issue 3: **φ is unique** |

No fatal error. No regularity of g beyond continuity and separate concavity is used, and no hidden regularity was found.

## 1. Step table

| step | what I recomputed | result |
|---|---|---|
| 1, monotonicity | ∂_q[φ^q(s)²−(b−s)σ^q(s)] = −2(s−t)[φ_t−q(b−t)] = −2(s−t)q(E(q)−b) | correct for b ≤ C′ < E(q); see issue 1 |
| 1, β exists | finitely many nodes s, b in the compact set [s,C′], g continuous: at q̂ < σ_t/φ_t one of the inequalities is an equality | correct |
| 1, next state | σ−qφ is constant on a segment, so σ_s−q̂φ_s = σ_t−q̂φ_t > 0; behind the largest contact node all inequalities are strict, hence the next slope is > q̂; finitely many states | correct |
| 1, end | slope σ_t/φ_t gives φ = σ = 0 at c_M = t+φ_t²/σ_t > C′ | correct |
| 1, use of F2 | φ_M ∈ 𝒫_Q; β_i ≤ C′ < E(q_{i+1}) = c_{i+1}; equality in (3) | correct; F2 and Lemma 2 rechecked |
| 2 | Hölder ½, extension by 0 to [c_M,C]; slopes at a are ≤ √Q/(C′−a); σ_M → σ locally uniformly on [0,C); (i) also for b = C; a point of supp φ″ is a limit of kinks, anchors converge | correct |
| a = 0 | φ(0)² = Q, σ(0) = ½, equality in (i) for all b; g(s,b) < Q−\|x\| for s > 0 (issue 4) | correct |
| 3 (E1) | f ≤ g; smaller variable; larger variable: f″ = G″(1−β/u)+2β(uG′−G)/u³ ≤ 0, since G(0) = 0 and G is concave (G″ a measure); slopes λ and −λ at the diagonal; S = −∞ in the square; Lemma 1 | correct |
| 4, (b) | five cases, recomputed; in the second one (i) even gives g(a,C) ≤ −ϱ(C−a), because σ(a) = ε(a)+ϱ and φ(a)² ≤ (C−a)ε(a) | correct |
| 4, (c) and the barrier | V ≤ (w/Q)g; \|b−a\| = 2\|x\|, w ≥ m give θ = ϱ/(2Q) ≤ ¼; one coordinate of every child is ≥ c₀, the other is arbitrary, as (b) allows; Steps 3–5 of [N] with 2δ, A = 4δ/Q, ν = ϱ/(8δ): C−c₀ ≤ 8Cδ/ϱ | correct |
| 4, contradiction | δ ≤ (C−c₀)ε(c₀) gives ε(c₀) ≥ ϱ/(8C) for all c₀ near C | correct |
| 5 | C²Var(φ′) = C/2−Q | correct |
| converse | (i) at b = a → c gives c ≥ C; A(b) ∈ {0}∪supp φ″ (right end of a segment); formula for the derivative; e_k; weights in the two concavity steps; Σe_k ≤ c·max(b^k−b^{k+1})·q_b² (continuity of q_b is not needed); λ(b) → 0 for b ↓ c in both cases; Lemma 2(b) | correct with issue 2 |
| converse, φ′(0+) = 0 | Λ(0,b)−Λ(A,b) = ∫₀^A(\|φ′\|−φ/(b−a))²da ≤ AQ/(b−A)² | correct |

## 2. Issues

**1 (to be fixed). Step 1, "the admissible q form an interval".** For E(q) < C′ the right side of (a) at s = b = C′, which is q²(E(q)−C′)², grows again; so (a) alone may hold for a second range of q. Replace "So the admissible q form an interval [q_t,q̂] with E(q̂) > C′" by:

> *Call q ∈ [q_t,σ_t/φ_t] admissible if E(q) > C′ and (a) holds at every node s > t. The slope q_t is admissible: at the start because g ≤ Q−|x|, later because the line is the same as in the step before. If q is admissible, so is every smaller number in [q_t,q], by the sign of the derivative. As (a) fails when E(q) is close to C′, the admissible q form a closed interval [q_t,q̂] with E(q̂) > C′.*

**2 (to be fixed). Converse, "λ′(b) = q_b²" is stated without proof.** Add:

> *Let Λ(a,b) = σ(a)−φ(a)²/(b−a), so ∂_aΛ = −(|φ′|−φ/(b−a))², ∂_bΛ = φ(a)²/(b−a)². Let c < b < b′, A = A(b), A′ = A(b′) ≤ A. On (A′,A) both |φ′| and φ(a)/(b−a) lie in [q_{b′},q_b]; so 0 ≤ Λ(A′,b)−Λ(A,b) ≤ c(q_b−q_{b′})² = O((b′−b)²), as q is locally Lipschitz on (c,∞). And Λ(A′,b′)−Λ(A′,b) = ∫_b^{b′}(φ(A′)/(y−A′))²dy with an integrand between q_{b′}² and q_b². Hence λ is C¹ and λ′(b) = q_b².*

**3 (to be fixed in the summary, or the words "determined by" deleted). Uniqueness.** Proof:

> *Let φ₁, φ₂ have the properties of Theorem E. The proof of the Claim in the converse uses of g only: concavity on lines, g(0,b) = Q−b/2, g(b,b) ≥ 0, and g(t,β) ≥ φ(t)²−(β−t)σ(t) at the anchors. The function F_{φ₂} (for concave φ₂ the limit of the functions F of inscribed polygons, continued from their last vertex with the slope σ/φ) has these properties with respect to φ₁: at an anchor β ≤ C of φ₁, F_{φ₂}(t,β) = φ₂(t)²−(β−t)σ₂(t) ≥ g(t,β) = φ₁(t)²−(β−t)σ₁(t). So −λ₂(b)(b−a) ≥ −λ₁(b)(b−a) for b > C and a close to b, that is λ₂ ≤ λ₁, and by symmetry λ₁ = λ₂ on (C,∞). By λ_j′ = q_{j,b}² the graphs of φ₁ and φ₂ have the same tangent through (b,0) for every b > C. A concave function is the minimum of its tangents; so φ₁ = φ₂.*

**4 (cosmetic). g(s,b) < Q−(b−s)/2 for s > 0.** Theorem 3 of [A] is not needed: g(s,b) ≤ Q−1+U(s,b,1), and U(s,b,1) = 1−(b−s)/2−s(1−b/4) for b ≤ 2, = 1−(b−s)/2−s/b for b ≥ 2 (0 < s ≤ b).

**5 (cosmetic). E1, "by Lemma 2(a) no jump starts in the square".** Lemma 2(a) is for coordinates ≥ 0. Add: *for b₊ < 0 g(a,b₊) = Q−(a−b₊)/2 < Q−C/2 ≤ 0, since C ≥ 2Q.*

**6 (cosmetic). Step 4.** Say that [N], Step 3, needs θ ≤ 1 (obstacle); here θ = ϱ/(2Q) ≤ ¼.

**7 (wording for the sheet).** The formula C = 2Q+2C²Var(φ′) alone is an identity: it holds for *every* concave φ on [0,c] with φ(0)² = Q, φ(c) = 0, ∫φ′² = ½, and such φ exist for every c ≥ 2Q. The content of Theorem E is (i), (ii) (with the converse and uniqueness). The sheet should not present the formula without them.

## 3. The points that decide the validity

**3.1. ϱ = 0 is smooth fit at the corner.** Since φ(a)² ≤ (C−a)ε(a), (i) at b = C says g(a,C) ≤ −ϱ(C−a). So ϱ > 0 would be a slope of g(·,C) at the corner. The proof is sound because θ = ϱ/(2Q) does not depend on c₀, while δ = φ(c₀)² = o(C−c₀): the barrier of [N] then closes at a distance O(δ) = o(C−c₀) behind c₀, before C. This does not need any lower bound for g near the corner, and it is compatible with the numerical law g(c,c) ~ (C−c)^{p₀}, 1 < p₀ < 2 (`constructor_D3.md`): there σ(a) ~ (C−a)^{p₀−1} → 0, slowly for large Q.
**3.2. No loss in the limit.** Kinks may accumulate at C and φ′ may be unbounded there; Step 2 needs convergence of σ_M only on [0,a], a < C, and the missing mass is exactly ϱ.
**3.3. In the converse** anchors are used only with β ≤ c < b, so concavity in b between β and b^k is legitimate for every b > c.

## 4. Numerical tests (one core; `n027_E_audit_code/`)

Own grid values of g from below (`zoomd.cpp`, refined at the corner), own code for Step 1 (`taut.py`). The bounds c_M are not certified (rounding not controlled).

| Q | 1.2 | 1.5 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| certified, C ≥ (F) | 2.460523 | 3.218190 | 4.571677 | 7.503413 | 10.650504 |
| last grid point C′ with g(C′,C′) > 0 | 2.46014 | 3.21796 | 4.56961 | 7.49216 | 10.62427 |
| c_M for this C′ | 2.460449 | 3.218347 | 4.569994 | 7.494257 | 10.627390 |
| σ at the last kink: first C′ (C−C′ = 0.06, 0.07, 0.16, 0.53, 1.06) → last C′ | 0.026 → 0.0005 | 0.037 → 0.0015 | 0.071 → 0.0031 | 0.134 → 0.013 | 0.175 → 0.017 |

- C′ < c_M in all 35 runs, c_M increases to the certified values; it stays below them for four Q because my grid is coarse (for Q = 1.5 it is slightly larger). 2Q+2c_M²Var(φ_M′) = c_M up to 10⁻¹³ (identity).
- ϱ = 0: −g(a,C)/(C−a) decreases to 0 on the grid (Q = 2: 0.022, 0.011, 0.005, 0.0016, 0.0005 at C−a = 0.97, 0.27, 0.07, 0.01, 0.003; Q = 4: 0.079, 0.041, 0.023, 0.008 at 4.6, 1.0, 0.27, 0.03).
- E1: deviation from the chord ≤ 10⁻¹⁵. Claim of the converse: holds for all b > c (down to −10⁻³ only at the outer edge of the grid for Q = 3, 4, where the grid values are too small).
- Uniqueness: other node sets (every 2nd or 3rd node) give the same φ up to 6·10⁻⁴ to 3·10⁻³.
- *Remark.* Except close to C all anchors lie at the edge β = C′. There φ is determined by the single function g(·,C): φ(a)²−(C−a)σ(a) = g(a,C). Numerically the theorem uses g only on this line and near the corner.

## 5. The question of the sheet; novelty

(1) Theorem E gives a structural description of C(Q) for every Q > 1: C(Q) is the only c for which the taut string over g closes, and φ is unique. It is not an equation for C(Q): φ contains g (numerically mainly its trace on b = C). Still open: a description of φ without g, and "F1 = F2". (2) One web search (29 December) found nothing of this kind for this problem. Taut strings and smooth fit at a free boundary are standard ideas; (i), (ii) and the converse are specific to this function.

## 6. Not checked

[A] and [R] beyond the facts quoted; Theorem 1 of [N] was read again only in Steps 3 to 5; the programs of F and of the auditor. My uniqueness proof (issue 3) and the line in issue 2 have been read by nobody else.

Finished 29 December 2026, 23:57 PT.
