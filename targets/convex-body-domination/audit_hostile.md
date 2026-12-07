**STATUS (2026-12-07 15:40 UTC): IN PROGRESS — all proofs read line by line, no fatal error found so far; literature search essentially done (see below); independent numerics running in `code_audit/`; final verdicts pending.**

# Hostile audit (with literature check) — target convex-body-domination (N032 = P114-Q3)

Audited version: `constructor_A.md` as of 2026-12-07 15:12 UTC (33552 bytes). Sources checked: P114 TeX (`data/src/P114/main.tex`),
Hytönen arXiv:2301.00617 (TeX), Laukkarinen–Lorist arXiv:2608.24802 (TeX), both downloaded to `/tmp/cbd_host/`.

## Working notes (to be condensed)

* §1: Prop 1.1, 1.2 checked (Gautschi, John, c_n formula, degenerate case). The sentence "the factor n is sharp up to constants in
  general" after Prop 1.2 is unproved (the quoted example gives only √n); it is a side remark.
* §2: Lemmas 2.1–2.6, Prop 2.7, Lemma 2.8 (sibling shift: S f_k = g_k verified; S = 2S', S' a complexity-1 big Haar shift in the
  sense of P114 §3.3, hence scalar sparse bounds with absolute constants via P114 Thm 3.7 after splitting into 2 one-separated
  pieces), Lemma 2.9 (Fourier coefficients, χ(m), Taylor decay constant 1/(32π(|j|−1)^3), boundary count) all re-derived by hand.
* §3: Hytönen's numbering: Example 5.10 = "Banach space-valued Calderón–Zygmund operators" (correctly cited). Lemma 3.1, Thm 3.2,
  Thm 3.3 re-derived (John step, ℓ-position step, polar inclusion A^{-T}L ⊂ t(AK)°, M*((AK)°) = M(AK), degenerate case,
  iteration, remainder → 0). (CZ1): "T^* weak (1,1) by Cotlar's inequality" needs the M_δ form of Cotlar (or a direct CZ
  decomposition); n-independence is correct (ℓ²_n-valued CZ theory with operator-norm kernel bounds).
* §4: (H6) as formulated (fixed dyadic lattice, S ⊂ D(Q)) FAILS for the Hilbert transform already for n = 1
  (f = 1_[1/2−δ,1/2), v = 1_[1/2,1/2+δ), Q = [0,1): left side (2 log 2/π)δ, right side ≤ C'δ²). Theorem 4.1 itself (conditional)
  re-derived: correct (LL randomization: on each stopping cube one of m_ω, n_ω vanishes).
* §5: Prop 5.1 correct; side remark omits hypothesis (iii) of P114 Lemma 3.2.
* Citation: arXiv:2003.02233 (Math. Z. 301 (2022)) is by Lorist and Nieraeth, not by Nieraeth alone.

## Literature log (queries and results so far)

* OpenAlex `filter=cites:W2577805260` (P114; 93 citing works listed, 2017–2026) and `cites:W4383558677` (Hytönen JMAA; 9 citing
  works): titles screened; candidates opened below.
* Hytönen arXiv:2301.00617: n^{3/2} lifting (Lemma 4.1), localization at ε_n = nε (Cor. 5.4); no lower bounds.
* Laukkarinen–Lorist arXiv:2608.24802: n^{1+1/r+1/s} (Thm A); Auerbach lifting presented as sharper than Hytönen's Lemma 4.1;
  no lower bounds or sharpness claims in n.
* Laukkarinen arXiv:2311.10442 (JFAA 2025) and arXiv:2411.02078 (JMAA 2025): constants n^{3/2+1/p_1+1/p_2}, "≲_{d,n}".
* Cruz-Uribe–Isralowitz–Moen–Pott–Rivera-Ríos arXiv:1905.06436 (Rev. Mat. Iberoam. 2020) Thm 2.2 and Isralowitz–Pott–Rivera-Ríos
  arXiv:1905.13684 (JGA 2021) Thm 3: c_{d,n} unspecified, hypotheses on the scalar T and M_T (coordinatewise NPTV route).
* Cruz-Uribe–Laukkarinen–Moen arXiv:2607.18175; Claro–Muller–Nowak–Perini–Rivera-Ríos (Rend. Circ. Mat. Palermo 2026); Kakaroumpas–
  Nguyen–Vardakis (Math. Ann. 2026, arXiv:2404.02246); Isralowitz–Rivera-Ríos–Sáez-Rivas arXiv:2603.09628; Nieraeth (Math. Ann.
  2025, arXiv:2408.14666); Muller–Rivera-Ríos arXiv:2103.13345; an unrefereed 2026 preprint arXiv:2610.40820 ("sharp" there refers to
  the (r,s)-range, not to n); arXiv:2610.29118 (asks for the sharp d-dependence of matrix-weighted constants, open): all use John +
  coordinatewise stopping, constants depending on n unspecified or polynomial ≥ n^{3/2}; none tracks n below n², none gives a lower
  bound in n.
* Matrix-weight lower bounds (Domelevo–Petermichl–Treil–Volberg arXiv:2402.06961; arXiv:2605.19637; arXiv:2609.33560) concern the
  exponent of [W]_{A_2}, not the vector dimension.
* MM*-estimate: classical (Figiel–Tomczak-Jaegermann, Lewis, Pisier), M(TK)M*(TK) ≤ C log n; the 2026 mean-width result of
  Paouris–Pathak (inf_T M*(TK)/vr(TK) ≲ √log n) does not improve the MM*-product, so it does not sharpen Thm 3.3.
