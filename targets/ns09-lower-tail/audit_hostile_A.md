Curated by Paata Ivanisvili

# N095 / `ns09-lower-tail`: hostile audit A of `constructor_A.md`

STATUS (09:37 PT, Mon Dec 21 2026): COMPLETE. First audit (§0–§8) complete at 08:54 PT. §9 confirms version 2 of the
constructor's file (md5 20d99f50fa9c4c8284a648e4240d17a8, 1088 lines): **CONFIRMED WITH REMARKS**. The final sheet and credit text
is in §9.7; it supersedes §7.2–§7.4. §9.3 narrows the novelty statement below in view of Hegde, arXiv:2612.12353: the
exceptional-set-free step is new as far as we can tell only for nodal counts, and no new method is claimed.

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

## 9. Confirmation of version 2

Request received 09:21 PT (Mon Dec 21 2026); this section written from 09:35 PT. Checked: `constructor_A.md` version 2 (md5
20d99f50fa9c4c8284a648e4240d17a8, 1088 lines), read in full as a diff against version 1 (md5 98063993a2f9aba19e4efbe9e54b5611,
obtained read-only with `git show 0341f797:…`). New third-party material, kept in `/tmp/ns09audit/` only: the arXiv source of Hegde,
arXiv:2612.12353, and the arXiv abstract pages of 2612.12353 and 2012.10302 (version histories). Lakshmi Priya's arXiv source and the
BMW19 source were already there. No blind file, STATE.md, PROGRESS.md or planning note was opened, and no git write command was run.

**Verdict: CONFIRMED WITH REMARKS.**

* F1–F9 are applied correctly, and R1–R11 as the change table says.
* The one new proof, Lemma 8.3 with the rewritten proof of (∗), is correct. So is Lemma 7.4a, and so is the BMW conclusion.
* The quotations of Hegde and Lakshmi Priya are accurate: numbers, hypotheses and statements.
* The proposed sheet and credit text needs four corrections before recording (V2-1 to V2-4, §9.5). Three of them come from my own
  replacement texts in §7.2–§7.4, which version 2 adopted. §9.7 gives the final LaTeX; it supersedes §7.2–§7.4 here and §9.2/§9.4
  of the constructor's file.
* None of the corrections affects a proof.

### 9.1 Lemma 8.3 and the proof of (∗), line by line

**Lemma 8.3: CONFIRMED.** Hypotheses: $m\ge2$, $F$ with $C^2$ paths, $(\rho1)$, $(\rho3)$, $h\in C^2$ deterministic, $O$ bounded
open. Every step below uses only these.

* *Set-up.* $\Sigma_e$ is non-degenerate and continuous in $e$. Indeed $F(x)$ is independent of $\nabla F(x)$, and
  $(\partial_{f_j}F)_{j\ge2}$ has covariance $(f_i^{\mathsf T}Mf_j)$ with $M=\int\lambda\lambda^{\mathsf T}d\rho$ positive definite by
  $(\rho3)$. Measurability of $N(G;O)$: the proofs of Lemmas 3.1–3.2 use only a bounded density of $(G,\nabla G)(x)$ and local Hölder
  continuity of $\nabla G$; a deterministic $C^2$ shift changes neither.
* *Step 1.*
  * At a zero $p$ of $Y_e$, $\nabla G(p)=ge$ with $g\ne0$.
  * In the frame $(e,f_2,\dots,f_m)$ the first row of $DY_e(p)$ is $(g,0,\dots,0)$, so
    $\det DY_e(p)=g\det(f_i^{\mathsf T}\nabla^2G(p)f_j)_{i,j\ge2}$.
  * $d\nu_p(f_j)=|g|^{-1}\sum_{i\ge2}(f_i^{\mathsf T}\nabla^2G(p)f_j)f_i$, from $d\nu=(I-\nu\nu^{\mathsf T})\nabla^2G/|\nabla G|$.
  * So the non-degenerate zeros of $Y_e$ are exactly the regular points of the Gauss map with $\nu=\pm e$.
  * Sard's theorem for the $C^1$ map $\nu$ from the $(m-1)$-dimensional $C^2$ manifold $Z(G)$ to $\mathbb S^{m-1}$ ($C^1$ suffices
    when the dimensions agree) gives: for $\sigma$-a.e. $e$, every zero of $Y_e$ in $O$ is non-degenerate.
  * The point of each compact component in $O$ that maximizes $\langle x,e\rangle$ is a zero of $Y_e$, and distinct components give
    distinct points.
* *Step 2.* Average over $\mathcal C$ and apply Tonelli. Joint measurability: $e\mapsto Y_e\in C^1(\bar O;\R^m)$ is continuous and
  $\omega\mapsto Y_e$ is measurable, with a separable target (Carathéodory); $N_{nd}(\cdot\,;O)$ is lower semicontinuous on $C^1$.
