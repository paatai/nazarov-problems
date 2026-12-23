Curated by Paata Ivanisvili

# Paper audit 2 — `paper/bernstein-extremal-structure/` (problem N155)

Monday 21 December 2026, 15:30 PT to 16:10 PT. Audited file: `main.tex`, md5 `c45c6a73aef07a2cc55b71aea1836215` at the start and at the end (18 pages, compiles without
warnings). The report of the other auditor was not opened. Statement and formula numbers are those of the compiled paper.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 8. All theorems are correct as printed, with all hypotheses, and all proofs are complete. The minor points concern one undefined symbol,
credit and references, two unclear sentences, one unused remark and one repetition. All replacements together are in `code_audit2/fixes.diff`; the patched file compiles without warnings (18 pages).

| No. | Place | Issue | Class |
|---|---|---|---|
| m1 | §1.1 | `[p/2]` is used in the abstract, in (7.1), (1.7) and later, but it is never said that it is the integer part | MINOR |
| m2 | §1.1 | The reader is not told that the L^1 and L^2 analogues (Nikolskii, Raitsin, Ganzburg, Lubinsky) are solved; one clause with a reference is enough | MINOR |
| m3 | §1.4 | For 0 < a < 1 only Theorem 5.1 of Nazarov–Peherstorfer–Volberg–Yuditskii is credited; its case p = 1 is Theorem 7.1 of Peherstorfer–Yuditskii (2007), as those authors say themselves | MINOR |
| m4 | §1.4, references | Eremenko–Yuditskii 2007 is cited without the number of the theorem (it is Theorem 3); their paper on two intervals of different length (2011), which develops the method, is missing | MINOR |
| m5 | §1.4 | "of November 2005 (dated November 14, 2005)" says the same thing twice | MINOR |
| m6 | after Theorem 1.7 | "This is the difference that matters" says nothing precise; Theorem 1.8 is what makes it true | MINOR |
| m7 | Remark 3.4 | The identity is correct, but the remark is not referred to and says itself "We do not use it" | MINOR |
| m8 | Remark 9.3 | The reason why Ω is of exponential type is given in one sentence with three nested "by/because"; it is not clear which bound comes from where | MINOR |

## 2. What was checked, statement by statement

Every numbered statement was read together with its proof, and the formulas on which the proofs rest were recomputed. I list the points at which an error could have been expected.

| Statement | Result |
|---|---|
| Theorem 1.2 | Correct. (a) Prop. 9.2; (b) Lemmas 5.3, 2.2(c); (c) Prop. 6.1 and §9.3; (d) Lemma 5.2. The constant 2/L_0 and the sign of c_1 are right. Confirmed by a second derivation, Section 3. |
| Theorem 1.3 | Correct. The order "ψ* = ψ by Prop. 7.1(b), then L = L_0 by Prop. 8.3, then ψ = ψ_0" is not circular: Prop. 9.2 does not use Theorem 1.3. |
| Theorem 1.4 | Correct. In (iii) the alternative "j_0(m) → ∞ or constant" is exhaustive after passing to a subsequence; the first case is excluded by Theorem 1.3. |
| Prop. 1.5, Theorems 1.6, 1.7 | Correct. The sign (−1)^{j+[p/2]+1} agrees with Lubinsky's (1.8), where the exponent contains the least integer exceeding α/2. |
| Theorem 1.8 | Correct; the first part is indeed a case of Akhiezer's Theorem 1 (condition checked in Remark 9.3). |
| (F2), (2.2) | (1+tz)/(t−z) = z+(1+z²)/(t−z) and the bound 2(1+\|z\|²)/Im z are right; b = Re h(i) is right. |
| Lemma 2.2 | (2.4): d(z,i) ≤ 2log(2+\|z\|)+log(1+1/Im z) follows as stated. |
| Lemma 3.1 | The exponents of Δ' are 0,…,r−1,p/2−1,r,…,m−1 (also for r = 0, where p/2−1 < 0; Lemma 2.4 allows this), and (3.2) is right. Family II: a zero coefficient at the left end is excluded by ω̃_r > 0 > ω̃_m, so j_0 ∈ {r,…,m−1}. |
| Lemma 3.2 | arg f(iR) = −(ℓ−m)π+o(1) in both families; total change 2πm+2(ℓ−m)π = 2πℓ. |
| Lemma 3.3 | h is bounded near ∞ by e^{−iΦ} = 2G−e^{iΦ}; boundary values ℓπ−2ℓ·π/2 = 0 on the slit, in [0,π) on iR. |
| Prop. 4.1 | λ > 0 needs that z^p has no even entire extension; this holds for every admissible p, odd integers included. φ(0) = 0 is proved, not assumed. |
| Lemma 5.1 | The lower bound for S(R) comes from rays, the upper bound from (2.6); both are needed and both are there. |
| Lemma 5.2 | exponent 1−4η for κ' checked; the remainder in 1/(t−z) = −1/z−t/z²−t²/z³+t³/(z³(t−z)) is right; J(z) is bounded up to the real axis. |
| Prop. 6.1 | (6.2)–(6.4) recomputed; W ≥ p uses σf_0 = λ. |
| Prop. 7.1 | \|z²−R²\| = 2R\|Im z\| on \|z\| = R; the coefficient inequality gives a_k = 0 for k ≥ 3 and k ≤ −3; (7.2) is right; at 0 one needs ϑ(t) < π/2 < ϑ(−t), which holds since v_j(0) = 0; case (b) gives \|a\|y = o(y^η). |
| Lemma 8.2 | (1/2π)∫R\|sin θ\| = 2R/π; the coefficient of log k is 2−(2a+1) = 1−2a > 0. |
| Prop. 8.3 | complex-valued competitors F_2 are treated correctly through (F_2)_R and (F_2)_I. |
| Lemma 9.1 | b_k = 2^{1−p}Γ(p+1)/(Γ(1+p/2+k)Γ(1+p/2−k)) and O(k^{−p−1}) are right. |
| Remark 9.3 | exponent 2−2a, product identities and the failure for F_L are right. |
| Remark 10.1, §10.1 | right; the integral over (0,∞) in the source does lose the kernel −1/(x+z). |

