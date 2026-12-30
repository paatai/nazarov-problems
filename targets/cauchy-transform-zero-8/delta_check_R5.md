Curated by Paata Ivanisvili

# N054, version 2: delta check, part R5

Started: 30 Dec 2026 14:01 PST.

## 0. Verdicts (no GAP, no ALARM)

| Part | Verdict |
|---|---|
| All issues of my reports R5 (F1-F11) and S4 (F1-F8) | repaired at the places named (Step 2) |
| [1], first page | **FIX**: last sentence is false with the new (P) (N2); test (iii) (N3); two clauses (N4) |
| [1], Theorem 4 (b), (c), 5.2, 5.3 | **OK** after one added line, "chain rule" (N1); one bracket in the example of 5.2 (N5) |
| [1], 5.4 | **OK** |
| [1], 5.5 | **FIX** (N1: the reason "Fuglede" needs the same line) |
| [1], Section 6 | **OK** (file name, N7) |
| [2], first page | **FIX**: the example with three half-cylinders needs a proof in 5.2, "two or more ends" needs an example (N6); one sentence on the second question of the sheet (N8) |
| [2], Theorem 5 (statement), Corollary, Sections 4 and 5 | **OK** (4.3 inherits N1; N7) |
| Definitions 1 to 5, (S), (P), (N), (N_e), (0.2) | the theorems of my part are still the ones that I audited (Step 4) |
| Do the first pages answer the question for EVERY finite complex measure? | as a characterization yes, for every one; without a remaining equation only for measures WITHOUT atoms. List of what is not covered: Step 5 |

Exact texts of all fixes: Step 3. Not checked by anybody else: N1, N6 (my own texts).

## 1. Log (appended step by step)

### Step 1. Read; first findings

Frozen files, md5 agree. Read: [1] first page, Section 0, 5.1-5.5, Section 6 (and 1.1-1.6, 3.10 where they are used); [2] completely; the tables MAIN_READY_1v2, 2v2, errata_2.
To be settled: (i) [1], first page, new last sentence ("bent orbits"): does the example satisfy (P) as it is defined NOW (almost no orbit is closed)? (ii) [1], first page: compact flat surfaces "are examples": with the new (P) only for all but countably many directions. (iii) [1], 5.5: Fuglede's theorem for the limit lines: 3.10 (N) does not use it any more (R3, issue 7); is it still allowed in 5.5?
- 14:05: step 1 saved

### Step 2. My own issues: are they repaired?

R5 (constructor_1): F1 Theorem 4 (b), 5.2: OK. F2 (i)-(iii) 5.3: OK. F3 rational squares, 5.4: OK (complete proof, signs right). F4 three disjoint arcs: OK. F5 levels, 5.5: taken over, but the reason "Fuglede" needs one more line now (Step 3, N1). F6 black boxes, Section 6: OK. F7 (N) as a condition: OK. F8 what is free, example in 5.2: OK (one clause, N5). F9 tests (i), (ii): OK; (iii): see N3. F10: OK (N4). F11 = Remark in 5.2: OK.
S4 (constructor_2): F1 first page "if and only if", examples in 4.1: OK. F2 geodesics: OK. F3 last sentences of Theorem 5: OK. F4 4.3, radii and shorter argument: OK. F5 direct proof in 4.4, [D7] removed: OK. F6 (i)-(iii): OK (the example with three half-cylinders is stated on the first page and proved nowhere: N6). F7 Corollary: OK, in its new form, too. F8: OK.
- 14:09: step 2 saved

### Step 3. New problems (no gap that cannot be closed by the text given here)

**N1 ([1], 5.3 and 5.5; [2], 4.3: a reason is missing since 3.10 was rewritten).** 5.3 uses that "W_j(Z) falls to 0 only on orbits of flux <= int_P|grad W_j||F|dA", 5.5 that U(Z(phi_s x)) is continuous "by Fuglede's theorem". Both need absolute continuity of W o Z along a.e. orbit of the LIMIT flow. In version 1 this was claimed in 3.10 with an estimate over {W~_j > 0} that is not sufficient; version 2 avoids it in 3.10 (N), but not in 5.3, 5.5 (nor in 4.3 of [2], which quotes 5.3). It is true, with one line. *Text, to be added in [1] after 1.1:*
"**Chain rule.** Let W be in W^{1,2}_loc(C) (precise representative). For a.e. x the function s -> W(Z(phi_s x)) is locally absolutely continuous with the derivative dW(Z_phi); the same for psi. Proof: by Fuglede's theorem there is rho >= 0 in L^2_loc(C) with int_c rho|dz| = oo for all curves c for which this is false. For a set Y of finite measure Cauchy-Schwarz, the invariance of mu and (E2) give
 int_Y int_0^1 (rho(Z)|Z_phi|)(phi_s x)ds dmu(x) <= mu(Y)^{1/2}(int_M rho(Z)^2|Z_phi|^2dmu)^{1/2} <= (2mu(Y) int rho^2dA)^{1/2} < oo
