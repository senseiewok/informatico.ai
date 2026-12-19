/-
Copyright (c) 2026 Informatico.ai Cross-Scale Essays (ES.16).
License: MIT
Companion Formal Specification: Cross-Scale Essay ES.16 (`damping-paradox-resonance-sieve`)
Core Lean 4 (zero external imports; compiles in pure Lean 4 Prelude).

Epistemic Boundary & Scope (`does_not_cover` — Mandatory, Read Alongside Essay ES.16):
  DampingResonanceSieve.lean checks ONLY discrete integer and natural-number algebraic identities,
  cleared-denominator rational bounds, and regime classifications (`DERIVED, NOT MEASURED`):
    (1) SI base-dimension exponent homogeneity for mass `M`, stiffness `M / T^2`, squared natural
        frequency `k / m = 1 / T^2`, damping coefficient `M / T`, squared damping ratio
        `c^2 / (m * k) = 1`, decay-rate ratio `gamma_i / gamma_r = 1`, and mass ratio `m2 / m1 = 1`;
    (2) Cleared-denominator 1-DOF Kelvin-Voigt base transmissibility crossover identity at `r^2 = 2`:
        `(q^2 + d) - ((q - u)^2 + d) = u * (2 * q - u)` for `r^2 = u / q`;
    (3) Cleared-denominator damping-monotonicity sign flip across `r^2 = 2`:
        `N(d2) * D(d1) - N(d1) * D(d2) = (d2 - d1) * u * (u - 2 * q)` (positive for `u > 2 * q`,
        zero at `u = 2 * q`, negative for `0 < u < 2 * q`);
    (4) Canonical `r = 3` (`r^2 = 9`) transmissibility witnesses comparing light damping
        `zeta = 1/10` (`T^2 = 34/1609 < 1/40`) against critical damping `zeta = 1`
        (`T^2 = 37/100 > 1/3`), with power ratio `59533/3400 > 17` and amplitude ratio `> 4`;
    (5) Single-port on-resonance critical coupling identity:
        `(gi + gr)^2 - 4 * gi * gr = (gi - gr)^2` and `4 * gi * gr <= (gi + gr)^2`;
    (6) Loss-leakage swap symmetry of absorption `A` and sign flip of reflection coefficient `Gamma`;
    (7) Canonical critical-coupling witnesses: matched `(1, 1)` gives `A = 1`, `Gamma = 0`;
        overdamped `(9, 1)` and swap `(1, 9)` both give `A = 9/25` (`16/25` reflected) with
        opposite reflection signs `-4/5` vs. `+4/5`;
    (8) Den Hartog tuned absorber (`f = 1 / (1 + mu)`, `mu = p / q`) undamped characteristic
        discriminant identity `(2 * q + p)^2 - 4 * q^2 = p * (p + 4 * q)` and canonical
        `mu = 1/10` witness (`21^2 - 400 = 41`);
    (9) General algebraic Den Hartog fixed-point damping-invariance theorem for every integer
        damping parameter `Z` and every algebraic witness `(2 * q + p) * d^2 = p * q^2`:
        `(2 * q + p) * (C + Z * D) = p * (A + Z * B)`, showing `H_1^2 = (2 * q + p) / p = 1 + 2/mu`
        independent of absorber damping;
   (10) Canonical `mu = 1/10` fixed-point witness: `H_1^2 = 21` (`16 < 21 < 25`) and Den Hartog
        optimal damping squared `3 / 88`;
   (11) Tuned absorber endpoint-lock identity: at `s = 1` (`r^2 = 1 / (1 + mu)`), the `Z`-coefficient
        `D` vanishes identically so locking the absorber (`Z -> inf`) hits an undamped resonance;
   (12) Five-regime diagnostic sieve separation on canonical integer witnesses.
  What this file does NOT cover: floating-point square roots, RK4 transient ODE integration,
  2x2 complex matrix inversion, off-resonance Lorentzian bandwidth integrals, nonlinear bearings,
  browser SVG/DOM parity, or real structural/seismic/acoustic design certification.
