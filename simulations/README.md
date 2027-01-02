# Frontier Space & Physics Simulation Lab (`space_frontier_sim.py`)

Pure Python 3.10+ standard-library simulation script — **zero third-party packages, zero network calls**. Run every shot and monograph check in under ~2 seconds:

```bash
python simulations/space_frontier_sim.py
```

## 3-Way Breadcrumb Trail (Film ↔ Simulation ↔ Monographs)

| Entry Point | Link | Paired CLI Command |
| :--- | :--- | :--- |
| **Film Stage** (*"What Survives the Fire"*) | [informatico.ai/space/#space-film](https://informatico.ai/space/#space-film) | `python simulations/space_frontier_sim.py` |
| **Shot 1** — Dwarf-Halo `55 km/s` Recoil | [informatico.ai/space/#space-film](https://informatico.ai/space/#space-film) | `python simulations/space_frontier_sim.py --shot 1 --export-ply dwarf_halo_recoil.ply` |
| **Shot 2** — `12 km` TOV Star & `0.841 fm` Nucleon | [informatico.ai/space/#space-film](https://informatico.ai/space/#space-film) | `python simulations/space_frontier_sim.py --shot 2 --export-ply neutron_star_shell.ply` |
| **Shot 3** — Skyrmion Knot vs Rulerless Radiation | [S.01 Monograph](https://informatico.ai/space/radiation-collapse-spiral-ladder/) | `python simulations/space_frontier_sim.py --shot 3` |
| **Shot 4** — `√47` Collapse Spiral & Horizon | [S.01 Monograph](https://informatico.ai/space/radiation-collapse-spiral-ladder/) | `python simulations/space_frontier_sim.py --shot 4 --export-ply sqrt47_spiral.ply` |
| **S.02** — 720-h Lunar South Pole Synodic Month | [S.02 Monograph](https://informatico.ai/space/lunar-base-oxygen-vaults-mobility/) | `python simulations/space_frontier_sim.py --mode lunar --export-svg lunar_synodic_month.svg` |
| **S.03** — Sky at `0.994c`, warp bubble on paper, rocket wall | [S.03](https://informatico.ai/space/relativistic-starflight-starbow-metric-shells/) | `python simulations/space_frontier_sim.py --mode starbow` |
| **What held, what failed** | [informatico.ai/space/#space-falsification-ledger](https://informatico.ai/space/#space-falsification-ledger) | `python simulations/space_frontier_sim.py --falsify` |
| **Sim Lab Card** (1-click download) | [informatico.ai/space/#space-sim-lab](https://informatico.ai/space/#space-sim-lab) | [`YOUTUBE_DESCRIPTION.md`](YOUTUBE_DESCRIPTION.md) |

## Exporters & Planted-Defect Check

```bash
# Export 3D XYZRGB point cloud (Blender, MeshLab, CloudCompare, Unreal Engine)
python simulations/space_frontier_sim.py --shot 1 --export-ply dwarf_halo_recoil.ply

# Export standalone 2-panel SVG chart (open in any browser)
python simulations/space_frontier_sim.py --export-svg space_results.svg

# Machine-readable JSON summary
python simulations/space_frontier_sim.py --json

# Planted-defect knockout across every selected mode (must exit 1 with status FAIL)
python simulations/space_frontier_sim.py --planted-defect
python simulations/space_frontier_sim.py --falsify   # the same switch, shorter name
```

Optional tuning flags: `--mode {all,spiral,halo,neutron,lunar,starbow}`, `--shot {1,2,3,4}`, `--particles N` (`64..50000`, default `2400`), and `--seed INT` (default `2027`).

> **Scope note:** The halo simulator is a lightweight stdlib spherical-shell mean-field model (not a `300,000`-particle run). The neutron-star solver is a toy two-regime polytrope teaching model referencing the `7–13.5 MeV/fm³` band read by eye from Fig. 3 of Danielewicz, Lacey & Lynch 2002 (`10.1126/science.1078070`). The `starbow` mode treats stars as ideal black bodies and traces light through Alcubierre's bubble for an observer at its center, below light speed; its finding that star crowding fades with a thinner wall is ours and unreviewed. McKinley & Doherty 1979 (`10.1119/1.11834`) report that a starbow does not appear, so the mode is named for the idea it tests. The lunar model is an educational parametric study — not flight, structural, pressure-vessel, radiation-protection, or life-support design guidance.
