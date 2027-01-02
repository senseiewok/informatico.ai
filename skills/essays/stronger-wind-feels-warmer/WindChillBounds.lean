/-
WindChillBounds.lean — Zero-import Lean 4 bounds for Informatico.ai Essay ES.26
("The Formula Where Stronger Wind Feels Warmer", /essays/stronger-wind-feels-warmer/).

What this file checks:
1. Exact algebraic completion of the square for Siple & Passel's (1945) cooling factor
   K_SP(v) = 10 * sqrt(v) + 10.45 - v (scaled by 100 in u = sqrt(v)):
   - Unique global peak at u = 5 (v = 25 m/s = 90 km/h).
   - Strict decrease above 25 m/s (stronger wind yields less cooling / warmer wind chill).
   - Exact symmetry around u = 5 (9 m/s equals 49 m/s; 0 m/s equals 100 m/s).
   - Sign reversal past u = 11 (121 m/s) and calm inversion below the 4 mph reference.
2. Exact cross-multiplied bounds for the steady-state two-resistance series heat balance
   (R_t + R_ext) * (T_core - T_eq) = (R_t + R_0) * (T_core - T_a):
   - Exact calm identity at R_ext = R_0 (no step cliff at walking speed).
   - Ceiling T_eq <= T_a whenever wind lowers external resistance (0 < R_ext <= R_0).
   - Strict monotonicity: lower R_ext (faster wind) strictly lowers T_eq at every speed.
   - Strict finite floor set by positive facial tissue resistance R_t > 0.
   - Strict monotonicity in air temperature T_a.
3. NWS 2001 regression slope-flip check below 33 C skin temperature and SI dimension check
   for the three additive terms in Siple & Passel's expression.

What this file does NOT check:
- Real-valued Nusselt/Reynolds fluid-property correlations or air thermal conductivity tables;
  those are checked numerically in verify_essay_wind_chill.py against 2026 NOAA GHCNh data.
-/

namespace WindChillBounds

/-- Siple & Passel (1945) cooling factor K(v) = 10*sqrt(v) + 10.45 - v,
    scaled by 100 as a function of u = sqrt(v) in m^(1/2)/s^(1/2). -/
def kSipleScaled (u : Int) : Int :=
  1000 * u + 1045 - 100 * u * u

/-- Helper lemma: Expand (u - 5) * (u - 5) = u * u - 10 * u + 25. -/
private theorem expand_sub5_sq (u : Int) :
    (u - 5) * (u - 5) = u * u - 10 * u + 25 := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
  have h5u : u * 5 = 5 * u := Int.mul_comm u 5
  omega

/-- Theorem 1: Exact completion of the square: 100 * K(u^2) = 3545 - 100*(u - 5)^2. -/
theorem siple_complete_square (u : Int) :
    kSipleScaled u = 3545 - 100 * (u - 5) * (u - 5) := by
  unfold kSipleScaled
  rw [Int.mul_assoc 100 (u - 5) (u - 5), expand_sub5_sq u]
  rw [Int.mul_add, Int.mul_sub, Int.mul_assoc]
  have h1 : 100 * (10 * u) = 1000 * u := by omega
  have h2 : 100 * (u * u) = 100 * u * u := (Int.mul_assoc 100 u u).symm
  omega

/-- Helper lemma: Every integer square is nonnegative. -/
private theorem sq_nonneg_int (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hneg : 0 ≤ -x := by omega
    have hmul : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
    have heq : (-x) * (-x) = x * x := Int.neg_mul_neg x x
    omega

/-- Helper lemma: Strict monotonicity of squares on nonnegative integers. -/
private theorem sq_lt_sq_nonneg {a b : Int} (ha : 0 ≤ a) (hab : a < b) :
    a * a < b * b := by
  have h1 : 0 < b - a := by omega
  have h2 : 0 < b + a := by omega
  have hprod : 0 < (b - a) * (b + a) := Int.mul_pos h1 h2
  have hexp : (b - a) * (b + a) = b * b - a * a := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add]
    have hcomm : b * a = a * b := Int.mul_comm b a
    omega
  omega

