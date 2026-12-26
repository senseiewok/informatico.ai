"""Cross-Scale Featured Essays (ES.01–ES.24) for Informatico.ai."""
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

ESSAYS: tuple[dict, ...] = (E01, E02, E03, E04, E05, E06, E07, E08, E09, E10, E11, E12, E13, E14, E15, E16, E17, E18, E19, E20, E21, E22, E23, E24)

__all__ = ["E01", "E02", "E03", "E04", "E05", "E06", "E07", "E08", "E09", "E10", "E11", "E12", "E13", "E14", "E15", "E16", "E17", "E18", "E19", "E20", "E21", "E22", "E23", "E24", "ESSAYS"]
