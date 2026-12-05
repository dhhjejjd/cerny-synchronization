import round14Sauer
namespace Cerny.Automaton
open Cerny.Sauer Cerny.Paths
inductive Ix : Nat → Type
| top : Ix (n+1)
| pop : Ix n → Ix (n+1)
deriving DecidableEq
def bit : Row n → Ix n → Bool
| .cons x _,.top => x
| .cons _ r,.pop i => bit r i
def tab : (n : Nat) → (Ix n → Bool) → Row n
| 0,_ => .nil
| n+1,f => .cons (f .top) (tab n (fun i => f (.pop i)))
theorem bit_tab (i : Ix n) (f : Ix n → Bool) : bit (tab n f) i = f i := by
  induction i with
  | top => rfl
  | pop i ih => apply ih
theorem row_ext {r s : Row n} (h : ∀ i, bit r i = bit s i) : r=s := by
  induction r with
  | nil => cases s; rfl
  | cons x r ih =>
    cases s with | cons y s =>
      have hx := h .top
      have hr := ih (fun i => h (.pop i))
      change x=y at hx
      rw [hx,hr]
def applyWord (step : Ix n → A → Ix n) (w : List A) (q : Ix n) := w.foldl step q
def fibre (step : Ix n → A → Ix n) (w : List A) (z : Ix n) := tab n (fun i => decide (applyWord step w i = z))
def full (n : Nat) := tab n (fun _ => true)
def empty (n : Nat) := tab n (fun _ => false)
def one (z : Ix n) := tab n (fun i => decide (i=z))
def edge (step : Ix n → A → Ix n) (r s : Row n) := ∃ a, ∀ i, bit s i = bit r (step i a)
theorem path_word {step : Ix n → A → Ix n} {r s : Row n} {xs}
    (h : Path (edge step) r s xs) : ∃ w, w.length = xs.length ∧
      ∀ i, bit s i = bit r (applyWord step w i) := by
  induction h with
  | done => exact ⟨[],rfl,fun _ => rfl⟩
  | step link _ ih =>
    obtain ⟨a,ha⟩ := link
    obtain ⟨v,lv,hv⟩ := ih
    exact ⟨v++[a],by simp [lv],fun i => (hv i).trans (by simpa [applyWord] using ha (applyWord step v i))⟩
theorem snoc {R : E → E → Prop} (p : Path R x y xs) (link : R y z) :
    Path R x z (xs++[y]) := by
  induction p with
  | done => exact .step link (.done _)
  | step l _ ih => exact .step l (ih link)
theorem word_path (step : Ix n → A → Ix n) (w : List A) (z : Ix n) :
    ∃ xs, Path (edge step) (one z) (fibre step w z) xs := by
  induction w with
  | nil => exact ⟨[],.done _⟩
  | cons a w ih =>
    obtain ⟨xs,h⟩ := ih
    exact ⟨_,snoc h ⟨a,fun i => by simp [fibre,bit_tab,applyWord] <;> rfl⟩⟩
theorem prefix_mem {R : E → E → Prop} (p : Path R x y xs) (hr : r ∈ xs) :
    ∃ v, Path R x r v := by
  induction p with
  | done => simp at hr
  | step l _ ih =>
    rcases List.mem_cons.mp hr with eq | mem
    · subst r; exact ⟨[],.done _⟩
    · obtain ⟨v,hv⟩ := ih mem; exact ⟨_,.step l hv⟩
def realRow (step : Ix n → A → Ix n) (z : Ix n) (r : Row n) := ∃ w, r=fibre step w z
theorem real_end {step : Ix n → A → Ix n} {z : Ix n}
    (hr : realRow step z r) (p : Path (edge step) r s xs) : realRow step z s := by
  obtain ⟨u,rfl⟩ := hr
  obtain ⟨w,_,hw⟩ := path_word p
  refine ⟨w++u,row_ext (fun i => ?_)⟩
  rw [hw]; simp [fibre,bit_tab,applyWord,List.foldl_append] <;> rfl
