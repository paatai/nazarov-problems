Curated by Paata Ivanisvili

# Hostile audit A: operator measures that embed H^2(H) (problem N010)

Object: `constructor_A.md`, md5 8da7e5c0531c3a303646bd1e542c3894. Audit started 21 December 2026, 23:32 PT; finished 22 December 2026 (time in the last line).

Read first: the sheet N010, and Nazarov--Treil--Volberg 1997, Section 4, in two versions: the archived TeX draft and the final version (PDF from the archived page of one of the authors). The question is worded identically in both and is quoted correctly on the sheet. No `blind_*` file of the target was read before this report was finished.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1, (a)⟺(b)⟺(c)⟺(d), absolute constants, dim H ≤ ∞ | VALID |
| Theorem 2 (discrete measures, constant 1) | VALID |
| Theorem 3 (explicit solution of (c)) | VALID |
| Corollaries 4 and 5, Proposition 6, the two extra consequences in §10 | VALID |
| Credit and novelty as written ("the converse is the new point") | TO BE CORRECTED: the necessity of (b) is a half-page corollary of classical theorems (Section 2 below) |
| Answer to the question of the sheet | an *abstract* characterization, of the type of the Nehari--Page theorem; it does not settle the question as the source means it. Recommended status: **partial** (Section 4) |

**Overall: VALID WITH FIXES.** I found no error in the mathematics. All fixes (Section 6) concern credit, status and wording.

## 1. What was checked

Every line of §§3--11 was checked and the computations were redone by hand. The points that matter:

