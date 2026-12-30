Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Read: `main.tex` of `paper/two-weight-polynomial-tests`, md5 9f81508944641ad7a35aa5f49ea7a895, and the PDF, 8 pages. Started 30 December 2026, 12:13 PT, finished 12:28 PT. Fatal 0, major 0, minor 1 (credit), cosmetic 2.

# Paper audit 1 of 2: `paper/two-weight-polynomial-tests` (N017)

Rules: briefs/PAPER_AUDIT_BRIEF.md. The report of auditor 2 was not opened. All theorems and proofs are correct as printed, also the two parts that nobody else had read (Corollary 1.5 for every order, Lemma 5.1).

## 1. Statements
| Statement | Result | What I did |
|---|---|---|
| Lemma 2.1 | VALID | recursion of order d with last coefficient ≠ 0, shift invariance; the constant does not depend on the interval; computed for lengths up to 320 |
| Lemma 2.2 (block) | VALID | duality to p ≥ 2; all powers of K, s, r; (1−p′)p = −p′, (1−p)p′ = −p |
| Lemma 2.3 (superposition), Remark 2.4 | VALID | the measures do not depend on D; the parts between different blocks have norm ≤ ‖Ω‖_∞ |
| Theorem 1.4 (zeros of order m) | VALID | duality replaces m/(p−1) by m(p−1) and Ω(θ) by Ω(−θ); t = arctan τ ∈ [τ/2, τ]; exponents m(p′−1)−l ≠ 0 |
| Lemma 4.1 | VALID | iteration z_(i+1) = z_i+κg(z_i), sum of the steps ≤ κ(κ−1)g(z_i), limit z₀ → 0; examples computed up to κ = 272 |
| Theorem 1.3 (flat zeros) | VALID | f∘arctan is concave near 0; c₂ = e^(−1−C₁−n) |
| **Corollary 1.5** (Riesz transforms of every order) | VALID | see Section 3 |
| Proposition 1.6 | VALID | recomputed; also exact linear algebra for K = 4, 16, 64 |
| Corollary 1.7 (a), (b) | VALID | also the remark on weaker conditions after it, see issue 3 |
| **Lemma 5.1** and the remark after it | VALID | see Section 3 |
| Abstract, Sections 1.3 and 1.5 | VALID | every sentence follows from the theorems |
| Text of Sections 1.1, 1.2, 1.4 | VALID WITH FIX | issues 1 to 3 |

## 2. Issues
Every Old text occurs exactly once; all changes together compile: 8 pages, no undefined references, no overfull boxes, no number changes.

**Issue 1 (minor, credit).** (a) The two positive results are theorems of the companion preprint [IT], not known results of others. (b) For the vector of the Riesz transforms the theorem in (P1) is due to Li, Shen, Volberg and Wick (p = 2) and to Li, Sawyer, Shen and Wick (all p), as [IT] says itself after its Theorem 1.1 and in "Special kernels". I read both abstracts on arXiv (2612.32079, 2612.37913).

1a. Section 1.1, line 62. Old:
```latex
Two positive results are known.
```
New:
```latex
Two positive results are proved in the companion paper \cite{IT}.
```

1b. Section 1.1, (P1), line 64. Old:
```latex
This is also true for vector-valued $\Omega$, for example for the vector of the Riesz transforms.
```
New:
```latex
This is also true for vector-valued $\Omega$. For the vector of the Riesz transforms it is a theorem of Li, Shen, Volberg and Wick \cite{LSVW} for $p=2$ and of Li, Sawyer, Shen and Wick \cite{LSSW} for all $p$.
```

1c. bibliography, before RSW. Old:
```latex
\bibitem[RSW]{RSW} R.~Rahm,
```
New:
```latex
\bibitem[LSSW]{LSSW} J.~Li, E.~T. Sawyer, C.-Y. Shen, and B.~D. Wick, \emph{Quadratic testing for the Hilbert transform and the Riesz transforms}, preprint (22~December 2026), arXiv:2612.37913v1.
\bibitem[LSVW]{LSVW} J.~Li, C.-Y. Shen, A.~Volberg, and B.~D. Wick, \emph{Two-weight $T1$ theorem for the Riesz transform}, preprint (19~December 2026), arXiv:2612.32079v1.
\bibitem[RSW]{RSW} R.~Rahm,
```

**Issue 2 (cosmetic).** [GK, Theorem 1.4] is stated and proved for p = 2 only.

2. Section 1.4, line 118. Old:
```latex
For kernels that are not homogeneous it is known that no criterion with tests on polynomials times indicators can hold for all smooth kernels
```
New:
```latex
For $p=2$ and kernels that are not homogeneous it is known that no criterion with tests on polynomials times indicators can hold for all smooth kernels
```

**Issue 3 (cosmetic).** The condition p ≠ 2 is contained in the other one: for p = 2 both numbers are m, and m is an integer for a real-analytic Ω.

