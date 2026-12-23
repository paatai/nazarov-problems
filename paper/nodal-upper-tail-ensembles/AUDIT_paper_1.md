Curated by Paata Ivanisvili

# Paper audit 1 — paper/nodal-upper-tail-ensembles (Monday 21 December 2026)

- Started at 16:31 PT with `main.tex` md5 f55812c92eba710290c4a847da39e6a7.
- **Version audited: `main.tex` md5 7199db3f69ac2814d0de4dc5b2ff8d08**, final since 16:36 PT, as in `STATUS.md`. It differs from the first version only in the sentence on [Sod16] in §1.1 with its
  reference and in the sentence on bounded L in §2.1; the whole text was read again in this version.
- `main.pdf` md5 c9f43f13748c4a4ebf81a80042dcd9cd is the output of this source (22 pages, text identical to my own build, no warnings, no overfull lines).

## Overall verdict: ACCEPT WITH FIXES — FATAL 0, MAJOR 0, MINOR 11

All theorems are correct as printed, and the assembled proof is complete. I derived every step again from the definitions. The fixes concern credit, the scope of some sentences, and notation; no proof
changes, except that the proof of Proposition 1.5 is carried out for every level (M2), as the text around it needs. No statement has to be removed.

`code_audit1/fixes.diff` contains all replacements. It was tested on a copy: `patch -p1` applies, and four pdflatex passes give 22 pages without warnings.

## 1. Verdict for every numbered statement

| Statement | Verdict | What was checked |
|---|---|---|
| Theorem 1.1 | VALID | §7.4 line by line; P(A) ≥ p/2 with p independent of L; the constants are chosen in a possible order (s, then C₀, M, β, μ, ε₁); 6ηV in total |
| Theorem 1.2 | VALID | §7.5; p′ ≥ η²/C₁₂ also if E N < ηV (then p′ = 1, and C₁₂ ≥ 1 is used); loss 6ηV; speed V, for general coefficients |
| Corollary 1.3 | VALID | from Theorems 1.1, 1.2 and the means; flat ensembles satisfy (T), (S) for large T; the band contains all integers of [α₁T, α₂T], α < α₁ < α₂ < 1 |
| Theorem 1.4 | VALID | §6.3; outer probability, overlap k₀, both caps in (K); last sentence by Lemma 7.2. Bounded L: M3 |
| Proposition 1.5 | VALID | §8.2; stated for ℓ = 0 only, but used for every level: M2 |
| (P1), (3.1) | VALID | sine and gnomonic chart; singular values of Dχ_c; caps ±c in (K) |
| (P2), Lemma 3.1, (3.2)–(3.4) | VALID | see N3, N4 |
| (P3), (3.5)–(3.12) | VALID | see N5; frequencies inside the ball of radius δ₀T, degrees inside [α₁T, α₂T]; also when b = 1 (then (3.8) is trivial and (c) is empty for large γ) |
| (P4) | VALID | degrees 2mn₁ and 2g, open dense image, Lemma 4.1(ii); true for all L ≥ 1 |
| (P5) | VALID | cubes on the torus, 2(m+1) faces of the cube on the sphere |
| Lemma 2.1 | VALID | eigenvalues ≤ C₁, trace ≤ C₁N, so the constant per point does not depend on N |
| Lemma 4.1 | VALID | degree of ∇g is ≤ D+1; perturbation by a linear form; non-degenerate complex zeros |
| Lemma 4.2 | VALID | both cases, q = 1 and 2; m ≥ 2 is used for D ≥ n^{1/m}/4 and for n^{1/m} ≤ 8 |
| Lemma 4.3 | VALID | Steps 1–5; λ_t ≥ λ₀ + t/3; max η_{t+1} ≤ g(t)^{1/2}; 3 + 12s; p − 1 ≥ 1/3 for m ≥ 2 |
| Lemma 4.4 | VALID | mean over random k-subsets; k ≤ 2C₀^{−1/m}K^{1/m} |
| Lemma 5.1 | VALID | (5.1) and the telescoping sum; r + 4er < 12r; (j/2e)^j ≤ 2^{−j} j! |
| Lemma 5.2 | VALID | block triangular with determinant 1; exponent 4(m+1) |
| Lemma 5.3 | VALID | conjugation by e^{2C′r_i^q}, ϑ = 3C′; row and column sums; 4^{−n̄} is absorbed since r_i ≥ 1 |
| Proposition 6.1 | VALID | ρ_i ≤ ϱ − 1 from A ≥ C₃^{1/m}(8/c₁)^q; the weights Σ_i cancel exactly; k_iX_i ≤ 4Y_i/(c₃ log C₀); Step 3 see N3 |
| Proposition 6.2 | VALID | selection, (6.3), m = 2 and m ≥ 3 (Σp_l ≤ 0.58; exponent 1 − 2/m > 0 only for m ≥ 3); 4 = 2 signs × 2 |
| Lemma 7.1 | VALID | see N8; exponent of τ is exactly 1/2. Notation: M7 |
| Lemma 7.2 | VALID | see N8 |
| Lemma 7.3 | VALID | gradient flow stays within 1/4; A_Γ is a component of {−μ < u < μ}; k = 1 included |
| Lemma 7.4 | VALID | b₁ of the graph is N − Ω + 1. Wording: M9 |
| Lemma 7.5 | VALID | minimal face argument; proper faces of U_j^- cost s^{m−1} |
| Lemma 7.6 | VALID | 2μ, 8μ against μ, 4μ; (U_j^-)^+ ⊂ int U_j since small cubes have side ≥ 8/9 |
| (7.2) | VALID | Φ(ρ/2) ≥ 1 − e^{−ρ²/8} |
| Lemma 8.1 | VALID | see N10. Wording: M10 |

