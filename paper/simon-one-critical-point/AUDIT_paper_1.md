Curated by Paata Ivanisvili

# N149, audit 1 of the paper `paper/simon-one-critical-point/main.tex`

Audited version: md5 17a60f4e9055729e758b1bad5843afb2 (29 pages, 23 references). Numbers of statements and formulas are those of the PDF. The second paper audit was not read.

## Verdict: ACCEPT WITH FIXES

All theorems, propositions, lemmas and corollaries are VALID as stated. I derived every step again; no gap was found in a proof, and no hypothesis of a quoted theorem is violated. One fix is required: the abstract and Section 1.4 say that the scaling limit of H_A is an energy of the Korteweg–de Vries equation, but the paper proves only an inequality for it (Lemma 8.2); the missing argument is short and is given in fix 1. It is used in no proof. The other fixes are credits, one sentence in a proof that is false as written (harmless), and wording.

## 1. Statement by statement

| Statement | Result | What was derived or tried |
|---|---|---|
| Lemma 2.6 (two-sided Geronimus relations) | VALID | (2.17) and (2.19) recomputed: P_n = τ_n(A_{n+1}+zB_{n+1}), R_n = τ_n^{-1}(A_{n+1}−zB_{n+1}), elimination of R_n, 1+τ_n^{-2} = 2/(1+α_n), Kw = (ζ+ζ^{-1})w with a_n² = (1−α_{n−1})(1+α_n); a_{2l−2}a_{2l−1} = p_l and a_{2l−1}²+a_{2l}²−2 = q_l; behaviour at n → ±∞, u_l = z^l(𝔞+βz^{1−2l}); the case z = 1 (elimination of R_n is then trivially correct), the ground state identity, −2 ≤ J_x ≤ 2. The expansion (2.18) recomputed. Numerically: 𝔞_x = 𝔞 to 10⁻¹⁴ and H_A(Γ(α)) = ½H_{W_A}(α) to 12 digits, sup norms up to 0.95. The matrix K is known (Delsarte–Genin), see fix 6 |
| Lemma 2.3 (sum rule) | VALID | Step 1: recursion for v_n, v_n(0), Wronskian. Step 2 (finite sections): det(E−J_x^R) = Π·y_{−R−1} proved by the three-term recursion for the minors; κ_R(z) = z^{−R}/(1−z²) is the same for J_x and J_0; y_{−R−1} = κ_R z^{−R−1}(𝔞(z)+𝔟(z)z^{2R+2}−𝔟(1/z)z^{2R+2}−𝔞(1/z)z^{4R+4}); the bound Ckρ^k for the traces gives dominated convergence. Step 3: orientation, branch of √(E²−4), [E^{k−1}], Φ′ from the Stieltjes transform of the semicircle. Step 4: signs, γ_0, K′(ζ) = W(ζ)/ζ, both signs of ζ. Numerically 12 digits for six weights, with up to four eigenvalues outside [−2,2] on both sides |
| Propositions 11.1, 11.2 | VALID | see Sections 2 and 3 of this report |
| Lemmas 2.1, 2.2 | VALID | step relation (2.4), h = 0 if α_n = 0, invariance under phases, weak lower semicontinuity |
| Lemma 2.5, (2.16) | VALID | all three parts of (2.9) are in the source with these hypotheses (J ∈ 𝒥, A ≥ 0 on ℝ) |
| Theorem 3.1 | VALID | (V1)–(V6), existence and finiteness of the cells, (3.3)–(3.8), homogeneity step with λ = 1+δ_j^{1/2}, compactness; (R) is used only for sequences in H^M_c |
| Lemmas 4.1–4.4, Corollary 4.5, Lemma 4.6 | VALID | cancellation for alternating sums of odd length, count (C/t)^{j−1}/(j−1)!, uniformity in s; polarization with (j!)²; reduction to γ_i ≤ ⌈d/2⌉; weight count; the scattering formula. One false (harmless) sentence, fix 8. Numerically: all parts H_{2j}(α^t), j ≤ m+1, are of order t^{2m+1} for N, m ≤ 3 |
| Lemma 5.1, Proposition 5.2 | VALID | (S1), (S2), weak-* limits, f = −ḡ, two values of ξ |
| Proposition 6.1 | VALID | the terms (a), (b), (c); Σ1/r_i = 1; γ_i ≤ M; constants uniform in δ_0; order of choice of δ_0 and δ |
| Theorems 1.5, 1.1 | VALID | (H1)–(H4) for both rows of the table; truncation. Attempts to refute the lower bound: minimization of H_W/(2^{−m}‖(S^N−1)^mα‖²+‖α‖_{2m+2}^{2m+2}/(m+1)) over 60–66 complex coefficients with exact gradients (N ≤ 3, m ≤ 4): smallest quotient 0.54; minimization of the KdV energy quotient for m = 1, 2, 3: 0.187, 0.019, 0.013, all positive |
| Lemma 8.1, 8.2, 8.3, Proposition 8.4 | VALID | Miura limit (8.3) recomputed, Euler–Lagrange step, both contributions of Lemma 8.2 with constants, (W1)–(W3), Herglotz representation of log g, c² = 4. Numerically H_A(x^t)/t^{4m+3} tends to the KdV energy for m = 1, 2, 3 |
| Theorem 1.2, Corollary 1.3 | VALID | Step 0 (Lemma 2.5(b) twice, Wiener's lemma on ℓ^∞ and ℓ²), count of boundary terms; W_A = 2^m(1−cos 2Nθ)^m A_*; (1.7) and (9.1) also numerically |
| Lemma 10.1, Theorem 1.4 | VALID | recursion for A_n, B_n, gauge transformation, constant 4^{2k}/π; Leibniz step for k ≥ 2; blocks. Numerically (k = 2): the scattering side grows with μ (4.6, 5.4, 6.6 times 10⁴ for μ = 0, 6, 12), N_b does not |
| Remarks 2.4, 3.2 | VALID | |
| Remark 11.3 (second proof) | not a proof; plausible | Hölder's inequality and the scaling of L‖x‖² and L³‖x‖² are right; the rest is only described, as the text says |

## 2. Proposition 11.1

Step 1: if 2ω_1−ω_2 ∈ Ω for all pairs, then Ω is invariant under 2𝒢, 𝒢 is finite and cyclic, and Ω is one or two cosets of 2𝒢; one of two cosets is impossible because then the differences lie in 2𝒢. Correct, also for |Ω| = 1, 2. Step 2: the frequencies in the point ω_* are Δ and 2Δ, both nonzero. The normal form is correct: terms of degree 1 are oscillating at all orders, so P is diagonal and the nonoscillating off-diagonal part of order ε³ is the cubic form. The frequencies (j_1−j_2+j_3)Δ are Δ, 0, 2Δ, 2Δ, Δ, Δ, 3Δ, 2Δ, so only (1,2,1) and, if 3Δ ≡ 0, (2,1,2) count, and both coefficients are positive. Numerically |𝔟(e^{iω_*})|/ε² agrees with |∫β| to 5 digits for four pairs of points (right angle, a generic pair, a pair of an equilateral triangle, a side of a pentagon). Step 3: ε⁵ against ε^{2m+1}; m ≥ 3 is needed and used.

## 3. Proposition 11.2

U_n = −ηϑ cos μ(2n+1); −⟨J_xu,u⟩−2‖u‖² = ΣU_nv_n²−Σp_n(v_n−v_{n−1})²; the third-order term is at most Cη³μ²Σg_n²; the constant term of the bracket is η²ϑ²τ(1−2τ sin²μ) ≥ δ because 2τ sin²μ ≤ ½; all remainders are O(η²μ²(C_1^{−1}+C_1^{−2}+η))Σg_n². Numerically the quotient of the trial function is 0.90δ for C_1 = 60 and 0.99δ to 1.00δ for C_1 = 200 (needed: δ/3), and the number of eigenvalues at distance at least δ/3 below −2 is 0.047·Ληµ in four cases. With η = μ², Λ ≈ μ^{−11}: H_A ≥ cμ and N_b ≤ C(μ^{4k−7}+μ⁴), so k ≥ 3 is needed and used. By symmetry the statement holds with 2 and −2 exchanged.

## 4. Sources opened

- Nazarov–Peherstorfer–Volberg–Yuditskii, arXiv version 3, complete: Theorem 1.4, (10), Corollary 2.3, Corollaries 3.3 and 3.4, Theorem 6.4, Lemma 6.8, Section 6.3. Quoted correctly.
- Killip–Simon: Theorem 1. Kupin 2004: Theorem 0.1 (J−J_0 compact, ℓ⁴, second differences in ℓ², exponents 5/2 and 7/2: this is k = 1). Kupin 2005: Theorem 3, Corollary 4, Section 6.2, including the words "presently appears to be out of reach". The further series there (γ_k(a), 3 ≤ k ≤ [m/2+1]) do converge automatically: Σ(α_j^k−α_j⋯α_{j+k−1}) is a telescoping sum plus terms O(|α|^{k−2}|∂α|²). Quoted correctly.
- arXiv:2605.06722, version 1, Sections 1, 3, 8, 9: Proposition 8.4 is quoted correctly, and **it is false as the paper says**. For k ≥ 3 the counterexample α_n = a e^{ian} needs no discussion of the excluded terms (fix 4). The second example (n^{−s}) is correct too: the terms are i^{m+1−k}n^{−s(m+1+k)}(1+o(1)). The wrong step is Hölder's inequality "with an additional harmless constant factor"; the sum of the reciprocals is (m+1+k)/(2m+2) < 1. Theorems 8.5, 8.6, 9.1 depend on it. arXiv:2604.23032, Proposition 5.6: only a sketch, as the paper says.
- Yan 2018 (Theorem 4, Lemmas 4–6), Yan 2026, Lukic 2013 (Conjecture 1.2, Theorems 1.3, 2.1), Lukic 2016 (Theorem 1.1), Simon–Zlatoš (Theorems 1.3, 1.4), Golinskii–Zlatoš (Theorem 1.4), Breuer–Simon–Zeitouni (Theorem 7.1), Du (Theorems 4.52, 5.9, 5.12), Denisov–Kupin (Theorem 2.3), Laptev–Naboko–Safronov (Theorem 1.2), Denisov 2004 (statement), Laurens ((1.10), (2.7)), Koch–Tataru (the density in Section 5 for m = 2 is their H_4). Companion papers I and II: the statements that are cited. All quotations are correct; what is missing is in fixes 2, 3, 5, 6, 7.
- Bibliographic data: compared with Crossref, correct.
- New work: arXiv searched on 30 December 2026 (Verblunsky, higher-order Szegő, Lukic conjecture, Killip–Simon, sum rules); nothing that contains the theorems.

## 5. Compilation

Three runs of pdflatex: 29 pages, no errors, warnings, undefined references or bad boxes. With all fixes below: compiled as well.

## 6. Fixes

### Fix 1 (required). The limit energy on the line is a KdV energy

The abstract and Section 1.4 state it; Section 8 proves only "≥" (Lemma 8.2). The new text gives the proof. (Constants: ½·2^{2m+1}·2^{2m+1}/(2π) = 4^{2m+1}/(4π), and ξ = 2k gives 4^{4m+2}/π, the constant in Lemma 8.2, Step 2. Checked numerically against the polynomial densities for m = 1, 2: program t9; the limit itself for m = 1, 2, 3: program t7.)

```latex
Indeed, by the trace formulas of Zakharov and Faddeev (see for example \cite[(2.7)]{La}) the right side of Lemma~\ref{lem:scatterR} is such an energy, if all eigenvalues of $-\frac{d^2}{dx^2}+V_\pm$ are included and the constants are chosen suitably; we do not use this.
```

```latex
Indeed, let $g,h\in C_c^\infty(\R;\R)$, $V_+=g^2-g'$ and $V_-=h^2+h'$; so $V_\pm=-\frac12u_\pm$ for $u=\cM(g,h)$. We divide the equality in \eqref{eq:miurasmall} by $t^{4m+3}$ and let $t\to0$, as in Steps~1 and 2 of the proof of Lemma~\ref{lem:ordersR}. With Lemma~\ref{lem:scatter} for $N=2$, $\theta_0=0$ and $2m+1$ in place of $m$ we get
\[
E(\cM(g,h))=\frac{4^{2m+1}}{4\pi}\int_\R\xi^{4m+2}\bigl(\log|a(\xi;g)|^2+\log|a(\xi;h)|^2\bigr)d\xi=\frac{4^{4m+2}}\pi\sum_\pm\int_0^\infty k^{4m+2}\log|a(k;V_\pm)|^2\,dk .
\]
For the second equality note that for real $q$ the function $e^{ikx}a_x+e^{-ikx}b_x$, formed with the solution of \eqref{eq:ZS} for $\xi=2k$, solves $-\psi''+(q^2-q')\psi=k^2\psi$; hence $|a(2k;g)|=|a(k;V_+)|$ and $|a(2k;h)|=|a(2k;-h)|=|a(k;V_-)|$. The operators $-\frac{d^2}{dx^2}+V_\pm$ are nonnegative, because $-\frac{d^2}{dx^2}+q^2-q'=(-\frac d{dx}+q)(\frac d{dx}+q)$. So by the trace formulas of Zakharov and Faddeev (see for example \cite[(2.7)]{La}) $E(\cM(g,h))$ is a constant multiple of the sum of the values of one of the conserved energies at $V_+$ and $V_-$. Both sides are integrals of polynomials in the derivatives of $u$ with monomials of degree at least $2$. So by Step~3 of the proof of Lemma~\ref{lem:ordersR} they are equal for all $u$, with $V_\pm=-\frac12u_\pm$. We do not use this.
```

### Fix 2 (recommended). One critical point: known cases

The present sentence can be read as if both assumptions were needed, and the case α ∈ ℓ⁶ is missing (paper II; Du, Theorem 5.9: even weights with a zero of order at least 4 at θ = 0, α ∈ ℓ⁶, (S−1)α ∈ ℓ³).

```latex
For all $m$, \eqref{eq:one} was known under the additional assumptions $\alpha\in\ell^4$ (Golinskii and Zlato\v{s} \cite[Theorem~1.4]{GZ}, also for several critical points) and $(S-e^{-i\theta_0})\alpha\in\ell^2$ (Lukic \cite[Theorem~1.1]{Lu16}), and the implication ``$\Leftarrow$'' was known without additional assumptions (Yan \cite[Theorem~4]{Yan18}).
```

```latex
For all $m$, \eqref{eq:one} was known under each of the following additional assumptions: $\alpha\in\ell^4$ (Golinskii and Zlato\v{s} \cite[Theorem~1.4]{GZ}, also for several critical points); $(S-e^{-i\theta_0})\alpha\in\ell^2$ (Lukic \cite[Theorem~1.1]{Lu16}); $\alpha\in\ell^6$ (\cite[Theorem~5]{II}; if also $(S-e^{-i\theta_0})\alpha\in\ell^3$ and $m\ge2$, this is contained in the unrefereed preprint \cite[Theorem~5.9]{Du}). The implication ``$\Leftarrow$'' was known without additional assumptions (Yan \cite[Theorem~4]{Yan18}).
```

### Fix 3 (recommended). The withdrawn preprint

arXiv:2601.12332 (18 January 2026) claimed the modified conjecture for all multiplicities, so also "⇒" for one critical point. Version 2 (25 January 2026) is a withdrawal ("The proofs of Theorem 3.9 and Lemma 4.1 are incorrect"). Paper II mentions it, this paper does not.

```latex
there the estimate of the terms of degree $4$ and $6$ (Proposition~5.6) is stated without a detailed proof.
```

```latex
there the estimate of the terms of degree $4$ and $6$ (Proposition~5.6) is stated without a detailed proof. (A preprint of January 2026 by the same author, arXiv:2601.12332, which claimed the modified conjecture of \cite{Lu13} for all multiplicities, has been withdrawn.)
```

### Fix 4 (recommended). Counterexample to Proposition 8.4 of the preprint: take k ≥ 3

Proposition 8.4 excludes monomials of the "quartic principal block", k = 2. With k ≥ 3 the reader need not know what this block is.

```latex
Let $\alpha_n=a\,e^{ian}$ with $0<a<1$ and $M_n=(\Delta^{m+1-k}\alpha)_n\,\bar\alpha_n|\alpha_n|^{2k-2}$.
```

```latex
Let $3\le k\le m$, so that no term is excluded, let $\alpha_n=a\,e^{ian}$ with $0<a<1$, and let $M_n=(\Delta^{m+1-k}\alpha)_n\,\bar\alpha_n|\alpha_n|^{2k-2}$.
```

### Fix 5 (recommended). Credit to Lukic for the mechanism of Proposition 11.1

The end of the introduction of Lukic 2013 says that new exceptional points outside the set of critical points are possible for slowly decaying coefficients and that for large multiplicities the conjecture would then be false.

```latex
Our Proposition~\ref{prop:polygon} has the same mechanism as the example of Yan \cite{Yan26}: two waves produce a third one.
```

```latex
Our Proposition~\ref{prop:polygon} has the same mechanism as the example of Yan \cite{Yan26}: two waves produce a third one. That such new exceptional points could make the conjectures fail for large multiplicities was already suggested by Lukic at the end of the introduction of \cite{Lu13}.
```

### Fix 6 (recommended). Credit to Delsarte and Genin for the matrix K in Lemma 2.6

The Jacobi matrix with zero diagonal and squared entries (1−α_{n−1})(1+α_n), the variable z^{1/2}+z^{−1/2} and the combination Φ_n+Φ_n^* (here P_n) are the Delsarte–Genin transformation; see Derevyagin, Vinet and Zhedanov, Section 4, formulas (4.1)–(4.3), with the same sign convention. Three pairs.

```latex
We need a two-sided version. It is a discrete Miura transformation.
```

```latex
We need a two-sided version. It is a discrete Miura transformation. The matrix $K$ in the proof and the sum $P_n$ of the two components of a solution are known from the transformation of Delsarte and Genin \cite{DG} for real Verblunsky coefficients; see also \cite[Section~4]{DVZ}.
```

```latex
\bibitem{De}
S.~A.~Denisov,
```

```latex
\bibitem{DG}
P.~Delsarte and Y.~Genin, \emph{The split Levinson algorithm}, IEEE Trans. Acoust. Speech Signal Process. \textbf{34} (1986), no.~3, 470--478.

\bibitem{De}
S.~A.~Denisov,
```

```latex
\bibitem{Du}
Z.~Du,
```

```latex
\bibitem{DVZ}
M.~Derevyagin, L.~Vinet and A.~Zhedanov, \emph{CMV matrices and little and big $-1$ Jacobi polynomials}, Constr. Approx. \textbf{36} (2012), no.~3, 513--535; arXiv:1108.3535.

\bibitem{Du}
Z.~Du,
```

### Fix 7 (recommended). Credit for the rigidity argument

The relation f = −ḡ on the real line (and Re g = 0 in Lemma 8.3) is the definition of a reflectionless potential, and "|a| → 1 implies that local limits are reflectionless" is the idea of Breimesser–Pearson and Remling. Two pairs.

```latex
The argument is local: it uses the behaviour of the potentials $v_j$ only in the cell.
```

```latex
The argument is local: it uses the behaviour of the potentials $v_j$ only in the cell. (Potentials whose half-line reflection coefficients are related in this way are called reflectionless. That limits of operators with absolutely continuous spectrum are reflectionless is a principle of Breimesser, Pearson and Remling; see \cite{Re}.)
```

```latex
\bibitem{Si1}
B.~Simon,
```

```latex
\bibitem{Re}
C.~Remling, \emph{The absolutely continuous spectrum of Jacobi matrices}, Ann. of Math. (2) \textbf{174} (2011), no.~1, 125--171.

\bibitem{Si1}
B.~Simon,
```

### Fix 8 (recommended). A false sentence in the proof of Lemma 4.6

α^t_n can be 0 by cancellation although some ζ_l(tn) ≠ 0, and then G_n ≠ I. Only large |n| matter.

```latex
Outside the support of $\alpha^t$ we have $G_n=I$.
```

```latex
If $tn$ is outside the supports of all $\zeta_l$, then $G_n=I$.
```

### Fix 9 (recommended). Regular polygons with one and with two vertices

The convention stands only in Section 11.1, but the last claim of the second sentence of the abstract and the sentence after Theorem 1.1 are false for {0, π}, m ≥ 3, without it.

```latex
More generally, the critical points may be the vertices of a regular polygon with equal multiplicities.
```

```latex
More generally, the critical points may be the vertices of a regular polygon with equal multiplicities. (In this paper one point and two opposite points are regarded as regular polygons.)
```

### Fix 10 (optional). Proposition 11.2, Step 1: size of Λ, "below"

```latex
There are at least $c\,\Lambda\eta\mu$ such sequences $u$ whose supports are disjoint and not adjacent. By the min--max principle $J_x$ has at least $c\,\Lambda\eta\mu$ eigenvalues below $-2-\delta/3$.
```

```latex
If $\Lambda\eta\mu$ is large, there are at least $c\,\Lambda\eta\mu$ such sequences $u$ whose supports are disjoint and not adjacent. Then by the min--max principle $J_x$ has at least $c\,\Lambda\eta\mu$ eigenvalues in $(-\infty,-2-\delta/3]$.
```

### Fix 11 (optional). Section 1.2: on which space A(J_0) acts

```latex
The Taylor expansion of the series at $J_0$ begins with $\frac12\ang{A(J_0)\ddj,\ddj}$, and the authors believe
```

```latex
The Taylor expansion of the series at $J_0$ begins with $\frac12\ang{A(J_0)\ddj,\ddj}$, where $A(J_0)$ acts on sequences on $\Z$ \cite[Lemma~6.8]{NPVY}, and the authors believe
```

### Fix 12 (optional). Jacobi matrices: the case dj ∈ ℓ⁴

```latex
here the sufficiency is due to Kupin, as explained above.
```

```latex
here the sufficiency is due to Kupin, as explained above. If $\ddj\in\ell^4$, then for every $A$ the condition is $b(S)\,\ddj\in\ell^2$ \cite[Theorem~1(a)]{I}.
```

### Fix 13 (optional). Value functions: relation to control theory

V_− and −V_+ correspond to the "required supply" and the "available storage" of Willems, and e^± ≥ 0 is his dissipation inequality. Two pairs.

```latex
So the densities of $e^+$ and $e^-$ differ from $\cL(u)$ only by a total derivative, but their integrals over all intervals are nonnegative.
```

```latex
So the densities of $e^+$ and $e^-$ differ from $\cL(u)$ only by a total derivative, but their integrals over all intervals are nonnegative. (In the theory of dissipative systems the functions that correspond to $-V_+$ and $V_-$ are called the available storage and the required supply \cite{Wi}.)
```

```latex
\bibitem{Yan18}
J.~Yan,
```

```latex
\bibitem{Wi}
J.~C.~Willems, \emph{Dissipative dynamical systems, Part~I: General theory}, Arch. Rational Mech. Anal. \textbf{45} (1972), no.~5, 321--351.

\bibitem{Yan18}
J.~Yan,
```

### Fix 14 (optional). Several critical points: one more case in Du's preprint

```latex
(for $N=m=2$ and under additional assumptions also \cite[Theorem~4.52]{Du})
```

```latex
(under additional assumptions also \cite[Theorem~4.52]{Du} for $N=m=2$ and \cite[Theorem~5.12]{Du} for $m=1$)
```

### Fix 15 (optional). Subject classification: the Korteweg–de Vries equation

```latex
\subjclass[2020]{Primary 42C05, 47B36; Secondary 35Q55, 39A70}
```

```latex
\subjclass[2020]{Primary 42C05, 47B36; Secondary 35Q53, 35Q55, 39A70}
```

Notation, without pairs: Λ is the functional and in Proposition 11.2 also a number of sites; Θ is the set of critical points and in Remark 11.3 also a small quantity; j is Kupin's integer in (1.6) and at the same time a letter in the symbol dj, so "dj ∈ ℓ^{j+1}" is hard to read.

## 7. What I did not check

- Simon's two books were not opened. The facts that are used (Schur parameters = Verblunsky coefficients, w = (1−|f_0|²)/|1−zf_0|², Geronimus relations, Rakhmanov's theorem) are standard. The first three were checked: signs against Simon–Zlatoš, and numerically (program t10: eight moments of J(α) in (1.7) against the measure, formula (9.1), and Λ_A(J(n)) = Σt_k(J(n)) for half-line matrices, 10 to 12 digits).
- Molchanov–Novitskii–Vainberg 2001 (quoted after Kupin 2005) was not opened; of Koch–Tataru only the introduction, of Denisov 2004 only the statement.
- The proofs in papers I and II. No proof of this paper uses them (checked: \cite{I} and \cite{II} occur only in comparisons, in Remark 11.3 and in "What is open").
- The second proof of Theorem 1.5 (Remark 11.3).
- The numerical checks are evidence only. Programs and outputs: `n149_code_audit1/` (t1: Lemmas 2.3, 2.6; t2: orders of vanishing; t3, t7: line, KdV energy, Lemma 10.1; t4, t8: Propositions 11.1, 11.2; t5, t5b, t6: attempts to refute the lower bounds; t9: fix 1; t10: half-line conventions).

For STATUS.md: Lemma 2.6 and Propositions 11.1 and 11.2, which only the writer (and for 11.1 the hostile auditor) had checked, are now checked by this audit as well. With fixes 6, 7 and 13 the paper has 27 references.
