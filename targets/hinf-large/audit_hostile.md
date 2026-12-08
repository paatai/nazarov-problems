STATUS (2026-12-08 01:15 UTC): IN PROGRESS — hostile audit (with literature check) of `constructor_A.md` (pass 1, version
stamped 2026-12-08 01:35 UTC). Line-by-line check of §1–§4 done: no fatal error found. Independent numerics and the
literature check are running. Interim verdict on the main claims: VALID WITH (minor) FIXES (to be confirmed).

# Hostile audit — hinf-large (N140 / P014-Q2)

## Interim notes (will be replaced by the final report)

- Source quotes in NOTE §1 checked against `coe.tex` (L34–53, L58–68, L289–314, L325–370, L888–897): verbatim and correctly
  located. Kislyakov's zbMATH review of the paper (Zbl 0908.42002) states the theorem with complex ψ_j and the pairing
  ∫ f \bar ψ_j dμ, which supports reading A2.
- Verreault's survey (version of Oct. 2025 in /tmp): §5.3 discusses Nazarov's theorem but does not mention the H^∞ question at
  all. It is silent, it does not list the question as open.
- Lemmas 1.1, 1.2, 2.1, 2.2, 3.2–3.7, Theorem 3.1, Cor. 3.8, Cor. 3.10 and Theorem 4.4 were re-derived line by line. Every
  inequality and constant was checked, and none failed.
- New observation: the chain Lemma 3.5 + 3.6 + 3.7 (lower bound for Q(ψ,V) = min_κ ∫|ψ+κ|²/(1+V²) using only A(u_i) ≤ c₂) is
  sharp up to a log factor. For ψ the normalized Szegő kernel at r and V a wide spike, Q ≍ β⁴ log²(1/β). This contradicts the
  reading of §6.2 ("consistent with Q ≳ β²"). It does not affect validity. Numerical confirmation pending.
