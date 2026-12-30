Curated by Paata Ivanisvili

# N223 (Lebesgue constants of dilates): bounded sets that are definable in an o-minimal structure. Theorem O with Lemma P: complete text for the hostile check

Compiled 29 December 2026, 23:01 PT from the notes of the literature readers. **Source:** `catalog/recheck/sweep_2026_12_29_older/notes_I.md` (md5 59dc84e25a1689e26025bc112894cd03), lines 9–49, and `report.md` (md5 b1b02e59c75fd362f850c2ab907cafeb), Section 1.18, lines 460–486. The text exists in two versions: the first one in `notes_I.md`, lines 15–33, and the last one in `report.md`, lines 464–480, where the coordinator of the search derived every step again. **The last version is copied here**; of the first version only the remarks are copied that the last one does not have. Every passage with a tag "[file, lines a–b]" is an unchanged copy. Sentences without a tag are by the compiler.

**Credits given in the notes.** Lemma P is the classical argument for curved boundaries (V. A. Yudin; L. Brandolini 1993; E. Liflyand, A. Ramm, A. Zaslavsky 1996); own (29 December 2026): its use in a dichotomy, that is, Theorem O. No text that states the theorem was found.

**Contents.** 1 Statement. 2 Definitions and quoted statements (sheet N223, `paper/lattice-lebesgue`). 3 Lemma P. 4 Proof of the theorem. 5 Remarks of the notes. 6 Appendix: Lemma W (another statement in the same lines of the notes; not part of Theorem O).

## 1. Statement

*[report.md, line 464]*

**Theorem.** Let n ≥ 2 and let W ⊂ ℝⁿ be bounded, with interior points, and definable in *any* o-minimal expansion of the real field. Then one of the following holds. (α) There are c > 0 and N_0 with ‖ℤⁿ∩(NW+b)‖ ≥ cN^{1/2} for all real N ≥ N_0 and all b ∈ ℝⁿ. (β) W agrees with a bounded polyhedron with interior points up to a definable set of dimension ≤ n−1. In both cases W satisfies (N) with a constant that depends only on n.

In the notes the theorem is called Theorem O; there the consequences are stated like this:

*[notes_I.md, line 20]*

In both cases W satisfies (N), and the constant depends only on n. So open item (3) of the paper is settled, and open item (4) (constant c(n) instead of c(W)) is settled for all definable sets. The Łojasiewicz inequality is not needed, so this also gives a shorter and stronger proof of (v) (= Theorem 1.6(2) of the paper).

## 2. Definitions and quoted statements

The norm ‖·‖ and the property (N), as on the sheet:

*[problems/N223-*/problem.tex, lines 85–88]*

```tex
Write $\|A\|=\int_{[0,1)^n}|\sum_{k\in A}e^{2\pi ik\cdot x}|\,dx$ for finite $A\subset\Z^n$, so that $L_N(W)=\|\Z^n\cap NW\|$, and $Q_N=\{0,\dots,N-1\}^n$. Let $B(x,s)$ be the open ball with centre $x$ and radius $s$. We say that a bounded set $W\subset\R^n$ \emph{satisfies} (N) \emph{with the constant} $c>0$ if there is $N_0$ with
\begin{equation}\tag{N}\label{eq:N}
\|\Z^n\cap(NW+b)\|\ \ge\ c\,\ln^nN\qquad\text{for all real }N\ge N_0\text{ and all }b\in\R^n .
\end{equation}
```

Items (iv) and (v) of the sheet, which are used in the proof (proved in `paper/lattice-lebesgue`, version 4: `t:stable` and `t:tame`(1)):

*[problems/N223-*/problem.tex, lines 103–104]*

```tex
\item[(iv)] \emph{Stability.} Let $W_0$ be bounded and satisfy (N) with the constant $c_1$, and let $0<\varepsilon\le1$. Then for large $N$ and all $b$ every finite $R\subset\Z^n$ that differs from $\Z^n\cap(NW_0+b)$ in at most $N^{n-\varepsilon}$ points, added or removed, has $\|R\|\ge c_1(\varepsilon/2n)^n\ln^nN$. Hence in (iii) it is enough that $W$ agrees in $B(q,r_1)$ with a set of the kind considered there up to a set of upper Minkowski dimension less than $n$.
\item[(v)] \emph{Tame sets.} Let $W$ be bounded with interior points. If $W$ is a polyhedron, that is, a finite Boolean combination of half-spaces (not necessarily convex, closed or connected), then $W$ satisfies (N) with a constant $c(n)$; the order $\ln^nN$ is known here, see Section~\ref{sec:prev}. If $W$ is semialgebraic or subanalytic, or, more generally, definable in a polynomially bounded o-minimal expansion of the real field \cite{DM96}, then $W$ satisfies (N).
```

