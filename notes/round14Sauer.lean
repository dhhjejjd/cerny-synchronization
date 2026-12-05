import Std
namespace Cerny.Sauer
inductive Fam : Nat → Type
| leaf : Bool → Fam 0
| node : Fam n → Fam n → Fam (n+1)
def union : Fam n → Fam n → Fam n
| .leaf a,.leaf b => .leaf (a || b)
| .node a b,.node c d => .node (union a c) (union b d)
def inter : Fam n → Fam n → Fam n
| .leaf a,.leaf b => .leaf (a && b)
| .node a b,.node c d => .node (inter a c) (inter b d)
def count : Fam n → Nat
| .leaf a => if a then 1 else 0
| .node a b => count a + count b
theorem split_count (a b : Fam n) :
    count (union a b) + count (inter a b) = count a + count b := by
  induction a with
  | leaf a => cases b with | leaf b => cases a <;> cases b <;> rfl
  | node a b ia ib =>
    cases ‹Fam (_+1)› with
    | node c d => simp only [union,inter,count]; have := ia c; have := ib d; omega

-- A pattern fixes selected coordinates and leaves the others unrestricted.
inductive Pat : Nat → Type
| nil : Pat 0
| cons : Option Bool → Pat n → Pat (n+1)
def realizes : Fam n → Pat n → Prop
| .leaf b,.nil => b = true
| .node a b,.cons x p => match x with
  | none => realizes a p ∨ realizes b p
  | some false => realizes a p
  | some true => realizes b p
theorem union_real (a b : Fam n) (p : Pat n) :
    realizes (union a b) p ↔ realizes a p ∨ realizes b p := by
  induction p with
  | nil => cases a; cases b; simp [union,realizes]
  | cons x p ih =>
    cases a with | node a b =>
     cases ‹Fam (_+1)› with | node c d =>
      cases x with
      | none => simp only [union,realizes,ih]; grind
      | some x => cases x <;> simp [union,realizes,ih]
theorem inter_real (a b : Fam n) (p : Pat n) :
    realizes (inter a b) p → realizes a p ∧ realizes b p := by
  induction p with
  | nil => cases a; cases b; simp [inter,realizes]
  | cons x p ih =>
    cases a with | node a b =>
     cases ‹Fam (_+1)› with | node c d =>
      cases x with
      | none => intro h; rcases h with h|h
                · obtain ⟨l,r⟩ := ih a c h; exact ⟨Or.inl l, Or.inl r⟩
                · obtain ⟨l,r⟩ := ih b d h; exact ⟨Or.inr l, Or.inr r⟩
      | some x => cases x <;> apply ih

inductive Mask : Nat → Type
| nil : Mask 0
| cons : Bool → Mask n → Mask (n+1)
def size : Mask n → Nat
| .nil => 0
| .cons x s => (if x then 1 else 0) + size s
def agrees : Mask n → Pat n → Prop
| .nil,.nil => True
| .cons x s,.cons y p => x = y.isSome ∧ agrees s p
def shattered (a : Fam n) (s : Mask n) := ∀ p, agrees s p → realizes a p
def vc (a : Fam n) (d : Nat) := ∀ s, shattered a s → size s < d
theorem vc_union {a b : Fam n} (h : vc (.node a b) d) : vc (union a b) d := by
  intro s hs
  suffices hh : shattered (.node a b) (.cons false s) by simpa [size] using h _ hh
  intro p hp
  cases p with | cons x p =>
   cases x with
   | none => exact (union_real a b p).mp (hs p hp.2)
   | some x => cases hp.1
theorem vc_inter {a b : Fam n} (h : vc (.node a b) (d+1)) : vc (inter a b) d := by
  intro s hs
  have hh : shattered (.node a b) (.cons true s) := by
    intro p hp
    cases p with | cons x p =>
     cases x with
     | none => cases hp.1
     | some x => obtain ⟨l,r⟩ := inter_real a b p (hs p hp.2)
                 cases x <;> assumption
  have := h _ hh
  simp [size] at this
  omega

