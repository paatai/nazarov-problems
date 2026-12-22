Curated by Paata Ivanisvili

# Paper audit 1 of `paper/busemann-petty-revolution/main.tex` (problems N112, N113, N108)

Monday 21 December 2026; started 16:26 PT, this version 17:02 PT. Audited file: `main.tex`, md5 `e8bacca3f96f329899794f1d5bd47236` at the start and
`e8bacca3f96f329899794f1d5bd47236` at the end. All replacements together: `code_audit1/fixes.diff` (md5 `0abac2e211f9383cd9eaa2a1c624485f`).

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL: 0. MAJOR: 0. MINOR: 9.

The three theorems and Proposition 4 are correct as printed, and their proofs are complete. This includes the proofs that only the writer had read: Lemmas 4.2 and 4.3, and Lemmas 5.2,
5.4, 5.5 with the end of the proof of Theorem 3. I re-derived them from scratch and tested their identities numerically. **None of the new proofs has a gap that
affects a result, so none has to be replaced by the one in the blind reconstruction.** One step in Lemma 5.2(c) is used without saying so; it is true and takes one sentence (F9).
The other issues concern the introduction, one remark and the PDF links. F7 is a sentence that is false as printed; no proof uses it.

| Statement | Correct as printed | Proof complete | How checked |
|---|---|---|---|
| Lemma 2.1 (linear invariance) | yes | yes | re-derived, all three constants |
| Section 2.2, (2.1)–(2.5), Lemma 2.2 | yes | yes | re-derived; degenerate pairs checked |
| Lemma 2.3 | yes | yes | re-derived; Monte Carlo for 8 pairs (p,q) |
| Lemma 3.1, Theorem 1 | yes | yes | re-derived; (3.1)–(3.3) numerically |
| Lemma 4.1 | yes | yes | re-derived; (4.2) numerically |
| **Lemmas 4.2, 4.3 (new)**, Theorem 2 | yes | yes | re-derived; (4.4) and the mechanism numerically |
| Lemmas 5.1, 5.3 | yes | yes | re-derived |
| **Lemma 5.2 (new)** | yes | yes, with F9 | re-derived; against Cauchy's formula, with corners, facets, edges |
| **Lemmas 5.4, 5.5 (new)**, Theorem 3 | yes | yes | re-derived; (5.7), (5.10), (5.11) numerically |
| Proposition 4 | yes | yes | re-derived; the equality case against the source |

## 2. The new proofs, re-derived

**Lemma 4.2.** By (4.1) and (4.3), h(φ′) − h(φ) = −c₀(a(φ′) − a(φ))/(a(φ)a(φ′)) ≤ −c(sin²φ′ − sin²φ), because a is bounded above. With the support inequality (2.1) and φ′↓φ
this gives x cos φ − z sin φ ≤ −2c sin φ cos φ. So z > 0, and for x > 0 one gets 1/κ ≥ 1 + 2c sin φ/x. The factor sin φ/x is at least sin(π/4)/R for φ ≥ π/4 and at least cos φ/Z for
φ ≤ π/4, since x ≤ z tan φ. So the bound is uniform. The pairs with φ = π/2 have κ = 0, and those with φ = 0 are excluded by Lemma 2.2. Correct.

**Lemma 4.3.**
- (4.4): G is monotone and continuous on [0,1] and locally Lipschitz inside, hence absolutely continuous. For fixed S ≠ 0 and B the inner integral is the fundamental theorem of
  calculus, and Tonelli's theorem applies because G′ ≥ 0.
- q ≥ 2: b ≥ τ − s² ≥ τ₁/2 and 1 − b ≥ 1 − τ − s² ≥ (1 − τ₂)/2 are right, and the Jacobian 1/(1 − s²) ≥ 1 goes in the right direction. Here p ≥ 2 as well, so the density k exists.
- q = 1: s² ds = τ^{1/2} dτ/(2y^{3/2}) is right. For y ≥ y₁ the interval [τ₁,τ₂] lies in (0,y), and τ/y stays away from 1, where w is singular for n = 3 and zero for n ≥ 5.
- Second use of the equation: φ ≥ β > φ₁ and tan φ ≥ (1−δ)⁻¹ tan β give tan(φ−β) ≥ δ sin β cos β, then −ρ′ ≥ c sin β cos β, then G′ ≥ c on (0, 1−y₁). As P(S² < 1−y₁) > 0, I ≥ c on all of
  (0,1). There is no circularity: Lemma 4.2 is applied first with φ₁ > 0 and only afterwards with φ₁ = 0.