The grid lemma of the paper (`l:grid`) with its proof, since the proof below says that it holds in every o-minimal structure:

*[paper/lattice-lebesgue/main.tex, lines 451–457]*

```tex
\begin{lemma}\label{l:grid}
Let $d\ge1$, and let $(S_t)$ be a definable family of subsets of $[0,1]^d$ without interior points. There is $C$ such that for all $t$, all $0<\eps\le1$ and all $a\in\R^d$ at most $C\eps^{-(d-1)}$ of the closed cubes $a+\eps(k+[0,1]^d)$, $k\in\Z^d$, meet $S_t$.
\end{lemma}

\begin{proof}
We use induction on $d$. For $d=1$ the sets $S_t$ are finite, and their cardinality is bounded. Let $d\ge2$, and let the cube $Q$ meet $S_t$. If $S_t\cap\partial Q=\emptyset$, then $S_t\cap Q$ is open and closed in $S_t$, so the interior of $Q$ contains a connected component of $S_t$. The number of these cubes is bounded. Otherwise $S_t$ meets a face of $Q$. This face is a cube of a grid with mesh $\eps$ in one of the hyperplanes $\{x_j=h\}$ with $h\in a_j+\eps\Z$, $0\le h\le1$; for each $j$ there are at most $\frac1\eps+1$ of them. For fixed $j$ the number of the $h$ for which $S_t\cap\{x_j=h\}$ has relative interior points is finite, and it is bounded, because these sets of numbers $h$ form a definable family. For all other $h$ the induction hypothesis, applied to the family with the parameters $(t,h)$, shows that at most $C\eps^{-(d-2)}$ faces in $\{x_j=h\}$ meet $S_t$. For the exceptional $h$ there are at most $C\eps^{-(d-1)}$ faces that meet $[0,1]^d$. As every face belongs to two cubes, the claim follows.
\end{proof}
```

The standard facts on o-minimal structures that the paper uses for it (they stand there in front of the lemma; the paper fixes a polynomially bounded structure, the facts are quoted from van den Dries, *Tame topology and o-minimal structures*, Chapters 3 and 4):

*[paper/lattice-lebesgue/main.tex, line 449]*

```tex
For the second part of Theorem~\ref{t:tame} we fix a polynomially bounded o-minimal expansion of the real field; ``definable'' refers to it. Semialgebraic sets are definable in the real field, and bounded subanalytic sets in the structure $\R_{\mathrm{an}}$; both structures are polynomially bounded \cite{DM}. Polynomially bounded means that for every definable function $f\colon(0,\infty)\to\R$ there is $M$ with $\abs{f(t)}\le t^M$ for all large $t$. We use the following standard facts \cite[Chapters~3 and~4]{vdD}. A definable set is a finite union of cells on which a given definable function is continuous. In a definable family of sets the number of connected components is bounded. The boundary of an open cell has no interior points. If $S\subset\R^d$, $d\ge2$, is definable and has no interior points, then for every $j\le d$ there are only finitely many $h\in\R$ for which $S\cap\{x_j=h\}$ has interior points relative to the hyperplane $\{x_j=h\}$.
```

e(t) = e^{2πit}. "Definable" always means: definable (with parameters) in the given o-minimal expansion of the real field.

## 3. Lemma P

*[report.md, line 468]*

**Lemma P (one clean curved arc; the classical argument for curved boundaries, in a uniform form).** Let 0 < k_0 ≤ k_1, 0 < r ≤ 1/k_1, and let ω be a modulus of continuity. There are c > 0 and N_0 with the following property. Let V ⊂ ℝ² be bounded, p ∈ ℝ², (τ,ν) an orthonormal basis, g ∈ C²[−4r,4r], g(0) = g′(0) = 0, k_0 ≤ g″ ≤ k_1, g″ with modulus of continuity ω, and suppose that V∩B(p,4r) is, up to points of the graph Γ of g, one of the two sides {p+xτ+ην: η > g(x)}, {η < g(x)} of Γ in the disc. Outside of the disc V is arbitrary. Then ‖ℤ²∩(NV+b)‖ ≥ cN^{1/2} for all real N ≥ N_0 and all b.

