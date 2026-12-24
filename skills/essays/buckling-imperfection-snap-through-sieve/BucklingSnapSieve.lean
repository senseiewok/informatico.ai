/-
Copyright (c) 2026 Informatico.ai Cross-Scale Essays (ES.19).
License: MIT
Companion Formal Specification: Cross-Scale Essay ES.19 (`buckling-imperfection-snap-through-sieve`)
Core Lean 4 (zero external imports; compiles in pure Lean 4 Prelude).

Epistemic Boundary & Scope (`does_not_cover` — Mandatory, Read Alongside Essay ES.19):
  BucklingSnapSieve.lean checks ONLY discrete integer algebraic identities, cleared-denominator
  rational bounds, and exact ring identities in `Z[sqrt(3)]` (`ZSqrt3`, `DERIVED, NOT MEASURED`)
  for idealized elastic stability normal forms:
    (1) SI base-dimension exponent homogeneity for flexural rigidity `E * I = M * L^3 / T^2`,
        Euler critical load `P_E = E * I / L^2 = M * L / T^2`, dimensionless load ratio `P / P_E = 1`,
        and dimensionless potential energy ratio;
    (2) Euler inverse-square length law: doubling length (`2 * L`) multiplies `(K * L)^2` by 4
        (cutting elastic buckling load to 1/4), and changing supports from clamped-clamped
        (`K = 1/2`, scaled `1`) to free cantilever (`K = 2`, scaled `4`) produces an exact 16x span;
    (3) Empirical Rankine-Gordon harmonic interaction `P_RG = P_y * P_E / (P_y + P_E)`:
        commutativity, strict ceiling below both `P_y` and `P_E` for `P_y, P_E > 0`, exact 1/2
        crossover factor when `P_E = P_y`, and exact rational benchmarks `(1,1)->1/2`,
        `(1,4)->4/5`, `(1,1/4)->1/5`;
    (4) Koiter symmetric subcritical pitchfork fold identity (`V_sym = (1/2)(1-lam)w^2 - (a/4)w^4 - lam*xi*w`):
        from `1 - lam = 3*a*w^2` and `lam*xi = 2*a*w^3` (cleared denominators), proves
        `4 * (1 - lam)^3 = 27 * a * (lam * xi)^2` identically over `Int`;
    (5) Koiter symmetric canonical rational knockdown witnesses at `a = 1`:
        `w_c = 1/6 -> (lam_c = 11/12, xi = 1/99)`, `w_c = 1/4 -> (13/16, 1/26)`,
        `w_c = 1/3 -> (2/3, 1/9)`, `w_c = 1/2 -> (1/4, 1/1)`;
    (6) Koiter asymmetric quadratic fold identity (`V_asym = (1/2)(1-lam)w^2 - (c3/3)w^3 - lam*xi*w`,
        `xi > 0` softening direction): from `1 - lam = 2*c3*w` and `lam*xi = c3*w^2`, proves
        `(1 - lam)^2 = 4 * c3 * (lam * xi)` and canonical witnesses `w_c = 1/10 -> (4/5, 1/80)`
        and `w_c = 1/4 -> (1/2, 1/8)`;
    (7) Supercritical pitchfork buckled-branch stability (`V_sup = (1/2)(1-lam)w^2 + (b/4)w^4`, `b > 0`):
        under the explicit buckled equilibrium hypothesis `lam - 1 = b * w^2`, proves
        second derivative `(1 - lam) + 3 * b * w^2 = 2 * b * w^2 > 0` for every `w != 0`;
    (8) Shallow two-bar von Mises truss cubic equilibrium `q(u) = u*(u - 1)*(u - 2)`:
        exact roots at `u = 0, 1, 2`, odd antisymmetry `q(2 - u) = -q(u)`, double-well barrier
        `4 * U(1) = 1` vs `U(0) = U(2) = 0`, and stiffness sign flip from `q'(1/3) = +1/3 > 0`
        (stable) to `q'(1/2) = -1/4 < 0` (past the snap-through limit point);
    (9) Exact algebraic snap-through limit point, landing factorization, and 3/4 energy release
        encoded non-vacuously in the pure-Prelude ring `ZSqrt3` (`a + b*sqrt(3)`) at the nonzero
        witness `s = ofInt 3`, `d = sqrt3` (`3 * d^2 = s^2`, `s != 0`, representing `d/s = 1/sqrt(3)`):
        proves `27 * q_snap^2 = 4 * s^6`, exact cubic factorization
        `q_scaled(u) - q_snap = (u - (s - d))^2 * (u - (s + 2*d))` for all `u : ZSqrt3`,
        and direct potential-difference kinetic energy release
        `4 * DeltaPi = 4 * (q_snap * D + U(u_*) - U(u_land)) = 3 * s^4` (`DeltaPi = 2/3 + 1/12 = 3/4`).
  What this file does NOT cover: real-number completeness, finite-angle trigonometric truss
  geometry, 2D Newton-Raphson convergence, plasticity, local flange buckling, residual stresses,
  multi-mode 3D shell imperfections, building codes, or structural design certification.
-/

namespace Informatico.Essays.ES19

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

