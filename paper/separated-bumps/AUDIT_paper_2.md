Curated by Paata Ivanisvili

# Paper audit 2: `paper/separated-bumps`, draft 2 ("The separated bump theorem: a short proof and extensions")

Audited file: `main.tex`, md5 `5aabd6bdb5c04a1f14b0740294e820e6` (unchanged at the end), 15 pages. Started 22 December 2026, 03:38 PT; first version 04:15 PT; final version 04:31 PT. `AUDIT_paper_1.md` was not opened, neither before nor after the verdict. Disclosure: I am reader B of Pavlov's preprint for this project (`catalog/recheck/deep_check_N020_N021_B.md`).

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 1 (credit), MINOR 16.** All fixes are in `code_audit2/fixes.diff` (tested: 15 pages, no warnings).

- **Every proof in the paper is complete and correct.** This includes the three parts that only one person had read: the normalization at the end of Section 5, Section 7.1 for $0<\sigma\le1$, and Section 7.3. No statement of a theorem has to be changed, except for a meaningless restriction on $N$ in Theorem 1.4 (F8).
- **MAJOR (F1), Section 7.3: missing credit for the example.** Up to rounding, the weights are the published example of Sawano, Sugano and Tanaka, *Muckenhoupt–Wheeden conjectures for fractional integral operators*, J. Math. Anal. Appl. 449 (2017), 456–463. The same proof is in H. Tanaka, RIMS Kôkyûroku 2041 (2017), 134–143, Proposition 2.4, which I read: Cantor sets with constant branching, chosen such that $|Q|^{\gamma/n}\langle w\rangle_Q$ is constant on the retained cubes. The paper names only He ("weights of the same kind"), but He himself says that a part of his result follows from their example. The conclusion about Rahm's conjecture is new as far as I can tell; the weights are not.
- **Is the rest enough for a paper?** Yes. Theorem 1.6 proves a published conjecture of Lerner, and Theorem 1.5 removes the loss in the separated entropy condition for all $p\ne2$, which Lacey and Spencer had left open. Both are new as far as I can tell. The short proof, general growth functions, the optimal dependence on the integrals and Section 7.3 come in addition. The paper does not claim Pavlov's theorem.
- **Two stronger results** are in separate optional diffs with complete proofs (Section 7). They need a second check before use.

## 2. Statements and proofs

"Before" is the number of checks according to STATUS.md. All rows were read line by line and re-derived.

