Curated by Paata Ivanisvili

# Paper audit 2 of `paper/cube-poincare-duality/main.tex`

- Object: "The sharp L^p Poincaré inequality on the Hamming cube for 4/3 ≤ p ≤ 2" (problems N207 and N205), 17 pages,
  md5 `8d922ee8f3515b0ea9e0be4a94f80827` (checked at the start and at the end).
- Auditor 2 (hostile referee). Date: 21 December 2026, 15:30–16:05 PT. I had not seen this work before. I read `STATUS.md`, the `AUDIT.md` of the target
  folder and the stored outputs of its programs. I did not open the report of the other paper auditor or any `blind_*` file.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL: 0. MAJOR: 1 (a missing credit, no error in a proof). MINOR: 8.

All numbered statements are correct as printed and their proofs are complete. The main theorem is new as far as I can tell, and the questions from the
literature are quoted correctly. The one MAJOR point: the operator `T = ∇Δ^{-1}`, its use by duality, its dimension-free bounds on `L^q`, and the formula
that writes `Tg` as an average of martingale difference fields over all orders of the coordinates are in Hytönen–Naor (Studia Math. 2013). The paper does
not cite this work, and its sentence on the "closest earlier form" of Theorem 2 is not accurate (Fix 1).

One fix improves a result with no extra length: the proof of Proposition 1.3(b) gives the bound for `c_p`, not only for `T_p` (Fix 3).

All fixes were applied together to a copy in `/tmp`. Every old text occurs exactly once in `main.tex`; the copy compiles without errors, warnings or overfull lines
(18 pages, md5 of the fixed source `99b1ef2fe01da4ac0f6e12c7685bdaad`).

## 2. Verdict for every numbered statement

| Statement | Verdict | How checked |
|---|---|---|
| (1.1)–(1.4), (Q1), (Q2) | CORRECT | definitions as in [INV18, (41), (42)]; see Section 3 |
| Theorem 1 with equality cases | CORRECT | re-derived; for `4/3 < p < 2` equality passes through Theorem 2 and (4.5) to `q = 4`; numerics in Section 5 |
| Corollary 1.1; answers to (Q1), (Q2) and to [Comp, Problem 1.10] | CORRECT | |
| Theorem 2 with equality cases | CORRECT | re-derived |
| Theorem 3 with equality cases | CORRECT | re-derived; certificate checked with my own program (Section 4) |
| Theorem 4 (a), (b) | CORRECT | every constant recomputed; `1.9991/0.9991 = 2.00090…`; final bracket at `δ = 10^{-3}` is `0.1531…` |
| Corollary 1.2 | CORRECT | Taylor step, central limit theorem and density re-derived |
| Proposition 1.3 (a) | CORRECT given [Comp, Theorem C(a)] | I evaluated the test function on `Ω_20001` in floating point: left side minus right side of (1.5) is 0.0906 at `p = 1` and 0.00227 at `p = 1.1122` |
| Proposition 1.3 (b), (7.1) | CORRECT, can be strengthened | Fix 3 |
| Lemma 2.1, (2.1) | CORRECT | |
| (3.1)–(3.5), Table 1, (V1)–(V3) | CORRECT | |
| Lemma 3.1, Table 2 | CORRECT | all minors and pivots recomputed exactly from the matrices as printed |
| Lemma 3.2 | CORRECT | |
| Lemma 3.3 | CORRECT | Steps 1–4 by hand, Step 5 by the program of Appendix A and by my own program; wording of Step 1: Fix 6 |
| (3.9)–(3.11), Remark 3.4 (a)–(d) | CORRECT | (3.10) compared with the definitions for random integer-valued `g`, `n ≤ 4`, exactly |
| Lemma 4.1, (4.1)–(4.5) | CORRECT | the extra atom `*` causes no problem: the only inputs are the two endpoint inequalities on `Ω_n ⊔ {*}` |
| (5.1) and the case `p = 2` | CORRECT | |
| (6.1), (6.2), Section 6.3 | CORRECT | sources opened; constants `2^{-1/2}` and `6^{-1/3}` recomputed |
| Lemma 7.1 | CORRECT | also for complex Hilbert spaces, as it is used in Lemma 8.2 |
| Remark 7.2 | CORRECT | `s_4 = 0.74196`, `s_6 = 0.61671 < 2/π`, `s_4^{6/5} = 0.69897`, `(2/π)^{2/5} = 0.83474`; the comparison was also computed on a grid `1.001 ≤ p ≤ 1.333` |
| Lemmas 8.1–8.4, (8.1), (8.2), (i)–(iv) | CORRECT | in Lemma 8.3 I checked the two boundary lines, the exponent `θ/(1−θ) = τ` and the case `ν ≤ 1` |
| Remark 8.5 | CORRECT | |
| Section 9.1 | CORRECT | recomputed in exact arithmetic (both fractions agree) |
| Section 9.2 | CORRECT | `q/(q−1) ≤ 1.1122` for `q ≥ 9.913`; the numerical sentences agree with the stored logs |
| Problems 9.1–9.3 and the text around them | fine | |
| Appendix A | CORRECT | copied from `main.tex` and run: Table 2 and `[1419, 260, 36]`, 2.3 seconds |

