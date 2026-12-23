Curated by Paata Ivanisvili

# Hostile audit A: `targets/disc-capacity-2/constructor_A.md` (problem N147)

Audited file: md5 91fbe9fbcfd90de0231205a99a82ad4a. Audit: Monday 21 December 2026, 22:23-23:35 PT. No `blind_*` file of the target was read. Code and outputs: `code_audit_A/`.

Notation: Lambda = log(1/cap E), l = log(1/R), c' = c + R/delta, C_0 = log(175/2), A_t = {z in D : u(z) <= -t}; R_* in (e^{-Lambda}, 1] solves R_*(Lambda - log(1/R_*)) = delta (0 < delta <= Lambda). "Paper" = `paper/disc-capacity/main.tex`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemmas 0, 1, 2, 3, 4, Proposition 5 | VALID |
| Theorem 1 | VALID |
| Theorem 2 and its consequence cap A_{c delta} >= (cap E)^{c+eps} | VALID |
| Theorem 3(a) | VALID |
| Theorem 3(b) and "Consequences" (exponent 1-c optimal; no bound k(c)(cap E)^c for fixed delta) | VALID |
| Status paragraph and Section 8: "sharp / exact order for *every* pair (delta, cap E)" | FALSE as worded: fix F1 |
| Section 7, item 4, last clause | FALSE: fix F2 (used nowhere) |
| Match with the precise form on the sheet | literal match; fair reading of the source; N147 is SOLVED in that form |
| Novelty | new as far as I can tell; all ingredients classical |
| **Overall** | **VALID WITH FIXES** (wording only; no step of any proof changes) |

I found no gap in any proof.

## 2. The proofs, line by line

**Lemma 0.** Correct. F_n increasing compact, nu(F_n) -> 1, I(nu_n) = nu(F_n)^{-2} int int_{F_n x F_n} log(1/|z-y|) -> I(nu) by monotone convergence of the kernel plus b. Only cap F >= cap F_n (inner capacity) is used.

**Lemma 1.** Correct, for mass < 1, = 1 and = 0.
- Points of T: (F3) with S = D gives u(zeta) = limsup over D <= 0. Atoms of mu on T only make u(zeta) = -oo.
- Exterior: V(y) = u(1/y) - log(1/|y|) = (mu(C)-1) log(1/|y|) - M + o(1) is bounded above at y = 0 exactly because mu(C) <= 1. For mu(C) = 1 the extension has V(0) = -M; for mu(C) < 1, V(0) = -oo. Both are allowed in (F1). Mass of mu in |z| > 1 is harmless: V is only claimed to be subharmonic. On |y| = 1 only upper semicontinuity of u and u <= 0 on T are used.
- Compact support of mu is used only through U_mu(z) <= mu(C) log|z| + o(1).

