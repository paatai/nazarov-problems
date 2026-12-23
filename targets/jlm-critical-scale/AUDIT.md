Curated by Paata Ivanisvili

# AUDIT — target `jlm-critical-scale` (problem N076, the case α = 1; follow-up of `jlm-constants` and `jlm-constants-2`; 21–22 December 2026, PT)

**Question.** Nazarov and Sodin (ICM 2010, Section 1.4.3): "to show that for α ≤ 2 and for δ > 0 there exists the limit lim_{r→∞} log P{|n(r)−r²| > δr^α}/r^{φ(α)} and to find its value"; n(r) is the number of zeros of the Gaussian entire function F in {|z| < r}, φ(1) = 1.

**Claims.** Let ν_T be the number of turns around 0 on [0,T] of the stationary Gaussian process F(x)e^{−x²/2} (up to the sign this is the flux Φ_T of (1/2π)∇(log|F|−|z|²/2) through [0,T]), and c_1 = ζ(3/2)/(4√π).
1. (Theorem 1) p_1(θ) = lim T^{−1}log E e^{θΦ_T} exists and is finite for every real θ. Φ_T/T satisfies the large deviation principle with speed T and good rate function I = p_1*; I is finite, convex, even, continuous, strictly increasing on [0,∞).
2. (Theorem 2) (n(r)−r²)/r satisfies the large deviation principle with speed r and rate function J(x) = 2πI(x/2π). So **L(1,δ) = −J(δ) for every δ > 0**, and both one-sided limits have this value.
3. (Theorem 3) J(δ) ~ δ²/(2c_1) as δ → 0; J(δ) = (2/3)δ³+O(δ log δ) as δ → ∞.
4. (Addition: Theorem 4) p_1(θ) = max(θe(Q)−h(Q)), I(x) = min{h(Q) : e(Q) = x}; h is the specific relative entropy with respect to white noise, e the mean flux per unit length, Q a stationary law of the noise.
5. (Addition: Theorem 5) |p_1(θ)−T^{−1}log E e^{θΦ_T}| ≤ C(1+|θ|)^{11}T^{−1/11}; in the blind reconstruction with C(1+|θ|)^{9/2}T^{−1/8}, for all integers T ≥ 1.
6. (Addition: Proposition 11) J ≤ J_G, an explicit bound by one-dimensional integrals, sharp to leading order as δ → ∞.

No closed formula for p_1, I or J is claimed.

## Files
| File | md5 | Time (PT) |
|---|---|---|
| `constructor_A.md` (audited version) | b0cc41b67fbfa517b70432cca1d2078a | 22 Dec, 01:09 |
| `constructor_A.md` (with §15, errata) | 69154eefd9b084cd4115d265baf1b801 | 22 Dec, 02:35 |
| `constructor_A2.md` (audited version) | 1290dc60a2895d7004262f338092ea3d | 22 Dec, 01:50 |
| `constructor_A2.md` (with §8, remarks) | 4f580f1ede1048d58563a31e03018ee4 | 22 Dec, 02:35 |
| `blind_statements_A.md`, `blind_statements_A2.md` | 569cb5cca4b1ff1e409e16ab0fcfe666, 42f961377a2a30083bdd4a58f789107f | 22 Dec, 00:57, 01:30 |
| `blind_reconstruction_A.md` | 13a92e39c91698784adf4cf9b315569b | 22 Dec, 01:46 |
| `blind_reconstruction_A2.md` | 645b5c2390b72d9f97ca465b46219970 | 22 Dec, 02:28 |
| `audit_hostile_A.md` | 6b5b123e22e8e6a0fa1e86b39700db57 | 22 Dec, 02:28 |

`blind_hints_A.md` (level 2) was not needed and not opened by the blind reader. `code_A/`, `code_audit_A/`, `code_blind_A/`, `code_blind_A2/`: evidence only.

