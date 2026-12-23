Curated by Paata Ivanisvili

# Paper audit 1: paper/weak-type-multipliers (draft 1, problem N026)

Audited file: `main.tex`, md5 3cad5455de7355e494a0af7f3a149263 (14 pages), the same at the start (03:01 PT) and at the end. Tuesday 22 December 2026; first version 03:21 PT, final version 03:23 PT. The report of the other auditor was not opened. The proofs were derived again from the paper alone; `AUDIT.md`, `STATUS.md` and the sheet were read afterwards for the comparison.

## Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 0, MINOR 8, and one optional addition. All theorems and all proofs are correct and complete. The findings concern the history of the lower bounds, three credits, one degenerate case that a citation of a lemma does not cover literally, and wording. All replacements together are in `code_audit1/fixes.diff` (md5 b12ffd95bc44f6f330308f1e6852355c); each old text occurs exactly once, the patched file compiles without warnings and without overfull or underfull boxes, 14 pages.

## 1. Statements and proofs

| Statement | Verdict | What I derived again |
|---|---|---|
| Section 1.1: C_E ≤ C*_E ≤ 2C_E, `>` and `≥` | correct | {\|T\| > λ} = {T > λ} ∪ {−T > λ}; λ′ ↑ λ |
| (2.1), (2.2), regions | correct | 4ΔpΔq = (Δy)² − (Δx)²; min(p,q) = ½(1−y−\|x\|), max(p,q) = ½(1−y+\|x\|) |
| Lemma 2.1 | correct, complete | induction over (L), (S), (W); part (iii) gives the converse in Theorem 1(a), also for intervals smaller than a leaf |
| Lemma 2.2 | correct, complete | one jump on a small interval L where the weight is minimal: cost m_J\|x\|, value y ± \|x\| off L |
| Proposition 2.3 | correct, complete | sum over the leaves; the lost part has measure at most η\|I\| max w |
| Lemma 3.1 | correct, complete | (b): weights 1−2^(−k) and 2^(−k), cost ≤ m_J(p+q) + 2^(−k)m_J q + η, defect ≤ η + 2^(−k); (c): perspective of a convex function |
| Lemma 3.2 | correct; wording, finding 4 | α/q_± + β/p_± = 1 for both signs; P = q_−A + ½(1−q_−/q_+)P_+ and P = p_+B + ½(1−p_+/p_−)P_−; Case 3 |
| Theorem 1, G = [1,∞) | **correct** | |
| Lemma 4.1 | correct, complete | V_J belongs to G_J; the supremum W_J is attained because long steps cost at least ½m_J\|P_+−P_−\|; −g_J belongs to G_J with one step of length d = max(p,1−p) |
| Lemmas 4.3, 4.4 | correct, complete | maximum of f − ℓ₀ + c\|P\|²; comparison on the rectangle [a,b]×[q₁,q₂] |
| **Proposition 4.5** (new combination) | **correct, complete** | points of R other than O, O′: V_J is affine on a segment through the point. Case 1: min(V_J, ℓ−η) is biconcave, equals V_J near the rim of the disc and on R, and is ≥ W_J. Case 2: local maximum of a concave function of (p_+,p_−) is global; uniqueness of a_±; k_+ + k_− ≤ −2c(q−q₀)² against convexity |
| **Proposition 4.6** (new combination) | **correct, complete** | F ≤ 0 if P ∈ R or if the pair is axis-parallel; the maximum is attained; an end point O or O′ would give ΔpΔq > 0; (4.6) and its case of equality; the set M is open, closed, not empty; K_+×K_− consists of admissible pairs; k is constant, so q_+ can be increased inside N |
| Theorem 1, G = ℝ∖(−1,1) | **correct** | (i) of Proposition 2.3 by Lemma 4.1, (ii) by Proposition 4.6 |
| **Remark 4.7** (new) | **correct, complete** | the affine map sends 1 to 1 and −A to −1; the bound for {ψ̃ ≤ −A} does not depend on A except through 1/(A−\|⟨ψ⟩\|) |
| Theorem 2 | **correct** | Fatou with w_n ≤ Qw; ancestors contribute ½ − ¼ − ⅛ − … = 0; w(J) ≤ (1−1/(2Q))w(Ĵ), so r_I → 0 |
| Theorem 3 (general weights) | **correct** | concavity in x₃, monotonicity in x₅, E_n w, and the Haar function on a small interval that raises the third datum to exactly x₃+δ |
| **Proposition 7.1** (new) | **correct, complete** | f continuous, all one-sided derivatives in u for v = −c; A = −⅔ on [5/12,7/12]; B = ¾ − (29t+10/t)/24 < −⅔ because 290 > 289; (ii) −7/12 − 5/66 = −29/44 = −⅔ + 1/132 |
| Remark 7.2 | correct | the only place where w is used for the level sets is the last step of Proposition 2.3 |

