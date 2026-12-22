Curated by Paata Ivanisvili

# Additions to `constructor_A.md` (constructor A, 21–22 December 2026)

`constructor_A.md` (md5 in `MAIN_READY.txt`) is frozen for the audit; this file only adds to it. Notation, numbering of theorems and formulas are those of `constructor_A.md`.
Contents: A. mathematical additions with proofs (A.1 two-sided estimate, A.2 exact identity for finite Wolff energy, A.3 a remark, A.4 complete references for Theorem 5(b)); B. literature search record and credit; C. LaTeX for the six sheets; D. small corrections of wording.

---

# A. Mathematical additions

## A.1. Upper bound; two-sided estimate [proved]

**Proposition A.1.** Let 1<s<d (any pair, s integer or not) and let ν be a finite measure with growth Λ. Then

    sup_{δ>0} ∫∬_{|x-y|>δ,|x-z|>δ} |B_x(y,z)| dν(y)dν(z)dν(x) <= C ∫ W^ν dν,
    sup_{δ>0} ∫ |R^s_δ ν|^2 dν <= C ( ∫ W^ν dν + Λ^2 ν(R^d) ).

So for good (s,d), s not an integer, with constants that depend only on d and s,

    ∫W^νdν + Λ^2ν(R^d)  ≍  sup_{δ>0}∫|R^s_δν|^2dν + Λ^2ν(R^d)  ≍  liminf_{δ->0}∫|R^s_δν|^2dν + Λ^2ν(R^d).

*Proof.* The second estimate follows from the first one and Theorem 2'. The last display follows from it and Theorem 4(a). For the first estimate put θ(y,u)=ν(closed ball B(y,u))/u^s and use (5.2).
*Part p/q in [1/e,e].* Here r<=4p. By Fubini, ∫_{r<=R}r^{1-s}dν(z) = (s-1)∫_0^R u^{-s}ν(r<=u)du + R^{1-s}ν(r<=R) <= C∫_0^{2R}θ(y,u)du, because Rθ(y,R)<=C∫_R^{2R}θ(y,u)du. In the same way ∫_{p>=v}p^{-s-1}dν(x)<=(s+1)∫_v^∞θ(y,w)w^{-2}dw. So this part is at most

    C∫dν(y)∫dν(x) p^{-s-1}∫_0^{8p}θ(y,u)du <= C∫dν(y)∫_0^∞θ(y,u)∫_{u/8}^∞θ(y,w)w^{-2}dw du.

With u=e^a, w=e^b the kernel is e^{a-b}1_{b>=a-log 8}, which is bounded on L^2(R) by Schur's test; so the inner integral is <=C∫_0^∞θ(y,u)^2du/u=CW^ν(y).
*Part p/q not in [1/e,e].* Let θ_j=2^{-js}ν(2^j<=|x-y|<2^{j+1}). The integral of C(pq)^{-s}min(p/q,q/p) over y,z is <=CΣ_{j,k}2^{-|j-k|}θ_jθ_k<=CΣθ_j^2<=CW^ν(x). QED

(The upper bound for ∫|R^s_δν|^2dν is known: Mateu–Prat–Verdera for the method, Eiderman–Nazarov–Volberg 2010, proof of Theorem 4.6. The proof above is short because the kernel B_x is small off the diagonal.)

## A.2. The identity is exact for measures with finite Wolff energy [proved]

**Proposition A.2.** Let 1<s<d, let ν be a finite measure with growth Λ and ∫W^νdν<∞. Then ∭|B_x(y,z)|dν^3<∞, the limit below exists, and

    lim_{δ->0} ∫ |R^s_δ ν|^2 dν = (1/(2(s-1))) ∫∬ B_x(y,z) dν(y)dν(z)dν(x).

If (s,d) is good, then for ν-a.e. x the inner integral is >=0, and it is the limit of Q_{x,δ}(ν), δ->0, which are the sums of squares (5.4).
*Proof.* ∭|B_x|dν^3<∞ by Proposition A.1 and monotone convergence. By 5.2 the difference of the two sides, truncated at δ, is ∭_{E_δ}B_x-2(s-1)∭_{E_δ}K(x-y).K(x-z), E_δ={p>δ,q>δ,r<=δ}. The first integral tends to 0, since 1_{E_δ}->0 a.e. with respect to ν^3 (r>0 a.e.).
The second one is at most C∫δ^sθ(y,δ)∫_{p>δ}p^{-2s}dν(x)dν(y) <= C∫θ(y,δ)∫_δ^∞(δ/w)^sθ(y,w)dw/w dν(y) <= CΛ∫θ(y,δ)dν(y). As W^ν<∞ ν-a.e., θ(y,δ)->0 ν-a.e.; θ<=Λ; so it tends to 0 by dominated convergence. The statement on x follows by Fubini and dominated convergence. QED

So let (s,d) be good and s not an integer, and let ν be a finite measure with growth such that liminf_{δ->0}∫|R^s_δν|^2dν<∞. Then ∫W^νdν<∞ by Theorem 4(a), and lim_{δ->0}∫|R^s_δν|^2dν is equal to (1/(2(s-1)))∫lim_{δ->0}Q_{x,δ}(ν)dν(x), an integral of limits of sums of squares, without error term. For integer s this is false: for surface measure on a sphere the error in Theorem 2' does not tend to 0.

## A.3. Comparison with weighted positivity (remark)

With V=U-U(x), U=|.|^{1-s}*μ, one has μ=c(-Δ)^{(d+1-s)/2}U and ∬B_xdμdμ=2∫|X-x|^{-s-1}[V-(X-x).∇V]dμ(X). So the positivity of the form is an inequality of the type "∫(-Δ)^λV.(V-(X-x).∇V)w dX>=0" with a power weight w.
Inequalities ∫(-Δ)^λu.u.w dX>=0, w the fundamental solution, are Maz'ya's *weighted positivity*; Eilertsen proved that for real λ it holds for 0<λ<=1 and n/2-1<=λ<n/2 and fails for λ in an interval [Λ_n,n/2-Λ_n], Λ_n->1, non-empty for n>=8.
Our condition has the same shape: it holds for min(s,d-s)<=3 and fails in the middle for large d (d>=12). In our case the exact set of exponents is known, namely (G).

## A.4. Theorem 5(b) with complete references: the lower density is positive [proved]

In 8.3 the last step uses [AT15, Theorem 7.1] with p=1, whose proof is only sketched in that paper. The following lemma reduces it to the case p=0, [AT15, Theorem 1.1], which has a full proof there. (If the lower density is positive, the case p=0 is also a theorem of Pajot for μ=H^n|_E and of Badger–Schul, see the introduction of [AT15].)

