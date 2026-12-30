Curated by Paata Ivanisvili

# Paper audit 2: `paper/szego-all-weights` (N149)

**Verdict: ACCEPT WITH FIXES.** One major issue; it concerns only a credit (a false claim of novelty in Section 1.5) and no proof. Three cosmetic issues. All theorems and proofs are correct.

Text read: `main.tex`, md5 f33475cda70a1d417f528645021ad6aa, 1252 lines, 26 pages, commit e23ed82f7. Work: 29 December 2026, 21:26--22:26 PT. I did not open the report of the other paper auditor.

I read the text line by line in the order of the task: the classification and the weight (2−x)^4, then the linear part, then the main theorem, then the rest. Every formula was derived again. Sections 8 and 9 and the proof of Theorem 1.3 were derived twice.

## 1. Statements

| Statement | Result | What I checked |
|---|---|---|
| Lemmas 2.1–2.4 | VALID | reduction to A_*, step sum rule (2.9) also numerically, semicontinuity |
| Lemmas 3.1–3.3, Theorem 1.1 | VALID | duality, existence, uniqueness, no mass at infinity, continuity, g_A ≥ 0 |
| Lemmas 4.1–4.4, Proposition 4.5, Remark 4.6 | VALID | all constants, the sets in Boole's identity, both edges in the trial measure; (4.11) also numerically |
| Theorem 1.2 (main theorem) | VALID | both directions, for all J in the class, infinitely many eigenvalues allowed |
| Lemma 5.1, Theorem 1.4 | VALID | also numerically for (2−x)^2 |
| Proposition 6.1, example after it | VALID | also numerically |
| Theorem 1.3 (linear part, every A) | VALID | see Section 2 below |
| Remark 6.2 | VALID WITH FIX | issue 3 |
| Proposition 6.3, Lemma 6.4, Corollary 6.5 | VALID | each error term; also numerically |
| Lemmas 7.1–7.3, Theorem 1.7, Proposition 7.4, Remark 7.5 | VALID | the first statement of Theorem 1.7 is not new: issue 1 |
| (F1)–(F8) | VALID | compared with [I], [II], [III]: numbers and hypotheses agree; (F6): issue 2 |
| Lemmas 8.1–8.4, Theorem 1.5 | VALID | exactly four kinds of weights; r is unique in (b)–(d) |
| Lemmas 9.1, 9.2, Theorem 1.6, Remark 9.3 | VALID | orders 6, 4, 2; the ideal in Lemma 9.2; the estimate of the part near the frequency π |
| Section 1.5 (literature) | VALID WITH FIX | issue 1 |
| Section 10 | VALID | the scaling remark in item 1 agrees with the known cases for μ_− = 0; item 4: issue 4 |

## 2. Theorem 1.3 at the points ±2 (the statement with one source)

This is the critical place, so here is what I verified. (a) E_n ≤ Cε_n² uses only that (1+f_n)σ_0 is a probability measure with the first coefficients s_n. (b) The bounds (w−1)² ≤ 4G(w) for w ≤ 2 and w−1 ≤ 4G(w) for w > 2 hold (4(1−log 2) = 1.23). (c) β_n(ℝ) → 0 needs only that σ_0 has no atoms at the zeros of A. (d) The function ω/B is in L²(σ_0) only if B divides ω; at ±2 the exponent is −2+1/2 = −3/2, so the argument does not use A(±2) ≠ 0. (e) The degree count: deg ω_* ≤ k and P_l with l = k+1, k+2. (f) From the moments to the entries: |y_n|² = o(|y_n|). There is no gap.

## 3. Issues

### Issue 1 (major; credit only) — Section 1.5, paragraph "Minimizers", main.tex line 180; text after Theorem 1.7, line 174

The paper says: "So for W>0 the first statement of Theorem 1.7 and the recursion are essentially known. New are the relation to ∫W log w dm and the case in which W has zeros on the circle." The second claim is false for the first statement of Theorem 1.7. The case with zeros on the circle is known:

- T. T. Georgiou, *The interpolation problem with a degree constraint*, IEEE Trans. Automat. Control 44 (1999), 631–635. The abstract says that the purpose is "to extend the result to the case of nonnegative trigonometric polynomials as well". [BGeL] says the same in its introduction.
- C. I. Byrnes, T. T. Georgiou, A. Lindquist, A. Megretski, *Generalized interpolation in H^∞ with a complexity constraint*, Trans. Amer. Math. Soc. 358 (2006), 965–987. Theorem 1: for a strict contraction T that commutes with the compressed shift on K = H²⊖φH², and for every outer σ in K with σ(0)>0, there is exactly one pair (a,b), a outer in K, a(0)>0, b in K, with f = b/a, ‖f‖ ≤ 1, f(S) = T, |a|²−|b|² = |σ|² on the circle. Theorem 5: f is the only maximizer of ∫|σ|² log(1−|f|²)dm among the solutions. Theorem 18: continuity in T. After Theorem 22 the history is given (uniqueness: [BLGM], "except when σ has a zero on 𝕋", which was settled by Georgiou in 1999).

Take φ = z^{L+1}, so K is the space of the polynomials of degree at most L, |σ|² = W, and let T be the compression of the multiplication by zf, f the given Schur function; ‖T‖ < 1 if and only if the first L Schur parameters of f are in the open disc. Then b = Ta gives b(0) = 0, so b = zB and a = A_B. This is the bijection of Theorem 1.7 for every W ≥ 0, and Theorem 5 there is the extremal property in Lemma 7.1. I checked the dictionary with 20 random pairs (W,B), W with L zeros on the circle (error 1e-13). No proof in the paper is affected. The equivalence (1.10) is not in these papers.

**Fix 1a**, line 180. Replace `The functions $B/A_B$ occur in Byrnes, Georgiou and Lindquist \cite{BGeL}.` by
```latex
The functions $B/A_B$ and their extremal property (Lemma~\ref{lem:minC}) are in Byrnes, Georgiou, Lindquist and Megretski \cite[Theorems~1 and~5]{BGLM}; in the equivalent form $(A_B+zB)/(A_B-zB)$, with positive real part, they occur already in Byrnes, Georgiou and Lindquist \cite{BGeL}.
```
**Fix 1b**, line 180. Replace the text from `If $W>0$ on the circle, the measures` to `the case in which $W$ has zeros on the circle.` by
```latex
On the circle, the measures with the Schur functions $B/A_B$ are the rational extensions of bounded degree of a finite covariance sequence, with prescribed zeros. That there is exactly one for given data was conjectured, and in part proved, by Georgiou \cite{Ge}. It was proved by Byrnes, Lindquist, Gusev and Matveev \cite{BLGM} for $W>0$, and by Georgiou \cite{Ge99} if $W$ has zeros on the circle. So the first statement of Theorem~\ref{thm:circle} is known for all $W$. (In \cite[Theorem~1]{BGLM} take the inner function $z^{L+1}$, and apply the theorem to $z$ times the Schur function.) We give a short proof. If $W>0$, the recursion $a_{n+L}=\Psi_W(a_n,\dots,a_{n+L-1})$ is the restriction of a fast filtering algorithm, which was studied as a nonlinear dynamical system in \cite{BLM,BLGM}, to the leaf with the given zeros. New is the equivalence \eqref{eq:circle}, that is, the relation of the recursion to $\int W\log w\,dm$.
```
**Fix 1c**, line 174 (after Theorem 1.7). Before `For $W=\prod_k(1-\cos(\theta-\theta_k))^{m_k}$ and` insert
```latex
The first statement is known; see Section~\ref{ss:literature}.
```
**Fix 1d**, bibliography, before `\bibitem{BGuL}` and before `\bibitem{GZ}`:
```latex
\bibitem{BGLM}
C.~I.~Byrnes, T.~T.~Georgiou, A.~Lindquist and A.~Megretski, \emph{Generalized interpolation in $H^\infty$ with a complexity constraint}, Trans. Amer. Math. Soc. \textbf{358} (2006), no.~3, 965--987.

\bibitem{Ge99}
T.~T.~Georgiou, \emph{The interpolation problem with a degree constraint}, IEEE Trans. Automat. Control \textbf{44} (1999), no.~3, 631--635.
```

