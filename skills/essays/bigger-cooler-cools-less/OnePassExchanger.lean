import Mathlib

/-!
Two textbook heat exchangers, from the heat balance.

`OnePass`: a mixed stream (the larger heat capacity) crosses an unmixed one. `N` is the size (NTU), `c` the ratio of the
smaller heat capacity rate to the larger. Temperatures are measured from the unmixed stream's inlet. At each place the
unmixed stream closes the share `1 - exp (-N)` of its gap to the mixed stream, and the mixed stream gives up that heat.

`Balanced`: counterflow with equal heat capacity rates.

`Shortcut`: the two arrangements where EnergyPlus 26.2.0 returns 1 for a large exchanger.
-/

open Real MeasureTheory intervalIntegral

namespace OnePass

/-- Heat balance of the mixed stream along the exchanger. -/
def Exchanger (N c : ℝ) (T : ℝ → ℝ) : Prop :=
  ∀ x, HasDerivAt T (-(c * (1 - exp (-N))) * T x) x

/-- The expression coded in EnergyPlus 26.2.0 for this arrangement, before it is capped at 1. -/
noncomputable def coded (N c : ℝ) : ℝ := 1 / c * (1 - exp (c * exp (-N) - 1))

/-- The expression in the EnergyPlus Engineering Reference. -/
noncomputable def documented (N c : ℝ) : ℝ := 1 / c * (1 - exp (c * (exp (-N) - 1)))

theorem profile {N c : ℝ} {T : ℝ → ℝ} (h : Exchanger N c T) (x : ℝ) :
    T x = T 0 * exp (-(c * (1 - exp (-N))) * x) := by
  set a := -(c * (1 - exp (-N))) with ha
  have hd : ∀ y, HasDerivAt (fun y => T y * exp (-a * y)) 0 y := by
    intro y
    have h1 : HasDerivAt (fun y : ℝ => -a * y) (-a) y := by
      simpa using (hasDerivAt_id y).const_mul (-a)
    have h2 := (h y).mul h1.exp
    convert h2 using 1
    ring
  have hc := is_const_of_deriv_eq_zero (fun y => (hd y).differentiableAt) (fun y => (hd y).deriv) x 0
  simp only [mul_zero, exp_zero, mul_one] at hc
  rw [← hc, mul_assoc, ← exp_add]
  simp

/-- The share of the gap the unmixed stream closes, for every exchanger that obeys the heat balance. -/
theorem effectiveness {N c : ℝ} {T : ℝ → ℝ} (hc : 0 < c) (h : Exchanger N c T) (h0 : T 0 ≠ 0) :
    (∫ x in (0:ℝ)..1, (1 - exp (-N)) * T x) / T 0 = documented N c := by
  have hF : ∀ x ∈ Set.uIcc (0:ℝ) 1,
      HasDerivAt (fun x => -(1 / c) * T x) ((1 - exp (-N)) * T x) x := by
    intro x _
    convert (h x).const_mul (-(1 / c)) using 1
    field_simp
  have hcont : Continuous T := continuous_iff_continuousAt.2 fun x => (h x).continuousAt
  rw [integral_eq_sub_of_hasDerivAt hF ((continuous_const.mul hcont).intervalIntegrable _ _), profile h 1, documented]
  have : c * (exp (-N) - 1) = -(c * (1 - exp (-N))) * 1 := by ring
  rw [this]
  field_simp
  ring

/-- Such an exchanger exists, so the theorem is about something. -/
theorem exists_exchanger (N c : ℝ) : ∃ T, Exchanger N c T ∧ T 0 ≠ 0 := by
  refine ⟨fun x => exp (-(c * (1 - exp (-N))) * x), fun x => ?_, by simp⟩
  have h1 : HasDerivAt (fun y : ℝ => -(c * (1 - exp (-N))) * y) (-(c * (1 - exp (-N)))) x := by
    simpa using (hasDerivAt_id x).const_mul (-(c * (1 - exp (-N))))
  convert h1.exp using 1
  ring

/-- With no surface at all the documented expression gives nothing. -/
theorem documented_zero (c : ℝ) : documented 0 c = 0 := by simp [documented]

/-- With no surface at all the coded expression still gives heat, unless the two streams are balanced. -/
theorem coded_zero_pos {c : ℝ} (hc : 0 < c) (h1 : c < 1) : 0 < coded 0 c := by
  have : exp (c - 1) < 1 := by rw [exp_lt_one_iff]; linarith
  simp only [coded, neg_zero, exp_zero, mul_one]
  exact mul_pos (by positivity) (by linarith)

