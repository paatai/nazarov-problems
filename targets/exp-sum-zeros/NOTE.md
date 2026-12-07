# exp-sum-zeros — P004-Q1 / P005-Q2 (problem sheet N125): locked note

Written 2026-12-06 by the note-writer from local files only: `catalog/papers/P004.md`, `catalog/papers/P005.md`,
`catalog/openness/E1_uncertainty.md` (block P004-Q1 / P005-Q2), `problems/N125-*/problem.tex`, and Nazarov's archived English
draft of P005 (AMS-TeX, 5506 lines, kept outside the repository; line numbers below refer to it). Items quoted from the openness
check (Hayman, Tijdeman, Khovanskii–Yakovenko) were **not** re-verified against the original papers; they are marked "(as quoted)".

## 1. Source (verbatim)

F. L. Nazarov, *К теоремам Турана, Амрейна–Бертье и Зигмунда*, Zap. Nauchn. Sem. POMI 201 (1992), 117–123; Engl. transl.
J. Math. Sci. (N.Y.) 78 (1996), no. 2, 195–198, DOI 10.1007/BF02366034. No arXiv version. **Problem 1, p. 120** (motivated at the
end of p. 119):

> ПРОБЛЕМА 1. Существует ли абсолютная постоянная $\delta>0$, такая что никакой экспоненциальный полином
> $p(z)=\sum_{k=1}^n c_ke^{i\lambda_kz}$ с показателями $\lambda_j\in\mathbb C$, $|\lambda_j|\le1$ не может иметь $l+n-1$ нулей в
> круге радиуса $\delta l$ ни при каком $l\in\mathbb N$?
> Насколько я понимаю, это неясно даже при $l=1$. Лемма Турана в сочетании с неравенством Иенсена позволяет увидеть лишь, что в
> любом круге радиуса $l$ не более $A(l+n-1)$ нулей, а это приводит к лишнему постоянному множителю в показателе степени.

Translation: "PROBLEM 1. Does there exist an absolute constant δ > 0 such that no exponential polynomial
p(z) = Σ_{k=1}^n c_k e^{iλ_k z} with exponents λ_j ∈ ℂ, |λ_j| ≤ 1, can have l+n−1 zeros in a disc of radius δl, for any l ∈ ℕ?
As far as I understand, this is unclear even for l = 1. Turán's lemma combined with Jensen's inequality only shows that every disc
of radius l contains at most A(l+n−1) zeros, and this leads to a superfluous constant factor in the exponent."

Same question in F. L. Nazarov, *Local estimates for exponential polynomials and their applications to inequalities of the
uncertainty principle type*, Algebra i Analiz 5:4 (1993) 3–66 (St. Petersburg Math. J. 5 (1994) 663–717), §4.1, proof sketch of
Proposition 4.1, just before Lemma 4.3 (draft lines 4773–4792): for p̃(z) = Σ c_k e^{λ̃_k z}, |λ̃_k| ≤ n−1, "I do not know whether in
our case one can prove the inequality |z − z_j| ≥ γ (j−(n−1))/(n−1) with some universal constant γ > 0" (z_j = zeros ordered by
distance to z).

## 2. Precise statement

Notation. 𝓔_n = {p(z) = Σ_{k=1}^n c_k e^{iλ_k z} ≢ 0 : c_k ∈ ℂ, λ_k ∈ ℂ, |λ_k| ≤ 1}. N_p(D) = number of zeros of p in the **open**
disc D, with multiplicity. D(z_0, r) = {|z − z_0| < r}.

**(P)** Is there an absolute δ > 0 with N_p(D) ≤ l + n − 2 for all n, l ∈ ℕ, all p ∈ 𝓔_n and all discs D of radius δl?

**(P′)** (equivalent, same δ) N_p(D(z_0, r)) ≤ (n−1) + r/δ for all n, p ∈ 𝓔_n, z_0 ∈ ℂ, r > 0.
(P ⇒ P′: take l = ⌈r/δ⌉. P′ with δ′ ⇒ P with any δ < δ′, since N is an integer.)

