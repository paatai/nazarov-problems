# Status — paper/lattice-lebesgue

- Target: lattice-lebesgue (problem N223; catalogue entry ATT-nazarov-lebesgue-constants-ball-lower-bound). The conjecture of Nazarov,
  recorded by E. Liflyand, *Lebesgue constants of multiple Fourier series*, Online J. Anal. Comb. 1 (2006), Art. 5 (doi:10.61091/ojac-105),
  §4 "Generalizations of the Bochner–Riesz means", item 4.2, p. 38: L_N(W) ≥ c(W) lnⁿ N for every bounded W ⊂ ℝⁿ containing a ball.
  The paper quotes item 4.2 verbatim (checked against the rendered page of the journal PDF, kept in /tmp only) and uses the literal
  reading of `targets/lattice-lebesgue/NOTE.md` §2: no regularity of W, integer N, c may depend on W. `NOTE.md` gives p. 37; in the
  journal PDF item 4.2 is at the top of p. 38 (§4 starts on p. 37, which ends before item 4.2), so the paper cites p. 38.
- Answer, with the scope of `targets/lattice-lebesgue/AUDIT.md` (coordinator's conclusion, 06:51 PT): **VERIFIED partial; the conjecture
  remains open** in every dimension n ≥ 2.
  - In each dimension the conjecture is equivalent to the lattice statement (Q*_n). If (Q*_n) fails, W = [0,1)ⁿ ∪ Z with Z ⊂ ℚⁿ countable
    is a counterexample. The conjecture in dimension n implies it in dimension n − 1.
  - n = 2: L_λ(W) ≥ (C₀²/(48γ)) ln² λ, uniformly over translates, under condition (H), a fat extreme point in one lattice direction. This
    covers sets star-shaped with respect to a disc, Lipschitz domains (Ω ⊂ W ⊂ Ω̄), polygons (known) and polynomial cusps (in their own
    direction only).
  - n ≥ 2: convexity in a slab next to an extreme point gives c lnⁿ λ (partly known: Yudin's method).
  - Protrusions whose lattice points lie on at most N^{1−ε} hyperplanes are removable.
  - **Open:** (Q*_2), that is, the planar conjecture. The smallest open case is a square with four exponentially thin polygonal cusps
    (W_O, §7), for which, heuristically, the fibre and coset methods give only ln N · ln ln N.
  - The abstract, §1.3–§1.5 and §7 all say this.
- Paper: `main.tex` / `main.pdf`, **15 pp.**, titled "Lower bounds for Lebesgue constants of dilates of non-convex sets: a lattice
  reformulation and the planar case of a fat extreme point".
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`), no affiliation or e-mail. PDF Author is "Curated by Paata
    Ivanisvili", with Creator and Producer empty.
  - Built in /tmp with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. No auxiliary files are in
    the paper directory.
  - The only mention of companies or software agents is the required last line before the bibliography (unnumbered Acknowledgments).
  - Sections: 1 Introduction (verbatim quote, Conjecture 1.1, known results, all statements, the open case, credits and novelty);
    2 Preliminaries; 3 The lattice reformulation; 4 Yudin's decomposition (and Theorem 1.7); 5 A fat extreme point in the plane;
    6 Protrusions on few hyperplanes; 7 The open case; 8 Numerical experiments; 9 Open problems.
- Written from `targets/lattice-lebesgue/` (`NOTE.md`, `constructor_A.md`, `audit_hostile.md`, `AUDIT.md`, `blind_reconstruction_A.md`,
  `blind_reconstruction_B.md`). The constructor's direction π is called ξ in the paper.
  - Fixes applied. F1: explicit λ₀ in Theorem 1.5. F2: open segments allowed in (H), counted by Lemma 2.7(b). F3: in Corollary 1.6(b) the
    sector at the boundary point comes from the Lipschitz chart (Definition 5.3), constants recorded. F4: the class of polygons is stated,
    and NP's larger class is noted. F5 together with blind B's fix C4.1: (H) in every direction only for (a)–(c), in the direction ξ for (d),
    with the example of Remark 5.4(c). F6: hyperplanes without lattice points are discarded (proof of Lemma 6.1). F7 (i)–(iii): Lemma 7.1(b);
    "at least of order ln² N" for each cusp (§7.2); "equivalent to (Q*_2)" (Remark 7.3). L1: Lemma 2.8 is stated and used for finite index
    only. L2: the uniform form of Yudin's theorem is attributed to DEKL (1.10) and presented as known. L3: the exponent-one bound is
    presented as standard (Corollary 2.6). L4: Remark 5.4(b). Blind A: ε ≤ 1 in Corollary 1.9(iii); the added subsets of lines are bounded.
  - Literature tags as in `AUDIT.md`. Proposition 4.1 and Corollary 4.3 KNOWN (Yudin 1979; uniform form DEKL 2017, (1.10)); Corollary 1.6(c)
    KNOWN (NP 1995, §0 item 1; Travaglini 1993, Theorem 1, for unions of convex polygons with integer vertices; also Belinsky's bound
    for polyhedra as recorded in [Li06, (6.1)], see the correction below); Theorem 1.7 partly known
    (Yudin's method; localisation at a vertex in Travaglini 1993; statement not found); Lemma 2.8 standard. "New as far as we can tell":
    Theorem 1.2, Corollary 1.3, Theorem 1.5, Corollary 1.6(a), (b), (d), Theorem 1.8, Corollary 1.9.
- Literature correction (no result affected): `NOTE.md` (line 47) and `audit_hostile.md` (lines 411–413) quote Belinsky's bound from
  [Li06, §6.1, (6.1)] as C₁ ln N ≤ L_N(E) ≤ C₂ lnⁿ N. On the rendered page 57 of the journal PDF, (6.1) reads C₁ lnⁿ N ≤ L_N(E) ≤ C₂ lnⁿ N
  "for each polyhedron E" (the text extraction misplaces the exponent n). The paper states the latter (§1.2) and lists it as a third
  source for Corollary 1.6(c). This removes the "tension in the literature" noted at the end of `audit_hostile.md`.
- Not reported: the constructor's greedy and annealing searches (`constructor_A.md` §8, `code_A/`). The paper reports only a single-point
  addition check, recomputed by `code/example_o.py`.

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to `AUDIT.md` (hostile audit, blind reconstructions A and B). "BEYOND" means beyond
the verified list: these items need a blind check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1, Conj. 1.1 | Verbatim quote [Li06, §4, item 4.2, p. 38]; literal reading (W bounded and contains a ball, nothing else; integer N) | from the source; reading of `NOTE.md` §2 |
| §1.2 | Known results: MPS and Konyagin; Yudin; DEKL (1.10) and Prop. 2.16; Belinsky; Travaglini; NP; Liflyand Thms 1.1, 1.3, 6.1; Petridis; Hanson | literature (see References) |
| Lemma 2.1 | Elementary facts: coefficient bound, translation, GL_n(ℤ) and dilation invariance, products, ‖{0,…,N−1}‖ ≤ 1 + ln N | standard |
| Thm 2.2, (2.1), Thm 2.3 | MPS inequality (C₀ ∈ (0,1]; 1/30 admissible by [JS23, Thm B]); ‖A‖ ≥ C₀ Σ_{j≤\|A\|} 1/j; Hanson's fibre inequality [Ha21, Thm 1.2] | cited; statements checked in the arXiv texts |
| Lemma 2.4 | Fibres above a level: ‖A‖ ≥ C₀ Σ_i ‖A_{m₀+i}‖/(i+1) | consequence of Thm 2.3, used in the verified proofs of Thms 4, 4′ |
| Remark 2.5 | The same inequality from the Hardy–Littlewood inequality, as in DEKL (2.62)–(2.67) | BEYOND (commentary) |
| Cor. 2.6 | ‖A‖ ≥ C₀ ln(1 + \|A\|) for finite A ⊂ ℤⁿ (Kronecker substitution); ‖ℤⁿ ∩ (λW + b)‖ ≥ nC₀ ln⌊2λr/√n⌋ | standard (L3 of the hostile audit, other route); this proof and constant BEYOND |
| Lemma 2.7 | Counting on intervals and lattice lines (open segments allowed); summation by integrals | standard (F2, F6 of the hostile audit) |
| Lemma 2.8 | Coset restriction for subgroups of finite index; ‖A ∩ (a + q′ℤⁿ)‖ = ‖{k : a + q′k ∈ A}‖ | = Lemma 2; verified (A3, hostile); standard |
| Thm 1.2 (i)–(iii) | (Q*_n) ⟺ Conjecture 1.1 ⟺ its form (a′) for real λ, uniform over translates; failure of (Q*_n) gives W = [0,1)ⁿ ∪ Z | = Theorem 1; verified (A1, hostile). Explicit threshold max{1, √n N₀(C)/r, n/r²} and factor 2^{−n} in (i) BEYOND |
| Cor. 1.3 | (Q*_n) ⇒ (Q*_{n−1}); dimension descent of the conjecture | = Corollary 1.1; verified (A2, hostile) |
| Remark 3.1 | (a) an argument seeing W only up to null sets would prove a statement stronger than (Q*_n) for every C; (b) closed sets not reached; (c) C tied to D/r | (b), (c) from constructor Remarks (1), (3); (a) reworded, BEYOND (commentary) |
| Prop. 4.1, Lemma 4.2, Cor. 4.3 | Yudin's theorem, uniform form: ‖ℤⁿ ∩ (λW + b)‖ ≥ a_n lnⁿ(λr/b_n) for convex W ⊃ ball of radius r, a_n = C₀ⁿ/(6ⁿ⁻¹n!), b_n = 64ⁿ⁻¹ | = Proposition 3, Corollary 3.1; verified; KNOWN (Yudin 1979; DEKL (1.10)). Lemma 4.2 in its general form (prescribed fibres below the centre only) BEYOND |
| Thm 1.5 | n = 2, (H) in one lattice direction ⇒ ‖ℤ² ∩ (λW + b)‖ ≥ (C₀²/(48γ)) ln² λ for λ ≥ λ₀ = max{(2^γ\|ξ\|/(κs₀^γ))², 9^γ} | = Theorem 4 with F1, F2; verified (B1, hostile); new as far as we can tell |
| Lemma 5.2 | Sector lemma: an open sector on one side of ξ·(y − x*) = 0 has open sections of length ≥ αs/\|ξ\| for s < \|ξ\|ρ sin(α/2) | BEYOND (replaces the constructor's sector argument; constants differ from F3) |
| Cor. 1.6 (a)–(d) | (H) with γ = 1 in every direction for (a) star-shaped w.r.t. a disc, (b) Lipschitz domains, (c) polygons; (H) in the direction ξ for (d) cusps | = Corollary 4.1 with F3–F5 and C4.1; verified (B2, hostile). (c) KNOWN (Belinsky via [Li06, (6.1)]; NP; Travaglini). Constants κ, s₀ in (a)–(c) BEYOND |
| Remark 5.4 | (a) one extreme point suffices; (b) piecewise-C² domains with corner angles in (0, 2π) are Lipschitz, and Lipschitz domains with infinitely many corners; (c) cusp plus spike: (H) fails in the direction (−1, 0) | (b) first part = L4; (c) as blind B's counterexample. Second part of (b) and the explicit example in (c) BEYOND |
| Thm 1.7 | n ≥ 2, W convex in a slab next to an extreme point ⇒ a_n lnⁿ(λρ₁/b_n), ρ₁ = r₁/‖U⁻¹‖; (a_n/2) lnⁿ λ for large λ | = Theorem 4′; verified (B3, hostile, constant a_n/2); partly known. Explicit form via Lemma 4.2 BEYOND |
| Lemma 6.1, Thm 1.8 | A free residue class mod q for every integer q > p; L_N(W) ≥ Φ(N/q) | = Theorem 5 with F6; verified (A4, hostile; there with a prime q ≤ 2p_N). Every integer q > p BEYOND |
| Cor. 1.9 (i)–(iii) | Removable protrusions with q = p_N + 1; explicit bounds; (iii) with p_N ≤ N^{1−ε}, 0 < ε ≤ 1 | = Corollary 5.1 (blind A caveats applied); verified. Explicit constants with q = p_N + 1 BEYOND |
| Remark 6.2 | (a) examples, including S on the lines x₂ = 1/j (p_N ≤ d(N) ≤ N^{2/3}, ε = 1/3); (b), (c) commentary | divisor example BEYOND |
| §7.1 | Why the methods stop | commentary (constructor §7) |
| Lemma 7.1 | Example O: properties of g; W_O in the interior of the diamond D except at the tips; every segment in a section has length ≤ 2√2 g(C₁s/\|ξ\|) ≤ 2√2 e·exp(−\|ξ\|/(C₁s)), C₁ = √2/(1 − 2/e); (H) fails in every direction | (H) fails: constructor §7 with F7(i); the explicit bounds and their proof BEYOND |
| §7.2, after Lemma 7.1 | Theorem 1.7 does not apply to W_O (strict convexity of g at the nodes 1/j, j ≥ 3) | BEYOND |
| Heuristic 7.2 | Fibre and coset methods give order ln N · ln ln N on W_O | heuristic, labelled; not claimed |
| §7.2, triangle inequality | Each cusp T_ν satisfies (H) in the direction of its base with κ = 2e⁻², γ = 1, s₀ = ½; ‖ℤ² ∩ NT_ν‖ ≥ (C₀²/48) ln² N for N ≥ 4e⁴ | F7(ii) in substance; explicit constants BEYOND |
| Remark 7.3 | (Q*_2) restated with a block I × J (F7(iii)); where the fibre inequality loses | restatement verified (F7(iii)); weight computation BEYOND (commentary) |
| Remark 7.4 | One-sided supersets: Q_N ⊂ R ⊂ ℤⁿ_{≥0} ⇒ ‖R‖ ≥ C₀ⁿ H_Nⁿ (induction with Lemma 2.4), and ≥ π⁻ⁿ H_Nⁿ by the Hardy–Littlewood inequality in each variable | standard in substance (`audit_hostile.md` §4.3, row "§7 Example O": immediate from the polydisc Hardy inequality); this proof BEYOND |
| §8, Table 1 | L_N and fibre sums for the square, W_O and linear cusps, 16 ≤ N ≤ 384; single-point additions to Q_N, N = 8, 12 | evidence only; recomputed by `code/example_o.py`. Table 1 agrees to within 0.01 with the constructor's §8 table, whose ratios the hostile audit checked |
| Problems 9.1–9.5 | W_O; (Q*_2); closed sets; a weighted MPS inequality; analogue of Theorem 1.5 for n ≥ 3 | open; 9.4 and 9.5 are BEYOND (new questions, not checked) |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Theorem 1.2(i): the explicit threshold λ ≥ max{1, √n N₀(C)/r, n/r²} and the factor 2^{−n}, for all b ∈ ℝⁿ and real λ.
2. Theorem 1.2(ii): the details of the construction (Z ⊂ ℚⁿ ∩ [−2C, 2C]ⁿ, Bertrand primes p_i with N/2 < p_i ≤ N, the exceptional set E_i with
   |E_i| ≤ (4C + 1)ⁿ, W Borel and containing B̄((½,…,½), ⅓)).
3. Corollary 2.6: ‖A‖ ≥ C₀ ln(1 + |A|) for every finite A ⊂ ℤⁿ by Kronecker substitution, and ‖ℤⁿ ∩ (λW + b)‖ ≥ nC₀ ln⌊2λr/√n⌋.
4. Remark 2.5: Lemma 2.4 also follows from the Hardy–Littlewood inequality, as in DEKL (2.62)–(2.67).
5. Remark 3.1(a): an argument that sees W only up to null sets and proves the conjecture would prove ‖R‖ ≥ c lnⁿ N for all finite R ⊃ Q_N,
   with c independent of R.
6. Lemma 4.2 in its general form (only the fibres below the centre of the ball are prescribed) and the explicit form of Theorem 1.7,
   ‖ℤⁿ ∩ (λW + b)‖ ≥ a_n lnⁿ(λρ₁/b_n) for λ ≥ b_n/ρ₁, with ρ₁ = r₁/‖U⁻¹‖, and (a_n/2) lnⁿ λ for λ ≥ max{1, (b_n/ρ₁)^{1/(1−2^{−1/n})}}.
7. Lemma 5.2 (sector lemma) and the constants in Corollary 1.6: (a) κ = min{1, r/d}, s₀ = min{1, d/2} with d = ξ·x₀ − u₋;
   (b), (c) κ = min{1, α/|ξ|}, s₀ = min{1, ½|ξ|ρ sin(α/2)}; (d) min{κ, 1}, γ, min{s₀, 1}.
8. Remark 5.4(b), second part (Lipschitz domains bounded by polygonal lines with infinitely many corners are covered by (b) and not by the
   polygon results or [Li06, Theorem 1.3]), and the example of Remark 5.4(c).
9. Lemma 6.1 and Theorem 1.8 for every integer q > p, and Corollary 1.9 with q = p_N + 1 and its explicit bounds, including
   (a_n εⁿ/2) lnⁿ N and (C₀²/(48γ))(ε ln N − ln 2)² in (iii).
10. Remark 6.2(a): the divisor example (p_N ≤ d(N) ≤ 2√N ≤ N^{2/3} for N ≥ 64, so ε = ⅓).
11. Lemma 7.1: the bounds of (a), the statement of (b), and the explicit bound of (c) with C₁ = √2/(1 − 2/e).
12. §7.2: Theorem 1.7 does not apply to W_O, for any direction ξ and any s₀ > 0 (midpoint argument at the nodes of g).
13. §7.2: each cusp satisfies (H) with κ = 2e⁻², γ = 1, s₀ = ½, so ‖ℤ² ∩ NT_ν‖ ≥ (C₀²/48) ln² N for N ≥ 4e⁴ (also for T_ν ∖ [0,1]²).
14. Remark 7.3: the weight computation (if at least cN nonempty columns lie on each side of I, the N columns of I contribute at most 1/c times
    the largest of their norms).
15. Remark 7.4: Q_N ⊂ R ⊂ ℤⁿ_{≥0} implies ‖R‖ ≥ C₀ⁿ H_Nⁿ ≥ C₀ⁿ lnⁿ(N + 1), and ‖R‖ ≥ π⁻ⁿ Σ_{k∈R} Π_j (k_j + 1)⁻¹ ≥ π⁻ⁿ H_Nⁿ by the
    Hardy–Littlewood inequality (DEKL (2.62)) applied in each variable.
16. Problems 9.4 and 9.5 (new questions; the sentence that a rough count suggests Problem 9.4 would not suffice for W_O is labelled as such).
17. §8: the method (grid sizes, the Gauss–Legendre check ‖Q₈‖ = 3.3576 against the grid value 3.3550, exact integer arithmetic for the
    linear cusps), the reading of Table 1, and the single-point additions (smallest increase 0.248 for N = 8 and 0.251 for N = 12).

## References
Twelve items.
- Checked against sources kept in /tmp (not in the repository):
  - [Li06]: journal PDF; the quotation of §4, item 4.2, p. 38; (1.1); Theorems 1.1, 1.3, 6.1; §6.1 and (6.1) (Belinsky's two-sided
    lnⁿ N bound for each polyhedron, "nothing new was added", checked on the rendered page 57); §6.4 (Skopina's asymptotics for
    parallelepipeds and simplices).
  - [DEKL17]: arXiv:1608.03451 text; (1.10) (uniform Yudin bound, attributed there to Yudin) and Proposition 2.16 with (2.62)–(2.67)
    (Hardy–Littlewood inequality and the induction over fibres).
  - [Ha21]: arXiv:2003.01561 text; Theorem 1.1 (the MPS inequality), Theorem 1.2 (fibre inequality with the same constant) and
    Lemma 3.4 (period-R multipliers, the one-dimensional coset restriction).
  - [JS23]: arXiv:2311.17714 text; Theorem B (MPS) and "C_MPS = 1/30 would do".
- [NP95]: checked against its TeX source in `data/pdf/arch_kkr.tex`: §0, item 1) ("for every polygon W, c(W) log² λ ≤ L_λ ≤ C(W) log² λ
  for large λ", recalled as known) and the class of polygons ("neither convex, nor connected; just bounded").
- Bibliographic data checked on Crossref (all DOIs resolve, and title, journal, volume, issue, pages and year match): [Li06], [MPS81],
  [Ko81] (English translation), [Yu79] (English translation), [Tr93], [Pe13], [DEKL17], [Ha21]. [NP95] was not found on Crossref; its data
  are those of the constructor's bibliography.
- Taken from `audit_hostile.md` and the constructor's bibliography, not re-read: the content of [Tr93] (Theorem 1, unions of non-overlapping
  convex polyhedra with integer vertices), [Be77] (cited after [Li06, §6.1]), [Ko81], [Pe13], [Yu79] (not seen; cited for the theorem as
  described in [Li06] and [DEKL17]), [Gr85] (Definition 1.2.1.1, the usual definition of a Lipschitz domain).
- Not cited: the recent works listed in `audit_hostile.md` §4 (Konyagin 2025, Liflyand–Podkorytov 2026, Liflyand 2026,
  Nursultanov–Tikhonov–Weisz 2026, Burgin–Mao 2026, Bloom–Green 2026). According to that audit they concern convex sets, polyhedra,
  hyperbolic crosses, L^p with p > 1 or inverse problems, and none settles the conjecture; they were not re-read.

## Reproducibility (`code/`)
`code/example_o.py` (numpy only) runs single-threaded in about 10 s and prints `code/example_o.txt`; a rerun reproduces the file exactly.
It computes:
- the norms ‖{0,…,N−1}‖ and ‖Q_N‖ = ‖{0,…,N−1}‖², N = 8, 16, 32, 64, by Gauss–Legendre quadrature between consecutive zeros of the
  Dirichlet kernel (the same routine gives the column norms in the fibre sums);
- L_N for the closed square, W_O and the square with linear cusps (exact integer membership test for the linear cusps), N = 16, …, 384,
  by FFT on grids of size f·(3N + 1), with the f = 4 versus f = 8 comparison at N = 64, 128;
- the fibre sums H(A) in the direction e₁ (minimum over the two orders);
- the single-point additions to Q_N inside [−N/2, 3N/2)², N = 8, 12, grid factor 16.

## Status
**Round-1 re-review by audit 1: one remaining required change R5 (Example O is not open). Version 2 needed (incorporating constructor B's
localization results once verified). Audit 2's round-1 re-review: one remaining required change RR1 (code timing/printing), now fixed.**
- Current files: `main.tex` md5 38293c88191cf8805b9b7f0e569a432a, `main.pdf` md5 afced374dc7f58c5e618c9d3e11cc519 (16 pp.); `code/example_o.py`
  (now about 3 min single-threaded: grid factor 8 for all N, single-point checks at two grid sizes) and `code/example_o.txt` regenerated.

## Audits
- 2026-12-07 07:48 PT: paper audit 1 (bc-97987381…) and paper audit 2 (bc-37e3fb48…) launched (time box ~3 h). Blind checks of the statements beyond
  the verified list, derived before reading the paper's proofs: audit 1 items 1–9; audit 2 items 10–17. Both also check the two ledger
  corrections reported by the writer (Liflyand item 4.2 on p. 38; Liflyand (6.1) two-sided lnⁿN for polyhedra).
- 2026-12-07 08:17 PT: paper audit 1 (bc-97987381…, `AUDIT_paper_1.md`): **PASS WITH MINOR REVISIONS.** No mathematical error. Items 1–9: eight VALID,
  item 3 (Corollary 2.6) VALID WITH FIXES; item 9 (Lemma 6.1) holds also for composite q. Proofs follow the verified arguments with all fixes;
  `example_o.py` byte-identical; both ledger corrections hold (quote on p. 38; Liflyand (6.1) two-sided lnⁿN); clean build. Required R1
  (Corollary 2.6: "if W is bounded"), R2 (after Corollary 1.6: (H) asserted only in ξ, may fail in other directions), R3 (Table 1: 6.29 → 6.28,
  16.01 → 16.00), R4 (Travaglini's theorem assumes the origin in the interior and credits Podkorytov 1981); optional O1–O8.
- 2026-12-07 08:33 PT: paper audit 2 (bc-37e3fb48…, `AUDIT_paper_2.md`): **PASS WITH MINOR REVISIONS.** Items 10–16 all VALID; item 17 reproduced
  (incl. ‖Q₈‖ = 3.3576) but with two digit problems; verified core correct with every listed fix; `example_o.py` rerun exact; Liflyand quote verbatim
  on p. 38, (6.1) two-sided; Hanson Thm 1.2, MPS and Crossref data match; clean build. Required R1 (Table 1 rows N = 256, 384 computed with grid
  factor 4 are off by up to 0.025 — rerun with f = 8), R2 (single-point minima from a coarse grid; converged 0.245 and 0.248; restate "grid
  factor 16"), R3 (= audit 1 R4: Travaglini's hypothesis and the attribution to Podkorytov 1981); optional O1–O9. Travaglini [Tr93] has now
  been read by both audits (hypothesis: origin in the interior; Theorem 1 attributed to Podkorytov).
- 2026-12-07 08:35 PT: revision round 1 applied by the coordinator (all required changes of both audits, with the numerics rerun; optional changes
  except audit 1 O2, O3 and audit 2 O2, O8, O9); see `REVISIONS.md`. Re-reviews by both auditors launched.
- 2026-12-07 08:47 PT: re-review by paper audit 1 (round 1): all round-1 revisions correct; `example_o.py` reproduces `example_o.txt` byte for byte; clean
  build. **Required R5: Example O is not an open case** — the cusps have half-width ≤ 1/e < ½, so W_O coincides with the square near each corner,
  and Travaglini's localisation at a vertex (Colloq. Math. 65 (1993), pp. 107 and 110, "partially polygonal" sets) gives L_N(W_O) ≳ ln² N uniformly
  over translates (checked by proof and numerically). The abstract, §1.4, §7 and Problem 9.1 must change (texts and optional O9–O11 in
  `AUDIT_paper_1.md`). This agrees with constructor B's Corollary C2 (`targets/lattice-lebesgue/constructor_B.md`, under audit). Plan: version 2
  of the paper with the localization results (Lemma 1, Theorems C, C′, Corollaries C2–C4) once hostile B and blind C pass.
- 2026-12-07 08:52 PT: re-review by paper audit 2 (round 1): all revisions of both audits correct, numbers match its own computations, rerun reproduces
  `code/example_o.txt` byte for byte (162 s); clean build. Required RR1 (§8: "about ten seconds" outdated; the script did not print the M = 256 value
  and the exact square values) — fixed in round 2 part 1 (see `REVISIONS.md`). R5 (audit 1) pending for version 2.

