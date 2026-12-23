Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N112, the fifth Busemann–Petty problem: three reductions)

**Target:** `targets/busemann-petty-5-reductions/constructor_A.md`, md5 3443450b81a223a15113c9b6a61c394a (unchanged at the end of the audit).
**Time:** 21 December 2026, 23:40 PT, to 22 December 2026, 00:18 PT.
**Read:** the target, `MAIN_READY.txt`, `code_A/`, the sheet N112, the N112 part of `catalog/recheck/sweep2_D.md`, and item S1 of `targets/bonnesen-constant-sections/audit_hostile_A.md`. No `blind_*` file of the target was opened.
**Own programs:** `code_audit_A/` (independent of `code_A/`).
**Not covered:** `constructor_A2.md`, which appeared in the folder at 00:11 PT.

## 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| **A** (n ≥ 3): (A1), (A2), (A3) | **VALID WITH FIXES** (credit S1, remark m1) | (A1), ψ ≥ 0 and (i) ⇔ (ii) are **KNOWN** (Petty 1952, Martini 1989). (A2) and criterion (iii): new as far as I can tell, short |
| **B** (n = 3): (B1)–(B4) | **VALID** | (F) is Fei's theorem (December 2026). (B1) with the term ∫ψ: new as far as I can tell, immediate from (F). (B2): combination of two known inequalities. (B3) was already on the sheet |
| **C** (n = 3): 38-vertex polytope | **VALID WITH FIXES** (only references: S2, S3) | **New as far as I can tell.** It answers, for d = 3, a question printed in 2006 and again in 2010 |

I found no mathematical error in Sections 1–4. The problem N112 stays open.

**Does the result deserve a place on the sheet? Yes, because of C.** C is the real result: it answers a published question against the published guess, it contradicts a published theorem, and it closes a tempting wrong proof of Problem 5 in ℝ³ (m2). B deserves two sentences. A deserves a corrected credit in "Two reductions" and one or two sentences, not more. The wording I accept is in Section 8.

## 2. Findings

### Serious (credit and literature; no effect on the proofs)

**S1. The equivalence (i) ⇔ (ii) of Theorem A is a known theorem, for all symmetric bodies.** For every origin-symmetric convex body IK ⊂ ΠK, and for n ≥ 3 equality holds only for ellipsoids. For a solution IK = CK°, so this is exactly "ψ ≥ 0, and ψ = 0 iff ellipsoid".
- Source: H. Martini, *On inner quermasses of convex bodies*, Arch. Math. 52 (1989), 402–406. The inclusion is already in Petty's thesis (1952, p. 60).
- I did not see these two texts. The statement is quoted in: Mustafaev, J. Inequal. Pure Appl. Math. 7 (2006), Art. 19, (4.3) ("IK ⊆ ΠK, with equality if and only if K is a centered ellipsoid (see [8])", [8] = Martini 1989); Gardner–Giannopoulos, Indiana Univ. Math. J. 48 (1999), after Proposition 2.1 ("He concludes that when n ≥ 3, CK = ΠK if and only if K is an ellipsoid"; here CK is the cross-section body, and CK = IK for centred K); Makai–Martini, Canad. Math. Bull. 39 (1996), 448–459; Mustafaev, Math. Inequal. Appl. 25 (2022), proof of Theorem 4.2 ("It is well known that…"); and the review of Martini's paper in zbMATH.
- Our own files contain this fact (`targets/bonnesen-constant-sections/audit_hostile_A.md`, S1).
- Consequences: the target must not present (i) ⇔ (ii) as its contribution, and item (a) of "Two reductions" on the sheet never needed Zhang's preprint. The target's proof through James's theorem is correct and may stay.

