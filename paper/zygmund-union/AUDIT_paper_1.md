# Paper audit 1 — `paper/zygmund-union/` (independent)

Auditor: paper auditor 1. Audited files: `main.tex` (md5 d7cbbd2c0620040a1cebfb286aaf6c9e, 630 lines), `main.pdf`
(md5 e5bccf15bc70e7ee86bf7c10f446f8c7, 15 pp.), `STATUS.md`, `code/`. Nazarov's draft fetched into `/tmp/audit1/paper_naz.tex`
from https://web.archive.org/web/2022/https://users.math.msu.edu/users/fedja/Published/paper.tex (redirects to the snapshot
20230322034253; 5506 lines, md5 347f6f8b717c4c5e0c658726c2e49bb3). Scratch work in `/tmp/audit1/`.

(Work in progress — sections are filled in as the audit proceeds.)

## Interim findings (to be consolidated)
- Mathematics of §§1–8: every proof read line by line; no error found so far (details below when finalized).
- Build: 3 × pdflatex in /tmp, no warnings / undefined references / boxes; 15 pp.; committed PDF identical to the rebuild after
  normalizing /CreationDate, /ModDate, /ID (same 504380 bytes, identical `pdftotext` output); Author "Curated by Paata Ivanisvili",
  Creator and Producer empty. Last line before the bibliography (line 597) is the required sentence; no other company/agent mention.
- `code/checks.py` rerun: output byte-identical to `checks.txt` (1.3 s).
- **Numerics of §9 (Table 1) — problem found.** For every Λ with ≥ 2 elements, inf_{μ(E)=m} min σ(T_E) ≤ β(m) (2-dim subspace
  span{e_a, e_b} and E = {x : (b − a)x ∈ I}, I an arc). The "Sidon" column at m = 1/4 has 2.6–2.8·10⁻² > β(1/4) = 2.49·10⁻² for
  p ≥ 17. Periodized arcs {x : dx mod 1 ∈ [0, m]} (d a difference of S) give, exactly: Sidon sets 5.86·10⁻³ (p ≥ 17), 1.27·10⁻²
  (p = 11, 13), 2.05·10⁻² (p = 7), versus 2.2–2.8·10⁻² in the table; with the paper's own grid code and descent, A_p ∪ (A_p + 1)
  reaches 7.3·10⁻⁵ (p = 17, 19, 31; = the four-term progression value) and 4.5–8.6·10⁻⁴ (other p), versus 3.0–5.7·10⁻³ in the
  table; at m = 1/2, A_p ∪ (A_p + 1) reaches 1.13·10⁻² (p = 17, 19, 31) versus the stated range [0.028, 0.054]. The sentence "The
  values for A_p ∪ (A_p+1) increase slowly with p" is an artifact of the search. (`/tmp/audit1/sidon_beta.py`,
  `/tmp/audit1/periodized_check.py`.)

## Item 2 — my own derivation of Remarks 6.2–6.3 (written BEFORE reading Section 6 of the paper)

At this point I had read only the statement of Theorem 1.6 (lines 124–126: σ_ess(T_E) ⊂ [μ(E) − s(E), μ(E) + s(E)],
s(E) = sup_{r≠0} |χ̂_E(r)|, and ‖X_E‖_ess ≤ s(E)) and line 128 ("In general the interval cannot be shortened").

**Claim D1.** Let Λ1 = {4^j : j ≥ 0}, Λ2 = Λ1 + 1, Λ = Λ1 ∪ Λ2, and E ⊂ T measurable with 0 < μ(E) = μ < 1. Put c = χ̂_E(1).
Then σ_ess(T_E) = {μ − |c|, μ + |c|} and ‖X_E‖_ess = |c|. If E is an arc of length m ∈ (0, 1), then |c| = s(E) = sin(πm)/π, so
σ_ess(T_E) = {m − sin(πm)/π, m + sin(πm)/π}: both endpoints of the interval of Theorem 1.6 belong to σ_ess(T_E) (so the interval
is the convex hull of σ_ess and cannot be shortened at either end), and μ − s(E) = m − sin(πm)/π equals the lower bound of
Theorem 1.6 (equality in the bathtub bound of Lemma 2.3).

