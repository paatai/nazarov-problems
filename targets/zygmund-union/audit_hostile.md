# Hostile audit (with literature duty) — zygmund-union (P005-Q3 / N132)

Auditor role: hostile referee (protocol `targets/ROLES.md`). Audited versions: `constructor_A.md` (430 lines, Dec 7 00:59) and
`NOTE.md` ledger C1–C9 (74 lines, Dec 7 00:58); code in `code_A/` read. Third-party sources were fetched into `/tmp/zu_audit/` only
(never into the repository): Nazarov's English draft `paper.tex` (5506 lines, dated 28/DEC/1992), Nazarov's 1995 preprint
`logp.tex` (387 lines, archived copy), O. Kovrijkine's 2000 PhD thesis (PDF). Line numbers "l." refer to `paper.tex` unless
prefixed by "cA l." (= `constructor_A.md`). AFAWCT = as far as we can tell.

**Status: COMPLETE** (numerical checks in §7; scripts in `code_audit/`).

---------------------------------------------------------------------------------------------------------------------------

## 1. Summary

- **No fatal error found.** Every claim tagged [proved] in `constructor_A.md` survives a line-by-line check. Required fixes are
  minor and fully specified in §6: monotone envelopes in Corollary A2 / Lemma X / Lemma S (F1); a uniform-in-$R$ form of the
  constant of N93 Theorem 3.6 in A4 (F2); the underspecified "star blocks" example in A4 (F3); wording of eigenvalue counts in
  A7.1 (F4); and three ledger fixes in `NOTE.md` (F5: C8 is wrong as written; F6: C3 and C6 "modulo" lists incomplete).
- **Every cited N93 statement matches the draft** (§3), including the "extra input" of A6 (the set $\tilde E'$ of Corollary 3.5′
  is exactly $\tilde E\cap\bigcup\{\text{white }J\}$, or the whole period in the branch $M\tau>1$). One harmless typo in the draft
  (l. 3876) is noted; the constructor already reads that branch correctly.
