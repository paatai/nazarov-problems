Curated by Paata Ivanisvili

# N121, the plane (d = 2): all 40 entries (ten pairs of five centres, four sizes)

Written 29 December 2026 by the auditor (source: sheet `problems/N121-*/problem.tex`, Theorem t:tab with d = 2, and the audit records named there). g = c(K) centroid, b = c(∂K) boundary centroid, s Steiner point, i incentre (any), o circumcentre; w = width in a fixed direction u (then |⟨X−Y,u⟩| is meant), D diameter, w̄ mean width (= perimeter/π), R circumradius. "strict" = never attained; "attained" = equality for the body named. Folders without path are in `targets/`.
Status words: **V2** = verified (hostile audit and blind reconstruction), LIT = theorem of the literature (proof not redone here unless said), **A1** = audited once, second check see note. (Updated 29 December 2026, 23:08 PT, after audit 2.)

| Pair | Size | Sharp constant | Extremal bodies | Proved in | Status |
|---|---|---|---|---|---|
| g, b | w | 1/6 | strict; thin triangles | Nazarov–Ryabogin–Yaskin 2025 | LIT; own proof of all d in `centroid-circumcentre-2`, Thm 2: V2 |
| g, b | D | 1/6 | strict; thin isosceles triangles | the same | LIT; V2 (Thm 3 there) |
| g, b | w̄ | π/12 = 0.261799 | strict; the same | consequence (2D ≤ perimeter); `centroid-circumcentre-2`, Thm 3; `centers-mean-width`, A1 | V2 |
| g, b | R | 1/3 | strict; the same | consequence (D ≤ 2R) | V2 (one line) |
| g, i | w | 1/2 | strict; thin triangles E1 | `centroid-circumcentre`, item 1 | V2 |
| g, i | D | 1/2 | strict; E1 | the same | V2 |
| g, i | w̄ | π/4 = 0.785398 | strict; E1 | the same | V2 |
| g, i | R | 1 | strict; E1 | the same | V2 |
| b, i | w | 1/2 | strict; E1 | `centroid-circumcentre-2`, Part 3, Thm 6 (also `-3`, Thm 1) | V2 |
| b, i | D | 1/2 | strict; E1 | the same | V2 |
| b, i | w̄ | π/4 | strict; E1 | the same | V2 |
| b, i | R | 1 | strict; E1 | the same | V2 |
| i, o | w | 1/2 | attained: conv({(±1,0)} ∪ B((0,r),r)), r ≤ 1/2 | `centroid-circumcentre-2`, Part 4, Thm 8 (b) | V2 |
| i, o | D | 1/2 | strict; E2 | Dekster 1985 in substance; `centroid-circumcentre`, item 2 | V2 |
| i, o | w̄ | π/4 | strict; E2 | \|i−o\| ≤ R−r and Linhart 1977 | V2 (sheet, Thm t:tab) |
| i, o | R | 1 | strict; E2 | elementary; `centroid-circumcentre`, item 2 | V2 |
| g, o | w | 1/2 | strict; E3 | `centroid-circumcentre-2`, Part 4, Thm 8 (a) | V2 |
| g, o | D | c₂/2 = 0.213937 | attained: conv of a diameter of the disc and a parallel cap | Eggleston 1969 | LIT |
| g, o | w̄ | 0.2634902001… | attained only for K_* (diameter, two segments, two arcs of elastica, an arc of the circumcircle) | `centres-table-complete/PLANE_1.md` (md5 d6e70995…), Thm A; computer-assisted | A1 (VALID, `n121_audit_hostile_2.md`; all program parts proved a second time by the auditor); blind check: not known to me |
| g, o | R | c₂ = 0.427873 | attained: the same body as for D | Dutkevich 1976, Scott 1989 | LIT |
| b, o | w | 1/2 | strict; E3 | `centroid-circumcentre-2`, Part 4, Thm 7 | V2 |
| b, o | D | 0.1945023384702… | attained only for K_{k₄} (chord, catenary arcs, circular arc) | `centres-planar-table`, Thm I (c) | A1 (VALID WITH FIXES); blind reader: Theorem I at level 1 (coordinator's message) |
| b, o | w̄ | 0.2378825739957… | attained only for K_{k₃} | the same, Thm I (d) | the same |
| b, o | R | 0.3890046769404… | attained only for K_{k₄} | the same, Thm I (b) | the same |
| s, g | w | 1/2 | strict; thin wedges | `centers-mean-width`, B6 (B2 for d = 2) | V2 |
| s, g | D | 1/6 | strict; thin cones | `centres-revolution-positivity`, Part A, A3 (interval program for the last step) | V2 |
| s, g | w̄ | π/12 | strict; thin cones | the same, A1 | V2 |
| s, g | R | 1/3 | strict; thin cones | the same, A3 | V2 |
| s, b | w | 1/2 | strict; {0≤t≤1, \|z\|≤N²+Nt} (E6) | `centers-mean-width`, B7 for d = 2; `centroid-circumcentre-2`, Thm 1, 1' | V2 |
| s, b | D | 0.0405778812… | attained only for K_D (a chord and one symmetric arc over it, radius of curvature α+β/cos²θ) | `centres-table-complete/PLANE_1.md` (md5 d6e70995…), Thm B; small computer part | A1 (VALID, `n121_audit_hostile_2.md`); blind check: not known to me |
| s, b | w̄ | 0.0579023388949… | attained only for K₆ (segment and parallel curve of a catenary) | `centres-planar-table`, Thm II | A1 (VALID WITH FIXES); blind check: not known to me |
| s, b | R | 0.0811557624… | attained only for K_D | `centres-table-complete/PLANE_1.md` (md5 d6e70995…), Thm B; twice the constant for D | A1 (VALID, `n121_audit_hostile_2.md`); blind check: not known to me |
| s, i | w | 1/2 | strict; E1 | `centroid-circumcentre-3`, Thm 3 (a) | V2 |
| s, i | D | 1/2 | strict; E1 | the same | V2 |
| s, i | w̄ | π/4 | strict; E1 | McMullen 1984 (≤); `centroid-circumcentre-3`, Thm 2 | V2 |
| s, i | R | 1 | strict; E1 | `centroid-circumcentre-3`, Thm 3 (a) | V2 |
| s, o | w | 1/2 | strict; trapezoids E8 | `centroid-circumcentre-2`, Part 4, Thm 8 (c); `-3`, Thm 3 (b) | V2 |
| s, o | D | 1/(2π) = 0.159155 | attained only for half-discs | the same, Thm 9; `-3`, Thm 3 (b) | V2 |
| s, o | w̄ | ϰ = 0.194512… | attained only for conv of a diameter and an arc | `centres-revolution-positivity`, Part A, A2 | V2 |
| s, o | R | 1/π = 0.318310 | attained only for half-discs | `centroid-circumcentre-2`, Part 4, Thm 9 | V2 |

**Count.** 40 entries: 33 were settled before the evening of 29 December (31 of them with a proof verified in this project; the two entries g, o relative to D and to R are quoted from the literature), 4 are settled by Theorems I and II of `centres-planar-table`, 3 by Theorems A and B of `centres-table-complete/PLANE_1.md` (audit 2: VALID). **So no planar entry is open;** the last seven entries still need the second (blind) check or its record.
