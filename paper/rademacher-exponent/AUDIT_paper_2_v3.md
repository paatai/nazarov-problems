# Paper audit 2, version 3: `paper/rademacher-exponent/`

Auditor 2, working independently of auditor 1; I did not read `AUDIT_paper_1*` or `code_audit1_v3/`.

**What I audited:**
- `main.tex` has md5 `53fa36d780e87262eaf966dde60a8e6c` and is identical to commit 6e944e7e.
- `main.pdf` has md5 `0f67ab9a47aa10008ec36f00aa40da0c` and 33 pages.
- Version 2 (commit dfc458fd, 25 pp.) is final and was not re-audited.
- I read the text diff `git diff dfc458fd 6e944e7e -- paper/rademacher-exponent/main.tex` and all new or changed text: §1.2, §1.4, §1.5, §1.6, the abstract, §10, §11 and the † marks.

**Records read:**
- `targets/ROLES.md`;
- `STATUS.md` (version 3 section);
- `targets/rademacher-exponent/AUDIT.md` (third pass and the coordinator's verdict);
- `constructor_C.md`, `audit_hostile_C.md`, `blind_reconstruction_C.md`, `blind_statements_C.md`;
- the source `data/src/P090/section_Two-examples_v1_1.tex` (NNS §4).

## Verdict: **PASS WITH FIXES**

The new mathematics is correct:
- Theorem 1.6;
- Lemmas 10.1–10.3;
- Corollaries 10.4–10.6;
- Remarks 10.7–10.8;
- Proposition 11.3, Lemma 11.5 and Proposition 11.6.

I re-derived every step and every explicit constant and found no gap. My finite-model and worst-case numerical tests (§3) found no violation.

The remaining checks also pass:
- The build is clean: 33 pages, no warnings.
- The cited scripts reproduce their outputs byte for byte.
- The author line, the `pdfauthor` field and the acknowledgment are exactly as required.

Two sentences state heuristic content wrongly or as fact; they need the textual fixes below. I compiled a copy with both fixes applied in `/tmp`. It builds cleanly, with no warnings and still 33 pages.

## Required fixes

### R1. §11, the paragraph after Problem 11.7 (`main.tex` line 1400), fourth sentence

**Old:**
```
By Heuristic~\ref{heur:cantor2}, a gain $\frac{c\log n}nx$ on Cantor-type sets requires filling holes at about $\log n$ levels at once.
```

**New:**
```
Heuristically, as in Heuristic~\ref{heur:cantor2}, a step at a single scale fills the holes of at most one level of a Cantor-type set with hole density $\eta$, or of a twisted version of it, and so gains about $\eta x$; for $\eta$ of order $\frac1n$, below the range $\eta\ge\frac{K\log n}n$ of Heuristic~\ref{heur:cantor}, a gain $\frac{c\log n}nx$ would therefore require filling holes at about $\log n$ levels at once.
```

**Reason.** As written, the sentence contradicts the heuristic it cites.
- Heuristics 7.7 and 8.8 concern Cantor-type sets with hole density $\eta\ge K\log n/n$.
- In Heuristic 8.8, a single-scale step fills one level and multiplies the measure by about $(1-\eta)^{-1}$. That is a gain of about $\eta x\gtrsim\frac{\log n}nx$, at cost $e^{O(n\log n)}$, which is exactly alternative (i) of Problem 11.7.
- This is also how Heuristic 8.8 arrives at the total $\exp(\Theta(nL\log n/\eta))=\exp(\Theta(L^3))$.
- So on those sets, a gain of $\frac{c\log n}n x$ needs only one level, not $\log n$ levels.

The claim is right only for hole density $\eta$ of order $1/n$. That is how the source states it (`constructor_C.md` §5.5(2): "twisted Cantor sets with $\eta=\frac Cn$ ($C>4$)"), and the paper dropped both qualifiers when condensing it.

Also, the untwisted Cantor-type sets are product sets, so they are excluded from the hypothesis of Problem 11.7 in any case. Deleting the sentence would also remove the inconsistency.

### R2. Abstract (`main.tex` line 57), last sentence but one

**Old:**
```
in particular, the Cantor-type sets on which the spreading scheme is slow satisfy the inequality with the power $2$.
```

**New:**
```
in particular, the Cantor-type sets on which, heuristically, the spreading scheme is slow satisfy the inequality with the power $2$.
```

**Reason.** The paper does not prove that the scheme is slow on these sets.
- The slowness comes from Heuristics 7.7 and 8.8, which are labelled "a heuristic discussion, not a proof".
- Remark 10.7(b) correctly says "if the heuristics are correct", and §1.6 says "the heuristics are not proofs".
- The abstract should not state the slowness as a fact.
- The second half of the sentence, power 2 for these sets, is proved (Theorem 1.6), so one word suffices.

For the same wording in §1.2 (line 155), see optional suggestion O1.

## 1. Mathematical checks, written out

Throughout, $p=\mathcal P(\Omega_1)$, $g=m(G)$, $\|f\|=1$, $\kappa=\frac1{20}$ (the paper's local notation in the proof of Theorem 1.6) and $b'=b/\kappa$, so $|b'|\le1$.

### 1.1 Lemma 10.1: Turán lemma for the distance to a subspace

1. **Identity (10.1).**
   - Take an orthonormal basis $v_1,\dots,v_d$ of $V$ and $\mathsf A(y)=[y,v_1,\dots,v_d]$.
   - The Gram matrix $\Gamma=\mathsf A^*\mathsf A$ has lower-right block $I_d$. The Schur complement gives $\det\Gamma=\|y\|^2-\sum_j|\langle y,v_j\rangle|^2=\operatorname{dist}(y,V)^2$.
   - Cauchy–Binet gives $\det\Gamma=\sum_{|S|=d+1}|\det\mathsf A_S(y)|^2$ for finite $I$; both sides are $0$ when $|I|\le d$.
   - For countable $I$, truncate to $I_N\uparrow I$. The truncated Gram matrices converge entrywise, so their determinants converge, while the Cauchy–Binet sums increase (monotone convergence).
   - Checked numerically for $|I|\le10$, $d\le4$: relative error $5\cdot10^{-15}$.
2. **Order of $p_S$.**
   - $p_S(\theta)=\det\mathsf A_S(x(\theta))$ is linear in the first column $(\alpha_ie(\lambda_i\theta))_{i\in S}$.
   - So $p_S=\sum_{i\in S}\alpha_iC_{S,i}e(\lambda_i\theta)$ with constant cofactors $C_{S,i}$, which I checked numerically with repeated real frequencies.
   - Its order (number of distinct frequencies) is $\le d+1$, so Theorem 2.6 gives exponent $2\,\mathrm{ord}-1\le2d+1$, using $m(G)/A\le\frac12<1$.
3. **Summation.**
   - $F=\sum_S|p_S|^2$ pointwise (countably many $S$), and Tonelli gives $\int_GF\ge(m(G)/A)^{2d+1}\int_0^1F$.
   - $F$ is continuous: $\theta\mapsto x(\theta)$ is continuous in $\ell^2$ by dominated convergence, and $\operatorname{dist}(\cdot,V)$ is 1-Lipschitz.
4. **Sharpness.**
   - Take $\alpha_i=\sqrt{d+1}\binom di(-1)^{d-i}$, $V=u^\perp$ with $u=(d+1)^{-1/2}(1,\dots,1)$.
   - Then $F=|\langle x,u\rangle|^2=|e(\theta)-1|^{2d}$ and $\int_0^1F=\binom{2d}d$.
   - On $G=[-\varepsilon,\varepsilon]$: $\int_GF\le2\int_0^\varepsilon(2\pi\theta)^{2d}d\theta=\frac{\pi^{2d}(2\varepsilon)^{2d+1}}{2d+1}\le\pi^{2d}m(G)^{2d+1}$.
   - Numerical log-log slopes for $d=1,\dots,6$: $2.9999, 4.9998,\dots,12.9993$.

### 1.2 Lemma 10.2

**(a)** This is the lower tail of Lemma 3.1 at $\theta=0$.
- The matrix $U=(u_{j,k})$ may be complex: $\xi^TM\xi=\xi^T(\operatorname{Re}M)\xi$, because $\operatorname{Im}M$ is antisymmetric.
- With truncation and the limits written in the proof, it gives the same $c_0$ as Theorem 1.3.

**(b)** The trace argument.
- Take an orthonormal basis $u_1,\dots,u_d$ of $W_{\Omega_1}$.
- Then $\frac{dp}2>\sum_j\langle S_{\Omega_1}u_j,u_j\rangle=\mathbb E[\mathbf 1_{\Omega_1}K_u]\ge\frac{3d}4(p-2e^{-c_0d})$.
- Hence $e^{c_0d}<6/p$.
- An infinite-dimensional $W_{\Omega_1}$ is excluded by the same argument, applied to every finite $d$.

**Side remark.** "$T_E=pI$ for $E=\Omega_1\times\mathbb T$" is correct, since $\langle T_E\varphi_k,\varphi_l\rangle=p\,\delta_{kl}$.

### 1.3 Lemma 10.3 (atoms)

- $\langle S_Xc,c\rangle=2^{-s}\bigl(|\sum_{j\in J}\epsilon_jc_j|^2+\sum_{k\notin J}|c_k|^2\bigr)$; the cross terms vanish by independence.
- The eigenvalues are $s2^{-s}$, $0$ (multiplicity $s-1$) and $2^{-s}$.
- Since $p/2=2^{-s-1}$, we get $d_X=s-1$; and $S_\Omega=I$, so $d_\Omega=0$.

### 1.4 Proof of Theorem 1.6

**The lifted operator and the min-max bound.**
1. $\|\Psi(c,\beta)\|\le\|\Psi_0c\|+|\beta|\,\|b'\mathbf 1_{\Omega_1}\|\le\|c\|+|\beta|\le\sqrt2\|(c,\beta)\|$, so $0\le\widetilde S\le2I$.
2. The compression of $\widetilde S$ to $\ell^2\oplus0$ is $S_{\Omega_1}$.
3. Take $v\ne0$ in $\widetilde V=\mathbf 1_{[0,p/2)}(\widetilde S)H$. Then $\int(\frac p2-\lambda)\,dE_v(\lambda)>0$, so $\langle\widetilde Sv,v\rangle<\frac p2\|v\|^2$.
4. Hence $\langle S_{\Omega_1}c,c\rangle<\frac p2\|c\|^2$ on $Y\setminus\{0\}$, where $Y=\{c:(c,0)\in\widetilde V\}$.
5. Suppose $\dim Y\ge d+1$. Then some nonzero $c\in Y$ is orthogonal to the $d$-dimensional $W_{\Omega_1}$. Lemma 10.2(b), which states exactly this property, gives $\langle S_{\Omega_1}c,c\rangle\ge\frac p2\|c\|^2$, a contradiction. So $\dim Y\le d$.
6. $Y\oplus0$ is the kernel of $(c,\beta)\mapsto\beta$ on $\widetilde V$, so $\dim\widetilde V\le d+1$; this argument also excludes $\dim\widetilde V=\infty$.

**Identity (10.2), Fubini and measurability.**
- By Lemma 2.1(c), for a.e. $\theta$, $f(\cdot,\theta)=\sum_ka_ke(k\theta)\xi_k$ in $L^2(\Omega)$. So $f(\cdot,\theta)-b=\Psi x(\theta)$ on $\Omega_1$, and $\int_{\Omega_1}|f(\cdot,\theta)-b|^2=\langle\widetilde Sx(\theta),x(\theta)\rangle$.
- $|f-b|^2\mathbf 1_E\in L^1(Q)$, and Tonelli gives $\int_E|f-b|^2\,d\mu=\int_G\int_{\Omega_1}|f-b|^2\,d\mathcal P\,d\theta$.
- The right side of (10.2) is continuous in $\theta$, and $F$ is continuous.

**Sandwich (10.3).**
- $P=\mathbf 1_{[p/2,2]}(\widetilde S)$ commutes with $\widetilde S$, so $\langle\widetilde Sx,x\rangle=\langle\widetilde SPx,Px\rangle+\langle\widetilde S(I-P)x,(I-P)x\rangle$.
- The first term lies in $[\frac p2F,2F]$.
- The second lies in $[0,\frac p2\|(I-P)x\|^2]\subset[0,\frac p2(1+\kappa^2)]$, since $\|x\|^2=1+\kappa^2$.
- Hence $\frac p2F\le\langle\widetilde Sx,x\rangle\le\frac p2(1+\kappa^2)+2F$.

**Averaging over $\mathbb T$.**
- By Lemma 2.1(a), $\|f(\omega,\cdot)\|_{L^2(\mathbb T)}=1$ for a.e. $\omega$. So $\|f(\omega,\cdot)-b(\omega)\|_{L^2(\mathbb T)}\ge1-\kappa$.
- Tonelli then gives $\int_0^1\langle\widetilde Sx,x\rangle\,d\theta\ge p(1-\kappa)^2$.
- With the right half of (10.3): $\int_0^1F\ge\frac p2\bigl((1-\kappa)^2-\frac{1+\kappa^2}2\bigr)=\frac p2(0.9025-0.50125)=0.200625\,p\ge\frac p5$. The exact value is $\frac{321}{800}\cdot\frac p2$.

**Turán step with exponent $2(d+1)+1$.**
- Apply Lemma 10.1 with index set $\mathbb Z\sqcup\{*\}$, $\alpha=((a_k),\kappa)\in\ell^2$, $\lambda_k=k$, $\lambda_*=0$.
- The repeated frequency $0$ is allowed: the lemma takes arbitrary real frequencies, and repeated ones merge in $p_S$.
- Take $V=\widetilde V$ with $d'=\dim\widetilde V\le d+1$. Then $\int_GF\ge(g/A)^{2d'+1}\int_0^1F\ge(g/A)^{2d+3}\int_0^1F$.
- Combining: $\int_E|f-b|^2=\int_G\langle\widetilde Sx,x\rangle\ge\frac p2\int_GF\ge\frac p2\cdot\frac p5(g/A)^{2d+3}$, which is the theorem.

**Constants.** Let $\ell_p=\log\frac6p\ge\log6$ and $\ell_g=\log\frac{2A}g\ge\log4>1$.
1. $\log10+2\log\frac1p<2\ell_p\le2\ell_p\ell_g$, because $2\log6-\log10=1.281>0$.
2. $(2d+3)\log\frac Ag\le(2c_0^{-1}\ell_p+3)\ell_g\le(2c_0^{-1}+1.68)\ell_p\ell_g$, because $1.68\log6=3.0102\ge3$.
3. Since $2+1.68\le4$, this gives $C_{11}=2c_0^{-1}+4$.
4. With $\Lambda=\log\frac2{pg}\ge\log2$: $\ell_p\le\log3+\Lambda\le\log_26\cdot\Lambda$, which is equivalent to $\Lambda\ge\log3/\log_23=\log2$.
5. Similarly $\ell_g\le\log A+\Lambda\le\log_2(2A)\Lambda$. This gives $C_{12}$.

### 1.5 Sharpness within product sets, against NNS §4

**The source.** In `data/src/P090/section_Two-examples_v1_1.tex`:
- $E_N=X_N\times T_N$, with $X_N$ the event that all $2N+1$ signs equal $+1$; this is a product set.
- Line 16 has $|g_N|\le e^{-cN^2}$ for $|\theta|\le e^{-CN}$.
- Line 26 prints $T_N=[-e^{CN},e^{CN}]$. This is a misprint, and the paper's parenthetical note about it is accurate.

**The paper's restatement.**
- It reindexes $\xi_n\to\xi_{2n}$ and says so.
- It writes $e^{-2cN^2}$, the square of the bound on $|g_N|$. This is a sharpening: NNS's $e^{-cN^2}$ is weaker but also true.
- It writes $\mu(E_N)\ge e^{-C'N}$. This corrects NNS's "$\ge e^{-CN}$", which does not follow from $2^{-(2N+1)}e^{-CN}$.
- So "the power 2 cannot be lowered within product sets" (§1.2, §1.5, abstract) is right.

**Remark 10.8(a).**
- $\|f_N\|^2=\binom{4N}{2N}16^{-N}\ge(2\sqrt{2N})^{-1}$, and $\mu(E)=2^{-2N}\varepsilon$.
- The ratio is $\ge\frac{2^{2N}}{2\sqrt{2N}\varepsilon}(2\pi\varepsilon)^{-4N}\ge(2\pi\varepsilon)^{-4N}\ge\varepsilon^{-2N}$, using $4\pi^2\varepsilon\le1$.
- Also $\frac14\log\frac6p\log\frac{2A}g\le\frac14\cdot3.88N\cdot2\log\frac1\varepsilon<2N\log\frac1\varepsilon$, using $\log12+2\log2=3.871$ and $\varepsilon\le1/A$.
- So the bilinear form is sharp up to $C_{11}$, with $p$ and $g$ independent.

**Remark 10.8(b).**
- $\int_E|f_N|^2\le p\,\pi^{4N}g^{4N+1}/(4N+1)\le2\sqrt{2N}\pi^{4N}pg^{4N+1}\|f_N\|^2$, and $2d_{X_N}+1=4N+1$.
- With $b=0$, the averaging gives $\int F\ge\frac p2$ (since $\|S_{\Omega_1}\|\le1$).

**Remark 10.8(c) and (d).**
- (c): on $A_d$, $\sum_kc_k\xi_k=0$ for $c\in\operatorname{span}\{e_{2j}-e_{2j+1}\}$.
- (d): the curve $e(k\theta)e_k$ lies in $\mathbb Ce_k=\mathbb Ch$, while $\int_E|f-b|^2\ge(\frac{39}{40})^2pg$.

### 1.6 Corollaries 10.4–10.6 and Remark 10.7

**Cor 10.4.** Some $i$ has $\mu(\Omega_i\times G_i)\ge\mu(E)/K$.

**Cor 10.5(a).**
- Pigeonhole gives $g=\max_\epsilon m(G_\epsilon)\ge\mu(E)$; also $2d_X+3\le2s+3$, including $s=0$.
- For $C_{13}=\log_210+3\log_2A$, the difference $C_{13}(s+1)-[\log_210+2s+(2s+3)\log_2A]=s(\log_210-2)+s\log_2A$ is $\ge0$.
- $\log\frac A{\mu}=\log\frac A2+\Lambda\le\log_2A\cdot\Lambda$.

**Cor 10.5(b) (†).** $\phi$ is constant on atoms, and $\mathcal P(\Omega_1\cap X_\epsilon)\ge2^{-s}p$ for some $\epsilon$.

**Cor 10.6.**
- (a): Lemma 2.8(b) with $\eta=\delta\le\mu(R)\le1$, and $2\delta\|b\|_\infty^2=\delta/200$.
- (b), the numbers:
  - $v\ge20\log^22=9.609>9.6$;
  - $1+\log4=2.386\le2.39$;
  - $9(2.39+19.2)e^{-9.6}=0.0132<\frac12$;
  - $v\mapsto(2.39+2v)e^{-v}$ is decreasing, and $t(1+\log\frac4t)$ is increasing on $(0,4]$;
  - $\log\frac2{\mu(R)}\le A'\Lambda$ for $A'\ge1$;
  - finally, $2\le\exp(\Lambda^2/\log2)$.

**Remark 10.7(a).** The bound is $10\cdot4^s(A/g)^{2s+1}$.

### 1.7 Section 11

**Proposition 11.3 (†).**
- (a): $(\log2+L^{\kappa/2})^2\le4L^\kappa$ and $(L+L^{\kappa/2})^2\le4L^\kappa$ for $L\ge1$, $\kappa>2$.
- (b): $C_{13}(L^{\kappa-1}+1)L\le2C_{13}L^\kappa$.
- (c): each alternative bound (Lemma 5.4, Remark 9.4, Cor 9.2) is $O_A(L_j^2)$, and the order of quantifiers is stated correctly (fix M1).
- (d): $2\log\frac{20}{19}=0.1026\le0.11$. Closeness to $W_{E_j}$ is claimed only for $b_j=0$ (fix M2), which matches Remark 6.2.

**The twisted discussion.** "Twist on $\gtrsim L^2$ signs" follows from Cor 10.5(b), whose bound is $\exp(O(sL+L^2))$.

**Lemma 11.5 (†).**
- $N\ge2$ if and only if $\tau\le1/(16n^5)$.
- The per-section argument is correct:
  - runs of white intervals contribute $\le\frac s{M\tau}m(W)$;
  - for black intervals, the incoming part from a white predecessor was already counted, and otherwise is $\le m(G\cap J_{i-1})$;
  - so the total is $\le2m(G\cap B)$.
- Strictness is handled, including $\mu(W)=0$, and $3n^4\tau\le\frac3{16n}<\frac12$.
- Case (C): $\frac{3n^4}{8n^5}+\frac1{8n}=\frac1{2n}$.
- Case (S): $2x^2\le\frac x{16n}$ by (8.1), and $\frac1{4n}+\frac1{16n}<\frac1{2n}$.
- The "$20n\log n$ versus $6n\log n$" accounting is labelled heuristic.

**Proposition 11.6 (†).**
- *Recursion (11.2).*
  - Monotonicity of $\psi_i$, $a_i$, $K_S$ and $D$.
  - The product-subset case: $\log\frac2{\mu(R)}\le A'\log\frac2y\le A'L(x)$, then Theorem 1.6 with $C_{A'}=C_{12}A'^2$.
  - The case-(C) term $K_CD(\psi)$ does not remain (fix M5).
- *$(\mathrm{DI}_3)$.*
  - $n(x)\le n(x^\#/2)$ for $x>x^\#/q$, since $q\le2$.
  - $\frac{g_i}2\le\log(1+g_i)\le g_i\le0.016L$, and $3(0.984)^2=2.905\ge2.9$.
  - $2.9C_6'L^2\frac{c\log L}{4BL}\ge C''L\log L$ if and only if $C_6'\ge\frac{4BC''}{2.9c}$.
  - $L-\log2\ge0.87L$ for $L\ge2e$, and $3\log2\cdot0.87^2=1.574\ge1.3$.
- *Doubling.*
  - $\Phi(x)-\Phi(\psi_i(x))=K_\nu\log(1+g_i)\ge K_\nu\frac{g_i}2\ge a_i(x)$, using $n(x)\le2BL(x)$, $\log n\ge\log L$ and $L_\nu\ge L(x)$.
  - The overshoot $\psi_i(x)\ge2\nu$ is absorbed by $a_{\max}$.
  - $D(\min\{2\nu,\frac9{10}\})\le D(\min\{(1+c)\nu,\frac9{10}\})$ for $c\le1$, so this does answer Problem 7.4.

**Problems.**
- 11.1 ($\kappa^*\in[2,3]$, $(\mathrm{DI}_3)$, $\kappa^*<3$): stated correctly, and the discussion after it is consistent with Heuristic 8.8.
- 11.2: the statement about $W_E$ concerns $(\mathrm{DI}_\kappa)$, which has $b=0$, so it is consistent with Prop 11.3(d).
- 11.7 (DL′): restates the hypothesis of Prop 11.6 exactly (case (C), no product subset of measure $\ge x^{A'}$, the two alternatives).
- The paragraph after Problem 11.7 is accurate on Remark 8.7 and Lemma 4.3, except for the sentence in R1.

## 2. Consistency

**Numbering.** The compiled `main.aux` gives the following, which matches the numbering map in `STATUS.md`:
- Theorem 1.6, §1.6 Verification;
- Lemmas 10.1–10.3, Corollaries 10.4–10.6, Remarks 10.7–10.8, equations (10.1)–(10.3);
- Problems 11.1–11.2, Proposition 11.3, Problem 11.4, Lemma 11.5 with (11.1), Proposition 11.6 with (11.2), Problems 11.7–11.8.

Numbering through §9 is unchanged from version 2.

**Cross-references.**
- Every `\ref`/`\eqref` target is defined, and the log has no undefined references.
- The constants $C_{11}$, $C_{12}$, $C_{13}$ are new; they do not clash with $C_1$–$C_{10}$ and are used consistently in §10 and §11.

**Notation clashes.** All are local and harmless; see O4 and O5.
- $\kappa=\frac1{20}$ in the proof of Theorem 1.6 versus the exponent $\kappa$.
- In Proposition 11.3, $A$ is a free exponent in (c) but the Turán constant in the proof of (d).
- $F$ is the distance function in §10 and the potential in §8 and §11, in separate sections.

**Abstract and introduction versus the theorems.** These claims match the theorems:
- power 2 for $\Omega_1\times G$ with an arbitrary event and measurable $G$, with random constants;
- sharpness in both classes (Remark 9.3(b), §1.5, Remark 10.8);
- exponent $2d+1$ independent of the number of frequencies;
- the extensions in Corollaries 10.4–10.6;
- the description of a counterexample in Prop 11.3;
- the reduction in Prop 11.6.

The exception is the slowness claim (R2; O1 for §1.2). Minor wording issues are O2 and O3.

**† labels.** There are eight marked items:
- Example 7.2, Remark 8.9, Remark 9.3(c);
- Cor 10.5(b), Remark 10.8;
- Prop 11.3, Lemma 11.5, Prop 11.6.

These agree with §1.6, with the flagged-items list and table in `STATUS.md`, and with the third-pass verdict in `AUDIT.md`:
- verified by both passes: Thm C, Lemmas C1 and C2, Cor C′/C3(a)/C4, and the sharpness;
- hostile audit only, with fixes: C5, C6, C7, and the twisted part of C3;
- blind reconstruction only: Remark 10.8.

Lemma 10.3 was verified by both passes but is not named in §1.6 (O6). It is unmarked, which is correct.

## 3. Scripts

**Reruns of the cited scripts.** Each was run single-threaded with `nice -n 10 timeout 600`, from a copy in `/tmp`, so the committed outputs were not overwritten.
- `code/check_v3.py` (md5 `743df9d6…`): output byte-identical to `code/check_v3.txt` (md5 `856fd32f…`). There are 20 checks, ALL PASS. I read the script; each check tests what its label says.
- `code/check_v2.py` and `code/check_constants.py`, cited in `STATUS.md` for earlier versions: outputs byte-identical to the committed `.txt` files, ALL PASS.
- The three runs took about 12 s in total. `main.tex` itself cites no script.

**My independent checks** (`code_audit2_v3/`, outputs in the matching `.txt` files, all PASS):

`thm16_model.py`: an end-to-end finite model of Theorem 1.6.
- 400 instances: $n\le5$ signs; events that are random, atoms, or correlated; $G$ a union of $\le3$ arcs with closed-form Gram matrices.
- $(f,b)$ is optimized adversarially by exact alternating minimization (the optimal clipped $b$, and a trust-region step in $a$), with 6 restarts per instance.
- The A-free form of the theorem holds in every case with a margin of at least 18.5: $\min_{f,b}\int_E|f-b|^2/\|f\|^2\ge\frac{p^2}{10}\tau_{d+2}(G)$, where $\tau_m(G)$ is the exact best $L^2$-Turán constant for $m$ integer frequencies on $G$. This is what the proof gives before Theorem 2.6.
- At the optimizers: $\dim\widetilde V\le d+1$, (10.2), (10.3) and $\int_0^1F\ge p/5$ all hold, and the closed-form objective agrees with quadrature.

`lemma101_curve.py`:
- (10.1) via Gram determinants;
- the decomposition $F=\sum_S|p_S|^2$ and the A-free inequality for 60 curves with real, partly repeated frequencies;
- the cofactor form of $p_S$, so order $\le d+1$;
- the sharpness slopes.

`scale_reduction.py`:
- **(11.1) exhaustively.** Every subset of $\mathbb Z/12$ and $\mathbb Z/16$, every partition into equal intervals, every threshold and every shift $0\le s\le M\tau$: 25.4 million cases, no violation, with equality attained.
- **Worst-case simulation of the recursion (11.2).** This is the maximal solution, with conservative grid rounding, where each $x$ takes the worse of the two alternatives, for three parameter sets. It gives $\log D\le\Lambda_*+C_6'L^3$ with max ratio 0.246, and the doubling bound of the proof with max ratio 0.302.
- **Control run.** With the old case-(C) term $K_CD(\psi)$, where $\log K_C=C_5L\log L$ and the gain is $\frac1{4n}$, the $L^3$ bound fails (ratio 4.0). So the test does detect the problem that fix M5 removed.

## 4. Author line, acknowledgment, names

- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 47) and `pdfauthor={Curated by Paata Ivanisvili}` (line 7). `pdfinfo` on both the committed and the fresh PDF gives Author "Curated by Paata Ivanisvili", with empty Creator and Producer. The rendered title page shows the line uncapitalized.
- Acknowledgments (line 1407): the required sentence, verbatim, and nothing else.
- No `\address`, `\email`, `\thanks` or `@` appears anywhere.
- A case-insensitive scan for technology-company, lab and product names finds only the required acknowledgment sentence.
- Publishers in the bibliography are ordinary bibliographic data, unchanged from version 2.

## 5. Fresh build

- **Inputs.** Built in `/tmp/audit2_v3_build` from `git show 6e944e7e:paper/rademacher-exponent/main.tex` (md5 `53fa36d7…`), with pdfTeX 1.40.25 (TeX Live 2023).
- **Passes.** Four `pdflatex` passes, all exit 0. Three suffice: pass 3 reports nothing to rerun.
- **Log.** The final log has no LaTeX or package warnings, no overfull or underfull boxes, no undefined references and no duplicate destinations.
- **Output.** 33 pages, US letter, 702 971 bytes, the same size as the committed `main.pdf`. The md5 differs; the PDF embeds its creation date. I did not diff or regex-process the PDFs.

## 6. Optional suggestions

- **O1 (§1.2, line 155).** For consistency with R2, change "and so are the Cantor-type sets on which the spreading scheme is slow (Heuristics~\ref{heur:cantor} and~\ref{heur:cantor2})." to "and so are the Cantor-type sets on which, heuristically, the spreading scheme is slow (Heuristics~\ref{heur:cantor} and~\ref{heur:cantor2})."
- **O2 (§1.5, line 187).** "for $b=0$ and events on which finitely many signs are fixed it reduces to Remark~\ref{rem:atom}." is loose. For atoms, Theorem 1.6 gives $10\cdot4^s(A/g)^{2s+1}$, not the $2^s(A/g)^{2s+1}$ of Remark 8.9. Suggested replacement: "for events on which finitely many signs are fixed it gives the exponent of Remark~\ref{rem:atom}, also with random constants (Remark~\ref{rem:productcantor}(a))."
- **O3 (§1.4, line 182).** Change "and its shift scale is smaller than every power of $\mu(E)$." to "and, for every fixed $A$, its shift scale is eventually smaller than $\mu(E)^A$.", to match the quantifier remark after Proposition 11.3.
- **O4 (proof of Theorem 1.6, lines 1167–1185).** The constant $\kappa=\frac1{20}$ reuses the letter of the exponent $\kappa$, which line 1129 uses in that sense two paragraphs earlier. Consider another letter in the proof, for example $\varepsilon_0$.
- **O5 (Proposition 11.3(c) and its proof).** The free exponent $A$ clashes with the Turán constant $A$ used in (d) of the same proposition. Consider $A_1$. The convention is inherited from Cor 9.2 and Remark 9.4.
- **O6 (§1.6, line 192).** Change "Lemmas~\ref{lem:curve} and~\ref{lem:events}" to "Lemmas~\ref{lem:curve}, \ref{lem:events} and~\ref{lem:atoms}", since Lemma 10.3 was checked by both passes (`STATUS.md` table).

## 7. Files

All scratch code is in `code_audit2_v3/`:
- `thm16_model.py` and `.txt`
- `lemma101_curve.py` and `.txt`
- `scale_reduction.py` and `.txt`

Build products and script reruns are in `/tmp` only. No other repository file was changed, and no git command that writes was run.

## Confirmation round (version 3, revision 1)

### Verdict: **PASS**

R1 and R2 are applied exactly. The five optional changes are correct. Nothing else in `main.tex` changed. The rebuild is clean, at 33 pages.

**What I checked:**
- Commit e3d120b6. Its `main.tex` has md5 `eb4fa1eba1f073af2aa15141cd09a808`, the same as the working tree.
- The working-tree `main.pdf` (uncommitted) has md5 `ac73095a4777d71090450d6a1f3481b6` and 33 pages.

### Diff

`git diff 6e944e7e e3d120b6 -- paper/rademacher-exponent/main.tex` changes 7 lines in 6 hunks. Both versions have 1450 lines. I verified the diff mechanically:
- I started from the 6e944e7e file.
- I applied my R1 and R2 texts, taken verbatim from the code blocks under "Required fixes" above.
- I then applied the five optional insertions listed below.
- The result is byte-identical to the e3d120b6 file.

So no other change was made. The section "Version 3, revision 1" of `REVISIONS.md` describes exactly these changes.

### Item by item

1. **R1 (line 1400):** applied exactly. My replacement text appears verbatim, and the old sentence is gone.
2. **R2 (line 57, abstract):** applied exactly.
3. **Optional, line 155 (§1.2):** ", heuristically," is inserted with the same wording as R2. This is also my O1. Correct.
4. **Optional, line 158 (Theorem 1.6):** "(namely $d=d_{\Omega_1}$, defined in Section~\ref{sec:product})". Correct:
   - $d_{\Omega_1}=\dim W_{\Omega_1}$ is defined in §10, at line 1137, before Lemma 10.2.
   - The proof of Theorem 1.6 takes exactly this $d$, and Lemma 10.2(b) gives the stated bound.
   - The pointer also justifies the use of $d_{X_\epsilon}$ in the proof of Corollary 10.5(a) and of $d_{\Omega_1}$ in Corollary 10.6.
5. **Optional, line 187 (§1.5):** "reduces to Remark~\ref{rem:atom} up to the constant factor". No error:
   - For an atom of $s$ signs, Theorem 1.6 gives the prefactor $10\cdot4^s$ and Remark 8.9 gives $2^s$, both in front of the same power $(A/m(G))^{2s+1}$ (Remark 10.7(a)).
   - So the statement is true when "the constant factor" is read as this prefactor, which does not depend on $f$ or $G$ but does depend on $s$.
   - Optional, not required: append "($10\cdot4^s$ in place of $2^s$)".
6. **Optional, line 195 (Organization):** the new roadmap sentence matches §11. Proposition 11.3 is the shape of a counterexample, and Proposition 11.6 is the reduction of Problem 7.4. Correct.
7. **Optional, line 1316 (proof of Proposition 11.3(d)):** "where $A\ge2$ is the constant of Theorem~\ref{thm:turanL2}". Correct:
   - This is the constant in Proposition 6.1, whose statement says exactly this.
   - The inequality $\log\frac A{\mu_j}\le\log_2A\cdot L_j$ holds for $L_j\ge\log2$.
   - The change also removes, within part (d), the clash with the free $A$ of part (c) that I noted as O5.

### Rebuild

- **Input.** A scratch copy in `/tmp/a2_rev1/build`, from `git show e3d120b6:paper/rademacher-exponent/main.tex` (md5 `eb4fa1eb…`).
- **Passes.** Four `pdflatex` passes, all exit 0. Passes 3 and 4 request no rerun.
- **Log.** The final log has no LaTeX or package warnings, no overfull or underfull boxes and no undefined references.
- **Output.**
  - 33 pages, US letter, 703 722 bytes, the same size as the working-tree `main.pdf`.
  - `pdfinfo` gives Author "Curated by Paata Ivanisvili" and empty Creator and Producer, for both my build and the working-tree PDF; the latter also has 33 pages.
- **Numbering and front matter.**
  - All 99 labels keep their numbers relative to 6e944e7e. The only page change is that Problem 11.4 moves from p. 30 to p. 31.
  - The author line, the `pdfauthor` field and the acknowledgment are unchanged.
- I did not diff or regex-process any PDF.

There are no required fixes. I made no git writes; the only file I changed in this round is this one.