def bound : Nat → Nat → Nat
| _,0 => 0
| 0,_+1 => 1
| n+1,d+1 => bound n (d+1) + bound n d
theorem sauer (a : Fam n) (d : Nat) (h : vc a d) : count a ≤ bound n d := by
  induction n generalizing d with
  | zero =>
    cases a with | leaf x =>
     cases d with
     | zero =>
       cases x with
       | false => decide
       | true => have hh : shattered (.leaf true) .nil := by intro p _; cases p; rfl
                 exact False.elim (Nat.not_lt_zero _ (h _ hh))
     | succ d => cases x <;> simp [count,bound]
  | succ n ih =>
    cases a with | node a b =>
     cases d with
     | zero =>
       have hu := ih (union a b) 0 (vc_union h)
       have hi := ih (inter a b) 0 (vc_inter (d:=0) (by intro s hs; have := h s hs; omega))
       have := split_count a b
       simp only [bound,count] at *
       omega
     | succ d =>
       have hu := ih (union a b) _ (vc_union h)
       have hi := ih (inter a b) _ (vc_inter h)
       have := split_count a b
       simp only [bound,count]
       omega
#print axioms sauer
end Cerny.Sauer

namespace Cerny.Sauer
theorem bound_one (n : Nat) : bound n 1 = 1 := by
  induction n with
  | zero => rfl
  | succ n ih => change bound n 1 + bound n 0 = 1; simp [ih,bound]
theorem bound_two (n : Nat) : bound n 2 = n+1 := by
  induction n with
  | zero => rfl
  | succ n ih => change bound n 2 + bound n 1 = _; rw [ih,bound_one]
theorem bound_three (n : Nat) : 2 * bound n 3 = n*n+n+2 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change 2*(bound n 3 + bound n 2) = _
    rw [bound_two]
    simp only [Nat.add_mul,Nat.mul_add,Nat.one_mul,Nat.mul_one] at *
    omega
theorem vc_two_count (a : Fam n) (h : vc a 3) : 2*count a ≤ n*n+n+2 := by
  have := sauer a 3 h
  have := bound_three n
  omega
#print axioms vc_two_count
end Cerny.Sauer

namespace Cerny.Sauer
-- Encode a row by its n binary coordinates. Supports of indicator
-- families can be compared or packed without enumerating the cube.
inductive Row : Nat → Type
| nil : Row 0
| cons : Bool → Row n → Row (n+1)

def member : Fam n → Row n → Prop
| .leaf b,.nil => b = true
| .node a _,.cons false r => member a r
| .node _ b,.cons true r => member b r

theorem pack {a b c : Fam n}
    (sub : ∀ r, member a r ∨ member b r → member c r)
    (disj : ∀ r, member a r → member b r → False) :
    count a + count b ≤ count c := by
  induction n with
  | zero =>
    cases a with | leaf a =>
     cases b with | leaf b =>
      cases c with | leaf c =>
       specialize sub .nil
       specialize disj .nil
       cases a <;> cases b <;> cases c <;> simp_all [count,member]
  | succ n ih =>
    cases a with | node a b =>
     cases ‹Fam (_+1)› with | node e f =>
      cases ‹Fam (_+1)› with | node g h =>
       have l : count a + count g ≤ count e := ih
         (fun r => sub (.cons false r)) (fun r => disj (.cons false r))
       have r : count b + count h ≤ count f := ih
         (fun r => sub (.cons true r)) (fun r => disj (.cons true r))
       simp only [count]
       omega

theorem oriented_capacity {a b : Fam m} (ha : vc a 3) (hb : vc b 3) :
    count (.node a b) ≤ m*m+m+2 := by
  have := vc_two_count a ha
  have := vc_two_count b hb
  simp only [count]
  omega

-- m = number of coordinates other than the distinguished root.
theorem rooted_path_square {a b : Fam m} {used padding : Fam (m+1)}
    (ha : vc a 3) (hb : vc b 3)
    (sub : ∀ r, member used r ∨ member padding r → member (.node a b) r)
    (disj : ∀ r, member used r → member padding r → False)
    (pad : m+2 ≤ count padding) :
    count used ≤ m*m := by
  have h := pack sub disj
  have cap := oriented_capacity ha hb
  omega
#print axioms rooted_path_square
end Cerny.Sauer

namespace Cerny.Sauer
def noneRows : (n : Nat) → Fam n
| 0 => .leaf false
| n+1 => .node (noneRows n) (noneRows n)
def singleRow (x : Bool) : (n : Nat) → Fam n
| 0 => .leaf true
| n+1 => if x then .node (noneRows n) (singleRow x n)
         else .node (singleRow x n) (noneRows n)
-- Either empty or a singleton among the m non-root positions.
def atMostOne : (n : Nat) → Fam n
| 0 => .leaf true
| n+1 => .node (atMostOne n) (singleRow false n)
def paddingRows (m : Nat) : Fam (m+1) := .node (atMostOne m) (singleRow true m)
theorem none_count (n : Nat) : count (noneRows n) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [noneRows,count,ih]
theorem one_count (x : Bool) (n : Nat) : count (singleRow x n) = 1 := by
  induction n with
  | zero => rfl
  | succ n ih => cases x <;> simp [singleRow,count,ih,none_count]