def Mass        : SIDim := { m := 1 }
def Length      : SIDim := { l := 1 }
def Time        : SIDim := { t := 1 }
def Force       : SIDim := sub (add Mass Length) (smul 2 Time)
def Stress      : SIDim := sub Force (smul 2 Length)
def SecondMom   : SIDim := smul 4 Length
def FlexRigid   : SIDim := add Stress SecondMom
def EulerLoad   : SIDim := sub FlexRigid (smul 2 Length)
def Energy      : SIDim := add Force Length

/-- Theorem 1 (`si_buckling_homogeneity`):
    Flexural rigidity `E * I` has exponents `M * L^3 / T^2`, Euler load `E * I / L^2` matches
    `Force = M * L / T^2`, dimensionless load ratio `P / P_E` is `zero`, and `Force * Length`
    matches `Energy = M * L^2 / T^2`. -/
theorem si_buckling_homogeneity :
    FlexRigid = { m := 1, l := 3, t := -2 } ∧
    EulerLoad = Force ∧
    sub Force EulerLoad = zero ∧
    Energy = { m := 1, l := 2, t := -2 } := by
  refine ⟨rfl, rfl, rfl, rfl⟩

end SIDim

/-- Theorem 2 (`euler_length_doubling_and_boundary_span`):
    Doubling length multiplies `(k * L)^2` by 4 (cutting elastic buckling load to 1/4, not 1/2),
    and comparing clamped-clamped (`2*K = 1`) against free cantilever (`2*K = 4`) yields an exact
    16x span in elastic critical load on the identical prismatic bar. -/
theorem euler_length_doubling_and_boundary_span (k L : Int) :
    (k * (2 * L)) * (k * (2 * L)) = 4 * ((k * L) * (k * L)) ∧
    ((4 * L) * (4 * L)) = 16 * ((1 * L) * (1 * L)) := by
  constructor
  · calc
      (k * (2 * L)) * (k * (2 * L))
          = (2 * (k * L)) * (2 * (k * L)) := by
              have h : k * (2 * L) = 2 * (k * L) := by
                rw [← Int.mul_assoc, Int.mul_comm k 2, Int.mul_assoc]
              rw [h]
      _ = 2 * ((k * L) * (2 * (k * L))) := Int.mul_assoc 2 (k * L) (2 * (k * L))
      _ = 2 * (2 * ((k * L) * (k * L))) := by
              have h : (k * L) * (2 * (k * L)) = 2 * ((k * L) * (k * L)) := by
                rw [← Int.mul_assoc, Int.mul_comm (k * L) 2, Int.mul_assoc]
              rw [h]
      _ = 4 * ((k * L) * (k * L)) := by omega
  · calc
      (4 * L) * (4 * L) = 4 * (L * (4 * L)) := Int.mul_assoc 4 L (4 * L)
      _ = 4 * (4 * (L * L)) := by
            have h : L * (4 * L) = 4 * (L * L) := by
              rw [← Int.mul_assoc, Int.mul_comm L 4, Int.mul_assoc]
            rw [h]
      _ = 16 * (L * L) := by omega
      _ = 16 * ((1 * L) * (1 * L)) := by simp

/-- Theorem 3 (`rankine_gordon_strictly_below_both`):
    For positive squash load `py` and Euler load `pe`, the empirical Rankine-Gordon harmonic bound
    `P_RG = py * pe / (py + pe)` lies strictly below both `py` and `pe` (cleared denominators),
    and is symmetric in `(py, pe)`. -/
theorem rankine_gordon_strictly_below_both (py pe : Int) (hy : 0 < py) (he : 0 < pe) :
    py * pe < py * (py + pe) ∧
    py * pe < pe * (py + pe) ∧
    py * pe = pe * py ∧
    py + pe = pe + py := by
  have h1 : py * (py + pe) = py * py + py * pe := Int.mul_add py py pe
  have h2 : pe * (py + pe) = pe * py + pe * pe := Int.mul_add pe py pe
  have hpy2 : 0 < py * py := Int.mul_pos hy hy
  have hpe2 : 0 < pe * pe := Int.mul_pos he he
  have hc : py * pe = pe * py := Int.mul_comm py pe
  refine ⟨?_, ?_, hc, Int.add_comm py pe⟩
  · omega
  · omega

/-- Theorem 4 (`rankine_gordon_crossover_and_benchmarks`):
    At crossover `pe = py`, `2 * (py * pe) = py * (py + pe)` (`P_RG = (1/2) * P_y`, half the naive
    `min(P_y, P_E)` cap). Concrete cleared-denominator benchmarks: `(1, 1) -> 1/2`, `(1, 4) -> 4/5`,
    and scaled `(4, 1) -> 4/5` (i.e. `(P_y = 1, P_E = 1/4) -> 1/5`). -/
theorem rankine_gordon_crossover_and_benchmarks (py : Int) :
    2 * (py * py) = py * (py + py) ∧
    (1 : Int) * 1 * 2 = 1 * (1 + 1) ∧
    (1 : Int) * 4 * 5 = 4 * (1 + 4) ∧
    (4 : Int) * 1 * 5 = 4 * (4 + 1) := by
  refine ⟨?_, by decide, by decide, by decide⟩
  rw [Int.mul_add]
  omega

