Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.**
- Paper: `EX/n054_paperI_audit_version/` (Paper I of N054, "Complex measures with vanishing Cauchy transform and planar flat surfaces"), main.tex md5 4ddee485b9c42e20d076bf1998c74278.

Auditor 1. The report of auditor 2 is not read. Started 30 December 2026, 15:13, finished 15:52 (Pacific time).

# Audit of Paper I (problem N054)

## 0. Summary
**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 8, COSMETIC 9. All theorems, propositions and lemmas are correct; only Lemma 2.8(b) has to be stated a little weaker (nothing depends on the difference), and Remark 12.3 needs its hypothesis. I read the new parts first (Section 10; 9.4, 9.5; 2.7(c); 4.4; Section 7; Section 6; 11.1 Step 4; 12.4, 12.5; Examples 13.5, 13.6) and derived every step; then the rest line by line. The proof of the list (Theorem 1.2) is complete. The minor issues are half sentences that are missing in proofs (issues 3 to 7), one theorem that is quoted for finite measures and used for infinite ones (issue 6, repaired by a change of time), one quotation and one conclusion that say too much (issues 1, 2).

## 1. Verdict per statement
| statement | verdict | remark |
|---|---|---|
| Theorem 1.1 | VALID | |
| Theorem 1.2 (a), (b) | VALID | proofs in Sections 4 and 6 to 11 |
| Theorem 1.3 (a), (b), (c) | VALID | (c): degenerate case, issue 17 |
| Theorem 1.4 (a), (b), (c) | VALID | |
| Definitions 2.1 to 2.6 | consistent | the same as in INTERFACE.md (compared by a program) |
| Text after Definition 2.1 on (S4) | FALSE CONCLUSION | issue 2 |
| Lemma 2.7, **(c) new** | VALID | |
| Lemma 2.8 (a) | VALID | |
| Lemma 2.8 (b) | VALID WITH FIX | issue 3 |
| Lemmas 2.9, 2.10 | VALID | |
| Theorem 2.11 | quoted correctly | compared with [S], [Z], [At] |
| Proposition 3.1 | VALID | proof: one sentence more (issue 3) |
| Proposition 3.2 | VALID | |
| Lemmas 4.1, 4.2, 4.3, **4.4 (new form)** | VALID | |
| Proposition 5.1, Lemmas 5.2 to 5.4, Remark 5.5 | VALID | |
| Lemma 6.1, **6.2 (Cartan)**, 6.3, 6.5 | VALID | |
| Lemma 6.4 | VALID | proof of (c): issue 4 |
| Lemma 7.1, **Proposition 7.2 (weak limits α_j)** | VALID | issue 5 (one sentence) |
| Lemmas 8.1, 8.2, Proposition 8.3 | VALID | cosmetic: issue 9 |
| Lemma 9.1 | VALID | proof: issue 5 |
| Lemma 9.2, Proposition 9.3, Lemma 9.5 | VALID | Section 9.5: issue 6 |
| **Lemma 9.4 (strip of triple width)** | VALID | cosmetic: issue 10 |
| **Lemma 10.1** | VALID | |
| **Proposition 10.2** | VALID | proof: issue 7 |
| **Section 10.3 (N), Remark 10.3** | VALID | |
| Proposition 11.1, **Step 4** | VALID | cosmetic: issue 11 |
| Section 11.2, Propositions 11.2, 11.3, Section 11.5 | VALID | |
| Example 12.1 | VALID WITH FIX | sign, issue 12 |
| **Proposition 12.2 (rational squares)** | VALID | |
| Remark 12.3 | VALID WITH FIX | hypothesis missing, issue 8 |
| Example 12.4 | VALID | |
| **Proposition 12.5 (real measures)** | VALID | |
| Remark 12.6 | VALID WITH FIX | issue 13 |
| Example 13.1, Proposition 13.2, Examples 13.3, 13.4 | VALID | |
| **Examples 13.5, 13.6** | VALID | also checked numerically |
| Section 13.5 | VALID | |
| Abstract, Sections 1.1 to 1.7 | correct up to issues 1, 8, 14 | |

## 2. Issues, with old and new text
FATAL: none. MAJOR: none. MINOR: 8 (issues 1 to 8). COSMETIC: 9 (issues 9 to 17). Every old text occurs exactly once in main.tex; the text with all changes compiles (51 pages, no undefined references, no overfull boxes, no changed number of a theorem, section or equation).

**Issue 1 (minor, quotation).** In \cite{JN} a measure is by definition non-negative (Section 2 there: "By a measure, we shall always mean a non-negative locally finite Borel measure"). The quoted sentence is about the finite *non-negative* measures; here it stands directly after the definition of the complex solutions, as if it were about them.
- Section 1.1, line 70. Old:
```latex
``The full characterization of them is still unknown'', write Jaye and Nazarov \cite[Section~1.2]{JN}, and for complex measures without atoms
```
  New:
```latex
About the finite positive measures $\nu$ with $C(\nu)=0$ $\nu$-almost everywhere Jaye and Nazarov write: ``The full characterization of them is still unknown'' \cite[Section~1.2]{JN}, and for complex measures without atoms
```

**Issue 2 (minor, wrong conclusion).** "Condition (S4) cannot be omitted without a replacement" does not follow from the example: Paper II says that in Example 6.4 (S4) *and the last part of (S3)* are violated. Moreover (S4) follows from (S2), (S3) and the injectivity in (P) (Lemma 0 in the text of constructor B; remark 3 in Section 5 of INTERFACE.md asks not to write such a sentence).
- Section 2.2, after Definition 2.1, line 193. Old:
```latex
Condition (S4) cannot be omitted without a replacement: there are connected spaces with (S1), (S2) and (P) that have no embedding \cite[Example~6.4]{II}.
```
  New:
