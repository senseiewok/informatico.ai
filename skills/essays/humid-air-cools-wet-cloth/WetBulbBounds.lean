/-
WetBulbBounds.lean — Pure Lean 4.37.1 Companion for Informatico.ai ES.25
"The Formula Where Humid Air Cools a Wet Cloth" (humid-air-cools-wet-cloth)

Zero external imports, zero axioms, zero `sorry`, zero `Nat` division/subtraction truncation.

What this file proves:
For any strictly increasing liquid-water saturation humidity-ratio function `ws : Int -> Int`
(at fixed pressure) and positive heat capacity `cp > 0` and latent heat `Lv > 0`, any solution
`Tw` of the adiabatic-saturation enthalpy balance
    cp * (T - Tw) = Lv * (ws Tw - w)
with unsaturated air (`w <= ws T`) satisfies all four physical bounds:
  1. `wet_bulb_le_air`: `Tw <= T` (evaporation cannot warm a liquid-wetted bulb above the air).
  2. `dew_point_le_wet_bulb`: if `w = ws Td`, then `Td <= Tw` (never colder than the dew point).
  3. `equal_at_saturation`: when `w = ws T`, `Tw = T` uniquely.
  4. `wetter_air_raises_wet_bulb`: raising humidity (`w1 < w2`) strictly raises `Tw` (`Tw1 < Tw2`).
  5. `lower_pressure_cools_wet_bulb`: raising the saturation curve at lower pressure strictly
     lowers `Tw` whenever air is unsaturated (`w < ws1 T`).
  6. SI dimensional analysis (`SIDim`): `cp * dT` and `Lv * dw` share specific-energy dimensions
     (`m^2 s^-2`), while air temperature `T` (`Theta`) and relative humidity `RH` (`1`) have
     unequal dimensions, so `T + RH` is dimensionally inhomogeneous.

What this file does NOT prove:
It does not evaluate Stull's (2011) `atan` curve or Hyland-Wexler exponentials; those numerical
checks and comparisons against NBS (1968) and NOAA GHCNh (2026) data live in
`verify_essay_wet_bulb.py`.
-/

namespace WetBulbBounds

/-- SI dimensional exponents (Mass M, Length L, Time T, Temperature Theta). -/
structure SIDim where
  m : Int
  l : Int
  t : Int
  th : Int
deriving DecidableEq, Repr

def dimMul (a b : SIDim) : SIDim :=
  ⟨a.m + b.m, a.l + b.l, a.t + b.t, a.th + b.th⟩

def dimOne      : SIDim := ⟨0, 0, 0, 0⟩    -- dimensionless (RH, humidity ratio w)
def dimTemp     : SIDim := ⟨0, 0, 0, 1⟩    -- K (or deg C difference)
def dimSpecHeat : SIDim := ⟨0, 2, -2, -1⟩  -- J kg^-1 K^-1 = m^2 s^-2 K^-1
def dimLatent   : SIDim := ⟨0, 2, -2, 0⟩   -- J kg^-1 = m^2 s^-2
def dimEnergyKg : SIDim := ⟨0, 2, -2, 0⟩   -- J kg^-1 = m^2 s^-2

/-- Theorem 1: Sensible cooling `cp * (T - Tw)` carries specific-energy dimensions (J kg^-1). -/
theorem sensible_cooling_dim :
    dimMul dimSpecHeat dimTemp = dimEnergyKg := rfl

/-- Theorem 2: Latent evaporation `Lv * (ws - w)` carries specific-energy dimensions (J kg^-1). -/
theorem latent_evaporation_dim :
    dimMul dimLatent dimOne = dimEnergyKg := rfl

/-- Theorem 3: Both sides of the adiabatic enthalpy balance carry identical SI dimensions. -/
theorem enthalpy_balance_dim_match :
    dimMul dimSpecHeat dimTemp = dimMul dimLatent dimOne := rfl

/-- Theorem 4: Temperature and dimensionless relative humidity do NOT share SI dimensions,
    so Stull's `atan(T + RH)` adds two incompatible physical quantities. -/
theorem temp_and_rh_dimensions_differ :
    dimTemp ≠ dimOne := by
  intro h
  cases h

/-- Strictly increasing saturation curve over integer-scaled temperatures. -/
def StrictlyIncreasing (f : Int → Int) : Prop :=
  ∀ a b : Int, a < b → f a < f b

/-- Helper: strict monotonicity implies non-strict monotonicity. -/
theorem monotone_of_strict {f : Int → Int} (hf : StrictlyIncreasing f) {a b : Int} (hle : a ≤ b) :
    f a ≤ f b := by
  by_cases heq : a = b
  · rw [heq]; exact Int.le_refl _
  · have hlt : a < b := by omega
    have hfl : f a < f b := hf a b hlt
    omega

