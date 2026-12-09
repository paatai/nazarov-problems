# Hostile audit B — random-sparse-zygmund (N233): `constructor_B.md` and `code_B/`

Auditor: hostile auditor, audit B. Audited version: `constructor_B.md` "version 2 (final for this pass)", 328 lines, and `code_B/` (scripts
and outputs as of 2026-12-09). Reference: the final paper `paper/random-sparse-zygmund/main.tex` (cited [P], with its numbering).
Also read: `AUDIT.md`, `audit_hostile.md`, `blind_reconstruction.md`, `blind_statements_B.md`, `constructor_A.md` (A5.1, A5.2).
Audit code: `code_hostile_B/` (numpy/scipy, 2 threads, `nice -n 10`, `timeout 600`; outputs `*.txt`, all small).
Status: **FINAL**.

## 1. Summary

**No fatal error found.** Every proof tagged [proved] is correct. The paper-and-pencil checks are in §4. The audit's exact numerics
(§5) confirm Lemma B4.0, the deterministic skeleton of Theorem B4, the decomposition (3.1) of Theorem B1 and Proposition 6.1(a),(b).

There are **two serious findings**. Neither is a wrong proof; both are statements that claim more than is proved or more than is new.

- **S1 (novelty of B1).** The status line and the openness paragraph list "every fixed set (B1)" as a new positive class. The paper
  already proves that every fixed set is good with probability tending to one ([P, Theorem 1.9(b)], stated in the abstract), modulo
  Bourgain/Talagrand and with the exponent $s_2$. What is new in B1 is: uniformity over all sets of measure $\ge m$, a proof without
  Bourgain's theorem, an explicit polynomial failure rate, and the exponent $s_1$ (sharp for the arc).
- **S2 (quantifier in B2′).** The last sentence of Corollary B2′ says that Question q:main restricted to $\bigcup_n\mathcal B_n$ has a positive
  answer. At level $n$ the proof covers only moduli $D_j\le n^{C_0}$. Sets of $\bigcup_n\mathcal B_n$ with larger moduli are not covered.
  The $n$-dependent statement (the class $\mathcal B_n$ at level $n$) is proved. The literal statement is true only modulo
  Bourgain/Talagrand, through B4′ with $K=k_0$, $k=2$.

**The claim about [P, §11] is accurate.** The paper's test family consists of the sets $\{x:(D_1x,D_2x)\in B\}$ with $B$ a box and
$D_1,D_2\le n$ ("we have no results about them"). It lies in $\mathcal S_2(2)$, so B4′ answers it at every confidence level below one
(modulo Bourgain/Talagrand), for all $D\in\mathbb Z^2$. It also lies in $\mathcal B_n$ with $k_0=2$, $C_0=1$. So **B2′ already answers
the literal §11 family with probability tending to one and without Bourgain's theorem**. The constructor did not notice this, and it
should be stated (wording given under S2 in §3).

Novelty: B1 (as restated), B2, B2′, B3 for $K\ge2$, B4/B4′ for $K\ge2$ (including the §11 family) and B5 are **NEW AS FAR AS WE CAN
TELL**. B4/B4′ for $K=1$ are **KNOWN** from [P, Theorem 1.6, Corollary 1.7, Theorem 1.8(b)], which [P] proves without Bourgain's theorem.

## 2. Verdict per claim

