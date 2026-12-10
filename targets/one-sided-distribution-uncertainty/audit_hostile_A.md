# Hostile audit A — one-sided-distribution-uncertainty (N130; P004-Q6 / P005-Q6)

Curated by Paata Ivanisvili.

Role: hostile auditor (see `targets/ROLES.md`). Object: `constructor_A.md` (604 lines) and `code_A/`.
Date: 2026-12-10 (UTC). No git command of any kind was run. Files written: this report and `code_hostile_A/` only.
The blind reconstruction (`blind_reconstruction_A.md`, `code_blind_A/`) and `blind_statements_A.md` were not read.

## Files read (md5)

| File | md5 |
|---|---|
| `targets/ROLES.md` | 29591905c29f7e8ce274ec770f358e29 |
| `targets/one-sided-distribution-uncertainty/NOTE.md` | 9b7ab2b3bce1676c95881a8c9ef3ca7a |
| `targets/one-sided-distribution-uncertainty/AUDIT.md` | c7574f2ddba846f9c3843c02b8d41c96 |
| `targets/one-sided-distribution-uncertainty/constructor_A.md` (audited version) | f7ea61fb1c91328ff54a8925e66893bf |
| `code_A/check_halfdisc_kernel.py` | 21992634b5d16126efe3e6804d768133 |
| `code_A/check_theorem_M_constants.py` | c810665100669e7cb750de7932298998 |
| `catalog/papers/P004.md` | 8cf288ab47f355132487254440a7bad5 |
| `catalog/papers/P005.md` | dbde48c7f9c2db48191ce1b6363e4735 |
| `catalog/openness/E1_uncertainty.md` | 468ad46aca7a546ec097aec392a436c2 |
| `data/pdf/P004.txt` (Russian OCR of P004) | 5a59892bda8ea4c960c9b770137ed325 |
| P005 English draft (`/tmp/p005/paper.tex`, not in the repository) | 347f6f8b717c4c5e0c658726c2e49bb3 |
| `paper/semi-one-sided/main.tex` (related project work, N134) | 5082bc3013f94738230855b9a402ee97 |

Re-checked at the end of the audit. All files are unchanged except `AUDIT.md`. It went from
c7574f2ddba846f9c3843c02b8d41c96 (read at the start) to 0a5afc3f15214f26fe745d7d5176fb0d (modified 03:14 UTC). The new version
adds the coordinator's record of the blind reconstruction. I read it only after the findings below were written; see §8.

Line numbers below refer to `constructor_A.md` unless stated otherwise ("P005 l. n" = line n of the P005 draft).

---

## 1. Overall verdict

**VALID WITH FIXES. No fatal and no serious error.**

- Every [proved] claim was checked line by line. All are correct, with two exceptions:
  - Proposition 4.2 has a wrong justification for a true step, and it relies on a support hypothesis missing from
    (LOC′). Two one-line fixes repair it (F1).
  - The unlabelled closing paragraph of Example 3.3 is heuristic and partly false (F7).
- **Theorem M (Thm 2.1) is correct, including the sharp constant $b_2(p)$.**
  - Each step of the proof was re-derived.
  - The numerical tests agree with it in every case: the Gaussian, P005's Morgan extremal for $q=1.25,1.5,1.75$, and
    adversarial spread-out exceptional sets.
  - No counterexample was found. The proof provably cannot be broken by spreading out the exceptional sets: Lemma R makes
    concentration next to $r=1$ the worst case, and spreading only helps (h2 part D, h3, h7).