/-- Helper: positive multiplier preserves strict sign of a difference. -/
theorem mul_pos_of_pos_lt {k x y : Int} (hk : 0 < k) (hxy : x < y) :
    0 < k * (y - x) := by
  have hdiff : 0 < y - x := by omega
  exact Int.mul_pos hk hdiff

/-- Helper: positive multiplier preserves non-negativity. -/
theorem mul_nonneg_of_pos_le {k x y : Int} (hk : 0 < k) (hxy : x ≤ y) :
    0 ≤ k * (y - x) := by
  have hdiff : 0 ≤ y - x := by omega
  exact Int.mul_nonneg (by omega) hdiff

/-- Helper: positive multiplier makes negative difference strictly negative. -/
theorem mul_neg_of_pos_lt {k x y : Int} (hk : 0 < k) (hxy : x < y) :
    k * (x - y) < 0 := by
  have hpos : 0 < k * (y - x) := mul_pos_of_pos_lt hk hxy
  have hneg : k * (x - y) = -(k * (y - x)) := by
    have h1 : x - y = -(y - x) := by omega
    rw [h1, Int.mul_neg]
  omega

/-- Theorem 5 (Cooling ceiling): For unsaturated air (`w <= ws T`), the wet-bulb temperature
    can never exceed the dry-bulb air temperature (`Tw <= T`). -/
theorem wet_bulb_le_air
    {ws : Int → Int} (hinc : StrictlyIncreasing ws)
    {cp Lv T Tw w : Int} (hcp : 0 < cp) (hLv : 0 < Lv)
    (hunsat : w ≤ ws T)
    (hbal : cp * (T - Tw) = Lv * (ws Tw - w)) :
    Tw ≤ T := by
  by_cases hle : Tw ≤ T
  · exact hle
  · have hgt : T < Tw := by omega
    have hws : ws T < ws Tw := hinc T Tw hgt
    have hw_lt : w < ws Tw := by omega
    have hrhs : 0 < Lv * (ws Tw - w) := mul_pos_of_pos_lt hLv hw_lt
    have hlhs : cp * (T - Tw) < 0 := mul_neg_of_pos_lt hcp hgt
    omega

/-- Theorem 6 (Strict cooling): Whenever air is strictly unsaturated (`w < ws T`), the wet-bulb
    temperature lies strictly below the dry-bulb air temperature (`Tw < T`). -/
theorem wet_bulb_lt_air_of_unsaturated
    {ws : Int → Int} (hinc : StrictlyIncreasing ws)
    {cp Lv T Tw w : Int} (hcp : 0 < cp) (hLv : 0 < Lv)
    (hunsat : w < ws T)
    (hbal : cp * (T - Tw) = Lv * (ws Tw - w)) :
    Tw < T := by
  have hle : Tw ≤ T := wet_bulb_le_air hinc hcp hLv (by omega) hbal
  by_cases heq : Tw = T
  · rw [heq] at hbal
    have hlhs : cp * (T - T) = 0 := by simp
    have hrhs : 0 < Lv * (ws T - w) := mul_pos_of_pos_lt hLv hunsat
    omega
  · omega

/-- Theorem 7 (Dew-point floor): If `w = ws Td` and `w <= ws T`, the wet-bulb temperature
    can never fall below the dew point (`Td <= Tw`). -/
theorem dew_point_le_wet_bulb
    {ws : Int → Int} (hinc : StrictlyIncreasing ws)
    {cp Lv T Td Tw w : Int} (hcp : 0 < cp) (hLv : 0 < Lv)
    (hdew : w = ws Td) (hunsat : w ≤ ws T)
    (hbal : cp * (T - Tw) = Lv * (ws Tw - w)) :
    Td ≤ Tw := by
  by_cases hle : Td ≤ Tw
  · exact hle
  · have hlt : Tw < Td := by omega
    have hws_lt : ws Tw < ws Td := hinc Tw Td hlt
    have hTd_le_T : Td ≤ T := by
      by_cases h : Td ≤ T
      · exact h
      · have hgt : T < Td := by omega
        have := hinc T Td hgt
        omega
    have hTw_lt_T : Tw < T := by omega
    have hlhs : 0 < cp * (T - Tw) := mul_pos_of_pos_lt hcp hTw_lt_T
    have hrhs : Lv * (ws Tw - w) < 0 := by
      rw [hdew]
      exact mul_neg_of_pos_lt hLv hws_lt
    omega

