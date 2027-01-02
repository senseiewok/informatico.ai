import Mathlib

/-!
Where the lift of an elliptical fin acts.

Each strip of a canted fin, at distance `y` from the root, pushes with a force proportional to its chord `c y`.
`r` is the body radius, `s` the span and `C` the root chord.
-/

open Real MeasureTheory intervalIntegral

namespace EllipticalFin

/-- Chord of an elliptical fin at distance `y` from the root. -/
noncomputable def chord (C s y : ℝ) : ℝ := C * √(1 - (y / s) ^ 2)

/-- For any fin shape, the turning effect of the strips equals the whole area placed at the area's balance point. -/
theorem moment_eq {c : ℝ → ℝ} {r s : ℝ} (hc : Continuous c) (hA : (∫ y in (0:ℝ)..s, c y) ≠ 0) :
    (∫ y in (0:ℝ)..s, (r + y) * c y)
      = (∫ y in (0:ℝ)..s, c y) * (r + (∫ y in (0:ℝ)..s, y * c y) / ∫ y in (0:ℝ)..s, c y) := by
  have h : (fun y => (r + y) * c y) = fun y => r * c y + y * c y := by ext y; ring
  have i1 : IntervalIntegrable (fun y => r * c y) volume 0 s := (continuous_const.mul hc).intervalIntegrable _ _
  have i2 : IntervalIntegrable (fun y => y * c y) volume 0 s := (continuous_id.mul hc).intervalIntegrable _ _
  rw [h, integral_add i1 i2, intervalIntegral.integral_const_mul]
  field_simp

theorem unit_area : (∫ x in (0:ℝ)..1, √(1 - x ^ 2)) = π / 4 := by
  have hc : Continuous fun x : ℝ => √(1 - x ^ 2) := by fun_prop
  have h1 := integral_sqrt_one_sub_sq
  have h2 := integral_add_adjacent_intervals (hc.intervalIntegrable (-1) 0) (hc.intervalIntegrable (μ := volume) 0 1)
  have h3 : (∫ x in (-1:ℝ)..0, √(1 - x ^ 2)) = ∫ x in (0:ℝ)..1, √(1 - x ^ 2) := by
    have := integral_comp_neg (a := (0:ℝ)) (b := 1) (fun x : ℝ => √(1 - x ^ 2))
    simpa using this.symm
  linarith

theorem unit_moment : (∫ x in (0:ℝ)..1, x * √(1 - x ^ 2)) = 1 / 3 := by
  have hd : ∀ x ∈ Set.Ioo (0:ℝ) 1,
      HasDerivAt (fun x : ℝ => -(1 / 3) * (√(1 - x ^ 2)) ^ 3) (x * √(1 - x ^ 2)) x := by
    intro x hx
    have hp : 0 < 1 - x ^ 2 := by nlinarith [hx.1, hx.2]
    have h1 : HasDerivAt (fun x : ℝ => 1 - x ^ 2) (-(2 * x)) x := by
      simpa using (hasDerivAt_pow 2 x).const_sub 1
    have h2 := ((h1.sqrt hp.ne').pow 3).const_mul (-(1 / 3))
    convert h2 using 1
    have hs : √(1 - x ^ 2) ≠ 0 := (sqrt_pos.2 hp).ne'
    field_simp
    push_cast
    ring
  rw [integral_eq_sub_of_hasDerivAt_of_le zero_le_one (by fun_prop) hd
    ((by fun_prop : Continuous fun x : ℝ => x * √(1 - x ^ 2)).intervalIntegrable _ _)]
  norm_num

theorem area {C s : ℝ} (hs : 0 < s) : (∫ y in (0:ℝ)..s, chord C s y) = π * C * s / 4 := by
  have h := integral_comp_div (a := (0:ℝ)) (b := s) (fun x : ℝ => C * √(1 - x ^ 2)) hs.ne'
  simp only [chord, zero_div, div_self hs.ne', smul_eq_mul] at h ⊢
  rw [h, intervalIntegral.integral_const_mul, unit_area]; ring

theorem moment {C s : ℝ} (hs : 0 < s) : (∫ y in (0:ℝ)..s, y * chord C s y) = C * s ^ 2 / 3 := by
  have h := integral_comp_div (a := (0:ℝ)) (b := s) (fun x : ℝ => s * C * (x * √(1 - x ^ 2))) hs.ne'
  have e : (fun y => y * chord C s y) = fun y => s * C * (y / s * √(1 - (y / s) ^ 2)) := by
    ext y; unfold chord; field_simp
  simp only [zero_div, div_self hs.ne', smul_eq_mul] at h
  rw [e, h, intervalIntegral.integral_const_mul, unit_moment]; ring

/-- The balance point of the elliptical fin is at `4 s / (3 π)`, about 0.424 of the span. -/
theorem balance_point {C s : ℝ} (hC : C ≠ 0) (hs : 0 < s) :
    (∫ y in (0:ℝ)..s, y * chord C s y) / (∫ y in (0:ℝ)..s, chord C s y) = 4 * s / (3 * π) := by
  rw [moment hs, area hs]
  have := pi_pos.ne'
  field_simp

/-- The point coded in RocketPy 1.14.0. The chord there equals the mean aerodynamic chord, `8 C / (3 π)`. -/
noncomputable def coded (s : ℝ) : ℝ := s / (3 * π) * √(9 * π ^ 2 - 64)

theorem chord_at_coded {C s : ℝ} (hs : 0 < s) : chord C s (coded s) = 8 * C / (3 * π) := by
  have hp := pi_gt_three
  have h0 : (0:ℝ) ≤ 9 * π ^ 2 - 64 := by nlinarith
  have e : 1 - (coded s / s) ^ 2 = (8 / (3 * π)) ^ 2 := by
    unfold coded
    have : s / (3 * π) * √(9 * π ^ 2 - 64) / s = √(9 * π ^ 2 - 64) / (3 * π) := by field_simp
    rw [this, div_pow, sq_sqrt h0]; field_simp; ring
  rw [chord, e, sqrt_sq (by positivity)]; ring

/-- The coded point is always farther out than the balance point. -/
theorem coded_too_far {s : ℝ} (hs : 0 < s) : 4 * s / (3 * π) < coded s := by
  have hp := pi_gt_three
  have h : (4:ℝ) < √(9 * π ^ 2 - 64) := by
    rw [lt_sqrt (by norm_num)]; nlinarith
  have e : 4 * s / (3 * π) = s / (3 * π) * 4 := by ring
  rw [e, coded]
  exact mul_lt_mul_of_pos_left h (by positivity)

end EllipticalFin

#print axioms EllipticalFin.moment_eq
#print axioms EllipticalFin.balance_point
#print axioms EllipticalFin.chord_at_coded
#print axioms EllipticalFin.coded_too_far