**Lemma 5.2.**
- (a) The supporting line of N_r lies in a supporting hyperplane of N. Its normal ν has the component μ(u,1), μ > 0, in the plane of the section, and by rotation invariance ν′ is a
  nonnegative multiple of sξ + y. So |ν′|s/x = μu and ν_n = μ. This gives s > 0, |ν′| > 0 and v = s/(ux) < 1/u. Uniqueness uses y ≠ 0, that is r > 0. Correct also for n = 3.
- (b) The two volume factors cancel. F_r is differentiable because the support point is unique, and |F_r′| ≤ R_N gives dominated convergence.
- (c) Both monotone limits are right, and 2∫_{|y|<d}(d²−|y|²)^{1/2}dy = ω_{n−1}d^{n−1}. The last claim passes from M_{ΠN} to ΠN; see F9.

**(5.8), (5.9).** They follow from (5.2), and s − ut = ut(κ_N(v) − 1) follows from (5.1). Both x_N > 0 and z_N > 0 on (0,∞) are proved before they are used.

**Lemma 5.4.** Step 1: v ≥ v₁ gives s = uvx ≥ uv₁R_L/4, and v < v₁ gives s² ≥ (9/16 − 1/4)R_L². Step 2: C₁ depends only on L and c; r₀ is chosen after C₁ and v₀ after r₀, and
C₂ = 2C₁ω_{n−2}v₀R_K^{n−1} does not depend on ε and u. Θ(ε) is finite before it is absorbed. For 1 ≤ u ≤ 1/ε, (5.11) is used at 1/u ∈ [ε,1], and Θ(1/u) ≤ Θ(ε). The absorption needs
r₀^{n−2} → 0, that is n ≥ 3. Correct.

**Lemma 5.5.** z_K(u_j)/u_j is bounded, so the left side of (5.8) divided by u_j tends to 0. This gives convergence in L¹ and, along a subsequence, almost everywhere. Strict convexity of L
gives (s_L,t_L) → (0,ζ(r)), hence v_j → ζ(r)/r, and the limit of normals is a normal: ζζ′ = −r almost everywhere. The function r² + ζ² is absolutely continuous, so L is a ball. In the
second case κ_L ≥ 1 bounds z_L(u_j)/u_j, and the roles are exchanged correctly.

**End of the proof of Theorem 3.** The cases u_* = 0, 0 < u_* < ∞, u_* = ∞ are exhaustive. In (ii) and (iii) the new normals satisfy v > 0 and v → 0, as Lemma 5.5 requires. In (iii) the common
limit of s_L and u_j t_L is (R_L² − r²)^{1/2} > 0, so κ_L(v_j) → 1. The supremum of κ_K over (0,∞) is κ*(K), because for a strictly convex body the contact pairs with φ ∈ {0,π/2} are the two
excluded ones.

## 3. The other proofs

- **Theorem 1.** The image measure (3.4) has no atoms, also not at φ = 0 and φ = π/2, and it charges every interval; so M has no segments and no corners. The two chains of inequalities give f(φ₀) ≥ r^{n−1} and ≤ r^{n−1}; for
  φ₀ ∈ {0,π/2} the missing one is replaced by (3.3). For an ellipsoid with half-axes a, b, (3.3) gives a²/b² at both ends, as it must. The uniqueness theorem and K = −K finish the proof.
