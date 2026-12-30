Curated by Paata Ivanisvili

# N045, paper audit 1: "Reflectionless measures near planes" (version 1.0)

**Verdict: ACCEPT WITH FIXES.** 0 fatal, 1 major, 5 minor, 2 cosmetic.
main.tex read: md5 27d3f4fc45f67134788596640769d00f (commit 10264144f; same file in EX/integration/n045K/stage1). Finished 2026-12-30 11:23 PT. Not opened: n045K_AUDIT_paper_2.md.

All theorems and all proofs are correct. I derived every proof twice, the parts that only the integrator had read first. The major point is not an error in a proof. By the final companion paper on square functions, condition (1.5) of the doubling result (Corollary 1.3) never holds for a nice reflectionless measure if d ≤ 58 or min(s,d−s) ≤ 14. So the corollary is empty there, and the paper does not say it (issue 1). One sentence of the abstract is false as printed (issue 2).

## Statement table

| Statement | Verdict | Remark |
|---|---|---|
| Abstract | VALID WITH FIX | the sentence on doubling needs the growth bound (issue 2) |
| Theorem 1.1(a), (b) | VALID | |
| Theorem 1.2 | VALID | |
| Corollary 1.3 | VALID | empty for d ≤ 58 or min(s,d−s) ≤ 14 (issue 1) |
| Theorem 1.4 | VALID | |
| Theorem 1.5 (all reflectionless measures on planes) | VALID | with Remark 3.3 |
| Theorem 2.1 (Theorem N) | VALID | constants and indices recomputed |
| (2.3), (2.4), Lemmas 2.2 to 2.6, (2.10) | VALID | |
| (3.1), Lemma 3.2, Remark 3.3 | VALID | |
| Lemma 4.1, (4.4) to (4.10), Proposition 4.2, Corollary 4.3 | VALID | |
| Lemma 5.1 | VALID WITH FIX | "after a rotation" needs an invariant metric (issue 6) |
| Lemmas 6.1, 6.3 | VALID | |
| Lemma 6.2 | VALID WITH FIX | two constants C must be C_q; a_j depends on R (issue 3) |
| Proposition 7.1 | VALID | order (7.1) checked constant by constant |
| Lemmas 8.1, 8.2, Proposition 8.3 | VALID | |
| Corollary 9.1 | VALID | energy bound derived again |
| Remarks 10.1 to 10.3, example in Section 1.3 | VALID | also numerically (num1.py) |
| Sentences on what is not proved (Section 1.4) | VALID WITH FIX | issue 1 |

## The three parts that nobody else had read

**Theorem N.** Every inequality holds. In Lemma 2.5 the exponent is −(m−2ε)L + (s−1)L = −(γ−2ε)L. At the end b − i_* + 1 = L_0 + 2, so 2^{ζ(L_0+2)} = √2, and (2.6) holds with 2√2 < 8. The total loss is at most g/8 + g/4, because 4^{a_0}N_φ ≤ 2^{−6}g. The restriction i ≤ −p−3 is what the far pairs in Lemma 2.3(b) need.

**Remark 3.3 and Theorem 1.5.** m_r(z) ≥ c r^{s+1} and e^{z,r}(1/r) = r^{s−1}m_r(z)^{−2}∬_{B(z,1)²}|x−y|^{1−s} ≤ C r^{−s−3}. The iteration makes about 1/(3r) steps, each with the factor 1/2, so the last term tends to 0. I went through every use of Lemma 3.2 in Section 4. It is used for S itself (there Theorem 1.4 suffices) and for S^{z,r} with bounded z and r → 0 (there Remark 3.3 suffices).

**Corollary 9.1.** E ν(B_R)² ≤ R^{2s}. With u(ν) = ∫_{|x|≤1}|x|^{1−s}dν one has u ≤ C Σ 2^{−i}θ_ν(0,2^{−i}), so E u² ≤ C. In (9.2) the factor θ_ν(y,1) cancels the normalization of τ_yν, and G(τ_yν,−y)θ_ν(y,1) = 1_{|y|≤R}u(ν). This gives E e_ν(R) ≤ C R^{2s}, and (t1) follows by Borel–Cantelli.

## The six fixes of the hostile audit

