Curated by Paata Ivanisvili

# Hostile audit A2 of `constructor_A2.md` (N223, second part: positive measure, typical translates, the continuous transform)

22 December 2026. Started 09:11 PT; verdicts saved 09:39 PT; final version 09:43 PT.
Audited file: `targets/lattice-lebesgue-general-2/constructor_A2.md`, md5 aef9aa36957c31ab3963e3e90fec1189. Code: `code_audit_A2/`.
I had no earlier part in N223. I did not open any `blind_*_A2` file. Part 1 (`constructor_A.md`) is used as verified; I derived again those steps of its Section 5.1 on which Theorem Y′(a) rests.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Section 1 (all translates and positive measure: false for trivial reasons; reduction by GL₂(ℤ)) | **VALID** |
| **P1** (every bounded measurable W with \|W\| > 0: norm / ln N → ∞ in measure over z) | **VALID** |
| **P2** (thin sections O(δ^γ): typical translates ≥ (1−ε)(C₀²γ/8) ln²N) and its Corollary | **VALID** |
| **Y′** (a) arc, constant 10⁻³; (b) corner, every constant < π⁻² | **VALID** |
| **M** (∫_{[−N,N]ⁿ}\|1̂_W\| ≤ ψ(N), W bounded, open, null boundary, ⊃ (−1,1)ⁿ, every n ≥ 1; for n = 2 sections are long intervals) | **VALID** |
| (3.1): the same W satisfies (N) with C₀² for all N ≥ 1 and all z; (3.2): averaging inequality | **VALID** |
| **J** (a) thin lines in every lattice direction; (b) no model at almost all pairs of scales | **VALID** |
| **S** (Theorem X does not see junk of almost constant density) and the example of quasi-periodic halos | **VALID** |
| Proposed text for the sheet (Section 7) | **VALID WITH FIXES** (F1–F5); my wording is in Section 7 |

No gap in a proof, no wrong theorem. F1 is a real slip in the proposed sheet text: as printed there, the hypothesis of P2 is never satisfied. Status of N223: stays **partial**; the conjecture itself is not touched by M.

## 2. What I checked, line by line

