# AUDIT_paper_1: `paper/lp-consensus/main.tex`

**Paper:** "Consensus times of asynchronous $\ell^p$-energy minimization are not monotone in $p$" (Paata Ivanisvili). The PDF has 14 pages.

## Verdict: PASS WITH MINOR REVISIONS

Theorems A and B, Remarks 1.1, 3.9, 4.10 and 4.11, and every lemma and proposition are correct as stated. Every explicit constant was recomputed in 40-digit arithmetic (mpmath). Remark 4.10 claims an exact-quantity grid check from $n_0$ to $10^{30}$; this audit reproduced it independently.

There are five required changes. They are local corrections of numerical statements and descriptions of data. None affects a theorem, a constant in a theorem, or a proof step's validity.

## Required changes

Line numbers refer to `main.tex` as committed (HEAD `73663aa`; the working tree is identical).

**R1. Proof of Theorem A(ii), line 328. A false numerical inequality.**
- Replace `is smaller than $1.857\cdot10^{-4}$ at $n=1000$` with `is smaller than $1.858\cdot10^{-4}$ at $n=1000$`.
- At $n=1000$, $2^{-\sqrt n/2}(\ln(16n)+1.001)=1.857478\ldots\cdot10^{-4}$, which is larger than $1.857\cdot10^{-4}$. The exact correction $2^{-\sqrt n/2}(N\ln(16n)+N+1)/N$ is also $1.857478\ldots\cdot10^{-4}$.
- The figure $1.857\cdot10^{-4}$ is the hostile audit's 4-digit *rounding*. The paper turned it into a strict upper bound, which is false.
- The conclusion $\E\tau_2(\epsilon)\le1.0002N$ is unaffected, since $1+1.8575\cdot10^{-4}<1.0002$. The monotonicity claim is also correct: $\frac{d}{dn}\ln(\cdot)=-\frac{\ln2}{4\sqrt n}+\frac1{n(\ln16n+1.001)}<0$ for $n\ge1000$.

**R2. Lemma 4.9, case (C2a), line 473. Wrong digits.**
- Replace `$\bar B(n_0)=0.2409815\ldots<\frac14$` with `$\bar B(n_0)=0.24098149\ldots<\frac14$`.
- The true value is $\bar B(n_0)=0.2409814907\ldots$, so the displayed expansion "0.2409815…" is not a truncation of it.
- The bound itself is fine. Constructor F1 states it correctly as "$B\le0.2409815$".

**R3. Proof of Proposition 3.8, line 316. "If and only if" is false as written.**
- Replace `which is at least $0.1(n+1)\ln n$ if and only if` with `which is at least $0.1(n+1)\ln n$ provided that`.
- $F$ uses rounded-up constants: $0.2489\cdot3.9958=0.99455462\le0.99456$ and $0.2489\cdot5.01=1.246989\le1.247$. So $F(n)\ge0$ is sufficient, but not equivalent.

**R4. Table 1, row $n=4000$, line 516.**
- Replace the ratio `$41.8$` with `$41.7$`.
- The raw data (`targets/lp-consensus/code_comp/results/broom_2_3_0.25_hub0_L0.5.json`) give $\E\tau_3/N=314.68$ and $\E\tau_2/N=7.538$, so the ratio is $41.746\pm3.16$. computation.md also reports $41.7\pm3.2$.
- The value 41.8 comes from dividing the rounded entries, $315/7.54$. All other entries of the table match the JSON after rounding.

**R5. Section 5, line 506. The description of the data is inaccurate.**
- Replace `With the hub started at $0.22$ the fast runs disappear, and` with `With the hub started at $0.22$ the fast runs become rare (the median of $\tau_3(\frac14)$ is then close to its mean), and`.
- The data are in `broom_2_3_0.25_hub0.22_L0.5.json`:

  | $n$ | minimum $\tau_3/N$ | median $\tau_3/N$ |
  |---|---|---|
  | 250 | 3.0 | 52 |
  | 1000 | 4.5 | 180 |
  | 4000 | 5.9 | 757 |
  | 16000 | 21.3 | 2436 |
  | 64000 | 312 | 9994 |

