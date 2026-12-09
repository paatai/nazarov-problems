# Hostile audit B — `constructor_B.md` (chemotaxis-bound, N178)

- **Role:** hostile auditor (audit B), as in `targets/ROLES.md`.
- **Date:** 2026-12-09.
- **Audited:** `constructor_B.md` version 3 (485 lines, §§0–11 with the ledger in §11) and `code_B/`.
- **Checked against:**
  - the final paper `paper/chemotaxis-bound/main.tex`: the radial model, (4.11), Lemma 2.1(f), Proposition C, Lemma capture, Theorem A and its proof, Remarks `rem:consistent` and `rem:route`, Problems `prob:kernel` and `prob:delay`;
  - `AUDIT.md`, `audit_hostile.md`, `blind_reconstruction.md`;
  - KNRY Section 6 as stored in `data/src/P126/main.tex` (lines 2270–2450).
- **Scratch code:** `code_hostile_B/`. Five scripts with outputs, written independently of `code_B/` and using different discretizations. Each runs in under 30 s on two cores.

## 0. Bottom line

- **Fatal:** none. **Serious:** none. **Minor:** nine (§2). Each has a concrete fix, and none changes a stated conclusion.
- **Theorem K** (Problem `prob:kernel`) is correct as stated, for every $\gamma>0$ and with the stated constants. It answers `prob:kernel` exactly as posed.
  - The proof is the standard one-ball on-diagonal estimate for resistance forms, applied to a single ball inside the plateau.
  - It refutes the paper's sentence "Standard tools do not seem to give such bounds".
- **Lemmas H, E, W and Proposition A** are correct. Lemma H(c) and Proposition A contain arithmetic slips: 0.305 for 0.306, and 0.62 and 0.91 for 0.606 and 0.931. The stated constants $0.9\gamma$ and $25\gamma^{1/4}$ survive.
- **Theorem P** ($320+34\gamma^{1/4}$, unconditional form $320+2.6\gamma^{1/2}$), **Theorem P′** and **Corollary LB** are correct. Together they prove that, for radial data, the plateau supremum over $t\ge1$ has exact order $\gamma^{1/4}$. The paper says it does not prove this (main.tex line 204).
- **Corollary D** is correct granting `rem:route`, as labelled. It should say "nonnegative data".
- **Conditional and numerical items** (B-F, B-F2b, B-L(ii)–(iii), B-G) are not used by any [proved] claim. One wording inconsistency (M6) understates what is missing for Lemma F.
- **Independent numerics** (§4) confirm every inequality, with wide margins:
  - the ratio to the Theorem K/K′ bound is at most 0.241;
  - the ratio to the bound (4.1) is at most 0.999 on resolved points;
  - Proposition A's half-integral is about $0.60\gamma^{1/4}$, against the bound $25\gamma^{1/4}$;
  - the end-to-end rim value in Theorem P is 0.6–0.9, against the stated bound of 511–660.

## 1. Verdict per claim (ledger §11)

| id | claim | verdict | note |
|---|---|---|---|
| B-R1 | resistance inequality | VALID | Cauchy–Schwarz on the form domain (D2) |
| B-R2 | $q_{2t}(x,x)\le\max\{4/V,2\rho/t\}$ | VALID | D1–D2 standard; $\psi'=-2\mathcal E(f_t)$ by the spectral theorem |
| B-K | Theorem K = `prob:kernel` | VALID | uniform in $\gamma>0$, including $\gamma\le8$; M3 concerns the remarks only |
| B-K′ | Theorem K′ ($e^{K^2/2}$ off the rim) | VALID | |
| B-V | $V\ge-(\gamma/2+1)$ on $(r_1,\infty)$ | VALID | true minimum $-\gamma/2-\frac12$, at $r_1+$ |
| B-H | Lemma H (Girsanov, $0.9\gamma$) | VALID WITH FIXES | M1; conclusions unchanged |
| B-E | Lemma E | VALID | ratio to $\log\gamma/\gamma$ is $\le1.19$ for $\gamma\ge100$ |
| B-W | Lemma W | VALID | identical to constructor A's E1, already audited (`audit_hostile.md` §3.10) |
| B-A | Proposition A ($25\gamma^{1/4}$; $\sqrt2+1.9\gamma^{1/2}$) | VALID WITH FIXES | M2; total $22.2\gamma^{1/4}$ |
| B-P | Theorem P | VALID | Proposition C used within its hypotheses; M2 enters only through the constant 25, which stands |
| B-P′ | Theorem P′ | VALID | Lemma H$_a$: $1.2490\le1.25$; Proposition A$_a$ has M2's slip, total still $\le30e^{K^2/2}$ |
| B-LB | Corollary LB | VALID | M5 (cosmetic) |
| B-red | reduction to inward pairs, (8.1) | VALID | |
| B-F2 | (F2) $\Rightarrow$ Lemma F | VALID | flux identity and BESQ$^0$ comparison checked; $C_F\le0.4254$ at $\gamma=100$ |
| B-F2a | (F2) on $x\le2(\mu+1)$ | VALID | series bound for $I_\mu$ plus Stirling |
| B-L(i) | Green-function bound | VALID WITH FIXES | M4; "$\le9/\gamma$" stands |
| B-D | Corollary D | VALID WITH FIXES | conditional on `rem:route`, as labelled; M7 |
| B-F, B-F2b, B-L(ii)–(iii), B-G | conditional or numerical | correctly labelled | not used by any [proved] claim; M6 |
| B-num1–5 | numerics | confirmed where re-checked | B-num1 and B-num2 reproduced independently (§4); M9 |

