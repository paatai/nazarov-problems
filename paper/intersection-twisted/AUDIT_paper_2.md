STATUS (2026-12-07 21:58 UTC): paper audit 2 COMPLETE. Verdict: PASS WITH MINOR REVISIONS (required R1–R6, optional O1–O7).

# Paper audit 2 — `paper/intersection-twisted/main.tex` (16 pp.)

Auditor 2 of 2, independent (`AUDIT_paper_1.md` not read). Audited version: `main.tex` md5 `da5cab24dce18c56687516e10a87f974`
(checked), `main.pdf` as committed in 8934945, `STATUS.md` and `code/` as in that commit. Scratch: `/tmp/aud2/build`,
`/tmp/aud2/code` (first minutes only), then `/tmp/it_audit2_5c87/`; audit scripts and their outputs (64 KB) in
`paper/intersection-twisted/code_audit2/`.

## Summary

- **Mathematics: no error found.** I checked every lemma, proposition, theorem and corollary line by line, with emphasis on
  §§5–8. Every statement is in the verified list (`AUDIT.md`: hostile audit, blind reconstruction T1–T6, constructor) or is one of
  the nine STATUS "BEYOND" items. I blind-checked all nine, and all are valid (duty 2).
- **Credit** matches `audit_hostile.md`, except for two precision points in §1.3 (R2, R3).
- **Citations:** all quotations, theorem numbers and journal data are correct, except the title of `[FNRZ10]` (R1).
- **Code:** the rerun reproduces `code/*_out*.txt` digit for digit, and every number in §8 matches. However, a grid-convergence
  check shows that the second orbit of Table 2 is not converged to the printed digits for $j\ge7$: $\dBM$ is off by up to 8.3% and
  $\beta$ by up to 1.6% (R5). One sentence of §8.2 contradicts Table 2 itself (R4).
- **Build and metadata:** clean.
- **Writing:** one sentence of the abstract overclaims ("a twist by a rotation is trivial"; false for odd $m$, R6).

## Duty 1 — Statements, proofs, credit

### 1.1 Inventory against the verified list

| Paper item | Basis in verified list | Audit 2 |
|---|---|---|
| Lemma 2.2, Lemma 2.3 + Cor. 2.4, Lemma 2.5 + Cor. 2.6, Lemma 2.7 | standard; constructor Lemmas 2.1–2.4 | proofs correct. The prism proof of the linear rule, the slab proof of $\int fR_0g=\int gR_0f$ (the bound $(1-\eps^2)^{-1/2}\varpi(2\eps)+\dots$) and the dual Minkowski equality case were all checked. |
| Lemma 2.8 (a)–(e) | (b), (c) verified; (a), (d), (e) elementary | correct; $\abs{\log\beta(K)-\log\beta(L)}\le n(n-1)\log d$ |
| (H1)–(H7), Lemma 2.9 | standard; written proofs BEYOND item 4 | correct (duty 2) |
| Lemma 3.1, Theorem A, Cor. 1.2 | T1, T2, hostile | correct |
| Remark 3.2; Remark 3.3 | BEYOND items 1, 8 (Remark 3.3 also F1) | correct (duty 2) |
| Prop. 4.1, Lemma 4.2, Prop. 4.3, Cor. 4.4 | T3, T4, hostile; Cor. 4.4(d) even $m$ BEYOND item 2 | correct. Checked: the recursions $e_{m+1}=(n-1)e_m+1$ and $f_{m+1}=(n-1)f_m+(-1)^m$; $nf_m=N$ or $N+2$; the volume formula; Cor. 4.4(c) via $S=PP^t$ and $\sqrt{1+a_j^2}\,U_j$ |
| Lemma 5.1, Theorem B | T5, T6, hostile; strictness clause BEYOND item 3 | correct (see 1.2) |
| Lemma 5.2 | BEYOND item 3 | correct |
| Theorem 6.1 | [FNRZ11, Thm 1] | statement matches FNRZ (origin-symmetric star bodies, uniform $\delta_n$) |
| Theorem C, Lemma 6.5, Theorem D | T6, hostile, constructor Lemma 6.1 | correct |
| Lemmas 6.2–6.4, Remark 6.6 | BEYOND items 4, 5 | correct (duty 2) |
| Lemma 7.1, Lemma 7.2(a), Prop. 7.3 | constructor §6.4–6.5(a)(b), hostile; the use of 7.2(b) is BEYOND item 6 | correct |
| Lemma 7.2(b), Prop. 7.4 | BEYOND items 6, 7 | correct (duty 2) |
| Remark 7.5 | F4: heuristic | labelled "a heuristic, not used anywhere". It says the cylinder/disc family is not invariant, that the exact-shape model is not accurate even at leading order, and that no quantitative conclusion is drawn. Consistent with F4 and F5; no model constants (E* ≈ 0.925, β → 3.85, V*) are claimed. |
| §8 (Tables 1–2) | evidence only; the $d_{BM}$ reduction is BEYOND item 9 | see duty 4 |

No statement goes beyond the verified list plus the nine BEYOND items.

### 1.2 Line-by-line notes on §§5–8

- **Lemma 5.1.** The chain is: Lemma 2.8(c) along a subsequence, then monotonicity, then Lemma 2.8(b), so that
  $\beta(IL)=\beta(L)$. Lemma 3.1 and MSY Thm 1.1 then give that $L$ is a centred ellipsoid, and Lemma 2.8(a) and Cor. 2.4(c)
  finish the proof. Correct.
