Curated by Paata Ivanisvili

# N045, paper audit 1: "Reflectionless measures near planes II: a Liouville theorem" (version 1.0)

**Verdict: ACCEPT WITH FIXES.** 0 fatal, 0 major, 6 minor, 3 cosmetic.
main.tex read: md5 61d810e54cd24e778b27b1b9a13aa77c (EX/integration/n045K/stage4). Finished 2026-12-30 11:49 PT. Not opened: n045K2_AUDIT_paper_2.md.

All theorems are true as printed, and the proof of the blind reader, which had no hostile audit before, is correct. I derived every line twice. Two steps that the integrator shortened are not complete as printed (issues 1 and 2). Each closes with one or two sentences. Theorem 1.4 with its weight and constant, and Corollary 1.5, are correct.

## Statement table

| Statement | Verdict | Remark |
|---|---|---|
| Theorem 1.1 | VALID WITH FIX | "by rotation" needs a smaller ω₁ (issue 1) |
| Corollary 1.2 | VALID | |
| Theorem 1.3 (Liouville) | VALID | through Lemma 5.1 (issue 2) |
| Theorem 1.4, with the quantitative form | VALID | the weight exponent 3s+3 works, too (O1) |
| Corollary 1.5 | VALID | wording: issue 7 |
| Lemmas 2.1 to 2.4 (quoted from [I]) | VALID | agree with [I]; the proof of 2.4 is sufficient |
| Lemmas 3.1, 3.2, 3.3 | VALID | |
| (4.1) to (4.9), Lemma 4.2 | VALID | |
| Lemma 4.1 | VALID | reference to Lemma 2.1(a) missing (issue 8) |
| (5.1) to (5.5), Proposition 5.2, (5.8), Lemma 5.3 | VALID | also symbolically and numerically |
| Lemma 5.1 | VALID WITH FIX | the case β = 1 (issue 2) |
| (6.1), (n1) to (n3), Lemma 6.1 | VALID | |
| Lemma 7.1 | VALID | |
| (8.1), (8.2), (t1) to (t4), Lemma 8.1 | VALID | all powers recomputed |
| Remarks 9.1, 9.2 | VALID | |
| Section 1.3 (new, open, credits) | VALID WITH FIX | issues 4 and 5 |
| Last sentence of Section 1.2 (constants) | NOT PROVED | issue 3 |
| Sheet N045, new passage | one sentence FALSE | issue 6 |
| Sheet N041, new passage on this paper | VALID | |

## The two parts that only the integrator had read

**Theorem 1.4.** Let ∫(1+|y|)^{−s−1}dλ = 1. From 1+|y| ≤ (1+|x|)(1+r)(1+|y−x|/r) one gets m_r(x) ≤ (1+r)^{s+1}(1+|x|)^{s+1}. With φ = (1+|x|)^{−3s−4} this gives ∫φ q(·,r)²dλ ≤ C_r∫(1+|x|)^{−s−2}dλ ≤ C_r and ∫φ ϑ(·,1)²dλ ≤ C. On unit balls φ is comparable to a constant, so (5.1) holds with R = 1 and A₀ = A₀(s). Proposition 5.2 gives ∫φ ϑ(·,r)²dλ ≤ C for r ≤ 1. Then ∫φ f_r³dx = ∫|B(z,r)|^{−1}∫_{B(z,r)}φ f_r²dx dλ(z) ≤ C∫φ ϑ(·,2r)²dλ, because f_r(x) ≤ Cϑ(z,2r) for |x−z| ≤ r. The weak limit in L³(φdx) is the density. C depends only on s and d.

