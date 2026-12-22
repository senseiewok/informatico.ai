/-
Copyright (c) 2026 Informatico.ai Cross-Scale Essays (ES.17).
License: MIT
Companion Formal Specification: Cross-Scale Essay ES.17 (`impedance-quarter-wave-bragg-sieve`)
Core Lean 4 (zero external imports; compiles in pure Lean 4 Prelude).

Epistemic Boundary & Scope (`does_not_cover` — Mandatory, Read Alongside Essay ES.17):
  ImpedanceBraggSieve.lean checks ONLY discrete integer and natural-number algebraic identities,
  cleared-denominator rational bounds, and regime classifications (`DERIVED, NOT MEASURED`)
  for idealized 1D lossless normal-incidence linear wave propagation:
    (1) SI base-dimension exponent homogeneity for effort pressure `M / (L * T^2)`, flow velocity
        `L / T`, characteristic acoustic impedance `Z = P / v = M / (L^2 * T)`, dimensionless
        impedance ratios `Z2 / Z1 = 1` and `Zm^2 / (Z1 * Z2) = 1`, and dimensionless phase
        thickness `delta = k * d = 1`;
    (2) Single-interface energy conservation `(Z2 - Z1)^2 + 4 * Z1 * Z2 = (Z1 + Z2)^2`;
    (3) Single-interface directional reciprocity (`R(Z1, Z2) = R(Z2, Z1)`, `T(Z1, Z2) = T(Z2, Z1)`)
        with amplitude reflection sign flip `Gamma(Z2, Z1) = -Gamma(Z1, Z2)`;
    (4) Single-interface scale invariance `T(lam * Z1, lam * Z2) = T(Z1, Z2)` and
        `R(lam * Z1, lam * Z2) = R(Z1, Z2)` in cleared-denominator form;
    (5) Canonical single-interface benchmarks: `(1, 9)` gives `R_0 = 16/25`, `T_0 = 9/25`;
        `(1, 100)` gives `R = 9801/10201 > 96/100` and `T = 400/10201 < 4/100`;
    (6) Lossless intermediate slab energy conservation for EVERY rational phase weight
        `c2 / D` with `c2 + s2 = D` (`D > 0`), avoiding the integer `c2 + s2 = 1` collapse;
    (7) Quarter-wave (`c2 = 0`) zero-reflection equivalence `(Zm^2 - Z1 * Z2)^2 = 0 <-> Zm^2 = Z1 * Z2`;
    (8) Quarter-wave vs. bare-interface polynomial comparison identity
        `Zm^2 * (Z1 + Z2)^2 - (Zm^2 + Z1 * Z2)^2 = (Zm^2 - Z1^2) * (Z2^2 - Zm^2)` and strict
        improvement equivalence for `0 < Z1 < Z2` and `Zm > 0`: improvement holds iff `Z1 < Zm < Z2`;
    (9) Canonical `(1, 9)` quarter-wave witnesses: geometric mean `Zm = 3` (`R = 0, T = 1`),
        arithmetic mean `Zm = 5` (`R = 64/289, T = 225/289`), over-stiff `Zm = 10`
        (`R = 8281/11881 > 16/25`), and scaled under-soft `(Z1 = 2, Z2 = 18, Zm = 1)`
        (`R = 1225/1369 > 16/25`);
   (10) Half-wave invisibility (`s2 = 0, c2 = D`): slab reflectance and transmittance reduce
        identically to the bare interface `(Z2 - Z1)^2 / (Z1 + Z2)^2` for every `Zm`;
   (11) Periodic equal-phase Bragg unit-cell stop-band edge identity:
        `4 * ZA * ZB * D - (ZA + ZB)^2 * s2 = (ZA + ZB)^2 * c2 - (ZA - ZB)^2 * D` for `c2 + s2 = D`,
        proving `tau(delta) < -1 <-> cos^2(delta) < ((ZA - ZB)/(ZA + ZB))^2 = R_single(ZA, ZB)`;
   (12) General `N`-bilayer Bragg-center energy conservation for all `N : Nat`:
        `(ZB^(2*N) - ZA^(2*N))^2 + 4 * (ZA * ZB)^(2*N) = (ZA^(2*N) + ZB^(2*N))^2`;
   (13) Canonical `(ZA = 1, ZB = 2)` Bragg-center witnesses for `N = 1, 2, 4, 6` and exact
        Stokes incoherent comparison for `Z0 = ZA = 1` (`2*N = 8` active interfaces, `R_single = 1/9`,
        `T_Stokes = 1/2`, ratio `T_Stokes / T_4 = 66049 / 2048 > 32`).
  What this file does NOT cover: oblique incidence, mode conversion (P-SV waves), material
  attenuation or dispersion, floating-point complex transfer-matrix products, 1D boundary-value
  Gaussian elimination, browser SVG/canvas parity, or optical, acoustic, ultrasonic, RF, seismic,
  or clinical device design certification.
