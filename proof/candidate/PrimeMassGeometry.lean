import Mathlib

/- Source qualification copy from proofs/oeis-a004432.lean at
f819bc658afbbdf8af8329decacc6335d1f13c9d. Original line ranges are recorded in prepare.py. -/
namespace A004432Spacing

/-- Integral numerator of the squared chord cut out by two wall equations. -/
abbrev chord_identity {n c p r k b l d : ℤ}
    (hp : k^2*n+b^2=c*p^2) (hr : l^2*n+d^2=c*r^2) :
    (b*r-d*p)^2+n*(k*r-l*p)^2=2*p*r*(c*p*r-b*d-n*k*l) := by
  linear_combination r^2*hp+p^2*hr

/-- Equal root labels force divisibility of the half-chord numerator. -/
abbrev chord_divisibility {n : ℕ} {c p r k b l d : ℤ} {u : ZMod n}
    (hu : u^2=(c : ZMod n)) (hb : (b : ZMod n)=u*p)
    (hd : (d : ZMod n)=u*r) :
    (n : ℤ) ∣ c*p*r-b*d-(n:ℤ)*k*l := by
  apply (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp
  push_cast
  simp only [ZMod.natCast_self, zero_mul, sub_zero]
  rw [hb,hd,← hu]
  ring

/-- The primitive wall witnesses at distinct rational primes have different slopes. -/
abbrev cross_ne_of_prime {p r : ℕ} (hp : p.Prime) (hr : r.Prime) (hpr : p ≠ r)
    {k l : ℤ} (hk : (k : ZMod p) ≠ 0) : k*r ≠ l*p := by
  letI : Fact p.Prime := ⟨hp⟩
  have hnr : (r : ZMod p) ≠ 0 := by
    intro h
    rcases hr.eq_one_or_self_of_dvd p ((ZMod.natCast_eq_zero_iff r p).mp h) with e|e
    · exact hp.ne_one e
    · exact hpr e
  intro h
  have e := congrArg (fun v : ℤ => (v : ZMod p)) h
  exact mul_ne_zero hk hnr (by simpa using e)

/-- Uniform spacing of two distinct slopes with one root label. -/
abbrev integral_chord_gap {n : ℕ} (hn : 0 < n) {c p r k b l d : ℤ}
    (hp : 0 < p) (hr : 0 < r) (h₁ : k^2*(n:ℤ)+b^2=c*p^2)
    (h₂ : l^2*(n:ℤ)+d^2=c*r^2) (hne : k*r ≠ l*p) {u : ZMod n}
    (hu : u^2=(c : ZMod n)) (hb : (b : ZMod n)=u*p)
    (hd : (d : ZMod n)=u*r) :
    2*p*r*(n:ℤ) ≤ (b*r-d*p)^2+(n:ℤ)*(k*r-l*p)^2 := by
  have hn' : 0 < (n:ℤ) := by exact_mod_cast hn
  have he := chord_identity h₁ h₂
  have hpos := add_pos_of_nonneg_of_pos (sq_nonneg (b*r-d*p))
    (mul_pos hn' (sq_pos_of_ne_zero (sub_ne_zero.mpr hne)))
  rw [he] at hpos ⊢
  have hpr : (0:ℤ) < 2*p*r := by positivity
  have hD := pos_of_mul_pos_right hpos hpr.le
  exact mul_le_mul_of_nonneg_left
    (Int.le_of_dvd hD (chord_divisibility hu hb hd)) hpr.le

/-- On a positive quadrant circle the two coordinates move in opposite directions. -/
abbrev quadrant_antitone {x y z w : ℝ}
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z) (hw : 0 ≤ w)
    (he : x^2+y^2=z^2+w^2) : (x-z)*(y-w) ≤ 0 := by
  rcases lt_trichotomy x z with h|h|h
  · have hs := pow_lt_pow_left₀ h hx (by decide : 2 ≠ 0)
    have hwy : w ≤ y := by
      by_contra! hlt
      have ht := pow_lt_pow_left₀ hlt hy (by decide : 2 ≠ 0)
      linarith
    exact mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr h.le) (sub_nonneg.mpr hwy)
  · simp [h]
  · have hs := pow_lt_pow_left₀ h hz (by decide : 2 ≠ 0)
    have hyw : y ≤ w := by
      by_contra! hlt
      have ht := pow_lt_pow_left₀ hlt hw (by decide : 2 ≠ 0)
      linarith
    exact mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr h.le) (sub_nonpos.mpr hyw)

