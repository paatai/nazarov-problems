Curated by Paata Ivanisvili

# Paper audit 2 — `paper/nodal-upper-tail-ensembles`

Audited version: `main.tex` md5 7199db3f69ac2814d0de4dc5b2ff8d08, `main.pdf` md5 c9f43f13748c4a4ebf81a80042dcd9cd (final version, 16:36 PT, 21 December 2026). A first complete reading was of md5 f55812c92eba710290c4a847da39e6a7; every section was then read again in the final version. The md5 was the same at the end of the audit.

**Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 10.**

I found no gap, no wrong exponent and no hidden dependence of a constant on n, T or on the number of balls. All theorems hold as printed. The fixes concern credit (F1–F4), the level in Proposition 1.5 (F5), one sentence of the abstract (F6), bounded L in Theorem 1.4 (F7), notation and wording (F8–F10). All replacements are in `code_audit2/fixes.diff`; together they compile without warnings, overfull boxes or undefined references (23 pages, the last one holds references only).

## 1. Verdict for every numbered statement

| Statement | Verdict | What was re-derived |
|---|---|---|
| Theorem 1.1 | CORRECT | §7.4 line by line: 1−p, p/4, p/4; ηV+ηV+2β\|J\|M ≤ 4ηV; excess of the peaks through Proposition 6.2 with η/C₁₁; speed L² only from there |
| Theorem 1.2 | CORRECT | §7.5: p ≥ η²/C₁₂, (A4), losses 4ηV and 6ηV; exceptional probability e^{−ε₁²V/8}, so speed L^m |
| Corollary 1.3 | CORRECT | (a) Lemma 8.1; (b) hypotheses of the cited law of large numbers, constant of the annulus/ball/cube, windows of (T), (S) inside the band |
| Theorem 1.4 | CORRECT | selection of deterministic loads, factor k₀, radii 4r_i, constants; bounded L: see F7 |
| Proposition 1.5 | CORRECT at level 0; used for every level, F5 | pattern, (8.3), ‖h‖² ≤ C(b)V, Cameron–Martin formula |
| Lemma 2.1 | CORRECT | eigenvalues ≤ C₁, trace ≤ C₁N, θ₀ = 1/(4C₁) |
| Lemma 3.1 | CORRECT | (3.4) for q = 1 and q = 2 (identity −4Aη₀·(η−η₀) = −2A\|η\|²+2A\|η₀\|²+2A\|η−η₀\|²); 2A ≥ 4A₁ is what q = 2 needs |
| (P1)–(P5), (T) | CORRECT | (3.5)–(3.9), frequencies inside the ball of radius δ₀T, (P4) by x_j = 2arctan t_j |
| (P1)–(P5), (S) | CORRECT | (3.10)–(3.13), degrees in [j₀−g′, j₀+g′], ellipse argument, distance at the antipode; both parities are used |
| (P1)–(P5), (K) | CORRECT | (3.14) with constant 5.94 < 7, Schur's test with 14−A₁ = −1, (3.15), exponent 0.0410 D² ≥ D²/25 |
| Lemma 4.1 | CORRECT | degree D+2 for g, D+1 for ∇g; Bézout for non-degenerate solutions |
| Lemma 4.2 | CORRECT | both cases, q = 1, 2; D ≥ ¼n^{1/m} and n^{1/m} ≤ 8 need m ≥ 2 |
| Lemma 4.3 | CORRECT | Steps 1–5; p−1 = (m−1)/(m+1) ≥ ⅓; constants 9s, 30s, 21s |
| Lemma 4.4 | CORRECT | k ≤ K^{1/m}; expectation over random k-subsets |
| Lemma 5.1 | CORRECT | (5.1), telescoping sum, r+4er < 12r, (j/2e)^j ≤ 2^{−j}j! |
| Lemma 5.2 | CORRECT | block triangular data matrix, degree 2k−1 ≤ 3r^q, exponent 4(m+1) |
| Lemma 5.3 | CORRECT | factorisation (5.5), conjugation with ϑ = 3C′, row and column sums, order γ before C₀ |
| Proposition 6.1 | CORRECT | reduction, first moment, cancellation of Σ_i, absorption by log C₀, large suprema, geometric mean |
| Proposition 6.2 | CORRECT | selection, (6.2)–(6.4), union bounds for m = 2 and m ≥ 3 |
| Lemma 7.1 | CORRECT | (i)–(iii); exponent −k/2+(1+k/2)(1−1/(k+2)) = ½ |
| Lemma 7.2 | CORRECT | Alexander duality, both inclusions; reason in one sentence: F9 |
| Lemma 7.3 | CORRECT | flow, closedness of A_Γ, disjointness |
| Lemma 7.4 | CORRECT | b₁ of the graph ≤ b₁(X; 𝔽₂) = m or 0 |
| Lemma 7.5 | CORRECT | minimal face argument, (iii) through Lemma 7.1(iii) |
| Lemma 7.6 | CORRECT | thresholds 2μ, 8μ against μ, 4μ; packing for (ii) |
| Lemma 8.1 | CORRECT | (8.1), (8.2), no circularity in ν < ∞ |