- At $n=16000$, 2 of 40 runs fall below a tenth of the median; at $n=64000$, 1 of 12 does. So fast runs persist at every simulated $n$, but they are rare.

## Optional changes

- **O1. Remark 4.10, line 484.** The claimed check of the exact quantities on a ratio-1.05 grid up to $10^{30}$ is true: this audit reran it (details below).
  - The project's archived script, `targets/lp-consensus/scratch_audit/constants_audit.py`, checks only the monotone majorants, on $4\cdot10^{10}$ to $10^{24}$, plus exact values at seven points.
  - Either archive a script that performs the stated check, or word the remark to match the archived computation. No proof depends on the remark.
- **O2. Section 1.4, line 136.** "so a worst-profile formulation is needed" is stronger than what is shown. Suggested wording: "so a positive comparison valid on all graphs requires a weaker formulation, such as the worst-profile one (Question 6.3), or a restricted class of graphs (Question 6.4)".
- **O3. Remark 1.1, line 120.** "as suggested by \cite{ANP}" could become "as the exponents in \cite[Theorem~1.2]{ANP} indicate". ANP's Section 6 suggests monotone decrease in $p$, which is consistent with this, but it says nothing explicit about the reverse inequality.
- **O4. Bibliography entry [GPZ], lines 570–573.**
  - Version 2 of the manuscript carries the title "Sharp polynomial convergence rates for $\ell^p$-relaxation on graphs with boundary". The arXiv listing still shows the v1 title, which is the one the paper uses.
  - "Section 6" and "Question 6.1" exist only in v2. In v1 the corresponding material is Section 5 and Question 5.1, which is a same-profile boundary formulation.
  - The entry already pins "version 2"; adding the v2 title would make it unambiguous.
- **O5. Section 5, broadcast tree.** "a ratio growing like $\ln M$" could add "for $10\le M\le10^4$". The fit is $0.39+1.13\ln M$; with $A=0$ the ratio decreases.
- **O6. Section 5, other triples.**
  - State the hub starting values. The hub starts at $\rho$ for $(2,3,0.1)$ ($\rho=0.07$) and for $(2,10,\frac14)$ ($\rho=0.2$). It starts at 0 for $(1.5,4,\frac14)$ ($\rho=0.3$).
  - Give the fitted exponents rather than "close to $2/(p_2-1)$", which is loose for $(1.5,4,\frac14)$:

    | Triple | Fitted exponent of $\E\tau_{p_2}/N$ | $2/(p_2-1)$ |
    |---|---|---|
    | $(2,3,0.1)$ | $0.96\pm0.01$ | $1$ |
    | $(1.5,4,\frac14)$ | $0.61\pm0.02$ | $0.67$ |
    | $(2,10,\frac14)$, $n\le6.4\cdot10^4$ | $0.30\pm0.01$ | $0.22$ |
    | $(2,10,\frac14)$, $6.4\cdot10^4\le n\le10^6$ | $0.22\pm0.06$ | $0.22$ |

- **O7. Section 4.1, line 356.** Add "(at $t=s_1$ all bristles count as originals, so $K(s_1)=n$ and $K_1(s_1)=k'$)". "Original" is defined only for $t\ge s_1$, while $K(t)$ uses time $t-1$, and Step 2 of Proposition 4.8 uses $K(s_1)=n$. The natural reading is unambiguous.
- **O8. Margins (optional strengthening).** Lemma 4.4 already proves $\E e^{J/2}\le2.8468\,(K^*)^{0.7842}$. Using that bound would give $\Prob(J^{(15540)}\ge32)\le6.3\cdot10^{-4}$ instead of $0.003732$, and would enlarge the $P_3$ margin, currently $4.2\cdot10^{-5}$.
- **O9. Abstract.** "every graph" could read "every connected graph", as in ANP.
- **O10. Question 6.1 quotation.** The quote silently corrects the source typo "$f_0$and". This is acceptable and can stay.

## Verification record

### (1) Correctness, line by line

