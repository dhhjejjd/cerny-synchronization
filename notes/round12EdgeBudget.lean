import Std

namespace Cerny.EdgeBudget
variable {E A : Type}
-- Each transition is an image edge, or none if the endpoints coincide.
def walk (next : E → A → Option E) : Option E → List A → Option E
  | s, [] => s
  | s, a :: w => walk next (s.bind (fun x => next x a)) w

theorem gone (next : E → A → Option E) (w : List A) :
    walk next none w = none := by
  induction w with
  | nil => rfl
  | cons a w ih => exact ih

def Exact (next : E → A → Option E) (d : E → Nat) : Prop :=
  ∀ e, (∃ w, w.length = d e ∧ walk next (some e) w = none) ∧
    ∀ v, walk next (some e) v = none → d e ≤ v.length

theorem descent (next : E → A → Option E) (d : E → Nat) (hd : Exact next d)
    (e : E) (hl : 1 < d e) : ∃ f, d f + 1 = d e := by
  obtain ⟨⟨w,lw,hw⟩,minimal⟩ := hd e
  cases w with
  | nil => simp at lw; omega
  | cons a w =>
    cases hn : next e a with
    | none =>
      have hb := minimal [a] (by simp [walk,hn])
      simp at hb
      omega
    | some f =>
      have htail : walk next (some f) w = none := by simpa [walk,hn] using hw
      have hmin := (hd f).2 w htail
      obtain ⟨v,lv,hv⟩ := (hd f).1
      have he := minimal (a :: v) (by simpa [walk,hn] using hv)
      simp only [List.length_cons] at lw he
      exact ⟨f,by omega⟩

theorem intermediate (d : E → Nat)
    (down : ∀ e, 1 < d e → ∃ f, d f + 1 = d e)
    (i : Nat) (e : E) (hi : d e ≥ i+1) : ∃ f, d f = i+1 := by
  generalize hn : d e = n
  induction n using Nat.strongRecOn generalizing e with
  | ind n ih =>
    by_cases eq : d e = i+1
    · exact ⟨e,eq⟩
    · obtain ⟨f,hf⟩ := down e (by omega)
      exact ih (d f) (by omega) f (by omega) rfl

theorem outside_budget (next : E → A → Option E) (d : E → Nat)
    (hd : Exact next d) (family : E → Prop) (outside : List E)
    (covers : ∀ f, ¬family f → f ∈ outside)
    (e : E) (least : ∀ f, family f → d e ≤ d f) :
    d e ≤ outside.length + 1 := by
  have sub : List.range (d e - 1) ⊆ outside.map (fun f => d f - 1) := by
    intro i hi
    have low := List.mem_range.mp hi
    obtain ⟨f,hf⟩ := intermediate d (descent next d hd) i e (by omega)
    apply List.mem_map.mpr
    refine ⟨f,covers f (fun yes => ?_),by omega⟩
    have bad := least f yes
    omega
  have h := (List.nodup_range (n := d e - 1)).length_le_of_subset sub
  simp only [List.length_range,List.length_map] at h
  omega

#print axioms outside_budget
end Cerny.EdgeBudget
namespace Cerny.EdgeBudget
variable {E A : Type}

theorem shortest_walk (next : E → A → Option E) (e : E) (w : List A)
    (hw : walk next (some e) w = none) :
    ∃ v, walk next (some e) v = none ∧
      ∀ t, walk next (some e) t = none → v.length ≤ t.length := by
  classical
  generalize hl : w.length = n at *
  induction n using Nat.strongRecOn generalizing w with
  | ind n ih =>
    by_cases ok : ∀ t, walk next (some e) t = none → w.length ≤ t.length
    · exact ⟨w,hw,ok⟩
    · have shorter : ∃ t, walk next (some e) t = none ∧ t.length < w.length := by
        apply Classical.byContradiction
        intro no
        apply ok
        intro t ht
        exact Nat.le_of_not_gt (fun lt => no ⟨t,ht,lt⟩)
      obtain ⟨t,ht,lt⟩ := shorter
      exact ih t.length (by omega) t ht rfl

