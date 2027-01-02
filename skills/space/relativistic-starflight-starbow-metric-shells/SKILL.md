---
name: relativistic-starflight-starbow-metric-shells
description: Check the numbers behind "The rainbow a starship would not see" (S.03) - where stars appear and how their light shifts at 0.994 of light speed, why a shifted black body stays a black body so no rainbow forms, the mass a rocket of pure light needs, and how light crosses a slower-than-light Alcubierre warp bubble. Use when computing relativistic aberration, Doppler shift, relativistic rocket mass ratios, or reviewing claims about a starbow or the view from a warp drive.
license: MIT
compatibility: Plain Markdown and Python 3 standard library; no network or model dependency.
---

# The rainbow a starship would not see (`S.03`)

> **What is known and what is ours (`EN`):** star angles, color shift and the rocket equation are tested physics. McKinley & Doherty 1979 (`10.1119/1.11834`, abstract read) report that a starbow does not appear. Alcubierre's bubble (`10.1088/0264-9381/11/5/001`) is a mathematical solution that needs negative energy. That the crowding of stars fades as the bubble's wall gets thinner is our own calculation, for an observer at the exact center and below light speed. It is **UNREVIEWED**.
>
> **Qué se sabe y qué es nuestro (`ES-MX`):** los ángulos de las estrellas, el cambio de color y la ecuación del cohete son física comprobada. La burbuja de Alcubierre es una solución matemática que necesita energía negativa. Que el amontonamiento de estrellas se desvanezca con una pared más delgada es un cálculo nuestro, **sin revisar**, para alguien justo en el centro y por debajo de la velocidad de la luz.

## 1. Two angles, two formulas

Measure angles from straight ahead. `theta` is the star's own angle for someone at rest among the stars; `theta'` is the angle seen from the ship.

- `cos(theta') = (cos(theta) + beta) / (1 + beta cos(theta))`
- `delta = gamma (1 + beta cos(theta)) = 1 / (gamma (1 - beta cos(theta')))`

Common mistake: using `theta` in the second form. At `beta = 0.994` a star at the side (`theta = 90 deg`) is seen at `6.28 deg` and its light gains `gamma = 9.14`. Straight ahead the gain is `gamma (1 + beta) = 18.230`.

## 2. Why there is no rainbow

A boost keeps `I / nu^3`. A black body at temperature `T` shifted by `delta` is therefore a black body at `delta T`. Each star keeps an ordinary star color. The checker counts photons (energy, arrival rate, band width, image size) and compares the result with a hotter black body. Dust and spectral lines change details.

## 3. The bubble

For light reaching the center of the bubble, seen energy over sent energy is `1 + (v/c) cos(theta)`. A star at the side does not move. Clark, Hiscock & Larson 1999 (`10.1088/0264-9381/16/12/313`) found forward crowding for a soft wall.

## 4. Run it

```powershell
python -X utf8 skills/space/relativistic-starflight-starbow-metric-shells/verify_space_relativistic_starflight_starbow_metric_shells.py
python -X utf8 skills/space/relativistic-starflight-starbow-metric-shells/verify_space_relativistic_starflight_starbow_metric_shells.py --planted-defect
```

The first prints one JSON line with `"status": "PASS"` and exits `0`. The second drops `1 + beta cos(theta)` and must exit `1`.

## 5. Not checked

Dust, interstellar gas hitting the ship, the diffuse glow of the sky, real star spectra, an observer off the bubble's center, speeds above light, and whether any bubble can be made or set in motion.
