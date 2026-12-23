Curated by Paata Ivanisvili

# Paper audit 2 of `paper/skeleton-topology`, version 3 (problem N068)

**Verdict: ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 7. (First version of this report, 22 December 2026, 02:33 PT; the verdict will not change.)

- Audited file: `main.tex`, md5 `1e87f2c32cccc4dfd86e42ea29f9a6e8`, 1606 lines, 44 pages (`main.pdf` md5 `18b55b669d3b7f746ea98f3b1d2bd04a`). A fresh compilation (four runs) gives 44 pages, no warnings, no undefined references, no overfull or underfull boxes, and the same text as `main.pdf`.
- All fixes: `code_audit2_v3/fixes.diff`, md5 `f7a5c19b7c6da05f8b0d6405e9984e19`. Tested with `patch -p1` on a copy: 44 pages, no warnings.
- **Condition for publication, not a fix of the text.** The paper cites [Iva3] (`paper/sphere-skeletons`) for a theorem that version 2.1 of that paper does not contain. See Section 5. If the new version of [Iva3] is late, apply `code_audit2_v3/without_iva3.diff` (after or before `fixes.diff`; tested).

## 1. Statements that only one person had checked

I read each proof line by line and derived every formula again.

| Statement | Verdict | Points checked |
|---|---|---|
| Remark 2.3 (sums of squared moduli; hyperbolic plane; minimal disks) | **Proof complete and correct**, one word to add (fix 3) | The identity needs only (2.6), which is linear in the density; 1/(1−x)² = Σ(k+1)x^k gives Φ_k = 2ψ^{k+1}/√(k+1); for a conformal X = Re F the metric is ½Σ\|F_k′\|²; positivity because all b^{(k)} = 0 would give p = 0. Formula (i) also tested by quadrature |
| Proposition 2.5(b) (density (1+κ\|ζ\|²)^{−2}) | **Proof complete and correct** | m = π/(1+κ); u′ = −r/(1+κr²); normal derivatives −m/π and +m/π; the factorisation (1−t)(2−(κ−1)t); the zero 2/(κ−1) < 1 exactly for κ > 3 |
| Proposition 2.5(c) (caps) | **Proof complete and correct** | w = √κ ζ; metric 4κ(1+κ\|ζ\|²)^{−2}\|dζ\|²; area 4πκ/(1+κ) > 3π exactly for κ > 3 |
| Remark 2.6 (the constant ½ is best possible) | **Proof complete and correct** | ψ convex; h′/ψ′ = 1−εw; c_m/c_{m−1} = 1−ε/(m−1); c_m ≤ m^{−ε}; the two sums 3ε²(1+1/(2ε)) and 2(1−r)²Σm c_m² r^{2m−2} → 0; order of the limits β → 1 after r → 1 is correct (r depends on β) |
| Section 4.2, proof of Theorem 1.6(b) | **Proof complete and correct** | σ_*∪{m} is open and closed in K∖{s}; a path in K∩Q can leave Q only through s, because K∩J = {s}; Q unbounded is impossible; B(b) is open and closed in the complement of the arc |
| Lemma 5.6 | **Proof complete and correct** | covariance computed again; convergence of the joint law; second moment argument; the case P(sup = ε) > 0 |
| Remark 5.7 (multiply connected domains) | **Correct; one point not mentioned** (fix 4) | s ∈ D_0; the circle lies in B∪{s}; the complement of D has components on both sides of the circle. The text does not say why D is connected |
| Remark 5.8 (a bulb with exactly one zero; computer-assisted) | **Proof complete and correct** | see Section 2 |
| Section 11 (Theorem 1.13) | **Proof complete and correct** (fix 6 simplifies one sentence) | see Section 3 |

## 2. Remark 5.8