## 2. The new steps N1–N11

- **N1 (one framework): VALID.** The order of the constants is not circular: c₁, C₂, C₃, γ(·) first, then A, then C₁, C_H, c₃, C₆, C₈. Growth e^{A|Im s|^q} in imaginary directions only, so sup over
  |s| ≤ ρ_* with the weight is finite and no factor e^{cn} is lost on real points at distance ≫ 1 from c.
- **N2 (levels): VALID.** Everywhere u = f∘χ_c − ℓ; ℓ enters only in Step 3 of Proposition 6.1 (harmless, since e^{X_i} ≥ e^{C₀^{1/m}}) and in the constants. For (K) with n odd, f − ℓ is not
  symmetric under x → −x, but the two caps are treated separately, so nothing is lost.
- **N3 (local energies): VALID.** (3.4) for q = 2: |e^{2iAy₀·(s−s₀)}|² = e^{−4Ay₀·(y−y₀)}, and −2A|y|² + 2A|y₀|² + 2A|y−y₀|² = 4A|y₀|² − 4Ay·y₀, as needed. A ≥ 2A₁ suffices because L|Im χ_c(s)| ≤ 2|Im s|.
  (P2)(b): the weight (1+d)^{−m−1} is summable by packing; for (K), 𝔢_c = 𝔢_{−c}. Step 3 of Proposition 6.1: 𝔢_{c_i}(f) ≥ e^{X_i}, the points c_i are ≥ 480 apart, and θ₀e^{X} − C ≥ X² ≥ Y_i.
- **N4 (tube inequality for (K)): VALID.** The exponent in (3.14) is in fact at most 1/2 + 1/2 + π²/2 < 6 < 7. ‖J‖² = ‖JJ*‖ with kernel (z·ζ̄)^n; both integrals in Schur's test are C n^{−m/2} each and cancel n^m.
  Exact eigenvalues of the embedding for m = 2, n = 10,…,160: largest one 2.39,…,2.62, bounded as claimed.
- **N5 (gnomonic windows): VALID.** Degree of 𝗐·Q♯ ≤ (3/16)(α₂−α₁)T, both parities occur and are assumed. |Im θ| ≤ t from the filled ellipse; |1 − c·z| ≥ 0.159 D²/T². For (K): 0.81/(2π²) > 1/25.
- **N6 (one text for q = 1, 2): VALID.** C′ in the conjugation step does not depend on ϑ because the constants in (5.2) do not.
- **N7 (bulk for (K)): VALID.** Only (P2)(b) and (P5) enter; they hold for (K) in the pseudo-metric d.
- **N8 (elementary replacements): VALID.** Lemma 7.1(iii): balls of radius ρ = ½(τ/t)^{1/2} ≤ 3/4 stay in B₁, |u − u(p)| ≤ τ/8, disjointness from the zero on [p,p′]; the exponent of τ is
  −k/2 + (1+k/2)(1−1/(k+2)) = 1/2, so the sum over τ converges. Lemma 7.2: also used with O = σ⁺ in affine subspaces, where the regularity on the closure of σ⁺ is assumed.