theorem exact_exists (next : E → A → Option E)
    (sync : ∀ e, ∃ w, walk next (some e) w = none) : ∃ d, Exact next d := by
  classical
  have h : ∀ e, ∃ v, walk next (some e) v = none ∧
      ∀ t, walk next (some e) t = none → v.length ≤ t.length := by
    intro e
    obtain ⟨w,hw⟩ := sync e
    exact shortest_walk next e w hw
  refine ⟨fun e => (h e).choose.length, fun e => ?_⟩
  exact ⟨⟨(h e).choose,rfl,(h e).choose_spec.1⟩,(h e).choose_spec.2⟩

#print axioms exact_exists
end Cerny.EdgeBudget
namespace Cerny.EdgeBudget
variable {Q E A : Type}

-- Undirected edges can be labelled using a single arbitrary orientation.
def Represents (left right : E → Q) (p q : Q) : Option E → Prop
  | none => p = q
  | some e => (p = left e ∧ q = right e) ∨ (q = left e ∧ p = right e)

theorem walk_rep (step : Q → A → Q) (next : E → A → Option E) (left right : E → Q)
    (law : ∀ e a, Represents left right (step (left e) a) (step (right e) a) (next e a))
    (w : List A) (s : Option E) (p q : Q) (rep : Represents left right p q s) :
    Represents left right (w.foldl step p) (w.foldl step q) (walk next s w) := by
  induction w generalizing s p q with
  | nil => exact rep
  | cons a w ih =>
    apply ih
    cases s with
    | none => exact congrArg (fun x => step x a) rep
    | some e =>
      change Represents left right (step p a) (step q a) (next e a)
      rcases rep with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
      · exact law e a
      · have hh := law e a
        cases hnext : next e a <;> rw [hnext] at hh
        · exact Eq.symm hh
        · rcases hh with ⟨h1,h2⟩ | ⟨h1,h2⟩
          · exact Or.inr ⟨h1,h2⟩
          · exact Or.inl ⟨h1,h2⟩

theorem exact_from_state_reset (step : Q → A → Q) (next : E → A → Option E)
    (left right : E → Q) (distinct : ∀ e, left e ≠ right e)
    (law : ∀ e a, Represents left right (step (left e) a) (step (right e) a) (next e a))
    (reset : List A) (z : Q) (hr : ∀ p, reset.foldl step p = z) :
    ∃ d, Exact next d := by
  apply exact_exists
  intro e
  refine ⟨reset,?_⟩
  have hh := walk_rep step next left right law reset (some e) (left e) (right e)
    (Or.inl ⟨rfl,rfl⟩)
  rw [hr,hr] at hh
  cases hw : walk next (some e) reset with
  | none => rfl
  | some f =>
    rw [hw] at hh
    rcases hh with ⟨h1,h2⟩ | ⟨h1,h2⟩ <;> exact False.elim (distinct f (h1.symm.trans h2))

#print axioms exact_from_state_reset
end Cerny.EdgeBudget
namespace Cerny.EdgeBudget
variable {Q E A : Type}

theorem least_in_family (family : E → Prop) (d : E → Nat) (e : E) (he : family e) :
    ∃ f, family f ∧ ∀ g, family g → d f ≤ d g := by
  classical
  generalize hn : d e = n
  induction n using Nat.strongRecOn generalizing e with
  | ind n ih =>
    by_cases hs : ∃ g, family g ∧ d g < d e
    · obtain ⟨g,hg,lt⟩ := hs
      exact ih (d g) (by omega) g hg rfl
    · exact ⟨e,he,fun g hg => Nat.le_of_not_gt (fun lt => hs ⟨g,hg,lt⟩)⟩

theorem short_family_merge (step : Q → A → Q) (next : E → A → Option E)
    (left right : E → Q) (distinct : ∀ e, left e ≠ right e)
    (law : ∀ e a, Represents left right (step (left e) a) (step (right e) a) (next e a))
    (reset : List A) (z : Q) (hr : ∀ p, reset.foldl step p = z)
    (family : E → Prop) (nonempty : ∃ e, family e) (outside : List E)
    (covers : ∀ f, ¬family f → f ∈ outside) :
    ∃ e, family e ∧ ∃ w : List A, w.length ≤ outside.length + 1 ∧
      w.foldl step (left e) = w.foldl step (right e) := by
  obtain ⟨d,hd⟩ := exact_from_state_reset step next left right distinct law reset z hr
  obtain ⟨g,hg⟩ := nonempty
  obtain ⟨e,he,least⟩ := least_in_family family d g hg
  obtain ⟨w,hl,hw⟩ := (hd e).1
  refine ⟨e,he,w,?_,?_⟩
  · rw [hl]
    exact outside_budget next d hd family outside covers e least
  · have rep := walk_rep step next left right law w (some e) (left e) (right e)
        (Or.inl ⟨rfl,rfl⟩)
    rw [hw] at rep
    exact rep