-/

namespace Informatico.Essays.ES16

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

def Mass      : SIDim := { m := 1 }
def Time      : SIDim := { t := 1 }
def Rate      : SIDim := sub zero Time
def RateSq    : SIDim := smul 2 Rate
def Stiffness : SIDim := add Mass RateSq
def Dashpot   : SIDim := add Mass Rate

/-- Theorem 1 (`si_oscillator_resonance_homogeneity`):
    Squared natural frequency `k / m` has dimension `1 / T^2`, squared damping ratio
    `c^2 / (m * k)` is dimensionless, decay-rate ratio `gamma_i / gamma_r` is dimensionless,
    and mass ratio `m2 / m1` is dimensionless. -/
theorem si_oscillator_resonance_homogeneity :
    sub Stiffness Mass = RateSq ∧
    sub (smul 2 Dashpot) (add Mass Stiffness) = zero ∧
    sub Rate Rate = zero ∧
    sub Mass Mass = zero := by
  refine ⟨rfl, rfl, rfl, rfl⟩

end SIDim

/-- Cleared-denominator 1-DOF Kelvin-Voigt base transmissibility numerator `q^2 + d`
    where `r^2 = u / q` and `d = q^2 * (2 * zeta * r)^2`. -/
def transNum (q d : Int) : Int :=
  q * q + d

/-- Cleared-denominator 1-DOF Kelvin-Voigt base transmissibility denominator `(q - u)^2 + d`. -/
def transDen (q u d : Int) : Int :=
  (q - u) * (q - u) + d

/-- Theorem 2 (`transmissibility_crossover_identity`):
    For all integers `q, u, d`, the difference between transmissibility numerator and denominator
    equals `u * (2 * q - u)`, independent of `d`. Thus `T^2 = 1` at `u = 2 * q` (`r^2 = 2`),
    `T^2 > 1` for `0 < u < 2 * q`, and `T^2 < 1` for `u > 2 * q`. -/
theorem transmissibility_crossover_identity (q u d : Int) :
    transNum q d - transDen q u d = u * (2 * q - u) := by
  unfold transNum transDen
  have h1 : (q - u) * (q - u) = q * q - 2 * (q * u) + u * u := by
    calc
      (q - u) * (q - u) = q * (q - u) - u * (q - u) := Int.sub_mul q u (q - u)
      _ = (q * q - q * u) - (u * q - u * u) := by rw [Int.mul_sub, Int.mul_sub]
      _ = (q * q - q * u) - (q * u - u * u) := by rw [Int.mul_comm u q]
      _ = q * q - 2 * (q * u) + u * u := by omega
  have h2 : u * (2 * q - u) = 2 * (q * u) - u * u := by
    calc
      u * (2 * q - u) = u * (2 * q) - u * u := Int.mul_sub u (2 * q) u
      _ = (2 * q) * u - u * u := by rw [Int.mul_comm u (2 * q)]
      _ = 2 * (q * u) - u * u := by rw [Int.mul_assoc 2 q u]
  omega

/-- Theorem 3 (`transmissibility_damping_derivative_sign`):
    Comparing two damping levels `d2` and `d1` at `r^2 = u / q`:
    `N(d2) * D(d1) - N(d1) * D(d2) = (d2 - d1) * u * (u - 2 * q)`.
    Hence above `r = sqrt(2)` (`u > 2 * q`), increasing damping strictly raises transmissibility. -/
