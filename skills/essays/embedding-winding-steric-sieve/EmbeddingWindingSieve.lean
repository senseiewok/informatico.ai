/-
Copyright (c) 2026 Informatico.ai Cross-Scale Essays (ES.13).
License: MIT
Companion Formal Specification: Cross-Scale Essay ES.13 (`embedding-winding-steric-sieve`)
Core Lean 4 (zero external imports; compiles in pure Lean 4 Prelude).

Epistemic Boundary & Scope (`does_not_cover` — Mandatory, Read Alongside Essay ES.13):
  EmbeddingWindingSieve.lean checks ONLY the discrete integer algebraic, combinatorial-Euler,
  winding-chamber partition, and steric-slack inequalities (`DERIVED (NOT MEASURED)` over `Int`
  with cleared denominators):
    (1) SI base-dimension exponent homogeneity for length `L`, area `L^2`, volume `L^3`,
        dimensionless generalized winding number `w(p)`, and steric ratio `d_p / xi`;
    (2) Coordinate-independent Euler-Poincare and half-edge closure (`V - E + F = 2`,
        `3 F = 2 E`) for the 24-vertex, 66-edge, 44-face open-top U-trough incidence graph;
    (3) Concrete self-intersecting witness `(W_out=40, D=30, H=36, w_in=46, t_floor=10)`
        showing positive signed divergence volume `V_signed = +7320 > 0` coexists with
        inverted side-wall thickness `2 * t_wall = -6 < 0`;
    (4) Non-negative winding-chamber volume decomposition for `W_out <= w_in` (`0 <= D`,
        `0 <= t_floor`, `t_floor <= H`): `V_signed = (+1)*12000 + 0*1800 + (-1)*4680 = +7320`;
    (5) Equivalence `W_out - w_in <= 0 <-> W_out <= w_in` for loss of positive side-wall
        thickness on the symmetric U-channel family;
    (6) Embedded thin-wall failure witness `(w_in=34, t_floor=10, t_req=4)` where side walls
        have positive thickness (`2 * t_wall = 6 > 0`) yet fail `2 * t_wall >= 2 * t_req = 8`;
    (7) Naive positive-hit ray blindness witness showing floor-only hits (`10 >= 4`) mask
        missing opposing hits on inverted side walls unless ray completeness (`unmatched = 0`) holds;
    (8) Skew-symmetry of the integer 2D orientation determinant `orient2d(a,b,c) = -orient2d(b,a,c)`
        used on coplanar boundary planes (`z = 0`, `y = +-15`);
    (9) Monotonicity of steric pore slack `xi - d_p` and illustrative hydrogel mesh witness
        (`d_p = 65`: `xi = 200 -> +135 > 0` vs `xi = 55 -> -10 < 0`);
   (10) Five-regime diagnostic table showing that `(manifold, v_pos, embedded, clearance_ok)`
        separates open shells, globally inverted shells, self-intersecting positive-volume
        shells, thin-wall embedded shells, and admissible embedded shells.
  What this file does NOT cover: floating-point `atan2` solid-angle evaluation, the 44-triangle
  rational pairwise loop in Python, browser JavaScript/SVG rendering, structural or manufacturing
  fitness of real parts, or empirical hydrogel diffusivity measurements.
-/

namespace Informatico.Essays.ES13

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

def zero   : SIDim := {}
def add (a b : SIDim) : SIDim :=
  { m := a.m + b.m, l := a.l + b.l, t := a.t + b.t,
    i := a.i + b.i, theta := a.theta + b.theta, n := a.n + b.n, j := a.j + b.j }
def sub (a b : SIDim) : SIDim :=
  { m := a.m - b.m, l := a.l - b.l, t := a.t - b.t,
    i := a.i - b.i, theta := a.theta - b.theta, n := a.n - b.n, j := a.j - b.j }
def smul (k : Int) (a : SIDim) : SIDim :=
  { m := k * a.m, l := k * a.l, t := k * a.t,
    i := k * a.i, theta := k * a.theta, n := k * a.n, j := k * a.j }

def Length : SIDim := { l := 1 }
def Area   : SIDim := smul 2 Length
def Volume : SIDim := smul 3 Length