*Proof.* (i) Λ1 ∩ Λ2 = ∅ (4^j + 1 is 2 or odd > 1, 4^k is 1 or even). R(Λ1) = R(Λ2) = 1 (base-4 digits: 4^j − 4^k, j ≠ k,
determines (j, k)). (ii) Orthonormal basis e_{4^j}, e_{4^j+1}; the matrix of T_E is G_{λ,λ'} = ⟨T_E e_{λ'}, e_λ⟩ = χ̂_E(λ − λ').
Group the basis into the 2-dimensional blocks H_j = span{e_{4^j}, e_{4^j+1}}. Within H_j the matrix is [[μ, c̄], [c, μ]]
(eigenvalues μ ± |c|). Let B be the block-diagonal part and K = T_E − B. The entries of K are χ̂_E(4^j − 4^k + ε) with j ≠ k,
ε = a − b ∈ {−1, 0, 1} (a, b ∈ {0, 1}; ε = 0 occurs twice). Since 4^j − 4^k is a nonzero multiple of 3 and these numbers are
distinct for distinct ordered pairs (j, k), the integers 4^j − 4^k + ε (j ≠ k, ε ∈ {−1,0,1}) are pairwise distinct and nonzero
(the residue mod 3 recovers ε). Hence ‖K‖²_HS ≤ 2 Σ_{r≠0} |χ̂_E(r)|² = 2(μ − μ²) < ∞: K is Hilbert–Schmidt and self-adjoint.
(iii) B has the two eigenvalues μ ± |c|, each of infinite multiplicity (if c ≠ 0; B = μ·I if c = 0), so σ_ess(B) = {μ ± |c|},
and by Weyl's theorem σ_ess(T_E) = σ_ess(B + K) = σ_ess(B). (iv) X_E: its matrix entries are ⟨X_E e_{4^k}, e_{4^j+1}⟩ =
χ̂_E(4^j − 4^k + 1); the part j = k equals c·U with U e_{4^j} = e_{4^j+1} unitary L²_{Λ1} → L²_{Λ2}; the rest is Hilbert–Schmidt
(same count). So ‖X_E‖_ess = |c|. (v) Arc E = [a, a + m]: |χ̂_E(r)| = |sin(πrm)|/(π|r|) ≤ sin(πm)/π because
|sin(rθ)| ≤ |r|·|sin θ| for r ∈ Z (induction: |sin((n+1)θ)| ≤ |sin nθ| + |sin θ|); alternatively Lemma 2.3(a). So
s(E) = |c| = sin(πm)/π. ∎

**Claim D2 (every E, not only arcs).** If 0 < μ(E) < 1, then s(E) > 0 is attained at some r0 ≠ 0 (Riemann–Lebesgue), and the same
argument with Λ2 = (Λ1 + r0) ∖ Λ1 (at most one point removed, since 4^j + r0 = 4^k has at most one solution) gives
σ_ess(T_E) = {μ − s(E), μ + s(E)}: entries of K are χ̂_E(4^j − 4^k + ε r0), each integer r has at most 3 representations
(one per ε, by the Sidon property) and each occurs at most twice in the matrix, so ‖K‖²_HS ≤ 6 Σ |χ̂_E(r)|² < ∞. So for every E the
interval [μ − s, μ + s] is the convex hull of σ_ess(T_E) for some union of two Sidon sets (R = 1); the bound of Theorem 1.6 is
sharp for every E, not only for arcs.

**Remarks.** μ + s(E) ≤ μ + sin(πμ)/π ≤ 1 (the function μ + sin(πμ)/π is increasing on [0, 1] with value 1 at μ = 1), so the
form [μ − s, min(1, μ + s)] of the blind reconstruction (B5) is the same interval. Since σ_ess ⊂ σ, for an arc
min σ(T_E) ≤ m − sin(πm)/π, i.e. C(E, Λ1 ∪ Λ2) ≥ 1/β(m) ≥ 6/(π²m³)·(1 + O(m²)) for this union of two Sidon sets
(compare Φ_R(m) ≥ 1/m from f = e_λ). The essential spectrum is a two-point set here; Theorem 1.6 claims only containment in the
interval, and "cannot be shortened" is correct in the sense that both endpoints are attained.

**Numerics** (`/tmp/audit1/sharp.py`; exact Fourier coefficients of arcs, Λ1 = {4^j : 0 ≤ j < 18}, Λ2 = Λ1 + 1, 36 frequencies,
m ∈ {0.05, 0.1, 0.25, 0.5, 0.75, 0.9}): s(E) = |χ̂_E(1)| = sin(πm)/π to 6 digits (s computed over 1 ≤ r < 4000); the compression
to the 6 highest blocks has eigenvalues m ± sin(πm)/π to 6 digits (e.g. m = 1/4: 0.024921 and 0.475079, six times each);
the full 36 × 36 matrix has 13–18 eigenvalues within 10⁻³ of each endpoint and a few outliers (finite rank), e.g. min eigenvalue
0.073276 < 0.181690 = 1/2 − 1/π at m = 1/2. Two antipodal arcs [0, 0.1] ∪ [0.5, 0.6]: χ̂_E(1) = 0 < s(E) = |χ̂_E(2)| = 0.1871, so
for unions of arcs Λ2 = Λ1 + 1 gives σ_ess = {μ} — one arc is needed for Λ2 = Λ1 + 1, while D2 covers every E with a shift r0
adapted to E.
