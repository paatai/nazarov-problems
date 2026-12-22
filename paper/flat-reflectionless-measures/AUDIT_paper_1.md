Curated by Paata Ivanisvili

# Paper audit 1: `paper/flat-reflectionless-measures` (problems N051 and N052(b))

**Object:** `main.tex`, md5 5d2149ab82bd61e9a1d5584308251f6f at the start and at the end; 15 pages. Started 22 December 2026, 02:03 PT; finished 22 December 2026, 02:31 PT.

- **Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 11.**
- All proofs are complete and correct. The fixes concern one missing hypothesis (μ ≠ 0), small imprecisions, and credit.
- Fixes: `code_audit1/fixes.diff` (`patch -p1` inside the paper folder). Tested on a copy: 15 pages, three runs, no warnings, no overfull or underfull boxes.
- Separate and optional: `code_audit1/optional_dimension_one.diff`, a new Section 8.4 with a complete proof that for n = 1 the answer is yes in every dimension d ≥ 2. **It needs a second check before it is used.** It can be applied before or after `fixes.diff` (tested; 17 pages, no warnings).
- The files of the other auditor were not opened. (A listing of the first lines of all `fixes.diff` files in the repository showed the line `--- a/main.tex` of his diff, nothing else.)

## 1. Statements that had not been checked twice

| Statement | Verdict | What was checked |
|---|---|---|
| **Section 8.3**: an n-AD-regular reflectionless measure with support in an affine (n+1)-plane H is flat | **proof complete and correct** | the vector x−y lies in the direction space of H, so (1.1) and (1.2) are the same in H; a Lipschitz function f on H extends by f(π_H x)θ(dist(x,H)); the integral over the support does not change; by (2.3) the pairing does not depend on the centre of the balls, so H may be moved through 0; Theorem 1 with d = n+1 ≥ 2. For n = d−1 it is Theorem 1 itself |
| Lemma 3.1 for two arbitrary planes | **proof complete and correct** | the n+1 points and their quantitative independence; both cases t ≥ t_0 and t < t_0; the bound of the affine map at the points p_i. The form used in Lemma 5.1(c) follows for \|y\| → ∞: \|θ·ν′\| ≤ Ct for all unit θ ⊥ ν |
| Lemma 3.4 and Corollary 3.5 with the factor ½ on [r/4, r] | **proof complete and correct** | see Section 2 |
| Section 1.3: the two classes of Chen–Liu–Liu follow from Theorem 3 | **correct** | plane at the mean height, then \|v(x)−v(y)\|² ≤ (2R)^{n+1}\|v(x)−v(y)\|²\|x−y\|^{−n−1} |
| Section 8.2: the examples \|x_1x_2\| and \|Re(x_1+ix_2)^{3/2}\| | **correct** | (∂_1u−i∂_2u)² is −(x_1+ix_2)², respectively (9/4)(x_1+ix_2), so it is holomorphic across the edge; no mass on the edge; rays at 60°, 180°, 300°; mass r^{d−1/2}. Also tested numerically |

## 2. The points named in the task

- **Lemma 3.4.** δ_j > 0, because E(0,s_j) ≤ 4^{(n+2)/2}E(0,1). p_j → 0. The weak limit of h_jμ_j has an L² density. In (3.8) the factor ρ^{−n}·ρ^{n+1} is right, and the denominators are bounded below on Σ_j and on {|x″| ≤ ρ/8}. Order of the limits: j → ∞, then ρ → 0, then N → ∞. The finite energy of h follows from (3.9) and Fatou. All tests have mean value zero for μ_j. The tail N^{−1/2} is uniform in j. The growth R^{n+3/2} is below R^{n+2}, so Lemma 2.4 gives an affine h. The last step gives E(0,s) = o(δ_j) for all s in [1/4,1], so the case s = r is included. **Correct.**
- **Lemma 5.1(d)–(g).** (d) Lipschitz constant 1/√99 < 1/9; |y| ≤ δ_1/19; the point q′ exists because e(y,t)·e_0 ≥ 1−1/800; y′ stays in the ball of radius δ_1/10; no hole is possible. (e) N steps with the error κ(s_N)s_N, uniform in the centre. (f) κ < m_1/(1+m_1) suffices. (g) v^± are subharmonic; scaling factor s^{1−d}; uniform convergence also in the strip |z·e| ≤ κ(s); both limits are m∫χ over e^⊥, bounded below; the ratio argument is valid also where a^+ or a^− might vanish. **Correct.** The constants depend only on d, c_0, C_0, as Section 6 needs.
- **Section 8.3.** See Section 1. **Correct.**