theorem atMostOne_count (n : Nat) : count (atMostOne n) = n+1 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [atMostOne,count,ih,one_count]
theorem concrete_padding_square {a b : Fam m} {used : Fam (m+1)}
    (ha : vc a 3) (hb : vc b 3)
    (sub : ∀ r, member used r ∨ member (paddingRows m) r → member (.node a b) r)
    (disj : ∀ r, member used r → member (paddingRows m) r → False) :
    count used ≤ m*m := by
  apply rooted_path_square ha hb sub disj
  simp [paddingRows,count,atMostOne_count,one_count]
#print axioms concrete_padding_square
end Cerny.Sauer
namespace Cerny.Paths
inductive Path {E : Type} (edge : E → E → Prop) : E → E → List E → Prop
| done (x : E) : Path edge x x []
| step (link : edge x y) (tail : Path edge y z xs) : Path edge x z (x::xs)

theorem suffix {edge : E → E → Prop} {w : List E} (h : Path edge s t w)
    (mem : x ∈ w) : ∃ v, Path edge x t v ∧ v.length ≤ w.length := by
  induction h with
  | done => simp at mem
  | step link rest ih =>
    rcases List.mem_cons.mp mem with eq | inside
    · subst x; exact ⟨_,.step link rest,Nat.le_refl _⟩
    · obtain ⟨v,hv,lv⟩ := ih inside
      exact ⟨v,hv,by simp; omega⟩

theorem shortest_nodup {edge : E → E → Prop} (w : List E) (h : Path edge s t w)
    (best : ∀ v, Path edge s t v → w.length ≤ v.length) : w.Nodup := by
  induction h with
  | done => exact .nil
  | step link rest ih =>
    apply List.nodup_cons.mpr
    constructor
    · intro mem
      obtain ⟨v,hv,lv⟩ := suffix rest mem
      have := best v hv
      simp only [List.length_cons] at *
      omega
    · apply ih
      intro v hv
      have hh := best _ (.step link hv)
      simpa using hh

theorem interior_not_start {edge : E → E → Prop} {starts : E → Prop}
    (_first : edge s y) (rest : Path edge y t xs)
    (best : ∀ x, starts x → ∀ v, Path edge x t v → (s::xs).length ≤ v.length)
    (mem : x ∈ xs) : ¬starts x := by
  intro hx
  obtain ⟨v,hv,lv⟩ := suffix rest mem
  have := best x hx v hv
  simp only [List.length_cons] at *
  omega
#print axioms shortest_nodup
end Cerny.Paths
namespace Cerny.Sauer
def rows : Fam n → List (Row n)
| .leaf x => if x then [.nil] else []
| .node a b => (rows a).map (.cons false) ++ (rows b).map (.cons true)
theorem rows_length (a : Fam n) : (rows a).length = count a := by
  induction a with
  | leaf x => cases x <;> rfl
  | node a b ia ib => simp [rows,count,ia,ib]
theorem rows_member (a : Fam n) (r : Row n) : r ∈ rows a ↔ member a r := by
  induction a with
  | leaf x => cases x <;> cases r <;> simp [rows,member]
  | node a b ia ib =>
    cases r with | cons x r =>
      cases x <;> simp [rows,member,List.mem_map,ia,ib]
theorem rows_nodup (a : Fam n) : (rows a).Nodup := by
  induction a with
  | leaf x => cases x <;> simp [rows]
  | node a b ia ib =>
    apply List.pairwise_append.mpr
    refine ⟨?_,?_,?_⟩
    · exact ia.map _ (by intro u v h eq; cases eq; exact h rfl)
    · exact ib.map _ (by intro u v h eq; cases eq; exact h rfl)
    · intro x hx y hy eq
      obtain ⟨u,_,rfl⟩ := List.mem_map.mp hx
      obtain ⟨v,_,rfl⟩ := List.mem_map.mp hy
      cases eq