/-- The difference of the two coordinates separates by at least the chord. -/
abbrev projected_chord {x y z w : ℝ}
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z) (hw : 0 ≤ w)
    (he : x^2+y^2=z^2+w^2) :
    (x-z)^2+(y-w)^2 ≤ ((x-y)-(z-w))^2 := by
  have h := quadrant_antitone hx hy hz hw he
  nlinarith only [h]

/-- Unit-separated points in a bounded interval have distinct integer parts. -/
abbrev interval_packing {ι : Type*} [Fintype ι] {B : ℝ} (f : ι → ℝ)
    (hn : ∀ i, 0 ≤ f i) (hb : ∀ i, f i ≤ B)
    (hgap : ∀ i j, i ≠ j → 1 ≤ |f i-f j|) :
    Fintype.card ι ≤ ⌊B⌋₊+1 := by
  let index (i : ι) : Fin (⌊B⌋₊+1) :=
    ⟨⌊f i⌋₊, Nat.lt_succ_of_le (Nat.floor_mono (hb i))⟩
  have hinj : Function.Injective index := by
    intro i j hij
    by_contra hne
    have he : ⌊f i⌋₊=⌊f j⌋₊ := congrArg Fin.val hij
    have hi := Nat.floor_le (hn i)
    have hj := Nat.floor_le (hn j)
    have hti := Nat.lt_floor_add_one (f i)
    have htj := Nat.lt_floor_add_one (f j)
    rw [he] at hi hti
    have hlt : |f i-f j| < 1 := abs_lt.mpr ⟨by linarith, by linarith⟩
    exact (not_lt_of_ge (hgap i j hne)) hlt
  simpa using Fintype.card_le_of_injective index hinj

end A004432Spacing

namespace A004432Spacing
/-- The label is b/p in the residue ring, even when n is composite. -/
abbrev label_exists {n p c : ℕ} {b k : ℤ} (hcop : p.Coprime n)
    (he : k^2*(n:ℤ)+b^2=(c:ℤ)*(p:ℤ)^2) :
    ∃ u : ZMod n, u^2=c ∧ (b : ZMod n)=u*p := by
  let v := ZMod.unitOfCoprime p hcop
  have hv : (v : ZMod n)=p := ZMod.coe_unitOfCoprime _ _
  have h := congrArg (fun a : ℤ => (a : ZMod n)) he
  have hh : (b : ZMod n)^2=(c : ZMod n)*(p : ZMod n)^2 := by simpa using h
  refine ⟨(b : ZMod n)*↑v⁻¹,?_,?_⟩
  · rw [mul_pow, hh, ← hv, mul_assoc, ← mul_pow]
    simp
  · rw [← hv, mul_assoc]
    simp

/-- Packing on a quadrant of radius H by projecting to x-y. -/
abbrev quadrant_packing {ι : Type*} [Fintype ι] {H δ : ℝ}
    (hH : 0 ≤ H) (hδ : 0 < δ) (x y : ι → ℝ)
    (hx : ∀ i, 0 ≤ x i) (hy : ∀ i, 0 ≤ y i)
    (hcircle : ∀ i, x i^2+y i^2=H^2)
    (hgap : ∀ i j, i ≠ j → δ^2 ≤ (x i-x j)^2+(y i-y j)^2) :
    Fintype.card ι ≤ ⌊2*H/δ⌋₊+1 := by
  let f (i : ι) := (x i-y i+H)/δ
  have hxc (i : ι) : x i ≤ H := by
    by_contra! h
    have ht := pow_lt_pow_left₀ h hH (by decide : 2 ≠ 0)
    linarith [hcircle i,sq_nonneg (y i)]
  have hyc (i : ι) : y i ≤ H := by
    by_contra! h
    have ht := pow_lt_pow_left₀ h hH (by decide : 2 ≠ 0)
    linarith [hcircle i,sq_nonneg (x i)]
  apply interval_packing f
  · intro i
    exact div_nonneg (by linarith [hx i,hyc i]) hδ.le
  · intro i
    apply div_le_div_of_nonneg_right _ hδ.le
    linarith [hxc i,hy i]
  · intro i j hij
    have hh := le_trans (hgap i j hij) (projected_chord (hx i) (hy i) (hx j) (hy j)
      ((hcircle i).trans (hcircle j).symm))
    have hd : δ ≤ |(x i-y i)-(x j-y j)| := by
      by_contra! h
      have lt := pow_lt_pow_left₀ h (abs_nonneg _) (by decide : 2 ≠ 0)
      rw [sq_abs] at lt
      exact (not_lt_of_ge hh) lt
    change 1 ≤ |(x i-y i+H)/δ-(x j-y j+H)/δ|
    rw [← sub_div,show x i-y i+H-(x j-y j+H)=(x i-y i)-(x j-y j) by ring,
      abs_div,abs_of_pos hδ,le_div_iff₀ hδ,one_mul]
    exact hd

