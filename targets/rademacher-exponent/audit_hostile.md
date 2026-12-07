STATUS (2026-12-07, hostile auditor): COMPLETE — **no fatal error found**. Theorem A ($\kappa^*\le4$, with random constants) VALID;
dimension lemma (Lemmas 2.1, 2.2, Corollary 2.3) VALID; Lemmas 2.4, 2.5, 3.1–3.4, 4.3, Example 4.2, §3.7–3.8, §4.4 implications, §5
VALID; Lemma 4.1 VALID WITH FIXES (range of $n$); §1 table VALID WITH FIXES (notation); Lemma DL correctly tagged open.
Literature: no improvement of 6 found anywhere; $\kappa^*\le4$ is new as far as we can tell; Lemma 2.1 is known in substance.

# Hostile audit (with literature check) — constructor_A.md, target rademacher-exponent (N080 / P090-Q2)

Curated by Paata Ivanisvili

Version audited: `targets/rademacher-exponent/constructor_A.md` as of 2026-12-07 (its status line: "COMPLETE (sections 0–6)").
Source used for every comparison: the NNS TeX in `data/src/P090/` (`Rademacher_v2b.tex`, `appendices_inp_file_v1_3.tex`,
`section_Two-examples_v1_1.tex`, `section_Kahane_v1_2.tex`), and Nazarov's $L^2$ Turán lemma, `data/pdf/arch_paper.tex` l. 3491.
Independence: every verdict below was fixed before I opened `AUDIT.md` (the launcher's log; no technical content); I did not read
`blind_reconstruction.md`. Numerics: `code_audit/` (evidence only, single-threaded, about 26 KB in total).

## 1. Verdict table

| # | claim in `constructor_A.md` | its tag | verdict | fix (details: §2, §5) |
|---|---|---|---|---|
| 1 | Lemma 2.1: $\mu\{K\le\frac34d\}\le2e^{-c_0d}$ for $K=\sum_{j\le d}\lvert f_j\rvert^2$, $f_j$ orthonormal in $L^2_{\tt RF}$ | proved | VALID | recommended: attribution (§4) |
| 2 | Lemma 2.2 (dimension lemma): $\dim W_E<c_0^{-1}\log\frac6{\mu(E)}$, $W_E=1_{[0,\mu(E)/2)}(T_E)$ | proved | VALID | — |
| 3 | Corollary 2.3: $V_{E,b}=W_E+U_{E,b}$ replaces NNS §2.10, random constant included | proved | VALID | — |
| 4 | §3.1 parameters (P1)–(P3); §3.2 large sets, $D(\nu)\le2$ for $\nu\ge\frac9{10}$ | proved | VALID | typo in §3.2 (fix 3) |
| 5 | Lemma 3.1 (small shifts): $f\in\mathrm{Exp}_{\tt loc}(n,\tau,\varkappa)$, $\varkappa^2=\frac{4(n+1)}\mu\int_E\lvert f-b\rvert^2$ | proved | VALID | — |
| 6 | NNS Lemmas 2.1–2.3 (App. A–C) used verbatim with $n\asymp\log\frac1\mu$ | "verbatim" | VALID: no hidden relation between $n$ and $\mu$ | — |
| 7 | Lemma 3.2: one step under $(C_E)$, cost $e^{O(\log^2(12/\mu))}$, gain $\frac\mu{4n}$ | proved | VALID | — |
| 8 | Lemmas 3.3–3.4: long sections with $n\asymp\log\frac1\mu$ (needs (P2)) | proved | VALID | — |
| 9 | §3.7 recursion and **Theorem A** ($\kappa^*\le4$, random constants $\lVert b\rVert_\infty<\frac1{20}\lVert f\rVert_2$) | proved, audit pending | **VALID** | — |
| 10 | §3.8 corollaries: $\mu\{\lvert f-b\rvert<e^{-\lambda}\lVert f\rVert\}\le2e^{-c\lambda^{1/4}}$, $\int\lvert\log\lvert f-b\rvert\rvert^p\le(Cp)^{4p}$ | proved given A | VALID | — |
| 11 | §1 exponent budget: $6=2\cdot2+1+1$, total $\int_\mu^1n(x)^2\log\frac1x\frac{dx}x$ | re-derived | VALID WITH FIXES | notation (fix 2) |
| 12 | Lemma 2.4 ((F1)): $\le N$ frequencies $\Rightarrow\int_E\lvert f-b\rvert^2\ge\frac9{10}(\mu/A)^{2N+1}\lVert f\rVert_2^2$ | proved | VALID | — |
| 13 | Lemma 2.5: Lemma 2.2 sharp up to constants | proved | VALID | optional (fix 6) |
| 14 | Lemma 4.1: $(C_\tau)$ relaxed to $\mu(\bigcap_{k\le n}(E-kt))\ge\frac12\mu^A$, $t\in(0,\tau]$ | proved | VALID WITH FIXES | range of $n$ (fix 1) |
| 15 | Example 4.2: the naive choice of $\tau$ fails | proved | VALID | — |
| 16 | §4.4: DL $\Rightarrow\kappa^*\le3$; gain $\mu n^{-\alpha}$ per step $\Rightarrow3+\alpha$; concentric arcs (iv) | proved | VALID | — |
| 17 | Lemma 4.3: single-scale sets, $\Delta_{\ell/2}(E)\ge\frac\mu4$ (one step gains $\frac\mu8$) | proved | VALID | — |
| 18 | Lemma DL (doubling at cost $e^{O(\log^2)}$) | open | correctly tagged open; never used as proved | — |
| 19 | §4.3 (Cantor-type sets), §4.5 (what $\kappa^*=2$ needs) | heuristic | correctly tagged; the computation "polynomial doubling $\Rightarrow\kappa^*=2$" is right | optional (fix 6) |
| 20 | §5: $\lVert f_2\rVert\le\sqrt{2\delta/\mu}\lVert f\rVert$; near-extremals have $\gtrsim\log\frac1\delta/\log\frac2\mu$ frequencies | proved | VALID | state $c$ small (fix 4) |

**Fatal errors: none.** The only substantive defect (Lemma 4.1's range of $n$) is in a side result that Theorem A does not use.

## 2. Detailed checks

### 2.1 Lemma 2.1 (lower tail of $K=\sum_j|f_j|^2$) — VALID
Checked line by line.
- *Matrix identity.* With $B_{jk}=a^j_ke(k\theta)$, $f_j(\omega,\theta)=\sum_kB_{jk}\xi_k$, so
  $K=\sum_{k,\ell}H_{k\ell}\xi_k\xi_\ell$ with $H_{k\ell}=\sum_jB_{jk}\overline{B_{j\ell}}$, i.e. $H=B^{\mathsf T}\bar B$. Orthonormality of the
  $f_j$ in $L^2(Q)$ is $\sum_ka^j_k\overline{a^{j'}_k}=\delta_{jj'}$, i.e. $\bar BB^{\mathsf T}=I_d$. Hence $H^2=B^{\mathsf T}(\bar BB^{\mathsf T})\bar B=H$,
  $H^*=H$, $\operatorname{tr}H=\operatorname{tr}(\bar BB^{\mathsf T})=d$: a rank-$d$ orthogonal projection. Correct.
- *Reduction to a real form.* For real $x$, $x^{\mathsf T}Hx=x^{\mathsf T}(\operatorname{Re}H)x$ because $\operatorname{Im}H$ is antisymmetric. Correct, and the
  truncation $K_N=\xi^{\mathsf T}A_N\xi$, $A_N=\operatorname{Re}H_N$, is exact for the partial sums $S_Nf_j$.
- *Norms.* $\|A_N\|=\sup_{x\in\mathbb R^{2N+1},|x|=1}|x^*H_Nx|\le\|H\|=1$; $\|A_N\|_{HS}\le\|H_N\|_{HS}\le\|H\|_{HS}=\sqrt d$;
  $\mathbb E\xi^{\mathsf T}A_N\xi=\operatorname{tr}A_N=\sum_j\sum_{|k|\le N}|a^j_k|^2=d_N$, independent of $\theta$. Correct.
- *Hanson–Wright hypotheses* (Rudelson–Vershynin, ECP 18 (2013) no. 82, Thm 1.1: independent coordinates, $\mathbb EX_i=0$,
  $\|X_i\|_{\psi_2}\le K$, arbitrary fixed real matrix): satisfied for fixed $\theta$ by $X=(\xi_k)_{|k|\le N}$ with
  $K=\|\xi_1\|_{\psi_2}=(\ln2)^{-1/2}$; $A_N$ is deterministic once $\theta$ is fixed. The inequality is two-sided, so the lower-tail
  direction is covered (the passage from "$>t$" to "$\ge t$" is by continuity of the bound in $t$). For $0\le t\le d$:
  $\min(t^2/(K^4d),t/K^2)\ge t^2/(K_1d)$. Correct.
- *Integration in $\theta$ and limit $N\to\infty$.* $K_N\to K$ in $L^1(Q)$ (from $S_Nf_j\to f_j$ in $L^2(Q)$ and
  $||u|^2-|v|^2|\le|u-v|(|u|+|v|)$); $t_N=d_N-\frac34d-\eta\in[0,d]$ for large $N$; the bound $2\exp(-c(\frac d4)^2/(K_1d))=2e^{-c_0d}$ with
  $c_0=c/(16K_1)$ follows. Correct.
- *Remark after the lemma.* The pairs example gives rate $KL(\frac58\|\frac12)=0.0316$ at $\theta=0$; numerically the $\theta$-integrated
  tail $\mu\{K\le\frac34d\}$ has rate $-\frac1d\log\frac\mu2=0.117,\,0.059,\,0.040,\,0.034$ at $d=40,160,640,2560$, tending to $0.0316$
  (`code_audit/pairs_and_tails.out`). So $c_0\le0.0316$ for any proof that passes through Lemma 2.1 with the threshold $\frac34$. The
  Talagrand alternative is also fine ($x\mapsto\|B^{(N)}x\|$ is convex and 1-Lipschitz, $\mathbb E\|B^{(N)}\xi\|^2=d_N$).

### 2.2 Lemma 2.2 (dimension lemma) — VALID
- Trace step: $\sum_j\int_E|f_j|^2=\int_EK<\frac{\nu d}2$ (strict since $d\ge1$ and each term is $<\frac\nu2$). Lower bound
  $\int_EK\ge\frac34d\,\mu(E\cap\{K>\frac34d\})\ge\frac34d(\nu-2e^{-c_0d})$ uses only $K\ge0$. Algebra:
  $\frac34(\nu-2e^{-c_0d})<\frac\nu2\iff e^{-c_0d}>\frac\nu6\iff d<c_0^{-1}\log\frac6\nu$. Correct.
- Passage to the spectral subspace: for $0\ne g\in W_E$, $\int(\frac\nu2-\lambda)\,d\sigma_g(\lambda)>0$ because the integrand is $>0$ on the
  support $[0,\frac\nu2)$ of $\sigma_g\ne0$; so every finite-dimensional $W\subset W_E$ satisfies the hypothesis, hence
  $\dim W_E<c_0^{-1}\log\frac6\nu$ (in particular finite). For $g\perp W_E$, $\sigma_g$ lives on $[\frac\nu2,1]$. Correct.
- Hostile attempts: (i) Is the bound basis-independent? Yes, $K$ is the diagonal of the kernel of $P_W$. (ii) Does it survive "fuzzy"
  sets (weights $0\le\rho\le1$, which is what one gets after conditioning on finitely many signs)? Yes, same proof. (iii) Numerics
  (§3): across 7 families of sets the exact $\dim W_E$ never exceeds $6.84\log\frac1\nu$, and the adversarial "pairs" family shows
  the constant cannot be below $\approx7.6$ (natural log); no family suggests growth faster than $\log\frac1\nu$.

### 2.3 Corollary 2.3 versus what NNS §2.9–2.11 need — VALID
NNS §2.10 (TeX l. 857–916) builds $V_{E,b}=\widetilde V_E+U_{E,b}$, where $\widetilde V_E$ = span of the top-$m$ eigenvectors of $A_E$ (by
$|\sigma|$) and $U_{E,b}=\operatorname{span}\{P_{\tt RF}(1_Eb)\}$, and the only property used later (§2.11, displayed chain l. 963–969) is:
*for $g\in L^2_{\tt RF}\ominus V_{E',b}$ and $b_1=cb$, $\int_Q|g|^2\le\frac2{\mu(E')}\int_{E'}|g-b_1|^2$*, with $\dim V_{E',b}\le n$.
Corollary 2.3 has the same structure ($W_E$ in place of $\widetilde V_E$, the same one-dimensional $U_{E,b}$), and proves exactly that
property for every $c\in\mathbb C$: $\langle g,1_Ecb\rangle=\bar c\langle g,P_{\tt RF}(1_Eb)\rangle=0$, so
$\int_E|g-cb|^2=\int_E|g|^2+|c|^2\int_E|b|^2\ge\frac\nu2\|g\|^2$. The random constant $b$ enters only through the one extra dimension,
exactly as in NNS; the new bound therefore applies to NNS's $V_{E,b}$ (more precisely, to the modified $V_{E,b}$, which is all NNS
use). The count $\dim V_{E,b}\le\lfloor c_0^{-1}\log\frac6\nu\rfloor+1$ is right ($\dim W_E<x$ integer $\Rightarrow\dim W_E\le\lfloor x\rfloor$).

### 2.4 The NNS machinery with $n\asymp\log\frac1\mu$: no hidden dependence on $n$ — VALID
I re-read every step of NNS that involves $n$ and checked that no relation between $n$ and $\mu(E)$ is used, and recomputed each loss.

| NNS step (TeX) | where $n$ enters | needs on $n$ | loss per step with $n=n(\mu)\asymp\log\frac{12}\mu$, $\Delta=\frac\mu{2n}$ |
|---|---|---|---|
| §2.11 small shifts (l. 917–974) | $n+1$ shifts, $\dim V_{E',b}\le n$ | $n\ge d(\mu/2)$ (Lemma 2.2) | $\varkappa^2=\frac{4(n+1)}\mu\int_E$: $\log=O(\log\frac1\mu)$ |
| App. A, Lemma 2.1 (approx. spectrum) | $\delta=\frac1{8n(n+1)}$, Claim A.3 with $\Delta=\delta<1$ | any $n\ge1$ | $(Cn)^{4n}$: $\log=O(n\log n)=O(\log\frac1\mu\log\log\frac1\mu)$ |
| App. B, Lemma 2.2 (local approx.) | ODE of order $n_k\le n$; $M^{n}$; $\|\Phi\|\le(Cn)^{2n}\varkappa$ | $M>1$, $\frac1{M\tau}\in\mathbb N$ | $M^{2n}$ with $M\le\frac{16n}\Delta=\frac{32n^2}\mu$: $\log=O(\log^2\frac1\mu)$ |
| App. C, Lemma 2.3 (spreading) | $L^2$ Turán for $p^J-b$ ($\le n+1$ terms) on white intervals, $\gamma=\frac\Delta8$ or $\frac\Delta2$ | $\gamma<\frac12$ | $(C/\gamma)^{2n+1}$: $\log=O(n\log\frac n\mu)=O(\log^2\frac1\mu)$; total $(Cn^3/\Delta^2)^{2n+1}$ |
| §2.12 choice of $\tau$ (l. 996–1014) | union bound over $n$ shifts | none | gain $\frac\Delta2=\frac\mu{4n}$ |
| §2.13–2.14 long sections (l. 1039–1157) | $\Omega_1=\{m(E_\omega)>1-\frac1n\}$, $\mu(F)\le\frac{2\mu}n$ | $n\ge2$ and $n\gtrsim\log\frac n\mu$ (constructor: (P2)) | ratio $\frac3\mu$ |
| §2.15 iteration (l. 1159–1225) | $\mu\mapsto\mu+\frac\mu{4n}$ | none | $\sum_k\log^2\frac{12}{\mu_k}\le20C_2\log^4\frac{12}\nu$ |

Details verified: App. A uses only $n\ge1$ ($\delta\cdot8n^2<1$, $m(G)=\frac1{4\tau}$, $m(V_G)<\frac\tau4$); App. B's constants are
$(6\pi)^{n_k}$ and $C^n(Cn)^{2n}\le(C'n)^{2n}$, and $n_k\ge1$ always (the centre $\lambda_k$ lies in $\widetilde I_k$); App. C, case 1
($M_1\tau\le1$, $M\in[M_1,2M_1]$ with $\frac1{M\tau}\in\mathbb N$ exists because $[\frac x2,x]\ni$ an integer for $x\ge1$) and case 2
($M=\frac1\tau$, needs $\tau<1$, true since $\tau=s_0/n\le\frac1{2n}$, as $\Delta_s$ is even and 1-periodic) both give
$(Cn^3/\Delta^2)^{2n+1}$ (in case 2, $M=\frac1\tau<\frac{8n}\Delta$ keeps $M^{2n}$ within the same bound). The gain was re-derived in
both cases: case 1 ($\gamma=\frac\Delta8$) via the black/white estimate $m(J\cap(E_\omega+n\tau))\le n\tau+m(E_\omega\cap J)$, giving
$\mu(W\cap E^c)\ge\Delta-(\gamma+\frac nM)\ge\frac34\Delta$; case 2 ($\gamma=\frac\Delta2$, one interval) via $L\times\mathbb T\subset W$ for
$L=\{\omega:m((E_\omega+n\tau)\setminus E_\omega)>\frac\Delta2\}$, giving $\mu(W\cap E^c)\ge\frac\Delta2$. The set $\widetilde E=E\cup W$ depends only on $(E,n,\tau)$,
not on $g,b,\varkappa$, so the limit $\varkappa^2\downarrow\frac{4(n+1)}\mu\int_E|f-b|^2$ in Lemma 3.2 is legitimate. **Nothing in
Appendices A–C or §§2.11–2.15 costs more than $\exp(O(\log^2\frac1\mu))$ per step**, and the total is
$\log D(\mu)\lesssim\int_\mu^1n(x)^2\log\frac1x\frac{dx}x\asymp\log^4\frac1\mu$.

### 2.5 §3.1–3.2, Lemmas 3.1–3.4 and the recursion §3.7 — VALID
- §3.1: (P1) $d(\frac\nu2)=\lfloor c_0^{-1}\log\frac{12}\nu\rfloor+1\le(c_0^{-1}+1)\log\frac{12}\nu\le n(\nu)$ (as $\log12>1$); (P2) re-checked below;
  (P3) $n\le C_2L+1\le2C_2L$. §3.2 is NNS §2.8: $\{\phi_k\bar\phi_\ell\}_{k\ne\ell}\cup\{1\}$ is orthonormal in $L^2(Q)$, so
  $\|A_E\|^2_{HS}\le\mu-\mu^2\le0.09$, and $2|\langle f,1_Eb\rangle|\le2\|b\|_\infty\|f\|<\frac1{10}\|f\|^2$, giving $\int_E|f-b|^2\ge\frac12\|f\|^2$.
  Correct; the text has the typo "$2\|b\|_\infty\|f\|^2$" for "$2\|b\|_\infty\|f\|$".
- Lemma 3.1: $d(\cdot)$ is non-increasing, $\mu(E')\ge\frac\mu2$ by $(C_\tau)$ and a union bound over $k\le n$, so
  $\dim V_{E',b}\le d(\frac\mu2)\le n$ by (P1); the kernel argument ($n+1$ unknowns, $\le n$ constraints), Cauchy–Schwarz with
  $\sum|\alpha_k|^2=1$, and the change of variables $\int_{E-kt}|f_{kt}-b|^2=\int_E|f-b|^2$ (as $b$ does not depend on $\theta$) give
  $\|g\|^2\le\frac4\mu(n+1)\int_E|f-b|^2$. Correct.
- Lemma 3.2: $s\mapsto\Delta_s(E)=\mu(E)-\langle1_{E+s},1_E\rangle$ is continuous, $\Delta_0=0$; the least $s_0$ with
  $\Delta_{s_0}=\frac\mu{2n}$ exists; for $t\le\tau=s_0/n$, $\Delta_{kt}\le\frac\mu{2n}$ ($k\le n$) and
  $\mu(E\setminus(E-kt))=\Delta_{kt}(E)$; $(C_\tau)$ follows. The constant $(4C_6n^5/\mu^2)^{2n+1}(1+\frac{4(n+1)}\mu)$ is NNS's
  $(C_6n^3/\Delta^2)^{2n+1}$ at $\Delta=\frac\mu{2n}$; $\log L_1\le C_7\log^2\frac{12}\mu$ by (P3). Correct.
- Lemma 3.3: Bonami's bound $\|\sum u_k\xi_k\|_q\le\sqrt{q-1}\|u\|_2$ (real $u$, $q\ge2$), Minkowski in $L^{q/2}$ for real and imaginary
  parts, then Hölder with $s=\log\frac1\epsilon$: $\epsilon^{1-1/s}\cdot2s=2e\,\epsilon\log\frac1\epsilon$. Correct.
- Lemma 3.4: NNS §2.13 gives $\frac\mu2<\mathcal P(\Omega_1)\le2\mu$ using only $n\ge2$ (via $\int_0^1\Delta_t(E)dt=\int m(E_\omega)(1-m(E_\omega))d\mathcal P$);
  $(\mathrm I)\ge0.9025\cdot\frac\mu2\|f\|^2\ge0.45\mu\|f\|^2$; $2\int_F|b|^2\le\frac{\mu}{100n}\|f\|^2$; $2\int_F|f|^2\le\frac{8e\mu}n\log\frac n{2\mu}\|f\|^2\le\frac\mu{10}\|f\|^2$
  iff (P2). (P2) re-checked: at $(C_2,L)=(2000,2.59)$, $C_2L=5180$ versus $80e(L+\log(1.0002C_2)+\log L)=2423$; both partial
  derivatives positive; numerically the margin $n-80e\log\frac n{2\nu}$ is $\ge3448$ on a geometric grid of $(10^{-300},0.9)$
(`code_audit/bookkeeping.out`). Correct.
- §3.7: $\psi$ increasing ($x/n(x)$ increasing since $n$ is non-increasing), $\psi(x)\le\frac98x$; the three cases combine because
  $\widetilde L\ge\frac3\nu>2$ and $D\ge1$; $\log^2\frac{12}{\mu_k}=\frac{4n(\mu_k)}{\mu_k}(\mu_{k+1}-\mu_k)\log^2\frac{12}{\mu_k}\le80C_2\int_{\mu_k}^{\mu_{k+1}}\log^3\frac{12}x\frac{dx}x$
  (uses $x\le\frac54\mu_k$ and $\log\frac{12}{\mu_k}\le2\log\frac{12}x$); $\int_\nu^{1.13}\log^3\frac{12}x\frac{dx}x\le\frac14\log^4\frac{12}\nu$. Correct.
  Numerically the sum is $0.05\times20C_2\log^4\frac{12}\nu$ for $\nu=10^{-1},\dots,10^{-9}$, i.e. exactly of order $\log^4$
  (`code_audit/bookkeeping.out`). The a-priori finiteness of $D(\nu)$ is not needed: the recursion terminates after finitely many
  steps at $D(\frac9{10})\le2$.

### 2.6 Theorem A and §3.8 — VALID
The proof of Theorem A is complete given NNS Lemmas 2.1–2.3 (source) and Hanson–Wright (published). §3.8: $E=\{|f-b|<t\}$ gives
$\mu\{|f-b|<t\}\le2\exp(-(2\log\frac1t/C)^{1/4})$; $\int_0^\infty p\lambda^{p-1}2e^{-c\lambda^{1/4}}d\lambda=8pc^{-4p}\Gamma(4p)\le(Cp)^{4p}$;
$\sup_{u\ge1}u^{-2}\log^pu=(\frac p{2e})^p$. Correct. The Kahane application (NNS §3) uses only $p=1$, so it is unaffected.

### 2.7 Lemma 2.4 (few frequencies) — VALID
Nazarov's Lemma 3.3 (arch_paper l. 3491): order $n$ (= number of terms), exponent $n-\frac12$ on the $L^2$ norm, $e\subset I$ measurable.
$p_\omega=f(\omega,\cdot)-b(\omega)$ has $\le N+1$ terms, so the squared exponent is $2N+1$; $\|p_\omega\|^2_{L^2(0,1)}\ge(\frac{19}{20})^2\|f\|^2$;
Jensen for $x^{2N+1}$. Correct.

### 2.8 Lemma 2.5 (sharpness of the dimension lemma) — VALID (the constant can be improved a lot)
Min–max transfer from the compression to $W_E$ (if the compression to $\operatorname{span}\{\phi_1..\phi_N\}$ has $m$ eigenvalues
$<\frac\nu2$ then $\dim W_E\ge m$, else $U\cap W_E^\perp\ne0$) is correct; $|\hat1_T(m)|^2=\frac1{\pi^2m^2}$ ($m$ odd), $\sum_{m\text{ odd}}m^{-2}=\frac{\pi^2}8$ gives
$\operatorname{tr}G^2\ge\frac N2-C\log(N+1)$; the counting $\#\{\lambda>\frac34\}\le\frac43\operatorname{tr}G$, $\#\{\lambda\in[\frac14,\frac34]\}\le\frac{16}3\sum\lambda(1-\lambda)$ is
right. Exact counts (`code_audit/te_eigencount.out`, family (a)): $\dim W_E=2,3,3,4,5$ for $N=4,6,8,10,12$ (bound $N/3$ minus logs).
Stronger examples (evidence, §3): the NNS example $X\times\{|\theta|\le\ell/2\}$ with $m=2N+1$ frequencies gives
$m-4\le\dim W_E\le m-1$, and between $m/4$ and $m/2$ eigenvalues even below $\nu^3$, i.e. the count stays $\asymp\log\frac1\nu$ for
the thresholds $\nu^2,\nu^3$ (relevant to the heuristic "$n\gtrsim\log\frac1\mu$ is forced" of §4.5, which Lemma 2.5 alone only supports
at threshold $\frac\nu2$); the pairs family gives $\dim W_E/\log\frac1\nu\to1/KL(\frac34\|\frac12)=7.65$.

### 2.9 Lemma 4.1 — VALID WITH FIXES
The Exp$_{\tt loc}$ part is correct for every $n\ge n_A(\mu)$. The constant part is correct only for
$n_A(\mu)\le n\le2AC_2\log\frac{12}\mu$. The parenthetical "(for larger admissible $n$ use $n=n_A(\mu)$)" does not work: the hypothesis
$\Delta_{n\tau}(E)\ge\mu^A$ refers to the given $n$, and replacing $n$ by $n_A<n$ changes $\Delta_{n\tau}$ to $\Delta_{n_A\tau}$, about
which nothing is assumed (rescaling $\tau$ instead would need $(C_{\tau'})$ for $\tau'>\tau$, also not assumed).
**Fix:** state the lemma for $n_A(\mu)\le n\le2AC_2\log\frac{12}\mu$ (non-empty), or keep all $n\ge n_A$ with the constant
$\exp\bigl((2n+1)(C+3\log n+2A\log\frac1\mu)+\log\frac{4n+5}{\mu^A}\bigr)$. Also "$C_A$" can be an absolute constant ($\log A\le A$).
Lemma 4.1 is not used in Theorem A.

### 2.10 Example 4.2 — VALID; Lemma 4.3 — VALID
- Example 4.2: (a) $(G+s)\setminus G\subset\mathbb T\setminus G$ and $\frac{\pi\eta}2\le\eta\mu$ iff $\eta\le1$; (b) the progression
  $x_0+k\alpha$ ($0\le k\le n$, $\alpha=\{qt\}\in[\frac2n,\frac\eta2)$) has gaps $<\frac\eta2$ and covers $[x_0,x_0+2]\supset[j,j+\frac\eta2)$; the
  consequence $\tau<\frac2{nq}$ follows from $t=\frac2{nq}$. The "two steps suffice" remark ($\le\frac{1}{0.9025\pi}<\frac{1.2}\pi$) is right.
- Lemma 4.3: for $t\le\tau=\frac\ell{2n}$ each arc $I$ contributes $|I|-nt\ge\frac{|I|}2$ to $\bigcap_{k\le n}(E_\omega-kt)$, so $(C_\tau)$ holds;
  $(a+L,a+L+\frac\ell2]\subset(E_\omega+\frac\ell2)\setminus E_\omega$ (as $L\ge\ell$ and the next gap is $\ge\ell$), disjoint over arcs, and
  $m(E_\omega)\le2\ell N_\omega$ give $\Delta_{\ell/2}(E)\ge\frac\mu4$. Correct.

### 2.11 Lemma DL and its implications — tagging correct
DL is correctly tagged **open**; nothing in the file uses it as proved. DL $\Rightarrow\kappa^*\le3$: at most
$\frac{\log(1/\mu)}{\log(1+c)}+1$ applications, each $\le A\log^2\frac2\mu$; correct. Gain $\mu n^{-\alpha}$ per step $\Rightarrow\kappa^*\le3+\alpha$:
$\int n^{1+\alpha}\log\frac1x\frac{dx}x\asymp\log^{3+\alpha}$; correct. Evidence (iv) (concentric doubling of the arc,
$\sin4\pi u\le2\sin2\pi u$ on $[0,\frac18]$, ratio $\le2^{4N+1}\le\mu(E_N)^{-2}$) is correct. §4.3 is honestly tagged [heuristic] and is
not used anywhere. §4.5's "polynomial-cost doubling $\Rightarrow\kappa^*=2$" ($\sum_j\log\frac{2}{2^j\mu}\approx\frac{\log^2(1/\mu)}{2\log2}$) is correct.

### 2.12 Section 5 — VALID
$W_E$ is $T_E$-invariant, so the cross terms vanish and $\int_E|f|^2\ge\frac\mu2\|f_2\|^2$; hence $\|f_2\|\le\sqrt{2\delta/\mu}\|f\|$. The
frequency count from Lemma 2.4 ($b=0$): $\frac9{10}(\mu/A)^{2N+1}\le\delta$ forces $N\ge\frac{\log(0.9/\delta)}{2\log(A/\mu)}-\frac12$; for
$\delta\ge(\mu/A)^2$ the claimed bound $c\log\frac1\delta/\log\frac2\mu$ is $<1$ for small $c$ and holds trivially. Correct (the constant $c$
must be taken small).

### 2.13 Section 1 bookkeeping — VALID (notation fix)
Re-derived: $\log D\asymp\sum_{\rm steps}n\log\frac n\Delta$ with $\Delta\asymp\frac\mu n$ and $\asymp n$ steps per doubling, i.e.
$\log D\lesssim\int n^2\log\frac1x\frac{dx}x$; with $n\asymp\log^2$ this is $\log^6$ (NNS: $2\cdot2+1+1$), with $n\asymp\log$ it is $\log^4$.
In the table of §1 the entries "$e^{\log^2\log\log}$", "$e^{\log\log\log}$" should read $\exp(O(\log^2\frac1\mu\log\log\frac1\mu))$ and
$\exp(O(\log\frac1\mu\log\log\frac1\mu))$.

## 3. Independent numerics (evidence only)

Exactness device: if $E$ depends only on the signs $(\xi_k)_{k\in F}$, $|F|=m$, then $\langle T_E\phi_k,\phi_\ell\rangle=\nu\delta_{k\ell}$ whenever $k$
or $\ell\notin F$, so $T_E=G\oplus\nu I$ with the $m\times m$ matrix $G_{\ell k}=\mathbb E[\xi_k\xi_\ell\int_{E_\omega}e((k-\ell)\theta)d\theta]$ and
$\dim W_E=\#\{\text{eigenvalues of }G<\frac\nu2\}$ **exactly** (sections are unions of arcs or of grid cells; cell integrals are exact).
Code: `code_audit/te_eigencount.py` (output `te_eigencount.out`, 13 s), `code_audit/pairs_and_tails.py` (output `pairs_and_tails.out`),
`code_audit/bookkeeping.py` (output `bookkeeping.out`: (P2) and the §3.7 sum).

| family | $m$ | $\nu$ range | $\dim W_E$ | max $\dim W_E/\log\frac1\nu$ |
|---|---|---|---|---|
| (a) Lemma 2.5, $X_N\times[0,\frac12)$ | 4–12 | $3\cdot10^{-2}$–$1.2\cdot10^{-4}$ | 2–5 | 0.62 |
| (b) NNS example, arc $\ell=0.2,0.05$ | 5–13 | $6\cdot10^{-3}$–$6\cdot10^{-6}$ | $m-4$ to $m-1$; $m/4$ to $m/2$ below $\nu^3$ | 0.92 |
| (c) sublevel sets $\{|S|^2\le s\}$ | 8–12 | $10^{-1}$–$6\cdot10^{-3}$ | 1 | 0.44 |
| (d) superlevel sets $\{|S|^2>L\}$ (NOTE §5) | 10–12 | $5\cdot10^{-2}$–$2.5\cdot10^{-4}$ | 0–10 | 1.33 |
| (e) random arcs | 8–12 | $10^{-1}$–$10^{-3}$ | 0 | 0 |
| (f) pairs, $E=\{K_W\le s\}$ (grid, $d\le6$) | 8–12 | $8\cdot10^{-2}$–$4.5\cdot10^{-3}$ | $d$ | 2.05 |
| (f') pairs, closed form, $d\le640$ | $2d$ | down to $6\cdot10^{-92}$ | $d$ | 6.83 (limit $1/KL(\frac34\|\frac12)=7.65$) |
| (g) Cantor-type $X_r\times G$ | 11–13 | $7\cdot10^{-2}$–$2\cdot10^{-2}$ | 0 | 0 |

Observations. (1) In every family $\dim W_E=O(\log\frac1\nu)$, as Lemma 2.2 asserts; the largest ratio found is $\approx7$ (pairs
family, where $T_E$ is block diagonal with $2\times2$ blocks $\begin{pmatrix}\nu&\beta\\\beta&\nu\end{pmatrix}$,
$\beta=\mathbb E[1_E\frac Sd\cos2\pi\theta]\ge(1-\frac sd)\nu$, so $\dim W_E=d$ for $s<\frac d2$, while $\nu\approx e^{-0.131d}$). Hence the best
constant in Lemma 2.2 is at least $\approx7.6$ (natural logarithm). (2) For the superlevel sets of NOTE §5, the NNS-type count
$\|A_E\|_{HS}^2/(\nu/2)^2$ is 34–285 while the true $\dim W_E$ is 0–10: the HS counting is far from the truth, as the constructor says.
(3) The lower tail of Lemma 2.1 for the pairs subspace has rate tending to $0.0316$. Random subspaces ($m=12$, $d\le8$, worst of the
trials) give tails of the same order as the pairs subspace at comparable $d$ ($0.12$ at $d=8$ versus $0.11$ at $d=10$); at such small
$d$ the bound $2e^{-0.0316d}>1$ is vacuous, so this is only a sanity check. (4) (P2) holds with margin $\ge3448$, and the §3.7 sum is
a constant fraction ($0.05$) of the constructor's bound $20C_2\log^4\frac{12}\nu$ for $\nu=10^{-1},\dots,10^{-9}$.

## 4. Literature

### 4.1 Searches done (2026-12-07)
- All works citing NNS 2014 in two open citation indexes (20 and 26 records); the union is about 30 distinct works.
- arXiv API queries on titles, abstracts and comments, sorted by date: "Rademacher Fourier series"; Nazarov AND Nishry AND Sodin;
  Rademacher AND "distributional inequality"; "random Fourier series" AND logarithm AND integrability; log-integrability. The only
  relevant hits are NNS (arXiv:1301.0529) and NNS 2016 (arXiv:1507.02340).
- General web searches for an improved exponent ($\log^4$, $(Cp)^{4p}$, "log-integrability Rademacher Fourier series exponent").
- Full TeX sources of 15 citing or related arXiv papers (downloaded to `/tmp`, not stored in the repository) grepped for the exponent.

### 4.2 Status per main claim

| claim | status | evidence |
|---|---|---|
| Theorem A, $\kappa^*\le4$ (any improvement of 6) | **NEW as far as we can tell** | No citing work improves 6. Every quantitative user quotes 6: NNS 2016 (Ann. Fac. Sci. Toulouse; arXiv:1507.02340: $(Cp)^{6p}$, $e^{-c\lambda^{1/6}}$), Nishry's thesis (arXiv:1310.7542: "the power 6 on the RHS is (probably) not the best possible", and not below 2), Do–Nguyen–Vu (arXiv:1507.04994: $(C_1p_0)^{6p_0}$), Do (arXiv:1905.02101: $(Cp)^{6p}$), Li–Wang–Yao–Ye (arXiv:2012.07453: $(C_0p)^{6p}$, hence $\log^6$ terms in their Nevanlinna-type inequalities), Kawada (arXiv:2610.11324, unrefereed 2026 preprint: $(C_{\rm NNS}p)^{6p}$). |
| Lower bound $\kappa^*\ge2$ | KNOWN (NNS §4) | no improvement found |
| Lemma 2.1 (lower tail of $K$) | **KNOWN in substance** | For fixed $\theta$ it is the lower half of the concentration of $\|B\xi\|$ around $\sqrt d$: Hanson–Wright (Ann. Math. Statist. 42 (1971); modern form Rudelson–Vershynin, ECP 18 (2013) Thm 1.1); for real subspaces it is the Tao–Vu "projection lemma" (Random Structures Algorithms 28 (2006) 1–23) and Rudelson–Vershynin's Cor. 3.1 (distance to a subspace); for complex $B$ it follows from Talagrand's convex-distance inequality (Publ. Math. IHÉS 81 (1995)). The $\theta$-average and the passage to infinite series are routine. |
| Lemma 2.2 / Cor. 2.3 (dimension lemma for $T_E$) | method standard; **statement and use in the NNS scheme NEW as far as we can tell** | the trace (kernel-diagonal) argument is standard; NNS §2.9 and Nishry's thesis use the Hilbert–Schmidt count, and no later work revisits that step |
| Lemma 2.4 ((F1), few frequencies) | PARTLY KNOWN | immediate corollary of Nazarov's $L^2$ Turán lemma (St. Petersburg Math. J. 5 (1994)); not found stated explicitly |
| Lemma 2.5, §4 (Lemma 4.1, Example 4.2, Lemma 4.3, DL $\Rightarrow\kappa^*\le3$), §5 | NEW as stated (elementary, technical) | — |
| Lemma DL | OPEN; not found anywhere | — |

Other works checked. Citing works that use NNS only qualitatively, with no exponent: Yakir (arXiv:2011.06234), Nguyen–Vu
(arXiv:1711.03615), Kabluchko–Sartori–Wigman (arXiv:2102.11689, uses NNS Cor. 2.2), Klurman–Lamzouri–Munsch (arXiv:2306.07156),
Nishry–Paquette (arXiv:2403.19380), Dostoglou–Valettas (arXiv:2510.08717), Michelen–Yakir (arXiv:2511.21455), Angst–Poly
(arXiv:1912.09928), and Bober–Klurman–Shala (arXiv:2510.06161, who prove log-integrability for their own polynomials). Hayman–Lingham's
problem book (arXiv:1809.07200) lists Kahane's question (Problem 7.6) as solved by NNS and records no exponent problem. Kabluchko–Zaporozhets
(Ann. Probab. 2014; zeros via anti-concentration at interior points), Buckley–Nishry–Peled–Sodin (Gaussian hole probabilities, 2018)
and Mahola–Filevych (value distribution of random entire functions, 2010–2012) are not among the citing works found, and their topics
contain no NNS-type distributional inequality with an exponent. I did not re-read these three in this audit.

### 4.3 Remarks
- *Hanson–Wright for Rademacher chaos.* Rademacher signs are bounded, hence sub-Gaussian, and the quadratic form in Lemma 2.1 is a
  degree-2 Rademacher chaos plus its diagonal; no special version is needed. Only the lower tail at deviation $\frac d4$ is used,
  where $\|A\|_{HS}^2\le d$ and $\|A\|\le1$ give the rate $e^{-c_0d}$.
- *Turán-type lemmas.* The order $(C|J|/|E|)^{n-1}$ for $n$-term exponential sums is sharp up to the value of $C$: for example
  $p(\theta)=(e(\theta)-1)^{n-1}$ on $|\theta|\le\delta$ gives the ratio $(\pi\delta)^{-(n-1)}$. So a sharper Turán constant cannot change $\kappa$.
  The per-step cost $\exp(\Theta(n\log\frac1\mu))$ is intrinsic to the spreading step, and the remaining loss is the number of steps per
  doubling. This is consistent with the constructor's diagnosis (DL).
- *Downstream (not checked in detail).* Results that use NNS only through $(Cp)^{6p}$ (e.g. the $\log^6$ terms in Li–Wang–Yao–Ye, and
  $e^{-c\lambda^{1/6}}$ in NNS 2016) would improve to the exponent 4 if Theorem A stands.

## 5. Required fixes

Mandatory (all minor; none affects Theorem A):
1. **Lemma 4.1.** Restrict to $n_A(\mu)\le n\le2AC_2\log\frac{12}\mu$, or keep every $n\ge n_A(\mu)$ with the explicit $n$-dependent constant
   $\exp\bigl((2n+1)(C+3\log n+2A\log\frac1\mu)+\log\frac{4n+5}{\mu^A}\bigr)$. Delete the parenthetical "(for larger admissible $n$ use
   $n=n_A(\mu)$)", which is wrong (§2.9). $C_A$ may be replaced by an absolute constant.
2. **§1 table.** Replace "$e^{\log^2\log\log}$" by $\exp(O(\log^2\frac1\mu\log\log\frac1\mu))$ and "$e^{\log\log\log}$" by
   $\exp(O(\log\frac1\mu\log\log\frac1\mu))$.
3. **§3.2 typo.** "$-2\|b\|_\infty\|f\|^2$" should be "$-2\|b\|_\infty\|f\|$" (then $<\frac1{10}\|f\|^2$ since $\|b\|_\infty<\frac1{20}\|f\|$).
4. **§5.** State that $c$ is a small absolute constant (the frequency bound is trivial for $\delta\ge(\mu/A)^2$).

Recommended:

5. **Attribution of Lemma 2.1.** Say that for fixed $\theta$ it is the lower half of the Tao–Vu projection lemma (Rudelson–Vershynin
   Cor. 3.1; Talagrand for complex subspaces), and that the new content is its use, via the trace argument, for the spectral subspace
   of $T_E$.
6. **Lemma 2.5 and §4.5.** Lemma 2.5 supports "$n\gtrsim\log\frac1\mu$ is forced" only at the threshold $\frac\nu2$. For the heuristic
   at thresholds $\nu^A$, cite the NNS example, whose counts stay $\asymp\log\frac1\nu$ below $\nu^2$ and $\nu^3$ (§3, family (b)), or
   prove a threshold-robust version. Optionally record that the best constant in Lemma 2.2 is at least $1/KL(\frac34\|\frac12)\approx7.6$
   (pairs family), and that $c_0\le KL(\frac38\|\frac12)\approx0.0316$ for the threshold $\frac34$ in Lemma 2.1.
