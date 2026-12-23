Curated by Paata Ivanisvili

# Paper audit 2: "The variance of the number of nodal components of Gaussian ensembles on closed manifolds" (N094)

Final version, Tuesday 22 December 2026, 07:28 PT (start 06:58 PT, first version 07:20 PT). Audited file: `main.tex`, md5 e56711e62a6feaad9b203b918933a06c at the start and at the end (31 pages, compiles without warnings). The other paper audit was opened only after this verdict had been written down (07:23 PT); Section 5 and the credit point F11 were added afterwards.

## 1. Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 0, MINOR 11. Theorems 1–6 and Proposition 7 are correct as printed. Every printed proof was derived again line by line, also the parts that `STATUS.md` marks as new write-up or as checked by the writer only. No step fails. The minor points are small gaps in the wording of three auxiliary statements (F1, F3, F5), a remark on measurability (F4), one wrong section number (F2), one sentence of the abstract (F10), and credit or trivial corrections (F6–F9, F11). `code_audit2/fixes.diff` applies with `patch -p1` and compiles without warnings (32 pages; the text grows by a few lines over the page break).

## 2. The parts that were combined or written for the paper

| Part | Proof complete and correct? | What was checked |
|---|---|---|
| Lemmas 2.1, 2.3, 2.4 (arbitrary closed balls, C² functions, no Morse lemma) | yes, with F3 | Transversality to the small spheres from Taylor's formula at x; isotopies that preserve the two spheres; homotopy to the quadratic form; stability of a^±, b^± when the singular zero moves (2.1(c)). In 2.3: b⁺ = b⁻ for good functions, the status of the one long component with respect to Λ, \|j\| ≤ 1. The last statement needs B in the interior of B′. In 2.4: several events at the same time are treated one after the other. |
| Lemma 2.5 | yes | Mod 2 intersection numbers; one-sided components are allowed. |
| Lemma 2.7 | yes | Conditional covariance ≥ cϱ²I for ∇F(y) given (F,∇F)(x), for all ϱ ≤ 2r₀; \|det M\| ≤ \|Mn\|·\|M\|^{m−1}. On the sphere the lower bound follows from the bound in R^m, so it holds up to ϱ ~ r. |
| Theorem 1 (Lemmas 3.1–3.3, 3.5) | yes | Conditional densities p₁, p₂, p₃ in one cell: standard deviations ≥ cλ and ≥ cϱ − C(ϱ²+λ); ∫ϱ^{m−1}(λ+ϱ)^{−m}dϱ ≤ C log(e/λ); integrability in t; duality with the Bessel constant; Schur test in (a); elliptic estimate with 2m derivatives in (b). |
| Section 4 (Proposition 7) | yes, with F1 | See Section 3 below. |
| Theorem 2: Lemmas 5.1–5.3, 6.1, 6.2, 6.6, Proposition 6.3 | yes, with F4 | Signs: Θ_g is a section and odd in g. Continuity in η by the Cameron–Martin formula for the conditioned field. (5.1) by Hölder's inequality. Convergence Θ_g(p) → Θ^{F_p}(0) in L²: j_R converges also if the limit is regular and not good. The approximation (R, points, odd functions h_i, sets X_i) is fixed before L → ∞; the constants C_* depend on it, not on L. Far pairs: ∫K_L²·∫a_L² with Lemma 6.1 and (H3); near pairs: density points of X_i. For N_π the same Θ̃ is used, so Var(n₀N−N_π) = o(L^m). Stein's equation: ½∫₀ˢu^{−1}u^{q/2}du = q^{−1}s^{q/2}; \|⟨DN_s,DN_u⟩\| has mean ≤ CL^m u^{1/2}, so the integral over u converges; Var τ̃_L ≤ C_*L^{−m} by the Poincaré inequality and Lemma 6.1. |
| Proposition 6.4 (the constant is the limiting variance in cubes) | yes, with F5 | Events in the open cube and on the closed faces; the marks agree with j_R at distance ≥ R from the boundary; boundary cells contribute O(S^{m−1}); the constant C_t does not depend on p and ε; 𝓘(t) = ∫𝓘^{F_p}(t)dvol. [IvL, Lemmas 2.2, 2.4, Theorem 4] were opened: their hypotheses (C² paths, non-degenerate 1-jets, spectral measure not singular, open cube) are satisfied. |
| Remark 6.5 | yes | (H1)₃ and (H2) follow from C³ paths and the lower bound of the spectral measure; k_p, α_p ∈ L². |
| Lemma 7.1, Lemma 7.2, Sections 7.2–7.6 | yes | Sharp cut-offs: the shell estimate (7.2) from continuous multipliers, then integration against the variation measure. No condition on the geodesic flow is needed. (H3) from ∫(K^{(i)})² → ∫k_i² and local convergence. All constants in Theorem 3 were recomputed (½\|S^m\|, 2\|S^m\|, vol_g, (2π)^m), also the limit 2σ² in Section 7.6. |
| Theorem 4(a), (H1)_{2m+3} | yes | (8.1) and the moments of Φ/μ of every order < 1 give moments of 𝒩_i of every order < 2+1/m. |
| Theorem 4(a), (H1)₃ and (H2) | yes | Tightness in C² of the local fields on a ball; the limit satisfies (H2), its critical points are non-degenerate; the pair densities converge off the diagonal and have the integrable majorants of Lemma 2.7, so the second moments converge, and this contradicts the failure of uniform integrability. The bounds (H1)₃, (H2) are used only at bounded distance in the scale 1/L. |
| Theorem 4(b), (c) | yes | (b) index of the image of π₁(Γ) in (Z/n)^m; Var N₀(u_M) > 0. (c) kernels bounded in C^{2,2} only; number of lattice points in the slab; the exponent 3−m of r_j. |
| Theorem 5: Lemma 9.1, Proposition 9.2, Lemmas 9.3, 9.4 | yes | See Section 4 below. |
| Theorem 6: Lemmas 10.1–10.3 | yes, with F6 | Complex quadric in 10.1(c), also for m = 2; compactness in α in 10.2; Tauberian step in 10.3(c). The order of the choices (A, a, then 𝒵_i, r₂, then w_*, T₀) is consistent. κ_n = \|S^m\|²/(4D_n), κ_T ≤ C/d. |