**Lemma 2.** Correct.
- For |zeta| = 1+R and y in K: |zeta-y| > R because |y| < 1. So the distance from K to T does not enter. g(zeta) >= L-l gives -delta g/(L-l) <= -delta there, and u(zeta) <= log(1+R) <= R.
- On the boundary of K only g >= 0 and upper semicontinuity of u are used; no regularity of K.
- Components of B \ K: their boundaries lie in (boundary of B) u K. Holes of K (components with boundary in K only) are included.
- The arithmetic R - delta + (1-c')delta = -c delta is right.

**Lemma 3.** Correct. S is closed because U^w is continuous off K; T > l gives S in B. q is superharmonic, bounded above by T, harmonic off S, so nu is finite and carried by S. U^w(z) + log|z| -> 0 and U^nu(z) + nu(C) log|z| -> 0 at infinity; Liouville gives h constant, then nu(C) = 1 and h = 0. So U^nu = q holds everywhere without an additive constant. I(nu) = int q dnu <= T. If T > L, then S = K and nu = w; also fine.

**Lemma 4.** Correct. d > 0 because K is compact in D; d <= h_z < R + d <= 2R <= 1.
- (i) |b_z| + h_z/2 = 1 - h_z/2. (ii) |z-b_z| = 2h_z - d, |z-z'| <= 5h_z/2, |z-y| >= h_z for |y| <= 1-d. (iii) mean of log|z'-y| over C_z = log max(h_z/2, |y-b_z|), and |z-y| <= 5 max(...).
- 5 is best possible (4.997 observed). 7/2 is not (1.50 observed); harmless.

**Proposition 5.** Correct.
- L <= l: uses c' <= 1, that is R <= (1-c) delta.
- L > l: T > l. S \ D is compact, the union of the circles is a continuous image of a compact set and lies in |z| <= 1 - d/2. S n D is Borel. Points of S on T itself are moved too (h_z = d there); this is needed because A_{c delta} is a subset of the open disc.
- z in S \ D is not in K, so U^w(z) >= T; z' in C_z has U^w(z') >= c'L + (1-c')l, or lies in K, where u <= -delta. Both cases give u(z') <= -c delta.
- z -> t_z is weakly continuous on S \ D and on S n D, so nu' is well defined and carried by F. The kernel is > -log 2 on D x D, so Tonelli applies; the diagonal has nu x nu measure 0 because I(nu) < oo.
- J <= 2 log 5 + log(1/|z_1-z_2|) needs Lemma 4(iii) for all y in C, which is what is proved.

**Theorem 1.** Correct. R and c' do not depend on K, and c'Lambda + (1-c')l = c Lambda + (1-c)l + (R/delta)(Lambda-l).

**Theorem 2.** I checked all ranges: Lambda <= 1 (including 0); Lambda > 1 with delta <= Lambda; Lambda > 1 with delta > Lambda (then Y = 1 and R = min{1/2,(1-c)delta}); c -> 1 ((1-c) log(2/(1-c)) <= 2/e); delta -> 0. The constant is absolute, and the threshold in the consequence does not depend on c.

**Theorem 3(a).** Correct in both cases. In the first case R = min{1/2, R_*} is allowed because R_* = delta/(Lambda - log(1/R_*)) <= (1-c) delta.

**Theorem 3(b).** Correct. mu_a >= 0 has mass m + (1-m) = 1 and U_{mu_a} = m log|phi_a| on D; radius r(1-a^2)/(1-r^2a^2); (6.1); Lambda(m) is continuous on (0,1], equals delta at m = 1 and tends to infinity as m -> 0, so every Lambda >= delta occurs. N <= 5R_* in both cases (largest value observed: 3.995).

**Section 7 of the report.** Items 1, 2, 3, 5, 6 are correct; item 4 needs F2. The remark that Theorem 3(a) contains Theorem 2 for delta <= Lambda is correct (R_* >= delta/Lambda).

**Cited theorems.** Statements and hypotheses are used correctly. I had no access to the book. Two of the numbers are confirmed by papers that quote them: Theorem 3.8.3, p. 79 (arXiv:1412.6713, arXiv:1501.00878) and Frostman = Theorem 3.3.4 (Ransford-Rostand, Math. Comp. 76 (2007), 1499-1520).

## 3. Match with the sheet and the source (attack point 1)

*Sheet.* "For c in (0,1) and all eps, delta_0 > 0, does delta >= delta_0 and small cap E imply cap A_{c delta} >= (cap E)^{c+eps}?" Theorem 2 states exactly this, with a threshold that does not even depend on c.

*Source* (arXiv:math/0301217v2, Section 6.2, read). The Problem on [0,1] says "estimate from below the length"; the "ideal" bound is |E|^c, the expected one |E|^{c+eps}. The disc version is "a similar question" with "capacity instead of linear measure". Logarithmic capacity has cap D = 1, as |[0,1]| = 1, so the trivial limiting cases c = 0 and c = 1 of the ideal bound persist; this supports the reading. u = U_mu - M is forced: the section is about "logarithmic potentials of probability measures", and with an entire harmonic summand only the exponent 1 survives (Paper, Proposition 3.4). The reading is fair.

*Stronger readings.*
1. k(c)(cap E)^c at fixed delta: false (Theorem 3(b); already Proposition C of the Paper).
2. The displayed question in "Precise restatement" of the sheet asks for kappa(c)(cap E)^{c+eps} *without* a condition on delta. Read literally this is false: Theorem 3(b) with delta = e^{-Lambda} gives cap A_{c delta} <= C(c) cap E. The sheet must say so next to the positive answer.
3. E in the closed disc, non-Borel E, non-compact support, u <= 0 on T only: all covered (A2 below).
4. Section 6.2 also mentions the spreading lemma. Its disc form follows from (4.1) in three lines (A3 below).
5. "Estimate from below" in the strongest sense, the order of the infimum for each (delta, cap E): known for delta <= Lambda by Theorem 3, and for delta >= Lambda by A1 below. Not known: the best constants. The source does not ask for them.
6. Length or area in the disc: not suggested by the source and not covered.

*Status.* SOLVED in the precise form (answer: yes), with the exact order; the ideal form is false. Nothing of the precise form stays open.

## 4. Required fixes

- **F1.** Status paragraph ("this is sharp for every pair (delta, cap E) up to a factor depending on c only") and Section 8 ("the exact order of the best bound for every pair (delta, cap E)"). Two things are wrong. (i) The sharp factor is R_*^{1-c}, not min{1,delta/Lambda}^{1-c}: for Lambda = 10, delta = 10^{-6} one has R_* = 4.6e-5 but delta/Lambda = 1e-7. (ii) Theorem 3 needs delta <= Lambda; for delta > Lambda Theorem 2 is not sharp (Lambda = 20, delta = 30, c = 1/2: Theorem 2 gives order e^{-10}, the truth is e^{-5} by A1).
  Replace by: "with R_* in place of delta/log(1/cap E) the bound has the exact order for every pair with delta <= log(1/cap E), up to factors that depend only on c". Or add A1 and keep "every pair".
- **F2.** Section 7, item 4, "Theorem 3(a) is then of the same order as the trivial bound" is false. Write R_* = e^{-Lambda+s}; then s e^s = delta e^{Lambda}. For delta = Lambda e^{-Lambda}/2 this gives s e^s = Lambda/2, so R_*^{1-c}(cap E)^c / cap E = e^{(1-c)s} is unbounded. The two are of the same order exactly when delta <= C e^{-Lambda}. Correct or delete the clause.
- **F3.** Section 9: add the references of Section 7 below, and credit the project's interval paper (`paper/sublevel-logarithmic-potentials`, Lemma "two-constants estimate") for the same first half of the argument (bound u by the growth of the Green function on a circle of radius R, choose R by log(1/cap)).
- **F4.** Sheet text: see Section 8 below (convention for cap E = 1; the case L <= log(1/R); the choice of R; the negative facts).
- **F5.** Section 8, consequences for the Paper: the list is incomplete. Two sentences of the Paper are now false, not only outdated; a second paper of the project is affected. See Section 9 below.

## 5. Auditor's additions (mine; short proofs; they need a second check before use)

**A1 (the range delta >= Lambda).** For every admissible triple and c in (0,1): cap A_{c delta} >= (1/175) min{1, e^{(1-c)delta} cap E}. For 0 < Lambda <= delta there is an admissible triple with equality and without the factor 1/175.
*Proof.* Let K, w, L be as in the report. u + delta - (L - U^w) is subharmonic off K, bounded above at infinity (mass <= 1), with upper limits <= 0 at K; so u <= -delta + L - U^w off K (Bernstein-Walsh). Put R = 1/2, T = max{L-(1-c)delta, log 2} + log(7/2) > l = log 2.
Lemma 3 applies. Lemma 4 is unchanged. In the proof of F in A_{c delta} use the last inequality in place of Lemma 2: U^w >= L-(1-c)delta implies u <= -c delta. Hence log(1/cap A_{c delta}) <= T + 2 log 5 = max{L-(1-c)delta, log 2} + C_0; let cap K -> cap E.
*Example:* u = log|z| - (delta-Lambda), E = {|z| <= e^{-Lambda}}, A_{c delta} = {z in D: |z| <= e^{(1-c)delta-Lambda}}. QED
So the infimum is of order (cap E)^c R_*^{1-c} for delta <= Lambda (constants depending on c) and min{1, e^{(1-c)delta} cap E} for delta >= Lambda (absolute constants). At delta = Lambda both are (cap E)^c.
(If sup_D u = 0, then cap E <= 2e^{-delta}, so delta <= Lambda + log 2: the second range is essentially the non-normalized one.) Also R_* = delta/W(delta/cap E) with the Lambert function W.

**A2 (weaker hypotheses).** (i) E in the closed disc: let K in E be compact, 0 < eta < (1-c)delta. The set {u < -delta+eta} is open and contains K, so it contains rho K for some rho < 1. Apply the theorem to (u, rho K, delta-eta) and c delta/(delta-eta) in place of c; the sublevel set A_{c delta} is the same. Let eta -> 0, rho -> 1. (ii) E arbitrary: only compact subsets are used. (iii) compact support may be replaced by int log(1+|w|) dmu < oo. (iv) u <= 0 on T suffices.

**A3 (spreading lemma in the disc).** If E is contained in D(z_0,r) with r < (2e^2)^{-1} (cap E)^c min{1,delta/Lambda}^{1-c}, then u <= -c delta on D n D(z_0,r).
*Proof.* If Lambda <= 1, then r >= cap E >= 1/e contradicts r < 1/(2e^2). Let Lambda > 1, R as in the proof of Theorem 2, so c'Lambda+(1-c')l < log(1/(2r)); choose K in E compact with c'L+(1-c')l <= log(1/(2r)). Since cap K <= r, L >= log 2 + c'L+(1-c')l, so L > l. For z in D n D(z_0,r) \ K all |z-y| < 2r, so U^w(z) > log(1/(2r)) and Lemma 2 applies. QED