- *Formulas.* The two boundary identities, the formula for Q, and the step from Q′(θ_0) < −2\|Φ′\|² to a nondegenerate loop saddle are correct. The identities also hold exactly at rational points of the circle for the data of the file (`check_onezero_interval.py`).
- *Certificate.* `code/cert_bulb.py` runs (2.5 s of processor time), ends with "RESULT: CERTIFIED", and gives the shipped output. I read the program: the reduction to a polynomial of degree 85, the Sturm sequence, the enclosures and the two periods in the test of ψ are right.
- *Second verification, other programs and other methods.* (a) `check_onezero_interval.py` (interval arithmetic, no polynomial): Q > 0 on (0,θ_0) and Q < 0 on (θ_0,2π), θ_0 = 3.1415887268…, and Q′(θ_0)+2\|Φ′\|² ∈ [−0.0020728, −0.0020712]. (b) `check_onezero_injective.py`: Φ is one-to-one on the closed disk by a test of all pairs of boundary arcs, without Kaplan's criterion.
- *Kaplan's criterion* is applied correctly: the minimum principle gives the bound on all circles r ≤ 1, and continuity on r < 1+ε. Runge's theorem and Lemma 5.2 are used only near the closed bulb.

## 3. The main theorems

**Theorem 1.5.** (a) Lemma 2.1 (the normal derivative of E is 1, that of log\|ζ−s_0\| is ½, the small arc at s_0 gives −πη(s_0)), existence, uniqueness and (2.4): correct. (b) (2.6), the two integrals, the summation by parts with the term (N+½)\|b_{N+1}\|² → 0, and the transfer to an arbitrary point: correct. I tested the identity for 200 random polynomials, sinks and base points (relative error 3·10^{−14}).

**Proposition 2.4.** Steps 1–4 are correct; nothing is used about ∂D at the sink. Fix 2 is a matter of one word: the points (x,γ_i(x)) need not lie in supp g_i.

**Theorem 1.6.** (a) The bulb satisfies the hypotheses of Proposition 2.4, also at the saddle. (b) See Section 1. The consequence for configurations (Section 6) is correct; the configuration of Figure 1(c) is admissible.

**Theorem 1.7.** Lemmas 5.1–5.3 are correct. Proposition 5.4: the circle is invariant, the formula for u, the bound for κ_n (N/R ≥ √n), u″(0) = −¼+κ_n−8Rρ, and the signs of the second derivatives are right. Proposition 5.5: ∂_xP, ∂_yP, ℓ, k, (5.1), the order of the choices r, θ, δ, and the description of 𝒪 are right. Part (c) follows from Lemma 5.6.

**Theorem 1.13.** The normal form; G ∈ C^{1,1}, κ ≥ ½ off the disks, and (c), (d) of Lemma 11.1; Kato's inequality in Lemma 11.2; in Lemma 11.3(a) the points t_0 < t < t_0+2η, η < \|y\| < 2η lie outside O also at the mouth of a disk, because t²+y² > ρ² there; the barrier in (b) works because π²/16 > ¼. Proposition 11.4: the constants in the last step before D(v,ρ) do not depend on ς, so ς can be chosen before η; the rotation at m_v is read on the circle of radius ρ/2. Section 11.5: the weak limit, the scaling and the choice of j(N) are right, and Δ ⊂ H(𝓕).

**Unchanged text.** Sections 3, 7 and 8 are identical to version 2; in Sections 9 and 10 only numbers and a few sentences changed. All cross-references in them are right (checked against the label file), also in the comments of the programs, which differ from version 2 only in these numbers.

## 4. Abstract, introduction, credit

- Every sentence of the abstract is covered by a theorem, a proposition or a remark with proof. No claim goes beyond them. The reading of Question 12.5 (patches) is stated, and the opposite answer for finite subgraphs is stated at the same place.
- Quotation of Question 12.5 and of the phrase from the survey: verbatim (checked in arXiv:math/0510654v3 and arXiv:1003.4237).
- [Iva1]: all 20 numbers that are cited agree with version 1.1. [AGM01, Proposition 2]: read, quoted correctly. [Li26], [DJYZ26]: abstracts and main theorems read; the description, with the two additional conditions on the sphere, is right. Bibliographic data of the new references: correct. [Kap52], [Pom92] and [JJT91] were not accessible in full; the statements used are the standard ones.
- Two searches for earlier forms of Theorem 1.5 (Neumann function with pole on the boundary, narrow escape problem): nothing found. "As far as we can tell" is the right wording.

## 5. References to `paper/sphere-skeletons` ([Iva3])

