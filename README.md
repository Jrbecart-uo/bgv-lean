# The Borde–Guth–Vilenkin theorem, machine-checked in Lean 4

A kernel-checked proof of the Borde–Guth–Vilenkin (BGV) theorem: a spacetime that has been expanding on
average is not past-complete. In plain words, an expanding universe cannot be extended indefinitely into the
past along the paths of particles and light rays.

Source theorem: A. Borde, A. H. Guth, A. Vilenkin, "Inflationary spacetimes are not past-complete",
Phys. Rev. Lett. 90 (2003) 151301, [arXiv:gr-qc/0110012](https://arxiv.org/abs/gr-qc/0110012).

**A team effort.** This was done together, as a team, by **Jean-Roch Bécart** and **Claude** (Anthropic's AI model,
Claude Fable 5.2), in November 2026. Jean-Roch set the direction and chose the target; Claude wrote the Lean proofs
and ran the literature checks; the Lean kernel was the judge of every step.

**Status.** Every proof is checked by the Lean kernel. The choice of definitions and the match between the Lean
statements and the physics paper have not yet been reviewed by a human expert in relativity or in formalization.

**To our knowledge this is the first machine-checked proof of the BGV theorem in any proof assistant.**
The basis for that statement, and its limits, are in [Prior work](#prior-work) below.

## In pictures

The four figures below are drawn by `figures/make_figures.py` from the formulas proved in the Lean files.
Numerical inputs (the measured fluctuation amplitude, slow-roll relations, instant reheating) are modelling
assumptions, stated in each section further down.

**1. The map.** What the theorems say, in one diagram.

![If the universe had no beginning, what must be true instead?](figures/exits.png)

**2. The quantum door.** A closed universe can appear by tunnelling through a barrier, and the barrier ends exactly
where the classical bounce universe begins (`Quantum.lean`). The curves are schematic: the true exponent is about 10¹¹.

![A universe from nothing: tunnelling through a barrier](figures/barrier.png)

**3. Two proposals, opposite predictions.** The no-boundary weight favours the shortest inflation, the tunnelling
weight the longest. A universe as flat as ours is down by about 10^(−1.1 billion) under the bare no-boundary weight.

![The two proposals want opposite things](figures/weights.png)

**4. Could we see a closed universe?** Only if inflation lasted barely longer than the minimum (`Curvature.lean`).

![A closed universe is visible only in a narrow window](figures/curvature.png)

## The statement

Take any spacetime and any family of observers with 4-velocity field `u`. Follow a freely falling particle or a
light ray, with tangent `v`, backwards in time. Let `γ = −u(v)` be its Lorentz factor relative to the observers
and let `κ = 1` for a particle, `0` for light. The expansion rate measured along the path is

    H = (∇u)(v,v) / (γ² − κ).

Then

    ∫ H dτ = F(γ_final) − F(γ_initial) < F(γ_final),

with `F(γ) = 1/γ` for light and `F(γ) = ½ log((γ+1)/(γ−1))` for a particle. The right-hand side is a fixed finite
number, so a positive average `H` forces a finite length into the past. Nothing is assumed about homogeneity,
isotropy, the Einstein equations or the kind of matter.

## What is proved

`BGV/General.lean` (16 theorems), namespace `BGV`:

| Step | Theorem |
|---|---|
| `dγ/dτ = −(∇u)(v,v)` along any geodesic of any affine connection | `gamma_deriv` |
| `g(v,v)` is conserved along a geodesic of a metric-compatible connection, so `κ` is a constant | `clm_field_deriv`, `metric_conserved` |
| `γ ≥ 1` for two future unit timelike vectors (reverse Cauchy–Schwarz, orthonormal frame) | `reverse_cauchy_schwarz` |
| `dF/dτ = H` in the timelike case, and `F > 0` | `Ft_deriv`, `Ft_pos` |
| **The paper's inequality:** `∫H dτ = F(γ_f) − F(γ_i) < F(γ_f)` | `bgv_null_integral`, `bgv_timelike_integral` |
| Pointwise form: `H ≥ H₀ > 0` on `[τ_i, τ_f]` gives `H₀(τ_f − τ_i) < F(γ_f)` | `mvt_lower`, `bgv_null`, `bgv_timelike` |
| **Past-incompleteness under the paper's hypothesis, assembled from the geometry:** a geodesic defined for all past `τ` cannot have *average* expansion rate `≥ H₀ > 0` over `[τ_i, τ_f]` for arbitrarily early `τ_i` | `bgv_null_incomplete_avg`, `bgv_timelike_incomplete_avg` |
| The same with a pointwise bound: it cannot have `H ≥ H₀ > 0` throughout | `bgv_null_incomplete`, `bgv_timelike_incomplete` |
| The general `H` reduces to `ȧ/a` in a flat homogeneous (FRW) universe | `frw_reduction` |

`BGV/FRW.lean` (5 theorems), namespace `Beginning`, the homogeneous-universe versions:

| Statement | Theorem |
|---|---|
| A decelerating expanding universe reaches zero size within one Hubble time `a/ȧ` | `decelerating_universe_has_beginning` |
| If `H ≥ H₀ > 0` throughout the past, a backward light ray has affine length at most `a(t₀)/H₀` | `expanding_universe_past_incomplete`, `bgv_average` |
| Exponential expansion never reaches zero size, yet is past-incomplete | `de_sitter_past_incomplete` |
| Clock–area inequality along a light cone for any matter obeying the null energy condition | `clock_bound_nec` |

`BGV/Exits.lean` (10 theorems), namespace `Exits`: **if the universe had no beginning, what must be true instead?**
A classification for homogeneous (FRW) universes obeying general relativity. "No beginning" means a backward light
ray has unbounded affine length (`PastComplete`).

| Exit | What it requires | Theorem |
|---|---|---|
| Flat or open space | `ρ + P < 0` at some past time: the null energy condition fails (a bounce, an "emergent" start, phantom matter) | `exits`, from `no_beginning_needs_Hdot_pos` |
| Closed space | positive curvature, and `ρ + 3P ≤ 0` at the bounce (vacuum-like energy) | `bounce_needs_sec_violation`; example `a = cosh t`: `closed_bounce_complete`, `closed_bounce_friedmann`, `closed_bounce_hubble_dot`, `closed_bounce_nec` |
| Outside the theorem | not homogeneous, or general relativity fails, or the edge is not a real end | not addressed |

Supporting results: a universe whose size stays above a positive minimum has no beginning
(`complete_of_bounded_below`); the acceleration equation `Ḣ = −4πG(ρ+P) + k/a²` follows from the Friedmann and
continuity equations wherever `H ≠ 0` (`hubble_dot_curved`); a universe of ordinary matter and radiation
(`ρ > 0`, `P ≥ 0`) cannot bounce, whatever its curvature (`no_bounce_with_ordinary_matter`).

These are known results in physics (bounces in flat space need exotic matter; de Sitter space in closed slicing is
complete). **No priority is claimed for this file**; we did not check whether the related Lean projects listed below
already state this classification. It shows what avoiding a beginning would cost. It does not say which door the
universe took, and it does not explain the big bang.

`BGV/Curvature.lean` (6 theorems), namespace `Curvature`: **could the closed exit ever be seen?**
A closed universe keeps a trace of its shape, the curvature parameter `|Ω_K| = 1/(aH)²`.

| Statement | Theorem |
|---|---|
| Along the closed bounce, after `N` e-folds of growth, `|Ω_K| = 1/(e^{2N} − 1)` exactly | `omega_bounce`, `omega_efolds` |
| Rescaling to today: `|Ω_K| = X/(e^{2N} − 1)`, `X = (a_end H_end / a₀H₀)²` | `omega_rescale` |
| It is at least `ε` today exactly when `N ≤ ½ log(1 + X/ε)` | `detectable_iff`, `detectable_efolds` |
| It is never exactly zero, however long inflation lasted | `never_zero` |

With constant `H` during inflation and instant reheating (modelling assumptions, computed outside Lean), the closed
exit leaves `|Ω_K| ≥ 10⁻³` today only if inflation lasted at most about 3.5 e-folds beyond the minimum of about 61,
and `≥ 10⁻⁴` only within about 4.6. A detection of positive spatial curvature would support this exit; a null result
excludes nothing. That curvature dilutes as `e^{−2N}` is textbook; no priority is claimed for this file.

`BGV/Bounce.lean` (5 theorems), namespace `Bounce`: **what does the flat exit cost?**
Flat FRW with the acceleration equation `Ḣ = −4πG(ρ+P)`.

| Statement | Theorem |
|---|---|
| The budget, exact: `∫(ρ+P) dt = −(H(t₂) − H(t₁))/(4πG)` | `nec_budget` |
| Turning a non-expanding universe into one expanding at rate `H` costs at least `H/(4πG)` of integrated violation | `bounce_budget` |
| **If** `ρ+P ≥ −K/τ⁴` over a bounce of duration `τ`, then `τ³ ≤ 4πGK/H` | `integral_lower`, `duration_bound_qi` |
| **If** `ρ+P ≥ −B/(Gτ²)`, then `τ ≤ 4πB/H` | `duration_bound_snec` |

The two lower limits on `ρ+P` are **hypotheses** of these theorems, not results. They borrow the scaling of
published bounds: the quantum inequality for the null-contracted stress tensor of a massless scalar field
(Fewster–Roman, [gr-qc/0209036](https://arxiv.org/abs/gr-qc/0209036), `K = 1/64π²` with Gaussian sampling) and the
conjectured smeared null energy condition (Freivogel–Krommydas, [arXiv:1807.03808](https://arxiv.org/abs/1807.03808)).
Those bounds limit sampled averages of free fields along timelike curves in flat or weakly curved space; applying
them pointwise during a bounce is a heuristic. With `K = 1/64π²` and an inflation-scale `H` (computed outside Lean),
`τ` comes out at about 17 to 31 Planck times for one field, where general relativity itself is not reliable.

Prior work: the smeared-condition version is already in the literature with proper smearing, in Moghtaderi, Hull,
Quintin and Geshnizjani, "How Much NEC Breaking Can the Universe Endure?"
([arXiv:2503.19955](https://arxiv.org/abs/2503.19955)). Checked against its TeX source: with `H = αt` near the bounce and
half-duration `t_b`, they find `x_b ≡ αt_b²/2 ≲ 2πB`, "or equivalently, `αt_b² ≲ 1/8`" for `B = 1/32π` (uniform
smearing; about 0.13 for `x_b` with smooth smearing). For the same `H = αt`, `duration_bound_snec` gives
`αt_b² ≤ 4πB`, the same expression. Rubakov ([arXiv:1401.4024](https://arxiv.org/abs/1401.4024)) gives the differential form.
**No priority is claimed for this file.**

`BGV/Quantum.lean` (10 theorems), namespace `Quantum`: **the quantum door.** The two "wave function of the
universe" proposals, Hartle–Hawking's no-boundary state and Vilenkin's tunnelling state, in the simplest model:
a closed universe of radius `a` with vacuum energy `V` (`H² = 8πGV/3`), Wheeler–DeWitt equation `ψ″ = U(a)ψ` with
`U(a) = (3π/2G)² a² (1 − H²a²)`.

| Statement | Theorem |
|---|---|
| `U > 0` exactly for `a < 1/H`, zero at `a = 1/H` | `barrier_sign` |
| The turning point `1/H` is the minimum radius of the classical closed bounce `a = cosh(Ht)/H` of `Exits.lean` | `turning_point_is_bounce_radius` |
| The barrier action `S(a) = (π/2GH²)(1 − (1 − H²a²)^{3/2})` has `S′ = √U` | `action_deriv`, `action_deriv_eq_sqrtU` |
| WKB: `(e^{±S})″ = (S′² ± S″) e^{±S}` | `wkb_identity` |
| The total exponent is `2S(1/H) = π/(GH²) = 3/(8G²V)`, the de Sitter horizon entropy | `action_total`, `exponent_is_entropy` |
| `e^{+2S}` (no-boundary) prefers smaller `V`; `e^{−2S}` (tunnelling) prefers larger `V` | `opposite_preferences` |
| For `V = ½m²φ²`: exponent `3π/(2Gm²N)` in e-folds `N`, and the relative weight of two inflation lengths | `exponent_quadratic`, `relative_weight` |

The weights match Vilenkin ([gr-qc/0204061](https://arxiv.org/abs/gr-qc/0204061), Sec. 6):
`P_T ∝ exp(−3/(8G²V))`, `P_H ∝ exp(+3/(8G²V))`. The prefactor `(3π/2G)²` is not printed in the sources we read; it
follows by algebra from Vilenkin's rescaling `σ² = 2G/3π` ([gr-qc/9403010](https://arxiv.org/abs/gr-qc/9403010)).
Operator ordering is ignored, as in the sources.

Combined with `Curvature.lean` and the measured fluctuation amplitude (computed outside Lean, slow-roll relations
assumed): the exponent falls by about `9×10⁸` per extra e-fold of inflation near `N = 61`. The bare no-boundary
weight therefore favours the shortest inflation and the largest curvature observers could tolerate; a universe as
flat as observed (`|Ω_K| < 0.004`) is down by about `10^(−10⁹)` relative to the shortest inflation, assuming the
anthropic minimum is near `|Ω_K| ~ 1`. The tunnelling weight favours long inflation and unobservable curvature.
Volume weighting by `e^{3N}` (Hartle–Hawking–Hertog, [arXiv:0711.4630](https://arxiv.org/abs/0711.4630)) changes
this only beyond about `10⁶` e-folds.

This does **not** show that either proposal is right. Both are disputed: Feldbrugge, Lehners and Turok
([arXiv:1703.02076](https://arxiv.org/abs/1703.02076), [1705.00192](https://arxiv.org/abs/1705.00192)) argue that
the Lorentzian path integral gives the inverse of the Hartle–Hawking weight and that perturbations are
unsuppressed; Diaz Dorronsoro et al. ([arXiv:1705.05340](https://arxiv.org/abs/1705.05340)) and Vilenkin–Yamada
([arXiv:1808.02032](https://arxiv.org/abs/1808.02032)) dispute this. That the no-boundary state favours little
inflation and the tunnelling state much is textbook. The model has one degree of freedom, constant `V` during
nucleation, and uses WKB. **No priority is claimed for this file.**

Every theorem depends only on the standard axioms `[propext, Classical.choice, Quot.sound]`.
There is no `sorry` and no `native_decide`. Each file ends with `#print axioms` for all its theorems.

## Build

    lake exe cache get    # downloads prebuilt Mathlib
    lake build            # prints the axioms of every theorem

Lean `v4.32.0-rc1`, Mathlib commit `2028213c0d615301c14937e52dcc899ee04481c4` (pinned in `lakefile.toml`).
Verified on 2026-11-27 from a fresh clone of this repository with the two commands above: 42 theorems in five
files, all on the standard axioms. `BGV/Quantum.lean` (10 more theorems) was added on 2026-11-30 and built locally
against the same Mathlib commit. (The Mathlib build cache was already present on the test machine, so the cache
download itself was not exercised.)

## How it is set up, and its limits

Please read these before citing the result.

- **Chart-level, coordinate-free.** The spacetime is represented in one coordinate chart as a real normed space `E`
  of any dimension. The connection is a field of bilinear maps `Γ(x)`, the observers a covector field `u(x)`, the
  metric a field of bilinear forms `g(x)`, and a geodesic is a curve with `v' = −Γ(v,v)`. All statements are
  tensorial and local, so they hold chart by chart on a manifold. The manifold-level packaging is **not** formalised
  (Mathlib has no Levi-Civita connection on manifolds yet). Extending the result to a geodesic that crosses several
  charts is a standard argument, not a Lean proof here.
- **The averaged incompleteness theorems** state the paper's condition as: there is no `H₀ > 0` with
  `∫ H dτ ≥ H₀ (τ_f − τ_i)` for arbitrarily early `τ_i`. In words, the average expansion rate along the path has a
  non-positive upper limit as the path is followed into the past. `H` may be negative on parts of the path.
  Integrability of `H` on each interval is a hypothesis; the pointwise versions need none.
- **Comoving paths are excluded** for particles (`γ > 1` is assumed), as in the paper.
- **The observers need not be geodesic** for the inequality. The paper assumes a geodesic congruence because that is
  what makes `H` a Hubble rate.
- **Signature** `(−,+,+,+)` with `γ = −u(v)`; the paper uses `(+,−,−,−)` with `γ = u·v`. Same quantity.
- In `exits` the acceleration equation is a hypothesis, because at a turning point `H = 0` it is an independent
  Einstein equation; `a` and `H` are assumed differentiable for all `t`, with `ȧ` continuous.
- In `frw_reduction` the FRW connection coefficients were computed by hand; Lean checks the remaining algebra.
- **What the theorem does not say.** Past-incompleteness means a geodesic reaches the boundary of the expanding
  region. It is not necessarily a curvature singularity, and it says nothing about what lies beyond. The theorem
  can be evaded when the averaged expansion condition fails for all past-directed geodesics; see for example
  Aguirre–Gratton (astro-ph/0111191), Lesnefsky–Easson–Davies (arXiv:2207.00955) and
  Geshnizjani–Ling–Quintin (arXiv:2305.01676).

## Prior work

On 2026-11-27 we searched for an existing formalization of the BGV theorem, general or homogeneous case, in Lean,
Coq/Rocq, Isabelle, HOL Light, HOL4, Mizar, Agda and Metamath, and among AI-generated formal proofs. We found none.

What was searched: about 14 web queries; about 45 GitHub code-search queries (for example `Borde Guth`,
`BGV geodesic`, `past_incomplete`, `"Inflationary spacetimes"` in Lean files, and `Vilenkin` in Lean, Coq, Isabelle,
Agda, Metamath, Mizar and HOL sources); GitHub repository and issue searches; the Isabelle Archive of Formal Proofs
physics entries; arXiv; and full-text search of clones of the three closest Lean projects listed below.

Limits of that search: two GitHub repository queries were rate-limited; four of 34 code-search hits for `Vilenkin`
in Lean did not display (the other 30 concern N. Ya. Vilenkin's work on special functions); the Lean Zulip archive
was reached only through web search; private repositories, Naproche and unpublished work were not covered.
If you know of earlier work, please open an issue and we will correct this page.

Closest existing formal work, which this repository does not supersede:

- [ProjectAinos](https://github.com/x-oai/ProjectAinos) (Lean 4): a Hawking-type length bound from focusing, with
  Kasner instances, and the redshift law along FLRW geodesics. Energy-condition based.
- [lightlike](https://github.com/LightLikeProject/lightlike) (Lean 4): `bigBang_age_le`, the bound age ≤ a/ȧ under
  the strong energy condition; a Hawking bound for FLRW; Penrose's theorem conditional on stated hypotheses.
- [physlib](https://github.com/leanprover-community/physlib) (Lean 4): a finite-past result for decelerating FLRW.

So the decelerating-universe bound in `BGV/FRW.lean` is **not** new: lightlike and physlib have versions of it.
The claim of priority is for the BGV theorem only. We did not build or audit these projects.

## Licence

Apache License 2.0, the same as Mathlib. See `LICENSE`.

## Authors

Jean-Roch Bécart and Claude (Anthropic, Claude Fable 5.2), working together as a team.