1. *Preliminaries.* (G1)--(G5): disjointness of the discs $D_{1/17}(a_j)$ ($34/290<1/8$), finite overlap, 3.2 ($\int|z|^{2k-2}(1-|z|^2)dA=\frac1{k(k+1)}$). Lemma 1: constant $256/9<30$. Integrals in 3.3 are defined through finite-dimensional subspaces, so no integration theory for operator measures is needed.
2. *Lemma 2 (averaging).* $\Delta_j\subset D_{1/2}(z)$ for $\rho(z,a_j)<\frac14$ ($12/33<\frac12$). In (ii) the factor $\frac{1-r^2}{1-|z|^2}\ge\frac{(1-r)^2}{1-|a|^2}$ is right; the terms $k\ge1$ use only $\|N_j\|\lesssim C_a(1-|a_j|^2)$ and 3.2; the terms $k=0$ use the triangle inequality on $\Delta_j$ and $8^{-k}\le s^{2k}$. The passage to $f\in H^2(H)$ by Fatou is correct because $m^{(r)}(z)$ is a bounded operator for each $z$. The radius $\frac12$ plays no role: for any fixed $r\in(0,1)$ the same proof with a net of mesh $r/4$ works (constants depend on $r$).
3. *Lemma 3.* Convexity needs columns of arbitrary height; $\Lambda_i\ge0$ and $\sigma>0$ are justified. *Lemma 4.* The cone argument, the barycentre, the peak functions of Fatou for closed null sets, and the passage to bounded analytic $\psi$ by dilation are correct. Transposition: $W_\epsilon^T=F^*F$ gives $W_\epsilon=F^T\overline F=GG^*$. $G^{-1}$ lies in the Smirnov class and is bounded by $\epsilon^{-1/2}$ on $\mathbb T$, hence in $\mathbb D$.
4. *Lemma 5.* Bounded functions analytic in $(z,\bar w)$ are uniformly Lipschitz on compact sets, so limits along an ultrafilter are locally uniform and the mixed derivatives converge; the inequality holds at every $w\in\mathcal W$. Weakly analytic and bounded implies analytic in norm, so $\Psi'$ exists in norm.
5. *§6.* $\upsilon'(z_j)=(1-|z_j|^2)^{-3/2}y$ and (6.1) are right; the powers of $1-|z_j|^2$ cancel exactly, which gives the constant 1.
6. *§7.* (7.2): the two test functions $k_ay$, $b_ak_ay$ have norm $\|y\|$; $|b_a'|^2|k_a|^2=|k_a|^6$. (7.3): $\frac{63}{64}\cdot\frac79=0.7656>\frac34$. $D_{1/2}(w_i)\subset D_{3/4}(a_j)$ ($10/17$), $D_{3/4}(a_j)\subset D_{7/8}(z)$ ($16/19<7/8$). No separation of the $w_i$ is used and no constant depends on $n$ or $N$. The only place where $n$ appears is $1+n\epsilon$, and $\epsilon\to0$ with $n$ fixed.
7. *§8.* (b)⟹(c): $\partial\varphi=\varepsilon\Psi^*\Psi'$, correct order of factors. (c)⟹(d): for $dF=G\,dB$ with a general (not necessarily Markovian) $G$ I recomputed the drift from $dB\,d\bar B=2dt$, $dB\,dB=0$: it is (8.2). The localization makes the integrand of $N$ square integrable; $\|F_T\|^2$ is controlled by $E\|F_\tau\|^2$; the reduction to $P_lF$ is legitimate since (8.1) restricts to subspaces. The filtration may be larger than the Brownian one. (d)⟹(a): Green function $\frac1\pi\log\frac1{|z|}$ for the generator $\frac12\Delta$. The circle of constants closes.
8. *§9.* I recomputed the covariance $Q_a=Q\circ\phi_a$, the formula $\mathcal R_{e^\theta h}=e^\theta(\mathcal R_h+(\partial\bar\partial\theta)h)$, $\mathcal R_{K^{-1}}=-K^{-1}[\partial\bar\partial K-(\partial K)K^{-1}(\bar\partial K)]K^{-1}$, (9.1), (9.2), and the constant $3\lambda/160$. The proof is correct and independent of §§5--7.
9. *Corollary 5.* Compared with Rydhe (GAFA 2017), Theorem 1.4: the hypotheses ($H$ separable, $\alpha>0$, $\phi:\mathbb D\to B(H)$ analytic) and the embedding with $f(\bar z)$ agree. *Proposition 6:* all constants recomputed ($49\cdot\frac97=63$, factor $8b$).
10. *Infinite dimension.* The operators $\mu(D(z))$ are bounded; $z\mapsto(\mu(D(z))x,x)$ is lower semicontinuous; $\varphi$ is of class $C^2$ in norm because $\Psi$ is analytic in norm; (a) is stated for polynomials, where the integral has a meaning. Nothing is lost for nonseparable $H$ in (a)⟺(b)⟺(c).

*Numerics* (`code_audit_A/`, my own code, evidence only).
* `nehari_theta.py`: Theorem 2 with constant 1 by an explicit solution of the Nevanlinna--Pick problem (no optimization), $n\le8$, up to 20 points: $\sup\|\Psi\|=1.00000000$, the smallest eigenvalue of $(1-|z_j|^2)^2\Psi'(z_j)^*\Psi'(z_j)-A_j$ is positive in all 8 tests.
* `curvature.py`: Theorem 3 for atomic measures (so $M$ is discontinuous), rank-one non-commuting $A_j$, $n\le6$, up to 16 atoms, exact derivatives: $\frac12\le Q\le1$ and $\mathcal R_Q\ge\frac{3\lambda}{160}m_\mu$ at all test points.
* `lifting_all_points.py`: the identity (2.3) below at clusters of points, and the resulting lower bound for $\Psi'^*\Psi'$.

## 2. A much shorter proof of (a)⟹(b) (auditor's), and what it says about novelty