| Claim | Verdict | Novelty |
|---|---|---|
| Matrix Bernstein (citation) | VALID: [Tropp, FoCM 12 (2012), Thm 1.6] quoted exactly, complex matrices (§2.1 there); the "consequence" is checked | KNOWN |
| L2.1 random principal submatrices | VALID (σ ≤ M is automatic, see §4.1) | standard route (Bourgain–Tzafriri / Tropp), explicit constants new as stated |
| L2.2 S-clusters | VALID | standard first-moment count |
| B1 (bound, uniformity in E, rate) | **VALID** | NEW AS FAR AS WE CAN TELL as a uniform, Bourgain-free statement with rate; "every fixed set" is KNOWN in substance ([P, Thm 1.9(b)]), see S1 |
| B1 sharpness (arc, $1/(1-p)\notin\mathbb Z$) | VALID ([P, Thm 1.4(a),(c)] cited correctly; also [P, Thm 1.4(d)] for the adaptive remark) | consequence of [P] |
| B1 novelty wording (status line, openness paragraph) | **needs restatement (S1)** | — |
| B2 polynomial families | VALID | NEW AS FAR AS WE CAN TELL |
| B2′ main statement (class $\mathcal B_n$, $D_j\le n^{C_0}$, $m\ge m'_n$, then [P, Lemma 2.6]) | VALID WITH FIXES (M2: monotone choice of $i_n$; M3: constant in $\#\mathcal G_n$) | NEW AS FAR AS WE CAN TELL |
| B2′ last sentence "Q restricted to $\bigcup_n\mathcal B_n$ … [proved]" | **INVALID as stated (S2)**: moduli $>n^{C_0}$ at level $n$ are not covered. Holds modulo Bourgain/Talagrand via B4′ | — |
| B2′ extension with fixed sets $E_0$ | VALID | NEW AS FAR AS WE CAN TELL |
| B3 GAP clusters, uniformly in $D\in\mathbb Z^K$ | VALID | $K=1$: cluster form of [P, Lemmas 5.1, 6.1]; $K\ge2$: NEW AS FAR AS WE CAN TELL |
| B4.0 Fejér approximation | VALID (numerically: $\|e\|_1\le0.41\times$ bound, spectrum exact) | elementary, new as stated (multi-dimensional form of [P, Lemma 8.1] / A5.3) |
| B4 (confidence $1-\eta$; fixed-complexity w.h.p.) | VALID WITH FIXES (M4: $\kappa$ at $L_K(n)=0$; M5: "fixed $m$" in the table and ledger; M6: "recovers [P, Thm 1.8(b)]" wording), modulo Bourgain/Talagrand exactly as [P, Thm 1.9(a)] | $K=1$ KNOWN ([P, Thm 1.6, 1.8(b)], without Bourgain); $K\ge2$ NEW AS FAR AS WE CAN TELL |
| B4′ (Q at every confidence level $<1$ on $\mathcal S_K(k)$) | VALID, modulo Bourgain/Talagrand | $K=1$ KNOWN ([P, Cor. 1.7]); $K\ge2$ NEW AS FAR AS WE CAN TELL |
| Claim "answers positively the concrete test family left open in [P, §11]" | **VALID** (family and quantifiers checked, §4.9). Add: Bourgain-free via B2′ (see S2) | NEW AS FAR AS WE CAN TELL |
| B5 structure of counterexamples | VALID, modulo Bourgain/Talagrand | new as stated |
| P6.1(a),(b) | VALID (Monte Carlo and series confirm) | new as stated; elementary given Hille–Hardy |
| P6.1(c), §6 consequence | numerical / heuristic, correctly tagged; one wording fix (M7) | — |
| §7 numerics (B6) | reproduce; four wording fixes (M8, M9) | evidence only |
| Openness ("Q remains open") | agreed | — |

## 3. Findings by severity

### Fatal

None.

### Serious

**S1 — B1's novelty is overstated.** *Location:* status line (l. 3–5, "new positive classes: every fixed set (B1)"), §0 table row B1
(l. 16), openness paragraph (l. 327–328, "B1: every fixed set, uniformly … not in the literature").
*Finding.* [P, Theorem 1.9(b)] states: "for every fixed measurable set $E$ with $\mu(E)>0$, w.h.p. $C(E^{(D)},A_n)\le4/c_{s_2}(\mu(E)/2)$
for all $D\in\mathbb N$". [P]'s abstract says "a positive answer with probability tending to one for every fixed set and every compact
family of sets". That result uses Bourgain/Talagrand, has the exponent $s_2=\lfloor2/(1-p)\rfloor$, and covers all periodizations at
once. Constructor A's A5.2 has the same content. So "every fixed set" is not a new class. B1 is still a genuine improvement, in four ways:
(i) the bound and threshold depend only on $m$, so it holds uniformly over all measurable sets of measure $\ge m$, including
$n$-dependent sets with $\asymp n$ arcs; (ii) no Bourgain/Talagrand; (iii) an explicit failure probability
$s!(256L_n^3/c_s(m)^2)^sn^{p-s(1-p)}+n^{-B}+e^{-N/4}$, which is what makes B2/B2′ possible; (iv) the exponent $s_1$ instead of $s_2$, sharp for the arc when
$1/(1-p)\notin\mathbb Z$. On the other hand, [P, Theorem 1.9(b)] gives all $E^{(D)}$, $D\in\mathbb N$, simultaneously, which B1 does not.
*Fix (fully specified).* Status line: replace "every fixed set (B1)" by "every fixed set uniformly in the set, without Bourgain's theorem
and with an explicit polynomial rate (B1; the w.h.p. statement for each fixed set is [P, Thm 1.9(b)])". In the openness paragraph,
replace "B1: every fixed set, uniformly" by "B1: the uniform, Bourgain-free, explicit-rate form of [P, Thm 1.9(b)] for a single fixed set,
with the exponent $s_1$". After the statement of Theorem B1 add: "Compare [P, Thm 1.9(b)], which gives w.h.p. $C(E^{(D)},A_n)\le4/c_{s_2}(\mu(E)/2)$
for each fixed $E$ and all $D$ at once, modulo Bourgain/Talagrand."

**S2 — B2′'s last sentence claims all moduli.** *Location:* §4, Corollary B2′, l. 151–152: "Question q:main restricted to
$\bigcup_n\mathcal B_n$ has a positive answer at every confidence level", tagged [proved].
*Gap.* $\mathcal B_n$ requires $D_j\le n^{C_0}$, and the union bound at level $n$ runs over the grid family $\mathcal G_n$ with these
moduli only. "Q restricted to $\bigcup_n\mathcal B_n$" means: at level $n$, *every* Boolean combination of $k_0$ periodized arcs with
*any* moduli. Sets with some $D_j>n^{C_0}$ are not covered, and nothing reduces them to small moduli. A change of basis such as
$(D_1,D_2)\mapsto(D_1,D_2-D_1)$ turns a box into a parallelogram, which is not in $\mathcal B_n$. The constructor's next paragraph
("B4 below covers these sets for all moduli … but only at a fixed confidence level") shows that the $n$-dependent reading was intended.
*Fix (fully specified).* Replace the sentence by: "Applying [P, Lemma 2.6] (its proof works for the $n$-dependent class
$\mathcal B_n$) gives: for every $\alpha<1$ there are $F$ and $n_0$ such that for $n\ge n_0$, with probability $\ge\alpha$,
$C(E,A_n)\le1/F(\mu(E))$ for all $E\in\mathcal B_n$, i.e. for all moduli $D_j\le n^{C_0}$. For all moduli this follows from B4′
($\mathcal B_n\subset\mathcal S_{k_0}(2)$), modulo Bourgain/Talagrand." Also add after B4′: "For $D_1,D_2\le n$ (the literal family of
[P, §11]), Corollary B2′ with $k_0=2$, $C_0=1$ gives the same conclusion with probability tending to one and without Bourgain's theorem."
The ledger entry for B2′ (l. 316) already says "moduli $\le n^{C_0}$" and is correct.

