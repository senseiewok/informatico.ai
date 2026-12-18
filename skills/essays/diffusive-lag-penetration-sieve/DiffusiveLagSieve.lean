/-
Copyright (c) 2026 Informatico.ai Cross-Scale Essays (ES.15).
License: MIT
Companion Formal Specification: Cross-Scale Essay ES.15 (`diffusive-lag-penetration-sieve`)
Core Lean 4 (zero external imports; compiles in pure Lean 4 Prelude).

Epistemic Boundary & Scope (`does_not_cover` — Mandatory, Read Alongside Essay ES.15):
  DiffusiveLagSieve.lean checks ONLY discrete integer and natural-number algebraic identities,
  cleared-denominator rational bounds, and regime classifications (`DERIVED, NOT MEASURED`):
    (1) SI base-dimension exponent homogeneity for length `L`, time `T`, diffusivity `L^2 / T`,
        first-order reaction rate `1 / T`, diffusive lag `L^2 / D = T`, Fourier number
        `D * t / L^2 = 1`, and squared Thiele modulus `k * L^2 / D = 1`;
    (2) Quadratic scaling `(k * L)^2 = k^2 * L^2` and canonical half/double/quarter witnesses;
    (3) Linear-scaling fallacy ratios: half-thickness `2x` overprediction, quarter-thickness
        `4x` overprediction, and double-thickness `2x` underprediction;
    (4) Cleared-denominator two-layer composite lag decomposition for all integers:
        `laminateLagNum r1 c1 r2 c2 - (r1 + r2) * (r1 * c1 + r2 * c2) = 2 * r1 * r2 * (c1 + c2)`;
    (5) Layer-reversal invariance of total resistance and composite time lag:
        `laminateLagNum r1 c1 r2 c2 = laminateLagNum r2 c2 r1 c1`;
    (6) Strict super-additivity of two-layer composite time lag for `r1 > 0, r2 > 0, c1 + c2 > 0`;
    (7) Cleared-denominator steady stored-mass reversal asymmetry identity:
        `storedMassNum r1 c1 r2 c2 - storedMassNum r2 c2 r1 c1 = 2 * (c1 * r2 - c2 * r1)`;
    (8) Canonical sponge-barrier `(1, 9) <-> (9, 1)` witness: identical resistance `10`,
        identical composite lag `6` (double the naive sum `3`), and `9:1` stored inventory
        (`180/20 = 9` upstream sponge vs. `20/20 = 1` upstream barrier);
    (9) Natural-number monotonicity and `phi = 0` unity of the 4th-order Taylor denominator
        `24 + 12 * phi^2 + phi^4` for `cosh(phi)`;
   (10) Rational Thiele screening witnesses at `phi = 1` (`24/37`), `phi = 2` (`24/88 < 3/10`),
        and `phi = 4` (`24/472 = 3/59 < 1/10`);
   (11) Five-regime diagnostic sieve separation on canonical integer witnesses.
  What this file does NOT cover: transcendental `cosh`/`tanh`/`erfc` convergence, Fourier series
  truncation, Crank-Nicolson finite-volume PDE stepping, Thomas tridiagonal finite-difference
  solvers, browser SVG/DOM parity, or physical durability/clinical measurements.
-/

namespace Informatico.Essays.ES15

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

def Length      : SIDim := { l := 1 }
def Time        : SIDim := { t := 1 }
def Area        : SIDim := smul 2 Length
def Diffusivity : SIDim := sub Area Time
def Rate        : SIDim := sub zero Time

/-- Theorem 1 (`si_diffusive_lag_homogeneity`):
    Diffusive time scale `L^2 / D` has dimension `Time`, Fourier number `D * t / L^2` is
    dimensionless, and squared Thiele modulus `k * L^2 / D` is dimensionless. -/
theorem si_diffusive_lag_homogeneity :
    sub Area Diffusivity = Time ∧
    sub (add Diffusivity Time) Area = zero ∧
    sub (add Rate Area) Diffusivity = zero := by
  refine ⟨rfl, rfl, rfl⟩

end SIDim

/-- Theorem 2 (`parabolic_lag_quadratic_scaling`):
    Scaling slab thickness by `k` scales the diffusive lag numerator `L^2` by `k^2`,
    with canonical half (`1` vs `2`), double (`4` vs `2`), and quarter (`1` vs `4`) witnesses. -/
theorem parabolic_lag_quadratic_scaling (k L : Int) :
    (k * L) * (k * L) = (k * k) * (L * L) ∧
    4 * (1 * 1 : Int) = 2 * 2 ∧
    4 * (2 * 2 : Int) = 4 * 4 ∧
    16 * (1 * 1 : Int) = 4 * 4 := by
  refine ⟨?_, rfl, rfl, rfl⟩
  calc
    (k * L) * (k * L) = k * (L * (k * L)) := Int.mul_assoc k L (k * L)
    _ = k * ((L * k) * L) := by rw [Int.mul_assoc L k L]
    _ = k * ((k * L) * L) := by rw [Int.mul_comm L k]
    _ = k * (k * (L * L)) := by rw [Int.mul_assoc k L L]
    _ = (k * k) * (L * L) := (Int.mul_assoc k k (L * L)).symm