*[report.md, lines 470–472]*

*Proof.* (1) *Window.* Let ψ(y) = (φ∗φ)(y/r), φ ≥ 0 smooth, even, positive exactly in the unit disc, ∫φ² = 1. Then supp ψ ⊂ B̄(0,2r), ψ̂ ≥ 0, ∫ψ̂ = ψ(0) = 1. Multiplying the coefficient at k by ψ((k−b)/N−p) is an average of translations with unimodular factors; it does not increase the L¹ norm. (2) *Points on the curve.* NΓ+b contains at most CN lattice points; they contribute at most (CN)^{1/2} to the L² norm. (3) *Main term.* Let D be the side of Γ, G = 1_Dψ(·−p), I(t) = ∫G((x−b)/N)e(x·t)dx, so |I(t)| = N²|Ĝ(−Nt)|. Two integrations by parts in the direction ν give for ξ = ξ_ττ+ξ_νν, |ξ_τ| ≤ σ_0|ξ_ν|, σ_0 = k_0r/4:
 |Ĝ(ξ)| = (2π|ξ_ν|)^{−1}|∫a(x)e(xξ_τ+g(x)ξ_ν)dx|+O(|ξ|^{−2}), a(x) = ψ(xτ+g(x)ν).
The phase has exactly one stationary point x_σ, |x_σ| ≤ r/4, and a(x_σ) ≥ c. For |x−x_σ| ≥ K|ξ_ν|^{−1/2} the derivative of the phase is monotone and at least k_0K|ξ_ν|^{1/2}, so this part of the integral is ≤ C/(K|ξ_ν|^{1/2}); for |x−x_σ| ≤ K|ξ_ν|^{−1/2} the phase is its quadratic Taylor polynomial up to K²ω(K|ξ_ν|^{−1/2}) → 0. Hence |Ĝ(ξ)| ≥ c_2|ξ|^{−3/2} for |ξ| ≥ ρ_0 in this double cone. (4) *Sum and integral.* Let θ be a smooth cut-off, θ = 1 for |t| ≤ 1/4, θ = 0 for |t| ≥ 1/2, and F_1(t) = Σ_kG((k−b)/N)e(k·t). The function θ(F_1−I) is the Fourier transform of x ↦ Σ_kG((k−b)/N)θ^∨(x−k)−∫G((z−b)/N)θ^∨(x−z)dz. By Poisson's formula, and because all derivatives of θ vanish at the points m ∈ ℤ²∖{0}, this is O_A((1+d)^{−A}) at the distance d from the curve NΓ+b, plus O_A(N^{−A}(1+|x−b−Np|/N)^{−A}). So ‖θ(F_1−I)‖_2 ≤ CN^{1/2}. (5) *Conclusion.* Let E = {κ/2 ≤ |t| ≤ κ, |t_τ| ≤ σ_0|t_ν|}, |E| = c_3κ², κ ≤ 1/4, Nκ/2 ≥ ρ_0. Then ∫_E|I| ≥ N²c_2(Nκ)^{−3/2}c_3κ² = c_2c_3κ^{1/2}N^{1/2}, and by the Cauchy–Schwarz inequality the errors in (2) and (4) contribute at most CκN^{1/2}. Take κ small. ∎

## 4. Proof of the theorem

*[report.md, lines 474–480]*

*Proof of the theorem.* **Decomposition.** B = ∂W is definable, dim B ≤ n−1. Take a decomposition of B into finitely many C² cells (it exists in every o-minimal expansion of the real field). Let S_1,…,S_m be the cells of dimension n−1, B′ the union of the others, E = cl B′ ∪ ⋃_i(cl S_i∖S_i). E is closed, definable, dim E ≤ n−2. Every p ∈ B∖E lies in exactly one S_i and has a ball B(p,r) with B(p,r)∩∂W = B(p,r)∩S_i such that B(p,r)∖S_i has two components; each of them misses ∂W, so it lies in int W or in the exterior of W. Call p one-sided if the two components are of different kinds, otherwise two-sided. The type is locally constant on B∖E. The set S of the one-sided points is a definable C² hypersurface with finitely many components.