/-- Helper: `(x * y)^2 = x^2 * y^2` over `Int`. -/
private theorem int_mul_sq (x y : Int) : (x * y) * (x * y) = (x * x) * (y * y) := by
  calc
    (x * y) * (x * y) = x * (y * (x * y)) := Int.mul_assoc x y (x * y)
    _ = x * ((y * x) * y) := by rw [Int.mul_assoc y x y]
    _ = x * ((x * y) * y) := by rw [Int.mul_comm y x]
    _ = x * (x * (y * y)) := by rw [Int.mul_assoc x y y]
    _ = (x * x) * (y * y) := (Int.mul_assoc x x (y * y)).symm

/-- Helper: `(x * y)^3 = x^3 * y^3` over `Int`. -/
private theorem int_mul_cube (x y : Int) :
    (x * y) * (x * y) * (x * y) = (x * x * x) * (y * y * y) := by
  rw [int_mul_sq]
  calc
    (x * x) * (y * y) * (x * y)
        = (x * x) * ((y * y) * (x * y)) := Int.mul_assoc (x * x) (y * y) (x * y)
    _ = (x * x) * (((y * y) * x) * y) := by rw [Int.mul_assoc (y * y) x y]
    _ = (x * x) * ((x * (y * y)) * y) := by rw [Int.mul_comm (y * y) x]
    _ = (x * x) * (x * ((y * y) * y)) := by rw [Int.mul_assoc x (y * y) y]
    _ = ((x * x) * x) * ((y * y) * y) := (Int.mul_assoc (x * x) x ((y * y) * y)).symm

/-- Theorem 5 (`koiter_symmetric_fold_identity`):
    In the subcritical symmetric pitchfork normal form `V_sym(w) = (1/2)(1 - lam)w^2 - (a/4)w^4 - lam*xi*w`,
    at any fold point satisfying `gap = 3 * a * w^2` (`gap = 1 - lam`) and `imp = 2 * a * w^3`
    (`imp = lam * xi`), eliminating `w` yields the exact polynomial knockdown identity
    `4 * gap^3 = 27 * a * imp^2` (the Koiter 2/3-power law). -/
theorem koiter_symmetric_fold_identity (a w gap imp : Int)
    (hgap : gap = 3 * a * (w * w)) (himp : imp = 2 * a * (w * w * w)) :
    4 * (gap * gap * gap) = 27 * a * (imp * imp) := by
  rw [hgap, himp]
  have hw6 : (w * w) * (w * w) * (w * w) = (w * w * w) * (w * w * w) := by
    calc
      (w * w) * (w * w) * (w * w)
          = ((w * w) * w) * w * (w * w) := by rw [← Int.mul_assoc (w * w) w w]
      _ = (w * w * w) * (w * (w * w)) := Int.mul_assoc (w * w * w) w (w * w)
      _ = (w * w * w) * (w * w * w) := by rw [← Int.mul_assoc w w w]
  have hL : (3 * a * (w * w)) * (3 * a * (w * w)) * (3 * a * (w * w)) =
      (27 * (a * a * a)) * ((w * w) * (w * w) * (w * w)) := by
    rw [int_mul_cube (3 * a) (w * w), int_mul_cube 3 a]
    have h27 : (3 : Int) * 3 * 3 = 27 := by decide
    rw [h27]
  have hR : (2 * a * (w * w * w)) * (2 * a * (w * w * w)) =
      (4 * (a * a)) * ((w * w * w) * (w * w * w)) := by
    rw [int_mul_sq (2 * a) (w * w * w), int_mul_sq 2 a]
    have h4 : (2 : Int) * 2 = 4 := by decide
    rw [h4]
  rw [hL, hR, hw6]
  calc
    4 * (27 * (a * a * a) * ((w * w * w) * (w * w * w)))
        = (4 * (27 * (a * a * a))) * ((w * w * w) * (w * w * w)) :=
            (Int.mul_assoc 4 (27 * (a * a * a)) _).symm
    _ = (27 * a * (4 * (a * a))) * ((w * w * w) * (w * w * w)) := by
          have hc : 4 * (27 * (a * a * a)) = 27 * a * (4 * (a * a)) := by
            calc
              4 * (27 * (a * a * a)) = 108 * (a * (a * a)) := by
                rw [Int.mul_assoc a a a]; omega
              _ = (27 * 4) * (a * (a * a)) := by rfl
              _ = 27 * (4 * (a * (a * a))) := Int.mul_assoc 27 4 (a * (a * a))
              _ = 27 * (a * (4 * (a * a))) := by
                    have h : 4 * (a * (a * a)) = a * (4 * (a * a)) := by
                      rw [← Int.mul_assoc, Int.mul_comm 4 a, Int.mul_assoc]
                    rw [h]
              _ = 27 * a * (4 * (a * a)) := (Int.mul_assoc 27 a (4 * (a * a))).symm
          rw [hc]
    _ = 27 * a * (4 * (a * a) * ((w * w * w) * (w * w * w))) :=
          Int.mul_assoc (27 * a) (4 * (a * a)) _

/-- Theorem 6 (`koiter_symmetric_rational_witnesses`):
    Cleared-denominator verification of the four canonical `a = 1` symmetric Koiter knockdown points
    satisfying `4 * (1 - lam_c)^3 = 27 * (lam_c * xi)^2`:
      - `w_c = 1/6`: `lam_c = 11/12`, `xi = 1/99` (`gap = 1/12`, `lam_c * xi = 1/108`)
      - `w_c = 1/4`: `lam_c = 13/16`, `xi = 1/26` (`gap = 3/16`, `lam_c * xi = 1/32`)
      - `w_c = 1/3`: `lam_c = 2/3`,   `xi = 1/9`  (`gap = 1/3`,  `lam_c * xi = 2/27`)
      - `w_c = 1/2`: `lam_c = 1/4`,   `xi = 1/1`  (`gap = 3/4`,  `lam_c * xi = 1/4`). -/
