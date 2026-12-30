Curated by Paata Ivanisvili

# Paper audit 2 of `paper/riesz-symmetrization-formula` (N045, N041, N050)

**Verdict: ACCEPT WITH FIXES.** All statements and proofs are correct. But the formula of Theorem 1.1 is **known in another notation**: it is the relation of Davydychev and Tausk (Phys. Rev. D 53 (1996), (42); again in Tarasov, Phys. Rev. D 54 (1996), (32)) between two-loop vacuum Feynman integrals in the dimensions 3−s and 1−s, with the three sides of the triangle as masses. I read the relevant parts of both papers and checked the identification by hand and numerically. The note has to say this (C1). Not found in the literature: the connection with the symmetrization of Riesz kernels.

`main.tex` md5 `d0051a2b2f09796137b5931abc5628b3`, commit `5251227ed`. Started 30 December 2026, 11:04 AM PT; finished 11:21 AM PT. Rules: briefs/PAPER_AUDIT_BRIEF.md. The report of the first auditor was not opened.

| Statement | Result |
|---|---|
| Theorem 1.1 (formula (1.1), absolute convergence) | VALID; derived again by hand; not new as a formula, see C1 |
| (2.1), (2.2), "Convergence", "Green's formula", value of c_s | VALID |
| Corollary 1.2(a), s = 1 | VALID; the integral also follows without Melnikov's formula, see O2 |
| Corollary 1.2(b), 0 < s < 1 (read by nobody else before) | VALID, all three cases of the proof |
| Corollary 1.2(c), s > 1, collinear points | VALID |
| Corollary 1.3 (constants, finiteness) | VALID; the estimate I_s ≤ C L^(−s−1) l^(1−s) derived again |
| Abstract | VALID WITH FIX: one sentence is right only for s > 1 (C3) |
| Section 1, credits | VALID WITH FIX: C1 (major), C2 (minor); Melnikov, Prat, Mateu–Prat–Verdera, Farag 1999 are quoted correctly |

## 1. Corrections
Every Old text occurs exactly once in `main.tex`. All changes together were compiled on a copy: 3 pages, no undefined references, no overfull boxes; the numbers of the statements do not change.

**C1 (major, credit).** The main theorem is a published identity in another notation (Sections 2 and 3). Six changes, C1a–C1f.

C1a, abstract, line 22 of main.tex.

Old:
```latex
The proof is an application of Green's formula.
\end{abstract}
```
New:
```latex
The proof is an application of Green's formula. In another notation the formula is a known relation between Feynman integrals in two different dimensions.
\end{abstract}
```

C1b, Section 1, line 31, last sentence.

Old:
```latex
We give an exact formula for all $s$.
```
New:
```latex
We give an exact formula for all $s$ with a short proof. In another notation it is known in the theory of Feynman integrals; see the end of this section.
```

C1c, end of Section 1, before line 66.

Old:
```latex
\section{Proofs}
```
New:
```latex
\subsection*{The formula in the theory of Feynman integrals}
For $w\in\cD$ the numbers $\xi_1=\frac{u^2-u+v^2}v$, $\xi_2=\frac{1-u}v$ and $\xi_3=\frac uv$ are positive, and
\[
\xi_1\xi_2+\xi_1\xi_3+\xi_2\xi_3=1,\qquad N_w=\xi_1|x|^2+\xi_2|y|^2+\xi_3|x-y|^2,\qquad d\sigma=\frac{d\xi_2\,d\xi_3}{\xi_2+\xi_3} .
\]
With $(\alpha_1,\alpha_2,\alpha_3)=\rho\,(\xi_1,\xi_2,\xi_3)$, $\rho>0$, we have $d\alpha=2\rho^2d\rho\,d\sigma$, and so for all real $n<3$
\[
J^{(n)}:=\int_{(0,\infty)^3}\frac{e^{-\alpha_1|x|^2-\alpha_2|y|^2-\alpha_3|x-y|^2}}{(\alpha_1\alpha_2+\alpha_1\alpha_3+\alpha_2\alpha_3)^{n/2}}\,d\alpha=2\,\Gamma(3-n)\int_\cD N_w^{\,n-3}\,d\sigma(w) .
\]
This is the parametric form of the two-loop vacuum integral in dimension $n$ with three propagators, whose masses are the sides $|x|$, $|y|$, $|x-y|$ of the triangle. Hence \eqref{eq:main} is the same as
\[
2\,\Gamma\bigl(\tfrac{s+1}2\bigr)^2p_s(x,y)=4\area^2J^{(1-s)}-s(s-1)J^{(3-s)} .
\]
This is the relation between the integrals in the dimensions $n=3-s$ and $n-2$ that was found by Davydychev and Tausk \cite[(42)]{DT96}; see also Tarasov \cite[(32)]{Tar96}. For such integrals the domain $\cD$ appears in \cite[(4.19)]{GKV00}. We have not found in the literature that the symmetrization of the Riesz kernels is a term of this relation. The proof below does not use these papers.

\section{Proofs}
```

