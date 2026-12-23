Curated by Paata Ivanisvili

# Paper audit 1 — `paper/pv-cauchy-structure` (draft 1, N054)

"The structure of complex measures with vanishing principal-value Cauchy transform", 17 pages.

**Verdict: ACCEPT WITH FIXES. 0 FATAL, 0 MAJOR, 13 MINOR.**

All proofs were read line by line and all constants, signs and exponents were recomputed. Theorems 1–4, Corollaries 1.1 and 1.2 and Remarks 10.1–10.4 are correct, and their proofs are complete. The fixes concern credit, wording and notation; no proof changes.

| | |
|---|---|
| Audited file | `main.tex`, 783 lines, md5 `d9210f8d80d42ebe313282548f62592e` |
| md5 at the start (05:59 PT) and at the end (06:32 PT), 22 December 2026 | the same: `d9210f8d80d42ebe313282548f62592e` |
| Fixes | `code_audit1/fixes.diff`, 20 replacements, md5 `7d2064b3dd7753bbfe7d323abf9f13aa` |
| Optional addition, needs a second check | `code_audit1/optional_additions.diff`, md5 `a426ae84d20aad03c220afcadad0fbd9`; apply it after `fixes.diff` |
| Numerical checks | `code_audit1/check_formulas.py`, `check_optional.py`, with their outputs in `.txt` |

Tests on a copy in `/tmp`. The draft itself, the draft with `fixes.diff`, and the draft with both diffs each compile three times without warnings, without undefined references and without overfull or underfull boxes; all three have 17 pages. Both diffs apply with `patch -p1` inside the paper folder. Every old text below occurs exactly once in `main.tex`.

This audit did not see the report of the blind reconstruction. According to `STATUS.md` that report must still be compared with the paper.

## 1. Issues, with replacement texts

**F1 (MINOR). Section 1.4, item (3): leftover symbol.** The constant is called \(\Lambda\) everywhere else; \(A\) is the area measure (Section 1.2).

Old:

```latex
contributes at least $cA^2$ per unit of mass
```

New:

```latex
contributes at least $c\Lambda^2$ per unit of mass
```

**F2 (MINOR). After Theorem 2: attribution to Tolsa, precise form.** Condition (1.1) allows \(M+o(\Theta)\). Tolsa has the two conditions \(C_*\mu<\infty\) (Theorem 1.1) and \(C_r\mu=o(\mu(B(z,r))/r)\) (Theorem 1.3) separately; I checked both statements in the text of his paper. At a point with \(\limsup\Theta=\infty>\liminf\Theta\) condition (1.1) is formally weaker than both. The new sentence says exactly what he assumes. (It contains the first of the changes of F3.)

Old:

```latex
For positive measures Theorem~\ref{thm:structure} is due to Tolsa \cite[Theorems~1.1 and~1.3]{To2}. The part $\mu_0$ can be different from zero
```

New:

```latex
For positive measures Theorem~\ref{thm:structure} is due to Tolsa: he assumes $C_*\nu(z)<\infty$ in \cite[Theorem~1.1]{To2} and $C_r\nu(z)=o(|\nu|(B(z,r))/r)$ in \cite[Theorem~1.3]{To2}. The part $\mu^\circ$ can be different from zero
```

**F3 (MINOR). Two meanings of \(\mu_0\).** In Theorem 2(b) \(\mu_0\) is the part of zero density. In Sections 6 and 7 \(\mu_0=\phi_0\mu\) is the localized measure. In Remark 10.1 both occur in one paragraph ("\(\mu_0\) is a countable sum …", "Define \(\mu',\nu'\) and \(\mu_0\) as there"). I rename the part in Theorem 2(b); the other occurrence is in F2.

Old:

```latex
g_i\,\cH|_{\Gamma_i}+\mu_0$ with $a_j>0$
```

New:

```latex
g_i\,\cH|_{\Gamma_i}+\mu^\circ$ with $a_j>0$
```

Old:

```latex
and a positive measure $\mu_0$ such that $|\nu|(B(z,r))/r\to0$ as $r\to0$ for $\mu_0$-almost every $z$
```

