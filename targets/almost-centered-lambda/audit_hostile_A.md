Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (target almost-centered-lambda, problem N029, question (b))

Audited file: `constructor_A.md`, md5 `69b2b2d989201ca1b0866fe9699d1fbf` (unchanged during the audit). Audit: 22 December 2026, 01:20–03:20 PT; the verdicts are those of the version of 02:49 PT, later changes concern only optional remarks. No `blind_*` file of this target was opened before the verdicts were on file. The addendum `constructor_A2.md` has its own report, `audit_hostile_A2.md`.

## 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| Lemma 1 (one scale) | **VALID** | new as far as I can tell (quantitative form of Lemma 1 of the source) |
| Theorem 1: \(\|M_\lambda f\|_p^p\ge(1+c(n,p)\lambda^2)\|f\|_p^p\), all \(n\ge1\), \(p>1\), \(K\), \(0<\lambda\le1\) | **VALID** | new as far as I can tell |
| Theorem 2: balls, \(n\ge3\), \(p>\frac n{n-2}\): \(\varepsilon^*\asymp\lambda^2\) | **VALID** | new as far as I can tell |
| Proposition 3: balls, \(n\ge3\), \(p=\frac n{n-2}\): \(c\lambda^2\le\varepsilon^*\le(1+\lambda)^n-1\) | **VALID** | upper bound known in substance, as the report says; lower bound = Theorem 1 |
| Table in the heading (order \(1\) for \(n\le2\) or \(p<\frac n{n-2}\)) | correct (Zbarsky; N023) | known |

**Required fixes: none.** Optional improvements are in §4. I tried to break every step, re-derived all inequalities by hand, reran the constructor's code and wrote an independent one; I found no gap.

## 2. Line-by-line check

**Definition.** The sheet and the source use \(\lambda S\ni x\) with closed bodies \(S=a+rK\); this is \(\|x-a\|_K\le\lambda r\). For \(\lambda>0\) the function \(M_\lambda f\) is lower semicontinuous, so all sets are measurable; \(M_\lambda f\ge f\) at every Lebesgue point.

**Lemma 1.**
- (i) \(\varphi=0\) outside \(2sK\subset K\), so \(y-w\in4K\) for \(y\in3K\); \(\varphi\le|sK|^{-1}\) gives the factor \(|4K|/|sK|=(4/s)^n\). Correct for all \(r>0\), \(\|v\|\le\lambda r\).
- (ii) \(|(sK+b)\triangle sK|\le2|b|\,\mathrm{vol}_{n-1}(\mathrm{proj})\le\frac{C(n)}s|b||sK|\), because \(sB\subset sK\subset snB\). \(\nabla u\) is Lipschitz with constant \(C/s^2\) since \(\|\nabla g_1\|_\infty\le C/s\). \(|v+w|\le|v|+|w|\le n(\lambda r+r)\). Correct.
- (iii) \(\|v\|\le|v|\) because \(B\subset K\). With \(r=\sqrt\eta\,\lambda\): \(\nabla u\cdot v=\lambda r|\nabla u|=\sqrt\eta\lambda^2|\nabla u|\le C(s)(r^2+\delta)\le2C(s)\eta\lambda^2\). This is the only place where \(\lambda>0\) is used, and it uses \(\delta\le\eta\lambda^2\) exactly. Correct.
- (iv) \(y+sK\subset4K\); \(\mathbf 1_{2K}*\varphi=1\) on \((2-2s)K\); \(1-(1-s)^n\le ns\); \(\int_{2K}|g-m|=\int_{2K}(g-m)+2\int_{2K}(m-g)_+\). Correct. The order of the choices (\(s\), then \(\eta\)) is right and \(\eta\) does not depend on \(\lambda\), \(g\), \(K\).

