# Referee report: "Gaussian moderate deviations for the number of zeros of the Gaussian entire function" (P. Ivanisvili)

Auditor #2 (independent referee). Audited files: `paper/jlm-constants/main.tex` (656 lines) and `main.pdf` (16 pp.).

## Verdict: **PASS WITH MINOR REVISIONS**

I found no mathematical error.

- **Results.** Theorem 1.1 is a Gaussian moderate deviation principle for $n(R)$ at every scale $\sqrt R\ll t_R\ll R(\log R)^{-15}$. Corollary 1.2 gives the limit $-\delta^2/(2c_1)$ for $\frac12<\alpha<1$. Both are correct as stated, and their proofs are complete.
- **Constants.** I confirmed $c_1=\zeta(3/2)/(4\sqrt\pi)$ and the second-order constant $c_2=3\zeta(5/2)/(64\sqrt\pi)$ to 20 digits, independently, from the two-point function of the zeros.
- **The question.** The question of Nazarov and Sodin is quoted verbatim and is answered on exactly the claimed range.
- **Form.** The paper compiles cleanly and follows the writing rules.

The revisions below fix wording and attribution only. None changes a statement or a proof.

**Minor revisions (requested)**

1. **Remark 2.9(b), line 287.** The text says the shorter arc "contains $|j-k|_*-1$ of the arcs $I_i$". It should say "contains **at least** $|j-k|_*-1$ of the arcs". The remark is about families of arcs that do not tile the circle, and for those the shorter arc can contain more arcs. The inequality $|w_j-w_k|\ge\frac2\pi|j-k|_*r$ and the conclusion are unaffected.
2. **Theorem 2.4, line 189.** The sentence "Moreover, $M(\lambda)\simeq\min(|\lambda|^4,1)$, so $M$ is bounded" sits inside a theorem attributed to [NS11, Thm. 1.1]. In NS11 this is a remark after the theorem (NS11, line 304 of the source: "Noticing that $M(\lambda)\simeq\min(|\lambda|^4,1)$, we get ..."). Either move the sentence out of the theorem, or prove boundedness directly: $\sum_a a^{-3}e^{-x/a}\sim x^{-2}$, so $M(\lambda)\to1/\pi$ as $|\lambda|\to\infty$.
3. **Section 6.4, line 578.** Ghosh and Nishry state *without proof* that the lower bound holds for all $a\in(1,2)$ ("can, in fact, be shown"). Display (6.2) rests on this claim, so the text should say so. Also, the letter $b$ used there clashes with the numerical constant $b$ of Lemma 2.8 and Lemma 3.1; another letter would avoid confusion.
4. **Line 327, after Theorem 2.5.** Dembo–Zeitouni state Theorems 2.3.6 and 4.2.13 for families indexed by $\varepsilon\to0$. Here the index is $R\to\infty$, and $a_R$ need not be monotone or injective. One sentence would close this formal point. The statements and proofs carry over verbatim to families indexed by $R\to\infty$. Equivalently, one can apply them along an arbitrary sequence $R_k\to\infty$, which suffices for every limit in Theorem 1.1.
5. **Line 72.** [SZ, Thm. 1.1] concerns random holomorphic sections of $L^N$ over compact Kähler manifolds, with $\nu_{11}=\zeta(3/2)/(8\pi^{3/2})$. The constant agrees with $c_1$. Adding "in the setting of random sections of line bundles" would make the citation more precise.

**Optional suggestions**

6. The question of Nazarov and Sodin also covers the endpoint $\alpha=\frac12$, where $\phi(\frac12)=0$. There the limit is $\log\mathbb P\{|\mathcal N(0,1)|>\delta/\sqrt{c_1}\}$, by the CLT [NS10, Cor. 1.2] and (1.2). One sentence would make the answer complete on $[\frac12,1)$.
7. The other bibliography entries omit publishers. For consistency, "American Mathematical Society" could be dropped from [HKPV]. Keeping it does not break the writing rules, since it is a learned society and not a company.
8. Tsirelson's later series "Linear response and moderate deviations: hierarchical approach I–V" (arXiv, 2019; Part V is arXiv:1909.03238) could be mentioned next to [Tsi]. It treats smooth linear statistics only, so the citation is not required.

---

## 0. Scope, sources, independence

**Read in full or in the relevant parts:**

- `main.tex`, in full;
- the NSV source `data/src/P042/JLM_15.tex`, in full;
- NS11 `data/src/P064/main.tex`, §1 and the statement and proof of Thm 1.1;
- the NS10 survey `data/src/P067/ICM2010-final.tex`, Part I §1.

**Checked online:** DLMF §§10.22, 10.29 and 10.40, plus the arXiv and journal records and the relevant theorems of FH, SZ, KN, BS, FL, GN, Nis (v1 and v2), Tsi, DE, NS12, ST1, ST3 and Kri.