- **Lemma 5.2.** For $IK'=AB_n$ the paper takes $E=sA^{-t}B_n$ with $s^{n-1}=\abs{\det A}/\omega_{n-1}$. Then
  $IE=s^{n-1}\abs{\det A}^{-1}\omega_{n-1}AB_n=IK'$. The function $\rho_{K'}^{n-1}-\rho_E^{n-1}$ is even and continuous with $R$
  of it equal to $0$, so it vanishes by Lemma 2.9(c). Backward induction to $K_0$ uses that $K_0=K$ is origin-symmetric by
  hypothesis and that $K_i$, $i\ge1$, are origin-symmetric by Lemma 2.2(b). Correct.
- **Theorem B.**
  - Busemann (Gardner 2006 Thm 8.1.10) together with Lemma 2.2(b) keeps every $K_j$, $j\ge j_0$, an origin-symmetric convex body.
  - John gives $B_n\subseteq C_k\subseteq\sqrt nB_n$. A Blaschke limit $L$ keeps both inclusions and $L=-L$, so $L$ is an
    origin-symmetric convex body.
  - (5.1) holds: $C'\subseteq C+\delta B_n\subseteq(1+\delta)C$, using the paper's definition of $\dBM$ as an infimum of $b/a$.
  - Lemma 5.1 then gives the contradiction. The strict increase comes from Lemma 5.2; an origin-symmetric ellipsoid is centred.
  - Correct. This is the LaSalle-type argument described in §1.3.
- **Theorem C.** It uses $j\ge1$, so that $K_j$ is origin-symmetric as required by FNRZ Thm 1. Correct.
- **Lemma 6.2.** $\tau_{k_0}^2=\sum_{k>k_0}N_k(1+k)^{-2s}/\sigma(\Sp)$, and $\tau_{k_0}\to0$ because
  $n-2-2s<-1\iff s>(n-1)/2$. Total boundedness follows. Correct.