- **Literature.** The problem (S)/(W) for general unions is **still open AFAWCT** (no work treating unions of two $R<\infty$
  spectra uniformly in $E$ was found). However three precedents change the novelty picture:
  (i) N93 itself, §3.5 (l. 4265–4500), runs exactly the fibred Hilbert–Schmidt scheme of A3/A4 on the real line (partition
  $\Sigma=\bigcup\Sigma_j$ with bounded cross-fibre multiplicity $\tilde R(\Sigma)$, condition (3.4); fibre-wise lower bound; HS
  bound $\|Q_E\|_{HS}^2\le\tilde R(\Sigma)\mu(E)$; bad subspace; Corollary 3.5; iteration);
  (ii) Kovrijkine's 2000 thesis, §1.4.3 Lemma 5, proves on the circle the case $\operatorname{spec}f\subset\bigcup_{m=0}^{M}(\Lambda'+m)$
  (consecutive shifts) with a constant depending on $(\mu(E),R,M)$ — so $\Lambda_1\cup(\Lambda_1+r)$ for a **fixed** $r$ is known;
  (iii) Nazarov's 1995 preprint states a "Main lemma" that is Proposition A2 with the bad-subspace hypothesis given by the HS count.
  Consequently: A2 is known in essence; A3 is new only in its **uniformity in the shifts**; A4 (anchored unions, two Hadamard
  sequences for any ratio $q_0>1$) is new AFAWCT (only the qualitative fixed-$E$ statement is classical); A1.3, A5, A6, A7.1 are
  new AFAWCT (A1.3 by a standard gluing technique; A5 by a variant of Zygmund's classical 1948 cluster argument).

## 2. FINAL VERDICT per claim

| Claim | Verdict | Novelty (details §5) |
|---|---|---|
| A0 (a) $\Lambda(4)$, (b) large sets, (c) bathtub, (d) two-term and $J$-term Turán | VALID | elementary / known ((d) from N93 Thm 1.4) |
| A1.1, A1.2 (finite sets, anti-concentration) | VALID | routine |
| A1.3 (W) for all pairs ⇔ (S) (super-lacunary gluing) | VALID | NEW AFAWCT (standard gluing technique) |
| A2 Proposition (bad-subspace hypothesis (H) ⇒ bound) | VALID | KNOWN in essence: N93 proof of Thm 3.6 + Nazarov 1995 "Main lemma" |
| A2 Corollary ((S) ⇔ Lemma K ⇔ Lemma X) | VALID WITH FIXES (F1) | new reformulation, routine |
| A3 ($J$ translates of one $\Gamma\in\mathcal Z_R$, uniform in shifts) | VALID | mechanism KNOWN (N93 §3.5; Kovrijkine 2000 Lemma 5 = consecutive shifts, fixed $r$); uniformity in the shifts NEW AFAWCT |
| A4 (anchored unions; two Hadamard sequences, any $q_0>1$) | VALID WITH FIXES (F2, F3) | NEW AFAWCT (qualitative version classical; mechanism of N93 §3.5) |
| A4′ ($\le T$ heavy cross differences) | VALID | NEW AFAWCT |
| A5 (fixed $E$: bound off an explicit finite frequency set) | VALID (constant improvable, F8) | NEW AFAWCT as stated; technique classical (Zygmund 1948) |
| A6 ($k$ arcs and periodizations, uniform in spectra) | VALID | NEW AFAWCT |
| A6-arc (arcs by doubling; one-step remark (iv)) | VALID | NEW AFAWCT |
| A7.1 (Lemma S ⇔ Lemma K; (a)–(d); (S) ⇔ $\sup_k\mathcal C_k(m)<\infty$) | VALID WITH FIXES (F4 wording) | NEW AFAWCT (routine operator theory + bathtub) |
| A7.4 bullets tagged [proved] (Sidon example, energy bound) | VALID | — |
| Ledger `NOTE.md` C1–C9 | C1, C4, C7, C9 consistent; C5 with F1; C2 consistent; **C3, C6 need F6; C8 must be corrected (F5)** | — |

---------------------------------------------------------------------------------------------------------------------------

## 3. Cited statements checked against the draft

- **Theorem 1.4** (l. 1114–1126): $\|p\|_W\le(14/\mu(E))^{n-1}\sup_E|p|$ for $p=\sum_{k\le n}c_kz^{m_k}$, distinct $m_k\in\mathbb Z$,
  $E\subset\mathbb T$ measurable. MATCHES A0(d).
- **Definition of $EP^n_{\rm loc}(\tau,\kappa)$** (l. 2916–2926): for every $t\in(0,\tau)$ there are $a_k(t)$, $\sum|a_k|^2=1$, with
  $\|\sum a_kf_{kt}\|\le\kappa$. Measurability of $t\mapsto a_k(t)$ is not assumed; the draft handles it (l. 3096–3098: by continuity
  of shifts the $a_k$ may be taken piecewise constant). So A2/A6/A6-arc need not select $a_k(t)$ measurably. MATCHES.
- **§3.2 approximation and its periodic validity** (l. 3374–3480; l. 3796–3824): for $f\in EP^n_{\rm loc}(\tau,\kappa)$ there are
  $\lambda_1,\dots,\lambda_n$ and $\Phi\ge0$, $\|\Phi\|\le\{200(n+1)\}^{2n}\kappa$, with $|f-p_J|\le M^n\Phi$ on every interval $J$ of
  length $\le M\tau$ ($M\ge1$), $\Phi$ independent of $J$; periodic version for 1-periodic $f$. MATCHES A6-arc (cA l. 287–291).
- **Lemma 3.3** (l. 3491–3502): $\|p\|_{L^2(I)}\le\{A\mu(I)/\mu(e)\}^{n-1/2}\|p\|_{L^2(e)}$. MATCHES A6-arc.
- **White/black construction** (l. 3520–3600): intervals of length $M\tau$, $J$ white iff $\mu(J\setminus E)\ge\gamma\mu(J)$;
  $E_w$, $E_b$ = parts of $E$ in white/black intervals (l. 3598–3599); ($**$) bounds $\int_{\bigcup\text{white}}|f|^2$.
  **Lemma 3.4** (l. 3611–3637, needs $\gamma<1/2$). **Corollary 3.5** (l. 3639–3690): $\gamma=\nu/(8\mu(E))\le1/8$,
  $M=8n\mu(E)/\nu>1$, and "as $E'$ one can take the set $E_w$" (l. 3658–3660). Hence $\tilde E'=\tilde E\cap\bigcup\{\text{white }J\}$.
  MATCHES the "extra input" of A6 (cA l. 244–247).
- **Periodic corrections** (l. 3836–3877): (c) $1/(M\tau)\in\mathbb N$; if $M\tau\le1$ take $M'\in[M,2M]$ with $1/(M'\tau)\in\mathbb N$
  (Lemma 3.4 still gives $\mu(E_w)\ge\nu/2$ since $M'\ge M$; ($**$) loses a factor absorbed in $A'''$); if $M\tau>1$ take
  $M'=1/\tau$: every period is one white interval and $\int_0^1|f|^2\le(A'''n^3\mu_{\rm per}(E)^2/\nu^2)^{2n}(\tilde\kappa^2+\kappa^2)$.
  *Draft typo:* l. 3876 says "we can simply take $E'=\mathbb R\setminus E$"; the displayed inequality is over the full period, so
  it should read $E'=E$ (then $(\mathbb R\setminus E)\cup E'$ is everything and $\mu(E')\ge\nu$). Harmless; cA l. 247 and A6-arc
  remark (iv) use the correct reading.
- **Circle reformulation, Corollary 3.5′** (l. 3879–3900): $f_{kt}(z)=f(e^{2\pi ikt}z)$; hypotheses $\mu(\tilde E\setminus e^{2\pi in\tau}\tilde E)=\nu$,
  $f\in EP^n_{\rm loc}(\tau,\kappa)$, $\int_{\mathbb T\setminus\tilde E}|f|^2\le\tilde\kappa^2$; no spectral hypothesis. MATCHES cA l. 100–105.
- **Theorem 3.6** (l. 3754–3763): $C(E,\Lambda)\le\exp\{B(\varepsilon,R(\Lambda))/\mu(E)^{2+\varepsilon}\}$, $B$ depending on $\varepsilon$ and the
  value $R(\Lambda)$. MATCHES; see F2 for the uniform use in A4.
- **The problem** (l. 3778–3784): verbatim as quoted in `NOTE.md` §1. MATCHES.
- **Step (i)** of the proof of Thm 3.6 (l. 3907–4020): $\int_E|f|^2=\mu(E)\|f\|^2+\langle Q_Ef,f\rangle$, $\|Q_E\|_{HS}^2=\sum_{r\ne0}|\hat\chi_E(r)|^2\#\{(k',k''):m_{k'}-m_{k''}=r\}\le R\mu(1-\mu)$,
  so off a subspace of dimension $\le[4R(1-\mu)/\mu]$, $\int_E|f|^2\ge\frac\mu2\|f\|^2$. MATCHES cA l. 133–134 and A7.1.
- **Iteration** (l. 4021–4262): as transcribed in Prop. A2 with Nazarov's two inputs replaced by (H). MATCHES.
- **§3.5** (l. 4265–4500), not cited by the constructor but relevant (§5): condition (3.4), the decomposition into the "diagonal"
  part $\sum_jP_{\hat\Sigma_j}P_EP_{\hat\Sigma_j}$ and an HS remainder with $\|Q_E\|_{HS}^2\le\tilde R(\Sigma)\mu(E)$ (l. 4300–4402), bad subspace
  (l. 4419–4426), $EP_{\rm loc}$ and Corollary 3.5 (l. 4429–4468).

---------------------------------------------------------------------------------------------------------------------------

## 4. Detailed line-by-line checks

### A0 (cA l. 29–48) — VALID
- (a) $|u|^2=\|u\|^2+\sum_{r\ne0}c_re^{irt}$, each $c_r$ a sum of $\le R$ products; Cauchy–Schwarz gives $\sum_{r\ne0}|c_r|^2\le R\|u\|^4$, so
  $\|u\|_4^4\le(1+R)\|u\|^4$. For $f=g+h$ (orthogonal pieces): $\|f\|_4\le(1+R)^{1/4}(\|g\|+\|h\|)\le\sqrt2(1+R)^{1/4}\|f\|$. $J$-version:
  $\|f\|_4\le(1+R)^{1/4}\sum_j\|u_j\|\le\sqrt J(1+R)^{1/4}\|f\|$ (subsets of $\Gamma$ keep $R\le R$). Checked.
- (b) Hölder: $\int_{E^c}|f|^2\le\mu(E^c)^{1/2}\|f\|_4^2\le\frac14\cdot2\|f\|^2$ when $\mu(E^c)\le1/(16(1+R))$; $J$-case
  $\mu(E^c)^{1/2}J(1+R)^{1/2}\le\frac12$ iff $\mu(E^c)\le1/(4J^2(1+R))$. Checked.
- (c) $t\mapsto rt$ preserves $\mu$, bathtub over the superlevel set of $\cos$: $\frac1{2\pi}\int_{-\pi m}^{\pi m}\cos=\sin(\pi m)/\pi$.
  $x-\sin x\ge x^3/6-x^5/120\ge x^3/12$ needs $x^2\le10$, true on $[0,\pi]$. Checked (numerically too, §7).
- (d) Two-term: the $2\times2$ Gram matrix has eigenvalues $m\pm|\hat\chi_E(s)|$. $J$-term: $E'=\{t\in E:|p|^2\le\frac2{\mu(E)}\int_E|p|^2\}$
  has $\mu(E')\ge\mu(E)/2$ (Chebyshev); $\|p\|_2\le\|p\|_W\le(28/\mu(E))^{J-1}\sup_{E'}|p|$. Gives $\rho_J=\frac m2(\frac m{28})^{2J-2}$,
  independent of the frequencies. Checked.

### A1 (cA l. 52–91) — VALID
- A1.1: truncations converge in $L^2$, so $\int_E|f_N|^2\to\int_E|f|^2$, $\|f_N\|\to1$. A1.2: $\delta_R^2=1/(2\Phi_R)\le\frac12$; converse
  via $\mu(E\cap\{|f|\ge\delta\|f\|\})\ge m/2$. Checked.
- A1.3, construction: primes $D_j>\max_{i<j}\max(d_i,D_i)$ not dividing any nonzero element of the finite set $\Delta_{<j}$ (exists:
  finitely many prime divisors); $N_j>4\sum_{i<j}(N_i+D_id_i)+4D_jd_j$. Dilation $t\mapsto D_jt$ preserves $\mu$ and $\int_{\tilde E_j}|q_j|^2=\int_{E_j}|p_j|^2$.
- Sizes: type $(j,j)$ differences are nonzero multiples of $D_j$ of size $\le D_jd_j<N_j/4$; type $(j,k)$, $j>k$, lie in
  $I_{jk}\subset(N_j/4,2N_j)$; type $(k,j)$ in $-I_{jk}$ (opposite sign, so never equal to type $(j,k)$).
- Case analysis re-derived: (a) different leading index: disjoint ranges; (b) $(j,k)$ vs $(j,k')$, $k>k'$: $D_j(a-b)=(N_k+D_ka'')-(N_{k'}+D_{k'}b'')$,
  the right side is a nonzero element of $\Delta_{<j}$ (it exceeds $N_k-N_{k'}-D_{k'}d_{k'}>0$), contradiction also when $a=b$; (c) $(j,k)$ vs
  $(i,i)$: sizes if $i\le\max(j,k)$, divisibility if $i>\max(j,k)$; (d) $(i,i)$ vs $(i',i')$: distinct primes and $0<|b-b'|\le d_i<D_{i'}$.
- Multiplicities: within type $(j,j)$ $\le R(A_j)\le R$; within type $(j,k)$: $D_j(a-b)=D_k(a'-b')$ forces $a'=b'$, $a=b$. So
  $R(\Lambda_1)\le R$, same for $\Lambda_2$. Verified numerically on small instances, including a control run without dilations where
  $R(\Lambda_1)$ grows with the number of blocks (§7, check 1).
- Nit (no fix needed): if $d_j=0$ then $p_j$ is a monomial and $\int_{E_j}|p_j|^2\ge m$, so $d_j\ge1$ once $j>1/m$.

### A2 (cA l. 95–140) — Proposition VALID; Corollary VALID WITH FIXES (F1)
- $\psi(s)=\mu(\tilde E\setminus e^{2\pi is}\tilde E)=\mu(E)-\mu(E\cap e^{2\pi is}E)$ is continuous, even, $\psi(0)=0$, $\int_0^1\psi=\mu(1-\mu)$;
  $\mu(\tilde E)>1-\mu_*\ge1/(2n)$ by the choice of $n$. A root of $\psi=\mu/(2n)$ exists in $(0,1]$; $\sigma$ = least root, $\tau=\sigma/n\le1$.
  For $t<\tau$ and $k\le n$: $kt<\sigma$, so $\psi(kt)<\mu/(2n)$ and $\mu(E_t)\ge\mu/2$. Checked.
- $u=\sum a_kf_{kt}\perp V_{E_t}$: $n+1$ unknowns, $\dim V_{E_t}\le N(\mu/2)\le n$ conditions; $u\in L^2_\Lambda$ (rotation invariance);
  $\int_{E_t}|u|^2\le(n+1)\int_E|f|^2$ since $e^{2\pi ikt}E_t\subset E$. Cor. 3.5′ hypotheses: $\nu=\psi(n\tau)=\mu/(2n)$, $\tau\le1$,
  $\tilde\kappa^2=\int_E|f|^2$. Output $E_1=E\cup\tilde E'$, $\mu(E_1)\ge\mu+\mu/(4n)$; $W(\mu)$ recomputed: $A'''n^3\cdot4n^2/\mu^2=4A'''n^5/\mu^2$. Checked.
- Iteration: $\mathcal C(\mu)\le W(\mu)\,\mathcal C(\mu+\mu/(4n(\mu)))$ holds for every $f$ even if $E_1$ depended on $f$ (here it does not);
  $W$ nonincreasing (WLOG $A'''\ge1$), $x/(4n(x))$ nondecreasing, so $\le4n/\mu+1$ steps. Checked.
- Corollary A2. (S)⇒K ($N\equiv0$, $K=\Phi_R$) and K⇒(S) (with $K:=\max(K_R,2)$ below $\mu_*$ so that $K$ stays nonincreasing across
  $\mu_*$) are fine. X⇒K: step (i) for each $\Lambda_i$; $\int_E|f|^2\ge a+b-2(1-\delta)\sqrt{ab}\ge\delta(a+b)\ge\frac{\delta m}2\|f\|^2$; bad space
  of dimension $\le2n_R+8R/m$. K⇒X: the $t^4=b/a$ trick gives $|z|\le\sqrt{ab}-c\|g\|\|h\|\le(1-c)\sqrt{ab}$. Checked.
- **Gap (minor):** Lemma K is defined with nonincreasing $N_R,K_R$ (as (H) requires), but X⇒K produces $N(m)=2n_R(m)+8R/m$,
  $K(m)=2/(\delta_R(m)m)$ from arbitrary functions $n_R,\delta_R$ of Lemma X (and A7.1 does the same from Lemma S). A plain
  supremum envelope may be infinite. Fix F1 (dyadic envelopes via monotonicity of $T_E$ in $E$) repairs it with no loss.

### A3 (cA l. 144–166) — VALID
- The map $f\mapsto U$ is an isometry onto $H_\Lambda$ (each frequency assigned to one $j$). Expansion of $\int_E|f|^2$ into $\gamma=\gamma'$ and
  $\gamma\ne\gamma'$ terms re-derived, with $\hat\chi_E(r)=\int_Ee^{-irt}d\mu$.
- Diagonal: each $p_\gamma=\sum_jU(\gamma)_je^{is_jt}$ is a $J$-term sum with distinct frequencies; A0(d) gives $\ge\rho_J\|U(\gamma)\|^2$,
  uniformly in the $s_j$.
- HS: for fixed $(j,k)$, $\sum_{\gamma\ne\gamma'}|\hat\chi_E(\gamma'-\gamma+s_k-s_j)|^2\le R\sum_{d\ne0}|\hat\chi_E(d+s_k-s_j)|^2\le R\mu(E)$
  (Parseval); compression to $H_\Lambda$ does not increase the HS norm; total $\le J^2R\mu(E)$. With $n=\lceil4J^2R/\rho_J^2\rceil$,
  $\sigma_{n+1}^2\le J^2R\mu/(n+1)\le\rho_J^2/4$. Checked.
- (H) data: $K=2/\rho_J\ge4>2$ below $\mu_*$, $K=2$ above, so $K$ is nonincreasing; $N$ nonincreasing. Explicit $J=2$ sizes
  ($2304/\pi^4\approx23.65$; $n\approx1514R\mu^{-6}$; $\log C\lesssim R^2\mu^{-13}\log(2R/\mu)$) recomputed. Uniformity in $\Gamma$ and in
  the shifts holds because no step uses the size of the $s_j$.
- Special cases: $\Lambda_2=\Lambda_1+r$ (any $r$), $\Lambda_2\subset\Lambda_1+r$, and $\{3^k\}\cup\{3^k+1\}$ (where $R(\Lambda_1\cup\Lambda_2)=\infty$)
  are all covered. Numerical HS check in §7 (check 6).

### A4, A4′ (cA l. 170–208) — VALID WITH FIXES (F2, F3)
- $\operatorname{spec}p_\lambda\subset\{0\}\cup(\varphi^{-1}(\lambda)-\lambda)$: a translate of a subset of $\Lambda_2$ plus one point; adding one point
  adds at most one ordered pair of each sign per difference, so $R\le R+2$. $\sum_\lambda\|p_\lambda\|^2=\|f\|^2$. Checked.
- Off-anchor count per $r\ne0$: $(\Lambda_1,\Lambda_1)$ pairs $\le R$; $(\Lambda_2,\Lambda_2)$ pairs with different anchors $\le R$;
  $(\Lambda_1,\Lambda_2)$ and $(\Lambda_2,\Lambda_1)$ unanchored pairs $\le K$ each. HS$^2\le2(R+K)\mu(E)$; $N=\lceil8(R+K)C_{\rm Naz}^2\rceil$
  gives $|\sigma_{n+1}|\le1/(2C_{\rm Naz})$. Checked.
- **Gap (minor):** "By N93 Theorem 3.6, $\int_E|p_\lambda|^2\ge\|p_\lambda\|^2/C_{\rm Naz}(\mu(E),R+2)$" — Theorem 3.6's constant depends on the exact
  value $R(\operatorname{spec}p_\lambda)\in\{0,1,\dots,R+2\}$, which varies with $\lambda$. Fix F2.
- Ratio $\ge3$ ($K_\varphi\le2$): re-derived; in fact each sign of $r$ is handled separately and $K_\varphi\le1$ (the definition fixes $r$).
- Any $q_0>1$: $R(q_0)=1+\lfloor\log\frac{q_0}{q_0-1}/\log q_0\rfloor$ and $K(q_0)=1+\lfloor\log\frac{3q_0-1}{q_0-1}/\log q_0\rfloor$ re-derived
  ($r>0$: $\mu\in(r,Y+r]$, $Y=2q_0|r|/(q_0-1)$; $r<0$: $\lambda\in(|r|,Y]$; a $q_0$-lacunary set has $\le1+\lfloor\log c/\log q_0\rfloor$ points in
  $(x,cx]$). WLOG disjoint (a subsequence keeps ratio $\ge q_0$). Scope: one-sided sequences in $\mathbb N$, as stated. Numerically
  stress-tested (§7, check 2).
- "Star blocks" example (cA l. 186–187): as written ("every element of every $J_k$ repeated infinitely often") it is not guaranteed
  that $\Lambda_2=\bigcup_k(N_k+J_k)\in\mathcal Z_R$: if a nonzero difference of the $J_k$ recurs in infinitely many blocks then
  $R(\Lambda_2)=\infty$. Not a ledger claim; fix F3.
- A4′: if $r\in H$ is unanchored then $H(\mu)\ne\emptyset$ and $r'=\min H(\mu)\ne r$ with $\mu-r'\in\Lambda_1$; for fixed $(r,r')$ at most $R$
  such $\mu$. $K_\varphi\le\max(K,R(T-1))\le K+RT$. Checked.

### A5 (cA l. 212–232) — VALID
- Fejér mean $\psi=\sigma_L\chi_E$: real, $\hat\psi(0)=m$, $\hat\psi(r)=(1-\frac{|r|}{L+1})_+\hat\chi_E(r)$. Error term $\le\varepsilon_L\|f\|_4^2$ (Cauchy–Schwarz)
  and A0(a).
- Counting re-derived: $|S_i|\le2LR$; $S_3$: ordered pairs $(y,y')$ in one $\Lambda_i$ with $0<|y-y'|\le2L$ number $\le4LR$, each with $\le2L+1$
  candidates, both sides: $|S_3|\le8LR(2L+1)$. Total $\le4RL(4L+3)$, below the stated $4RL(4L+5)$.
- After removing $S$: $\int\psi|g|^2=m\|g\|^2$ exactly (off-diagonal terms need two points of $S_1$); cross pairs within distance $L$
  form a matching; $\Lambda_1\cap\Lambda_2=\emptyset$ gives $r\ne0$, so $|\hat\psi(r)|\le s(E)$; Cauchy–Schwarz over a matching. Checked, and
  verified numerically (§7, check 5).
- Consequences: essential spectrum in $[m-s(E),1]$ since $\varepsilon_L\to0$; with Mikheev's uniqueness, $C(E,\Lambda)<\infty$. Checked.

### A6 (cA l. 236–276) — VALID
- Step 1: $|\hat\chi_{F'}(r)|\le k/(\pi|r|)$; $\varepsilon_L^2\le\frac{2Lk^2}{\pi^2(L+1)^2}+\frac{2k^2}{\pi^2L}\le\frac{4k^2}{\pi^2L}$; the requirement
  $2(1+R)^{1/2}\cdot\frac{2k}{\pi\sqrt L}\le\frac{\pi^2m^3}{24}$ is $L\ge\frac{9216}{\pi^6}\frac{k^2(1+R)}{m^6}$, and $9216/\pi^6\approx9.586<10$. Checked.
- Step 2: subadditivity proof correct; $\int_0^1\lceil s/s_0\rceil ds\le1/s_0+1$; $s_1\in(0,s_0]$ exists (if $\max_{[0,s_0]}\psi=0$ then
  $\mu(1-\mu)\le0$); $\nu\ge\mu(1-\mu)s_0/(1+s_0)\ge\mu^2(1-\mu_*)/(4k)$. Checked.
- Step 3: $E''_t\subset\bigcap_{j\le n}(E-jt)$, $\mu(E''_t)\ge\mu-knt\ge\mu-ks_0=\mu/2$ (this is where $s_0=\mu/(2k)$ is needed);
  $|S_{E''_t}|\le N_k(\mu/2)=n$; $\kappa^2=\frac{192}{\pi^2\mu^3}(n+1)\int_E|f|^2$; $\psi(n\tau)=\psi(s_1)=\nu$ (and $\psi$ is even, so the rotation
  direction in Cor. 3.5′ is immaterial). Checked.
- Step 4: by §3, $E_1=\mathbb T$ or $E_1=E\cup\bigcup\{\text{white }J\}$ with white $\Leftrightarrow\mu(J\cap E)\ge\gamma|J|>0$. Component bound:
  the constructor's "runs" argument is correct; a shorter proof: every white $J$ meets $E$, so every component of $E_1$ contains a
  whole arc of $E$, and distinct components contain disjoint sets of arcs; hence at most $k$ components (closure changes only null
  sets). Verified numerically (§7, check 3).
- Step 5: $W_k$ nonincreasing; $\delta_k(\mu)=\mu^2(1-\mu_*)/(8k)\le\nu/2$; $1/\delta_k=128k(1+R)/\mu^2$. Step 6: discrete Parseval in $k$;
  $\Lambda^{(j)}_i$ affine images, disjoint, in $\mathcal Z_R$. Size $k^5(1+R)^4\mu^{-14}\log(2kR/\mu)$ recomputed. Checked.

### A6-arc (cA l. 278–337) — VALID
- Step 1 ($k=1$ of A6 Step 1); Step 2: $E_t$ an arc of length $\mu-nt\ge\mu/2$. Step 3: $|J|\le2\mu=4n\tau=M\tau$ with $M=4n$; Lemma 3.3 with
  $|J|/|E|\le2$; $(2A)^{n-1/2}\ge1$ needs $A\ge1/2$; squaring gives $W_a$. Step 4: $\log_2$ doubling. Step 5: as A6 Step 6.
  Size $n\le7\cdot10^6R(1+R)^2\mu^{-12}$ recomputed ($4R\cdot641\cdot2569\approx6.6\cdot10^6$). Checked.
- Remark (iv): for an arc, $\psi(s)=s$ for $s\le\min(\mu,1-\mu)$, so $\sigma=\nu=\mu/(2n)$, $\tau=\nu/n$, $M=8n(1-\mu)/\nu$, $M\tau=8(1-\mu)>1$
  iff $\mu<7/8$; in that branch of the periodic Corollary 3.5 the conclusion is on the whole period (§3). Checked. Remark (i)
  (compactness of arcs for fixed $\Lambda$) checked.

### A7.1 (cA l. 342–369) — VALID WITH FIXES (F4)
- $T_E=T_0+\operatorname{diag}(Q_1,Q_2)$, $\|\operatorname{diag}(Q_1,Q_2)\|_{HS}^2\le2R\mu$; at most $2R\mu/\delta^2$ eigenvalues of modulus $\ge\delta$;
  min-max gives both inequalities; $T_0-\mu\cong\begin{pmatrix}0&X^*\\X&0\end{pmatrix}$ whose negative part is unitarily equivalent to $-|X|$.
  K⇒S ($N_R=N+8R\mu K^2$, $\delta_R=1/(2K)$) and S⇒K ($1/K=\delta_R/2$) recomputed.
- (a) $\|X_E\|_{\rm ess}\le s(E)$: $T_0$ and $T_E$ have the same essential spectrum, whose bottom is $\mu-\|X_E\|_{\rm ess}$. (b) cherry bound:
  $\lambda\in D_r\cap D_{r'}$ gives a pair in $\Lambda_2$ with difference $r-r'$. (c) $X_E=\hat\chi_E(\pm1)U+$HS in the shift case. Checked.
- (d) For finite $\Lambda\subset[a,a+N]$, $|f|^2-c^2$ is a real trigonometric polynomial of degree $\le N$: at most $2N$ zeros unless
  constant; the distribution of $|f|$ is continuous, $c$ exists; the closure of $\{|f|<c\}$ has at most $N$ components (touching
  zeros merge components; null sets only); bathtub, also when $\mu(E)>m$. Hence $\Phi_R(m)=\sup_k\mathcal C_k(m)$ with **optimal**
  constants $\mathcal C_k$. Verified numerically (§7, check 4). The approximation step to "Lemma K for all sets" (operator-norm
  perturbation $\le2(1+R)^{1/2}\mu(E'\triangle E'')^{1/2}$) checked.
- Wording: counts "$\#\{{\rm eig}(T_E)<c\}$", "$\#\{\sigma_k>\theta\}$" must be ranks of spectral projections ($X_E$ need not be compact
  by (c)); finite when $\theta>\|X_E\|_{\rm ess}$. Fix F4.
- A7.4 [proved] items: $\|g\|_4^4=2-1/N$ for a $B_2$ set; $\|\rho\|_2^2=1-1/N$; $\langle\rho g,g\rangle=1-1/N$; energy
  $\sum_r\rho_{12}(r)^2\le|\Lambda_1||\Lambda_2|+\sum_{d\ne0}r_1(d)r_2(d)\le(1+R)|\Lambda_1||\Lambda_2|$ (Cauchy–Schwarz with $\sum_dr_i(d)^2\le R|\Lambda_i|^2$). Checked.

### Code `code_A/` (read)
`T_matrix` builds $T=\overline{c[D]}$ with $c=\mathrm{FFT}(1_E)/G$, $D=(S_j-S_i)\bmod G$: the correct Hermitian Gram matrix of
$\{e^{i\lambda t}\}$ on $E$; $G\ge8N$ avoids aliasing. Minor: in `probe.py`, if all 200 rejection tries fail, a set violating $R(B)\le2$
is used (the script prints $R$, so the logs show it). C9 is labelled [numerical], appropriately.

---------------------------------------------------------------------------------------------------------------------------

## 5. Literature

### 5.1 Citation tracing of N93 (F. L. Nazarov, Algebra i Analiz 5 (1993), no. 4, 3–66; St. Petersburg Math. J. 5 (1994), 663–717)
- **OpenAlex:** no record of N93 (title, author and year searches; the author's 1990s works list only "On the theorems of Turán,
  Amrein–Berthier and Zygmund" (1996); the reference lists of Jaming 2007 and Kovrijkine 2001 do not resolve to N93). A
  `filter=cites:<id>` query is therefore impossible.
- **Crossref:** no record/DOI (bibliographic query returns unrelated items). A free scholarly-graph API returns only an empty 2012
  stub with 0 citations.
- **zbMATH** (web queries `ci:558349`, 5 hits; `ci:4217822`, 3 hits, one being the translation record itself). Distinct citing
  works: A. Sartori, *Asymptotic nodal length and log-integrability of toral eigenfunctions*, Comm. Math. Phys. 402 (2023)
  1513–1549 (arXiv 2101.06985); F. L. Nazarov, J. Math. Sci. 78 (1996) 195–198 (= Zap. POMI 201 (1992)); D. Batenkov, N. Sarig,
  Y. Yomdin, Sampl. Theory Signal Image Process. 13 (2014) 151–173; O. Friedland, Y. Yomdin, *An observation on the Turán–Nazarov
  inequality*, Studia Math. 218 (2013) 27–39; Ph. Jaming, J. Approx. Theory 149 (2007) 30–41; O. Kovrizhkin, *The uncertainty
  principle for certain densities*, IMRN 2003, no. 17, 933–951. **None treats unions of spectra.** (The true citation count of N93
  is much larger; no free index lists it completely, hence the targeted searches below.)

### 5.2 Targeted searches (queries and hit counts)
- arXiv API (HTTPS), Dec 7 2026: `abs:lacunary AND abs:union` (6; none relevant: ideal convergence, backward shift, hyperbolic
  groups, spectral synthesis, discrete Carleson, nilsequences); `abs:Zygmund AND abs:lacunary AND abs:measure` (0);
  `abs:Nazarov AND abs:lacunary` (2: lacunary Walsh series; Jaming–Saba survey arXiv 2311.17714 on Ingham/$L^1$ inequalities, no
  unions); `abs:"finite union of lacunary"` (2, irrelevant); `abs:"union of two lacunary"` (0); `abs:Sidon AND abs:"positive measure"`
  (0); `abs:"Turan lemma"` (0); `abs:lacunary AND abs:"uncertainty principle"` (2: arXiv 1007.1027, qualitative; Kovrijkine
  math/0212129); `abs:"lacunary spectrum" AND abs:measure` (1, irrelevant); `au:Nishry AND ti:Rademacher` (2: Nazarov–Nishry–Sodin
  2013 and 2016, random signs, no unions); `au:Borichev AND au:Nishry AND au:Sodin` (1: pseudo-random Taylor series, irrelevant).
  The earlier openness check (`catalog/openness/E1_uncertainty.md`, Dec 6) found no later work either.
- General web searches (about a dozen queries, e.g. "union of two spectra Zygmund Nazarov", "finite union of lacunary sequences
  Zygmund theorem positive measure quantitative", "Sidon set uncertainty principle positive measure constant depending only on
  measure", "Remez inequality lacunary trigonometric polynomials Hadamard gaps", "local inequalities for Sidon sums", "support of a
  function with thin spectrum"). Automatically generated search summaries asserted three false things, disregarded here: that a
  union of two $\mathcal Z_R$ sets is in $\mathcal Z_{R_1+R_2}$ (false: $\Lambda_1\cup(\Lambda_1+1)$); that the Fan–Zhang constants are
  independent of the compact set (unsupported; see below); that Nazarov proved a constant "depending on $|E|$ and the number of
  lacunary components" (this conflates the $k$-term Turán lemma with finite unions).

### 5.3 Sources read and what they contain
1. **N93 §3.5** (l. 4265–4500): on $\mathbb R$, for $\Sigma=\bigcup_j\Sigma_j$ with $\sup\mu(\Sigma_j)<\infty$ and
   $\tilde R(\Sigma)=\sup_t\mu(\bigcup_{j'\ne j''}\Sigma_{j'}\cap(\Sigma_{j''}+t))<\infty$ (3.4): fibre-wise bound from Chapter 2,
   cross-fibre operator HS with norm$^2\le\tilde R(\Sigma)\mu(E)$, bad subspace of dimension $[4\tilde R\mu(E)e^{2A'\mu(E)}]$,
   $EP_{\rm loc}$, Corollary 3.5, iteration; result $\|f\|^2\le\exp\exp\{B\mu(E)\}\int_{\mathbb R\setminus E}|f|^2$. This is the A3/A4
   mechanism (fibres + cross multiplicity). No circle analogue of (3.4) is stated, and the union remark (l. 3779–3784) is left open.
2. **Nazarov 1995 preprint** "Summability of large powers of logarithm of classic lacunary series and its simplest consequences"
   (archived copy of `fedja/Preprints/logp.tex`): "Main lemma" — if $\frac4{\mu(E')^2}\sum_{i\ne j}|\hat\chi_{E'}(m_i-m_j)|^2\le n+1$ for all
   $E'\subset E$, $\mu(E')\ge\mu(E)/2$, then some $E_1\supset E$ has $\mu(E_1\setminus E)\ge\mu(E)/(4n)$ and
   $\int_{E_1}|f|^2\le\{An^5/\mu(E)^2\}^{3n}\int_E|f|^2$. This is Proposition A2 with the HS count in place of (H). Theorem 2 (bound
   $\exp\{B/\mu(E)^{4/p+\varepsilon}\}$ when $D\Lambda\in\Lambda(p)$; Hadamard gaps: $\exp\{B\log^{10}(2/\mu(E))\}$) assumes $R(\Lambda)<\infty$ for the
   whole spectrum, so it does not cover unions with $R=\infty$ such as $\{3^k\}\cup\{3^k+1\}$.
3. **O. Kovrijkine, *Some estimates of Fourier transforms*, PhD thesis, Caltech 2000** (thesis.caltech.edu/13594). §1.4.3,
   Lemma 5 ("generalizes a result of F. Nazarov"): if $\operatorname{spec}g_0\subset\bigcup_{m=0}^{M}(\Lambda'+m)$ then
   $\int_{E}|g_0|^2\ge C(\gamma,a,b,N)\int|g_0|^2$; proof: cross multiplicity $R\le(M+1)N(1+[2b])$, $g_0=\sum_ke^{in_kx}p_k$ with trigonometric
   polynomials $p_k$ of degree $M$, diagonal by Turán's lemma, cross part HS with norm$^2\le R\gamma(1-\gamma)$, "the rest of the argument
   is the same as in Nazarov's proof"; $C=\exp\{-(\ln R)R^2(C/\gamma)^{C(M+1)}\}$. §1.4.4 Theorem 4: real-line generalization with
   polynomial coefficients of bounded degree. **So A3 for consecutive shift sets, hence for a fixed shift $r$ ($M=|r|$), is known;
   the constant grows with $|r|$.** A3's novelty is the uniformity in arbitrary shifts (via N93 Theorem 1.4 instead of Turán's lemma
   for polynomials of degree $M$).
4. **Qualitative results for finite unions of Hadamard sets** (constant depending on $E$): A. Zygmund, *On a theorem of Hadamard*,
   Ann. Soc. Polon. Math. 21 (1948) 52–69, and *Trigonometric Series* I, Ch. V; V. Havin, B. Jöricke, *The Uncertainty Principle in
   Harmonic Analysis* (1994), pp. 102–110 (Mikheev's theory); A. Bonami, B. Demange, survey on uncertainty principles related to
   quadratic forms (Collect. Math., 2006), Theorem 2.12 and its proof for "finite unions of sets whose lag tends to infinity"
   (Zygmund's cluster argument: de la Vallée Poussin smoothing, finitely many frequencies removed, clusters of $\le k$ frequencies,
   $k$-term Turán with constant $C(E,k)$); Proc. Indian Acad. Sci. 121 (2011) 77–81 (arXiv 1007.1027), Theorem 1.1 ("well known");
   Havin's survey (NATO volume, 2000): finite unions of lacunary sets are in Mikheev's class. All qualitative.
5. **Sidon sets / $\Lambda(p)$.** Finite unions of Hadamard sets are Sidon sets (J.-P. Kahane, *Lacunary Taylor and Fourier series*,
   Bull. AMS 70 (1964)); Rudin (1960), Pisier's characterization, Bourgain's $\Lambda(p)$ work concern $L^p$ norms, not local estimates
   on sets. No uniform-in-$E$ Zygmund estimate for Sidon sets was found. A.-H. Fan, X.-Y. Zhang, *Local inequalities for Sidon sums
   and their applications*, Acta Math. Sci. Ser. B 25 (2005) 305 (doi 10.1016/S0252-9602(17)30288-6): local Khintchine–Kahane
   inequalities on a compact set $K$, constants depending on $K$ (Déchamps association). K. Hare, *The support of a function with thin
   spectrum*, Colloq. Math. 67 (1994) 147–154: $\Lambda(p)$ sets are strictly 2-associated with sets of positive measure (qualitative).
   $\Lambda(p)$ or Sidon alone gives only the large-set bound (Hölder). Whether every Sidon set is a finite union of quasi-independent
   sets is a well-known open problem, so even a uniform result for finite unions would not settle Sidon sets.
6. **Other items checked (no unions):** Sartori 2023 (Theorem 4.3 / Appendix A: refereed proof of Nazarov's 1995 Theorem 2 for
   one spectrum); Jaming 2007; Kovrizhkin 2003; Kovrijkine, arXiv math/0212129 (Zygmund + Logvinenko–Sereda for one spectrum; with
   unit windows the periodization only translates the spectrum); an unrefereed 2026 preprint, arXiv 2603.21950 (Logvinenko–Sereda for
   strong Zygmund lacunary spectra in $\mathbb R_+$); A. Limani, 2026 lecture notes on the uncertainty principle (arXiv 2604.24900; cite
   N93 only for Amrein–Berthier); Jaming–Saba 2023 survey; Nazarov–Nishry–Sodin, Algebra i Analiz 25 (2013) (random signs);
   Borichev–Nishry–Sodin (pseudo-random Taylor series); A. Nishry's thesis (arXiv 1310.7542; Nazarov's technique for random series).

### 5.4 Novelty per claim
| Claim | Verdict | Basis |
|---|---|---|
| A1.3 | NEW AFAWCT | No source discusses (W) vs (S) for unions; gluing by dilations and super-lacunary translations is a standard technique. |
| A2 | KNOWN in essence | N93 l. 4021–4262; Nazarov 1995 Main lemma; Kovrijkine 2000 ("the rest is the same as in Nazarov's proof"). Corollary A2 is a new reformulation. |
| A3 (shifted case) | Mechanism KNOWN; uniformity in shifts NEW AFAWCT | N93 §3.5 (real line); Kovrijkine 2000 Lemma 5 (circle, consecutive shifts, constant depending on $M$). |
| A4 (anchored unions, two Hadamard sequences, any $q_0>1$) | NEW AFAWCT | Only qualitative fixed-$E$ results (Zygmund 1948; Mikheev; Havin–Jöricke) and single-spectrum quantitative results (N93, Nazarov 1995, Sartori 2023) found; mechanism as N93 §3.5. Not implied by any Sidon-set result found. |
| A5 | NEW AFAWCT as stated | Technique classical (Zygmund 1948 cluster argument, as in the Bonami–Demange survey); A5 makes it quantitative with an explicit exceptional set and the uniform two-term bathtub bound. |
| A6, A6-arc | NEW AFAWCT | Nothing on unions on arcs or $k$-arc sets found. |
| A7.1 | NEW AFAWCT | Routine (min-max with HS perturbation; bathtub). |

**Openness.** (S) and (W) for general unions of two spectra with $R<\infty$: **open AFAWCT** (checked Dec 7, 2026). The two-Hadamard-
sequences case is not in the literature as a uniform-in-$E$ statement AFAWCT (only qualitatively), and the fixed-shift case is in an
unpublished thesis (Kovrijkine 2000, Lemma 5).

---------------------------------------------------------------------------------------------------------------------------

## 6. Required fixes (fully specified)

- **F1 (Corollary A2, Lemma X, Lemma S, A7.1 — monotonicity).** After X⇒K (and S⇒K in A7.1), add: "If $N,K$ are any functions with
  the counting property at each measure, put, for $m'\in[2^{-j},2^{-j+1})$, $\tilde N(m'):=\max_{0\le i\le j}N(2^{-i})$ and
  $\tilde K(m'):=\max_{0\le i\le j}K(2^{-i})$. These are nonincreasing and finite. If $E''\subset E'$ then $T_{E''}\le T_{E'}$, so
  $\operatorname{rank}1_{[0,c)}(T_{E'})\le\operatorname{rank}1_{[0,c)}(T_{E''})$; every $E'$ with $\mu(E')\in[2^{-j},2^{-j+1})$ contains $E''$ with
  $\mu(E'')=2^{-j}$, hence $(\tilde N,\tilde K)$ satisfy Lemma K and (H)." Also state explicitly in K⇒(S): "$K:=\max(K_R,2)$ on $(0,\mu_*)$,
  $K:=2$, $N:=0$ on $[\mu_*,1]$."
- **F2 (A4 — uniform use of Theorem 3.6).** Replace "$C_{\rm Naz}(\mu(E),R+2)$" by
  $C_{\rm Naz}(\mu,R+2):=\max_{0\le\rho\le R+2}\exp\{B(1,\rho)/\mu^3\}$ (finite maximum over the possible values of $R(\operatorname{spec}p_\lambda)$, with $B$
  from N93 Theorem 3.6 at $\varepsilon=1$; nonincreasing in $\mu$; $\rho=0$ is the one-point case, where the bound $\mu^{-1}$ is trivial).
  Add "uniformly over $R'\le R+2$" to the "modulo" of A4 and of C6.
- **F3 (A4 — "star blocks" example, cA l. 186–187).** Replace by: "$\Lambda_1=\{N_k\}$, $\Lambda_2=\{N_k+j_k\}$ with $1\le j_k<N_k/4$,
  $N_{k+1}>4(N_k+j_k)$, and every value $j$ taken by infinitely many $j_k$; then $R(\Lambda_i)\le1$, $R(\Lambda_1\cup\Lambda_2)=\infty$, and
  $\varphi(N_k+j_k)=N_k$ has $K_\varphi\le1$; infinitely many distinct values $j_k$ put it outside A3." (Blocks $J_k$ with $\ge2$
  elements need the prime dilations of A1.3 to keep $\Lambda_2\in\mathcal Z_R$.)
- **F4 (A7.1 wording).** Define $\#\{{\rm eig}(T_E)<c\}:=\operatorname{rank}1_{[0,c)}(T_E)$ and $\#\{k:\sigma_k(X_E)>\theta\}:=\operatorname{rank}1_{(\theta^2,\infty)}(X_E^*X_E)$
  (finite when $\theta>\|X_E\|_{\rm ess}$, in particular when $\theta>s(E)$); read "spectrum $\{\mu\pm\sigma_k\}\cup\{\mu\}$" of $T_0$ as the
  spectral decomposition of $\mu+\begin{pmatrix}0&X^*\\X&0\end{pmatrix}$. In Lemma S$_R$ require $\delta_R(m)<m-\sin(\pi m)/\pi$ (harmless).
- **F5 (`NOTE.md` C8; `constructor_A.md` Summary line 11).** C8 says "equivalently $\sup_kF_{R,k}<\infty$ in C7". This is false as
  written: $F_{R,k}$ are the explicit proof bounds of A6, which grow like $\exp\{Bk^5\cdots\}$, so their supremum is infinite whatever
  the truth of (S). Replace by: "equivalently $\sup_k\mathcal C_k(m)<\infty$ for every $m$, where $\mathcal C_k(m)$ is the optimal constant
  $\sup\{C(E,\Lambda):\Lambda\in\mathcal U_R,E\in\mathcal K_k,\mu(E)\ge m\}$ (A7.1(d))". Similarly in cA l. 11 replace "the $k$-uniformity of the
  $k$-arc bounds" by "the $k$-uniformity of the optimal $k$-arc constants $\mathcal C_k$".
- **F6 (`NOTE.md` "modulo" lists).** C3 ($J>2$): "[proved, modulo N93 Thm 1.4 and Cor. 3.5′]" (A0(d) uses Theorem 1.4; C2, the case
  $J=2$, needs only the bathtub bound and is fine as is). C6: "[proved, modulo N93 Thm 3.6 (uniformly over $R'\le R+2$, F2) and
  Cor. 3.5′]".
- **F7 (optional, `NOTE.md` §3).** $\|f\|_4\le2(1+R)^{1/4}\|f\|_2$ is valid; A0(a) gives the sharper $\sqrt2(1+R)^{1/4}$.
- **F8 (optional, A5).** $|S|\le4RL(4L+3)$ (the stated $4RL(4L+5)$ remains valid). In A4 the ratio-$\ge3$ case has $K_\varphi\le1$.
- **Recommended attribution (not a correctness issue).** State in A2 that Proposition A2 is Nazarov's 1995 "Main lemma" with (H) in
  place of the HS count, and in A3/A4 that the fibred decomposition is that of N93 §3.5 and of Kovrijkine's 2000 thesis (Lemma 5,
  consecutive shifts, constant depending on $M$).

---------------------------------------------------------------------------------------------------------------------------

## 7. Numerical checks (`code_audit/`)

Script `code_audit/audit_checks.py` (numpy only, about 10 s, fixed seed); output `code_audit/audit_checks_out.txt`. Exact
Fourier coefficients of grid-cell sets are used ($\hat\chi_E(r)=\widehat{1_I}(r\bmod G)\,(1-e^{-2\pi ir/G})/(2\pi ir)$), so no aliasing.

| # | Claim tested | Instances | Worst case found | Claimed bound |
|---|---|---|---|---|
| 0 | A0(c) $s(E)\le\sin(\pi m)/\pi$; $x-\sin x\ge x^3/12$ on $[0,\pi]$ | 300 random sets (cells, $\le8$ arcs, sublevel sets) + extremal superlevel sets | $s(E)-\sin(\pi m)/\pi\le5.6\cdot10^{-17}$ (equality cases, rounding); Taylor bound true | $\le0$ |
| 1 | A1.3: $R(\Lambda_i)\le\max_jR(A_j,B_j)$ for the prime-dilated super-lacunary gluing | 200 random block families ($J\le5$, $R\le3$, repeated blocks) | excess $0$; control run without dilations: excess up to $9$ | $\le0$ |
| 2 | A4: $R(\Lambda_i)\le R(q_0)$, nearest-point $K_\varphi\le K(q_0)$ | $q_0\in\{1.05,1.1,1.3,1.5,2,3,5\}$, ratios near $q_0$, sequences up to $10^{14}$, independent and interleaved pairs | e.g. $q_0=1.05$: $R=32\le63$, $K_\varphi=21\le78$; $q_0=3$: $R=1$, $K_\varphi=1$ | within bounds everywhere |
| 3 | A6 Step 4: $E\cup\bigcup\{\text{white }J\}$ has $\le$ #arcs of $E$ components | 20000 random $k$-arc sets ($k\le6$), partitions into $P\le300$ arcs, $\gamma\in[10^{-4},\frac12]$ | excess $0$ | $\le0$ |
| 4 | A7.1(d): $\{|f|<c\}$ has $\le N$ arcs for $\operatorname{spec}f\subset[0,N]$ | 400 polynomials, $N\le39$, grid $2^{16}$ | excess $0$; equality $N$ attained 64 times (two-term case) | $\le0$ |
| 5 | A5: $|S|\le4RL(4L+3)$; matching after removing $S$; $\lambda_{\min}$ of the Fejér form on $\Lambda\setminus S\ge m-s(E)$ | 40 random unions ($R\le2$, $L\le8$), random sets | $|S|/(4RL(4L+3))\le0.085$; matching always; $\lambda_{\min}-(m-s(E))\ge6.0\cdot10^{-3}$ | $\le1$; true; $\ge0$ |
| 6 | A3: $\|\mathcal Q_E\|_{HS}^2\le J^2R\mu(E)$; $J$-term Gram $\lambda_{\min}\ge\rho_J(m)$ | 60 random $\Gamma\in\mathcal Z_R$, shifts up to $10^6$, $J\le4$ | HS ratio $\le0.27$; $\lambda_{\min}/\rho_J\ge1.6$ | $\le1$; $\ge1$ |

These checks found no counterexample to any tested step. They are sanity checks of the elementary steps, not evidence about the
open problem (for which see C9 and A7.3).