**Theorem [ENV25, Theorem 2.11, U)]** (N. Edelen, A. Naber, D. Valtorta, *Quantitative Reifenberg theorem for measures*, Math. Z. 310 (2025), no. 3, Paper 45; arXiv:1612.08052v3; quoted with the ordinary β-numbers, which is allowed by Remark 2.2 there).
*Let ν be a non-negative Borel regular measure in the unit ball B_1 of R^d, C a closed set that contains supp ν, and r_z in (0,1] for z in C (an arbitrary function). Suppose ν({z in B_1: ∫_{r_z}^2β_{ν,2}(z,r)^2dr/r>M})<=Γ and ν(closed B(z,r_z/50))<=b(r_z/50)^n for ν-a.e. z in C. Then ν(B_1)<=c(d)(b+M)+Γ.*
(In the source the second condition is written with the lower density of ν with respect to the covering pair (C,r_z); for r_z>0 and finite ν this is the quotient ν(closed B(z,r_z/50))(r_z/50)^{-n}, see the line after (2.11) there.)

**Lemma A.4.** Let p>=0, let μ be a finite Borel measure on R^d, θ(x,r)=μ(B(x,r))r^{-n}. Suppose that for μ-a.e. x: limsup_{r->0}θ(x,r)>0 and ∫_0^1β_{μ,2}(x,r)^2θ(x,r)^pdr/r<∞. Then liminf_{r->0}θ(x,r)>0 for μ-a.e. x. Consequently ∫_0^1β_{μ,2}(x,r)^2dr/r<∞ for μ-a.e. x.

*Proof.* Suppose that the set where liminf_{r->0}θ(x,r)=0 has positive measure. Then there are a_0>0 and a compact set F_0 with μ(F_0)>0 such that on F_0: liminf θ(x,r)=0, limsup θ(x,r)>a_0, and ∫_0^ϱβ_{μ,2}(x,r)^2θ(x,r)^pdr/r->0 uniformly as ϱ->0 (Egorov).
Let c(d) be the constant of the theorem and choose κ in (0,1) with κ<200^{-n}a_0 and 2^{n+1}c(d)κ<100^{-n}a_0/3. Choose r_* in (0,1] such that ∫_0^{r_*}β_{μ,2}(x,r)^2θ(x,r)^pdr/r<=κ^{p+1} for x in F_0. Let x_0 be a point of density of F_0 with respect to μ.
There is r_0 with 200r_0<=r_*, θ(x_0,r_0)>a_0 and μ(F_0∩B(x_0,r_0))>=μ(B(x_0,r_0))/2. Take a compact F_1 ⊂ F_0∩B(x_0,r_0) with μ(F_1)>=a_0r_0^n/3, and put R=100r_0.
Let x in F_1. For 2r_0<=r<=2R, B(x_0,r_0) ⊂ B(x,r), so θ(x,r)>=a_0(r_0/r)^n>=200^{-n}a_0>κ. Let ϱ(x)=sup{r in (0,2R]: θ(x,r)<=κ}. As liminf_{r->0}θ(x,r)=0, ϱ(x)>0; and ϱ(x)<=2r_0=R/50. By left continuity of r->μ(B(x,r)), θ(x,ϱ(x))<=κ. For ϱ(x)<r<=2R, θ(x,r)>κ, hence

    ∫_{ϱ(x)}^{2R}β_{μ,2}(x,r)^2dr/r <= κ^{-p}∫_0^{r_*}β_{μ,2}(x,r)^2θ(x,r)^pdr/r <= κ.

Apply the theorem to ν(F)=R^{-n}μ(F_1∩(x_0+RF)), C=(F_1-x_0)/R (a compact subset of B_1 that contains supp ν), and r_z=25ϱ(x)/R<=1/2 for z=(x-x_0)/R in C. Since β_{ν,2}(z,r)<=β_{μ,2}(x,Rr) (restriction of a measure does not increase β), ∫_{r_z}^2β_{ν,2}(z,r)^2dr/r<=∫_{25ϱ(x)}^{2R}β_{μ,2}(x,r)^2dr/r<=κ for all z in C. So M=κ, Γ=0.
Also r_z/50=ϱ(x)/(2R), and ν(closed B(z,r_z/50))<=R^{-n}μ(closed B(x,ϱ(x)/2))<=R^{-n}μ(B(x,ϱ(x)))<=κ(ϱ(x)/R)^n=2^nκ(r_z/50)^n, so b=2^nκ.
Hence 100^{-n}a_0/3<=R^{-n}μ(F_1)=ν(B_1)<=c(d)(2^nκ+κ)<=2^{n+1}c(d)κ, a contradiction to the choice of κ. The last statement of the lemma follows, because θ(x,r)>=c(x)>0 for 0<r<=1 (θ(x,.) is bounded below on [ϱ,1] for each ϱ>0 when x in supp μ). QED

*Theorem 5(b) again.* μ=H^n|_E satisfies the hypotheses of Lemma A.4 with p=1 (8.3). So its lower density is positive μ-a.e., ∫_0^1β_{μ,2}(x,r)^2dr/r<∞ μ-a.e., and E is n-rectifiable by [AT15, Theorem 1.1] (or [ENV25, Theorem 2.19]). So all external theorems used for N050 are now theorems with complete published proofs: [JNT18, Theorem 3.2], [ENV25, Theorem 2.11], [AT15, Theorem 1.1].
(The lemma also gives a short proof of [AT15, Theorem 7.1] from the case p=0.)

---

# B. Literature

## B.1. What was searched for the identity (21 December 2026, 20:55–22:30 PT)

- Web search: "identity L^2 norm Riesz transform of measure Weiss monotonicity formula square function"; "stationary Riesz interaction energy monotonicity Mellin transform spherical harmonics"; "Mateu–Prat–Verdera conjecture solved 2026"; "Riesz transforms uniform rectifiability higher codimension 2026"; "weighted positivity fractional Laplacian";
  "Riesz transform measure monotonicity formula rectifiability David–Semmes"; "symmetrization Riesz kernels positive after integration Menger curvature higher dimension"; "Tolsa 2026 Riesz transform higher codimension"; "sum of square functions spherical harmonics gamma digamma d<=11"; "Wiener test of order one weighted integral identity"; "Pohozaev identity Riesz potential lower bound Riesz transform"; "David–Semmes problem Heisenberg group method".