/-- Helper lemma: Cancel positive left factor in `a * x <= a * y`. -/
private theorem le_of_mul_le_mul_left_pos {a x y : Int} (ha : 0 < a) (h : a * x ≤ a * y) :
    x ≤ y := by
  cases Int.le_total x y with
  | inl hle => exact hle
  | inr hge =>
    cases Int.lt_or_eq_of_le hge with
    | inl hlt =>
      have hstrict : a * y < a * x := Int.mul_lt_mul_of_pos_left hlt ha
      omega
    | inr heq => omega

/-- Helper lemma: Cancel positive left factor in `a * x < a * y`. -/
private theorem lt_of_mul_lt_mul_left_pos {a x y : Int} (ha : 0 < a) (h : a * x < a * y) :
    x < y := by
  cases Int.le_total y x with
  | inl hle =>
    have hmul : a * y ≤ a * x := Int.mul_le_mul_of_nonneg_left hle (by omega)
    omega
  | inr hge =>
    cases Int.lt_or_eq_of_le hge with
    | inl hlt => exact hlt
    | inr heq =>
      rw [heq] at h
      omega

/-- Helper lemma: Positive product with positive left factor forces positive right factor. -/
private theorem pos_of_mul_pos_left {a x : Int} (ha : 0 < a) (h : 0 < a * x) :
    0 < x := by
  have h0 : a * 0 < a * x := by simpa using h
  exact lt_of_mul_lt_mul_left_pos ha h0

/-- Theorem 2: Siple & Passel attains its global maximum at u = 5 (v = 25 m/s). -/
theorem siple_global_peak_at_25ms (u : Int) :
    kSipleScaled u ≤ kSipleScaled 5 := by
  have hsq : 0 ≤ (u - 5) * (u - 5) := sq_nonneg_int (u - 5)
  have h1 : kSipleScaled u = 3545 - 100 * (u - 5) * (u - 5) := siple_complete_square u
  have h5 : kSipleScaled 5 = 3545 := by decide
  have hmul : 0 ≤ 100 * (u - 5) * (u - 5) := by
    have : 100 * (u - 5) * (u - 5) = 100 * ((u - 5) * (u - 5)) := Int.mul_assoc 100 (u - 5) (u - 5)
    omega
  omega

/-- Theorem 3: Beyond 25 m/s (u >= 5), faster wind strictly decreases Siple & Passel cooling. -/
theorem siple_warms_above_25ms {u1 u2 : Int} (h5 : 5 ≤ u1) (hlt : u1 < u2) :
    kSipleScaled u2 < kSipleScaled u1 := by
  have hsq : (u1 - 5) * (u1 - 5) < (u2 - 5) * (u2 - 5) :=
    sq_lt_sq_nonneg (by omega) (by omega)
  have h1 : kSipleScaled u1 = 3545 - 100 * ((u1 - 5) * (u1 - 5)) := by
    rw [siple_complete_square, Int.mul_assoc]
  have h2 : kSipleScaled u2 = 3545 - 100 * ((u2 - 5) * (u2 - 5)) := by
    rw [siple_complete_square, Int.mul_assoc]
  omega

/-- Theorem 4: Exact parabolic symmetry around u = 5 (25 m/s). -/
theorem siple_symmetry (d : Int) :
    kSipleScaled (5 + d) = kSipleScaled (5 - d) := by
  rw [siple_complete_square (5 + d), siple_complete_square (5 - d)]
  have h1 : 5 + d - 5 = d := by omega
  have h2 : 5 - d - 5 = -d := by omega
  rw [h1, h2]
  have hneg : 100 * (-d) * (-d) = 100 * d * d := by
    rw [Int.mul_assoc, Int.mul_assoc, Int.neg_mul_neg]
  omega

/-- Theorem 5: A 9 m/s breeze (u = 3) and a 49 m/s hurricane wind (u = 7) get identical Siple cooling;
    and dead calm (u = 0) equals 100 m/s (u = 10). -/
theorem siple_breeze_equals_hurricane_and_calm_equals_100ms :
    kSipleScaled 3 = kSipleScaled 7 ∧ kSipleScaled 0 = kSipleScaled 10 := by
  decide

/-- Theorem 6: Past u = 11 (121 m/s), Siple & Passel cooling turns negative (predicting heating);
    at calm u = 0, cooling (10.45) falls strictly below the 4 mph reference (22.03). -/
