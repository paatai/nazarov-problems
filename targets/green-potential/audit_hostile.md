# Hostile audit (with literature duty) — N006 / P011-Q3, `constructor_A.md` version 3

Author: Curated by Paata Ivanisvili.

Status: complete.
Audited files: `constructor_A.md` version 3, `NOTE.md`, `code_A/` (n1, n2, n3, n3b).
Source: Nazarov–Treil–Volberg (NTV), J. Amer. Math. Soc. 12 (1999), §8 = `data/src/P011/main.tex`, lines 1969–2250.
Cited papers read in their TeX sources (kept outside the repository): arXiv:1001.4043 (LSUT, J. Funct. Anal. 263 (2012)),
arXiv:1201.4319 (LSSU, Duke 163 (2014)), arXiv:1301.4663 (Lacey, Duke 163 (2014)), arXiv:1312.0843 (Hytönen, PLMS 117 (2018)),
arXiv:1304.5004 (Lacey's survey "The two weight inequality for the Hilbert transform: a primer"), arXiv:1003.1596 (NTV 2005 preprint).

Notation as in `NOTE.md` §2. "R1–R5" are the readings of "weights" fixed in §D1.

## Summary

**No fatal error was found.** I checked every proof in constructor A line by line and recomputed all the stated constants. Reruns of
the constructor's scripts reproduce the reported numbers exactly. The published 2014 characterisation is used within its
hypotheses. Two claims need small fixes, Theorem 3+ (a constant) and Theorem 5 (a definition). Neither fix changes a conclusion.

What the work proves, under the reading of `NOTE.md` §2 (R1 below). There, weights are nonnegative integrable functions or finite
measures and may vanish. Boundedness means $\int|Hf|^2v\le C\int|f|^2w^{-1}$, which is NTV's own $M_v^{1/2}HM_w^{1/2}$ formulation.
* (8.1) is necessary: $\sup_zw(z)v(z)\le\|H\|^2$ (Prop. 1).
* (8.2), (8.3) and both conditions (8.5), (8.6) of NTV Theorem 8.3 are not necessary. Theorem 3 gives one explicit pair,
  Corollary 3' a quantitative version, and Theorem 3+ a version with $w,v>0$ a.e.
* (8.4) is not necessary (Theorem 6). The proof cites the 2014 characterisation, whose hypotheses §6.6 verifies.

The only substantive caveat concerns interpretation, not mathematics. NTV define $H$ "first on trigonometric polynomials". Those lie
in $L^2(w^{-1})$ only when $w^{-1}\in L^1$, and none of the constructor's pairs has $w^{-1}\in L^1$. I verified two fully specified
strengthenings, S1 and S2 in the fixes section. Together they give one pair with $w\ge\epsilon>0$ and $v>0$ a.e., with $\log v\in L^1$
and $H$ bounded on trigonometric polynomials, for which (8.2), (8.3), (8.5), (8.6) all fail. So for those four conditions the answer
survives NTV's literal setting and Sarason's outer-function setting.

For (8.4) with positive weights, the question stays open in the constructor's work (ledger item C8). Obstruction O1 shows why
isolated atoms can never work when $v^{-1}\in L^1$. Sketch S3 gives a perturbation of the glued Cantor pair that appears to close C8,
even for the symmetric reading $w^{\pm1},v^{\pm1}\in L^1$. S3 is not audited.

**Literature.**
* Prop. 1 is KNOWN: Treil's argument in Sarason's problem-book note (1994), and NTV's 2005 preprint §3.
* Prop. 2 is KNOWN in substance: Petermichl–Wittwer, Michigan Math. J. 50 (2002), one-weight case. The constructor's proof is
  independent.
* The LSUT Cantor pair and its boundedness are KNOWN (LSUT, J. Funct. Anal. 263 (2012), Theorem 10.1).
* Everything else is NEW AS FAR AS WE CAN TELL.
* No work addresses whether (8.2)–(8.6) are necessary for two weights. The question was open.

**N006 as posed is answered, and the answer is NO.** N006 asks for "a pair $(w,v)$ with $H$ bounded for which one of these
conditions fails". Under R1, Theorem 3 supplies such a pair for (8.2), (8.3) and for both conditions of Theorem 8.3, and Theorem 6
supplies one for (8.4). Under R2, R3 and R5, Theorem 3+ together with S1 and S2 supplies one for (8.2), (8.3), (8.5), (8.6). That
already answers N006 as posed, because a single failing condition suffices. Only (8.4) for positive weights, and the symmetric
reading R4 for all conditions, are not settled by audited claims.

## FINAL VERDICT per claim

| id | claim (constructor A) | verdict | novelty |
|----|------------------------|---------|---------|
| A1 | Prop. 1: $\sup_zw(z)v(z)\le\|H\|^2$, so (8.1) is necessary | VALID | KNOWN (Treil, in Sarason's note, *Linear and Complex Analysis Problem Book 3*, Part I (1994) pp. 318–319; NTV arXiv:1003.1596 §3; Lacey's primer) |
| A2 | Prop. 2: one weight $w=1/v$, $v\in A_2$ ⇒ (8.1)–(8.6) | VALID | KNOWN in substance (Petermichl–Wittwer, Michigan Math. J. 50 (2002), §3); the proof here is independent |
| A3 | Lemma 4: separated supports ⇒ $H$ bounded, (8.1), (8.4) | VALID | boundedness is folklore; the (8.4) part is NEW AS FAR AS WE CAN TELL (elementary) |
| A4 | Thm. 3: $H$ bounded, (8.2), (8.3), (8.5), (8.6) all fail | VALID (reading R1) | NEW AS FAR AS WE CAN TELL |
| A5 | Cor. 3': $\|H\|\le C$, constants $\gtrsim\log\frac1\delta$ | VALID | NEW AS FAR AS WE CAN TELL |
| A5+ | Thm. 3+: the same with $w,v>0$ a.e. | VALID WITH FIXES (F2) | NEW AS FAR AS WE CAN TELL |
| A6 | (F1)–(F3), Steps A–D, gluing lemma, transfer | VALID | NEW AS FAR AS WE CAN TELL (standard techniques) |
| A7 | Thm. 5: LSUT measure pair, $H$ bounded, (8.2) and (8.4) fail | VALID WITH FIXES (F3) | the pair is KNOWN (LSUT 2012); the failure of (8.2), (8.4) is NEW AS FAR AS WE CAN TELL |
| A8 | Thm. 6: absolutely continuous pair, $H$ bounded, (8.4) fails | VALID (relies only on the published 2014 characterisation, hypotheses checked) | NEW AS FAR AS WE CAN TELL |
| A9 | §6.6: Poisson $A_2$ and both testing conditions for the LSUT pair, all intervals, all truncations | VALID | boundedness of the pair is KNOWN (LSUT 2012, Thm 10.1, whose verification is only sketched there); this complete proof is NEW AS FAR AS WE CAN TELL |
| A10 | Lemma 7: bounded weights satisfy (8.4) | VALID | NEW AS FAR AS WE CAN TELL (elementary) |
| N1–N3 | numerics (§6.5) | REPRODUCED | evidence only |

**Does the work answer N006 as posed?** Yes, negatively. This holds under R1 (the reading fixed in `NOTE.md` §2), under
R2, and, after S1–S2, under R3 and R5 for (8.2), (8.3), (8.5), (8.6). Open: (8.4) with positive weights, and R4 for all conditions.

## Detailed checks

### D1. Interpretation against NTV's text

* **Poisson extension.** NTV line 1979: $f(z)$ is the Poisson extension. Line 2032 prints $P_z(t)=\frac{1-|z|^2}{|1-\bar zt|}$, without
  the square; this is a misprint, since that function does not integrate to 1. `NOTE.md` uses the standard kernel. Checked.
* **$u'$.** Lines 2039–2040 define $u'=\partial u/\partial z$ (holomorphic), so $|u'|=\frac12|\nabla u|$. I checked this factor at
  every occurrence:
  * §5: facts about $V$, the single atom, (8.3), $K$, (8.5), (8.6);
  * Step C: (C1), (C2);
  * Lemma 7;
  * Prop. 2 (b)–(e).
  It is correct everywhere except one cosmetic slip in Thm. 3+ (F2).
* **Green function.** $G(z,\zeta)=\log|\frac{1-\bar z\zeta}{z-\zeta}|$, so $\Delta G(\mu)=-2\pi\mu$. NTV's "$\Delta G(\mu)=\mu$" is a
  normalisation slip and is irrelevant, because every condition carries a free constant. (P2) uses $-2\pi$ correctly.
* **$H$ and $H_0$.** $H=i(I-2P_+)$ (lines 1972–1976). It differs from the conjugate function by the rank-one map $f\mapsto-i\hat f(0)$.
  $H_0$ has a positive kernel, and its norm $L^2(w^{-1})\to L^2(v)$ is the supremum of $|(H_0f,g)|$ over
  $\|f\|_{L^2(w^{-1})}=\|g\|_{L^2(v^{-1})}=1$ (unweighted duality). The constructor tests with $f=\phi w$ and $g=v$ (or
  $g=V\chi_{L_N}$), whose norms are $\|\phi\|_{L^2(w)}$ and $(\int g^2/v)^{1/2}$. Correct.
* **Theorem 8.3.** NTV give $M=G(Kw\frac{|w'v'|}{wv})=G(K\frac{|w'||v'|}{v})$ and $N=G(K\frac{|w'||v'|}{w})$ (lines 2104–2106), which
  match (8.5) and (8.6) in `NOTE.md` §2.
* **What $L^2(w^{-1})$ means, and whether vanishing weights are allowed.** NTV's introduction (lines 210–247, stated for the Haar
  multipliers; §8 uses the same notation $L^2(w^{-1})\to L^2(v)$) starts from measures $\mu,\nu$, reduces them to $u\,dt$, $v\,dt$,
  sets $w:=u^{-1}$, and states that boundedness $L^2(u)\to L^2(v)$ is equivalent to boundedness of $M_v^{1/2}TM_w^{1/2}$ on
  unweighted $L^2$. In NTV's $u$-language, $w=0$ corresponds to $u=+\infty$, where $L^2(u)$ functions must vanish. Writing $f=w\varphi$
  gives
  $\|M_v^{1/2}HM_w^{1/2}(w^{1/2}\varphi)\|_2=\|H(w\varphi)\|_{L^2(v)}$ and $\|w^{1/2}\varphi\|_2=\|\varphi\|_{L^2(w)}=\|f\|_{L^2(w^{-1})}$.
  In this formulation $w$ may vanish, since $M_w^{1/2}$ simply kills that set. $L^2(w^{-1})$ is then the set of $f$ that vanish
  a.e. on $\{w=0\}$ with $\int|f|^2/w<\infty$, and $\{\varphi w:\varphi\in L^\infty\}$ is dense in it. This is reading **R1**. It is
  the reading of `NOTE.md` §2 and of the whole post-2010 literature ($H(\sigma\,\cdot):L^2(\sigma)\to L^2(\omega)$ with $\sigma=w$,
  $\omega=v$). NTV's own 2005 preprint (arXiv:1003.1596, §3) also works with finite positive measures on $\mathbb T$ (there
  without atoms). §8 itself imposes no
  hypothesis beyond $w,v\in L^1$, which Poisson extensions need (line 1980); it never requires $w,v>0$.

  However, §8 says $H$ is "defined first on trigonometric polynomials" (line 1972), and the proof takes $f,g$ continuous and assumes
  $w,v$ continuous "because the estimates ... are independent from these assumptions" (lines 2120–2122). Trigonometric polynomials
  lie in $L^2(w^{-1})$ only if $w^{-1}\in L^1$. If $|\{w=0\}|>0$, every nonzero trigonometric polynomial has infinite
  $L^2(w^{-1})$ norm, so "bounded on trigonometric polynomials" would be vacuous. The literal reading therefore cannot be the
  intended one for vanishing weights, but it does define stricter readings that a referee may insist on:
  * **R2:** $w,v>0$ a.e.;
  * **R3:** the literal domain, which needs $w^{-1}\in L^1$ (and $w,v\in L^1$) while $v$ may vanish;
  * **R4:** $w^{\pm1},v^{\pm1}\in L^1$, the literal reading in both directions, as in NTV's bilinear proof;
  * **R5:** Sarason's setting, $w=|g|^2$ and $v=|f|^2$ with $f,g$ outer, i.e. $\log w,\log v\in L^1$. This is the setting that
    motivates §8 (lines 2010–2022: Zheng, Sarason, Nazarov, Treil–Volberg–Zheng).

  Which pairs satisfy which reading:

  | pair | R1 | R2 | R3 | R4 | R5 |
  |---|---|---|---|---|---|
  | Thm. 3, Cor. 3', Thm. 5, Thm. 6 | yes | no | no | no | no |
  | Thm. 3+ ($\tilde w^{-1},\tilde v^{-1}\notin L^1$; $\log\tilde w\notin L^1$, because $\log U=\log\kappa-1/d$ and $\int d^{-1}=\infty$ near each point of $D$) | yes | yes | no | no | no |
  | S1–S2 pair (verified here) | yes | yes | yes | no | yes |
