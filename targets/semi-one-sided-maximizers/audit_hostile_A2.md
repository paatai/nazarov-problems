Curated by Paata Ivanisvili

# Hostile audit A2 of `constructor_A2.md` (N134; an inequality for the minimum of |v| on the support; one-element sets K)

Audited file: `targets/semi-one-sided-maximizers/constructor_A2.md`, md5 `1f855cd8f7175a50efd41a9535328387` (frozen 12:31 PT, `READY_A2.txt`).
Rules: `/tmp/work/RULES_AUDIT2.md`. Started 12:16 PT on drafts of the file, first version 12:30 PT, final version 12:35 PT, 22 December 2026. No `blind_*` file of part A2 was opened. Own code and outputs: `code_audit_A2/`. Notation as in the file; "[S5]" is `targets/semi-one-sided-5`.

## 1. Verdicts

| claim | verdict |
|---|---|
| Proposition 6(a), the implication (S-min) for K ⇒ Conjecture X for K | **VALID as an implication, but its hypothesis "for every measure" is FALSE for K = {2,3}**, and also for {2,5}, {4,5}, {2,3,4} (Section 2). With the maximizers only it is item (9)(d) of the sheet |
| Proposition 6(b) | **VALID**; it is Corollary 3(iii) of the first report in other words. Its hypothesis is not refuted |
| Proposition 7 (one-element K, the inequality (m_k)) | **VALID**; (m_k) is open for k ≥ 3, and not refuted |
| Remark 8 | **VALID** (exact check) |
| Proposition 9 (identity; one atom) | **VALID** (identity checked exactly for k ≤ 24). The consequence for one atom is known in this project; the identity is new here |
| Remark 10 (a), (b) | **VALID**; I had found (b) independently on a draft that did not contain it |
| Section 4, last item (maximizers for K = {k}) | correct |
| "Numerically (S-min) survived all searches" (status, Section 3) | true for the searches of the file (mass ≤ 24), but misleading: (S-min) is false |

No error in a proof. Conjecture X and N134 are not affected.

## 2. (S-min) is false for general measures

**Counterexample** (`smin_false.py`, ball arithmetic, 400 bits; confirmed by a separate computation with 60 digits). K = {2,3}, two atoms of equal mass M/2 at 1 and e^{2πix}. By reflection |v| has the same value at both atoms, so the minimum is the average.

- M = 403.4, x = 0.5155: |v|² = 288 708 425.6 at both atoms, Ψ_2(‖v‖²) ≤ 287 134 926.1, quotient 1.00548.
- M = 150, x = 0.52505: quotient 1.0020.

The first example is not mine: it is in `targets/semi-one-sided-5/blind_reconstruction_A.md`, Section 8.1. In this family (S-min) fails for K = {2,3} from a mass between 110 and 120 on; the largest quotient found is 1.0058. It also fails for K = {2,3,4} (from about 126) and for {2,5} and {4,5} (masses above about 3000) (`two_atoms_fine.cpp`, quadruple precision). The window is narrow: for M = 400, x = 0.5159 the quotient is 0.98. So a coarse grid or a short hill climb does not see it; my own first scan missed it. In the certified examples cost² is far below D² (2.8·10⁸ against 1.06·10¹¹).

*Reason.* As in the counterexamples to (S): at x ≈ ½ and |x−½| ~ M^{−1/2} a low coefficient of δ_μ is small, and the cost makes a step.

**Consequence.** For |K| ≥ 2 the inequality can in general only be used for maximizers. Then it is the condition max|v|² ≤ Ψ_n(‖v‖²) for maximizers, which is on the sheet, item (9)(d), and in the record of [S5] (audit A, Proposition 4′; blind reconstruction A, Proposition 8). What is new in Proposition 6(a) is the case of one-element sets K, where (S-min) for all measures is not refuted.

## 3. The proofs (own derivations)

