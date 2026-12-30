Curated by Paata Ivanisvili

# N054 paper audit, auditor 2: paper/pv-cauchy-level-domains, "A geometric criterion for positive measures with vanishing Cauchy transform"

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue; 3 minor (all about credit and fairness, none touches a proof), 4 cosmetic. Every proof was read line by line and the main steps derived again.
md5 of main.tex: 577053215132a268a13d4be5e21b6be4 (commit f2feac670). Started: Wed Dec 30 12:27:54 AM PST 2026. Finished: Wed Dec 30 12:39:23 AM PST 2026.

## Statements
| Statement | Result |
|---|---|
| Theorem 1.2, Theorem 1.3(a), (b) | VALID |
| Theorem 1.4 (constant 8), Corollary 1.5 | VALID |
| Theorem 1.6, Theorem 1.7 | VALID (1.7: cosmetic Issue 5) |
| Theorem 1.8 | VALID (cosmetic Issue 4) |
| Theorem 2.1 (quoted) | quotations correct (Issue 6: wording) |
| Lemmas 2.2-2.5, 3.1; Prop. 5.1; Lemmas 5.2-5.6; Remarks 5.7, 8.1, 8.2 | VALID |
| Limit displayed in Section 1.6 | VALID, but not new (Issue 1) |
| Sheet, parts (G) and (H) | agree with the paper, correct |

The three proofs that only their author and the integrator had read (Section 4, Section 6.1, Section 7.1) were checked line by line: correct.

## Is Section 1.6 fair?
What it says is true and fair: it calls (K) the equation in other words, says that Theorem 1.2 is empty for purely atomic measures, that (S) is close to the equation for densities, and that no parametrization is given. Three things are missing (Issues 1, 2, 3); without them the result looks larger than it is.

## Issues
**1 (minor, credit; line 176).** For densities the condition is known and is not credited. [Z, Theorem 4]: a positive measure without atoms is a solution if and only if it is a density on a rectifiable set and at almost every point the two one-sided limits of ∇U are opposite. On arcs this is equilibrium together with the S-property of Stahl and of Gonchar-Rakhmanov; [Z] and item (3) of the sheet say so, this paper does not. Insert after "So (S) says that the linear term vanishes.":
```latex
This is known: a positive measure without atoms is a solution if and only if it is a density on a rectifiable set and at almost every point the two one-sided limits of $\nabla U$ are opposite to each other \cite[Theorem~4]{Z}. On smooth arcs this means that $U$ is constant along the arcs and that they have the $S$-property of Stahl \cite{Sta} and of Gonchar and Rakhmanov \cite{GR}; for critical measures see \cite[Lemma~5.14]{MFR}. New is that the symmetry alone implies that $\nu$ is such a density.
```
and add to the bibliography
```latex
\bibitem[GR]{GR}
A.~A.~Gonchar and E.~A.~Rakhmanov, \emph{Equilibrium distributions and degree of rational approximation of analytic functions}, Math. USSR-Sb. \textbf{62} (1989), no.~2, 305--348.
\bibitem[MFR]{MFR}
A.~Mart\'inez-Finkelshtein and E.~A.~Rakhmanov, \emph{Critical measures, quadratic differentials, and weak limits of zeros of Stieltjes polynomials}, Comm. Math. Phys. \textbf{302} (2011), no.~1, 53--111; arXiv:0902.0193.
\bibitem[Sta]{Sta}
H.~Stahl, \emph{The structure of extremal domains associated with an analytic function}, Complex Variables Theory Appl. \textbf{4} (1985), no.~4, 339--354.
```
**2 (minor; line 180).** "For them there is a criterion of a different kind" sounds as if it were for complex measures only. The criterion of [A, Theorem 1.1] holds for every finite complex measure without a hypothesis, so also for the positive measures of this paper. Replace the last two sentences of Section 1.6 by
```latex
The proof uses that $U$ is subharmonic, and so it does not apply to complex measures. There is a second criterion, through the square of the Cauchy transform: \cite[Theorem~3]{S} for densities on rectifiable sets, and \cite[Theorem~1.1]{A} for all finite complex measures. It applies in particular to the positive measures of this paper, and there, too, the structure of $\nu$ is a conclusion.
```
**3 (minor; lines 170 and 45).** (a) One of the panel readers says it openly, the paper does not: for a given measure (S) is not easier to check than the equation. Insert after "and not a list of the solutions." the sentence "We do not claim that the test is easier to carry out than the equation." (b) The abstract presents the condition at the atoms as a geometric property only. Replace "and every atom is asymptotically the conformal centre of its cell." by "and every atom is asymptotically the conformal centre of its cell (this second property is the equation at the atom in geometric form)."