* **Do the arc-supported examples answer the question for (8.4)?** No, and the constructor says so. Lemma 4 shows that weights
  supported on separated arcs always satisfy (8.4). Theorem 6's pair also lives in one closed arc, but there $w$ and $v$ interlace
  on every Cantor scale. Under R1 it answers Q(8.4); under R2–R5 it does not.

### D2. Prop. 1 — VALID
* From $b=-z+(1-|z|^2)\sum_{n\ge1}\bar z^{n-1}\zeta^n$ I rederived $[P_+,b]\zeta^j=0$ for $j\ge0$ and
  $[P_+,b]\bar\zeta^j=(1-|z|^2)\bar z^{j-1}k_z$ for $j\ge1$. Since $\int\bar\zeta^j\psi_z\,dm=\bar z^{j-1}$ and
  $\int\zeta^j\psi_z\,dm=0$, this gives $[P_+,b]f=(1-|z|^2)k_z\int f\psi_z\,dm$.
* The extension from trigonometric polynomials to $L^1$ is legitimate: both sides are continuous from $L^1$ into distributions.
* The bound $\|[H,b]f\|\le2\|H\|\|f\|$ holds because multiplication by $b$ is an isometry of both spaces.
* $\|k_z\|^2_{L^2(v)}=\frac{v(z)}{1-|z|^2}$. The test function $f=w\bar\psi_z$ has
  $\|f\|^2_{L^2(w^{-1})}=\int f\psi_z\,dm=\frac{w(z)}{1-|z|^2}$, and the conclusion $w(z)v(z)\le\|H\|^2$ follows.
