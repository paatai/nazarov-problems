# Hostile audit of constructor B (with literature-novelty duty) — N031 / P114-Q2

Curated by Paata Ivanisvili

Version audited: `constructor_B.md` as of 2026-12-07 11:45 (44061 bytes), with `code_B/dp3.py` and `code_B/dp2_check.py`.
Auditor's code: `code_auditB/indep3.py` (size 3) and `code_auditB/indep2.py` (size 2). Neither imports `code_B`. `indep2.py` builds DP26's
size-two weight directly from the mass table. Third-party sources were downloaded to `/tmp/auditB/` and are not saved in the repository:
DP26 = arXiv:2611.29784v1 (TeX `SurpriseW_v1_arXiv.tex`, 983 lines), DPTV = arXiv:2402.06961, BYY = arXiv:2609.33560, and the items in §6.

STATUS: complete (final save 2026-12-07 12:25 UTC; earlier saves 11:58 and 12:20 UTC). Verdict block appended to `AUDIT.md` at 12:24 UTC.

## Verdicts

| Item | Verdict |
|---|---|
| (1) Main bound, Theorem D: $N_d(Q)\ge0.0215\,Q^{3/2}$ for every $d\ge3$, $Q\ge1564$ (dyadic characteristic) | **VALID WITH FIXES.** No mathematical error found. Fixes F1 (scope sentence) and F2 (credit and novelty paragraph) are wording only (§7) |
| (1) Side claims, Corollary 3.1 ((X) false in $d=3$, $(H_C)$ constant grows like $Q$, sum form fails, $T_{loc}\ge N^{3/2}/6$) | **VALID** (remark R1 in §2) |
| (2) Theorem E, $d=2$: $N_2(Q)\ge c\,Q\sqrt{\log Q}$ | **VALID as a conditional result.** The transfer is complete given DP26 Lemma 10 (`lem:binary`) and Lemma 11 (`lem:exampleQ`). Lemma 12 is re-proved in B. I re-checked Lemma 11's short proof, so in effect only Lemma 10 is assumed |
| Numerics | **VALID.** Every table of B §5 is reproduced, including the size-two value iteration. Independent code agrees to 10 digits |
| Formulation | The dyadic reading matches P114 §5 (TeX l. 1660) and NOTE §2(b). Theorem D answers the source's general-$d$ question negatively for each $d\ge3$. It does **not** answer NOTE's locked question, which is about $N_2$. The classical characteristic remains open (B6 is correct) |
| Novelty | **NEW AS FAR AS WE CAN TELL** as a stated theorem. It is a short corollary of DP26 §4 (weight, test pair, trace formula) plus the observation that for the positive operator the pairing is a variance. A 2025 survey sentence that seems to claim this as known must be addressed (§6, F2) |

---

## 0. DP26 facts used by constructor B, checked against the preprint

DP26 environments share one counter: Theorem 1 `thm:main`, Theorem 2 `thm:alternating-size-three`, Lemma 3 `lem:trace`, Lemma 4
`lem:stopping`, Lemma 5 `lem:center`, Lemma 6 `lem:refine`, Remark 7, Proposition 8 `prop:selection`, Corollary 9 `cor:sibupper`,
Lemma 10 `lem:binary`, Lemma 11 `lem:exampleQ`, Lemma 12 `lem:drift`, Lemma 13 `lem:log`, Remark 14. B's numbering (Lemmas 10, 11, 12)
is correct.