theorem koiter_symmetric_rational_witnesses :
    (4 : Int) * (1 * 1 * 1) * (108 * 108) = 27 * (1 * 1) * (12 * 12 * 12) ∧
    (11 : Int) * 1 * 108 = 1 * (12 * 99) ∧
    (4 : Int) * (3 * 3 * 3) * (32 * 32) = 27 * (1 * 1) * (16 * 16 * 16) ∧
    (13 : Int) * 1 * 32 = 1 * (16 * 26) ∧
    (4 : Int) * (1 * 1 * 1) * (27 * 27) = 27 * (2 * 2) * (3 * 3 * 3) ∧
    (2 : Int) * 1 * 27 = 2 * (3 * 9) ∧
    (4 : Int) * (3 * 3 * 3) * (4 * 4) = 27 * (1 * 1) * (4 * 4 * 4) := by
  decide

/-- Theorem 7 (`koiter_asymmetric_fold_identity`):
    In the asymmetric quadratic normal form `V_asym(w) = (1/2)(1 - lam)w^2 - (c3/3)w^3 - lam*xi*w`
    (for the softening direction `xi > 0`), at any fold point `gap = 2 * c3 * w` (`gap = 1 - lam`)
    and `imp = c3 * w^2` (`imp = lam * xi`), eliminating `w` proves `gap^2 = 4 * c3 * imp`
    (the Koiter 1/2-power law) together with canonical `c3 = 1` witnesses `(4/5, 1/80)` and `(1/2, 1/8)`. -/
theorem koiter_asymmetric_fold_identity (c3 w gap imp : Int)
    (hgap : gap = 2 * c3 * w) (himp : imp = c3 * (w * w)) :
    gap * gap = 4 * c3 * imp ∧
    ((1 : Int) * 1 * (100 * 100) = 4 * 1 * (1 * 1) * (5 * 5) * 100) ∧
    ((1 : Int) * 1 * 16 = 4 * 1 * 1 * 4) := by
  refine ⟨?_, by decide, by decide⟩
  rw [hgap, himp, int_mul_sq (2 * c3) w, int_mul_sq 2 c3]
  have h4 : (2 : Int) * 2 = 4 := by decide
  rw [h4]
  calc
    4 * (c3 * c3) * (w * w)
        = (4 * c3 * c3) * (w * w) := by rw [Int.mul_assoc 4 c3 c3]
    _ = 4 * c3 * (c3 * (w * w)) := Int.mul_assoc (4 * c3) c3 (w * w)

/-- Theorem 8 (`koiter_asymmetric_witnesses_exact`):
    Cleared-denominator check of `c3 = 1` asymmetric fold points:
    `w_c = 1/10 -> lam_c = 4/5, xi = 1/80` (`(1/5)^2 = 4 * (4/5) * (1/80) = 1/25`)
    and `w_c = 1/4 -> lam_c = 1/2, xi = 1/8` (`(1/2)^2 = 4 * (1/2) * (1/8) = 1/4`). -/
theorem koiter_asymmetric_witnesses_exact :
    (1 : Int) * 1 * (5 * 80) = 4 * (4 * 1) * (5 * 5) ∧
    (1 : Int) * 1 * (2 * 8) = 4 * (1 * 1) * (2 * 2) := by
  decide

/-- Theorem 9 (`supercritical_buckled_branch_positive_stiffness`):
    In the supercritical pitchfork `V_sup(w) = (1/2)(1 - lam)w^2 + (b/4)w^4` (`b > 0`),
    under the explicit buckled equilibrium branch hypothesis `lam - 1 = b * w^2`, the curvature
    `(1 - lam) + 3 * b * w^2` equals `2 * b * w^2` and is strictly positive for every `w != 0`
    (stable post-buckling, zero fold knockdown). -/
theorem supercritical_buckled_branch_positive_stiffness (b w lam : Int)
    (hb : 0 < b) (hw : w ≠ 0) (hbranch : lam - 1 = b * (w * w)) :
    (1 - lam) + 3 * (b * (w * w)) = 2 * (b * (w * w)) ∧
    0 < (1 - lam) + 3 * (b * (w * w)) := by
  have heq : (1 - lam) + 3 * (b * (w * w)) = 2 * (b * (w * w)) := by omega
  have hw2 : 0 < w * w := by
    cases Int.lt_trichotomy w 0 with
    | inl hneg =>
        have hpos : 0 < -w := by omega
        have hmul : 0 < (-w) * (-w) := Int.mul_pos hpos hpos
        rw [Int.neg_mul_neg] at hmul
        exact hmul
    | inr hrest =>
        cases hrest with
        | inl hzero => exact False.elim (hw hzero)
        | inr hpos => exact Int.mul_pos hpos hpos
  have hbw2 : 0 < b * (w * w) := Int.mul_pos hb hw2
  refine ⟨heq, ?_⟩
  omega