**2.1. Discrete measures: the embedding is a Nevanlinna--Pick problem.** Let $z_j\in\mathbb D$ be distinct, $A_j\ge0$, $\mathcal K=\ell^2(H)$, and
$$R:H^2(H)\to\mathcal K,\ Rf=\bigl((1-|z_j|^2)^{1/2}A_j^{1/2}f(z_j)\bigr)_j,\qquad W:H^2(\mathcal K)\to\mathcal K,\ Wg=\bigl((1-|z_j|^2)^{1/2}g_j(z_j)\bigr)_j,\qquad Z=\operatorname{diag}(z_j).$$
Then $WW^*=I$, $ZW=WM_z$, $ZR=RM_z$, $Z^{*n}\to0$ strongly. By the commutant lifting theorem of Sz.-Nagy and Foiaş (or: the left tangential operator Nevanlinna--Pick problem $WM_\Theta=R$, $\|\Theta\|_\infty\le1$, is solvable iff $WW^*-RR^*\ge0$; Frazho, ter Horst and Kaashoek 2018, Theorem 2.1) we get:

> **(2.1)** $\sum_j(1-|z_j|^2)(A_jf(z_j),f(z_j))\le C\|f\|^2$ on $H^2(H)$ **if and only if** there are analytic $\Theta_j:\mathbb D\to B(H)$ with $\Theta_j(z_j)=A_j^{1/2}$ and $\sum_j\Theta_j(z)^*\Theta_j(z)\le C\,I$ on $\mathbb D$. The best $C$ is attained and is the same on both sides.

("If" is one line: $(1-|z_j|^2)\|(\Theta_jf)(z_j)\|^2\le\|\Theta_jf\|^2$.) In matrix form: the Pick matrix is, up to a diagonal congruence, $I$ minus the Gram matrix of the embedding, so positivity of the Pick matrix *is* the embedding.

*Theorem 2 follows at once:* $\Psi=(b_{z_j}\Theta_j)_j$ satisfies $\Psi^*\Psi\le\sum\Theta_j^*\Theta_j\le I$ and $\Psi'(z_j)^*\Psi'(z_j)\ge|b_{z_j}'(z_j)|^2\Theta_j(z_j)^*\Theta_j(z_j)=(1-|z_j|^2)^{-2}A_j$. ∎

**2.2. General measures, every point $w\in\mathbb D$.** Let $\mu$ satisfy (a), $a_j$ as in (G4), $D_j=D_{1/4}(a_j)$, $N_j=\mu(D_{3/4}(a_j))$. Let $\mathcal K_j$ be the space of analytic $u:D_j\to H$ with $\|u\|^2=\int_{D_j}\|u\|^2d\lambda<\infty$, $\mathcal K=\bigoplus\mathcal K_j$, $Z=\bigoplus Z_j$ multiplication by the variable, $Rf=(N_j^{1/2}f|_{D_j})_j$. By (G4) and Lemma 2 (ii), $\|Rf\|^2\le N(\tfrac14)\int(\mu(D_{7/8}(z))f,f)d\lambda\le CC_a\|f\|^2$. Since $\|Z_j\|<1$, $Z^{*n}\to0$ strongly; so with $D_*=(I-ZZ^*)^{1/2}$ the operator $W:H^2(\mathcal K)\to\mathcal K$, $Wg=\sum_nZ^nD_*\hat g(n)$, is a co-isometry with $WM_z=ZW$. As $RM_z=ZR$, commutant lifting gives $\Theta=(\Theta_j)\in H^\infty(B(H,\mathcal K))$ with $R=WM_\Theta$, $\|\Theta\|_\infty=\|R\|$. Let $w\in D_j$ and $e_wu=u(w)$. From $e_wZ_j=we_w$, applied to $Rx$ for a constant $x\in H$,
$$N_j^{1/2}=e_wD_{*,j}\Theta_j(w),\qquad\|e_wD_{*,j}\|^2=\|e_we_w^*-|w|^2e_we_w^*\|=(1-|w|^2)\|e_w\|^2 .\tag{2.3}$$
If $w\in D_{1/8}(a_j)$, then $\|e_w\|^2\le64$ (subharmonicity on $D_{1/8}(w)\subset D_j$), so $N_j\le64(1-|w|^2)\Theta_j(w)^*\Theta_j(w)$. Put $B(z)=\bigoplus b_{a_j}(z)I$, $\Psi=\binom{\Theta}{B\Theta}$, $\|\Psi\|_\infty^2\le2\|R\|^2$. From $b_{a_j}'\Theta_j=(b_{a_j}\Theta_j)'-b_{a_j}\Theta_j'$ and $|b_{a_j}'(w)|\ge\frac{63}{64}(1-|w|^2)^{-1}$ we get $\|\Theta_j(w)x\|^2\le3(1-|w|^2)^2\|\Psi'(w)x\|^2$, hence
$$\mu(D(w))\le N_j\le192\,(1-|w|^2)^3\,\Psi'(w)^*\Psi'(w)\qquad(w\in D_{1/8}(a_j)),$$
and the discs $D_{1/8}(a_j)$ cover $\mathbb D$. This is (b). No duality, no finite-dimensional reduction, no compactness, any Hilbert space $H$. ∎