* This is the classical argument (see Literature). The constant 1 is sharp for the stated inequality.

### D3. Prop. 2 — VALID
* (a): Cauchy–Schwarz gives $vw\ge1$; Hunt–Muckenhoupt–Wheeden together with Prop. 1 gives $Q<\infty$.
* (b):
  * With $F(x,y)=x\log x+x\log y$ one has $F_{xx}=1/x$, $F_{xy}=1/y$, $F_{yy}=-x/y^2$. (P3) then gives the stated $\Delta\Psi$.
  * The AM–GM step is correct, and $\Delta(w^{-1})=2|\nabla w|^2/w^3$ for harmonic $w$.
  * $U\le(2\log Q+3Q)v$ uses $w^{-1}\le v$.
  * (P2) gives $G(|\nabla v|^2/v)\le2\pi(2\log Q+3Q)v$, hence $G(|v'|^2w)\le\frac{\pi Q}2(2\log Q+3Q)v$.
* (c): $\Delta\log w=-|\nabla\log w|^2$, together with Jensen's inequality, gives $G(|\nabla\log w|^2)\le2\pi\log Q$, and
  $K\le\frac\pi2Q\log Q$.
* (d): $G(\frac{w|\nabla v|^2}{v^2})\le\frac Q2G(\Delta v^{-1})\le\pi Qw$, and the stated $C(Q)$ is recomputed exactly.
* (e): Recomputed:
  * the Carleson-box bound $G(z_J,\zeta)\ge\frac{1-|\zeta|}{4\pi|J|}$ on $S(J)$, from (P4) (the box constant is
    $\pi/(2+\pi)^2\ge1/(4\pi)$);
  * $\mu(S(J))\le2\pi^2\log Q\,|J|$;
  * the Carleson-sequence embedding through the maximal function, then Muckenhoupt's theorem.
  The dependence on $[v]_{A_2}$ is real in this proof; Petermichl–Wittwer get a bound $cQ$ (Literature).

### D4. Lemma 4 — VALID
* (i): For angular distance at least $\alpha$, $|\cot\frac{\theta-\tau}2|\le\cot\frac\alpha2$, so
  $|Hf|\le(1+\cot\frac\alpha2)\|f\|_{L^1(m)}$ on $A_v$. Then Cauchy–Schwarz.
* (iii): (P1) bounds the density by $\frac1{1-|z|^2}$. Since $\max(|s-z|,|t-z|)\ge d/2$,
  $|s-z|^{-2}|t-z|^{-2}\le\frac4{d^2}(|s-z|^{-2}+|t-z|^{-2})$. With $\int_{\mathbb D}P_z(s)\,dA(z)=\pi$ this gives $h\le8\pi/d^2$.

### D5. Theorem 3 and Corollary 3' — VALID
I recomputed every constant:
* **Facts about $V$:** $V=\frac1\pi(\arg(\zeta-3)-\arg(\zeta-2))$; $|\nabla V|=\frac1{\pi|\zeta-2||\zeta-3|}\ge\frac1{12\pi}$ on
  $|\zeta|\le1$; and $\frac{\eta}{17\pi}\le V\le\frac{\eta}{2\pi}$.
* **Single smeared atom:** $F'=\frac1{\pi((\zeta-x)^2-\delta^2)}$. For $r\ge2\delta$ the gradient lies between $\frac4{5\pi r^2}$ and
  $\frac4{3\pi r^2}$, and the value is at least $\frac{4\eta}{9\pi r^2}$, since $|\zeta-t|\le\frac32r$. For $r\ge4\delta$ the value is at
  most $\frac{16\eta}{9\pi r^2}$.
* **Separation and $\rho_n$:** $\mathrm{dist}(\zeta,J_m)\ge2^{-n-2}$. The other atoms contribute at most $\frac\pi64^{n+2}$. The
  inequality $\frac\pi64^{n+2}\le\frac{2a_n}{5\pi r^2}$ holds exactly when $r\le\rho_n=\frac{\sqrt{12/5}}{\pi n}2^{-n-2}$, and
  $\rho_n\le2^{-n-3}$ because $\sqrt{2.4}/\pi<\frac12$.
* **(8.2):** $\int_D\eta'^2r^{-4}\,dA=\frac\pi2\log\frac1{4y}$, so the ratio is at least $\frac{32\pi c_v}{729}a_n\log\frac1{4\delta_n}$,
  and $\log\frac1{4\delta_n}\ge n^3$. $D$ lies in $\{|\zeta|\le1\}$, as it must for the bound $|V'|^2\ge c_v$ to apply.
* **(8.3):** I rederived $\frac{2a_n}{81\cdot25\cdot17\pi}\log\frac{\rho_n}{4\delta_n}$ from (G1), $|W'|\ge\frac{a_n}{5\pi r^2}$ and
  $V\ge\frac{\eta'}{17\pi}$.
* **$K$, (8.5), (8.6):** the bounds $X\le16$, $G\ge\frac{2\eta'\eta''}{425r'^2}$, $c_K=\frac8{51000\pi^2}$, and the two final ratios.
* **(P4), (G1), (G2):** from $\frac12\log(1+X)\ge\frac12\frac X{1+X}$ and $X\le8$.
* **Remark (1):** $G(|v'|^2)=\frac\pi4(P[v^2]-v^2)$ follows from Green's formula with $\Delta v^2=2|\nabla v|^2$.
* **Cor. 3':** the same computation with $a=1$ and a fixed $\rho\le\frac18$; $\|H\|\le C$ follows from Lemma 4.

### D6. Theorem 3+ — VALID WITH FIXES (F2)
* **Key bounds:** $\int\frac{e^{-1/|s|}}{s^2}ds=2$. On $\Gamma_n$, $|t-x_n|\le2|\zeta-t|$. (U1) and (U2) hold, and $\frac{8\kappa}\pi=\frac1{25\pi}$.
* **Boundedness, parts (i)–(iii):**
  * Off $A$, $\tilde w=u\le\kappa$ and $\tilde v\le1+\kappa$.
  * On $N_n$, $U\le\kappa e^{-1/(2\delta_n)}$ and $e^{-1/(2\delta_n)}(\frac{a_n}{2\delta_n}+1)\le1$.
  * Off $N_n$, $|\mathcal HF_n|\le2\|F_n\|_1/|t-x_n|$, and Cauchy–Schwarz with weights $a_n$ gives
    $\int U\sum_na_n(t-x_n)^{-2}\le2\kappa\sum a_n$.
  * The transfer constant satisfies $|c|\le\|F_A\|_1$.
* **Lower bounds:**
  * Restricting to $\Gamma_n$ changes the angular factors to $\frac\pi4+\frac12$ and $\sqrt2$.
  * $|\nabla\tilde W|\ge\frac{a_n}{5\pi r^2}$ because $a_n/\rho_n^2\ge4^n$.
  * The denominators satisfy $\tilde V\le\frac\eta\pi$ and $\tilde W(x_n+iy)\le\frac{3a_n}{\pi y}$, and every test point lies in $\Gamma_n$.
* **Presentation:** the text derives $|\nabla\tilde V|\ge\frac1{24\pi}$, which is correct. It gives $|\tilde V'|\ge\frac1{48\pi}$, not the
  $|V'|\ge\frac1{24\pi}$ used in §5. Since the text then says "a new absolute $c$", only the constant changes, but the factor
  $\frac12$ should be written out.
* **Scope:** the theorem holds for R2 but not for R3–R5 (D1). Strengthening S1 shows the choice $e^{-1/d}$ is needlessly drastic.

### D7. §6.1: the LSUT pair against its source; (F1)–(F3) — VALID
* The definition matches the source (arXiv:1001.4043, §10, theorem at TeX line 3497, construction at lines 3519–3600): $\omega$ is
  the Cantor measure, the masses are $s_k=(\frac13)^k(\frac23)^k=(2/9)^k$, and the atoms sit at the zeros of $\mathcal H\omega$ in the
  gaps.
* The inequality (e.H<) is at TeX lines 126–141, with its truncation convention deferred to a later definition.
* Both of the constructor's "audit points" are confirmed in the TeX:
  * lines 776–777: "assuming that $\omega$ and $\sigma$ have no point masses, as the general case is hard";
  * lines 4188 and 4267: testing is verified on Cantor intervals, and "the general case follows easily".
  The constructor's §6.6 bypasses both, so they are not used.
* **(F1):**
  * $h$ is odd and strictly decreasing, with limits $\pm\infty$ (because $\alpha<1$). This also gives a unique zero in every gap.
  * Self-similarity gives $\mathcal H(\omega\chi_{I^k_j})(a+3^{-k}s)=(3/2)^k\mathcal H\omega(s)$.
  * The tail bound is $\le\frac32\sum_{m<k}(3/2)^m\le3(3/2)^k$. Hence $|z-\dot z|\le3u_0|G|$, with $c_0=\frac12-3u_0>0$ whenever
    $u_0<\frac16$.
* **(F2):** checked.
* **(F3):** recomputed $C_1=\frac{63}{5c_0^2}$, $C_2=\frac9{c_0^2}+\frac97$ and $C_3=\frac{99}{5c_0^2}$, using the mass split
  $\frac75(2/9)^m$ (the atom of $G^m$ plus the sibling) and $\sigma(I^m)=\frac95(2/9)^m$.

### D8. Theorem 5 — VALID WITH FIXES (F3)
* **(i):**
  * $\partial_\eta v\ge\frac{12}{25\pi}(9/2)^k$ on $D^k_j$, where $\mathrm{dist}(\xi,E)\ge2\eta$.
  * $G_{\mathbb H}(\frac12+i,\zeta)\ge\eta$: here $X\ge3.2\eta$ and $X\le\frac12$.
  * Each region contributes $c(81/4)^k(2/9)^k9^{-k}=c2^{-k}$, there are $2^k$ regions per level, and the sum diverges.
* **(ii):** this is Step C with point masses, which is simpler: (C1) holds with exact formulas, and (F3c) accounts for all other
  atoms, at every level.
* **Fix:** for the atomic $w$, boundedness must be defined on finitely supported $\varphi$, as (LSUT) does, and then extended by
  continuity. For general $\varphi\in L^2(\sigma)$, the series $\sum_z\varphi(z)s_z(x-z)^{-1}$ need not converge absolutely on $E$:
  for every $x\in E$, $\sum_zs_z|x-z|^{-2}\ge\sum_k(2/9)^k9^k=\infty$. Nothing else in the proof changes.

### D9. Theorem 6: Steps A–D and the gluing lemma — VALID
* **Step A:**
  * $\int_IF^2d\omega_N\le2\int_IF^2d\omega+2\omega(I)\mathrm{osc}_I(F)^2$, using $\omega_N(I)=\omega(I)$.
  * $|x-z|\ge(1+c_0^{-1})^{-1}(|I|+\mathrm{dist}(z,I))$, by (F2), since $\mathrm{dist}(z,K_N)\ge c_03^{-N}$.
  * Cauchy–Schwarz gives $P(|f|\sigma_N,I)^2\le P(\sigma_N,I)P(f^2\sigma_N,I)$, and the double sum is at most
    $C_1C_2\sum f^2s_z(2/9)^{N-k}$.
* **Step B:** $|x-z|\ge c_03^{-N}\ge2\epsilon_N$, so $|\frac1{x-t}-\frac1{x-z}|\le\frac{2\epsilon_N}{|x-z|^2}$; Jensen then applies.
* **Step C:**
  * The cone integral is $\int_{S_z}\eta r^{-2}dA=\sqrt2(\rho|G_z|-4\epsilon_N)\ge\frac\rho{\sqrt2}|G_z|$.
  * $c_*=\frac{\sqrt2\rho}{675\pi^2}$.
  * $\mathrm{dist}(\zeta,J_{z'})\ge\frac12|z-z'|$, because $\rho(1+\frac1{24})<\frac{c_0}2$.
  * $\frac{s_z}{r^2}\ge\frac{9\cdot2^k}{\rho^2}\ge\frac{80C_3}{3}2^k$. The coefficients are $\frac45-\frac3{20}\ge\frac12$ and
    $\frac{16}9+\frac3{20}\le3$, which give $\frac{|W'|}{W}\ge\frac1{12\eta}$.
  * (C2) uses $\frac{(\xi-t)^2-\eta^2}{((\xi-t)^2+\eta^2)^2}\ge\frac{12}{25(\xi-t)^2}$ for $|\xi-t|\ge2\eta$.
  * The sums $\sum_{k<N}1=N$ for both $\mathcal B_N$ and $\|\phi\|^2$ are correct.
* **Step D:**
  * $\mathrm{dist}(\zeta,L_M)\ge2^{-N-3}$ because $8^{-N}\le2^{-N-3}$ for $N\ge2$.
  * The other copies contribute at most $\frac9{35\pi}4^{N+3}$. The required inequality $\rho^2\le\frac{105}{1280}2^{N+k}$ was checked
    directly.
  * The perturbations total at most $\frac3{10}$ of the main terms, so (C1) holds verbatim.
  * $\partial_\eta$ of the other copies is $\ge0$ on the relevant region.
  * The own copy gives $V^{(N)}\ge\frac{0.92}\pi8^N\eta$ (in fact $\ge\frac{0.99}\pi8^N\eta$). The others give at most
    $\frac{64}{7\pi}4^N\eta$, and the ratio $9.94\cdot2^{-N}<1$ for $N\ge4$, so $g/V\ge\frac12$.
  * Scaling: $P[F\circ T^{-1}]\circ T=P[F]$, $\eta\,dA\mapsto\lambda^3\eta\,dA$, and each logarithmic derivative scales by $\lambda^{-1}$.
  * The final ratio is $\frac12c_*\sqrt N$.
* **Gluing lemma:** diagonal terms plus off-diagonal terms, with $|\mathcal H(f_N\sigma_N)|\le d^{-1}\sigma_N(\mathbb R)^{1/2}\|f_N\|$ and
  Cauchy–Schwarz in $N$, give $2B^2+2\Sigma$. Dilation invariance of $\mathcal H$ preserves the constant $B_2$.

### D10. Transfer $\mathbb R\leftrightarrow\mathbb T$ (§6.4) and $\|H_0\|=\infty$ on $\mathbb T$ — VALID
* $\cot\frac{\theta-\tau}2=\frac{1+tx}{x-t}$ and $d\tau=\frac{2dt}{1+t^2}$ were verified.
* $H=\tilde f-i\hat f(0)$, and the constant $c_F$ contains $-\frac i\pi\int\frac F{1+t^2}=-i\hat f(0)$.
* The weight comparison on $[0,1]$ holds.
* For $H_0$: $|w'/w||v'/v|\,dA$ is conformally invariant, and $1-|\Phi(\zeta)|\ge\frac\eta2$ on $|\zeta|\le1$. All cones $T_N(S_z)$ lie
  in $\{|\zeta|\le1\}$.

### D11. §6.6: the cited theorem and (T0)–(T2) — VALID
* **The cited theorem against its text.** In arXiv:1201.4319, the main theorem (label `t:main`, TeX lines 161–180) is stated for
  locally finite positive Borel measures with no common point masses. The norm inequality is
  $\sup_{0<\epsilon<\delta}\|H_{\epsilon,\delta}(f\sigma)\|_{L^2(w)}\le\mathscr N\|f\|_{L^2(\sigma)}$, uniform over hard truncations
  (lines 132–148). The theorem uses $P(\sigma,I)=\int\frac{|I|}{|I|^2+\mathrm{dist}^2}$ (line 155) and gives
  $\mathscr N\approx\mathscr A_2^{1/2}+\mathscr T$. Its local part is arXiv:1301.4663. Proposition `p:A22` (lines 273–288) shows
  that, under $A_2$, uniform bounds for hard and for smooth truncations are equivalent.
* **The hypotheses hold.**
  * Local finiteness: $\sigma(\mathbb R)=\frac95$ and $\omega(\mathbb R)=1$.
  * No common atoms, because $\omega$ is atomless.
  * Testing is verified for every $H_{\epsilon,\delta}$, so every reading of the convention is covered. The untruncated values also
    exist: at atoms, because $z\notin E$; on $E$, by (G3).
* **(G1):**
  * A ball of radius $t\le3^{-j}$ meets at most two generation-$j$ intervals, so $\omega(B)<2(3t)^\alpha=4t^\alpha$.
  * The layer cake gives $C_F=\frac4{1-\alpha}$, and the Poisson bound is $\min(\frac8{2-\alpha}R^{\alpha-2},R^{-2})$.
* **(G2):**
  * If $m\ge1$ then $3^{-m}\ge2t/c_0>4t$, because $c_0<\frac12$.
  * The atoms have generation $\ge m$ and lie in at most two generation-$m$ intervals, giving $C_\sigma=\frac{18}5(6/c_0)^{2-\alpha}$.
* **(G3):** $\sum_{m<k}2^{k-m-1}3^{m+1}\le3\cdot3^k$.
* **(T0):**
  * $P(\nu,I)\le4\pi P_{\mathbb H}[\nu](c_I+i|I|)$.
  * Far atoms: the layer cake with (G2) applies because $\lambda^{-1/2}\ge2R\ge d$.
  * Near atoms when $d\le\eta$: $\sigma(B(\xi,2\eta))\eta^{-2}$.
  * Near atoms when $d>\eta$: the gap containing $\xi$ holds at most one atom, and every other atom is at distance $\ge d$.
  * Altogether $C'=\max(\frac95,(\frac2\alpha+8)C_\sigma)$, and the stated $\mathscr A_2\le\frac{128C'}{2-\alpha}$ follows.
* **(T1):** (K2) gives $\omega(I)\le2^{-k_0}$, and (G3) gives $|H_{\epsilon,\delta}(\mathbf 1_I\sigma)|\le9(1+c_0^{-1})(2/3)^{k_0}$ on $E$.
* **(T2):**
  * Pointwise lemma: (iii) is the only place where the zeros are used, via $H(\mathbf 1_S\omega)(z)=-H(\mathbf 1_{E\setminus S}\omega)(z)$.
  * The truncation identity $\{\epsilon<|y-z|<\delta\}=B_\delta\setminus\bar B_\epsilon$ holds.
  * Boundary atoms number at most two per generation, with $s_k(c_03^{-k-1})^{2(\alpha-1)}=\frac94c_0^{-2(1-\alpha)}2^{-k}$ and
    $s_k(c_03^{-k-1})^{-2}=9c_0^{-2}2^k$. The split sum is at most $8\sqrt{AB}\,\Omega=36C_Fc_0^{\alpha-2}\Omega$; I also checked
    the case $\Omega>\sqrt{A/B}$.
  * Bulk atoms, case $r\ge|Q|$: $\frac95C_F^2\omega(Q)$.
  * Bulk atoms, case $r<|Q|$: the mass at generation $\ge k_1$ is $\frac952^{-\ell}(4/9)^{k_1}$, and
    $r^{2(\alpha-1)}\le c_0^{-2(1-\alpha)}(9/4)^{k_r+1}$, giving $\frac{81}{20}C_F^2c_0^{-2(1-\alpha)}\omega(Q)$.
* **Conclusion:** Fatou's lemma gives (LSUT) with $\mathfrak N\le\mathscr N$.

### D12. Lemma 7 — VALID
* $\Delta(h^2/u)=\frac{2|u\nabla h-h\nabla u|^2}{u^3}$ for harmonic $u,h$. With $u\le1$, this and $|b|^2\le2|a-b|^2+2|a|^2$ give
  $\Delta\Phi\ge|b|^2$.
* $\Phi\le2P[\phi^2w]$ by Cauchy–Schwarz, and $1-|z|\le\log\frac1{|z|}$. This gives (E) with constant $4\pi$.
* The final bound $\frac14\cdot4\pi\sqrt{\|w\|_\infty\|v\|_\infty}=\pi\sqrt{\|w\|_\infty\|v\|_\infty}$ follows.

### D13. Numerics
* **Reruns, one thread each** (outputs in `/tmp`, not saved). All three reproduce the constructor's tables to the printed digits.
  * n2: $\theta_0=0.2427$ (levels $<10$). Norms $4.3040, 4.5361, 4.6492, 4.7014$ for $N=4,6,8,10$. Increments of $27.66$ per
    generation in the dual pivotal sum $S_N=\sum_zs_za_z^2$.
  * n3 at $N_A=10$ (150 intervals): at the zeros, dual ratio $15.7686$ at $[0.999252,1.00039]$, forward ratio $18.6011$, $A_2$
    ratio $29.66$, and dual ratio on $[0,1]$ equal to $1.8\cdot10^{-22}$. At the centres, dual ratio on $[0,1]$ equal to $3.0479$.
  * n3b: limit $\approx16.4$ along the self-similar family.
* **Independent check:** `code_audit/a1_stepC_check.py`, written from scratch, single thread, 3.4 s; output in
  `code_audit/a1_output.txt`. It discretises $\omega$ at generation 16 with the exact logarithmic formula. The error is second
  order, because each generation-16 piece is symmetric.
  * **(F1):**
    * $u_0=0.129472$, $\theta_0=0.388417$, $c_0=0.111583$.
    * The zeros of levels $<7$ (127 of them) have $\max|z-\dot z|/|G|=0.2322$. The per-level maxima $0.1076, 0.1620, 0.1933, 0.2125,
      0.2245$ agree with n2 to all six printed digits.
    * $\min\mathrm{dist}(z,\partial G_z)/|G_z|=0.268\ge c_0$.
  * **(C1), (C2)** at 25 200 random points of the cones $S_z$ ($N=6$, $\epsilon=\epsilon_*$). The minimum ratios of actual to claimed
    value are $1.88$ for $|\nabla W_N|$, $2.94$ for $W_N$ (upper bound) and $25.8$ for $\partial_\eta V_N$. All are at least 1.
  * **Cone integral $\mathcal B_N(\phi)$** over $\bigcup_zS_z$, by Gauss quadrature, for $N=2,\dots,7$:
    * $\mathcal B_N/N=0.00204, 0.00222, 0.00234, 0.00241, 0.00246, 0.00250$;
    * each generation contributes $0.0019$–$0.0027$;
    * so the growth is linear, about $800\,c_*$ per generation (claimed lower bound $c_*=3.09\cdot10^{-6}$), with
      $\|\phi\|^2_{L^2(W_N)}=N$.

  This confirms the mechanism of Step C ("one unit per generation") and the direction of every inequality used.

## Literature

**Sources checked.**
* All 272 distinct works citing NTV 1999 in a bibliographic citation index: titles and abstracts scanned; relevant ones read in full.
* Web and arXiv keyword searches for: Green potential and Hilbert transform; Green potential and Sarason; Haar multipliers and the
  Hilbert transform; two weight, Poisson and necessary.
* Full texts read:
  * LSUT (J. Funct. Anal. 2012);
  * LSSU and Lacey (Duke 2014);
  * Hytönen (PLMS 2018);
  * Lacey's primer;
  * the NTV 2005 preprint on the pivotal condition (arXiv:1003.1596);
  * Cruz-Uribe–Martell–Pérez (Adv. Math. 216 (2007), sharp two-weight inequalities and the Sarason conjecture);
  * Petermichl–Wittwer, Michigan Math. J. 50 (2002);
  * Petermichl–Wittwer, Studia Math. 186 (2008).
* Treil–Volberg–Zheng (Rev. Mat. Iberoam. 1997) and Nazarov's 1997 counterexample preprint predate §8, so they cannot address it;
  both are cited in §8.
* The full text of Nazarov–Volberg, J. Anal. Math. 87 (2002), was not accessible here. Secondary sources (Lacey's primer, TeX lines
  510 and 4063) describe it as a pair satisfying Poisson $A_2$ and one testing condition but not the norm inequality, a statement
  about testing conditions, not Green potentials.

**Per claim.**
* **Prop. 1: KNOWN.**
  * Treil's complex-variable argument is in Sarason's note "Products of Toeplitz operators", *Linear and Complex Analysis Problem
    Book 3*, Part I (1994), pp. 318–319.
  * Lacey's primer (TeX line 1065) attributes the necessity of the full Poisson $A_2$ condition to this argument, "with close analogs"
    in NTV's papers, and says a real-variable proof is in LSUT.
  * NTV arXiv:1003.1596, §3 ("Necessity in the Main Theorem", TeX lines 660ff.) uses the commutator $H_\mu-M_{\bar b_a}H_\mu M_{b_a}$
    with a Blaschke factor $b_a$. This is the constructor's proof, up to notation.
* **Prop. 2: KNOWN in substance.** Petermichl–Wittwer ("A sharp estimate for the weighted Hilbert transform via Bellman functions",
  Michigan Math. J. 50 (2002), §3) prove, for one weight $\omega$ with $Q=\sup_z\omega(z)\omega^{-1}(z)$:
  * $G(|\nabla\omega^{-1}|^2\omega)\le cQ^2\omega^{-1}$ and $G(|\nabla\omega|^2\omega^{-1})\le cQ^2\omega$. These are (8.3) and (8.2)
    for $w=\omega^{-1}$, $v=\omega$.
  * With $\alpha=\frac{|\nabla\omega||\nabla\omega^{-1}|}{\omega\omega^{-1}}$, the $H_0$ density: $G(\alpha\omega)\le cQ\omega$,
    $G(\alpha\omega^{-1})\le cQ\omega^{-1}$ and $G(\alpha\omega\omega^{-1})\le cQ$. These give $K\le cQ$ and $M,N\le cQ^2\cdot$weight,
    i.e. (8.5) and (8.6).
  * A "harmonic bilinear embedding" (their Lemma 3.3) with $\log\frac1{|z|}\ge1-|z|$, which yields (8.4) with norm $\lesssim Q$.
  The constructor's elementary proof is independent; its (8.4) constant depends also on $[v]_{A_2}$. Petermichl–Wittwer also remark
  that their embedding hypotheses "are no longer necessary" (for the embedding), but give no example. The two-weight necessity
  question is not discussed there.
* **Lemma 4, Thm. 3, Cor. 3', Thm. 3+, Lemma 7: NEW AS FAR AS WE CAN TELL.** No source mentions failure of (8.2), (8.3), (8.5),
  (8.6) for a bounded $H$. The closest relative is Petermichl–Wittwer 2008 (Studia Math. 186): the analogous sufficient conditions
  for the Beurling operator, with heat extensions, and no necessity discussion.
* **Theorems 5, 6 and §6.6.** The pair and its boundedness are KNOWN: LSUT 2012, Theorem 10.1, built to show that the dual pivotal
  condition is not necessary. The constructor's mechanism, that testing $H_0$ on $g=v$ forces a global dual pivotal sum to be
  finite, links (8.4) to that known failure. The link, the absolutely continuous and glued version, and the complete testing proof
  of §6.6 are NEW AS FAR AS WE CAN TELL.
* **Open?** Yes, as far as we can tell, until this work. NTV write "We do not know whether our list represent necessary conditions.
  Most probably it does not." (lines 2024–2026), and the journal version says "However these conditions are most probably not
  necessary." No later work revisits the question. The post-2014 characterisation answers "when is $H$ bounded", not "are (8.2)–(8.6)
  necessary"; the latter needs explicit pairs, which is what constructor A provides.

## Required fixes (fully specified)

* **F1 (scope; required for the claim "N006 answered").** Add after "Precise statement attacked" in `constructor_A.md` §0 (and as a
  note in `NOTE.md` §2):

  > Boundedness is the inequality of `NOTE.md` §2 on all of $L^2(w^{-1})\subset L^1$ ($Hf$ = conjugate function $-i\hat f(0)$),
  > equivalently boundedness of $M_v^{1/2}HM_w^{1/2}$ on $L^2$ (NTV's introduction). NTV's "defined first on trigonometric
  > polynomials" presupposes $w^{-1}\in L^1$; Theorems 3, 5, 6 have $w$ vanishing on sets of positive measure and Theorem 3+ has
  > $\tilde w^{-1},\tilde v^{-1}\notin L^1$ and $\log\tilde w,\log\tilde v\notin L^1$. For (8.2), (8.3), (8.5), (8.6) the strengthening
  > S1–S2 (below) satisfies NTV's literal setting and Sarason's ($\log w,\log v\in L^1$); for (8.4) only R1 is covered.

  In the ledger, tag A4, A5, A7, A8 "[R1]" and A5+ "[R2]".
* **F2 (Theorem 3+).** Make two changes:
  * In "Lower bounds", replace "$|\nabla\tilde V|\ge\frac1{12\pi}-\frac1{25\pi}\ge\frac1{24\pi}$" by
    "$|\nabla\tilde V|\ge\frac1{24\pi}$, hence $|\tilde V'|\ge\frac1{48\pi}$ (so $c_v$ becomes $\frac1{2304\pi^2}$)".
  * Add after the statement: "$\tilde w^{-1},\tilde v^{-1}\notin L^1(\mathbb T)$ and $\log\tilde w,\log\tilde v\notin L^1(\mathbb T)$."
* **F3 (Theorem 5).** Replace "$H(\cdot\,w):L^2(w)\to L^2(v)$ is bounded" by: "$\|H(\varphi w)\|_{L^2(v)}\le C\|\varphi\|_{L^2(w)}$ for
  finitely supported $\varphi$ (dense in $L^2(w)$), i.e. (LSUT) transported by §6.4, so that $H(\cdot\,w)$ extends by continuity
  (equivalently: uniformly over the hard truncations, as in the cited theorem)". Then add the sentence: "Absolute convergence fails
  in general, since $\sum_zs_z|x-z|^{-2}=\infty$ for every $x\in E$."
* **F4 (literature tags).**
  * §2 remark: replace "Literature check pending; this is surely classical" by the citations for A1 above, and tag A1 KNOWN.
  * Tag A2 "KNOWN in substance (Petermichl–Wittwer 2002, §3); independent proof".
  * In §6.1 state that boundedness of the pair is LSUT 2012, Theorem 10.1 (KNOWN), and that §6.6 is an independent complete proof.
  * In `problems/N006-…/problem.tex` "Previous results", the sentence "no later paper addresses these conditions" should read "no
    later paper addresses their necessity; Petermichl–Wittwer (2002) verify them in the one-weight case".

### Optional strengthenings (fully specified, verified by the auditor), an obstruction, and an unaudited sketch

* **S1 (Sarason-type weights: Theorem 3+ with $\log\tilde w,\log\tilde v\in L^1$).** In §5.1 replace $U=\kappa e^{-1/d(t)}$, $\kappa=\frac1{200}$,
  by $U=\kappa\min(d(t),1)^2$, $\kappa=\frac1{400}$. Every step goes through:
  * Key bound: $\min(d,1)\le\min(|t-x_n|,1)$ gives $\int\frac{U}{(t-x_n)^2}dt\le\kappa\int\frac{\min(|s|,1)^2}{s^2}ds=4\kappa$, so (U1) and
    (U2) hold with $\frac{16\kappa}\pi=\frac1{25\pi}$, the same numbers as before. The lower-bound part is then verbatim.
  * Boundedness (iii): on $N_n$, $U\le4\kappa\delta_n^2$ and $4\kappa\delta_n^2(\frac{a_n}{2\delta_n}+1)\le1$. The far part becomes
    $\int U\sum_n\frac{a_n}{(t-x_n)^2}\le4\kappa\sum a_n$. Parts (i) and (ii) are unchanged ($U\le\kappa$).
  * Log-integrability: $\log U=\log\kappa+2\log\min(d,1)$. Split $\mathbb R$ into the cells $C_p=\{d(t)=|t-p|\}$, $p\in D$. The cell
    of $x_n$ has length $\lesssim2^{-n}$, so $\int_{C_{x_n}}|\log|t-x_n||\,dt\lesssim2^{-n}(n+1)$; the cell of $0$ contributes
    $\le\int_{-1}^0|\log|t||dt+O(1)$; and $\min(d,1)=1$ off $[-1,\frac32]$. Hence $\log\tilde w,\log\tilde v\in L^1(\mathbb T)$ (also
    $\log\tilde w\le\tilde w$).
  * Consequently $\tilde w=|g|^2$ and $\tilde v=|f|^2$ with $f,g$ outer. The Riesz projection $P_+=\frac12(I+iH)$ is bounded
    $L^2(\tilde w^{-1})\to L^2(\tilde v)$, because the identity is: $\tilde w\tilde v\le\|H\|^2$ on $\mathbb T$ by Prop. 1 and
    nontangential limits. So the Toeplitz product $T_fT_{\bar g}$ is bounded (Sarason's setting), and (8.2), (8.3), (8.5), (8.6) all
    fail.
* **S2 (NTV's literal setting).** Let $(\tilde w,\tilde v)$ be the S1 pair (or the pair of Theorem 3, or of 3+) and $0<\epsilon\le1$.
  Put $w_*=\tilde w+\epsilon$ and $v_*=\tilde v$. Then $w_*\ge\epsilon$, so trigonometric polynomials are dense in $L^2(w_*^{-1})$
  and NTV's literal definition applies. Moreover $v_*\le2$, and the following hold:
  * *Boundedness.* Split $f=f\frac{\tilde w}{w_*}+f\frac{\epsilon}{w_*}$. The second piece has $\|\cdot\|_2\le\sqrt\epsilon\|f\|_{L^2(w_*^{-1})}$,
    because $\frac{\epsilon^2}{w_*^2}\le\frac\epsilon{w_*}$, and $H$ is unitary on $L^2$. Hence
    $\|H\|_{(w_*,v_*)}\le\|H\|_{(\tilde w,\tilde v)}+\sqrt{2\epsilon}$.
  * *(8.2).* $G(|v_*'|^2w_*)\ge G(|\tilde v'|^2\tilde w)$, and $v_*$ is unchanged.
  * *(8.3) and (8.5).* The numerators are unchanged: $w_*'=\tilde w'$, and $M=G(K\frac{|w'||v'|}{v})$ does not involve $w$ itself. At
    the test points $x_n+iy$, $y\in\{\rho_n,\rho_n/4\}$, $w_*\le\frac{3a_n}{\pi y}+\epsilon\le\frac{4a_n}{\pi y}$ for large $n$, because
    $a_n/\rho_n\to\infty$. The ratios therefore drop by at most a factor of $\frac43$.
  * *(8.6).* Restrict the integral defining $N$ to $\Gamma_n$. There $\tilde W\ge\frac{4a_n\eta'}{9\pi r'^2}\ge\frac{16a_n}{9\sqrt2\pi\rho_n}\ge\epsilon$
    for large $n$, so $\frac{|\tilde W'|}{w_*}\ge\frac{|\tilde W'|}{2\tilde W}$. The ratio drops by a factor of 2 and still tends to
    $\infty$.

  Starting from the S1 pair, this gives one pair with $w_*\ge\epsilon$, $v_*>0$ a.e., $\log w_*,\log v_*\in L^1$ and $H$ bounded on
  trigonometric polynomials, which fails (8.2), (8.3), (8.5) and (8.6). This covers R2, R3 and R5. Only $v_*^{-1}\notin L^1$ remains,
  and by O1 that is unavoidable for this mechanism.
* **O1 (obstruction under R4: why isolated atoms cannot work when $v^{-1}\in L^1$).** Work on $\mathbb R$, with the transfer to
  $\mathbb T$ costing only constants. Suppose $\mathcal H:L^2(w^{-1})\to L^2(v)$ has norm $B$ and
  $w\ge\frac a{2\delta}\chi_{[x-\delta,x+\delta]}$. Test with $f=\frac a{2\delta}\chi_{[x-\delta,x+\delta]}$:
  * $\|f\|^2_{L^2(w^{-1})}\le a$, and $|\mathcal Hf(t)|\ge\frac{2a}{3|t-x|}$ for $|t-x|\ge2\delta$. Hence
    $\int_{|t-x|\ge2\delta}\frac{v}{(t-x)^2}\le\frac{9B^2}{4a}$.
  * By Cauchy–Schwarz, $2\log\frac r{2\delta}=\int_{2\delta\le|t-x|\le r}\frac{dt}{|t-x|}$ is at most
    $(\frac{9B^2}{4a})^{1/2}(\int_{2\delta\le|t-x|\le r}v^{-1})^{1/2}$.
  * Therefore $\int_{2\delta\le|t-x|\le r}v^{-1}\ge\frac{16a}{9B^2}\log^2\frac r{2\delta}$.

  In Theorems 3 and 3+ the ratios are of size $a_n\log\frac{\rho_n}{\delta_n}$. If they tend to $\infty$, then
  $a_n\log^2\frac{\rho_n}{\delta_n}\ge(a_n\log\frac{\rho_n}{\delta_n})^2/\|w\|_1\to\infty$, so $\int v^{-1}=\infty$. Under R4,
  counterexamples to (8.2)/(8.3) built from isolated atoms are impossible, and multi-scale (Cantor-type) pairs are needed.
* **S3 (sketch, not audited; would close C8 and settle R4 for (8.2), (8.3), (8.4)).** Let $(W,V)$ be the glued pair of Theorem 6,
  using copies $N\ge N_0(\epsilon)$ only. Let $A_N$ be the $8^{-N}$-neighbourhood and $B_N$ the $2^{-N-4}$-neighbourhood of $L_N$;
  these are pairwise disjoint. Put $U=N^28^{-N}$ on $A_N$, $U=\kappa2^{-N/2}$ on $B_N\setminus A_N$, and $U=\kappa$ elsewhere, and
  use the pair $(W+U,V+U)$.
  * *Boundedness.* Use the splitting inequality of the constructor's §8. For $(U,U)$, $\|H\|\le\pi\|U\|_\infty$. For $(W,U)$:
    * the local part on $A_N$ is $\le\pi^2N^28^{-N}\cdot\frac{3^N}{2\epsilon}$, using $\sup W\le\frac{3^N}{2\epsilon}$ on copy $N$;
    * the far part uses $|\mathcal Hf_N|\le\|f_N\|_1/\mathrm{dist}$ and $\|f_N\|_1^2\le\frac958^{-N}\|f_N\|^2$, with
      $\int_{A_N^c}U\,\mathrm{dist}(\cdot,L_N)^{-2}\lesssim\kappa2^{-N/2}8^N+2^N$;
    * the copies are combined by Minkowski's inequality and then Cauchy–Schwarz in $N$.
    For $(U,V)$, symmetrically, use $V\le(3/2)^N$ on copy $N$ and $\int_{L_N}V=8^{-N}$. All constants are summable.
  * *Integrability.* $\int U^{-1}\lesssim\sum_N3N^{-2}+\sum_N2^{-N/2}<\infty$, so $w^{\pm1},v^{\pm1}\in L^1$ (R4, hence R2, R3, R5).
  * *Lower bound for $H_0$.* On $T_N(S_z)$ one has $\eta\gtrsim\epsilon24^{-N}$, so $W\gtrsim8^N\eta\gtrsim\epsilon3^{-N}$ and
    likewise for $V$.
    * $P[U]\le N^28^{-N}+O(\kappa2^{-N/2}8^N\eta)$, which is small against these for $N\ge N_0(\epsilon)$.
    * $|\nabla P[U]|=|\nabla P[U-N^28^{-N}]|\lesssim\kappa2^{-N/2}8^N\ll8^N$.
    * So (C1), (C2), $g/V\ge\frac13$ and Step D survive, and $\|H_0\|\gtrsim\sqrt N$ on copy $N$.
  * *(8.2).* The glued pair already fails (8.2): at $T_N(\frac12+i)$, Theorem 5(i) for $N$ generations gives
    $G(|V'|^2W)\ge cN$ with $V\le\frac1\pi+o(1)$. This survives the perturbation for the same reasons.
  * *(8.3).* The ratio is about $N\log3$ near the top atom of copy $N$; this needs checking.
  * *(8.5), (8.6).* Not examined.

  To be written out and audited before it is claimed.
