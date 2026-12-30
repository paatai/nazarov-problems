Curated by Paata Ivanisvili

# STATUS: paper/reflectionless-near-planes-2

**Status: DRAFT, paper audit pending**

"Reflectionless measures near planes II: a Liouville theorem". **Version 1.0**, 30 December 2026, 11:12 PT. Problems N041, N045 (both stay PARTIAL; no new pair (s,d) is settled). Target `targets/riesz-near-planes`, Part 3. Continuation of `paper/reflectionless-near-planes` (cited as [I]; the numbers refer to its version 1.0, main.tex md5 27d3f4fc45f67134788596640769d00f).

| | |
|---|---|
| Pages | 15, 12 references, `amsart` |
| `main.tex` | md5 `61d810e54cd24e778b27b1b9a13aa77c` |
| Build | `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no undefined references, no overfull boxes |
| Source of the proof | `targets/riesz-near-planes/blind_reconstruction_K.md` (final version, 10:47 PT; PROVED at level 1). The integrator read it line by line while writing; it has had **no hostile audit**. The proof of the constructor, `constructor_K_v2.md`, is a different one; it has the hostile audit (VALID WITH FIXES, all built in) |

**What is new.** Theorem 1.1: if a reflectionless measure with ν(B(x,r)) ≤ Λr^s, s not an integer, is close to a ⌈s⌉-plane at one place and scale, it is close to ⌈s⌉-planes at all points of its support nearby and at all smaller scales. Corollary 1.2: decay of the density at all these points. Theorem 1.3: a theorem of Liouville type for limits of such measures on ℝ^k, k = ⌈s⌉. Theorem 1.4: these limits have densities in L³_loc. Corollary 1.5: random reflectionless measures that are not recurrent do not look like planes from far away. Tool: a frequency function that is averaged over its centres.

**What stays open** (Section 1.3): the question of Jaye and Nazarov for all pairs (s,d) for which it was open; the points near which ν is not close to a plane at any scale; a continuous density near ⌈s⌉-planes (not claimed); integers s.

## For the paper auditors: points to attack first
1. Lemmas 3.1 to 3.3: Theorem N at light points; the constants do not depend on the point z and on the step i.
2. Lemma 4.1(b): if all mass escapes to infinity, the vectors b_j tend to 0. Lemma 4.2: compactness; lower bounds in (c).
3. (5.3) to (5.5): antisymmetry, the error C/R, derivatives under the integral.
4. Lemma 5.1: choice of the centres (5.6), σ_* = 0, homogeneity about all points of the support, the case β = 1.
5. Proposition 5.2 and **Theorem 1.4**: the by-product of the source, with the weight and the constant written out by the integrator; read by nobody else.
6. Lemma 5.3: the limits r → 0 and r → ∞.
7. Lemma 6.1: holes of the support (n3), (a), (c), and the compactness argument in (d).
8. Lemma 7.1: Fubini's theorem in (c), the sum in (d), the limit in (e).
9. Lemma 8.1: all powers; (t2), (t4); the terms β_1, β_2, β_3.
10. **Corollary 1.5**: text of the integrator; the statement has the hostile audit (Corollary K2 there), it was not given to the blind reader.
11. What is quoted from [I]: Lemma 2.1(c) (convergence of the vectors c_j is in the proof there), Lemma 2.4 (centre 0 in place of a subcube), formulas (4.4) to (4.6).
12. Section 1.3: credits, and whether the averaged frequency or Theorem 1.4 is known.