**Independence:**

- I did not read `AUDIT_paper_1.md` or anything under `/workspace/targets/`.
- I ran no git write command.
- This report is the only file I wrote in the workspace. All computations and the compilation were done in `/tmp`.

## 1. Correctness, line by line

### 1.1 Preliminaries (§2)

- **Basic facts.** (G1)–(G3), Lemma 2.2 (arcs are good curves) and (A1)–(A4) are correct. (A3) is the argument principle combined with (G3). (A4) uses translation and rotation invariance correctly.
- **Theorem 2.4** matches NS11 Thm 1.1: the normalisation of $\hat h$ and the function $M$ are the same. For the last sentence, see item 2.
- **Proposition 2.3**, recomputed step by step:
  - *Step 1 (mollification).* The argument is correct. The bound $|n(R,h_\varepsilon)-n(R)|\le\nu_\varepsilon\le\nu_{1/2}\in L^2$ holds, and $\nu_\varepsilon\to0$ almost surely by (G3). Dominated convergence applies on both sides.
  - *Step 2 (the series).* Polar coordinates give $(2\pi^4/R^2)\sum_a a^{-3}\int_0^\infty J_1(2\pi s)^2e^{-\pi^2s^2/(aR^2)}s^3\,ds$. Weber's integral, DLMF 10.22.67 with $p^2=q$, $a=b=\kappa$ and $\nu=1$, gives $F(q)=\varphi(x)/\kappa^2$ with $x=\kappa^2/(2q)$. Differentiating gives $-F'(q)=\varphi'(x)/(2q^2)$. With $\kappa=2\pi$ and $q=\pi^2/(aR^2)$, one gets $x=2aR^2$ and the series (2.1).
  - *Step 3 (asymptotics).* This step uses DLMF 10.29.1 and 10.40.1. I recomputed $a_1(\nu)=(4\nu^2-1)/8$ and $a_2(\nu)=(4\nu^2-1)(4\nu^2-9)/128$ for $\nu=0,1,2$; all three displayed expansions are right. After normalisation, $\frac12(I_0+I_2)-I_1$ equals $-\frac1{2x}+\frac9{16x^2}+O(x^{-3})$. Hence $\sqrt{2\pi x}\,\varphi'(x)=\frac12+\frac3{16x}+O(x^{-2})$. Summing term by term gives $c_1=\zeta(3/2)/(4\sqrt\pi)$ and $c_2=3\zeta(5/2)/(64\sqrt\pi)$. Correct.
- **Lemmas 2.5–2.8 against NSV Lemmas 5, 8, 10 and 11** (checked in `JLM_15.tex`). The statements are faithful, including:
  - the constant $A$;
  - the bound $100r\varepsilon\sqrt{\log(1/\varepsilon)}$;
  - $m\ge25B$ with $2\exp(-m^2r^4/(16B^2\log m))$;
  - the constants $b,b_1$ and the condition $1<q<b\Lambda/(r^2+\log R)$;
  - the bound $e^{-b_1r^2\Lambda}$.
- **Remark 2.9:**
  - (a) is correct: in the NSV proof, $R$ enters only through the conditions listed.
  - (b) is correct apart from item 1. The NSV statement already allows any $n\le2\pi R/r$ disjoint arcs, and NSV itself applies Lemma 11 to non-tiling families in the proof of Lemma 12.
  - (c) is correct.
- **Lemma 2.10**, recomputed:
  - $\Phi(t)=(1+t)^4e^{2t}\ge\max(t^2,t^4,t^2e^t,t^3e^t)$.
  - $K_0'<\infty$ by the tail bound of Lemma 2.7.
  - (b) follows from $|e^y-1-y|\le\frac12y^2e^{|y|}$.
  - (c): $\frac12\theta^2\sigma^2\le\frac38$, $|\rho_3|\le\frac3{32}$ and $u^2\le(\frac12+\frac1{32})K_0|\theta|^3r^6$. The total constant is $\frac16+\frac12+\frac1{32}=\frac{67}{96}\le1$.
  - Correct.
- **Theorems 2.5 and 2.6** (Dembo–Zeitouni Thms 2.3.6 and 4.2.13) are stated faithfully.
  - A function $\Psi$ that is finite and differentiable on all of $\mathbb R$ is essentially smooth and lower semicontinuous, and $0\in\operatorname{int}D_\Psi$. So the full LDP holds with the good rate function $\Psi^*$.
  - Exponential equivalence is applied on a common probability space (the coupling for the long arcs), as Dembo–Zeitouni require.
  - For the index set, see item 4.

### 1.2 Decoupling lemma (§3)

