"""Randomized test of the padding construction used in the proofs of R1 and R3 (evidence; the lemma is proved
in blind_reconstruction_B.md).  For random disjoint finite S1 (R <= 1) and S2 (R <= 2 or R <= 1) the padded
pair (A, B, i) must be a test case of Section 9 (resp. its R(B) <= 1 variant) with S1 ⊂ A, S2 ⊂ B."""
import random
from certify_witness import R, pad_to_test_case, check_test_case

rng = random.Random(2026)


def random_set(bound, lo, hi, avoid, size):
    S = []
    cand = [t for t in range(lo, hi + 1) if t not in avoid]
    rng.shuffle(cand)
    for t in cand:
        if len(S) >= size:
            break
        if R(S + [t]) <= bound:
            S.append(t)
    return S


ntest = 0
for trial in range(3000):
    lo = rng.randint(-60, 0)
    hi = lo + rng.randint(0, 120)
    rB = rng.choice([1, 2])
    S1 = random_set(1, lo, hi, set(), rng.randint(0, 8))
    S2 = random_set(rB, lo, hi, set(S1), rng.randint(0, 12))
    if not S1 and not S2:
        continue
    A, B, disp = pad_to_test_case(S1, S2)
    check_test_case(A, B, disp)
    assert R(B) <= rB and set(S1) <= set(A) and set(S2) <= set(B)
    ntest += 1
print("padding construction verified on", ntest, "random instances")
