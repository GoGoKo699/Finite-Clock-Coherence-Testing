"""Independent finite checks for the mean-energy theorems (run from repo root)."""
import argparse
import json
from math import exp, factorial, log, sqrt
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import gammaln, logsumexp

from verify import BellmanGrid

TOL = 2e-11


def intercept(p, t):
    """56 terms give a uniform truncation error at most 2**(-56) log((1-p)/Z)."""
    u = p*p / (p*p + (1-p)**2)
    return sum(log((1-u+u*exp(-2**k*t)) / (1-p+p*exp(-2**k*t))) / 2**k
               for k in range(1, 57))


def scalar(p, ratio):
    B = log((1-p) / (p*p+(1-p)**2))
    if ratio == 0:
        return B
    optimum = minimize_scalar(lambda t: t*ratio-intercept(p, t),
                              bounds=(0, B/ratio), method="bounded",
                              options={"xatol": 1e-13})
    assert optimum.success
    return -optimum.fun


def compare_frontiers():
    # The inherited lattice method works with divergences and feasible charge
    # transitions. The new scalar optimization has no lattice and no recursion.
    errors = []
    for p in (0.15, 0.25, 0.4):
        for ratio in (0.0, 0.2, 0.5, 0.8):
            grid = BellmanGrid(100, round(100*ratio), p)
            profile, _, _ = grid.solve()
            errors.append(abs(min(profile)-scalar(p, ratio)))
    assert max(errors) < 0.0003  # finite grid comparison only
    return {"cases": len(errors), "max_grid_difference": max(errors),
            "quarter_bias_deficit_at_0.01": scalar(0.25, 0.01)}


def word_test(n, p, w):
    """Enumerate strings, preserving their degeneracies before sector projection."""
    groups = {}
    for string in range(2**n):
        k = string.bit_count()
        mass = p**k * (1-p)**(n-k)
        for j, weight in enumerate(w):
            if weight > 0:
                groups.setdefault(k+j, []).append(mass*weight)
    projection = error = lower = 0.
    for values in groups.values():
        d = np.array(values)
        v = np.sqrt(d)
        difference = np.outer(v, v)-np.diag(d)
        error += (d.sum()-np.linalg.eigvalsh(difference)[-1])/2
        projection += d@d/d.sum()
        lower += (d@d)/(d.sum()+d.max())/2
    assert lower-TOL <= error <= projection/2+TOL
    if p < 0.5:
        mean = np.arange(len(w))@w
        ratio = projection/(p*p+(1-p)**2)**n
        for t in (0.01, 0.5, 2., 8.):
            moment = w@np.exp(-t*np.arange(len(w)))
            assert log(ratio)+TOL >= n*intercept(p, t) + log(moment)
        assert log(ratio)+TOL >= n*scalar(p, mean/n)
    return error, projection


def scaled_bounds(n, p, w):
    """Full-sector lower and upper bounds in units of (1-p)^n; no tail cutoff."""
    k = np.arange(n+1)
    logs = k*log(p/(1-p))
    multiplicity = gammaln(n+1)-gammaln(k+1)-gammaln(n-k+1)
    q = np.full(n+len(w), -np.inf)
    c = np.full_like(q, -np.inf)
    peak = np.full_like(q, -np.inf)
    words = np.zeros_like(q, dtype=int)
    for j, weight in enumerate(w):
        if weight <= 0:
            continue
        sl = slice(j, j+n+1)
        words[sl] += np.where((k == 0) | (k == n), 1, 2)  # count up to two
        d = logs + log(weight)
        q[sl] = np.logaddexp(q[sl], multiplicity+d)
        c[sl] = np.logaddexp(c[sl], multiplicity+2*d)
        peak[sl] = np.maximum(peak[sl], d)
    active = np.isfinite(q)
    upper = np.exp(c[active]-q[active])/2
    lower = upper/(1+np.exp(peak[active]-q[active]))
    # A single word makes the hypotheses identical.
    lower[words[active] == 1] = upper[words[active] == 1]
    return float(lower.sum()), float(upper.sum())


def finite_checks():
    rng = np.random.default_rng(4541)
    cases = 0
    residual = 0.
    for n in (1, 2, 4, 6):
        for p in (0.15, 0.25, 0.4, 0.75):
            for weights in ([1.], [0.5, 0.5], [0., 1., 0., 0.25], rng.random(5)):
                w = np.array(weights)/sum(weights)
                exact, projection = word_test(n, p, w)
                lower, upper = scaled_bounds(n, p, w)
                unit = (1-p)**n
                residual = max(residual, abs(2*upper*unit-projection))
                assert lower*unit-TOL <= exact <= upper*unit+TOL
                cases += 1
    assert residual < TOL
    return {"word_cases": cases, "max_projection_residual": residual}


def staircase():
    p = 0.25
    rho = p/(1-p)
    A = 1/(1-rho)
    rows = []
    for cap in (0.5, 1., 1.5, 2., 2.5, 3.):
        m = int(cap)
        c = m+1-cap
        H = factorial(m)*A**(m+1)/rho**m
        target = c*sqrt(A*H) if m else c*A/2
        for n in (128, 1024, 16384):
            w = np.zeros(m+2)
            w[m] = c
            w[m+1] = 1-c
            if m:
                w[0] = c*sqrt(H/A)*n**(-m/2)
                w[m] -= w[0]
            assert min(w) >= 0 and abs(w.sum()-1) < TOL
            assert np.arange(len(w))@w <= cap+TOL
            lo, hi = (v*n**(m/2) for v in scaled_bounds(n, p, w))
            assert 0 < lo <= hi
            if n == 16384:
                assert max(abs(lo/target-1), abs(hi/target-1)) < 0.06
            rows.append(dict(cap=cap, n=n, lower=lo, upper=hi, limit=target))
    return rows


def geometric():
    """Check the infinite geometric tail by summing its repeating sectors exactly."""
    p = 0.75
    rows = []
    for n in (8, 32, 128, 512):
        cap = exp(-sqrt(n))
        delta = cap/n
        a = exp(-1/n)
        v0 = 1-a
        w = delta*v0*np.exp(-np.arange(n+2)/n)
        w[0] += 1-delta
        assert delta*a/v0 <= cap+TOL
        k = np.arange(n+1)
        log_mass = k*log(p)+(n-k)*log(1-p)
        count = gammaln(n+1)-gammaln(k+1)-gammaln(n-k+1)
        terms = []
        for s in range(n+2):
            valid = k <= s
            d = log_mass[valid]+np.log(w[s-k[valid]])
            terms.append(logsumexp(count[valid]+2*d)-logsumexp(count[valid]+d))
        # At s>n all clock positions are positive. Each shift multiplies
        # this sector contribution by exactly exp(-1/n).
        terms[-1] -= log(v0)
        log_collision = float(logsumexp(terms))
        log_R = log_collision - n*log(p*p+(1-p)**2)
        m = int(n*p)
        log_pm = count[m]+log_mass[m]
        bound = (n+1)+exp(1-log_pm)/(delta*v0)
        assert -TOL <= log_R <= log(bound)+TOL
        rows.append(dict(n=n, cap=cap, projection_rate=-log_collision/n))
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = {"finite": finite_checks(), "frontiers": compare_frontiers(),
              "staircase": staircase(), "geometric": geometric()}
    report = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(report+"\n")
    else:
        print(report)