/-- Theorem 3 (`linear_proxy_overprediction_half_and_quarter`):
    For a homogeneous 1D slab with reference thickness `L0`:
    halving thickness makes the linear proxy `L0 * L` exceed parabolic `L^2` by `2x`,
    quartering makes it exceed by `4x`, and doubling makes the linear proxy underpredict by `2x`. -/
theorem linear_proxy_overprediction_half_and_quarter :
    (2 * 1 : Int) = 2 * (1 * 1) ∧
    (4 * 1 : Int) = 4 * (1 * 1) ∧
    (4 * 4 : Int) = 2 * (2 * 4) := by
  refine ⟨rfl, rfl, rfl⟩

/-- Cleared-denominator composite two-layer time-lag numerator over `6 * (r1 + r2)`:
    `t_L(1, 2) = (r1^2 * c1 + 3 * r1 * r2 * (c1 + c2) + r2^2 * c2) / (6 * (r1 + r2))`. -/
def laminateLagNum (r1 c1 r2 c2 : Int) : Int :=
  r1 * r1 * c1 + 3 * r1 * r2 * (c1 + c2) + r2 * r2 * c2

/-- Cleared-denominator naive sum of individual layer lags over `6 * (r1 + r2)`:
    `t_L1 + t_L2 = (r1 + r2) * (r1 * c1 + r2 * c2) / (6 * (r1 + r2))`. -/
def naiveLagSumNum (r1 c1 r2 c2 : Int) : Int :=
  (r1 + r2) * (r1 * c1 + r2 * c2)

/-- Theorem 4 (`laminate_lag_coupling_decomposition`):
    For all integers `r1, c1, r2, c2`, the composite time-lag numerator exceeds the naive
    sum of individual layer lags by `2 * r1 * r2 * (c1 + c2)` (which over `6*(r1+r2)` equals
    `r1 * r2 * (c1 + c2) / (3 * (r1 + r2))`). -/
theorem laminate_lag_coupling_decomposition (r1 c1 r2 c2 : Int) :
    laminateLagNum r1 c1 r2 c2 - naiveLagSumNum r1 c1 r2 c2 = 2 * r1 * r2 * (c1 + c2) := by
  unfold laminateLagNum naiveLagSumNum
  have hexp :
      (r1 + r2) * (r1 * c1 + r2 * c2) =
      r1 * r1 * c1 + r1 * r2 * (c1 + c2) + r2 * r2 * c2 := by
    have h1 : (r1 + r2) * (r1 * c1 + r2 * c2) =
        r1 * (r1 * c1) + r1 * (r2 * c2) + (r2 * (r1 * c1) + r2 * (r2 * c2)) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have h2 : r1 * (r1 * c1) = r1 * r1 * c1 := (Int.mul_assoc r1 r1 c1).symm
    have h3 : r2 * (r2 * c2) = r2 * r2 * c2 := (Int.mul_assoc r2 r2 c2).symm
    have h4 : r1 * (r2 * c2) = r1 * r2 * c2 := (Int.mul_assoc r1 r2 c2).symm
    have h5 : r2 * (r1 * c1) = r1 * r2 * c1 := by
      rw [← Int.mul_assoc r2 r1 c1, Int.mul_comm r2 r1]
    have h6 : r1 * r2 * (c1 + c2) = r1 * r2 * c1 + r1 * r2 * c2 := Int.mul_add (r1 * r2) c1 c2
    rw [h1, h2, h3, h4, h5, h6]
    omega
  have h3 : 3 * r1 * r2 * (c1 + c2) = 3 * (r1 * r2 * (c1 + c2)) := by
    rw [Int.mul_assoc 3 r1 r2, Int.mul_assoc 3 (r1 * r2) (c1 + c2)]
  have h2 : 2 * r1 * r2 * (c1 + c2) = 2 * (r1 * r2 * (c1 + c2)) := by
    rw [Int.mul_assoc 2 r1 r2, Int.mul_assoc 2 (r1 * r2) (c1 + c2)]
  rw [hexp, h3, h2]
  omega

/-- Theorem 5 (`laminate_lag_reversal_invariance`):
    Reversing the order of two flat linear Fickian layers leaves both total resistance
    `r1 + r2` and the composite time-lag numerator identically invariant. -/