Fixes 1, 2, 3, 4 and 6 are complete. Fix 5 is incomplete: its last sentence, which says what a_j contains, is missing in the paper. This is harmless, and issue 3 adds it.

## Title page and formal points

The author line is exactly "Curated by Paata Ivanisvili", also in the PDF data. The acknowledgment is "The proofs in this paper were generated using Grok Bot using Grok Build." No e-mail address and no other product name. Own compilation: same text, 23 pages, no undefined references, one overfull box of 2 pt.

## Issues, with the complete LaTeX text of every correction

All texts are also in `n045K_AUDIT_paper_1_code/fixes.py`. The program checks that each old text occurs exactly once and applies all of them to a copy. The corrected copy (md5 af7b3c84e6e993f74e3e66ae3a075ec9) compiles in 24 pages without undefined references. Line numbers are those of version 1.0.

### Issue 1 (major; status and scope, no error in a proof)

*Place:* Section 1.1, line 88; after Corollary 1.3, line 136; Section 1.4, line 162.

*What is wrong.* The paper names two conjectures in Section 1.1 and does not say where they are known. The final companion paper SQ (`paper/square-function-riesz-all-odd-kernels`, Theorems 1.2 and 1.8(a)) proves them for all non-integer s with min(s,d−s) ≤ 14 or d ≤ 58. RA and CB say this, but this paper does not. It matters here because of the following fact.

*Fact.* Let ν ≠ 0 be nice and reflectionless, s not an integer, and min(s,d−s) ≤ 14 or d ≤ 58. Then ∫₀¹ D_ν(z,t)² dt/t < ∞ for ν-almost every z. So (1.5) never holds, and Corollary 1.3 is empty for these pairs.

*Proof.* By [JN18, Lemma 7.1] the truncated transforms of 1, normalized at infinity, are bounded on ℝ^d by a constant C(s,d,Λ). The kernel is antisymmetric, so the T(1) theorem gives boundedness on L²(ν), and SQ, Theorem 1.8(a), gives ∫_Q W^{ν|_Q} dν ≤ Cν(Q) for every cube Q.

*The same without the T(1) theorem.* Take a ball B with ν({|dist(x,∂B)| < t}) ≤ Ct for 0 < t < 1, as in the proof of Lemma 5.1. On B the function R_ε(1_Bν) differs from a constant by at most C(1 + log⁺(1/dist(x,∂B))). The constant is bounded, because ∫_B R_ε(1_Bν) dν = 0. So ∫_B |R_ε(1_Bν)|² dν is bounded uniformly in ε. The first inequality in SQ, Theorem 1.8(a), for the finite measure 1_Bν then gives the fact.

Corollary 1.3 thus restricts a possible counterexample only if d ≥ 59 and 14 < s < d−14. The hypothesis of [RA, Theorem 1.4], which gives the random measures of Section 9, can also hold only for these pairs. Theorems 1.1, 1.2, 1.4 and 1.5 are not affected.

Two smaller points in line 88: [CI, Theorem 1] covers 1 < s < 4/3 + η_d, so "For the other s it is open" is not correct as printed. And [PT15] assumes that the transform is bounded on L²(ν).

**(1a) line 88: Section 1.1, state of the two conjectures; range of [CI]; assumption of [PT15].** Replace

```latex
conjectured more, namely that the boundedness is equivalent to a bound for the Wolff energy of $\mu$. The answer to the question of Jaye and Nazarov is known to be no if $d-1<s<d$ \cite{JN13,JN19}, if $1<s\le\frac43$ \cite{CI}, if $s$ is slightly smaller than $d-1$ \cite{BC}, and if $s$ is slightly larger than certain integers \cite{NI}; also for $0<s<1$ \cite{PT15}. For the other $s$ it is open.
```

by

```latex
conjectured more, namely that the boundedness is equivalent to a bound for the Wolff energy of $\mu$. The second conjecture, and with it the first one, is known for $0<s<1$ \cite{MPV05}, for $d-1<s<d$ \cite{JNRT20}, and for all non-integer $s\in(1,d)$ with $\min(s,d-s)\le14$ or $d\le58$ \cite{SQ}. For most of the other pairs $(s,d)$ both are open. These results do not answer the question of Jaye and Nazarov; what they say about it is explained after Corollary~\ref{cor:doubling}. The answer to this question is known to be no if $d-1<s<d$ \cite{JN13,JN19}, if $1<s<\frac43+\eta_d$ with some $\eta_d>0$ \cite{CI}, if $s$ is slightly smaller than $d-1$ \cite{BC}, and if $s$ is slightly larger than certain integers \cite{NI}; also for $0<s<1$ \cite{PT15}, where it is assumed that the $s$-Riesz transform is bounded on $L^2(\nu)$ (for nice reflectionless measures this is always so, see after Corollary~\ref{cor:doubling}). For the other $s$ it is open.
```