- **N9 (lower tail): VALID**, see Theorem 1.2.
- **N10 (means): VALID.** Law of f_n∘χ_c from (3.15); C² convergence; both inequalities in (8.2) by contradiction, with monotonicity in the set; boundedness in L² for fixed s; ν < ∞ since C in E κ_j ≤ Cs^m does not
  depend on s.
- **N11 (joint tails): VALID.** Peaks are counted at most k₀ times; if K̂_i > C₃L^{qm} the event is empty; no separation of the sets is used, only of the selected balls.

## 3. Answers to the hostile questions

Missing hypothesis: none in the theorems (M3, M4 are about wording for bounded L). Constants depending on n, T or the number of balls: none. Union bounds: for m = 2 the entropy CV e^{−c₅C₀}/c₅ is at most half of
c₅ηV/C₉ for C₀ = C₀(η), because c₅C₀ = c₄C₀^{1/2} log C₀; for m ≥ 3 the binomial factor is beaten for every l ≥ 0. Exponents for m ≥ 3: S^{2/m} = c(η)L². Complex points: (3.9), (3.12), (3.14) are right.
Parity: correct for (S) because both parities are assumed, and for (K) because d is the projective distance.

Numerics (evidence only, one core; scripts and outputs in `code_audit1/`): (3.14) on 180,000 random pairs, equality only in the limit z = ζ real; orbit formula (3.13); eigenvalues for (3.2); geometry of the windows on the
sphere, no violation in 180,000 trials; (P3)(a), (c) with the exact windows; Lemma 5.2 with clusters of size down to 10^{−6} (120 digits), Lemma 5.3 for two balls; constant 2 in Lemma 5.1 for m = 1.

## 4. Citations

Opened in the sources and correct as used: NS09 Thm 1.1 and Remark 1.2; NS16 quotation in §1.6.3, Thms 1 and 3, §§1.5.2, 2.2; Sod16 Question 7; Roz17 Thm 1.3; RV19 Thm 1.4 and quotation; BMR20 Cor. 1.6 and 2.18
(speed n^{m/(m+2)}); McA26 Cor. 2.5 (arXiv v2); DL22 Thm 8; MW26 Thms 1.2, 1.5; BW18 (1.6); SW19 (1.4); Kergin interpolation in GS24, AL25, AGLS25. GW11 was opened: its method is large deviations and laminar currents,
so source (2) in §1.4 is wrong there (M1). LP26, RV19 and McA26 need a more exact scope (M5). Bibliographic data compared with Crossref and arXiv: correct where a record was found. Not found in Crossref: the
volume of Sod16; for Roz17 the record has no issue or pages. Ker80, MM80, Mic80, Bor75, SC78: only the records were checked, not the texts. A search on arXiv found no earlier work on these ensembles that the paper misses.

## 5. Writing

Author line, acknowledgment sentence (once), metadata, and the absence of other names are in order. All references are cited, all labels resolve. The text is dense but complete.

## 6. Issues with replacement texts

Every old text occurs exactly once in the audited file.

### M1 (MINOR). Credit (§1.4). Low-degree approximation is the mechanism of [DL22] and [Anc24], not of [GW11]. The new text agrees with the companion paper.

Old:

```latex
is the mechanism of \cite{GW11,DL22,Anc24}.
```

New:

```latex
is the mechanism of \cite{DL22,Anc24}; the first rarefaction result, for curves, is in \cite{GW11}, by a different method.
```

### M2 (MINOR). Proposition 1.5 is stated for ℓ = 0, but the sentence after it ("optimal for Kostlan's ensemble, for every ε") and §9(2) refer to Theorem 1.1, which has every level. The same proof gives every level: compare f − ℓ, not f, with a₀/8.

Old:

```latex
Let $m\ge2$ and $\Lambda<\infty$. There are $C<\infty$ and $n_0$ with $\Prob\{N(f_n)\ge\Lambda n^{m/2}\}\ge e^{-Cn^{m/2}}$ for all $n\ge n_0$.
```

New:

```latex
Let $m\ge2$, $\ell\in\R$ and $\Lambda<\infty$. There are $C<\infty$ and $n_0$ with $\Prob\{N(f_n-\ell)\ge\Lambda n^{m/2}\}\ge e^{-Cn^{m/2}}$ for all $n\ge n_0$.
```

