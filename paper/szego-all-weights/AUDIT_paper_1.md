Curated by Paata Ivanisvili

# Paper audit 1: `paper/szego-all-weights` (N149), "An exact higher-order Szegő condition for every polynomial weight"

**Verdict: ACCEPT WITH FIXES.** All theorems and proofs are valid; no fatal issue, no gap. One major issue: a false claim of novelty in Section 1.5 (credit only, issue 1). One minor and two cosmetic issues. Finished 21:56 PT. Read: `main.tex` md5 f33475cda70a1d417f528645021ad6aa (commit e23ed82f7). Started Tuesday 29 December 2026, 21:26 PT. The report of the other auditor was not read.

## 1. Table of statements
| Statement | What was recomputed | Result |
|---|---|---|
| Lemma 7.1 (minimizers, circle) | convexity of φ(ξ)−\|ξ\|², gradient, linear term 2Re∫B̄A_B(g−f_B) = 0 since deg B ≤ L−1; zeros of A_B on the circle | VALID |
| Lemma 7.2 (homeomorphism) | values in D, continuity, injectivity from both directions of (7.3), properness (Mahler: coefficients ≤ 2^L M(A), ‖A‖ ≤ (L+1)2^L M(A)), invariance of domain | VALID |
| Lemma 7.3 (cost, circle) | κ(a), lower bound for all α; upper bound: \|g−f_a\| ≤ ½(1−\|f_a\|), 1−\|ξ_t\|² ≥ ¼(1−\|f_a\|²), second derivative ≤ (2+2u)\|h\|²/(1−u)², constant 32 | VALID |
| Theorem 1.7 | telescoping with n_0 = 0 and general n_0; compactness of {a_n}; weak lower semicontinuity; also the addition "sup\|α_n\| < 1 is enough" | VALID |
| Proposition 7.4, example W = 1−cos θ | A_{0,i} = A_0(0)d_{L−i}; x² = 1/(2(1−\|a\|)), Ψ_W(a) = a/(1+\|a\|); equivalence with Simon's two conditions | VALID |
| Remark 7.5 (Geronimus) | √(4−x²)/(2πσ') = 2 sin²θ/w, weight A(2cos θ)sin²θ | VALID |
| Lemma 2.1, 2.2, 2.4; (2.3), (2.4) | constants of G; Eig(J) = Σ(F_A(b_j)−F_A(a_j)); lower semicontinuity with φ_* | VALID |
| Lemma 2.3 (step-by-step sum rule) | orientation of the contour, signs of h on both sides, factor 2πdν = A√(4−x²)dx; for A = 1: T = ½q_0²+p_1²−1−log p_1² | VALID |
| Lemmas 3.1–3.3, Theorem 1.1 | duality identity, strict concavity, Vandermonde, monotone convergence in t, closed cone with e_∞, κ = 0 because deg ρ_s = 2k, continuity by compactness | VALID |
| Lemma 4.1, 4.2 | (4.2); 25(2ν_0^{1/2}e^{1/2}+5e); formulas (4.3) for c_{2k+1}, c_{2k+2} | VALID |
| Lemma 4.3 (constant 1/18) | Boole for R⁺ at the levels −1/6 and 3: (3/4)/(9/2) = 1/6, 6τ and τ/3; {R⁺ > 3} ⊂ (y, 5/2); layer-cake formula; case τ = 0; reflection | VALID |
| Lemma 4.4 (upper bound) | 4−√2 > 2 at ζ = ±1; system for κ_{s,v}; \|f_{s,v}\|ρ_s/A ≤ C_1; signs at both edges | VALID |
| Proposition 4.5, Theorem 1.2, Remark 4.6 | both directions; J_n without its first n−n_0 rows is J_{s_n}; the example (x−2)² | VALID |
| Lemma 5.1, Theorem 1.4 | cone of polynomials ≥ 0 on [−2,2]; J_σ^{(1)} is a compression, so Eig = 0 and F⁰(σ_1) ≥ V•(s') | VALID |
| Proposition 6.1, Ψ_A for A = x² | equations (6.1), c_4 = p⁴+1, Ψ_A(0,p) = (0,1/p) for p ≥ 1, (0,√(2−p²)) for p ≤ 1; recursion for π_n; also numerically (Section 3) | VALID |
| Theorem 1.3 (Section 6.2, Steps 1–5), also for A(2)A(−2) = 0 | (6.2) from b_i = b_{2k−i}; first variation; E_n ≤ Cε_n²; ω_n = O(ε_n); weak limit of g_n; β_n(ℝ) → 0; at ±2 the exponent −3/2 is not integrable, so B divides ω; recursion for l = k+1, k+2 | VALID |
| Remark 6.2 | limit of the denominator recomputed, and numerically for A = x² | VALID WITH FIX (normalization, issue 2) |
| Proposition 6.3 | (6.7)–(6.10), λ_1 = (q/2)(1+R/2), c_3, c_4, q′, p′²; also numerically with 40 digits | VALID |
| Lemma 6.4, Corollary 6.5 | U_n = R_n² − ½Q_n; both directions | VALID |
| Lemma 8.1 | (a), (b); the blocks, order of the constants | VALID |
| Lemma 8.2 | variation of constants, matrix K, averaging, gauge transformation, scaling t^{2m+1} | VALID (one half sentence, issue 3) |
| Lemma 8.3 (i)–(iii) | Σ\|α_n\| ≤ 4/15, ‖x‖_2² ≤ ‖x‖_1^{(r−2)/(r−1)}‖x‖_r^{r/(r−1)}, uniform convergence | VALID |
| Lemma 8.4, Theorem 1.5 | cases 1 and 2, factor ω^{m−1}; all multiplicities equal; sufficiency from the quoted theorems | VALID |
| Lemma 9.1 | t^{11}; (1−a²)βγ; bracket O(t³); u⁰ = 2(g′−g²), h′+2gh = 0 | VALID |
| Lemma 9.2 | orders t^{7/2}, t^{9/2} against t^{11/2} | VALID |
| Theorem 1.6 (a), (b) | (b) ⇒ (a); Σ1/p = 1; 625 = 5⁴; Hölder 1/6+1/3; frequencies 4δ_0 = 0.2 | VALID |
| Remark 9.3 | p_1 = 2(μ+2)/3 ≤ 4 if and only if μ ≤ 4 | VALID |
| Quoted: [I] Theorems 1(b), 2, Propositions 7.2, 7.3; [II] Lemma 5.2, Theorems 1, 2; [III] Theorems 1.2, 1.4, 1.5(b), (2.2), Lemmas 2.3, 2.5, 2.6, 4.1–4.3, 4.6, Propositions 5.2, 11.2, Section 6.3 | each compared with the text of the older paper: hypotheses, constants and numbers agree | VALID |

## 2. Issues
**1. MAJOR (credit; a false claim of novelty). Section 1.5, paragraph "Minimizers", main.tex line 180; Section 7.2, line 740.** The paper says: "So for W > 0 the first statement of Theorem 1.7 and the recursion are essentially known. New are the relation to ∫W log w dm and the case in which W has zeros on the circle." The last part is false. C. I. Byrnes, T. T. Georgiou, A. Lindquist and A. Megretski, *Generalized interpolation in H^∞ with a complexity constraint*, Trans. Amer. Math. Soc. 358 (2006), 965–987 (full text opened; introduction, Theorems 1, 5, 14, 18, 22 and the text around them read), prove for every outer σ ∈ K_0 (for φ = z^{n+1}: every polynomial of degree ≤ n without zeros in the *open* disc, σ(0) > 0; so zeros on the circle are allowed) and all data with ‖T‖ < 1: Theorem 1, there is exactly one pair (a,b) with f = b/a and |a|²−|b|² = |σ|²; Theorem 5, this f is the only maximizer of ∫|σ|² log(1−|f|²)dm; Theorem 18, f depends continuously on the data. With n = L and zg in place of f this is existence, uniqueness, minimum property and continuity in Lemmas 7.1 and 7.2, for every W. After Theorem 22 they write that uniqueness for covariance extensions was proved in the paper of Byrnes, Lindquist, Gusev and Matveev "except when σ has a zero on T, which was settled in" T. T. Georgiou, *The interpolation problem with a degree constraint*, IEEE Trans. Automat. Control 44 (1999), 631–635 (not opened by me). The paper cites neither. New is only the equivalence (1.10), for all W; the proofs are not affected. *In line 180 replace the sentence "New are the relation to $\int W\log w\,dm$ and the case in which $W$ has zeros on the circle." by:*
```latex
This is also true if $W$ has zeros on the circle. In this case the uniqueness is due to Georgiou \cite{Ge99} (see \cite[Theorem~22 and the text after it]{BGLMe}). For every $W=|N|^2$, where $N$ is a polynomial of degree at most $L$ without zeros in $\D$, Byrnes, Georgiou, Lindquist and Megretski \cite[Theorems~1, 5 and~18]{BGLMe} proved that among the Schur functions $g$ with given first $L$ Schur parameters in $\D$ there is exactly one of the form $B/A_B$, that it is the unique minimizer of $-\int W\log(1-|g|^2)\,dm$, and that it depends continuously on these parameters (their results have to be applied to the functions $zg$). New is the relation to $\int W\log w\,dm$, that is, the equivalence \eqref{eq:circle}.
```
*Add in Section 7.2, before Lemma 7.1:*
```latex
Lemmas~\ref{lem:minC} and~\ref{lem:homeo} are essentially contained in \cite[Theorems~1, 5 and~18]{BGLMe}; we give short proofs.
```
*Add to the bibliography after \bibitem{BGeL} and after \bibitem{Ge}:*
```latex
\bibitem{BGLMe}
C.~I.~Byrnes, T.~T.~Georgiou, A.~Lindquist and A.~Megretski, \emph{Generalized interpolation in $H^\infty$ with a complexity constraint}, Trans. Amer. Math. Soc. \textbf{358} (2006), no.~3, 965--987.

\bibitem{Ge99}
T.~T.~Georgiou, \emph{The interpolation problem with a degree constraint}, IEEE Trans. Automat. Control \textbf{44} (1999), no.~3, 631--635.
```

**2. minor. Section 6.2, Remark 6.2, main.tex line 650.** "its denominator tends to $2b(\zeta)(1-\zeta^2)$": the quotient of two polynomials determines the denominator only up to a constant, and no normalization is given; so the factor 2 has no meaning. (It comes from the convention N_s = 2ρ_s m_s in `constructor_A.md`, Section II.10, which is not in the paper. Recomputed for A = x²: after the cancellation of the two common zeros the monic denominator tends to ζ⁴−1 = −(ζ²+1)(1−ζ²).) *Replace* `and its denominator tends to $2b(\zeta)(1-\zeta^2)$` *by*
```latex
and its denominator, multiplied by a suitable constant, tends to $b(\zeta)(1-\zeta^2)$
```

**3. cosmetic. Section 8.3, proof of Lemma 8.2, Step 3, main.tex line 944.** For large X we have (𝖠,𝖡) = (1,0), so 𝖺 has there the value e^{ic_θF(∞)}, not 1 as in the definition of a(ξ;q) in (F5). The modulus does not change, but this should be said. *Replace* `This is the system in (F5) with the potential $-\overline{\tilde q}$ and the parameter $-2\xi$.` *by*
```latex
For large $X$ we have $\mathsf a=e^{ic_\theta F(\infty)}$ and $\mathsf b=0$. Up to this constant factor of modulus $1$, this is the solution of the system in (F5) with the potential $-\overline{\tilde q}$ and the parameter $-2\xi$.
```

**4. cosmetic (language). Section 1.5, "Local densities", main.tex line 178.** "is how such a function looks like" is not correct English (inside the quotation from the page proofs it has to stay). *Replace* `is how such a function looks like, up to constant factors:` *by*
```latex
is what such a function looks like, up to constant factors:
```

### Optional improvements (not needed for acceptance)
a. (4.6), line 448: the reflected inequality uses σ_{s'}((−∞,−2)) ≤ 1/4. This is covered by the reflection (the reflected state is near the free state, too), but `\sigma_{s'}(\R\setminus[-2,2])\le\tfrac14` would show it at once.
b. Section 1.5: the optimization approach of Byrnes, Gusev and Lindquist appeared first in *A convex optimization approach to the rational covariance extension problem*, SIAM J. Control Optim. 37 (1998), 211–229; the cited article in SIAM Rev. is its enhanced version (so in the paper of issue 1, after Theorem 22).
c. Section 1.5: the leaves of the fast filtering algorithm are described in BLGM with reference to C. I. Byrnes, A. Lindquist and Y. Zhou, *On the nonlinear dynamics of fast filtering algorithms*, SIAM J. Control Optim. 32 (1994), 744–789; it could be named next to [BLM, BLGM]. (Not opened by me.)

## 3. Main steps, derived independently
By hand: all statements of the table (what was recomputed is in the second column). Programs that tried to refute (all without success; not needed for the verdict):
- **Theorem 1.3 for A = (x−2)²** (the case A(2)A(−2) = 0 has only one proof). The measures σ_s are explicit in (λ,τ), ρ_s = r|x−λ|², so no equation has to be solved. 60 digits, 15 ways to approach the free state (five angles, λ = 2−e+ie^γ with γ up to 2.4, point masses τ = e^γ at 2+e, τ = 1.9√e), e down to 10^−10: \|Σ b_i x_{i+l}\|/\|s−s⁰\| → 0 in all of them, mostly like \|s−s⁰\|.
- **Two-sided estimate (4.9) for A = (x−2)²**, with point masses: 14 732 pairs (s,u) and local optimization, \|s−s⁰\| ≤ 0.1: D ≥ 0 always, D/(\|u−Ψ\|²+g(s′)) ≥ 0.16, (D−g(s))/\|u−Ψ\|² ≤ 7.4; for \|s−s⁰\| ≤ 0.03: 0.21 and 5.7.
- **Proposition 6.3** (A = x²), 40 digits: the errors in (6.6) divided by R³ stay bounded (at most 0.83).
- **Lemma 7.3 (circle) for three weights with zeros on the circle**, (1−cos θ)(1−cos(θ−π/2)), (1−cos θ)², (1−cos θ)²(1+cos θ): 25 random pairs each for \|a_i\| ≤ 0.05, 0.5, 0.9; D/\|x−Ψ_W(a)\|² lies between 0.15 and 11.3. (For \|a_i\| ≤ 0.9 and the second weight at least one sample was lost by rounding.)
- **Theorem 1.6(b), A = (2−x)⁴**, H_A computed from the sum rule with traces, exact gradient, 8 700 multi-scale starts and L-BFGS, |x_j| ≤ 0.1, support N = 32, 64, 128, 256: the ratio H_A/(‖(S−1)⁴x‖²+‖x‖₆⁶) stays between 0.020 and 5.4, with no trend in N. Control: for (2−x)⁶, where the estimate is false by [III, Proposition 11.2], the same search finds upper ratios up to 36. So the test can see a failure.

## 4. Literature, sheet, formal points
**Opened and compared (statement, number, quotation):** NPVY, arXiv version 3 (Theorem 1.4, Lemma 3.1, Corollaries 3.3, 3.4, Theorem 6.4 with (37), Lemma 6.8, the sentence "We believe that …") and the later version with the page-proof quotation (verbatim; same numbers); Yuditskii, Section 1.2 (verbatim); Denisov–Kupin, Lemma 2.2, Theorem 2.3; Golinskii–Zlatoš, Theorem 3.3; Breuer–Simon–Zeitouni, Theorem 3.5; Lukic, Conjectures 1.1, 1.2; Yan, Theorem 1.1; Laptev–Naboko–Safronov, Theorem 1.2 (= Corollary 6.5); Kupin 2005, Section 6.2; Karlsson–Lindquist–Ringh, Theorems 5.1, 5.2; Byrnes–Lindquist–Gusev–Matveev (abstract, introduction, Section 2); Gamboa–Nagel–Rouault (both, main theorems only looked through). All agree with the paper. The only wrong comparison is issue 1.
**Not opened:** Kupin 2004 (its theorem compared only with the description in Kupin 2005), Byrnes–Georgiou–Lindquist, Byrnes–Gusev–Lindquist, Byrnes–Lindquist, Byrnes–Lindquist–McGregor, Georgiou 1987 and 1999, Simon's books (Conjecture as quoted by Lukic), Killip–Simon, Boole.
**Older papers [I], [II], [III]:** all quoted statements compared with their text, see the table; also [III, Theorem 1.1, Proposition 11.1] for Section 10, item 4.
**Sheet.** Theorem 19(a), (b), (c) = Theorems 1.1, 1.2, 1.3, 1.4; Theorem 20 = Theorems 1.5, 1.6; Theorem 21 = Theorem 1.7: same hypotheses, same lists, same exponents, same open points. The sheet does not contain the false sentence of issue 1, but its paragraph on the literature (line 600) should get the same credit. *After* `the relation to $\int W\log w$ is not there.` *add:*
```latex
If $W$ has zeros on the circle, the uniqueness is due to Georgiou (\emph{The interpolation problem with a degree constraint}, IEEE Trans.\ Automat.\ Control \textbf{44} (1999), 631--635), and existence, uniqueness, minimum property and continuity are in Byrnes, Georgiou, Lindquist and Megretski (\emph{Generalized interpolation in $H^\infty$ with a complexity constraint}, Trans.\ Amer.\ Math.\ Soc.\ \textbf{358} (2006), 965--987, Theorems~1, 5 and~18).
```
**Formal points.** First page and pdfauthor "Curated by Paata Ivanisvili"; the sentence in the acknowledgments is there; no other product or company names, no e-mail addresses; no undefined references, no overfull boxes; 26 pages. The replacements of issues 1–4 were tried on a copy: every string to be replaced occurs exactly once, three runs without warnings, 26 pages.
**Target folder** (read after my own reading: `AUDIT.md`, parts of `INTEGRATION.md` and `constructor_A.md`): no open remark that is missing in the paper.