/-- Theorem 1 (`si_embedding_steric_homogeneity`):
    Wall thickness and pore diameter have dimension `L`, triangle area has `L^2`,
    signed volume has `L^3`, solid-angle winding number `Omega / (4 pi)` has `zero`,
    and steric ratio `d_p / xi` has `zero`. -/
theorem si_embedding_steric_homogeneity :
    add Length Length = Area ∧
    add Area Length = Volume ∧
    sub Area Area = zero ∧
    sub Length Length = zero := by
  refine ⟨rfl, rfl, rfl, rfl⟩

end SIDim

/-- Signed divergence volume of the 5-cell conforming U-trough over `Int`:
    `V(W_out, D, H, w_in, t_floor) = D * (W_out * H - w_in * (H - t_floor))`. -/
def uchannelSignedVolume (wOut d h wIn tFloor : Int) : Int :=
  d * (wOut * h - wIn * (h - tFloor))

/-- Twice the side-wall thickness `2 * t_wall = W_out - w_in` (avoids division by 2). -/
def twiceWallThickness (wOut wIn : Int) : Int :=
  wOut - wIn

/-- Theorem 2 (`uchannel_euler_poincare_invariant`):
    The 5-cell conforming open-top U-trough incidence skeleton has `V = 24`, `E = 66`, `F = 44`,
    satisfying `3 * F = 2 * E` and `V - E + F = 2`. -/
theorem uchannel_euler_poincare_invariant :
    let v := (24 : Int)
    let e := (66 : Int)
    let f := (44 : Int)
    3 * f = 2 * e ∧ v - e + f = 2 := by
  omega

/-- Theorem 3 (`positive_volume_under_self_intersection_witness`):
    At `(W_out=40, D=30, H=36, w_in=46, t_floor=10)`, combinatorial closure holds AND
    signed divergence volume is strictly positive (`+7320 > 0`) even though the side walls
    are inverted (`2 * t_wall = -6 < 0`), refuting `V_signed > 0` as an embedding test. -/
theorem positive_volume_under_self_intersection_witness :
    uchannelSignedVolume 40 30 36 46 10 = 7320 ∧
    0 < uchannelSignedVolume 40 30 36 46 10 ∧
    twiceWallThickness 40 46 = -6 ∧
    twiceWallThickness 40 46 < 0 := by
  unfold uchannelSignedVolume twiceWallThickness
  omega

/-- Theorem 4 (`signed_volume_winding_chamber_identity`):
    In the crossed-wall regime `wOut <= wIn` (`0 <= d`, `0 <= wOut`, `0 <= tFloor`, `tFloor <= h`),
    the chamber volumes `V_{w=+1} = d * (wOut * tFloor)`, `V_{w=0,overlap} = d * ((wIn - wOut) * tFloor)`,
    and `V_{w=-1} = d * ((wIn - wOut) * (h - tFloor))` are non-negative and satisfy
    `(+1) * V_{w=+1} + 0 * V_{w=0,overlap} + (-1) * V_{w=-1} = uchannelSignedVolume`,
    evaluated at `(40, 30, 36, 46, 10)` as `12000 - 4680 = 7320`. -/
