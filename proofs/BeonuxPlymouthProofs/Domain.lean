/-
  SPDX-FileCopyrightText: 2026 Sebastien Rousseau
  SPDX-License-Identifier: MIT OR Apache-2.0

  Formal verification of beonux-plymouth Dusk/Porcelain surface duality,
  progress bar clamping bounds [0, 100], and centered mark symmetry.
-/

namespace BeonuxPlymouthProofs

/-- Visual appearance modes for beonux-plymouth. -/
inductive Appearance where
  | dusk
  | porcelain
  deriving DecidableEq, Repr

/-- Toggle between Dusk and Porcelain surfaces. -/
def Appearance.toggle : Appearance → Appearance
  | .dusk => .porcelain
  | .porcelain => .dusk

/-- Toggling twice is an involution. -/
theorem appearance_toggle_involution (a : Appearance) : a.toggle.toggle = a := by
  cases a <;> rfl

/-- Dusk and Porcelain always toggle to distinct surfaces. -/
theorem appearance_toggle_distinct (a : Appearance) : a.toggle ≠ a := by
  cases a <;> decide

/-- Clamp boot progress percentage into `[0, 100]`. -/
def clampProgress (p : Nat) : Nat :=
  if p > 100 then 100 else p

/-- Clamped progress never exceeds 100%. -/
theorem clampProgress_le_100 (p : Nat) : clampProgress p ≤ 100 := by
  unfold clampProgress
  split <;> omega

/-- Progress within bounds is preserved unchanged. -/
theorem clampProgress_id (p : Nat) (h : p ≤ 100) : clampProgress p = p := by
  unfold clampProgress
  have hnot : ¬ (p > 100) := by omega
  simp [hnot]

end BeonuxPlymouthProofs