The two passages (last sentence before Section 1.5; Section 12(4)) state: no critical point for simply connected domains of area at most 2π; for N ≥ 2 no vertex of degree one for configurations without degenerate critical points and without saddle connections; no isthmus for N = 3. This agrees with claims 2, 3 and 4 of `targets/skeleton-sphere-pendant/AUDIT.md` (verified twice). The deduction in Section 12(4) (basins of area 4π/N ≤ 2π, a bulb without points lies in the closure of one basin) is right. Version 2.1 of [Iva3], the present one, contains none of this. So the new version of [Iva3] must appear before this paper or together with it.

## 6. Issues, with exact old and new text (all MINOR)

**1.** Section 1.8. The density κ vanishes in the disks around the vertices and jumps at their boundary (Lemma 11.1(b)), so it is not smooth.

Old:
```latex
zeros that are distributed with a smooth density for which the averaged potential
```
New:
```latex
zeros that are distributed with a bounded density for which the averaged potential
```

**2.** Proof of Proposition 2.4, Step 1. The estimate compares ∇V at (x,γ_i(x)+τ) ∈ supp g_i with ∇V at (x,γ_i(x)), which need not lie in supp g_i.

Old:
```latex
and $\nabla V$ is uniformly continuous on the compact set $\overline D\cap\supp g_i$.
```
New:
```latex
and $\nabla V$ is uniformly continuous on a compact neighbourhood of $\overline D\cap\supp g_i$ in $\overline D\setminus\{a_0\}$.
```

**3.** Remark 2.3. For countably many Φ_k the exchange of sum and integral needs a word.

Old:
```latex
By linearity, \eqref{eq:identity} holds with the sum over $k$ of the corresponding sums on the right,
```
New:
```latex
Formula \eqref{eq:grad0} is linear in the density, and the integral converges absolutely; so \eqref{eq:identity} holds with the sum over $k$ of the corresponding sums on the right,
```

**4.** Remark 5.7. The remark speaks of a multiply connected domain; the reader has to see that D is connected.

Old:
```latex
and let $D=D_0\setminus\overline\gamma$. In $D$ we have
```
New:
```latex
and let $D=D_0\setminus\overline\gamma$. The set $B\setminus\overline\gamma$ is connected, because the gradient curves of its points lead to a small disk around $R$, which $\gamma$ meets in one arc that ends at $R$; as $D$ lies between $B\setminus\overline\gamma$ and its closure, $D$ is a domain. In $D$ we have
```

**5.** Section 6. Lemma 6.2 is used nowhere in version 3. One sentence shows what it is for.

Old:
```latex
For the last statement, note that an isthmus $e_s$ is an edge of the patch of $\{a_1(s)\}$.
\end{proof}
```
New:
```latex
For the last statement, note that an isthmus $e_s$ is an edge of the patch of $\{a_1(s)\}$.
\end{proof}

So, by Theorem~\ref{thm:isthmus}, patches with a cut edge occur with positive probability.
```

**6.** Section 11.5. The assumption is always satisfied, because ν has a bounded density off the closure of O.

Old:
```latex
Changing the disks slightly we may assume that $\nu(\partial\Delta)=0$.
```
New:
```latex
Off $\overline O$ the measure $\nu$ has a bounded density, so $\nu(\partial\Delta)=0$.
```

**7.** Section 12(1). The claim does not follow from Theorem 1.6 alone. (The part of K in the closed bulb, with s as a vertex, is connected and has two faces, so it has as many edges as vertices; s has degree one and all other vertices have degree at least two.)

Old:
```latex
and by Theorem~\ref{thm:degree} the part of $K$ in such a bulb is a cycle around the zero and a path from it to the saddle;
```
New:
```latex
and by Theorem~\ref{thm:degree} and Euler's formula the part of $K$ in such a bulb is a cycle around the zero and a path from it to the saddle;
```

*Noted, no change needed.* The letter Φ denotes the set of marked faces in Sections 1.2 and 6 and a conformal map in Sections 1.4, 2 and 5; κ has several meanings. The context is always clear.

## 7. Files in `code_audit2_v3/`

`fixes.diff`; `without_iva3.diff` (fallback, Section 5); `check_onezero_interval.py`, `check_onezero_injective.py`, `check_sink.py` with `.out` files (one process each; the first two are rigorous up to the rounding remarks in their headers, the third is evidence only).