theorem minpath {R : E → E → Prop} {seed : E → Prop} {t : E}
    (ex : ∃ s xs, seed s ∧ Path R s t xs) :
    ∃ s xs, seed s ∧ Path R s t xs ∧
      ∀ x, seed x → ∀ v, Path R x t v → xs.length ≤ v.length := by
  classical
  obtain ⟨s,xs,hs,h⟩ := ex
  generalize eq : xs.length = d
  induction d using Nat.strongRecOn generalizing s xs with
  | ind d ih =>
    by_cases opt : ∀ x, seed x → ∀ v, Path R x t v → xs.length ≤ v.length
    · exact ⟨s,xs,hs,h,opt⟩
    · simp only [Classical.not_forall,Nat.not_le] at opt
      obtain ⟨x,hx,v,hv,lt⟩ := opt
      apply ih v.length (by omega) x v hx hv rfl
end Cerny.Automaton

namespace Cerny.Automaton
open Cerny.Sauer Cerny.Paths
theorem none_bad (r : Row n) : ¬member (noneRows n) r := by
  induction r with
  | nil => simp [noneRows,member]
  | cons b r ih => cases b <;> exact ih
theorem single_eq (b : Bool) (r : Row n) (h : member (singleRow b n) r) :
    ∀ i, bit r i=b := by
  induction r with
  | nil => intro i; cases i
  | cons x r ih =>
    cases b <;> cases x <;> first
      | exact False.elim (none_bad r h)
      | intro i; cases i with | top => rfl | pop j => exact ih h j
theorem one_shape (r : Row n) (h : member (atMostOne n) r) :
    (∀ i, bit r i=false) ∨ ∃ z, ∀ i, bit r i=decide (i=z) := by
  induction r with
  | nil => left; intro i; cases i
  | cons b r ih =>
    cases b with
    | false =>
      rcases ih h with zero | ⟨z,hz⟩
      · left; intro i; cases i with | top => rfl | pop j => exact zero j
      · right; refine ⟨.pop z,?_⟩
        intro i; cases i with
        | top => rfl
        | pop j => simpa [bit] using hz j
    | true =>
      right; refine ⟨.top,?_⟩
      intro i; cases i with | top => rfl | pop j => exact single_eq false r h j
theorem special_shape (r : Row ((k+1)+1)) (h : member (allSpecial k) r) :
    r=empty _ ∨ r=full _ ∨ ∃ z, r=one z := by
  cases r with | cons b r =>
   cases b with
   | false =>
     have hh : member (atMostOne _) (Row.cons false r) := h
     rcases one_shape _ hh with zero | ⟨z,hz⟩
     · left; exact row_ext (fun i => by rw [zero]; simp [empty,bit_tab])
     · right; right; exact ⟨z,row_ext (fun i => by rw [hz]; simp [one,bit_tab])⟩
   | true =>
     cases r with | cons b r =>
      cases b with
      | false =>
        right; right; refine ⟨.top,row_ext (fun i => ?_)⟩
        simp only [one,bit_tab]
        cases i with
        | top => rfl
        | pop j => cases j with | top => rfl | pop l => exact single_eq false r h l
      | true =>
        right; left; apply row_ext
        intro i; simp only [full,bit_tab]
        cases i with
        | top => rfl
        | pop j => cases j with | top => rfl | pop l => exact single_eq true r h l
end Cerny.Automaton

namespace Cerny.Automaton
open Cerny.Sauer Cerny.Paths
theorem early {R : E → E → Prop} (p : Path R x y xs) (hr : r ∈ xs) :
    ∃ v, Path R x r v ∧ v.length < xs.length := by
  induction p with
  | done => simp at hr
  | step l _ ih =>
    rcases List.mem_cons.mp hr with eq | mem
    · subst r; exact ⟨[],.done _,by simp⟩
    · obtain ⟨v,hv,lv⟩ := ih mem; exact ⟨_,.step l hv,by simpa using lv⟩