Abstract and introduction claim nothing beyond the theorems.

## 3. The literature

**Quotations.** I opened the published versions of INV17, INV18 and IV17 and the latest arXiv versions of BELP08, BV, DIPV, DIR, DIRX, HW, ILHV, IV20 and ZY.

- INV18, §3.5.1: "To the best of our knowledge, the constants `c_p, T_p` are unknown for `p ∈ [1,2)`." Verbatim. The definitions (41) and (42) are (1.1) and (1.2).
  `T_p > 0` from Talagrand's inequality, `T_1 = c_1` and `2c_p ≥ T_p` are there. Corollary 3.5, Lemma A.1 and §1, (4) say what the paper uses.
- INV17, §4 "Questions", p. 1075: verbatim; the omission […] is the sentence on Talagrand's inequality.
- DIR, §1.5: verbatim. Theorem 1.10 is the number in version 2, which agrees with the citation (it was Theorem 1.9 in version 1). DIRX, Theorem 1.3: correct.
- ZY, Theorem 2.5: verbatim. HW, Theorem 2.4 and Corollary 6.1; ILHV, §2 and §3; BV, p. 3; IV17, Corollary 3; IV20, (12): correct.
- BELP08, Theorem 1.1, case (i): the gradient there has no factor 1/2 and the constant is `π/4`; this is `π/2` here, for `1 ≤ p ≤ 2`, also for complex-valued functions.
- The numbers of the companion paper (§1.1, Lemma 2.5, Theorems B and C(a), Propositions D and E, Corollary H, Problem 1.10, the numerical values 1.12 and 1.1156) are right.

**Is the main theorem new?** As far as I can tell, yes. I went through the lists of works that cite INV17, INV18, ILHV and Hytönen–Naor, opened the relevant ones, and searched arXiv and
the web through December 2026. No work gives `c_p` or `T_p` for a `p` in `(1,2)` for real functions, or Theorem 2 with the constant 1. In particular:

- Naor–Schechtman (2002) give `T_p ≥ (p−1)^p`; the paper should say so (Fix 2). Hytönen–Naor (2013) see Fix 1.
- Beckner's inequality, its improvements IV17 and IV20, and the inequality of Latała–Oleszkiewicz have another right side (a weighted or an `L²` gradient) or need `f ≥ 0`. They do not imply Theorem 1.
- For `n = 1` Theorem 1 is Clarkson's inequality `E|m+cx_1|^p ≤ |m|^p+|c|^p`. I found no Hanner-type inequality that implies the case of general `n`.
- Beltran–Ivanisvili–Madrid treat sets of measure 1/2; this is superseded by DIR and DIRX. No citation is needed.
- Preprints of 2024–2026: Ivanisvili–Stone, Han–Wang and Tomar concern `p = 1`; Ivanisvili–Xie–Zhang concern `{−1,1}`-valued functions; the papers on fractional Riesz transforms
  (arXiv:2609.03993, 2609.09040) and on Rademacher and Enflo type (2609.32666, 2611.24382), and arXiv:2612.30314 have no sharp constants for `1 < p < 2` in this inequality.

## 4. The computer-assisted step

`code_audit2/certificate_check.py` reads the ten matrices from the LaTeX of Section 3.2 (not from the appendix) and builds the vectors from Table 1 and (V1)–(V3).
In exact arithmetic it confirms: all leading minors and pivots of Table 2; identity (3.6) for all quadruples of subsets of `{1,…,n}`, `n ≤ 5`, with empty symmetric
difference, not all empty; identity (3.10) against the definitions for random integer-valued `g`, `n ≤ 4`. The program of Appendix A and copies of the
two programs in `code_A/` were rerun and pass. The degree count (5 for no empty set, 4 for one empty set) and the numbers of points, 792 and 35, are right, so
the finite check implies Lemma 3.3 for all finite sets.

