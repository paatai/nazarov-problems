# check_CMP — blind reconstruction (Phase 1) and hostile check (Phase 2) of the claim about Cheng–Miamee–Pourahmadi 1998, Theorem 1

Agent: fresh subagent, 2026-12-06 (started 17:33 UTC). Role: blind reconstructor (Phase 1), then hostile checker (Phase 2).
Read before Phase 1: `targets/ROLES.md`, `paper/nazarov-q11/main.tex` (all of it; Section 6 in detail), `targets/nazarov-q11/AUDIT.md`.
**Not opened before Phase 1 was saved:** `paper/nazarov-q11/AUDIT_paper_1.md`. Level: 1 (statement of the claim + the paper's
Lemma 6.2 / Theorem 6.4(a), which I re-derived; nothing from the auditor's argument).
Scratch code (not in the repository): `/tmp/cmp/cmp_numerics.py`, `/tmp/cmp/cmp_dual_lb.py`, `/tmp/cmp/cmp_closed_cert.py`,
`/tmp/cmp/cmp_rational_cert.py`.

**Claim checked.** [CMP] R. Cheng, A. G. Miamee, M. Pourahmadi, *Some extremal problems in L^p(w)*, Proc. Amer. Math. Soc. 126 (1998),
no. 8, 2333–2340, doi:10.1090/S0002-9939-98-04275-0, Theorem 1, is false for p = 2: for w = w₁ = |cos t|^{½ sgn cos t} and a suitable
S (a shift of A★ minus {0}) one has σ₂(w,S)·σ₂(1/w,S^c) > 1 with both factors positive. Moreover, for fixed admissible w, the p = 2
identity holds for all S ⊆ Z₀ iff {e_n} is hereditarily complete (HC) in L²(w).

---------------------------------------------------------------------------------------------------------------------------------

# PHASE 1 — independent reconstruction

## 0. Source check of the quoted statement

The publisher's PDF could not be downloaded here (HTTP 403), but a web-search tool returned extended verbatim text of [CMP] from
the DOI landing page. From that text (I have not seen the typeset PDF; formulas came through as flattened text):
- "dλ is normalized Lebesgue measure on the unit circle", w ≥ 0 integrable.
- "Let us write H(S) for the collection of finite trigonometric sums with frequencies in S. Then σ_p(w,S)^p = inf{∫|1−φ|^p w dλ : φ ∈ H(S)}."
- "Let Z₀ = Z∖{0}, and for any subset S ⊆ Z₀, let S^c = Z₀∖S … we fix the parameter p with 1 < p < ∞, we define q by 1/q + 1/p = 1,
  and we put s = −1/(p−1)."
- "Theorem 1. Suppose that w is a nonnegative integrable function on the circle, and w^s is integrable. For any subset S ⊆ Z₀, we have
  σ_p(w,S) = σ_q(w^s,S^c)^{−1}, provided that σ_p(w,S) or σ_q(w^s,S^c) is positive." — **the quotation in the task is accurate.**
- It is introduced as "a special case of Theorem 3.1 in [6] with a shorter and more direct proof", [6] = A. G. Miamee and
  M. Pourahmadi, *Best approximation in L^p(dμ) and prediction problems of Szegő, Kolmogorov, Yaglom and Nakazi*, J. London Math.
  Soc. (2) 38 (1988), 133–145. (Not checked here; see §5.)
- Proof (as retrieved): σ_p(w,S)^p = inf{∫|φ|^p w dλ / |∫φ dλ|^p : φ ∈ H(S∪{0}), φ̂₀ ≠ 0}; "This expresses σ_p(w,S) as the reciprocal
  of the norm of 1, viewed as a bounded linear functional on the span of {φw^{−s} : φ ∈ H(S∪{0})} in L^p(w^s). But then this is just
  the distance from 1 to the annihilator of {φw^{−s}: φ ∈ H(S∪{0})} in L^q(w^s). That annihilator consists exactly of those f in
  L^q(w^s) such that ∫ f·φw^{−s}·w^s dλ = 0 for all φ ∈ H(S∪{0}). The collection of such f, in turn, is spanned by
  H(Z∖[S∪{0}]) = H(S^c)." The last sentence is the false step (§4).

Normalization. With dλ = dt/2π the identity is consistent in trivial cases (w ≡ 1, S = ∅: both sides 1). With unnormalized dt every
product would carry a factor 2π, so normalized measure is the only sensible reading, and it is the paper's. The counterexample below
does not depend on the normalization: for the same w₁ the normalized product equals 1 for S = ∅ and for half-lines (Lemma 1(c),
as D_A = 0 there; cf. the controls in §3.4) but exceeds 1 for S★ = A★∖{0}, so no rescaling can repair the identity.

## 1. Setting (p = 2)

For p = 2: q = 2, s = −1, w^s = 1/w. The hypotheses of Theorem 1 are exactly: w ≥ 0, w ∈ L¹, 1/w ∈ L¹, i.e. w is **admissible**
in the sense of the paper (then w > 0 a.e.). Norms: ‖h‖_w² = ∫|h|²w dm, dm = dt/2π. For S ⊆ Z₀ put
  A := S ∪ {0} (disjoint union), so Z∖A = S^c,  Π(S) := σ₂(w,S)·σ₂(1/w,S^c),
E_B(w) = closed span of {e_n}_{n∈B} in L²(w), L²_B(w) = {h ∈ L²(w): spec h ⊂ B}, D_A := L²_A(w) ⊖ E_A(w).
Since H(B) is dense in E_B(w): σ₂(w,S) = dist_{L²(w)}(1, E_S(w)) and σ₂(1/w,S^c) = dist_{L²(1/w)}(1, E_{S^c}(1/w)).

Facts used (re-derived, as in Lemma 6.2): for admissible w, ‖h‖₁ ≤ ‖1/w‖₁^{1/2}‖h‖_w, so ĥ(n) is continuous on L²(w), L²_B(w) is
closed and E_B(w) ⊂ L²_B(w); e_n/w ∈ L²(w) and ⟨h, e_n/w⟩_w = ĥ(n). The map U: L²(1/w) → L²(w), Ug = g/w, is unitary
(∫|g/w|²w = ∫|g|²/w; inverse h ↦ hw), with U e_n = e_n/w and U1 = 1/w.

## 2. Projection formulas [proved]

**Lemma 1.** Let w be admissible, S ⊆ Z₀, A = S ∪ {0}. Then
 (a) σ₂(w,S)^{−1} = ‖P_{E_A(w)}(1/w)‖_w = sup{|ĥ(0)| : h ∈ E_A(w), ‖h‖_w = 1};
 (b) σ₂(1/w,S^c) = ‖P_{L²_A(w)}(1/w)‖_w = sup{|ĥ(0)| : h ∈ L²_A(w), ‖h‖_w = 1};
 (c) Π(S)² = 1 + σ₂(w,S)²·‖P_{D_A}(1/w)‖_w². Hence Π(S) ≥ 1, and **Π(S) = 1 iff ĥ(0) = 0 for every h ∈ D_A** (iff 1/w ⊥ D_A, iff
     P_{L²_A(w)}(1/w) ∈ E_A(w));
 (d) both factors are positive and finite: (∫w^{−1}dm)^{−1/2} ≤ σ₂(w,S) ≤ (∫w dm)^{1/2} and (∫w dm)^{−1/2} ≤ σ₂(1/w,S^c) ≤ (∫w^{−1}dm)^{1/2}.
     So the proviso of Theorem 1 is automatically satisfied at p = 2.

*Proof.* (a) ℓ(h) := ĥ(0) = ⟨h, 1/w⟩_w is bounded on L²(w), vanishes on E_S(w) (it vanishes on each e_n, n ∈ S, as 0 ∉ S) and
ℓ(e₀) = 1. Since E_A(w) = C·e₀ + E_S(w) (a closed subspace plus a finite-dimensional one), each h ∈ E_A(w) is h = c e₀ + u with
u ∈ E_S(w), c = ℓ(h). Thus sup{|ℓ(h)|/‖h‖: 0 ≠ h ∈ E_A} = sup_{c≠0,u}|c|/‖c e₀+u‖ = 1/dist(e₀, E_S(w)) = 1/σ₂(w,S); boundedness of ℓ
forces dist(e₀,E_S) ≥ ‖1/w‖_w^{−1} > 0. Finally sup{|⟨h,1/w⟩|: h ∈ E_A, ‖h‖ = 1} = ‖P_{E_A}(1/w)‖.
(b) U maps E_{S^c}(1/w) onto F := closed span{e_n/w : n ∈ S^c} and 1 to 1/w, so σ₂(1/w,S^c) = dist_{L²(w)}(1/w, F) = ‖P_{F^⊥}(1/w)‖.
F^⊥ = {h: ⟨h, e_n/w⟩_w = ĥ(n) = 0 ∀ n ∈ S^c} = L²_{Z∖S^c}(w) = L²_A(w).
(c) E_A ⊂ L²_A gives ‖P_{L²_A}x‖² = ‖P_{E_A}x‖² + ‖P_{D_A}x‖²; divide by ‖P_{E_A}x‖² = σ₂(w,S)^{−2} with x = 1/w, and use (a), (b).
(d) For φ ∈ H(S): 1 = ∫(1−φ)dm ≤ ‖1−φ‖_w‖w^{−1/2}‖₂; similarly for ψ ∈ H(S^c) with the roles of w and 1/w exchanged; upper bounds
from φ = 0, ψ = 0. ∎

(Remark: (c) also reproves the elementary Hölder direction Π(S) ≥ 1; directly: for φ ∈ H(S), ψ ∈ H(S^c),
∫(1−φ)\overline{(1−ψ)}dm = 1 since S, S^c, {0} are pairwise disjoint, and Cauchy–Schwarz gives 1 ≤ ‖1−φ‖_w‖1−ψ‖_{1/w}.)

## 3. Consequences

### 3.1 Shift invariance [proved]
Multiplication by e_m is unitary on L²(w), maps E_B(w) onto E_{B+m}(w) and L²_B(w) onto L²_{B+m}(w), hence D_B onto D_{B+m}, and
(e_m h)^(0) = ĥ(−m).

### 3.2 The identity for all S ⟺ HC [proved]
**Theorem 2.** For fixed admissible w: Π(S) = 1 for all S ⊆ Z₀ ⟺ E_B(w) = L²_B(w) for all B ⊆ Z ⟺ {e_n} is HC in L²(w)
(the last equivalence is Lemma 6.2 / Lemma 6.1, re-derived: the orthogonal complement of the mixed system
{e_n}_{n∈B} ∪ {e_n/w}_{n∉B} is L²_B ⊖ E_B).
*Proof.* (⇐) D_A = 0 for every A, so Π = 1 by Lemma 1(c). (⇒) Let 0 ≠ h ∈ D_B. Since h ∈ L¹, some ĥ(m) ≠ 0 (uniqueness theorem);
then m ∈ B. By 3.1, h' = e_{−m}h ∈ D_{B−m} with ĥ'(0) = ĥ(m) ≠ 0 and 0 ∈ B − m. With S = (B−m)∖{0}, A = B − m, Lemma 1(c) gives
Π(S) > 1. ∎
Corollary (via Theorem 6.3 of the paper): Theorem 1 of [CMP] at p = 2, for all admissible w and all S, is *equivalent* to a positive
answer to Nazarov's question. So the paper's Theorem 3.1 (the pair f, g) already refutes [CMP, Thm 1] for p = 2, e.g. with the weight
w = (1+|g|)/(1+|f|) from the proof of Theorem 6.3.

### 3.3 The weight w₁ [proved]
Re-check of Theorem 6.4(a): w₁, 1/w₁ ∈ L¹ (|cos t|^{−1/2} is integrable). With f = 2Φ·1_{cos>0}, |Φ|² = (2|cos t|)^{−1}:
|f|²w₁ = 2(cos t)^{−1/2} on {cos > 0}, f = 0 elsewhere; |g|²/w₁ = 2(cos t)^{1/2} on {cos > 0} and 2 sin²t |cos t|^{−1/2} on {cos < 0};
all integrable. Λ(h) = ∫h ḡ dm = ⟨h, g/w₁⟩_{w₁} is bounded, kills e_n for n ∈ A★ (spec g = Z∖A★), Λ(f) = ∫f ḡ dm = 1. So
f ∈ L²_{A★}(w₁)∖E_{A★}(w₁) and D_{A★}(w₁) ≠ 0 (it contains P_{L²_{A★}}(g/w₁), whose inner product with f is 1).
**Theorem 3 (the claim, existential form).** There is m ∈ A★ with Π((A★ − m)∖{0}) > 1 for w = w₁; both factors are positive.
*Proof.* Theorem 2's (⇒) argument with B = A★ and any nonzero h ∈ D_{A★}(w₁); positivity by Lemma 1(d). ∎

### 3.4 The trivial shift already works: an explicit counterexample [proved, up to evaluation of explicit constants]
Let S★ = A★∖{0} = {2,4,6,…} ∪ {−1,−3,−5,…}; then S★^c = Z₀∖S★ = {1,3,5,…} ∪ {−2,−4,…} = −S★.
**Symmetries.** (i) w₁(t+π) = 1/w₁(t), so τh(t) = h(t+π) is unitary L²(1/w₁) → L²(w₁), fixes 1 and maps H(B) onto H(B)
(e_n ↦ (−1)^n e_n); hence σ₂(1/w₁,B) = σ₂(w₁,B) for every B ⊆ Z₀. (ii) w₁ is even, so σ₂(w₁,B) = σ₂(w₁,−B).
Therefore σ₂(1/w₁,S★^c) = σ₂(w₁,−S★) = σ₂(w₁,S★) and **Π(S★) = σ₂(w₁,S★)²**; [CMP, Thm 1] would force σ₂(w₁,S★) = 1.
**Dual certificate.** If g ∈ L²(1/w₁) has spec g ⊂ Z∖S★ = {0} ∪ (Z∖A★), then for every φ ∈ H(S★),
∫(1−φ)ḡ dm = \overline{ĝ(0)} (finite sum, as 1−φ is a trigonometric polynomial with spectrum in {0}∪S★), so Cauchy–Schwarz gives
σ₂(w₁,S★) ≥ |ĝ(0)|/‖g‖_{L²(1/w₁)}. Take, with g = e^{it}Φ + e^{−2it}Φ̄ the function of Theorem 3.1 (spec g = Z∖A★),
  g# = 1 − (2/5) g + (17/100) e₁ + (39/100) e₋₂ ,  spec g# ⊂ {0} ∪ (Z∖A★),  ĝ#(0) = 1.
‖g#‖²_{L²(1/w₁)} = cᵀGc with c = (1, −2/5, 17/100, 39/100) and the real symmetric Gram matrix of (1, g, e₁, e₋₂) in L²(1/w₁):
  G = [[m₀, γ₀, m₁, m₂], [γ₀, ‖g‖², γ₁, γ₋₂], [m₁, γ₁, m₀, m₃], [m₂, γ₋₂, m₃, m₀]], where, with I(ν,a) = ∫_{−π/2}^{π/2}cos^ν v e^{−iav}dv
  = πΓ(ν+1)/(2^νΓ(1+(ν+a)/2)Γ(1+(ν−a)/2)) and a = n + ½,
  m_n = (1/w₁)^(n) = (2π)^{−1}[I(−½,n) + (−1)^n I(½,n)]: m₀ = 1.2160067234, m₁ = 0.1031709345, m₂ = −0.2019329709, m₃ = −0.1890837937;
  γ_n = ⟨g, e_n⟩_{L²(1/w₁)} = (√2/2π)[2 sin(aπ/2)/a − (−1)^n(sin((a−1)π/2)/(a−1) − sin((a+1)π/2)/(a+1))]: γ₀ = 4/(3π) = 0.4244131816,
  γ₁ = γ₋₂ = 0.5941784542;  ‖g‖² = (B(½,¾) + B(½,¼) − B(½,5/4))/π = 1.8755955524
  (on {cos>0}: g/w₁ = √2e^{−it/2}; on t = π+u: g/w₁ = −√2 i sin u e^{−iu/2}).
Result (50-digit evaluation of the closed forms; independently reproduced by tanh-sinh quadrature of the explicit functions):
  ‖g#‖² = 0.98297462540815… < 1, hence σ₂(w₁,S★) ≥ 1.0086229 and **Π(S★) ≥ 1.0173202 > 1**, both factors ≥ 1.0086 > 0.
(The optimal combination of the same four functions gives σ₂(w₁,S★) ≥ 1.0086436.)

**Numerics [numerical].** Truncating S and S^c to [−N, N] gives upper bounds that decrease to the true values (Toeplitz Gram matrices
of the exact moments of w₁, 1/w₁; condition numbers ≤ 6·10²). At N = 1600:
| A = S ∪ {0} | σ₂(w₁,S) | σ₂(1/w₁,S^c) | product (upper bound) |
|---|---|---|---|
| A★ (S = S★) | 1.0525126 | 1.0525126 | 1.1077827 |
| A★ − 2 | 1.0479672 | 1.0395700 | 1.0894352 |
| A★ − 4 | 1.0492755 | 1.0137660 | 1.0637198 |
| A★ − 6 | 1.0498245 | 0.9989143 | 1.0486846 |
| {0} (S = ∅) | 1.1027269 | 0.9163456 | 1.0104789 (→ 1, slowly) |
| Z_{≤0} (S = Z_{<0}) | 1.0010896 | 1.0010896 | 1.0021804 (→ 1) |
| 2Z | 1.0503130 | 0.9577379 | 1.0059245 (→ 1) |
The controls tend to 1 as predicted (D_A = 0 there: A = {0} trivially; half-lines and 2Z by Corollary `cor:nested` (a), (b) +
Theorem 6.3). For A★ the shifts −1, −3, −5, −7 give the same values as 0, 2, 4, 6 (reflection: −A★ = A★ + 1). A richer dual test space
(1; the 17 square-integrable combinations a_j + (−1)^j b₀ (0 ≤ j ≤ 8), b_j − (−1)^j b₀ (1 ≤ j ≤ 8) of a_j = e^{i(2j+1)t}Φ,
b_j = e^{−i(2j+2)t}Φ̄; 16 monomials e_n with n ∈ Z∖A★) gives σ₂(w₁,S★) ≥ 1.05250942; with the truncation
upper bound (extrapolated limit ≈ 1.0525094) this pins **σ₂(w₁,S★) ≈ 1.052509, Π(S★) ≈ 1.10778**.

## 4. Where the proof in [CMP] breaks (p = 2)
w^{−s} = w and L^p(w^s) = L²(1/w). Their first two steps are correct: σ₂(w,S)^{−1} is the norm, on
Y = {φw : φ ∈ H(S∪{0})} ⊂ L²(1/w), of the functional y ↦ ∫ y·1·w^{−1} dλ (= ∫φ dλ for y = φw), hence equals dist_{L²(1/w)}(1, Y^a)
(Hahn–Banach), where Y^a = {f ∈ L²(1/w): ∫ f φ dλ = 0 ∀φ ∈ H(S∪{0})} is the annihilator (bilinear pairing ∫ f g w^{−1} dλ), i.e. the
full spectral subspace L²_{−S^c}(1/w) (the sign is immaterial since σ₂(v,B) = σ₂(v,−B) for real v). The false step is "Y^a is spanned
by H(S^c)", i.e. E_{−S^c}(1/w) = L²_{−S^c}(1/w). That is exactly an instance of hereditary completeness; without
it one only gets σ₂(w,S)^{−1} = dist(1, L²_{−S^c}(1/w)) ≤ dist(1, E_{−S^c}(1/w)) = σ₂(1/w,S^c), the trivial half Π ≥ 1. A correct
general-p version: σ_p(w,S)^{−1} = inf{‖1−f‖_{L^q(w^s)} : f ∈ L^q(w^s), f̂(n) = 0 for n ∈ −(S∪{0})}; it coincides with σ_q(w^s,S^c)
precisely when the best approximant lies in the closure of H(−S^c).

## 5. Phase 1 verdict
**VALID.** (i) [CMP, Theorem 1] (statement verified against the paper's text, dλ normalized) is false for p = 2: w₁ is admissible
(= the hypotheses), and some S = (A★ − m)∖{0} has Π(S) > 1 with both factors positive (rigorous from Theorem 6.4(a) + shift);
in fact m = 0 works: Π(A★∖{0}) ≥ 1.0173 by an explicit four-term certificate (≈ 1.1078 numerically). (ii) For fixed admissible w,
the p = 2 identity holds for every S ⊆ Z₀ iff {e_n} is HC in L²(w) (Theorem 2); hence [CMP, Thm 1] at p = 2 for all w is equivalent to a
positive answer to Nazarov's question. Caveats: the PDF itself was not seen (text via search index); [MP 1988, Thm 3.1], of which
Theorem 1 is said to be a special case, was not checked and may share the defect.

(Phase 1 saved 2026-12-06 ~17:55 UTC, before opening `paper/nazarov-q11/AUDIT_paper_1.md`.)

---------------------------------------------------------------------------------------------------------------------------------

# PHASE 2 — hostile check of the auditor's argument and of the Q1 literature statements

Read now: `paper/nazarov-q11/AUDIT_paper_1.md`, section "Re-review, round 2" (V3, V4 Q1–Q3, V5). Sources consulted: full text of
Urbanik 2000 (via the DOI landing page / bibliotekanauki.pl text, returned by a search tool), arXiv:math/0106056v1 (Frank–Klotz,
PDF in /tmp), arXiv:0708.3895v1 (Kasahara–Pourahmadi–Inoue, PDF in /tmp), text of Pourahmadi–Inoue–Kasahara, Proc. Amer. Math. Soc.
135 (2007) 1233–1239 (search tool), and the [CMP] text of §0.
Post-save edits to Phase 1 (made after opening the audit; corrections of my own slips, none prompted by it, no verdict changed):
§0 normalization paragraph now cites Lemma 1(c) instead of §3.4; §3.4 the 34-function dual space was misdescribed as having
"9 constrained combinations" (it has 17); §4 the functional and the annihilator Y^a are now stated precisely.

## P2.1 Comparison with Phase 1
V3(c) and the proposed Remark `rem:CMP` use the same route as my Lemma 1 / Theorems 2–3: A = S ∪ {0}, N = L²_A(w) ⊖ E_A(w),
σ₂(w,S) = ‖P_{E_A}(1/w)‖^{−1}, σ₂(1/w,S^c) = ‖P_{L²_A}(1/w)‖ via g ↦ g/w, equality iff ĥ(0) = 0 on N, then the shift e_{−k}.
No mathematical discrepancy. My reconstruction adds: both factors are automatically positive at p = 2 (Lemma 1(d)), and the shift
is unnecessary (k = 0 works, §3.4).

## P2.2 V3(c), line by line
1. "Let w be admissible, S ⊆ ℤ₀, A = S ∪ {0}, N = L²_A ⊖ E_A." — fine.
2. "ĥ(0) = ⟨h,1/w⟩_w vanishes on E_S(w), and E_A(w) = E_S(w) + ℂ. Hence σ₂(w,S) = ‖P_{E_A}(1/w)‖^{−1} > 0, so the proviso holds." —
   correct. The "hence" silently uses: E_S + ℂ is closed (finite-dimensional extension), every h ∈ E_A is ĥ(0)·1 + u with u ∈ E_S,
   so sup{|ĥ(0)| : h ∈ E_A, ‖h‖ = 1} = 1/dist(1,E_S); and positivity since ‖P_{E_A}(1/w)‖ ≤ ‖1/w‖_w < ∞. Acceptable.
3. Unitary g ↦ g/w, image of E_{S^c}(1/w) = closed span{e_n/w}_{n∉A}, complement L²_A(w) — correct (n ∉ A ⟺ n ∈ S^c).
4. "σ₂(w,S)σ₂(1/w,S^c) = (1 + ‖P_N(1/w)‖²/‖P_{E_A}(1/w)‖²)^{1/2} ≥ 1, equality iff ĥ(0) = 0 on N" — correct (L²_A = E_A ⊕ N).
5. Choice of 0 ≠ h ∈ L²_{A★}(w₁) ⊖ E_{A★}(w₁) and k with ĥ(k) ≠ 0 — correct: h = f − P_{E_{A★}}f ≠ 0 by Theorem 6.4(a); k exists
   because h ∈ L¹ (Lemma 6.2) and the uniqueness theorem; k ∈ spec h ⊂ A★, which is what makes "A★ − k contains 0" true.
6. Shift by e_{−k} — correct (a unitary preserves orthogonal complements).
7. "For fixed admissible w: identity for all S ⟺ HC; by Theorem 6.3 the p = 2 case of [CMP, Thm 1] is equivalent to a positive answer
   to Nazarov's question" — correct, with "the p = 2 case" read as "for all admissible w and all S ⊆ ℤ₀" (Phase 1, Theorem 2).
8. Kasahara–Pourahmadi–Inoue — **verified**: arXiv:0708.3895v1, p. 3: "a fundamental duality principle (Cheng et al. (1998), Urbanik
   (2000)) of the form (1.5) σ²(f,S)·σ²(f^{−1},S^c) = 1, where S^c is the complement of S in Z∖{0} and f^{−1} ∈ L¹" — no restriction
   on S. "Urbanik himself asserts it only for Q ∈ Λ(X)" — **verified**: [Ur, Theorem 3.1] assumes X ∈ K₀, Q ⊂ C₀ = ℤ∖{0}, Q ∈ Λ(X);
   [Ur, Theorem 3.2] gives only "≥ 1" for X ∈ K.
9. Pourahmadi–Inoue–Kasahara (2.4) — **partly inaccurate (minor, audit text only)**: (2.4) reads σ_p(w,S) = σ_q(w^r,S^c)^{−1} if
   w^r ∈ L¹, for S a finite modification of the half-line, but for **every p ∈ (1,∞)**, not only p = 2. "There it is true, by [Ur] and
   the computation above" justifies only p = 2; for p ≠ 2 one would need an L^p analogue of exactness for finite modifications of
   half-lines (FK point to [Mi, Thm 3.1] for the half-line in L^p). Not used in the proposed paper text, so no effect on Q1–Q3.
10. Typo in V3 item 2: "M̃(S^c) ⊆ M(S′)^d" should be "M̃(S^c) ⊆ M(S⁰)^d", S⁰ = S ∪ {0} (FK's (3.9)).

## P2.3 Proposed Remark `rem:CMP` (V4 Q2), line by line
- "σ(w,S) = dist_{L²(w)}(1,E_S(w))" — equals [CMP]'s σ₂(w,S) (H(S) dense in E_S(w); [CMP]'s dλ is normalized, = the paper's dm). OK.
- "For p = 2, [CMP, Thm 1] asserts σ(w,S)σ(1/w,S^c) = 1 for every admissible w and every such S, provided one factor is positive" —
  accurate: at p = 2 the hypotheses "w ≥ 0 integrable, w^s = w^{−1} integrable" are admissibility; S^c = ℤ₀∖S as in [CMP].
- Projection formulas, "≥ 1 with equality iff ĥ(0) = 0 for every h ∈ N" — correct (P2.2 items 2–4).
- "choose k with ĥ(k) ≠ 0. Then e_{−k}h ∈ L²_{A★−k}(w₁) ⊖ E_{A★−k}(w₁) has coefficient ĥ(k) ≠ 0 at 0, so the identity fails for
  w = w₁ and S = (A★−k)∖{0}" — correct, but the remark does not say why k exists or why S ∪ {0} = A★ − k (needs k ∈ A★).
- "identity for a given admissible w and all S ⟺ HC; by Theorem 6.3 … equivalent to a positive answer to Nazarov's question" — correct.
- "The proof in [CMP] uses the equality L²_{S^c}(1/w) = E_{S^c}(1/w), which, as Frank and Klotz pointed out, is used there without
  proof" — accurate. For q = 1, FK's equality M̃(S^c) = M(S⁰)^d is literally E_{S^c}(1/w) = L²_{S^c}(1/w) (M(S⁰)^d =
  {G ∈ L²(1/w): ∫FḠ dλ = 0 ∀F ∈ E_{S∪{0}}(w)} = L²_{S^c}(1/w); FK's S^c = G∖S⁰ = ℤ₀∖S, as in [CMP]). In [CMP]'s own wording
  (bilinear pairing ∫ f φ dλ) the annihilator is L^q_{−S^c}(w^s) and is claimed to be "spanned by H(S^c)"; the sign is immaterial
  (complex conjugation), so the remark's formulation is fair.
Suggested fixes (all minor, wording only):
  (R1) after "choose k with ĥ(k) ≠ 0" insert "(possible since 0 ≠ h ∈ L¹ by Lemma 6.2; note k ∈ A★, so 0 ∈ A★−k)".
  (R2) after "E_A(w) = E_S(w) + ℂ" insert "so every h ∈ E_A(w) is ĥ(0) + u with u ∈ E_S(w)".
  (R3, optional) add "In fact k = 0 already works: for S = A★∖{0} one has S^c = −S, and the symmetries w₁(t+π) = 1/w₁(t),
  w₁(−t) = w₁(t) give σ(1/w₁,S^c) = σ(w₁,S) ≈ 1.0525 (numerical)", or omit; the existential proof is complete and preferable.
  (R4, optional) mention that the proviso is automatic: σ(w,S) ≥ ‖w^{−1}‖₁^{−1/2} and σ(1/w,S^c) ≥ ‖w‖₁^{−1/2}.
**Verdict on V3(c) / `rem:CMP`: correct (VALID); R1–R2 recommended.**

## P2.4 The Q1 statements about Urbanik 2000 and Frank–Klotz 2002
**Urbanik [Ur]** (Colloq. Math. 86 (2000), no. 2, 153–162, doi:10.4064/cm-86-2-153-162; received 24 May 1999) — checked in the full text:
- K = stationary sequences admitting a dual X* ⊂ [X] with (X_n, X*_m) = δ_{n−m}; K₀ = {X ∈ K : [X*] = [X]}. Λ(X) = {Q ⊂ ℤ :
  [X,Q] = [X*,Q^c]^⊥} (complement in [X]). With his convention R(n) = (X_{n+m},X_m) = ∫e^{inx}µ(dx), X_n ↦ e_n is the spectral
  isometry. X ∈ K₀ ⟺ µ = w dm with w, 1/w ∈ L¹: by his Theorem 2.1 and the proof of Proposition 2.2, X* ⊂ [X′] (Wold regular part),
  so [X*] = [X] forces X = X′ = (F,U) with F^{−1} ∈ H²; conversely an admissible density gives X* ↔ e_n/w and [X*] ↔ closed span
  {e_n/w} = L²(w) (Lemma 6.2). Then Q ∈ Λ(X) ⟺ E_Q(w) = L²_Q(w), as Q1 and V3 say.
- Proposition 2.4 (X ∈ K): for finite Q disjoint from S, S ∪ Q ∈ Λ(X) ⟺ S ∈ Λ(X) (finite modifications). Proposition 2.5 (X ∈ K₀):
  Q ∈ Λ(X) ⇒ Q^c ∈ Λ(X*) (both text extractions print "Q ∈ Λ(X*)" in the hypothesis, apparently a lost asterisk; the proof's
  formula [X*,Q^c] = [X,Q]^⊥ = [(X*)*,(Q^c)^c]^⊥ and all three later uses require this reading). Proposition 2.6 (X ∈ K₀): A_n = {k < n}, B_n = {k > n} ∈ Λ(X) (half-lines). Proposition 2.7 (X ∈ K₀):
  finite Q and Q^c ∈ Λ(X).
- Hence "Urbanik [Ur, Propositions 2.4–2.7] proved the identity for every admissible w when A is a half-line or a finite or cofinite
  set, and showed that it is preserved under finite modifications of A" — **accurate**. "By Theorem 6.3, this gives P(A) for every
  finite union of intervals" — accurate (such a set is finite, cofinite, or a finite modification of a half-line).
**Frank–Klotz [FK]** (Math. Nachr. 244 (2002), no. 1, 64–77; journal data confirmed on the publisher's landing page and arXiv; content
checked in arXiv:math/0106056v1 only — the published numbering was not seen):
- Quote verified verbatim (p. 6): "(3.9) M̃(S^c) ⊆ M(S⁰)^d. However, whether equality really holds or not, seems to be a difficult
  problem, in general. It is related to basis properties of characters. Miamee and Pourahmadi [MiP] discussed this question and gave
  particular answers to it in case q = 1, cf. also [Mi]. In contrast to these careful investigations, in the proofs of [C, Thm. 4.1]
  and of [CMiP, Thm. 1] the equality M̃(S^c) = M(S⁰)^d seems to be used in a rather general situation, but without any explanation
  how to prove it." Their [CMiP] is [CMP] (PAMS 126 (1998) 2333–2340); [C] is R. Cheng, Bull. Austral. Math. Soc. 46 (1992).
- Definition: "S ⊆ G is G-exact if for any q ∈ N and any W ∈ W̃_q(G*) the set identity M̃(G∖S) = M(S)^d holds", W̃_q = positive
  definite matrix-valued W ∈ L¹ with W^{−1} ∈ L¹. Lemma 3.8 (S exact ⟺ G∖S exact), Theorem 3.9 (adding one point), Corollary 3.10
  (finite and cofinite sets), Theorem 3.11 (N = {1,2,…} is ℤ-exact) — all as cited.
- For q = 1 and each admissible w, M̃(ℤ∖S) = M(S)^d reads E_{ℤ∖S}(1/w) = L²_{ℤ∖S}(1/w), which (apply g ↦ g/w and take orthogonal
  complements) is equivalent to E_S(w) = L²_S(w); so "the corresponding identity" is exactly the paper's identity.
- **Accurate**, with two wording precisions: FK's term is "G-exact" ("ℤ-exact" for G = ℤ), not "exact"; and "for all (also
  matrix-valued) weights" should read "for all (also matrix-valued) weights W with W and W^{−1} integrable".
- Attribution (not an inaccuracy): FK state that a univariate version of Theorem 3.11 (the half-line) "was given in [MiP, Lemma 3.6]"
  and point to [Mi, Thm 3.1] for an L^p version. So the half-line case predates Urbanik; I recommend crediting
  Miamee–Pourahmadi 1988 there (cf. the auditor's O4). I did not see [MiP] itself.
- "Frank and Klotz wrote that whether equality holds 'seems to be a difficult problem, in general'" — verbatim, accurate.
  "Theorem 6.4(a) shows that it fails for A = A★ and w = w₁" — accurate.

## P2.5 Verdicts
- **Claim (the p = 2 case of [CMP, Theorem 1] is false; w = w₁; suitable S = shift of A★ minus {0}; both factors positive; identity
  for all S ⟺ HC): VALID.** Quoted statement confirmed against the paper's text (dλ normalized). The trivial shift already works:
  S = A★∖{0} gives a product ≥ 1.0173 (explicit certificate), ≈ 1.1078 numerically.
- **Auditor's V3(c) and Remark `rem:CMP`: correct**; minor wording fixes R1–R2. Minor inaccuracy elsewhere in the audit: the 2007
  Pourahmadi–Inoue–Kasahara identity (2.4) is stated for all p, and the auditor's justification covers only p = 2; typo M(S′) → M(S⁰).
- **Q1 statements on Urbanik 2000 and Frank–Klotz 2002: accurate** (precisions: "ℤ-exact"; weights with W, W^{−1} integrable;
  optionally credit [MiP, Lemma 3.6] for half-lines).