```latex
The conditions (S3) and (S4) cannot both be omitted: there are connected spaces with (S1), (S2) and (P) that have no embedding \cite[Example~6.4]{II}; in this example (S4) and the last part of (S3) are violated.
```

**Issue 3 (minor, Lemma 2.8(b)).** The lemma says that the sets T *in (S)* can be chosen such that W and ιW are disjoint. The proof removes from T a set of measure o(r). After that (S3) is clear only for all s∈Σ outside of a set of measure o(1), because the removed lines can use up a fixed part of k_s for few s; but (S) asks |(−l,l)∖Σ|≤ωr. For the applications the weaker statement is enough: in Section 3 only sets of measure o(1) in the window matter. Proposition 3.1 can stay as it is (Paper II quotes it), with one sentence at the end of Step 4.
- Lemma 2.8(b), line 307. Old:
```latex
For almost every $x$ and all $l,\om$ the sets $T$ in \textup{(S)} can be chosen for small $r$ such that $W=\{\phi_s\psi_tx:|s|<l,t\in T\}$ and $\iota W$ are disjoint.
```
  New:
```latex
For almost every $x$, all $l,\om>0$ and all small $r$ one can remove from the set $T$ in \textup{(S)} a set of measure $\le\om r$ such that afterwards $W=\{\phi_s\psi_tx:|s|<l,t\in T\}$ and $\iota W$ are disjoint.
```
- proof of Proposition 3.1, Setting, line 381. Old:
```latex
Let $T,\Sigma$ be the corresponding sets, $T$ as in Lemma~\ref{lem:halfturn}(b).
```
  New:
```latex
Let $T,\Sigma$ be the corresponding sets. Until the end of Step~4 we remove from $T$ a set of measure $o(r)$ as in Lemma~\ref{lem:halfturn}(b).
```
- the same place, line 385. Old:
```latex
preserve the measure and satisfy $|\Theta_r(s,t)-(s,t)|\le2N\om(r)$.
```
  New:
```latex
preserve the measure and satisfy $|\Theta_r(s,t)-(s,t)|\le2N\om(r)$; the points that $\Theta_r$ maps to the part removed from $T$ form a set of measure $o(1)$, too.
```
- proof of Proposition 3.1, end of Step 4, line 418. Old:
```latex
since $\widetilde R_r(\tU_r)$ is contained in $R_r(\{rt\in T\})$ up to a set of measure $o(r^2)$.
```
  New:
```latex
since $\widetilde R_r(\tU_r)$ is contained in $R_r(\{rt\in T\})$ up to a set of measure $o(r^2)$. The points of $U_r$ with $rt$ in the part that was removed from $T$ are treated like those of $V'$; so (b) and (c) hold for the original set $T$, too.
```

**Issue 4 (minor, proof of Lemma 6.4(c)).** The set Ω∩⋃_{j>N}B_j is empty, and Σρ_j<∞ says nothing on |ν|. What is needed is that |ν| of the points outside of B_1,…,B_N and inside of the later discs and the boundary terms with j>N tend to 0.
- proof of Lemma 6.4(c), line 832. Old:
```latex
Since $\sum_j\rho_j<\infty$, the length of $c_l\cap\bigcup_{j>N}B_j$ and $|\nu|(\Om\cap\bigcup_{j>N}B_j)$ tend to $0$ as $N\to\infty$; so the measures converge in total variation, and we get the formula for $\Om$.
```
  New:
```latex
Let $\Om^N=\C\setminus\bigcup_{j\le N}B_j$. By (b) the discs $B_l$, $l>N$, do not meet $c_1,\dots,c_N$. So the measure that belongs to $B_1,\dots,B_N$ differs from $\nu^\Om$ in total variation by at most $|\nu|(\Om^N\setminus\Om)+2\sum_{j>N}|m_j|$. This tends to $0$ as $N\to\infty$, and we get the formula for $\Om$.
```

**Issue 5 (minor, Sections 7.5 and 9.1).** The images of ds dv under ζ_n have the density |F_n^Ω|² only if dv is replaced by the flux of the F_n-lines; one has to say that both agree in the limit. In the proof of Lemma 9.1 the first "up to o(1)" and the "+o(1)" are not explained: points of A_{j,n} on lines that do not start in V could a priori have a positive measure, since a small flux does not bound it. The comparison of the total masses, which is there already, gives this, too, if it is formulated for |F_n^Ω|²dA.
- Section 7.5, before Proposition 7.2, line 963. Old:
```latex
the measure $dv$ and the flux of the lines at their starting points differ by at most $2\pi\|\nu_n^\Om-\nu^\Om\|$.
```
  New:
```latex
the measure $dv$ and the flux of the lines at their starting points differ by at most $2\pi\|\nu_n^\Om-\nu^\Om\|$. So for a subsequence the density of the flux with respect to $dv$ tends to $1$ in measure on $V$, and in the limits below the flux can be replaced by $dv$.
```
- proof of Lemma 9.1, line 1104. Old:
```latex
The measure of $\{\zeta_n\in A_{j,n}\}$ is $\int_{A_{j,n}}|F_n^\Om|^2dA+o(1)\to\int_{A_j}|F^\Om|^2dA$, and by \eqref{eq:isomorphism} this is the measure of $\{\zeta\in A_j\}$. So the part of $\{\zeta_n\in A_{j,n}\}$ on the lines that do not stay in $A_{j',n}$ has a measure whose upper limit is at most the integral of $1-\alpha_{j'}(v)$ over $\{(s,v):\zeta(s,v)\in A_j\}$; this tends to $0$ as $j'\to\infty$.
```
  New:
```latex
For the measure $|F_n^\Om|^2dA$ the set $A_{j,n}$ has the measure $\int_{A_{j,n}}|F_n^\Om|^2dA\to\int_{A_j}|F^\Om|^2dA$, and by \eqref{eq:isomorphism} this is the measure of $\{\zeta\in A_j\}$. So the points of $A_{j,n}$ that do not lie on lines which start at points of $V$ and stay in $A_{j',n}$ have a measure whose upper limit is at most the integral of $1-\alpha_{j'}(v)$ over $\{(s,v):\zeta(s,v)\in A_j\}$; this tends to $0$ as $j'\to\infty$, and it also gives the $o(1)$ above.
```

**Issue 6 (minor, a theorem quoted outside of its setting, Section 9.5).** The theorem of Ambrose and Kakutani is about finite measures (in the literature it is quoted for Lebesgue probability spaces; I could not open the paper). Here μ(M) can be infinite, and it is infinite whenever there is an end. A change of time gives the general case. The chosen points form a null set, so they have to be shifted to become points "of this kind".
- Section 9.5, line 1173. Old:
```latex
By the theorem of Ambrose and Kakutani \cite{AK} we can choose, measurably, on almost every orbit of $\phi$ a sequence of points of this kind that divides the orbit into bounded intervals.
```
  New:
```latex
We can choose, measurably, on almost every orbit of $\phi$ a sequence of points that divides the orbit into bounded intervals, and after a shift of all these points by a suitable time almost all of them are points of this kind. For a finite measure the first statement is the theorem of Ambrose and Kakutani \cite{AK}. In general let $\rho>0$ be a function in $L^1(M)$ that is continuous along the orbits. On the set where $\int_0^\infty\rho(\phi_sx)\,ds=\int_{-\infty}^0\rho(\phi_sx)\,ds=\infty$ we use the theorem for the measure $\rho\mu$ and for the flow with the same orbits and the time element $\rho\,ds$, which preserves $\rho\mu$. On every other orbit one of these integrals is a finite, strictly monotone function of the point $x$; so it singles out one point of the orbit, and we take the points at integer distances from it.
```