The statements in bold type were marked in `STATUS.md` as written by one person only. For each of them: the proof is complete and correct.

*What I tried to break.* Trivial and axis-parallel pairs in Lemma 3.2 and Proposition 4.6; leaves in Lemma 4.1 and Case 1; nodes that are not active; touching at boundary points of the square; an end point of a best step at O or O′; the level set `≥ 1` against `> λ`; weights whose infimum is not attained; infinite constants; points x with x₄ = x₅.

*Numerical evidence (not used as an argument), own code in `code_audit1/`:* Proposition 7.1 in exact arithmetic; the inequality of Proposition 4.6 for five pairs (weights, T) on lattices with 12 and 24 points per side: 2.5 million admissible pairs, no violation above 3·10⁻¹⁶.

## 2. Findings (all MINOR)

**1. Section 1.3, "Size of the constants": the exponent s < 1/5 is not proved for signs in [NRVV15].** The function (3.2) there is defined with |ε_J| ≤ 1, and the proof of Theorem 3.8 combines Theorem 3.7 with Theorem 3.2, "We repeat the proof … but with ε_I = 0". So a step with the multiplier 0 is used. Only the first sentence of Section 3.4 there suggests that the bound was meant for signs. **2. Same paragraph: credit.** The order Q log Q was found first by Lerner, Nazarov and Ombrosi for the Hilbert transform; [IV] says that it follows their construction "in an almost verbatim fashion". One of the authors of the question is an author of that paper. Both points are repaired by one replacement and a new reference; "of the order Q log Q" is wrong for Q near 1.

Old:

```latex
Lower bounds of the form $cQ(\log Q)^s$ were obtained with $s<1/5$ for signs and with $s=2/7$ for multipliers in $[-1,1]$ in \cite[Theorem~3.8 and Section~3.4]{NRVV15}, with $s=1/3$ for multipliers in $[-1,1]$ in \cite[Theorem~1.1]{NRVV18}, with $s=1$ for the multipliers $-1$ and $0$ in the unrefereed preprint \cite[Theorem~3.2]{IV}, and with $s=1$ for signs by \Osek{} \cite[Theorem~1.1]{Os21}.
```

New:

```latex
Lower bounds of the form $cQ(\log Q)^s$ were obtained for multipliers in $[-1,1]$ with $s<1/5$ and with $s=2/7$ in \cite[Theorem~3.8 and Section~3.4]{NRVV15} and with $s=1/3$ in \cite[Theorem~1.1]{NRVV18}. (By the first sentence of Section~3.4 there, the first of these bounds is meant for signs. But its proof uses \cite[Theorem~3.2]{NRVV15}, which needs steps with $\eps_J=0$.) The sharp order $Q\log Q$ was found by Lerner, Nazarov and Ombrosi \cite{LNO} for the Hilbert transform. Their construction was adapted to martingale transforms with the multipliers $-1$ and $0$ in the unrefereed preprint \cite[Theorem~3.2]{IV}. For signs the lower bound with $s=1$ is due to \Osek{} \cite[Theorem~1.1]{Os21}.
```

Old:

```latex
\bibitem[LOP]{LOP}
```

New:

```latex
\bibitem[LNO]{LNO}
A.~K.~Lerner, F.~Nazarov and S.~Ombrosi, \emph{On the sharp upper bound related to the weak Muckenhoupt--Wheeden conjecture}, Anal. PDE \textbf{13} (2020), no.~6, 1939--1954; arXiv:1710.07700.

\bibitem[LOP]{LOP}
```

Old:

```latex
proved an upper bound of the order $Q\log Q$ (see
```

New:

```latex
proved an upper bound of the order $Q\log(e+Q)$ (see
```

**3. Section 1.3, "No weight": credit.** The inequality λP(g* ≥ λ) ≤ 2‖f‖₁ for predictable multipliers bounded by 1, and its sharpness, are the theorem of Burkholder's paper of 1979. In 1984 he calls the case p = 1 of Theorem 1.3 "already known".

Old:

```latex
the upper bound is contained in a theorem of Burkholder \cite[Theorem~1.3]{Bu84} on transforms by predictable sequences with values in $[-1,1]$, and the constant
```

New:

```latex
the upper bound is a theorem of Burkholder \cite{Bu79} on transforms by predictable sequences with values in $[-1,1]$ (see also \cite[Theorem~1.3]{Bu84}), and the constant
```

