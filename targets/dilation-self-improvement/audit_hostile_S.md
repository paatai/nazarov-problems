Curated by Paata Ivanisvili

# N104, hostile audit of `targets/dilation-self-improvement/constructor_S.md`

Text: md5 e20eeb8038fa53283797ae41119b6885. Audit of 29 December 2026, 21:08–21:26 PT; repository at 6803ee8d2. Not opened: `n104_blind*`, `blind_statements_S.md`, any other report on this text. No vote on the status.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Theorem 1 | VALID (no gap; small additions C1, C2) |
| Corollary: A_δ has (M), (P), (E) | VALID |
| Lemmas 1, 2, 3, 4 | VALID |
| Step 3, localization | VALID; the theorem of Fradelizi and Guédon is quoted correctly |
| "The hypotheses are needed" | VALID for (1.1), (P), (E); the case of (M) is missing (F2) |
| Theorem 2 (quoted) | quoted correctly, same definition of a core operation |
| Remark on κ-concave measures | VALID WITH FIXES (C5) |
| "It answers the printed remark in the literal sense", "New here", sheet text | wording must be changed (F1, F3) |

There is no fatal error. The objections concern what the theorem means, not whether it is true.

## 2. Step – what I checked – result

| Step | Checked | Result |
|---|---|---|
| Definitions | (M), (P), measurability = Definition 1.2 of `paper/dilation-from-dimension-free`; (E) = its Section 1.3; sheet, Theorem 2(b) and (E) | the same |
| Theorem 2 | paper, Theorem 1.3 = sheet, Theorem 2: A_δ ⊂ A♯, inequality for all log-concave measures in all dimensions, (1.3) false for every n | correct |
| Lemma 1 | P(t) = y+te maps (0,ℓ+ε) into K; ℓ ∈ A₁♭ by (P), ℓ ∈ A₂♭ by (M); (E) in (0,ℓ+ε) at the point ℓ with z' = R; A₃ is Borel and [ℓ,R) ⊂ A₃♭; (0,R)∖A₃ = (0,ℓ)∖P⁻¹(A); R(1−(1−ℓ/R)^δ) → δℓ | correct; the orientation from y to x makes the mirror image of (E) unnecessary |
| Lemma 2 | −nsG ≤ aⁿ at points of differentiability; g' is locally Lipschitz, so the inequality almost everywhere is enough | correct |
| Lemma 3 | direction of monotonicity, mixture, ends of J: Section 4(a) | correct |
| Lemma 4 | closure of D; countably many gaps; z in (ii): Section 4(b) | correct |
| Step 3 | f and Ψ are upper semicontinuous on K₀; μ ∈ P_f; point mass excluded; form of the density; segment inside K; D₀ compact: Section 4(c) | correct |
| Corollary | (P) for P constant on Δ: Δ ⊂ P⁻¹(P(x)) ⊂ P⁻¹(A), so nothing is lost; otherwise proportions are preserved. (E): cases c ≥ x and c < x | correct |
| Source | Zapiski 351, pp. 54–57, read on the first author's home page | remark quoted exactly |

## 3. Issues, with the complete text of each fix

**F1 (to be fixed: claim and credit).** As a statement, Theorem 1 is the last sentence of Theorem 1.4 of `paper/dilation-from-dimension-free` ("Consequently ♭ satisfies … (1.3) in all dimensions"). That final paper adds: "For n ≥ 2 Theorem 1.4 is not a new derivation of (1.3)" and "We do not answer it". Only the proof of the last step is different now. Replace the status paragraph by:
"PROVED (Theorem 1). As a statement this is the last sentence of Theorem 1.4 of `paper/dilation-from-dimension-free`. There (1.3) for A_δ was quoted; here it is proved, by localization as in Fradelizi 2009. By Lemma 1, A ↦ A_δ is the largest operation that satisfies the hypotheses. For A♭ = A_δ Lemma 1 is the definition, and Steps 2 and 3 are a proof of (1.3) that does not use (1.1). Theorem 2 shows that (E) cannot be dropped."
Replace "New here: …" by: "New here: the proof does not quote (1.3); examples show that no hypothesis can be dropped. The implication itself is Theorem 1.4 of `paper/dilation-from-dimension-free`. The summation over the gaps in Lemma 4 is Lemma 4.2 of Bobkov–Nazarov."