Interpretation fixed: zeros with multiplicity; open discs (closed discs change δ only by an arbitrarily small factor); frequencies
may repeat (merging repeated frequencies lowers n, so WLOG distinct and all c_k ≠ 0). Invariances: translation z ↦ z + z_0
(c_k ↦ c_k e^{iλ_k z_0}); rotation z ↦ e^{iθ}z; multiplication by e^{iμz} (shifts all λ_k by μ, same zeros). Hence only the
**shape of the spectrum up to translation** matters: the hypothesis |λ_k| ≤ 1 may be replaced by "Λ lies in some closed disc of radius
1" (any Λ of diameter ≤ 2 lies in a disc of radius 2/√3 by Jung's theorem). Scaling: if |λ_k| ≤ Δ the claim reads
N ≤ (n−1) + Δr/δ.

## 3. Known results (exact constants)

- **Turán + Jensen** (P004 p. 120): ≤ A(l+n−1) zeros in every disc of radius l.
- **Turán's lemma for intervals, complex exponents** (Turán 1953; P005 §1.1, eq. (1.2), and §4.1 draft lines 4590–4598): for
  p(t) = Σ_{k=1}^n c_k e^{λ_k t}, λ_k ∈ ℂ, intervals J ⊂ I ⊂ ℝ: sup_I|p| ≤ e^{|I| max|Re λ_k|} (4e|I|/|J|)^{n−1} sup_J|p|.
  P005 Theorem I: the same with an absolute A for measurable E ⊂ I in place of J.
- **P005 Lemma 4.2** (draft 4632–4683): if λ = max|λ_k|, every disc of radius r has ≤ 4(n−1) + 7λr zeros. The proof gives, for
  every R > r, N ≤ [(n−1) log(4e(R+r)/(2r)) + λ(R+r)] / log((R²+r²)/(2rR)) (Turán on segments + Blaschke factors), then R = 6r.
- **P005 Lemma 1.3 (Langer)**: real frequencies 0 = λ_1 < … < λ_n = λ: an open vertical strip of width Δ contains ≤ (n−1) + λΔ/(2π)
  zeros. Hence for **collinear** spectra (after rotation and shift) of spread ≤ 2: N_p(D(z_0,r)) ≤ (n−1) + 2r/π, i.e. (P′) with
  δ = π/2.
- **l = 1 (as quoted)**: W. K. Hayman, Pacific J. Math. 44 (1973) 117–137, Thm 7: at most n−1 zeros in
  |z − z_0| < Δ^{−1} max{0.025, 0.15 n^{−1/2}}, Δ = max|λ_k|. So (P) holds for l = 1 with δ = 0.025.
- **Large discs (as quoted)**: R. Tijdeman, Indag. Math. 33 (1971) 1–7: ≤ 3(n−1) + 4RΔ zeros in a disc of radius R. Hence (P)
  holds for l ≥ (2n−1)/(1−4δ) (δ < 1/4).
- **Path length (as quoted)**: A. Khovanskii, S. Yakovenko, J. Dynam. Control Systems 2 (1996) 103–123, Thm 2: in a bounded convex U,
  ≤ (n−1) + (1/π) ℓ(Λ) diam U zeros, ℓ(Λ) = length of the shortest polygonal path through Λ. For a disc:
  N ≤ (n−1) + (2r/π)ℓ(Λ) < (n−1) + 8(√n+1) r. So (P′) holds with absolute δ whenever ℓ(Λ) = O(1), and with δ ≍ n^{−1/2} always.
- **Consequence for fixed n**: Hayman (δ = 0.025) for discs of radius ≤ 0.025 plus Tijdeman for l ≥ 4n gives (P) with δ_n ≍ 1/n;
  Khovanskii–Yakovenko gives δ_n ≍ n^{−1/2}. **So the problem is only about uniformity in n.**
- Best known bound now (combining): N_p(D(z_0,r)) ≤ min{3(n−1)+4r, (n−1)+(2r/π)ℓ(Λ), 4(n−1)+7r}, and ≤ n−1 if r ≤ 0.025.

## 4. Case split

