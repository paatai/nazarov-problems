Curated by Paata Ivanisvili

# AUDIT — target `large-spaces-4` (N141, with a view to N142; fourth pass; 22 December 2026, PT)

**Problems.** N141 (is largeness of a Banach space X ⊂ L² equivalent to the dual condition (D)?), its finite-dimensional core FD-Q3 (is L(K) bounded in terms of d(K) alone?), and N142 (do finite subsystems decide?). Source: F. L. Nazarov, *The Bang solution of the coefficient problem*, Algebra i Analiz 9 (1997), no. 2, 272–287.
**Claims.** Theorem 1 (a), (b), Theorem 2 and Proposition 3 of `constructor_A.md`. Its own status word is PARTIAL: FD-Q3, N141 and N142 are not answered. Earlier passes: `targets/large-spaces/AUDIT.md`, `targets/large-spaces-2/AUDIT.md`, `targets/coefficient-problem-u/AUDIT.md`, `targets/large-spaces-3/AUDIT.md`.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | d276c16303c727d5fe1ee88ef47ed539 | audited version, unchanged (no fix was required) |
| `blind_statements_A.md` | fa5198a1fb6fbd04469213bab49484fd | statements given to the blind reader |
| `blind_hints_A.md` | ef9c726c28abf8d7077f62986107a6e1 | hints for level 2 |
| `audit_hostile_A.md` | b0070dcd9b18bb193871c7898c609f29 | hostile audit, 07:26 PT |
| `blind_reconstruction_A.md` | 6efc0a75df82b581cb6dd718f90f968e | blind reconstruction, last saved 08:29 PT |
| `code_A/`, `code_audit_A/`, `code_blind_A/` | | numerical tests (evidence only) |

## Verdict: VERIFIED (partial results)
| Claim | Hostile audit A | Blind reconstruction A |
|---|---|---|
| Theorem 1 (a): L(K) ≤ C(1+(e^{−c_0/√ε} ln(em))^κ) for d(K) ≥ 1−ε, κ = ln 2/ln(3/2) | VALID | VALID, complete own proof, **level 2** |
| Theorem 1 (b): L(K) ≤ 1+Cε^{1/8} if ln(em) ≤ exp(c_0ε^{−1/4}) | VALID | VALID, complete own proof, **level 2** |
| Theorem 2: the signs cannot be taken from a bounded list, even if d(K) = L(K) = 1 | VALID | VALID, complete own proof, level 1 |
| Proposition 3: martingale witness; L(K) ≤ 16M²/c² for martingale cotype 2 | VALID | VALID, complete own proof, level 1 |

- **Hostile audit A** (07:07–07:26 PT): no gap, no fix. Own numerical tests.
- **Blind reconstruction A** (bc-d1ee2fda; from 07:07 PT). Level 1 until 08:22 PT; then its author opened the hints. What it says about Theorem 1: at level 1 it had the approximation lemma, the quadratic potential with a choice of sign, and the bound for ln(em/ε) ≤ c/√ε (its Section 4). Hints 4 and 5 were decisive for the rest: keep two thresholds until the uncovered mass has dropped to a power of itself, pay for the steps by the Cauchy–Schwarz inequality, then lower the thresholds.
- **Third reading** (08:54–09:02 PT) by the recorder, who is the author of the hostile audit: Sections 1–3 of the blind reconstruction line by line. No error found.

## Where the statements on the sheet N141 are proved
| Sheet | Statement | Proof on the sheet |
|---|---|---|
| (x) | Theorem 1 | the proof of the blind reader (its Section 3), condensed |
| (xi) | Theorem 2 | the proof of the constructor (Section 4), condensed; the blind reader has another one (at most 4/ε² "heavy" edges) |
| (xii) | Proposition 3 | common to both reports, condensed |