## 2. Findings by severity

### Fatal

None.

### Serious

None.

### Minor

**M1 — Lemma H(c), line 153.**
- The prefactor $1.31\cdot0.2929\cdot2^{3/2}/(2\sqrt\pi)$ is $0.30614$, not $0.305$.
- Fix: write $0.307$ in both places. Then $0.307\cdot2.786=0.855<0.86$, so $f_1\le0.86\gamma\le0.9\gamma$ is unchanged.

**M2 — Proposition A, lines 221–229 (and Proposition A$_a$, §8.2).**
- The window start is $s\ge t-\frac38-\varepsilon$ with $\varepsilon=\delta_0\le19\gamma^{-3/2}$. At $\gamma=100$ this is $0.606$; the claimed $0.62$ holds only for $\gamma\ge243$.
- So the coefficient is $4\cdot0.14105/0.606=0.931$, not $0.91$.
- Fix:
  - write $s\ge0.606$ and $0.94\sqrt\gamma\,\varepsilon$;
  - the window contribution becomes $\le1.88\sqrt{\gamma\lambda}+15.7\gamma^{1/4}$;
  - take $\lambda=1/(1.88\sqrt\gamma)$, which is still $\le\frac18$;
  - then $\lambda^{-1/2}+1.88\sqrt{\gamma\lambda}=2\sqrt{1.88}\,\gamma^{1/4}\le2.75\gamma^{1/4}$, and the (g3) term is $\le11.1\cdot0.461/\sqrt{1.88}\,\gamma^{1/4}\le3.74\gamma^{1/4}$;
  - total $\le22.2\gamma^{1/4}$. The exact coefficient gives a maximum of $22.13$ over $\gamma\ge100$ (`constants_check_out.txt`).
- Make the same change in A$_a$; its total stays $\le30e^{K^2/2}$.

**M3 — Remarks to Theorem K, lines 30, 89 and 107.**
- (a) "$e^{H(0)}q_u\to e^{H(0)}/m(0,\infty)\in(0,4)$" holds only for $\gamma>8$. For $\gamma\le8$, $m(0,\infty)=\infty$ and the limit is $0$. Theorem K does not use this. Fix: add "($\gamma>8$; the limit is $0$ for $\gamma\le8$)".
- (b) "$2j_{1,1}'^2=29.36$" has the wrong label. The number is $2j_{1,1}^2=2\cdot3.8317^2$, the first radial Neumann eigenvalue of the disk of radius $r_1$ (since $J_0'=-J_1$). By contrast $2(j'_{1,1})^2=2\cdot1.8412^2=6.78$ is the first non-radial one. Fix: write $j'_{0,1}$ $(=j_{1,1})$.

**M4 — (L)(i), lines 368–369, and ledger row B-L.**
- $1/(r_1\cdot0.4268)=3.3137>3.31$.
- $|H'(a')|/\gamma$ at $a'=(r_1+1)/2$ is $0.13388<0.134$.
- Fix: use $3.32$ and $0.1338$. Then $1/(0.854\cdot0.1338)=8.76\le9$, so "$\le9/\gamma$" stands.
- The exact maxima computed by code_B (1.32–1.55 and 4.0–4.5) are far below either constant.

