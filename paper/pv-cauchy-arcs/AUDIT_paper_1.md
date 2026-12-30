Curated by Paata Ivanisvili

# Paper audit 1: paper/pv-cauchy-arcs (N054)

**Verdict: ACCEPT WITH FIXES.** main.tex read: md5 686b5fb0dac4b7ab88ca74353dcc474b, commit f9a86ea29. Started 02:47 PT, finished 03:15 PT, December 30, 2026.

* No fatal issue. All theorems are true, and all proofs are complete after two small additions (N4, N11). Theorem 1.3 and the other proofs that so far only their author and the integrator had read are correct.
* Two major issues, both of credit; they do not touch any proof. **N6:** the formula of Theorem 1.1 for disjoint arcs and densities that are only integrable is Lemma 3.1 of Pritsker (2008). **N9:** existence and uniqueness for several components (Theorem 1.5(a)–(c)) follow from theorems of Solynin, Emel'yanov and Baryshnikov–Shapiro; new is only the description by plane trees.
* Seven minor changes (N1, N2, N4, N7, N8, N10, N11), two cosmetic ones (N3, N5), three new entries of the bibliography (N12). On the sheet: one major change of credit (S3), three minor (S2, S4, S6), two cosmetic (S1, S5), three entries (S7).

I did not open the report of the other auditor.

## 1. Table of all statements

I derived every statement again from the printed text. "VALID" means: true as printed, with a complete proof. "*" marks the proofs that only their author and the integrator had read (STATUS.md).

| Statement | Result | Remark |
|---|---|---|
| Theorem 1.1 | VALID | known for disjoint arcs (N6) |
| Theorem 1.2 (a), (b), (c), (f) | VALID | |
| Theorem 1.2 (d)*, (e)* | VALID | |
| **Theorem 1.3*** | VALID | every step recomputed, see 3.1 |
| Definition 1.4, Theorem 1.5 (a) | VALID WITH FIX | the set D is not described; Section 5.4 needs it (N4) |
| Theorem 1.5 (b)* | VALID | with N4 |
| Theorem 1.5 (c), (d) | VALID | wording of (c): N5; credit for (a)–(c): N9 |
| Theorem 1.5 (e), count and last sentence* | VALID | see 3.3 |
| Theorem 1.6 | VALID | |
| Theorem 1.7, Corollaries 1.8, 1.9* | VALID | |
| Proposition 1.10* | VALID | see 3.4 |
| Lemma 2.1*, Lemma 2.2, Remark 2.3 | VALID | |
| Lemmas 3.1*, 3.2*, Proposition 3.3* | VALID | |
| Section 4.1 (pull-backs) | VALID | |
| Lemmas 5.1, 5.2, Remark 5.3, Section 5.1 | VALID | |
| Lemmas 7.1, 7.2, 7.3, 7.4, 7.5(a) | VALID | |
| Lemma 7.5(b) | VALID WITH FIX | the branch of V' in Case 2 (N11) |
| Section 7.5, Steps 1 to 5 | VALID | one-sided slits are covered |
| Abstract | WRONG IN TWO PLACES | "a finite linear system decides" (N1); "infinitely many" without "up to factors" (N2) |
| Section 1.7 (literature) | TWO CREDITS WRONG | "The formula" (N6), "several components" (N9); smaller points N7, N8, N10 |

## 2. Necessary changes

Every old text occurs exactly once in the file (checked with a program). The new texts have not been compiled, because no TeX is installed here.

### N1 (minor). abstract, line 44 of main.tex

A linear system gives only the space V(E); the existence of a positive measure needs in addition a condition on signs (Theorem 1.2(a), and the text after it says so).

Old text:

```latex
A finite linear system decides whether given arcs carry a positive measure of this kind, and this measure is unique
```

New text:

```latex
The null space of an explicit finite matrix and a condition on signs decide whether given arcs carry a positive measure of this kind, and this measure is unique
```

### N2 (minor). abstract, line 44 of main.tex

As printed the sentence is false: with one measure all its multiples occur. Moreover "of this kind" meant before "with a density that is not zero almost everywhere on the arcs", which is not meant here.

Old text:

```latex
Such arcs carry infinitely many positive measures of this kind if and only if they contain the full preimage of an interval under a polynomial.
```

New text:

```latex
Such arcs carry infinitely many positive measures with vanishing Cauchy transform, no two of which are proportional, if and only if they contain the full preimage of an interval under a polynomial.
```

