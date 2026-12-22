Curated by Paata Ivanisvili

# STATUS — paper/rademacher-fourier-exponent-two

**Status: draft 1, before the paper audits.** Monday 21 December 2026, 23:15 PT

- Title: "The sharp exponent in the distributional inequality for Rademacher Fourier series". 13 pages, `amsart`.
- Target: `targets/rademacher-exponent-2` (problem N080; question of Nazarov, Nishry and Sodin 2013; Nishry's thesis, Section 6).

| File | md5 |
|---|---|
| `main.tex` | 0f90649b8bc54e2039f6afd7bd7e6bff |
| `main.pdf` (13 pages) | 315872b84631408994916be9e65bce1a |

Sources used: `constructor_A.md` b81f2aac68deb6edf0e0061ea90be83b (as audited; now dc3c213ef79a67a698a1925cbd81e06d with the errata); `audit_hostile_A.md` 66d89339ba951f4e9ec4fa48864a7225; `audit_hostile_S.md` 1c9d9e9b9636eac11017bc1cb034f1a3; `blind_reconstruction_A.md` 701d6e69819a3d323883be6f306a7733.

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull boxes. Auxiliary files removed.

## What is covered by the checks of the target, and what is not

| Statement | Covered? |
|---|---|
| Theorem 1 (power 2, random constants) | yes: Theorem S / Theorem A |
| Theorem 2 (tail, moments, sharpness) | yes: audit S, Section 3.6; blind reconstruction, Sections 8–10 |
| **Theorem 3 and Section 7 (Hadamard gaps, power 2 in place of 10)** | **NO. New in this paper; needs its own hostile audit and blind reconstruction.** Nothing else depends on it. If it does not survive, delete Section 7, Theorem 3, item (3) of the open problems and the sentences on Hadamard gaps in the abstract and in Sections 1 and 2; the rest is unchanged |
| Theorem 4 (general systems) | the statement is new; its proof is the proof of Theorem 1, in which only |ζ_m| = 1 and the bound for the bad directions are used |
| Remark 3.2 (independent unimodular coefficients with mean zero) | no; short proof in the text |
| Section 8.1 (answers to questions of the earlier paper) | stated in audits A and S; proofs are one line each |

## The proof is a combination of the three proofs; no checker has seen it as a whole
| Part | Origin |
|---|---|
| Proposition 3.1 (few bad directions) | **new proof** by the chain rule for relative entropy. The statement was verified twice with the Hanson–Wright inequality, which is no longer needed |
| Lemmas 4.1, 4.2, Proposition 4.3 (spectrum of 2n+1 frequencies, loss e^{Cn}) | Lemmas S1, S2, Proposition S3 of audit A. Change: the relations are required only for t in a set of measure ≥ 3τ/8 in (τ/2,τ); the constant 4K becomes 8K |
| Lemma 4.5(a) (distance ≤ e^{2πn}Θ) | new; replaces Proposition S4 |
| Lemma 4.5(b) (identity for every ω) | Lemma 5 of the blind reconstruction |
| Lemma 5.1 (relations supported on a pattern) | Lemmas 3–5 of the constructor's report; hypothesis as in Lemma 3 of the blind reconstruction (density near half of the points) |
| Proposition 5.2 (one step: median scale, Vitali covering, overlap 2) | Lemma 6 of the blind reconstruction |
| Section 6 (iteration, tail, moments, sharpness) | audit S, blind reconstruction |

## Points to check first
1. Proposition 3.1: formula ρ_j = ρ_{j−1}(1+y_jξ), the filtration that starts with θ, and the count 32H+32H.
2. Lemma 4.2: the count of good points for t in the smaller set of measure ≥ τ/8. Lemma 5.1: that the exceptional set of t has measure ≤ τ/8, and dim V' < |J|.
3. Lemma 4.5(a): the factor (nτ)^r/r! and that only frequencies with τ|m−λ| < 1 enter.
4. Proposition 5.2: the limit I → 0; the choice of x = x(ω) needs no measurability because the bound is the same for all ω.
5. Section 7: Step 2 (Hilbert–Schmidt bound for the conditional expectations), Step 3 (the offset o depends on g, but the space V does not), Step 5 (blocks with large entropy), the order of choice κ → C_6 → G → B → η.

## Sources opened
Nazarov–Nishry–Sodin (whole), Nishry's thesis (pp. 49–53), Nazarov's preprint of 1995 (whole; archived copy of the author's page). Not opened by me: Nazarov 1993 (the lemma was checked in the original by audit A and by the blind reconstructor), Impagliazzo–Moore–Russell (abstract only), Deshpande et al. (bibliographic data only). Novelty of Theorem 3 was not searched beyond the papers named here.

Numerical sanity checks (not mentioned in the paper; one niced process, scratch files in /tmp): Σ E y_j² ≤ 1.58·H (claimed 2H) for 400 sets with 7 signs; number of bad directions for Hadamard gaps with ratios 1.12 to 3 grows linearly in log(2/|E|) (slope about 9 for ratio 1.12, where arcs already give 8.8); Lemma 4.5(a) for 400 random configurations: no violation.