/-- Theorem 8 (Saturation identity): At 100% relative humidity (`w = ws T`), the unique solution
    of the enthalpy balance is `Tw = T`. -/
theorem equal_at_saturation
    {ws : Int → Int} (hinc : StrictlyIncreasing ws)
    {cp Lv T Tw : Int} (hcp : 0 < cp) (hLv : 0 < Lv)
    (hbal : cp * (T - Tw) = Lv * (ws Tw - ws T)) :
    Tw = T := by
  have hle : Tw ≤ T := wet_bulb_le_air hinc hcp hLv (Int.le_refl _) hbal
  have hge : T ≤ Tw := dew_point_le_wet_bulb hinc hcp hLv rfl (Int.le_refl _) hbal
  omega

/-- Theorem 9 (Humidity monotonicity — violated by Stull 2011):
    At fixed air temperature `T` and pressure, adding moisture (`w1 < w2`) STRICTLY raises
    the wet-bulb temperature (`Tw1 < Tw2`). Humid air can never cool a wet cloth. -/
theorem wetter_air_raises_wet_bulb {ws : Int → Int} (hinc : StrictlyIncreasing ws)
    {cp Lv T Tw1 Tw2 w1 w2 : Int} (hcp : 0 < cp) (hLv : 0 < Lv)
    (hw : w1 < w2)
    (hbal1 : cp * (T - Tw1) = Lv * (ws Tw1 - w1))
    (hbal2 : cp * (T - Tw2) = Lv * (ws Tw2 - w2)) :
    Tw1 < Tw2 := by
  by_cases hlt : Tw1 < Tw2
  · exact hlt
  · have hle : Tw2 ≤ Tw1 := by omega
    have hws_le : ws Tw2 ≤ ws Tw1 := monotone_of_strict hinc hle
    have hdiff_cp : 0 ≤ cp * (Tw1 - Tw2) := mul_nonneg_of_pos_le hcp hle
    have hcp_eq : cp * (T - Tw2) - cp * (T - Tw1) = cp * (Tw1 - Tw2) := by
      rw [← Int.mul_sub]
      congr 1
      omega
    have hrhs_lt : ws Tw2 - w2 < ws Tw1 - w1 := by omega
    have hLv_neg : Lv * ((ws Tw2 - w2) - (ws Tw1 - w1)) < 0 :=
      mul_neg_of_pos_lt hLv hrhs_lt
    have hLv_eq : Lv * (ws Tw2 - w2) - Lv * (ws Tw1 - w1) =
        Lv * ((ws Tw2 - w2) - (ws Tw1 - w1)) := by
      rw [← Int.mul_sub]
    omega

/-- Theorem 10 (Uniqueness of the enthalpy-balance solution):
    For fixed `(T, w)` and pressure, at most one wet-bulb temperature satisfies the balance. -/
theorem unique_solution
    {ws : Int → Int} (hinc : StrictlyIncreasing ws)
    {cp Lv T Tw1 Tw2 w : Int} (hcp : 0 < cp) (hLv : 0 < Lv)
    (hbal1 : cp * (T - Tw1) = Lv * (ws Tw1 - w))
    (hbal2 : cp * (T - Tw2) = Lv * (ws Tw2 - w)) :
    Tw1 = Tw2 := by
  by_cases h : Tw1 = Tw2
  · exact h
  · by_cases hlt : Tw1 < Tw2
    · have hws : ws Tw1 < ws Tw2 := hinc Tw1 Tw2 hlt
      have hcp_neg : cp * ((T - Tw2) - (T - Tw1)) < 0 := by
        have : (T - Tw2) - (T - Tw1) = Tw1 - Tw2 := by omega
        rw [this]
        exact mul_neg_of_pos_lt hcp hlt
      have hcp_eq : cp * (T - Tw2) - cp * (T - Tw1) = cp * ((T - Tw2) - (T - Tw1)) := by
        rw [← Int.mul_sub]
      have hLv_pos : 0 < Lv * ((ws Tw2 - w) - (ws Tw1 - w)) := by
        have : (ws Tw2 - w) - (ws Tw1 - w) = ws Tw2 - ws Tw1 := by omega
        rw [this]
        exact mul_pos_of_pos_lt hLv hws
      have hLv_eq : Lv * (ws Tw2 - w) - Lv * (ws Tw1 - w) =
          Lv * ((ws Tw2 - w) - (ws Tw1 - w)) := by
        rw [← Int.mul_sub]
      omega
    · have hgt : Tw2 < Tw1 := by omega
      have hws : ws Tw2 < ws Tw1 := hinc Tw2 Tw1 hgt
      have hcp_neg : cp * ((T - Tw1) - (T - Tw2)) < 0 := by
        have : (T - Tw1) - (T - Tw2) = Tw2 - Tw1 := by omega
        rw [this]
        exact mul_neg_of_pos_lt hcp hgt
      have hcp_eq : cp * (T - Tw1) - cp * (T - Tw2) = cp * ((T - Tw1) - (T - Tw2)) := by
        rw [← Int.mul_sub]
      have hLv_pos : 0 < Lv * ((ws Tw1 - w) - (ws Tw2 - w)) := by
        have : (ws Tw1 - w) - (ws Tw2 - w) = ws Tw1 - ws Tw2 := by omega
        rw [this]
        exact mul_pos_of_pos_lt hLv hws
      have hLv_eq : Lv * (ws Tw1 - w) - Lv * (ws Tw2 - w) =
          Lv * ((ws Tw1 - w) - (ws Tw2 - w)) := by
        rw [← Int.mul_sub]
      omega