### Minor (all fully specified)

**M1 (Lemma 2.1, cosmetic).** Step 1 uses $\sigma\le M$. This is automatic: $\|He_j\|\le\|H\|\le M$, so one may replace $\sigma$ by
$\min(\sigma,M)$, and the bound is monotone in $\sigma$. Add "(we may assume $\sigma\le M$)" to the hypotheses. Nothing else changes.

**M2 (B2′, choice of $i_n$, l. 156).** $i_n=\max\{i\le\log_2n:\ n\ge n_1(p,m_i,s,B),\ c_s(m_i)^{-2s}\le n^{1/2}\}$ does not ensure that
the conditions hold for every $i\le i_n$, which the union bound over $i\le i_n$ uses, unless $n_1$ is monotone in $m$. Fix: define
$i_n=\max\{i\le\log_2n:\ \text{both conditions hold for all }i'\le i\}$. This is still $\to\infty$, because each condition holds
eventually for each fixed $i'$.

**M3 (B2′, count, l. 154).** An arc with endpoints in $n^{-2}\mathbb Z$ has $n^2(n^2+1)\le2n^4$ choices, so
$\#\mathcal G_n\le2^{2^{k_0}}2^{k_0}n^{(C_0+4)k_0}$. The missing constant factor is harmless.

**M4 (B4, definition of $\kappa$, l. 206–207).** $\kappa_{K,\eta}(m,n)$ divides by $2+\log L_K(n)$, which is undefined when $L_K(n)=0$,
i.e. $n^{1-p-\varepsilon}<3^K$. Fix: "for $n$ with $L_K(n)\ge1$ (in particular for $n\ge n_0(\eta)$ after enlarging $n_0$); put
$\kappa=0$ otherwise". B4′ is unaffected, because $N^\natural$ absorbs these $n$.

**M5 (B4 fixed-complexity version, §0 table l. 20 and ledger l. 319).** "for fixed $k$ w.h.p. with $s=\lfloor\frac{K+1}{1-p}\rfloor$"
should read "for fixed $K,k,m$, w.h.p." (as in §5, l. 211). The fixed $L$ depends on $\theta_{s_K}(m)$, hence on $m$, so the event is
not uniform in $m$. The derivation of "w.h.p." from "$\ge1-\eta-o(1)$ for every $\eta$" is correct, because the conclusion does not
depend on $\eta$.

**M6 (B4, l. 212).** "$K=1$ recovers [P, Thm 1.8(b)], $j=2$" is right for the statement. Add "which [P] proves without Bourgain's
theorem". Likewise, B4 for $K=1$ is weaker than [P, Thm 1.6], which has the same range of $k$ on one event of probability $\to1$ and no
Bourgain. Its new content starts at $K=2$; say so in the openness paragraph ("B4/B4′ for $K\ge2$").

**M7 (§6, first sentence, l. 241).** "All positive results here and in [P] write $T^A_E$ as a block part over clusters … (Turán on each
block)" is imprecise for [P, Thm 1.10], where the blocks are windows and the block estimate is Nazarov's short-block inequality
[Na1, Thm 3.6], not Turán, and for [P, Thm 1.9(a)], where the block part is $I$ and the remainder is $T_{\mathbb T\setminus E}$. Fix: "…
as a block part (Turán's lemma on clusters, or Nazarov's short-block inequality in [P, Thm 1.10]) plus a remainder bounded in operator
norm".