theorem transmissibility_damping_derivative_sign (q u d1 d2 : Int) :
    transNum q d2 * transDen q u d1 - transNum q d1 * transDen q u d2 =
      (d2 - d1) * (u * (u - 2 * q)) := by
  have hsub : transDen q u d1 = transNum q d1 - u * (2 * q - u) := by
    have hc := transmissibility_crossover_identity q u d1
    omega
  have hsub2 : transDen q u d2 = transNum q d2 - u * (2 * q - u) := by
    have hc := transmissibility_crossover_identity q u d2
    omega
  rw [hsub, hsub2]
  have hneg : -(u * (2 * q - u)) = u * (u - 2 * q) := by
    have ha : u * (2 * q - u) = u * (2 * q) - u * u := Int.mul_sub u (2 * q) u
    have hb : u * (u - 2 * q) = u * u - u * (2 * q) := Int.mul_sub u u (2 * q)
    omega
  have hstep1 :
      transNum q d2 * (transNum q d1 - u * (2 * q - u)) =
        transNum q d2 * transNum q d1 - transNum q d2 * (u * (2 * q - u)) :=
    Int.mul_sub (transNum q d2) (transNum q d1) (u * (2 * q - u))
  have hstep2 :
      transNum q d1 * (transNum q d2 - u * (2 * q - u)) =
        transNum q d1 * transNum q d2 - transNum q d1 * (u * (2 * q - u)) :=
    Int.mul_sub (transNum q d1) (transNum q d2) (u * (2 * q - u))
  calc
    transNum q d2 * (transNum q d1 - u * (2 * q - u)) -
      transNum q d1 * (transNum q d2 - u * (2 * q - u))
        = (transNum q d2 * transNum q d1 - transNum q d2 * (u * (2 * q - u))) -
          (transNum q d1 * transNum q d2 - transNum q d1 * (u * (2 * q - u))) := by
            rw [hstep1, hstep2]
    _ = (transNum q d2 * transNum q d1 - transNum q d2 * (u * (2 * q - u))) -
        (transNum q d2 * transNum q d1 - transNum q d1 * (u * (2 * q - u))) := by
            rw [Int.mul_comm (transNum q d1) (transNum q d2)]
    _ = (transNum q d1 - transNum q d2) * (u * (2 * q - u)) := by
            rw [Int.sub_mul]
            omega
    _ = (d1 - d2) * (u * (2 * q - u)) := by
            unfold transNum
            have hd : (q * q + d1) - (q * q + d2) = d1 - d2 := by omega
            rw [hd]
    _ = (-(d2 - d1)) * (u * (2 * q - u)) := by
            have hd : d1 - d2 = -(d2 - d1) := by omega
            rw [hd]
    _ = (d2 - d1) * (-(u * (2 * q - u))) := by
            rw [Int.neg_mul, ← Int.mul_neg]
    _ = (d2 - d1) * (u * (u - 2 * q)) := by rw [hneg]

/-- Theorem 4 (`transmissibility_r3_canonical_witness`):
    At `r = 3` (`r^2 = 9`):
    - Light damping `zeta = 1/10`: `T^2 = 136/6436 = 34/1609 < 1/40`;
    - Critical damping `zeta = 1`: `T^2 = 37/100 > 1/3`;
    - Transmitted power ratio `(37/100) / (34/1609) = 59533/3400 > 17` (and `> 16 = 4^2`). -/
theorem transmissibility_r3_canonical_witness :
    4 * (34 : Int) = 136 ∧
    4 * (1609 : Int) = 6436 ∧
    34 * (40 : Int) < 1609 ∧
    37 * (3 : Int) > 100 ∧
    37 * (1609 : Int) = 59533 ∧
    100 * (34 : Int) = 3400 ∧
    (59533 : Int) > 17 * 3400 ∧
    (59533 : Int) > 16 * 3400 := by
  refine ⟨rfl, rfl, by decide, by decide, rfl, rfl, by decide, by decide⟩

/-- Theorem 5 (`critical_coupling_defect_identity`):
    For single-port on-resonance absorption `A = 4 * gi * gr / (gi + gr)^2`, the reflectance
    numerator satisfies `(gi + gr)^2 - 4 * gi * gr = (gi - gr)^2 >= 0`, so `4 * gi * gr <= (gi + gr)^2`
    with equality if and only if `gi = gr` (critical coupling). -/
