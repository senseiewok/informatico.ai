"""What each standalone checker compares itself with. Read by tools/standalone_checkers.py; edit by hand.

`expected` rows are (what it is, the value as the article prints it, where it is in the checker's JSON, how to print it).
`files` are the data files the checker reads. `only` names the one tool whose checks go into the download.
"""
from __future__ import annotations

CHECKERS: dict[str, dict] = {
    "skills/architecture/a02/verify_a02_reciprocal_nexorade.py": {
        "title": "Reciprocal Timber Gridshells (Nexorades), Eccentric Lap Moments, and 1:5 Shear-Block Joinery",
        "page": "architecture/a02/",
        "expected": [
            ("lap lever arm at L = 1.493 m, λ = 0.25 (m)", "0.373", "default_summary.arm_a_m", "{:.3f}"),
            ("pin-contact lap bending moment at V_lap = 18.4 kN, λ = 0.25 (kN·m)", "5.15", "default_summary.m_lap_kn_m", "{:.2f}"),
            ("moment-scaled browser surrogate at reference", "0.640", "default_summary.util_surrogate", "{:.3f}"),
            ("illustrative buckling-ratio surrogate at reference", "3.74", "default_summary.sf_surrogate", "{:.2f}"),
            ("surrogate 1.000 crossover lap shear at λ = 0.25 (kN)", "28.75", "default_summary.v_lap_crossover_kn", "{:.2f}"),
            ("minimum slider-grid lap moment at λ = 0.15, V_lap = 8.0 kN (kN·m)", "1.52", "default_summary.m_lap_grid_min_kn_m", "{:.2f}"),
            ("maximum slider-grid lap moment at λ = 0.45, V_lap = 32.0 kN (kN·m)", "11.82", "default_summary.m_lap_grid_max_kn_m", "{:.2f}"),
        ],
    },
    "skills/architecture/a03/verify_a03_stack_buoyancy.py": {
        "title": "Double-Skin Facade Buoyancy Stack Ventilation, Cavity Plumes, and 1:5 Acoustic Damper Louvers",
        "page": "architecture/a03/",
        "expected": [
            ("open-vent cavity temperature rise at 650 W/m² (K)", "11.2", "default_summary.playground_default_dt_k", "{:.1f}"),
            ("buoyancy stack draft, 9.0 m cavity (Pa)", "3.92", "default_summary.dp_boussinesq_pa", "{:.2f}"),
            ("induced cavity velocity (m/s)", "0.84", "default_summary.velocity_m_s", "{:.2f}"),
            ("hourly airflow per meter of width (m³/h·m)", "142", "default_summary.flow_m3_h_per_m", "{}"),
            ("worked 4.5 m / 54 m³ room example (ACH)", "24.21", "default_summary.worked_example_54m3_ach", "{:.2f}"),
        ],
    },
    "skills/architecture/a04/verify_a04_gerberette_exoskeleton.py": {
        "title": "From Archigram's Plug-In Megastructures to British High-Tech Exoskeletons: Gerberette Cantilevers, Maxwell Space Frames & Shearing-Layer Pods",
        "page": "architecture/a04/",
        "expected": [
            ("modeled gerberette exterior tie-rod tension at a = 1.60 m, c = 6.00 m (kN)", "1,280.0", "default_summary.t_tie_kn", "{:,.1f}"),
            ("modeled main perimeter column compression at a = 1.60 m, c = 6.00 m (kN)", "6,080.0", "default_summary.c_col_kn", "{:,.1f}"),
            ("illustrative tie-rod safety-factor surrogate at reference", "3.12", "default_summary.sf_surrogate", "{:.2f}"),
            ("minimum slider tie-rod tension at a = 0.80 m, c = 8.50 m (kN)", "451.8", "default_summary.t_tie_min_kn", "{:.1f}"),
            ("maximum slider tie-rod tension at a = 2.60 m, c = 3.50 m (kN)", "3,565.7", "default_summary.t_tie_max_kn", "{:,.1f}"),
            ("surrogate SF = 1.50 alert crossover tension (kN)", "2,662.4", "default_summary.t_tie_alert_threshold_kn", "{:,.1f}"),
            ("internal mechanisms in 8-joint, 18-bar 6-face braced bay", "0", "default_summary.braced_bay_mechanisms_m", "{}"),
        ],
    },
    "skills/architecture/a05/verify_a05_sabine_eyring_qrd.py": {
        "title": 'Acoustic Sabine–Eyring Reverberation, Diffusive Coffered Vaults, and Speech Intelligibility (STI ≥ 0.68)',
        "page": "architecture/a05/",
        "expected": [
            ("Eyring reverberation time (s)", "0.62", "default_summary.t60_eyring_s", "{:.2f}"),
            ("linear speech score of the model", "0.74", "default_summary.sti_surrogate", "{:.2f}"),
        ],
    },
    "skills/architecture/a07/verify_a07_kubelka_munk_radiosity.py": {
        "title": "Luis Barragán's Chromatic Tectonics, Kubelka–Munk Pigment Radiosity & Emotional Spatial Wavefields",
        "page": "architecture/a07/",
        "expected": [
            ("share of light a thick matte wall returns", "0.389", "default_summary.r_inf", "{:.3f}"),
            ("light added by the bounces (%)", "31.1", "default_summary.bounce_gain_pct", "{:.1f}"),
            ("wall light over pool light, sun at 42°", "1.11", "default_summary.cot_theta", "{:.2f}"),
        ],
    },
    "skills/architecture/a09/verify_a09_timoshenko_hygroscopic.py": {
        "title": "Bending-Active & Hygroscopic Programmable Timber Skins: Timoshenko Bilayer Curvature, Orthotropic Moisture Swelling & Zero-Energy Climate Facades",
        "page": "architecture/a09/",
        "expected": [
            ("Timoshenko geometry factor f(2, 10.6)", "0.4621", "default_summary.geometry_factor_f", "{:.4f}"),
            ("unrounded bilayer curvature (m⁻¹)", "1.4234", "default_summary.kappa_unrounded_m_inv", "{:.4f}"),
            ("slider baseline curvature (m⁻¹)", "1.42", "default_summary.kappa_slider_m_inv", "{:.2f}"),
            ("parabolic tip deflection from unrounded κ (mm)", "128.6", "default_summary.tip_unrounded_parabolic_mm", "{:.1f}"),
            ("slider tip deflection at L = 425 mm (mm)", "128.2", "default_summary.tip_slider_mm", "{:.1f}"),
        ],
    },
    "skills/architecture/a11/verify_a11_polyhedral_statics.py": {
        "title": "3D Polyhedral Graphic Statics & Airy Stress Surfaces: Maxwell–Rankine Reciprocal Polyhedra, Guastavino Tile Vaulting & Zero-Rebar Floors",
        "page": "architecture/a11/",
        "expected": [
            ("3D dual face area / rib axial compression at ζ = 1.15, f/L = 0.16 (kN)", "94.3", "default_summary.n_rib_kn", "{:.1f}"),
            ("horizontal thrust per rib at ζ = 1.15, f/L = 0.16 (kN)", "89.8", "default_summary.h_rib_kn", "{:.1f}"),
            ("2D Airy projected compressive resultant H_proj (kN/m)", "44.92", "default_summary.h_proj_kn_m", "{:.2f}"),
            ("2D Airy Hessian determinant det(H_Φ) ((kN/m)²)", "2018.0", "default_summary.det_h_phi_kn_m_sq", "{:.1f}"),
            ("lumped roof sky-cooling net flux at T_a (W/m²)", "98.4", "default_summary.q_net_w_m2", "{:.1f}"),
            ("lumped roof equilibrium drop at h_comb = 13.9 W/(m²·K) (°C)", "-7.08", "default_summary.delta_t_eq_c", "{:.2f}"),
        ],
    },
    "skills/architecture/a12/verify_a12_tensegrity_skycooling.py": {
        "title": "Tensegrity Cable-Strut Domes & Radiative Sky-Cooling Envelopes: Pellegrino Equilibrium Nullspaces, Prestress Stiffening & Zero-Energy Cooling",
        "page": "architecture/a12/",
        "expected": [
            ("free-free mechanism prestress stiffness at 185 kN (kN/m)", "130.9", "default_summary.k_mech_free_kn_m", "{:.1f}"),
            ("pinned-base mechanism prestress stiffness at 185 kN (kN/m)", "65.5", "default_summary.k_mech_pinned_kn_m", "{:.1f}"),
            ("compression strut axial force at 185 kN (kN)", "-303.6", "default_summary.t_strut_kn", "{:.1f}"),
            ("horizontal ring cable tension at 185 kN (kN)", "129.3", "default_summary.t_ring_kn", "{:.1f}"),
            ("modeled net daytime sky-cooling flux at air temperature (W/m²)", "98.4", "default_summary.q_net_w_m2", "{:.1f}"),
            ("estimated surface drop at h_comb = 18.9 W/(m²·K) (°C)", "-5.2", "default_summary.delta_t_eq_c", "{:.1f}"),
        ],
    },
    "skills/architecture/a13/verify_a13_isler_buckling.py": {
        "title": "Heinz Isler's Funicular Thin-Shell Domes: Inverted-Hanging Form-Finding, Zoelly Buckling & Imperfection Knockdowns",
        "page": "architecture/a13/",
        "expected": [
            ("classical buckling pressure, 90 mm shell (kN/m²)", "282.9", "reference_90mm.classical_buckling_kpa", "{:.1f}"),
            ("knock-down factor", "0.189", "reference_90mm.knockdown_gamma", "{:.3f}"),
            ("buckling pressure after the knock-down (kN/m²)", "53.4", "reference_90mm.actual_buckling_kpa", "{:.1f}"),
            ("buckling ratio", "16.1", "reference_90mm.buckling_ratio_lambda", "{:.1f}"),
        ],
    },
    "skills/architecture/a14/verify_a14_candela_hypar.py": {
        "title": "Félix Candela's Hypar Ruled Shells: Hyperbolic Paraboloid Membrane Shear & Straight-Line Formwork",
        "page": "architecture/a14/",
        "expected": [
            ("total load (kN/m²)", "1.741", "reference_umbrella.q_total_kn_m2", "{:.3f}"),
            ("membrane shear (kN/m)", "31.35", "reference_umbrella.membrane_shear_kn_m", "{:.2f}"),
            ("compressive stress (MPa)", "-0.784", "reference_umbrella.sigma_2_mpa", "{:.3f}"),
        ],
    },
    "skills/architecture/a15/verify_a15_force_density_net.py": {
        "title": 'Cable Nets and the Force Density Method: Turning a Hanging Shape into a Linear System',
        "page": "architecture/a15/",
        "expected": [
            ("sag at the center of the net (m)", "1.974", "reference_net.centre_line_sag_m.5", "{:.3f}"),
            ("largest bar force (kN)", "30.99", "reference_net.max_bar_force_kn", "{:.2f}"),
            ("sag of the continuous membrane (m)", "1.989", "reference_net.continuous_sag_m", "{:.3f}"),
        ],
    },
    "skills/architecture/a16/verify_a16_dynamic_relaxation.py": {
        "title": 'Dynamic Relaxation: Letting a Cable Net Settle by Itself, and the Time-Step Limit That Keeps It Honest',
        "page": "architecture/a16/",
        "expected": [
            ("center sag, solved directly (m)", "1.974", "reference.direct_centre_sag_m", "{:.3f}"),
            ("largest stable time step (s)", "0.2264", "reference.dt_max_s", "{:.4f}"),
            ("steps with kinetic damping", "231", "reference.kinetic_steps", "{}"),
            ("steps with the best viscous damping", "187", "reference.viscous_steps", "{}"),
        ],
    },
    "skills/architecture/a17/verify_a17_elastic_gridshell.py": {
        "title": 'Bending-Active Elastic Timber Gridshells: Chebyshev Compass-Net Scissor Kinematics, Biaxial Forming Stress & Slip-Coupled Double-Layer Stiffening',
        "page": "architecture/a17/",
        "expected": [
            ("scissor angle at the corner (degrees)", "75.7237", "reference.corner_scissor_angle_deg", "{:.4f}"),
            ("largest bending stress while forming (MPa)", "17.88", "reference.max_biaxial_forming_stress_mpa", "{:.2f}"),
            ("stiffness of the joined layers (kN·m²)", "65.4801", "reference.ei_effective_kn_m2", "{:.4f}"),
        ],
    },
    "skills/architecture/a18/verify_a18_courtyard_canyon.py": {
        "title": 'Shaded Courtyard Street Canyons vs. Specular Glass Avenues: Hottel Crossed-String Radiosity, Curtain-Wall Mirror Down-Bounce & Nocturnal Sky-View Purge',
        "page": "architecture/a18/",
        "expected": [
            ("mean radiant temperature, stone courtyard (°C)", "47.51", "reference.courtyard_tmrt_c", "{:.2f}"),
            ("floor in shade (%)", "86.6", "reference.floor_shade_pct", "{:.1f}"),
            ("mean radiant temperature, glass at the same width (°C)", "50.81", "reference.glass_same_width_tmrt_c", "{:.2f}"),
        ],
    },
    "skills/architecture/a19/verify_a19_bamboo_timber_joints.py": {
        "title": 'Woven & Dowel-Yielding Bamboo–Timber Wind Frames: Rotational Fuse Hierarchy, Hollow-Culm Split Guard & Cyclic Gust Hysteresis',
        "page": "architecture/a19/",
        "expected": [
            ("wind force at the eave (kN)", "3.231", "reference.f_eave_kn", "{:.3f}"),
            ("drift (mrad)", "31.64", "reference.theta_mrad", "{:.2f}"),
            ("energy per cycle in the bay (J)", "381.52", "reference.ed_bay_j", "{:.2f}"),
        ],
    },
    "skills/engineering/e04/verify_e04_enthalpy_ntu.py": {
        "title": 'Counter-Current Enthalpy Recovery Exchangers: Effectiveness–NTU, Membrane Sorption, and Frost Limits',
        "page": "engineering/e04/",
        "expected": [
            ("heat recovered (%)", "88.2", "default_summary.eps_s_pct", "{:.1f}"),
            ("moisture recovered (%)", "79.4", "default_summary.eps_l_pct", "{:.1f}"),
            ("illustrative frost estimate (°C)", "-12.5", "default_summary.t_frost_illustrative_c", "{:.1f}"),
        ],
    },
    "skills/engineering/e05/verify_e05_terzaghi_consolidation.py": {
        "title": "Terzaghi Soil Mechanics, CFA Augercast Deep Foundation Piling & Excess Pore Pressure",
        "page": "engineering/e05/",
        "expected": [
            ("dimensionless time factor T_v at c_v = 3.2 m²/yr, t = 3.6 yr, H_dr = 6.0 m", "0.320", "default_summary.tv", "{:.3f}"),
            ("average consolidation degree U_avg (%)", "63.2", "default_summary.u_avg_pct", "{:.1f}"),
            ("modeled primary consolidation settlement S_c at 120 kPa (mm)", "42.2", "default_summary.sc_mm", "{:.1f}"),
            ("residual excess pore pressure Δu at 3.6 yr (kPa)", "44.2", "default_summary.delta_u_kpa", "{:.1f}"),
            ("illustrative CFA pile capacity Q_ult at r_u = 0.2208 (kN)", "3,865", "default_summary.q_ult_kn", "{:,}"),
            ("illustrative factor-of-safety ratio Q_ult / P_design", "2.49", "default_summary.fs", "{:.2f}"),
            ("alert-case pile capacity at 220 kPa, c_v = 0.8 m²/yr (kN)", "2,682", "default_summary.exp2_alert_q_ult_kn", "{:,}"),
        ],
    },
    "skills/engineering/e06/verify_e06_seismic_isolation.py": {
        "title": "Nonlinear Structural Dynamics, ASCE 7-22 Inelastic Response Spectra & Seismic Base-Isolation Dampers",
        "page": "engineering/e06/",
        "expected": [
            ("interpolated damping factor B_M at 22% damping", "1.54", "default_summary.b_m", "{:.2f}"),
            ("modeled isolator displacement D_M at S_DS = 1.00 g (mm)", "276", "default_summary.d_m_mm", "{:.0f}"),
            ("modeled base-shear ratio C_s at S_DS = 1.00 g", "0.137", "default_summary.c_s", "{:.3f}"),
            ("modeled displacement at S_DS = 1.45 g slider step (mm)", "400.1", "default_summary.d_m_at_145g_mm", "{:.1f}"),
            ("damping factor B_M at 8% damping", "1.12", "default_summary.b_m_at_08pct", "{:.2f}"),
            ("damping factor B_M at 28% damping", "1.66", "default_summary.b_m_at_28pct", "{:.2f}"),
        ],
    },
    "skills/engineering/e08/verify_e08_peck_mair_tbm.py": {
        "title": "Earth-Pressure-Balance Tunnel Boring Machines (EPB-TBM), Peck–Mair Gaussian Settlement Troughs & GNN Subsurface Digital Twins",
        "page": "engineering/e08/",
        "expected": [
            ("surface trough inflection width at K = 0.50, z_0 = 24.0 m (m)", "12.0", "default_summary.inflection_i_m", "{:.1f}"),
            ("undrained trough volume per meter at V_L = 0.75% (m³/m)", "0.566", "default_summary.trough_volume_m3_per_m", "{:.3f}"),
            ("centerline maximum settlement at V_L = 0.75% (mm)", "18.8", "default_summary.s_max_mm", "{:.1f}"),
            ("rounded inverse peak slope at V_L = 0.75%", "1,050", "default_summary.inv_beta_rounded_10", "{:,}"),
            ("1/500 model slope crossover volume loss (%)", "1.58", "default_summary.vl_crit_pct", "{:.2f}"),
        ],
    },
    "skills/engineering/e09/verify_e09_washburn_calcite.py": {
        "title": "Autogenous Bacterial & Crystalline Self-Healing Concrete: Lucas–Washburn Capillary Imbibition, Fickian–Michaelis–Menten Calcite Precipitation & Ultrasonic Coda-Wave Digital Twins",
        "page": "engineering/e09/",
        "expected": [
            ("modeled crack closure at 0.30 mm (%)", "94.0", "default_summary.eta_seal_pct", "{:.1f}"),
            ("remaining crack aperture (mm)", "0.018", "default_summary.w_rem_mm", "{:.3f}"),
            ("idealized parallel-plate flow reduction (%)", "99.98", "default_summary.flow_cut_pct", "{:.2f}"),
            ("planar-to-cylindrical imbibition ratio 2/√3", "1.1547", "default_summary.slit_to_cyl_ratio", "{:.4f}"),
            ("cylindrical 50 mm cover wetting time at 0.30 mm (s)", "0.53", "default_summary.cover_50mm_cyl_s", "{:.2f}"),
        ],
    },
    "skills/engineering/e11/verify_e11_numbers.py": {
        "title": 'Continuum Topology Optimization & Skyscraper Inerter Damping: SIMP Penalization, Michell Funicular Trusses & Trabecular Bone Mechanics',
        "page": "engineering/e11/",
        "expected": [
            ("ratio r over r_min for a 2D disk filter", "0.2739", "reference.variance_matches.ratio_2d", "{:.4f}"),
            ("inerter gain of a thin ring", "199.86", "reference.thin_ring_gain", "{:.2f}"),
            ("heuristic compliance ratio at 35% volume", "2.857", "reference.compliance_ratio", "{:.3f}"),
        ],
    },
    "skills/engineering/e13/verify_e13_biot_poroelasticity.py": {
        "title": 'Biot 3D Poroelasticity, Skempton Undrained Coupling & Mohr–Coulomb Fault Slip Margin in Geologic CO2 Storage',
        "page": "engineering/e13/",
        "expected": [
            ("Skempton coefficient with brine", "0.394", "nominal.skempton_b", "{:.3f}"),
            ("critical pressure rise, sedimentary (MPa)", "9.40", "nominal.critical_delta_p_mpa", "{:.2f}"),
            ("critical pressure rise, basement (MPa)", "0.57", "basement_k0_0_60.critical_delta_p_mpa", "{:.2f}"),
        ],
    },
    "skills/engineering/e14/verify_e14_unsaturated_suction.py": {
        "title": 'Unsaturated Soil Suction Stress, van Genuchten–Mualem Water Retention & Rainfall-Induced Infinite-Slope Instability',
        "page": "engineering/e14/",
        "expected": [
            ("effective saturation", "0.904", "nominal.effective_saturation_se", "{:.3f}"),
            ("factor of safety at 24 kPa suction", "1.557", "nominal.factor_of_safety", "{:.3f}"),
            ("factor of safety when saturated", "0.902", "saturated.factor_of_safety", "{:.3f}"),
        ],
    },
    "skills/engineering/e15/verify_e15_bazant_size_effect.py": {
        "title": 'Quasi-Brittle Concrete Fracture, Bažant Size Effect Law & Hillerborg Process-Zone Scaling',
        "page": "engineering/e15/",
        "expected": [
            ("nominal strength, 400 mm beam (MPa)", "2.502", "default_beam_400mm.nominal_strength_mpa", "{:.3f}"),
            ("nominal strength, 100 mm beam (MPa)", "3.482", "small_lab_beam_100mm.nominal_strength_mpa", "{:.3f}"),
            ("fracture energy (N/m)", "127.84", "default_beam_400mm.fracture_energy_gf_n_per_m", "{:.2f}"),
        ],
    },
    "skills/engineering/e16/verify_e16_pier_scour_timescale.py": {
        "title": 'Bridge Pier Local Scour, Shields Sediment Threshold & Flood-Duration Time-Scale Lag',
        "page": "engineering/e16/",
        "expected": [
            ("equilibrium scour, S/M (m)", "2.505", "default_24h_flood.ys_sm_eq_m", "{:.3f}"),
            ("time to equilibrium (days)", "42.09", "default_24h_flood.equilibrium_time_te_days", "{:.2f}"),
            ("scour after 24 hours (m)", "1.817", "default_24h_flood.ys_transient_m", "{:.3f}"),
        ],
    },
    "skills/engineering/e17/verify_e17_chloride_diffusion.py": {
        "title": 'Chloride Diffusion in Marine Concrete: Time-Transformed Fickian Ingress, the Aging-Exponent Trap & Open Threshold Dispersion',
        "page": "engineering/e17/",
        "expected": [
            ("chloride at the steel after 50 years, integrated (%)", "0.4487", "reference_50yr.c_int_pct", "{:.4f}"),
            ("the same with the shortcut (%)", "0.3926", "reference_50yr.c_plug_pct", "{:.4f}"),
            ("years to the assumed 0.40% marker", "32.57", "reference_50yr.dt_int_star_yr", "{:.2f}"),
        ],
    },
    "skills/engineering/e18/verify_e18_heat_pump_floor.py": {
        "title": 'How Much Room Is Left? A Heat Pump and the Loss You Fix First',
        "page": "engineering/e18/",
        "expected": [
            ("electricity the heat pump draws", "2.999", "reference.drawn", "{:.3f}"),
            ("least electricity physics allows", "0.512", "reference.floor", "{:.3f}"),
            ("saved by fixing the water first", "1.440", "reference.first_fix.water", "{:.3f}"),
            ("saved by fixing the water last", "0.746", "reference.last_fix.water", "{:.3f}"),
        ],
    },
    "skills/essays/air-pressure-rises-as-you-climb/verify_essay_pressure.py": {
        "title": 'The Code Where Air Pressure Rises as You Climb',
        "page": "essays/air-pressure-rises-as-you-climb/",
        "expected": [
            ("Mexico City, measured (hPa)", "774", "measured_formula_code_hpa.2.0", "{}"),
            ("Mexico City, by the formula (hPa)", "774", "measured_formula_code_hpa.2.1", "{}"),
            ("Mexico City, by the formula as coded (hPa)", "1380", "measured_formula_code_hpa.2.2", "{}"),
            ("how far too high the code is there (%)", "78", "code_too_high_in_mexico_city_percent", "{}"),
        ],
        "files": [
            "skills/essays/air-pressure-rises-as-you-climb/*.lean",
            "skills/essays/air-pressure-rises-as-you-climb/*.json",
            "skills/essays/air-pressure-rises-as-you-climb/*.csv",
            "skills/essays/air-pressure-rises-as-you-climb/*.txt",
        ],
    },
    "skills/essays/barriers-pores-clocks/verify_essay_barriers_pores_clocks.py": {
        "title": 'Barriers, Pores, and Clocks',
        "page": "essays/barriers-pores-clocks/",
        "expected": [
            ("least entropy for a 1% clock (k_B)", "20,000", "tur_grid.clock_1pct_min_entropy_kb", "{:,.0f}"),
            ("cost of a 4-state pump cycle, Q", "5.068", "tur_grid.atp_4state_q_tur", "{:.3f}"),
            ("flux gained from a barrier 6 k_B T lower", "403.43", "transport_and_barriers.kramers_6kbt_multiplier", "{:.2f}"),
        ],
    },
    "skills/essays/bigger-cooler-cools-less/verify_essay_bigger_cooler.py": {
        "title": 'The Cooler That Got Worse as It Got Bigger',
        "page": "essays/bigger-cooler-cools-less/",
        "expected": [
            ("gap closed at size 8, solved row by row", "99.7%", "solved_corrected_package_by_size.8.0", "{}"),
            ("the same by the corrected formula", "99.7%", "solved_corrected_package_by_size.8.1", "{}"),
            ("the same by the package formula", "74.1%", "solved_corrected_package_by_size.8.2", "{}"),
            ("package formula at size 4, a smaller cooler", "84.9%", "solved_corrected_package_by_size.4.2", "{}"),
        ],
        "files": [
            "skills/essays/bigger-cooler-cools-less/*.lean",
            "skills/essays/bigger-cooler-cools-less/*.json",
            "skills/essays/bigger-cooler-cools-less/*.txt",
            "skills/essays/satellite-that-never-set/*.lean",
            "skills/essays/satellite-that-never-set/*.txt",
        ],
    },
    "skills/essays/buckling-imperfection-snap-through-sieve/verify_essay_buckling_snap.py": {
        "title": 'Why Slender Things Snap Before They Break: Buckling, Imperfection Knockdown, and Snap-Through Sieves',
        "page": "essays/buckling-imperfection-snap-through-sieve/",
        "expected": [
            ("capacity with a symmetric 1/26 flaw", "13/16", "gate2_sym_1_4_lam", "{}"),
            ("snap load squared", "4/27", "gate3_q_snap_sq", "{}"),
            ("energy let go in the snap", "3/4", "gate3_delta_pi", "{}"),
        ],
        "files": [
            "skills/essays/buckling-imperfection-snap-through-sieve/*.lean",
        ],
    },
    "skills/essays/capillary-wicking-kelvin-hysteresis-sieve/verify_essay_capillary_kelvin.py": {
        "title": 'Smaller Pores Pull Harder—Yet Wick Slower',
        "page": "essays/capillary-wicking-kelvin-hysteresis-sieve/",
        "expected": [
            ("meniscus height h*/h₀ when the narrow tube catches up", "0.9570", "gate2_crossover_h", "{:.4f}"),
            ("scaled time when the narrow tube takes the lead", "2.1886", "gate2_crossover_t", "{:.4f}"),
            ("water length of the Kelvin formula (nm)", "1.0782", "gate3_water_rk_nm", "{:.4f}"),
        ],
        "files": [
            "skills/essays/capillary-wicking-kelvin-hysteresis-sieve/*.lean",
        ],
    },
    "skills/essays/humid-air-cools-wet-cloth/verify_essay_wet_bulb.py": {
        "title": 'The Formula Where Humid Air Cools a Wet Cloth',
        "page": "essays/humid-air-cools-wet-cloth/",
        "expected": [
            ("mean absolute error on 14 NBS 1968 runs (°C)", "0.023", "nbs_restricted_mae_c", "{:.3f}"),
            ("Stull backwards drop at -10 °C from 14% to 46% RH (°C)", "1.10", "stull_m10_drop_14_to_46_c", "{:.2f}"),
            ("Mexico City Stull bias at 25 °C, 30% RH (°C)", "1.25", "mexico_city_stull_bias_c", "{:.2f}"),
        ],
        "files": [
            "skills/essays/humid-air-cools-wet-cloth/*.lean",
            "skills/essays/humid-air-cools-wet-cloth/*.csv",
        ],
    },
    "skills/essays/stronger-wind-feels-warmer/verify_essay_wind_chill.py": {
        "title": 'The Formula Where Stronger Wind Feels Warmer',
        "page": "essays/stronger-wind-feels-warmer/",
        "expected": [
            ("Siple & Passel calm reading at -20 °C (°C)", "7.86", "siple_m20_calm_c", "{:.2f}"),
            ("Siple & Passel warming from 25.2 to 36.0 m/s at -20 °C (°C)", "2.40", "siple_m20_rise_25_to_36_c", "{:.2f}"),
            ("two-resistance cylinder cooling over the same Mt. Washington ramp (°C)", "1.92", "cylinder_m20_drop_25_to_36_c", "{:.2f}"),
            ("Fairbanks calm (-45 °C) Siple & Passel bias (°C)", "41.01", "fairbanks_calm_siple_bias_c", "{:.2f}"),
        ],
        "files": [
            "skills/essays/stronger-wind-feels-warmer/*.lean",
            "skills/essays/stronger-wind-feels-warmer/*.csv",
        ],
    },
    "skills/essays/coupled-constraints-formal-proof/verify_essay_coupled_constraints.py": {
        "title": 'Coupled Timeless Constraints: Wheeler–DeWitt Clocks, 33 µm Torsion Walls, Bilateral Echoes, and Zero-Sorry Proof',
        "page": "essays/coupled-constraints-formal-proof/",
        "expected": [
            ("first zero of the clock's visibility (m·s)", "10.68", "verified_benchmarks.sr87_first_zero_dh_t_m_s", "{:.2f}"),
            ("95% bound on the smearing length (µm)", "33.08", "verified_benchmarks.recast_sigma_95_um", "{:.2f}"),
        ],
        "files": [
            "skills/essays/coupled-constraints-formal-proof/*.lean",
            "data/eotwash2020_table11_4.json",
        ],
    },
    "skills/essays/cycle-affinity-tur-gates/verify_essay_cycle_affinity.py": {
        "title": 'Cycle Affinity, Time-Reversal Asymmetry, and the Irreversible Gate: From Hydraulic Check-Valves to ATP-Driven Channels',
        "page": "essays/cycle-affinity-tur-gates/",
        "expected": [
            ("open share", "0.4000", "p_open_invariant", "{:.4f}"),
            ("cycle affinity (k_B T)", "4.0073", "cycle_affinity_j4_kbt", "{:.4f}"),
            ("cost of precision, Q", "2.3203", "q_tur_j4", "{:.4f}"),
        ],
        "files": [
            "skills/essays/cycle-affinity-tur-gates/*.lean",
        ],
    },
    "skills/essays/damping-paradox-resonance-sieve/verify_essay_damping_resonance.py": {
        "title": 'More Friction Can Amplify Shake: High-Frequency Crossover, Critical Coupling, and Tuned-Absorber Fixed Points',
        "page": "essays/damping-paradox-resonance-sieve/",
        "expected": [
            ("transmission squared, light damping", "34/1609", "gate1_r3_light_t_sq", "{}"),
            ("transmission squared, critical damping", "37/100", "gate1_r3_crit_t_sq", "{}"),
            ("amplitude at the first fixed point", "4.5826", "gate3_rk4_r_p_amp", "{:.4f}"),
        ],
        "files": [
            "skills/essays/damping-paradox-resonance-sieve/*.lean",
        ],
    },
    "skills/essays/derived-not-measured/verify_essay_derived_not_measured.py": {
        "title": 'Derived, Not Measured: Why Machine-Precision Math Never Substitutes for an Experiment',
        "page": "essays/derived-not-measured/",
        "expected": [
            ("concurrence", "0.16", "probes.bmv_concurrence", "{:.2f}"),
        ],
    },
    "skills/essays/diffusive-lag-penetration-sieve/verify_essay_diffusive_lag.py": {
        "title": 'Steady Resistance Is Not Arrival Time: Square-Length Lag, Two-Layer Storage Asymmetry, and Reaction–Diffusion Sieves',
        "page": "essays/diffusive-lag-penetration-sieve/",
        "expected": [
            ("lag of half the slab", "1/6", "slab_half_lag", "{}"),
            ("share of the flux that reaches the wall at φ = 4", "0.0366", "thiele_phi4_f_wall", "{:.4f}"),
        ],
        "files": [
            "skills/essays/diffusive-lag-penetration-sieve/*.lean",
        ],
    },
    "skills/essays/embedding-winding-steric-sieve/verify_essay_embedding_steric.py": {
        "title": 'Watertight Is Not Embedded: Generalized Winding Chambers, Thin Necks, and Steric Clearance Sieves',
        "page": "essays/embedding-winding-steric-sieve/",
        "expected": [
            ("volume (mm³)", "7,320.0", "signed_volume_w46_mm3", "{:,.1f}"),
            ("triangle pairs that cross", "52", "disjoint_intersections_w46", "{}"),
            ("diffusion left with a 200 nm mesh", "0.9094", "d_over_d0_xi200", "{:.4f}"),
        ],
        "files": [
            "skills/essays/embedding-winding-steric-sieve/*.lean",
        ],
    },
    "skills/essays/four-gate-operator-sieve/verify_essay_four_gate_sieve.py": {
        "title": 'The Four-Gate Operator Sieve: From 310.15 K Lipid Bilayers to Sub-50 µm Torsion, Quantum Entanglement, and Warped Spacetime',
        "page": "essays/four-gate-operator-sieve/",
        "expected": [
            ("signed 95% bound (µm)", "27.22", "lb95_signed_sigma0_um", "{:.2f}"),
            ("unsigned 95% bound (µm)", "38.47", "lb95_unsigned_sigma0_um", "{:.2f}"),
            ("Mermin witness at 2 K", "3.6741", "mermin_m3_gr_2k", "{:.4f}"),
        ],
        "files": [
            "skills/essays/four-gate-operator-sieve/*.lean",
            "data/eotwash2020_table11_4.json",
        ],
    },
    "skills/essays/fracture-size-effect-fatigue-sieve/verify_essay_fracture_fatigue.py": {
        "title": 'Fracture, Size Effect & Fatigue-Life Sieves',
        "page": "essays/fracture-size-effect-fatigue-sieve/",
        "expected": [
            ("life left at 1.25 times the stress", "256/625", "gate3_paris_s125_rel", "{}"),
            ("strength squared at the crossover size", "1/2", "gate2_bazant_crossover_sq", "{}"),
        ],
        "files": [
            "skills/essays/fracture-size-effect-fatigue-sieve/*.lean",
        ],
    },
    "skills/essays/how-to-trust-this/verify_essay_how_to_trust_this.py": {
        "title": 'How to Trust This: Bringing Formal Proofs, Transport Physics, Cryo-EM, and Cinema Into One Verifiable Chain',
        "page": "essays/how-to-trust-this/",
        "expected": [
            ("share that got through", "11/50", "compartment_fraction", "{}"),
            ("hindrance by Renkin, 40 nm in 110 nm", "49/121", "renkin_40_110", "{}"),
            ("hindrance by Amsden, 120 nm in 110 nm", "0.3964", "amsden_120_110", "{:.4f}"),
        ],
        "files": [
            "skills/essays/how-to-trust-this/*.lean",
        ],
    },
    "skills/essays/impedance-quarter-wave-bragg-sieve/verify_essay_impedance_bragg.py": {
        "title": 'Adding a Layer Can Erase Reflection—or Turn Clear Glass Into a Mirror: Quarter-Wave Matching and Bragg Bandgap Sieves',
        "page": "essays/impedance-quarter-wave-bragg-sieve/",
        "expected": [
            ("reflected with no layer", "16/25", "gate1_bare_z1_9_r", "{}"),
            ("passed with the arithmetic-mean layer", "225/289", "gate2_arith_zm5_t", "{}"),
            ("passed through four mirror pairs", "1024/66049", "gate3_bragg_n4_t", "{}"),
        ],
        "files": [
            "skills/essays/impedance-quarter-wave-bragg-sieve/*.lean",
        ],
    },
    "skills/essays/islands-blinders-conditional-survival/verify_essay_islands_conditional_survival.py": {
        "title": 'Islands, Blinders, and Conditional Survival: Three Ways Entropy Curves Bend',
        "page": "essays/islands-blinders-conditional-survival/",
        "expected": [
            ("entropy at the switch (nats)", "2.079", "verified_benchmarks.qes_k3_nats", "{:.3f}"),
            ("random-state peak (nats)", "1.589", "verified_benchmarks.page_haar_k3_nats", "{:.3f}"),
            ("runs thrown away (%)", "82.20", "verified_benchmarks.doob_gamma_0p25_discarded_pct", "{:.2f}"),
        ],
    },
    "skills/essays/loophole-free-parallel-horizon/verify_essay_parallel_horizon.py": {
        "title": 'The Parallel Horizon & A Model-Conditional Quantum Island: Derived Bounds, Cryogenic Valleys, and Why This Is Not a Theory of Everything',
        "page": "essays/loophole-free-parallel-horizon/",
        "expected": [
            ("95% bound on the smearing length (µm)", "33.08", "sigma_95_um", "{:.2f}"),
            ("horizon for small splits (µm)", "51.18", "parallel_dc0_um", "{:.2f}"),
            ("horizon for large splits (µm)", "73.14", "parallel_dc_inf_um", "{:.2f}"),
        ],
        "files": [
            "skills/essays/loophole-free-parallel-horizon/*.lean",
            "data/eotwash2020_table11_4.json",
        ],
    },
    "skills/essays/mesoscopic-floor/verify_essay_mesoscopic_floor.py": {
        "title": 'The Mesoscopic Floor: Falling Diamonds, Thermal Baths, and Polymer Sieves',
        "page": "essays/mesoscopic-floor/",
        "expected": [
            ("free diffusion in water (µm²/s)", "6.58", "verified_benchmarks.stokes_einstein_d0_310K_um2_s", "{:.2f}"),
            ("diffusion left with a 300 nm mesh", "0.909", "verified_benchmarks.ogston_hindrance_xi_300nm", "{:.3f}"),
            ("diffusion left with a 70 nm mesh", "0.220", "verified_benchmarks.ogston_hindrance_xi_70nm", "{:.3f}"),
        ],
    },
    "skills/essays/multipartite-witnesses-active-clocks/verify_essay_multipartite_witnesses.py": {
        "title": 'Multipartite Witnesses, Scaling Tomography & Active Clocks: Separating Quantum Gravity from Classical Hybrids Beyond Two Bodies',
        "page": "essays/multipartite-witnesses-active-clocks/",
        "expected": [
            ("Mermin witness at 2 K", "3.6741", "mermin_2k_at_tpi", "{:.4f}"),
            ("largest value for the collapse model", "0.9268", "dp3_mermin_log_grid_max", "{:.4f}"),
            ("gain in √ϑ, ytterbium over carbon", "165.83", "aziz_yb_over_c12_sqrt_theta_ratio", "{:.2f}"),
        ],
        "files": [
            "skills/essays/multipartite-witnesses-active-clocks/*.lean",
            "data/eotwash2020_table11_4.json",
        ],
    },
    "skills/essays/porosity-throat-conductance-sieve/verify_essay_porosity_throat.py": {
        "title": 'Average Porosity Is Not Flow: Bottleneck Throats, Series–Parallel Bounds, and Kirchhoff Resistance Sieves',
        "page": "essays/porosity-throat-conductance-sieve/",
        "expected": [
            ("open space left", "0.925", "tube_half_void_frac", "{:.3f}"),
            ("flow the porosity rule overstates, narrow throat", "23.86", "tube_quarter_overpred", "{:.2f}"),
            ("bridge flow, cross-link closed", "1.8824", "bridge_asym_jump.0", "{:.4f}"),
            ("bridge flow, cross-link open", "6.2041", "bridge_asym_jump.1", "{:.4f}"),
        ],
        "files": [
            "skills/essays/porosity-throat-conductance-sieve/*.lean",
        ],
    },
    "skills/essays/satellite-that-never-set/verify_essay_satellite.py": {
        "title": 'The Satellite That Never Set',
        "page": "essays/satellite-that-never-set/",
        "expected": [
            ("satellites up over Goddard by the package's formula", "32.0", "satellites_up_code_corrected_heard.0.0", "{}"),
            ("by the corrected formula", "11.1", "satellites_up_code_corrected_heard.0.1", "{}"),
            ("heard by the receiver", "10.0", "satellites_up_code_corrected_heard.0.2", "{}"),
            ("minutes the space station is up over Madrid, by NASA", "65", "readings_up_nasa_corrected_code.0.0", "{}"),
            ("the same by the package's formula", "1441", "readings_up_nasa_corrected_code.0.2", "{}"),
        ],
        "files": [
            "skills/essays/satellite-that-never-set/*.lean",
            "skills/essays/satellite-that-never-set/*.csv",
            "skills/essays/satellite-that-never-set/*.txt",
            "skills/essays/bigger-cooler-cools-less/other-programs-output.json",
        ],
    },
    "skills/essays/schur-complements-nuisance-identifiability/verify_essay_schur_identifiability.py": {
        "title": 'Schur Complements & Nuisance Identifiability: Floating Calibrations, 3-Point Optimal Designs, and Why Sloppy Fits Still Constrain a Smeared-Gravity Recast',
        "page": "essays/schur-complements-nuisance-identifiability/",
        "expected": [
            ("95% bound, equal weights (µm)", "32.98", "schur_sigma_95_equal_um", "{:.2f}"),
            ("95% bound, absolute torque weights (µm)", "32.87", "schur_sigma_95_abs_torque_um", "{:.2f}"),
            ("gain from moving to 25 µm", "13.20", "sub50um_gain_25um", "{:.2f}"),
        ],
        "files": [
            "skills/essays/schur-complements-nuisance-identifiability/*.lean",
            "data/eotwash2020_table11_4.json",
        ],
    },
    "skills/essays/seven-gate-crown-sieve/verify_essay_seven_gate_crown.py": {
        "title": 'The Seven-Gate Crown Sieve: Chiral Anomaly Locks, the 88.11 µm Vacuum Scale, and Ghost-Free Entire Gravity',
        "page": "essays/seven-gate-crown-sieve/",
        "expected": [
            ("vacuum scale, Planck 2018 (µm)", "88.11", "l_lambda_planck18_um", "{:.2f}"),
            ("signed 95% bound (µm)", "32.98", "lstar_95_signed_um", "{:.2f}"),
            ("unsigned 95% bound (µm)", "44.95", "lstar_95_unsigned_um", "{:.2f}"),
        ],
        "files": [
            "skills/essays/seven-gate-crown-sieve/*.lean",
            "data/eotwash2020_table11_4.json",
        ],
    },
    "skills/essays/tensegrity-microcausality-zero-modes/verify_essay_tensegrity_microcausality.py": {
        "title": 'Tensegrity, Microcausality, and Zero Modes: How Constraint Rank Locks Space Frames and Quantum Subsystems',
        "page": "essays/tensegrity-microcausality-zero-modes/",
        "expected": [
            ("rank with misplaced bars", "17", "verified_benchmarks.cube_misplaced_18bars_rank", "{}"),
            ("rank of the twisted prism", "11", "verified_benchmarks.tensegrity_3prism_30deg_rank", "{}"),
            ("negativity", "0.078", "verified_benchmarks.bmv_negativity", "{:.3f}"),
        ],
    },
    "skills/math/m01/verify_m01_modularity_genus.py": {
        "title": "Modularity Lifting, Spectral Zero-Density Barriers, and #3-SAT Sparsification",
        "page": "math/m01/",
        "expected": [
            ("subgroup index μ(2) at Ribet target level N = 2", "3", "level_2.mu", "{}"),
            ("cusp count ν_∞(2) at level N = 2", "2", "level_2.nu_inf", "{}"),
            ("weight-2 cusp-space dimension dim S₂(Γ₀(2))", "0", "level_2.dim", "{}"),
            ("first modular level with nonzero dim S₂(Γ₀(N))", "11", "first_nonzero_level", "{}"),
            ("ramified cusp count ν_∞(12) at non-squarefree level N = 12", "6", "level_12.nu_inf", "{}"),
            ("weight-2 cusp-space dimension dim S₂(Γ₀(12))", "0", "level_12.dim", "{}"),
        ],
    },
    "skills/math/m03/verify_m03_capset_strassen.py": {
        "title": "Extremal Cap Sets in F_3^n, Polynomial Method Upper Bounds, and Rank-48 Matrix Tensors",
        "page": "math/m03/",
        "expected": [
            ("points in F₃⁸", "6,561", "default_slider.points_f3_n", "{:,}"),
            ("three-point affine lines in F₃⁸", "7,173,360", "default_slider.affine_lines_f3_n", "{:,}"),
            ("three-point affine lines in F₃⁴", "1,080", "pellegrino_f3_4.total_lines_f3_4", "{:,}"),
            ("Pellegrino maximum cap size in F₃⁴", "20", "pellegrino_f3_4.cap_size", "{}"),
            ("Ellenberg-Gijswijt slice-rank saddle x₀", "0.5931", "ellenberg_gijswijt.x0", "{:.4f}"),
            ("Ellenberg-Gijswijt slice-rank base", "2.7551", "ellenberg_gijswijt.c_eg", "{:.4f}"),
            ("Strassen block-recursion exponent log₂(7)", "2.8074", "default_slider.strassen_log2_7", "{:.4f}"),
            ("rank-48 4×4 block-recursion exponent log₄(48)", "2.7925", "default_slider.exp_log4_r", "{:.4f}"),
            ("4×4 Brent bilinear tensor equations (4⁶)", "4,096", "strassen_brent.brent_equations_4x4", "{:,}"),
        ],
    },
    "skills/math/m06/verify_m06_minplus_razborov_prm.py": {
        "title": "Fine-Grained Complexity of 3SUM and All-Pairs Shortest Paths, and Step-Level Process Supervision (PRM800K)",
        "page": "math/m06/",
        "expected": [
            ("Razborov F₂ nonzero miss probability at r = 5 (%)", "3.125", "default_slider.miss_pct", "{:.3f}"),
            ("degree-≤5 non-constant F₂ terms on B = 10 wires", "637", "default_slider.monomial_span_b10", "{}"),
            ("5-city shortest route A → C → D → E (min)", "8", "five_city_apsp.a_to_e_shortest_min", "{}"),
            ("modeled 20-step chain survival at p = 0.99723 (%)", "94.6", "default_slider.chain_high_pct", "{:.1f}"),
            ("modeled 20-step chain survival at p = 0.9566 (%)", "41.2", "default_slider.chain_low_pct", "{:.1f}"),
        ],
    },
    "skills/math/m08/verify_m08_riemannian_color_geodesic.py": {
        "title": 'Riemannian Differential Geometry of Color Perception: Helmholtz–Schrödinger Geodesics, MacAdam Metric Tensors & Grassmann Spectral Hilbert Projections',
        "page": "math/m08/",
        "expected": [
            ("curved path length at the middle", "42.80", "benchmarks.ds_geo_t050", "{:.2f}"),
            ("full path length", "85.60", "benchmarks.ds_geo_t100", "{:.2f}"),
            ("metric distance at 3000 K", "0.83", "benchmarks.ds_met_3000k", "{:.2f}"),
        ],
    },
    "skills/math/m09/verify_m09_wasserstein_sinkhorn.py": {
        "title": 'Monge–Kantorovich Optimal Transport, Benamou–Brenier Wasserstein-2 Geodesic Fluid Dynamics, Sinkhorn Entropic Regularization & Flow Matching',
        "page": "math/m09/",
        "expected": [
            ("squared transport distance", "4.8196", "default_summary.w2_sq_total", "{:.4f}"),
            ("width of the shape halfway", "1.15", "default_summary.sigma_midpoint", "{:.2f}"),
        ],
    },
    "skills/math/m10/verify_m10_persistent_homology.py": {
        "title": "Persistent Homology, Vietoris–Rips Simplicial Filtrations, Betti Barcodes & Topological Percolation Thresholds in Disordered Media",
        "page": "math/m10/",
        "expected": [
            ("connected components β₀ of 7-vertex flag 2-skeleton", "1", "flag_skeleton_7v.betti_0", "{}"),
            ("1-cycle rank β₁ of 7-vertex flag 2-skeleton", "3", "flag_skeleton_7v.betti_1", "{}"),
            ("Euler–Poincaré characteristic χ = 7 − 10 + 1", "-2", "flag_skeleton_7v.euler_chi", "{}"),
            ("longest schematic H₁ bar L_∞ diagonal distance (nm)", "39.0", "default_slider.longest_h1_diag_dist_nm", "{:.1f}"),
            ("10-point ring (R = 115 px) H₁ birth radius r₁ (px)", "35.54", "ring_10pt_vr.h1_birth_radius_px", "{:.2f}"),
            ("10-point ring (R = 115 px) 4-hop H₁ death radius r₄ (px)", "109.37", "ring_10pt_vr.h1_death_radius_px", "{:.2f}"),
        ],
    },
    "skills/math/m11/verify_m11_kakeya_zero_density.py": {
        "title": 'The 3D Kakeya Preprint of Wang and Zahl and the Guth–Maynard Zero-Density Estimate',
        "page": "math/m11/",
        "expected": [
            ("Guth–Maynard zero-density exponent at σ = 0.75", "0.5769", "default_state.e_gm", "{:.4f}"),
            ("Ingham & Huxley zero-density exponent at σ = 0.75", "0.6000", "default_state.e_ingham", "{:.4f}"),
            ("Ingham–Guth–Maynard crossover exponent at σ = 0.70", "0.6923", "crossover_070.e_gm", "{:.4f}"),
            ("direction count scale at δ = 0.020", "2,500", "default_state.dir_scale", "{:,}"),
            ("planar unit-slab volume πδ at δ = 0.020", "0.0628", "default_state.slab_vol", "{:.4f}"),
        ],
    },
    "skills/math/m13/verify_m13_shannon_capacity.py": {
        "title": 'Shannon Zero-Error Graph Capacity, Lovász Theta Sandwich & the Open Seven-Cycle Gap',
        "page": "math/m13/",
        "expected": [
            ("Lovász theta of the 5-cycle", "2.2361", "c5_slider.lovasz_theta", "{:.4f}"),
            ("Lovász theta of the 7-cycle", "3.3177", "c7_slider.lovasz_theta", "{:.4f}"),
            ("best known lower rate for the 7-cycle", "3.2579", "c7_slider.best_lower_rate", "{:.4f}"),
        ],
    },
    "skills/math/m14/verify_m14_sphere_packing.py": {
        "title": 'Sphere Packing in Dimensions 3, 4, 8 & 24: Cohn–Elkies Bounds, Modular Functions & Open Gaps',
        "page": "math/m14/",
        "expected": [
            ("neighbors of a sphere in the Leech lattice", "196,560", "lattices.d24_Leech.kissing", "{:,}"),
            ("neighbors of a sphere in E8", "240", "lattices.d8_E8.kissing", "{}"),
            ("words in the Golay code", "4,096", "golay_g24.golay_codewords", "{:,}"),
        ],
    },
    "skills/math/m15/verify_m15_ramsey_bounds.py": {
        "title": 'Diagonal Ramsey Numbers: Paley Colorings, Erdős Random Floors, the Book Algorithm & Open Gaps',
        "page": "math/m15/",
        "expected": [
            ("colorings of K6 checked, all of them", "32,768", "r33_exhaustive_k6.k6_total_colorings", "{:,}"),
            ("colorings with only two one-color triangles", "1,760", "r33_exhaustive_k6.k6_extremal_coloring_count", "{:,}"),
            ("Erdős–Szekeres ceiling for k = 5", "70", "default_slider_k5_p050.erdos_szekeres_binomial", "{}"),
        ],
    },
    "skills/math/m16/verify_m16_progression_bounds.py": {
        "title": 'Three-Term Arithmetic Progressions: Behrend Spheres, Fourier Bias & Kelley–Meka Bounds',
        "page": "math/m16/",
        "expected": [
            ("largest progression-free set in 1 to 24", "10", "r3_1_to_24.24", "{}"),
            ("vectors in the 5-digit grid", "625", "default_slider_d5_m4.total_grid_vectors", "{}"),
            ("spherical shells in that grid", "65", "default_slider_d5_m4.shell_count", "{}"),
        ],
    },
    "skills/math/m17/verify_m17_plane_chromatic.py": {
        "title": 'The Chromatic Number of the Plane: Moser Spindles, Hexagonal Tilings & the Open {5, 6, 7} Window',
        "page": "math/m17/",
        "expected": [
            ("edges of the Moser spindle", "11", "reference.moser.edges", "{}"),
            ("4-colorings of the Moser spindle", "384", "reference.moser.colorings_4", "{}"),
            ("4-colorings of the Golomb graph", "2,280", "reference.golomb.colorings_4", "{:,}"),
            ("gap between same-color hexagons", "1.1641", "reference.tiling_ref.same_color_gap", "{:.4f}"),
        ],
    },
    "skills/math/m18/verify_m18_distinct_distances.py": {
        "title": 'Distinct Distances in the Plane: Square vs. Hexagonal Lattices, Rigid-Motion Lifts & the Open Log-Root Gap',
        "page": "math/m18/",
        "expected": [
            ("distinct distances in a 6 by 6 square grid", "19", "s6.distinct_distances", "{}"),
            ("distinct distances in the 37-point hexagonal patch", "15", "h3.distinct_distances", "{}"),
            ("equal-length quadruples in the square grid", "115,120", "s6.equal_length_quadruples", "{:,}"),
        ],
    },
    "skills/physics/p01/verify_p01_keizer_fdt.py": {
        "title": 'Non-Equilibrium Fluctuation-Dissipation Theorems and Allosteric Gating Energetics',
        "page": "physics/p01/",
        "expected": [
            ("modeled coupling efficiency η_c (18.4 k_B T, −30 mV)", "0.881", "default_summary.eta_c", "{:.3f}"),
            ("modeled dissipation ratio R_df = 1 / η_c", "1.135", "default_summary.r_df", "{:.3f}"),
            ("modeled open probability P_O", "0.122", "default_summary.p_open", "{:.3f}"),
            ("modeled TUR product Q_TUR (floor 2.00)", "20.27", "default_summary.q_tur", "{:.2f}"),
            ("modeled uncoupled trap coupling efficiency η_c", "0.096", "default_summary.uncoupled_eta_c", "{:.3f}"),
        ],
    },
    "skills/physics/p02/verify_p02_kuramoto_cilia.py": {
        "title": 'Active Matter Hydrodynamics and Ciliary Metachronal Wave Synchronization',
        "page": "physics/p02/",
        "expected": [
            ("modeled order parameter r", "0.879", "default_summary.kuramoto_r", "{:.3f}"),
            ("modeled shared beat (Hz)", "11.74", "default_summary.f_coll_hz", "{:.2f}"),
            ("modeled wave speed at assumed 24 µm (µm/s)", "281.8", "default_summary.v_wave_um_s", "{:.1f}"),
        ],
    },
    "skills/physics/p03/verify_p03_mucus_rheology.py": {
        "title": 'Soft Matter Rheology and Anomalous Subdiffusion in Entangled Mucin Hydrogels',
        "page": "physics/p03/",
        "expected": [
            ("modeled pore size at 8% solids (nm)", "49.5", "default_summary.cf_8pct_xi_mesh_nm", "{:.1f}"),
            ("modeled subdiffusion alpha at 2%, 65 nm", "0.814", "default_summary.alpha_healthy_65nm", "{:.3f}"),
            ("modeled Ogston void K at 2%, 65 nm", "0.844", "default_summary.ogston_k_healthy_65nm", "{:.3f}"),
            ("modeled Carreau viscosity at 8%, 10 s^-1 (Pa*s)", "1.06", "default_summary.eta_10s_8pct_pa_s", "{:.2f}"),
        ],
    },
    "skills/physics/p04/verify_p04_donnan_brush.py": {
        "title": 'Electrokinetics, Donnan Equilibrium, and Osmotic Compression of the Periciliary Brush',
        "page": "physics/p04/",
        "expected": [
            ("modeled starting brush pressure (Pa)", "303.1", "default_state.pi_brush0_pa", "{:.1f}"),
            ("assumed starting mucus pressure (Pa)", "200.0", "default_state.pi_muc_pa", "{:.1f}"),
        ],
    },
    "skills/physics/p05/verify_p05_wkb_bell_tunneling.py": {
        "title": 'Quantum WKB Barrier Penetration, Bell Parabolic Tunneling Corrections, and Hydrogen Isotope Effects',
        "page": "physics/p05/",
        "expected": [
            ("tunneling probability, hydrogen", "4.15e-09", "default_h_310k.t_wkb_h", "{:.2e}"),
            ("tunneling correction, hydrogen", "2.47", "default_h_310k.kappa_tun_h", "{:.2f}"),
            ("tunneling correction, deuterium", "1.50", "default_h_310k.kappa_tun_d", "{:.2f}"),
        ],
    },
    "skills/physics/p08/verify_p08_bragg_brdf.py": {
        "title": 'Electromagnetic Color Wave Physics: Bragg Thin-Film Interference, Gonioapparent Automotive Pearlescence & Barragán Stucco Optics',
        "page": "physics/p08/",
        "expected": [
            ("second-order peak wavelength at 0°, d = 240 nm (nm)", "588", "default_summary.lam0_nm", "{:.0f}"),
            ("angular color-flop blue shift at 28° (nm)", "-10.9", "default_summary.delta_lambda_28_nm", "{:.1f}"),
            ("second-order peak at d = 160 nm (nm)", "392", "default_summary.lam_160_0deg_nm", "{:.0f}"),
            ("rounded second-order peak at d = 310 nm (nm)", "760", "default_summary.lam_310_0deg_rounded_nm", "{}"),
            ("normal-incidence air–TiO₂ Fresnel reflectance F_0", "0.18", "default_summary.fresnel_air_tio2_f0", "{:.2f}"),
        ],
    },
    "skills/physics/p09/verify_p09_taylor_cone.py": {
        "title": 'Electrohydrodynamic Taylor Cones (49.3°), Rayleigh Fission Limits & Precision Monodisperse Aerosol Jet Physics',
        "page": "physics/p09/",
        "expected": [
            ("Taylor equilibrium half-angle (°)", "49.29", "taylor_half_angle_deg", "{:.2f}"),
            ("external polar root θ_0 (°)", "130.7099", "taylor_theta0_deg", "{:.4f}"),
            ("bare Gañán-Calvo water scale at 1.20 μL/min, 0.45 S/m (μm)", "0.36", "bare_ganan_calvo_water_um", "{:.2f}"),
            ("Rayleigh charge limit at d = 2.42 μm (C)", "2.67e-14", "rayleigh_limit_c_at_2p42um", "{:.2e}"),
            ("water charge relaxation time τ_e at 0.45 S/m (ns)", "1.57", "tau_e_ns_at_k045", "{:.2f}"),
        ],
    },
    "skills/physics/p10/verify_p10_haldane_chern.py": {
        "title": 'Topological Photonics, Haldane–Raghu Photonic Chern Insulators, Berry Curvature & Backscatter-Free Chiral Edge Waveguides',
        "page": "physics/p10/",
        "expected": [
            ("Chern number (m_T = 0.55)", "1", "default_state.chern", "{}"),
            ("model relative bandgap (%)", "14.2", "default_state.gap_pct", "{:.1f}"),
            ("model forward transmission (%)", "99.8", "default_state.trans_pct", "{:.1f}"),
            ("trivial model transmission (%)", "66.5", "trivial_state.trans_pct", "{:.1f}"),
        ],
    },
    "skills/physics/p11/verify_p11_surface_code_femoco.py": {
        "title": 'Fault-Tolerant Quantum Computing & Clean Nitrogen Fixation: Surface-Code Stabilizers, Non-Abelian Anyon Braiding & FeMoCo Catalysis',
        "page": "physics/p11/",
        "expected": [
            ("logical error per cycle at d = 27, p = 0.001", "3.0e-16", "default_state.p_logical", "{:.1e}"),
            ("asymptotic physical qubits per logical tile (2d²)", "1,458", "default_state.n_phys_2d2", "{:,}"),
            ("bare rotated patch qubits (2d² − 1)", "1,457", "default_state.n_phys_bare_patch", "{:,}"),
            ("stabilizer checks in distance-27 patch (d² − 1)", "728", "stabilizer_d27.n_stabilizers", "{}"),
        ],
    },
    "skills/physics/p13/verify_p13_neural_weather_surrogate.py": {
        "title": 'Neural Weather Surrogates and Conservation Drift: Fast Autoregressive Storm Rollouts, Spectral Blurring, and Dual Energy–Enstrophy Guards',
        "page": "physics/p13/",
        "expected": [
            ("energy kept by the surrogate after 10 days", "0.859", "reference_10d_beta035.surrogate_e_ratio", "{:.3f}"),
            ("enstrophy kept by the surrogate", "0.715", "reference_10d_beta035.surrogate_z_ratio", "{:.3f}"),
            ("position error of the crest (km)", "773.1", "reference_10d_beta035.surrogate_crest_err_km", "{:.1f}"),
        ],
    },
    "skills/timegravity/t01/verify_t01_time_slope_geodesic.py": {
        "title": 'Gravity as a Slope in the Rate of Time',
        "page": "timegravity/t01/",
        "expected": [
            ("acceleration from the slope of time (m/s²)", "-9.80665", "central_number.a_eff_m_per_s2", "{:.5f}"),
        ],
        "files": [
            "src/timegravity/t01/files/*.json",
        ],
    },
    "skills/timegravity/t02/verify_t02_gps_one_rate.py": {
        "title": 'Everyone Moves at One Rate',
        "page": "timegravity/t02/",
        "expected": [
            ("gravity's effect on the clock (µs/day)", "45.65", "central_number.grav_us_per_day", "{:.2f}"),
            ("speed's effect on the clock (µs/day)", "-7.21", "central_number.vel_us_per_day", "{:.2f}"),
            ("net (µs/day)", "38.44", "central_number.net_us_per_day", "{:.2f}"),
        ],
        "files": [
            "src/timegravity/t02/files/*.json",
        ],
    },
    "skills/timegravity/t03/verify_t03_poisson_equivalence.py": {
        "title": 'What Sets the Slope',
        "page": "timegravity/t03/",
        "expected": [
            ("surface acceleration (m/s²)", "9.798", "central_number.g_surface_m_s2", "{:.3f}"),
        ],
        "files": [
            "src/timegravity/t03/files/*.json",
        ],
    },
    "skills/timegravity/t04/verify_t04_clock_visibility.py": {
        "title": 'A Clock in Two Places',
        "page": "timegravity/t04/",
        "expected": [
            ("visibility after 1 s at 1 m", "0.9892", "central_number.v_1m_1s_sr_clock", "{:.4f}"),
            ("first zero of the visibility (m·s)", "10.7", "central_number.first_zero_dh_T_m_s", "{:.1f}"),
        ],
        "files": [
            "src/timegravity/t04/files/*.json",
        ],
    },
    "skills/timegravity/t05/verify_t05_entanglement_channels.py": {
        "title": 'Does Gravity Entangle, and Would That Settle It?',
        "page": "timegravity/t05/",
        "expected": [
            ("entanglement phase (rad)", "0.314", "central_number.entanglement_phase_rad", "{:.3f}"),
            ("concurrence", "0.156", "central_number.concurrence", "{:.3f}"),
            ("time to full entanglement (s)", "25.0", "central_number.time_to_full_entanglement_s", "{:.1f}"),
        ],
        "files": [
            "src/timegravity/t05/files/*.json",
        ],
    },
    "skills/timegravity/t06/verify_t06_collapse_bound.py": {
        "title": 'Does Gravity Collapse the Wave?',
        "page": "timegravity/t06/",
        "expected": [
            ("model collapse time (s)", "0.0226", "central_number.tau_1um_1e-14kg_2R_s", "{:.4f}"),
            ("upper limit on the excess photons", "111", "central_number.excess_upper_limit_counts_95", "{:.0f}"),
        ],
        "files": [
            "src/timegravity/t06/files/*.json",
            "data/eotwash2020_table11_4.json",
        ],
    },
    "skills/timegravity/t07/verify_t07_page_wootters.py": {
        "title": 'The Equation with No Time',
        "page": "timegravity/t07/",
        "expected": [
            ("share of the state that satisfies the constraint", "1.0000", "central_number.projection_onto_kernel", "{:.4f}"),
        ],
        "files": [
            "src/timegravity/t07/files/*.json",
        ],
    },
    "skills/timegravity/t08/verify_t08_horizon_thermodynamics.py": {
        "title": 'A Horizon Has a Temperature',
        "page": "timegravity/t08/",
        "expected": [
            ("temperature of a one-solar-mass black hole (nK)", "61.7", "central_number.solar_hawking_temp_nk", "{:.1f}"),
            ("its entropy over k_B", "1.049e+77", "central_number.solar_s_bh_over_kb", "{:.3e}"),
        ],
        "files": [
            "src/timegravity/t08/files/*.json",
        ],
    },
    "skills/timegravity/t09/verify_t09_kerr_ringdown.py": {
        "title": 'A Horizon Rings Like a Bell',
        "page": "timegravity/t09/",
        "expected": [
            ("horizon radius (km)", "158.68", "central_number.gw150914_fiducial.r_plus_km", "{:.2f}"),
            ("ringing frequency (Hz)", "273.07", "central_number.gw150914_fiducial.f_220_hz", "{:.2f}"),
            ("damping time (ms)", "3.747", "central_number.gw150914_fiducial.tau_220_ms", "{:.3f}"),
        ],
        "files": [
            "src/timegravity/t09/files/*.json",
        ],
    },
    "skills/timegravity/t10/verify_t10_page_curve.py": {
        "title": "Page's Counting Argument",
        "page": "timegravity/t10/",
        "expected": [
            ("peak entropy (nats)", "2.966", "central_number.peak_nats", "{:.3f}"),
            ("entropy at the last cut (nats)", "0.692", "central_number.final_nats", "{:.3f}"),
        ],
        "files": [
            "src/timegravity/t10/files/*.json",
        ],
    },
    "skills/timegravity/t11/verify_t11_einselection.py": {
        "title": 'What Selects the World a Clock Sees?',
        "page": "timegravity/t11/",
        "expected": [
            ("record held by two of six modes (bits)", "0.9983", "central_number.k2_plateau_bits", "{:.4f}"),
            ("time for the cosmic background to localize the dust grain (s)", "1.63", "central_number.dust_10um_tau_cmb_s", "{:.2f}"),
        ],
        "files": [
            "src/timegravity/t11/files/*.json",
        ],
    },
    "skills/timegravity/t12/verify_t12_dark_clock.py": {
        "title": 'Two Clocks That Only Meet in Gravity',
        "page": "timegravity/t12/",
        "expected": [
            ("dark matter over ordinary matter", "5.3643", "central_number.dark_to_baryon_ratio", "{:.4f}"),
            ("dark share of matter", "84.3%", "central_number.dark_fraction_of_matter", "{:.1%}"),
        ],
        "files": [
            "src/timegravity/t12/files/*.json",
        ],
    },
    "skills/timegravity/t13/verify_t13_holonomy_soft.py": {
        "title": 'Where Infrared Gravity Meets Gauge Theory',
        "page": "timegravity/t13/",
        "expected": [
            ("obstruction for spin 3", "0.367", "central_number.s3_universal_unit_obstruction_norm", "{:.3f}"),
            ("characteristic memory step", "3.50e-22", "central_number.gw150914_delta_h_char", "{:.2e}"),
        ],
        "files": [
            "src/timegravity/t13/files/*.json",
            "skills/timegravity/t13/*.lean",
        ],
    },
    "skills/toolchain/x01/verify_x01_toolchain_x01_glb_inspector_validator.py": {
        "title": 'Zero-Build WebGL2 GLB Inspector & Byte-Level 2-Manifold Geometry Verifier',
        "page": "toolchain/x01/",
        "expected": [
            ("volume (mm³)", "24,000.0", "geometry_checks.signed_volume_mm3", "{:,.1f}"),
            ("volume with one triangle flipped (mm³)", "22,000.0", "x01_format_checks.flipped_tri0_signed_volume_mm3", "{:,.1f}"),
            ("size of the GLB file (bytes)", "2,716", "x01_format_checks.glb_bytes", "{:,}"),
        ],
        "files": [
            "src/toolchain/x01/files/*.*",
            "skills/toolchain/x01/make_x01.py",
            "src/toolchain/x01/files/fuzz/*",
        ],
        "only": "x01",
    },
    "skills/toolchain/x02/verify_x02_toolchain_x02_parametric_step_3mf_roundtrip.py": {
        "title": 'Code-First Parametric Solids & Measured STEP AP242, 3MF, and GLB Round-Trip Fidelity',
        "page": "toolchain/x02/",
        "expected": [
            ("volume (mm³)", "43,200.0", "geometry_checks.signed_volume_mm3", "{:,.1f}"),
            ("chord error with 32 segments (mm)", "0.0722", "x02_roundtrip_checks.chordal_sagitta_mm", "{:.4f}"),
        ],
        "files": [
            "src/toolchain/x02/files/*.*",
            "skills/toolchain/x02/make_x02.py",
        ],
        "only": "x02",
    },
    "skills/toolchain/x03/verify_x03_toolchain_x03_small_architect_vault_kit.py": {
        "title": "The Small Architecture Studio's Vault, Timber & Reciprocal Frame Kit: Equilibrium to Open CAD",
        "page": "toolchain/x03/",
        "expected": [
            ("horizontal thrust (kN)", "27.0", "x03_coupled_envelope_checks.horizontal_thrust_kN", "{:.1f}"),
            ("net cooling at air temperature (W/m²)", "98.43", "x03_coupled_envelope_checks.q_net_at_ambient_W_m2", "{:.2f}"),
            ("cooling of one bay (W)", "461.8", "x03_coupled_envelope_checks.bay_passive_cooling_W", "{:.1f}"),
        ],
        "files": [
            "src/toolchain/x03/files/*.*",
            "skills/toolchain/x03/make_x03.py",
        ],
        "only": "x03",
    },
    "skills/toolchain/x04/verify_x04_toolchain_x04_miura_ori_dxf_fabricator.py": {
        "title": 'Miura-Ori Deployable Solar Screens: From 3D Folding Kinematics (GLB) to Flat-Pattern DXF',
        "page": "toolchain/x04/",
        "expected": [
            ("volume (mm³)", "144,000.0", "geometry_checks.signed_volume_mm3", "{:,.1f}"),
            ("triangles in the folded sheet", "32", "geometry_checks.faces", "{}"),
        ],
        "files": [
            "src/toolchain/x04/files/*.*",
            "skills/toolchain/x04/make_x04.py",
        ],
        "only": "x04",
    },
    "skills/toolchain/x05/verify_x05_toolchain_x05_simp_manifold_3mf.py": {
        "title": 'Topology-Optimized Structural Struts to Watertight 3MF & Build-Plate Overhang Audit',
        "page": "toolchain/x05/",
        "expected": [
            ("volume (mm³)", "46,080.0", "geometry_checks.signed_volume_mm3", "{:,.1f}"),
            ("steepest wall overhang (degrees)", "14.0362", "x05_strut_checks.max_wall_overhang_deg", "{:.4f}"),
        ],
        "files": [
            "src/toolchain/x05/files/*.*",
            "skills/toolchain/x05/make_x05.py",
        ],
        "only": "x05",
    },
    "skills/toolchain/x06/verify_x06_toolchain_x06_topological_metamaterial_cell.py": {
        "title": 'Sub-Wavelength Acoustic & Topological Metamaterial Unit Cells: Genus g = 1 & Betti-Number Verification',
        "page": "toolchain/x06/",
        "expected": [
            ("volume (mm³)", "349,440.0", "geometry_checks.signed_volume_mm3", "{:,.1f}"),
            ("rank of the edge matrix", "15", "x06_topology_checks.rank_d1_f2", "{}"),
            ("rank of the face matrix", "31", "x06_topology_checks.rank_d2_f2", "{}"),
        ],
        "files": [
            "src/toolchain/x06/files/*.*",
            "skills/toolchain/x06/make_x06.py",
        ],
        "only": "x06",
    },
    "skills/toolchain/x07/verify_x07_toolchain_x07_gauss_bonnet_audit.py": {
        "title": 'Discrete Gauss–Bonnet Curvature & Cotangent-Laplacian Mesh Quality Audit',
        "page": "toolchain/x07/",
        "expected": [
            ("volume (mm³)", "47,416.9", "geometry_checks.signed_volume_mm3", "{:,.1f}"),
            ("sum of the angle defects (rad)", "12.5664", "x07_curvature_checks.gauss_bonnet_sum_rad", "{:.4f}"),
            ("surface area (mm²)", "6,665.5656", "x07_curvature_checks.surface_area_mm2", "{:,.4f}"),
        ],
        "files": [
            "src/toolchain/x07/files/*.*",
            "skills/toolchain/x07/make_x07.py",
        ],
        "only": "x07",
    },
    "skills/toolchain/x08/verify_x08_toolchain_x08_polyhedral_inertia_tipover.py": {
        "title": 'Polyhedral Mass Properties, Principal Inertia & Static Tip-Over Audit',
        "page": "toolchain/x08/",
        "expected": [
            ("volume (mm³)", "48,600.0", "geometry_checks.signed_volume_mm3", "{:,.1f}"),
            ("smallest principal moment (mm⁵)", "8,092,688.82", "x08_mass_stability_checks.principal_moments_mm5.0", "{:,.2f}"),
            ("height of the center of mass (mm)", "30.6", "x08_mass_stability_checks.center_of_mass_mm.2", "{:.1f}"),
        ],
        "files": [
            "src/toolchain/x08/files/*.*",
            "skills/toolchain/x08/make_x08.py",
        ],
        "only": "x08",
    },
}