New:

```latex
and a positive measure $\mu^\circ$ such that $|\nu|(B(z,r))/r\to0$ as $r\to0$ for $\mu^\circ$-almost every $z$
```

Old:

```latex
it says moreover that $\mu_0$ is a countable sum
```

New:

```latex
it says moreover that $\mu^\circ$ is a countable sum
```

Old:

```latex
has $\mu$-measure zero. So $\mu_0=0$.
```

New:

```latex
has $\mu$-measure zero. So $\mu^\circ=0$.
```

Old:

```latex
In Theorem~\ref{thm:structure}(b), $\mu_0$ is a countable sum
```

New:

```latex
In Theorem~\ref{thm:structure}(b), $\mu^\circ$ is a countable sum
```

**F4 (MINOR). Section 1.3: earlier work of Jones and Poltoratski on curves (credit).** The paper says that the new part concerns complex measures "that are not carried by a line". But [JP, Theorem 1.4] treats the restriction of a positive measure in the plane to a \(C^1\) curve \(\gamma\): if the principal values exist \(\mu\)-almost everywhere on \(\gamma\) (or only \(C_\varepsilon\mu(\xi)=o(\mu(B(\xi,\varepsilon))/\varepsilon)\) for the singular part), it is the sum of a discrete measure and of a measure that is absolutely continuous with respect to length. At the end of Section 4.1 the authors say: "The requirement that \(\mu\) is positive is not crucial as well." Also, the remark at the end of [MPV] says, with reference to [JP], that a solution without atoms on the line cannot be singular, and more generally that a measure without atoms on the line is absolutely continuous if its principal values exist almost everywhere. This is Corollary 1.1(a) for measures on a line. Tolsa's introduction [To2, Section 1] describes [JP] in the same way: his Theorem 1.3 was proved in [JP] for measures on a \(C^1\) curve. Of the 13 fixes this one matters most.

Old:

```latex
So for measures on a line Theorem~\ref{thm:structure}(a) follows from \cite{JP} on the set $\{C_*\nu<\infty\}$. Second,
```

New:

```latex
So for measures on a line Theorem~\ref{thm:structure}(a) follows from \cite{JP} on the set $\{C_*\nu<\infty\}$; in particular, a solution without atoms on a line is absolutely continuous with respect to length, see also the remark at the end of \cite{MPV}. There is a similar theorem on the restriction of a positive measure in the plane to a $C^1$ curve \cite[Theorem~1.4]{JP}, and according to \cite[Section~4.1]{JP} the positivity is not crucial. Second,
```

Old:

```latex
concerns the points of infinite density of complex measures that are not carried by a line.
```

New:

```latex
concerns the points of infinite density of complex measures that are not carried by countably many $C^1$ curves.
```

**F5 (MINOR). Lemma 5.1: the method of Preiss is mentioned without a reference.** Data from Crossref and zbMATH.

Old:

```latex
it follows the moment method of Preiss.
```

New:

```latex
it follows the moment method of Preiss \cite{Pr}.
```

Old:

```latex
\bibitem{To1}
```

New:

```latex
\bibitem{Pr}
D.~Preiss, \emph{Geometry of measures in $\mathbf R^n$: distribution, rectifiability, and densities}, Ann. of Math. (2) \textbf{125} (1987), no.~3, 537--643.

\bibitem{To1}
```

**F6 (MINOR). After Theorem 4: a point mass is a positive solution.** The sentence is false as it stands, because a point mass on the arc is a positive solution. Remark 10.3 has the right form.

Old:

```latex
a circular arc carries non-zero complex solutions but no positive one (Remark~\ref{rem:convex}).
```

New:

```latex
a circular arc carries non-zero complex solutions without atoms, but no positive ones (Remark~\ref{rem:convex}).
```

**F7 (MINOR). Before Corollary 1.2: conjecture and question.** [MFR, Conjecture 5.13] is stated as a conjecture, for polar sets. [VA, Problem 5.1] is the question, for compact polar sets.

Old:

```latex
Mart\'inez-Finkelshtein and Rakhmanov asked whether every positive solution of finite energy is critical with respect to a polar set (\cite[Conjecture~5.13]{MFR}, \cite[Problem~5.1]{VA}; in \cite{VA} the polar sets are compact).
```

New:

```latex
Mart\'inez-Finkelshtein and Rakhmanov conjectured that every positive solution of finite energy is critical with respect to a polar set \cite[Conjecture~5.13]{MFR}. In \cite[Problem~5.1]{VA} they ask this for compact polar sets.
```

**F8 (MINOR). Corollary 1.2: "without interior points".** A subset of \(\mathbb R\) never has interior points in \(\mathbb C\). Read in this way, the corollary would contain \(E=[-1,1]\), and \(\nu_{[-1,1]}\) is \(\{-1,1\}\)-critical. Interior points in \(\mathbb R\) are meant.

Old:

```latex
Let $E\subset\R$ be a compact set of positive length without interior points.
```

New:

```latex
Let $E\subset\R$ be a compact set of positive length that contains no interval.
```

**F9 (MINOR). Proof of Corollary 1.2: the letter \(h\).** In this proof \(h\) is the test function; in the last line it is the principal value of Theorem 4(a).

Old:

```latex
But for almost every $x\in E$ the difference is $-4i\cosh(h(x)/2)\ne0$.
```

New:

```latex
But for almost every $x\in E$ the difference is $-2\pi i$ times the density of $\nu_E$ at $x$, which is not $0$.
```

**F10 (MINOR). Theorem A: discs centred at \(\operatorname{supp}\sigma\).** [NTV1, Section 1.1] requires the condition for all squares. Theorem A requires it only for discs centred at \(\operatorname{supp}\sigma\), and this is what Section 4 proves. The reduction is one line, but it changes \(\lambda\), so it should be there.

Old:

```latex
The linear dependence follows if one applies the theorem to $K/B$.
```

New:

```latex
The linear dependence follows if one applies the theorem to $K/B$. It is enough to consider discs centred at points of $\supp\sigma$: if $\sigma(B(z_0,r))>0$, there is a point $z\in B(z_0,r)\cap\supp\sigma$, and $B(z_0,r)\subset B(z,2r)$, $B(z,2\lambda r)\subset B(z_0,(2\lambda+1)r)$.
```

**F11 (MINOR). Theorem 4: existence of the principal values.** \(h\) and \(b_{pv}\) exist only almost everywhere; the statement should say so.

Old:

```latex
and let $h(x)=\mathrm{p.v.}\!\int_E\frac{dt}{x-t}$. Then
```

New:

```latex
and let $h(x)=\mathrm{p.v.}\!\int_E\frac{dt}{x-t}$, which exists for almost every $x\in\R$. Then
```

Old:

```latex
and let $b_{pv}$ be the principal value of this integral on $\Gamma$. Then
```

New:

```latex
and let $b_{pv}$ be the principal value of this integral, which exists $\cH$-almost everywhere on $\Gamma$. Then
```

**F12 (MINOR). Section 1.4: hypothesis on the set \(F\).** Under (1.1) the blow-up gives only (N2), \(|C_r\nu(x)|\le\varepsilon(1+\Theta(x,r))\), and not \(|C_r\nu|\le\varepsilon\).

Old:

```latex
and that $|C_r\nu|\le\eps$ for all $r$ on a set $F$ of almost full measure whose points are not atoms and have infinite density.
```

New:

```latex
and that $|C_r\nu(x)|\le\eps(1+\mu(B(x,r))/r)$ for $r\le20$ and all $x$ in a set $F$ of almost full measure whose points are not atoms and have infinite density.
```

**F13 (MINOR). Abstract: "This was known".** The result was proved in the companion paper [CPV], as Section 1.1 says. "Known" suggests a result from the literature.

Old:

```latex
This was known for positive measures and for complex measures of finite upper linear density.
```

New:

```latex
For positive measures and for complex measures of finite upper linear density this was proved in an earlier paper.
```


## 2. Line-by-line check of the proofs

