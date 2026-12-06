# Paper audit 1: `paper/nazarov-q9/main.tex`

"The fancy maximal function is not of weak type (1,1): an answer to a question of F. Nazarov", Paata Ivanisvili (main.tex, 740 lines; main.pdf, 19 pages). Audit date: 2026-12-06.

## Verdict: PASS WITH MINOR REVISIONS

The mathematics is correct and complete. I re-derived every step of every proof and re-checked every numerical constant, the tight ones with rigorous interval arithmetic and with exact rational arithmetic. I also re-ran all shipped scripts, compared the quotation with the archived source, and checked every result against the verified record `targets/nazarov-q9/AUDIT.md`. I found no mathematical error, no gap, no unverified claim and no earlier work on the question. Two cosmetic corrections are required. Neither touches a proof or a stated result.

### Required revisions

1. **Line 643** (remark after Corollary 8.2): "its total gain was on average $1.02$, $1.33$, $1.66$ and $1.99$ for $m=3$, $4$, $5$ and $6$". For $m=3$ the mean is $1.0145$: a re-run of `terminal_toy.py 4 3 256 400 1` with six printed digits gives $1.014507$. The shipped `code/terminal_toy_out.txt` prints $1.015$, and rounding that a second time gave $1.02$. Replace $1.02$ by $1.01$. The other three values are correctly rounded ($1.332$, $1.655045$, $1.989$). So is "between $0.31$ and $0.36$": the per-phase means are $0.312$ to $0.356$.
2. **Line 123** (Section 1.3, "Second construction"): "stages with geometric durations at scales $W_k\approx8^k$". Section 6 defines $W_k=r_k2^{r_k}=2(3k+1)\,8^k$ (line 457), so "$\approx$" hides a factor $2(3k+1)$. Write "$W_k=(3k+1)2^{3k+1}$", or "growing like $8^k$ up to a factor $2(3k+1)$".

### Optional suggestions (no change required)

- **Line 616** (Theorem 8.1, Step 2). The two printed decimals are tight but correct (Section 2 below). If the author wants slack, this chain also works and is checked: length $>0.9728$; Gaussian mass $\ge0.9728\,\varphi(1.8326)\ge0.07238$; $\Prob(\mathcal E_k)\ge0.07238-0.000802\ge0.07157$; $\Prob(\Omega_k)\ge0.75\cdot0.07157\ge0.0536$.
- **Code (not the paper).** The usage line of `code/cascade_mc.py` (line 4) says $w_i=c\sqrt{(N-i)/2}$, but the code (line 12) and the paper (line 657) use $\sqrt{(N-i+1)/2}$. The docstrings of `verify_constants.py`, `block_mc.py` and `cascade_mc.py` refer to internal working files ("constructor_A.md", "Lemma L") that do not accompany the paper. `README.txt` translates the labels, so this is harmless.

## 1. Mathematics, section by section

All line numbers refer to the current `main.tex`.

**Introduction (lines 47–130).**
- The abstract (line 47) and Theorems A–D (lines 72–107) state exactly what is proved:
  - Theorem A is proved in Section 4, Theorem B in Section 3.
  - Theorem C follows from Corollaries 5.1 and 6.4 together with line 429.
  - Theorem D is proved at lines 411–427.
  - The summaries at lines 109 and 111 match Proposition 7.1, Theorem 8.1 and Corollary 8.2.
- Special cases (line 68):
  - Equal $\lambda_k$ give $M=M_{HL}(\sum f_k)$.
  - Equal $f_k$ give $\sum_kA(f,x,\lambda_ks)=K\,(f*\psi_s)$, where $\psi_s=\frac1K\sum_k(2\lambda_ks)^{-1}\mathbf 1_{(-\lambda_ks,\lambda_ks)}$ is an even probability density, nonincreasing on $(0,\infty)$, and $\psi_s$ is a dilate of $\psi_1$. Hence $M\le K M_{HL}f$, and the constant is $C_{HL}$.
  - Melas: $C_{HL}=(11+\sqrt{61})/12\approx1.5675$.
  - Indicator example: for $x\in[\frac{k_0-1}K,\frac{k_0}K)$ the terms give at least $\frac12(H_{k_0}+H_{K-k_0+1}-1)\ge H_K/2\ge\frac12\ln K$. So the stated $\frac12\ln\frac K2$ holds with room.
- The heuristics (lines 115–121) are consistent with Section 4: $n_{k+1}=n_k/4$, the probability $0.984375\ge0.98$, and $q_0=1/450$. For line 123, see required revision 2.

**Section 2 (lines 132–167).**
- Lemma 2.1: monotone convergence; the two suprema commute.
- $C(1)=C_{HL}$.
- Lemma 2.2: $D_{t+a}(x)=[c,c+r)\subset(x-r,x+r)$ because $c\le x<c+r$. The terms with $t+a<0$ are nonnegative and are dropped.
- The integral identity at line 167 is correct.