- The defects are in the heuristic parts, in one citation gap, and in precision:
  - **F4 (moderate).** Remark 4.4's atom count, ledger #14, is false as stated. For a fixed configuration, far atoms are
    absorbed at deep levels. Atoms centered on the far side cost nothing, so not only the centered Gaussian reaches
    $\sqrt{BB'}=\pi$.
  - **F7 (moderate).** The closing paragraph of Example 3.3 sits in a [proved] block but is heuristic. Its claim that
    "unbounded $\lambda_k$ … is exactly the failure of (LOC)" is false: there are explicit $f$ with infinitely many escaping
    far components that are $K$-localized.
  - **F6 (moderate, novelty).** Dzhrbashyan 1957 is missing. His Theorem 1, in its one-sided form, combined with Lemma R
    already gives Theorem M with the non-sharp half-plane constant of Remark 2.8. Remark 2.9 and any novelty claim must say
    so.
  - **F1 (moderate).** Proposition 4.2 has a wrong justification, and (LOC′) is missing the hypothesis that $f_1,f_2$
    are supported in $(-\infty,0]$. Without that hypothesis (LOC′) holds trivially for every $f$. With both fixes the
    conclusion is true.
  - **Minor:** F2 (Example 3.3 details), F3 (Ingham constant in Remark 4.3), F5 (notation, Remark 2.7 precision, weak
    constructor tests, P005 citation caveat).
- **Is Theorem M progress on N130?** It is a sharp, apparently new theorem for the *mixed* problem: one side has
  position-type decay ((H1): pointwise or $L^1$-tail), the other decays in distribution. It settles the doubly
  distributional problem whenever the exceptional sets on one side are localized (Cor. 2.6, Prop. 4.1), and it reduces the
  core to the localization statement (LOC). It does **not** touch the doubly distributional core (a)/(b)/(c), which stays
  open. Its proof combines classical tools: the Carleman–Nevanlinna formula in an angle (here Poisson–Jensen in a half-disc
  pulled back by $w^{1/q}$) and the bathtub principle. So it is modest, real progress on a sub-case, not on the open
  question itself.

---

## 2. Per-claim verdicts

| # | Claim (lines) | Verdict | Severity | Finding and exact fix |
|---|---|---|---|---|
| 1 | Lemma R (44–59) | VALID | — | Layer cake plus bathtub, correct as written. Sharp (h2 B): shifting $x-c$ to $x-c+0.05$ breaks it, and so does an increasing weight. |
| 2a | Prop. 1.1(i), $C>2\pi$ (68–71) | VALID | — | Gaussian computation correct. |
| 2b | Prop. 1.1(ii), $K(p)\ge b_2(p)$ via sharpness of Morgan (B) (72–79) | VALID WITH FIXES | minor | Correct. Caveats: P005 proves sharpness for the entire function $F$ (P005 l. 2256–2331); the passage to $f$ (P005 l. 2196–2227) says "details left to the reader"; P005 l. 2222 has the typo $(\sin\frac\pi2)^q$ for $(\sin\frac\pi q)^q$. Add after the reference: "(the passage from $F$ to $f$ in P005 l. 2196–2227 is only sketched there)". h4 confirms numerically that $F=P(z)P(-\alpha^{1/q}z)$ has decay/growth ratio exactly $\sin^q(\pi/q)$. |
| 2c | Reduction for $p\in(1,2)$ (80) | VALID | — | $g=\overline{\hat f}$ has $\hat g=\bar f$: this swaps $(p,B)\leftrightarrow(p',B')$, and $b_2(p)=b_2(p')$. |
| 2d | Prop. 1.1(iii), (a)⟹(b) with $K=C/2$ (82–84) | VALID | — | $ab=(B/B')^{1/p'}a^p$ and $Cab<2Ba^p\iff B^{1/p}B'^{1/p'}>C/2$, checked. |
| 2e | (b)⟹(c) (85) | VALID | — | |
| 3a | Prop. 1.2 (86–109) | VALID | — | All constants checked ($\arctan u\ge\pi u/4$ on $[0,1]$; $\beta(b)\ge b\Psi(2b)^2$). |
| 3b | Prop. 1.3 (111–127) | VALID | minor | (i) and (ii) correct. `NOTE.md` ledger #3 claims necessity for **arbitrary** $\psi$; (i) assumes $\psi$ non-decreasing. One line closes the gap (F5): $\hat\psi(t):=\sup_{s\le t}\psi(s)\ge\psi$ is non-decreasing, and $e^{-\hat\psi}$ is again a distribution majorant because $(\hat f\chi_{\mathbb R_-})^*$ is non-increasing. |
| 3c | Prop. 1.4 (129–138) | VALID | — | |
| 4a | Lemma 2.2 (162–171) | VALID | minor | (ii) only needs $T(r)\le Ce^{-Br^p}$ for $r\ge r_0$, because $T\le\|f\|_{L^1(\mathbb R_-)}$. Optional generalization. |
| 4b | Lemma 2.3 (173–178) | VALID | — | Checked symbolically and numerically (h1 §3: $4\cdot10^{-16}$). |
| 4c | Half-disc kernel and bounds (180–192) | VALID | minor | $k_U,a_U$ reproduce *asymmetric* harmonic functions at $i$ to $8\cdot10^{-11}$ (h1 §1). $a_U\le\frac{8\sin\tau}{3\pi U}$ is attained at $U=2$, $\tau=\pi/2$. The constructor's own test is weak (F5). |
| 4d | Theorem M, Steps 1–7 (194–292) | VALID | — | See §3. |
| 5a | Cor. 2.4 (294–299) | VALID | — | |
| 5b | Cor. 2.5 (301–306) | VALID | — | |
| 5c | Cor. 2.6 (308–319) | VALID | minor | $\gamma$ is reused: $\pi/q$ in §2, the localization exponent here, the Gaussian in Ex. 3.3. Rename the exponent (e.g. $\theta$) (F5). |
| 5d | Rem. 2.7 (321–330) | VALID WITH FIXES | minor | The arc term is **exactly** $0$ for every $U$ (odd symmetry), not only "in the limit". The ray and axis terms are exactly $\pm\bigl(\tfrac12\log(1+U^2)-\tfrac12U^2\log(1+U^{-2})\bigr)=\pm(\log U-\tfrac12+O(U^{-2}))$ (h1 §7). |
| 5e | Rem. 2.8 (332–340) | VALID | — | Constant re-derived independently as $(c_p(1)(q^2-1)J_q)^{1/q}$ (h1 §5). Ratio to $b_2$: 3.20 ($p=1.25$), 2.44, 2.00 ($p=2$), 1.71, 1.49, 1.29 ($p=10$). |
| 5f | Rem. 2.9 (342–349) | VALID WITH FIXES | **moderate (F6)** | Missing prior art: Dzhrbashyan 1957 (Carleman formula in $\mathbb C_+$, integral conditions, one-sided variant). Text in §6. |
| 6a | Prop. 3.1 (357–397) | VALID | — | Outer function $Q$, Fejér means, spectral and time sides all checked. |
| 6b | Rem. 3.2 (399–402) | VALID | — | Matches the hypotheses of P005 Lemma 2.6. |
| 6c | (O1)–(O3) (404–426) | (O1) VALID WITH FIXES; (O2) correctly labelled heuristic; (O3) VALID | moderate (via F7) | (O1) as an obstruction to the route of Prop. 3.1 is right. Its identification with the failure of (LOC) is not (F7). |
| 6d | Ex. 3.3 (428–452) | VALID WITH FIXES | minor (F2) + **moderate (F7)** | Core claims correct (h5). $r_\delta$ does not depend on $\delta$. The $\kappa$-conclusion needs $L\ge1/(2r_0)$. The closing paragraph is heuristic and partly false. |
| 7a | Prop. 4.1 (462–476) | VALID | — | Convexity step and bounded piece checked. |
| 7b | Prop. 4.2 (497–506) | VALID WITH FIXES | **moderate (F1)** | "$\hat f=\hat{\tilde f}+\hat f_2=\hat f_2$ has distribution majorant $C_1e^{-B'K^{-p'}t^{p'}}$" does not follow: (LOC′)(ii) bounds $\hat f-\hat f_2$, which is $0$ here. Use the majorant of $\hat f$ from the hypothesis of (b). (LOC′) must require $f_1,f_2$ supported in $(-\infty,0]$; otherwise it holds trivially ($f_1=-f\chi_{(0,\infty)}$, $f_2=f$). Text in §6. |
| 8a | Rem. 4.3 (508–522) | VALID WITH FIXES | minor (F3) | Ingham's constant is $\frac1L\cot\frac\pi{2L\lvert J\rvert}=\lvert J\rvert\,\tilde c(L\lvert J\rvert)$, not a function of $L\lvert J\rvert$ alone. The obstruction itself is right (h6). The bullets on gaps $g<L$ are heuristic and should be labelled so. |
| 8b | Rem. 4.4 (524–541) | Labelled [heuristic] (correct label); **false as stated** | **moderate (F4)** | "One far atom needs $\sqrt{BB'}\le\pi/2$" fails for fixed configurations (h7 d). "Only the centered Gaussian reaches $\sqrt{BB'}=\pi$" is false (h7 a). Text in §6. |
| 9 | §5 numerics, `code_A/` | Reproduced exactly | minor (F5) | Both scripts rerun from copies in `/tmp`. Output identical to §5. Some tests have no discriminating power. |
| 10 | Ledger #10, #14 (592, 596) | #10 VALID WITH FIXES; #14 INVALID as stated | (F2, F4) | #10: add "for $L\ge1/(2r_0)$". #14: rephrase per F4. |

---

## 3. Theorem M, line by line

- **Constants (146–149, 173–178).** $\sup_{s>0}(2\pi\eta s-Bs^p)=c_p(B)\eta^q$, with maximizer $s_*$ and value
  $2\pi\eta s_*(1-\frac1p)$. Also $(c_p(B)\sin^q\gamma)^{1/q}=b_2(p)B^{-1/p}$. Both correct.
- **Lemma 2.2 (162–171).** The splitting $2\pi\eta s-Bs^p\le c_p((1-\delta')B)\eta^q-\delta'Bs^p$ is correct, as is the
  scaling $c_p((1-\delta')B)=(1-\delta')^{-1/(p-1)}c_p(B)$. For (ii), Tonelli gives
  $\int|f|e^{2\pi\eta|x|}=T(0)+\int_0^\infty2\pi\eta e^{2\pi\eta r}T(r)dr$. Correct.
- **Step 1 (197–210).** $G=G_-+G_+$; $|G_+|\le\|f\|_2(4\pi\eta)^{-1/2}$. Boundary values:
  - $G_-$ converges uniformly, by dominated convergence with dominant $|f|e^{2\pi|x|}$, which is (H1) at $\eta=1$;
  - $G_+$ converges in $L^2$ by Plancherel;
  - a subsequence $\eta_j$ converges a.e.;
  - $G\not\equiv0$ because $\hat f\not\equiv0$.

  Also, $f\in L^1(\mathbb R_-)$ follows from (H1) as $\eta\downarrow0$. Correct.
- **Step 2 (212–223).** Dilation:
  - (H1) gives $c\mapsto\lambda^{-q}c$, consistent with $c_p(\lambda^pB)=\lambda^{-q}c_p(B)$;
  - (H2) gives $B'\mapsto\lambda^{-q}B'$, $C_0\mapsto C_0/\lambda$, $t_0\mapsto\lambda t_0$;
  - the product $B^{1/p}B'^{1/q}$ is invariant, and $G_\lambda(\zeta)=\lambda^{-1}G(\zeta/\lambda)$;
  - choosing $\lambda$ with $G(z_*/\lambda)\ne0$ is legitimate, since zeros are isolated along the ray.

  Correct.
- **Step 3 (225–241).** Sector geometry: $\Lambda$ maps $S$ onto $\mathbb H$, $Z(i)=z_*$, $Z(u)=-|u|^{1/q}$ for $u<0$, and the
  arc has imaginary part $U^{1/q}\sin\frac{\pi-\tau}q$. All checked.
  - $G_\varepsilon$ is analytic on $\{\operatorname{Im}z>-\varepsilon\}\supset\overline S$, and $H_\varepsilon$ is
    continuous on $\overline{\mathbb H}$.
  - (J) holds: $\max(\log|H_\varepsilon|,-M)$ is continuous and subharmonic, so it lies below its Poisson integral; then
    monotone convergence as $M\to\infty$.
  - (2.2) is an inequality in $[0,\infty]$.
  - It is used only for $\varepsilon=\eta_j$ with $H_{\eta_j}(i)\to G(z_*)\ne0$, so $-\log|H_{\eta_j}(i)|$ is finite.

  Correct. Numerically, (J) is an identity for the Gaussian ($5\cdot10^{-14}$) and for the Morgan extremals with $p\ne2$
  ($2\cdot10^{-12}$; h3, h4). When $G$ has zeros in $D_U^+$, (J) is strict and the gap equals the Green sum over the zeros
  (h3 (c): $3.948427$ against $3.948427$ with 600 zeros).
- **Step 4a (244–251).** $y_u=u^{1/q}\sin\gamma+\varepsilon$. The mean-value bound
  $y_u^q\le u\sin^q\gamma+q2^{q-1}u^{1-1/q}$ ($u\ge1$) and the small-$u$ bound $\frac1{2q}\log\frac1u$ are correct. Also
  $\int_1^U\frac{u\,du}{1+u^2}=\frac12\log\frac{1+U^2}2\le\log U$ and $\int_1^\infty\frac{u^{1-1/q}}{1+u^2}<\infty$.
  Correct. h1 §6 finds 0 violations on grids.
- **Step 4b (253–257).**
  - The imaginary part lies in $[U^{1/q}\sin\frac{\pi-\tau}q,\,U^{1/q}+1]$.
  - Concavity gives $\sin\frac{\pi-\tau}q\ge\frac{\pi-\tau}\pi\sin\gamma$, and $(U^{1/q}+1)^q\le2^qU$.
  - $\int_0^\pi\sin\tau\log\frac\pi{\pi-\tau}\,d\tau=1.648\le\pi$.
  - With $a_U\le\frac{8\sin\tau}{3\pi U}$ ($U\ge2$), the arc term is bounded.

  Correct.
- **Step 4c (259–263).** $|G_-|\le C_\delta e^{c+\delta}$ for $\varepsilon\le1$, and $\log^+x\le x^2$. After substituting
  $u=-r^q$, $\frac{r^{q-1}}{1+r^{2q}}\le1$ (max 0.894) and $\|G_+(\cdot+i\varepsilon)\|_2\le\|f\|_2$. Correct. Checked on
  explicit $f$ with $G_+\ne0$ (h3 (b)).
- **Step 5 (265–271).** Fatou applies: $\log^-$ is continuous into $[0,\infty]$, and $u\mapsto-|u|^{1/q}$ preserves null
  sets. The constants are uniform in $\varepsilon$. Correct.
- **Step 6 (273–289).**
  - $k_U(r^q)qr^{q-1}\ge m_R$ uses $k_U\ge\frac1\pi(\frac1{1+u^2}-U^{-2})$ and $U^2=R^{2q}$.
  - The derivative computation showing $m_R$ is non-increasing on $[1,R]$ is correct.
  - The admissibility of $\psi_0$ for Lemma R on $(1,R)$ is correct, including the case $\psi_0(s)=0$.
  - $\int_1^\infty m_R\le1/\pi$.
  - Bernoulli gives $\frac1r(1-\frac1r)^q\frac{r^{2q}}{1+r^{2q}}\ge\frac1r(1-\frac qr-r^{-2q})$, valid for every sign of
    $1-q/r$.
  - The lower bound $\log R-\log r_2-\frac q2-1$ and the term $\frac1{2q}$ are correct.

  Correct. h1 §6 and the constructor's own check give 0 violations.
- **Step 7 (291–292).** Correct.
- **What the proof actually shows (optional strengthening).** Steps 1–5 give (2.3) for every $U$ with $A_6$ independent of
  $U$. Hence (H2) can be replaced by the log-integral condition
  $$\limsup_{R\to\infty}\frac1{\log R}\int_1^R\log^-|\hat f(-r)|\,r^{-q-1}\,dr\;>\;c_p(B)\sin^q\frac\pi q .$$
  (H2) implies this condition by Lemma R.
  - The integral is $+\infty$ already on some $[1,M]$ (e.g. if $\hat f$ vanishes on an interval): then (2.3) is violated
    directly.
  - Otherwise: $m_{\tilde R}(r)\ge\frac q\pi r^{-q-1}(1-r^{-2q}-(r/\tilde R)^{2q})$. Apply this with $\tilde R=R^{1/(1-\eta)}$
    and let $\eta\to0$.

  As a condition on $\hat f$ it is strictly weaker than (H2). A far bump that decays at least as fast as the base costs
  only $O(1)$ in the integral: about 4 for the single bump of h3 (c), and 8.83 in total for the three bumps of h7 (b). In
  those examples the $X$-uniform distributional constant drops to $\pi/9$, resp. $\pi/49$. Example: $\hat f(\xi)=e^{-2\pi\xi^2}+\sum_jj^{-2}e^{-2\pi(\xi+X_j)^2}$ with $X_j=2^{2^j}$.
  - There are $O(\log\log R)$ bumps below $R$, so the slope in the integral stays $2\pi$.
  - At level $s$, all bumps with $j^{-2}>s$ and $X_j$ outside the main superlevel interval count, so no Gaussian
    distribution majorant holds on $\mathbb R_-$.

  For the Gaussian both sides equal $\pi$ (borderline). This is the sector analogue of Dzhrbashyan's log-integral
  condition (§5).

---

## 4. Numerics

All scripts are standalone, take at most 45 s, and write no data files. They live in `code_hostile_A/`.

**Constructor's scripts, rerun from copies in `/tmp/osdu_hostileA_rerun/` (md5 identical to `code_A/`).** The output is
identical to §5 of `constructor_A.md`:
- Lemma 2.3 to $1.6\cdot10^{-12}$;
- the Step 6 integral, e.g. $4.7323\ge3.9898$ at $q=2$, $U=10^8$;
- the Gaussian ray term $-(\log U-\frac12)=7.46\cdot10^{-3},7.50\cdot10^{-7},7.73\cdot10^{-13}$;
- Lemma R minimal slack $25.5$;
- Example 3.3 ratio $0.9753$.

Weaknesses (F5):
- three of the five kernel test functions ($\operatorname{Re}w^3$, $\operatorname{Im}w^2$, $\operatorname{Re}\frac1{w+3i}$)
  vanish at $i$ and are odd under $w\mapsto-\bar w$, so any symmetric kernel passes;
- the Lemma R test only exercises the Hardy–Littlewood inequality with a large margin.

**h1 `h1_kernel_and_constants.py`.**
1. $k_U,a_U$ reproduce asymmetric harmonic functions ($\operatorname{Im}w$, $\operatorname{Re}w^2$,
   $\operatorname{Im}(w-0.37)^3$, $\log|w-(0.4-0.9i)|$, $\operatorname{Re}\frac1{w+0.6+0.2i}$,
   $\operatorname{Re}e^{(0.3+0.8i)w}$) for $U\in\{2,7.5,50,1000\}$, with worst relative error $8.2\cdot10^{-11}$.
2. All kernel bounds hold. The $a_U$ bound is sharp at $U=2$.
3. The $c_p$ identity holds to $5.3\cdot10^{-15}$ and Lemma 2.3 to $4\cdot10^{-16}$.
4. $\max b_2=\pi$ at $p=2$, and $b_2(p)=b_2(p')$.
5. The Remark 2.8 constant matches an independent half-plane derivation.
6. All elementary bounds of Steps 4a–4c and 6 hold (0 violations).
7. For the Gaussian, the arc term is exactly $0$ and the ray term equals the closed form.

**h2 `h2_lemma_R_adversarial.py` (exact step-function arithmetic).**
- A. 3000 random instances, 429 of them with $h=+\infty$ on a cell: 0 violations (minimal slack $-1.1\cdot10^{-16}$,
  rounding).
- B. The equality case holds to $4\cdot10^{-16}$. The shifts $+0.05$ and $+0.2$ give $-0.188$ and $-0.786$; an increasing
  weight gives $-44.3$. The lemma is sharp and its hypotheses are needed.
- C. The sharp rearrangement $h^\sharp$ is admissible; raising it on one step is not.
- D. The Step 6 configuration, minimal versus spread-out exceptional sets: every spread-out configuration gives a larger
  log-integral. Slopes in $\log U$ over $[10^4,10^8]$:

  | $q$, $B'$ | minimal | pointwise | target $B'/\pi$ |
  |---|---|---|---|
  | $2,\ \pi$ | 0.9943 | 1.0000 | 1 |
  | $1.5,\ 2$ | 0.6361 | 0.6366 | 0.6366 |
  | $3,\ 0.7$ | 0.2116 | 0.2228 | 0.2228 |

**h3 `h3_theorem_M_chain.py` ($p=2$; quantities (J), (2.2), ray, arc, negative axis).** Test functions: (a) the Gaussian;
(b) the Gaussian plus $0.5e^{-x}\mathbf 1_{x>0}$; (c) the Gaussian times $(1+0.3e^{-2\pi i6x})$. Values of $\varepsilon$:
$0.01,0.1,1$. Values of $U$: $10$ to $10^4$.
- (a) (J) is an identity (gap $\le5\cdot10^{-14}$), and (2.2) holds, e.g. $8.7102\le9.7100$.
- (b) (J) is strict, (2.2) holds, and Step 4c's bound holds.
- (c) The gap in (J) equals the Green sum over the zeros of $G$ in $D_U^+$ to 6 digits. (2.2) holds.
- Log-integral slopes as $\varepsilon\to0$:
  - Gaussian: $1.0$;
  - case (b): $\to0$, because $\hat f\sim1/|\xi|$ and (H2) fails;
  - far bump at $6$: $0.994$;
  - far bump at $20$: $0.979$.

  The far bump costs only a bounded amount (about 4).

**h4 `h4_morgan_extremal.py` (P005's one-sided Morgan extremal for $p\ne2$).**
- Construction: $F=P(z)P(-\alpha^{1/q}z)$ with $\varphi(\alpha)=\frac\pi q-\frac\pi2$. $\log|P|$ is computed as $N$ factors
  plus the exact Hurwitz-zeta tail. Truncation error $\le1.4\cdot10^{-13}$.
- Parameters:

  | $q$ | $\alpha$ | $\beta$ | growth $c_F$ | decay $B'$ | $B'/c_F$ ($=\sin^q\frac\pi q$) |
  |---|---|---|---|---|---|
  | 1.25 | 0.819101 | 3.180753 | 3.632664 | 1.869600 | 0.514663 |
  | 1.5 | 0.577350 | 3.627599 | 3.898109 | 3.141593 | 0.805927 |
  | 1.75 | 0.418247 | 5.904893 | 6.018423 | 5.756845 | 0.956537 |

  The decay/growth ratio is exactly Theorem M's threshold $\sin^q\gamma$, so the extremal is critical.
- Through the sector map, (J) is an identity: $|\mathrm{diff}|\le1.8\cdot10^{-12}$ ($q=1.25$, 82 zeros on the decay ray
  inside $D_U^+$), $\le8.4\cdot10^{-15}$ ($q=1.5$), $\le1.9\cdot10^{-14}$ ($q=1.75$), for $U\in\{10.3,31.7,101\}$.
- The profile converges to $-\beta\cos(q\theta+\varphi)$ as $R=20,100,400$:
  - growth ray, $q=1.5$: $3.013$, $3.098$, $3.122$ against $\pi$;
  - $\max_\theta\log|F|/(R\sin\theta)^q$, $q=1.5$: $3.750$, $3.847$, $3.874$ against $c_F=3.898$;
  - decay-axis averages, $q=1.5$: $-3.019$, $-3.072$, $-3.105$ against $-\pi$;
  - convergence is slow for $q=1.25$ and fast for $q=1.75$.
- The two $\log U$ slopes over $[10,101]$ (ray, negative axis) approach the common limit $B'/\pi$ from below, slowly:
  - $q=1.25$: $0.425$ and $0.551$, against $0.595$;
  - $q=1.5$: $0.892$ and $0.963$, against $1$;
  - $q=1.75$: $1.763$ and $1.807$, against $1.833$.
- The arc term tends to $\beta\sin\varphi$.

**h5 `h5_example_3_3.py`.**
- $r_0=\sqrt{\log(4/3)/\pi}=0.302609$, independent of $\delta$.
- $X_0(\delta)=r_0+\sqrt{\log(4/\delta)/\pi}$ works ($1.684$, $1.386$, $1.116$ for $\delta=0.01,0.1,0.5$):
  $\min_J|\hat f_X|/(\delta/2)=1.5$.
- $\Psi(t)=2e^{-\pi t^2/9}$ is a distribution majorant for **all** $t\in(0,12]$, including the levels $\ge1$ that the text
  skips, for $X\in\{X_0,5,50,300\}$.
- The effective constant tends to $\pi/9$ when $X\gg t$ ($0.3492$ at $t=64$, $X=300$). For fixed $X$ it tends to $\pi$
  ($X=5$: $2.67$ at $t=64$): the bump is absorbed. So $\pi/9$ is only the $X$-uniform constant.
- Item 4: with $L=1/(7|\Sigma|)=0.024<1/(2r_0)$ and $\lambda=0$, $\sigma\le1/7$. The restriction $L\ge1/(2r_0)$ is needed.

**h6 `h6_ingham.py`.**
- Over 720 random and adversarial $L$-separated frequency sets containing $0$ ($L\in\{1,2.5\}$,
  $L\ell\in\{1.05,1.5,3\}$, up to 200 frequencies), $\min\lambda_{\min}(\text{Gram})/[\frac1L\cot\frac\pi{2L\ell}]=1.39$.
- Homogeneity checked exactly.
- For $L\ell<1$ with equally spaced frequencies, $\lambda_{\min}\to0$ ($L\ell=0.9$: $0.45$, $1.4\cdot10^{-2}$,
  $2\cdot10^{-10}$, $\approx0$).

**h7 `h7_counterexample_attempts.py`.**
- (a) Critical non-centered examples. The Fourier transforms computed by quadrature match the closed forms to
  $2.2\cdot10^{-14}$. For $\gamma(x-y)e^{2\pi iXx}$ with $(y,X)=(0.5,0),(0,1.3),(2,3)$:
  $\sup_{x<0}|f|/\gamma\le1$ and $\sup_{\xi<0}|\hat f|/\gamma\le1$. For $\gamma(x)+\gamma(x-3)e^{4\pi ix}$ both ratios are
  $\le2$. All reach $\sqrt{BB'}=\pi$.
- (b) Spread-out frequency bumps at $12$, $50$, $200$ (amplitude $0.3$).
  - $B'_{\rm eff}(t)=0.131$, $0.0667$ ($\approx\pi/49$), $0.091$, $0.785$, $2.737$ for $t=4,20,80,400,3000$; it tends to
    $\pi$.
  - Log-integral slopes $0.139$, $0.221$, $0.809$, $0.979$, tending to $1$, with a bounded deficit of $8.83$.
  - With $B=\pi$, every admissible $B'$ is $<\pi$, so Theorem M does not apply and there is no contradiction.
- (c) Infinitely many temporarily far bumps: $\hat f=\gamma+\sum_j\gamma(X_j/2)\gamma(\cdot+X_j)$, $X_j=2^j$.
  - At level $e^{-\pi T^2}$ the exceptional set has measure $\le2.236T$, so a Gaussian majorant holds with $B'$ slightly
    below $\pi/5$.
  - Its far end lies in $[1.87T,2.24T]$, with at most one far component per level.
  - Far components escape to $-\infty$ one at a time, yet everything stays within $2.24T$ of $0$. That is $K=1$ localization
    relative to that majorant.
- (d) A fixed far time atom: $f=\gamma(x)+\gamma(x+10)$ has no pointwise bound with $B=\pi$. Its time-side effective
  constant is $0.349$, $0.785$, $2.405$, $2.987$, $3.121$, tending to $\pi$, while $|\hat f|\le2\gamma$. So $\sqrt{BB'}$
  can be any number $<\pi$ despite the far atom.

---

## 5. Novelty

**Searches.** Field-restricted queries on arXiv abstracts and titles, with hit counts:
- "rearrangement" AND "uncertainty principle": 2, irrelevant;
- "Morgan" AND "half-line": 0;
- "one-sided" AND "Hardy" AND "uncertainty": 0;
- "one-sided" AND "Morgan": 0;
- "decrease in distribution": 34, irrelevant;
- "Morgan" AND "uncertainty" AND "Fourier": 3, discrete or metaplectic;
- "Morgan type" AND "uncertainty": 6, Schrödinger and abstract settings;
- ti: Morgan AND theorem: 1, nilpotent groups;
- "one-sided" AND "uncertainty principle": 3, irrelevant;
- "Hardy" AND "uncertainty" AND "half-line": 0;
- "Beurling" AND "one-sided" AND "Fourier": 1, de Branges extremal functions;
- Hedenmalm OR ("Heisenberg uniqueness" AND "one-sided"): 50, uniqueness pairs, not this topic;
- "logarithmic integral" AND "uncertainty principle": 2, Dunkl transform and lecture notes;
- "Morgan" AND "Bargmann": 0;
- author queries (Ulanovskii, Kulikov, Gonçalves–Ramos, Malinnikova, Jaming): no one-sided distributional result;
- Carleman AND formula AND "Fourier transform" AND uniqueness: 0;
- "half-line" AND Morgan AND Fourier: 0.

Web searches were also run for Russian and English sources on integral Morgan-type theorems.

**Sources read.**
1. **Dzhrbashyan, "Uniqueness theorems for Fourier transforms and for infinitely differentiable functions", Izv. Akad. Nauk
   Armyan. SSR Ser. Fiz.-Mat. Nauk 10 (1957), no. 6** (in Russian; scanned text).
   - Theorem 1: $f,\Phi\in L^2$ is a Fourier pair, $f(t)e^{p(t)}\in L^1(\mathbb R)$, and a liminf condition holds that
     combines the Young-dual growth term $\frac1R\int_0^\pi q(R\sin\vartheta)\sin\vartheta\,d\vartheta$ with
     $\int_1^R(\frac1{x^2}-\frac1{R^2})\log|\Phi(x)\Phi(-x)|dx$. Then $f=\Phi=0$.
   - The proof is Carleman's formula in the upper half-plane.
   - **The remark right after the proof** treats the one-sided hypothesis $f(t)e^{p(|t|)}\in L^1(-\infty,0)$,
     $f\in L^1(0,\infty)$, by the same argument.
   - Corollary 4 recovers Morgan's theorem at the level of orders.
   - Together with Lemma R this is exactly Theorem M with the half-plane constant of Remark 2.8: $2\pi$ instead of $\pi$
     at $p=2$.
2. **Havin, "On the uncertainty principle in harmonic analysis" (survey), §2.2.** "Using another complex tool (the Carleman
   formula …) Dzhrbashyan obtained some sufficiency criteria (replacing the pointwise majorization … by integral
   estimates)". The section refers to Havin–Jöricke, *The Uncertainty Principle in Harmonic Analysis*, pp. 128–137, and to
   Nazarov's approach. Havin–Jöricke itself was not accessible here.
3. **Demange, Mém. SMF 119 (2009), Theorem 1.6.5 (and 1.6.7 for $p=2$).** A one-sided Morgan theorem in $S'$, generalizing
   Nazarov's one-sided theorem, with $S'$-weighted conditions on $f$ and on $\hat f$ along one half-line. Its threshold
   $ab>\sin\frac\pi p$ equals $b_2(p)$ in our normalization. Both conditions are pointwise-type, so the result is not
   rearrangement invariant and does not cover (H2).
4. **Bonami–Demange–Jaming, Rev. Mat. Iberoam. 19 (2003)**, via the survey of Fernández-Bertolin–Vega, J. London Math.
   Soc. (2026). Beurling–Hörmander-type double-integral conditions on $(f,\hat f)$; two-sided. Not distributional.
5. **Morgan, J. London Math. Soc. 9 (1934)**, via the same two surveys. Two-sided pointwise. The one-sided form with
   $b_2(p)$ is Nazarov's (P005 §2.3).
6. **Sedletskii, Mat. Zametki 92 (2012), no. 2.** Weighted-integral classes of entire functions decaying on the real axis,
   with different constants on the two half-axes, applied to Morgan-type uniqueness. Weighted $L^p$ conditions, not
   rearrangement invariant.
7. **Malman, arXiv:2310.20188.** One-sided decay of $f$ forces spectral clumping. Related theme, different conclusion.
8. **Hedenmalm, J. Anal. Math. 118 (2012).** Beurling's theorem and "dilationally one-sided support". Not this topic. The
   Hedenmalm–Montes-Rodríguez uniqueness pairs are a different problem.
9. **Neyt, arXiv:2611.26041.** Optimal Beurling–Hörmander thresholds with two-sided weights.
10. **Others.** Kulikov–Oliveira–Ramos (arXiv:2202.11193), Gonçalves–Oliveira e Silva–Ramos (sign uncertainty),
    Fernández-Bertolin–Malinnikova (dynamical Hardy survey, arXiv:2210.03369), Jaming (uncertainty principles for
    orthonormal bases, math/0606396).
    None contains a one-sided distributional Morgan or Hardy theorem.
11. **Not accessible:** Havin–Jöricke pp. 128–137; Levin, *Lectures on Entire Functions*, Lectures 24–25 (Carleman and
    Nevanlinna formulas); Nazarov's later surveys. No Nazarov–Sodin or Ulanovskii paper on this question was found.

**Labels.**

| Result | Label | Comment |
|---|---|---|
| Theorem M (sharp $b_2(p)$, one side in distribution, other side pointwise or $L^1$-tail) | **NEW AS FAR AS WE CAN TELL** | Classical tools: the sector Carleman–Nevanlinna formula plus the bathtub principle. The sharp constant needs the sector, which is the only genuinely new step relative to Dzhrbashyan. Check Havin–Jöricke pp. 128–137 and Levin Lect. 24–25 before publication. |
| Theorem M with the half-plane constant (Rem. 2.8) | **KNOWN IN SUBSTANCE** | Dzhrbashyan 1957, Thm 1 and the one-sided remark after its proof, plus Lemma R. |
| Lemma R | **KNOWN** | Bathtub principle / Hardy–Littlewood rearrangement inequality. |
| Prop. 1.1 | **KNOWN** | (ii) is the sharpness of the one-sided Morgan theorem (P005 §2.3); (i) and (iii) are elementary. |
| Props. 1.2, 1.3 | **KNOWN IN SUBSTANCE** | Log-integrability of $H^2$ boundary values; outer functions. |
| Prop. 1.4 | **KNOWN IN SUBSTANCE** | Elementary. |
| Lemmas 2.2, 2.3 | **KNOWN** | Elementary; Lemma 2.3 identifies Morgan's constant. |
| Cor. 2.4–2.6 | **NEW AS FAR AS WE CAN TELL** | Immediate corollaries of Theorem M. |
| Prop. 3.1, Rem. 3.2 | **KNOWN IN SUBSTANCE** | Quantitative bookkeeping of the construction in P005 §2.5 (Lemma 2.6). |
| Ex. 3.3, Props. 4.1–4.2, Rem. 4.3 | **NEW AS FAR AS WE CAN TELL** | Elementary. Rem. 4.3 applies Ingham 1936, which is known. |
| Rem. 4.4 | (heuristic, no label) | Partly false (F4). |

**Genuine progress on N130?** Partial. Theorem M is a sharp mixed (position plus distribution) one-sided Morgan theorem.
Together with Cor. 2.6 and Prop. 4.1 it settles the one-side-localized doubly distributional cases. The doubly
distributional core (a), (b), (c) is untouched.

---

## 6. Fixes (exact)

**F1 (moderate). Proposition 4.2 (497–506).**
- Replace the third bullet ("But $\hat f=\hat{\tilde f}+\hat f_2=\hat f_2$ has distribution majorant …") by:
  "By the hypothesis of (b), $\hat f$ itself has the distribution majorant $C_0e^{-B't^{p'}}$ on $\mathbb R_-$. Lemma R with
  $w=1/(1+\xi^2)$ on $(0,\infty)$ and $\psi(s)=\max\{0,B's^{p'}-\log C_0\}\mathbf 1_{s\ge t_0}$, as in Proposition 1.3(i),
  gives $\int_{\mathbb R_-}\log^-|\hat f|\frac{d\xi}{1+\xi^2}\ge\int_{t_0}^\infty\frac{\psi(s)}{1+s^2}ds=\infty$, since
  $p'>1$."
- In (LOC′) (490–493) insert "with $f_1,f_2\in L^2(\mathbb R)$ supported in $(-\infty,0]$". This is needed for "$f=f_2$ is
  supported in $(-\infty,0]$", and it is **essential**, not cosmetic.
  - Without it, the split $f_1=-f\chi_{(0,\infty)}$, $f_2=f$ satisfies (LOC′) for every $f$: (i) holds because $f_1=0$ on
    $\mathbb R_-$, and (ii) holds because $\hat f-\hat f_2=0$.
  - Prop. 4.2 as literally stated would therefore assert the open statement (b).
  - With the support hypothesis and the corrected third bullet, the proof is complete.

**F2 (minor). Example 3.3 (428–445).**
- Replace "$r_\delta>0$ with $\gamma(r_\delta)=\frac34$" by "$r_0:=\sqrt{\log(4/3)/\pi}\approx0.3026$, so
  $\gamma(r_0)=\frac34$". Define $X_0(\delta):=r_0+\sqrt{\log(4/\delta)/\pi}$.
- In the frequency bullet add: "This covers the levels $\Psi(t)<1$, i.e. $t>t_1:=(9\log2/\pi)^{1/2}\approx1.41$, which is
  all a distribution majorant needs. In fact the bound holds for all $t>0$ (`code_hostile_A/h5`)."
- Replace "Useful parameters therefore require $\lambda>X-r_\delta$" by: "For $L\ge1/(2r_0)$, useful parameters therefore
  require $\lambda>X-r_0$. Smaller $L$ escape this (e.g. $L=1/(7|\Sigma|)$, $\lambda=0$ give $\sigma\le\frac17$), but they
  are useless on the time side once the time exceptional set contains $(-2L,0)$, since then $e=I$."
- Ledger #10: append "(for $L\ge1/(2r_0)$)".

**F3 (minor). Remark 4.3 (512–520).**
- Replace "$\int_J|q|^2\ge c(L|J|)\,(1+\sum|c_j|^2)\ge c(L|J|)>0$" by "$\int_J|q|^2\ge\frac1L\cot\frac{\pi}{2L|J|}\,
  (1+\sum|c_j|^2)\ge|J|\,\tilde c(L|J|)$, $\tilde c(u):=\frac{\cot(\pi/(2u))}u>0$ for $u>1$ (Ingham's inequality with the
  weight $\cos(\pi(\xi-\xi_J)/|J|)$, $\xi_J$ the center of $J$)".
- Replace "incompatible with $|q|\le\rho$ on $J$ for small $\rho$" by "incompatible with $|q|\le\rho$ on $J$ once
  $\rho^2<\tilde c(L|J|)$".
- Mark the two bullets on gaps $g<L$ (517–520) [heuristic]. The bound $|e|\lesssim Lb|E_L|$ is an upper bound, and Ingham
  forces $g\lesssim1/b$ only if $\Sigma$ contains intervals of length $\asymp b$.

**F4 (moderate). Remark 4.4 (524–541), ledger #14, §0 item 4.**
- Replace "Consequences of the count" by:
  "Consequences of the count, **uniformly in the positions of far atoms** (atoms whose distance to the origin exceeds their
  width at the levels considered), for atoms centered on the near side ($y_k<0$ in time, $X_k<0$ in frequency):
  - one far atom forces $\sqrt{BB'}\le\pi/2$;
  - $N$ far time atoms force $\sqrt{BB'}\le\pi/(2N)$.

  For a fixed configuration the count fails at deep levels. A far atom of width $\le1$ is eventually absorbed: e.g.
  $f=\gamma(x)+\gamma(x+10)$ satisfies the hypotheses with every $\sqrt{BB'}<\pi$. Atoms centered on the far side cost
  nothing: $\gamma(x-y)e^{2\pi iXx}$ with $y,X\ge0$, and finite sums of such atoms (e.g. $\gamma(x)+\gamma(x-3)e^{4\pi ix}$),
  reach $\sqrt{BB'}=\pi$. All these examples have exceptional sets in $[-t,0]$, i.e. they are consistent with (LOC) with
  $K=1$."
- Ledger #14: "Atom count (uniform in positions): far atoms on the near side need $\sqrt{BB'}\le\pi/2$; all known critical
  examples are $1$-localized; suggests (LOC) with $K=1$ — [heuristic]".

**F5 (minor), collected.**
- Rename the localization exponent in Cor. 2.6 (e.g. $\theta$) and the Gaussian in Ex. 3.3 (e.g. $g$), to avoid clashes
  with $\gamma=\pi/q$.
- Rem. 2.7: "the arc contributes exactly $0$ for every $U$ (odd symmetry); the ray and the negative axis contribute
  $\pm(\log U-\frac12)+O(U^{-2})$".
- Lemma 2.2(ii): "for all $r\ge r_0$" suffices.
- Prop. 1.3(i): add "For arbitrary measurable $\psi\ge0$ apply this to $\hat\psi(t):=\sup_{s\le t}\psi(s)$. Since
  $(\hat f\chi_{\mathbb R_-})^*$ is non-increasing, $(\hat f\chi_{\mathbb R_-})^*(t)\le\inf_{s\le t}e^{-\psi(s)}=e^{-\hat\psi(t)}$,
  and $\hat\psi\ge\psi$." This matches `NOTE.md` ledger #3 ("necessity proved" without monotonicity).
- Prop. 1.1(ii): add the P005 caveat (row 2b).
- §5: replace the symmetric kernel test functions by asymmetric ones, e.g. $\operatorname{Im}w$, $\operatorname{Re}w^2$,
  $\operatorname{Im}(w-a)^3$ for real $a$, $\log|w-w_1|$ with $\operatorname{Re}w_1\ne0$. Strengthen the Lemma R test with
  equality and near-equality cases (cf. `code_hostile_A/h1`, `h2`).

**F6 (moderate, novelty). Remarks 2.8 and 2.9 (332–349).** Replace the last bullet of Rem. 2.9 by:
"Integral (Carleman-formula) versions of Morgan's theorem go back to Dzhrbashyan, Izv. Akad. Nauk Armyan. SSR Ser.
Fiz.-Mat. Nauk 10 (1957), no. 6, Theorem 1 and the remark after its proof, which treats the one-sided hypothesis
$f(t)e^{p(|t|)}\in L^1(-\infty,0)$, $f\in L^1(0,\infty)$. See Havin's survey, §2.2, and Havin–Jöricke, pp. 128–137.
Combined with Lemma R, Dzhrbashyan's half-plane theorem already gives Theorem M with the constant of Remark 2.8. The new
point is the sharp constant $b_2(p)$, obtained in the sector of opening $\pi/p'$ (Carleman–Nevanlinna formula for an
angle)."
Also add to Rem. 2.8: "(this is Dzhrbashyan's threshold)".

**F7 (moderate). Example 3.3, closing paragraph (446–452), and (O1) (406–411).**
- Keep the first two sentences: "Thus $\lambda$ cannot be bounded … (for $L\ge1/(2r_0)$)" and "covered by Theorem M with
  the roles exchanged".
- Replace the rest by: "[heuristic] For a single $f$, escaping far components of $\Sigma_b$ force $\lambda_k\to\infty$,
  but this is compatible with (LOC). For example, $\hat f=g+\sum_jg(X_j/2)\,g(\cdot+X_j)$ with $X_j=2^j$ and
  $g(x)=e^{-\pi x^2}$ has a Gaussian distribution majorant on $\mathbb R_-$ (constant slightly below $\pi/5$) and infinitely
  many far components escaping to
  $-\infty$ one at a time, yet all exceptional sets lie in $[-2.24T,0]$ at level $e^{-\pi T^2}$ (`code_hostile_A/h7`, part
  (c)). So (O1) obstructs the route of Proposition 3.1, not the localization lemma. Gaussian-type majorants do not limit
  the number of far bumps, only how many are far at a given level."

---

## 7. For the coordinator

1. **Novelty wording.** Present Theorem M as a modest new result: the sharp constant via the sector. State explicitly that
   the non-sharp version is known in substance (Dzhrbashyan 1957 plus Lemma R), as in F6. Before publication, someone
   should check Havin–Jöricke pp. 128–137 and Levin's *Lectures on Entire Functions*, Lectures 24–25, neither of which was
   accessible here, for a sector version with integral conditions.
2. **Optional strengthening.** Decide whether to state Theorem M in the log-integral form of §3, "what the proof actually
   shows". The log-integral condition is strictly weaker than (H2), so the theorem becomes strictly stronger at no extra
   cost. It is the natural sector analogue of Dzhrbashyan's condition.
3. **Fixes.** Approve F1 (Prop. 4.2), F4 (Rem. 4.4 and ledger #14) and F7 (closing paragraph of Ex. 3.3) before any write-up.
   None of them affects Theorem M, Cor. 2.4–2.6 or Prop. 4.1.
4. **Status of N130.** Theorem M is progress on the mixed problem and on the one-side-localized cases. The open core
   (LOC) and (a), (b), (c) is unchanged. h7 suggests that (LOC) with $K=1$ is consistent with every critical or
   near-critical example tried (Demange-type atoms, absorbed far atoms, geometric escaping bumps). This is evidence, not
   proof.

---

## 8. Post-script: the updated `AUDIT.md`

`AUDIT.md` changed during the audit (md5 table). I read the new version only after §§1–7 were written. It records the
coordinator's summary of the blind reconstruction. The blind files themselves were not read.

- **Agreement.**
  - That summary says the (LOC′) statement needs $f_1,f_2$ to vanish on $(0,\infty)$. My F1 required the same support
    hypothesis. Its remark that, without it, the trivial split $f_1=-f\chi_{(0,\infty)}$, $f_2=f$ makes (LOC′) hold for every
    $f$ is immediate, and I checked it. It is now stated in F1.
  - Its form of the Ingham constant, $\frac1L\cot\frac\pi{2L|J|}=|J|\times$(a function of $L|J|$), coincides with my F3.
    It treats the "constant depending only on $L|J|$" wording as false as written. I classify it as minor, because the
    obstruction claimed in Remark 4.3 holds with the correct constant. Both readings agree on the fix.
  - Its account of Theorem M (sharp constant, rearrangement giving the same leading term, spreading far out only helping,
    Gaussian equality to about $10^{-14}$) agrees with §3 and with h1–h4.
- **No finding of this report was changed by reading it**, except that F1 now states explicitly why the support
  hypothesis is essential.