#print axioms short_family_merge
end Cerny.EdgeBudget
namespace Cerny.EdgeBudget
variable {Q E A : Type}

def price (m : Nat) : Nat → Nat
  | 0 => 0
  | j+1 => price m j + (m-(j+1)+1)

theorem price_mono (m : Nat) {a b : Nat} (h : a ≤ b) : price m a ≤ price m b := by
  induction h with
  | refl => exact Nat.le_refl _
  | step _ ih => simp only [price]; omega

theorem split_length (l : List E) (f : E → Bool) :
    (l.filter f).length + (l.filter (fun x => ! f x)).length = l.length := by
  induction l with
  | nil => rfl
  | cons x xs ih => cases h : f x <;> simp [h] <;> omega

theorem walk_append (next : E → A → Option E) (s : Option E) (u v : List A) :
    walk next s (u++v) = walk next (walk next s u) v := by
  induction u generalizing s with
  | nil => rfl
  | cons a u ih => exact ih _

theorem kill_edges (next : E → A → Option E) (d : E → Nat) (hd : Exact next d)
    (all : List E) (uniq : all.Nodup) (full : ∀ e, e ∈ all)
    (f : E → Bool) :
    ∃ w : List A, w.length ≤ price all.length (all.filter f).length ∧
      ∀ e, f e = true → walk next (some e) w = none := by
  classical
  generalize hn : (all.filter f).length = n
  induction n using Nat.strongRecOn generalizing f with
  | ind n ih =>
    let inside := all.filter f
    let out := all.filter (fun e => !f e)
    have inside_mem (e : E) : e ∈ inside ↔ f e = true := by simp [inside,full]
    by_cases nonempty : ∃ e, f e = true
    · obtain ⟨g,hg⟩ := nonempty
      obtain ⟨e,he,least⟩ := least_in_family (fun x => f x = true) d g hg
      have lim := outside_budget next d hd (fun x => f x = true) out
        (fun x hx => by simp [out, full,hx]) e least
      obtain ⟨u,lu,hu⟩ := (hd e).1
      let proj := fun a => walk next (some a) u
      let raw := inside.filterMap proj
      let keep := fun a => decide (a ∈ raw)
      have smallerRaw : raw.length < inside.length :=
        List.length_filterMap_lt_length_iff_exists.mpr ⟨e,(inside_mem e).mpr he,hu⟩
      have sub : all.filter keep ⊆ raw := by
        intro x hx
        simpa [keep] using (List.mem_filter.mp hx).2
      have nr : (all.filter keep).length ≤ raw.length :=
        List.Nodup.length_le_of_subset (List.Pairwise.filter keep uniq) sub
      have hi : inside.length = n := hn
      have small : (all.filter keep).length < n := by omega
      obtain ⟨v,lv,hv⟩ := ih _ small keep rfl
      refine ⟨u++v,?_,?_⟩
      · have sz : inside.length + out.length = all.length := split_length all f
        cases n with
        | zero => omega
        | succ n =>
          have pm := price_mono all.length (a := (all.filter keep).length) (b := n) (by omega)
          simp only [List.length_append,price]
          omega
      · intro a ha
        rw [walk_append]
        cases hp : walk next (some a) u with
        | none => exact gone next v
        | some b =>
          apply hv
          have mem : b ∈ raw := List.mem_filterMap.mpr ⟨a,(inside_mem a).mpr ha,hp⟩
          simp [keep,mem]
    · exact ⟨[],Nat.zero_le _, fun e he => False.elim (nonempty ⟨e,he⟩)⟩

inductive Path (left right : E → Q) (f : E → Bool) : Q → Q → Prop
  | refl (x) : Path left right f x x
  | edge (e) (h : f e = true) : Path left right f (left e) (right e)
  | rev {x y} : Path left right f x y → Path left right f y x
  | join {x y z} : Path left right f x y → Path left right f y z → Path left right f x z

