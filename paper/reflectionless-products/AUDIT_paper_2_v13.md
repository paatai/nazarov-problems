# Paper audit 2, version 13 — `paper/reflectionless-products/` (N060)

Auditor: paper auditor 2 (v13), independent; `AUDIT_paper_1_v13.md` and the other auditor's scratch folder were not opened.
No git write command was run. Scratch files: `code_audit2_v13/` (`wdiff.py` word-level diff v12 → v13, build directory names).

Audited object: commit 48f0bdeb; `main.tex` md5 `1ef5d4ad3c891f6309a519d8cd2c7e5f` and `main.pdf` md5 `820b069b8eb02a461f5ac2abb949a41e`
(both re-checked), 139 pages. Baseline: v12 FINAL 3d74d214. Record read: `targets/ROLES.md` (md5 75d172d3…), STATUS.md "Version 13 (draft…)",
`constructor_O.md` (84e59773…), `audit_hostile_O.md` (004fe6f7…), `blind_reconstruction_O.md` (1b7071ca…), `blind_statements_O.md` (69433afc…),
`AUDIT.md` (4dc2b5d0…, coordinator's verdict "fifteenth pass"). All md5s agree with STATUS.md.

## Verdict: PASS WITH FIXES

One required fix (a stale sentence in §1.9 that still calls (H1-loc) open for every non-periodic measure). Section 20 is mathematically
correct as far as I can check line by line; markers, the record, formalities and the build are in order.

## (e) Build

Fresh `/tmp/refl_v13_audit2_132531/`, four passes `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex -interaction=nonstopmode
-halt-on-error main.tex`: all exit 0; 0 errors (`^!`), the only "warning" match is the package name `infwarerr`; 0 overfull/underfull; 0
"undefined"; 0 "multiply"; `pdftotext`: no `??`; `pdfinfo`: 139 pages, Author "Curated by Paata Ivanisvili". **md5 of the built PDF =
`820b069b8eb02a461f5ac2abb949a41e` = committed `main.pdf` (byte-identical).**

## (a) Section 20 as a referee

Setting/definitions before use. All objects are defined before use: $S,A,w_p,A',E(I)$ in the section intro; $X_\Omega,X^\pm_\Omega,Z_\Omega,
U_\Omega,\mathfrak J,K_N,f_i,q^{\mathcal P},R_q,F_\Omega,J_j,J_j^{(n)},m_n$, standard partitions, $u_1,u_2,\mathcal U,K_{\rm eq},C_*,\varepsilon(\cdot)$ in §§19.1–19.5
(cited explicitly); $\mathcal K$, $n_0(j)$, $J$, $W$ in the paragraph before Lemma 20.5; $x_\sigma,c_\sigma,\mu_J,y_1,y_2$ in Lemma 20.5(a); $\hat f_\sigma$ in (d);
$x_L,x_R,\zeta^*,s_0,\bar y,\zeta_L,\zeta_R$ in the proof of Theorem 20.6; $E_\nu$ in Corollary 20.9. The cited results are as stated in the paper:
Theorem IP*, Proposition FE (every compact $K\subset\mathbb R\setminus A'$), Theorem T*(i) (component $(-\infty,x)$, $\nu(\{x\})=0$), Lemma 19.1(a),(b),
Lemma 19.2(ii), Proposition 19.5(a),(c), Theorem 19.9 ($N\ge3$, consecutive particles not carrying the merged cells), Lemma 19.11(a)–(d), and the proof
of Theorem 19.12 (δ, $u_1>0$, $u_2<m_\Omega$, $\mathcal U$, $C_*=\max_{K_{\rm eq}}f_{\rm eq}$, $\varepsilon(2m_n)\le n^{-2}$, $m_n\le\frac12\min\{n^{-2},w_1,\dots,w_n\}$).

* **Lemma 20.1 (atom identities).** Symmetric differences of the straddle sets are $\nu\otimes\nu$-null by the isolation of $p$; Lemma 19.2(ii) gives
  $X_\Omega=Z_\Omega$ at some $p'$ on each side, hence $X^-_\Omega(p)=Z_\Omega(p)$, $X^+_\Omega(p)=Z_\Omega(p+)$ with no limit. Splitting off $x=p$, resp. $y=p$,
  gives $X^-=X+wL$, $X^+=X+wR$; finiteness from boundedness of $W^\Omega$; $w(L-R)=Z(p)-Z(p+)=w(c-W^\Omega(p))$; $W_\nu(p)=W^\Omega(p)+L-R$ by
  (1.2) and (WΩ). Correct.
* **Proposition 20.2 (one side suffices).** Existence of the choice: $s_1<a'-\delta<a'<x<b'<b'+\delta<s_2$, good window around; $u_1>0$, $u_2<m_\Omega$, so
  the proof of Theorem 19.12 applies with this δ. (a) from Lemma 20.1. (b) The decomposition of $E(I)$ (atom–anything, symmetric, na–na with
  $\nu_{\rm na}\le C_*m_1$) and $L+R\le2\min+M$ are correct. The converse with margin $d$ (STATUS item (4)): for $p\in A\cap I'$, $L+R$ = part from
  $I\setminus\{p\}$ (≤ the pairs of $E(I)$ with $t=p$) + part from $\Omega\setminus I$ (≤ $d^{-\beta}\nu(\Omega)$ each), $\sum w_p\le\nu(\Omega)$ — correct; the
  iff follows as written (bounded $I$ makes $C_*^2\iint|t-\tau|^{-\beta}$ finite). (c) Disjointness of the $E_p$, $R(p)\le\int_{(s,b]}(y-s)^{-\beta}d\nu$ for
  $s\in E_p$, Tonelli over $(a,\infty)$: bound $(b-a)^{1-\beta}\nu(\Omega)/(\kappa(1-\beta))$ per type; mirror for left-type. Correct; $x\in A'$ unused (as stated).
* **Lemma 20.3.** $M(0)=\kappa_\beta L$; $M'=A^{-(1+\beta)/\beta}\,\mathbb E Y^{-1-\beta}\ge1$ by Jensen for $z^{(1+\beta)/\beta}$; $\log\kappa_\beta=\beta^{-1}\log(1-\beta)<-1$. Correct.
* **Lemma 20.4 (pinned comparison).** At $\max D>0$: $s\ne s_0$, $a\le q^*_s<\rho_s\le b$, so $f_s(\rho)\ge c$ and $f_s(q^*)\le c$ (Prop. 19.5(a), only $q^*_1$ can
  equal $a$); same order + larger differences give $k(\rho_s-\rho_l)\le k(q^*_s-q^*_l)$ for all $l$, including entries below $a$; strict decrease of
  $W^\Omega$. (ii) symmetric. Correct.
* **Lemma 20.5 (semi-discrete problem).** (a) Helly + dominated convergence; strict convexity from $U_\Omega$ ⇒ uniqueness a.e. (F3 applied). (b) $J$ can be
  split ($W\ge w_j\ge2m_n\ge4h_k$), the other cells ($\ge m_n\ge2h_k$); squeeze $\mathfrak J(\hat R)\le\mathfrak J(R_k)\le\mathfrak J(\tilde R_k)\to\mathfrak J(\hat R)$, Helly +
  uniqueness ⇒ $R_k\to\hat R$ a.e. on a subsequence; chain of merges outside $J$ (≥ 4 cells always), Theorem 19.9 ⇒ gaps inside $J$ do not
  decrease; $\varepsilon(2h_k)$ on $\mathcal U\supset J$; $Q_{\rm eq}(s')-Q_{\rm eq}(s)\ge(s'-s)/C_*$ since $[Q_{\rm eq}(s),Q_{\rm eq}(s')]\subset K_{\rm eq}$; diameter argument
  ⇒ $\mu_J(T)\le C_*|T|$, outer regularity. Correct. (c) Reduction to $\mathfrak E$ with $\Phi$; variational inequality; the cusp
  $-c'(x_R-y)^{1-\beta}/(1-\beta)$ against Lipschitz terms ($|k|*\mu_J\le2C_*(b-a)^{1-\beta}/(1-\beta)$ by (b)) excludes $y_2=x_R$ and $x_L=y_1$; equal groups cannot
  straddle $J$ and are split by the cusp move. Correct. (d) First variation $c_\sigma(c-\hat f_\sigma)$, one-sided at the walls. Correct.
* **Theorem 20.6 (one-sided gap law).** Bathtub (single sign change at $t_0\ge y_1$), $\bar y\in[y_1+W/2C_*,\,y_2-W/2C_*]$, $\kappa_\beta<\frac12$ ⇒
  $x_L<y_1<\zeta_L<\bar y<\zeta_R<y_2<x_R$. Barrier at $\zeta_R$: right cells by bathtub + Lemma 20.3 ($t=u$, $L=W/C_*$, $u+\kappa_\beta W/C_*=x_\sigma-\zeta_R$),
  left cells by Jensen and $\bar y<\zeta_R$; so $f_\sigma(\rho)\ge c$ where $\rho_\sigma\in(a,b]$. Shift by $s\le0$: $W^\Omega(x_\sigma+s)\ge W^\Omega(x_\sigma)$, entries may
  leave through $a$ only, Lemma 20.4(i) ⇒ right gap $\ge x_R-\zeta_R>\kappa_\beta W/C_*$. Case $\zeta^*>\zeta_R$: barrier at $\zeta_L$ (mirror; second bathtub +
  Lemma 20.3, Jensen with $\zeta_L<\bar y$), shift $s'>0$, Lemma 20.4(ii) ⇒ left gap $>\kappa_\beta W/C_*$. Limit: $e=\kappa_\beta w/C_*\le\kappa_\beta W/C_*$, one
  side infinitely often, $\zeta^*_n\to p$, portmanteau on relatively open $O_\eta$, and the case $p+e>b$ (resp. $p-e<a$) is excluded by the mass in
  $(b'+\delta,b]$ (resp. $(a,a'-\delta)$). Correct; $C_*$ is fixed with δ in advance (F5).
* **Theorem 20.8.** Proposition 20.2 choice + Theorem 20.6 with $\kappa=\kappa_\beta/C_*$ (same $\Omega,a',b',\delta$) + Proposition 20.2(c). Correct.
* **Corollary 20.9 (covering).** $A'$ = derived set of $A$ (Theorem IP*, not the † corollary), closed; points off $A'$ by Proposition FE, points of
  $A'\setminus E_\nu$ lie in $(\inf S,\sup S)$, Theorem 20.8; finite subcover, Lebesgue number $\ell$, far pairs $\le\ell^{-\beta}\nu(K)^2$. The iff with
  (H1-loc) at $E_\nu$ is correct. Correct.
* **Proposition 20.10 (†).** $W_\nu$ strictly decreasing on $(-\infty,x)$, $W_\nu(x-)\ge c$ (T*(i)), $W^\Omega\ge W_\nu$ left of $x$, $U'_\Omega\le-c_0$ on
  $[a,x-1]$, $1-\beta$ Hölder bound for $V_\beta$, $P(t)-P(x-1)\ge c_0d-m_\Omega d^{1-\beta}/(1-\beta)>0$ for $d>M_0$; $m_\Omega$ does not depend on $a$; strict
  convexity on $[a,\alpha]$. Correct.
* Remark 20.7 agrees with the blind file ((1c) pinned comparison in $K_N$, (1d) $0\le q(\zeta_2)-q(\zeta_1)\le\zeta_2-\zeta_1$, $K$ equal cells, Lemma 19.11(d),
  compressions). Remark 20.11 describes O.10 as conditional, a sketch, not used. Correct.

## (b) Markers

Against the verdict ("Verified by two passes: O.1, O.2+O.4, O.6, O.7, O.8; single pass: O.3, O.5 as stated, O.9; O.10 conditional") and the legend
of §1.13: unmarked Lemma 20.1, Proposition 20.2, Theorems 20.6, 20.8, Corollary 20.9 — correct. Lemma 20.3 unmarked: re-checked in full by audit O
and proved by blind O (its Lemma 0(a)) — correct under "both checks of a later pass". Lemma 20.4 † (as stated, with entries outside $[a,b]$: audits
N and O only; blind O proved the $K_N$ case) — correct. Lemma 20.5 † (O.5 single pass) — correct. Remark 20.7 † (arguments of the blind, seen by
neither the audit) — correct. Proposition 20.10 † (O.9, audit only) — correct. ‡ on the $\mathbb R^d$ sentence after Corollary 20.9 — correct, and the
unmarked intro summary sentences follow the v12 convention (Corollary 19.15 carries ‡, the intro summary of it does not). Theorem 20.6 unmarked
although its written proof uses Lemmas 20.4, 20.5 (†): justified in §1.13 by the blind's independent proof and by the verdict (O.6 two-pass).
Cor. `cor:atomsH1free` keeps its † (STATUS item (2)): conservative, not an overclaim.

## (c) Consistency

* **Stale sentence (required fix 1).** §1.9 (`subsec:seventhresults`, after Proposition FE, line 553): "Whether \eqref{eq:H1} can fail near a point of
  $A'$ for a non-periodic $k$-reflectionless measure is open" — this is the v12 claim and now contradicts Theorem 20.8 / Corollary 20.9. It is the
  only such sentence (whole-file sweep of all sentences containing "open"/"not know" together with H1-loc/(H1)/"local integrability"/"energy
  condition", and of all sentences containing "non-periodic"). All other changed places agree: abstract, §1 overview (line 90), §1.9 (line 557),
  §1.10 (lines 601–603), §1.11 (634–635), §1.12 (637), §1.14 (667), Remark `rem:gaplawopen` (3487), §18 intro (3497), §19 after Cor. 19.14 (3920),
  §21 intro (4175) and the (H1-loc) paragraph (4201); (H1-loc) itself kept as a statement. Abstract "holds away from the hyperplanes that bound
  the support" (STATUS item (3)) is weaker than Corollary 20.9 and true.
* **Record §1.13** matches `AUDIT.md`, `audit_hostile_O.md`, `blind_statements_O.md` and the blind's file list: four statements R1–R4 as described; files
  = paper v12, write-ups L, M, N (passes 12–14), blind reconstruction N, statements, role description (ROLES.md); "none of constructor_N/L/M.md,
  blind_reconstruction_N.md was needed or opened"; forbidden files not opened; R2 remark on $x\in A'$; black boxes unmarked (IP*, FE, WI good windows,
  §19); own route for R3 with Lemma 0(a) and a $K_N$ pinned comparison; audit: no gap, F1/F2 (clause, η), F3, F4 (proofs of N.11a/b), F5 (same δ),
  own programs `code_hostile_O/` (check_O6_ineqs, repro_semidisc), novelty search found nothing. Required-fix list matches the verdict (the audit
  itself called F3 cosmetic; the verdict lists it as required — the paper follows the verdict).
* **No overclaim.** N060 stays partial: the end-of-support case and the full description are stated as open (abstract, §1.10, §1.12, Remark 20.11,
  §21); the two-sided gap law for non-periodic measures is stated as open after Theorem 20.6.

## (d) Formalities

Title, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}` and the Acknowledgments subsection are
byte-identical to v12 (diff against `git show 3d74d214`); the sentence "This work was done with Grok Bot and Cursor agents." occurs once and is the
only match of a company/product name (case-insensitive grep for common lab/model names). No `\url`, no `http(s)` link except doi.org, no e-mail
address. New macro `\cK` is defined and used.

## Required fixes (old → new, in `main.tex`)

1. (line 553; old string occurs exactly once, new string occurs zero times — checked by script; the patched file compiles: see below)

   old:
   ```
   Whether \eqref{eq:H1} can fail near a point of $A'$ for a non-periodic $k$-reflectionless measure is open (\S\ref{subsec:problems}).
   ```
   new:
   ```
   By Theorem~\ref{thm:H1interior} and Corollary~\ref{cor:H1compact}, \eqref{eq:H1} can fail only near a finite end of the support that lies in $A'$; whether it can fail there is open (\S\ref{subsec:problems}).
   ```

Test of the fix: applied by script to a copy in `/tmp/refl_v13_audit2_fix_133254/`, three passes with the same flags: all exit 0, 0 errors, only
`infwarerr` matches "warning", 0 overfull/underfull, 0 undefined/multiply, no `??`, still 139 pages; it renders as "By Theorem 20.8 and Corollary
20.9, (H1) can fail only near a finite end of the support that lies in A′; whether it can fail there is open (§21.1)." Marker: none needed (it cites
unmarked results only).

## Optional suggestions (not required)

1. Proposition 20.2(b): the converse inequality and the "iff" come from constructor O.2 and were checked by audit O; blind R2 covers only the
   "if" direction. The verdict counts O.2 as two-pass, so no marker is required; nothing later uses the converse.
2. Notation overloads in Section 20 (all scoped, none wrong): $W=|J|$ next to the fields $W^\Omega$, $W_\nu$; $L$ (a length in Lemma 20.3) vs $L(p)$;
   $M$ (Prop. 20.2) vs $M(t)$ (proof of Lemma 20.3); $s$ as a real shift in Step 3 vs indices/points $s,s'$; $E_p$ vs $E(I)$ vs $E_\nu$; $\kappa$ vs $\kappa(t,\tau)$.
3. Corollary 20.9: "a set of at most two points" — by Theorem F, $S$ is unbounded (ν is not finite), so $E_\nu$ has at most one point; harmless.
4. §1.10 (line 603), "every atom $p$ inside a window that has mass of $\nu$ on both sides" is loose; e.g. "every atom $p$ in $(a',b')$, for a good window
   $(a,b]$ in which $\nu$ charges $(a,a'-\delta)$ and $(b'+\delta,b]$".

## Confirmation of revision 1

**PASS.** Commit 9c18cb4b; `main.tex` md5 `c942d9e940f65881d2b9a9d24d8ebb3a`, `main.pdf` md5 `3ea6a707fa7ce40fe4e42ff64150a53a` (both re-checked; 139 pages).
The other auditor's report was not opened. No git write command was run.

* **Changes.** A word-level diff of `main.tex` 48f0bdeb → 9c18cb4b shows exactly three replacements and nothing else (4458 lines in both):
  (1) line 553, §1.9: my required fix, verbatim (new string occurs once; the old sentence occurs zero times);
  (2) line 3980, Proposition 20.2(b): "and, \onepass\ for every open interval $I'$ whose distance to $\R\setminus I$ is $d>0$," (occurs once);
  (3) line 662, §1.13: "So Lemmas … Proposition~\ref{prop:onesided} except the converse bound in (b), … were confirmed by both checks.
  Lemma~\ref{lem:semidiscrete}, Proposition~\ref{prop:edgewall} and the converse bound in Proposition~\ref{prop:onesided}(b) were checked by the audit
  only," with the rest of the sentence unchanged (occurs once).
* **Content.** (2) and (3) are accurate: the converse in (b) comes from constructor O.2 and was checked by audit O; blind R2 covers only the "if"
  direction. Under the legend, the "if and only if" sentence after it takes the same qualification. No unmarked statement uses the converse:
  Theorem 20.8 uses only (c) and the first inequality of (b), and Corollary 20.9 uses Theorem 20.8 and Proposition FE. (1) is consistent with
  Theorem 20.8, Corollary 20.9 and §21.
* **Build.** Fresh `/tmp/refl_v13r1_audit2_133758/` (`main.tex` taken from 9c18cb4b), four passes of `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1
  nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex`: all exit 0; 0 errors; the only "warning" match is the package name
  `infwarerr`; 0 overfull/underfull; 0 undefined/multiply; no `??` in `pdftotext`; Author "Curated by Paata Ivanisvili"; 139 pages; the acknowledgment
  sentence occurs once. **md5 of the built PDF = `3ea6a707fa7ce40fe4e42ff64150a53a` = committed `main.pdf`.** Rendering: "and, (†) for every open
  interval I′ …"; §1.13 reads as intended.
* Optional, not introduced by this revision: in the same §1.13 sentence, "the proof of Theorem~\ref{thm:onesidedgap} given here uses them" refers
  loosely to the whole list. That proof uses only Lemmas 20.4 and 20.5, not Proposition 20.10 or the converse bound.