### N3 (cosmetic). Section 1.2, after Theorem 1.1, line 80 of main.tex

The statement has neither a proof nor a reference.

Old text:

```latex
every compact set of positive length in $[0,1]$ carries a positive solution.
```

New text:

```latex
every compact set of positive length in $[0,1]$ carries a positive solution \cite[Theorem~4(a)]{S}.
```

### N4 (minor). Theorem 1.5(a), line 130 of main.tex

The set D is not described: the properties would also hold for D together with any closed subset of E. But Step 2 in Section 5.4 claims D' = D.

Old text:

```latex
a closed set $D$, and a homeomorphism of $T$ onto $E\cup D$, compatible with the orientation of the plane, with these properties.
```

New text:

```latex
a closed set $D$, and a homeomorphism of $T$ onto $E\cup D$, compatible with the orientation of the plane, with these properties. The set $D$ is the union of the images of the closed vertical edges.
```

### N5 (cosmetic). Theorem 1.5(c), line 132 of main.tex

nu_T is one fixed measure for each T; a solution is in general only an affine image of it.

Old text:

```latex
\item[(c)] Every positive solution that fills a finite graph is $\nu_T$ for exactly one marked plane tree $T$.
```

New text:

```latex
\item[(c)] For every positive solution $\nu$ that fills a finite graph there is exactly one marked plane tree $T$ such that $\nu$ is the image of $\nu_T$ under a map $z\mapsto az+b$, $a\ne0$.
```

### N6 (MAJOR (credit)). Section 1.7, "The formula", first two sentences, line 186 of main.tex

For disjoint arcs the case of a density that is only integrable is known, too: I. E. Pritsker, How to find a measure from its potential, Lemma 3.1 (and Theorem 2.2 for the inhomogeneous equation): "All solution of the equation S_L f = 0 in L^1(L, ds) are given by the functions f = P_{N-1}/sqrt(R)", for a union L of N disjoint Ahlfors regular arcs. This is Theorem 1.1 for disjoint arcs. So "The point here is that the density is only integrable" cannot stay.

Old text:

```latex
For disjoint arcs and H\"older continuous densities Theorem~\ref{thm:formula} is classical, see the chapter on inversion formulae for arcs in Muskhelishvili \cite{Mu}. The point here is that the density is only integrable.
```

New text:

```latex
For disjoint arcs Theorem~\ref{thm:formula} is known. For H\"older continuous densities it is classical, see the chapter on inversion formulae for arcs in Muskhelishvili \cite{Mu}. For densities that are only integrable, on disjoint Ahlfors regular arcs, it is a lemma of Pritsker \cite[Lemma~3.1]{Pr}; in his proof the step from integrable boundary values to vanishing contour integrals is only indicated. Here the edges may also meet. We give all details, because Section~\ref{s:rigid} uses the lemmas of the proof, too.
```

### N7 (minor (credit)). Section 1.7, "The formula", line 186 of main.tex

For Cauchy integrals of densities in L^1, the case that is used in this paper, the representation as an A-integral is due to Ul'yanov (for the circle and for closed Lyapunov curves); see the introduction of [Ali]. The sheet mentions him, the paper does not.

Old text:

```latex
For the disc see Aleksandrov \cite{Al}, and for Cauchy integrals of finite measures Aliev \cite{Ali}.
```

New text:

```latex
For Cauchy integrals of integrable densities on the circle and on closed Lyapunov curves this is due to Ul'yanov, see the introduction of \cite{Ali}. For the disc see also Aleksandrov \cite{Al}, and for Cauchy integrals of finite measures Aliev \cite{Ali}.
```

### N8 (minor (credit)). Section 1.7, "Quadratic differentials", line 188 of main.tex

Theorem 5.1 of [MFR] is on critical measures; the statement that is quoted here, for an arbitrary measure whose Cauchy transform has a rational square, is Lemma 5.5.

Old text:

```latex
is standard, see Mart\'inez-Finkelshtein and Rakhmanov \cite[Theorem~5.1]{MFR}.
```

New text:

```latex
is standard, see Mart\'inez-Finkelshtein and Rakhmanov \cite[Lemma~5.5 and Theorem~5.1]{MFR}.
```

### N9 (MAJOR (credit)). Section 1.7, "Connected graphs", last sentence, line 190 of main.tex