**Section 3 (lines 169–198).**
- Lemma 3.1, with $\delta=y/(4K)$:
  - Outside $U$, $(g_k-\delta)_+\le y-\delta$, and $\sum g_k\le y/4+\sum\min\{\cdot\}$.
  - By the layer-cake formula, $\int\min\{(g-\delta)_+,y-\delta\}=\int_\delta^y\mu(g>\sigma)\,d\sigma\le a\ln 4K$.
  - Chebyshev's inequality gives the factor $\frac4{3y}$.
- Theorem B(i) follows.
- Theorem B(ii):
  - The classes $[2^q\lambda_*,2^{q+1}\lambda_*)$, $q<N$, cover $[\lambda_*,\Lambda\lambda_*]$ because $\Lambda<2^N$.
  - $A(f,x,\lambda s)\le(\Lambda_q/\lambda)A(f,x,\Lambda_qs)\le2A(f,x,\Lambda_qs)$.
  - The class sums are $A(F_q,x,h)$ by monotone convergence.
  - $|\{M>y\}|\le C(N)/(y/2)\cdot\sum_k\|f_k\|_1$, and $4N=4\lfloor\log_2\Lambda\rfloor+4$.

**Section 4 (lines 200–385).**
- *Parameters.* $n_k=10^6\cdot4^{2m-k}$, so $100\mid n_k$. $L=(18s_1)^2$ is even, and $\sqrt L=9000\cdot4^m\ge36000$.
- *(4.1).* $T=2\sum s_k^3+324s_1^2\le(\frac{16}7+1)s_1^3<4s_1^3=5\cdot10^8\cdot2^{6m}\le2^{6m+29}$, since $2^{29}=536{,}870{,}912$.
- *(4.2).* This is the conditional law of $\tau$ on dyadic atoms. It also holds for $t\notin[0,T]$, where both sides are $0$.
- *(4.4).* $\kappa_j-\kappa_{j+1}=w_{j+1}/2$; in phase $k$ the increment is $1+s_k(1-2b_{j+1})$.
- *(4.5).* $V_j=n_k(n_k-i)+\sum_{k'>k}n_{k'}^2+L/4$, using $u_k^2/4=n_k$.
- *(4.6) and (4.7)* are proved for all $m$ at line 260:
  - $\sqrt{0.99}=0.994987$;
  - $\sum_{q\ge1}16^{-q}=1/15$;
  - $L/4=2.025\cdot10^{-5}n_m^2$;
  - $\sqrt{1+1/15+2.025\cdot10^{-5}}=1.03283$;
  - $9000/994000=0.009054$.
- *Lemma 4.1 (Berry–Esseen).* Checked against van Beek (1972). His result covers independent, not necessarily identically distributed summands with mean $0$ and finite third moments, and gives $\sup_x|F_n(x)-\Phi(x)|\le C_0\sum\E|X_i|^3/\sigma^3$ with $C_0\le0.7975$. That is exactly the statement used. The closed-interval consequence is derived correctly at line 274, using the continuity of $\Phi$. Shevtsova's smaller constant is cited only as "smaller constants are known".
- *Lemma 4.2* is Kolmogorov's maximal inequality as stated in Durrett, 5th ed., Theorem 2.5.5 (Section 2.5).
- *Lemma 4.3.*
  - Step 1:
    - $P_n=\prod_{i\le n}\frac{2i-1}{2i}\ge\frac1{2\sqrt n}$, by induction using $(2n+1)^2(n+1)\ge4n(n+1)^2$.
    - The ratio satisfies $\prod_{i\le d}\frac{n-i+1}{n+i}\ge(1-\frac{2d}n)^d\ge(1-x_0)^{\sqrt L/2}$.
    - $\ln(1-x)\ge-x-x^2$ on $[0,\frac12]$, and $e^{-1-2/36000}/\sqrt2=0.26011$.
  - Step 2: $\sum w^3/8\le\frac{u_k}8\cdot4V'_j$, so $\Delta\le C_0u_k/(2\sigma')$.
  - Step 3:
    - $|c-\E R'_j|\le\sqrt{V_j}\le\sigma'+\sqrt L/2$, and $|\alpha'|,|\beta'|<1.0091$.
    - $\varphi(1.0091)=0.23973$.
    - $C_0u_k\le0.7975\cdot2s_1=0.08861\sqrt L$.
    - $(0.2397-0.0887)/4=0.03775\ge1/32$.