/-- Shallow two-bar von Mises truss cubic equilibrium `q(u) = u * (u - 1) * (u - 2)`. -/
def misesQ (u : Int) : Int := u * (u - 1) * (u - 2)

/-- Scaled strain energy `4 * U(u) = u^2 * (u - 2)^2` (eliminating the `1/4` denominator). -/
def misesFourU (u : Int) : Int := (u * u) * ((u - 2) * (u - 2))

/-- Theorem 10 (`mises_arch_roots_antisymmetry_and_barrier`):
    For the shallow two-bar von Mises truss `q(u) = u(u-1)(u-2)`:
    - exact equilibrium roots at `u = 0` (undeformed), `u = 1` (flat unstable), `u = 2` (inverted);
    - exact odd antisymmetry `q(2 - u) = -q(u)` around the flat state `u = 1`;
    - exact double-well barrier `4 * U(1) = 1` (`U(1) = 1/4`) vs. `U(0) = U(2) = 0`. -/
theorem mises_arch_roots_antisymmetry_and_barrier (u : Int) :
    misesQ 0 = 0 ∧ misesQ 1 = 0 ∧ misesQ 2 = 0 ∧
    misesQ (2 - u) = -misesQ u ∧
    misesFourU 0 = 0 ∧ misesFourU 1 = 1 ∧ misesFourU 2 = 0 := by
  refine ⟨by decide, by decide, by decide, ?_, by decide, by decide, by decide⟩
  unfold misesQ
  have h1 : (2 - u) - 1 = -(u - 1) := by omega
  have h2 : (2 - u) - 2 = -u := by omega
  have h3 : 2 - u = -(u - 2) := by omega
  rw [h1, h2, h3, Int.neg_mul_neg]
  calc
    (u - 2) * (u - 1) * (-u) = -((u - 2) * (u - 1) * u) := Int.mul_neg _ u
    _ = -(u * (u - 1) * (u - 2)) := by
          have hc : (u - 2) * (u - 1) * u = u * (u - 1) * (u - 2) := by
            calc
              (u - 2) * (u - 1) * u = u * ((u - 2) * (u - 1)) := Int.mul_comm _ u
              _ = u * ((u - 1) * (u - 2)) := by rw [Int.mul_comm (u - 2) (u - 1)]
              _ = u * (u - 1) * (u - 2) := (Int.mul_assoc u (u - 1) (u - 2)).symm
          rw [hc]

/-- Theorem 11 (`mises_arch_stiffness_sign_flip_benchmarks`):
    Exact rational pre-snap vs. post-snap stiffness `q'(u) = 3 * (u - 1)^2 - 1` benchmarks:
    - at `u = 1/3` (scaled `3`): `q(1/3) = 10/27`, `q'(1/3) = +1/3 > 0` (stable);
    - at `u = 1/2` (scaled `2`): `q(1/2) = 3/8`,   `q'(1/2) = -1/4 < 0` (unstable past snap limit). -/
theorem mises_arch_stiffness_sign_flip_benchmarks :
    ((1 : Int) * (1 - 3) * (1 - 6) = 10) ∧
    ((3 : Int) * 3 * 3 = 27) ∧
    ((3 : Int) * (1 - 3) * (1 - 3) - 3 * 3 = 3) ∧
    ((1 : Int) * (1 - 2) * (1 - 4) = 3) ∧
    ((2 : Int) * 2 * 2 = 8) ∧
    ((3 : Int) * (1 - 2) * (1 - 2) - 2 * 2 = -1) := by
  decide

/-- Pure-Prelude exact ring `Z[sqrt(3)]` (`a + b * sqrt(3)`), providing a concrete nonzero
    witness `s = 3, d = sqrt(3)` (`3 * d^2 = s^2`, `s ≠ 0`) so Gate 3 theorems are non-vacuous. -/
structure ZSqrt3 where
  a : Int
  b : Int
  deriving DecidableEq, Repr

namespace ZSqrt3

def ofInt (n : Int) : ZSqrt3 := ⟨n, 0⟩
def sqrt3 : ZSqrt3 := ⟨0, 1⟩
def add (x y : ZSqrt3) : ZSqrt3 := ⟨x.a + y.a, x.b + y.b⟩
def sub (x y : ZSqrt3) : ZSqrt3 := ⟨x.a - y.a, x.b - y.b⟩
def neg (x : ZSqrt3) : ZSqrt3 := ⟨-x.a, -x.b⟩
def smul (k : Int) (x : ZSqrt3) : ZSqrt3 := ⟨k * x.a, k * x.b⟩
def mul (x y : ZSqrt3) : ZSqrt3 := ⟨x.a * y.a + 3 * (x.b * y.b), x.a * y.b + x.b * y.a⟩

/-- Homogeneous scaled shallow-arch equilibrium `s^3 * q(u/s) = u * (u - s) * (u - 2*s)` in `Z[sqrt(3)]`. -/
def misesQHom (u s : ZSqrt3) : ZSqrt3 :=
  mul (mul u (sub u s)) (sub u (smul 2 s))

/-- Homogeneous scaled strain energy `4 * s^4 * U(u/s) = ((u - s)^2 - s^2)^2` in `Z[sqrt(3)]`. -/
def misesFourUHom (u s : ZSqrt3) : ZSqrt3 :=
  let diff := sub (mul (sub u s) (sub u s)) (mul s s)
  mul diff diff

end ZSqrt3

