import Mathlib
/-! # Four tube rows, four passes: the effectiveness formula follows from the heat balance

Air crosses four rows of tubes in turn. The tube fluid runs through the rows one after another,
starting at the row the air reaches last, and changes direction in each row.

`K` is the share of the temperature gap that the air closes in one row, `K = 1 - exp (-NTU/4)`.
`R` is the heat capacity rate of the air divided by that of the tube fluid.
Temperatures are measured from the air inlet, so the air enters at 0.
`Tk s` is the tube temperature in row `k` (counted from the air inlet), followed *against* the
tube flow from `s = 0` to `s = 1`. Rows 1 and 3 have `x = s`; rows 2 and 4 have `x = 1 - s`. -/
open Real Set
namespace FourRowCooler

/-- Air temperature after each row, at position `x` along the tubes. -/
def air1 (K : ℝ) (T1 : ℝ → ℝ) (x : ℝ) : ℝ := K * T1 x
def air2 (K : ℝ) (T1 T2 : ℝ → ℝ) (x : ℝ) : ℝ := (1 - K) * air1 K T1 x + K * T2 (1 - x)
def air3 (K : ℝ) (T1 T2 T3 : ℝ → ℝ) (x : ℝ) : ℝ := (1 - K) * air2 K T1 T2 x + K * T3 x
def air4 (K : ℝ) (T1 T2 T3 T4 : ℝ → ℝ) (x : ℝ) : ℝ :=
  (1 - K) * air3 K T1 T2 T3 x + K * T4 (1 - x)

/-- The heat balance in every row, and the tube fluid passing unchanged from row to row. -/
structure Exchanger (K R : ℝ) (T1 T2 T3 T4 : ℝ → ℝ) : Prop where
  row1 : ∀ s ∈ Icc (0:ℝ) 1, HasDerivWithinAt T1 (R * K * (T1 s - 0)) (Icc 0 1) s
  row2 : ∀ s ∈ Icc (0:ℝ) 1, HasDerivWithinAt T2 (R * K * (T2 s - air1 K T1 (1 - s))) (Icc 0 1) s
  row3 : ∀ s ∈ Icc (0:ℝ) 1, HasDerivWithinAt T3 (R * K * (T3 s - air2 K T1 T2 s)) (Icc 0 1) s
  row4 : ∀ s ∈ Icc (0:ℝ) 1,
    HasDerivWithinAt T4 (R * K * (T4 s - air3 K T1 T2 T3 (1 - s))) (Icc 0 1) s
  join12 : T2 0 = T1 1
  join23 : T3 0 = T2 1
  join34 : T4 0 = T3 1

/-- Tube inlet temperature over tube outlet temperature, corrected formula. -/
noncomputable def xi (K R : ℝ) : ℝ :=
  K / 2 * (1 - K / 2 + K ^ 2 / 4) + K * (1 - K / 2) * (1 - 2 * R * K * (1 - K / 2)) * exp (2 * K * R)
    + exp (4 * K * R) * (1 - K / 2) ^ 3

/-- The formula in `ht` 1.2.0 (`temperature_effectiveness_air_cooler`, 4 rows, 4 passes). -/
noncomputable def xiPackage (K R : ℝ) : ℝ :=
  K / 2 * (1 - K / 2 + K ^ 2 / 4) + K * (1 - K / 2) * (1 - R / 8 * K * (1 - K / 2) * exp (2 * K * R))
    + exp (4 * K * R) * (1 - K / 2) ^ 3

/-! ### The temperatures, written out -/
noncomputable def S1 (a : ℝ) (s : ℝ) : ℝ := exp (a * s)
noncomputable def S2 (K a : ℝ) (s : ℝ) : ℝ :=
  K / 2 * exp (a * (1 - s)) + (1 - K / 2) * exp a * exp (a * s)
noncomputable def S3 (K a : ℝ) (s : ℝ) : ℝ :=
  (K / 2 - K ^ 2 / 4) * exp a * exp (a * (1 - s))
    + (a * s * (K ^ 2 / 2 - K) + K / 2 + (1 - K + K ^ 2 / 4) * exp a ^ 2) * exp (a * s)