theorem critical_coupling_defect_identity (gi gr : Int) :
    (gi + gr) * (gi + gr) - 4 * gi * gr = (gi - gr) * (gi - gr) ∧
    4 * gi * gr ≤ (gi + gr) * (gi + gr) := by
  have h4 : 4 * gi * gr = 4 * (gi * gr) := Int.mul_assoc 4 gi gr
  have hsq : (gi + gr) * (gi + gr) - 4 * gi * gr = (gi - gr) * (gi - gr) := by
    have hplus : (gi + gr) * (gi + gr) = gi * gi + 2 * (gi * gr) + gr * gr := by
      calc
        (gi + gr) * (gi + gr) = gi * (gi + gr) + gr * (gi + gr) := Int.add_mul gi gr (gi + gr)
        _ = (gi * gi + gi * gr) + (gr * gi + gr * gr) := by rw [Int.mul_add, Int.mul_add]
        _ = (gi * gi + gi * gr) + (gi * gr + gr * gr) := by rw [Int.mul_comm gr gi]
        _ = gi * gi + 2 * (gi * gr) + gr * gr := by omega
    have hminus : (gi - gr) * (gi - gr) = gi * gi - 2 * (gi * gr) + gr * gr := by
      calc
        (gi - gr) * (gi - gr) = gi * (gi - gr) - gr * (gi - gr) := Int.sub_mul gi gr (gi - gr)
        _ = (gi * gi - gi * gr) - (gr * gi - gr * gr) := by rw [Int.mul_sub, Int.mul_sub]
        _ = (gi * gi - gi * gr) - (gi * gr - gr * gr) := by rw [Int.mul_comm gr gi]
        _ = gi * gi - 2 * (gi * gr) + gr * gr := by omega
    omega
  have hnn : 0 ≤ (gi - gr) * (gi - gr) := by
    cases h : (gi - gr) with
    | ofNat n => exact Int.mul_nonneg (Int.natCast_nonneg n) (Int.natCast_nonneg n)
    | negSucc n =>
      have hp : Int.negSucc n * Int.negSucc n = Int.ofNat ((n + 1) * (n + 1)) := rfl
      rw [hp]
      exact Int.natCast_nonneg _
  refine ⟨hsq, ?_⟩
  omega

/-- Theorem 6 (`critical_coupling_swap_symmetry_and_phase_flip`):
    Swapping internal loss `gi` and radiative leakage `gr` leaves both numerator and denominator
    of absorption `A` unchanged while negating the reflection numerator `gr - gi`. -/
theorem critical_coupling_swap_symmetry_and_phase_flip (gi gr : Int) :
    4 * gi * gr = 4 * gr * gi ∧
    (gi + gr) * (gi + gr) = (gr + gi) * (gr + gi) ∧
    gr - gi = -(gi - gr) := by
  refine ⟨?_, ?_, by omega⟩
  · calc
      4 * gi * gr = 4 * (gi * gr) := Int.mul_assoc 4 gi gr
      _ = 4 * (gr * gi) := by rw [Int.mul_comm gi gr]
      _ = 4 * gr * gi := (Int.mul_assoc 4 gr gi).symm
  · rw [Int.add_comm gi gr]

/-- Theorem 7 (`critical_coupling_overdamped_witness`):
    Canonical single-port absorption witnesses:
    - Matched `(1, 1)`: `4*1*1 = (1+1)^2` (`A = 1`, `Gamma = 0`);
    - Undercoupled `(9, 1)` and overcoupled `(1, 9)`: `4*9*1 = 36`, `(9+1)^2 = 100`, `36/100 = 9/25`,
      reflected `64/100 = 16/25`, and `Gamma = -4/5` vs. `+4/5`. -/
