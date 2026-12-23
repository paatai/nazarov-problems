Curated by Paata Ivanisvili

# N091, target `nodal-large-components`: hostile audit A

Role: hostile auditor. Work 00:13 PT to 00:57 PT, 22 December 2026.
Audited: `constructor_A.md`, md5 efbfffb5bbfb4a27d8b4d9835ca02b25. No `blind_*` file was read. Code and output: `code_audit_A/`. Third-party papers were kept outside the repository.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| **T2** = Theorem 2 (plane: E M_R(0)² ≤ CR^{2−2c}, every level, spectral measure in an annulus) | **VALID** |
| **T1** = Theorem 1 (sphere: (E N_R²)^{1/2} ≤ Cn²R^{−1−c}, every level, 1 ≤ R ≤ πn) | **VALID** |
| **C3** = Corollary 3 (a), (b), (c) | **VALID** |
| **P4** = Proposition 4 (dichotomy) and its conditional consequence | **VALID**; elementary |
| Lemmas 3.1, 4.1, 4.2, 5.1–5.4, 6.1, 6.2, 10.1, 10.2, Proposition 7.1, Remark 10.3 | **VALID** |
| Remark 10.4 (fields without a spectral gap) | not proved; keep it out of the sheet (F5) |
| Section 12, Section 14 (novelty, literature, sheet text) | **VALID WITH FIXES** (F1–F6). F1 is important: at a fixed level u ≠ 0 better bounds were known |

**Novelty.** For the nodal set (u = 0), which is what the question asks about: *new as far as I can tell*, for the random plane wave and for spherical harmonics. For u ≠ 0 only the uniformity in u is new.
**Scope.** The first improvement of the length bound for Question 6.2, by a power with a tiny exponent. The order of M_α(n) and every nontrivial lower bound stay open. N091 becomes *partial*.

## 1. The proof, line by line

**Lemma 3.1.** (i) |J_m(t)| ≤ (et/2|m|)^{|m|}, |m| ≥ N−4 ≥ 16(b+1)ℓ, |x| ≤ 5ℓ: ratio 5e/32 < 0.425; ω^α shifts the angular index by ≤ |α|; F⁰ and F−F⁰ are independent, so the covariances add. (ii) Zeros in |z| ≤ 1 against the maximum on |z| = e (Jensen); lines through a unit disc have measure 2π; G(x_L) has variance in [½,1]; the bound log 2(1+S) on {|G| ≤ |u|/2} and a tail e^{−u²/8} elsewhere give uniformity in u. (iii) δ-net: ℓ²δ^{−2}·δ^{21/8}. Correct.
**Lemma 4.1.** Replacing W by W_y multiplies the q-th kernel by e^{i⟨y,ω_1+…+ω_q⟩}. For fixed ω_2,…,ω_q the kernel is a trigonometric polynomial of degree ≤ N in the angle of ω_1, so sup|p|² ≤ (2N+1)·mean|p|². A circle of radius s_1 ≥ a > r meets a disc of radius r in one arc (two antipodal points do not fit into the disc) of angle ≤ πr/a. Constant (r/a)(N+½). Correct, for all q at once.
**Lemma 4.2.** Rectangles of sides 1/α ≤ 1/β lie in discs of radius 1/β < a. Correct.
**Section 5.** (5.1)–(5.7) hold exactly, without rounding losses; (5.4) is used k times, (5.7) only once per step. *Lemma 5.1:* the crossing point has s ∈ [D/4, 3D/4], so it is not an endpoint of σ; "non-overlapping" is contradicted. *Lemma 5.2:* two disjoint members inside σ_i could replace σ_i; hence Helly; a member that contains no endpoint of σ_i lies inside σ_i; at most two arcs of a non-overlapping family contain a given point; 12κ′ ↦ 19κ′ ≤ 57κ. *Lemma 5.3:* 1−cos α ≥ 2α²/π², π√12 < 11; γ/10+γ/4 ≤ γ/2. *Lemma 5.4:* Πa_j < A; (2ξ+ξ²)/(5ξ) ≤ ½. Correct.
**Lemma 6.1.** |∇G_s| ≥ 3η on {G_s = u}, speed ≤ η/3; constants 1, 4, 7 in front of κ². Correct.
**Lemma 6.2.** P(Ω_w^c) ≤ C_κℓ²(e^{−30ℓ}+e^{−ℓ/2}); weight ≥ e^{−1} on T_θ; ℓ^{−2}αβ ~ κγ²; (N+1)/(κD) ≤ C/(κγ). X(w) is the observable of F^w at w, which is what Lemma 4.2 needs. Correct.
**Proposition 7.1.** (7.1): points of the middle third at distance 2κD have different nearest lattice points. The strip: along ≤ 3D, across ≤ (C_2+4)κD. The powers: E M̃² ≤ Cκ^{−2}·γ^{−2}·(κγ²)²·[κ+1/(κγ)]·b_{ℓ/2} = Cγ²[κ+1/(κγ)]b_{ℓ/2}, and γ ≥ κ^{−2}. Correct.
**Section 8.** #{v} ≤ Cγ^{2(k−j−1)}; γ^{2(k−j−1)}·κγ²·γ^{2j} = κΓ². The average over the k/2 good scales removes k. C_5 depends on a, b only. Order of choices: A, κ (hence ξ), γ, k. Correct.
**Corollary 3.** (a) covering by C(T/R)² discs; (b) every start point x_v lies on a curve of length ≤ 3A around a member of a maximal family, |S| ≤ M_R(0); (c) Borel–Cantelli, exponent c″−c < 0. Correct.
**Section 10.** *Lemma 10.1:* |K_n−K| ≤ Cρ_1²/n (Laplace integral); interpolation gives ε^{1/2} for 20 derivatives; Powers–Størmer; the embedding W^{6,2} → W^{4,2} has Hilbert–Schmidt norm Cρ_1. *Lemma 10.2:* on every great circle f_n is a trigonometric polynomial of degree n with uncorrelated coefficients. *End:* E[M²1_{Ω^c}] ≤ CR_1^{9/2}n^{−1/80} ≤ Cn^{(9−10)/800}. The walk of (5.3) uses only the triangle inequality. Final exponent c/400. Correct.
**Proposition 4.** Two disjoint separating curves of opposite signs, a nodal curve between them; it meets every great circle through x on both sides, so its diameter is ≥ 2r. For n = 1 (great circles) one finds π_+ ≥ ½, consistent. Correct.