C1d, bibliography, before \bibitem{Far99}, line 109.

Old:
```latex
\bibitem{Far99} H.~M.~Farag,
```
New:
```latex
\bibitem{DT96} A.~I.~Davydychev and J.~B.~Tausk, \emph{Connection between certain massive and massless diagrams}, Phys. Rev. D \textbf{53} (1996), no.~12, 7381--7384; arXiv:hep-ph/9504431.
\bibitem{Far99} H.~M.~Farag,
```

C1e, bibliography, before \bibitem{MPV05}, line 110.

Old:
```latex
\bibitem{MPV05} J.~Mateu,
```
New:
```latex
\bibitem{Far00} H.~M.~Farag, \emph{Curvatures of the Melnikov type, Hausdorff dimension, rectifiability, and singular integrals on $\R^n$}, Pacific J. Math. \textbf{196} (2000), no.~2, 317--339.
\bibitem{GKV00} M.~B.~Green, H.~Kwon and P.~Vanhove, \emph{Two loops in eleven dimensions}, Phys. Rev. D \textbf{61} (2000), no.~10, 104010; arXiv:hep-th/9910055.
\bibitem{MPV05} J.~Mateu,
```

C1f, bibliography, end, line 113.

Old:
```latex
Int. Math. Res. Not. \textbf{2004}, no.~19, 937--981.
```
New:
```latex
Int. Math. Res. Not. \textbf{2004}, no.~19, 937--981.
\bibitem{Tar96} O.~V.~Tarasov, \emph{Connection between Feynman integrals having different values of the space-time dimension}, Phys. Rev. D \textbf{54} (1996), no.~10, 6479--6490; arXiv:hep-th/9606018.
```

**C2 (minor, credit).** Farag's second paper covers all real s > 1 (Theorem 12 there, with the Euclidean norm, p = 2). The bibliography item is in C1e.

C2, Section 1, line 31.

Old:
```latex
and for integers $s\ge2$ Farag \cite{Far99} showed that there are no non-negative analogues of Melnikov's formula.
```
New:
```latex
and Farag showed that there are no non-negative analogues of Melnikov's formula, for integers $s\ge2$ in \cite{Far99} and for all real $s>1$ in \cite[Theorem~12]{Far00}.
```

**C3 (cosmetic).** The integrand is a difference only for s > 1; for 0 < s < 1 it is a sum and for s = 1 one term, as the abstract itself says later. The first term vanishes for collinear points, so "non-negative".

C3, abstract, line 22.

Old:
```latex
The integrand is the difference of two explicit positive functions.
```
New:
```latex
The integrand is a combination of two explicit non-negative functions.
```

**C4 (cosmetic).** The publisher's English title has no articles (Crossref; also the reference list of [MPV05]).

C4, bibliography, line 111.

Old:
```latex
\emph{Analytic capacity: a discrete approach and the curvature of measure}
```
New:
```latex
\emph{Analytic capacity: discrete approach and curvature of measure}
```

**Other files (for the coordinator; I changed nothing).**