This proves (a)⟹(b) independently of §§5--7 and confirms it. With Lemma 2 and the steps (b)⟹(c)⟹(d)⟹(a) of §8 the whole of Theorem 1 takes about a page and a half.

**2.3. Consequence for priority.** Treil (Algebra i Analiz 1 (1989), no. 6, 200--234; read in a machine-readable copy with many lost letters) proves embedding theorems by the remark that the embedding operator "is in essence a Hankel operator" (§2, p. 206; introduction, pp. 203--204; Remark 4.1 treats $H^2(E)$, $\dim E<\infty$). In his later note (arXiv:1201.0063, §3.1; St. Petersburg Math. J. 26 (2015), 479--485) this reads $\|\Gamma f(\cdot,\lambda)\|=\|P_{\theta_\lambda}f\|$, $\Gamma f=\mathbb P_-(\overline{\theta_\lambda}f)$. For $\theta_\lambda=b_\lambda$ and operator weights $A_j$ it says that the left side of (2.1) is $\|\Gamma f\|^2$ for the Hankel operator with symbol $(\overline{b_{z_j}}A_j^{1/2})_j$; Page's theorem (Trans. AMS 150 (1970), 529--539: a vectorial Hankel operator is bounded iff it has a bounded symbol, with equality of norms) then gives (2.1). So a necessary and sufficient condition of the form "there is a bounded analytic function such that ..." was within reach of the authors of the source with tools of 1970 and 1989. The step from (2.1) to (b) is multiplication by Blaschke factors.

## 3. Is some condition a tautology?

* *(2.1)* is the exact dual form of the embedding; it is a classical theorem, but as a *criterion* it is circular: the test for the existence of $\Theta$ is the embedding itself.
* *(b)* is a differential version of (2.1). It is not a tautology (each direction uses a theorem and loses a constant), and it is useful as a certificate: to prove an embedding, exhibit $\Psi$. It is not a test: to decide (b) for a given $\mu$ is not easier than to decide (a). For a discrete measure (a) is the norm of an explicit Gram matrix.
* *(c)⟸(d)* is dynamic programming (a quadratic Bellman function), so "(c) iff the embedding for all conformal martingales" would be close to a tautology. The content is that the embedding for the functions $f(B_t)$ alone is enough. This is not formal, since analytic functions cannot be pasted together, and Theorem 3 proves it by an explicit formula. General background: envelopes of functionals on analytic discs (Poletsky 1991; Bu--Schachermayer 1992).
* *(d)* is not a tautology: formally it is much stronger than (a). Another equivalent form (from (b) and the Leibniz rule): the measures $|\theta'|^2(m_\mu\circ\theta)(1-|z|^2)dA$ embed with one constant for all analytic $\theta:\mathbb D\to\mathbb D$.

## 4. Does this answer the question of the sheet?

*Verbatim:* "How can one characterize measures, which provide an embedding for analytic vector valued functions only?" The word "checkable" is not in the source.

*For "solved":* the conditions are necessary and sufficient, hold for all operator measures, with dimension-free constants; literally this is a characterization. Also, conditions of the form "there is a bounded subharmonic $\varphi$ with $\Delta\varphi\ge\dots$" are used as characterizations in the neighbourhood of one of the authors of the source (Kwon--Treil 2009, Theorem 0.1 (3)); condition (c) has this form. But there the condition is shown to be equivalent to a testable one (a Carleson measure, item (4) of the same theorem); here no testable equivalent is known.