[first with rho 1_{B(0,R)}, for the orbit pieces over B(0,R)]. So a.e. orbit piece is not one of the curves c."
Then in 5.3 and 5.5 write "by the chain rule in 1.1" (in 5.5 for W~_j and W~_j arctan U). No integrability of F is needed.
*Bonus:* with this line the short proof of (N) in version 1 is correct [int_0^1 Var_phi(1_{W_j(Z) > c})dc <= int_M|dW_j(Z_phi)|dmu <= 2 int|grad W_j||F|dA], and so is that of (N_e) for the orbit pieces over Omega_i; the new and unchecked argument in [2], 3.4 (E), can be replaced by it.

**N2 ([1], first page, last sentence; FALSE as (P) stands now).** "for g dx on the line with real g in C^1_c(R) of mean 0 all other conditions can be satisfied". F(conj z) = conj F(z); an orbit of phi (theta = 0) runs from x_0 in the upper half-plane to y and comes back on the mirror image: period 2L. The orbits of psi are level lines of U, closed, too. But (P) now contains that almost no orbit is closed. For theta not in (pi/2)Z the fluxes on the two sides of the line are different where g C(nu) is not 0, and there is no such flow. (For g = x(1-x^2)^3 checked numerically.) *Text:* "for g dx on the line with real g in C^1_c(R) of mean 0 and theta = 0 there are flows with all other properties, except that their orbits are closed; these orbits are bent at the line."

**N3 ([1], first page, (iii); inexact for the same reason).** For nu >= 0 and theta = 0 the orbits of psi are closed level lines; so there is no item in this direction, and "the item is the folded comb" is not right. That (S) at the folding is (T*) is proved in neither text. *Text:* "(iii) Positive measures (a remark, not proved here; for them see Theorem 1 of the sheet): in the direction theta = 0, which is excluded in Theorem 5 (b) of constructor_2 because the level lines (orbits of psi) are closed, the lines of phi go to infinity, only one folding is left, and they form the folded comb; condition (S) at the folding corresponds to (T*)."

**N4 ([1], first page, (1)).** "Compact flat surfaces of genus 0 ... are examples": add "for all but countably many directions of the flows (no closed orbits)". In the example with cuts: "its four sides and both sides of each cut folded at the midpoints".
- 14:10: step 3, first part, saved
**N5 ([1], 5.2, last bracket of the example).** "(By (c) the arcs of supp nu_N have infinite total length near N.)" is proved only if the boundary of N has finite length: then supp nu_N u (boundary of N) would be closed, connected and of finite length. *Text:* "(If the boundary of N has finite length, for example if N is a disc, then by (c) the arcs of supp nu_N have infinite total length near N.)"

**N6 ([2], first page: stated, but proved nowhere).** Three half-cylinders. *Text for 5.2 (iii):* "For three ends let x_1 = 0, x_2 = 1, x_3 = oo, all residues m_1, m_2, m_3 = -m_1-m_2 not 0; by 4.3 all embeddings are L o Z. beta_1 = -m_2, beta_2 = m_1, so a_1 = -m_1/m_2, a_2 = 1+m_2/m_1, and a_3 = m_2/(m_1+m_2) (centre of mass). (0.4) with a = 0, 1 or oo needs a_2 = 0, a_1 = 1 or a_1 = oo, which is false. Any other a needs a_1 = a_2, that is m_1^2+m_1m_2+m_2^2 = 0, m_1/m_2 = e^{+-2 pi i/3}; then a_3 = a_1, too. The atoms are isolated, so (0.4) is sufficient."
The first page says "with two or more ends the surface is not free", but the example has three. *With two ends:* F = (z+1)/(z((z-1)(z-2))^{1/2}), cut an arc from 1 to 2, end points 0 and oo: a_1 = 4/7, a_2 = 5/2, so there is no a with (0.4), and by 4.3 no embedding is balanced (checked numerically). Add it, or write "three or more".

