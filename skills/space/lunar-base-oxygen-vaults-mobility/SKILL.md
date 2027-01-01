---
name: lunar-base-oxygen-vaults-mobility
description: Check first-principles stoichiometry, polar solar duty cycle, sintered-regolith funicular arch uplift and middle-third equilibrium, closed-loop farming vacuum-radiator sizing, 1/6-g wheel crest lift-off traction, and 8-body 2-manifold CAD kit closure for the Space & Cosmos Lunar South Pole monograph (S.02).
license: MIT
compatibility: Plain Markdown and Python 3 standard library; no network or model dependency.
---

# Lunar South Pole Base, Oxygen ISRU, Funicular Vaults & 1/6-g Mobility (`S.02`)

> **Educational Engineering Boundary (`EN`):** This skill ships an educational parametric systems model and a conceptual 8-body 2-manifold CAD kit. Nothing in this skill or its outputs is certified for flight hardware, structural design, pressure-vessel safety, radiation protection, or life-support operations. The 11 Crossref-listed primary papers are cited solely for methods, mechanisms, and engineering paradigms; slider defaults are explicit first-principles or parametric design inputs.
>
> **Frontera Educativa de Ingeniería (`ES-MX`):** Esta habilidad ofrece un modelo educativo paramétrico y un kit CAD conceptual de 8 cuerpos cerrados (2-variedad). Nada aquí está certificado para hardware de vuelo, diseño estructural, recipientes a presión, blindaje contra radiación ni soporte vital. Los 11 artículos citados respaldan métodos y paradigmas; los valores de los controles son entradas paramétricas educativas.

## 1. Scripts Included (Pure Python 3 Stdlib)

- `skills/space/lunar-base-oxygen-vaults-mobility/verify_space_lunar_base_oxygen_vaults_mobility.py`:
  1. **Oxygen ISRU stoichiometry & polar solar duty cycle:** exact ilmenite $\text{FeTiO}_3$ reducible oxygen mass fraction `15.999 / 151.709 = 0.1054585`, hydrogen-reduction yield vs molten regolith electrolysis (MRE) sensible + fusion thermal demand at `ΔT = 1600 K`, daily excavation mass, and eclipse-buffered polar array power.
  2. **Sintered regolith funicular vault & 1/6-g uplift paradox:** dead-load gravity cancellation in `z(x) = f(1 - 4x^2/L^2)` (`H_0 = q L^2 / (8f)`), areal shielding `Σ = ρ h / 10` (`450 g/cm^2` at `1800 kg/m^3, 2.5 m`), overburden `q_reg = 7.3125 kPa`, and inner pressure-bladder decoupling keeping the outer regolith shell purely compressive within Heyman's middle-third kern (`|e| <= t/6`).
  3. **Bioregenerative farming vault & vacuum radiators:** photosynthetic oxygen and caloric closure fractions vs crop canopy area and crew size, plus closed-loop internal condensation heat rejection `Q_rej = P_LED + Q_crew - m_bio * ΔH_bio` and Stefan–Boltzmann vacuum radiator area with lunar horizon view factor `F_space`.
  4. **1/6-g articulated wheel-hopper mobility & CAD closure:** crest centrifugal unloading `N_w(v)`, Bekker `n = 1` parabolic-arc sinkage `z_0 = [3 N_w / (2 b k_phi sqrt(2 R))]^(2/3)`, compaction resistance `R_c`, Mohr–Coulomb / Janosi–Hanamoto drawbar pull `DP(v, s)`, crest contact-loss (lift-off) velocity `v_crit = sqrt(g_Moon * R_crest * cos(theta))`, ballistic hop range `d_hop = v_0^2 sin(2α) / g_Moon`, and closed 2-manifold triangle-edge check of `lunar_base_rover_kit.glb`.
- `skills/space/lunar-base-oxygen-vaults-mobility/make_s02_lunar_kit.py`: generates the 8-body 2-manifold `lunar_base_rover_kit.glb`, XML-escaped `lunar_base_rover_kit.3mf`, and SHA-256 `manifest.json` under `src/space/lunar-base-oxygen-vaults-mobility/files/`.

## 2. Run & Planted-Defect Check

```powershell
python -X utf8 skills/space/lunar-base-oxygen-vaults-mobility/verify_space_lunar_base_oxygen_vaults_mobility.py
python -X utf8 skills/space/lunar-base-oxygen-vaults-mobility/verify_space_lunar_base_oxygen_vaults_mobility.py --planted-defect
```

The clean run exits `0` with JSON `"status": "PASS"`. Passing `--planted-defect` removes inner pressure-bladder decoupling (`P_hab - q_reg > 0` net tensile blowout) and shifts asymmetric load eccentricity past Heyman's middle-third kern (`|e| > t/6`), driving non-zero exit with `"status": "FAIL"`.
