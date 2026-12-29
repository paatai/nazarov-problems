Curated by Paata Ivanisvili

# N033, second reader: the constant c is determined (29 December 2026)

**Verdict: CONFIRMED.** Theorem 1 of the text determines the constant c of N033. I found no gap. The first reader's report is `sweep_2026_12_29/check_N033.md`; my reading and my programs do not use it.

**Text.** Lluis Eriksson, *The sharp Gaussian comparison constant for dyadic martingales with bounded square function*, ARR-2026-2M2WDV9TGY8A4SVH, version 1 of 26 December 2026 (deposited 21:58 UTC), 15 pages, https://airr.science/papers/ARR-2026-2M2WDV9TGY8A4SVH/ . Working paper, not refereed; automated assistance disclosed by the author.

## What is proved

Notation: Q = normal tail, φ = its density, s = √3, M(a,b) = (a+b)/√(4+(b−a)²), 𝔹 = the dyadic distribution function of the source (Nazarov, Vasyunin, Volberg), in the source 𝔹 = c·Φ on [√3,∞) with the unnormalized integral Φ = √(2π)·Q.

F₀ = Q, F_{n+1}(a) = min_b {2F_n(M(a,b)) − Q(b)} for 1 ≤ a < s (b in an explicit interval beyond s, or all b ≥ s, with the same minimum), F_{n+1} = Q on [s,∞). Then 0 ≤ F_n − F ≤ 16^{−n}(s−a)⁵ for the limit F, and

c = 1/(2√(2π)·F(1)) = 1.2861124774389389977721573…, equivalently 𝔹 = C·Q on [√3,∞) with C = 1/(2F(1)) = 3.223805900304169219804067605349188657847282217…

This is an exact characterization (fixed point of an explicit contraction), not a closed form. The source says that the exact value of c is unknown; our sheet asked for "a closed form, or a characterization from which it can be computed exactly". The question is settled in the second sense.

## The proof, step by step

1. *Lemma 2* (𝔹/Q is nondecreasing on [0,∞), constant from s on). The second half: put H = 𝔹 on (−∞,s], H = 𝔹(s)Q/Q(s) beyond. By the first half H ≤ 𝔹 everywhere and H ≤ (𝔹(s)/Q(s))Q on [0,∞). For a parent x ≥ s both children are positive and Q(a)+Q(b) ≤ 2Q(x); for x < s the inequality for 𝔹 is enough. So H is a majorant and equals 𝔹. Right.
2. *Lemma 4.* With α = ∂m/∂a, β = ∂m/∂b, L = log(−F_n′/φ): F_{n+1}′(a) = −2αφ(m)e^{L(m)}, so L_{n+1} = P + L(m); b′ = −T_a/T_b with T = R + L(m), T_a = (U/V)(P_b + L′(m)β), T_b = R_b + L′(m)β, which gives (13). With g = L′(m)/t³ ≤ (5/2)k³ ≤ 5/16 the bounds of Lemma 3 give 17/25 ≤ L_{n+1}′/t³ ≤ A + 5/16 + (35/16 − A) = 5/2. Uniqueness of the minimum: T > 0 for z ∈ [1/2, z₋], T < 0 at z₊ and beyond while V > 0, and for V ≤ 0 the derivative of the objective is ≥ φ(b) > 0. Right.
3. *Contraction.* s − m ≤ t/2 gives the factor 2·2^{−5} = 1/16. Right.
4. *(16)*, two children below s: the derivative in a of 2F_n(m) − F_n(a) − F_n(b) is φ(a)(e^{L_n(a)} − e^{P+L_n(m)}) ≤ 0 because L_n(m) − L_n(a) ≥ (17/100)t⁴(1−k⁴). Right.
5. *Lemma 5* (D = 1/(1+x₊²) up to 1 and c_*F beyond is a majorant). m ≤ 1: H ≤ D. m > 1, a ≥ 1: (15), (16), and for a ≥ s the Gaussian inequality up to h = 1/a, then monotonicity. 0 < a ≤ 7/10: with x = a², y = ab − 1 one has 4x²/(3(1+y)⁴) = 4/(3b⁴) ≥ f_n(b); the maximum of b⁴Q(b) satisfies b⁴ − b² − 8 ≤ 0, so b < 1.84, and (10/3)·(8/5)/4 = 4/3. 7/10 ≤ a < 1: monotone in a at fixed b, endpoint a = 1. Right.
6. *Theorem 1.* 𝔹 ≤ C·Q on [1,∞) and the inequality 𝔹(a) ≤ 2𝔹(m) − C·Q(b) for b ≥ s give 𝔹 ≤ C·F_n for all n, so ½ = 𝔹(1) ≤ C·F(1). Lemma 5 gives 𝔹(s) ≤ Q(s)/(2F(1)). Both together: C = 1/(2F(1)). Right. The computer-assisted identity of the source on [0,1] is not used.

## Computations (program `code_deep_check_N033_B/check_B.py`, ordinary arithmetic with 45 digits)

- Value iteration with a Chebyshev interpolant of degree 47 for (Q−F)/(s−x)⁵, no control taken from the text: after 22 steps C = 3.2238059003041692198040676, c = 1.2861124774389389977721573. All digits agree with the text and with the bounds 1.286112477243 ≤ c ≤ 1.286114748407 of our sheet.
- All inequalities of Lemma 3 hold on a grid of 60 × 61 points with room to spare (smallest margins: 0.0083 for β ≤ ½, 0.038 for A ≥ 17/25, 0.098 for the bound of W, 0.168 for (8), 0.0047·t⁴ in part 2, 0.023·t⁴ and 0.026·t⁴ in part 3).
- The function H of Lemma 5 satisfies 2H(x) ≥ H(a) + H(b) on 20000 random triples; (16) holds as well.

The exact polynomial tests of Section 6 were redone by the first reader (exact rational arithmetic), not by me.