**N7 (cosmetic).** [1], Section 6: constructor_B1_v2.md -> constructor_B1_v3.md. [1], first page and Section 6: constructor_2.md -> constructor_2_v2.md. [2], 4.1, example (i): the integrals change for r in [rho_l,rho_l(1+8^{-l})) (r = rho_l included).

**N8 (both first pages: the second question of the sheet is not mentioned).** *Text, first page of [2], at the end:* "*When does the equation force nu = 0?* This is not answered by these theorems. For measures without atoms on a Borel set E: exactly if E is purely unrectifiable; for all measures, up to one point mass: exactly if E has at most two points (sheet, (2), (4), (I)(d))."

### Step 4. The definitions as they stand now

(S) (with "no exceptional crossings", "small flux"), (P) (almost no closed orbit; almost every l), (N), (N_e), Definition 5, (0.2), (0.3): the statements of Theorem 4 (b), (c), 5.4, 5.5, Theorem 5 (c), (d) and of the Corollary are still those that I audited. Their proofs use only (E1)-(E3), Lemma 1, 1.3, (N) or the finite measure argument, and the balance; nothing in them needs closed orbits or "every l". Consequences of the new (P): 5.4 (polygons have to be turned: said in the text), N2, N3, N4 (not said). For real and for positive nu theta = 0 is never the direction of an item; 5.5 is right, because it speaks of the lines of phi only. [Reason: U is constant on the orbits of psi and mu{a < U < b} <= C(b-a)||nu||; so for a.e. level the orbits of psi on it have a finite total length, hence they are closed.]
Section 6 of [1], "of Sections 1 to 3 only (1.2) and Lemma 0 are used" in Section 4: checked, true.
[2], 4.4, Step 1 agrees with my text; Step 2, 4.1, 4.2: formulas unchanged and right. No wrong cross reference between [1] and [2] in my part.
- 14:10: steps 3 (end) and 4 saved

### Step 5. Do the two first pages together answer the question of the sheet for EVERY finite complex measure?

The question (sheet, and N054 in problems.yaml, branch of 14:00 PT): "Characterize the finite (positive or complex) measures nu on C such that C(nu)(z) exists and equals 0 for |nu|-almost every z. In particular, under which conditions on nu does this force nu = 0?"

**Every finite complex measure is covered by a true "if and only if"** (Theorem 5, last sentences; [1] for nu(C) = 0 without atoms). No class is left out: total mass 0 or not, no, finitely or infinitely many atoms, atoms that accumulate, unbounded supports, real and positive measures.
**But the answer has a different quality in the two cases.**
- *Without atoms (any nu(C)): yes, a complete description;* no equation remains (Corollary).
- *With at least one atom in C: only up to one equation at every atom.* (0.2) is the equation C(nu)(x_j) = 0 itself.

**Not covered (N = named on the first pages, - = not named):**
1. (N) Atoms: which surfaces with ends have a balanced embedding; purely atomic measures, where the theorem says nothing beyond the definition (positions of the atoms, equilibria of point charges).
2. (N) The existence of the sharp limit in (0.2) at an atom that is not isolated: no condition in terms of the surface.
3. (N) All embeddings of a surface if there are several. (When there is only one: Theorem B2, connected surfaces, nu(C) = 0, no atoms; typical solutions: Theorem B3, not yet audited.) The embedding contains the measure, so the theorem is a parametrization, not a list by free data.
4. (N) Which surfaces occur: which have (N)/(N_e) and a branch of finite variation; for several components, whether there are embeddings with disjoint images. This concerns measures without atoms, too.
5. (N) Which sets carry solutions. (-) A test for a given measure nu; the sheet has one, (I)(a).
6. (-) The second question, when nu = 0 is forced: not answered by Theorems 1 to 5; answered on the sheet, (2), (4), (I)(d). One sentence should be added (N8).
7. (-) The countable set of excluded directions depends on nu and is not described; for real and positive nu theta = 0 always belongs to it. How the items of one nu for different theta are related is said only through F^2.
8. (-) For positive measures the folded comb (Theorem 1 of the sheet) is not derived from Theorem 5 (N3).

*Recommended label:* "all finite complex solutions are described; for measures without atoms the description is complete, with atoms one equation remains at every atom." To call the problem solved without this addition would not be honest; with it, it is the same kind of answer as the one for positive measures. All this under the condition that the other delta checks (new text in [1], 3.9, 3.13, 3.14, 4.1; [2], 3.4 (E)) and the blind reconstructions end positively.
- 14:11: step 5 and verdicts saved; delta check finished
