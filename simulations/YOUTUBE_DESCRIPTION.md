# Ready-to-paste YouTube description: *What Survives the Fire*

> Reference copy under `simulations/` (outside `src/`). Paste it into YouTube Studio when the film is uploaded. Replace each `0:00` with the final cut times. The player on the site stays off (`data-yt=""`) until then.

---

## English (`EN`)

**What Survives the Fire: from a Moon base to the near-light sky, and the ideas that failed**

A narrated film of about four minutes, in 4K. A rocket climbs through a twilight sky to a base at the Moon's south pole. A warp bubble appears, as it exists only on paper, and then the real sky at 99.4% of light speed, where no rainbow forms. Four particle simulations follow, with the limits we set before running them and the ideas that missed those limits. The film ends by saying what we made up.

Run the physics on your own computer (Python 3.10 or newer, nothing to install):
- Film and live pictures: https://informatico.ai/space/#space-film
- What held and what failed: https://informatico.ai/space/#space-falsification-ledger
- The program, one click: https://informatico.ai/space/#space-sim-lab
- Code on GitHub: https://github.com/senseiewok/informatico.ai/tree/main/simulations

### Chapters, articles and commands
- `0:00` **Rocket climb and the Moon base** (S.02) https://informatico.ai/space/lunar-base-oxygen-vaults-mobility/
  `python simulations/space_frontier_sim.py --mode lunar --export-svg lunar_synodic_month.svg`
- `0:00` **A bubble on paper, then the real sky** (S.03) https://informatico.ai/space/relativistic-starflight-starbow-metric-shells/
  `python simulations/space_frontier_sim.py --mode starbow`
- `0:00` **Dark-matter halo kicked at 55 km/s**
  `python simulations/space_frontier_sim.py --shot 1 --export-ply dwarf_halo_recoil.ply`
- `0:00` **A neutron star 12 km in radius, and the 0.841 fm proton**
  `python simulations/space_frontier_sim.py --shot 2 --export-ply neutron_star_shell.ply`
- `0:00` **A knot with a ruler, and light without one**
  `python simulations/space_frontier_sim.py --shot 3`
- `0:00` **Collapsing light and the √47 spiral** (S.01) https://informatico.ai/space/radiation-collapse-spiral-ladder/
  `python simulations/space_frontier_sim.py --shot 4 --export-ply sqrt47_spiral.ply`
- `0:00` **What failed, and what we made up** https://informatico.ai/space/#space-falsification-ledger

To test the program itself, run `python simulations/space_frontier_sim.py --falsify`. It breaks the formulas on purpose, and the program must fail.

What is known, what is ours: the rocket and near-light formulas are tested physics. The warp bubble is a mathematical solution nobody knows how to build. The higher steps of the √47 spiral and the rough first estimate of about 1.14 Planck times (scaled by the number of kinds of matter) are our own and have not been reviewed. The program runs light teaching models, not the film's own simulations. Educational; not flight, structural or medical advice.

---

## Español (`ES-MX`)

**Lo que Sobrevive al Fuego: de una base lunar al cielo casi a la luz, y las ideas que fallaron**

Una película narrada de unos cuatro minutos, en 4K. Un cohete sube por un cielo de atardecer hasta una base en el polo sur de la Luna. Aparece una burbuja de curvatura, que solo existe en papel, y luego el cielo real al 99.4% de la velocidad de la luz, donde no se forma ningún arcoíris. Siguen cuatro simulaciones de partículas, con los límites que fijamos antes de correrlas y las ideas que no los pasaron. La película termina diciendo qué inventamos.

Corre la física en tu computadora (Python 3.10 o más nuevo, sin instalar nada):
- Película e imágenes en vivo: https://informatico.ai/es-mx/space/#space-film
- Lo que se sostuvo y lo que falló: https://informatico.ai/es-mx/space/#space-falsification-ledger
- El programa, en un clic: https://informatico.ai/es-mx/space/#space-sim-lab
- Código en GitHub: https://github.com/senseiewok/informatico.ai/tree/main/simulations

### Capítulos, artículos y comandos
- `0:00` **Despegue y base lunar** (S.02) https://informatico.ai/es-mx/space/lunar-base-oxygen-vaults-mobility/
  `python simulations/space_frontier_sim.py --mode lunar --export-svg lunar_synodic_month.svg`
- `0:00` **Una burbuja en papel y luego el cielo real** (S.03) https://informatico.ai/es-mx/space/relativistic-starflight-starbow-metric-shells/
  `python simulations/space_frontier_sim.py --mode starbow`
- `0:00` **Halo de materia oscura empujado a 55 km/s**
  `python simulations/space_frontier_sim.py --shot 1 --export-ply dwarf_halo_recoil.ply`
- `0:00` **Una estrella de neutrones de 12 km de radio y el protón de 0.841 fm**
  `python simulations/space_frontier_sim.py --shot 2 --export-ply neutron_star_shell.ply`
- `0:00` **Un nudo con regla y luz sin regla**
  `python simulations/space_frontier_sim.py --shot 3`
- `0:00` **Luz que colapsa y la espiral √47** (S.01) https://informatico.ai/es-mx/space/radiation-collapse-spiral-ladder/
  `python simulations/space_frontier_sim.py --shot 4 --export-ply sqrt47_spiral.ply`
- `0:00` **Lo que falló y lo que inventamos** https://informatico.ai/es-mx/space/#space-falsification-ledger

Para probar el programa mismo, corre `python simulations/space_frontier_sim.py --falsify`. Rompe las fórmulas a propósito y el programa debe fallar.

Qué se sabe y qué es nuestro: las fórmulas del cohete y del cielo casi a la luz son física comprobada. La burbuja de curvatura es una solución matemática que nadie sabe construir. Los pasos más altos de la espiral √47 y la primera estimación burda de unos 1.14 tiempos de Planck (ajustados por el número de tipos de materia) son nuestros y no han sido revisados. El programa corre modelos ligeros para enseñar, no las simulaciones de la película. Material educativo; no es asesoría de vuelo, estructural ni médica.
