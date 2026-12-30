Curated by Paata Ivanisvili

# Paper audit 2: paper/positivity-volume-smooth/main.tex (N084, part (b))

**Verdict: ACCEPT WITH FIXES.** Theorem 1.1, Corollary 1.2, Theorem 4.2 and Proposition 11.1 are proved as printed. Fatal issues: 0. Major issues: 0. Minor issues: 3 (one incomplete credit, one imprecise quotation of a hypothesis, one incomplete remark on the literature). Cosmetic issues: 5. No fix touches a proof or a constant.

md5 of the main.tex that was read: 5d2ea16e4e096da46c2e8eec0a7229fc (commit 8ecfac459). Started 29 December 2026, 19:14 PT.

Order of reading: end to beginning (main theorem and its deduction; realization part; stratified profile; abstract, introduction, credits, references). Not opened before this audit was written: reader_report_part1.md, reader_report_part2.md, targets/positivity-volume-smooth/, and the report of the other auditor.

## Table of statements

| Step | What was checked | Result |
|---|---|---|
| Thm 1.1 from Prop 11.1 (Sect. 17) | nested balls for a complete metric on the space of tensors, order "metric first, then N_j", limit metric, c = c_V/84 (needs N_j > 2^{20.5}) | OK |
| Lemma 17.1 (persistence) | convergence of simple eigenvalue and eigenfunction, a.e. convergence of indicator functions, strict inequality | OK |
| Sect. 16.3 (Prop 11.1) | order Γ, B; k, P; J, D′; D = D′+Γ; κ; N. V ≤ C_V N^{-c_V/40} → N^{-c_V/41} | OK |
| Lemma 16.1 (zero, volume) | Harnack in B(y_1,ϱ/4), gradient estimate, 2N^{2+2Γ} against N^{2Γ+5}/4; radius Nϱ_N/s_∘ = 1/8 | OK |
| Lemma 16.2, Prop 16.3 (simplicity) | rank argument; f''=0 from ∂_r; b_K(v,v) = (n−2)/(n−1)·∫χ·abs(p)⁴; weak limit | OK |
| Sect. 15 (exact correction) | (15.2), powers of W cancel, fixed point, (15.5), det A = σ_1^{n-2}, C^k bound N^{k-m} | OK |
| Lemma 14.1 (positive solution in the tube) | barrier 1+2(16s²−N²r²), μ_1 > 0, 1 ≤ v_0 ≤ 9/8, distance to the boundary | OK |
| Sect. 14.2, Lemma 14.2 | Γ−6 = n(5n+10)+2; cut-off at d_N; collar factor e^{−(log N)²/2}; (d) three parts of W, three exceptional cases | OK |
| Prop 14.3 (small ball) | exponents recomputed: nm+(n+1)(Γ+1−B′) = −1; B = B(n); cover islands / 𝔯 > t_3 / 𝓔∖𝓔_1 / 𝓔_1 leaves out no point | OK |
| Lemmas 13.1–13.3 (regular waves) | identities, right inverse, residual, Gaussian gain (Kμ)^{−m/2}, cut-off at abs(X) ~ R_1μ costs e^{−cKμ³} | OK |
| Lemmas 13.4, 13.5 (saddle waves) | telescoping sums, degrees 3d+2, order J_2, J_3, then κ_0; quadratic form ≥ c_0/4 | OK |
| Prop 13.6 | powers of N in (W1), (W2); both determinants; (W4) | OK |
| Sect. 12 (envelope, Lemmas 12.1–12.3) | T with G = TᵗT, (12.5), Hessian on the round sphere, normal argument at ∂I_i, all powers of N in Cases A, B, C | OK |
| Sect. 10.3 (P1)–(P4) | δ = τ^{1/5}; cubes near islands at distance ≥ δ; lower bound of abs(∇φ) on B(y,τ/2) also inside islands; three kinds of final cubes, boundary points; constants independent of τ | OK |
| Lemma 10.1 (derivatives) | highest order: factor 2q_c² ≤ 1/2 (corrugation), (4K_k+P_k)ρ_0/c_1 ≤ K_k/2+P_k (island, also next to the saddle) | OK |
| Sect. 10.1 (iteration, (10.1), (10.2)) | J ≤ 2+log_2(1/δ), sum for j = 0, vol(Ω) ≤ Cδ^{ε/14}, inheritance of A_Qℓ_Q^{-2} ≥ 1/2, A_Qℓ_Q ≤ 2 | OK |
| Remark 10.2 (n = 2) | Green's formula, mass 2π(1/2−8^{1/2}/16), L^{3/2} bound, Hölder | OK |
| Lemma 9.1 (potential), Sect. 9.1, 9.2 | cells: s^{ε/16}2^{ε/14}, ridges: exponent 2+23/112 < 5/2; order s_0, then ε; Case 2 with 2/3+1/14 < 1 | OK |
| Lemmas 8.1, 8.2 (Whitney cubes) | parent not admissible, ω small in both regimes, s_W = (ηω)^{2/3} | OK |
| Lemma 7.1 (island) | (7.4), (7.5) by hand and with random data for n = 3, 4, 5 (minimum 0.497 inside, 0.96 in the annulus, needed 0.25); critical points; (I1)–(I5) | OK |
| Lemma 6.1 (corrugation) | all exponents recomputed: 2, 35/16, 31/16, 13/8 > 3/2; 49/16 > 3; 35/8 < 9/2; 9/8 < 21/16 | OK |
| Lemma 5.1, (5.1), (5.2) | s ≤ 1/(64n) is exactly what is needed | OK |

