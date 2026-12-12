import Std

namespace TightPairs

-- Coefficients after normalizing the constant to one.
-- Each bit records membership of the current neighbor in an earlier fibre.
theorem degreeThree (a b c p q s : Int)
    (hp : p = 0 ∨ p = 1) (hq : q = 0 ∨ q = 1) (hs : s = 0 ∨ s = 1)
    (ha : a = 1) (hb : p + b = 1) (nb : b ≠ 0)
    (total : a+b+c = 1) (last : q*a+s*b+c = 1) :
    q = 1 ∧ s = 1 := by
  have h : b = 1 := by omega
  rw [ha,h,Int.mul_one,Int.mul_one] at last
  omega

theorem degreeFour (a b c d p q s u v w : Int)
    (hp : p = 0 ∨ p = 1) (hq : q = 0 ∨ q = 1) (hs : s = 0 ∨ s = 1)
    (hu : u = 0 ∨ u = 1) (hv : v = 0 ∨ v = 1) (hw : w = 0 ∨ w = 1)
    (ha : a = 1) (hb : p + b = 1) (nb : b ≠ 0)
    (third : q*a+s*b+c = 1) (nc : c ≠ 0) (nd : d ≠ 0)
    (total : a+b+c+d = 1) (last : u*a+v*b+w*c+d = 1) :
    u = 1 ∧ v = 1 ∧ w = 1 := by
  have h : b = 1 := by omega
  rw [ha,h,Int.mul_one,Int.mul_one] at third
  have hc : c = 1 := by omega
  rw [ha,h,hc,Int.mul_one,Int.mul_one,Int.mul_one] at last
  omega

end TightPairs