## 3. Section 4, step by step

- (T2): the sum Σ\|z\|^{m−n₁} converges, because n₁ = 2m+1. (T3): the flow is bounded, f_a stays 0 along trajectories that start in the zero set; the statements on components and on Ψ(W)∖W follow. (T4): the number r depends on θ only, then δ₀.
- Lemma 4.3: the shift by bφ is small in total variation; what remains is the shift by bψ, which vanishes at infinity. Here the coefficient of ψ has the other sign than in (T4) (F1).
- Lemma 4.4: finite trees (sum of the degrees of the special vertices ≤ 6Y_n), stationarity, then the order of the bridges on each side. The case D_y = D_z for y ≠ z is impossible.
- Mass transport: 2I bridges for each point; (4.5) by Fatou's lemma. Final step: intensities ½ − ⅛ − ⅛ > 0; steps (i)–(iv) checked, with the interpolations in (ii), the volume bound in (iii), and absolute continuity at the end.

## 4. The lower bound, step by step

- Lemma 9.1: (1) m equations at the highest point of a component; (2) equivalence of the laws of F̂ and F̂+sA₀h_x; (3) for m ≥ 3 and m = 2 a function that is not good has a⁺ = a⁻ = 0.
- Lemma 9.3: the first factor has derivatives O(ε^i) because 2i−2j ≥ i for j ≤ i/2; the second one O(γ²ⁱ); in Ψ_{p′} each derivative in u costs γ/θ. The powers of θ cancel: θ^{2J}(ε/θ)^{2J}θ^{−m−1}·θ^{m+1}. The covariance of (U_p,U_{p′}) under P^q is bounded below by (ii) if δ₁ is small.
- Lemma 9.4: the number 𝒥_q does not depend on p; Fubini and Kac–Rice give (9.10); after the integration over p the Cauchy–Schwarz inequality gives (θA_L)^{1/2} + θA_L. The choice θ = c₃/A_L is admissible, because A_L ≥ c.

