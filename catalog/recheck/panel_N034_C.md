Curated by Paata Ivanisvili

# Panel, member C: N034 (Nazarov, Vasyunin, Volberg 2022: the Bellman function B of the Chang–Wilson–Wolff theorem between 1 and √3)

29 December 2026, 19:23 PST. I took no part in the proofs or checks and did not open the reports of A and B. My first opinion (19:16, before I looked for earlier votes) was the same. No earlier panel has voted on N034.

**Vote: GREEN, solved.** Clear, about 90 to 10. Next to the label must stand: "complete description, no closed formula, computer-assisted", and the credit to Eriksson.

**Status sentence.** "Solved: complete description of B on (1,√3), computer-assisted, no closed formula. There are disjoint compact intervals (arcs) I_s in (1,√3), one for each dyadic rational s > 0, ordered like s and dense; I_0 = {1}. A point x of an arc has exactly one extremal splitting 2B(x) = B(a) + B(b): a and b lie in the two arcs with the neighbouring labels, or, if s is an integer, a ∈ I_{s−1} and b > √3. The other points, about 96 % of the interval, have none, and there B is a limit. So B is given by a dyadic recursion like that of the authors on [0,1], with one maximum in each step; the labels with denominator 2ⁿ give it at every point up to C·16⁻ⁿ. The constant c, the points a_i ∈ I_i and the values B(a_i) were found first by L. Eriksson (26 December 2026)."

**What the source says.** A remark of ignorance, not a precise question. It names its case, the interval: "we know B exactly for x ≤ 1, know it up to an absolute constant factor for x ≥ √3 and do not have any clear idea about what B may be between 1 and √3."

## Reasons

1. **The authors' own standard for "exactly" is met.** In the abstract they say that B "is calculated exactly" on [0,1]. This is what they have there, next to Theorem A:

| | [0,1], source: B = 1 − 𝔄⁻¹ | (1,√3), Theorem A |
|---|---|---|
| start | 𝔄(0) = 0, 𝔄(½) = 1 | B(1) = ½, B = cΦ beyond √3 |
| step | 𝔄(t) = M[𝔄(t⁻), 𝔄(t⁺)] | B(x) = max ½(B(a) + B(b)), a, b in the neighbouring arcs |
| reached in finitely many steps | countably many points | countably many intervals |
| elsewhere | by continuity | by continuity, error C·16⁻ⁿ |
| extremal splittings | at these points; "none elsewhere" is left to the reader | exactly one on the arcs, none elsewhere (proved) |
| closed formula | none | none |

2. **Outside the arcs B is determined and computable.** The arcs are dense and B is continuous. More directly, B(x) = sup_s H_s(x) at every point between I_i and I_{i+1} (A5, A7). The constant C is not explicit, but it is not needed: for each slope the maxima h_s are concave in s ((5.7) of the blind text), so finitely many labels give a lower and an upper bound. *Own test*, written from the statements only (double precision, evidence, not proof): at x = 1.05, 1.10, …, 1.60, all outside the arcs of level ≤ 4, the labels of level ≤ 5 leave an interval of width 7·10⁻¹¹ to 7·10⁻⁹. The width falls by a factor of about 16 per level, and all twelve lie inside the certified enclosures of `paper/cww-constant`.
3. **The computer parts are no obstacle.** The source is computer-assisted too, with integers only. Here interval arithmetic with exp and erfc is needed; that is less elementary, but rigorous. Constructor, auditor and blind reader wrote separate programs, for two different reductions, and some of them do not use the ball library. N065 is green with a computer-assisted proof.
4. **The constant c does not decide this remark.** It belongs to x ≥ √3 (N033). Eriksson leaves "the full pointwise identification of B between the contact levels open"; Theorem A gives exactly this, so the decisive facts are new. Item 6 proves his value of c again, so the label does not rest on his unrefereed paper. N033 counts as solved by a characterization without a closed form; the same measure applies here.

## Earlier reasons for "partial" (log and sheet)

- "between the points it is open, so the sheet stays partial" (log, 29 December): **removed.**
- "Open: … a rigorous description of the extremal splittings there" (sheet): **removed** by item 2. "Part (C) without the computer-assisted identity": **removed**; Theorem A does not use the identity on [0,1].
- "No formula for B on (1,√3) is obtained" (sheet): still true for a closed formula, but the source has none on [0,1] either.

## Strongest objection against my vote

For about 96 % of the points no finite number of steps reaches B(x). The ends of the arcs are known only through the whole family H_s. Each step solves a transcendental equation, while the nodes 𝔄(t) of the source are algebraic numbers. So nobody can write down B(1.2). *My answer:* nobody can write down B(0.3) either, and the authors call B known exactly there.

## If the panel decides "half": what is missing

Nothing that the source prints. Refinements remain: an equation for the ends of the arcs, an explicit C, a proof without computer.

## Noticed on the way (no error found)

- Rule 2: the second half of our restatement ("give a formula, or describe the extremal splittings") asks for less than the source, because most points have no extremal splitting. Theorem A gives B there too, so nothing is lost.
- For the paper: put B(x) = sup_s H_s(x) and the two-sided bound from concavity in s into Theorem A. As displayed, with an unknown C, it gives no guaranteed error for B(1.2). Print the share of the arcs (about 4 %; numerical).
- The sentence "it does not use the working paper of Eriksson" needs the credits of F11 beside it.
- An open point of the audit has a short answer: the supremum that defines B(x) is attained for no x > 1. If f is extremal for x, each maximal J with a_J ≠ 0 gives an extremal splitting of x whose two ends have extremal functions. But outside the arcs there is none (item 2), for x ≥ √3 there is none (the Gaussian inequality is strict for τ ≠ 0), and in an arc item 2 leads after finitely many steps to an end b > √3. (One reader only.)