## Verdicts: VERIFIED
| Claim | Hostile audit A | Blind reconstruction (level 1) |
|---|---|---|
| 1 | VALID | VALID, other proof |
| 2 | VALID | VALID, other proof |
| 3, δ → 0 | VALID | VALID |
| 3, δ → ∞ | VALID | VALID, other proof of both bounds |
| 4 | VALID | VALID |
| 5 | VALID | VALID, with better exponents |
| 6 | VALID | VALID |
| Credits and text for the sheet | VALID WITH FIXES (F1–F4) | – |

- **Hostile audit A** (22 December, 01:22–02:28 PT): every proof read line by line and recomputed, no gap.
- **Blind reconstruction A** (level 1, all proofs on file 01:32 PT, final 01:46 PT) and **A2** (level 1, on file 02:15 PT, final 02:28 PT): all claims VALID with own complete proofs; no correction to a statement.
- *Third reading.* The recorder is the hostile auditor. He opened the blind reconstructions after his own report was final and read both completely, recomputing Lemmas 2.1, 2.2, 3.1–3.4, (4.1)–(4.6), Sections 5–7 of A and Lemmas 1–7 and Sections 3–5 of A2: no error found.

**The two proofs.** The common idea is to cut the white noise that generates F. *Constructor:* F = ΣF_Σ over sectors or strips Σ; the boundary term ("leak") has a tail exp(−cm^{1.1}), by three scenarios; Gärtner–Ellis theorem for blocks and exponential approximation. *Blind reader:* the noise on the other side of the cut is resampled, so that both parts are again Gaussian entire functions; the exponential moments of the error, exp(C(1+s)⁸), follow in one step from the position of the last bad arc and a joint moment bound for many arcs; Cramér's theorem for blocks. For large δ he works on the line: a tilt of the stationary process for the upper bound of J, and for the lower bound the convexity of y ↦ ∫U(x+iy)dx+Ty² with an explicit Vandermonde determinant. The proof on the sheet is the blind reader's for (a), (b) and the constructor's for the large deviations in (c), because its formulas are on the sheet already.

**Numerics (evidence only).** Three independent programs. The auditor compared the tilted means of n(r)−r² on the circle (r = 5, 10, 20, both signs of θ) with those of the winding number on a line: the circle approaches the line from both sides like 1/r. The error of one cut has the same law for lengths 8, 16 and 32.

## Fixes
All applied (errata in `constructor_A.md`, §15; sheet).
- F1: the splitting of F by cutting the noise and the iteration of Hölder's inequality over scales are due to Tsirelson (arXiv:0801.1050, 2008; arXiv:1909.03238, 2019).
- F2: credits to Buckley–Sodin 2017, Sodin–Wennman–Yakir 2023, Le Doussal–Etzioni–Horovitz 2009, Buckley–Feldheim 2018.
- F3: the sheet says that p is defined as a limit and that no closed formula is known.
- F4: the theorems of this target concern t ≍ r only; other scales are treated separately on the sheet.

## The whole question, by α
The exponent φ(α) of the source is defined for α ≥ ½; so the question is about ½ ≤ α ≤ 2.
| α | L(α,δ) | Where proved; attribution |
|---|---|---|
| ½ | log P{\|N(0,1)\| > δ/√c_1} | literature: central limit theorem (Nazarov–Sodin 2010) and variance (Forrester–Honner 1999) |
| (½,1) | −δ²/(2c_1) | this project, `jlm-constants` (6 December 2026) |
| 1 | −J(δ) | this project, this target |
| (1,4/3] | −(2/3)δ³ | this project, `jlm-constants-2`; lower bound announced without proof by Ghosh–Nishry |
| (4/3,2) | −(2/3)δ³ | constant: Ghosh–Nishry 2018, 2019, for P{n(r) = m}, stated without a written proof; proof of the tail version: `jlm-constants-2` |
| 2 | −Z_{1+δ} | literature: contained in Ghosh–Nishry 2019 (Theorem 6, Section 4.4); second proof in `jlm-constants-2` |

