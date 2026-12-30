Curated by Paata Ivanisvili

# N058, constructor A: log

Started Tuesday 29 December 2026, 9:28 PM PT. Tags: [proved] / [numerical] / [heuristic] / [fails: why].

Printed question: a proof of (iii) ⇒ (ii) or of (ii) ⇒ (i) that does not go through (iv).

## Step 0. First decision (9:31 PM PT)

**Which pairs are settled already.** By Theorem 3 of the sheet: all 0<s≤1; for s>1 the "positive" pairs (s≤14 or d−s≤14 or d≤57, integers d≤59, some more). There (iii) ⇒ (i) and (ii) ⇒ (i) have direct proofs. For s≥62, d−s≥36 (or s≥32, d−s≥60) no pair is positive, so the exact three-point identities cannot give the rest.

**What the authors would accept.** Printed sentence: "Proving that (iii) implies (ii) or (ii) implies (i) without going through (iv) appears to be non-trivial." So: ONE of the two implications, for all s∈(0,d), by a proof in which the Wolff energy (s∉Z) and the Jones energy (s∈Z) are never estimated. Compactness is allowed (their own proof of (iii) ⇒ (iv) is by compactness).
A proof of (iii) ⇒ (iv') ⇒ (ii) with another intermediate quantity (iv') that is not a geometric energy is an answer; the sheet has already counted Theorem 3 in this way.

**The gap, precisely.** Steps 2 and 3 of the proof of Theorem 3 hold for all 1<s<d. They use only
(AC) sum over scales of the squares of all averages WITH CANCELLATION, ∫t^{-s}k((y-x)/t)dν(y), ∫_0^∞k(ϱω)ϱ^{s-1}dϱ=0 for all ω, integrated in dν(x), is ≤ C(∫S_ν²dν+Λ²ν(R^d)).
For the implication (iii) ⇒ (i) the hypothesis is S_ν, that is the degree-1 averages at EVERY scale, much more than the Riesz transform.

**Plan [heuristic so far].** Prove (AC) from S_ν for all (s,d) by a soft argument with a random zoom. Suppose (AC) fails for μ_j. Choose (x,t) with probability proportional to |A(x,t)|²dμ_j dt/t, A = the average with cancellation. In the limit S=0, so ν is symmetric: a k-plane.
(1) If A/density stays away from 0: on a k-plane A(ρ)=ρ^{k-s}A(1); invariance of the law under zoom with the weight A² gives E ρ^{2(k-s)}=1 for all ρ, so k=s, but then A=0. Contradiction.
(2) If A/density → 0: ν → s-plane; (ν − plane)/A is bounded because of the same invariance; the limit satisfies the linearized equations (all degree-1 averages vanish at all points of the plane), so it is trivial and A/A=1 → 0. Contradiction.
No Wolff energy, no β-numbers. To do: check what Steps 2, 3 use exactly; then prove (AC).

## Step 1. The reduction is exact (9:34 PM PT)
[proved, by reading `targets/square-function-sio-direct/constructor_A3.md`, Sections 3-5, 7 and erratum G3] Proposition 3 and Steps 1-6 there hold for ALL 1<s<d with Q_δ replaced by Λ²ν(R^d)+Σ_l(1+l)^{-A}Σ_{t_i≥16δ}∫U_{l,i}²dν. So (iii) ⇒ (i) for a pair (s,d) follows from
**(AC)** ∫∫_0^∞ A_ν(x,t)² dt/t dν(x) ≤ C(∫S_ν²dν+Λ²ν(R^d)) for all finite ν with growth Λ,
A_ν(x,t)=sup{|∫t^{-s}k((y-x)/t)dν(y)|: k in C^N, supp k in the annulus 2^{-8}≤|u|≤1, ||k||_{C^N}≤1, ∫_0^∞k(ϱω)ϱ^{s-1}dϱ=0 for every ω}. (U_{l,i}≤C(1+l)^C A.) No positivity of a pair is needed.