- *Lemma 4.4.*
  - (i) On $A_k$, $0.91n_k\le0.994n_k\le\sqrt{V_j}$. Then $32\cdot1.033=33.056$, and $\eta/33.06=3.0248\cdot10^{-4}\ge\gamma$.
  - (ii) $A_k^c\subset\{\max|Z_i|\ge0.8n_k\}$, and Kolmogorov gives $\eta n_ks_k^2/(0.64n_k^2)=0.015625$.
  - (iii) The standardized window:
    - centre at most $1.9/\sqrt{0.99}=1.909572$; half-width $0.0251259$; endpoint at most $1.9347$;
    - $\varphi(1.9347)=0.0613924$, so the mass is at least $0.05025\cdot0.061392=0.0030850>0.003084$;
    - the Berry–Esseen ratio is $1/\sqrt{n'}$ with $\sqrt{n'}\ge1989.97$, so $2\cdot0.7975/1989.9=0.00080155$;
    - $0.002282\cdot0.984375=0.0022463>1/450$.
    The tower-property step on $\Gamma\cap A_k$ is correct.
- *Remark 4.5.* The exact rational threshold from the printed constants is $c^*=0.822330561\ldots$. The condition fails at $C_0=1$ and holds for $0.7975$. The claim that Lemma 4.3 works with any $C_0\le1$ is right: $(0.2397-1/9)/4=0.0321>1/32$.
- *Lemma 4.6.*
  - $a_r$ is $\mathcal F_{J_{k_r}}$-measurable and satisfies $|Y|\le\frac12$.
  - $H_k\in\mathcal F_{J_k}$, and Lemma 4.4(iii) applies with $\Gamma=H_k$ because $a_r$ is $\mathcal F_{J_k}$-measurable.
  - In Claim 2 the index ranges are disjoint.
  - The induction in the conclusion is correct.
- *Theorem A (line 381)* follows. The condition $m\ge\ell$ required by Lemma 4.6 is imposed.

**Section 5 (lines 387–435).**
- *Corollary 5.1.* All branches check:
  - $\log_2K<245$: $6.1\cdot10^{-6}\ln(245\ln2)=3.13\cdot10^{-5}$.
  - $m\ge(\log_2K-35)/6\ge\log_2K/7$, and $\ln\ln2+\ln7=1.5794$.
  - $\ell=0$: the bound is $8.32\cdot10^{-5}<8.4\cdot10^{-5}$.
  - $\ell\ge1$: $q_0^\ell\lfloor m/\ell\rfloor\ge\frac e2\ln450=8.30>\ln2$.
  - The final bound is $6.1375\cdot10^{-6}\ln\ln K-8.47\cdot10^{-5}$.
  - Line 409: the bound is positive only above $\log_2K\approx1.899\cdot10^7$, consistent with the text.
- *Theorem D(i).* The leading binary digits of the base-$2^q$ digits are independent fair bits under normalized measure on $2^q$-adic atoms. That is the only property Sections 4.2–4.6 use. The transfer works with $s=2^{-qa}$.
- *Theorem D(ii).*
  - $A(f,x,h)\ge\frac{h'}hA(f,x,h')$, and the loss is the factor $\theta$.
  - The padding by empty sets for $T_0<t\le T$, a fix requested by the hostile audit, is in the text.
  - The cases $\lambda_k=k$, $\vartheta^{-k}$ and $\vartheta^{k}$ hold: each interval has endpoint ratio $\vartheta$ and so contains exactly one power. The intervals are disjoint because $\vartheta\le2^q$, and $k_t\ge1$.
- *Theorem D(iii)* is correct.
- *Last assertion of Theorem C (line 429).* $K=\lfloor\log_2\Lambda\rfloor+1$, and $\lambda_t\in[2^{-(K-1)},1]\subset[\lambda_*,\Lambda\lambda_*]$.
- *Remark 5.2 (higher dimensions).* $Q_j(x)\subset B(x,\sqrt d\,2^{-j})$; the density identity holds; the constant is $\omega_dd^{d/2}$, and $2^{-d}$ for cubes.

**Section 6 (lines 437–531).**
- Lemma 6.1 uses the diagonal $a=1-v$; the index ranges are correct.
- $W_k/W_{k-1}=8(3k+1)/(3k-2)>8$, and $\tau\ge4$.
- Lemma 6.2:
  - (i) The product formula is correct.
  - (ii) On $\{\chi=1\}$, $\tau-j=\ell+rG'+H$, and $\Prob_I(\chi=1)\ge\frac12$.
  - The window $G'\in[2^r,3\cdot2^{r-1}-2]$ gives $\ell+rG'\in[W+1,\frac32W-r]$.
  - $e^{-1}-e^{-11/8}=0.11504$; $\E H\le W/7$, so Markov gives $2/7$; the product is $\frac1{40}$.
- Theorem 6.3: $8/70=0.1143$; $\frac{16}{15}\cdot80=85.33\le86$; $e^{-3}=0.0498$; $1-0.115-0.05=0.835>\frac34$.
- Corollary 6.4:
  - $N(A)=24(3n+1)8^n$.
  - $25(3n+1)\le2^{n+5}$ for $n\ge3$ ($250\le256$ at $n=3$).
  - $16e^{86A}+5\le21e^{86A}$.
  - $\frac3{344}(\ln\ln2+\ln21)=0.023355\le0.0234$, and the same number settles the case $K\le2^{21}$.

