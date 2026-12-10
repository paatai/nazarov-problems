"""The Z^(2+N) grading of the (P_n) kappa-system with theta_lm = t_lm as variables (my derivation).

Weight vector (Lambda, T, rho_1, ..., rho_N) of each variable:
  Lambda, T: the dilation diag(Lambda, Lambda, T) (lengths in E_3 scale by Lambda, along e_3 by T; c scales by Lambda^2 T);
  rho_l: the formal rescaling p_l -> rho_l p_l of the l-th line (masses s_l -> s_l / rho_l, theta_lm -> rho_l rho_m theta_lm).
  sq, z3, v_l, k0     : (0, 1; 0)
  s_l, w_l            : (1, 0; -e_l)
  k_l, x_l, y_l       : (1, 0; +e_l)
  a0, d0              : (2, 0; 0)
  a_l                 : (1, 1; -e_l)
  e_l                 : (1, 1; +e_l)
  t_lm                : (0, 0; e_l + e_m)
"""


def weight_of_key(k, N):
    w = [0] * (2 + N)
    name = k[0]
    if name in ('sq', 'z3', 'k0') or name == 'v':
        w[1] = 1
    elif name in ('a0', 'd0'):
        w[0] = 2
    elif name in ('s', 'w'):
        w[0] = 1
        w[1 + k[1]] = -1
    elif name in ('k', 'x', 'y'):
        w[0] = 1
        w[1 + k[1]] = 1
    elif name == 'a':
        w[0] = 1; w[1] = 1
        w[1 + k[1]] = -1
    elif name == 'e':
        w[0] = 1; w[1] = 1
        w[1 + k[1]] = 1
    elif name == 't':
        w[1 + k[1]] += 1
        w[1 + k[2]] += 1
    else:
        raise ValueError(k)
    return w


def mono_weight(S, mon):
    N = S.N
    w = [0] * (2 + N)
    for i, ex in enumerate(mon):
        if ex:
            wk = weight_of_key(S.keys[i], N)
            for j in range(2 + N):
                w[j] += ex * wk[j]
    return tuple(w)


def check_homogeneous(S, P):
    """Returns True iff every residual is multi-homogeneous; also stores the weights in S.res_weight."""
    S.res_weight = {}
    ok = True
    for r, p in P.items():
        ws = set(mono_weight(S, m) for m in p.monoms())
        if len(ws) != 1:
            ok = False
        S.res_weight[r] = ws
    return ok