| Used by B | DP26 location | Agrees? |
|---|---|---|
| characteristic $\sup_{I\in\mathcal D}\|\langle W\rangle_I^{1/2}\langle V\rangle_I^{1/2}\|^2$ | (eq:A2), §1 | yes; equals NOTE's $[W]^{dy}_{\mathbf A_2}$ |
| size-3 weight: active steps; $p=2^j/\sqrt N$ on exits of step $j$ and $2^N/\sqrt N$ on intervals reaching step $N$; $b=\sum_{j<N}2^{-j/2}\sum_{\mathcal I_j}\eta_I$; quadratic form | §4 "The weight" (TeX l. 783–811) | yes, verbatim |
| $p_I=\frac{2^j}{\sqrt N}(1+\frac{N-j}2)$ | (eq:three-p-average) | yes |
| $f=Ve_1=p(1,b,b^2/2)^t$, $g=We_3=p(b^2/2,-b,1)^t$, $f\cdot g=0$, $\|f\|^2_W=\|g\|^2_V=p(R_0)$ | §4 (l. 815–821) | yes |
| trace formula $\mathrm{tr}(W(x)V(y))=1+\frac{p_x}{p_y}+\frac{p_y}{p_x}+(p_x+p_y)\delta^2+\frac14p_xp_y\delta^4$ | §4 "The characteristic" (l. 870–875) | yes (re-derived independently) |
| DP26's own bound $cN\le[W]\le C_0N$ for the size-3 weight | §4 (l. 876–898), constants not explicit | B re-proves it with explicit constants (Lemma 2.2) |
| size-2 weight (two continuing grandchildren, mass table, `eq:path`, `eq:example`) | §3.1 (l. 564–591) | yes |
| Lemma 10 `lem:binary` (binary second moment) | l. 556–561, proof §3.3 | statement quoted correctly |
| Lemma 11 `lem:exampleQ` ($N/8\le[W]\le C_0N$, uniform in the biases) | l. 593–612 | statement quoted correctly |
| Lemma 12 `lem:drift` | l. 621–640 | statement quoted correctly; B re-proves it with $w_k=\gamma_k$ |
| $\mathbb P_a$-mass of a sign path $2^{-j}\Lambda_j$; conditional law $(1+\omega a_j)/2$ | l. 613–620 | yes |
| `eq:testsplit` (testing split in Schur coordinates) | l. 230–236 | yes. B uses it with $L_{\mathcal I}$ in place of $T^R$; it is an algebraic identity, valid for any linear operator acting coordinatewise |

DP26 makes no statement about sparse operators; its only sparse-related item is a bibliography entry for Lerner.

---

## 1. Claim (1): Theorem D, line by line

### 1.1 Lemma 1.1 and Proposition 1.2 (variance identity, cross terms, duality)
- Lemma 1.1(1). $\mathsf N^{\mathsf T}e_1=0$ gives $E(b)^{\mathsf T}e_1=e_1$, so $Ve_1=E(b)D(p)^{-1}e_1=p(1,b,b^2/2)$. The third column of $W$ is $p(b^2/2,-b,1)$:
  only the last square of the quadratic form contains $z_3$. Hence $f\cdot g=p^2(b^2/2-b^2+b^2/2)=0$. Correct.
- Lemma 1.1(2). $\langle Wf,f\rangle=V_{11}=p$ and $\langle Vg,g\rangle=W_{33}=p$. Correct.
- Lemma 1.1(3). $\langle f\rangle_I\cdot\langle g\rangle_I=\frac12p_I(pb^2)_I-(pb)_I^2+\frac12(pb^2)_Ip_I=p_I(pb^2)_I-(pb)_I^2=p_I^2\mathrm{Var}_{p,I}(b)\ge0$.
  This holds for every interval, dyadic or not. Correct.
- Proposition 1.2. The duality step is Cauchy–Schwarz with $W^{1/2}$ and $W^{-1/2}$. The norms are $\|f\|^2_{L^2(W)}=\|g\|^2_{L^2(V)}=p(R)$.
  For **every** dyadic family the pairing $\int L_{\mathcal S}f\cdot g=\sum_I|I|\langle f\rangle_I\cdot\langle g\rangle_I$ has only nonnegative terms:
  - $I\cap R=\emptyset$ gives $0$;
  - $I\supsetneq R$ gives $(|R|^2/|I|)\langle Ve_1\rangle_R\cdot\langle We_3\rangle_R\ge0$, by Lemma 1.1(3) applied on $R$;
  - $I\subseteq R$ gives $|I|p_I^2\mathrm{Var}\ge0$.

  So "positivity of every cross term" holds as claimed, with no cancellation. Correct.
- Independent check (`indep3.py random`): random step weights with $p=e^{N(0,1)}$ and $b\sim N(0,1)$, at all dyadic levels. The minimum of
  $\langle f\rangle_I\cdot\langle g\rangle_I/(p_I(pb^2)_I)$ is $-4.4\cdot10^{-16}$, i.e. zero up to rounding.
- Auditor's generalisation, used in §5. For $W=E(-\Phi)^{\mathsf T}\mathrm{diag}(w_0,w_1,w_2)E(-\Phi)$ with any positive $w_k$ and real $\Phi$, on every interval $I$:
  $$\langle Ve_1\rangle_I\cdot\langle We_3\rangle_I=\frac1{2|I|^2}\iint_{I\times I}w_0(x)^{-1}w_2(y)\,(\Phi(x)-\Phi(y))^2\,dx\,dy\ \ge0 .$$
  B's case is $w_0=1/p$, $w_1=1$, $w_2=p$.

