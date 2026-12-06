# Audit #2: "An $n^{7/2}$ bound for the variance of the number of nodal domains of random spherical harmonics" (P. Ivanisvili)

## Verdict: PASS WITH MINOR REVISIONS

The main theorem is correctly proved. I found no mathematical error in any proof. Every explicit constant I recomputed matches the paper, and the numerical claims reproduce independently, apart from the last-digit slips listed below. The novelty framing is honest, citations are accurate, the writing rules are satisfied, and the paper compiles cleanly.

**Required minor revisions**

1. **"Termwise arguments stop at 7/2"** (Section 1.4, first two sentences; Remark 8.1, "Thus every argument that bounds $|J(\xi)J(\eta)K|$ termwise is limited to the exponent $\frac72$").
   - **The gap.** As written, the conclusion does not follow from the premise. $V(n)\ge c\,n^{7/2}$ is a lower bound on the paper's *final upper bound*, which is reached only after further losses ($|J|\le2$, the Hessian moment $\le 8\sigma_n^4$, Minkowski). It is not a lower bound on the termwise integral $\int_0^1\iint|JJK|\gamma_t$ itself.
   - **The claim is true for the kernel $4|K|$.** Fischer's inequality gives $\det\Sigma_t\le\det(A\oplus A)=\frac1{16}$. The conditional Hessian moment is bounded below for $d(p,q)\ge R_0$. Hence $\int_0^1\iint|K|p_t\ge c\,\nu^4\int_{-1}^1|P_n|\ge c'n^{7/2}$.
   - **With $J$ kept inside, it is unproved.** $J\in\{-2,0,2\}$ (Remark 3.7), so a lower bound would need pivotal densities to be bounded below.
   - **Fix.** Either say "the present chain of estimates (and any argument replacing $JJK$ by $4|K|$) cannot go below $7/2$" and add the two-line justification above, or soften to "the method".
2. **BMM24 hypothesis misstated** (Section 1.4, last sentence: "For fields with integrable correlations … a central limit theorem holds [BMM24]").
   - BMM24's CLT (Theorem 1.2 under Assumption 1.1) needs polynomial decay with exponent $\beta>9d$, which is far stronger than integrability. Its positive-variance statement (Theorem 1.3) also needs $\int q>0$.
   - Suggested rewording: "for fields with sufficiently fast polynomial decay of correlations a CLT holds".
   - Optional, same sentence: BMM25 Theorem 3 gives $\operatorname{Var}N(R)=\sigma^2R^d+o(R^d)$ with $\sigma^2\in[0,\infty)$, and BMM25 lists positivity as open. "Of volume order" is BMM25's own abstract wording, but "at most of volume order, with an explicit constant $\sigma^2\ge0$" would be more precise.
3. **"We quote it"** (Section 1.1). The quoted text is verbatim, but it is an excerpt from the middle of NS20's first paragraph. NS20 opens with $\mathbb E N=(c+o(1))n^2$ and concentration, and closes with the generality of its lower bound; both parts are omitted. Write "we quote the relevant part of it" or mark the omissions with ellipses.
4. **Numerical slips in Section 8** (evidence only; no proof is affected). Each was confirmed by two or three independent computations.
   - $V(5)/5^{7/2}=1.0704$; the table prints **1.071** (should be 1.070).
   - $V(7)/7^4=0.26346$; the text prints **0.264** (should be 0.263).
   - The planar-limit minimum on $[1,5]$ is $\min s_\infty=s_\infty(1)=2.6425\cdot10^{-6}$; the text prints **$2.665\cdot10^{-6}$**. I confirmed $s_\infty(1)$ three ways: the Bessel formula, the direct $6\times6$ spectral covariance determinant, and $s_{20000}(1)$.
   - Likewise, the large-$n$ minimum of $s_n/\min(\rho,1)^{10}$ on $[0.0441,3]$ is attained at $\rho=1$ and equals $\approx2.6425\cdot10^{-6}$. The printed "about $2.645\cdot10^{-6}$" is the value on the 300-point log grid, which straddles $\rho=1$.
5. **Cosmetic.** The title of Section 3 (`main.tex` line 132, "…structure of $N$") produces two hyperref "Token not allowed in a PDF string (math shift)" warnings. Use `\texorpdfstring{$N$}{N}`.