**(1b) line 136: after Corollary 1.3, for which pairs (1.5) can hold.** Replace

```latex
are false, see Section~\ref{sec:remarks}. The condition \eqref{eq:recurrent} is natural in the following sense. If the Wolff energy of finite measures cannot be controlled by their $s$-Riesz transform, then there is a random reflectionless measure
```

by

```latex
are false, see Section~\ref{sec:remarks}.

\emph{For which pairs can \eqref{eq:recurrent} hold?} Let $\nu\ne0$ be a nice reflectionless measure. Its truncated $s$-Riesz transforms, suitably normalized at infinity, are uniformly bounded \cite[Lemma~7.1]{JN18}. So the $s$-Riesz transform is bounded on $L^2(\nu)$, by the $T(1)$ theorem of Nazarov, Treil and Volberg \cite{NTV03}. If $\min(s,d-s)\le14$ or $d\le58$, it follows by \cite[Theorems~1.2 and~1.8(a)]{SQ} that the integral in \eqref{eq:recurrent} is finite for $\nu$-almost every $z$. Hence for these pairs no nice reflectionless measure satisfies \eqref{eq:recurrent}, and Corollary~\ref{cor:doubling} is empty. It restricts a possible counterexample to the question of Jaye and Nazarov only if $d\ge59$ and $14<s<d-14$. For Theorems~\ref{thm:planes} and~\ref{thm:light} there is no such restriction.

The condition \eqref{eq:recurrent} is natural in the following sense. If the Wolff energy of finite measures cannot be controlled by their $s$-Riesz transform, which again is possible only if $d\ge59$ and $14<s<d-14$ \cite{SQ}, then there is a random reflectionless measure
```

**(1c) line 162: Section 1.4, what the results say.** Replace

```latex
They restrict a possible counterexample $\nu$. If \eqref{eq:recurrent} holds, then $\nu$ is doubling,
```

by

```latex
They restrict a possible counterexample $\nu$. If \eqref{eq:recurrent} holds, which is possible only if $d\ge59$ and $14<s<d-14$ (Section~\ref{ss:results}), then $\nu$ is doubling,
```

**(1d) line 1027: new reference JNRT20.** Insert before `\bibitem{MPV05} J.~Mateu,`:

```latex
\bibitem{JNRT20} B.~Jaye, F.~Nazarov, M.~C.~Reguera and X.~Tolsa, \emph{The Riesz transform of codimension smaller than one and the Wolff energy}, Mem. Amer. Math. Soc. \textbf{266} (2020), no.~1293; arXiv:1602.02821.
```

**(1e) line 1028: new reference NTV03.** Insert before `\bibitem{Pat76} S.~J.~Patterson,`:

```latex
\bibitem{NTV03} F.~Nazarov, S.~Treil and A.~Volberg, \emph{The $Tb$-theorem on non-homogeneous spaces}, Acta Math. \textbf{190} (2003), no.~2, 151--239.
```

**(1f) line 1035: new reference SQ.** Insert after the entry RA:

```latex
\bibitem{SQ} Curated by Paata Ivanisvili, \emph{Square functions, Riesz transforms and all odd kernels of dimension greater than one}, companion paper, 2026 (\path{paper/square-function-riesz-all-odd-kernels/main.pdf} in the same repository).
```

### Issue 2 (minor): a sentence of the abstract is false as printed

*Place:* line 62.

*What is wrong.* In the abstract "reflectionless" is defined without the growth bound, and the sentence on doubling speaks of "a reflectionless measure". The third example in Remark 10.1 (light double planes between heavy planes) contradicts it. There ∫₀¹ D² dt/t = ∞ at every point, but ν(B(x,2R))/ν(B(x,R/2)) ≥ cR^{s+1−m} for x in a light plane, and R is arbitrary. The new text also contains the range from issue 1.

