Curated by Paata Ivanisvili

# Paper audit 1: "Boundary unique continuation in Lipschitz domains of revolution" (N100)

Audited file: `paper/lin-conjecture-revolution/main.tex`, version 1, md5 1af47c3f1c448adf4fc3ef41ef5cfbef (checked on my checkout; three pdflatex runs give 8 pages without warnings, undefined references or bad boxes).
Auditor: first of two independent paper auditors. Not read: any audit, blind reconstruction, AUDIT.md, or the other auditor's report.
Finished: 29 December 2026, 17:16 PT.

## Verdict: ACCEPT WITH FIXES

Fatal 0, major 0, minor 3, cosmetic 8. Theorem 1 and Theorem 2 are correct as stated, and the proofs are complete. I derived every step again (Section "Own derivation") and found no gap. The minor points are places where the introduction or the abstract says slightly more than Theorem 1 gives, or where a true statement is used without a reason. No theorem, lemma or formula has to be changed.

## Table: place - what was checked - result

| Place | What was checked | Result |
|---|---|---|
| Abstract | Every sentence against Theorems 1, 2 and the proofs | Correct in substance; link "Omega Lipschitz => G Lipschitz near Gamma" missing (issue 2), "two orthogonal subspaces" (issue 4) |
| 1.1 | Conjecture against LMNN, Section 2.1 (arXiv source) | Verbatim |
| 1.1 | h >= 0: AEK, page 514 (scan of the journal) | Correct ("in this case the answer to the conjecture is positive", from Dahlberg's results) |
| 1.1 | Bourgain-Wolff (AEK p. 513, Tolsa p. 1), Qin-Zhan (arXiv source) | Correct |
| 1.1 | List of known classes against Tolsa, Section 1, Jeznach-Tolsa, Section 1, and the list in Vita, arXiv:2405.04388v4 | Complete and correct; Dini case: AE and KN, as Tolsa writes |
| 1.1 | "nearly flat near almost every point" for all classes, in particular Cai's quasiconvex domains (Definition 1.1 there, and Zhu-Zhuge, Definition 1.1) | True, no reason given (issue 3); own proof below |
| 1.1 | "large constant: open", CJPP and JT, Section 1 | Both say so |
| 1.2 | Definition of a Lipschitz part, Theorem 1, axis, connectedness | Correct; first sentence of 1.2 too strong (issue 1) |
| 1.2 | Example with the set A | Correct; the reason (two orthogonal normals) should be said (issue 5) |
| 1.2 | Theorem 2, case d_1 = 1 | Correct |
| 1.3 | Every sentence; BLRR, Remark 4.3.2 (numbering checked in the arXiv source) | Correct |
| 2.1 | (2.1), distance, d sigma = c rho^{d-2} ds d omega, Borel set | Correct; the set is an F_{sigma delta} |
| 2.2, Lemma 2.1 | Cone conditions of Omega from those of G, domain W, Dahlberg, dominated convergence, regular point | Correct |
| 2.3 | Choice of P_0 (Lindeloef), r_0, (2.2), (2.3), closure of D(r) | Correct |
| 2.4 | mu_k, N_k, equation for h_kj, continuity up to Gamma | Correct |
| 3, Lemma 3.1 | L_k beta (also symbolically), sign, maximum principle on an open set that need not be connected, boundary points on the circle | Correct |
| 4 | Regular points of Omega cap V, (4.1), subharmonic extension, support of mu | Correct |
| 4, Lemma 4.1 | Riesz decomposition, x*, Harnack, differentiation theorem, invariance of the exceptional set, uniformity in kappa | Correct |
| 5, Lemma 5.1 | Ball in Omega cap V, gradient estimate, Harnack, choice of omega | Correct |
| 5, Prop. 5.2 | (5.1) uniform in k, j, n; subsequence; uniform convergence; analyticity; connectedness for d = 3 | Correct |
| 6, Prop. 6.1 | Similarity principle, Egorov, sawtooth domain, continuity up to X, F. and M. Riesz | Correct |
| 6, end of proof | (6.1), w, domain D_X, constant 0, unique continuation | Correct (identities also checked symbolically) |
| 7.1 | Equation, barrier with q = k + l, function u(xi, eta), equation for v | Correct |
| 7.2 | Barrier in lambda, harmonic measure in the plane, Lemma 4.1 in R^{m+2}, equation for v | Correct; basis of the torus (issue 6) |
| References | 9 DOI records (Crossref), titles and authors of the 5 arXiv papers | Correct |

## Issues, with the complete replacement text

**1. (minor, claim too strong) Section 1.2, first sentence.** "We prove the conjecture for domains of revolution." The conjecture for a domain of revolution allows every relatively open U; Theorem 1 needs that U is a union of orbits. Replace by
```latex
We prove the conjecture for domains of revolution in the case that the set $U$ is also invariant under the rotations.
```
and replace the last sentence of Section 1.3 by
```latex
Our proof uses in an essential way that $U$ is a union of orbits. It gives nothing for general Lipschitz domains, and it does not cover sets $U$ that are not invariant, not even if $\Omega$ is a domain of revolution.
```

**2. (minor, missing link) Abstract against Theorem 1.** The abstract (and the conjecture) speak about a Lipschitz domain in R^d that is invariant under rotations. Theorem 1 assumes that the planar set G is Lipschitz near Gamma. That the first implies the second is true but needs an argument, because the direction of the graph of the d-dimensional boundary need not lie in the meridian plane. In Section 1.2 replace the sentence "This is no restriction: ... can be applied to it." by
```latex
This is no restriction. Let $\widetilde\Omega\subset\R^d$ be a Lipschitz domain that is invariant under the rotations about the axis, and let $\widetilde U\subset\partial\widetilde\Omega$ be relatively open and invariant. Then $\widetilde\Omega\setminus\{x'=0\}$ is connected, because $d\ge3$, and it is the domain $\Omega$ that belongs to $G=\{(|x'|,z):(x',z)\in\widetilde\Omega,\ x'\ne0\}$. The set $\Gamma=\{(|x'|,z):(x',z)\in\widetilde U,\ x'\ne0\}$ is a Lipschitz part of $\partial G$. To see this let $x_0=(\rho_1\omega_0,z_1)\in\widetilde U$ with $\rho_1>0$ and $|\omega_0|=1$. There are a unit vector $e$ and an open circular cone $C$ about $e$ such that $x+v\in\widetilde\Omega$ for all $x\in\widetilde\Omega$ near $x_0$ and all small $v\in C$. The reflection $T(x',z)=(2\ip{x'}{\omega_0}\omega_0-x',z)$ maps $\widetilde\Omega$ onto itself and fixes $x_0$. So the same is true for the cone $TC$, and then for every closed circular cone in the open convex cone $(C+TC)\cup\{0\}$. If $e+Te=0$, then $C+TC=\R^d$ and $x_0$ is an interior point of $\widetilde\Omega$, a contradiction. So $e+Te$ is a nonzero vector of $C+TC$ in the plane spanned by $(\omega_0,0)$ and $(0,1)$. In this plane it gives a direction and a planar cone $C'$ about it with $Q+v\in G$ for all $Q\in G$ near $(\rho_1,z_1)$ and all small $v\in C'$. Hence near $(\rho_1,z_1)$ the set $G$ is the set above the graph of a Lipschitz function in this direction. So Theorem~\ref{t:main} can be applied to $\widetilde\Omega\setminus\{x'=0\}$; the points of the axis form a null set of $\partial\widetilde\Omega$.
```

**3. (minor, statement without reason) Section 1.1, "In all these cases the boundary is nearly flat ...".** For C^1 domains, small constants and convex domains this is standard. For the quasiconvex domains of Cai it is true for his definition (the normal at a boundary point does not depend on the scale), but the paper gives neither a proof nor a reference, and the abstract and the claim of novelty rest on it. (If the direction could depend on the scale, the sentence would be false, and the example of Section 1.2 could even belong to the class: there are functions with derivative +1 or -1 almost everywhere whose graphs are at all points and small scales close to lines. For example take the primitive of 2 1_A - 1, where 1_A is the limit of f_{n+1} = f_n + e_n f_n (1-f_n) cos(2 pi N_n x), f_0 = 1/2, e_n -> 0, sum e_n^2 = oo, and N_n grows fast: the increments are almost orthogonal, so sum e_n^2 int f_n^2(1-f_n)^2 < oo and f(1-f) = 0 in the limit; on two adjacent intervals of length h the integrals of f differ by o(h).) Add at the end of the sentence the footnote
```latex
\footnote{For the quasiconvex domains of \cite[Definition~1.1]{Cai} this can be seen as follows. Let $\partial\Omega$ be locally the graph of a Lipschitz function $\varphi$ on $\R^{d-1}$. By the definition there are a constant $C$ and a function $\eps(r)\to0$ $(r\to0)$ with $\varphi(y)\ge\varphi(x)+\ip{\nabla\varphi(x)}{y-x}-C|y-x|\,\eps(C|y-x|)$ for almost every $x$ and all $y$ close to $x$. Let $\varphi$ be differentiable at $x_0$, $p_0=\nabla\varphi(x_0)$, and let $|x-x_0|<r$. For $y=x+r\,(\nabla\varphi(x)-p_0)/|\nabla\varphi(x)-p_0|$ we have $\varphi(y)-\varphi(x)-\ip{p_0}{y-x}=o(r)$. So $|\nabla\varphi(x)-p_0|\le C\,\eps(Cr)+o(1)$ for almost every $x$ with $|x-x_0|<r$. In coordinates over the tangent plane at $x_0$ the boundary is near $x_0$ the graph of a function with a small Lipschitz constant.}
```

**4. (cosmetic) Abstract, last sentence.** "invariant under the rotations in two orthogonal subspaces": the two subspaces must span R^d (otherwise the orbits do not have codimension 2). Replace by
```latex
The same proof works for domains in $\R^{d_1}\times\R^{d_2}$ with $d_1,d_2\ge2$ that are invariant under the rotations of both factors, and for harmonic functions in cylinders $G\times\R^m$ over planar domains $G$ that are periodic in the variables of $\R^m$.
```

**5. (cosmetic) Section 1.2, example.** Gamma is not named, and the text speaks about the planar graph while the conclusion is about Omega in R^d. Replace "Near no point of the graph ... listed above." by
```latex
Let $\Gamma=\{(\rho,\varphi(\rho)):1<\rho<2\}$. In every neighbourhood of a point of $U$ there are two points of $\partial\Omega$ on one meridian at which the unit normals exist and are orthogonal. If $\partial\Omega$ is in this neighbourhood the graph, in the direction of a unit vector $e$, of a function with the Lipschitz constant $L$, then $\ip\nu e^2\ge(1+L^2)^{-1}$ for both normals; so $1=|e|^2\ge2\,(1+L^2)^{-1}$ and $L\ge1$. Hence near $U$ the domain $\Omega$ does not belong to any of the classes listed above.
```
Optional, stronger example, for which the last sentence is immediate and independent of issue 3 (the domain has a dense set of re-entrant edges with the interior angle 3 pi/2, so it satisfies no one-sided flatness condition):
```latex
For example, let $q_1,q_2,\dots$ be a dense sequence of distinct points of $(1,2)$, let $J_i$ be the interval with the centre $q_i$ and the length $2^{-i}\min\{1,|q_i-q_1|,\dots,|q_i-q_{i-1}|\}$, and let $\varphi$ be the Lipschitz function on $[1,2]$ with $\varphi(1)=1$ and with $\varphi'(\rho)=\operatorname{sign}(q_i-\rho)$ if $i$ is the largest index with $\rho\in J_i$, and $\varphi'(\rho)=1$ if there is no such index. (Almost every $\rho$ lies in finitely many of the $J_i$, because $\sum|J_i|<\infty$.) If $i>j$ and $J_i$ meets $(q_j-r,q_j+r)$, then $|q_i-q_j|\le2r$ and $|J_i|\le2^{1-i}r$. So these $J_i$ have the total length $o(r)$ for $r\to0$, and at every $q_j$ the function $\varphi$ has the left derivative $1$ and the right derivative $-1$. Let $G=\{(\rho,z):1<\rho<2,\ \varphi(\rho)<z<3\}$ and $\Gamma=\{(\rho,\varphi(\rho)):1<\rho<2\}$.
```

**6. (cosmetic) Section 7.2, basis of L^2(R^m/Lambda).** If n runs through all nonzero vectors of the dual lattice, every function occurs twice (n and -n). Replace "where $n\ne0$ belongs to the dual lattice" by
```latex
where $n$ runs through a set that contains exactly one of the vectors $n$, $-n$ for every $n\ne0$ of the dual lattice; the norm belongs to the invariant probability measure
```

**7. (cosmetic) Section 5.** The abstract calls the analyticity of the boundary values of the gradient on almost every orbit the main step, but the body states only Proposition 5.2. Add after its proof
```latex
\begin{remark}\label{r:analytic}
The set $E$ was used only at the end of the proof. So the first part of the proof holds near every point of $\Gamma$ and gives the statement that was announced in the introduction. For almost every $P\in\Gamma$ the nontangential limit of $\nabla h$ exists at $[P,\omega]$ for almost every $\omega$, and it is a multiple of the normal vector, which lies in the plane of $(\omega,0)$ and $(0,1)$. By \eqref{e:alpha} its components in these two directions are $\operatorname{Re}\alpha(\omega)$ and $-\operatorname{Im}\alpha(\omega)$. So for almost every $P$ the boundary values of $\nabla h$ on the orbit of $P$ agree almost everywhere with a real-analytic function.
\end{remark}
```

**8. (cosmetic) Section 1.1, h >= 0.** AEK deduce this case from Dahlberg's theorems. Replace "it is true if $h\ge0$ \cite{AEK}" by
```latex
it is true if $h\ge0$, by Dahlberg's results on harmonic measure \cite{Dah}; see \cite[Section~1]{AEK}
```

**9. (cosmetic) Theorem 2(b).** "Lipschitz part" was defined only for G in the half-plane H. Add after "a Lipschitz part of its boundary" in (b): `(defined as above, with $\partial G$ in place of $\partial G\cap H$)`; and write "a lattice of rank $m$".

**10. (cosmetic) Section 7.1, "Section 4 and Lemma 5.1 need no change".** Two small changes are needed. Replace by
```latex
Section~\ref{s:slope} and Lemma~\ref{l:akj} remain true with $N'_kN''_l$ in place of $N_k$, $q$ in place of $k$ and $f_r-if_\rho$ in place of $a_{kj}$; the derivatives of $h$ are now taken in the directions $(\omega',0)$ and $(0,\omega'')$.
```

**11. (cosmetic) Section 7.2.** Lemma 5.1 is not mentioned. Add after "note that $m+2\ge3$": `Lemma~\ref{l:akj} holds for $f_{x_1}-if_{x_2}$ with the factor $e^{-c_0\lambda}$, with the same proof.`

## Own derivation of the decisive steps

**(D1) Decay up to the boundary (Lemma 3.1).** h_kj solves L_k f = 0 with zero order coefficient -mu_k/rho^2 <= -4k^2/(9 rho_0^2) on |P-P_0| < 4r_0. For beta = exp(ck(|P-P_0|^2 - 16 r_0^2)) one has L_k beta/beta = 4ck + 4c^2k^2|P-P_0|^2 + 2ck(d-2)(rho-rho_0)/rho - mu_k/rho^2. The first three terms are at most k^2(2dc + 64c^2r_0^2) for k >= 1, because |rho-rho_0| <= rho. So L_k beta <= 0 for small c = c(d, rho_0, r_0), uniformly in k. The set D(4r_0) is open and bounded, and its closure lies in G and Gamma. On its boundary either h_kj = 0 (on Gamma) or |P-P_0| = 4r_0, where beta = 1 and |h_kj| <= M. The weak maximum principle for operators with nonpositive zero order term holds on every bounded open set (apply it on each component; the boundary of a component is contained in the boundary of the set). This gives |h_kj| <= M beta, and beta <= exp(-12ckr_0^2) on D(2r_0). Correct.

**(D2) Finite slope at almost every boundary point (Lemma 4.1).** Theta extended by 0 is continuous and subharmonic, mu = Laplacian of Theta >= 0 lives on U. In B = B(x,R), R = 2(kappa+1)r: Theta = g - G_B mu with g harmonic, g >= Theta >= 0. At a point x* outside of the closure of Omega with distance >= cr from it, |x-x*| < r, we have Theta = 0, so g(x*) = G_B mu(x*) <= C r^{2-d} mu(B) (d >= 3; mu lives at distance >= cr from x*). Harnack's inequality in the concentric ball of half the radius, which contains y and x*, gives Theta(y) <= g(y) <= C r^{2-d} mu(B). Divide by r: Theta(y)/r <= C mu(B)/r^{d-1} <= C' mu(B)/sigma(U cap B). When y tends to x, R tends to 0, and the last quotient has a finite limit for sigma-almost every x (Mattila, Theorem 2.12(1), with sigma restricted to U as the second measure). The exceptional set does not depend on kappa. Correct. Only an upper bound for sigma(U cap B) is used.

**(D3) Analyticity on the orbit (Proposition 5.2).** For P outside of Z and Q_n -> P nontangentially, theta(Q_n)/delta(Q_n) is bounded, so |a_kj(Q_n)| <= C_P N_k^{1/2} e^{-c_0k} for all k, j and large n. The series of a(Q_n,.) is dominated by C_P sum N_k^2 e^{-c_0k}. So, along a subsequence, a(Q_n,.) converges uniformly to alpha = sum alpha_kj Y_kj, and |alpha_kj| <= C_P N_k^{1/2}e^{-c_0k}. The solid harmonics |xi|^k Y_kj are bounded by N_k^{1/2} e^{c_0k/2} on |xi| <= e^{c_0/2}; so sum alpha_kj |xi|^k Y_kj is harmonic in a neighbourhood of the unit sphere, hence alpha is real-analytic. At omega in E_P the sequence [Q_n,omega] is nontangential (distance to the boundary is delta(Q_n), distance to [P,omega] is |Q_n-P|), so alpha(omega) = 0. Zero on a set of positive measure of the connected analytic manifold S^{d-2} (a circle for d = 3) gives alpha = 0. The limit is zero for a subsequence of every sequence, so it is zero. Correct. The uniform bound replaces any interchange of the limit with the sum over k.

**(D4) The planar problem (Proposition 6.1).** With A = (dbar w)/w on {w != 0} and 0 elsewhere, |A| <= C, and dbar w = Aw everywhere, because dbar w = 0 where w = 0. S = (1/(pi zeta)) * (A 1_D) is bounded and continuous (D bounded), dbar S = A, S in W^{1,2}_loc. Since w is C^1, the product rule gives dbar(w e^{-S}) = 0, so F = w e^{-S} is holomorphic and has the same nontangential zeros. Sawtooth domain: for L_1 > L the function phi_X(s) = min over P in X of (phi(s_P) + L_1|s-s_P|) is >= phi with equality exactly over X (compactness of X, L_1 > L); the domain over it is a Jordan domain with rectifiable boundary; every point Q of its closure lies in the closure of a cone C_P with P in X, and |s_P-s_{P'}| <= 2L_1|s-s_{P'}|/(L_1-L) if Q is near P' in X. So the uniform convergence on X (Egorov; the functions sup{|F(Q)| : Q in C_P, |Q-P| < 1/n} are lower semicontinuous in P) makes F continuous on the closure with F = 0 on X. By F. and M. Riesz a set of positive length on a rectifiable Jordan curve has positive harmonic measure, so F = 0 in D_X. Correct. For v = rho^{-k}h: w = v_rho - i v_z satisfies dbar w = (v_rho rho + v_zz)/2 = -(2k+d-2)v_rho/(2 rho), so |dbar w| <= C_k|w| near P_0. The factor rho^{-k} removes the zero order term; this is why the similarity principle can be used without the function itself. Correct.

**(D5) Omega Lipschitz and invariant implies G Lipschitz.** See the text of issue 2: reflect the cone of the graph in the meridian plane and add; e + Te lies in the meridian plane and is not 0.

**(D6) Quasiconvex domains are nearly flat near almost every point.** See the footnote in issue 3. It uses that in Cai's Definition 1.1 the supporting direction at a boundary point is the same for all scales.

## The points of STATUS.md

1. Lemma 4.1: correct (D2). Balls whose radius depends on y cause no problem, because they are centred at x and the limit of the quotient exists for R -> 0.
2. Lemma 3.1: correct for sets that are not connected; the points of the closure of Gamma on the circle have h_kj = 0 and beta = 1 (D1).
3. Proposition 5.2: correct, also for d = 3 (D3).
4. Proposition 6.1: D_X is contained in D and F is continuous up to X (D4).
5. Section 7.2: |f| is subharmonic, its upper limit at the boundary of D(2r_0) is at most M e^{-c_0 lambda} times the boundary function of theta at every boundary point (also at the end points of the arc, where theta >= 0 and f -> 0). Theta(P,y) = theta(P) is harmonic in R^{m+2}, m+2 >= 3, and the exceptional set is invariant under translations. Correct.
6. Credits: correct; issue 8.
"Not in the audited texts": item 1 (general G) correct, only connectedness of G is used globally; item 2 (Section 7) correct; item 3 (example; nearly flat) correct with issues 3 and 5.

## Does the paper answer the question of the source?

No, and it says so. The conjecture in LMNN, Section 2.1, concerns all Lipschitz domains and all relatively open U. The paper proves it if Omega and U are unions of orbits of one of three groups (rotations about a line; rotations in two complementary subspaces; translations of a torus, for periodic h). Not covered by the paper: general Lipschitz domains with a large constant in dimension d >= 3 (called open by Cai-Jeznach-Pacati-Puliatti and Jeznach-Tolsa), a domain of revolution with a set U that is not invariant, and functions in cylinders that are not periodic.

## Novelty and credit

Search on 29 December 2026 (arXiv, Crossref, general search; terms: Lin's conjecture, boundary unique continuation, Lipschitz domain, large constant, rotational symmetry, domain of revolution): no earlier proof for functions that change sign in domains whose boundary is nowhere nearly flat. The newest papers on the subject (Vita, arXiv:2405.04388v4, March 2026; Cai-Jeznach-Pacati-Puliatti and Jeznach-Tolsa, December 2026) call the large constant case open. The tools are classical, and the paper says so. Optional additions: Wang (the example of Bourgain and Wolff in C^{1,alpha} domains, quoted by Tolsa) and Vita (proof for planar chord arc domains).

## Quoted theorems and what was not checked

Mattila, Theorem 2.12(1): text of the book seen, quoted correctly. Pommerenke, Theorem 6.8: not seen in the book, but two articles quote it with exactly this content (f' in H^1, length f(E) = integral of |f'| over E, equivalence of null sets). Dahlberg's theorem is used only for one bounded Lipschitz domain W and only in the form "same null sets". No numerical test was made; none is needed. The LaTeX texts of the fixes were compiled in a copy of the paper (no errors).