**4 (cosmetic; line 620).** From |e^{ϱ+iψ} - 1| <= Cy one gets ϱ + |ψ| <= Cy only if ψ -> 0, and not to another multiple of 2π. Replace "and $\varrho+|\psi|\le Cy$ for small $y$." by
```latex
Since $\Lambda(0)<\infty$, dominated convergence gives $\varrho(y)\to0$ and $|\psi(y)|\le\int\frac{|\varphi(t)|}{|t|}\,\frac{|t|\,y}{t^2+y^2}\,dt\to0$. Hence $\varrho+|\psi|\le Cy$ for small $y$.
```
(and end the sentence before it after "$|e^{\varrho+i\psi}-1|\le Cy$").

**5 (cosmetic; line 570).** No reason is given why $\gamma_k$ is simple. Add after "close to the segment": "; it is simple, because $I(-w)=-I(w)$ and $I(2\pi-w)=2\pi-I(w)$".

**6 (cosmetic; line 210).** Tolsa's theorems have the hypothesis almost everywhere, and in two separate forms. Write "for measures it is due to Tolsa, if $\sup_r|C_r\nu|<\infty$ almost everywhere \cite[Theorem~1.1]{To} or $C_r\nu(x)=o(\nu(B(x,r))/r)$ almost everywhere \cite[Theorem~1.3]{To}".

**7 (cosmetic; lines 26, 30).** The macros `\cC` and `\diam` are never used. Delete them.

## Optional improvement
Section 1.6, "does not tell which sets carry a solution": add what is known, namely on a line exactly the Borel sets of positive length, and for complex measures exactly the sets that are not purely unrectifiable [S, Theorem 4].

## Sources, formal points, scope
- Opened: [JN], [MPV] (arXiv sources; both quotations verbatim), [S], [Z], [A] (statements, numbering, the set X(ν)), panel votes A2, B2, C2 (first part of each). Abstract or excerpts only: [MM] (it covers every finite Borel measure and every rectifiable curve, as needed in Section 1.6), [To]. Not opened: [Ha], [Og], [BF], [Ho], [Ma], [Ra], [ON], [St], [TV], [AD]; [MFR, Lemma 5.14] and [GR], [Sta] as quoted in [Z] (final paper).
- First page, pdfauthor, acknowledgments sentence, no e-mail addresses, no undefined references or citations, bookmarks right, 15 pages, 17 references: ok. Not compiled (no LaTeX on this machine).
- Sheet: read (G), (H), the status line, the credits of (G), (H), item (3), the open list. The other parts were not audited.
- I did not open the report of auditor 1, nor the audits and the blind reconstruction of the target.

---
# Working log
## Section 1, statements (saved 00:29 PT)
- κ(D,z) = ∂log ϱ(z): from log ϱ(f(ζ)) = Re log f'(ζ) + log(1-|ζ|^2): ok.
- Theorem 1.3(b): U_r = m log|w-z| + h, h harmonic in |w-z| < r, 2∂h(z) = C_rν(z); m log|(f(ζ)-z)/ζ| = t - h(f(ζ)); derivative at 0: a_2/a_1^2 = -C_rν(z)/m = κ: ok.
- Theorem 1.4, constant: boundary radius a_1 + Re(a_2e^{iθ}), symmetric difference 8a_1|a_2|: ok.
- Corollary 1.5: at an atom (m/h)·(8|C|/m)·h = 8|C|; at the other points ν(B(x,h))/h is bounded for solutions: consistent.
- h_t(x) -> 0: maximum principle for U: ok.

## Sections 2 and 3 (saved 00:30 PT)
- Lemma 2.2: the three ranges of |w|, averaging over R ∈ [ϱ,2ϱ] (the lower bound depends on R only, not on z): bounded, ok; simply connected by the maximum principle; U(x) = -∞ excluded in (b): ok.
- Lemma 2.3: h lower semicontinuous, left-continuity, rational t suffice, L ∈ N suffices because a_L increases with L, Egorov for functions monotone in η: ok.
- Lemma 2.4: Hartogs on Q; h^k bounded above by Liouville; (2p_k - Q) \ D^k; maximum principle on 2p - D: ok.
- Lemma 2.5: Step 1 (winding number, D simply connected); Step 2 (z_0 not isolated in ∂D; {u<s} ∩ V = D_s ∩ V; identity theorem on Ω; both cases of Σ); Step 3 (R_{2p-q} = R_pR_qR_p; closedness): ok; μ = (c/π)H^1: ok.
- Lemma 3.1: cells exist; f^{-1} = (y-z)e^{H/m}; inverse series: ok.

