Curated by Paata Ivanisvili

# N118, part 2: hostile audit A2 of `constructor_A2.md`

**Audited:** `constructor_A2.md`, md5 `13dedf124fcd7836998ff0d7336de095` (frozen), with `ADDENDUM_A2.md`, md5 `cb6ffe20c234b833ecf2a427cb64d161`. Part 1: `constructor_A.md`, md5 `29ba841028e9985446702696125483c2` (called [A]).
**Also read:** `RULES_AUDIT2.md`, the role text, `paper/busemann-k-intersection-local/main.tex` (md5 `f13bda29499191f064e7698a262c300b`, called [Loc]), the sheet N118 in its present form, `code_A/a2check.py`, and the third-party sources of Section 6. `blind_statements_A2.md` was read because the task names it as part of the audited material; the other `blind_*` files and the audit of part 1 were not opened.
**Possible bias:** the local theorem on which Theorem 2 rests was reconstructed by me from its statement in an earlier task (`targets/busemann-k-intersection-2/blind_reconstruction_A2.md`). For that input this audit is a second look, not an independent one.

## 1. Verdicts

| Claim | Mathematics | Needed change |
|---|---|---|
| Proposition 1 (equality cases without Lieb's theorem) | **VALID** | none |
| Theorem 2 (stability for all symmetric star bodies) | **VALID** | credit for n = 2 (F1) |
| Theorem 3 (polar centroid bodies, −1 < p < 2, all star bodies) | **VALID** | credit for n = 2, for −1 < p < 0 and for the definition (F2) |
| Corollary 4 (Fourier mean bodies) | **VALID** | one reference (F3) |
| Corollary 5 (Radon transform) | **VALID** | the novelty sentence of the addendum (F4) |

No fatal error and no gap in a proof was found. All fixes concern credit and references; their exact text is in Section 7. Theorem 2 and Corollaries 4 and 5 use Theorem 1 of [A]; Proposition 1 and Theorem 3 use steps of its proof (Section 2).

## 2. Exactly what part 2 needs from part 1

| From [A] | Used in |
|---|---|
| (A1) Theorem 1, the inequality, real 0 < k < n/2 | Theorem 2 (only for "quotient ≤ 1"), Corollary 4 (for F ≥ 0, k = p < n/2), Corollary 5 (complex F) |
| (A2) Theorem 1, equality cases | Corollary 5 only. Proposition 1 proves "only if" again; the "if" part is the second paragraph of 4.5 |
| (A3) Lemma A (a), (b) | Proposition 1, Proposition S, Theorem 3 |
| (A4) Lemma B: a.e. convergence of the ray integral, F̂ = A[a_θ]/m_0 | Proposition 1, Step 0 of Proposition S; the same proof in Corollary 4(i) and Theorem 3 |
| (A5) proof of Lemma C: Step 1 (formula for Re B(h,h), strictly positive for h ≠ 0), Step 2 as an identity, the scaling in Step 3, 0 < J[G] < ∞ | (1), Lemma 1; for −2 < k ≤ 0 in Theorem 3 |
| (A6) (5), (6) and 4.4: ∫_S J[a_θ]dθ ≤ ωJ[G] | Proposition 1, Step 0, Theorem 3 |
| (A7) Lemma D and I_{n−k}(I_kK) = K | translation of V_k into vol(I_kK); k > n/2 |

Not needed: Lieb's theorem, Corollaries 4(b) and 5 of [A], the remark in 4.5. I went through (A3)–(A6) line by line, because part 2 uses the proofs and not only the statements; I found no error. This does not replace the audit of part 1.

## 3. The main attack point: from local to global in Theorem 2

*Which topology?* L²(ℝⁿ) for f_i = exp(−π‖x‖²_{K_i}), after volume preserving linear maps T_i. This gives |T_iK_i △ E| → 0. No uniform convergence of ρ_{K_i} is claimed, and it would be false (a ball with a thin long needle).

*Does an almost maximizing sequence converge?* Yes, along subsequences and modulo T_i. The mass of K_i cannot split or escape:
- Step 0: the deficit controls ∫|g_i−G_i|⁴, where G_i is a Gaussian on every ray. The L² norms agree up to 2^{−n/2}δ_i, and ‖G_i‖_{4/3} is bounded, so ‖g_i−G_i‖₂ → 0. Checked: ‖g−G‖² = ‖g‖²−‖G‖²−2⟨g−G,G⟩.
- Step 1: the star-shaped sets V_i (the "bodies" of G_i) are tight after T_i. The key is that σ(y) = (∫f sin²(2πx·y)dx)^{1/2} is subadditive and {σ ≤ 1/2} has measure ≤ 4. All constants recomputed: 1−|c| ≥ (1−c²)/2; 2√2·n·s_0 = 1/2; parallelepiped volume |det| ≤ 4; |c_j| ≤ 2 by Cramer; R_1 = 8√n/t. The set of bad scales b(x) is handled correctly (7/8 > 3/4).
- Step 2: tightness of g_i in frequency gives equicontinuity of f_i. The bound λⁿ ≤ (1−2^{−n})^{−1}(λⁿ−R_1ⁿ) for λ > 2R_1 is right.
- Step 3: tightness of K_i from equicontinuity. (i): c y_0^{n−1}|x|^{−(n−1)} ≤ |Θ| ≤ C|x|^{−n}, hence |x| ≤ C y_0^{−(n−1)}. (ii): the jump e^{−π}−e^{−4π} is right. Θ is compact, so measurable.
- Step 4: the limit satisfies the hypotheses of Lemma 2. In particular ∫f = 2^{n/2}∫f² = 1 and ∫|g| = 2^{n/2}∫|g|² = 1, so f, g ∈ L¹.

*Is d(K) the right distance, and is the local theorem applicable?* Yes. Theorem 4(a) of [Loc] is stated for every origin-symmetric star body with d(K) ≤ δ, d(K) = inf_E|K△E|/|K| over all centred ellipsoids of any volume, for real 0 < k < n/2, with δ, c depending only on n and k. It is the same distance as here, and closeness in this weak sense is all it needs. Its proof covers this case: the perturbation is measured in L^p, p = n/(n−k) < 2, and is split at a threshold. The optimality of the exponent 2 is proved there with a harmonic of degree 4.

*Range of k.* k < n/2 enters through β = (n−2k)/4 > 0 (positive form), κ > k/2 (w > 0) and the convergence of the ray integral. At k = n/2 the quotient is 1 for all K, so the range cannot be larger. For k > n/2 the passage through K = I_{n−k}L was recomputed: vol(L) ≥ e^{c((n−k)/k)d(L)²}vol(I_kB_K). The constant c depends on k and is not uniform; the text does not claim more.

## 4. Line-by-line checks of the other proofs

**Identity (1), Lemma 1.** The identity is correct for J[a] < ∞, which forces |a| ≤ 1 a.e. (E): φ″ ≥ Q|z+th|^{Q−2}|h|² and |z+th| ≥ |h||t−t_0| hold; the minimal quotient is about 0.33 numerically. |a−G_a|⁴ ≤ 2|a−G_a|^{x+1} for 2 ≤ x ≤ 3 holds. The case A[a] = 0 is treated.

**Lemma 2.** Step 1: ζ and u are constant because both functions are continuous at 0. After this step N² may vanish somewhere; Step 2 excludes it correctly (g_1 > 0 everywhere, ∫g_1 = f_1(0) = 1). Step 3: a function of degree 2 that is the second Taylor term is a quadratic form; M′ > 0 because g_1 ∈ L¹.

**Proposition 1.** Equality in (1) of [A] makes all members of (5) equal to ωJ[G], so Lemma 1 applies on a.e. ray. ∫|g| = 1 follows from the equality itself. No equality case of the Hausdorff–Young inequality is used.

**Theorem 3.**
- *k = −p ≤ 0.* What changes against [A] is only that A[a] must be replaced by ∫r^{k−1}(a−G)dr. The three terms of the bracket are nonnegative and sum to a multiple of r^{−(n−k)} because κ > 0. J[G] is finite exactly for k > −2, that is p < 2, and equals π^κω^{−1}Γ(k/2+1)/Γ(n/2+1) > 0.
- *Signs and constants in (4).* −1 < p < 0: C_p = Γ(k)cos(πk/2)(2π)^{−k}C_{n,p} > 0. 0 < p < 2: C_p > 0. p = 0: ψ_ε(s) = −½log(ε²+4π²s²)+C+o(1), and the domination for ε ≤ 1 is right. The regularization e^{−εr} is removed by dominated convergence on both sides; this uses the absolute convergence for a.e. θ, which is proved.
- *Choice of λ.* λ = ρ_{Γ_pK}(θ)/ρ_{Γ_pB} in all three cases (for p = 0 by Frullani's integral −log λ).
- *Symmetrization.* The exponent 1+n/p is positive for p > 0 and negative for −1 < p < 0, and |K_e| ≥ |K|, respectively ≤; both times the product does not decrease. p = 0: convexity of τ log τ. Strictness gives K = −K in the equality case.
- *Equality.* Step 3 of Lemma 2 works with g ∈ L² in place of L¹.

**Corollary 4.** The formula for L_R, the rearrangement of ‖x‖_{L_R}^{−(n−α)} and the limit R → ∞ are right. In the equality case a dilate of L_∞ with volume < 2ⁿ|E| satisfies the strict triangle condition of Burchard's theorem. p = n/2: the transform is an isometry of L²(S) for degree −n/2 (its multipliers have modulus 1), and A_{n,n/2} = 1. (b): the exponents 2/s = 2−p/n and the factor |det T|^{−2+p/n} agree; the passage to general χ ∈ L^s by monotone limits and Fatou's lemma is complete.

**Corollary 5.** (5) holds because x·ν = 1 on {x_1 = ±1} and on {|x′| = 1}; the equator is a null set, so measurability and null sets cause no problem. The powers |x_1|^{−n+k}|x_1|^d = |x_1|^{k−1} and the sign of s are right. For d = 1 one has k < 1 = d, so the double integral converges. The end points are correctly excluded: at k = (d+1)/2 both sides are equal for every g. The constant for k = 1 was compared by hand with Drouot's Theorem 1: after the change from the probability measure on the sphere to dω both are (½|S^{d−1}|^{d+1}|S^d|^{1−d})^{1/(d+1)}.

## 5. Numerical tests (evidence only)

Own programs in `code_audit_A2/`; they do not use the constructor's code.
- `check_ray.py`: identity (1) for complex functions, relative error 10^{−12} to 6·10^{−5} (six pairs (n,k)); Lemma 1 with large slack; (3) for k = 0, −0.5, −1, −1.5, −1.9.
- `check_step0.py`: n = 2, seven bodies, two values of k. Lemma B, ∫|g|^Q ≤ Q^{−n/2}, and the inequality of Step 0 hold; ‖g−G‖₂ grows with the deficit.
- `check_main.py`: Theorem 3 for non-symmetric bodies in dimensions 3, 4, 7 and eight values of p (maximum < 1; centred ellipsoid 1.000000000; shifted ball 0.74–0.91). Corollary 4(a) for unions of squares (ratios 0.31–0.98) and formula (i) by direct integration (six digits). Corollary 4(b) and 5 with the stated constants: quotients < 1, extremizers 0.9994–1.000000, also with a shifted centre and complex functions. Theorem 2 for n = 2 and for zonal bodies in dimensions 3, 5, 8 (five pairs (n,k)): −log(quotient)/d² ≥ 0.079. For the union of a long and a flat ellipsoid the quotient decreases to 2^{(2k−n)/k} < 1, so mass that splits into two different shapes is not almost extremal.
- Three errors of my own first versions (a quadrature rule in x, rounding near r = 0, an angular grid too coarse for very long ellipsoids) were found and corrected. They did not concern the claims.

## 6. Sources checked

| Source | What was checked | Result |
|---|---|---|
| [Loc], Theorem 4(a) with proof | hypotheses, metric, real k | fits (Section 3) |
| Haddad–Ludwig, arXiv:2212.12194v3, Theorem 1, Lemma 10 | range 0 < α < n, exponent, equality cases | fits; Lemma 10 gives the inequality of 3.6(a) for *all* nonnegative functions (F3) |
| Langharst–Manui–Zvavitch, arXiv:2601.20117v3, Theorems 14, 15, G | known range, equality only for p ≥ 1, "we do not know if (19) can hold for any p > 1" | quoted correctly |
| Adamczak–Paouris–Pivovarov–Simanjuntak, arXiv:2211.16263, Theorems 2.2, 2.3 | p ≥ 0, and −1 < p < 0 with n/\|p\| ∈ ℕ; no equality cases | quoted correctly |
| Lutwak–Zhang 1997, Theorem B | p ≥ 1, star bodies, equality cases | quoted correctly |
| Rubin, arXiv:2208.09080, Theorem 6.1 and p. 3 | exponents, one-sided operators, two-sided ones "left to the reader", no constants | addendum correct |
| Drouot, arXiv:1205.3251, Theorems 1, 2; Christ, arXiv:1106.0719, Theorem 1.2 | hyperplane case for all f; constant; complex extremizers | quoted correctly |
| Lutwak–Yang–Zhang (L_p affine inequalities 2000; moment-entropy 2004, as quoted in arXiv:2503.00451) | only p ≥ 1 | no overlap with p < 1 |
| Milman–Yehudayoff, arXiv:2005.04769 (abstract and introduction) | projections, not Γ_p with p < 1 | no overlap |
| Dou–Zhu, arXiv:1309.1974, Theorem 1.2 | reversed HLS on Sᴺ, N ≥ 1, equality cases | covers n = 2, p > 0 (F2) |
| Carlen, arXiv:1609.00936, Theorem 1.1; Chen–Frank–Weth, arXiv:1205.5666, Theorem 1 | stability of the HLS inequality in L^p, all dimensions | covers Theorem 2 for n = 2 (F1) |

*Not opened:* Lieb 1983, Carlen–Loss 1992 and Beckner 1993 (logarithmic inequality), Burchard 1996, Oberlin–Stein 1982, Haberl–Ludwig 2006 (definition seen in a later paper). What is used from them is standard; the citation for n = 2, p = 0 in F2 should be checked in the source before it goes into a paper.

*n = 2 in detail.* For even f on S¹ write f(θ) = φ(2θ). For 0 < k < 1, T_kf is a positive multiple of ∫_Sf(u)|u·θ|^{−k}du, and |u·θ| = ½|e^{2iα}+e^{2iβ}|. So T_k is, up to a rotation, the HLS operator I on S¹ with kernel |ζ−η|^{−k}. As I is positive, ‖Iφ‖_q² ≤ C⟨φ,Iφ⟩, and Carlen's inequality gives R(f)² ≤ 1−κ dist(f)². With d(K) ≤ C dist(f_K) this is Theorem 2 for n = 2.

## 7. Required fixes (credit and references only)

**F1. Section 4, bullet "Theorem 2".** Add before the last sentence: "For n = 2 the theorem follows from known results. By θ ↦ 2θ the inequality is Lieb's inequality on the circle, and the quadratic remainder term is Carlen's stability theorem for the Hardy–Littlewood–Sobolev inequality (Ann. Fac. Sci. Toulouse Math. 26 (2017), 319–350, Theorem 1.1), which rests on Chen, Frank and Weth (Indiana Univ. Math. J. 62 (2013), 1381–1397)." The statement "new" then refers to n ≥ 3, k ≠ 1.

**F2. Section 4, bullet "Theorem 3".** Add: "For −1 < p < 0 and symmetric K the theorem is Corollary 4(a) of [A] with k = −p. For n = 2 and symmetric K the inequality and its equality cases are the Hardy–Littlewood–Sobolev inequality on the circle: Lieb 1983 for p < 0, the logarithmic form for p = 0 (Carlen and Loss, Geom. Funct. Anal. 2 (1992), 90–104; Beckner 1993), the reversed form for p > 0 (Dou and Zhu, Int. Math. Res. Not. IMRN 2015, 9696–9726, Theorem 1.2). The bodies Γ_pK for −1 < p < 1 were introduced by Yaskin and Yaskina (Indiana Univ. Math. J. 55 (2006), 1175–1194); for −1 < p < 0 they are, up to a factor, the L_{|p|}-intersection bodies of Haberl and Ludwig (Int. Math. Res. Not. 2006, Art. ID 10548)." So "the equality cases for p < 1" are new for n ≥ 3.

**F3. Section 3.6(a).** Replace "(Haddad and Ludwig for convex bodies; same proof)" by "(the inequality is Lemma 10 of Haddad and Ludwig, arXiv:2212.12194v3, for all nonnegative functions; we repeat the proof, because we need the equality cases for sets)".

**F4. Addendum, item 1.** Replace "So only the best constant for k different from 1 and the equality cases remain as new claims" by: "So the new claims are, for d ≥ 2 and k ≠ 1, the best constant and the equality cases. For d = 1 both are Lieb's; for k = 1 both are Christ's; and for 0 < k < 1 with integer (d+1)/k the best constant (without the equality cases) follows from Theorem 2.3 of Adamczak, Paouris, Pivovarov and Simanjuntak by the central projection of 3.7, because the kernel |s−y·ω|^{−k} is positive."

**F5. Section 6.** The item numbers (2), (5), (9), (10) refer to an older version of the sheet. In the present sheet the remainder term is item (1), the inequality for several bodies item (2), the iteration item (4).

Optional: say after Theorem 2 that c(n,k) is not uniform in k (it must tend to 0 as k → n/2).

## 8. Novelty

Searches on 22 December 2026 (arXiv, web, Crossref): stability of Busemann's inequality, L_p polar centroid bodies with p < 1, L_p-intersection bodies, sharp constants for fractional Radon transforms, Fourier mean bodies. New as far as I can tell:
- Theorem 2 for n ≥ 3, k ≠ 1 (before: near ellipsoids, and for k near n/m, both from this project).
- Theorem 3: the inequality for −1 < p < 0 with n/|p| ∉ ℕ, n ≥ 3 (n not a power of 2 or K not symmetric), and the equality cases for p < 1, n ≥ 3. This answers the question in arXiv:2601.20117v3 after Theorem 14, for all p > −1.
- Corollary 4: against the literature, (a) except for convex E with p ≤ 1 and integer n/p, and (b) (for p = n/2 both are Haddad–Ludwig with Plancherel's formula); against the earlier paper of this project, the exponents with non-integer n/p.
- Corollary 5: as in F4.
- Proposition 1 is a remark on method; I found no source.

## 9. Wording that I would accept on the sheet

Replace item (1) of "Not contained in the theorem" and add three items:

```latex
\item[(1)] \emph{A remainder term for all bodies.} For real $0<k<n/2$ let $V_k(K)=\frac1n\int_S|\widehat{F_K}|^{n/k}d\theta$. There is $c>0$, depending only on $n$ and $k$, such that
$V_k(K)\le e^{-c\,d(K)^2}V_k(B_K)$ for every origin-symmetric star body $K\subset\R^n$. So $\vol(I_kK)\le e^{-c\,d(K)^2}\vol(I_kB_K)$ if $k$ is an integer and $I_kK$ exists; for integers
$n/2<k\le n-1$ one has $\vol(I_kK)\ge e^{c\,d(I_kK)^2}\vol(I_kB_K)$. The exponent $2$ is optimal. This was known for $k=1$ \cite[Theorem~2]{Dro15} and for $n=2$ \cite[Theorem~1.1]{Car17}, \cite{CFW13}.
\item[(5)] \emph{Polar centroid bodies.} Let $n\ge2$ and $-1<p<2$, let $K\subset\R^n$ be a star body about the origin, not necessarily symmetric, and let $\Gamma_p^\circ K$ be the set with the radial function
$\bigl(\vol(K)^{-1}\int_K|x\cdot\theta|^p\,dx\bigr)^{-1/p}$, for $p=0$ $\exp\bigl(-\vol(K)^{-1}\int_K\log|x\cdot\theta|\,dx\bigr)$. Then $\vol(K)\vol(\Gamma_p^\circ K)$ is largest for centred ellipsoids and only for them.
Known: $p\ge1$ \cite[Theorem~B]{LZ97}; the inequality for $0\le p<1$, and for $-1<p<0$ with integer $n/|p|$ \cite[Theorems~2.2, 2.3]{APPS24}; $n=2$ and symmetric $K$ (inequalities on the circle, \cite{Lie83,CL92,DZ15}). For $p<0$ and symmetric $K$ this is (d).
\item[(6)] \emph{Fourier mean bodies.} Let $n\ge2$ and $0<p\le n/2$. Among all measurable $E\subset\R^n$ of given finite volume, $\int_S\bigl(\int_0^\infty r^{p-1}|\widehat{\mathbf 1_E}(r\theta)|^2dr\bigr)^{n/p}d\theta$ is largest for ellipsoids,
with any centre, and only for them. For convex $E$, $p\le1$ and integer $n/p$ this is \cite[Theorem~15]{LMZ26}. The proof combines the theorem above with the inequality of Haddad and Ludwig \cite{HL25}.
\item[(7)] \emph{Radon transform.} Let $d\ge2$, $0<k<\frac{d+1}2$, $P=\frac{d+1}{d+1-k}$, $Q=\frac{d+1}k$, and let $R_1$ be the Radon transform on $\R^d$. The bound $\||\partial_s|^{k-1}R_1g\|_{L^Q(S^{d-1}\times\R)}\le C\|g\|_{L^P(\R^d)}$ (Oberlin and Stein for $k=1$;
Rubin \cite[Theorem~6.1]{Rub23} for the one-sided operators with all these $k$) holds with the constant that gives equality for $g(y)=(1+|y|^2)^{-(d+1-k)/2}$, and equality holds only for $g(y)=c\,\langle M(1,y),(1,y)\rangle^{-(d+1-k)/2}$, $M$ positive definite. For $k=1$ this is Christ's theorem.
```

In "Methods and credit" add: "The equality cases of the theorem can also be obtained from the sharp Hausdorff–Young inequality alone, without Lieb's theorem. (1) is proved by compactness modulo linear maps from the deficit in the proof of the theorem, and near the ellipsoids by the local theorem of the second paper." New bibliography keys: Car17, CFW13, CL92, DZ15 (data in F1, F2). The label "verified" needs the blind reconstruction as well.

## 10. Time line (22 December 2026, Pacific time)

08:35 start; checksums. 08:40–08:58 first reading of all proofs, sources, first tests. 09:10 first version (verdict table). 09:15 full report. 09:15–09:20 test of Theorem 2 in dimensions 3, 5, 8; three phrases made more exact; final reading. FINAL.