/-- The two expressions agree exactly when the streams are balanced. -/
theorem coded_eq_iff {N c : ℝ} (hc : 0 < c) : coded N c = documented N c ↔ c = 1 := by
  have hne : (1 / c) ≠ 0 := by positivity
  unfold coded documented
  rw [mul_right_inj' hne, sub_right_inj, exp_eq_exp]
  constructor <;> intro h <;> linarith [h, mul_sub c (exp (-N)) 1]

end OnePass

namespace Balanced

/-- Counterflow with equal heat capacity rates: both temperatures fall at the same rate along the hot stream. -/
def Exchanger (N : ℝ) (H C : ℝ → ℝ) : Prop :=
  ∀ x, HasDerivAt H (-N * (H x - C x)) x ∧ HasDerivAt C (-N * (H x - C x)) x

/-- The hot stream enters at 0, the cold one at 1. The share of the gap closed is `N / (1 + N)`. -/
theorem effectiveness {N : ℝ} {H C : ℝ → ℝ} (hN : 0 < N) (h : Exchanger N H C) (h0 : H 0 ≠ C 1) :
    (H 0 - H 1) / (H 0 - C 1) = N / (1 + N) := by
  have hd : ∀ x, H x - C x = H 0 - C 0 := fun x =>
    is_const_of_deriv_eq_zero (f := fun x => H x - C x)
      (fun y => ((h y).1.sub (h y).2).differentiableAt)
      (fun y => by simpa using ((h y).1.sub (h y).2).deriv) x 0
  have hl : ∀ x, HasDerivAt (fun x => H x + N * (H 0 - C 0) * x) 0 x := by
    intro x
    have h1 : HasDerivAt (fun y : ℝ => N * (H 0 - C 0) * y) (N * (H 0 - C 0)) x := by
      simpa using (hasDerivAt_id x).const_mul (N * (H 0 - C 0))
    convert (h x).1.add h1 using 1
    rw [hd x]; ring
  have he := is_const_of_deriv_eq_zero (fun y => (hl y).differentiableAt) (fun y => (hl y).deriv) 1 0
  simp only [mul_one, mul_zero, add_zero] at he
  have h1 := hd 1
  have hs : H 0 - C 1 ≠ 0 := sub_ne_zero.2 h0
  have hN' : 1 + N ≠ 0 := by positivity
  rw [div_eq_div_iff hs hN']
  have e1 : H 0 - H 1 = N * (H 0 - C 0) := by linarith
  have e2 : H 0 - C 1 = (1 + N) * (H 0 - C 0) := by linarith
  rw [e1, e2]; ring

/-- Such an exchanger exists for every size, so the theorem is about something. -/
theorem exists_exchanger {N : ℝ} (hN : 0 < N) : ∃ H C, Exchanger N H C ∧ H 0 ≠ C 1 := by
  have h1 : ∀ x : ℝ, HasDerivAt (fun y : ℝ => -N * y) (-N) x := fun x => by
    simpa using (hasDerivAt_id x).const_mul (-N)
  refine ⟨fun x => -N * x, fun x => -N * x - 1, fun x => ⟨?_, ?_⟩, ?_⟩
  · convert h1 x using 1; ring
  · convert (h1 x).sub_const 1 using 1; ring
  · simp only [mul_zero, mul_one]; intro h; linarith

/-- The value coded in EnergyPlus 26.2.0 for this case is `1 - exp (-N)`. It is always too high. -/
theorem coded_too_high {N : ℝ} (hN : 0 < N) : N / (1 + N) < 1 - exp (-N) := by
  have h1 : 1 + N < exp N := by linarith [add_one_lt_exp hN.ne']
  have h2 : exp (-N) < 1 / (1 + N) := by
    rw [exp_neg, ← one_div]; exact one_div_lt_one_div_of_lt (by positivity) h1
  have h3 : N / (1 + N) = 1 - 1 / (1 + N) := by field_simp; ring
  linarith

end Balanced

namespace Shortcut

/-- The mixed stream is now the smaller one. It meets the same heat balance with `N` replaced by `c * N` and `c` by `1 / c`.
The share of the gap it closes is the expression in the EnergyPlus Engineering Reference. -/
theorem mixed_min_effectiveness {N c : ℝ} {T : ℝ → ℝ} (h : OnePass.Exchanger (c * N) (1 / c) T) (h0 : T 0 ≠ 0) :
    (T 0 - T 1) / T 0 = 1 - exp (-(1 / c * (1 - exp (-(c * N))))) := by
  rw [OnePass.profile h 1, mul_one]
  field_simp

/-- However large the exchanger, that share stays below `1 - exp (-1 / c)`. The program returned 1. -/
theorem mixed_min_bound {N c : ℝ} (hc : 0 < c) :
    1 - exp (-(1 / c * (1 - exp (-(c * N))))) < 1 - exp (-(1 / c)) := by
  have h1 : 1 / c * (1 - exp (-(c * N))) < 1 / c := by
    have : 0 < 1 / c * exp (-(c * N)) := by positivity
    linarith [mul_sub (1 / c) 1 (exp (-(c * N)))]
  have h2 : exp (-(1 / c)) < exp (-(1 / c * (1 - exp (-(c * N))))) := exp_lt_exp.2 (by linarith)
  linarith

/-- Both streams mixed: the expression in the Engineering Reference. It is taken from there, not derived here. -/
noncomputable def bothMixed (N c : ℝ) : ℝ := 1 / (1 / (1 - exp (-N)) + c / (1 - exp (-(c * N))) - 1 / N)

/-- With both streams mixed the share is below 1 for every size. The program returned 1 past size 20. -/
theorem both_mixed_lt_one {N c : ℝ} (hN : 0 < N) (hc : 0 < c) : bothMixed N c < 1 := by
  have a1 : 0 < 1 - exp (-N) := by have := exp_lt_one_iff.2 (neg_lt_zero.2 hN); linarith
  have a2 : 1 < 1 / (1 - exp (-N)) := by rw [lt_div_iff₀ a1]; linarith [exp_pos (-N)]
  have hcN : 0 < c * N := by positivity
  have b1 : 0 < 1 - exp (-(c * N)) := by have := exp_lt_one_iff.2 (neg_lt_zero.2 hcN); linarith
  have b2 : 1 - exp (-(c * N)) < c * N := by linarith [add_one_lt_exp (neg_ne_zero.2 hcN.ne')]
  have b3 : 1 / N < c / (1 - exp (-(c * N))) := by
    rw [div_lt_div_iff₀ hN b1]; linarith
  have d : 1 < 1 / (1 - exp (-N)) + c / (1 - exp (-(c * N))) - 1 / N := by linarith
  rw [bothMixed, div_lt_one (by linarith)]; exact d

/-- As the size grows without end, the share tends to `1 / (1 + c)`: one half when the streams are balanced. -/
theorem both_mixed_limit {c : ℝ} (hc : 0 < c) :
    Filter.Tendsto (fun N => bothMixed N c) Filter.atTop (nhds (1 / (1 + c))) := by
  have e1 : Filter.Tendsto (fun N : ℝ => exp (-N)) Filter.atTop (nhds 0) := tendsto_exp_neg_atTop_nhds_zero
  have e2 : Filter.Tendsto (fun N : ℝ => exp (-(c * N))) Filter.atTop (nhds 0) :=
    e1.comp (Filter.tendsto_id.const_mul_atTop hc)
  have e3 : Filter.Tendsto (fun N : ℝ => 1 / N) Filter.atTop (nhds 0) := by
    simpa using tendsto_inv_atTop_zero (𝕜 := ℝ)
  have f1 := (tendsto_const_nhds (x := (1:ℝ))).div (e1.const_sub 1) (by norm_num)
  have f2 := (tendsto_const_nhds (x := c)).div (e2.const_sub 1) (by norm_num)
  have g := (tendsto_const_nhds (x := (1:ℝ))).div ((f1.add f2).sub e3) (by simp; positivity)
  refine Filter.Tendsto.congr (fun N => rfl) (?_ : Filter.Tendsto _ _ _)
  convert g using 2
  norm_num

end Shortcut

#print axioms OnePass.effectiveness
#print axioms OnePass.exists_exchanger
#print axioms OnePass.coded_zero_pos
#print axioms OnePass.coded_eq_iff
#print axioms Balanced.effectiveness
#print axioms Balanced.exists_exchanger
#print axioms Balanced.coded_too_high
#print axioms Shortcut.mixed_min_effectiveness
#print axioms Shortcut.mixed_min_bound
#print axioms Shortcut.both_mixed_lt_one
#print axioms Shortcut.both_mixed_limit