## Section 4, Section 5.1, and the limit in Section 1.6 (saved 00:30 PT)
- Section 4: Z ⊂ X(ν), μ°(Z) = 0, ν - σ singular to σ (atoms; outside X(ν); μ°), (ν-σ)(B)/r -> 0 σ-a.e.; v_r = ∫log|1-y/w|dν_{x,r}; sign Re(y C_{Rr}ν(x)); ∫log|1-y/(sτ)|ds = π dist(y,ℓ); D^r versus P; h_t(x)/r -> b = 1/(πg): ok.
- Limit in Section 1.6: follows from this computation, because the only place where C(ν)(x) = 0 is used is C_{Rr}ν(x) -> 0: ok. The limit function π g dist(y,ℓ) + Re(y c) is convex, so its sublevel sets are connected; for c ≠ 0 they are a strip off centre, an angle or a set containing a half-plane, never symmetric about 0. So "(S) says that the linear term vanishes" is correct.
- Reduction to Prop. 5.1: ok (upper density of ν finite H^1-a.e. on Γ_i).
- Lemma 5.2: ν_k(B(0,R)) <= CKR^{5/2}, tail |w|^{-3}: R^{-1/2}; β_k^1 = -r_kC_{r_k}ν(x_k)/N_k, γ_k^1; case μ = 0: ok.
- Lemma 5.3: b_i unbounded from limsup ν(B)/r^2 > 0; both ranges of j: ok.

## Sections 5.2 to 5.4 (saved 00:31 PT)
- Order of choices: ε; F_0 (Lemma 2.3); F_1 ⊃ F_2 ⊃ F_3 (density + Egorov), ν(B \ F_3) < 4ε; K from Lemma 5.3 for F_0; r_0 for 3K and η = 1/100; then arbitrary η with 3K: consistent. Lemmas 5.4-5.6 are for every fixed K, so the numbers K' are allowed.
- Lemma 5.4: S from F_0, supp λ ⊂ S by density at F_1 and doubling; every p ∈ S is a limit of points of F_0, so Lemma 2.4 applies; c > 0 if S' ≠ {0}: for μ = 0, u = Re(γy^2)+const is even but Re(γ(y+2l)^2 - γy^2) = Re(4lγy + 4l^2γ) is not 0: ok. Case (C): λ(B(0,1)) = 1, β_k^1 -> 0 by evenness, c > 0: ok.
- Lemma 5.5: 1/(1+θ) + 1/(1+θ)^2 = 1.97 > 1; d' <= ϱ_k/20 for large k; r_k = 16 r~_k >= 8r_k*, so r_k* < s/8 <= ϱ_k/20; iteration with 64: exponent log(1+θ)/log 64 < θ; m_k <= 2ν(B(x_k',0.4ϱ_k)); K' independent of k; λ(B(0,R)) <= 2R^θ excludes (B), (C); in (A) the radii are r_k/2 and r_k/128: ok.
- Lemma 5.6: case (A) with a diagonal sequence δ_k; case (B): x_k' ∈ F_2 near a, ϱ_k = (l/2)r_k, K' depends on K, l, λ({a}) only: ok.
- 5.4: 2^{-5/2}/0.49 = 0.361 <= 1; 1/0.49 <= 3: ok. Remark 5.7: ok.

## Section 6 (saved 00:32 PT)
- U = φ + H with q(ζ) = log|1-ζ| + Re ζ; ω(ϱ) -> 0; q <= 2|ζ|; ∫_{|y|<=2ϱ}|q(y/w)| <= Cϱ^3/|w| (|w| < 4ϱ: |w|^2(ϱ/|w|)^3), Cϱ^4/|w|^2 (|w| >= 4ϱ): ok.
- Lower bound: star-shaped set below the level t - Cϱω(ϱ); (6.3): ok. D_t ⊂ B(0,2ϱ): continuum K, cap K >= ϱ/8, Frostman, log(8ϱ·8/ϱ) = log 64; ν(0<|w|<4ϱ) <= 4ϱω(ϱ): contradiction, ok.
- T: Fubini over [-s-1,-s], Chebyshev, ϱ_s <= e^{1/m}ϱ(t): ok. Constant: (1/2)·4(ϱ^3/m)·4|c| = 8|c|ϱ^3/m: ok.
- Corollary 1.5: h_t/ϱ -> 1, L >= 3 covers D_t and -D_t, a_L <= a_3 up to the constant 1 for L < 3: ok.

