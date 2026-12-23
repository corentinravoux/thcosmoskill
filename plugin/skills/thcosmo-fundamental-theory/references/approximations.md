# Approximations in fundamental-theory cosmology

Scope: the approximations that string-cosmology, swampland, quantum-cosmology and bounce calculations rely on, their range of validity as the cited papers state it, how they fail, and the convention traps; ends with the list a referee checks.

Snapshot: 2026-12-21

## Controlled expansions in string compactifications
<!-- key: controlled-expansions-in-string -->

### Leading order in α′ and g_s
<!-- key: leading-order-in-alpha-and-gs -->
- **Assumes:** the two-derivative ten-dimensional supergravity action plus the first known corrections; "in nearly all cases, at most the first non-vanishing correction in each expansion ($\alpha^{\prime}$ or $g_{\rm s}$) is known explicitly" (Baumann & McAllister, arXiv:1404.2601) [src: Sect. 3.3.3].
- **Regime:** for D3-branes in flat space, $R^4 = 4\pi g_s N (\alpha')^2$, so that "corrections in the α′ expansion can be ignored for $g_sN\gg1$, while as usual corrections in the string loop expansion can be ignored for $g_s\ll1$"; "for any fixed N, the string loop and α′ expansions cannot both be arbitrarily accurate" (arXiv:1404.2601) [src: Eq. 3.127 (PDF v1); Sect. 3.4.2]. <!-- num: not a value -->
- **How it fails:** the Dine–Seiberg problem: "metastable vacua are quite generally found at points in moduli space where the weak coupling expansions break down" (arXiv:1404.2601) [src: Sect. 3.3.3, inline]. The candidate de Sitter vacua of 2024 and 2026 are explicitly "at leading order in the α′ and g_s expansions" (arXiv:2406.13751; arXiv:2612.06295) [src: abstracts, inline], with 't Hooft coupling "as large as $g_s M\approx 3.45$" in the 2026 examples (arXiv:2612.06295) [src: abstract, inline].
- **Referee expects:** the order of each expansion stated; arXiv:1404.2601 (Sect. 3.3.3) for the Dine–Seiberg argument.

### Two-step moduli stabilisation (integrating out complex-structure moduli and dilaton)
<!-- key: two-step-moduli-stabilisation-integrating-out -->
- **Assumes:** the complex-structure moduli and dilaton have supersymmetric masses $m_{\rm flux}$ well above the Kähler-modulus mass, which is proportional to $W_0$ (arXiv:1404.2601) [src: Sect. 3.3.3].
- **Validity:** "integrating out the complex structure moduli and dilaton is consistent when these fields have large supersymmetric masses, which is the generic situation", as Baumann & McAllister summarise their Ref. 365 (arXiv:1404.2601) [src: Sect. 3.3.3].
- **How it fails:** for $h^{1,2}_{-}=0$ (arXiv:1404.2601), as Baumann & McAllister quote from their Refs. 361, 362, the dilaton "does not acquire a mass of order $m_{\rm flux}$, and it is not consistent to integrate out τ before studying the Kähler moduli" [src: Sect. 3.3.3, inline].

### KKLT control conditions
<!-- key: kklt-control-conditions -->
- **Assumes:** σ ≫ 1 (supergravity and α′ corrections under control) and aσ > 1 (single-instanton term reliable), not met "Generically, if the fluxes break supersymmetry", KKLT finding it "reasonable to expect that by tuning fluxes one can arrange so that $W_0 \ll 1$" (arXiv:hep-th/0301240) [src: Sect. II.C]; in Baumann & McAllister's notation $a(T+\bar{T})_{\star}\gg 1$ and $(T+\bar{T})_{\star}\gg 1$ (arXiv:1404.2601) [src: Sect. 3.3.3].
- **How it fails:** anti-brane backreaction (singular approximate solutions, arXiv:1404.2601, Sect. 3.4.2); a bound on the number of anti-branes, $g_s M^2 / 93$, for numerical solutions smeared over the tip of the Klebanov–Strassler throat (arXiv:2612.25294) [src: abstract]; the flattening of the uplift found from 10D by Moritz et al. (arXiv:1707.08678) [src: abstract].

### LVS expansion
<!-- key: lvs-expansion -->
- **Assumes:** ${\cal V}\gg\hat{\xi}\gg 1$ (arXiv:1404.2601) [src: Sect. 3.3.3, footnote 29]; $\hat\xi>0$; at least one small cycle that is a rigid exceptional divisor [src: Sect. 3.3.3].
- **How it fails:** the $N_b-1$ flat directions of the leading potential may be destabilised by further corrections, "leading to an LVS saddle point rather than a minimum" (arXiv:1404.2601) [src: Sect. 3.3.3]; with a T-brane uplift the string-frame volume is bounded by a topological number "often $\mathcal{O}(1)$ or smaller" (arXiv:2609.35985) [src: abstract].

### Additivity of uplift sectors
<!-- key: additivity-of-uplift-sectors -->
- **Assumes:** the supersymmetry-breaking sector sits "somewhere else" in the compactification and adds its energy to the AdS vacuum.
- **How it fails:** Baumann & McAllister call this picture "pervasive but potentially deceptive": "geometric separation does not imply complete decoupling of two sectors", since any positive-energy source couples to the volume and can shift it or "even drive runaway decompactification" (arXiv:1404.2601) [src: Sect. 3.4.1].

## Swampland statements: regime of validity
<!-- key: swampland-statements-regime-of-validity -->

- The refined de Sitter conjecture is supported "only in parametrically controlled regimes of string theory" (arXiv:1810.05506) [src: text after Eq. 3]; the asymptotic version "does not constrain KKLT-like constructions [108] since those vacua are not at parametric control" (arXiv:2102.01111) [src: Sect. 9.1].
- Andriot: the claims "can be better trusted" in "the classical or asymptotic regimes of string theory", and "most constraints come with assumptions, starting with the regime or the compactification ansatz: this offers ways to circumvent these obstructions" (arXiv:2603.25797) [src: Sect. 2.4].
- The O(1) constants (c, c′, λ) are not fixed by the conjectures: for the distance conjecture "determining how small this parameter can be is the main open question" (arXiv:2102.01111) [src: Sect. 6.2]; the strong de Sitter conjecture's $c=\sqrt{2}$ applies in field-space asymptotics (arXiv:2603.25797) [src: Eq. 2.77], and in 4d according to Andriot's summary [src: Sect. 2.4].
- The TCC bound $\int H dt<\ln(M_{pl}/H_f)$ assumes $w\geq-1$ when converted into a lifetime (arXiv:1909.11063) [src: Eq. 2.1 (PDF v5); Sect. 2.3, text before Eq. 2.3 (PDF v5)].

## Quantum cosmology
<!-- key: quantum-cosmology -->

### Minisuperspace and the semiclassical (saddle-point) approximation
<!-- key: minisuperspace-and-the-semiclassical-saddle -->
- **Assumes:** homogeneous closed FLRW with a scalar (arXiv:2303.08802) [src: Eq. 59], perturbations added on top; the wave function evaluated as a sum over saddle points (arXiv:2303.08802) [src: Eq. 106].
- **How it fails:** which saddles contribute depends on the contour; in the minisuperspace model with a positive cosmological constant, the Lorentzian Picard–Lefschetz treatment of Feldbrugge et al. finds a dominant saddle whose semiclassical exponential factor is "precisely the inverse of the famous Hartle-Hawking result" (arXiv:1703.02076) [src: abstract], while Diaz Dorronsoro et al. show that "the standard no-boundary wave function has a natural expression in terms of a Lorentzian path integral with its contour defined by Picard-Lefschetz theory" (arXiv:1705.05340) [src: abstract]. Normalisation by the gravitational path integral changes the probabilities (arXiv:2602.02682) [src: abstract].
- **Referee expects:** the contour and lapse range stated; arXiv:2303.08802 for the review.

### LQC effective equations
<!-- key: lqc-effective-equations -->
- **Assumes:** sharply peaked Gaussian states; Eq. 2 of arXiv:2612.10143 "tracks the trajectory followed by the peak of $\Psi_{\rm phy}$, ignoring the fluctuations encoded in the width of the wave packet" (arXiv:2612.10143) [src: Sect. 2.2]; "for completeness, it has also been extended to widely-spread Gaussian states by adding appropriate corrections" [src: Sect. 2.2].
- **How it fails:** Bojowald et al. find current models incompatible with a consistent space-time structure or carrying physical singularities (arXiv:2507.08116) [src: abstract]; the cuscuton representation reproduces the modified LQC background Friedmann equation, but "the corresponding perturbation theory is not uniquely determined by the background alone" (arXiv:2609.35222) [src: Sect. VI.B].

## Bounces
<!-- key: bounces -->

- **Flat sections in GR** require NEC violation at the bounce (arXiv:1603.05834) [src: Sect. V.G]; the argument for neglecting curvature is valid "In many cases of interest", "but it may not be as generic as one would spontaneously think" [src: Sect. V.G].
- **Matching across the bounce**: Finelli & Brandenberger keep the scale invariance of the curvature fluctuations "if this contracting phase can be matched via a nonsingular bounce to an expanding Friedmann cosmology" (arXiv:hep-th/0112249) [src: abstract]; the ekpyrotic bounce is singular in the low-energy EFT, "The time when the two branes collide corresponds to a singular bounce from the point of view of the low energy effective field theory" (arXiv:1603.05834) [src: Sect. II.D].

## Convention traps
<!-- key: convention-traps -->

- Factors of 2π in $\ell_s$ and $M_s$: Baumann & McAllister warn "Beware of factors of $2\pi$ in alternative definitions of these quantities in the literature" (arXiv:1404.2601) [src: Notation and Conventions]. <!-- num: not a value -->
- The power of $M_p$ in the de Sitter conjecture depends on the dimension; Ooguri et al. write the 4d formulas only (arXiv:1810.05506) [src: footnote 1].
- Bedroya & Vafa state results in d dimensions with the reduced Planck mass set to one, $M_{pl}=m_{pl}/\sqrt{8\pi}$ (arXiv:1909.11063) [src: Sect. 3.1, text after Eq. 3.3 (PDF v5)].
- The ekpyrotic potential of arXiv:1603.05834 (Eq. 35) uses $m_{\rm Pl}$, "the Planck mass", while Kallosh et al. write $M_p$ for a canonically normalised field (arXiv:hep-th/0104073) [src: abstract]; neither is converted here.
- Baumann & McAllister's equation and section numbers differ between the printed book-format PDF (3.113) and the arXiv HTML (319) for every equation of this skill (arXiv:1404.2601). <!-- num: not a value -->

## Numerical issues
<!-- key: numerical-issues -->

- Not verified this session: numerical construction of anti-brane solutions beyond the abstract of arXiv:2612.25294, and the numerical methods of no-boundary saddles (arXiv:2303.08802, Sect. 3.3, not read).

## Referee checklist
<!-- key: referee-checklist -->

1. The regime of each claim stated: order in α′ and $g_s$, value of $g_sM$ or of the volume, parametric control or not (arXiv:1404.2601, Sect. 3.3.3; arXiv:2612.06295).
2. For a de Sitter construction: every modulus stabilised, the two-step procedure justified, the uplift backreaction and the anti-brane bound addressed (arXiv:1707.08678; arXiv:1908.04788; arXiv:2612.25294).
3. For a swampland argument: which conjecture (original, refined, strong, asymptotic, TCC), with which constant and in which regime; a conjecture is not cited as a theorem (arXiv:1810.05506; arXiv:2603.25797, Sect. 2.4).
4. For string inflation: the checklist of arXiv:1404.2601, Sect. 4.6, including corrections to the inflaton potential from every moduli-stabilising effect.
5. For a quantum-cosmology prediction: contour, lapse range and normalisation stated (arXiv:1703.02076; arXiv:1705.05340; arXiv:2602.02682).
6. For LQC: the effective equation's state assumptions and the quantisation scheme of perturbations named (arXiv:2612.10143, Sects. 2.2, 5.3).
7. For a bounce: how the NEC is violated, stability of the violating sector, anisotropy and curvature through contraction (arXiv:1603.05834, Sects. V.G, VI).
8. Observational verdicts with dataset and pivot; measured values taken from cosmoskill, not from theory papers.
