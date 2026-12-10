"""Audit 2: the computed values quoted in Section 8 of main.tex, looked up in the stored output of the program named there.

Each entry pairs the value as quoted in the paper with the string printed by the program (the quoted value is that
string rounded). A printed string that is not found in code/<program>_output.txt is reported.
Usage: python3 f2_section8_numbers_check.py /path/to/code
"""
import os
import sys

CHECKS = [
    ("1", "h1_kernel_and_constants", [("8.2e-11", "worst relative error 8.2e-11")]),
    ("1", "r1_harmonic_measure", [("2.5e-11", "2.46e-11"), ("9.25e-13", "9.25e-13")]),
    ("2", "h1_kernel_and_constants", [("5.3e-15", "5.3e-15"), ("4.0e-16", "4.0e-16"), ("2.2e-15", "2.2e-15")]),
    ("2", "check_theorem_M_constants", [("1.6e-12", "1.5557555244072319e-12")]),
    ("3", "h2_lemma_R_adversarial", [("3000, 429", "3000 instances (429 with h=+inf"), ("-1.1e-16", "-1.110e-16"),
                                     ("4.4e-16", "4.44e-16"), ("0.188", "-1.878e-01"), ("0.786", "-7.860e-01"),
                                     ("44.3", "-4.430e+01")]),
    ("3", "check_theorem_M_constants", [("25.5", "25.5")]),
    ("3", "lemma_r_and_spread", [("6.061755", "6.061755")]),
    ("4", "check_theorem_M_constants", [("4.7323", "4.7323"), ("3.9898", "3.9898")]),
    ("4", "h2_lemma_R_adversarial", [("0.9943", "minimal=0.9943"), ("0.6361", "minimal=0.6361"),
                                     ("0.2116", "minimal=0.2116"), ("0.6366", "B'/pi=0.6366"),
                                     ("0.2228", "B'/pi=0.2228")]),
    ("5", "h3_theorem_M_chain", [("3.948427", "3.948427"), ("0.994", "0.9938]"), ("0.979", "0.9793]")]),
    ("6", "r2_extremal", [("2.617", "q=2.6170"), ("8.2e-10", "8.18e-10"), ("471.505", "471.50470"),
                          ("31.738", "31.73817"), ("9.806", "9.80601"), ("471.529", "B_*=471.528525"),
                          ("31.825", "B_*=31.824857")]),
    ("7", "h4_morgan_extremal", [("0.514663", "0.514663"), ("0.805927", "0.805927"), ("0.956537", "0.956537"),
                                 ("1.8e-12", "1.8e-12"), ("82", "82")]),
    ("8", "h1_kernel_and_constants", [("3.2005", "ratio to b2=3.2005"), ("2.4391", "ratio to b2=2.4391"),
                                      ("2", "ratio to b2=2.0000"), ("1.7069", "ratio to b2=1.7069"),
                                      ("1.4850", "ratio to b2=1.4850"), ("1.2929", "ratio to b2=1.2929")]),
    ("9", "h5_example_3_3", [("0.302609", "0.302609"), ("1.6836", "1.6836"), ("1.3862", "1.3862"),
                             ("1.1162", "1.1162"), ("0.349", "0.349"), ("2.67", "2.67"), ("0.024", "0.024")]),
    ("9", "check_theorem_M_constants", [("0.9753", "0.9753")]),
    ("10", "h6_ingham", [("720 = 6 x 120", "min over 120 configurations"), ("1.39", "1.3915")]),
    ("10", "r6_ingham", [("13.09", "13.0892"), ("4.24", "4.2393"), ("2.45", "2.4453"), ("1.95", "1.9520"),
                         ("1.65", "1.6472"), ("4.2e-2", "4.18e-02"), ("2.7e-3", "2.68e-03"), ("1.1e-5", "1.06e-05"),
                         ("4.2e-8", "4.17e-08")]),
    ("11", "h7_counterexample_attempts", [("0.131", "0.1306"), ("0.067", "0.0667"), ("0.091", "0.091"),
                                          ("0.785", "0.7854"), ("2.737", "2.7367"), ("8.83", "8.83]"),
                                          ("2.236", "2.236"), ("0.3491, ..., 3.1207",
                                                               "[0.3491, 0.7854, 2.4053, 2.9865, 3.1207]")]),
    ("12", "lemma_r_and_spread", [("1.53 (base point i/2)", "y0=  0.5 R=    50: log|G(z0)|=   0.00000 <=    1.53151"),
                                  ("1.99 (base point i/2)", "1.99241"),
                                  ("not quoted: 6.08 to 7.92 at 2i", "6.07661"), ("", "7.91982"),
                                  ("not quoted: 26.6 to 35.8 at 10i", "26.61619"), ("", "35.78188"),
                                  ("pi/2", "1.5708"), ("2.18", "B'_eff=2.1746"), ("2.615", "2.6148")]),
]


def main():
    code = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "code")
    missing = 0
    for item, prog, pairs in CHECKS:
        text = open(os.path.join(code, prog + "_output.txt"), encoding="utf-8").read()
        absent = [printed for quoted, printed in pairs if printed not in text]
        missing += len(absent)
        shown = "; ".join(f"{q} <- {p}" for q, p in pairs if q)
        print(f"item {item:>2s} {prog:27s} {len(pairs) - len(absent)}/{len(pairs)} found"
              + (f"; NOT FOUND: {absent}" if absent else "") + f"  [{shown}]")
    print("printed strings not found:", missing)


if __name__ == "__main__":
    main()
