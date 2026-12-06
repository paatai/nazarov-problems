# Audit of `paper/backward-uniqueness/main.tex` — Paper Auditor #2 (independent referee)

**Paper:** "Backward non-uniqueness for a degenerate evolution equation with a Lipschitz nonlinearity" (author: Paata Ivanisvili), 10 pages.
**Sources used:** `main.tex` and the compiled PDF; the Nazarov–Zumbrun TeX (`data/src/P134/main.tex`, which is arXiv:2203.14862v1, the only arXiv version); the published KRM version (AIMS page); Crossref; the arXiv API; Math. Scand.; the text of Miller's Bull. AMS note (via search); the abstract and zbMATH review of Del Santo–Prizzi (2005).
I did not read `AUDIT_paper_1.md` or anything under `/workspace/targets/`.

---

## VERDICT: **PASS WITH MINOR REVISIONS**

Every statement and proof is correct; I recomputed all constants symbolically and checked them numerically. The main theorem answers the Nazarov–Zumbrun question exactly as they posed it, and the quotation is verbatim. All 21 references exist and their bibliographic data are correct. The paper compiles cleanly, and the writing rules are met.

There are two required changes, both one-sentence precision fixes. Neither affects any theorem.

### Required changes

**R1. Abstract (line 35): align it with the hypothesis of Proposition 5.5.**
The abstract says: "We also show that no nonlinearity for which this function is a solution can be differentiable at the origin". Proposition 5.5, and the sentence in §1.4 (line 103, "No continuous map for which $x$ is a solution …"), assume that $\mathcal F$ is **continuous**. Step 0 uses continuity to get $\mathcal F(r_ne_n)=0$ and $\mathcal F(0)=0$.
Fix: write "no **continuous** nonlinearity for which this function is a solution …".
Alternative fix: keep the abstract and add one sentence to Proposition 5.5 or Remark 5.6 saying that continuity can be replaced by $\mathcal F(0)=0$, the paper's standing assumption. Here is why that works. If $\mathcal F(0)=0$ and $\mathcal F$ is differentiable at $0$, then $\|\Gamma(\Theta)-ME(\Theta)\|\le\beta(\varepsilon e^{-\Theta})$ holds for a.e. $\Theta$. The left side is continuous in $\Theta$ and the right side is monotone, so letting $\Theta_j\downarrow\Theta_0$ gives the inequality for every $\Theta$, in particular at the nodes. Steps 2 and 3 then go through unchanged.

**R2. Remark 5.7 (line 427): the gluing sentence is wrong as written.**
The text reads: "Gluing Kirszbraun–Valentine extensions of these tails by a partition of unity in $\|z\|$ subordinate to the annuli $r_{N+1}\le\|z\|\le r_N$".
- Adjacent closed annuli meet only along spheres, so no continuous partition of unity is subordinate to them. If $\chi_N\equiv1$ inside the $N$-th annulus, continuity forces $\chi_N+\chi_{N+1}=2$ on the common sphere.
- The sentence also does not say which tail extension is used on which annulus. That pairing is exactly what guarantees that $\mathcal F$ interpolates the data.

Fix, for example: "by a partition of unity $\psi_N(\|z\|)$ with $\psi_N$ supported in $r_{N+2}\le\|z\|\le r_N$ ($\psi_0\equiv1$ for $\|z\|\ge r_1$), the $N$-th function multiplying an extension of the $N$-th tail. At a trajectory point of the $M$-th epoch only the $(M-1)$-st and $M$-th extensions are active, and both interpolate the data there."

With this pairing the stated constants are consistent and conservative. The gluing cost is $O(k_M/L_M)=O(k_M^2)$, so $\mathrm{Lip}\,\mathcal F\approx 3k_0=9/N_0\le\gamma/8$, well below the claimed $\tfrac78\gamma$. For the log bound, $\max_M 3k_{M-1}\sqrt{\Theta_{M+1}}\approx5.8<17$; I checked this numerically for $\gamma\in\{1,0.5,0.1,0.01\}$. In addition, $k_n\le\gamma/24\le1/8$, so Lemma 3.1 applies epoch by epoch, and $\alpha_n\le(N_0/(n+N_0))^3$ holds. The remark is otherwise acceptable as an explicitly unproved remark ("We omit the details").

### Optional suggestions (not required)