The claim of novelty is not correct as it stands. Solynin (Theorem 7 of arXiv:2011.03855; for simply connected faces already in [So], with ring domains Emel'yanov 2009/2010) proved existence and uniqueness, up to Moebius maps, of a Jenkins-Strebel differential on the sphere with a given embedded graph, given lengths of the edges, and given heights and twists of the ring domains; the graph need not be connected. Baryshnikov and Shapiro ([BS, Proposition 6], after [STT, Proposition 2]) say which of these differentials belong to a positive measure. For a positive solution that fills E the complement of the critical trajectories of -(C nu)^2 dz^2 consists of one disc about infinity and of ring domains. So existence and uniqueness for several components can be derived from these theorems. New (as far as I can see) is the encoding by plane trees with free parameters. The theorem and its proof in the paper are not affected.

Old text:

```latex
New is the case of several components, that is, the vertical edges with their free lengths and the rules (T1)--(T3).
```

New text (a new paragraph):

```latex
\emph{Several components.} If $E$ is not connected, existence and uniqueness can also be derived from known theorems. Let a positive solution $\nu$ fill $E$. The trajectories of the quadratic differential $-(\cC\nu)^2dz^2$ that end at its zeros and simple poles are pieces of level lines of $U$. They form a graph on the sphere, and its faces are ring domains and one disc, which contains infinity. Conversely, take any graph on the sphere whose faces are discs and ring domains and no component of which is a cycle. Prescribe the lengths of its edges and the heights and twists of the ring domains; the only condition is that the two boundary curves of a ring domain have the same length. Then there is a quadratic differential with these data, and it is unique up to M\"obius maps. This is \cite[Theorem~7]{So2}. Solynin had proved it in \cite{So} for faces that are discs, and he attributes the extension to ring domains to Emel'yanov \cite{Em}. If only one face is a disc, and if it contains infinity, then there is a positive measure with this quadratic differential if and only if no edge of the graph is attached to a simple cycle from inside \cite[Proposition~2]{STT}, \cite[Section~6]{BS}. As far as we know, the description by plane trees with the rules (T1)--(T3) is new. Its parameters are free: every choice of positive lengths belongs to a positive solution.
```

### N10 (minor). Section 1.7, "Preimages of intervals", line 192 of main.tex

Part (E)(d) of the sheet needs compact support, and it gives a preimage up to length zero.

Old text:

```latex
On a real-algebraic curve already one positive solution forces the curve to contain a full preimage \cite[part~(E)(d)]{N054};
```

New text:

```latex
If a real-algebraic curve carries one positive solution with compact support, then it contains, up to a set of length zero, the full preimage $p^{-1}(E_0)$ of a set $E_0\subset\R$ of positive length \cite[part~(E)(d)]{N054};
```

### N11 (minor). Section 7.4, proof of Lemma 7.5(b), second paragraph, line 609 of main.tex

V' is multivalued in the complement of E. Case 2 uses that the values V'(z_k(u)), obtained by continuation down different half-lines, belong to one branch near the point a'. This is true, but it has to be said.

Old text:

```latex
and let $U'$, $V'$ be the potential of $\nu'$ and its conjugate.
```

New text:

```latex
and let $U'$, $V'$ be the potential of $\nu'$ and its conjugate. The set $\{u+iv\in O:|v-w_0|<\delta\}$ contains with every point the half-line on which $u$ grows; so it is simply connected, and $V'$ has a single-valued branch on its image under $\Psi$. We use this branch. The image contains a one-sided neighbourhood of every point of $\widehat V^{-1}(w_0)$, because $V$ is continuous up to $\mathcal L$ and no line of $D$ ends there.
```

### N12a (for N9). bibliography, line 673 of main.tex

New entry, before [EY].

Old text:

```latex
\bibitem[EY]{EY}
```

New text:

```latex
\bibitem[Em]{Em} E.~G.~Emel'yanov, \emph{A sewing theorem for quadratic differentials}, J. Math. Sci. (N.Y.) \textbf{166} (2010), no.~2, 162--166.
\bibitem[EY]{EY}
```

### N12b (for N9). bibliography, line 685 of main.tex

New entry, after [So].

Old text:

```latex
\bibitem[Ste]{Ste}
```

New text:

```latex
\bibitem[So2]{So2} A.~Yu.~Solynin, \emph{Fingerprints, lemniscates and quadratic differentials}, preprint, arXiv:2011.03855, 2020.
\bibitem[Ste]{Ste}
```

### N12c (for N6). bibliography, line 681 of main.tex

New entry, before [S].

Old text:

```latex
\bibitem[S]{S}
```

New text:

```latex
\bibitem[Pr]{Pr} I.~E.~Pritsker, \emph{How to find a measure from its potential}, Comput. Methods Funct. Theory \textbf{8} (2008), no.~2, 597--614; arXiv:1307.5457.
\bibitem[S]{S}
```

## 3. Own derivations of the main steps

I recomputed every step of the printed proofs. Here are, in my own arrangement, the arguments for the statements that so far only their author and the integrator had read. They agree with the printed proofs.

### 3.1 Theorem 1.3 (read before only by its author and the integrator)

* **The field K.** Sums and quotients of functions that are real on E are real on E, because E has no isolated points (at a common pole one takes limits along E). If f, g in K and f² + g² = 0, then f = g = 0. So K + iK is a field, the sum is direct, and conjugation A(f + ig) = f − ig is a conjugate linear automorphism. By Lüroth K + iK = C(s). Then A(s) = M(s) with a Möbius map M, and the values of s on E are fixed points of x ↦ conj(M(x)). There are infinitely many, so this map is a reflection. This gives K = R(p). Each point is needed, and each is in the text.
* **Orders.** From ord_z(p*ω) + 2 = e_z(ord_{p(z)}ω + 2) and the order −2 of F₁²dz² at infinity: b dx² has the order −2 at p(∞), so all points over p(∞) have the order −2, and only infinity has it. If p(∞) were not real or infinite, the conjugate point would give finite points with the order −2. So p is a polynomial after a real Möbius map, and b ~ (m/q)²x⁻².
* **No odd point off the real line.** Over such a point and its conjugate all ramification indices are even. This gives Σ(e_z − 1) ≥ q/2 + q/2 = q, but the sum over all finite points is q − 1.
* **Sign of the constant.** bR₀ = c·r₁² with c > 0, because b and R₀ are positive near +∞. Hence b = Q₀²/R₀ with deg R₀ = 2 deg Q₀ + 2, and b < 0 only in E₀. So p(E) ⊂ E₀.
* **E is the whole preimage.** C∖p⁻¹(E₀) is connected (every component is mapped onto C∖E₀, so it is unbounded). There F₁ = F₀(p)p′, both being m/z + … . The right side changes its sign across p⁻¹(E₀), and F₁ is continuous off E.
* **The space V(E).** If Q ∈ V(E), then Q/Q₁ = a(p) with a real rational a, and (𝒞ν_Q)²dz² is the pull-back of (aQ₀)²/R₀ dx². Its orders at finite points are at least −1, so those downstairs are, too, and aQ₀ is a polynomial, of degree at most n₀ − 1 by the behaviour at infinity. Conversely every real polynomial of this degree gives an element of V(E). So dim V(E) = n₀. *Second way*, if no critical point of p lies over an end point of E₀: then ρ₀(p) = κρ with a constant κ ≠ 0, so Q ∈ V(E) means that κQ/p′ is real on E, hence κQ = a(p)p′ with a real rational a. A pole of a(p) has at least the order e_z, and p′ vanishes only of the order e_z − 1; so a is a polynomial, and deg Q ≤ q·n₀ − 1 gives deg a ≤ n₀ − 1.
* **Numerical test.** I computed the null space of the linear system in Theorem 1.2 for preimages of 2, 3, 2, 2, 2 intervals under z², z³, z³ − 3z + 1, z³ + z, z⁴ + 0.3z (4, 9, 6, 6, 8 arcs). The dimensions are 2, 3, 2, 2, 2, as Theorem 1.3 says. After a rotation of one of the four segments for z² by 0.1 about its centre the dimension is 0.
* **Signs.** Across every zero of R₀ the function ρ₀₊ gets the factor i. So i/ρ₀₊ = (−1)^{n₀−i}/|ρ₀| on (α_i, β_i), and a real polynomial of degree at most n₀ − 1 with these signs has one zero in every [β_i, α_{i+1}] and a positive leading coefficient.
* **Degenerate cases.** l_i = β_i or l_i = α_{i+1} is allowed. Then the density vanishes at an end point of E₀, and the measure still fills E. For dim V(E) = 1 the theorem claims only uniqueness, which is trivial.

### 3.2 Theorem 1.5(b), Section 5.4 Step 2

The map that glues the two folded combs is conformal off E ∪ D, continuous on the sphere and conformal across the edges, because (𝒞ν)²dz² corresponds to dW² on both sides. The finite set of the remaining points is removable, so the map is az + b. This needs that D corresponds to D′, that is, that D has no points besides the vertical edges and their ends (N4).

### 3.3 Theorem 1.5(e), last sentence

Suppose N ≥ 2 and dim V(E) ≥ 2. By Theorem 1.3 E = p⁻¹(E₀) and ν_T = p*ν₀, and 𝒞ν₀ has a zero l in a closed gap [b, a′] of E₀. At a point of multiplicity e over b the order of F² is e − 2 if l ≠ b, and 3e − 2 if l = b. The second is positive, and no zero of Q lies on E; so l ≠ b, and also l ≠ a′. From a point over l a line goes down over [b, l]. By hypothesis it ends at an inner point w′ of an arc. There e ≥ 2 and e − 2 = 0, so e = 2, and the two lifts of [b, l] at w′ give two lines that end at w′. This contradicts the hypothesis that the 2N − 2 end points are different. So dim V(E) = 1, and E determines ν_T up to a factor.

### 3.4 Proposition 1.10

The left side of (1.2) is real-analytic on every arc. For a solution it vanishes ν-almost everywhere, that is, on a set of positive length of every charged arc, so everywhere. This gives ν ∈ N(E). For ν′ ∈ N(E) the quotient r = 𝒞ν′/𝒞ν₁ satisfies the mirror equation (7.4), which uses only the linear equation. If θ_a − θ_b is an irrational multiple of 2πm, then r̂, a power series in e^{−W/m}, has infinitely many periods. So it is constant, and the constant is real by (7.4).

### 3.5 Section 7 (Theorem 1.7)

I checked every step again: the symmetry (Lemma 7.1), the finiteness of D with s + l ≤ n − 1 in (7.2), the pairing (7.3), the invariance of H under R almost everywhere (Lemma 7.5(a): two reflections give a real period of r_t, so r_t is constant) and outside a finite set (Lemma 7.5(b), with N11), and the construction of p from the elementary symmetric functions of the points Ψ(W + it), t ∈ R. Slits of O that exist on one side only cause no trouble: the claim in Step 2 is needed only for symbols (v, ±) that exist, and in the first case (v₀, +) exists by invariance.

## 4. References and credits

Authors, title, journal, volume, pages and year of all items with a DOI agree with the DOI registry. ([Mu] and [Ste] are books; [N054], [S] and [L] are records of the project.)

| Item | Opened | Quoted statement and credit |
|---|---|---|
| [Mu] inversion formulae for arcs | no | agrees with the quotation on the sheet; but Pritsker is missing (N6) |
| [Sa] | abstract | right: o(1/λ), rectifiable Jordan curve, A-integral |
| [Al], [Ali] | introduction of [Ali] | right; Ul'yanov is missing (N7) |
| [MFR] | yes | the quoted statement is Lemma 5.5; Theorem 5.1 is on critical measures (N8) |
| [STT], [BS] | yes | right. They also say which rational functions belong to a positive measure ([STT, Proposition 2]; [BS, Proposition 6], in the arXiv version Proposition 1). The paper does not mention this (N9) |
| [Str], [So] | no; [So] as quoted in arXiv:2011.03855 | incomplete (N9) |
| [Ta] with Erratum | no | the report of [OP] about it agrees with the paper |
| [OP] Theorem 3, Remark 2 | yes | right |
| [Bi], [B] | yes | right |
| [CER] Section 2 | yes | right: by Stahl's theorem an arc with this property is a segment |
| [MPV], [EY], [JN] | no | the quotations agree with those on the sheet |
| [Ca], [CMM], [Ste] | no | standard facts, used correctly |
| [S] Corollary 1.1(a), Theorem 4(a); [L] | yes | right |
| [N054] parts (A), (B), (C), (E) | yes | right, but (E)(d) is quoted without two of its hypotheses (N10) |

### 4.1 The formula (N6)

I. E. Pritsker, *How to find a measure from its potential*, Comput. Methods Funct. Theory 8 (2008), 597–614, arXiv:1307.5457. Let L be a union of N disjoint Ahlfors regular arcs, R the product of the z − a_j and z − b_j, and S_L the principal value operator with the truncation |t − z| ≥ ε. Lemma 3.1 (verbatim): "All solution of the equation S_L f = 0 in L¹(L, ds) are given by the functions f = P_{N−1}/√R, where P_{N−1} ∈ C_{N−1}[z]." This is Theorem 1.1(a), (b) for disjoint arcs.

His proof says that √R·C_L f has integrable boundary values, which agree from both sides, and that contour integrals vanish "in the usual way". Integrable boundary values alone would not be enough. But the step can be completed: L lies on a chord-arc curve Γ; C_L f belongs to the Smirnov classes E^p, p < 1, on both sides of Γ (outside with the obvious change at infinity); on Γ∖L at the distance d from an end point |√R·C_L f| ≤ C d^{−1/2}, so the boundary values are integrable on all of Γ; by Smirnov's theorem the function belongs to E¹ on both sides, and since the boundary values agree, it is entire. So the lemma is correct. What the paper adds is the case of edges that meet, and a complete proof.

### 4.2 Several components (N9)

A. Yu. Solynin, *Fingerprints, lemniscates and quadratic differentials*, arXiv:2011.03855, Theorem 7 (verbatim): "For every at most doubly connected modulated graph G = {V, E, F, W, H, T} embedded into C̄ there exists a Jenkins-Strebel quadratic differential Q(z)dz² on C̄, the critical modulated graph of which is homeomorphic to G on C̄. Furthermore, Q(z)dz² is defined uniquely up to a Möbius automorphism of C̄." W are the lengths of the edges, H and T the heights and twists of the ring domains; the two boundary walks of a ring domain have the same length. Solynin refers to Theorem 1 of [So] for simply connected faces and to E. G. Emel'yanov for ring domains. Of Emel'yanov's paper I read only the abstract.

*Why this contains existence and uniqueness.* Let ν be a positive solution that fills E, and q = −(𝒞ν)²dz². The trajectories of q lie on the level lines of U, and infinity is the only double pole. So the critical trajectories form a compact graph; its complement consists of one disc about infinity and of ring domains. *Uniqueness:* graph, lengths, heights and twists can be read off from the folded comb, so from T. Hence T determines q up to maps az + b, and q determines ν, because at most one positive measure belongs to q [BS, Theorem 6; arXiv version Theorem 3]. *Existence:* the comb of T, glued along the pairing, is a sphere with a level function and with such a graph; the differential of Theorem 7 belongs to a positive measure, because no edge is attached to a simple cycle from inside. This is what (T1) expresses.

So Theorem 1.5(a)–(c) is a new description of these measures, not a new theorem on existence or uniqueness. The proofs in the paper are correct and do not depend on this. Parts (d), (e) and the other main theorems are not affected. In two short searches I found no earlier statement of Theorems 1.2, 1.3, 1.6 and 1.7.

## 5. The sheet N054, items (J) and (L)

(J)(a) to (e) are Theorems 1.1, 1.2, 1.3, 1.5 and 1.6 of the paper; (L)(a) to (d) are Corollary 1.9, Theorem 1.7, Corollary 1.8 and Proposition 1.10; (R1)–(R3) are (T1)–(T3). The announcement (L)(e) is not in the paper and is marked as not yet checked twice. I compared every sentence. The statements and the short proofs are correct and agree with the paper. All keys that are cited in the novelty paragraph are in the bibliography. The following sentences have to change.

### S1 (cosmetic). header, "Our progress", line 38 of problem.tex

As N1.

Old text:

```latex
For given arcs a finite linear criterion decides whether a positive solution fills them.
```

New text:

```latex
For given arcs the null space of a finite matrix and a condition on signs decide whether a positive solution fills them.
```

### S2 (minor). paragraph after (L)(e), line 222 of problem.tex

The sentence suggests that solutions with finitely many gaps are decided. They are not: (J)(b) decides only for given subarcs, and here the number and the end points of the subarcs are unknown. Section 1.6 of the paper has the right formulation.

Old text:

```latex
whether they carry a solution with infinitely many gaps if $\dim N(E)\ge2$.
```

New text:

```latex
whether they carry a solution that charges all of them and does not fill them, if $\dim N(E)\ge2$.
```

### S3 (MAJOR (credit)). "Novelty and credit for (J), (L) and (E)(d)", line 282 of problem.tex

As N9.

Old text:

```latex
New is the case of several components: the vertical edges, their free heights, and the rules (R1)--(R3). Quadratic differentials with a given weighted graph are treated by Strebel \cite{Str84} and Solynin \cite{Sol09}.
```

New text:

```latex
For several components existence and uniqueness can be derived from known theorems, too: for every graph that is embedded in the sphere with discs and ring domains as faces, and for given lengths of the edges and given heights and twists of the ring domains, there is exactly one quadratic differential up to M\"obius maps (Solynin \cite{Sol09}, Emel'yanov \cite{Em10}, see \cite[Theorem~7]{Sol20}; compare Strebel \cite{Str84}), and it is known which of them belong to positive measures \cite[Section~6]{BaSh21}. In that description the lengths have to satisfy one equation for every ring domain. New, as far as we know, is the description by plane trees with the rules (R1)--(R3), in which all parameters are free.
```

### S4 (minor (credit)). "Novelty and credit for (J), (L) and (E)(d)", second sentence, line 282 of problem.tex

As N6.

Old text:

```latex
For H\"older continuous densities on disjoint arcs the formula in (J)(a) is classical (Muskhelishvili \cite{Mus53}).
```

New text:

```latex
On disjoint arcs the formula in (J)(a) is known: for H\"older continuous densities it is classical (Muskhelishvili \cite{Mus53}), and for integrable densities on Ahlfors regular arcs it is a lemma of Pritsker \cite[Lemma~3.1]{Pri08}.
```

### S5 (cosmetic). list of the answered points, "Positive measures without atoms on finitely many arcs", line 366 of problem.tex

As N1.

Old text:

```latex
There is a finite linear criterion for given arcs, and the solution is unique
```

New text:

```latex
There is a criterion for given arcs (the null space of a finite matrix and a condition on signs), and the solution is unique
```

### S6 (minor). list of the open points, "A test for given real-analytic arcs in all cases", line 377 of problem.tex

As S2.

Old text:

```latex
whether there is a solution with infinitely many gaps that charges all arcs of $E'$.
```

New text:

```latex
whether there is a solution that charges all arcs of $E'$ and does not fill $E'$.
```

### S7a (for S3). bibliography, line 459 of problem.tex

Two new entries, before Sol09.

Old text:

```latex
\bibitem{Sol09}
```

New text:

```latex
\bibitem{Em10} E.~G.~Emel'yanov, \emph{A sewing theorem for quadratic differentials}, J.\ Math.\ Sci.\ (N.Y.) \textbf{166} (2010), no.~2, 162--166.
\bibitem{Sol20} A.~Yu.~Solynin, \emph{Fingerprints, lemniscates and quadratic differentials}, preprint, arXiv:2011.03855, 2020.
\bibitem{Sol09}
```

### S7b (for S4). bibliography, line 452 of problem.tex

New entry, before Sal89.

Old text:

```latex
\bibitem{Sal89}
```

New text:

```latex
\bibitem{Pri08} I.~E.~Pritsker, \emph{How to find a measure from its potential}, Comput.\ Methods Funct.\ Theory \textbf{8} (2008), no.~2, 597--614; arXiv:1307.5457.
\bibitem{Sal89}
```

## 6. Optional improvements

1. **Title.** "with vanishing principal value Cauchy transform" would be more exact: the Cauchy transform itself does not vanish off the arcs. The companion paper [S] has these words.
2. **Theorem 1.3.** Add an example that shows that n₀ and p depend on E only: for E = {z : z² ∈ [1, 2] ∪ [3, 4]} the set lies on the real line, and dim V(E) = 4 with p(z) = z, not 2 with p(z) = z².
3. **Proof of Theorem 1.3.** m is the mass of ν₁ in Section 4.2 and the mass of ν₀ in the theorem. Write m₁ in the proof.
4. **Letters.** R is a product, a radius and the group of Section 7; Σ is a homeomorphism, a circle and a half-strip. Other letters for the group and the half-strip would help.
5. **Section 7.5, Step 2.** Name the levels u₀ that are left out: the values of U at the end points of the lines in D and of the gaps and at the points of Z, and the one-sided upper limits of H at the points of B₁.
6. **Section 1.3.** One numerical example of the matrix M(E) would help the reader. For the preimage of [4, 5] ∪ [7, 9] under z³ − 3z + 1 (six arcs, a matrix with 12 rows) the null space has dimension 2.
7. **Theorem 1.5.** A figure with a tree, its folded comb and the arcs, for N = 2 (six edges).