- **Lemma 4.1.** The three steps are correct with one-sided differences. p ≥ 2 is used for the negative derivative of (χ² − w)^{(p−1)/2}.
- **Lemma 5.3.** R_L = 2ω_{n−2}d_K^{n−2}Z_K is right and equals the volume of the projection of the inscribed cylinder. The case d_K = 0 < e_K is excluded correctly.
- **Proposition 4.** Both exponents in Hölder's inequality are right. [MdP14, Theorem 1.1] needs a positive continuous curvature function and nothing else, and the proof has it.
- **Cylinders.** Π maps (a,b) to (2ω_{n−2}a^{n−2}b, ω_{n−1}a^{n−1}), and Π² multiplies both numbers by ω_{n−1}(2ω_{n−2})^{n−1}a^{(n−1)(n−2)}b^{n−2}. The remark that the cylinder is not a
  minimizer of |ΠK||K|^{1−n} is right in every dimension: its quotient by the value of the ball is 1.08 for n = 3 and increases with n (computed for n ≤ 2000).

## 4. Numerical tests (evidence only; scripts and `results.txt` in `code_audit1/`)

The left sides were computed from the definitions or from Cauchy's formula, not from the formulas under test.

| Test | Result |
|---|---|
| (2.7), and (4.2) for p ≥ 2, against Monte Carlo volumes of sections; 8 pairs (p,q), 3 bodies, one with corners | agreement within the sampling error |
| (4.4), and 1/κ − 1 = 2(h/a) sin φ·I/x for h = 1/a; 6 pairs | relative error ≤ 4·10⁻¹¹ |
| (3.1), (3.2), (3.3); 5 pairs including (1,1) | integrals ≤ 4·10⁻⁹; end values ≤ 8·10⁻⁶ at distance 10⁻³ from the ends |
| (5.2) against Cauchy's formula; 3 smooth bodies, 4 normals, two grids | worst case n = 3: 5·10⁻⁴, then 2·10⁻⁴; n = 4: 8·10⁻⁵, then 8·10⁻⁶; n = 5, 6, 9: ≤ 5·10⁻⁷ on the finer grid |
| (5.2) and Lemma 5.2(c), (d); 60 random polygonal meridians with corners, facets, edges | ≤ 3·10⁻⁵ and ≤ 4·10⁻⁴ |
| v = s/(ux); κ_N(v) = s/(ut); 1/κ_{ΠN}(u) in the range of κ_N | ≤ 6·10⁻⁶; ≤ 6·10⁻⁴; 0 violations in 160 cases |
| the bounds (5.10), (5.11) for general bodies | 0 violations in 1200 cases |
| Lemma 4.3 for K ↦ (IK)°, started with sup κ = 1; 7 pairs, 3 bodies | q ≥ 2: sup κ < 1 after one step. q = 1: for a ball with two caps sup κ = 1 after one step and < 1 after two |
| iteration of Π and of K ↦ (IK)°, started near cylinders, near or at double cones, and at other bodies far from ellipsoids | sup κ/inf κ → 1 (≤ 1.001 at the end) in all 9 and 15 runs; exact cylinders keep their shape under Π |

The test of Lemma 4.3 confirms the remark in Section 1.3 that for bodies of revolution the equation has to be used twice.

## 5. Issues and exact replacements

Every old text occurs exactly once in the file. All replacements together were applied with `patch -p1` to a copy in /tmp; three runs give no errors, warnings, overfull or underfull boxes, and 14 pages.

- **F1 (MINOR), PDF links.** Contrary to `STATUS.md` the compilation gives warnings: pdfTeX reports six times "destination with the same identifier (name{equation.1.1})". The effect is that the links to
  (1.1) lead to (P5) on page 1. Other papers in this folder use the option in the replacement; with it the links are right.
- **F2 (MINOR), missing definition.** "Body of revolution" is in the title and in all theorems but is not defined.
- **F3 (MINOR).** Π is defined for convex bodies only.
- **F4 (MINOR), missing earlier work on Problem 5.** Martini and Mustafaev, Colloq. Math. 127 (2012), Theorem 8: a double cone is never homothetic to its Busemann isoperimetrix. This excludes double cones as
  solutions of (P5), and circular double cones are bodies of revolution. The companion [Iv1] cites this result. I opened the source.