**F2 (to be fixed: completeness).** "The hypotheses are needed" says nothing about (M). It is needed as well. Text to add (my own example; it needs a second reader):
"Without (M): for an open convex K ⊂ ℝⁿ and a Borel set A ⊂ K let T(A,K) be the statement that for every line L which meets K, either L∩K ⊂ A or L∩A has empty interior in L. Let A♭ = A♯ (Theorem 2) if T(A,K) holds, and A♭ = A_δ otherwise. The values are universally measurable. As A_δ ⊂ A♭ ⊂ A♯, the dimension-free inequality holds for all log-concave measures. (P): let Ã = K̃∩P⁻¹(A). If T(A,K) holds, so does T(Ã,K̃), because on a line on which P is constant Ã is everything or empty, and on all other lines P is injective; use (P) for ♯. If T(A,K) fails, then P(x) ∈ A_δ and x ∈ Ã_δ ⊂ Ã♭. (E): let x ∈ A♭ and [x,z) ⊂ A. If T(A,K) holds, then A = K, and (y,z') is its own core. If it fails, then x ∈ A_δ, and (E) for A_δ gives [x,z') ⊂ (A∪[z,z'))_δ ⊂ (A∪[z,z'))♭. But (1.3) fails in every dimension: let A ⊂ K = (0,1)ⁿ be a set from Theorem 2 that violates (1.3) for ♯, let N be the set of all points of K with at least one rational coordinate, and A' = A∖N. On every line some coordinate is not constant, so N is dense in L∩K and T(A',K) holds. A line through a point x ∈ A♯∖N lies in no hyperplane {x_i = q} with rational q, so it meets N in a countable set; therefore the condition that defines ♯ is the same at x for A and for A'. Hence |A'♭| ≥ |A♯|, while |A'| = |A|."

**F3 (to be fixed: sheet text).** "In particular (1.1) implies (1.3) for A ↦ A_δ" says nothing for a single operation, for which both inequalities are theorems, and the reader is not told that (1.1) drops out for it. Corrected text:
```latex
\begin{theorem} Let $0<\delta<1$, and let $A\mapsto A^\flat$ be an operation as in Theorem~\ref{t:ext}. Then
$|A|^{1/n}\ge\delta|A^\flat|^{1/n}+(1-\delta)|K|^{1/n}$ for all $n\ge1$, all bounded open convex $K\subset\R^n$ and all
Borel sets $A\subset K$ with $|A^\flat|>0$. Without \textup{(E)} this is false in every dimension (Theorem~\ref{t:sharp}).
\end{theorem}
This follows from Theorem~\ref{t:ext} and (1.3) for $A_\delta$. There is also a proof that does not quote \cite{BN07}:
Theorem~\ref{t:ext} gives the density bound on every segment, and localization \cite{FG04} reduces the rest to a segment
with the density $\ell^{n-1}$, $\ell$ affine, as in \cite{Fra09}. For $A^\flat=A_\delta$ the first step is the definition
of $A_\delta$, and the second one does not use (1.1). So for $A\mapsto A_\delta$ itself and $n\ge2$ this is a proof
of (1.3) by localization and not a passage from (1.1) to (1.3).
```
The status line "Answered in the literal sense: yes" contradicts the present sheet ("no definite yes/no content"; the sentence after Theorem 3; "What remains open") and the final paper (abstract, Sections 1.1 and 1.4). If the panel adopts it, all these places must be changed at the same time, and the line must say "for a class of operations" and "for A_δ itself the proof does not use (1.1)".

