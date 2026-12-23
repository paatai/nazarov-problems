Curated by Paata Ivanisvili

# AUDIT — target `polymer-uniqueness-weak-disorder` (N214; 21–22 December 2026, PT)

Problem N214: almost sure uniqueness of global solutions of the random Hamilton–Jacobi equation in weak disorder, d ≥ 3 ("one force, one solution").

## Files

| File | Content | md5 of the audited version | md5 with "Errata after the audit" |
|---|---|---|---|
| `constructor_A.md` | equation on ℝ^d, small coupling, φ of any sign | be4d7404cd2a91c26a6c875bdcd89669 | 7e59cc9c5b36aa5a7e02904bb0e840be |
| `constructor_A2.md` | reduction of all statements to three estimates (W1)–(W3); whole L² region, φ ≥ 0 | 4af7a80ea285b92c0f114df952868405 | 45eabf0996dc5261c88fbe6a6d3aa616 |
| `constructor_A3.md` | (W1)–(W3) for every β < β_c, φ ≥ 0 | 1fd373a2508a717f1d87fad0b6ae8c42 | d829cc1716f478f9e08ce228b35d78c4 |
| `constructor_A4.md` | parabolic Anderson model on ℤ^d, all velocities, whole L² region | 15148269bd346e1e5a4cb717be70ba7f | ba4e8b214b78a3dfdf12ca5260a11ed6 |
| `constructor_A5.md` | Poissonian kicks, β > 0, L² region | 02763f17d3cee26ffe3cc6e7f8e82159 | ea66aac15406354c6e0e47633bef0e6e |

β_c = sup{β : the variables ∫Z^{y,T}_{0,0}dy, T ≥ 0, are uniformly integrable}. Statements (0)–(vii): (0) one event, regular version of the kernel; (i) existence for all velocities; (ii) limits of the quotients of kernels; (iii) classification of all positive (also ancient) solutions; (iv) uniqueness; (v) attraction from the remote past; (vi) attraction as t → ∞; (vii) one-sided polymers.

## Part A (small coupling)

| Claim | Hostile audit A | Blind reconstruction A |
|---|---|---|
| Theorem 1 (0)–(v): one event for all velocities, every fixed realisation; existence, Martin kernels, classification of all positive (also ancient) solutions, uniqueness, almost sure pullback attraction | VALID | VALID |
| Theorem 2: almost sure attraction as t → ∞ for \|Ψ\| ≤ A(1+\|x\|)^σ, β ≤ β₀(d,φ,σ) | VALID | VALID |
| Corollary 3: exactly one one-sided polymer for every end point and velocity | VALID | VALID |
| Corollary 4: the conjecture in Hamilton–Jacobi form | VALID | (translation of Theorems 1, 2) |
| Theorem D (deterministic step) | VALID | reproved inside Theorem 1 |

- **Hostile audit A** (`audit_hostile_A.md`, md5 94245911777b852738c6586e89a84076, 21 December 2026, 23:50 PT; tests in `code_audit_A/`): no error in any proof. Fixes F1–F6 of that report, all in the text around the theorems.
- **Blind reconstruction A, level 1** (`blind_reconstruction_A.md`, md5 9c49c0733e5f6ddb45c7cc5acfcf3652, 21 December 2026, 23:50 PT; claims in `blind_statements_A.md`): all claims VALID, complete own proofs, no correction of a statement.

## Parts A2–A5

| Claim | Hostile audit B | Blind reconstruction A2 |
|---|---|---|
| A3, Theorem 7: p*(β) ≥ 1+2/d if uniformly integrable, > for 0 < β < β_c | VALID | VALID |
| A3, Theorem 8: (W1), (W2), (W3) for 0 ≤ β < β_c | VALID | VALID |
| A3, Theorem 9: (0)–(vii) on ℝ^d for φ ≥ 0 and every β < β_c | VALID | VALID |
| A2, Theorem 6(a): (W1)–(W3) imply (0)–(vii) | VALID | VALID (own proof inside the proof for β < β_c) |
| A2, Theorems 5, 6(b): (0)–(vii) in the L² region, one β for all σ < 1 | VALID | VALID |
| A4, Theorem 10: (0)–(vi) on ℤ^d, all velocities, β²∫₀^∞p_{2r}(0)dr < 1 | VALID | VALID |
| A5, Theorem 11: (0)–(vi) for Poissonian kicks at integer times, β > 0, (e^β−1)² < γ_d | VALID | VALID |

- **Hostile audit B** (`audit_hostile_B.md`, md5 f7240d6c3237c1c5e71d44b50b17b77d, 22 December 2026, 00:47 PT; tests in `code_audit_B/`): every step derived again; no error in any proof. Fixes F1–F8, all in the text around the theorems. Accepted wording: Section 9 of the report.
- **Blind reconstruction A2, level 2** (`blind_reconstruction_A2.md`, md5 aa183c1fd32d3ff0c99c5e64bd82d34d, 22 December 2026, 01:35 PT; claims in `blind_statements_A2.md` to `blind_statements_A5.md`): all claims VALID, complete own proofs, no correction of a statement; read again line by line by its author. Differences of method: the main step (all quotients agree from the far past) by a Markov chain over about log₂T dyadic blocks with a coupling, so that failure probabilities multiply to any power of T, instead of good and bad levels; the p-th moments of the point-to-point functions by inserting the noise of the bridge step by step and a small loss in β, instead of the recursion g_T ≤ C_δ+½g_{T/2}; negative moments by reverse hypercontractivity and the derivative of E ln Z in β; the exponent 1+2/d by following the path under the size-biased law.
- **Disclosure in the blind report:** the abstracts of five related papers were known to its author from the literature search for part A; no text of this target beyond the statements was opened.

