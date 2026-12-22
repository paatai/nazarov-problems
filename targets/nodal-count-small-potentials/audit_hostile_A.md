Curated by Paata Ivanisvili

# Hostile audit A: nodal domains of eigenfunctions of −Δ+V on the round sphere (N092, reading (ii), small potentials)

SECOND VERSION (work in progress), Monday 21 December 2026, 22:30 PT. Audited file: `constructor_A.md`, md5 ee921ffc85f9fb4c0fa217471ccc6c5e.

## Verdict table (preliminary)

| Claim | Verdict so far |
|---|---|
| Lemmas 3.1, 4.1–4.4, Prop. 4.5 | correct (line by line) |
| Lemmas 5.2, 5.3, 6.1, Prop. 6.2, Cor. 6.3 | correct (line by line); amplitude law (6.2) confirmed numerically to about 2% |
| Lemmas 7.1–7.3, Theorem A | correct |
| Lemmas 8.1–8.3 | correct; (8.1)–(8.3) and goodness on K×J confirmed by independent code |
| Theorem 1 | VALID (preliminary) |
| Corollary 2 | VALID (preliminary) |
| Status of N092 | PARTIAL: reading (ii) for small potentials negative; metrics open; "some portion of them" (2020 version of the question) not decided |
| Novelty | theorem new as far as I can tell; the mechanism "two waves of unequal amplitude have no closed nodal line" is NOT new (Kurlberg–Wigman, Adv. Math. 330 (2018), Lemma 6.1): credit required |

Findings that must go into the final version: (1) later versions of the question by the same authors (2010 slides: "small (random) potential"; 2012 lecture notes, Question 8; 2020 slides, Question 4: "Do they (or at least some portion of them) behave similarly to random spherical harmonics?"); (2) credit to Kurlberg–Wigman, Rivière, Eswarathasan–Kolokolnikov; (3) Remark 9.4: the counts are too low for eigenfunctions that are odd in a coordinate (exact crossings on the coordinate planes).

Numerics (own code, `code_audit_A/`): V = x2²+2x3²−2x1⁴, shifts slightly above the saddle value of the average: mean D/n² = 0.063, 0.031, 0.017, 0.009 at n = 40, 80, 160, 320 (D/n about 2.5–2.8); same for the full operator with t = 1 and t = 5. Potential without symmetries (V_eps + 0.1 W): 0.019, 0.007, about 0.002 at n = 40, 80, 160.