1. l = 1 — settled (Hayman, as quoted).
2. l ≥ Cn — settled (Tijdeman, as quoted).
3. **2 ≤ l < Cn with spread spectrum (ℓ(Λ) ≫ 1) — open.** This is the whole problem. Sub-questions:
   (a) weakened coefficient: N ≤ (1+ε)(n−1) + C_ε r (tractable; see ledger); N ≤ (n−1) + o(n) + O(r) for r = O(1);
   (b) l = 2: no p ∈ 𝓔_n with n+1 zeros in a disc of radius 2δ;
   (c) special spectra: collinear (Langer), bounded path length (KY), lattice/grid spectra (test case for counterexamples);
   (d) a counterexample would need (n−1)+K zeros in a disc of radius r with K/r → ∞; by the (1+ε) bound necessarily
       K = o(n) when r = O(1).

## 5. Forbidden / false routes

- **Jensen/Blaschke + any Turán-type ratio bound alone**: gives coefficient log(c·R/r)/log(R/(2r)) > 1 in front of n−1 for every
  finite R/r; letting R/r → ∞ costs e^{O(R)}. Best possible output of this route is (n−1)(1 + O(1/log(R/r))) + O(R/log(R/r)), never
  (n−1) + O(r) uniformly. (Even a sharp Bernstein–Walsh-type disc inequality with constant 1 does not remove the Blaschke loss.)
- **Langer's argument on segments for complex spectra**: Im(ξ̄ p) on a segment is a real sum of 2n exponentials (pairs λ, λ̄ after
  rotation), so each side costs ~2n; no direction makes all frequencies real unless Λ is collinear.
- **Products** p = q_1 q_2: term counts multiply (up to cancellations on lattices), zero counts add; products never beat n−1+O(r).
- **Concentrating zeros at one point**: a nonzero p ∈ 𝓔_n has every zero of multiplicity ≤ n−1 (Vandermonde); extremal examples must
  spread zeros.

## 6. Claims ledger

| id | claim | status |
|----|-------|--------|
| L1 | n = 2: N_p(D(z_0,r)) ≤ 1 + ⌊2r/π⌋·[exact form in constructor_A]; (P) holds for n = 2 with any δ ≤ π/2 | [to prove] |
| L2 | (1+ε)-form: N ≤ (1+ε)(n−1) + C(ε) r with explicit C(ε), via Turán + Blaschke (immediate from the proof of P005 Lemma 4.2; not new) | [to prove] |
| L3 | Optimized Jensen form: N ≤ (n−1) + O(n / log(2+n/r)) + O(r) | [to prove] |
| L4 | Structure lemma(s) toward l = 2 / smallest missing lemma | [to prove] |
| L5 | Numerics: minimal radius r_l(Λ) of a disc carrying n−1+l zeros for grid / random / circle spectra; does r_l/l stay bounded below? | [to compute] |

(Constructor A records proofs in `constructor_A.md`; statuses here are updated by the coordinator.)

## 7. Pointers to constructor_A.md (added by the note-writer at saves 7–8; the ledger statuses above are unchanged)

- L1 → A1 (exact count for n = 2: N = ⌈2r/π⌉ is attained, (P) iff δ ≤ π/2).
- L2, L3 → A4 (explicit (1+ε) form; with ε = 1: N ≤ 2(n−1) + 10.3 r).
- L4 → A5 (HCIZ criterion), A6′ and A6s (an (n−1)-fold zero at a: no other zero in D(a, 1/e), in D(a, 0.29√n) for n ≥ 64, in
  D(a, n/40) for n ≥ 120), A6u (ℓ¹ criterion, no citation), A6/A7 (RMS versions, using the concentration inequality
  of Meckes–Meckes 2013, Cor. 17, checked in arXiv:1210.2681; A6 gives ≤ n−1 zeros in every disc of radius 0.26, i.e.
  l = 1 of (P) with δ = 0.26 instead of Hayman's 0.025), A9 (the smallest missing lemma). This sharpens §5, last item:
  concentrating zeros is not only bounded by multiplicity n−1 but repels all other zeros to distance ≍ n.
- L5 → A8 (partial: LP certificates, first-zero computations, forced-zero counts for prescribed zero sets, and the l = 1
  radius ρ_n for n ≤ 4: π/2, ≤ 1.850, ≤ 2.226; r_l for l ≥ 2 was not computed).
- Hayman's Theorem 7 (quoted in §3) was checked by constructor A against the text of the paper (kept outside the repository):
  "at most n−1 zeros in |z − z_0| < Δ^{−1} max{0.025, 0.15 n^{−1/2}}" is as stated there.