private abbrev normalized_chord {s b d k l p r : ℝ} (hp : p ≠ 0) (hr : r ≠ 0) :
    (b/p-d/r)^2+(s*k/p-s*l/r)^2 =
      ((b*r-d*p)^2+s^2*(k*r-l*p)^2)/(p*r)^2 := by
  field_simp
  <;> ring

private abbrev normalized_gap {b d k l p r n X : ℝ} (hn : 0 ≤ n)
    (hp : 0 < p) (hr : 0 < r) (hpX : p ≤ X) (hrX : r ≤ X)
    (hgap : 2*p*r*n ≤ (b*r-d*p)^2+n*(k*r-l*p)^2) :
    (Real.sqrt (2*n)/X)^2 ≤ (b/p-d/r)^2+(Real.sqrt n*k/p-Real.sqrt n*l/r)^2 := by
  rw [div_pow,Real.sq_sqrt (by positivity),normalized_chord hp.ne' hr.ne',Real.sq_sqrt hn]
  have hpr : p*r ≤ X^2 := by
    rw [pow_two]
    exact mul_le_mul hpX hrX hr.le (le_trans hp.le hpX)
  calc
    2*n/X^2 ≤ 2*n/(p*r) := div_le_div_of_nonneg_left (by positivity) (mul_pos hp hr) hpr
    _ = (2*p*r*n)/(p*r)^2 := by field_simp <;> ring
    _ ≤ _ := div_le_div_of_nonneg_right hgap (sq_nonneg _)

