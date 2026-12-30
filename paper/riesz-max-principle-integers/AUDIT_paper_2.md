Curated by Paata Ivanisvili

# Paper audit 2 of 2: paper/riesz-max-principle-integers (N047), commit babe29bbb

**Verdict: ACCEPT WITH FIXES.** One major issue (Lemma 4.4 is false as printed; Theorems 1 and 2 depend on it; complete repair below), no fatal issue, three minor ones.
main.tex md5 bc86d446ddfdbda28a85e6e5168a4b11 (1075 lines, 22 pages). Report finished 06:37 PT, 30 December 2026. The other auditor's report was not read.

## 0. What was done

- Sections 2 to 8 were derived again step by step from main.tex; Section 1 was compared with them and with the sources. The PDF was used for the first page, the metadata, the page count and the numbering, not for a second full reading.
- Own programs (folder `n047_AUDIT_paper_int_2_code/`), written independently; the programs of the target were neither opened nor run: `sign_condition.py`, `freezing_test.py`, `smoothing_test.py`, `apply_corrections.py`.
- Compared with the source: [CI] Thm 2, [Z] Thm 2 and Prop. 8.1, [Y] Thm 2, [MP] Thms B and F; [EN18] Conj. 1.1, Thm 2.3; [JN19] Question 1.2(a), Section 2.3; [ENV14] Section 17. Of [JNT18] and [ENV25] only the title pages. **Not opened:** [Stein], [CoverThomas]; the formula quoted from [Stein] was tested numerically through the multiplier C_k (6 cases, relative difference below 1e-10).
- The repair of Lemma 4.4 is mine. It was derived by hand and supported by a Monte Carlo test, but nobody else has read it. **It should be checked by a second reader before the merge.**

## 1. Statements

| Statement | Result |
|---|---|
| Theorem 1 (maximum principle, n <= s < n+eta) | VALID WITH FIX (issue 1). `AUDIT.md` records a separate first proof by other means, audited as VALID WITH FIXES; I did not read it. The gap concerns the proof in this paper |
| Theorem 2 (density bound) | VALID WITH FIX (issue 1) |
| Theorem 3 (Theorem T, all real 1 < s <= d-2) | VALID; does not use Section 4 |
| Lemmas 2.1, 2.2, 2.3, 2.4, Section 2.7, Remark 2.5 | VALID |
| Lemmas 3.1, 3.2, 3.3, 3.4 | VALID |
| Lemmas 4.1, 4.2, 4.3, (4.5), (4.6) | VALID |
| **Lemma 4.4** | **FALSE as printed for a_1 > 1/2**; VALID with the repair |
| Proposition 4.5 | GAP (its proof uses Lemma 4.4); VALID with the repair |
| Proposition 5.1, Lemmas 5.2, 5.3 | VALID, given Proposition 4.5 |
| Proposition 5.4, Lemmas 6.1, 6.2, 6.4 | VALID; one constant exponent a = -b, so issue 1 does not occur |
| Lemma 6.3 | VALID WITH FIX (issue 3, wording) |
| Section 7; Remarks 8.1, 8.2, 8.3 | VALID |

**Pairs (n,d).** The form is positive at a = 0 exactly for the pairs in (1.2): no mismatch for d <= 80, k <= 100 and for d <= 300, k <= 3 (grid of 4001 values of T in [1e-4, 1e4]; numerical evidence). For all d this follows from Step 2 of Lemma 3.1 and the failure of (4,12), (5,8), (6,6) at T -> 0. The list of open integers on sheet N047 is the complement of (1.2) (d <= 300).

**The three fixes of audit_hostile_T.md** (dim L = m through G_j in Lemma 2.3; integer times and the set S in 2.6; the range t >= t_j+2T_j-1 in 2.7) are built in correctly.

## 2. Issue 1 (MAJOR): Lemma 4.4, proof, step (2), line 596

**What is wrong.** For l_1 < e^(-L) l_2 the text bounds the kernel of the frozen weight w_i by (4.7) with the weight w-hat. This needs w_i(l_1) <= C w-hat(l_1). But a is nonincreasing, so w <= w_i everywhere, and w_i(l_1)/w(l_1) = exp(2 int_(iL)^(log 1/l_1) (a_i - a) dt) is unbounded. Test (s=2, a_1=0.9, delta=0.02, L=5, T_*=20): the quotient of the two sides is 1.2e3, 3.2e13, 3.7e293 for log(1/l_1) = 40, 60, 400.