**M5 — Corollary LB, line 328.**
- "$\mu'=0.8534\gamma^{1/2}-\sqrt2\ge8532$" is true, but it is the value at $\gamma=10^8$. At the stated threshold $\gamma\ge4\cdot10^{20}$, $\mu'\ge1.7\cdot10^{10}$.
- Harmless: only $s\ge0.6/\mu'$ and $e^{-\mu'\rho_+'/2}\le0.4261$ are used, and both hold.
- Fix: write $\mu'\ge1.7\cdot10^{10}$.

**M6 — Labelling of the (F2) reduction, lines 16, 355, 397 and 421.**
- Step 4 (line 417) uses the *second* bound of (F2), $\sup_xp_1(x,y)\le C_2'y^{-1/2}$, in the regime $s\le2/\mu$.
- That bound is numerical on its whole range. The series bound of B-F2a gives no decay in $y$ near $x=2(\mu+1)$.
- So three statements understate what is missing:
  - "reduced … to the Bessel bound (F2) in the region $x>2(\mu+1)$" (lines 16 and 355);
  - "Step 3 is half [proved], half [numerical]" (line 397);
  - "the exact missing estimate for (F) is … $p_1\le1/(2\sqrt{2\pi\mu})$ on $x>2(\mu+1)$" (line 421).
- The ledger row B-F2b lists both bounds as numerical, which is correct.
- Fix: at these four places, name both missing bounds: the first on $x>2(\mu+1)$, the second everywhere. No [proved] claim depends on either.