theorem siple_sign_flip_and_calm_inversion :
    kSipleScaled 11 < 0 ∧ kSipleScaled 0 < 2203 := by
  decide

/-- Steady-state two-resistance series heat-transfer balance (cross-multiplied, integer scaled):
    (Rt + Rext) * (Tcore - Teq) = (Rt + R0) * (Tcore - Ta)
    with Rt > 0 (facial tissue resistance), R0 > 0 (calm-walk external resistance),
    Rext > 0 (windy external resistance). -/
def TwoResBalance (Rt R0 Rext Tcore Ta Teq : Int) : Prop :=
  (Rt + Rext) * (Tcore - Teq) = (Rt + R0) * (Tcore - Ta)

/-- Theorem 7: At calm wind (Rext = R0), the two-resistance equivalent temperature equals air temperature. -/
theorem two_res_calm_identity
    {Rt R0 Tcore Ta Teq : Int}
    (hRt : 0 < Rt) (hR0 : 0 < R0)
    (hbal : TwoResBalance Rt R0 R0 Tcore Ta Teq) :
    Teq = Ta := by
  unfold TwoResBalance at hbal
  have hpos : 0 < Rt + R0 := by omega
  have hdiff : (Rt + R0) * ((Tcore - Teq) - (Tcore - Ta)) = 0 := by
    rw [Int.mul_sub]
    omega
  have hzero : (Tcore - Teq) - (Tcore - Ta) = 0 := by
    cases Int.mul_eq_zero.mp hdiff with
    | inl h => omega
    | inr h => exact h
  omega

/-- Theorem 8: Cooling ceiling — whenever wind lowers external resistance (0 < Rext <= R0)
    in air cooler than body core (Ta < Tcore), Teq <= Ta (never warmer than the air). -/
theorem two_res_never_warmer_than_air
    {Rt R0 Rext Tcore Ta Teq : Int}
    (hRt : 0 < Rt) (hRext : 0 < Rext) (hle : Rext ≤ R0) (hcold : Ta < Tcore)
    (hbal : TwoResBalance Rt R0 Rext Tcore Ta Teq) :
    Teq ≤ Ta := by
  unfold TwoResBalance at hbal
  have hrle : Rt + Rext ≤ Rt + R0 := by omega
  have hprod : (Rt + Rext) * (Tcore - Ta) ≤ (Rt + R0) * (Tcore - Ta) :=
    Int.mul_le_mul_of_nonneg_right hrle (by omega)
  have hcomp : (Rt + Rext) * (Tcore - Ta) ≤ (Rt + Rext) * (Tcore - Teq) := by omega
  have hgap : Tcore - Ta ≤ Tcore - Teq := le_of_mul_le_mul_left_pos (by omega) hcomp
  omega

/-- Theorem 9: Strict wind monotonicity — if faster wind reduces external resistance (0 < R2 < R1)
    in air cooler than core (Ta < Tcore), the equivalent temperature strictly drops (Teq2 < Teq1). -/
theorem two_res_faster_wind_cools_more {Rt R0 R1 R2 Tcore Ta Teq1 Teq2 : Int}
    (hRt : 0 < Rt) (hR0 : 0 < R0) (hR2 : 0 < R2) (hRlt : R2 < R1) (hcold : Ta < Tcore)
    (hbal1 : TwoResBalance Rt R0 R1 Tcore Ta Teq1)
    (hbal2 : TwoResBalance Rt R0 R2 Tcore Ta Teq2) :
    Teq2 < Teq1 := by
  unfold TwoResBalance at hbal1 hbal2
  have hrhs_pos : 0 < (Rt + R0) * (Tcore - Ta) := Int.mul_pos (by omega) (by omega)
  have hlhs1_pos : 0 < (Rt + R1) * (Tcore - Teq1) := by omega
  have hgap1_pos : 0 < Tcore - Teq1 := pos_of_mul_pos_left (by omega) hlhs1_pos
  have hstrict : (Rt + R2) * (Tcore - Teq1) < (Rt + R1) * (Tcore - Teq1) :=
    Int.mul_lt_mul_of_pos_right (by omega) hgap1_pos
  have hcmp : (Rt + R2) * (Tcore - Teq1) < (Rt + R2) * (Tcore - Teq2) := by omega
  have hgap : Tcore - Teq1 < Tcore - Teq2 := lt_of_mul_lt_mul_left_pos (by omega) hcmp
  omega

