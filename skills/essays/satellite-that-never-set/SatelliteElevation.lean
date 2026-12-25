import Mathlib

/-!
# How high is a satellite in the sky?

`g` is the angle at the Earth's center between you and the point under the satellite, and `k` is the Earth's
radius divided by the satellite's distance from the center, so `0 < k < 1`. In units of that distance you stand
at `(k, 0)` and the satellite is at `(cos g, sin g)`: `cos g - k` is its height above your horizon plane and
`sin g` its distance along the ground plane.
The program itur 0.5.1 computed `arccos (sin g / range)`. We show that this is always the size of the true
elevation, so the sign is lost: a satellite below the horizon seems to be above it. We also show that the
correction, `arctan2 (cos g - k) (sin g)`, is the true elevation everywhere.
-/

open Real

namespace SatelliteElevation

/-- Straight-line distance to the satellite. -/
noncomputable def range (k g : ℝ) : ℝ := √(1 + k ^ 2 - 2 * k * cos g)

/-- The true elevation: the sine is height over distance. -/
noncomputable def elevation (k g : ℝ) : ℝ := arcsin ((cos g - k) / range k g)

/-- The formula in the program. -/
noncomputable def coded (k g : ℝ) : ℝ := arccos (sin g / range k g)

theorem inside_pos {k : ℝ} (g : ℝ) (h0 : 0 < k) (h1 : k < 1) : 0 < 1 + k ^ 2 - 2 * k * cos g := by
  nlinarith [cos_le_one g, sq_pos_of_pos (sub_pos.2 h1)]

/-- The distance really is the length of the line from you to the satellite. -/
theorem range_sq {k : ℝ} (g : ℝ) (h0 : 0 < k) (h1 : k < 1) :
    range k g ^ 2 = (cos g - k) ^ 2 + sin g ^ 2 := by
  rw [range, sq_sqrt (inside_pos g h0 h1).le]
  nlinarith [sin_sq_add_cos_sq g]

/-- The program returns the size of the true elevation, without its sign. -/
theorem coded_eq_abs {k g : ℝ} (h0 : 0 < k) (h1 : k < 1) (hg0 : 0 ≤ g) (hg1 : g ≤ π) :
    coded k g = |elevation k g| := by
  have hr : 0 < range k g := sqrt_pos.2 (inside_pos g h0 h1)
  have hs : 0 ≤ sin g / range k g := div_nonneg (sin_nonneg_of_nonneg_of_le_pi hg0 hg1) hr.le
  have key : 1 - ((cos g - k) / range k g) ^ 2 = (sin g / range k g) ^ 2 := by
    rw [div_pow, div_pow, eq_div_iff (pow_pos hr 2).ne', sub_mul, div_mul_cancel₀ _ (pow_pos hr 2).ne',
      range_sq g h0 h1]
    ring
  have hc : cos (elevation k g) = sin g / range k g := by
    rw [elevation, cos_arcsin, key, sqrt_sq hs]
  rw [coded, ← hc, ← cos_abs]
  refine arccos_cos (abs_nonneg _) ?_
  have : |elevation k g| ≤ π / 2 := abs_le.2 ⟨neg_pi_div_two_le_arcsin _, arcsin_le_pi_div_two _⟩
  linarith [pi_pos]

/-- Beyond the horizon the true elevation is negative. -/
theorem below_horizon {k g : ℝ} (h0 : 0 < k) (h1 : k < 1) (h : cos g < k) : elevation k g < 0 :=
  arcsin_lt_zero.2 (div_neg_of_neg_of_pos (sub_neg.2 h) (sqrt_pos.2 (inside_pos g h0 h1)))

/-- So there the program is wrong, and shows the mirror image of the true angle above the horizon. -/
theorem coded_wrong {k g : ℝ} (h0 : 0 < k) (h1 : k < 1) (hg0 : 0 ≤ g) (hg1 : g ≤ π) (h : cos g < k) :
    coded k g = -elevation k g ∧ 0 < coded k g := by
  have hn := below_horizon h0 h1 h
  rw [coded_eq_abs h0 h1 hg0 hg1, abs_of_neg hn]
  exact ⟨rfl, neg_pos.2 hn⟩

/-- From the opposite side of the Earth the satellite is straight down. -/
theorem opposite_side {k : ℝ} (h0 : 0 < k) (h1 : k < 1) : elevation k π = -(π / 2) := by
  have hr : range k π = 1 + k := by
    rw [range, cos_pi, show 1 + k ^ 2 - 2 * k * -1 = (1 + k) ^ 2 by ring, sqrt_sq (by linarith)]
  rw [elevation, hr, cos_pi, show (-1 - k) / (1 + k) = -1 by field_simp; ring, arcsin_neg_one]

/-- The correction, `arctan2 (cos g - k) (sin g)`, written as the angle of the point `(sin g, cos g - k)`. -/
noncomputable def corrected (k g : ℝ) : ℝ := Complex.arg ⟨sin g, cos g - k⟩

/-- The correction is the true elevation, above and below the horizon. -/
theorem corrected_eq {k g : ℝ} (h0 : 0 < k) (h1 : k < 1) (hg0 : 0 ≤ g) (hg1 : g ≤ π) :
    corrected k g = elevation k g := by
  have hn : ‖(⟨sin g, cos g - k⟩ : ℂ)‖ = range k g := by
    have hr : 0 ≤ range k g := sqrt_nonneg _
    rw [← sqrt_sq hr, range_sq g h0 h1, Complex.norm_def, Complex.normSq_mk]
    congr 1
    ring
  have hs : 0 ≤ (⟨sin g, cos g - k⟩ : ℂ).re := sin_nonneg_of_nonneg_of_le_pi hg0 hg1
  rw [corrected, Complex.arg_of_re_nonneg hs, hn, elevation]

end SatelliteElevation

#print axioms SatelliteElevation.range_sq
#print axioms SatelliteElevation.coded_eq_abs
#print axioms SatelliteElevation.coded_wrong
#print axioms SatelliteElevation.opposite_side
#print axioms SatelliteElevation.corrected_eq