- **Construction.** The disks $D(w_j,\frac r2+A\rho)$ are disjoint by (3.1). Lemma 2.5 applies with $r_j=\frac r2\ge1$ and $\rho_j=\rho=\sqrt{40\log R}\ge\max(1,\sqrt{\log(r/2)})$, and $e^{-\rho^2}=R^{-40}$.
- **Small errors.** Since $r\le(\log R)^4$, $p\le100rR^{-20}\sqrt{20\log R}\le\frac14R^{-19}$. On $G_j\setminus U_j$ we have $|h_j/f_j|<R^{-20}$, so $|E_j|\le2\arcsin R^{-20}\le\pi R^{-20}$. The identification of $E_j$ uses $\mathbb E\Delta\arg T_{w_j}f=\mathbb E\Delta\arg f_j$, which holds because both are GEFs. Correct.
- **Part (a).** $\mathbb EE_j^4\le8(\cdot+\cdot)\le16K_0r^8$. Cauchy–Schwarz then gives $\mathbb EE_j^2\le\pi^2R^{-40}+4\sqrt{K_0}r^4(2e^{-R^{40}/2}+R^{-19})^{1/2}\le R^{-9}$. Correct.
- **Part (b).** Every step checks:
  - $2\le Q<b\Lambda/(3(r^2+\log R))$, and $Q\le n/2+1$ implies $Q\le n$.
  - The inclusion of events holds, because $\pi R\cdot\pi R^{-20}<\Lambda/3$.
  - Lemma 2.8 applies at level $\Lambda/3$ with $q=Q$, since $R^{1/2}\le\Lambda/3\le R^2$.
  - $\mathbb P\{|\mathcal U|\ge Q+1\}\le(np)^{Q+1}\le R^{-18(Q+1)}$, and $18(Q+1)\ge3b\Lambda/(r^2+\log R)$.
- **Remark 3.2** quotes NSV Lemma 12 accurately: $1\le r\le2$, $3R^{1/2}\le\Lambda\le R$, separation at least $\log R$, and the bound $e^{-b_2\Lambda}$.

### 1.3 Long arcs and gaps (§4)

- **Partition.** I checked each inequality in (P1)–(P3). For (P4): $d\mapsto2R\sin(d/2R)$ is increasing on $[0,\pi R]$, and $\sin y\ge y-y^3/6$ gives a distance $>L+\ell-1$. Since $\ell-1>2A\rho$ and $L-1>2A\rho$, (P4) follows. Correct.
- **Proposition 4.1.**
  - $\|\tilde S_Y\|_2^2\le NK_0\ell^4=O(R/\log R)$, and $\|E_X\|_2,\|E_Y\|_2\le NR^{-9/2}\le R^{-3}$.
  - The triangle inequality with $\|S_X+S_Y\|_2=2\pi\sqrt{c_1R}+O(R^{-3/2})$ gives $N\sigma_L^2=4\pi^2c_1R(1+O((\log R)^{-1/2}))$.
  - Using two different couplings is legitimate: as the paper notes, $S_Y$ is a function of $f$.
- **Lemma 4.2.**
  - The hypotheses of Lemma 3.1(b) hold for the gaps: $3\sqrt R\le s\le R$, and $s\le\frac{3N}b\log R$ because $t_R(\log R)^2/R\to0$.
  - Each of the three error terms is $e^{-\omega(a_R)}$. After dividing the logarithm by $a_R$, the second exponent is at least $b_1\eta R/(6t_R)$ and the third at least $\frac{3b\eta}{2(360A^2+1)}R/t_R$.
  - Chernoff's bound with $\theta=s/(NK_0\ell^4)$ (eventually $\theta\le\ell^{-2}$) gives the exponent $\eta^2(L+\ell)/(16\pi K_0\ell^4)\gtrsim\eta^2\log R$.

### 1.4 Proof of Theorem 1.1 (§5) and the scaling

- **Step 1.** $\Lambda=\eta t_R\le R\le\frac{3RL_0}b\le\frac{3N}bL^2$. The third term gives $\frac{3b\eta}8\cdot\frac R{t_R(\log R)^5}\to\infty$. Correct.
- **Step 2.** Taking $\theta=\lambda t_R/(2\pi R)$ gives $\lambda a_RZ_R=\theta\tilde S_X$, and $K_0|\theta|L^2\to0$.
  - Quadratic term: $\lambda^2N\sigma_L^2/(8\pi^2R)\to c_1\lambda^2/2$, by Proposition 4.1.
  - Cubic term: $\frac N{a_R}K_0|\theta|^3L^6\le\frac{16K_0|\lambda|^3}{\pi^2}\cdot\frac{t_R(\log R)^{15}}R$. I recomputed it, including the constant $2\pi\cdot2^6/(8\pi^3)=16/\pi^2$. This is exactly where the exponent $15=5\cdot3$ in (H) comes from.
