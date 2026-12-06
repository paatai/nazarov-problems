# REVISIONS — paper/energy-chain, after paper audits 1 and 2

Both audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`) returned PASS WITH MINOR REVISIONS on the version below. Every required and recommended item is applied. Optional items are applied where they are cheap and clearly correct; the two not applied are listed with reasons.

| | audited version | revised version |
|---|---|---|
| `main.tex` | md5 `463501c49621f1c2ac7c7f7783b8c582`, 939 lines | md5 `b7029bb41170705fb21bcfc3c0e6a904`, 939 lines |
| `main.pdf` | md5 `1ff73134556baca4eb6776ff7664ce80`, 23 pages | md5 `230c75d14a48fc22acbbae279a6a9f9b`, 23 pages |

No line was added or removed, so the audits' line numbers and the new line numbers coincide. The changed lines are 36, 70, 130, 147, 176, 178, 180, 186, 188, 409, 418, 533, 593, 734 and 806. The closing line before the bibliography (l. 815) is unchanged.

Build: three pdflatex runs with no warnings, no undefined references and no overfull or underfull boxes. Every changed passage was checked in the `pdftotext` output of the new PDF, and `latexmk -c` was run.

## Audit 1

**R1 (required), l. 178 and l. 180: [CFP2] works only at λ = 2^{5/2}.**
- *Source check.* arXiv math/0610815: §2 says "We fix λ=2^{5/2}". The abstract speaks of "the 3-dimensional scaling of the quadratic nonlinearity". The notation section says "the relevant λ for the 3-dimensional model is 2^{5/2}", and the proofs use "Since λ=2^{5/2}, we have that α∈(0,1)".
- *Change, l. 178.* "for `$\lambda>1$` and data in~`$\ell^2$`" → "for `$\lambda=2^{5/2}$` (the three-dimensional scaling) and data in~`$\ell^2$`".
- *Change, l. 180.* "For `$\lambda>1$`, exponential convergence to the fixed point is proved in~`\cite{CFP2}`" → "For `$\lambda=2^{5/2}$` (the three-dimensional scaling), exponential convergence to the fixed point is proved in~`\cite{CFP2}`". The revision instructions asked for the parenthesis in both places; audit 1 had it only at l. 178.

**R2 (required), l. 36 (abstract): ML-Ψ is not "time-averaged".**
- *Change, l. 36.* "a time-averaged bound for a window functional" → "a uniform-in-time bound for a window functional".
- *Other occurrences.* The only other "time-averaged" is at l. 798 (Remark 8.1: "a time-averaged argument is needed"). It refers to the proof method, so it stays, as audit 1 allows. Proposition 6.7 (ML-T) is the time-averaged statement and is unchanged.

**O1, l. 70: coefficient range of [BM] and [BMR].**
- *Change.* "For `$\lambda>1$`, weighted sup bounds have been derived from forward-invariant regions for pairs of neighbouring sites~`\cite{BM,BMR}`." → "For geometrically growing coefficients (`$\lambda=2^\beta$` with `$\beta\ge1$` in~`\cite{BM}` and `$\beta\in(2,\frac52]$` in~`\cite{BMR}`), weighted sup bounds have been derived from forward-invariant regions for pairs of neighbouring sites."
- *Translation.* In the paper's (2), λ = 2^β.
- *[BM] source* (arXiv 1201.2693): k_n = 2^{βn}, and "for all β≥1 the region A is an invariant region".
- *[BMR] source* (full text of "Smooth solutions for the dyadic model"): coefficients λ_n^β with λ_n = 2^n.
  - The invariant-region Lemma 2.1 holds "for every β∈(2,5/2] and ν≥0".
  - Theorem A (viscous) starts "Let β∈(2,5/2]".
  - Theorem B (inviscid) is at β = 5/2.
- *Deviation from the audit.* Audit 1 suggested "β = 5/2 in [BMR]", which is the range of [BMR]'s inviscid theorem. The sentence describes invariant-region sup bounds, which [BMR] proves for β ∈ (2, 5/2], so that range is used.

**O2, l. 176: [BFM10, Corollary 2.4] covers H₊.**
- *Source.* BFM10 defines "H₊ the set of all x ∈ H such that x_n < 0 for at most a finite number of n's".
- *Change.* "for unforced data of finite energy with nonnegative entries" → "… with at most finitely many negative entries".

**O3, l. 178, 533, 593: Theorem F(b) with g ≡ c².**
- *Problem.* The standing assumption of Section 2 (l. 192) takes forcings with values in [0, 1], so g ≡ c² is admissible only for c ≤ 1. The qualifier is therefore added rather than an extension of Theorem F.
- *Change, l. 178.* "For `$\theta_k\equiv\frac12$` it is Theorem~F(b) applied …" → "For `$\theta_k\equiv\frac12$` and `$c\le1$` it is Theorem~F(b) applied …".
- *Change, l. 533.* "Identity~(19) is the case `$v\equiv c$` …" → "For `$c\le1$`, identity~(19) is the case `$v\equiv c$` …".
- *Change, l. 593.* "Taking `$v\equiv c$` and `$g\equiv c^2$` in~(b) recovers~(19)." → "For `$c\le1$`, taking `$v\equiv c$` and `$g\equiv c^2$` in~(b) recovers~(19)."
- Theorem C is proved directly in Section 4 for every c > 0 and is unaffected.

**O4, l. 409: root-isolation method.**
- *Change.* "Exact real-root isolation (Sturm sequences, with rational isolating intervals) shows" → "Exact real-root isolation with rational isolating intervals (the number of roots in `$[0,1]$` is confirmed with Sturm sequences) shows".
- *Check.* In sympy 1.14, `real_roots`/`intervals` isolate roots with the Vincent–Akritas–Strzeboński continued-fraction method, and `count_roots` counts with Sturm sequences. `cstar_certify.py` uses both. The wording avoids `\mathbb`.

**O5, l. 418: value of B (recomputed).**
- *Recomputation* at 40 digits: z_* = 0.3406031742362123968971… and B = (1+√(1+8z_*))/4 = 0.7324951679738421986…, with 2B² − B − z_* ≈ 6·10⁻⁴². This agrees with `cstar_certify_output.txt`, l. 12 (0.732495167974).
- *Change.* "`$B=0.73250\ldots$`" → "`$B=0.732495\ldots$`". The value w(z_*) = 1.3968227611… is confirmed, and "1.39682…" stays.

**O6, l. 186.** "so the constant 100 in Nazarov's question is very generous" → "… appears to be very generous".

**O7, l. 36 and l. 130: 6800 → 6801** (the same item as audit 2 O1). "every site `$k\le6800$`" → "every site `$k\le6801$`" in the abstract and in Theorem D(c). `constants_check_output.txt` gives "largest k with 1 + 1.2 sqrt(k+5) <= 100: 6801".

**O8, `code/identities_sympy.py`, block C6.**
- *New block* "C6 (Proposition 6.6)". It runs over all four sign patterns (ε₀, ε₁) with the {0,1} data of the proof (l. 697 and l. 703). For each pattern it checks that the data are ordered at t = 0 and that h(0) = 0, and reports h′(0) + 1 with symbolic f: residual 0 in all four cases.
- *Old block.* The former perturbation-of-½ check is kept and labelled "alternative check (not used in the paper)".
- The output was regenerated (73 residuals, all 0). `main.tex` is unchanged by this item.

**O9, l. 188: where the scripts are.** A sentence was added at the end of §1.5: "The scripts used for the computer-assisted steps and for the numerics (`cstar_certify.py`, `identities_sympy.py`, `chain_numerics.py`) are available from the author." This covers the mentions at l. 415, 501, 726 and 754.

## Audit 2

**R1 (required), l. 178 and l. 180: range of λ in [CFP2].** The same item as audit 1 R1; changes as above.

**R2 (required), l. 806 (Remark 8.3): "weights with ratio θ < ½ would give faster cones" is false.**
- *Retained.* The first sentence is kept: Theorem E(b) controls the cone v < c/ln 2 ≈ 1.4427c, and the front moves at 2c.
- *Replaced.* The last two sentences, from "Weights with ratio θ<½ would give faster cones" to "a cone speed c(1−θ)/(θ ln(1/θ)) < 1.791c, still below the front speed 2c", are replaced by audit 2's text with three small additions: "used in the proof of Theorem E(b)", "at t = 0", and the explicit uniformity and monotonicity clauses from audit 2's own argument. The new text reads:

  > Weights with ratio θ<½ do not help. By Remark 4.3 the production can be positive at front tips. Moreover, the decay rate κ=c(1−θ)/θ used in the proof of Theorem E(b) is no longer available, since the first term of q_θ is negative: for the admissible data (c,0,0,…), identity (7) with f≡c² gives W_θ′=−2c(1−θ)W_θ at t=0. So no decay rate larger than 2c(1−θ) holds for all data, and the resulting cone speed is at most 2c(1−θ)/ln(1/θ)<c/ln 2 (the function θ↦(1−θ)/ln(1/θ) is increasing), still below the front speed 2c.

- *Check, by hand.* At (c,0,0,…) with f ≡ c²: q_θ(c,0) = θc³, q_θ(0,0) = (1−θ)c³ and W_θ = c²θ/(1−θ), so W_θ′ = −2θc³ = −2c(1−θ)W_θ. Directly from the chain, u₀′ = u₁′ = c² and u_k′ = 0 for k ≥ 2, giving the same value. The function (1−θ)/ln(1/θ) has derivative of the sign of ln θ + 1/θ − 1 > 0 on (0,1).
- *Check, in code.* The heuristic block of `code/constants_check.py` no longer prints the retracted value 1.79041c. It now computes W′/W at the state (c,0,0,…) from the chain and from identity (C), for c ∈ {1, 0.7} and θ ∈ {0.1, 0.3, 0.45, 0.49}; both equal −2c(1−θ). It also checks that 2(1−θ)/ln(1/θ) increases on θ = i/2000 < ½, with maximum 1.442056… < 1/ln 2 = 1.442695… < 2. The output was regenerated.

**M1 (recommended), l. 36.** The same item as audit 1 R2; change as above.

**M2 (recommended), Theorem E(b).** Audit 2 cites l. 145, where Theorem E(b) starts; the sentence is on l. 147. "while for `$j\le ct/\ln2$` only the bound" → "while on the whole region `$j\le ct/\ln2$` only the bound".

**O1, l. 36 and l. 130.** Applied (6801); see audit 1 O7.

**O2, l. 129: sharper form of D(b).** *Not applied.* This is optional and the statement is correct as written. The sharper bound k/√(k−1) is already recorded in the proof (l. 559: "which is slightly stronger than~(b)").

**O3, l. 70: Nazarov's note assumes A > 1, δ > 0.**
- *Source check* (`nets.tex`): "Fix A>1 …, a≥1 …, δ>0".
- *Change.* "It is the case `$A=1$`, `$\delta=0$` of the dissipative model … written for N.~Katz." → "It is formally the case `$A=1$`, `$\delta=0$` of the dissipative model … written for N.~Katz; the note itself assumes `$A>1$` and `$\delta>0$`."

**O4, l. 734.** "on `$60$` sites the values are `$7.71$` and `$4.8\cdot10^{9}$`" → "on `$60$` sites the values are `$u_{59}(60)=7.71$` and `$4.8\cdot10^{9}$`". The source is `chain_numerics_output.txt`: "N=60 closure=zero: u_{N-1}(60) = 7.7071".

**O5, [Ob] issue number.** *Not changed.* The entry "vol. 7, no. 7, 695–704 (1971)" agrees with the reference list of [W] (Waleffe, Proc. AMS 2006: "7, No 7, 695-704 (1971)"), as audit 1 also found, and with [CDF] for volume and pages.

## Code files

| file | before (audited) | after |
|---|---|---|
| `code/constants_check.py` | `a397b5f18aa64c1e05410651e3752980` | `2ef18d8c6969da097e78af9dc0cdb607` |
| `code/constants_check_output.txt` | `a6915fa8abf9e5616ae9e584e4a789a0` | `436d0a8bcb6f3ffc2829f53156b95911` |
| `code/identities_sympy.py` | `2113601a1bcce9541b1773661c858065` | `4da03d16fa597a8f5c7d0cc12876a2ef` |
| `code/identities_sympy_output.txt` | `1053ab3cdcf177016ff09ca8b9c18b97` | `842a57ac1df6fa5aed2ddb9aa937dbee` |

`code/commands.txt`, `cstar_certify.py` and `chain_numerics.py` and their outputs are unchanged.

## Note on git

No git write command was run for this revision. Other tasks made two commits while it was in progress. Commit `11a70f0` (14:53 UTC) picked up the revised `main.tex` and the four code files above, and commit `1a3e1f3` (14:54 UTC) picked up the recompiled `main.pdf`. At the time of writing, this file and the updated `STATUS.md` are not committed. The audited versions are those of commit `993f8a1`.

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.