-/

namespace Informatico.Essays.ES17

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

def Mass     : SIDim := { m := 1 }
def Length   : SIDim := { l := 1 }
def Time     : SIDim := { t := 1 }
def Velocity : SIDim := sub Length Time
def Pressure : SIDim := sub Mass (add Length (smul 2 Time))
def AcImped  : SIDim := sub Pressure Velocity
def WaveNum  : SIDim := sub zero Length

/-- Theorem 1 (`si_wave_impedance_homogeneity`):
    Acoustic impedance `Z = P / v` has SI exponents `M / (L^2 * T)`, ratios `Z2 / Z1` and
    `Zm^2 / (Z1 * Z2)` are dimensionless, and phase thickness `delta = k * d` is dimensionless. -/
theorem si_wave_impedance_homogeneity :
    AcImped = { m := 1, l := -2, t := -1 } ∧
    sub AcImped AcImped = zero ∧
    sub (smul 2 AcImped) (add AcImped AcImped) = zero ∧
    add WaveNum Length = zero := by
  refine ⟨rfl, rfl, rfl, rfl⟩

end SIDim

/-- Helper algebraic identity: `(b - a)^2 + 4 * a * b = (a + b)^2` over `Int`. -/
private theorem sq_diff_add_four_mul (a b : Int) :
    (b - a) * (b - a) + 4 * (a * b) = (a + b) * (a + b) := by
  have h1 : (b - a) * (b - a) = b * b - 2 * (a * b) + a * a := by
    calc
      (b - a) * (b - a) = b * (b - a) - a * (b - a) := Int.sub_mul b a (b - a)
      _ = (b * b - b * a) - (a * b - a * a) := by rw [Int.mul_sub, Int.mul_sub]
      _ = (b * b - a * b) - (a * b - a * a) := by rw [Int.mul_comm b a]
      _ = b * b - 2 * (a * b) + a * a := by omega
  have h2 : (a + b) * (a + b) = a * a + 2 * (a * b) + b * b := by
    calc
      (a + b) * (a + b) = a * (a + b) + b * (a + b) := Int.add_mul a b (a + b)
      _ = (a * a + a * b) + (b * a + b * b) := by rw [Int.mul_add, Int.mul_add]
      _ = (a * a + a * b) + (a * b + b * b) := by rw [Int.mul_comm b a]
      _ = a * a + 2 * (a * b) + b * b := by omega
  omega

/-- Theorem 2 (`single_interface_energy_conservation`):
    For any two integer impedances `z1, z2`, the cleared-denominator reflectance `(z2 - z1)^2`
    and transmittance `4 * z1 * z2` sum identically to `(z1 + z2)^2` (`R + T = 1`). -/
theorem single_interface_energy_conservation (z1 z2 : Int) :
    (z2 - z1) * (z2 - z1) + 4 * (z1 * z2) = (z1 + z2) * (z1 + z2) :=
  sq_diff_add_four_mul z1 z2

/-- Theorem 3 (`single_interface_reciprocity_and_phase_flip`):
    Swapping `z1` and `z2` preserves power reflectance and transmittance identically while
    inverting the sign of the amplitude reflection numerator `z2 - z1`. -/
theorem single_interface_reciprocity_and_phase_flip (z1 z2 : Int) :
    (z2 - z1) * (z2 - z1) = (z1 - z2) * (z1 - z2) ∧
    4 * (z1 * z2) = 4 * (z2 * z1) ∧
    (z1 - z2) = -(z2 - z1) := by
  refine ⟨?_, ?_, ?_⟩
  · have h : z1 - z2 = -(z2 - z1) := by omega
    rw [h, Int.neg_mul_neg]
  · rw [Int.mul_comm z1 z2]
  · omega