Old:

```latex
is optimal for Kostlan's ensemble, for every $\eps>0$.
```

New:

```latex
is optimal for Kostlan's ensemble, for every $\ell$ and every $\eps>0$.
```

Old:

```latex
By (P2) there is an absolute $a_0$ such that $\Prob\{\sup_{\bar B(0,1)}|f\circ\chi_c|>a_0/8\}\le\frac18$ for every $c$. So with probability at least $\frac34$ we have $|f\circ\chi_{c_i}|\le a_0/8$ on $\bar B(0,1)$ for at least half of the $i\in I$. For such $i$, $a_0^{-1}(f+h)\circ\chi_{c_i}$ differs from $\lambda P$ by at most $\frac14$ on $\bar B(0,1)$. Since $\lambda\ge e^{-1/2}>0.6$ there, $f+h$ is positive on the boundary of each of the $b^m$ boxes and negative at an interior point, so each open box contains a component of $Z(f+h)$.
```

New:

```latex
By (P2) there is an absolute $a_0\ge1$ such that $\Prob\{\sup_{\bar B(0,1)}|f\circ\chi_c-\ell|>a_0/8\}\le\frac18$ for every $c$. So with probability at least $\frac34$ we have $|f\circ\chi_{c_i}-\ell|\le a_0/8$ on $\bar B(0,1)$ for at least half of the $i\in I$. For such $i$, $a_0^{-1}(f+h-\ell)\circ\chi_{c_i}$ differs from $\lambda P$ by at most $\frac14$ on $\bar B(0,1)$. Since $\lambda\ge e^{-1/2}>0.6$ there, $f+h-\ell$ is positive on the boundary of each of the $b^m$ boxes and negative at an interior point, so each open box contains a component of $Z(f+h-\ell)$.
```

Old:

```latex
N(f+h)\ge\tfrac12|I|b^m\ge
```

New:

```latex
N(f+h-\ell)\ge\tfrac12|I|b^m\ge
```

Old:

```latex
\Prob\{N(f)\ge\Lambda n^{m/2}\}&=\E\bigl[\mathbf 1\{N(f+h)\ge\Lambda n^{m/2}\}
```

New:

```latex
\Prob\{N(f-\ell)\ge\Lambda n^{m/2}\}&=\E\bigl[\mathbf 1\{N(f+h-\ell)\ge\Lambda n^{m/2}\}
```

### M3 (MINOR). Bounded L (§2.1). (P4) bounds the nodal domains only; the last sentence of Theorem 1.4 counts components of {f = ℓ}, and (7.1) needs a regular value, which Lemma 7.1 gives for large L only.

Old:

```latex
and Theorem~\ref{thm:joint} is trivial because the number of nodal domains is then bounded by a constant (property (P4) below).
```

New:

```latex
and Theorem~\ref{thm:joint} is trivial: $f-\ell$ is then an algebraic or trigonometric polynomial of bounded degree, so the numbers of its nodal domains and of the components of its zero set are bounded by a constant.
```

### M4 (MINOR). Bounded T (§1.2). (P4) is stated for all L ≥ 1 and uses σ_k = 0 for |k| > Λ₀T, so this condition cannot be dropped for small T; only the two bounds on the variances can.

Old:

```latex
The inequalities need to hold only for large $T$, since bounded $T$ play no role;
```

New:

```latex
The bounds for $\sigma_k^2$ and $\sigma_j^2$ need to hold only for large $T$, since bounded $T$ play no role;
```

### M5 (MINOR). Scope of cited results (§1.4). [LP26, Theorem 1.9] is about spherical harmonics on growing balls; [RV19] is planar; [McA26, Corollary 2.5] has an additional hypothesis in dimension ≥ 3 for the number of components.

Old:

```latex
and the planar monochromatic wave and its analogues on growing balls (Lakshmi Priya \cite[Theorems~1.6 and~1.9]{LP26}).
```

New:

```latex
planar monochromatic waves, and spherical harmonics on growing geodesic balls (Lakshmi Priya \cite[Theorems~1.6 and~1.9]{LP26}).
```

Old:

```latex
Rivera and Vanneuville \cite[Theorem~1.4]{RV19} and of Beliaev,
```

New:

```latex
Rivera and Vanneuville \cite[Theorem~1.4]{RV19} (for $m=2$) and of Beliaev,
```