### 1.2 Definition 2.1 against DP26 §4; sparseness
- The tree, $p$, $b$ and $W$ agree with DP26 §4 (table in §0). $W$ is constant on the exits and final intervals, which partition $R_0$, so $W$
  is a positive definite step function with finitely many values ($\det W=1$). Hence $W,V\in L^1$.
- $\frac12$-sparseness. $E_I=I_{--}\cup I_{+-}$ has $|E_I|=\frac12|I|$. Later active intervals lie in $I_{-+}\cup I_{++}$, and disjoint
  intervals have disjoint $E$'s, so the $E_I$ are pairwise disjoint. Correct. The family is finite ($2^N-1$ intervals).
- Consistency with the known linear bound for *simple* families (each interval has at most one $\mathcal S$-child; P114 §5.3, Lemma 5.7;
  DPTV TeX l. 714–723). B's family has two $\mathcal S$-children per interval ($2^j$ active intervals at step $j$), so it is not simple.
  This matches DPTV's remark that a counterexample cannot be a weight with finitely many singularities and a simple family.

### 1.3 Lemma 2.1 (closed forms)
I re-derived every item.
- (1) The exits of step $j+r$ fill a fraction $2^{-r-1}$ of $I$ and the final intervals fill $2^{-M}$. Hence $p_I=c2^j(1+\frac M2)$ and
  $(1/p)_I=(2+4^{-M})/(3c2^j)$.
- (2) The two halves of an active $K$ consist of an exit and a continuing interval of the same steps, so they carry equal $p$-mass. Hence
  $\int_K\eta_Kp=0$ and $b^p_I=B_I$.
- (3) Orthogonality in $L^2(p\,dx)$ gives $\int_Iu^2p=c4^{-j}\sum_{i<M}2^{-i}(1+\frac{M-i}2)=c4^{-j}(1+M-2^{-M})$; both elementary sums check.
- (4) $\langle u^2\rangle_I=\frac43 2^{-j}(1-4^{-M})$.
- (5) Path representation. The $p$-mass of the event $\{\tau=t,\epsilon_0=e_0,\dots,\epsilon_t=e_t\}$ depends on $t$ only. So the signs are
  conditionally i.i.d. fair, and $E(\sum a_i\epsilon_i)^4=3(\sum a_i^2)^2-2\sum a_i^4$ gives the bound $12\cdot4^{-j}p_I$.

All correct. The `moments` mode of `indep3.py` is built on these path moments; it matches brute force for $N\le7$ to $10^{-10}$.

### 1.4 Lemma 2.2 (characteristic over all dyadic intervals)
- Trichotomy. Let $I$ be the smallest active interval containing $J$. Then $J=I$, or $J$ is a half of $I$, or $J$ lies in a grandchild of $I$.
  - If the grandchild is an exit, it is terminal.
  - If it is a continuing grandchild, it is active, contradicting minimality, unless $I\in\mathcal I_{N-1}$; then it is final.

  So every $J\in\mathcal D$ is covered, and on terminal intervals the value is $1$. Correct.
- $\lambda_{\max}\le\mathrm{tr}(\langle W\rangle_J\langle V\rangle_J)$, since the matrix is positive. The trace formula is re-derived from $E(-b(x))E(b(y))=E(-\delta)$.
- Centering identity (2.1). Re-derived: with $\int_Jup=0$, the odd-order mixed terms vanish. All coefficients ($2$, $2$, $\frac12$, $\frac32$) check.
- Active $J=I$. The four bounds $\frac{(2+M)(2+4^{-M})}3$, $\frac{14+10M}{3\sqrt N}$, $\frac{3(2+M)^2}{2N}$ and $\frac{3(2+M)^2}{2N}$ check.
  Each is increasing in $M$; the derivative of the first is $\ge2-\frac34\ln4>0$.
- Halves $J=I_\sigma$ (exit $\cup$ $K$). I re-derived
  - $p_J=c2^j(1+\frac M2)$ and $(1/p)_J\le\frac3{4c2^j}$, using $(1/p)_K\le1/(c2^{j+1})$;
  - $\langle pu^2\rangle_J\le\frac{cM}2$ and $\langle u^2\rangle_J\le\frac{2^{-j}}3$;
  - $\langle pu^4\rangle_J\le\frac32c2^{-j}(1+M)$.

  The case $M=1$ ($K$ final) is handled correctly. The comparison with $\tau_N$ uses $\frac{N+2}{12}\le\frac{9(N+2)^2}{4N}$, which is true.
- Numerical form. $\frac{(N+2)4^{-N}}3\le0.084$, $\frac{14}{3\sqrt2}=3.2998$ and $\frac{3(N+2)^2}N\le3N+18$, so $\tau_N\le\frac{11}3N+\frac{10}3\sqrt N+23.72$.
  For $N\ge400$: $(\frac{11}3+\frac16+\frac1{16})N=3.8958N\le3.9N$. Correct.
