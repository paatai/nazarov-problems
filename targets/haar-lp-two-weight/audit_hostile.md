# N004 — Hostile audit (with literature-novelty duty)

Curated by Paata Ivanisvili

Role: hostile auditor. Audited version: `constructor_A.md` and `NOTE.md` as of 2026-12-07 09:51 UTC (files dated Dec 7 09:51).
Scratch code: `code_audit/`. Third-party sources were read in `/tmp` only (arXiv 1504.05759, 1507.05570, 1201.1455, 1412.2127).

Status of this file: see end of file.

---

## 0. Fidelity of the statement (NOTE §1–§2)

- The quotation (NTV §10, item 1) and the p = 2 list (Theorems 0.1–0.3, `main.tex` l. 288–372) are copied correctly.
  The N005 list (`targets/five-conditions/NOTE.md` §2: (1.1), (1.2), (1.3), (T0-1), (T0-2)) matches (B1_2)–(B5_2):
  (B2_2) = N005 (1.2) = NTV Thm 0.2(3); (B3_2) = N005 (1.3) = NTV Thm 0.2(2); (B4_2), (B5_2) = (T0-1), (T0-2),
  using $|I|^{-1}\alpha_I=|p_Iq_I|$.
- (E_p) is the natural Sawyer-type L^p form of NTV's $M_v^{1/2}T_\sigma M_w^{1/2}$ (substitute $g=w^{1/2}f$ at p = 2;
  for general p it is $T_\sigma:L^p(u)\to L^p(v)$ with $w=u^{1-p'}$). Correct.
- (A1_p), (A2_p) are the literal Sawyer copies of Theorem 0.1 for $T_\sigma(\cdot w):L^p(w)\to L^p(v)$ and its adjoint. Correct.
- Square-function copy of the Carleson conditions (NOTE ambiguity 1). I agree with the choice, and add a reason the NOTE
  does not give: it is exactly what NTV's own derivation of (1.2), (1.3) (TeX l. 459–488: random signs, then $g=\chi_Jw$)
  produces at exponent p. The alternative $\ell^p$-Carleson copy is **not even necessary** for (E_p) on the side whose
  exponent is < 2. Example: one-weight case $w=v^{1-p'}$, $v$ a dyadic Riesz product $\prod_k(1+\epsilon_kr_k)$ with
  $\sum\epsilon_k^2<\infty=\sum\epsilon_k^{p'}$ (p > 2), small $\epsilon_k$: then $v\in A_p$, so (E_p) holds, but
  $\sum_{I\subseteq J}|\Delta_Iv|^{p'}w(I)\approx|J|\sum_k\epsilon_k^{p'}=\infty$. (Sketch; not needed for the verdict.)
  So the $\ell^p$ reading is not a list of necessary conditions, and the NOTE's reading is the sensible one.
- Minor: the user-facing task text says "T. Vuorinen"; the papers [Vu16], [Vu17] are by **E. (Emil) Vuorinen**. NOTE has it right.
- Minor inconsistency: NOTE ledger row M2 reads "(b_p) + $[w,v]_{p,p}<\infty$ ⇒ (LT_p)", constructor Cor. C.1 uses
  "(b_p) ⇒ (LT_p)". Given M1, the two are equivalent, so the reduction "Q_p ⟺ M1 ∧ M2" is correct with either; the
  ledger should use one form.

## 1. Cited results: exact statements checked

| Tool | Source checked | Verdict |
|---|---|---|
| (T1) Burkholder, $\|S^uf\|_{L^s(u)}\le(s^*-1)\|f\|_{L^s(u)}$ | Burkholder 1984 (differential subordination, Hilbert-space valued: take $g_n=(d_1,\dots,d_n)\in\ell^2$); the reduction to the dyadic filtration of $u\,dx$ on ℝ (atoms of length $2^N$, monotone convergence) is correct | OK |
| (T2) Khintchine | standard | OK |
| (T3) one-weight Stein | stated, **not used** anywhere in the proofs (only the two-weight form (T4a) is used) | harmless |
| (T4a) $[\sigma,w]_{s,s}\le\mathscr S\lesssim_s[\sigma,w]_{s,s}$ | [Vu17] Lemma `square&Stein` (TeX l. 380–394), Radon measures; the two-weight Stein form there is $\|(\sum_Q(\int_Qf_Q\,d\sigma/|Q|)^21_Q)^{1/2}\|_{L^q(w)}\le\mathscr S\|(\sum f_Q^21_Q)^{1/2}\|_{L^p(\sigma)}$, which is the constructor's form since $\int_Qf_Qd\sigma/|Q|=\langle\sigma\rangle_Q\langle f_Q\rangle^\sigma_Q$ | OK |
| (T4b) $[\sigma,w]_{s,s}\approx[w,\sigma]_{s',s'}$ | [Vu17] symmetry lemma (l. 350–368) | OK |
| (T4c) $[\sigma,w]_{s,s}\lesssim\|S(\cdot\sigma)\|_{L^s(\sigma)\to L^s(w)}$ | [Vu17] Theorem `two weight square` (l. 496–501: $\|S^\sigma_b\|\simeq\mathfrak S_{glob}\simeq\mathfrak S_{loc}+[\sigma,w]^b_{p,q}$) and its proof "global testing implies $\mathscr A^b$" (l. 552–578). In 1D, $|\delta_Q(f\sigma)|=\frac12|\Delta_Q(f\sigma)|1_Q$, so $S^\sigma_1(f)=S(f\sigma)$ | OK |
| (T5) bilinear embedding | [Tr12] Theorem `t-main` (l. 385–419): $\alpha_I\ge0$, Radon $\mu,\nu$, $C_2\le C_1\le C(p)C_2$, testing over $I\subset I_0$ | OK |
| (T6) Doob | standard; holds for the dyadic $u$-maximal operator on ℝ also when $u(\mathbb R_\pm)<\infty$ (increasing union of truncated maximal functions) | OK |
| (T7) LT, $1<s\le2$ | [LT] Theorem `t:SqPara-p<2` (l. 390–407), with $b_I=c_I1_I$ (constant on both children); constants $B\le A\le C(p)B$; general σ-finite atomic filtrations (covers dyadic + arbitrary Radon measures). Also [Cu] (Cascante–Ortega–Verbitsky), per [LT] Remark `r:Cu` | OK |
| [LT] §4 Rubio de Francia | Proposition `p:Pi-WtPi` (l. 770–779): $\|\Pi\|^q\le\|\widetilde\Pi\|\le4p(p-q)^{-1}\|\Pi\|^q$; with q = 2 this is $4r'$. [LT] l. 747 states explicitly that for $b_I$ constant on $I$, $\widetilde\Pi$ is a positive dyadic operator | OK |

Additional remark: for $b_I=\tfrac12\Delta_Iw\,1_I$ (constant on $I$), [LT] Theorem `t:SqPara-p>2` (l. 411–427) **directly**
gives Lemma 4.3's first bullet: its condition (TestAdjPi) with $\mu=w,\nu=v$ is literally (LT_p), and
$\max\{B,c(p)B_*^{1/2}\}\le A\le C(p)\max\{B,B_*^{1/2}\}$. The constructor's route (Lemma 4.2 + [Tr12]) is the easy
special case of [LT] and is correct.

## 2. C1–C6, line by line

Conventions checked first: $h_I=|I|^{-1/2}(\chi_{I_-}-\chi_{I_+})$, so $(\varphi,h_I)=\frac12|I|^{1/2}\Delta_I\varphi$ and
$|(\varphi,h_I)h_I|=\frac12|\Delta_I\varphi|\chi_I$. (B2_p)–(B5_p) carry no factor $\frac14$; $S$ and $P$, $P_*$ do. All
constants below were re-derived with these normalizations.

### C1 (Lemma 1.1) — VALID
- Choosing $\sigma_I=\operatorname{sign}((fw,h_I)(gv,h_I))$ attains the supremum of the bilinear form over finite $\mathcal D_0$; duality and density (bounded, compactly supported $f$ are dense in $L^p(w)$ and keep $fw\in L^1_{loc}$) give (U). The symmetry $(w,p)\leftrightarrow(v,p')$ is immediate.

### C2 (Lemmas 1.2, 1.3, Remark 1.4) — VALID WITH FIXES (cosmetic; constants only)
Checked: Lemma 1.2 (cross terms vanish; $\sum_{I\supsetneq K}|I|^{-1}=|K|^{-1}$; tail $\le\langle w\rangle_K^{1/p'}\langle v\rangle_K^{1/p}\le C_{B1}^{1/p}$); Lemma 1.3(ii) (midpoint convexity $|a+c|^p+|a-c|^p\ge2\max(|a|^p,|c|^p)$, then $c_\sigma=\langle w\rangle_J$); Lemma 1.3(iii).
Fixes:
1. Lemma 1.3(i): in fact $\varepsilon_k=+1$ for every $k$ (the signs of $(\chi_Jw,h_{J^{(k)}})$ and of $h_{J^{(k)}}|_J$ agree), so $c_\sigma=\langle w\rangle_J\sum_k\sigma_{J^{(k)}}2^{-k}$. Under the finite-family convention the choice $\sigma_{J^{(k)}}=1$ gives $\langle w\rangle_J(1-2^{-K})$; let $K\to\infty$. Harmless.
2. Remark 1.4 (and NOTE ambiguity 2) treat (B3)–(B5) "the same" as (B2). The correct constants for the dual conditions are:
   - (B3): $C^{\subseteq}\le2^{p'/2}(C^{\subsetneq}+2^{p'}C_{B1}^{p'-1})$, because $\int_J(2\langle v\rangle_J)^{p'}w=2^{p'}\langle v\rangle_J^{p'-1}\langle w\rangle_J\,v(J)$ and $\langle v\rangle^{p'-1}\langle w\rangle=(\langle v\rangle\langle w\rangle^{p-1})^{p'-1}$;
   - (B4): extra term $\le4^pC_{B1}w(J)$ (from $|p_Jq_J|\le4$), and (B5): $\le4^{p'}C_{B1}^{p'-1}v(J)$.
   In NOTE ambiguity 2, "$C(p)[\mathrm{B1}]w(J)$" should read "$C(p)[\mathrm{B1}]w(J)$, resp. $C(p)[\mathrm{B1}]^{p'-1}v(J)$ for the dual conditions". No conclusion changes.
3. Lemma 1.2 is not needed in Theorem A(iii): every bound used there is global. It is correct, so this is optional.

Supplement (strengthens ambiguity 2; not needed for the verdict): NTV's Theorem 0.1 and NOTE's (A1_p) integrate over $J$. The
whole-line variant $\sup_\sigma\int_{\mathbb R}|T_\sigma(\chi_Jw)|^pv\le Cw(J)$ adds the tail
$\asymp\langle w\rangle_J^p\sum_{m\ge1}2^{-mp}v(A_m)$, with $A_m=J^{(m)}\setminus J^{(m-1)}$. This tail is controlled by (B1)+(B2), so the variant is
again equivalent. Proof sketch: put $W_m=w(J^{(m)})$, $|J|=1$.
- (B2) at $J^{(M)}$, restricted to the jumps $|\Delta_{J^{(m)}}w|=2^{1-m}|2W_{m-1}-W_m|$, gives $\sum_{m\le M}b_m\le C_{B2}W_M$ with $b_m=(2^{1-m}|2W_{m-1}-W_m|)^pv(A_m)$. Abel summation (since $W_m\uparrow$, boundary term included) gives $\sum_m(W_0/W_m)^pb_m\le\frac{2p-1}{p-1}C_{B2}W_0$. In steps with $|2W_{m-1}-W_m|\ge\frac14W_m$ we have $2^{-mp}W_0^pv(A_m)\le2^p(W_0/W_m)^pb_m$.
- In the other steps $W_m>1.6\,W_{m-1}$, and (B1) gives $2^{-mp}W_0^pv(A_m)\le C_{B1}W_0(W_0/W_m)^{p-1}$, a geometric series.

### C3 (Theorem B, identities (2.1)–(2.4)) — VALID
- (2.1)–(2.4) re-derived: $\frac{2ab}{a+b}(x-y)+(a-b)\frac{ax+by}{a+b}=ax-by$, and $\int_I|d^u_If|u=2|D^u_If|\frac{u(I_-)u(I_+)}{u(I)}=\frac{|I|}2H^u_I|D^u_If|$.
- (a) $C_{B1}\le\min(C_{A1},C_{A2}^{p-1})$; $C_{B2}\le(2/A_p)^pC_{A1}$ (random signs + Khintchine pointwise, using $|(w,h_I)h_I|=\frac12|\Delta_Iw|\chi_I$). Correct.
- (b) The duality step is exact: $|p_Iq_I|\langle w\rangle_I\int_Igv=|I||\Delta_Iv||\Delta_Iw|\langle g\rangle^v_I$. The first sum equals $4\sup_\sigma\int L_\sigma gv$, and the second is $\le2\beta_{p'}(C_{B2}w(J))^{1/p}$ by (2.4), Cauchy–Schwarz and (T1) in $L^{p'}(v)$. Correct.
- (c) Correct, including the dual constant $C_{B1}^{1/(p-1)}=C_{B1}^{p'-1}$ in the (A2) bound.
- Corollary B.1 follows.

### C4 (Theorem A) — VALID
- (i) Khintchine pointwise. Correct.
- (ii) The four products after applying (2.1) twice are bounded by $4\mathfrak N$, $4\beta_{p'}\mathfrak S$, $4\beta_p\mathfrak S_*$ and $4\beta_p\beta_{p'}\mathscr S(w,v,p)$. For the last one: (2.4) gives $4\int\sum_I\langle w\rangle_I\langle|d^w_If|\rangle^w_I\chi_I|d^v_Ig|v$, then Cauchy–Schwarz, the two-weight Stein inequality with $\varphi_I=|d^w_If|$ (note $\sum_I\varphi_I^2\chi_I=(S^wf)^2$), and (T1). Correct.
- (iii) $\Sigma_a$, $\Sigma_3$, $\Sigma_4$, and $P_*(g)\le S(gv)+(\sum_I(\langle v\rangle_I\langle|d^v_Ig|\rangle^v_I)^2\chi_I)^{1/2}$ were all re-derived. $C_{B1}\le3^{p/2}\mathfrak S^p$ is correct, since $\Delta_{J^{(k)}}(\chi_Jw)=\pm2^{1-k}\langle w\rangle_J$ and $\frac14\sum_{k\ge1}4^{1-k}=\frac13$.
- The cited tools are used within their hypotheses (§1). (T3) is cited but unused.

### C5 (Theorem C; Lemmas 4.1–4.3) — VALID
- Lemma 4.1: $|\frac12\Delta_I(fw)-\frac12\Delta_Iw\langle f\rangle^w_I|=\frac12H^w_I|D^w_If|=\langle w\rangle_I\langle|d^w_If|\rangle^w_I$. Both directions and the equivalences $\mathfrak S\approx\mathfrak P+\mathscr Q$, $\mathfrak S_*\approx\mathfrak P_*+\mathscr Q$ are correct.
- Lemma 4.2: the Rubio de Francia iteration is correct ($\|\tilde\varphi\|\le2\|\varphi\|$, $M\tilde\varphi\le2r'\tilde\varphi$, $\langle h^2\rangle^w_I\le2r'(\langle h\rangle^w_I)^2$, $\|h\|^2_{L^p(w)}=\|\tilde\varphi\|_{L^r(w)}$). It agrees with [LT] Prop. `p:Pi-WtPi` at q = 2.
- Lemma 4.3:
  - (T5) with $\alpha_I=|\Delta_Iw|^2/(4w(I))$: direct testing is $2^{-p}$(B2_p), dual testing is (LT_p) exactly.
  - (T7) with $c_I=\frac12\Delta_Iv$, $s=p'<2$: testing constant $2^{-p'}C_{B3}$; the lower bound comes from $f=\chi_J$.
  - $T_0$: (T5) with $\alpha_I=|p_Iq_I|/|I|$ gives exactly (B4_p), (B5_p).
- Assembly into Theorem C: correct.
- Wording fix (optional): for $p<2$, "apply the $p'>2$ statement to the pair $(w,v)$" should say "to the swapped problem (input weight $v$, output weight $w$, exponent $p'$)". The displayed $C^*_{LT}$ is the right quantity.

### C6 (Corollary C.1) — VALID
- Quantitative: (ii) ⇒ (i) by the upper bound in Theorem C. (i) ⇒ (ii) because $[w,v]_{p,p}\lesssim\mathfrak S\lesssim\mathfrak N$ and $C_{LT}^{(p-2)/(2p)}\lesssim\mathfrak N$.
- Qualitative version: correct, because Theorem A/C hold in $[0,\infty]$.
- Fix (NOTE only): harmonize the M2 ledger row with Cor. C.1, i.e. use "(b_p) ⇒ (LT_p)". The form "(b_p) + $[w,v]_{p,p}<\infty$ ⇒ (LT_p)" is equivalent given M1, but the reduction "Q_p ⟺ M1 ∧ M2" is stated with the former.

## 3. C7, C8, C10 and the numerics (evidence items)

### C7 ($v\equiv c$) — VALID WITH FIX
- The chain (B1_p) ⟺ $\|w\|_\infty\le(C/c)^{1/(p-1)}$ ⇒ (E_p) ⇒ (b_p) ⇒ (B1_p) is correct, and $\|fw\|_{L^p}\le\|w\|_\infty^{1/p'}\|f\|_{L^p(w)}$.
- Fix: the step $\|T_\sigma\varphi\|_{L^p}\le\beta_p\|\varphi\|_{L^p}$ is **not** (T1), which is the square-function inequality. Cite Burkholder's martingale-transform inequality (Burkholder 1984, constant $p^*-1=\beta_p$). Alternatively, use the two-sided square-function inequality and replace $\beta_p$ by $\beta_p^2$.

### C8 (Vuorinen's example) — VALID
- $|\Delta_{Q_0^{(m)}}v|=2^{1-m}$, and $\sum_{m=k}^K4^{1-m}\approx4^{-k}$ on $R_k$.
- $w(R_k)=2^{k(p'-1)}2^{k-1}$, so each $k$ contributes $\asymp\frac12$, and the (B3) ratio at $J=Q_0^{(K)}$ is $\asymp K$. Re-derived.

### C10 (saturated spines) — VALID; independently reproduced and strengthened
- The algebra is correct: $\alpha\theta^{p-1}=1$ gives $(\alpha\theta)^{p/(p-2)}\theta/2=\alpha/2$ and $\alpha^{p'}\theta/2=\alpha/2$.
- The C10 conclusion, "(B1)+(B2) do not bound $C_{LT}$", is correct as a statement about constants.
- Independent code (`code_audit/tree_consts.py`) evaluates all seven quantities as suprema over **all** dyadic $J$ of the depth-$N$ tree, not only the spine intervals. It reproduces `code_A/spine_check.py` to 4 digits (p = 3, α = 2: B2 = 0.5685; N = 16: B3 = 36.96; N = 128: B3 = 291.1, LT = 2.01).
- Strengthening: in the critical spine (α = 2), **(B4) also stays bounded**. It tends to $4^p$: 63.25, 64, 64, 64 at N = 16, 32, 64, 128 for p = 3, and 231.5, 255.4, 256, 256 for p = 4. So (B1)+(B2)+(B4) ⇏ (LT_p) as well, and any proof of M2 must use (B3) or (B5).
- Also: (B5) and the M1 quantity $C_{MQ}$ (§4.1) grow linearly in N, like (B3). At p = 3, N = 16/32/64/128: B5 = 35/72/147/295, MQ = 11/22/42/84.
- The constructor's numerics are reproducible and match the analytic rates.

## 4. Killer duty: M1, M2, M2′

### 4.1 A scalar (Sawyer-type) form of the quadratic $A_p$, hence of M1 [proved here]
Let $p>2$, $r=p/2$, $r'=p/(p-2)$. Define the dyadic operator $\mathcal M_{v,w}\psi(x)=\sup_{Q\ni x}\langle w\rangle_Q\langle|\psi|v\rangle_Q$ and
$$C_{MQ}:=\sup_J\frac1{v(J)}\int_J\sup_{I\subseteq J,\ I\ni x}\big(\langle v\rangle_I\langle w\rangle_I\big)^{r'}w(x)\,dx .$$
**Claim.** $[w,v]_{p,p}^2\le\|\mathcal M_{v,w}\|_{L^{r'}(v)\to L^{r'}(w)}\le r\,[w,v]_{p,p}^2$ and $C_{MQ}\le\|\mathcal M_{v,w}\|^{r'}\le(2r)^{r'}C_{MQ}$.
Hence $[w,v]_{p,p}\approx_pC_{MQ}^{(p-2)/(2p)}$.

*Proof.*
- Put $\lambda_Q=a_Q^2$. The quadratic $A_p$ inequality reads $\|\sum_Q\lambda_Q\langle w\rangle_Q^2\chi_Q\|_{L^r(v)}\le[w,v]^2\|\sum_Q\lambda_Q\chi_Q\|_{L^r(w)}$. Pair the left side with $0\le\psi\in L^{r'}(v)$ and use $\langle w\rangle_Q^2\int_Q\psi v=\int_Q\langle w\rangle_Q\langle\psi v\rangle_Q\,w$; Hölder gives the first inequality.
- Conversely, linearize $\mathcal M_{v,w}\psi$ on a finite family by disjoint sets $E_Q\subseteq Q$ and pair with $0\le\phi\in L^r(w)$. With $\lambda_Q:=w(Q)^{-1}\int_{E_Q}\phi w$ we get $\int\mathcal M_{v,w}\psi\,\phi w=\sum_Q\lambda_Q\langle w\rangle_Q^2\int_Q\psi v$, and $\|\sum_Q\lambda_Q\chi_Q\|_{L^r(w)}\le r\|\phi\|_{L^r(w)}$ by duality and Doob in $L^{r'}(w)$.
- $\mathcal M_{v,w}\psi=\sup_Q\beta_Q\langle|\psi|\rangle^v_Q\chi_Q$ with $\beta_Q=\langle v\rangle_Q\langle w\rangle_Q$. Sawyer's proof for the dyadic maximal function uses nothing about $\beta_Q\ge0$:
  - take level sets $\{\mathcal M\psi>2^k\}$, maximal intervals $Q^k_j$, and the disjoint sets $E^k_j=Q^k_j\setminus\{\mathcal M\psi>2^{k+1}\}$;
  - restricted testing gives the Carleson condition $\sum_{Q^k_j\subseteq R}\beta_{Q^k_j}^{r'}w(E^k_j)\le C_{MQ}\,v(R)$;
  - conclude with the Carleson embedding in $L^{r'}(v)$.
- The lower bound is the test $\psi=\chi_J$. ∎

Consequences.
1. **Theorem C becomes fully scalar.** For $p>2$,
   $\mathfrak N\approx_pC_{MQ}^{(p-2)/(2p)}+C_{B2}^{1/p}+C_{B3}^{1/p'}+C_{B4}^{1/p}+C_{B5}^{1/p'}+C_{LT}^{(p-2)/(2p)}$.
   (B1) is absorbed, since the single-interval part of $C_{MQ}$ is exactly $C_{B1}^{2/(p-2)}$: $(\langle v\rangle_J\langle w\rangle_J)^{r'}w(J)/v(J)=(\langle v\rangle_J\langle w\rangle_J^{p-1})^{2/(p-2)}$.
   This is a complete Sawyer-type characterization of (E_p): each condition is tested on indicators. I suggest adding it to the write-up.
2. **M1 and M2 are parallel.** Both are scalar dual-testing conditions on the side of exponent $r'$, with the same homogeneity $\Lambda^{2/(p-2)}$:
   - (M1) $\int_J\sup_{I\subseteq J,I\ni x}(\langle v\rangle_I\langle w\rangle_I)^{r'}w\lesssim_{K_b}v(J)$;
   - (M2) $\int_J\big(\sum_{I\subseteq J,I\ni x}\tfrac14q_I^2\langle v\rangle_I\langle w\rangle_I\big)^{r'}w\lesssim_{K_b}v(J)$.
3. Grouping points by their maximizing interval, $C_{MQ}$ can exceed $C_{B1}^{2/(p-2)}$ only through *nested* families of intervals. Along them, $v$-mass is reused across scales while a fixed fraction of the $w$-mass is released at each scale.
4. Novelty of 4.1: not found stated ([Vu17] §3, [LT], [HV18]). It is a routine duality-plus-Sawyer argument; I use it as a tool and do not claim it.

### 4.2 Anatomy of a putative counterexample (heuristic only)
Using 4.1, M1 fails with (b_p) finite only if there are nested generations $I_0\supset I_1\supset\cdots$ with three properties:
- (B1) nearly saturated;
- most $v$-mass passed to the next generation;
- a fixed fraction θ of the $w$-mass released in each generation.

Passing the $v$-mass on at saturation forces $\langle v\rangle$ to grow by about $|I_k|/|I_{k+1}|$ per generation.
- If this happens along dyadic steps where averages nearly double, those steps are jumps with $|p_I|\approx2$. The released $w$-mass then sees $\sum|\Delta_Iv|^2\gtrsim\langle v\rangle_{I_k}^2$, and its (B3) contribution is $\asymp C_{B1}^{p'-1}\theta\,v(I_k)$. Its MQ contribution is $\asymp C_{B1}^{2/(p-2)}\theta\,v(I_k)$. So (B3) diverges at the same rate (this is the C10 mechanism).
- Making the jumps small by spreading $v$ over many children forces the gaps that hold the released $w$-mass to be small, so $w$ is large there, and (B1) at small scales forces $v$ to be small near the gaps.
  - Single-gap check: a gradual transition (relative jumps δ) over $L$ scales gives $\langle v\rangle_G\approx(1-\delta)^L\langle v\rangle_{I_k}$.
  - But (B1) on the gap $G$ (with $|G|=2^{-L}|I_k|$) needs $\langle v\rangle_G\lesssim(\theta2^L)^{1-p}\langle v\rangle_{I_k}$.
  - So $(1-\delta)2^{p-1}\lesssim1$, i.e. jumps of fixed size, which (B3) charges.
  - Halo cost (rough count): if the drop by the fixed factor $1-c$ is spread over a halo of $L$ levels around each gap, the halo siblings lose a fraction $\approx2c/L$ of the generation's $v$-mass. This loss is on top of the released $w$-fraction, which is $\lesssim p'2^{-L}$ per gap and halo. So after a generation only $\approx(1-2c/L)$ of the $v$-mass is available for reuse, and the MQ sum $\sum_{\rm gen}\theta\,v(\mathrm{gen})$ stays $\lesssim p'L2^{-L}/(2c)$. Short halos keep (B3) proportional to MQ; long halos stop MQ from accumulating.
  - I could not turn this into a proof, e.g. for configurations where halos of different generations share $v$-mass.

This agrees with the constructor's §5.3. It is not a proof.

### 4.3 Examples and numerics (evidence only; code in `code_audit/`)
Normalized ratios (scale-invariant under $v\to\lambda v$, $w\to\mu w$):
- $\rho_{LT}=C_{LT}^{(p-2)/2}/K$ and $\rho_{MQ}=C_{MQ}^{(p-2)/2}/K$, with $K=\max(B1,B2,B3^{p-1},B4,B5^{p-1})$;
- $\rho'_{LT}=C_{LT}^{(p-2)/2}/\max(B1,B3^{p-1})$ (tests M2′) and $\rho'_{MQ}=C_{MQ}^{(p-2)/2}/\max(B1,B3^{p-1})$.

Note $\rho_{MQ}\ge B1/K$ always, and $\rho_{MQ}=1$ is attained trivially by one interval. A counterexample to M1, M2 or M2′ needs the corresponding ratio to be unbounded.

| Family | Size | p | sup ρ_LT | sup ρ_MQ | sup ρ′_LT | sup ρ′_MQ |
|---|---|---|---|---|---|---|
| C10 spine, α = 2 (analytic family) | N = 16…128 | 3, 4 | → 0 | → 0 | → 0 | → 0 |
| spines, all $2N$ parameters optimized (L-BFGS-B + Nelder–Mead, 6 restarts) | N = 4, 8, 12, 16, 24 | 3 | 0.20, 0.22, 0.19, 0.20, 0.23 | 1.000 (all N) | 0.95, 1.01, 1.03, 0.89, 0.95 | — |
| same | same | 4 | 0.079, 0.095, 0.096, 0.093, 0.093 | 1.000 (all N) | 0.49, 0.49, 0.55, 0.52, 0.49 | — |
| general trees, every node free ($2(2^n-1)$ parameters, L-BFGS-B, 6 restarts per entry) | n = 4, 5, 6, 7 | 3 | ≤ ρ′_LT | 1.000 (all n) | 1.09, 1.10, 0.87, 1.00 | 1.000 (all n) |
| same | same | 4 | ≤ ρ′_LT | 1.000 (all n) | 0.48, 0.53, 0.52, 0.47 | 1.000 (all n) |

Scripts: `tree_consts.py` (evaluator), `spine_opt.py` (exact O(N²) spine evaluator plus optimizer, cross-checked against `tree_consts.py` to 6 digits), `tree_opt.py` (general trees). Raw outputs were kept in `/tmp` (not in the repo).
Caveat on the M1 searches: $\rho_{MQ}$ and $\rho'_{MQ}$ are $\ge1$ wherever B1 dominates the normalization, and they are locally flat at the value 1. The optimizer therefore sits on that plateau unless a nested family beats the single-interval term. So these searches are weaker evidence for M1 than the $\rho'_{LT}$ searches (non-flat objective, maxima about 1.1 at p = 3 and 0.55 at p = 4) are for M2′.

- C10 at α = 2: $B1=1$; B2 and B4 bounded ($B4\to4^p$); B3, B5, LT and MQ all grow linearly. Data at p = 3, N = 16/32/64/128: B3 = 37/73/146/291, LT = 0.19/0.45/0.97/2.01, MQ = 11/22/42/84.
- Vuorinen's example (C8): $C_{MQ}=\infty$ and (B3) diverges linearly.
- Caveat: trees of depth ≤ 7 cannot show slow (e.g. logarithmic) divergence. The spine families (analytic up to N = 128, optimized up to N = 24) only partly cover this.

**Verdict on the killer duty.** I found no counterexample to M1, M2 or M2′. Every mechanism I tested that makes $C_{MQ}$ or $C_{LT}$ large makes (B3) large at a comparable or faster rate. The evidence favors M1 and M2′, hence M2, i.e. a *positive* answer to Q_p. This is evidence only. Both lemmas remain open.

## 5. Literature and novelty

**Searches performed (Dec 7, 2026).**
- OpenAlex: all 272 works citing NTV 1999 (W1842691486, `filter=cites:`), titles scanned. Details or abstracts fetched for about 20 relevant ones:
  - Scurry 2010; Beznosova 2016; Beznosova–Chung–Moraes–Pereyra 2016/17; Cascante–Ortega 2016;
  - Hytönen–Vuorinen 2018; Vuorinen 2015–17 and thesis; Thiele–Treil–Volberg 2015;
  - Chung–Huang–Moraes–Pereyra–Wick 2025; Chung–Moraes–Pereyra–Wick 2025;
  - Osękowski 2017; Bañuelos–Osękowski 2017; Chung 2026.
- arXiv API, abstract field:
  - "Haar multipliers" ∧ "two weight"/"two-weight"; "martingale transforms" ∧ "two weight"; "square function" ∧ "two weight" ∧ dyadic;
  - "quadratic testing"; "quadratic A_p"/"quadratic Muckenhoupt"; "t-Haar multipliers"; "martingale multipliers" ∧ weighted;
  - "Haar shift" ∧ "two weight" ∧ "L^p"; "vector paraproduct" ∧ "two weight"; "testing conditions" ∧ "p≠2".
- arXiv author queries: Thiele–Treil–Volberg, Kangas, Hänninen, Lacey (square function), Kakaroumpas, Kakaroumpas–Treil.
- Full texts read: [Vu16] arXiv:1412.2127, [Vu17] arXiv:1504.05759, [LT] arXiv:1507.05570, [Tr12] arXiv:1201.1455, and NTV (`data/src/P011`).
- Under "Kangas" I found no work on two-weight dyadic $L^p$ theory (only unrelated hits).

**What exists.**
1. $L^2$ theory for the family, for single multipliers and for square functions:
   - NTV 1999; NTV 2008 (individual Haar multipliers, well-localized operators);
   - Chung–Huang–Moraes–Pereyra–Wick (J. Geom. Anal. 2025, arXiv:2303.14556): $t$-Haar multipliers, three weights, $L^2$ only;
   - Chung–Moraes–Pereyra–Wick (J. Geom. Anal. 2025, arXiv:2501.16272): weighted square function $S_w$ and $t$-Haar multipliers, $L^2$ only;
   - Beznosova–Chung–Moraes–Pereyra (sufficient $L^2$ conditions); Kakaroumpas 2017 (sharpness of a sufficient two-weight $L^2$ square-function bound);
   - Thiele–Treil–Volberg 2015 (one weight, $L^2$, non-homogeneous).
2. Two-weight $L^p$ theory with quadratic ($\ell^2$-valued) conditions:
   - [Vu16] (well-localized operators; reports Nazarov's unpublished $p\ne2$ example for "a certain operator related to Haar multipliers");
   - [Vu17] Theorems `two weight square` and `two weight shift`; Hytönen–Vuorinen 2018;
   - Sawyer–Wick 2023 and Alexis–Luna-Garcia–Sawyer–Uriarte-Tuero 2023 (Hilbert and Riesz transforms; the scalar T1 theorem fails for $p\neq2$).
3. Scalar $L^p$ testing for paraproduct-type objects: [LT] (one testing condition for $p\le2$; for $p>2$, plus adjoint testing of $\widetilde\Pi$, with a separating example); Cascante–Ortega–Verbitsky; Scurry 2010.
4. Positive dyadic operators: [LSUT], [Tr12], Hänninen, Hänninen–Hytönen–Li. Used as tools only.

**Closest known characterization of (E_p).** [Vu17] Theorem `two weight shift` (TeX l. 739), applied with κ = 0 to $\mathscr T=\{T_\sigma\}$, characterizes the **$\mathcal R$-boundedness** of the family by quadratic testing, assuming the quadratic $A_p$ condition. Two points:
- [Vu17]'s Corollary (TeX l. 1048) for "all shifts with parameters (0,0)" is **not** about $\{T_\sigma\}$. His shifts may use non-cancellative Haar functions $h^0_I$ (TeX l. 670–683), so that family also contains positive averaging operators and paraproduct-type operators.
- For $\{T_\sigma\}$, $\mathcal R$-boundedness and uniform boundedness coincide. [Vu17] states this only for $p\le2\le q$ (TeX l. 722, 748). It follows by running the proof of Theorem A(iii) with $\ell^2$-valued $f,g$ (sketch):
  - Burkholder's inequality for Hilbert-space-valued martingales;
  - the Stein inequality via $(\sum_u(\langle f_{Q,u}\rangle^\sigma_Q)^2)^{1/2}\le\langle(\sum_uf_{Q,u}^2)^{1/2}\rangle^\sigma_Q$;
  - Marcinkiewicz–Zygmund for $S(\cdot w)$, and positivity for $T_0$.

So the literature already yields "(E_p) ⟺ $[w,v]_{p,p}<\infty$ + quadratic testing of $\{T_\sigma\}$". Theorem C replaces the quadratic testing by the scalar conditions (B2)–(B5) plus (LT_p), and §4.1 makes the $A_p$ part scalar too. I recommend that NOTE's "Known results" add [Vu17] `two weight shift` (κ = 0, $\mathcal R$-bounded form) with these two remarks.

**Classification.**

| Item | Status | Basis |
|---|---|---|
| Theorem B ((a_p) ⟺ (b_p)) | NEW AS FAR AS WE CAN TELL | The p = 2 case is implicit in NTV (both lists are equivalent to (E_2)). No $p\ne2$ statement found. The proof is elementary |
| Theorem A ($\mathfrak N\approx\mathfrak S+\mathfrak S_*+\mathfrak T_0$) | PARTLY KNOWN | p = 2 is NTV's reduction (NTV §2: disbalanced Haar functions, square-function parts plus $T_0$). The splitting (2.1) is also [Vu17]'s (TeX l. 607–620). The $L^p$ statement for the uniform family was not found |
| Lemmas 4.1 + 4.3 (scalar two-weight characterization of $S(\cdot\sigma)$) | PARTLY KNOWN | The combination of [Vu17]'s splitting with [LT]. Lemma 4.3, first bullet, is literally [LT] Thm `t:SqPara-p>2` with $b_I=\frac12\Delta_Iw\chi_I$. Not found stated as a corollary ([LT] l. 185 contrasts with [Vu17] but does not state it) |
| Theorem C | NEW AS FAR AS WE CAN TELL | All ingredients known. A scalar characterization of (E_p) for $p\ne2$ was not found; only the quadratic, $\mathcal R$-bounded analogue above follows from [Vu17] |
| Cor. C.1 (reduction to M1 ∧ M2) | NEW AS FAR AS WE CAN TELL | — |
| C8 | KNOWN example ([Vu17] §6); the check that it fails (B3) is new but trivial | — |
| C10 | NEW AS FAR AS WE CAN TELL (model computation) | — |
| §4.1 (maximal form of quadratic $A_p$) | routine; not found stated; not claimed | — |
| P011-Q1 itself | STILL OPEN | No paper proves or refutes sufficiency of the copied list for $\{T_\sigma\}$ at $p\neq2$. Nazarov's example ([Vu16] §4) concerns one operator; Sawyer–Wick and Alexis et al. concern Hilbert/Riesz transforms |

## 6. Verdicts

| Item | Verdict | Fixes (all minor, fully specified) | Novelty |
|---|---|---|---|
| C1 Lemma 1.1 | VALID | — | routine |
| C2 Lemmas 1.2–1.3, Remark 1.4 | VALID WITH FIXES | (i) $\varepsilon_k=+1$ in Lemma 1.3(i). (ii) Remark 1.4 and NOTE ambiguity 2, dual conditions: (B3) $C^{\subseteq}\le2^{p'/2}(C^{\subsetneq}+2^{p'}C_{B1}^{p'-1})$; extra term $\le4^pC_{B1}w(J)$ for (B4) and $\le4^{p'}C_{B1}^{p'-1}v(J)$ for (B5) | routine |
| C3 Theorem B | VALID | — | NEW AS FAR AS WE CAN TELL |
| C4 Theorem A | VALID | optional: drop the unused (T3) and the unneeded Lemma 1.2 | PARTLY KNOWN |
| C5 Theorem C | VALID | optional wording for $p<2$ ("swapped problem") | NEW AS FAR AS WE CAN TELL |
| C6 Cor. C.1 | VALID | NOTE: make the M2 ledger row read "(b_p) ⇒ (LT_p)" | NEW AS FAR AS WE CAN TELL |
| C7 | VALID WITH FIX | cite Burkholder's martingale-transform inequality, constant $p^*-1$ (not (T1)), or use $\beta_p^2$ | trivial |
| C8 | VALID | — | known example |
| C10 | VALID | none; strengthened here: (B4) also bounded, so (B1)+(B2)+(B4) ⇏ (LT_p) | new model computation |
| M1 | OPEN | evidence for (no counterexample; §4) | — |
| M2, M2′ | OPEN | evidence for M2′, hence M2 (§4) | — |

Scope note: `constructor_B.md` (created 10:14, after the audited version) is a stub with conventions only and makes no claims. It was not audited. Its conventions agree with NOTE §2; its (LT_p) omits the factor $\frac14$, which changes $C_{LT}$ by $4^{-r'}$ only.

Status of this file: COMPLETE.