**S2. The question answered by Theorem C is in the literature, and the target does not cite it.** The target quotes only a sentence from 2025. The history that I found:
- *2006.* Z. Mustafaev, J. Inequal. Pure Appl. Math. 7 (2006), Art. 19, pp. 8–9. Problem 5.1: is r(B) ≤ 1 for the Busemann isoperimetrix, with equality only for ellipsoids? Problem 5.2: "a) Does there exist a centered convex body K in ℝ^d such that λ_{d−1}(K∩u^⊥)λ₁(K|l_u)/λ(K) > 2ε_{d−1}/ε_d for each u ∈ S^{d−1}? b) Is it true that … = 2ε_{d−1}/ε_d holds for each u ∈ S^{d−1} only when K is an ellipsoid?"
- *2010.* H. Martini, Z. Mustafaev, J. Inequal. Appl. 2010, Art. 697954, Problem 5: the same question as a), followed by "Our guess is that such a body does not exist."
- *2011.* Theorem 4 and Corollary 5 of Colloq. Math. 123 claim the negative answer. *2012:* Proposition 7 of Colloq. Math. 127 uses it.
- *2019–2025.* The paper J. Math. Inequal. 13 (2019) no longer uses the claim (its Theorem 6 is only an equivalence). The papers Math. Inequal. Appl. 25 (2022), before Theorem 4.4, and Aequationes Math. 99 (2025), Section 1, call the question open. I found no published correction.

For d = 3 the quotient is 2h_KA_K/|K| and the right-hand side is 3/2. So Theorem C answers 5.2 a) and Problem 5 of 2010 with **yes**, and 5.1 with **no**. The equality case of Fei's Theorem 1 (or (B1)) answers 5.2 b) for d = 3 with **yes**.

**S3. A related deposit is not cited.** E. Badalov, *Busemann self-area below the Euclidean value in dimension three*, figshare, 2 December 2026, DOI 10.6084/m9.figshare.35184340 (unrefereed, automated assistance disclosed by the author). It gives analytic bodies near the ball with π∫_{∂K}dS/A_K < 4π, against the conjectured lower bound (Álvarez Paiva–Thompson 2004, Section 6.2; Martini–Mustafaev 2012, Conjecture 9).
- *It does not contain Theorem C.* If h_KA_K ≥ m|K| for all u, then π∫dS_K/A_K ≤ (π/(m|K|))∫h_KdS_K = 3π/m, which is < 4π for m > ¾. So Theorem C implies such an area statement. The converse fails, because an area below 4π controls only an average of 1/(h_KA_K). Indeed the bodies of the deposit, with the radial function 1+tP₆, do not have the property of K₀: the first-order term of h_KA_K/(¾|K|) − 1 is t(1+2r₆)P₆ = (3/8)tP₆ (r₆ = P₆(0) = −5/16), which changes its sign. So min_uh_KA_K < ¾|K| for small t ≠ 0.
- For K₀ the exact value is (466640/116723)π = 3.99784…π. This remark is mine. By hand: 3(6968/9060 + 5103·242/2191455), from the cone volumes 5103/800 (24 triangles) and 6968/800 (12 hexagons).

### Minor

**m1. Limits of Theorem A (remark mine).** The inequality ψ ≥ 0, (A2) and the equivalences (A3) need (1) only for S_K-almost every direction (for ψ ≥ 0 and (ii) ⇒ (i) one passes to limits of boundary points). So they hold for every symmetric polytope whose product h_KA_K is constant on the facet normals. Exact checks: the cube [−1,1]³ has C = 4, ψ = 4(Σ|x_i| − max|x_i|) ≥ 0, D²ψ(rK) = 0 and ψ ≠ 0. The octahedron and the rhombic dodecahedron (C = ¾|K|) behave in the same way. Hence ψ ≥ 0 and (A2) alone can never give ψ = 0; a proof must use (1) at other directions. This should be said next to the claim.

**m2. State the trap explicitly.** Theorem 4 of the 2011 paper (min ≤ ¾|K|) together with Fei's Theorem 1 (max ≥ ¾|K|, equality only for ellipsoids) would "solve" Problem 5 in ℝ³ in one line. Theorem C shows that the first ingredient is false.

**m3. Credit for the rhombic dodecahedron D.** That D is an equality case goes back to A. C. Thompson, Geom. Dedicata 46 (1993), 215–231 (as quoted in the papers of 2006 and 2010), not to the remark of 2011.

**m4. Wording.** "whose proof has been checked" → "whose proof we have checked". "has a constant sign" → "is a measure of constant sign".

