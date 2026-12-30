Curated by Paata Ivanisvili

# Second check of the note on degree ten (version 1.3)

29 December 2026, 16:35–16:51 PST (clock). Made by an automated reader who took no part in writing the text; the scripts are not in the repository. Read: `main.tex`, md5 b3aeb7a8058e6042c48e6450d82d2afb; sheet `problems/N089-*/problem.tex`, md5 e5b1f79b4ea1994e0cfdb828bd323dd1.

**Verdict: VALID WITH FIXES.** The claim is true and the proof in the note is correct. One statement in Section 9 became untrue (fix 1, necessary). More is true: the icosahedral harmonic itself is nonsingular and has exactly 33 nodal domains (fix 2, optional, recommended).

## 1. Own proof (on file at 16:37, before the paper was opened)

Let H be the sum of |x|¹⁰P₁₀(cos∠(x,v)) over the 6 axes v through opposite vertices, normalized to 1 at the vertices. It is harmonic of degree 10 and has the 120 symmetries of the icosahedron. With a vertex at the north pole, an adjacent edge at φ = 0, m = tan θ and u = cos 5φ, 256H = cos¹⁰θ·G(m,u), where

G = 256−5760m²+20160m⁴−16800m⁶+3150m⁸−250m¹⁰ − 132m⁵(168−140m²+15m⁴)u + 374m¹⁰u².

1. H = 1 at the vertices, 125/81 at the face centers, −125/128 at the edge midpoints.
2. H < 0 on the circle m = 1/3 about each vertex, where 59049G = 374u²−4895748u−9310876, and on the part of each edge outside these circles, since G(m,1) has no zero in [1/3, 5/8] (Sturm). These 12 circles and 30 arcs form a connected set whose complement has 32 components, one around each vertex and each face center. So H, and every function uniformly close to H, has at least 32 positive domains and one negative domain.
3. Nonsingular harmonics are dense in every degree (Sard's theorem for the zero set of (x,f) ↦ f(x)). This proves the claim.
4. H itself is nonsingular: every point is equivalent to one with m ≤ 3−√5, where ∂G/∂u < 0 (m > 0). So a singular zero has u = ±1 and is a multiple zero of G(m,1) or G(m,−1) = G(−m,1), but the discriminant is −2⁸⁰5⁴⁸11⁸17²29².

## 2. Numerical test

Grids up to 1080×2160 after a random rotation, union-find: 32 positive domains and 1 negative; the same for 15 random perturbations of sup norm up to 0.15. All critical points of f (Newton's method): 32 maxima (12 with 128/125, 20 with 128/81), 30 minima (−1), 60 saddles (−0.1779); 32−60+30 = 2.

## 3. Hostile reading

- **Formulas** (exact arithmetic): f = 128H/125. Harmonicity, symmetry, the three values, the point (t₀,γt₀,1), the polynomial in s and its five constants are correct; −1+c₁²/(4c₂) = −131/320, c₃·0.0365³ < 0.186, c₅s < c₄.
- **Counting:** the arc joins a corner of one of the 120 triangles (vertex, face center, edge midpoint) to a point of the opposite side, so its images do bound 32 closed discs with disjoint interiors. This and the signs are the hypotheses of Lemma 2.2 (s_k = −1, K = 32), and Corollary 2.3 gives exactly D ≥ 33. Lemma 2.1 and Proposition 1.5(ii), used there, are correct.
- **Source** (arXiv version): the density "should exhibit thirty two maxima. This would correspond to Y_h(10), as shown in Fig. 18c." The paraphrase is fair; fix 4 is closer. The bibliographic data are correct. Leydold's thesis, p. 66, says what is quoted.
- **Other places:** the changes in the abstract, Corollary 1.3 and the list of new results are correct (but see fix 2). No sentence contradicts the note; 32 components respect the bound n/sin θ_n = 44.06 of Section 1.2.
- **Sheet N089:** same polynomial, constants, statement (N ≥ 32, that is, D ≥ 33) and credit; no contradiction.

## 4. Fixes

1. **Necessary.** Section 9 says that the scripts reproduce all constants and certify every inequality used in a proof; they do not contain the note. Old: `All numerical constants in this paper are reproduced` New: `This section does not concern the note on degree ten in \S\ref{sec:intro}, whose constants are exact and whose one numerical inequality is checked by hand. All other numerical constants in this paper are reproduced`
2. **Optional, recommended.** The abstract says "by a harmonic that occurs in the physics", but the note proves this only for a perturbation of it. This addition closes the gap. Old: `more than $k^2+k+1=31$.` New: `more than $k^2+k+1=31$. In fact $f$ itself is nonsingular and has exactly $33$ nodal domains. The planes of symmetry cut the sphere into $120$ triangles whose corners are a vertex, a face centre and an edge midpoint. The great circle in such a plane contains four sides of each of the three kinds and at most $20$ zeros of $f$, counted with multiplicity. Their number is odd on a side that ends at an edge midpoint, and even and at least $2$ on a side from a vertex to a face centre, since $f(t_0,\gamma t_0,1)<0$. So the three numbers are $1$, $1$ and $2$, and all these zeros are simple. A singular zero inside a triangle would have $120$ images and, by Euler's formula, give more than $120$ nodal domains; so would a nodal component inside a triangle. This contradicts Courant's bound $D(f)\le101$. So $f$ is nonsingular, and in each triangle $Z(f)$ consists of two arcs, separated by the arc above; hence $N(f)=32$.`
   Only without this addition: Old: `by a harmonic that occurs` New: `by a small perturbation of a harmonic that occurs`
3. **Optional.** After the note, "The construction" no longer points to Theorem 1.1. Old: `The construction perturbs` New: `The construction in Theorem~\ref{thm:main} perturbs`
4. **Optional.** Old: `state that the icosahedral harmonic of degree $10$ has thirty-two maxima, one` New: `use the icosahedral harmonic of degree $10$ for a density with thirty-two maxima, one`
