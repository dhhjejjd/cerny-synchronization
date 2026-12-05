import Std
namespace Cerny.Factors
variable {Q A : Type} (step : Q → A → Q)
def run (q : Q) (w : List A) := w.foldl step q

structure Factor (Q A : Type) (step : Q → A → Q) where
  State : Type
  proj : Q → State
  trans : State → A → State
  hom : ∀ q a, proj (step q a) = trans (proj q) a

theorem projects (f : Factor Q A step) (q : Q) (w : List A) :
    f.proj (run step q w) = w.foldl f.trans (f.proj q) := by
  induction w generalizing q with
  | nil => rfl
  | cons a w ih => exact (ih (step q a)).trans (by rw [f.hom]; rfl)

structure Certificate (Q A : Type) (step : Q → A → Q) extends Factor Q A step where
  word : List A
  resets : ∀ x y, word.foldl trans x = word.foldl trans y

def joinWords (fs : List (Certificate Q A step)) := (fs.map Certificate.word).flatten

theorem joint (fs : List (Certificate Q A step)) (f : Certificate Q A step) (hf : f ∈ fs)
    (q r : Q) : f.proj (run step q (joinWords step fs)) =
                f.proj (run step r (joinWords step fs)) := by
  induction fs generalizing q r with
  | nil => simp at hf
  | cons g gs ih =>
    simp only [List.mem_cons] at hf
    change f.proj ((g.word ++ joinWords step gs).foldl step q) =
           f.proj ((g.word ++ joinWords step gs).foldl step r)
    rw [List.foldl_append, List.foldl_append]
    rcases hf with eq | tail
    · subst g
      change f.proj (run step (run step q f.word) _) = f.proj (run step (run step r f.word) _)
      simp only [projects]
      rw [f.resets (f.proj q) (f.proj r)]
    · exact ih tail _ _

theorem length_join (fs : List (Certificate Q A step)) :
    (joinWords step fs).length = (fs.map (fun f => f.word.length)).sum := by
  induction fs with
  | nil => rfl
  | cons f fs ih =>
    change (f.word ++ joinWords step fs).length = f.word.length + _
    rw [List.length_append, ih]
    rfl

theorem separating_reset (fs : List (Certificate Q A step))
    (sep : ∀ q r : Q, (∀ f ∈ fs, f.proj q = f.proj r) → q = r) :
    ∃ w : List A, w.length = (fs.map (fun f => f.word.length)).sum ∧
      ∀ q r : Q, run step q w = run step r w :=
  ⟨_, length_join step fs, fun q r => sep _ _ (fun f hf => joint step fs f hf q r)⟩
#print axioms separating_reset
end Cerny.Factors

