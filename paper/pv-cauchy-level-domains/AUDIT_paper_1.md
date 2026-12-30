Curated by Paata Ivanisvili

# N054: paper audit (auditor 1) of `paper/pv-cauchy-level-domains`

**Verdict: ACCEPT WITH FIXES** (0 fatal, 0 major, 2 minor, 6 cosmetic; all replacement texts are below).
**Paper:** "A geometric criterion for positive measures with vanishing Cauchy transform", version 1, 15 pages; md5 of the main.tex that I read: 577053215132a268a13d4be5e21b6be4 (commit f2feac670).
**Time (Pacific):** start Wed Dec 30 12:27:55 AM PST 2026; end Wed Dec 30 12:54:42 AM PST 2026. I did not open the report of the other auditor of this paper.

## Summary table

| Statement | Verdict |
|---|---|
| Theorem 1.2 (criterion) | VALID |
| Theorem 1.3(a), pointwise form, both directions, and the strips | VALID |
| Theorem 1.3(b), Lemma 3.1 | VALID |
| Theorem 1.4 (constant 8), Corollary 1.5 | VALID |
| Theorem 1.6 (masses) | VALID |
| Theorem 1.7 (completion) | VALID WITH FIX (Issues 5 and 6, cosmetic) |
| Theorem 1.8 (line) | VALID WITH FIX (Issues 7 and 8, cosmetic) |
| Lemmas 2.2, 2.3, 2.4, 2.5; 5.2, 5.3, 5.4, 5.5, 5.6; Proposition 5.1 | VALID |
| Remarks 5.7, 8.1, 8.2 | VALID |
| Displayed limit in Section 1.6 | VALID |
| Abstract | one sentence to be corrected (Issue 1) |

**The texts that STATUS.md names as read by one or two people only** (proof of "S implies the equation" for the set of the balanced points; Section 4; Section 6.1; Section 7.1; the limit in Section 1.6): each was derived again, and each is complete. **The points that decide the validity:** (1) all points of supp λ in Lemma 5.4 are limits of points of F_0, because ν(B(x_k,Rr_k)∖F_0) = o(ν(B(x_k,r_k))) for x_k in F_1; so Lemma 2.4 needs the balance only on 𝓑. (2) c > 0 in the cases (B) and (C), because an even harmonic polynomial of degree 2 has no period. (3) In Lemma 5.5 the new radius is doubling with a constant that does not depend on k, and its limit cannot be of type (A), (B) or (C). (4) In Section 5.4 the constant K is reproduced: 2^{-5/2}/0.49 < 1.

## Issues

**Issue 1 (minor). Abstract (line 45), and Section 1.6, "Atoms" (line 178).** The abstract says: "if and only if the level domains of the logarithmic potential of ν have two geometric properties: …, and every atom is asymptotically the conformal centre of its cell." Three things are not right. (i) The cell of an atom is a level domain for the truncated measure ν_r, not for ν. For an atom with a divergent field nothing is known about the level domains of U; Section 1.3 says so. (ii) In the natural sense, at the scale of the cell, every atom of every measure is asymptotically the conformal centre: f′(0) ≤ r, so abs(κ_r(z))·f′(0) ≤ r·abs(C_rν(z))/ν({z}) → 0 by dominated convergence. The condition (K) is on κ_r(z) itself, which is not invariant under dilations. (iii) The abstract does not say that at the atoms the condition is the equation (the abstract of [A] does). In the abstract replace the text from "We show that the principal value" to "with an explicit constant." by

```latex
We show that the principal value of its Cauchy transform vanishes $\nu$-almost everywhere if and only if two geometric conditions hold. At $\nu$-almost every point without mass the small level domains of the logarithmic potential of $\nu$ are asymptotically symmetric about the point. At every atom the gradient of the logarithm of the inner radius of the cell of the atom tends to $0$; the cells are small level domains for $\nu$ without the other charge near the atom. No regularity of $\nu$ is assumed. The first condition characterizes the zeros of the principal value at $\nu$-almost every point without mass, for every $\nu$. The second one is the equation at the atom in a geometric form; if the field at the atom converges absolutely, then it can also be expressed by the symmetry of the level domains of the potential, with an explicit constant.
```

In line 178 insert after "written as a property of a conformal map."