**Section 2.**
- Lemma 2.1, parts (a)–(g), checked: the closed forms in (e) and (f) and the $\psi_p$ criterion in (g).
- Lemma 2.2: monotonicity, and that degree-1 and degree-2 vertices update the same way for every $p$.
- Lemma 2.3: $\E[X(X-1)]=s(s-1)(1-\frac2N)^j\le s(s-1)q^{2j}$, $\operatorname{Var}X\le\E X$, then Chebyshev.
- Remark 2.4: $\E\tau^{\rm cont}=\E\tau/N$. This is ANP Section 1, line 646 of the source.

**Section 3 (star).**
- Lemma 3.1 and Proposition 3.2. With $B=\cE_p(f)(2/\epsilon)^p$, $t_0\le N\ln B+1$ and the tail sum is at most $N$.
- Lemma 3.3: $\Prob(K\ge j)=2^{-j}$, and $v_1\le c_j\le1-(1-v_1)^j$ by induction.
- Proposition 3.4: $\Prob(K>\epsilon n)=2^{-\lfloor\epsilon n\rfloor-1}\le2^{-\epsilon n}$, $\cE_2(f_{\sigma_\ell})\le1$, and $\ln(4/\epsilon^2)\ge0$ for $\epsilon<2$.
- Lemma 3.5: the frozen groups, with $f_{\sigma_\ell}(\ell)=f_{\sigma_\ell-1}(o)\ge v_1$.
- Lemma 3.6: $\ln(1/q)\le1/n$, $\sum_{j\le J_0}e^{j/n}\le n(me^{1/n}-1)$, and $ne^{1/n}\le n+2$.
- Lemma 3.7:
  - $A\in\cF_{\sigma_o}$ is independent of $(w_j)$;
  - $|Z|=Y_{\Lambda-1}$;
  - $n-h=\E Y_{k_1}+\frac{n-1}2(1-q^{k_1})$;
  - $\Prob(k_1\le\Lambda-1\le k_2)=q^{k_1}-q^{k_2+1}$;
  - both Chebyshev bounds hold.
- Proposition 3.8:
  - $e^{-k/n}\le q^k\le e^{-k/N}$;
  - $0.8(\alpha+1)=0.978515$;
  - the $\Pi$ loss is $101.0098/(n-1)\le102/(n-1)$, decreasing to $100.98/(n-1)$;
  - the simplified bound is $\ge0.1N\ln n$ for all $n\ge1000$, by the analytic argument. A grid check of $\min[\text{simplified}/(N\ln n)]$ over $10^3$ to $10^{15}$ gives $0.104662$, attained at $n=1000$; the exact Lemma 3.7 bound there is $0.105185$;
  - the $\liminf\ge\frac12$ argument is uniform in $(p,\epsilon)$.
- Theorem A.
  - (i): $(n-1)^{1/(p_2-1)}<e^{1/c}\le3$, so $v_1>\frac14$ strictly. At $c=1/\ln3$ the margin $v_1-\frac14$ is $3.0\cdot10^{-5}$ at $n=10^3$.
  - (ii): $1+\sqrt{n-1}<2\sqrt n$.
  - Both upper bounds are $\le1.0002N$; the only slip is R1.
  - The ratio $\ge0.0999\ln n$, and $(\frac12-o(1))\ln n\le$ ratio $\le O(\ln n)$ for fixed $c$.
- Remark 3.9: $(Np_2\ln(2/\epsilon)+N+1)/(N/2)\le2p_2\ln(2/\epsilon)+3$.

**Section 4 (broom).**
- Lemma 4.1: the local rules and the handle maximum principle.
- Lemma 4.2:
  - (a) copies hold earlier hub values;
  - (b) the originals form a suffix of $\pi$;
  - (c) relabelling invariance gives the uniform law of $\pi$ given $\cF_{s_1}$.
- Lemma 4.3. Hoeffding's Theorems 1 and 4 cover sampling without replacement, and the bound is applied to both marked and unmarked elements.
- Lemma 4.4:
  - $\Prob(G_K\ge j)=(K+1)^{-j}$, with independence by the strong Markov property at the first-choice times;
  - $\E e^{G_K/2}=K/(K+1-\sqrt e)$;
  - $g$ is decreasing, and $\sum_{K=2}^{K^*-1}1/K\le\ln K^*$.
