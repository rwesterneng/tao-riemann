#!/usr/bin/env python3
"""
verify_zeta.py -- numerical verification suite for the Tao monograph
"The Tao Glyph: Canonical Notation and Spectral Symmetry for the Riemann Conjecture".

Every identity checked here is classical and exact; the script confirms each one
to high precision with mpmath (arbitrary-precision arithmetic).

  [1] Euler's even-integer values   zeta(2n) = (-1)^(n+1) B_2n (2 pi)^(2n) / (2 (2n)!)
  [2] Functional equation, 2pi form  zeta(s) = 2 (2 pi)^(s-1) sin(pi s/2) Gamma(1-s) zeta(1-s)
  [3] Completed zeta reflection      xi(s) = xi(1-s)
  [4] First 20 nontrivial zeros on Re(s)=1/2 and Riemann--von Mangoldt counting
  [5] Unfolded nearest-neighbour spacings vs. GUE Wigner surmise and Poisson

Usage:  python3 verify_zeta.py [--spacings N]     (default N = 1000 zeros)
Exit code 0 when every check passes.
"""
import sys
import mpmath as mp

mp.mp.dps = 40
TWO_PI = 2 * mp.pi
failures = 0


def check(label, ok, detail=""):
    global failures
    status = "PASS" if ok else "FAIL"
    if not ok:
        failures += 1
    print(f"  [{status}] {label}" + (f"  {detail}" if detail else ""))


def xi(s):
    """Riemann's completed zeta: xi(s) = 1/2 s(s-1) pi^(-s/2) Gamma(s/2) zeta(s)."""
    return mp.mpf(1) / 2 * s * (s - 1) * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)


def section1():
    print("\n[1] Euler: zeta(2n) = (-1)^(n+1) B_2n (2pi)^(2n) / (2 (2n)!)")
    for n in range(1, 7):
        lhs = mp.zeta(2 * n)
        rhs = (-1) ** (n + 1) * mp.bernoulli(2 * n) * TWO_PI ** (2 * n) / (2 * mp.factorial(2 * n))
        rel = abs(lhs - rhs) / abs(lhs)
        check(f"n={n}: zeta({2*n}) = {mp.nstr(lhs, 25)}", rel < mp.mpf("1e-35"), f"rel.err={mp.nstr(rel, 3)}")


TEST_POINTS = [mp.mpc("0.3", "2.0"), mp.mpc("2.5", "-1.7"), mp.mpc("-1.3", "4.0"),
               mp.mpc("0.7", "14.0"), mp.mpc("0.5", "20.0"),
               mp.mpc("3.75", "0.0"), mp.mpc("-4.5", "9.25"), mp.mpc("0.123", "-33.3")]


def section2():
    print("\n[2] Functional equation: zeta(s) = 2 (2pi)^(s-1) sin(pi s/2) Gamma(1-s) zeta(1-s)")
    for s in TEST_POINTS:
        lhs = mp.zeta(s)
        rhs = 2 * TWO_PI ** (s - 1) * mp.sin(mp.pi * s / 2) * mp.gamma(1 - s) * mp.zeta(1 - s)
        err = abs(lhs - rhs) / max(abs(lhs), mp.mpf("1e-30"))
        check(f"s={mp.nstr(s, 12)}", err < mp.mpf("1e-30"), f"rel.err={mp.nstr(err, 3)}")


def section3():
    print("\n[3] Completed zeta: xi(s) = xi(1-s)")
    for s in TEST_POINTS:
        a, b = xi(s), xi(1 - s)
        err = abs(a - b) / max(abs(a), mp.mpf("1e-30"))
        check(f"s={mp.nstr(s, 12)}", err < mp.mpf("1e-30"), f"|xi(s)|={mp.nstr(abs(a), 6)} rel.err={mp.nstr(err, 3)}")
    # xi is real on the critical line
    t = mp.mpf("17.5")
    v = xi(mp.mpc(0.5, t))
    check("xi(1/2+it) is real (t=17.5)", abs(mp.im(v)) < mp.mpf("1e-35") * abs(v), f"xi={mp.nstr(mp.re(v), 15)}")