**Optional suggestions**

- Section 1.4 says "$\operatorname{Var}N/n^2$ stays between 0.11 and 0.14". My 12,000 samples at $n=10$ give $0.110\pm0.0014$, which is on the edge; "about 0.11–0.14" would be safer.
- Lemma 6.6's range $[40,\pi\nu/2]$ is empty for $n\le24$. This is harmless, since the lemma is only used with $\pi\nu/2\ge R\ge40$, but a word would help.
- For the intro attribution of the chaos vanishing: GMPPS25 Corollary 2.18 states $E[1]=E[2]=0$. Its hypothesis $E(t\gamma)=E(\gamma)$ for all real $t$ makes $E$ even, which kills all odd chaoses, so the attribution is fine. GMPPS25 Corollary 2.19 (Betti numbers for random spherical harmonics) applies to $N$ even more directly.

---

## 1. Scope and method

- **Read:** `main.tex` in full, line by line (`main.pdf` is the same text; see Section 7).
- **Literature:** NS09 (`data/src/P040/main.tex`) and NS20 (`data/src/P127/variance-final-June2020.tex`). From arXiv sources:
  - BMM25 = 2303.07823, BMR20 = 1811.08169, BMM22 = 1908.10708, BMM24 = 2205.09085;
  - LP26 = 2012.10302, McA26 = 2601.04002, GMPPS25 = 2512.17076.
- **Did not read:** `AUDIT_paper_1.md` or anything under `/workspace/targets/`.
- **Scratch work** was done in `/tmp/audit2`:
  - sympy for the symbolic identities;
  - mpmath at 50–90 digits for $s_n$ and $V(n)$;
  - my own Monte Carlo nodal-domain counter.

## 2. Does the theorem deliver what it claims?

**Theorem 1.1.**

- **(i)** $\operatorname{Var}N(f_n)\le Cn^{7/2}$ with $C$ absolute but not effective.
- **(ii)** $\limsup n^{-7/2}\operatorname{Var}N\le 1/(\pi\sqrt2)=0.225079$.
- **(iii)** Under (ND$_n$), $\operatorname{Var}N\le V(n)$; moreover (ND$_n$) holds for $n\ge n_0$, with $n_0$ not effective.

The chain is complete:

- Theorem 4.1 (identity) feeds Proposition 5.2, Lemma 5.3 and Lemma 5.4, which give (iii).
- Proposition 6.9 gives (ND$_n$) for $n\ge n_1(R)$.
- Section 7 gives (ii), letting $n\to\infty$ and then $R\to\infty$.
- For (i), $R=40$ covers $n\ge n_0$. For $n<n_0$, Courant gives $N\le n^2$ (index $n^2+1$ of the eigenvalue $n(n+1)$), so $\operatorname{Var}N\le n^4\le n_0^{1/2}n^{7/2}$.

The non-effectivity of $C$ and $n_0$ is disclosed prominently: in the abstract, after Theorem 1.1, and in the proof of Proposition 6.9. The numerics are clearly labelled "evidence only".

## 3. Proofs, section by section, with recomputed constants

**Section 2 (facts F1–F6).**

- (F2): the Hessian is traceless on the zero set, since $\Delta f=-f$.
- (F3): parity gives $|K(\pm p,\pm q)|=|K(p,q)|$ and $d(p,-q)=\pi\nu-d$.
- (F4): $N\le n^2$.
- $\sigma_n^2=(\lambda-2)/(8\lambda)\le\frac18$ with $\lambda=\nu^2$ (sympy).

All correct.

**Section 3 (discriminant, bounded variation of $N$).**

- **Lemmas 3.1–3.3** (closed, Lebesgue-null, conic; area formula; $\mathcal H^{D-1}$ local finiteness; $\Delta_{\deg}$ null): correct.
- **Lemma 3.4.** $\mathcal W_2$ is a rank-$(D-6)$ bundle over the 4-manifold $\Omega$, so it has dimension $D-2$ and its image is $\mathcal H^{D-1}$-null. Correct; (ND$_n$) is used exactly here.
- **Lemma 3.5** (isotopy via a time-dependent vector field, boundary-tangent): correct.
- **Lemma 3.6** (constancy; Morse-lemma local model with antipodal transport; $|J|\le2$; $J\mathbf v$ well defined because both factors flip by $(-1)^n$): correct.
- **Remark 3.7** ($J\in\{-2,0,2\}$): correct. A single saddle surgery on disjoint circles in $S^2$ merges two curves or splits one, so each surgery changes $N$ by $\pm1$.
- **Lemma 3.8** ($N\in BV_{loc}$ with $\nabla N=J\mathbf v\,\mathcal H^{D-1}\llcorner\Delta_{\rm reg}$): correct. Gauss–Green on the boxes, plus removability of the closed $\mathcal H^{D-1}$-null set $\Delta_{\rm sing}$ for the bounded function $N$.

