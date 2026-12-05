import Std

namespace Cerny

variable {Q A : Type} (step : Q → A → Q)

def run (x : Q) (w : List A) : Q := w.foldl step x

theorem run_append (x : Q) (a b : List A) :
    run step x (a ++ b) = run step (run step x a) b := by
  simp [run, List.foldl_append]

def Image (S : Q → Prop) (w : List A) (x : Q) : Prop :=
  ∃ a, S a ∧ run step a w = x

def Collides (S : Q → Prop) (w : List A) : Prop :=
  ∃ a b, S a ∧ S b ∧ a ≠ b ∧ run step a w = run step b w

def Shortest (S : Q → Prop) (w : List A) : Prop :=
  Collides step S w ∧ ∀ v, Collides step S v → w.length ≤ v.length

theorem lift_collision {S : Q → Prop} {a b : List A}
    (h : Collides step (Image step S a) b) : Collides step S (a ++ b) := by
  obtain ⟨x,y,⟨p,hp,ep⟩,⟨q,hq,eq⟩,hne,hxy⟩ := h
  refine ⟨p,q,hp,hq,?_,?_⟩
  · intro e
    subst q
    exact hne (ep.symm.trans eq)
  · simpa only [run_append, ep, eq] using hxy

theorem private_pair {S : Q → Prop} (p t : List A)
    (ht : 0 < t.length) (h : Shortest step S (p ++ t)) :
    ∃ x y, Image step S p x ∧ Image step S p y ∧ x ≠ y ∧
      run step x t = run step y t ∧
      ∀ earlier : List A, earlier.length < p.length →
        ¬ (Image step S earlier x ∧ Image step S earlier y) := by
  obtain ⟨a,b,ha,hb,hab,merge⟩ := h.1
  have hlen := h.2
  have hne : run step a p ≠ run step b p := by
    intro e
    have bad := hlen p ⟨a,b,ha,hb,hab,e⟩
    simp only [List.length_append] at bad
    omega
  rw [run_append, run_append] at merge
  refine ⟨_,_,⟨a,ha,rfl⟩,⟨b,hb,rfl⟩,hne,merge,?_⟩
  intro earlier he both
  have bad := hlen (earlier ++ t) (lift_collision step
    ⟨_,_,both.1,both.2,hne,merge⟩)
  simp only [List.length_append] at bad
  omega

theorem hard_clique {S : Q → Prop} (p t : List A)
    (h : Shortest step S (p ++ t)) {x y : Q}
    (hx : Image step S p x) (hy : Image step S p y) (hne : x ≠ y)
    (v : List A) (short : v.length < t.length) :
    run step x v ≠ run step y v := by
  intro merge
  have bad := h.2 (p ++ v) (lift_collision step ⟨x,y,hx,hy,hne,merge⟩)
  simp only [List.length_append] at bad
  omega

#print axioms private_pair
#print axioms hard_clique
end Cerny
namespace Cerny
variable {Q A : Type} (step : Q → A → Q)

theorem shortest_exists {S : Q → Prop} (w : List A) (h : Collides step S w) :
    ∃ v, Shortest step S v ∧ v.length ≤ w.length := by
  classical
  generalize hl : w.length = n
  induction n using Nat.strongRecOn generalizing w with
  | ind n ih =>
    by_cases hs : ∀ v, Collides step S v → w.length ≤ v.length
    · exact ⟨w, ⟨h, hs⟩, Nat.le_of_eq hl⟩
    · have smaller : ∃ v, Collides step S v ∧ v.length < w.length := by
        apply Classical.byContradiction
        intro no
        apply hs
        intro v hv
        apply Nat.le_of_not_gt
        intro lt
        exact no ⟨v,hv,lt⟩
      obtain ⟨v,hv,lt⟩ := smaller
      obtain ⟨u,hu,leu⟩ := ih v.length (by omega) v hv rfl
      exact ⟨u,hu,by omega⟩

theorem from_reset {S : Q → Prop} (w : List A) (z : Q)
    (reset : ∀ x, run step x w = z)
    (nontrivial : ∃ x y, S x ∧ S y ∧ x ≠ y) :
    ∃ v, Shortest step S v ∧ v.length ≤ w.length := by
  obtain ⟨x,y,hx,hy,hne⟩ := nontrivial
  exact shortest_exists step w ⟨x,y,hx,hy,hne,(reset x).trans (reset y).symm⟩

#print axioms from_reset
end Cerny

namespace Cerny
variable {Q A : Type} (step : Q → A → Q)

theorem exact_bottleneck {S : Q → Prop} (p t : List A)
    (ht : 0 < t.length) (h : Shortest step S (p ++ t)) :
    ∃ x y, Image step S p x ∧ Image step S p y ∧ x ≠ y ∧
      run step x t = run step y t ∧
      ∀ v : List A, run step x v = run step y v → t.length ≤ v.length := by
  obtain ⟨x,y,hx,hy,ne,e,_⟩ := private_pair step p t ht h
  refine ⟨x,y,hx,hy,ne,e,?_⟩
  intro v hv
  exact Nat.le_of_not_gt (fun lt => hard_clique step p t h hx hy ne v lt hv)

-- The list may contain duplicates. Removing the head after merging it
-- with another entry gives a shorter list covering the entire image.
theorem merge_list (B : Nat)
    (merge : ∀ x y : Q, x ≠ y → ∃ w : List A, w.length ≤ B ∧
                  run step x w = run step y w)
    (k : Nat) (x : Q) (xs : List Q) (len : xs.length = k) :
    ∃ w : List A, w.length ≤ k * B ∧
      ∀ y ∈ x :: xs, run step y w = run step x w := by
  induction k generalizing x xs with
  | zero =>
    have : xs = [] := List.eq_nil_of_length_eq_zero len
    subst xs
    exact ⟨[],by simp,by simp⟩
  | succ k ih =>
    cases xs with
    | nil => simp at len
    | cons b ys =>
      have hs : ∃ v : List A, v.length ≤ B ∧ run step x v = run step b v := by
        by_cases eq : x = b
        · exact ⟨[],by simp,by rw [eq]⟩
        · exact merge x b eq
      obtain ⟨v,lv,fuse⟩ := hs
      obtain ⟨w,lw,allw⟩ := ih (run step b v) (ys.map (fun a => run step a v))
        (by simpa using len)
      refine ⟨v ++ w, ?_, ?_⟩
      · simp only [List.length_append, Nat.succ_mul]
        omega
      · intro y hy
        simp only [run_append]
        rcases List.mem_cons.mp hy with eq | tail
        · rw [eq]
        · rw [fuse]
          apply allw
          rcases List.mem_cons.mp tail with eq | rest
          · rw [eq]
            exact List.Mem.head _
          · exact List.Mem.tail _ (List.mem_map.mpr ⟨y,rest,rfl⟩)

theorem square_of_pair_radius (x : Q) (xs : List Q)
    (covers : ∀ y, y ∈ x :: xs)
    (bound : ∀ p q : Q, p ≠ q → ∃ w : List A, w.length ≤ xs.length ∧
       run step p w = run step q w) :
    ∃ w : List A, w.length ≤ xs.length * xs.length ∧
      ∀ y, run step y w = run step x w := by
  obtain ⟨w,lw,hs⟩ := merge_list step xs.length bound xs.length x xs rfl
  exact ⟨w,lw,fun y => hs y (covers y)⟩

#print axioms exact_bottleneck
#print axioms square_of_pair_radius
end Cerny