| Place | Result |
|---|---|
| 1.1–1.3 | OK. k/N lies on the segment [0,k] for every real N ≥ 1. The counterexample concerns z = 0 (one translate is enough) |
| (2.1), Lemma 2 | OK. The worst position of b bad columns is at the two ends; the sum over the rest is ≥ 2 ln((M+1)/(b+3)). Checked by brute force for all M ≤ 400 and all b |
| (2.2), (2.4), Riemann sums | OK, for real N. The function ϱ is measurable: {ϱ > c} is a countable union over intervals with rational end points |
| **P1**, (2.3) | OK. Null sections give no points for a.e. z. The columns with 0 < f ≤ δ are counted by their expected number N\|J_δ\|; the short columns over {f > δ} are o(N) in expectation, by dominated convergence. *Order of the choices:* K, η₀, then η, then δ (with \|J_δ\| ≤ η²), then N. η does not depend on δ, and \|G_δ\| ≥ ½\|{f > 0}\|. No circularity |
| **P2** | OK. δ = N^{−1/2}, m = ¼N^{1/2}, b ≤ CN^{1−γ/4}, M ≥ c₁N; ½·γ/4 = γ/8 |
| Corollary to P2 | OK (for γ > 1 use P2 with γ = 1) |
| **Y′(a)** | OK. ξ_±, the bands B(x_i,h_m) and the pairs do not depend on z; V, v and S_v do, but \|V\| ≥ 2^{−j}N/(3Λ) for every z. Only Σ in Step 3 uses the hypothesis on the junk, so its expectation can be taken: E Σ ≤ 3.1 εNL₂ξ₊. Then 4000·3.1·3·(6/5)·(Λ/λ)ε = 44640(Λ/λ)ε ≤ 4.5·10⁴(Λ/λ)ε ≤ ητ²/200. *Pair by pair:* each pair is bad with probability ≤ η/10, so E #bad ≤ (η/10)𝒩, and P(#bad > 𝒩/2) ≤ η/5. No independence of the pairs is used. Constant: τ/64·(log₂N)² = 1.13·10⁻³ ln²N |
| Steps (5.2)–(5.8) of `constructor_A.md`, 5.1 | derived again; OK |
| **Y′(b)** | OK. ‖R‖ ≥ π⁻²\|Σ …\| from σ̂(n) = 1/(2πin), \|σ\| ≤ ½. Points near an axis through q cost O(ln N ln ln N), points at distance ≍ N cost O(ln N), both for every z. 16ε(log₂N)² ≤ 34ε ln²N |
| **M**, (P1)–(P3) | OK, also for t < 2r and t > 1−2r, where one of the two arcs is empty |
| **M**, (1) | OK. c_m(0) = 0, so g_{i,m} has compact support. Σ_m‖g_{i,m}‖_A < ∞ because ρ̂ decays rapidly and derivatives of e(−mθ_i) cost powers of m. A factor e(mM x₁) with a *linear* phase does not change ‖·‖_A. So B_{i+1} depends on θ_i (that is, on M₁,…,M_i), not on M_{i+1}. This is the heart of the proof |
| **M**, (2) | OK. For \|ξ\|_∞ ≤ M/2 and m ≠ 0 the shifted frequency is ≥ M/2 in the sup norm |
| **M**, (3) | OK. \|S_{i+1}\| ≤ (4r+o(1))\|S_i\| by the Riemann–Lebesgue lemma, for the two phases 0 and θ_i(x) |
| **M**, (4) | OK. The new boundary points lie on {M x₁ ∈ ±r+ℤ} or {M x₁ − θ_i(x) ∈ ±r+ℤ}. The second set is null, because M > ‖∂₁θ_i‖_∞ makes M x₁ − θ_i(x) strictly increasing on the lines parallel to e₁ |
| **M**, (5), 3.3 | OK. For ½M_i ≤ N < ½M_{i+1}: ∫ ≤ ‖θ_i‖_A + Σ_{l≥i}2^{−l−1} ≤ B_i+1 ≤ ψ(½M_i) ≤ ψ(N). ∂W is contained in the complement of W ∪ G |
| **M**, sections | OK. E_i¹ = {θ₀(x) ≥ τ_i(x₁)}, τ_i > 0. The section of int E_i¹ at s is open, symmetric, and contains (−a,a) with a = max(\|y\|,1) for each of its points y |
| (3.1) | OK. At least 2N−1 nonempty columns with at least 2N−1 points each; C₀² ln²(2N) |
| (3.2) | OK. e(−z·t)F_z(t) is ℤⁿ-periodic in z; its mean over z is Nⁿ 1̂_W(−Nt) |
| Remark 2 to M | OK (constant 1/π) |
| **J(a)** | OK. At least ½rN\|e\| good lines; the bound "for large N" depends on c, γ, r only |
| **J(b)** | OK. ¼(0.017−0.01) = 0.00175 ≥ 1/600 |
| **S** | OK, even with 6 in place of 1: least model weight 7.11, tail 0.61, boxes that are not clean 0.005, errors 0.29+0.07. The inequality (x−ε)₊(y−η)₊ ≥ xy−εy−ηx is true for all x, y ≥ 0 |
| Example after S | OK. Discrepancy N^{−ε/(4s)}+N^{−ε/4}; the remaining pairs are ≲ ε ln²N |

*Relation of M to (i) of the sheet.* That the continuous transform cannot *prove* the conjecture is not new: by (i) a counterexample could differ from a cube by a null set (the paper says so, version 4, l. 177). New is that the continuous *analogue* is false. In the same way (3.2) concerns the mean over z, hence typical translates, and not the conjecture.

## 3. Numerical controls (`code_audit_A2/`, own programs; no proof uses them)