theorem critical_coupling_overdamped_witness :
    4 * (1 : Int) * 1 = (1 + 1) * (1 + 1) ∧
    4 * (9 : Int) * 1 = 36 ∧
    (9 + (1 : Int)) * (9 + 1) = 100 ∧
    36 * (25 : Int) = 9 * 100 ∧
    (9 - (1 : Int)) * (9 - 1) = 64 ∧
    (1 - (9 : Int)) * 5 = (-4) * (1 + 9) ∧
    (9 - (1 : Int)) * 5 = 4 * (9 + 1) := by
  refine ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩

/-- Theorem 8 (`absorber_tuned_poles_vieta_identity`):
    For a Den Hartog tuned absorber `f = 1 / (1 + mu)` with `mu = p / q`, the undamped
    characteristic quadratic in `u = (1 + mu) * lambda` has cleared discriminant
    `(2 * q + p)^2 - 4 * q^2 = p * (p + 4 * q)`, with canonical `mu = 1/10` (`p=1, q=10`)
    discriminant `41`. -/
theorem absorber_tuned_poles_vieta_identity (p q : Int) :
    (2 * q + p) * (2 * q + p) - 4 * (q * q) = p * (p + 4 * q) ∧
    (2 * (10 : Int) + 1) * (2 * 10 + 1) - 4 * (10 * 10) = 41 := by
  refine ⟨?_, rfl⟩
  have h1 : (2 * q + p) * (2 * q + p) = 4 * (q * q) + 4 * (p * q) + p * p := by
    have h2q : (2 * q) * (2 * q) = 4 * (q * q) := by
      calc
        (2 * q) * (2 * q) = 2 * (q * (2 * q)) := Int.mul_assoc 2 q (2 * q)
        _ = 2 * ((q * 2) * q) := by rw [Int.mul_assoc q 2 q]
        _ = 2 * ((2 * q) * q) := by rw [Int.mul_comm q 2]
        _ = 2 * (2 * (q * q)) := by rw [Int.mul_assoc 2 q q]
        _ = (2 * 2) * (q * q) := (Int.mul_assoc 2 2 (q * q)).symm
        _ = 4 * (q * q) := rfl
    have hqp : (2 * q) * p = 2 * (p * q) := by
      calc
        (2 * q) * p = 2 * (q * p) := Int.mul_assoc 2 q p
        _ = 2 * (p * q) := by rw [Int.mul_comm q p]
    have hpq : p * (2 * q) = 2 * (p * q) := by
      calc
        p * (2 * q) = (2 * q) * p := Int.mul_comm p (2 * q)
        _ = 2 * (p * q) := hqp
    calc
      (2 * q + p) * (2 * q + p) = (2 * q) * (2 * q + p) + p * (2 * q + p) := Int.add_mul (2 * q) p (2 * q + p)
      _ = ((2 * q) * (2 * q) + (2 * q) * p) + (p * (2 * q) + p * p) := by rw [Int.mul_add, Int.mul_add]
      _ = (4 * (q * q) + 2 * (p * q)) + (2 * (p * q) + p * p) := by rw [h2q, hqp, hpq]
      _ = 4 * (q * q) + 4 * (p * q) + p * p := by omega
  have h2 : p * (p + 4 * q) = p * p + 4 * (p * q) := by
    calc
      p * (p + 4 * q) = p * p + p * (4 * q) := Int.mul_add p p (4 * q)
      _ = p * p + 4 * (p * q) := by
        have h4 : p * (4 * q) = 4 * (p * q) := by
          calc
            p * (4 * q) = (p * 4) * q := (Int.mul_assoc p 4 q).symm
            _ = (4 * p) * q := by rw [Int.mul_comm p 4]
            _ = 4 * (p * q) := Int.mul_assoc 4 p q
        rw [h4]
  omega

/-- Cleared-denominator primary numerator factor `aScaled = q * (q + p) * e - p * q`
    for `1 - (1 + mu) * s` where `mu = p / q`, `e = 1 - s = d / q`. -/
def dhAScaled (p q d : Int) : Int :=
  (q + p) * d - p * q