## Issues

No fatal issue, no major issue. Three minor ones (1–3), five cosmetic ones (4–8). Line numbers of main.tex, md5 as above.

**1. Minor (credit). Section 1.4, lines 135–136 and 141.** The list of what is taken from [2, 3] omits the starting point of the construction. The function w_N = Re(x_1+ix_2)^N on the round sphere, the replacement of its envelope N log r inside a tube {r < t} by a larger envelope, the crossing of the two envelopes at r = t, and the round metric outside a slightly larger tube are all in [2, Section 2.5, Prop. 2.6 and Section 3] (there on S³, with N(log t + r² − t²) before the corrugations); [3, Section 2.2] starts from the same function on S⁴. Section 2.4 of the paper introduces this without a reference, and line 141 lists "the envelope r^{1/2} near a sphere of codimension two" as new. New is the choice of the envelope, not the scheme. Insert before line 136 (first item of the list):

```latex
\item the \emph{starting point}: the eigenfunctions $\re(x_1+ix_2)^N$ of the round sphere. In a tube $\{r<t\}$ about the sphere $\{r=0\}$, where $r=|x_1+ix_2|$, their envelope $r^N$ is replaced by a larger one, the two envelopes cross at $r=t$, and the metric stays round outside a slightly larger tube;
```

and in line 141 replace "the envelope $r^{1/2}$ near a sphere of codimension two, which produces a large parameter at the scale of the wavelength (Section~\ref{s:envelope});" by

```latex
the envelope $N(\log t-1+(r/t)^{1/2})$ in the tube, which produces a large parameter at the scale of the wavelength (Section~\ref{s:envelope}; in \cite[Proposition~2.6]{A1} the envelope in the tube is $N(\log t+r^2-t^2)$ before the corrugations);
```

(The sheet N084, paragraph "Credit" of Theorem 3, has the same omission: add "the starting function $\operatorname{Re}(x_1+ix_2)^N$ with a larger envelope inside a tube" to the list of what is taken over.)

**2. Minor. Section 18.1, line 1324.** Mangoubi's inequality (5.1) is stated and proved for a ball centred at a zero of f; for such a ball the doubling exponent of the same ball enters. The paper states it for all small balls. Also the remark in parentheses is incomplete: after passing to a smaller ball one needs the bound for the doubling exponent of the smaller ball. Replace the two sentences "Mangoubi's bound … constant factor.)" by

```latex
Mangoubi's bound \eqref{eq:mangoubi} follows from a bound in terms of the doubling exponent: if $f$ vanishes at the centre of $D$ and the radius of $D$ is at most a small multiple of $\lambda^{-1/2}$, then the fraction \eqref{eq:fraction} is at least $a\max(\beta(D,f),3)^{1-n}$ \cite[(5.1)]{Ma}. (If $\frac1{128}$ is not a small enough multiple, one applies this to a smaller ball $D'$ with the same centre. The fraction for $D$ is at least a constant times the fraction for $D'$, and the proof of the bound for the doubling exponent given above works for $D'$ as well.)
```

**3. Minor (literature). Section 1.3, "Single nodal domains", line 127.** "see also \cite{Ch}" does not say that [6, Theorem 1.1] improves the quoted bound; and the last statement holds only for large j (its constant depends on the metric). Replace "Every nodal domain contains … \cite{Ch}." and "So a positive nodal domain … outside." by

```latex
Every nodal domain contains a ball of radius $a\lambda^{-1/2}(\log\lambda)^{-(n-2)/2}$ about each point at which $|f|$ attains its maximum in the domain \cite[Theorem~1.1]{CM}. According to the preprint \cite[Theorem~1.1]{Ch} the radius can be improved to $a\lambda^{-1/2}(\log\log\lambda)^{-1/2}$ for $n=3$ and to $a\lambda^{-1/2}(\log\lambda)^{-(n-3)/2}$ for $n\ge4$.
```
```latex
So, for large $j$, a positive nodal domain that meets $D_j$ is thin inside $D_j$ and has its maximum outside.
```