- **F5 (MINOR), scope of [Iv2, Theorem F].** That theorem assumes ΠZ = TZ, not (PΠ). The present text says more than the theorem gives.
- **F6 (MINOR), wrong name, incomplete status.** "Petty's projection inequality" is the name of a different, proved inequality (for the polar projection body). The text means Petty's *conjectured* projection
  inequality. There are also unrefereed 2026 preprints for all convex bodies; [Iv2, §1.2] reports them, and the reader should be told.
- **F7 (MINOR), false sentence.** "A convex body with curvature function c h_N^{−n−1} is an ellipsoid" is false as printed: by definition ΛN has such a curvature function for every N. What is meant, and what
  [MdP14] proves, is that N is an ellipsoid if N itself has this curvature function. Section 6 uses the correct statement.
- **F8 (MINOR), Remark 3.2.** Lemma 2.3 is stated for n ≥ 3, and its density for S is not integrable for n = 2. The remark should say what replaces (2.7).
- **F9 (MINOR), Lemma 5.2(c), last claim.** The proof shows that M_{ΠN} has no segments in its boundary and concludes that ΠN is strictly convex. The equivalence is true but is not stated. Proof: if ν′ ≠ 0 and
  (X,z) ∈ N has the outer normal (ν′,ν_n), then rotating X shows X = |X|ν′/|ν′|; so a boundary segment with this normal lies in a meridian half-plane.

**F1** (line 4)

old:

```
\usepackage[hidelinks]{hyperref}
```

new:

```
\usepackage[hidelinks,hypertexnames=false]{hyperref}
```

**F2** (line 69)

old:

```
Then $K=-K$. The bodies of type $(n-1,1)$ are exactly
```

new:

```
Then $K=-K$. A \emph{body of revolution} is a body that is invariant under all rotations that fix every point of some line, its axis. The bodies of type $(n-1,1)$ are exactly
```

**F3** (line 85)

old:

```
and every origin-symmetric body satisfies $\Pi^2K=4K$.
```

new:

```
and every origin-symmetric convex body satisfies $\Pi^2K=4K$.
```

**F4** (line 115)

old:

```
Equation \eqref{P5} says that $(IK)^\circ$ is a dilate of $K$. Milman,
```

new:

```
Equation \eqref{P5} says that $(IK)^\circ$ is a dilate of $K$, that is, that the unit ball $K$ of a normed space is homothetic to its isoperimetrix for the Busemann measure. Martini and Mustafaev \cite[Theorem~8]{MM12} proved that this is impossible for double cones. Milman,
```

**F4 (bibliography)** (line 614)

old:

```
\bibitem[MS26]{MS26}
```

new:

```
\bibitem[MM12]{MM12} H.~Martini and Z.~Mustafaev, \emph{On unit balls and isoperimetrices in normed spaces}, Colloq. Math. \textbf{127} (2012), no.~1, 133--142.

\bibitem[MS26]{MS26}
```

**F5** (line 119)

old:

```
The strictly convex case was settled there only under additional assumptions on the generating measure \cite[Theorem~F]{PB} and was left open in general \cite[Lemma~S in \S8]{PB}.
```

new:

```
The strictly convex case was settled there only for bodies with $\Pi K=TK$, $T\in GL(3)$, and under additional assumptions on the generating measure \cite[Theorem~F]{PB}; in general it was left open \cite[Lemma~S in \S8]{PB}.
```

**F6** (line 119)

old:

```
Petty's projection inequality for bodies of revolution, with its cases of equality, is the subject of the unrefereed preprint \cite{MS26}. It determines the minimizers of $|\Pi K||K|^{1-n}$ in this class, but not the solutions of \eqref{PP}: the cylinder is a solution and not a minimizer.
```

new:

```
Petty's conjectured projection inequality for bodies of revolution, with its cases of equality, is the subject of the unrefereed preprint \cite{MS26}; for all convex bodies see \cite{CFLXX26} ($n=3$, unrefereed) and the further preprint named in \cite[\S1.2]{PB}. These results concern the minimizers of $|\Pi K||K|^{1-n}$ and do not describe the solutions of \eqref{PP}: the cylinder is a solution and not a minimizer.
```

**F6 (bibliography)** (line 594)

old:

```
\bibitem[Che26]{Che26}
```

new:

```
\bibitem[CFLXX26]{CFLXX26} S.~Chen, Y.~Feng, Y.~Li, D.~Xi and L.~Xu, \emph{Petty's conjectured projection inequality in dimension three}, preprint, 2026; doi:10.5281/zenodo.21828435.

\bibitem[Che26]{Che26}
```

**F6 (label width)** (line 586)

old:

```
\begin{thebibliography}{ANRY21}
```

new:

```
\begin{thebibliography}{CFLXX26}
```

**F7** (line 123)

old:

```
The latter uses that a convex body with curvature function $c\,h_N^{-n-1}$ is an ellipsoid;
```

new:

```
The latter uses that $N$ is an ellipsoid if $N$ itself has the curvature function $c\,h_N^{-n-1}$ with a constant $c>0$;
```

**F8** (line 302)

old:

```
The assumption $n\ge3$ is not used in the proof; for $p=q=1$ it shows that
```

new:

```
The assumption $n\ge3$ is not used in the proof; for $p=q=1$, where \eqref{eq:sec} reads $a(\phi)=G(\sin^2\phi)$, it shows that
```

**F9** (line 467)

old:

```
are, up to symmetries, the only ones that can contain more than one point. This proves the last claim.
```

new:

```
are, up to symmetries, the only ones that can contain more than one point. A body of type $(n-1,1)$ is strictly convex if and only if its meridian section is: by the rotations about the axis, all its points with a given outer normal $(\nu',\nu_n)$, $\nu'\ne0$, lie in one half-plane bounded by the axis. This proves the last claim.
```


## 6. Citations

**Opened and compared:** [ANRY21] (both problems are quoted word for word up to labels; Theorem in §1; the most general sense of (P8) in §2; Petty's Theorem 5.6 and Day as quoted there), [FNRZ11] (quotation correct),
[MSY25] (Theorem 1.1, both quotations in §9.2, Schneider pp. 570–571), [SZ17] (Weil's theorem as stated there; Theorem 1.1), [Iva18], [Iva20] (the inequality, its strictness and the credits to Lutwak 1986 and
Petty 1985 are in §1), [MdP14] (Theorem 1.1; Petty's cases n = 2, C², bodies of revolution are in the introduction), [MS26], [Zha26], [Che26] (abstract and first pages; the identifier hexagon:2611.00401 is right), and the
companions [Iv1] (Theorems E(d), H, Conjecture S) and [Iv2] (Theorems C, F, Lemma S in §8, Proposition 3.1, Corollary 3.5).

**Bibliographic data:** all journal papers agree with Crossref, except that [Pet55] was found only in the reference list of [ANRY21], with which it agrees. **Not opened:** [Sch14], [Gar06], [Pet55], [Pet85], [Bus49], [Lut86], [Wei71],
[Day47], [BP56]. The text quotes them through later sources or for standard facts. The two theorem numbers of [Sch14] are right as far as later sources show: [MS26] cites Theorem 8.1.1 for the uniqueness, and two theses (doi:10.25673/12293, hdl:10803/284792) cite Theorem 7.2.1 for Minkowski's inequality with its equality case.

**Search for earlier work** (arXiv listings; web searches on Problems 5 and 8, on Π²K = cK and on isoperimetrices of normed spaces; Gardner's update of September 2026): nothing that contains Theorem 1, Theorem 2 for odd n or
p, q ≥ 2, or Theorem 3 for strictly convex bodies. The novelty sentence is justified as far as I can tell. The only omission that matters is F4. A preprint of 4 December 2026 (doi:10.5281/zenodo.24842078) still
calls the global form of Problem 5 open. Ortega-Moreno and Schuster (Adv. Math. 392 (2021), 108017) extend the local theorem of [Iva18] to other Minkowski valuations; a citation is possible but not needed.

## 7. Rules and writing

The author line, the PDF metadata and the Acknowledgments sentence are exact, and there is no other mention of tools, companies or e-mail addresses. The abstract claims nothing beyond the theorems. All bibliography entries are
cited, all symbols are defined before use, and no line is overfull. Two remarks without a replacement: the environments `proposition` and `corollary` are declared but not used, and `STATUS.md` should say that the
compilation is free of warnings only after F1.