**Fix 1e**, sheet `problems/N149-…/problem.tex`, line 600, credits to Theorems 19–21. Replace the sentence that begins `For $W>0$ the first statement of Theorem~21 and the recursion` and ends `the relation to $\int W\log w$ is not there.` by
```latex
The first statement of Theorem~21 is known for every $W$. It is the theorem on rational covariance extensions with prescribed zeros, conjectured and in part proved by Georgiou \cite{Geo}, proved by Byrnes, Lindquist, Gusev and Matveev \cite{BLGM} for $W>0$ and by Georgiou \cite{Geo99} if $W$ has zeros on the circle; in terms of Schur functions, together with the extremal property of $B/A_B$, it is in Byrnes, Georgiou, Lindquist and Megretski \cite[Theorems~1 and~5]{BGLM}. For $W>0$ the recursion $\alpha_{n+L}=\Psi_W(\alpha_n,\dots,\alpha_{n+L-1})$ is the fast filtering algorithm that is studied as a dynamical system in \cite{BLGM}. The equivalence in Theorem~21 is not there.
```
and add to the bibliography of the sheet
```latex
\bibitem{Geo99} T.~T.~Georgiou, \emph{The interpolation problem with a degree constraint}, IEEE Trans.\ Automat.\ Control \textbf{44} (1999), 631--635.
\bibitem{BGLM} C.~I.~Byrnes, T.~T.~Georgiou, A.~Lindquist, A.~Megretski, \emph{Generalized interpolation in $H^\infty$ with a complexity constraint}, Trans.\ Amer.\ Math.\ Soc.\ \textbf{358} (2006), 965--987.
```

### Issue 2 (cosmetic) — (F6), Section 9.1, line 1042

[III, Lemma 4.2(b)] assumes that the sum over all critical tuples vanishes for all functions with both components (frequencies 0 and π). (F6) uses only the tuple (0,…,0) and functions with one component. This follows from the proof there, not from the statement. Replace `(F6) \cite[Lemma~4.2]{III}` by
```latex
(F6) \cite[Lemma~4.2 and its proof]{III}
```

### Issue 3 (cosmetic) — Remark 6.2, line 650

A quotient determines its denominator only up to a constant, so the factor 2 has no meaning without a normalization. (After the cancellation of the 2k common zeros one gets b(ζ)²(1−ζ²)/b(ζ), up to a constant.) Replace `and its denominator tends to $2b(\zeta)(1-\zeta^2)$` by
```latex
and its denominator, suitably normalized, tends to $b(\zeta)(1-\zeta^2)$
```

### Issue 4 (cosmetic) — Section 10, item 4, line 1156

[III] makes the convention that one point and two opposite points are regular polygons. Without it the sentence is false for one or two critical points. Replace `are the vertices of a regular polygon \cite{III}` by
```latex
are the vertices of a regular polygon \cite{III}; here one point and two opposite points count as regular polygons
```
(The sheet has this convention in Theorem 18(c); nothing to change there.)

I inserted all these texts, and the optional text O1, in a copy of the paper: it compiles without warnings, errors or overfull boxes (27 pages).

## 4. Optional improvements