- Exact values (independent code, §4) stay below $\tau_N$ in every case. The maximum is attained at $J=R_0$, as B states.

### 1.5 Theorem D, parts (1)–(4)
- (3) For $I\in\mathcal I_j$: $|I|p_I^2\mathrm{Var}=|I|p_I\langle pu^2\rangle_I=\frac{2^{-j}}N(1+\frac M2)(1+M-2^{-M})$. Summing gives $\Sigma_N/N$, and $p(R_0)=\frac{N+2}{2\sqrt N}$,
  so $\Lambda_N=\frac{2\Sigma_N}{\sqrt N(N+2)}$. For example $\Sigma_4=32.25$ and $\Lambda_4=5.375$, which equals the brute-force pairing.
  The lower bound $\Sigma_N\ge N^3/6$ gives $\Lambda_N\ge N^{5/2}/(3(N+2))\ge N^{3/2}/6$ exactly when $N\ge2$.
  The asymptotics $\Sigma_N=\frac{N^3}6+N^2+O(N)$ check.
- (4) For $Q\ge1564$, $N=\lfloor Q/3.9\rfloor\ge401$, so $[W_N]\le3.9N\le Q$. Next, $N>Q/3.9-1\ge0.9975\,Q/3.9$ holds once $Q\ge1560$.
  Finally $(0.25577)^{3/2}/6=0.02156\ge0.0215$. $N_d$ is monotone in $Q$ by definition.
- Embedding into $d>3$: $W\oplus I_{d-3}$ keeps the characteristic, and the orthogonal invariant splitting gives the norm inequality. Correct.
  Complex scalars: the test functions are real and the duality step is valid over $\mathbb C$. Correct.
- (UB) in dyadic form: P114 Lemma 5.6 with Remark 4.5. This is the kernel-norm domination $\|V^{1/2}L_{\mathcal S}W^{1/2}\|\le\|\widetilde L\|$, and all
  characteristics are dyadic by P114 §5, first paragraph. Bickel–Wick Thm 1.4 also applies. Correct.
- Cross-check: the independent blind reconstruction recorded in `AUDIT.md` uses the same weight and test pair. It gets constant $1/11288$ for
  $Q\ge96$ via a cruder $[W]\le48N$, which is consistent.

**Conclusion on (1):** I found no error in Lemma 1.1, Prop. 1.2, Def. 2.1, Lemma 2.1, Lemma 2.2 or Theorem D(1)–(4).

---

## 2. Side claims (Corollary 3.1)

Constructor A's tools used here are dimension-free: Lemma 2.3 and Theorem B use only the $\mathbf A_2$ inequalities and the scalar weights $v_e$.
$[v_e]\le[W]$ holds for any family of intervals, since $v_e^{-1}=\min_{\langle z,e\rangle=1}\langle Wz,z\rangle$.
1. $T_{loc}\ge\Lambda_N\ge N^{3/2}/6$. $R_0$ has no strict ancestors, so $\Phi_{R_0}e_1=L_{\mathcal I}f$, and $\|\mathbf 1_{R_0}e_1\|_{L^2(V)}=\sqrt{p(R_0)}$. Correct.
2. (X) $\ge(\Lambda_N^2-8Q_N^2)p(R_0)$, from A's expansion (2.1) and Lemma 2.3 with $\eta=\frac12$. Correct.
   **R1:** A's (X) and M1 are stated for $2\times2$ weights. B refutes the $3\times3$ analogue and words it that way ("(X) is false for $3\times3$ weights").
   The factor 2 between the cross terms of A's (2.1) and the normalisation in M1 changes constants only.
3. $(H_C)$. Theorem B gives $1+2C\ge\frac{N^3/36}{8(3.9N)^2}=\frac N{4380.5}$, i.e. $C\ge\frac N{8761}-\frac12$. B states the weaker $\frac N{8800}-\frac12$, which is fine.
4. Sum form. In the one-weight case its right side is $\lesssim Q$ (P114 Remark 4.5), while the left side is $\ge0.0215Q^{3/2}$, so it fails. Correct.
   "The product form is sharp in $d=3$" is also correct on these weights: the lower bound forces $[W]^{sc}_{A_\infty}[V]^{sc}_{A_\infty}\gtrsim Q^2$,
   so both factors are $\asymp Q$.
5. Numerical side claims ($T_{loc}\approx0.117Q^{3/2}$, (X) $\approx0.0136Q^3p(R_0)$) are reproduced by `dp3.py testing` (§4).

