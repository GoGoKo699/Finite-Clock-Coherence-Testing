"""Verify finite clock receivers and evaluate discretized rate frontiers."""

import argparse
import json
from math import comb, cos, floor, log, pi, sqrt
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import brentq, minimize
from scipy.special import xlogy


TOLERANCE = 2e-11
SEED = 182051


def signal_statistics(n, p):
    k = np.arange(n + 1)
    word_probability = p**k * (1 - p) ** (n - k)
    multiplicity = np.array([comb(n, int(weight)) for weight in k], dtype=float)
    return word_probability, multiplicity


def projection_error(n, p, w):
    """False acceptance under the independently dephased hypothesis."""
    a, b = signal_statistics(n, p)
    q = np.convolve(b * a, w)
    numerator = np.convolve(b * a**2, w**2)
    return float(np.sum(numerator[q > 0] / q[q > 0]))


def secular_error(n, p, w):
    """Equal-prior Helstrom error from one positive root per occupied sector."""
    a, b = signal_statistics(n, p)
    sector_weights = np.convolve(b * a, w)
    result = 0.0
    for s, q in enumerate(sector_weights):
        if q == 0:
            continue
        k = np.arange(max(0, s - len(w) + 1), min(n, s) + 1)
        d = a[k] * w[s - k] / q
        active = d > 0
        d = d[active]
        counts = b[k][active]
        root = 0.0
        if counts.sum() > 1:
            def secular(r):
                return np.dot(counts, d / (r + d)) - 1

            root = brentq(secular, 0, 1, xtol=1e-15)
        result += q * (1.0 - root) / 2
    return result


def dense_error(n, p, w):
    """Construct both twirled states independently in the charge-word basis."""
    word_charge = np.array([word.bit_count() for word in range(2**n)])
    word_probability = p**word_charge * (1 - p) ** (n - word_charge)
    charge = (word_charge[:, None] + np.arange(len(w))[None, :]).ravel()
    diagonal = (word_probability[:, None] * w[None, :]).ravel()
    amplitude = np.sqrt(diagonal)
    difference = np.outer(amplitude, amplitude) * np.equal.outer(charge, charge)
    difference -= np.diag(diagonal)
    trace_distance = np.abs(np.linalg.eigvalsh(difference)).sum() / 2
    return float((1.0 - trace_distance) / 2)


def random_profile(rng, length, sparse=False):
    w = rng.random(length)
    if sparse:
        w[rng.random(length) < 0.55] = 0
        if not np.any(w):
            w[rng.integers(length)] = 1
    return w / w.sum()


def finite_receivers(rng):
    cases = 0
    maximum_error = 0.0
    minimum_lower_slack = 1.0
    minimum_upper_slack = 1.0
    for n in range(1, 6):
        for length in range(1, 7):
            for p in (0.17, 0.30, 0.50, 0.83):
                for w in (
                    np.full(length, 1 / length),
                    random_profile(rng, length),
                    random_profile(rng, length, sparse=True),
                ):
                    cases += 1
                    exact = secular_error(n, p, w)
                    dense = dense_error(n, p, w)
                    projection = projection_error(n, p, w)
                    maximum_error = max(maximum_error, abs(exact - dense))
                    minimum_lower_slack = min(
                        minimum_lower_slack, exact - projection / 4
                    )
                    minimum_upper_slack = min(
                        minimum_upper_slack, projection / 2 - exact
                    )
                    assert abs(exact - dense) < TOLERANCE
                    assert projection / 4 - TOLERANCE <= exact
                    assert exact <= projection / 2 + TOLERANCE

    for n in range(1, 11):
        for p in (0.21, 0.50, 0.84):
            a, _ = signal_statistics(n, p)
            e = projection_error(n, p, np.ones(1))
            assert abs(e - a.sum()) < TOLERANCE
            overlap = (p**2 + (1 - p)**2)**n
            assert overlap <= e + TOLERANCE
    return {
        "finite_cases": cases,
        "max_dense_secular_residual": maximum_error,
        "min_projection_lower_slack": minimum_lower_slack,
        "min_projection_upper_slack": minimum_upper_slack,
        "no_clock_baseline_cases": 30,
    }