**Proposition 6(a).** c = e^{−2M}m_K, c′(M+) = 2(V_K^+(M)²−c(M)) by Theorem 1. A maximizer with V = V_K^+ has |v| = V on its support, so the minimum in (S-min) is V². Γ is C¹ on (1,∞), and c > 1 on (a,M_1]; so Γ∘c has the right derivative Γ′(c)c′(M+) ≤ 1, and a continuous function with right derivatives ≤ 1 increases by at most the length of the interval. At a, Γ(c) → 0. Correct; no differentiability of c is needed.
**(b)** At maximizers min_{supp μ}|v|² = V² = U‖v‖². Correct.
**Proposition 7.** C_k = conj(δ̂(k))+g with ĝ(0) = 0, so x = (G−δ̂(k)g)/(G+|δ̂(k)|²), ‖x‖² = G/(G+|δ̂(k)|²) and v = 1−(δ̂(k)/G)g; |g| = |p_k| on 𝕋. The triangle inequality is used in the right direction, and Ψ_1(1+a²) = (1+a)². Correct. As only maximizers matter, (m_k) is needed only for them.
**Remark 8.** k = 2: |p_2|²−G = −4Re(μ̂(1)ζ), with the integral −4|μ̂(1)|². k = 3: G = 97, |p_3(±1)|² = 81±56√2, average 299/3. Correct (symbolic check).
**Proposition 9.** nb_n = −xT_{n−1} from the generating function; D_{k+1}−D_k = −2b_kA_{k−1} = (2x/k)T_{k−1}A_{k−1}; 2T_nA_n = A_n²+T_n²−T_{n−1}², because A_n = T_n−T_{n−1}; summation by parts. Correct. *Coefficient bound:* y′ = −2Mζ̄^kp^{(t)}(ζ), |p^{(t)}(ζ)|² ≤ G(t) and G′ ≥ 0 give (|y|/G^{1/2})′ ≤ 2M where y ≠ 0; the last zero of y exists because y(0) = 0. Correct.
**Remark 10.** (∗): ∂_εp_ε is the part of −2(Σν̂(q)z^q)p_k below k, so ∂_ε‖p_ε‖² = −4ReΣν̂(q)conj(r_q) = 2(ν(𝕋)G−∫|p_k|²dν). (a) G(1) ≥ |δ̂(0)|² = 1. (b) dilation. Correct; numerically (a) 10^{−27}, (b) 10^{−41}.
**Section 4, last item.** The coefficient of V²−|v|² at z^k is −v̂(k)·conj(v̂(0)) = δ̂(k)/G; Fejér–Riesz and Σ|h_j|² ≥ 2|h_0h_k|. Correct.

## 4. Attempts to refute (m_k)

No violation: two atoms of equal mass, 3 ≤ k ≤ 12, M ≤ 7943, fine grid with local refinement in quadruple precision (this method finds the violations of Section 2); 12 233 max–min climbs with up to 6 atoms, k ≤ 14, masses up to 600 (`mk_climb.cpp`); the measures with about k atoms that refute (Z′) (k = 300, 600: the smallest quotient over the atoms is 0.52 to 0.69), and 11792 other measures of that family with k ≤ 300 (`mk_many_atoms.py`). The supremum 1 is approached for small mass, for measures with μ̂(1) = … = μ̂(k−1) = 0, and for periodic measures of large mass.
*Remark.* Remark 10(b) says that at least one atom ζ satisfies |D|(|p_k|²)(ζ) ≤ 0. This is (m_k) with the weight 1/(2sin²(s/2)) in the mean over the points ζe^{is} instead of the weight 1.

## 5. Required fixes

- **H1.** (S-min) for every measure is false for K = {2,3}: correct the title, the status paragraph, Section 3 and the first item of Section 4 (also `READY_A2.txt`). Keep Proposition 6(a) for maximizers, or for one-element K.
- **H2 (credit).** (m_k) for one atom and Conjecture X for one atom and K = {k} are proved in [S5]: blind reconstruction A, 8.3(b)(iii), and audit A2, Proposition C (sheet, item (9)(e)). New is the identity.
- **H3.** Section 3: 10 of the "96 maximizers of the survey" are not maximizers (`ERRATA_A.md`, F4).
- **H4 (credit).** The condition for maximizers in Proposition 6(a) is in [S5] and on the sheet, item (9)(d).

## 6. Novelty

Proposition 7 with (m_k): new as far as I can tell; elementary; a sufficient condition for the sharp inequality |a_k|² ≤ 4log²(1/|a_0|)Σ_{i<k}|a_i|² for zero-free functions bounded by 1. Proposition 9: the identity was not found in one web search; elementary. Proposition 6: known in this project apart from the formulation with the minimum. Remark 10(b): new here, simple.

## 7. Accepted wording for the sheet (addition to item (11))

```latex
(d) \emph{Sets with one element.} Let $k\ge1$ and $p=\sum_{i<k}\hat\delta_\mu(i)z^i$. If for every finite positive measure $\mu\ne0$ there is a point $\zeta$ in the support of $\mu$ with
$|p(\zeta)|^2\le\|p\|_2^2$, then the conjecture in (9)(b) holds for $K=\{k\}$. This condition is satisfied for $k\le2$, and for all $k$ by the point masses. For $k\ge3$ it is open. For sets $K$ with more
elements the corresponding inequality $\min|v_{\mu,K}|^2\le\Psi_{|K|}(\|v_{\mu,K}\|_2^2)$ on the support ($\Psi_n$ as in (9)(d)) is false for some measures, for instance if $K=\{2,3\}$.
```

The status of N134 does not change (partial).