## 5. Numerical check of the main inequality at p = 4/3

`code_audit2/search_primal.py` maximises `R(f) = (E|f|^p − |E f|^p)/E|∇f|^p` over all real `f` on `Ω_n` (L-BFGS with exact gradient, smoothing parameter sent to 0 in five
steps, ten types of starting points, then 200 steps of basin hopping from the best critical point that is not a multiple of a coordinate). Evidence only.

| n | starts | max R | attained at | largest other critical value |
|---|---|---|---|---|
| 1 | 400 | 1.000000000000 | `c x_1` | – |
| 2 | 400 | 1.000000000000 | `c x_j` | 0.842300963 |
| 3 | 400 | 1.000000000000 | `c x_j` | 0.923764700 |
| 4 | 1500 | 1.000000000000 | `c x_j` | 0.923764700 |
| 5 | 1500 | 1.000000000000 | `c x_j` | 0.923764700 |
| 6 | 1500 | 1.000000000000 | `c x_j` | 0.923764700 |

The value 0.92376… belongs to `f = 0.37874 (x_1+x_2+x_3) − 0.13622 x_1x_2x_3`. For functions of `x_1+…+x_n` the largest `R` is 0.8746, 0.8890, 0.8943, 0.8966, 0.8980 for
`n = 10, 40, 100, 200, 400`. Control: at `p = 1.05`, `n = 400`, the same method finds `R = 1.0386 > 1`, as Proposition 1.3(a) predicts, so it does detect violations.
The dual inequality (1.6) was searched in the same way for `q ∈ {2.5, 3, 4}`, `n ≤ 5`, and for `q = 4`, `n = 6` (`search_dual.py`): the maximum of the ratio is 1.

## 6. Fixes

### Fix 1 (MAJOR; credit). Hytönen–Naor, "Pisier's inequality revisited"

T. Hytönen and A. Naor, Studia Math. 215 (2013), 221–235 (arXiv:1207.5375), study the operator `g ↦ (Δ^{-1}∂_j g)_j`, which is `T`. Section 2 has the duality with inequalities for
`Σ_j Δ^{-1}∂_j f_j`. Theorem 2.1: for functions with values in a UMD⁺ space and `1 < q < ∞`, the `L^q` norm of the Rademacher sum `Σ_j δ_j Δ^{-1}∂_j g` is at most `β_q^+ ‖g‖_q`. For real `g`
and `q ≥ 2` this contains `‖|Tg|‖_q ≤ β_q^+ ‖g‖_q`. The proof (§3, formula (3.4)) shows that `Tg` is the average of the martingale difference fields over all orders of the coordinates; the
paper has the same formula in Section 6.3 without a reference. Together with Davis' estimate this averaging gives `‖|Tg|‖_q ≤ s_q^{-1}‖g‖_q`; for `2 ≤ q ≤ 4` one has `s_q^{-1} ≤ s_4^{-1} = 1.348`, which is
better than `π/2`. So the bound of Zhang and Yang is not the closest earlier form of Theorem 2 in the range of the theorem. The novelty of Theorem 2 (constant 1) is not touched.

Old text (1a):

```latex
For the martingale differences of $g$ it is the method of \cite{INV17,INV18}. For $p=1$ and the field $\int_0^\infty\nabla P_tg\dd t=Tg$ it is used in \cite[\S2]{ILHV}, and
```

New text (1a):

```latex
For the martingale differences of $g$ it underlies the method of \cite{INV17,INV18}, which is formulated with Bellman functions. For the field $Tg$ it was used by Hyt\"onen and Naor \cite[\S2]{HN} in a study of Pisier's inequality for functions with values in a Banach space. For $p=1$ it is used in \cite[\S2]{ILHV}, where $Tg$ is written as $\int_0^\infty\nabla P_tg\dd t$, and
```

Old text (1b):