- **Lemma 6.3** (Dirichlet principle).
  - Step 1: Bessel's inequality is applied to the coefficients and to $\nabla_SY_{k,i}/\sqrt{k(k+n-2)}$, followed by
    $\big(\alpha'^2+\frac{k(k+n-2)}{r^2}\alpha^2\big)r^{n-1}\ge k(\alpha^2r^{n-2})'$. Boundary terms vanish because
    $\eps^{n-2}\to0$ ($n\ge3$) and $v$ is bounded near $0$.
  - Step 2: Green's formula plus monotone convergence.
  - Step 3: $\abs{\nabla(\tilde\varphi\circ u)}\le\Lambda\abs{\nabla u}$ and $L^2$ convergence of the traces.
  - Correct.
- **Lemma 6.4.** I checked the constant $\Lambda^2$ in detail.
  - $\sum_{i<j}(X_{ij}Y)^2=\abs{\nabla_SY}^2$ by Lagrange's identity, since $\langle\nabla_SY,x\rangle=0$.
  - $\norm{Y\circ e^{tX}-Y}\le\abs t\norm{XY}$.
  - Rotations commute with the decomposition into harmonics (H5), so
    $\sum_k\norm{Xf_k}^2\le\liminf t^{-2}\norm{f\circ e^{tX}-f}^2$, while $\norm{g\circ e^{tX}-g}^2\le t^2\sum_k\norm{Xg_k}^2$.
  - The $\Lambda$-Lipschitz bound is applied to one generator at a time, and Lagrange's identity is used on both sides.
  - So the constant is exactly $\Lambda^2$, better than the blind's $n(n-1)\Lambda^2/2$. Correct.
- **Lemma 6.5.**
  - Bounds: $\alpha_i=\omega_{n-1}^{e_i}\le\rho_{I^iL}\le b_i$, $\Lambda_i=(n-1)\omega_{n-1}b_{i+1}^{n-2}$.
  - Chain for $n\ge4$: $(n-2)/2\ge1$, then Lemma 6.4, then (6.2) with $s=1$, giving order $n/2>(n-1)/2$.
  - Chain for $n=3$: order $1/2$, Lemma 6.3, order $1$, Lemma 6.4, order $3/2>1$.
  - (6.2) follows from Lemma 2.9(a): the $k=0$ term is fine because $(n-1)^{(n-2)/2}\ge1$.
  - Correct.
- **Theorem D, Remark 6.6.** Correct. For the remark: $\dBM(I^{j_0}K',B_n)\le\dBM(K',K)^{(n-1)^{j_0}}\dBM(K_{j_0},B_n)$, and FNRZ
  applies to $I^{j_0}K'$, which is origin-symmetric because $j_0\ge1$.
- **§7.**
  - Lemma 7.1(a), (b): midpoint arguments, with the bounds $3r$ and $3t$. Correct.
  - Lemma 7.2: graph Jacobians $1/\abs{u_n}$ and $1/\abs{u'}$; $(z,x_n)$ parametrisation; $C_n$. Correct.
  - Prop. 7.3: $K_\eps\subseteq B_n\cup Z(\eps^{1/n},h)$; $\abs{u_n}\le\sin\phi(\theta)$ on $S_u$; $R_\eps\le C_n'\eps^{-1/n}$;
    $\rho_{IK_\eps}(e_1)\ge c_nh^{n-1}\eps^{n-2}/(n-1)$ with exponent $n-2-(n-1)^2/n=-1/n$; $t\le C_n'\eps^{1-1/n}$.
    Both distances tend to $\infty$. Correct.
  - Prop. 7.4: $z\le\min\{\omega_{n-1}\eps^{n-1}/\abs{u_n},C_n\eps^{n-3}\}$. The band term is $C\eps\,(C_n\eps^{n-3})^p\to0$, also
    for $n=3$. Jensen gives $(Rw)^k\le R(w^k)$, and $\int R(w^k)=\int w^k$. Correct.
- **§8.** See duty 4.

### 1.3 Credit (§1.3) against `audit_hostile.md`

These points match `audit_hostile.md` §4.2 and the table there:
- Lemma 3.1 is "known in substance" through three sources:
  - WWL Thm 4.2 at $i=0$, with the index misprint explained correctly;
  - Lin (7.3) in Lemma 7.1 at $m=n-1$;
  - the dual of Schneider's inequality ([Sch87], [Sch14, p. 570], SZ inequality (1)).
- The LZ97 mechanism, which I verified in an OCR text of LZ97 (kept in /tmp): Prop. 2.7 is
  $V(\Gamma^*_p\Gamma^*_pK)\ge V(K)$, with equality iff the bodies are dilates. It is proved from identity (2.6) and the dual mixed
  volume inequality (1.6), and LZ97 call such arguments "class reduction".
- The scalar case of Theorem A follows from Lin Thm 1.2 + MSY and "is not stated in [Lin26]". The GL-twisted case is new as an
  explicit statement, and Theorem A is "a short consequence of known results".
- Props 4.1, 4.3, Cor. 4.4, Theorems B–D and Lemma 6.5 are "new as far as we can tell".
- Theorem B is described as LaSalle-type, with the SZ Thm 1.3 and AK Thm 2 precedents.

Two deviations:
- **R2.** §1.3 says that Prop. 4.1(a) with $T=c\Id$ is contained in Lin's Thm 1.2 only "for an even period". It is contained in it
  for every period: $I^mK=cK$ gives $I^{2m}K=c'K$, which is a periodic point of $\mathbb I_{n-1}\propto I^2$. The paper's own
  previous paragraph makes exactly this argument. As written, the sentence understates the overlap with Lin. STATUS.md has the
  same restriction.
- **R3.** `audit_hostile.md`: "MSY (2024/25) and Spektor (July 2026) regarded it as open; both wrote before Lin's preprint." The
  paper quotes Spektor ("remains open", "the central difficulty") without saying that this predates Lin (Nov 2026). It then
  concludes "Theorem A should therefore be regarded as a short consequence of known results", where "therefore" does not follow
  from the quotes.

Verdict for duty 1: PASS after R2, R3 (no mathematical change needed).

## Duty 2 — Blind check of the nine STATUS "BEYOND" items

| # | Item | Verdict | Reason (my own check) |
|---|---|---|---|
| 1 | Remark 3.2 ($n=2$) | VALID | Two facts from $\rho_{IK}(u)=\rho_K(v)+\rho_K(-v)$, $v\perp u$: first, $\rho_{I^2K}(u)=2(\rho_K(u)+\rho_K(-u))$. Second, $I^2K=cK$ gives $\rho_K(-u)=(c/2-1)\rho_K(u)$, and applying this twice gives $(c/2-1)^2=1$ with $c/2-1>0$, so $c=4$ and $K=-K$. The converse holds. |
| 2 | Cor. 4.4(d), even $m$ | VALID | $T^2=\Id$ (indeed $T^2=\begin{pmatrix}1&0&0\\0&1&0\\0&0&1\end{pmatrix}$), so $T$ is diagonalizable with eigenvalues $\pm1$, and $\abs{\det T}=1$; Cor. 4.4(a) applies. (Odd $m$: the cosquare $\begin{pmatrix}1&2\\2&5\end{pmatrix}\oplus1$ has eigenvalues $3\pm2\sqrt2$, so (b) excludes it.) |
| 3 | Lemma 5.2 and the strictness in Theorem B | VALID | see 1.2 |
| 4 | Lemma 2.9(a)–(c), $n=3$ sharpness, Lemmas 6.2–6.4 with $\Lambda^2$ | VALID | (a): $v_{n,2l}=\prod_{i=1}^l(1-\frac{n-2}{n+2i-3})$, with $\log(1-x)\le-x$ and an integral comparison giving $\le(\frac{n-1}{n+2l-1})^{(n-2)/2}$. (H6) agrees with $P^{(n)}_k(0)$ ($n=3$: $\abs{P_{2l}(0)}=\binom{2l}{l}4^{-l}\sim(\pi l)^{-1/2}$, so the exponent $1/2$ is sharp). (b) is Jensen plus self-adjointness; (c) uses $v_{n,k}>0$. Lemmas 6.2–6.4: see 1.2. |
| 5 | Remark 6.6 (basin open) | VALID | see 1.2; the set is open in $(\Sc,\dBM)$ and contains all origin-symmetric convex classes by Theorem B |
| 6 | Lemma 7.2(b), $C_n$, use in Prop. 7.3 | VALID | see 1.2; $\max\{2\sqrt2\omega_{n-2},\sqrt2\omega_{n-1}\}$ would suffice, so the stated sum is valid |
| 7 | Prop. 7.4 | VALID | see 1.2 |
| 8 | Remark 3.3 (measure theory) | VALID | $E(u)$, the reflection in $(e_n-u)^\perp$, is Borel with $E(u)e_n=u$. Tonelli gives Borel measurability. $\mu=\mu'$ follows by testing on $f\otimes g$, Stone–Weierstrass and Riesz uniqueness. Null sets: $\int\Ha^{n-2}(N\cap S_u)\,d\sigma=(n-1)\omega_{n-1}\sigma(N)$. Positivity: $\int\rho_{IK}=\omega_{n-1}\int\rho_K^{n-1}>0$, then Hölder. The reading of MSY Remark 1.4 is verbatim-accurate. |
| 9 | §8.2 reduction to $P=\mathrm{diag}(a,a,c)$ | VALID | $E_P\subseteq K\subseteq sE_P\iff\rho_K^{-2}\le\theta^tP\theta\le s^2\rho_K^{-2}$; for fixed $s$ this is a convex set invariant under the rotations about $x_3$, and Haar averaging (rotation by $\pi$ kills the mixed entries) gives $\mathrm{diag}(a,a,c)$. The optimal $a$ gives $s^2=\max\rho^2q_t/\min\rho^2q_t$, which is what the code computes. The ratio is quasiconvex in $t$ (its sublevel sets are slopes of a convex cone), which justifies the scan plus golden-section search. Independent check: for $B_3\cup Z(r,\ell)$ (with $\ell^2>1$) I derived $\dBM=(r^2+(1-r^2)^2/\ell^2)^{-1/2}$, giving 33.294, 33.296, 9.707, 9.874, which matches all four $j=0$ entries. |

Verdict for duty 2: all nine VALID.

## Duty 3 — Citations and bibliographic data

Sources read, all downloaded to `/tmp` or already in the git-ignored `data/`:
- FNRZ: the published Adv. Math. 2011 text (`data/pdf/P076.txt`) and arXiv:1003.4056 (`data/src/P068`, and the abs page: only v1
  exists);
- arXiv sources of MSY 2408.08171 (v4), Lin 2611.23812, Spektor 2607.09412, Saroglou–Zvavitch 1511.03381, Alfonseca–Kim
  1304.3359 and Lin–Xiong 2510.26381;
- an OCR text of LZ97;
- DOI-registry records for every journal item.

- **Quotations.**
  - FNRZ: p. 2630 (the question), Thm 1 and the Corollary on p. 2631, and the abstract's attribution to Lutwak are verbatim.
  - "For $d=2$ every class is fixed": in FNRZ.
  - Gardner numbering: FNRZ cite the linear rule as Gardner Thm 8.1.6 and the multipliers as Groemer Lemma 3.4.7. The paper's
    Gardner 2006 numbers (Thm 8.1.6, Thm 8.1.10, Cor. 9.4.5) agree with MSY's citations of the 2nd edition.
  - MSY: Thm 1.1, Remark 1.4 ("star-shaped bounded Borel set … up to null-sets … modify $K$ on a null-set"), "provides a partial
    answer" (on periodic points), and §1 on Busemann's inequality for star bodies: all accurate.
  - Spektor:
    - §1.3: "the global periodic problem $\IB^mK=cK$ for $m\ge3$, which remains open". The paper elides ", which" with [\dots].
    - §6.2: "we regard the identification of a workable functional as the central difficulty".
    - Both verbatim, section numbers right. Date: July 2026, before Lin (Nov 2026).
  - Lin:
    - Thm 1.2 (strict monotonicity of $\mathcal E_m$ for $n\ge2$, $1\le m<n$; "every periodic point up to dilation is already a
      fixed point up to dilation").
    - (1.6): $\mathbb I_{n-1}=\frac{n-1}{\sigma_n}I^2$.
    - $\mathcal E_{n-1}=\mathrm{const}\cdot\beta^{1/n}$, checked from (1.12).
    - Theorem numbering (theorems numbered within sections).
    - All accurate.
  - SZ:
    - Inequality (1) is Schneider's $P(K)\ge P(\Pi K)$, with SZ citing [Sch3] = Schneider 1987 and [Sch1, p. 570] = Schneider's
      book, 2nd ed.
    - Thm 1.3 (numbering 1.1, Conjecture 1.2, 1.3) is proved from (1) plus their Thm 1.1.
    - Accurate.
  - AK: Thm 2 (theorems numbered consecutively) is accurate.
  - Lin–Xiong: authors Cheng Lin and Ge Xiong, title as in the paper.
- **FNRZ misprint.**
  - The display after FNRZ (2.1) gives $v_{d,k}\approx k^{-(d-2)}$. The correct order is $k^{-(d-2)/2}$, and the paper's (H6),
    Lemma 2.9 and its neutral remark are right.
  - The misprint propagates to FNRZ Lemma 3(3) ($R:U_\alpha\to U_{\alpha+d-2}$; the proof uses $v_{d,k}^2\le Cn^{-2(d-2)}$),
    whose correct gain is $(d-2)/2$.
  - It does not affect FNRZ Thm 1, on which Theorems C and D rely:
    - §6 of FNRZ only needs some positive gain.
    - Step 3 of Lemma 6 needs $\beta=\alpha-\delta+\text{gain}>\alpha$. Lemma 3(2) holds for every $\delta>0$, so any
      $\delta<(d-2)/2$ works instead of $\delta=1/2$.
  - The paper claims nothing beyond this (optional O3 adds a clause).
- **Bibliographic data** (DOI registry):
  - AK15 Canad. J. Math. 67(1) 3–27 (2015) ✓
  - Bus49 PNAS 35(1) 27–31 ✓
  - Bus53 Pacific J. Math. 3(1) 1–12 ✓
  - FNRZ11 Adv. Math. 226(3) 2629–2642 (2011) ✓
  - Lut88 Adv. Math. 71(2) 232–261 ✓
  - LZ97 J. Differential Geom. 47(1) 1–16 ✓
  - MSY25 Invent. Math. 241(2) 509–558 (2025) ✓
  - SZ17 J. Funct. Anal. 272(2) 613–630 (issue of Jan. 2017) ✓
  - Sch87 Results Math. 11(1–2) 165–185 ✓
  - WWL15 Ann. Polon. Math. 113(3) 243–253 ✓ (the registry has 243–253; `audit_hostile.md` wrote 243–252)
  - Joh48, Gar06 (2nd ed., EMA 58), Gro96 (EMA 61), Sch14 (2nd exp. ed., EMA 151; §1.8 contains the Blaschke selection theorem)
    and SW71: standard data, correct.
  - Lin26, Spe26, LX25: titles and authors match the arXiv sources.
- **Error (R1).** `[FNRZ10]` carries the title of the published paper. The arXiv preprint 1003.4056 is titled *The behavior of
  iterations of the intersection body operator in a small neighborhood of the unit ball*. Its p. 2 does contain the quoted
  question.

Verdict for duty 3: PASS after R1.

## Duty 4 — Code rerun and numerics (evidence only)

- **Rerun.** I ran `python3 lemma1_check.py fine`, `python3 orbit_dbm.py 0.03 0.925 0.95` and `python3 orbit_dbm.py 0.1 0.6 0.925`
  single-threaded, taking 75.6 s, 8.7 s and 8.8 s (93 s in total; the paper says "about one and a half minutes"). The outputs are
  identical to `code/lemma1_check_out.txt`, `code/orbit_dbm_out.txt` and `code/orbit_dbm_out_r0.1.txt`, except for timing lines.
- **§8.1 / Table 1.**
  - All 14 rows match: $\beta(K)$, $\beta(IK)$, $Q$.
  - $Q\in[0.8088,0.9910]$ for the 12 non-ellipsoids (min 0.8088304665, max 0.9909126492); $Q=1.0000000000$ for the ball and the
    ellipsoid.
  - Lutwak residuals: at most $2.28\cdot10^{-13}$ for the smooth bodies and the bumpy body, and at most $2.03\cdot10^{-4}$ for the
    unions of balls and the Hölder body (the paper says $<2.3\cdot10^{-13}$ and $<2.1\cdot10^{-4}$).
  - Linear rule: $3.7\cdot10^{-16}$ / $1.5\cdot10^{-14}$ for the smooth body, and up to $1.1\cdot10^{-4}$ / $7.5\cdot10^{-4}$ for
    the non-smooth ones.
  - Grid and $M$: as stated.
  - "All but the first two are not origin-symmetric": confirmed (`code_audit2/symmetry_check.py`; relative asymmetry
    $\max\abs{\rho(\theta)-\rho(-\theta)}/\max\rho$ is between 0.20 and 0.65 for all twelve).
- **§8.2 / Table 2 against the 6000-grid output.** All 56 entries and all statements match:
  - above 7 and 12 for $j\le8$;
  - the ratio alternation: above 400 for even $j$; between 22.2 and 28.6 for odd $j$;
  - $r=0.1$: 9.71 and 9.87, below 1.4 from $j=7$ and from $j=12$;
  - $j=13$ below 1.2 (1.034, 1.092, 1.037, 1.197);
  - $\beta$ increasing.
  - The spheroid/cylinder checks print 1.000000 and 1.414214.
- **Independent checks** (`code_audit2/first_step_check.py`, `first_step_r003.py`).
  - $\abs{K_0}$ by quadrature equals the closed form $\frac43\pi+2\pi r^2\ell-\frac43\pi(1-(1-r^2)^{3/2})$ to $10^{-9}$.
  - At $\alpha=\pi/2$ my Gauss–Legendre value of $\rho_{IK_0}$ equals the closed form
    $\pi+4r\ell-2(r\sqrt{1-r^2}+\arcsin r)$ to $2\cdot10^{-10}$.
  - $r=0.1$: the script's first transform agrees with adaptive quadrature to $1.1\cdot10^{-5}$, and $\beta(K_0)$ to $8\cdot10^{-6}$.
  - $r=0.03$: the 6000-point transform has relative errors up to $2\cdot10^{-3}$ near the equator, and $\beta(K_0)$ is 3.9815
    instead of 3.9801.
- **Grid convergence** (`code_audit2/orbit_dbm_refined.py`, the paper's script with the grid size read from `NGRID`; outputs
  `orbit_{12000,24000}_*_out.txt`, comparison in `compare_grids_out.txt`). Maximum relative change of the reported values from
  6000 to 24000 colatitudes:

  | run | $\beta$ | $\dBM$ |
  |---|---|---|
  | $r=0.03$, $\ell\approx685.2$, all $j$ | 0.18% | 1.1% (at $j=10$: 2.230 → 2.205) |
  | $r=0.03$, $\ell\approx703.7$, $j\le6$ | 0.41% | 0.61% |
  | $r=0.03$, $\ell\approx703.7$, $j\ge7$ | **1.6%** ($j=8$: 5.8044 → 5.8978) | **8.3%** ($j=12$: 2.046 → 1.890; $j=9$: 5.921 → 5.675; $j=10$: 16.287 → 15.818) |
  | $r=0.1$, both runs | $2.5\cdot10^{-5}$ | $1.0\cdot10^{-4}$ |

  The convergence is not monotone. For example, the first orbit at $j=7$ gives 7.053, 7.006 and 7.021 on the three grids, but the
  12000 and 24000 grids agree to within about 1%. On all three grids every qualitative statement of §8.2 and of §1.2 holds:
  - "between 7 and 34 for nine steps";
  - above 7 and above 12 for $j\le8$ (the minima on the 24000 grid are 7.021 and 12.321);
  - the alternation (24000 grid: 413.2 > 400 and 22.17 > 22);
  - the $r=0.1$ statements;
  - $j=13$ below 1.2;
  - $\beta$ increasing.

  Two problems remain. First, Table 2 prints 4 and 2 decimals, which the 6000 grid does not support in the second orbit for
  $j\ge7$ (R5). Second, "afterwards the orbits approach the ball quickly" is false for the second orbit on every grid: after
  $j=8$ its distance is 5.92 and then 16.29 (R4).

Verdict for duty 4: the rerun reproduces the paper exactly; PASS after R4, R5.

## Duty 5 — Build, metadata, hygiene

- **Build.** Three `pdflatex` passes on a scratch copy (`/tmp/aud2/build`, TeX Live 2023) each exit with 0. `main.log` contains no
  `Warning`, no `undefined`, no `Overfull`/`Underfull` and no errors. 16 pages.
- **Committed PDF.** Compared with a fresh build, the committed `main.pdf` has the same size (438030 bytes) and identical
  `pdftotext -layout` output. The binary files differ in 62 bytes only: `/CreationDate`, `/ModDate` and the trailer `/ID`. So the
  committed PDF matches the source.
- **Metadata** (`pdfinfo`): Title as in the paper; Author "Curated by Paata Ivanisvili"; Creator and Producer empty; Subject and
  Keywords empty.
- **Author line** on p. 1 and in the running head: "Curated by Paata Ivanisvili", not capitalized, because `\NoCaseChange` works.
- **Acknowledgment.** The required one-line acknowledgment sentence matches the wording specified in the audit task character
  for character. It is the last line before `\begin{thebibliography}`, under the heading "Acknowledgments", which is the
  convention of the other project papers.
- **Names.** No other company, lab, product or agent name appears in `main.tex`, in the PDF text, in `STATUS.md` (apart from a
  neutral sentence about that line) or in `code/`.
- **Remark (optional O6).** The PDF info dictionary contains the pdfTeX version banner (`/PTEX.Fullbanner`). It names TeX
  software, not a company or AI product. Some project papers suppress it with `\pdfsuppressptexinfo=-1`.
- **Hygiene.** My scratch is in `/tmp` and `code_audit2/` (64 KB). A stray `code/__pycache__`, created by importing the paper's
  scripts, was removed.

Verdict for duty 5: PASS.

## Duty 6 — Writing quality

The paper is precise and careful about credit. Theorems are stated with their exact hypotheses, the heuristic is clearly
labelled, and the numerics are labelled as evidence. Required:
- **R6 (abstract).** "we show, without using that theorem, that a twist by a rotation is trivial in every dimension $n\ge2$"
  overclaims. What is proved is Prop. 4.1(c): $I^2K=cRK$ forces $RK=K$, which, together with (a), covers even $m$. For odd $m$ a
  twist by a rotation need not be trivial:
  - $n=2$: $IK=2UK$ for every origin-symmetric $K$, with $U$ the rotation by $\pi/2$.
  - $n=3$: for $K=AB_3$ with $AA^t=\mathrm{diag}(\lambda,1/\lambda,1)$, $\lambda\ne1$, and the rotation
    $R'=\begin{pmatrix}0&1&0\\1&0&0\\0&0&-1\end{pmatrix}$, one has $IK=\omega_2R'K$ but $R'K\ne K$ (compare Prop. 4.3).
  - §1.2 (line 94) states the precise version; the abstract should too.
- **R4.** As in duty 4: "afterwards the orbits approach the ball quickly" is false for the second orbit, by the paper's own
  Table 2.

Optional:
- O1: "the affine invariant" in the abstract. $\beta$ is $\GL(n)$-invariant but not translation-invariant.
- O2: "three narrow smooth bumps". The bumps have angular widths of 16°–29°; "three smooth bumps" matches the code's own
  docstring.
- O5: the sentence after Prop. 4.1.

Verdict for duty 6: PASS after R4, R6.

## Required changes (exact text)

- **R1** (bibliography, `[FNRZ10]`). Replace `\emph{The unit ball is an attractor of the intersection body operator}, preprint,
  arXiv:1003.4056, 2010.` by `\emph{The behavior of iterations of the intersection body operator in a small neighborhood of the
  unit ball}, preprint, arXiv:1003.4056, 2010.`
- **R2** (§1.3, second paragraph). Replace `For $T=c\,\Id$ and an even period, Proposition~\ref{p:twistfree}(a) is contained in
  the case $m=n-1$ of \cite[Theorem~1.2]{Lin26}.` by `For $T=c\,\Id$ and every period, Proposition~\ref{p:twistfree}(a) is
  contained in the case $m=n-1$ of \cite[Theorem~1.2]{Lin26}, applied to $I^{2m}K=c'K$ as in the previous paragraph.` Make the
  same correction in the Prop. 4.1 row of `STATUS.md`.
- **R3** (§1.3, end of the first paragraph). Replace `Spektor wrote in 2026 that` by `Before \cite{Lin26} appeared, Spektor
  wrote that`, and replace `Theorem~A should therefore be regarded as a short consequence of known results.` by `In view of
  \cite{Lin26} and \cite{MSY25}, Theorem~A should nevertheless be regarded as a short consequence of known results.`
- **R4** (§8.2, first paragraph after the description of the method). Replace `while $\beta(I^jK)$ increases slowly from about
  $3.98$; afterwards the orbits approach the ball quickly.` by `while $\beta(I^jK)$ increases from about $3.98$, slowly at
  first. The distance is below $2.3$ from $j=9$ on in the first orbit, and from $j=11$ on in the second, where it is still above
  $5$ at $j=9$ and $j=10$.` This holds on the 6000, 12000 and 24000 grids.
- **R5** (§8.2, after `as Lemma~\ref{l:mono} requires.`). Add: `For $r=0.03$ the discretization error is not negligible: on a
  grid of $24000$ colatitudes the entries of Table~\ref{tab:orbits} change by less than $1.2\%$, except in the second orbit for
  $j\ge7$, where $\beta$ changes by up to $1.6\%$ and $\dBM$ by up to $8.3\%$ (at $j=12$ it becomes $1.89$). For $r=0.1$ no
  reported value changes, and all statements of this paragraph hold on both grids.`
  - Acceptable alternative: give the script a grid-size parameter, recompute Table 2 on 24000 colatitudes (values in
    `code_audit2/orbit_24000_0.03_out.txt`), and update "6000", the run time, and R4's numbers if needed.
- **R6** (abstract). Replace `and we show, without using that theorem, that a twist by a rotation is trivial in every dimension
  $n\ge2$.` by `and we show, without using that theorem, that $I^2K=cRK$ with $c>0$ and $R$ orthogonal forces $RK=K$, in every
  dimension $n\ge2$.`

Each "replace" string above occurs exactly once in `main.tex`. With R1–R6 applied, a scratch copy (`/tmp/it_audit2_5c87/rtest`)
builds with three `pdflatex` passes, exit 0, no warnings, no undefined references, no over- or underfull boxes, and 16 pages.

## Optional changes

- **O1** (abstract). Replace `the affine invariant $\abs{IK}/\abs{K}^{n-1}$` with `the $\GL(n)$-invariant quantity
  $\abs{IK}/\abs{K}^{n-1}$`.
- **O2** (§8.1). Replace `three narrow smooth bumps` with `three smooth bumps`.
- **O3** (after Lemma 2.9). Replace `we only use the bound~(a).)` with `this does not affect \cite[Theorem~1]{FNRZ11}, whose proof
  needs only a positive gain in \cite[Lemma~3(3)]{FNRZ11}, for instance $\delta<(d-2)/2$ in Step~3 of the proof of
  \cite[Lemma~6]{FNRZ11}; we only use the bound~(a).)`
- **O4** (§1.3). Replace `for polar $L_p$-centroid bodies \cite{LZ97}` with `for polar $L_p$-centroid bodies
  \cite[Proposition~2.7]{LZ97}`. The text was read for this audit; the proposition number is right.
- **O5** (after Prop. 4.1). Replace `part~(c) shows that a twist by a rotation produces no further solutions even in the plane`
  with `part~(c) shows that the equation $I^2K=cRK$ with $R$ orthogonal has no further solutions, even in the plane`.
- **O6** (preamble). Add `\pdfsuppressptexinfo=-1`.
- **O7** (`code/orbit_dbm.py`). Read the grid size from an optional argument or environment variable, as
  `code_audit2/orbit_dbm_refined.py` does, so that readers can repeat the convergence check.

## Final verdict

**PASS WITH MINOR REVISIONS** — required R1–R6 (one bibliographic title, two credit sentences, two numerics sentences, one
abstract sentence; no change to any statement or proof), optional O1–O7.

## Re-review (round 1)

Checked on 2026-12-07 (UTC), against `REVISIONS.md` Round 1. Pre-round source `/tmp/it_before_rev.tex`, md5
da5cab24dce18c56687516e10a87f974. New `main.tex` md5 05e1ad4a885cb1689849e60426471ca5 and `main.pdf` md5
7029196e8948cb6dff99e65a435322b5, both equal to the committed blobs at HEAD. `AUDIT_paper_1.md` was not read. For the
FNRZ check I fetched the arXiv source of 1003.4056 myself into `/tmp`, and read the published text that `NOTE.md` cites.

**Scope of the diff.** Twelve source lines changed: 49, 112, 115, 117, 119, 291, 336, 356, 383, 625, 654 and 716. All of
them are listed in `REVISIONS.md`. Nothing else changed, in particular no statement, no proof outside Prop. 4.3(b), no table,
the preamble, the author line or the acknowledgment line.

**Inserted text, line by line.**

- Line 49 (abstract). The merged sentence reads correctly: "it does" refers to "$I^mK=TK$ … forces $K$ to be an
  ellipsoid", and "the class of the ball is the only fixed and the only periodic point" is Corollary 1.2. The restriction
  $n\ge3$ comes from the previous sentence. My R6 and O1 appear verbatim. Correct.
- Line 112 (§1). "for its first nine iterates" agrees with §8.2 ($j=0,\dots,8$). On the 6000, 12000 and 24000 grids the
  distances for $j\le8$ lie in $[7.006,\,33.296]$ in both $r=0.03$ orbits, so "between $7$ and $34$" holds on every grid.
  Correct.
- Line 115 (§1.3). `\cite[Proposition~2.7]{LZ97}` is my O4, verbatim. Correct.
- Line 117 (§1.3). My R3 appears verbatim, both parts. Correct.
- Line 119 (§1.3, merged sentence). The mathematics is right. For general $T$, Proposition 4.1(a) is exactly the chain in
  the proof of Theorem A, which uses Lemma 3.1 and Corollary 2.4(c), the $\GL(n)$-invariance of $\beta$; the proof of
  Prop. 4.1(a) says so. The second clause added by auditor 1 is accurate.
  **There is one notation error, and it comes from my own R2.** The clause sets $m=n-1$, the index of Lin's operator
  $I_m$, and then writes "applied to $I^{2m}K=c'K$". Read literally, that is $I^{2(n-1)}K$. The period is called $r$ in
  the previous paragraph ("if $I^rK=cK$ for some $r\ge1$, then $I^{2r}K=c'K$"), so the formula should use $r$. With that
  one character changed, the scratch copy builds with three passes, no warnings, no over- or underfull boxes and 17
  pages. The `STATUS.md` row (line 73) reads "for T = c·Id and every m, (a) is in [Lin26, Thm 1.2], applied to
  I^{2m}K = c′K". There $m$ is only the period, so the row is correct as it stands.
- Line 291 (after Lemma 2.9; my O3 merged with auditor 1's O6). Checked against both FNRZ versions, which number things the
  same way. Lemma 3(3) is "$f\in\mathcal U_\alpha\Rightarrow Rf\in\mathcal U_{\alpha+d-2}$", proved with the misprinted
  decay. Step 3 of the proof of Lemma 6 applies Lemma 3 with $\delta=1/2$ and $\beta=\alpha-\frac12+d-2>\alpha$. With the
  true gain $(d-2)/2$ one needs $\alpha-\delta+(d-2)/2>\alpha$, that is $\delta<(d-2)/2$, and Lemma 3(2) allows every
  $\delta>0$. The smoothing section, also of the published version, only iterates Lemma 3, so any positive gain is enough.
  "The order is $k^{-(d-2)/2}$" agrees with Lemma 2.9(a), and with sharpness for $n=3$. Correct.
- Line 336 (Remark 3.3, auditor 1's R2). The paragraph just before "The chain" is "Positivity". The result used,
  "$\rho_1=\rho_2$ a.e. $\Rightarrow\rho_1'=\rho_2'$ a.e.", is in the paragraph headed "Null sets", so the new
  cross-reference is right and the old "previous paragraph" was wrong. Correct.
- Line 356 (after Prop. 4.1). My O5 appears verbatim, with a comma added. Correct.
- Line 383 (proof of Prop. 4.3(b), auditor 1's O3). The proof of the converse in (a) uses only $K=AB_n$. Applied with
  $A'=sA$, it gives $T=c_m(sA)(sA)^{(m)}V'(sA)^{-1}$, and the determinant argument then gives $c_m(sA)=\lambda_s$. The
  "if" direction is the "if" part of (a). The inserted justification closes a real, small gap. Correct.
- Line 625 (§8.1). My O2 appears verbatim. Correct.
- Line 654 (§8.2). My R4 and R5 appear verbatim. I rechecked them on the 24000 grid. The ratio
  $\max\rho/\min\rho$ for $j\le6$ is above $635$ for even $j$ and in $[22.16,\,28.57]$ for odd $j$, so "all statements of
  this paragraph hold on both grids" stands. Correct.
- Line 716 (bibliography). My R1 appears verbatim, and the title agrees with the arXiv source. Correct.

**Build.** I built a copy of `main.tex` in `/tmp` with three `pdflatex` passes, all exiting 0. The final log has 0 warnings,
0 undefined references and no over- or underfull boxes. The one line my filter caught was the `rerunfilecheck` package
banner. With `SOURCE_DATE_EPOCH=1796680112` (2026-12-07 21:48:32 UTC, the committed creation date) the output is
**byte-identical** to the committed `main.pdf` (md5 7029196e…, `cmp` reports 0 differing bytes), so the committed PDF matches
the source.

**Metadata.** Unchanged from the pre-round PDF: the same title, author "Curated by Paata Ivanisvili", and empty subject,
keywords, creator and producer. The page count is now 17, up from 16. The `\author` line is identical to the pre-round
source. The acknowledgment line is byte-identical to the pre-round line and still directly precedes
`\begin{thebibliography}`. The inserted text adds no names.

**Verdict (round 1):** One change remains: in §1.3 (`main.tex` line 119) replace `applied to $I^{2m}K=c'K$ as in the previous paragraph` with `applied to $I^{2r}K=c'K$ as in the previous paragraph`; with that change, PASS.