/-- Theorem 4 (`single_interface_scale_invariance`):
    Scaling both impedances by any factor `lam` preserves both reflectance and transmittance
    in cleared-denominator form. -/
theorem single_interface_scale_invariance (lam z1 z2 : Int) :
    4 * ((lam * z1) * (lam * z2)) * ((z1 + z2) * (z1 + z2)) =
      4 * (z1 * z2) * ((lam * z1 + lam * z2) * (lam * z1 + lam * z2)) ∧
    ((lam * z2 - lam * z1) * (lam * z2 - lam * z1)) * ((z1 + z2) * (z1 + z2)) =
      ((z2 - z1) * (z2 - z1)) * ((lam * z1 + lam * z2) * (lam * z1 + lam * z2)) := by
  have hsum : lam * z1 + lam * z2 = lam * (z1 + z2) := (Int.mul_add lam z1 z2).symm
  have hdiff : lam * z2 - lam * z1 = lam * (z2 - z1) := (Int.mul_sub lam z2 z1).symm
  have hsq : ∀ (a b : Int), (a * b) * (a * b) = (a * a) * (b * b) := fun a b => by
    calc
      (a * b) * (a * b) = a * (b * (a * b)) := Int.mul_assoc a b (a * b)
      _ = a * ((b * a) * b) := by rw [Int.mul_assoc b a b]
      _ = a * ((a * b) * b) := by rw [Int.mul_comm b a]
      _ = a * (a * (b * b)) := by rw [Int.mul_assoc a b b]
      _ = (a * a) * (b * b) := (Int.mul_assoc a a (b * b)).symm
  refine ⟨?_, ?_⟩
  · rw [hsum, hsq lam (z1 + z2)]
    have hprod : (lam * z1) * (lam * z2) = (lam * lam) * (z1 * z2) := by
      calc
        (lam * z1) * (lam * z2) = lam * (z1 * (lam * z2)) := Int.mul_assoc lam z1 (lam * z2)
        _ = lam * ((z1 * lam) * z2) := by rw [Int.mul_assoc z1 lam z2]
        _ = lam * ((lam * z1) * z2) := by rw [Int.mul_comm z1 lam]
        _ = lam * (lam * (z1 * z2)) := by rw [Int.mul_assoc lam z1 z2]
        _ = (lam * lam) * (z1 * z2) := (Int.mul_assoc lam lam (z1 * z2)).symm
    rw [hprod]
    calc
      4 * ((lam * lam) * (z1 * z2)) * ((z1 + z2) * (z1 + z2))
          = (4 * (lam * lam)) * (z1 * z2) * ((z1 + z2) * (z1 + z2)) := by rw [Int.mul_assoc 4 (lam * lam) (z1 * z2)]
      _ = (4 * (z1 * z2)) * (lam * lam) * ((z1 + z2) * (z1 + z2)) := by
            have hc : (4 * (lam * lam)) * (z1 * z2) = (4 * (z1 * z2)) * (lam * lam) := by
              rw [Int.mul_assoc, Int.mul_comm (lam * lam) (z1 * z2), ← Int.mul_assoc]
            rw [hc]
      _ = 4 * (z1 * z2) * ((lam * lam) * ((z1 + z2) * (z1 + z2))) := Int.mul_assoc (4 * (z1 * z2)) (lam * lam) ((z1 + z2) * (z1 + z2))
  · rw [hsum, hdiff, hsq lam (z2 - z1), hsq lam (z1 + z2)]
    calc
      (lam * lam) * ((z2 - z1) * (z2 - z1)) * ((z1 + z2) * (z1 + z2))
          = ((z2 - z1) * (z2 - z1)) * (lam * lam) * ((z1 + z2) * (z1 + z2)) := by
              rw [Int.mul_comm (lam * lam) ((z2 - z1) * (z2 - z1))]
      _ = ((z2 - z1) * (z2 - z1)) * ((lam * lam) * ((z1 + z2) * (z1 + z2))) :=
              Int.mul_assoc ((z2 - z1) * (z2 - z1)) (lam * lam) ((z1 + z2) * (z1 + z2))

/-- Theorem 5 (`single_interface_benchmarks`):
    Exact rational witnesses at `Z2 / Z1 = 9` (`R = 16/25`, `T = 9/25`) and
    `Z2 / Z1 = 100` (`R = 9801/10201 > 96/100`, `T = 400/10201 < 4/100`). -/
