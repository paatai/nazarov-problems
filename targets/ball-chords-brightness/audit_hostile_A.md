Curated by Paata Ivanisvili

# Hostile audit A: `targets/ball-chords-brightness/constructor_A.md`

Audited file: version 2, md5 5474f02ba8b419a8f3e02fb14b0c1e31 (22 December 2026, 07:10 PT). Version 1, md5 4fb66dbdac9caceb9272611837c5e14c, was read first; Sections 3–7.2 are byte for byte the same in both versions
(compared by me; md5 of that part 540f21adc42c3115e5f3501c0cff121e). No `blind_*` file was opened. My verification of (7.2), (7.3) and its first controls were written and run before I opened `code_A/`; my check of Table 1 was written afterwards.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (constant chords through $o$ and constant brightness, $\mathbb R^3$) | **VALID** |
| Theorem 2 (constant plane sections through $o$ and constant brightness, $\mathbb R^3$) | **VALID** |
| Proposition 3 ($\varphi\in C^3(S^{d-1})$ odd, $d\ge3$) | **VALID** |
| Theorem 4, near a ball, $\frac{d-1}2<k\le d-1$ | **VALID** |
| Theorem 4, explicit ball condition for $k=d-1$ | **VALID** |
| Theorem 1 answers [RYZ12, Question 13] | **YES**, exactly as printed |
| Text for the sheet (Section 12) | **VALID WITH FIXES**: one credit (F1), two technical points (F2, F3); see Section 8 |
| Novelty | Theorems 1, 2, 4, Proposition 3: **NEW AS FAR AS I CAN TELL**; the text of Gardner's book itself could not be checked (Section 6) |

No gap was found and no repair was necessary in the proofs.

## 2. Theorems 1 and 2, line by line

**Regularity (first point of attack).** Every use of a derivative is justified for a general convex body.
* Lemma 1(a). $1/\|\theta_0+y\|_K$ is semiconcave; so are $\rho_K$, $\rho_K^2$ (and $\rho_K^k$, needed in 7.4). With (H1), $\rho_K^p=2-\rho_L^p$ is semiconcave and semiconvex, so $C^{1,1}$. This uses only (H1), not (H2).
* Lemma 1(b). Cauchy's formula and injectivity of the cosine transform on even finite measures give $S_K+S_L=2r^2\sigma$; so $S_K\le2r^2\sigma$ has a bounded density. This uses only (H2).
* Lemma 1(c), (d). $N$ is Lipschitz and onto; $m\ge c>0$ gives that $N^{-1}$ maps null sets to null sets; $s_K>0$ a.e. follows from $|N(N^{-1}\{s_K=0\})|=0$. In (d) the area formula needs that $N^{-1}(n)$ is one point for a.e. $n$ (true, $h_K$ is differentiable a.e.);
  $N(E)$ is a Suslin set, so it is measurable, and (3.3) extends to it. Both fundamental forms and (3.2) re-derived.
* Lemma 3: $F\in C^{1,1}$, the inequality holds a.e., and the maximum principle is that for weakly subharmonic functions. Lemmas 4, 5, 7(b): coarea formula and integration by parts for $C^{1,1}$ and Lipschitz functions. Lemma 6 uses $h_K$ only through $h\ge\rho$.
* The point $\theta$ in Lemma 6: $\tilde N^{-1}(E)$ has positive measure because $s_L>0$ a.e.; the exceptional sets at $\theta$, $N(\theta)$, $\tilde N(\theta)$ are null because preimages of null sets under $N$, $\tilde N$ are null. So all a.e. statements hold there at the same time.

