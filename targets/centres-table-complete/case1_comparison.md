Curated by Paata Ivanisvili

# N121, case (1) (centroid, circumcentre, mean width in the plane): comparison of the two proofs

Read: targets/centres-table-complete/PLANE_1.md, Part A (md5 5fa5b00e021c6d421c8b279cd7b81634) = proof I; n121_audit_hostile_2.md (md5 1c94a57f5bdf6511469b275b3d90b3b8). Compared with targets/centres-planar-mean-width/constructor_1.md (md5 fb2f5e1ab9b1ee76a2faf735e8b90691) = proof II, finished before PLANE_1.md was opened. (The writer of this page is the author of II, so it is not a neutral audit of II.)

## Verdict
**Same theorem, same extremal body, same constant, same equality case. No common unproved step.**

| quantity | I: K_*, (G,τ,g₀) | II: K_0, (k,μ,φ,θ) |
|---|---|---|
| distance, R=1 | G_* = 0.42665687144(±1.4·10⁻¹²) | k0 = 0.426656871440339121785146307003 |
| multiplier (area)·(distance)/L | τ_* = 0.12385920270 | μ0 = 0.123859202697953259210162373787 |
| constant on the segment | g_* = −0.04999619110 | −μ0 sin φ0 = −0.0499961911019523… |
| end of the segment | y₁ = 3G/2 = 0.63998… | 3k0/2 = 0.639985307160508… |
| contact with the circle | y₂ = 0.80848… | sin θ0 = 0.808486035994880… |
| perimeter | L_* = 5.0870282… | L0 = 5.08702825476545… |
| constant C | 0.26349020013 ± 7·10⁻¹² | 0.263490200131073377794373885182 ± 2·10⁻³¹ |

Dictionary: g = −q; (E1) ⟺ (G1); (E2) and (E3) ⟺ (G2) and the formula for μ. Check in 40 digits: with the numbers of II the equations (E1)–(E3) of I hold up to 2·10⁻³⁰.

## What the two proofs have in common, and what not
| | I | II |
|---|---|---|
| scheme | direct dual bound for every K; no existence, no variation | a maximiser exists; first variations; then dual bounds |
| two contact points not antipodal | Lemma A8: moving a vertex increases the functional; A9 | first variation when both points are raised, 3455 boxes |
| dual bound (constant, parabola, circle) | Lemma A4, **proved** | Lemma 6.2, **proved**; the same function: 3000 random parameters, difference ≤ 2·10⁻⁴ = trapezoid error |
| main range | 19386 boxes in (S,G,Y), intervals in double precision | 1160 certificates in (tilt, L), balls |
| neighbourhood of the maximum | W″ < 0, ∂W/∂S < 0 | structure of the maximiser, exact formula for ∫x dA, uniqueness by Krawczyk |
| only quoted | Cauchy's formula, monotone perimeter, Blaschke, Carathéodory, Brouwer; accuracy 10⁻¹⁴ of the library arccosine | Cauchy, monotone perimeter, Blaschke, isoperimetric inequality, Krawczyk, "o(K)=0, R=1 ⟺ 0∈conv(K∩S¹)" (proved in I, A.1(a)) |

Common inputs are only three textbook facts (Cauchy's formula, monotonicity of the perimeter, Blaschke's theorem) and one piece of software, the ball arithmetic library (I: small programs; II: all). The main program of I does not use it. The one common idea is the dual bound; it is proved in full in both texts.
I ran the programs of I from a copy: all parts "True/proved", 19386 boxes, 0 failures, 12 s; the two corrections of audit 2 are contained in the version read.

## Recommendation
- **Paper: proof I.** It is direct (one chain of inequalities (8.1), equality read off from it), needs no compactness and no variation, is self-contained, and has been read line by line by two others (audit 2: no gap in Part A).
- **Records: proof II**, as the second, independent proof. It has not been audited. From II the paper can take the digits of C, the uniqueness of the solution (k,θ) in [0.4252,0.4283]×[0.92,0.96] (I does not claim uniqueness), and a remark that a proof with ball arithmetic only exists (so the assumption on the arccosine is not essential).

## Sentence for the sheet
Table, row c(K), o, column mean width (d = 3 as the sheet stands now):

    \begin{tabular}[c]{@{}c@{}}$0.26349\ldots$ if $d=2$\\open if $d=3$\\$\frac{d-1}{2(d+1)\gamma_d}$ if $d\ge4$\end{tabular}

and in the line below it: "strict, except for $\diam K$, $\overline w(K)$ and $R$ if $d=2$; optimal: …, $K_*$ in Theorem (f) ($\overline w$, $d=2$)". New item in the theorem "centroid and circumcentre":

> \item[(f)] If $d=2$, then $|g-o|\le C_*\,\overline w(K)$ with $C_*=0.26349020013107\ldots$, and equality holds exactly for the bodies similar to $K_*$. The boundary of $K_*$ consists of the diameter $[-1,1]\times\{0\}$ of the unit disc, two segments from $(\pm1,0)$ to the height $\frac32G$, two arcs with curvature $(y-G)/\tau$ at height $y$, and an arc of the unit circle; except at $(\pm1,0)$ consecutive pieces have a common tangent. Here $G=|g-o|=0.4266568\ldots$ and $\tau=G|K_*|/L(K_*)=0.1238592\ldots$ ($L$ is the perimeter). Two independent proofs; both use rigorous computations.