## 3. The rest of the proofs (each line checked)

- **Section 2.** (2.2), (2.3) and the agreement of (1.2) with the pairing of [JN19, Section 2.3] (smooth cut-off there, sharp one here). Lemma 2.1 (fix 2), Lemma 2.2, Lemma 2.3 (sign of e), Lemma 2.4 (the decay |x|^{−n−2}, density of test functions), Lemma 2.5 (the shells; approximation of ψ/H).
- **Section 3.** Lemma 3.2 (factor R^{n+3}), Lemma 3.3 (the identity with s, t; the inner integral over y has to be taken first in τ, as in the text), proof of Theorem 3.
- **Section 4.** λ(φ) does not depend on E; the vector A; the three terms of ∇u; the error ε(1+log(1/ε)); the limit J_ε → Σ_i(λ(X_i)_i−A_i∫X_i dμ) = 0; uniqueness; facts (a)–(c).
- **Section 5.** Lemma 5.2 (the hole, Σ_k s_k^{−d} ≤ 2t^{−d}, density theorem, projection of S), Lemma 5.3.
- **Section 6.** Steps 1–3: s_j is an infimum, which gives both inequalities; F is invariant under rescaling; y_j′ → 0 inside a fixed ball; |∇v_∞(0)|² = M.
- **Section 7.** (7.1)–(7.5), positivity of h and D, N ≤ 1, N(0+) = 1, the equality case, translation invariance, dim V^⊥ = 1.
- **Corollary 2.** [JN19, Proposition 3.1] and the definition of the cubes (closure of 3Q) agree with the source; the reduction to uniform rectifiability is quoted there from [DS93, Corollary 2.10 of Chapter 1].

Independent tests (not part of any proof): `code_audit1/identities_check.py`, all passed.

## 4. Claims, credit, literature

- The abstract, the introduction and the theorems claim no more than the sheets N051 and N052, except Section 8.3, which has a complete proof. Novelty is claimed only for Theorem 1, d ≥ 3, "as far as we know".
- **Sources opened and found as cited:** [JN19] (Question 1.2(b) word for word, Section 2.3, Proposition 3.1), [JN14] (Proposition 8.5, Lemma 9.2, Section 10), [Tol26] (Question 4.10; the quotation is word for word), [Tol25] (Section 1), [CLL26] (Definition 2.1, Theorems 1.1–1.3), [UR26] (Lemma 3.3, Proposition 6.3, Theorem 6.4, date of release), [Rod16] (Theorem 1.1), [TT12] (Lemma 6.1), [Vih96] (proof of Theorem 5), [NToV14] (definition and theorem). Not opened: [DS93], [Mat95], [CRS10]; the statements used are standard. Bibliographic data compared with Crossref and arXiv: right.
- **Search on 22 December 2026** (arXiv: reflectionless measures, stationary and two-valued harmonic functions, flat measures and Riesz transforms): no other proof of Theorem 1 was found; one closer reference for Theorem 4 (fix 7).

## 5. Issues and replacements (all MINOR)

Every old text occurs exactly once in `main.tex`.

### 1. Zero measure
With the definition as printed, μ = 0 is AD-regular (there is no x ∈ supp μ), and the sentence "such a measure is not zero" is false. Then Theorem 1 and the uniqueness in Proposition 4.1 fail for μ = 0. The definition and the class 𝓡 need μ ≠ 0.

Old:
```latex
A measure $\mu$ is \emph{$n$-Ahlfors--David regular}
```
New:
```latex
A measure $\mu\ne0$ is \emph{$n$-Ahlfors--David regular}
```

Old:
```latex
Since all $r>0$ are allowed, such a measure is not zero and its support is unbounded.
```
New:
```latex
Since all $r>0$ are allowed, the support of such a measure is unbounded.
```

Old:
```latex
for the set of all measures on $\R^d$ that satisfy \eqref{eq:AD} with these constants and are reflectionless.
```
New:
```latex
for the set of all measures $\mu\ne0$ on $\R^d$ that satisfy \eqref{eq:AD} with these constants and are reflectionless.
```