- arXiv (abstracts): the record of the queries is in B.3.
- Papers opened for this purpose: Farag 1999 and 2000 (no pointwise non-negative symmetrization for the Riesz kernels of dimension m>=2); Prat 2004, Lemma 4.2 (p_s is comparable to L^{-2s} for 0<s<1 and changes sign for s>1); Lerman–Whitehouse, *High-dimensional Menger-type curvatures II*, arXiv:0809.0137 (they state that the link between their curvatures and the L^2 norm of the Riesz transform is open);
  Eiderman–Nazarov–Volberg 2010, Lemma 5.1 (upper bound for the symmetrized kernel); Eilertsen 2000; Mayboroda–Maz'ya 2009 (weighted identities with spherical harmonics in logarithmic coordinates for the biharmonic operator); the unrefereed preprint on higher codimension (heights, fractional energy, packing); Cao, arXiv:2612.21895 (Heisenberg group; energy of height functions); Chen–Liu–Liu, arXiv:2609.32179 (reflectionless measures, orthogonal energy);
  Tolsa, ICM 2026, arXiv:2607.16457 (Question 4.4: the David–Semmes problem for 1<n<d-1 is open).
- None of them contains the identity of Theorem 2, a decomposition of ∫|R^sμ|^2dμ into non-negative terms for s>1, or the criterion (G).

## B.2. Verdict and credit

