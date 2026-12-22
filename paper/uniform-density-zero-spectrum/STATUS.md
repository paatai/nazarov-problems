Curated by Paata Ivanisvili

# STATUS — *A function with support of finite measure and spectrum of uniform density zero*

**Status: draft 1, before the paper audits.** DRAFT 1, waits for the checks and for two paper audits. (22 December 2026)

- Target: `targets/density-zero-spectrum-3` (problem N161). Paper: `main.tex` (md5 f62bc7b28ce7e754944c16a339c26422), `main.pdf` (18 pages, md5 3d9182e1ba69e16d223ec37feca721cd). It compiles without warnings and without overfull lines.
- Sources: `blind_reconstruction_A.md` (md5 a9a6df81a8eb49b9e12fdcd86b668825), `AUDIT.md`, `audit_hostile_B.md` (credits B1), `constructor_A.md` (Remark 8.3 only), `constructor_A2_v2.md` with its errata (md5 5fa027772d16130ddcbd5c68307db2fa) and `audit_hostile_A2.md` (Section 7).
- `blind_reconstruction_A2.md` was not opened.

## What is checked and what is new

| In the paper | Status |
|---|---|
| Theorem 2 for f ≠ 0 with compact support (this contains Theorem 1′ of the target) | **checked** twice in the form of Theorem 1′ (hostile audit B, blind reconstructions A and B) |
| Theorem 2 for a general Schwartz function f (correction theorem) | same proof with more roots; also noted in `audit_hostile_B.md`, Section 8, item 2; **not yet formally checked** |
| Theorem 1 (every measurable f with \|{f ≠ 0}\| < ∞) | **new, my check only**. Section 5.2; needs Corollary 4.4 |
| Proposition 5.1 (small changes; almost indicator functions) | **new, my check only** |
| Theorem 3(a) (Schwartz functions, power of log R) | **new, my check only**. Section 6.1 |
| Theorem 3(b) (at least c·log R for smooth functions) | noted in `audit_hostile_B.md`, Section 8, item 4; proof in Section 6.2, from Nazarov's inequality; **one more reader needed** |
| Theorem 4, Corollary 7.2, Proposition 7.1 (indicator functions) | **checked** twice (hostile audit A2, blind reconstruction A2). The fixes F1–F4 and F6 and the credits are in the text. F5 concerns a remark that is not in the paper. The last lines of the proof of Theorem 4 (every x ∈ Q instead of almost every x) and Remark 7.3(c) are in my words |
| Remarks 7.3, 8.1, 8.2 | short proofs in the text, my check only |
| Remark 8.3 (pulse trains) | description of `constructor_A.md` without proof; nothing depends on it |

If a check of a new part fails, it can be removed without damage: Section 6.1 with Theorem 3(a); Section 5.2 and 5.3 with Theorem 1 and Proposition 5.1 (then Theorem 2 is the main theorem and answers the question alone).

## Differences from the checked proof (tree)

1. The tree has infinitely many roots instead of one. F = f − ΣB_p instead of ΣB_p. So F ≠ 0 is trivial, and the gap (−a,a) needs no dilation.
2. The auxiliary functions have Fourier transforms of size exp(−c|t|^{1/2}) (Lemma 2.1), and the step (Lemma 3.1) has two free parameters η and T. The estimates of the coefficients use no derivatives any more. With T = C₁η^{−1/4} this is the checked step, with the exponent 5 in the place of 2 in the weighted sum (4.11).
3. The construction is separated from the choice of the sizes (Propositions 4.1 and 4.3). The new choice in Section 6.1 gives polynomially many points in log R.
4. Convergence in the sense of tempered distributions in Proposition 4.1, because the function Ψ (equal to 1 off a small set) grows like |t|⁴.

## Why the pulse trains are only a remark

The tree gives more in every respect: arbitrarily slow growth, correction of a given function, smooth functions. The pulse trains give explicit frequencies and a spectrum in consecutive blocks, but only density zero, and their proof has about five pages. Remark 8.3 says what each method gives.

## Points that a referee should check first

1. Lemma 3.1: the bounds (3.5) for G_n and H_n, and that nothing depends on λ.
2. Proposition 4.1: identity (4.10) and the passage to the limit in the sense of tempered distributions.
3. Section 5.2, Step 1: (5.9) with a constant that does not depend on n and l; Step 2: the bound of Ψ is known before the functions f_n are chosen; Step 4: order of the limits ν₀ → ∞, n₀ → ∞.
4. Lemma 6.1: the two inductions (exponents 43 and 177, growth S_{pq} ≥ c₃S_p⁶), and that S₀ depends only on f, δ, a.
5. Section 6.2: the form of Nazarov's inequality (St. Petersburg Math. J. 5 (1994), 663–717), with an absolute constant.
6. Theorem 4, Step 1: the case z ∉ Q.
7. Section 1.3: the descriptions of [Al, Theorem 5.12], [KO, Theorem 1], [Ol, §1], [Ar], [Ki1], [IK], [Ki3], [KP].

## Numerical sanity checks (not used in the paper, not in the repository)

(2.2), (2.4) and the formula before (5.9) hold to 10^{−8} for a test function (22 December, 06:43 PT).

## Literature

Opened today: Nazarov–Olevskii (arXiv:1701.09114), Jaming–Kolountzakis (arXiv:math/0207051; Lemma 2.1, Proposition 2.7, Problem 2), Kislyakov–Perstneva (arXiv:2006.02561), Kozma–Olevskii (arXiv:math/0510616), Aleksandrov 2008 (Theorem 5.12), Olevskii 1985 (Section 1). Quoted after `audit_hostile_A2.md`: Bourgain–Brezis–Mironescu, Theorem B.1. Only abstracts, reviews or descriptions in other papers: Kislyakov 1984 and 2018 (ℝⁿ), Ivanishvili–Kislyakov 2010 (review with the main theorem), Arutyunyan 1984 (quoted in Olevskii 1985 and Kozma–Olevskii). The other references are taken from `paper/density-zero-spectrum` (checked there). Bibliographic data of the new references: Crossref and Math-Net.Ru.

## Dated note in `paper/density-zero-spectrum`

The question that this paper leaves open is now answered. Proposed text and the places: `paper/density-zero-spectrum/REVISIONS.md`, section "Proposed dated note (22 December 2026)". Not applied: that paper is final, and the note should wait until this paper has passed its audits.