noncomputable def S4 (K a : ℝ) (s : ℝ) : ℝ :=
  (a * s * (K ^ 2 / 2 - K ^ 3 / 4) + (K ^ 3 * a / 4 + K ^ 3 * exp a ^ 2 / 8 + K ^ 3 / 8 - K ^ 2 * a / 2
      - K ^ 2 * exp a ^ 2 / 2 - K ^ 2 / 4 + K * exp a ^ 2 / 2 + K / 2)) * exp (a * (1 - s))
    + exp a * (a * s * (K ^ 2 - K - K ^ 3 / 4) + (-K ^ 3 * a / 4 - K ^ 3 * exp a ^ 2 / 8 - K ^ 3 / 8
      + K ^ 2 * a + 3 * K ^ 2 * exp a ^ 2 / 4 - K * a - 3 * K * exp a ^ 2 / 2 + K / 2 + exp a ^ 2))
      * exp (a * s)

theorem dp (a s : ℝ) : HasDerivAt (fun s => exp (a * s)) (a * exp (a * s)) s := by
  have h := ((hasDerivAt_id s).const_mul a).exp
  simpa [mul_comm] using h
theorem dr (a s : ℝ) : HasDerivAt (fun s => exp (a * (1 - s))) (-(a * exp (a * (1 - s)))) s := by
  have h := (((hasDerivAt_id s).const_sub 1).const_mul a).exp
  simpa [mul_comm] using h
/-- Derivative of `(b s + c) exp(a(1-s)) + (d s + f) exp(a s)`. -/
theorem dgen (a b c d f s : ℝ) :
    HasDerivAt (fun s => (b * s + c) * exp (a * (1 - s)) + (d * s + f) * exp (a * s))
      ((b - a * (b * s + c)) * exp (a * (1 - s)) + (d + a * (d * s + f)) * exp (a * s)) s := by
  have hb : HasDerivAt (fun s : ℝ => b * s + c) b s := by
    simpa using ((hasDerivAt_id s).const_mul b).add_const c
  have hd : HasDerivAt (fun s : ℝ => d * s + f) d s := by
    simpa using ((hasDerivAt_id s).const_mul d).add_const f
  refine ((hb.mul (dr a s)).add (hd.mul (dp a s))).congr_deriv ?_
  ring

theorem S1_deriv (a s : ℝ) : HasDerivAt (S1 a) (a * S1 a s) s := dp a s
theorem S2_deriv (K a s : ℝ) :
    HasDerivAt (S2 K a) (a * (S2 K a s - K * S1 a (1 - s))) s := by
  have h := dgen a 0 (K / 2) 0 ((1 - K / 2) * exp a) s
  have e : S2 K a = fun s => (0 * s + K / 2) * exp (a * (1 - s))
      + (0 * s + (1 - K / 2) * exp a) * exp (a * s) := by funext t; simp only [S2]; ring
  rw [e]; refine h.congr_deriv ?_
  simp only [S1]; ring
theorem S3_deriv (K a s : ℝ) :
    HasDerivAt (S3 K a) (a * (S3 K a s - air2 K (S1 a) (S2 K a) s)) s := by
  have h := dgen a 0 ((K / 2 - K ^ 2 / 4) * exp a) (a * (K ^ 2 / 2 - K))
    (K / 2 + (1 - K + K ^ 2 / 4) * exp a ^ 2) s
  have e : S3 K a = fun s => (0 * s + (K / 2 - K ^ 2 / 4) * exp a) * exp (a * (1 - s))
      + (a * (K ^ 2 / 2 - K) * s + (K / 2 + (1 - K + K ^ 2 / 4) * exp a ^ 2)) * exp (a * s) := by
    funext t; simp only [S3]; ring
  rw [e]; refine h.congr_deriv ?_
  simp only [S1, S2, air1, air2, sub_sub_cancel]; ring