**O1. A partial answer to question 2 of Section 10.** For A_* = (2−x)² and A_* = (2+x)² the condition of Theorem 1.4 is necessary, so the second series can be omitted if Ψ_A is replaced by Ψ_A^•. I found this during the tests (Section 6, test 6); the proof is short. Text for the end of item 2 (line 1152):
```latex
For $A_*=(2-x)^2$, and by symmetry for $A_*=(2+x)^2$, the answer is yes. Indeed, if $\Lambda_A(J)<\infty$, then $\ddj\in\ell^4$ \cite[Theorem~1(b)]{I}. So by Theorem~\ref{thm:main} it is enough to show that
\begin{equation}\label{eq:twopsi}
|\Psi_A(s)-\Pb_A(s)|\le C\eps^2,\qquad\eps=|s-s^0|\to0 .
\end{equation}
If $\sigma_s$ is carried by $[-2,2]$, then $\sigma_s=\sigma^\bullet_s$. Otherwise, with $t=2-x$, we have $\rho_s=r(t+h)^2$, $h>0$, and $\sigma_s$ has a mass $\tau>0$ at $t=-h$. Let $\rho^\bullet_s=r^\bullet(t^2+Pt+Q)$. The identity in \eqref{eq:dual} holds for $\sigma=\sigma_s$ and $\rho=\rho^\bullet_s$ too, and $F^0(\sigma_s)=V(s)\le V^\bullet(s)=\Phi_s(\rho^\bullet_s)$. So $\rho_s^\bullet\le0$ at $t=-h$, that is, $Q\le Ph-h^2$. Hence $P\ge h$ and $0\le Q\le\frac14P^2$. Let $e_j$ be the integral of $t^j$ with respect to $\sigma_s$; for $j\le2$ it is the same for $\sigma^\bullet_s$. Integrate $\rho_s/(t+h)=r(t+h)$ with respect to $\sigma_s$ and $t$ with respect to $\sigma_s^\bullet$. The point masses are at $t=-h$ and at $t=0$ and do not contribute. Since $\int t^{-1}d\sigma_0=1$, we get
\[
r(e_1+h)=\int\frac{t^2\,d\sigma_0}{t+h}=2-h+O(h^2),\qquad r^\bullet e_1=\int\frac{t^3\,d\sigma_0}{t^2+Pt+Q}=2-P+O(P^2) .
\]
Moreover $r(e_2+2he_1+h^2)=r^\bullet(e_2+Pe_1+Q)=\nu_0=5$. Division gives $2h=2(e_2-5)-5(e_1-2)+O(\eps h+h^2)$ and $P=2(e_2-5)-5(e_1-2)+O(\eps P+P^2)$. So $h$ and $P$ are $O(\eps)$, and $P-2h$, $Q$ and $h^2$ are $O(\eps^2)$. By Proposition~\ref{prop:algebraic}(a), which holds for $\sigma^\bullet_s$ as well, the next two moments of $\sigma_s$ and of $\sigma_s^\bullet$ are given by the same formulas with $(2h,h^2)$ and with $(P,Q)$. This proves \eqref{eq:twopsi}. For other weights we do not have such an estimate.
```
With it, the last sentence before Section 1.3 (line 125) becomes: `If $A(2)A(-2)=0$, we know this only for $A_*=(2\mp x)^2$ (Section~\ref{s:open}, item~2).` The same remark can go to the sheet, "What remains" (ii). The pointwise bound |Ψ_A−Ψ_A^•|² ≤ C g_A is false already for this weight (fixed small mass τ, h → 0: the left side is of the size h²τ², g_A of the size h^{7/2}). So a general answer needs another idea.

**O2.** Line 178, first sentence: the source assumes p_n→1 and q_n→0 (Corollary 3.4), as the sheet says. One could write "For every A and all J with p_n→1, q_n→0 there is …".

**O3.** Section 10, item 3 (line 1154): the sheet names partial results for m = 2, the paper does not. After `and the eigenvalues enter with the opposite sign` one could add `; for $m=2$ there are partial results of Zlato\v{s} \cite{Zl}`, with
```latex
\bibitem{Zl}
A.~Zlato\v{s}, \emph{Sum rules for Jacobi matrices and divergent Lieb--Thirring sums}, J. Funct. Anal. \textbf{225} (2005), no.~2, 371--382; arXiv:math-ph/0406007.
```

## 5. Literature

**Opened and compared; every quotation, theorem number and statement in the paper agrees:** Nazarov–Peherstorfer–Volberg–Yuditskii (arXiv v3: Section 6.3 with Lemma 6.8 and (47), Lemma 3.1, Corollaries 3.3 and 3.4, Theorem 6.4; the sentence of the printed introduction in a copy of the page proofs), Yuditskii (arXiv, p. 10), Killip–Simon (Theorem 1), Laptev–Naboko–Safronov (preprint, Theorem 1.2), Kupin 2004 (Theorem 0.1), Kupin 2005 (Section 6.2), Denisov–Kupin (Lemma 2.2, Theorem 2.3), Golinskii–Zlatoš (Theorem 3.3), Breuer–Simon–Zeitouni (Theorem 3.5), Gamboa–Nagel–Rouault (both papers), Lukic 2013, Yan 2026, Karlsson–Lindquist–Ringh (Theorems 5.1, 5.2), Byrnes–Georgiou–Lindquist 2001 (preprint), Byrnes–Lindquist–Gusev–Matveev 1995 (preprint: conjecture of Georgiou, fast filtering algorithm, two foliations), Byrnes–Georgiou–Lindquist–Megretski 2006 (not cited in the paper, issue 1), and the companion papers [I], [II], [III].