theorem single_interface_benchmarks :
    (9 - 1) * (9 - 1) * 25 = 16 * ((1 + 9) * (1 + 9)) ∧
    4 * (1 * 9) * 25 = 9 * ((1 + 9) * (1 + 9)) ∧
    (100 - 1) * (100 - 1) = 9801 ∧
    (1 + 100) * (1 + 100) = 10201 ∧
    9801 * 100 > 96 * 10201 ∧
    400 * 100 < 4 * 10201 := by
  decide

/-- Cleared-denominator lossless slab reflectance numerator with scaled phase weights
    `c2 + s2 = D` (`cos^2(delta) = c2 / D`, `sin^2(delta) = s2 / D`). -/
def slabReflNum (z1 zm z2 c2 s2 : Int) : Int :=
  (z2 - z1) * (z2 - z1) * (zm * zm) * c2 + (zm * zm - z1 * z2) * (zm * zm - z1 * z2) * s2

/-- Cleared-denominator lossless slab transmittance numerator `4 * z1 * z2 * zm^2 * D`. -/
def slabTransNum (z1 zm z2 d : Int) : Int :=
  4 * (z1 * z2) * (zm * zm) * d

/-- Cleared-denominator lossless slab denominator. -/
def slabDen (z1 zm z2 c2 s2 : Int) : Int :=
  (z1 + z2) * (z1 + z2) * (zm * zm) * c2 + (zm * zm + z1 * z2) * (zm * zm + z1 * z2) * s2

/-- Theorem 6 (`slab_energy_conservation_scaled`):
    For EVERY rational phase weight `cos^2(delta) = c2 / d`, `sin^2(delta) = s2 / d` with
    `c2 + s2 = d`, the slab reflectance and transmittance numerators sum identically to `slabDen`
    (`R_slab + T_slab = 1`). -/
