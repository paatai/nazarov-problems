# Openness check A1: Bellman functions, Carleson embeddings, two-weight Haar multipliers and bumps

Scope: 23 candidate IDs from P009, P011, P013, P018, P024, P032, P043, P077, P087, written as 22 blocks (the twins P043-Q1 and P077-Q1 share one block). All searches and checks were done on 2026-12-06. The coordinator's status policy for unrefereed claims (2026-12-05) is applied: a claim that rests only on an AI-assisted unrefereed preprint, or only on a machine-checked formalization, is marked UNCLEAR ("claimed solved").

## Summary

| Status | Count | IDs |
|---|---|---|
| SOLVED | 8 | P009-Q1, P009-Q3, P013-Q1, P013-Q2, P013-Q3, P018-Q1, P024-Q2, P077-Q2 |
| PARTIALLY SOLVED | 3 | P011-Q1, P043-Q1, P077-Q1 |
| STILL OPEN | 4 | P011-Q2, P011-Q3, P013-Q4, P087-Q3 |
| UNCLEAR | 8 | P009-Q2, P018-Q2, P024-Q1, P032-Q1, P032-Q2, P077-Q3, P087-Q1, P087-Q2 |

- 2026-12-21: P032-Q1 and P032-Q2 are now SOLVED (preprint); see the last lines of their blocks. The table gives the counts of 2026-12-06.
- 2026-12-21: P077-Q3 is now PARTIALLY SOLVED in the literature; since 2026-12-29 solved by this project in the sense of the source (an open-ended question); see the last line of its block.
- 2026-12-22: P024-Q1 is now PARTIALLY SOLVED in the literature (since 2026-12-21); since 2026-12-29 solved by this project in the sense of the source (an open-ended question); see its block.
- 2026-12-22: P087-Q1 and P087-Q2 are now SOLVED (preprint; M. Pavlov, 20 December 2026; proof checked independently twice by this project); see the last lines of their blocks.

The UNCLEAR entries (2026-12-06) are of two kinds:
- Claimed solved by AI-assisted unrefereed preprints (do not attack): P032-Q1, P087-Q1, P087-Q2.
- Vague or methodological, so that no paper can settle them as stated: P009-Q2, P018-Q2, P024-Q1, P032-Q2, P077-Q3.

Labelling notes.
- P032-Q1: the authors of the claim are established researchers, but the paper states that its key ideas were machine-generated, so I used the "AI-assisted" clause of the policy. If the coordinator reads the policy differently, it becomes SOLVED (preprint). Either way it is not a target.
- P077-Q2 is SOLVED (negative). The answer was in print in 1999, before the question was asked; see the status line of its block (found on 2026-12-22). The two-line example in the block is ours.

## New findings that change catalogue assessments

- P018-Q1 has been solved since 2006. Vasyunin and Volberg computed the exact Bellman function of the two-weight inequality (3.1) (Algebra i Analiz 18 (2006); St. Petersburg Math. J. 18 (2007) 201–222). In the normalization of P018 it is exactly the NTV supersolution 16√(uv) − 4uv, so the constant 16 is sharp. This confirms the catalogue's own hint.
- P087-Q1 and P087-Q2: an unrefereed AI-assisted preprint (arXiv:2610.35949, v2 2026-11-08) claims the separated (one-sided) Orlicz bump theorem in L² for all Calderón–Zygmund operators, via sparse domination. The full proof covers doubling Young functions Φ with Φ(t)/(t log t) eventually increasing; general Φ and other exponents are only outlined. I read the core proof and found no gap. P087's authors expected the conjecture to be false. Under the policy: UNCLEAR, do not attack.
- P077-Q2 has a negative answer by an elementary example. With w = 1_[0,1] and v = 1+|x|, the one-sided condition sup_I ⟨w⟩_I ‖v‖_{L^Φ(I)} is at most 3 for every Φ (even with the L^∞ norm in place of L^Φ), yet v^{1/2} H(w^{1/2} f) is not in L² for f = 1_[0,1]. A localized version (w = 1_[0,δ]) shows that the failure is not caused by tails. Weak type does hold (P087, Theorem 3.2).
- P011-Q1: the published version of P011 (J. Amer. Math. Soc. 12 (1999), p. 911) already says that the main result, the Sawyer-type theorem for Haar multipliers, "fails in any L^p with p ≠ 2". The proof is in an unpublished manuscript of Nazarov (described in Vuorinen, J. Fourier Anal. Appl. 2016, §4). A published proof of the analogous failure for the Hilbert transform exists (Alexis–Sawyer–Uriarte-Tuero, J. Anal. Math. 2025). What is left is a published counterexample for the uniform family T_σ with the full copied list of conditions.
- P011-Q2: a rough computation (mine, not checked in detail) suggests that v = w = log(e+|x|) satisfy the four conditions other than (1.1) while (1.1) fails, so (1.1) would not be implied by the other four. The other non-implications remain open.
- P032-Q1: besides the claim itself (arXiv:2609.28311), there is a public Lean 4/Mathlib formalization of its Corollary 2 (a public code repository, last updated 2026-11-24), and later 2026 preprints already quote the sharp norm as known.

## Shared search log (2026-12-06)

Tools:
- OpenAlex API: title/keyword search, citing works (filter `cites:`), and full-text phrase search.
- arXiv: the export API returned HTTP 429 (rate limited) for every query from this machine on 2026-12-06, so there are 0 usable arXiv API hits. Abstracts were read from arxiv.org/abs pages and sources from arxiv.org/e-print.
- zbMATH Open API.
- WebSearch, 5 results per query; MathOverflow via WebSearch restricted to mathoverflow.net.
- A public code repository holding the Lean 4 formalization of the P032-Q1 claim; cloned and inspected, not rebuilt.

