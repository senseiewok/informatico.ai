/-
Copyright (c) 2026 Informatico.ai Cross-Scale Essays (ES.14).
License: MIT
Companion Formal Specification: Cross-Scale Essay ES.14 (`porosity-throat-conductance-sieve`)
Core Lean 4 (zero external imports; compiles in pure Lean 4 Prelude).

Epistemic Boundary & Scope (`does_not_cover` — Mandatory, Read Alongside Essay ES.14):
  PorosityThroatSieve.lean checks ONLY the discrete integer algebraic, cleared-denominator
  series-parallel (Wiener), Hagen-Poiseuille r^4 neck, 4-node Kirchhoff Wheatstone bridge,
  Rayleigh monotonicity, and 5-regime sieve inequalities (`DERIVED (NOT MEASURED)` over `Int`):
    (1) SI base-dimension exponent homogeneity for length `L`, area `L^2`, volume `L^3`,
        dimensionless porosity fraction `V_void / V_tot`, and `r^4` geometric factor `L^4`;
    (2) Cleared-denominator Wiener gap identity for all integers `w1, w2, g1, g2`:
        `(w1*g1 + w2*g2)*(w1*g2 + w2*g1) - (w1 + w2)^2 * g1 * g2 = w1 * w2 * (g1 - g2)^2`;
    (3) Series-parallel inequality `G_ser <= G_par` (cleared denominator) for `w1 > 0, w2 > 0,
        g1 >= 0, g2 >= 0, w1*g2 + w2*g1 > 0`, strict when `g1 != g2`;
    (4) Equality characterization `G_ser = G_par <-> g1 = g2` for `w1 > 0, w2 > 0`;
    (5) Half-radius series neck witness `(w1=9, w2=1, r1=2, r2=1)`: void fraction `37/40`,
        arithmetic conductance `145/10`, series conductance `32/5` (60% drop from uniform `16`);
    (6) Quarter-radius throat witness `(w1=9, w2=1, r1=4, r2=1)`: void fraction `145/160`,
        arithmetic-to-series overprediction ratio `122165 / 5120 > 23`;
    (7) Pinched-throat witness `(w1=9, w2=1, r1=2, r2=0)`: void fraction `36/40 = 9/10` and
        arithmetic conductance `144/10 > 0` coexist with zero series numerator (`G_ser = 0`);
    (8) Exact Wheatstone bridge numerator/denominator monotonicity identity:
        `N(e2)*D(e1) - N(e1)*D(e2) = (e2 - e1) * (a*d - b*c)^2` for all integers;
    (9) Balanced-bridge invariance (`a*d = b*c -> G_eff(e) = G_eff(0)`) and Rayleigh
        monotonicity (`e1 <= e2 -> G_eff(e1) <= G_eff(e2)`) as corollaries;
   (10) Asymmetric bridge jump `(16,1,1,16)` (`32/17` at `e=0` to `304/49` at `e=16`) and
        isolated-sink defect `(16,16,0,0,16)` (edge sum `48 > 0`, sink degree `0`, `N = 0`);
   (11) 1D parallel thermal-bridge dual `(w1=9, g1=1; w2=1, g2=16)` (`G_par/G_ser = 145/64 > 2`)
        and 5-regime diagnostic sieve separation.
  What this file does NOT cover: floating-point Laplacian eigenvalues (`lambda_2`), Python
  `fractions.Fraction` Gaussian elimination, entrance/contraction/Sampson hydraulic losses,
  2D/3D thermal spreading, browser SVG/DOM rendering, or empirical permeability measurements.
-/

namespace Informatico.Essays.ES14

/-- 1. SI Base Dimension Exponent Vector `[M, L, T, I, Θ, N, J]` over core `Int`. -/
structure SIDim where
  m : Int := 0
  l : Int := 0
  t : Int := 0
  i : Int := 0
  theta : Int := 0
  n : Int := 0
  j : Int := 0
  deriving DecidableEq, Repr

namespace SIDim

def zero   : SIDim := {}
def add (a b : SIDim) : SIDim :=
  { m := a.m + b.m, l := a.l + b.l, t := a.t + b.t,
    i := a.i + b.i, theta := a.theta + b.theta, n := a.n + b.n, j := a.j + b.j }
def sub (a b : SIDim) : SIDim :=
  { m := a.m - b.m, l := a.l - b.l, t := a.t - b.t,
    i := a.i - b.i, theta := a.theta - b.theta, n := a.n - b.n, j := a.j - b.j }
