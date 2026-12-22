Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (target `cube-poincare-even-exponents`, problems N205 and N207)

Audit: Monday 21 December 2026, 15:30–16:00 PT. Auditor's programs and sheet texts: `code_audit_A/`.

**Versions.** The file changed four times during the audit. md5 at launch: `48697c6f9676a4da7ed56f1bd5434960`. Then `14042360b7ec3c20276f2f915bec00ba`, `d454de4fa3e28f75cdd8b411e741c24d`, `b6d297602af714a2d75771b295c9af01`, and `24eec969e5d74282b94c948dc6629f87` (15:50 PT). **This audit is of the last version.** I compared all versions line by line (the launch version was rebuilt from the second one, and its md5 agrees). In content only the header, the ledger lines on the certificate scheme and §7 changed. Lemma 3.4, §4 Step 3, Remark 5.2 and §8 had small wording changes. No statement or proof step of Theorems 1 and 2 changed.

## 1. Verdict

**I found no error in the two theorems.** Theorem 1 is complete and does not use (Q). Theorem 2 is a correct implication from (Q).

| claim | verdict |
|---|---|
| Lemma 3.1, certificates $q=6$, $q=8$ | **VALID**. Own exact program: the identity by two methods, positive definiteness by three |
| Proposition 3.2 (dual inequality, $q=6,8$), Lemma 3.3 ($q=2$) | **VALID** |
| Lemma 3.4 (interpolation), Proposition 3.5 ($2\le q\le8$) | **VALID** |
| **Theorem 1** (Gauss space, all $N$, $\frac87\le p\le2$, constant $1$) | **VALID WITH FIXES** (F1: the exact form of Ehrhard's theorem; F2: "real-valued"). No fix changes the mathematics |
| Proposition 5.1 ($q\ge4$ on the cube) | **VALID**, given (Q) |
| **Theorem 2** (cube, constant $(\pi/2)^{4-3p}$, $1<p\le\frac43$) | **VALID**, given (Q) |
| Comparison with the known bounds; T2' (conditional on arXiv:2611.09620); Remark 5.2 | **VALID** |
| §6 (consequences for the sheets) | **VALID WITH FIXES** (F3: say where (Q) is used) |
| §7 (certificate scheme at $q=6$) | numerical evidence, labelled as such. It proves nothing and does not enter the sheets (F4: title and heading) |
| Novelty | **NEW AS FAR AS WE CAN TELL**, both theorems (F5: four citations are missing) |

## 2. Fixes (exact text)

**F1 (§4, Step 3).** The cited statement for $W^{1,p}(\gamma_N)$ is correct, but Ehrhard states it for Lipschitz functions, and `main.tex` only sketches the extension. The extension is not needed. Replace Step 3 by
> *Step 3: $N\ge1$.* As in Step 2, $C_c^\infty(\mathbb R^N)$ is dense in $W^{1,p}(\gamma_N)$ and the three terms are continuous in its norm. So let $\varphi\in C_c^\infty(\mathbb R^N)$; it is Lipschitz. Let $\varphi^\sharp$ be the nondecreasing function on $\mathbb R$ whose law under $\gamma$ is the law of $\varphi$ under $\gamma_N$. By A. Ehrhard (Ann. Sci. École Norm. Sup. (4) 17 (1984), 317–332), $\varphi^\sharp$ is Lipschitz (Théorème 1.8), and $\int F(|(\varphi^\sharp)'|)d\gamma\le\int F(|\nabla\varphi|)d\gamma_N$ for every convex nondecreasing $F$ on $[0,\infty)$ (Théorème 3.1 with $B=\mathbb R$; real Lipschitz functions, no sign condition). Take $F(t)=t^p$ and apply Step 2 to $\varphi^\sharp$. $\square$

**F2 (statement of Theorem 1, and §2).** Write "all real-valued $\varphi\in W^{1,p}(\gamma_N)$". The rearrangement needs real values.

**F3 (header, item 1, and §6, second bullet).** The Gaussian inequality for $\frac43\le p<2$ in `cube-poincare-duality` and the values $c_p=T_p=1$ for $p\ge\frac43$ both rest on (Q). Theorem 1 does not. Replace "It was known before for $p\in[\frac43,2]$ (`targets/cube-poincare-duality`, audited)" by
> For $p\in[\frac43,2]$ it was derived in `targets/cube-poincare-duality` from the quartic inequality (Q); the proof here does not use (Q)

and "$c_p=T_p=1$ is known for $p\ge\frac43$" by "$c_p=T_p=1$ for $p\ge\frac43$, given (Q)".

**F4 (title and heading of §7).** §7 now reports that the scheme works in the central limit regime with $30$ features and fails on the cube for one choice of features and flows. That is not an explanation "why the $q=4$ certificate does not repeat". In the title replace "and why the $q=4$ certificate does not repeat at $q=6$" by "and numerical experiments with the $q=4$ certificate scheme at $q=6$". In the heading of §7 replace "Obstruction: the $q=4$ scheme at $q=6$ [numerical]" by "The $q=4$ scheme at $q=6$ [numerical]".

**F5 (§8).** Add
> - P. Ivanisvili, F. Nazarov, A. Volberg (arXiv:1706.01930, Corollary 3.5): for all real $f$ and $1<p<2$ the inequality of Theorem 1 with the constant $s_{p'}^{-p}>1$. This is the best published bound of this form for sign-changing functions that we found.
> - A. Ehrhard (Ann. Sci. ENS 17 (1984), Théorème 3.1): the rearrangement inequality used in §4.
> - R. Koirala (arXiv:2605.21193, §7) defines the sharp one-variable constant $\Lambda_p=\sup\|g-\int g\,d\gamma\|_p/\|g'\|_p$ and gives its value for $p=1,2$ only. Theorem 1 gives $\Lambda_p\le1$ for $\frac87\le p\le2$.
> - X. Li, K. Wang (arXiv:1910.02295, Theorem 1.4; arXiv:1911.04596, (4.6) and Proposition 4.2) bound the first nonzero eigenvalue of weighted $p$-Laplacians from below by that of the one-variable Gaussian model. For $1<p<2$ I found no value or explicit bound of the latter there. Theorem 1 shows that it is at least $1$ for $\frac87\le p\le2$.

**F6 (§11).** Use `code_audit_A/n205_text.tex` and `code_audit_A/n207_text.tex` instead of the proposed texts. The proposed item (viii) of N205 rests on (Q); it is dropped there and stands, as a conditional statement, on N207 only.

## 3. What I checked by hand

**The sign conventions of Lemma 3.1.** From $b=e^{x^2/2}\int_x^\infty(g-m)e^{-y^2/2}dy$ one gets $b'=xb-(g-m)$, which is (2.1). With $S=s(x,b(x),m)\rho$, $S'=(\partial_xs+b'\partial_bs-xs)\rho$. Subtracting $0=\int S'$ from $\int(g^q-b^q-m^q)d\gamma$ and inserting $b'=m+xb-g$ gives exactly $\int P\,d\gamma$ with the printed $P$. So the signs of $\partial_xs$ and $xs$ are right.

**No hidden sign or division by zero.** $s$ has the denominator $1+x^2\ge1$, so $s$ and $P$ are smooth on $\mathbb R^4$. The multiplier $b^4(1+x^2)^2=(b^2+z^2)^2$ is non-negative and vanishes only for $b=0$. For $b\ne0$ the identity gives $P\ge0$; for $b=0$ use continuity. The two sides are forms of degree $q+4$ in $(g,m,z,b)$, and $z=xb$ is a legitimate substitution, because each entry of $v$ is a polynomial in $x$ after it.

**Proposition 3.2 for every bounded continuous $g$.** $b$ is bounded by $\sqrt{\pi/2}\,\|g-m\|_\infty$ and $C^1$, $|b'|$ grows at most linearly, and $m$ is a constant. So $S\in C^1$, $S\to0$, and $S'$ and all terms of $P$ have polynomial growth times $\rho$. $g$ need not be differentiable. For even $q$, $g^q=|g|^q$ etc.

**Lemma 3.3.** $\int x(b^2)'d\gamma=\int(x^2-1)b^2d\gamma$, so $\int(g-m)^2=\int(b^2+b'^2)$. Correct.

**Lemma 3.4 and the extra atom.** The minimiser $a_r$ is the inverse of an increasing bijection of $[0,\infty)$, so it is continuous with $a_r(0)=0$, and $\operatorname{sgn}(g)a_r(|g|)$ is continuous also at the zeros of $g$. So $g_0,g_1\in\mathcal G$. The pointwise bound $|h_0|^2+r|h_1|^{q_1}\ge\ell_r(|h|)$ uses only the triangle inequality. The scaling $\ell_r(t)=t^2\ell_{rt^{q_1-2}}(1)$ gives the exponent $2+(q_1-2)\theta$ and the constant $1$. The atom $*$ is one more point of $Y$ with mass $1$; $R$ is linear because $g\mapsto\int g$ and $g\mapsto Bg$ are. The end points are Lemma 3.3 and Proposition 3.2 for $q=8$. The certificate for $q=6$ is not needed.

**§4, Steps 1 and 2.** $\psi=|\varphi|^{p-2}\varphi$ is continuous because $p>1$; $|\psi|^q=|\varphi|^p=\varphi\psi$. The boundary term $\varphi b\rho$ vanishes. Hölder on $\mathbb R\sqcup\{*\}$ and the division by $(\int|\varphi|^p)^{1-1/p}>0$ are correct. $p=\frac87$ corresponds to $q=8$. Density of $C_c^\infty$ in $W^{1,p}(\gamma)$ and continuity of the three terms are standard.

**Step 3 (Ehrhard), for $p<2$ and sign-changing $\varphi$.** I opened the 1984 paper. Théorème 3.1: $S$ a Gaussian symmetrisation, $F$ "une fonction convexe croissante sur $\mathbb R_+$", "pour toute fonction $f\in\mathrm{Lip}(\mathbb R^n,\mathbb R)$", $\int_{\{f\in B\}}F(\|\nabla f\|)\ge\int_{\{f^*\in B\}}F(\|\nabla f^*\|)$ for Borel $B$. So $F(t)=t^p$ is allowed for every $p\ge1$, and signs do not matter, because every superlevel set is replaced by a half-space of the same measure.
I also checked it independently. For Lipschitz $u$ let $P(t)$ be the Gaussian perimeter integral over $\{u=t\}$ and $\mu(t)=\gamma_N(u>t)$. By the coarea formula and $a^p\ge p\lambda^{p-1}a-(p-1)\lambda^p$ for $a,\lambda\ge0$, $\int|\nabla u|^p\ge p\int\lambda(t)^{p-1}P(t)dt-(p-1)\int\lambda(u)^p$ for every bounded Borel $\lambda\ge0$. The isoperimetric inequality gives $P(t)\ge I(\mu(t))$ for almost every $t$, with equality for $u^\sharp$. Choose $\lambda$ with $(u^\sharp)'=\lambda(u^\sharp)$ almost everywhere; this is possible because $u^\sharp$ is monotone and Lipschitz. The right side is then $\int|(u^\sharp)'|^pd\gamma$. For $p>1$ the inequality extends to $W^{1,p}$ by $L^p$ contraction of the rearrangement and weak lower semicontinuity, so the statement quoted from `main.tex` is also correct.

**(I) and Proposition 5.1.** $\mathbb E_\xi[(\xi_j-r)\chi_S(\xi)]$ is $(1-r^2)r^{|S|-1}$ for $j\in S$ and $0$ otherwise, which gives the formula for $D_jN_rg$; Bessel and $\int_0^1(1-r^2)^{-1/2}dr=\frac\pi2$ give (I). In the truncation, $|\mathbb Eg|\le|\mathbb Eg_0|+\lambda$ has the coefficient $1$ and $|Tg|\le|Tg_0|+C\lambda$ the coefficient $C$. The integral $\int_0^\infty(t-A\lambda)_+^4\lambda^{q-5}d\lambda=A^{-(q-4)}\beta t^q$ then gives the constant $1$ in front of $|\mathbb Eg|^q$ and $C^{-(q-4)}$ in front of $\mathbb E|Tg|^q$. So the bound holds for $c_p$, not only for $T_p$.

**Theorem 2.** $\kappa^{-q}=C^{-(q-4)}$ and $\kappa^p=C^{p-4(p-1)}=C^{4-3p}$. Correct for all $1<p\le\frac43$. $c_p\le T_p\le1$ by $f-\mathbb Ef$ and $f=x_1$.

**Comparison with the known bounds.** $4-3p<p$ for $p>1$; $s_4^2=3-\sqrt6$, $(3-\sqrt6)^{3/5}=0.69897$, $(2/\pi)^{2/5}=0.8347$, $s_6=0.6167<2/\pi$. Correct.

**Remark 5.2.** The difference is a sum over $q$-tuples that are not all empty, each with a non-negative coefficient. Correct. The dual inequality fails at $q=10$, because it would give $\kappa_{10/9}=1$, against item (iv) of N205.

**§7.** The implication "missing lemma $\Rightarrow F\ge0$" is correct: $(-\frac16\frac d{dt}+c_j)F_j(P_tg)\ge0$ and $F_j(P_tg)\to0$ give $F_j\ge0$. I reran `gaussian_limit_sdp.py`; it reproduces the stored values ($1.126$ for $18$ features, $0.973$ and $0.976$ for $30$). I did not rerun `cube_meanzero_sdp.py`, and its output file was not in the folder. Nothing in the theorems or in the sheet texts depends on §7.

**What the theorems answer.** N207 asks to "determine $c_p$ and $T_p$"; the source says that they "are unknown for $p\in[1,2)$" (arXiv:1706.01930, §3.5.1). Theorem 2 is a lower bound, not a value. N205 asks about $\kappa_p$ on the cube near $p=2$. Theorem 1 is about the Gaussian analogue and proves nothing about $\kappa_p$; it only shows that for $p\ge\frac87$ the central limit theorem gives no obstruction to $\kappa_p=1$. The report says so.

## 4. What I checked by computer (`code_audit_A/`, nothing imported from `code_A/`)

1. `certificate_check.py` (exact). *Identity:* (a) $P$ is evaluated from its literal definition, with dual numbers over $\mathbb Q$ for $\partial_bs$ and $\partial_xs$, at a unisolvent set of points ($455$ for $q=8$, $286$ for $q=6$) with $b=1$; this proves the identity, by the degree bound and homogeneity. (b) Expansion in $\mathbb Q[g,m,b,x]$ with a polynomial library. *Positive definiteness:* signs of the characteristic polynomial, leading minors of the reversed matrix, elimination with diagonal pivoting. All agree. In addition $G-2^{-7}I$ ($q=8$) is still positive definite. The files have the md5 values printed in the report, and the constructor's two scripts reproduce their output.
2. `extras_check.py`. $P\ge0$ at $20000$ random rational points in exact arithmetic. For six smooth $g$, $\int(g^q-b^q-m^q)d\gamma$ and $\int P\,d\gamma$ agree to about nine digits (six for $5\tanh(x/5)$, where the tails are cut).
3. `gauss_threshold.py`. Ascent for the dual ratio from $24$ starts, also not odd, for $1.05\le p\le\frac43$. All non-constant limits have the ratio of the odd critical function, up to the accuracy of the iteration. The smallest primal ratio $R_p$ is $0.98372$, $0.99438$, $1.00002$, $1.00431$, $1.02463$ at $p=1.10$, $1.11$, $1.1156$, $1.12$, $\frac87$. **The constant $1$ fails below $p_*=1.11558$ (numerically), and nothing contradicts it at $\frac87$.** `gauss_numerics.py` confirms this by minimising the primal ratio over all piecewise linear functions and by shooting for the Euler–Lagrange equation. `gauss_two_variables.py` minimises the ratio over a family of sign-changing functions of two Gaussian variables, without rearrangement: $0.9854$ at $p=1.10$, $1.0261$ at $\frac87$.
4. `failure_certificate.py` (**rigorous**, ball arithmetic). At $p=1.115$ an explicit odd piecewise linear $\varphi$ has $\int|\varphi'|^p\le0.99947\,(\int|\varphi|^p-|\int\varphi|^p)$.
5. `cube_numerics.py`. (2.1) and the formula for $D_jN_rg$ hold exactly for random integer data, $n\le4$. Proposition 5.1 holds in all tests (all functions for $n\le6$, functions of the weight for $n\le1000$); with the constant $1$ in place of $(2/\pi)^{q-4}$ the same search finds violations for $q\ge10.5$, so it can detect failures. Theorem 2: the largest ratio found is $1.054$ at $p=1.02$, against the bound $1.529$.

## 5. Novelty

- **Theorem 1:** NEW AS FAR AS WE CAN TELL for $\frac87\le p<2$ (near $p=2$, and on $[\frac43,2)$ given (Q), it was obtained earlier in this project). *Known:* $p=2$ (classical); $p=1$ with the sharp constant $\sqrt{\pi/2}>1$; $1<p<2$ with $s_{p'}^{-p}>1$ (Ivanisvili–Nazarov–Volberg, Corollary 3.5); $\varphi\ge0$ with an explicit constant (Ivanisvili–Volberg, Anal. PDE 10 (2017), Corollary 3). Bobkov–Volzone (Electron. J. Probab. 29 (2024), no. 45, p. 3): "the best constants $c_p$ are unknown except for $p=1,2$".
- **Proposition 3.5** (dual inequality in one variable): NEW AS FAR AS WE CAN TELL.
- **Theorem 2:** NEW AS FAR AS WE CAN TELL, conditional on (Q). The bound for $T_p$ was noted by the audit of `cube-poincare-duality`.
- *Searches (21 December 2026):* $19$ arXiv listing queries (Hamming or discrete cube, Gaussian measure, Gauss space, $p$-Laplacian, Ornstein–Uhlenbeck, rearrangement, each with Poincaré or sharp constants), the works citing Bobkov–Volzone ($4$) and the companion paper of the source ($8$), and $10$ web searches. Opened: arXiv:1706.01930, 1811.05584, 2311.03506, 1606.08500, 2605.21193, 1910.02295, 1911.04596, 2611.09620, 2008.07093 (§11) and Ehrhard 1984.
- *Credits the sheets must give:* Ehrhard; Ivanisvili–Nazarov–Volberg (Corollary 3.5); Ivanisvili–Volberg; Bobkov–Volzone; on N207 also Ivanisvili–Li–van Handel–Volberg (§§2–3: duality with $T$ and the bound $\frac\pi2$), Ben-Efraim–Lust-Piquard, Zhang–Yang, Marcinkiewicz. The texts contain them.

## 6. Sheet texts

- `code_audit_A/n205_text.tex`: status line, new item for Theorem 1 with a proof in brief, sentences to change, credits, three references. It does not use (Q).
- `code_audit_A/n207_text.tex`: status line and section "Our progress" with Theorem 2, conditional on (Q); a second form for the case that (Q) is verified and `n207_sheet.diff` of `cube-poincare-duality` has been applied.
- Both were compiled in copies of the sheets, as they stand and after the two patches of `cube-poincare-duality`: no error, no undefined reference, no overfull box. I looked at the changed pages.
- Apply them only after the blind reconstruction. The optional blocks at the end of both files contain my additions from §7 and need a second check.

## 7. Additions of the auditor (not part of the audited claims; each needs a second check)

**A1. The threshold in Gauss space.** *The set $\mathcal P$ of all $p\in(1,2]$ for which the inequality of Theorem 1 holds for all $N$ and $\varphi$ is an interval $[p_G,2]$, and $1.115<p_G<\frac87$.*
*Proof.* By §4, Step 3, $N=1$ suffices.
(i) Let $p\in\mathcal P$, $p<2$, $q=p/(p-1)$, $g\in\mathcal G$, $m=\int g$, $b=Bg$. Let $\varphi'=|b|^{q-2}b$ and $\int\varphi=|m|^{q-2}m$. Then $\varphi$ is $C^1$ and Lipschitz, and $A:=|m|^q+\int|b|^q=\int\varphi g\le\|\varphi\|_p\|g\|_q$, while $\|\varphi\|_p^p\le|\int\varphi|^p+\int|\varphi'|^p=A$. Hence $A\le\int|g|^q$: the dual inequality holds at $q$. By Lemma 3.4 it holds on $[2,q]$, and by §4 $[p,2]\subset\mathcal P$.
(ii) $\mathcal P$ is closed in $(1,2]$: for $\varphi\in C_c^\infty(\mathbb R)$ the three terms are continuous in $p$; then use density.
(iii) $1.115\notin\mathcal P$ by `failure_certificate.py`. So $p_G>1.115$, and the constant $1$ fails for every $p\in(1,1.115]$.
(iv) $p_G<\frac87$: $G-2^{-7}I$ is positive definite for $q=8$, and $v$ contains $z^jb^{6-j}$, $0\le j\le6$. So $P\ge2^{-7}b^8\,(1+x^2+\dots+x^{12})/(1+x^2)^2\ge\frac3{512}b^8$, because $4(1+y+y^2)-3(1+y)^2=(1-y)^2$. Hence $|m|^8+K\int|Bg|^8\le\int g^8$ with $K=1+\frac3{512}$. With $\|Bg\|_\infty\le C\|g\|_\infty$, $C=\sqrt{2\pi}$, the truncation argument of Proposition 5.1 gives $|m|^q+KC^{8-q}\int|Bg|^q\le\int|g|^q$ for $q\ge8$, and $KC^{8-q}\ge1$ for $q\le8+\log K/\log C$. $\square$

**A2. The constant $1$ is not sharp for $\frac87\le p<2$, and equality in Theorem 1 holds only for constants.** With $K$ as in A1 and $q=2+6\theta$, $0<\theta\le1$, the proof of Lemma 3.4 with $\ell_{rK}$ on $\mathbb R$ and $\ell_r$ at the atom gives $|m|^q+K^\theta\int|Bg|^q\le\int|g|^q$. So the right side of Theorem 1 can be multiplied by $K^{-\theta p/q}<1$.

**A3. Gauss space below $\frac87$.** For $1<p\le\frac87$: $\int|\varphi|^p-|\int\varphi|^p\le(\pi/2)^{(8-7p)/2}\int|\nabla\varphi|^p$. The proof is that of Theorem 2 with $q=8$ in place of $4$ and $\|Bg\|_\infty\le\sqrt{\pi/2}\,\|g\|_\infty$, which is dual to the sharp Gaussian inequality for $p=1$. As $p\downarrow1$ the constant tends to the sharp value $\sqrt{\pi/2}$.

**A4. An unconditional bound on the cube.** For $1<p\le2$: $\mathbb E|f|^p-|\mathbb Ef|^p\le(\pi/2)^{2-p}\,\mathbb E|\nabla f|^p$, so $c_p,T_p\ge(2/\pi)^{2-p}$. The proof is that of Theorem 2 with Parseval's inequality $|\mathbb Eg|^2+\mathbb E|Tg|^2\le\mathbb Eg^2$ in place of (Q): multiply $(\cdot)_+^2$ by $\lambda^{q-3}$. This is larger than $(2/\pi)^p$ for all $1<p<2$ and, numerically, larger than $s_{p'}^p$ for $p\le1.7$. **It is the fallback for N207 if (Q) should fail.** In general, if the dual inequality with the field $T$ holds at some $q_0\ge2$, the exponent is $q_0-(q_0-1)p$ for $1<p\le q_0/(q_0-1)$.

**A5. For the coordinator.** A1 answers part of Problem "prob:threshold" of `paper/poincare-cube-lp/main.tex` ("Is $p_G=p_*$?"): $p_G$ is a true threshold, and $1.115<p_G<\frac87$. The published version of that paper has only $p_G\le2-\delta_0$.