**Section 4 (identity).**

- The density $\gamma_t$ of $(X,X^t)$ satisfies $\partial_t\gamma_t=\sum_a\partial_{\xi_a}\partial_{\eta_a}\gamma_t$; the sympy residual is 0.
- The double integration by parts against $\nabla N\otimes\nabla N$ is justified for $t<1$ by Gaussian decay and $|N|\le n^2$.
- $\langle\mathbf v(\xi),\mathbf v(\eta)\rangle=\langle Y(p(\xi)),Y(p(\eta))\rangle=K$.
- Mehler's formula gives $\Phi'\ge0$, and monotone convergence gives $\int_0^1\Phi'=\operatorname{Var}N$.
- **Proposition 4.3.** Odd chaoses vanish by evenness. The second chaos vanishes by $SO(3)$-irreducibility and 0-homogeneity.

All correct.

**Section 5 (two-point bound).**

- **Proposition 5.2.** The constant is $\frac14\cdot4\cdot\frac14=\frac14$: the antipodal 4-fold sum, the area formula, and $\sqrt{\det TT^*}=\det A=\frac14$. Correct.
- **Lemma 5.3.** $\mathbb E|Z|^4=(\operatorname{tr}C)^2+2\operatorname{tr}C^2\le8\sigma^4$, and $8\sigma_n^4\le\frac18$. Correct.
- **Lemma 5.4** (the near-diagonal determinant integral).
  - The Schur complement $(1-t^2)A+t^2S$ is linear in $t^2$, and $3\times3$ Minkowski applies to it.
  - The antiderivative is $\frac{d}{dt}\frac{t}{\alpha\sqrt{\alpha+(\beta-\alpha)t^2}}=(\alpha+(\beta-\alpha)t^2)^{-3/2}$ (checked).
  - Hence $\int_0^1(\det\Sigma_t)^{-1/2}dt\le(\det A)^{-5/6}s^{-1/6}=2^{5/3}s^{-1/6}$.
  - Applying Minkowski to the $6\times6$ matrix linearly in $t$ would only give $s^{-1/3}$, so this step is the right one.
- **Proof of (iii).** $\frac1{8(2\pi)^3}\cdot2^{5/3}\cdot8\pi^2\nu^4=\frac{2^{5/3}}{8\pi}\nu^4$, matching $V(n)$. Finiteness: the integrand is $O(\theta^{-2/3})$ near $0$ and near $\pi$.

**Section 6 (uniform non-degeneracy).** All symbolic identities were verified with sympy.

- **Lemma 6.1 (spectral quantities).**
  - $\alpha_1=-\lambda/4$, $\alpha_2=\lambda(3\lambda-2)/192$, $\alpha_3=-\lambda(5\lambda^2-10\lambda+8)/11520$.
  - $m_4=(3\lambda-2)/(8\lambda)$ and $m_6=(5\lambda^2-10\lambda+8)/(16\lambda^2)$; both also match direct spectral sums.
  - $D_4=(\lambda-2)^2(\lambda-6)/(512\lambda^3)$, with $D_4(3)=25/36864$. $D_4$ is increasing in $\lambda$.
  - $s_n=\det G_4\cdot(1-4\tilde q^2)$. I cross-checked this against $\det(A-B^TA^{-1}B)$.