**Cosmetic.**
- C1. Step 3, n = 1: Lemma 4 asks for a Borel set D. Add: "take a Borel set D ⊂ A♭ with |D| = |A♭|".
- C2. Step 3, end. Add: "ℓ is affine, nonnegative and not identically 0, so ℓ > 0 on (a,b). Let p ∈ D₀∩[a,b]. As p lies in K, the interior of K₀, and a, b ∈ K₀, the half-open segments [p,a) and [p,b) lie in K. So (a,b) ⊂ K. As ν has no atoms, ν(D₀∩I) = λ₀."
- C3. "(1.3) fails for A♭ = A if 0 < |A| < |K|" (|A♭| > 0 is a hypothesis).
- C4. Lemma 3: "for θ = Y let θ → Y; the integral of w over (η_b,Y) is b−α < ∞". Superadditivity of χ: "χ(v_k) ≤ (v_k/v)χ(v), v = Σv_k", also for infinitely many terms. Lemma 2: for n = 1 the function g is affine.
- C5. Remark on κ-concave measures. Add: "For 0 < κ ≤ ½ put n = 1/κ (a real number) and let K₀ be the support of ν, which is compact. For κ ≤ 0 replace ν first by its normalized restriction to K_R = {x ∈ K: |x| < R}; by (P) with P = id we have A♭∩K_R ⊂ (A∩K_R)♭; then let R → ∞."
- C6. "What this says", item 3: only the change of scale is as in the Brunn–Minkowski case. Add: "The exponent 1/n does not come from Step 1. It comes from the 1/n-concavity of the volume, which is the Brunn–Minkowski inequality, in Step 3."

## 4. The points that decide the validity (own derivation)

**(a) Lemma 3, direction and end points.** Let m = n−1. From G' = −φ^m and g = G^(1/n) we get h'(η) = −n(η/φ(h(η)))^m, so w = n(η/φ)^m and k = 1/w = (φ/η)^m/n. A concave decreasing g has a concave decreasing inverse h; so h' is nonincreasing, w is nondecreasing and k is nonincreasing. The constraints are ∫_{B''∩(η_b,θ)} w ≤ δ∫_{η_b}^θ w, on *initial* intervals, and a nonincreasing function is a mixture of indicators of initial intervals: the directions fit. (For decreasing w the step is false; see the remark after the transfer lemma in `paper/dilation-transport`, Section 4.) At the anchor η_b = g(b) > 0 we have k ≤ (φ(b)/η_b)^m/n < ∞. If φ vanishes at α, then w → ∞ and k → 0 at η = Y, which does no harm; the end β corresponds to η = 0 and is not reached. The second step needs that nη^m is nondecreasing. Equality: φ = 1−r on (0,1), B' = (0,δb): both sides are (1−(1−δb)ⁿ)/n for every real n ≥ 1.

**(b) Lemma 4.** For x in the closure D̄ the hypothesis passes to the limit, so |B∩[x−r,x+r]| ≤ 2δr and no point of D̄ is a density point of B; hence |B∩D̄| = 0. In (ii), a, b ∈ J gives u, v > 0, and s < 1. From s(1−v)−u = v(1−s) > 0 and u < u/s the point z exists in (a,b). On (z,β) the part beyond b has the share v/(v/s) = s, on (α,z) the part before a has the share u/(u/s) = s. The two bounds add up to (u/s+v/s)(1−Φ(s)) = χ(1−s). The convexity of χ follows from Φ'(u) = δ(δ+(1−δ)u^(−1/n))^(n−1), which is decreasing.

**(c) Step 3.** Fradelizi–Guédon, Theorem 2 (original text read): K compact convex, s ∈ [−∞,½], f upper semicontinuous, functional convex and upper semicontinuous; the supremum over P_f is attained at δ_x with f(x) ≥ 0 or at a measure that is s-affine on a segment, with ∫f dν = 0; "s-affine" means that ψ^γ is affine *on the convex support*, γ = s/(1−s). For s = 1/n ≤ ½ this is γ = 1/(n−1), so ψ = ℓ^(n−1) with ℓ > 0 inside the segment. The function ν ↦ ν(G) is lower semicontinuous because G is open in K₀; 1_{D₀} is upper semicontinuous because D₀ is compact. A segment in the boundary of K is impossible, because ν(D₀) = λ₀ > 0 forces a point of D₀ ⊂ K on it (C2). Lemma 1 is applied in K to x ∈ D₀ ⊂ A♭ and y ∈ I ⊂ K, so no compatibility of ♭ with the closed set K₀ is used. Lebesgue measurable values of ♭ would be enough.

## 5. A shorter Step 2 (optional)