- **O1.** Lemma 3.1(e), $|P(L/2)|\ge k$, is never used; `lem:P}(e)` is referenced nowhere. Delete it, or use it. It shows that $\|g\|\ge k\|x\|$ at the mid-epoch points, so every admissible $\mathcal G$ for this trajectory has $\mathrm{Lip}\ge k=\gamma_0/8$. That improves Remark 5.6's $k_n/2$ for the cosine profile, and it shows that $\tfrac38\gamma_0$ is within a factor of 3 of the best possible constant for this curve. Numerically, the true chord constant is about $1.5k$–$1.6k$.
- **O2.** §1.3, "if and only if" (line 84): the setting requires $\mathcal G(0)=0$. The equivalence holds as stated for curves that reach $0$; in that case $\mathcal G(0)=0$ is automatic, and this is the case used in Lemma 2.2. Say so in a few words.
- **O3.** The title of Miller [Mi1] ("… for certain ODE's in Hilbert space …") suggests that Miller already gives an abstract Hilbert-space ODE version. Consider stating how the reformulation in §1.4 ($x=K^{1/2}u$, $M=U^*PU$) relates to it. I could not access Mi1's text; the reformulation itself is correct (see §1.15 below).
- **O4.** Line 127: Kirszbraun's theorem is for Euclidean spaces $\mathbb R^n\to\mathbb R^m$. Saying "$H_1=H_2=\mathbb R^n$" is harmless but narrower than what he proved.
- **O5.** In §1.4 and Remark 5.3, the identity $\frac{d}{dt}\langle Ae,e\rangle=2\langle (Ae)',e\rangle$ for weak solutions could be credited to [NZ, Lemma 2.1].
- **O6.** Several symbols are overloaded: $P$ is the profile vector, Miller's coefficient $P(t,\zeta)$, and the projections $P_{\mathcal K},P_{\mathcal R}$; $T$ is the epoch constant and Miller's extinction time; $\Theta(\cdot)$, $\Theta_n$ and $\Theta_{1,2}$ all appear. The meaning is always clear locally, but some tidying would help.

---

## 1. Mathematical verification (line by line)

All identities below were re-derived by hand and checked with SymPy (`/tmp/audit2/sym.py`, all residuals simplify to 0). Numerical checks are in `/tmp/audit2/num.py` and `num2.py`.

**1.1 Parameters and operator (§3.1).**
- $k=\gamma_0/8\in(0,\tfrac18]$, $q\in[\tfrac78,1)$.
- $L=\pi^2/(4k)=2\pi^2/\gamma_0$. ✓
- $t'=T/k=\pi^2(1-k/2)/(4k^2)=\frac{16\pi^2}{\gamma_0^2}(1-\frac{\gamma_0}{16})$. ✓ (symbolic)
- $A=\mathrm{diag}(q^n)$ is bounded, self-adjoint, $\|A\|=1$, positive, injective, compact, and not boundedly invertible. Its spectrum is $\{q^n\}\cup\{0\}$. ✓

**1.2 Profile facts (3.3)–(3.5).**
- $\phi'=\frac{\pi^2}{4L}\sin\frac{\pi\ell}{L}=k\sin\frac{\pi\ell}{L}$. ✓
- $\phi(0)=0$, $\phi(L)=\pi/2$, $\phi(L/2)=\pi/4$, $\phi(L-\ell)=\pi/2-\phi(\ell)$. ✓
- $|\eta'|\le k\pi/L=4k^2/\pi$. ✓
- $\sigma'=\eta\cos2\phi$, $a=\cos^2\phi+q\sin^2\phi\in[q,1]$, $a'=-2k\sigma\eta$. ✓

**1.3 Lemma 3.1.**
- (a) ✓
- (b) $|W|\le k\sigma+\eta\le\frac32k$, so $|P|\le\frac{3k}{2q}\le\frac{12}{7}k$. ✓
- (c) The formula for $W'$ checks out symbolically. The term bounds $\frac32k^2$, $k^2$ and $\frac4\pi k^2<\frac43k^2$ give $|W'|\le\frac{23}{6}k^2$. Then $|P'|\le\frac87\cdot\frac{23}6k^2+\frac{64}{49}\cdot\frac32k^3\le(\frac{92}{21}+\frac{12}{49})k^2=\frac{680}{147}k^2\le\frac{85}{147}k$. ✓
- (d) $\frac{12}{7}+\frac{85}{147}=\frac{337}{147}\approx2.2925<3$. ✓
- (e) $|W|^2\ge\frac98k^2$. ✓ (unused; see O1)
- Numerically, for $k\in\{1/8,0.1,0.05,0.01,10^{-3}\}$: $\max|P|/k\in[1.500,1.550]$, $\max|P'|/k\le0.229$, $\max|P-P'|/k\le1.591$, $|P(L/2)|/k\approx1.50$–$1.53$. All are within the stated bounds, and the analytic $P'$ agrees with finite differences to $2.5\cdot10^{-6}$.