- **Lemma 6.2 (odd block).** The Gegenbauer ratios are $(\nu^2-2)/4$ and $(\nu^2-6)/6$, and $575/9216\ge1/21$. Numerically, $\min(1-g^2)/(\rho^2/21)=2.7187$ at $n=3$, against the paper's ≈2.72.
- **Lemmas 6.3–6.4 (even block near the diagonal).** The threshold is $\sqrt2/32=0.044194\ge\rho_1=0.0441$. Numerically $\det G_4/(\rho^8D_4/576)\to3.999$, so the bound holds with a factor-4 margin.
- **Corollary 6.5.** $c_1=25/(576\cdot21\cdot36864)=25/445906944=5.6066\cdot10^{-8}$. Numerically $\min s_n/(c_1\rho^{10})=17.49$ at $n=3$ (paper: ≈17.5), rising to ≈60 for large $n$.
- **Lemma 6.6 (far range).** The constants 1.0455, 1.04106, 0.04106 and 9.71543 check, and $9.71543\times1.490712=14.4829\le14.49$. Numerically $\max\rho\beta=5.00$ (paper: ≈5.0), and $s_n-\frac14(1-14.49/\rho)>0$ for $n=26,\dots,3000$.
- **Lemmas 6.7–6.8 and Proposition 6.9.** $s_\infty>0$ by the entire-function argument. Mehler–Heine plus Weierstrass gives uniform convergence on compacts. The compactness choice of $n_1(R)$ is correct and disclosed as non-effective.

**Section 7 (proof of (i) and (ii)).**

- First piece: $3c_1^{-1/6}\rho_1^{1/3}=17.132\le17.2$.
- Second piece: $c(R)^{-1/6}R^2/2$.
- Third piece: Cauchy–Schwarz gives $\nu^4/\sqrt{2n+1}\le(n+\frac12)^{7/2}/\sqrt2$, and $\frac{2^{5/3}}{4\pi}\cdot\frac{4^{1/6}}{\sqrt2}=\frac1{\pi\sqrt2}=0.225079$.
- At $R=40$: $(1-14.49/40)^{-1/6}=1.07785<1.078$, and $1.078/(\pi\sqrt2)=0.24264\le0.2427$.

**Scaling $n^2\cdot n^{3/2}$ and the limit constant.**

- The area factor is $8\pi^2\nu^4\asymp n^4$, and $\int_{-1}^1|P_n|\sim(2/\pi)^{3/2}\big(\int_0^\pi\sqrt{\sin\theta}\,d\theta\big)\,n^{-1/2}=1.217188\,n^{-1/2}$.
- Numerically, $\sqrt n\int_{-1}^1|P_n|=1.18715$, 1.20951, 1.21527, 1.21671 and 1.21707 for $n=10,40,160,640,2560$.
- The Remark 8.1 constant is $\frac1{2\pi}(2/\pi)^{3/2}\int_0^\pi\sqrt{\sin\theta}\,d\theta=0.193722$.
- The Cauchy–Schwarz loss factor is $0.225079/0.193722=1.1619$; numerically $(2/\sqrt{2n+1})/\int|P_n|=1.1619$ for $n\ge160$.

## 4. Numerical sanity checks

**$V(n)$.** I used Gauss–Legendre panels split at the zeros of $P_n$, with $\theta=u^3$ near 0. I cross-checked with adaptive mpmath quadrature for $n=3,5,7$, and the two methods agree to 7 digits.

| $n$ | 3 | 5 | 10 | 20 | 40 | 80 | 160 | 320 | 640 | 1280 |
|---|---|---|---|---|---|---|---|---|---|---|
| mine | 2.4866 | **1.0704** | 0.4832 | 0.2990 | 0.2341 | 0.2099 | 0.2004 | 0.1966 | 0.1950 | 0.1943 |
| paper | 2.487 | 1.071 | 0.483 | 0.299 | 0.234 | 0.210 | 0.200 | 0.197 | 0.195 | 0.194 |

- $V(3)=116.29$.
- $V(n)/n^4=0.7479$, 0.3427, **0.26346**, 0.2127 and 0.1779 for $n=4,6,7,8,9$. The paper prints 0.748, 0.343, 0.264, 0.213 and 0.178.
- The values decrease towards 0.19372, as claimed.

**(ND$_n$) minima.** Each entry is mine, with the paper's value in parentheses.

