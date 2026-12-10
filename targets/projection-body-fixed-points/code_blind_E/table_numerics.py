"""Markdown tables of numerics_R1R2.json (N_Z = 16) and numerics_R1R2_scaleZ.json (N_Z = N)."""
import json

for fn, title in [('numerics_R1R2.json', 'N_Z = 16'), ('numerics_R1R2_scaleZ.json', 'N_Z = N')]:
    res = json.load(open(fn))
    print(f'\n{title}\n')
    print('| seed | N_Z | N | first level max rel. err. | W: min dist. to atoms / to circle poles | max W-mass share on one circle '
          '| main terms L0/Lp/Le | artefact share E_3 / m_l | At0 | L0 | Lp | Le | D0 | D_l |')
    print('|' + '---|' * 14)
    for key, r in res.items():
        seed, nz, n = key.split('_')
        f, s = r['first'], r['second']
        fl = max(v for k, v in f.items() if k.endswith('relerr'))
        main = max(s['L0_main'], s['Lp_main'], s['Le_main'])
        print(f"| {seed} | {nz} | {n} | {fl:.1e} | {f['W_sep_atoms']:.1e} / {f['W_sep_circles']:.1e} "
              f"| {f['W_max_circle_mass_fraction']:.3f} | {main:.1e} | {s['artefact_frac_E3']:.1e} / {s['artefact_frac_ml']:.1e} "
              f"| {s['At0']:.0e} | {s['L0']:.1e} | {s['Lp']:.1e} | {s['Le']:.1e} | {s['D0']:.1e} | {s['D_l']:.1e} |")
