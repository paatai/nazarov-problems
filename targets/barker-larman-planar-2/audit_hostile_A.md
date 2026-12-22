Curated by Paata Ivanisvili

# N116, hostile audit A of `constructor_A.md` (md5 b2d8467c4b6ea5c035b554d7821a1a6d)

**DRAFT, audit in progress (second save, 21 December 2026, 23:50 PT).** Do not cite.

Provisional verdicts: Theorem 2 VALID; Lemmas 4-8 VALID; Lemmas 9-11, Proposition 3, Theorem 1: first reading VALID, second reading in progress. No error found.

Own computations so far (folder `code_audit_A/`, own code, 113-bit arithmetic): Theorem 2 by pure geometry; all types and signs; linear part of one stage for
delta = 0.3 ... 0.001 (no hidden power of kappa); true separatrices, up to 8 consecutive stages (3e-15 -> 7e-37); one f with corrections on both sides, both loops
closed, tangent chords of the final body measured geometrically: they agree to 4e-20 while R and R(.-pi/2) differ by 0.24.

Extension found in the audit (to be checked by others): the proof uses the kinetic function only through K(0)=0, K'(0)=1, K''(0)>0, K_-(t)=-K_+(-t). So it works near every
disc of radius sec(pi p/N), N even, p odd: these radii are dense in (1,oo), so uniqueness fails in every C^k neighbourhood of every disc rB, r>1, and also arbitrarily close to
the unit disc. Tested numerically for sec(pi/6), sec(pi/8), sec(3pi/8), sec(pi/10), sec(pi/12).