The condensed texts were written by the recorder and have been read by nobody else. The proof of (x) was also run literally as a program, with an adversarial choice of the errors (`code_audit_A/t_sheet_proof_x.py`: 2989 stages, 3468 steps, all inequalities hold with a margin).

## Not on the sheets, because only one person has proved it
1. **Better exponents in Theorem 1 (b)** (blind reader, Section 3.7): L(K) ≤ 1+Cε^{1/6} if ln(em) ≤ exp(c_0ε^{−1/3}); and L(K) ≤ 1+C_γε^{(1−γ)/4} if ln(em) ≤ exp(c_γε^{−1/4}), 0 < γ < 1. The recorder went through the computation and found it correct. Left out also because the exponents do not matter for the questions.
2. **Theorem S** (hostile auditor, `audit_hostile_A.md`, Section 3, complete proof): with thresholds that go down by the factor 1−O(√ε) in every stage one gets L(K) ≤ (1+Cε^{1/8})(ln(em))^{C√ε} for all m, and the Theorem on the sheet N141 with γ = C√ε for every Banach space in which (D) holds with the constant 1−ε. This would contain Theorem 1 and apply to infinite systems. **Nobody else has read this proof.** The blind reader worked from the statement file and does not mention it. Texts for the sheets are prepared (`code_audit_A/N141_text.tex`, `N142_text.tex`), to be used only after an independent check. *(Added on 31 December 2026: parts (S1) and (S2) have been checked since then. They are Theorem 8 of `paper/coefficient-problem-banach`, version 2, final since 22 December 2026; both paper auditors checked the proof line by line. There is no blind reconstruction, so the sheets N141 and N142 do not list it as a result of its own. Item (xix) of the sheet N141 has a better exponent; its checks are named there.)*
3. The constant 4M²/c² in place of 16M²/c² in Proposition 3, by Pisier's renorming (`audit_hostile_A.md`, Section 2, point 5).

## Known, new, open
- **Known:** the class in the second statement of Proposition 3 (sheet N141, items (iv) and (ix), with Pisier's theorem). The consequence for Ball's question in Remark 2 of Section 2 of the blind reconstruction is the same class. Hypergraphs with large chromatic number and without short cycles: P. Erdős, A. Hajnal, Acta Math. Acad. Sci. Hungar. 17 (1966), 61–99, Definition 13.2, Theorem 13.3, Corollary 13.4 (text opened).
- **New as far as we can tell:** Theorem 1, Theorem 2, the martingale witness. Searches of 22 December 2026 by the constructor and by both checkers (web; Nazarov's paper; Verreault's survey of plank theorems, arXiv:2203.05540; the auditor and the constructor also Ambrus, arXiv:2201.08823): nothing of this kind.
- *Remark on a source.* The blind reader says that MathOverflow 22587 concerns another inequality and was answered by counterexamples. This is right for the first version of that question. The sheet N141 quotes the modified question and the addition of 2 May 2010 to W. B. Johnson's answer; the text of the page was read again, and the sheet is correct.
- **Open:** FD-Q3, even for all bodies with d(K) ≥ c_1 for one fixed c_1 < 1 (already asked in `paper/large-spaces/main.tex`, Section "Concluding remarks"); N141; N142.

## N142
These results give nothing new on N142; the constructor says the same (Section 6). In N142 all finite subsystems are solvable with one constant by hypothesis, and Theorem 1 is not uniform in the number of functionals. The sheet N142 got one cross reference; its status text and its index entry are unchanged.

## Statements in earlier papers
Nothing is wrong. `paper/large-spaces/main.tex`, line 499, explains why closeness in ℓ² "gives no lower bound for |v_j|" on small coordinates if d(K) ≥ 1−δ; Theorem 1 now gives such a bound in all dimensions with ln(em) ≤ exp(c_0/√δ). The sentence "We do not know whether φ*(c) < ∞ for some c < 1" stays true. Not changed.

Recorded on the sheet N141 (partial) at 09:04 PT, 22 December 2026.
