# Paper audit 2, version 7 — `paper/reflectionless-products/`

**Audited files**

- `main.tex`, md5 `041ab09f85a27e5f0003c655647b28a2` (3,045 lines; working tree, equal to commit `cc260dd5`).
- `main.pdf`, md5 `342aef49629956f76e9cedb1bb6760dc` (86 pages, 1,092,295 bytes).
- `STATUS.md`, section "Version 7" (lines 1–230; file md5 `33ee263078045e9dd3f08dab94b02709`).
- Item (r) of `code/`, from commit `cc260dd5`:
  - `window_defect.py` `efd7204b0b29df5163e90c9852330790`, output `5ec50b935cbb032e550d9ea0ee18aa44`;
  - `check_windows.py` `293cf62828565b73b8006809a1cf09fb`, output `e027b6655a047daefedf53644d8ae6b9`;
  - `check_prop78.py` `220c785b5c929a8c19f8feddc03c3dfd`, output `2d6e8246f32fefa4e104b8fe00540cc0`.

**Compared with**

- v6 FINAL: commit `e884e1a6`, `main.tex` md5 `9c8ce8e3147f69194a8a59a2bc0d4460` (2,613 lines), taken from git.
- The verified record in `targets/reflectionless-products/`:
  - `AUDIT.md`, md5 `b299830d9f6bdf4957ec3ba5829f4a81`. Its lines 1–313 are the file at commit `3a00300a` (md5
    `d9e96eb9b205950ccaaf30db5f079784`, the md5 recorded in `STATUS.md`), which ends with the coordinator's seventh-pass verdict
    (lines 302–312). Lines 314–324 append an eighth-pass record marked unaudited. The paper does not use it, and it leaves (NS)
    and (H1-loc) open, as the paper does.
  - `constructor_G.md`, `bf9740bdb3b502f955b068710ebef479`;
  - `audit_hostile_G.md`, `5bc7d0ed6fc019862370fdcc9b841d8f`;
  - `blind_statements_G.md`, `a0c6fd2dd85a331ca509be5eaa0a74f6`;
  - `blind_reconstruction_G.md`, `58076dbf8de59a52dc640a59eb4df7de`;
  - `NOTE.md`, `9b065861024e4b09ced8a22330328679`.
- `targets/ROLES.md`, md5 `75d172d33b685f923181b853a76e43d5`.

**Scripts**

- `code_audit2_v7/check_fixes.py` (md5 `c9c9a40ff500cff1cfffe47694955407`), with output `code_audit2_v7/check_fixes_output.txt`
  (md5 `3487c18159364899d009ba494abd5212`; deterministic, about 20 s).
- It checks that each Old string below occurs exactly once in `main.tex` and each New string zero times. It builds copies with the
  replacements applied. It reruns the two short scripts of item (r) unchanged in a fresh `/tmp` directory and reads the numbers of
  item (r) and Remark 14.28 off the stored outputs.
- There is no new numerical computation. `window_defect.py` (about ten minutes) was not rerun; its stored output was read.

**Independence and hygiene**

- The other auditor's report and folder were not opened.
- No git write command was run.
- Only this file and `code_audit2_v7/` were written. All builds and reruns took place in fresh `/tmp` directories.

## Verdict: PASS WITH FIXES

Section 14 is a correct and self-contained proof, without (H1), of Proposition WI, Theorems IP* and T*, Corollaries AC*, M* and V*,
Proposition FE and the other statements of the section. I re-derived every inequality, constant and exchange of limits.

- The (H1) bookkeeping is right. The lists at the end of §1.9 match what Section 14 proves, and every earlier result that Section 14
  cites is free of (H1) as stated, or is used only in a form that is.
- The abstract, §1.1, §1.9–§1.13, Remarks 8.13(b), 11.13(a) and 13.11, and Section 15 agree with Section 14 and with each other.
- §1.12 agrees with the coordinator's seventh-pass verdict except on one point (R2).
- The audit's fixes F1–F3 are in.
- The build is clean and reproduces the stored PDF byte for byte. The stored outputs of item (r) reproduce.

Two corrections are needed. Neither affects a proof.

1. §1.9 admits $\nu=0$. For $\nu=0$ the constant of Proposition WI is not unique, and the slow-growth sentence is false.
2. §1.12 says that Proposition WI was confirmed by both checks. The blind reconstruction proved it only for windows whose endpoints
   have finite upper density or are screened by a gap. The paper says so itself at line 501 and in Remark 14.27(b), and the verdict
   records it.

## Required fixes (exact Old → New; each Old occurs exactly once in `main.tex`)

`check_fixes.py` builds three patched copies:

- with the six required pairs;
- with all thirteen pairs, required and optional;
- with R2 and the one-edit alternative to R1.

Each copy builds in four pdflatex passes with 0 errors, 0 warnings, 0 undefined references, 0 overfull or underfull boxes, no "??"
and 86 pages.

### R1. §1.9, lines 494 and 545: the zero measure

§1.9 fixes its standing assumption at line 481: "$\nu$ is $k$-reflectionless, with no further assumption". The zero measure is
$k$-reflectionless and is not a single atom.

- For $\nu=0$ every point is admissible (definition at line 113), so every interval $(a,b]$ is a window. Then
  $\Gamma_\Omega(g)=0=c\int_\Omega g\,d\nu$ for every $c\in\mathbb R$, and the uniqueness in Proposition WI fails. The constant that
  T*, AC* and Section 14 take "as in Proposition WI" is then undefined.
- $\nu=0$ satisfies $\nu([-R,R])=o(R^{\beta/2})$ but is not a single atom, so the sentence at line 545 is false for $\nu=0$.