**1.4 Lemma 3.2 and the moving frame.**
- $E\in C^1$, $\dot E=\eta E_n^\perp$, and $\dot E=0$ at the nodes, so $E$ is $C^1$ across them. ✓
- $\langle AE,E\rangle=q^na\in[q^{n+1},q^n]$. ✓
- Key identity (3.8): both coefficients are verified symbolically. ✓
- Moving-frame components: $\langle\Gamma,E\rangle=-k\sigma\eta/a$ and $\langle\Gamma,E_n^\perp\rangle=(k\sigma+(1-k\cos^2\phi)\eta)/a$, together with $\langle AE,E_n^\perp\rangle=-q^nk\sigma$ and $\langle AE_n^\perp,E_n^\perp\rangle=q^n(1-k\cos^2\phi)$. ✓

**1.5 Lemma 3.3 (time change).**
- By the symmetry $\phi(L-\ell)=\pi/2-\phi(\ell)$, $\int_0^L\sin^2\phi=L/2$. So each epoch lasts $q^nT$, $\tau(nL)=T(1-q^n)/k\uparrow t'$, and $\tau$ is a $C^1$ bijection $[0,\infty)\to[0,t')$ with $C^1$ inverse. ✓
- Numerically, $\tau(nL)$ matches $T(1-q^n)/k$ to all printed digits.

