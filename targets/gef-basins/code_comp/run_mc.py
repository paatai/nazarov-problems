"""Parallel Monte Carlo driver.  Usage: python3 run_mc.py NSAMPLES SEED0 WORKERS TAG [R Rint Rw [v2]]
v2: exact capture-circle tracer, planar cyclic-order checks at zeros and maxima, and loop / double-edge counts over
all saddles with four resolved separatrices (not only the window)."""
import os
import sys

os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/numba_cache_gefms")
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import json
import time
import numpy as np
from multiprocessing import Pool

SCALARS = ["nz", "ns", "nm", "S_sum", "N_sum", "S2_sum", "N2_sum", "deg_sum", "M_sum", "deg2_sum", "M2_sum",
           "n_loop", "n_multi", "n_multiloop", "n_dloop", "n_dmulti", "ns_ok", "n_zero_with_loop",
           "n_zero_N_lt_S", "z_incomplete", "n_sep_fail", "n_sep_escaped", "n_sep_long", "dz_max", "dm_max",
           "S_total_check", "deg_total_check", "euler", "min_md", "n_deg1", "n_deg2", "n_deg2_M2", "n_pendant",
           "n_M_lt_deg", "n_D_below_m5"]
STRUCT = ["nflag", "n_cell_mismatch_crit", "n_cell_mismatch_zero", "n_cell_mismatch_crit_final", "n_winding_bad",
          "n_refined_cells", "n_partner_search", "n_zcap_fail", "n_mcap_fail", "t_total"]
HISTS = ["hS", "hN", "hSN", "hdeg", "hM", "hdM", "dz_hist", "dm_hist", "hD", "hang", "hlogmd", "z_ann", "s_ann",
         "m_ann"]
SCALARS_V2 = ["cyc_bad_zero", "cyc_bad_zero_ms", "cyc_bad_max", "M_sector_mismatch", "n_res_all", "n_loop_all",
              "n_multi_pairs_all", "n_M_gt_deg"]
EXCAP = {"loop": 300, "double": 300, "deg1": 60, "deg2": 60, "pendant": 40}

PARAMS = {}


def work(seed):
    import pipeline as PL
    R, Rint, Rw = PARAMS["R"], PARAMS["Rint"], PARAMS["Rw"]
    v2 = PARAMS.get("v2", False)
    try:
        if v2:
            S = PL.compute_structure(seed, R, Rint, tracer="c")
            out = PL.graph_stats2(S, Rw, Rw)
        else:
            S = PL.compute_structure(seed, R, Rint)
            out = PL.graph_stats(S, Rw)
        wf, wF, nzw, smw = PL.window_windings(S, Rw)
    except Exception as e:  # keep the run going; failures are counted
        return dict(seed=seed, error=repr(e))
    rec = dict(seed=seed)
    for k in SCALARS + (SCALARS_V2 if v2 else []):
        rec[k] = out[k]
    if v2:
        for q in out["loop_rows_all"]:
            out["examples"]["loop"].append(dict(saddle_row_all=int(q), s=[float(S.sad[S.sidx[q]].real),
                                                                       float(S.sad[S.sidx[q]].imag)]))
        for a, b, c in out["multi_pairs_all"]:
            out["examples"]["double"].append(dict(zero_pair=[[float(S.Z[a].real), float(S.Z[a].imag)],
                                                             [float(S.Z[b].real), float(S.Z[b].imag)]], count=int(c)))
    for k in STRUCT:
        rec[k] = getattr(S, k)
    rec["wind_f_minus_nz"] = int(round(wf)) - nzw
    rec["wind_F_minus_sm"] = int(round(wF)) - smw
    for k in HISTS:
        rec[k] = np.asarray(out[k], dtype=np.int64)
    ex = out["examples"]
    for kind in ex:
        for e in ex[kind]:
            e["seed"] = int(seed)
    rec["examples"] = ex
    return rec


def init(params):
    PARAMS.update(params)


def save(tag, params, recs, examples, nerr, outdir):
    recs = sorted(recs, key=lambda r: r["seed"])
    data = dict(seed=np.array([r["seed"] for r in recs], np.int64))
    extra = SCALARS_V2 if params.get("v2") else []
    for k in SCALARS + extra + STRUCT + ["wind_f_minus_nz", "wind_F_minus_sm"]:
        data[k] = np.array([r[k] for r in recs])
    for k in HISTS:
        data[k] = np.array([r[k] for r in recs]).astype(np.int32)
    np.savez_compressed(os.path.join(outdir, f"mc_{tag}.npz"), **data)
    with open(os.path.join(outdir, f"mc_{tag}_examples.json"), "w") as fh:
        json.dump(dict(params=params, n_samples=len(recs), n_errors=nerr, examples=examples), fh)


if __name__ == "__main__":
    nsamp = int(sys.argv[1])
    seed0 = int(sys.argv[2])
    workers = int(sys.argv[3])
    tag = sys.argv[4]
    R = float(sys.argv[5]) if len(sys.argv) > 5 else 19.0
    Rint = float(sys.argv[6]) if len(sys.argv) > 6 else 18.5
    Rw = float(sys.argv[7]) if len(sys.argv) > 7 else 12.0
    v2 = len(sys.argv) > 8 and sys.argv[8] == "v2"
    params = dict(R=R, Rint=Rint, Rw=Rw, seed0=seed0, nsamp=nsamp, v2=v2)
    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
    os.makedirs(outdir, exist_ok=True)
    # compile once in the parent so that workers load the numba cache
    init(params)
    work(seed0 + 10 ** 7)
    recs, nerr = [], 0
    examples = {k: [] for k in EXCAP}
    counts = {k: 0 for k in EXCAP}
    t0 = time.time()
    with Pool(workers, initializer=init, initargs=(params,)) as pool:
        for i, rec in enumerate(pool.imap_unordered(work, range(seed0, seed0 + nsamp), chunksize=2)):
            if "error" in rec:
                nerr += 1
                print("ERROR", rec, flush=True)
                continue
            for kind, lst in rec.pop("examples").items():
                counts[kind] += len(lst)
                room = EXCAP[kind] - len(examples[kind])
                if room > 0:
                    examples[kind].extend(lst[:room])
            recs.append(rec)
            if (i + 1) % 100 == 0 or i + 1 == nsamp:
                el = time.time() - t0
                nz = sum(r["nz"] for r in recs)
                ns = sum(r["ns"] for r in recs)
                print(f"{i+1}/{nsamp} {el:.0f}s  zeros {nz}  E S={sum(r['S_sum'] for r in recs)/nz:.4f} "
                      f"E N={sum(r['N_sum'] for r in recs)/nz:.4f}  loops={sum(r['n_loop'] for r in recs)} "
                      f"multi={sum(r['n_multi'] for r in recs)} of {ns} saddles  ex={counts}", flush=True)
                if v2:
                    print("   all resolved saddles", sum(r["n_res_all"] for r in recs), " loops",
                          sum(r["n_loop_all"] for r in recs), " multi pairs", sum(r["n_multi_pairs_all"] for r in recs),
                          " cyc_bad", sum(r["cyc_bad_zero"] + r["cyc_bad_zero_ms"] + r["cyc_bad_max"] for r in recs),
                          " M_sector_mismatch", sum(r["M_sector_mismatch"] for r in recs),
                          " M>deg", sum(r["n_M_gt_deg"] for r in recs), flush=True)
                save(tag, params, recs, examples, nerr, outdir)
    params["example_counts_total"] = counts
    save(tag, params, recs, examples, nerr, outdir)
    print("done", time.time() - t0, flush=True)
