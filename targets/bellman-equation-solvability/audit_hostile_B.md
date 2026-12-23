Curated by Paata Ivanisvili

# Hostile audit B: "Proposition N" of `audit_hostile_A.md` (N012, solvability is necessary for the estimate)

Audited: Proposition N in `audit_hostile_A.md`, md5 `edfd989292930c0de45e6b6063cfdc26`; Theorem 1 as printed on the sheet, `problem.tex` md5 `953a51f1d7b21ae3c394488cdae434ff`; `constructor_A.md`, md5 `f63d01f05211c063f54fc7f3c01c2dcf`. Monday 21 December 2026, 18:42–18:52 PT. No literature search. The blind files of this target were not opened.

## Verdict: VALID WITH FIXES

The statement of Proposition N, with its hypotheses, and its proof are correct. What must be changed:

- **N1 (wording, not optional).** "Solvability is *always* necessary" (title of the proposition, and "yes, always" in §2(iii) of audit A) is false. Without a lower bound for the *reduced* problem, B can be finite and continuous while (P) has no solution (counterexample in Section 5).
- **N2 (hypothesis).** Replace "g finite on D and locally bounded from below in Ω" by the weaker "B_0 > −∞ on D and B_0 locally bounded from below in Ω", with the old condition as the example. Otherwise the dyadic BMO example, where g = −∞ off the lower boundary, is not covered.
- **N3 (statement).** Say that the moves from D∖Ω *and their gains* are unchanged. In audit A this is only in the proof; the integrals make no sense for these moves.
- **N4 (statement).** Put V ≤ B into the conclusion. Without it the conclusion can be empty: if f = h = 0, g ≤ c, and moves from D∖Ω have no gain, the constant c solves (P).

The exact text is in `n012_text_B.tex`.

## 1. The reduced problem satisfies the hypotheses of Theorem 1 of the sheet

Notation of the sheet: G_0 = min(G, I), I(x,α) = ∫_{−1}^1(1−|t|)f(x+tα,α)dt; H_0 = min(H, J), J(x,β) = ∫_0^1 h(x−tβ,β)dt.

| Hypothesis | Check |
|---|---|
| admissible moves from Ω are exactly the internal ones | yes, because all internal moves are admissible in the original problem. This hypothesis is needed: D = ℝ, no admissible moves, g = x²: B = g is finite, but no concave V ≥ x² exists |
| I, J well defined | for an internal move x+tα ∈ Ω for \|t\| < 1, so the integrand is continuous and ≥ 0 on (−1,1); I, J ∈ [0,∞] |
| gains finite and ≥ 0 | 0 ≤ G_0 ≤ G < ∞, also if I = +∞ (then G_0 = G) |
| additivity | G_0 ≤ I, H_0 ≤ J by definition |
| G_0 ≥ f − o(\|α\|²), H_0 ≥ h − o(\|β\|) | fix x. For small α, I(x,α) = \|α\|²∫(1−\|t\|)f(x+tα, α/\|α\|)dt. f is uniformly continuous on (closed ball in Ω) × (𝒞 ∩ unit sphere), which is compact since 𝒞 is closed, and ∫(1−\|t\|)dt = 1; so I = f(x,α)+o(\|α\|²). Same for J. The minimum of two functions ≥ f − o is ≥ f − o. Small moves from x ∈ Ω are internal, so both problems contain them |
| f, h, 𝒞, 𝒦, g; g usc in Ω | unchanged |
| B_0 > −∞ on D, B_0 locally bounded from below in Ω | from B_0 ≥ g (stopping at once is a strategy) if g is finite and locally bounded from below; in general an assumption (N2) |
| gains of moves from D∖Ω | unchanged; Theorem 1 requires nothing of them |

*The case I = +∞.* No contradiction. If B is finite and locally bounded, Theorem 1 gives V = B_0, and restriction to the line gives V(x) ≥ ½(V(x+sα)+V(x−sα)) + ∫_{−s}^s(s−|τ|)f(x+τα,α)dτ for s < 1. With (P3) the right side stays bounded only if I < ∞. So I = +∞ for some internal move forces B_0 = +∞ somewhere or B_0 not locally bounded, and then B is not finite and locally bounded either.

## 2. (P1)–(P4) are the same conditions for both problems

(P1): only g. (P2): (E) contains only f, h, 𝒞, 𝒦; the set {V > g} only g. (P3), as printed: "if an *internal* move leads from x ∈ Ω to y ∈ D∖Ω". All internal moves are admissible in both problems, so the condition is the same whether "move" means "admissible move" or not. (With the original wording of the constructor, "admissible move", the two conditions would differ; the wording of the sheet is the right one.) (P4): only admissible moves that start in D∖Ω, with their gains G, H; unchanged (N3). ✓

## 3. B_0 ≤ B, and V = B_0 ≤ B

Every tree of the reduced problem is a tree of the original one, with the same leaves and with gains that are not larger; all gains are finite, so no ∞−∞ occurs. Hence B_0 ≤ B. If B is finite and locally bounded, then B_0 is finite and locally bounded (from above by B, from below by N2). Theorem 1 for the reduced problem: B_0 solves (P) and is below every V that is continuous in Ω, satisfies (P1), (P3), (P4) and is a supersolution. So V = B_0 is the least solution and V ≤ B. If B ≤ m, then V ≤ m, so the required bounds are inherited; g ≤ V ≤ B gives V = B where B = g. ✓

*More is true, with the same proof (under N2):* (P) has a solution **if and only if** B_0 is finite on D and locally bounded in Ω. So the equation decides exactly the estimate for the reduced problem.

*Optional.* Local boundedness of B from above is automatic: if B < ∞ and all internal chords are admissible, then B(x+te) ≤ 2B(x) − B(x−te) for e ∈ 𝒞; use this successively for a basis in 𝒞 and the lower bound.