## Status word
**Solved** (progress full). Reason: for every α ∈ [½,2] and every δ > 0 the limit exists and its value is determined. At α = 1 the value has the form that belongs to a "classical large deviations principle", the words of the source for this case: a rate function, given as the Legendre transform of a limiting pressure and by an exact variational formula, computable with an error bound, with explicit asymptotics at both ends. *The restriction that must stand beside the word:* no closed formula for J is known; who understands "find its value" as "find a formula" will call the case α = 1 partially answered. Both opinions are discussed in `audit_hostile_A.md`, Section 8. The literature status stays PARTIALLY SOLVED.

## Known and new
Known: the exponent at α = 1 (Nazarov–Sodin–Volberg 2008); the same type of principle for the Ginibre process with an explicit pressure (Jancovici–Lebowitz–Manificat 1993; Fenzl–Lambert 2022) and for the determinantal zeros of the Hardy–Szegő function in long windows (Ai, Fang, Hou, arXiv:2608.17509, preprint of August 2026); variance and asymptotic normality of the increments of the argument; Tsirelson's splitting. Predicted: the formula of claim 2 with both asymptotics, as a heuristic in `paper/jlm-constants`.
New as far as we can tell (searches of 22 December 2026 by the constructor, the auditor and the blind reader): claims 1–6.

## Addition by the auditor (NOT on the sheet; one reader only)
S1 (`audit_hostile_A.md`, Section 6, complete proof): for every t = t_r with t/√r → ∞ and t/r² → 0, log P{±(n(r)−r²) > t} = −(1+o(1)) r J(t/r). It would close the two windows r(log r)^{−15} ≲ t ≪ r and r ≪ t ≲ r(log r)^{1/2} and join the three regimes. The sheet states this formula as expected in the two windows. If a second reader confirms S1, the text for the sheet is in `audit_hostile_A.md`, Section 10 ("All scales").

## Open
A closed formula for p_1 or J; differentiability of p_1 (then the maximizing Q would have a unique mean flux); the true rate in claim 5 (numerically 1/T); S1 until it is confirmed.

Recorded on the sheet N076 on 22 December 2026, 02:36 PT.

## Outdated sentences in earlier papers (not changed)
`paper/jlm-constants/main.tex` (version 1.1, md5 7131acadc779e19bd5352fe584b6601a): Section "The case α = 1", line 569 ("remains open") and, after the display, "we do not know whether Φ exists" (it does; Φ(θ) = p_1(2πθ), and the heuristic formula there is claim 2); line 584 ("for every α ∈ [½,2] except α = 1"). Line 117 refers to that section and stays correct.

## Addition of 22 December 2026, 04:30 PT: paper `jlm-constants`, version 2, final
The paper *The exact constants in the Jancovici–Lebowitz–Manificat law for the zeros of the Gaussian entire function* (`paper/jlm-constants`, version 2, 25 pages) contains complete proofs for all α ∈ [½,2]. Both paper audits: ACCEPT WITH FIXES, fatal 0, major 0; all fixes applied. It settles three points that are listed as unconfirmed or open above:
- **S1 is confirmed.** Both paper auditors checked the full range √r ≪ t ≪ r (Theorem 1.3), the uniform error Ct log(t/r) for Cr ≤ t ≤ Kr² (Theorem 1.4) and the formula for all scales (Corollary 1.5). It is now on the sheet.
- **p_1 is continuously differentiable**, so I and J are strictly convex and every maximizing Q has the mean flux p_1′(θ) (Theorem 1.8(a)).
- **The rate in claim 5 is 1/T for bounded θ:** |p_1(θ) − T^{−1} log E e^{θΦ_T}| ≤ K(Θ)/T for |θ| ≤ Θ (Theorem 1.8(b)).

Theorem 1.8 was found by the second paper auditor (`paper/jlm-constants/AUDIT_paper_2_v2.md`, Section 8) and checked line by line at the merge, so it has two readers; there was no blind reconstruction. The sheet says so.
Still open: a closed formula for p_1 or J; whether p_1 is real-analytic. The outdated sentences of version 1.1 named above are no longer in the paper.