**Conclusion on side claims:** VALID.

---

## 3. Claim (2): Theorem E ($d=2$)

DP26 lemmas used: Lemma 10 (`lem:binary`) is cited; Lemma 11 (`lem:exampleQ`) is cited; Lemma 12 (`lem:drift`) is re-proved in B §4 step 4.
- Step 1, sparseness: same as Theorem D(1). Correct.
- Step 2: the testing split `eq:testsplit` with $L$ in place of $T^R$ is an algebraic identity. $\|f\|^2_{L^2(W)}=\int p=1$. Correct.
- Step 3, commutator:
  - $L(pb)-bLp=-\sum_{I\ni x}p_I(b(x)-b^p_I)$, and $b^p_I=B_I$ (equal $p$-mass halves). Exchanging sums along the chain gives the stated formula.
  - $\sum_{I\supseteq K}p_I=\sum_{i\le k}(2s)^i$ gives $\gamma_k=\frac{2s-(2s)^{-k}}{2s-1}\in[1,3]$ for $N\ge4$ ($2s\ge\frac32$). On $F_N$, $\eta_{K_k}=\omega_{k+1}$.

  Correct.
- Step 4, drift. Under $\mathbb P_a$, $\mathbb E[\omega_{k+1}\mid\mathcal F_k]=a_k$ and $\mathbb E[(\omega_{k+1}-a_k)^2\mid\mathcal F_k]=1-a_k^2\le1$. $X_k=\Lambda_k^{-1/2}$ is
  $\mathcal F_k$-measurable, so the martingale part has norm $\le3\sqrt N$. The telescoping identity $Z_{k+1}\Lambda_{k+1}^{-1/2}=(Z_k+a_k)\Lambda_k^{-1/2}$ checks,
  and so does the change of measure $d\mathbb P_a/d\mathbb P=\Lambda_N$. Correct.
- Step 5, assembly:
  - $\int_{F_N}q(\cdot)^2=s^N\cdot N\cdot\mathbb E_a[S^2]$, and $s^N=(1-\frac1N)^N\ge(\frac34)^4=0.316$.
  - For $x=\sqrt{c_{10}\log N}\ge6$, $(x-3)^2\ge x^2/4$ gives $0.31/4\ge1/14$.
  - With $N=\lfloor Q/C_0\rfloor$ the constants check.
- Independent check (`indep2.py`; bias policies zero, constant $\frac14$, random, path-dependent; $N=4,5,6$). The following hold to $\le4\cdot10^{-12}$:
  - the split;
  - the commutator formula on $F_N$;
  - $\int_{F_N}q(L(pb)-bLp)^2=s^N N\,\mathbb E_a[S^2]$;
  - $q(F_N)=s^N$.

  The characteristic over all dyadic intervals stays $\le2.6N$ for these $N$.
- Conditions. Lemma 11's proof in DP26 is short and elementary; I re-read it and it checks. Lemma 10 is a Bellman/second-moment construction
  that I did not re-prove. B's value-iteration evidence for it (adaptive biases beating constant biases by 21–25% at $N=4096$) was rerun and
  reproduced; see §4.1. That evidence is consistent with Lemma 10 but cannot test the $N\log N$ rate.

**Conclusion on (2):** the transfer from DP26 is complete and correct. Theorem E is VALID as a result conditional on DP26 Lemma 10 (and Lemma 11).

---

## 4. Numerics

### 4.1 Constructor B's scripts, rerun
- `dp3.py validate`: brute force against recursion, dense Gram matrix and tree Lanczos agree for $N=2..5$.
- `dp3.py char`: $Q_N/N=2.44,\,2.20,\,2.16,\,2.128$ at $N=32,256,1024,65536$; pairing$/Q^{3/2}\to0.107$.
- `dp3.py testing`: $T_W/Q^{3/2}\approx0.117$ and (X)$/Q^3\approx0.0136$ at $N=4096$.
- `dp2_check.py`: all identities reproduced.

- `dp3.py norm`: $\|L_{\mathcal I}\|/Q^{3/2}=0.1420,\,0.1434,\,0.1452,\,0.1453,\,0.1445,\,0.1434,\,0.1423,\,0.1413$ for $N=2,4,\dots,16$. These match my
  brute force for $N=2,4,6$ (4.5551, 8.7762, 13.2228).
- `dp2_check.py bellman 1500 15001` (value iteration for $m_N=\sup_a\mathbb E_{\mathbb P}Z_N^2$, 3 min 51 s, one core):
  $m_N/N=0.9605,\,3.3981,\,8.9735,\,14.5474,\,18.2742$ for $N=16,64,256,1024,4096$, identical to B's first grid row.