The five points that `STATUS.md` lists for a referee are answered here: Proposition 4.1 (Step 4 below), Lemma 5.2 (Step 2), Lemma 6.2 and the order of the choices, Theorem A, and Theorem 4(b), Step 1. All five are in order.

**Section 2.** The functions \(r\mapsto\mu(B(x,r))\) and \(r\mapsto C_r\nu(x)\) are right-continuous (closed discs, integrals over \(|w-x|>r\)). (2.1) is [Ma2, Theorem 6.9] with \(\lambda=t/2\), because the densities there are divided by \(2r\); the constants \(t\) and \(t/2\) are right. Theorem A is a special case of [NTV1, Theorems 0.1 and 0.3]: the kernel is antisymmetric, so the weak boundedness is trivial and \(T^*1=-T1\). For \(K/B\) with \(B\ge1\) the kernel constant does not grow, so the norm is linear in \(B\). See F10 for the centres of the discs. Theorem C is Theorem 1 of the companion paper.

**Lemma 3.1.** (a) \((1+\delta/2)^{-1}\ge0.99\); the full kernel for \(|x-y|\ge2.1\Phi(x)\), since \(2/2.1+\delta<1\). (b), (c) follow from the local Lipschitz constant, which is \(0\) or at most \(C|x''-y|^{-2}\).

**Lemma 3.2** (\(S\ge0\) for every admissible \(\Phi\); `STATUS.md`, item 1). If two points coincide, \(S\) is \(0\) or \(|k|^2\). For distinct points with \(a\ge b\ge d\) only \(\cos\alpha\) can be negative. If \(\chi_d>0\) and \(\chi_a<1\), then \(d\ge0.97\varphi\), and \(a^2\ge b^2+d^2\) gives \(a-b\ge0.235\varphi\ge0.117a\). As \(0.89/0.98<1\), \(\chi_b,\chi_d\le\chi_a\), and (3.2) gives \(S\ge0\). Complete and correct. A numerical minimization over random triangles, with \(\Phi\) from (6.2) and with free admissible values of \(\Phi\), never gave a negative value.

**Proposition 4.1.**
- Step 1: \(|x-y|\le1.01(r+\Phi(x)/10)\), so at most \(1.22r\) or at most \(0.61\Phi(x)\) in the two cases. (4.1) holds.
- Step 2: the sum is \(\sum_j4^{1-j}2^j=8\). The comparison of \(k(x,y)\) with \(k(\tilde x,\tilde y)\) uses Lemma 3.1(c) twice; it holds in both directions, so (4.3) is right.
- Step 3: the normalization \(\tilde\sigma/(C\Lambda_1)\) gives \(\tilde N\le C(\lambda)B_1\) because \(B_1\ge\Lambda_1\). Case 1 is clear. Case 2: \(|y-z|\le2.11r\), then the discs \(B(y_z,4r/\delta)\), \(B(z,5r/\delta)\), \(\Phi\le6r\), \(B(z,6r/\delta)\); so \(\lambda=6/\delta\) is enough. For \(D_2\): \(\Phi(y)\le0.35|y-z|\). For \(D_1\): \(P(y,\tilde x)\le4P(y,x)\), and the mass lies in \(B(z,4r)\).
- Step 4: \(\varepsilon_1\) depends only on \(\delta\), because \(\lambda\) does. \(N=2C(\delta)(\Lambda_1+M_0)+C\Lambda_1\) does not depend on \(\inf\Phi\). Hypothesis (iii) is used only for the disc \(B(y_z,4r/\delta)\), whose centre is in \(F\).

**Lemma 5.1.** The right side of the expansion is \(s^2\cdot O(s^{-2})=O(1)\) under linear growth and \(s^2\cdot O(s^{-3/2})=O(s^{1/2})\) for finite \(\sigma\). Both suffice for \(Q(s)w\to w\). Two independent vectors in the support would give \(I(s)\ge cs^{-0.9}\), against \(I(s)\le Cs^{-1/2}\). The one-dimensional part is right.