**m5 (optional). A second route for the last step of (A3).** James's proof of Theorem 5 is terse when the norm is not strictly convex. One can avoid it. (1.1) says P_{x,u}K ⊂ K. The transpose P*ξ = ξ − (⟨x,ξ⟩/⟨x,u⟩)u is the projection onto x^⊥ along u and satisfies h_K(P*ξ) ≤ h_K(ξ). So for the norm h_K every hyperplane x^⊥ is orthogonal to u: h_K(η+tu) ≥ h_K(η) for η ∈ x^⊥. This is the hypothesis of James's Theorem 4, whose proof is a short reduction to Kakutani's theorem on norm-one projections. So h_K, and hence ‖·‖_K, comes from an inner product.

## 3. Check of Theorem A

- *Regularity.* No pointwise second derivative of ψ is used. D²ψ is a signed Radon measure because ψ is a difference of convex functions. In Step 1 the test function F(‖x‖_K) only has to be continuous with compact support. In Step 2 it has to be Lipschitz; the mollification argument is correct (uniform convergence against the measure ∂_i∂_jg, bounded almost everywhere convergence of the gradients). No smoothness or strict convexity of K is needed.
- *Sign in (A1).* h_{ΠK}(x) = ⟨x,u⟩|P_{x,u}K|: the orthogonal projection u^⊥ → x^⊥ has the Jacobian ⟨x,u⟩/|x|, and p = p∘P_{x,u}. The section K∩u^⊥ is contained in P_{x,u}K, so ψ ≥ 0. Correct at every boundary point and for every outer normal.
- *(A2).* D²|⟨x,v⟩| = 2v⊗v ℋ^{n−1}⌞v^⊥ together with the factor ½ in Cauchy's formula gives Step 1. ∇‖·‖_K = ν/h_K(ν) and the polar formula with the density h_K(ν) give Step 2. The constants c_F agree. Then A_K = C/h_K. Correct. Exact check for r = 1 on the cube, the octahedron and the rhombic dodecahedron.
- *(iii) ⇒ (ii).* μ ≥ 0 and μ(rK) = 0 for all r give μ = 0. After a linear change ψ is harmonic of linear growth, hence affine; even and ψ(0) = 0 give ψ = 0. Correct.
- *(ii) ⇒ (i).* James's Theorem 5 was compared with the text of the 1947 paper: the statement, the definition of H ⊥ x and the dimension hypothesis agree. See also S1 and m5.
- *n = 2.* Here ψ = 0 for every solution, so the hypothesis n ≥ 3 is needed exactly in (ii) ⇒ (i).

## 4. Check of Theorem B

- *(B1).* T = C^{−1}K, h_{ΠT} = C^{−2}h_{ΠK}, ∫_K‖y‖_Kdy = ¾|K|. Correct. Equality: ∫_Kψ = 0 and ψ ≥ 0 continuous give ψ = 0. Correct.
- *(B2).* Busemann (1953): |IK| ≤ (κ₂³/κ₃)|K|² = (3π²/4)|K|², equality only for centred ellipsoids. Iriyeh–Shibata, Theorem 1.1: |K||K°| ≥ 32/3, equality only if K or K° is a parallelepiped. So the two equality cases exclude each other and the inequality is strict; 9π²/128 = 0.69396, cube root 0.8853.
- *(F) against its source.* Proposition 3 of Fei (Zenodo 25217521, one version, read completely) is the same statement. Section 3 uses the same frame (U,V,Z) and the same forms with the same signs. It adds the submanifold and disintegration details, the orientation in Lemma 1 and the smoothing step.
- *Section 3, own derivation.* I recomputed: the dual basis; (3.1) y×(z×v) = z; (3.3) z×(x×y) = −y; the period 2; (3.4) with the determinants ±1; (3.5) and (3.6) with θ decreasing; (3.7); (3.8); (3.9) and (3.10) from Uv = ⟨Uv,x⟩z + ks; (3.11); the parity under φ₁; (3.12); Lemma 2. In Lemma 1 both fibre orientations are given by (3.1), and det(z,s,v−az) = −1 in both cases, so Φ preserves the orientation. In 3.1 the smoothing over SO(3) gives even smooth gauges, and K ↦ IK, L ↦ L°, T ↦ ΠT preserve or reverse inclusions and are homogeneous, so the limits are uniform. No gap found. (F) is also invariant under GL(3), as it must be.
- *Numerical test of the exact identity* (`fei_identity.py`; floating point, not a proof): 8 − 8∫_Kh_{ΠT} against the remainder ∫_M[(Uf)² − kf²]Ω, where f is obtained from the ODE (3.11), and ∫_Mω∧dω computed from D²H.

