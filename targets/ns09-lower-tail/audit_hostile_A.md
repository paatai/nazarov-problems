Curated by Paata Ivanisvili

# N095 / `ns09-lower-tail`: hostile audit A of `constructor_A.md`

STATUS (08:54 PT, Mon Dec 21 2026): COMPLETE.

Audited files: `targets/ns09-lower-tail/constructor_A.md` (md5 98063993a2f9aba19e4efbe9e54b5611, 782 lines) and
`targets/ns09-lower-tail/code_A/lemmaK_check.py` (md5 25101894873f2b4584ce7422ab617142, 38 lines; rerun here, output reproduced
to all printed digits). Verdict scale: VALID / VALID WITH FIXES / GAP (missing step named) / INVALID (failing step or counterexample).
Constants are not chased; constant slips are listed only as optional remarks.

**Bottom line.** No claim is INVALID, and after the fixes below no GAP remains.

* VALID: Lemmas 2.2–3.4, Theorem 1, Proposition 2(a)–(d) and Theorem 3.
* VALID WITH FIXES: Lemma K, Remark 7.4 and Theorem 4(a). The fixes are small and local.
* Theorem 4(b) is correct modulo the Kac–Rice inequality (KR), and (KR) holds:
  * for $C^3$ paths it is Theorem 6.2 of Azaïs–Wschebor with Proposition 6.5(a);
  * for $C^2$ paths a short argument replaces it (Sard's theorem for the Gauss map, then Fatou's lemma; §4.7).
  * So (b) and the monochromatic-wave consequence can carry [proved] once the fix is written in.
* Verdicts V1, V8 and V11 are VALID: the lower-tail inequalities of items (1), (8) and (11) are reproved completely.
* Literature: the lower-deviation step of NS09 without an exceptional set, for fields that are not eigenfunction fields in
  $m\ge2$, was not found in print, so it is NEW AS FAR AS WE CAN TELL. Two qualifications:
  * it is a routine adaptation of NS09, and the project already used it for item (13);
  * Lemma K is a standard mean-value estimate and must not be credited as new.
* "No decay of correlations" must go from every credit sentence: (CM) forces a bounded spectral density, hence square-integrable
  correlations.

Required fixes: F1–F9. Optional remarks: R1–R11.

## 0. Scope and reading record

Read in the repository:

* `targets/ROLES.md` and `targets/ns09-lower-tail/AUDIT.md`;
* `constructor_A.md`, in full;
* `code_A/lemmaK_check.py` (rerun);
* the N095 sheet: statement, items (1)–(14), proof notes and credit paragraph;
* `targets/trig-lower-tail/blind_reconstruction_A.md`, §4 (proof of Y2 and Remarks (1)–(4)) and the caveat of §7, a verified
  record that the task allows.

Not opened:

* any `blind_*` file or `code_blind_A/` in this target, including `blind_statements_A.md`;
* the in-flight folders;
* `STATE.md`, `PROGRESS.md` and `targets/*_PASS_CANDIDATES.md`.

Third-party material is kept only in `/tmp/ns09audit/`, outside the repository:

* arXiv sources: NS09 (0706.2409), NS16 (1507.02017), BMW19 (1901.09000), Lakshmi Priya (2012.10302) and McAuley (2601.04002);
* page texts: Aguirre–Nguyen–Wang (2402.08773, "ANW25"), Beliaev–McAuley–Muirhead (2303.07823, version dated 2026), Sodin's
  *Lectures on random nodal portraits*, Ch. 6 of Azaïs–Wschebor, *Level Sets and Extrema of Random Processes and Fields* (2009),
  and Welschinger's survey *Topology of random real hypersurfaces* (Rev. Colombiana Mat. 49 (2015) 139–160).

## 1. Verdict table (every claim of the ledger, plus §9)

| id | claim | constructor's tag | verdict | see |
|----|-------|-------------------|---------|-----|
| L1 | Lemma 2.2 (witnesses: finiteness, monotonicity, persistence) | proved | **VALID** | §4.1 |
| L2 | Lemma 2.3 (lower semicontinuity) | proved | **VALID** | §4.1 |
| L3 | Lemma 2.4 (recovery $S^\mu_U\uparrow N$) | proved | **VALID** | §4.1 |
| L4 | Lemma 3.1 (Hölder Bulinskaya, $\beta(m+1)>m$) | proved | **VALID** | §4.2, R5 |
| L5 | Lemma 3.2 (measurability) | proved | **VALID** | §4.2 |
| — | Lemma 3.3 (isoperimetry in the Cameron–Martin space of $F\vert_D$) | proved | **VALID** | §4.2 |
| L6 | Lemma 3.4 (i)–(iii) ($\nu=\lim=\sup$, $\nu^\sharp=\nu$, $\nu(0)=\nu_{NS}$) | proved | **VALID** | §4.2, R1, R7 |
| T1 | **Theorem 1** (criterion; every level, every $S$; $c$ independent of $S$) | proved | **VALID** | §4.3 |
| P2a | $q^\sharp_1\in L^1\Rightarrow$ (CM) | proved | **VALID** | §4.4, R4 |
| P2b | amalgam density $\Rightarrow$ (CM) | proved | **VALID** | §4.4 |
| P2c | (CM) $\Rightarrow$ density $\le(2\pi)^{-m}C_{CM}$ | proved | **VALID** | §4.4 |
| P2d | bounded density $\not\Rightarrow$ (CM) | proved | **VALID** (numerics agree) | §4.4, §5, R6 |
| V1 | lower tail of item (1) reproved | proved | **VALID** | §4.4, F3, F6 |
| V11 | lower tail of item (11) reproved, every level | proved | **VALID** | §4.4, F3 |
| — | $L^1$ law of large numbers from Theorem 1 once $\nu(\ell)<\infty$ | proved | **VALID** | §4.4 |
| LK | **Lemma K** | proved | **VALID WITH FIX** | F1, §4.5 |
| N1 | Lemma K numerics | numerical | reproduced; independent worst-case numerics agree | §5 |
| T3 | **Theorem 3** (Kostlan, every $m$, level, open $U$) | proved | **VALID** | §4.5, R2 |
| V8 | lower tail of item (8) reproved | proved | **VALID** | §4.5 |
| R7.3 | trigonometric ensembles | heuristic | correctly tagged | — |
| R7.4 | band-limited limit fields of BMW19, $\alpha<1$ | proved | **VALID WITH FIX** (domains vs components) | F2, §4.6 |
| R7.5 | ensembles $\Phi_T$ on manifolds | conditional | correctly tagged; last sentence unsupported | F9 |
| L8 | Lemmas 8.1, 8.2 | proved | **VALID** | §4.7, R2 |
| T4a | **Theorem 4(a)** | proved | **VALID WITH FIX** | F4 |
| T4b | **Theorem 4(b)** | conditional on (KR) | **VALID WITH FIX**; conditional tag removable | F5, §4.7 |
| T4c | Theorem 4(c), $m=1$ | heuristic | correctly tagged | — |
| MRW | monochromatic wave, lower tail $\ge e^{-CR^{d-1}}$ | conditional on (KR) | **VALID WITH FIX** (via F5(A); the field is analytic) | F5 |
| — | "Consistency and gaps" bullets of §8 | proved | **VALID** | §4.7 |
| LIT | §6 literature verdict | — | **AGREE**, with two qualifications | §6, F6, F7 |
| §9.1 | verdicts on items (1), (8), (11) | — | **AGREE** | §7 |
| §9.2 | credit sentences for (1), (8), (11) | — | **ACCEPTABLE WITH CHANGES** (replacement text in §7) | F3, F6, F7 |
| §9.3 | remark for the paper's introduction | — | **ACCEPTABLE WITH CHANGES** (replacement text in §7) | F6 |
| §9.4 | sheet text (15)–(17) and its credit | — | **ACCEPTABLE WITH CHANGES** (replacement text in §7) | F2, F5, F7, F8 |

## 2. Required fixes

**F1 (Lemma K, step (iii); the volume comparison).** The proof uses
$(\frac2\pi)^{m-1}\frac{s^m}m\le\operatorname{vol}B(x,s)/\lvert\mathbb S^{m-1}\rvert\le\frac{s^m}m$ for $s\le\pi$, applied to
$s=\rho'/\sqrt n$.

* The lower bound fails for $s\in(\frac\pi2,\pi]$ when $m\ge2$. For $m=2$, $s=\pi$: the left side is $\pi$, the middle is $2$.
* Fix: use the lower bound only for $s\le\pi/2$. If $\rho'/\sqrt n>\pi/2$, two disjoint open geodesic balls of radius $>\pi/2$
  cannot exist, since any two centres are at distance $\le\pi$. So at most one ball occurs, and $1\le N_0$.
