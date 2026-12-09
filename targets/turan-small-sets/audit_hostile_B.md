# Hostile audit B — `constructor_B.md` v2 (W001-Q6, N234): progressions of large clusters

Author: Curated by Paata Ivanisvili.

Auditor role: hostile auditor (audit B). Version audited: `constructor_B.md` v2 (352 lines, dated 2026-12-09) and `code_B/`
(all scripts and all `*.txt` outputs). Reference material: the final paper `paper/turan-small-sets/main.tex` (Problem Q l. 74–80;
Lemma NT l. 215–222; Lemma F l. 245–262; Corollary K l. 300–313; Lemma hilbert l. 333–358; Theorem A l. 373–402; Lemma W
l. 594–604; Theorem C l. 150 and 635–670; Lemma onecluster l. 730–739; Lemma PP l. 740–752; Theorem D l. 754–781; Proposition P10
l. 785–810; §`sec:open` l. 183–184; §`sec:gap` l. 912–940) and the earlier verified material `AUDIT.md`, `audit_hostile.md`.
Audit numerics: `code_hostile_B/` (`constants_check.py`, `vw_adv_b.py`, `m1_kappa_check.py` and their `*_out.txt`/`.txt`; < 25 KB;
all runs at `nice -n 10`, one process, `timeout 600`). This audit does not replace the blind reconstruction (`blind_statements_B.md`).

## 0. Summary

**No fatal and no serious issue.** Every proof step of §3–§6 was checked line by line, and every invocation of a paper tool was
checked against that tool's exact hypotheses. Every numerical constant was recomputed (`code_hostile_B/constants_out.txt`: 30 checks,
all pass). The failure probability of Lemma G was computed exactly rather than by Monte Carlo (worst case $0.0099\le0.02$). An
independent adversarial search for Theorem VW with *different* frequency sets per component (the case the constructor's optimizer N3
did not cover) found no growth with $m$. There are twelve minor findings (§1), all with complete fixes; none changes a conclusion.

| id (ledger §9) | claim | verdict |
|---|---|---|
| G | Lemma G (Gaussian comparison, probability $\ge0.98$) | **VALID** |
| VW-a | Theorem VW, common frequency set | **VALID** (wording M3) |
| VW-b | Theorem VW, arbitrary frequency sets | **VALID** (attribution M6, clarity M12) |
| P | Theorem P (a) $D\ge D_1$, (b) $D<D_1$ | **VALID** (wording M4, M9) |
| Q-prog | Corollary Q-prog, including the paper's open instance $s\asymp m\asymp\sqrt n$ | **VALID WITH FIXES** (M1, M7) |
| G-thm | Theorem G | **VALID** |
| G-thm | Corollary G | **VALID WITH FIXES** (M2) |
| poly-VW | elementary VW for polynomial slow vectors; measure form | **VALID** |
| N1–N6 | numerics | **VALID as evidence** (misreports M5, scope M10) |
| open | §7 description of what remains | reasonable; [conjecture] tag appropriate (off-by-one in M11) |

Status: by `targets/ROLES.md`, these claims are now *hostile-audited*; none is "proved" until the blind reconstruction also rates it
VALID (M8). If it does, the paper's "simplest open case" (§`sec:open`) and its "open instance" (§`sec:gap`) are settled (§5 below).