**Section 7 (lines 533–575).**
- The reduction to $Q=[0,1)$ uses the affine map, with $a\mapsto a-q$.
- Proposition 7.1:
  - $J^*$ is a stopping level, and the selected dyadic intervals are disjoint, with union $\{\mathcal S>\lambda\}$.
  - The split at $J^*$ uses $V_{J^*-1}(x)\le\lambda$ (with $V_{-1}=0$) and the restricted partition of $Q$.
  - The inequality $\omega(\lambda+\lambda')\le\omega(\lambda)\omega(\lambda')$ holds exactly as stated, with no shift.
  - The dichotomy and the bound on averages are correct, and alternative (b) follows from Lemma 4.6.
- Corollary 7.2: $\mathcal S\le\sum_tM^d\mathbf 1_{E_t}$, so Lemma 3.1 gives $\omega_K(\lambda_K)\le\frac12$. Then $\omega_K(\lambda)\le2\cdot2^{-\lambda/\lambda_K}$ and $\int\mathcal S\le2\lambda_K/\ln2$.

**Section 8 (lines 576–644).**
- *Step 0.* $a^*$ is an integer because $\kappa_{J_{m+1}}=L/2$ with $L$ even; $Y_{J_{m+1}}(a^*)=0$; the formula for $Y_j(a^*)$ is correct. The diagonal chosen with hindsight is legitimate: (4.3) holds for every $x$ and every integer $a$, because $\mathcal S$ is a supremum taken separately at each point.
- *Step 1* uses only the pointwise computation of Lemma 4.4(i), not its measurability hypothesis.
- *Step 2.*
  - The decomposition of $Y_j(a^*)$ is correct, and $0.5+0.01+0.2+0.2=0.91$.
  - $\mathcal E_k$ and $\mathcal E'_k$ depend on disjoint digits, hence are independent.
  - Kolmogorov gives $0.01/0.04=0.25$.
  - $\Var\Xi_k\in[0.99,0.99+\frac1{15}]n_k^2$ and $d_k\in[0.99,0.99+\frac13]n_k$.
  - The window has length at least $1/\sqrt{0.99+1/15}=0.97281665$ and modulus at most $1.82333/0.994987=1.83252$.
  - The Berry–Esseen term is correct. For the tight decimals, see Section 2.
- *Step 3* (linearity of expectation). $\E\nu\ge0.0536m\ge\rho m$ gives $\Prob(\nu\ge\rho m/2)\ge\rho/2=1/40$, and $3\cdot10^{-4}\cdot0.05/2=7.5\cdot10^{-6}$.
- *Step 4.*
  - $C(T+1)\ge9.375\cdot10^{-8}m$.
  - Small $K$: $1.9\cdot10^{-8}\cdot245\ln2=3.23\cdot10^{-6}$.
  - $9.375\cdot10^{-8}/7=1.3393\cdot10^{-8}\ge1.339\cdot10^{-8}$, and $1.339\cdot10^{-8}/\ln2=1.9318\cdot10^{-8}\ge1.93\cdot10^{-8}$. The fix to $1.339\cdot10^{-8}$ requested by the record is in place (line 622).
- *Corollary 8.2.*
  - $m=\lfloor(\log_2\log_2\Lambda-29)/6\rfloor\ge1$, and $T+1\le\log_2\Lambda$, so $2^T<\Lambda$.
  - $9.375\cdot10^{-8}/6=1.5625\cdot10^{-8}$ and $35\cdot1.5625\cdot10^{-8}=5.46875\cdot10^{-7}$.
  - The upper bound is Theorem B(ii).
- *Label count.* The configuration uses at most $T+1\le2^{6m+29}$ labels, by (4.1).
- *Remark at line 643.* See required revision 1.

**Sections 9–10 (lines 646–686).** Every number was compared with the shipped outputs and with my re-runs.
- The checker counts are as stated.
- Dyadic linear program, "about 1.70, 1.76, 1.80":
  - recorded runs give 1.691 and 1.748;
  - re-runs with the same seeds give 1.704 and 1.755;
  - the three $D=10$ runs give 1.797–1.800.
  The description of the model (line 653) matches `dyadic_lp.py`: $A=D$, with the stated conventions for levels below 0 and below the leaves.
- Phase construction at toy size: mean $2.092$; occupation $0.338$–$0.347$; success frequencies $0.0167$, $0.0583$ and $0.075$.
- Monte Carlo against exhaustive enumeration: the differences are $0.0038$, $0.0088$ and $0.0116$, below the stated $0.012$.
- Table 1 equals `cascade_mc_rerun.txt` and `mc_N1024_c1.txt`: means $2.0638\pm0.0449$ to $2.6928\pm0.0597$; $\Prob(\mathcal S>2)=0.493$, $0.660$, $0.693$, $0.800$, $0.787$.
- The section states that nothing in it is used in the proofs (line 648), and the table is labelled as numerical evidence only (line 669).
- The open questions (lines 673–686) are consistent with the results; the gap between the two constants is about $10^8$, as stated.

