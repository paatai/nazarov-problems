Curated by Paata Ivanisvili

# Paper audit 2: `paper/busemann-k-intersection/` (problem N118)

**Audited version:** `main.tex`, md5 `fc68e67f6fcb7580990fcbfe304c78f0`, 947 lines, 19 pages. The md5 was the same at the start (15:31 PT) and at the end (see the last section), 21 December 2026.

**Verdict: ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 6.

All numbered statements are correct as printed and all proofs are complete. Theorem 3.1, from which Theorems 1 and 2 follow, was derived again by a different route (Section 3 below), with the same constants and the same equality cases. The six issues concern the introduction and the abstract: one sentence that is false outside `k<n/2`, one incomplete statement about the range of `k`, three missing credits, and the status of the inequality (M). `code_audit2/fixes.diff` contains all fixes; the patched file compiles without new warnings.

## 1. What was asked, and for which k it is answered

**Source.** The audit request names Kim–Yaskin–Zvavitch (2011, p-convex intersection bodies) as the source. That paper is about q-convexity of `IK` and does not mention k-intersection bodies. The question comes from Koldobsky–Paouris–Zymonopoulou, J. Funct. Anal. 261 (2011), Section 6, Question 3, as the sheet and the paper say. I read it in arXiv:1105.2629: "Is it true that if K is a symmetric star body of volume 1, 1 ≤ k ≤ n−1 and if I_k(K) exists, then |I_k(K)| ≤ |I_k(D_n)|?" The later forms are Yaskin 2024, Question 1 (real `p` in place of `k`; the inequality for `p<n/2`, the reversed one for `p>n/2`), and the survey of Alfonseca–Nazarov–Ryabogin–Yaskin, Section 4, inequality (5) (a conjecture for `k ≤ n/2`; checked in the authors' preprint, p. 11).

Convexity of `I_kK` for convex `K` is a different question. Its answer is negative for all `k ≥ 2` (Yaskin, Proc. Amer. Math. Soc. 2014). The paper does not mix the two.

| range of k | answer to Question 3 | source |
|---|---|---|
| `k = n/2` | yes, always equality | Parseval |
| `k < n/2`, `k` divides `n` | yes, equality only for centred ellipsoids | this paper; `k=1` is Busemann and Petty |
| `k < n/2`, `k` does not divide `n` | open, first case (5,2); true near the ball, true up to `1+O((log n/n)^{2/3})` in the volume radius, true for even `n` under the symmetry of Theorem 4 | Yaskin 2024; this paper |
| `k > n/2` | **no, for every such k** | Yaskin 2024, Theorem 5, applied to `K = I_{n-k}L`; see issue 1 |
| `k > n/2`, `n−k` divides `n` | the reversed inequality holds for all bodies | this paper, Theorem 1(b) |

## 2. Literature

Searches: arXiv (k-intersection bodies, intersection bodies, dual quermassintegrals, Busemann's inequality, recent papers of the authors in this area), and the works that cite Koldobsky–Paouris–Zymonopoulou 2011, Yaskin 2024, Koldobsky 2000 and Adamczak et al. 2024, up to December 2026.

**I found neither a proof nor a counterexample for general star bodies and `k ≥ 2`.** The known special cases are the ones in Section 1.4 of the paper. Adamczak et al. (2024) mention only Yaskin's local theorem for this question, and Langharst–Manui–Zvavitch (2026) write that they do not know their inequality for exponents above 1.

Relevant works that the paper misses:

- **Milman–Shabelman–Yehudayoff**, Invent. Math. 241 (2025), Theorem 1.9: `|IK| = lim_{p→−1+} (p+1)/n ∫_{K^n} |det(x_1,…,x_n)|^p dx`, and Busemann's inequality follows from it by Steiner symmetrization. This is formula (1.6) for `k=1` in another form (proof in issue 3).
- **Koldobsky's book, Corollary 4.9**: every origin-symmetric convex body is an m-intersection body for `m = n−3, n−2, n−1`. This is the known form of Remark 1.1(i).
- **Grinberg 1991** already stated the complex Busemann intersection inequality; Saroglou–Wannerer explain the problem in his proof.

Checked and not needed in the paper: Ellmeyer–Hofstätter 2023 (complex L_p-intersection bodies, inequality only for `−1 ≤ p < 1`), Paouris–Pivovarov–Simanjuntak 2026 (arXiv:2608.06081; new proof of Busemann's inequality, integer moments of section functions), Lin–Xiong 2025 (arXiv:2510.26381; intersection bodies of order i, a different operator), and E. Milman 2006, Schlieper 2007, Rubin 2008 (classes of bodies; I searched the texts and found no volume inequality for `I_kK`). Not opened: Grinberg–Zhang 1999 (classes of bodies) and Berck 2009 (convexity); this is how the papers above describe them.

## 3. Independent derivation of the main theorem

Notation: `q_A(x)=x·Ax` with `A` positive definite, `B_i=A_i^{-1}`.

**Step 1: the volume formula without Fourier transforms.** For `E={q_A≤1}`, Jacobi's identity `det(A^{-1}|_H)=det(A|_{H^⊥})/det A` gives `ρ_{I_kE}^k = (κ_{n−k}/κ_k) det(A)^{-1/2} q_{A^{-1}}^{-k/2}`. So on the span of the functions `q_A^{-(n−k)/2}` there is a linear map `S` that satisfies (2.9); it is well defined by the injectivity of the spherical Radon transform. Take `A=I+t e⊗e` and compare the coefficients of `t^j`. Since `H_{2j}` occurs at most once in functions on the Grassmannian, `S` acts on harmonics of degree `2j` by
`λ_n(k)(−1)^j (k/2)_j/((n−k)/2)_j`. This agrees with the number `μ_j` in Section 7.3. The multipliers grow polynomially and the span is dense in even smooth functions, so `S=T_k`.

For `f_i=q_{A_i}^{-(n−k_i)/2}` both sides of (2.5) can be computed with Gaussian integrals. Both are equal (with `dθ`) to
`2 ∏_i π^{(n−k_i)/2} Γ((n−k_i)/2)^{-1} det(A_i)^{-1/2} ∫_{(0,∞)^{l−1}} ∏_{i≥2} u_i^{k_i/2−1} det(B_1+Σ_{i≥2}u_iB_i)^{-1/2} du`.
By density and averaging over small rotations, (4.1) and (4.2) follow with the printed constants.

**Step 2: inequality and equality cases from the sharp Young inequality.** Put `g_i(x)=exp(−u_i²‖x‖²_{K_i})`, `u_1=1`. Polar coordinates give
`∫ f_1(F_2*…*F_l) dθ = ∏c_i ∫_{(0,∞)^{l−1}} (∫ g_1(g_2*…*g_l) dx) ∏_{i≥2} u_i^{n−k_i−1} du_i`, with `c_i=2/Γ((n−k_i)/2)`.
Let `R_i` be the radius of `B_{K_i}` and define `p_i` by `1/p_i' = (R_i²/u_i²)/Σ_j(R_j²/u_j²)`. The sharp Young inequality (Lieb–Loss, Theorem 4.2) bounds the inner integral by `∏C_{p_i}^n‖g_i‖_{p_i}`. These norms depend only on `|K_i|`, and for balls there is equality, because `u_i²/R_i²` is proportional to `p_i'`. This is (3.1). If (3.1) is an equality, then the equality case of Young's inequality says that all `‖·‖²_{K_i}` are multiples of one positive definite quadratic form, so the `K_i` are dilates of one centred ellipsoid.

**Comparison.** The formula and the constants agree with (2.5), (2.11), (3.1), (4.1), (4.2). The paper uses indicator functions with the Brascamp–Lieb–Luttinger inequality and Burchard's theorem; my route uses Gaussian profiles and needs neither. The equality cases are the same. See the optional suggestion in Section 7.

**Second variation as a cross-check.** For `f=1+εφ`, `φ` of degree `2j`, and `n=lk`, the coefficients of `ε²‖φ‖²` on the two sides are `l(l−1)c_j²/2` and `l/(2(l−1))`, where `c_j=(k/2)_j/((n−k)/2)_j`. They are equal for `j=1`, since `c_1=1/(l−1)`, and `c_j<c_1` for `j≥2`. So degenerate directions come only from ellipsoids.

## 4. Line-by-line check

| statement | result | what was checked |
|---|---|---|
| (1.1)–(1.3), `C_{n,k}` | correct | computed on balls, all `n≤12` |
| Remark 1.1 | correct | both formulas recomputed from Gardner–Koldobsky–Schlumprecht, Theorem 1 (constants `(2π)^{-2}`, `(2π)^{-3}`), tested on balls; the strict concavity argument for `k=3` |
| Lemma 2.1, Remark 2.2 | correct | powers of `t`, Fubini, condition `m>k` |
| Lemma 2.3 | correct | total power `r^{n−1}`, absolute convergence, continuity by rotations |
| Lemma 2.4, (2.11) | correct | also for merely continuous radial functions |
| Lemmas 2.5, 2.6 | correct | block determinants, exponents |
| Theorem 3.1, inequality | correct | (3.3), (3.4), passage from positive to nonnegative `f_i` |
| Section 3.1 | correct | equality at all scales, reduction to three bodies, hypotheses of Burchard's theorem (as quoted by Haddad–Ludwig, Theorem 4) |
| Section 3.2 | correct | fibre function `g`, choice of `s_1,s_2,s_3`, minimal ellipsoid |
| Theorems 1, 2, Corollary 1.2, Remarks 4.1, 4.2 | correct | part (b) through `K=I_{n−k}L`; the case `k_i=n/2` in Remark 4.1 |
| Lemma 5.1 | correct | Hölder exponents on both lines, growth in the strip, loss `(s_1+2)/(4m²)` |
| Lemma 5.2 | correct | exponents `(q_±−p)/q_±=±pδ`, `ν''≤n²`, constant `4e^{1/8}√2<8`, Stirling |
| Theorem 3 | correct | both ranges of `k` |
| Lemma 6.1, (6.2) | correct | homogeneity powers `s^{−(N−k)}`, `s=r/t`; numerical test with two unrelated quadratic forms |
| Theorem 4 | correct | both transitivity arguments, constant, equality case (signs of the phases, `c_e=d_ζ`, linearity of `a_e`) |
| Remark 6.2 | correct | positivity of `T_kf`, substitution `ω=ζē`, existence |
| Proposition 5, Lemma 7.1, Corollary 7.2 | correct | affine invariance factor `|det A|^{−2+k/N}`, order of Hölder and Minkowski, rearrangement of `Q_+` |
| Section 7.3, Remark 7.3 | correct | `μ_j`, falsity of (S) for `k>N/2`, constant 1.12 (computed: 1.1124) |

Abstract and introduction claim nothing beyond the theorems except for issues 1, 2 and 6. The author line, the Acknowledgments sentence and the PDF metadata are as required, and no other tool, company or address is mentioned. There are no undefined symbols, unused references or overfull lines.

## 5. Citations

All 24 entries with a DOI agree with the registered bibliographic data (authors, title, volume, issue, pages, year; only the electronic edition of Stein–Weiss is registered with 1972); the preprint of Langharst–Manui–Zvavitch is cited correctly as v3. Opened and compared with the use in the paper: Koldobsky–Paouris–Zymonopoulou (Theorem 1.3, Question 3), Yaskin 2024 (Theorems 2, 3, 5, Question 1, quoted formulas of Koldobsky's book), the survey (Section 4), Adamczak et al. (Theorem 2.3), Saroglou–Wannerer (Theorem 1.3, Remark 1.2, (4)), Haddad–Ludwig (Theorems 1, 4, Section 6), Langharst–Manui–Zvavitch (Theorem 15 and the sentence after it), Gardner–Koldobsky–Schlumprecht (Theorem 1). Not opened: Burchard, Lieb, Beckner, Stein, Stein–Weiss, the books of Lieb–Loss, Gardner and Koldobsky, and the older papers cited for history. Their statements are standard and are used with the right hypotheses. The section numbers in Lieb–Loss and in Gardner's Appendix C agree with the published tables of contents. Corollary 9.4.5 of Gardner's book and Theorem 4.6, Corollaries 3.15 and 4.9 of Koldobsky's book are quoted with these numbers in the papers above.

## 6. Issues and exact replacements

Every old text occurs exactly once in `main.tex`.

### Issue 1 (MINOR): range of k with a negative answer, Section 1.1 and after Theorem 1
The text says twice that the answer is negative "when `k>n/2` and `n−k` divides `n`". It is negative for every `k>n/2`: apply Yaskin's Theorem 5 to a body `L` near a ball. Example (`check_bodies.py`, (F)): `n=5`, `k=3`, `ρ_L³=1+0.5P_4` gives `|I_3K|/|I_3B_K|=1.00087`, although `n−k=2` does not divide 5. Also, Yaskin asks the reversed inequality for `k>n/2`, and the survey has `k≤n/2`, not `k<n/2`.

Old:
```
and by Theorem~\ref{thm:1}(b) below the answer to the question is negative when $k>n/2$ and $n-k$ divides $n$; for $k=n-1$ this is Busemann's inequality for the body $I_kK$. The restriction $k<n/2$ in the later formulations of the problem \cite{Yas24,ANRY23} is therefore needed. In the survey \cite[Section~4]{ANRY23} the inequality \eqref{eq:conj} is stated as a conjecture.
```
New:
```
and the answer to the question is negative for every $k>n/2$. This follows from his local theorem \cite[Theorem~5]{Yas24}: if $L$ is close to a ball, but not an ellipsoid, and $K=I_{n-k}L$ exists (see Remark~\ref{rem:covered}(ii)), then $|K|<|I_{n-k}B_L|$, so $|I_kB_K|<|B_L|=|I_kK|$. In \cite{Yas24} the inequality \eqref{eq:conj} is therefore asked only for $k<n/2$; the survey \cite[Section~4]{ANRY23} states it as a conjecture for $k\le n/2$.
```
Old:
```
For $k=1$, part (a) is Busemann's inequality. For $k=2$ it covers all even $n\ge6$, and for $k=3$ the dimensions $n=9,12,15,\dots$. Neither $K$ nor $I_kK$ is assumed to be convex. Part (b) shows that the answer to the question of \cite{KPZ11} is negative when $k>n/2$ and $n-k$ divides $n$: take a body $L$ that is not an ellipsoid and for which $K=I_{n-k}L$ exists (see Remark~\ref{rem:covered}(ii)); then $I_kK=L$ and $|I_kK|>|I_kB_K|$.
```
New:
```
For $k=1$, part (a) is Busemann's inequality, and for $k=n-1$, part (b) is Busemann's inequality for the body $I_kK$. For $k=2$, part (a) covers all even $n\ge6$, and for $k=3$ the dimensions $n=9,12,15,\dots$. Neither $K$ nor $I_kK$ is assumed to be convex.
```

### Issue 2 (MINOR): "it is not", after Theorem 3
Theorem 1.3 of Koldobsky–Paouris–Zymonopoulou has no restriction to `k<n/2`. The paper shows that convexity is not needed for `k<n/2`. For `k=n−1`, `n≥3`, it is needed. Take `ρ_L^{n−1}=ε+Y^{2m}` with a random spherical harmonic `Y` of degree `d` and variance 1, and `K=I_1L`, so that `I_{n−1}K=L`. As `d→∞` the averages over great subspheres converge to `ε+E Z^{2m}` (`Z` standard normal), because the correlations of `Y` tend to 0. So the ratio in (1.5), raised to the power `n−1`, tends to `(E(ε+Z^{2m})^q)^{1/q}/(ε+E Z^{2m})` with `q=n/(n−1)`, and this is unbounded as `ε→0`, `m→∞`. No bound that depends only on `n` holds.

Old:
```
The authors of \cite{KPZ11} ask before their Question~3 whether the convexity of $I_kK$ is needed for a bound of this kind; it is not.
```
New:
```
In \cite{KPZ11} it is asked before Question~3 whether the convexity of $I_kK$ is needed for such a bound; for $k<n/2$ it is not.
```

### Issue 3 (MINOR, credit): the formula for `|IK|` of Milman, Shabelman and Yehudayoff, Section 1.4
Since `(p+1)|t|^p/2 → δ_0`, their formula says `|IK|=(2/n)∫_{K^n}δ(det(x_1,…,x_n))dx`. For independent `x_2,…,x_n` one has `δ(det(x_1,…,x_n))=∫_{R^{n−1}}δ^{(n)}(x_1+Σt_ix_i)dt`. The substitution `z_i=t_ix_i` and the symmetry of `K` give `∫_{K^n}δ(det)dx = 2^{n−1}∫_{(0,∞)^{n−1}}J(K,t_2K,…,t_nK)∏t_i^{−n}dt`. With `|IK|=2^n|I_1K|` this is (4.2) for `k=1`. On the unit ball in `R³` both sides are `194.818…`. The new content of (1.6) is the case `k≥2`.

Old:
```
For $k=1$, the idea of expressing the volume of the intersection body by multilinear integrals goes back to Busemann \cite{Bus53}.
```
New:
```
For $k=1$, the idea of expressing the volume of the intersection body by multilinear integrals goes back to Busemann \cite{Bus53}. Milman, Shabelman and Yehudayoff \cite[Theorem~1.9]{MSY25} derived \eqref{eq:Bus} by Steiner symmetrization from the formula $|IK|=\lim_{p\to-1^+}\frac{p+1}n\int_{K^n}|\det(x_1,\dots,x_n)|^p\,dx$. For $k=1$ our formula \eqref{eq:method} is another form of theirs: write the linear dependence of $x_1,\dots,x_n$ on $\{\det=0\}$ as $x_1+t_2x_2+\dots+t_nx_n=0$ and integrate over the $t_i$.
```
Bibliography, old:
```
\bibitem[Pet61]{Pet61}
```
New:
```
\bibitem[MSY25]{MSY25}
E.~Milman, S.~Shabelman and A.~Yehudayoff, \emph{Fixed and periodic points of the intersection body operator}, Invent. Math. \textbf{241} (2025), no.~2, 509--558, \href{https://doi.org/10.1007/s00222-025-01342-z}{doi:10.1007/s00222-025-01342-z}; \href{https://arxiv.org/abs/2408.08171}{arXiv:2408.08171}.

\bibitem[Pet61]{Pet61}
```

### Issue 4 (MINOR, credit): Koldobsky's theorem, Remark 1.1(i)
Old:
```
and so does $I_3K$ if the boundary has positive curvature.
```
New:
```
and so does $I_3K$ if the boundary has positive curvature. As $K=I_{n-k}(I_kK)$, this is a smooth version of Koldobsky's theorem \cite[Corollary~4.9]{Kol05} that every origin-symmetric convex body in $\R^n$ is a limit, in the radial metric, of $m$-intersection bodies of star bodies for $m=n-2,\,n-3$.
```

### Issue 5 (MINOR, credit): Grinberg's complex inequality, Section 1.4
Old:
```
of Saroglou and Wannerer \cite[Theorem~1.3 and Remark~1.2]{SW25}.
```
New:
```
of Saroglou and Wannerer \cite[Theorem~1.3 and Remark~1.2]{SW25}; it was stated before by Grinberg \cite{Gri91} (see \cite{SW25} about his proof).
```

### Issue 6 (MINOR): status of the inequality (M), abstract and Section 1.2
"We reduce the remaining cases to a sharp affine invariant inequality" reads as if that inequality were known. By Proposition 5(c) and Section 7.3 it is known only if `N/k` is an integer, and then Theorem 1 already applies.

Old:
```
For even $n$ we reduce the remaining cases to a sharp affine invariant inequality for functions on $\R^{n/2}$.
```
New:
```
For even $n$ the remaining cases would follow from a sharp affine invariant inequality for functions on $\R^{n/2}$, which is open.
```
Old:
```
For even $n=2N$ we show that \eqref{eq:conj} follows from a sharp affine invariant inequality for functions on $\R^N$, which is stronger than Lieb's sharp Hardy--Littlewood--Sobolev inequality (Proposition~\ref{prop:5}).
```
New:
```
For even $n=2N$ we show that \eqref{eq:conj} would follow from a sharp affine invariant inequality for functions on $\R^N$, which is stronger than Lieb's sharp Hardy--Littlewood--Sobolev inequality and which we can prove only if $N/k$ is an integer (Proposition~\ref{prop:5}).
```

**Test.** On a copy in /tmp, `patch -p1 < fixes.diff` applies cleanly and three runs of pdflatex give no errors, no LaTeX or package warnings and no overfull boxes; the two underfull bibliography lines of the audited version remain. The result has 20 pages, and the last page contains only one bibliography entry.

## 7. Optional suggestion (not counted as an issue)

Section 3.2 (one page) proves only the equality cases again. The route of Section 3, Step 2, proves all of Theorem 3.1 with its equality cases in half a page, from a theorem in Lieb–Loss, and it is an independent check of the main result. `code_audit2/optional_young.diff` replaces Section 3.2 by this proof, adjusts one sentence in Section 1.3 and adds the reference to Brascamp–Lieb 1976. It applies after `fixes.diff` (`patch -p1`), compiles without new warnings and gives 19 pages.

## 8. Computations (evidence only)

The paper has no computer-assisted proof. My own scripts in `code_audit2/`:

- `check_constants.py`: `λ_n(k)`, `C_{n,k}`, Remark 1.1(i) on balls, `μ_j`, the constant 1.12, the bounds of Lemmas 5.1 and 5.2 for `n` up to 10000.
- `check_identities.py`: (4.1) for `n=3`, `k=1` and a non-convex body, computed directly from the sections, 10 equal digits; the Gaussian form of (2.5) for `n=6`, `(k_i)=(2,1,3)`; (6.4) for `N=2`, `k=1.3`; issue 3 on the ball.
- `check_bodies.py`: Corollary 7.2 for a square and for two squares; issues 1 and 2; no violation of (1.3) among bodies of revolution for (6,2), (9,3), (5,2), (7,2), (7,3), (8,3), (9,4).
- `check_young.py`: the inequality of Section 3, Step 2, for `n=2` and non-convex bodies.

## 9. Files

| file | md5 |
|---|---|
| `main.tex` (audited, unchanged at the end) | `fc68e67f6fcb7580990fcbfe304c78f0` |
| `code_audit2/fixes.diff` | `2a44cc2e9acd8adba4a229e899e8756c` |
| `code_audit2/optional_young.diff` | `9ae810e762385e39187df72d5f815b84` |

Report finished 16:06 PT. Only this file and `code_audit2/` were written. The other auditor's file was not opened.
