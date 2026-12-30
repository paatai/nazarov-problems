Curated by Paata Ivanisvili

# Hostile paper audit 1: N060, measures with a continuous field

- Audited file: `paper/reflectionless-products/main.tex`, version 18, md5 72c813efac3df81a655f9b9836b45ca6 (commit df0008d9b), 160 pages.
- Scope: Theorem CF with the paragraphs around it (Section 1.10), Section 25 (all of it), and the sentences changed in version 18 (abstract, 1.12, 1.13, 1.14, the sentence after Problem "Beyond products" in Section 24). Older sections were not re-audited.
- Auditor 1 of 2, independent; no other report on this target was read. Started 29 December 2026, 17:08 PT, finished 29 December 2026, 17:14 PT.
- Program: `riesz_code_audit1/n060_checks.py` (equation for (t_−)^{α/2}, the field of the half-line measure, the spectral gap, the Rayleigh quotient of the half-space profile; all consistent).

## 1. Verdict: ACCEPT WITH FIXES (no fatal, no major issue; two minor text fixes, two cosmetic, one optional remark)

Theorem CF (i), (ii), (iii), Proposition 25.3 (marked ‡, never audited before) and Lemma 25.11 are proved. The quoted facts of Bogdan, Kulczycki and Kwaśnicki were compared with arXiv:math/0607561v2; numbers and hypotheses are right, and they cover disconnected sets, irregular boundary points and dimension one with 1 < α < 2. The abstract and the introduction claim exactly what is proved; "locally finite, no upper density bound" is stated and explained.

## 2. Table "place – what was checked – result"

| Place | What was checked | Result |
|---|---|---|
| Abstract (new last sentence); shortened sentences | μ = 0 included ("a multiple"); growth condition and homogeneity named; no mathematical statement lost by the shortening (word diff) | correct |
| 1.10, Theorem CF | meaning of "field" (continuous representative), of F, of (G) (exit time from B(0,r) minus supp μ, r > \|x_0\|); case supp μ = R^d; (iii) rotation instead of rigid motion | correct |
| Paragraph after Theorem CF; Section 24 | "discontinuous field, or violates (G)"; "in the second case it is not homogeneous" | follows from (ii), (iii) and Proposition 25.3; correct |
| Parameters | α = d+1−s ∈ (1,2), s−1 = d−α > 0 also for d = 2, β/2 = 1−α/2 | correct |
| Lemma 25.2 | (i) the bound h(y) ≤ C(1+\|y\|)^{−s−1} in the three regions (uses α > 1); (ii) sign and constant; (iii); (iv); (v) | correct |
| Proposition 25.3 (‡) | \|K_ε\| ≤ C\|x\|^{−s} uniformly in ε, also for \|x\| < 2ε; both majorants; splitting of H_{f,ψ} for bounded kernel; iterated integral after subtracting K_ε(x)∫fdμ = 0; the difference is a constant vector; local uniform convergence; conclusion on supp μ | correct |
| (P1)–(P3) | [BKK] (3), (18), (19), (20), (22); weak convergence for bounded D (text after (19)) | quoted correctly |
| Lemma 25.4 | Step 1: Dynkin formula for ζ_N v_ε, tails; Step 2: exhaustion, weak limit, uniform tails from D ⊂ B_r | correct; no boundary regularity is used |
| Lemma 25.5 | u = P_{Ω_r}[u dy on B_r^c]; [BKK, Lemma 3] ("D and K may be disconnected"); (44) with D = Ω_r, x_1, x_2 ∈ B_{r/2}, constant depends on n, α only; the step inf(w/u_2) = 0 | correct; valid for n = 1 |
| Lemma 25.6 | (a) invariance, ν, weights; (b) sign of f'; (c) all shapes of the complement; (d) reduction of the operator to the line, uniqueness; (e) density, homogeneity of degree −α/2 excludes δ_0 (degree −1) and δ_0' (degree −2) | correct |
| Proof of (ii) | u_r increasing in r from (P2); mean value property of u by monotone convergence; finiteness from (G) at one point and Harnack; u depends on j, M does not | correct |
| Proof of (i) | bounded F satisfies (G); field of the half-space measure is unbounded | correct |
| Proof of (iii), Step 1 | F(rx) = r^a(F(x)+k_r), k_r = 0 from F(0) = 0; a > 0 from continuity at 0; g < s+1 from restricted growth | correct |
| (2a) | V−v = ½c y^αI; bounds for I and y∂_yI; flux y^{1−α}∂_yV → 0; admissible ψ; integration by parts for \|y\| > δ | correct |
| (2b) | support of (V−ε)_+ away from S×{0}; Caccioppoli with constant 4; limit ε → 0; polar coordinates: a²W + E − a(d−α+2a)W = 0 gives Λ_a = a(a+d−α) | correct |
| Lemma 25.11 | L maps 𝒫_n to 𝒫_{n−2}; boundary term O(\|y\|^{2−α}); direct sum by induction and dimension count; density; Bessel | correct; Rayleigh–Ritz gives d+1−α |
| (2c), Step 3 | q > 0 exists; Rayleigh quotient of w^+ − qw^− is Λ_a; Λ_a < d+1−α for 0 < a < 1; two directions excluded | correct |
| Remark 25.13 | (a) (G) for the half-space; (b), (c), (d) | correct |
| Credits | [CRS, Theorem 4.1] (convex, nonnegative, growth 1+s+α < 2), [CSS, Section 5] (first eigenfunction), [BV, §2.4], [JN2, Prop. 3.3] opened; [BnB], [BKK], [CRS], [CSS], [CSi] data against Crossref | correct; one addition (M2) |