**Fixes** (applied as the section "Errata after the audit" at the end of each file; the sheet uses the corrected wording): F1 "every β below the critical value β_c" instead of "the whole weak disorder phase"; F2 the dependence of the critical value on the velocity is an expectation of Junk and Lacoin for discrete time; F3 credits for the strict inequality and for negative moments; F4 the counterexample to almost sure attraction for all sublinear data is proved for 0 < β² < β²_{L²}; F5 a restriction of a supremum in (4.4) of A3; F6 for φ of any sign one small β works for all σ < 1; F7 convergence in probability for merely sublinear data on ℤ^d; F8 integer times in A5.

## Is the conjecture of the sheet proved?

*Yes for forcing that is white in time*, in every reading that is not disproved: for all b at once and for every realisation of the noise in one event of probability one, (a) for the equation on ℝ^d with Gaussian forcing mollified by a bounded φ ≥ 0 of compact support, for every β < β_c (for φ of any sign: small β); (b) for the parabolic Anderson model on ℤ^d with independent Brownian motions in the whole L² region, which contains all small β. The source names no class of forcings for the conjecture. For weak disorder it refers to the parabolic Anderson model, calls the proof for it "the proof of the uniqueness conjecture itself", and its sequel takes independent Wiener processes. So the result is recorded as **solved, with "for Gaussian forcing that is white in time" in the same sentence**. The general conjecture of Bakhtin and Khanin (all potentials with exponentially decaying space-time correlations) is open for forcing that is correlated in time. "Approach each other as t → ∞" holds in probability for all sublinear Ψ and almost surely for |Ψ| ≤ A(1+|x|)^σ, σ < 1; almost surely for *all* sublinear Ψ it is false (item (D), `targets/global-solutions-she/`).

(The record of 22 December, 00:01 PT, for part A alone was "partial".)

## What is known, what is new

*Known:* existence for each fixed velocity (Kifer 1997 for b = 0; Li 2026); on ℤ^d for b = 0 and small coupling attraction in probability and uniqueness of time-stationary solutions (Navarro Lameda 2020; Hurth–Khanin–Navarro Lameda 2026, who expected the extensions to continuous space, to all b, to the whole L² region and possibly to all of weak disorder); invariant laws with bounded second moments (Chen 2026; Joseph–Khoshnevisan–Kim–Mueller 2026); d = 1 by other methods. For polymers on ℤ^d in discrete time: p* ≥ 1+2/d and its strictness below β_c (Junk; Junk–Lacoin), the local limit theorem in L^p without a rate (Junk; Junk–Lacoin), all negative moments below β_c under a concentration property (Junk–Nakajima). In the continuous model: some moment of order p > 1 and some negative moment for β < β_c, all negative moments in the L² region (Bazaes–Lammers–Mukherjee; Comets–Cosco–Mukherjee). Tools: hypercontractivity, Gaussian isoperimetry, Reitzner's inequality on Poisson space, Martin's method.

*New as far as we can tell:* items (ii)–(vii) for d ≥ 3 in all settings above; the reduction to (W1)–(W3); the polynomial rate in (W2) for every pair of end points and β < β_c; (W3) for every β < β_c in the continuous Gaussian model, which answers Remark 4 of Bazaes, Lammers and Mukherjee (Probab. Theory Related Fields 190 (2024)); the remark that a tilt lowers the collision probability in continuous time.

*By-product for N215:* (W2) is the factorization formula for every β < β_c, with factors on finite windows of length √T and a polynomial rate, for all end points.

*Second remark for N215 (after the verdict).* `remark_L1_failure.md` (md5 03fd53f126d9137d914575757110327c): for β_{L²} < β < β_c the formula with the two infinite limits is false in L¹. Second reader: `second_check_remark_L1.md` (03:21 PT, md5 a3d31a373458786ee460216ebdb57e97): VALID, no repair. It is on the sheet N215 with its proof, and in `paper/coloured-noise-factorization`. The addition of the second reader on ℤ^d (the hypothesis α_dλ < 1 of the source cannot be replaced by weak disorder), also on the sheet, was read again on 22 December 2026, 20:15 PT: correct (renewal equation for the meetings of two walks, then a_{2n}(0) ≥ Σ_z a_n(z)² ≥ cn^{−d}(Σ_z a_n(z))²). His proof that β_{L²} < β_c in the present model (Section 3.2 there) has one reader only; the sheet does not use it and calls the inequality expected.

## Open

Forcing that is correlated in time; β = β_c; the parabolic Anderson model outside the L² region and polymers in discrete time with b ≠ 0; other forcing that is not Gaussian (for example β < 0 in the Poisson model, where (W3) is not known); the counterexample (D) outside the L² region and on ℤ^d.

## Verdict

**VERIFIED** (both checks positive for A, A2, A3, A4, A5). Recorded on the sheet N214 (22 December 2026, 01:52 PT; literature status unchanged, PARTIALLY SOLVED; progress full, solved for forcing that is white in time) and, for the by-product, on the sheet N215. The complete proofs of the earlier results on the sheet are in `targets/global-solutions-she/`.