arXiv sources downloaded and grepped: 0803.2247, 1411.5408, 1412.2127, 1504.05759, 1604.05505, 1608.06728, 1112.0676, 2301.10046, 2308.15739, 2604.18303, 2608.23388, 2609.28311, 2610.19410, 2610.31888, 2610.32444, 2610.35949, 2611.22097, 2611.23073. Also read: full texts of arXiv:1508.07668 (Vasyunin's Cincinnati lectures), arXiv:2008.05866 (Lerner), the J. Amer. Math. Soc. text of P011, and the local TeX sources of P009, P011, P077 and P087 in `data/src`.

OpenAlex citing-work counts (all titles scanned):

| Cited work | Citing works |
|---|---|
| P011 (W1842691486) | 273 |
| P013 (W2064560905) | 44 |
| P018 (W45219043) | 104 |
| P032 (W1751859210) | 77 |
| P077 (W2060737399) | 36 |
| P087 (W1573396845) | 7 |
| NPTV 2002, vector Carleson (W1996040252) | 61 |
| arXiv:2609.28311, Iwaniec claim (W7214226444) | 5 |
| arXiv:2610.35949, separated bumps claim (W7224104824) | 1 |

OpenAlex title/keyword searches (hits):
- "Sharp Higher Integrability Theory Beurling-Ahlfors": 239
- "hunt for a Bellman function Nazarov Treil": 280
- "Extrapolation and factorization of matrix weights Bownik Cruz-Uribe": 42
- "operator weights infinite dimensional A_infinity Hilbert transform": 1
- "inverse volume inequalities for matrix weights": 81001 (noise)
- "matrix A_infinity weights characterizations": 0
- "operator-valued weights Muckenhoupt infinite-dimensional Hilbert space counterexample": 103
- "Asymptotic properties of the vector Carleson embedding theorem Goldberg": 25
- "Sharp estimates in vector Carleson imbedding theorem and for vector paraproducts": 73
- "Carleson potentials and the reproducing kernel thesis for embedding theorems": 91
- "operator-valued Carleson measure characterization Hardy space vector-valued embedding infinite dimensional": 230
- "Two weight Lp inequalities for dyadic shifts and the dyadic square function": 461
- "The T1 theorem for the Hilbert transform fails when p not 2": 4406
- "two weight Lp martingale transforms Haar multipliers quadratic testing counterexample": 9
- "two weight L^p inequality martingale transforms testing conditions Haar shifts p>2": 260
- "almost intertwine singular unitary operators rank one": 2786
- "operators intertwining unitary operators modulo compact singular spectrum scattering": 476
- "separated bump conjecture": 11559
- "two weight inequality Riesz transforms characterization general measures open problem": 2195
- "bump conditions general measures two weight singular integral non absolutely continuous": 1287
- Citation checks: "Bellman functions for a certain two-weight inequality case study": top hit Vasyunin–Volberg 2007; "Cincinnati lectures on Bellman functions"; "Entropy conditions in two weight inequalities for singular integral operators"; "Two weight inequalities for Riesz transforms: uniformly full dimension weights" (3739); "energy conditions are not necessary Riesz transform two weight" (3262); "T1 theorem for the Riesz transforms fails p not 2 Alexis Sawyer Uriarte-Tuero" (4); "Sawyer Wick quadratic T1 doubling measures two weight" (8); "Energy counterexamples in two weight Calderón-Zygmund theory" (225).
- For OpenAlex keyword searches with large counts, only the top 25 results by relevance were scanned.

OpenAlex full-text phrase searches (hits):
- "Sawyer type testing conditions Haar multiplier p not 2": 0
- "unpublished counterexample Nazarov Haar multiplier testing": 0
- "almost intertwines two singular unitary operators": 0

zbMATH Open (hits):
- "intertwin* singular unitary rank one perturbation": 2
- "separated bump*": 56
- "two weight Haar multipliers L^p": 3 (P011; P043; one unrelated)
- "Green potential two weight Hilbert transform": 0
- "Iwaniec conjecture Beurling": 12 (the 2026 claim; a 2026 preprint by Bañuelos on Cotlar martingale transforms; older partial results such as Bañuelos–Janakiraman 2008; no refereed proof)
- "Bellman function Carleson embedding exact": 2 (Lai 2014; Nazarov–Treil 1996)
- "one-sided bump Bellman": 3 (P087; Lacey 2016; Treil–Volberg 2016)
- "operator weights infinite dimensional A_infty": 0
- "analytic operator Carleson measure characterization": 48 (scalar Dirichlet/Besov-space Carleson measures; nothing operator-valued)
- zbMATH Open returns HTTP 404 ("No results found") for zero-hit queries.

WebSearch (5 results per query):
- "separated bump conjecture Calderón-Zygmund operators proof 2026". Returned Lerner (arXiv:2008.05866), arXiv:2610.35949, Lacey (Hokkaido 2016) and Kakaroumpas (arXiv:1908.02867). The engine's summary said that arXiv:2610.35949 does not prove the original separated Orlicz conjecture. That is only partly right: by the paper's Theorem 2.5 and Remark 7.2 (which I read), it claims a full proof for doubling Φ with Φ(t)/(t log t) eventually increasing, and only outlines the general case in §8.
- "two weight Haar multipliers L^p p≠2 Sawyer testing fails counterexample Nazarov unpublished". Returned arXiv:1412.2127, arXiv:1504.05759, arXiv:2301.10046, Vuorinen's thesis (Helsinki) and arXiv:1811.11299.
- "site:mathoverflow.net two weight Hilbert transform bump condition one weight": no relevant thread.
- "Nazarov Pisier Treil Volberg "Sharp estimates in vector Carleson imbedding theorem and for vector paraproducts" log n harmonic extension disc". Returned the zbMATH review of NPTV 2002 and of Goldberg 2002, and arXiv:1409.3810.
- Two earlier WebSearch queries whose exact strings were not retained: (a) the exact Bellman function of the two-weight inequality with constant 16 (led to arXiv:1508.07668, §2); (b) the 2026 status of the Iwaniec conjecture (led to the formalization report and repository).

---

### P009-Q1: the exact Bellman function of the dyadic Carleson embedding theorem
- Statement: Find B(F,f,M) = sup |I|^{-1} Σ_{J⊂I} μ_J ⟨φ⟩_J², the supremum over φ with ⟨φ⟩_I = f, ⟨φ²⟩_I = F and over Carleson sequences with |J|^{-1} Σ_{J'⊂J} μ_{J'} ≤ 1 for all dyadic J and |I|^{-1} Σ_{J⊂I} μ_J = M.
- Status: SOLVED.
- Evidence:
  - A. Melas, "The Bellman functions of dyadic-like maximal operators and related inequalities", Adv. Math. 192 (2005) 310–340, DOI 10.1016/j.aim.2004.04.013, found the formula by combinatorial arguments.
  - V. Vasyunin and A. Volberg, "Monge–Ampère equation and Bellman optimization of Carleson embedding theorems", Amer. Math. Soc. Transl. (2) 226 (2009) 195–238, DOI 10.1090/trans2/226/16, arXiv:0803.2247, rederive it by solving the Monge–Ampère equation. With x1 = f, x2 = F, x3 = M, for x1² ≤ x2 and 0 < x3 ≤ 1:
    - B = x3 x2 / ([1 − 2a]² [1 − 4a(1 − x3)]), where a ∈ [0, 1/4] is the unique root of the cubic x1²/x2 = [(1 − 2a(1 − x3))/(1 − 2a)]² (1 − 4a)/(1 − 4a(1 − x3));
    - their text says "the formula for B(x1,x2,x3) was found in [M]" (= Melas);
    - they also give the version with m ≤ x3 ≤ M.
  - J. Lai, "The Bellman functions of the Carleson Embedding Theorem and the Doob's Martingale Inequality", arXiv:1411.5408, gives another derivation.
- Most recent confirmation of openness: not applicable.
- Best known results now: the exact formula above. Its supremum over M is 4F, so the constant 4 is sharp (consistent with P018, Theorem 3.3).
- Searches done:
  - OpenAlex search "hunt for a Bellman function Nazarov Treil" (280);
  - WebSearch on the exact Bellman function (5 results; exact string not retained, see the shared log);
  - arXiv abs pages and sources of 0803.2247 and 1411.5408 (arXiv API: 429);
  - zbMATH "Bellman function Carleson embedding exact" (2). All on 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a (solved); key difficulty=none left; suggested angle=none.

### P009-Q2: is the strong (A_{p,0}) condition sufficient for anything when dim E = ∞?
- Statement: For operator weights W on an infinite-dimensional Hilbert space E, does the strong (A_{p,0}) condition of P009 §11.4 (the proposed substitute for A_∞) imply any nontrivial estimate?
- Status: UNCLEAR (open-ended; no paper studies this condition in infinite dimensions).
- Evidence (related only):
  - T. Hytönen, Y. Li, D. Yang and W. Yuan, "Real-variable theory of function spaces with operator-valued A_p weights in Banach spaces", arXiv:2604.18303 (2026). They show that every infinite-dimensional Banach space carries an operator-valued A_p weight V for which the Hilbert transform is unbounded on L^p(V). They also prove a weak reverse Hölder inequality that follows from operator A_p and suffices for Besov and Triebel–Lizorkin theory (a positive "A_∞-like" substitute, but not the strong (A_{p,0}) condition).
  - S. Pott, "A sufficient condition for the boundedness of operator-weighted martingale transforms and Hilbert transform", Studia Math. 182 (2007) 99–111, DOI 10.4064/sm182-2-1.
  - A. Aleman and O. Constantin, "The Bergman projection on vector-valued L²-spaces with operator-valued weights", J. Funct. Anal. 262 (2012) 2359–2378, DOI 10.1016/j.jfa.2011.12.005 (a positive infinite-dimensional result).
  - A. Limani and S. Pott, "Sparse Lerner operators in infinite dimensions", arXiv:2103.17005.
- Most recent confirmation of openness: Hytönen–Li–Yang–Yuan (2026): "much of what is known concerns ``no go'' theorems pointing to the failure of natural extensions of familiar results from finite dimensions, even in the supposedly simplest case of p=2 and a Hilbert space".
- Best known results now: operator A_p does not give L^p(V)-boundedness of the Hilbert transform in any infinite-dimensional space. Function-space theory (Besov, Triebel–Lizorkin) works under operator A_p alone.
- Searches done:
  - OpenAlex "operator weights infinite dimensional A_infinity Hilbert transform" (1), "matrix A_infinity weights characterizations" (0), "operator-valued weights Muckenhoupt infinite-dimensional Hilbert space counterexample" (103), "inverse volume inequalities for matrix weights" (81001, noise);
  - zbMATH "operator weights infinite dimensional A_infty" (0);
  - source of arXiv:2604.18303 grepped. 2026-12-06.
- Attack assessment: precision=vague; tractability in a 2-day intense effort=low; key difficulty=no target estimate is specified; suggested angle=ask whether strong (A_{p,0}) implies the weak reverse Hölder property of arXiv:2604.18303, or the Pott (2007) sufficient condition.

### P009-Q3: matrix Jones factorization and Rubio de Francia extrapolation
- Statement: For d×d matrix weights (d ≥ 2), find analogues of Jones' factorization of A_p weights into A_1 weights and of Rubio de Francia extrapolation.
- Status: SOLVED.
- Evidence: M. Bownik and D. Cruz-Uribe, "Extrapolation and factorization of matrix weights", arXiv:2210.09443, Math. Ann. 395 (2026), DOI 10.1007/s00208-026-03465-x. They prove a Rubio de Francia extrapolation theorem for matrix A_p weights, and a Jones-type factorization of matrix A_p weights in terms of matrix A_1 weights. D. Cruz-Uribe's survey arXiv:2508.13352 says of these problems: "These problems were finally solved in 2022".
- Most recent confirmation of openness: not applicable.
- Best known results now: matrix extrapolation and factorization as above (see also `catalog/attributed/nazarov-treil-matrix-factorization-extrapolation.md`).
- Searches done: OpenAlex "Extrapolation and factorization of matrix weights Bownik Cruz-Uribe" (42); the attributed-problem file; DOI lookup. 2026-12-06.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=n/a (solved); key difficulty=none left; suggested angle=none.

### P011-Q1: two-weight L^p (p ≠ 2) bounds for the Haar multiplier family: is the copied list equivalent?
- Statement: For 1 < p < ∞, p ≠ 2, is sup_σ ‖T_σ‖_{L^p(μ)→L^p(ν)} < ∞ for the Haar multipliers T_σ (σ_I = ±1) characterized by the literal L^p copies of the p = 2 conditions (Sawyer-type testing on indicators, or the list of five real-variable conditions)? The authors expect not.
- Status: PARTIALLY SOLVED (the negative answer is asserted in print and proved in an unpublished manuscript; the family version is not published).
- Evidence:
  - The published P011 (J. Amer. Math. Soc. 12 (1999), p. 911) says: "since the main result of our paper - Sawyer type theorem for Haar multipliers - fails in any L^p with p ≠ 2, we decided not to include the corresponding pieces."
  - E. Vuorinen, "L^p(μ) → L^q(ν) characterization for well localized operators", J. Fourier Anal. Appl. 22 (2016) 1059–1075, DOI 10.1007/s00041-015-9453-7, arXiv:1412.2127, §4. Nazarov's manuscript "fixes an exponent 1<p<∞, p≠2, and provides an example of a certain operator related to Haar multipliers for which the Sawyer type testing conditions with the exponent p do not imply the corresponding quantitative two weight estimate". The consequence stated there is that no constant C bounds all well-localized operators satisfying L^p testing.
  - E. Vuorinen, "Two-weight L^p-inequalities for dyadic shifts and the dyadic square function", Studia Math. 237 (2017) 25–56, DOI 10.4064/sm8288-9-2016, arXiv:1504.05759. It characterizes L^p → L^q two-weight bounds for dyadic shifts (including Haar multipliers) by quadratic (R-bounded) testing, and repeats that Nazarov's example is unpublished.
  - T. Hytönen and E. Vuorinen, "A two-weight inequality between L^p(ℓ²) and L^p", Mathematika 64 (2018) 284–302, DOI 10.1112/S0025579317000511.
  - M. Alexis, E. Sawyer and I. Uriarte-Tuero, "The T1 theorem for the Hilbert transform fails when p ≠ 2", J. Anal. Math. 156 (2025) 27–33, DOI 10.1007/s11854-025-0373-4, arXiv:2301.10046. This is a published proof of the failure for H. Their Remark 2 says that for general Haar multipliers the two-weight T1 theorem fails for all p ≠ 2, "and a Bellman proof can be found in an unpublished note of F. Nazarov".
- Most recent confirmation of openness: no paper calls it open. The published record (2025) still points to the unpublished note. For the uniform family T_σ with the copied five-condition list, no counterexample is published.
- Best known results now: for p ≠ 2, quadratic testing characterizes dyadic shifts (Vuorinen 2017); scalar testing does not suffice (unpublished, Nazarov).
- Searches done:
  - OpenAlex citing works of P011 (273, all titles scanned);
  - OpenAlex "Two weight Lp inequalities for dyadic shifts and the dyadic square function" (461), "The T1 theorem for the Hilbert transform fails when p not 2" (4406), "two weight Lp martingale transforms Haar multipliers quadratic testing counterexample" (9), "two weight L^p inequality martingale transforms testing conditions Haar shifts p>2" (260);
  - OpenAlex full text "Sawyer type testing conditions Haar multiplier p not 2" (0), "unpublished counterexample Nazarov Haar multiplier testing" (0);
  - zbMATH "two weight Haar multipliers L^p" (3);
  - WebSearch "two weight Haar multipliers L^p p≠2 Sawyer testing fails counterexample Nazarov unpublished" (5);
  - sources of 1412.2127, 1504.05759 and 2301.10046 grepped. 2026-12-06.
- Attack assessment: precision=semi (precise once the family and the list are fixed); tractability in a 2-day intense effort=medium; key difficulty=the uniform family is a randomized (square-function-type) object, so the single-multiplier example does not transfer directly; suggested angle=reconstruct Nazarov's Bellman obstruction for one multiplier, then test it against the five copied conditions with all signs.
- 2026-12-22 (16:09 PT): status unchanged. The sentence of the published version (p. 911) that the Sawyer type theorem fails for every p ≠ 2 is right for the families with arbitrary fixed coefficients a_I > 0 that are treated there (example on sheet N004, checked by two readers, no blind reconstruction). It does not contradict our theorem on sheet N004, which concerns coefficients ±1 and, more generally, 0 < inf a_I ≤ sup a_I < ∞.
- 2026-12-28 (13:00 PT): status unchanged. For the Hilbert transform a characterization by *quadratic* tests for all 1 < p < ∞ is proved in an unrefereed preprint of Li, Sawyer, Shen and Wick (arXiv:2612.37913, 22 December 2026; see P077-Q1). It does not concern Haar multipliers.

### P011-Q2: are the five conditions independent?
- Statement: For weights v, w on ℝ, is each of the five conditions (1.1) joint A_2, (1.2), (1.3), (T0-1), (T0-2) of P011 (which together characterize sup_σ ‖T_σ‖_{L²(w^{-1})→L²(v)} < ∞) not implied by the other four?
- Status: STILL OPEN.
- Evidence: none in the literature (273 citing works scanned). Only the 1997 non-implications quoted in P011 are known: Nazarov's counterexample to Sarason's problem shows that (1.1) alone implies neither (1.2) nor (1.3). My own rough sketch (not checked in detail) suggests that v = w = log(e + |x|) satisfy (1.2), (1.3), (T0-1) and (T0-2) with ⟨w⟩_J-growth on the right-hand side, while ⟨v⟩_J⟨w⟩_J ≈ log²|J| → ∞. That would make (1.1) independent of the other four.
- Most recent confirmation of openness: P011 itself (1999): "This is most probably so, but the proof should be quite involved." No later mention found.
- Best known results now: (1.1) does not imply (1.2) or (1.3) (Nazarov 1997). In the one-weight case v = w^{-1}, (1.1) implies (1.2) and (1.3).
- Searches done: OpenAlex citing works of P011 (273, all titles scanned); the OpenAlex and zbMATH queries listed under P011-Q1. 2026-12-06.
- Attack assessment: precision=precise (once "the five conditions" are fixed as in the catalogue); tractability in a 2-day intense effort=medium-high; key difficulty=making (T0-1)/(T0-2) fail while all Carleson-type conditions hold, which needs multiscale constructions controlling α_I; suggested angle=dyadic step weights built from Bellman extremals, with each non-implication checked numerically on finite trees first.
- 2026-12-22 (16:09 PT): status unchanged. The published version (Section 5, p. 926) repeats the question for an arbitrary fixed sequence of coefficients a_I > 0. There the answer depends on the sequence: not independent for 0 < inf a_I ≤ sup a_I < ∞ (in particular for coefficients ±1, the case of the arXiv version; our theorem on sheet N005), independent for some bounded sequences (own examples; `targets/five-conditions/AUDIT.md`, last section).

### P011-Q3: are the Green-potential sufficient conditions for the two-weight Hilbert transform necessary?
- Statement: Are the sufficient conditions (8.1)–(8.4) of P011 Theorem 8.2 (for example G(|v'|²w) ≤ Cv, with Poisson extensions on the disc) also necessary for H: L²(w^{-1}) → L²(v) to be bounded?
- Status: STILL OPEN (no paper addresses these conditions; the authors expect "no").
- Evidence: no later work on these conditions (273 citing works scanned). The two-weight Hilbert problem was solved by Poisson-A_2 plus testing (LSSUT 2014; Lacey 2014; Hytönen 2018), which gives a way to check a counterexample. Observation: for harmonic v, |∇v|²/v = Δ(v log v). So in the one-weight case w = 1/v, where P[1/v] ≈ 1/P[v] for A_2 weights, condition (8.2) becomes a Poisson-entropy (Fujii–Wilson-type A_∞) bound, which A_2 weights satisfy; necessity can therefore only fail for genuinely two-weight pairs.
- Most recent confirmation of openness: P011, J. Amer. Math. Soc. version (1999): "However these conditions are most probably not necessary."
- Best known results now: sufficiency only.
- Searches done: OpenAlex citing works of P011 (273); zbMATH "Green potential two weight Hilbert transform" (0). 2026-12-06.
- Attack assessment: precision=semi (precise as a yes/no question for (8.2)–(8.4)); tractability in a 2-day intense effort=medium; key difficulty=building a pair where H is bounded (verified by testing) but a mixed potential such as G(|∇v|²w) is large; suggested angle=take v oscillating on a thin set where w is concentrated, and use Green's formula to write (8.2) as a Poisson-averaged mixed entropy.

### P013-Q1: sharp dimensional growth of the vector dyadic Carleson embedding
- Statement: For n×n matrix measures, determine the order in n of sup_μ ‖A‖_{L²(ℂ^n)→L²(μ)} / ‖μ‖_C for the dyadic Carleson embedding A.
- Status: SOLVED (the answer is ≍ log n).
- Evidence:
  - M. Goldberg, "Asymptotic properties of the vector Carleson embedding theorem", Proc. Amer. Math. Soc. 130 (2002) 529–531, DOI 10.1090/S0002-9939-01-06109-3: "The dyadic Carleson embedding operator acting on ℂ^n-valued functions has norm at least C log n."
  - F. Nazarov, G. Pisier, S. Treil and A. Volberg, "Sharp estimates in vector Carleson imbedding theorem and for vector paraproducts", J. Reine Angew. Math. 542 (2002) 147–171, DOI 10.1515/crll.2002.004: the same lower bound, with the upper bound C log n (P013; also Katz).
- Most recent confirmation of openness: not applicable.
- Best known results now: c log n ≤ sup ≤ C log n.
- Searches done: OpenAlex "Asymptotic properties of the vector Carleson embedding theorem Goldberg" (25), "Sharp estimates in vector Carleson imbedding theorem and for vector paraproducts" (73); citing works of P013 (44) and of NPTV 2002 (61); WebSearch (NPTV query, 5). 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a (solved); key difficulty=none left; suggested angle=none.

### P013-Q2: the harmonic (Poisson) embedding instead of the dyadic one
- Statement: Find the sharp growth in n = dim H of the norm of the harmonic-extension embedding L²(𝕋;H) → L²(H;μ) over operator measures μ with Carleson intensity ≤ 1.
- Status: SOLVED (≍ log n).
- Evidence: NPTV 2002 (above). The zbMATH review lists "Carleson measures in the upper half-plane" among its objects and says the paper finds "the sharp dimensional estimates for our objects"; the continuous embedding grows like log n. E. Rydhe, "Two more counterexamples to the infinite dimensional Carleson embedding theorem", Int. Math. Res. Not. IMRN 2018, 7655–7680, DOI 10.1093/imrn/rnx120, arXiv:1608.06728, gives an explicit infinite-dimensional counterexample.
- Most recent confirmation of openness: not applicable.
- Best known results now: ≍ log n in dimension n; unbounded in infinite dimensions (explicit example: Rydhe).
- Searches done: as for P013-Q1, plus the source of arXiv:1608.06728. 2026-12-06.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=n/a (solved); key difficulty=none left; suggested angle=none.

### P013-Q3: a measure that embeds analytic but not antianalytic vector functions
- Statement: Construct a positive operator-valued measure μ on 𝔻 (dim H = ∞) that embeds H²(H) boundedly into L²(μ) but does not embed antianalytic functions.
- Status: SOLVED.
- Evidence: E. Rydhe, "Vectorial Hankel operators, Carleson embeddings, and notions of BMOA", Geom. Funct. Anal. 27 (2017) 427–451, DOI 10.1007/s00039-017-0400-4, arXiv:1604.05505. His characterization of fractional-derivative Hankel boundedness by an antianalytic embedding condition yields that the analytic and antianalytic embeddings are not equivalent; the paper says "We answer this question in the negative" (see `catalog/attributed/ntv-analytic-vs-antianalytic-carleson.md`).
- Most recent confirmation of openness: not applicable.
- Best known results now: such measures exist (Rydhe 2017).
- Searches done: citing works of P013 (44); source of 1604.05505 grepped; the attributed-problem file. 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a (solved); key difficulty=none left; suggested angle=none.

### P013-Q4: characterize the measures that embed analytic vector functions
- Statement: Give a checkable characterization of positive operator measures μ on 𝔻 with ∫(dμ f, f) ≤ C‖f‖²_{H²(H)} for all f ∈ H²(H), dim H = ∞.
- Status: STILL OPEN (vague: "checkable" is not defined).
- Evidence: only partial characterizations for special measures. Rydhe (GAFA 2017) handles the antianalytic and fractional-derivative cases; the reproducing-kernel thesis fails (NPTV/NTV counterexamples; Rydhe IMRN 2018 for measures with tensor-square density).
- Most recent confirmation of openness: Rydhe, GAFA 27 (2017), abstract: "Obtaining concrete characterizations of BMOA_NC(L(H)) has proven to be notoriously hard". This is the space of symbols of bounded Hankel operators on H²(H), which Rydhe relates to operator Carleson embedding conditions.
- Best known results now: no real-variable characterization; Carleson intensity is necessary but not sufficient.
- Searches done: OpenAlex "operator-valued Carleson measure characterization Hardy space vector-valued embedding infinite dimensional" (230), "Carleson potentials and the reproducing kernel thesis for embedding theorems" (91); citing works of P013 (44); zbMATH "analytic operator Carleson measure characterization" (48, all scalar). 2026-12-06.
- Attack assessment: precision=vague; tractability in a 2-day intense effort=low; key difficulty=contains the notoriously hard BMOA_NC characterization; suggested angle=none for a short effort.
- 2026-12-22, 00:20 PT: status unchanged (STILL OPEN); **new partial result of this project** (sheet N010, `targets/operator-carleson-curvature/AUDIT.md`; hostile audit and blind reconstruction VALID): an abstract characterization with constants independent of dim H. The embedding holds iff μ(D(z)) ≤ (1−|z|²)³Ψ′(z)*Ψ′(z) for a bounded analytic operator function Ψ (D(z): pseudohyperbolic disc of radius 1/2), iff ∂∂̄φ ≥ (∂φ)*(∂φ) + c·(1−|z|²)^{−3}μ(D(z)) has a bounded self-adjoint solution φ, iff the embedding holds for all H-valued conformal martingales. This is of the type of the Nehari–Page theorem and gives no test for μ. Added to the literature: S. Treil, Algebra i Analiz 1 (1989), no. 6, 200–234 (such embeddings are vectorial Hankel operators), and L. B. Page, Trans. AMS 150 (1970), 529–539; together they give, for discrete measures, a criterion with a bounded analytic function. Rydhe (IMRN 2018, p. 2 of the arXiv version) still calls it "of interest to characterize the class of measures". (Rydhe's first name is Eskil.)
- 2026-12-22, 08:14 PT: status unchanged (STILL OPEN); **second partial result of this project** (sheet N010, `targets/operator-carleson-embedding-2/AUDIT.md`; hostile audit and blind reconstruction VALID). With d = dim H: testing all bounded analytic functions on Carleson boxes suffices in every dimension; every family of at most exp(exp(d^{1−ε})) test functions fixed in advance loses a factor log² d, as much as the reproducing kernels; so does every condition that does not distinguish μ from its transpose or mirror image; testing the adjoint operator on 1_{Q_I}x loses exactly log d; in the bidisc the adjoint test on rectangles is not sufficient. Added to the literature: Blasco–Pott, J. Operator Theory 63 (2010); Hänninen, Israel J. Math. 219 (2017). A condition on μ itself is still not known.
- 2026-12-28 (13:00 PT): status unchanged. The constant e in Uchiyama's lemma, which is used for the scalar case on sheet N010, is best possible: K. Domelevo, S. Petermichl, arXiv:2612.41378v1 (24 December 2026, preprint; the theorem was read, not the proof).
- 2026-12-29 (20:26 PT): status unchanged (STILL OPEN); this project's label stays **partial** (status panel of three new readers, 3 of 3 votes: `catalog/recheck/panel_N010_A.md`, `_B.md`, `_C.md`). Reason: the criteria on sheet N010 ask for an auxiliary function, and for a given μ its existence is the embedding again; the source has a condition on μ (Theorem A) and a test on fixed functions (Corollary B) for dim H = 1. Missing: a condition on μ, or a test on functions that are computed from μ, with constants independent of dim H, already for the Carleson measures of H² of the bidisc. The word "only" in the source can be read in two ways: an embedding for analytic functions only, or measures that embed the analytic but not the antianalytic functions; by the reflection z ↦ z̄ a criterion for the first reading gives one for the second. The sheet says so now.

### P018-Q1: solve the Bellman equation for the two-weight inequality (3.1)
- Statement: Find the true Bellman function B(u,v) of the inequality |I|^{-1} Σ_{J⊂I} |Δ_J u||Δ_J v||J| ≤ C⟨u⟩_I^{1/2}⟨v⟩_I^{1/2} under ⟨u⟩_J⟨v⟩_J ≤ 1, where Δ_J u = ⟨u⟩_{J+} − ⟨u⟩_{J−}, and with it the sharp constant (16 in P018).
- Status: SOLVED.
- Evidence: V. Vasyunin and A. Volberg, "The Bellman functions for a certain two-weight inequality: a case study", Algebra i Analiz 18 (2006), no. 2, 24–56; St. Petersburg Math. J. 18 (2007) 201–222, DOI 10.1090/S1061-0022-07-00953-3. Vasyunin's "Cincinnati lectures on Bellman functions", arXiv:1508.07668, §2, summarizes the result.
  - Setting: B(x;m,M) = sup |J|^{-1} Σ |(u,h_I)||(v,h_I)| under m² ≤ ⟨u⟩_I⟨v⟩_I ≤ M².
  - Result: "B(x;m,M) = 4M√(x1x2) − x1x2 + m² − 4mM".
  - In P018's normalization (m = 0, M = 1, and |Δ_I u||Δ_I v||I| = 4|(u,h_I)||(v,h_I)|) this is 16√(uv) − 4uv = 4(4√(uv) − uv), exactly NTV's supersolution.
- Most recent confirmation of openness: not applicable.
- Best known results now: exact Bellman function as above; the constant 16 is sharp, attained in the limit ⟨u⟩⟨v⟩ → 0.
- Searches done: WebSearch on the exact Bellman function with constant 16 (5 results; exact string not retained, see the shared log); OpenAlex "Bellman functions for a certain two-weight inequality case study" (top hit) and "Cincinnati lectures on Bellman functions"; citing works of P018 (104, all titles scanned). 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a (solved); key difficulty=none left; suggested angle=none.

### P018-Q2: is solvability of the (interpreted) Bellman equation necessary or sufficient?
- Statement: For dyadic Bellman problems, is solvability of a suitably interpreted Bellman equation (sup over α attained at α ≠ 0) necessary, or sufficient, for the estimate?
- Status: UNCLEAR (methodological; no fixed class of problems).
- Evidence (partial, for specific classes):
  - P. Ivanisvili, N. Osipov, D. Stolyarov, V. Vasyunin and P. Zatitskiy, "Bellman function for extremal problems in BMO", Trans. Amer. Math. Soc. 368 (2016) 3415–3468, DOI 10.1090/tran/6460. Minimal locally concave functions on parabolic strips, built from Monge–Ampère foliations.
  - D. Stolyarov and P. Zatitskiy, "Theory of locally concave functions and its applications to sharp estimates of integral functionals", Adv. Math. 291 (2016) 228–273, DOI 10.1016/j.aim.2015.11.048.
  - P. Ivanisvili, D. Stolyarov, V. Vasyunin and P. Zatitskiy, "Bellman functions on simple non-convex domains in the plane", arXiv:2305.03523, Mem. Eur. Math. Soc. (2026), DOI 10.4171/mems/30.
  - For these classes the true Bellman function is the minimal locally concave solution, characterized by a homogeneous Monge–Ampère equation. This gives necessity and sufficiency within the class, not in general.
- Most recent confirmation of openness: none found; no paper poses the general question.
- Best known results now: complete theory for "locally concave on a non-convex domain" problems (the BMO-type classes above).
- Searches done: citing works of P018 (104, all titles scanned); DOI lookups of the papers above. 2026-12-06.
- Attack assessment: precision=vague; tractability in a 2-day intense effort=low; key difficulty=no fixed problem class; suggested angle=none.

### P024-Q1: operators that almost intertwine two singular unitary operators
- Statement: For unitary U1, U2 with purely singular spectra, describe the bounded Z with ZU1 − U2Z compact (or of rank one); this is a "singular" substitute for wave operators.
- Status: PARTIALLY SOLVED in the literature, since 2026-12-21; see the first line of 2026-12-22 in this block. Solved by this project in the sense of the source (an open-ended question), since 2026-12-29; see the last line of this block. Earlier: UNCLEAR (open-ended research direction).
- Evidence (related, rank-one/Clark-model case):
  - C. Liaw and S. Treil, "Clark model in the general situation", J. Anal. Math. 130 (2016) 287–328, DOI 10.1007/s11854-016-0038-4.
  - Liaw and Treil, "Regularizations of general singular integral operators", Rev. Mat. Iberoam. 29 (2013) 53–74, DOI 10.4171/rmi/712.
  - Liaw and Treil, "Singular integrals, rank one perturbations and Clark model in general situation", in Harmonic analysis, partial differential equations, complex analysis, Banach spaces, and operator theory, Vol. 2 (2017) 85–132, DOI 10.1007/978-3-319-51593-9_4.
  - These describe rank-one perturbations of singular unitaries through two-weight Cauchy transforms, but do not classify almost intertwiners.
- Most recent confirmation of openness: none found.
- Best known results now: the rank-one Clark-model theory above.
- Searches done: OpenAlex "almost intertwine singular unitary operators rank one" (2786), "operators intertwining unitary operators modulo compact singular spectrum scattering" (476); OpenAlex full text "almost intertwines two singular unitary operators" (0); zbMATH "intertwin* singular unitary rank one perturbation" (2). 2026-12-06.
- Attack assessment: precision=vague; tractability in a 2-day intense effort=low; key difficulty=no precise target; suggested angle=none.
- 2026-12-22: status now PARTIALLY SOLVED (since 2026-12-21; the source fixes no target). Literature: rank one is understood (Kapustin 2005, 2010; Poltoratski 2000; Gamal' 2020; two-weight testing theorems); for every finite rank there is the regularization criterion of V. Kapustin, Publ. Inst. Math. (Beograd) 97 (2015), Theorem 1.1. Ours (sheet N013; `targets/almost-intertwiners-rank-r/AUDIT.md`, `targets/singular-almost-intertwiners/AUDIT.md`): if ZU1 − U2Z is compact, Z is a multiple of the overlap of reducing subspaces of two unitary operators whose difference is compact and has the same rank; an exact criterion for the existence of Z with a given commutator of finite rank by means of one analytic matrix function; Kapustin's conjecture on averaged wave operators is false for every rank ≥ 3, also for Z = I. Open: testing conditions for rank ≥ 2.
- 2026-12-22 (08:31 PT): status unchanged (PARTIALLY SOLVED). Ours (sheet N013, Part C; `targets/averaged-wave-operators-2/AUDIT.md`): the two questions on averaged wave operators that Part B had left open are answered. For U = multiplication by z on L²(μ) the averages of the past and of the future are asymptotically equal for every bounded Z if and only if μ(B(x,2r))/μ(B(x,r)) → 1 in μ-measure as r → 0 (commutators of rank ≤ 5 are enough to test this; rank ≤ 3 by a proof that two further readers have checked, without a blind reconstruction); there are singular measures without atoms of both kinds. For every rank ≥ 3 both averaged wave operators can exist and be different. Literature added to the sheet: V. V. Kapustin, St. Petersburg Math. J. 24 (2013), 743–757, Theorem 4.4; J. A. Cima, W. T. Ross, W. R. Wogen, Oper. Matrices 2 (2008), 357–369, Theorem 1.18; D. Sarason, Oper. Matrices 1 (2007), 491–526, Section 12. Open: testing conditions for rank ≥ 2; for which measures the two limits can differ; the question of Bessonov and Kapustin (arXiv:1504.03820, p. 4) on kernels that are symmetric up to a multiplier.
- 2026-12-22 (12:08 PT): credit on sheet N013; status unchanged. C. Liaw, E. Saksman, S. Treil, "Analysis of the singular spectrum for general perturbations", arXiv:2608.22563v1 (23 August 2026, 57 pp., unrefereed), Theorem 8.2 and Remark 8.3: vector mutual singularity of the singular parts of the spectral measures for all trace class perturbations of a self-adjoint operator (before: finite rank). Statement read at the source, proof not checked. It concerns the case X = I and does not touch the open part (conditions that can be tested for commutators of rank ≥ 2).
- 2026-12-29 (21:37 PT): literature status unchanged (PARTIALLY SOLVED; rank one is settled there). **Status in this project: partial → solved, an open-ended question answered in the sense of the source; panel of three readers, 3 to 0 (`catalog/recheck/panel_N013_A.md`, `_B.md`, `_C.md`; the label is a judgment, because the source fixes no target).** New (sheet N013, Part D; `targets/almost-intertwiners-testing/AUDIT.md`: two hostile audits VALID, blind reconstruction with a second proof): for every finite rank r a bounded Z with ZU1 − U2Z = BA* exists if and only if the two r×r matrix spectral measures satisfy a joint Poisson-A₂ condition and the regularized Cauchy transforms between them are uniformly bounded on indicators of arcs times vector polynomials of degree ≤ 1. This is the piece that the three votes of 22 December named as missing. Searches of 29 December 2026 (constructor, two auditors, panel member C): no two-weight theorem for the Hilbert or Cauchy transform with two matrix measures and no testing criterion for commutators of rank ≥ 2 found; dyadic operators: Bickel–Culiuc–Treil–Wick 2019; scalar measures: arXiv:2612.32079, 2612.37913 (unrefereed). Not settled: compact commutators of infinite rank.
- 2026-12-29 (23:59 PT): literature status unchanged. Ours (sheet N013, Part D, (iv) and (v); paper `matrix-two-weight-cauchy`, final after two paper audits): for every finite rank tests on indicators of arcs times constant vectors decide which commutators occur; the best factors grow at least like log r and at most like r^(11/2); for trace class commutators of infinite rank these tests are necessary, but not sufficient. Correction to the line before: sufficient conditions for the Hilbert transform between L² spaces with two different matrix weights were known: R. Kerr, arXiv:0906.4028, Theorem 6.4; D. Cruz-Uribe, J. Isralowitz, K. Moen, Integral Equations Operator Theory 90 (2018), Paper No. 36 (arXiv:1710.03397, Theorem 1.14). No characterization for two matrix measures was found. Not settled: a criterion for compact commutators of infinite rank.

### P024-Q2: the NTV conjecture for the two-weight Hilbert transform (background)
- Statement: H(·σ): L²(σ) → L²(w) is bounded if and only if the Poisson-A_2 condition and the two Sawyer-type testing conditions hold.
- Status: SOLVED.
- Evidence:
  - M. Lacey, E. Sawyer, C.-Y. Shen and I. Uriarte-Tuero, "Two-weight inequality for the Hilbert transform: a real variable characterization, I", Duke Math. J. 163 (2014) 2795–2820, DOI 10.1215/00127094-2826690, arXiv:1201.4319.
  - M. Lacey, "Two-weight inequality for the Hilbert transform: a real variable characterization, II", Duke Math. J. 163 (2014) 2821–2840, DOI 10.1215/00127094-2826799, arXiv:1301.4663.
  - T. Hytönen, "The two-weight inequality for the Hilbert transform with general measures", Proc. Lond. Math. Soc. 117 (2018) 483–526, DOI 10.1112/plms.12136, arXiv:1312.0843 (common point masses allowed).
- Most recent confirmation of openness: not applicable.
- Best known results now: the full characterization for p = 2. For p ≠ 2 the T1 theorem fails (Alexis–Sawyer–Uriarte-Tuero 2025).
- Searches done: citing works of P011 (273) and DOI lookups; see also `catalog/attributed/ntv-two-weight-hilbert-t1.md`. 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a (solved); key difficulty=none left; suggested angle=none.

### P032-Q1: the Iwaniec conjecture ‖B‖_{L^p→L^p} = p* − 1 for the Beurling–Ahlfors transform
- Statement: For 1 < p < ∞, the Beurling–Ahlfors transform has L^p(ℂ) norm exactly p* − 1, where p* = max(p, p').
- Status: SOLVED (preprint), since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (claimed solved by an unrefereed AI-assisted preprint by established authors, arXiv:2609.28311, also supported by a machine-checked formalization).
- Evidence:
  - The claim: A. Agazzi, K. Astala, R. Bañuelos, G. Bruno, G. Cassese, D. Faraco, A. Guerra, M. Hormozi, B. Kirchheim, A. Koski, V. Kovač, J. Kristensen, F. Pasqualotto, I. Prause, E. Saksman, V. Šverák, L. Székelyhidi, R. Tione, A. Volberg and H. Yang, "Sharp Higher Integrability Theory, Part I: The L^p-norm of the Beurling–Ahlfors transform", arXiv:2609.28311 (v2 2026-10-08, unrefereed). Abstract: "We confirm a conjecture posed by T. Iwaniec in 1982".
  - Its structure: Theorem 1 proves quasiconvexity of an explicit Burkholder–Šverák-type integrand on 2×2 matrices. Corollary 2 gives ‖B‖_p = p* − 1 through the known reduction (Baernstein–Montgomery-Smith 1999; compare A. Guerra, arXiv:2608.23388, which proves quasiconvexity on symmetric matrices only).
  - The paper states that its key ideas were machine-generated.
  - My checks: I followed the proof of Theorem 1 by hand and tested numerically its key identity (maximal error 3.3e−6) and the inequality ∫[L(A+Dφ) − L(A)] ≥ 0 on 3000 random trigonometric test fields (minimum −1.1e−16, i.e. zero up to rounding). I found no gap.
  - Formalization: a public Lean 4/Mathlib formalization (code repository last updated 2026-11-24) states Corollary 2 as `beurlingNorm p = ENNReal.ofReal (pStar p - 1)`. The only `sorry`s are in a statement-only challenge file, and it ships an axiom-audit file. I did not rebuild it.
  - Later works treat the result as known: arXiv:2611.23073 (Cantero et al.), "with norm recently found to be ‖B‖_p = p−1 for p>2"; arXiv:2610.31888, "see [AABetal26] for the sharp norm". arXiv:2610.19410 and arXiv:2610.32444 also cite it.
  - No dispute found.
- Most recent confirmation of openness: before the claim, the best bound was about 1.575(p−1) (Bañuelos–Janakiraman 2008).
- Best known results now: claimed ‖B‖_p = p* − 1 (unrefereed).
- Searches done:
  - OpenAlex "Sharp Higher Integrability Theory Beurling-Ahlfors" (239); citing works of 2609.28311 (5) and of P032 (77);
  - zbMATH "Iwaniec conjecture Beurling" (12; no refereed proof among them);
  - WebSearch on the 2026 status (5 results; exact string not retained, see the shared log);
  - sources of 2609.28311, 2608.23388, 2611.23073, 2610.31888, 2610.32444 and 2610.19410 grepped; repository cloned. 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not to be attacked (policy); key difficulty=refereeing a long proof, not solving; suggested angle=none.
- 2026-12-21: **SOLVED (preprint).** Agazzi–Astala–Bañuelos and 17 coauthors, "Sharp Higher Integrability Theory, Part I: The L^p-norm of the Beurling–Ahlfors transform", arXiv:2609.28311v2 (8 Oct 2026; unrefereed; automated assistance disclosed by the authors), Theorem 1 (quasiconvexity of the Burkholder–Šverák integrand on 2×2 matrices) and Corollary 2: ‖B‖_p = p* − 1 for every 1 < p < ∞. Complete proof (two pages) checked line by line, independently, by two readers, no gap (`catalog/recheck/sweep2_A.md`, block N015; `catalog/recheck/second_check_N015_N016.md`); the public formalization was rebuilt in the second check, but the status does not rest on it. No objection found. Nothing of the question stays open.

### P032-Q2: how to use Burkholder's function without subordination
- Statement: Find a way to compose Burkholder's function (or an exact Bellman function) with heat extensions of second-order Riesz transforms, where only ∂_t(R_1²φ) = ∂²_{x1}φ holds rather than subordination, in order to remove the factor 2.
- Status: SOLVED (preprint) as to its aim, since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (methodological).
- Evidence: the aim (sharp norm) is claimed achieved by arXiv:2609.28311 through quasiconvexity, a route that avoids this question. Space-time Brownian motion approaches (Bañuelos–Méndez-Hernández 2003; Bañuelos–Janakiraman 2008) give 1.575(p−1). Guerra (arXiv:2608.23388) gives quasiconvexity on symmetric matrices.
- Most recent confirmation of openness: none (the question is not posed in later work).
- Best known results now: see P032-Q1.
- Searches done: citing works of P032 (77); as for P032-Q1. 2026-12-06.
- Attack assessment: precision=vague; tractability in a 2-day intense effort=low; key difficulty=no fixed target now that the main goal is claimed; suggested angle=none.
- 2026-12-21: **SOLVED (preprint) as to its aim.** Corollary 2 of arXiv:2609.28311v2 (see P032-Q1) composes Burkholder's function b with the pair (Bφ, φ) without subordination and without heat extensions: ∫ b(Bφ, φ) ≤ 0 for p ≥ 2 and every φ ∈ L^p(ℂ); this gives ‖B‖_p = p − 1. Proof checked independently twice (same files as for P032-Q1). Not answered: a composition with heat extensions. Remark of this project (short proof on the sheet N016; one check only): t ↦ ∫ b(Bφ_t, φ_t) is in general not monotone along the heat flow.
- 2026-12-21, 23:22 PT: status unchanged. The remark on the heat flow is now verified (two independent proofs, both audited; `targets/burkholder-heat-flow/AUDIT.md`), in a stronger form: there is one explicit Lipschitz f such that for every p ≠ 2 the integral ∫B_p(De^(tΔ)f) is 0 at t = 0, positive for every t > 0 and tends to 0. So the method of Bruno–Pasqualotto (arXiv:2608.06367, monotonicity along the heat flow) does not apply to Burkholder's function.

### P043-Q1, P077-Q1: real-variable two-weight characterization for Calderón–Zygmund operators (background)
- Statement: Characterize the weights (or measures) for which a CZO T (Riesz transforms, general CZOs, 1 < p < ∞) is bounded L^p(u) → L^p(v) by real-variable conditions; also find a Cotlar–Sadosky-type criterion beyond the Hilbert transform.
- Status: PARTIALLY SOLVED.
- Evidence:
  - Hilbert transform, p = 2: solved (LSSUT 2014; Lacey 2014; Hytönen 2018; see P024-Q2).
  - Vector Riesz transforms with doubling-type measures: M. Lacey and B. Wick, "Two weight inequalities for Riesz transforms: uniformly full dimension weights", arXiv:1312.6163.
  - General smooth CZOs with doubling weights: M. Alexis, E. Sawyer and I. Uriarte-Tuero, "A T1 theorem for general smooth Calderón–Zygmund operators with doubling weights, and optimal cancellation conditions, II", J. Funct. Anal. 285 (2023) 110139, DOI 10.1016/j.jfa.2023.110139 (partial).
  - The energy condition is not necessary for some CZOs: E. Sawyer, C.-Y. Shen and I. Uriarte-Tuero, "Energy counterexamples in two weight Calderón–Zygmund theory", Int. Math. Res. Not. IMRN 2021, 16273–, DOI 10.1093/imrn/rnz269.
  - p ≠ 2, Hilbert: the scalar T1 theorem fails (Alexis–Sawyer–Uriarte-Tuero, J. Anal. Math. 156 (2025) 27–33).
  - p ≠ 2, doubling: M. Alexis, E. Sawyer and I. Uriarte-Tuero, "The scalar T1 theorem for pairs of doubling measures fails for Riesz transforms when p not 2", J. Lond. Math. Soc. 113 (2026), DOI 10.1112/jlms.70385, arXiv:2308.15739. They also prove a quadratic T1 theorem for vector Riesz transforms and doubling measures, improving E. Sawyer and B. Wick, J. Geom. Anal. 35 (2025), 44.
  - No Cotlar–Sadosky analogue for other CZOs was found.
- Most recent confirmation of openness: Alexis–Sawyer–Uriarte-Tuero, J. Lond. Math. Soc. 113 (2026): "In the case that σ and ω are doubling measures, this result was extended to vector Riesz transforms in [LaWi], and partial progress towards a T1 theorem for Calderón-Zygmund operators was made in [SaShUr7, AlSaUr]."
- Best known results now: complete for H with p = 2. Doubling measures: vector Riesz transforms (p = 2), quadratic T1 (p ≠ 2), partial results for general CZOs. For p ≠ 2 the scalar testing characterization fails.
- Searches done: OpenAlex "two weight inequality Riesz transforms characterization general measures open problem" (2195), "Two weight inequalities for Riesz transforms: uniformly full dimension weights" (3739), "energy conditions are not necessary Riesz transform two weight" (3262), "T1 theorem for the Riesz transforms fails p not 2 Alexis Sawyer Uriarte-Tuero" (4), "Sawyer Wick quadratic T1 doubling measures two weight" (8), "Energy counterexamples in two weight Calderón-Zygmund theory" (225); citing works of P077 (36); source of 2308.15739 grepped. 2026-12-06.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=low; key difficulty=famous problem (Riesz transforms with general measures); suggested angle=none for a short effort.
- 2026-12-22: status word unchanged (PARTIALLY SOLVED). **New: the vector of Riesz transforms, p = 2, arbitrary measures (preprint).** J. Li, C.-Y. Shen, A. Volberg, B. D. Wick, *Two-weight T1 theorem for the Riesz transform*, arXiv:2612.32079v1 (19 December 2026, unrefereed; automated assistance disclosed by the authors), Theorem 1.1: the two tests on indicators of cubes characterize boundedness. Complete proof read by two readers, no gap (`catalog/recheck/sweep2_A.md`, `catalog/recheck/second_check_N017.md`). *Correction to the evidence above:* the T1 theorem for smooth CZOs and doubling weights of J. Funct. Anal. 285 (2023) 110139 was weakened by a corrigendum, J. Funct. Anal. 287 (2024), 110531 (arXiv:2111.06277v5). *This project (partial, p = 2; conditional on Theorem 3.1 of the preprint):* A₂ and tests characterize boundedness for all smooth kernels with |k(x,y)| ≥ c|x−y|^(−n) (tests on polynomials; for n = 1 on intervals), and for doubling measures and Stein elliptic kernels (tests on cubes). Unconditional: A₂ is not necessary if a homogeneous kernel vanishes in some direction; tests alone do not suffice for general smooth kernels. `targets/two-weight-t1-corollaries/AUDIT.md`. Open: p ≠ 2, degenerate kernels with arbitrary measures, tests on indicators for elliptic kernels other than the Riesz vector in ℝⁿ, n ≥ 2, a Cotlar–Sadosky criterion.
- 2026-12-22 (second addition): status word unchanged (PARTIALLY SOLVED). For the Hilbert transform the two local tests alone characterize boundedness: Sawyer and Wick, reported in E. T. Sawyer, arXiv:2302.13920v14 (6 December 2026), Lemma 3 and Corollary 4 (automated assistance disclosed by the author). Own result (partial): for every non-degenerate kernel on the line the one-tailed A₂ conditions follow from the two local tests on intervals; with Theorem 3.1 of arXiv:2612.32079 the two tests alone characterize the two-weight inequality (`targets/two-weight-t1-corollaries/AUDIT.md`).
- 2026-12-22 (third addition, 11:47 PT): status word unchanged (PARTIALLY SOLVED). *Own result (partial, unconditional, all 1 < p < ∞, all n):* for every kernel with |k(x,y)| ≈ |x−y|^(−n) and a scale invariant modulus of continuity, and all measures, the one-tailed A_p conditions follow from the two local tests on indicators of cubes; for homogeneous kernels with continuous Ω this holds if and only if Ω has no zero; for doubling measures and Stein elliptic kernels each of the two local tests implies the A_p condition. *Conditional on Theorem 3.1 of the unrefereed preprint arXiv:2612.32079v1, p = 2:* for doubling measures and smooth Stein elliptic kernels, for example one Riesz transform, the two local tests alone characterize boundedness (`targets/two-weight-tests-2/AUDIT.md`). *Literature:* the Bergman projection of the unit disc (a degenerate kernel), p = 2, all pairs of finite measures: W. Cao, S. Li, M. Zhou, *The two-weight inequality for the Bergman projection*, arXiv:2612.29007v1 (17 December 2026, unrefereed; proofs not checked here), Theorem 1.1 (global tests on narrow Carleson boxes) and Theorem 1.3 (local tests and a condition on the product of the Berezin transforms). Open: a characterization for p ≠ 2; tests on indicators for non-degenerate kernels other than the Riesz vector in ℝⁿ, n ≥ 2, arbitrary measures; degenerate kernels with arbitrary measures; a Cotlar–Sadosky criterion.
- 2026-12-28 (13:00 PT): status word unchanged (PARTIALLY SOLVED). **New: all 1 < p < ∞ for the Hilbert transform and the vector of Riesz transforms, arbitrary measures (preprint).** J. Li, E. T. Sawyer, C.-Y. Shen, B. D. Wick, *Quadratic testing for the Hilbert transform and the Riesz transforms*, arXiv:2612.37913v1 (22 December 2026, unrefereed), Theorem 1.1: the truncations are uniformly bounded from L^p(σ) to L^p(ω) if and only if the two local quadratic tests on cubes hold; for n = 1 this proves Conjecture 4.2 of Hytönen and Vuorinen (arXiv:1608.07199v2). Introduction and statements read, proofs not checked. Open for p ≠ 2: other operators and general measures. In the evidence above, the paper J. Anal. Math. 156 (2025) 27–33 and the paper J. Lond. Math. Soc. 113 (2026) also have J. L. Luna-Garcia as an author.
- 2026-12-29 (15:27 PT): status unchanged (PARTIALLY SOLVED). Credit (sheet N017): an analogue of the Cotlar–Sadosky criterion exists for the double Hilbert transform H_xH_y on the torus. M. Cotlar, C. Sadosky, J. Math. Anal. Appl. 150 (1990), 439–480 (abstract read): pairs of weights; C. Sadosky, in: Holomorphic Spaces, MSRI Publ. 33 (1998), Theorem 3.5 (read): one weight. This is a product operator, not a Calderón–Zygmund operator on ℝ²; for Calderón–Zygmund operators other than the Hilbert transform nothing was found.
- 2026-12-30 (02:04 PT; result of 29 December): status word unchanged (PARTIALLY SOLVED). *Own result, p = 2, now unconditional* (`targets/two-weight-general-kernels/AUDIT.md`; hostile audit and blind reconstruction passed): the bound for all smooth Calderón–Zygmund kernels by the one-tailed A₂ conditions and tests on polynomials times indicators of cubes (Theorem 3.1 of the unrefereed preprint arXiv:2612.32079v1) has a new complete proof for all pairs of locally finite measures, common point masses included (it does not rely on results of the preprint but takes several ideas from it). So the three characterizations recorded on 2026-12-22 no longer depend on a preprint: non-degenerate kernels in ℝⁿ by tests on polynomials; non-degenerate kernels on the line by tests on intervals; doubling measures and Stein elliptic kernels by tests on cubes. Open: p ≠ 2 for other operators than the Hilbert and the vector Riesz transform; tests on indicators for n ≥ 2 and arbitrary measures; degenerate kernels; the Cotlar–Sadosky analogue.
- 2026-12-30 (02:04 PT): status word unchanged (PARTIALLY SOLVED). *Own result on the line for all 1 < p < ∞* (`targets/two-weight-general-kernels-lp/AUDIT.md`; hostile audit passed, blind reconstruction of the main theorem passed; both given the case p = 2, which has passed a hostile audit and a blind reconstruction too): for every smooth Calderón–Zygmund kernel with |k(x,y)| ≥ c/|x−y| and all pairs of locally finite measures, the two local quadratic tests on indicators of intervals characterize boundedness from L^p(σ) to L^p(w). For all smooth kernels, degenerate or not, the norm is bounded by the quadratic tests and the two quadratic Muckenhoupt–Poisson conditions (hostile audit and both paper audits; not given to the blind reader). For the Hilbert transform this is contained in the unrefereed preprint of Li, Sawyer, Shen and Wick (arXiv:2612.37913, Theorem 1.1), whose method is used; Corollary 5.5 there treats p = 2 and real smooth kernels on the line, with A₂ conditions as a hypothesis. Open: n ≥ 2 and p ≠ 2 for operators other than the vector of Riesz transforms; p = 2, n ≥ 2, arbitrary measures: tests on indicators; degenerate kernels and arbitrary measures; the Cotlar–Sadosky analogue.
- 2026-12-30, 10:42 PT: status word unchanged (PARTIALLY SOLVED in the literature). *Own result, all n and all 1 < p < ∞* (`targets/two-weight-all-exponents/AUDIT.md`; paper `two-weight-indicator-tests`): for every smooth kernel with |k(x,y)| ≥ c|x−y|^(−n) and all pairs of locally finite measures boundedness from L^p(σ) to L^p(w) is characterized by the quadratic tests on indicators of cubes, integrated over ℝⁿ, for p = 2 by the two usual tests. For every kernel with n+1 derivatives and p = 2 the one-tailed A₂ conditions and the two tests on indicators imply boundedness; this is the sufficiency in Conjecture 1.17 of Lacey, Sawyer and Uriarte-Tuero (arXiv:0807.0246v8) for these kernels, if the classical A₂ condition is replaced by the one-tailed conditions and the local tests by global ones. *One Riesz transform, p = 2, all measures:* characterized by tests on polynomials of degree at most n+2 times indicators; for n ≥ 2 tests on indicators do not suffice. *One doubling measure* (paper `two-weight-doubling-cotlar-sadosky`): if one of the measures is doubling and the other one is arbitrary, then the quadratic tests on indicators characterize boundedness for all n and p and every kernel Ω(x/|x|)|x|^(−n) with a smooth Ω ≢ 0. *Cotlar–Sadosky, p = 2:* for one multiplier operator with a smooth symbol and for the vector of Riesz transforms, n ≥ 2, and for individual Haar multipliers a condition of the same form as that of Cotlar and Sadosky holds only for trivial pairs of weights, so it is not a criterion; for the system of all R_jR_k in ℝ³ it is sufficient, not necessary. Before, for n ≥ 2 and arbitrary measures: the vector of Riesz transforms (arXiv:2612.32079, arXiv:2612.37913, unrefereed); general kernels only by tests on polynomials. Open, for two measures that are both not doubling: one Riesz transform for p ≠ 2, kernels with other zeros; local tests for n ≥ 2; kernels with few derivatives; a Cotlar–Sadosky criterion of a different form. *(Corrected at 11:37 PT, after the paper audits: the symbol must not be constant, and the Haar multipliers are those with coefficients ±1 whose signs change infinitely often at almost every point. The second paper is final.)*
- 2026-12-30, 12:12 PT: status word unchanged (PARTIALLY SOLVED in the literature). *Own results, two arbitrary measures* (`targets/two-weight-all-exponents/AUDIT.md`, texts B4, B5, CS2; hostile audit and blind reconstructions passed; papers `two-weight-polynomial-tests`, `two-weight-no-finite-certificate`). (1) For one Riesz transform and every p ≠ 2 the quadratic tests on polynomials of a fixed degree times indicators of cubes do not characterize boundedness, whatever the degree is; for p = 2 they do. For homogeneous kernels the zeros decide: tests on polynomials fail for all p if there is a zero of infinite order with a regular behaviour; for real-analytic kernels and irrational p they suffice only if there are no zeros. (2) The condition of Cotlar and Sadosky: for no operator on ℝⁿ, n ≥ 2, with a smooth homogeneous symbol that is not constant is a condition of this form a criterion, even if a finite number of other multiplier operators (with bounded homogeneous symbols that are smooth on an open dense set) is admitted in the quadratic form; it fails for the A₂ weights |x|^(−a), n−2 < a < n, a > 0. Open: a criterion for one Riesz transform and p ≠ 2 with other test functions; criteria without tests of a different form.
- 2026-12-30, 15:50 PT: status word unchanged (PARTIALLY SOLVED in the literature). *Own result, local tests* (`targets/two-weight-all-exponents/AUDIT.md`, texts B7, B8, B11; hostile audits and blind reconstructions passed; sheet N017, Theorem 10): for every smooth kernel with |k(x,y)| ≥ c|x−y|^(−n), all n and all 1 < p < ∞, and all pairs of locally finite measures, common point masses included, boundedness from L^p(σ) to L^p(w) is characterized by the local quadratic tests on indicators of cubes: the output of T𝟏_Q is measured only on Q, and no A_p condition is assumed. For p = 2 these are the two usual local tests, one cube at a time. For the Hilbert transform and the vector of the Riesz transforms this was known (for the vector of the Riesz transforms, and for p ≠ 2, by unrefereed preprints); it is new, as far as we can tell, for the other kernels in ℝⁿ, n ≥ 2, for example the Beurling–Ahlfors transform. For every smooth kernel the quadratic A_p condition and the local quadratic tests are sufficient. This settles the item "local tests for n ≥ 2" in the list of open points of the line of 10:42 PT for kernels without zeros. Open for local tests: kernels with zeros; for kernels without zeros explicit constants, kernels with few derivatives, and for p ≠ 2 the question whether one truncation in all terms of the test is enough.
- 2026-12-30, 17:57 PT: status word unchanged (PARTIALLY SOLVED in the literature). *Own result, kernels of constant sign with zeros, all 1 < p < ∞* (`targets/two-weight-all-exponents/AUDIT.md`, texts B12, B13, B14; hostile audit and blind reconstructions passed; sheet N017, Theorems 11 and 12): let Ω ≥ 0 be continuous on the sphere, n ≥ 2, and let Ω near each of its zeros be comparable with a finite sum of powers |L_jθ|^(m_j), L_j linear, m_j > 0 real; nothing is assumed at the opposite point. Then for all pairs of locally finite measures the operator with the kernel Ω(z/|z|)|z|^(−n), z = x−y, is bounded from L^p(σ) to L^p(w) if and only if it satisfies the tests on 𝟏_Q and |L_j(y−c)|^(m_j(p′−1))𝟏_Q and its adjoint those on 𝟏_Q and |L_j(x−c)|^(m_j(p−1))𝟏_Q, one cube at a time, also for p ≠ 2. For the kernel |x_i−y_i||x−y|^(−n−1) local tests are enough. For kernels without zeros, and for one measure on one hyperplane (the Poisson integral), such theorems are due to Sawyer (1988). These operators are positive; so for one Riesz transform and p ≠ 2 the difficulty is the change of sign and not the zeros. Consequence: R_i is characterized for every p, if the sign of x_i−y_i changes only finitely often on the two measures, for example if one of them lives on finitely many hyperplanes {x_i = ξ_j}. **What is open** for homogeneous kernels Ω(z/|z|)|z|^(−n) with zeros and two measures that are both not doubling: (1) p ≠ 2 and Ω changes its sign: already one Riesz transform and arbitrary pairs of measures; (2) p = 2, Ω changes its sign, and its zeros do not come from a polynomial factor, for example a zero of finite order at θ and none at −θ (n = 2, Ω(cos t, sin t) = 1+2 cos t); (3) zeros of infinite order, for every p, also if Ω ≥ 0 (if such a zero is regular, tests on polynomials do not suffice); (4) Ω ≥ 0 with a zero of finite order that is not comparable with a finite sum of powers of linear functions. Also open: the smallest set of test functions for one Riesz transform and p = 2; local tests for kernels with zeros that change their sign; kernels with few derivatives; criteria that are not formulated with tests.
- 2026-12-30, 18:12 PT: status word unchanged (PARTIALLY SOLVED in the literature). *Own negative result, one Riesz transform, p ≠ 2* (`targets/two-weight-all-exponents/AUDIT.md`, text B10; hostile audit VALID, blind reconstruction at level 2; sheet N017, Theorem 9(v)): the quadratic tests on 𝟏_Q and |x_i−c|^(p′−2)(x_i−c)𝟏_Q for R_i and on 𝟏_Q and |x_i−c|^(p−2)(x_i−c)𝟏_Q for the adjoint, which are necessary, do not imply boundedness from L^p(σ) to L^p(w), for any p ≠ 2 and any n ≥ 2. On the side with exponent r < 2 the functions (x_i−c)𝟏_Q cannot be replaced by other powers, on the side with r > 2 the functions |x_i−c|^(r′−2)(x_i−c)𝟏_Q cannot. The measures in the examples do not satisfy the A_p condition. Open: whether the three kinds of functions together suffice.
- 2026-12-30, 20:10 PT: status word unchanged (PARTIALLY SOLVED in the literature). *Own result, one Riesz transform, p = 2, all pairs of locally finite measures* (`targets/two-weight-all-exponents/AUDIT.md`, texts B3, B9; hostile audits and blind reconstruction passed; paper `one-riesz-transform-two-functions`; sheet N017, Theorem 6(iv)): the smooth truncations of R_i are bounded from L²(σ) to L²(w), uniformly in the truncation, if and only if they and their adjoints satisfy the local tests on the two functions 𝟏_Q and (x_i−c)𝟏_Q for every cube Q, c the mean of x_i on Q; the output is measured only on Q. No A₂ condition is assumed. For n ≥ 2 the functions 𝟏_Q alone do not suffice. This replaces the tests on polynomials of degree at most n+2, and it settles the item "the smallest set of test functions for one Riesz transform and p = 2" in the line of 17:57 PT. The four open cases (1) to (4) in that line do not change; in particular one Riesz transform for p ≠ 2 and arbitrary pairs of measures stays open. Also open: Riesz transforms of higher order, p = 2, with tests of the smallest degree and with local tests.

### P077-Q2: can one bump only one weight?
- Statement: Is there a Young function Φ (for example with ∫^∞ dt/Φ < ∞) such that sup_I ⟨w⟩_I ‖v‖_{L^Φ(I)} < ∞ implies that M_{v^{1/2}} T M_{w^{1/2}} is bounded on L² for every CZO T?
- Status: SOLVED (negative answer), since 2026-12-22; it was in print before the question. D. Cruz-Uribe, C. Pérez, Math. Res. Lett. 6 (1999), 417–427, Section 4, example due to Muckenhoupt: with M_* = M_{L log L} and u(x) = 1/(x log x log log x) on [e^e, ∞), the Hilbert transform is unbounded from L²(M_*u) to L²(u); by duality this is the question with w = u, v = 1/M_*u, for every Φ. Found by `catalog/recheck/forward_audit_13.md`, read and confirmed a second time. Earlier: STILL OPEN. The example below is ours (elementary, simpler; targets/mini-observations).
- Evidence (my own example; check it):
  - Take w = 1_[0,1] and v = 1 + |x| on ℝ.
    - If I meets [0,1] and |I| ≤ 1, then I ⊂ [−1,2], so ⟨w⟩_I ‖v‖_{L^∞(I)} ≤ 3.
    - If |I| > 1, then ⟨w⟩_I ≤ 1/|I| and sup_I v ≤ |I| + 2, so the product is ≤ 3.
    - Hence the condition holds with constant 3 for every Φ, since ‖v‖_{L^Φ(I)} ≤ ‖v‖_{L^∞(I)} for normalized Φ.
    - For f = 1_[0,1], H(w^{1/2} f)(x) = π^{-1} log|x/(x−1)| ~ 1/(πx) as |x| → ∞, so ∫ v |H(w^{1/2} f)|² = ∞.
  - Localized version, ruling out tails as the only cause: w = 1_[0,δ] and v = (|x| + δ)/δ on [−1,1] (0 elsewhere). The condition stays ≤ 3, while ‖M_{v^{1/2}} H M_{w^{1/2}}‖² ≳ log(1/δ). Gluing far-apart copies with δ_k → 0 (gaps growing fast enough, e.g. ≫ δ_k^{-2}) gives a single pair with locally integrable weights.
  - Weak type L² → L^{2,∞} does hold under this condition (P087, Theorem 3.2). In the first example, λ² v{|H(w^{1/2}f)| > λ} stays bounded.
- Most recent confirmation of openness: none found. No paper states the question as open after 2013; the field moved to the separated (two one-sided conditions) version (P087-Q1).
- Best known results now: a single one-sided bump gives weak type but not strong type, even for the Hilbert transform and with the L^∞ bump.
- Searches done: citing works of P077 (36) and of P087 (7), all titles scanned; OpenAlex "separated bump conjecture" (11559); zbMATH "separated bump*" (56); WebSearch "site:mathoverflow.net two weight Hilbert transform bump condition one weight" (5, none relevant). 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a (answered); key difficulty=none; suggested angle=none.

### P077-Q3: how can one bump general (non-absolutely-continuous) measures?
- Statement: For arbitrary Radon measures μ, ν, find a "bump"-type strengthening of the two-weight A_2 condition that guarantees L²(μ) → L²(ν) boundedness of all CZOs T_μ.
- Status: PARTIALLY SOLVED in the literature (bumps for arbitrary measures, sparse operators), since 2026-12-21; solved by this project in the sense of the source (an open-ended question), since 2026-12-29; see the last line of this block. Earlier: UNCLEAR (vague).
- Evidence: no paper proposes Orlicz- or entropy-type bumps for singular measures. Entropy bumps (Treil–Volberg, Adv. Math. 301 (2016) 499–548) still use densities. For general measures the available sufficient conditions are of other kinds:
  - pivotal conditions: F. Nazarov, S. Treil and A. Volberg, "Two weight estimate for the Hilbert transform and corona decomposition for non-doubling measures", arXiv:1003.1596;
  - energy and testing conditions (LSSUT 2014; Hytönen 2018).
- Most recent confirmation of openness: none found.
- Best known results now: pivotal/energy-type sufficient conditions for H; no bump theory for singular measures.
- Searches done: OpenAlex "bump conditions general measures two weight singular integral non absolutely continuous" (1287, top 25 scanned), "two weight inequality Riesz transforms characterization general measures open problem" (2195, top 25 scanned); citing works of P077 (36). 2026-12-06.
- Attack assessment: precision=vague; tractability in a 2-day intense effort=low; key difficulty=no notion of "bump" for singular measures is fixed; suggested angle=none.
- 2026-12-21: UNCLEAR → **PARTIALLY SOLVED in the literature; solved by this project in the form of the precise restatement** (sheet N019, `targets/bumps-for-measures/AUDIT.md`; hostile audit and blind reconstruction VALID). The sentence above that no paper proposes bumps for singular measures was wrong: bumps that are functions of the averages σ(Q)/|Q| are in R. Rahm, S. Spencer, Israel J. Math. 223 (2018), Theorem 1.2 (weights, sparse operators), A. K. Lerner, Proc. AMS 150 (2022), Theorem 4.1 (weights, all Calderón–Zygmund operators), and R. Rahm, Analysis Math. 49 (2023), Theorem 1.3 ("general measures", sparse operators, p < q). New statements of this project, a short combination of published results: for arbitrary measures, sup_Q⟨μ⟩_Q⟨ν⟩_Q(1+|log⟨μ⟩_Q|+|log⟨ν⟩_Q|)^{1+ε} < ∞ for one ε > 0 implies T_μ: L²(μ) → L²(ν) for all Calderón–Zygmund operators (false for ε = 0), and a second condition also contains the Orlicz bumps of the source. The source fixes no notion of bump, so "solved" refers to the restatement.
- 2026-12-22, 16:00 PT: the label of this project's result is now **partial** (status panel, 3 of 3 votes; no theorem changed). The source asks an open-ended question and fixes no notion of bump; the restatement was ours and is not demanding. Missing: a bump, computed from one measure on one cube, whose condition is sufficient and also necessary for all Calderón–Zygmund operators, or a proof that there is none. Literature status unchanged.
- 2026-12-28 (13:00 PT): status unchanged. Tests that characterize the Hilbert transform and the vector of Riesz transforms for general measures are now claimed also for p ≠ 2 (quadratic tests; arXiv:2612.37913, 22 December 2026, unrefereed). They are not bump conditions.
- 2026-12-29, 12:15 PT: the label of this project's result is now **solved** (status panel of 29 December, 3 of 3 votes: `catalog/recheck/panel_10.md` to `panel_12.md`). New theorems (`targets/bumps-no-exact/AUDIT.md`; hostile audit and blind reconstruction VALID): no condition with one-cube bumps, and no family of such conditions, is necessary and sufficient for the boundedness of all T_μ, already for weights; every sufficient condition forces ⟨μ⟩_Q⟨ν⟩_Q → 0 at almost every point of the singular parts; a sufficient bump with the invariances of the Orlicz norms, bounded by the supremum on bounded densities, is infinite for point masses. This answers the question that the note of 22 December calls missing. The question is open-ended; the status rests on these results and not on the restatement. Literature status unchanged.

### P087-Q1: the one-sided (separated) bump conjecture
- Statement: If Φ is a Young function with ∫^∞ dt/Φ(t) < ∞, and for all cubes ‖u‖_{L^Φ(Q)}⟨v⟩_Q ≤ C and ⟨u⟩_Q‖v‖_{L^Φ(Q)} ≤ C, is every CZO bounded in the sense ‖T(fu)‖_{L²(v)} ≤ C‖f‖_{L²(u)}?
- Status: SOLVED (preprint), since 2026-12-22 (M. Pavlov, preprint of 20 December 2026, Theorem 1.1; proof checked independently twice by this project); see the last lines of this block. Earlier: UNCLEAR (claimed solved by an unrefereed AI-assisted preprint: Y. Zhou, "The Separated Orlicz Bump Theorem in L²", arXiv:2610.35949, v1 2026-10-24, v2 2026-11-08).
- Evidence:
  - The claim:
    - Theorem 2.5: for positive operators given by Carleson sequences on a filtered probability space (including all sparse operators), with doubling Young functions Φ_1, Φ_2 satisfying ∫^∞ dt/Φ_i < ∞ and Φ_i(t)/(t log t) eventually increasing, the two separated conditions imply the L² two-weight bound.
    - Remark 7.2 transfers this to all CZOs (indeed to the maximal truncations) via Lerner's sparse domination in Banach function spaces (A. Lerner, J. Anal. Math. 121 (2013) 141–161).
    - §8 outlines removal of the doubling and monotonicity assumptions and extension to other exponents.
    - The core is a separated entropy bump theorem with the first power of the entropy penalty, removing the square in Treil–Volberg's condition.
    - The paper carries an AI-use disclosure.
  - My check: I read §§3–7 line by line (Carleson embedding, conditional testing lemma, principal sequences, weak-type lemma, good-λ estimate on blocks where the penalty doubles) and checked the key inequalities of the §8 outline; I found no gap.
  - Later citation: Cen, arXiv:2611.22097 (Nov 2026) cites it as a theorem.
  - Before the claim:
    - log bumps: D. Cruz-Uribe, A. Reznikov and A. Volberg, Adv. Math. 255 (2014) 706–729, DOI 10.1016/j.aim.2014.01.016;
    - loglog bumps under ε-conditions: P087 itself;
    - separated bumps with an extra penalty: M. Lacey, Hokkaido Math. J. 45 (2016) 223–242, DOI 10.14492/hokmj/1470139402;
    - separated entropy bumps with the square α²: S. Treil and A. Volberg, Adv. Math. 301 (2016) 499–548, DOI 10.1016/j.aim.2016.06.021;
    - M. Lacey and S. Spencer, Concr. Oper. 2 (2015), DOI 10.1515/conop-2015-0003; R. Rahm and S. Spencer, Israel J. Math. 223 (2018), no. 1, 197–204, DOI 10.1007/s11856-017-1613-9;
    - A. Lerner, "On separated bump conditions for Calderón–Zygmund operators", Proc. Amer. Math. Soc. 150 (2022) 1197–1208, DOI 10.1090/proc/15712, arXiv:2008.05866, improved bounds.
- Most recent confirmation of openness: Lerner, Proc. Amer. Math. Soc. 150 (2022): "This conjecture is still open. In the particular case when A(t) = t^p/log^{1+ε}(e+t) it was confirmed in [2, 5, 6]; in general, (5.1) and (5.2) represent the currently best known bounds towards this conjecture." No refereed paper after 2022 changes this.
- Best known results now: refereed results are log bumps and iterated log bumps under extra conditions, Lerner's 2022 bounds, and Treil–Volberg's entropy bumps with α². The full conjecture is claimed (unrefereed).
- Searches done:
  - OpenAlex "separated bump conjecture" (11559, top 25 scanned); citing works of P087 (7), of P077 (36) and of arXiv:2610.35949 (1);
  - zbMATH "separated bump*" (56), "one-sided bump Bellman" (3);
  - WebSearch "separated bump conjecture Calderón-Zygmund operators proof 2026" (5);
  - sources of 2610.35949, 2611.22097 and 1112.0676 read. 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not to be attacked (policy); key difficulty=refereeing the claim, not solving; suggested angle=none.
- 2026-12-22: UNCLEAR → **PARTIALLY SOLVED in the literature (preprint); the full conjecture is proved in a second preprint (one check so far) and, independently, by this project** (sheet N020, `targets/separated-bumps/AUDIT.md`; hostile audit and blind reconstruction VALID). Y. Zhou, arXiv:2610.35949v2 (8 Nov 2026; unrefereed; automated assistance disclosed by the author), Theorem 2.5 and Remark 7.2: p = 2, doubling Φ with ∫^∞ dt/Φ < ∞ and Φ(t)/(t log t) increasing for large t; complete proof read line by line by two readers, no gap (`catalog/recheck/sweep2_A.md`, block N020; `targets/separated-bumps/audit_hostile_A.md`, Section 5). For all Φ and all 1 < p < ∞ the preprint states and outlines the result (Section 8). **Correction (22 December, 01:00 PT): the first complete proof is not this project's.** M. Pavlov, *Entropy Packing and the Separated Orlicz Bump Conjecture*, Zenodo, version 1.0 (public since 20 December 2026, unrefereed, DOI 10.5281/zenodo.25449018), Theorem 1.1, proves the conjecture for all Young functions and all 1 < p < ∞, also in the general form of Cruz-Uribe–Reznikov–Volberg, Conjecture 1. First check: complete proof read line by line, no gap (`catalog/recheck/deep_check_N020_N021_A.md`); after a second independent check the status becomes SOLVED (preprint). This project has an independent, shorter proof (21 December) and the weak type (p,p) bound from one of the two conditions. Corrections to this block: the separated entropy theorem of Treil and Volberg is Theorem 2.6 of arXiv:1408.0385; a strengthening proposed by K. Li, Collect. Math. 68 (2017), Conjecture 5.1, is false (Y. Wu, arXiv:2612.24322, 15 Dec 2026, unrefereed).
- 2026-12-22, later: → **SOLVED (preprint).** The second independent reading of M. Pavlov's complete proof found no gap (`catalog/recheck/deep_check_N020_N021_B.md`; it also proves that ∫^∞ dt/Φ < ∞ gives his hypothesis for A(s) = B(s) = Φ(s²), without doubling). The sentences "one check so far" and "after a second independent check" in the line above are superseded.
- 2026-12-22 (03:40 PT; status unchanged, SOLVED (preprint)): the related Conjectures 1 and 2 of Cruz-Uribe–Reznikov–Volberg (Adv. Math. 255 (2014); weak type inequality from one condition) hold for all Young functions. Conjecture 1 is Pavlov's Theorem 1.1; Conjecture 2 is not stated by him, but it follows from his Theorem 1.2 and Theorem 1.8 of Lacey–Sawyer–Uriarte-Tuero (arXiv:0911.3437); own proofs, also for arbitrary nondecreasing Φ, on the sheet N020. Lerner's conjecture (6.4) of 2022 on bumps that depend only on the averages is proved there as well (hostile audit and blind reconstruction VALID); it is the case of order zero of Conjecture 2.1 of R. Rahm, Anal. Math. 49 (2023). Separated entropy bumps with a constant penalty on a bounded range, all p: X. Cen, arXiv:2611.22097v1 (unrefereed), Lemma 2.3.

### P087-Q2: can the ε-integrability restriction in Theorem 3.1 be removed?
- Statement: Does the conclusion of P087 Theorem 3.1 hold without the condition ∫^∞ ε(t)/t dt < ∞, i.e. for every Φ with ∫^∞ dt/Φ < ∞ (regular bumps), or is the condition needed?
- Status: SOLVED (preprint), since 2026-12-22 (M. Pavlov, preprint of 20 December 2026, Theorem 1.1; proof checked independently twice by this project); see the last lines of this block. Earlier: UNCLEAR (claimed resolved: the conclusion holds without the restriction, by arXiv:2610.35949 as in P087-Q1; same policy).
- Evidence: see P087-Q1. The claimed proof uses principal sequences and a good-λ argument, not P087's Bellman function. It therefore says nothing about whether P087's own construction can avoid the restriction (that is P087-Q3).
- Most recent confirmation of openness: as for P087-Q1 (Lerner 2022).
- Best known results now: as for P087-Q1.
- Searches done: as for P087-Q1. 2026-12-06.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=not to be attacked (policy); key difficulty=as for P087-Q1; suggested angle=none.
- 2026-12-22: UNCLEAR → **PARTIALLY SOLVED in the literature (preprint, as for P087-Q1): the restriction can be removed. For the strong type bound the first complete proof is that of M. Pavlov (20 December 2026, see P087-Q1; one check done, second pending); this project has an independent proof and the weak type statement** (sheet N021, `targets/separated-bumps/AUDIT.md`). The conclusions of Theorems 3.1 and 3.2 of P087 hold for every convex increasing Φ with ∫^∞ dt/Φ < ∞; Φ_0, ε and the regularity of Φ are not needed. The condition did exclude cases: for Φ(t) = t log t (log log t)^{1+σ} the hypotheses of Theorem 3.1 can be satisfied only for σ > 1. Nothing in the question remains open.
- 2026-12-22, later: → **SOLVED (preprint)**, by M. Pavlov's Theorem 1.1 with p = 2; second independent reading without a gap (`catalog/recheck/deep_check_N020_N021_B.md`). "One check done, second pending" in the line above is superseded.

### P087-Q3: does the Bellman function B with properties (27) exist?
- Statement: Fix δ, δ1 > 0 small, P > 1 and c > 0. Is there a locally concave B(u,v,L,A) on Ω̂ = {0 ≤ A ≤ 1; u,v,L ≥ 0; uv ≤ δ; L ≤ P√(uv)} with 0 ≤ B ≤ u, B'_A ≥ 0, B'_A ≥ c·uL where uv ≤ L ≤ P√(uv), and uv·B'_L ≥ −δ1·uL?
- Status: STILL OPEN.
- Evidence: no paper addresses (27) (7 citing works of P087 scanned; none treats this Bellman function). P087's Theorem 9.1 proves non-existence under the extra assumption (31), that B_0 = sup_L B is concave; the only obstacle named is the non-convexity of Ω̂ (Remark 6). arXiv:2610.35949 does not use Bellman functions, so it does not decide the question. If its claim is right, the conjecture itself is no obstruction to existence, and the "reversibility" heuristic of P087 against the conjecture loses its force. Non-existence would then show only that this Bellman route fails.
- Most recent confirmation of openness: P087 (arXiv:1306.2653 v4), Remark 5: "However, we are inconclusive whether B as in (hypoB) exists. We ``almost" prove below that it does not exist." No later mention found.
- Best known results now: non-existence under (31) (P087, Theorem 9.1 and Lemma 9.3).
- Searches done: citing works of P087 (7, all titles scanned); zbMATH "one-sided bump Bellman" (3: P087, Lacey 2016, Treil–Volberg 2016); local TeX source of P087 read. 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=passing from local concavity on the non-convex Ω̂ to the concavity of B_0 = sup_L B, which Lemma 9.3 needs; suggested angle=run Lemma 9.3's dyadic Carleson-sequence argument directly on B along admissible splittings, choosing L as a concave function of (u,v) along the extremal process, so that (31) is never needed.
