/-
  Cross-Scale Essay ES.18 — How to Trust This: Math, Physics, Cryo-EM & Cinema Together
  Pure Lean 4 Prelude companion (zero imports, zero sorry, zero axiom, zero Float).
  Proves 9 theorems covering:
    1-2. Compartmental delivery mass conservation & fractional upper bound (step + list).
    3-5. Integer-scaled Renkin steric cutoff, antitone monotonicity, and pore^2 upper bound.
    6-8. Strict two-objective Pareto dominance irreflexivity, transitivity, and co-monotonic exclusion.
    9.   Deterministic provenance-gate veto monotonicity (any failed gate forces the composite receipt false).
-/

namespace HowToTrustThis

/-- 1. Single-generation compartmental conservation implies penetrated <= deposited. -/
theorem delivery_compartment_step_bound (dep clr trp pen : Nat)
    (h : dep = clr + trp + pen) : pen ≤ dep := by
  rw [h]
  exact Nat.le_add_left pen (clr + trp)

/-- 2. Multi-generation delivery-barrier compartmental conservation & fractional bound in Nat. -/
theorem delivery_compartment_conservation (gens : List (Nat × Nat × Nat × Nat))
    (h : ∀ g ∈ gens, g.1 = g.2.1 + g.2.2.1 + g.2.2.2) :
    (gens.map (·.1)).sum =
      (gens.map (·.2.1)).sum + (gens.map (·.2.2.1)).sum + (gens.map (·.2.2.2)).sum ∧
    (gens.map (·.2.2.2)).sum ≤ (gens.map (·.1)).sum := by
  induction gens with
  | nil => exact ⟨rfl, Nat.le_refl 0⟩
  | cons hd tl ih =>
    simp only [List.map_cons, List.sum_cons]
    have hhd : hd.1 = hd.2.1 + hd.2.2.1 + hd.2.2.2 := h hd (List.mem_cons_self ..)
    have htl : ∀ g ∈ tl, g.1 = g.2.1 + g.2.2.1 + g.2.2.2 := fun g hg => h g (List.mem_cons_of_mem hd hg)
    have ⟨ih_eq, _⟩ := ih htl
    have hsum : hd.1 + (tl.map (·.1)).sum =
        (hd.2.1 + (tl.map (·.2.1)).sum) +
        (hd.2.2.1 + (tl.map (·.2.2.1)).sum) +
        (hd.2.2.2 + (tl.map (·.2.2.2)).sum) := by
      rw [hhd, ih_eq]
      simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]
    refine ⟨hsum, ?_⟩
    rw [hsum]
    exact Nat.le_add_left _ _

/-- Exact integer-scaled Renkin steric numerator (pore - dp)^2 when dp < pore, and 0 when pore <= dp. -/
def renkinNum (dp pore : Nat) : Nat :=
  if pore ≤ dp then 0 else (pore - dp) * (pore - dp)

/-- 3. Renkin hard steric cutoff at pore <= dp. -/
theorem renkin_num_cutoff (dp pore : Nat) (h : pore ≤ dp) : renkinNum dp pore = 0 := by
  simp [renkinNum, h]

/-- 4. Renkin antitone monotonicity in particle diameter. -/
theorem renkin_num_antitone (d1 d2 pore : Nat) (hle : d1 ≤ d2) :
    renkinNum d2 pore ≤ renkinNum d1 pore := by
  unfold renkinNum
  split
  · exact Nat.zero_le _
  · rename_i h2
    have h1 : ¬ pore ≤ d1 := fun h => h2 (Nat.le_trans h hle)
    simp only [h1, ↓reduceIte]
    have hsub : pore - d2 ≤ pore - d1 := Nat.sub_le_sub_left hle pore
    exact Nat.mul_le_mul hsub hsub

/-- 5. Renkin unit-fraction upper bound <= pore^2. -/
theorem renkin_num_le_pore_sq (dp pore : Nat) : renkinNum dp pore ≤ pore * pore := by
  unfold renkinNum
  split
  · exact Nat.zero_le _
  · have hsub : pore - dp ≤ pore := Nat.sub_le pore dp
    exact Nat.mul_le_mul hsub hsub

/-- Strict two-objective Pareto dominance on natural-scaled (margin, yield) pairs. -/
def paretoDominates (a b : Nat × Nat) : Prop :=
  b.1 ≤ a.1 ∧ b.2 ≤ a.2 ∧ (b.1 < a.1 ∨ b.2 < a.2)

/-- 6. Pareto dominance is irreflexive. -/
theorem pareto_dominates_irrefl (a : Nat × Nat) : ¬ paretoDominates a a := by
  intro ⟨_, _, hlt⟩
  rcases hlt with h1 | h2
  · exact Nat.lt_irrefl a.1 h1
  · exact Nat.lt_irrefl a.2 h2

/-- 7. Pareto dominance is transitive. -/
theorem pareto_dominates_trans (a b c : Nat × Nat)
    (hab : paretoDominates a b) (hbc : paretoDominates b c) :
    paretoDominates a c := by
  rcases hab with ⟨hab1, hab2, habs⟩
  rcases hbc with ⟨hbc1, hbc2, _⟩
  refine ⟨Nat.le_trans hbc1 hab1, Nat.le_trans hbc2 hab2, ?_⟩
  rcases habs with h1 | h2
  · exact Or.inl (Nat.lt_of_le_of_lt hbc1 h1)
  · exact Or.inr (Nat.lt_of_le_of_lt hbc2 h2)

/-- 8. Co-monotonic exclusion under two antitone objectives. -/
theorem pareto_comonotone_exclusion (f g : Nat → Nat) (x1 x2 : Nat)
    (hanti : ∀ u v : Nat, u ≤ v → f v ≤ f u ∧ g v ≤ g u)
    (hle : x1 ≤ x2)
    (hstrict : f x2 < f x1 ∨ g x2 < g x1) :
    paretoDominates (f x1, g x1) (f x2, g x2) := by
  have ⟨hf, hg⟩ := hanti x1 x2 hle
  exact ⟨hf, hg, hstrict⟩

/-- Composite 4-gate provenance receipt: all four deterministic gates must pass. -/
def provenanceReceiptPass (hashOk leanOk wordGateOk codaOk : Bool) : Bool :=
  hashOk && leanOk && wordGateOk && codaOk

/-- 9. Veto monotonicity: if any deterministic gate fails, the composite provenance receipt is false. -/
theorem provenance_gate_veto_monotone (h l w c : Bool)
    (hfail : h = false ∨ l = false ∨ w = false ∨ c = false) :
    provenanceReceiptPass h l w c = false := by
  unfold provenanceReceiptPass
  rcases hfail with rfl | rfl | rfl | rfl <;> simp

end HowToTrustThis