```latex
The closest earlier form of Theorem~\ref{thm:dual} that we know is due to Zhang and Yang \cite[Theorem~2.5]{ZY}: if $q\ge2$ and $g$ is a real or complex function with $\E g=0$, then $\|\,|Tg|\,\|_q\le\frac\pi2\|g\|_q$. They write that ``no assertion is made that $\pi/2$ is optimal''. For real $g$ and $2\le q\le4$, Theorem~\ref{thm:dual} replaces $\frac\pi2$ by the sharp constant $1$.
```

New text (1b):

```latex
Estimates of the form $\|\,|Tg|\,\|_q\le C\|g\|_q$ for $q\ge2$ and $\E g=0$, with a constant $C$ that does not depend on $n$, were known before, but only with $C>1$ for $q>2$. For real $g$ such an estimate is contained in a theorem of Hyt\"onen and Naor \cite[Theorem~2.1]{HN} on Banach-space-valued functions, with a constant from martingale theory. Their averaging argument and the estimate of Davis give $C=1/s_q$ for real $g$ (Section~\ref{ss:ceiling}). Zhang and Yang \cite[Theorem~2.5]{ZY} proved the estimate with $C=\frac\pi2$ for real and complex $g$; they write that ``no assertion is made that $\pi/2$ is optimal''. For real $g$ and $2\le q\le4$, Theorem~\ref{thm:dual} gives the sharp constant $C=1$.
```

Old text (1c):

```latex
The field $Tg$ is the average of the fields $d$ over all $n!$ orders of the coordinates: in a random order, an element $j\in S$ is the last element of $S$ with probability $1/|S|$, and we obtain \eqref{eq:T}. The averaging gives the factor $1/|S|$, which is smaller than $1$ for all $|S|\ge2$.
```

New text (1c):

```latex
The field $Tg$ is the average of the fields $d$ over all $n!$ orders of the coordinates \cite[\S3]{HN}: in a random order, an element $j\in S$ is the last element of $S$ with probability $1/|S|$, and we obtain \eqref{eq:T}. By convexity, the estimate of Davis for all orders gives $\|\,|Tg|\,\|_q\le s_q^{-1}\|g\|_q$ for $\E g=0$ and $q\ge2$. This argument does not use the gain from the averaging, that is, the factor $1/|S|$, which is smaller than $1$ for all $|S|\ge2$.
```

Old text (1d):

```latex
\bibitem{HW}
```

New text (1d):

```latex
\bibitem{HN}
T.~Hyt\"onen and A.~Naor, \emph{Pisier's inequality revisited}, Studia Math. \textbf{215} (2013), no.~3, 221--235; arXiv:1207.5375.

\bibitem{HW}
```

### Fix 2 (MINOR; credit). Naor–Schechtman, and the range of p in the first sentence of Section 1.2

INV18 (§1) names two previously known bounds, the one of Naor and Schechtman, which gives `T_p ≥ (p−1)^p` (see also INV18, §3.5.1), and the one of [BELP08]. The paper mentions only the second.
Moreover `T_p` is defined in the paper only for `1 ≤ p ≤ 2`, so "for every `p ≥ 1`" has no meaning for `p > 2`.

Old text (2a):

```latex
An inequality of Talagrand \cite{Tal93} implies $T_p>0$ for every $p\ge1$; see \cite[\S3.5.1]{INV18}.
```

New text (2a):

```latex
An inequality of Talagrand \cite{Tal93} implies $T_p>0$ for $1\le p\le2$, and an inequality of Naor and Schechtman \cite[Theorem~1]{NS} implies $T_p\ge(p-1)^p$ for $1<p\le2$; see \cite[\S3.5.1]{INV18}.
```

Old text (2b):

```latex
\bibitem{Pee70}
```

New text (2b):

```latex
\bibitem{NS}
A.~Naor and G.~Schechtman, \emph{Remarks on non linear type and Pisier's inequality}, J. Reine Angew. Math. \textbf{552} (2002), 213--236.

\bibitem{Pee70}
```

### Fix 3 (MINOR; stronger statement, same proof). Proposition 1.3(b) holds for `c_p`

In the truncation argument one can keep the mean: `|E g| ≤ |E g_0| + λ`, and Theorem 3 for `g_0` also contains `(E g_0)^4`. The integration over `λ` gives the factor 1 for the mean and `(2/π)^{q−4}` for `Tg`:
`|E g|^q + (2/π)^{q−4} E|Tg|^q ≤ E|g|^q` for `q ≥ 4`. Hölder's inequality with the weight `κ = (2/π)^{1−4/q}` then gives `c_p ≥ (2/π)^{4−3p}`, which is stronger because `c_p ≤ T_p`. Near `p = 1`
the known bounds for `c_p` were only `s_{p'}^p → 0` and `½T_p`. I checked the proof line by line and tested the new form of (7.1) for `q ∈ {5,6,8,12}`, `n ≤ 5` (maximum of the ratio: 1, attained by
constants). The other auditor should confirm these few lines. The last addition says that `π/2` in Lemma 7.1 is not the best constant for real `g`; [ILHV] proves this.

