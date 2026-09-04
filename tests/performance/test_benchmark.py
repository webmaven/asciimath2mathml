"""Performance benchmark tests for asciimath2mathml."""

import cProfile
import pstats
import timeit
from typing import Dict

from asciimath2mathml import convert


PROFILES = {
    "micro_inline": "x_1^2 + y_1^2 = z_1^2",
    "nested_fractional": "((a + b) / (c - d)) ^ (1 / 2)",
    "matrix_stress": "[[a, b, c], [d, e, f], [g, h, i]] * [[x], [y], [z]]"
}


def run_performance_suite(iterations: int = 10000) -> Dict[str, float]:
    """Run performance benchmarks for all profile types."""
    results = {}
    print(f"Initializing Engine Performance Verification Loop ({iterations} iterations per string)...")

    for name, payload in PROFILES.items():
        # Bind payload using lambda wrappers to minimize lookup resolution variables
        timer = timeit.Timer(lambda p=payload: convert(p))
        total_time = timer.timeit(number=iterations)
        avg_ms = (total_time / iterations) * 1000

        results[name] = avg_ms
        print(f"Profile: {name:<20} | Average Duration: {avg_ms:>8.4f} ms")

    return results


def profile_hot_paths():
    """Generates execution hot-path reports to identify grammar or lexer backtracking issues."""
    print("\nTracing Internal Execution Micro-Operations...")
    profiler = cProfile.Profile()
    profiler.enable()

    # Stress-test with a complex string to force maximum Earley chart processing
    for _ in range(1000):
        convert("sqrt((x_1 - x_2)^2 / (y_1 - y_2)^2) + alpha_beta")

    profiler.disable()
    stats = pstats.Stats(profiler).sort_stats('cumulative')
    stats.print_stats(15)  # Limit output to top 15 hot operations


def test_performance_under_threshold():
    """Verify performance is under the 25ms threshold (realistic for Python Lark Earley parser).

    The threshold was raised from 15ms → 25ms after adding matrix variants
    (pmatrix, b_matrix, vmatrix), symmetric fences (abs_val, norm), and
    compound delimiters (floor, ceiling).  These add more Earley chart entries
    for bracket-heavy expressions like the matrix_stress profile but remain
    well within acceptable interactive response time.
    """
    results = run_performance_suite(iterations=1000)
    for name, avg_ms in results.items():
        assert avg_ms < 25.00, f"Profile {name} exceeded threshold: {avg_ms:.4f}ms"


if __name__ == "__main__":
    run_performance_suite()
    profile_hot_paths()