## Section 7 (saved 00:33 PT)
- 7.1: finite systems (also complex points); extreme indices n-1, n; f <= m^2/4, gap >= 4m_am_b/m^2; neighbours fixed for large n; dominated convergence with m_k/d_j; isolated points: ok.
- 7.2: Λ onto for small ϱ, b with Σ b_{jq}ω^{-q} = c_j + O(ϱM), so |b| <= M/2 for M large, then ϱ small: ok. 4J data = 4J coefficients, invertible at λ = 0: ok. F dz = ± iG_k dw; I(π) = π from the contour integral; density (a_k/π)dI, mass a_k: ok. Boundary values F_+ + F_- = 0: ok. e_j(0,a) = c_j + (Λa)_j, implicit function theorem over R: ok; a(λ) real and positive: ok.
- "simple arc": true, reason missing: I is odd and I(2π-w) = 2π - I(w), so w and w' with cos w = cos w' cannot both have I in [0,π] unless w = w' (cosmetic).

## Section 8 (saved 00:34 PT)
- (8.1) sign: F = -C(ν) + iπg; ξ_0 = 1 on (0,∞) belongs to -m/z; monotone convergence gives (i); second formula with log(z/(z-x)): ok. Converse: -zF -> m by dominated convergence: ok. Density, mass m e^{-Λ(x)}: ok.
- Equivalence: no singular part except atoms by Theorem 2.1 (rectifiable densities on R are absolutely continuous): ok; ν_* - ν singular without atoms, (iii) <= m: ok.
- Balance: -iyF(iy) = m_0 + iyG; yP = m_0(e^ϱ cos ψ - 1); both Fubini integrals; J: ok. One step needs a reason: from |e^{ϱ+iψ} - 1| <= Cy one gets ϱ + |ψ| <= Cy only if ψ -> 0 and not to 2πk; true, because |ψ(y)| <= ∫(|φ|/|t|)·|t|y/(t^2+y^2) dt -> 0 (Λ(0) < ∞).
- Remark 8.1: branch -ab at 0, residue e/(ab), signs on the five gaps give F as stated: ok. Remark 8.2: log(sinh π/π), Σ2^k/(1+k^2), Λ(x) = ∞ for x ≠ 0, evenness: ok.

## Quotations and literature (saved 00:35 PT)
- [JN, Section 1.2] and [MPV] ("... with little effort"): verbatim (arXiv sources opened). [TV], [MPV] (integrable maximal function; examples; comb-like domains with C^μ ∈ H^1_loc): described correctly.
- [S, Theorem 2], [Z, Theorem 1]: numbers, hypotheses and the set X(ν) agree with the use in Theorem 2.1; both papers are final. (S, Z number theorems and corollaries separately.)

## My view of Section 1.6, written before opening the panel votes
(1) Fair on the atoms: (K) is called the equation in other words, and purely atomic measures are named as the case without content. (2) Fair on densities: (S) is the vanishing of the linear term; correct (see above). (3) Fair: the content is "balanced implies rectifiable, finite density, principal value exists". (4) Missing: the criterion of [S, Theorem 3] and [A, Theorem 1.1] holds for ALL finite complex measures, so also for positive ones; the text presents it as something for complex measures only ("For them there is a criterion of a different kind"). (5) Missing: whether the test is ever easier than the equation. (6) The abstract does not say that the second property is a reformulation.

## Sheet, panel votes, numerics (saved 00:36 PT)
- Sheet (G)(a)-(d), (H)(a)-(c): definitions, hypotheses and constants agree with Theorems 1.2-1.8; ∇U is the conjugate of 𝒞ν: ok. The expansion of U on the sheet is the limit of Section 1.6. (H)(d) is not in the paper; the sheet says who checked it.
- Panel votes A2, B2, C2 read after my own view (first 60 lines each): they support points (4), (5).
- Numerics: Remark 8.1 with a=1, b=2, e=0.3: density formula exact to 3e-9, atom 0.15, total mass 1. Theorem 1.4: 3.8384, 3.8386, 3.8386 against 8|c|/m = 3.8387. Limit of Section 1.6 for a density on a parabola arc with C(ν)(0) = -1.31+1.75i: error 0.087, 0.044, 0.022 for r = 0.02, 0.01, 0.005.