*Case A: the second fundamental form II of S is not zero at some p ∈ S.* Choose v ∈ T_pS with II(v,v) ≠ 0. A plane close to span(v,ν(p)) is transversal to T_pS and meets it in a direction in which II ≠ 0. Rational planes are dense; take one of them, a lattice basis of it, and complete this to a basis of ℤⁿ. A transformation in GL_n(ℤ) changes neither the norm nor the hypotheses, so the plane is ℝ²×{0}. By continuity there are r, ρ, k_0, k_1, ω such that for |y−p″| ≤ ρ the section W^y = {x ∈ ℝ²: (x,y) ∈ W} satisfies the hypothesis of Lemma P near p′ with these parameters. For N ≥ N_0 there is j ∈ ℤ^{n−2} with |(j−b″)/N−p″| ≤ ρ. Restriction of the frequencies to ℤ²×{j} does not increase the norm, and gives the set ℤ²∩(NW^y+b′), y = (j−b″)/N. Lemma P gives (α).

*Case B: II ≡ 0 on S.* Then the normal is constant on each component of S, so S lies in finitely many hyperplanes H_1,…,H_k. Let O be a component of ℝⁿ∖⋃H_i; it is open and convex. O∖E is connected: for x,y ∈ O∖E almost every segment parallel to [x,y] with end points near x and y misses E, because the projection of E in the direction y−x has dimension ≤ n−2. All points of ∂W in O∖E are two-sided. So the function that is 1 on int W and at the two-sided points with both sides in W, and 0 on the exterior and at the other two-sided points, is locally constant on O∖E, hence constant. So W∩O is O or ∅ up to points of B∪E, and unbounded O give ∅. Let P be the union of the O with value 1: a bounded polyhedron, with interior points because W has some, and W△P ⊂ Z := B∪E∪⋃(H_i∩ball), dim Z ≤ n−1. This is (β).

*(N) in case (β).* By the grid lemma of the paper (Lemma `l:grid`; it uses only uniform finiteness, so it holds in every o-minimal structure) NZ+b contains at most CN^{n−1} lattice points, for all b. So ℤⁿ∩(NW+b) and ℤⁿ∩(NP+b) differ in at most CN^{n−1} ≤ N^{n−1/2} points. P satisfies (N) with a constant c(n) by (v), and W by (iv) with ε = ½. In case (α) (N) is clear. ∎

## 5. Remarks of the notes

*[notes_I.md, line 32]*