Writing: author line, Acknowledgments sentence (exactly once, unnumbered) and metadata are as prescribed; no e-mail address, no other names of tools. Abstract and introduction claim nothing beyond
the theorems; the abstract says that the printed right-hand side is correct only for p = 1.

## 3. Independent derivation of the main theorem, and comparison

I used a different route: Lubinsky's theorems as input (the paper proves them again), a Stieltjes representation in place of the argument principle, his interlacing in place of the comparison with
arcsin, and one formula for ψ_0' in place of Lemma 5.1 and of the winding number. Notation as in the paper.

*Input* (Lubinsky 2007, Theorems 1.1, 1.2): F is unique, even, real on R; n^pP_n(z/n) → F; |y_j|^p − F(±y_j) = (−1)^{j+r+1}μ with y_0 = 0, y_j ∈ [(j−1)π, jπ].

**Step 1 (omitted values).** Let Δ(t) = q(t) − t^{p/2}, −1 < c < 1, ℓ ∈ {m, m+1}. By alternation Δ − σcM has at least ℓ zeros in (0,1). Let X_c be the monic polynomial with ℓ of them as zeros. The
function R = (Δ − σcM)/X_c is analytic in C∖(−∞,0], bounded near 0, and tends to a real number κ at ∞ (κ = 0 if ℓ = m+1, κ = a_m if ℓ = m). Its boundary values satisfy
Im R(−x+i0) = −s x^{p/2}/X_c(−x). Cauchy's formula gives

    R(t) = κ + (s/π) ∫_0^∞ x^{p/2} dx / ( X_c(−x) (x+t) ),      t ∈ C∖(−∞,0],

where the integral converges because p/2 < ℓ. The sign of X_c(−x) is constant, so Im R(t) ≠ 0 for t ∉ R. Hence Δ ≠ σcM off the real axis, that is, G ≠ c in Q; since G(Q) is open, G(Q)∩[−1,1] = ∅. This
proves the consequence of Lemma 3.2 for both families at once, without counting zeros.

