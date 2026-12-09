STATUS (2026-12-09 02:56 PT): VERIFIED (hostile + blind), second pass: Lemma D (Question 9.1 ⇔ one Sidon set + one set with R ≤ 2), Proposition F (uniform constants for {D₁x ∈ F₁} ∩ {D₂x ∈ H}), Proposition C (progressions ≤ 9; c_{9.1}(1/4) ≤ 2.12·10⁻¹⁵) (AUDIT.md). N132 PARTIAL; question open.
# NOTE — zygmund-union (P005-Q3, problem N132)

Locked note. Sources: `catalog/papers/P005.md` (block P005-Q3), `catalog/openness/E1_uncertainty.md` (block P005-Q3, also
P004-Q3/Q4, P005-Q4), `problems/N132-*/problem.tex`; key statements re-checked in Nazarov's archived English draft
(`paper.tex`, dated 28/DEC/1992, 5506 lines; kept in /tmp, not in the repository), §3.4, lines 3694–4262.

## 1. Source (verbatim)
F. L. Nazarov, *Local estimates for exponential polynomials and their applications to inequalities of the uncertainty
principle type*, Algebra i Analiz 5 (1993), no. 4, 3–66; St. Petersburg Math. J. 5 (1994), 663–717 (no arXiv). Chapter 3,
§3.4 "The Zygmund theorem on the unit circle", remark after Theorem 3.6 and Corollary 3.7 (draft lines 3778–3784):

> Unfortunately, condition (3.1) plays the same crucial role in our proof as it did in original Zygmund's proof. It remains
> unclear, for example, whether the estimate of the constant $C(E,\Lambda)$ depending only on the measure of $E$ is possible if
> $\Lambda$ is a union of two spectra, each of them satisfying (3.1).

(3.1): for $\Lambda=\{m_k\}\subset\mathbb Z$, $R(\Lambda):=\sup_{r\ne0}\#\{(k',k''):m_{k'}-m_{k''}=r\}<\infty$
(ordered pairs; $R(\Lambda)=1$ for Sidon sets). (3.2): $\|f\|_{L^2(\mathbb T)}^2\le C(E,\Lambda)\int_E|f|^2d\mu$ for all
$f\in L^2$ with $\operatorname{spec}f\subset\Lambda$; $C(E,\Lambda)$ = best constant; $\mu$ = normalized Lebesgue measure.

## 2. Precise statements to attack
Notation: $L^2_\Lambda=\{f\in L^2(\mathbb T):\operatorname{spec} f\subset\Lambda\}$; $\mathcal Z_R=\{\Lambda\subset\mathbb Z: R(\Lambda)\le R\}$.
- **(S) strong form.** For every $R\ge1$ there is $F_R:(0,1]\to(0,\infty)$ with $C(E,\Lambda_1\cup\Lambda_2)\le F_R(\mu(E))$ for all
  $\Lambda_1,\Lambda_2\in\mathcal Z_R$ and all measurable $E$, $\mu(E)>0$.
- **(W) weak form.** For all $\Lambda_1,\Lambda_2\in\mathcal Z_R$ and $m>0$: $\sup\{C(E,\Lambda_1\cup\Lambda_2):\mu(E)\ge m\}<\infty$.
- Interpretation fixed: "estimate depending only on the measure of $E$" = (W) for each fixed $\Lambda$ (Nazarov's own Theorem 3.6
  is the stronger uniform-in-$R$ version, i.e. (S) for one spectrum). Both are attacked. WLOG $\Lambda_1\cap\Lambda_2=\emptyset$
  (replace $\Lambda_2$ by $\Lambda_2\setminus\Lambda_1\in\mathcal Z_R$); then $\|g+h\|^2=\|g\|^2+\|h\|^2$ for $g\in L^2_{\Lambda_1}$, $h\in L^2_{\Lambda_2}$.

## 3. Known results (with exact statements)
- Zygmund (1948): $R(\Lambda)<\infty\Rightarrow C(E,\Lambda)<\infty$ for every $E$, $\mu(E)>0$.
- Nazarov, Theorem 3.6 (draft l. 3754): $R(\Lambda)<\infty\Rightarrow C(E,\Lambda)\le\exp\{B(\varepsilon,R(\Lambda))/\mu(E)^{2+\varepsilon}\}$;
  Corollary 3.7: $\int\log^{1/2-\varepsilon}(1+1/|f|)<\infty$. Lower bound $\exp\{B/\mu(E)^{1-\varepsilon}\}$ for some Zygmund $\Lambda$ and
  arcs (Mandelbrojt, §4.3).
