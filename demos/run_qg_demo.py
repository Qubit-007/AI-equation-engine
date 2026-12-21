"""Standalone demo for the AI Equation Engine — 30-Gate Quantum Gravity Showcase.

Runs with only the Python standard library + NumPy (no heavy solver or GPU needed):
  python demos/run_qg_demo.py
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np


def phase5_seed11_g(x: np.ndarray, c1: float = 0.444, c2: float = 0.484) -> np.ndarray:
    """Champion symbolic running coupling discovered by the neural->symbolic pipeline."""
    return (1.0 - c1 * (x ** 2)) * np.exp(-c2 * (x ** 2))


def spectral_dimension(sigma: float, c2: float = 0.484) -> float:
    """Exact heat-kernel spectral dimension d_s(sigma) for K(k^2) = k^2 * exp(c2 * k^4)."""
    nodes, weights = np.polynomial.legendre.leggauss(256)

    def _log_val(k: float) -> float:
        return math.log(sigma) + 2.0 * math.log(k) + c2 * (k ** 4) - math.log(45.0)

    k_lo, k_hi = 1e-8, max(1.0, (45.0 / max(c2, 1e-4)) ** 0.25)
    while _log_val(k_hi) < 0.0:
        k_hi *= 2.0
    for _ in range(60):
        mid = 0.5 * (k_lo + k_hi)
        if _log_val(mid) < 0.0:
            k_lo = mid
        else:
            k_hi = mid

    k = 0.5 * k_hi * (nodes + 1.0)
    w = 0.5 * k_hi * weights
    k2 = k * k
    k_op = k2 * np.exp(np.minimum(c2 * (k2 * k2), 700.0))
    ex = np.exp(-np.minimum(sigma * k_op, 700.0))
    num = float(np.sum(w * (k ** 3) * k_op * ex))
    den = float(np.sum(w * (k ** 3) * ex))
    return 2.0 * sigma * num / den


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    summary_path = root / "results" / "phase7_summary.json"
    data = json.loads(summary_path.read_text(encoding="utf-8"))

    print("=== AI Equation Engine: 30-Gate Quantum Gravity Arena ===")
    champ = data["champion"]
    print(f"Champion:  {champ['name']}")
    print(f"Equation:  g(x) = {champ['equation']}  (throat_beta={champ['throat_beta']}, gamma_uv={champ['gamma_uv']})")
    print(f"Result:    {champ['gates_passed']}/{champ['gates_total']} gates passed | score={champ['arena_score']:.2f}")
    print()

    # Live recomputation of core checks on Phase5_Seed_11
    g0 = float(phase5_seed11_g(np.array([0.0]))[0])
    x_bounce = 1.0 / math.sqrt(0.444)
    g_inf = float(phase5_seed11_g(np.array([10.0]))[0])
    ds_uv = spectral_dimension(1e-4)
    ds_ir = spectral_dimension(1e4)
    print("Live analytical / quadrature checks:")
    print(f"  Minkowski GR limit g(0):          {g0:.6f} (exact = 1.0)")
    print(f"  Cosmological bounce root x_b:     {x_bounce:.4f} (g(x_b) = 0, sign-flip)")
    print(f"  UV asymptotic coupling g(10):     {g_inf:.3e} (exponentially vanishes)")
    print(f"  Spectral dimension d_s(1e-4 UV):  {ds_uv:.4f} (dimensional reduction < 2)")
    print(f"  Spectral dimension d_s(1e+4 IR):  {ds_ir:.7f} (emergent 3+1D spacetime)")
    print()

    print("30-Gate Elimination Leaderboard:")
    print(f"  {'Model':24s} {'Gates':>7s} {'Score':>7s}  {'G27':>3s} {'G28':>3s} {'G29':>3s} {'G30':>3s}")
    print("  " + "-" * 58)
    for row in data["scoreboard"]:
        g = row["gates"]
        print(
            f"  {row['name']:24s} {row['gates_passed']:2d}/{row['gates_total']:2d}   "
            f"{row['arena_score']:6.2f}   "
            f"{int(g['qft_weak_gravity_limit']):>3d} {int(g['gauge_ward_anomalies']):>3d} "
            f"{int(g['wald_entropy_microstates']):>3d} {int(g['spectral_dimension_4d']):>3d}"
        )

    print("\nHonest 23-Item Checklist Tally:")
    tally = {"SOLID_PASS": 0, "EFFECTIVE_PASS": 0, "PARTIAL_PROXY": 0, "UNSOLVED": 0}
    for row in data["checklist_audit"]:
        tally[row["status"]] = tally.get(row["status"], 0) + 1
    for k, v in tally.items():
        print(f"  {k:16s}: {v}")


if __name__ == "__main__":
    main()