- **Gärtner–Ellis hypotheses.** $\Psi(\lambda)=\frac12c_1\lambda^2$ is finite on $\mathbb R$ and differentiable. So $Z_R$ satisfies the LDP with speed $a_R$ and good rate function $z^2/(2c_1)$.
- **Step 3.** If $|(n(R)-R^2)/t_R-Z_R|>\eta$, then $|E_X|>\pi\eta t_R$ or $|S_Y|>\pi\eta t_R$, which matches (5.1). Exponential equivalence then transfers the LDP to $(n(R)-R^2)/t_R$. The infima of the rate over $[x,\infty)$ and over $(x,\infty)$ coincide, which gives both the strict and the non-strict versions. Correct.
- **Scaling.** With variance $c_1R$, $\mathbb P\{n(R)-R^2>xt_R\}\approx e^{-x^2t_R^2/(2c_1R)}$. So the speed $a_R=t_R^2/R$ and the rate $x^2/(2c_1)$ are the Gaussian values. Hypothesis (H) is used consistently:
  - $t_R/\sqrt R\to\infty$ gives $a_R\to\infty$ and $\Lambda\ge3\sqrt R$;
  - $t_R(\log R)^{15}/R\to0$ is used in Step 2;
  - Step 1 and Lemma 4.2 need only weaker powers of $\log R$.
- **Corollary 1.2.** $t_R=\delta R^\alpha$ satisfies (H) for $\frac12<\alpha<1$, and $a_R=\delta^2R^{2\alpha-1}$. The two-sided probability lies between the maximum and twice the maximum of the one-sided ones, which gives the two-sided limit. Correct. The value $-1.3569672\ldots$ is checked in §2 below.

### 1.5 Remarks (§6)

- **§6.1.** Recomputed with $L_0=(\log R)^{K/5}$:
  - $\mathbb ES_Y^2=O(R(\log R)^{2-K/5})$;
  - the exponent in Lemma 4.2 is $\asymp\eta^2(\log R)^{K/5-2}$;
  - Step 1 needs $t_R(\log R)^{2K/5-1}/R\to0$;
  - the cubic term is $O(t_R(\log R)^K/R)$.

  All of these are consistent for $10<K\le15$.
- **§6.2.** The description of the NSV lower bound matches NSV §5 (`JLM_15.tex`, lines 1720–1727 and 1903). NSV change the variances of the coefficients with $R^2-2R<k<R^2-R$ and $R^2+R<k<R^2+2R$, and obtain the bound $e^{-3R^{2\alpha-1}}$.
- **§6.3.** The heuristic is internally consistent. If $\Phi(\theta)=\pi c_1\theta^2+o(\theta^2)$, then $2\pi\Phi^*(x)\sim x^2/(2c_1)$. Growth $\Phi\sim\theta^{3/2}$ corresponds to the exponent $3\alpha-2$. The section is clearly labelled as heuristic.
- **§6.4.** Display (6.2) follows correctly from the Ghosh–Nishry lower bound. For $b>\delta$, $\lfloor R^2+bR^\alpha\rfloor-R^2>\delta R^\alpha$ eventually; then let $b\downarrow\delta$. See item 3 for the caveat.

## 2. Independent numerical verification of the constants

The method below does not use the paper's formulas.

- **Two-point function.** I computed the two-point intensity of GEF zeros from the Kac–Rice formula, by Gaussian conditioning directly from the kernel $e^{z\bar w}$: $\rho_2=(\Gamma_{11}\Gamma_{22}+|\Gamma_{12}|^2)/(\pi^2\det A)$. It agrees with the closed form $g(v)=((\sinh^2v+v^2)\cosh v-2v\sinh v)/\sinh^3v$, $v=s^2/2$, to about $10^{-30}$ for $s\in[0.1,4]$.
- **Moment formulas.** Start from $\operatorname{Var}n(R)=R^2+\pi^{-2}\iint_{D_R^2}(g-1)$. The overlap area of the two disks is $2R^2\arccos\frac s{2R}-\frac s2\sqrt{4R^2-s^2}=\pi R^2-2Rs+\frac{s^3}{12R}+\dots$. Expanding gives three conditions:
  - $\int_0^\infty(g-1)s\,ds=-\frac12$ (perfect screening);
  - $c_1=-\frac4\pi\int_0^\infty(g-1)s^2\,ds$;
  - $c_2=\frac1{6\pi}\int_0^\infty(g-1)s^4\,ds$.