Old:

```latex
by McAuley \cite[Corollary~2.5]{McA26}.
```

New:

```latex
by McAuley \cite[Corollary~2.5]{McA26} (for $m\ge3$ under an additional hypothesis on the decay of connection probabilities).
```

### M6 (MINOR). Relation to other work (§1.4). Both this paper and the companion call the averaging argument new; one sentence should connect them. The companion credits [KS26] for the test functions with a window; this paper should do the same.

Old:

```latex
at a relative distance bounded below by a constant (Lemma~\ref{lem:many}).
```

New:

```latex
at a relative distance bounded below by a constant (Lemma~\ref{lem:many}). The averaging argument, and density bounds for stationary fields, are also in the companion paper \cite{Plane}. For $m=1$ and values only, a window times $\prod_i(x-x_i)$ is used as a test function, as in Lemma~\ref{lem:one}, in \cite[Theorem~4.1]{KS26}.
```

Old:

```latex
\bibitem[LP26]{LP26}
```

New:

```latex
\bibitem[KS26]{KS26}
T.~Karvonen and Y.~Suzuki, \emph{Approximation in Hilbert spaces of the Gaussian and related analytic kernels}, IMA J. Numer. Anal. \textbf{46} (2026), no.~4, 2344--2376; arXiv:2209.12473.

\bibitem[LP26]{LP26}
```

### M7 (MINOR). Proof of Lemma 7.1(i): c is a point and a constant in the same sentence.

Old:

```latex
has determinant at least $c$, and by (P2)(a),(c) and Cauchy's estimates its trace is at most $C$. So its eigenvalues are at least $c$.
```

New:

```latex
has determinant at least $1/C$, and by (P2)(a),(c) and Cauchy's estimates its trace is at most $C$. So its eigenvalues are at least $1/C$.
```

### M8 (MINOR). Proof of Proposition 6.1, Step 2: K_i (a bound for D²u_i) and 𝒦_i (the number of peaks) are too similar.

Old:

```latex
and $K_i=2e^A\sm_{*,i}$, so that $\|D^2u_i\|\le K_i$ on
```

New:

```latex
and $M_i=2e^A\sm_{*,i}$, so that $\|D^2u_i\|\le M_i$ on
```

Old:

```latex
|\nabla u_i(x_{i,b})|\le K_i\eps,
```

New:

```latex
|\nabla u_i(x_{i,b})|\le M_i\eps,
```

Old:

```latex
(\omega_mK_i^m\eps^m)^{k_i}
```

New:

```latex
(\omega_mM_i^m\eps^m)^{k_i}
```

### M9 (MINOR). Proof of Lemma 7.4: an embedding of the graph is claimed without proof; a map is enough.

Old:

```latex
and $\mathcal G$ embeds in $X$ such that the composition $\mathcal G\to X\to\mathcal G$ is homotopic to the identity.
```

New:

```latex
and arcs that cross one component of $\{h=\ell\}$ each define a map $\mathcal G\to X$ such that the composition $\mathcal G\to X\to\mathcal G$ is homotopic to the identity.
```

### M10 (MINOR). Proof of Lemma 8.1: ε is used at s − 1 although the cubes have side s_L ∈ [s, 2s]; this needs ε non-increasing (possible without loss).

Old:

```latex
where $\epsilon(t)\to0$ as $t\to\infty$, uniformly for $\mathsf A$ in compact sets of invertible matrices.
```

New:

```latex
where $\epsilon$ is non-increasing and $\epsilon(t)\to0$ as $t\to\infty$, uniformly for $\mathsf A$ in compact sets of invertible matrices.
```

### M11 (MINOR). Symbols used without definition: k and κ_i in the abstract, s in §1.5.

Old:

```latex
The numbers of components in small discs have joint tails $C^k\exp(-c(\kappa_1+\dots+\kappa_k)^{2/m})$.
```

New:

```latex
The probability that $k$ given disjoint small balls contain at least $\kappa_1,\dots,\kappa_k\ge1$ components is at most $C^k\exp(-c(\kappa_1+\dots+\kappa_k)^{2/m})$.
```

Old:

```latex
In complex directions $f$ grows like $e^{A|\Im s|^q}$, so on a ball
```

New:

```latex
In complex directions $f$ grows like $e^{A|\Im s|^q}$, where $s$ is a local coordinate in these units, so on a ball
```