- Structure of Nazarov's proof (draft l. 3907–4262): (i) $\int_E|f|^2=\mu(E)\|f\|^2+\langle Q_Ef,f\rangle$ with $Q_E$ Hilbert–Schmidt,
  $\|Q_E\|_{HS}^2\le R\mu(E)(1-\mu(E))$; hence $\|f\|^2\le\frac2{\mu(E)}\int_E|f|^2$ for $f\perp V_E$, $\dim V_E\le 4R/\mu(E)$;
  (ii) translation invariance of $L^2_\Lambda$ + (i) for $E_t=\bigcap_{k\le n}e^{-2\pi ikt}E$ give $f\in EP^n_{\rm loc}(\tau,\kappa)$;
  (iii) Corollary 3.5′ (Turán-type local estimate) enlarges $E$ by $\ge\mu(E)^2/(32R)$ at cost $(BR/\mu)^{120R/\mu}$; (iv) iterate
  (difference-inequality lemma) down from $\mu\ge 4R/(4R+1)$. Only step (i) uses (3.1).
- Better bounds under extra hypotheses (all assume $R(\Lambda)<\infty$): Nazarov 1995 preprint (Hadamard gaps:
  $\exp\{B\log^{10}(2/\mu(E))\}$; $D\Lambda\in\Lambda(p)$: $\exp\{B/\mu(E)^{4/p+\varepsilon}\}$); Sartori, CMP 402 (2023), Thm 4.3/App. A.
- Mikheev (1975), as quoted in the draft (l. 3724): if $\lim_{\varepsilon\to0}\sup\{\int_E|f|^2/\|f\|^2:\mu(E)<\varepsilon,\ f\in L^2_\Lambda\}=0$
  then (3.2) holds (qualitatively, for each $E$). $\Lambda_1\cup\Lambda_2$ is a $\Lambda(4)$-set: $\|f\|_4\le 2(1+R)^{1/4}\|f\|_2$
  (since $\|g\|_4^4\le(1+R)\|g\|_2^4$ on each $L^2_{\Lambda_i}$), so Mikheev gives $C(E,\Lambda_1\cup\Lambda_2)<\infty$ for each $E$, no uniformity.
- Openness: no later work on unions found (openness check 2026-12-06). Neither (S) nor (W) known.

## 4. Case split / sub-questions
1. Reductions: (S) ⇔ finite-set version ⇔ anti-concentration $\mu\{|f|<\delta\|f\|_2\}<m$; relation (S) vs (W).
2. Shifted case $\Lambda_2=\Lambda_1+r$ (suggested angle): $\mathbb C^2$-valued Zygmund theorem; uniformity in $r$.
3. Finitely many shifts: $\Lambda_1\cup\Lambda_2\subset\bigcup_{j\le J}(\Gamma+s_j)$, $\Gamma\in\mathcal Z_R$.
4. General case: the cross operator $X_E=P_{\Lambda_1}\chi_EP_{\Lambda_2}$ (entries $\hat\chi_E(\mu-\lambda)$); needed: a uniform bound on
   the number of its singular values above $(1-\delta)\mu(E)$ (equivalently a bad subspace of dimension $n(\mu(E),R)$ for
   $T_E=P_\Lambda\chi_EP_\Lambda$, after which steps (ii)–(iv) of Nazarov apply unchanged).
5. Counterexample search: finite $A,B\in\mathcal Z_R$, $p\in L^2_{A\cup B}$, small on a set of fixed measure.

## 5. Forbidden / false routes
- The HS bound of step (i) fails for the union: $\sum_{r\ne0}|\hat\chi_E(r)|^2\#\{(x,y)\in\Lambda^2:x-y=r\}=\infty$ when $\Lambda_2=\Lambda_1+1$.
- $\Lambda(4)$ + Hölder alone gives only large sets ($\mu(E^c)\le c(R)$), not small ones; Mikheev's theorem is non-quantitative.
- Low-frequency arguments (approximating $\chi_E$ by a trigonometric polynomial of degree $L$) are not uniform in $E$: $L$
  depends on the Fourier tail of $\chi_E$, not on $\mu(E)$.
