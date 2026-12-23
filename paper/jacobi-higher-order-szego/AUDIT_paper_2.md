Curated by Paata Ivanisvili

# Paper audit 2 — `paper/jacobi-higher-order-szego/main.tex` (N149)

22 December 2026, 07:46–08:17 PT. Independent of audit 1: `AUDIT_paper_1.md` and `code_audit1/` were not opened before this report was finished; I knew only the verdict, from a message about the schedule.

**Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 9** (all of them wording, credit or precision; no theorem and no proof changes).

| | md5 |
|---|---|
| `main.tex` at the start (07:46 PT) | 8921fe9f5256b7a3716352ece6083cfa |
| `main.tex` since 07:58 PT, audited version, also at the end | 155dfc95156e87b18ca1ab3b9e3814f7 |
| `code_audit2/fixes.diff` (tested: `patch -p1`, three runs of pdflatex, no warning, no overfull or underfull box) | 26222e1bdf8a2350ec95988c3ed4c698 |

I read the first version completely and compared it with the second one line by line. The differences are: Theorem 6 now has the bounds of Theorem 5 for the multiplicities, and the general form is Remark 1.1; the first sentences of Section 9; "up to a sequence in ℓ²" after Theorem 6 (right: in case (b) the triples (l,l,l) give terms O(r̃³), and 6s₁ > 1); credits in Section 1.4; item 4 of Section 10; the reference Kupin 2003. No proof is different.

## 1. Statements and proofs

Everything in Sections 1–9 was checked line by line, by hand; "num." means an additional independent computation (Section 2).

| Statement | Result |
|---|---|
| Theorem 1(a), (b) | correct (Prop. 3.1; Prop. 4.1); (2.4), (2.3) and Lemma 2.1 are used correctly |
| Theorem 2(a), (b) and the last sentence | correct; one clause should be added in the proof of (b), fix m8 |
| Theorem 3 and the examples after it | correct |
| Theorem 4, (1.6), the case (4−x²)^{2k} | correct |
| Theorem 5 with the last statements | correct |
| Theorem 6 and Remark 1.1 | correct; see below |
| (2.1)–(2.6), Lemma 2.1 | correct; the statements of the source are quoted correctly |
| Lemmas 2.2, 2.3 | correct; constants 5/128, 2/7, 5π/128, 35π/128 recomputed; num. |
| Lemmas 2.4, 2.5 | correct; num. |
| (2.13)–(2.16), Lemmas 2.6, 2.7, 2.8 | correct; num. |
| Proposition 3.1, Remark 3.2 | correct |
| Proposition 4.1, Lemmas 4.2, 4.3, Corollary 4.4, Lemma 4.5 | correct; num. |
| Lemma 5.1, (5.1)–(5.4) | correct; num. |
| Lemmas 6.1–6.4, Proposition 6.5, Steps 1–3 of the proof of Theorem 3 | correct; num. for Lemma 6.4 |
| Lemma 7.1, Propositions 7.2, 7.3 | correct |
| Lemmas 8.1, 8.2, Proposition 8.3, Lemma 8.4 | correct; num. for Lemma 8.1 |
| Section 9: (9.1)–(9.3) and the proof of the general form | correct; num. |

**The points that `STATUS.md` marks as new or checked only once.**