*Against, and in my opinion decisive:*
1. *Context in the source.* The paper is about the failure of Carleson's theorem. Its Theorem A and Corollary B give the scalar answer: a condition on $\mu$, namely $\mu(Q_J)\le C|J|$, or testing on indicators. Question 4 asks what replaces it.
2. *An existence criterion was available* (2.3 above), so the question was most likely not meant in this sense.
3. *Usage of the specialists.* Rydhe (GAFA 2017; arXiv:1604.05505v4, p. 4) says of the identification of the symbols of bounded vectorial Hankel operators with $P_+L^\infty$ (Nehari--Page): "these characterizations are of an abstract nature. Finding concrete conditions ... has proven to be notoriously difficult". Theorem 1 (b) is of exactly this type. Rydhe (IMRN 2018; arXiv:1608.06728, p. 2), on this very embedding: "It is of interest to characterize the class of measures $\mu$ for which such embeddings are bounded. In the scalar-valued case ... such measures are characterized by having finite Carleson intensity."
4. *The special case of the bidisc.* The theorem applies at once to the Carleson measures of $H^2(\mathbb D^2)$. Specialists call their characterization open (Chalmoukis--Dayan 2025: "has yet to emerge") and mean a condition like Chang's. If Theorem 1 were an answer to N010, it would also have to count as an answer there, and this is not how the word is used.
5. The definition of "partial" in the README is "the question itself is still open". This is the case.

**Recommendation: status partial.** Size of the step: a structural result with short proofs; (c) and (d) are the interesting part. The word "characterization" may be used only with a qualification: "abstract characterization", "of Nehari--Page type", or simply "necessary and sufficient conditions of existence type".

## 5. Novelty

| Statement | Verdict |
|---|---|
| (b)⟹(a) | KNOWN (Leibniz rule; Rydhe 2017, proof of Corollary 1.11, for $\Psi'^*\Psi'(1-|z|^2)dA$) |
| (2.1) | KNOWN in substance (Page 1970 with Treil 1989; operator Nevanlinna--Pick theory) |
| (a)⟹(b), Theorem 2 | not found in print; half-page corollary of commutant lifting. To be presented as an observation, not as a main theorem |
| (c): curvature criterion, explicit solution (Theorem 3); (a)⟺(d) | NEW AS FAR AS I CAN TELL; short proofs |
| Corollary 5 | new as far as I can tell; immediate from Rydhe's Theorem 1.4 and Theorem 1 |
| Proposition 6 | KNOWN in substance (scalar theorem applied to each vector) |

*Read:* the source (two versions); Rydhe 2017 (introduction, Theorem 1.4, Corollaries 1.8--1.12), Rydhe 2018 (introduction), introduction of his thesis (2017, extracts); Treil 1989 (introduction, §§1--4), Treil 2012/2015 (complete); Kwon--Treil 2009 (introduction, Theorem 0.1: there a bounded subharmonic $\varphi$ with $\Delta\varphi\ge$ a difference of mean curvatures, finite multiplicity; the authors contrast "description ... in terms of the geometry" with the criterion of Sz.-Nagy--Foiaş by left invertibility in $H^\infty$); Limani--Perfekt--Rydhe 2026 (announcement; introduction and outline); Chalmoukis--Dayan 2025 (introduction, §3); Ferguson--Sadosky 2000 (§§1, 2); Aleman--Perfekt 2012 (in infinite dimension "both the BMO-norm, and the Carleson embedding condition are not fully understood"); Constantin--Găvruţa 2015 (Bergman spaces: dimension-free characterization by squares); Gillespie--Pott--Treil--Volberg 2004, Pott--Smith 2005, Blower 1998 (searched for Carleson embeddings); Jacob--Partington, survey 2004 (Hankel operators and admissibility for shift semigroups; Lyapunov equation); Lempert 2017 (definition of curvature); Frazho--ter Horst--Kaashoek 2018 (introduction, Theorem 2.1).
*Searched:* 26 queries in the arXiv listing (operator-valued with Carleson, Hankel, BMO, commutant lifting; curvature with backward shift, similarity; conformal and analytic martingales; Carleson measures and bidisc; Foguel--Hankel), 8 bibliographic queries in Crossref, 11 web searches (one in Russian). No statement of (b), (c) or (d) for operator measures was found.
*Not accessible:* Nazarov--Pisier--Treil--Volberg 2002 (paywall; no copy on the archived pages of the authors). According to Rydhe 2017 (arXiv version, p. 7) it repeats Question 3 of the source. Somebody with access should look there for (2.1) or (b).