- Lemma 4.5:
  - the expected energy drop is $\frac1Ng^\top\mathcal N^2g\ge\frac{\lambda_1}N\cE$;
  - $\sum d_vf^2=\frac1{4|E|}\sum d_ud_v(f(u)-f(v))^2\le|E|D\,\cE$;
  - $|E|=n+L$ and $D=L+1$.
- Lemma 4.6:
  - duality $\E h_t=(\E A)^th_0$;
  - reflection gives a factor 2, and the absolute value another factor 2;
  - Hoeffding's Theorem 2 for $\pm1$ steps gives $e^{-L^2/(2m)}$.
- Proposition 4.7:
  - $y_1=k'/(n+1)\le b$;
  - the induction gives $Y^*\le b+(j_2-1)K_2^*/(n+1)$;
  - $\mathcal E_2\in\cF_{T_1}$;
  - $\E T_1\le N(\ln n+2)$.
- Proposition 4.8.
  - Step 1: $q^{\lfloor0.1N\rfloor}\le e^{-0.1+1/N}$, and the Chebyshev bound gives $40/k$.
  - Step 2: $\phi(a)=\gamma_3((1-a)^2+a^2)$ holds identically (difference $<10^{-40}$). Also $\phi(a)/\gamma_3=0.585407\ge\frac12$, and $-155.4+\frac14=-155.15$.
  - Step 3: $M_3(0^{K+1},A^{n-K})$, $\beta$ and $\beta_0$.
  - Step 4: $\Prob(\cC^c)\le N/T$; the hub updates with $K\ge K_3^*$ come first; $\ln(1+x)\le x$.
  - Step 5: $\E f_T(z_L)\le N/T+4e^{-L^2N/(4T)}$.
  - Union bound: $101N/T+400e^{-L^2N/(4T)}$ equals constructor's $N/T+\frac1\eta(N/T+4e^{-\cdots})$. Also $\cJ^c\subseteq\{J\ge32\}$.
- Lemma 4.9: each majorant and each monotonicity claim was checked. The constants are in the table below.
- Proof of Theorem B: $(\theta N\sqrt n-1)\cdot0.0763\ge0.0038N\sqrt n$ because $N\sqrt n\ge8\cdot10^{15}$. The ratio at $n_0$ is $27.72>27$.
- Remark 4.11:
  - test function $f(z_i)=i$: $\cE(f)=L$, and the weighted variance is at least $2\sum_{i<L}i^2$, using $L^4/(2(n+L))\le L^2$;
  - $(L-1)L(2L-1)/3\ge L^3/2\iff L^2-6L+2\ge0\iff L\ge5.65$;
  - $L^2\le2(n+L)$ always holds;
  - $\Prob(\tau_2>t)\ge\frac43((1-\lambda/N)^t-\frac14)$;
  - $-\ln(1-x)\le x/(1-x)$ gives $(\ln2/3)(N/\lambda-1)$;
  - Gan's $\tau$ is $\min\{t:\osc(f_t)\le\epsilon\}$ with $\sup$ over $[-1,1]^V$, so the $[0,1]$-to-$[-1,1]$ rescaling maps $\epsilon=\frac14$ to $\frac12$ correctly.

**Changes relative to the audited constructor_A.md.** All were checked.
- $\Prob(J\ge32)\le2.85\cdot15540^{0.97}e^{-16}=0.0037311322<0.003732$, and $\Prob((\cR^-)^c)\le0.0049880950<0.004989$. Both are correct.
  - These tightened values are what make "$P_3\ge0.0763$" true at $n_0$.
  - With the constructor's rounded $0.0050$ and $0.0038$ inside $P_3$, one gets $\bar P_3(n_0)=0.07626<0.0763$. The constant $0.0038$ in Theorem B would still survive, since $0.05\cdot0.07626=0.003813$.
