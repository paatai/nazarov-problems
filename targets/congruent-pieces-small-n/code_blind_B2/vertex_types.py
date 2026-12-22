# Curated by Paata Ivanisvili
# All vertex types (sums 60, 180, 360) for the finite angle sets used in the report.
# An angle is "high" if it occurs in no type with sum 60 or 180.


def types(S, t):
    S = sorted(set(S))
    out = []

    def rec(i, left, cur):
        if left == 0:
            out.append(tuple(cur))
            return
        if i == len(S):
            return
        for m in range(left // S[i] + 1):
            rec(i + 1, left - m * S[i], cur + [S[i]] * m)
    rec(0, t, [])
    return out


SETS = [(30, 90, 120, 135, 165), (60, 90, 105, 135, 150), (60, 90, 120, 120, 150), (60, 120, 120, 120, 120),
        (45, 60, 105, 150), (60, 75, 90, 135), (60, 72, 96, 132), (40, 60, 100, 160), (60, 60, 90, 150),
        (30, 90, 120, 120), (30, 45, 120, 165), (15, 90, 120, 135), (20, 80, 120, 140),
        (60, 80, 100, 120), (30, 60, 120, 150), (60, 90, 90, 120), (60, 60, 120, 120)]
if __name__ == '__main__':
    for S in SETS:
        t60, t180, t360 = types(S, 60), types(S, 180), types(S, 360)
        low = sorted({a for m in t60 + t180 for a in m})
        high = [a for a in sorted(set(S)) if a not in low]
        print(S, 'sum 60:', t60, ' sum 180:', t180)
        print('    high:', high, ' types with sum 360 that contain a high angle:',
              [m for m in t360 if set(m) & set(high)])