**The lemma itself fails for 1/2 < a_1 < 1** (its constants must not depend on mu). Example, derived by hand: s = n, masses c rho^n eta(y_j) with smooth radial densities on balls of radius rho around the points y_j of a lattice of step M rho in an n-plane, eta a cut-off, M large and c small but fixed, rho -> 0. Then theta <= 1, |V| <= eps on supp mu and E <= CW, so the right side stays bounded. For a window with a_i = a_1 (T_* >= 2L) the pairs in one ball contribute to Q_i(lambda_i) at least c' rho^(1-2a_1), because the isotropic mean of the kernel has the coefficient (1/2)(1-(n+1)/d) + (1-a)/(n-1+2a) > 0; different balls contribute less by the factor M^(1-n-2a_1), everything else is bounded. So the left side tends to infinity.

**Consequence.** Proposition 5.1 is used with a_1 = 1-1/i, so a_1 > 1/2 is needed. The source has the same step (`blind_reconstruction_2.md`, C5); audit_hostile_T.md says that it does not certify Parts B to E.

**Repair.** Smooth lambda_i by rotations and dilations of size e^(-L) before the form is used. The smoothed kernel does satisfy (4.7) with w-hat, P stays controlled, and Proposition 4.5 keeps its statement (with L >= L(zeta,k)). Monte Carlo test (d=4, s=2, L=3 and 5): smoothed kernel divided by the bound at most 0.37 for all log(1/l_1) <= 200, the unsmoothed one up to 6e136. The ten replacements W0 to W9 belong together. The exact strings are in `apply_corrections.py`, which applies all 14 replacements of this report and checks that each old text occurs once; in W1 the new text starts a new paragraph.

**W0** (line 578). Old:

```latex
Let $L\ge2$, and let $\psi_i$
```

New:

```latex
Let $L\ge L_0$ with a large constant $L_0=L_0(d)$, and let $\psi_i$
```

**W1** (line 582). Old:

```latex
By Lemma~\ref{lem:form}, $\mathcal Q_i(\lambda_i)\ge0$.

\begin{lemma}\label{lem:windows}
```

New:

```latex
Since $a$ is nonincreasing, $w\le w_i$, and $\frac{w_i}w$ is not bounded at distances that are much smaller than $r_{i+2}$. Therefore we smooth $\lambda_i$ at the relative scale $e^{-L}$ before we use the form. Let $\varsigma(\sigma,O)=\varsigma_1(\sigma)\varsigma_2(O)$ be a smooth probability density on $\R\times SO(d)$ with support in the $e^{-L}$-neighbourhood of $(0,I)$, $\varsigma\le Ce^{L(1+d(d-1)/2)}$ and $\varsigma_2(O'OO'^{-1})=\varsigma_2(O)$. For a signed measure $\lambda$ on $\R^d\setminus\{0\}$ let $\lambda^\sharp$ be the mean of the images of $\lambda$ under the maps $v\mapsto e^\sigma Ov$ with respect to $\varsigma$. We have $K(e^\sigma Ov)=e^{-s\sigma}OK(v)$, and the mean of $O$ is $\gamma_1I$ with $|\gamma_1-1|\le Ce^{-L}$. So
\begin{equation}\label{eq:sharp}
P_{\lambda^\sharp}(r)=\gamma_1\int\varsigma_1(\sigma)\,e^{-s\sigma}P_\lambda(e^{-\sigma}r)\,d\sigma .
\end{equation}
In particular $P_{\lambda_i^\sharp}(r)=0$ for large $r$, and $\mathcal Q_i(\lambda_i^\sharp)\ge0$ by Lemma~\ref{lem:form}.

\begin{lemma}\label{lem:windows}
```

**W2** (line 587). Old:

```latex
\sum_{i\ge2}\int\chi(x)\mathcal Q_i(\lambda_i^x)\,d\mu(x)\le
```

New:

```latex
\sum_{i\ge2}\int\chi(x)\mathcal Q_i\bigl((\lambda_i^x)^\sharp\bigr)\,d\mu(x)\le
```

**W3** (line 596). Old:

```latex
(2) \emph{Freezing $a$.} For $e^{-(i+2)L}\le r\le e^{-(i-1)L}$ we have
```

New:

```latex
(2) \emph{Freezing $a$.} For $e^{-(i+3)L}\le r\le3e^{-(i-1)L}$ we have
```

**W4** (line 596). Old:

```latex
So the difference of the kernels $\Tsym$ for $w$ and for $w_i$ satisfies \eqref{eq:k1} on the window with the additional factor $C(\delta L^2+\one_{\{l_1<e^{-L}l_2\}})$. For $l_1<e^{-L}l_2$ we have $1\le L^{-2}(1+\log\frac{l_2}{l_1})^2$. By \eqref{eq:k2}
```