theorem S4_deriv (K a s : ℝ) :
    HasDerivAt (S4 K a) (a * (S4 K a s - air3 K (S1 a) (S2 K a) (S3 K a) (1 - s))) s := by
  have h := dgen a (a * (K ^ 2 / 2 - K ^ 3 / 4)) (K ^ 3 * a / 4 + K ^ 3 * exp a ^ 2 / 8 + K ^ 3 / 8
      - K ^ 2 * a / 2 - K ^ 2 * exp a ^ 2 / 2 - K ^ 2 / 4 + K * exp a ^ 2 / 2 + K / 2)
    (exp a * (a * (K ^ 2 - K - K ^ 3 / 4))) (exp a * (-K ^ 3 * a / 4 - K ^ 3 * exp a ^ 2 / 8 - K ^ 3 / 8
      + K ^ 2 * a + 3 * K ^ 2 * exp a ^ 2 / 4 - K * a - 3 * K * exp a ^ 2 / 2 + K / 2 + exp a ^ 2)) s
  refine (h.congr_of_eventuallyEq (Filter.Eventually.of_forall fun t => ?_)).congr_deriv ?_
  · simp only [S4]; ring
  · simp only [S4, S1, S2, S3, air1, air2, air3, sub_sub_cancel]; ring

/-- Two solutions of one row that agree where the row starts agree along the whole row. -/
theorem row_unique {a : ℝ} {f h g : ℝ → ℝ}
    (hf : ∀ s ∈ Icc (0:ℝ) 1, HasDerivWithinAt f (a * (f s - g s)) (Icc 0 1) s)
    (hh : ∀ s ∈ Icc (0:ℝ) 1, HasDerivWithinAt h (a * (h s - g s)) (Icc 0 1) s)
    (h0 : f 0 = h 0) : ∀ s ∈ Icc (0:ℝ) 1, f s = h s := by
  have hd : ∀ s ∈ Icc (0:ℝ) 1,
      HasDerivWithinAt (fun s => (f s - h s) * exp (-a * s)) 0 (Icc 0 1) s := by
    intro s hs
    refine (((hf s hs).sub (hh s hs)).mul (dp (-a) s).hasDerivWithinAt).congr_deriv ?_
    simp only [Pi.sub_apply]; ring
  intro s hs
  have hc := constant_of_derivWithin_zero (fun t ht => (hd t ht).differentiableWithinAt)
    (fun t ht => (hd t (Ico_subset_Icc_self ht)).derivWithin
      (uniqueDiffOn_Icc one_pos t (Ico_subset_Icc_self ht))) s hs
  simp only [h0, sub_self, zero_mul] at hc
  exact sub_eq_zero.mp ((mul_eq_zero.mp hc).resolve_right (exp_pos _).ne')

theorem mem_flip {s : ℝ} (hs : s ∈ Icc (0:ℝ) 1) : 1 - s ∈ Icc (0:ℝ) 1 :=
  ⟨by linarith [hs.2], by linarith [hs.1]⟩

theorem xi_eq (K R : ℝ) : S4 K (R * K) 1 = xi K R := by
  have h2 : exp (2 * K * R) = exp (R * K) ^ 2 := by rw [← exp_nat_mul]; congr 1; push_cast; ring
  have h4 : exp (4 * K * R) = exp (R * K) ^ 4 := by rw [← exp_nat_mul]; congr 1; push_cast; ring
  simp only [S4, xi, h2, h4, sub_self, mul_zero, exp_zero, mul_one]; ring

/-- **The tube fluid.** Whatever temperatures obey the heat balance, the tube inlet temperature is
`xi` times the tube outlet temperature. -/
theorem inlet_eq_xi_mul_outlet {K R : ℝ} {T1 T2 T3 T4 : ℝ → ℝ} (h : Exchanger K R T1 T2 T3 T4) :
    T4 1 = xi K R * T1 0 := by
  have z : (0:ℝ) ∈ Icc (0:ℝ) 1 := by simp
  have o : (1:ℝ) ∈ Icc (0:ℝ) 1 := by simp
  have e1 : ∀ s ∈ Icc (0:ℝ) 1, T1 s = T1 0 * S1 (R * K) s := by
    refine row_unique (g := fun _ => 0) h.row1 (fun s _ => ?_) (by simp [S1])
    exact ((S1_deriv (R * K) s).const_mul (T1 0)).hasDerivWithinAt.congr_deriv (by ring)
  have e2 : ∀ s ∈ Icc (0:ℝ) 1, T2 s = T1 0 * S2 K (R * K) s := by
    refine row_unique (g := fun s => air1 K T1 (1 - s)) h.row2 (fun s hs => ?_) ?_
    · refine ((S2_deriv K (R * K) s).const_mul (T1 0)).hasDerivWithinAt.congr_deriv ?_
      simp only [air1, e1 _ (mem_flip hs)]; ring
    · rw [h.join12, e1 1 o]; simp only [S1, S2, mul_zero, sub_zero, mul_one, exp_zero]; ring
  have a2 : ∀ x ∈ Icc (0:ℝ) 1, air2 K T1 T2 x = T1 0 * air2 K (S1 (R * K)) (S2 K (R * K)) x := by
    intro x hx; simp only [air2, air1, e1 x hx, e2 _ (mem_flip hx)]; ring
  have e3 : ∀ s ∈ Icc (0:ℝ) 1, T3 s = T1 0 * S3 K (R * K) s := by
    refine row_unique (g := fun s => air2 K T1 T2 s) h.row3 (fun s hs => ?_) ?_
    · refine ((S3_deriv K (R * K) s).const_mul (T1 0)).hasDerivWithinAt.congr_deriv ?_
      simp only [a2 s hs]; ring
    · rw [h.join23, e2 1 o]; simp only [S2, S3, mul_zero, sub_zero, sub_self, mul_one, zero_mul, exp_zero]; ring
  have e4 : ∀ s ∈ Icc (0:ℝ) 1, T4 s = T1 0 * S4 K (R * K) s := by
    refine row_unique (g := fun s => air3 K T1 T2 T3 (1 - s)) h.row4 (fun s hs => ?_) ?_
    · refine ((S4_deriv K (R * K) s).const_mul (T1 0)).hasDerivWithinAt.congr_deriv ?_
      simp only [air3, a2 _ (mem_flip hs), e3 _ (mem_flip hs)]; ring
    · rw [h.join34, e3 1 o]; simp only [S3, S4, mul_zero, sub_zero, sub_self, mul_one, zero_mul, exp_zero]; ring
  rw [e4 1 o, xi_eq, mul_comm]

/-- **The air.** The mean air outlet temperature over the tube inlet temperature is `(1 - 1/xi)/R`. -/
theorem effectiveness {K R : ℝ} {T1 T2 T3 T4 : ℝ → ℝ} (h : Exchanger K R T1 T2 T3 T4)
    (hR : R ≠ 0) (h0 : T1 0 ≠ 0) (hxi : xi K R ≠ 0) :
    (∫ x in (0:ℝ)..1, air4 K T1 T2 T3 T4 x) / T4 1 = (1 - 1 / xi K R) / R := by
  have c1 : ContinuousOn T1 (Icc 0 1) := fun s hs => (h.row1 s hs).continuousWithinAt
  have c2 : ContinuousOn T2 (Icc 0 1) := fun s hs => (h.row2 s hs).continuousWithinAt
  have c3 : ContinuousOn T3 (Icc 0 1) := fun s hs => (h.row3 s hs).continuousWithinAt
  have c4 : ContinuousOn T4 (Icc 0 1) := fun s hs => (h.row4 s hs).continuousWithinAt
  have flip : ContinuousOn (fun x : ℝ => 1 - x) (Icc 0 1) := by fun_prop
  have f2 := c2.comp flip (fun x hx => mem_flip hx)
  have f4 := c4.comp flip (fun x hx => mem_flip hx)
  have ca : ContinuousOn (air4 K T1 T2 T3 T4) (Icc 0 1) := by
    refine ContinuousOn.add (continuousOn_const.mul ?_) (continuousOn_const.mul f4)
    refine ContinuousOn.add (continuousOn_const.mul ?_) (continuousOn_const.mul c3)
    exact (continuousOn_const.mul (continuousOn_const.mul c1)).add (continuousOn_const.mul f2)
  have key : ∫ x in (0:ℝ)..1, R * air4 K T1 T2 T3 T4 x
      = (T1 1 - T2 (1 - 1) + T3 1 - T4 (1 - 1)) - (T1 0 - T2 (1 - 0) + T3 0 - T4 (1 - 0)) := by
    refine intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le zero_le_one
      (f := fun x => T1 x - T2 (1 - x) + T3 x - T4 (1 - x))
      (((c1.sub f2).add c3).sub f4) (fun x hx => ?_) ?_
    · have hx' := Ioo_subset_Icc_self hx
      have hy : 1 - x ∈ Ioo (0:ℝ) 1 := ⟨by linarith [hx.2], by linarith [hx.1]⟩
      have nx := Icc_mem_nhds hx.1 hx.2
      have ny := Icc_mem_nhds hy.1 hy.2
      have d1 := (h.row1 x hx').hasDerivAt nx
      have d3 := (h.row3 x hx').hasDerivAt nx
      have sub : HasDerivAt (fun x : ℝ => 1 - x) (-1) x := by
        simpa using (hasDerivAt_id x).const_sub 1
      have d2 := ((h.row2 _ (mem_flip hx')).hasDerivAt ny).comp x sub
      have d4 := ((h.row4 _ (mem_flip hx')).hasDerivAt ny).comp x sub
      refine (((d1.sub d2).add d3).sub d4).congr_deriv ?_
      simp only [air4, air3, air2, air1, sub_sub_cancel]; ring
    · exact (ContinuousOn.intervalIntegrable_of_Icc zero_le_one (continuousOn_const.mul ca))
  rw [intervalIntegral.integral_const_mul] at key
  have hT := inlet_eq_xi_mul_outlet h
  have hI : ∫ x in (0:ℝ)..1, air4 K T1 T2 T3 T4 x = (T4 1 - T1 0) / R := by
    rw [eq_div_iff hR, mul_comm, key]
    simp only [sub_self, sub_zero, h.join12, h.join23, h.join34]; ring
  rw [hI, hT]
  field_simp

/-- The heat balance has a solution, so the theorems above are not empty. -/
theorem exists_exchanger (K R : ℝ) : Exchanger K R (S1 (R * K)) (S2 K (R * K)) (S3 K (R * K)) (S4 K (R * K)) where
  row1 s _ := (S1_deriv (R * K) s).hasDerivWithinAt.congr_deriv (by ring)
  row2 s _ := (S2_deriv K (R * K) s).hasDerivWithinAt
  row3 s _ := (S3_deriv K (R * K) s).hasDerivWithinAt
  row4 s _ := (S4_deriv K (R * K) s).hasDerivWithinAt
  join12 := by simp only [S1, S2, mul_zero, sub_zero, mul_one, exp_zero]; ring
  join23 := by simp only [S2, S3, mul_zero, sub_zero, sub_self, mul_one, zero_mul, exp_zero]; ring
  join34 := by simp only [S3, S4, mul_zero, sub_zero, sub_self, mul_one, zero_mul, exp_zero]; ring

/-- `xi` is positive for a real exchanger, so `effectiveness` always applies to one. -/
theorem xi_pos {K R : ℝ} (hK0 : 0 < K) (hK1 : K < 1) (hR : 0 < R) : 0 < xi K R := by
  have ht : 0 ≤ 2 * K * R := by positivity
  have h4 : exp (4 * K * R) = exp (2 * K * R) ^ 2 := by
    rw [← exp_nat_mul]; congr 1; push_cast; ring
  have hE := quadratic_le_exp_of_nonneg ht
  have hE0 := exp_pos (2 * K * R)
  unfold xi; rw [h4]
  generalize exp (2 * K * R) = E at hE hE0
  obtain ⟨u, hu⟩ : ∃ u, u = 1 - K / 2 := ⟨_, rfl⟩
  obtain ⟨t, htd⟩ : ∃ t, t = 2 * K * R := ⟨_, rfl⟩
  have hu0 : 0 < u := by linarith
  have hu1 : u < 1 := by linarith
  have hKu : K = 2 - 2 * u := by linarith
  rw [← htd] at hE
  have hb : 0 < K - t * K * u + u ^ 2 * E := by
    have h1 : u ^ 2 * (1 + t + t ^ 2 / 2) ≤ u ^ 2 * E := mul_le_mul_of_nonneg_left hE (by positivity)
    have h2 : K - t * K * u + u ^ 2 * (1 + t + t ^ 2 / 2)
        = (u * t + (3 * u - 2)) ^ 2 / 2 + u * (4 - 7 / 2 * u) := by rw [hKu]; ring
    have h3 : 0 < u * (4 - 7 / 2 * u) := mul_pos hu0 (by linarith)
    have h4 := sq_nonneg (u * t + (3 * u - 2))
    linarith
  have hc : 0 < K / 2 * (1 - K / 2 + K ^ 2 / 4) := by
    have : 0 < 1 - K / 2 := by linarith
    positivity
  have e : K / 2 * (1 - K / 2 + K ^ 2 / 4) + K * (1 - K / 2) * (1 - 2 * R * K * (1 - K / 2)) * E
      + E ^ 2 * (1 - K / 2) ^ 3
      = K / 2 * (1 - K / 2 + K ^ 2 / 4) + u * E * (K - t * K * u + u ^ 2 * E) := by
    rw [htd, hu]; ring
  rw [e]
  have := mul_pos (mul_pos hu0 hE0) hb
  linarith

/-- **Four rows, four passes.** For any size `N > 0` and any heat capacity ratio `R > 0`, every
exchanger that obeys the heat balance has the corrected effectiveness. -/
theorem four_row_four_pass {N R : ℝ} {T1 T2 T3 T4 : ℝ → ℝ} (hN : 0 < N) (hR : 0 < R)
    (h : Exchanger (1 - exp (-N / 4)) R T1 T2 T3 T4) (h0 : T1 0 ≠ 0) :
    (∫ x in (0:ℝ)..1, air4 (1 - exp (-N / 4)) T1 T2 T3 T4 x) / T4 1
      = (1 - 1 / xi (1 - exp (-N / 4)) R) / R := by
  have h1 : exp (-N / 4) < 1 := by
    simpa using exp_lt_exp.mpr (show -N / 4 < 0 by linarith)
  exact effectiveness h hR.ne' h0
    (xi_pos (by linarith) (by linarith [exp_pos (-N / 4)]) hR).ne'

/-- How far the package formula is from the derived one, for every `K` and `R`. -/
theorem package_error (K R : ℝ) :
    xiPackage K R - xi K R
      = K * (1 - K / 2) * ((1 - exp (2 * K * R))
        + 15 / 8 * R * K * (1 - K / 2) * exp (2 * K * R)) := by
  unfold xi xiPackage; ring

/-- The two are not the same formula. -/
theorem package_ne : xiPackage (1 / 2) (1 / 5) ≠ xi (1 / 2) (1 / 5) := by
  intro h
  have e := package_error (1 / 2) (1 / 5)
  rw [h, sub_self] at e
  have hE : 2 * (1 / 2) * (1 / 5) + 1 ≤ exp (2 * (1 / 2) * (1 / 5) : ℝ) := add_one_le_exp _
  norm_num at e hE
  linarith

/-- **The package formula fails.** Here is an exchanger that obeys the heat balance and whose
effectiveness is not the one the package formula gives. -/
theorem package_counterexample : ∃ T1 T2 T3 T4 : ℝ → ℝ,
    Exchanger (1 / 2) (1 / 5) T1 T2 T3 T4 ∧ T1 0 ≠ 0 ∧
    (∫ x in (0:ℝ)..1, air4 (1 / 2) T1 T2 T3 T4 x) / T4 1
      ≠ (1 - 1 / xiPackage (1 / 2) (1 / 5)) / (1 / 5) := by
  have hE := exists_exchanger (1 / 2) (1 / 5)
  have h0 : S1 (1 / 5 * (1 / 2)) 0 ≠ 0 := (exp_pos _).ne'
  refine ⟨_, _, _, _, hE, h0, fun e => package_ne ?_⟩
  rw [effectiveness hE (by norm_num) h0
    (xi_pos (by norm_num) (by norm_num) (by norm_num)).ne'] at e
  have e' : (xi (1 / 2) (1 / 5))⁻¹ = (xiPackage (1 / 2) (1 / 5))⁻¹ := by
    have h5 := (div_left_inj' (show (1 / 5 : ℝ) ≠ 0 by norm_num)).mp e
    rw [← one_div, ← one_div]; exact sub_right_injective h5
  exact (inv_injective e').symm

end FourRowCooler
#print axioms FourRowCooler.four_row_four_pass
#print axioms FourRowCooler.package_ne
#print axioms FourRowCooler.package_counterexample
#print axioms FourRowCooler.exists_exchanger