theorem signed_volume_winding_chamber_identity
    (wOut d h wIn tFloor : Int)
    (hd : 0 ≤ d) (hwOut : 0 ≤ wOut) (ht0 : 0 ≤ tFloor) (hth : tFloor ≤ h) (hw : wOut ≤ wIn) :
    let vPos := d * (wOut * tFloor)
    let vZeroOverlap := d * ((wIn - wOut) * tFloor)
    let vNeg := d * ((wIn - wOut) * (h - tFloor))
    0 ≤ vPos ∧
    0 ≤ vZeroOverlap ∧
    0 ≤ vNeg ∧
    (vPos + 0 * vZeroOverlap - vNeg = uchannelSignedVolume wOut d h wIn tFloor) ∧
    (30 * (40 * 10) = (12000 : Int)) ∧
    (30 * ((46 - 40) * 10) = (1800 : Int)) ∧
    (30 * ((46 - 40) * (36 - 10)) = (4680 : Int)) ∧
    ((12000 : Int) - 4680 = 7320) := by
  dsimp only
  unfold uchannelSignedVolume
  have hwDiff : 0 ≤ wIn - wOut := by omega
  have hhDiff : 0 ≤ h - tFloor := by omega
  have hvPos : 0 ≤ d * (wOut * tFloor) := Int.mul_nonneg hd (Int.mul_nonneg hwOut ht0)
  have hvZero : 0 ≤ d * ((wIn - wOut) * tFloor) := Int.mul_nonneg hd (Int.mul_nonneg hwDiff ht0)
  have hvNeg : 0 ≤ d * ((wIn - wOut) * (h - tFloor)) := Int.mul_nonneg hd (Int.mul_nonneg hwDiff hhDiff)
  refine ⟨hvPos, hvZero, hvNeg, ?_, by omega, by omega, by omega, by omega⟩
  rw [Int.zero_mul, Int.add_zero]
  rw [← Int.mul_sub d (wOut * tFloor) ((wIn - wOut) * (h - tFloor))]
  have h1 : wOut * tFloor - (wIn - wOut) * (h - tFloor) = wOut * h - wIn * (h - tFloor) := by
    have ha : (wIn - wOut) * (h - tFloor) = wIn * (h - tFloor) - wOut * (h - tFloor) :=
      Int.sub_mul wIn wOut (h - tFloor)
    have hb : wOut * (h - tFloor) = wOut * h - wOut * tFloor :=
      Int.mul_sub wOut h tFloor
    omega
  rw [h1]

/-- Theorem 5 (`critical_self_intersection_iff`):
    Side-wall thickness vanishes or inverts (`twiceWallThickness <= 0`) if and only if
    the inner channel width meets or exceeds the outer block width (`wOut <= wIn`). -/
theorem critical_self_intersection_iff (wOut wIn : Int) :
    twiceWallThickness wOut wIn ≤ 0 ↔ wOut ≤ wIn := by
  unfold twiceWallThickness
  omega

/-- Theorem 6 (`thin_wall_neck_failure_witness`):
    At `(W_out=40, D=30, H=36, w_in=34, t_floor=10)` against assumed floor `t_req=4`
    (`2 * t_req = 8`), the U-trough has positive wall thickness (`2 * t_wall = 6 > 0`,
    `V_signed = +16680 > 0`) yet violates minimum wall slack (`6 < 8`), whereas
    baseline `(24, 10)` satisfies both (`2 * t_wall = 16 >= 8`, `2 * t_floor = 20 >= 8`,
    `V_signed = +24480`). -/
theorem thin_wall_neck_failure_witness :
    twiceWallThickness 40 34 = 6 ∧
    0 < twiceWallThickness 40 34 ∧
    twiceWallThickness 40 34 < 2 * 4 ∧
    uchannelSignedVolume 40 30 36 34 10 = 16680 ∧
    twiceWallThickness 40 24 = 16 ∧
    2 * 4 ≤ twiceWallThickness 40 24 ∧
    uchannelSignedVolume 40 30 36 24 10 = 24480 := by
  decide

/-- Theorem 7 (`naive_positive_ray_blindness_witness`):
    If a partial thickness filter takes the minimum only over faces whose inward ray hits an
    opposing sheet (`t_hit_floor = 10`) and ignores `unmatched_rays = 28 > 0` on inverted
    side walls at `(46, 10)`, `t_hit_floor >= t_req` (`10 >= 4`) false-passes whereas the
    completeness guard (`unmatched_rays = 0 ∧ t_min >= t_req`) rejects it. -/
theorem naive_positive_ray_blindness_witness :
    let tHitFloor := (10 : Int)
    let tReq := (4 : Int)
    let unmatchedRays := (28 : Int)
    (tReq ≤ tHitFloor) ∧ ¬(unmatchedRays = 0 ∧ tReq ≤ tHitFloor) := by
  omega

/-- Planar 2D orientation determinant over `Int` for coplanar triangle overlap checks. -/
def orient2d (ax ay bx by_ cx cy : Int) : Int :=
  (bx - ax) * (cy - ay) - (by_ - ay) * (cx - ax)

private theorem orient2d_diag_zero (ax ay cx cy : Int) :
    orient2d ax ay ax ay cx cy = 0 := by
  unfold orient2d
  omega

/-- Theorem 8 (`orient2d_skew_symmetry`):
    Swapping the first two vertices flips the sign of `orient2d`, ensuring consistent
    half-plane orientation on coplanar boundary planes (`z = 0`, `y = +-15`). -/