def smul (k : Int) (a : SIDim) : SIDim :=
  { m := k * a.m, l := k * a.l, t := k * a.t,
    i := k * a.i, theta := k * a.theta, n := k * a.n, j := k * a.j }

def Length : SIDim := { l := 1 }
def Area   : SIDim := smul 2 Length
def Volume : SIDim := smul 3 Length
def GeomR4 : SIDim := smul 4 Length

/-- Theorem 1 (`si_conductance_porosity_homogeneity`):
    Cross-sectional area scales as `L^2`, channel void volume as `L^3`,
    porosity ratio `V_void / V_tot` is dimensionless (`zero`), and the
    Hagen-Poiseuille geometric factor `r^4` scales as `Area * Area = L^4`. -/
theorem si_conductance_porosity_homogeneity :
    add Length Length = Area ∧
    add Area Length = Volume ∧
    sub Volume Volume = zero ∧
    add Area Area = GeomR4 := by
  refine ⟨rfl, rfl, rfl, rfl⟩

end SIDim

/-- Cleared-denominator arithmetic (parallel) numerator `(w1*g1 + w2*g2)` over `(w1 + w2)`. -/
def parNum (w1 w2 g1 g2 : Int) : Int := w1 * g1 + w2 * g2

/-- Cleared-denominator harmonic (series) denominator `(w1*g2 + w2*g1)`. -/
def serDen (w1 w2 g1 g2 : Int) : Int := w1 * g2 + w2 * g1

/-- Cleared-denominator harmonic (series) numerator `(w1 + w2) * g1 * g2`. -/
def serNum (w1 w2 g1 g2 : Int) : Int := (w1 + w2) * g1 * g2

/-- Cleared-denominator Wiener difference:
    `parNum * serDen - (w1 + w2) * serNum = (w1*g1 + w2*g2)*(w1*g2 + w2*g1) - (w1 + w2)^2 * g1 * g2`. -/
def wienerGapCleared (w1 w2 g1 g2 : Int) : Int :=
  parNum w1 w2 g1 g2 * serDen w1 w2 g1 g2 - (w1 + w2) * serNum w1 w2 g1 g2

/-- Theorem 2 (`wiener_cleared_gap_identity`):
    For all integers `w1, w2, g1, g2`, the cleared-denominator arithmetic-minus-harmonic
    difference equals `w1 * w2 * (g1 - g2)^2`. -/
theorem wiener_cleared_gap_identity (w1 w2 g1 g2 : Int) :
    wienerGapCleared w1 w2 g1 g2 = w1 * w2 * ((g1 - g2) * (g1 - g2)) := by
  unfold wienerGapCleared parNum serDen serNum
  grind

/-- Theorem 3 (`wiener_series_le_parallel`):
    For positive weights `w1 > 0, w2 > 0` and non-negative conductances with
    positive harmonic denominator `w1*g2 + w2*g1 > 0`, the cleared-denominator
    series conductance never exceeds the arithmetic conductance, and is strictly
    smaller whenever `g1 != g2`. -/
theorem wiener_series_le_parallel
    (w1 w2 g1 g2 : Int)
    (hw1 : 0 < w1) (hw2 : 0 < w2) (_hden : 0 < serDen w1 w2 g1 g2) :
    (w1 + w2) * serNum w1 w2 g1 g2 ≤ parNum w1 w2 g1 g2 * serDen w1 w2 g1 g2 ∧
    (g1 ≠ g2 → (w1 + w2) * serNum w1 w2 g1 g2 < parNum w1 w2 g1 g2 * serDen w1 w2 g1 g2) := by
  have hgap := wiener_cleared_gap_identity w1 w2 g1 g2
  unfold wienerGapCleared at hgap
  have hwpos : 0 < w1 * w2 := Int.mul_pos hw1 hw2
  have hsq : 0 ≤ (g1 - g2) * (g1 - g2) := by
    by_cases h : 0 ≤ g1 - g2
    · exact Int.mul_nonneg h h
    · have hneg : 0 ≤ -(g1 - g2) := by omega
      have hprod := Int.mul_nonneg hneg hneg
      have heq : (-(g1 - g2)) * (-(g1 - g2)) = (g1 - g2) * (g1 - g2) := Int.neg_mul_neg (g1 - g2) (g1 - g2)
      omega
  have hnonneg : 0 ≤ w1 * w2 * ((g1 - g2) * (g1 - g2)) :=
    Int.mul_nonneg (Int.le_of_lt hwpos) hsq
  refine ⟨by omega, ?_⟩
  intro hne
  have hsqpos : 0 < (g1 - g2) * (g1 - g2) := by
    by_cases h : 0 < g1 - g2
    · exact Int.mul_pos h h
    · have hneg : 0 < -(g1 - g2) := by omega
      have hprod := Int.mul_pos hneg hneg
      have heq : (-(g1 - g2)) * (-(g1 - g2)) = (g1 - g2) * (g1 - g2) := Int.neg_mul_neg (g1 - g2) (g1 - g2)
      omega
  have hpos : 0 < w1 * w2 * ((g1 - g2) * (g1 - g2)) := Int.mul_pos hwpos hsqpos
  omega