**M8 (§7(a), l. 268–274).**
(i) "a random small modulus": the script draws $D$ uniformly in $[1,n-1]$ (`b1_nonadaptive.py`, l. 48). Replace by "a modulus uniform
in $[1,n-1]$".
(ii) Quantify "in most rows": the arc is smallest in 63 of 72 rows. A periodized arc is smaller in 7 rows (factors 1.09–8.61), and the
union of $n/8$ arcs is smaller in 2 rows (factors 1.05 and 1.01, $n=500$). This is audit output; the constructor did not mention the
second case.
(iii) "Consistent with … its sharpness remark" applies only to $p=0.6$: for $p=0.75$, $1/(1-p)=4\in\mathbb Z$, so the remark does not
apply.
(iv) Add that the explicit bound of B1 is far from effective at these $n$. For $p=0.6$, $m=\frac14$, $s=2$, $B=1$, the cluster term is
$\le\frac12$ only for $n\ge10^{227}$, and the Bernstein term $\le c/8$ only for $n\ge10^{56}$ (`check_b1_decomp.txt`). So the data
cannot test B1 quantitatively.

**M9 (§7(b), l. 280–282).**
(i) "The minimizing pairs always contain the progression-rich modulus": there are ties. In the run $n=4000$, seed 1, $m=\frac12$, the
moduli 136, 139, 220 and 791 all attain $\min_D$ of the periodized-arc value ($1.1336\cdot10^{-2}$, the value of a 4-term progression
with difference $D$; $\ell_2=4$ for $p=0.6$). The
minimizing pair (139, 220) does not contain the reported $D^*=136$. Replace "the" by "a modulus attaining the minimum".
(ii) "the largest $(D,L)$-clusters have 4–9 points ($L=1,2$), as Lemma B3 predicts": Lemma B3's bound is not effective at
$n\le8000$, and its asymptotic bound for fixed $L$, $K=2$, $p=0.6$ is $s_K=7$, while clusters of 8 and 9 points occur. Replace by
"bounded (4–9 points), in line with Lemma B3, whose bound is not yet effective at these $n$".

**M10 (cosmetic).** §0 row B1 has $n_1(m,s,B)$; §3 has $n_1(p,m,s,B)$. Unify.

## 4. Detailed checks

**4.1 Matrix Bernstein and Lemma 2.1.** The statement of [Tropp, Thm 1.6] was checked against arXiv:1004.4389: independent, centred
$d_1\times d_2$ matrices, $\|Z_k\|\le R$, $\sigma^2=\max\{\|\sum\mathbb EZ_kZ_k^*\|,\|\sum\mathbb EZ_k^*Z_k\|\}$, tail
$(d_1+d_2)\exp(\frac{-t^2/2}{\sigma^2+Rt/3})$. §2.1 there takes matrices with complex entries. The "consequence"
$\|\sum Z_k\|\le\sqrt{2v\ell}+\frac23R\ell$ is verified, and so is the scalar one-sided Bernstein.