* *Step 3.*
  * The area formula for the $C^1$ map $Y$ with a continuous test function $\psi_\delta$ (Federer 3.2.3 and 3.2.5; AW Prop. 6.1).
  * Sard's theorem for $Y$ gives $N_u=N_{nd}(Y;O,u)$ for a.e. $u$.
  * Lower semicontinuity at $u=0$ by the inverse function theorem; this also holds when the count is infinite.
  * Fatou's lemma, then disintegration with the Gaussian-regression version of the conditional law.
  * Continuity of $\Phi_x(u)$ in $(x,u)$ uses $(\rho1)$ (the covariance of $\nabla^2F$) and $h\in C^2$ (the means $v_e$, $Dv_e$).
  * Dominated convergence on $\bar O\times\{|u|\le1\}$.

**The proof of (∗), uniform in $e\in\mathcal C$: CONFIRMED.**

* The density bound $p_{Y_e(x)}(0)=p_{Z_e}(-v_e(x))\le c\,e^{-|v_e(x)|^2/(2\|\Sigma\|)}$ holds with
  $c=(2\pi)^{-m/2}\sup_{\bar{\mathcal C}}(\det\Sigma_e)^{-1/2}$, uniform in $e$.
* The conditional moment bound $C(1+|\nabla h|)(1+|h|+|\nabla^2h|)^{m-1}$ holds, with $C$ independent of $e$:
  * $\partial_{f_1}F$ is independent of $F$, so its conditional mean is linear in $(\partial_{f_j}h)_{j\ge2}$;
  * $\nabla^2F$ is independent of $\nabla F$ ($K$ is even), so its conditional mean is linear in $h$;
  * then Cauchy–Schwarz.
* Case $|\lambda_0|\le1/(8\rho_SR)$: $|v_e|\ge h\ge0.9A$, and the exponent is $0.81/2=0.405\ge0.4$.
* Case $|\lambda_0|>1/(8\rho_SR)$:
  * $r=1/(80\rho_SR)<|\lambda_0|/10$.
  * On $\{|a|\ge t\}$ the density is at most $cA^{-2m}$.
  * On $X_2=\{|a|<t\}$, $|b|\ge0.9$ for large $A$, and $|\partial_{f_2}h|\ge A(0.9\cos0.05-0.1)|\lambda_0|=0.799A|\lambda_0|\ge0.7A|\lambda_0|$.
    The exponent is $0.7^2/2=0.245\ge0.24$.
  * With $Ar\le1$ the moment factor is at most $C(1+1.1A|\lambda_0|)(1+C\sqrt{\log A})^{m-1}$, and
    $(1+1.1A|\lambda_0|)e^{-0.24A^2|\lambda_0|^2/\|\Sigma\|}$ is bounded.
* The bound $\operatorname{vol}(X_2)\le C_St\operatorname{vol}(RS)$ holds:
  * $|\psi-1|\le1/80$ on $R\bar S$, so $\arg\psi$ is smooth with $|\nabla\arg\psi|\le r/0.9875<0.102|\lambda_0|$;
  * hence the derivative of the phase along $e_2$ lies in $[0.89,1.11]|\lambda_0|$;
  * $\{|a|<t\}\subset\{|\cos\Theta|<t/0.95\}$, and the count per chord is as stated.
* $\delta(A)=C((\log A)^{m/2}/A+A^{-m})\to0$, independent of $e$.

So Theorem 4(b) is [proved] for $C^2$ paths, and (18)(b) below may say "$C^2$ paths". Route (A) is correctly marked as quoted and not
used.

### 9.2 Lemma 7.4a and the BMW conclusion

**Lemma 7.4a: CONFIRMED.** Checked:

* the local picture: two sides $Q_p^\pm$, each with the whole graph in its closure;
* local constancy of $D^\pm$ along a component;
* the inside side $\sigma(\Sigma)$:
  * both sides meet $Q_p$, since $p\in\partial\operatorname{int}\Sigma\cap\partial\operatorname{ext}\Sigma$;
  * $D^{\sigma}(\Sigma)$ is connected and disjoint from $\Sigma$, so it stays in $\operatorname{int}\Sigma$;
* (i): injectivity via $\Sigma\subset\partial D_\Sigma$;
* (ii):
  * $\partial W\subset\partial D\subset Z(G)$;
  * exactly one side of $Q_p$ lies in $D$;
  * $D'\subset W\subset\operatorname{ext}\Sigma$, hence $D_\Sigma=D$ and $\Sigma\subset\bar D\subset B(R+1)$;
* the closed-ball variant: an open set inside $\bar B(R)$ lies in $B(R)$.

**Remark 7.4: CONFIRMED.** BMW19's definition of the nodal lower concentration property (their §1, display (1.11); the number
was checked by counting) concerns the number $\mathcal N(F;R)$ of nodal domains lying in $B(R)$. It asks for a bound $o(R^{-d})$.
The sandwich of Lemma 7.4a, with NS16's Theorem 1, identifies their $c_{NS}(\rho)$ with $\nu(0)$. Theorem 1 then gives an exponentially
small bound.

### 9.3 C1 and C2 against the sources

**Hegde, arXiv:2612.12353.** *Critical point holes in smooth Gaussian fields*, by Akshay Hegde. Version 1 is dated 8 Dec 2026,
02:39 UTC, and is the only version.

The theorem counter is shared by all environments within a section, which gives this numbering:

* Theorem 1.1 (local spectral mass), Definition 1.2, Theorem 1.3 (Ahlfors regular spectra), Theorem 1.4 (spectral density at the
  origin), Examples 1.5–1.9;
* Corollary 3.4 (shifts of symmetric events), Proposition 3.5 (Gaussian concentration, from Ledoux (4.9)), Lemma 3.7 (interior
  Sobolev inequality), Corollary 3.8 (uniform bounds for gradients);
* Lemma 4.1 (restriction estimate);
* Theorem 5.1 (shift inequality).

Every number that version 2 cites is right, and every quotation matches the source:

* Standing assumption: a centred stationary field, $d\ge2$, with a.s. $C^\infty$ paths. Notation: $p_R=\P\{\nabla f\ne0\text{ on }B_R\}$
  and $I_R=-\log p_R$.
* Theorem 1.1: if the support spans $\R^d$, then $p_R\le\exp(-c/m_R)$. Here $m_R=\sup_\eta\nu(B(\eta,1/R))$,
  $\nu=|\xi|^2(1+|\xi|^2)^k\mu$ and $k=\lfloor d/2\rfloor+1$.
* Theorem 1.3. Hypotheses: $\mu$ symmetric and $s$-Ahlfors regular, with compact support $E$ spanning $\R^d$; and either (A)
  $0\in E$, or (B) the transverse-pair condition.
  * Conclusion: $cR^s\le I_R\le CR^s(\log R)^{d+1}$.
  * (B) holds if $s>1$ or if $E$ lies on a sphere of positive radius centred at $0$.
  * The upper bound improves to $CR^s\log R$ if $s=d$, or if $s=d-1$ and $E\subset S^{d-1}$.
  * Example 1.6 (Berry's wave in $d$ dimensions) states $cR^{d-1}\le I_R\le CR^{d-1}\log R$. So version 2's claim (§8, ledger row
    MRW, §9.4 notes) that Hegde gives $\P\{N_S(R;F)=0\}\ge e^{-CR^{d-1}\log R}$ for the monochromatic wave in every $d\ge2$ is correct.
* Lemma 4.1: $\sum_{1\le|\alpha|\le k+1}\int_{B_{2R}}|D^\alpha h_g|^2\le C_0R^dm_R\|g\|_2^2$, with $C_0=C_0(d)$.
* Lemma 3.7 and Corollary 3.8: as quoted.
* Corollary 3.4: $\P\{f\in h_g+A\}\ge e^{-\|g\|_2^2/2}\P\{f\in A\}$ for $A=-A$.
* Theorem 5.1: $I_R\le\frac12\|g\|_2^2+\Psi_R(t)$ whenever $\inf_{\bar B_R}|\nabla h_g|\ge2t$.

*Is Hegde's Theorem 1.3 a special case of 4(b)?* Yes, in the following sense (here $d=m$).

* For $s<m$, the measures of Theorem 1.3 satisfy $\mu(B(\xi,r))/r^m\ge cr^{s-m}\to\infty$ on $E$, so they have no bounded density near
  $E$.
* They have no atoms ($s>0$), compact support (so all moments and analytic paths) and spanning support. So $(\rho1)$–$(\rho3)$ hold,
  the paths are $C^2$, and the fields satisfy every hypothesis of 4(b).
* The upper bound on $I_R$ and the enclosed extremum give $\P\{N_S(R;F)=0\}\ge p_{\rho_SR}\ge e^{-R^{s+o(1)}}$. This implies the
  conclusion of 4(b) for these fields, with a rate, and for the smaller event $\{N_S=0\}$.
* Conditions (A) and (B) are hypotheses of Hegde's theorem, so the special case covers only spectra satisfying one of them. For
  $s\le1$, $0\notin E$ and $E$ not on a centred sphere, 4(b) applies and Theorem 1.3 need not.
* For $s=m$ the measure can have a bounded density (Hegde's annulus example), and then 4(b) does not apply. Version 2 correctly
  restricts to $s<m$.
* No statement of 4(b) needs to change.

*The enclosed-extremum deduction is correct.*

* A.s. $\nabla F\ne0$ on $Z(F)$ (Lemma 3.1), so $F$ cannot vanish on an open set. Thus $F\not\equiv0$ on $\operatorname{int}\Sigma$.
* So $F$ attains a non-zero extremum, hence has a critical point, in $\operatorname{int}\Sigma\subset\operatorname{conv}\Sigma\subset RS$.
* $RS\subset B(0,\rho_SR)$ because $S$ is open.
* Hegde makes the same observation himself for the random plane wave. His §1 reads: "A closed nodal curve contained in $B_R$
  encloses a local extremum. A critical-point hole therefore forces the number of such curves to be zero"; his §2.1 repeats it.
  He uses it to derive $p_R\le e^{-cR}$ from Lakshmi Priya's concentration bound. The credit should say so (V2-3).

*Should the credit for Theorem 1 itself name Hegde's proof of his Theorem 1.1?* Yes. I read the proof in full (his §4.2–§4.3):

* the score $S_j=\min\{1,[f(z_j)-\max_{\partial D_j}f]_+\}$ on $N\asymp R^d$ disjoint balls of fixed radius;
* mean $s_0>0$ by stationarity (his Lemma 4.4, via a Cameron–Martin shift by a multiple of $K$);
* each score changes by at most $\rho\sup_{D_j}|\nabla h|$ under a shift by $h$;
* Corollary 3.8 and Lemma 4.1 bound $\sum_j\sup_{D_j}|\nabla h|^2$ by $CR^dm_R\|g\|_2^2$;
* by Cauchy–Schwarz the averaged score is $C\sqrt{m_R}$-Lipschitz on the Cameron–Martin space;
* Gaussian concentration (Proposition 3.5) finishes the proof.

This is the architecture of Theorem 1. Both use:

* a local statistic averaged over separated unit cells, with mean of the order of the volume;
* a restriction estimate for Cameron–Martin shifts, summed over the cells;
* Gaussian concentration in the Cameron–Martin space.

His §2.1 says that this use of Gaussian concentration follows Nazarov–Sodin and Lakshmi Priya.

The difference is real but narrow:

* His statistic is Lipschitz by construction. So the functional form of concentration around the mean suffices, and no persistence
  argument, truncation or reverse-Markov set is needed.
* The nodal count is not Lipschitz. Theorem 1 handles it with witnessed components, truncation per tile, a reverse-Markov set, and
  isoperimetry with a count of bad tiles.
* Hegde proves no bound for nodal counts.

Consequences for the credit:

* The credits for (16) (Theorem 1) and for (1) should name "the proof of \cite[Theorem~1.1]{Heg26}" as an argument of the same
  architecture, for critical-point holes of smooth stationary fields. Version 2 names Hegde in both places, but without the theorem
  number.
* The method must be credited as not new, as in the sheet's credits for (13) and (15). The only "not found in print" statement that
  remains is this use of the step for the nodal count of fields that are not eigenfunction fields.
* Version 2's credit for (N) still says "New as far as we can tell is the observation that, for the lower tail alone, no exceptional
  set is needed …, so that the argument applies to fields that are not eigenfunction fields". Two sentences later it says "no novelty
  is claimed for the condition or the method".
  * Hegde applies an exceptional-set-free argument of this kind to fields that are not eigenfunction fields. So the sentence is too
    broad, and it contradicts its own paragraph (V2-1).
  * The sentence came from my §7.4; §9.7 replaces it.
  * Version 2's own §6.3 already has the right scope: "the novelty is the observation for nodal counts".
* This also refines my novelty verdict of the Bottom line and §8. The exceptional-set-free lower-deviation step is NEW AS FAR AS WE
  CAN TELL only for nodal counts. For another event, critical-point holes, an argument of the same architecture was posted on
  8 Dec 2026. The results of Theorems 1, 3 and 4(b) keep their verdicts.

**Lakshmi Priya, arXiv:2012.10302.** Version 1 is dated 18 Dec 2020 and is the only arXiv version.

The counter is shared by all environments within a section:

* §1: Results 1.1–1.3, Remark 1.4, Result 1.5, Theorem 1.6, Remark 1.7, Theorem 1.8, Theorems 1.9 and 1.10;
* §5 (the proof of Theorem 1.6) opens with Lemma 5.1.

The statements:

* Theorem 1.6: concentration with rate $Ae^{-a_\nu\varepsilon^{16}/\omega_\nu(1/R)}$.
* Theorem 1.8. Setting: as in Theorem 1.6, $\nu$ a probability measure on $\mathbb S^1$ without atoms. Hypotheses: $\nu=\psi\,d\nu_0$
  with $\psi>0$ and $\sqrt\psi\in C^5(\mathbb S^1)$. Conclusion: for every small $\kappa>0$ and every $R>0$,
  $\P\{N_R(F_\nu)/\pi R^2\le\kappa\}\ge e^{-C_\kappa R}$, where $N_R$ counts the nodal components contained in $B(R)$.
* Lemma 5.1: $\|\hat f\|_{L^2(B(T))}\le C\|f\|^2_{L^2(\nu)}T^2\omega_\nu(1/T)$ for large $T$. As version 2 says, the square on the
  left is missing in the source.

Both match version 2. Theorem 1.8 implies the conclusion of 4(b) for $S$ the unit disc and these $\nu$, with the rate
$e^{-C_\varepsilon R}$: the measures are singular in $\R^2$, the paths are analytic, and $(\rho1)$–$(\rho3)$ hold. So it is a special
case, as stated. Neither party checked the numbering of the published AIHP version (V2-6).

### 9.4 Everything else in the diff

I read the whole diff (873 lines) against the change table. Every change is listed there, and no statement changed silently.

Spot checks beyond §9.1–§9.3, all as the table says:

* Lemma 3.1: the added proof of the $C^1$ version.
* Lemma 3.4: the outer-expectation convention and the one-line proof (R1).
* The qualified remark after Theorem 1: (CM) implies a bounded density, hence $K\in L^2$.
* Proposition 2: the preface "of a known kind", "$q$ continuous" in (a) (R4), and the scope of (d) (R6).
* §5.1 (F3).
* Lemma K: the midpoint argument (F1).
* Theorem 3: the constant $c=s_0^2/(16T^m)$, independent of $U$.
* V8.
* Remark 7.5: the last sentence (F9).
* The note to Lemma 8.1: Hegde's Corollary 3.4 is quoted correctly.
* Lemma 8.2: the range caveat.
* Theorem 4(a) (F4).
* §6.2–§6.3, §9.1–§9.3 and §10.
* The ledger rows P2, T4b, MRW and LIT.

One wording slip, outside the sheet text (V2-5): the ledger row MRW says that for $d=2$ the bound is "weaker than Lakshmi Priya's
Theorem 1.8". In fact it has the same rate $e^{-CR}$ as her Theorem 1.8, which is stated for discs. Only her Theorems 1.6 and 1.8
together, which give sharpness, are stronger. §8 of the constructor's file says this correctly.

### 9.5 Findings

* **V2-1 (credit for (16)–(18); required).**
  * Replace the sentence that claims the method as new.
  * Name the proof of \cite[Theorem~1.1]{Heg26}.
  * Keep "no new method", and keep a "not found in print" statement only for the nodal count of fields that are not eigenfunction
    fields.
  * Name (15) next to (13) as the sheet items already proved by this route.
* **V2-2 (sheet text; required).**
  * In (16), the letter $\alpha$ is used both for the moment exponent and for the inner radius of the band-limited annulus, and the
    dimension is called $d$ there instead of $m$. Use $a$ and $m$.
  * In (16), (1) and (11), the example $q*W$ needs $q$ continuous, since Proposition 2(a) is now stated that way (R4). For (1) say
    "under (W1) and (W2)"; for (11) add "continuity of $q$".
  * The credit sentence for (1) is planar: use $\Z^2$ and $[0,1]^2$.
* **V2-3 (credit for (18)(b); required).**
  * Say that the enclosed-extremum implication is Hegde's own observation for the plane wave.
  * Say "whose support spans $\R^m$".
  * Write Lakshmi Priya's bound in the sheet's notation $N(R;F)$.
* **V2-4 (sheet text; required).** In (18)(a), add "for $R\ge R_0$". The bound contains $\log R$ and is false for small $R$, and the
  proof of Theorem 4(a) uses $H\le C\sqrt{\log R}$.
* **V2-5 (optional; constructor's file only).** The ledger row MRW; see §9.4.
* **V2-6 (optional).** Lemma 5.1 and Theorems 1.6 and 1.8 of [Pri26] carry arXiv numbers (version 1, the only arXiv version). The
  sheet already cites Theorems 1.6 and 1.8 this way.
  * If the recorder can open the AIHP version, check the three numbers there.
  * Otherwise add "(numbering of the arXiv version)" once, as the sheet already does for RV19 and BMR20.

### 9.6 Answers to the coordinator's five points

1. Lemma 8.3 and the proof of (∗): CONFIRMED, line by line (§9.1).
2. Lemma 7.4a and the BMW conclusion: CONFIRMED (§9.2).
3. C1 and C2: the theorem and lemma numbers, the hypotheses, the quoted statements and the enclosed-extremum deduction are right
   (§9.3).
   * Hegde's Theorem 1.3 gives special cases of 4(b) for $s<m$ under (A) or (B), with the rate $e^{-R^{s+o(1)}}$ for the smaller
     event $\{N_S=0\}$.
   * His proof of Theorem 1.1 has the architecture of our Theorem 1, so the credit for Theorem 1 itself should name it, with "no new
     method".
   * It does not anticipate Theorem 1: it proves nothing about nodal counts.
4. The final LaTeX is in §9.7. Item (15)'s credit needs no change (§9.7(e)).
5. No statement changed silently (§9.4).

### 9.7 Final sheet text that I would accept

**(a) Items (16)–(18),** to follow (15) in the list of "Our progress":

```latex
\item[(16)] \emph{Lower tail under a Cameron--Martin condition.} Let $F$ be a centred stationary Gaussian field on $\R^m$, $m\ge1$,
whose spectral measure $\rho$ satisfies $\int|\lambda|^{2+2\alpha}d\rho<\infty$ for some $\alpha>\frac m{m+1}$ and is not supported
on a linear hyperplane, and let $H$ be its Cameron--Martin space. Suppose that
\[
\sum_{k\in\Z^m}\sup_{k+[0,1]^m}|h|^2\le C_{CM}\|h\|_H^2\qquad(h\in H).
\]
This holds for $F=q*W$ with $q$ continuous and $\int\sup_{|y|\le1}|q(x+y)|\,dx<\infty$, and whenever $\rho$ has a density $p$ with
$\sum_{j\in\Z^m}\operatorname{ess\,sup}_{j+[0,1)^m}p<\infty$ (for instance $p\le C(1+|\lambda|)^{-m-\eta}$ with $\eta>0$, or $p$
bounded with compact support). It implies that $\rho$ has a bounded density, and it does not follow from that. With $N(F-\ell;U)$
and $N_S(R;F-\ell)$ as in (11), let $\nu(\ell)=\sup_{t>0}t^{-m}\E N(F-\ell;(-\frac t2,\frac t2)^m)\in[0,\infty]$. Then for every
$\ell\in\R$, every $\kappa<\nu(\ell)$ and every bounded open convex set $S\ni0$ there are $c=c(\kappa,\ell,F)>0$, not depending on
$S$, and $R_0=R_0(\kappa,\ell,F,S)<\infty$ with
\[
\P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\le e^{-c\operatorname{vol}(RS)}\qquad(R\ge R_0).
\]
In particular, let $F$ be the limit field of the band-limited ensembles of \cite{BMW19}, with spectral measure uniform on
$\{a\le|\lambda|\le1\}$, $0\le a<1$, $m\ge2$. The number of nodal domains of $F$ lying in $B(R)$ lies between the numbers of
components of $Z(F)$ contained in $B(R)$ and in $B(R+1)$, so it satisfies the nodal lower concentration property of \cite{BMW19}
(whose constant is $\nu(0)$ here) with an exponentially small bound.
\item[(17)] \emph{Kostlan's ensemble: every level and every open set.} Let $f_n$ be as in (8), let $\nu_{BF}(\ell)$ be the constant
$\nu(\ell)$ of (16) for the Bargmann--Fock field on $\R^m$ (so $\nu_{BF}(0)=\nu_{BF}$), and for open $U\subset\mathbb S^m$ let
$N(f_n-\ell;U)$ be the number of components of $\{f_n=\ell\}$ contained in $U$. For every $m\ge1$, $\ell\in\R$, non-empty open
$U\subset\mathbb S^m$ and $\kappa<\nu_{BF}(\ell)$ there are $c=c(\kappa,\ell,m)>0$ and $n_0=n_0(\kappa,\ell,m,U)$ with
\[
\P\{N(f_n-\ell;U)<\kappa\operatorname{vol}(U)\,n^{m/2}\}\le e^{-c\operatorname{vol}(U)\,n^{m/2}}\qquad(n\ge n_0).
\]
\item[(18)] \emph{The spectral density must be bounded.} Let $F$ be a centred stationary Gaussian field on $\R^m$ whose spectral
measure $\rho$ satisfies $(\rho1)$--$(\rho3)$ of \cite{NS16}, and let $S$ be a bounded open convex set containing $0$.
(a) If $\rho(B_r(0))/(r^m\log\frac1r)\to\infty$ as $r\to0$, then there are $c=c(S)>0$ and $C,R_0<\infty$, depending on $F$ and $S$,
with
\[
\P\{N_S(R;F)=0\}\ge\tfrac14\exp\bigl(-C\log R/\rho(B_{c/R}(0))\bigr)=e^{-o(R^m)}\qquad(R\ge R_0).
\]
(b) Suppose that $m\ge2$, that $F$ has $C^2$ paths, and that the restriction of $\rho$ to some bounded open set is not absolutely
continuous with a bounded density. Then $R^{-m}\log\P\{N_S(R;F)<\varepsilon\operatorname{vol}(RS)\}\to0$ as $R\to\infty$, for every
$\varepsilon>0$. So for $m\ge2$ and $C^2$ paths, a lower tail at speed $R^m$ (for some $\varepsilon\in(0,\nu)$) forces $\rho$ to
have a locally bounded density.
```

**(b) Credit for (16)–(18),** to follow the credit for (15):

```latex
(16) and (17) are the lower-deviation step of the argument of \cite{NS09}, run without an exceptional set as in the shorter proofs
of (13) and (15): only components witnessed by values above $\mu$ and below $-\mu$ inside a set on whose boundary $|F-\ell|>\mu$
are counted, the count is truncated per tile, and a reverse-Markov bound for its mean replaces the median. No new method is
claimed. The Cameron--Martin condition is a restriction estimate of a known kind (compare \cite[Lemma~5.1]{Pri26} and
\cite[Lemma~4.1]{Heg26}). The proof of \cite[Theorem~1.1]{Heg26} is an argument of the same architecture (a local statistic averaged
over separated balls, a restriction estimate for Cameron--Martin shifts, and Gaussian concentration) for critical-point holes of
smooth stationary fields; it does not concern nodal counts. We have not found this use of the step in print for the nodal count of
fields that are not eigenfunction fields. The resulting statements are new as far as we can tell beyond (1), (8), (11), (13) and
(15); examples are the band-limited limit fields, for which \cite{BMW19} state that even the nodal lower concentration property is
not known, and (17) for $\ell\ne0$ or $U\ne\mathbb S^m$. For $m=1$, level $0$ and a bounded continuous spectral density, the
volume-speed lower tail is due to \cite{BDFZ20}. The mean-value inequality for the Bombieri norm used in (17) is standard.
(18)(a) is the shift argument of the sharpness part of (11) (see also \cite{FFM26}); no novelty is claimed. (18)(b) is new as far
as we can tell in this generality (every $\rho$ whose restriction to some bounded open set has no bounded density, $m\ge2$).
Special cases are known with rates. A compact component of $Z(F)$ contained in $RS$ bounds a domain in $RS$ on which $F$ has an
interior extremum (Hegde \cite[\S1]{Heg26} makes this observation for the random plane wave), so $N_S(R;F)=0$ whenever $\nabla F$
has no zero in a ball containing $RS$. \cite[Theorem~1.3]{Heg26} bounds the probability of the latter below by $e^{-R^{s+o(1)}}$
for symmetric, compactly supported, $s$-Ahlfors-regular spectral measures whose support spans $\R^m$, under its condition (A) or
(B); for $s<m$ these measures have no bounded density. For $m=2$ and spectral measures on the unit circle with a positive density
whose square root is $C^5$, \cite[Theorem~1.8]{Pri26} gives $\P\{N(R;F)\le\kappa\pi R^2\}\ge e^{-C_\kappa R}$ for every small
$\kappa>0$.
```

**(c) Replacement credit sentences for (1), (8) and (11).**

For **(1)**, insert after "… are standard in planar Gaussian percolation \cite{MV20}." and before "(2) is elementary":

```latex
The lower tail in (1) also follows from the lower-deviation half of the argument of \cite{NS09} (Gaussian isoperimetry in the
Cameron--Martin space), as we noticed after (1) and (11) were verified; see (16). Suppose $\sum_{k\in\Z^2}\sup_{k+[0,1]^2}|h|^2\le
C\|h\|^2_H$ for $h$ in the Cameron--Martin space $H$; this holds for $q*W$ whenever $q$ is continuous and
$\int\sup_{|y|\le1}|q(x+y)|\,dx<\infty$, in particular under (W1) and (W2). Then a shift of Cameron--Martin norm
$s\sqrt{\operatorname{vol}(RS)}$ exceeds $\mu$ in sup norm on only a small fraction of the tiles. On the remaining tiles every
component witnessed by a connected open set $V$, with $|F|>\mu$ on $\partial V$ and values above $\mu$ and below $-\mu$ in $V$,
survives. With a reverse-Markov bound for the witnessed count truncated per tile, this gives speed $\operatorname{vol}(RS)$ at every
level. In \cite{NS09} this step goes through an exceptional set that uses the eigenfunction property; for the lower tail alone the
exceptional set is not needed. The route uses no finite-range approximation and no rate of decay of correlations, although the
condition forces a bounded spectral density. The condition is a restriction estimate of a known kind (compare
\cite[Lemma~5.1]{Pri26} and \cite[Lemma~4.1]{Heg26}), and the proof of \cite[Theorem~1.1]{Heg26} has the same architecture, with
Gaussian concentration, for critical-point holes. No new method is claimed for the route.
```

Also, in the credit for (1), replace "the new ingredients are the stability lemma and the Borell--TIS bound" by "the new ingredients
of the paper's proof are the stability lemma and the Borell--TIS bound".

For **(8)**, insert after "… for $m=1$ no novelty is claimed \cite{ANW25}." and before "A finite-range approximation of Kostlan's
ensemble …":

```latex
The lower tail in (8) also follows, for every level and every open subset of $\mathbb S^m$, from the lower-deviation half of the
argument of \cite{NS09}, as we noticed after (8) was verified; see (17). The ingredients are Gaussian isoperimetry for the Bombieri
norm; the standard mean-value inequality at scale $n^{-1/2}$, which bounds the sum of $\sup|P|^2$ over separated cells of size
$n^{-1/2}$ by a constant times $\|P\|_B^2$, uniformly in $n$ (it plays the role of the restriction estimates of
\cite[Lemma~5.1]{Pri26} and \cite[Lemma~4.1]{Heg26} for stationary fields); and the local convergence of $f_n$ to the
Bargmann--Fock field. That route does not use the white-noise representation, the cut-off or the complexified kernel bounds, which
remain needed for (10). No new method is claimed for it.
```

For **(11)**, insert after "… $\beta>m$ is sharp in (11), and $\beta>2$ cannot be replaced by $\beta\ge2$ in (1).":

```latex
As for (1), the lower tail in (11) also follows from the lower-deviation half of the argument of \cite{NS09}, as we noticed after
(1) and (11) were verified; see (16). That route needs only (W3), continuity of $q$, $\int\sup_{|y|\le1}|q(x+y)|\,dx<\infty$ and
$\int|\lambda|^{2+2\alpha}|\hat q(\lambda)|^2d\lambda<\infty$ for some $\alpha>\frac m{m+1}$. Under these weaker hypotheses it gives
the bound for every $\kappa<\nu(\ell)\in[0,\infty]$ in place of $\nu(\ell)-\varepsilon$; the facts $0<\nu(\ell)<\infty$ are proved
under (W1$_m$)--(W3). Its key estimate is a restriction estimate of a known kind (compare \cite[Lemma~5.1]{Pri26} and
\cite[Lemma~4.1]{Heg26}). No new method is claimed for it. Cameron--Martin shifts of the kind used for the sharpness statement also
give lower bounds for critical-point holes \cite[Theorem~5.1]{Heg26}.
```

**(d) Bibliography.** Add, for instance after \bibitem{Pri26}:

```latex
\bibitem{Heg26} A.~Hegde, \emph{Critical point holes in smooth Gaussian fields}, arXiv:2612.12353 (2026).
```

\bibitem{Pri26} already exists and needs no change (but see V2-6 on numbering). All other keys used above exist in the sheet:
NS09, NS16, BMW19, BDFZ20, FFM26 and MV20. If a citation for the mean-value inequality in (8) is wanted, it needs a new entry
(Gayet–Welschinger 2014, as in §7.2).

**(e) Item (15): no change.**

* Its credit already claims no new probabilistic method. It names the lower-deviation step of \cite{NS09}, with the sub-mean-value
  inequality for holomorphic sections at scale $d^{-1/2}$ as the analytic input.
* Hegde treats neither nodal counts nor real algebraic ensembles.
* No new item changes the scope of (15)'s novelty claim. (17) extends (8), the Kostlan case of (15), to other levels and to open
  subsets.
* An optional clause after "as the analytic input" would match the sentence for (8): "(it plays the role of the restriction estimates
  of \cite[Lemma~5.1]{Pri26} and \cite[Lemma~4.1]{Heg26} for stationary fields)". It is not required.

**(f) Optional: proof notes and the audit record.** These restate audited proofs, for the recorder's use.

The proof notes, to follow those for (15):

```latex
(16): count only the components of $Z(F-\ell)$ witnessed by a connected open set $V$ with $|F-\ell|>\mu$ on $\partial V$ and with
values of $F-\ell$ above $\mu$ and below $-\mu$ in $V$. They survive every perturbation of sup norm less than $\mu$, and as
$\mu\downarrow0$ their number in a cube increases to the full count (a Bulinskaya estimate). Tile $RS$ by cubes of a large fixed side
and truncate the witnessed count per cube; for suitable $\mu$ and side its mean exceeds $\kappa\operatorname{vol}(RS)$ by a fixed
multiple of $\operatorname{vol}(RS)$, so by reverse Markov the set where it exceeds $\kappa\operatorname{vol}(RS)$ by half that margin
has probability bounded below, uniformly in $R$. By the Cameron--Martin condition a shift of norm $s\sqrt{\operatorname{vol}(RS)}$
exceeds $\mu$ in sup norm on at most $C_{CM}s^2\operatorname{vol}(RS)/\mu^2$ unit cubes, so for small $s$ it costs less than half the
margin, and Gaussian isoperimetry gives $e^{-c\operatorname{vol}(RS)}$. The amalgam case of the condition is an estimate of
Plancherel--P\'olya type. Nodal domains are compared with components through the bounded complementary component of each compact
component of $Z(F)$ (Jordan--Brouwer). (17): the same on $\mathbb S^m$ with cells of size $n^{-1/2}$, the mean-value inequality for
the Bombieri norm in place of the Cameron--Martin condition, and lower bounds for the means of the truncated cell counts from the
local convergence of $f_n$ to the Bargmann--Fock field. (18)(a): a Cameron--Martin shift by a positive low-frequency bump of height
of order $\sqrt{\log R}$, with the Borell--TIS inequality for $\sup_{R\bar S}|F|$, as in the sharpness part of (11). (18)(b): the
hypothesis gives balls $B_{c/R}(\lambda_0)$, with $\lambda_0$ in a fixed bounded set, of $\rho$-mass much larger than $R^{-m}$, and
a shift by a large multiple $A$ of a normalized spectral bump on such a ball costs $o(R^m)$ in squared Cameron--Martin norm. The
shifted field has at most $\delta(A)\operatorname{vol}(RS)$ components in $RS$ in mean, with $\delta(A)\to0$. Indeed every compact
component has, for each direction $e$, a point where the gradient is parallel to $e$. A Kac--Rice upper bound for these points,
averaged over $e$ in a small cap of directions (Sard's theorem for the Gauss map and Fatou's lemma, so $C^2$ paths suffice), is small
because at every point either the shift or its derivative in a fixed transverse direction is large. A Cameron--Martin inequality
then transfers the bound to $F$ at the cost $e^{-o(R^m)}$.
```

The audit record line: "items (16)--(18): \texttt{targets/ns09-lower-tail/AUDIT.md}".

The "Still open" list could gain one clause: "the lower tail at speed $R^m$ for stationary fields with a bounded spectral density
outside the Cameron--Martin condition of (16), and for locally bounded spectral densities that are unbounded at infinity (between
(16) and (18))".

## Progress log

* 08:54 PT: first audit (§0–§8) complete and reported to the coordinator.
* 09:21 PT: request to confirm version 2 received.
  * Checksums of version 2 taken: md5 20d99f50fa9c4c8284a648e4240d17a8, 1088 lines.
  * Version 1 obtained read-only from commit 0341f797; diff made in /tmp.
* 09:21–09:35 PT:
  * diff read;
  * Lemma 8.3, (∗) and Lemma 7.4a checked;
  * Hegde's source and Lakshmi Priya's source read in /tmp, and both arXiv version histories fetched;
  * BMW19's display number counted;
  * the sheet's items (11)–(15), proof notes, credit paragraph and bibliography read.
* 09:35 PT: §9 written; STATUS line and pointer at the top updated.
