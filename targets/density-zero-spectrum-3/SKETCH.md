Curated by Paata Ivanisvili

# density-zero-spectrum-3 (N161) — sketch, second version, 22 December 2026, 05:05 PT

Main problem of this run: **N161** (chosen; N125 not touched). Question: is there a nonzero F ∈ L²(ℝ), F = 0 off a set S with |S| < ∞, whose spectrum Q = closure{F̂ ≠ 0} has uniform density zero?

**Status: the answer is YES.** The construction is linear: F = F_0 − (a convergent sum of pulse trains). Full proof in `constructor_A.md`.

## 1. Ideas tried in the first hour

1. *The finite statement on cyclic groups (route 1 of the task).* "For every ε there is L(ε) such that for all N some f: Z_N → ℂ with |supp f| ≥ N/2 has |supp f̂ ∩ I| ≤ ε|I| for all intervals I of length ≥ L(ε)". This is **true and trivial**: f = 1_{2Z_N} (N even) has f̂ supported on {0, N/2}, so L(ε) = 2/ε works; more generally indicators of subgroups. The statement is **not equivalent** to the question: transferred to ℝ (bumps on a lattice, an envelope) such f gives supports with *periodic gaps*, and by Amit–Olevskii (arXiv:1711.04131, Theorem 1) these carry no example, even under centred density zero. A finite statement that captures the question must forbid periodic structure at every scale; I did not find a clean one. The construction below needs only a trivial finite fact (Lemma 4: copies placed along arithmetic progressions).
2. *Impossibility (route 2).* Quantitative annihilation is false already for the approximate problem (Amit–Olevskii Thm. 2; Prop. D of the first pass). Periodization, Turán–Nazarov and lifts to compact groups stop at supports without interior. The positive answer explains why.
3. *Nonlinear iterations (Nazarov–Olevskii type)* double the spectrum (NOTE §5 of the first pass).
4. *Kargaev–Volberg pulse trains (this works).* Kargaev and Volberg (Indiana Univ. Math. J. 41 (1992), §§2–3) realize a small function on a window as the transform of a sum of short intervals placed at the integers. The transform of such a pulse train consists of copies of the target at all multiples of the sampling rate. With one rate this puts intervals of length ≍ (length of the band) into the spectrum, so the density is not small.

## 2. The idea that works: many sampling rates

- Split the error into N unit pieces in frequency. Encode piece k by its own pulse train with rate λ_k = Λ + κk (κ ≫ 1, Λ ≫ NκM). Its copies are unit intervals at i_k + λ_k m. For fixed m these points form an arithmetic progression with step 1 + κm, so every window of length R contains measure ≤ 40R/κ + 16 of the copies. The density is small at all scales, although the error had a dense spectrum.
- Pulses of width w in [−T, T]: the support has measure ≲ N T w Λ, finite. Only |m| ≤ M ≈ 1/(wΛ) copies have full size; the others are damped by ψ̂(wx) and count as error.
- In the band the main term reproduces the piece *exactly* (divide the piece by ψ̂(w·) in advance). The cut-off ρ(t/T) costs only the time tails of the piece. Away from the copies the transform is O(T(Tδ)^{−r}) for every r; δ = T^{−1/2}, κ = T, T_{j+1} = T_j^6.
- **Recursion.** The new error is split again into unit pieces in a much larger band. The allowed neighbourhoods grow a little at every stage, so that old transition zones carry no error. All losses are polynomial in T_j, all gains faster than any power; the sum converges in L¹ and L^∞, the supports have summable measure, and the allowed set has uniform density zero.

## 3. What remains open

- The indicator version (F = 1_S), and even D*(spec 1_S) < 1 for indicators: the construction is linear and gives no indicator.
- How slowly h*(R) = sup_x |Q ∩ (x−R, x+R)| can grow (not examined).