**Corollary 1.5.** D_ν(0,2) ≥ 2^{−s}θ_ν(0,1) = 2^{−s}. Convergence of the integral and D_ν(0,r) ≤ 2^sD_ν(0,r') for r ≤ r' ≤ 2r give D_ν(0,r) → 0 for r → ∞. Hence A_ν(0,R) ≤ C Σ2^{−i}D_ν(0,2^iR) → 0. If ν is close to a k-plane at (0,R), R ≥ 4, Corollary 1.2 with r = 2 gives 2^{−s} ≤ C R^{−(k−s)/2}(D_ν+A_ν)(0,R), which is false for large R. Tameness is needed. In [I, Corollary 9.1] it follows from (9.1) and (9.2) without recurrence.

## The other points of STATUS.md, in short

1. *Lemmas 3.1 to 3.3.* In (3.4) the outer masses of the ball B(z,2^{−i}h/8) give at most Ch^{−s}ε_j(1+Σ2^{−l(d+2−s)}). So j₀ does not depend on z and i. Correct.
2. *Lemma 4.1(b), Lemma 4.2.* After division by τ_j² the external field on B(0,h/4) is −(b+O(h)+o(1))/(s−1), and Lemma 3.2 gives a contradiction to 0 ∈ supp λ_j. The inequality with δ²|w−w'|^{1−s} holds for s < 3 and for s > 3. The three cases in Lemma 4.2(c) are complete.
3. *(5.3) to (5.5).* Correct. num2.py confirms (4.4), (4.5) and (5.8) to 6–7 digits for periodic measures whose potential is not constant on the support. There the averaged frequency increases from α−1 to α, and the frequency at a single centre is not monotone.
4. *Lemma 5.1.* (5.6), the homogeneity about all points of the support and σ_* = 0 are correct. For β = 1 see issue 2.
5. *Lemma 5.3.* W̄ = h(N−α) ≥ −C(r/R)h(R), so the limit at 0 is right. At infinity it is used only with W̄ → 0.
6. *Lemma 6.1.* (n3) holds for t < 20|p−x|. In (d) no mass escapes, since k+η < s+1.
7. *Lemma 7.1.* In (c) |x|²|(−Δ)^{α/2}ψ| is integrable, because α > 1. In (d) the sum is geometric with the ratio 2^{1+2η−α}.
8. *Lemma 8.1.* algebra.py confirms the powers in β₁, β₂, β₃. The remaining power of ρ_i is α−1−2η > 0. 𝒩 < ∞ follows from 𝒟 < ∞, and this is needed for the last conclusion.
9. *Quotations.* [I], [CI, Theorems 5 and 6], [RP, Theorem I], [RA, Theorem 1.4] and [SQ, Theorem 1.8] are quoted correctly.

**An attempt to refute Theorem 1.3.** For α < 2 the droplets of a lattice confine each other. So one could hope for a lattice of disjoint droplets with density (ρ²−|x|²)_+^{1−α/2} in equilibrium. It would have a bounded density and look flat from far away. By droplets.py the equilibrium radius is larger than half of the distance of neighbours in all 20 cases (k = 2, 3; four lattices; 1.05 ≤ α ≤ 1.95). So disjoint droplets are impossible, as the theorem says.

**Title page and formal points.** Author line exactly "Curated by Paata Ivanisvili", also in the PDF data. The acknowledgment is "The proofs in this paper were generated using Grok Bot using Grok Build." No e-mail address, no other product name. Own compilation: same text, 15 pages, no warnings.

## Issues, with the complete LaTeX text of every correction

All texts for main.tex are also in `n045K2_AUDIT_paper_1_code/fixes.py`. The program checks that each old text occurs exactly once and applies all of them to a copy. The corrected copy (md5 dd8ec3be42f1a1178b378bf68e6ceef6) compiles in 15 pages without warnings. Line numbers are those of version 1.0.

### Issue 1 (minor): Theorem 1.3 for other k-planes

*Place:* Section 3.2, line 235.

*What is wrong.* fl_k is defined with a fixed metric 𝖽, which need not be invariant under rotations. So Theorem 1.3 does not hold "by rotation" with the same ω₁ for the plane W at the end of the proof of Theorem 1.1. The source had the missing step.

*Why the new text is right.* (O,S) ↦ fl_k(OS) is continuous on a compact space and is 0 only for S ∈ F_k. So there is ω₁' > 0 such that fl_k(S) ≤ ω₁' implies fl_k(OS) ≤ ω₁ for all orthogonal O. (If the metric in [I] is chosen invariant, as audit 1 of [I] proposes, the new text is still correct.)

**(1) line 235: Section 3.2, Theorem 1.3 for other k-planes.** Replace

```latex
By rotation Theorem~\ref{thm:liouville} holds for every linear $k$-plane in place of $\R^k$. Suppose
```

by

```latex
The orthogonal group is compact and maps $\cF_k$ onto itself. So, if we make $\omega_1$ smaller, Theorem~\ref{thm:liouville} holds for every linear $k$-plane in place of $\R^k$. Suppose
```

### Issue 2 (minor): the case β = 1 in Lemma 5.1

*Place:* line 448.

*What is wrong.* "In the weak sense" means (4.2), an identity for the symmetrized double integral. That a constant derivative e·∇V_* must then be 0 is not proved. The source used the equation for mollified measures, which the paper does not contain.

*Why the new text is right.* The value of the constant is not needed. If U_*(·+te)−U_* is constant, then (4.3) gives the same measure for both functions. The rest of the proof uses only the invariance of λ_*. For β = 1 the dimension k−α+1 is not an integer, so this case is impossible anyway.

**(2) line 448: Lemma 5.1, invariance under translations for all exponents.** Replace

```latex
So $e\cdot\nabla U_*$ is a constant. If $\beta\ne1$, it is $0$, because $\nabla U_*$ is homogeneous of degree $\beta-1$. If $\beta=1$, it is $0$, because $\nabla V_*=0$ holds $\lambda_*$-almost everywhere in the weak sense. So $U_*$ and $\lambda_*$ are invariant under the translations in $L=\spn(\supp\lambda_*)$, and $\lambda_*$ lives on $L$.
```

by

```latex
So $e\cdot\nabla U_*$ is a constant, and for every $t\in\R$ the function $U_*(\cdot+te)-U_*$ is a constant. By \eqref{eq:ext} $\lambda_*$ is invariant under the translation by $te$. So $\lambda_*$ is invariant under the translations in $L=\spn(\supp\lambda_*)$, and it lives on $L$.
```

### Issue 3 (minor): constants near integers

*Place:* Section 1.2, line 116.

*What is wrong.* It is not proved that the constants are unbounded. For s slightly larger than some integers there are no nice reflectionless measures at all [NI, Theorem 1], and then every constant is admissible. True is only that the proofs give no uniform bounds.

**(3) line 116: Section 1.2, the constants near integers.** Replace

```latex
They are not explicit, and they are not bounded as $s$ tends to an integer.
```

by

```latex
They are not explicit, and the proofs give no bounds that are uniform as $s$ tends to an integer.
```

### Issue 4 (minor, credit): integrals over the centres

*Place:* Section 1.3, line 123.

*What is wrong.* The average over the centres is called new without a hint to the standard use of such integrals. Focardi and Spadaro, Proposition 4.2 and (4.5), integrate the square of (z−x)·∇u−αu over the centres x with respect to a measure, for the same equation. New here is that the average restores the monotonicity. I found no earlier result of this kind and none on Theorem 1.4 (arXiv, Crossref and web search, 30 December 2026).

**(4a) line 123: Section 1.3, credit for integrals over the centres.** Replace

```latex
New, as far as we can tell, are the average of the frequency over the centres, the estimate
```

by

```latex
Integrals of the defect of homogeneity over the centre, with respect to a measure, were used by Naber and Valtorta \cite{NV17} and, for the equation in $\R^{k+1}$, by Focardi and Spadaro \cite{FS18} to estimate how far a measure is from a plane; there the normalized energy or the frequency is monotone for every single centre. New, as far as we can tell, are the monotonicity of the averaged frequency for measures that are only stationary, the estimate
```

**(4b) line 657: new reference FS18.** Insert before `\bibitem{JN18} B.~Jaye`:

```latex
\bibitem{FS18} M.~Focardi and E.~Spadaro, \emph{On the measure and the structure of the free boundary of the lower dimensional obstacle problem}, Arch. Ration. Mech. Anal. \textbf{230} (2018), no.~1, 125--184; arXiv:1703.00678.
```

**(4c) line 659: new reference NV17.** Insert before `\bibitem{ROS14} X.~Ros-Oton`:

```latex
\bibitem{NV17} A.~Naber and D.~Valtorta, \emph{Rectifiable-Reifenberg and the regularity of stationary and minimizing harmonic maps}, Ann. of Math. (2) \textbf{185} (2017), no.~1, 131--227; arXiv:1504.02043.
```

### Issue 5 (minor, scope): the range of pairs is not mentioned

*Place:* Section 1.2, line 110; Section 1.3, line 119.

*What is wrong.* The text does not say for which pairs these cases can occur. For nice measures, (1.5) of [I] can hold only if d ≥ 59 and 14 < s < d−14; the proof is in audit 1 of [I], issue 1. The theorem in RA gives the random measures only if the inequality between the Wolff energy and the Riesz transform fails, and by SQ this is possible only for the same pairs.

**(5a) line 110: Section 1.2, for which pairs the random measures can exist.** Replace

```latex
If the Wolff energy of finite measures cannot be bounded by their $s$-Riesz transform, then there is a random reflectionless measure
```

by

```latex
If the Wolff energy of finite measures cannot be bounded by their $s$-Riesz transform (by \cite[Theorems~1.2 and~1.8(a)]{SQ} this is possible only if $d\ge59$ and $14<s<d-14$), then there is a random reflectionless measure
```

**(5b) line 119: Section 1.3, when all points are exceptional.** Replace

```latex
then all points are of this kind \cite[Corollary~1.3]{I}.
```

by

```latex
then all points are of this kind \cite[Corollary~1.3]{I}; by \cite[Lemma~7.1]{JN18}, the $T(1)$ theorem and \cite[Theorems~1.2 and~1.8(a)]{SQ} this can happen only if $d\ge59$ and $14<s<d-14$.
```

**(5c) line 657: reference JN18, which numbers are quoted.** Replace

```latex
no.~2, 599--638; arXiv:1409.8556.
```

by

```latex
no.~2, 599--638; arXiv:1409.8556. (Numbers refer to the arXiv version.)
```

### Issue 6 (minor, sheet N045): one sentence is false

*Place:* `stage4/problems/N045-…/problem.tex` (md5 767f991576db111b34ad6843810d93a8), line 127.

*What is wrong.* The Liouville theorem is stated there for every measure on ℝ^k. By Remark 9.1 of the paper this is false; the measure has to be a limit of rescaled measures.

**(6)** Replace

```latex
For the second statement in (a) one shows that a measure on $\R^k$ that looks like Lebesgue measure at all scales $\ge2$ about all points of its support is a multiple of Lebesgue measure.
```

by

```latex
For the second statement in (a) one shows that a limit of such rescaled measures that lives on $\R^k$ and looks like Lebesgue measure at all scales $\ge2$ about all points of its support is a multiple of Lebesgue measure. (For arbitrary reflectionless measures on $\R^k$ this is false; an example is a family of parallel $m$-planes with equal small distances.)
```

### Issue 7 (cosmetic): wording of Corollary 1.5

*Place:* lines 113 and 257. "Not … for all sufficiently large R" can be read in two ways. In the proof it should be said that tameness does not need recurrence, because [I, Corollary 9.1] assumes it.

**(7a) line 113: Corollary 1.5, order of the quantifiers.** Replace

```latex
There is $w>0$, depending only on $s$ and $d$, such that almost surely $\nu$ is not $w$-close to an $m$-plane or to a $k$-plane at $(0,R)$ for all sufficiently large $R$.
```

by

```latex
There is $w>0$, depending only on $s$ and $d$, with the following property: almost surely there is $R_0<\infty$ such that $\nu$ is not $w$-close to an $m$-plane or to a $k$-plane at $(0,R)$ for any $R\ge R_0$.
```

**(7b) line 257: proof of Corollary 1.5, tameness.** Replace

```latex
Almost every $\nu$ is tame \cite[proof of Corollary~9.1]{I}.
```

by

```latex
Almost every $\nu$ is tame; this part of the proof of \cite[Corollary~9.1]{I} does not use that the law is recurrent.
```

### Issue 8 (cosmetic): Lemma 4.1

*Place:* line 321. Lemma 2.1(b) is stated for continuous g.

**(8) line 321: Lemma 4.1, the pairs near the diagonal.** Replace

```latex
By Lemma~\ref{lem:states}(b) the left side converges. In $\nabla F_j$
```

by

```latex
By Lemma~\ref{lem:states}(a) and (b) the left side converges; (a) is needed for the pairs near the diagonal, where $(x-x')\cdot(X(x)-X(x'))|x-x'|^{-2}$ is bounded, but not continuous. In $\nabla F_j$
```

### Issue 9 (cosmetic): Section 1.4

*Place:* line 130. λ is flat at all scales outside of the balls 5B_i, not outside of the balls B_i (Lemma 6.1(a)).

**(9) line 130: Section 1.4, where lambda is flat at all scales.** Replace

```latex
There are disjoint balls $B(c_i,\rho_i)$, $\rho_i\le2$, outside of which $\lambda$ is flat at all scales. There $V$ has
```

by

```latex
There are disjoint balls $B(c_i,\rho_i)$, $\rho_i\le2$, such that $\lambda$ is flat at all scales about every point outside of the balls $B(c_i,5\rho_i)$. At these points $V$ has
```

## Optional improvements

**O1. Theorem 1.4 with the natural weight (1+|x|)^{−3s−3}.** The same proof works, because ∫(1+|x|)^{−s−1}dλ = 1 can be used directly.

**(O1a) line 107: Theorem 1.4 with the weight (1+|x|)^{-3s-3}.** Replace

```latex
then $\int f(x)^3(1+|x|)^{-3s-4}dx\le C$, where
```

by

```latex
then $\int f(x)^3(1+|x|)^{-3s-3}dx\le C$, where
```

**(O1b) line 461: proof of Theorem 1.4 with this weight.** Replace

```latex
$R=1$ and $\varphi(x)=(1+|x|)^{-3s-4}$. We have $m_r(x)\le C(1+r)^{s+1}(1+|x|)^{s+1}$ and $\lambda(B(0,t))\le(1+t)^{s+1}$. As $3s+4>3(s+1)$, the conditions \eqref{eq:weight} hold with a constant $A_0$ that depends on $s$, and
```

by

```latex
$R=1$ and $\varphi(x)=(1+|x|)^{-3s-3}$. We have $m_r(x)\le(1+r)^{s+1}(1+|x|)^{s+1}$, so $\varphi\,\sq(\cdot,r)^2\le C_r(1+|x|)^{-s-1}$. Hence the conditions \eqref{eq:weight} hold with a constant $A_0$ that depends on $s$, and
```

**O2.** Section 1.3: for minimizers of interaction energies with Riesz kernels bounded densities are known from the theory of the obstacle problem (Carrillo, Delgadino and Mellet, Comm. Math. Phys. 343 (2016), no. 3, 747–781). A reference would show what is new in Theorem 1.4, where the measure is only stationary.

**O3.** `STATUS.md`: "random reflectionless measures that are not recurrent" should be "with ∫₀^∞D_ν(0,t)²dt/t < ∞". The second condition is stronger.

## Sources

*Opened:* JN18, JN19, FS18 (arXiv versions); [I], CI, RA, RP, SQ, NI, `blind_reconstruction_K.md`, `AUDIT.md` of the target, sheets N041 and N045 (stage 4).
*Not opened:* Alm79, CS07, CSS08, ROS14, Wei99, and NV17 (its use is described in FS18). The bibliographic data of the references CS07, CSS08, JN18, JN19, ROS14, Wei99, FS18 and NV17 agree with Crossref; Alm79 was not checked there.

## Programs

`n045K2_AUDIT_paper_1_code/`: `fixes.py`, `fixes.diff`; `algebra.py`, `.txt` (sympy: identities and exponents); `num2.py`, `.txt` (identities and averaged frequency); `droplets.py`, `.txt` (attempt to refute Theorem 1.3).

## Step log
**11:23 PT.** Skeleton. STATUS.md with the 12 points read.
**until 11:33 PT.** Whole text read once; first derivation of every proof.
- *Theorem 1.4:* scaling, (5.2)-(5.5), Lemma 5.1, Prop. 5.2, weight (1+|x|)^{-3s-4}: correct (3s+3 would also do). *Corollary 1.5:* D_nu(0,2) >= 2^{-s}, A_nu(0,R) -> 0, use of Cor. 1.2 with r = 2: correct; tameness in [I, Cor. 9.1] does not need recurrence.
- *Lemmas 3.1-3.3, proof of Theorem 1.1:* correct. One point: "by rotation" needs a metric that is invariant under rotations (as in audit 1 of part I).
- *Lemmas 4.1, 4.2, 5.3, 6.1, 7.1, 8.1:* all exponents recomputed, correct.
Next: own compilation, comparison with the sources, quotations from [I], [CI], [RP], [SQ], numerical test of the averaged frequency, credits, sheets.
**until 11:36 PT.** Own compilation: same text, 15 pages, no warnings. Compared with the blind reader's text (blind_reconstruction_K.md, md5 c05794bf): same proof; the integrator changed three places: rotations (source: "making omega_1 smaller"; missing in the paper), the case beta = 1 in Lemma 5.1 (source: mollified equation; the paper has only the symmetrized one), Theorem 1.4 with weight and constant.
- Quotations of [CI, Theorems 5, 6], [RP, Theorem I], [SQ, Theorem 1.8], [RA, Theorem 1.4], [I]: correct.
- num2.py: (4.4), (4.5), (5.8) hold to 6-7 digits for periodic measures whose potential is not constant on the support; the averaged frequency increases from alpha-1 to alpha, the one at a single centre does not.
**until 11:39 PT.** algebra.py (sympy): (5.5), (5.8), scaling (4.8), Q_sigma, degree of lambda_*, exponents of beta_1, beta_2, beta_3: all correct. Sheets N041, N045 (stage 4): agree with the paper except for one sentence on N045 (the Liouville theorem is stated there for every measure on R^k; it needs a limit measure).
Points found so far: rotations (Section 3.2), beta = 1 (Lemma 5.1), "not bounded as s tends to an integer" is not proved, wording of Corollary 1.5, Lemma 4.1 needs 2.1(a) and (b). No fatal or major point.
**until 11:47 PT.** Second derivation of all proofs finished, no error. Attempt to refute Theorem 1.3 (droplets.py): lattices of equal droplets with regular edges confine each other for alpha < 2, but the equilibrium radius is always larger than half of the distance of neighbours (k = 2, 3; four lattices; alpha = 1.05 ... 1.95), so there is no such counterexample. Literature: nothing on the averaged frequency for stationary measures or on Theorem 1.4; related and not cited: Naber-Valtorta 2017, Focardi-Spadaro 2018 (defect of homogeneity integrated over the centres).
**until 11:49 PT.** Corrections written, applied to a copy and compiled; final report.