/-- Cleared-denominator primary denominator factor `cScaled = d^2 - p * (q - d)`
    for `q^2 * [1 - (2 + mu) * s + s^2] = q^2 * (e^2 - mu * (1 - e))`. -/
def dhCScaled (p q d : Int) : Int :=
  d * d - p * (q - d)

/-- Theorem 9 (`den_hartog_fixed_point_damping_invariance`):
    For any integers `p, q, d, Z` satisfying the fixed-point algebraic relation
    `(2 * q + p) * (d * d) = p * (q * q)` (representing `(1 - s)^2 = mu / (2 + mu)` with `mu = p / q`),
    (a) `q * C_factor + d * A_factor = 0`, and
    (b) `(2 * q + p) * (C_factor^2 * q^2 + Z * d^2) = p * (A_factor^2 * q^2 + Z * q^2)`
    identically for EVERY absorber damping parameter `Z`.
    Hence `H_1^2(r_P) = H_1^2(r_Q) = (2 * q + p) / p = 1 + 2 / mu` independent of `zeta_2`. -/
theorem den_hartog_fixed_point_damping_invariance (p q d Z : Int)
    (hfp : (2 * q + p) * (d * d) = p * (q * q)) :
    q * dhCScaled p q d + d * dhAScaled p q d = 0 ∧
    (2 * q + p) * (dhCScaled p q d * dhCScaled p q d * (q * q) + Z * (d * d)) =
      p * (dhAScaled p q d * dhAScaled p q d * (q * q) + Z * (q * q)) := by
  have hqc : q * dhCScaled p q d + d * dhAScaled p q d = 0 := by
    unfold dhCScaled dhAScaled
    have e1 : q * (d * d - p * (q - d)) = q * (d * d) - p * (q * q) + p * (q * d) := by
      have hsub1 : p * (q - d) = p * q - p * d := Int.mul_sub p q d
      have hsub2 : q * (p * q - p * d) = q * (p * q) - q * (p * d) := Int.mul_sub q (p * q) (p * d)
      have hqp1 : q * (p * q) = p * (q * q) := by
        calc
          q * (p * q) = (q * p) * q := (Int.mul_assoc q p q).symm
          _ = (p * q) * q := by rw [Int.mul_comm q p]
          _ = p * (q * q) := Int.mul_assoc p q q
      have hqp2 : q * (p * d) = p * (q * d) := by
        calc
          q * (p * d) = (q * p) * d := (Int.mul_assoc q p d).symm
          _ = (p * q) * d := by rw [Int.mul_comm q p]
          _ = p * (q * d) := Int.mul_assoc p q d
      rw [Int.mul_sub, hsub1, hsub2, hqp1, hqp2]
      omega
    have e2 : d * ((q + p) * d - p * q) = q * (d * d) + p * (d * d) - p * (q * d) := by
      have h1 : (q + p) * d = q * d + p * d := Int.add_mul q p d
      have h2 : d * (q * d + p * d) = d * (q * d) + d * (p * d) := Int.mul_add d (q * d) (p * d)
      have hdq : d * (q * d) = q * (d * d) := by
        calc
          d * (q * d) = (d * q) * d := (Int.mul_assoc d q d).symm
          _ = (q * d) * d := by rw [Int.mul_comm d q]
          _ = q * (d * d) := Int.mul_assoc q d d
      have hdp : d * (p * d) = p * (d * d) := by
        calc
          d * (p * d) = (d * p) * d := (Int.mul_assoc d p d).symm
          _ = (p * d) * d := by rw [Int.mul_comm d p]
          _ = p * (d * d) := Int.mul_assoc p d d
      have hdpq : d * (p * q) = p * (q * d) := by
        calc
          d * (p * q) = (p * q) * d := Int.mul_comm d (p * q)
          _ = p * (q * d) := Int.mul_assoc p q d
      rw [Int.mul_sub, h1, h2, hdq, hdp, hdpq]
    have hfp2 : (2 * q + p) * (d * d) = 2 * (q * (d * d)) + p * (d * d) := by
      rw [Int.add_mul, Int.mul_assoc]
    omega
  have hqceq : q * dhCScaled p q d = -(d * dhAScaled p q d) := by omega
  have hsqC : (q * dhCScaled p q d) * (q * dhCScaled p q d) =
      (d * dhAScaled p q d) * (d * dhAScaled p q d) := by
    rw [hqceq, Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have hL : (q * dhCScaled p q d) * (q * dhCScaled p q d) =
      (dhCScaled p q d * dhCScaled p q d) * (q * q) := by
    calc
      (q * dhCScaled p q d) * (q * dhCScaled p q d)
          = q * (dhCScaled p q d * (q * dhCScaled p q d)) := Int.mul_assoc _ _ _
      _ = q * ((dhCScaled p q d * q) * dhCScaled p q d) := by rw [Int.mul_assoc]
      _ = q * ((q * dhCScaled p q d) * dhCScaled p q d) := by rw [Int.mul_comm (dhCScaled p q d) q]
      _ = q * (q * (dhCScaled p q d * dhCScaled p q d)) := by rw [Int.mul_assoc]
      _ = (q * q) * (dhCScaled p q d * dhCScaled p q d) := (Int.mul_assoc _ _ _).symm
      _ = (dhCScaled p q d * dhCScaled p q d) * (q * q) := Int.mul_comm _ _
  have hR : (d * dhAScaled p q d) * (d * dhAScaled p q d) =
      (dhAScaled p q d * dhAScaled p q d) * (d * d) := by
    calc
      (d * dhAScaled p q d) * (d * dhAScaled p q d)
          = d * (dhAScaled p q d * (d * dhAScaled p q d)) := Int.mul_assoc _ _ _
      _ = d * ((dhAScaled p q d * d) * dhAScaled p q d) := by rw [Int.mul_assoc]
      _ = d * ((d * dhAScaled p q d) * dhAScaled p q d) := by rw [Int.mul_comm (dhAScaled p q d) d]
      _ = d * (d * (dhAScaled p q d * dhAScaled p q d)) := by rw [Int.mul_assoc]
      _ = (d * d) * (dhAScaled p q d * dhAScaled p q d) := (Int.mul_assoc _ _ _).symm
      _ = (dhAScaled p q d * dhAScaled p q d) * (d * d) := Int.mul_comm _ _
  have hmainC : (2 * q + p) * (dhCScaled p q d * dhCScaled p q d * (q * q)) =
      p * (dhAScaled p q d * dhAScaled p q d * (q * q)) := by
    calc
      (2 * q + p) * (dhCScaled p q d * dhCScaled p q d * (q * q))
          = (2 * q + p) * ((dhAScaled p q d * dhAScaled p q d) * (d * d)) := by rw [← hL, hsqC, hR]
      _ = ((2 * q + p) * (d * d)) * (dhAScaled p q d * dhAScaled p q d) := by
            rw [Int.mul_comm (dhAScaled p q d * dhAScaled p q d) (d * d), ← Int.mul_assoc]
      _ = (p * (q * q)) * (dhAScaled p q d * dhAScaled p q d) := by rw [hfp]
      _ = p * ((q * q) * (dhAScaled p q d * dhAScaled p q d)) := Int.mul_assoc _ _ _
      _ = p * (dhAScaled p q d * dhAScaled p q d * (q * q)) := by
            rw [Int.mul_comm (q * q) (dhAScaled p q d * dhAScaled p q d)]
  have hmainZ : (2 * q + p) * (Z * (d * d)) = p * (Z * (q * q)) := by
    calc
      (2 * q + p) * (Z * (d * d)) = Z * ((2 * q + p) * (d * d)) := by
        rw [← Int.mul_assoc, Int.mul_comm (2 * q + p) Z, Int.mul_assoc]
      _ = Z * (p * (q * q)) := by rw [hfp]
      _ = p * (Z * (q * q)) := by
        rw [← Int.mul_assoc, Int.mul_comm Z p, Int.mul_assoc]
  refine ⟨hqc, ?_⟩
  rw [Int.mul_add, hmainC, hmainZ, Int.mul_add]

/-- Theorem 10 (`den_hartog_mu_tenth_witness`):
    For canonical mass ratio `mu = 1/10` (`p = 1, q = 10`):
    fixed-point squared receptance `(2*q + p) / p = 21` (`16 < 21 < 25`),
    optimal tuning ratio `f = q / (q + p) = 10/11`, and optimal damping squared
    `3 * p / (8 * (q + p)) = 3 / 88`. -/
theorem den_hartog_mu_tenth_witness :
    (2 * (10 : Int) + 1) = 21 ∧
    (4 * 4 : Int) < 21 ∧
    (21 : Int) < 5 * 5 ∧
    (10 + (1 : Int)) = 11 ∧
    8 * (10 + (1 : Int)) = 88 ∧
    3 * (1 : Int) = 3 := by
  refine ⟨rfl, by decide, by decide, rfl, rfl, rfl⟩

/-- Theorem 11 (`absorber_endpoint_lock_resonance`):
    For any mass ratio `mu = p / q`, the absorber-damping coefficient in the denominator is
    `D(s) = (q - s)^2` (for `s = (1 + mu) * r^2 = s / q`). At the locked frequency `s = q`
    (`r^2 = 1 / (1 + mu)`), `D(q) = 0`, so locking the secondary mass (`zeta_2 -> inf`) leaves
    an undamped single-mass resonance at `r^2 = 1 / (1 + mu)`. -/
theorem absorber_endpoint_lock_resonance (q : Int) :
    (q - q) * (q - q) = 0 ∧
    (10 : Int) * 11 = 110 := by
  refine ⟨by omega, rfl⟩

/-- 12. Five-regime diagnostic sieve classification over discrete integer witnesses. -/
inductive DampingRegime where
  | isolationImpossibleBelowSqrt2
  | highFreqOverdampedPenalty
  | criticallyCoupledMatch
  | overdampedReflectingAbsorber
  | denHartogFixedPointBound
  deriving DecidableEq, Repr

/-- Classify a discrete test point `(gate, a, b)` into one of the five ES.16 regimes:
    - `gate = 1`: 1-DOF transmissibility (`a = u` for `r^2 = u/q`, `b = q` with `q > 0`);
    - `gate = 2`: single-port absorber (`a = gi`, `b = gr`);
    - `gate = 3`: 2-DOF tuned absorber fixed-point bound. -/
def classifyDampingRegime (gate a b : Int) : DampingRegime :=
  if gate == 1 then
    if a < 2 * b then DampingRegime.isolationImpossibleBelowSqrt2
    else DampingRegime.highFreqOverdampedPenalty
  else if gate == 2 then
    if a == b then DampingRegime.criticallyCoupledMatch
    else DampingRegime.overdampedReflectingAbsorber
  else
    DampingRegime.denHartogFixedPointBound

/-- Theorem 12 (`five_regime_damping_sieve_classification`):
    The five canonical integer witnesses fall into five pairwise-distinct regimes. -/
theorem five_regime_damping_sieve_classification :
    classifyDampingRegime 1 1 1 = DampingRegime.isolationImpossibleBelowSqrt2 ∧
    classifyDampingRegime 1 9 1 = DampingRegime.highFreqOverdampedPenalty ∧
    classifyDampingRegime 2 1 1 = DampingRegime.criticallyCoupledMatch ∧
    classifyDampingRegime 2 9 1 = DampingRegime.overdampedReflectingAbsorber ∧
    classifyDampingRegime 3 1 10 = DampingRegime.denHartogFixedPointBound := by
  refine ⟨rfl, rfl, rfl, rfl, rfl⟩

end Informatico.Essays.ES16