For Theorem 1 only affine ℓ is needed, so after a reflection the density ℓ^m is nonincreasing on J. Then Lemma 3 and the point z are superfluous; this is Step 2 of Fradelizi's proof (Electron. J. Probab. 14 (2009), Section 4):
"Let J_k be a component of J∖D̄. If its left end point a lies in D̄, then |B∩(a,y)| ≤ δ(y−a) for y ∈ J_k, and ℓ^m is on J_k a mixture of the functions 1_(a,y); so V(B∩J_k) ≤ δV(J_k) ≤ χ(V(J_k)), because χ is convex, χ(0) = 0 and χ'(0) = Φ'(1) = δ. Otherwise J_k = (α,b) with b ∈ D̄ and |B∩J_k| ≤ δ(b−α). As ℓ^m is nonincreasing, V(B∩J_k) ≤ 1−G(α+δ(b−α)). By Lemma 2, G(δb+(1−δ)α)^(1/n) ≥ δG(b)^(1/n)+1−δ. So V(B∩J_k) ≤ 1−Φ(G(b)) = χ(V(J_k))."

## 6. Numerical attempts to refute (`n104_audit_code/lemma_tests.py`, output in `lemma_tests_out.txt`; not part of a proof)

w is nondecreasing for 400 random concave φ (relative steps ≥ −8·10⁻⁸ on a grid); equality case of Lemma 3 for n = 1, 1.5, 2, 3, 7: deviation 2·10⁻¹⁶. Linear programs for the largest V-mass of a density 0 ≤ β ≤ 1 on a gap, random φ, δ and n ∈ {1, 1.5, 2, 3, 5}: 180 gaps at an end and 165 interior gaps; the maximum never exceeds χ(V(J_k)) (margin ≥ −2·10⁻¹⁵ of the mass of the gap). 109 programs for the first case of Section 5: margin ≥ −5·10⁻⁹ (tolerance of the solver). (E) for A_δ: 5527 random cases, no failure.

## 7. The question of the source; novelty

**(1) The question.** The sentence of the source is an aside about the one operation A ↦ A_δ. The sheet asks for a deduction "in the way the additive Brunn–Minkowski inequality … follows from its multiplicative form … by homogeneity". For n = 1 there is one (already in the final paper). For n ≥ 2 the text does not give one: (1.1) is applied only to intervals, and the exponent 1/n comes from the 1/n-concavity of the volume through localization. Still open for n ≥ 2: a derivation that applies (1.1) or (1.2) to other bodies, sets or measures and does not repeat a known proof of (1.3).

**(2) Novelty and credit.** Statement: Theorem 1.4 of `paper/dilation-from-dimension-free`; Lemma 1: its Section 6.1; Lemma 3 and z: `paper/dilation-transport`, Sections 4 and 5; summation: Bobkov–Nazarov, Lemma 4.2; reduction: Fradelizi 2009. New is only the combination (and F2). A short search on 29 December 2026 found no derivation of (1.3) from (1.1) in the literature.

## 8. For the coordinator (no vote)

Does this answer the printed remark? Under a formal reading yes; for the operation of the source itself and n ≥ 2 no; the text must say which reading it means. *Formal reading:* for all operations with (M), (P), (E) the dimension-free inequality on intervals implies the sharp one in every dimension. This is true, and with F2 no hypothesis can be dropped. But it was on the sheet already (Theorem 3 and the paragraph after it), and it is equivalent to the theorem of Bobkov and Nazarov: for A♭ = A_δ it is (1.3), by the Corollary and the elementary case n = 1 of (1.1); conversely, Lemma 1 gives |A♭| ≤ |A_δ|, so that (1.3) for A_δ is enough. *Strongest objection:* for A_δ, the only operation in the sentence, the single step that uses (1.1) returns the definition of A_δ. Delete (1.1) and Lemma 1, and a complete proof of (1.3) remains, namely Fradelizi's proof by localization. The source proves (1.3) by localization in the same article and still calls the passage from (1.1) unclear; so a proof of this kind cannot be what the sentence asks for. A check of this objection: in Theorem 1 one may replace (1.1) by the much weaker hypothesis |A|/|K| ≥ 1−δt−Ct², t = 1−|A♭|/|K|, for intervals and with any constant C; the proof does not change. *In favour:* the source does not say what "go" means; a class of operations is a natural way to give the question a truth value; and in this frame nothing better is possible, since by Remark 6.5 of the paper every list of properties that gives the sharp inequality for n = 1 (nonempty cores) forces A♭ ⊂ A_δ.

## 9. Not checked

The proof of Theorem 2 (audited earlier), the proof of the localization theorem (only its statement, in the original), the proofs of (1.1) and (1.2), and the English translation of the source.