| Claim | Verdict |
|---|---|
| Theorem 1 | NEW AS FAR AS WE CAN TELL |
| Theorem 2 | NEW AS FAR AS WE CAN TELL; for s=d-1 it is the integrated form of a known formula (Weiss' monotonicity formula with homogeneity one, G. S. Weiss, J. Geom. Anal. 9 (1999), 317–326, DOI 10.1007/BF02921941); its use for ∫|Rμ|^2dμ was not found |
| Theorem 2', 3, 6 | NEW AS FAR AS WE CAN TELL |
| Theorem 4, 1<s<d-1 | NEW AS FAR AS WE CAN TELL; for d-1<s<d known (Jaye–Nazarov–Reguera–Tolsa 2020) |
| Theorem 5(a), 2<=n<=d-2 | no refereed proof known; claimed for all pairs by an unrefereed preprint of 2026 with a different method; for n=d-1 known (Nazarov–Tolsa–Volberg 2014) |
| Theorem 5(b),(c), 2<=n<=d-2 | NEW AS FAR AS WE CAN TELL; for n=d-1 known (Nazarov–Tolsa–Volberg 2014; Dabrowski–Tolsa 2021/2026, Tolsa 2021) |
| Corollary 7 | NEW AS FAR AS WE CAN TELL |
| Proposition A.1 | the upper bound is known, the two-sided form is new for 1<s<d-1 |
| Proposition A.2 | NEW AS FAR AS WE CAN TELL |

*Credit.* Symmetrization of ∫|Rμ|^2dμ: Melnikov, Melnikov–Verdera (s=1), Mateu–Prat–Verdera (0<s<1). Square functions and rectifiability: David–Semmes, Mattila–Preiss, Mayboroda–Volberg, Jaye–Nazarov–Tolsa. Conical measures and the composition of two dilations: standard in geometric measure theory (tangent measures, Mattila, Preiss) and in free boundary problems.
Domination from above and from below (6.4): Jaye–Nazarov–Volberg, Jaye–Nazarov, Jaye–Nazarov–Reguera–Tolsa. Positivity of Mellin multipliers and its failure in high dimension: Maz'ya, Eilertsen. The identity itself was found independently twice in this project (`SKETCH.md`; `catalog/recheck/sweep2_B.md`, Section 0.1).

## B.3. arXiv queries (abstract search, 21 December 2026, evening)

- `"Riesz transform" AND measure`, newest first (141 in all; the 30 newest, December 2025 to 19 December 2026, were read by title). Relevant: 2612.32079 (two-weight T1 theorem for the Riesz transform), 2612.21895 (David–Semmes problem in the Heisenberg group), 2611.18991 (non-doubling Calderón–Zygmund theory across geometries), 2610.42142 and 2610.32534 (parabolic), 2609.32179 (reflectionless Riesz measures), 2607.16457 (Tolsa's survey), 2512.14534 (Tolsa, codimension one).
  None treats lower bounds for non-integer s in (1,d-1), or 2<=n<=d-2 without extra assumptions.
- `"David-Semmes problem"`: 3 hits (2612.21895, 2509.26547, 1810.06477). `"Mateu-Prat-Verdera"`: 1 hit (1602.02821). `"Riesz transform" AND "monotonicity formula"`: 0. `"monotonicity formula" AND "Riesz energy"`: 0.
- Further queries (Wolff energy; weighted positivity; Menger curvature with Riesz transform; rectifiability with Riesz transform; reflectionless) were refused by the server ("rate exceeded"); these topics were covered by the web searches of B.1 and by the sweep of the same day (`catalog/recheck/sweep2_B.md`, general searches).

## B.4. Data of the additional references

[Eil00] S. Eilertsen, *On weighted positivity and the Wiener regularity of a boundary point for the fractional Laplacian*, Ark. Mat. 38 (2000), 53–75, DOI 10.1007/BF02384490 (read). [ENV25] N. Edelen, A. Naber, D. Valtorta, *Quantitative Reifenberg theorem for measures*, Math. Z. 310 (2025), no. 3, Paper 45, DOI 10.1007/s00209-025-03743-5, arXiv:1612.08052v3 (Sections 1–2 read).
[Far00] H. M. Farag, *Curvatures of the Melnikov type, Hausdorff dimension, rectifiability, and singular integrals on R^n*, Pacific J. Math. 196 (2000), 317–339, DOI 10.2140/pjm.2000.196.317. [MM09] S. Mayboroda, V. Maz'ya, *Boundedness of the gradient of a solution and Wiener test of order one for the biharmonic equation*, Invent. Math. 175 (2009), 287–334, DOI 10.1007/s00222-008-0150-x.
[NV17] A. Naber, D. Valtorta, *Rectifiable-Reifenberg and the regularity of stationary and minimizing harmonic maps*, Ann. of Math. 185 (2017), 131–227 (Theorem 3.4, an earlier discrete version). [Pra04] L. Prat, *Potential theory of signed Riesz kernels: capacity and Hausdorff measure*, Int. Math. Res. Not. 2004, no. 19, 937–981 (Lemma 4.2 read).

---

# C. LaTeX for the six sheets

Each block replaces the present section "Our progress" of the sheet. (In N041 and N045 the older partial result on balanced Cantor-type measures is contained in the new theorem except for the pairs d>=12, s_d<s<d-s_d; it can be kept as a second part, but then its sentences "the conjecture/problem remains open" have to be changed.) The line "Our progress" at the top of each sheet has to be changed too.
All six blocks were test-compiled inside the present sheets (no errors, no undefined citations, no overfull lines). The status word ("claimed, audit pending" until the audits are finished) is set by the coordinator.
Suggested "Literature status": N041, N045, N050, N056: "STILL OPEN in the literature; solved in this project for all pairs with d<=11 and for the pairs listed below"; N037: "PARTIALLY SOLVED in the literature; solved in this project for ..."; N046: "UNCLEAR (claimed in an unrefereed preprint); independent proof in this project for ...".

## C.N041

```latex
\section{Our progress}
\textbf{The conjecture holds for every non-integer $s\in(1,d)$ if $d\le11$, and for $\min(s,d-s)\le s_d$ if $d\ge12$, where $s_d>3$ is the root of an explicit equation.}
(For $0<s<1$ and for $d-1<s<d$ it was known, see Section~\ref{sec:prev}.) For the remaining pairs, $d\ge12$ and $s_d<s<d-s_d$, it is open.

\smallskip\noindent\emph{Good pairs.} Let $1<s<d$ and $\Psi=\Gamma'/\Gamma$. We call $(s,d)$ \emph{good} if
\[\Psi\bigl(\tfrac s2\bigr)+\Psi\bigl(\tfrac{d-s}2\bigr)\le\Psi\bigl(\tfrac32\bigr)+\Psi\bigl(\tfrac{d+1}2\bigr).\tag{G}\]
Every pair with $\min(s,d-s)\le3$ is good. If $d\le11$, all $s\in(1,d)$ are good; by concavity and monotonicity this is the single inequality $4\log2-\pi+\frac{199}{420}>0$ for $d=11$,
$s=\frac{11}2$. If $d\ge12$, then $(s,d)$ is good if and only if $\min(s,d-s)\le s_d$, where $s_d\in(3,\frac d2)$ is the point of equality in (G); $s_{12}=5.354\dots$, $s_{13}=4.584\dots$, and $s_d$ decreases to $3$.

\smallskip\noindent For $\varepsilon>0$ let $R^s_\varepsilon\mu(x)=\int_{|x-y|>\varepsilon}\frac{x-y}{|x-y|^{s+1}}\,d\mu(y)$, and let $\|R^s_\mu\|$ be the supremum of the norms on $L^2(\mu)$ of the truncations $f\mapsto R^s_\varepsilon(f\mu)$.
\begin{quote}
\textbf{Theorem.} Let $(s,d)$ be good and $s\notin\Z$. The constants $C$ depend only on $d$ and $s$.\\
(a) If $\mu$ is a finite measure with $\mu(B(x,r))\le\Lambda r^s$ for all balls, then
$\int W^\mu\,d\mu\le C\bigl(\liminf_{\varepsilon\to0}\int|R^s_\varepsilon\mu|^2d\mu+\Lambda^2\mu(\R^d)\bigr)$.\\
(b) If $\mu$ is non-atomic and $R^s_\mu$ is bounded on $L^2(\mu)$, then $\mathcal W(\mu,Q)\le C\|R^s_\mu\|^2\mu(Q)$ for every cube $Q$.\\
(c) $\gamma_{s,+}(E)\le C\,C_{\frac23(d-s),\frac32}(E)$ for every compact $E\subset\R^d$. Moreover, for finite $\mu$, $\|R^s\mu\|_{L^\infty(\R^d)}\le1$ implies $\int W^\mu d\mu\le C\mu(\R^d)$.
\end{quote}
So for good pairs all seven formulations (1)--(7) are answered positively. Together with the known converse estimates, for non-atomic $\mu$ the operator $R^s_\mu$ is bounded on $L^2(\mu)$ if and only if the Wolff energy condition holds, and $\gamma_{s,+}\asymp C_{\frac23(d-s),\frac32}$.

\smallskip\noindent\emph{The identity.} For three points put $p=|x-y|$, $q=|x-z|$, $r=|y-z|$, $K(u)=u|u|^{-s-1}$, and
\[B_x(y,z)=p^{-s-1}(r^{1-s}-q^{1-s})+q^{-s-1}(r^{1-s}-p^{1-s})+(s-1)\bigl[K(y-x)\cdot K(y-z)+K(z-x)\cdot K(z-y)\bigr].\]
The first two terms change their signs if $x,y$, respectively $x,z$, are exchanged. Hence, if $\mu$ has a bounded density with compact support, then for every $1<s<d$
\[\int|R^s\mu|^2d\mu=\frac1{2(s-1)}\int\Bigl(\iint B_x(y,z)\,d\mu(y)\,d\mu(z)\Bigr)d\mu(x).\]
For fixed $x$ the inner form is diagonalized by the Mellin transform in $|y-x|$ and an orthonormal basis of spherical harmonics $Y_{lm}$ of degree $l$ on $S^{d-1}$:
\begin{gather*}
\iint B_x\,d\mu\,d\mu=\sum_{l,m}\int_{\R}b_l(\tau)\Bigl|\int|y-x|^{-s-i\tau}Y_{lm}\bigl(\tfrac{y-x}{|y-x|}\bigr)d\mu(y)\Bigr|^2d\tau,\\
b_l(\tau)=\frac{\pi^{\frac d2-1}\Gamma(\frac{d+1-s}2)}{\Gamma(\frac{s-1}2)}\;\tau\,\operatorname{Im}\frac{\Gamma(\frac{l+s+i\tau}2)\,\Gamma(\frac{l-1-i\tau}2)}{\Gamma(\frac{l+d-s-i\tau}2)\,\Gamma(\frac{l+d+1+i\tau}2)} .
\end{gather*}
All $b_l$ are non-negative if and only if (G) holds. So for good pairs $\int|R^s\mu|^2d\mu$ is a sum of non-negative square functions. This is no contradiction to the fact that for $s>1$ the pointwise symmetrization of the kernel changes sign (\cite{MPV05}; Farag \cite{Far99} for integer $s$, also for other powers): only the quadratic form in $(y,z)$ is non-negative.

\smallskip\noindent\emph{Proof in brief.}
\begin{itemize}[nosep,leftmargin=1.5em]
\item \emph{Sign.} Let $A(a)=\arg\Gamma(a+\frac{i\tau}2)$, so that $A'(a)=\sum_{n\ge0}\frac{\tau/2}{(a+n)^2+\tau^2/4}$. The argument of the last fraction is positive, and by the functional equation of $\Gamma$ it is less than $\pi$ for all $l$ and all $\tau>0$ if
$A(\frac{s+l}2)+A(\frac{d-s+l}2)<A(\frac{3+l}2)+A(\frac{d+1+l}2)$. Since $A'(\cdot+\frac l2)/\Psi'$ is increasing, this follows from (G), which is its limit for $l=0$, $\tau\to0$.
\item \emph{Measures.} For finite $\mu$ with growth $\Lambda$ the truncated forms $Q_{x,\delta}(\mu)=\iint_{p,q>\delta}B_x\,d\mu\,d\mu$ satisfy
$\bigl|\int Q_{x,\delta}(\mu)\,d\mu(x)-2(s-1)\int|R^s_\delta\mu|^2d\mu\bigr|\le C\Lambda^2\mu(\R^d)$. Since $b_l$ decays only polynomially, it follows that
\[\int\!\!\int_0^\infty\Bigl|r^{-s}\!\int\psi\bigl(\tfrac{y-x}r\bigr)d\mu(y)\Bigr|^2\frac{dr}r\,d\mu(x)\le C(\psi)\Bigl(\liminf_{\varepsilon\to0}\int|R^s_\varepsilon\mu|^2d\mu+\Lambda^2\mu(\R^d)\Bigr)\]
for $\psi(u)=\varphi(|u|)Y(u/|u|)$, $\varphi\in C_c^\infty(0,\infty)$, $Y$ a spherical harmonic of degree $l$, with $\int\varphi(t)t^{s-1}dt=0$ if $l\ne1$ (and also $\int\varphi(t)t^{s-1}\log t\,dt=0$ if $l=0$ and equality holds in (G)).
\item \emph{Rigidity.} A measure for which all these square functions vanish is homogeneous of degree $s$ about every point of its support. The composition of the dilation by $\lambda$ about $y$ and of the dilation by $\lambda^{-1}$ about $y'$ is the translation by
$(1-\lambda^{-1})(y'-y)$. So the measure is a point mass or a multiple of $\mathcal H^k$ on a $k$-plane with $k=s$; the latter is impossible for $s\notin\Z$.
\item \emph{Compactness.} Hence the square functions are bounded below near every ball whose density is almost maximal among the balls above and below it. The other balls are absorbed as in \cite{JN19,JNRT20}. This gives (a). A second proof uses \cite[Theorem~3.1]{JNT18}.
\item (b) follows from (a) for $\mu|_Q$, because boundedness implies $\mu(B(x,r))\le2^s\|R^s_\mu\|r^s$ (test with $x-x_0$). For (c), $\|R^s\mu\|_\infty\le1$ gives growth and bounded truncations; then use (a) and Wolff's inequality.
\end{itemize}
\noindent Full proofs: \texttt{targets/riesz-square-function/constructor\_A.md} and \texttt{constructor\_A2.md}.

\smallskip\noindent\emph{Novelty and credit.} We found no earlier decomposition of $\int|R^s\mu|^2d\mu$ into non-negative terms for $s>1$. For $s=d-1$ the identity is an integrated form of Weiss' monotonicity formula \cite{Wei99}. The symmetrization of $\int|R^s\mu|^2d\mu$ is due to Melnikov and Verdera and, for $0<s<1$, to
\cite{MPV05}; the passage from square functions to energies follows David--Semmes, Mattila--Preiss and \cite{JNT18}. The failure of positivity in high dimensions is similar to that of the weighted positivity of $(-\Delta)^\lambda$ (Maz'ya; Eilertsen \cite{Eil00}).

\smallskip\noindent\emph{What remains.} The pairs with $d\ge12$ and $s_d<s<d-s_d$. For them the form $B_x$ is not non-negative, even on smooth non-negative densities.

\smallskip
\noindent The proofs in this section were generated using Grok Bot using Grok Build.
```

New bibliography entries:

```latex
\bibitem{Far99} H.~M.~Farag, \emph{The Riesz kernels do not give rise to higher dimensional analogues of the Menger--Melnikov curvature}, Publ.\ Mat.\ \textbf{43} (1999), no.~1, 251--260. DOI~10.5565/publmat\_43199\_11.
\bibitem{Wei99} G.~S.~Weiss, \emph{Partial regularity for a minimum problem with free boundary}, J.\ Geom.\ Anal.\ \textbf{9} (1999), no.~2, 317--326. DOI~10.1007/BF02921941.
\bibitem{Eil00} S.~Eilertsen, \emph{On weighted positivity and the Wiener regularity of a boundary point for the fractional Laplacian}, Ark.\ Mat.\ \textbf{38} (2000), no.~1, 53--75. DOI~10.1007/BF02384490.
```

## C.N045

```latex
\section{Our progress}
\textbf{The answer is yes for every non-integer $s\in(1,d-1)$ if $d\le11$, and for $\min(s,d-s)\le s_d$ if $d\ge12$, where $s_d>3$ is the root of an explicit equation.} The problem stays open for $d\ge12$ and $s_d<s<d-s_d$.

\smallskip\noindent\emph{Good pairs.} Let $1<s<d$ and $\Psi=\Gamma'/\Gamma$. The pair $(s,d)$ is \emph{good} if $\Psi(\frac s2)+\Psi(\frac{d-s}2)\le\Psi(\frac32)+\Psi(\frac{d+1}2)$. All pairs with $d\le11$ and all pairs with $\min(s,d-s)\le3$ are good; for
$d\ge12$ the pair is good if and only if $\min(s,d-s)\le s_d$, where $s_{12}=5.354\dots$, $s_{13}=4.584\dots$, and $s_d$ decreases to $3$.

\begin{quote}
\textbf{Theorem.} Let $(s,d)$ be good, $s\notin\Z$, and let $\mu$ be a finite measure with $\mathcal H^s(\operatorname{supp}\mu)<\infty$.\\
(a) If $\mu(B(x,r))\le\Lambda r^s$ for all balls and $R^s_\mu$ is bounded on $L^2(\mu)$, then $\mu=0$.\\
(b) If $\|R^s\mu\|_{L^\infty(m_d)}<\infty$, then $\mu=0$.
\end{quote}

\smallskip\noindent\emph{Proof in brief.} For good pairs there is an exact identity that represents $\int|R^s\mu|^2d\mu$ as a sum of non-negative square functions (problem N041, section \emph{Our progress}). Let $R^s_\varepsilon\mu$ be the truncation of $R^s\mu$ to $|x-y|>\varepsilon$. The identity implies, for every finite $\mu$ with
$\mu(B(x,r))\le\Lambda r^s$,
\[\int\!\!\int_0^\infty\Bigl(\frac{\mu(B(x,r))}{r^s}\Bigr)^2\frac{dr}r\,d\mu(x)\le C(d,s)\Bigl(\liminf_{\varepsilon\to0}\int|R^s_\varepsilon\mu|^2d\mu+\Lambda^2\mu(\R^d)\Bigr).\]
So $\mu(B(x,r))=o(r^s)$ as $r\to0$ for $\mu$-a.e.\ $x$, and a density theorem \cite[Theorem~6.9]{Mat95} gives $\mu(\R^d)\le\kappa\,2^s\mathcal H^s(\operatorname{supp}\mu)$ for every $\kappa>0$. In (b), $\|R^s\mu\|_\infty<\infty$ implies the growth condition and
$\sup_{\varepsilon>0}\|R^s_\varepsilon\mu\|_{L^\infty(\mu)}<\infty$. No maximum principle and no lower bound for the density is needed.
Full proofs: \texttt{targets/riesz-square-function/constructor\_A.md} (Theorem~4(c); for (b) see Sections~7.1, 7.2 and 10).

\smallskip\noindent\emph{Novelty and credit.} The quantitative statement (the Wolff energy bound) was conjectured by Mateu, Prat and Verdera \cite{MPV05}; it was known for $s<1$ \cite{MPV05} and $d-1<s<d$ \cite{JNRT20}. For $1<s<d-1$ the theorem is new as far as we can tell. The authors of \cite{ENV14} suggested to look for
more direct ways to get the lower $L^2$ bound; the identity is such a way. The credits for the method are given in the sheet of problem N041.

\smallskip\noindent\emph{What remains.} The pairs with $d\ge12$ and $s_d<s<d-s_d$; there the quadratic form in the identity is not non-negative.

\smallskip
\noindent The proofs in this section were generated using Grok Bot using Grok Build.
```

New bibliography entries:

(no new entries)

## C.N046

```latex
\section{Our progress}
\textbf{The answer is yes for all $2\le n\le d-2$ if $d\le11$; for $d\ge12$ it is yes if $\min(n,d-n)\le3$, if $\min(n,d-n)=4$ and $d\le15$, and if $\min(n,d-n)=5$ and $d=12$.} The proof is independent of the unrefereed preprint \cite{UR26}, uses a different method, and is short.

\begin{quote}
\textbf{Theorem.} Let $(n,d)$ be one of these pairs, or $n=d-1\ge2$. If $\mu$ is $n$-AD-regular on $\R^d$ and $R^n_\mu$ is bounded on $L^2(\mu)$, then $\mu$ is uniformly $n$-rectifiable, with constants that depend only on $d$, $n$, $C_{AD}$ and $C_R$.
\end{quote}

\smallskip\noindent\emph{Proof in brief.}
\begin{itemize}
\item \emph{Identity.} Let $1<s<d$. If $\mu$ has a bounded density with compact support, then $\int|R^s\mu|^2d\mu=\frac1{2(s-1)}\int(\iint B_x(y,z)\,d\mu(y)d\mu(z))\,d\mu(x)$ with an explicit kernel $B_x$ (problem N041, section \emph{Our progress}). For finite measures with
$\mu(B(x,r))\le\Lambda r^s$ the same holds for truncations, up to an error $C\Lambda^2\mu(\R^d)$. For fixed $x$ the inner form is diagonal in the Mellin transform in $|y-x|$ and spherical harmonics. All its
multipliers are non-negative if and only if $\Psi(\frac s2)+\Psi(\frac{d-s}2)\le\Psi(\frac32)+\Psi(\frac{d+1}2)$, $\Psi=\Gamma'/\Gamma$. For integers $s=n$ this gives the list above.
\item \emph{Square functions.} Let $\psi(u)=\varphi(|u|)Y(u/|u|)$ with $\varphi\in C_c^\infty(0,\infty)$ and a spherical harmonic $Y$ of degree $l$, and $\int\varphi(t)t^{n-1}dt=0$ if $l\ne1$. By positivity, for every ball $B$ centred on $\operatorname{supp}\mu$,
\[\int_B\int_0^{r(B)}\Bigl|r^{-n}\int\psi\bigl(\tfrac{y-x}r\bigr)d\mu(y)\Bigr|^2\frac{dr}r\,d\mu(x)\le C(\psi,C_R,C_{AD})\,\mu(B).\]
\item \emph{Rigidity.} If all these square functions vanish for a measure without atoms, then it is homogeneous of degree $n$ about every point of its support. Composing dilations about two points one gets translations, so the measure is $c\mathcal H^n$ on an $n$-plane.
\item \emph{Compactness.} So the square functions are bounded below at every ball in which $\operatorname{supp}\mu$ is not bilaterally $\varepsilon$-close to an $n$-plane. These balls satisfy a Carleson packing condition: this is the bilateral weak geometric lemma, which implies uniform rectifiability \cite{DS93}.
\end{itemize}
\noindent Full proofs: \texttt{targets/riesz-square-function/constructor\_A.md} (Theorem~5(a)).

\smallskip\noindent\emph{Novelty and credit.} In the refereed literature the case $2\le n\le d-2$ was open. For $n=d-1$ the theorem is due to Nazarov, Tolsa and Volberg \cite{NToV14}; our argument gives another proof, and there the identity is an integrated form of Weiss' monotonicity formula. The scheme
``square functions, compactness, Carleson packing'' is that of David and Semmes \cite{DS91,DS93}.

\smallskip\noindent\emph{What remains.} The other pairs; the first one is $n=6$, $d=12$. For them the quadratic form in the identity is not non-negative. They are covered only by the claim in \cite{UR26}.

\smallskip
\noindent The proofs in this section were generated using Grok Bot using Grok Build.
```

New bibliography entries:

```latex
\bibitem{DS93} G.~David, S.~Semmes, \emph{Analysis of and on uniformly rectifiable sets}, Math.\ Surveys Monogr.\ \textbf{38}, Amer.\ Math.\ Soc., Providence, RI, 1993.
```

## C.N050

```latex
\section{Our progress}
\textbf{The answer is yes for all $1<n<d-1$ if $d\le11$; for $d\ge12$ it is yes if $\min(n,d-n)\le3$, if $\min(n,d-n)=4$ and $d\le15$, and if $\min(n,d-n)=5$ and $d=12$.}

\begin{quote}
\textbf{Theorem.} Let $(n,d)$ be one of these pairs, let $E\subset\R^d$ be $\mathcal H^n$-measurable with $0<\mathcal H^n(E)<\infty$, and let $R_{\mathcal H^n|E}$ be bounded on $L^2(\mathcal H^n|E)$. Then $E$ is $n$-rectifiable.
\end{quote}

\smallskip\noindent\emph{Proof in brief.} For these pairs an identity represents $\int|R^n\mu|^2d\mu$ as a sum of non-negative square functions, exactly for bounded densities with compact support and up to an error $C\Lambda^2\mu(\R^d)$ for the truncations $R^n_\varepsilon\mu$ (integration over $|x-y|>\varepsilon$) of a finite measure with $\mu(B(x,r))\le\Lambda r^n$
(problem N041, section \emph{Our progress}). For such $\mu$ it gives
\[\int\!\!\int_0^\infty\Bigl|\int\frac{x-y}{t^{n+1}}\,\varphi\bigl(\tfrac{|x-y|}t\bigr)d\mu(y)\Bigr|^2\frac{dt}t\,d\mu(x)\le C\Bigl(\liminf_{\varepsilon\to0}\int|R^n_\varepsilon\mu|^2d\mu+\Lambda^2\mu(\R^d)\Bigr),\]
$\varphi\in C^\infty([0,\infty))$ non-increasing, $\varphi=1$ on $[0,1)$, $\varphi=0$ on $[2,\infty)$. Let $\beta_{\mu,2}(x,r)^2=\inf_Lr^{-n}\int_{B(x,r)}(\operatorname{dist}(y,L)/r)^2d\mu(y)$, $L$ ranging over affine $n$-planes. By a theorem of Jaye, Nazarov and Tolsa \cite[Theorem~3.2]{JNT18} the left side controls the energy
$\iint_0^\infty\beta_{\mu,2}(x,r)^2\frac{\mu(B(x,r))}{r^n}\frac{dr}r\,d\mu(x)$. Take $\mu=\mathcal H^n|_E$; the growth condition follows from boundedness. So
$\int_0^1\beta_{\mu,2}(x,r)^2\frac{\mu(B(x,r))}{r^n}\frac{dr}r<\infty$ for $\mu$-a.e.\ $x$. A stopping argument and the quantitative Reifenberg theorem of Edelen, Naber and Valtorta \cite[Theorem~2.11]{ENV25} show that then the lower density of $\mu$ is positive $\mu$-a.e.; so
$\int_0^1\beta_{\mu,2}(x,r)^2\frac{dr}r<\infty$ for $\mu$-a.e.\ $x$, and $E$ is $n$-rectifiable by Azzam and Tolsa \cite[Theorem~1.1]{AT15}. (The last two steps are contained in \cite[Theorem~7.1]{AT15}.) AD-regularity is not needed, and ingredient (b) above is a consequence.
Full proofs: \texttt{targets/riesz-square-function/constructor\_A.md} (Theorem~5(b)) and \texttt{constructor\_A2.md} (Lemma~A.4).

\smallskip\noindent\emph{Novelty and credit.} New for $1<n<d-1$ as far as we can tell; the preprint \cite{UR26} treats only AD-regular measures. The step from square functions to rectifiability is due to \cite{JNT18,AT15} (see also Mayboroda and Volberg \cite{MV09}); new is the bound of the square function by the Riesz transform.

\smallskip\noindent\emph{What remains.} The other pairs; the first one is $n=6$, $d=12$.

\smallskip
\noindent The proofs in this section were generated using Grok Bot using Grok Build.
```

New bibliography entries:

```latex
\bibitem{JNT18} B.~Jaye, F.~Nazarov, X.~Tolsa, \emph{The measures with an associated square function operator bounded in $L^2$}, Adv.\ Math.\ \textbf{339} (2018), 60--112. DOI~10.1016/j.aim.2018.09.025; arXiv:1612.04754.
\bibitem{AT15} J.~Azzam, X.~Tolsa, \emph{Characterization of $n$-rectifiability in terms of Jones' square function: Part II}, Geom.\ Funct.\ Anal.\ \textbf{25} (2015), no.~5, 1371--1412. DOI~10.1007/s00039-015-0334-7; arXiv:1501.01572.
\bibitem{ENV25} N.~Edelen, A.~Naber, D.~Valtorta, \emph{Quantitative Reifenberg theorem for measures}, Math.\ Z.\ \textbf{310} (2025), no.~3, Paper No.~45. DOI~10.1007/s00209-025-03743-5; arXiv:1612.08052.
\bibitem{MV09} S.~Mayboroda, A.~Volberg, \emph{Boundedness of the square function and rectifiability}, C.~R.\ Math.\ Acad.\ Sci.\ Paris \textbf{347} (2009), 1051--1056. DOI~10.1016/j.crma.2009.07.007; arXiv:0906.2664.
```

## C.N037

```latex
\section{Our progress}
\textbf{Two criteria for the $m$-dimensional Riesz transform in $\R^n$, one with $\beta$-numbers and one of Menger curvature type, for all $1<m<n$ if $n\le11$.} For $n\ge12$ they hold if $\min(m,n-m)\le3$, if $\min(m,n-m)=4$ and $n\le15$, and if $\min(m,n-m)=5$ and $n=12$.

\smallskip\noindent For three points put $p=|x-y|$, $q=|x-z|$, $r=|y-z|$, $K(u)=u|u|^{-m-1}$,
\[\begin{aligned}B_x(y,z)={}&p^{-m-1}(r^{1-m}-q^{1-m})+q^{-m-1}(r^{1-m}-p^{1-m})\\&+(m-1)\bigl[K(y-x)\cdot K(y-z)+K(z-x)\cdot K(z-y)\bigr],\end{aligned}\]
and for a finite measure $\nu$ and $\delta>0$ let $Q_{x,\delta}(\nu)=\iint_{|x-y|>\delta,\,|x-z|>\delta}B_x(y,z)\,d\nu(y)\,d\nu(z)$.

\begin{quote}
\textbf{Theorem.} Let $1<m<n$, let $(m,n)$ be one of the pairs above, and let $\mu$ be a non-atomic measure on $\R^n$.\\
(a) Let $R^m_\delta\nu(x)=\int_{|x-y|>\delta}K(x-y)\,d\nu(y)$. Then $Q_{x,\delta}(\nu)\ge0$ for every finite $\nu$ with $\nu(B(x,r))\le\Lambda r^m$, every $x\in\R^n$ and $\delta>0$, and
\[\Bigl|\int Q_{x,\delta}(\nu)\,d\nu(x)-2(m-1)\int|R^m_\delta\nu|^2d\nu\Bigr|\le C\Lambda^2\nu(\R^n).\]
(b) $R^m_\mu$ is bounded on $L^2(\mu)$ if and only if $\mu(B(x,r))\le Cr^m$ for all balls and
\[\sup_{\delta>0}\int_QQ_{x,\delta}(\mu|_Q)\,d\mu(x)\le C\mu(Q)\quad\text{for all cubes }Q.\]
(c) $R^m_\mu$ is bounded on $L^2(\mu)$ if and only if $\mu(B(x,r))\le Cr^m$ for all balls and $\mathcal J_m(\mu,Q)\le C\mu(Q)$ for all cubes $Q$.
\end{quote}
For $m=1$, $n=2$ the analogue of (a) is the formula of Melnikov and Verdera, $\int|\mathcal C_\delta\nu|^2d\nu=\frac16c^2_\delta(\nu)+O(\Lambda^2\nu(\C))$, where $\mathcal C_\delta\nu$ is the truncated Cauchy integral and $c^2_\delta(\nu)$ the integral of the squared Menger curvature over the triples with mutual distances larger than $\delta$; and (b) is Theorem~1.2 above. So $\int Q_{x,\delta}(\nu)\,d\nu(x)$ takes the place of the total Menger curvature. For fixed $x$ it is an explicit sum of squares,
\[Q_{x,\delta}(\nu)=\sum_{l,k}\int_{\R}b_l(\tau)\Bigl|\int_{|y-x|>\delta}|y-x|^{-m-i\tau}\,Y_{lk}\bigl(\tfrac{y-x}{|y-x|}\bigr)\,d\nu(y)\Bigr|^2d\tau,\qquad b_l\ge0,\]
$Y_{lk}$ an orthonormal basis of spherical harmonics of degree $l$ on $S^{n-1}$; the multipliers $b_l$ are given in the sheet of problem N041 (there with $s=m$, $d=n$). It is not the integral of a non-negative function of three points; by Farag \cite{Far99} such a function does not exist for $m\ge2$.

\smallskip\noindent\emph{Proof in brief.} (a): the identity of problem N041 and its truncated form. (b): (a) and the $T1$ theorem of Nazarov, Treil and Volberg. (c): sufficiency is \cite{GS19}. For the necessity, by (a) the square function of \cite{JNT18} applied to $1_Q$ is bounded in $L^2(\mu|_Q)$ by $C\mu(Q)^{1/2}$; then
\cite[Theorem~3.2]{JNT18} gives the Jones energy condition.
Full proofs: \texttt{targets/riesz-square-function/constructor\_A.md} (Theorems~2$'$, 5(c), 6).

\smallskip\noindent\emph{Novelty and credit.} (b) is new for all pairs in the theorem as far as we can tell. (c) is known for $m=n-1$ \cite{DT26}; for $1<m<n-1$ the necessity is new as far as we can tell, also for AD-regular measures in the refereed literature.

\smallskip\noindent\emph{What remains.} The other pairs; the first one is $m=6$, $n=12$.

\smallskip
\noindent The proofs in this section were generated using Grok Bot using Grok Build.
```

New bibliography entries:

```latex
\bibitem{Far99} H.~M.~Farag, \emph{The Riesz kernels do not give rise to higher dimensional analogues of the Menger--Melnikov curvature}, Publ.\ Mat.\ \textbf{43} (1999), no.~1, 251--260. DOI~10.5565/publmat\_43199\_11.
```

## C.N056

```latex
\section{Our progress}
\textbf{The answer is yes for every non-integer $s\in(1,d-1)$ if $d\le11$, and for $\min(s,d-s)\le s_d$ if $d\ge12$, where $s_d>3$ is the root of an explicit equation; the $s$-Riesz transform alone suffices.} The problem stays open for $d\ge12$ and $s_d<s<d-s_d$.

\smallskip\noindent\emph{Good pairs.} Let $1<s<d$ and $\Psi=\Gamma'/\Gamma$. The pair $(s,d)$ is \emph{good} if $\Psi(\frac s2)+\Psi(\frac{d-s}2)\le\Psi(\frac32)+\Psi(\frac{d+1}2)$. All pairs with $d\le11$ and all pairs with $\min(s,d-s)\le3$ are good; for
$d\ge12$ the pair is good if and only if $\min(s,d-s)\le s_d$, where $s_{12}=5.354\dots$, $s_{13}=4.584\dots$, and $s_d$ decreases to $3$.

\begin{quote}
\textbf{Theorem.} Let $(s,d)$ be good and $s\notin\Z$. If $\mu$ is non-atomic and the operators with the $d$ kernels $x_j/|x|^{s+1}$ are bounded on $L^2(\mu)$, then $\mathcal W_2(\mu,Q)\le C\mu(Q)$ for every cube $Q$, with $C$ depending on $d$, $s$ and the operator norms.
\end{quote}
The kernels $x_j/|x|^{s+1}$ are, up to a constant factor, homogeneous kernels of the class in the Problem. The theorem is the Mateu--Prat--Verdera conjecture for good pairs; the proof (an exact identity that represents $\int|R^s\mu|^2d\mu$ as a sum of non-negative square functions) is described in the sheet of problem N041.
Full proofs: \texttt{targets/riesz-square-function/constructor\_A.md} (Theorem~4, Corollary~7).

\smallskip\noindent\emph{What remains.} For $d\ge12$ and $s_d<s<d-s_d$ the quadratic form in the identity is not non-negative. There the other homogeneous kernels may help; we have no result in this direction.

\smallskip
\noindent The proofs in this section were generated using Grok Bot using Grok Build.
```

New bibliography entries:

(no new entries)

---

# D. Small corrections and clarifications to `constructor_A.md`

1. 4.10 and 11: the reference for the Weiss formula with homogeneity one is G. S. Weiss, J. Geom. Anal. 9 (1999), 317–326.
2. 8.3: use Lemma A.4 of this file instead of [AT15, Theorem 7.1]; then every external theorem used for Theorem 5(b) has a complete published proof.
3. 10, row N046: "independent of the preprint" means: no statement of the preprint is used, and the method is different.
4. The time in the header of `constructor_A.md` (21:45 PT) is approximate; `MAIN_READY.txt` was written at 21:39 PT.