**A4 (polynomials).** For P of degree <= n with |P| <= 1 on D and |P| <= e^{-delta n} on E: cap{z in D : |P| <= e^{-c delta n}} >= k (cap E)^c min{1,delta/Lambda}^{1-c} (take u = (1/n) log|P|). This is the disc form of the comparison lemma of the source.

## 6. Numerical attack (evidence only)

*Method.* By Lemma 1, every admissible u with u <= -delta on a compact K satisfies u <= u_K, where u_K is the largest function with logarithmic growth coefficient <= 1, u_K <= log^+|z| and u_K <= -delta on K. So {u_K <= -c delta} is the smallest possible sublevel set, and testing u_K tests all admissible u at once: atoms near T, measures on T and outside.
u_K is U_mu - M with mu the equilibrium measure of T u K in the external field -delta 1_K (a complementarity problem, solved for the difference to arc length, so that delta = 1e-9 is resolved). Capacities: adaptive quadtree and an equilibrium problem with nonnegative weights; error 1-2 % on discs, half discs, two discs, lemniscates and an ellipse (`potcap_validation.out`).

*Results.*
- Moebius family (`moebius_check.py`; 4*10^5 members, total mass <= 1, c within 1e-9 of 0 and of 1, delta/m from 1e-10 to 1e3): quotient of Theorem 2 >= 1.0000; quotient of Theorem 3(a) for total mass 1 between 1.0000 and 1.061/c; (6.1) holds up to 4e-15; N/R_* <= 3.995; Theorem 1 holds even without C_0. This confirms Section 7, item 5 of the report. For 3000 random pairs delta <= Lambda the parameter m was always found.
- Random K near T (`envelope_attack.py`; 441 sets of 1-14 discs, delta from 1e-9 to 10, two values of c in 0.05-0.95 each): smallest quotient 0.868 in Theorem 2 and 0.852 in Theorem 3(a); in Theorem 1 the left side minus the right side without C_0 is at most -0.012.
  (A first run with a less accurate solver is discarded: for delta < 1e-6 its level sets were numerical noise, as mesh refinement showed. The final solver is stable under refinement.)