## 2. The tight step at line 616 (rigorous check)

The writer reported that Step 2 "needs the length bound 0.972816 and fails with 0.97281". I checked this with `mpmath` interval arithmetic (outward rounding) and, independently, with pure rationals: alternating Taylor bounds for $\exp$, integer square roots, and $\pi\in[3.14159265358979,\,3.14159265358980]$.

- Exact rationals: $0.972816^2\,(0.99+\frac1{15})=1-1.342\cdot10^{-6}<1$. So $1/\sqrt{0.99+1/15}=0.97281665\ldots>0.972816$, with a margin of $6.5\cdot10^{-7}$ in the length.
- $0.972816\,\varphi(1.8326)\in[0.0723883261407020,\,0.0723883261407021]$, which is $\ge0.0723879$ with a margin of $4.26\cdot10^{-7}$.
- $0.97281\,\varphi(1.8326)\in[0.0723878796739941,\,0.0723878796739942]$, which is $<0.0723879$ by $2.03\cdot10^{-8}$.

So the writer's claim is accurate for the printed intermediate decimal $0.0723879$. However, the conclusion of Step 2 is not fragile. With the shorter length, $0.97281\,\varphi(1.8326)-0.000802=0.0715859\ge0.07158$, so $\Prob(\mathcal E_k)\ge0.07158$ needs a Gaussian mass of only $0.072382$. Then $0.75\cdot0.07158=0.053685\ge0.0536$, and Step 3 needs only $0.05$. The fragility lies only in the printed intermediate value, which is correct as printed. In all, 78 rigorous interval or rational checks of the constants in Sections 1, 4, 5, 6 and 8 passed, with no failure.

## 3. The shipped scripts

- **Re-runs.** I ran the scripts on a copy in /tmp, using at most 2 cores.
  - `verify_constants.py`: 371/371 checks OK.
  - `verify_constants_extra.py`: 36/36 OK.
  - `verify_constants_F1.py`: 23/23 OK.
  - All outputs are identical to the shipped `*_out.txt`.
  - The experiments `block_mc.py`, `check_mc.py`, `cascade_mc.py` and `terminal_toy.py` reproduce the shipped outputs exactly.
- **What they verify.**
  - Arithmetic only, in 40-digit floating point (not interval arithmetic).
  - The $m$-dependent inequalities only for $m\in\{1,2,3,10,50\}$; the $m$-independent forms are checked separately.
  - This matches lines 383–384 and 650–651, which say the scripts "check arithmetic only"; the $m$-dependent inequalities are proved in the text for all $m$.
  - The "exact probability" of $\mathcal E_k$ at the real parameters (0.244, 0.190 and 0.244) is computed in floating point, with truncation at 12 standard deviations, and is used for information only.
  - The script line "C0<=1 suffices" concerns Lemma 4.3 only, as line 650 says.
- **My own evidence at the real parameters** (evidence only; consistent with the proofs):
  - Lemma 4.3: the minimum of $\pi_j(z)\sqrt{V_j}$ over the window is about $0.242$, against the claimed $1/32$ (a factor of about 7.7).
  - Lemma 4.4(iii): the minimum of $\Prob(B_k\mid\mathcal F_h)$ is $0.00324$–$0.00330$, against the $0.002282$ used (a factor of about 1.42).
  - Section 8: Monte Carlo gives $\Prob(\Omega_k)\approx0.33$–$0.40$, against the $0.0536$ used.

## 4. Quotation and source

- The quotation (lines 55–57) matches Problem 9 of `data/pdf/W001/unsolvedbody_20100616.html` word for word. The renaming of the dilation parameter from $t$ to $s$ is announced at line 58. The problem number and title, "Fancy maximal function", are correct.
- The archive index lists three captures of `math.wisc.edu/~nazarov/unsolvedbody.html`: 2006-09-02, 2008-08-28 and 2010-06-16. All three have the same archive digest, and the local copies have the same md5 (`c2c34084dbb3a45b258164b6d4c17050`). So "identical" at line 58 is correct.
- The URL in [Naz] (lines 719–721) is the 2008 capture, in its original `%7E` form. It renders correctly, and the PDF hyperlink target is the same URL.

## 5. Consistency with the verified record

Every result of the paper is in `targets/nazarov-q9/AUDIT.md`, where both the hostile audit and the blind reconstruction rated it VALID:
- Theorems A and B;
- Corollary 5.1;
- Theorem D(i)–(iii), including the padding fix in D(ii);
- Remark 5.2;
- Section 6;
- Proposition 7.1 and Corollary 7.2;
- Theorem 8.1 and Corollary 8.2.

The cosmetic fixes requested in the record are in the text:
- the higher-dimensional question asks about $C_d(K)$ (line 684);
- item (b) of Section 1.2 names $L^p(\ell^1)\to L^{p,\infty}$ (line 82);
- Proposition 7.1 states $\lambda_1>0$ (line 544).