**Lemma 5.2.**
- The scaling of (N2) is right; it even gives \(\varepsilon_j(\Lambda_j^{-1}+\sigma_j(B(w,t))/t)\).
- Step 1 also covers \(w=0\), since \(0\in G_j\). The conjugate of \(\psi_2(|w|)/w\) is \(w\psi(|w|)\).
- Step 2: atoms are excluded by (N4) only at the point where it is claimed that \(r_j>0\). The annulus lies in \(D\) (\(s/4+1.2\,s/3=0.65s\)). The lower bound is \((0.8-0.125)m_j/d-o(1)/d\ge m_j/(2d)\), uniformly in \(x\). The second blow-up gives a measure with (5.1) that is finite and has compact support, and the extreme point argument shows that it is a point mass, against \(\tau_j(B(u,\frac12))\le\frac9{10}\).
- Step 3: \(\sigma(B(0,1))=1\) and \(0\in L\) give \(c=\frac12\).

**Section 6.**
- Reduction: \(\nu'\) has (N1) by the choice of \(r_0\), (N2) with \(M/D_0+\omega(20r_0)\Theta'\), (N3) since \(\mu'(B(0,20))\le40\).
- (6.2): \(\Phi\ge\ell_0/2\), and \(\Phi\le\max(7\delta,8/\Lambda)\le0.08\) on \(B(0,4)\). (6.3): \(r+d\le(1+1/\delta)r\).
- Lemma 6.1: \(|C_8\nu|\le3.75\varepsilon\); the localization term is at most \(44\); the two cut-off functions differ by at most \(C\delta\) and only for \(0.9\Phi\le|x-y|\le2.1\Phi\). Second bound: \(4d\Lambda/\rho\le0.4\Lambda\) and \(20\Lambda(1+1/\delta)\le40\Lambda/\delta\). \(C_1\) is absolute.
- Lemma 6.2: \(2\ell/\delta\le16/(\Lambda\delta)\le\frac12\). The three points lie within \(0.45\,\ell_i/\delta\) of \(y_i\), in \(B(0,2)\). \(\cos\gamma\ge0.99\) and \(|x-z||y-z|\le410\,\ell_i^2\). The integrals over \(L\) are \(0.222\ge0.15\) at distance \(\frac1{10}\), \(18\) for the annulus, and \(\frac1{20\delta}-0.01\ge\frac1{40\delta}\); the last one uses \(0\in L\). The factor \(1/(10\delta)\) from the length of \(L\) in the disc is cancelled by the Vitali sum (6.7). So \(c_0=10^{-6}\) does not depend on \(\delta\).
- Conclusion: \(\delta\) from \(6C_2\delta^2\le c_0/4\); then \(\Lambda\ge\Lambda_0(\delta)\); then \(\varepsilon\), which may depend on \(N(\delta,\Lambda)\). The order is consistent, and all hypotheses of Proposition 4.1 hold for \(\sigma=\mu_0\).

**Section 7.** Proposition 7.1: \(|C_r\nu_0|\le2M+16M\), \(|T\nu_0|\le CM/\delta\), and \(\iiint_{F^3}c_M^2\,d\mu_0^3\le2\cdot3\cdot6MN^2=36MN^2\) by Fatou's lemma. Theorem 2(b): the exhaustion and the absolute continuity are right. Theorem 1 follows with Theorem C, applied to countably many values. Corollary 1.1 is right.

**Section 8.** (8.1) has the right sign: \(\int_{-M}^M(\zeta-t\tau)^{-1}dt\to-i\pi\tau^{-1}\) for \(\operatorname{Im}(\zeta/\tau)>0\). In the converse \(a=\infty\) is excluded, and \((a-G)^2=(a+G)^2\) gives \(a=0\).

**Section 9.**
- (a): \(\operatorname{Im}\Psi<0\) in \(\mathbb C_+\), mass \(|E|\); (9.1) for \(\theta<1\) gives \(L^p\) for \(1<p<2\), so there is no singular part; \(\Psi(x\pm i0)=\mp2i\cosh(h/2)\) on \(E\). The formula for finite unions of intervals is right.
- (b): the expansion of \(d_y\) is right. The exponent \(0.6>\frac12\) in (9.2) is reached for small \(\kappa_0\), because (9.1) allows every \(\theta<1\). Hölder's inequality has the exponents \(4/3\) and \(4\): \(0.6\cdot\frac43=0.8\) and \(0.6\cdot4=2.4\). \(L^{6/5}\) since \(\frac65\cdot\frac12=0.6\). Orientation in Green's formula: \(\frac1{2i}(-4i)=-2\), so \(\bar\partial\Psi=\pi\nu_E\). Step 3 is right; the approximate limit uses all non-tangential regions.
- (c): right, with [Fe, 3.2.29].
- Corollary 1.2: (9.3) has the right sign. \(D\setminus E\) is connected because \(E\) contains no interval.

## 3. Statements that only one earlier check had covered

| Statement | Result |
|---|---|
| Lemma 3.2(a), \(S\ge0\) for every admissible \(\Phi\) | proof complete and correct |
| Remark 10.1, finite curvature | proof complete and correct. \(\mu(B(x,r))=O(r^3)\) only on a null set, because \(\mu\)-almost everywhere the upper density with respect to area is positive; \(F\) keeps at least half of \(m\) in the unit disc |
| Remark 10.2, solutions with atoms | proof complete and correct. By (2.1) the atoms have density \(0\) at \(\mathcal H^1\)-almost every point of \(E\), so (8.1) stays true |
| Remark 10.2, example | correct. The root is \(-ab\) at \(0\), so the mass there is \(e/(ab)>0\); the density is \((x^2-e)/(\pi|x|\sqrt{(x^2-a^2)(b^2-x^2)})>0\). Confirmed numerically |
| Remark 10.3, convex curves | proof complete and correct |
| Remark 10.4, all solutions on a line | proof complete and correct. \(\mathcal C\nu\in N^+\) and \(\Psi\) is outer, so \(G\in N^+\); the converse is contained in the equivalence for the boundary values |

The blind reconstruction was not finished when this audit was made. So Theorems 1–4 and Corollary 1.2 were checked here in the same way, from the definitions.

## 4. Sources

Opened and compared with the text of the paper:

| Source | Result |
|---|---|
| Tolsa 2007 [To2], author's version | Theorem 1.1 (for the set \(\{C_*\mu<\infty\}\), with finite curvature of the third part) and Theorem 1.3 agree with Section 1.3. `STATUS.md` lists this paper as not opened; this gap is closed. See F2 |
| Jones–Poltoratski [JP] | Theorem 1.1 is for complex measures on the line, as quoted. Theorem 1.4 and the end of Section 4.1 are missing in the paper: F4 |
| Melnikov–Poltoratski–Volberg [MPV], journal version and arXiv version | Theorem 2.1 agrees. Theorem 5.4: the journal version has the hypothesis that the harmonic measure is absolutely continuous, the arXiv version does not have it. The sentence in Section 1.3 agrees with the journal version; no change. Final remark: F4 |
| Nazarov–Treil–Volberg 2003 [NTV1] and 2000 [NTV2] | Theorems 0.1, 0.3, Sections 0.3.3, 1.1; Theorems 2, 3: agree. See F10 |
| Jaye–Nazarov [JN] | the quotation is verbatim; only the citation marks were replaced |
| Tolsa's survey [To3]; Tolsa–Verdera [TV] | Problem 4 of Section 5; Theorem 1: agree |
| Martínez-Finkelshtein–Rakhmanov [MFR]; problem list [VA] | Definition 3.6, Conjecture 5.13, Proposition 5.23; Problem 5.1: see F7 and Section 6 |
| Garcia–Mashreghi–Ross [GMR]; Poltoratski–Remling [PR] | agree |
| Koide [Ko] | abstract only: a positive solution of finite energy, support an interval, critical for no compact polar set. Agrees |
| Companion paper [CPV] | Theorems 1 and 4 agree |

Not opened (standard facts, or data only): Ambrosio–Fusco–Pallara, Coifman–McIntosh–Meyer, Federer, John–Nirenberg, Léger, Mattila's paper and book, Melnikov, Melnikov–Verdera, Tolsa 2000, Volberg.

No text from a public copy of this repository was used.

## 5. Numerical checks

`check_formulas.py` (output in `check_formulas.txt`):
1. \(\min S=0\) over random triangles, for \(\Phi\) from (6.2) and for free admissible values.
2. Lemma 3.2(b) for a discrete measure: relative difference \(2\cdot10^{-16}\).
3. Theorem 4(b) for two arcs of a graph: \(|\mathcal C\nu_E-2\sinh(b/2)|\le1.1\cdot10^{-13}\) off the graph, principal values on \(E\) at most \(7\cdot10^{-13}\).
4. The example in Remark 10.2: mass \(0.8+0.2=1\); principal value \(-e/(abx)\) up to \(2\cdot10^{-13}\).
5. The integrals over \(L\) in Lemma 6.2.

`check_optional.py`: the identity used in Section 6 below, for unions of one, two and four intervals; differences below \(3\cdot10^{-12}\).

## 6. Optional addition: a complete form of Corollary 1.2

This is not a correction. It is stronger than the draft and needs a second check before it is used. Statement, for a bounded Borel set \(E\subset\mathbb R\) of positive length:

> Let \(\partial_eE\) be the set of all \(x\in\mathbb R\) such that every open interval around \(x\) meets both \(E\) and \(\mathbb R\setminus E\) in sets of positive length. The measure \(\nu_E\) is \(P\)-critical for a compact polar set \(P\) if and only if \(\partial_eE\subset P\).

Proof (complete in the diff). In \(\mathbb C_+\) the functions \(e^b-1\) and \(1-e^{-b}\) have negative imaginary parts, and both are \(|E|/z+O(|z|^{-2})\) at infinity. So they are the Cauchy transforms of positive measures \(\rho_1,\rho_2\), and \((\mathcal C\nu_E)^2=e^b+e^{-b}-2=\mathcal C\rho\) with \(\rho=\rho_1-\rho_2\). By (9.3) the first variation of the energy is \(-\operatorname{Re}\int h\,d\rho\). So \(\nu_E\) is \(P\)-critical if and only if \(\operatorname{supp}\rho\subset P\). Off \(\partial_eE\) the function \((\mathcal C\nu_E)^2\) is holomorphic. At a point of \(\partial_eE\) it is not, because its boundary values are at most \(-4\) on \(E\) and at least \(0\) off \(E\).

Consequences:
- Corollary 1.2 of the draft, with a proof that does not need the connectedness argument.
- The support of \(\nu_E\) can be an interval: take \(E\subset[0,1]\) such that \(E\) and \([0,1]\setminus E\) meet every subinterval in sets of positive length.
- \(\nu_E\) is critical for a finite set only if \(E\) is a finite union of intervals, up to a set of length zero. So the second question in [VA, Problem 5.1] (positive solutions that are absolutely continuous on finitely many analytic arcs, finite sets) also has a negative answer.

Caution for the last point. After [MFR, Conjecture 5.13] an affirmative answer to this second question is stated as a consequence of [MFR, Proposition 5.23]. That proposition assumes that \((\mathcal C\mu)^2\) is a rational function, and \((\mathcal C\nu_E)^2\) is in general not rational. The optional text says this in one sentence. Credit: according to its abstract, [Ko] also represents the first variation by a signed measure that determines the fixed sets, and the example there has an interval as support and a density. So the idea is not new and [Ko] would give the same negative answer; the optional text cites it for the first point. New here is only the description for all sets \(E\).

## 7. House style

Author line and `pdfauthor` are exactly as required. There is one unnumbered Acknowledgments subsection with the required sentence. Novelty is claimed with "As far as we know" and only for Theorem 2(a) in the generality stated, Theorem 1 and Theorem 4(b), (c); after F4 this is consistent with Section 1.3. No internal jargon and no names of project members. I looked at the images of all pages; the layout is fine.

## 8. For `STATUS.md` after the fixes

- Tolsa 2007 can be moved to the list of opened sources (Theorems 1.1 and 1.3).
- The bibliography has one more entry (Preiss): 25 entries plus the companion paper.
- The items under "Checked by only one of the two checks so far" now have a second check (Section 3 above).