**Theorem 1.**
- *Normalisation.* Maximal \(|\det|\) gives \(\sqrt n\,B_1^n\subset LK\subset[-\sqrt n,\sqrt n]^n\), hence \(B\subset LK\subset nB\). \(M_\lambda\) commutes with linear maps. So \(c\) is uniform in \(K\); what is lost is only the size of \(c\) as a function of \(n\).
- *Existence of \(r(x)\).* \(A_rf_k(x)\to f(x)>2^k\) as \(r\to0\), \(A_rf_k(x)\le|rK|^{-1/p}\|f\|_p\to0\) as \(r\to\infty\) (Hölder; integrability of \(f\) is not needed), continuity in \(r\). For fixed \(k\) the radii are bounded, as the covering lemma needs.
- *(a)* For \(x'\in x+4rK\): \(x+rK\subset x'+5rK\), so \(F_k(x')\ge5^{-n}\cdot\frac34\,2^k=c_02^k\). Vitali with factor 5. In the sum over \(k\), at a.e. \(y\) only \(k\) with \(f(y)<2^{k+1}\) and \(c_02^k\le F(y)\) contribute, there \(F_k-f_k\le F-f\), and \((F-f)F^{p-1}\le F^p-f^p\). The geometric series needs \(p>1\). Correct.
- *(b)* Lemma 1 with \(H=2^{k+1}\); Chebyshev gives \(8\kappa\) and \(16\kappa\); \(|\frac25rK|=5^{-n}|2rK|\); \(16\kappa5^n=\frac12(\frac5{16})^p\le\frac12\); Vitali with radii \(\frac25r\) and \(2r\); the \(Q_k\) are disjoint; \(2^k\le\frac85f\) on \(Q_k\). Correct.
- *(c)* \(2^p\cdot16\kappa5^n(\frac85)^p=2^p\cdot\frac12(\frac5{16})^p(\frac85)^p=\frac12\). Correct: \(c(n,p)=2^{-p-1}/C_1(n,p)\).

**Theorem 2.** \(-\Delta f=\alpha\langle x\rangle^{-\alpha-4}(n+(n-2-\alpha)|x|^2)\) (recomputed). Case 1: \(|w-x|\le(1+\lambda)r\le2r\le\frac12\langle x\rangle\), \(A_r(|\cdot-a|^2)(a)=\frac{nr^2}{n+2}\), (5.1) follows by completing the square. Case 2: \(B(a,r)\subset B(x,(1+\lambda)r)\), \(A_\rho f(x)\) is non-increasing in \(\rho\), \((1+\lambda)r\ge\frac14\langle x\rangle\). \(f\in L^p\) because \(\alpha p>n\), so no truncation is needed and nothing happens at infinity. For \(\lambda_0<\lambda\le1\) monotonicity in \(\lambda\) and boundedness of \(M_1\) on \(L^p\). Correct.

**Proposition 3.** \((n-2+\tau)\frac n{n-2}>n\), so \(f\in L^p\). \(e^s-1\le se^s\) gives the bound for \(\beta\). \(\int_0^1\rho^{1-\tau}\log\frac1\rho\,d\rho=(2-\tau)^{-2}\le1\). \(M_\lambda f\le(1+\lambda)^nM_0f\). Correct.

## 3. The attack points of the task

1. *Uniformity over \(K\).* See above; the constants of Lemma 1 use only \(B\subset K\subset nB\). Consequence worth stating: for the best constant that serves all \(K\subset\mathbb R^n\) at once (the constant \(A(n,p,\lambda)\) of the source carries no \(K\)), the order as \(\lambda\to0\) is also known for every \(p\ne\frac n{n-2}\).
2. *Non-integrable, unbounded \(f\), infinite level sets.* \(|\{f>2^k\}|\le2^{-kp}\|f\|_p^p<\infty\); unbounded \(f\) is handled by \(f_k=\min(f,2^{k+1})\); non-integrability plays no role (Hölder). No problem.
3. *Lebesgue points and superharmonicity.* Lebesgue points are used only for \(f_k\in L^\infty\). \(f\) in §5 is smooth and \(-\Delta f>0\) for \(\alpha<n-2\).
4. *Small \(\lambda\), large \(p\).* \(\kappa\), \(\eta\) and \(C_1\) depend on \(p\) and degenerate as \(p\to\infty\) or \(p\to1\), but not on \(\lambda\). There is no hidden condition \(\lambda\ge\lambda_0\).
5. *Why the first order in \(\lambda\) disappears.* For \(u=\min(1,|x|^{2-n})\) and \(|x|>1\) the averages over balls of radius \(r<|x|\) lose nothing (\(u\) is harmonic there) and a shift by \(\lambda r\) with \(r\sim|x|\) gains \((n-2)\lambda\). For \(f=\langle x\rangle^{-\alpha}\), \(\alpha<n-2\), a ball of radius \(\varrho\langle x\rangle\) loses \(c\varrho^2\) and the shift gains \(\alpha\lambda\varrho\); the best \(\varrho\) is of order \(\lambda\), and \(\max_\varrho(\alpha\lambda\varrho-c\varrho^2)\sim\lambda^2\). Numerically the \(L^6\) gain of \(u\), \(n=3\), divided by \(\lambda\) tends to about \(0.76\) (§6), so the old test function really has a first order term. The sheet's bound \((n-2)\lambda+O(n^2\lambda^2)\) stays true and is explicit in \(n\); it should be kept in (v).
6. *Fixed points and truncation at infinity for \(p>\frac n{n-2}\).* Not used any more: the new function is in \(L^p\) itself.

## 4. Optional improvements of the report

1. §4: take for \(r(x)\) the largest solution of (4.1); then \(r\) is upper semicontinuous on the set of Lebesgue points and \(P_k'\), \(P_k''\) are measurable. (With outer measures, as written, the proof is also correct.)
2. §1/§8: state the uniform version (infimum over \(K\)), see §3.1.
3. §8: for other bodies the threshold is not \(\frac n{n-2}\). With the exponents of N023: \(\varepsilon^*_K\ge c>0\) for \(p<p_0(K)\), and \(c\lambda^2\le\varepsilon_K^*\le(1+\lambda)^n-1\) for \(p>q_0(K)\).
4. §9: in the regularity literature \(M_\lambda\) is called the non-tangential maximal operator \(M^\alpha\) (Ramos; Carneiro, González-Riquelme, Madrid); a sentence would help the reader. No lower bounds there.
5. §7.3: the values \(0.613,\dots\) are slightly below the true suprema because of the grid; my values are in §6.

## 5. Additions of the auditor (optional, not needed for the claims)

**R1 (explicit constant).** For \(f=\langle x\rangle^{-\alpha}\), \(\frac np<\alpha<n-2\), \(\sigma=|x|^2/\langle x\rangle^2\) and \(\varrho=r/\langle x\rangle\) the gain at \(x\) is \(\alpha\lambda\varrho\sqrt\sigma-\frac{\alpha\varrho^2}{2(n+2)}(n(1-\sigma)+(n-2-\alpha)\sigma)+o(\lambda^2)\). Its maximum over \(\varrho\) increases with \(\sigma\); for \(\sigma\to1\) it is \(\frac{\alpha(n+2)}{2(n-2-\alpha)}\lambda^2\). With \(\alpha\downarrow\frac np\):
\[\limsup_{\lambda\to0}\lambda^{-2}\varepsilon^*(n,p,\lambda)\le\frac{n(n+2)}{2((n-2)p-n)}\qquad(\text{balls},\ n\ge3,\ p>\tfrac n{n-2}).\]
For fixed \(p\) and \(n\to\infty\) the right side is about \(\frac n{2(p-1)}\). Together with item (viii) of the sheet (no decay in \(n\) for fixed \(\lambda\)) this suggests \(\min(1,n\lambda^2)\) for the joint behaviour. The constant \(c(n,p)\) of Theorem 1 is exponentially small in \(n\), so the joint dependence on \(n\) and \(\lambda\) is open.

**R2 (other bodies, large \(p\)).** Let \(n\ge3\) and suppose that, after a linear map, \(\Lambda(e,t)=|K|^{-1}\int_K\log|e+tw|\,dw>0\) for all unit vectors \(e\) and all \(t>0\), and that the covariance matrix of \(K\) has largest eigenvalue less than half of its trace. Then for small \(\alpha\) the function \(\langle x\rangle^{-\alpha}\) satisfies \(M_\lambda^Kf\le(1+C\lambda^2)f\): expand \((\langle x+rw\rangle/\langle x\rangle)^{-\alpha}\) in \(\alpha\) and note that the mean of the logarithm is smallest for \(|x|\to\infty\). So \(\varepsilon^*_K\asymp\lambda^2\) for all \(p>p_1(K)\). In \(\mathbb R^3\) the condition holds numerically for the cube, the cross-polytope, the double cone and the cylinder (`log_criterion.txt`: the minimum of \(\Lambda/\min(t^2,1)\) in isotropic position is between \(0.139\) and \(0.162\); \(\frac16\) for the ball). A proof for all \(K\) would also show \(q_0(K)<\infty\) for all \(K\), an open point of N023.

**R3 (the endpoint \(p=\frac n{n-2}\)).** For \(f=|x|^{2-n}L(\log|x|)\) the heuristics of §5 of the addendum (which I reproduced independently) give a gain of at least \(c\lambda\). For \(L=e^{-h|s|}\), \(h=c\lambda\), \(n=3\), the \(L^3\) gain is between \(2.2\lambda\) and \(3.6\lambda\) for \(\frac14\le c\le8\) and all tested \(\lambda\) (§6). I expect the order \(\lambda\). A possible route: with \(s=1+\kappa\lambda\), \(\kappa\) small, the gain of \(M_0\) on \(f^s\) in \(L^{p_0/s}\), \(p_0=\frac n{n-2}\), should be at most \(C\) times the gain of \(M_\lambda\) on \(f\) in \(L^{p_0}\), up to an error \(\frac12c\kappa\lambda\|f\|^{p_0}_{p_0}\) (one-scale argument as in Lemma 1, and the coverings of §4). Then the order \(\lambda\) would follow from a statement about \(M_0\) only: \(\|M_0g\|_p^p\ge(1+c(n)(p_0-p))\|g\|_p^p\) for \(p\uparrow p_0\), a quantitative form of the theorem of N023. The proof in N023 gives a much smaller constant. I have not proved either step. A second tool is the version of Theorem S with an error term in `audit_hostile_A2.md`, §5a.

## 6. Numerics (`code_audit_A/`)

- `gain_3d.py`, `gain_3d.txt` (\(n=3\), balls; Gauss quadrature for smooth \(f\), exact antiderivatives for piecewise powers). (1) \(\sup_x(M_\lambda f/f-1)/\lambda^2\) for \(f=\langle x\rangle^{-\alpha}\):

| \(\alpha\) | \(\lambda=0.3\) | \(0.1\) | \(0.03\) | \(0.01\) | \(0.003\) | R1 |
|---|---|---|---|---|---|---|
| 0.3 | 0.619 | 0.961 | 1.060 | 1.069 | 1.071 | 1.071 |
| 0.6 | 1.529 | 2.934 | 3.636 | 3.736 | 3.747 | 3.750 |
| 0.9 | 2.887 | 7.630 | 16.69 | 21.41 | 22.39 | 22.50 |

  (2) \(u=\min(1,1/|x|)\), \(p=6\): \((\|M_\lambda u\|^6_6/\|u\|_6^6-1)/\lambda=0.993,\,0.853,\,0.802,\,0.776,\,0.764\) for \(\lambda=0.1,\dots,0.001\). (3) the endpoint family of R3.
- The constructor's `code_A/lambda2_3d.py` was rerun and reproduces the numbers of §7.3.
- `log_criterion.py`, `log_criterion.txt`: R2.

## 7. Comparison with the source, literature, novelty

*Source* (arXiv:1602.05895, read again). Theorem 1 there: \(A(n,p,\lambda)>1\); on p. 2: "the dependence on \(\lambda\) in our argument is essentially qualitative, as we rely on a compactness argument (Lemma 1 below)". Lemma 1 there: for every \(\varepsilon\in(0,1)\) there is \(\eta>0\) such that for all \(K\in\mathcal K\) and \(f\ge0\) either \(\int_KM_\lambda f\ge(1+\eta)\int_Kf\) or \(M_\lambda f\ge(1-\varepsilon)|K|^{-1}\int_Kf\) on \((1-\varepsilon)K\); proof by weak compactness, mollification and \(\nabla f_r\ne0\). The description in §9 of the report is accurate. The new proof uses the same mechanism, makes it quantitative, and replaces the Besicovitch covering by truncation and two Vitali coverings.

*Searches (22 December 2026).* Works that cite the source (OpenAlex: 5 — Lerner 2026, Ivanisvili–Zbarsky 2019, Zbarsky 2021, Pérez Lázaro 2020, and a paper on Orlicz and grand Lebesgue spaces, 2017), works that cite Zbarsky 2021, arXiv abstracts ("almost centered" with "maximal": only the source), Crossref, web. Read or checked: Zbarsky (arXiv:1908.08487), Pan–Dong (2210.00526), Pan (2211.15147), Lerner (2601.19272), Korry, Martín–Soria through N023. Non-tangential operators \(M^\alpha\) (Ramos; Carneiro–González-Riquelme–Madrid; Toulson, arXiv:2503.19210): variation and regularity, no lower \(L^p\) bounds. Papers of 2025–2026 on \(L^p\) norms of maximal operators treat upper bounds. **No quantitative dependence on \(\lambda\) was found.** Verdict: Theorems 1 and 2 are NEW AS FAR AS I CAN TELL. Credits needed: the source for the mechanism, Korry and the source for the fixed points, Zbarsky and N023 for the range \(p<\frac n{n-2}\).

## 8. Opinion on the status word for N029

The present sheet (md5 `2a3610c918b99a6a592ca8a56c68f878`) already contains `uncentered-balls-sharp` as item (ix). With (ix) and (x):

- **(a), \(\lambda=1\):** answered for every \(K\): \(\varepsilon^*_K(n,p,1)\) lies between two positive constants that depend only on \(p\) ((vii), (ix)); for balls the exact value.
- **(a), fixed \(\lambda<1\):** answered for balls and cross-polytopes ((viii), (ix)); **open** for cubes and general \(K\) when \(p\) is large.
- **(b):** answered for balls, and for the constant that serves all \(K\), for every \(p\) except **one exponent, \(p=\frac n{n-2}\)** (between \(\lambda^2\) and \(\lambda\)). For single bodies other than ellipsoids the lower bound \(c\lambda^2\) is proved for all \(p\), the exact order is open for large \(p\).
- Joint dependence on \(n\) and \(\lambda\): open (the source does not ask for it explicitly).

So the two questions of the source are answered in their main form, but not completely. I recommend to keep the word **"partial result"** and to say in the heading what is complete: "(a) for \(\lambda=1\) and all bodies; (b) for balls and all \(p\ne\frac n{n-2}\)". "Solved" would be too strong while the exponent \(\frac n{n-2}\) and cubes at fixed \(\lambda<1\) are open.

## 9. Accepted wording

File `code_audit_A/N029_text_x.tex`, blocks T1–T5 (heading paragraph, item (v), new item (x), "Still open", credits and audit record). It was compiled in a copy of the present sheet (7 pages, no errors, no undefined references). Core statement:

> For all \(n\ge1\) and \(1<p<\infty\) there is \(c=c(n,p)>0\) such that \(\|M_\lambda f\|_p^p\ge(1+c\lambda^2)\|f\|_p^p\) for every symmetric convex body \(K\subset\mathbb R^n\), every \(\lambda\in(0,1]\) and every \(0\le f\in L^p(\mathbb R^n)\). For Euclidean balls, \(n\ge3\) and \(p>\frac n{n-2}\) the order \(\lambda^2\) is exact. For balls, \(n\ge3\) and \(p=\frac n{n-2}\) we know only \(c\lambda^2\le\varepsilon^*(n,p,\lambda)\le(1+\lambda)^n-1\).

(03:15 PT: the result has been recorded in the meantime as item (xii) of the sheet, md5 `4b6b04a286c327f52eb458e7ee5d6cb7`, with a different sketch of the lower bound and the upper bound \(M_\lambda(u^\alpha)\le(1+C\lambda^2)u^\alpha\) for positive superharmonic \(u\), \(0<\alpha<1\). I have read this item and re-derived the upper bound: correct, and nothing is claimed beyond the proofs.)

Not to be claimed: anything on the dependence of the constants on \(n\); sharpness of \(\lambda^2\) for bodies that are not ellipsoids; the order at \(p=\frac n{n-2}\).