All of these match B §5.

Independent check of the bias claim (`code_auditB/bias_check.py`):
- The exact best constant bias gives $\max_a\mathbb E Z_N^2/N=0.9588,\,3.3965,\,8.9786,\,13.7150,\,15.1441$, always at $a=\frac14$. This is identical to B's row.
- So at $N=4096$ the value iteration is 20.7% above it (24.9% on B's second grid), as B states.
- A Monte Carlo of the explicit feedback rule $a=\min(\frac14,16/z)$ ($10^5$ paths) gives $\mathbb E Z_{4096}^2/4096=16.33\pm0.15$. That is 8 standard errors
  above the best constant, so adaptive biases do help.
- None of this tests the $N\log N$ rate of DP26 Lemma 10. That range is too short, as B also says.

### 4.2 Independent code (`code_auditB/indep3.py`)
`brute`: $4^N$ cells, all $2N+1$ dyadic levels, the pairing, and $\|L_{\mathcal I}\|$ by Lanczos.
`moments`: exact characteristic from the path moments, in rescaled coordinates.

| $N$ | $[W_N]^{dy}$ (all dyadic) | $\tau_N$ | pairing $=\Lambda_N$ | $\Lambda_N/Q^{3/2}$ | $\|L_{\mathcal I}\otimes I_3\|$ (brute) |
|---|---|---|---|---|---|
| 2 | 10.0943241735 | 35.764 | 2.7400387771 | 0.0854 | 4.5550896703 |
| 4 | 15.5270180621 | 41.008 | 5.3750000000 | 0.0879 | 8.7762013060 |
| 7 | 22.5213642887 | 52.297 | 9.8306853340 | 0.0920 | 15.5413384518 |
| 16 | 42.7367596694 | 88.250 | 26.8333 | 0.0960 | — |
| 400 | 874.1807380880 | 1547.930 | 2693.38 | 0.1042 | — |
| 1024 | 2211.7537406778 | 3875.824 | 10965.36 | 0.1054 | — |
| 4096 | 8769.4115882468 | 15246.409 | 87466.68 | 0.1065 | — |

The maximum is always at $J=R_0$, $\max|f\cdot g|\le2\cdot10^{-12}$, and $\|f\|^2_W=\|g\|^2_V=p(R_0)$ as claimed. The values agree with B to all printed digits.

**Conclusion on numerics:** VALID.

---

## 5. Formulation assessment

- **Dyadic versus classical.** P114 §5 (TeX l. 1660) says: "In this section we deal only with dyadic operators, and all our $A_2$ and $A_\infty$
  conditions are the dyadic ones". §6(i) (l. 2052), where the question comes from, refers to those estimates. NOTE §2 also fixes the dyadic form.
  So B's dyadic reading is the source's.
- **What remains for the classical characteristic.** B6 is correct: across $x=\frac12$, $p$ jumps from $c2^N$ (final interval on the left) to $c$
  (exit $[\frac12,\frac34)$). So the classical $[p]_{A_2}\ge(2^N+1)(2^{-N}+1)/4\ge2^{N-2}$, and $[v_{e_1}]\le[W]$ for any interval family.
  To transfer, one needs a weight with classical characteristic $\lesssim Q$ and a $\frac12$-sparse family carrying
  $\sum|I|\langle f\rangle_I\cdot\langle g\rangle_I\gtrsim Q^{3/2}\|f\|\|g\|$.
  - A plausible route, not checked: BYY Prop. `prop:matrix-weight` (l. 1202). For exponent 2 it gives classical weights $W=L^*L$,
    $L=De^{-\Phi\mathfrak J_q}$, with $[W]_{\mathbf A_2}\sim[w_0]_{A_2}$ and a Cantor-type $\Phi$. These have exactly the unipotent form, so the
    generalised identity of §1.1 keeps the pairing positive on every interval.
  - The alternative is DPTV-style remodelling.
- **General $d$ versus $d=2$.** NOTE §2 (l. 33) locks: "Is $N_2(Q)\lesssim Q^\alpha$ for some $\alpha<3/2$?" NOTE §2(c), "$d=2$ suffices for a negative answer",
  holds only one way: a $d\ge3$ result does not settle $d=2$.
  - Theorem D settles P114's question (general $d$, dyadic) negatively for each $d\ge3$: $\alpha^*_d=\frac32$.
  - For NOTE's locked $d=2$ question, Theorem E (conditional) shows only $N_2(Q)\gtrsim Q\sqrt{\log Q}$. That excludes "ideally $\alpha=1$" but leaves
    $\alpha^*_2\in[1,\frac32]$ open.

  B's §7 says this correctly. The sentence after Theorem D ("in the dyadic form posed in P114 §5–§6 (and NOTE §2), the answer to the question
  is negative for every matrix size $d\ge3$") blurs it; see F1.

---

## 6. Literature novelty

**Searches done** (window 2024-01 to 2026-12-07):
1. arXiv API queries:
   - authors: Treil, Volberg, Petermichl, Domelevo, Kakaroumpas, Isralowitz, Nieraeth, Culiuc; Bickel with "matrix"; Pott with "matrix";
     Volberg with "sparse";
   - abstracts: "sparse operator" with matrix; "matrix weight" with sparse and sharp; Lerner with matrix (math.CA); "convex body" with
     "lower bound"; "simple sparse operator";
   - titles: sparse with matrix; "exponent 3/2".
2. OpenAlex: all 46 works citing DPTV (W4391831401), titles screened. Full text grepped for "sparse" together with lower/sharp/optimal/3/2 in
   2608.24802, 2607.18175, 2610.29118, 2603.09628 and 2604.11273.
3. Full-text greps for "sparse"/"Lerner" in:
   - DP26 (2611.29784), DPTV (2402.06961), BYY (2609.33560), DKPTV (2605.19637);
   - Bu–Yang–Yuan weak type (2611.22671), Cen (2610.40820), Cen–Lu (2611.39537), the local-weights preprint 2609.19597;
   - Kakaroumpas–Nieraeth (2412.15026), Nieraeth (2408.14666), and Cruz-Uribe's survey (2508.13352).
4. Two web searches for sparse-operator lower bounds with matrix weights. Treil–Volberg 2025 (Adv. Nonlinear Stud. 25, 285–297; no arXiv version)
   was read on the publisher's page, whose text has the formulas stripped. NOTE §3 records the formulas.

**Findings.**
- **Treil–Volberg 2025.** Theorem 2.4 is a $cQ^{3/2}$ lower bound for $\widetilde L_{\mathcal E,W}f=\sum_I\langle W^{-1}\rangle_I\langle Wf\rangle_I\mathbf 1_{E_I}$. That is a
  *weight-dependent* linearisation of their maximal function $\widetilde{\mathbb M}_W$, not $L_{\mathcal S}\otimes I_d$. They introduce $\widetilde{\mathbb M}_W$ as one route to
  *upper* bounds for Lerner's operator, and they say its upper bound is open. No statement about $L_{\mathcal S}$.
- **Cruz-Uribe, arXiv:2508.13352 (survey, 2025), TeX l. 1521–1523.** After the DPTV result: "This bound is also the best possible for sparse
  operators: see Treil and Volberg". Its "sparse operator" is defined (l. 713–717) as the Lerner operator $\sum_Q\langle f\rangle_Q\chi_Q$.
  - Read literally, this claims the content of Theorem D, and more, since Treil–Volberg's weights are $2\times2$.
  - The cited paper proves it only for $\widetilde L_{\mathcal E,W}$, so the survey's sentence is an inaccurate attribution, not a proof.
  - B must cite and correct it, or reviewers may call Theorem D "known".
- **Folklore for the convex-body class.** For the operators $\sum_{Q\in\mathcal S}\fint_Q\varphi_Q(x,y)f(y)\,dy\,\mathbf 1_Q(x)$ with $|\varphi_Q|\le1$, sharpness of
  $3/2$ follows at once from DPTV plus convex-body domination. P114 reduces CZOs to exactly these sparse integral operators, with kernels
  $\|K_Q\|\le|Q|^{-1}$ (TeX l. 1557–1562; Remark at l. 700–713). For DPTV's extremal $f$, the Hilbert transform of $f$ is a sum of boundedly many
  such operators applied to $f$, and the dyadic characteristic is at most the classical one. This does not reach the positive operator with
  $\varphi_Q\equiv1$.
- **DPTV** (TeX l. 714–723): only the remark that simple families have the linear bound and that counterexamples must be complicated. Its sparse
  counterparts (l. 2297–2320) are paraproduct-type operators used inside the Hilbert-transform proof.
- **DP26:** $Q\sqrt{\log Q}$ (sharp) for $2\times2$ martingale multipliers and $Q^{3/2}$ for $3\times3$ ones. Nothing on sparse operators.
- **BYY 2609.33560:** for every nondegenerate convolution CZO, every $p$ and every $m\ge3$, a classical lower bound $t^{1+1/(p(p-1))}$, which is
  $Q^{3/2}$ at $p=2$ (TeX l. 105–116).
  - Odd-type pieces ($\tau=-$) use $2\times2$ unipotent weights ($q=1$); even-type pieces ($\tau=+$) need $3\times3$ ones ($q=2$) (l. 1299, 1690–1714).
  - The even, $3\times3$ case is the closest published analogue of B's point that the positive operator needs the third coordinate.
  - BYY mention sparse domination only historically.
- **Other works.** DKPTV 2605.19637 (Poisson characteristic, Hilbert transform), 2611.22671 (weak type), 2610.40820 and 2611.39537
  (Hilbert transforms along curves), 2609.34403 (fractional integrals), 2608.24802 (sparse implies convex-body domination), 2607.18175
  (off-diagonal operators) and 2605.09372 (martingale square functions) contain no lower bound for $L_{\mathcal S}\otimes I_d$.
  All of these are upper bounds or concern other operators.

**Verdict.**
- Theorem D: **NEW AS FAR AS WE CAN TELL** as a stated theorem with proof. The ingredients are partly known: the weight, test pair and trace
  formula are DP26 §4's, and the unipotent mechanism is the one in DP26 §4 and BYY. B's own contribution is the observation that for the
  positive operator the DP26 pairing is a variance (no sign bookkeeping), plus the explicit, all-dyadic characteristic bound.
- Theorem E: **NEW AS FAR AS WE CAN TELL** as a statement (conditional). Its proof is DP26 §3's proof with $L_{\mathcal I}$ in place of $T_\sigma$, which B says.
- I found no $Q\sqrt{\log Q}$ or $Q^{3/2}$ lower bound for $L_{\mathcal S}\otimes I_d$ anywhere, apart from the survey sentence above.

---

## 7. Required fixes (each minor and fully specified)

- **F1 (scope).** In `constructor_B.md`, replace the sentence after Theorem D,
  "So, in the dyadic form posed in P114 §5–§6 (and NOTE §2), **the answer to the question is negative for every matrix size $d\ge3$**",
  by: "So, in the dyadic form posed in P114 §5–§6, **the answer is negative for every matrix size $d\ge3$**. NOTE §2 locks $d=2$; that case is not
  settled by Theorem D (see Theorem E and §7)."
- **F2 (credit and novelty).** Add a short paragraph to §0 or after Theorem D with three points:
  - (a) The weight, test pair and trace formula are DP26 §4's. The unipotent mechanism also drives BYY's classical CZO lower bound
    (arXiv:2609.33560, Prop. `prop:matrix-weight`). There, the even-kernel pieces likewise need $3\times3$ unipotent weights, while the odd ones
    work with $2\times2$.
  - (b) Cruz-Uribe's survey (arXiv:2508.13352) states that the $3/2$ exponent "is also the best possible for sparse operators", citing Treil–Volberg.
    But Treil–Volberg's Theorem 2.4 concerns the weight-dependent $\widetilde L_{\mathcal E,W}$. As far as we can tell, Theorem D is the first proof for
    $L_{\mathcal S}\otimes I_d$, and only for $d\ge3$.
  - (c) For the class of convex-body sparse operators (kernels $|\varphi_Q|\le1$), sharpness already follows from DPTV plus P114's domination. The
    novelty is specific to the positive operator.
- **F3 (optional).** In Theorem E's status line, note that DP26 Lemma 11 was re-checked by the hostile audit, so the essential external input
  is DP26 Lemma 10.

No mathematical fix is needed.

## 8. Verdict block (appended to `AUDIT.md`)

- (1) Theorem D ($d\ge3$, dyadic, $N_d(Q)\ge0.0215Q^{3/2}$ for $Q\ge1564$): VALID WITH FIXES (F1 scope, F2 credit; wording only).
- (1) Corollary 3.1 side claims: VALID.
- (2) Theorem E ($d=2$, $N_2(Q)\ge cQ\sqrt{\log Q}$): VALID, conditional on DP26 Lemma 10 (and the short Lemma 11, re-checked).
- Numerics: VALID. All tables are reproduced, including the value iteration. The best constant bias is reproduced exactly, and a simple adaptive rule
  beats it by 8 standard errors.
- Formulation: dyadic, as in P114 §5. It answers the source's general-$d$ question for every $d\ge3$, but not NOTE's locked $d=2$ question.
  The classical characteristic is open.
- Novelty: NEW AS FAR AS WE CAN TELL, as a short corollary of DP26 §4. A 2025 survey sentence misattributes sparse sharpness to Treil–Volberg
  and must be addressed.