**Step 2 (the map).** Let Φ_m be the lift of G through cos with Φ_m(0) = 0, in the scaled variable. Re Φ_m is harmonic and bounded in Q; its boundary values are nondecreasing from 0 on [0,n], constant on
[n,∞), and in (0,π) on the imaginary axis. So Re Φ_m ≥ 0. After reflection it is a non-negative harmonic function in Π∖[n,∞), and it is ≤ π/2 at a fixed small x > 0 (as in Step 3 of Prop. 4.1). By Harnack's
inequality the Φ_m are locally bounded, and a subsequence tends to φ with cos φ = σ(F−z^p)/μ, φ(0) = 0, Re φ ≥ 0, φ nondecreasing on [0,∞). On the imaginary axis Im cos φ = −|s|y^p/μ, so 0 < Re φ < π there. Then ψ(z) = iφ(−iz)
maps H into H and satisfies (1.5) with L = μ/|s| = L_0.

**Step 3 (normalization).** By Herglotz ψ(z) = αz + O(log|z|) on rays, α = lim φ(y)/y. Since φ is nondecreasing and cos φ(y_j) = (−1)^j, φ(y_j) ≥ jπ ≥ y_j; so α ≥ 1. Since F has type at most 1 and
|F(−iz)| ≥ μ sinh(Re ψ(z)) − |z|^p, α cos θ ≤ 1 for all θ; so α ≤ 1. Thus ψ =: ψ_0 is a symmetric solution with constant L_0. This is Theorem 1.2(a).