## Step 2. Design of the soft proof of (AC) (random zoom)
Suppose (AC) fails with Λ=1: μ_j, δ_j, W_j=∫∫_{δ_j}^∞A²≥j(∫S²+μ_j(R^d)). Choose (x,t) with law A²/W_j. Let ν_{x,t} be the zoom, normalized by θ(x,t).
* [proved, elementary] tθ_t'(x,t) is a sum Σ_i2^{-is}O(A(x,2^{-i}t)); and E[A(x,ρt)²/A(x,t)²]≤1. So ||θ(x,Rt)/θ(x,t)||_{L²}≤C(1+log R): the zooms are tight, although the weight is A² and not θ².
* [proved, Fubini + covering] the degree-1 averages at all points and scales of a window, divided by A(x,t), tend to 0 in L²; the A(y,ρt)/A(x,t) are bounded in L².
* So every limit ν is symmetric (all degree-1 averages vanish at its points and at 0).
* Regime 1: A/θ does not tend to 0. Symmetric measures can also be lattice-like (planes of dimension m at small scales, k≥m at large scales). Recurrence under the zoom (weight A(0,ρ)²/A(0,1)²): S_ρν → k-plane as ρ → ∞, so ν is a plane, then E ρ^{2(k-s)}=1 gives k=s and A=0: contradiction. The transient case needs m>s>k, impossible as m≤k.
* Regime 2 (only s integer): A/θ → 0, ν → s-plane. Linearize. Needed: the distance N of ν from the s-planes (weak norm, C^1 test functions) is O(A) on average, so that the quadratic errors (heights squared) are o(A). At linear level A(y,·)=0 for all y means: density homogeneous of degree 0 and height homogeneous of degree 1 about EVERY y, so constant and affine. Good.
For s not an integer Regime 2 does not occur (A=0 everywhere forces dimension s = integer). So s∉Z is short.

## Step 3. Complete line of proof of (AC), all 0<s<d ( 9:39 PM PT) [to be written out; every step below is checked on paper once]
Checked: Theorem A′ and Lemma 7.2 of constructor_A2.md (square-function-sio-direct) are pure algebra, no positivity.
Class K: k in C^N_c(B(0,1)), norm ≤1, ∫_0^1k(ϱω)ϱ^{s-1}dϱ=0 for all ω (k need not vanish near 0). A(x,t)=sup_K|t^{-s}∫k((y-x)/t)dν|≤θ(x,t).
Law Q_j: density A²/W_j on {t>δ_j}. **Uniform bounds** (cover by balls of half the radius): for all R, ρ
 (B1) E[α^{-2}A(0,ρ)²]≤1; (B2) E[α^{-2}⨍_{B(0,R)}A(y,ρ)²dν(y)]≤C_d(1+o(1)), C_d independent of R, ρ; (B3) the same with ∫|R_ρν(y)|²dρ/ρ → 0; α=A_ν(0,1).
**Regime 1 (α≥c with positive probability).** Limit ν: R_ρν=0 at 0 and on supp ν. V=span supp ν, k=dim V. Large scales: J_t=∫φ(|y|/t)dν ~ t^k, so (B2) for ρ→∞ gives k≤s. Small scales: ν lives on V≅R^k, so ν(B(y,ρ))≥cρ^k a.e.; (B2) for ρ→0 (θ(y,ρ) grows at most like log) gives k≥s. So k=s.
 If the tangent directions of supp ν at y span only an m-space, m<s, on a set of positive measure, this set is m-rectifiable and θ(y,ρ)≥cρ^{m-s}: excluded. So D²(potential) vanishes on V at a.e. y, J_t(y)=c t^s, ν=cH^s|_V, 0∈V, A=0. Contradiction. For s∉Z already k=s is a contradiction.