**1.6 Lemma 4.1 (regularity of $x$ and $Ax$; extinction).**
- $\|x(t)\|=\varepsilon e^{-\Theta(t)}$, which is strictly decreasing on $[0,t']$. ✓
- On $[0,t')$, $x'$ follows from the chain rule. ✓
- At $t'$: $\|\dot E-E\|=(1+\eta^2)^{1/2}$ and $c_m=\frac{\varepsilon(1+k^2)^{1/2}}{q}(e^{-L}/q)^m$, with $e^{-L}\le e^{-2\pi^2}\approx2.7\cdot10^{-9}<\frac78\le q$, so $c_m\downarrow0$. The mean value inequality then gives left derivative $0$ at $t'$ and $x'(t)\to0$. So $x\in C^1([0,\infty))$. ✓
- $Ax\in C^1$ and $g=h(\Theta(t))$, by (3.8). ✓
- Independent check: the finite-difference residual satisfies $\|(Ax)'+x-g\|/\|x\|\le7\cdot10^{-7}$ along the computed trajectory.

**1.7 Proposition 4.2 (global Lipschitz bound, all pairs).**
- Step 1: $\dot h=\varepsilon e^{-\Theta}(\dot\Gamma-\Gamma)$ and $\|\dot h\|\le3k\varepsilon e^{-\Theta}$. Applying the fundamental theorem of calculus piecewise across the finitely many nodes in $[\Theta_1,\Theta_2]$ gives (4.1). ✓
- Step 2 covers every case:
  - $s<t<t'$: use (4.1) and the reverse triangle inequality. ✓
  - $s<t'\le t$: $\|g(s)\|\le\frac{12}7k\|x(s)\|$. ✓
  - $t'\le s<t$: both sides are $0$. ✓
  - $s=t$ is trivial.
- The argument is genuinely global: it covers pairs in the same epoch, pairs many epochs apart, and pairs involving the extinction point.
- Numerically, the sup of $\|g(s)-g(t)\|/\|x(s)-x(t)\|$ over dense samples of 3–8 epochs, including the point $0$, is $1.579k$ for $k=1/8$, $1.520k$ for $k=0.05$ and $1.504k$ for $k=0.0125$. These are below $\frac{337}{147}k$ and below $3k$.
- Remark 5.2(d) is correct: the constant $\frac{337}{147}k=0.2866\gamma_0<0.3\gamma_0$ also covers the extinction case, since $\frac{12}{7}<\frac{337}{147}$.

**1.8 Lemma 2.2 and the use of Kirszbraun–Valentine.**
- The chord condition makes $\mathcal G_0(x(t)):=g(t)$ well defined and $\Lambda$-Lipschitz on $S=x([0,\infty))$; no injectivity is needed.
- $g=0$ on $(t',\infty)$ and, by continuity, at $t'$. So $0\in S$ and $\mathcal G_0(0)=0$.
- Theorem 2.1 is stated correctly: arbitrary $S$, same constant, real Hilbert spaces. The complex case via $\mathrm{Re}\langle\cdot,\cdot\rangle$ is correct.
- The equation holds at every $t\ge0$. $x$ continuous implies $x\in L^2_{\rm loc}$, and $Ax\in C^1$ implies $Ax\in H^1_{\rm loc}$ with the classical derivative as weak derivative. The zero function is a solution because $\mathcal G(0)=0$. ✓
- The converse remark is correct.

**1.9 Proof of Theorem 1.1.**
$\Lambda=3k=\frac38\gamma_0\le\gamma$, and (i)–(iii), $\sup\|x\|=\varepsilon$ and $x\ne0$ on $[0,t')$ all follow from the lemmas above. ✓ For $\gamma\le\frac23$, $\frac38\gamma\le\frac14$. ✓

**1.10 Proposition 5.1 (closed range implies backward uniqueness when Lip < 1).**
- $\mathrm{ran}A=(\ker A)^\perp$, and $A_{\mathcal R}$ has a bounded inverse by the open mapping theorem.
- $u=A_{\mathcal R}^{-1}Ax\in H^1_{\rm loc}$, and $P_{\mathcal K}(Ax)'=0$, so $v=P_{\mathcal K}\mathcal G(u+v)$.
- The fixed point $\psi(u)$ exists, with $\mathrm{Lip}\,\psi\le\gamma/(1-\gamma)$.
- $u'=\Phi(u)$ with $\Phi$ Lipschitz, and a backward Gronwall argument on $[t,t']$ finishes the proof.
- No $L^\infty$ or smallness assumption is needed. ✓
- The spectral characterization of closed range for self-adjoint $A$ is correct, and so is "injective but not boundedly invertible implies dense, non-closed range". ✓

**1.11 Remark 5.2.**
- (a) $x_c(t)=x(t/c)$ solves $(cAx_c)'=-x_c+\mathcal G(x_c)$. ✓
- (b) The block operator $\bigoplus_j 2^{-j}\mathrm{diag}((1-2^{-j}/8)^n)$ is compact, since the block norms $2^{-j}$ tend to $0$, and it is positive and injective. The chord constant survives the time rescaling and the embedding into one summand. ✓
- (c) ✓
- (d) ✓

**1.12 Remark 5.3.**
$\frac{d}{dt}\log\langle Ax,x\rangle=-2N(1+k\sigma\eta/a)$, verified both from the energy identity and by differentiating $\log(\varepsilon^2e^{-2\Theta}q^na)$ directly. $N=q^{-n}/a\to\infty$, and $N$ is the Dirichlet quotient of $w=A^{1/2}x$. ✓

**1.13 Proposition 5.5 and Remark 5.6 (smoothness obstruction).**
- Step 0: the proofs of Lemmas 3.2(a),(c), 3.3 and 4.1(b),(c) on $[0,t')$ do use only the listed facts, so they transfer to general spirals with $\phi_n\in C^1$. Both sides of $\mathcal F(x)=(Ax)'+x$ are continuous, which upgrades "a.e." to "everywhere". Hence $\mathcal F(r_ne_n)=0$ and $\mathcal F(0)=0$. ✓
- Step 1: $|W|\ge k_n\sigma+q_n\eta$. ✓
- Step 2: $\|\Gamma\|\le3\beta(r_n)$. ✓
- (a) $k_n\le6\beta(r_n)$. ✓
- Step 3: $L_n\ge\pi q_n/(6\beta(r_n))\ge\pi/(12\beta(r_n))\ge\pi$. ✓
- Step 4: $t'\ge\sum\alpha_{n+1}L_n$, and $\log(1-u)\ge-2u$ on $[0,\tfrac12]$, together give $\sum k_n=\infty$. ✓
- Step 5: the dyadic-drop set $D$ has summable $b_n$, and for $n\notin D$, $b_{n+1}^2/b_n\ge b_n/4$. This gives $\int_0^{r_N}\beta^2\,dr/r=\infty$. ✓
- The consequences are correct:
  - $\inf k_n>0$ contradicts $\beta\to0$.
  - $\int(\log\frac1r)^{-2p}\frac{dr}r<\infty$ iff $p>\frac12$.
  - $C^{1,\alpha}$ gives $\beta(r)\le Cr^\alpha/(1+\alpha)$.
  - A bounded second derivative gives the case $\alpha=1$.
- Remark 5.6: $\mathrm{Lip}\,\mathcal F\ge\sup k_n/2$. ✓

**1.14 Remark 5.7.** Unproved by design. The claims are plausible and numerically consistent; see R2 for the one wording error.

**1.15 Claims in §1.4.**
- The energy inequality $\frac{d}{dt}\langle Ae,e\rangle\le-2(1-\gamma)\|e\|^2$. ✓
- The formal equation $w'=-K^{1/2}(I-M)K^{1/2}w$. A rank-one $M(t)$ with $\|M\|\le\mathrm{Lip}\,\mathcal G$ always exists. ✓
- Miller's equation on $L^2_0(\mathbb T^2)$:
  - The mean is conserved by the divergence form plus periodicity.
  - $U=\nabla K^{-1/2}$ is an isometry, and $U^*=-K^{-1/2}\mathrm{div}$.
  - $(Ax)'=K^{-1/2}u_t=-x+K^{-1/2}\mathrm{div}(PUx)=-x-U^*PUx$, with $\|M(t)\|\le\sup_\zeta\|P(t,\zeta)\|$. ✓
  - Since Miller's ellipticity constant can be taken arbitrarily close to 1, $\sup\|P\|$ can be made small. So the claim "the linear non-autonomous analogue already fails" is justified.

**1.16 The open problems** are stated accurately and are consistent with Proposition 5.5. For example, $C^1$ spirals with $k_n\to0$ are not excluded by it.

## 2. Does the main theorem answer the Nazarov–Zumbrun question as posed? — **Yes**

- **Quote check.** The block quote (lines 56–58) is verbatim from NZ §5. The only differences are that `Theorem \ref{mainthm}` appears as "Theorem 1.3" and the citation key `PZ1` appears as `PZ`, which is the same Pogan–Zumbrun KRM 2019 paper. I diffed the two programmatically. The short quote "i.e., whether $L^\infty(0,+\infty)$ solutions agreeing on $t\ge t'>0$ must agree on $t>0$" is also verbatim.
- **Numbering.** "Theorem 1.3", "Remark 1.2" ($\gamma<1$), "§4" (Boltzmann) and "§5" (last section) are correct in both arXiv v1 and the published KRM version (AIMS page).
- **Class of solutions and nonlinearities.** NZ ask whether backward uniqueness of **small $L^\infty(0,+\infty)$** weak $L^2_{\rm loc}$ solutions can fail for **Lipschitz $\mathcal G$ with small Lipschitz norm**, with $A$ bounded, self-adjoint, and of interest when one-to-one but not boundedly invertible, and with $\mathcal G(0)=0$.
- **What the theorem provides.** For every $\gamma,\varepsilon>0$ it gives:
  - $A$ that is self-adjoint, positive, compact and injective;
  - a globally Lipschitz $\mathcal G$ with $\mathcal G(0)=0$ and $\mathrm{Lip}\le\frac38\gamma_0\le\gamma$ (at most $\frac14$ when $\gamma\le\frac23$);
  - two weak $L^2_{\rm loc}$ solutions $x$ and $0$, with $\sup\|x\|=\varepsilon$, that agree on $[t',\infty)$ and differ at every $t<t'$.
- **Scope.** This is exactly a failure of the property asked about. The paper correctly states that the smooth case (the hypotheses of NZ Theorem 1.3) and the case of prescribed operators remain open. It does not overclaim.

## 3. Citations — all 21 verified

Bibliographic data were checked against Crossref (title, journal, volume, issue, pages, year), and content claims against abstracts or available text.

| Key | Verified data | Content claim in paper |
|---|---|---|
| AN1 | CPAM 16 (1963) no. 2, 121–239 | ✓ log-convexity / lower bounds |
| AN2 | CPAM 20 (1967) no. 1, 207–229 | ✓ |
| BT | ARMA 50 (1973) 10–25 | ✓ |
| BL | AMS Colloq. Publ. 48, 2000 (Crossref online date 1999-12-14) | ✓ Kirszbraun in Ch. 1 |
| DP1 | JMPA (9) 84 (2005) no. 4, 471–491 | ✓ abstract: "necessary and sufficient condition", so "sharp" is accurate |
| DP2 | Ann. Mat. Pura Appl. (4) 201 (2022) no. 1, 93–110; arXiv:2009.05659 (title and authors match) | ✓ |
| ESS | ARMA 169 (2003) no. 2, 147–157 | ✓ half-space, Navier–Stokes motivation |
| Fi | J. Math. Sci. (N.Y.) 106 (2001) no. 3, 3078–3086 | ✓ elliptic, divergence form |
| Gh | Nonlinear Anal. 10 (1986) no. 8, 777–790 | ✓ |
| Ki | Fund. Math. 22 (1934) 77–108 | ✓ (see O4) |
| Ku | PAMS 135 (2007) no. 8, 2415–2421 | ✓ |
| LM | Math. Scand. 8 (1960) 277–286 (journal metadata) | ✓ |
| Ma | MPAG 1 (1998) no. 3, 273–292 | ✓ elliptic, divergence form |
| MZ | KRM 2 (2009) no. 4, 667–705 | ✓ (as cited in NZ) |
| Mi1 | LNM 316 (1973) 85–101 (Knops, ed.; ISBN 978-3-540-06159-5) | ✓ (see O3) |
| Mi2 | Bull. AMS 79 (1973) no. 2, 350–354 | ✓ eigenvalues in $[\alpha,\alpha^{-1}]$ with $\alpha$ arbitrarily close to 1; Hölder in $t$ (order 1/6), $C^\infty$ in $x$; $2\pi$-periodic; step $n$ goes from $\cos\lambda_nx\,e^{-\lambda_n^2t}$ to $\cos\lambda_{n+1}y\,e^{-\lambda_{n+1}^2t}$; summable step lengths; vanishes for $t\ge T$ |
| Mi3 | ARMA 54 (1974) no. 2, 105–117 | ✓ |
| NZ | KRM 15 (2022) no. 4, 729–752; arXiv:2203.14862 | ✓ |
| Pl | Bull. Acad. Polon. Sci. Sér. Sci. Math. Astronom. Phys. 11 (1963) 95–100 (MR 153959) | ✓ Hölder coefficients, no unique continuation |
| PZ | KRM 12 (2019) no. 1, 1–36 | ✓ |
| Va | Amer. J. Math. 67 (1945) no. 1, 83–93 | ✓ Hilbert-space extension |

All 21 keys are cited, and every citation resolves. Locators were checked as well: [NZ, Thm 1.3], [NZ, Rem 1.2], [NZ, §4], [NZ, §5] and [BL, Ch. 1].

## 4. Clarity and completeness

The paper is well organized and complete for the main result. The idea section (§1.3) states the two facts behind the global bound clearly. Proofs are at a level a referee can check line by line, and the regularity at the extinction time and the piecewise fundamental theorem of calculus are handled carefully. The weak points are minor: R2, plus the optional O1, O2 and O6.

## 5. Writing rules

- **Author.** Only "Paata Ivanisvili" appears, in both `\author` and `pdfauthor`. There is no address, email or thanks. ✓
- **Company names.** I scanned the TeX and the PDF text for grok, cursor, xai, openai, anthropic, claude, gpt, gemini, google, deepmind, microsoft, springer, elsevier, wiley, nvidia, amazon, apple and ibm. The only hits are "Grok" and "Cursor", both in line 438, the acknowledgment. Its text is exactly "This work was done with Grok Bot and Cursor agents." and it is the last text before the references. ✓
- **Publisher names.** "Amer. Math. Soc." appears as the publisher in [BL] and inside journal titles. It is a learned society, and this is standard bibliographic data, not a company.
- **PDF metadata.** Creator and Producer are empty. The internal `PTEX.Fullbanner` string, which is not visible, names pdfTeX and TeX Live.

## 6. Compilation

`cp -r` to `/tmp/audit2/build`, then `latexmk -pdf`:
- exit code 0, 10 pages;
- 0 LaTeX or package warnings, 0 overfull or underfull boxes, 0 undefined references or citations;
- the rebuilt PDF's text is **identical** (`pdftotext` + `diff`) to the shipped `main.pdf`;
- the visual check of pages 1 and 4 is fine.

---

## Re-review of revised version

**Material reviewed:**
- the revised `main.tex` (re-read in full) and the shipped `main.pdf`;
- the author's `REVISIONS.md`;
- a line-by-line `diff` against my saved copy of the original submission (`/tmp/audit2/orig_main.tex`).

I still did not read `AUDIT_paper_1.md` or anything under `/workspace/targets/`. `REVISIONS.md` lists changes requested by the other report, labeled A1. I checked those only for new errors, and in context, not against that report.

The verdict at the top of this file refers to the original submission. The verdict for the revised version is the one below.

### FINAL VERDICT: **PASS**

Both of my required changes are correctly made. None of the other revisions introduces a mathematical error, a wrong citation or locator, or a breach of the writing rules. The revised paper compiles cleanly. Every hunk of the `diff` corresponds to an item in `REVISIONS.md`; there are no unlisted changes. The three suggestions below are optional, and none affects correctness.

### My required changes

**R1 (abstract): addressed.**
- Line 35 now reads "no **continuous** nonlinearity for which this function is a solution can be differentiable at the origin". This is exactly the conclusion of Proposition 5.5, which assumes $\mathcal F$ continuous and $\inf_nk_n>0$, and it matches the sentence in §1.4.
- The second clause now reads "spirals of this type that vanish in finite time are incompatible with $C^{1,\alpha}$ nonlinearities". This matches the hypothesis $t'<\infty$ of Proposition 5.5. A globally $C^{1,\alpha}$ map is continuous, so the clause is fully covered.
- "To our knowledge" now hedges the openness claim.

**R2 (Remark 5.7 gluing): addressed, and the sketch now proves the stated constants.**
- **Construction.** The gluing is explicit (lines 427–431):
  - $\mathcal F=\mathcal F_0$ on $\{\|z\|\ge r_1\}$ and $\mathcal F(0)=0$;
  - $\mathcal F=\mathcal F_{N-1}+\lambda_N(\|z\|)(\mathcal F_N-\mathcal F_{N-1})$ on $r_{N+1}\le\|z\|\le r_N$, with $\lambda_N$ affine, $\lambda_N(r_N)=0$ and $\lambda_N(r_{N+1})=1$.

  I checked that the definitions agree on every sphere $\|z\|=r_N$: both sides give $\mathcal F_{N-1}$, and for $N=1$ both give $\mathcal F_0$.
- **Partition of unity.** The equivalent partition of unity is right. $\psi_N=\lambda_N$ on $[r_{N+1},r_N]$, $\psi_N=1-\lambda_{N+1}$ on $[r_{N+2},r_{N+1}]$, and $\psi_N=0$ elsewhere. So each $\psi_N$ is continuous with support in the overlapping annulus $r_{N+2}\le\|z\|\le r_N$, $\psi_0$ is supported in $\{\|z\|\ge r_2\}$, and $\sum\psi_N=1$. This is the fix I proposed.
- **Pairing and interpolation.** $\mathcal F_N$ extends the $N$-th tail. Trajectory points in the $N$-th annulus are those with $\Theta\in J_N$. They belong to the $N$-th and the $(N-1)$-st tails, so both extensions used there interpolate, and $\mathcal F$ interpolates all the data.
- **Constants**, re-derived by hand and checked numerically for $\gamma\in\{1,0.5,0.1,0.01,0.003\}$:
  - Lemma 3.1 applies on each $J_n$, because $k_n\le\gamma/24\le\tfrac18$ and $L_n=\pi^2/(4k_n)$.
  - The $N$-th tail data are $3k_N$-Lipschitz. The reason is that $k_n$ is decreasing, so $\|\dot h\|\le3k_N\varepsilon e^{-\Theta}$ for $\Theta\ge\Theta_N$, and that $\tfrac{12}7k_n\le3k_N$ for pairs that include $0$.
  - On the $N$-th annulus:
    - $\mathrm{Lip}(\mathcal F_N-\mathcal F_{N-1})\le3k_N+3k_{N-1}\le6k_{N-1}$;
    - $\|\mathcal F_N-\mathcal F_{N-1}\|\le6k_{N-1}r_N$, since both maps vanish at $0$;
    - $\mathrm{Lip}\,\lambda_N\le2/r_N$, since $L_N\ge\pi^2N_0/12\approx59>\log2$.

    Hence the local constant is $3+6+12=21$ times $k_{N-1}$.
  - $21k_0=63/N_0\le\tfrac78\gamma$.
  - $3k_{N-1}=9/(N-1+N_0)\le18/(N+N_0)$, because $N+N_0\ge2$.
  - $\Theta_{N+1}=\tfrac{\pi^2}{12}\bigl((N+1)N_0+\tfrac{N(N+1)}2\bigr)\le\tfrac{\pi^2}{12}(N+N_0)^2$.
  - $18\pi/\sqrt{12}\approx16.32<17$.
  - $\alpha_n\le(N_0/(n+N_0))^3$ gives $t'<\infty$.

  All of these are correct. The remark is now an honest sketch ("One can show …", "We sketch the construction") and no longer an unproved claim.

### Other revisions, checked for new errors

- **Proposition 5.5, Step 0 (line 385), rewritten: correct.**
  - It imports only Lemma 3.2(a) ($E\in C^1$, $\dot E=\eta E_n^\perp$) and Lemma 3.2(c) ($\langle AE,E\rangle=\alpha_na\in[\alpha_{n+1},\alpha_n]$ and identity (3.8)). Both use only the two-dimensional action $\alpha_n\mathrm{diag}(1,q_n)$ and the boundary values of $\phi_n,\phi_n'$.
  - The bijection $\tau\colon[0,\infty)\to[0,t')$ and the chain rule then give $(Ax)'+x=\varepsilon e^{-\Theta}\Gamma$.
  - The bound $\|\dot E\|\le k$ is no longer claimed for general profiles.
- **Step 1 (lines 391–395): correct.** $0\le\phi_n\le\frac\pi2$ follows from monotonicity and the boundary values. The displayed formula for $|W|^2$ and the inequality $\|\Gamma\|=|P|=|W|/a\ge k_n\sigma+q_n\eta$ are right.
- **"Vanishes in finite time" / $t'<\infty$ (§1.4 line 103, Remark 5.6, §5.4): consistent with the hypothesis of Proposition 5.5.** Remark 5.6 says that the Step 0 identity and the Step 1 bound use neither differentiability nor $t'<\infty$. This is true: if $t'=\infty$, $\tau$ is a bijection onto $[0,\infty)$, and $\mathcal F(0)=0$ uses only continuity and $r_n\to0$. The new lower bound $\mathrm{Lip}(\mathcal G)\ge k/2=\gamma_0/16$ is correct, and so is "optimal up to a factor 6", since $3k/(k/2)=6$.
- **Lemma 3.1(e) deleted.** Nothing references it.
- **§1.3 (lines 84–88): correct.** The statement is now for a continuous curve that vanishes for all large $t$. "Then $\mathcal G(0)=0$ automatically" holds in both directions: $\mathcal G(0)=\mathcal G(x(t))=g(t)=0$ for large $t$.
- **§1.4, [NZ, Lemma 2.3] for the energy identity: correct.** In the NZ source, §2 contains `techlem` (Lemma 2.1), `techcor` (Corollary 2.2, which shares the theorem counter) and `2.1lem` (Lemma 2.3). The last states $\frac{d}{dt}\langle Ax,x\rangle=2\langle (Ax)',x\rangle$ for $x\in L^2_{\rm loc}$ with $Ax\in H^1_{\rm loc}$, and so applies to $e=x_1-x_2$. My optional suggestion O5 above gave "Lemma 2.1", which was the wrong locator; the author's choice is the right one.
- **Smaller edits: all correct.**
  - The multiplier $\xi_1/(1+|\xi|^2)^{1/2}$ matches NZ's $\langle\xi\rangle$.
  - "In Section 5 of [NZ]" is accurate, since NZ has appendices after §5. The block quote is unchanged and still verbatim.
  - Theorem 1.1 now says "real Hilbert space $\mathbb H=\ell^2$" and points to Remark 5.2(c) for complex scalars.
  - The parenthetical on [Mi1] claims only what its title states.
  - Kirszbraun's theorem is now described as "for finite-dimensional Euclidean spaces".
  - "To our knowledge" hedges were added in the abstract, §1.4 and §5.4.
  - The journal abbreviation is now "Arch. Ration. Mech. Anal." for [BT], [ESS] and [Mi3] alike.
- **Notation: applied consistently.** The changes are $\Pi_{\mathcal K},\Pi_{\mathcal R}$ in Proposition 5.1, $Q(t,\zeta)$ and $T_*$ for Miller, $\theta_1,\theta_2$ in Proposition 4.2, and $M_0=D\mathcal F(0)$ in Proposition 5.5. A `grep` finds no leftover $P_{\mathcal K}$, $P(t,\zeta)$, $Mz$, $Me_n$, $\Theta_{1,2}$, $\langle\xi\rangle$, "admissible" or "last section".

### Optional suggestions (non-blocking)

- **N1. §1.4, line 103.** The sentence reads "no nonlinearity for which it is a solution is of class $C^{1,\alpha}$ near the origin". Proposition 5.5 is stated for maps that are continuous on all of $\ell^2$. The sentence is still true. A $C^{1,\alpha}$-near-$0$ map is continuous on a ball around $0$, and conclusion (b) only uses the epochs $J_n$ inside that ball. Alternatively, the a.e. identity can be upgraded using continuity of $\Gamma$ and monotonicity of $\beta$, as in my original R1 alternative. The preceding sentence already says "continuous". For literal consistency with the proposition and the abstract, insert "continuous" before "nonlinearity".
- **N2. Remark 5.7, "Splitting a segment … (or at $0$)".** A piece of a segment that ends at $0$ crosses infinitely many spheres. For such pieces, use the bound $\|\mathcal F(z)\|\le3k_0\|z\|$, which is immediate from the construction. It also handles segments through $0$, because then $\|z\|+\|z'\|=\|z-z'\|$. Half a sentence would close this.
- **N3. Remark 5.6, factor 6.** For the cosine profile, at $\phi=\frac\pi4$ we also have $\eta=k$. So Step 1 gives $\|\Gamma\|\ge k/2+qk\ge\tfrac{11}8k$, hence $\mathrm{Lip}(\mathcal G)\ge\tfrac{11}8k$, and "factor 6" can be sharpened to "a factor $24/11<2.2$". Numerically, $\max\|\Gamma\|/k\in[1.500,1.550]$ for $k\in\{1/8,0.05,0.01,10^{-3}\}$, so the true factor is about $2$.

### Compilation of the revised version

`cp -r` to `/tmp/audit2/build_rev`, then `latexmk -pdf -interaction=nonstopmode main.tex`:
- exit code 0, 10 pages;
- 0 LaTeX or package warnings, 0 overfull or underfull boxes, 0 undefined references or citations, and no "??" in the PDF text;
- theorem numbering matches every cross-reference;
- the rebuilt PDF's text is identical (`pdftotext` + `diff`) to the shipped `main.pdf`.

### Writing rules for the revised version

- **Author.** Only "Paata Ivanisvili" appears, in `\author`, the running heads and `pdfauthor`.
- **Company names.** The only ones are "Grok" and "Cursor", both in the acknowledgment line (line 442). It is unchanged, reads exactly "This work was done with Grok Bot and Cursor agents.", and is the last text before the references. The publisher of LNM 316 was correctly not added.
- **PDF metadata.** Title and author only; Creator and Producer are empty. A `strings` scan of the PDF finds no company names.

**Final verdict for the revised version: PASS.**