Old text (3a):

```latex
\textup{(b)} $T_p\ge(2/\pi)^{4-3p}$ for $1<p\le\frac43$.
```

New text (3a):

```latex
\textup{(b)} $c_p\ge(2/\pi)^{4-3p}$ for $1<p\le\frac43$.
```

Old text (3b):

```latex
The bound in part~(b) is $1$ for $p=\frac43$ and tends to $\frac2\pi$ as $p\to1$; it is larger than the bounds $(2/\pi)^p$ and $s_{p'}^p$ (Remark~\ref{rem:compare}).
```

New text (3b):

```latex
Since $T_p\ge c_p$, the bound in part~(b) holds for $T_p$ too. It is $1$ for $p=\frac43$ and tends to $\frac2\pi$ as $p\to1$; it is larger than the bounds $(2/\pi)^p$ for $T_p$ and $s_{p'}^p$ for $c_p$ (Remark~\ref{rem:compare}).
```

Old text (3c):

```latex
\E|Tg|^q\le\Bigl(\frac\pi2\Bigr)^{q-4}\E|g|^q\qquad(q\ge4,\ g\colon\Om_n\to\R).
\end{equation}
For $q=4$ this follows from Theorem~\ref{thm:quartic}.
```

New text (3c):

```latex
|\E g|^q+\Bigl(\frac2\pi\Bigr)^{q-4}\E|Tg|^q\le\E|g|^q\qquad(q\ge4,\ g\colon\Om_n\to\R).
\end{equation}
For $q=4$ this is Theorem~\ref{thm:quartic}.
```

Old text (3d):

```latex
so that $|g_0|=(|g|-\lambda)_+$. By Lemma~\ref{lem:sup}, $|Tg|\le|Tg_0|+|Tg_1|\le|Tg_0|+\frac\pi2\lambda$. By Theorem~\ref{thm:quartic} for $g_0$,
\[
\E\bigl(|Tg|-\tfrac\pi2\lambda\bigr)_+^4\le\E|Tg_0|^4\le\E g_0^4=\E(|g|-\lambda)_+^4 .
\]
```

New text (3d):

```latex
so that $|g_0|=(|g|-\lambda)_+$ and $|g_1|\le\lambda$. Then $|\E g|\le|\E g_0|+\lambda$, and $|Tg|\le|Tg_0|+|Tg_1|\le|Tg_0|+\frac\pi2\lambda$ by Lemma~\ref{lem:sup}. By Theorem~\ref{thm:quartic} for $g_0$,
\[
\bigl(|\E g|-\lambda\bigr)_+^4+\E\bigl(|Tg|-\tfrac\pi2\lambda\bigr)_+^4\le(\E g_0)^4+\E|Tg_0|^4\le\E g_0^4=\E(|g|-\lambda)_+^4 .
\]
```

Old text (3e):

```latex
With $c=\frac\pi2$ on the left side and $c=1$ on the right side we obtain \eqref{eq:qabove4}.

Now let $1<p\le\frac43$ and $q=p/(p-1)\ge4$. Let $f\colon\Om_n\to\R$ with $\E f=0$, not identically $0$, and put $\psi=|f|^{p-2}f$ as before. Then $f\psi=|\psi|^q=|f|^p$. By Lemma~\ref{lem:duality}, H\"older's inequality and \eqref{eq:qabove4},
\[
\E|f|^p=\E\nabla f\cdot T\psi\le\|\nabla f\|_p\,\|T\psi\|_q\le\Bigl(\frac\pi2\Bigr)^{1-4/q}\|\nabla f\|_p\,\bigl(\E|f|^p\bigr)^{1/q} .
\]
We divide by $(\E|f|^p)^{1/q}$ and raise the result to the power $p$. Since $p\bigl(1-\frac4q\bigr)=p-4(p-1)=4-3p$, we get $\E|f|^p\le(\pi/2)^{4-3p}\,\E|\nabla f|^p$. For general $f$ we apply this to $f-\E f$.\qed
```

