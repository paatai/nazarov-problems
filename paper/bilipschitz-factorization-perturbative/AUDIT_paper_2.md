Curated by Paata Ivanisvili

# N082: paper audit 2 of "A C¹ version of the factorization of Nazarov, Polterovich and Sodin"

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 4. Cosmetic: 4. No fix changes a theorem, a constant or a proof.

- File read: `paper/bilipschitz-factorization-perturbative/main.tex`, md5 `692be9ccacfb47deea024ff8b0448ee1`, commit e23ed82f7; `main.pdf`, 22 pages. Equation numbers are those of the PDF, line numbers those of main.tex.
- Audit: 29 December 2026, 21:26 PT to 22:19 PT.
- The report of the other auditor was not opened.
- All replacement texts below were built together in a copy: 22 pages, no errors, no undefined references, no overfull boxes.

## 1. Statements

Every proof was derived again by hand; Sections 2 and 5-8 were read twice, the second time from the beginning. "First check" = statement that only the writer had read before (STATUS.md).

| Statement | Result | Remarks |
|---|---|---|
| Theorem 1.1 (merged text) | VALID | first check; numerical construction in Section 5 |
| Corollary 1.2 | VALID | factor 1/2; log 4 + 2 sup beta |
| Lemmas 2.1-2.4 | VALID | 16a^2-4a = -1/4 for a = 1/8; g = 0 (F a multiple of phi_0) and empty nodal set are covered |
| Prop. 2.5, (2.7)-(2.11) | VALID | -0.25+0.03+1/32+(C_1+1)eps_0 <= -0.1575 <= -1/8; order C_1, delta_1, eps_0 without a circle |
| Lemma 2.6 | VALID | gluing across the nodal set; Z is removable |
| Lemma 2.7 | VALID | exchange of z and z' uses 1-2c' >= 1/2; see optional point (a) |
| Lemma 2.8 | VALID | reflection, Schwarz-Pick, h = M(g) |
| Remark 2.9 | VALID WITH FIX | issue 1 |
| Remark 2.10 | VALID | |
| Section 3, (3.1), (3.2) | VALID | the rest is a description, no proof is claimed |
| Theorem 4.1, Theorem 5.1 (combination) | VALID | first check |
| Theorem 4.2 | VALID | (a) and both parts of (b) |
| Theorem 4.3 (a), (b) | VALID | |
| Theorem 4.4 (a), (b) | VALID | |
| Theorem 4.5 | VALID | first independent reading |
| Theorem 4.6 | VALID | |
| Facts (1)-(4) of 4.3, (4.2) | VALID | |
| Lemma 5.2, Lemma 5.3, (5.2) | VALID | 40, 80/T_0, T_0 = 640/(nu^2 eta'); eta_2, C_1 do not depend on M |
| Lemma 5.4 | VALID | both signs; A depends on K, eta only; second case of Herglotz excluded by Re f_1 > 0 |
| Lemma 5.5, quadrilaterals | VALID | sinh(1)/8 < 1/5; contraction constant 1/2 |
| Lemma 5.6, Prop. 5.7, (5.8)-(5.10) | VALID | V_s <= 6.02+o(1) <= 7; n_0 independent of h; s = -1 checked |
| Corollary 5.8 | VALID | |
| Remark 6.1 | only indicated | the text says so; issue 7 |
| Lemmas 6.2, 6.3, Section 6.4 | VALID | 8 pi b <= 40 b; at most four boxes; error delta/4+delta/4 |
| Lemmas 7.1, 7.2, (7.1)-(7.3) | VALID | (7.2), (7.3) also checked numerically |
| Lemmas 7.3, 7.4, 7.5 | VALID | signs and factors of (7.4) also checked numerically |
| Section 7.5, 7.6, (7.5)-(7.9) | VALID | constants depend on q_0 only |
| Remarks 7.6, 8.1 | VALID | |

## 2. Issues with replacement texts

**1. Minor. Remark 2.9, line 262.** "the construction is that of [NPS], but with a positive solution that depends on the nodal domain" is not exact. Where beta = 2, the function 1-psi is a solution, but the factor of Theorem 1.1 is 1/(1+psi), not 1-psi. Only the divergence free field is the same: nabla P - E = (1-psi) nabla F + F nabla psi = phi_1^2 nabla(F/phi_1), phi_1 = 1-psi. The factors and the Beltrami coefficients differ by terms of order ||q||^2. *Replace the first two sentences by*

```latex
Where $\beta=2$, equation \eqref{eq:L} says that $\varphi_1=1-\psi$ solves the original equation $\Delta\varphi_1+q\varphi_1=0$, and $\nabla P-E=(1-\psi)\nabla F+F\nabla\psi=\varphi_1^2\nabla(F/\varphi_1)$ is the divergence free field that is used in \cite{NPS} for the factor $\varphi_1$. The factor of Theorem~\ref{thm:main} is $1/(1+\psi)=\varphi_1+O(\psi^2)$. So near the nodal set, and wherever $|\nabla F|$ is not small compared with $|F|/R$, the construction agrees up to terms of order $\|q\|^2$ with that of \cite{NPS}, but with a positive solution $\varphi_1$ that depends on the nodal domain and is equal to $1$ on its boundary.
```

**2. Minor. Section 1.4, line 82.** "for every L there is a solution F ... and for quasiconformal h each of the two bounds ... fails separately" says more than Theorem 4.1: there F depends on K. *Old:* `and for quasiconformal $h$ each of the two bounds $\|Dh\|\le L$, $\|Dh^{-1}\|\le L$ fails separately (Theorem~\ref{thm:onesided}).` *New:*

```latex
and for $K$-quasiconformal $h$, with any fixed $K$, each of the two bounds $\|Dh\|\le L$, $\|Dh^{-1}\|\le L$ fails separately (Theorem~\ref{thm:onesided}; $F$ depends on $K$ and $L$).
```

**3. Minor. Abstract (line 36) and Section 1.4 (line 82): the constant c of Theorem 4.2.** The abstract says first that "the constants are absolute"; in "for small q the constants must be at least 1+c||q|| log(1/||q||)" the constant c is not absolute, it depends on q_0 in q = lambda q_0. *Abstract, old:* `then for small $q$ the constants must be at least $1+c\|q\|_\infty\log(1/\|q\|_\infty)$, and no constant exists` *New:*

```latex
then for small multiples $q=\lambda q_0$ of a fixed smooth potential $q_0$, $q_0\not\equiv0$ in $\{|z|<\frac12\}$, the constants must be at least $1+c\|q\|_\infty\log(1/\|q\|_\infty)$, where $c>0$ depends on $q_0$; and no constant exists
```

*Section 1.4, old:* `then constants $1+c\|q\|\log(1/\|q\|)$ are impossible (Theorem~\ref{thm:log}).` *New:*

```latex
then for the potentials $q=\lambda q_0$, $\lambda\to0$, constants $1+c\|q\|\log(1/\|q\|)$ with some $c=c(q_0)>0$ are impossible (Theorem~\ref{thm:log}).
```

**4. Minor. Comparison with [Iv0], lines 85 and 344.** [Iv0] treats constant potentials only (its Theorems A and H), and of the one-sided bounds only the one for |Dh|. *Line 85, old:* `For one fixed positive solution $\varphi$ the particular map` *New:* `For constant $q\ne0$ and one fixed positive solution $\varphi$ the particular map` *Line 344, old:* `For $\varphi$ given before $F$ this was shown in \cite{Iv0}.` *New:*

```latex
For constant $q\ne0$ and $\varphi$ given before $F$, the bound for $|Dh_\varphi|$ and two-sided bounds were excluded in \cite{Iv0}.
```

**5. Cosmetic. Section 1.5, line 85.** [CZZ25, Section 6] assumes that A is symmetric. *Old:* `If $\det A$ is constant and $A$ is H\"older continuous, then` *New:* `If $A$ is symmetric and H\"older continuous and $\det A$ is constant, then`

**6. Cosmetic. Proof of Prop. 2.5, line 201.** The letter g is there the conformal map onto Omega, while T, which occurs in the same proof, contains the holomorphic function g of Lemma 2.2. *Old:* `Let $\Omega_n=g(D(0,1-\frac1n))$ with a conformal map $g\colon\D\to\Omega$.` *New:*

```latex
Let $\Omega_n=\mathsf g(D(0,1-\frac1n))$ with a conformal map $\mathsf g\colon\D\to\Omega$ (not the function $g$ of Lemma~\ref{lem:sim}).
```

**7. Cosmetic. Sentence in brackets after Theorem 4.4, line 331.** It states without a reference a fact whose proof is only indicated in Remark 6.1. *Old:* `because $\varphi$ may vanish on an arc of the circle.)` *New:* `because $\varphi$ may vanish on an arc of the circle; see Remark~\ref{rem:allpos}, where the proof is only indicated.)` *and in line 586* `\begin{remark}\label{rem:allpos}`.

**8. Cosmetic. "$C^2$-qc", lines 331, 851, 859.** In a paper on C^1 maps this can be read as "C^2-smooth". *Line 331, new:* `the map of \cite{NPS} exists and is $K$-qc with $K=C^2$ for every $F$`; *line 851, new:* `and $h_\varphi$ is $K$-qc with $K=C^2$.`; *line 859, new:* `$h_n\to h$, a $K$-qc homeomorphism of $\D$ onto $\D$, $K=C^2$, with the same`.

## 3. Optional improvements

(a) Lemma 2.7, line 238 (one of the weak points of STATUS.md; the step is correct, but the reason is missing). *Old:* `this is trivial if $\beta(z)=\beta(z')=0$, and otherwise we exchange $z$ and $z'$ if necessary.` *New:*

```latex
this is trivial if $\beta(z)=\beta(z')=0$. If $\beta(z)=0\ne\beta(z')$, we exchange $z$ and $z'$: by $|\nabla R|\le4$ we have $R(z')\ge(1-2c')R(z)\ge\frac12R(z)$, so $|z-z'|\le c'R(z')$, and $R(z')\le2R(z)$.
```

(b) Section 3, line 271, refers to a file of the project folder (`constructor_C.md`). A reader of the PDF cannot open it. Give a public address, or delete the sentence; nothing depends on it.

(c) Remark 7.6 (1) could say that Theorem 4.2 is asymptotic. For the functions of Lemma 7.2 the constant in (i) is about 17.6 (int|Lap Theta_0| = 4 pi, second integral about 5.0; Section 6 below), and the main term of (ii) is 1.156 Lambda with Lambda = (1/64) log(1/a). So (ii) exceeds (i) only for Lambda > 15, that is for a below about e^(-970).

(d) Section 1.3, line 79. [Iv1] contains two proofs, and the second one keeps the quasiregular map of [NPS]. *Old:* `by a different method that does not use a map $h$.` *New:* `by a different method, in which no areas are transported by a map $h$.`

## 4. Sheet N082 (`problems/N082-.../problem.tex`)

Read completely against the paper. Theorem P = Theorem 1.1; (A1) = last sentence of Theorem 4.1; (A2) = Corollary 5.8; (A5)-(A8), (A10) = Theorems 4.1-4.4, 4.6; (A9) = bi-Lipschitz case of Theorem 4.5; "(A6) contains (A3)" is correct. The outline of the third proof agrees with Section 2, including the equation for psi. No wrong sentence found. Three status sentences have to be changed after both audits:

- line 211: `this new text has not yet been audited` -> `this new text was read by two paper auditors`;
- line 268: `this stronger form has had no separate check so far` -> `this stronger form was checked line by line in the paper audit`;
- line 345: `draft, paper audit pending` -> the new status.

## 5. Sources and formal points

- **Opened** (arXiv texts; journal data by Crossref): [NPS] v1 and v2 (quotation verbatim; Lemmas 3.3, 3.4, Theorems 1.4, 1.5, 2.2, 3.2, Sections 5, 7.1 as used), [CZZ25, Section 6], [KX26], [LMNN25], [LM19], [Iv0] (Theorems A, H), [Iv1]. Bibliographic data of [AM94], [AIM], [Bec], [FJM], [KU], [Lax], [Mal] agree with Crossref; [AIM, Theorem 16.2.1] was confirmed through papers that quote it.
- **Not opened:** the books [Ahl], [LV], [GT] and the paper [CL]. Confirmed through papers that quote them: the theorem of Teichmueller, Wittich and Belinskii is Theorem 6.1 (Chapter V) of [LV] (arXiv:1802.09137, Theorem 1); statement and data of [CL] (arXiv:1501.03751, Remark 1.4). [GT, Theorem 9.15], [LV, II.5], [LV, IV.5.6] and [Ahl, Chapter V] agree with my knowledge of these books; they should be looked up once in a library copy.
- First page and pdfauthor "Curated by Paata Ivanisvili": yes. Acknowledgment sentence: as prescribed. No other names of companies or products, no e-mail addresses, 0 undefined references, all 18 references are cited, nothing in the margins. `code/check_identities.py` runs and gives 0 for every identity.
- Comparison with the question of [NPS]: quoted verbatim; Theorem 1.1 answers it in the printed form and in the form of version 1. The text does not hide that phi is not a solution, and it says that the version with a solution phi and an arbitrary constant is open.

## 6. Own numerical tests

**Theorem 1.1** (construction of Section 2: R by Newton's method for Liouville's equation, T, beta, linear equation (2.9) with zero data on the nodal set, mu, Beltrami equation in the disc; solver tested on three explicit maps, errors 3e-6 to 4e-4). Two differences from the proof: milder cut-offs (delta_0, delta_1) = (0.05, 0.0005) (also (0.3, 0.03), (0.3, 0.003), (0.1, 0.001)), and |g| replaced by |phi_0 u_z|.

| q, F | nodal domains | sup abs(Dh-I) / norm(q) | same for the map of [NPS] |
|---|---|---|---|
| q = 0.1, random zeros, degree 2, 4, 8, 14 | 3, 5, 9, 15 | 0.220, 0.124, 0.071, 0.051 | 0.49, 0.52, 0.54, 0.61 |
| q = 0.2, F = Re sum_{j<=N} (z/0.45)^j/j, N = 3, 6, 12, 24 | 4, 7, 13, 25 | 0.215, 0.113, 0.068, 0.050 | 0.53, 0.52, 0.65, 0.80 |
| q = 0.1, 1+4 Re z^3; 1+20 Re z^6; degree 40, 60, 70 | -, -, 41, 61, 68 | 0.269, 0.207, 0.114, 0.284, 0.280 | not computed |
| q = 0.3 sign(sin(7x+.3) sin(5y+.2)), degree 2, 5, 9 | 3, 6, 10 | 0.033, 0.065, 0.041 | 0.04, 0.05, 0.05 |

In all runs |psi| <= 0.11 ||q|| R^(1/8) (proof: 8), |mu| <= 0.11 ||q|| (proof: 16), Hoelder(1/8) quotient of mu <= 0.43 ||q||. End-to-end check: P = (1+psi)F is harmonic as a function of h up to 3e-6 ... 5e-5 (relative), as a function of z only up to 8e-4 ... 7e-3. So in these examples the constants do not grow with the number of zeros; for the map of [NPS] they do, as [Iv0] and Theorem 4.6 say.

**Theorem 4.2.** A direct experiment is not possible (the gain Lambda = (1/64) log(1/a) is visible only for extremely small lambda). So the steps of the proof were tested.

- *Lemma 7.4, signs and factors.* h = z + kappa v, u = U(h) with explicit polynomials: |int Lap(u) psi + m_0 int Re(h_z-1) Lap(Theta) + 4 m_0 Re int h_zbar E| / kappa^2 = 0.634, 0.621, 0.614, 0.611 for kappa = 0.1, 0.05, 0.025, 0.0125.
- *Lemmas 7.2 and 7.4 together.* With the actual functions f_0, psi_0, Theta_0 of a Riesz product (a = 1/2, 1/4; n = 1, 2, 3; X = 12) and a general displacement v the first-order identity -2 Re int [conj(f_0' v + f_0 v_zeta) + f_0 v_zetabar] d psi_0 = - int Re(v_zeta) Lap Theta_0 - 4 Re int v_zetabar (f_0 d psi_0 - d^2 Theta_0) holds with errors 3e-16 ... 4e-12.
- *(7.2), (7.3).* Finite differences of psi_0, Theta_0 in the variable zeta against the right sides at seven points, also inside the layer 1-2t < |z| < 1-t: agreement 2e-3 or better, in the layer 1e-5 (relative).
- *Lemma 7.1 (ii).* sup (1-|z|^2)|grad P_n|/P_n = 0.46 ... 0.60 for a = 1/2 (bound 2.5) and 0.24, 0.26 for a = 1/4 (bound 1.25); n <= 4, X = 12 ... 32.
- *Lemma 7.1 (iii)* with the n of the paper (independent phases): mean of P^(1/2) = 0.157, 0.038, 0.0041, 0.0003 for Lambda = 1/2, 1, 2, 4; bound a^2 = 0.25, 0.0625, 0.0156, 0.0039.
- *Lemma 7.2 (i), (ii).* int|Lap Theta_0| = 4 pi; second integral 4.93 ... 5.21; int f_0 psi_0 = 0.569 ... 0.576 (n >= 2) against pi Lambda/e = 0.578, and 1.153 against 1.156 for Lambda = 1; int|f_0 d psi_0| grows with n (0.28, 0.50, 0.70, 0.86), so the bound in (i) is really an effect of the cancellation.

The programs are short and were not put into the shared folder; they can be written there on request.