def product_clocks(rng):
    maximum_violation = 0.0
    trials = 0
    for n, m in ((1, 1), (1, 4), (2, 3), (3, 5), (5, 5)):
        for p in (0.16, 0.37, 0.51, 0.86):
            for left_length, right_length in ((1, 4), (2, 3), (5, 5)):
                u = random_profile(rng, left_length)
                v = random_profile(rng, right_length, sparse=True)
                combined = projection_error(n + m, p, np.convolve(u, v))
                blockwise = projection_error(n, p, u) * projection_error(m, p, v)
                maximum_violation = max(maximum_violation, combined - blockwise)
                assert combined <= blockwise + TOLERANCE
                trials += 1
    return {"cases": trials, "largest_positive_violation": maximum_violation}


def one_copy_sine(rng):
    maximum_error = 0.0
    largest_sample_improvement = 0.0
    for span in range(13):
        length = span + 1
        adjacency = np.diag(np.ones(length - 1), k=1)
        adjacency = (adjacency + adjacency.T) / 2
        _, vectors = np.linalg.eigh(adjacency)
        weights = (2 / (span + 2)) * np.sin(
            np.arange(1, span + 2) * pi / (span + 2)
        )**2
        assert np.max(np.abs(weights - vectors[:, -1] ** 2)) < TOLERANCE
        for p in (0.11, 0.34, 0.50, 0.91):
            target = (1 - sqrt(p * (1 - p)) * cos(pi / (span + 2))) / 2
            exact = secular_error(1, p, weights)
            maximum_error = max(maximum_error, abs(target - exact))
            assert abs(target - exact) < TOLERANCE
            for _ in range(12):
                candidate = secular_error(1, p, random_profile(rng, length))
                largest_sample_improvement = max(
                    largest_sample_improvement, target - candidate
                )
                assert candidate + TOLERANCE >= target
    return {
        "sine_cases": 52,
        "sampled_comparisons": 624,
        "max_formula_residual": maximum_error,
        "largest_positive_sample_improvement": largest_sample_improvement,
    }


def divergence(x, p):
    return xlogy(x, x / p) + xlogy(1 - x, (1 - x) / (1 - p))


def tilted_bias(p):
    return p**2 / (p**2 + (1 - p)**2)


class BellmanGrid:
    """Grid on charge j/n and types k/n, h/n for the half-contraction."""

    def __init__(self, n, span, p):
        clock = np.arange(span + 1)
        types = np.arange(n + 1)
        successor = (
            clock[:, None, None] + types[None, :, None] - types[None, None, :]
        )
        self.indices = successor.clip(0, span)
        feasible = (successor >= 0) & (successor <= span)
        d1 = divergence(types / n, p)
        d2 = divergence(types / n, tilted_bias(p))
        cost = d1[None, None, :] - d2[None, :, None]
        self.cost = np.where(feasible, cost, np.inf)

    def apply(self, values):
        continuation = values[self.indices]
        return np.max(np.min(self.cost + continuation, axis=2), axis=1) / 2

    def solve(self, tolerance=5e-14):
        values = np.zeros(self.indices.shape[0])
        for iteration in range(1, 80):
            updated = self.apply(values)
            if np.max(np.abs(values - updated)) <= tolerance:
                residual = float(np.max(np.abs(updated - self.apply(updated))))
                assert residual <= tolerance
                return updated, iteration, residual
            values = updated
        raise AssertionError("The Bellman iteration did not converge")


def check_bellman_envelope(rng):
    rows = []
    for p, n, span in ((0.21, 12, 4), (0.31, 16, 11), (0.42, 24, 24)):
        grid = BellmanGrid(n, span, p)
        fixed_point, steps, residual = grid.solve()
        ideal = -log(p**2 + (1 - p)**2)
        envelope = (2 * log(n + 1) + log(span + 1)) / n
        max_difference = 0.0
        profiles = [fixed_point]
        profiles.extend(rng.uniform(0, 0.50, span + 1) for _ in range(5))
        for values in profiles:
            r = values - min(values)
            w = np.exp(-n * r)
            w /= w.sum()
            delta = 2 * max(grid.apply(r) - r)
            empirical = log(projection_error(n, p, w)) / n + ideal
            max_difference = max(max_difference, abs(delta - empirical))
            assert abs(delta - empirical) <= envelope + TOLERANCE
        normalized_fixed_point = fixed_point - min(fixed_point)
        shift_gap = 2 * max(grid.apply(normalized_fixed_point) - normalized_fixed_point)
        assert abs(shift_gap - min(fixed_point)) < TOLERANCE
        rows.append({
            "p": p, "n": n, "span": span, "profiles": len(profiles),
            "iterations": steps, "fixed_point_residual": residual,
            "max_envelope_difference": max_difference,
            "theoretical_envelope": envelope,
        })
    return rows