/-- Theorem 12 (`mises_arch_critical_load_squared`):
    At the concrete nonzero `Z[sqrt(3)]` witness `s = 3`, `d = sqrt(3)` (`d / s = 1 / sqrt(3)`),
    verifies `3 * d^2 = s^2`, `s ≠ 0`, `misesQHom (s - d) s = 6 * sqrt(3)` (`q_snap = 2 / (3*sqrt(3))`),
    and `27 * q_snap^2 = 4 * s^6` (`q_snap^2 = 4 / 27`) non-vacuously. -/
theorem mises_arch_critical_load_squared :
    let s := ZSqrt3.ofInt 3
    let d := ZSqrt3.sqrt3
    let qSnap := ZSqrt3.misesQHom (ZSqrt3.sub s d) s
    ZSqrt3.smul 3 (ZSqrt3.mul d d) = ZSqrt3.mul s s ∧
    s ≠ ZSqrt3.ofInt 0 ∧
    qSnap = ZSqrt3.smul 6 d ∧
    ZSqrt3.smul 27 (ZSqrt3.mul qSnap qSnap) =
      ZSqrt3.smul 4 (ZSqrt3.mul (ZSqrt3.mul (ZSqrt3.mul s s) (ZSqrt3.mul s s)) (ZSqrt3.mul s s)) := by
  decide

/-- Theorem 13 (`mises_arch_cubic_landing_factorization`):
    At the nonzero `Z[sqrt(3)]` witness `s = 3`, `d = sqrt(3)`, the dead-load cubic
    `misesQHom u s - misesQHom (s - d) s` factors identically as `(u - (s - d))^2 * (u - (s + 2*d))`
    for EVERY `u : ZSqrt3`, establishing `u_land = 1 + 2 / sqrt(3)` and jump span `D = sqrt(3)`. -/