Old:

```latex
\bibitem[Bu84]{Bu84}
```

New:

```latex
\bibitem[Bu79]{Bu79}
D.~L.~Burkholder, \emph{A sharp inequality for martingale transforms}, Ann. Probab. \textbf{7} (1979), no.~5, 858--863.

\bibitem[Bu84]{Bu84}
```

**4. Lemma 3.2: the degenerate case.** Lemma 3.1(c) needs two points in the same open half-plane. If p_+ = p_− or q_+ = q_−, then α = 0 or β = 0 in Case 1, or the coefficient of P_+ or P_− in Case 2 is 0, and one of the two points is the origin. In these cases the pair is axis-parallel, and the assertion is Lemma 2.2(b). It is best to say this at the beginning.

Old:

```latex
The roles of $J_+$ and $J_-$ in the assertion can be exchanged. So we may assume that $p_+\le p_-$ and $q_+\ge q_-$.
```

New:

```latex
If the pair is axis-parallel, the assertion is Lemma~\ref{lem:cost}(b). Otherwise we may assume that $p_+<p_-$ and $q_+>q_-$, since the roles of $J_+$ and $J_-$ in the assertion can be exchanged.
```

Old:

```latex
All four coordinates are positive. If $P_+=P_-$, the assertion is Lemma~\ref{lem:cost}(b). Let $P_+\ne P_-$. We put
```

New:

```latex
All four coordinates are positive. We put
```

Old:

```latex
\alpha=\frac1D\Bigl(\frac1{p_+}-\frac1{p_-}\Bigr)\ge0,\qquad\beta=\frac1D\Bigl(\frac1{q_-}-\frac1{q_+}\Bigr)\ge0 .
```

New:

```latex
\alpha=\frac1D\Bigl(\frac1{p_+}-\frac1{p_-}\Bigr)>0,\qquad\beta=\frac1D\Bigl(\frac1{q_-}-\frac1{q_+}\Bigr)>0 .
```

Old:

```latex
Here $D>0$, since $1/q_-\ge1/q_+$, $1/p_+\ge1/p_-$ and at least one of these inequalities is strict.
```

New:

```latex
Here $D>0$, since $1/q_->1/q_+$ and $1/p_+>1/p_-$.
```

Old:

```latex
Then $q_+\ge q_->0$, so $p_+\le0$.
```

New:

```latex
Then $q_+>q_->0$, so $p_+\le0$.
```

Old:

```latex
1-\frac{q_-}{q_+}\ge0,
\]
```

New:

```latex
1-\frac{q_-}{q_+}>0,
\]
```

Old:

```latex
then $p_-\ge p_+>0$, so $q_-\le0$,
```

New:

```latex
then $p_->p_+>0$, so $q_-\le0$,
```

**5. Section 1.2, Theorem 3.** The domain (3.2) of [NRVV18] contains the points with x₃ = |x₁|x₅. Theorem 3 does not treat them; the abstract speaks of "the Bellman functions". One sentence is enough.

Old:

```latex
it is the Bellman function \cite[(3.1)]{NRVV18}.
```

New:

```latex
it is the Bellman function \cite[(3.1)]{NRVV18}, where all sums are finite as well. The boundary points $x_3=|x_1|x_5$, which are admitted there, are not considered here.
```

**6. Section 1.3: exact references.** The formula for both classes is Theorem 2.4 of [NRVV18]; the lemma of Stein and Weiss is Lemma 2.3, and it is stated there for an arbitrary measure space, as the paper says.

Old:

```latex
A lemma of Stein and Weiss \cite{SW} on sums
```

New:

```latex
A lemma of Stein and Weiss \cite[Lemma~2.3]{SW} on sums
```

Old:

```latex
coincide by \cite[Section~2 and Corollary~2.7]{NRVV18};
```

New:

```latex
coincide by \cite[Theorem~2.4 and Corollary~2.7]{NRVV18};
```

**7. Section 7, proof of (i).** "The last expression" is not the last one in the display.

Old:

```latex
The maximum of the last expression over $t>0$ is attained at $t=\sqrt{10/29}\in(\frac12,1)$. This gives a critical point of the concave function $B$ in $(0,\frac12)$. So $B<-\frac23$ on $\R$.
```

New:

```latex
Over $t>0$ the expression $\frac34-\frac1{24}(29t+\frac{10}t)$ is maximal at $t=\sqrt{10/29}\in(\frac12,1)$. So the concave function $B$ has a critical point in $(0,\frac12)$. It attains its maximum there, and $B<-\frac23$ on $\R$.
```