1. *Lemma 2.6: proof complete and correct.* The energy of a periodic matrix depends only on Δ, the discriminants of J(v) and J(−v) agree, so the λ³-coefficient of the energy vanishes; the 2N-th roots of unity z_i ≠ ±1 with z₁z₂z₃ = ±1 are Zariski dense in Σ_± as N varies, and s^± is a Laurent polynomial. The passage from real to complex amplitudes is right.
2. *Lemma 4.2: proof complete and correct.* Step 1: only gaps and edges at zeros of A are evaluated, the others have the right sign. Step 2: the relations of length ≤ 4 define a rational affine subspace that is not empty, so rational points are dense in it; for large i there are no additional relations, and every coefficient that occurs is continuous.
3. *Lemma 4.3: proof complete and correct.* γ is C¹ also across p = 0 and at the origin, γ(u,u') is absolutely continuous and tends to 0; the polynomial R is as printed; the Bernstein coefficients are positive (smallest: 31331/105 = 298.39…, on [0,1]; on [−1,0] 2603/6). The step from f₀ > 0 to f_c > 0 for small c is right (compact curve, homogeneity of degree 8).
4. *Lemma 5.1(a): proof complete and correct.* J(λα^η) has the coefficients λη − λ²K(η) + O(λ³); its energy is O(λ⁶) by (2.12), since 2 + 2m_h ≥ 6 at ±θ; hence Q_A(η) = 0. For irrational angles only the relations of length ≤ 4 matter, and there are none.
5. *Theorem 2(b) with J' = J(α): proof complete and correct*, with the clause of m8.
6. *Theorem 6 in the general form (Remark 1.1): proof complete and correct.* No upper bound for the multiplicities is used: in (9.2) the terms with h ∈ 𝒦 are bounded by |v̂_h|^{2m_h+2} + |v̂|⁸ for every m_h ≥ 1; (9.1) uses only noncritical h; the exponents are 6s ≤ 1 < 8s in (a) and 2s₀+4s₁ ≤ 1 < min(8s₀, 6s₁) in (b); the exceptional coincidences (5l = 0 in ℤ/P, θ₀ = π/3, 2π/3, π/2) are treated or excluded. So this form has now been proved in one earlier reconstruction and checked here as printed.

The paper claims nothing beyond the sheet except Remark 1.1, for which there is a complete proof.

## 2. Computations (own code, `code_audit2/`)

- `check_1.py`: R(τ) and its Bernstein coefficients, exact; (2.7) for random periodic matrices, N = 3, 4, 5: both sides agree to 10⁻⁷; Lemma 2.4: the discriminants of J(v), J(−v) and tr M_v agree to 10⁻¹⁵.
- `check_2.py`: T₂, T₃, T₄ from the definition (2.1), against (2.13) and Lemma 2.6 (10 digits, also with the frequencies ±1); Lemma 4.2 in 60 random cases; (5.1); Lemma 5.1(a) in five cases (|Q_A| < 10⁻¹³).
- `check_3.py`: Lemma 4.5 (the ratio of both sides tends to 1 for long bumps); Lemma 6.4; Lemma 8.1 (error/t⁵ bounded for N = 4,…,7); (9.3); the gaps in Theorem 6: q/t³ and q/(t t̃²) tend to the predicted constants, and after the correction the gap is O(t⁵) and O(t̃³), respectively.
- `code/kdv_certificate.py` and `code/check_formulas.py` were run again: same output as in the folder.

Numerics are evidence only; the certificate for R is exact.

*Remark, not proposed for the paper.* In Lemma 4.2 there is equality (seen in the computation; reason: by (2.16) the sequence x^λ is, up to O(λ³) and up to an affine change of the matrix that comes from V_{±1}, the coefficient sequence of some J(v), so the gaps at noncritical points are O(λ³)). It is not needed.

## 3. Sources

Opened at the cited statements: NPVY version 3 (functional, J(n), formulas (9), (10), Theorem 1.4, Corollary 2.3, Theorem 6.4, Lemma 6.8, Section 6.3 with the quotation); Laptev–Naboko–Safronov (Theorems 1.1, 1.2); Safronov 2004 (Theorem 0.1, Remarks 1, 2); Kupin 2003 (Theorem 1.1, Corollary 1.2); Golinskii–Zlatoš (Theorem 1.4); Breuer–Simon–Zeitouni (Theorem 9.1 and (1.16)–(1.18)); Lukic 2011 (Theorem 1.2), 2013 (Conjectures 1.1, 1.2, Theorem 1.3, the remark at the end of Section 1), 2016 (Theorem 1.1, end of Section 1); Yan 2018 (Theorem 4), Yan 2026 (Theorem 1.1; the rotation in Section 1.4 is right); Janas–Simonov; Du; Piao. All of them say what the paper says, up to the fixes below. Bibliographic data compared with Crossref: no error.

Not accessible to me: Kupin 2004 and 2005 (statements as in the audits of the targets, whose authors read them), Simon's books, Denisov 2004 (statement well known).

Novelty: I found nothing that contains Theorems 2–6 or Theorem 1 for general A. "As far as we know" is adequate.

## 4. House style

Author line, pdfauthor and the Acknowledgments subsection are exactly as prescribed; no other names, no jargon, no remarks about audits or working files. The build of the audited version has 23 pages, with the fixes 24 (four references are on the last page).

## 5. Issues (all MINOR; exact texts, each old text occurs once)

**m1 (abstract).** Theorem 5 assumes that the Verblunsky coefficients have bounded variation modulo a period; the abstract says it only for the coefficients of J. Also the pieces oscillate at ±2 even if A(±2) ≠ 0.
- old: `For matrices with spectrum $[-2,2]$ and zeros of multiplicity at most $6$ in $(-2,2)$ and at most $2$ at $\pm2$ it becomes a decomposition of the Verblunsky coefficients into pieces that oscillate at the zeros of $A$, together with one explicit cubic term.`
- new: `If the spectrum is $[-2,2]$, the Verblunsky coefficients have bounded variation modulo a period, and the zeros of $A$ have multiplicity at most $6$ in $(-2,2)$ and at most $2$ at $\pm2$, then it becomes a decomposition of the Verblunsky coefficients into pieces that oscillate at the zeros of $A$ and at $\pm2$, together with one explicit cubic term.`

**m2 (Theorem 1(b)).** H_A(x) for two-sided matrices is defined only in Section 2.
- old: `the functional $H_A(x)$ of the two-sided matrix with the coefficients $p_n=1+x_{2n}/2$, $q_n=x_{2n+1}$, $n\in\Z$, satisfies`
- new: `the sum $H_A(x)$ of the same local terms for the two-sided matrix with the coefficients $p_n=1+x_{2n}/2$, $q_n=x_{2n+1}$, $n\in\Z$ \textup{(}see Section~\ref{s:prelim}\textup{)}, satisfies`

**m3 (Section 1.4, credit).** Safronov's Remark 1 covers zeros at ±2.
- old: `for $\ddj\in\ell^3$ and all squares $A=W^2$ with $A(\pm2)\ne0$, and he suggested to use`
- new: `for $\ddj\in\ell^3$ and all squares $A=W^2$ with $A(\pm2)\ne0$; he remarked that the case $A(2)=A(-2)=0$ is similar, and he suggested to use`

**m4 (Section 1.4, precision).** The note of 2003 has an additional assumption for p_n ≠ 1.
- old: `is contained in Kupin \cite{Ku03}, \cite[Theorem~3 and Corollary~4]{Ku05}, who left the converse open.`
- new: `is contained in Kupin \cite[Theorem~3 and Corollary~4]{Ku05} (for $p_n=1$ already in \cite[Corollary~1.2]{Ku03}), who left the converse open.`

**m5 (Section 1.4, credit).** The critical energies ±(x₀²−2) are also in Janas–Simonov (2010), who are credited on the sheet.
- old: `is known, see Lukic \cite[Theorem~1.2]{Lu11}.`
- new: `is known, see Janas and Simonov \cite{JS} and Lukic \cite[Theorem~1.2]{Lu11}.`

**m6 (Section 1.4, the circle).** (i) "One implication … That it is false": it should be said which implication (the sufficiency of the decomposition, in all three papers). (ii) The equivalence is known for the multiplicities 2,1 under additional assumptions (Lukic 2013, Theorem 1.3; Du, Theorem 4.19). (iii) For one critical point the necessity is claimed in a preprint of 2026. (iv) By z ↦ z² and the Szegő map the weight x⁴ with q = 0 is the case of multiplicities 2,1 (16cos⁴θ sin²θ = 2(1+cos 2θ)²(1−cos 2θ)), so Theorem 9.1 of Breuer–Simon–Zeitouni should be mentioned for Theorem 3; the sheet does this.
- old: `One implication is known for one critical point \cite{Yan18} and, for real coefficients, for the critical points $0,\pi$ with multiplicities $2,1$ \cite[Theorem~9.1]{BSZ}. That it is false is due to Yan \cite{Yan26} (unrefereed preprint): for the critical points`
- new: `For the critical points $0,\pi$ with multiplicities $2,1$ it is known if $\alpha\in\ell^6$ and $(S^2-1)\alpha$ is in $\ell^2$ \cite[Theorem~1.3]{Lu13} or in $\ell^3$ \cite[Theorem~4.19]{Du}. That the decomposition is sufficient is known for one critical point \cite[Theorem~4]{Yan18} (that it is necessary is claimed in the unrefereed preprint \cite{Pi}) and, for real coefficients, for the critical points $0,\pi$ with multiplicities $2,1$ \cite[Theorem~9.1]{BSZ}; by the Szeg\H{o} map and the substitution $z\mapsto z^2$ the last result corresponds to the sufficiency in Theorem~\ref{thm:x4} for $q=0$ and spectrum $[-2,2]$. That the decomposition is not sufficient in general is due to Yan \cite{Yan26} (unrefereed preprint): for the critical points`

**m7 (Section 2.5).** The single terms (2.1) have linear parts in general; only their sum has none.
- old: `For admissible $x$ we expand the terms \eqref{eq:hn} at $J_0$. By \cite[Lemma~6.8]{NPVY} there is no linear part, and the quadratic part is $\frac12\langle A(J_0)x,x\rangle$. So`
- new: `For admissible $x$ we expand the terms \eqref{eq:hn} at $J_0$ and sum over $n$. By \cite[Lemma~6.8]{NPVY} the sum has no linear part, and its quadratic part is $\frac12\langle A(J_0)x,x\rangle$. So`

**m8 (proof of Theorem 2(b)).** In T₂(x^{(n)}) the products of ρη with the remainder O(ρ³) in (5.3) look like Σρ⁴ ~ log n. They are O(1), because a(S) can be moved to ρη.
- old: `As in the proof of Lemma~\ref{lem:quartic}, but with \eqref{eq:sums},`
- new: `As in the proof of Lemma~\ref{lem:quartic}, but with \eqref{eq:sums}, and with $(a(S)(\rho\eta))_j=O(j^{-5/4})$ instead of $a(S)y=0$,`

**m9 (Section 7, credit).** Different exponents for different multiplicities: Lukic 2013, on the circle.
- old: `Theorem~\ref{thm:gaps} also gives information on the exceptional case in Theorem~\ref{thm:higher}.`
- new: `Theorem~\ref{thm:gaps} also gives information on the exceptional case in Theorem~\ref{thm:higher}. That critical points of different multiplicities need different exponents was found by Lukic \cite{Lu13} on the circle.`

**Bibliography for m5, m6** (alphabetical places: before GNR, before KS, before Saf):

```latex
\bibitem{Du}
Z.~Du, \emph{Sum rules and Simon spectral gem problem on higher order Szeg\H{o} theorems}, preprint, 2023, arXiv:2312.01323.

\bibitem{JS}
J.~Janas and S.~Simonov, \emph{A Weyl--Titchmarsh type formula for a discrete Schr\"odinger operator with Wigner--von Neumann potential}, Studia Math. \textbf{201} (2010), no.~2, 167--189; arXiv:1003.3319.

\bibitem{Pi}
D.~Piao, \emph{Necessary conditions for single-critical-point higher-order Szeg\H{o} sum rules in OPUC}, unrefereed preprint, 2026, arXiv:2605.06722.
```

`code_audit2/make_fixes.py` applies all replacements; `code_audit2/fixes.diff` is the resulting patch.