/-- Theorem 4 (`wiener_equality_iff_uniform`):
    For positive weights `w1 > 0, w2 > 0`, cleared-denominator arithmetic and
    harmonic conductances coincide if and only if `g1 = g2`. -/
theorem wiener_equality_iff_uniform
    (w1 w2 g1 g2 : Int) (hw1 : 0 < w1) (hw2 : 0 < w2) :
    parNum w1 w2 g1 g2 * serDen w1 w2 g1 g2 = (w1 + w2) * serNum w1 w2 g1 g2 ↔ g1 = g2 := by
  have hgap := wiener_cleared_gap_identity w1 w2 g1 g2
  unfold wienerGapCleared at hgap
  constructor
  · intro heq
    have hz : w1 * w2 * ((g1 - g2) * (g1 - g2)) = 0 := by omega
    have hwne : w1 * w2 ≠ 0 := Int.ne_of_gt (Int.mul_pos hw1 hw2)
    have hsq0 : (g1 - g2) * (g1 - g2) = 0 := by
      rcases Int.mul_eq_zero.mp hz with h | h
      · exact absurd h hwne
      · exact h
    have hd0 : g1 - g2 = 0 := by
      rcases Int.mul_eq_zero.mp hsq0 with h | h <;> exact h
    omega
  · intro heq
    subst heq
    have hz : w1 * w2 * ((g1 - g1) * (g1 - g1)) = 0 := by simp
    omega

/-- Theorem 5 (`poiseuille_half_radius_bottleneck_witness`):
    For a two-segment circular tube `(w1=9, w2=1)` with baseline radius `r1=2` (`g1=16`)
    and a 10% half-radius throat `r2=1` (`g2=1`), void volume stays `37/40` (92.5%) and
    arithmetic mean stays `145/10` (14.5), yet series conductance drops to `32/5` (6.4),
    a 60% reduction from the uniform `16` pipe (`32/5 = (2/5) * 16`) and a `145/64`
    overprediction by the arithmetic mean. -/
theorem poiseuille_half_radius_bottleneck_witness :
    let vVoid : Int := 9 * (2 * 2) + 1 * (1 * 1)
    let vFull : Int := 10 * (2 * 2)
    vVoid = 37 ∧
    vFull = 40 ∧
    parNum 9 1 16 1 = 145 ∧
    serNum 9 1 16 1 = 160 ∧
    serDen 9 1 16 1 = 25 ∧
    serNum 9 1 16 1 * 5 = 32 * serDen 9 1 16 1 ∧
    32 * 5 = 2 * (16 * 5) ∧
    parNum 9 1 16 1 * serDen 9 1 16 1 * 64 = 145 * ((9 + 1) * serNum 9 1 16 1) := by
  unfold parNum serNum serDen
  omega

/-- Theorem 6 (`poiseuille_quarter_radius_throat_witness`):
    At quarter throat radius (`r1=4, r2=1 -> g1=256, g2=1`, equivalent to `r2/r1 = 1/4`)
    over `w2=1` of `10` units, void fraction remains `145/160` (90.625%), yet the ratio
    `G_par / G_ser = 122165 / 5120` exceeds `23` (`23.86x` overprediction). -/
theorem poiseuille_quarter_radius_throat_witness :
    let vVoid : Int := 9 * (4 * 4) + 1 * (1 * 1)
    let vFull : Int := 10 * (4 * 4)
    vVoid = 145 ∧
    vFull = 160 ∧
    parNum 9 1 256 1 = 2305 ∧
    serNum 9 1 256 1 = 2560 ∧
    serDen 9 1 256 1 = 265 ∧
    parNum 9 1 256 1 * serDen 9 1 256 1 = 610825 ∧
    (9 + 1) * serNum 9 1 256 1 = 25600 ∧
    23 * ((9 + 1) * serNum 9 1 256 1) < parNum 9 1 256 1 * serDen 9 1 256 1 := by
  unfold parNum serNum serDen
  omega