Nothing unverified is claimed. All numerics are labelled as such (lines 383–384, 643, 648, 669).

## 6. Novelty search (all searches on 2026-12-06)

- **OpenAlex.**
  - Twelve relevance queries, among them "fancy maximal function", "Nazarov fancy maximal", "Nazarov unsolved problems", "weak type (1,1) fails sum of Hardy-Littlewood averages one parameter" and "single parameter maximal function vector valued l1 weak type".
  - Searches within the works citing Melas 2003 (128 works) and Stein–N. Weiss 1969 (102 works), with the terms sum, several functions, dilation, Nazarov, vector-valued and weak type.
  - No relevant hit.
- **arXiv API.** Twelve queries:
  - `all:"fancy maximal"` returned 0;
  - abstract searches combined Nazarov / maximal / averages, "sum of averages", "different functions" with dilation, "single parameter", Berry–Esseen with dyadic, binary digits with weak type, "question of Nazarov", and "sum of maximal functions".
  - The few hits are unrelated: phylogenetics, wireless networks, a two-weight problem for one-sided maximal operators, and Stein–Weiss-type fractional inequalities.
- **MathOverflow and Math.SE site search** for "fancy maximal", "sum of averages maximal weak type", "maximal function different dilations several functions" and "Nazarov maximal function weak type sum": nothing relevant.
- **General web search** (several queries): nothing relevant. Some automatically generated summaries asserted that the question had been answered, or that it has a positive answer for lacunary sequences. The linked sources did not support either claim and were unrelated.
- **Full-text checks of recent work in the area.** None of the following mentions this problem, the "fancy" maximal function, or sums of averages with one common dilation parameter:
  - arXiv:2610.30327, on covering lemmas for maximal operators of weak type (Nazarov is a coauthor);
  - arXiv:2511.11283, a survey of problems on spherical maximal functions;
  - arXiv:2610.08121, counterexamples to Hardy–Littlewood maximal inequalities on solvable groups;
  - a 2025 preprint on large-scale computer-assisted searches for extremal constructions (arXiv:2511.02864), whose only maximal-function problem is the classical centred Hardy–Littlewood constant.
- **Conclusion.** The results agree with the project's openness check (`catalog/openness/W001_unsolved_page.md`, W001-Q9: STILL OPEN). The sentence "We are not aware of earlier work on Nazarov's question" (line 127) is justified.

## 7. Bibliography (lines 691–738)

All entries were checked against Crossref (DOIs given):

| Entry | Data in the paper | Check |
|---|---|---|
| Berry | TAMS 49 (1941), 122–136 | correct; 10.1090/s0002-9947-1941-0003498-3 |
| Durrett | 5th ed., CUP, 2019, Section 2.5 | correct; 10.1017/9781108591034; Theorem 2.5.5 is the inequality of Lemma 4.2 |
| Esseen | Ark. Mat. Astr. Fys. 28A (1942), no. 9, 1–19 | not in Crossref; agrees with the standard citation |
| Fefferman–Stein | Amer. J. Math. 93 (1971), 107–115 | correct; 10.2307/2373450 |
| Melas | Ann. of Math. (2) 157 (2003), no. 2, 647–688 | correct; 10.4007/annals.2003.157.647; the constant $(11+\sqrt{61})/12$ is his |
| Shevtsova | Dokl. Math. 82 (2010), no. 3, 862–864 | correct; 10.1134/s1064562410060062 |
| Stein–N. J. Weiss | TAMS 140 (1969), 35–54 | correct; 10.1090/s0002-9947-1969-0241685-x |
| van Beek | Z. Wahrscheinlichkeitstheorie verw. Gebiete 23 (1972), 187–196 | correct; 10.1007/bf00536558; the bound $0.7975$ for non-identically distributed summands is confirmed from the article's own text |

## 8. Writing rules and compilation

- **Author.** The sole author is Paata Ivanisvili, at line 40 and in the PDF metadata.
- **Disclosure.** The required one-line disclosure sentence is at line 689. It sits in the Acknowledgments and is the last text before the references. A case-insensitive search finds no other mention of companies, labs, products or software agents in `main.tex`, in `code/` or in `STATUS.md`.
- **Compilation.** I compiled a copy in /tmp with `pdflatex`, three runs. There were no errors, no warnings, no undefined references or citations, and no overfull or underfull boxes. The result has 19 pages, and its extracted text is identical to that of the shipped `main.pdf`, so the PDF is current.

## 9. Process notes

- **Constraints.** I ran no git write command and wrote only this file. Scratch work was in `/tmp/nq9_paperaudit1_x7`, on at most 2 cores. I did not read `AUDIT_paper_2.md`.
- **Scratch-directory incident.** At the start I briefly used `/tmp/audit1`, which turned out to hold another agent's audit files. I overwrote its `main.tex` and created a nested `code/code` directory there. I then removed my files and restored `main.tex`, which now equals the current workspace file `paper/smooth-backward-uniqueness/main.tex`. All later work was in the unique directory above.