S1, sheet N041, `problem.tex`, paragraph "An exact formula for the symmetrization of the kernel" (line 229). Old: "The proof is Green's formula for $N_w^{-s}$." (once). Add after it:
```latex
In another notation the formula is known: it is the relation of Davydychev and Tausk \cite[(42)]{DT96} (see also \cite[(32)]{Tar96}) between two-loop vacuum Feynman integrals in the dimensions $3-s$ and $1-s$, whose masses are the three sides of the triangle. We have not found it in connection with Riesz kernels.
```
with the bibliography items DT96 and Tar96 as in C1d and C1f. Compiled on a copy: 14 pages, no errors.

S2, `STATUS.md` of the note, "What is new". Old: "The formula is new as far as the hostile auditor's search shows (Melnikov: s = 1;". New: "In another notation the formula is known (Davydychev and Tausk 1996, (42); Tarasov 1996, (32)); its connection with Riesz kernels is new as far as two searches show (Melnikov: s = 1;".

S3, `targets/riesz-near-planes/AUDIT.md`, Part 2: the row of Theorem A should get the same remark. No other paper in the repository uses the formula.

## 2. Own derivation
**Theorem 1.1.** With α(u) = |ux−y|², β = |x|², N = α/v + βv: v²ΔN = 2βv + 2α/v = 2N and v²|∇N|² = α′² + (βv − α/v)² = N² + α′² − 4αβ = N² − 4𝒜², because α′² − 4αβ = −4𝒜² for the quadratic α. So v²Δ(N^(−s)) = s(s−1)N^(−s) − 4s(s+1)𝒜²N^(−s−2), and (1.1) is the same as ∫_𝒟 Δ(N^(−s)) du dv = −2s c_s p_s.
Side u = 0: −∂_u N^(−s) = −2s (x·y) v^(−1) N^(−s−1), N = |y|²/v + v|x|²; with v = t|y|/|x| the flux is −2s c_s (x·y)(|x||y|)^(−s−1) = −2s c_s K(x)·K(y).
γ(w′) = 1/(1−w′) has determinant 1, keeps the orientation, maps 0 → 1 → ∞ → 0, and N_γ(w′)(x,y) = N_w′(y, y−x), N_γ²(w′)(x,y) = N_w′(x−y, x). So the other two fluxes are −2s c_s K(y)·K(y−x) and −2s c_s K(x−y)·K(x).
Ends: N ≥ v|x|² and |∂_v N| ≤ C for v > 1, so the flux through {v = V} is O(V^(−s−1)); 4𝒜²N^(−2) ≤ 1 gives absolute convergence. c_s = ∫ t^s (1+t²)^(−s−1) dt = ½B((s+1)/2, (s+1)/2), c_1 = ½.

**Corollary 1.2.** (a), (c): clear; c = 2𝒜/(|x||y||x−y|), and Melnikov's sum over six permutations is 2p_1. (b) The integrand is at most (s+1)N^(−s) + (1−s)N^(−s) = 2N^(−s), which gives p_s ≤ I_s/c_s. The form N_w has determinant 1 in (x,y), so it is positive definite, and L²/2 ≤ |x|² + |y|² ≤ 2L². End {v > 1}: if |x| ≥ L/4, then N ≥ vL²/16; if |x| < L/4, then |y| ≥ 3L/4, |ux−y| ≥ L/2 and N ≥ L²/(4v). Both give N^(−s) ≤ CL^(−2s)v^s, and ∫_1^∞ v^(s−2) dv < ∞ for s < 1.

**Corollary 1.3.** |K(z)| = |z|^(−s) and s < d allow Fubini's theorem; the three terms of p_s have the same triple integral, hence the factors 1/3, (s−1)/(6c_s), 2(s+1)/(3c_s). For s > 1 and |x| < L/4 both integrals over v are at most C L^(−s−1)|x|^(1−s). Finiteness: ∫_{|a| ≤ 2|b|} |a|^(1−s) da = C|b|^(d+1−s) for s − 1 < d, and then |b|^(d−2s) is locally integrable for s < d.

