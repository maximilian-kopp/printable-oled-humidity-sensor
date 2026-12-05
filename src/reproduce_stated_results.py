#!/usr/bin/env python3
"""Arithmetic checks on the values in data/panel-summary-results.csv.

Only relationships that can be checked from numbers printed in the manuscript's
text are tested here (for example, the relative increase from 1021 to 1550
cd/m2, and the nominal bending strain from the stack thickness). Quantities
that need the raw sweeps are covered by analyze_d1.py when the appendix tables
are present in data/.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data" / "panel-summary-results.csv"


def load() -> dict[str, float | str]:
    with DATA.open(encoding="utf-8") as f:
        lines = [ln for ln in f if not ln.startswith("#") and ln.strip()]
    out = {}
    for row in csv.DictReader(lines):
        try:
            out[row["quantity"]] = float(row["value"])
        except ValueError:
            out[row["quantity"]] = row["value"]
    return out


def check(name: str, ok: bool, detail: str) -> bool:
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    return ok


def main() -> int:
    v = load()
    results = []

    l30, l90 = v["luminance_30_rh"], v["luminance_90_rh_humidity_sweep"]
    rel = 100 * (l90 - l30) / l30
    results.append(check("relative increase 30 -> 90% RH", round(rel, 1) == v["relative_increase_30_to_90_rh"],
                         f"100 x (1550 - 1021) / 1021 = {rel:.2f}% (stated {v['relative_increase_30_to_90_rh']}%)"))

    l90_vs = v["luminance_voltage_sweep_90_rh_800vpp"]
    rel_vs = 100 * (l90_vs - l30) / l30
    results.append(check("relative increase in the voltage sweep at 800 Vpp", round(rel_vs, 1) == v["relative_increase_in_voltage_sweep_800vpp"],
                         f"100 x (1160 - 1021) / 1021 = {rel_vs:.2f}% (stated {v['relative_increase_in_voltage_sweep_800vpp']}%)"))

    span = l90 - l30
    hyst = 100 * 23 / span
    results.append(check("hysteresis as a share of the span", round(hyst, 2) == v["hysteresis_max_branch_difference"],
                         f"100 x 23 / {span:.0f} = {hyst:.2f}% (stated {v['hysteresis_max_branch_difference']}%)"))

    share = 100 * 476 / span
    results.append(check("share of the increase above 70% RH", round(share) == v["share_of_increase_between_70_and_90_rh"],
                         f"476 / {span:.0f} = {share:.1f}% (stated about {v['share_of_increase_between_70_and_90_rh']:.0f}%)"))

    t = v["stack_thickness_total"]
    strain = 100 * (t * 1e-6) / (2 * 10e-3)
    results.append(check("nominal bending strain at 10 mm radius", round(strain, 2) == v["nominal_outer_surface_strain_10mm_radius"],
                         f"t / (2R) = {t:.0f} um / (2 x 10 mm) = {strain:.2f}% (stated {v['nominal_outer_surface_strain_10mm_radius']}%)"))

    r0, r1 = v["sheet_resistance_before_cycling"], v["sheet_resistance_after_500_cycles"]
    change = 100 * (r1 - r0) / r0
    results.append(check("sheet-resistance increase after 500 bends", round(change) == 19,
                         f"({r1} - {r0}) / {r0} = {change:.1f}% (manuscript: 19%)"))

    results.append(check("functional devices in the batch", v["devices_functional_in_batch"] <= v["devices_fabricated_in_batch"],
                         f"{v['devices_functional_in_batch']:.0f} of {v['devices_fabricated_in_batch']:.0f}"))

    print("RESULT:", "PASS" if all(results) else "FAIL")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