theorem shortest_path_square {a b : Fam m} {edge : Row (m+1) → Row (m+1) → Prop}
    (w : List (Row (m+1))) (h : Cerny.Paths.Path edge s t w)
    (best : ∀ v, Cerny.Paths.Path edge s t v → w.length ≤ v.length)
    (ha : vc a 3) (hb : vc b 3)
    (sub : ∀ r, r ∈ w ∨ member (paddingRows m) r → member (.node a b) r)
    (disj : ∀ r ∈ w, ¬member (paddingRows m) r) : w.length ≤ m*m := by
  have nd := Cerny.Paths.shortest_nodup w h best
  have joined : (w ++ rows (paddingRows m)).Nodup := List.pairwise_append.mpr
      ⟨nd,rows_nodup _,fun x hx y hy eq => disj x hx (eq ▸ (rows_member _ _).mp hy)⟩
  have sub' : w ++ rows (paddingRows m) ⊆ rows (.node a b) := by
    intro r hr
    exact (rows_member _ _).mpr (sub r ((List.mem_append.mp hr).imp id ((rows_member _ _).mp)))
  have bound := joined.length_le_of_subset sub'
  simp only [List.length_append,rows_length] at bound
  have cap := oriented_capacity ha hb
  simp only [paddingRows,count,atMostOne_count,one_count] at bound cap
  omega
#print axioms shortest_path_square
end Cerny.Sauer

namespace Cerny.Sauer
/-- The anchor defining the two VC slices is independent of the rows
used for padding, in particular independent of the first visited singleton. -/
theorem shortest_path_square_any_padding {a b : Fam m} {pad : Fam (m+1)}
    {edge : Row (m+1) → Row (m+1) → Prop}
    (w : List (Row (m+1))) (h : Cerny.Paths.Path edge s t w)
    (best : ∀ v, Cerny.Paths.Path edge s t v → w.length ≤ v.length)
    (ha : vc a 3) (hb : vc b 3)
    (sub : ∀ r, r ∈ w ∨ member pad r → member (.node a b) r)
    (disj : ∀ r ∈ w, ¬member pad r) (reserve : m+2 ≤ count pad) :
    w.length ≤ m*m := by
  have nd := Cerny.Paths.shortest_nodup w h best
  have joined : (w ++ rows pad).Nodup := List.pairwise_append.mpr
      ⟨nd,rows_nodup _,fun x hx y hy eq => disj x hx (eq ▸ (rows_member _ _).mp hy)⟩
  have sub' : w ++ rows pad ⊆ rows (.node a b) := by
    intro r hr
    exact (rows_member _ _).mpr (sub r ((List.mem_append.mp hr).imp id ((rows_member _ _).mp)))
  have hbnd := joined.length_le_of_subset sub'
  simp only [List.length_append,rows_length] at hbnd
  have cap := oriented_capacity ha hb
  omega
#print axioms shortest_path_square_any_padding
end Cerny.Sauer
namespace Cerny.Sauer
/-- Empty, full and every singleton row. Defined for two or more
coordinates, so the two children in the second slice are distinct. -/
def allSpecial (k : Nat) : Fam ((k+1)+1) :=
  .node (atMostOne (k+1)) (.node (singleRow false k) (singleRow true k))

theorem multisource_square {a b : Fam (k+1)} {edge : Row ((k+1)+1) → Row ((k+1)+1) → Prop}
    {seed : Row ((k+1)+1) → Prop} (hs : seed s)
    (first : edge s y) (rest : Cerny.Paths.Path edge y t xs)
    (best : ∀ x, seed x → ∀ v, Cerny.Paths.Path edge x t v → (s::xs).length ≤ v.length)
    (ha : vc a 3) (hb : vc b 3)
    (cover : ∀ r, r ∈ xs ∨ member (allSpecial k) r → member (.node a b) r)
    (special : ∀ r ∈ xs, member (allSpecial k) r → seed r) :
    (s::xs).length ≤ (k+1)*(k+1) := by
  have nd := Cerny.Paths.shortest_nodup (s::xs) (.step first rest) (best s hs)
  have d : ∀ r ∈ xs, ¬member (allSpecial k) r := fun r hr sp =>
    Cerny.Paths.interior_not_start first rest best hr (special r hr sp)
  have joined : (xs ++ rows (allSpecial k)).Nodup := List.pairwise_append.mpr
      ⟨(List.nodup_cons.mp nd).2,rows_nodup _,fun x hx y hy eq => d x hx (eq ▸ (rows_member _ _).mp hy)⟩
  have sub' : xs ++ rows (allSpecial k) ⊆ rows (.node a b) := by
    intro r hr
    exact (rows_member _ _).mpr (cover r ((List.mem_append.mp hr).imp id ((rows_member _ _).mp)))
  have hbnd := joined.length_le_of_subset sub'
  simp only [List.length_append,rows_length,allSpecial,count,atMostOne_count,one_count] at hbnd
  have cap := oriented_capacity ha hb
  simp only [count] at cap
  simp only [List.length_cons]
  omega
#print axioms multisource_square
end Cerny.Sauer