**The identification with the known relation.** ξ₁ξ₂+ξ₁ξ₃+ξ₂ξ₃ = 1, N_w = ξ₁|x|²+ξ₂|y|²+ξ₃|x−y|² and dσ = dξ₂dξ₃/(ξ₂+ξ₃) were checked symbolically. 𝒟 is exactly {ξ₁, ξ₂, ξ₃ > 0}. In polar form dα = ρ²dρ · 2dσ, so J^(n) = 2Γ(3−n)∫N^(n−3)dσ. Multiply (1.1) by 4c_sΓ(s+1) = 2Γ((s+1)/2)²: this gives 2Γ((s+1)/2)² p_s = 4𝒜²J^(1−s) − s(s−1)J^(3−s).
- Davydychev–Tausk (42), "an exact relation between integrals I with different values of the space-time dimension", with 4−2ε = 3−s, I = πⁿJ^(n), m_i = the sides, Δ = 4𝒜² by their (39): the same equation.
- Tarasov (32): ΔJ^(d−2) = −(d−2)(d−3)J^(d) + ½Γ²(2−d/2)[s₁s₂∂₃Δ + s₁s₃∂₂Δ + s₂s₃∂₁Δ], s_i = m_i^(d−4), with his Δ = −4𝒜² and d = 3−s: the same equation. He says that it was first found by Davydychev and Tausk.
- For 0 < s < 1 both J are convergent momentum integrals; for larger s the relation is meant by analytic continuation, and the parametric integral, which converges for all n < 3, is this continuation. The scalar products x·y in p_s come from the derivatives ∂_iΔ. Neither paper mentions Riesz kernels or Menger curvature. The equation numbers of [DT96] are the same in the journal; [Tar96] and [GKV00] I saw only in the arXiv versions.
- Green, Kwon and Vanhove (arXiv version), (4.17)–(4.19): the same change of variables; the domain "0 ≤ τ₁ ≤ 1, τ₂² + (τ₁−½)² ≥ ¼" is 𝒟.

## 3. Credits and literature search
| Sentence of the note | Source | Result |
|---|---|---|
| Prat: p_s > 0 and comparable to L^(−2s), 0 < s < 1 | [Pra04], Lemma 4.2: (2−2^s)L^(−2s) ≤ p_s ≤ 2^(1+s)L^(−2s); repeated in [MPV05], Lemma 2.1 | correct (text of the article read) |
| basis of [Pra04, MPV05] | [MPV05], after Theorem 1.1: the first of "two main technical ingredients" | correct |
| change of sign for s > 1 | [MPV05], Section 2.1: "for 1<α<n, the phenomenon of change of signs appears" | correct; also in [Pra04], Section 4 |
| Farag, integers s ≥ 2 | [Far99], Theorem 2 (also for more than three points) | correct, but his second paper is missing (C2) |
| Farag, real s > 1 | Pacific J. Math. 196 (2000), Theorem 12: "If m > 1, p > 0, are real numbers, then (…)-curvature functions of the Melnikov type do not exist" | to be added |
| Melnikov, p_1 = ½c² | identity (2) of [MPV05], (1)–(3) of [Far99], both citing Melnikov 1995 | correct; [Mel95] and [MV95] not opened |

Bibliographic data, old and new items, agree with Crossref where it has them (it does not give the last pages of [MV95] and [Pra04], the pages of [MPV05], which I compared with the arXiv entry, and the Russian pages of [Mel95]); for the title of [Mel95] see C4. The published title of [DT96] is "Connection between certain massive and massless diagrams"; the arXiv title is "A magic connection between massive and massless diagrams".
Search, from 11:08 to 11:20 AM PT by the clock (less than the 20 minutes planned; 25 arXiv queries, 10 web searches, Crossref): symmetrization of Riesz kernels; Menger curvature with hyperbolic plane, Feynman integrals or Bessel functions; ideal triangle; signed Riesz kernels; substitutes for the curvature for s > 1; two-loop vacuum integrals with three masses; three-body terms. In harmonic analysis I found only two-sided bounds and negative results, never an exact formula for s ≠ 1, and no paper that connects the two subjects. In physics the triangle with the masses as sides is also known: B. Kol, arXiv:1807.07471, Section 5 (after Davydychev and Delbourgo). A search of this length cannot exclude an earlier mention.