## 3. Issues with complete replacement text

**M1 (minor). First paragraph of Section 25.** "it does not use the results of Sections 2–23" is not literally true: Lemma 25.6(a) uses Remark 2.9(c), and (b) the constant c_{d,s} of Section 1.2. Replace "and it does not use the results of Sections~\ref{sec:reduction}--\ref{sec:growth}." by

```latex
and from Sections~\ref{sec:reduction}--\ref{sec:growth} it uses only the elementary Remark~\ref{rem:reduction}(c).
```

**M2 (minor, credit). Lemma 25.5.** The lemma says that the point at infinity carries, up to a factor, at most one nonnegative function; this is contained in the Martin representation of [BKK]. (If u ∈ N_Ω, then u is α-harmonic in Ω with outer charge 0, so u = ∫M_Ω(·,y)m(dy) by [BKK, Theorem 3]; the mean value property on all Ω_r excludes finite points y, and M_Ω(·,∞) is unique by [BKK, Theorem 2].) The direct proof in the paper is shorter and should stay. Add in the credit paragraph after "which holds for arbitrary open sets with a uniform constant.":

```latex
Lemma~\ref{lem:CFunique} says that $\Omega$ has at most one Martin kernel with pole at infinity; this is contained in \cite[Theorems~2 and~3]{BKK}, and we include the short direct proof from the uniform boundary Harnack principle.
```

**C1 (cosmetic). (P2), last sentence.** Give the place. Replace "If $D_k\uparrow D$, then $\omega_{D_k}^x\to\omega_D^x$ weakly." by

```latex
If $D_k\uparrow D$, then $\omega_{D_k}^x\to\omega_D^x$ weakly \cite[text after~(19)]{BKK}.
```

**C2 (cosmetic). Abstract.** After the shortening, "the same lower bound" refers to a formula that stands many sentences before. Replace "If the support is a half-space minus finitely many bounded slabs, the same lower bound holds;" by

```latex
If the support is a half-space minus finitely many bounded slabs, the lower bound $\nu([0,R])\ge cR^{1+\beta/2}$ holds, too;
```

**C3 (optional). Remark 25.13(c).** An explicit example shows what (G) excludes and that the equation of Lemma 25.2(ii) alone does not give the theorem. Possible addition:

```latex
The equation in Lemma~\ref{lem:CFeq}(ii) alone does not imply the conclusion. Let $\mu=(1-|x|^2)_+^{\beta/2}\dd x$. It is classical that $|\cdot|^{\alpha-d}*\mu$ is on the unit ball a polynomial of degree one in $|x|^2$; so $F_\mu(x)=c_0x$ there, with some $c_0>0$. The function $F(x)=F_\mu(x)-c_0x$ is continuous, vanishes on $\supp\mu$, and satisfies $(-\Delta)^{\alpha/2}F_j=-A\,\partial_j\mu$, because linear functions are $\alpha$-harmonic for $\alpha>1$. It violates \eqref{eq:CFG}, and it is not the field of $\mu$ up to a constant.
```

(I checked: 1−α/2 is the exponent for which the Riesz potential is a polynomial of degree one in |x|²; numerically F_μ(x)/x is constant and positive on the ball for d = 3, α = 1.3 and 1.7. F grows linearly, and since α < d the process leaves B_r before it hits the unit ball with a probability bounded below; so the expectation in (G) is of order r.)

**Check of the fixes.** All old strings quoted above occur exactly once in `main.tex`. All replacement texts were inserted in a scratch copy: it compiles without errors, undefined references and overfull boxes, and the number of pages does not change (160).