## 2. The new steps N1–N11 of `STATUS.md`

- **N1 (one framework).** On {z·z = 1} the kernel gives |h(z)|² ≤ (1+2|Im z|²)^n‖h‖², hence |h(χ_c(s))| ≤ e^{4|Im s|²}‖h‖ for all complex s in the domain: the growth is in imaginary directions only, uniformly in the real part. So Lemma 4.2 may use one supremum for all centres x ∈ Y and no re-centring is needed. No factor e^{cn} is lost at complex points.
- **N2 (levels).** ℓ enters through u = f∘χ_c − ℓ (Lemma 4.2: only the bound by m_* and ∇u = ∇f are used), through |ℓ| in Step 3 of Proposition 6.1, and through the translation of a Gaussian density (Lemma 5.3, Lemma 7.1(i)). All constants may depend on ℓ. For (K) and odd n the two caps of B(x,r) carry the levels ℓ and −ℓ; the choice of signs in §6.2, §6.3 treats them separately, so nothing is missing.
- **N3 (local energies).** (P2)(b), (c) and Lemma 2.1 are correct; the trace bound uses A₁ > A₀, which holds in the three cases (2Λ₀+1 > 2Λ₀, 3 > 2, 15 > 2). Step 3 of Proposition 6.1: e^{X_i} < |ℓ|+(1+ρ_i)^m e^{1/2} gives energy ≥ e^{X_i} for X_i ≥ C₀^{1/m} large, and θ₀e^{X_i} − C ≥ X_i² ≥ Y_i.
- **N4 (tube inequality for (K)).** Correct, see the table. The integral over x′ sees two caps, which costs a factor 2 only.
- **N5 (gnomonic windows).** (3.11), (3.12) and the decay (3.9) are correct, also at the antipode in (S) (there |c·z| ≤ 2 and the kernel is small). For r of order T, where b = 1 and the kernel is trivial, T/b ≤ Cr makes (3.8) trivially true and (P3)(c) empty for γ large.
- **N6 (one text for q = 1, 2).** Checked with q = 1 and q = 2 separately in Lemma 4.2 (16A, e^{−λ/q}), Lemma 4.3 ((q−½)log 2 ≥ ⅓), Lemma 5.3 and Proposition 6.1.
- **N7 (bulk for (K)).** The tiles live on 𝕊^m, the metric d on the projective space; the only points where this matters are Lemma 7.6(ii) and the packing in §7.4, and both are correct with constants doubled.
- **N8.** Lemma 7.1(iii): the balls of radius ½(τ/t)^{1/2} stay in B₁ (¼+0.71 < 1), are disjoint, and the sum over τ ≤ 2t and t converges. Lemma 7.2: correct for every compact convex set, also with empty interior.
- **N9 (lower tail).** Correct. If E N < ηV, then (A1′) holds with probability 1 = p′ ≥ η²/C₁₂, so the inequality is true in that case too.
- **N10 (means).** The left inequality of (8.2) is proved by Fatou's lemma without ν < ∞, so the argument for ν < ∞ is not circular. The limit is uniform in j because (A_j, s_L) stays in a compact set.
- **N11 (joint tails without separation).** The family and the loads n_b are deterministic, so no union bound over families is needed; the overlap costs the factor k₀ once. Sets that are repeated or nested are allowed. Correct for all m ≥ 2.

## 3. Attempts to break the proof (all failed)