### 2. Null sets in two limits (Lemmas 2.1 and 3.4)
For n = d−1 the set {|x−y| = ρ} is a null set of μ×μ, but in higher codimension this can fail for single values of ρ. Example with n = 1, d = 4: two circles about 0 in orthogonal planes have constant mutual distance. The text gives no reason why this cannot happen for the limit measure of Lemma 2.1. At most countably many ρ are bad, and a sequence ρ → 0 is enough. In Lemma 3.4 the limit measure is flat, so the set is null; one has to say that no mass concentrates there.

Old:
```latex
On the complement the integrand is bounded and it is continuous outside a null set of $\mu\times\mu$.
```
New:
```latex
On the complement the integrand is bounded, and for all but countably many $\rho$ it is continuous outside a null set of $\mu\times\mu$.
```

Old:
```latex
no mass concentrates near the boundary of $B_N\times B_N$.
```
New:
```latex
no mass concentrates near the boundary of $B_N\times B_N$ or near $\{|x-y|=\rho\}$.
```

### 3. Section 8.2: where the lower bound is used
The list in the text is incomplete. The lower bound is also used in Lemmas 2.2 and 2.5 and in the whole of Section 3.

Old:
```latex
In the proof of Theorem~\ref{th:main} the lower bound is used for the Lipschitz bound of the potential, for the compactness of the class $\cR$, and in Lemma~\ref{le:negligible}.
```
New:
```latex
The lower bound is used in almost every step of the proof of Theorem~\ref{th:main}, in particular for the compactness of the class $\cR$, for the improvement of flatness, for the Lipschitz bound of the potential, and in Lemma~\ref{le:negligible}.
```

### 4. Section 1.3: hypotheses of Chen, Liu and Liu
Their Definition 2.1 includes the L²(μ) bound of the truncations. In their graph theorem (Theorem 1.2) the density satisfies 0 < c_0 ≤ a ≤ C_0, so there the lower bound does hold at small scales; only their Theorem 1.3 does without it.

Old:
```latex
Chen, Liu and Liu \cite{CLL26} (unrefereed preprint) proved, for every $n$, that a reflectionless measure is flat if it coincides
```
New:
```latex
Chen, Liu and Liu \cite{CLL26} (unrefereed preprint) proved, for every $n$, that a reflectionless measure whose Riesz transform is bounded in $L^2(\mu)$ is flat if it coincides
```

Old:
```latex
and whose density is an $L^2$ perturbation of a constant. They do not assume the lower bound in \eqref{eq:AD} at small scales. For AD-regular measures these statements follow
```
New:
```latex
and whose density is bounded above and below and is an $L^2$ perturbation of a constant. In the first case they do not assume the lower bound in \eqref{eq:AD} at small scales. For AD-regular measures both statements follow
```

### 5. Section 8.1: credit
Only the constancy of the square is in [JN14] (Lemma 9.2, resolvent identity). The end of their proof is different (tangent measures, Section 10). Rodiac uses the same holomorphic function.

Old:
```latex
This is the argument of \cite{JN14} in other words.
```
New:
```latex
That $p-iq$ is constant is \cite[Lemma~9.2 of the arXiv version]{JN14} in other words; see also \cite{Rod16}.
```

### 6. Section 1.3: credit for the growing factor
The factor 2^{γℓ}, 0 < γ < 1/2, is also in [UR26, Proposition 6.3 and Theorem 6.4].

Old:
```latex
A factor that allows the flatness to grow slowly at large scales, as in \eqref{eq:calE} below, was used by Caffarelli, Roquejoffre and Savin \cite{CRS10} for nonlocal minimal surfaces.
```
New:
```latex
A factor that allows the flatness to grow slowly at large scales, as in \eqref{eq:calE} below, is also used in \cite{UR26}; before that, it was used by Caffarelli, Roquejoffre and Savin \cite{CRS10} for nonlocal minimal surfaces.
```

### 7. Section 1.3: a closer reference for u constant on the support
Cheng and Wang study functions u ≥ 0 with (1.4) and u = 0 on supp μ. Their Proposition 6.11 (version 1, read) says that such a function, homogeneous of degree one, is m|x·e|.

Old:
```latex
\cite[Lemma~6.1]{TT12} and the monotonicity of the frequency function, which they also use.
```
New:
```latex
\cite[Lemma~6.1]{TT12} and the monotonicity of the frequency function, which they also use; see also Cheng and Wang \cite[Proposition~6.11 of the first version]{CW25}.
```

Old:
```latex
\bibitem{DS93}
G.~David
```
New:
```latex
\bibitem{CW25}
L.~Cheng and L.~Wang, \emph{A regularity theory for stationary two-valued harmonic functions}, preprint, 2025, arXiv:2503.23318.

\bibitem{DS93}
G.~David
```

