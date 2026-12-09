"""Cross-check of the hand proof of Proposition 10.3(a): 6-element subsets of {0..9} with R <= 2, and their complements.
Usage: python3 splittings_hand.py > splittings_hand.txt   (about 1 s)
"""
from itertools import combinations
from splittings import R

six = [S for S in combinations(range(10), 6) if R(S) <= 2]
print("6-element subsets of {0..9} with R <= 2:", six)
for S in six:
    comp = [x for x in range(10) if x not in S]
    gaps = [b - a for a, b in zip(S, S[1:])]
    print("  S2 =", S, "gaps", gaps, " complement", comp, "R(complement) =", R(comp))
print("max size of a Sidon subset of {0..9}:", max(len(T) for k in range(11) for T in combinations(range(10), k) if R(T) <= 1))
print("max size of an R<=2 subset of {0..9}:", max(len(T) for k in range(11) for T in combinations(range(10), k) if R(T) <= 2))