/-- Theorem 7 (`pinched_throat_positive_volume_witness`):
    When the 10% throat closes completely (`r2=0, g2=0`), void volume remains `36/40`
    (90.0%) and arithmetic conductance remains `144/10` (14.4 > 0), while the series
    conductance numerator vanishes (`serNum = 0`) with positive denominator (`serDen = 16`). -/
theorem pinched_throat_positive_volume_witness :
    let vVoid : Int := 9 * (2 * 2) + 1 * (0 * 0)
    let vFull : Int := 10 * (2 * 2)
    vVoid = 36 ∧
    vFull = 40 ∧
    parNum 9 1 16 0 = 144 ∧
    0 < parNum 9 1 16 0 ∧
    serNum 9 1 16 0 = 0 ∧
    serDen 9 1 16 0 = 16 ∧
    0 < serDen 9 1 16 0 := by
  unfold parNum serNum serDen
  omega

/-- Exact 4-node Wheatstone bridge effective conductance numerator
    for edges `a = g01, b = g02, c = g13, d = g23, e = g12`. -/
def wheatstoneNum (a b c d e : Int) : Int :=
  e * (a + b) * (c + d) + a * c * (b + d) + b * d * (a + c)

/-- Exact 4-node Wheatstone bridge effective conductance denominator. -/
def wheatstoneDen (a b c d e : Int) : Int :=
  e * (a + b + c + d) + (a + c) * (b + d)

/-- Theorem 8 (`wheatstone_cross_throat_identity`):
    For all integers `a, b, c, d, e1, e2`, the cross-multiplied difference of
    4-node Wheatstone effective conductance between cross-throat values `e2` and `e1`
    factors unconditionally as `(e2 - e1) * (a*d - b*c)^2`. -/
theorem wheatstone_cross_throat_identity (a b c d e1 e2 : Int) :
    wheatstoneNum a b c d e2 * wheatstoneDen a b c d e1 -
      wheatstoneNum a b c d e1 * wheatstoneDen a b c d e2 =
    (e2 - e1) * ((a * d - b * c) * (a * d - b * c)) := by
  unfold wheatstoneNum wheatstoneDen
  grind

/-- Theorem 9 (`wheatstone_balanced_and_rayleigh_monotonicity`):
    Under non-negative conductances and positive denominators (`0 < wheatstoneDen`),
    (i) Balanced-bridge invariance: when `a*d = b*c`, `G_eff(e2) = G_eff(0)`.
    (ii) Cross-throat Rayleigh monotonicity: when `e1 <= e2`, cleared-denominator
         `G_eff(e1) <= G_eff(e2)` (with positive denominators preserving quotient order). -/
theorem wheatstone_balanced_and_rayleigh_monotonicity
    (a b c d e1 e2 : Int)
    (_hden0 : 0 < wheatstoneDen a b c d 0)
    (_hden1 : 0 < wheatstoneDen a b c d e1)
    (_hden2 : 0 < wheatstoneDen a b c d e2) :
    (a * d = b * c →
      wheatstoneNum a b c d e2 * wheatstoneDen a b c d 0 =
        wheatstoneNum a b c d 0 * wheatstoneDen a b c d e2) ∧
    (e1 ≤ e2 →
      wheatstoneNum a b c d e1 * wheatstoneDen a b c d e2 ≤
        wheatstoneNum a b c d e2 * wheatstoneDen a b c d e1) := by
  constructor
  · intro hbal
    have hid := wheatstone_cross_throat_identity a b c d 0 e2
    have hz : a * d - b * c = 0 := by omega
    rw [hz] at hid
    simp only [Int.mul_zero] at hid
    omega
  · intro hle
    have hid := wheatstone_cross_throat_identity a b c d e1 e2
    have hde : 0 ≤ e2 - e1 := by omega
    have hsq : 0 ≤ (a * d - b * c) * (a * d - b * c) := by
      by_cases h : 0 ≤ a * d - b * c
      · exact Int.mul_nonneg h h
      · have hneg : 0 ≤ -(a * d - b * c) := by omega
        have hprod := Int.mul_nonneg hneg hneg
        have heq : (-(a * d - b * c)) * (-(a * d - b * c)) =
            (a * d - b * c) * (a * d - b * c) := Int.neg_mul_neg _ _
        omega
    have hprod : 0 ≤ (e2 - e1) * ((a * d - b * c) * (a * d - b * c)) :=
      Int.mul_nonneg hde hsq
    omega