def smoothN(T):
    """Main term of Riemann--von Mangoldt: T/(2pi) log(T/(2pi e)) + 7/8."""
    return T / TWO_PI * mp.log(T / (TWO_PI * mp.e)) + mp.mpf(7) / 8


def section4():
    print("\n[4] Nontrivial zeros rho_n = 1/2 + i gamma_n and zero counting")
    zeros = []
    for n in range(1, 21):
        rho = mp.zetazero(n)
        zeros.append(rho)
        val = abs(mp.zeta(rho))
        check(f"rho_{n:<2d} = 1/2 + i {mp.nstr(mp.im(rho), 20)}",
              mp.re(rho) == mp.mpf(1) / 2 and val < mp.mpf("1e-30"), f"|zeta(rho)|={mp.nstr(val, 3)}")
    print("  Riemann--von Mangoldt: N(T) = T/2pi log(T/2pi e) + 7/8 + S(T) + O(1/T)")
    for T in (50, 100, 250, 500, 1000):
        N = mp.nzeros(T)
        main = smoothN(mp.mpf(T))
        dev = N - main
        check(f"T={T:<5d} N(T)={N:<4d} main term={mp.nstr(main, 8)}",
              abs(dev) < mp.log(T), f"N-main={mp.nstr(dev, 4)} (< log T = {mp.nstr(mp.log(T), 4)})")
    return zeros


def section5(count):
    print(f"\n[5] Nearest-neighbour spacings of the first {count} zeros (unfolded) vs GUE")
    old = mp.mp.dps
    mp.mp.dps = 20
    gam = [mp.im(mp.zetazero(n)) for n in range(1, count + 1)]
    mp.mp.dps = old
    x = [float(smoothN(g)) for g in gam]
    s = sorted(x[i + 1] - x[i] for i in range(len(x) - 1))
    m = len(s)
    mean = sum(s) / m
    import math
    cdf_gue = lambda u: math.erf(2 * u / math.sqrt(math.pi)) - 4 * u / math.pi * math.exp(-4 * u * u / math.pi)
    cdf_poi = lambda u: 1 - math.exp(-u)
    ks_gue = max(max(abs((i + 1) / m - cdf_gue(v)), abs(i / m - cdf_gue(v))) for i, v in enumerate(s))
    ks_poi = max(max(abs((i + 1) / m - cdf_poi(v)), abs(i / m - cdf_poi(v))) for i, v in enumerate(s))
    small = sum(1 for v in s if v < 0.25) / m
    print(f"  mean unfolded spacing          = {mean:.4f}  (GUE/Poisson normalisation: 1)")
    print(f"  fraction of spacings < 0.25    = {small:.4f}  (GUE surmise: {cdf_gue(0.25):.4f}, Poisson: {cdf_poi(0.25):.4f})")
    print(f"  Kolmogorov-Smirnov vs GUE      = {ks_gue:.4f}")
    print(f"  Kolmogorov-Smirnov vs Poisson  = {ks_poi:.4f}")
    check("mean spacing within 2% of 1", abs(mean - 1) < 0.02)
    check("level repulsion: small-gap fraction far below Poisson", small < 0.5 * cdf_poi(0.25))
    check("GUE surmise fits better than Poisson (KS)", ks_gue < ks_poi / 3)
    # histogram
    bins = [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0]
    print("  bin          empirical   GUE-surmise   Poisson")
    for a, b in zip(bins[:-1], bins[1:]):
        emp = sum(1 for v in s if a <= v < b) / m
        print(f"  [{a:.2f},{b:.2f})  {emp:9.4f}   {cdf_gue(b)-cdf_gue(a):11.4f}   {cdf_poi(b)-cdf_poi(a):7.4f}")


def main():
    count = 1000
    if "--spacings" in sys.argv:
        count = int(sys.argv[sys.argv.index("--spacings") + 1])
    print("TAO VERIFICATION SUITE  --  mpmath", mp.__version__, " working precision", mp.mp.dps, "digits")
    section1()
    section2()
    section3()
    section4()
    section5(count)
    print(f"\nRESULT: {'ALL CHECKS PASSED' if failures == 0 else str(failures) + ' CHECK(S) FAILED'}")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