## 2. The points of attack

* **Second moment for long arcs.** It is needed: the direction θ of a bundle depends on the field, so the maximum over ~1/κ directions is replaced by a sum. This loses κ^{−1}; the square of the mean, (κ·total)², gains κ². With first moments nothing would be left.
* **Uniformity in the level.** The level enters only through the length moments and the bound for small |F−u|+|∇F|; both are uniform.
* **Positive correlations.** Not used, nor crossing estimates. Isotropy enters in Step 3 of Proposition 7.1, planarity in Lemma 5.1, F ~ −F only in Proposition 4.
* **Sphere to plane.** Only up to distance n^{1/400} wave lengths; larger components are cut into pieces. No loss except the factor 1/400 in the exponent.
* **Dependence of c.** c = log 2/(2 log Γ), Γ = γ^k, depends on a, b only (absolute for the plane wave); extremely small.
* **Degenerate cases.** (i) cos(⟨x,e_Θ⟩+φ) with random Θ, φ is stationary and isotropic with M_R ~ R, but not Gaussian: the decorrelation (Lemma 4.1) fails. (ii) A spectral measure near ±e_1 violates isotropy. (iii) Large |u|: trivial. The proof breaks where it must.

## 3. Literature

* **Fixed level u ≠ 0 (missing in the report).** S. Muirhead, *A sprinkled decoupling inequality for Gaussian processes and applications*, Electron. J. Probab. 28 (2023), 1–25, arXiv:2302.06309, **Example 3.9**: for the random plane wave and u > 0, P(0 is joined to ∂B(R) in {F ≥ u}) ≤ C_{u,δ}R^{−1/2}(log R)^{2+δ}. S. Muirhead, I. Wigman, Probab. Theory Related Fields 194 (2025), 2099–2172, **Theorem 1.6**: for spherical harmonics of degree ℓ and a fixed level t < 0 the set {T_ℓ ≤ t} has a component of large area with probability ≤ Cℓ^{−1/2}(log ℓ)^{2+δ}; for t > 0 the same bound for components of diameter > ε besides the giant one.
  *Consequence for the plane wave:* the density of components of {F = u} of diameter ≥ R is ≤ C_{u,ε}R^{−3/2+ε}, which is better than Corollary 3 (a). (If a component of {F = u} meets B(0,1) and has diameter ≥ R, then on {|∇F| ≤ T on B(0,2)} a set of area ≥ c(u/T)² of points of B(0,2) is joined to distance R/2−2 in {F ≥ u/2}. Take T ~ (log R)^{1/2}, use Hölder's inequality with the length moments, and note that each such component has length ≥ R.) The constant blows up as u → 0, so the uniform statement and u = 0 are not covered. *On the sphere* Theorem 1.6 concerns macroscopic components; for smaller scales insert E M_{R_1}(0) ≤ C_{u,ε}R_1^{1/2+ε} into Section 10 of the report: E N_R ≤ C_{u,ε}n²R^{−1}min(R,n^{1/400})^{−1/2+ε}.
* **u = 0.** S. Muirhead, A. Rivera, H. Vanneuville, Ann. Probab. 51 (2023), Conjecture 1.11: boundedness of the nodal lines of the plane wave is open; no estimate at u = 0. Muirhead–Wigman (2025) exclude t = 0. V. Beffara, D. Gayet (2017), Theorem 1.3: one-arm probability ≤ (s/t)^η at u = 0 for positively correlated fields with fast decay; this gives a power gain for *those* fields.
* **D. Vernotte, arXiv:2410.01453, Theorem 1.13.** Quoted correctly: q ∈ C³, D_4-symmetric, |q|, |∇q| = O(|x|^{−β}), β > β_0 > 4, no positivity; for every δ there is C_1 with P(all curves of diameter ≥ λ in λR have length > C_1λ^{s_1}) ≥ 1−δ. This is a statement in probability; since C_1 depends on δ without a rate, it gives no power gain for the mean. It is not "stronger than Theorem 2" (F3).
* **Lemma 4.1–4.2.** For one *fixed* observable the variance of averages over a disc of radius β, relative order 1/β, is known: L. Gass, G. Peccati, M. Stecconi, arXiv:2606.07842v3 (Theorem 2.4.1); D. Beliaev, A. Hegde, arXiv:2606.15630 (Theorem 2.1); for Hermite polynomials F. Grotto, arXiv:2606.06489, and references there. I found no version with the linear dependence on the scale ℓ of the observable, which is the point here.
* **M. Aizenman, A. Burchard**, Duke Math. J. 99 (1999), Theorems 1.3 and 5.1 (sparse straight runs imply dimension > 1): credited correctly.
* **Sources of the question.** Question 6.2 and Section 6.3.2 of arXiv:1003.4237 are quoted correctly on the sheet. M. Sodin, *Lectures on random nodal portraits*, Section 1.5, Question 3 asks for the asymptotics of the mean number of components of diameter comparable to R^α in B(R), for general translation-invariant fields.
* *Searches (22 December 2026):* arXiv listings on random plane waves (21), nodal and percolation since 2023 (3), nodal lines since 2023 (3), monochromatic random waves since 2023 (7), Gaussian fields and percolation since 2025 (6), percolation and Gaussian since October 2026 (18), authors Muirhead, Vernotte, Vanneuville; works citing Muirhead–Rivera–Vanneuville (34 records) and Muirhead 2023 (8); three web searches. No bound better than the length bound at u = 0 for the plane wave or for spherical harmonics.

## 4. Match with the question

Question 6.2: "Estimate the mean number of large components of the nodal set whose diameter is much bigger than 1/n. For instance, of those whose diameter is comparable to n^{−α} with 0 < α < 1."
*Answered:* an upper bound n^{1+α−c(1−α)}, better by a power than the length bound n^{1+α}, for all scales at once, for the mean and for the second moment.
*Open:* the order (conjecturally n^{2α+o(1)}), any nontrivial lower bound, an explicit or realistic exponent, absence of unbounded nodal lines. In my simulations of the plane wave E M_R is 20 and 21 for R = 40 and R = 80: M_R seems to stay bounded in the mean, as in critical percolation, so the bound R^{1−c} is far from the truth.

## 5. Required fixes (no theorem or proof is affected)

* **F1 (novelty; Sections 1, 12, 14).** Replace "Theorem 1, Theorem 2, Corollary 3 … NEW" by: "new for u = 0; for a fixed level u ≠ 0 a power gain with an explicit exponent follows from Muirhead (2023, Example 3.9), on the sphere by the comparison of Section 10 (see also Muirhead–Wigman 2025, Theorem 1.6, at macroscopic scale), and only the uniformity in u is new". The sentence "Nothing on an upper bound better than the length bound for the plane wave or for spherical harmonics" is correct only for u = 0.
* **F2 (Section 1, after Corollary 3).** "(a) is the first quantitative information on Question 3" → "(a) improves the length bound in Question 3 for these fields". For positively correlated fields with fast decay Beffara–Gayet (2017) give a power gain.
* **F3 (Sections 12, 14).** "For such fields this is stronger than Theorem 2" and "proves more" → "with probability close to 1 all long nodal lines have superlinear length; no rate for the mean".
* **F4 (Section 12).** Lemma 4.1–4.2: say that the order 1/β for a fixed observable is known, and that the linear dependence on ℓ is new as far as we can tell.
* **F5 (Remark 10.4).** Mark as "not proved": band-limitation is also used for the truncation (Lemma 3.1 (i)) and for the length moments (Lemma 3.1 (ii)).
* **F6 (Section 14, "Planarity" and "Decorrelation").** The parallel arcs lie in a strip of size D × κD, D = γℓ, not in "a box of side γℓ"; "most of the smaller arcs" → "at least γ/2 disjoint pieces of span ℓ of each of them"; "relative variance O(ℓ/β)" → "variance at most C(ℓ/β) times the variance of the observable".
* **F7 (sheet, "Previous results").** The item "Other ensembles" says that Vernotte's result needs positively correlated fields. Theorem 1.13 does not.

## 6. Accepted wording for the sheet

Compiled in a copy of the sheet: 4 pages, no overfull box, no undefined reference.

```latex
\begin{quote}
\textbf{Partial result: a power saving over the length bound} (December 2026).
\begin{itemize}
\item[(1)] There are absolute constants $c>0$ and $C<\infty$ such that for all $n\ge1$, $1\le R\le\pi n$ and all levels $u\in\R$ the number $N_R$ of
components of $\{f_n=u\}$ of diameter at least $R/n$ satisfies $(\E N_R^2)^{1/2}\le Cn^2R^{-1-c}$. In particular
\[
M_\alpha(n)\le C\,n^{1+\alpha-c(1-\alpha)}\qquad(0<\alpha<1).
\]
\item[(2)] Let $F$ be the random plane wave, or any isotropic centred Gaussian field on $\R^2$ with spectral measure in an annulus
$\{a\le|\omega|\le b\}$, $0<a\le b<\infty$, and let $Z=\{F=u\}$. The largest number of pairwise non-overlapping arcs of $Z$ whose endpoints have
distance $R$ and which start in the disc of radius $R$ about $0$ has second moment at most $CR^{2-2c}$, $R\ge1$, with $c>0$ and $C$ depending only on
$a$ and $b$. So the mean number of components of diameter at least $R$ that meet the disc of radius $T\ge R$ is at most $C\,T^2R^{-1-c}$. If $\{F=0\}$ has
an unbounded component (conjecturally it has none), then almost surely, for every $c'<c$, its arcs from a given point to the first point at distance $R$
have length at least $R^{1+c'}$ for all large $R$.
\end{itemize}
The constant $c$ is tiny and not explicit. The length bound is the case $c=0$. The order of $M_\alpha(n)$ (conjecturally $n^{2\alpha+o(1)}$) and every
nontrivial lower bound remain open.
\end{quote}

\noindent\emph{Proof in brief.} Let $b_\ell$ be the second moment of the largest number of disjoint arcs of span $\ell$ (the distance of the endpoints)
that start in a disc of radius $\ell$. Trivially $b_{t\ell}\le Ct^2b_\ell$ for $t\ge1$.
\begin{itemize}
\item \emph{Dichotomy} (after Aizenman and Burchard \cite{AB99}). An arc of span $\Gamma\ell$ contains at least $A\Gamma$ disjoint arcs of span $\ell$, which
gains a factor $A^2$ in the recursion, or at half of the intermediate scales large parts of it are almost straight and consist of almost straight pieces.
\item \emph{Planarity.} Disjoint almost straight arcs of span $D=\gamma\ell$ that pass through the same disc of radius $\kappa D$ are parallel up to an angle
$O(\kappa)$. So they, and at least $\gamma/2$ disjoint pieces of span $\ell$ of each of them, have one direction $\theta$ up to $O(\kappa)$ and lie in a strip of
size $D\times O(\kappa D)$.
\item \emph{Isotropy.} The mean number of almost straight arcs of span $\ell$ with direction $\theta\pm O(\kappa)$ is only $O(\kappa)$ times the total.
\item \emph{Decorrelation.} The average over a region of width $\beta$ of an observable that depends on the field in a disc of radius $\ell$ has variance at
most $C(\ell/\beta)$ times the variance of the observable, with $C$ independent of $\ell$ and $\beta$. Indeed the chaos kernels of the observable are, up
to a small error, trigonometric polynomials of degree $O(\ell)$ in the angle of each frequency, and by Nikolskii's inequality little of their mass lies
where $|\omega_1+\dots+\omega_q|\le1/\beta$. For $\gamma\ge\kappa^{-2}$ the count in the strip is therefore close to its mean, and straight bundles gain a
factor $\kappa$.
\item \emph{Conclusion.} $b_{\Gamma\ell}\le\frac12\Gamma^2b_\ell$ up to exponentially small terms, for a fixed large $\Gamma$. This gives (2). For (1) the sphere
is compared with the plane up to the scale $n^{1/400}/n$; larger components are cut into pieces of this size.
\end{itemize}

\noindent\emph{What was known.} For the nodal set ($u=0$) of the random plane wave or of spherical harmonics we found no bound better than the length bound. For a
\emph{fixed} level $u\ne0$ more is known: for the random plane wave a given point is joined to distance $R$ in $\{F\ge|u|\}$ with probability at most
$C_uR^{-1/2}(\ln R)^{2+\delta}$ (Muirhead \cite[Example~3.9]{Mui23}), so that components of diameter at least $R$ have density at most $C_{u,\varepsilon}R^{-3/2+\varepsilon}$;
see also Muirhead--Wigman \cite[Theorem~1.6]{MW25} for spherical harmonics. There only the uniformity in $u$ is new. For fields $q*W$, $W$ white noise, with
a smooth, rapidly decaying and $D_4$-symmetric kernel $q$, also without positive correlations, Vernotte \cite[Theorem~1.13]{Ver24} proves that with probability close to one
\emph{all} long nodal lines have superlinear length; his theorem gives no rate for the mean number, and it does not apply to the random plane wave. For one
fixed observable the order $1/\beta$ in the decorrelation step is known (e.g.\ \cite{GPS26}); the linear dependence on $\ell$ is what is needed here.
```

New references:

```latex
\bibitem{AB99} M.~Aizenman, A.~Burchard, \emph{H\"older regularity and dimension bounds for random curves}, Duke Math.\ J.\ \textbf{99} (1999), no.~3, 419--453;
arXiv:math/9801027.
\bibitem{Mui23} S.~Muirhead, \emph{A sprinkled decoupling inequality for Gaussian processes and applications}, Electron.\ J.\ Probab.\ \textbf{28} (2023), 1--25,
DOI 10.1214/23-EJP994; arXiv:2302.06309.
\bibitem{GPS26} L.~Gass, G.~Peccati, M.~Stecconi, \emph{Scars in random waves and the $\mathrm{FGF}(\frac12)$ universality class}, arXiv:2606.07842v3 (2026).
```

*Not acceptable:* "new for every level"; "the number of large components is n^{2α+o(1)}" without "conjecturally"; any wording that suggests a lower bound or the absence of percolation.

## 7. Files

`code_audit_A/`, output in `.out` files; evidence only, no proof depends on it.
* `check_spectral.py`: Lemma 4.1 by quadrature for q = 1, 2, 3, N ≤ 100, random kernels and kernels concentrated near ± one direction. Largest value of μ_X(B)/[(r/a)(N+½)Var X]: 0.66. For the concentrated kernels the ratio stays between 0.1 and 0.35 as N grows: the linear dependence on N cannot be improved.
* `check_decorrelation.py`: 16 plane waves on a box of side 1000; averages of the length of almost straight arcs of span ℓ = 6, 12, 24 with one direction over strips 4β × β. V·β/ℓ stays between 0.62 and 0.99 for all ℓ and β, as Lemma 6.2 says.
* `planewave_arcs.py`: M_R(w) as defined, 14 plane waves. (E M_R²)^{1/2} = 4.9, 9.0, 13.4, 17.9, 20.6, 21.4 for R = 2.5, 5, 10, 20, 40, 80 at u = 0; at u = 0.5 it falls from 6.9 (R = 10) to 0.6 (R = 40).
* `check_deterministic.py`: (5.1), (5.3), (5.4) on 1459 random polygonal arcs (no violation); the piercing argument of Lemma 5.2 on 4000 families of arcs on intervals and circles (no violation, |P| ≤ 2.5ν); Lemma 10.1 (1): |P_n(cos t)−J_0(nt)| ≤ 0.25nt².