- `soft_layer_1d`: Theorem M for n = 1 with another bump, r = 1/12, and three steps. ‖θ_{i+1}‖_A ≤ B_{i+1} in all six cases (B = 4.7, 14.6, 41.1); the low part decreases when M_{i+1} grows (0.0027 to 0.00007, 0.19 to 0.05, 0.53 to 0.12 for M_{i+1} up to 16, 512, 16384); \|S_{i+1}\|/\|S_i\| ≤ 0.251 < 4r. For the set {θ₃ = 1} with M = (16, 512, 16384) (1346 intervals) the integral is 10.9, 12.1, 12.8 for N = 2048, 4096, 8192, near ‖θ₂‖_A = 12.55, and only then rises again, to 25.7 for N = 32768.
- `soft_layer_2d`: n = 2, three steps, M = (3, 40, 700). The formula for the sections agrees with the recursion at 200,000 random points; no section is shorter than (−1,1). (3.2), with means over 24 random z (6 for N = 256): 11.5 ≤ 16.5, 15.3 ≤ 23.8, 20.9 ≤ 34.8, 31.6 ≤ 50.5 for N = 32, 64, 128, 256. These N are too small to show the slow growth in M.
- `lemma_S_and_fibres`: δ(R△S) for quasi-periodic and random R of density t: 7.1, 8.5, 14.2 for quadrants and t = 0, 0.1, 0.5; 14.2 for matched edges and all t; in agreement with (1−t)Σ_S+tΣ_{complement}. Lemma 2: no violation. Expected numbers of columns: agreement with N\|G\|.
- `domain_version`: see Section 6.

## 4. Required fixes

- **F1 (sheet text (a), hypothesis of P2).** "the sections that contain no interval of length δ (up to null sets) have measure O(δ^γ)" is never true, because the empty sections have infinite measure. Insert: sections **of positive measure**. (Theorem P2 itself has the condition f(s) > 0.)
- **F2 (sheet text (a), typical version of (x)).** Give the ranges: area ≤ εxh for all 0 < x ≤ s, 0 < h ≤ x²; area ≤ εℓ₁ℓ₂ for all 0 < ℓ₁, ℓ₂ ≤ s. "if the wrong points are replaced by the area" leaves open what replaces the conditions with N and L.
- **F3 (wording, introduction, 3. "What this means", sheet (b)).** "so the continuous Fourier transform cannot prove the conjecture": see the remark at the end of Section 2. Read: *lower bounds for typical translates cannot be derived from the continuous transform through (3.2)*.
- **F4 (credit).** The published versions: F. Nazarov, A. Olevskii, in: 50 Years with Hardy Spaces, Oper. Theory Adv. Appl. 261 (2018), 389–393; S. V. Kislyakov, P. S. Perstneva, J. Fourier Anal. Appl. 27 (2021). (3.1) is the case of long fibres, B. Hanson, arXiv:2003.01561, Theorem 1.3 (opened). (3.2) is the usual unfolding.
- **F5 (language of the sheet).** No "junk"; say "wrong points" as in (x), or "irregular part". "In a counterexample" needs a definition (a sequence N → ∞ with norm o(ln²N)).
- *Trivial:* in the Remark after P1 assume \|J_δ\| > 0.

## 5. Novelty and credit