def finite_projection_minimum(n, p, span, start):
    per_word, count = signal_statistics(n, p)
    overlap = (p**2 + (1 - p)**2)**n
    binomial = count * per_word
    square_probability = count * per_word**2 / overlap

    def objective(weights):
        q = np.convolve(binomial, weights)
        numerator = np.convolve(square_probability, weights**2)
        value = np.sum(numerator / q)
        gradient = (
            2 * weights * np.correlate(1 / q, square_probability, mode="valid")
            - np.correlate(numerator / q**2, binomial, mode="valid")
        )
        return value, gradient

    optimized = minimize(
        objective,
        start,
        method="SLSQP",
        jac=True,
        bounds=[(1e-12, 1.0)] * (span + 1),
        constraints={
            "type": "eq",
            "fun": lambda weights: np.sum(weights) - 1,
            "jac": lambda weights: np.ones_like(weights),
        },
        options={"ftol": 1e-13, "maxiter": 300},
    )
    assert optimized.success, optimized.message
    assert abs(optimized.x.sum() - 1.0) < TOLERANCE
    actual = projection_error(n, p, optimized.x)
    assert abs(actual / overlap - optimized.fun) < TOLERANCE
    return actual


def frontier_examples():
    rows = []
    p = 0.25
    ideal = -log(p**2 + (1 - p)**2)
    for ratio in (0.25, 0.5, 1.0, 1.5, 2.0):
        for n in (20, 40, 80):
            span = floor(ratio * n)
            grid = BellmanGrid(n, span, p)
            fixed_point, _, residual = grid.solve()
            gap = float(min(fixed_point))
            assert 0 < gap < ideal
            row = {
                "p": p, "span_per_copy": ratio, "n": n, "span": span,
                "bellman_deficit": gap, "bellman_rate": ideal - gap,
                "fixed_point_residual": residual,
            }
            if n == 20:
                r = fixed_point - gap
                profile = np.exp(-n * r)
                profile /= profile.sum()
                candidate = projection_error(n, p, profile)
                optimum = finite_projection_minimum(n, p, span, profile)
                assert optimum <= candidate + TOLERANCE
                row.update({
                    "bellman_profile_finite_rate": -log(candidate) / n,
                    "slsqp_finite_rate": -log(optimum) / n,
                })
            rows.append(row)
    fine = [row["bellman_rate"] for row in rows if row["n"] == 80]
    assert all(a < b for a, b in zip(fine, fine[1:]))
    return rows


def bellman_limits():
    p = 0.25
    ideal = -log(p**2 + (1 - p)**2)
    absent, _, _ = BellmanGrid(40, 0, p).solve()
    assert abs(ideal - absent[0] + log(1 - p)) < TOLERANCE
    unbiased, _, _ = BellmanGrid(40, 40, 0.50).solve()
    assert np.max(np.abs(unbiased)) < TOLERANCE

    gaps = []
    for ratio in (1.0, 2.0, 3.0, 4.0):
        n = 40
        fixed_point, _, residual = BellmanGrid(n, round(ratio * n), p).solve()
        gap = float(min(fixed_point))
        assert gap > 0
        entry = {
            "span_per_copy": ratio,
            "bellman_deficit": gap,
            "fixed_point_residual": residual,
        }
        if gaps:
            entry["preceding_unit_log_slope"] = log(
                gaps[-1]["bellman_deficit"] / gap
            )
        gaps.append(entry)
    return {
        "p": p,
        "n": 40,
        "unassisted_rate": float(ideal - absent[0]),
        "ideal_rate": ideal,
        "unbiased_deficit": float(min(unbiased)),
        "predicted_large_span_log_slope": log(2) / (p - tilted_bias(p)),
        "large_span_grid_examples": gaps,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write the JSON report here")
    args = parser.parse_args()
    rng = np.random.default_rng(SEED)
    report = {
        "seed": SEED,
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "finite_receivers": finite_receivers(rng),
        "product_clocks": product_clocks(rng),
        "one_copy": one_copy_sine(rng),
        "bellman_envelope": check_bellman_envelope(rng),
        "frontier": frontier_examples(),
        "bellman_limits": bellman_limits(),
    }
    rendered = json.dumps(report, indent=2, allow_nan=False) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