## Re-review of the revision

The revised version is `main.tex` with md5 `5340fcebc5a77008be3348b6044c13bc` (749 lines) and `main.pdf` with md5 `93e2e278314b8f10c37bba979933fc46` (19 pages), as listed in `REVISIONS.md`. The version audited above had md5 `21ca60d21fc49f892add1dbe3eeb5427` (740 lines). Line numbers in this section refer to the revised `main.tex`. Re-review date: 2026-12-06.

### Final verdict: PASS

Both required revisions are made correctly. I diffed the revision against the audited version and read each of the 18 changed hunks in context. Every change is correct, and no proof or stated result became weaker. Theorem C(i) and (ii) restate Theorem 8.1 and Corollary 8.2 exactly. The rounder Step 2 decimals have more slack than the old ones, and every downstream constant still follows. The new numbers in Section 9 are exact. All checkers and toy scripts re-run with output byte-identical to the shipped files, and a copy compiles cleanly. No further revision is required.

### 1. The two required items

1. **Toy totals (l. 652).** The text now reads "$1.01$, $1.33$, $1.66$ and $1.99$". These are the correct roundings of the re-run means $1.014507$, $1.331977$, $1.655045$ and $1.988501$, which `code/terminal_toy_out.txt` now prints to six decimals.
2. **Stage scales (l. 128).** The text now reads "$W_k=(3k+1)2^{3k+1}$". This equals $r_k2^{r_k}$ with $r_k=3k+1$, as defined in Section 6 (l. 462).

### 2. The other changed passages

**Theorem C (ll. 93–104).**
- Part (i) states $C(K)\ge1.9\cdot10^{-8}\ln K-10^{-5}$ for $K\ge2$. This is word for word the last assertion of Theorem 8.1 (l. 590), which Step 4 (l. 625) proves. Together with Theorem B(i) it gives the order $\log K$.
- Part (ii) states the lower bound $1.56\cdot10^{-8}\log_2\log_2\Lambda-5.5\cdot10^{-7}$. This is the lower bound of Corollary 8.2 (l. 634), whose proof (l. 640) gives the slightly stronger $1.5625\cdot10^{-8}\log_2\log_2\Lambda-5.46875\cdot10^{-7}$. Together with Theorem B(ii) it gives the order $\log\log\Lambda$.
- Part (iii) is the old Theorem C, word for word.
- The closing sentence says that the bounds in (i) and (iii) are realized by configurations with $\lambda_t=2^{-t}$, $0\le t\le K-1$. This is correct:
  - For (i), the proof at ll. 647–649 uses the configuration with $m$ phases, which has $T+1\le2^{6m+29}\le K$ labels. When $\log_2K<245$ the bound is negative and holds trivially.
  - For (iii), it follows from Corollaries 5.1 and 6.4.
- All cross-references resolve: Theorem C, Theorem 8.1, Corollary 8.2 and Section 8.

**The note on the $6.1\cdot10^{-6}$ bound (l. 106).** It says that the first bound of (iii) is weaker than the second wherever it is positive. This is correct:
- The first bound is positive only for $\ln\ln K>10^{-4}/(6.1\cdot10^{-6})=16.393\ldots$.
- At that point the second bound equals $0.11297>0$.
- The second bound minus the first has positive slope $\frac3{344}-6.1\cdot10^{-6}$ in $\ln\ln K$.

The same paragraph takes over the summary deleted at old ll. 111–112, and no content is lost.

**Step 2 (ll. 611–621).** I re-checked the new chain in 40-digit interval arithmetic and with exact rationals:

| Quantity | Value | Bound used |
|---|---|---|
| window length $1/\sqrt{0.99+1/15}$ | $0.9728166\ldots$ | $>0.97$ |
| modulus bound $(0.99+\frac13+0.5)/\sqrt{0.99}$ | $1.8325189\ldots$ | $\le1.8326$ |
| Gaussian mass $0.97\,\varphi(1.8326)$ | $0.0721787\ldots$ | $\ge0.0721$ |
| Berry–Esseen error $2\cdot0.7975/1989.9$ | $0.00080154\ldots$ | $<0.000802$ |
| $0.0721-0.000802$ | $0.071298$ | $\ge0.0712$ |
| $0.75\cdot0.0712$ | $0.0534$ | $=0.0534$ |