| quantity | from the two-point function | paper's closed form |
|---|---|---|
| $\int(g-1)s\,ds$ | $-0.5$ | $-\frac12$ (screening) |
| $c_1$ | 0.36846874001132257192 | $\zeta(3/2)/(4\sqrt\pi)$ = 0.36846874001132257192 |
| $c_2$ | 0.035477490797016411048 | $3\zeta(5/2)/(64\sqrt\pi)$ = 0.035477490797016411048 |
| $1/(2c_1)$ | 1.3569672151418751048 | $2\sqrt\pi/\zeta(3/2)$, same value |
| $2\pi c_1$ | 2.3151573733941170004 | $\frac{\sqrt\pi}2\zeta(\frac32)$ (Buckley–Sodin constant), same value |

**Exact variance.** The variance computed from the two-point integral agrees with the paper's series (2.1) to all 16 printed digits:

| $R$ | series (2.1) | two-point integral | $c_1R+c_2/R$ |
|---|---|---|---|
| 0.5 | 0.1952193816975955 | 0.1952193816975955 | 0.25519 |
| 1 | 0.4255110379935434 | 0.4255110379935434 | 0.40395 |
| 2 | 0.7568293843356071 | 0.7568293843356071 | 0.75468 |
| 3 | 1.11779346492558 | 1.11779346492558 | 1.11723 |
| 5 | 1.849554114518192 | 1.849554114518192 | 1.84944 |
| 8 | 2.952212182743888 | 2.952212182743888 | 2.95218 |

The rescaled remainder $R^3(\operatorname{Var}n(R)-c_1R-c_2/R)$ is 0.01723, 0.01516, 0.01436, 0.01412 and 0.01403 at $R$ = 2, 3, 5, 8 and 12. It stays bounded, consistent with the $O(R^{-3})$ term in (2.2).

**Monte Carlo.** I computed $n(R)$ as the winding number of the series truncated at $K=\lceil R^2+14R+60\rceil$ terms, evaluated by FFT at $M\ge16K$ points of $|z|=R$:

| $R$ | samples | mean (target $R^2$) | sample variance | exact value from (2.1) |
|---|---|---|---|---|
| 1 | 200000 | 1.0001 | 0.4246 ± 0.0013 | 0.4255 |
| 2 | 200000 | 4.0006 | 0.7583 ± 0.0024 | 0.7568 |
| 3 | 200000 | 9.0021 | 1.1159 ± 0.0035 | 1.1178 |
| 4 | 120000 | 16.0083 | 1.4795 ± 0.0060 | 1.4830 |

All four agree with the exact values within about one standard error.

**Footnote on Nishry.** The quantity $r^{-4}\sum_{k:\,r^{2k}\ge k!}\log(r^{2k}/k!)$ equals 1.5782, 1.7603, 1.8207 and 1.8394 at $r$ = 5, 10, 20 and 40. It tends to $e^2/4=1.8473$, not to $3e^2/4=5.5418$, so the footnote is correct.

## 3. Does the theorem answer the stated question? (verbatim check)

- **Quotes.** The quotation in §1.2 is verbatim from NS10 Part I §1.4.3 (`ICM2010-final.tex`, where the macro `\PP` stands for $\mathcal P$). NS10 numbers the JLM law as Theorem 1.3, as the paper says. The NSV remark quoted in §1.1 is verbatim from NSV §1.
- **The question.** For $\alpha\le2$ and $\delta>0$, Nazarov and Sodin ask whether $\lim_{r\to\infty}\log\mathcal P\{|n(r)-r^2|>\delta r^\alpha\}/r^{\phi(\alpha)}$ exists, and for its value.
- **The answer.** Corollary 1.2 proves that the limit exists and equals $-\delta^2/(2c_1)$ for every $\alpha\in(\frac12,1)$ and every $\delta>0$. It uses exactly the normalisation $r^{\phi(\alpha)}=r^{2\alpha-1}$ and the two-sided event of the question.
- **Scope of the claim.** The paper claims an answer only on this range: the abstract says "answers on this range", and so do §1.3 and §§6.3–6.4. It states that $\alpha=1$ and $1<\alpha\le2$ remain open, and it describes the Ghosh–Nishry partial results for $\frac43<\alpha<2$ accurately. The claims match what is proved. The endpoint $\alpha=\frac12$ is trivial; see item 6.

## 4. Citations