| $n$ | $\min_{[0.0441,3]} s_n/\min(\rho,1)^{10}$ | $\min_{[3,\pi\nu/2]} s_n$ |
|---|---|---|
| 3 | $8.11\cdot10^{-7}$ ($8.11\cdot10^{-7}$) | 0.01024 (0.0102) |
| 10 | $2.382\cdot10^{-6}$ ($2.38\cdot10^{-6}$) | 0.02125 (0.0212) |
| 400–800 | $2.645\cdot10^{-6}$ on the grid; $2.6425\cdot10^{-6}$ at $\rho=1$ | 0.02266 (0.0227) |

For the planar limit $s_\infty$, the minima are:

| interval | $[1,5]$ | $[5,20]$ | $[20,60]$ | $[60,200]$ |
|---|---|---|---|---|
| mine | $2.6425\cdot10^{-6}$ | 0.1361 | 0.2128 | 0.2369 |
| paper | $2.665\cdot10^{-6}$ (see revision 4) | 0.136 | 0.213 | 0.237 |

**Monte Carlo of $\operatorname{Var}N$.**

- **Implementation:** my own, independent of the paper's. It samples real orthonormal spherical harmonics on a $12n\times24n$ grid and counts sign-pattern components (8-connected positive, 4-connected negative), with the seam and pole identifications.
- **Validation:** 320 rotated zonal harmonics $P_n(\langle x,x_0\rangle)$, including nodal circles through the grid poles, all gave exactly $n+1$ domains.

| $n$ | grid | $M$ | mean domains$/n^2$ | $\operatorname{Var}N$ | $\operatorname{Var}N/n^2$ | paper |
|---|---|---|---|---|---|---|
| 10 | $12n\times24n$ | 4000 | 0.1012 | $10.75\pm0.24$ | 0.108 | 0.101; $11.5\pm0.26$ |
| 10 | $12n\times24n$ | 8000 (new seed) | 0.1013 | $11.09\pm0.18$ | 0.111 | |
| 10 | $24n\times48n$ | 2000 | 0.1006 | $10.63\pm0.34$ | 0.106 | |
| 20 | $12n\times24n$ | 3000 | 0.0722 | $48.8\pm1.3$ | 0.122 | 0.072; $47.8\pm1.1$ |
| 40 | $12n\times24n$ | 1200 | 0.0630 | $189.6\pm7.7$ | 0.119 | 0.063; $196.2\pm6.2$ |

- The means agree exactly with the paper's.
- The variances agree within sampling error: $n=10$ pooled is $\approx11.0$, a 1.7σ difference; $n=20$ is 0.6σ; $n=40$ is 0.7σ.
- Swapping the 8/4 connectivity convention changes the variance by less than 0.4%.
- The data support the paper's qualitative statement that the variance behaves like $n^2$ and sits far below $n^{7/2}$.

## 5. Novelty framing

The framing is honest.

- The paper says plainly that it adapts the BMM25 method. It states that "an expert will regard Theorem 1.1 as the expected outcome of the method of [BMM25] on the sphere", and claims only a complete proof in this setting.
- It credits Vanneuville, as BMM25 does.
- It states what is new: the bounded-variation derivation of the identity without BMR20 or stationarity, the antipodal pairing, and non-degeneracy uniform in $n$.
- **Previous bound $n^{4-2/15}$.** NS20 states it, derived from NS09 Remark 1.2 ($c(\varepsilon)\gtrsim\varepsilon^{15}$), and BMM22 quotes it for spherical harmonics ("$\mathrm{Var}<cR^{4-2/15}$", arXiv source `BMM.tex`, line 158).
- **No better full-sphere bound in LP26.** LP26's theorem for random spherical harmonics (Section 1, "Random spherical harmonics on geodesic balls") covers only geodesic balls of radius at most $\delta$. Its own remark says a union bound recovers NS09 with $\varepsilon^{16}$, which is worse. LP26's planar theorem gives the $R^{4-1/8}$ that the paper (and BMM25) attribute to it.
- The improvement from $4-\frac2{15}$ to $\frac72$ is stated correctly, and the gap to the conjectured $n^2$ is acknowledged.

## 6. Citations

