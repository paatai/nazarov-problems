Curated by Paata Ivanisvili

# Hostile audit A — `targets/whitenoise-longrange/constructor_A.md` (N225, Q2: long-range white-noise fields)

Auditor: hostile auditor A (protocol `targets/ROLES.md`). Audited version: `constructor_A.md`, md5 8a5aef2d20a35390383da235c3fb82de,
954 lines, no code (commit 2a1b9b69; md5 re-checked at 08:15 PT, unchanged). Base: [WN] = `targets/whitenoise-variance-lower/constructor_A.md`,
version 2 (md5 0f985615a36696a93ce033090cf1ae96, 655 lines). My code: `targets/whitenoise-longrange/code_audit_A/checks.py`.
Line numbers "T123" refer to the target file, "WN123" to [WN].

---

## 1. Overall verdict: **VALID WITH FIXES**

**Mathematics: valid.** I checked every [proved] claim line by line: Lemma 2.1, (3.1), Lemma 3.1(a)–(g), the audit §4 (A1–A22,
including the hidden use A14), Lemmas 4.1′, 4.2′, 8.1′, Proposition 5.1 with terms (I)–(V), Theorem LR, Corollary LR, Lemma 6.1,
Examples 1–4, Lemma 9.1 and Theorem LR$_P$, and the ball version (Lemmas 8.1, 8.2(a), 8.2(b), 8.3–8.6, Theorem Ball). I found no gap that
breaks a proof. My own list of the places where [WN] uses $q\in L^1$, $\beta>d$, continuity of $\hat q$ or decay of $q$ (§4 below) matches
A1–A22; the one use that §4 does not itemize needs no decay at all. A14 is a genuine hidden use and the repair is correct. Example 5 is
correctly tagged conditional and is omitted from the sheet text. Numerical checks with negative controls all pass (§7).

**Literature: one substantive error (d = 2) and one wording problem (d ≥ 3).**

- $d\ge3$: **NEW AS FAR AS WE CAN TELL — confirmed** (independent arXiv API queries, citation lists, papers read). But the sheet sentence
  "We found no lower bound of any polynomial order …" is contradicted on its face by a survey sentence of McAuley 2026 [McA26, §1.1],
  which states $c_1R^{2d-\alpha}\le\operatorname{Var}$ in general dimension (citing the planar BMM22). The constructor quotes this in §7
  but the sheet text does not deal with it (fix F2).
- $d=2$: **the novelty claims are partly wrong.** The target says the level condition of BMM22 is verified in print "only through BMM20"
  and only via Assumption 2.13, and concludes that the Cauchy fields are new "at every level" (T561–T564, T580–T589, ledger row "Lit"
  T57, sheet bullet T914–T919). A second published route exists: the proof of **[BMM18, Corollary 1.19]** (Beliaev–McAuley–Muirhead,
  *On the number of excursion sets of planar Gaussian fields*, PTRF 2020, arXiv:1807.10209) gives, for **every** isotropic planar field
  with the non-degeneracy of its Conditions 1.1, a negative upper right Dini derivative of $c_{\rm ES}$ and $c_{\rm LS}$ at every level
  $\ell>\sqrt2/\chi$. With BMM22 Theorem 2.7, case (2) (spectral singularity, no four-arm decay needed), this gives
  $\operatorname{Var}N_\star\ge cR^2g(1/R)$ — of order $R^{6-2\beta}$ for Example 1 with $d=2$, $1<\beta<2$, and $R^{4-a}$ for the
  planar Cauchy fields — for excursion sets at $\ell>\sqrt2/\chi$ and level sets at $|\ell|>\sqrt2/\chi$ (levels in units of the standard
  deviation). So in the plane these levels are known with a better rate, and the Cauchy fields are **not** new at every level (fix F1).

**Sheet text (§11 of the target):** acceptable after fixes F1–F5 (novelty bullets for $d\ge3$ and $d=2$, the item number and placement,
the audit-record line, two bibliography entries, and the "What remains" bullet). The LaTeX I would accept is in §10.

---

## 2. Reading record

- **Protocol and context:** `targets/ROLES.md` (whole); `targets/whitenoise-longrange/AUDIT.md` (constructor entry).
  `targets/NINTH_PASS_CANDIDATES.md`: not opened (allowed only for §1 and §5; not needed).
- **Target:** `constructor_A.md`, all 954 lines, read in full at the start (07:40 PT) and again section by section for this report
  (§§1–3, 4, 5, 6, 7, 8, 9, 10, 11 re-read 08:10–08:20 PT).
- **Base [WN]:** `targets/whitenoise-variance-lower/constructor_A.md` v2: §§1–4 (WN44–WN200), §8 (WN384–WN407), §9 (WN409–WN507), §10
  (WN509–WN516) line by line; §§5–7 (WN202–WN383) searched for every occurrence of $q$, $\hat q$, $\beta$, $\tau$, $\|\cdot\|_1$ (the only hits are
  the unrelated notation $\beta(\bar f)=b_0(X\cap\bar f)$ in Lemma 5.2).
- **Sheet:** `problems/N225-large-components-and-component-count-variance-fo/problem.tex` (whole, 320 lines). Also
  `problems/N094-variance-of-the-total-number-of-nodal-components/problem.tex` lines 80–142, 290–300, 360 (this project's item (4) there
  and its bibliography entry for McA26).
- **Forbidden files:** not opened. `targets/whitenoise-longrange/blind_reconstruction_A.md`, `blind_statements_A.md` and `code_blind_A/`
  exist in the folder; I did not read them. `targets/TENTH_PASS_CANDIDATES.md`: not opened.