/-- All primes up to X sharing a coefficient and one residue have bounded cardinality. -/
abbrev primes_per_root {ι : Type*} [Fintype ι] {n c X : ℕ} (hn : 0 < n) (hX : 0 < X)
    (p : ι → ℕ) (k b : ι → ℤ) (u : ZMod n) (hp : ∀ i, (p i).Prime)
    (hinj : Function.Injective p) (hbound : ∀ i, p i ≤ X)
    (hk : ∀ i, 0 ≤ k i) (hb : ∀ i, 0 ≤ b i) (hunit : ∀ i, (k i : ZMod (p i)) ≠ 0)
    (he : ∀ i, k i^2*(n:ℤ)+b i^2=(c:ℤ)*(p i:ℤ)^2)
    (hu : u^2=c) (hres : ∀ i, (b i : ZMod n)=u*(p i:ℕ)) :
    Fintype.card ι ≤ ⌊2*Real.sqrt c/(Real.sqrt (2*(n:ℝ))/(X:ℝ))⌋₊+1 := by
  have hn' : (0:ℝ) < n := by exact_mod_cast hn
  have hX' : (0:ℝ) < X := by exact_mod_cast hX
  have hp' (i : ι) : (0:ℝ) < p i := by exact_mod_cast (hp i).pos
  let x (i : ι) : ℝ := (b i:ℝ)/(p i:ℝ)
  let y (i : ι) : ℝ := Real.sqrt n*(k i:ℝ)/(p i:ℝ)
  apply quadrant_packing (Real.sqrt_nonneg _) (div_pos (Real.sqrt_pos.mpr (by positivity)) hX') x y
  · intro i
    exact div_nonneg (by exact_mod_cast hb i) (hp' i).le
  · intro i
    exact div_nonneg (mul_nonneg (Real.sqrt_nonneg _) (by exact_mod_cast hk i)) (hp' i).le
  · intro i
    have h : (k i:ℝ)^2*(n:ℝ)+(b i:ℝ)^2=(c:ℝ)*(p i:ℝ)^2 := by exact_mod_cast he i
    dsimp [x,y]
    rw [div_pow,div_pow,mul_pow,Real.sq_sqrt hn'.le,Real.sq_sqrt (Nat.cast_nonneg _),← add_div]
    apply (div_eq_iff (pow_ne_zero 2 (hp' i).ne')).mpr
    linear_combination h
  · intro i j hne
    have hcross := cross_ne_of_prime (hp i) (hp j) (fun e => hne (hinj e)) (l := k j) (hunit i)
    have hraw := integral_chord_gap hn (by exact_mod_cast (hp i).pos : 0 < (p i:ℤ))
      (by exact_mod_cast (hp j).pos : 0 < (p j:ℤ)) (he i) (he j) hcross
      (by simpa using hu) (by simpa using hres i) (by simpa using hres j)
    exact normalized_gap hn'.le (hp' i) (hp' j) (by exact_mod_cast hbound i)
      (by exact_mod_cast hbound j) (by exact_mod_cast hraw)

end A004432Spacing

namespace A004432Spacing

/-- Roots in a finite residue ring. The zero modulus is excluded in all estimates. -/
noncomputable def squareRoots (n c : ℕ) : Finset (ZMod n) := by
  classical
  by_cases h : n = 0
  · exact ∅
  · letI : NeZero n := ⟨h⟩
    exact Finset.univ.filter (fun x : ZMod n => x^2=c)

private abbrev mem_squareRoots {n c : ℕ} (hn : n ≠ 0) (x : ZMod n) :
    x ∈ squareRoots n c ↔ x^2=c := by
  classical
  simp [squareRoots,hn]

abbrev root_count_prime {p : ℕ} (hp : p.Prime) (c : ℕ) :
    (squareRoots p c).card ≤ 2 := by
  classical
  letI : Fact p.Prime := ⟨hp⟩
  by_cases h : (squareRoots p c).Nonempty
  · obtain ⟨u,hu⟩ := h
    have huu := (mem_squareRoots hp.ne_zero u).mp hu
    have hsub : squareRoots p c ⊆ {u,-u} := by
      intro x hx
      have hxx := (mem_squareRoots hp.ne_zero x).mp hx
      have he : (x-u)*(x+u)=0 := by linear_combination hxx-huu
      rcases mul_eq_zero.mp he with e|e
      · simp [sub_eq_zero.mp e]
      · have hx' : x = -u := eq_neg_of_add_eq_zero_left e
        simp [hx']
    exact (Finset.card_le_card hsub).trans Finset.card_le_two
  · simp [Finset.not_nonempty_iff_eq_empty.mp h]

abbrev root_count_two (c : ℕ) : (squareRoots 2 c).card ≤ 1 := by
  classical
  have hsub : squareRoots 2 c ⊆ {(c : ZMod 2)} := by
    intro x hx
    have he := (mem_squareRoots (by decide : 2 ≠ 0) x).mp hx
    have hs : x^2=x := ZMod.pow_card x
    simpa [hs] using he
  simpa using Finset.card_le_card hsub

abbrev root_count_coprime {m n : ℕ} (hm : 0 < m) (hn : 0 < n) (hcop : m.Coprime n)
    (c : ℕ) : (squareRoots (m*n) c).card ≤ (squareRoots m c).card*(squareRoots n c).card := by
  classical
  let e := ZMod.chineseRemainder hcop
  have hmap : Set.MapsTo (fun x => e x) (squareRoots (m*n) c)
      (↑((squareRoots m c).product (squareRoots n c)) : Set (ZMod m × ZMod n)) := by
    intro x hx
    have hxx := (mem_squareRoots (Nat.mul_pos hm hn).ne' x).mp hx
    have h' : (e x)^2=(c : ZMod m × ZMod n) := by simpa using congrArg e hxx
    refine Finset.mem_product.mpr ⟨(mem_squareRoots hm.ne' _).mpr ?_, (mem_squareRoots hn.ne' _).mpr ?_⟩
    · exact congrArg Prod.fst h'
    · exact congrArg Prod.snd h'
  simpa using Finset.card_le_card_of_injOn (fun x => e x) hmap e.injective.injOn

private abbrev root_count_on_primes (s : Finset ℕ) (hp : ∀ p ∈ s, Nat.Prime p) (c : ℕ) :
    (squareRoots (∏ p ∈ s, p) c).card ≤ 2^(s.erase 2).card := by
  classical
  induction s using Finset.induction_on with
  | empty =>
    have hs : (squareRoots 1 c).card ≤ (Finset.univ : Finset (ZMod 1)).card :=
      Finset.card_le_card (Finset.subset_univ _)
    simpa using hs
  | @insert p s hps ih =>
    have hpr := hp p (Finset.mem_insert_self _ _)
    have hs (r : ℕ) (hr : r ∈ s) := hp r (Finset.mem_insert_of_mem hr)
    have hpos : 0 < ∏ r ∈ s, r := Finset.prod_pos (fun r hr => (hs r hr).pos)
    have hcop : p.Coprime (∏ r ∈ s, r) := by
      apply hpr.coprime_iff_not_dvd.mpr
      intro hd
      obtain ⟨r,hr,hdiv⟩ := (hpr.prime.dvd_finsetProd_iff _).mp hd
      rcases (hs r hr).eq_one_or_self_of_dvd p hdiv with h|h
      · exact hpr.ne_one h
      · exact hps (h.symm ▸ hr)
    rw [Finset.prod_insert hps]
    apply (root_count_coprime hpr.pos hpos hcop c).trans
    have hih := ih hs
    by_cases he : p = 2
    · subst p
      simpa using Nat.mul_le_mul (root_count_two c) hih
    · have hnot : p ∉ s.erase 2 := fun h => hps (Finset.mem_of_mem_erase h)
      have herase : (insert p s).erase 2=insert p (s.erase 2) := by ext i; simp; grind
      rw [herase,Finset.card_insert_of_notMem hnot,pow_succ]
      exact (Nat.mul_le_mul (root_count_prime hpr c) hih).trans_eq (Nat.mul_comm _ _)

/-- For a squarefree radicand the factor 2 adds no root multiplicity. -/
abbrev root_count_squarefree {n : ℕ} (hn : Squarefree n) (c : ℕ) :
    (squareRoots n c).card ≤ 2^(n.primeFactors.erase 2).card := by
  have h := root_count_on_primes n.primeFactors
    (fun p hp => (n.mem_primeFactors.mp hp).1) c
  rwa [Nat.prod_primeFactors_of_squarefree hn] at h

end A004432Spacing
namespace A004432Spacing

open Real Finset MeasureTheory

private abbrev deriv_weight {x : ℝ} (hx : 0 < x) :
    HasDerivAt (fun t : ℝ => log t/t) ((1-log x)/x^2) x := by
  simpa only [inv_mul_cancel₀ hx.ne',mul_one] using
    (Real.hasDerivAt_log hx.ne').fun_div (hasDerivAt_id' x) hx.ne'

/-- Abel summation for an affine majorant of the number of primes.
The lower endpoint a need not be integral. -/
abbrev affine_weight_bound (v : ℕ → ℝ) (hv : ∀ p, 0 ≤ v p) {a b A B : ℝ}
    (ha : exp 1 ≤ a) (hab : a ≤ b)
    (hN : ∀ t ∈ Set.Icc a b, ∑ k ∈ Icc 0 ⌊t⌋₊, v k ≤ A+B*t) :
    ∑ k ∈ Ioc ⌊a⌋₊ ⌊b⌋₊, (log (k:ℝ)/k)*v k ≤
      A*(log a/a)+B*(log a+(log b^2-log a^2)/2) := by
  let f (t : ℝ) := log t/t
  let N (t : ℝ) := ∑ k ∈ Icc 0 ⌊t⌋₊, v k
  let G (t : ℝ) := A+B*t
  let H (t : ℝ) := A*(log t/t)+B*(log t-log t^2/2)
  have ha0 := (exp_pos 1).trans_le ha
  have hloga : 1 ≤ log a := by
    simpa only [log_exp] using log_le_log (exp_pos 1) ha
  have hpos (t : ℝ) (ht : t ∈ Set.Icc a b) : 0 < t := ha0.trans_le ht.1
  have hdiff (t : ℝ) (ht : t ∈ Set.Icc a b) : DifferentiableAt ℝ f t :=
    (deriv_weight (hpos t ht)).differentiableAt
  have hdf (t : ℝ) (ht : t ∈ Set.Icc a b) : deriv f t=(1-log t)/t^2 :=
    (deriv_weight (hpos t ht)).deriv
  have hcont : ContinuousOn (fun t : ℝ => (1-log t)/t^2) (Set.Icc a b) := by
    refine ContinuousOn.div (continuousOn_const.sub (Real.continuousOn_log.mono fun t ht => ?_))
      (continuousOn_pow 2) fun t ht => (pow_pos (hpos t ht) 2).ne'
    exact (hpos t ht).ne'
  have hfint : IntegrableOn (deriv f) (Set.Icc a b) :=
    hcont.integrableOn_Icc.congr_fun (fun t ht => (hdf t ht).symm) measurableSet_Icc
  have hGcont : ContinuousOn G (Set.Icc a b) := by dsimp [G]; fun_prop
  have hGint : IntegrableOn (fun t => deriv f t*G t) (Set.Icc a b) :=
    (hcont.mul hGcont).integrableOn_Icc.congr_fun (fun t ht => by rw [hdf t ht]; rfl) measurableSet_Icc
  have hNint : IntegrableOn (fun t => deriv f t*N t) (Set.Icc a b) :=
    integrableOn_mul_sum_Icc v ha0.le hfint
  have hmono : ∫ t in Set.Ioc a b, deriv f t*G t ≤ ∫ t in Set.Ioc a b, deriv f t*N t := by
    refine setIntegral_mono_on (hGint.mono_set Set.Ioc_subset_Icc_self)
      (hNint.mono_set Set.Ioc_subset_Icc_self) measurableSet_Ioc fun t ht => ?_
    have hmem : t ∈ Set.Icc a b := ⟨ht.1.le,ht.2⟩
    have hneg : deriv f t ≤ 0 := by
      rw [hdf t hmem]
      exact div_nonpos_of_nonpos_of_nonneg
        (sub_nonpos.mpr (hloga.trans (log_le_log ha0 ht.1.le))) (sq_nonneg _)
    exact mul_le_mul_of_nonpos_left (hN t hmem) hneg
  have hintegral : ∫ t in Set.Ioc a b, deriv f t*G t = H b-H a := by
    rw [←intervalIntegral.integral_of_le hab]
    apply intervalIntegral.integral_eq_sub_of_hasDerivAt
    · intro t ht
      rw [Set.uIcc_of_le hab] at ht
      have h := Real.hasDerivAt_log (hpos t ht).ne'
      have hd := ((deriv_weight (hpos t ht)).const_mul A).add
        ((h.sub ((h.pow 2).div_const 2)).const_mul B)
      rw [hdf t ht]
      apply hd.congr_deriv
      dsimp [G]
      field_simp [(hpos t ht).ne'] <;> ring
    · exact (intervalIntegrable_iff_integrableOn_Icc_of_le hab).mpr hGint
  have hb0 := ha0.trans_le hab
  have hfb : 0 ≤ f b := div_nonneg (by linarith [log_le_log ha0 hab]) hb0.le
  have hfN := mul_le_mul_of_nonneg_left (hN b ⟨hab,le_rfl⟩) hfb
  have hdrop : 0 ≤ f a*N a := mul_nonneg (div_nonneg (by linarith) ha0.le)
    (sum_nonneg fun k _ => hv k)
  have he := sum_mul_eq_sub_sub_integral_mul v ha0.le hab hdiff hfint
  change (∑ k ∈ Ioc ⌊a⌋₊ ⌊b⌋₊, f k*v k) =
    f b*N b-f a*N a-∫ t in Set.Ioc a b, deriv f t*N t at he
  have he' : f b*G b-(H b-H a)=A*(log a/a)+B*(log a+(log b^2-log a^2)/2) := by
    dsimp [f,G,H]
    field_simp [ha0.ne',hb0.ne'] <;> ring
  rw [←he']
  change (∑ k ∈ Ioc ⌊a⌋₊ ⌊b⌋₊, f k*v k) ≤ _
  rw [he]
  rw [hintegral] at hmono
  linarith


end A004432Spacing