```latex
It is stronger than asymptotic symmetry at the scale of the cell. If $f$ maps $\D$ onto a cell for $\nu_r$ as in Section~\ref{ss:criterion}, then $f'(0)\le r$ and $\bigl|\frac{f''(0)}{2f'(0)}\bigr|\le\frac{r\,|C_r\nu(z)|}{\nu(\{z\})}$, and this tends to $0$ as $r\to0$ at every atom of every measure.
```

**Issue 2 (minor, credit and fairness). Section 1.6 (lines 176 and 180).** The section is right and careful, but three facts are missing: about the solutions themselves (S) says nothing new (the sheet says this); that the linear term vanishes is a known criterion for positive measures without atoms, [Z, Theorem 4]; the criterion of [A] applies to positive measures, too, again without a hypothesis. In line 176 replace "So (S) says that the linear term vanishes. By Theorem~\ref{thm:quoted} all solutions without atoms are such densities." by

```latex
So (S) says that the linear term vanishes, that is, that the limits of $\nabla U$ on the two sides of $\ell$ are opposite. In this form the condition is known: it is the equilibrium condition together with the $S$-property of potential theory, see \cite[Theorem~4]{Z}. By Theorem~\ref{thm:quoted} all solutions without atoms are such densities, and about them (S) says nothing new. New is that no other measure without atoms satisfies (S).
```

In line 180 replace the last sentence ("For them there is a criterion of a different kind, …") by

```latex
There is a criterion of a different kind, through the square of the Cauchy transform; see \cite[Theorem~3]{S} for densities on rectifiable sets and \cite[Theorem~1.1]{A} for all finite complex measures. The latter applies to positive measures, too, and it has no hypothesis on $\nu$ either.
```

**Issue 3 (cosmetic). Section 1.2 (lines 81 and 85).** "Inner radius" is used for h_t(x), the distance to the complement, and four lines later for the conformal radius, which is not defined. Replace

```latex
So at the scale of their inner radius the small level domains   ->   So at the scale $h_t(x)$ the small level domains

If $\varrho(\zeta)$ is the inner radius of $D$ at $\zeta$, then   ->   If $\varrho(\zeta)$ is the inner radius of $D$ at $\zeta$, that is, $|g'(0)|$ for a conformal map $g$ of $\D$ onto $D$ with $g(0)=\zeta$, then
```

**Issue 4 (cosmetic, credit). Section 1.2 (line 85).** Haegi does not use the name conformal centre, and Ogawa defines it only for bounded convex domains, as the maximum point (the sheet has this right). Replace "Then $z$ is called a \emph{conformal centre} of $D$; see Haegi \cite{Ha} and Ogawa \cite{Og}." by

```latex
Then we call $z$ a \emph{conformal centre} of $D$. (Haegi \cite{Ha} speaks of stationary points of the inner radius. Ogawa \cite{Og} uses the name conformal center for bounded convex domains, which have exactly one such point.)
```

**Issue 5 (cosmetic). Section 7.2, "Positivity" (line 570).** The integral of F dz around the cut is 2πi a_k, not a_k. Replace "and $I(\pi)=\pi$, because $a_k$ is the integral of $F$ around the cut." by

```latex
and $I(\pi)=\pi$, because the integral of $F\,dz$ around the cut is $2\pi i\,a_k$. Since $\cos$ is even and has the period $2\pi$, also $I(2\pi-w)=2\pi-I(w)$.
```

**Issue 6 (cosmetic). The same line: "is a simple analytic arc".** The map w ↦ p_k + λcos w is not injective near 0 and π, and no reason is given. Replace "is a simple analytic arc from $p_k+\lambda$ to $p_k-\lambda$ close to the segment." by

```latex
is an analytic arc from $p_k+\lambda$ to $p_k-\lambda$ close to the segment. It is simple: if two points $w,\tilde w$ of the first arc have the same cosine, then $\tilde w$ is $w$, $-w$ or $2\pi-w$, and $I(-w)=-I(w)$, $I(2\pi-w)=2\pi-I(w)$ give $\tilde w=w$ in each case.
```

**Issue 7 (cosmetic). Section 8.1, "The balance at an atom" (line 620).** From abs(e^{ϱ+iψ}−1) ≤ Cy one gets abs(ψ) ≤ Cy only modulo 2π. Replace "so $|e^{\varrho+i\psi}-1|\le Cy$, and $\varrho+|\psi|\le Cy$ for small $y$." by

```latex
so $|e^{\varrho+i\psi}-1|\le Cy$. Since $|\psi(y)|\le\int\frac{|\varphi(t)|\,y}{t^2+y^2}\,dt\to0$ by dominated convergence, we get $\varrho+|\psi|\le Cy$ for small $y$.
```