| Reference | Check |
|---|---|
| NS09 | Theorem 1.1 (concentration), Remark 1.2 ($\varepsilon^{15}$) and Remark 1.3 (Bogomolny–Schmit, variance of order $n^2$) are correct. AJM 131(5) 1337–1357. |
| NS20 | The quote is verbatim (it is an excerpt; see revision 3). The "not a regular ensemble" remark is consistent with NS20. J. Math. Phys. 61, 123302. |
| BMM25 | Theorem 2 (formula, derived from BMR20), Theorem 4 ($R^d\int\widetilde K$) and Corollary 2 ($R^{(3d+1)/2}$) are correct. The $R^{4-1/8}$ credit to Priya and the Vanneuville credit are correct. The "discussion after Corollary 2" ($\widetilde K\approx|K|$) exists. AIHP 61(1) 713–745. |
| BMR20 | The covariance formula is proved on manifolds. Ann. Probab. 48(6) 2845–2893. |
| BMM22 | Lower bound of order $R^3$ at certain levels; $4-2/15$ is quoted at line 158. PMP 3, 105–144. |
| BMM24 | CLT, but under $\beta>9d$ decay (revision 2). Ann. Probab. 52(3) 882–922. |
| McA26 | Contains the manifold remark. |
| GMPPS25 | Corollary 2.18 is as cited ($E[1]=E[2]=0$ under irreducibility and 0-homogeneity). Title correct. |
| LP26 | Title, AIHP 62(3), first page 1926 and the arXiv number are correct. I could not verify the end page 1968. |
| Sz75 | Theorem 8.1.1 (Mehler–Heine) is correct. I could not check Theorem 8.21.13 offline; it is used only in Remark 8.1, for the constant 0.1937, which is not claimed. |
| Others | Mil63 Lemma 2.2 (Morse lemma), HPA95/Cha14 (covariance identity), EG92, Fed69, Jan97, dB05 (Hermite–Genocchi), CH53 (Courant) and AT07 are used appropriately. |

## 7. Writing rules and compilation

**Writing rules: satisfied.**

- The only author is `\author{Paata Ivanisvili}`; there is no address, email or thanks line.
- PDF metadata: Author "Paata Ivanisvili", Creator and Producer empty.
- Company names appear only in the final acknowledgment line, "This work was done with Grok Bot and Cursor agents."
- The grep hits "llc" are `\llcorner`. "American Mathematical Society" occurs only in the Szegő series title, which names a society, not a company.

**Compilation: clean.** I compiled a copy in `/tmp/audit2/compile` with `latexmk -pdf`.

- Exit status 0, 2 passes, 12 pages.
- No undefined references or citations, and no overfull or underfull boxes.
- The only warnings are the two hyperref ones in revision 5.
- The text of the recompiled PDF is identical to the shipped `main.pdf`.

---

## Re-review of revised version

### Final verdict: PASS

All five of my required changes are made correctly. I found no new error, and the revised paper compiles cleanly.

**Method.** I word-diffed the revised `main.tex` against my compiled copy of the audited version. I re-checked the new statements against the BMM25, BMM24 and NS20 sources and recomputed the new numbers independently. I did not read `/workspace/targets/` or `AUDIT_paper_1.md`.

### The five required changes

1. **Termwise claim: fixed.**
   - Section 1.4 now says that the majorant $V(n)$ is at least $c\,n^{7/2}$, "so the chain of estimates used here, like the planar majorant of [BMM25], cannot give an exponent below 7/2".
   - The extension to all sign-discarding bounds is now labelled "We expect … but we have not proved this."
   - Remark 8.1 now speaks only of "the chain of estimates in Section 5". It adds that a lower bound for $\int_0^1\iint|JJK|\gamma_t$ "would require a lower bound for the density of pairs of pivotal critical points".
   - The original non sequitur is gone, and every remaining statement is correct.
2. **BMM24 and BMM25: fixed.**
   - BMM25 is now cited as "$\operatorname{Var}N(R)=\sigma^2R^d+o(R^d)$ with an explicit constant $\sigma^2\ge0$ [BMM25, Theorem 3]; its positivity is known only for a restricted class of fields". This matches BMM25 Theorem 3, which assumes Assumption 1 and $K\in L^1$ and gives $\sigma^2\in[0,\infty)$; BMM25 states positivity as an open question.
   - The BMM24 CLT is now stated under "polynomial decay … with an exponent greater than $9d$ (more precisely, of the kernel of a moving-average representation …; the Bargmann–Fock field is an example)". This matches BMM24 Assumption 1.1 ($f=q*W$ with $\max_{|\alpha|\le2}|\partial^\alpha q(x)|\le c|x|^{-\beta}$, $\beta>9d$) and Theorem 1.2 (CLT with $\sqrt{\mathrm{Vol}}$ normalization).
