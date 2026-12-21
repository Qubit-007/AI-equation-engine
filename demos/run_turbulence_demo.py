"""Standalone demo summarizing the OpenFOAM 3D Turbulence Closure benchmark.

Runs with only the Python standard library:
  python demos/run_turbulence_demo.py
"""

from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    summary_path = root / "results" / "openfoam_summary.json"
    data = json.loads(summary_path.read_text(encoding="utf-8"))

    print("=== AI Equation Engine: OpenFOAM 3D Turbulence Closure Benchmark ===")
    exprs = data.get("champion_expressions", {})
    if exprs:
        print("Discovered symbolic expressions:")
        for k, v in exprs.items():
            print(f"  {k:10s} = {v}")
    print()

    cases = data.get("cases", {})
    for case_name, models in cases.items():
        print(f"Geometry: {case_name}")
        for m_name, rec in models.items():
            conv = rec.get("converged", False)
            met = rec.get("metrics", {})
            if case_name == "fp_case":
                val = met.get("mean_Uplus_RMSE_vs_DNS", float("nan"))
                print(f"  {m_name:20s} | conv={str(conv):5s} | U+ RMSE={val:.4f}")
            elif case_name == "squareDuct_Re_2000":
                ux = met.get("Ux_RMSE", float("nan"))
                imp = met.get("Ux_imp_pct", 0.0)
                print(f"  {m_name:20s} | conv={str(conv):5s} | Ux RMSE={ux:.4e} ({imp:+5.1f}%)")
            else:
                u = met.get("U_vec_RMSE", float("nan"))
                imp = met.get("U_vec_imp_pct", 0.0)
                print(f"  {m_name:20s} | conv={str(conv):5s} | U RMSE={u:.4e} ({imp:+5.1f}%)")
        print()


if __name__ == "__main__":
    main()