/-- Theorem 10: Finite tissue-resistance floor — because facial tissue resistance Rt > 0 sits in
    series with Rext > 0, wind chill depression (Tcore - Teq) stays strictly bounded above by
    ((Rt + R0) / Rt) * (Tcore - Ta) at every wind speed. -/
theorem two_res_tissue_resistance_floor
    {Rt R0 Rext Tcore Ta Teq : Int}
    (hRt : 0 < Rt) (hR0 : 0 < R0) (hRext : 0 < Rext) (hcold : Ta < Tcore)
    (hbal : TwoResBalance Rt R0 Rext Tcore Ta Teq) :
    Rt * (Tcore - Teq) < (Rt + R0) * (Tcore - Ta) := by
  unfold TwoResBalance at hbal
  have hrhs_pos : 0 < (Rt + R0) * (Tcore - Ta) := Int.mul_pos (by omega) (by omega)
  have hlhs_pos : 0 < (Rt + Rext) * (Tcore - Teq) := by omega
  have hgap_pos : 0 < Tcore - Teq := pos_of_mul_pos_left (by omega) hlhs_pos
  have hlt : Rt * (Tcore - Teq) < (Rt + Rext) * (Tcore - Teq) :=
    Int.mul_lt_mul_of_pos_right (by omega) hgap_pos
  omega

/-- Theorem 11: Colder air at fixed wind strictly lowers equivalent temperature. -/
theorem two_res_colder_air_cools_more
    {Rt R0 Rext Tcore Ta1 Ta2 Teq1 Teq2 : Int}
    (hRt : 0 < Rt) (hR0 : 0 < R0) (hRext : 0 < Rext) (hlt : Ta2 < Ta1)
    (hbal1 : TwoResBalance Rt R0 Rext Tcore Ta1 Teq1)
    (hbal2 : TwoResBalance Rt R0 Rext Tcore Ta2 Teq2) :
    Teq2 < Teq1 := by
  unfold TwoResBalance at hbal1 hbal2
  have hgap : Tcore - Ta1 < Tcore - Ta2 := by omega
  have hrhs : (Rt + R0) * (Tcore - Ta1) < (Rt + R0) * (Tcore - Ta2) :=
    Int.mul_lt_mul_of_pos_left hgap (by omega)
  have hlhs : (Rt + Rext) * (Tcore - Teq1) < (Rt + Rext) * (Tcore - Teq2) := by omega
  have hlt_gap : Tcore - Teq1 < Tcore - Teq2 := lt_of_mul_lt_mul_left_pos (by omega) hlhs
  omega

/-- Theorem 12: In the 2001 NWS/EC regression 13.12 + 0.6215*T + (0.3965*T - 11.37)*V^0.16,
    the wind coefficient flips positive past 28.68 C (first integer T = 29 C, below 33 C skin temperature),
    and at V = 0 the unclamped output rises strictly above T for every integer air temperature T <= 34 C. -/
theorem nws_regression_boundary_traps (T : Int) (hcap : T ≤ 34) :
    (3965 * 29 > 113700) ∧ (131200 + 6215 * T > 10000 * T) := by
  omega

/-- SI velocity exponents scaled by 2: (2 * length_exp, 2 * time_exp). -/
structure VelDim where
  len2 : Int
  time2 : Int
  deriving DecidableEq

/-- Theorem 13: The three additive terms in Siple & Passel (10*sqrt(v), 10.45, -v) carry
    three pairwise distinct velocity dimensions unless hidden dimensional constants are carried. -/
theorem siple_terms_distinct_velocity_dimensions :
    let dSqrtV : VelDim := ⟨1, -1⟩
    let dConst : VelDim := ⟨0, 0⟩
    let dV     : VelDim := ⟨2, -2⟩
    dSqrtV ≠ dConst ∧ dSqrtV ≠ dV ∧ dConst ≠ dV := by
  decide

end WindChillBounds