**Answers to the six focus points, in brief.**
1. *Tools within hypotheses.* Yes. Corollary K is applied (§4a) to $e^{-i\lambda't}f_u$ with $\lambda'$ the smallest *active*
   frequency of $f_u$ (M3), $m_F=s-1\ge n(f_u)-1$, spread $\le\Lambda$. Lemma W is applied only to the polynomials $Q$ (§4a) and $Q_u$
   (§4b Step 6). Lemma PP is used in its exact form, with $T=2\pi/D$ and the pointwise bound $\|h'\|\le\|h\|/(4T)$ on the chosen period.
   Theorem A is applied after rescaling a period or window to $[0,1]$, with $n(P)$ unchanged, relative exceptional measure $\le8x$, and
   $u\le\frac12$ as a stated hypothesis. Lemma F (v) is applied (§4b Step 1) to $p=e^{-i\lambda't}f$, whose smallest active frequency is 0.
2. *Reduction (4.1).* Correct. One witness per irregular period suffices (finitely many periods), the counting function is Borel, and
   the factor is $1/0.98$ (§2.2).
3. *Step 2, Jensen, Harnack.* $\sum_j\sup_I|h_j|^2\le C_2\int_I\|h\|^2$ holds exactly as used (Lemma onecluster for each $h_j\in\mathcal E_s$,
   then sum, $|I|=1$). Jensen's formula is applied on $|z-c|=4$, $c\in I$, with $B(c,5)\subset B(\frac12,6)$. The Harnack constant is
   $\max_{R_0\in[7/4,2]}2R_0/(R_0-1)^2=56/9=6.222\le6.23$ (§2.4).
4. *Theorem P.* Steps 4–8 are correct. The factor $m(2A_N)^{s-1}$ comes from $\lambda^{-1}$ (NT on the largest cluster) and from
   $\sup_I|P|\le mM_*$. The form of $B(x)$ and $\epsilon_n$ in Corollary Q-prog satisfies Problem Q, after the trivial fix M1.
5. *Open configuration.* Contained. Density is automatic ($s,m\le c_2\sqrt n\Rightarrow ms\le c_2^2n$). No polynomial-like structure is
   used anywhere in Theorem P or Theorem VW. Every $D>0$ is covered, and no relation between $s$ and $\log(1/x)$ is needed.
6. *Obsolescence and novelty.* If the blind reconstruction confirms the results, the paper's open instance, the sentence on
   "arbitrary positions with comparable gaps", part of the hierarchical case, and the open-part sentences in the abstract,
   §`sec:open` and §`sec:gap` become outdated. Neither (eq:missing) nor a complete Turán lemma with loss $e^{o(k)}$ is needed when
   $s=o(n)$ (§5). Literature: NEW AS FAR AS WE CAN TELL (§4).

## 1. Findings by severity

### Fatal
None.

### Serious
None.

### Minor (location — problem — fix)

**M1. Corollary Q-prog, proof (§5, l. 212): false implication; harmless after a constant change.**
"$m\le n/c_d$ gives $m-1\le(n-1)/c_d$ ($\kappa'=1/c_d$)" fails for $c_d<1$. Counterexample: $c_d=\frac12$, $s=1$, $m=4$,
$P=1+e^{3iDt}$ ($h_0=h_3=1$, $h_1=h_2=0$). Then $n=2$ and $c_dms=2\le n$, but $m-1=3>(n-1)/c_d=2$. The brute-force check
`code_hostile_B/m1_kappa_check.py` finds 143 admissible violations.
*Fix:* $m\le n/(c_ds)\le n/c_d$ and $n/c_d-1\le2(n-1)/c_d$ for $n\ge2$, so take $\kappa'=2/c_d$ (0 violations). Then
$16\pi\kappa'+\frac18=32\pi/c_d+\frac18\le512\pi/c_d\le K_1$ (because $C_V\ge1$), so $u_1\le\max\{\sqrt{8x},(K_1x)^{1/3}\}$, and $B(x)$,
$\epsilon_n$ and $K_1$ are unchanged. Also:
- state $x_0(\kappa,c_d)=\min\{\frac1{32},\frac1{8K_1}\}$, which gives $u_1,u_2\le\frac12$;
- drop "For $x>x_0$ use NT", since Problem Q only concerns $|E|<x_0$;
- in the open-instance paragraph (l. 216) take $c_d=\min\{1,c_2^{-2}\}$, since the corollary assumes $c_d\in(0,1]$.

**M2. Corollary G (§6, l. 237–243), the "G-thm" row in §0, and the ledger: the coverage claim needs its normalization stated.**
The headline "covers the paper's 'arbitrary positions with comparable gaps' instance" holds when "comparable gaps" means
max gap $\lesssim$ min gap: $\omega_k-\omega_1\le\kappa'(k-1)\gamma$ ($k$ = number of clusters), with clusters $h_g\in\mathcal E_s$ having
frequencies in $[0,\kappa s]$ and density $n\ge c_dks$. Item (i) says this, and the check goes through:
- for $\gamma\ge\gamma_1$: $\Lambda(P)\le\kappa'(k-1)\gamma+w\le(\kappa'+1)(n-1)\gamma$, so Theorem G applies with $\kappa''=\kappa'+1$;
- for $\gamma<\gamma_1$: $\Lambda(P)\le\kappa'k\cdot3840\pi C_V(s+\kappa s+1)+\kappa s\le K_2(n-1)$ with
  $K_2=7680\pi C_V(\kappa'+1)(2+\kappa)/c_d$, so Theorem A applies.

It does **not** hold under Proposition P10's normalization $\omega_k-\omega_1\le\kappa'(n-1)\gamma$ when the clusters are large. For
$\gamma=\gamma_1/2$ the spread can be $\approx\kappa'(n-1)\cdot1920\pi C_V(s+\kappa s+1)\gg n$, and then neither Theorem G nor Theorem A
applies. (For bounded $s$ the two normalizations agree up to constants, which is why the paper can use the second.)
*Fix:* in §0, Corollary G (i) and the ledger, list the class parameters ($\kappa,\kappa',c_d$, the $(k-1)\gamma$ normalization). Add one
sentence saying that the P10-normalized class with large clusters and $\gamma<\gamma_1$ is not covered; it is covered only for
$s\le s_0$, which is item (iii).

**M3. §4a, l. 112: "smallest frequency" should be "smallest active frequency of $f_u$".**
The active set of $f_u=\sum_j\bar u_jh_j$ depends on $u$, because cancellations can remove frequencies. The argument is pointwise in
$u$, and Corollary K needs smallest active frequency $0$ (through Lemma F (v)). With this reading every hypothesis holds: $n(f_u)\le s$,
$m_F=s-1$, spread $\Lambda'\le\Lambda-\lambda'$. Remark: $\lambda'+3.81\Lambda'\le3.81\Lambda$, so $K_0=13.6(s-1)+3.81\Lambda$ would
suffice; the stated $4.81\Lambda$ is valid and conservative.

**M4. §5, l. 205: "No Nikolskii constant $C_2$ … enter" is true of the statement of Theorem P only.**
$C_2=2(2A_N)^{2(s-1)}$ enters the proof of Theorem VW (Step 2: $\Gamma$ contains $(s-1)\log(2A_N)+\frac12\log2$), and hence $C_V$ and
$D_1$, but only through $\log C_2=O(s)$. *Fix:* "$C_2$ enters only through $\log C_2=O(s)$ in $\Gamma$ (Theorem VW, Step 2), hence only
linearly in $D_1$; no factor $e^{O(s)}$ enters $D_1$."

**M5. §8, N2 table (l. 268–269) and N6 (l. 313): misreported ratios.** In `vw_poly.txt` the ratio count$/(s+\Lambda+1)$ is:

| model | $s=4$ | $s=8$ | $s=16$ | reported |
|---|---|---|---|---|
| `poly_near` | 5.0–5.4 | 6.4–7.0 | 7.35–7.94 | "≈ 7.4–7.9" |
| `poly_indep`, $m=1$ | 5.40 | 7.00 | 7.88–8.00 | "= 7" |

The per-near-common-zero reading (about 9 periods per zero: 27/3, 63/7, 134/15) is correct. In N6 the range "$0.25$–$0.61\,(s+\Lambda)$"
omits the near-common-zero model ($s=\Lambda=4$: $0.125$) and the trivial $m=1$, $s=1$ rows ($0$). *Fix:* correct both ranges. No
conclusion changes; "flat in $m$" is confirmed in all outputs.

**M6. §4b Step 4 and N6: attribution.**
The first-intensity formula $\mathbb E\,N_u(B)=\frac1{2\pi}\int_B\Delta\log\|h\|$ is due to Edelman and Kostlan (Bull. Amer. Math. Soc. 32
(1995)). For Gaussian analytic functions see Sodin, *Zeros of Gaussian analytic functions*, Math. Res. Lett. 7 (2000). The use of random
combinations to obtain dimension-free bounds goes back to Offord, and in a closely related form to Nazarov–Sodin–Volberg
(Algebra i Analiz 14:2 (2002), dimension-free estimates for values of polynomials and zeros of random analytic functions). Step 4 is a
standard Jensen-in-expectation argument. *Fix:* cite these sources. A deterministic alternative to Step 4 is worth noting:
$\mathbb EN_u$ equals the Riesz mass of $\log\|h\|$ in $\bar B(c,2)$, which Jensen for the subharmonic $\log\|h\|$ bounds by
$(\Gamma+O(1))/\log2$. Randomness is still needed in (4.1) and in Steps 5–6.

**M7. §5 open-instance paragraph (l. 217–218): irrelevant remark.**
"(… the two overlap since $D_1\lesssim s/x$)": cases (a) and (b) are complementary by definition ($D\ge D_1$ versus $D<D_1$), so no
overlap is needed. *Fix:* delete the clause.

**M8. Status tags: §0 (l. 12), the §0 table, the "[proved]" section headers and §9.**
By `targets/ROLES.md`, nothing is "proved" until both the hostile audit and a blind reconstruction rate it VALID. *Fix:* re-tag as
"hostile-audited (audit B: VALID / VALID WITH FIXES), blind reconstruction pending". Do not propagate "settled" into the paper before
the blind reconstruction reports.

**M9. Theorem P (a), proof: the hypothesis $C_V\ge1$ is used but not stated.**
The steps "$T=2\pi/D\le\frac1{64}$" (l. 189) and "$2\pi\Lambda/D\le\frac1{64}$" (step 7) both need $C_V\ge1$. This is true ($C_V\approx9.3\cdot10^4$
from §4b) and can always be arranged by enlarging $C_V$. *Fix:* state "$C_V\ge1$" in Theorem VW.

**M10. §8 N4: scope of the numerics.**
The tested $D\le1920$ lie 4–5 orders of magnitude below $D_1=128\pi C_V(s+\Lambda+1)\approx3.75\cdot10^7(s+\Lambda+1)$. N4 therefore
illustrates the mechanism (local Parseval on regular periods; about 9 irregular periods per near-common zero) but does not test
Theorem P (a) in its range. *Fix:* add this next to caveat (4).

**M11. Two imprecise side remarks.**
- §1, l. 63: "(For $s\asymp n$, i.e. a bounded number of clusters, Theorem C of the paper applies.)" Theorem C needs $\kappa$-clusters
  with $\kappa\le1$ ($\operatorname{diam}F\le\kappa(\#F-1)$). Clusters with frequencies in $[0,\kappa s]$ and $\kappa>1$, or sparse
  clusters, are not of this kind. *Fix:* "For a bounded number of $\kappa$-clusters with $\kappa\le1$, Theorem C applies."
- §7, l. 247: "width $\le\gamma/C-s$" should be "width $\le\gamma/C-s-1$", since Theorem G needs $\gamma\ge C(s+w+1)$.

**M12. §4, (4.1): state the witness choice and measurability explicitly.**
Add: "Choose one witness $\tau_i$ in each irregular $W_i$ (finitely many). Each event $\{W_i\cap Z(f_u,K/10)\ne\emptyset\}$ equals
$\{\max_{t\in W_i}(|f_u'(t)|-\frac K{10}|f_u(t)|)\ge0\}$, where the maximum is continuous in $u$. So the count is Borel, and
$\mathbb E\#\{i:W_i\cap Z\ne\emptyset\}\ge\sum_{i\ \mathrm{irr}}\mathbb P(\tau_i\in Z)\ge0.98\,\#\{\mathrm{irr}\}$." The argument is
already correct (§2.2); this only makes it explicit.

## 2. Claim-by-claim checks

### 2.1 Lemma G (§3): VALID
- $(X,Y)$ is a linear image of $u\sim\mathcal{CN}(0,I_m)$, so it is circularly symmetric jointly Gaussian. Then $Y=\alpha X+V$ with
  $\alpha=\mathbb E[Y\bar X]/A^2$, $V\sim\mathcal{CN}(0,\sigma^2)$ independent of $X$, and $\sigma^2=B^2-|\alpha|^2A^2$.
- *Case $\sigma^2\ge B^2/2$.* Conditional on $X$, the density of $V$ is $\le1/(\pi\sigma^2)$, so the conditional failure probability is
  $\le c_0^2|X|^2/\sigma^2\le2K^2|X|^2/(100B^2)\le|X|^2/(50A^2)$. Taking expectations gives $\le\frac1{50}$.
- *Case $|\alpha|^2A^2>B^2/2$.*
  - $|\alpha|>K/\sqrt2$, so $c=c_0/|\alpha|<\sqrt2/10$.
  - The failure set $\{|X-\xi|<c|X|\}$ (an Apollonius disc) lies in $\bar B(\xi,c|\xi|/(1-c))$, on which $|X|\ge|\xi|(1-2c)/(1-c)$.
  - Hence the probability is $\le\frac{c^2t^2}{(1-c)^2}e^{-kt^2}$ with $k=(\frac{1-2c}{1-c})^2$. Its maximum over $t$ is
    $c^2/(e(1-2c)^2)=0.014306<0.0144$.
- *Exact check* (`constants_check.py`): normalize $A=\|a\|=1$ and $K=1$. The law of $R=V/X$ has density
  $\sigma^2/(\pi(\sigma^2+|r|^2)^2)$, and failure is $|\alpha+R|<0.1$. Integrating over this disc on a grid $B=\|b\|/(K\|a\|)\in\{1,1.01,1.1,1.5,2,4,10\}$,
  $\rho\in[0,1]$ (41 points), gives a worst failure probability of $0.009901=0.01/1.01$ at $B=1$, $\rho=0$. This matches the
  constructor's N1.

### 2.2 Reduction (4.1): valid
For each irregular period, fix one witness $\tau_i$ (finitely many periods, so there is no union over uncountably many witnesses).
Lemma G with $a=h(\tau_i)$, $b=h'(\tau_i)$, $\|b\|>K\|a\|$ gives $\mathbb P(\tau_i\in Z(f_u,K/10))\ge0.98$, including the case
$a=0$, where the event is sure. Then
$\mathbb E\#\{i:W_i\cap Z\ne\emptyset\}\ge\sum_{i\ \mathrm{irr}}\mathbb P(\tau_i\in Z)\ge0.98\,\#\mathrm{irr}$. The count is Borel (M12),
and $f_u\equiv0$ only on a proper linear subspace of $u$, a null set. The factor $1/0.98$ is correct.

### 2.3 Theorem VW (a): VALID
For each $u$ with $f_u\not\equiv0$: $f_u\in\mathcal E_s$ with frequencies in $[0,\Lambda]$, since the union of the frequency sets has at most
$s$ elements. Corollary K with $W=1$ and centre $a=\frac12$ is applied to $e^{-i\lambda't}f_u$, with $\lambda'$ the smallest *active*
frequency (M3) and $m_F=s-1$. This gives, on $I$ (real $|z|\le\frac12$),
$|f_u'/f_u-Q'/Q|\le|\lambda'|+13.6(s-1)+3.81\Lambda'\le K_0$.

If $K/10\ge2K_0$, then $Z(f_u,K/10)\subset\{|Q'|\ge\frac K{20}|Q|\}$, including the real zeros of $f_u$, which are zeros of $Q$. This
set is at most $N\le s-1+\Lambda/\pi$ intervals of total length $\le20C_WN/K$ (Lemma W, $Q$ a polynomial). Since an interval of length
$\ell$ meets $\le\ell/T+2$ periods, at most $(20C_W/\theta+2)N$ periods are met. If $K<20K_0$, there are fewer than $1/T<20K_0/\theta$
periods in all. Both bounds are $O((s+\Lambda+1)/\theta)$, uniformly in $u$, $m$ and $K$.

### 2.4 Theorem VW (b): VALID
- **Step 1.** Lemma F applies to $p(\frac12+\cdot)$, $p=e^{-i\lambda't}f$, where $\lambda'$ is the smallest active frequency of the
  fixed $f$, so (v) applies. The parameters are $m_F=s-1\ge n(f)-1$, $W=12$, $\eta=1<W$.
  - $N\le a+12b/\pi=a+3.8197b$ and $\Sigma_{12}\le a/144+b/(6\pi)$, with $a=s-1$, $b=\Lambda$.
  - $|\mathrm{Re}\,\beta|\le0.79789(a+b)$ and $|\mathrm{Im}\,\beta|\le4.7162a+7.0289b$.
  - Bernstein–Walsh base $|2\zeta+\sqrt{4\zeta^2-1}|\le12+\sqrt{145}=24.04$ for $|\zeta|\le6$.
  - On the segment $[x_0,\zeta]$ we have $|\mathrm{Re}\,z|\le6=W'$ and $|z|\le6$, so (iii) gives $|R'/R|\le12\Sigma_{12}$ along a path of
    length $\le6.5$.
  - $|p(\frac12+x_0)|=|f(\frac12+x_0)|\le\sup_I|f|$.
  - Total: $\gamma_1=39.608a+73.309b\le39.7a+73.4b$. All pass.
- **Step 2** (focus 3). Lemma onecluster for each $h_j\in\mathcal E_s$, summed over $j$, gives
  $\sum_j\sup_I|h_j|^2\le C_2\int_I\|h\|^2\le C_2M_h^2$. This is where $m$ disappears. $\Gamma=\gamma_1+(s-1)\log632+\frac12\log2$ has
  coefficient $46.149(s-1)$ and constant $0.3466$.
- **Step 3.** For $Z\sim\mathcal{CN}(0,\sigma^2)$: $\mathbb E|Z|=\frac{\sqrt\pi}2\sigma$ and $\mathbb E\log|Z|=\log\sigma-\frac{\gamma_E}2$.
  Subharmonic mean value over the unit disc, $B(c,R+1)\subset B(\frac12,6)$ for $c\in I$, $R\le4$, and concavity of $\log$: all correct.
- **Step 4** (focus 3). Jensen on $|z-c|=4$: $N(\bar B(c,2))\log2\le\log\sup_{\bar B(c,4)}|f_u|-\log|f_u(c)|$, where $f_u(c)\ne0$ a.s.
  Both expectations are finite. This gives $\mathbb EN_u\le1.4427\Gamma+4.886$ (claimed $1.443\Gamma+4.89$).
- **Step 5** (focus 3).
  - *Choice of $R_0$.* By rearrangement, the average over $R_0\in[\frac74,2]$ of $\log^+(1/|R_0-\rho|)$ is
    $\le4\int_{-1/8}^{1/8}\log(1/|y|)\,dy=1+\log8=3.0794$. So some $R_0$ has sum $\le3.08N_u<3.1N_u$ and no zero on the circle.
  - *Bounds for $v$.* On $|z-c|=R_0$: $-\log|z-a_k|\le\log^+(1/|R_0-|a_k-c||)$, which gives the upper bound for $v$. At the centre:
    $v(c)\ge\log|f_u(c)|-N_u\log2$, since $R_0\le2$.
  - *Harnack.* For $U=\sup v-v>0$ on $B(c,R_0)$ and $|z-c|\le1$: $|\nabla U(z)|\le\frac{2R_0}{R_0^2-r^2}U(z)$ (Schwarz–Pick for maps to a
    half-plane) and $U(z)\le\frac{R_0+r}{R_0-r}U(c)$. Together: $|\nabla U|\le\frac{2R_0}{(R_0-1)^2}U(c)\le6.2222\,U(c)$.
  - *Constants.* $3.1+\log2=3.793\le3.8$. $\mathbb EK_0\le40.384\Gamma+130.41$ (claimed $41\Gamma+132$).
- **Step 6.**
  - *Inclusion.* $I\subset\bar B(c,1)\subset B(c,R_0)$, so the real zeros of $f_u$ in $I$ are zeros of $Q_u$, and $Z(f_u,K')\subset\{|Q_u'|\ge\frac{K'}2|Q_u|\}$ when
    $K_0(u)\le K'/2$. Lemma W is applied to the polynomial $Q_u$, whose zeros may be complex; the paper's Lemma W allows this.
  - *Measurability.* The majorant $\Phi(u)\ge0$ is Borel: $N_u$ is upper semicontinuous in $u$ by Hurwitz, and the log terms are
    continuous where finite. Markov's inequality then gives $\mathbb P(\Phi>K/20)\le20\,\mathbb E\Phi/K$.
  - *Final count* ($\theta=\frac14$, Davis' constant $C_H=1.34689$, $C_W=14.7459$): $\le5086.5\Gamma+16672$ (claimed $5.1\cdot10^3\Gamma+1.7\cdot10^4$).
    The implied constant is $C_V\approx9.33\cdot10^4$, so $D_1\approx3.75\cdot10^7(s+\Lambda+1)$ and
    $\gamma_1=3840\pi C_V(s+w+1)\approx1.13\cdot10^9(s+w+1)$.
- **Independent adversarial test** (`vw_adv_b.py`, `vw_adv_b.txt`). The setup:
  - components with *independent* frequency sets (case (b));
  - $K=200$, 800 periods, grid $T/16$;
  - hill-climbing over coefficients, frequencies, forced zeros at random $\tau$, and component scales;
  - plus "dominance-switching" constructions, with the zeros of component $j$ placed in the $j$-th subinterval.

  Results:

  | configuration | best counts, $m=1,2,4,8,16$ | max ratio to $(s+\Lambda+1)$ |
  |---|---|---|
  | $s=2$, $\Lambda=10$ | 9, 9, 9, 18, 18 | 1.38 |
  | $s=3$, $\Lambda=20$ | 18, 27, 27, 18, 22 | 1.12 |

  The jumps are optimizer variance: two zeros of one component give $2\times9$. There is no growth with $m$. The dominance
  constructions give $8,36,60$ irregular periods for $m=1$ ($s=2,3,4$) and $0$ for every $m\ge2$: near-common zeros, which are what
  Theorem VW counts, do not multiply with $m$.

### 2.5 Theorem P: VALID (focus 1, 4)
- **Steps 1–3.**
  - There are fewer than $1/(8T)$ $E$-bad periods (Markov), of measure $<\frac18$.
  - Irregular periods have measure $\le4C_V(s+\Lambda+1)\cdot2\pi/D\le\frac1{16}$, using $D\ge D_1$.
  - The end piece has measure $<T\le\frac1{16}$, using $C_V\ge1$ (M9).
  - Hence $|I\setminus G|<\frac14$.
- **Step 4.** If $|F|>\frac12$ and $s\ge2$, NT on $F$ gives $M_*\le(2A_N)^{s-1}\lambda M_*<M_*$, a contradiction. So $|F|\le\frac12$ and
  $|G\setminus F|\ge\frac14$.
- **Step 5.** Pigeonhole over at most $1/T$ good periods.
- **Step 6.** Lemma PP in its exact form with $\|h'\|\le\|h\|/(4T)$: $\int_W|P|^2\ge\frac12\int_W\|h\|^2$, so
  $\sup_W|P|^2\ge\frac1T\int_W|P|^2\ge\frac18\lambda^2M_*^2$.
- **Step 7.** For $\tilde P(v)=P(a+vT)$: $n(\tilde P)=n(P)$, $\Lambda(\tilde P)=\Lambda(P)T\le2\pi(m-1)+\frac1{64}$, and $|\tilde E|\le8x$.
  Hence $u_W\le\max\{\sqrt{8x},((16\pi\kappa'+\frac18)x)^{1/3}\}=u_1\le\frac12$, which is a hypothesis.
- **Step 8.** $\sup_I|P|\le\sum_j\sup_I|h_j|\le mM_*$.
- **Theorem P (b)** is Theorem A with $\Lambda(P)\le(m-1)D+\Lambda\le(m-1)D_1+\Lambda$.
- The disjointness of the bands (l. 190) is not needed by the argument, but it is true.

### 2.6 Corollary Q-prog and the open instance: VALID WITH FIXES (M1, M7) (focus 4, 5)
**Problem Q form.**
- $B(x)=7.2\max\{\sqrt{8x},(K_1x)^{1/3}\}\to0$.
- $\epsilon_n=\log(\sqrt8n/c_d)+\varphi(n)\log(2A_N)=o(n)$, nonnegative and independent of $P$ and $E$; $x_0$ depends only on
  $(\kappa,c_d)$ (M1).
- Case (a): the prefactor is $\sqrt8m(2A_N)^{s-1}\le e^{\epsilon_n}$, since $m\le n/(c_ds)\le n/c_d$ and $s\le\varphi(n)$.
- Case (b): $(m-1)D_1+\kappa s\le128\pi C_V(2+\kappa)ms\le K_1(n-1)$.
- $n(P)=1$ is trivial ($|P|$ is constant).

**Open instance.** $c_1\sqrt n\le s,m\le c_2\sqrt n$ gives $ms\le c_2^2n$, so density is automatic, and $s\le c_2\sqrt n=o(n)$. Only the
upper bounds are used. Nothing in Theorem P or Theorem VW uses polynomial-like structure (only $h_j\in\mathcal E_s$ with frequencies in
$[0,\kappa s]$), and both $D\ge D_1$ and $D<D_1$ are handled. The paper's conditions $s\gg\log(1/x)$ and $s/x\ll D\ll e^{Cs}$ are
therefore all inside the class.

### 2.7 Theorem G: VALID
- **Windows.** $T=15\pi/\gamma\le\frac1{16}$. Irregular windows have measure $\le16C_V(s+w+1)T\le\frac1{16}$ (VW with $\theta=\frac1{16}$).
- **Frozen part.** Lemma hilbert (c) with $3\pi/\gamma=T/5$ gives $\int_W|F|^2\ge0.8T\|h(a)\|^2$.
- **Remainder, in vector form.** $\|\delta(t)\|\le(t-a)\beta$ and $\|\delta'\|\le\beta$ with $\beta=\sup_W\|h'\|$.
  - The diagonal terms give $T^3\beta^2/3$.
  - Off the diagonal, integration by parts with Lemma hilbert (b) bounds the boundary term at $a+T$ by $\frac{3\pi}{2\gamma}T^2\beta^2$,
    and the integral term by $\frac{3\pi}{2\gamma}T^2\beta^2$, using $u=\delta'e^{i\omega t}$, $v=\delta e^{i\omega t}$ and the reverse.
  - Total: $(\frac13+\frac15)T^3\beta^2=\frac8{15}T^3\beta^2$, exactly as in the paper's proof of P10 (l. 798–799).
- **Gronwall.** On a regular window $|\frac d{dt}\|h\|^2|\le2K\|h\|^2$, so $\|h\|>0$ throughout (a common zero would force $h\equiv0$ on
  $W$) and $\beta\le Ke^{1/16}\|h(a)\|=0.066531\,\|h(a)\|/T$.
- **Constants.** $0.845789$, $0.630125$, $0.396863$, $1/0.39=2.564\le2.6$. All pass.
- **Theorem A on $W$.** Rescaled spread $\le15\pi\kappa''(n-1)$, so $u_W=u_3$.
- **Final step.** $\gamma>w$ makes the bands disjoint; each $h_g\not\equiv0$ contributes an active frequency, so $k\le n$.

### 2.8 Corollary G: VALID WITH FIXES (M2)
As stated, Corollary G is correct: the class is defined by "either $\gamma\ge\gamma_1$ (Theorem G) or $\Lambda(P)\le K_2(n-1)$ (Theorem A)",
with $\epsilon_n=\log(2.6n)+\varphi(n)\log(2A_N)$ and $x_0=\min\{\frac1{32},\frac1{960\pi\kappa''},\frac1{8K_2}\}$. Items (ii) and (iii) are
correct. Item (i) is correct under the $(k-1)\gamma$ normalization with density, but not under P10's $(n-1)\gamma$ normalization with
large clusters. The fix (M2) is to state this.

### 2.9 Polynomial slow vectors and the measure form (§4 remark): VALID
$q=\|h'\|^2-K^2\|h\|^2$ is a real polynomial of degree $\le2(s-1)$ with leading coefficient $\le0$, so $\{q>0\}$ has at most $s-1$
components; the stated $\le s$ is fine. By Fubini and Lemma G,
$|\{\psi>K\}\cap I|\le\frac1{0.98}\mathbb E|Z(f_u,K/10)|\le\frac{10C_W(s-1)}{0.98K}$, with Lemma W applied to the polynomial $f_u$. The
period count follows: total length$/T$ plus 2 per component.

## 3. Numerics

**Audit scripts** (`code_hostile_B/`):
- `constants_check.py` → `constants_out.txt`: 30 checks, all pass (values quoted in §2).
- `vw_adv_b.py` → `vw_adv_b.txt`: case-(b) adversarial search (§2.4).
- `m1_kappa_check.py` → `m1_kappa_out.txt`: the M1 counterexample and the brute-force check of the fix.

**Constructor's numerics** (`code_B/`; every table entry was compared with the output files):
- N1: confirmed by the exact computation.
- N2: correct apart from the misreported ratios (M5); the `exp_lattice` row ($\approx1.4(s+\Lambda+1)$, flat in $m$ and $K$) matches.
- N3: matches (`vw_adv.txt`: 9, 9, 9; 19, 19, 19; 43, 41, 34).
- N4: all 10 rows match `thp_44/66/88.txt`, including $D=1280$ ($R=2.63$, 23/203) and the extra row $D=1920$. The worst
  $\log R/(n-1)$ in the window $D\ge s/x$ is 0.046–0.065.
- N5: matches `ver_*.txt`.
- N6: flat in $m$, as claimed; range corrected in M5.

All of these are evidence only (M10). They support, and do not test, the asymptotic statements.

## 4. Literature and novelty

Searches run on 2026-12-09:
- Turán/Nazarov inequalities with exceptional sets of small measure and $B(|E|)\to0$;
- Turán lemmas for clustered spectra and progressions of clusters;
- dimension-free Remez/Turán inequalities for vector-valued exponential sums;
- the log-derivative/sublevel-set estimate for vectors;
- random-combination zero counting.

Items found:
- Nazarov–Sodin–Volberg (2002), cited above;
- Edelman–Kostlan (1995) and Sodin (2000);
- arXiv 2107.09326 (Batenkov–Goldman, smallest singular value of Vandermonde matrices with clustered nodes in the sub-Rayleigh regime);
- arXiv 1609.01361 (Chen–Kane–Price–Song, Fourier-sparse interpolation without a frequency gap);
- the unrefereed 2026 preprint arXiv 2606.24823 (a disk-growth Remez principle and a modular proof of the measurable
  Turán–Nazarov inequality; scalar, keeps the factor $(C/|E|)^{n-1}$);
- the unrefereed 2026 preprint arXiv 2607.10501v2 (sharp extrapolation bounds $|g(x)|\le k\,e^{O(k\,\mathrm{arcosh}\,x)}\|g\|_{L^2[-1,1]}$
  for $k$-sparse Fourier sums; no exceptional sets);
- the works already listed in `audit_hostile.md` §3.3.

None contains Theorem P, Theorem G, Corollary Q-prog, or a dimension-free count of periods on which $\|h'\|>K\|h\|$.

| item | verdict |
|---|---|
| Theorems P and G, Corollaries Q-prog and G | **NEW AS FAR AS WE CAN TELL** |
| Theorem VW (the statement, $m$-independent) | **NEW AS FAR AS WE CAN TELL**; its ingredients are standard (cite as in M6) |
| Lemma G | elementary, folklore level (the law of a ratio of correlated complex Gaussians) |
| Problem Q in general | **still open** |

## 5. Consequences for the paper (focus 6), conditional on the blind reconstruction

**Outdated passages.**
- §`sec:open` (l. 184): "The simplest open case is a sum of $m\asymp\sqrt n$ clusters of size $s\asymp\sqrt n$ along a progression … $s/|E|\ll D\ll e^{Cs}$"
  is settled, for every $D$.
- §`sec:gap`, "An open instance" (l. 926–931): settled. In particular:
  - "The same configuration with the cluster centres at arbitrary positions with comparable gaps is open when the clusters are large"
    is settled for comparable gaps in the max/min sense (Corollary G (i)), but not for P10's $(n-1)\gamma$ normalization with
    $\gamma<\gamma_1$ (M2).
  - "Hierarchical configurations are also open" is partly settled: top-level gaps $\ge C(s+w+1)$, $\Lambda(P)\le\kappa''n\gamma$,
    group sizes $o(n)$.
- l. 924, "the open part of Problem Q concerns unboundedly many clusters at comparable separations, … with cluster sizes that are
  unbounded", and the abstract's sentence "unboundedly many large clusters at comparable separations": both need rewording. Open are
  configurations with no admissible scale separation (constructor §7, with M11): sparse clusters with $\Lambda<D<C\Lambda$, smoothly
  varying gaps such as $\{j(j+1)/2\}$, and Cantor-type sets.

**"The missing ingredients" (l. 933–940).**
- (eq:missing), with constants independent of $s$, remains a correct *sufficient* condition. It is no longer needed in the progression
  case when $s=o(n)$. The s-uniformity is traded for the factor $(2A_N)^{s-1}=e^{o(n)}$ in the concentration step, and the Lemma PP
  error is made local, with the irregular periods counted by Theorem VW.
- A complete Turán lemma with loss $e^{o(k)}$ is likewise not needed for large dense clusters at arbitrary positions with comparable
  gaps: Theorem G applies Theorem A on one window of length $\asymp1/\gamma$, where the rescaled spread is $O(n)$.
- Both remain relevant to the configurations of §7, and Remark C(b) (l. 674) remains a correct statement about the proof of Theorem C.
- Remark D (l. 780: Theorem D "does not give Problem Q for classes in which $s_0$ grows as $x\to0$") stays true of Theorem D, but
  Theorem P supersedes it.

**Auditor's remark (not claimed by the constructor; not checked in detail).** For progressions whose clusters are $\kappa$-clusters with
$\kappa\le1$, a diagonal argument may remove the restriction $s=o(n)$. Pairs with $m\le M(x)$ go to Theorem C. Pairs with $m>M(x)$ go to
Theorem P: there $s\le n/(c_dM(x))$, so the prefactor $(2A_N)^{s-1}\le e^{n\log(2A_N)/(c_dM(x))}$ is absorbed into $B(x)$. Here $M(x)\to\infty$
slowly enough that $x\le x_{M(x)}$ and $B_{M(x)}(x)\to0$. If pursued, this should go through a separate construction and audit.

## 6. Verdicts

| claim | verdict |
|---|---|
| Lemma G | **VALID** |
| Theorem VW (a) | **VALID** |
| Theorem VW (b) | **VALID** |
| Theorem P | **VALID** |
| Corollary Q-prog (and the paper's open instance) | **VALID WITH FIXES** (M1, M7; minor and fully specified) |
| Theorem G | **VALID** |
| Corollary G | **VALID WITH FIXES** (M2) |
| polynomial / measure-form remark | **VALID** |
| N1–N6 | **VALID as evidence** (M5, M10) |

No fatal or serious issue was found. The remaining requirement is the blind reconstruction (`blind_statements_B.md`).