**(2) line 62: abstract, the sentence on doubling.** Replace

```latex
Hence a reflectionless measure for which the integral of the squared density with respect to $dr/r$ diverges at almost every point is doubling, with a constant that depends only on $s$ and $d$.
```

by

```latex
Hence such a measure is doubling, with a constant that depends only on $s$ and $d$, if the integral of its squared density with respect to $dr/r$ diverges at almost every point; by earlier results this is possible only for $d\ge59$.
```

### Issue 3 (minor): the vectors a_j in Lemma 6.2; Fix 5 of the hostile audit

*Place:* proof of Lemma 6.2, lines 726, 733 and 743.

*What is wrong.* (a) a_j depends on R, and in step (i) R = 2q+4 depends on q. (b) In the bound for a_j the pairs with |x−y| > 1 give ∫_{B_R}(1+|y|)^{−s−1}|v_j| dν_j, and (6.2) bounds this only by CR. So the printed constant C in "+1" and in "+C" has to be C_q. The iteration allows constants Cq^C, so the proof stands. (c) The last sentence of Fix 5 (what a_j contains) is missing.

*Derivation of the formula.* For X = h_jY with Y normal to W_j only normal components count. The normal component of x−y is h_j(v_j(x)−v_j(y)), and that of y is h_jv_j(y)+p_j. So the outer term is h_j²∫Y·b_j dν_j + h_j(∫Y dν_j)·p_j∫_{|y|>R}J dν_j, and the right side is h_jc_j^⊥·∫Y dν_j. Divide by h_j².

**(3a) line 726: Lemma 6.2, the vectors a_j depend on R.** Replace

```latex
and $\supp Y\subset B(0,\frac R2)$ this says, after division by $h_j^2$, that with constant vectors $a_j$
```

by

```latex
and $\supp Y\subset B(0,\frac R2)$, $R\ge1$, this says, after division by $h_j^2$, that with constant vectors $a_j$, which depend on $R$,
```

**(3b) line 733: Lemma 6.2, what a_j contains (Fix 5 of the hostile audit).** Replace

```latex
The last inequality follows from $|J(x-y)-J(y)|\le C|x||y|^{-s-2}$, \eqref{eq:vL2} and the Cauchy--Schwarz inequality; it is the reason for the exponent $s+3$ in \eqref{eq:height}.
```

by

```latex
Here $a_j=h_j^{-1}\bigl(c_j^\perp-p_j\int_{|y|>R}J\,d\nu_j\bigr)$, where $c_j^\perp$ is the component of $c_j$ normal to $W_j$ and $p_j$ is the point of $W_j$ nearest to $0$; indeed, the component of $y$ normal to $W_j$ is $h_jv_j(y)+p_j$. This formula gives no bound for $a_j$ that is uniform in $j$; such a bound will follow from \eqref{eq:veq}. The inequality for $b_j$ follows from $|J(x-y)-J(y)|\le C|x||y|^{-s-2}$, \eqref{eq:vL2} and the Cauchy--Schwarz inequality; it is the reason for the exponent $s+3$ in \eqref{eq:height}.
```

**(3c) line 743: Lemma 6.2(i), constants in the bound for a_j.** Replace

```latex
$|a_j|\le C(\cD(q_0+1)^{1/2}+1)$, and with the inequality before, $|a_j|^2\le C\mathsf a(q_0+3)+C$.
```

by

```latex
for $q\ge q_0$ we get $|a_j|\le C\cD(q_0+1)^{1/2}+C_q$, because by \eqref{eq:vL2} the pairs with $|x-y|>1$ contribute at most $C+C\int_{B_R}(1+|y|)^{-s-1}|v_j|\,d\nu_j\le CR$. With the same $R$ we have, as before, $\cD(q_0+1)\le C\mathsf a(q_0+3)+C_q(1+|a_j|)$. Hence $|a_j|^2\le C\mathsf a(q_0+3)+C_q$.
```

### Issue 4 (minor, credit): earlier results in Section 1.4

*Place:* line 158.