**Issue 8 (cosmetic). Theorem 1.8 (line 161).** The sentence before speaks about all E, F with (i); without (iii) the measure in (ii) lacks a singular part, and the equivalence is then proved only for the full measure. Replace "If $x\in Z$, then" by

```latex
If \textup{(i)}--\textup{(iii)} hold and $x\in Z$, then
```

(I compiled a copy with all these replacements: 15 pages, no undefined references, no overfull boxes.)

## Optional improvements
1. Section 1.2: ∂ is used in "2∂U" before it is defined; "for small $t$" (line 87) means t near −∞.
2. Section 1.7: the second theorem of [TV] needs only finite curvature and the maximal density in L²(ν), not linear growth.
3. Section 6.1, Conclusion: ϱ(α) for the curve (6.2) collides with ϱ(t); call it R(α).
4. Section 7.2 uses Λ for a linear map, Sections 1.5 and 8 for a function.

## Sheet N054, parts (G) and (H) (same commit; my build gives the same 26 pages)
Both parts agree with the paper, statement by statement: (G)(a), (b) = Theorems 1.2, 1.3; (c) = Theorem 1.4; (d) = Corollary 1.5; (H)(a), (b), (c) = Theorems 1.6, 1.7, 1.8. (H)(d) is not in the paper; the sheet says so and says that it has one check. "In which sense this is a characterization", "For densities (S) is close to the equation", "At the atoms" and the credits are correct and fair; item (3) names the S-property. Two small corrections:
- (K), first sentence "The atom is asymptotically the conformal centre of its cell": see Issue 1(ii). Add after "the condition is $\kappa_r(z)\to0$ as $r\to0$":
```latex
 (This is more than symmetry at the scale of the cell: the number $f''(0)/f'(0)$, which does not change under dilations, tends to $0$ at every atom of every measure.)
```
- (G)(a), last sentence: at the atoms the density is not finite. Replace "That $\nu$ is carried by a rectifiable set, that its density is finite and that the principal value exists are conclusions." by
```latex
That off its atoms $\nu$ is carried by a rectifiable set and has a finite density, and that the principal value exists, are conclusions.
```

## Formal points and novelty
First page and pdfauthor "Curated by Paata Ivanisvili": yes. Acknowledgments sentence: exact. No other names of companies or products, no e-mail addresses, no undefined references. The quotation of [JN] is verbatim, and the case of the source (non-negative finite measures, atoms allowed) is the case of Theorem 1.2. One web search on 30 December 2026: no earlier criterion through the shape of the level domains. Not opened: [AD], [BF], [Hö], [Ma], [ON], [Ra], [St] (their use here is standard).

---
# Working log (saved section by section)

## A. Build and quoted sources
Build: my own run of pdflatex gives the same text on all 15 pages; no undefined reference, no overfull box, all 17 references are cited, no "??". 