| Body | 8∫_Kh_{ΠT} (from D²H) | 8∫_Kh_{ΠT} (from projections) | 8 − 8∫ | remainder |
|---|---|---|---|---|
| ball; ellipsoid | 8.000000 | 8.000000 | 0.000000 | 0.000000 |
| quartic body, all coefficients different | 7.971611 | 7.971611 | 0.028389 | 0.028389 |
| sum of three ellipsoidal norms | 7.952484 | 7.952462 | 0.047538 | 0.047512 |
| ℓ₄ ball | 7.916793 | 7.916794 | 0.083206 | 0.083208 |

This tests all signs and constants of Section 3 at once.

## 5. Check of Theorem C

- *Own exact program* (`polytope_exact.py`, rational numbers only, no hull library): all planes through three of the 38 points that support the point set (36 facets); the vertices recomputed from the 36 inequalities (the same 38 points); the volume in two ways (cones; Simpson's rule on slices, exact for quadratic slice areas): **965680**. h_KA_K/|K| at the 12 hexagon normals **9060/12071**, at the 24 triangle normals **2191455/2921182 = 0.750194… > ¾**.
- *Lemma 5.* On the normal cone of a vertex e, h_K is linear, and N(w) = |w|/A_K(w/|w|) is convex (Busemann). So N/h_K attains its maximum over the compact section {⟨e,w⟩ = 1} at a vertex, that is, at a facet normal. Correct. Cross-check without the lemma: at 334 integer directions, which represent all directions with entries ≤ 12, the exact value is never smaller. 9000 random directions in floating point: smallest value 0.750242.
- *The family* (`family_exact.py`): for six rational pairs (p,q) the facets are exactly those of (4.1), |P| = 16 − 8p²q, and (4.4), (4.5) hold exactly (for (4.5) when p ≤ Y ≤ 2−p). The value at (1,1,0) exceeds ¾ exactly for p > 2/3.
- The quotient is continuous in the Hausdorff metric. So all symmetric bodies near K₀, also smooth and strictly convex ones, have the same property.
- *Extra (mine).* By (A1), ρ_K(t)|K|t^⊥| ≥ min_uh_KA_K for every direction t. So for K₀ also the "circumscribed cylinder" quotient is larger than its value ¾ for ellipsoids in every direction.

## 6. The statement about the paper of 2011

I read the paper completely. Theorem 4 is quoted correctly in the target. The error is described correctly. In the notation of that proof the body in question is B°, normalized by λ(B°) = ε_d. The inequality h_{B°} > h_{I(B°)} for all u gives I(B°) ⊂ B° for the *unnormalized* Holmes–Thompson body I(B°) = ΠB/ε_{d−1}. The fact that is used concerns the normalized body Î(B°) = (ε_d/λ(B))I(B°), and ε_d/λ(B) > 1 unless B is an ellipsoid. The remark "in our setting Î_B = I_B" is about the norm with the unit ball B, not B°. The corrected argument gives min_uh_KA_K ≤ ε_{d−1}ε_d/|K°| (Lutwak 1993; Theorem 3 of the paper of 2025). For d ≥ 4 Theorem 4 is unproved, not refuted. On the sheet say "contradicts, for d = 3".

## 7. Literature search

- *Read at the source, complete:* Fei; Zhang (arXiv:2611.17926); Badalov; Martini–Mustafaev 2011 and 2012; Martini–Mustafaev–Zarbaliev 2025; Mustafaev 2022. *Relevant parts:* Mustafaev 2006 (Sections 4–5); Martini–Mustafaev 2010 (Section 4), 2015, 2017, 2019; James 1947 (Theorems 3–5 with proofs); Makai–Martini 1996; Gardner–Giannopoulos 1999 (Section 2); Álvarez Paiva–Thompson 2004 (Section 6.2); Busemann 1953; Iriyeh–Shibata; Saroglou–Zvavitch (arXiv:1511.03381, introduction). *Not seen:* Petty 1952 and 1967, Martini 1989, Thompson 1993 and his book, Gardner's book, Lutwak 1993, Mustafaev 2024 (abstract only).
- *Searches:* papers that cite the 2006–2025 papers, Lutwak 1993, Thompson 1993, Martini 1989 and Alfonseca–Nazarov–Ryabogin–Yaskin 2021 (three citation indexes; one of them only in part, because of its request limit); arXiv since June 2026 (14 queries); all deposits of 2026 with a DOI (12 queries); web searches. Also opened: F. D. S. de Melo, Zenodo 24842079 (4 December 2026), Lin–Tang arXiv:2611.23812, Spektor arXiv:2607.09412: no overlap.
- No solution of Problem 5 was found, no body with min_uh_KA_K > ¾|K|, and no earlier version of (A2) or (B1). Saroglou–Zvavitch treat iterates of Π near the ball; they do not contain A or B. Petty 1967 is quoted in the later papers only for the circumscribed-cylinder inequality.

## 8. Wording that I accept for the sheet

The text below was compiled with the sheet in /tmp (6 pages, no errors). It replaces the constructor's Section 9.

**(1) Replace the item "Two reductions from neighbouring problems" by:**

```latex
\item \textbf{Two reductions.} (The preprints \cite{Zha26}, \cite{Fei26}, \cite{Bad26} quoted here and in item (ix) of \emph{Our progress} are
unrefereed; automated assistance is disclosed by their authors.)
\begin{itemize}
\item[(a)] \emph{All $n\ge3$.} A solution of (1) satisfies $C\,K^\circ=IK\subset\Pi K$, where $\Pi K$ is the projection body. The inclusion
$IK\subset\Pi K$ holds for every origin-symmetric convex body (Petty 1952; Martini 1989), and for $n\ge3$ it is an equality only for ellipsoids:
Martini \cite{Mar89}, as quoted in \cite[(4.3)]{Mus06}. So a solution of (1) is an ellipsoid if and only if $\Pi K=C\,K^\circ$. (Zhang
\cite[Theorem~1.1]{Zha26} proves more: $\Pi K=\lambda K^\circ$ for some $\lambda>0$ forces an ellipsoid.)
\item[(b)] \emph{$n=3$.} Fei \cite[Theorem~2]{Fei26} proves $\mathrm{vol}_3(K)^2\,\mathrm{vol}_3((IK)^\circ)\le\frac{64}{27}$
for every origin-symmetric convex body $K\subset\R^3$, with equality only for ellipsoids, and deduces a solution of the sixth
Busemann--Petty problem in $\R^3$. For a solution of (1) one has $(IK)^\circ=C^{-1}K$, hence $C\ge\frac34\mathrm{vol}_3(K)$, with equality
only for ellipsoids. So the fifth problem in $\R^3$ is equivalent to the inequality $C\le\frac34\mathrm{vol}_3(K)$ for all solutions of (1).
(We checked the proof of the inequality that is needed here; see item (ix).)
\end{itemize}
```

**(2) New item in "Our progress":**

```latex
\item[(ix)] \emph{Two identities, and a counterexample in $\R^3$ (seventh pass).} Let $K$ satisfy (1), let $\Pi K$ be its projection body and put
$\psi=h_{\Pi K}-C\|\cdot\|_K$. By item (a) of \emph{Two reductions}, $\psi\ge0$, and $K$ is an ellipsoid if and only if $\psi=0$.
(a) For every $n\ge3$ the matrix-valued measure $D^2\psi$ satisfies $D^2\psi(rK)=0$ for all $r>0$. Hence $K$ is an ellipsoid if and only if, for some
positive definite matrix $(m_{ij})$, the measure $\sum m_{ij}\partial_i\partial_j\psi$ has a constant sign. (These identities alone do not settle
the problem: they use (1) only for almost all directions with respect to the surface area measure of $K$, and so they also hold for the cube
$[-1,1]^3$, with $C=4$ and $\psi\ne0$.)
(b) In $\R^3$ we have $C(C-\frac34|K|)\ge\int_K\psi\ge0$. This uses $\int_Kh_{\Pi(IK)^\circ}\le1$ \cite[Proposition~3]{Fei26}, whose proof we have
checked. In the other direction $C<0.886\,|K|$, by Busemann's intersection inequality and the theorem of Iriyeh and Shibata on the volume
product \cite{IS20}.
(c) The inequality $\min_uh_K(u)\,|K\cap u^\perp|\le\frac34|K|$, which would settle the problem in $\R^3$, is \emph{false} for general
origin-symmetric convex bodies: for the convex hull of $(\pm40,\pm40,\pm40)$ and of all permutations of $(\pm70,0,0)$ and $(\pm53,\pm27,\pm27)$ the
minimum is $\frac{2191455}{2921182}|K|>\frac34|K|$ (proved by hand and in exact arithmetic). For dimension $3$ this answers a question of Mustafaev
\cite[Problem~5.2\,a)]{Mus06} and of Martini and Mustafaev \cite[Problem~5]{MM10}, who expected that no such body exists, and it contradicts
Theorem~4 and Corollary~5 of \cite{MM11} and the expectation in \cite[\S1]{MMZ25}. (Theorem~4 of \cite{MM11} and Fei's theorem together would
settle Problem~5 in $\R^3$; this route is closed.) In the norm with this unit ball the unit sphere has the Busemann area $\frac{466640}{116723}\pi$,
less than the value $4\pi$ for ellipsoids; that $4\pi$ is not the minimum was shown before, with another body, by Badalov \cite{Bad26}.
```

**(3) Add to "Credits":**

```latex
In (ix), that $\psi=0$ characterizes ellipsoids is Martini's theorem; the identity and the sign criterion in (a) are short and new as far as we can
tell; (b) rests on Fei's Proposition~3; (c) is new as far as we can tell (for the rhombic dodecahedron, of which the polytope is a slightly flattened
version, equality holds: Thompson 1993, see \cite{MM10}).
```

**(4) New bibliography entries:**

```latex
\bibitem[Bad26]{Bad26} E.~Badalov, \emph{Busemann self-area below the Euclidean value in dimension three}, figshare preprint (2~December 2026),
DOI 10.6084/m9.figshare.35184340.
\bibitem[IS20]{IS20} H.~Iriyeh, M.~Shibata, \emph{Symmetric Mahler's conjecture for the volume product in the $3$-dimensional case}, Duke Math. J.
\textbf{169} (2020), 1077--1134, DOI 10.1215/00127094-2019-0072.
\bibitem[Mar89]{Mar89} H.~Martini, \emph{On inner quermasses of convex bodies}, Arch. Math. (Basel) \textbf{52} (1989), 402--406, DOI
10.1007/BF01194418.
\bibitem[MM10]{MM10} H.~Martini, Z.~Mustafaev, \emph{On isoperimetric inequalities in Minkowski spaces}, J. Inequal. Appl. \textbf{2010}, Art. ID
697954, DOI 10.1155/2010/697954.
\bibitem[MM11]{MM11} H.~Martini, Z.~Mustafaev, \emph{Estimates on inner and outer radii of unit balls in normed spaces}, Colloq. Math.
\textbf{123} (2011), 211--217, DOI 10.4064/cm123-2-5.
\bibitem[Mus06]{Mus06} Z.~Mustafaev, \emph{On Busemann surface area of the unit ball in Minkowski spaces}, J. Inequal. Pure Appl. Math.
\textbf{7} (2006), no.~1, Art.~19.
```

## 9. Required fixes

1. **S1:** credit "ψ ≥ 0, and ψ = 0 iff ellipsoid" to Petty and Martini (1989) in Sections 0, 5, 6 and 9; drop the claim that the target makes item (a) independent of a preprint by a new argument.
2. **S2:** cite Mustafaev 2006 (Problems 5.1 and 5.2) and Martini–Mustafaev 2010 (Problem 5) as the source of the question in Theorem C; mention Proposition 7 of the 2012 paper.
3. **S3:** cite Badalov 2026 and state the relation (area below 4π is implied by C, not conversely).
4. **m1:** add the remark that the cube satisfies ψ ≥ 0 and (A2) with ψ ≠ 0.
5. **m2–m4:** the trap, the credit for the rhombic dodecahedron, the two wordings.

All fixes are specified above. None of them changes a proof. If the sheet text of Section 8 is used, fixes 1–5 are done for the sheet; for the target file an errata section in `AUDIT.md` is enough.