*What is wrong.* The first sentence says that no earlier result on light places is known, but the next sentences name such results. [JN18, Lemma 6.4] (field of the outer masses small at light places) and [RA, Theorem 1.5] are of this kind. Nowhere dense supports are proved in Part II, [JN19, Section 9.2]; [JN18] only announces them. For integers s there is a recent preprint on reflectionless measures close to planes, arXiv:2609.32179, which RA cites. I found no earlier result for non-integer s ∈ (1,d−1) (arXiv search of 30 December 2026).

**(4) line 158: Section 1.4, earlier results.** Replace

```latex
For $1<s<d-1$ we know no earlier result on places at which a reflectionless measure is light, on the behaviour near planes, or on doubling. Jaye and Nazarov proved several general facts on reflectionless measures: weak limits, nowhere dense supports, and bounds at places at which the field of the outer masses is large \cite{JN18}. In \cite{RA} it is shown
```

by

```latex
For non-integer $s\in(1,d-1)$ we know no earlier result on the behaviour of reflectionless measures near planes or on doubling. (For integers $s$ see the preprint of Chen, Liu and Liu \cite{CLL}: a nice reflectionless measure that agrees with a flat measure outside of a ball is flat.) Jaye and Nazarov proved several general facts on reflectionless measures. They studied weak limits, and they showed that the field of the outer masses is small at a point of the support near which the measure is light \cite[Section~8 and Lemma~6.4]{JN18}; for $s\le d-1$ the support is nowhere dense \cite[Section~9.2]{JN19}. In \cite{RA} it is shown
```

**(4b) line 1022: new reference CLL.** Insert before `\bibitem{ENV14} V.~Eiderman,`:

```latex
\bibitem{CLL} L.~Chen, H.~Liu and H.~Liu, \emph{Rigidity of reflectionless Riesz measures and Sobolev estimates for Riesz transforms on Lipschitz graphs}, unrefereed preprint, arXiv:2609.32179 (2026).
```

**(4c) line 1025: reference JN18, which numbers are quoted.** Replace

```latex
no.~2, 599--638; arXiv:1409.8556.
```

by

```latex
no.~2, 599--638; arXiv:1409.8556. (Numbers refer to the arXiv version.)
```

### Issue 5 (minor, credit): tools that are not credited

*Place:* line 160 and the list of new things there.

*What is wrong.* The paper names four ideas from the literature (Caffarelli and Silvestre, Weiss, Patterson, improvement of flatness). Missing are:
- the stress tensor of the small scales, its rank ≥ s−1 and the bound by tr/(s−1): CB, Lemma 2.3 and Section 3. The paper quotes only the inequality;
- the tidal matrix I−(s+1)G of the distant masses: RA, Theorem 1.5, and CB, Lemma 4.2;
- the positive energy of the heights and the fractional Laplace equation in the limit: CB credits this to [UR26] and [JNT18, Section 11];
- the chain of cubes in Lemma 5.1. It is a CP-chain of Furstenberg, and the relation between entropy averages and local dimension is standard (Hochman and Shmerkin). New is its use for the number of scales that are not flat.

**(5) line 160: Section 1.4, credits for the tools.** Replace

```latex
The heights over a plane are treated by the usual scheme of improvement of flatness. New, as far as we can tell, are Theorem~\ref{thm:energy}, the average of the energy identity over its centres with respect to the measure itself, by which an error term without sign disappears, the entropy argument in Section~\ref{sec:flat}, the treatment
```

by

```latex
The heights over a plane are treated by the usual scheme of improvement of flatness. That the component of $K$ normal to a plane gives a positive energy for the heights, and that the limit of the normalized heights solves an equation with a fractional Laplacian, was used for integers $s$ in \cite{UR26,CB}; a similar blow-up is in \cite[Section~11]{JNT18}. The inequality \eqref{eq:posdef}, the stress tensor of the small scales and the bound for its rank are from \cite[Lemma~2.3 and Section~3]{CB}, where all balls of the same radius have comparable masses. The tidal matrix of the distant masses was used in \cite[Theorem~1.5]{RA} and \cite[Lemma~4.2]{CB}. The stationary chain of cubes in Section~\ref{sec:flat} is a CP-chain in the sense of Furstenberg \cite{Fur08}, extended by the masses outside of the cube, and that a local dimension is an average of entropies is well known, see Hochman and Shmerkin \cite[Sections~4 and~7]{HS12}. New, as far as we can tell, are Theorem~\ref{thm:energy}, the average of the energy identity over its centres with respect to the measure itself, by which an error term without sign disappears, the use of the chain of cubes for a bound on the number of scales that are not flat, the treatment
```

