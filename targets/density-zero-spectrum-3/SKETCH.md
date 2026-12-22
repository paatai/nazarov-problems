Curated by Paata Ivanisvili

# density-zero-spectrum-3 (N161) — sketch, first version, 22 December 2026, about 02:50 PT

Main problem of this run: N161. Is there a nonzero F ∈ L²(ℝ), F = 0 off a set S with |S| < ∞, whose spectrum Q has uniform density zero?

**Current status: a construction that appears to answer the question POSITIVELY (F ∈ L¹∩L², not an indicator). Every step below has a proof idea; the full proof is being written in constructor_A.md. Nothing is claimed yet.**

## Ideas tried

1. *Towers of cyclic groups (route 1 of the task).* Functions on Z_N with support of proportion ½ and spectrum of density ε at every scale from L(ε) on exist trivially (indicators of subgroups), but they correspond to supports with periodic gaps, which Amit–Olevskii exclude on ℝ. A finite statement that is equivalent to the question must forbid periodic structure; see the last section.
2. *Impossibility by almost periodicity (route 2).* Quantitative annihilation is false already for the approximate version (Amit–Olevskii, constructor A Prop. D). So only exact arguments could work; none was found.
3. *Kargaev–Volberg corrections (this works).* Kargaev and Volberg (Indiana Univ. Math. J. 41 (1992), Section 3) kill the Fourier transform on windows by adding pulse trains Σ ±1_{[n−λ_n,n+λ_n]}; the added trains have small total length, and zeros created earlier are preserved. Their windows are far apart. The obstacle for density zero: the correction of an error with spectrum in a band of length Ω creates copies of the band at all multiples of the sampling rate, that is, intervals of length ~Ω in the spectrum.

## The new idea

Split the error into N ~ Ω pieces with spectra in intervals of length 1. Encode every piece by its own pulse train, with its own sampling rate λ_i. The copies of piece i are intervals of length ~1 around the points of λ_iℤ. If the rates λ_i ∈ [Λ,2Λ] are chosen generically and Λ is large, every window of length R ≤ R* (R* → ∞) contains at most r_0 of these intervals, r_0 an absolute constant, and longer windows have small density. So the spectrum keeps uniform density zero, although the error itself has a dense spectrum.

Three technical points:
- *Finite length.* Pulses of width w_0(1+(t/T)²)^{−1}: total length ~ λw_0T, finite. The slow variation of the width (scale T) smears the copies only super-polynomially: outside a δ-neighbourhood of the copies the transform is O((Tδ)^{−N}) for every N, uniformly over all copies.
- *Exact cancellation in the band.* In the band the encoded function equals the error up to a small linear operator; a Neumann series gives exact equality.
- *Recursion.* The new error (smeared tails and far tails) is encoded again at the next stage with much higher rates. All constants are polynomial in the parameters T_j, all gains are super-polynomial or have arbitrarily high power; with T_{j+1} = T_j^κ the sum converges in L¹ and in L², and the lengths of the supports are summable.

Result (to be proved in full): for every F_0 ∈ C_c^∞ and every ε > 0 there is F ∈ L¹∩L² with ‖F−F_0‖_2 < ε, F = 0 off a set of measure ≤ |supp F_0|+ε, and spec F of uniform density zero.