- Super-lacunary "block" examples reduce to the finite problem (no new mechanism by themselves).

## 6. Claims ledger
(N93 = Nazarov's draft; "modulo" = uses the cited results, whose statements and hypotheses are quoted in constructor_A.md.)
| # | Claim | Status | Where |
|---|---|---|---|
| C1 | (S) ⇔ finite version ⇔ anti-concentration; (S) for $R$ ⇔ (W) for all $\Lambda_1,\Lambda_2\in\mathcal Z_R$ | [proved] | constructor_A.md A1 |
| C2 | Shifted case $\Lambda_2\subset\Lambda_1+r$: $C(E)\le F_R(\mu(E))$ uniformly in $r$ | [proved, modulo N93 Cor. 3.5′] | A3 |
| C3 | Finitely many shifts ($J$ translates of one $\Gamma\in\mathcal Z_R$): bound $F_{R,J}(\mu(E))$, uniform in the shifts | [proved, modulo N93 Thm 1.4 and Cor. 3.5′] (for $J=2$ only Cor. 3.5′; audit F6); VERIFIED | A3 |
| C4 | Fixed $E$: essential lower bound $\ge\mu(E)-\sup_{r\ne0}|\hat\chi_E(r)|$ (modulo finite rank) for the general union | [proved] | A5 |
| C5 | (S)$_R$ ⇔ Lemma K$_R$ ⇔ Lemma X$_R$ ⇔ Lemma S$_R$ (uniform count of singular values of $X_E=P_{\Lambda_2}\chi_EP_{\Lambda_1}$ above $\mu(E)-\delta$) | [proved, modulo N93 Cor. 3.5′ and step (i)] | A2, A7.1 |
| C6 | Anchored unions (bounded unanchored cross multiplicity), incl. any two lacunary sequences in $\mathbb N$ (ratio ≥ $q_0>1$, bound depending on $q_0$) and unions with ≤ T heavy cross differences | [proved, modulo N93 Thm 3.6 (uniformly over $R'\le R+2$, audit F2) and Cor. 3.5′]; VERIFIED | A4, A4′ |
| C7 | (S) for finite unions of $k$ arcs and their periodizations $\{Dt\in F\}$: $C(E)\le F_{R,k}(\mu(E))$, uniformly in $\Lambda_1,\Lambda_2\in\mathcal Z_R$ | [proved, modulo N93 Cor. 3.5′ (incl. the white-interval form of $\tilde E'$)] | A6 (arcs also via §§3.1–3.2 + Lemma 3.3, A6-arc) |
| C8 | Lemma S$_R$ in general (equivalently (S), (W); equivalently $\sup_k\mathcal C_k(m)<\infty$ for every $m$, where $\mathcal C_k(m)=\sup\{C(E,\Lambda):\Lambda\in\mathcal U_R,\ E\text{ a union of}\le k\text{ arcs},\ \mu(E)\ge m\}$ is the optimal constant (not the proof bound $F_{R,k}$ of C7, whose supremum is infinite; audit F5), since extremal sets for $\Lambda\subset[a,a+N]$ are unions of $\le N$ arcs); smallest open case: dense Sidon $A$ ∪ $\{a+i(a)\}$, $1\le i(a)\le q$, $q\to\infty$ | [open] (equivalences [proved], A7.1) | A7 |
| C9 | Adversarial search: no decay of $\inf_E\lambda_{\min}(T_E)$ with size for $|\Lambda|\le 122$ | [numerical] | A7.3 |

## 7. Verification (2026-12-06 17:44 PT; details in `AUDIT.md`)
C1, C2, C3, C4, C5, C6, C7 and the equivalences of C8 passed the hostile audit (VALID or VALID WITH FIXES F1–F4) and the blind reconstruction
(level 1, all VALID): VERIFIED. Attribution: Proposition A2 is in essence Nazarov's 1995 "Main lemma" (with the bad-subspace hypothesis in place of
the HS count); the fibred decomposition of A3/A4 is that of N93 §3.5 and of Kovrijkine's 2000 thesis (Lemma 5: consecutive shifts, constant
depending on their number), so the shifted case is new only in its uniformity in the shift. C8 itself (Lemma S, i.e. (S)) remains open.