## 4. Numerical checks (evidence, not proof)
Programs and outputs: `n045S_AUDIT_paper_2_code/` (`check_formula.py`, `check_identification.py`).
- Theorem 1.1: d = 1,…,6, eleven values of s from 0.1 to 4.7, about 300 triples each, also collinear and nearly collinear ones: relative error at most 2·10⁻¹⁰.
- Corollary 1.2: (a) and both inequalities in (b) hold in all cases; p_s L^(2s) lies inside Prat's interval [2−2^s, 2^(1+s)].
- Corollary 1.3: I_s L^(s+1) l^(s−1) stays bounded (l/L down to 10⁻³; s = 1.05, 1.5, 2.5). Factor 1/3 for the unit ball in ℝ³, s = 1.2: 3∫|Rμ|²dμ = 1.2936 (radial integral), mean of p_s = 1.2934 ± 0.0009.
- The identification: J^(3−s) computed in position space (an integral of three Macdonald functions, without 𝒟) agrees with 2Γ(s)∫_𝒟 N^(−s)dσ up to 2·10⁻¹¹ for s = 0.4,…,2.6; for s = 0.4, 0.8, 0.95 the relation (42)/(32) itself holds with both J computed in this way, up to 10⁻¹².
My first version of the program had two errors of its own (division by almost 0 for s = 1 and collinear points; a cut-off near r = 0); both are repaired.

## 5. Formal points
Own build (three runs): 3 pages, no undefined references, no overfull boxes, the text of the PDF is that of the committed `main.pdf`. Author line, pdfauthor (creator and producer empty), first-line comment and acknowledgments sentence are as required. The title and the abstract do not claim that the formula is new; `STATUS.md` does (S2). Sheet N041 states the formula with the right constants and says correctly that it settles no pair (s,d); the sheets N045 and N050 do not mention it. The four points named in `STATUS.md` are answered in Sections 2 and 3.

## 6. Optional improvements
- O1. For s = 2 everything is elementary: with the sides a, b, c, e₁ = a+b+c, e₂ = ab+ac+bc, e₃ = abc one has ∫_𝒟 N^(−2)dσ = π/(2e₁e₃), ∫_𝒟 N^(−4)dσ = π(e₁³ − e₁e₂ − e₃)/(48 e₁²e₃³), c_2 = π/16 (checked symbolically and to 12 digits). A good example after Corollary 1.3.
- O2. ∫_𝒟 N^(−3)dσ = ¼(|x||y||x−y|)^(−2) is just J^(0) = 2Γ(3)∫N^(−3)dσ = ∏∫_0^∞ e^(−α m²)dα. With this, Theorem 1.1 proves Melnikov's formula instead of using it in Corollary 1.2(a).
- O3. By (30) of [DT96], for 0 < s < 3: I_s = (|x||y||x−y|)^(1−s)/(2π^((3+s)/2)Γ((3−s)/2)) · ∫ dr/(|r|²|r−x|²|r−y|²) over ℝ^(3+s); for s = 1 and s = 2 this is a true integral over ℝ⁴ and ℝ⁵ (s = 2 checked numerically). Perhaps useful for N041 and N045: up to the factor in front it separates the three points.
- O4. Cite Prat's bounds as \cite[Lemma~4.2]{Pra04} and the change of sign as \cite[Section~2.1]{MPV05}.
- O5. In Corollary 1.2(c) give the value: for collinear points with the distances a, b, a+b one has p_s = (a^s + b^s − (a+b)^s)/(ab(a+b))^s (Prat's (4.23)); so I_s is elementary there.
- O6. At the end of C1c one may add the paper of Kol (Section 3) for the geometry of the triangle.
- O7. Decision for the coordinator: with C1 the new content of the note is the connection with Riesz kernels, a short direct proof and the corollaries. That is honest as a short note; a remark in another paper would do as well.

## Correction (11:37 PT, during the merge)
Section 2 says that the equation numbers of [DT96] are the same in the journal. This is not checked. The text that I had taken for the journal version is the arXiv version (its first page has the preprint numbers), and the files of the publisher could not be opened. So all equation numbers of [DT96], [Tar96] and [GKV00] in this report are those of the arXiv versions. Nothing else changes.