- **M.** The multiplicative scheme F_n = F_{n−1}+F_{n−1}(1−F_{n−1})cos k_nt is due to Nazarov and Olevskii (text opened; Section 2 and the final Remark: the measure of the spectrum in (−R,R) may grow arbitrarily slowly). Kislyakov (2019; not opened, described in the next paper) and Kislyakov–Perstneva (2021; text opened, introduction and Theorem 1.3) obtain this for a small perturbation of any set of finite positive measure in ℝⁿ. As \|1̂_S\| ≤ \|S\|, slow growth of ∫\|1̂_S\| for *unbounded measurable* sets close to a cube is contained there. This is stated correctly in Section 5 of the file. **New as far as I can tell:** bounded open sets with null boundary that contain a cube, and the comparison with the lattice sums. The change of point of view (Wiener norm instead of spectrum) is small but necessary, since the spectrum of a bounded set is everything.
- Other work on the integrability of 1̂_D (Herz; Lebedev, arXiv:1201.0408, opened) concerns L^p, p > 1. Liflyand's surveys (1995, opened; 2006) compare Lebesgue constants with ∫_{N𝕋ⁿ}\|1̂_W\| for regular sets. It was known that the two can differ: for triangles with an irrational slope the norm of the lattice sum is ∫\|1̂\| plus a term which is of the order ln²N for infinitely many N (Podkorytov; Nazarov and Podkorytov 1995; survey of 2006, §6, Theorems 6.3 and 6.3′, read there). There both quantities have the order ln²N. This should be mentioned next to Theorem M. The papers of Kolountzakis and Papageorgiou (arXiv, three titles) treat other questions.
- **P1, P2, Y′, J.** New as far as I can tell; P1, P2, J are short applications of Hanson's fibre inequality, Y′ is the measure version of (x). **S** is a statement about the method of this project.
- Searches 09:16–09:40 PT: arXiv (25 queries: indicator or characteristic functions with Fourier transform, spectrum, Wiener algebra, L^p; Lebesgue constants; Littlewood problem), the 7 works citing Nazarov–Olevskii, 5 citing Kislyakov–Perstneva and 1 citing Kislyakov (titles; one of the 5 was not shown), Crossref for the references. No statement like M, P1 or P2 was found.

## 6. Optional strengthening of M (auditor's addition; one reader only)

The set W of Theorem M is not connected: numerically it has separate vertical teeth outside of the square. The natural question is whether the continuous analogue fails also for *domains*, for which the lattice constants are always superlogarithmic (item (vi) of the sheet). It does.

> **Theorem M″.** Let n ≥ 2 and let ψ be as in Theorem M. There is a bounded **connected** open set W ⊃ (−1,1)ⁿ with \|∂W\| = 0 and ∫_{[−N,N]ⁿ}\|1̂_W\| ≤ ψ(N) for all large N.

*Proof for n = 2.* Let θ_i, M_i, τ_i be as in 3.2–3.3, W₁ the set constructed there, θ_i*(x₁,x₂) = θ_i(x₂,x₁), W₂ the mirror image of W₁, and W = W₁ ∪ W₂. Put Θ_i = 1−(1−θ_i)(1−θ_i*) = θ_i+θ_i*−θ_iθ_i*.

*Norms.* ‖·‖_A is submultiplicative, so ‖Θ_i‖_A ≤ 2B_i+B_i². With θ_{i+1} = Σ_m g_m e(mMx₁), θ*_{i+1} = Σ_m g*_m e(mMx₂) (g₀ = θ_i, g₀* = θ_i*, M = M_{i+1}), Θ_{i+1}−Θ_i is the sum of G_{m,m'}(x)e(M(mx₁+m'x₂)) over (m,m') ≠ (0,0), where G_{m,0} = g_m−g_mg₀*, G_{0,m'} = g*_{m'}−g₀g*_{m'}, G_{m,m'} = −g_mg*_{m'} otherwise. The norms ‖G_{m,m'}‖_A are summable and do not depend on M. As \|(m,m')\|_∞ ≥ 1, the argument of (2) shows that the integral of the modulus of the transform of Θ_{i+1}−Θ_i over \|ξ\|_∞ ≤ M/2 tends to 0 as M → ∞. In (2) and (5) require this integral to be ≤ 2^{−i−1} and ψ(½M_{i+1}) ≥ (B_{i+1}+1)². Since ‖Θ_i−1_W‖₁ ≤ 2\|S_i\| → 0, we get for ½M_i ≤ N < ½M_{i+1}: ∫_{[−N,N]²}\|1̂_W\| ≤ 2B_i+B_i²+1 = (B_i+1)² ≤ ψ(N). W is open and bounded, and ∂W ⊂ ∂W₁ ∪ ∂W₂ is a null set.