theorem reset_square {k : Nat} {A : Type}
    (step : Ix ((k+1)+1) → A → Ix ((k+1)+1)) (z : Ix ((k+1)+1))
    (reset : ∃ u, ∀ q, applyWord step u q=z)
    (a b : Fam (k+1)) (ha : vc a 3) (hb : vc b 3)
    (cover : ∀ r, realRow step z r ∨ member (allSpecial k) r → member (.node a b) r) :
    ∃ v, v.length ≤ (k+1)*(k+1) ∧ ∃ x, ∀ q, applyWord step v q=x := by
  let seed := fun r => realRow step z r ∧ ∃ x, r=one x
  obtain ⟨u,hu⟩ := reset
  obtain ⟨w,hw⟩ := word_path step u z
  have topEq : fibre step u z=full _ := row_ext (fun i => by simp [fibre,full,bit_tab,hu])
  rw [topEq] at hw
  obtain ⟨s,xs,hs,h,best⟩ := minpath (seed:=seed) ⟨_,_,⟨⟨[],rfl⟩,z,rfl⟩,hw⟩
  obtain ⟨v,lv,hv⟩ := path_word h
  obtain ⟨x,hx⟩ := hs.2
  refine ⟨v,?_,x,fun q => ?_⟩
  · rw [lv]
    cases xs with
    | nil => simp
    | cons hd tl =>
      cases h with | step first rest =>
       apply multisource_square hs first rest best ha hb
       · intro r hr
         apply cover
         rcases hr with mem | sp
         · obtain ⟨v,hv⟩ := prefix_mem rest mem
           exact Or.inl (real_end hs.1 (.step first hv))
         · exact Or.inr sp
       · intro r mem sp
         obtain ⟨v,hv⟩ := prefix_mem rest mem
         have rr := real_end hs.1 (.step first hv)
         rcases special_shape r sp with eq | eq | singleton
         · obtain ⟨v,hv,_⟩ := Cerny.Paths.suffix rest mem
           obtain ⟨word,_,hh⟩ := path_word hv
           have bad := hh Ix.top
           simp [eq,empty,full,bit_tab] at bad
         · obtain ⟨u0,hu0,lt⟩ := early rest mem
           rw [eq] at hu0
           have le := best _ hs _ (.step first hu0)
           simp at le
           omega
         · exact ⟨rr,singleton⟩
  · have eq := hv q
    rw [hx] at eq
    simpa [full,one,bit_tab,eq_comm] using eq
#print axioms reset_square
end Cerny.Automaton
namespace Cerny.Automaton
open Cerny.Sauer
noncomputable def encode : (n : Nat) → (Row n → Prop) → Fam n
| 0, p => by classical exact .leaf (decide (p .nil))
| n+1,p => .node (encode n (fun r => p (.cons false r))) (encode n (fun r => p (.cons true r)))
theorem encoded (r : Row n) (p : Row n → Prop) : member (encode n p) r ↔ p r := by
  induction r with
  | nil => simp [encode,member]
  | cons b r ih => cases b <;> apply ih
def padded {k : Nat} (step : Ix ((k+1)+1) → A → Ix ((k+1)+1)) (z : Ix ((k+1)+1))
    (r : Row ((k+1)+1)) := realRow step z r ∨ member (allSpecial k) r
noncomputable def slice {k : Nat} (step : Ix ((k+1)+1) → A → Ix ((k+1)+1))
    (z : Ix ((k+1)+1)) (anchorBit : Bool) :=
  encode (k+1) (fun r => padded step z (.cons anchorBit r))
theorem canonical_reset_square {k : Nat} {A : Type}
    (step : Ix ((k+1)+1) → A → Ix ((k+1)+1)) (z : Ix ((k+1)+1))
    (reset : ∃ u, ∀ q, applyWord step u q=z)
    (h0 : vc (slice step z false) 3) (h1 : vc (slice step z true) 3) :
    ∃ v, v.length ≤ (k+1)*(k+1) ∧ ∃ x, ∀ q, applyWord step v q=x := by
  apply reset_square step z reset _ _ h0 h1
  intro r h
  cases r with | cons b r =>
    cases b <;> exact (encoded _ _).mpr h
#print axioms canonical_reset_square
end Cerny.Automaton
