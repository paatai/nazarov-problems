
## 7. What this means for the question of the sheet

- **The question (N161) is answered: YES.** The function of Theorem 1 is bounded, integrable, can be taken real, and its spectrum has a gap around 0.
- *Still open, not touched here:*
 - the indicator version, and even D*(spec 1_S) < 1 for some 0 < |S| < ∞;
 - whether a *Riesz skeleton* Λ+[−W,W] with full periodizations carries an example (Problem 1 of `paper/density-zero-spectrum`). Our spectrum is built from many arithmetic progressions, not from a Riesz skeleton.
- *Relation to the first pass.* Theorem B of the first pass (no indicators on separated skeletons) is untouched. With Theorem 1 it shows that the indicator case is really harder: general functions with D* = 0 exist. The exclusions of the first pass (Benedicks periodization, supports with periodic gaps, separated Riesz-type spectra for indicators) do not apply to this construction. Its spectrum has no such structure, and its support contains pulses on many different lattices.
- *Where the earlier obstructions broke.* The nonlinear iterations of Nazarov–Olevskii type double the spectrum. The present construction is linear: errors are encoded, never squared. The first-pass note says that exact vanishing "seems to need multiplication by functions of the full current state". Here it comes instead from sampling: the pulses occupy a set of small measure, and only the copies of the error at high frequencies remain.

## 8. Literature

**Read in full for this work.**
- F. Nazarov, A. Olevskii, arXiv:1701.09114 (the source; proof of the Theorem and the Remark).
- P. P. Kargaev, A. L. Volberg, *Three results concerning the support of functions and their Fourier transforms*, Indiana Univ. Math. J. **41** (1992), 1143–1164, DOI 10.1512/iumj.1992.41.41057. Section 2 realizes a small function on (−π,π) as the transform of Σ_n sgn(λ_n)·1_{[n−|λ_n|,n+|λ_n|]} by an implicit function theorem. Section 3 iterates this at the dilated scales N_0⋯N_k and gets |{φ̂ = 0}| = ∞ with a support of finite measure. The idea of killing the transform on windows with sums of short intervals is theirs; our single pulse train is a smooth variant of it.

**Method, credit.** The formula of Lemma 1(i) is the classical spectrum of sampled (pulse-amplitude modulated) signals. It is textbook material in signal theory. The new points are:
1. unit pieces of the error with *different sampling rates in arithmetic progression*, so that the copies have small density at every scale (Lemma 4);
2. the exact in-band identity, from the pre-division by ψ̂(w·);
3. growing cut-offs, so that old transition zones carry no error;
4. a recursion in which all losses are polynomial and all gains are arbitrarily high powers.

**Novelty: NEW AS FAR AS WE CAN TELL.** The question appears only in [NO]. None of its 7 citing works (2017–2024) treats uniform density (checked in the first pass, 2026-12-06). The project's literature sweeps of December 2026 (`catalog/recheck/sweep2_E1.md`, `sweep3_F.md`) found nothing. Web searches on 22 December 2026 for the statement and for multi-rate pulse constructions returned only the source and textbook sampling theory. A Zenodo record of 6 December 2026 on uniform density of translational tilings at level zero is about a different question (already classified in `sweep3_F.md`). I did not search the Russian-language literature beyond the references above.

## 9. Steps an auditor should attack hardest

1. **Lemma 3, Step 1.** The exact identity in the band: ψ̂(wx) ≥ ½ on [−Ω−1,Ω+1], the pre-division, and the m = 0 term.
2. **Lemma 3, Step 4.** Uniformity of the bound (4.5) in the piece k and in *all* m ≠ 0, including the damped copies |m| > M. Here the index M = ⌈AT⌉ enters only through wΛM ≥ T.
3. **θ′ = 1 on supp θ.** Without this, the error in the transition zones of the old cut-offs would never decrease. Check the growing radii v_{s,j}, the disjointness of the supports, and the derivative bound with δ_0 = δ_{j−1}/2.
4. **Section 6.3.** The exponents: 1/w_j ≤ T_j^{16}, N_j ≤ T_j^4, ε_j ≤ T_j^{−40} with r = 130 and T_{j+1} = T_j^6. The constant L contains T_1, and it must be beaten by T_j ≥ T_1^6.
5. **Lemma 4(iii) and Section 6.6.** The density bound must hold for every window position and length. The end stages of a window need Lemma 4(iii). Only finitely many stages have 40/T_s > η.
6. **Section 6.7.** The main term at x_0 is ≥ ½(1−o(1)), and all other terms are o(1) as T_1 → ∞.

## 10. Proposed sheet text (LaTeX, for `problems/N161-*/problem.tex`, section "Our progress")

```latex
\textbf{Answer: yes.} There are $F\in L^1(\R)\cap L^\infty(\R)$, $F\not\equiv0$, real-valued, and a set $S$ of finite measure
such that $F=0$ a.e.\ on $\R\setminus S$ and the spectrum $Q$ of $F$ has uniform density zero:
$\lim_{R\to\infty}\sup_x|Q\cap(x-R,x+R)|/(2R)=0$. One can also arrange $Q\cap(-X,X)=\emptyset$ for some $X>0$.

\emph{Proof in brief.} Start with $F_0\in C_c^\infty$. At stage $j$ the current function has a small error, the part of its
transform outside the allowed set. Split the error in a large band into $N_j$ pieces with transforms in unit intervals and
encode piece $k$ by a sum of pulses of width $w_j$ at the points $2\pi n/\lambda_k$, $|2\pi n/\lambda_k|\le T_j$, with
$\lambda_k=\Lambda_j+T_jk$. The pulses occupy a set of measure at most $3\cdot4^{-j}$. In the band the encoded function
equals the piece up to an error faster than any power of $T_j$; dividing the piece by the transform of the pulse makes the
main term exact. Elsewhere its transform consists of copies of the piece at $i_k+\lambda_km$ and of tails smaller than any
power of $T_j$. For fixed $m$ the copies of all pieces form an arithmetic progression with step $1+T_jm$. So they have
measure at most $40R/T_j+16$ in every window of length $R$, and the copies of all stages together have uniform density zero.
With $T_{j+1}=T_j^6$ all losses are polynomial in $T_j$ and all gains are high powers. The corrections converge in $L^1$ and
$L^\infty$, and the errors tend to $0$. The limit vanishes off a set of measure at most $3$, and its transform vanishes off
the copies.

\emph{Credit.} Killing a transform on windows with sums of short intervals goes back to Kargaev and Volberg \cite{KV}. The
transform of a pulse train is the classical spectrum of a sampled signal. New are the many sampling rates in arithmetic
progression and the recursion.

\noindent\emph{Still open:} the indicator version, and even whether $D^*(\operatorname{spec}1_S)<1$ for some $S$ with
$0<|S|<\infty$; whether a Riesz skeleton carries an example.
```
Bibliography entry `KV` is already on the sheet (P.~P.~Kargaev, A.~L.~Volberg, Indiana Univ.\ Math.\ J.\ \textbf{41} (1992), 1143--1164).