*W is connected.* The nonempty sections of W₁ over x₁ = s are {s}×(−a,a), a ≥ 1. If \|s\| < 1, this segment meets the square (−1,1)². Let \|s₀\| ≥ 1 and let the section over s₀ be nonempty. Then for some i all s near s₀ satisfy η(s) ≥ τ_i(s). Choose such an s₁ with the sign σ of s₀ and \|s₁\| > \|s₀\|, and put y = s₁−σ; so 0 < \|y\| < 1. The numbers M_j are integers, so τ_i has period 1. For y' near y and \|x\| ≤ \|y'+σ\| we have \|y'\| < 1 and
η(x)η(y') = η(x) ≥ η(y'+σ) ≥ τ_i(y'+σ) = τ_i(y').
So the points (x,y') with y' near y and \|x\| ≤ \|y'+σ\| belong to the mirror image of E_i¹. As \|y+σ\| = \|s₁\| > \|s₀\|, the segment [−\|s₀\|,\|s₀\|]×{y} is contained in W₂. It meets the square and, at (s₀,y), the segment {s₀}×(−a,a). Hence every point of W₁, and by symmetry every point of W₂, is joined to the square in W. ∎ For n ≥ 3 use the n sets with teeth in the n coordinate directions (at most n factors in Θ_i; two directions suffice for each connection).

*Test:* for M = (3, 40, 700) all 198,797 sampled teeth outside of the square are met by the horizontal tooth at y = s−σ. On a grid W₁ has 7 components for M = (3, 14), and W₁ ∪ W₂ has one.

So for bounded domains in the plane the ratio of the Lebesgue constant to ln N always tends to ∞, while the integral of \|1̂_W\| over [−N,N]² may grow as slowly as one likes. I do not claim (N) for these domains.

## 7. Wording that I accept for the sheet

```latex
\item[(xii)] \emph{Sets of positive measure and typical translates} ($n=2$). Let $W\subset\R^2$ be bounded and measurable, $|W|>0$, and let $\P$ be the uniform distribution of $z$ in $[0,1)^2$.

(a) $\P\bigl(\|\Z^2\cap(NW+z)\|\le K\ln N\bigr)\to0$ as $N\to\infty$, for every $K$.

(b) Let $W_s=\{x_2:(s,x_2)\in W\}$. Suppose that there are $C\ge1$ and $\gamma\in(0,1]$ such that for $0<\delta\le1$ the set of all $s$ for which $|W_s|>0$, but $|I\setminus W_s|>0$ for every interval $I$ of length $\delta$, has measure at most $C\delta^\gamma$. Then $\P\bigl(\|\Z^2\cap(NW+z)\|\le\frac{C_0^2\gamma}9\ln^2N\bigr)\to0$ with the constant $C_0$ in \eqref{eq:M}. Instead of the vertical sections one may take the sections in any other rational direction. Here $W$ may have no interior points.

(c) Let $p_0$, $r_0$, $Q_0$, $\Omega$ and $g$ be as in (x)(a) or as in (x)(b), but replace the condition on the wrong points by a condition on areas: for every $\varepsilon>0$ there is $s>0$ such that the part of $Q_0\cap(W\triangle\Omega)$ in $\{p_0+(\xi,\eta):\frac x8\le\xi\le8x,\ |\eta-g(\xi)|\le h\}$ has area at most $\varepsilon xh$ for all $0<x\le s$ and $0<h\le x^2$, or, in the case of a corner, the part in $p_0+[-\ell_1,\ell_1]\times[-\ell_2,\ell_2]$ has area at most $\varepsilon\ell_1\ell_2$ for all $0<\ell_1,\ell_2\le s$. Then $\P\bigl(\|\Z^2\cap(NW+z)\|<c\ln^2N\bigr)\to0$ with $c=10^{-3}$ for the arc and with every $c<\pi^{-2}$ for the corner. So $W\triangle\Omega$ may have positive measure in every neighbourhood of $p_0$.

For all $z$ in place of typical $z$ such statements are false: if $[0,k]$ is the segment from $0$ to $k$, then $[0,1]^2\setminus\bigcup_{k\in\Z^2}[0,k]$ has measure $1$ and contains no point of $N^{-1}\Z^2$ for any real $N\ge1$.
\item[(xiii)] \emph{The continuous analogue of the conjecture is false.} Let $\widehat{1_W}(\xi)=\int_We^{-2\pi ix\cdot\xi}\,dx$. For every $n\ge1$ and every function $\psi(N)\to\infty$ there is a bounded open set $W\subset\R^n$ with $W\supset(-1,1)^n$ and $|\partial W|=0$ such that
\[
\int_{[-N,N]^n}|\widehat{1_W}(\xi)|\,d\xi\ \le\ \psi(N)\qquad\text{for all large }N .
\]
For $n=2$ there is such a $W$ that satisfies \eqref{eq:N} with the constant $C_0^2$. For every bounded measurable $W$ the mean of $\|\Z^n\cap(NW+z)\|$ over $z\in[0,1)^n$ is at least $\int_{[-N/2,N/2]^n}|\widehat{1_W}|$; so lower bounds for the means, even of the order $\ln N$ for $n=1$, cannot be derived from this inequality. The boundary layer of $W$ imitates a smooth density at infinitely many scales. The construction is a variant of one by Nazarov and Olevskii \cite{NO18}; see also \cite{Kis19,KP21}. For triangles with an irrational slope the lattice sums are larger than the continuous transform predicts by a term of the order $\ln^2N$ \cite{NP95}; here the two quantities have different orders.
\item[(xiv)] \emph{Thin lines in a counterexample} ($n=2$). Let $W$ be bounded with interior points, and suppose that $\|\Z^2\cap(NW+b_N)\|/\ln^2N\to0$ for some sequence $N\to\infty$ and some $b_N\in\R^2$. Then for all $c,\gamma\in(0,1)$ and all large $N$ in this sequence the following holds for every primitive $e\in\Z^2$ with $|e|\le N^{1-c}$: more than $|e|N^{1-\gamma}$ of the lattice lines parallel to $e$ contain at least one and fewer than $N^{c/2}$ points of $NW+b_N$. (A square of side $N$ meets about $|e|N$ of these lines.)
```

J(b) and Lemma S are statements about the method; one sentence in the outline of (x)(a) is enough: *the localization gives nothing for pairs (a,d) for which the set has an almost constant density in the window; for the quasi-periodic sets in (vii) with F ∈ C¹ it gives only o(ln²N).* If Theorem M″ passes a second reading, replace "bounded open set" in (xiii) by "bounded open set, for n ≥ 2 also a connected one".

References to add: [NO18] F. Nazarov, A. Olevskii, *A function with support of finite measure and "small" spectrum*, in: 50 Years with Hardy Spaces, Oper. Theory Adv. Appl. 261, Birkhäuser, 2018, 389–393; arXiv:1701.09114. [Kis19] S. V. Kislyakov, *A remark on indicator functions with gaps in the spectrum*, J. Math. Sci. 243 (2019), 895–899. [KP21] S. V. Kislyakov, P. S. Perstneva, *Indicator functions with uniformly bounded Fourier sums and large gaps in the spectrum*, J. Fourier Anal. Appl. 27 (2021); arXiv:2006.02561.

Still open (to be kept on the sheet): the conjecture for a given bounded W; the bound c ln²N for typical translates of every bounded measurable W with \|W\| > 0.

## 8. The weakest points, and why they hold

1. *M, (1).* The norm of θ_{i+1} would depend on M_{i+1} for every nonlinear phase. Here the phase M x₁ is linear, and the values of θ_i enter only through the smooth coefficients c_m(θ_i(x)).
2. *M, (4).* Without M > ‖∂₁θ_i‖_∞ the set {M x₁−θ_i(x) ∈ ℤ±r} could have positive measure. With it there is at most a countable set on each line.
3. *P1.* The number of columns over J_δ is not small for fixed δ. It is only small compared with N after δ → 0, and this limit is taken after η and before N. So P1 gives no rate.
4. *Y′(a).* The place v on the arc depends on z and on the pair. The average over all places is estimated first, for fixed z, by a sum over the junk (Step 2), and only then the expectation over z is taken.
5. *S.* The bound is far from critical (6 against 10⁻³), so the numerical constants in the proof do not matter.
