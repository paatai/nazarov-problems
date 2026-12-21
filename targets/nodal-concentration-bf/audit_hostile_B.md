# Hostile audit of `constructor_B.md` (nodal-concentration-bf, N095(a), planar Bargmann–Fock)

Role: hostile auditor B. Date: 2026-12-20 (Pacific).
Target: `targets/nodal-concentration-bf/constructor_B.md`, commit d2e3d5ae, **md5 2df879f5532eecc5fda39b669c11a516**, 454 lines; code in `code_B/`.
Relied on as verified: the paper `paper/nodal-concentration-bf/main.tex` (Theorem 1.1; the lemmas with LaTeX labels lem:stab,
lem:hoeffding, lem:fewbad, lem:sigma, called stab, hoeffding, fewbad, sigma below; and the proof of Theorem thm:upper conditional on
Lemma U, lines 472–537) and the verified results of `constructor_A.md` (Lemmas 2–4, Propositions 1, 5, 6, Theorem 1, and the proof of
Theorem 2 conditional on Lemma U), with the verdicts of `AUDIT.md`. Independent checks: `code_hostile_B/checks_B.py`, output
`code_hostile_B/checks_B_output.txt`.

**Bottom line.** I found no counterexample and no fatal gap. Every proof marked [proved] was checked line by line and holds. Theorem B
(upper tail $\le Ce^{-c\sqrt{\operatorname{vol}S(R)}}=Ce^{-c'R}$), Corollary B1 (two-sided concentration at speed $R$) and Theorem B′
(components of diameter $\ge\delta$, speed $R^2$, at the level $(\nu+\varepsilon)\operatorname{vol}S(R)$) are **VALID WITH FIXES**. The fixes are
bookkeeping and wording, not mathematics. Two descriptive claims must change. First, §10 orders the reductions wrongly: by the file's own
Theorem 10.2, (OBT) is *weaker* than (MEP$_{\rm joint}$), so (OBT), not (MEP$_{\rm joint}$), is the weakest sufficient missing statement.
Second, §0 describes Theorem B′ as an "upper tail at the optimal speed $R^2$" for the large components. The theorem bounds the event
$N^{\ge\delta}>(\nu+\varepsilon)\operatorname{vol}$, where $\nu$ is the constant of *all* components, and optimality is not proved.
Every use of Lemma U in the paper's conditional proof is replaced (table in §7).

## §0. Verdict table

| # | claim (location in `constructor_B.md`) | verdict | fixes (§13) |
|---|---|---|---|
| 1 | (B1)–(B10) cited facts, incl. the proof of (B1) (§1) | VALID | — |
| 2 | Proposition 3.1, analytic $u_K$: (LB2) fails for every $C,\kappa$ (§3) | VALID | — |
| 3 | Proposition 3.1, polynomial version $p_K$; A's "Harnack + Bernstein–Walsh" remark is wrong (§3) | VALID | F9 (optional one line) |
| 4 | Lemma T (i), (ii) (§4) | VALID | — |
| 5 | Proposition E (§5) | VALID | F5, F7 |
| 6 | Corollary E′ (§5) | VALID | F5 |
| 7 | (B3′) and Lemma C (§6) | VALID | — |
| 8 | Proposition J (§6) | VALID | — |
| 9 | Lemma H (§7) | VALID | — |
| 10 | Lemma H′ (§7) | VALID | — |
| 11 | **Theorem B** (§8) | **VALID WITH FIXES** | F3, F4, F5 |
| 12 | **Corollary B1** (§8) | **VALID WITH FIXES** | F6 |
| 13 | **Theorem B′** (§9) | **VALID WITH FIXES** | F2, F3, F4, F8 |
| 14 | Corollary B′1 (§9) | VALID | — |
| 15 | Lemma S (§9, Remark 9.1) | VALID | F9 (state Lemma T's hypotheses) |
| 16 | Proposition 10.1: (U♭) ⇒ Lemma U ⇒ target (U) (§10) | VALID | — |
| 17 | Theorem 10.2: (MEP$_{\rm joint}(c_1)$) ⇒ (OBT) ⇒ target (U) (§10) | VALID | — |
| 18 | Proposition 10.3: (U♭) ⇒ (MEP$_{\rm joint}(c_1)$) for every $c_1$ (§10) | VALID | — |
| 19 | (E1): $\mathbb P\{E_\eta(F;\Lambda(0,L))\ge1\}\le C(L)\eta\log(e/\eta)$ (§10.1) | VALID | — |
| 20 | (not tagged [proved]) §0/§10/§12: the list "from strongest to weakest: (U♭), (OBT), (MEP$_{\rm joint}$), (MEP$_1$)" and "smallest missing lemma = (MEP$_{\rm joint}$)" | INCORRECT AS STATED (no effect on any proof) | F1 |
| 21 | (not tagged [proved]) §2: "the joint bound over many segments ... is, as far as we found, not written" (Proposition E) | NEEDS CREDIT (mechanism of Basu–Dembo–Feldheim–Zeitouni) | F7 |

Items tagged [sketch], [heuristic], [numerical] (converse of Corollary B′1, (E2)–(E5), (O1)–(O5), §11) carry their tags correctly and are not
audited as proofs. The numbers quoted in §11 were not re-simulated here.

## §1. Cited facts (B1)–(B10)
*Attacks.* (B1): I checked that $k_z=q(z-\cdot)$ is a holomorphic $L^2_{\mathbb C}$-valued map. The Bochner–Cauchy integral commutes with the
isometry $W$. The bilinear covariance $\int k_zk_w$ (no conjugate) is holomorphic in $(z,w)$, so the identity theorem gives
$e^{-(z-w)\cdot(z-w)/2}$. The moduli follow from $\operatorname{Re}((z-w)\cdot(z-w))=|a-c|^2-|b-d|^2$ and $\frac12|b\pm d|^2\le|b|^2+|d|^2$.
(B2) follows from the identity $\mathbb E[\operatorname{Re}A\operatorname{Re}B]=\frac12\operatorname{Re}(\mathbb EA\bar B+\mathbb EAB)$.
(B3): there are $n+1$ multi-indices of order $n$, and $\sum_{n\ge d}(n+1)2^{-n}=(d+2)2^{1-d}$ (identity checked numerically, check (3)).
(B4): $|\partial_{ij}K(w)|=|w_iw_j-\delta_{ij}|e^{-|w|^2/2}\le(1+|w|^2)e^{-|w|^2/2}$, and $\max_r(1+r^2)e^{-r^2/4}=4e^{-3/4}<2$.
Fourth derivatives give $C_4e^{-|w|^2/4}$.
(B5)–(B9) are standard. For (B7), homogenisation preserves coprimality, because the homogenisation of a polynomial is not divisible by the
variable at infinity.
*Result.* VALID.

## §2. Proposition 3.1 ((LB2) is false)
*Attacks.*
(1) Growth bound. On $U_2^{\mathbb C}$ we have $|z_1-\frac12|<\frac52$ and $|\operatorname{Im}z_2|<2$, so
$|u_K|<\frac{25}4+e^{-2K}(e^{2K}+\frac12)<8$. Also $u_K(0,y)=\frac14$ where $\sin(Ky)=\frac12$. OK.
(2) Topology of $\Gamma_j$. On $\bar I_j$ the zero set is the union of two graphs meeting at the endpoints, where $|\cos(Ky)|=\sqrt3/2$, so
$\nabla u_K\ne0$. There are no zeros for $y$ just outside $\bar I_j$, and $|x-\frac12|\le e^{-K}/\sqrt2$. So $\Gamma_j$ is a component inside
$\operatorname{int}U$. OK.
(3) Count. $\#\{j\ge0:(\frac{5\pi}6+2\pi j)/K<1\}=\lceil x\rceil$ with $x=(K-\frac{5\pi}6)/(2\pi)$, and
$\lceil x\rceil-(\frac K{2\pi}-\frac12)=\lceil x\rceil-x+\frac1{12}\ge\frac1{12}$. A grid count over 204 values of $K$ (check (6)) gives
0 mismatches and a minimum margin of exactly $1/12$.
(4) Polynomial version. The remainder bound $e^{4K}3^{-40K}$ is correct: $(4eK/(2n+1))^{2n+1}\le(e/10)^{40K}$ and $e/10<\frac13$. Also
$|z_2|<3$ on $U_2^{\mathbb C}$. The file does not say what happens to the oval whose right endpoint lies within $\approx3^{-40K}$ of $y=1$. Such
an oval can be lost only when $x$ exceeds an integer $n$ by a tiny amount. Then the count is $n$, and $n-(\frac K{2\pi}-\frac12)=\frac1{12}-(x-n)>0$.
So the stated bound survives (check (6): margin $1/12$ in this case too). This is fix F9, optional.
(5) Does the refutation hit (LB2) as stated? Yes. (LB2) asks for absolute $C,\kappa$, the growth ratio stays $\le32$ (resp. $\le33$), and
$N\to\infty$. A's remark fails for the reason the file gives: both Harnack and Bernstein–Walsh bound a quantity *above* by the degree.
*Result.* VALID (both versions).

## §3. Lemma T
*Attacks.*
(1) Step 1: $D_\Gamma\subset\operatorname{conv}\Gamma\subset Q$ by the half-plane argument. OK.
(2) Step 2 uses only the flow-box part of A's Lemma 2, which is local to $W_\Gamma$. OK.
(3) Step 4 (injectivity): $\bar E_\Gamma=\mathbb R^2\setminus D_\Gamma$ is connected, unbounded and disjoint from $\Gamma'$. OK.
(4) Step 5: the maximum of $\sigma_\Gamma u$ over the compact set $\bar\Omega_\Gamma\subset Q$ is attained inside, since $u=0$ on the boundary. OK.
(5) Step 6: $\partial\Omega_\Gamma\subset Q$ and $u=0$ there, so $|P|\le\tau$ there. Hence $V_\Gamma\subset\Omega_\Gamma$ is bounded, and
distinct tall components give disjoint $V_\Gamma$. OK.
(6) Step 7 is the real attack surface.
- The tilt $p_a=p+a\cdot x$ with $2|a|\rho_0<\delta_0$ keeps an interior maximum in each $V_i$.
- Sard applied to $\nabla p$ makes $-a$ a regular value, so $D^2p(z_i)$ is invertible.
- A common factor $h$ vanishing at $z_i$ would make the rows $\nabla g_j=k_j\nabla h$ proportional; with coprime $k_1,k_2$, Bezout gives
  $k\le(m-1)^2$.
- Degenerate cases ($g_j\equiv0$, or $m=1$): $D^2p$ is singular everywhere, so $k=0$. OK.
(7) Edge case $m=1$: the bound $N\le E_{2\tau}$ is consistent, since the superlevel sets of an affine $P$ are unbounded.
(8) Remark 4.1 ($u_K$ within $e^{-2K}$ of a quadratic, all components short) checks.
(9) Random test (check (7)): 80 random smooth fields on $[-1,1]^2$, polynomial fits of degree $m=4,8,12,16$, 320 cases, 16 of them with tall
components. There were 0 violations of (i) and of (ii). As expected, $2(m-1)^2$ is far from tight on random fields.
*Result.* VALID.

## §4. Proposition E and Corollary E′
*Attacks.*
(1) Jensen step: real zeros on $e$ lie in $\{|\zeta|\le\frac12\}$ because $h\le1$, and $M_e\ge|F(c_e)|$, so the bound $\log_2(M_e/|F(c_e)|)$
is legitimate. $F(c_e)\ne0$ a.s. by (B9).
(2) First factor.
- $\Phi=(\sum M_e^2)^{1/2}$ is a supremum of a countable centred Gaussian family.
- For $z=c_e+\zeta v_e$ with $|\zeta|\le1$: $|\operatorname{Im}z|\le1$ and $|\operatorname{Re}z-c_e|\le1$, so the Schur test gives the
  variance proxy $\sigma_h^2<\infty$.
- $\mathbb E\Phi\le\sqrt n\,m_h$.
- $\Phi^2/n\le2m_h^2e^{Y^2/(nm_h^2)}$, and $\mathbb Ee^{\lambda Y^2}\le2$ for $\lambda\le1/(4\sigma_h^2)$.
- $m_h$ does not depend on $e$: stationarity and rotation invariance (B2) give the same law for horizontal and vertical edges. OK.
(3) Second factor.
- Same-class midpoints are $\ge hp\ge4$ apart.
- A 4-separated set has at most $(10\ell+5)/4\le3(\ell+3)$ points at distance in $[\ell,\ell+1)$ (disjoint discs of radius 2 in an annulus).
- Row sums are $\le\sum_{\ell\ge4}3(\ell+3)e^{-\ell^2/2}=7.1\cdot10^{-3}$ (check (1a)). Hence $\lambda_{\min}\ge\frac12$ and the density
  bound $\pi^{-|S|/2}$.
- The expansion with $|t|^{-b}\le1+|t|^{-b}1_{|t|<1}$ gives $(1+2\pi^{-1/2}/(1-b))^l\le4^l$ for $b\le\frac12$. OK.
(4) Constants: $a=\theta/\log2\le\min(m_h^2/(4\sigma_h^2),1/(4P))$ makes both conditions hold. OK.
(5) Corollary E′: each unit edge lies in at most 2 squares, and $C_1\ge1$ may be assumed. OK.
(6) Notation: $C_1$ denotes both a constant inside the proof ("$\le C_1^n$") and the $h=1$ constant of the statement used in Corollary E′
and (s1). Rename (F5).
*Result.* Both VALID. On novelty, see §12 and F7: the mechanism is that of Basu–Dembo–Feldheim–Zeitouni.

## §5. (B3′), Lemma C, Proposition J
*Attacks on (B3′) and Lemma C.*
- The closed form $\sum_{n\ge d}(n+1)q^n=q^d[(d+1)/(1-q)+q/(1-q)^2]\le2(d+2)q^d$ ($q\le\frac12$) is correct, with equality at $q=\frac12$
  (check (3)).
- Lemma C: $|y-x|\le\delta/\sqrt2<1$ keeps the segment $[x,y]$ inside $\Lambda(c,L+2)$. Then $|\nabla F(y)|\le K\delta/\sqrt2\le\eta$ and
  $|F(y)|\le\eta+K\delta^2/4\le2\eta$. OK.

*Attacks on Proposition J.*
(1) Step 0: dropping the constraints with $k_c<k_0$ only enlarges the event, and $C_J=\max(C',e^{c_J\sqrt{k_0}})$ absorbs them. OK.
(2) Step 1: Lemma T(ii) applies with $Q=\Lambda(c,L)$, $O=\mathbb R^2$ and $P=T_{d_c}$, $\deg\le d_c-1=m$, so the tall count is
$\le2(d_c-2)^2$. The inequality $2(d_c-2)^2<k_c$ holds for every $k_c\ge24$ (check (2a), up to $10^6$). It fails for
$k\in\{1,2,5,6,7,8,17,18\}$, so the threshold $k_0\ge24$ is needed and is imposed.
(3) Step 2: on $\alpha_c^c$, $2M_c(d_c+2)2^{1-d_c}\le4(d_c+2)2^{-3d_c/4}=\eta_c$. Lemma C then puts a grid point in $\gamma_c$, provided
$\delta_c=\eta_c/K_c\le1$ (true for $k_0$ large). OK.
(4) Step 3 (α): $\sum_c\beta_c\sup X=\sup\sum_c\beta_cX$ because $\beta\ge0$. The variance proxy comes from (B2): $|\operatorname{Im}z|^2\le2L^2$
gives $e^{4L^2}$, and real parts differ by $\ge|c-c'|-2\sqrt2L$. With $t_c\ge2m_\alpha$: $\mathbb E\Upsilon\le T/2<T$, so Borell–TIS gives
$e^{-T^2/(8\sigma^2)}=\prod e^{-t_c^2/(8\sigma^2)}$. This product structure is the key point and it is correct.
(5) Step 3 (κ): same argument with $\|\cdot\|_{\rm op}\le2\max|\text{entries}|$ and $K_c\ge4m_\kappa$. OK.
(6) Step 3 (γ).
- Distances: $|y_c-y_{c'}|\ge|c-c'|-\sqrt2(L+2)\ge|c-c'|/2+10$ once $D_0\ge2\sqrt2(L+2)+20$.
- Entries are $\le2e^{-|w|^2/4}$; with $3\times3$ blocks, row sums are $\le6\sum e^{-(|c-c'|/2+10)^2/4}$ (about $6\cdot10^{-63}$ on the
  densest packing, check (1b)).
- Box volume $16\eta_c^3$, at most $4(L+2)^2K_c^2/\eta_c^2$ grid choices, and $g_c=256\pi^{-3/2}(L+2)^2(d_c+2)2^{-d_c/2}$. OK.
(7) Step 4: $a_c$ and $b_c$ are doubly exponentially small and $g_c\le C(L)e^{-(\log2/8)\sqrt{k_c}}$. The "min ≤ geometric mean" step over
ordered partitions gives $\prod_c(a_c^{1/3}+b_c^{1/3}+g_c^{1/3})$. Each joint bound holds for *every* sub-collection $S$, as needed. OK.
(8) Could the joint bound secretly need independence? No. Only Borell–TIS for one supremum (α, κ) and a joint density bound (γ) are used.
Both are genuinely joint.
*Result.* VALID (both).

## §6. Lemmas H and H′
*Attacks on Lemma H.*
(1) Pigeonhole: some class has $\sum_{J_a}Y_j\ge x=\eta|J|/P\ge1$. Then $\sum\min(Y_j,x)\ge x$. OK.
(2) Telescoping: $e^{\theta\min(y,x)}=1+\sum_kw_k1\{y\ge k\}$ for integers $y\ge0$, with $w_k=0$ for $k\ge x+1$. For $k\le x+1\le2x$, the
mean value theorem gives $w_k\le\theta e^{\theta k}\le\theta e^{(c/4)\sqrt{2k}}$. OK.
(3) Expansion: all terms are nonnegative, and $\{Y_j\ge k_j\}=\{S_j\ge M+k_j\}$. The hypothesis is needed for every $B\subset J_a$, and it is
assumed. This gives $(1+\beta)^{|J_a|}$. OK.
(4) $\sqrt{M+k}\ge(\sqrt M+\sqrt k)/\sqrt2$ and $1/\sqrt2-\sqrt2/4=0.3536$ (check (4)). Then $\beta\le\theta A_M$, and with
$A_M\le\eta/(2P)$ Chebyshev gives $e^{-\theta x/2}=e^{-(c/8)\sqrt x}$. OK.
(5) $M_0$ depends only on $(C,c,\eta,P)$; $M$ must be an integer. OK.

*Lemma H′.* There is no truncation; $\theta=c/2$, $w_k\le\theta e^{\theta k}$ for all $k$, and $\beta\le\theta Ce^{-cM}\sum e^{-ck/2}$. OK.
*Result.* Both VALID.

## §7. Theorem B
**Every use of Lemma U in the paper's conditional proof (main.tex 472–537) is replaced.** Lemma U enters there in four places: (P1), (P2),
the grid term, and truncation step (b).

| use in the paper | replacement in B §8 | check |
|---|---|---|
| (P1), first half: $s\ge8\log C_U/(\theta_0\eta)$ (grid term) | (s1) $s\ge8\log C_1/(\theta_1\eta)$, with $(\theta_1,C_1)$ from Proposition E at $h=1$ | correct |
| grid term $\sum_{I_{\rm grid}}T_i$, Markov + Lemma U | (8.1) with $E_{\rm grid}$ (unit edges on $\bigcup_{J^+}\partial Q_j$, $\le4s\lvert J^+\rvert$); Proposition E ($h=1$) + Chebyshev | correct: a component meeting $\partial Q_j$ at a point of $S(R)$ has a zero on such an edge, and $j\in J^+$ |
| tile term $S_j=\sum_{U_i\subset Q_j^{+2}}T_i\ (\ge N(F;\operatorname{int}Q_j^{+2}))$ | $S_j:=N(F;Q_j^{+2})$, inequality (8.2) | correct: the three cases are as in the paper; $\tilde X_j=\min(\tilde Y_j,M)$ on $\mathrm{Good}_j$ |
| (P2): $e^{-\theta_1M}C_U^{(s+4)^2}\le\theta_1\eta s^2/2$ | $M\ge M_0(C_J,c_J,\eta s^2,p_1^2)$ (Lemma H) | correct, but $M\ge\eta s^2$ must be stated explicitly (F3) |
| (b) truncation: $e^{\theta_1(x-M)_+}$ expansion + Lemma U on $I_B$ | Proposition J with $L=s+4$ on classes mod $p_1=\lceil D_0/s\rceil$, then Lemma H with $P=p_1^2$ and $\eta s^2$ in place of η | correct: centres in one class are $\ge p_1s\ge D_0$ apart; Lemma H needs $\lvert J^+\rvert\ge p_1^2/(\eta s^2)$, true for $R$ large |
| measurability of $T_i$ | not needed for $T_i$; closed-box counts need one line | F4 |

Steps (a) (mean and Hölder–Hoeffding: (P1) second half, (P4), Lemma hoeffding) and (c) (bad tiles: (P3), (P4), Lemmas hoeffding, fewbad,
sigma) do not use Lemma U. The paper says so too ("Besides Lemma U, the proof uses only (W1)–(W3) and the decay of ∇q"). B's (s2) asks for
$\mathbb EN_{S_\square}(s+5;F)\le(\nu+\eta)s^2$. That is A §7's form, and it implies the paper's condition because
$N(F;\Lambda^\circ(0,s+4))\le N_{S_\square}(s+5;F)$.

*Further attacks.*
(1) Quantifier order: $s\to M\to\mu\to r$. $M_0$ depends on $s$ through $L=s+4$ ($D_0,C_J,p_1$), which is allowed because $s$ is fixed first.
(2) **$M\ge\eta s^2$ is missing.** Lemma 4 (A) / Lemma fewbad needs $\delta=\eta s^2/(3M)\in(0,1]$. The paper's (P2) contains $M\ge\eta s^2$.
A §7, which B copies ("everything not mentioned is verbatim"), does not state it, and $M\ge M_0$ does not imply it. The fix is trivial:
$M\ge\max(\eta s^2,M_0)$ (F3). The phrase "verbatim" also refers to parameter conditions that involve the no longer existing constants
$C_U,\theta_0$; list the new conditions explicitly (F3).
(3) Closed versus open tiles: B follows A §7 (closed $Q_j$, $\tilde Y_j=N(F_r;Q_j^{+1})$), while the paper uses interiors. Both versions are
correct, because the tube in A's Lemma 2 with $\ell=1$ moves components by less than 1 in sup-distance. $J^+$ is defined with $S(R)$
(A) rather than $\bar S(R)$ (paper); both give the two-sided bound on $|J^+|s^2$. Say which version is used (F3).
(4) Measurability: Proposition J and $S_j$ use counts in closed squares, while the paper's measurability statement (Corollary cor:count(d))
is for open sets. One line suffices: $N(F;\Lambda(c,L))=\lim_nN(F;\operatorname{int}\Lambda(c,L+\frac1n))$, a decreasing limit of a.s. finite
counts (F4).
(5) Conclusion: $(\nu+3\eta)+\eta+2\eta+\eta=\nu+7\eta$ and $7\varepsilon/16<\varepsilon$. Six exceptional probabilities are
$\le e^{-c|J^+|}$; the truncation one is $\le p_1^2e^{-(c_J\sqrt\eta/(8p_1))\sqrt{\operatorname{vol}S(R)}}$. The total is
$\le Ce^{-c\sqrt{\operatorname{vol}S(R)}}$. OK.
(6) A hidden second use of Lemma U, e.g. in the measurability of $T_i$ or in (c)? None.
*Result.* VALID WITH FIXES (F3, F4, F5).

## §8. Corollary B1
*Attacks.* $\mathbb P\{|N-\nu\operatorname{vol}|>\varepsilon\operatorname{vol}\}\le Ce^{-c\sqrt{\operatorname{vol}S}R}+2e^{-c\operatorname{vol}S\,R^2}$,
using the paper's Theorem 1.1 (A's Theorem 1) for the lower tail. This is correct.

The wording needs care. "Exponential concentration at speed $R$" is $e^{-c\sqrt n}$ in the volume $n=\operatorname{vol}S(R)$, i.e.
stretched-exponential with half the exponent that N095(a) asks for. The comparison with McAuley needs the exact reference:
- It is Corollary 2.5 ("Superpolynomial concentration") of arXiv:2601.04002 v2.
- That result is two-sided $O(R^{-N})$ on boxes $\Lambda_R$, for a broad class of fields and functionals.
- B1 improves it for the BF component count only, on convex $S\ni0$ (boxes included).
*Result.* VALID WITH FIXES (F6).

## §9. Theorem B′, Corollary B′1, Lemma S
*Attacks on Theorem B′.*
(1) Lattice lines: a connected set missing the lines $h\mathbb Z\times\mathbb R\cup\mathbb R\times h\mathbb Z$ lies in one open cell of
diameter $h\sqrt2<2h=\delta$. The lines are covered by the closed edges, so $N^{\ge\delta}(F;Q_j^{+2})\le S_j^{(\delta)}$. OK.
(2) (9.1): on $\mathrm{Good}_j$ the bound is $\min(\tilde Y_j,S_j^{(\delta)})\le\min(\tilde Y_j,M)+(S_j^{(\delta)}-M)_+$; off
$\mathrm{Good}_j$ it is $S_j^{(\delta)}\le M+(\cdot)_+$. OK.
(3) Multiplicity: an edge of length $h\le\frac12$ meeting $Q_j^{+2}$ has its midpoint in $\Lambda(sj,s+5)$. Since $s+5<2s$, at most 2
indices per coordinate qualify, so at most 4 in all. This holds even when $h\mathbb Z^2$ is not aligned with $s\mathbb Z^2$. A brute-force
count ($s=8,\dots,40$ even; nine values of $h\le\frac12$, including values with $s/h\notin\mathbb Z$) gives maximum 4 (check (5)). OK.
(4) $n_h$ is defined for $\Lambda(0,s+4)$. When $s/h\notin\mathbb Z$, the number of edges meeting $\Lambda(sj,s+4)$ depends on $j$. Take the
maximum over translates ($\le2(\lceil(s+4)/h\rceil+2)^2$), or assume $\delta\in\{2/n\}$ without loss of generality (F8, cosmetic).
(5) Expansion: $\theta_h=4\theta'$, and $C_h\ge1$ may be assumed, so
$\mathbb Ee^{\theta'\sum(S^{(\delta)}_j-M)_+}\le(1+e^{-\theta'M}C_h^{n_h})^{|J^+|}$. Chebyshev with $\log(1+y)\le y$ gives
$e^{-\theta'\eta s^2|J^+|/2}$. All seven exceptional probabilities are $e^{-c|J^+|}$. OK.
(6) **What is proved.** The event is $N^{\ge\delta}_S(R)>(\nu+\varepsilon)\operatorname{vol}S(R)$, with $\nu$ the constant of *all*
components; the level comes from $\tilde X_j$, which counts all components of $F_r$. Since $N^{\ge\delta}\le N$, its mean density
$\nu_\delta$ is $\le\nu$, and presumably $<\nu$. So Theorem B′ says nothing about deviations of $N^{\ge\delta}$ between $\nu_\delta$ and
$\nu$. It is not "the upper tail" of $N^{\ge\delta}$ in the concentration sense. §0's phrase "has the upper tail at the optimal speed $R^2$"
must be replaced by the actual statement. "Optimal" is not proved (no lower bound $e^{-CR^2}$ for this event is given); prove it or drop it
(F2).
(7) Measurability of $N^{\ge\delta}$ is not addressed. Prove it, or state the bound for the outer probability: the event lies in the union of
seven measurable events (F4).
*Result.* Theorem B′ VALID WITH FIXES (F2, F3 inherited: $M\ge\eta s^2$; F4; F8).

*Corollary B′1.* $N=N^{\ge\delta}+N^{<\delta}$, so the bound follows from Theorem B′ with $\varepsilon/2$. **VALID.**

*Lemma S.* $x_\Gamma\in D_\Gamma\subset\operatorname{conv}\Gamma$, $\operatorname{diam}\operatorname{conv}\Gamma=\operatorname{diam}\Gamma<\delta$,
and $\nabla u(x_\Gamma)=0$. The Lagrange remainder along $[x_\Gamma,y]\subset Q$ gives $|u(x_\Gamma)|\le K\delta^2/2$. Injectivity comes from
Lemma T, Step 5. **VALID.** The hypotheses of Lemma T ($Q$ compact, $u\in C^2$ near $Q$, $\nabla u\ne0$ on $Z(u)$) are used implicitly; state
them (F9).

## §10. Section 10: reductions
*Proposition 10.1.* $T_i=N(F;\operatorname{int}U_i)+\#(Z\cap\partial U_i)$ (paper, line 134). $N(F;\operatorname{int}U_i)\le N(F;U_i)\le C(F;U_i)$
by Lemma T(i). The boundary part is handled by Corollary E′; then Cauchy–Schwarz and the paper's Theorem thm:upper. **VALID.**

*Theorem 10.2.*
- (OBT) ⇒ target (U): replace Proposition J and Lemma H by (OBT) and Lemma H′. The truncation probability becomes
  $\le p_1^2e^{-c_4\eta s^2|J^+|/(4p_1^2)}$, so all seven terms are $e^{-c\operatorname{vol}S(R)}$ (with $M\ge\max(\eta s^2,M_0')$, F3).
- (MEP$_{\rm joint}$) ⇒ (OBT): $d_c=\lfloor\sqrt{k_c}/2\rfloor+2$ gives $2(d_c-2)^2\le k_c/2$ (check (2b)), so $E_{2\tau_c}\ge\lceil k_c/2\rceil$.
  With $\log(2\rho)\ge4\sqrt2c_1$, $(2\rho)^{-d_c/2}\le e^{-2c_1\sqrt{k_c/2}}$, so $\eta_c\le e^{-c_1\sqrt{\lceil k_c/2\rceil}}$ for large
  $k_c$. The α-events have joint bounds $\prod Ce^{-k_c}$ because $t_c^2\ge2^{\sqrt{k_c}/2+1}$.
- The two-type min trick uses (MEP$_{\rm joint}$) for every sub-collection, which it grants.
**VALID.**

*Proposition 10.3.* $E_\eta\le\sum_{I_c}C(F;U_i)$; for $2(L+2)$-separated centres the $I_c$ are disjoint and $|I_c|\le(L+2)^2$; then Chebyshev.
This works for every η, hence for every $c_1$. **VALID.**

*(E1).* $P(\kappa)\le e^{-(K/2-m_\kappa)_+^2/6}$ ($\operatorname{Var}\partial_{11}F=3$), $P(\gamma)\le64\pi^{-3/2}(L+2)^2K^2\eta$,
$K^2=C\log(e/\eta)$. **VALID.**

*The ordering (row 20).* The file lists "from strongest to weakest: (U♭), (OBT), (MEP$_{\rm joint}$), (MEP$_1$)" and calls
(MEP$_{\rm joint}$) "the smallest missing lemma". Its own Theorem 10.2 proves (MEP$_{\rm joint}$) ⇒ (OBT), so (OBT) is weaker than
(MEP$_{\rm joint}$). The proved chain is (U♭) ⇒ (MEP$_{\rm joint}$) ⇒ (OBT) ⇒ target (U), plus (MEP$_{\rm joint}$) ⇒ (MEP$_1$) trivially. No
relation between (OBT) and (MEP$_1$) is proved.
- If "smallest" means "weakest sufficient statement", it is (OBT). Its single-box form is the analogue of what A's Proposition 6 (paper,
  Proposition 1.3) shows to be *necessary* for finite-range fields.
- (MEP$_{\rm joint}$) is a stronger, more local sufficient statement. It may be the better target to attack, but the text must say that and
  correct the order (F1).
No proof is affected.

## §11. Independent numerical checks (`code_hostile_B/checks_B.py`, output `checks_B_output.txt`)
1. Gershgorin row sums: Proposition E $7.1\cdot10^{-3}<\frac12$; Proposition J (γ) about $6\cdot10^{-63}<\frac12$ (densest packing,
   $L=1,\dots,40$).
2. Proposition J Step 1: $2(d-2)^2<k$ for all $24\le k\le10^6$; it fails for $k\in\{1,2,5,6,7,8,17,18\}$, so $k_0\ge24$ is needed. Theorem 10.2:
   $2\lfloor\sqrt k/2\rfloor^2\le k/2$ for all $k\le10^6$.
3. (B3)/(B3′): closed form exact to $10^{-15}$; ratio to $2(d+2)q^d$ is $\le1$, with equality at $q=\frac12$.
4. Lemma H constant: $1/\sqrt2-\sqrt2/4=0.35355$.
5. Theorem B′ multiplicity: maximum 4.
6. Proposition 3.1: 0 mismatches between the grid count and $\lceil(K-5\pi/6)/(2\pi)\rceil$ over 204 values of $K$; margin over
   $K/(2\pi)-\frac12$ at least $1/12$, also when the borderline oval is lost.
7. Lemma T: 0 violations of (i) in 80 fields and of (ii) in 320 cases (16 with tall components).

## §12. Novelty
Sources and theorem numbers. TeX sources were downloaded to /tmp and read, except where a secondary citation or an abstract is stated:
- **McAuley**, arXiv:2601.04002 v2 (Feb 2026), *Limit theorems for non-local functionals of smooth Gaussian fields via quasi-association*.
  Theorem 2.4 (centred moment bounds); **Corollary 2.5 ("Superpolynomial concentration")**: two-sided $O(R^{-N})$ for every $N$ on boxes
  $\Lambda_R$, covariance decaying faster than every power (BF included). Its introduction still cites [rv19, bmr20] as the state of the
  art for lower concentration of general fields. No exponential bound.
- **Rivera–Vanneuville**, arXiv:1711.05009, Theorem 1.4: lower tail $\le C_0e^{-c_0s}$ for Gaussian-decaying covariance (BF), polynomial
  for power-law decay. Lower tail only.
- **Beliaev–Muirhead–Rivera**, arXiv:1811.08169, Corollary 1.6: lower concentration for super-additive counts, $e^{-\gamma s^{d\alpha/(d+\alpha)}}$
  for every γ, i.e. $e^{-\gamma s}$ for BF. Lower tail only.
- **Lakshmi Priya**, arXiv:2012.10302, *Concentration for nodal component count of Gaussian Laplace eigenfunctions*.
  - Theorem 1.6: monochromatic planar fields, two-sided $Ae^{-a_\nu\varepsilon^{16}/\omega_\nu(1/R)}$, i.e. speed $R$ for bounded spectral
    density.
  - Theorem 1.8: lower bound $e^{-C_\kappa R}$, so speed $R$ is sharp there.
  - Theorems 1.9, 1.10: spherical harmonics on balls, arithmetic waves.
  - The method relies on eigenfunction properties and does not apply to BF.
- **Lakshmi Priya**, arXiv:2012.10857 = *Overcrowding estimates for the nodal volume of stationary Gaussian processes*, IMRN 2023, no. 7,
  6132–6163 (online 28 Feb 2022), DOI 10.1093/imrn/rnac035.
  - Theorem 1.1: one-dimensional zero counts.
  - Theorem 1.2: nodal length in $[0,T]^2$; Table 2: Gaussian spectral measure.
  - These are single-box bounds at deviations far above the mean. They give no joint bounds and no information on small components.
- **Feldheim–Feldheim–Lakshmi Priya**, arXiv:2303.14808: one-dimensional over- and undercrowding.
- **Basu–Dembo–Feldheim–Zeitouni**, arXiv:1709.06760: one-dimensional exponential concentration of zero counts. Relevant to Proposition E:
  - §3 applies Jensen's formula to the analytic extension along the line (displays (jensen), (bds), (basic-bd)).
  - Proposition 3.6 decorrelates positive and negative fractional moments of products over diluted points.
  - §4, Lemma 4.1 treats diagonally dominant Gaussian laws.
  - I found no higher-dimensional follow-up treating upper tails of component counts.
- **Gass–Stecconi**, arXiv:2305.17586, and **Ancona–Letendre**, arXiv:2307.10659: finiteness of moments of critical-point counts, with no
  growth rate in the order, hence no tails. **Muirhead**, arXiv:1901.11336: second moments only. **Ladgham–Lachièze-Rey**,
  arXiv:2209.04150: local repulsion. **Hegde**, arXiv:2612.12353: critical-point holes, a lower-tail-type statement.
- Kostlan rarefaction, for the mechanism of Lemma T + Proposition J:
  - **Gayet–Welschinger**, Theorem 1 of their rarefaction paper (as cited in Diatta–Lerario): curves with at least
    $\frac{(d-1)(d-2)}2+1-ad$ components have measure $O(e^{-cd})$.
  - **Diatta–Lerario**, arXiv:1812.10137, Theorem 8: $\mathbb P\{b(Z(p))\ge\alpha d^n\}\le\gamma_1e^{-\gamma_2d}$, via low-degree
    approximation, degree $O(\sqrt{d\log d})$.
  - **Ancona**, arXiv:2009.11951: Theorem 1.2 (rarefaction $O(d^{-\infty})$ of $b_*\ge ad^n$), Theorem 1.3 (exponential rarefaction of
    maximal hypersurfaces) and Theorem 1.5 (approximation by sections of lower degree).
  - All of these concern counts of Harnack/Milnor order (far above the mean), not concentration near $\nu\operatorname{vol}$. They share the
    philosophy "low-degree approximation + Bezout/Harnack bound" with Lemma T + Proposition J.
- Nazarov–Sodin and related work: NS 2009 (spherical harmonics, exponential concentration; Theorem 1.1, as quoted in Lakshmi Priya's
  Result 1.1); NS 2016 §1.6.3 (the problem); Nazarov–Sodin arXiv:2006.07730 (abstract checked: the variance of the component count of
  random spherical harmonics grows as a positive power of the degree; no tail bounds); Rozenshein (arithmetic random waves; Theorem 1.3 as
  quoted in Lakshmi Priya's Result 1.5).
- A final arXiv abstract search on 2026-12-20 (queries: nodal concentration; nodal components large deviation; nodal domains upper tail;
  Bargmann-Fock nodal; nodal count exponential; number of nodal components Gaussian; newest first) found nothing newer on upper tails of
  nodal component counts.

**Conclusion.**
- **Theorem B appears new.** I found no exponential or stretched-exponential upper-tail bound at any speed for the nodal component count of
  BF, or of any planar field that is not an eigenfunction field. The best previous bound is McAuley's Corollary 2.5 (superpolynomial).
- **Corollary B1 appears to be the first two-sided stretched-exponential concentration**, at speed $R$, for the component count of a planar
  non-eigenfunction field. Eigenfunction precedents: NS 2009, Rozenshein, Lakshmi Priya Theorem 1.6. For monochromatic waves speed $R$ is
  sharp (Theorem 1.8 there). For BF only the lower tail is known to have speed $R^2$ (paper, Theorem 1.1 and Proposition 1.2), so the
  speed-$R$ upper tail is a limitation of the method, not of the field.
- **Theorem B′ appears new.** Lakshmi Priya's nodal-length overcrowding gives only single-box bounds far above the mean.
- **Proposition E** is a modest planar/edge version of the BDFZ mechanism (Jensen + decorrelation; Borell–TIS and Gershgorin replace their
  moment computations). Credit it as such.
- **Lemma T and Proposition 3.1** are elementary. Their mechanism parallels the Kostlan rarefaction literature; cite it.

**How the problem sheet should describe the result.** N095 stays **PARTIAL** ("half disk"): part (a) asks for speed $R^m=R^2$ in *both*
tails, and the upper tail at speed $R^2$ is still open. Suggested wording for "Our progress", after the fixes and the project's other
verification steps:

"(a), dimension 2: lower tail at speed $R^2$ for $q*W$ with (W1)–(W3), Bargmann–Fock included (paper, Theorem 1.1), optimal for
Bargmann–Fock (Proposition 1.2). For the
Bargmann–Fock field, unconditionally, an upper tail $\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le
Ce^{-c\sqrt{\operatorname{vol}S(R)}}=Ce^{-c'R}$, hence two-sided concentration at speed $R$ (stretched-exponential in the area). This improves
the superpolynomial bound of McAuley (arXiv:2601.04002, Corollary 2.5) for this field. Also the speed-$R^2$ bound
$\mathbb P\{N^{\ge\delta}_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le7e^{-c\operatorname{vol}S(R)}$ for the components of diameter
$\ge\delta$. The speed-$R^2$ upper tail for all components remains open. It follows from joint exponential one-box tails (OBT), which follow
from (MEP$_{\rm joint}$) and from joint exponential moments of critical-point counts. Part (b) is not addressed."

Do not write "exponential concentration" without "at speed $R$", and do not write "upper tail at the optimal speed $R^2$ for large
components".

## §13. Required fixes
- **F1 (§0, §10, §12: the order of the reductions).** By Theorem 10.2 the chain is (U♭) ⇒ (MEP$_{\rm joint}$) ⇒ (OBT) ⇒ target (U), with
  (MEP$_{\rm joint}$) ⇒ (MEP$_1$). Correct the list "from strongest to weakest". State that (OBT) is the weakest sufficient missing statement
  isolated; its single-box form is necessary for finite-range analogues (A's Proposition 6). State that (MEP$_{\rm joint}$) is a stronger
  sufficient statement reducing (OBT) to extrema with super-small values. Either drop "smallest missing lemma = (MEP$_{\rm joint}$)" or
  define "smallest" in a sense under which it is true. No relation (OBT) ↔ (MEP$_1$) is proved.
- **F2 (§0, §9, §12: Theorem B′).** Describe the theorem as the bound for the event
  $N^{\ge\delta}_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)$, with $\nu$ the constant of all components. It is not concentration of
  $N^{\ge\delta}$ about its own mean $\nu_\delta\operatorname{vol}$. Remove "optimal speed $R^2$", or prove a matching lower bound
  $e^{-CR^2}$ for that event.
- **F3 (§8, inherited by §9 and by Theorem 10.2: the parameters).** List the parameter conditions explicitly instead of "verbatim":
  - (s1) replaces the first half of (P1), and (s2) the second half.
  - $M\in\mathbb N$ with $M\ge\eta s^2$ (needed for $\delta=\eta s^2/(3M)\le1$ in Lemma 4/fewbad; absent from A §7, present in the paper's
    (P2)) and $M\ge M_0(C_J,c_J,\eta s^2,p_1^2)$. For Theorem B′ add $e^{-\theta'M}C_h^{n_h}\le\theta'\eta s^2/2$; for Theorem 10.2,
    $M\ge M_0'$.
  - $R$ large so that $|J^+|\ge p_1^2/(\eta s^2)$.
  - Say that the closed-tile version of A §7 is used ($N(F;Q_j)\le\tilde Y_j=N(F_r;Q_j^{+1})\le N(F;Q_j^{+2})$ on $\mathrm{Good}_j$; valid
    because the tube of Lemma 2 with $\ell=1$ moves components by less than 1), and harmonise $J^+$ ($S(R)$ in A, $\bar S(R)$ in the paper).
- **F4 (measurability).** Add one line: $N(F;\Lambda(c,L))=\lim_nN(F;\operatorname{int}\Lambda(c,L+\frac1n))$, a decreasing limit of a.s.
  finite counts, so the counts in closed squares used by Proposition J and $S_j$ are random variables. For $N^{\ge\delta}$ prove measurability
  or state Theorem B′ for the outer probability.
- **F5 (notation clashes).** $(\theta_1,C_1)$ are used for the $h=1$ constants of Proposition E, for a constant inside its proof, and, in the
  paper, $\theta_1=\theta_0/8$ and $c_1,C_1$ of Proposition 1.3. $M$ is used for $\sup|\Psi|$ in (B3) and for the truncation level in §8.
  $C_4$ is the (B4) constant and the (OBT) constant. $c_1$ in (MEP$(c_1)$) clashes with the paper's $c_1$. Rename.
- **F6 (Corollary B1 and the §0 wording).** State the rate as $e^{-c\sqrt{\operatorname{vol}S(R)}}=e^{-c'R}$ ("speed $R$"; stretched-exponential
  in the area), not as "exponential concentration". Cite McAuley precisely: arXiv:2601.04002 v2, **Corollary 2.5** (two-sided
  $O(R^{-N})$ on boxes, broad class). Add the eigenfunction context (Lakshmi Priya arXiv:2012.10302, Theorems 1.6 and 1.8) and note that for
  BF the lower tail already has speed $R^2$.
- **F7 (§2: credits and references).**
  - Credit the mechanism of Proposition E to Basu–Dembo–Feldheim–Zeitouni (arXiv:1709.06760, §3 Jensen + Proposition 3.6; §4 Lemma 4.1).
  - Credit the low-degree-approximation mechanism of Lemma T + Proposition J to the Kostlan rarefaction literature (Gayet–Welschinger,
    Theorem 1; Diatta–Lerario arXiv:1812.10137, Theorem 8; Ancona arXiv:2009.11951, Theorems 1.3, 1.5).
  - Give the overcrowding paper as IMRN 2023, no. 7, 6132–6163, DOI 10.1093/imrn/rnac035 (online 2022).
  - Give McAuley's result its number (Corollary 2.5).
- **F8 (§9 (iii), cosmetic).** Define $n_h$ as the maximum over $j$ of the number of edges of $\mathcal E_h$ meeting $\Lambda(sj,s+4)$
  ($s/h$ need not be an integer), or restrict to $\delta\in\{2/n\}$ without loss of generality.
- **F9 (cosmetic).** Proposition 3.1, polynomial version: add the one-line argument for a lost borderline oval (margin $\frac1{12}$, §2(4)).
  Lemma S: state Lemma T's standing hypotheses. `code_B/bf_tails.py`: the docstring says box sides {2,4,8}, but `BOX_SIDES = (4, 8, 16)`.

## §14. Files used
- `targets/nodal-concentration-bf/constructor_B.md`: commit d2e3d5ae, md5 **2df879f5532eecc5fda39b669c11a516**, 454 lines (audited).
- `paper/nodal-concentration-bf/main.tex` (md5 9ede8b96cc6fcb7e975ad9abe65bcd42): definition of $T_i$ and Lemma U (lines 132–143), credits
  (154–157), proof of Theorem thm:upper (472–537).
- `targets/nodal-concentration-bf/constructor_A.md` (md5 ef778d6d8fd20a95af2f4da16f8d0928): §7 (proof of Theorem 2, closed tiles), Lemma 4,
  (F3), (F8).
- `targets/nodal-concentration-bf/AUDIT.md` (md5 8015ee585518851b6642e94ef64adab5): earlier verdicts.
- `problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex` (md5 11e080db5cc55d60b6a9555ecf365ab1): status lines 36–46,
  §"Our progress".
- `targets/nodal-concentration-bf/code_B/`: `lb2_counterexample.py`, `bf_tails.py` and outputs (read, not re-run).
- `targets/nodal-concentration-bf/code_hostile_B/checks_B.py` and `checks_B_output.txt` (written for this audit).
- arXiv TeX sources in /tmp: 2601.04002 (v2), 2012.10302, 2012.10857, 2303.14808, 1709.06760, 1711.05009, 1811.08169, 1812.10137, 2009.11951,
  2305.17586, 2307.10659, 1901.11336, 2209.04150, 2612.12353. DOI record of 10.1093/imrn/rnac035. arXiv abstract searches (§12).

## §15. Confirmation of version 2

Date: 2026-12-20 23:08 PST. Target: `constructor_B.md` version 2, commit 6ec1350b, **md5 028b534ca2ac27b87b8774410f690257**, 599 lines, read through
`git diff d2e3d5ae` and a word diff against version 1. The new §8 and §9 were checked line by line against the paper (`main.tex` lines 240–375 and
466–540: hoeffding, stab, cor:count, fewbad, sigma, (P1)–(P4) and the proof of Theorem thm:upper) and against A (Lemmas 1–4, §7, (F3), (F4), (F8)).

**Verdict: CONFIRMED for the mathematics.** F1–F9 are applied correctly, the written-out §8 and §9 are correct, and nothing else in the mathematics
changed. Two citation errors remain in the credit text (E1, E2 below). Both come from this audit's own §12 and F7, which version 2 follows faithfully;
they change no verdict, and each needs a one-line fix.

*F1–F9.*
- F1 ✓. §0, §10 and §12 give the chain (U♭) ⇒ (MEP$_{\rm joint}$) ⇒ (OBT) ⇒ target (U). (OBT) is called the weakest sufficient missing statement
  isolated (its single-box form is necessary for finite-range analogues), and (MEP$_{\rm joint}$) a stronger sufficient one. "Smallest missing lemma"
  survives only as A's description of (LB2). No relation (OBT) ↔ (MEP$_1$) is claimed.
- F2 ✓. Theorem B′ is described everywhere as a bound for $\{N^{\ge\delta}_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}$, with ν the constant of all
  components, not as concentration about $\nu_\delta\operatorname{vol}S(R)$. No optimality is claimed, and the §0 bullet now says $\delta\in(0,1]$, as the
  theorem does.
- F3 ✓; details below.
- F4 ✓. (B11) is correct. Version 2 uses outer probability for $N^{\ge\delta}$ and also for $C$ and $E_\eta$. Every step that uses it (monotonicity,
  countable subadditivity, Markov and Hölder through measurable majorants) is valid for outer measure.
- F5 ✓. Every clash listed in F5 is renamed, and no old symbol survives in a conflicting role.
- F6 ✓. The rate is written as speed $R$, i.e. $e^{-c\sqrt{\operatorname{vol}S(R)}}$, throughout. McAuley is cited as Corollary 2.5. Lakshmi Priya's
  Theorems 1.6 and 1.8 were checked against the arXiv source (numbering and content). The lower-tail term $2e^{-c\operatorname{vol}S(R)}$ in Corollary B1
  is A's Theorem 1.
- F7 ✓, except E1 and E2. The Basu–Dembo–Feldheim–Zeitouni credit and title, the IMRN reference and DOI, the Gayet–Welschinger bibliographic data and
  Ancona's theorem numbers are correct.
- F8 ✓. $n_h$ is a maximum over $j$, with no integrality assumption on $s/h$.
- F9 ✓. The borderline-oval argument is correct, and Lemma S states Lemma T's hypotheses. The `bf_tails.py` mismatch (docstring "{2,4,8}",
  `BOX_SIDES = (4, 8, 16)`; the code is unchanged) is recorded in §11, which is enough for a cosmetic item.

*§8 and §9 (F3).*
- Order of choices: (s1); (s2), then $L=s+4$, $D_0$, $C_J$, $c_J$ and $p_1=\lceil D_0/s\rceil$; (M); (μ); (r), then $p=\lceil(4r+4)/s\rceil+2$; (R).
  Each choice depends only on earlier ones.
- $M\ge\max(\eta s^2,M_0(C_J,c_J,\eta s^2,p_1^2))$ is right. $M\ge\eta s^2$ gives $\delta=\eta s^2/(3M)\in(0,1]$, as fewbad requires; this condition is in
  the paper's (P2) but missing from A §7. $M\ge M_0$ is Lemma H's condition with $\eta s^2$ in place of η and $P=p_1^2$ classes. Lemma H has no
  restriction η ≤ 1, so $\eta s^2>1$ is allowed.
- $|J^+|\ge p_1^2/(\eta s^2)$ is exactly Lemma H's condition $|J|\ge P/\eta$ under the same substitution, and it holds for large $R$ by (8.0).
- (8.0) (Steiner) and (8.0′) (closed tiles; Lemma 2 with ℓ = 1) are correct. (8.1), (8.2), steps (a)–(c) and the conclusion
  $(\nu+7\eta)|J^+|s^2\le(\nu+\varepsilon)\operatorname{vol}S(R)$ reproduce the paper's proof, with Lemma U replaced by Proposition E and Lemma H. Checked
  individually: the independence distance $(p-1)s-4>4r$, both Hoeffding exponents, the admissibility condition $m_H\le\mu\sqrt\delta/(2\sqrt2)$,
  $3\delta=\eta s^2/M$, and $1+3+1+2=7$.
- §9 changes exactly what it should. (r) uses $\bar\delta$. $M\ge\eta s^2$ is kept, and $M\ge M_0$ is replaced by $e^{-\theta'M}C_h^{n_h}\le\theta'\eta s^2/2$.
  $p_1$ and the first condition of (R) are dropped, since Lemma H is not used. Theorem 10.2 takes $M\ge M_0'$ from Lemma H′ and drops the first
  condition of (R); this is correct, since Lemma H′ has no condition on $|J|$.

*No other change.* §4 and §7 have no hunks. Every other hunk is one of F1–F9 or an F5 rename. No statement or proof changed outside the F-fixes.

*Remaining: citation errors in the credit text (errata to this audit's §12 and F7).*
- **E1.** §2 says that Diatta–Lerario's Theorem 8 is proved "via approximation by polynomials of degree $O(\sqrt{d\log d})$". That degree belongs to
  their Theorem A (approximation with probability $1-O(d^{-a})$). The proof of Theorem 8 projects onto degree $L=(\alpha/c)^{1/n}d$, which is linear in
  $d$; that is what gives the rate $e^{-\gamma_2d}$. Fix: "via projection onto polynomials of degree $L=(\alpha/c)^{1/n}d$".
- **E2.** §2 ("The mechanism … is that of: Gayet–Welschinger, …") and Remark 6.1 attribute the mechanism "low-degree approximation plus a
  Bezout/Harnack bound" to Gayet–Welschinger. Their proof of Theorem 1 uses currents of integration and weakly laminar currents (their §0.4), and
  Ancona (arXiv:2009.11951, after Theorem 1.3) stresses that his techniques differ from theirs. Fix: credit the mechanism to Diatta–Lerario (Theorem 8)
  and Ancona (Theorem 1.5, used for Theorems 1.2 and 1.3), and cite Gayet–Welschinger (Theorem 1) as the first exponential rarefaction result, proved
  with laminar currents.
- Neither changes the novelty assessment of §12: all three works concern counts of Harnack/Milnor order, far above the mean.

Sources re-read for this section: Diatta–Lerario arXiv:1812.10137 (Theorem A, Theorem 8 and its proof, Remark 5); Ancona arXiv:2009.11951 (TeX:
Theorems 1.2, 1.3, 1.5 and the paragraph after Theorem 1.3); Gayet–Welschinger, §0.4; Lakshmi Priya arXiv:2012.10302 (TeX, numbering of §1); the
arXiv abstract page of 1709.06760 (title).