New text (3e):

```latex
With $c=\frac\pi2$ for the second term and $c=1$ for the other two terms we obtain \eqref{eq:qabove4}.

Now let $1<p\le\frac43$, $q=p/(p-1)\ge4$ and $\kappa=(2/\pi)^{1-4/q}$. Let $f\colon\Om_n\to\R$ be not identically $0$, and put $\psi=|f|^{p-2}f$ as before. Then $f\psi=|\psi|^q=|f|^p$. As in \eqref{eq:holder}, Lemma~\ref{lem:duality}, H\"older's inequality and \eqref{eq:qabove4} give
\begin{align*}
\E|f|^p&=(\E f)(\E\psi)+\E\,(\kappa^{-1}\nabla f)\cdot(\kappa\,T\psi)\\
&\le\bigl(|\E f|^p+\kappa^{-p}\,\E|\nabla f|^p\bigr)^{1/p}\bigl(|\E\psi|^q+\kappa^q\,\E|T\psi|^q\bigr)^{1/q}
\le\bigl(|\E f|^p+\kappa^{-p}\,\E|\nabla f|^p\bigr)^{1/p}\bigl(\E|f|^p\bigr)^{1/q} .
\end{align*}
We divide by $(\E|f|^p)^{1/q}$ and raise the result to the power $p$. This gives $\kappa^p\bigl(\E|f|^p-|\E f|^p\bigr)\le\E|\nabla f|^p$. Since $p\bigl(1-\frac4q\bigr)=p-4(p-1)=4-3p$, we have $\kappa^p=(2/\pi)^{4-3p}$.\qed
```

Old text (3f):

```latex
then $p'\ge4$ and $s_{p'}^p\le s_4^{6/5}<0.70<0.83<(2/\pi)^{2/5}\le(2/\pi)^{4-3p}$.
\end{remark}
```

New text (3f):

```latex
then $p'\ge4$ and $s_{p'}^p\le s_4^{6/5}<0.70<0.83<(2/\pi)^{2/5}\le(2/\pi)^{4-3p}$.

For real-valued $g$ the constant $\frac\pi2$ in Lemma~\ref{lem:sup} is not optimal \cite{ILHV}. The unrefereed preprint \cite[Theorem~2.4 and Corollary~6.1]{HW} claims the optimal constant $\sqrt{\pi/2}$. With this constant the proof of part~(b) would give $c_p\ge(2/\pi)^{(4-3p)/2}$.
\end{remark}
```

### Fix 4 (MINOR). Equality in (1.2)

Section 1.1 announces "all cases of equality", but for (1.2) nothing is said. One sentence is enough.

Old text (4):

```latex
\end{corollary}

Since $s_{p'}<1$ for $p<2$, Corollary~\ref{cor:const} gives
```

New text (4):

```latex
\end{corollary}

For $\frac43\le p<2$, equality holds in \eqref{eq:Tp} with $T_p=1$ if and only if $f=m+cx_j$ for some $m,c\in\R$ and $1\le j\le n$; to see this, apply Theorem~\ref{thm:main} to $f-\E f$.

Since $s_{p'}<1$ for $p<2$, Corollary~\ref{cor:const} gives
```

### Fix 5 (MINOR). The constant of Durcik, Ivanisvili and Roos

The paper quotes their open question for complex-valued functions and answers it for `1.9991 ≤ p ≤ 2`, but does not say so.

Old text (5):

```latex
This includes complex-valued functions ($H=\C=\R^2$), which Theorem~\ref{thm:main} does not cover.
```

New text (5):

```latex
This includes complex-valued functions ($H=\C=\R^2$), which Theorem~\ref{thm:main} does not cover; so the constant $C_p$ of \cite[\S1.5]{DIR} is equal to $1$ for these $p$.
```

### Fix 6 (MINOR). Step 1 of the proof of Lemma 3.3

The vectors contain `a`, `b`, `r` and `|U|`, so the contribution of an index depends also on the region counts. The conclusion of Step 1 is not affected.

Old text (6):

```latex
that the contribution of an index $I$ to \eqref{eq:K} depends only on the regions of its entries.
```

New text (6):

```latex
that the contribution of an index $I$ to \eqref{eq:K} depends only on the region counts and on the regions of its entries.
```