theorem mises_arch_cubic_landing_factorization (u : ZSqrt3) :
    let s := ZSqrt3.ofInt 3
    let d := ZSqrt3.sqrt3
    let uStar := ZSqrt3.sub s d
    let uLand := ZSqrt3.add s (ZSqrt3.smul 2 d)
    ZSqrt3.sub (ZSqrt3.misesQHom u s) (ZSqrt3.misesQHom uStar s) =
      ZSqrt3.mul (ZSqrt3.mul (ZSqrt3.sub u uStar) (ZSqrt3.sub u uStar)) (ZSqrt3.sub u uLand) := by
  cases u with
  | mk x y =>
    simp only [ZSqrt3.ofInt, ZSqrt3.sqrt3, ZSqrt3.misesQHom, ZSqrt3.sub, ZSqrt3.add, ZSqrt3.smul, ZSqrt3.mul]
    have hnorm : ∀ z : Int, z - 0 = z := fun z => by omega
    have h23 : (2 : Int) * 3 = 6 := by decide
    have h20 : (2 : Int) * 0 = 0 := by decide
    have h30 : (3 : Int) - 0 = 3 := by decide
    have h01 : (0 : Int) - 1 = -1 := by decide
    have h02 : (0 : Int) + 2 * 1 = 2 := by decide
    have h3p0 : (3 : Int) + 0 = 3 := by decide
    have hy1 : y - (-1) = y + 1 := by omega
    rw [h30, h23, h20, h01, h02, h3p0, hnorm y, hnorm (-1), hy1]
    congr 1
    · -- Component a (integer part): expand both cubic polynomials in (x, y) over Int
      have h1 : (x * (x - 3) + 3 * (y * y)) * (x - 6) + 3 * ((x * y + y * (x - 3)) * y) =
          x * x * x - 9 * (x * x) + 18 * x + 9 * (x * (y * y)) - 27 * (y * y) := by
        have e1 : x * (x - 3) = x * x - 3 * x := by rw [Int.mul_sub, Int.mul_comm x 3]
        have e2 : (x * x - 3 * x + 3 * (y * y)) * (x - 6) =
            x * x * x - 9 * (x * x) + 18 * x + 3 * (x * (y * y)) - 18 * (y * y) := by
          rw [Int.add_mul, Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub]
          have p1 : (x * x) * 6 = 6 * (x * x) := Int.mul_comm _ _
          have p2 : (3 * x) * x = 3 * (x * x) := Int.mul_assoc 3 x x
          have p3 : (3 * x) * 6 = 18 * x := by rw [Int.mul_comm (3 * x) 6, ← Int.mul_assoc]; omega
          have p4 : (3 * (y * y)) * x = 3 * (x * (y * y)) := by
            rw [Int.mul_assoc, Int.mul_comm (y * y) x]
          have p5 : (3 * (y * y)) * 6 = 18 * (y * y) := by
            rw [Int.mul_comm (3 * (y * y)) 6, ← Int.mul_assoc]; omega
          rw [p1, p2, p3, p4, p5]; omega
        have e3 : 3 * ((x * y + y * (x - 3)) * y) = 6 * (x * (y * y)) - 9 * (y * y) := by
          have f1 : y * (x - 3) = x * y - 3 * y := by
            rw [Int.mul_sub, Int.mul_comm y x, Int.mul_comm y 3]
          rw [f1, Int.add_mul, Int.sub_mul]
          have q1 : (x * y) * y = x * (y * y) := Int.mul_assoc x y y
          have q2 : (3 * y) * y = 3 * (y * y) := Int.mul_assoc 3 y y
          rw [q1, q2]; omega
        rw [e1, e2, e3]; omega
      have h2 : ((x - 3) * (x - 3) + 3 * ((y + 1) * (y + 1))) * (x - 3) +
          3 * (((x - 3) * (y + 1) + (y + 1) * (x - 3)) * (y - 2)) =
          x * x * x - 9 * (x * x) + 18 * x + 9 * (x * (y * y)) - 27 * (y * y) := by
        have sqx : (x - 3) * (x - 3) = x * x - 6 * x + 9 := by
          rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm 3 x]; omega
        have sqy : (y + 1) * (y + 1) = y * y + 2 * y + 1 := by
          rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
        have prod_y : (y + 1) * (y - 2) = y * y - y - 2 := by
          rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y 2]; omega
        have pA : ((x - 3) * (x - 3) + 3 * ((y + 1) * (y + 1))) * (x - 3) =
            x * x * x - 9 * (x * x) + 30 * x - 36 + 3 * (x * (y * y)) - 9 * (y * y) + 6 * (x * y) - 18 * y := by
          rw [sqx, sqy, Int.add_mul, Int.add_mul, Int.sub_mul]
          rw [Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_sub]
          have t1 : (x * x) * 3 = 3 * (x * x) := Int.mul_comm _ _
          have t2 : (6 * x) * x = 6 * (x * x) := Int.mul_assoc 6 x x
          have t3 : (6 * x) * 3 = 18 * x := by rw [Int.mul_comm (6 * x) 3, ← Int.mul_assoc]; omega
          have t4 : (3 * (y * y + 2 * y + 1)) * x = 3 * (x * (y * y)) + 6 * (x * y) + 3 * x := by
            rw [Int.mul_add, Int.mul_add, Int.add_mul, Int.add_mul]
            have u1 : (3 * (y * y)) * x = 3 * (x * (y * y)) := by rw [Int.mul_assoc, Int.mul_comm (y * y) x]
            have u2 : (3 * (2 * y)) * x = 6 * (x * y) := by
              have h6 : 3 * (2 * y) = 6 * y := by omega
              rw [h6, Int.mul_assoc, Int.mul_comm y x]
            rw [u1, u2]; omega
          have t5 : (3 * (y * y + 2 * y + 1)) * 3 = 9 * (y * y) + 18 * y + 9 := by
            rw [Int.mul_add, Int.mul_add]; omega
          rw [t1, t2, t3, t4, t5]; omega
        have pB : 3 * (((x - 3) * (y + 1) + (y + 1) * (x - 3)) * (y - 2)) =
            6 * (x * (y * y)) - 18 * (y * y) - 6 * (x * y) + 18 * y - 12 * x + 36 := by
          have c1 : (y + 1) * (x - 3) = (x - 3) * (y + 1) := Int.mul_comm _ _
          rw [c1, Int.add_mul]
          have c2 : ((x - 3) * (y + 1)) * (y - 2) = (x - 3) * ((y + 1) * (y - 2)) := Int.mul_assoc _ _ _
          rw [c2, prod_y, Int.sub_mul]
          have c3 : x * (y * y - y - 2) = x * (y * y) - x * y - 2 * x := by
            rw [Int.mul_sub, Int.mul_sub, Int.mul_comm x 2]
          have c4 : 3 * (y * y - y - 2) = 3 * (y * y) - 3 * y - 6 := by
            rw [Int.mul_sub, Int.mul_sub]; omega
          rw [c3, c4]; omega
        rw [pA, pB]; omega
      have h0 : ((3 : Int) * (3 - 3) + 3 * ((-1) * (-1))) * (3 - 6) +
          3 * ((3 * (-1) + (-1) * (3 - 3)) * (-1)) = 0 := by decide
      rw [h1, h0, h2]; omega
    · -- Component b (sqrt(3) part): expand both cubic polynomials in (x, y) over Int
      have g1 : (x * (x - 3) + 3 * (y * y)) * y + (x * y + y * (x - 3)) * (x - 6) =
          3 * ((x * x) * y) - 18 * (x * y) + 18 * y + 3 * (y * y * y) := by
        have e1 : x * (x - 3) = x * x - 3 * x := by rw [Int.mul_sub, Int.mul_comm x 3]
        have f1 : y * (x - 3) = x * y - 3 * y := by
          rw [Int.mul_sub, Int.mul_comm y x, Int.mul_comm y 3]
        rw [e1, f1, Int.add_mul, Int.sub_mul, Int.add_mul, Int.sub_mul]
        rw [Int.mul_sub, Int.mul_sub]
        have q1 : (3 * x) * y = 3 * (x * y) := Int.mul_assoc 3 x y
        have q2 : (3 * (y * y)) * y = 3 * (y * y * y) := Int.mul_assoc 3 (y * y) y
        have q3 : (x * y) * x = (x * x) * y := by
          rw [Int.mul_comm (x * y) x, ← Int.mul_assoc]
        have q4 : (x * y) * 6 = 6 * (x * y) := Int.mul_comm _ _
        have q5 : (3 * y) * x = 3 * (x * y) := by rw [Int.mul_assoc, Int.mul_comm y x]
        have q6 : (3 * y) * 6 = 18 * y := by rw [Int.mul_comm (3 * y) 6, ← Int.mul_assoc]; omega
        rw [q1, q2, q3, q4, q5, q6]; omega
      have g2 : ((x - 3) * (x - 3) + 3 * ((y + 1) * (y + 1))) * (y - 2) +
          ((x - 3) * (y + 1) + (y + 1) * (x - 3)) * (x - 3) =
          3 * ((x * x) * y) - 18 * (x * y) + 18 * y + 3 * (y * y * y) - 6 := by
        have sqx : (x - 3) * (x - 3) = x * x - 6 * x + 9 := by
          rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm 3 x]; omega
        have sqy : (y + 1) * (y + 1) = y * y + 2 * y + 1 := by
          rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
        have pA : ((x - 3) * (x - 3) + 3 * ((y + 1) * (y + 1))) * (y - 2) =
            (x * x) * y - 2 * (x * x) - 6 * (x * y) + 12 * x + 9 * y - 18 +
            3 * (y * y * y) - 9 * y - 6 := by
          rw [sqx, sqy, Int.add_mul, Int.add_mul, Int.sub_mul]
          rw [Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_sub]
          have u1 : (x * x) * 2 = 2 * (x * x) := Int.mul_comm _ _
          have u2 : (6 * x) * y = 6 * (x * y) := Int.mul_assoc 6 x y
          have u3 : (6 * x) * 2 = 12 * x := by rw [Int.mul_comm (6 * x) 2, ← Int.mul_assoc]; omega
          have u4 : (3 * (y * y + 2 * y + 1)) * y = 3 * (y * y * y) + 6 * (y * y) + 3 * y := by
            rw [Int.mul_add, Int.mul_add, Int.add_mul, Int.add_mul]
            have v1 : (3 * (y * y)) * y = 3 * (y * y * y) := Int.mul_assoc 3 (y * y) y
            have v2 : (3 * (2 * y)) * y = 6 * (y * y) := by
              have h6 : 3 * (2 * y) = 6 * y := by omega
              rw [h6, Int.mul_assoc]
            rw [v1, v2]; omega
          have u5 : (3 * (y * y + 2 * y + 1)) * 2 = 6 * (y * y) + 12 * y + 6 := by
            rw [Int.mul_add, Int.mul_add]; omega
          rw [u1, u2, u3, u4, u5]; omega
        have pB : ((x - 3) * (y + 1) + (y + 1) * (x - 3)) * (x - 3) =
            2 * ((x * x) * y) + 2 * (x * x) - 12 * (x * y) - 12 * x + 18 * y + 18 := by
          have c1 : (y + 1) * (x - 3) = (x - 3) * (y + 1) := Int.mul_comm _ _
          rw [c1, Int.add_mul]
          have c2 : ((x - 3) * (y + 1)) * (x - 3) = ((x - 3) * (x - 3)) * (y + 1) := by
            rw [Int.mul_assoc, Int.mul_comm (y + 1) (x - 3), ← Int.mul_assoc]
          rw [c2, sqx, Int.mul_add]
          have c3 : (x * x - 6 * x + 9) * y = (x * x) * y - 6 * (x * y) + 9 * y := by
            rw [Int.add_mul, Int.sub_mul, Int.mul_assoc 6 x y]
          rw [c3]; omega
        rw [pA, pB]; omega
      have g0 : ((3 : Int) * (3 - 3) + 3 * ((-1) * (-1))) * (-1) +
          (3 * (-1) + (-1) * (3 - 3)) * (3 - 6) = 6 := by decide
      rw [g1, g0, g2]