1. *Union bound against gain, m = 2.* Gain c₅η/C₉ with c₅ = c₄C₀^{−1/2}log C₀, cost C c₅^{−1}exp(−c₄C₀^{1/2}log C₀) per unit of volume: the gain wins for C₀ ≥ C₀(η), and C₉, C do not depend on C₀.
2. *m ≥ 3.* The base of the l-th power contains |N|/n_l ≤ C C₀η^{−1}2^{3l/2} and is beaten by exp(c₄C₀^{1/m}log C₀·2^{2l/m}) for all l ≥ 0 at once. For l < l_* the factor 2^{(1−2/m)(l_*−l)} needs m ≥ 3, for m = 2 it is missing; the paper treats m = 2 separately. Σp_l ≤ 0.342+0.230 < 1.
3. *Hidden growth in Proposition 6.1.* Losses: k_i(m+1)X_i ≤ 4(m+1)Y_i/(c₃log C₀), all else ≤ C C₀^{−1/m}r_i^qX_i. The only thing that beats the first loss is log C₀, and c₃ does not depend on C₀.
4. *Coinciding or clustering points.* The factor exp(2(m+1)Σω) of the density is cancelled exactly by e^{−z/2} with C_* = 4(m+1); the integral over the positions is a plain volume. For two points at distance δ the true size of the density is δ^{−(m+3)}, the lemma allows δ^{−2(m+1)}.
5. *Balls of very different sizes.* The conjugation removes the uncompensated factor e^{C′r_{i′}^q}; row and column sums are symmetric after it.
6. *Order of constants.* c₁, C₃ → A → C_H → c₃, C₆; ϑ = 3C′ → γ; then C₈; then C₀(η); in §7.4 s → C₀, M → β → μ → ε₁ → L₀. No circle.
7. *Parity on the sphere.* W_{c,r}[Q] has components of both parities; (S) assumes the lower bound for every integer degree in the band, as needed. For (K) one works on the projective space.
8. *Small n, bounded T.* Trivial for Theorems 1.1, 1.2; for the components in Theorem 1.4 one needs Milnor's theorem (F7).
9. *Tiles and faces.* A nodal domain that enters a tile only through a face of dimension 1 is counted by zeros on the edge; every pair (σ, U′) determines U. Faces of the large cube have dimension ≤ m−1, so (A2) costs s^{m−1} per tile.

## 4. Issues and replacement texts

Every old text occurs exactly once in `main.tex`.

### F1 (MINOR) — §1.4, "The proof has three sources"

Wrong credit. Gayet and Welschinger do not approximate by polynomials of low degree: §0.4 of arXiv:1005.3228 proves large deviation estimates for the currents of integration and uses weakly laminar currents. Low-degree approximation is the mechanism of [DL22] (Theorem 8 and its proof) and [Anc24] (Theorem 1.5), and the introduction of [Anc24] describes the method of [GW11] as the theory of laminar currents.

Old:

```
(2) That a function close to a polynomial of low degree has few components is the mechanism of \cite{GW11,DL22,Anc24}.
```

New:

```
(2) That a function close to a polynomial of low degree has few components is the mechanism of the rarefaction results \cite{DL22,Anc24}; the first rarefaction result, for curves, is in \cite{GW11}, by a different method (large deviations and laminar currents).
```

### F2 (MINOR) — §1.4, second sentence

[RV19, Theorem 1.4] is a theorem on planar fields; the authors only conjecture an extension to higher dimensions (their Remark 1.5). [McA26, Corollary 2.5] holds "in the setting of Theorem 2.4": all levels for $m=2$, but for $m\ge3$ only under the assumption (ArmDecay-NonCrit).

Old:

```
For general stationary fields on $\R^m$ there are lower-tail bounds of Rivera and Vanneuville \cite[Theorem~1.4]{RV19} and of Beliaev, Muirhead and Rivera \cite[Corollary~1.6]{BMR20}, and two-sided bounds $O(R^{-N})$ for all $N$, for covariances that decay faster than every power, by McAuley \cite[Corollary~2.5]{McA26}.
```

New:

```
For other stationary fields there are lower-tail bounds of Rivera and Vanneuville on $\R^2$ \cite[Theorem~1.4]{RV19} and of Beliaev, Muirhead and Rivera on $\R^m$ \cite[Corollary~1.6]{BMR20}, and two-sided bounds $O(R^{-N})$ for all $N$, for covariances that decay faster than every power, by McAuley \cite[Corollary~2.5]{McA26} (for $m\ge3$ under an additional hypothesis on the decay of connection probabilities).
```

### F3 (MINOR) — §1.4, "In dimension one"

Missing work on the same question for exactly the ensembles of this paper: [NZ24, Theorem 1.4] (random trigonometric polynomials) and [ANW25, Theorem 2.9] (elliptic = Kostlan polynomials, speed $\sqrt n$ up to logarithms). Both sources opened, journal data checked against Crossref.