**M7 — Corollary D, lines 430–437.**
- The proof uses $f\ge0$ ("lie in $[0,\dots]$"), so the corollary is for nonnegative radial data. KNRY's $\rho_1\ge0$, so nothing is lost for N178.
- Fix: say "nonnegative radial data". For signed data, applying Theorem P to $\rho_0^\pm$ multiplies the constant in the $I_1$ bound by 4.
- The paper's `rem:route` makes the same implicit assumption.
- The reliance on `rem:route` is correctly labelled. I checked it against KNRY §6:
  - $\log\gamma$ enters only through $t_{13}$;
  - $t_{12}=(c\gamma)^{-1}\log(Q_2/Q_1')$ stays bounded, because $Q_2/Q_1'=O(\gamma^{3/2}e^{H(0)-H(3/4)})$ and $H(0)-H(3/4)=0.0009\gamma$.

**M8 — Wording, line 13 (§0) and line 256.**
- "This is the sharp order, matching the paper's lower bound, Theorem A(ii)" is attached to Theorem P′.
- Theorem A(ii) bounds the *global* radial supremum from below. It does so on the annulus $\mathcal D_{\rm rad}$, of width about $T^{1/2}\gamma^{-1/4}$, most of which lies outside the region $|x|\le r_1+K\gamma^{-1/2}$ of P′.
- The sharpness of P and P′ on their own regions is Corollary LB, not A(ii). Line 257 states this caveat, so only the summary wording is loose.
- Fix: "sharp, by Corollary LB".

**M9 — Ledger row B-num2, line 481.**
- The row claims "hitting density from 1 peaks at $\approx0.45\gamma$ … ($\gamma=10^2$–$10^4$)".
- `code_B/hitting_checks_out12.txt` has valid peak values only for $\gamma\le10^3$. At $\gamma=3000$ the values overflow, and at $\gamma=10^4$ they are NaN; line 158 says so. Only $\mathbb E_1\sigma$ at $10^4$ comes from a separate quadrature (line 177).
- The claim is nevertheless true: the backward-equation solver in §4 gives $0.471\gamma$ and $0.453\log\gamma/\gamma$ at $\gamma=10^4$.
- Fix: cite the range $10^2$–$10^3$ for the peak, or cite this audit.

## 3. The seven requested checks

### (1) Normalisations

- **The potential $H$** is as in (4.11) of the paper:
  - $H-H(0)=\frac\gamma4(\log r+1-r^2)-\frac\gamma8(1-\log2)$ on $[r_1,1)$;
  - $H-H(0)=-\frac\gamma4\log r-\frac\gamma8(1-\log2)$ on $[1,\infty)$.

  It is $C^1$ at $r_1$ and at $1$, and $H'(r_1)=0$, so $b(r_1)=1/r_1=\sqrt2$.
- **Generator, speed and scale.** $L=\frac1m(mf')'$ with $m=re^H$ matches $dR=(1/r+H')\,dt+\sqrt2\,d\beta$ (paper, Lemma 2.1(f)).
  - The speed measure is $m(dr)$ and the scale function satisfies $s'=1/m$.
  - On $(0,r_1]$, $m=e^{H(0)}r$ and $s=e^{-H(0)}\log r+$const.
- **Ends.** $s(0+)=-\infty$ and $s(\infty)=\infty$ for every $\gamma>0$, because $1/m\propto r^{\gamma/4-1}$ for $r\ge1$.
  - So both ends are inaccessible and no boundary condition enters $\mathcal D(\mathcal E)$.
  - $m(0,\infty)<\infty$ iff $\gamma>8$.
- **Kernel.** $q_u$ is the density with respect to $m$, as in `prob:kernel`. The constructor's $P_t\rho_0(x)=\frac1{2\pi}\int D_t(r_0,|x|)\mu_0(dr_0)$, with $\mu_0(dr')=2\pi r'\rho_0(r')dr'$, equals the paper's $e^{H(r)}\int q_t(r',r)\rho_0(r')r'dr'$ (main.tex line 590).

### (2) R2, the facts D1–D2, and the choice of $\rho$

- **D1–D2** hold for a regular diffusion on $(0,\infty)$ with inaccessible ends.
- **R2.** $f_t=P_{t/2}f_{t/2}\in\mathcal D(L)$, and $\psi'=-2\mathcal E(f_t)$ by the spectral theorem. Steps 2–4 are correct, including the ODE comparison with $\varepsilon\to0$.
  - Averaging $f_t(x)\le f_t(y)+\sqrt{\rho\mathcal E}$ linearly, with $\int f_t\,dm\le1$, would even give $2/V$. This is not needed.
- **Uniformity in $\gamma$** comes from the choice of ball:
  - the left part $(xe^{-\tilde\rho},x]$ of the scale ball lies in the plateau, where $m=e^{H(0)}r$, so $V\ge\frac12e^{H(0)}x^2(1-e^{-2\tilde\rho})$;
  - meanwhile $\rho=e^{-H(0)}\tilde\rho$, so $e^{H(0)}$ cancels exactly between $4/V$ and $2\rho/t$;
  - nothing about $H$ outside $B_{r_1}$ is used, which is why no doubling is needed.
- **Constants.** With $\tilde\rho=\sqrt u/x$, both terms give $4/(x\sqrt u)$, and $1/(1-e^{-y})\le1+1/y$ gives $8/x^2$. At $x=r_1$ the bound is $16+4\sqrt2u^{-1/2}$.

### (3) Girsanov, the $0.9\gamma$ constants, and the conditions $\gamma\ge35$ and $\gamma\ge100$

- **Density.** Take $dW=\sqrt2\,d\beta$ and $\Phi=\frac12\log m$. Itô's formula gives $\frac12\int b\,dW=\Phi(W_t)-\Phi(x)-\int b'/2$.
  - So the Girsanov density is $\exp(\Phi(W_t)-\Phi(x)-\int V(W))$, with $V=b^2/4+b'/2$.
  - Stopping at the hitting time and localising is standard; use the continuous version of the density.
  - This gives (4.1), with prefactor $(m(r_1)/m(x))^{1/2}e^{(\gamma/2+1)t}$ times the free hitting density $d(2\sqrt\pi t^{3/2})^{-1}e^{-d^2/4t}$.
- **Lemma V.** $V(r_1+)=\frac12+\frac{-2-\gamma}2=-\frac\gamma2-\frac12$. The AM–GM minimiser lies left of $r_1$, so the bound $-(\gamma/2+1)$ holds on $(r_1,\infty)$.
- **(a)** On $(r_1,\infty)$, $|H'(r)|\le\gamma(r-r_1)$, with equality at $r_1$ (from $2r+1/r\ge2\sqrt2$).
  - This gives $(m(r_1)/m(x))^{1/2}\le e^{\gamma d^2/4}$.
  - Hence $\sup_x$RHS(4.1) at $t=\frac1{2\gamma}$ equals $(2/\sqrt\pi)e^{-1/4}e^{1/(2\gamma)}\gamma=0.8788e^{1/(2\gamma)}\gamma$.
  - This is $\le0.9\gamma$ already for $\gamma\ge21$; the constructor's $\gamma\ge35$ gives $0.8914\gamma$.
- **(b)** follows by the Markov property at time $w-\frac1{2\gamma}$ and Markov's inequality.
- **(c)** uses $\gamma\ge35$ through $t_0=d^2/6=0.0143\ge1/70$ (M1 is the only slip).
- **Where $\gamma\ge100$ is needed:** only in Lemma E (ratio $1.19\le1.5$), in Proposition A ($\gamma^{-1/2}\log\gamma\le0.461$, $\delta_0\le19\gamma^{-3/2}$) and downstream. Lemma W needs $\gamma\ge32$.
- **Numerics.** The independent numerics (§4) confirm (4.1) pointwise and all three $0.9\gamma$ statements up to $\gamma=10^4$.

### (4) Proposition A

- **Reduction.** $\tau=\tau_1+\sigma'$, independent, by the strong Markov property at $\tau_1$. By Fubini, $\mathbb E[(t-\tau)^{-1/2};\tau<t]=\mathbb E[G(t-\tau_1)]$.
  - $G\le\lambda^{-1/2}+g_\lambda$.
  - (g1) $\int g_\lambda=2\sqrt\lambda$.
  - (g2) The $L^1$ modulus of $y^{-1/2}\mathbf 1_{(0,\lambda)}$ is exactly $4\sqrt h$ for $h\le\lambda$; multiply by $\sup f_1\le0.9\gamma$ (Lemma H(c)).
  - (g3) follows from Lemma H(b) and Lemma E.
- **Use of Lemma W.** It enters only through windows of length $\delta_0$ for $\tau_1\in[t-\frac38-\varepsilon,t)$, where $s$ is bounded below. This is the correct way to use a bound of the form $(2/s)\sqrt{\mu/2\pi}(\eta+\delta_0)$. The oscillation term is $3.6\gamma\sqrt{\delta_0}\le15.7\gamma^{1/4}$. Apart from M2, everything is correct.
- **Other cases.** The case $r_1<r_0\le1$ and the unconditional bathtub bound $2\sqrt{0.9\gamma}\le1.9\sqrt\gamma$ are correct.
- **Numerics.** The left side is at most about $0.60\gamma^{1/4}$ (§4). So $25\gamma^{1/4}$ is about 40 times the true value, which is expected from the crude window argument.

### (5) Theorem P: decomposition and the hypotheses of Proposition C

- **$|x|\le r_1/2$.** Proposition C with $\delta=r_1/2\le r_1$, $t\ge1\ge\delta^2=\frac18$ and arbitrary $0\le\rho_0\in L^1$ gives $40\cdot8=320$. This is within its hypotheses.
- **$r_1/2<r\le r_1$, start $r_0\le r_1/2$.**
  - By symmetry, $D_t(r_0,r)=D_t(r,r_0)$, since $H(r_0)=H(r)=H(0)$.
  - $D_t(r,r_0)/2\pi$ is the solution at $|x|=r_0$ for the uniform law on the circle of radius $r$.
  - Proposition C applies after approximating by annuli, using continuity of $D$ (D1). Correct.
- **Start $r_0\in(r_1/2,r_1]$.** The Cauchy–Schwarz bound $q_u(x,y)\le\sqrt{q_u(x,x)q_u(y,y)}$ and Theorem K give $64+8\sqrt2\le76$.
- **Start $r_0>r_1$.**
  - Steps: the strong Markov property at $\tau_{r_1}$ (only $\tau<t$ contributes, by continuity of paths), Cauchy–Schwarz, $(16+4\sqrt2v)(64+8\sqrt2v)\le(40+8.5v)^2$ ($(32+8.5v)^2$ already suffices), and Proposition A.
  - Result: $(40+212.5\gamma^{1/4})/2\pi\le6.4+33.9\gamma^{1/4}$.
- **Unconditional form.** $(40+8.5(\sqrt2+1.9\sqrt\gamma))/2\pi\le8.3+2.6\sqrt\gamma$. Correct.

### (6) Corollary LB: reuse of the steps of Theorem A

- **Step 1.** The paper's Lemma capture(a) is applied with $\rho_+'=2\gamma^{-1/2}$ in place of $\sqrt w$.
  - Hypotheses: $\rho_+\le0.29$ and $\gamma\ge4$ hold.
  - $\mu'=0.4267\gamma\rho_+'-\sqrt2=0.8534\gamma^{1/2}-\sqrt2$, and $s\ge0.1w\ge1.2\gamma^{-1/2}\ge0.6/\mu'$.
  - The three error terms are as in the paper's proof of Theorem A with $\rho_+$ changed: (N3), the $e^{-320}$ term, and $e^{-\mu'\rho_+'/2}=0.42596$.
  - With (eq:P1)'s $0.34723$, the probability of the strip together with the layer is $\ge(1-0.34723)(1-0.49253)=0.33115$.
- **Step 2.** Theorem P′ applies with $K=2$, since $K\gamma^{-1/2}\le0.1$ and $t=T\ge1$.
  - The density bound is $342.2+1562.7\gamma^{1/4}$ on a layer of area $\le8.89\gamma^{-1/2}$.
  - The layer mass is $\le0.09819$ at $\gamma=4\cdot10^{20}$, and $0.09881$ at $3.9\cdot10^{20}$, so the threshold is essentially sharp for this argument.
- **Step 3.** $0.232/(107.73\,T^{1/2}\gamma^{-1/4})=2.152\cdot10^{-3}\gamma^{1/4}T^{-1/2}$. Lower semicontinuity and rotation invariance are used as in the paper. Correct.

### (7) Novelty

- **Method: standard.** Lemma R2 is the one-set on-diagonal estimate from the resistance-form literature, and the constructor says so (line 71). Examples:
  - the argument with $\psi(t)=\|f_t\|^2=p_{2t}(x,x)$ in the proof of the on-diagonal bound in Kumagai, Publ. RIMS 40 (2004), Prop. 4.1;
  - Barlow–Coulhon–Kumagai, Comm. Pure Appl. Math. 58 (2005), §3.1, which explicitly avoids volume doubling;
  - Telcs's one-set bound $p_{2n}(x,x)\lesssim R(x,A)/n+1/\mu(A)$.

  Its application here takes a few lines.
- **Result: new for this problem.** `prob:kernel` was posed by the project's own paper, and Theorem K answers it as stated.
  - It shows that the paper's paragraph after `prob:kernel` is wrong as a statement about standard tools ("Standard tools do not seem to give such bounds … not uniform in $\gamma$"). The resistance method needs only one ball, and there the measure is explicit.
- **The substantive new content** is Theorems P and P′ and Corollary LB:
  - the first $\gamma^{1/4}$ upper bound in the problem (the paper and KNRY have $C\gamma$);
  - the exact order $\gamma^{1/4}$ of the plateau supremum, which the paper states it does not prove.

  The combination of first passage, the Bessel window bound and the kernel bound is the route the paper sketched after `prob:kernel`. The work lies in Lemmas H and W and in Proposition A.
- **Search.** A web search today (KNRY's flat-top potential, radial $L^1\to L^\infty$ bounds, $\gamma^{1/4}$) found nothing beyond KNRY and the works listed in the constructor's §10.

## 4. Independent numerics (`code_hostile_B/`)

| script | what it tests | result |
|---|---|---|
| `constants_check.py` | every explicit constant in §§3–9 | all confirmed except the slips M1, M2 and M4 |
| `kernel_check.py` | $e^{H(0)}q_u(x,x)$ by eigendecomposition of a node-centred chain with trapezoid masses and geometric-mean conductances; $\gamma\in\{2,20,10^2,10^4,10^6\}$; $x\in\{0.05,0.2,0.5,r_1,r_1+\gamma^{-1/2},r_1+2\gamma^{-1/2}\}$; $u=10^{-7}$–$10^2$ | max ratio to the K/K′ bound: $0.241$ (at $\gamma=10^6$, $x=r_1$), $\le0.11$ for $\gamma=2,20$; at $\gamma=10^4$, $x=r_1$, it reproduces code_B: $49.47,\ 8.872,\ 3.861$ at $u=10^{-4},10^{-2},1$; spectral gap $28.34$ ($10^4$), $29.26$ ($10^6$) |
| `hitting_check.py` | Lemmas H and E: backward equation for $\mathbb P_x(\sigma\le t)$, BDF2 with sparse LU, all starts at once, no eigenvectors | $f/$RHS(4.1) $\le0.9989$ on resolved $(x,t)$; $\sup_xf_x(\frac1{2\gamma})=0.668,\,0.704,\,0.744,\,0.758\,\gamma$ for $\gamma=35,10^2,10^3,10^4$; $\sup_tf_1=0.549,\,0.451,\,0.452,\,0.471\,\gamma$; $\mathbb E_1\sigma=0.522,\,0.451,\,0.447,\,0.453\,\log\gamma/\gamma$; mass $1.00000$ |
| `prop_a_check.py` | Proposition A directly: density of $\tau_1$ from the backward equation of $R^2$ on a geometric grid, $f_1$ from the rim chain, product integration | worst $\sup_{t\ge1}$: $0.595\gamma^{1/4}$ ($\gamma=10^3$) and $0.604\gamma^{1/4}$ ($10^4$), at $\mathbb E\tau_1\approx1$; the spread of $\tau_1$ matches $2\sqrt2\,T\gamma^{-1/2}$ within 1% |
| `e2e_check.py` | Theorem P at the rim, via the exact identity $D_t(r_0,r_1)=\int D_{t-s}(r_1,r_1)\,\mathbb P_{r_0}(\tau\in ds)$ | worst $(1/2\pi)D_t$ over $t\ge1$ and the tested starts: $0.598$ ($\gamma=10^3$), $0.884$ ($10^4$); stated bounds $511$ and $660$ |

Caveats:
- **What these runs test.** For $\gamma\le10^4$ the arrival burst barely exceeds the equilibrium plateau: $(1/2\pi)D_\infty(r_1,r_1)=0.57$ at $10^3$ and $0.61$ at $10^4$. So these runs test the inequalities, not the asymptotic order $\gamma^{1/4}$.
- **Resolution.** In `kernel_check.py`, the values for $u\le10^{-6}$ at $\gamma\le100$ are not grid-converged (spacing $2\cdot10^{-3}$ against $\sqrt u=10^{-3}$). code_B's finer grid resolves them, and all are far below the bound.
- **Sharpness of (4.1).** The ratio to (4.1) approaches 1 only as $t,d\to0$, where the Girsanov bound is asymptotically sharp.

## 5. Conditional and numerical items

- **B-F (Lemma F)** is a [conjecture] with numerics.
  - The table (Talbot for $\gamma\le10^3$, de Hoog at $10^4$) matches `code_B/lemmaF_out*.txt`.
  - The Talbot garbage at $\gamma=10^4$ in `hitting_checks_out3.txt` is acknowledged (line 385).
  - The empty `lemmaF_out_1e4_a.txt` is the timed-out de Hoog run reported in line 395.
- **B-F2b** is [numerical], correctly; see M6 for the wording in §0 and §8.3.
- **B-L(ii)–(iii)** are [conjecture]. **B-G** is a [sketch], conditional on B-F (or B-F2b) and on B-L(ii)–(iii). Both labels are correct.
- **Dependencies.** None of these items is used by a [proved] claim:
  - Theorem P uses Theorem K, Lemmas H, E and W, Proposition A and the paper's Proposition C;
  - Theorem P′ adds K′, H$_a$ and A$_a$;
  - Corollary LB uses P′ and the machinery of the paper's Theorem A;
  - Corollary D uses Theorem P and `rem:route`.

## 6. Consequences for the paper (for the editor)

- Main.tex line 596 ("Standard tools do not seem to give such bounds", and the claim that doubling and Poincaré criteria are not uniform, offered as the reason): if the constructor's results are adopted, this should say that `prob:kernel` is answered by the one-ball resistance estimate. The same line's sketch ("such a bound should give $\sup_{t\ge1}\|P_t\|^{\rm rad}_{1\to\infty}\lesssim\gamma^{1/4}$") is proved only on the plateau and the boundary layer (Theorems P and P′); the global radial bound remains conditional (B-G).
- Main.tex line 204 ("We do not prove that the supremum … over $|x|<r_1$ is unbounded in $\gamma$"): Corollary LB proves this for radial data with $\gamma\ge4\cdot10^{20}$, and Theorem P gives the matching upper bound $O(\gamma^{1/4})$.