Decoupling: $\mathbb E_\eta P_\eta HP_{1-\eta}=H/4$ uses $H_{ii}=0$, and convexity gives $\|RHR\|\le4\mathbb E_\eta\|Z_\eta\|$.
Steps 1–3 were checked term by term:
- Step 1: $v\le\delta'M^2$, summand norms $\le\sigma$, $\ell=\log(n/\varepsilon)\le L$.
- Step 2: row-norm Bernstein with summands $\le\tau^2$ and variance $\le\delta'\tau^2\sigma^2$. Row and column norms agree because $H$ is
  Hermitian. The AM–GM step gives $\le2\delta'\sigma^2+2\tau^2L$.
- Step 3: conditionally on $R_J$; $v\le\delta'\|Y\|^2$ because $\rho\le\|Y\|$.
- Combination: $\frac23\sqrt2\le1$ and $\frac23\sqrt{2\delta'}\le u$.
- Step 4: Fubini plus Markov.

*Sampling model.* The lemma is for independent selection. B1(d) couples it to the uniform $N$-subset: $\delta'=2\delta$; conditionally
on $\#\Sigma=k\ge N$, a uniform $N$-subset of $\Sigma$ has the law of $A_n$; compression gives $\|H_{A}\|\le\|H_\Sigma\|$; and Chernoff
gives $\mathbb P(\#\Sigma<N)\le e^{-2N\cdot(1/2)^2/2}=e^{-N/4}$. This is the coupling of [P, Lemma 7.3]. Correct.

**4.2 Lemma 2.2.** BFS ordering, $\le n\,s!\,(\#S)^s$ data, $\mathbb P(T\subset A_n)\le\delta^{s+1}$ ([P, Lemma 2.5(i)]),
$n\delta=N$. Correct.

**4.3 Theorem B1.**
- (a) $\#S\le1/(4\tau^2)$ by Parseval. $H$ is the Toeplitz compression of $h$, with entries $<\tau$ and columns $\le\frac12$;
  $\|H\|\le\|h\|_\infty\le1+\sqrt{\#S}/2\le1/(2\tau)$ since $\tau\le\frac14$.
- (b) Entries between different clusters have $a'-a\notin S\cup\{0\}$ and $|a'-a|<n$, so they are entries of $H$. Hence
  $T=\mathcal B+H_A-W$, with $\|W\|\le(s-1)\tau$ and $\mathcal B\ge c_{\#C}(m')\ge c_s(m)$ ([P, Lemma 2.3]; $c_J$ is nonincreasing in
  $J$ and increasing in $m$).
- (c) $Ns!(\#S\delta)^s\le s!(256L^3/c^2)^sn^{p-s(1-p)}$.
- (d) With $\varepsilon=n^{-2B}/3$, $L=\log(12n^{2+2B})$, $u^2\le8\delta'L$ (as $\delta'\le2L$):
  $4u^2M\le16\delta'L/\tau$, $8u\sigma L\le8\sqrt{2\delta'}L^{3/2}$, $4\tau L^{3/2}=c/8$, $4n^{-B}M=2n^{-B}/\tau$. The displayed
  formula is right.
- (e) $\lambda\ge c-\frac c8-\frac c8-\frac c8=\frac58c$.

The threshold $n_1$ depends only on $(p,m,s,B)$, which gives uniformity in $E$.

*Sharpness.* $s_1=\lfloor\frac1{1-p}\rfloor$ is the least $s$ with $s(1-p)>p$. $\ell_1=s_1$ iff $\frac1{1-p}\notin\mathbb Z$. The lower
bound for the arc is [P, Thm 1.4(a),(c)], and the adaptive exponent is [P, Thm 1.4(d)]. Correct.

**4.4 B2 and B2′.**
- B2: union bound with $B=A_0+1$. Correct.
- B2′, rounding: endpoints move by $<n^{-2}$, and $x\mapsto D_jx$ preserves $\mu$, so $\mu(E\triangle E')\le2k_0n^{-2}$. With
  $\|f\|_\infty^2\le N\|f\|^2$ the loss is $2k_0n^{p-2}$, which is $\le c_s(m_i)/4$ because $c_s(m_i)\ge n^{-1/(4s)}$.
- B2′, dyadic step: some $m_i\in(\mu/4,\mu/2]$ exists for $\mu\ge4m_{i_n}$.
- B2′, union bound: the exponent condition $s(1-p)-p-\frac12>(C_0+4)k_0$ suffices (the stated $+1$ is extra room), and
  $B=(C_0+4)k_0+2$ kills $\#\mathcal G_n n^{-B}$.
- Uniformization: [P, Lemma 2.6] (l. 327–336 of [P]) argues realization by realization, so it applies to an $n$-dependent class.
  Hence the $n$-dependent Q-statement holds at every $\alpha<1$, because the probability tends to one. Issues M2, M3 and S2 as above.

**4.5 B3.** If $\operatorname{rank}M=\rho$, then $w=MD$ is determined by $\rho$ independent coordinates in $[-(n-1),n-1]$, so there are
$\le(2n)^K$ values of $w$ for all $D\in\mathbb Z^K$ simultaneously. The resulting bound is
$2^Ks!(2L+1)^{Ks}n^{1+K}\delta^{s+1}$, with exponent $K+p-s\varepsilon$ in case (i) and $K+1-(s+1)(1-p)$ in case (ii). Correct.

**4.6 B4.0.** For fixed $y$, $(\sigma_L\chi_c(y))_c$ is a probability vector. $\Psi=\mathbb P(Z\in B)$ and $\chi=\mathbf 1[Z^0\in B]$, so
$|e|\le\mathbb P(Z\ne Z^0)\le\sum_jg_j(D_jx)$. By Parseval,
$\int g_j=\sum_c\sum_\nu\min\{1,\frac{|\nu|}{L+1}\}|\hat\chi_c(\nu)|^2$. With $|\hat\chi_c(\nu)|\le\frac1{\pi|\nu|}$ the inner sum is
$\le\frac2{\pi^2}(\frac{1+\log L}{L+1}+\frac1L)\le\frac{2+\log L}{4L}$, since $\frac2{\pi^2}<\frac14$. The spectrum lies in
$\sum_jD_j[-L,L]=P(D;L)$. Correct for $D_j$ of either sign and any size. Numerics in §5.

**4.7 Theorem B4.**
- Cluster decomposition. $\operatorname{spec}\Psi\subset P(D;L)$, so $\hat\Psi(a'-a)=0$ unless $a'-a\in P(D;L)$. Pairs with $a'-a=0$
  are diagonal. Pairs with $a'-a\in P(D;L)\setminus\{0\}$ are edges, so $a,a'$ lie in one cluster. Relations $i\cdot D=0$ with $i\ne0$
  only add to $\hat\Psi(0)$. Hence $\int\Psi|f|^2=\sum_C\int\Psi|f_C|^2$ exactly.
- Per cluster. $\int_E|f_C|^2\ge c_{\#C}(\mu(E))\|f_C\|^2\ge c_s(m)\|f_C\|^2$ by [P, Lemma 2.3] with $\#C\le s$. Then
  $|\int e|f_C|^2|\le\|e\|_2\|f_C\|_4^2$ and $\|f_C\|_4^2\le\|f_C\|_\infty\|f_C\|\le\sqrt{\#C}\|f_C\|^2$. With
  $\theta\le c_s/(4\sqrt s)$ this gives $\ge\frac34c_s$.
- Global Hölder step. Exponents $r$ and $q/2$ with $\frac1r+\frac2q=1$. $\|e\|_r\le\|e\|_2^{2/r}$ since $|e|\le1$ and $r>2$. With
  $\theta^{2/r}\le c_s/(4C^2)$ the error is $\le\frac14c_s$, so the total is $\ge\frac12c_s$.
- Choice of parameters. $L=L_K(n)$ makes $(2L+1)^K\le n^{1-p-\varepsilon}$, and B3(i) applies with $s\varepsilon>K+p$.
  $k\le\kappa\iff Kk(2+\log L)/(4L)\le\theta^2$. $\kappa\asymp n^{(1-p-\varepsilon)/K}/\log n$.
- Probability. $\ge1-\eta-2^Ks!n^{K+p-s\varepsilon}$, with $\mathbb P(\Lambda_q(A_n)>C_q(\eta))\le\eta$ for $n\ge n_0(\eta)$. This is the
  fixed-confidence form of [P, Thm 1.9(a)] / Lemma 7.3, recorded as verified in `paper/random-sparse-zygmund/STATUS.md`.
- Fixed complexity. $s_K=\lfloor\frac{K+1}{1-p}\rfloor$ is the least $s$ with $(s+1)(1-p)>K+1$. With $L=L(\eta,m)$ fixed, B3(ii) gives
  probability $\ge1-\eta-o(1)$ for an $\eta$-independent conclusion, hence probability $\to1$. Correct. Issues M4–M6 as above.

**4.8 B4′.** $\kappa(m,n')\to\infty$, so $N^\natural(m)<\infty$. If $k>\kappa$, then $N_n\le N^\natural$ and Turán gives
$C\le1/c_{N^\natural}(m)$. Coordinates with $D_j=0$ reduce $K$ (a slice of a $k$-grid set is a $k$-grid set), and all $D_j=0$ is trivial.
$F$ depends on $\alpha$ through $\eta<1-\alpha$, which Q(α) allows. "Every confidence level below one" is correctly derived: for each
$\alpha$, take $\eta<1-\alpha$ and $n_0$ with $\eta+2^Ks!n^{K+p-s\varepsilon}\le1-\alpha$.

**4.9 The [P, §11] claim.** [P, §11] says: "A concrete test family is that of the sets $\{x\in\mathbb T:(D_1x,D_2x)\in B\}$ with a box
$B\subset\mathbb T^2$ and $D_1,D_2\le n$, whose Fourier coefficients are concentrated on the set of small combinations of $D_1$ and
$D_2$; we have no results about them." In context it is offered as the first family, on the event $\Omega'_n$, for which [P] cannot
decide boundedness.
- A box is a 2-grid set (each coordinate partition is $\{I_j,\mathbb T\setminus I_j\}$), so the family lies in $\mathcal S_2(2)$.
  B4′ gives Q at every confidence level $<1$ (modulo Bourgain/Talagrand, as [P] itself does for its Bourgain-based results), for all
  $D\in\mathbb Z^2$, and B4 even covers unions of up to $\asymp n^{(1-p-\varepsilon)/2}/\log n$ boxes.
- The family also lies in $\mathcal B_n$ with $k_0=2$, $C_0=1$. So B2′ plus [P, Lemma 2.6] give Q with probability $\to1$, without
  Bourgain, with $s(1-p)>11.5+p$ (e.g. $s=31$ for $p=0.6$).

The constructor's sentence (l. 230–231) is therefore accurate. The Bourgain-free version should be added (fix in S2).

**4.10 B5 and Proposition 6.1.** B5 is the contrapositive of the proof of B4, which uses only $0\le\Psi\le1$ (hence $|e|\le1$) and
$\operatorname{spec}\Psi\subset P(D;L_K(n))$. Correct.

P6.1(a). The law of $(f(x),f(y))$ is circular Gaussian with covariance $D_A(x-y)$, so $\kappa$ is stationary and
$\mathbb E|\hat\chi_E(r)|^2=\int\kappa e_{-r}$ for $r\ne0$. The Hille–Hardy expansion gives $\kappa=\sum_{k\ge1}|\rho|^{2k}b_k^2$ with
$\sum_{k\ge0}b_k^2=m$ (Parseval in $L^2(e^{-u}du)$). Hence $0\le\kappa\le m(1-m)|\rho|^2$, and $\int|\rho|^2=1/N$.

P6.1(b). $N\int_0^{\lambda_m}ue^{-u}du$. $\varphi(\frac14)=0.0342$, $\varphi(\frac12)=0.1534$. The expansion
$\frac{m^2}2+\frac{m^3}6$ is correct.

## 5. Numerics

**Audit scripts** (`code_hostile_B/`, independent helpers in `hb_common.py`; outputs `*.txt`):

| Script | What is checked | Result |
|---|---|---|
| `check_b40_fejer.py` | Lemma B4.0 on 198 random cases: $K\in\{1,2,3\}$, $k\le6$, $D$ of both signs up to 40, $L\le64$. $\Psi$ on exact grids from the product formula; $\|e\|_1$, $\|e\|_2^2$ exact (E is an explicit union of arcs) | PASS: $0\le\Psi\le1$; DFT off $P(D;L)$ $\le1.1\cdot10^{-16}$; max $\|e\|_1/\text{bound}=0.41$; $\|e\|_2^2/\|e\|_1\le0.50$ |
| `check_b4_chain.py` | Deterministic skeleton of B4 for $n=3000$, $p=0.6$, adversarial $D$ (largest cluster) and random $D$, $L\in\{2,4\}$, boxes and 3-grid sets: block-diagonality of $T^A_\Psi$ over $(D,L)$-clusters, per-cluster inequality, Weyl step, Turán per cluster | PASS (24 cases, 0 violations; clusters of up to 104 points when B3's size condition is deliberately violated) |
| `check_b1_decomp.py` | (3.1): $T=\mathcal B+H_A-W$ exactly, $\|W\|\le(s-1)\tau$, $\lambda\ge\lambda_{\min}(\mathcal B)-\|H_A\|-\|W\|$ for fixed unions of arcs, $n=4000$; size of $n_1$ | PASS (18 cases); B1's explicit bound becomes nontrivial only for $n\ge10^{227}$ ($p=0.6$, $m=\frac14$) |
| `check_prop61.py` | Hille–Hardy covariance series against Monte Carlo ($4\cdot10^6$ samples); $\sum b_k^2\to m(1-m)$ (closed form $b_k=e^{-\lambda}(L_{k-1}-L_k)(\lambda)$); $\max_r\mathbb E|\hat\chi_E(r)|^2$ and $\mathbb E\int_E|f|^2/N$ by Monte Carlo ($n=300$) | PASS: series within 1.6 s.e.; $\max_rN\,\mathbb E|\hat\chi_E(r)|^2/(m(1-m))=0.08$, $0.12$ ($\le1$ claimed); $\varphi$ matches to $4\cdot10^{-4}$ |
| `check_numerics_claims.py` | Counts in `b1_nonadaptive.txt`; re-run of the periodized-arc values of `bohr2_adaptive.py` for $(4000,1,\frac12)$ | 63/72 rows arc-minimal; 4 moduli tied at the minimum (M8, M9) |

**Constructor numerics.** `common.py` was read line by line:
- `arcs_fhat` and `cells_fhat` are exact.
- `gram` gives $M_{ij}=\hat\chi_E(A_j-A_i)$, whose eigenvalues are those of $T_E$.
- `random_A` draws a uniform $N$-subset.

All numbers quoted in §7(a), (b) and P6.1(c) agree with `b1_nonadaptive.txt`, `bohr2_adaptive.txt` and `pseudorandom_sublevel.txt`:
- §7(a): cells $0.15\to0.18$ and $0.09\to0.12$; $n/8$ arcs $0.05\to0.11$; Bohr $0.055$–$0.149$; factor up to $8.61$.
- §7(b): ratios $1.805$–$2.640$, with the single $1.000$ the degenerate box $(121,242,\frac14,\frac14)$.
- P6.1(c): $\sqrt n\max|\hat\chi_E|\in[0.762,1.853]$; $\lambda\in[0.0297,0.0347]$ and $[0.1444,0.1530]$.

Only the wording issues M8 and M9 remain. The corrections the constructor reports (conjugate in the quadratic form; unreachable
aspect ratios skipped) are visible in the code.

## 6. Novelty and literature

- **Relative to [P].** "Every fixed set" is [P, Thm 1.9(b)] (S1). $K=1$ cases of B3, B4 and B4′ are [P, Lemmas 5.1, 6.1, Thm 1.6,
  Cor 1.7, Thm 1.8(b)], all without Bourgain in [P]. Constructor A's A5.1 (Fourier-tail criterion) is B4 for $K=1$. New relative to [P]:
  - the uniform, Bourgain-free form of B1 with rate and exponent $s_1$;
  - B2/B2′ (adaptive polynomial families), including the Bourgain-free answer for the literal §11 family;
  - B3/B4/B4′ for $K\ge2$ (rank-$K$ GAP clusters uniformly in $D$, and rank-$K$ Bohr-type sets);
  - B5 and Proposition 6.1.
- **Literature.**
  - Tropp's rectangular matrix Bernstein (arXiv:1004.4389, Thm 1.6) is used as stated. The random-principal-submatrix bound follows the
    Bourgain–Tzafriri / Tropp line; the explicit form is routine.
  - Riesz sequences of exponentials on sets of positive measure (Bourgain–Tzafriri's restricted invertibility; later syndetic and
    Kadison–Singer-type refinements) obtain positive-density subsequences *after removing* bad frequencies. None treats an unthinned
    random set of density $n^{p-1}\to0$ with bounds depending only on $\mu(E)$.
  - The hits named by the constructor (arXiv 2605.06025, 2409.07093, math/0207226) were checked and concern different questions.
  - Bourgain's random $\Lambda(q)$ theorem (Acta Math. 1989) and Talagrand's form (Acta Math. 1995) enter only through [P, Thm 1.9(a)].

  Verdict: the claims listed as new are **NEW AS FAR AS WE CAN TELL**. Q (W001-Q5) remains open.

## 7. Consolidated fixes

S1, S2 (serious; wording fully specified in §3); M1–M10 (minor; fully specified in §3). None affects a proof.