**Attack.** (a) Slits and isolated curves (two-sided points) are harmless: they are in Z. (b) n ≥ 3 and only one nonzero principal curvature (cylinders, cones): the known theorem for surfaces with all curvatures nonzero (Liflyand's survey, Theorem 1.3, as quoted in the paper; LRZ 1996) does not cover it, the plane sections do. (c) Dependence on b: only through j, uniform. (d) Test: W = {0<x<1, 0<y<exp(1−1/x)} (definable in R_exp): norms 6.16, 8.57, 11.63, 15.56 for N = 32, 64, 128, 256, compatible with 0.28 N^{1/2}+0.36 ln²N; the triangle of the same size: 5.82, 7.48, 9.30, 11.30 (0.37 ln²N at the end). Program `n223_omin.py`.

*[notes_I.md, line 33]*

**Credit.** Lemma P is the classical argument for curved boundaries (Yudin; Brandolini 1993; Liflyand–Ramm–Zaslavsky 1996); new is only its use in a dichotomy. No text found that states Theorem O.

*[report.md, line 466]*

So the item is settled, and for all definable sets the constant can be taken as c(n) (item (4) in the list of the paper).

*[report.md, line 482]*

**Consequence for the sentence on cusps.** The sheet says that a disc with exponentially thin cusps at all places and scales is settled "under the conditions (C1) and (C2) in (xi), but not for all families of such cusps". For a *fixed* set W with cusps |ξ−x_i| < te^{−1/t} whose lengths tend to 0 there is nothing left: at every distance s > 0 from the circle there are only finitely many cusps, so the boundary contains clean analytic arcs with curvature ≠ 0, and Lemma P gives cN^{1/2} without (C1) and (C2) (inwards or outwards, attached to a disc, a square or any other set with finitely many smooth boundary arcs). What (xi) adds is the uniformity of c and N_0. More generally, for n = 2: if near one boundary point W is, up to a set of upper Minkowski dimension < 2, one side of the graph of a Hölder continuous function that is not affine, then (N) holds, by (iii): the function minus a suitable affine function has a unique maximum or minimum over an interval, in its interior, and this point is exposed for W or for the complement. (Let the graph have a point above a chord, for example. The point of this piece of the graph that is farthest from a centre far below the chord lies above the chord, so it is not an end point, and the tangent of the circle there touches the graph only at this point.) So in a counterexample in the plane every clean boundary arc of this kind is a straight segment.

*[report.md, line 486]*

**What it settles.** The item on definable sets; the sentence on cusps for fixed sets, if the lengths of the cusps tend to 0. (If infinitely many cusps have a length ≥ s_0, there may be no clean arc: they can fill the region under a curve that has only a logarithmic modulus of continuity.) The conjecture for general bounded sets stays open. *Credit:* Lemma P is the classical method for curved boundaries (Yudin; L. Brandolini 1993; E. Liflyand, A. Ramm, A. Zaslavsky 1996); new is the dichotomy. For n ≥ 3 the known theorems on curved boundaries need more than one nonzero principal curvature at a point; plane sections avoid this. No text that states the theorem was found. **Confidence:** high. (Written by one searcher in the second pass, 29 December 2026, about 15:25 PT; I derived every step again; a hostile check by a third reader, 16:51 PT, found no gap in the theorem and asked for two changes in the paragraph on cusps, made here. Not checked by him: the paragraph on the further necessary condition. Test: W = {0 < x < 1, 0 < y < e^{1−1/x}}, N = 32, 64, 128, 256: norms 6.16, 8.57, 11.63, 15.56, against 5.82, 7.48, 9.30, 11.30 for the triangle of the same size.)

## 6. Appendix: Lemma W (not part of Theorem O)

This statement stands in the same lines of the notes. The report says that the hostile reader did not check it. "(xii)(a)", "(xii)(c)", "(xvi)", "(iii)" are items of the sheet N223, and "(F)" is a formula of the sheet. Copied from there: the constant C_0 (inequality of McGehee, Pigno and Smith), formula (F), and the beginning of item (xii).

*[problems/N223-*/problem.tex, lines 181–185]*

```tex
\smallskip\noindent\textbf{1. Tools.} (a) \emph{The inequality of McGehee, Pigno and Smith} \cite{MPS81}. There is an absolute constant $C_0\in(0,1]$ with
\begin{equation}\tag{M}\label{eq:M}
\int_0^1\Bigl|\sum_{j=1}^Ja_je(n_jt)\Bigr|\,dt\ \ge\ C_0\sum_{j=1}^J\frac{|a_j|}j\qquad\text{for integers }n_1<\dots<n_J\text{ and }a_j\in\C .
\end{equation}
```

*[problems/N223-*/problem.tex, lines 346–350]*

```tex
\smallskip\noindent\textbf{14. Proof of (xiv)--(xvi).} \emph{Few short columns.} Let $R\subset\Z^2$ be finite with $M\ge1$ nonempty columns, of which at most $h$ have fewer than $m$ points, $m\ge1$. Then
\begin{equation}\tag{F}\label{eq:F}
\|R\|\ \ge\ C_0^2\,\ln m\ \ln\frac M{h+3} .
\end{equation}
Indeed, we may assume that $h$ is an integer. We apply \eqref{eq:M} in the variable $x_1$ to the columns $R_{(1)},\dots,R_{(M)}$ from left to right and in the reverse order. The mean of the two bounds gives $\|R\|\ge\frac{C_0}2\sum_j\|R_{(j)}\|/\min(j,M+1-j)$. A column with at least $m$ points has $\|R_{(j)}\|\ge C_0\ln m$. The sum of $1/\min(j,M+1-j)$ over all but $h$ indices is smallest if the $h$ indices are at the two ends, and then it is at least $2\ln\frac{M+1}{h+3}$.
```

*[problems/N223-*/problem.tex, lines 132–134]*

```tex
\item[(xii)] \emph{Sets with a boundary of dimension less than $n$.} We say that \emph{typical translates} of a bounded measurable set $V\subset\R^n$ satisfy the bound $f(N)$ if the measure of the set of all $b\in[0,1)^n$ with $\|\Z^n\cap(NV+b)\|<f(N)$ tends to $0$ as $N\to\infty$. Let $n\ge2$, let $W\subset\R^n$ be bounded with $|W|>0$, and let the upper Minkowski dimension of $\partial W$ be less than $n$. (Then $W$ contains a ball.)

(a) \emph{Typical translates decide.} If for some $T\in GL_n(\R)$ and some $c>0$ typical translates of $TW$ satisfy the bound $c\ln^nN$, then $W$ satisfies (N). In particular, if (N) holds for one linear image of $W$, then it holds for all of them; so for these sets the tangent of the arc and the sides of the corner in (x) may have any directions.
```

*[notes_I.md, lines 39–44]*

### PARTIAL (own): a counterexample needs thin sections of EVERY intermediate width (n = 2)
For a bounded measurable V ⊂ R², |V| > 0, let V_u be the vertical section over u and s(V_u) the length of the longest interval contained in V_u up to a null set; suppose |{u: s(V_u) > 0}| > 0.
**Lemma W.** Suppose there is c_0 > 0 such that for all large N there are 0 ≤ α < β ≤ 1 with β−α ≥ c_0 and |{u: |V_u| ≥ N^{−β}, s(V_u) < N^{−α}}| ≤ N^{−c_0}. Then typical translates of V satisfy the bound c ln²N, c = c(c_0) > 0. By (xii)(a): if the upper Minkowski dimension of ∂W is < 2 and some linear image TW has this property, then W satisfies (N).
*Proof.* Replacing α by max(α,c_0/2) and c_0 by c_0/2 we may assume α ≥ c_0. Put θ = α+c_0/4, c = c_0/4, Q_1 = ⌊N^{1−c}⌋, Q_2 = ⌊N^{1−θ}⌋, N_i = N/Q_i. For a uniformly random coset of Q_1Z×Q_2Z and uniformly random b the restricted set is Z²∩(diag(N_1,N_2)V+b') with b' uniform mod 1 (proof of (xii)(a)), so it is enough to treat typical translates of diag(N_1,N_2)V. A column over u has the expected number N_2|V_u| of points, so the expected number of nonempty columns with |V_u| < N^{−β} is ≤ C N_1N_2N^{−β} ≤ C N^{c+θ−β} ≤ CN^{−c_0/2} → 0. The columns with |V_u| ≥ N^{−β}, s(V_u) < N^{−α} have the expected number ≤ CN_1N^{−c_0} + (probability that there are any); typically there are at most N^{c}·N^{−c_0/2}+1 of them, that is at most 1. All other nonempty columns have ≥ N_2N^{−α}−1 ≥ N^{c_0/8} points, and typically there are ≥ c_1N_1 of them. (F) gives C_0² · (c_0/8) ln N · ln(c_1N^{c}/4) ≥ c ln²N. ∎
*What is new against (xii)(c) and (xvi).* (xii)(c) needs few thin sections of all widths below δ; here one free window of widths N^{−β}…N^{−α} is enough, whatever lies below and above. Example (typical translates; all translates if dim_M ∂W < 2): a disc with at most K thin rectangles ("hairs") of width δ_i for every i, δ_{i+1} = δ_i^{100}, at arbitrary places, in arbitrary directions and of arbitrary lengths ≤ 1, also dense in the plane. (For almost every direction all but finitely many hairs form an angle ≥ δ_i^{ε} with it; then a line whose thickest hair has width δ_i has δ_i ≤ s ≤ |section| ≤ CKδ_i^{1−ε}, apart from lines near the corners, of measure ≤ N^{−α/2}; one of the windows [1/200,1/100·50], [1/2,1] contains a free subwindow.) Neither (iii) nor (xii)(c) applies to such sets. In a counterexample, along a sequence of N and in every direction (up to an arbitrary linear change), for every window of length c_0 the lines L with |L∩W| ≥ N^{−β} but without a segment of length N^{−α} in W have measure ≥ N^{−c_0}.
*Where it stops (own).* If the exponent e(u) = −ln|V_u|/ln N has a density bounded below on [0,1], the fibre inequality with the worst order gives ln N · ∫_0^θ ln(θ/(θ−e)) de = θ ln N only, at every scale θ. So one direction and all sublattices together do not reach ln²N for slowly varying width distributions; two directions have to be used at the same time.