/-- Theorem 10 (`asymmetric_bridge_and_isolated_sink_witness`):
    (i) On the asymmetric pore bridge `(16, 1, 1, 16)`, opening cross-throat `e` from `0` to `16`
        lifts `G_eff` from `32/17` (`544/289`) to `304/49` (`5168/833`), a `323/98 > 3` gain.
    (ii) On the isolated-sink graph `(16, 16, 0, 0, 16)`, edge conductances sum to `48 > 0`
         (mean `9.6`), yet sink degree `c + d = 0` and `wheatstoneNum = 0`. -/
theorem asymmetric_bridge_and_isolated_sink_witness :
    wheatstoneNum 16 1 1 16 0 = 544 ∧
    wheatstoneDen 16 1 1 16 0 = 289 ∧
    544 * 17 = 32 * 289 ∧
    wheatstoneNum 16 1 1 16 16 = 5168 ∧
    wheatstoneDen 16 1 1 16 16 = 833 ∧
    5168 * 49 = 304 * 833 ∧
    304 * 17 * 98 = 323 * (32 * 49) ∧
    (16 + 16 + 0 + 0 + 16 : Int) = 48 ∧
    wheatstoneNum 16 16 0 0 16 = 0 := by
  unfold wheatstoneNum wheatstoneDen
  omega

/-- Five distinct transport regime classes for ES.14's diagnostic table. -/
inductive RegimeClass where
  | passUniform
  | failThinNeck
  | rejectPinchedTube
  | rejectIsolatedSink
  | failThermalShunt
  deriving DecidableEq, Repr

/-- Deterministic arithmetic classifier mapping `(isParallel, isBridge, stConnected, gNum, gDen, thrNum, thrDen)`
    to one of the five distinct regime classes. -/
def classifyRegime
    (isParallel isBridge stConnected : Bool)
    (gNum gDen thrNum thrDen : Int) : RegimeClass :=
  if isParallel then
    if gNum * thrDen ≤ thrNum * gDen then .passUniform else .failThermalShunt
  else if !stConnected then
    if isBridge then .rejectIsolatedSink else .rejectPinchedTube
  else if thrNum * gDen ≤ gNum * thrDen then
    .passUniform
  else
    .failThinNeck

/-- Theorem 11 (`parallel_thermal_bridge_and_five_regime_separation`):
    (i) 1D parallel thermal-bridge dual `(w1=9, g1=1; w2=1, g2=16)`: parallel conductance
        `5/2 = 2.50` exceeds harmonic proxy `32/29` by the exact ratio `145/64 > 2`.
    (ii) Evaluating `classifyRegime` directly on the five regimes' arithmetic parameters
         assigns five pairwise distinct regime classes. -/
theorem parallel_thermal_bridge_and_five_regime_separation :
    let r1 := classifyRegime false false true (serNum 9 1 16 16) (serDen 9 1 16 16) 8 1
    let r2 := classifyRegime false false true (serNum 9 1 16 1) (serDen 9 1 16 1) 8 1
    let r3 := classifyRegime false false false (serNum 9 1 16 0) (serDen 9 1 16 0) 8 1
    let r4 := classifyRegime false true false (wheatstoneNum 16 16 0 0 16) (wheatstoneDen 16 16 0 0 16) 3 2
    let r5 := classifyRegime true false true (parNum 9 1 1 16) (9 + 1) 3 2
    parNum 9 1 1 16 = 25 ∧
    serNum 9 1 1 16 = 160 ∧
    serDen 9 1 1 16 = 145 ∧
    parNum 9 1 1 16 * 2 = 5 * (9 + 1) ∧
    serNum 9 1 1 16 * 29 = 32 * serDen 9 1 1 16 ∧
    parNum 9 1 1 16 * serDen 9 1 1 16 * 64 = 145 * ((9 + 1) * serNum 9 1 1 16) ∧
    r1 = .passUniform ∧
    r2 = .failThinNeck ∧
    r3 = .rejectPinchedTube ∧
    r4 = .rejectIsolatedSink ∧
    r5 = .failThermalShunt := by
  unfold classifyRegime parNum serNum serDen wheatstoneNum wheatstoneDen
  decide

end Informatico.Essays.ES14