**Regime 2 (α→0; s integer; ν→plane).** *Exact identity:* for ψ∈C_c^∞(R^d) the function k_y(z)=(z-y)·∇ψ(z)+sψ(z) has the cancellation about y. So ∫∂_{y'-y}ψ dν=∫(k_y-k_{y'})dν=O(A(y,R)+A(y',R)) for ALL y,y'.
 ⇒ ν is translation invariant up to O(α) along V_n=span(y_i-y_0), and dist(y,W_n)≤C(A(y,R)+α), W_n=y_0+V_n: heights are O(α) in L²(ν). No logarithm, no β-numbers.
 ⇒ F_n=α^{-1}(projected ν − c·plane) is a bounded distribution, h_n=height/α bounded in L²_loc. Degree-1 averages =o(α): Φ_ρ*F=const for all ρ, so F=0; h*φ_ρ=m_ρh, so h harmonic; (B2) at the scale R with C_d independent of R: h is within CR of an affine function on B(0,R), so D²h=0, h affine; remove it by tilting W_n. The base point 0 is within o(α) of the plane (degree-1 average at 0).
 ⇒ α^{-1}A(0,1) → 0, but it is 1. Contradiction. ∎
**Consequence:** (AC) for all 0<s<d, hence (iii) ⇒ (i) ⇒ (ii) for all 1<s<d by Step 1, for s≤1 by Theorem 1 of the sheet: a complete answer to the printed question.

## Step 4. A gap in Step 3 (Regime 2, last line) and its repair ( 9:46 PM PT)
**Gap [found on re-reading].** F_n is bounded on C^{N+1} (one derivative is lost in g=Σ∂_lψ_l), but A(0,1) is a supremum over kernels in C^N; an optimal k_n converges only in C^{N-1}. High frequencies could escape.
**Repair [proved on paper].** dev(q):=∫q dν_n − c_n∫_V q. Θ_n:=sup{|dev(m(ω)β(|z|))|: ||m||_{C^N(S)}≤1} (cone functions about 0). For q in C^N_c(B(0,4)), re-centring at 0: |dev(q)|≤C||q||(A(0,8)+Θ_n).
 Split q=q^ε+r, q^ε smooth, |∂^βr|≤ε^{N-|β|}. Cut r into bumps r_B of size ε^N at scale ε about points y_B of supp ν_n with good averages. About y_B: r_B = [radial cancellation] + m_B(ω)β_ε; move β_ε from scale ε to scale 1 (cost ∫_ε^1A(y_B,τ)dτ/τ). The sum M=Σm_B(ω)β_1(|z-y_B|) has C^N norm ≤Cε^N (cone functions of bumps are smooth at scale 1). So
 |dev(r)|≤Cε^{N-1}(1+log1/ε)α_n+Cε^N(α_n+Θ_n). With q=cone function: Θ_n≤C_εα_n+Cε^NΘ_n, so Θ_n≤Cα_n (ε fixed). Then |dev(r)|≤Cε^{N-1}(1+log1/ε)α_n for every ε, and dev(q^ε)=o(α_n). No loss.
**Also noted.** (ii) ⇒ (iii) is the elementary random-sign argument quoted in the source. So (AC) gives both printed implications for all (s,d): (iii) ⇒ (i) ⇒ (ii), and (ii) ⇒ (iii) ⇒ (i).
**(B3) correction:** for each fixed ρ E[α^{-2}⨍|R_ρν|²]≤C_d/j; integrate over a window of ρ, not over (0,∞).

## Step 5 ( 9:53 PM PT). Text of the proof written: constructor_A.md, Sections 1-8. First self-check passed; norm made rotation invariant (used in 6.3).
Checked again line by line: Lemma 1 (C_d independent of R, ρ), Fatou steps in Prop. 6, Lemma 8 (constant in front of Θ_j is Cε^N), 6.6 (quadratic terms O(α²)), 6.7 (growth constant independent of i).

## Step 6 ( 9:55 PM PT). MAIN_READY.txt written. Decision: complete answer to the printed question for all pairs; ready for the hostile audit and the blind reconstruction.
Question for the auditor (not in the blind file): do Sections 3, 4, 5(a) of constructor_A3.md (square-function-sio-direct) use the positivity of the pair only through Lemma 2? (Erratum G3 there says yes.)
