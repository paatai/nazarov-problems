# Curated by Paata Ivanisvili
"""The ten matrices of the certificate in Section 3 of constructor_A.md (exact rational numbers) and an exact positivity test."""
from fractions import Fraction as Fr


def _m(den, rows):
    return tuple(tuple(Fr(x, den) for x in r) for r in rows)


G = {
    "0": _m(48, [[44, 40], [40, 79]]),
    "1e": _m(48, [[48, -22, -43], [-22, 852, 123], [-43, 123, 56]]),
    "1o": _m(288, [[216, 573, 93, 339], [573, 2040, 411, 864], [93, 411, 98, 144], [339, 864, 144, 576]]),
    "2oo": _m(288, [[480, 201, 480], [201, 88, 192], [480, 192, 576]]),
    "2oe": _m(3, [[12, -6], [-6, 8]]),
    "2ee": _m(6, [[109, -18], [-18, 6]]),
    "3ooo": _m(72, [[221, -108, -108], [-108, 221, -108], [-108, -108, 221]]),
    "3ooe": _m(8, [[5, 0], [0, 44]]),
    "3oee": _m(3, [[19]]),
    "3eee": _m(1, [[1]]),
}


def det(M):
    """determinant by expansion along the first row (exact)"""
    if len(M) == 1:
        return M[0][0]
    return sum((-1) ** j * M[0][j] * det([r[:j] + r[j + 1:] for r in M[1:]]) for j in range(len(M)))


def leading_minors(M):
    return [det([r[:k] for r in M[:k]]) for k in range(1, len(M) + 1)]


def check_positive_definite():
    """Sylvester's criterion"""
    for name, M in G.items():
        assert all(M[i][j] == M[j][i] for i in range(len(M)) for j in range(len(M)))
        mins = leading_minors(M)
        assert all(x > 0 for x in mins), name
        print("G_%-4s symmetric, leading principal minors %s  > 0" % (name, [str(x) for x in mins]))