- **Third-party sources** (copies in `/tmp/audit_lr/` only, from `arxiv.org/src`):
  - BMM18, arXiv:1807.10209 (latest version; theorem numbers below are those of this version): Conditions 1.1, Theorem 1.9, the
    display defining $\lambda,\eta^2$ just before Proposition 1.15, Corollary 1.19 and its proof.
  - BMM20, arXiv:1905.09759: Propositions on monotonicity for the RPW, Bargmann–Fock and isotropic fields (the isotropic one needs the
    paper's arm-decay and monotonicity assumptions), and the definition of $\chi$.
  - BMM22, arXiv:1908.10708 v2: §2 in full (Assumptions 2.1, 2.5, 2.6, 2.13; Theorems 2.2, 2.3, 2.7; Remarks 2.8–2.11; Corollaries
    2.12, 2.14 with proofs), the Dini-derivative definitions at the start of §3.
  - BMM24, arXiv:2205.09085: Assumption 1.1, Theorems 1.2–1.3 and the remark on $\int q>0$.
  - BMM25, arXiv:2303.07823: Assumption 1, Theorems 3 and 4, Corollaries 1–2 and the proof of Corollary 2, §1.2.1 ("Known and conjectured
    results"), Lemmas 2 and 12 and the definitions of strata and non-degeneracy, Remark "General lower bounds".
  - MM25, arXiv:2501.14707: Theorem (t:var2), Proposition "Extensivity of the variance" and its proof up to the martingale bound, the
    decomposition (e:iiddecomp).
  - McA26, arXiv:2601.04002 v2: §1.1 "Related literature" and its bibliography keys bmm22, bmm24b.
  - arXiv:2512.17076 and arXiv:2606.07842: searched for component counts (the first concerns uniform random spherical harmonics, the
    second local observables of Berry's random waves; neither has a variance lower bound for component counts of long-range fields on
    $\mathbb R^d$).
- **Searches (21 December 2026):**
  - arXiv API (`https://export.arxiv.org/api/query`), 37 queries, newest first, 454 distinct papers returned, screened by title and, where
    relevant, abstract. Queries: abstract keyword combinations of "connected components", "component count", "number of components",
    "excursion set components", "level set components", "nodal domains", "Betti numbers", "number of clusters" with variance /
    fluctuations / lower bound / long-range / "long-range dependence" / "regularly varying" / "strongly correlated" / Cauchy / white
    noise / Kostlan / spherical harmonics / random waves; title "nodal domains"; authors Beliaev, McAuley, Muirhead, Severo, Rivera,
    Lachièze-Rey, Gass, Stecconi, Sodin (with `cat:math.PR` where useful).
  - Citation lists: Semantic Scholar API, works citing BMM22 (17), BMM24 (12), BMM25 (3), MM25 (7), McA26 (2); OpenAlex, works citing
    BMM24 (18; the OpenAlex requests for BMM22 and MM25 failed with a daily-budget error, covered by the other index).
  - DOI metadata lookups for BMM18, BMM20, BMM22 (for the bibliography entries in §10).
  - Result: no lower bound of any polynomial order for the variance of the component count of a stationary Gaussian field on
    $\mathbb R^d$, $d\ge3$, with non-integrable covariance, other than the survey sentence of McA26 §1.1 discussed in §8. For $d=2$, the
    route BMM18 Cor. 1.19 + BMM22 Thm 2.7(2) described in §8.

---

## 3. Verdicts for every ledger claim

| # | Claim (target) | Tag | Verdict | Notes (what I checked; failing step if any) |
|---|---|---|---|---|
| L2.1 | consistency of $\hat q(\omega):=c_\omega\widehat{\tilde q}(\omega)$ | proved | **VALID** | Signs: $\partial_j\hat\phi=\widehat{(-i\xi_j)\phi}$, $(-i\omega\cdot\xi)^{2k}=(-1)^k(\omega\cdot\xi)^{2k}$, distributional sign $(-1)^{2k}=1$; Parseval for $q\in L^2$; local integrability of both sides; $(\omega\cdot\omega)^{-2k}=\lvert\omega\rvert^{-4k}$. |
| (3.1) | $c_\omega D_\omega^{2k}\cos(\omega\cdot(\cdot-c))=\cos(\omega\cdot(\cdot-c))$ | — | **VALID** | $D_\omega\cos(\omega\cdot z)=-\lvert\omega\rvert^2\sin$, $D_\omega^2\cos=-\lvert\omega\rvert^4\cos$, so $D_\omega^{2k}\cos=(-1)^k\lvert\omega\rvert^{4k}\cos$. |
| L3.1 | derivative-bump lemma (a)–(g) | proved | **VALID** (wording R1) | (a) Leibniz; $b_c=\cos$ on $Q_{\rm in}$ because every derivative of $\vartheta_c$ vanishes there. (b) $\int_{Q_{\rm in}}\cos^2=\frac{L'^d}2+\frac12\prod_i\frac{\sin\omega_iL'}{\omega_i}$, product $\le L'^{d-1}\sqrt d/\lvert\omega\rvert$; constants re-derived. (c) see §5.2. (d) $e=h_c-\cos$ vanishes on $Q_{\rm in}$ (indeed $\lvert e\rvert\le1$). (e), (f) as in [WN] with $\tau'$; $\mathcal J'=o(L)$ by Cesàro. (g) R1: the closed support of $\varphi$ may touch $\partial Q$; what holds and suffices is that $\varphi$ vanishes off the open cube. |
| L4.1′ | regularity, non-degeneracy under (H′) | (in §4) | **VALID** | (a) $2\beta>d$; Plancherel. (b) [WN] proof uses only $\partial^\alpha q\in L^2$ (WN158–WN164). (c) $\langle q,\partial_aq\rangle$ real and purely imaginary by Plancherel, hence $0$; $\operatorname{Var}(e\cdot\nabla F(0))>0$ because $\{\hat q\ne0\}$ has positive measure; compactness of the sphere. |
| L4.2′ | decomposition $F=F^{(j)}+\xi_j\psi_j$ | (in §4) | **VALID** | $\nabla\psi_j=a_Lc_\omega(\nabla\tilde q)*h_j$ from L3.1(c); $\lvert V\rvert\le a_L\lvert c_\omega\rvert(\Vert\tilde q\Vert_1+\Vert\nabla\tilde q\Vert_1)\to0$. |
| §4 | every use of $q\in L^1$ / $\beta>d$ listed and repaired | proved | **VALID** | Complete: see my independent list in §4 below. |
| §4, A14 | hidden decay use in term (V) | proved | **VALID** | Confirmed in [WN]: WN490 "$\lvert\psi(x)\rvert\le a_L\int_Q\lvert q(x-y)\rvert dy\le a_LAL^d(1+R/2)^{-\beta}$" and WN496 "(possible as $\beta>d-1$)". With $q$ itself and $\beta\le d-1$ the bound $L^dR^{d-1-\beta}$ does not tend to $0$ (an $L^2$ bound gives $L^{d/2}R^{d-1-\beta}$, no better). Repair checked in §5.3. |
| L8.1′ | gain lemma for $q\in L^2$ | proved | **VALID** | See §5.4. |
| Prop 5.1 | key estimate, terms (I)–(V) | proved | **VALID** | (I): $(\mu-\ell)^2+\lvert P\nabla\mu\rvert^2\ge\kappa_\omega^2M^2$ in both cases; (II): volume $\le d(2w+2w'+4)(L+2w'+2)^{d-1}$; (III): $g=F$ on $\partial B$; (IV): Lemma 3.1(f); (V): §5.3. Conclusion $1-\frac{c_*}2L^d\le-1$. |
| **Thm LR** | $\operatorname{Var}N_\star(\Lambda_R;F)\ge cR^d$ | proved | **VALID** | §5.4 of the target: $F=Y+\sum\xi_j\psi_j$, $Y$ independent of $(\xi_j)$; Lemmas 4.3, 4.4; $\#J_R\ge(R/(2L))^d$. Remark (1) slightly understates what is used (R2), harmless. |
| L6.1 | symbol lemma | proved (standard) | **VALID** | Littlewood–Paley: $\lvert I_m\rvert\le C_N2^{m(\nu-\lvert\alpha\rvert-d)}\min\{1,(2^m/\lvert x\rvert)^{2N}\}$, split at $2^{m_0}\le\lvert x\rvert$; uniform convergence of $\sum I_m$. |
| **Cor LR** | decay of $q$ with derivatives $\Rightarrow$ (D) on a non-empty open set | proved | **VALID** | (iii): the $g_j$ agree on overlaps (continuous and a.e. equal); (iv): $\widehat{\tilde q_\omega}=(-1)^k(\omega\cdot\xi)^{2k}g$ everywhere off $0$. |
| Ex 1 | $q=\langle x\rangle^{-\beta}$ | proved | **VALID** | $\partial^\alpha\langle x\rangle^{-\beta}=P_\alpha\langle x\rangle^{-\beta-2\lvert\alpha\rvert}$; subordination formula for $\hat q=G>0$. "$K\asymp\lvert x\rvert^{d-2\beta}$" (Remark (2), sheet): only the lower bound is proved in the file, the upper bound is standard (R5). Numerics: $\chi<1$ for $d=2$ (§7). |
| Ex 2 | Cauchy, decay $(d+a)/2$, two-sided bound | proved (upper bound cited) | **VALID** | §5.6; numerics confirm the exponents $(d+a)/2$ and $(d+a)/2+1$ for $d=3$, $a\in\{1,2\}$, with negative controls. BMM25 Cor. 2(1) applies (quoted in §6). |
| Ex 3 | $q=\cos(\eta\cdot x)\langle x\rangle^{-\beta}$, $\omega\perp\eta$ | proved | **VALID** | $(\omega\cdot\nabla)\cos(\eta\cdot x)=0$; $\hat q=\frac12(G(\cdot-\eta)+G(\cdot+\eta))$ is continuous on $\{\omega\cdot\xi\ne0\}\not\ni\pm\eta$; $\hat K$ unbounded near $\pm\eta$. |
| L9.1 / Thm LR$_P$ | general $P(\partial)$, $P(i\omega)\ne0$ | proved | **VALID** | $P(-\partial)\hat\phi=\widehat{P(i\cdot)\phi}$; $P(\partial)\operatorname{Re}[e^{i\omega\cdot y}/P(i\omega)]=\cos(\omega\cdot y)$ for real $P$; the case $\omega=0$ of term (I) with $\varepsilon_0=\frac18$, $\kappa_0=\frac34$ checked ($\lvert\mu-\ell\rvert\ge\frac78M_t-\frac{M_t}8$). |
| Ex 4 | several modulations | proved | **VALID** | $L_{\eta,\eta'}$ maps $S^{-s}\to S^{-s}$, and $\to S^{-s-1}$ if $\lvert\eta'\rvert=\lvert\eta\rvert$; failure of (D) via the almost-periodic $T$. Numerics: $\sup\lvert P(\partial)q\rvert\approx R^{-2.49}$ (predicted $R^{-2.5}$), negative control $(\omega\cdot\nabla)^2q\approx R^{-1.50}$ (§7). |
| Ex 5 | singularity on a sphere | conditional | **correctly CONDITIONAL** | Not used, not in the sheet text. |
| L8.1 | Morse continuity on the ball | proved | **VALID** | Step 1 compactness; $V_t\perp x$ on the band $R-\rho\le\lvert x\rvert<R+\rho$, so the spheres there are invariant and $D_R^\circ$, $S_R$ are preserved; (8.1) gives $G'=T(1-\zeta)$, which vanishes where $\lvert G\rvert\le\eta$. |
| L8.2(a) | one-point jump at a sphere point | proved | **VALID** | Cylinder in the direction $\nabla g(x_0)\parallel x_0$; one crossing per fibre; the Claim's local-connectedness argument is correct (no level-$\ell$ critical point of $g$ in $D_R^\circ$). |
| L8.2(b) | one-point jump at an interior point | proved | **VALID** | Step 1 (unique critical point $y_\theta$ of $v_\theta$ near $x_0$, value $\ell\pm\delta h(x_0)+O(\delta^2)$; $h=0$ near $S_R$); Step 2 bound $\lvert\nabla g_s-Hy\rvert\le\frac38\lambda_H\lvert y\rvert$ re-derived; Step 3 normal form $\kappa^2(\lvert z''\rvert^2-\lvert z'\rvert^2)$; Step 4 cases $p=0,d$ and $1\le p\le d-1$ (ES, LS), including $d-p=1$ and $p=1$; Step 5 local connectedness; Step 6 gluing graph, $\lvert n_+-n_-\rvert\le1$. |
| L8.3–8.6 | multi-point jump, accounting, genericity, Kac–Rice on the ball | proved | **VALID** | Chart bounds $\sigma_{\min}(D\phi)\ge1$, $\lvert D^2\phi\rvert\le C_d/R$; at a zero, $\det DY=k_*\det\nabla_y^2(\gamma_s\circ\phi)$. |
| **Ball** | $\operatorname{Var}N_\star(D_R;F)\ge cR^d$ | proved | **VALID** | $J_R:=\{j:Q_j\subset B(0,R/2)\}$; (V) on $S_R$: $L^dR^{d-1-\beta'}\to0$ (for [WN]'s class $L^dR^{d-1-\beta}$, $\beta>d$). |
| Lit, $d\ge3$ | NEW AS FAR AS WE CAN TELL | — | **CONFIRMED**, wording fix F2 | §8. |
| Lit, $d=2$ | "KNOWN … wherever verified (we found no long-range field of our class where they are)"; Cauchy new "at every level" | — | **INCORRECT as stated** (F1) | Failing step: T580–T582 "the only verification route is Assumption 2.13" and T587–T589 "No level is verified in print". BMM18 Cor. 1.19 (proof) verifies the Dini condition for every isotropic field at $\ell>\sqrt2/\chi$. |
| Method | derivative bump; only $L^2$ elsewhere; A14 | — | **CONFIRMED** | Not found elsewhere. |
| §7 item 2 | "Corollary 2.14 … levels $(\sqrt2/\chi,\infty)$" | — | **imprecise** (F3) | BMM22 Cor. 2.14 is stated with $2/\chi$; $\sqrt2/\chi$ is in the paragraph before Assumption 2.13 and in the proof. |
| §11 | proposed sheet text | — | **NEEDS FIXES** F1, F2, F4, F5 | Mathematical content of the quote block and of "Proof in brief" is correct. |

---

## 4. My own list of [WN]'s uses of integrability (and of $\beta>d$, continuity of $\hat q$, decay of $q$), compared with §4

Built from [WN] directly (search for $\|\cdot\|_1$, $L^1$, $\beta$, $\tau$, $\mathcal J$, $A$, $\hat q$, then a line-by-line reading of §§4, 8, 9).

| # | [WN] place | What is used | Kind | Target item | Verdict |
|---|---|---|---|---|---|
| U1 | WN66–67, Remark (1) | "$\beta>d$ is exactly integrability of $q$; it is used to have $\hat q$ continuous (to choose $\omega$) and to make the bump's tail cost $o(L^d)$" | summary | A4, A11 | consistent |
| U2 | WN110–111 | $\tau(r)=\int_{\lvert z\rvert\ge r}(1+\lvert z\rvert)^{-\beta}$, $\tau(0)<\infty$ | $\beta>d$ | A9–A13, A16 | replaced by $\tau'$ |
| U3 | WN112 | $\hat q(\omega):=\int q(z)e^{-i\omega\cdot z}dz$ | $L^1$ | A4, Lemma 2.1 | redefined |
| U4 | WN150, WN157 | $\partial^\alpha q\in L^1\cap L^2$; $\hat q$ continuous by dominated convergence | $L^1$, continuity | A1 | not needed |
| U5 | WN158–WN164 | $x\mapsto\partial^\alpha q(x-\cdot)\in L^2$ Lipschitz | $L^2$ only | A2 | holds |
| U6 | WN166–WN168 | $\langle q,\partial_aq\rangle=\frac12\int\partial_a(q^2)=0$; "$\lvert\hat q\rvert^2>0$ on a non-empty open set" | continuity | A3 | positive-measure set suffices |
| U7 | WN172 | choice of $\omega$ with $\hat q(\omega)\ne0$; "$\omega=0$ is allowed iff $\int q\ne0$" | continuity, $L^1$ | A4 | from (D) |
| U8 | WN177–WN178, WN182 | $\lvert\partial^\alpha\psi_j\rvert\le a_L\Vert\partial^\alpha q\Vert_1$; differentiation under the integral "dominated by $A(1+\lvert\cdot\rvert)^{-\beta}*\lvert\varphi_j\rvert$" | $L^1$, decay | A5 | via $\tilde q$; $\psi\in C^\infty$ since $\varphi\in C_c^\infty$ |
| U9 | WN179, WN186 | $a_L^2(\Vert q\Vert_1+\Vert\nabla q\Vert_1)^2\le\lambda_0/2$ | $L^1$ | A6 | via $\tilde q$ |
| U10 | WN386–WN393 | hypothesis $q\in L^1\cap L^2$; "the continuous function $y\mapsto\int q(x-y)d\nu(x)$"; Fourier transform pointwise; "non-empty open set $\{\hat q(-\eta)\ne0\}$" | $L^1$, continuity | A8 | Lemma 8.1′ |
| U11 | WN413, WN420–WN421 | $\int q(x-y)\cos(\omega\cdot(y-c))dy=\operatorname{Re}[e^{i\omega\cdot(x-c)}\hat q(\omega)]$ (absolute convergence); error $\le C_dAa_L\tau(r(x))$ | $L^1$, $\beta>d$ | A9 | Lemma 3.1(d) |
| U12 | WN414, WN422 | far field $\tau(\operatorname{dist}(x,Q))$, global bound $\tau(0)$ | $\beta>d$ | A10 | Lemma 3.1(e) |
| U13 | WN415–WN417, WN422–WN424 | tail $\mathcal J(w',L)=o(L)$ | $\beta>d$ | A11 | Lemma 3.1(f) |
| U14 | WN428 | constants depend on $\Vert\partial^\alpha q\Vert_{1,2}$ | $L^1$ | A22 | updated |
| U15 | WN429–WN435 | steps 1, 4, 5: $\omega$; $C_dA\tau(w)\le\varepsilon_\omega\lvert\hat q(\omega)\rvert$; $C_dA(M+1)\tau(w')\le\lvert\hat q(\omega)\rvert$ | continuity, $\beta>d$ | A4, A13 | §5.2 of target |
| U16 | WN447 | $L\ge L_1$ for Lemma 4.2(d) | via U9 | A19 | $L\ge\max(L_b,L_1)$ |
| U17 | WN456 | $\mathbb EN_\star(\Lambda_R;h_{s_0})<\infty$ "by Lemmas 5.2(c) and 7.1", with $\mu=s_0\psi$ | needs $\sup_{\Lambda_R}\lvert\psi\rvert_2<\infty$ | **not itemized** in §4 | no decay needed: $\psi\in C^\infty$ on the compact $\Lambda_R$ (or Lemma 3.1(e)); covariance hypotheses from A6 |
| U18 | WN466–WN472 | (I) via Lemma 9.1(a), step 4 | via U11 | A15 | core $Q^-\subset Q_{\rm in}$ |
| U19 | WN474–WN476 | (II) $\lvert\psi\rvert_2\le C_dA\tau(0)a_L$ | $\beta>d$ | A16 | Lemma 3.1(e) |
| U20 | WN478–WN480 | (III) Lemma 4.1(c) with $\mu=0$ | none | A17 | verbatim |
| U21 | WN482–WN487 | (IV) Lemma 9.1(b),(c),(d), step 5 | $\beta>d$ | A18 | Lemma 3.1(e),(f) |
| U22 | WN489–WN491, WN496 | (V) $\lvert\psi(x)\rvert\le a_L\int_Q\lvert q(x-y)\rvert dy\le a_LAL^d(1+R/2)^{-\beta}$; "possible as $\beta>d-1$" | decay | **A14** | via $\tilde q$, $\beta'>d$ |
| U23 | WN499–WN503 | $\mathbb EN(R)<\infty$; $Y=W(P^\perp q(x-\cdot))$ | $L^2$ | A20 | verbatim |
| U24 | WN202–WN383 (§§5–7) | no property of $q$ | — | A21 | verbatim |
| U25 | WN511–WN515 (§10) | $\Vert K\Vert_1\le\Vert q\Vert_1^2$; decay of $\partial^\alpha K$ | $L^1$ | excluded (Corollary B not claimed for long range) | correct to exclude |
| U26 | [WN] §12 (balls) | conditional on ball versions of BMM25 Lemmas 2, 12 | — | replaced by target §8 | proved there |

**Conclusion.** The §4 list is complete. The only use not itemized (U17) needs no integrability. Every "choose $R_0$ large" in [WN]
(WN448 and WN496) is covered: $R_0\ge4L$, $R_0>2(w'+1)$ (no property of $q$) and (V) (A14).

---

## 5. The six priority checks

### 5.1 Completeness of §4 (priority 1)
Done in §4 above, independently of the target's table; it agrees with A1–A22.

### 5.2 The pointwise identity $\psi=a_Lc_\omega\,\tilde q*h_c$ and its signs (priority 2)
For fixed $x$, $\phi_x(z):=h_c(x-z)\in C_c^\infty$. Each $D_{\omega,z}$ applied to $z\mapsto h_c(x-z)$ produces a factor $-1$, so
$D_{\omega,z}^{2k}\phi_x(z)=(D_\omega^{2k}h_c)(x-z)$ ($2k$ even). Hence $\int q(x-y)(D_\omega^{2k}h_c)(y)\,dy=\int q(z)D_{\omega,z}^{2k}\phi_x(z)\,dz
=\langle D_\omega^{2k}q,\phi_x\rangle$ (definition of the distributional derivative, sign $(-1)^{2k}=1$) $=\int\tilde q(z)h_c(x-z)dz$ by (D). The only
property of $q$ used is $q\in L^1_{\rm loc}$ (so that $q$ defines a distribution and the first integral converges): (D) is used only as an
identity of distributions tested on the compactly supported smooth $\phi_x$. Multiplying by $a_Lc_\omega$ gives the identity at every $x$.
Signs: $D_\omega^{2k}\cos(\omega\cdot z)=(-1)^k\lvert\omega\rvert^{4k}\cos(\omega\cdot z)$, so $c_\omega=(-1)^k\lvert\omega\rvert^{-4k}$ makes (3.1) exact; and with
$\hat f(\xi)=\int fe^{-i\xi\cdot x}$, $\widehat{D_\omega^{2k}q}=(i\omega\cdot\xi)^{2k}\hat q=(-1)^k(\omega\cdot\xi)^{2k}\hat q$, so $\hat q(\omega)=c_\omega\widehat{\tilde q}(\omega)$ is the value of
the continuous representative (Lemma 2.1). The core profile:
$a_Lc_\omega\int\tilde q(x-y)\cos(\omega\cdot(y-c))dy=a_Lc_\omega\operatorname{Re}[e^{i\omega\cdot(x-c)}\widehat{\tilde q}(\omega)]=a_L\lvert\hat q(\omega)\rvert\cos(\omega\cdot(x-c)+\theta_0)$ ($\tilde q$ and $a_Lc_\omega$ real).
The error $a_Lc_\omega\int\tilde q(x-y)e(y)dy$ involves only $y$ with $\lvert x-y\rvert\ge r(x)$ and is bounded with two derivatives by
$2A'\lvert c_\omega\rvert a_L\tau'(r(x))$ (times $C_d$). Correct.

### 5.3 Term (V) (priority 3)
On $\partial\Lambda_R$: $\chi=0$, so $\mu_s=s\psi$ and $k_*=\psi$; $\operatorname{dist}(\partial\Lambda_R,Q)\ge R/2$ because $Q\subset\Lambda_{R/2}$, hence
$\lvert\psi(x)\rvert\le a_L\lvert c_\omega\rvert\int_Q\lvert\tilde q(x-y)\rvert dy\le a_L\lvert c_\omega\rvert A'L^d(1+R/2)^{-\beta'}$ (Lemma 3.1(c)). The bound $\lvert\mu_s\rvert_2\le C'_\chi(2+\lvert\xi\rvert/t)$ of
(IV) holds there because $\operatorname{dist}\ge w'$ (Lemma 3.1(e) and step 5). [WN, Lemma 7.2] on faces of dimension $1\le m\le d-1$ (total
measure $\le C_dR^{d-1}$) and its vertex bound $(2\pi\lambda)^{-1/2}\lvert I\rvert\lvert k_*(v)\rvert$, then $\mathbb E_\xi\lvert t-\xi\rvert(1+\lvert\ell\rvert+C(2+\lvert\xi\rvert/t))^m\le C_\ell t$ and
$ta_L\le(M+1)/\lvert\hat q(\omega)\rvert$, give $\mathrm{(V)}\le C_\ell\frac{M+1}{\lvert\hat q(\omega)\rvert}\lvert c_\omega\rvert A'L^dR^{d-1-\beta'}$. This is all [WN, Lemma 7.2] needs there, and
$R^{d-1-\beta'}\to0$ since $\beta'>d$. The same on $S_R$ for the ball (Lemma 8.6). Correct.

### 5.4 The gain lemma with $q\in L^2$ (priority 4)
$H_D=\{(q*\phi)|_D:\phi\in L^2\}$: projecting $\phi$ onto the closed span of $\{q(x-\cdot):x\in D\}$ does not change $q*\phi$ on $D$. Fubini is
justified by $\int\int\lvert q(x-y)\rvert\lvert\phi(y)\rvert dy\,d\lvert\nu\rvert(x)\le\Vert q\Vert_2\Vert\phi\Vert_2\lvert\nu\rvert(D)$. $G=\check q*\nu\in L^2$ (Minkowski) and $G=0$ a.e. The
convolution theorem for $q\in L^2$ and a finite measure: both sides are continuous from $L^2$ to $L^2$ in $q$ ($\lvert\hat\nu\rvert\le\lvert\nu\rvert(D)$), so the
identity passes from $L^1\cap L^2$. $\{\hat q\ne0\}$ has positive measure (Plancherel, $q\not\equiv0$), and for real $q$, $\{\eta:\hat q(-\eta)\ne0\}$ is
its reflection. A real-analytic function vanishing on a set of positive measure vanishes identically; the induction on $d$ in the target is
correct. Steps (ii)–(iv) use only continuity of paths and stationarity. Correct.

### 5.5 Ball version (priority 5)
Checked in the table (L8.1–L8.6, Ball). Two points I re-derived: in Lemma 8.1, trajectories cannot cross the sphere $S_{R-\rho}$ because it
is invariant and solutions are unique, so $D_R^\circ$ and $S_R$ are preserved and the flow exists on $[0,1]$; in Lemma 8.2(b), Step 1
needs $h=0$ near $S_R$ (true: $h\in C^2_c(D_R^\circ)$), so the constant shift $\theta\delta h(x_0)$ is the only change on $S_R$, and
$\lVert v_\theta-g\rVert_{C^1}\le C\delta<\varepsilon_V/2$ keeps $S_R$ free of level-$\ell$ stratified critical points. The count in Step 6 is right in all
cases (no member of $\mathcal T$ meets $S_R$: $n_\pm\in\{1,2\}$; some member meets $S_R$: $n_\pm\le1$; $\Sigma=\emptyset$: $\{n_+,n_-\}=\{0,1\}$).

### 5.6 Example 2 symbol bounds and BMM25 Corollary 2(1) (priority 6)
Step 2: (B1) $I_\mu(s)\le\Gamma(\mu)(4/s)^\mu$; (B2) for $s\le4$; (B3) by $t=\frac{\sqrt s}2e^v$, $t+\frac s{4t}=\sqrt s\cosh v$. Step 3 (Faà di Bruno for $m^{1/2}$):
for $s\le4$ each term is $\lesssim s^{-\nu(1/2-r)}\cdot s^{-r\nu-j}=s^{-\nu/2-j}$; for $s\ge1$, $m^{1/2-r}\le Cs^{(\nu/2+1/4)(r-1/2)}e^{(r-1/2)\sqrt s}$ and
$\prod\lvert m^{(j_i)}\rvert\le Ce^{-r\sqrt s}$, product $\lesssim s^{(\nu/2+1/4)(r-1/2)}e^{-\sqrt s/2}$. Step 4: $\lvert G^{(j)}(\lvert\xi\rvert^2)P_{\gamma,j}(\xi)\rvert\lesssim\lvert\xi\rvert^{-\nu-2j}\lvert\xi\rvert^{2j-\lvert\gamma\rvert}$.
So (S0), (S$\infty$) hold with $\nu=(d-a)/2$ and Lemma 6.1 gives decay exponent $d-\nu=(d+a)/2>d/2$. Numerically confirmed (§7). BMM25:
Assumption 1 (1) $C^3$ paths (all $\partial^\alpha q\in L^2$), (2) $\partial^\alpha K\to0$, (3) spectral density positive everywhere; regular variation
$K(x)=\lvert x\rvert^{-a}L(\lvert x\rvert)$, $L(r)=(1+r^{-2})^{-a/2}$, and BMM25 name the Cauchy fields as their example. BMM25 count components "which intersect
$B$ but not its boundary", as the target does; their box is $[-R/2,R/2]^d$, so apply the bound at $2R$. Corollary 2(1) applies.

### 5.7 Other checks
Corollary LR, Lemma 6.1, Examples 1, 3, 4, Lemma 9.1 and Theorem LR$_P$: see the table. In Theorem LR$_P$ with $\omega=0$, $\hat q(0)$ is real
($P$ real, $\tilde q$ real), so $\theta_0\in\{0,\pi\}$ and the core is $\pm M_t$ up to $\frac18M_t$; the choice $\kappa_0=\frac34$ is consistent with
$\lvert\ell\rvert\le M/8$. In Example 4 the claim "(D) fails for every $\omega\ne0$" is proved correctly (grouping $\pm\eta$ makes the coefficients
sums of non-negative terms $(\omega\cdot\eta_m)^{2k}$).

---

## 6. External statements checked against the sources (exact quotations)

- **BMM22, Assumption 2.5:** "There exists a neighbourhood $V\subset\R^2$ of the origin such that the spectral measure $\mu$ has density
  $\rho$ on $V$ and $\inf_V\rho>0$."
- **BMM22, Theorem 2.7:** "Let $f$ be a Gaussian field satisfying Assumptions 2.1 and 2.5 and define $g(r)=\inf_{x\in B(2r)}\rho(x)$. Let
  $D\subset\R^2$ be an open rectangle centred at the origin and recall that $D_R=\{x\in\R^2:x/R\in D\}$. Suppose further that at least one
  of the following holds: 1. The field $f$ satisfies Assumption 2.6, or 2. The spectral measure $\mu$ has a singularity at the origin,
  i.e. $g(r)\to\infty$ as $r\to0$. If $c_\mathrm{ES}$ has a positive lower Dini derivative at $\ell$ (or a negative upper Dini derivative),
  then $(N_\mathrm{ES}(D_R,\ell))_{R\geq0}$ has fluctuations of order at least $R\sqrt{g(1/R)}$, and hence variance of order at least
  $R^2g(1/R)$. The same conclusion holds if we replace $N_\mathrm{ES}$ and $c_\mathrm{ES}$ with $N_\mathrm{LS}$ and $c_\mathrm{LS}$ respectively."
  Assumption 2.1 (quoted in the target, T555–T556) also requires $C^3$ paths, $\operatorname{Var}f=1$ and $\operatorname{Cov}\nabla f=cI_2$. Dini
  derivatives (start of BMM22 §3): $\partial^+g(x):=\limsup_{\epsilon\downarrow0}\frac{g(x+\epsilon)-g(x)}\epsilon$ and the left analogues. The target's summary
  (T555–T560) is accurate.
- **BMM22, Remark 2.9** (remarks share the theorem counter; Remark 2.8 is empty in the arXiv source; the target says "BMM22's remark
  after Theorem 2.7"): "broadly speaking, our results shows that if correlations decay polynomially with exponent $\beta\in(0,2)$, then
  the variance of $N_\mathrm{ES}$ and $N_\mathrm{LS}$ grow at order at least $R^{4-\beta}$."
- **BMM22, before Assumption 2.13:** "the fluctuations of $(N_\mathrm{ES}(D_R,\ell))_{R\geq0}$ are of order at least $R$ for
  $\ell\in(-\epsilon,C)\cup(\sqrt{2}/\chi,\infty)$ and … of $(N_\mathrm{LS}(D_R,\ell))_{R\geq0}$ … for $|\ell|>\sqrt{2}/\chi$."
  **Corollary 2.14** as stated: "If $\ell\in(-\epsilon,C)\cup(2/\chi,\infty)$ then $(N_\mathrm{ES}(D_R,\ell))_{R\geq0}$ has fluctuations of order at
  least $R$ … If $\lvert\ell\rvert>2/\chi$ then $(N_\mathrm{LS}(D_R,\ell))_{R\geq 0}$ has fluctuations of order at least $R$"; its proof uses
  BMM20, Proposition 2.22, with $\sqrt2/\chi$. Assumption 2.13 requires isotropy, $\chi:=\frac{-\sqrt3\partial^{(2,0)}\kappa(0)}{\sqrt{\partial^{(4,0)}\kappa(0)}}\ge1$,
  $\max_{\lvert\alpha\rvert\le3}\lvert\partial^\alpha\kappa(x)\rvert\le c\lvert x\rvert^{-(1+\nu)}$, two conditional-mean inequalities and one-arm decay — as the target says.
- **BMM18, Theorem 1.9:** "Let $f$ satisfy Conditions 1.1 … Then $c_{LS}(\rho,\ell)=\int_\ell^\infty p_{m^+}(x)-p_{s^-}(x)+p_{s^+}(x)-p_{m^-}(x)\,dx$ and
  $c_{ES}(\rho,\ell)=\int_\ell^\infty p_{m^+}(x)-p_{s^-}(x)\,dx$." Conditions 1.1: $f\in C^{2+\nu}_{\rm loc}$; $\nabla^2f(0)$ non-degenerate; for every
  $t$, if $f(t)-f(0)$ is non-degenerate then $(f(t)-f(0),\nabla f(t),\nabla f(0))$ is non-degenerate. Parameter (before Proposition 1.15):
  "$\lambda:=\frac{-\sqrt{3}K^{(2)}(0)}{\sqrt{K^{(4)}(0)}}\in(0,\sqrt{2}]$" for $\kappa(x)=K(\lvert x\rvert)$; this is BMM22's $\chi$.
- **BMM18, Corollary 1.19:** "Let $f$ satisfy Conditions 1.1 and $\lambda$ be defined as above. Then $c_{ES}(\rho,\ell)$ and $c_{LS}(\rho,\ell)$ are
  strictly decreasing in $\ell$ for $\ell>\sqrt{2}/\lambda$ …" **Proof:** "By Theorem 1.9, $c_{LS}(\ell+\epsilon)-c_{LS}(\ell)\leq\int_\ell^{\ell+\epsilon}
  p_{m^-}(x)+p_s(x)-p_{m^+}(x)\,dx$. We denote the integrand above by $I(x)$. In the case $\lambda\in(0,\sqrt{2})$, evaluating this expression
  using the standard Gaussian inequality … shows that $I(x)\leq\frac{1}{\pi\eta^2}\big(\ldots\big)$ which is negative for $x>\sqrt{2}/\lambda$ … Similarly
  we have $c_{ES}(\ell+\epsilon)-c_{ES}(\ell)\leq\int_\ell^{\ell+\epsilon}p_s(x)-p_{m^+}(x)\,dx$". Since $I$ is continuous, this gives
  $\partial^+c_\star(\ell)\le I_\star(\ell)<0$ for $\ell>\sqrt2/\lambda$, which is BMM22's level condition. (Strict monotonicity alone would not suffice;
  the proof's integral bound does.)
- **BMM25, Assumption 1:** "1. $f$ is $C^{3}$-smooth almost surely; 2. As $|x|\to\infty$, $\max_{|\alpha|\le2}\partial^\alpha K(x)\to0$; 3. The support
  of the spectral measure $\mu$ contains either (i) an open set, or (ii) a scaled sphere $a\mathbb{S}^{d-1}$ for some $a>0$."
  **Theorem 4:** "$\Var[N_\star(R)]\le cR^d\int_{\Lambda_{2R}}\widetilde{K}(x)\,dx$, where $\widetilde{K}(x)=\sup_{y:|y-x|\le1}|K(y)|$."
  **Corollary 2(1):** "If $f$ is regularly varying with index $\beta\in(0,d)$ and remainder $L$, there exists a $c>0$ such that, for all
  $R\ge1$, $\Var[N_\star(R)]\le cR^{2d-\beta}L(R)$." Definition (§1.2): "$K(x)=|x|^{-\beta}L(|x|)$ where $L$ is a slowly varying function
  …; important examples are the Cauchy fields with covariance $K(x)=(1+|x|^2)^{-\beta/2}$."
  **Lemma 2:** "Suppose $g\in C^2(U)$ has a non-degenerate stratified critical point at $x$ at level $\ell$. Then there exists a unique pair
  $(k,k')$ … with $|k-k'|\le1$, satisfying the following: for any sufficiently small open neighbourhood $W$ of $x$, any function $h\in C_c^2(W)$
  such that $h(x)>0$, and every sufficiently small $\delta>0$, $N_\star(B,g-\delta h,\ell)=k$ and $N_\star(B,g+\delta h,\ell)=k'$."
  **Lemma 12:** "Let $B$ be a stratified box and $U$ an open neighbourhood of $B$. Let $g$ and $h$ be functions in class $C^2(U)$, and define
  $g_t=g+th$ for $t\in[0,1]$. Suppose that $g_t$ has no (stratified) critical points in $B$ at level $\ell$ for all $t\in[0,1]$. Then … In
  particular $N_\star(B,g_t,\ell)$ is constant over $t\in[0,1]$". The target's paraphrases (T302–T305) are faithful.
  **§1.2:** "the existing second-order results are limited to variance bounds which are mostly sub-optimal and apply only to planar
  fields"; and "if $f$ is regularly varying with index $\beta\in(0,2)$ … then, under the same derivative condition,
  $\mathrm{Var}[N_\star(R)]\geq cR^{2-\beta}L(R)$" — the target is right that this is a misprint for $R^{4-\beta}L(R)$.
- **McA26, §1.1:** "Specifically if $K(x)\sim\lvert x\rvert^{-\alpha}$ for some $\alpha\in(0,d)$ as $\lvert x\rvert\to\infty$ and some additional regularity
  assumptions hold, then [bmm22, bmm24b] there exist $c_2>c_1>0$ such that $c_1R^{2d-\alpha}\leq\Var[\Phi(\Lambda_R,\ell)]\leq c_2R^{2d-\alpha}$ for
  all $R\geq1$. The upper bound here is valid for all $\ell$, while the lower bound requires some condition which should hold for generic
  $\ell$." Keys: bmm22 = BMM22 (planar), bmm24b = BMM25 (upper bound only).
- **MM25, Proposition "Extensivity of the variance":** "For every $\ell\in\R$ there exists $c>0$ such that, for every $R\ge1$,
  $\Var[N_R(\ell)]\ge cR^d$", for the lattice GFF in $d\ge3$, proved through "$f\stackrel{d}{=}f'+\sum_{i\le n}\kappa\tilde{Z}_i$ … $\tilde{Z}_i$ are
  i.i.d. standard Gaussian vectors". The target's description is accurate.
- **BMM24, Theorem 1.3:** "Suppose that Assumption 1.1 holds, and in addition that $\int q(x)dx>0$ … Then $\sigma_\star(\ell)>0$", with
  Assumption 1.1 (3): $\beta>9d$. Accurate in the target (T554) and the sheet.

---

## 7. Numerical sanity checks (`code_audit_A/checks.py`; `OMP_NUM_THREADS=1 nice -n 10 python3 checks.py`; single core, about 3 s)

| Check | Result | Negative control |
|---|---|---|
| BMM18 Cor. 1.19 inequality: with the Cheng–Schwartzman densities, $I_{\rm ES}=p_s-p_{m^+}<0$ and $I_{\rm LS}=p_{m^-}+p_s-p_{m^+}<0$ on $(\sqrt2/\lambda,\sqrt2/\lambda+12]$, $\lambda\in\{0.2,0.4,1/\sqrt3,0.8,1,1.2,1.4\}$ | all negative (relative size $\le-0.05$) | both are $>0$ at $\ell=0$ for every $\lambda$; the first zero of $I_{\rm ES}$ is at or below $\sqrt2/\lambda$ (e.g. $1.20$ vs $2.45$ for $\lambda=1/\sqrt3$) |
| $\chi=\sqrt2m_2/\sqrt{m_0m_4}$ from spectral moments | Bargmann–Fock $1.0000000000$; RPW $\sqrt2$ | — |
| Cauchy, $d=2$: $\chi=\sqrt{a/(a+2)}$ (target T587) | agreement to $10^{-8}$ for $a\in\{0.25,0.5,1,1.5,1.9\}$; $\sqrt2/\chi\in[2.03,4.24]$ | — |
| Example 1, $d=2$: $\chi$ from $\lvert\hat q\rvert^2\propto(r^{(\beta-2)/2}K_\nu(r))^2$ vs the closed form $\int_0^\infty r^{\mu-1}K_\nu^2=\frac{\sqrt\pi\Gamma(\mu/2+\nu)\Gamma(\mu/2-\nu)\Gamma(\mu/2)}{4\Gamma((\mu+1)/2)}$ | $\chi=0.180,0.381,0.507,0.588,0.645$ for $\beta=1.05,1.25,1.5,1.75,2$ (both methods agree); so $\chi<1$ and BMM22 Assumption 2.13 fails, while BMM18 applies at $\ell>\sqrt2/\chi\in[2.19,7.86]$ | — |
| Example 2, $d=3$: fitted decay exponents of $q=\mathcal F^{-1}\hat K^{1/2}$ on $r\in[40,200]$ | $a=1$: $2.0006$ ($q$), $3.0011$ ($q'$); $a=2$: $2.509$, $3.512$ (predicted $(d+a)/2$, $(d+a)/2+1$) | symbol $k^{-1/2}e^{-k}$ gives $2.517$ (predicted $2.5$); symbol $e^{-k^2}$ reproduces $(4\pi)^{-3/2}e^{-r^2/4}$ to $10^{-6}$ (local exponent $7.8$) |
| Example 4, $d=2$, $\beta=\frac32$, $N=1$, $\eta=(1,0),(0,2)$: $\sup_{\lvert x\rvert\approx R}\lvert P(\partial)q\rvert$, $R\in[50,800]$ | exponent $2.492$ (predicted $\beta+N=2.5$) | $(\omega\cdot\nabla)^2q$, $\omega=(1,1)$: exponent $1.498$ (no gain, predicted $\beta=1.5$) |

Output saved by the run (all lines PASS, final line "ALL PASS").

---

## 8. Literature check and novelty verdict

**$d\ge3$: NEW AS FAR AS WE CAN TELL (confirmed).** No proof of a variance lower bound of any polynomial order for the component count of a
stationary Gaussian field on $\mathbb R^d$, $d\ge3$, with non-integrable covariance, in the papers read, the 37 arXiv queries, or the citation
lists of BMM22, BMM24, BMM25, MM25, McA26. BMM25 §1.2 (2023/2025): existing results "apply only to planar fields". The only competitor in
print is the survey sentence of McA26 §1.1 quoted in §6: it asserts $c_1R^{2d-\alpha}\le\operatorname{Var}$ in general $d$ "if $K(x)\sim\lvert x\rvert^{-\alpha}$ …
and some additional regularity assumptions hold", citing [bmm22, bmm24b]; bmm22 is planar and bmm24b gives only the upper bound, so for
$d\ge3$ this is an unsupported statement, not a result. The sheet must say so (F2). MM25 is a lattice result (through an i.i.d. component).
This project's own N094 item (4) proves $\operatorname{Var}N\ge cL^m$ for trigonometric ensembles on $\mathbb T^m$, whose local limits have
non-integrable oscillating correlations; it is not a stationary field on $\mathbb R^d$, but the sheet's wording should be precise ("stationary
Gaussian field on $\mathbb R^d$") so that the two sheets do not appear to conflict.

**$d=2$: what BMM22 gives for this class, precisely.** BMM22 Theorem 2.7 applies to $F=q*W$ when: $F$ has $C^3$ paths (e.g.
$\partial^\alpha q\in L^2$ for $\lvert\alpha\rvert\le4$; (H′) alone gives only $C^{2,\gamma}$); after normalization $\operatorname{Var}F=1$ and
$\operatorname{Cov}\nabla F=cI_2$ (true for isotropic $q$; otherwise only after a linear change of variables, which turns squares into
parallelograms, while BMM22 count in rectangles); the spectral density $\propto\lvert\hat q\rvert^2$ is bounded below near $0$; and either it is
unbounded at $0$ (case (2)) or four-arm decay holds (case (1); I found it verified in print only for positively correlated, rapidly decaying
fields via BMM20, never for a non-integrable covariance); plus the Dini condition at $\ell$. The Dini condition is verified in print:
(i) for **every isotropic field** satisfying BMM18's Conditions 1.1, for ES at $\ell>\sqrt2/\chi$ and LS at $\ell>\sqrt2/\chi$ (proof of BMM18
Cor. 1.19), hence LS at $\lvert\ell\rvert>\sqrt2/\chi$ by $F\mapsto-F$; (ii) under BMM22 Assumption 2.13 ($\chi\ge1$, decay $\lvert x\rvert^{-1-\nu}$, conditional-mean
inequalities, one-arm decay), additionally for ES at $\ell\in(-\epsilon,C)$ (BMM20, Prop. 2.22, through BMM22 Cor. 2.14); (iii) specific fields
(Bargmann–Fock, RPW).

**Is a long-range field of this class covered by a published verification of the level condition? Yes.** Example 1 with $d=2$,
$1<\beta\le2$, and the planar Cauchy fields, $0<a<2$, are isotropic, smooth, with full spectral support, and with spectral density unbounded at
$0$ ($\asymp\lvert\xi\rvert^{2\beta-4}$, resp. $\log^2(1/\lvert\xi\rvert)$ at $\beta=2$; $\asymp\lvert\xi\rvert^{a-2}$). Hypotheses: $C^3$ paths (all $\partial^\alpha q\in L^2$);
$\operatorname{Cov}\nabla F=cI_2$ by isotropy; non-degeneracy of $\nabla^2F(0)$ and of $(F(x),F(0),\nabla F(x),\nabla F(0))$, $x\ne0$, because a linear relation would
make a non-zero real-analytic function of $\xi$ vanish on the support of the spectral measure, which is everything (this gives BMM22
Assumption 2.1, and BMM18's Conditions 1.1, as BMM18 remark after stating them); Assumption 2.5 since the density is continuous and positive
off $0$ and tends to $\infty$ at $0$. BMM22 Theorem 2.7 accepts left as well as right Dini derivatives (start of its §3), which covers LS at
$\ell<-\sqrt2/\chi$ through the evenness of $c_{\rm LS}$. So BMM22 Thm 2.7(2) with BMM18 Cor. 1.19 gives
$\operatorname{Var}N_\star\ge cR^2g(1/R)$, i.e. $\gtrsim R^{6-2\beta}$ ($R^2\log^2R$ at $\beta=2$), resp. $\gtrsim R^{4-a}$, for ES at $\ell>\sqrt2/\chi$ and LS at
$\lvert\ell\rvert>\sqrt2/\chi$ (levels in units of $\sqrt{K(0)}$). With BMM25 Cor. 2(1) this is the exact order for the Cauchy fields and for
Example 1 with $\beta<2$. No paper states this combination explicitly for a long-range field (BMM22 Remark 2.9 and BMM25 §1.2 state the
$R^{4-\beta}$ lower bound "under the same derivative condition"), but it is an immediate combination of two published theorems and cannot be
claimed as new. Assumption 2.13 indeed fails for both examples ($\chi<1$, §7), so route (ii) is unavailable; the target missed route (i).

**$d=2$ verdict.** KNOWN (with the better rate $R^2g(1/R)$) for isotropic kernels with a spectral singularity at the origin at ES levels
$\ell>\sqrt2/\chi$ and LS levels $\lvert\ell\rvert>\sqrt2/\chi$. NEW AS FAR AS WE CAN TELL: all other levels (in particular LS at $\ell=0$, and ES at
every $\ell\le\sqrt2/\chi$ for $\chi<1$; for the two examples $\sqrt2/\chi$ is $2.0$–$7.9$ standard deviations), and kernels that are not isotropic or
whose spectral density is bounded near the origin (Example 3, Example 4 and the oscillating kernels of Corollary LR).

**Method.** The derivative bump, the observation that all other steps need only $\partial^\alpha q\in L^2$, and the repair of A14 are new as far as
we can tell; the scheme is BMM24's (and MM25's discrete version), via [WN].

---

## 9. Required fixes and optional remarks

**F1 (required; $d=2$ novelty).** Replace the $d=2$ novelty statements: ledger row "Lit" (T57), §7 item 2 last sentence and the $d=2$ Verdict
bullets (T561–T564, T580–T593), and sheet bullet T914–T919. Credit the combination BMM22 Thm 2.7(2) + BMM18 Cor. 1.19 (proof) for isotropic
kernels with a spectral singularity at the origin at ES $\ell>\sqrt2/\chi$ and LS $\lvert\ell\rvert>\sqrt2/\chi$ (with the rates of §8), and restrict the
planar novelty to the other levels and to non-isotropic kernels or kernels with spectral density bounded near $0$. "The Cauchy fields … new"
must become "new at the levels $\ell\le\sqrt2/\chi$ (ES) and $\lvert\ell\rvert\le\sqrt2/\chi$ (LS)". Text in §10.

**F2 (required; $d\ge3$ wording).** The sheet sentence "We found no lower bound of any polynomial order …" must be reworded to "no proof of
a lower bound …", must name the field class precisely ("stationary Gaussian field on $\R^d$"), and must address McA26 §1.1, which states the
two-sided bound $R^{2d-\alpha}$ in general dimension while citing only the planar BMM22 for the lower bound. Add the bibliography entry
McA26. Text in §10.

**F3 (required, record only; citation precision).** T561–T564 attribute the levels $(\sqrt2/\chi,\infty)$ to BMM22 Corollary 2.14; the corollary is
stated with $2/\chi$, and $\sqrt2/\chi$ appears in BMM22's paragraph before Assumption 2.13 and in the proof (BMM20, Proposition 2.22). Cite
those places. (My sheet text cites BMM18 Cor. 1.19 for $\sqrt2/\chi$, which is its exact statement.)

**F4 (required; sheet mechanics).** (a) The item is (8), not (N). (b) Insert the block after the block of items (5)–(7), i.e. after its
"Novelty and credit for (5)–(7)" and before "What remains" — not "after items (3)–(4)" (T859), which would put (8) before (5). (c) Audit-record
line: add "item (8): `targets/whitenoise-longrange/AUDIT.md`" to the existing sentence (full replacement in §10), only if the blind
reconstruction also passes. (d) "No new bibliography entries are needed" (T933) is false after F1–F2: add BMM18 and McA26 (entries in §10).

**F5 (required; "What remains").** The constructor's replacement bullet (T928–T930) is acceptable in substance but must name the planar
levels where $R^{4-\alpha}$ is known (with BMM18), consistently with F1. Text in §10.

**Optional remarks.**
- R1. Lemma 3.1, proof of (a) (T153: "support in $c+(-\frac L2,\frac L2)^d$") and (g) (T187: "$\operatorname{supp}\varphi\subset c+(-\frac L2,\frac L2)^d$ (open cube)"): not
  literally true if $\vartheta_0>0$ on $(-\infty,1)$ (the closed support is then all of $Q$). The construction (T127–T128) correctly says
  "$\vartheta_c=0$ off $c+(-\frac L2,\frac L2)^d$"; replace by "$\varphi$ vanishes off the open cube", which is all that (g) and the orthonormality of the $\varphi_j$
  use. Statement (a) itself ("$\operatorname{supp}\varphi\subset Q$", T135) is correct.
- R2. Theorem LR, Remark (1): besides $\partial^\alpha q\in L^2$ and $q\not\equiv0$, the proof uses that $q$ is bounded (differentiation under the
  integral in Lemma 3.1(c)); harmless (it also follows from $q\in L^2$ and $\varphi\in C_c^\infty$).
- R3. The ball sentence of the sheet is fully supported (Theorem Ball, proved for both classes); keep it.
- R4. For the planar examples the BMM18 route gives more than $\ell>\sqrt2/\chi$: by BMM18 Theorem 1.9 and $p_{s^-}\le p_s$,
  $\partial^+c_{\rm ES}(\ell)<0$ wherever $p_s(\ell)<p_{m^+}(\ell)$ (from about $1.2$ standard deviations for Cauchy $a=1$, §7). This is a computation, not
  a printed statement; the sheet should claim only $\ell>\sqrt2/\chi$ ("at least").
- R5. Example 1: "$K\asymp\lvert x\rvert^{d-2\beta}$" (and the sheet's "decays like") — the file proves the lower bound only; add one line for the
  upper bound (standard: $\langle\cdot\rangle^{-\beta}*\langle\cdot\rangle^{-\beta}\lesssim\langle x\rangle^{d-2\beta}$ for $d/2<\beta<d$) or cite.
- R6. The sheet header ("Our progress", problem.tex lines 36–45) and the "Previous results" bullet on long-range fields (line 83) do not
  mention item (8) or the planar BMM22 + BMM18 bound; suggested header sentence in §10.
- R7. A cross-reference to N094, item (4) (the analogous lower bound for trigonometric ensembles on $\mathbb T^m$) would help readers;
  optional.
- R8. Non-isotropic linear images $q(Ax)$ of isotropic kernels are "new" only because BMM22 count in rectangles of the normalized field;
  the sheet's example of a non-isotropic kernel ($\cos(\eta\cdot x)\langle x\rangle^{-\beta}$, no spectral singularity at $0$) is the genuinely new case and
  should be the one named (as the constructor does).

---

## 10. LaTeX I would accept for the N225 sheet

Placement: after the paragraph "Novelty and credit for (5)--(7)" and before "What remains" (F4). Same macros as the sheet.

```latex
\begin{quote}
\textbf{Partial result (Q2, long-range white-noise fields in every dimension): volume-order lower bound without an integrable covariance.}

Let $d\ge2$, let $W$ be white noise on $\R^d$, and let $F=q*W$, where $q\in C^3$ is real, $q\not\equiv0$, and
$|\partial^\alpha q(x)|\le A(1+|x|)^{-\beta}$ for all $x$ and all $|\alpha|\le3$, for some $A<\infty$ and $\beta>d/2$. Assume that for some
$\omega\in\R^d\setminus\{0\}$ and some integer $k\ge1$ the distributional derivative $\tilde q:=(\omega\cdot\nabla)^{2k}q$ is a $C^3$ function with
$|\partial^\alpha\tilde q(x)|\le A'(1+|x|)^{-\beta'}$ for all $|\alpha|\le3$, for some $A'<\infty$ and $\beta'>d$, and that
$\hat q(\omega):=(-1)^k|\omega|^{-4k}\,\widehat{\tilde q}(\omega)\ne0$ (this is the value at $\omega$ of the continuous representative of $\hat q$ off the
hyperplane $\omega^\perp$). For $\beta\le d$ the covariance need not be integrable. Let $N_{\mathrm{LS}}(R)$ and $N_{\mathrm{ES}}(R)$ be as in (3).
\begin{itemize}
\item[(8)] \emph{Volume-order lower bound for long-range fields.} For every $\ell\in\R$ and $\star\in\{\mathrm{LS},\mathrm{ES}\}$ there are $c>0$
and $R_0<\infty$ such that $\operatorname{Var}N_\star(R)\ge cR^d$ for all $R\ge R_0$.
\end{itemize}
The same bound holds for the numbers of components contained in the open ball $B(R)$, as in Q2, both under these hypotheses and under those
of (3). The hypothesis on $\tilde q$ holds, with $\beta'=\beta+2k$, at every $\omega\ne0$ where the continuous representative of $\hat q$ off the
origin does not vanish, if $q\in C^{2k+3}$, $|\partial^\alpha q(x)|\le A(1+|x|)^{-\beta-|\alpha|}$ for $|\alpha|\le2k+3$, and $2k>d-\beta$. Examples:
$q=(1+|x|^2)^{-\beta/2}$ with $d/2<\beta\le d$, whose covariance decays like $|x|^{d-2\beta}$ (like $|x|^{-d}\log|x|$ if $\beta=d$); and the Cauchy
covariances $K(x)=(1+|x|^2)^{-a/2}$, $0<a<d$, realized by $\hat q=\hat K^{1/2}$, for which, together with \cite[Corollary~2]{BMM25},
\[
cR^d\le\operatorname{Var}N_\star(R)\le CR^{2d-a}\qquad(R\ge R_0)
\]
at every level and for both counts. More generally, $(\omega\cdot\nabla)^{2k}$ may be replaced by any operator $P(\partial)$ with $P$ a real
polynomial and $P(i\omega)\ne0$, with $\hat q(\omega):=\widehat{\tilde q}(\omega)/P(i\omega)$ and $\omega=0$ allowed. This covers, for instance,
$q=(1+|x|^2)^{-\beta/2}\sum_{m=1}^n\cos(\eta_m\cdot x)$ with $d/2<\beta\le d$ and frequencies $\eta_m$ spanning $\R^d$, for which no directional
derivative works.
\end{quote}

\noindent\emph{Proof in brief of (8).} The scheme of (3) is kept. Two of its steps use $q\in L^1$ or $\beta>d$, and both are repaired by moving
derivatives from the bump onto $q$.
\begin{itemize}
\item \emph{Derivative bump.} The piece attached to a box $Q$ is the coefficient of the normalized function
$(\omega\cdot\nabla)^{2k}\bigl[\vartheta_Q(y)\cos(\omega\cdot y)\bigr]$, where $\vartheta_Q$ is a smooth window equal to $1$ on $Q$ minus a layer of width $1$.
The response of the field to this coefficient is a multiple of $\tilde q*(\vartheta_Q\cos(\omega\cdot\,))$. So it decays like $\tilde q$, which is
integrable, although $q$ is not. Where the window equals $1$, away from a boundary layer of fixed width, it is a multiple of the plane wave
$\cos(\omega\cdot x+\theta)$ with amplitude proportional to $|\hat q(\omega)|$, up to a small relative error.
\item \emph{Far field.} In (3) the influence of the boundary of the cube was bounded using the decay of $q$, which needs $\beta>d-1$; this fails for
$d\ge3$ and $\beta\le d-1$. With the derivative bump it is bounded by the decay of $\tilde q$.
\item \emph{Everything else needs only $\partial^\alpha q\in L^2$.} The regularity and non-degeneracy of the field, the stratified Morse lemmas, the
tangency count, the Kac--Rice bounds and the accounting are unchanged. The Gaussian support theorem still yields, on average, at least $cL^d$
components inside $Q$: the Cameron--Martin space is dense because the Fourier transform of a compactly supported measure is real-analytic, and
$\hat q\ne0$ on a set of positive measure.
\item \emph{Ball.} For $B(R)$ the two stratified Morse lemmas of \cite{BMM25} used for boxes are replaced by versions for the ball: Morse continuity
via a flow tangent to the spheres near $\partial B(R)$, and a direct count of the components near a single critical point (after making the
function exactly quadratic there).
\end{itemize}

\noindent\emph{Novelty and credit for (8).}
\begin{itemize}
\item For $d\ge3$, (8) is new as far as we can tell. We found no proof of a lower bound of any polynomial order for the variance of these
counts for a stationary Gaussian field on $\R^d$ with non-integrable covariance. The survey paragraph \cite[\S1.1]{McA26} states
$c_1R^{2d-\alpha}\le\operatorname{Var}\le c_2R^{2d-\alpha}$ in every dimension for covariances decaying like $|x|^{-\alpha}$, $0<\alpha<d$, citing
\cite{BMM22,BMM25}; but the lower bound there is that of \cite{BMM22}, which is planar, and \cite[\S1]{BMM25} note that outside the
short-range case the known variance bounds ``apply only to planar fields''. The only long-range result we found in $d\ge3$ is for the
lattice Gaussian free field \cite{MM25}, through an independent i.i.d.\ component of the lattice field.
\item In the plane, \cite[Theorem~2.7]{BMM22} gives the stronger bound $\operatorname{Var}\ge cR^2g(1/R)$, where $g(r)$ is the infimum of the
spectral density over the disc of radius $2r$ (about $R^{4-\alpha}$ when the covariance decays like $|x|^{-\alpha}$), under a spectral singularity
at the origin or four-arm decay, at levels where a one-sided Dini derivative of the mean-count constant is non-zero. For isotropic fields
(under the mild non-degeneracy conditions of \cite{BMM18}) this level condition holds for excursion sets at $\ell>\sqrt2/\chi$ and for level
sets at $|\ell|>\sqrt2/\chi$, where $\chi=-\sqrt3\,\partial_1^2K(0)/\sqrt{\partial_1^4K(0)}$ and levels are in units of the standard deviation:
the proof of \cite[Corollary~1.19]{BMM18} bounds the upper right Dini derivative of the mean-count constant by a negative number there. So
for $q=(1+|x|^2)^{-\beta/2}$ with $1<\beta\le2$ and for the Cauchy fields with $0<a<2$, whose spectral densities blow up at the origin, these
two published results already give variance at least of order $R^{6-2\beta}$ ($R^2\log^2R$ if $\beta=2$), resp.\ $R^{4-a}$, at these levels;
with \cite[Corollary~2]{BMM25} this is the exact order for the Cauchy fields and for $\beta<2$. In the plane, (8) is new as far as we can tell at
the other levels, including the nodal level of the level-set count (\cite{BMM20} adds excursion levels near $0$ only for isotropic fields
with $\chi\ge1$ under further conditions, and both examples have $\chi<1$), and for kernels that are not isotropic or whose spectral density
is bounded near the origin, such as $q=\cos(\eta\cdot x)(1+|x|^2)^{-\beta/2}$.
\item The scheme is that of (3) and \cite{BMM24}. New as far as we can tell: the derivative bump, and the observation that every other step
needs only $q\in L^2$.
\end{itemize}
```

Replacement for the third bullet of "What remains" (problem.tex lines 291–292):

```latex
\item For long-range white-noise fields, the order of the variance. (8) gives $R^d$ at every level, while $R^{2d-\alpha}$ is expected when the
covariance decays like $|x|^{-\alpha}$: it is the upper bound of \cite[Corollary~2]{BMM25}, and in the plane it is also a lower bound, for
isotropic kernels with a spectral singularity at the origin, at the levels $|\ell|>\sqrt2/\chi$ covered by \cite[Theorem~2.7]{BMM22} and
\cite[Corollary~1.19]{BMM18} (for excursion sets only $\ell>\sqrt2/\chi$).
```

Audit-record line (replaces problem.tex lines 298–300; only if the blind reconstruction also passes):

```latex
\noindent Audit record: items (1)--(2): \texttt{targets/plane-wave-variance/AUDIT.md}; items (3)--(4):
\texttt{targets/whitenoise-variance-lower/AUDIT.md}; items (5)--(7): \texttt{targets/plane-wave-level/AUDIT.md}; item (8):
\texttt{targets/whitenoise-longrange/AUDIT.md} (hostile audits and blind reconstructions, December 2026).
```

New bibliography entries:

```latex
\bibitem{BMM18} D.~Beliaev, M.~McAuley, S.~Muirhead, \emph{On the number of excursion sets of planar Gaussian fields}, Probab.\ Theory Related Fields \textbf{178} (2020), no.~3--4, 655--698. DOI~10.1007/s00440-020-00984-9; arXiv:1807.10209.
\bibitem{McA26} M.~McAuley, \emph{Limit theorems for non-local functionals of smooth Gaussian fields via quasi-association}, arXiv:2601.04002 (2026).
```

Optional sentence for the header "Our progress" (R6), after "... --- see the section":

```latex
For long-range white-noise fields ($\beta>d/2$, with integrable decay of one even-order directional derivative of $q$) the same $cR^d$
lower bound holds in every dimension $d\ge2$, also for balls; for $d\ge3$ this is new as far as we can tell.
```

---

## Progress log (Pacific time, from `TZ=America/Los_Angeles date`)

- 07:40 start; target md5 verified (8a5aef2d…, 954 lines); target read in full; file started.
- 07:40–07:55 [WN] §§1–4, 8–10 read; BMM22, BMM25, BMM20, BMM18, McA26, MM25, BMM24 sources fetched to /tmp and read at the cited places;
  BMM18 Corollary 1.19 identified as a second route to BMM22's level condition; arXiv API queries and citation lists.
- 08:10 numerics written and run (`code_audit_A/checks.py`, all checks and negative controls pass).
- 08:15 target md5 re-checked (unchanged); sheet, N094 entries and [WN] line references re-read; report written.
- 08:30 every quotation re-checked against the sources in /tmp, every T/WN line reference and every numerical value against the run
  output; BMM18 bibliographic data checked by DOI lookup; corrections applied (BMM22 remark number, line references). Audit complete.