**Issue 7 (minor, proof of Proposition 10.2: half sentences that are missing).** (a) An orbit that stays in B can also tend to another atom of ν_n in B; these orbits have a small flux. (b) e itself meets k_s([0,t']) twice. (c) That the orbit of φ^n through x stays on the sheet 1 does not follow from Lemma 9.2 alone (two changes of the sheet within a short time have to be excluded; the bound by the flux at the charges would give K𝔡, which is not small); it follows from the convergence of L_n and T_n. (d) Definition 2.5 asks that the half-orbits *in A_j* meet the loop; so the crossing has to come after the beginning of the half-orbit in A_j.
- proof of Proposition 10.2, loops in S_n, line 1249. Old:
```latex
an orbit that stays in $B$ on the sheet $1$ tends to $x_j$. Let $\mathcal L$
```
  New:
```latex
almost every orbit that stays in $B$ on the sheet $1$ tends to an atom of $\nu_n$, and those that tend to an atom different from $x_j$ have a flux $\le2\pi|\nu_n|(B\setminus\{x_j\})$. Let $\mathcal L$
```
- the claim, line 1249. Old:
```latex
does not meet $\gamma^n$, and all curves in $\mathcal L$ cross it exactly once.}
```
  New:
```latex
does not meet $\gamma^n$, and all other curves in $\mathcal L$ cross it exactly once.}
```
- proof of the claim, line 1251. Old:
```latex
So those that meet a charge of $\nu_n$ in $B\setminus\{x_j\}$ belong to a set of numbers $s$ of measure $\le C\mathfrak d$.
```
  New:
```latex
So those that meet $\gamma^n\cap B$ or tend to an atom of $\nu_n$ in $B\setminus\{x_j\}$ belong to a set of numbers $s$ of measure $\le C\mathfrak d$.
```
- proof of the claim, end, line 1255. Old:
```latex
Every curve in $\mathcal L$ runs from $c$ to $x_j$; so it crosses the closed curve,
```
  New:
```latex
Every other curve in $\mathcal L$ runs from $c$ to $x_j$; so it crosses the closed curve,
```
- points of M on the curves in L, line 1257. Old:
```latex
are close to the orbit of $x$ in the times $|a|\le2K$. So for large $n$
```
  New:
```latex
are close to the orbit of $x$ in the times $|a|\le2K$, and for most $x$ they change the sheet as often as this orbit and at almost the same times, since $\zeta_n^{-1}\to\zeta^{-1}$, $L_n\to L$ and $T_n\to T$ (proof of Lemma~\ref{lem:convergence}). So for large $n$
```
- loops in M, line 1263. Old:
```latex
applies to the pairs of $x$ and points $y\in A_j$. So all half-orbits in $A_j$ except for a flux $C\mathfrak d$ meet $\mathcal K_x$.
```
  New:
```latex
applies to the pairs of $x$ and points $y\in A_j$. If $x=e(s)$, then by Cauchy's theorem, as above, $k_s$ crosses a curve $e'\in\mathcal L$ in a point $e'(s')$ with $|s'-s|<C_1$; so for large $S$ the crossing takes place after the beginning of the half-orbit in $A_j$, except for a flux $\mathfrak d$. So all half-orbits in $A_j$ except for a flux $C\mathfrak d$ meet $\mathcal K_x$.
```

**Issue 8 (minor, Remark 12.3 and Section 1.4: hypothesis missing).** Without "no atoms and ν(ℂ)=0" the remark is false: for ν(ℂ)≠0 the polynomial P has the degree 2, q dz² has a double pole at ∞, and M is not compact. In Section 1.4 the sentence stands after one on solutions without atoms and with ν(ℂ)=0, but it does not refer to it.
- Section 1.4, line 149. Old:
```latex
The solutions with a rational square on three disjoint arcs belong to
```
  New:
```latex
The solutions of this kind on three disjoint arcs belong to
```
- Remark 12.3, line 1481. Old:
```latex
Let $(\cC\nu)^2$ be rational and let $\supp\nu$ be the union of three disjoint arcs
```
  New:
```latex
Let $\nu$ be as in Proposition~\ref{prop:rational}, and let $\supp\nu$ be the union of three disjoint arcs
```

**Issue 9 (cosmetic, Section 8.2).** The gaps of K^n and the lines that are not good are of the order ω'r, not o(r), and ℓ has to be measured on K^n.
- Section 8.2, line 1030. Old:
```latex
equal to $-F^\pm(x)\tau_x\ell$ with $b=-\Im(F^\pm(x)\tau_x)\ell+o(r)$, where $|\ell|$ is the distance of the points;
```
  New:
```latex
equal to $-F^\pm(x)\tau_x\ell$ with $b=-\Im(F^\pm(x)\tau_x)\ell+O(\om'r)$, where $|\ell|$ is the length of the part of $K^n$ between the points;
```

**Issue 10 (cosmetic, proof of Lemma 9.4).** The slits shift the crossings by up to ω_1r/10; so k_s^n(t), |t|<r, is inside of the strip only if |t_±| exceeds r by more than that. The interval below still has the length 3ω_1r/2>ω_1r.
- proof of Lemma 9.4, the strip, line 1156. Old:
```latex
with $r<|t_\pm|<(1+2\om_1)r$, $t_-<0<t_+$.
```
  New:
```latex
with $(1+\frac12\om_1)r<|t_\pm|<(1+2\om_1)r$, $t_-<0<t_+$.
```

**Issue 11 (cosmetic, Section 11.1, Step 1).** For the second estimate the way from c_{j,i_0} to c_{j,i} has to take less than the time l.
- Section 11.1, Step 1, line 1302. Old:
```latex
Let $\beta$ be the flux of $\phi'$ at the first entrances into $B_{j,i}$ after a point outside of $B_{j,i_0}$;
```
  New:
```latex
Let $\beta$ be the flux of $\phi'$ at the first entrances into $B_{j,i}$ after a point outside of $B_{j,i_0}$, if this point was passed less than the time $l$ before;
```

**Issue 12 (cosmetic, Example 12.1).** The sign is not explained. With G on the left side of ∂G it is +.
- Example 12.1, line 1388. Old:
```latex
the new solution has the additional density $\mp\cC\nu\,dz/(\pi i)$ on $\partial G$.
```
  New:
```latex
the new solution is $\nu+\frac1{\pi i}\,\cC\nu\,dz|_{\partial G}$, where $\partial G$ has the positive orientation.
```

**Issue 13 (cosmetic, Remark 12.6).** The remark speaks of all positive solutions, with or without atoms; only those without atoms have one end.
- Remark 12.6, line 1528. Old:
```latex
gives a second description of the same measures, by a flat surface with one end.
```
  New:
```latex
gives a second description of the same measures, by a flat surface with one end over $\infty$ and one end for every atom.
```

**Issue 14 (cosmetic, Section 1.5).** Section 4.5 does not use the criterion of \cite{At} but its method (the square has a limit only after division by a slowly varying factor).
- Section 1.5, line 152. Old:
```latex
By a criterion from \cite{At}, in which nothing is assumed about the measure, $C(\nu)=0$ at almost every jump.
```
  New:
```latex
By the method of a criterion from \cite{At}, in which nothing is assumed about the measure, we get $C(\nu)=0$ at almost every jump.
```

**Issue 15 (cosmetic).** The entries \cite{Ran} and \cite{Glue} are never cited. Cite them, or delete them.
- proof of Lemma 6.1, line 762. Old:
```latex
agree off $O$ up to a polar set. Their difference
```
  New:
```latex
agree off $O$ up to a polar set \cite[Chapter~4]{Ran}. Their difference
```
- Section 1.6, line 157. Old:
```latex
the present approach is different, and it does not use the potential.
```
  New:
```latex
the present approach is different, and it does not use the potential. Gluing data and typical positive solutions are studied in \cite{Glue}.
```

**Issue 16 (cosmetic, notation).** From (7.7) on A_j={W_j>c_j^*} is "fixed"; in Section 10 A_j is an end, and in Section 11.1 it is the old set again.
- Section 10, introduction, line 1222. Old:
```latex
If $\nu$ has no atoms, only Section~\ref{ss:conditionN} is needed. Let
```
  New:
```latex
If $\nu$ has no atoms, only Section~\ref{ss:conditionN} is needed. In this section $A_j$ denotes the ends, not the sets $\{W_j>c_j^*\}$ of Section~\ref{s:limits}; in Section~\ref{ss:lemma9} $A_j$ has the old meaning again. Let
```

**Issue 17 (cosmetic, Section 12.3, degenerate case).** For a set Γ of one point (ν=mδ_x is allowed in Theorem 1.3(c)) the lower bound for the length is false. The proof stays correct, because then nothing is claimed on Γ.
- Section 12.3, boundary values, line 1397. Old:
```latex
Moreover $\cH(\Gamma\cap B(y,r))\ge r$ for $y\in\Gamma$ and small $r$, because $\Gamma$ is connected.
```
  New:
```latex
Moreover, if $\Gamma$ has more than one point, then $\cH(\Gamma\cap B(y,r))\ge r$ for $y\in\Gamma$ and small $r$, because $\Gamma$ is connected; if $\Gamma$ is one point, then $\cH(\Gamma)=0$, and the following statements on almost every $x\in\Gamma$ are empty.
```

## 3. Quoted results, compared with the sources
- **[S]** (paper/pv-cauchy-structure, version 2): Theorem 2 (the set X(ν), decomposition with μ°) and Theorem 4(c) say what is quoted. **[Z]** (paper/cauchy-pv-zero-density): Theorem 1 with h=0, Ω=ℂ. **[At]** (paper/pv-cauchy-complex-atoms, version 2): Theorem 1.1(b), Corollary 1.5(b). **[Co]** (paper/cauchy-combs, version 1.2): Lemma 10.4 (Privalov, cones, components of ℂ∖Γ) fits the use in Section 12.3; its hypotheses (Γ closed, connected, locally finite length) are those of Theorem 1.3(c). The numbers were checked by compiling these papers. All versions named in the bibliography are the current ones.
- **[II]** (draft in targets/cauchy-transform-zero-9/paper_II): Theorems 1.1, 1.2, 1.3 and Example 6.4 have these numbers and say what is quoted, except for the conclusion in issue 2.
- **Jaye–Nazarov**, arXiv:1409.8556: the quotation is word for word in Section 1.2; "measure" means a non-negative measure there (issue 1). **Melnikov–Poltoratski–Volberg**, arXiv:0704.0621: the quotation is correct ("A full description of this class and the (disjoint) class of reflectionless measures remains an open problem", Section 1); reflectionless measures are complex and without atoms there.
- **Ambrose–Kakutani**: see issue 6. **Fuglede, Hélein, Hersch, Mattila–Melnikov, Coifman–McIntosh–Meyer, Ambrosio–Fusco–Pallara (Proposition 4.4), Falconer (Theorem 3.14, Corollary 3.15), Federer (3.2.29), Masur–Smillie (Section 4), Thurston (Proposition 3.1)**: known to me in the form in which they are used; not opened.
- The sheet N054, Theorem 2, agrees with Theorems 1.1 to 1.4 (its factor 1/4π for the jumps of ε is 1/2π for the jumps of 1_{M_+} here).

## 4. Optional improvements
- **4.1.** Section 1.4: "With two or more ends the surface is not free" is shown there for three ends only. Add: "and there is a surface with two ends that has no such embedding (Example~\ref{ex:twoends})".
- **4.2.** One could say after Definition 2.2 that for planar surfaces (S4) follows from the other conditions; the proof is in the project text of constructor B (Lemma 0).
- **4.3.** Section 11.3 uses r_m=8P|θ_m|, while the sets 𝒳_{n,m} of Lemma 9.4, which are quoted there, use r_m=2^{−m}. Another letter would help.
- **4.4.** Section 9.3, "Near y_q": for fixed r and n→∞ the statement on the means follows from F_n^Ω→F^Ω in L¹_loc and (7.1); (7.2) is not needed.
- **4.5.** A short list of notations (A_j, J, K, T, D, W have several meanings) would help the reader of Sections 6 to 11.

## 5. Notes: what was derived again, section by section
**Section 2 (derived line by line; 2.7(c) first).**
*Lemma 2.7:* (a) countable decomposition of (−l,l)² by (S2) with r=2^{−k} and Borel–Cantelli, exceptional times by (S4); (b) from (a) with O=A×(−1,0); (c) pairs (x,y): (S4) for the null set {s: φ_s x∈O}; pairs (x,x): U_x is null and φ-invariant, {b: ψ_b x∈U_x} has measure 0 by (S2) at a density point, Fubini; pairs (x,ιx): the same with (S4) at ιx; **new pairs (ψ_b x,φ_a x):** U_y null for a.e. y=φ_a x, the image of da db under ψ_bφ_{−a}y has a density by (a): correct. (2.2): correct. *Lemma 2.8(a):* s'+s''≈a(x), t'≠t'' against (S2): correct. *2.8(b):* the disjointness is correct, but after the removal of a set of measure o(r) from T it is not clear that (S3) stays true for every s∈Σ with |(−l,l)∖Σ|≤ωr (only for all s outside of a set of measure o(1)); see the issues. *Lemmas 2.9, 2.10:* correct (|dW(Z_φ)|²+|dW(iZ_φ)|²=|∇W|²|Z_φ|²).

**Section 3 (derived line by line).** Orbits avoid points: λ=log log has finite energy, O_x has no finite boundary point: correct. Step 2: translation estimates in s and t (three pieces, 2.7(c) for the pairs (ψ_b x_0,φ_a x_0)), weak limits of g_r∘R_r and g_r∘R̃_r, ΔY=−2Y_s×Y_t=−|∇Y|²Y, Hélein, degree one: correct. Step 3: p_{ηr}=p_r/η+o(1), the case p_r→0 gives c_{ηr}=(c_r/η)(1+o(1)), contradiction to c_r→0; a_r−z_0=o(|b_r|) by summation: correct. Step 4: norm of the weak limit, equi-integrability on W∪ιW: correct. Proposition 3.2: (a) 3π>2π; (b) three steps, b_r/b'_{r'}→±1 with a constant sign, Lebesgue's theorem for the finite sets 𝒳_l; pairs (x,x) by (x',ψ_tφ_a x'); (c) density 0 or 2: correct.

**Section 4 (derived line by line; 4.4 first).** *Lemma 4.4 (closed discs, new):* chains of typical orbit pieces, the first time on c∪ιc is the same for Z_1 and Z_2 by 3.2, the side is decided by the direction of arrival; jumps with Z_1∈V_{k,j}⊂D_{j,q} have Z_2 in the closed disc: correct. *Lemma 4.1:* sides (left to right for forward ends), G^+ small, disjoint loops by (4.1) and 2.7(b), different ends by flux ≤2^{1−i}: correct. *Lemma 4.2:* 1/(L(z)−L(w))=(z−a)−(z−a)²/(z−w): correct. *4.3:* 2∂̄f·conj(Z_φ), ν_k(ℂ)=0 because F_k∈L², missing jumps, m(c)=∓(t'+ia')/2π (both signs of a' checked), ν(D)=m(c): correct. *Lemma 4.3:* the three cases (measures r/8, r/8, r/4−o(r)), same direction at ιp: correct. *4.5:* (4.5) to (4.7), Steps 1–4, the mean of 1/(y−w), oddness, conclusion with 2.11(a), (b): correct.

**Section 6 (derived line by line; Cartan's lemma first).** *Lemma 6.1:* u_L=max(u,−2L), Green's formula in B(0,10R), splitting of σ at −3L, balayage out of O={u<−5L/2} (Kellogg for the irregular points, u'≥u on B(0,5R)), Cauchy: correct with absolute constants. *Lemma 6.2:* **Cartan's lemma with proof:** −u(z)≤C(Λ,R) if |σ|(B(z,t))≤Λt^{1/2}, Vitali with t_z<(‖σ‖/Λ)², Σ5t_i≤5(Σt_i^{1/2})²≤5(‖σ‖/Λ)²: correct; W_j→1 and density 1 at ℋ¹-a.e. x by Borel–Cantelli; ũ≥u−log 16 on |z|<2R (the text has log 32), 2L≥4: correct; (b) with L_n=‖σ_n‖^{−1/2}: correct. *Lemma 6.3:* correct. *Lemma 6.4:* (6.2), b_{n,j}, (6.3) by Chebyshev with weights (n+1)^{−2}, Stokes' formula with ν^∂=(2πi)^{−1}F dz, Σ_j b_{n,j}≤(n+2)2^{−n}, (d) by the maximal function: correct; one slip in the passage N→∞ (see the issues). *6.5, Lemma 6.5:* order of the poles, (D1)–(D3), signs F_n^±τ=∓iπg_n, flux π|Re g_n|ds on each side, Re ν_n^∂=(2π)^{−1}Im(F_n dz), Poincaré recurrence and Poincaré–Bendixson: correct.

**Section 7 (derived line by line; the limits α_j first).** *(7.1):* F^±=∓iπg/τ on E, F^+=−2πig/τ on the clockwise circles: correct. *7.1, 7.2:* Egorov, the maximal function 𝔪_σ, boxes with a²+4κ²<1, fluxes (1+O(ω))2π|Re ν^Ω|(Q_b), vertical sides ≤Cω|ν^Ω|(Q_b) by κ=ωc_0²/10: correct. *7.3:* mean over the graphs h·min(|ξ−a|,|ξ−a'|), dyadic rings, angle ≥5ϑ_0: correct. *Lemma 7.1, 7.4:* wrong directions have flux ≤Cω; Euler's formula for graphs without digons (also if not connected): ≤3|𝔅|−6; four cuts, 15|𝔅| bundles: correct. *Proposition 7.2:* T_n Cauchy in measure, Cauchy's theorem in D(e,e'), the choice of j after the boxes for the lengths outside and before the boxes for the lengths inside (no circle), c_j^* by Fatou, translation estimate C_S(r+ω^{1/2}): correct. **New: α_j as weak* limits, ∫(1−α_j)dv≤Ce_j, (7.6), then Fatou for j→∞: correct** (dv and the flux of the F_n-lines differ, but the ratio of the densities tends to 1 in measure).

**Section 8 (derived line by line).** *Lemma 8.1:* Helly, maximal theorem, Borel–Cantelli in k: correct. *(8.1):* s+it−s'=∫F_n dz from x to x' up to O(ω'r), λ_v=−Im g/Re g: correct (ℓ is the length of the part of K^n between the points). *Lemma 8.2:* good lines, |N|≤Cω'r² (one crossing, da=ds), Cauchy on N, no exit from G, density |F(z_0)|², (7.6) with α_j>3/4: correct. *Proposition 8.3:* divergence-free field 1_Y·conj(e^{iθ}F), dp_1∧dp_2=sin(θ_1−θ_2)|F|²dx∧dy, bound (π/2)e_j: correct.

**Section 9 (derived line by line; 9.4(ii) and 9.5 first).** *9.1, Lemma 9.1:* L(v)>0, recurrence for "next line on the sheet 1", ζ_n^{−1}→ζ^{−1} in measure by comparison of the total masses: correct (the "+o(1)" needs one more half sentence, see the issues). *Lemma 9.2:* βΛ≤(4πβlΛ)^{1/2}, Λ≥(i−i_0)log 2, dominated convergence over j: correct. *Lemma 9.4:* choice of the indices n (χ>η_m at x_0, infinitely many n), gluing at y_q because −F^−=F^+, slits ≤ω_1r/10, (i), (iii): correct; **(ii) with the strip of triple width:** on one sheet the strip over I is a plane domain, the points ψ_{τ'}^nφ_s^n x_0 are inner points on the left of h_0^n: correct; the margin for t_± is a little too small (see the issues). *9.4:* T={χ_T>½}, area formula for approximately differentiable v(t), 𝔫≤1, limits of the laws of ((s,t),Θ_n(s,t)): correct (|B_s|≤20ω_1r). *9.5:* measurable cross-section, O_1 null, doubling of the points of O_1, (S4): correct. *Lemma 9.5:* ∫N^B over {N^B≥2}≤2r|J_B∖Σ|, weak convergence of indicator functions to an indicator function, (b), (c): correct; **order of the subsequences (new):** (a), then (b), (c) for further subsequences: correct. *9.7:* (S1) by Fatou along n with t∈T_n; B^φ in two cases: correct. *(9.1), (9.2):* correct.

**Section 10 (new; every step derived first of all).** *10.1:* c_{j,i} meets no other disc for i≥i(j) because |m_j|≤2^{−i−l}|m_l| fails; Im(m dz/(z−x))=Re m dα, flux t_j±𝔡: correct. *Lemma 10.1:* finite lines of Ω_{i'}, Σ over l≠j with limsup ≤C|ν|(B∖{x_j}), lower limit of the bad sets, Borel–Cantelli with Σ𝔡_{j,i'}: correct. *10.2:* flux of A_j^* from above and below, the cut at |Z−x_j|=λ (both cases), disjointness, ⋂φ_s A_j=∅: correct. *Proposition 10.2, loops in S_n:* exits only through c' (∫_{c'}dα≤2𝔡/|Re m|, ψ-flux ≤C𝔡), P.–B. with (D1), directions 1/m^n and i/m^n on the cylinder, orientation (clockwise for Re m<0, counterclockwise for Re m>0), it'−a'=∓2πim+O(𝔡)=it_0−a_0+O(𝔡) in both cases, one crossing: correct. *Points of M on 𝓛:* the bound "total length ≤2 on every piece" avoids the factor K; N_n has length ≤C𝔡 on every piece of length 1, average over a∈[0,1]: correct. *Loops in M:* limits by 9.5(c), (a) along the indices n for which x is good; no double points (p≠t', p≥t_0−C𝔡, ψ_{t'−p}x=φ_{a'}x excluded); exactly once by (2.1): correct. Three half sentences are missing (see the issues). *10.3 (N) by the chain rule:* ∫dc of the variation ≤2/i, both ≤16/i for some c∈(¼,¾), circles with 4∫|F||dz|≤C|m_j|: correct. *Remark 10.3:* correct.

**Section 11 (derived line by line; 11.1 Step 4 first).** *Step 1:* flux of the entrances by Banach's formula, (6.2) and the third bound in 6.4(a); correct with β for the entrances of the orbits of Y_{j,i} (see the issues). *Step 2:* Vitali, ∫_{B(y,2η)}|F|≈4π²|g(y)|η², every visit is an entrance for small η: correct. *Step 3:* Im(F_n/q)=±Im((F_n−F)/F): correct. ***Step 4 (new, written out in full):*** existence of η, a_1, G_0 from the failure of the claim; Lebesgue's theorem for v↦1_{G_0}(·,v)∈L¹(ds), then for s, uniform l_1, r_1 on G; order η, a_1, l_1, j, k, x_0, r, n; v_1, v_2 (depending on n) by Lemma 8.1(a), the maximal function of 1−α_j and Step 3; most of B lies over D; no crossing of the long sides, no visit of the short sides (distance ≥η/2, approximate continuity of the end points); points over D on bad lines ≤δ_k r by Helly and the maximal theorem; Σ of the errors (2a_1δ_k+η_j^{1/2}l_1+o(1))r against ≥cηl_1r: correct. *No turning back:* σ continuous, injective, |σ'|=1, σ'=ε(φ'_a x): correct. *Step 5:* the rule at E, exclusion of the same line by 2.8(a) for φ': correct. *11.2:* correct. *Proposition 11.2 (11.3):* θ_m→θ_0 in the separable space, W=se^{−iθ}, 2P|sin θ_m|≤r_m/4, average over (a,b), density ≤1/|sin θ_m|, |b−b'|≥½p_0|θ_m| if 40ωP≤p_0, contradiction to (S2): correct. *Proposition 11.3 (P), 11.5:* correct.

**Section 12 (derived line by line; 12.4 and 12.5 first).** *12.1:* same flows by 11.1; ε' constant on most small loops (a jump in (0,t') gives ∫n_ψ≥1); ιA_j with residue −m_j: correct. *Example 12.1:* the sign of the additional density depends on the orientation (see the issues). *12.2:* ε'=±1 constant, f_t=if_s, removable zeros of Q: correct. *12.3:* strong tangent, Privalov, no jump where g≠0 (windows for Z_1 and Z_2 with the same R_r), the five removed sets (i)–(v), |Im(q/F)||F|²≤|q||F−q|: correct. ***12.4 (new):*** ν(γ)=−(e+e')/2πi (sign checked), order k−2 at the angle kπ; poles of q: |ν|=π^{−1}|q|^{1/2}ℋ¹|_𝒥, n(r)≥1 for odd k, k=2 by the rays, residue ±Res h≠0, at ∞ q=O(z^{−3}); at least four simple poles; triangulation quoted; flows by 11.1, embeddings by 1.3(c): correct. *Remark 12.3:* correct for ν without atoms and with ν(ℂ)=0 (this has to be said). *Example 12.4:* X hyperbolic by the even reflection of functions with small energy, all N allowed, infinite length because Γ=∂N∪arcs would be connected: correct. ***12.5 (new):*** which hypotheses on Im g are used; p_1 and U; precise representatives at the end points (polar sets have length 0), θ'=cos²θ: U(ζ(s,v))=U(x)+s on [0,L(v)]; σ, τ: correct.

**Section 13 (derived line by line; 13.5, 13.6 first).** *(13.1), transformation law:* mean of the error ≤C|ν|(B(x,3r)∖{x}), β'=(β−κm)/L'(x), a_j(L∘Z)=L(a_j(Z)): correct; numbers of the points a for 1, 2, ≥3 ends: correct. *Example 13.1:* (i) |arc integral|=(2|m|/π)2^l, change of the means ≤C2^l8^{−l}; (ii) masses 1, 1, −½: balanced; outer arcs of L(±G_l) at ρ_l(1+8^{−l})±ρ_l²/2, thickness ρ_l8^{−l}≫ρ_l²: correct. *Proposition 13.2:* z=1/(cp)−b/m+O(p), −z²F(z)=m/w−b+O(w): correct. ***Example 13.5 (new):*** β_1=−m_2, β_2=m_1, a_1=−m_1/m_2, a_2=1+m_2/m_1, a_3=m_2/(m_1+m_2); a∈{0,1,∞} impossible; a_1=a_2 iff m_1²+m_1m_2+m_2²=0, then a_3=a_1 and m_3/m_2=e^{∓2πi/3}·…: correct. ***Example 13.6 (new):*** h'(0)/h(0)=¾, a_1=4/7, a_2=5/2: correct. *13.5 (Theorem 1.4(c)):* mass l/π+(2π−2l)/2π=1, Y simply connected and hyperbolic, monodromy −1 at P and Q, ∂̄F_0=πν_0, h injective off N^+, a_2(Z_1)=0, a_1(Z_1) with h'(0)=1−η/p², h''(0)=−2η/p³, equality only for p²=2η: correct.

**Section 5 (derived line by line).** *(5.1):* φ=(i/π)R/ρ_+ from (T2): correct. *Lemma 5.2:* partial fractions, both signs: correct. *Lemma 5.3:* (a) Cauchy's formula with contours on the arcs; (b) C(κ)=−Q_0, ρ𝒞σ=Q_1+Σ…: all signs recomputed; (c) 4/5=1/4+11/20, mean of the boundary values −iπβ: correct. *Lemma 5.4:* Step 1 (|C_rφ|≤1+cA_0 off K), Step 2 (weak*), Step 3 (−3ε𝒞φ(a), 2ε<3ε), Steps 4, 5 (‖ν'−ν‖≤(8+1+4+1)ε): correct. *5.4, Remark 5.5:* 14·2^{−n−4}<2^{−n}; C_*(ν_n−ν)→0 a.e. by (T1) and Borel–Cantelli: correct.

**Section 1.** Every sentence was compared with the theorems and with the sources; the points found are in the issues. Theorem 1.1 follows from Theorem 1.2 (end points = atoms of ν̂): correct.

## 6. Tests with my own programs
All programs are my own (kept on my machine); evidence only.
- **Stars of folded regular m-gons**, m=3, 4, 5, 7: the measure with the density (i/π)F_+dw on the m arms, F=z^{−2}(1−z^{−m})^{−1/2}, has the transform F (error <10^{−12} at random points), the principal value at a point of an arm is 0 (error of the cut-off 10^{−6}), and ν(arm)=−(side vector)/(2πi).
- **Example 13.6:** a_1=0.5714285714=4/7 and a_2=2.5 from the integrals over [1,2]; total mass 1. **Example 13.5:** a_1=a_2=a_3 exactly for m_1/m_2=e^{±2πi/3}.
- **Theorem 1.4(a):** 200 random families of up to 5 point masses, L(z)=1/(z−a): a_j(L∘Z)=L(a_j(Z)), also for the end at ∞ (centre of mass), error 3·10^{−30}. **Section 13.5:** a_1(Z_1) from the Laurent series of F_0/h' agrees with the formula, error 10^{−27}. **Example 13.1(i):** the change of the integral is 2^{l+1}|m|/π.
- **Loops at an end (Definition 2.5, Proposition 10.2):** 𝒞ν=e^{iθ}(z+1)/(z((z−1)(z−2))^{1/2}), both flows integrated numerically from a point near 0, θ=0.7, 5.1 (forward end) and 2.0, 3.6 (backward end): the first crossing is ψ_{t'}x=φ_{a'}x with t'=2π|Re m| and a'=∓2πIm m to 6 digits, as in the text.
- **Formal test:** all replacement texts of Section 2 were inserted and compiled.

## 7. Credits, literature, formal points
- **Formal points:** author line and pdfauthor "Curated by Paata Ivanisvili"; acknowledgment sentence word for word; no other name of a company or product, no e-mail address; no "??", no undefined or double label; the PDF (50 pages) is the one that the source gives; no overfull box; three figures, readable and in accordance with the text.
- **Bibliography:** compared with the Crossref data base: Ambrose–Kakutani, Bøgvad–Shapiro, Coifman–McIntosh–Meyer, Fuglede, Gendron–Tahar (2), Jaye–Nazarov, Martínez-Finkelshtein–Rakhmanov, Mattila–Melnikov, Melnikov–Poltoratski–Volberg, Masur–Smillie, O'Neil, Thurston, Tolsa: correct. Tolsa–Verdera, Hélein and Hersch were not found there and were not compared. Two entries are not cited (issue 15).
- **Novelty:** one short search (measures with vanishing Cauchy transform and flat or half-translation surfaces): nothing that contains Theorems 1.1 to 1.4. The sentence in Section 1.6 is right.
- **What is not claimed** (Section 1.4, end of Section 13): correct and complete as far as I see.

FINISHED