## 4. Consistency with Theorems 2 and 3 of the sheet

- **2(a), dyadic BMO.** g = −∞ off the lower boundary: the hypothesis of audit A fails, the one of N2 holds. For s = (x_2−x_1²)^{1/2} the chord x ± s(1,2x_1) is internal and ends on the lower boundary, so B_0 ≥ ½(e^{x_1+s}+e^{x_1−s}) > 0. Here B = ∞ at some points, so the hypothesis "B finite" fails and nothing is claimed; (P) is solvable (b_ε), and B_0 ≤ b_ε is finite, in agreement with the "if and only if" in Section 3. (By the known minimality of b_δ on closed strips, B_0 = b_ε.) For ε < √2 log 2, B ≤ b_{δ(ε)} is finite (δ(ε) > ε), and the version N2 gives the solution V = B_0 ≤ B.
- **2(b), comb.** g is finite and bounded, all chords are admissible, −20 ≤ B ≤ −4: the proposition applies. V = B_0, and V ≠ B: V(0,y) < B(0,y) = −4−y² for all 0 < y < 1. Indeed, otherwise φ = −4−x_2²−x_1² ≥ B ≥ B_0 would touch B_0 from above at (0,y) with left side of (E) equal to −1, although B_0(0,y) > −20 = g. (U = −4−x_2² is another solution, larger than B at some points.)
- **2(c).** f = 0, so I = 0 and G_0 = 0; hence B_0 = 0 = g. First example: B = ∞, nothing is claimed; V = 0 and V = 1 solve (P). Second example: V = 0 ≤ B, V ≠ B; B is not a solution. ✓
- **2(d).** Not of this form.
- **3(a), (b).** B is the least solution, so B_0 = B.
- **3(c), closed domain Ω_c.** For log 2/log λ < p < 1/a problem (P) has no solution there ((P4) on the upper boundary fails for every finite V, F4 of audit A). By the proposition (g = x_1^p is finite and continuous) B is not both finite and locally bounded; this is what Theorem 3(c) says. ✓

## 5. Which lower bound is needed (N1, N2)

The condition of N2 is enough, since the proof uses nothing else, and it is weaker than the one of audit A. The standing assumption of the sheet (B > −∞, B locally bounded from below) is **not** enough:

*Counterexample.* d = 1, 𝒞 = ℝ, 𝒦 = {0}, f = 0, D = (−10,−9) ∪ (0,1) ∪ {2} ∪ (3,4) ∪ (10,11), all chords with positions in D admissible. So D∖Ω = {2}. Let g = −3/(y+10) on (−10,−9), g = −∞ on (0,1), g = 0 on {2} ∪ (3,4), g = −3/(y−10) on (10,11). Let G(2,α) = 1/(2−α) for the chords from 2 (1 < α < 2, ends in (0,1) and (3,4)), and G = 0 otherwise.
The only non-internal chords from Ω start in (0,1) and end in (−10,−9) and (10,11). As −3/s is concave, B = g outside (0,1), except that the point 2 must be checked, and B(x) = −3/x on (0,1) (take α = 10). At 2: ½(−3/x+0)+1/x = −1/(2x) < 0 with x = 2−α, so B(2) = 0. So B is finite on D and continuous in Ω, and all hypotheses of the sheet's setting hold. But let V solve (P). On (0,1), V > g = −∞, so V'' = 0 and V is affine, hence bounded. (P4) at 2 gives V(2) ≥ ½(V(x)+V(4−x))+1/x ≥ ½V(x)+1/x, i.e. V(x) ≤ 2V(2)−2/x → −∞ as x → 0. Contradiction. So (P) has no solution. Here B_0 = −∞ on (0,1). ∎

*Optional.* If 𝒞 = ℝ^d, "g finite on D" alone is enough: g is upper semicontinuous, so the sets {g ≥ −n} are closed in Ω, and by Baire's theorem every ball W ⊂ Ω with centre x_0 contains a ball with centre z on which g ≥ −n for some n. With y = 2x_0−z the chord from x_0+k to y and z+2k is internal, so B_0(x_0+k) ≥ ½(g(y)−n) for small k.

*Best version for the sheet:* the condition on B_0, with "true if g is finite on D and locally bounded from below in Ω" in parentheses. In the headline and in the paragraph "Answer" the condition on g is enough.

## 6. Is "solvability is necessary for the estimate" a fair summary?

Yes, if four things are said with it.
1. The source asks literally about *solvability* ("its solvability is not equivalent to our original problem. We do not know if it is necessary, because we do not know apriori that B is smooth"). The proposition answers this. But the reason given there, and question (i) on the sheet, are about B itself; so the text must add that B itself need not be a solution (Theorem 2(b),(c)).
2. "Solution" means viscosity solution of (E) with the side conditions (P1), (P3), (P4). Nothing is claimed about C² solutions.
3. The hypotheses: all internal moves are admissible, and the lower bound (N1). "Always" and "in every case" must not be used.
4. The bound V ≤ B (N4).

The present sentence, "In general a solution need not give the estimate, and the Bellman function need not be a solution", is true but incomplete: it can be read as "not necessary". Exact replacements for the headline and for "Answer" are in `n012_text_B.tex` as comments. The sentence on the five problems of the source can stay; for §3.2 one may write "it is necessary but not sufficient".

The label "verified (passed hostile audit and blind reconstruction)" covers the proposition only after a blind reconstruction of it.

## 7. File

`n012_text_B.tex`: the paragraph has nine lines when compiled in a copy of the sheet under /tmp (no errors, no overfull lines, no undefined references, 6 pages), without new macros or bibliography items.