## 5. Lemma 5.3 and Section 7.6: second independent reading

The auditor is not an author of the reports on which the paper is based (he took part in the third reading for the sheet). For these two passages the earlier checks were fewer, so the derivation is written down here.

*Lemma 5.3.* Write Θ_g(p) = p_L·E′[j_R(H_L)|det D²H_L(0)|], where H_L = √t g^{⊥p} + √(1−t) f′^{⊥p} in the chart E_p and p_L is the density of U_p(√t g + √(1−t) f′) at 0 under P′. For fixed p (outside a null set) the laws of g and f′ in the chart converge in C³ on compact sets, so one may couple them (each on its own factor of a product space) such that the convergence is almost sure. The regression coefficients converge in C³, because the kernels converge in C^{3,3}. So H_L → H_∞ almost surely in C³(B̄_R), and H_∞ has the law of F̂_p, which is almost surely regular on B̄_R. All H_L have a singular zero at 0; so by Lemma 2.1(c) the numbers a^±, b^± of H_L and H_∞ agree for large L, and j_R(H_L) → j_R(H_∞), also if H_∞ is not good. All moments are bounded; so the product converges in L²(P⊗P′), and the mean over P′ converges in L²(P). The factor p_L is bounded by C_t and converges. Hence E|Θ_g(p) − h(g(E_p(v_1)),…)|² → E|Θ^{F_p}(0) − h(F_p(v_1),…)|² for every h in the countable family. This gives the measurability of i(p), and ≤ ε′² on X_i. On the rest of X, of measure ≤ 2ε′, E|Θ_g|² ≤ C_t. The odd part of h is at least as good an approximation as h, because g ↦ −g preserves the law and Θ is odd. With ∫E(ϱ^bad)² ≤ C_tε′ (Hölder's inequality and Lemma 5.2(c)) and Lemmas 5.1, 3.3 the bound (a) follows with a constant that does not depend on ε′; (b) is clear. The proof is complete and correct.

*Section 7.6.* For odd L the lattice {k : k₁ even}, scaled by 1/L, has cells of volume 2L^{−m}; the factor √2 gives the kernel 2L^{−m}Σ cos(k·z), so the local limit is ∫_{[−1,1]^m} cos(ξ·v)dξ for both parities. f_L is invariant under x ↦ x+πe₁ and comes from f′_L on X′ = T^m/⟨πe₁⟩. There ∫_{X′}K′² dV_L = 4L^{−m}·½(2π)^m·Σ_{k₁ even} w(k/L)² → (2π)^m∫w² = ∫k², so (H3) holds on X′. By Theorem 2 L^{−m}Var N_π(f′_L) → 4·∫_{X′}σ²(F)dvol = 4·½σ² = 2σ², and N(f_L) = N_π(f′_L). On T^m itself K_L(x,x+πe₁) = K_L(x,x), so the second part of (H3) fails. Correct.

## 6. Issues (all MINOR; exact replacements in Section 8 and in `code_audit2/fixes.diff`)

| No. | Place | Issue | Replacement |
|---|---|---|---|
| F1 | (T4), second item | c₃ ∈ [0,4], but Lemma 4.3 uses w = abψ − 3δβ, i.e. c₃ ∈ (−1,0]. The statement and its proof hold for \|c₃\| ≤ 4. | c₃ ∈ [−4,4] |
| F2 | Section 1.4, "Other points" | The remark on (ρ2) is in Section 1.1.1 of [NS16], not in Section 1.2.1. | corrected |
| F3 | Lemma 2.3, last statement | The proof uses Λ = int B′ and B ⊂ Λ, so B has to lie in the interior of B′. (True in the only application, Lemma 9.1.) | "and B ⊂ int B′" |
| F4 | Section 2.1 | L runs through an arbitrary unbounded set; upper limits over uncountable sets of L need not be measurable (Lemma 5.3, proof of Theorem 5). It is enough to consider sequences. | one sentence |
| F5 | Proof of Proposition 6.4 | Lemma 2.3 is applied with Y = R^m, but on R^m there are infinitely many events in every time interval, so the zero sets before and after the event are not isotopic in R^m. | h may be cut off outside a neighbourhood of the closed cube |
| F6 | Lemma 10.2 | Test functionals depend also on X, by their definition in Section 9.2. | "X, A and a" |
| F7 | Section 8.3 | The balls D_j may accumulate at ∂B₁; then φ is not in C_c²(B₁). | D_j ⊂ B_{1/2} |
| F8 | Section 1.4, "Stationary fields" | The functional central limit theorem of Hirsch and Lachièze-Rey (Ann. Appl. Probab. 2026) is not mentioned; the companion paper [IvL] cites it. | one sentence, one reference |
| F9 | Section 1.4, "Closed manifolds" | The bound n^{4−2/15} is stated in [NS20]. | "see [NS20]" |
| F10 | Abstract | "For the class of all tame ensembles … nothing better than o(L^{2m}) is true" can be read as if o(L^{2m}) held for all of them. By Theorem 4(c) this is false for m ≥ 4, and it is open for m = 2, 3. | "with sufficiently smooth kernels the variance is o(L^{2m}), and in this generality nothing better is true" |
| F11 | Section 1.4, "Unbounded components" | That the change of the number of components in a cube is local is known in R^m ([McA26, Lemma 4.4]); the sheet N094 gives this credit, the paper does not. The sentence also explains why Proposition 7 is needed on a closed manifold. | two sentences |

## 7. Sources, credit, house style

Opened (arXiv versions): [NS16] (Definitions 1–6, Theorems 1–3, Section 1.5.2: the quotation is exact), [NS20], [NS09], [BMM24], [BMM25], [McA26] v2, [Sev24] v2, [Roz17], [CH18] ((4), (5)), [MM15] (Theorem 0.1), [DLM06] (Theorem 3.18′), and the companion paper [IvL] (md5 44aec3703c3846aab39f7dd8218ed8f2). The statements quoted in the paper agree with the sources. Bibliographic data of all published entries compared with Crossref: correct. Search for competing work (arXiv, web, 07:13–07:20 PT): nothing that contains Theorems 1–6. Author line, pdfauthor and Acknowledgments as prescribed; no internal words; "As far as we know" stands before the claim of novelty; no sentence goes beyond the theorems.

## 8. Exact replacements

Each old text occurs exactly once in the audited file. `code_audit2/fixes.diff` contains all of them.

**F1**, old:

```latex
with $c_1,c_2,c_3\in[0,4]$ and $|x'-x|\le\frac r8$
```

new:

```latex
with $c_1,c_2\in[0,4]$, $c_3\in[-4,4]$ and $|x'-x|\le\frac r8$
```

**F2**, old:

```latex
compare the remarks on the condition ($\rho2$) in \cite[Section~1.2.1]{NS16}
```

new:

```latex
compare the remark on the condition ($\rho2$) in \cite[Section~1.1.1]{NS16}
```

**F3a**, old:

```latex
If $B'\supset B$ is another closed ball on which $g$ is regular, then $g$ is good on $B'$ and $j(g;B')=j(g;B)$.
```

new:

```latex
If $B'$ is another closed ball on which $g$ is regular, and $B\subset\inter B'$, then $g$ is good on $B'$ and $j(g;B')=j(g;B)$.
```

**F3b**, old:

```latex
Let $B'\supset B$ be as in the last statement.
```

new:

```latex
Let $B'$ be as in the last statement.
```

**F4**, old:

```latex
Unless something else is said, $C,c>0$ depend only on $X$ and on the constants $A$, $a$ in the hypotheses, and $L\ge L_0$, where $L_0$ depends on the same data.
```

new:

```latex
Unless something else is said, $C,c>0$ depend only on $X$ and on the constants $A$, $a$ in the hypotheses, and $L\ge L_0$, where $L_0$ depends on the same data. It is enough to prove the statements for $L\to\infty$ along sequences; so we may assume that $L$ runs through a countable set. This matters only for the measurability of functions such as $p\mapsto\limsup_{L\to\infty}$.
```

**F5**, old:

```latex
by Lemma~\ref{l:local} with $Y=\R^m$ and $\Lambda=\Lambda_S$; that its hypothesis
```

new:

```latex
by Lemma~\ref{l:local} with $Y=\R^m$ and $\Lambda=\Lambda_S$. (Here one may replace $h$ by a function with compact support that is equal to $h$ near the closed cube; this does not change $N_S$. That the hypothesis of the lemma
```

**F5b**, old:

```latex
on the components contained in $\Lambda_S$ is satisfied is shown in the proof of \cite[Lemma~2.2]{IvL}. So as in Lemma~\ref{l:marks}
```

new:

```latex
on the components contained in $\Lambda_S$ is satisfied is shown in the proof of \cite[Lemma~2.2]{IvL}.) So as in Lemma~\ref{l:marks}
```

**F6**, old:

```latex
The $\cZ_i$, $R'$, $\delta_2$ and $c_0$ depend only on $m$, $A$ and $a$.
```

new:

```latex
The $\cZ_i$, $R'$, $\delta_2$ and $c_0$ depend only on $X$, $A$ and $a$.
```

**F7**, old:

```latex
let $D_j\subset B_1$, $j\ge j_0$, be disjoint balls
```

new:

```latex
let $D_j\subset B_{1/2}$, $j\ge j_0$, be disjoint balls
```

**F8**, old:

```latex
These papers treat all levels. That $\sigma^2>0$
```

new:

```latex
These papers treat all levels. For the Betti numbers of excursion sets Hirsch and Lachi\`eze-Rey \cite{HLR26} proved a functional central limit theorem in intervals of non-critical levels, if the correlations decay rapidly. That $\sigma^2>0$
```

**F8bib**, old:

```latex
\bibitem{Hor68}
```

new:

```latex
\bibitem{HLR26}
C.~Hirsch and R.~Lachi\`eze-Rey, \emph{Functional central limit theorem for topological functionals of Gaussian critical points}, Ann. Appl. Probab. \textbf{36} (2026), no.~5, 4430--4464; arXiv:2411.11429.

\bibitem{Hor68}
```

**F9**, old:

```latex
\cite{NS09} gives $\Var N(f_n)\le Cn^{4-2/15}$, and the concentration theorem
```

new:

```latex
\cite{NS09} gives $\Var N(f_n)\le Cn^{4-2/15}$, see \cite{NS20}, and the concentration theorem
```

**F10**, old:

```latex
For the class of all tame ensembles in the sense of Nazarov and Sodin nothing better than $o(L^{2m})$ is true.
```

new:

```latex
For tame ensembles in the sense of Nazarov and Sodin with sufficiently smooth kernels the variance is $o(L^{2m})$, and in this generality nothing better is true.
```

**F11**, old:

```latex
\emph{Unbounded components.} Proposition~\ref{p:LU} is related to the uniqueness of the unbounded component.
```

new:

```latex
\emph{Unbounded components.} For the number of components contained in a cube in $\R^m$ the change at a critical point is the same for all large cubes \cite[Lemma~4.4]{McA26}. On a closed manifold all components are counted, and for a local change one needs in addition that a saddle does not join two long components. Proposition~\ref{p:LU} is related to the uniqueness of the unbounded component.
```