3. **Excerpt wording: fixed.**
   - The lead-in is now "We quote an excerpt (its third to sixth sentences, arXiv version), with displayed formulas set inline and citation labels adapted".
   - I re-counted the sentences of NS20's first paragraph: the quote is exactly sentences 3–6, and it is still verbatim.
4. **Numerical corrections: fixed.** Each value below I recomputed myself.
   - Table: $V(5)/5^{7/2}=1.070$; my value is 1.07042.
   - $V(7)/7^4=0.263$; my value is 0.263455.
   - $\min_{[1,5]}s_\infty=2.643\cdot10^{-6}$, attained at $\rho=1$; my value is $2.6425138\cdot10^{-6}$.
   - The large-$n$ statement is now "tends to $s_\infty(1)\approx2.643\cdot10^{-6}$"; I get $s_{800}(1)=2.64247\cdot10^{-6}$.
   - The author also fixed the same grid artefact at $n=3$: $8.10\cdot10^{-7}$, where I get $s_3(1)=8.10349\cdot10^{-7}$.
   - The new claims that the minima are attained at $\rho=1$ (on $[0.0441,3]$) and at $\rho=3$ (on $[3,\pi\nu/2]$) are correct. For $n=3,4,10,30,100,800$, $s_n/\rho^{10}$ is decreasing on $[0.0441,1]$ and $s_n$ is increasing on $[1,3]$. The values at $\rho=3$ are 0.01024, 0.02125 and 0.02266.
   - Narrowing "$\approx17.5$ on $(0,\rho_1]$" to "on $[10^{-4},\rho_1]$" is accurate; the minimum is 17.494, attained at $\rho_1$.
5. **`\texorpdfstring`: fixed.** The Section 3 title now uses `\texorpdfstring{$N$}{N}`, and the two hyperref warnings are gone.

### No new errors

- **Other edits checked.** None changes any mathematics:
  - the abstract's definition of $N$ as the number of nodal lines;
  - the covariance convention ($\operatorname{Cov}U$ and $\operatorname{Cov}(U,V)$), whose six uses are all consistent with it;
  - Proposition 5.2, Lemma 6.1(b) and Lemma 6.3(c) now say "covariance matrix of";
  - the Remark 3.7 justification (band moves compatible with the co-orientation change the curve count by $\pm1$), which is correct;
  - the GMPPS25 Corollary 2.19 citation, which treats Betti numbers of nodal sets of random spherical harmonics;
  - the remark merging the old Remark 8.2 into Section 1.4;
  - the range note "non-empty only for $n\ge25$" in Lemma 6.6, which is correct ($24\cdot25<(80/\pi)^2=648.5\le25\cdot26$);
  - the rewordings of Theorem 4.1, Remark 4.2, Lemma 3.6 and Lemma 6.7.
- **Monte Carlo table.** The transposed table is unchanged, and every entry matches `code/mc_run.log` after rounding. The `mc_domains.py` figures match `code/mc_domains_output.txt`.
- **Archived outputs.** `code/nondeg_checks_output.txt` and `code/v_quadrature_output.txt` agree with my independent computations to every printed digit.
- **"Relative accuracy $10^{-4}$".** `v_small.py` differs from `v_quadrature.py` by at most $3.7\cdot10^{-5}$ relative error, so the claim holds.
- **Writing rules.** Still satisfied: the only author is Paata Ivanisvili, and company names appear only in the acknowledgment line.

### Compilation

I compiled a temporary copy in `/tmp/audit2/recompile` with `latexmk -pdf`.

- Exit status 0, 12 pages.
- No warnings of any kind: no undefined references, no overfull or underfull boxes, no hyperref warnings.
- PDF metadata: Author "Paata Ivanisvili", Creator and Producer empty.
- The recompiled text is identical to the shipped `main.pdf`.

### Optional wording nit

Section 1.4 says "To go further one has to exploit cancellations in this kernel", directly after "We expect the same … but we have not proved this." The word "has to" depends on that unproved expectation, so "one would presumably have to" would be more accurate. This does not affect the verdict.