**(5b) line 1024: new references Fur08, HS12.** Insert before `\bibitem{JN13} B.~Jaye`:

```latex
\bibitem{Fur08} H.~Furstenberg, \emph{Ergodic fractal measures and dimension conservation}, Ergodic Theory Dynam. Systems \textbf{28} (2008), no.~2, 405--422.
\bibitem{HS12} M.~Hochman and P.~Shmerkin, \emph{Local entropy averages and projections of fractal measures}, Ann. of Math. (2) \textbf{175} (2012), no.~3, 1001--1059; arXiv:0910.1956.
```

**(5c) line 1030: new reference UR26.** Insert before `\bibitem{Wei99} G.~S.~Weiss,`:

```latex
\bibitem{UR26} \emph{Riesz transforms and uniform rectifiability in higher codimension}, unrefereed preprint dated 24 September 2026, released 6 October 2026, DOI 10.83295/x64v-efgw.
```

**(5d) line 1027: new reference JNT18.** Insert before `\bibitem{MPV05} J.~Mateu,`:

```latex
\bibitem{JNT18} B.~Jaye, F.~Nazarov and X.~Tolsa, \emph{The measures with an associated square function operator bounded in $L^2$}, Adv. Math. \textbf{339} (2018), 60--112; arXiv:1612.04754.
```

### Issue 6 (minor): the metric has to be invariant under rotations

*Place:* Section 3.2, line 413; used in the proof of Lemma 5.1, line 674.

*What is wrong.* The proof of Lemma 5.1 says "After a rotation … the inequality fails". The function fl_n is defined with a fixed metric, and it is not invariant under rotations unless the metric is. The gap closes if one chooses an invariant metric.

**(6) line 413: Section 3.2, the metric is invariant under orthogonal maps.** Replace

```latex
is a compact metrizable space; $\sfd$ is a fixed metric on it.
```

by

```latex
is a compact metrizable space; $\sfd$ is a fixed metric on it that is invariant under the orthogonal maps of $\R^d$ (from any metric $\sfd_0$ we get such a metric as the maximum of $\sfd_0(OS,OS')$ over the orthogonal maps $O$).
```

### Issue 7 (cosmetic): source of the example on a half-space

*Place:* Section 1.3, line 155. The statement is correct. It is proved in the companion paper RA, Section 7.4.

**(7) line 155: Section 1.3, source of the example on a half-space.** Replace

```latex
the density $\dist(x,\partial)^{(1+s-k)/2}$ gives a reflectionless measure.
```

by

```latex
the density $\dist(x,\partial)^{(1+s-k)/2}$ gives a reflectionless measure, see \cite[Section~7.4]{RA}.
```

### Issue 8 (cosmetic): display (6.3)

*Place:* line 730. The display is too wide, and its number is printed on a line of its own.

**(8) line 730: display (6.3), the number stands on a line of its own.** Replace

```latex
J(y)v_j(y)\bigr]d\nu_j(y),\qquad|b_j(x)|\le C(|v_j(x)|+|x|)\ \text{ for }|x|\le\tfrac R2 .
\end{split}
```

by

```latex
J(y)v_j(y)\bigr]d\nu_j(y),\\
&|b_j(x)|\le C(|v_j(x)|+|x|)\quad\text{for }|x|\le\tfrac R2 .
\end{split}
```

## Optional improvements

1. `STATUS.md` and `targets/riesz-near-planes/AUDIT.md` ("What stays open"): add that (1.5) can hold only for the open pairs (issue 1). On the sheet N045, after "then $\nu$ is doubling with constants that depend only on $s$ and $d$.", insert: `(This can happen only for \openrange.)`
2. Display (8.4): its number stands on a line of its own; print the two ranges of $i$ on two lines.
3. Remark 3.3: write "We iterate as long as $q+3l\le\frac1r$" in place of "We iterate up to $q\approx\frac1r$".
4. Proof of Corollary 9.1: say that $\nu(\{0\})=0$, because admissible measures have no atoms (used in the bound for $u(\nu)$).

## Sources

