module
public import Mathlib

/-! UNCOMPILED DEVELOPMENT DRAFT, not a Palomar Solution module.
Research direction: BUGZ. AI-assisted drafting: ChatGPT.
The declarations below state the target and propose elementary lemmas.
The actual ten-component exclusion is deliberately not asserted as a theorem.
No Lean toolchain was available for checking this file. -/

@[expose] public def IsPrimePower (q : ℕ) : Prop :=
  ∃ p e : ℕ, Nat.Prime p ∧ 0 < e ∧ q = p ^ e

@[expose] public def TenComponentExclusion : Prop :=
  ∀ qs : List ℕ, qs.length = 10 →
    (∀ q ∈ qs, IsPrimePower q) →
    qs.Pairwise Nat.Coprime →
    (qs.map (fun q => q + 1)).prod ≠ 2 * qs.prod

public theorem terminal_identity_draft (A B q : ℤ)
    (h : A * q = B * (q + 1)) : (A - B) * q = B := by
  calc
    (A - B) * q = A * q - B * q := by ring
    _ = B * (q + 1) - B * q := by rw [h]
    _ = B := by ring

public theorem product_even_factors_draft (xs : List ℕ)
    (h : ∀ x ∈ xs, 2 ∣ x) : 2 ^ xs.length ∣ xs.prod := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx : 2 ∣ x := h x (by simp)
    have ht : ∀ y ∈ xs, 2 ∣ y := by
      intro y hy
      exact h y (by simp [hy])
    simpa [pow_succ', List.prod_cons] using Nat.mul_dvd_mul hx (ih ht)