/-- Theorem 14 (`mises_arch_snap_energy_three_quarters`):
    Non-vacuous direct potential-difference derivation at `s = 3, d = sqrt(3)` in `Z[sqrt(3)]`:
    proves `9 * (4 * U(u_*)) = 4 * s^4` (`U(u_*) = 1/9`), `9 * (4 * U(u_land)) = s^4`
    (`U(u_land) = 1/36`), `3 * (q_snap * D) = 2 * s^4` (`q_snap * D = 2/3`), and
    `4 * DeltaPi = 4 * (q_snap * D) + (4*U(u_*) - 4*U(u_land)) = 3 * s^4` (`DeltaPi = 3/4`). -/
theorem mises_arch_snap_energy_three_quarters :
    let s := ZSqrt3.ofInt 3
    let d := ZSqrt3.sqrt3
    let uStar := ZSqrt3.sub s d
    let uLand := ZSqrt3.add s (ZSqrt3.smul 2 d)
    let qSnap := ZSqrt3.misesQHom uStar s
    let s4 := ZSqrt3.mul (ZSqrt3.mul s s) (ZSqrt3.mul s s)
    let work := ZSqrt3.mul qSnap (ZSqrt3.sub uLand uStar)
    let fourUStar := ZSqrt3.misesFourUHom uStar s
    let fourULand := ZSqrt3.misesFourUHom uLand s
    ZSqrt3.smul 9 fourUStar = ZSqrt3.smul 4 s4 ∧
    ZSqrt3.smul 9 fourULand = s4 ∧
    ZSqrt3.smul 3 work = ZSqrt3.smul 2 s4 ∧
    ZSqrt3.add (ZSqrt3.smul 4 work) (ZSqrt3.sub fourUStar fourULand) = ZSqrt3.smul 3 s4 := by
  decide

end Informatico.Essays.ES19