Old:

```
In dimension one see \cite{BDFZ20}.
```

New:

```
In dimension one see \cite{BDFZ20} for stationary processes, \cite{NZ24} for random trigonometric polynomials, and \cite[Theorem~2.9]{ANW25} for Kostlan's ensemble (the last up to logarithmic factors in the exponent).
```

Insert before `\bibitem[BDFZ20]{BDFZ20}`:

```
\bibitem[ANW25]{ANW25}
A.~Aguirre, H.~H. Nguyen, and J.~Wang, \emph{Concentration of the number of real roots of random polynomials}, Electron. J. Probab. \textbf{30} (2025), 1--43; arXiv:2402.08773.
```

Insert before `\bibitem[Pla]{Plane}`:

```
\bibitem[NZ24]{NZ24}
H.~H. Nguyen and O.~Zeitouni, \emph{Exponential concentration for the number of roots of random trigonometric polynomials}, Ann. Inst. Henri Poincar\'e Probab. Stat. \textbf{60} (2024), no.~2, 1077--1089; arXiv:1912.12051.
```

### F4 (MINOR) — §1.4, source (3)

The test functions of Lemma 5.2 (window times a product over the nodes) occur, for $m=1$ and values only, in the proof of [KS26, Theorem 4.1] ("Select $f_n(x)=\Phi(x)(x-x_1)\cdots(x-x_n)$"). The companion paper gives this credit, this paper does not.

Old:

```
who use Kergin's interpolation \cite{Ker80,MM80,Mic80} for a fixed number of points.
```

New:

```
who use Kergin's interpolation \cite{Ker80,MM80,Mic80} for a fixed number of points. For $m=1$ and values only, test functions of the form window times $\prod_i(x-x_i)$, as in the proof of Lemma~\ref{lem:one}, are used in \cite[Theorem~4.1]{KS26}.
```

Insert before `\bibitem[LP26]{LP26}`:

```
\bibitem[KS26]{KS26}
T.~Karvonen and Y.~Suzuki, \emph{Approximation in Hilbert spaces of the Gaussian and related analytic kernels}, IMA J. Numer. Anal. \textbf{46} (2026), no.~4, 2344--2376; arXiv:2209.12473.
```

### F5 (MINOR) — Proposition 1.5 and §8.2

The sentence after the proposition says that the speed in Theorem 1.1 is optimal, and §9(2) gives a lower bound for the probability in Theorem 1.1. Theorem 1.1 is a statement at every level $\ell$, the proposition only at level 0. The proof works at every level without change of the idea: take $a_0$ so large that $|f\circ\chi_c-\ell|\le a_0/8$ on $\bar B(0,1)$ with probability at least $\frac78$ (absolute constants may depend on $\ell$, §2.1). I checked the whole proof with $f-\ell$. (Minimal alternative: write "at level $0$" in both places.)

Old:

```
Let $m\ge2$ and $\Lambda<\infty$. There are $C<\infty$ and $n_0$ with $\Prob\{N(f_n)\ge\Lambda n^{m/2}\}\ge e^{-Cn^{m/2}}$ for all $n\ge n_0$.
```

New:

```
Let $m\ge2$, $\ell\in\R$ and $\Lambda<\infty$. There are $C<\infty$ and $n_0$ with $\Prob\{N(f_n-\ell)\ge\Lambda n^{m/2}\}\ge e^{-Cn^{m/2}}$ for all $n\ge n_0$.
```

Old:

```
By (P2) there is an absolute $a_0$ such that $\Prob\{\sup_{\bar B(0,1)}|f\circ\chi_c|>a_0/8\}\le\frac18$ for every $c$. So with probability at least $\frac34$ we have $|f\circ\chi_{c_i}|\le a_0/8$ on $\bar B(0,1)$ for at least half of the $i\in I$. For such $i$, $a_0^{-1}(f+h)\circ\chi_{c_i}$ differs from $\lambda P$ by at most $\frac14$ on $\bar B(0,1)$. Since $\lambda\ge e^{-1/2}>0.6$ there, $f+h$ is positive on the boundary of each of the $b^m$ boxes and negative at an interior point, so each open box contains a component of $Z(f+h)$.
```

New:

