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
does not depend on the normalization: for the same w₁ the normalized product equals 1 for S = ∅ and for half-lines (§3.4) but exceeds
1 for S★ = A★∖{0}, so no rescaling can repair the identity.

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
(1, 9 constrained combinations of e^{i(2j+1)t}Φ and e^{−i(2j+2)t}Φ̄, 16 monomials) gives σ₂(w₁,S★) ≥ 1.05250942; with the truncation
upper bound (extrapolated limit ≈ 1.0525094) this pins **σ₂(w₁,S★) ≈ 1.052509, Π(S★) ≈ 1.10778**.

## 4. Where the proof in [CMP] breaks (p = 2)
w^{−s} = w and L^p(w^s) = L²(1/w). Their first two steps are correct: σ₂(w,S)^{−1} = norm of h ↦ ∫h dλ on
Y = {φw : φ ∈ H(S∪{0})} ⊂ L²(1/w), = dist_{L²(1/w)}(1, Y^⊥) (Hahn–Banach), and Y^⊥ = {f ∈ L²(1/w): ∫fφ dλ = 0 ∀φ ∈ H(S∪{0})}, a
full spectral subspace L²_{−S^c}(1/w) (bilinear pairing; the sign is immaterial since σ₂(v,B) = σ₂(v,−B) for real v). The false step
is "Y^⊥ is spanned by H(S^c)", i.e. E_{−S^c}(1/w) = L²_{−S^c}(1/w). That is exactly an instance of hereditary completeness; without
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