theorem slab_energy_conservation_scaled (z1 zm z2 c2 s2 d : Int) (hcs : c2 + s2 = d) :
    slabReflNum z1 zm z2 c2 s2 + slabTransNum z1 zm z2 d = slabDen z1 zm z2 c2 s2 := by
  unfold slabReflNum slabTransNum slabDen
  have hA : (z2 - z1) * (z2 - z1) + 4 * (z1 * z2) = (z1 + z2) * (z1 + z2) :=
    sq_diff_add_four_mul z1 z2
  have hB : (zm * zm - z1 * z2) * (zm * zm - z1 * z2) + 4 * ((z1 * z2) * (zm * zm)) =
      (z1 * z2 + zm * zm) * (z1 * z2 + zm * zm) := by
    have h := sq_diff_add_four_mul (z1 * z2) (zm * zm)
    exact h
  have hB' : (zm * zm - z1 * z2) * (zm * zm - z1 * z2) + 4 * (z1 * z2) * (zm * zm) =
      (zm * zm + z1 * z2) * (zm * zm + z1 * z2) := by
    have hc1 : 4 * ((z1 * z2) * (zm * zm)) = 4 * (z1 * z2) * (zm * zm) :=
      (Int.mul_assoc 4 (z1 * z2) (zm * zm)).symm
    have hc2 : z1 * z2 + zm * zm = zm * zm + z1 * z2 := Int.add_comm (z1 * z2) (zm * zm)
    rw [← hc1, ← hc2]
    exact hB
  rw [← hcs]
  have hsplit : 4 * (z1 * z2) * (zm * zm) * (c2 + s2) =
      4 * (z1 * z2) * (zm * zm) * c2 + 4 * (z1 * z2) * (zm * zm) * s2 :=
    Int.mul_add (4 * (z1 * z2) * (zm * zm)) c2 s2
  have hc_term : (z2 - z1) * (z2 - z1) * (zm * zm) * c2 + 4 * (z1 * z2) * (zm * zm) * c2 =
      (z1 + z2) * (z1 + z2) * (zm * zm) * c2 := by
    calc
      (z2 - z1) * (z2 - z1) * (zm * zm) * c2 + 4 * (z1 * z2) * (zm * zm) * c2
          = ((z2 - z1) * (z2 - z1) * (zm * zm) + 4 * (z1 * z2) * (zm * zm)) * c2 :=
              (Int.add_mul _ _ c2).symm
      _ = (((z2 - z1) * (z2 - z1) + 4 * (z1 * z2)) * (zm * zm)) * c2 := by
              rw [← Int.add_mul]
      _ = (z1 + z2) * (z1 + z2) * (zm * zm) * c2 := by rw [hA]
  have hs_term : (zm * zm - z1 * z2) * (zm * zm - z1 * z2) * s2 + 4 * (z1 * z2) * (zm * zm) * s2 =
      (zm * zm + z1 * z2) * (zm * zm + z1 * z2) * s2 := by
    calc
      (zm * zm - z1 * z2) * (zm * zm - z1 * z2) * s2 + 4 * (z1 * z2) * (zm * zm) * s2
          = ((zm * zm - z1 * z2) * (zm * zm - z1 * z2) + 4 * (z1 * z2) * (zm * zm)) * s2 :=
              (Int.add_mul _ _ s2).symm
      _ = (zm * zm + z1 * z2) * (zm * zm + z1 * z2) * s2 := by rw [hB']
  omega

/-- Theorem 7 (`quarter_wave_zero_reflection_iff`):
    At quarter-wave phase (`c2 = 0`), the reflectance numerator `(zm^2 - z1 * z2)^2` vanishes
    if and only if `zm^2 = z1 * z2` (exact geometric-mean matching). -/
theorem quarter_wave_zero_reflection_iff (z1 zm z2 : Int) :
    (zm * zm - z1 * z2) * (zm * zm - z1 * z2) = 0 ↔ zm * zm = z1 * z2 := by
  constructor
  · intro h
    have h0 : zm * zm - z1 * z2 = 0 := by
      cases Int.mul_eq_zero.mp h with
      | inl hl => exact hl
      | inr hr => exact hr
    omega
  · intro h
    rw [h]
    simp

/-- Helper polynomial identity for quarter-wave vs. bare-interface comparison. -/
theorem quarter_wave_improvement_identity (z1 zm z2 : Int) :
    (zm * zm) * ((z1 + z2) * (z1 + z2)) - (zm * zm + z1 * z2) * (zm * zm + z1 * z2) =
      (zm * zm - z1 * z1) * (z2 * z2 - zm * zm) := by
  have h1 : (z1 + z2) * (z1 + z2) = z1 * z1 + 2 * (z1 * z2) + z2 * z2 := by
    calc
      (z1 + z2) * (z1 + z2) = z1 * (z1 + z2) + z2 * (z1 + z2) := Int.add_mul z1 z2 (z1 + z2)
      _ = (z1 * z1 + z1 * z2) + (z2 * z1 + z2 * z2) := by rw [Int.mul_add, Int.mul_add]
      _ = (z1 * z1 + z1 * z2) + (z1 * z2 + z2 * z2) := by rw [Int.mul_comm z2 z1]
      _ = z1 * z1 + 2 * (z1 * z2) + z2 * z2 := by omega
  have h2 : (zm * zm + z1 * z2) * (zm * zm + z1 * z2) =
      (zm * zm) * (zm * zm) + 2 * ((zm * zm) * (z1 * z2)) + (z1 * z2) * (z1 * z2) := by
    calc
      (zm * zm + z1 * z2) * (zm * zm + z1 * z2)
          = (zm * zm) * (zm * zm + z1 * z2) + (z1 * z2) * (zm * zm + z1 * z2) :=
              Int.add_mul (zm * zm) (z1 * z2) _
      _ = ((zm * zm) * (zm * zm) + (zm * zm) * (z1 * z2)) +
          ((z1 * z2) * (zm * zm) + (z1 * z2) * (z1 * z2)) := by rw [Int.mul_add, Int.mul_add]
      _ = ((zm * zm) * (zm * zm) + (zm * zm) * (z1 * z2)) +
          ((zm * zm) * (z1 * z2) + (z1 * z2) * (z1 * z2)) := by rw [Int.mul_comm (z1 * z2) (zm * zm)]
      _ = (zm * zm) * (zm * zm) + 2 * ((zm * zm) * (z1 * z2)) + (z1 * z2) * (z1 * z2) := by omega
  have h3 : (z1 * z2) * (z1 * z2) = (z1 * z1) * (z2 * z2) := by
    calc
      (z1 * z2) * (z1 * z2) = z1 * (z2 * (z1 * z2)) := Int.mul_assoc z1 z2 (z1 * z2)
      _ = z1 * ((z2 * z1) * z2) := by rw [Int.mul_assoc z2 z1 z2]
      _ = z1 * ((z1 * z2) * z2) := by rw [Int.mul_comm z2 z1]
      _ = z1 * (z1 * (z2 * z2)) := by rw [Int.mul_assoc z1 z2 z2]
      _ = (z1 * z1) * (z2 * z2) := (Int.mul_assoc z1 z1 (z2 * z2)).symm
  have hL : (zm * zm) * ((z1 + z2) * (z1 + z2)) =
      (zm * zm) * (z1 * z1) + 2 * ((zm * zm) * (z1 * z2)) + (zm * zm) * (z2 * z2) := by
    rw [h1, Int.mul_add, Int.mul_add]
    have hm : (zm * zm) * (2 * (z1 * z2)) = 2 * ((zm * zm) * (z1 * z2)) := by
      rw [← Int.mul_assoc, Int.mul_comm (zm * zm) 2, Int.mul_assoc]
    rw [hm]
  have hR : (zm * zm - z1 * z1) * (z2 * z2 - zm * zm) =
      (zm * zm) * (z2 * z2) - (zm * zm) * (zm * zm) - (z1 * z1) * (z2 * z2) + (zm * zm) * (z1 * z1) := by
    calc
      (zm * zm - z1 * z1) * (z2 * z2 - zm * zm)
          = (zm * zm) * (z2 * z2 - zm * zm) - (z1 * z1) * (z2 * z2 - zm * zm) := Int.sub_mul _ _ _
      _ = ((zm * zm) * (z2 * z2) - (zm * zm) * (zm * zm)) -
          ((z1 * z1) * (z2 * z2) - (z1 * z1) * (zm * zm)) := by rw [Int.mul_sub, Int.mul_sub]
      _ = ((zm * zm) * (z2 * z2) - (zm * zm) * (zm * zm)) -
          ((z1 * z1) * (z2 * z2) - (zm * zm) * (z1 * z1)) := by rw [Int.mul_comm (z1 * z1) (zm * zm)]
      _ = (zm * zm) * (z2 * z2) - (zm * zm) * (zm * zm) - (z1 * z1) * (z2 * z2) + (zm * zm) * (z1 * z1) := by omega
  rw [hL, h2, h3, hR]
  omega

/-- Theorem 8 (`quarter_wave_strict_improvement_iff`):
    For `0 < z1 < z2` and `zm > 0`, a quarter-wave slab strictly increases transmission over
    the bare interface (`zm^2 * (z1 + z2)^2 > (zm^2 + z1 * z2)^2`) if and only if `z1 < zm < z2`. -/
theorem quarter_wave_strict_improvement_iff (z1 zm z2 : Int)
    (hz1 : 0 < z1) (h12 : z1 < z2) (hzm : 0 < zm) :
    (zm * zm) * ((z1 + z2) * (z1 + z2)) > (zm * zm + z1 * z2) * (zm * zm + z1 * z2) ↔
      (z1 < zm ∧ zm < z2) := by
  have hid := quarter_wave_improvement_identity z1 zm z2
  have hfac1 : (zm - z1) * (zm + z1) = zm * zm - z1 * z1 := by
    calc
      (zm - z1) * (zm + z1) = zm * (zm + z1) - z1 * (zm + z1) := Int.sub_mul zm z1 (zm + z1)
      _ = (zm * zm + zm * z1) - (z1 * zm + z1 * z1) := by rw [Int.mul_add, Int.mul_add]
      _ = (zm * zm + zm * z1) - (zm * z1 + z1 * z1) := by rw [Int.mul_comm z1 zm]
      _ = zm * zm - z1 * z1 := by omega
  have hfac2 : (z2 - zm) * (z2 + zm) = z2 * z2 - zm * zm := by
    calc
      (z2 - zm) * (z2 + zm) = z2 * (z2 + zm) - zm * (z2 + zm) := Int.sub_mul z2 zm (z2 + zm)
      _ = (z2 * z2 + z2 * zm) - (zm * z2 + zm * zm) := by rw [Int.mul_add, Int.mul_add]
      _ = (z2 * z2 + z2 * zm) - (z2 * zm + zm * zm) := by rw [Int.mul_comm zm z2]
      _ = z2 * z2 - zm * zm := by omega
  have hsum1 : 0 < zm + z1 := by omega
  have hsum2 : 0 < z2 + zm := by omega
  constructor
  · intro hgt
    have hprod : 0 < (zm * zm - z1 * z1) * (z2 * z2 - zm * zm) := by omega
    rw [← hfac1, ← hfac2] at hprod
    constructor
    · by_cases hlt : z1 < zm
      · exact hlt
      · have hsub1 : zm - z1 ≤ 0 := by omega
        have ha : (zm - z1) * (zm + z1) ≤ 0 :=
          Int.mul_nonpos_of_nonpos_of_nonneg hsub1 (Int.le_of_lt hsum1)
        have hsub2 : 0 < z2 - zm := by omega
        have hb : 0 < (z2 - zm) * (z2 + zm) := Int.mul_pos hsub2 hsum2
        have hab : ((zm - z1) * (zm + z1)) * ((z2 - zm) * (z2 + zm)) ≤ 0 :=
          Int.mul_nonpos_of_nonpos_of_nonneg ha (Int.le_of_lt hb)
        omega
    · by_cases hlt : zm < z2
      · exact hlt
      · have hsub2 : z2 - zm ≤ 0 := by omega
        have hb : (z2 - zm) * (z2 + zm) ≤ 0 :=
          Int.mul_nonpos_of_nonpos_of_nonneg hsub2 (Int.le_of_lt hsum2)
        have hsub1 : 0 < zm - z1 := by omega
        have ha : 0 < (zm - z1) * (zm + z1) := Int.mul_pos hsub1 hsum1
        have hab : ((zm - z1) * (zm + z1)) * ((z2 - zm) * (z2 + zm)) ≤ 0 :=
          Int.mul_nonpos_of_nonneg_of_nonpos (Int.le_of_lt ha) hb
        omega
  · intro ⟨hlo, hhi⟩
    have ha : 0 < (zm - z1) * (zm + z1) := Int.mul_pos (by omega) hsum1
    have hb : 0 < (z2 - zm) * (z2 + zm) := Int.mul_pos (by omega) hsum2
    have hprod : 0 < (zm * zm - z1 * z1) * (z2 * z2 - zm * zm) := by
      rw [← hfac1, ← hfac2]
      exact Int.mul_pos ha hb
    omega

/-- Theorem 9 (`quarter_wave_benchmarks`):
    Canonical `(Z1 = 1, Z2 = 9)` quarter-wave witnesses (`R_0 = 16/25`):
    - geometric mean `Zm = 3` gives `R = 0`, `T = 1`;
    - arithmetic mean `Zm = 5` gives `R = 64/289`, `T = 225/289`;
    - over-stiff `Zm = 10` gives `R = 8281/11881 > 16/25` (worse than bare);
    - scaled under-soft `(Z1 = 2, Z2 = 18, Zm = 1)` gives `R = 1225/1369 > 16/25` (worse than bare). -/
theorem quarter_wave_benchmarks :
    ((3 : Int) * 3 - 1 * 9) * (3 * 3 - 1 * 9) = 0 ∧
    ((5 : Int) * 5 - 1 * 9) * (5 * 5 - 1 * 9) * 289 = 64 * ((5 * 5 + 1 * 9) * (5 * 5 + 1 * 9)) ∧
    4 * ((1 : Int) * 9) * (5 * 5) * 289 = 225 * ((5 * 5 + 1 * 9) * (5 * 5 + 1 * 9)) ∧
    ((10 : Int) * 10 - 1 * 9) * (10 * 10 - 1 * 9) = 8281 ∧
    ((10 : Int) * 10 + 1 * 9) * (10 * 10 + 1 * 9) = 11881 ∧
    (8281 : Int) * 25 > 16 * 11881 ∧
    ((1 : Int) * 1 - 2 * 18) * (1 * 1 - 2 * 18) = 1225 ∧
    ((1 : Int) * 1 + 2 * 18) * (1 * 1 + 2 * 18) = 1369 ∧
    (1225 : Int) * 25 > 16 * 1369 := by
  decide

/-- Theorem 10 (`half_wave_invisibility`):
    At half-wave phase (`s2 = 0, c2 = d`), the slab reflectance and transmittance collapse to
    the bare interface `(z2 - z1)^2 / (z1 + z2)^2` identically for every slab impedance `zm`. -/
theorem half_wave_invisibility (z1 zm z2 d : Int) :
    slabReflNum z1 zm z2 d 0 = (z2 - z1) * (z2 - z1) * (zm * zm) * d ∧
    slabDen z1 zm z2 d 0 = (z1 + z2) * (z1 + z2) * (zm * zm) * d := by
  unfold slabReflNum slabDen
  simp

/-- Theorem 11 (`bragg_stopband_edge_identity`):
    For a periodic equal-phase bilayer `(za, zb)` with `c2 + s2 = d`, the cleared-denominator
    Floquet stop-band margin `2 * za * zb * d * (tau + 1) = 4 * za * zb * d - (za + zb)^2 * s2`
    equals `(za + zb)^2 * c2 - (za - zb)^2 * d`. Hence `tau < -1` if and only if
    `cos^2(delta) < ((za - zb) / (za + zb))^2 = R_single(za, zb)`. -/
theorem bragg_stopband_edge_identity (za zb c2 s2 d : Int) (hcs : c2 + s2 = d) :
    4 * (za * zb) * d - (za + zb) * (za + zb) * s2 =
      (za + zb) * (za + zb) * c2 - (zb - za) * (zb - za) * d := by
  have h1 : (zb - za) * (zb - za) + 4 * (za * zb) = (za + zb) * (za + zb) :=
    sq_diff_add_four_mul za zb
  have hsplit : (za + zb) * (za + zb) * d =
      (za + zb) * (za + zb) * c2 + (za + zb) * (za + zb) * s2 := by
    rw [← hcs]
    exact Int.mul_add ((za + zb) * (za + zb)) c2 s2
  have hmul : (zb - za) * (zb - za) * d + 4 * (za * zb) * d = (za + zb) * (za + zb) * d := by
    rw [← Int.add_mul, h1]
  omega

/-- Theorem 12 (`bragg_center_energy_conservation`):
    At the Bragg center (`delta = pi / 2`) in any symmetric ambient `Z0`, `N`-bilayer power
    reflectance and transmittance satisfy `R_N + T_N = 1` for every `n : Nat`. -/
theorem bragg_center_energy_conservation (za zb : Int) (n : Nat) :
    (zb ^ (2 * n) - za ^ (2 * n)) * (zb ^ (2 * n) - za ^ (2 * n)) +
      4 * ((za * zb) ^ (2 * n)) =
    (za ^ (2 * n) + zb ^ (2 * n)) * (za ^ (2 * n) + zb ^ (2 * n)) := by
  rw [Int.mul_pow]
  exact sq_diff_add_four_mul (za ^ (2 * n)) (zb ^ (2 * n))

/-- Theorem 13 (`bragg_coherent_vs_stokes_benchmarks`):
    Exact Bragg-center rational witnesses for `(ZA = 1, ZB = 2)` at `N = 1, 2, 4, 6` and exact
    comparison against the incoherent Stokes pile-of-plates model (`Z0 = ZA = 1`, `2*N = 8` active
    interfaces of reflectance `1/9`, giving `T_Stokes = 1/2`, ratio `66049 / 2048 > 32`). -/
theorem bragg_coherent_vs_stokes_benchmarks :
    4 * (1 * 2) ^ 2 = 16 ∧ (1 ^ 2 + 2 ^ 2) * (1 ^ 2 + 2 ^ 2) = 25 ∧
    4 * (1 * 2) ^ 4 = 64 ∧ (1 ^ 4 + 2 ^ 4) * (1 ^ 4 + 2 ^ 4) = 289 ∧
    4 * (1 * 2) ^ 8 = 1024 ∧ (1 ^ 8 + 2 ^ 8) * (1 ^ 8 + 2 ^ 8) = 66049 ∧
    (2 ^ 8 - 1 ^ 8) * (2 ^ 8 - 1 ^ 8) = 65025 ∧
    4 * (1 * 2) ^ 12 = 16384 ∧ (1 ^ 12 + 2 ^ 12) * (1 ^ 12 + 2 ^ 12) = 16785409 ∧
    (9 - 1) * 2 = (9 + 7) * 1 ∧
    66049 > 32 * 2048 := by
  decide

end Informatico.Essays.ES17