### Fix 7 (MINOR; wording). Abstract

A certificate does not "reduce to" an identity.

Old text (7):

```latex
The certificate reduces to a polynomial identity in seven variables. A finite computation in exact arithmetic verifies this identity; we include a short program.
```

New text (7):

```latex
The certificate rests on a polynomial identity in seven variables. A finite computation in exact arithmetic verifies this identity; we include a short program.
```

### Fix 8 (MINOR). Published sources

Inequality (6.1) is stated as formula (14) in the published version of IV17, so the reader does not depend on the numbering of a preprint. For `s_{p'} < 1` the primary source is INV18, Lemma A.1.

Old text (8a):

```latex
\cite[(12) in the arXiv version]{IV20}, and for $1<p\le2$
```

New text (8a):

```latex
\cite[(12) in the arXiv version]{IV20}, see also \cite[(14)]{IV17}, and for $1<p\le2$
```

Old text (8b):

```latex
and $s_{p'}<1$ for $p<2$ \cite[Lemma~2.5]{Comp}.
```

New text (8b):

```latex
and $s_{p'}<1$ for $p<2$; see \cite[Lemma~A.1]{INV18} and \cite[Lemma~2.5]{Comp}.
```

### Fix 9 (MINOR; optional). The stronger form for q = 4

Section 9.1 shows that the stronger form `E(|E g|²+|Tg|²)^{q/2} ≤ E|g|^q` fails for `q = 6` and does not mention `q = 4`, the first question of a reader. By Lemma 4.1 (without the extra atom) and the argument of
Section 8.1, a positive answer would give Theorem 4(b) for real-valued `f` and all `p ∈ [4/3,2]`, which is stronger than Theorem 1. Numerically the answer seems to be yes: in floating-point semidefinite programming
`E g⁴ − E(|E g|²+|Tg|²)²` is a sum of squares for `n ≤ 5`, and searches over all `g` with `n ≤ 5` and over functions of `x_1+…+x_n`, `n = 20, 60`, found no violation. But with the vectors of Table 1 and other matrices
the program finds no certificate that is independent of `n`, for any constant in place of 4 in (3.6); one would need more vectors.

Old text (9):

```latex
For this function inequality \eqref{eq:dual} with $q=6$ holds: its left side is $0.4490\ldots$.
```

New text (9):

```latex
For this function inequality \eqref{eq:dual} with $q=6$ holds: its left side is $0.4490\ldots$. We do not know whether the stronger form holds for $q=4$. If it does, then Lemma~\ref{lem:interp} and the argument of Section~\ref{s:hilbert} give the first inequality of Theorem~\ref{thm:hilbert}(b) for all real-valued $f$ and all $p\in[\frac43,2]$.
```

## 7. Bibliography

All 19 entries exist with the printed data (compared with the publishers' records and arXiv). Every entry is cited, and there is no citation without entry. The record of [Tom] is the one for all versions
(version 4 is of 28 November 2026; its abstract says that the value of `T_1` is also formally verified, which the paper may mention). [HW] and [Tom] are described correctly as unrefereed. I did not open BG99, Bon70, Dav76, Pee70 and Tal93: BG99 is only mentioned, Bonami's inequality and
Lemma 4.1 are proved in the paper, and Davis' and Talagrand's theorems are used only as INV18 states them. The two new entries were checked in the same way; I read Hytönen–Naor in arXiv
version 2 and Theorem 1 of Naor–Schechtman in the text of the paper.

## 8. Writing and form

- Clear, self-contained and neutral; notation is defined before use; no undefined or multiply defined label; no unused macro; no doubled words.
- Author line, `pdfauthor` and the Acknowledgments subsection are exactly as required. No other mention of tools, and no company, product or e-mail address.
- Build of the original: three runs, 0 errors, 0 warnings, no overfull or underfull box, 17 pages; the metadata are correct.
- Title and abstract are accurate.

## 9. Files

- `code_audit2/fixes.diff`: unified diff for `patch -p1` inside the paper folder; tested on a copy.
- `code_audit2/certificate_check.py`, `certificate_check.txt`: exact check of Section 3 (Section 4 of this report).
- `code_audit2/search_primal.py`, `search_symmetric.py`, `search_dual.py` with outputs `.txt`: numerical evidence (Section 5 and Fix 3).

`main.tex` was not edited, and no git command that writes was run. Copies of papers of other authors were kept only in `/tmp`.