theorem laminate_lag_reversal_invariance (r1 c1 r2 c2 : Int) :
    laminateLagNum r1 c1 r2 c2 = laminateLagNum r2 c2 r1 c1 ∧
    r1 + r2 = r2 + r1 := by
  unfold laminateLagNum
  constructor
  · have h1 : r1 * r2 = r2 * r1 := Int.mul_comm r1 r2
    have h2 : c1 + c2 = c2 + c1 := Int.add_comm c1 c2
    have h3 : 3 * r1 * r2 * (c1 + c2) = 3 * r2 * r1 * (c2 + c1) := by
      rw [Int.mul_assoc 3 r1 r2, h1, ← Int.mul_assoc 3 r2 r1, h2]
    rw [h3]
    omega
  · exact Int.add_comm r1 r2

/-- Theorem 6 (`laminate_lag_strict_superadditivity`):
    Whenever both layers have positive resistance (`r1 > 0, r2 > 0`) and positive combined
    storage (`c1 + c2 > 0`), the composite time lag strictly exceeds the sum of individual lags. -/
theorem laminate_lag_strict_superadditivity (r1 c1 r2 c2 : Int)
    (hr1 : 0 < r1) (hr2 : 0 < r2) (hc : 0 < c1 + c2) :
    naiveLagSumNum r1 c1 r2 c2 < laminateLagNum r1 c1 r2 c2 := by
  have hdiff := laminate_lag_coupling_decomposition r1 c1 r2 c2
  have h12 : 0 < r1 * r2 := Int.mul_pos hr1 hr2
  have h212 : 0 < 2 * r1 * r2 := by
    rw [Int.mul_assoc]
    exact Int.mul_pos (by decide : (0 : Int) < 2) h12
  have hpos : 0 < 2 * r1 * r2 * (c1 + c2) := Int.mul_pos h212 hc
  omega

/-- Cleared-denominator steady stored mass numerator over `2 * (r1 + r2)` for `1 -> 2`
    under unit boundary activity drop (`p(0) = 1, p(L) = 0`):
    `M_eq(1 -> 2) = (c1 * (r1 + 2 * r2) + c2 * r2) / (2 * (r1 + r2))`. -/
def storedMassNum (r1 c1 r2 c2 : Int) : Int :=
  c1 * (r1 + 2 * r2) + c2 * r2

/-- Theorem 7 (`stored_mass_reversal_asymmetry`):
    Reversing the two layers changes the cleared-denominator steady stored mass numerator by
    `2 * (c1 * r2 - c2 * r1)`, which is non-zero whenever `c1 * r2 != c2 * r1`. -/
theorem stored_mass_reversal_asymmetry (r1 c1 r2 c2 : Int) :
    storedMassNum r1 c1 r2 c2 - storedMassNum r2 c2 r1 c1 = 2 * (c1 * r2 - c2 * r1) := by
  unfold storedMassNum
  have h1 : c1 * (r1 + 2 * r2) = c1 * r1 + 2 * (c1 * r2) := by
    rw [Int.mul_add, ← Int.mul_assoc, Int.mul_comm c1 2, Int.mul_assoc]
  have h2 : c2 * (r2 + 2 * r1) = c2 * r2 + 2 * (c2 * r1) := by
    rw [Int.mul_add, ← Int.mul_assoc, Int.mul_comm c2 2, Int.mul_assoc]
  rw [h1, h2]
  omega

/-- Theorem 8 (`sponge_barrier_nine_to_one_witness`):
    For porous sponge `(r1 = 1, c1 = 9)` and tight barrier `(r2 = 9, c2 = 1)`:
    both orientations share resistance `10`, naive lag sum `3` (`18/6`), and coupled lag `6`
    (`360/60`, `2x` naive sum), yet stored steady inventory flips `9:1` (`180/20 = 9` vs `20/20 = 1`). -/
theorem sponge_barrier_nine_to_one_witness :
    (1 + 9 : Int) = 10 ∧
    laminateLagNum 1 9 9 1 = 360 ∧
    laminateLagNum 9 1 1 9 = 360 ∧
    naiveLagSumNum 1 9 9 1 = 180 ∧
    laminateLagNum 1 9 9 1 = 2 * naiveLagSumNum 1 9 9 1 ∧
    storedMassNum 1 9 9 1 = 180 ∧
    storedMassNum 9 1 1 9 = 20 ∧
    storedMassNum 1 9 9 1 = 9 * storedMassNum 9 1 1 9 := by
  refine ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩

/-- 4th-order Taylor lower-bound denominator for `24 * cosh(phi)` on non-negative integer `phi`:
    `thieleDen phi = 24 + 12 * phi^2 + phi^4`. -/
def thieleDen (phi : Nat) : Nat :=
  24 + 12 * (phi * phi) + (phi * phi) * (phi * phi)