**Consistency test.** For product measures (G) is not needed: a bounded gap of supp ν forces an atom at one of its ends (older theorem of the paper), hence a discontinuous field; so a continuous field leaves only R and half-lines as supports, in agreement with Theorem CF. A continuous field also implies μ(B(x,r)) ≤ C_Lr^s for x in a compact set L and r ≤ 1: by Lemma 25.2(ii) ∇μ is locally in the Hölder–Zygmund class C^{−α}, so μ is locally in C^{1−α} by elliptic regularity (Δμ = div ∇μ), and testing the positive measure μ with bumps of size r gives μ(B(x,r)) ≤ Cr^{d+1−α} = Cr^s. As s > d−1, such a measure does not charge hypersurfaces; so the sentence "it says nothing about measures that charge hypersurfaces" in Section 1.12 is right.

## 4. Own derivation of the decisive steps

**(a) The field vanishes on the support and solves a linear equation off it.** With g = (−Δ)^{α/2}φ, ∫g = 0 removes the renormalizing vector, and K_j = −(d−α)^{-1}∂_j|·|^{α−d} gives ∫K_j(x−y)g(x)dx = +(d−α)^{-1}A_0∂_jφ(y), hence (−Δ)^{α/2}(F_μ)_j = −A∂_jμ. So each component F_j is continuous, 0 on S = supp μ, and α-harmonic in Ω = R^d∖S. For reflectionless μ with a continuous field: replace K by K_ε = K*φ_ε, separate the two halves of the pairing, and use ∫fdμ = 0 twice; the result is −∫f(F_μ*φ_ε)dμ → −∫fF_μdμ. So F_μ is constant on S.

**(b) One-dimensional cone of nonnegative solutions.** For nonnegative u with u = 0 off Ω and u(x) = ∫u dω^x_{Ω_r} for all r: u = P_{Ω_r}[u|_{B_r^c}], so (44) of [BKK] gives u_1(x_1)u_2(x_2) ≤ Cu_2(x_1)u_1(x_2) with C independent of r. The oscillation argument (subtract inf(u_1/u_2)·u_2) gives proportionality. Under (G) the harmonic majorants u_r^{(j)} = ∫|F_j|dω_{Ω_r} increase to a finite element of this cone, so F_j = (F_j+u^{(j)}) − u^{(j)} is a multiple of one function M, for all j with the same M. Hence F = Mλ.

**(c) Constant direction.** ∂_jμ = 0 for the directions orthogonal to λ, so μ = m_{d−1}⊗ν, and f = F_d depends on t only. f' = −βc_{d,s}∫|t−τ|^{−1−β}dν(τ) < 0 off S; as f ≥ 0 and f = 0 on S, the complement has neither a bounded component nor a component (q,∞). So S = [0,∞), f = c'(t_−)^{α/2} by uniqueness, and (−d²/dt²)^{α/2}f = −c'a't^{−α/2} on t > 0 gives ν' = c''t^{−α/2}. Homogeneity of degree −α/2 ≠ −1, −2 excludes a constant term and an atom: ν = ct_+^{β/2}dt.

**(d) Homogeneous case.** F is homogeneous of degree a ∈ (0,1): a > 0 because F(0) = 0 and F is continuous, a < 1 because of the restricted growth. For v = F·e let V = ϱ^aw be the extension. There is no flux of |y|^{1−α}∇V through Ω, and V = 0 on S; testing with ζV^± gives ∫|∇_Sw^±|²ω = a(a+d−α)∫(w^±)²ω. If v changed its sign, a combination w^+ − qw^− with mean zero would have this Rayleigh quotient, which must be ≥ λ_1 = d+1−α (the eigenvalue of the coordinates x_1,…,x_d). But a(a+d−α) < 1·(1+d−α) for a < 1. So no component F·e changes its sign; two different directions of F would contradict this for e ∥ e_1−e_2; so F has a constant direction, and (c) applies.

## 5. The two standard questions

1. *Does the theorem answer the question of the sheet?* No, and the paper says so. A full description of the reflectionless measures for d−1 < s < d remains open; the theorem settles the class with a continuous field under (G) or homogeneity. Not covered: continuous fields that violate (G), and all discontinuous fields, hence every measure that charges hypersurfaces.
2. *Novelty and credit.* The mechanism (boundary Harnack principle on large balls) is that of Caffarelli–Ros-Oton–Serra; the potential theory is that of Bogdan–Kulczycki–Kwaśnicki (add M2). The statements for reflectionless measures and the argument with the spectral gap in place of convexity were not found in the literature (web search, December 2026).