| Quotation | Source opened? | Result |
|---|---|---|
| [JN], sentence in Section 1.1 | yes, arXiv:1409.8556 | verbatim; "By a measure, we shall always mean a non-negative locally finite Borel measure"; atoms are not excluded there: correct |
| [MPV], "Examples of infinite discrete measures …" | yes, arXiv:0704.0621 | verbatim; said there for complex measures |
| [MPV], uniqueness for measures without atoms and integrable maximal function; arcsine measure; comb-like domains | yes (Theorems "zero", "rectif", "toVH", last example) | correct |
| [TV], two uniqueness theorems | yes (Ann. Acad. Sci. Fenn. 31) | correct; Theorem 2 there needs only that the maximal density is in L²(ν), not linear growth |
| [To, Theorems 1.1, 1.3] | yes (author's version) | localized to the set where the truncations are bounded, resp. o(ν(B(x,r))/r): correct; the mixed condition (2.1) is only in [S, Theorem 2], as the paper says |
| [S, Theorem 2], [Z, Theorem 1] | yes (repository, both final) | both numbers and statements are right; Theorem 2.1 is the case of a positive measure and h = 0 |
| [A] | yes (repository, draft) | Theorem 1.1 there is a criterion for ALL finite complex measures, so also for positive ones, again without a hypothesis; see the issue on Section 1.6 |
| [MM] | abstract, introduction, Section 3 | principal value of every finite measure exists at almost every point of every rectifiable curve: more than is needed in Section 1.6 |
| [Ha] | yes (Numdam) | studies the "stationary points" of the inner radius; the words "conformal centre" do not occur |
| [Og] | yes (repository of Nara) | "conformal center" = the maximum point of the inner radius of a bounded CONVEX domain; unique, and the only critical point |

## B. Sections 2 to 5 (Theorem 1.3): read line by line in the PDF and in main.tex, main steps derived again

| Statement | Result | What I checked |
|---|---|---|
| Lemma 2.2 | VALID | the four lower bounds of the integrand for R ≥ 4; mean of log(4ϱ/abs(R−abs(w))) over [ϱ,2ϱ] is at most 1 + log 8; (b) needs x in supp ν only at the end; (d) with a path and upper semicontinuity |
| Lemma 2.3 | VALID | h is lower semicontinuous, both functions are left-continuous in t, so rational t suffice; a_L ≤ πL² is bounded; real L follow from integers |
| Lemma 2.4 | VALID | bounds for h^k from both sides (Liouville); (2p−Q)∖D^k has small area because the translates 2p_k−Q converge in area; the maximum principle at the end |
| Lemma 2.5 | VALID | winding number on n translates; z_0 is not isolated since D is simply connected; {u<s}∩V = D_s∩V in the chart u+iv; u = ũ on V∖closure, then on Ω by unique continuation; S' closed and closed under q ↦ 2p−q; μ = (c/π)H¹ |
| Lemma 3.1 = Theorem 1.3(b) | VALID | 2∂a(z) = C_rν(z); expansion of f^{-1} and f up to order 2; own numerical test (see F) |
| Section 4 (proof of reader B, second independent reading) | VALID | ν−σ is singular to σ; density of ν−σ is 0 at σ-almost every point by [Ma, Theorem 6.9(2)]; sign of the linear term; ∫log abs(1−y/s)ds = π abs(Im y); D^r → strip in area, h/r → 1/(πg) |
| Lemma 5.2 | VALID | β¹ = −r C_rν/N, γ¹ = r²Q_rν/N; tail O(K abs(y)³ R^{-1/2}); if μ = 0, then one of abs(β¹), abs(γ¹) is 1, and u has a non-zero derivative of order 1 or 2 |
| Lemma 5.3 | VALID | b_i unbounded because limsup ν(B(x,r))/r² > 0 ν-a.e.; the case j > i |
| Lemma 5.4 | VALID | the order F_0 ⊃ F_1: all limit points of supp λ are limits of points of F_0, so Lemma 2.4 applies to them (this is what the pointwise form needs); c > 0; λ = ½H¹; the limit of r C_rν |
| Lemma 5.5 | VALID | q < 1+θ impossible (1/1.01 + 1/1.01² = 1.97 > 1); r_k* > 0, r_k*/ϱ_k → 0; iteration with the factor 64: (1.01)^{1+log R/log 64} ≤ 2R^{0.01}; K' does not depend on k; ratio of the masses in B(0,1/2) and B(0,1/128) tends to 1 in case (A) |
| Lemma 5.6 | VALID | case (B): distance l to the next lattice point, B(a_k,l/2) ⊂ B(a,0.9l); K' depends on l and λ({a}), which are fixed for the sequence |
| Section 5.4 | VALID | 2^{-5/2}/0.49 = 0.361 ≤ 1, so K is reproduced; 1/0.49 ≤ 3; r_0 is taken for 3K and η = 1/100, then arbitrary η |
| Theorem 1.2 | VALID | from Theorem 1.3, both directions |
So Theorem 1.3(a) holds as printed, pointwise.

## C. Sections 6 to 8: read line by line, main steps derived again

| Statement | Result | What I checked |
|---|---|---|
| Theorem 1.4 (proof of reader B, second independent reading) | VALID | U = φ + H; q ≤ 2 abs(ζ) and abs(q) ≤ C abs(ζ)²; both integrals in (6.1), also for abs(w) much smaller than ϱ; (6.2); width Cϱ²ω of the layer in (6.3); D_t ⊂ B(0,2ϱ): diameter ≥ ϱ/2, capacity ≥ ϱ/8, log 64, Frostman's inequality; Fubini with ϱ(t) ≤ ϱ_s; constant ½·4·(ϱ³/m)·4 abs(c) = 8 abs(c)ϱ³/m |
| Corollary 1.5 | VALID | h_t/ϱ → 1 from both sides (area for the upper bound); limit 8 abs(C(ν)(z)); two sets T can be united, so "a set T as in Theorem 1.4" is unambiguous |
| Theorem 1.6 (proof of reader B, second independent reading) | VALID | extreme points have the indices n−1, n; f ≤ m²/4; the sum over G; gap ≥ 4m_a m_b/m²; the neighbours of j are fixed for n ≥ j+2; dominated convergence |
| Theorem 1.7 | VALID WITH FIX (cosmetic, Issues 5, 6) | b = B(c − ϱE(M+b)) is a contraction with abs(b) ≤ M/2 if M is large and then ϱ small; dimension 4J; I(π) = π from the residue; injectivity of cos on the arc (needs the symmetries of I, not said in the text); sign of β from its mass a_k; real implicit function theorem with derivative Λ |
| Theorem 1.8 | VALID | value −m/z for ξ_0; monotone convergence of (y²−1)/(t²+y²); (8.3); ν_*−ν ≥ 0 singular without atoms; Re(iyG) = yP; both Fubini integrals; C(ν)(0) = m_0J and J = 0 is (1.1). One half-sentence is missing (Issue 7) |
| Remark 8.1 | VALID | signs of the transform on all intervals; atom e/(ab) |
| Remark 8.2 | VALID | the intervals are disjoint; Λ(0) = log(sinh π/π); 2^k/(1+k²); only at 0 does ξ jump from 0 to 1 |
| Remark 5.7 | VALID | |

## D. Own numerical tests (programs and outputs: `n054_AUDIT_paper_level_1_code/`)
- `thm14_levels`: atom of mass 1 with 60 small atoms at distances 2^{-k} and three others: 8 abs(c)/m = 4.2057; for 12 random levels with ϱ in (2^{-11},2^{-10}) and in (2^{-13},2^{-12}) all ratios are 4.206.
- `lemma31_kappa`: conformal map of the cell computed by Theodorsen's method: κ = −C/m to 8 digits in four random examples. In an example with C_rν(z) = 2 (no equilibrium) the scale-invariant number κ·f'(0) is −0.24, −0.063, −0.020, −0.006 for cells of the size 0.12, 0.032, 0.010, 0.003: see Issue 1.
- `line_formula`: Theorem 1.8 for two non-symmetric pairs E, F: C(ν)(0) = m_0J to 10 digits; density + atoms = m; Remarks 8.1 and 8.2.
- `masses_gap`: Theorem 1.6 with 14, 30, 20 masses: 2f = Σm_jm_k; smallest gap divided by the bound: 1.86, 2.96, 1.24.
- `completion`: the construction of Theorem 1.7 for masses 1 and 2: all six a_k positive, field at both atoms below 2·10^{-11}, principal value on the arcs below 2·10^{-4} (single parts of size 10³).
- `expansion_density`: the displayed limit in Section 1.6 for a density on a cubic curve with C(ν)(x) = −0.132+0.416i: mean of the difference over the unit disc 0.055, 0.0056, 0.00056, 0.00006 for r = 10^{-1}, …, 10^{-4}. The limit domain is not symmetric (a_4 = 4.3), as it must be for C(ν)(x) ≠ 0.

## E. Section 1.6 (rewritten after the last reading)
- *Is it true?* Yes. The displayed limit follows from Section 4: at almost every x of the set C_{Rr}ν(x) → C(ν)(x) for every fixed R [MM], the other terms are as in Section 4; own numerical test above. "(S) says that the linear term vanishes" is also right: {v < 1} for v(y) = πg dist(y,ℓ) + Re(cy) is convex, and it is symmetric about 0 only if c = 0 (a wedge, a half-plane or a strip that is not centred otherwise); the argument of Section 4 transfers this to the level domains of U.
- *Is it fair?* On the points where it could claim too much it is careful: a test and not a list; close to the equation for densities; the equation itself at the atoms; nothing beyond the definition for purely atomic measures; no parametrization off a line; carriers unknown already for finite unions of analytic arcs. This agrees with the votes of the panel and with the sheet.
- *What is missing* (Issues 1 and 2): (a) the sheet says that about the solutions themselves (S) "says nothing new"; the paper stops one sentence before this. (b) The form "the linear term vanishes" was known: it is [Z, Theorem 4], a criterion for positive measures without atoms through the one-sided gradients of the same potential (equilibrium condition and S-property). The paper does not mention it. (c) The last sentence reads as if the criterion of [A] were for complex measures only; it covers all positive measures, also without a hypothesis. (d) At an atom (K) is not a condition at the scale of the cell.