3. Section 1.2, after Corollary 1.7, line 112. Old:
```latex
it is enough that $p\ne2$ and that some zero of $\Omega$ has on some great circle an order $m$ for which $m(p-1)$ and $\frac m{p-1}$ are not both integers.
```
New:
```latex
it is enough that some zero of $\Omega$ has on some great circle an order $m$ for which $m(p-1)$ and $\frac m{p-1}$ are not both integers. (For $p=2$ this never happens, because $m$ is an integer.)
```

## 3. The two parts that nobody else had read
**Corollary 1.5.** For p = 2 it is (P2) with Ω′ = 1. For p ≠ 2: Y has mean 0 on the connected sphere (n ≥ 2) and Y ≢ 0, so the open cone U = {Y > 0} has a boundary point ζ ≠ 0. For z ∈ U with |z−ζ| < ¼|ζ| the largest ball B(z,r) ⊂ U has r ≤ |z−ζ| and touches ∂U at a point x₀ with |x₀−ζ| ≤ 2|z−ζ| < ½|ζ|; so x₀ ≠ 0. Y is harmonic and positive in the ball and Y(x₀) = 0, so Hopf's lemma gives ∇Y(x₀) ≠ 0. Euler's identity gives x₀·∇Y(x₀) = 0. Hence θ₀ = x₀/|x₀| and e = ∇Y(x₀)/|∇Y(x₀)| are orthonormal and Ω_(θ₀,e)(t) = ct+O(t²) with c > 0: a zero of order 1. The numbers p−1 and 1/(p−1) are both integers only for p = 2. The proof is complete. (At other zeros the order can be larger, for example for Y = x₁x₂ in ℝ³ at e₃; only one good zero is needed.)

**Lemma 5.1.** The zero set is closed and definable, so it is a finite union of points and arcs. At an end point of an arc of zeros all derivatives vanish by continuity, and there are no other zeros on the other side nearby. f = log|Ω_(θ₀,e)| is definable, because sin and cos on bounded intervals and log are; f″ exists and has one sign near 0; f″ ≥ 0 is impossible, because a convex function is bounded from below on a bounded interval; flatness gives f(t)/log(1/t) → −∞. The Pfaffian closure contains exp and arctan, hence tan on (−π/2, π/2) and so sin and cos on bounded intervals. The last example, e^(−1/t²)sin(1/t), has simple zeros on both sides of 0, so there is no regular flat zero there.

## 4. Quoted results and sources
[IT] Theorems 1.1, 1.2, Corollaries 1.5, 1.6, Proposition 12.4, [DC] Corollary 1.2 and [GK] Theorem 1.4 were compared with the versions in the repository (numbers from my own builds): hypotheses and degrees (n+2, n+2m) agree. The example with two half-lines in Section 1.4 is correct: T = 0, and the A_p quotient of a small cube is about ℓ^(1−n). Opened on arXiv: ALSU25 (Hilbert transform, all p ≠ 2) and ALSU26 (one Riesz transform on ℝ², two doubling measures), abstracts: as quoted; V16 (the tests are called "square function testing condition" there), V17 ("quadratic testing condition"), RSW and Sa19 (tests on polynomials). Not opened: van den Dries and Miller, Speissegger (used as in the literature). Bibliographic data of ALSU25, ALSU26, DM, RSW, Sp, V16, V17 agree with Crossref.

## 5. Numerical checks (evidence only)
`n017_AUDIT_paper_PT_1_code/check_blocks.py` with its output.
- Lemma 2.1: the quotient stays below 6.1 for lengths up to 320 if the exponent 0 does not occur, and grows like the square root of the length if it occurs.
- One Riesz transform in ℝ², p = 2.5, 3, 4, K = 4, 16, 64: norm at least 2, 4, 8; the largest quotients of quadratic tests with polynomials of degree ≤ 2 that I found stay below 3.6. For p = 2 a linear polynomial sees the norm, as (P2) requires.
- Proposition 1.6, n = 2, 3: tests for T at most 1.87, for T* on indicators at most 1.74, norm 2, 4, 8.

## 6. Formal points and sheet
First line, author line, pdfauthor and acknowledgments sentence are in order; no other names of products, no e-mail address; all references cited; my build has the text of the delivered PDF. Sheet N017 (md5 e995d98b), Theorem 9, agrees with the paper; its part (iii) has only the transforms of order one.

## 7. Optional
- O1. Sheet N017, Theorem 9(iii): "For one Riesz transform of any order" (Corollary 1.5).
- O2. Abstract: "The answer is known to be positive" could say "By a companion paper the answer is positive".

## Log
- 12:13 PT: started. Until 12:19 PT: read line by line, everything derived. 12:24 PT: numerical checks finished. 12:26 PT: corrections compiled. Then sources and report.