| ref | checked against | status |
|---|---|---|
| NSV | local TeX (P042); arXiv 0707.3863 record (CMP 284 (2008) no. 3, 833–865) | Thm 1 = (1.3) ✓; Lemmas 5, 8, 10, 11, 12 faithful ✓; §1 quote ✓; §5 lower bound ✓ |
| NS11 | local TeX (P064); arXiv 1003.4251 (IMRN 2011 no. 24, 5720–5759) | Thm 1.1 ✓; FH formula in §1.2 ✓; $M\simeq\min(\cdot)$ is a remark after Thm 1.1 (item 2) |
| NS10 | local TeX (P067); arXiv 1003.4237 (Proc. ICM 2010, Vol. III, 1450–1484) | Thm 1.3, Cor 1.2 (CLT) and Thm 1.4 (Tsirelson, $t\log^2r/r\to0$) ✓; §1.4.3 quote ✓; NS10 displays $3e^2/4$, so the footnote is correct |
| FH | arXiv cond-mat/9812388; DOI 10.1088/0305-4470/32/16/006 | ✓ The arXiv id is correct. NSV and NS11 give the wrong id, 9811142, and the paper does not copy it |
| SZ | arXiv math/0608743 (GAFA 18 (2008) 1422–1475) | Thm 1.1 with $\nu_{11}=\zeta(3/2)/(8\pi^{3/2})$ ✓ (setting: item 5) |
| KN | arXiv 1911.13051; JLMS 104 (2021) no. 3, 1172–1203 | Thm 1.4: $\operatorname{Var}n_f(r)\sim\frac{\zeta(3/2)}{4\sqrt\pi}\sqrt{b(r^2)}$; for the GEF $b(r)=r$ ✓ |
| BS | arXiv 1608.05590; J. Stat. Phys. 168 (2017) no. 2, 300–330 | Thm 1: $\operatorname{Var}\Delta_R(\Gamma)=(\frac{\sqrt\pi}2\zeta(\frac32)+o(1))\mathcal L(\Gamma,\Gamma)R$, i.e. $2\pi c_1$ per unit length ✓ |
| FL | arXiv 2003.07776; IMRN 2022 no. 10, 7420–7494 | (1.2) in the moderate regime with the factor $\sqrt\pi$ ✓; precise asymptotics at $\gamma=1$ ✓; Shirai at $\gamma=2$ ✓; Kostlan's theorem ✓ |
| GN | arXiv 1810.03268; Constr. Approx. 48 (2018) no. 1, 101–136 | Conj. 5.1 (constant derived from the conjectured CLT) ✓; Thm 5.2 ($\frac43<a<2$, rate $\frac23|b|^3$) ✓; lower bound for $a\in(1,2)$ stated without proof (item 3); §6 open range for $\beta\ne2$ ✓ |
| Nis | IMRN 2010 no. 15, 2925–2946; arXiv 0903.4970 v1 ($3e^2/4$) and v2 ($e^2/4$) | footnote ✓ |
| Tsi | arXiv 0801.1050 | ✓ |
| DE | J. Theoret. Probab. 26 (2013) no. 2, 360–385 | ✓ |
| NS12 | arXiv 1005.4113; CMP 310 (2012) no. 1, 75–98 | ✓ (the cumulant remark is qualitative and not used in the proof) |
| ST1, ST3, Kri, JLM, HKPV, Shi | arXiv records and standard bibliographic data | ✓ (Krishnapur: overcrowding, and the lower bound for $1<\alpha<2$, as in NS10 §1.4.3) |
| DZ | Thms 2.3.6 and 4.2.13 (2nd ed.) | statements faithful ✓ (item 4) |
| DLMF | 10.22.67 (Weber's second exponential integral), 10.29.1, 10.40.1 | equation numbers and content ✓ |

The novelty claims are modest and hedged; for example, "we have not found it stated in the literature" for the $c_2$ expansion. A web search found no earlier result giving the exact moderate-deviation constant for GEF zero counts in disks. I cannot certify novelty beyond that.

## 5. Clarity and completeness

The paper is well organized. It is self-contained apart from the NSV lemmas, which are restated precisely, and their hypotheses are verified at every use (Remark 2.9, Lemma 3.1, §§4–5). Every constant is tracked explicitly, and §6.1 explains the role of each hypothesis in (H). The heuristic parts are clearly labelled.

Apart from items 1–5, I noted two cosmetic points:

- (P1) uses $N\ge L_0+\ell$, which follows from (P3), before (P3) is proved. This is harmless.
- In Lemma 4.2, the second error term is bounded more crudely than needed: $b_1\eta R/(6t_R)$, where $\frac23b_1\eta R/t_R$ would also follow. This is harmless.

## 6. Writing rules

- **Author.** The author line is `\author{Paata Ivanisvili}` only. In the PDF metadata, Author is "Paata Ivanisvili", and Creator and Producer are empty.
- **Company names.** A case-insensitive grep for company and publisher names finds only two matches:
  - line 585, "This work was done with Grok Bot and Cursor agents.", which is the final acknowledgment with the exact wording;
  - "American Mathematical Society" in [HKPV], a learned society (see item 7).

  The publishers of DZ, DLMF and NS10 are omitted. No other names appear.
- **Result:** pass.

## 7. Compilation

I copied the paper directory to `/tmp` with `cp -r`, removed the auxiliary files and the PDF, and ran `latexmk -pdf`.

- It exited with code 0 and produced 16 pages.
- The log has no LaTeX or package warnings, no overfull or underfull boxes, and no undefined references or citations.
- The text extracted from the rebuilt PDF with `pdftotext` is identical to that of the shipped `main.pdf`.

**Result:** pass.

---

## Re-review of revised version

**Files reviewed:** the revised `main.tex` (658 lines), `main.pdf` and the author's `REVISIONS.md`. I compared the revised source word by word with the version audited above.

**Independence:** as before, I did not read `AUDIT_paper_1.md` or anything under `/workspace/targets/`, and I ran no git write command.

### Final verdict: **PASS**

All five of my required changes have been made correctly. Neither the changes made for the other report nor the optional ones introduce an error, and the paper compiles cleanly.

**Numbering note.** A few item numbers in §2 of my original report were off:

| my original report said | the paper's number |
|---|---|
| Theorem 2.4 | Theorem 2.3 |
| Proposition 2.3 | Proposition 2.4 |
| Theorems 2.5 and 2.6 | Theorems 2.11 and 2.12 |

The line numbers I gave were correct, and the author found every item. The numbers below follow the compiled PDF.

### My five required changes

| item | change made | check |
|---|---|---|
| 1. Remark 2.9(b) | Now reads "contains **at least** $\lvert j-k\rvert_*-1$ of the arcs". | Correct. |
| 2. Attribution of $M\simeq\min(\lvert\lambda\rvert^4,1)$ | Removed from Theorem 2.3. A direct proof that $M$ is bounded now follows the theorem, and the two-sided bound is attributed to the remark after [NS11, Thm. 1.1]. | Correct; details below. |
| 3. Ghosh–Nishry in §6.4 | The lower bound for $a\in(1,2)$ is now something GN "assert, without proof", and (6.2) is introduced by "If this assertion is granted". The parameter $b$ is renamed $\tau$, both in §6.4 and in the point-probability sentence of §1.3. | Correct; no stray $b$ remains. |
| 4. Dembo–Zeitouni index set | A new paragraph after Theorem 2.12; details below. The inaccurate sentence "stated with speed $1/\varepsilon$" after Theorem 2.11 is removed. | Correct. |
| 5. Shiffman–Zelditch setting | The constant $\zeta(3/2)/(8\pi^{3/2})$ "also appears in [SZ, Thm. 1.1], in the setting of random holomorphic sections of powers of a positive line bundle over a compact Kähler manifold (for instance, random $SU(2)$ polynomials)". For the GEF, $c_1$ is attributed to [KN, Thm. 1.4] and [BS, Thm. 1]. | Correct. It matches the SZ abstract, Thm. 1.1 ($\nu_{11}$) and Cor. 1.2 ($SU(m+1)$ polynomials). |

**Item 2 in detail.** The new argument is correct.

- The function $s\mapsto s^{-3}e^{-x/s}$ has a single critical point, at $s=x/3$, where its value is $27e^{-3}x^{-3}$.
- For a nonnegative unimodal $g$, comparing the sum with the integral separately on the increasing and on the decreasing part gives $-\max g\le\sum_{a\ge1}g(a)-\int_0^\infty g\le2\max g$. This gives the stated error bound $54e^{-3}x^{-3}$.
- The substitution $u=x/s$ gives $\int_0^\infty s^{-3}e^{-x/s}\,ds=x^{-2}$. Hence $M(\lambda)=\pi^{-1}+O(\lvert\lambda\rvert^{-2})$. Since $M$ is also continuous, it is bounded.
- **Numerical check.** I used direct summation plus the exact tail integral, for $x\in[0.01,10^4]$. The error $\lvert\sum_a a^{-3}e^{-x/a}-x^{-2}\rvert$ never exceeds $0.185$ times the stated bound, and $M(\lambda)\to0.3183098862=1/\pi$.

**Item 4 in detail.** I could not open the book itself. As far as I could check without it, the paper's description of [DZ] is accurate:

- **Theorem 2.3.6** is stated for a sequence $\mu_n$ with normalisation $1/n$; Assumption 2.3.2 reads $\Lambda(\lambda)=\lim n^{-1}\Lambda_n(n\lambda)$.
  - Remarks (a)–(d) follow the theorem. Remark (d), the exponential example, is on p. 45 of the 2nd edition, as cited by Jacquier et al. (arXiv:1411.7256).
  - Remark (a) extends the results of the section to other normalisations and to continuous-parameter families. Dembo himself uses it this way. Bryc–Dembo (J. Theoret. Probab., 1997) invoke "[DZ, Theorem 2.3.6 and Remark (a)] used with the normalization $a_n=m_n^2/n\to0$". The same paper applies Theorem 2.3.6 to a continuous-time family with $T\to\infty$.
  - I have not checked the wording of Remark (a) verbatim.
- **Theorem 4.2.13**, together with Definition 4.2.10, is formulated for families $\{\mu_\varepsilon\}$ with $\varepsilon\to0$ and speed $1/\varepsilon$. This matches the definition of the LDP in DZ §1.2.

The mathematics of the new paragraph is also correct:

- **Verbatim carry-over.** The proofs use only limits superior and inferior along the index. So they hold for $R\to\infty$ with any speed $a_R\to\infty$, monotone or not.
- **The sequence route.** Every $\limsup$ or $\liminf$ as $R\to\infty$ is attained along some sequence $R_k\to\infty$. Along such a sequence the hypotheses of both theorems hold: the cumulant-generating-function limit of Step 2 and the super-exponential estimates of Step 3 hold as $R\to\infty$, hence along $R_k$.
- **The sentence kept after Theorem 2.11** ("lower semicontinuous and essentially smooth, as required in [DZ, Thm. 2.3.6]") is correct, and $0\in\operatorname{int}D_\Psi=\mathbb R$.

### Other revisions: no new error

These are the changes made for the other report, plus the optional ones.

- **NSV section numbers.** The printed numbers are §2.4 ("Operators $T_w$ and shift invariance") and §2.7 ("Upper bounds for the increment of the argument", where good curves are defined). In `JLM_15.tex`, §2 has seven numbered subsections, in this order:
  1. combinatorial lemma;
  2. probabilistic preliminaries;
  3. mean number of zeroes;
  4. operators $T_w$;
  5. almost independence;
  6. bounds for the GEF;
  7. upper bounds for the increment.

  Correct.
- **Remark 3.2.** For the long arcs, the last term of Lemma 3.1(b) needs only $t_R(\log R)^5/R\to0$; in Step 1 its exponent is $\ge\frac{3b\eta}8R/(t_R(\log R)^5)$. The binding constraint $t_R(\log R)^{15}/R\to0$ comes from the cubic term in Step 2. Correct.
- **§6.2.** "For every fixed $\eta>0$, the total decoupling error exceeds $\eta t_R$ only on events of probability $e^{-\omega(a_R)}$" is exactly (5.1). Correct.
- **§6.4, Ghosh–Nishry Theorem 5.2.** The new wording says GN state the theorem and "indicate that it can be obtained by combining their results on the hole event with the approach of [Kri], but do not give the details". This matches GN (arXiv:1810.03268), §5: "Using the results of [32], together with the approach of [40] it is possible to establish … As an example we mention Theorem 5.2". There, [32] is Ghosh–Nishry on the hole event and [40] is Krishnapur, and no proof follows. The added identifier arXiv:1810.03268 is correct.
- **Endpoint $\alpha=\frac12$.** The new sentence gives the limit $\log\mathbb P\{\lvert\xi\rvert>\delta/\sqrt{c_1}\}$. This follows from the CLT and $\operatorname{Var}n(R)\sim c_1R$. Correct.
- **Renamed error term.** $\rho_R$ is now $\varepsilon_R$ in Step 2. No occurrence of $\rho_R$ remains, and $\varepsilon_R$ clashes with nothing.
- **Partition proof.** (P3) is now proved first: $\frac{2\pi R}{L_0}\ge N\ge\frac{2\pi R}{L_0+\ell}-1\ge\frac{\pi R}{L_0}-1\ge\frac R{L_0}$, hence $N\ge L_0+\ell$. (P1) then follows from $(L_0+\ell)(1+1/N)\le L_0+\ell+1$. Correct.
- **Everything else.** Theorem 1.1, Corollary 1.2 and all proofs are unchanged, apart from the items above.

### Compilation and writing rules

- **Compilation.** I compiled a fresh copy in `/tmp` with `latexmk -pdf`. It exited with code 0 and produced 16 pages, with no warnings, no overfull or underfull boxes, and no undefined references or citations. The text of the rebuilt PDF is identical to that of the shipped `main.pdf`.
- **Writing rules.** The author is "Paata Ivanisvili" only, both in the source and in the PDF metadata, where Creator and Producer are empty. The only company names are in the final acknowledgment line, "This work was done with Grok Bot and Cursor agents." "American Mathematical Society" is still in [HKPV]; it is a learned society.

**Optional, no action required.** The new §6.4 sentence refers to Ghosh–Nishry's separate paper on the hole event without citing it. A citation could be added: "Gaussian complex zeros on the hole event: the emergence of a forbidden region", arXiv:1609.00084.