Section 14 is correct as it stands. Its standing assumption is $\nu\ne0$ (line 2445). The proof of WI uses this at line 2534 ("Since
windows of positive mass exist, $c$ is unique"), and so does the proof of Proposition 14.22 at line 2739 ("$\supp\nu$ is a single
point").

The other statements of §1.9 are true for $\nu=0$:

- IP*, AC*, M*, the first statement of V* and FE are vacuous or trivial;
- the second statement of V* already assumes $\nu\ne0$ (line 530);
- T* mentions $c$, but its conclusions are vacuous for $\nu=0$ (optional O1).

The fix:

- Old (line 494): `Let $\nu$ be $k$-reflectionless and not a single atom. There is a unique $c\in\R$ such that`
- New: `Let $\nu\ne0$ be $k$-reflectionless and not a single atom. There is a unique $c\in\R$ such that`

- Old (line 545): `\onepass\ If $\nu([-R,R])=o(R^{\beta/2})$, then $\nu$ is a single atom (Proposition~\ref{prop:slowgrowth});`
- New: `\onepass\ If $\nu\ne0$ and $\nu([-R,R])=o(R^{\beta/2})$, then $\nu$ is a single atom (Proposition~\ref{prop:slowgrowth});`

Equivalent alternative, which replaces both pairs by one edit of the standing assumption ("R1-alt" in `check_fixes.py`):

- Old (line 481): `In this subsection $\nu$ is $k$-reflectionless, with no further assumption,`
- New: `In this subsection $\nu\ne0$ is $k$-reflectionless, with no further assumption,`

With this alternative, "$\nu\ne0$" in the second statement of V* (line 530) becomes redundant but harmless, and O1 is not needed.

### R2. Lines 501 and 582: what the blind reconstruction proved about Proposition WI

Proposition WI is stated for every window, that is, for every $(a,b]$ with admissible endpoints. In this generality the record
contains one check, the audit's:

- The coordinator's verdict (`AUDIT.md`, line 303) lists among the two-pass results "the window identity (Proposition 2.5; the
  blind's own form for good or screened windows)". Among the single-pass results it lists "Lemmas 2.1–2.4 as stated", which
  correspond to the lemmas of §14.1.
- The blind reconstruction (`blind_reconstruction_G.md`, Definitions 3.1 and 3.3 and Proposition 3.5, lines 134–171) proves the
  identity for intervals each of whose endpoints $e$ either satisfies $\nu([e-h,e+h])\le Mh$ for small $h$ or belongs to the interval
  and is screened from outside by a $\nu$-null interval.
- The paper says the same at line 501 ("its blind reconstruction proved the identity in its own form, for intervals whose endpoints
  have finite upper density or are screened by a gap") and in Remark 14.27(b).

The restriction is real. Admissibility at $e$ bounds $\nu((e-h,e+h)\setminus\{e\})$ only by $o(h^\beta)$, not by $O(h)$. At an
endpoint in $A'$, for instance, neither the density bound nor screening need hold. The record contains no argument that extends the
blind's form to all admissible endpoints; such an argument would need estimates in the endpoints of the kind of Lemmas 14.4–14.5.

So, in its stated generality, WI rests on † Lemmas 14.2, 14.4 and 14.5, through which the paper proves it. By the paper's rule
"Statements that rest on marked statements carry the same qualification" (line 584), WI carries their qualification. §1.12 says the
opposite twice:

- "So Proposition~\ref{prop:WI}, … were confirmed by both checks";
- "the reconstruction proved these three statements without them, so they carry no marker".

The fix keeps WI unmarked for the intervals that the reconstruction covered, and records the single-check status of the general form
in the way §1.9 already does for the second statement of V*. AC* and FE need no change, since the reconstruction proved them as
stated (R3 together with "all conclusions of Corollary AC*", and R6).

- Old (line 501): `its blind reconstruction proved the identity in its own form, for intervals whose endpoints have finite upper density or are screened by a gap (Remark~\ref{rem:blindroutes}).`
- New: `its blind reconstruction proved the identity in its own form, for intervals whose endpoints have finite upper density or are screened by a gap (Remark~\ref{rem:blindroutes}). \onepass\ In the generality stated here, Proposition~\ref{prop:WI} was checked by the audit only.`

- Old (line 582): `along the way it proved Theorem~\ref{thm:Ts}(i),(ii), the window identity in its own form, and all conclusions of Corollary~\ref{cor:ACs}.`
- New: `along the way it proved Theorem~\ref{thm:Ts}(i),(ii), the window identity in its own form, for intervals whose endpoints have finite upper density or are screened by a gap, and all conclusions of Corollary~\ref{cor:ACs}.`

- Old (line 582): `So Proposition~\ref{prop:WI}, Theorems~\ref{thm:IPs} and~\ref{thm:Ts}, Corollaries~\ref{cor:ACs} and~\ref{cor:Ms}, the first statement of Corollary~\ref{cor:Vs} and Proposition~\ref{prop:FE} were confirmed by both checks`
- New: `So Proposition~\ref{prop:WI} for these intervals, Theorems~\ref{thm:IPs} and~\ref{thm:Ts}, Corollaries~\ref{cor:ACs} and~\ref{cor:Ms}, the first statement of Corollary~\ref{cor:Vs} and Proposition~\ref{prop:FE} were confirmed by both checks`

- Old (line 582): `the reconstruction proved these three statements without them, so they carry no marker.`
- New: `the reconstruction proved Corollary~\ref{cor:ACs}, Proposition~\ref{prop:FE} and Proposition~\ref{prop:WI} for these intervals without them, so they carry no marker; in its stated generality, Proposition~\ref{prop:WI} was checked by the audit only (\S\ref{subsec:seventhresults}).`

The downstream statements need no change. IP*, T*, AC*, M*, the first statement of V* and FE are two-check results in their own
right, because the reconstruction proved them by its own route.

Lemma 14.7 is stated for admissible $u<r$, while the reconstruction proved the inequality for $r$ of finite upper density
(`blind_reconstruction_G.md`, line 236). It needs no change either: it is a step of the two-check Theorem IP*, whose proof uses it
only for almost every $r$, and Section 13 treats the corresponding Lemma 13.2 the same way.

## Optional suggestions (not required)

### O1. Line 508: Theorem T* and the zero measure

Not needed with the alternative to R1. After R1, "$c$ as in Proposition WI" is undefined for $\nu=0$, although the conclusions of
T* are then vacuous.

- Old: `Let $\nu$ not be a single atom, let $c$ be as in Proposition~\ref{prop:WI},`
- New: `Let $\nu$ be neither $0$ nor a single atom, let $c$ be as in Proposition~\ref{prop:WI},`

### O2. Line 2787: the first sentence of Remark 14.27

The first sentence names Proposition WI among the statements the reconstruction proved. Item (b) of the same remark then says that
it proved the identity for the intervals described there.

- Old: `\onepass\ The blind reconstruction of the seventh pass proved Proposition~\ref{prop:WI}, Theorems~\ref{thm:IPs} and~\ref{thm:Ts},`
- New: `\onepass\ The blind reconstruction of the seventh pass proved Proposition~\ref{prop:WI} for the intervals described in (b), Theorems~\ref{thm:IPs} and~\ref{thm:Ts},`

### O3. Line 315: "a genuine restriction"

The same paragraph now ends with a † sentence. By Corollary 14.19, (H1) can be replaced in Theorem S by the condition that the
atoms accumulate only at $0$. By Corollary 14.18, the densities that the paragraph says Theorem S does not cover do not occur next to
a point at which atoms do not accumulate. So "genuine restriction" is true of (H1) as a condition on measures, but whether it
excludes any $k$-reflectionless measure is (H1-loc), which is open.

- Old: `The hypothesis \eqref{eq:H1} is a genuine restriction.`
- New: `The hypothesis \eqref{eq:H1} is a genuine restriction on the measures to which the proof applies; whether it excludes any $k$-reflectionless measure is open (\S\ref{subsec:problems}).`

### O4. Line 2721: supports up to translation

Corollary 14.20 is stated for supports $[0,\infty)\setminus(G_1\cup\dots\cup G_n)$ with $G_i\subset(0,\infty)$. Its statement and
line 547 apply it to Theorem AH(a), whose supports $\{y_0,\dots,y_{n-1}\}\cup[0,\infty)$ have all $y_i<0$ (line 2049), and to
Theorem Z(i), whose supports $\{p_0,p_1\}\cup[q,\infty)$ allow any $p_0<p_1<q$ (line 376, used at line 476). These are translates of
supports of the stated form. (H1) and $k$-reflectionlessness are invariant under translation, so only the wording is affected.

- Old: `\onepass\ Let $\supp\nu=[0,\infty)\setminus(G_1\cup\dots\cup G_n)$, where`
- New: `\onepass\ Let $\supp\nu$ be a translate of $[0,\infty)\setminus(G_1\cup\dots\cup G_n)$, where`

### O5. Line 547: "the statements … as they are stated"

As written, the sentence can be read as saying that every statement of Sections 11–13 assumes (H1). Several do not, for instance
Lemmas `lem:weyl` and `lem:edge` of Section 11, whose standing assumption is restricted growth only and which Section 14 uses.

- Old: `Sections~\ref{sec:gaps}--\ref{sec:isolated} as they are stated, whose proofs use Lemma~\ref{lem:pointwise}.`
- New: `Sections~\ref{sec:gaps}--\ref{sec:isolated} that assume \eqref{eq:H1}, as they are stated, whose proofs use Lemma~\ref{lem:pointwise}.`

### O6. Line 2773: the sign in the proof of Proposition 14.25

The second inequality needs $c-W^\Omega(b)\ge0$ when $\int_\Omega g\,d\nu>0$. This follows from $C(s)\ge0$ and the first inequality.
If $\int_\Omega g\,d\nu=0$, then $\nu((p,b])=0$, since $g>0$ on $(p,b]$, and both sides vanish.

- Old: `Hence $C(s)\le(c-W^\Omega(b))\int_\Omega g\dd\nu\le(c-W^\Omega(b))\,s\,\nu((p,b])$.`
- New: `Hence $C(s)\le(c-W^\Omega(b))\int_\Omega g\dd\nu\le(c-W^\Omega(b))\,s\,\nu((p,b])$; for the second inequality, $C(s)\ge0$ gives $c\ge W^\Omega(b)$ if $\int_\Omega g\dd\nu>0$, and otherwise $\nu((p,b])=0$.`

### O7. Line 2791: the size of the defect in Remark 14.28(a)

The prediction quoted two lines earlier has the defect $A^2\Theta g(0)$, and the cases include $A=2$.

- Old: `exactly by the defect $\Theta g(0)$ of Lemma~\ref{lem:defect}`
- New: `exactly by the defect $A^2\Theta g(0)$ of Lemma~\ref{lem:defect}`

### O8. Proposition 14.22 and Remark 14.28(c): the letter $S$

The proof of Proposition 14.22 (lines 2741–2749), its reuse in the proof of Corollary 14.24, and Remark 14.28(c) use $S$ for a
positive number, while §1.9 and Section 14 fix $S=\supp\nu$. A different letter, such as $s_0$, would avoid the clash. This is not
given as a replacement pair because the letter occurs many times.

### Not adopted, correctly

The audit's optional O1 (WI also holds for a single atom) was not adopted. This is right: the statement is only weaker, and line 121
("every $k$-reflectionless measure satisfies an integrated form of this identity") is still true, since for a single atom and for
$\nu=0$ an identity of this form holds trivially.

## Checks performed

### 1. Files

- The md5s of `main.tex`, `main.pdf` and the six files of item (r) agree with `STATUS.md`. The working tree equals commit `cc260dd5`
  for these files and for `STATUS.md`.
- The record files have the md5s listed above. `AUDIT.md` was compared line by line with its version at `3a00300a`.
- The line diff from v6 FINAL has 39 changed ranges, at v7 lines 44, 61, 80, 121, 279, 315, 318, 330, 409, 419, 429, 437, 458, 470,
  476, 478–547, 566–567, 569, 572, 582–584, 587, 1368, 1978, 2436, 2443–2793, 2796, 2800, 2804, 2812–2818, 2820, 2822, 2828, 2830,
  2834, 2847, 2853, 2871, 2923 and 2942. All of them were read.

### 2. Section 14 (lines 2443–2793) as a self-contained proof without (H1), read line by line

**§14.1, windows (lines 2457–2538).**

- Lemma 14.2(a):
  - the cells are open on the left and closed on the right, so a pair in different cells straddles a cut point $e$ with
    $\min(t,\tau)\le e<\max(t,\tau)$;
  - the integrand is then at most $2\|G\|_\infty(\max(t,\tau)-e)^{-\beta}$, and the contribution is finite by (14.1).
- Lemma 14.2(b):
  - for $t\notin J$, $|k(H\nu)(t)|\le\|H\|_{L^1(\nu)}$;
  - for $|t|\ge2R$, with $\int H\,d\nu=0$, the mean value theorem gives $|k(t-\tau)-k(t)|\le\beta2^{1+\beta}R|t|^{-1-\beta}$;
  - $C_R<\infty$ by restricted growth.
- (14.3) and F1:
  - $\tilde\ell_\nu$ is defined only for mean-zero $G$, and the reason given (the term $k(t)\int G\,d\nu$) is right;
  - the value does not depend on $R$;
  - it equals $\ell_\nu$ on $\mathrm{Lip}$ functions by Lemma `lem:local`(b).
- Lemma 14.4. I re-derived:
  - $G_n$ is affine on $[e,e+1/n]$, $|h_n|\le2\|G\|_\infty$, and $h_n$ is Lipschitz with constant $2n\|G\|_\infty+L_G$ on
    $(e,e+2/n)$;
  - $\nu((e,e+2/n))\le(2/n)^\beta\eta_e(2/n)$;
  - the three bounds, $4\|G\|_\infty\nu(J)\eta_e(1/n)$, then $2^{1+\beta}(2\|G\|_\infty+L_G/n)n^{-\beta}\eta_e(2/n)^2$, then
    $2^{2+\beta}\|G\|_\infty\nu((e,e+1/n))\int_{(e,R)}(t-e)^{-\beta}d\nu$, all tend to $0$.

  Only the right-sided integral at each cut point is used.
- Lemma 14.5(a):
  - the four-term bound on $\int_{\mathbb R\setminus\Omega}|\kappa(t,\tau)|\,d\nu(\tau)$;
  - its finiteness at each $t\in\Omega$ by (14.1) at $b$, and after integration over $\Omega$ by (14.1) at $a$;
  - the absolute convergence of both terms of $\Gamma_\Omega$.
- Lemma 14.5(b):
  - the four blocks, with the two mixed blocks equal by oddness;
  - the constant $-C_J$;
  - Fubini by (`farbound`), and $\int G(t)k(-\tau)\,d\nu(t)=0$, giving $\sum_i\Gamma_{\Omega_i}(g_i)=-\tilde\ell_\nu(G)$.
- Lemma 14.5(c):
  - $\lambda_n\to0$, and $H_n=h_n-\lambda_n\psi_0$ has mean zero;
  - the bound by $\frac12\delta_n+\frac12|\lambda_n|\,\mathrm{Lip}(\psi_0)(2R)^{1-\beta}\nu(J)^2$ and by
    $C_R(2\|G\|_\infty\nu(\{G_n\ne G\})+|\lambda_n|\|\psi_0\|_{L^1(\nu)})$.

  The use of $\tilde\ell_\nu$ on the Lipschitz function $G_n-\lambda_n\psi_0$ is (14.3) with the same $R$, and it equals $\ell_\nu$ by
  Lemma `lem:local`(b).
- Proof of WI:
  - Theorem F gives that $\nu$ is infinite, hence there are far windows;
  - (14.4), and the independence of $c$ via a far window disjoint from both windows;
  - uniqueness, which uses windows of positive mass, hence $\nu\ne0$ (R1);
  - under (H1): Tonelli, admissibility from Lemma 14.5(a), antisymmetry and Lemma `lem:pointwise`.

**§14.2, atoms and gaps (lines 2539–2607).**

- Lemma 14.7:
  - the split of $\mathbb R\setminus\Omega$ into $\{0\}$, $P$, $(r,\frac12]$ and $\{|\tau|>\frac12\}$, with the signs;
  - $|F|\le C_F$ by restricted growth alone, and $0\le R_r\le\Psi(r)<\infty$ by the admissibility of $r$;
  - the integrability of $L_u$ as a difference;
  - $c\ge wr^{-\beta}-\Psi(r)-C_F$, hence $\Psi(r)\ge wr^{-\beta}-C_1$.
- IP*:
  - the inequality for almost every $r$ suffices;
  - Lemma `lem:average` uses only Tonelli;
  - the contradiction as $a\to0$ is as in Theorem IP.
- Corollary 14.8:
  - $\kappa(p,p)=-k(-p)\mathbf 1_{\{|p|>1\}}$ gives $W^\Omega(p)=W_\nu(p)$, so $W_\nu(p)=c$;
  - (b) and (c) are right.
- T*(i):
  - $\nu_f\ne0$, since otherwise $\nu$ would be finite, hence a single atom;
  - $\Phi=W_{\nu_f}$ is continuous on $(a,b+\delta)$ by Lemma `lem:gap`;
  - the decomposition of $\mathbb R\setminus\Omega_y$, and the constant $C'$, which uses $\nu((x,b])=0$;
  - $k(t-\tau)\le-(\tau-b)^{-\beta}$;
  - monotone convergence as $y\downarrow b$, the admissibility of $b$, $W_\nu(b)\ge c$ and $W_\nu(b-)=W_\nu(b)$.
- T*(ii) and (iii):
  - $\kappa(-t,-\tau)=-\kappa(t,\tau)$, windows with endpoints that are not atoms, $\check c=-c$, and
    $W_{\check\nu}(-a)=-W_\nu(a)$;
  - (iii) by the strict monotonicity of $W_\nu$ on the gap.
- Theorem 14.9:
  - $\kappa(t,\tau)\le\kappa(e,\tau)$ in both cases;
  - $W^{\Omega_y}\le W_\nu(e)+\int_{(e,y]}(\tau-e)^{-\beta}d\nu$, and $\eta_e(2(y-e))\to0$;
  - the reflection, and the countably many gap endpoints.

**§14.3, open intervals, full support and half-lines (lines 2608–2674).**

- Theorem 14.10:
  - $W^e=W^\Omega+C_I$ on $I$, since $\nu(\{b\})=0$;
  - F3 (the quantile function is extended by its one-sided limits), $T\circ Q_0=Q_1$ and $T_\#\nu_I=\mu_1$;
  - monotone convergence of the difference quotients, which are bounded above by their values at $s=1$, and $\int E_0$ finite;
  - $k(t-\tau)(g(t)-g(\tau))=|t-\tau|^{-\beta}|T(t)-T(\tau)|-|t-\tau|^{1-\beta}$ for nondecreasing $T$;
  - $T_n$ is nondecreasing, Lipschitz and $\bar I$-valued, with $T_n\to T$ $\nu_I$-almost everywhere;
  - Fatou enters with the favourable sign;
  - $\mathcal D(T_n)=-[\Gamma_\Omega(g_n)-c\int_\Omega g_n\,d\nu]=0$, with $c'=c+C_I$;
  - the exhaustion argument.
- AC*:
  - both proofs are complete;
  - they are independent of each other, one through Theorem 14.9 and the other through Theorem 14.10;
  - positivity follows from (`Poisson`).
- M* is right, with $b>0$ since $\nu\ne0$.
- Lemma 14.11:
  - $2-\beta+2\lambda=0$, and the powers $\varepsilon^0$, $\varepsilon$ and $\varepsilon^2$ after the substitution;
  - $|e_2(x)|\le2\cdot3^\sigma/(1-\beta)$ for $0<x<2$, and $|e_2(x)|\le Cx^{\sigma-1}$ for $x\ge2$;
  - the bounds by $x^{\beta-2}$ at infinity, and $O(\varepsilon)$ and $O(\varepsilon^{2-\beta})$.
- V*:
  - the first statement uses only AC*, Theorem U and T*(i);
  - $\int_0^1\tau^{-\beta}\tau^{\sigma-1}d\tau=\int_0^1\tau^{-1-\sigma}d\tau=\infty$;
  - the † second statement follows from Lemma 14.11, and the ‡ alternative is correct, since the form given by Theorem U has support
    $[0,\infty)$ when $\nu\ne0$.
- Corollaries 14.12 and 14.13, and Remark 14.14:
  - the replacements in Corollary 14.13 are exactly the statements used by the proofs of Theorem R(a) and Corollary `cor:structure`;
  - in Remark 14.14, the admissible $u\in(0,g)$ comes from Lemma `lem:gap`, and $\nu((u,r])>0$.

**§14.4, energy (lines 2675–2793).**

- Lemma 14.15. I re-derived $C_H(\theta)=(2\theta)^{-\sigma}(1+\theta^{-1})$: the denominator is at least $\theta(1-\theta)|I|^2$ and
  $|x'-y|\le|I|+|x-y|$.
- Lemma 14.16:
  - $\sum_j(2^{-j}\delta')^{-\beta}m_j\le N$;
  - the pairs with $j'\ge j+2$ contribute at most $2\cdot4^\beta MN$;
  - $|\tilde I_j|=15\cdot2^{-j-3}\delta'$, the distance from $D_j$ to the complement of $\tilde I_j$ is at least $|\tilde I_j|/15$, and
    $\bar{\tilde I}_j\subset(b,b+\delta)$;
  - the integral over $D_j\times D_j$, the multiplicity $3$, and the total $(2\cdot4^\beta+3C)MN$.
- Proposition FE:
  - the Lebesgue-number argument;
  - the four cases;
  - $S\cap U$ is an interval by T*(iii);
  - the one-sided endpoint case reduces to Lemma 14.16.
- Remark 14.17 is right.
- Corollary 14.18: $2-\beta-2\alpha\le0$.
- Corollary 14.19: Lemma `lem:selfsim`(b), and F2.
- Corollary 14.20: $A$ is finite (O4).
- Remark 14.21:
  - $\bar O\cap A'=\emptyset$, by Lemma `lem:edge` at the gap endpoints;
  - (H1) is used only for $\nu_0\le\nu|_O$.
- Proposition 14.22:
  - the shell bound $T(R)\le C_\beta\eta(R)R^{-\beta/2}$;
  - the properties of $\psi_R$;
  - the sign split behind (`slowsplit`), including the reflected form;
  - the three cases of $A_2$, with the factors $2^\beta$, $1$ and $2\cdot3^\beta$, and $C_0=2(2^\beta+2\cdot3^\beta+1)$;
  - $\varepsilon(R)\le C'_\beta\eta(R)^2$;
  - the three cases $\Lambda>0$, $\Lambda<0$ and $\Lambda=0$.
- Corollary 14.24:
  - the cases $\kappa<0$, $\kappa=0$ and $\kappa<\frac\beta2$;
  - for $\kappa=\frac\beta2$: $\Lambda=0$ because $\kappa\ne\beta$, the half-line case by Theorem S for $\kappa<\beta$, and the lower
    bound $S(2\lambda)^{-\beta}a^+a^-$ at every scale;
  - the (H1) part, with $E(K_j)=\lambda^{j(2\kappa-\beta)}E(K_0)$.
- Proposition 14.25:
  - the four blocks;
  - $\kappa(t,\tau)\ge\kappa(b,\tau)$;
  - the sign of $c-W^\Omega(b)$ (O6);
  - monotone convergence;
  - the factor $2$ for the two orders of a pair (`STATUS.md`, item 3(i)).
- Lemma 14.26: the intervals $(l_x,x)$ are disjoint, hence $A'\setminus A''$ is countable.

**Earlier results used by Section 14.** Each was checked to be free of (H1) as stated, or to be used only in a form that is:

- Lemmas `lem:local`(b), `lem:field`(a), `lem:truncated`, `lem:derivative`(b), `lem:weyl`, `lem:gap`, `lem:edge`, `lem:Qmoment`,
  `lem:powerfield`(c), `lem:selfsim`(b) and `lem:average`, and the function $F$ of the proof of Lemma `lem:window`;
- Propositions `prop:G`, `prop:M` and the proof of `prop:isolation`;
- Theorems A, F and U, and Theorem S for $\kappa<\beta$;
- the proofs of Theorem MP (Steps 1–3 and 5), of Theorem R(a) and of Corollary `cor:structure`;
- Lemma `lem:dirichlet`, through Remark 14.21;
- Remarks `rem:dilation`, `rem:K`(a) (translations and the reflection) and `rem:Dformula`(c), and (`farbound`), (`CF`) and
  (`Poisson`).

Lemma `lem:pointwise` enters only under (H1): in the last statement of WI, and for $\nu_0$ in Remark 14.21.

### 3. (H1) bookkeeping

- The † list at line 545 matches Section 14 statement by statement, apart from the zero measure (R1).
- Line 547 is right in each of its five groups:
  - the statements that keep (H1);
  - those that hold without it by the two-check results;
  - the † group;
  - the vacuous group (Theorem R(c) and Propositions `prop:FAT` and `prop:TH`, by IP*);
  - Theorems X, X′, Z(i) and AH(a) and Corollaries Y and X″, whose supports are translates of $[0,\infty)$ minus finitely many
    bounded open intervals, where Corollary 14.20 gives (H1) (O4).
- Theorem S without (H1) needs only that the atoms do not accumulate in $(0,\infty)$ (Corollary 14.19). This matches F2 at lines 315,
  545, 2822 and 2871.
- `STATUS.md`, "Proof details new in the paper", item 3(a)–(i): each elementary consequence was checked.
  - (a) The v6 statements are contained in WI–V*. In particular, $m_1\ll\nu$ forces $\supp\nu=\mathbb R$, and R(d) follows via AC*
    and IP*.
  - (b) The vacuity results hold.
  - (c) (H1) holds if and only if (H1-loc) holds, by the localization in the proof of FE together with the Lebesgue-number argument.
  - (d) Theorem L(i),(iii) give (H1-loc) at $0$, and $A''=\emptyset$ in Theorems C, J, L, X and Z.
  - (e) "No singular full-support measure" follows from M*.
  - (f) The "for instance" clauses hold.
  - (g) Theorem X′ and the additions to Remarks 11.13(a) and 13.11 are right.
  - (h) "As it must by Remark J(b)" is right.
  - (i) The factor $2$ in Proposition 14.25 is right.
- Problems 1 and 3 are answered exactly as stated: by M*, and by T*(iii).
- Lines 315, 318, 429 and 476 qualify each (H1)-free extension correctly.

### 4. Consistency

- The abstract (line 61):
  - each "with no condition beyond the definition" claim is IP*, T*(iii), AC*, M* or V* in $\mathbb R^d$;
  - "holds away from the hyperplanes at which weighted hyperplanes accumulate" is FE;
  - "half-space minus finitely many bounded slabs" is Corollary 14.20 with Theorems X, Z and AH;
  - the three open questions are the growth range, (NS) and (H1-loc).
- §1.1 (line 80) and line 121 agree with §1.9. Line 121 is true as written (see "Not adopted, correctly").
- §1.10 (line 566) and §1.11 (line 569) describe the method and scope correctly. §1.12 (lines 572–584) agrees with the record except
  for R2. §1.13 (line 587) lists Section 14.
- Remark 8.13(b) (line 1368), Remark 11.13(a) (line 1978) and Remark 13.11 (line 2436) now point to M*, T* and to IP* with AC*,
  respectively, and keep their (H1) qualifications for the older statements.
- Section 15 (lines 2794 onward):
  - Problems 1 and 3 are retitled from "answered under (H1)" to "answered", and the discussion of Problem 2 (line 2828) adds V* and
    † Corollary 14.20;
  - the discussion after Problem 1 ends with "no singular $k$-reflectionless measure with full support", which is right;
  - (NS) is stated in the form $\nu(A'')=0$ and is equivalent to the sixth-version form by Lemma 14.26;
  - (H1-loc) is stated, with the straddle remark (Proposition 14.25);
  - lines 2847, 2853 and 2871 carry the (H1) qualifications and the † markers correctly.
- The open items left are all genuinely open:
  - (NS);
  - (H1-loc);
  - equality in the bounds of T* at gap endpoints in $A'$;
  - growth rates;
  - periodic mixed examples;
  - the questions beyond products.

### 5. Verification record against `AUDIT.md` and the pass files

The following in §1.12 match the verdict and the pass files:

- "no fatal, serious or moderate error";
- the list of what the audit checked;
- its numerical test: 126 cases, maximal relative error $1.56\cdot10^{-17}$, quoted as $2\cdot10^{-17}$;
- its three required changes;
- its literature search;
- what the blind reconstruction was given: R1–R6, as statements only and without (H1), as in `blind_statements_G.md`;
- its isolated set of files, and that it had no other access;
- the paper results it used, none of which assumes (H1) or carries a marker;
- the use of its proofs of the first statement of V* and of the case analysis in FE.

The two-check list is right, except for the generality of WI (R2). The audit-only list agrees with the single-pass list of the
verdict.

Remark 14.27(a)–(f) agrees with `blind_reconstruction_G.md`:

- the weak identity;
- the trapezoidal approximation under the density bound;
- the averaging on good windows;
- T*(i) on screened windows $[b,r)$;
- the maximum principle with Lipschitz monotone competitors and weak continuity;
- the bound $\rho\le C(t-x)^\sigma$.

The remark carries †, since neither check saw it. Its first sentence overstates WI (O2).

### 6. The audit's fixes F1–F3

All three are applied:

- F1 in (14.3) and the sentences around it (lines 2477–2481), and in the descriptions at lines 501 and 566;
- F2 in Corollary 14.24, in the sentences after Corollaries 14.19 and 14.24 (lines 2718 and 2762), and at lines 545, 2822 and 2871;
- F3 in Step 4 of the proof of Theorem 14.10 (line 2616).

### 7. Bibliography

- The bibliography is unchanged from v6: 31 entries, 23 `https://doi.org/` links and no other URLs.
- The new citation `\cite[Theorem~2.12]{Ma}` in Remark 14.27(b) is right. Theorem 2.12 of Mattila's book is the differentiation
  theorem for Radon measures: $D(\mu,\lambda,x)$ exists and is finite for $\lambda$-almost every $x$. With $\lambda=m_1$ and
  $\mu=\nu$, this gives $\nu([e-h,e+h])\le Mh$ for small $h$ at Lebesgue-almost every $e$.

### 8. Item (r) and Remark 14.28

- `check_windows.py` and `check_prop78.py`, rerun unchanged in a fresh `/tmp` directory, reproduce the stored outputs byte for byte.
  They took 4.5 s and 0.53 s, matching "a few seconds" and "under one second".
- Every number in item (r) (line 2942) and Remark 14.28 (line 2791) is in the stored outputs (`check_fixes_output.txt`, part 3):
  - 126 cases, maximal relative error $1.56\cdot10^{-17}$, quoted as $1.6\cdot10^{-17}$ and $2\cdot10^{-17}$;
  - $\Theta=44.749992169813$, $16.474873499707$, $6.9800805178392$;
  - the windows with $g=t$ and $g=t^2$ are the first, second and fourth, for $(A,B)\in\{(1,0),(1,1)\}$;
  - for $\beta=\frac12$, $(A,B)=(1,3)$ and $\Omega=(-1,2.5]$: $c=0$ and $\Gamma_\Omega(1)=-16.474873499707$, relative error
    $2.2\cdot10^{-18}$;
  - $\max|Q-\Theta|=9.06\cdot10^{-16}$;
  - $W(-1)-W(0)=-1.94\cdot10^{-26}$, $-1.84\cdot10^{-23}$, $-7.66\cdot10^{-19}$, and $0.33$, $0.556$, $0.853$;
  - $\max|W(0.7)-W(0)|=1.2\cdot10^{-18}$, and the decomposition at $0$ reproduces $W(0)$ in all six cases;
  - 200 trials, with largest ratio $0.0333$.
- The prediction formula in Remark 14.28(a), with $A^2\Theta g(0)$ and $c=\frac{2A}\beta-\frac{2B}{2-\beta}$, follows from Lemmas 14.5
  and 14.11 (O7 concerns the later sentence).

### 9. Formalities

- The author line is exactly as required in `\author` (line 54) and `pdfauthor` (line 5), and pdfinfo shows the same.
- There is no affiliation, address or e-mail.
- The prescribed acknowledgment sentence occurs exactly once in `main.tex` (line 2946) and once in the pdftotext output.
- No other company, AI or product names appear in `main.tex`, in the six files of item (r), in the Version 7 section of `STATUS.md`
  or in `code_audit2_v7/`.
- `STATUS.md` item 1: the PDF is 1,092,295 bytes. The 1 MB limit in `ROLES.md` concerns data files, and the paper PDF is not one,
  so this is acceptable.

### 10. Build

- Four pdflatex passes were run in a fresh `/tmp` directory with `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`.
- The log shows 0 errors, 0 LaTeX, package or pdfTeX warnings, no undefined references or citations, and 0 overfull or underfull
  boxes.
- No "??" appears in the pdftotext output. The PDF has 86 pages.
- The rebuilt PDF has md5 `342aef49629956f76e9cedb1bb6760dc`, identical to the stored `main.pdf`.
- The three patched copies build equally cleanly (`check_fixes_output.txt`, part 2).

### 11. Items for the auditors in `STATUS.md`

1. PDF size: acceptable (§9 above).
2. WI, AC* and FE unmarked: right for AC* and FE. For WI in its stated generality it is not consistent with the rule at line 584;
   see R2.
3. The markers in $\mathbb R^d$ are right and conservative. M* and T* are unmarked, as the verdict covers M* in $\mathbb R^d$ and the
   gap answer for product measures. V* carries †. IP* carries ‡, since the write-up has no statement in $\mathbb R^d$ for Theorem
   3.1. The ‡ alternative in V* is correct.
4. The lists at the end of §1.9 and item 3(a)–(i) are right (§3 above), apart from R1.
5. Remark 14.27 is accurate apart from its first sentence (O2). The §1.12 description of what the blind reconstruction was given is
   accurate.
6. All numbers in item (r) and Remark 14.28 were verified (§8 above).

## Confirmation of revision 1

**What was checked**

- Revision 1 is commit `8c376f5e`: `main.tex` md5 `dba85253df4256a2d16c12f68c498253`, `main.pdf` md5
  `0786e93f6478e2487e9b0a417ccc0cbf` (86 pages). The working tree is identical to this commit for both files.
- It was checked against the pre-revision source, commit `cc260dd5` (`main.tex` md5 `041ab09f85a27e5f0003c655647b28a2`, the file
  audited above), and against the list in the top section of `STATUS.md` ("Version 7, revision 1"; file md5
  `ec1e9501fa9cb300833972b2caab097b`).
- Script: `code_audit2_v7/check_rev1.py` (md5 `201404d83bdc860417ba8a8259339886`), with output
  `code_audit2_v7/check_rev1_output.txt` (md5 `0d79bab40c70ff67d3a47793b336f433`; deterministic apart from the names of the
  temporary directories; about 10 s). It imports my pairs unchanged from `check_fixes.py`.
- The other auditor's report was not opened. No git write command was run. Only this section and the two files above were added.

**Verdict: PASS**

The revision consists of exactly the 15 replacements listed in `STATUS.md`. My fixes are applied verbatim, none of the 15 changes
introduces an error or overclaim, and the build is clean. One optional consistency fix, C1 below, concerns the marker on a citation
added by the revision. C2 is an older item of the same kind.

### (a) My fixes are applied correctly

- R1 is applied in its one-edit form R1-alt (line 481), and R2(a)–(d) (lines 501 and 582) are applied verbatim. So are the optional
  O2 (line 2787), O3 (line 315), O4 (line 2721), O5 (line 547), O6 (line 2773) and O7 (line 2791).
- For each of these eleven pairs, the Old string occurs exactly once in the pre-revision source when it is applied, and the New
  string occurs exactly once in the revised `main.tex` (`check_rev1_output.txt`, part 2).
- With R1-alt, R1(a), R1(b) and O1 are not needed:
  - Proposition WI (line 494), the † list (line 545) and Theorem T* (line 508) are all in §1.9, whose standing assumption now
    includes $\nu\ne0$;
  - Section 14 has the same standing assumption (line 2445);
  - line 121, which restates WI in §1.2, now says "nonzero" (change (7) below);
  - "$\nu\ne0$" in the second statement of V* (line 530) is now redundant, as expected.
- O8 (the letter $S$) was not adopted. It was optional.
- Each sentence reads correctly in context.
  - At line 501, the new † sentence ends the paragraph after WI.
  - At line 582, the three edits make the passage consistent: WI was confirmed by both checks for intervals whose endpoints have
    finite upper density or are screened by a gap, and by the audit only in its stated generality, with a pointer to §1.9.

### (b) None of the 15 changes introduces an error or overclaim

- The revision changes 11 lines: 121, 315, 481, 501, 547, 582, 2721, 2773, 2787, 2791 and 2847.
- Applying the 15 replacements of `STATUS.md`, in its numbering, to the pre-revision source reproduces the revised `main.tex` byte
  for byte (part 2). So there are no other changes.
- My eleven pairs are justified in the audit above (R1, R2, O2–O7).

The other auditor's four changes were each checked:

- **(7) Line 121.** The new text is "every nonzero $k$-reflectionless measure that is not a single atom satisfies an integrated form
  of this identity … (Proposition WI); for a single atom such an identity holds trivially".
  - The first part is WI as now stated.
  - The second part is right. For $\nu=w\delta_p$, every point is admissible, since $k(0)=0$. If $p\notin\Omega$, both sides of
    (eq:WIdentity) vanish. If $p\in\Omega$, the double integral in (eq:Gamma) vanishes and
    $W^\Omega(p)=-w\,k(-p)\mathbf 1_{\{|p|>1\}}$. So $\Gamma_\Omega(g)=c\int_\Omega g\,d\nu$ with
    $c=w\,k(p)\mathbf 1_{\{|p|>1\}}=W_\nu(p)$, the same constant for every window.
  - This is what "Not adopted, correctly" above relied on. The sentence now says it explicitly, and it agrees with R1-alt.
- **(8) Line 582.** "including the exact defect of Lemma 14.11" replaces "including the exact defect $\Theta g(0)$".
  - The 126 cases include $(A,B)=(0,1)$ and $(2,1)$. For these, the defect $A^2\Theta g(0)$ of Lemma 14.11 is $0$ and
    $4\Theta g(0)$.
  - The new wording is right for all cases, and it agrees with O7 in Remark 14.28(a).
  - Lemma 14.11 carries †, but this citation needs no marker. It is in §1.12, which records what each check did, and it describes a
    numerical test. The same sentence already cited Lemmas 14.5 and 14.11 without a marker.
- **(10) Line 2791.** "$g=1$, and in some cases also $g(t)=t$ and $g(t)=t^2$ (item~(r))" replaces "$g\in\{1,t,t^2\}$".
  - This matches item (r) (line 2942) and the stored output read in §8 above.
  - $g=1$ is used on all six windows, for five pairs $(A,B)$ and three values of $\beta$ (90 cases).
  - $g=t$ and $g=t^2$ are used on the first, second and fourth windows for $(A,B)\in\{(1,0),(1,1)\}$ (36 cases), so there are 126
    cases in all.
  - The old wording suggested all three functions in every case.
- **(11) Line 2847.** "the field is known to be constant $\nu$-almost everywhere only off $A'$ (Remark 14.17), but" replaces "the
  field need not be constant $\nu$-almost everywhere, but".
  - The old wording suggested a known failure, which the paper does not have.
  - The new wording states exactly Remark 14.17: $W_\nu=c$ $\nu$-almost everywhere on $\mathbb R\setminus A'$. It agrees with line
    545 ("can fail only on $A'$") and with (H1-loc). The content is right.
  - Remark 14.17 carries † (line 2698), but the new citation has no marker, while the same sentence writes "\onepass\ Remark 14.21".
  - I do not count this as an overclaim, for two reasons:
    - the cited remark carries † where it is stated;
    - Section 15 already cited marked statements without a marker at seven places before the revision (part 3).
  - Two of those seven places mix a marked and an unmarked citation within one sentence, as here:
    - at line 2810, Proposition 12.5 has no marker and Proposition 12.6 has one;
    - at line 2828, Theorem 11.21 has no marker and Corollaries X″ and 14.20 have one.
  - The other five are at line 2810 (Theorem X′ and Corollary X″), line 2816 (Lemma 14.26), and lines 2853 and 2939 (Theorem 11.21).
  - Correction to §4 above, on "lines 2847, 2853 and 2871 carry … the † markers correctly":
    - that statement covers the markers present;
    - line 2853 also cites † Theorem 11.21 without a marker, as it did in version 6;
    - the unmarked citation of † Lemma 14.26 at line 2816, in a passage added in version 7, should have been an optional item there.

Optional, for consistency with the rest of the sentence and with the rule at line 584. Each Old occurs exactly once in the revised
`main.tex`. With both applied, the build is equally clean: 0 errors, 0 warnings, 0 boxes, 86 pages (part 6).

- C1 (from revision 1):
  - Old (line 2847): `only off $A'$ (Remark~\ref{rem:FEfield}), but`
  - New: `only off $A'$ (\onepass\ Remark~\ref{rem:FEfield}), but`
- C2 (older, not from revision 1):
  - Old (line 2816): `by Lemma~\ref{lem:Asecond}, the two forms are equivalent`
  - New: `by \onepass\ Lemma~\ref{lem:Asecond}, the two forms are equivalent`

Formalities of the added text:

- It contains no company, AI or product names and no URLs. Part 4 lists the capitalized words of all New strings.
- The acknowledgment line (line 2946) is unchanged and occurs once.
- The author line is unchanged.

### (c) The build is clean

- Four pdflatex passes were run in the fresh directory `/tmp/audit2_v7_rev1_revised_8_aj8b8l`, with
  `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`. All four passes exited with code 0.
- 0 errors, 0 LaTeX, package or pdfTeX warnings, 0 undefined references or citations, and 0 overfull or underfull boxes.
- No "??" appears in the pdftotext output. The PDF has 86 pages, and `main.aux` and `main.out` were unchanged by the fourth pass.
- The rebuilt PDF has md5 `0786e93f6478e2487e9b0a417ccc0cbf`, identical to the committed `main.pdf`.
- pdfinfo shows Author 'Curated by Paata Ivanisvili', with Creator and Producer empty.