/-- Theorem 9 (`thiele_taylor_denom_monotone`):
    On `Nat`, `thieleDen 0 = 24` (unity bound `24/24 = 1`) and `thieleDen` is monotone
    non-decreasing (`p1 <= p2 -> thieleDen p1 <= thieleDen p2`) and strictly increasing
    for `p1 < p2`. -/
theorem thiele_taylor_denom_monotone (p1 p2 : Nat) :
    thieleDen 0 = 24 ∧
    (p1 ≤ p2 → thieleDen p1 ≤ thieleDen p2) ∧
    (p1 < p2 → thieleDen p1 < thieleDen p2) := by
  refine ⟨rfl, ?_, ?_⟩
  · intro hle
    unfold thieleDen
    have hsq : p1 * p1 ≤ p2 * p2 := Nat.mul_le_mul hle hle
    have hq : (p1 * p1) * (p1 * p1) ≤ (p2 * p2) * (p2 * p2) := Nat.mul_le_mul hsq hsq
    have h12 : 12 * (p1 * p1) ≤ 12 * (p2 * p2) := Nat.mul_le_mul_left 12 hsq
    omega
  · intro hlt
    unfold thieleDen
    have hle : p1 ≤ p2 := Nat.le_of_lt hlt
    have hsq : p1 * p1 < p2 * p2 := by
      have h1 : p1 * p1 ≤ p1 * p2 := Nat.mul_le_mul_left p1 hle
      have h2 : p1 * p2 < p2 * p2 := Nat.mul_lt_mul_of_pos_right hlt (by omega)
      omega
    have hq : (p1 * p1) * (p1 * p1) ≤ (p2 * p2) * (p2 * p2) :=
      Nat.mul_le_mul (Nat.le_of_lt hsq) (Nat.le_of_lt hsq)
    have h12 : 12 * (p1 * p1) < 12 * (p2 * p2) := Nat.mul_lt_mul_of_pos_left hsq (by decide)
    omega

/-- Theorem 10 (`thiele_screening_witnesses`):
    Rational Taylor upper-bound denominators at `phi = 1, 2, 4`:
    `24/37` at `phi = 1`, `24/88 < 3/10` at `phi = 2`, and `24/472 = 3/59 < 1/10` at `phi = 4`. -/
theorem thiele_screening_witnesses :
    thieleDen 1 = 37 ∧
    thieleDen 2 = 88 ∧
    24 * 10 < 3 * thieleDen 2 ∧
    thieleDen 4 = 472 ∧
    24 * 10 < thieleDen 4 := by
  refine ⟨rfl, rfl, by decide, rfl, by decide⟩

/-- Five-regime transient transport classifier. -/
inductive LagRegime where
  | parabolicPass
  | thinCoverBreach
  | couplingLagExcess
  | storageAsymmetry
  | reactionScreened
  deriving DecidableEq, Repr

/-- Arithmetic 5-regime diagnostic classifier on integer inputs
    `(L_scaled, L_min, r1, c1, r2, c2, phi_int)`:
    (1) `thieleDen phi_int > 240` (`24/den < 1/10`) -> `reactionScreened`;
    (2) `L_scaled < L_min` -> `thinCoverBreach`;
    (3) `c1 * r2 > c2 * r1` (high-capacity sponge upstream of tight barrier) -> `storageAsymmetry`;
    (4) `r1 > 0 && r2 > 0 && c1 + c2 > 0 && r1 != r2` -> `couplingLagExcess`;
    (5) otherwise -> `parabolicPass`. -/
def classifyLagRegime (L_scaled L_min r1 c1 r2 c2 : Int) (phi_int : Nat) : LagRegime :=
  if 240 < thieleDen phi_int then
    LagRegime.reactionScreened
  else if L_scaled < L_min then
    LagRegime.thinCoverBreach
  else if c2 * r1 < c1 * r2 then
    LagRegime.storageAsymmetry
  else if 0 < r1 && 0 < r2 && 0 < c1 + c2 && r1 != r2 then
    LagRegime.couplingLagExcess
  else
    LagRegime.parabolicPass

/-- Theorem 11 (`five_regime_sieve_separation`):
    Canonical witnesses land in five pairwise-distinct transient transport regimes. -/
theorem five_regime_sieve_separation :
    classifyLagRegime 2 2 1 1 1 1 0 = LagRegime.parabolicPass ∧
    classifyLagRegime 1 2 1 1 1 1 0 = LagRegime.thinCoverBreach ∧
    classifyLagRegime 2 2 9 1 1 9 0 = LagRegime.couplingLagExcess ∧
    classifyLagRegime 2 2 1 9 9 1 0 = LagRegime.storageAsymmetry ∧
    classifyLagRegime 2 2 1 1 1 1 4 = LagRegime.reactionScreened := by
  refine ⟨rfl, rfl, rfl, rfl, rfl⟩

end Informatico.Essays.ES15