theorem path_eq {left right : E → Q} {f : E → Bool} (g : Q → Q)
    (edgeEq : ∀ e, f e = true → g (left e) = g (right e)) {x y : Q}
    (h : Path left right f x y) : g x = g y := by
  induction h with
  | refl _ => rfl
  | edge e he => exact edgeEq e he
  | rev _ ih => exact ih.symm
  | join _ _ ih1 ih2 => exact ih1.trans ih2

theorem connected_support_reset (step : Q → A → Q) (next : E → A → Option E)
    (left right : E → Q) (distinct : ∀ e, left e ≠ right e)
    (law : ∀ e a, Represents left right (step (left e) a) (step (right e) a) (next e a))
    (reset : List A) (z : Q) (hr : ∀ p, reset.foldl step p = z)
    (all : List E) (uniq : all.Nodup) (full : ∀ e, e ∈ all)
    (f : E → Bool) (root : Q) (connected : ∀ x, Path left right f root x) :
    ∃ w : List A, w.length ≤ price all.length (all.filter f).length ∧
      ∀ x, w.foldl step root = w.foldl step x := by
  obtain ⟨d,hd⟩ := exact_from_state_reset step next left right distinct law reset z hr
  obtain ⟨w,lw,kill⟩ := kill_edges next d hd all uniq full f
  refine ⟨w,lw,fun x => path_eq (w.foldl step) (fun e he => ?_) (connected x)⟩
  have rep := walk_rep step next left right law w (some e) (left e) (right e)
      (Or.inl ⟨rfl,rfl⟩)
  rw [kill e he] at rep
  exact rep

#print axioms connected_support_reset
end Cerny.EdgeBudget

namespace Cerny.EdgeBudget
variable {Q E A : Type}

theorem path_mono {left right : E → Q} {f g : E → Bool} (incl : ∀ e, f e = true → g e = true)
    {x y : Q} (h : Path left right f x y) : Path left right g x y := by
  induction h with
  | refl _ => exact .refl _
  | edge e he => exact .edge e (incl e he)
  | rev _ ih => exact .rev ih
  | join _ _ ih jh => exact .join ih jh

theorem crosses {left right : E → Q} {f : E → Bool} (R : Q → Prop) {x y : Q}
    (h : Path left right f x y) (hx : ¬R x) (hy : R y) :
    ∃ e, (¬R (left e) ∧ R (right e)) ∨ (¬R (right e) ∧ R (left e)) := by
  classical
  apply Classical.byContradiction
  intro no
  have transport (a b : Q) (p : Path left right f a b) : R a ↔ R b := by
    induction p with
    | refl _ => rfl
    | edge e _ =>
      constructor
      · intro hl
        exact Classical.byContradiction (fun hr => no ⟨e,Or.inr ⟨hr,hl⟩⟩)
      · intro hr
        exact Classical.byContradiction (fun hl => no ⟨e,Or.inl ⟨hl,hr⟩⟩)
    | rev _ ih => exact ih.symm
    | join _ _ ih jh => exact ih.trans jh
  exact hx ((transport x y h).mpr hy)

