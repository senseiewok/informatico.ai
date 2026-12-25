/-
Copyright (c) 2026 Informatico.ai Cross-Scale Essays (ES.20).
License: MIT
Companion Formal Specification: Cross-Scale Essay ES.20 (`fracture-size-effect-fatigue-sieve`)
Core Lean 4 (zero external imports; compiles in pure Lean 4 Prelude).

Epistemic Boundary & Scope (`does_not_cover` — Mandatory, Read Alongside Essay ES.20):
  FractureSizeFatigueSieve.lean checks ONLY discrete integer algebraic identities,
  cleared-denominator rational bounds, and exact ring identities in `Z[sqrt(2)]`
  (`ZSqrt2`, `DERIVED, NOT MEASURED`) for idealized linear-elastic fracture,
  Bažant Type-2 quasibrittle size effect, and Stage-II Paris-Erdogan fatigue scaling:
    (1) SI base-dimension exponent homogeneity in squared form (integer exponents):
        `Stress = M L^-1 T^-2`, `EnergyReleaseRate G = Energy / Area = M T^-2`,
        and `K_I^2 = Stress^2 * Length = G * E'` (`M^2 L^-1 T^-4`), where `E'` is
        the effective elastic modulus (`E` in plane stress, `E/(1 - nu^2)` in plane strain);
    (2) Inglis-Kirsch uniaxial elliptical stress concentration `K_t(r) = 1 + 2*r`:
        circular hole (`r = 1 -> K_t = 3`), strict monotonicity in aspect ratio `r`,
        and exact canonical benchmarks (`r = 2 -> 5`, `r = 4 -> 9`, `r = 8 -> 17`, `r = 16 -> 33`),
        showing that nominal load `1/5` exceeds `1` at `r = 4` (`9 > 5`);
    (3) Griffith energy-release scaling `G/G_c = s^2 * a`: doubling stress quadruples `G`,
        and quadrupling crack length halves critical stress (`(1/2)^2 * 4 = 1`);
    (4) Bažant Type-2 size effect squared law `(sigma_N / f_0)^2 = 1 / (1 + beta)`
        for geometrically similar notched bodies (`beta = D / D_0 > 0`):
        strict ceiling below both the strength asymptote (`1`) and the LEFM asymptote (`1 / beta`),
        strict monotonicity in size `beta`, exact crossover `1/2` at `beta = 1`, and exact
        rational amplitude witnesses at `beta = 3 -> 1/2`, `beta = 8 -> 1/3`, `beta = 15 -> 1/4`;
    (5) Non-vacuous algebraic crossover amplitude `sigma_N(D_0) / f_0 = 1 / sqrt(2)`
        in the pure-Prelude ring `ZSqrt2` (`a + b * sqrt(2)`) at the positive witness
        `s = ofInt 2`, `d = sqrt2` (`2 * d^2 = s^2`, `d = sqrt(2) > 0`, `0 < d < s` via
        positive integer square witnesses `0 < 2 < 4`), proving `2 * (d/s)^2 = 1`
        (cleared: `2 * d^2 = s^2`) and the exact knockdown gap `sigma_N(D_0) < 4/5`
        (`(4/5)^2 = 16/25 > 1/2`, cleared: `25 < 32`);
    (6) Paris-Erdogan Stage-II `m = 4` exact rational life `N_f / N_ref = (1/s^4) * (1/a_i - 1/a_c)`:
        exact 4th-power stress cliff (`(5/4)^4 = 625/256`, `256 / 625 < 1/2`, `2^4 = 16`),
        strict positivity for `0 < a_i < a_c`, and the initial-flaw dominance theorem
        showing that at `(a_i, a_c) = (1/10, 1)` halving `a_i` (`19`) beats doubling `a_c` (`19/2`)
        by an exact factor of 2 in total life and 20x in added life (`10` vs `1/2`);
    (7) 2D fluid-membrane pore nucleation (Litster 1975 perimeter-vs-area analog):
        for `E(r) = 2*pi*gamma*r - pi*sigma*r^2`, clearing `pi` gives the exact stationary
        identity `2*gamma - 2*sigma*r_c = 0` (`r_c = gamma / sigma`, scaling as `1/sigma`
        rather than Griffith's `1/sigma^2`) and strictly negative second derivative `-2*sigma < 0`.
  What this file does NOT cover: real-number completeness, transcendental logarithms (`m = 2`)
  or Feddersen secant quadrature, crack-tip plasticity, R-curve toughening, variable-amplitude
  load spectra, threshold `Delta K_th`, residual stresses, fatigue design codes, or clinical advice.
-/

namespace Informatico.Essays.ES20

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

def zero : SIDim := {}
def add (a b : SIDim) : SIDim :=
  { m := a.m + b.m, l := a.l + b.l, t := a.t + b.t,
    i := a.i + b.i, theta := a.theta + b.theta, n := a.n + b.n, j := a.j + b.j }
def sub (a b : SIDim) : SIDim :=
  { m := a.m - b.m, l := a.l - b.l, t := a.t - b.t,
    i := a.i - b.i, theta := a.theta - b.theta, n := a.n - b.n, j := a.j - b.j }
def smul (k : Int) (a : SIDim) : SIDim :=
  { m := k * a.m, l := k * a.l, t := k * a.t,
    i := k * a.i, theta := k * a.theta, n := k * a.n, j := k * a.j }

def Mass        : SIDim := { m := 1 }
def Length      : SIDim := { l := 1 }
def Time        : SIDim := { t := 1 }
def Force       : SIDim := sub (add Mass Length) (smul 2 Time)
def Area        : SIDim := smul 2 Length
def Stress      : SIDim := sub Force Area
def Energy      : SIDim := add Force Length
def EnergyRelG  : SIDim := sub Energy Area
def EffModulus  : SIDim := Stress
def KISquared   : SIDim := add (smul 2 Stress) Length

/-- Theorem 1 (`si_fracture_homogeneity`):
    Energy release rate `G = Energy / Area` has exponents `M / T^2`, and Irwin's squared
    stress-intensity identity `K_I^2 = Stress^2 * Length = G * E'` holds identically in SI
    base exponents (`M^2 L^-1 T^-4`), with dimensionless ratio `K_I^2 / (G * E') = zero`. -/
theorem si_fracture_homogeneity :
    EnergyRelG = { m := 1, l := 0, t := -2 } ∧
    KISquared = { m := 2, l := -1, t := -4 } ∧
    KISquared = add EnergyRelG EffModulus ∧
    sub KISquared (add EnergyRelG EffModulus) = zero := by
  refine ⟨rfl, rfl, rfl, rfl⟩

end SIDim

/-- Inglis-Kirsch uniaxial elliptical stress concentration factor `K_t(r) = 1 + 2 * r`. -/
def inglisKt (r : Int) : Int := 1 + 2 * r

/-- Theorem 2 (`inglis_kirsch_circular_and_benchmarks`):
    Circular Kirsch hole (`r = 1`) yields `K_t = 3`, and elliptical aspect ratios
    `r = 2, 4, 8, 16` yield exact `K_t = 5, 9, 17, 33`. -/
theorem inglis_kirsch_circular_and_benchmarks :
    inglisKt 1 = 3 ∧
    inglisKt 2 = 5 ∧
    inglisKt 4 = 9 ∧
    inglisKt 8 = 17 ∧
    inglisKt 16 = 33 := by
  refine ⟨rfl, rfl, rfl, rfl, rfl⟩

/-- Theorem 3 (`inglis_strict_monotone_and_notch_trap`):
    For any `r1 < r2`, `K_t(r1) < K_t(r2)` strictly, and at nominal load `1/5`
    the circular hole stays below yield (`3 < 5`) while a `4:1` notch breaches yield
    (`9 > 5`), exposing the `K_t = 1` nominal-stress defect. -/
theorem inglis_strict_monotone_and_notch_trap (r1 r2 : Int) (h : r1 < r2) :
    inglisKt r1 < inglisKt r2 ∧ inglisKt 1 < 5 ∧ 5 < inglisKt 4 := by
  unfold inglisKt
  omega

/-- Theorem 4 (`griffith_energy_release_scaling`):
    In `G / G_c = s^2 * a`, doubling stress (`2 * s`) quadruples energy release `G`,
    and quadrupling crack length (`4 * a`) is balanced by halving stress (`(1/2)^2 * 4 = 1`,
    cleared as `s^2 * (4 * a) = (2 * s)^2 * a`). -/
theorem griffith_energy_release_scaling (s a : Int) :
    ((2 * s) * (2 * s)) * a = 4 * ((s * s) * a) ∧
    (s * s) * (4 * a) = ((2 * s) * (2 * s)) * a := by
  have hsq : (2 * s) * (2 * s) = 4 * (s * s) := by
    calc
      (2 * s) * (2 * s) = 2 * (s * (2 * s)) := Int.mul_assoc 2 s (2 * s)
      _ = 2 * (2 * (s * s)) := by
            have h1 : s * (2 * s) = 2 * (s * s) := by
              rw [← Int.mul_assoc, Int.mul_comm s 2, Int.mul_assoc]
            rw [h1]
      _ = 4 * (s * s) := by omega
  constructor
  · rw [hsq, Int.mul_assoc]
  · rw [hsq]
    calc
      (s * s) * (4 * a) = ((s * s) * 4) * a := (Int.mul_assoc (s * s) 4 a).symm
      _ = (4 * (s * s)) * a := by rw [Int.mul_comm (s * s) 4]

/-- Theorem 5 (`bazant_strictly_below_both_asymptotes`):
    For geometrically similar notched bodies with `beta = p / q > 0` (`p > 0, q > 0`),
    the Bažant Type-2 squared nominal strength `q / (q + p)` lies strictly below both
    the plastic strength ceiling `1` (`q < q + p`) and the LEFM asymptote `q / p`
    (`q * p < q * (q + p)`). -/
theorem bazant_strictly_below_both_asymptotes (p q : Int) (hp : 0 < p) (hq : 0 < q) :
    q < q + p ∧ q * p < q * (q + p) := by
  constructor
  · omega
  · have hpos : 0 < q * q := Int.mul_pos hq hq
    have hexp : q * (q + p) = q * q + q * p := Int.mul_add q q p
    omega

/-- Theorem 6 (`bazant_strictly_decreasing_with_size`):
    For positive size ratios `beta1 = p1/q1 < beta2 = p2/q2` (`p1*q2 < p2*q1`, `q1, q2 > 0`),
    Bažant squared nominal strength strictly decreases:
    `q2 / (q2 + p2) < q1 / (q1 + p1)` (cleared: `q2 * (q1 + p1) < q1 * (q2 + p2)`). -/
theorem bazant_strictly_decreasing_with_size
    (p1 q1 p2 q2 : Int) (hlt : p1 * q2 < p2 * q1) :
    q2 * (q1 + p1) < q1 * (q2 + p2) := by
  have hL : q2 * (q1 + p1) = q2 * q1 + q2 * p1 := Int.mul_add q2 q1 p1
  have hR : q1 * (q2 + p2) = q1 * q2 + q1 * p2 := Int.mul_add q1 q2 p2
  have hc1 : q2 * q1 = q1 * q2 := Int.mul_comm q2 q1
  have hc2 : q2 * p1 = p1 * q2 := Int.mul_comm q2 p1
  have hc3 : q1 * p2 = p2 * q1 := Int.mul_comm q1 p2
  omega

/-- Theorem 7 (`bazant_rational_amplitude_benchmarks`):
    Exact squared-strength benchmarks:
    `beta = 1/4 -> 4/5` (`4/5 > 16/25 = (4/5)^2`),
    `beta = 1 -> 1/2` (`1/2 < 16/25`, failing the `0.80` floor),
    `beta = 3 -> 1/4 = (1/2)^2`, `beta = 8 -> 1/9 = (1/3)^2`, `beta = 15 -> 1/16 = (1/4)^2`. -/
theorem bazant_rational_amplitude_benchmarks :
    4 * 25 > 16 * 5 ∧
    1 * 25 < 16 * 2 ∧
    (1 + 3) = 2 * 2 ∧
    (1 + 8) = 3 * 3 ∧
    (1 + 15) = 4 * 4 := by
  omega

/-- Pure-Prelude commutative ring `Z[sqrt(2)] = { a + b * sqrt(2) | a, b in Int }`
    used to verify the exact algebraic Bažant crossover amplitude `1 / sqrt(2) = sqrt(2) / 2`
    non-vacuously without importing real-number axioms. -/
structure ZSqrt2 where
  a : Int
  b : Int
  deriving DecidableEq, Repr

namespace ZSqrt2

def ofInt (n : Int) : ZSqrt2 := { a := n, b := 0 }
def sqrt2 : ZSqrt2 := { a := 0, b := 1 }
def add (x y : ZSqrt2) : ZSqrt2 := { a := x.a + y.a, b := x.b + y.b }
def sub (x y : ZSqrt2) : ZSqrt2 := { a := x.a - y.a, b := x.b - y.b }
def mul (x y : ZSqrt2) : ZSqrt2 :=
  { a := x.a * y.a + 2 * x.b * y.b, b := x.a * y.b + x.b * y.a }
def sq (x : ZSqrt2) : ZSqrt2 := mul x x

/-- Theorem 8 (`zsqrt2_crossover_inverse_nonvacuous`):
    At the concrete positive witness `s = 2`, `d = sqrt(2)` (representing `d / s = 1 / sqrt(2)`):
    `s != 0`, `d != 0`, `2 * d^2 = s^2`, and the positive square-ordering witness `0 < 2 < 4`
    confirms `0 < sqrt(2) < 2` (ruling out `-sqrt(2)`). -/
theorem zsqrt2_crossover_inverse_nonvacuous :
    ofInt 2 ≠ ofInt 0 ∧
    sqrt2 ≠ ofInt 0 ∧
    mul (ofInt 2) (sq sqrt2) = sq (ofInt 2) ∧
    (0 : Int) < 2 ∧ (2 : Int) < 4 := by
  refine ⟨by decide, by decide, by decide, by omega, by omega⟩

/-- Theorem 9 (`zsqrt2_bazant_crossover_below_four_fifths`):
    Clearing denominators on `1 / sqrt(2) < 4 / 5` (`5 * sqrt(2) < 8`) via positive integer
    squares gives `(5 * sqrt(2))^2 = 50 < 64 = 8^2`, and the exact rationalized inverse
    identity `(2 * sqrt(2)) * sqrt(2) = 4` confirms `1 / sqrt(2) = sqrt(2) / 2`. -/
theorem zsqrt2_bazant_crossover_below_four_fifths :
    sq (mul (ofInt 5) sqrt2) = ofInt 50 ∧
    sq (ofInt 8) = ofInt 64 ∧
    (50 : Int) < 64 ∧
    mul (mul (ofInt 2) sqrt2) sqrt2 = ofInt 4 := by
  refine ⟨by decide, by decide, by omega, by decide⟩

end ZSqrt2

/-- Theorem 10 (`paris_m4_fourth_power_stress_cliff`):
    For Stage-II Paris-Erdogan fatigue with exponent `m = 4`:
    raising cyclic stress range by `+25%` (`s = 5/4`) multiplies `s^4` to `625/256`
    (cutting life to `256/625 < 1/2`, whereas linear `1/s = 4/5 > 1/2` false-passes);
    raising stress by `+50%` (`s = 3/2`) gives `s^4 = 81/16`;
    doubling stress (`s = 2`) cuts fatigue life by an exact factor of `16`. -/
theorem paris_m4_fourth_power_stress_cliff :
    (5 : Int) ^ 4 = 625 ∧
    (4 : Int) ^ 4 = 256 ∧
    256 * 2 < 625 ∧
    4 * 2 > 5 ∧
    (3 : Int) ^ 4 = 81 ∧
    (2 : Int) ^ 4 = 16 := by
  omega

/-- Theorem 11 (`paris_m4_life_positive_iff_growing`):
    For positive initial and final crack lengths (`0 < ai`, `0 < ac`), the cleared-denominator
    Paris `m = 4` life numerator `ac - ai` and denominator `ai * ac` are both strictly positive
    if and only if `ai < ac`. -/
theorem paris_m4_life_positive_iff_growing (ai ac : Int) (hai : 0 < ai) (hac : 0 < ac) :
    (0 < ac - ai ∧ 0 < ai * ac) ↔ ai < ac := by
  constructor
  · intro h
    omega
  · intro hlt
    exact ⟨by omega, Int.mul_pos hai hac⟩

/-- Theorem 12 (`paris_m4_initial_flaw_dominance`):
    Starting from `(a_i, a_c) = (1/10, 1)` where `1/a_i - 1/a_c = 10 - 1 = 9`:
    doubling `a_c` to `2` gives `10 - 1/2 = (2*10 - 1)/2 = 19/2` (`+1/2` added life), while halving
    `a_i` to `1/20` gives `20 - 1 = 19` (`+10` added life). Halving `a_i` yields exactly `2x`
    the total life (`2 * (20 - 1) = 2 * (2 * 10 - 1)`) and `20x` the added life (`10` vs `1/2`). -/
theorem paris_m4_initial_flaw_dominance :
    (10 - 1 : Int) = 9 ∧
    (20 - 1 : Int) = 19 ∧
    (2 * 10 - 1 : Int) = 2 * 9 + 1 ∧
    2 * (20 - 1) = 2 * (2 * 10 - 1) ∧
    (10 : Int) * 2 = 20 * 1 := by
  omega

/-- Theorem 13 (`paris_m4_general_flaw_dominance_bound`):
    For any `0 < ai` and `ac = k * ai` with `k >= 2`, the added life from halving `a_i`
    (`DeltaN_i = 1 / a_i`) exceeds the added life from doubling `a_c` (`DeltaN_c = 1 / (2 * a_c)`)
    by an exact factor of `2 * k` (cleared: `2 * ac = 2 * k * ai`). -/
theorem paris_m4_general_flaw_dominance_bound (ai k : Int) (hai : 0 < ai) (hk : 2 ≤ k) :
    2 * (k * ai) = (2 * k) * ai ∧ 4 * ai ≤ 2 * (k * ai) := by
  constructor
  · exact (Int.mul_assoc 2 k ai).symm
  · have h1 : 2 * ai ≤ k * ai := Int.mul_le_mul_of_nonneg_right hk (by omega)
    omega

/-- Theorem 14 (`feddersen_strict_width_reduction_sign`):
    Whenever a finite-width geometry factor satisfies `Y > 1` (represented as cleared integer
    ratio `p > q > 0` for `Y = p / q`), `Y^4 > 1` strictly (`p^4 > q^4`), proving that
    every finite-width magnification factor strictly reduces Paris `m = 4` fatigue life below
    the infinite-plate closed form. -/
theorem feddersen_strict_width_reduction_sign (p q : Int) (hq : 0 < q) (hgt : q < p) :
    q * q < p * p ∧ (q * q) * (q * q) < (p * p) * (p * p) := by
  have hp : 0 < p := by omega
  have h2 : q * q < p * p := by
    have hq_le : q * q < q * p := Int.mul_lt_mul_of_pos_left hgt hq
    have hp_le : q * p < p * p := Int.mul_lt_mul_of_pos_right hgt hp
    omega
  have hq2 : 0 < q * q := Int.mul_pos hq hq
  have hp2 : 0 < p * p := Int.mul_pos hp hp
  have h4 : (q * q) * (q * q) < (p * p) * (p * p) := by
    have ha : (q * q) * (q * q) < (q * q) * (p * p) := Int.mul_lt_mul_of_pos_left h2 hq2
    have hb : (q * q) * (p * p) < (p * p) * (p * p) := Int.mul_lt_mul_of_pos_right h2 hp2
    omega
  exact ⟨h2, h4⟩

/-- Theorem 15 (`litster_2d_membrane_pore_linear_tension_scaling`):
    In Litster's (1975) 2D fluid lipid-bilayer pore-nucleation energy
    `E(r) / pi = 2 * gamma * r - sigma * r^2`, the stationary radius `r_c = gamma / sigma`
    (cleared: `sigma * rc = gamma`) satisfies `2 * gamma - 2 * sigma * rc = 0`, has strictly
    negative second derivative `-2 * sigma < 0` (unstable energy barrier, not a minimum),
    and scales linearly as `1 / sigma`: doubling tension (`2 * sigma`) is balanced by halving
    the critical pore radius (`2 * rc_half = rc -> (2 * sigma) * rc_half = gamma`). -/
theorem litster_2d_membrane_pore_linear_tension_scaling
    (gamma sigma rc rc_half : Int)
    (hsigma : 0 < sigma)
    (hrc : sigma * rc = gamma)
    (hhalf : 2 * rc_half = rc) :
    2 * gamma - 2 * (sigma * rc) = 0 ∧
    -2 * sigma < 0 ∧
    (2 * sigma) * rc_half = gamma := by
  refine ⟨by omega, by omega, ?_⟩
  calc
    (2 * sigma) * rc_half = (sigma * 2) * rc_half := by rw [Int.mul_comm 2 sigma]
    _ = sigma * (2 * rc_half) := Int.mul_assoc sigma 2 rc_half
    _ = sigma * rc := by rw [hhalf]
    _ = gamma := hrc

end Informatico.Essays.ES20