- Local minimization over K, delta, c (`climb.py`): 5 starts with delta <= Lambda end between 0.864 and 1.01; 3 starts without restriction end at 0.655-0.663, with delta > Lambda (the quotient of A1).
- The proven constants are 0.0021 (Theorem 3(a)), 0.0015 (Theorem 2), 0.0057 (A1). No violation and no trend towards 0.
- Single steps (`lemma_steps.py`): Lemma 1 on 400 random measures (atoms inside, on and outside T): u - log|z| <= -5e-9 outside D; (4.1) for u_K on 80 random K: never violated; Lemma 3: log(1/cap S) - T <= -0.005, S always in B; Proposition 5: I(nu') - T - 2 log 5 <= -2.98; u <= u_K for 80 random u up to the mesh error 3e-4; A3: quotient >= 1.03 (claimed 0.068).
- Limits: K is a union of at most 14 discs; nothing here is a proof.

## 7. Literature and novelty (attack point 9)

*What exactly is classical.*
- u <= log^+|z| (Bernstein-Walsh) and the two-constants theorem. The harmonic measure of E at 0 in the disc is comparable to 1/log(1/cap E) for E in {d < |z| < r}, 0 < d < r < 1: Garnett-Marshall, *Harmonic Measure* (2005), Theorem III.9.1. An explicit two-constants exponent in terms of cap: Malinnikova, Proc. Edinb. Math. Soc. 47 (2004), 191-204, Theorem 2.1.
- Truncation of an equilibrium potential: unit mass, energy <= T (Frostman; the "series rule" for condensers).
- *One* level, upper bounds: cap{|z| <= r, |P| <= eps^n} <= 2 r eps for deg P <= n and max |P| = 1 on |z| = r (Cuyt-Driver-Lubinsky, Proc. AMS 124 (1996), 2123-2136), the same for potentials (Lubinsky, Proc. AMS 127 (1999), 529-536), Lelong classes (Zeriahi 2001, Prop. 6.3), compact Kaehler manifolds (Guedj-Zeriahi, J. Geom. Anal. 15 (2005), Prop. 4.8).
- Remez-type inequalities for potentials bound the supremum: Erdelyi-Li-Saff, SIAM J. Math. Anal. 25 (1994), 365-383 (length, area); Andrievskii 2001 and 2002 (capacity; interval and circle); Andrievskii, Constr. Approx. 22 (2005), 297-308 (disc, area).
- *Two* levels: known only for the relative (Green, Monge-Ampere) capacity: Kolodziej; Benelkourchi-Guedj-Zeriahi, Cor. 2.5 (as quoted in Remark 4.3 of the Paper). This ignores the mass bound and gives nothing in logarithmic capacity near T.

*Searches (21 December 2026).* arXiv: "logarithmic capacity" and "sublevel sets" (2 hits); capacity and "sublevel sets" in CV, CA, AP (13); two-constant(s) theorem (1); Remez and potential/capacity/subharmonic (5); "logarithmic potentials" and level/sublevel sets/small values (2); "logarithmic capacity" and subharmonic/level sets/lemniscates (6). Fifteen web searches (one in Russian), one Crossref query. Works citing the source in a citation database (7 entries, read by title): none concerns Section 6.2.
I found no two-level bound in logarithmic capacity, in the disc or elsewhere.

*Verdict.* Theorems 1, 2 and 3 are NEW AS FAR AS I CAN TELL. The proof is short and uses only classical tools; the one new device is Lemma 4 (the part of the extremal measure outside D can be moved into D at bounded cost). The family in 3(b) is from the Paper. It is a short complete answer; the sheet should not present the method as new.

## 8. Accepted wording for the sheet

Status line: **solved in the precise form (yes), with the exact order of the best bound; the ideal bound is false.** Literature status: no published answer found; the source only asks the question. The first words of the proposed text ("verified after audit") are correct only after the blind reconstruction. The text in Section 11 of the report is correct up to the omissions named in F4. I accept this version, which adds them (it compiles):

```latex
\textbf{Answer to the precise form: yes} (passed hostile audit and blind reconstruction). Let $u=U_\mu-M\le0$ on $\mathbb D$ with $\mu\ge0$ compactly supported and $\mu(\mathbb C)\le1$, let $\delta>0$, let $E\subset\mathbb D$ be a Borel set
with $\operatorname{cap}E>0$ and $u\le-\delta$ on $E$; put $A_t=\{z\in\mathbb D:u(z)\le-t\}$ and $\Lambda=\log(1/\operatorname{cap}E)$.

\noindent\textbf{Theorem.} There is an absolute constant $k>0$ such that for all $c\in(0,1)$ and all such $(u,E,\delta)$
\[
\operatorname{cap}A_{c\delta}\ \ge\ k\,(\operatorname{cap}E)^c\,\min\{1,\delta/\Lambda\}^{1-c}\qquad(\text{the minimum is }1\text{ if }\Lambda=0).
\]
Hence for all $\varepsilon,\delta_0>0$ there is $\kappa>0$ such that $\operatorname{cap}A_{c\delta}\ge(\operatorname{cap}E)^{c+\varepsilon}$ whenever $\delta\ge\delta_0$ and $\operatorname{cap}E\le\kappa$.
For $0<\delta\le\Lambda$ the infimum of $\operatorname{cap}A_{c\delta}$ over all such $(u,E)$ with given $\delta$ and $\Lambda$ is comparable, with constants depending only on $c$, to $(\operatorname{cap}E)^cR_*^{1-c}$, where
$R_*(\Lambda-\log(1/R_*))=\delta$; for fixed $\delta$ and $\Lambda\to\infty$ one has $R_*\sim\delta/\Lambda$.

\noindent\emph{What fails.} For every fixed $\delta$ the factor $(\delta/\Lambda)^{1-c}$ cannot be omitted, so the ideal bound $(\operatorname{cap}E)^c$ is false even up to a constant depending on $c$ and $\delta$. No bound $\kappa(\operatorname{cap}E)^\gamma$ with
$\gamma<1$ holds uniformly in $\delta>0$, so the condition $\delta\ge\delta_0$ is needed.

\noindent\emph{Proof in brief.} By the mass bound $u\le\log^+|z|$, so $u\le R$ on $|z|=1+R$. Let $K\subset E$ be compact, $L=\log(1/\operatorname{cap}K)$, and let $U$ be its equilibrium potential; $U\le L$ everywhere and $U\le\log\frac1R$ on $|z|=1+R$. If
$L\le\log\frac1R$, then $E$ itself is large enough. If $L>\log\frac1R$, the two-constants theorem gives $u\le R-\delta+\delta\,(L-U)/(L-\log\frac1R)$ on $|z|<1+R$ off $K$. So $u\le-c\delta$ on the part in $\mathbb D$ of $\{U\ge T\}$, where $T=c'L+(1-c')\log\frac1R$ and
$c'=c+R/\delta\le1$. The Riesz measure of $\min(U,T)$ is a probability measure on $K\cup\{U\ge T\}$ with energy at most $T$. Its part outside $\mathbb D$ is moved into $\mathbb D$ (each point to a small circle in $\mathbb D$); this changes $U$ and the energy by at most additive constants. Hence
$\log(1/\operatorname{cap}A_{c\delta})\le c'L+(1-c')\log\frac1R+C$. Take $R=\min\{\frac12,(1-c)\delta,\delta/\Lambda\}$. For the exact order take $R=\min\{\frac12,R_*\}$ if $R_*\le(1-c)\delta$; otherwise
$\operatorname{cap}A_{c\delta}\ge\operatorname{cap}E$ suffices. The upper bound comes from $u=m\log|\varphi_a|$, $m=\frac{1-|a|}{1+|a|}$.

\noindent\emph{Not determined:} the best constants. \emph{Not considered:} length or area in place of capacity.
```

If A1 is confirmed by a second check, add: "For $\delta\ge\Lambda$ the order is $\min\{1,e^{(1-c)\delta}\operatorname{cap}E\}$." The old paragraph "Still open" and the sentence "This form is still open." on the sheet must go. The paragraphs on Green capacity and on the M\"obius examples stay correct.

## 9. Sentences that become outdated

`paper/disc-capacity/main.tex` (md5 96191c6350debf3cba7814361d8c1290):

| Line | Text | Now |
|---|---|---|
| 55 (abstract) | "This remains open."; "The open case is that of sets E near the unit circle." | outdated |
| 77 | "as far as we know, the asymptotic bound \|E\|^{c+eps} has not been proved" | outdated by the project's interval paper (sharp order \|E\|^c (log 1/\|E\|)^{-2(1-c)}) |
| 84 | "a stronger, logarithmically corrected conjecture (Q_log)" | a theorem |
| 93 | "The question (Q_delta0) remains open; the open case is ..." | outdated |
| 191 | "The statements (Q_delta0) and (Q_log) are open." | both are true |
| 238 | "(Q_log) is a strengthening proposed here" | add: proved |
| 293 | "... but not the question (Q_delta0): it ignores the mass bound ..." | true for Theorem A alone; rephrase |
| 486-488, 492-494 | Problems 1 and 2 | solved, both positively |
| 490 | "So the open case is ..."; "the question contains a circle analogue of the interval question" | outdated |
| 496 | "Even the separated case ... is open." | outdated |
| 498 | "The mass near E must enter any proof." | **false**: the proof uses only the total mass, through u <= log^+\|z\| |
| 508 | "A proof of (Q_delta0) near T therefore has to interpolate ..."; "would be the key local step" | **false** / outdated |
| 510-523 | Problems 3 and 4 and the text around them | not needed; the objection in 517 (sublevel sets just outside D) is answered by Lemma 4 |

Also: `paper/sublevel-logarithmic-potentials/main.tex`, line 140 ("we do not consider the version of the Problem for the disc") and lines 500-502 (Question "the disc"), now answered: order (cap E)^c R_*^{1-c}, so for fixed delta the power of the logarithm is 1-c in the disc, against 2(1-c) for length on the interval. The reason is the growth of the Green function: distance in the disc, square root of the distance for the interval.
`targets/disc-capacity/NOTE.md` (Sections 2 and 6), `problems.yaml`, `README.md`, `REPORT.md` and `OPEN_STATUS.md` still list N147 as partial.