theorem grow {left right : E → Q} (root : Q)
    (connected : ∀ x, Path left right (fun _ => true) root x)
    (rest : List Q) (used : List E) (hr : root ∉ rest)
    (f : E → Bool) (memf : ∀ e, f e = true ↔ e ∈ used)
    (reached : ∀ x, x ∉ rest → Path left right f root x) :
    ∃ (chosen : List E) (g : E → Bool), chosen.length ≤ used.length + rest.length ∧
      (∀ e, g e = true ↔ e ∈ chosen) ∧ ∀ x, Path left right g root x := by
  classical
  generalize hn : rest.length = n
  induction n using Nat.strongRecOn generalizing rest used f with
  | ind n ih =>
    by_cases empty : rest = []
    · exact ⟨used,f,by omega,memf,fun x => reached x (by simp [empty])⟩
    · obtain ⟨y,hy⟩ := List.exists_mem_of_ne_nil rest empty
      obtain ⟨e,cut⟩ := crosses (fun x => x ∈ rest) (connected y) hr hy
      let g := fun a => decide (a = e) || f a
      have incl (a : E) (ha : f a = true) : g a = true := by simp [g,ha]
      have eg : g e = true := by simp [g]
      have mg (a : E) : g a = true ↔ a ∈ e :: used := by
        simp [g,memf,List.mem_cons]
      have add (x : Q) (hx : x ∈ rest) (path : Path left right g root x) :
          ∃ (chosen : List E) (g : E → Bool), chosen.length ≤ used.length + n ∧
            (∀ a, g a = true ↔ a ∈ chosen) ∧ ∀ y, Path left right g root y := by
        let todo := rest.filter (fun a => decide (a ≠ x))
        have lt : todo.length < rest.length :=
          List.length_filter_lt_length_iff_exists.mpr ⟨x,hx,by simp⟩
        have rt : root ∉ todo := by
          intro ht
          exact hr (List.mem_filter.mp ht).1
        have reached' (a : Q) (ha : a ∉ todo) : Path left right g root a := by
          by_cases eq : a = x
          · simpa [eq] using path
          · exact path_mono incl (reached a (fun h => ha (List.mem_filter.mpr ⟨h,by simp [eq]⟩)))
        obtain ⟨picked,h,lh,mh,ph⟩ := ih _ (by omega : todo.length < n)
          todo (e :: used) rt g mg reached' rfl
        exact ⟨picked,h,by simp only [List.length_cons] at lh; omega,mh,ph⟩
      rcases cut with ⟨hl,hr'⟩ | ⟨hr',hl⟩
      · exact add _ hr' (.join (path_mono incl (reached _ hl)) (.edge e eg))
      · exact add _ hl (.join (path_mono incl (reached _ hr')) (.rev (.edge e eg)))

end Cerny.EdgeBudget
namespace Cerny.EdgeBudget
variable {Q E A : Type}

theorem connected_graph_reset (step : Q → A → Q) (next : E → A → Option E)
    (left right : E → Q) (distinct : ∀ e, left e ≠ right e)
    (law : ∀ e a, Represents left right (step (left e) a) (step (right e) a) (next e a))
    (reset : List A) (z : Q) (hr : ∀ p, reset.foldl step p = z)
    (all : List E) (uniq : all.Nodup) (full : ∀ e, e ∈ all)
    (root : Q) (others : List Q) (hrOut : root ∉ others) (vertices : ∀ x, x ∈ root :: others)
    (connected : ∀ x, Path left right (fun _ => true) root x) :
    ∃ w : List A, w.length ≤ price all.length others.length ∧
      ∀ x, w.foldl step root = w.foldl step x := by
  have reached (x : Q) (hx : x ∉ others) : Path left right (fun _ => false) root x := by
    rcases List.mem_cons.mp (vertices x) with eq | tail
    · rw [eq]; exact .refl _
    · exact False.elim (hx tail)
  obtain ⟨picked,g,lp,mg,pg⟩ := grow root connected others [] hrOut (fun _ => false)
    (by simp) reached
  have sub : all.filter g ⊆ picked := by
    intro a ha
    exact (mg a).mp (List.mem_filter.mp ha).2
  have size := List.Nodup.length_le_of_subset (List.Pairwise.filter g uniq) sub
  obtain ⟨w,lw,hw⟩ := connected_support_reset step next left right distinct law reset z hr
    all uniq full g root pg
  refine ⟨w,Nat.le_trans lw (price_mono _ ?_),hw⟩
  simp at lp
  omega

#print axioms connected_graph_reset
end Cerny.EdgeBudget
namespace Cerny.EdgeBudget
theorem price_formula (m t : Nat) (hm : t ≤ m) :
    2 * price m t + t*t = (2*m+1)*t := by
  induction t with
  | zero => simp [price]
  | succ t ih =>
    have prev := ih (by omega)
    have id : m - (t+1) + (t+1) = m := Nat.sub_add_cancel hm
    simp only [price,Nat.succ_mul,Nat.mul_succ,Nat.mul_add] at *
    omega

theorem price_square (m t : Nat) (hm : t ≤ m) (sparse : 2*m+1 ≤ 3*t) :
    price m t ≤ t*t := by
  have id := price_formula m t hm
  have bound := Nat.mul_le_mul_right t sparse
  rw [Nat.mul_assoc] at bound
  omega
#print axioms price_square
end Cerny.EdgeBudget
namespace Cerny.EdgeBudget
theorem price_square_sparse (m t : Nat) (sparse : 2*m+1 ≤ 3*t) :
    price m t ≤ t*t := by
  by_cases hm : t ≤ m
  · exact price_square m t hm sparse
  · have general (j : Nat) : price m j ≤ j*t := by
      induction j with
      | zero => simp [price]
      | succ j ih =>
        have bound : m-(j+1) + 1 ≤ t := by omega
        simp only [price,Nat.succ_mul]
        omega
    exact general t
#print axioms price_square_sparse
end Cerny.EdgeBudget

namespace Cerny.EdgeBudget
variable {Q E A : Type}

theorem connected_graph_square (step : Q → A → Q) (next : E → A → Option E)
    (left right : E → Q) (distinct : ∀ e, left e ≠ right e)
    (law : ∀ e a, Represents left right (step (left e) a) (step (right e) a) (next e a))
    (reset : List A) (z : Q) (hr : ∀ p, reset.foldl step p = z)
    (all : List E) (uniq : all.Nodup) (full : ∀ e, e ∈ all)
    (root : Q) (others : List Q) (hrOut : root ∉ others) (vertices : ∀ x, x ∈ root :: others)
    (connected : ∀ x, Path left right (fun _ => true) root x)
    (sparse : 2 * all.length + 1 ≤ 3 * others.length) :
    ∃ w : List A, w.length ≤ others.length * others.length ∧
      ∀ x, w.foldl step root = w.foldl step x := by
  obtain ⟨w, hw, hreset⟩ := connected_graph_reset step next left right distinct law
    reset z hr all uniq full root others hrOut vertices connected
  exact ⟨w, Nat.le_trans hw (price_square_sparse _ _ sparse), hreset⟩

#print axioms connected_graph_square
end Cerny.EdgeBudget
namespace Cerny.EdgeBudget
variable {H A Q : Type}
def Accept (L : H → List A → Prop) (s : Option H) (w : List A) : Prop :=
  match s with
  | none => True
  | some e => L e w

theorem quotient_accept (L : H → List A → Prop) (next : H → A → Option H)
    (empty : ∀ e, ¬L e [])
    (deriv : ∀ e a v, L e (a :: v) ↔ Accept L (next e a) v)
    (s : Option H) (w : List A) : Accept L s w ↔ walk next s w = none := by
  induction w generalizing s with
  | nil => cases s with
           | none => simp [walk,Accept]
           | some e => simp [walk,Accept,empty]
  | cons a v ih =>
    cases s with
    | none => simp [Accept,gone]
    | some e => exact (deriv e a v).trans (ih (next e a))

inductive BlockPath {I : Type} (X : I → Q → Prop) : Q → Q → Prop
  | refl (p) : BlockPath X p p
  | edge (i : I) (x y : Q) (hx : X i x) (hy : X i y) : BlockPath X x y
  | join {x y z} : BlockPath X x y → BlockPath X y z → BlockPath X x z

theorem language_quotient_reset {I : Type}
    (step : Q → A → Q) (X : I → Q → Prop) (label : I → H)
    (L : H → List A → Prop) (next : H → A → Option H)
    (empty : ∀ e, ¬L e [])
    (deriv : ∀ e a v, L e (a :: v) ↔ Accept L (next e a) v)
    (resettable : ∀ e, ∃ w, L e w)
    (sound : ∀ i w, L (label i) w → ∀ x y, X i x → X i y → w.foldl step x = w.foldl step y)
    (all : List H) (nd : all.Nodup) (cov : ∀ h, h ∈ all) (active : H → Bool)
    (listed : ∀ i, active (label i) = true) (root : Q) (K : Q → Prop)
    (conn : ∀ y, K y → BlockPath X root y) :
    ∃ w : List A, w.length ≤ price all.length (all.filter active).length ∧
      ∀ y, K y → w.foldl step root = w.foldl step y := by
  obtain ⟨d,hd⟩ := exact_exists next (fun e => by
    obtain ⟨w,hw⟩ := resettable e
    exact ⟨w,(quotient_accept L next empty deriv (some e) w).mp hw⟩)
  obtain ⟨w,hl,kill⟩ := kill_edges next d hd all nd cov active
  have allReset (i : I) := sound i w
    ((quotient_accept L next empty deriv (some (label i)) w).mpr (kill _ (listed i)))
  have along {x y} (h : BlockPath X x y) : w.foldl step x = w.foldl step y := by
    induction h with
    | refl _ => rfl
    | edge i x y hx hy => exact allReset i x y hx hy
    | join _ _ h1 h2 => exact h1.trans h2
  exact ⟨w,hl,fun y hy => along (conn y hy)⟩

#print axioms language_quotient_reset
end Cerny.EdgeBudget