**4. Cosmetic. Section 1.2, line 104.** "all metric balls $D$ in which $f$ has a zero in $\frac12D$" → "all metric balls $D$ such that $f$ has a zero in $\frac12D$".

**5. Cosmetic. Section 1.2, line 110.** The statement of Theorem 1.1 does not say that g = g_* somewhere, so "the metrics of Theorem 1.1" cannot have this property. Replace "The metrics of Theorem~\ref{thm:main} coincide with $g_*$ on a non-empty open set, and the eigenvalues $\lambda_j$ in the proof are simple." and "Hence the metrics of Theorem~\ref{thm:main} are not real-analytic, and" by

```latex
The metrics that we construct in the proof of Theorem~\ref{thm:main} coincide with $g_*$ on $\{r\ge\frac13\}$, where $r$ is the distance from a fixed linear subspace of codimension two in $\R^{n+1}$, and their eigenvalues $\lambda_j$ are simple.
```
```latex
Hence these metrics are not real-analytic, and
```

**6. Cosmetic. Section 2.2, line 160.** "The waves whose supports reach into the island are not larger than $e^{H\varphi_I}$ there, so they do not change the sign." They are bounded only up to a power of the frequency (Lemma 14.2(a): N^{Γ−6}e^{Φ_i}). Replace by

```latex
On the island the sum of the waves whose supports reach into it is at most $e^{H\varphi_I}$ times a power of the frequency that is much smaller than $M$, so it does not change the sign.
```

**7. Cosmetic. Lemma 12.3, Case A, line 823.** The reason given ("in the units of $y$ …") makes no sense for z outside the chart, and ϱ = c_4(s_∘/N)|y′| only where ω = 1. Replace the sentence "For small $c_4$ the ball … at most $4c_4|y'|$." by

```latex
For small $c_4$ the ball $B_g(z,2\varrho)$ does not meet $\{y\in Q_0\}$. This is clear if $z$ is not in the set $\{|x|<\frac1{20}\}$, because $\{y\in Q_0\}$ is contained in $\{|x|\le C/N\}$ and $\varrho\le c_4$. Otherwise $\rr(z)=(s_\circ/N)|y'|$, the distance from $y$ to $Q_0$ is at least $\frac13|y'|$ in the units of $y$, and the radius of the ball is at most $4c_4|y'|$.
```

**8. Cosmetic. Section 11.1, line 655.** "In the whole of Part 2, $\nabla$, $\dv$ and norms of gradients belong to the metric under consideration": in Lemmas 12.2, 12.3, 13.5 the derivatives of the profile are Euclidean. Add at the end of the sentence

```latex
; only the derivatives of the profile $\varphi$ are always taken in the Euclidean coordinates $y$
```

## Optional improvements (not required)

1. Section 1.3, "Metrics made for given eigenfunctions": the first example of one smooth metric (on the two-dimensional torus) with a prescribed property of infinitely many eigenfunctions is due to D. Jakobson and N. Nadirashvili, *Eigenfunctions with few critical points*, J. Differential Geom. 53 (1999), 177–182 (quoted in [4]). It could be mentioned before [4].
2. Section 1.3: [23, p. 4] names two earlier papers on global quasi-symmetry (Nadirashvili 1991; Jakobson and Nadirashvili, *Quasi-symmetry of L^p norms of eigenfunctions*, Comm. Anal. Geom. 10 (2002), 397–408). One sentence would help the reader, because the present theorem is about the local question only.
3. Section 1.4: the waves at the saddle points. In [2, Prop. 2.6] and [3, Lemma 4.1] critical points of the envelope occur as well, but there the Hessian of the envelope is moderate at the scale of the wavelength, and the usual waves work. Here HA_k → ∞ in the units in which the wavelength is fixed. One half-sentence would make clear what is new.
4. Section 4: a sanity check for the reader. If S_φ ≥ 0, then h(r) = max of φ over the closed ball B(y,r) is a convex function of log r (at a maximum point D²φ(v,v) ≤ h′/r for all tangential v, and h″ ≥ D²φ(ν,ν)). This is the property that the monotonicity of the frequency forces for (1/H) log|u|. So the inequality for S_φ is also close to necessary.
5. Section 18.2(3): bounds for nodal sets for Gevrey and quasi-analytic metrics are in H. Hezari, Comm. Math. Phys. 404 (2023), 1341–1359.

## The order of the constants, written out (second pass)