*Opened:* JN13, JN18, JN19, PT15, ENV14, JNRT20, JNT18, arXiv:2609.32179, Hochman–Shmerkin, Hochman (all arXiv versions); RA, CB, CI, BC, NI, SQ and the sheets N041, N045, N052 (repository).
*Not opened:* CS07, FKS82, MPV05, Pat76, Wei99 and, of the new references, NTV03, Fur08, UR26. For these I relied on standard knowledge and on how the opened papers quote them. The bibliographic data of all journal references, old and new, agree with Crossref. The page of the DOI of UR26 did not open; its entry is copied from CB.

## Programs

`n045K_AUDIT_paper_1_code/`: `fixes.py`, `fixes.diff`, `num1.py`, `num1.txt` (half-space density and light double planes, Remarks 10.1 and 10.2).

## Step log
**10:41-10:54 PT. Whole text read once; first derivation of all proofs on paper.**
- *Section 2 (Theorem N = 2.1):* (2.3) = positive definiteness of D^2|z|^{3-s}/((3-s)(s-1)), correct; (2.4), Lemma 2.2 (rank t >= s-1 > m-1, invariance along the range of t), Lemma 2.3 (all errors against E_i), Lemma 2.4 (convexity of |T|^2/M, telescoping, 16g), Lemma 2.5 (y1-y3, exponent -(gamma-2eps)L, I_1, I_2), end of the proof (L_0, zeta = 1/(2(L_0+2)), 2^b N <= g, loss g/8 + g/4): every inequality recomputed, correct.
- *Remark 3.3:* e^{z,r}(1/r) <= C r^{s-1}/m_r^2 <= C r^{-s-3}, iteration up to q ~ 1/r, r bounded below trivial: correct. *Theorem 1.5:* every use of Lemma 3.2 in Section 4 checked for S = (lambda,0) and for its rescaled states: correct.
- *Corollary 9.1:* (9.1), (9.2) agree with [RA, Theorem 1.4]; E nu(B_R)^2 <= R^{2s}, E u^2 <= C, the substitution in (9.2), E e_nu(R) <= C R^{2s}, Borel-Cantelli: correct.
- First points for the issue list: Section 1.1 does not say that both conjectures are proved in the project for d <= 58, s <= 14 or d-s <= 14 ([RA] says it); in Lemma 6.2 the vectors a_j depend on R.
Second reading (line by line, with programs) follows.
**until 11:02 PT. Sections 3-10 derived line by line; the six fixes compared with the hostile audit; sources.**
- Lemma 3.2, Section 4 (Lemma 4.1; (4.4)-(4.10); Prop. 4.2, Steps 0-5; Cor. 4.3), Lemma 5.1 (i)-(v), Lemmas 6.1-6.3, Prop. 7.1 (a)-(g) with the order (7.1), proof of Theorem 1.1, Lemmas 8.1, 8.2, Prop. 8.3, Theorem 1.2, Corollary 1.3: all steps correct. One constant in Lemma 6.2(i) is printed as C and has to be C_q (a_j depends on R).
- Six fixes: 1, 2, 3, 4, 6 complete. Fix 5: the last sentence (what a_j contains) is missing.
- Remark 10.1 and Section 1.3 tested numerically: density dist^{(1+s-n)/2} (and dist^{(s-n-1)/2}) on a half space has a constant field (closed form and quadrature); the double layers exist, h = 1.119 (m=1, s=1.5), 0.928 (m=1, s=1.9), 1.315 (m=2, s=2.3) for R -> infinity.
- Opened: JN13, JN18, JN19, PT15, ENV14 (arXiv), Hochman-Shmerkin; RA, CB, CI, BC, NI, SQ (repository). Own compilation: same text, 23 pages, no undefined references.
- For the list: abstract (growth bound missing in one sentence), both conjectures are known for d <= 58 etc., nowhere dense supports are in Part II, credits for the chain of cubes (Furstenberg; Hochman-Shmerkin) and for the normal component of the kernel ([UR26], [JNT18], as in CB).
**until 11:23 PT. Second derivation, fixes, final report.** All proofs of Sections 2 to 9 derived a second time from the printed text; new points: issue 1 (scope of Corollary 1.3) and issue 6. Corrections written, applied to a copy and compiled; bibliography checked.