theorem orient2d_skew_symmetry (ax ay bx by_ cx cy : Int) :
    orient2d ax ay bx by_ cx cy = - orient2d bx by_ ax ay cx cy := by
  unfold orient2d
  have h1 : (bx - ax) * (cy - ay) = bx * cy - bx * ay - ax * cy + ax * ay := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega
  have h2 : (by_ - ay) * (cx - ax) = by_ * cx - by_ * ax - ay * cx + ay * ax := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega
  have h3 : (ax - bx) * (cy - by_) = ax * cy - ax * by_ - bx * cy + bx * by_ := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega
  have h4 : (ay - by_) * (cx - bx) = ay * cx - ay * bx - by_ * cx + by_ * bx := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega
  rw [h1, h2, h3, h4]
  have hcomm1 : ay * ax = ax * ay := Int.mul_comm ay ax
  have hcomm2 : by_ * bx = bx * by_ := Int.mul_comm by_ bx
  have hcomm3 : by_ * ax = ax * by_ := Int.mul_comm by_ ax
  have hcomm4 : ay * bx = bx * ay := Int.mul_comm ay bx
  omega

/-- Theorem 9 (`steric_pore_clearance_monotone`):
    Geometric pore slack `c = xi - d_p` is strictly monotone in mesh spacing `xi`, separating
    illustrative hydrated spacing (`d_p = 65 nm, xi = 200 nm -> +135 nm > 0`) from compressed
    spacing (`d_p = 65 nm, xi = 55 nm -> -10 nm < 0`). -/
theorem steric_pore_clearance_monotone (dp xi1 xi2 : Int) (h : xi1 < xi2) :
    (xi1 - dp < xi2 - dp) ∧
    ((200 : Int) - 65 = 135) ∧
    (0 < (200 : Int) - 65) ∧
    ((55 : Int) - 65 = -10) ∧
    ((55 : Int) - 65 < 0) := by
  omega

/-- Four-observable geometric diagnostic record:
    `(manifoldClosed, signedVolumePos, embeddedNoSelfIntersection, clearanceMeetsFloor)`. -/
structure RegimeGates where
  manifoldClosed : Bool
  signedVolumePos : Bool
  embeddedNoSelfIntersection : Bool
  clearanceMeetsFloor : Bool
  deriving DecidableEq, Repr

def regimeSignature (cls : Nat) : RegimeGates :=
  match cls with
  | 0 => ⟨false, false, false, false⟩ -- Open shell (removed quad: 4 unpaired half-edges)
  | 1 => ⟨true,  false, false, false⟩ -- Globally inside-out closed shell (V_signed = -24480 < 0)
  | 2 => ⟨true,  true,  false, false⟩ -- Self-intersecting U-trough (w_in=46: V=+7320 > 0, w=-1 chamber)
  | 3 => ⟨true,  true,  true,  false⟩ -- Embedded thin-wall U-trough (w_in=34: 0 intersections, t_min=3.0 < 4)
  | _ => ⟨true,  true,  true,  true⟩  -- Admissible embedded U-trough (w_in=24, t_floor=10: t_min=8 >= 4)

/-- Theorem 10 (`five_regime_sieve_separation`):
    All five geometric failure/pass classes carry pairwise distinct 4-gate signatures,
    and only class 4 satisfies all four gates simultaneously. -/
theorem five_regime_sieve_separation :
    regimeSignature 0 ≠ regimeSignature 1 ∧
    regimeSignature 0 ≠ regimeSignature 2 ∧
    regimeSignature 0 ≠ regimeSignature 3 ∧
    regimeSignature 0 ≠ regimeSignature 4 ∧
    regimeSignature 1 ≠ regimeSignature 2 ∧
    regimeSignature 1 ≠ regimeSignature 3 ∧
    regimeSignature 1 ≠ regimeSignature 4 ∧
    regimeSignature 2 ≠ regimeSignature 3 ∧
    regimeSignature 2 ≠ regimeSignature 4 ∧
    regimeSignature 3 ≠ regimeSignature 4 ∧
    regimeSignature 4 = ⟨true, true, true, true⟩ := by
  decide

end Informatico.Essays.ES13