/-- Theorem 11 (Pressure effect at elevation):
    Lowering station pressure (`P_high < P_sea`) strictly increases the saturation mixing ratio
    `ws = eps * es / (P - es)`. At fixed unsaturated air temperature `T` and vapor pressure `e`
    (so the evaporative gap `ws_high(x) - w_high > ws_sea(x) - w_sea` at every `x`), the
    high-elevation wet-bulb temperature is strictly lower (`Tw_high < Tw_sea`). -/
theorem lower_pressure_cools_wet_bulb
    {ws_sea ws_high : Int → Int} (hinc_sea : StrictlyIncreasing ws_sea)
    {cp Lv T Tw_sea Tw_high w_sea w_high : Int}
    (hcp : 0 < cp) (hLv : 0 < Lv)
    (hgap : ws_sea Tw_high - w_sea < ws_high Tw_high - w_high)
    (hbal_sea : cp * (T - Tw_sea) = Lv * (ws_sea Tw_sea - w_sea))
    (hbal_high : cp * (T - Tw_high) = Lv * (ws_high Tw_high - w_high)) :
    Tw_high < Tw_sea := by
  by_cases hlt : Tw_high < Tw_sea
  · exact hlt
  · have hle : Tw_sea ≤ Tw_high := by omega
    have hws_le : ws_sea Tw_sea ≤ ws_sea Tw_high := monotone_of_strict hinc_sea hle
    have hcp_le : cp * (T - Tw_high) ≤ cp * (T - Tw_sea) := by
      have hdiff : 0 ≤ cp * (Tw_high - Tw_sea) := mul_nonneg_of_pos_le hcp hle
      have heq : cp * (T - Tw_sea) - cp * (T - Tw_high) = cp * (Tw_high - Tw_sea) := by
        rw [← Int.mul_sub]
        congr 1
        omega
      omega
    have hrhs_lt : ws_sea Tw_sea - w_sea < ws_high Tw_high - w_high := by omega
    have hLv_pos : 0 < Lv * ((ws_high Tw_high - w_high) - (ws_sea Tw_sea - w_sea)) :=
      mul_pos_of_pos_lt hLv hrhs_lt
    have hLv_eq : Lv * (ws_high Tw_high - w_high) - Lv * (ws_sea Tw_sea - w_sea) =
        Lv * ((ws_high Tw_high - w_high) - (ws_sea Tw_sea - w_sea)) := by
      rw [← Int.mul_sub]
    omega

/-- Theorem 12 (Cleared-denominator mixing-ratio lift at lower pressure):
    For `0 < eps`, `0 < es`, and `P_high < P_sea`, clearing denominators gives
    `eps * es * (P_high - es) < eps * es * (P_sea - es)` (so `eps * es / (P - es)` rises at lower `P`
    whenever `es < P_high`). -/
theorem lower_pressure_raises_saturation_ratio
    {eps es P_high P_sea : Int} (heps : 0 < eps) (hes : 0 < es) (hP : P_high < P_sea) :
    eps * es * (P_high - es) < eps * es * (P_sea - es) := by
  have hprod : 0 < eps * es := Int.mul_pos heps hes
  have hdiff : 0 < (P_sea - es) - (P_high - es) := by omega
  have hpos : 0 < (eps * es) * ((P_sea - es) - (P_high - es)) := Int.mul_pos hprod hdiff
  have heq : (eps * es) * (P_sea - es) - (eps * es) * (P_high - es) =
      (eps * es) * ((P_sea - es) - (P_high - es)) := by
    rw [← Int.mul_sub]
  omega

end WetBulbBounds