- Theorem A(ii) is correct, apart from the slip in R1.
- Fix F1 is fully incorporated. Every "decreasing in $n$" claim is replaced by an explicit monotone majorant with a proved monotonicity; the only slip is the digit error in R2.
- Remark 4.11 (worst profile) and Remark 1.1 (reverse comparison) are correct.
  - Remark 1.1 uses ANP Theorem 1.2 exactly. Part (b) gives $\E\tau_{p_2}(\frac12)\le C n^{\beta_{p_2}}\log(2n)$ with $n\le N$.
  - The converse gives $|V|\le N$ and $f_0:V\to[0,1]$ with $\tau_p(\frac12)\ge\tilde c_pN^{\beta_p}$ for every update sequence.
  - For $1<p_1<3$ and $p_2>p_1$, $\beta_{p_2}<\beta_{p_1}$.
- The ANP theorem number is now correctly 1.2; constructor_A.md had "1.1(b)".

**Recomputed constants (40 digits).**

| Location | Claim in paper | Value | Status |
|---|---|---|---|
| Prop. 3.8 | $\ln20+1\le3.9958$; $0.6-102/999\ge0.4978$ | 3.9957323; 0.4978979 | ok |
| Prop. 3.8 | $F(1000)>31$, $F'>0$ | 32.06699; $F'(1000)=0.18280$ | ok |
| Thm A(i) | $2^{-n/4}(N\ln64+N+1)/N\le10^{-70}$ at $n=1000$ | $2.85\cdot10^{-75}$ | ok |
| Thm A(ii) | $2^{-\sqrt n/2}(\ln16n+1.001)<1.857\cdot10^{-4}$ | $1.857478\cdot10^{-4}$ | **false (R1)**; conclusion ok |
| Lemma 4.4 | $1/(2-\sqrt e)<2.8468$; $g(2)<0.7842$ | 2.8467422; 0.7841917 | ok |
| Prop. 4.8 | $a=0.29335\ldots$ | 0.2933511563 | ok |
| Prop. 4.8 | $e^{-12.432}/(1-e^{-0.0008})<0.004989$ | 0.0049880950 | ok |
| Prop. 4.8 | $2.85\cdot15540^{0.97}e^{-16}<0.003732$ | 0.0037311322 | ok |
| Lemma 4.9 | $\bar B(n_0)=0.2409815\ldots$ | 0.2409814907 | digits wrong (R2); bound ok |
| Lemma 4.9 | $8/(8\ln n+1)\le0.041$; $0.0008\sqrt{n_0}-4\ln n_0=62.3\ldots$ | 0.040755; 62.3514 | ok |
| Lemma 4.9 | $1/(1-e^{-0.0008})<1251\le0.01n_0^{0.485}$ | 1250.50; 1386.75 | ok |
| Lemma 4.9 | $\ln16+2\ln1.00001+1\le3.78$; $C_{\rm cr}\le1.7Nn^{1.5}\ln n$ | 3.77261; factor 1.66003 | ok |
| Lemma 4.9 | $5.1n_0^{-2.015}\ln n_0\le10^{-19}$ | $5.395\cdot10^{-20}$ | ok |
| Lemma 4.9 | (C3a) majorant $=0.2601933\ldots>0.26$ | 0.2601933081 (margin $1.93\cdot10^{-4}$) | ok |
| Lemma 4.9 | $\bar P_3(n_0)=0.076341\ldots\ge0.0763$ | 0.0763415774 (margin $4.16\cdot10^{-5}$) | ok |
| Thm B | ratio at $n_0$ $>27$ | 27.7249 | ok |

**Exact-quantity grid (Remark 4.10).** The exact quantities, with their ceilings and floors, were evaluated at 993 integers. These were the 1.05-ratio grid from $4\cdot10^{10}$ to $10^{30}$, plus $m^2$ and $m^2\pm1$ for seven values of $m$ between $2\cdot10^5$ and $10^7$, plus $n_0,\dots,n_0+59$. All conditions hold. The worst values over the grid were:

| Quantity | Worst value | Requirement |
|---|---|---|
| $B$ | 0.2409800 | $\le\frac14$ |
| (C2b) left side over $N$ | $3.87\cdot10^{-20}$ | $\le1$ |
| (C3a) left side | 0.2601933 | $>0.26$ |
| $P_3$ | 0.0763416 | $\ge0.0763$ |
| $TP_3/(N\sqrt n)$ | 0.0038171 | $\ge0.0038$ |