### 8. Section 1.5
"|∇u|² is not subharmonic" is true in general, not always. (For n ≤ d−2 add a constant vector to ∇u, for example by a far away mass.) The statement of Section 8.3 is a result for n ≤ d−2 and should be mentioned here.

Old:
```latex
The question of Jaye and Nazarov stays open for $2\le n\le d-2$ if no blow-down is close to an $n$-plane. There the potential $|x|^{1-n}$ is not harmonic, and $|\nabla u|^2$ is not subharmonic.
```
New:
```latex
The question of Jaye and Nazarov stays open for $2\le n\le d-2$ if no blow-down is close to an $n$-plane. (If the support lies in an $(n+1)$-plane, the answer is yes; see Section~\ref{ss:codim}.) There the potential $|x|^{1-n}$ is not harmonic, and in general $|\nabla u|^2$ is not subharmonic.
```

Old:
```latex
\subsection{Where the codimension enters}
```
New:
```latex
\subsection{Where the codimension enters}\label{ss:codim}
```

### 9. The case n = 1, d ≥ 3 is not mentioned
Section 1.3 speaks of d = 2 and of 2 ≤ n ≤ d−1, Section 1.5 of 2 ≤ n ≤ d−2. [JN14] treats the plane only; Tolsa states the case n = 1 as known, with this reference. A complete proof for every d is in the optional diff, see Section 6.

Old:
```latex
For $2\le n\le d-1$ the question was open.
```
New:
```latex
For $n=1$ Tolsa \cite[Section~4]{Tol26} states the answer as known, with a reference to \cite{JN14}; the proof there is written for the plane. For $2\le n\le d-1$ the question was open.
```

### 10. Abstract
"Only classical potential theory" does not fit the improvement of flatness (compactness, the operator (−Δ)^{1/2}).

Old:
```latex
The proof uses only classical potential theory. The main point is
```
New:
```latex
The proof of the main theorem uses only potential theory and a compactness argument. The main point is
```

### 11. Unused macros
Cosmetic: \cS and \tr are never used.

Old:
```latex
\newcommand{\cS}{\mathcal{S}}
```
New:
```latex
% (deleted)
```

Old:
```latex
\DeclareMathOperator{\tr}{tr}
```
New:
```latex
% (deleted)
```

## 6. Optional addition (needs a second check)

**Statement.** Let d ≥ 2, and let μ be a 1-AD-regular measure on ℝ^d that is reflectionless for the 1-dimensional Riesz transform. Then μ is flat. For d = 2 this is contained in Theorem 1. With it the open range in Section 1.5 is exactly 2 ≤ n ≤ d−2.

**Idea.** By Melnikov's identity the triple integral of the squared Menger curvature c(x,y,z)², x near a point of the support, y, z in a ball of radius R, equals ∫φ|q|²+2∫F·q up to O(1). The first term is bounded by Lemma 2.2. The second is bounded uniformly in R, because μ is reflectionless: F is a test field, and only its mean value and boundary terms remain. (Without this property one gets log R, for example for two crossing lines.) So ∬c(x,y,z)² dμ dμ < ∞ for some x in the support; hence the blow-downs at x lie on a line, and Theorem 3 applies.

**To attack first:** Step 2 (the error O(1) between K and K_ε, where F has Lipschitz constant 1/ε near the origin) and Step 4 (the three sets near the diagonals). The identities were tested in `code_audit1/optional_n1_check.py`. The left-out report `constructor_A2.md` does not contain this statement; no written proof for d ≥ 3 was found.

## 7. House style

Author line, pdfauthor and the Acknowledgments sentence are as required; no other names, no internal words. References and labels are right. A copy of the original compiles without warnings.

## 8. Files

| File | md5 |
|---|---|
| `code_audit1/fixes.diff` | a80911ba0b750c9af6dc9b5b3905d0ed |
| `main.tex` after `fixes.diff` | ad32f18e1c2c182d66763bcc46cbb88e |
| `code_audit1/optional_dimension_one.diff` | 280ea6a7095dd39c3b451872c3f55bf1 |
| `code_audit1/identities_check.py`, `.log` | 670486eb6159dd132f33de121f0a5a33 |
| `code_audit1/optional_n1_check.py`, `.log` | 5a92d6a90761c7e2df1e3504aa1bf6dc |
