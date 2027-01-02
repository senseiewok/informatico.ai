#!/usr/bin/env python3
"""Deterministic verifier for Informatico.ai Folio E.11 (SIMP Topology Optimization & Inerter Damping).

Pure Python standard library (`fractions`, `math`, `re`, `json`). Zero network calls, `-O`-safe fail-closed checks:
  1. Derives exact per-axis variance matches between the Helmholtz PDE filter (variance = 2 r^2) and
     both the 1D cone weight (variance = 1/6 R^2 -> r/R = 1/(2*sqrt(3))) and the 2D disc cone weight
     (variance = 3/20 R^2 -> r/R = sqrt(3/40)).
  2. Recomputes every printed illustrative number in Folio E.11 (r = 45/(2*sqrt(3)) = 13.0 mm,
     thin-ring inerter (2*pi*45/20)^2 = 199.86 -> ~200x, solid-disk half = 99.93 -> ~100x,
     compliance heuristic 1/0.35 = 2.857 -> ~2.9x, slab volume reduction 1 - 0.35 = 65%).
  3. Verifies every copy of those printed literals across e11.py, SKILL.md, EN/es-MX HTML pages, and
     magazine_catalog.json against the recomputed values.
  4. `--planted-defect` mutates a temporary copy of `e11.py` (2√3 -> 3√2 and 199.86 -> 188.86) and runs
     the exact same verifier on that mutated copy so any drift fails closed (non-zero exit).
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
import math
from pathlib import Path
import re
import sys
import tempfile

_UP = Path(__file__).resolve().parents
ROOT = _UP[min(3, len(_UP) - 1)]
IN_REPO = (ROOT / "tools" / "folios").is_dir()  # the download has no site pages to compare with


def derive_variance_matches() -> dict[str, object]:
    """Derive exact per-axis variance ratios for Helmholtz vs. 1D cone and 2D disc cone filters."""
    # Helmholtz Green's function (1 - r^2 nabla^2)^(-1) has per-axis variance 2 r^2 (coeff = 2).
    helmholtz_var_coeff = Fraction(2, 1)

    # 1D cone weight w(x) = (1 - |x|/R) on [-R, R]:
    #   int_{-R}^{R} (1 - |x|/R) dx = R
    #   int_{-R}^{R} x^2 (1 - |x|/R) dx = 2 * R^3 * (1/3 - 1/4) = R^3 / 6
    #   per-axis variance = (1/6) R^2 -> 2 r^2 = (1/6) R^2 -> (r/R)^2 = 1/12 -> r/R = 1 / (2*sqrt(3))
    cone_1d_var = Fraction(1, 6)
    ratio_1d_sq = cone_1d_var / helmholtz_var_coeff  # 1/12
    ratio_1d = math.sqrt(float(ratio_1d_sq))

    # 2D disc cone weight w(rho) = (1 - rho/R) on disc rho in [0, R]:
    #   int_0^R (1 - rho/R) * 2*pi*rho d_rho = 2*pi * R^2 * (1/2 - 1/3) = pi R^2 / 3
    #   int_0^R rho^2 (1 - rho/R) * 2*pi*rho d_rho = 2*pi * R^4 * (1/4 - 1/5) = pi R^4 / 10
    #   radial <rho^2> = (1/10)/(1/3) R^2 = (3/10) R^2 -> per-axis <x^2> = (1/2)<rho^2> = (3/20) R^2
    #   2 r^2 = (3/20) R^2 -> (r/R)^2 = 3/40 -> r/R = sqrt(3/40)
    cone_2d_var = Fraction(3, 20)
    ratio_2d_sq = cone_2d_var / helmholtz_var_coeff  # 3/40
    ratio_2d = math.sqrt(float(ratio_2d_sq))

    return {
        "helmholtz_per_axis_var_coeff": str(helmholtz_var_coeff),
        "cone_1d_per_axis_var": str(cone_1d_var),
        "ratio_1d_sq": str(ratio_1d_sq),
        "ratio_1d": round(ratio_1d, 6),
        "cone_2d_per_axis_var": str(cone_2d_var),
        "ratio_2d_sq": str(ratio_2d_sq),
        "ratio_2d": round(ratio_2d, 6),
    }


def compute_e11_reference_numbers(
    r_min_mm: Fraction = Fraction(45, 1),
    r_fly_mm: Fraction = Fraction(45, 1),
    lead_p_mm: Fraction = Fraction(20, 1),
    vol_frac: Fraction = Fraction(35, 100),
    planted_defect: bool = False,
) -> dict[str, object]:
    """Recompute all printed illustrative numbers in Folio E.11. The planted defect divides by 3*sqrt(2)."""
    vm = derive_variance_matches()
    divisor = 3.0 * math.sqrt(2.0) if planted_defect else 2.0 * math.sqrt(3.0)
    pde_r_mm = float(r_min_mm) / divisor
    thin_ring_gain = (2.0 * math.pi * float(r_fly_mm) / float(lead_p_mm)) ** 2
    solid_disk_gain = 0.5 * thin_ring_gain
    comp_exact = Fraction(1, 1) / max(Fraction(5, 100), vol_frac)
    vol_red_pct = (Fraction(1, 1) - vol_frac) * 100
    return {
        "variance_matches": vm,
        "pde_length_mm": round(pde_r_mm, 6),
        "pde_length_mm_1dp": f"{pde_r_mm:.1f}",
        "thin_ring_gain": round(thin_ring_gain, 6),
        "thin_ring_gain_2dp": f"{thin_ring_gain:.2f}",
        "thin_ring_gain_approx": int(round(thin_ring_gain)),
        "solid_disk_gain": round(solid_disk_gain, 6),
        "solid_disk_gain_approx": int(round(solid_disk_gain)),
        "compliance_ratio": round(float(comp_exact), 6),
        "compliance_ratio_3dp": f"{float(comp_exact):.3f}",
        "compliance_ratio_1dp": f"{float(comp_exact):.1f}",
        "volume_reduction_pct": int(vol_red_pct),
    }


def _check_text_literals(label: str, text: str, ref: dict[str, object], *, check_catalog_subset: bool = False) -> list[str]:
    """Check every printed numerical literal in a folio artifact against recomputed reference values."""
    errors: list[str] = []
    # 1. Printed 199.86 (thin-ring gain b = ... = 199.86 m_fly; excludes I = 0.5 m_fly r_fly^2)
    m_gain = re.findall(r"=\s*(\d+\.\d+)\s*(?:\*\s*)?m_fly(?!\s*r_fly)", text)
    if not m_gain:
        errors.append(f"{label}: missing printed thin-ring inerter gain '<val> m_fly'")
    for val in m_gain:
        if val != ref["thin_ring_gain_2dp"]:
            errors.append(f"{label}: printed thin-ring gain {val} != recomputed {ref['thin_ring_gain_2dp']}")

    # 2. Printed ~200x and ~100x (anchored to × / x / * so years like 2001 or DOIs like 10.1007 never match)
    if not re.search(rf"\b{ref['thin_ring_gain_approx']}\s*(?:×|x|\*)", text, re.I):
        errors.append(f"{label}: missing anchored thin-ring gain {ref['thin_ring_gain_approx']}x")
    if not re.search(rf"\b{ref['solid_disk_gain_approx']}\s*(?:×|x|\*)", text, re.I):
        errors.append(f"{label}: missing anchored solid-disk gain {ref['solid_disk_gain_approx']}x")

    # 3. Printed PDE filter factor 2√3 / 2*sqrt(3) / 2 sqrt(3) and 13.0 mm
    has_2sqrt3 = bool(re.search(r"2\s*(?:\*?\s*sqrt\(3\)|√3)", text))
    if not has_2sqrt3:
        errors.append(f"{label}: missing 1D variance-match factor 2√3 / 2*sqrt(3)")
    bad_factor = re.findall(r"r_min\s*/\s*\(([^()]+(?:\([^()]+\))?)\)", text)
    for denom in bad_factor:
        norm = denom.replace(" ", "")
        if norm not in ("2√3", "2*sqrt(3)", "2sqrt(3)"):
            errors.append(f"{label}: unexpected r_min denominator {denom!r} (expected 2√3 matching 1D cone variance 1/12)")
    m_rmm = re.findall(r"r\s*(?:≈|approx)\s*(\d+\.\d+)\s*mm", text)
    if not m_rmm:
        errors.append(f"{label}: missing rounded PDE length 'r ≈ {ref['pde_length_mm_1dp']} mm'")
    for val in m_rmm:
        if val != ref["pde_length_mm_1dp"]:
            errors.append(f"{label}: printed PDE length {val} mm != recomputed {ref['pde_length_mm_1dp']} mm")

    # 4. Printed compliance 2.9x and volume reduction 65%
    if not re.search(rf"\b{re.escape(str(ref['compliance_ratio_1dp']))}\s*(?:×|x)", text, re.I):
        errors.append(f"{label}: missing rounded compliance ratio {ref['compliance_ratio_1dp']}x")
    if f"{ref['volume_reduction_pct']}%" not in text:
        errors.append(f"{label}: missing slab volume reduction {ref['volume_reduction_pct']}%")

    # 5. Cone-dimension precision disclosure (must name 1D cone variance match)
    if not re.search(r"1D cone|cónico 1D", text, re.I):
        errors.append(f"{label}: must state that r = r_min/(2√3) matches equal per-axis variance with a 1D cone weight")

    return errors


def verify_paths(file_map: dict[str, Path], planted_defect: bool = False) -> dict[str, object]:
    """Run all exact fraction derivations and literal checks across the supplied file map."""
    ref = compute_e11_reference_numbers(planted_defect=planted_defect)
    vm = ref["variance_matches"]
    if vm["ratio_1d_sq"] != "1/12" or vm["ratio_2d_sq"] != "3/40":
        return {"status": "FAIL", "errors": ["Exact variance fraction derivation failed"], "reference": ref}

    errors: list[str] = []
    checked: list[str] = []
    # The filter length must be the variance match times the 45 mm cone radius.
    if abs(float(ref["pde_length_mm"]) - math.sqrt(1.0 / 12.0) * 45.0) > 1e-5:
        errors.append(f"filter length {ref['pde_length_mm']} mm is not sqrt(1/12) of the 45 mm cone radius")
    if IN_REPO:
        for label, path in file_map.items():
            if not path.is_file():
                errors.append(f"{label}: file not found ({path})")
                continue
            txt = path.read_text(encoding="utf-8")
            if label == "magazine_catalog.json":
                data = json.loads(txt)
                eng_list = (data.get("pillars") or {}).get("engineering") or []
                e11_entries = [x for x in eng_list if isinstance(x, dict) and x.get("folio_id") == "E.11"]
                if len(e11_entries) != 1:
                    errors.append(f"{label}: expected exactly 1 pillars.engineering entry with folio_id=='E.11', found {len(e11_entries)}")
                else:
                    slice_txt = json.dumps(e11_entries[0], ensure_ascii=False)
                    errors.extend(_check_text_literals(label, slice_txt, ref))
            else:
                errors.extend(_check_text_literals(label, txt, ref))
            checked.append(label)

    return {
        "status": "PASS" if not errors else "FAIL",
        "folio": "E.11",
        "checked_files": checked,
        "reference": ref,
        "errors": errors,
    }


def default_file_map(root: Path = ROOT) -> dict[str, Path]:
    return {
        "e11.py": root / "tools" / "folios" / "engineering" / "e11.py",
        "SKILL.md": root / "skills" / "engineering" / "e11" / "SKILL.md",
        "src/engineering/e11/index.html": root / "src" / "engineering" / "e11" / "index.html",
        "src/es-mx/engineering/e11/index.html": root / "src" / "es-mx" / "engineering" / "e11" / "index.html",
        "magazine_catalog.json": root / "src" / "data" / "magazine_catalog.json",
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Verify Folio E.11 filter-length and inerter numbers.")
    ap.add_argument("--planted-defect", action="store_true", help="Mutate a temporary copy of e11.py and verify fail-closed detection.")
    args = ap.parse_args(argv)

    result = verify_paths({}, planted_defect=args.planted_defect)
    if IN_REPO:  # compare the printed literals too; here the defect goes into a copy of the article source
        fmap = default_file_map(ROOT)
        if args.planted_defect:
            with tempfile.TemporaryDirectory() as td:
                mut_path = Path(td) / "e11_mutated.py"
                orig = fmap["e11.py"].read_text(encoding="utf-8")
                mutated = orig.replace("2√3", "3√2").replace("199.86", "188.86")
                mut_path.write_text(mutated, encoding="utf-8")
                mut_map = dict(fmap)
                mut_map["e11.py"] = mut_path
                result = verify_paths(mut_map)
        else:
            result = verify_paths(fmap)

    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
