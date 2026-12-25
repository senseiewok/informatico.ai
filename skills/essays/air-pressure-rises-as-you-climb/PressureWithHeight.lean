import Mathlib

/-!
# Does the air get thinner as you climb?

`c` is the air temperature in degrees Celsius, `h` the height above the sea in meters, `P0 > 0` the pressure at
the sea, `L > 0` the cooling per meter and `n > 0` the exponent of the standard formula. The formula needs the
temperature in kelvin, which is `c + 273.15`. The program meteorology-conversion 1.0.3 went the other way and used
`c - 273.15`. We show that the two agree at the sea and at no height above it, as far up as the formula applies: with the right conversion the pressure falls
at every step up, and with the reversed one it rises at every step up.
The statements hold for every temperature between -273.15 and 273.15 degrees Celsius.
-/

namespace PressureWithHeight

/-- The formula, for a temperature `T` already converted. -/
noncomputable def formula (P0 L n T h : ℝ) : ℝ := P0 * (1 - L * h / T) ^ n

/-- With Celsius turned into kelvin. -/
noncomputable def pressure (P0 L n c h : ℝ) : ℝ := formula P0 L n (c + 273.15) h

/-- As coded, with the conversion reversed. -/
noncomputable def coded (P0 L n c h : ℝ) : ℝ := formula P0 L n (c - 273.15) h

variable {P0 L n c h h₁ h₂ : ℝ}

/-- At the sea both give the sea-level pressure, whatever the temperature. -/
theorem same_at_sea : pressure P0 L n c 0 = P0 ∧ coded P0 L n c 0 = P0 := by
  simp [pressure, coded, formula]

/-- The right conversion: every step up lowers the pressure, as far up as the formula applies. -/
theorem pressure_falls (hP : 0 < P0) (hL : 0 < L) (hn : 0 < n) (hc : -273.15 < c)
    (h12 : h₁ < h₂) (top : L * h₂ < c + 273.15) :
    pressure P0 L n c h₂ < pressure P0 L n c h₁ := by
  have hT : 0 < c + 273.15 := by linarith
  have h2 : 0 < 1 - L * h₂ / (c + 273.15) := by
    rw [sub_pos, div_lt_one hT]; exact top
  have h3 : L * h₁ / (c + 273.15) < L * h₂ / (c + 273.15) :=
    div_lt_div_of_pos_right (mul_lt_mul_of_pos_left h12 hL) hT
  exact mul_lt_mul_of_pos_left (Real.rpow_lt_rpow h2.le (by linarith) hn) hP

/-- The reversed conversion: every step up raises the pressure. -/
theorem coded_rises (hP : 0 < P0) (hL : 0 < L) (hn : 0 < n) (hc : c < 273.15)
    (h0 : 0 ≤ h₁) (h12 : h₁ < h₂) :
    coded P0 L n c h₁ < coded P0 L n c h₂ := by
  have hT : c - 273.15 < 0 := by linarith
  have h1 : L * h₁ / (c - 273.15) ≤ 0 :=
    div_nonpos_of_nonneg_of_nonpos (mul_nonneg hL.le h0) hT.le
  have h3 : L * h₂ / (c - 273.15) < L * h₁ / (c - 273.15) :=
    div_lt_div_of_neg_of_lt hT (mul_lt_mul_of_pos_left h12 hL)
  exact mul_lt_mul_of_pos_left (Real.rpow_lt_rpow (by linarith) (by linarith) hn) hP

/-- Above the sea the code is always too high. -/
theorem coded_too_high (hP : 0 < P0) (hL : 0 < L) (hn : 0 < n) (hc : -273.15 < c) (hc' : c < 273.15)
    (hh : 0 < h) (top : L * h < c + 273.15) :
    pressure P0 L n c h < P0 ∧ P0 < coded P0 L n c h := by
  have a := pressure_falls (n := n) hP hL hn hc hh top
  have b := coded_rises (n := n) hP hL hn hc' le_rfl hh
  rw [same_at_sea.1] at a
  rw [same_at_sea.2] at b
  exact ⟨a, b⟩

/-- So a test at the sea passes, and a test at any height above it fails. -/
theorem agree_only_at_sea (hP : 0 < P0) (hL : 0 < L) (hn : 0 < n) (hc : -273.15 < c) (hc' : c < 273.15)
    (h0 : 0 ≤ h) (top : L * h < c + 273.15) :
    coded P0 L n c h = pressure P0 L n c h ↔ h = 0 := by
  constructor
  · intro e
    rcases h0.eq_or_lt with z | z
    · exact z.symm
    · have := coded_too_high (n := n) hP hL hn hc hc' z top
      linarith [this.1, this.2]
  · rintro rfl
    rw [same_at_sea.1, same_at_sea.2]

end PressureWithHeight

#print axioms PressureWithHeight.same_at_sea
#print axioms PressureWithHeight.pressure_falls
#print axioms PressureWithHeight.coded_rises
#print axioms PressureWithHeight.coded_too_high
#print axioms PressureWithHeight.agree_only_at_sea