**Only the abstract:** Georgiou 1999. **Not opened** (bibliographic data checked with Crossref where they are there): Boole, Byrnes–Gusev–Lindquist, Byrnes–Lindquist 2006, Byrnes–Lindquist–McGregor, Georgiou 1987, Denisov, Rakhmanov, Simon 2004, Simon's two volumes (Section 2.8 and Theorem 13.1.7 agree with how the other papers quote them). The volume 46 of [BGeL] is right; Crossref shows 45 by mistake.

I also searched the web for earlier versions of Theorems 1.2, 1.5, 1.6 and of the equivalence (1.10) and found none. (The preprint arXiv:2601.12332, which claims Lukic's condition for all multiplicities, contradicts [Yan26] and [I]; the sheet says that it was withdrawn.)

## 6. Own numerical tests

Programs: `n149_all_AUDIT_paper_2_code/` (30 digits). The minimizer is computed from the equations of Proposition 6.1(b); I checked by quadrature that it has the prescribed moments (error at most 2e-24), so by Lemma 3.1 it is the minimizer.

1. *Step sum rule (2.9)*, Λ_A from the Jost function and the eigenvalues, 4 matrices per weight, most of them with eigenvalues outside [−2,2]: error at most 5e-20 for x², (2−x)²; 1e-18 for (4−x²)²; 5e-11 for (x−1)⁴ (quadrature); 4e-18 for (2−x)⁴.
2. *Proposition 4.5*, random (s,u), D/(|u−Ψ|²+g(s')) at least / (D−g(s))/|u−Ψ|² at most: x² 0.51 / 2.0 (60 tests); (2−x)² 0.24 / 5.7 (40 tests, 37 point masses); (4−x²)² 0.85 / 4.3 (16 tests, 18 point masses); (x−1)⁴ 0.26 / 5.1 (24 tests); (2−x)⁴ 0.51 / 17.6 (11 tests; in one more my solver did not converge). D was never negative.
3. *Theorem 1.3*, defect divided by |s−s⁰| for |s−s⁰| = 1e-2, …, 1e-5, 4 directions per weight: it tends to 0 like |s−s⁰| for x², like |s−s⁰|^{1/2} for (x−1)⁴ (0.37, 0.12, 0.039, 0.012), like |s−s⁰|^{1/3} in the worst directions for (2−x)² and (4−x²)² (0.24, 0.13, 0.062, 0.030), and like |s−s⁰|^{1/5} for (2−x)⁴. So the error term o(|s−s⁰|) of Theorem 1.3 is the right form; O(|s−s⁰|²) would be false for all of these weights except x².
4. *Cost of one step on waves at the zeros of A*, amplitude a = 0.08, …, 0.01: D/a⁴ = 0.226 for x², 1.25 for (2−x)² (both signs), 20.1–21.1 for (4−x²)²; D/a⁶ = 2.62 for (2−x)⁴ (both signs). For (x−1)⁴ the pure wave has D/a⁴ = 0.59–0.60, and the wave with the quadratic correction of [II] has D/a⁶ = 0.030–0.033; with the wrong sign of the correction D/a⁴ = 2.4. This is an independent agreement of Theorem 1.2 with [I], [II] and with the exponents of Theorem 1.5.
5. *Proposition 6.3:* errors at most 0.35 R³.
6. *Theorem 1.4* for (2−x)², own solver for the problem on [−2,2]: D^• ≤ 5.3 |u−Ψ^•|² in 51 tests (in 9 more my solver did not converge), D^• < 0 in 13 of them; |Ψ−Ψ^•| ≤ 18 |s−s⁰|² (see O1).

The two programs in `paper/szego-all-weights/code/` reproduce the printed outputs.

## 7. Sheet, target folder, formal points

- Sheet N149: header, comparison with the source, Theorems 19–21, outlines, credits, "What remains" agree with the paper, apart from issue 1 (fix 1e). The quotation of Kupin ("presently appears to be out of reach") is right.
- `AUDIT.md`, `STATUS.md`: the places written by the integrator (Lemma 6.4, Corollary 6.5, last sentence of (F1), Lemma 8.1(b), uniform convergence in Lemma 8.3(iii), Step 2 of Lemma 9.1, reduction of Theorem 1.6(a) to (b)) are correct. After the fixes STATUS.md has to say 31 references.
- First page and pdfauthor "Curated by Paata Ivanisvili", acknowledgments sentence, no undefined references, no overfull boxes, 26 pages: in order.