## 6. Required fixes

1. **Credit.** In the status paragraph, §2 and §14: replace "the converse is the new point" by "the converse is a short consequence of commutant lifting; we did not find it in print", and cite Page 1970, Treil 1989 and 2015, Sz.-Nagy--Foiaş. Add the proof of Section 2 above (it may replace §§5--7 on the sheet).
2. **Status.** The theorem is proved; the *problem* is partial. In §13 delete the argument for "checkable" ("by the theorem this method never fails ... simple tests cannot suffice"); say instead that (b), (c) are certificates, not tests. (The failure of the reproducing kernel thesis excludes one test, not all.)
3. **Statement (a) on the sheet:** "for all polynomials $f$ with coefficients in $H$". For a general $f\in H^2(H)$ the integral against an operator measure is not defined (the source calls this "a delicate topic").
4. **Radius.** Say that $\frac12$ may be replaced by any fixed radius in $(0,1)$, with constants depending on it.
5. §11, last paragraph: for the analytic embedding cite Rydhe 2018, Proposition 1.2 (from Nazarov--Pisier--Treil--Volberg); the example of the source is dyadic.
6. §14: the source is now read; remove "not available today". Internal terms ("lead L3", "literature sweep") must not appear on the sheet.

## 7. Accepted wording

*One paragraph (index, head of the sheet):*

> partial: an abstract characterization, of the type of the Nehari--Page theorem for vectorial Hankel operators, with constants independent of dim H; a condition on μ itself that can be tested is still not known. For a positive operator measure μ on the disc let D(z) be the pseudohyperbolic disc of radius 1/2 about z and m(z) = (1−|z|²)^(−3) μ(D(z)). Then ∫(dμ f, f) ≤ C‖f‖² for all analytic polynomials f with values in H if and only if m ≤ Ψ′*Ψ′ on the disc for a bounded analytic operator function Ψ; if and only if there are c > 0 and a bounded self-adjoint C² function φ with ∂∂̄φ ≥ (∂φ)*(∂φ) + c·m (a curvature or Riccati inequality; without the quadratic term it is equivalent to finite Carleson intensity, which is not sufficient); if and only if the embedding holds for all H-valued conformal martingales. For discrete measures the first condition holds with constant 1. Known: the sufficiency of the first condition; its necessity is a short consequence of the commutant lifting theorem, close to the remark of Treil (1989) that such embeddings are vectorial Hankel operators. New as far as we can tell: the curvature criterion with an explicit solution, and the equivalence with conformal martingales. Open: a packing or testing condition on μ, also in the special case of the Carleson measures of H² of the bidisc.

*Not acceptable:* "solved", "a characterization" without qualification in a title or status line, "checkable", "the converse is new" without the remark on commutant lifting.

*For the text of the sheet:* the statement of `constructor_A.md` §16 with fixes 1--4, then the proof of Section 2.2 above and the lines (b)⟹(c)⟹(d)⟹(a) of §8, then the sentence: "In the words that Rydhe uses for the theorem of Nehari and Page, this characterization is of an abstract nature: it asks for an auxiliary function and gives no test for $\mu$."

Finished: 22 December 2026, 00:13 PT.