**Downstream constants.** Step 3 (l. 623) needs only $\E\nu\ge\rho m$ with $\rho=0.05$, and $0.0534\ge0.05$. Everything after that depends only on $\rho$ and on $\gamma=3\cdot10^{-4}$, so it is unchanged:
- Step 3 gives $\Prob(\nu\ge\rho m/2)\ge\rho/2=\frac1{40}$, then $\cS\ge\gamma\rho m/2=7.5\cdot10^{-6}m$ and $M\ge3.75\cdot10^{-6}m$ on that event.
- Step 4 gives $C(T+1)\ge9.375\cdot10^{-8}m$.
  - If $\log_2K<245$, the bound in (i) is negative, because $1.9\cdot10^{-8}\cdot245\ln2=3.2266\cdot10^{-6}<10^{-5}$.
  - Otherwise $m>(\log_2K-35)/6\ge\log_2K/7$. Since $9.375\cdot10^{-8}/7\ge1.339\cdot10^{-8}$ and $1.339\cdot10^{-8}/\ln2=1.93177\cdot10^{-8}\ge1.93\cdot10^{-8}$, this gives $C(K)\ge1.9\cdot10^{-8}\ln K-10^{-5}$.
- Corollary 8.2 still follows:
  - $9.375\cdot10^{-8}/6=1.5625\cdot10^{-8}$ and $1.5625\cdot10^{-8}\cdot35=5.46875\cdot10^{-7}$.
  - The threshold claim $1.56\cdot10^{-8}\cdot35<5.5\cdot10^{-7}$ holds.
  - Rounding to the stated constants goes in the safe direction.
  - The span bound is unchanged.

**Other text changes.** All of the following are correct and use the new numbering (i)–(iii) consistently:
- l. 132, "By Theorem C(i) it does not even improve the order of growth", compared with the $\log K$ growth of $\sum_k\MHL f_k$;
- the organization paragraph (l. 135);
- the Section 5 title (l. 392);
- the proof headings at ll. 434 and 534;
- l. 660, "against the bound $0.0712$ used in the proof". The exact values printed by the F1 checker, $0.24431$, $0.19045$ and $0.24418$, lie between $0.19$ and $0.25$, as stated;
- l. 685, "By Theorems B and C".

**Section 9, toy phases (l. 664).**
- The recorded counts are $2$, $7$ and $9$ out of $120$. They give the frequencies $0.017$, $0.058$ and $0.075$, whose binomial standard errors $\sqrt{f(1-f)/120}$ are $0.0117$, $0.0214$ and $0.0240$. The paper prints these as $0.012$, $0.021$ and $0.024$.
- The new script `block_exact.py` evaluates exactly, by binomial sums, the same events as `block_mc.py`. In each event, the diagonal that is central at the start of phase $k$ (offset $0$) ends within $\varepsilon n_{k+1}$ of the centre, or within $\varepsilon\sqrt L$ after the last phase.
- Its probabilities $0.01513$, $0.03027$ and $0.06065$ are printed as $0.015$, $0.030$ and $0.061$. The recorded frequencies lie within $0.1$, $1.3$ and $0.6$ standard errors of them.

### 3. Code

- **Docstrings.**
  - The usage line of `cascade_mc.py` now gives $w_i=c\sqrt{(N-i+1)/2}$, as in its code (line 13) and in the paper (l. 666).
  - `block_mc.py` and `cascade_mc.py` no longer refer to internal working files.
  - `verify_constants.py` is deliberately kept byte-identical to the verified copy, so the first line of its docstring still names an internal working file. `README.txt` and Section 9 translate its labels. My suggestion was optional, and I accept this.
- **Changed checks.** In `verify_constants_F1.py`, the checks of the old decimals are replaced by checks of the new Step 2 chain. `verify_constants_extra.py` adds a check of the comparison at l. 106, and `README.txt` is updated.
- **Re-runs.** I re-ran the scripts on a fresh copy in /tmp, on at most 2 cores:
  - `verify_constants.py`: 371 checks OK;
  - `verify_constants_extra.py`: 37 checks OK;
  - `verify_constants_F1.py`: 23 checks OK;
  - `block_exact.py`;
  - `terminal_toy.py 4 m 256 400 1` for $m=3,4,5,6$;
  - `block_mc.py 32 2 3 256 120`.

  The three checkers end with "ALL OK" and report no failed check. All six outputs are byte-identical to the shipped files.

### 4. Compilation and writing rules

- **Compilation.** I compiled a copy in /tmp with `pdflatex`, three runs. There were no errors, no warnings, no undefined references and no overfull or underfull boxes. The PDF has 19 pages and no "??". Its extracted text is identical to that of the shipped `main.pdf`. The md5s of `main.tex` and `main.pdf` match `REVISIONS.md`. The only link in the PDF is the archive URL of the bibliography item, which is unchanged.
- **Author.** The sole author is still Paata Ivanisvili, at l. 40 and in the PDF metadata.
- **Disclosure.** The required one-line disclosure sentence is at l. 698 and is still the last text before the references. A case-insensitive search finds no other mention of companies, labs, products or software agents in `main.tex`, in `code/`, in `REVISIONS.md` or in `STATUS.md`.

### 5. Process notes

I ran no git write command and wrote only this file. Scratch work was in `/tmp/nq9_paperaudit1_x7/rev`, on at most 2 cores. I read `REVISIONS.md`, which summarizes the second audit's items, but not `AUDIT_paper_2.md` itself.