**Step 4 (v' > 0).** As in the paper: Descartes' rule gives the signs (6.1), and p − x d/dx gives W ≥ p and (6.3).

**Step 5 (all other properties from v' > 0).** Let v_∞ = lim v ∈ (0,π]. Integration by parts gives

    ψ_0(z) = z + (1/π) ∫_0^∞ log((t+z)/(t−z)) v'(t) dt,      ψ_0'(z) = N(z²),   N(w) = 1 + (2/π) ∫_0^∞ t v'(t) dt / (t²−w).

(i) Re ψ_0(z) > Re z for Re z > 0, and u(x) > x. (ii) So sin v(x) ≤ x^p/(L_0 sinh x) → 0, and v_∞ = π because v_∞ > 0. This replaces Lemma 5.1 and gives ρ = O(x^p e^{−x}) at once. (iii) Im N > 0 in H, so Im ψ_0' > 0 in Q,
Im ψ_0' < 0 in the second quadrant, and ψ_0'(iy) = N(−y²) > 0. By (i) and symmetry ψ_0 maps Q, the positive imaginary axis and the second quadrant into themselves. By the Noshiro–Warschawski theorem it is univalent in
each quadrant, hence in H. (iv) φ_0'(y) = N(−y²) decreases, so φ_0 is strictly concave; with (1.8) this gives Theorem 1.6. Theorem 1.2(b) and (c) follow, and (d) by the expansion in Lemma 5.2.

**Step 6 (uniqueness in the symmetric class).** If ψ is a symmetric solution with v → π, then F_ψ = F and L = L_0 by Prop. 8.3 (or by Akhiezer's theorem). If ψ is symmetric with L = L_0, then F_ψ is extremal by Lemma 2.3 and F_ψ = F by
Lubinsky's uniqueness. In both cases cos φ = cos φ_0, and both functions are in [0,π) for small y > 0, so ψ = ψ_0. This gives Theorem 1.3 for symmetric ψ and Theorem 1.4(ii) without Section 7.

**Step 7 (uniqueness for L > L_0, second proof, for symmetric solutions with u(x)/x → 1).** By (1.5) and Step 6, v_1, v_2 → 0, so ψ_j(z) = z − A_j/z + O(|z|^{−3}) by Lemma 5.2. The function E = cosh ψ_1 − cosh ψ_2 is even, entire, real on R, E(0) = 0, and
|E(x)| ≤ C e^{|x|}/(1+|x|) on R. It vanishes at ±iη_k, where (ψ_1+ψ_2)(iη_k) = 2πik, η_k ∈ ((k−1)π, kπ), η_k = kπ − O(1/k). With S(z) = zΠ(1+z²/η_k²) the function E/(zS) is entire, tends to 0 along R, and has type 0, because the
indicator of S is |cos θ| and S has regular growth. So E = 0 and ψ_1 = ψ_2.

*Comparison.* The two routes agree in all assertions, constants and signs. The paper's route is self-contained: it proves the theorems of Bernstein and Lubinsky that I assumed. Step 5 is shorter than Lemmas 5.1 and 5.3 for ψ_0, but both lemmas
are needed for ψ_L, where v is not monotone; so I do not ask for a change. What my route does not replace is Prop. 7.1 for non-symmetric solutions and for symmetric ones with the weak normalization ψ(iy) ~ iy; there I checked the paper's
proof line by line, and it is correct.

## 4. Literature

**What was asked.** Conjecture 7.1 of Nazarov–Peherstorfer–Volberg–Yuditskii (arXiv version, p. 13; TeX source read): F has the form (7.1), where φ is the conformal map onto the region above a curve with L sin v sinh u = x, φ(0) = 0,
φ(z) ~ z. The constant L is not specified. The asymptote v → π is mentioned after the conjecture. An explicit solution is named in the introduction as the missing step; it is not part of the conjecture.

**What was known.** Existence of μ(p) and μ(p) = A(p) (Bernstein); uniqueness of F, convergence of the scaled polynomials, the inclusion y_j ∈ [(j−1)π, jπ] for the alternation points (Lubinsky); a sufficient criterion (Akhiezer); the conformal
representation of the best polynomials for a > 0. For a = 0 no structure theorem was known. I found no later proof, refutation or partial result (citing works of the 2009 paper and of Lubinsky 2007, preprint server, web search).

**Does the paper answer the question?** Yes. Theorem 1.2 proves the conjecture for p = 1 as printed, and for the other p with sgn(x)|x|^p on the right; Prop. 1.5 shows that this correction is necessary. It identifies L, and Theorems 1.3, 1.4 show
exactly how far the listed conditions determine the map. The explicit solution remains open, and the paper says so (§1.4, §10.3).

| Source | Checked | Result |
|---|---|---|
| Bernstein 1914 | Crossref record | title "… de degrés donnés", Acta Math. 37, 1–57: right in the paper. Text not opened; content as reported by Lubinsky |
| Bernstein 1938 | Math-Net record im3513 | vol. 2, no. 2, 169–190, in Russian: right in the paper. The French part 181–190 is what Lubinsky cites; 169–180, in the 2007 and 2009 papers, is the Russian part. Text not opened |
| Akhiezer 1965 | original, p. 113 | Theorem 1: with s = 1, Φ = 1, type σ, condition (2) reads y e^{σy}/Ω(iy) → 0. For σ = 1 this is (9.3). The paper states the theorem correctly |
| Nikolskii 1947; Raitsin 1968, 1969 | through Lubinsky 2007, 2017 | L^1 and L^2 constants, L^p limit relation. Not needed; see m2 |
| Varga–Carpenter 1985 | Crossref record; value through Lubinsky | μ(1) = 0.28016 94990…; Bernstein's guess was 1/(2√π) = 0.28209… |
| Lubinsky 2007 | author's version, 14 Nov. 2005 | Theorems 1.1, 1.2; quotations from Remark (b) are exact; the expectation is repeated after Theorem 3.2; Remark (a) prints y e^{2y}/Ω(iy) for type 1; Section 3 has type 2. All as stated in the paper |
| Lubinsky 2006, 2017; Ganzburg–Lubinsky 2008 | author's versions | interpolation series, L² function; Problems 2.1 and 2.2 are quoted correctly |
| Peherstorfer–Yuditskii 2007 | TeX source, journal page | Theorem 7.1 is for \|x\| and has y on the right. J. Math. Phys. Anal. Geom. 3 (2007), no. 1, 95–108: right |
| Eremenko–Yuditskii 2007 | arXiv version | Theorem 3 is the statement meant; the curve arccos(ch B/ch t)+it is explicit |
| Eremenko–Yuditskii 2011 | arXiv version | sgn(x) on [−A,−1]∪[1,B]; compositions of conformal maps; nothing on \|x\|^p. See m4 |
| Eremenko–Yuditskii 2012 | arXiv version | §6 treats sgn(x) on two rays; the 2009 paper is only listed in the references; nothing on Conjecture 7.1 |
| Nazarov–Peherstorfer–Volberg–Yuditskii 2009 | TeX source | Theorem 5.1, (5.3), (7.1)–(7.7), all quotations exact |
| Ganzburg 2021 | arXiv version | limit theorems for \|x\|^{α+iβ}; says that the constants are known only in L^1 and L^2; no structure theorem. Citation not needed |
| Boas, Theorem 6.2.4 | through papers that quote it (p. 82) | right number and statement |
| Garnett, Chapter I, Section 3 | not opened | content is standard |

Also looked at without overlap: Revers 2018, Gorbachev 2026 (arXiv:2607.02669), Colbrook–Drysdale 2026 (arXiv:2610.31546), Ortega-Cerdà–Radchenko–Seip 2026 (arXiv:2612.21879). One repository record of 2026, "Unimodality of a ratio of Bernstein
approximation constants", refused access from this machine; I know only its title.

## 5. Replacement texts

Each old text occurs exactly once in `main.tex`.

**m1 (§1.1).** Old:

```
Let $p>0$ be a number that is not an even integer. For $n\ge0$ let
```

New:

```
Let $p>0$ be a number that is not an even integer, and let $[p/2]$ denote the integer part of $p/2$. For $n\ge0$ let
```

**m2 (§1.1).** Old:

```
Neither $F$ nor $\mu(p)$ is known explicitly. For $p=1$,
```

New:

```
Neither $F$ nor $\mu(p)$ is known explicitly; for the norms of $L^1$ and $L^2$ in place of the uniform norm the corresponding constants and functions are known, see \cite[Section~2]{Lu17}. For $p=1$,
```

**m3 (§1.4).** Old:

```
For $0<a<1$ the representation of the best polynomial by a conformal map is \cite[Theorem~5.1]{NPVY}. Its proof uses
```

New:

```
For $0<a<1$ the representation of the best polynomial by a conformal map is \cite[Theorem~5.1]{NPVY}; the case $p=1$ is contained in the earlier paper \cite[Theorem~7.1]{PY}. The proof in \cite{NPVY} uses
```

**m4 (§1.4).** Old:

```
is the theorem of Eremenko and Yuditskii \cite{EY07} on the approximation of $\sgn(x)$ by entire functions, in which the curve is explicit; see also their survey \cite{EY12}.
```

New:

```
is the theorem of Eremenko and Yuditskii \cite[Theorem~3]{EY07} on the approximation of $\sgn(x)$ by entire functions, in which the curve is explicit; see also \cite{EY11} and their survey \cite{EY12}.
```

**m4, reference (a).** Old:

```
J. Anal. Math. \textbf{101} (2007), 313--324; arXiv:math/0604324.
```

New:

```
J. Anal. Math. \textbf{101} (2007), 313--324; arXiv:math/0604324 (the numbering is that of the arXiv version).
```

**m4, reference (b): new entry before the entry EY12.** Old:

```
\bibitem{EY12}
```

New:

```
\bibitem{EY11}
A.~Eremenko and P.~Yuditskii, \emph{Polynomials of the best uniform approximation to $\operatorname{sgn}(x)$ on two intervals}, J. Anal. Math. \textbf{114} (2011), 285--315; arXiv:1008.3765.

\bibitem{EY12}
```

**m5 (§1.4).** Old:

```
We read \cite{Lu07} in the author's version of November 2005 (dated November 14, 2005), and we did not have access to the printed version, so that the numbering and the quoted words may differ there.
```

New:

```
We read \cite{Lu07} in the author's version dated November 14, 2005. We did not have access to the printed version, and the numbering and the quoted words may differ there.
```

**m6 (after Theorem 1.7).** Old:

```
while for the extremal function they tend to $0$. This is the difference that matters.
```

New:

```
while for the extremal function they tend to $0$. By the next theorem this difference distinguishes the extremal function.
```

**m7 (Remark 3.4): delete the remark.** Old:

```
\begin{remark}\label{rem:strip}
The substitution $z=\sin w$ maps the strip $\{0<\Re w<\frac\pi2\}$ onto $\Pi\setminus[1,\infty)$. The Poisson formula for the strip gives the identity
\[
\Phi(\sin a)-2\ell a=\frac1\pi\int_{-\infty}^\infty\Re\Phi(i\sinh|\tau|)\,\frac{\sin2a}{\cosh2\tau-\cos2a}\,d\tau\qquad\Bigl(0<a<\frac\pi2\Bigr),
\]
which refines \eqref{eq:compare} on the interval $(0,1)$. In the scaling limit of the next section it becomes the first formula in \eqref{eq:phireal}. We do not use it.
\end{remark}
```

New: nothing (the remark and the empty line after it are removed; it is the last numbered item of Section 3, so no other number changes).

**m8 (Remark 9.3).** Old:

```
This function is of exponential type, because the differences $y_{k+1}-y_k$ are bounded from below: the derivative of $|x|^p-F_1$ is bounded on $[1,\infty)$, by \eqref{eq:repr}, because $\phi_0'$ is bounded there, and by Bernstein's inequality for the bounded function $F_1-F$.
```

New:

```
This function is of exponential type, because the differences $y_{k+1}-y_k$ are bounded from below. Indeed, the derivative of $|x|^p-F_1$ is bounded on $[1,\infty)$: for $|x|^p-F$ this follows from \eqref{eq:repr}, since $\phi_0'$ is bounded there, and for the function $F-F_1$, which is bounded on $\R$, it is Bernstein's inequality.
```

## 6. Numerical checks (evidence only; own code in `code_audit2/`)

The output of each script `X.py` is in `X_output.txt`.

| Script | What it tests | Result |
|---|---|---|
| `families.py` | Lemmas 3.1–3.3 for p = 0.5, 1, 1.5, 3, 3.7, 5.3, 7.2 and both families | all signs as in Lemma 3.1(iii), one defect in family II; \|G\| ≤ 1 on [0,1] and > 1 on (1, 2.2]; G avoids [−1,1] on 60 random paths per case; the quantity in (3.4) stays in [0, 3.129] |
| `limit.py` | §10.2, Figure 1, Prop. 6.1 | μ(1/2) = 0.348648232726, μ(1) = 0.280169499024, μ(3/2) = 0.178360331693, μ(3) = 0.591106958627; x_1,…,x_4 = 1.203326, 3.742244, 6.659259, 9.693285; y_k/π for L = 1/2: 0.64403854, 1.74299716, 2.81466493, 3.85700341. All digits printed in §10.2 are right. W > p, v' > 0, u > x on a grid in (0, 8]. Every plotted point of Figure 1 is within 0.012 of the computed curve |
| `c1.py` | c_1 for p = 1, two methods | 2.72134; "2.7213…" is right |
| `classes.py` | Theorems 1.4(iii), 1.7 for nine pairs (p, L/L_0) | j_0(m) does not depend on m for m = 12,…,28; y_1,…,y_5 are in the open intervals. In seven cases v is back below 0.016 at x = 16. For (3, 1.5) and (5.3, 2) v is still near its maximum at x = 16, the end of the range, so the return to 0 is not visible there |
| `route2.py` | formulas of Section 3 | Step 1: relative error below 1e−48 in both families; Step 5: Im ψ_0' > 0 and Re ψ_0 > Re z at 120 random points of Q for p = 0.5, 1, 3 |
| `nonsym.py` | open question 3 | see Section 8 |

On the same grid u is increasing for all four p, as open question 2 suggests.

## 7. Sheet N155

File `problems/N155-structure-of-the-bernstein-extremal-entire-funct/problem.tex`, md5 `44ea7c21faeb048012d6aea11207b3b8`. All four proposed corrections are **right**. I found one more (S5). Each old text occurs exactly once; all replacements
together compile without warnings (5 pages) and are in `code_audit2/sheet_fixes.diff`.

**S1. Lubinsky's Remark (a).** Confirmed in the author's version: the remark after Theorem 1.2, which concerns exponential type 1, prints lim y e^{2y}/Ω(iy) = 0 and says "This limit apparently fails in our case". Akhiezer's condition (2) for type σ has e^{σy}. So the condition for type 1 has e^y, and it holds for F, because |Ω(iy)| ≥ c y² e^y. With e^{2y} it is the condition for type 2, which is the normalization of Lubinsky's Section 3.

Old:

```
So Akhiezer's condition holds for the extremal function $F$ (Remark~(a) in \cite{Lu07} says that it apparently
fails), and this gives a second proof that $F$ is unique.
```

New:

```
So Akhiezer's condition holds for the extremal function $F$, and this gives a second
proof that $F$ is unique. (Remark~(a) after \cite[Theorem~1.2]{Lu07} says that the condition apparently fails, but it is printed there with $e^{2y}$ in place of $e^y$. This is the form for
exponential type $2$, the normalization of Section~3 of \cite{Lu07}. For exponential type $1$ the condition has $e^y$, and it holds.)
```

**S2. Bernstein 1938.** Confirmed by Math-Net (im3513): vol. 2, no. 2, pp. 169–190, language Russian.

Old:

```
\bibitem{Bern2} S.~Bernstein, \emph{On the best approximation of $|x|^p$ by polynomials of very high degree}, Izv.\ Akad.\ Nauk SSSR (1938), 169--180.
```

New:

```
\bibitem{Bern2} S.~N.~Bernstein, \emph{On the best approximation of $|x|^p$ by means of polynomials of very high degree} (Russian; French version on pp.~181--190), Izv.\ Akad.\ Nauk SSSR Ser.\ Mat.\ \textbf{2} (1938), no.~2, 169--190.
```

**S3. Bernstein 1914.** Confirmed by the Crossref record: "… par des polynomes de degrés donnés". The form "des degrés" comes from the reference list of the 2009 paper (which also has vol. 27 in place of 37; the sheet has 37, which is right).

Old:

```
par des polynomes des degr\'es donn\'es
```

New:

```
par des polynomes de degr\'es donn\'es
```

**S4. Peherstorfer–Yuditskii.** Confirmed by the journal page: J. Math. Phys. Anal. Geom. 3 (2007), no. 1, 95–108.

Old:

```
by rational functions with prescribed poles}, arXiv:math/0608253 (2006).
```

New:

```
by rational functions with prescribed poles}, J.\ Math.\ Phys.\ Anal.\ Geom.\ \textbf{3} (2007), no.~1, 95--108; arXiv:math/0608253 (Theorem~7.1 is quoted from the arXiv version).
```

In the text (corrections to the printed text, item (ii)) "preprint" becomes "paper".

Old:

```
formula of the earlier preprint \cite[Theorem~7.1]{PY06}
```

New:

```
formula of the earlier paper \cite[Theorem~7.1]{PY06}
```

**S5 (new). Wrong theorem numbers.** Theorems 3.1 and 4.1 of the 2009 paper concern Laurent approximation of sgn(x). The representation, the linear equation (6.12) and the limit (1.1) for |x|^p with a > 0 are in Theorems 5.1 and 6.1.

Old:

```
\cite[Thms.~3.1 and 4.1]{NPVY}
```

New:

```
\cite[Thms.~5.1 and 6.1]{NPVY}
```

## 8. Remarks without required action

1. **Open question 3 (§10.3).** The answer seems to be yes. For p < 2 and L > L_0 let y_k be the points (2.8) for ψ_L and S(z) = zΠ(1+z²/y_k²). Then D = S/sinh ψ_L is analytic and bounded in H, D(0) = 0, and D sinh ψ_L is real on R. So D solves the
   linearization of (1.5) at ψ_L; it is real on the imaginary axis, so it is not symmetric. For L = L_0 the same function grows like z², in agreement with Theorem 1.3. Numerically, for p = 1 and L = 1/2, there is a one-parameter family of
   non-symmetric solutions (`code_audit2/nonsym.py`; for the member with h = 0.1 in the notation of the script, ψ(1) ≈ 1.505+1.205i and ψ(−1) ≈ −1.451+1.443i; the values for m = 8, 11, 14, 17 differ by terms of order m^{−2}). This is evidence, not a proof. If the authors want to mention it, the
   following text compiles in place of the question (not in `fixes.diff`):

```
\item[3.] \emph{Solutions without symmetry.} By Theorem~\ref{thm:unique} there are none with $v\to\pi$. Does \eqref{eq:EQ} have solutions that are not symmetric for $L>L_0$? For $p<2$ the linearization of \eqref{eq:EQ} at $\psi_L$ suggests that it does. Let $y_k$ be the points \eqref{eq:yj} for $\psi_L$ and $S(z)=z\prod_{k\ge1}(1+z^2/y_k^2)$. The function $D=S/\sinh\psi_L$ is analytic and bounded in $\HH$, it is continuous on $\ol\HH$ with $D(0)=0$, and $D\sinh\psi_L$ is real on $\R$; but $D$ is real on the imaginary axis, so it does not respect the symmetry.
```

2. If m7 is adopted, the line "Remark 3.4" in the table of `STATUS.md` has to go. No other number changes.

3. Limits of this audit. Not opened: the printed version of Lubinsky 2007, the texts of Bernstein 1914 and 1938, Varga–Carpenter, Boas and Garnett (see the table in Section 4). The numerical checks are evidence only; no step of the proofs depends on them.