New:

```latex
Let $T^i$ be the kernel $\Tsym$ for $w_i$ in place of $w$, and let $T^{i,\sharp}(v,u)$ be the mean of $T^i(gv,g'u)$, where $g=e^\sigma O$ and $g'=e^{\sigma'}O'$ are independent with the density $\varsigma$. Then $\iint T^i\,d\lambda^\sharp\,d\lambda^\sharp=\iint T^{i,\sharp}\,d\lambda\,d\lambda$. We claim that on the window
\begin{equation}\label{eq:smooth}
|T^{i,\sharp}-\Tsym|\le C\bigl(\delta L^2+e^{-L/2}+\one_{\{l_1<e^{-L/2}l_2\}}\bigr)\,l_1^{1-s}l_2^{-s-1}\bigl(\wh(l_1)+\wh(l_2)\bigr).
\end{equation}
Let first $l_1\ge C_0e^{-L}l_2$, with a large constant $C_0=C_0(d)$, or $l_1\ne|v-u|$. Then all distances that occur are at least $e^{-(i+3)L}$, and $w_i\le Cw$ there. So $|T^i-\Tsym|$ is at most $C\delta L^2$ times the right side of \eqref{eq:k1}. Also, $T^i$ is Lipschitz with the constant $C\frac{l_2}{l_1}$ times this right side with respect to the group variables, so $|T^{i,\sharp}-T^i|$ is at most $Ce^{-L}\frac{l_2}{l_1}$ times it. Let now $l_1=|v-u|<C_0e^{-L}l_2$ and $\kappa=e^{-L}|v|\ge e^{-(i+2)L}$. The law of $gv$ has a density of at most $C\kappa^{-d}$, and $|gv-g'u|\le C\kappa$. Since $s-1+2a_i<d$, the mean of $|gv-g'u|^{1-s}w_i(|gv-g'u|)$ is at most $C\kappa^{1-s}w_i(\kappa)\le C\kappa^{1-s}\wh(\kappa)\le Cl_1^{1-s}\wh(l_1)$, where the last step is \eqref{eq:w} with $2l_0<s-1$; and the mean of $|gv-g'u|^{1-s}$ is at most $C\kappa^{1-s}\le Cl_1^{1-s}$. So \eqref{eq:k1} for $T^i$ gives $|T^{i,\sharp}|\le Cl_1^{1-s}l_2^{-s-1}(\wh(l_1)+\wh(l_2))$. This proves \eqref{eq:smooth}. For $l_1<e^{-L/2}l_2$ we have $1\le4L^{-2}(1+\log\frac{l_2}{l_1})^2$. By \eqref{eq:k2}
```

**W5** (line 598). Old:

```latex
With \eqref{eq:k1} and Schur's test the terms of $\iint\Tsym d\lambda_id\lambda_i$ that contain $\nu_i$
```

New:

```latex
By \eqref{eq:smooth} the kernel $T^{i,\sharp}$ satisfies \eqref{eq:k1} on the window. With Schur's test the terms of $\iint T^{i,\sharp}d\lambda_id\lambda_i$ that contain $\nu_i$
```

**W6** (line 600). Old:

```latex
We have $|a^2w-a_i^2w_i|\le C\delta L^2w$ on the window, $P_{\lambda_i}=\psi_iP$ and $\sum_i\psi_i^2=1$.
```

New:

```latex
We have $|a^2w-a_i^2w_i|\le C\delta L^2w$ on the window, $P_{\lambda_i}=\psi_iP$ and $\sum_i\psi_i^2=1$. By \eqref{eq:sharp}, $|P_{\lambda_i^\sharp}(r)-P_{\lambda_i}(r)|$ is at most $Ce^{-L}|P(x,r)|+Cr^{-s}\mu_x(A_r)$ with $A_r=\{v:|\log\frac{|v|}r|\le e^{-L}\}$, and $r^{-s}\mu_x(A_r)\le C\theta(x,2r)$. By Fubini's theorem $\int\wh(r)\,\theta(x,2r)\,r^{-s}\mu_x(A_r)\frac{dr}r\le Ce^{-L}\int\wh\,\theta^2\frac{dr}r$. With \eqref{eq:P} the replacement of $P_{\lambda_i^\sharp}$ by $P_{\lambda_i}$ costs at most $Ce^{-L/2}(E+1+\eps^2W)$.
```

**W7** (line 609). Old:

```latex
Let $\delta L^2\le1$ and $L\ge L(\zeta)$.
```

New:

```latex
Let $\delta L^2\le1$ and $L\ge L(\zeta,k)$.
```

**W8** (line 619). Old:

```latex
\mathcal Q_i(\lambda_i)\ge c\,w(r_i)r_i^{2a_i}\int\bigl|(\zeta^i*M_{k\iota}[\lambda_i])'(t)\bigr|^2dt,
```

New:

```latex
\mathcal Q_i(\lambda_i^\sharp)\ge c\,w(r_i)r_i^{2a_i}\int\bigl|(\zeta^i*M_{k\iota}[\lambda_i^\sharp])'(t)\bigr|^2dt,
```

**W9** (line 625). Old:

```latex
We replace $\lambda_i$ by $\psi_i(t)\mu_x$. The terms
```

New:

```latex
As $\varsigma_2$ is a class function, $M_{k\iota}[\lambda^\sharp](t)=\gamma_k\int\varsigma_1(\sigma)e^{-(s+a_i)\sigma}M_{k\iota}[\lambda](t+\sigma)\,d\sigma$ with $|\gamma_k-1|\le C_ke^{-L}$. So $\zeta^i*M_{k\iota}[\lambda_i^\sharp]$ is $\gamma_k$ times the convolution of $M_{k\iota}[\lambda_i]$ with a function that differs from $\zeta^i$ by $O(e^{-L})$ in $C^1$, and we may replace $\lambda_i^\sharp$ by $\lambda_i$. Then we replace $\lambda_i$ by $\psi_i(t)\mu_x$. The terms
```

## 3. Minor issues

2. *(minor, attribution)* Abstract and Section 1. [EN18] introduces Conjecture 1.1 as "the following well-known conjecture" and cites an earlier form (Volberg, Eiderman, Uspekhi Mat. Nauk 68 (2013), Conjecture 7.3, for signed measures). M1a, M1b.
3. *(minor, wording)* Lemma 6.3, Step 4. The printed bound for e(x_m,t'-h)^2 alone is not enough, since M(x_m,t'-h)/M' may be as large as e^(b_2 h), which would spoil the degree 7/4. Assumption (i) gives what is needed. M2.
4. *(minor)* End of 6.4. Later the bound M(y,Lambda_i) <= C is used for all y in B(0,1), not only near L. M3.

**M1a** (line 61). Old:

```latex
Eiderman and Nazarov \cite[Conjecture~1.1]{EN18} conjectured that for these measures
```

New:

```latex
The following well-known conjecture is stated in \cite[Conjecture~1.1]{EN18}: for these measures
```

**M1b** (line 49). Old:

```latex
Eiderman and Nazarov conjectured that $\sup_{\R^d}|R^s\mu|
```

New:

```latex
A well-known conjecture, stated by Eiderman and Nazarov, says that $\sup_{\R^d}|R^s\mu|
```

**M2** (line 902). Old:

```latex
for fixed $h$ and large $m$ $e(x_m,t'-h)^2\le Ce^{3h/2}e_m^2$.
```

New:

```latex
for fixed $h$ and large $m$ $\mathcal M(x_m,t'-h)\,e(x_m,t'-h)^2\le8e^{3h/2}\mathcal M'e_m^2$, that is, $\int\dist(y,L_m^h)^2\varpi(e^{-h}y)\,d\sigma_m\le Ce^{(n+2)h+3h/2}e_m^2$.
```

**M3** (line 843). Old:

```latex
around the points of $L\cap B(0,1)$, converges uniformly
```

New:

```latex
around the points of $B(0,1)$, converges uniformly
```

## 4. Optional

1. Section 1, d-1 < s < d: [EN18] says that [ENV14] assumes smooth densities (and [ENV14] treats the plane). Add "(for smooth densities; the general case follows by mollification)".
2. Abstract: the statement on reflectionless measures needs the growth condition mu(B(x,r)) <= r^s; say "of s-dimensional growth".

## 5. Records

- `blind_reconstruction_2.md` (C5), `reading_integrator.md` ("C5: correct") and `AUDIT.md`, line 65 ("no gap") need a note on issue 1; STATUS.md ("No other mathematical change") needs a line on the smoothing.
- Sheet N047 calls this paper the complete proof of the third Theorem and of Statement T. For the third Theorem this is right only after the repair. Otherwise the sheets N047 and N052 agree with the paper where they quote it.

## 6. Formal points

First page and pdfauthor, acknowledgments: correct. No other names of products or companies, no e-mail address, no undefined reference, 22 pages, 11 references, all cited. With all 14 replacements: three runs, 22 pages, no undefined reference, main.tex md5 da28ca774885a8aae9ac167f61fb458d.