### (2) The theorems state exactly what is proved

Yes, for Theorem A (both versions, the ratio $0.0999\ln n$, and the $(\frac12-o(1))\ln n$ to $O(\ln n)$ asymptotics for fixed $c$), for Theorem B ($n\ge4\cdot10^{10}$), and for the abstract. No statement claims more than its proof. The hypotheses ($n\ge1000$; $n\ge n_0$; $n>K_3^*$; $2\le K^*\le n$) are all stated and met.

### (3) Question 6.1 and the related work

- **Question 6.1 of ANP** (source TeX lines 2636–2640). It is quoted verbatim, apart from fixing the source typo "$f_0$and" and spacing. The numbering is right: `question` shares the section counter, and it is the first numbered item of Section 6.
- **The preceding ANP sentence** (line 2635) is quoted verbatim. ANP's $\tau_p(\epsilon)=\min\{t:\osc(f_t)\le\epsilon\}$ matches the paper's definition.
- **Gan, arXiv:2609.03856 v1.** The definition of $\mathsf T_p$ (sup over $[-1,1]^V$) matches. Corollary 4.6 is stated exactly. The Section 9 sentence is quoted verbatim.
- **GPZ, arXiv:2512.05424 v2.**
  - The Section 6 sentence is quoted verbatim.
  - Question 6.1 is indeed the worst-profile comparison $T_{p_2}(G,B,\epsilon)\le C_{p_1,p_2}T_{p_1}(G,B,\epsilon)$, with $\sup$ over $f_0:V\to[0,1]$.
  - The paper's description, including "single-profile results do not decide such worst-profile questions", is accurate. On the title, see O4.

### (4) References

All six exist and support their claims:
- ANP: title, authors and arXiv number match the source TeX.
- DeGroot, JASA 69(345), 118–121 (1974).
- Elboim–Peres–Peretz, RSA 65(4), 857–895 (2024). This matches Gan's bibliography.
- Gan: author Chenyu Gan; the title matches.
- Gan–Peres–Zuo: authors Chenyu Gan, Yuval Peres, Junchi Zuo; the version is pinned, but see O4 on the title.
- Hoeffding, JASA 58(301), 13–30 (1963). Theorems 1, 2 and 4 are cited for the correct statements.

### (5) Simulations are labelled as numerical evidence

Yes.
- Section 5 opens with "numerical evidence only; no proof uses it", and the Table 1 caption repeats it.
- The star figures match audit_hostile.md and computation.md: $1.006\pm0.016$, $1.007\pm0.016$, $0.947\pm0.032$; $0.588/0.567/0.554$; $0.634/0.601/0.585$; and the fits $0.625+0.503\ln n$, $1.220+0.522\ln n$ over $100\le n\le10^5$.
- The broom claims match: $\tau_2\le T_1$, hub $\le0.233$, $\hat\Prob(\tau_3>T\mid\cA)=1$, $f_T(z_L)=0$ up to $10^6$, and the exponents $n^{0.69}$ ($0.694\pm0.025$) and $n^{0.93}$ ($0.930\pm0.014$).
- The exceptions are R4, R5, O5 and O6.

### (6) Writing rules

- The author is "Paata Ivanisvili" only, in both `\author` and the PDF metadata.
- A case-insensitive search of `main.tex` and the PDF text found no company or product names, and no tool names (Python, mpmath and the like), except the acknowledgment line. That line reads exactly "This work was done with Grok Bot and Cursor agents."
- There are no e-mail addresses or URLs.

### (7) Compilation

- I ran `cp -r paper/lp-consensus /tmp/audit1_fresh` and then `latexmk -pdf`. It exited with code 0 and produced 14 pages.
- There are no LaTeX warnings, no overfull or underfull boxes, and no undefined references.
- The `pdftotext` output of the fresh build is identical to that of the shipped `main.pdf`.

*Scope: no git write commands were run, `AUDIT_paper_2.md` was not read, and scratch scripts lived only in `/tmp`.*