**8. Abstract.** "a step function with signs" is not clear.

Old:

```latex
We prove more: a step function together with a step weight and multipliers in $[-1,1]$ can be replaced, with an arbitrarily small loss, by a step function with signs and with a rearranged weight that has the same distributions on dyadic intervals as the given one.
```

New:

```latex
We prove more: a step function, a step weight and multipliers in $[-1,1]$ can be replaced, with an arbitrarily small loss, by another step function, signs, and a rearranged weight that has the same distributions on dyadic intervals as the given one.
```

**Optional addition** (`code_audit1/optional_constant_weight.diff`, to be applied after `fixes.diff`; it needs a second check before it is used). For w ≡ 1 and two-sided level sets the paper does not say whether the coincidence of the two Bellman functions was known. It can be read off from the formula (4.1) of [Os14]. *Proof.* Let B(F,G,M) be this function; it is the Bellman function for signs, so B is at most the one for multipliers in [−1,1]. For the converse it is enough that B(F,G,|F|) ≥ 1 if |G| ≥ 1, which is clear, and that t ↦ B(F+t, G+εt, M+mt) is concave for |ε| ≤ 1. On D₃ the second derivative is −2+2ε² ≤ 0. On D₂ the function is the one-sided function of [NRVV18, Theorem 2.4] at (F, |G|−1, M), and its concavity for |ε| ≤ 1 is shown there; G ≠ 0 on D₂. The function is C¹ across the boundary between D₂ and D₃, and at the boundary of D₁ it reaches its maximum 1. ∎ (Exact test with 145 975 random steps: no violation.)

## 3. History and references, compared with the sources

| Reference | Opened | Result |
|---|---|---|
| [NRVV15] | complete TeX source | the quotation is exact; (3.2) one-sided, `>`; Theorem 3.8 and Section 3.4 exist; finding 1 |
| [NRVV18] | arXiv version and published version | (1.1), (3.1), (3.2), Theorems 1.1, 1.2, 2.4, Lemma 2.6, Corollary 2.7 and the quotation in Section 2.6 are right; the published version uses only \|ε_J\| ≤ 1 and does not compare the classes, as the paper says |
| [Bu66] | text | Theorem 1: convergence almost everywhere where the maximal function of the multipliers is finite |
| [Bu84] | text of Sections 1–6 | Theorem 1.3 (weak type, constant 2 for p = 1), Section 3 (zigzag martingales); Section 10 not seen. That 2 is best possible for signs, dyadic martingales and one-sided level sets follows from [NRVV18, (2.8)]: B(0,−1,x₃)/x₃ = 2−x₃ |
| [HL] | arXiv version | Definition 2.1, Lemma 2.2, Proposition 2.3 as used |
| [IV] | arXiv version 2 | Theorem 3.2; multipliers −1 and 0 by (3.2) there |
| [Os14] | complete text | two-sided function for signs: (4.1), Theorems 4.1, 4.2 |
| [Os17], [Os21] | author's versions | Theorem 5.3: multipliers bounded by 1. Theorem 1.1: signs, liminf φ(c)/(c log c) ≥ 1/432 |
| [RV] | abstract | unweighted; "The proof uses the precise form of the Bellman function", as the paper says |
| [SW] | text | Lemma 2.3; 2(K+2) with K = 2 log 2 is 4(1+log 2) = 6.77… |
| [LOP], [BD] | data only | volume, year and pages agree with the publishers' records, as for the other entries; for [Os21] they agree with the list of publications of its author |

*Novelty.* arXiv searches of 22 December 2026 (martingale transforms or Haar multipliers with weak type, A₁, weights, differential subordination, subaffine functions) gave no earlier proof of Theorems 1–3 for weights that are not constant. "As far as we know" is adequate.

## 4. Comparison with the sheet N026 and with the target

Theorem 2, the replacement theorem and the statement on Bellman functions agree with the sheet, with the same hypotheses (x₃ > |x₁|x₅). The paper has more than the sheet at four places: Theorem 1(a) for every dyadic interval, Remark 4.7, the numbers of Proposition 7.1 (the sheet has another example, with −¾ and −107/144), and Remark 7.2. All four are proved in the paper. The fixes F1–F6 of the hostile audit are in the text. The sheet could get the credits of findings 2 and 3.

## 5. House style

Author line and pdfauthor are exactly "Curated by Paata Ivanisvili". The Acknowledgments subsection contains the prescribed sentence exactly once and nothing else. No other tool, company or assistant is named; no e-mail address. No internal jargon. Three runs: no warnings, no undefined references, no overfull or underfull boxes, 14 pages.
