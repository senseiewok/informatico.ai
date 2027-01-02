"""Cross-Scale Featured Essays (ES.01–ES.26) for Informatico.ai."""
from __future__ import annotations

from .e01_mesoscopic import ESSAY as E01
from .e02_derived_not_measured import ESSAY as E02
from .e03_barriers_pores_clocks import ESSAY as E03
from .e04_tensegrity_microcausality import ESSAY as E04
from .e05_islands_conditional_survival import ESSAY as E05
from .e06_coupled_constraints_proof import ESSAY as E06
from .e07_parallel_hybrid_horizon import ESSAY as E07
from .e08_schur_identifiability import ESSAY as E08
from .e09_multipartite_witnesses import ESSAY as E09
from .e10_four_gate_sieve import ESSAY as E10
from .e11_seven_gate_crown import ESSAY as E11
from .e12_cycle_affinity_gates import ESSAY as E12
from .e13_embedding_steric_sieve import ESSAY as E13
from .e14_porosity_throat_sieve import ESSAY as E14
from .e15_diffusive_lag_sieve import ESSAY as E15
from .e16_damping_paradox_resonance_sieve import ESSAY as E16
from .e17_impedance_quarter_wave_bragg_sieve import ESSAY as E17
from .e18_how_to_trust_this import ESSAY as E18
from .e19_buckling_imperfection_snap_through_sieve import ESSAY as E19
from .e20_bigger_cooler_cools_less import ESSAY as E20
from .e21_satellite_that_never_set import ESSAY as E21
from .e22_air_pressure_rises_as_you_climb import ESSAY as E22
from .e23_fracture_size_effect_fatigue_sieve import ESSAY as E23
from .e24_capillary_wicking_kelvin_hysteresis_sieve import ESSAY as E24
from .e25_humid_air_cools_wet_cloth import ESSAY as E25
from .e26_stronger_wind_feels_warmer import ESSAY as E26

ESSAYS: tuple[dict, ...] = (E01, E02, E03, E04, E05, E06, E07, E08, E09, E10, E11, E12, E13, E14, E15, E16, E17, E18, E19, E20, E21, E22, E23, E24, E25, E26)

# The section each essay belongs to: its mark in the menu, its name on the Latest page and the hub that lists it.
_SECTIONS = {
    "physics": (E01, E03, E05, E06, E07, E09, E10, E11, E12, E17, E21, E22, E24),
    "math": (E02, E08, E13, E18),
    "architecture": (E04,),
    "engineering": (E14, E15, E16, E19, E20, E23, E25, E26),
}
for _pillar, _essays in _SECTIONS.items():
    for _e in _essays:
        _e["pillar"] = _pillar
_placed = [_e["code"] for _group in _SECTIONS.values() for _e in _group]
if sorted(_placed) != sorted(_e["code"] for _e in ESSAYS):
    raise ValueError("every essay belongs in exactly one section: add a new one to _SECTIONS in folios/essays/__init__.py")

# Order inside one day, most welcoming story first. A slug not listed comes after these, latest code first.
SAME_DAY_ORDER = (
    "bigger-cooler-cools-less",
    "air-pressure-rises-as-you-climb",
    "fracture-size-effect-fatigue-sieve",
    "satellite-that-never-set",
)


def first_published(essay: dict) -> str:
    """The day an essay first appeared. "date" is the day of its last revision, so it only stands in when an essay
    has no "published" of its own."""
    return str(essay.get("published") or essay["date"])


def same_day_rank(slug: str) -> int:
    return SAME_DAY_ORDER.index(slug) if slug in SAME_DAY_ORDER else len(SAME_DAY_ORDER)


def essay_headline(essay: dict) -> tuple[str, str]:
    """(English, es-MX) title for lists: the plain headline when an essay has one, its own title otherwise."""
    return essay.get("headline_en") or essay["title_en"], essay.get("headline_es") or essay["title_es"]


def newest_first(essays=ESSAYS) -> list[dict]:
    """By the day of first publication, newest at the top; inside one day, SAME_DAY_ORDER and then the latest code."""
    return sorted(essays, key=lambda e: (first_published(e), -same_day_rank(e["slug"]), e["code"]), reverse=True)


__all__ = ["essay_headline", "first_published", "newest_first", "same_day_rank", "E01", "E02", "E03", "E04", "E05", "E06", "E07", "E08", "E09", "E10", "E11", "E12", "E13", "E14", "E15", "E16", "E17", "E18", "E19", "E20", "E21", "E22", "E23", "E24", "E25", "E26", "ESSAYS"]