**The other steps.** Lemma 2, (3.4): correct. Lemma 3: maximum at $1+x=Q/9$ for $Q\ge9$, $\eta$ continuous at $9$. Lemma 4: correct, and sharp for $k\log(1+z)$ on a half sphere. Lemma 5: both cases correct. Lemma 6: $A<1\Rightarrow a<1\Rightarrow\theta\in\Omega$, so (4.1) may be used at $\theta$;
$W/\tilde t$, $J_1$, $J_2$, (5.2)–(5.5) re-derived. Lemma 7(a): correct. Lemma 7(b): rearrangement, (6.1) (only at points with $v'>0$, where $\mu(v(t))=2\pi(1-t)$), comparison function, integration by parts and the weighted inequality are correct; the boundary terms vanish because $Y^+=O(1-t)$.
Lemma 8, the cases $1<Q\le\frac94$, $1<Q\le\frac{100}{81}$, $Q\ge80$: algebra followed, all numbers checked (Section 3).

## 3. The inequality proved by computation (second point of attack)

**My program** `code_audit_A/verify_ineq.py` was written from (7.2), (7.3) alone, in ball arithmetic (Arb, `python-flint`; all roundings outward). It does *not* use the relaxation (5.4) with the number $\mu$: $f_p(a,w)$ is bounded from below on boxes in $(Q,a,w)$, and large $w$ is excluded by the first term.
$D_1$, $D_2$ are enclosed by rigorous integration.

| | range of $Q$ | range of $a$ | $w$ | result |
|---|---|---|---|---|
| (7.2), $p=1$ | $[\frac94,80]$ | $[m(Q),1]$ | all $w\ge1$ | verified, 13190 boxes |
| (7.3), $p=2$ | $[\frac{100}{81},80]$ | $[m(Q)^2,1]$ | all $w\ge1$ | verified, 55056 boxes |

**The hypotheses are those of the reduction.** The proof needs $f_p>\min\{2+2D_p(\eta),c_p\}$ with $c_1=4$ (Lemma 7(a), strict), $c_2=2.62$, for all $a\in[d^p,1]$, $w\ge1$; $d\ge m(Q)$ by (4.4) and Lemma 7(b), and Lemma 7(b) is used only for $Q>9$. The ranges $1<Q\le\frac94$, $1<Q\le\frac{100}{81}$ and $Q\ge80$ are covered by hand, with no gap between the cases.
The program `code_A/verify_boxes.py` covers the same sets (and $Q\le10^6$); its conditions (T1), (T2) are those of (5.4), its roundings go in the safe direction; the only assumption is that `exp` and `log` of the C library are correct to 4 units in the last place, which my program does not need. I ran it again: same output.

**Controls** (`controls.py`, `tests_chain.py`). The quotient $(\min f_p-2)/(\min\{2+2D_p,c_p\}-2)$ is at least $1.0639$ ($p=1$, near $Q=51$) and $1.387$ ($p=2$, near $Q=3$) in floating point. My program with this gap multiplied by $1.05$ (resp. $1.36$) still succeeds, with $1.075$ (resp. $1.41$) it stops near these values of $Q$, as it should.
So the margin for $p=1$ is about 6 per cent: small, but verified twice with rigorous rounding.

**All other numbers** (`verify_rest.py`, rigorous): the two polynomial bounds for $1<Q\le\frac94$ (exact rational arithmetic), $L_1,\dots,L_4$, Lemma 7(a), every step of Lemma 8 ($g(q_0)=0.00339$), both cases $Q\ge80$, and Table 1: all 23 lines, all entries, the conditions $c(a_1)>0$ and $9\mu-6-4q_1+5q_1a_1\ge0$;
the smallest difference of the two bounds is $0.0048$. The argument for reading the table (monotonicity of $c$, $R''\ge2Q_0$, replacing $Q$ by $Q_0$ and $Q_1$) is correct.

## 4. Proposition 3 and Theorem 4

**Proposition 3.** The distributional identity, $\operatorname{div}\operatorname{div}T$, Bochner's formula with $\mathrm{Ric}=(n-1)g$ and the maximum argument are correct for $\varphi\in C^3$, $n=d-1\ge2$. Oddness is used twice: $D$ is even, and $\varphi$ has mean zero. The identity was tested exactly for $n=2,\dots,12$ with symbolic coefficients (`prop3_exact.py`);
with $n\pm1$ instead of $n$ in the last term of $D$ it fails, so the test is sharp.

**Theorem 4.** Checked: (H1) from the Radon transform over $k$-dimensional subspaces; the exponents $\frac{n+2}2$ and $n$ in $s_K(N)$; (7.4), also under the explicit hypothesis ($\frac{(n+2)^2}{n+1}<(n+1)^n$ for $n\ge2$); $-\Delta F\le n\eta$; the odd extension of $F$ and the gap $n$; (7.5), (7.6).
*Case $p=n$*: the exponents of $\tilde t$ cancel exactly for $e=\frac n2+1+\frac1n$; $e\kappa_n=\frac{n+1}n$; the hypothesis $\frac{4d}{(d+1)^2}$ is exactly $\kappa\ge\kappa_n$; $(n+1)\kappa_n>1$ always. Closeness to a ball is not used in this case.
*Case $\frac n2<p<n$*: $\partial_x\Phi>0$ uniformly, because $q$ stays in $[3^{-1/n},1]$ and $2W\ge1-C\varepsilon$; $n(n+1)-\frac{m-1}mn^2=n(1+p)$; the contradiction needs $2p>n$, which is $k>\frac{d-1}2$. For given $d$ there are finitely many $k$, so $\varepsilon$ depends only on $d$.

**Independent confirmation (mine).** I expanded $s_K(n)+s_K(-n)$ to second order at the ball for $\rho_K^p=1+p\psi$, $\psi$ odd, from $\det(\nabla^2h+hI)$, without the lemmas of the file.
* The second-order part of $s_K(n)+s_K(-n)-2$ at a point with $\nabla\psi=0$, $\Delta\psi=n\eta$ is at least $n(1+p)\eta^2$, and its mean value over the sphere is the mean of $n(n-p)\psi^2+|\nabla\psi|^2$ (checked exactly, `prop3_exact.py`), the quantity estimated in (7.5) by $n(1+n-p)\eta^2$: the two constants of Theorem 4. The $\varepsilon^2$-coefficients of $f_1$, $f_2$, $\Phi$ agree with this expansion for $(n,p)=(2,1),(2,2),(3,2),(5,3)$.
* For $p=n$ the second-order part is exactly the function $D$ of Proposition 3, in every dimension. So Proposition 3 is the second-order form of Theorem 4 for hyperplane sections.

## 5. Numerical tests with my own code (not part of a proof)

* `tests_general_d.py`: bodies *without* symmetry in $\mathbb R^3,\dots,\mathbb R^6$ with $\rho_K^p+\rho_L^p=2$, curvature from the level set of the gauge function. $h_K(N)$, $s_K(N)$, (3.4) agree to $10^{-9}$; the lower bound for $s_L(n_1)$ holds at all 210 points.
* `tests_chain.py`: 800 bodies of revolution in $\mathbb R^3$ with (H1), $Q$ up to $10^5$: (4.4), Lemma 5 and Lemma 7(b) hold.
* **A contradiction that was resolved.** In this first test the slack of Lemma 6 was *negative* for some bodies ($-4\cdot10^{-5}$ for $p=1$, $-6\cdot10^{-4}$ for $p=2$). Cause: the grid started at distance $10^{-4}$ from the poles, and Lemma 6 is sharp when the extremal normal is the axis.
  With 40 digits, the true maximizer and exact values at the poles (`lemma6_slack.py`) the slack is positive for all 800 bodies.

## 6. The question (third point of attack)

[RYZ12, Section 7], read in the authors' version: "We would like to add one more suggested to us by Gardner. **Question 13.** Let $K$ in $\mathbb R^3$ be a convex body containing the origin in its interior. If all one-dimensional central sections of $K$ have constant length and $K$ is of constant brightness, does it follow that $K$ is a ball?"
So: one point (the origin) for all chords; the point is given, not "some" or "every" point; it is interior; no symmetry and no smoothness is assumed; dimension 3 only. "Constant brightness" means that all projections on planes have the same area (defined in Section 1 of the survey). Theorem 1 answers exactly this, and it adds that the centre is the origin.

**Not checked:** the text of Gardner's book (2nd ed. 2006). I had no access to it: one public search-inside service refused the request, another one answered only with rate-limit errors, and I did not try to go around that. Checked instead: his *Corrections and Update*, version 3.0 (14 September 2026), which has no problem on chords or central sections together with projections.
The survey gives no problem number of the book. So the sheet should cite the survey, not the book.

## 7. Novelty and citations (fourth point of attack)

Searches, 22 December 2026. (a) arXiv by subject: constant brightness, equichordal, Nakajima, sections together with projections, constant width. (b) arXiv by author: all titles of Howard (19), Hug (76), Ryabogin (24), L. Montejano (51), Morales-Amaya (17); the titles on sections, projections, chords, balls of
Gardner, Jerónimo-Castro, Makai, Nazarov, Yaskin, Zvavitch. (c) All works that cite [RYZ12] (5), Howard 2006 (41), the two papers of Howard and Hug, Hug 2008 and [MM96], in OpenAlex. (d) A repository of preprints without review, the AIM problem list on Fourier methods in convex geometry, the 2023 survey of Alfonseca, Nazarov, Ryabogin and Yaskin, several web searches.
(Some OpenAlex requests by author failed because of rate limits; the arXiv lists replace them, so journal papers of these authors without a preprint may be missing.)

No answer to Question 13, no statement of Theorem 2 or 4 and no form of Proposition 3 was found. Closest: arXiv:2308.02956 (v2), Theorem 7: if $p$ is an equichordal point of a strictly convex $K\subset\mathbb R^3$ and the projection of $p$ is an *equichordal point* of every projection of $K$, then $K$ is a body of revolution.
That is another hypothesis (chords of the projections, not their areas). arXiv:2010.09864, 2108.12753, 2501.02159, 2605.00299, 2608.29505, 2610.10229 treat other questions.
An automatic summary of one web search says that Theorem 2 is known; the sources it names do not support this: they treat symmetric bodies, or Bonnesen's question with *equal* constants.

Citations opened and correct: [MM96, Theorem 3] ($\mathrm IK$, $\mathrm CK$ centred balls imply $K$ a centred ball, all $d\ge2$, also without $0\in\operatorname{int}K$) and [MM96, Proposition 1] (chordal symmetral and difference body); Howard 2006, Theorem 1.1; Ryabogin–Yaskin 2013, Corollary 2.3 (equal central sections and equal projections, non-congruent bodies).

## 8. Required changes in the text for the sheet

* **F1 (credit).** "So a counterexample to Bonnesen's question in $\mathbb R^3$ has no equichordal point and no point through which all plane sections have the same area": the second half is not a consequence that needs Theorem 2. For such a body $M_K$ is constant, so it is already contained in [MM96, Theorem 3]. Only the half on equichordal points is new. (The same sentence is in Section 9 of the constructor's file; it is true, only the credit is missing.)
* **F2 (technical).** The sheet N110 defines neither the environment `thm` nor `\eps`; use running text and `\varepsilon`.
* **F3 (precision).** "(the chords have length 2)" is the normalization of Theorem 1 only; add "or the sections have area $\pi$". Say "point in its interior".

Optional: "checked by interval arithmetic" may be sharpened to "checked by two independent programs with rigorous rounding".

## 9. Wording that I accept for the sheet N110 (which stays partial)

```latex
\item[(iv)] \emph{Chords or sections through a fixed point} (side result, $d=3$). Let $K\subset\R^3$ be a convex body with the origin in its interior and with $P_K$ constant. If all chords of $K$ through the origin have
the same length, or if $A_K$ is constant, then $K$ is a ball centred at the origin. No smoothness is assumed. The statement on chords gives an affirmative answer to a question of Gardner printed in
\cite[Question~13]{RYZ12}; both statements are new as far as we know. Hence a counterexample to Bonnesen's question in $\R^3$ has no equichordal point in its interior. (That it has no point through which all plane
sections have the same area is contained in \cite[Theorem~3]{MM96}, because $M_K$ is constant.)
\emph{Idea of the proof.} Normalize the chords to length $2$, or the sections to area $\pi$. Let $\rho$ and $h$ be the radial and the support function, $s$ the product of the principal radii of curvature as a function of the
outer normal, $K$ not a ball, and $Q$ the essential supremum of $s/h^2$ over the normals with $h<1$. On $\{\rho<1\}$ one gets $\Delta\log\rho\le2(1-Q^{-1/2})$ for $Q\le9$ (and a similar bound for $Q>9$), and the isoperimetric
inequality on the sphere bounds the surface area of $K$ from above. At a normal where $Q$ is almost attained, the relation between the curvatures at the two ends of a chord bounds the sum of the values of $s$ at two opposite
normals, which is constant, from below. The two bounds contradict each other for every $Q>1$; for $Q$ in a compact interval this is an inequality between elementary functions, checked by two independent programs with rigorous rounding.
\item[(v)] \emph{Higher dimension.} Let $d\ge3$ and let $k$ be an integer, $\frac{d-1}2<k\le d-1$. There is $\varepsilon_d>0$ such that a convex body $K$ with $(1-\varepsilon_d)B\subset K\subset(1+\varepsilon_d)B$, with $P_K$ constant and with
$k$-dimensional sections through the origin of constant $k$-volume, is a ball centred at the origin. For $k=d-1$ it is enough, instead of the closeness to $B$, that $K$ contains a ball centred at the origin whose hyperplane
sections through the origin have at least $4d/(d+1)^2$ times the volume of those of $K$.
\item[(vi)] \emph{Lemma V without the mean term.} If $\varphi\in C^3(S^{d-1})$ is odd, $d\ge3$, and $\int_{C_u}(\partial_u\varphi)^2$ does not depend on $u$, then $\varphi=0$: the integral is the cosine transform of
$\langle\nabla\varphi,\nabla X\rangle+\frac12X^2+\frac12|\nabla^2\varphi|^2+\frac{d-1}2|\nabla\varphi|^2$, $X=\Delta\varphi$, and one looks at the maximum of $|X|$.
```

The sentence "Still open: the question itself …, Lemma V" of the sheet must stay unchanged: (iv)–(vi) say nothing about maximal sections, and in (vi) the mean term is missing.

## 10. Limits of this audit

* All proofs were read twice, by one auditor; the blind reconstruction is separate and was not consulted.
* Not audited, because not claimed: Section 9 (failed attempts), the remark on $d=4,5,6$, `code_A/test_bodies.py` and `code_A/higher_dimension.py` (the latter was read, not checked).
* Gardner's book: see Section 6.

Code: `code_audit_A/` (each `.txt` is the output of the program with the same name; total running time about three minutes on one core).