* The statement of Lemma K is unchanged.

**F2 (Remark 7.4 and sheet text (15): BMW19 count nodal domains).** BMW19's $\mathcal N(F;R)$ is the number of **nodal domains**
(components of $\R^d\setminus Z(F)$) lying in $B(R)$, and their $c_{NS}(\rho)$ is the constant for domains (BMW19, §1.2 and
Definition 1.4). Theorem 1 counts **components of the zero set**. Two steps are missing from "(1.11) in exponential form":

* (i) *$N(F;B(R))\le\mathcal N(F;R)$.*
  * The zero set is regular almost surely (Lemma 3.1).
  * Every component $\Sigma\subset B(R)$ is a compact connected $C^1$ hypersurface. Let $D_\Sigma$ be the nodal domain adjacent
    to $\Sigma$ from inside. Then $D_\Sigma\subset\operatorname{int}\Sigma\subset\operatorname{conv}\Sigma\subset B(R)$.
  * $\Sigma\mapsto D_\Sigma$ is injective. Suppose $D_\Sigma=D_{\Sigma'}$ with $\Sigma\ne\Sigma'$.
    * Then $\Sigma'\subset\partial D_\Sigma\subset\operatorname{int}\Sigma\cup\Sigma$, so $\Sigma'\subset\operatorname{int}\Sigma$.
      By symmetry $\Sigma\subset\operatorname{int}\Sigma'$.
    * From $\Sigma'\subset\operatorname{int}\Sigma$: the connected unbounded set $\R^d\setminus\operatorname{int}\Sigma$ misses
      $\Sigma'$, so it lies in $\operatorname{ext}\Sigma'$, i.e. $\operatorname{int}\Sigma'\subset\operatorname{int}\Sigma$.
    * Hence $\Sigma\subset\operatorname{int}\Sigma'\subset\operatorname{int}\Sigma$, which is absurd.
* (ii) *The two Nazarov–Sodin constants agree.*
  * Every bounded nodal domain $D$ equals $D_\Sigma$ for a component $\Sigma\subset\partial D$ of $Z(F)$ that borders the
    unbounded component of $\R^d\setminus\bar D$. Then $\Sigma\subset\bar D$.
  * So $\mathcal N(F;R)\le N(F;B(R+1))$. With (i), $\E\mathcal N(F;R)/\operatorname{vol}B(R)\to\nu(0)=\nu_{NS}$, i.e. BMW19's
    $c_{NS}(\rho)$ equals $\nu(0)$.
* Then Theorem 1 with $S=B(0,1)$, $\ell=0$ and $\kappa=\nu(0)-\varepsilon$ gives
  $\P\{\mathcal N(F;R)<(c_{NS}-\varepsilon)\operatorname{vol}B(R)\}\le\P\{N(F;B(R))<\kappa\operatorname{vol}B(R)\}\le e^{-c\operatorname{vol}B(R)}$.
* BMW19's own "$(\rho4)$" means $c_{NS}(\rho)>0$, not NS16's condition. It follows from $\nu(0)>0$ (Majer's criterion, as in
  Remark 7.4) and the equality of the two constants.
* Remark 7.4 and (15) should say "number of nodal domains" when they quote BMW19.

**F3 (§5.1 "under weaker hypotheses", V1/V11, and the §9.2 sentence for (11)).**

* Under the weaker hypotheses ($q^\sharp_1\in L^1$ or an amalgam density, together with $(\rho1')$ and $(\rho3)$), the proof gives
  $\P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\le e^{-c\operatorname{vol}(RS)}$ for every $\kappa<\nu(\ell)\in[0,\infty]$.
* It does **not** give $0<\nu(\ell)<\infty$:
  * finiteness uses NS16's moment bound for critical points, which needs $(\rho1)$, i.e. $C^{2-}$ paths;
  * positivity at level $\ell$ uses NS16's argument.
* So item (11)'s inequality "with $\nu(\ell)-\varepsilon$" is reproved under the weaker hypotheses only in the form
  "$\kappa<\nu(\ell)$".
* (W3) must be kept (it gives $(\rho3)$).
* The phrase "a spectral density in $W(L^\infty,\ell^1)$ with no kernel decay at all (e.g. … covariances decay like
  $\lvert x\rvert^{-(m+1)/2}$)" contradicts itself. Write "with covariance decaying only like $\lvert x\rvert^{-(m+1)/2}$, which is
  not integrable".

**F4 (Theorem 4(a)).**

* (i) With $r=1/(8\rho_SR)$, $\lambda\in B_{2r}(0)$ and $x\in R\bar S$, one has $\lvert\lambda\cdot x\rvert\le\frac14$, not
  $\frac18$. The next clause, $h_0\ge\cos\frac14>0.96$, is the correct consequence, so only the typo changes.
* (ii) "for any $\varepsilon\in(0,\nu]$" must read "$\varepsilon\in(0,\nu)$, $\nu>0$". For $\varepsilon=\nu$ the event
  $\{N<0\}$ is empty and the exponential bound holds trivially.

**F5 (Theorem 4(b): the step (KR); also the monochromatic-wave consequence).** Replace the conditional step by one of the
following two routes.

* (A) *Assume $C^3$ paths* (e.g. $\int\lvert\lambda\rvert^{6+\delta}d\rho<\infty$; the monochromatic wave is analytic).
  * Then $Y=(G,\partial_2G,\dots,\partial_mG)$ has $C^2$ paths. $Y(x)$ is non-degenerate with a covariance independent of $x$
    (block-diagonal: $F(x)\perp\nabla F(x)$, and $(\rho3)$), so its density is bounded uniformly in $x$ and in the level.
  * Azaïs–Wschebor (2009), Theorem 6.2, has hypotheses:
    * (i) $Y$ is Gaussian (non-centred is allowed; $h$ is deterministic and smooth);
    * (ii) $C^1$ paths;
    * (iii) $\operatorname{Var}Y(t)\succ0$;
    * (iv) $\P\{\exists t\in U:Y(t)=0,\det Y'(t)=0\}=0$.
  * Hypothesis (iv) is supplied by their Proposition 6.5(a): $C^2$ paths plus a density of $Y(t)$ bounded near $0$.
  * Together these give (KR) **with equality**, for every Borel $B\subset U$, $U$ an open neighbourhood of $R\bar S$. Checked
    against the book's text, Ch. 6, pp. 163–164 and 169.
* (B) *Keep $C^2$ paths*: use Sard on the Gauss map plus a Fatou form of Kac–Rice for non-degenerate zeros, written out in §4.7.
* With either route, (b) can be tagged [proved]. The monochromatic-wave consequence becomes [proved] via (A).
* Either route has to be written into the target file before the sheet records (17)(b).

**F6 ("no decay of correlations": Theorem 1's remark, §6.3, the §9.2 sentence for (1), and §9.3).**

* (CM) implies a bounded spectral density (Proposition 2(c)), hence $K\in L^2(\R^m)$ by Plancherel.
* So the criterion does force (an averaged form of) decay of correlations. For item (1) the fields even have
  $\lvert K(x)\rvert\lesssim\lvert x\rvert^{-\beta}$ with $\beta>2$.
* In every credit text, replace "no decay of correlations" by: "no mixing, no finite-range approximation and no rate of decay of
  correlations (the condition forces a bounded spectral density, hence square-integrable correlations; the band-limited examples
  have correlations decaying only like $\lvert x\rvert^{-(m+1)/2}$)".
* Theorem 1's remark ("No decay of correlations … is used") is literally true of the proof. It should still add "but (CM) implies
  $K\in L^2$", so that it is not read as covering non-decaying correlations.

**F7 (credit for Lemma K: §9.4, last paragraph; also the closing sentence of V8).**

* Lemma K is the mean-value inequality at scale $n^{-1/2}$ for Bombieri (Fubini–Study) normalized polynomials, summed over
  separated cells.
* This is a standard tool in the Kostlan literature. For example, Gayet and Welschinger control
  $\sup_{B(0,R/\sqrt d)}\lvert\sigma\rvert^2$ by the $L^2$ norm on $B(0,2R/\sqrt d)$ through exactly this mean-value inequality:
  Proposition 2.8 and its proof in Welschinger's 2015 survey, checked.
* Remove "the uniform Fock-space bound for Kostlan's ensemble" from the list of new items and call it "a standard mean-value
  inequality". Its Fock-space proof in the file is correct (after F1).

**F8 (sheet text (15)–(17) in §9.4).**

* (15): "$\nu(\ell)=\sup_t\dots<\infty$" reads as if finiteness were assumed or automatic, and under $(\rho1')$ alone it is not
  known. State instead:
  * $\nu(\ell)\in[0,\infty]$;
  * "for every $\kappa<\nu(\ell)$";
  * $R_0=R_0(\kappa,\ell,F,S)$ and $c=c(\kappa,\ell,F)$, with $c$ not depending on $S$;
  * the BMW19 sentence as in F2.
* (16): define $N(f_n-\ell;U)$ (components contained in $U$) and write $n_0=n_0(\kappa,\ell,m,U)$.
* (17)(b): per F5, either "$C^3$ paths" or $C^2$ with route (B) recorded in the target file.
* Replacement texts are in §7.

**F9 (last sentence of Remark 7.5).** "On $\mathbb S^d$ and $\mathbb T^d$ both inputs are classical" has no checked reference in
the file. Either give exact references, or delete the sentence. It must not enter sheet or credit text; Remark 7.5 stays
[conditional].

## 3. Optional remarks

* **R1.** Lemma 3.4(iii) has a one-line proof. NS16's Theorem 1 holds for every bounded open convex $S\ni0$, including the cube
  $S=(-\frac12,\frac12)^m$, so $\E N(F;\Lambda_t)/t^m\to\nu_{NS}$ directly. The sandwich over balls is not needed.
* **R2 (constant slips; no effect on any statement).**
  * Theorem 3, Step 5: $c=s_0^2/(16T^m)$, not $/8$, given $n_cT^m\ge\frac12\operatorname{vol}(U)n^{m/2}$.
  * Theorem 4(b), proof of $(\ast)$: per period of $\cos$, the set $\{\lvert\cos\Theta\rvert<\tau\}$ has $\Theta$-length
    $4\arcsin\tau\le2\pi\tau$, not $\pi\tau$.
  * Lemma 8.2(ii): $h_0\ge\cos(2r\lvert x\rvert)$ holds only for $2r\lvert x\rvert\le\pi$. Every use has $2r\lvert x\rvert\le\frac14$.
* **R3.** In the Šura-Bura parenthesis of §1, "$\bar U\subset\operatorname{int}D$" can be weakened to $U\subset D$: an open
  $U\subset D$ lies in $\operatorname{int}D$, which is all the argument uses.
* **R4.** Proposition 2(a): take $q$ continuous (true under (W1$_m$)) or define $q^\sharp$ with an essential supremum. Then
  $q^\sharp$ is measurable and $h=q*\Phi$ is defined everywhere.
* **R5.** Lemma 3.1: the step "Kolmogorov–Chentsov gives a $C^1$ version" deserves a citation for the derivative field (mean-square
  derivative, a Hölder version of it, and identification with the pathwise derivative). NS16's Appendix A covers only $(\rho1)$.
  The Bulinskaya part, with exponent count $\beta(m+1)-m>0$ for $\beta\in(\frac m{m+1},\alpha)$, is correct as written.
* **R6.** Proposition 2(d) says "(CM) sits strictly between 'bounded spectral density' and the amalgam condition". Only the first
  strict inclusion is proved. Whether (CM) is strictly weaker than the amalgam condition is not shown, so say so or drop "strictly".
* **R7.** $\nu(\ell)$ is defined through $\E N(F-\ell;\Lambda_t)$. Without $(\rho1')$ and $(\rho3)$ this needs an outer expectation.
  Alternatively state Theorem 1 only through $\nu^\sharp$, as the theorem in fact does.
* **R8.** Theorem 4(b) applies "Lemma 3.2 to $F+h$". Lemma 3.2 is stated for $F-\ell$, but its proof applies verbatim to
  $F+h$ for smooth $h\in H$: the density bound for $(G,\nabla G)(x)$ is unchanged by the shift.
* **R9.** Theorem 1, Remark (b).
  * The abstract scale-dependent statement is correct. Run Step 3 with $\sum_j\sup_{\bar Q_j}\lvert h\rvert^2\le C(\Omega)\|h\|_H^2$
    and $r^2=s^2n/C(\Omega)$, $s^2=\eta T^m\mu^2/(4M)$. This gives $M\lvert B\rvert\le n\eta T^m/4$ and exponent
    $r^2/8=s^2n/(8C(\Omega))$, provided the per-tile mean bound of Step 1, and hence $p_0$, is uniform over the tiles.
  * The follow-up `longrange-lower-tail` relies on this form, and it must still check that uniformity in its own setting.
  * The two eigenfunction speeds ($n$ and $R$) are correctly tagged as consistency checks, not re-proofs.
* **R10.** The constructor's screen of works citing NS09 through a citation-index service could not be repeated today (rate
  limits). The arXiv-API and web searches of §6 found nothing that contradicts §6.
* **R11.** Item (13)'s blind reconstruction already contains, in its unaudited Remark (4), the $\R^m$ version of Theorem 1 for a
  bounded compactly supported spectral density. The credit text could mention that the route was first noticed there; §9.2
  already says "as we noticed after (1) and (11) were verified".

## 4. Detailed checks

### 4.1 The witness count: Lemmas 2.2–2.4

* **Lemma 2.2(ii)** (persistence). The component $C$ of $Z(g+h)$ through a zero in $V$ is connected, meets $V$ and misses
  $\partial V$, where $\lvert g+h\rvert\ge\lvert g\rvert-\mu>0$. So $C$ lies in $V\cup(\R^m\setminus\bar V)$, two disjoint open
  sets, and hence $C\subset V$. Disjoint witnesses give distinct components. Correct; it uses no smoothness of $g$ or $h$.
* **Lemma 2.2(i)** (finiteness). Every witness contains a zero $x_V$ of $g$, since $g$ takes values $>\mu$ and $<-\mu$ on the
  connected set $V$. If $B(x_V,\delta)\not\subset V$, the segment to a point outside $V$ meets $\partial V$ within distance
  $\delta$, where $\lvert g\rvert\le\omega(\delta)\le\mu$, contradicting (w1). Correct.
* **Lemma 2.3.** For a fixed family of disjoint connected open sets, the witness conditions are open in the sup norm ($\partial V_i$
  is compact and non-empty). $\{S^\mu_U\ge n\}$ is a union of open sets, so it is open; no countability is needed. Truncation and
  finite sums preserve lower semicontinuity. Correct.
* **Lemma 2.4.** Checked:
  * the choice of $d$ (the subsequence argument);
  * $2\mu_0>0$, a minimum over a compact set where $g\ne0$;
  * boundary points of $V_i$ satisfy $\lvert g\rvert\ge2\mu_0$;
  * the maximum principle step: $z\in\partial V_i$ because $\nabla g\ne0$ on $C_{i,d}\supset\bar V_i$, and $g(z)\ge0$, hence
    $g(z)\ge2\mu_0$ and some $x_+\in V_i$ has $g(x_+)>\mu$.
  The conclusion $S^\mu_U\uparrow N$ (including $\infty$) follows from Lemma 2.2 and monotonicity. Correct.

### 4.2 Probabilistic lemmas: Lemmas 3.1–3.4

* **Lemma 3.1.**
  * $1-\cos t\le\min(2,t^2/2)\le2\lvert t\rvert^{2\alpha}$ for $\alpha\le1$, which gives the increment bound.
  * The Bulinskaya count is correct: $\delta^{-m}$ cubes, each with probability $\lesssim p_*L^{m+1}\delta^{\beta(m+1)}$, so the
    total is $\lesssim\delta^{\beta(m+1)-m}\to0$ exactly when $\beta>\frac m{m+1}$.
  * The density of $(F-\ell,\nabla F)(x)$ is bounded uniformly in $x$, since $F(x)\perp\nabla F(x)$ and $(\rho3)$ holds.
  * Only the regularity citation is thin (R5).
* **Lemma 3.2.** Lemmas 3.1 and 2.4 give $N=\lim_\mu S^\mu$ almost surely. Correct.
* **Lemma 3.3.**
  * The law of $F\vert_D$ is a centred Gaussian Radon measure on the separable space $C(D)$.
  * Its Cameron–Martin space is the restricted RKHS with the quotient norm (Aronszajn's restriction theorem).
  * The Borell / Sudakov–Tsirelson inequality holds with inner measure.
  * In Theorem 1, $A$ is open, so $A+rU_{H_D}=\bigcup_{\lVert h\rVert\le r}(A+h)$ is open and the inner measure is not even needed.
  * Correct.
* **Lemma 3.4.**
  * (i) Superadditivity over $\lfloor t'/t\rfloor^m$ disjoint subcubes; witnesses in subcubes are witnesses in the big cube. Correct.
  * (ii) Monotone convergence along $\mu\downarrow0$. Correct.
  * (iii) Correct; R1 gives a shorter route.

### 4.3 Theorem 1

Every step was checked. Constants are recorded only to confirm that $c$ does not depend on $S$.

* **Step 1.** Replace $T$ by $kT$ using superadditivity of $S^\mu$; choose the truncation $M$ by monotone convergence. Correct.
* **Step 2 (tiles).** For $y\in(1-\theta)RS$, convexity gives $y+\theta RB(0,r_S)\subset RS$ and $\theta Rr_S=2\sqrt mT$.
  * Every closed tile through $y$ (diameter $\sqrt mT$) lies in $RS$, so $(1-\theta)^m\operatorname{vol}(RS)\le nT^m$.
  * Reverse Markov: $\E\Sigma\le a+nM\,\P(\Sigma\ge a)$ with $\E\Sigma\ge n(\kappa+\eta)T^m$ gives $p_0=\eta T^m/(2M)$.
  * $A$ is open (Lemma 2.3 and integrality of $\Sigma$). Correct.
* **Step 3 (persistence on most tiles).**
  * For $T\ge1$, each closed unit cube $k+[0,1]^m$ meets at most $3^m$ closed tiles (in each coordinate, a unit interval meets at
    most three closed intervals of length $T\ge1$). Hence
    $\sum_j\sup_{\bar Q_j}\lvert h\rvert^2\le3^m\sum_k\sup_{k+[0,1]^m}\lvert\tilde h\rvert^2\le3^mC_{CM}r^2$.
  * Lemma 2.2(ii) applies on every tile with $\sup_{\bar Q_j}\lvert h\rvert\le\mu$.
  * Write $\sum_{J\setminus B}\min(S^\mu,M)\ge\Sigma(f)-M\lvert B\rvert$. With $r^2=s^2n$ and
    $s^2=\eta T^m\mu^2/(4\cdot3^mC_{CM}M)$ one gets $M\lvert B\rvert\le n\eta T^m/4$.
  * Correct.
* **Step 4 (isoperimetry).**
  * The event is contained in $\{F\vert_D\notin A+rU_{H_D}\}$.
  * $1-\gamma_*(A+rU)\le\bar\Phi(r-a_0)$ with $a_0=-\Phi^{-1}(p_0)$.
  * For $r\ge2a_0$: $(r-a_0)^2/2\ge r^2/8$ (also when $a_0<0$).
  * Then $r^2/8=s^2n/8\ge s^2\operatorname{vol}(RS)/(16T^m)$.
  * So $c=\eta\mu^2/(64\cdot3^mC_{CM}M)$ depends only on $(\kappa,\ell,F)$, through $\eta,T,\mu,M$. $R_0$ depends on $S$ through
    $r_S$ (in $\theta$) and $\operatorname{vol}(S)$ (through $r\ge2a_0$).
  * Outer probability is used correctly. "If $\kappa\le0$ the event is empty" is right.
* **Remarks (a)–(c) after Theorem 1.**
  * (a) matches NS09 §4. Verified against the source: Lemma 4.1 is the exceptional-set lemma, Claim 2.2 the mean-value
    inequality, Claim 2.11 Lévy concentration.
  * (b) is an honest consistency check (R9).
  * (c) is trivial.
  * The sentence "No decay of correlations … is used" is literally true of the proof but needs the qualification of F6.

**Verdict on Theorem 1: VALID.** (CM) holds for item (1)'s and item (11)'s fields (Proposition 2(a)), the field is continuous,
and Theorem 1 gives exactly the lower-tail inequality, at every level, with $c$ independent of $S$.

### 4.4 Proposition 2 and §5.1

* **(a)**
  * $\lvert h(x)\rvert^2\le\|q\|_1\int\lvert q(x-y)\rvert\lvert\Phi(y)\rvert^2dy$ (Cauchy–Schwarz).
  * For $x\in\bar Q_k$: $\lvert q(x-y)\rvert\le q^\sharp_{\sqrt m}(k-y)\le\inf_{(k-y)+[0,1]^m}q^\sharp_{2\sqrt m}$, on disjoint cubes.
  * The Cameron–Martin norm of $q*W$ is $\min\|\Phi\|_2$ over representations $h=q*\Phi$.
  * Correct (R4).
* **(b)**
  * Reproducing $u_j=u_j*\varphi$ is legitimate: $\operatorname{supp}\hat u_j\subset\pm[0,1]^m\subset[-1,2]^m$.
  * $\|u_j\|_2^2=(2\pi)^m\int_{P_j}\lvert g\rvert^2p^2\le(2\pi)^ms_j\int_{P_j}\lvert g\rvert^2p$.
  * Minkowski in $\ell^2(k)$ and Cauchy–Schwarz in $j$ give $(C\|p\|_W)^{1/2}\|g\|_{L^2(\rho)}$.
  * Correct.
* **(c)**
  * $\int\lvert h\rvert^2\le C_{CM}\|h\|_H^2$.
  * For symmetric bounded $E$, $h_{1_E}$ is the Fourier transform of $1_E\rho$ and lies in $L^2$, so $1_E\rho$ has an $L^2$ density.
  * Then $(2\pi)^m\int_Ep^2\le C_{CM}\rho(E)$ forces $p\le(2\pi)^{-m}C_{CM}$.
  * Correct.
* **(d)**
  * The blocks $E_k$ are disjoint, $p\le1$, all moments are finite, and $(\rho3)$ holds.
  * At the $\asymp r_k^{-m}$ points $x\in2\pi\Z^m$ with $\lvert x\rvert\le1/(10r_k)$: $h(x)\ge L_k^m\lvert B(0,r_k)\rvert$.
  * $\|h\|_H^2\le\rho(E_k)\asymp L_k^mr_k^m$, so the ratio is $\gtrsim L_k^m$.
  * Correct. The numerics of §5 show ratios growing linearly in $L$ for $m=1$ (slope about $1.14$).
* **§5.1 bookkeeping.**
  * (W2$_m$) gives $q^\sharp_1\in L^1$.
  * (W1$_m$) gives $(\rho1')$.
  * (W3) and $q\in L^1$ give $(\rho3)$.
  * $\nu(\ell)$ of item (11) equals that of Lemma 3.4.
  * V1/V11 are therefore correct as stated for (W1$_m$)–(W3).
  * The "weaker hypotheses" clause needs F3.
* **The $L^1$ law of large numbers.** $\E(X_t-\nu)^-\le\varepsilon+\nu\P\{X_t<\nu-\varepsilon\}$, and
  $\E\lvert X-\nu\rvert=\E(X-\nu)+2\E(X-\nu)^-$. Correct for cubes $\Lambda_t$, as stated. For general $S$ one also needs
  $\E N_S(R)/\operatorname{vol}(RS)\to\nu(\ell)$, which item (11) records separately.

### 4.5 Lemma K, Theorem 3, V8

* **Lemma K, step (i).**
  * $\lvert H\rvert^2=\lvert G\rvert^2e^{-\lvert z\rvert^2}e^{\lvert z-w\rvert^2}$; $\lvert H\rvert^2$ is subharmonic.
  * $e^{\lvert z-w\rvert^2}\le e$ on $B(w,1)$, and the unit ball in $\R^{2m+2}$ has volume $\pi^{m+1}/(m+1)!$.
  * Correct.
* **Step (ii).**
  * The arc of $\varphi$ with $z\in B(\sqrt ne^{i\varphi}x,1)$ has length $\le4\arcsin(1/\sqrt n)\le2\pi/\sqrt n$.
  * $\int\lvert P\rvert^2e^{-\lvert z\rvert^2}dA=\pi^{m+1}n!\,\mu_P$, and $n^{-n}e^n\le e\sqrt n/n!$.
  * Together these give $\lvert P(x)\rvert^2\le e^2(m+1)!\,\mu_P(\mathcal T(x))$. Correct.
* **Step (iii).**
  * $\lvert x-e^{i\theta}y\rvert^2=2-2\cos\theta\,(x\cdot y)$ for real unit vectors.
  * Chordal $\le(2+2\rho)/\sqrt n$, hence geodesic $\le\pi(1+\rho)/\sqrt n$.
  * The disjoint balls lie in two balls of radius $(\pi(1+\rho)+\rho')/\sqrt n$.
  * The upper volume bound $\int_0^s\sin^{m-1}\le s^m/m$ holds for all $s$. The lower bound needs $s\le\pi/2$ (F1).
* **Verdict on Lemma K:** VALID WITH FIX F1. The statement is unchanged.
* **Lemma K numerics.**
  * The constructor's script reproduces: Bombieri norms $5.0922,\ 10.0658,\ 20.0726,\ 40.1158$ and ratios $4.94\to5.01$.
  * My worst-case ascent (§5) gives lower bounds $\approx6.0$ ($m=1$) and $\approx16.4$ ($m=2$) for the best constant,
    far below $K\approx307$ and $2.5\cdot10^4$. They are stable in $n$, as Lemma K requires.
* **Theorem 3.**
  * *Step 1.* $F_{BF}$ satisfies $(\rho1')$ and $(\rho3)$.
  * *Step 2.*
    * The laws of $g_n^{x,E}$ do not depend on $(x,E)$, since $O(m+1)$ acts transitively on orthonormal frames.
    * The covariance $\cos^n(d_n)\to e^{-\lvert u-v\rvert^2/2}$ uniformly.
    * The increment bound $2(1-\cos^nd_n)\le n d_n^2$ gives tightness.
    * Portmanteau for the bounded lower semicontinuous functional applies (strict inequality at the limit, then large $n$).
  * *Step 3.*
    * Vitali covering.
    * Cell count $n_cT^mn^{-m/2}\ge(1-\eta_3)^2\operatorname{vol}(U)$.
    * Chart distortion: with $T=(1+\theta)T_0$ and $\delta'=\theta T_0/2$, $T-2\delta'=T_0$, and
      $\exp_{x_k}(O_k^{-1}\Lambda_{T_0}/\sqrt n)\subset Q$.
    * Witnesses are topological, so the chart, a homeomorphism onto an open subset of $Q$, maps witnesses to witnesses.
  * *Step 4.* $p_0=\eta T^m/M$.
  * *Step 5.*
    * Centres are separated by $\ge(\sin1)T/\sqrt n>0.8T/\sqrt n$ and lie at distance $\ge T/(2\sqrt n)$ from the patch boundary,
      so the balls $B(x_k,0.4T/\sqrt n)$ are pairwise disjoint and Lemma K applies.
    * $MKr^2/\mu^2=n_c\eta T^m/2$.
    * The final constant is $s_0^2/(16T^m)$ (R2).
  * **VALID.**
* **V8.** Theorem 3 with $U=\mathbb S^m$ and $\ell=0$ is item (8)'s lower tail, for every $m\ge1$. The list of what is not reproved
  (optimality statements, item (10)) is accurate. **VALID.** The sentence on Lemma K needs F7: "classical fact" is right, so it
  must not reappear as a new item in §9.4.

### 4.6 Remark 7.4: nodal domains vs components

Source check (BMW19, arXiv source in /tmp):

* $\mathcal N(F;R)$ is "the total number of nodal domains of $F$ lying entirely within a large ball $B(R)$".
* The nodal lower concentration property is $\P(\mathcal N(F;R)/\operatorname{vol}B(R)<c_{NS}(\rho)-\epsilon)=o(R^{-d})$.
* Their $(\rho4)$ is "$c_{NS}(\rho)>0$".
* For the band-limited limit field: "it is not known … whether the nodal lower concentration property (1.11) holds. We believe that
  [it] should hold for both $F$ and $\{\Phi_T\}_T$ for all $\alpha\in[0,1]$, in all dimensions $d\ge2$".

Remark 7.4 applies Theorem 1, which bounds components of $Z(F)$ in $RS$, and calls the result "(1.11) of BMW19". The bridge is F2.
Its proof:

* (i) $N(F;B(R))\le\mathcal N(F;R)$, via the injective map $\Sigma\mapsto D_\Sigma$.
  * It uses Jordan–Brouwer for the compact connected $C^1$ hypersurface $\Sigma$.
  * It uses $\operatorname{int}\Sigma\subset\operatorname{conv}\Sigma$: a point outside the convex hull reaches infinity along a ray
    that misses $\Sigma$.
* (ii) $\mathcal N(F;R)\le N(F;B(R+1))$, via $D\mapsto\Sigma_D$. Here $\Sigma_D$ is the component of $\partial D$ facing the
  unbounded component $W$ of $\R^d\setminus\bar D$:
  * near a point $p\in\partial W$ one side of $Z$ lies in $D$ and the other in $W$;
  * the adjacent components are locally constant along the connected $\Sigma_D$, so $\Sigma_D\subset\partial D\subset\bar D$;
  * $W\subset\operatorname{ext}\Sigma_D$, hence $D\subset\operatorname{int}\Sigma_D$ and $D=D_{\Sigma_D}$.

Hence both constants equal $\nu(0)=\nu_{NS}$, and the exponential bound for components implies the one for domains. With F2,
Remark 7.4 is **VALID**. It settles BMW19's question for the limit fields $F_\alpha$, $0\le\alpha<1$, in every $d\ge2$, at every
level, with an exponential bound.

### 4.7 Theorem 4

* **Lemma 8.1** (Cauchy–Schwarz on the Cameron–Martin density). Correct.
* **Lemma 8.2** (norms $1/(2\rho(B))$ and $1/\rho(B')$; bounds on $\psi$). Correct; range caveat in R2.
* **(a).** Correct after F4. It is the sharpness argument of item (11) written spectrally, and the hypothesis gives
  $\log R/\rho(B_{1/(8\rho_SR)})=o(R^m)$.
* **(b), the parts other than (KR).** All checked:
  * The reduction to $M_{\Lambda+1}(r)\to\infty$ (Besicovitch covering, Lebesgue differentiation, covering $B_{r'}$ by
    $C_m(r'/r)^m$ balls of radius $r$).
  * $\|h\|_H^2\le3A^2/(M_{\Lambda+1}(c_1/R)\,\omega_mc_1^mR^{-m})=o(R^m)$.
  * Lemma 8.1 plus Markov's inequality reduce everything to $(\ast)$.
  * The $x_1$-maximum of each component is a zero of $Y$.
  * The structure $\det DY=\partial_1G\cdot\det(\partial_{ij}G)_{i,j\ge2}$ on $\{Y=0\}$ and the conditional moments.
  * The case analysis:
    * $h\ge0.9A$ near the origin of the spectrum;
    * $\lvert a\rvert\ge t$ gives density $\le cA^{-2m}$;
    * on $\{\lvert a\rvert<t\}$, $\lvert\partial_2h\rvert\ge0.8A\lvert\lambda_0\rvert$;
    * $\operatorname{vol}\{\lvert a\rvert<t\}\le C_St\operatorname{vol}(RS)$, with the constant slip of R2.
  * Hence $\delta(A)\lesssim(\log A)^{m/2}/A+A^{-m}$.
* **(KR), route (A)** ($C^3$ paths). As in F5(A). Proposition 6.5 of Azaïs–Wschebor is stated for compact parameter sets. Apply it
  to an exhausting sequence of closed balls; the event in (iv) is then null on $\R^m$. Theorem 6.2 then gives (KR) with equality
  for $B=RS$.
* **(KR), route (B)** ($C^2$ paths, the hypothesis as stated). Let $\mathcal C=\{e\in\mathbb S^{m-1}:\angle(e,e_1)<0.05\}$. For
  $e\in\mathcal C$ let $(e,f_2(e),\dots,f_m(e))$ be the image of $(e_1,\dots,e_m)$ under the rotation in $\operatorname{span}(e_1,e)$
  that takes $e_1$ to $e$. Put $Y_e=(G,\partial_{f_2}G,\dots,\partial_{f_m}G)$, a field with $C^1$ paths.
  1. *Sard.*
     * Almost surely $Z(G)$ is a $C^2$ hypersurface near $R\bar S$, and the Gauss map $\nu=\nabla G/\lvert\nabla G\rvert$ on it is
       $C^1$ between $(m-1)$-manifolds.
     * Let $p\in Z(G)$ with $\nabla G(p)=ge$, $g\ne0$, $H=\nabla^2G(p)$. Then $\det DY_e(p)=g\det(f_i^{\mathsf T}Hf_j)_{i,j\ge2}$, and
       $d\nu_p(f_j)=\lvert g\rvert^{-1}\sum_{i\ge2}(f_i^{\mathsf T}Hf_j)f_i$.
     * So $p$ is a non-degenerate zero of $Y_e$ iff $p$ is a regular point of $\nu$.
     * By Sard's theorem ($C^1$ suffices in equal dimensions), for a.e. $e$ both $\pm e$ are regular values. Then every zero of
       $Y_e$ in $RS$ is non-degenerate, and $N(G;RS)\le N_{nd}(Y_e;RS)$, counting the $e$-maximal point of each component.
  2. *Averaging.*
     * $N(G;RS)\le\sigma(\mathcal C)^{-1}\int_{\mathcal C}N_{nd}(Y_e;RS)\,d\sigma(e)$ on an event of full probability.
     * The map $y\mapsto N_{nd}(y;O)$ is lower semicontinuous on $C^1$, because non-degenerate zeros persist (inverse function
       theorem). Since $e\mapsto Y_e$ is continuous into $C^1$, the integrand is jointly measurable, and Tonelli gives
       $\E N(G;RS)\le\sup_{e\in\mathcal C}\E N_{nd}(Y_e;RS)$.
  3. *Fatou form of Kac–Rice.* For a Gaussian field $Y$ with $C^1$ paths and $Y(x)$ non-degenerate, and $O$ bounded open:
     $\E N_{nd}(Y;O)\le\int_O\E[\lvert\det DY(x)\rvert\mid Y(x)=0]\,p_{Y(x)}(0)\,dx$. Proof:
     * take continuous $\psi_\delta\ge0$ supported in $B_\delta(0)$ with $\int\psi_\delta=1$;
     * the area formula (Azaïs–Wschebor, Prop. 6.1, for $C^1$ maps and continuous bounded test functions) gives
       $\int_O\psi_\delta(Y)\lvert\det DY\rvert\,dx=\int\psi_\delta(u)N_u(Y,O)\,du=\int\psi_\delta(u)N_{nd}(Y,O,u)\,du$, because
       critical values are Lebesgue-null by Sard;
     * $u\mapsto N_{nd}(Y,O,u)$ is lower semicontinuous at $0$, so $N_{nd}(Y;O)\le\liminf_\delta$ of the left side;
     * apply Fatou, then Tonelli. By Gaussian regression, $u\mapsto\E[\lvert\det DY(x)\rvert\mid Y(x)=u]\,p_{Y(x)}(u)$ is continuous
       and locally bounded uniformly in $x\in\bar O$, so the limit is the stated integral.
     No non-degeneracy of $(Y,DY)$ and no $C^2$ paths of $Y$ are needed.
  4. *Uniformity in $e$.* The estimates of $(\ast)$ use only:
     * $h$, $\nabla h$, $\nabla^2h$ (frame-free);
     * a uniform bound on $\Sigma_e=\operatorname{Var}(F,\partial_{f_2}F,\dots)$, non-degenerate and continuous in $e$ on
       $\bar{\mathcal C}$;
     * the lower bound for $\lvert\partial_{f_2(e)}h\rvert$ on $\{\lvert a\rvert<t\}$. Since $\angle(f_2(e),e_2)<0.05$,
       $\lvert\partial_{f_2(e)}h\rvert\ge A\bigl(0.9\cos(0.05)\lvert\lambda_0\rvert-r\bigr)\ge0.69A\lvert\lambda_0\rvert$.
     So $(\ast)$ holds uniformly in $e\in\mathcal C$ with the same $\delta(A)$.
  Steps 1–4 give $(\ast)$ for $\E N(F+h;RS)$, hence (b), under $C^2$ paths.
* **Monochromatic wave.**
  * The field is analytic and its spectral measure is singular, so route (A) applies.
  * The bump of radius $r=c_1/R$ on the unit sphere has mass $\asymp R^{1-d}$, so $\|h\|_H^2\asymp A^2R^{d-1}$ and the lower tail is
    $\ge\frac14e^{-C_\varepsilon R^{d-1}}$.
  * For $d=2$ this is consistent with Lakshmi Priya's sharp speed $R$.
  * Tag [proved] after F5.
* **"Consistency and gaps" bullets.** Correct. They are statements about which cases Theorems 1 and 4 leave open.

## 5. Independent numerics (evidence only)

Code: `code_audit_A/lemmaK_audit.py` and `code_audit_A/cm_audit.py`; outputs in `lemmaK_audit_out.txt` and `cm_audit_out.txt`
(2 cores, `nice -n 10`). Method:

* A function in the relevant space is written as $\sum_ic_iK(\cdot,y_i)$ over a fine point set, with $\|P\|^2=c^{\mathsf T}K(Y,Y)c$.
* $\lambda_c$ is the top eigenvalue of the Gram matrix at one point per cell, i.e. the best constant when each $\sup_C$ is
  replaced by a value at one point.
* "Ascent" is the monotone iteration $P\leftarrow\nabla\Phi/\|\nabla\Phi\|$ for the convex functional
  $\Phi(P)=\sum_C\sup_C\lvert P\rvert^2$ on the unit sphere.
* Both are **lower bounds** for the best constant in Lemma K or (CM).

**Lemma K, $m=1$** (Kostlan on $\mathbb S^1$, $N=\lfloor2\pi\sqrt n\rfloor$ arcs, $T=1$, $\rho=\rho'=\pi\sqrt n/N$):

| $n$ | $\lambda_c$ | ascent (lower bound) | random Kostlan ratios (3 samples) | $K$ of Lemma K |
|-----|-------------|----------------------|-----------------------------------|----------------|
| 16 | 4.910 | 5.998 | 2.64, 1.70, 3.46 | 307 |
| 64 | 4.967 | 5.972 | 1.26, 1.09, 1.62 | 307 |
| 256 | 4.982 | 5.959 | 0.62, 0.48, 0.68 | 307 |
| 1024 | 5.010 | 6.045 | 0.26, 0.38, 0.37 | 308 |
| 17, 65, 257 (odd) | 4.64, 4.89, 4.96 | 5.87, 6.01, 6.04 | 0.6–3.6 | 302–307 |

**Lemma K, $m=2$** ($N\approx4\pi n$ Fibonacci centres, Voronoi cells, $\rho\approx0.73$, $\rho'\approx0.43$ in units of
$n^{-1/2}$):

| $n$ | 16 | 36 | 64 | 100 | 144 |
|-----|----|----|----|-----|-----|
| $\lambda_c$ | 11.82 | 12.22 | 12.37 | 12.45 | 12.48 |
| ascent | 15.71 | 16.23 | 16.35 | 16.38 | 16.35 |
| $K$ of Lemma K | $2.5\cdot10^4$ | $2.5\cdot10^4$ | $2.5\cdot10^4$ | $2.5\cdot10^4$ | $2.6\cdot10^4$ |

$\lambda_c$ tends to the Bargmann–Fock value with antipodal doubling: $2\sqrt{2\pi}\approx5.013$ for $m=1$ and $4\pi\approx12.57$
for $m=2$. The constructor's ratio for $(x_0^2+x_1^2)^{n/2}$, which tends to $5.01$, is this $\lambda_c$.

What the numerics show:

* The best constant is bounded in $n$, consistent with Lemma K.
* It is not small, so no decay is possible.
* Random polynomials are far from extremal. Their ratio decays like $n^{-1/2}$, since the sum of $\sup^2$ over $\asymp n^{m/2}$
  cells is $\asymp n^{m/2}$ while $\|f_n\|_B^2=D_n\asymp n^m$.

**(CM) for the Bargmann–Fock field** (window of $(2W)^m$ unit cubes):

| $m$ | $\lambda_c$ (limit $\sum_kK(k)$) | ascent | Proposition 2(a) bound |
|-----|----------------------------------|--------|------------------------|
| 1 | 2.506 (2.507) | 3.047 | 8.16 |
| 2 | 6.187 (6.283) | 8.618 | 88.0 |

**Proposition 2(d) block, $m=1$** ($c=10L^2$, $r=0.05/L$; the ratio is a lower bound for the (CM) constant of one block):

| $L$ | 1 | 2 | 4 | 8 | 16 | 32 | 64 |
|-----|---|---|---|---|----|----|----|
| ratio | 7.21 | 9.36 | 11.83 | 16.75 | 25.80 | 44.10 | 80.61 |

The ratio grows linearly, with slope about $1.14$, as $\gtrsim L^m$ predicts.

## 6. Literature check

**Searches done (this session, before 08:40 PT).**

* arXiv API, 24 abstract queries. They include:
  * `abs:"exponential concentration" AND abs:nodal`, `abs:"lower tail" AND abs:nodal`, `abs:"nodal components" AND abs:concentration`;
  * `abs:Kostlan AND abs:concentration`, `abs:"band-limited" AND abs:nodal AND abs:concentration`,
    `abs:isoperimetric AND abs:nodal AND abs:Gaussian`;
  * `abs:"nodal domains" AND abs:"large deviation"`, `abs:undercrowding`, `all:"Cameron-Martin" AND all:nodal`,
    `abs:"lower deviation" AND abs:Gaussian AND abs:nodal`;
  * `abs:"nodal lower concentration"`, `abs:"Nazarov-Sodin" AND abs:lower`, `abs:"component count" AND abs:Gaussian AND abs:concentration`;
  * `abs:"Gaussian isoperimetric" AND abs:"zero set"`, `abs:"spectral density" AND abs:nodal AND abs:exponential`;
  * and nine more; the full list is in /tmp/ns09audit.
  23 distinct hits, all screened.
* General web searches on: Nazarov–Sodin lower concentration for non-eigenfunction fields; isoperimetric lower tail for nodal
  components; Kostlan lower concentration of the number of components; nodal lower concentration for band-limited fields;
  2024–2026 work.
* Full texts or abstracts read:
  * NS09 §4 (Lemma 4.1, Claims 2.2, 2.11);
  * NS16 §1.6.3;
  * Sodin's lecture notes (Theorem 6, Lemma 15, Question 7);
  * BMW19 §1 (definitions, the band-limited paragraph);
  * Lakshmi Priya 2012.10302 (Lemma 3.8, the abstract concentration result, §2);
  * McAuley 2601.04002, introduction;
  * ANW25 2402.08773, §2: Theorems 2.2–2.5 survey NS09, Rozenshein, an upper large-deviation bound for real zeros in the
    Kostlan model, and BDFZ for $m=1$; there is no lower tail for component counts in $m\ge2$;
  * BMM 2303.07823, version dated 2026, introduction;
  * the abstracts of 2604.18350, 2303.11924, 2406.09659, 2303.14808, 1807.10209, 1712.09084, 2501.07356 and 2205.09085;
  * Welschinger's survey (Proposition 2.8 and its proof).
* Limitations:
  * Citation-index services were rate-limited, so there was no forward-citation screen this time (R10).
  * Two web-search summaries were wrong and were corrected against the sources: one attributed a Kostlan component-count
    concentration theorem to ANW25 (their §2 has no such statement), and one gave wrong authors for 2012.10302.
  * BDFZ20 Proposition 1.3 was not re-read (taken from the constructor and the sheet).

**Findings.**

* **KNOWN:**
  * the lower-deviation step with an exceptional set for eigenfunction ensembles (NS09 §4; Sodin's notes, Lemma 15 and Theorem 6;
    Rozenshein; Lakshmi Priya);
  * $m=1$, level $0$, bounded continuous spectral density (BDFZ20, Proposition 1.3);
  * the persistence of components under sup-small perturbations away from near-critical points (NS09, Claim 4.2 / Corollary 4.3);
  * the mean-value inequality at scale $n^{-1/2}$ for Kostlan polynomials (Gayet–Welschinger; Welschinger's survey, Proposition 2.8).
* **Confirmed open in print** (so the results below are not superseded):
  * NS16 §1.6.3 and Sodin's Question 7 ("open even in the one-dimensional case … the principal obstacle are small nodal domains");
  * RV19: Kostlan "not known (neither from below nor from above)";
  * BMW19: the band-limited limit fields, "not known";
  * McAuley 2601.04002 (2026): for general fields only weaker lower bounds, by RV19 and BMR20.
  * BMM 2303.07823 (2026 version), 2406.09659 (giant component of excursion sets), 2604.18350 (nests of random real algebraic
    curves) and 2303.11924 (zeros of polynomial systems) contain nothing that supersedes Theorem 1, 3 or 4.
* **NEW AS FAR AS WE CAN TELL:**
  * Theorem 1: no exceptional set, fields that are not eigenfunction fields, $m\ge2$, every level, $c$ independent of $S$.
  * Proposition 2 as a criterion.
  * Theorem 3 at levels $\ell\ne0$ or $U\ne\mathbb S^m$.
  * Remark 7.4.
  * Theorem 4(b).
  * Qualification: Theorem 1 is a routine adaptation of NS09, with no new method, and the project already used it for item (13).
    For $m=1$ it is known in a closely related form (BDFZ20).

**Verdict on §6: AGREE**, with the qualifications F6 (decay wording) and F7 (Lemma K is standard).

## 7. Credit and sheet text

### 7.1 §9.1 verdicts on the recorded items

AGREE: items (1), (8) and (11) keep "new as far as we can tell"; their lower-tail inequalities are reproved; no recorded proof is
shown wrong.

### 7.2 Acceptable §9.2 sentences

For **(1)**, to follow "(1) is new as far as we can tell when the covariance is not compactly supported; …":

> The lower tail in (1) also follows from the lower-deviation half of the argument of \cite{NS09} (Gaussian isoperimetry in the
> Cameron--Martin space), as we noticed after (1) and (11) were verified. Suppose $\sum_{k\in\Z^m}\sup_{k+[0,1]^m}|h|^2\le C\|h\|^2_H$
> for $h$ in the Cameron--Martin space $H$; this holds for $q*W$ whenever $\int\sup_{|y|\le1}|q(x+y)|\,dx<\infty$, in particular
> under (W2). Then a shift of Cameron--Martin norm $s\sqrt{\operatorname{vol}(RS)}$ exceeds $\mu$ in sup norm on only a small fraction
> of the tiles. On the remaining tiles every component witnessed by a connected open set $V$, with $|F|>\mu$ on $\partial V$ and
> values above $\mu$ and below $-\mu$ in $V$, survives. With a reverse-Markov bound for the witnessed count truncated per tile,
> this gives speed $\operatorname{vol}(RS)$ at every level. In \cite{NS09} this step goes through an exceptional set that uses
> the eigenfunction property; for the lower tail alone the exceptional set is not needed. The route uses no finite-range
> approximation and no rate of decay of correlations, although the condition forces a bounded spectral density. No new method is
> claimed for it.

Keep the constructor's second instruction (replace "the new ingredients are …" by "the new ingredients of the paper's proof
are …").

For **(8)**, after "(8) is new for $m\ge2$ as far as we can tell: …":

> The lower tail in (8) also follows, for every level and every open subset of $\mathbb S^m$, from the lower-deviation half of the
> argument of \cite{NS09}, as we noticed after (8) was verified. The ingredients are Gaussian isoperimetry for the Bombieri norm;
> the standard mean-value inequality at scale $n^{-1/2}$, which bounds the sum of $\sup|P|^2$ over separated cells of size
> $n^{-1/2}$ by a constant times $\|P\|_B^2$, uniformly in $n$; and the local convergence of $f_n$ to the Bargmann--Fock field.
> That route does not use the white-noise representation, the cut-off or the complexified kernel bounds, which remain needed for
> (10). No new method is claimed for it.

If a citation is wanted for the mean-value inequality, Gayet–Welschinger (J. London Math. Soc. 90 (2014) 105–120) is safe, as
quoted in Welschinger's survey, Proposition 2.8. It would need a bibliography entry.

For **(11)**, after "… and $\beta>2$ cannot be replaced by $\beta\ge2$ in (1).":

> As for (1), the lower tail in (11) also follows from the lower-deviation half of the argument of \cite{NS09}, as we noticed after
> (1) and (11) were verified. That route needs only (W3), $\int\sup_{|y|\le1}|q(x+y)|\,dx<\infty$ and
> $\int|\lambda|^{2+2\alpha}|\hat q(\lambda)|^2d\lambda<\infty$ for some $\alpha>\frac m{m+1}$. Under these weaker hypotheses it
> gives the bound for every $\kappa<\nu(\ell)\in[0,\infty]$ in place of $\nu(\ell)-\varepsilon$; the facts $0<\nu(\ell)<\infty$ are
> proved under (W1$_m$)--(W3). No new method is claimed for it.

The "Previous results" bullet needs no change: AGREE.

### 7.3 §9.3 remark for the paper's introduction

**ACCEPTABLE WITH CHANGES:**

* delete "and no decay of correlations" (F6);
* "changes the sign pattern on few tiles" is inaccurate, since the mechanism is a sup-norm bound;
* "has mean close to $\nu\operatorname{vol}$" should be "has mean at least $(\nu-\varepsilon/4)\operatorname{vol}$";
* say what replaces (CM) for Kostlan.

Replacement text, for $m=2$ as in the paper:

> *An alternative route to the lower tail.* After this paper was written we noticed that Theorem 1.1 also follows from the
> lower-deviation half of the argument of Nazarov and Sodin \cite{NS09} for random spherical harmonics, namely Gaussian
> isoperimetry in the Cameron--Martin space. In \cite{NS09} that step is combined with the lower semicontinuity of the count
> outside an exceptional set, which relies on the eigenfunction property (it excludes small components). For the lower tail alone
> no exceptional set is needed. Count only the components of $Z(F)$ that are witnessed by a connected open set $V$ with $|F|>\mu$
> on $\partial V$ and with $F$ taking values above $\mu$ and below $-\mu$ in $V$; such components survive every perturbation of sup
> norm at most $\mu$. For suitable $\mu$ and tile size, the witnessed count truncated per tile has mean at least
> $(\nu-\varepsilon/4)\operatorname{vol}(RS)$. So by reverse Markov the set where it is at least $(\nu-\varepsilon/2)\operatorname{vol}(RS)$
> has probability bounded below. If $\sum_k\sup_{k+[0,1]^2}|h|^2\le C\|h\|_H^2$ on the Cameron--Martin space, which for $F=q*W$
> holds whenever $\int\sup_{|y|\le1}|q(x+y)|\,dx<\infty$ and in particular under (W2), then a shift of Cameron--Martin norm
> $s\sqrt{\operatorname{vol}(RS)}$ exceeds $\mu$ in sup norm on few tiles, and isoperimetry gives the bound
> $e^{-c\operatorname{vol}(RS)}$. This route uses no finite-range truncation, works at every level and in every dimension, and,
> with the mean-value inequality for the Bombieri norm in place of the Cameron--Martin condition, also gives the lower tail for
> Kostlan's ensemble at speed $n^{m/2}$. We keep the proof below because its finite-range decomposition is the one we use for the
> upper tail.

### 7.4 §9.4 sheet text (15)–(17) and credit

> (15) *Lower tail under a Cameron--Martin condition.* Let $F$ be a centred stationary Gaussian field on $\R^m$, $m\ge1$, whose
> spectral measure $\rho$ satisfies $\int|\lambda|^{2+2\alpha}d\rho<\infty$ for some $\alpha>\frac m{m+1}$ and is not supported on a
> linear hyperplane. Let $H$ be its Cameron--Martin space, and suppose $\sum_{k\in\Z^m}\sup_{k+[0,1]^m}|h|^2\le C_{CM}\|h\|_H^2$ for
> $h\in H$. This condition holds:
>
> * for $q*W$ when $\int\sup_{|y|\le1}|q(x+y)|\,dx<\infty$;
> * when $\rho$ has a density $p$ with $\sum_{j\in\Z^m}\operatorname{ess\,sup}_{j+[0,1)^m}p<\infty$, for instance
>   $p\le C(1+|\lambda|)^{-m-\eta}$, or $p$ bounded with compact support.
>
> It implies that $\rho$ has a bounded density, and it does not follow from that.
>
> For $\ell\in\R$ let $\nu(\ell)=\sup_{t>0}t^{-m}\E N(F-\ell;(-\frac t2,\frac t2)^m)\in[0,\infty]$. Then for every $\ell$, every
> $\kappa<\nu(\ell)$ and every bounded open convex $S\ni0$ there are $c=c(\kappa,\ell,F)>0$, not depending on $S$, and
> $R_0=R_0(\kappa,\ell,F,S)$ with
> $\P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\le e^{-c\operatorname{vol}(RS)}$ for $R\ge R_0$.
>
> In particular, consider the limit fields of the band-limited ensembles of \cite{BMW19} (spectral measure uniform on
> $\{\alpha\le|\lambda|\le1\}$, $0\le\alpha<1$, $d\ge2$). The number of their nodal domains lying in $B(R)$ satisfies the nodal
> lower concentration property of \cite{BMW19}, with an exponentially small bound. (The number of nodal domains in $B(R)$ lies
> between the numbers of nodal components in $B(R)$ and in $B(R+1)$.)
>
> (16) *Kostlan's ensemble: every level and every open set.* Let $f_n$ be as in (8). Let $\nu_{BF}(\ell)$ be the constant
> $\nu(\ell)$ of (15) for the Bargmann--Fock field on $\R^m$, so $\nu_{BF}(0)=\nu_{BF}$, and let $N(f_n-\ell;U)$ be the number of
> components of $\{f_n=\ell\}$ contained in $U$. For every $m\ge1$, $\ell\in\R$, non-empty open $U\subset\mathbb S^m$ and
> $\kappa<\nu_{BF}(\ell)$ there are $c=c(\kappa,\ell,m)>0$ and $n_0=n_0(\kappa,\ell,m,U)$ with
> $\P\{N(f_n-\ell;U)<\kappa\operatorname{vol}(U)n^{m/2}\}\le e^{-c\operatorname{vol}(U)n^{m/2}}$ for $n\ge n_0$.
>
> (17) *The spectral density must be bounded.* Let $F$ satisfy $(\rho1)$--$(\rho3)$ of \cite{NS16}, and let $S$ be a bounded open
> convex set containing $0$.
>
> (a) If $\rho(B_r(0))/(r^m\log\frac1r)\to\infty$ as $r\to0$, then
> $\P\{N_S(R;F)=0\}\ge\frac14\exp\bigl(-C\log R/\rho(B_{c/R}(0))\bigr)=e^{-o(R^m)}$, with $c=c(S)$.
>
> (b) Suppose $m\ge2$, $F$ has $C^3$ paths, and the restriction of $\rho$ to some bounded open set is not absolutely continuous
> with a bounded density. Then $R^{-m}\log\P\{N_S(R;F)<\varepsilon\operatorname{vol}(RS)\}\to0$ for every $\varepsilon>0$. This
> applies to the monochromatic random wave on $\R^d$, $d\ge2$, for which the shift gives the lower bound $e^{-C_\varepsilon R^{d-1}}$.
>
> Credit: (15) and (16) are the lower-deviation half of the argument of \cite{NS09}. New as far as we can tell is the observation
> that, for the lower tail alone, no exceptional set is needed (witnessed components, truncation per tile, a reverse-Markov bound
> for the mean), so that the argument applies to fields that are not eigenfunction fields; the same route gives the shorter proof
> of (13). The resulting statements are new as far as we can tell beyond (1), (8), (11) and (13). Examples are the band-limited
> limit fields, for which \cite{BMW19} state that even the nodal lower concentration property is not known, and (16) for
> $\ell\ne0$ or $U\ne\mathbb S^m$. For $m=1$, level $0$ and a bounded continuous spectral density, the volume-speed lower tail is
> due to \cite{BDFZ20}. The mean-value inequality for the Bombieri norm used in (16) is standard. (17)(a) is the shift argument
> of the sharpness part of (11) (see also \cite{FFM26}); no novelty is claimed. (17)(b) is new as far as we can tell.

Notes on this text:

* For (17)(b) with "$C^2$ paths" in place of "$C^3$", the constructor must first write route (B) of §4.7 into the target file.
  This audit checked that route.
* The keys NS09, NS16, BMW19, BDFZ20 and FFM26 all exist in the sheet's bibliography (checked). The 2014 Gayet–Welschinger
  paper does not; GW11 and GW16 do, but neither was checked for the mean-value inequality.
* The monochromatic-wave sentence in (17)(b) is optional. For $d=2$ it is weaker than Lakshmi Priya's sharp result and should not
  be credited.

## 8. Summary

| claim | verdict |
|-------|---------|
| Lemmas 2.2, 2.3, 2.4, 3.1, 3.2, 3.3, 3.4 | VALID |
| Theorem 1 | VALID |
| Proposition 2(a)–(d) | VALID |
| V1, V11 | VALID (wording F3, F6) |
| Lemma K | VALID WITH FIXES (F1) |
| Theorem 3, V8 | VALID |
| Remark 7.3 / 7.5 | heuristic / conditional, correctly tagged (F9 for the last sentence of 7.5) |
| Remark 7.4 | VALID WITH FIXES (F2) |
| Theorem 4(a) | VALID WITH FIXES (F4) |
| Theorem 4(b) | VALID WITH FIXES (F5); [conditional] can become [proved] |
| Theorem 4(c) | heuristic, correctly tagged |
| monochromatic-wave consequence | VALID WITH FIXES (F5(A)) |
| §6 literature verdict | AGREE, with F6, F7 |
| §9.1 | AGREE |
| §9.2, §9.3, §9.4 | ACCEPTABLE WITH CHANGES; replacement texts in §7 |

Required fixes: F1–F9. Optional: R1–R11. Novelty: Theorem 1 (exceptional-set-free, fields that are not eigenfunction fields,
$m\ge2$), Theorem 3 beyond item (8), Remark 7.4 and Theorem 4(b) are NEW AS FAR AS WE CAN TELL. Theorem 1 is a routine adaptation
of NS09's lower-deviation step, with no new method. Lemma K is KNOWN in substance, a standard mean-value inequality. For $m=1$ the
lower tail is KNOWN (BDFZ20).