```
By (P2) there is an absolute $a_0\ge1$ such that $\Prob\{\sup_{\bar B(0,1)}|f\circ\chi_c-\ell|>a_0/8\}\le\frac18$ for every $c$. So with probability at least $\frac34$ we have $|f\circ\chi_{c_i}-\ell|\le a_0/8$ on $\bar B(0,1)$ for at least half of the $i\in I$. For such $i$, $a_0^{-1}(f+h-\ell)\circ\chi_{c_i}$ differs from $\lambda P$ by at most $\frac14$ on $\bar B(0,1)$. Since $\lambda\ge e^{-1/2}>0.6$ there, $f+h-\ell$ is positive on the boundary of each of the $b^m$ boxes and negative at an interior point, so each open box contains a component of $\{f+h=\ell\}$.
```

Old:

```
N(f+h)\ge\tfrac12|I|b^m
```

New:

```
N(f+h-\ell)\ge\tfrac12|I|b^m
```

Old:

```
\Prob\{N(f)\ge\Lambda n^{m/2}\}&=\E\bigl[\mathbf 1\{N(f+h)\ge\Lambda n^{m/2}\}
```

New:

```
\Prob\{N(f-\ell)\ge\Lambda n^{m/2}\}&=\E\bigl[\mathbf 1\{N(f+h-\ell)\ge\Lambda n^{m/2}\}
```

### F6 (MINOR) — Abstract

"at most of the critical points" says more than is proved (Lemma 4.2: at least half of the chosen maxima of $|f-\ell|$; nothing is claimed about the other critical points), "very small" is right at level 0 only, and "at most of" is easy to misread.

Old:

```
If a ball contains too many components, then the function is very small at most of the critical points in it; a combinatorial averaging argument selects a few of these points at which the small values outweigh the degeneracy of the joint density of the function and its gradient.
```

New:

```
If a ball contains too many components, then the function is very close to the level at many of the critical points in it; a combinatorial averaging argument selects a few of these points at which the closeness outweighs the degeneracy of the joint density of the function and its gradient.
```

### F7 (MINOR) — §2.1, bounded $L$

Theorem 1.4 also speaks about components of the level set, for all $L\ge1$. Property (P4) bounds the nodal domains only, and (7.1) needs a regular value, which Lemma 7.1(ii) gives for large $L$ only. The bound for the components of $\{f=\ell\}$, a real algebraic set of bounded degree in $\mathbb R^{m+1}$ or $\mathbb R^{2m}$, is Milnor's theorem.

Old:

```
is trivial because the number of nodal domains is then bounded by a constant (property (P4) below).
```

New:

```
is trivial because the numbers of nodal domains and of components of $\{f=\ell\}$ are then bounded by a constant (property (P4) below, and \cite{Mil64} for the components).
```

Insert before `\bibitem[MM80]{MM80}`:

```
\bibitem[Mil64]{Mil64}
J.~Milnor, \emph{On the Betti numbers of real varieties}, Proc. Amer. Math. Soc. \textbf{15} (1964), no.~2, 275--280.
```

### F8 (MINOR) — §7.4, last paragraph

In §7.4 the letter $a$ is an element of $\mathcal A\subset H$; in the last paragraph it is also a point of $\mathcal N$ ($\kappa_a$, $\mathsf B(a,1)$).

Old:

```
Finally $\cnt_j$ is at most the sum of the at most $C(s)$ numbers $\kappa_a$ for which $\Ball(a,1)$ meets $\psi_j(\U_j)$. So $(\cnt_j-M)_+$ is at most the sum of those among them with $\kappa_a\ge C_0$, and
```

New:

```
Finally $\cnt_j$ is at most the sum of the at most $C(s)$ numbers $\kappa_b$, $b\in\cN$, for which $\Ball(b,1)$ meets $\psi_j(\U_j)$. So $(\cnt_j-M)_+$ is at most the sum of those among them with $\kappa_b\ge C_0$, and
```

Old:

```
\sum_j(\cnt_j-M)_+\le C_{11}\sum_{a\in\cN:\ \kappa_a\ge C_0}\kappa_a<\eta V
```

New:

```
\sum_j(\cnt_j-M)_+\le C_{11}\sum_{b\in\cN:\ \kappa_b\ge C_0}\kappa_b<\eta V
```

### F9 (MINOR) — Proof of Lemma 7.2

The reason given for "open" (change of sign) is not the reason; what is used is that $Z(u)$ has two sides locally and that $U$ contains a whole side.

Old:

```
The set $\Gamma\cap\partial U$ is open and closed in $\Gamma$, because $u$ changes sign across $Z(u)$.
```

New:

```
The set $\Gamma\cap\partial U$ is open and closed in $\Gamma$, because near each of its points $Z(u)$ has exactly two sides, and $U$ contains at least one of them.
```

### F10 (MINOR) — (2.2) and §1.4

The last expression in (2.2) is never used since the local energies replaced the suprema; "the project" is not defined for the reader.

Old:

```
\E|f(z)|^2=\sum_i|e_i(z)|^2=\sup\{|h(z)|^2:h\in H_\C,\,\|h\|\le1\}.
```

New:

```
\E|f(z)|^2=\sum_i|e_i(z)|^2.
```

Old:

```
are recorded in the project's problem sheet \cite{N095}.
```

New:

```
are recorded in the problem sheet \cite{N095}.
```

## 5. Citations

Opened (arXiv versions): NS09, NS16, Roz17, LP26, RV19, BMR20, McA26, DL22, GW11, Anc24, MW26, BW18, SW19, GS24, AL25, AGLS25, BDFZ20, Sod16 (web version). The quotation from [NS16, §1.6.3] and the one from [RV19] are exact; Question 7 of [Sod16] is as described. The numbers of the theorems, corollaries and formulas are right: NS09 Theorem 1.1 (sharpness: Remark 1.2 and Section 6 there), NS16 Theorems 1, 3, §2.2, Roz17 Theorem 1.3, LP26 Theorems 1.6, 1.9, BMR20 Corollaries 1.6, 2.18 (exponent d/(d+2)), DL22 Theorem 8, MW26 Theorems 1.2, 1.5, BW18 (1.6), SW19 (1.4). Hypotheses quoted too generously: RV19, McA26 (F2). Wrong credit: GW11 (F1). Volume, issue and pages of 19 items, and of the four items added in the fixes, agree with Crossref (Roz17: pages not in the record; Sod16: not in Crossref, pages confirmed in another database).

Search for missed earlier work (arXiv, works that cite NS16 and Roz17 since 2021, 21 December 2026): no paper with an exponential upper bound for the number of components in dimension m ≥ 2 for a field that is not made of Laplace eigenfunctions. Missing references: F3, F4. Not needed: Lerario–Stecconi, *Maximal and typical topology of real polynomial singularities* (means and maximal Betti numbers, no tails); Letendre–Puchol (variance of volumes); Malevich (bounds for the mean); overcrowding bounds for the nodal volume (they do not see small components).

## 6. Writing and house rules

Author line, acknowledgment sentence (once, in an unnumbered subsection), PDF metadata: as required. No other mention of tools, models, companies or e-mail addresses. All references are cited, no undefined references, no overfull lines. Title and abstract are accurate after F6. The text is dense but complete; every constant that matters is introduced before it is used.

## 7. Numerical checks (evidence only, one core)

- `check_kernel.py`: (3.14) for 240 000 random pairs, m = 2, 3, 4, 6, |β| up to 10²: never violated (largest value of log(left side) − log(right side): −1.6·10⁻⁷, for z near ζ and both almost real); (3.1) with c₁ = 1/8: ratios ≤ 1.008 and ≤ 1.
- `check_sphere_windows.py`: |Im θ| ≤ |β|, |D_b(θ)| ≤ (5T/bD)e^{b|β|/2}, (3.12) and the bound of the first factor at complex points: largest ratios 1.00, 0.63, 0.26, 1.00 (all must be ≤ 1).
- `kergin.py`: the operator of Lemma 5.1 reproduces values and gradients (also for nearly equal nodes); |𝓛g|_r/sup|g| ≤ 0.31 in the tests, the bound is 2.
- `kostlan_growth.py`: (P3)(b), (c) for (K) with random Q, and the square of the norm of the embedding (3.2) for m = 2: between 0.99 (n = 1) and 2.60 (n = 80), bounded as claimed.
- `peaks_demo.py`: the second claim of Lemma 4.3 on 400 random nested cluster configurations, with a function G built greedily from the constraints of Lemma 4.2 (constant C_H = 4): ratio ≥ 0.03, no degeneration.

## 8. Files

`code_audit2/fixes.diff` (against md5 7199db3f…, `patch -p1` inside the paper folder; result md5 bafcc7fe7e558e2700b59dccd37c14df), `code_audit2/*.py` (the checks of §7). `main.tex` was not edited. The report of the first auditor was not opened.