Part 1. C_0, a, R, δ_0 → C, C_k of (R1)–(R4), s_*, s_2 → s_0 (Case 1 of Lemma 9.1 for all ε ≤ 1/100 at once), s_00, S_1 (finite) → c_1, C_2, C_3(s_1), P_k(·), c_0 = min(2/5, c_1/C_2) → ρ′ = min(c_1/8, 1/C_2), 𝖪, ρ_0, C of (W1), c of (W2), ρ_1 → D(n), ε → K_3, K_4, … (K_k from C_k, P_k(K_i, i < k), c_1, ρ_0) → C_j → τ_* (uses K_3 only). No constant depends on δ, τ, the generation j or the number of islands: (10.3) reproduces itself with the same K_k because the highest derivative gets a factor ≤ 1/2, and c_1, C_2, 𝖪, ρ_0 belong to the finite set S_1.

Part 2. η_0, Γ, B (n only) → g, t_i, t → c_3 (from C_2 of the profile), c_4 (from c_3, g, t_4−t_3), K̄_j → k, P → J(n,k), D′(n,k,P,B,Γ), D = D′+Γ → J_2, J_3 (from D+3J+10), then κ → ε = κ/2, D_0 ≥ (D+3J+10)/κ, J_1, L, R_1, K_0 → N. Powers of N that carry the fineness τ = N^{−1/40}: Hτ² ≥ N^{9/20}/4 (collars), Kμ³ ≥ cHτ⁹ ≥ cN^{11/40} (waves), H²τ⁶ ≥ cN^{17/20}, Nτ² = N^{19/20}. In all four places the constants c are independent of τ.

## Sources, formal points, sheet

- Opened and compared at the quoted places: [23] (Theorems 1.4, 1.5, (1.3), §7.4: quotation verbatim), [19] (Theorem 1.2, (5.1)), [7], [6], [10] §4.3.3 (verbatim), [22] version 4 §3.1.2 and version 5, [25] Prop. 2, [21] §1.1 and Theorem 1.3, [26], [15], [16], [17], [4], [9], [5], [20]. Crossref data of all entries with a DOI agree with the bibliography.
- [2] and [3] could be opened (the DOI record names a public source folder; the md5 sums of the PDFs are those of the two earlier checks of this project). All quoted numbers are right: [2] Lemma 2.4, Sections 3, 4, 5, 6, Lemma 3.4; [3] Sections 3, 4, Lemma 5.1. The statement "false for smooth metrics if n ≥ 3" is in [2, p. 3] (products with S³). Only the credit in issue 1 is incomplete.
- Not opened: [8], [24], [1], [11] (theorem numbers 8.20 and 8.32 agree with my memory).
- First page, pdfauthor, acknowledgments, names, e-mail addresses, references: in order. No undefined or unused citation. The PDF is the one produced by main.tex.
- Sheet N084: Theorem 3 there is Theorem 1.1 of the paper, with the same constants; the bounds for α_n agree. One addition is proposed in issue 1.

## Log

- 19:31 PT: first complete pass (end to beginning) finished: no fatal or major issue found so far. Next: second pass, sources, text of the introduction.
- 19:41 PT: own tests (programs in /tmp, not kept): (15.2), (15.5), the relation for σ_1 and det A symbolically; exponents of Prop 14.3 symbolically; right inverse of Lemma 13.4 for n = 3, 4; the whole wave construction of Lemmas 13.1–13.3 in exact arithmetic for a curved metric (n = 3, L = 5, b = 3/5): all residual orders vanish, values and gradients at 0 as in (13.2); Lemma 7.1 with random data. PDF rebuilt from main.tex: no warnings, text identical with the PDF in the folder. References: Crossref data of all entries with a DOI agree; arXiv texts opened at the quoted places.
- 19:46 PT: verdict written. Up to here none of the excluded files was opened.
- 19:47 PT: all replacement texts of issues 1–8 were inserted in a copy (in /tmp); the copy compiles without errors, warnings or overfull boxes (32 pages).

## Addendum (written after the verdict; the excluded files were opened only now)

- `reader_report_part1.md` and `reader_report_part2.md` refer to the first version. I compared all their replacement texts with the present main.tex by a program: all 19 + 13 numbered items are carried out word by word; the hints H2 and H5 are carried out in other words. Hint H8 is carried out only in part: the clause "The bound for the doubling exponent is the same" is missing. This is the second half of my issue 2.
- `targets/positivity-volume-smooth/AUDIT.md`: the list "Which proof is used in the paper" agrees with what I found; no item of it changes the verdict. Issue 1 (credit for the starting point), the wrong hypothesis in issue 2 (centre of the ball) and issue 3 are not in any of these files.
- The report of the other auditor was not opened.
