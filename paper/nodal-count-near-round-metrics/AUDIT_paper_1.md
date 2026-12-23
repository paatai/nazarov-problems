Curated by Paata Ivanisvili

# Paper audit 1: "Eigenfunctions with few nodal domains for generic metrics close to the round sphere" (N092)

Final version, Tuesday 22 December 2026, 06:45 PT (start 06:09 PT, first version 06:34 PT). Audited file: `main.tex`, md5 a77b6c234999fbcabdb24e6df5b2b2c0 at the start and at the end (25 pages, compiles without warnings). The other paper audit was not opened.

## 1. Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 0, MINOR 6. Theorems 1, 2, 5, 6, 7 and Corollaries 3, 4 are correct as printed. Every proof was derived again line by line and then read a second time; no error was found. The six minor points are two short explanations inside proofs (F4, F5), three points of credit and wording in Section 1.5 (F1–F3), and one unused macro (F6). `code_audit1/fixes.diff` applies to the audited file with `patch -p1` and compiles without warnings (25 pages).

## 2. Statements that were not checked twice before

`STATUS.md` lists these statements as checked once, or as new in the paper (combination of two arguments, other form, complete proof added).

| Statement | Proof complete and correct? | What was checked |
|---|---|---|
| Corollary 3 | yes | N ≤ D−1 on the sphere; Area(g) ≥ 2π gives the limit ≥ a/2 > δ in (1.1), while a portion ≥ 1−δ of the indices has N/λ < δ, for arbitrarily large X. Holds for every basis, because "δ-poor" concerns all real eigenfunctions of an eigenvalue. The last sentence uses that a residual subset of 𝓤 and one of 𝓦 meet in 𝓤∩𝓦 ≠ ∅. |
| Corollary 4 | yes | Since all a_l ≠ 0, open sets have positive probability, and F = F₀ + X₀f with a non-degenerate Gaussian variable X₀ that is independent of F₀. Theorem 2(a) near every admissible value of X₀; Fubini. Measurability by Lemma 8.1. |
| Theorem 7 | yes | (a) order of the choices γ, ε₀, then g and t; the bound η_𝓖 − 2η − δ₁. (b) The sets 𝓥_n are open, because X is not an eigenvalue and the inequality for 𝖣_j is strict; they are dense by (8.1), where δ₂′ < δ₂ is used. |
| Lemma 3.2 | yes | Derivative of the normal form with respect to ε. Signs of all Poisson brackets checked with the convention of Section 2.1. The bracket {Z_ε, p_g} has mean zero because μ is invariant and p_g = 1 on its support. |
| Proposition 5.1 (gluing, numbers κ(h)) | yes, with F4 | Step 2: B = F_{W'}^*F_W is a constant up to O(h). Step 3: the union of the balls is contractible, closed chains give 1+O(h), the numbers e_W are unique up to a factor, and e_{W+2πe_j} = e^{−2πiκ_j}e_W + O(h). No Maslov indices are needed. κ may depend on h in any way, because one value of h is used for each energy window. |
| Proposition 5.2, Lemma 5.3 (combination) | yes | Transport equation (5.6) and its solvability by Lemma 2.1; μ₁ = 2sω·q − 2s²ν⟨f⟩_T, where the shift t = t₀+hν enters as a term of first order; errors after the last step; Im μ is as small as the error because the operator is symmetric. Only finitely many steps with a fixed loss of derivatives are made, so k is an absolute number. |
| Section 6.1, Lemmas 6.1, 6.2 (one h for each window, dilated tori sT) | yes | Lemma 6.1, Case 1 (different energies): the speeds differ by at least h, so the bad t form a set of measure O(h⁶) for each pair. Case 2 (close energies): z−z′ = O(1), and Proposition 4.2(i) and (4.8) give a distance of at least c/h for all t in Q. There are O(h⁻⁵) pairs and intervals, so the measure is O(h_n) for each window, which is summable. Lemma 6.2: rank ≥ 2, because ψ and its conjugate are almost orthogonal (T∩(−T) = ∅); (b) by comparison with (2.10); (6.5), (6.6) recomputed. |
| Lemma 7.1 (wave vectors of any length) | yes | At a zero of F the derivative along the direction of the larger wave has the sign of −sin τ₁ and is bounded from below. So there is exactly one zero on each segment πl ≤ τ₁ ≤ π(l+1), and the number of components is at most the number of lines τ₁ = πl. Stable under small C¹ errors. |
| Lemma 7.2 | yes | Isoperimetric inequality on the sphere, Minkowski's inequality and the coarea formula, with ½g₀ ≤ g ≤ 2g₀. The proof gives σ(Ω) ≥ π/(4λ); the bound 1/(2λ) gives C₀ = 2. |
| Lemma 7.3 | yes | Step 1: the amplitudes are bounded in H¹, hence compact in L², and \|A_j\|² = d_j by (5.3). Step 2: continuity of translations in L², Chebyshev's inequality, elliptic estimate with p = 2 and then p = 4. |
| Proposition 7.4 | yes | At most C/(𝗋h²) domains meet the good set, the others are counted by area (Lemma 7.2). The order of the limits l → ∞, then 𝗋 → ∞, ϵ → 0 is right. |
| Lemma 8.1 | yes | The restrictions to the nodal domains converge; each limit is equal to φ on at least one nodal domain of φ, and different indices give different domains. The areas are bounded from below, so no limit vanishes. |
| Lemma 9.1 | yes | Repeated from the companion paper; all formulas recomputed, (c) also numerically. |
| Remark 10.1 | yes | Same proof with an operator of order h². |
| Remark 10.2 | yes | Agrees with what the proof gives; no claim beyond it. |
| Remark 10.3 | yes | The Liouville form was computed again. The metric of the ellipsoid agrees with e^{2εf}g₀ to first order up to a diffeomorphism; the sentences on ellipsoids are correct. |
| Remark 10.4 | yes | The numbers agree with `code/output.txt`, and the program was run again (Section 6). |

## 3. The other statements

Lemmas 2.1, 3.1, 3.3, 3.4, 4.3, 4.4, Propositions 4.1, 4.2, 6.3, the choices in Sections 9.1–9.3, and the proofs of Theorems 1, 2, 5, 6 were derived again as well. All are correct.

The seven points in `STATUS.md`, "What a referee should check first":

1. Proposition 5.1, Steps 2, 3: correct; one reason is added in F4.
2. Proposition 4.2, Step 2 (‖Y−Δ‖ ≤ C|Δ|^{3/2}): correct; the interpolation inequality (2.5) is used with enough derivatives (k ≥ 25). Step 4: correct; a factor I₁ is added in F5.
3. Proposition 5.2: correct, see the table.
4. Lemma 6.1, Case 2, and Lemma 6.2(b): correct.
5. Lemma 3.2: correct.
6. Section 9.2: ρ, γ₀ and then p can be chosen in this order. For (H2): ϖ is real-analytic for E ≠ 0 and tends to +∞ as E → 0, so ϖ′ has finitely many zeros in 𝓘₀, and small neighbourhoods of them are removed; η ≤ δ/8 is still true. The final numbers (1 − 3δ/8 − δ/4 ≥ 1 − δ, δ₂ ≤ δ) are right. Section 9.5: the lemmas of [Iv] are used within their hypotheses.
7. Theorem A against Salamon's Theorem 2: ℓ = k+8 > 2τ+2+m with τ = 2 and m = k+1; his estimates (3.7) with s = k+½ give the powers 3/2 and 7/2 of the small number, which is better than the first power used here. His smallness condition is strict and has a factor M; this only changes the constant e_*. Theorem B is his Theorem 4; C⁸ is enough.

## 4. Issues (all MINOR; exact replacements in Section 8 and in `code_audit1/fixes.diff`)

| No. | Place | Issue | Replacement |
|---|---|---|---|
| F1 | Section 1.5, first paragraph | "We remove the degeneracy by averaging" has no reference, although the method is classical. The source text and the companion paper give the credit. | One sentence with Moser (1970) and Weinstein (1977) |
| F2 | Section 1.5, "Nodal domains" | Generic metrics with few nodal domains are known in dimension three and higher, in classes of invariant metrics (Jung and Zelditch 2020; Cianci, Judge, Lin and Sutton 2024). A reader will expect these references. Single eigenfunctions with few nodal domains (Stern, Lewy) are mentioned in the companion paper only. | Two sentences |
| F3 | Section 1.5, ellipsoids | The paper does not say that the proof in [He] was not checked. The exchange of the lists for two equal axes does not depend on [He]: it follows from formula (3) in [EK]. (Checked for degree 4, oblate case, with formula (3) and with the first-order metric of Remark 10.3: in increasing order of the eigenvalues the numbers are 8, 8, 12, 12, 12, 12, 8, 8, 5; Conjecture 42(a) has the reverse order.) | "whose proof we have not checked"; the second statement is given its own reason |
| F4 | Proposition 5.1, Step 2 | It is said without a reason that F_{W'}^*F_W is a pseudodifferential operator. | Iterated commutators with j operators are O(h^{j+1}); Beals's theorem [Zw, Theorem 8.3] |
| F5 | Proposition 4.2, Step 4, proof of (4.16) | The main term of (3.2) has the factor \|ξ\| = I₁ = 1+J₁/m, which depends on J₁. The text speaks of the other factor only. The limit is right, because m → ∞. | The factor is written, and its limit is stated |
| F6 | Preamble | `\supp` is defined and not used. | removed |

## 5. Sources, credit, house style

- Opened and compared: Salamon (Theorems 2, 4, estimates (3.6), (3.7)); Hitrik–Sjöstrand (Theorem 2.4, Propositions 2.1, 2.2); Asch–Knauf (Section 2, Theorem 4.1); Gomes–Hassell; Gomes; Kurlberg–Wigman (first proof of Lemma 6.1, orthogonal directions, as the paper says); Sarnak–Wigman ((1.1)–(1.4)); Eswarathasan–Kolokolnikov (Conjecture 42, formula (3)); the manuscript [He]; Maji–Mukherjee–Saha, version 2; the companion paper, version 1.1 (md5 1587a6b2e9f5d54b7e6596d2380a5f2d). All statements and numbers that the paper quotes are right.
- The quotation from the ICM paper (Section 6.5), Section 4.3 and Question 8 of the lecture notes, and Question 4 of the slides are exact.
- Bibliography: all entries exist with the printed data (Crossref, arXiv); all are cited; no undefined references. The four new references in the fixes were checked in the same way.
- The step "by averaging" and the counting argument are not claimed as new. "As far as we know" stands before the claim of novelty. No sentence goes beyond the theorems. The open questions in Section 1.3 are stated correctly.
- Author line, pdfauthor and the Acknowledgments sentence are as prescribed. No internal words, no names of project members.
- Search for earlier or competing work (arXiv and web, 06:20–06:33 PT; nodal domains with generic metrics on the sphere, KAM tori and nodal domains, Nazarov–Sodin question): no result that contains or contradicts the theorems; the works in F2 are the closest.

## 6. Numerics

- `code/near_round_metric.py` was run again (one process): both runs give exactly the numbers in `code/output.txt`.
- Own checks (`code_audit1/check_density.py`): the period formula (3.7); the density in Lemma 3.4 against a Monte Carlo simulation of the torus with 8·10⁷ points (0.08766, 0.07118, 0.11744 against 0.08852, 0.07170, 0.11711, statistical errors 0.0006 to 0.0007); the difference of the slopes in Lemma 9.1(c); the mean of f = (8/3)(x₃⁴−x₁⁴) over great circles.
- Direct test of the two waves (`code_audit1/two_waves.py`), that is, of Lemma 3.4, Lemma 6.2(c) and Lemma 7.3 together. Metric e^{2εf}g₀ with the same f; two of its eight symmetry classes. Near random points x (with |x₂| ≥ 0.35, |x₁x₃| ≥ 0.15 and four points of C_x on the level set) two plane waves with free directions, amplitudes and phases were fitted to single eigenfunctions with 0.2 < |E| < 0.8, in discs of radius 10 (in units of the inverse wave number). The energy E was taken from the mean of f over φ². Results in the next table. The eigenfunctions have the predicted form, with the predicted unequal amplitudes, and the agreement improves as ε decreases and λ grows.

| ε | √λ near | points | relative error of the fit (median) | change of the directions (median) | squared amplitude / 2d_j (median; quartiles) | ratio of the squared amplitudes: correlation with d₁/d₂ (logarithms) |
|---|---|---|---|---|---|---|
| 0.02 | 100 | 216 | 0.128 | 0.051 | 0.970; 0.933, 1.025 | 0.99 |
| 0.01 | 200 | 440 | 0.063 | 0.025 | 0.994; 0.971, 1.020 | 1.00 |

These computations are evidence only; the verdict rests on the proofs.

## 7. Optional remarks (no change needed)

- In higher dimensions, scarring on invariant tori was studied recently by Yuan and Li (arXiv:2502.11445). It could be cited next to [GH] and [Go].
- Remark 10.4 counts nodal domains only. If the author wishes, the two-wave test can be added there, with the program in `code/`, for example: "We also compared single eigenfunctions with Lemma~\ref{l:local}. For $g=e^{2\eps f}g_0$ with $\eps=0.01$ and eigenfunctions with $|\sqrt\lambda-200|<\frac12$ from two of the eight symmetry classes we fitted two plane waves with free directions, amplitudes and phases in discs of radius about $10/\sqrt\lambda$ around $440$ random points $x$ with $|x_2|\ge0.35$ and $|x_1x_3|\ge0.15$ at which $C_x$ meets the level set in four points. The median of the relative error was $0.06$, and the squared amplitudes divided by the predicted values $2d_j$ had the median $0.99$ and the quartiles $0.97$ and $1.02$."
- The count of quasi-eigenvalues does not use any information on the numbers κ(h). A remark on this after Proposition 5.1 would help readers who expect Maslov indices.

## 8. Exact replacements

Each old text occurs exactly once in the audited file. `code_audit1/fixes.diff` contains all of them.

**F1**, old:

```latex
We remove the degeneracy by averaging and by passing to a covering. Quasimodes on invariant tori
```

new:

```latex
We remove the degeneracy by averaging and by passing to a covering. The averaging method for perturbations of flows with closed orbits is classical, see Moser \cite{Mo}; for the spectrum of operators on the round sphere it was introduced by Weinstein \cite{We}. Quasimodes on invariant tori
```

**F2**, old:

```latex
How the number of nodal domains of one eigenfunction changes under small perturbations of the metric was studied by Maji, Mukherjee and Saha \cite{MMS}.
```

new:

```latex
How the number of nodal domains of one eigenfunction changes under small perturbations of the metric was studied by Maji, Mukherjee and Saha \cite{MMS}. Single eigenfunctions with few nodal domains have been known for a long time (Stern, Lewy); see the references in \cite[Section~1.5]{Iv}. In dimension three and higher there are manifolds with a free circle action such that for generic invariant metrics every real eigenfunction that is not invariant has exactly two nodal domains (Cianci, Judge, Lin and Sutton \cite{CJLS}; for Kaluza--Klein metrics on circle bundles over surfaces Jung and Zelditch \cite{JZ}); the mechanism is different.
```

**F3**, old:

```latex
According to an unrefereed manuscript \cite{He} this is true for three different axes, while in the case of two equal axes the lists for oblate and prolate ellipsoids have to be exchanged.
```

new:

```latex
According to an unrefereed manuscript \cite{He}, whose proof we have not checked, this is true for three different axes. In the case of two equal axes the lists for oblate and prolate ellipsoids have to be exchanged; this is pointed out in \cite{He}, and it follows from the first-order formula \cite[(3)]{EK} for the eigenvalues.
```

**F4**, old:

```latex
Then $B=F_{W'}^*F_W$ is, microlocally on the convex set $W\cap W'$, a unitary pseudodifferential operator. By Step~1 conjugation with $B$ changes Weyl symbols only by $O(h^2)$. So $[\Opw(a),B]=O(h^2)$ for all $a\in C_c^\infty(W\cap W')$. Hence
```

new:

```latex
Then $B=F_{W'}^*F_W$ is unitary microlocally on the convex set $W\cap W'$. By Step~1 conjugation with $B$ changes Weyl symbols only by $O(h^2)$. So $[\Opw(a),B]=O(h^2)$ for all $a\in C_c^\infty(W\cap W')$, and iterated commutators of $B$ with $j$ operators of this kind are $O(h^{j+1})$. By Beals's theorem \cite[Theorem~8.3]{Zw}, $B$ is, microlocally on $W\cap W'$, a pseudodifferential operator with a symbol that is bounded with all derivatives. Hence
```

**F5**, old:

```latex
In fact, by Lemma~\ref{l:aa} the function $\partial_\eps(\eps b_\eps)(\zeta\circ\Upsilon_{\eps,i})$ does not depend on $\theta_1=mx_1$. It tends to $b(\zeta\circ\Upsilon_{0,i})=B_i(I_2/I_1)$. The remainder
```

new:

```latex
In fact, by \eqref{eq:q} the main part of $F_g$ is $I_1\,\partial_\eps(\eps b_\eps)(\zeta\circ\Upsilon_{\eps,i})$. By Lemma~\ref{l:aa} it does not depend on $\theta_1=mx_1$. Since $I_1=1+J_1/m$ and $b(\zeta\circ\Upsilon_{0,i})=B_i(I_2/I_1)$, it tends to $B_i(J_2)$ with all derivatives. The remainder
```

**F6**, old:

```latex
\DeclareMathOperator{\supp}{supp}
```

new:

```latex
(nothing; the line is removed)
```

**bibliography (F2)**, old:

```latex
\bibitem{CdV} Y. Colin
```

new:

```latex
\bibitem{CJLS} D. Cianci, C. Judge, S. Lin and C. Sutton, \emph{Spectral multiplicity and nodal domains of torus-invariant metrics}, Int. Math. Res. Not. IMRN \textbf{2024} (2024), no.~3, 2192--2218.

\bibitem{CdV} Y. Colin
```

**bibliography (F2)**, old:

```latex
\bibitem{KW} P. Kurlberg
```

new:

```latex
\bibitem{JZ} J. Jung and S. Zelditch, \emph{Boundedness of the number of nodal domains for eigenfunctions of generic Kaluza--Klein $3$-folds}, Ann. Inst. Fourier (Grenoble) \textbf{70} (2020), no.~3, 971--1027.

\bibitem{KW} P. Kurlberg
```

**bibliography (F1)**, old:

```latex
\bibitem{NS1} F. Nazarov
```

new:

```latex
\bibitem{Mo} J. Moser, \emph{Regularization of Kepler's problem and the averaging method on a manifold}, Comm. Pure Appl. Math. \textbf{23} (1970), no.~4, 609--636.

\bibitem{NS1} F. Nazarov
```

**bibliography (F1)**, old:

```latex
\bibitem{Zw} M. Zworski
```

new:

```latex
\bibitem{We} A. Weinstein, \emph{Asymptotics of eigenvalue clusters for the Laplacian plus a potential}, Duke Math. J. \textbf{44} (1977), no.~4, 883--892.

\bibitem{Zw} M. Zworski
```
