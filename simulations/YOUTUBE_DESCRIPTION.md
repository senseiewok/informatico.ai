# Ready-to-Paste YouTube Description & Breadcrumbs — *What Survives the Fire*

> Pure reference copy living under `simulations/` (outside `src/`). Paste into YouTube Studio when uploading the film; replace `0:00` timestamps with the final locked cut times.

---

## English (`EN`)

**What Survives the Fire — Seven Scales, From Supernovae to the `√47` Collapse Spiral**

Run every calculation from this film on your own machine with zero external packages (Python 3.10+ stdlib only):
- Interactive hub & film stage: https://informatico.ai/space/#space-film
- Runnable Simulation Lab (1-click download): https://informatico.ai/space/#space-sim-lab
- GitHub source & README: https://github.com/senseiewok/informatico.ai/tree/main/simulations

### Chapters & Runnable CLI Breadcrumbs
- `0:00` **Shot 1 — Supernova Sky & Dwarf-Halo `55 km/s` Recoil**
  `python simulations/space_frontier_sim.py --shot 1 --export-ply dwarf_halo_recoil.ply`
- `0:00` **Shot 2 — `12 km` Neutron Star & `0.841 fm` Nucleon Squeeze**
  `python simulations/space_frontier_sim.py --shot 2 --export-ply neutron_star_shell.ply`
- `0:00` **Shot 3 — Skyrmion Knot vs. Rulerless Radiation**
  `python simulations/space_frontier_sim.py --shot 3`
  Read S.01: https://informatico.ai/space/radiation-collapse-spiral-ladder/
- `0:00` **Shot 4 — The `√47` Collapse Spiral & Unreviewed Planck-Trace Estimate**
  `python simulations/space_frontier_sim.py --shot 4 --export-ply sqrt47_spiral.ply`
  Unreviewed leading-order Planck-trace estimate (`~1.14 t_P*`). Read S.01: https://informatico.ai/space/radiation-collapse-spiral-ladder/
- Companion engineering monograph (**S.02 Lunar South Pole Base & 8-body CAD kit**):
  https://informatico.ai/space/lunar-base-oxygen-vaults-mobility/
  `python simulations/space_frontier_sim.py --mode lunar --export-svg lunar_synodic_month.svg`

Scope note: `space_frontier_sim.py` runs fast stdlib mean-field halo and two-regime toy TOV teaching models alongside analytic Evans–Coleman and `S.02` first-principles equations. Educational physics and engineering simulations — not flight, structural, or medical advice.

---

## Español (`ES-MX`)

**Lo que Sobrevive al Fuego — Siete Escalas, de Supernovas a la Espiral `√47`**

Ejecuta cada cálculo de este documental en tu computadora sin instalar paquetes externos (solo librería estándar de Python 3.10+):
- Hub interactivo y escenario: https://informatico.ai/es-mx/space/#space-film
- Laboratorio descargable en un clic: https://informatico.ai/es-mx/space/#space-sim-lab
- Código fuente en GitHub: https://github.com/senseiewok/informatico.ai/tree/main/simulations

### Capítulos y Comandos por Escena
- `0:00` **Toma 1 — Cielo de Supernovas y Retroceso de Halo Enano (`55 km/s`)**
  `python simulations/space_frontier_sim.py --shot 1 --export-ply dwarf_halo_recoil.ply`
- `0:00` **Toma 2 — Estrella de Neutrones de `12 km` y Nucleón de `0.841 fm`**
  `python simulations/space_frontier_sim.py --shot 2 --export-ply neutron_star_shell.ply`
- `0:00` **Toma 3 — Nudo Skyrmion frente a Radiación sin Regla**
  `python simulations/space_frontier_sim.py --shot 3`
  Lee S.01: https://informatico.ai/es-mx/space/radiation-collapse-spiral-ladder/
- `0:00` **Toma 4 — La Espiral de Colapso `√47` y Estimación sin Revisión de la Traza de Planck**
  `python simulations/space_frontier_sim.py --shot 4 --export-ply sqrt47_spiral.ply`
  Estimación preliminar sin revisión por pares de la traza de Planck (`~1.14 t_P*`). Lee S.01: https://informatico.ai/es-mx/space/radiation-collapse-spiral-ladder/
- Monografía complementaria (**S.02 Base Lunar y kit CAD de 8 cuerpos**):
  https://informatico.ai/es-mx/space/lunar-base-oxygen-vaults-mobility/
  `python simulations/space_frontier_sim.py --mode lunar --export-svg lunar_synodic_month.svg`

Nota de alcance: `space_frontier_sim.py` ejecuta modelos educativos ligeros en stdlib (halo de campo medio y TOV de juguete en dos regímenes) junto con ecuaciones exactas de Evans–Coleman y primeros principios de `S.02`. Simulaciones educativas de física e ingeniería — no son asesoría de vuelo, estructural ni médica.
