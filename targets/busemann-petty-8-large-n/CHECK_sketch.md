Curated by Paata Ivanisvili

# Check of the sketch "Problem 8 for n ≥ n₀" (/tmp/coord/N113_high_dim_sketch.md)

Checked by the constructor of `busemann-petty-8-large-n`, 22 December 2026, 11:34–11:50 PT. Notation of the sketch. "[A]" = `targets/volume-product-global/constructor_A.md`.

**Verdict: no error found. The sketch is a proof, given Lemmas 1–5 and Steps 2–4 of [A].** I recomputed every line of 0–6 and Lemma 5(a),(b) and the positivity argument of Lemma 3 of [A]. I did **not** check Lemmas 1, 2 and 4 of [A].
Three places need more than the sketch says (G1–G3 below); the missing lines are given.

## Line by line

**0. Chain: correct.** V₁(K,M)/|K| = E Gⁿ/E[hG^{n+1}] = 1/E_μe^w, so Minkowski gives |K| ≥ (E_μe^w)ⁿ|M|; |K°|/κ_n = E[(hG)^{−n}Gⁿ] = E Gⁿ·E_μe^{−nw}. The product is (*). It is invariant under dilations of K
(w ↦ w+const), so E_μw = 0 is allowed. The direction of D_M ≤ nb is the one of the proof of Theorem 2 in [A].

**1. Correct.** E e^{n log ρ_M} ≥ e^{nE log ρ_M} = e^{−nḡ−nb} and Blaschke–Santaló for M give E e^{n(g−ḡ)} ≤ e^{nb}. This is the "extra idea" at the border S ~ (log n)²/n²: no sup bound for G is needed.

**2. Correct.** h^{−n}/E Gⁿ = e^{−nw}dμ/dσ, and E|e^{−nw}dμ/dσ−1| ≤ E_μ|e^{−nw}−1|+E|dμ/dσ−1|; both are ≤ C(nb)^{1/2}. Also |K'°|/κ_n = E_μe^{−nw} ∈ [1,e^{nb}].

**3. Correct, and all inequalities go in the needed direction.** |K'°∩B|/κ_n = E min(h_{K'}^{−n},1) ≥ 1−δ₁; (K'°∩B)° = conv(K'∪B); hence |K'∪B| ≤ κ_n/(1−δ₁). |K'| ≥ e^{−nb}κ_n²/|K'°| ≥ e^{−2nb}κ_n.
|K'△B| = 2|K'∪B|−|K'|−|B| ≤ Cδ₁κ_n.

**4. Correct.** r, G, S, b do not change under dilations, and δ² ≤ Cnb is all that Steps 2, 3 of [A] need. For Step 4: in the position of Lemma 1, Cov X ≥ c·Id, so h_K ≥ c; and |K|^{1/n} ≤ C, because the isotropic constant is
≥ c. So K' = sK with s ≥ cn^{−1/2} and h_{K'} ≥ cn^{−1/2}. Then f(t) ≥ f(0)(1−Cn^{3/2}t), and with s = δ^{1/2} the upper bound of Step 4 holds for δ ≤ n^{−N}. (κ_n ≤ κ_{n−1} is used; true for n ≥ 6.)

**5. Correct; the estimate marked "(check)" is true.** See G1.

**6. Correct** with G2 and G3.

## The missing lines

**G1 (step 5, mean over B(u,R)).** Let R ≥ n, a = u/R. Q is 1-homogeneous, so the mean of Q over B(u,R) is R·m(a), m(a) = mean of Q over B(a,1). m is even in a. Its second derivative in the direction u is the mean of ∂²_{uu}Q ≤ ∂²_{uu}h ≤ Δh
over B(ta,1) (|x| and h are convex; measures), which is at most (1+1/R)ⁿ times the mean of Δh over B(0,1+1/R), i.e. at most e·nE h (divergence theorem, ∂_rh = h(x/|x|)). So
 Q(u) ≤ R·[(n/(n+1))·E Q + (e/2)nE h·R^{−2}] ≤ 3εR + 2n·E h/R, and E h ≤ 1/(1−ε).
With R = (n/ε)^{1/2} (≥ n if ε ≤ 1/n): h ≤ 1+C(nε)^{1/2}. Q is subharmonic in all of ℝⁿ: its Laplacian on S is (Δ_S+n−1)h−(1−ε)(n−1) ≥ 0, and a Lipschitz function has no Laplacian mass at the origin (n ≥ 2).
*Citation needed:* the density of the absolutely continuous part of S_K is det(D²h|u^⊥) for almost every u (Alexandrov; Schneider's book, Hug). Then AM–GM, and the singular part of tr D²h is ≥ 0.

**G2 (step 6, |E nψ| ≤ Cη).** "μ is within n^{−3} of σ" is *not* enough: it gives |E nw| ≤ n^{−3}E|nw| ≤ Cn^{−3}η^{1/2}, which is not O(η) when η is tiny (and η must be allowed to be arbitrarily small, since the conclusion is S = 0).
Use the L² bound instead: dμ/dσ−1 has L² norm ≤ C(E(n(g−ḡ))²)^{1/2} ≤ C(η/n)^{1/2}. As E_μw = 0, |E nw| = |E[nw(1−dμ/dσ)]| ≤ (E(nw)²1_{|nw|≤1})^{1/2}·C(η/n)^{1/2}+n^{−3}E|nw|1_{|nw|>1} ≤ Cn^{−1/2}η.

**G3 (steps 5 and 6 use different dilates).** Step 5 is for K₅ with E f = 1, step 6 for K₆ with log h = w−(g−ḡ). Let K₅ = tK₆. By Urysohn, |K₅|/κ_n = E[h₅f] ≥ (1−ε)E h₅ ≥ (1−ε)(|K₅|/κ_n)^{1/n}, so |K₅|/κ_n ≥ 1−2ε; and |K₆|/κ_n ≤ κ_n/|K₆°| ≤ 1+Cη.
So n log t ≥ −4ε−Cη and nψ = n log h₆ ≤ n·n^{−3}+4ε+Cη ≤ 1. (η = n²S → 0 by (6.3) of [A].)

Also in step 6: the upper bound E e^{−nψ} = E_μe^{−nw}·E e^{n(g−ḡ)} ≤ e^{2nb} is exact and needs no estimate of ψ. min((s+t)²,|s+t|) ≤ C(min(s²,|s|)+min(t²,|t|)) is used once.
The last step uses r₂ = 0, i.e. the position (P), and it is the only place where the factor C/n < 1 is needed.

## Remarks for the text
1. In step 6 nothing depends on the size of ε except through h^n ≤ e. So "h_{K} ≤ (1+1/n)·(radius of the ball of the same volume)" is all that is needed from step 5.
2. The end: S = 0 gives A_K constant, hence ρ_K constant (Funk, even functions); Minkowski's uniqueness theorem is not needed.