| Item | Before | Verdict | What I checked |
|---|---|---|---|
| Lemma 2.2, Prop. 2.1 | published | VALID | Both testing theorems re-proved from the text (nesting of $\alpha(Q)$, $\beta(Q)$; maximality of $R(x)$; $2^p\eta=\frac12$; finiteness of $\sup\lambda^pv(\Omega_\lambda)$). Hypotheses of Lerner's Theorem 3.1 and of Lerner–Nazarov, Def. 2.1, Thm. 3.1, Rem. 3.2, Lemma 6.6 compared with the sources; Carleson constant $\frac32$ gives (2.1). |
| Lemma 3.2 | 2 | VALID | $u_{F_i}\le2^{-(m-i)}u_{F_m}$, the two cases for $N_{F_i}$, the factor $4^{p-1}$ for $v_Q$, all $1<p<\infty$. |
| Lemma 3.3, (3.7) | 2 | VALID | $i(F)$ distinct along chains; only (A), (B) are used. |
| Lemma 3.5, Lemma 3.4 | 2 (writer, hostile audit) | VALID | $r(Q)\le l(Q)<r_*(F,j)$; $\pi(Q')\subsetneq Q$; bad cubes $\le\frac12u(Q_0)$; $\frac34+\frac78-1=\frac58$; every cube of $\mathcal P$ except $Q_0$ is a part exactly once; $Q$ is a part of $\pi(Q)$; $\frac12\log8>1$; $M\le2+2\log(N+1)$. |
| Prop. 3.1 | 2 | VALID | The classes are a partition; geometric mean of (3.9) and (3.10); $P(l+1+\log P)\le(l+1)P^2$. |
| Theorem 1.1 | 3 | VALID | (A): $s/8<2^m<s$, $g(2^m)>2^{-r-7}$, $m\ge-r-5$; (B), (C). Two small points of order (F12, F13). |
| Corollaries 1.2, 1.3 | 3 | VALID | $\overline{A}_1\in B_p$ gives $I_1<\infty$ without doubling; $\Phi(0)\ne0$. |
| Theorem 1.4 | 2 (not in the blind reconstruction) | VALID | All three ranges of $\lvert I\rvert$, both conditions, the lower bound, duality for $I_2$. $\Phi(0)=0$ is used and should be said (F14). |
| Section 5, normalization | **1** | **VALID** | $\Phi^*$ is admissible; $\Phi(ct)/\Phi(c)\le\Phi^*(t)\le\Phi(ct)/c$; $\Phi(cs)\le\Phi(c)\Phi^*(s)$; the norm inequality. Tested on 400 random growth functions. |
| Theorem 1.5 | 3 | VALID | (4.4), the choice of $t_r$, (4.5); also with the $L\log L$ form. |
| Theorem 1.6 | 3 | VALID | $m_i$ for $i\ge1$, $i\le-2$, $i\in\{-1,0\}$; scaling to $\inf\psi=1$; no crossing cubes. |
| Section 6 | 2 | VALID | (6.1) with one $\lambda$ for all cubes; $\kappa_F\ge\frac12\kappa'_F$; the generations of $\mathcal G$. |
| Section 7.1 | **1** | **VALID** | From the definition $s=1/(\Phi\Phi')$, $\Psi=\Phi'$: $L=\log\frac1s\sim\log t$ and $d\Psi/\Psi\sim dL/L$; Lemma 2.1 of the source for $\Psi_0$; Cauchy–Schwarz gives $\int^\infty dL/(L(\log L)^{(1+\sigma)/2})<\infty$, so $\sigma>1$. |
| Section 7.3 | **1** | **VALID** | $X_k\le P_k\le2X_k$; $c_k\le\frac14\beta^n$; $w(Q)=1/P_k$; the three ranges of $\ell$; the final bound $CN^{(1+\delta)/\min(p,p')}$. The inequality (7.1) is Rahm's Conjecture 2.1 for $p=q$, raised to the powers $p$, $p'$. Numerical test: Section 6. |

## 3. Fixes

Exact old and new texts, each old text occurring once: `code_audit2/make_fixes.py`.

| No. | Class | Place | Change |
|---|---|---|---|
| F1 | **MAJOR** | 7.3, 1.4, bibliography | Credit for the weights to Sawano–Sugano–Tanaka; two new references. "What is new" now lists the failure of Rahm's conjecture for positive order, "for which we use known weights". |
| F2 | MINOR | 1.4 | Pavlov: for Young functions (A)–(C) are his Lemma 2.2, and the counting argument of Lemma 3.3 gives his (13) and (24). |
| F3 | MINOR | 1.4 | Zhou, Section 8: "all finite Young functions"; he proves two auxiliary estimates for $p=2$ (Propositions 8.1, 8.2) and outlines the other changes. |
| F4 | MINOR | 1.1 | "is not mentioned in these preprints": Zhou's introduction mentions the weak type inequalities of Cruz-Uribe and Pérez. Now "is not treated". |
| F5 | MINOR | 1.1 | Lerner "wrote in 2022": the cited arXiv version is of August 2020. |
| F6 | MINOR | abstract | "The constants depend linearly on these integrals": the bound for the norm contains the powers $1/p$ and $1/p'$. Now "The dependence of the constants on these integrals is optimal." |
| F7 | MINOR | 1.2 | "contained in [Pa], up to this remark" becomes "a consequence of [Pa] and [LSU]". |
| F8 | MINOR | Theorem 1.4 | "$N<\sup_t\Phi(t)$": this supremum is always $\infty$. Now "$N\ge1$". |
| F9 | MINOR | 1.3 | $M$ is defined (cubes, not centred); the constant $2^n$ in (4.4) needs this. |
| F10 | MINOR | 1.4 | Bounds with an additional factor are due to Lacey and Li; Lerner's Section 5.1 attributes them so. One sentence on Kakaroumpas (Trans. AMS 375 (2022)), whose title names the conjecture. |
| F11 | MINOR | 3.5 | $\mathcal G\ne\emptyset$ before the maximum is taken. |
| F12 | MINOR | 4.1 | $\lambda_Q>0$ is proved before (4.1) uses it. |
| F13 | MINOR | 4.1 | $u=\lambda_Qg\Phi$ holds almost everywhere on the set, since $\Phi(u/\lambda_Q)$ can be infinite on a null set. |
| F14 | MINOR | 5 | $\Phi(0)=0$ follows from the hypothesis and is used twice. |
| F15 | MINOR | 7.1 | The Bellman function of the source has infinitely many variables; the condition on $\varepsilon$ is used for its part of four variables. |
| F16 | MINOR | bibliography | arXiv number of [RS]. |
| F17 | MINOR | preamble | Two unused macros. |

## 4. Credit: Pavlov, Zhou, Cen

| Source | What the paper says | Comparison with the original |
|---|---|---|
| Pavlov | strong type for all Young functions and all $p$ (Thm. 1.1); testing inequality with a constant linear in the integral (Thm. 1.2); entropy of $\lfloor\log_2u\rfloor$ (Thm. 3.1); weak type not stated by him, but a consequence | exact. Missing: his Lemma 2.2 and (13), (24) (F2) |
| Zhou | $p=2$, doubling, $\Phi_i(t)/(t\log t)$ increasing (Thm. 2.5, Rem. 7.2); entropy bumps for $p=2$ with the first power (Thm. 2.6); general statement and outline in Section 8; supermartingale property | exact, up to F3 and F4 |
| Cen | testing inequality for all $p$ if $\alpha$ is constant on $[1,B]$, factor $1+\log B$ (Lemma 2.3); one-weight bound; the power of the logarithm is optimal | exact (Lemma 2.3, Thm. 1.2, Cor. 1.3) |

The sentence that Pavlov's proof can be adapted to growth functions is right: his (8) holds with $2^h$ instead of $2^{h/p}$, and his Lemma 2.1 is replaced by the hypothesis $I_1<\infty$.

## 5. Citations and earlier work

**Originals opened** (own copies in `/tmp`, versions as cited): Nazarov–Reznikov–Volberg v4 (all quotations are verbatim; Theorems 3.1, 3.2, §1.2, §2, §4, §9 (27)), Cruz-Uribe–Reznikov–Volberg v4, Pavlov 1.0, Zhou v2, Cen v1, Wu v1, He v1, Rahm v2, Lerner 2020 v2, Lerner 2016, Lerner–Nazarov, Lacey–Sawyer–Uriarte-Tuero v4 (1.8, 1.11), Lacey–Spencer (1.6 and the remark on sharpness), Treil–Volberg (2.6, Section 9, Remarks 9.1, 9.2), Li (5.1), Kakaroumpas, Tanaka; main theorem and introduction of Hytönen–Pérez (with the reverse Hölder inequality), Hytönen–Lacey, Lacey 2016, Treil, Nazarov–Reznikov–Treil–Volberg, Rahm–Spencer and Anderson–Cruz-Uribe–Moen. All numbers of statements are right. Volumes, issues and pages of the 17 entries with a DOI in the Crossref index agree. Not opened, bibliographic data only: Pérez 1995, Cruz-Uribe–Pérez 1999, Lerner 2013; what is quoted from them is confirmed by the introductions of Cruz-Uribe–Reznikov–Volberg and of Wu. Of the article of Sawano, Sugano and Tanaka I saw the abstract, the introduction and the two theorems; the complete proof I read in Tanaka's text. The companion paper [Bel] proves what is quoted.

**Status of [He].** Zenodo removed its copy on 18 December 2026 (note of the repository: "User was blocked"). The link in the paper works. I re-derived the main estimates for one block of his example; they are right. The paper does not depend on it.

**Search for earlier proofs** (03:55–04:17 PT): arXiv (25 queries), Crossref (6), DataCite with Zenodo (9), HAL (6, no hit), zbMATH (6), lists of citing papers for eight sources (none could be obtained for Rahm–Spencer), World Research State (index of 12195 titles), Hexagon (11 searches, nothing on this subject), three web searches. OpenAlex was not available. Result: no other proof of Theorem 1.5 for $p\ne2$ or of Lerner's conjecture (6.4), and no earlier counterexample to Rahm's conjecture. No later version of Pavlov, Zhou, Cen or Wu.

## 6. Numerical controls (not used as arguments)

- **Section 7.3**, $n=1$, $\gamma\in\{0.4,0.5,0.75,0.8\}$, $p\in\{1.5,2,3\}$, three ways to choose the subintervals. (a) Search over intervals, up to $N=11$ for the smaller $\beta$: $t\le3.9$, and $X_k\le P_k\le2X_k$. (b) Scale by scale up to $N=10^4$: the right side of (7.1) divided by $N^{(1+\delta)/\min(p,p')}$ changes by less than $10\%$ between $N=100$ and $N=10^4$, and the left side is $N+1$ in these examples. For $p=2$, $\delta=0.1$, $\gamma=0.5$ the quotient left/right is $0.64,\ 1.5,\ 4.2,\ 11.9$ for $N=10,10^2,10^3,10^4$.
- **Section 3**: 450 random sparse trees with abstract labels and minimal sets $W(i,r)$, 535 crossing cubes: no violation. Two crossing cubes of the same class were never nested, so the entropy bound (3.11) was tested only trivially; it rests on the proof, which I checked by hand.
- **Section 5**: the normalization for 400 random growth functions; the optional version of Theorem 1.4 for 9 functions, among them staircases with very long plateaus.

## 7. Optional results (each needs a second check)

Apply in this order after `fixes.diff`; each stage compiles without warnings.

1. **`optional_1_sharpness.diff`: Theorem 1.4 for every growth function with $\Phi(0)=0$**, without the hypothesis on $\Phi(t)/t^\theta$, with constant $1$ in the bump condition and a shorter proof. The idea: take $v(x)=(2^{-m}\Phi^{-1}(2^{m-1}x))^{p-1}$. The shift by a factor $2$ makes (5.1) unnecessary, because $\Phi^{-1}$ is only compared with itself at a larger point; Fubini's theorem gives the lower bound. It replaces the normalization paragraph and **answers the first open point of Section 7.4**: the convergence of the integrals is necessary for all growth functions with $\Phi(0)<1$, and it is not necessary for $\Phi(t)=\max\{1,t\}$, where $\Phi(0)=1$.
2. **`optional_2_fractional.diff`: a sufficient condition for (7.1)**, $\int_0^\infty\psi(t)^{-1/\max(p,p')}\frac{dt}t<\infty$, with a proof of ten lines. With the example of Section 7.3, for $p=2$ and $\psi(t)=(1+\lvert\log_2t\rvert)^{1+\delta}$ the estimate is true for $\delta>1$ and false for $0<\delta<1$. This answers a part of the last open point.

I recommend the first one: it is stronger and shorter than the printed text.

## 8. House style

Author line, `pdfauthor` and the bibliography entry of the companion paper: "Curated by Paata Ivanisvili". The disclosure sentence occurs exactly once, in the unnumbered Acknowledgments. No other names of products, companies, models or assistants, no e-mail address. Creator and Producer are empty. The PDF in the folder corresponds to the TeX file (same number of pages and same size after my own compilation). No warnings, no overfull boxes, every reference is cited.
