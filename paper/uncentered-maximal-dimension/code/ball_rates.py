"""Growth rate of R_p(1_B) in the ball basis (Section 7.1 of the paper).

1. R_p(1_B)^{1/n} and the successive rates (R_p(n)/R_p(n/2))^{2/n}, from the stored ball_indicator_stdout.txt.
2. Heuristic limit: for t = e^{-alpha n} the largest slice of B cap B(a e_1, r) gives R_t -> R(alpha) =
   sqrt(1 + (1 + sqrt(1-q))^2 / q), q = e^{-2 alpha}; hence (1/n) log R_p(1_B) -> sup_alpha [log R(alpha) - p alpha].
Output: ball_rates.txt.
Usage: python3 ball_rates.py
"""
import json, math, os
from scipy.optimize import minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__))
rows = {r["n"]: r for r in map(json.loads, open(os.path.join(HERE, "ball_indicator_stdout.txt")))}
R = lambda a: math.sqrt(1 + (1 + math.sqrt(1 - math.exp(-2 * a))) ** 2 / math.exp(-2 * a))
out = []
for p in ("1.5", "2.0", "4.0"):
    rate = {n: round(rows[n]["ratio_p"][p] ** (1 / n), 4) for n in (20, 40, 80, 160, 320)}
    succ = {n: round((rows[n]["ratio_p"][p] / rows[n // 2]["ratio_p"][p]) ** (2 / n), 4) for n in (40, 80, 160, 320)}
    res = minimize_scalar(lambda a: -(math.log(R(a)) - float(p) * a), bounds=(1e-12, 5), method="bounded",
                          options={"xatol": 1e-12})
    out.append(json.dumps({"p": float(p), "R_p^(1/n)": rate, "successive_rate": succ,
                           "heuristic_limit": round(math.exp(-res.fun), 5), "alpha_star": round(res.x, 5),
                           "q_star": round(math.exp(-2 * res.x), 5)}))
out.append(json.dumps({"R(alpha=0.05)": round(R(0.05), 5), "sqrt2": round(math.sqrt(2), 5)}))
print("\n".join(out))
open(os.path.join(HERE, "ball_rates.txt"), "w").write("\n".join(out) + "\n")
