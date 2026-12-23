# The CMB–BAO mismatch and its readings — thcosmo-tensions-model-building dossier

Scope: how the disagreement between CMB and BAO in ΛCDM arises, how each proposed reading maps onto it, what each reading costs, which data separate the readings, and which are shown to be degenerate.
Snapshot: 2026-12-23.
From: `references/subtopics.tsv`, rows `neutrino-mass-lensing-tau` (CosmoVerse arXiv:2504.01669, Sects. 2.3.1, 2.3.5) and `desi-evolving-de` (Sects. 2.3.4, 4.2.1; Li et al. arXiv:2606.21826).
Audit question: (4) How does the mismatch between CMB and BAO in the matter density turn into a preference for evolving dark energy, a negative neutrino mass, a higher optical depth, a larger lensing amplitude or early-time physics; which data separate these readings, and which are degenerate? <!-- num: not a value -->

The definitions of the effective masses and of $A_{\rm lens}$ are in `formalism.md#neutrino-mass-lensing-amplitude-and-optical`; the model cards in `models.md#responses-to-the-neutrino-mass-and-cmb-bao` and `models.md#a-higher-optical-depth`; the headline DESI results in `results.md#desi-and-the-neutrino-mass-tension`. How a negative mass is built in a Boltzmann code, and the neutrino-sector physics, are in `thcosmo-neutrinos-light-relics`, `deep/neutrino-mass-below-the-floor.md`. For early dark energy see `deep/early-dark-energy-limits-compared.md`.

## Conventions
<!-- key: conventions -->

- **Densities.** $\omega_X=\Omega_Xh^2$. $\omega_{cb}$ is the density of baryons and cold dark matter, $\omega_m$ that of all matter today, neutrinos included; $f_\nu$ is the neutrino share of it. The papers treat $\omega_{cb}$ as what the shape of the CMB spectra calibrates, and $\omega_m$ as what distances measure (arXiv:2603.18131) [src: Sect. II.A.1]. <!-- eq: notation -->
- **Recombination.** $a_\star$ is the scale factor at last scattering, $a_{\rm d}$ at photon–baryon decoupling, the drag epoch; $r_{\rm d}$ is the sound horizon there. $x_{\rm eq}$ is the radiation-to-matter ratio and $R_\star$ the baryon-to-photon ratio at last scattering (arXiv:2603.18131) [src: Eqs. 3.1 and 3.2 (PDF v2)]. <!-- num: not a value -->
- **MEDI.** The matter-era distance interval of Weiner 2026: $D_M(a_{\rm d},a_m)/r_{\rm d}$, the transverse comoving distance between decoupling and a scale factor $a_m$ late in the matter era. He takes $a_m$ at z = 2.330, the redshift of the DESI Lyman-α sample (arXiv:2603.18131) [src: Eq. 2.2 (PDF v2); Sect. II.A.3]. <!-- eq: notation -->
- **Three signed masses, not one.** "Full": every observable is extrapolated through zero mass (Elbers et al. 2024, arXiv:2407.10965) [src: Eq. 7]. "Lensing": only the CMB lensing spectrum is rescaled (Green & Meyers 2024, arXiv:2407.07878) [src: Sect. 2]. "Background": only the expansion rate changes (Lynch & Knox 2025, arXiv:2503.14470) [src: Eq. 8]. The numbers below carry the label. <!-- num: not a value -->
- **Oscillation floor.** At least 0.0588 eV for normal and 0.099 eV for inverted ordering (arXiv:2603.18131) [src: Sect. II.A.2]. Other papers round these values `[der]`.
- **Curvature sign.** $\Omega_k>0$ is negative curvature, an open universe (arXiv:2505.00659) [src: Sect. 5]. <!-- eq: notation -->
- **Dark energy.** w0wa means $w(a)=w_{0}+w_{a}(1-a)$ (arXiv:2505.00659) [src: Sect. 1, inline].

## The derivation
<!-- key: the-derivation -->

#### Step 1 — each data set alone is fine; the disagreement is in a plane

- In ΛCDM the DESI DR2 distances depend on $\Omega_m$ and $hr_{\rm d}$ only: $\Omega_m$ = 0.2975 ± 0.0086 and $hr_{\rm d}$ = 101.54 ± 0.73 Mpc, with correlation −0.92 (arXiv:2503.14738) [src: Eq. 17 and text after it]. The CMB (Planck and ACT lensing included) gives $\Omega_m$ = 0.3169 ± 0.0065 [src: Table V].
- DESI quantifies the difference in that plane: 2.3σ in ΛCDM, 1.9σ with DR1, and 2.0σ if CMB lensing is left out (arXiv:2503.14738) [src: Sect. VI, text after Eq. 18]. The neutrino mass is fixed at 0.06 eV there [src: Sect. VIII, first paragraph].
- The CMB does not measure $\Omega_m$ directly. At fixed acoustic angle, $\left.\Omega_{m}\right|_{\theta_{s}}\propto\left(\omega_{m}r_{\mathrm{d}}^{2}\right)^{5.32},$ so a small change of matter density is magnified (Loverde & Weiner 2024, arXiv:2410.00090) [src: Eq. 2.17 (PDF v2)]. At fixed acoustic angle, $x_{\rm eq}$ and $R_\star$ this becomes $\propto\left(a_{\star}\left[1+f_{\nu}\right]\right)^{5.32}.$ (arXiv:2410.00090) [src: Eq. 2.20 (PDF v2)].
- Lynch & Knox say the same in terms of Λ: the feature in the BAO data is best fitted in ΛCDM by a high cosmological constant, "which is equivalent to a much more moderate decrease to the value of the matter density"; $\delta\omega_{\Lambda}\simeq-13\delta\omega_{\nu}$ "for masses near the minimum" (arXiv:2503.14470) [src: Sect. II.D, inline].

#### Step 2 — two separate discrepancies

- *Matter-density deficit.* The total matter density from CMB-calibrated BAO comes out below the density of baryons and CDM from the CMB, although massive neutrinos can only add to it (arXiv:2503.14470) [src: Sect. I]. <!-- num: not a value -->
- *Lensing excess.* CMB lensing is stronger than expected. When lensing reconstruction is included, lensing constrains about $\omega_{\rm cb}-0.7\omega_{\nu}$, and BAO constrain $\omega_{\rm cb}+\omega_{\nu}$, so the two probe the neutrino mass in different directions (arXiv:2503.14470) [src: Sect. VI, inline; Sect. II.D].
- A solution of one need not solve the other: "there are model extensions that can solve the matter-density deficit but do not solve the excess lensing problem, and vice versa" (arXiv:2503.14470) [src: Sect. V]. This is the most useful question to put to each reading below `[der]`. <!-- num: not a value -->

#### Step 3 — where on the light path the mismatch sits

- Weiner 2026 subtracts the distance to z = 2.330, inferred from all DESI BAO, from the distance to decoupling. What remains depends almost only on matter: in ΛCDM dark energy shortens it by 0.4% (arXiv:2603.18131) [src: Sect. II.A.3].
- Measured, with DESI DR2 and the CMB acoustic angle: 55.423 ± 0.075 if ΛCDM holds at all redshifts; 55.46 ± 0.12 if nothing is assumed beyond z = 2.330, with a cosmological constant or with a constant equation of state below it; 55.38 ± 0.13 with w0wa below it (arXiv:2603.18131) [src: Fig. 3].
- Predicted from the shape of the CMB spectra (Planck PR3, ACT DR6, SPT-3G D1, without lensing reconstruction): 55.20 ± 0.11 for massless neutrinos; 55.01 (+0.13, −0.16) with the mass marginalised above 59 meV (arXiv:2603.18131) [src: Fig. 3; Sect. II.C.2].
- The tension is about 1.7σ for massless neutrinos and 2.6σ for a cosmological constant with masses compatible with oscillations, "degrading only by about" 0.5σ if dark energy evolves below z = 2.330 or if masses below 59 meV are allowed (arXiv:2603.18131) [src: Sect. II.C.2].
- His conclusion: the excess is "far more likely to be explained by dynamics at high redshift" than at low redshift, and the density deficit follows from the distance excess "rather than vice versa" (arXiv:2603.18131) [src: Sect. II.C.2; Sect. IV.B]. <!-- num: not a value -->

#### Step 4 — the ways to move the prediction

The grouping in three routes is made here `[der]`; Reeves et al. name the first and the third. <!-- num: not a value -->

- Reeves et al. 2026 write Weiner's interval as $\frac{D_{M}(a_{d},a_{m})}{r_{d}}\propto(\omega_{\rm cb}r_{d}^{2})^{-1/2}\left[1-\Delta_{\rm DE}\right],$ neglecting the weak dependence on equality and the small contribution of massive neutrinos; $\Delta_{\rm DE}$ is the fractional shortening by dark energy above z = 2.33 (arXiv:2611.32857) [src: Eq. 3].
- Route 1, before decoupling: lower $\omega_{\rm cb}r_{\rm d}^2$. At fixed radiation-to-matter and baryon-to-photon ratios $\omega_{\rm cb}\,r_{d}^{2}\propto a_{\star},$ so an earlier recombination raises the interval (arXiv:2611.32857) [src: Eq. 4]. A larger optical depth or lensing amplitude lowers $\omega_{\rm cb}$ instead (Part C).
- Route 2, during matter domination: dilute matter faster than usual, or bend the light path (decaying dark matter, dark forces, curvature) (arXiv:2603.18131) [src: Sect. III.B]. <!-- num: not a value -->
- Route 3: remove the shortening by dark energy, which "roughly matches the magnitude of the discrepancy" (arXiv:2611.32857) [src: Sect. 2.4]. It "typically occurs" in w0wa fits to CMB and BAO when they are extrapolated to these redshifts [src: same place]. <!-- num: not a value -->
- What does *not* work is a change of $r_{\rm d}$ alone: "a small rescaling of units cannot explain the sign of the matter-era distance tension" (arXiv:2603.18131) [src: Sect. III.A.3]. Nor can the density of any single standard component be adjusted to alter the prediction "without modifying the fit to the CMB spectra" [src: Sect. III.A, text after Eq. 3.4 (PDF v2)]. DESI makes a related remark for a hypothetical common shift of 1.5% of its distances: it could not be explained by a change of $r_{\rm d}$, "as that would also shift the CMB constraints" (arXiv:2503.14738) [src: Sect. VII.C].

## Variants and what they cost
<!-- key: variants-and-what-they-cost -->

### Part A — evolving dark energy
<!-- key: part-a-evolving-dark-energy -->

- *Mapping.* The w0wa fit works in two places. At high redshift: for an equation of state near −2 at z = 2.330, as inferred by DESI alone, the half-percent shortening of the interval by dark energy "is reduced by a factor of 30" (arXiv:2603.18131) [src: Sect. III.D.1]. At low redshift: it changes the ratio $D_M/D_H$ at z < 1, which modified recombination with a cosmological constant leaves unchanged (arXiv:2611.32857) [src: Sect. 3.3]. <!-- eq: notation -->
- *Gain in fit.* DESI DR2 with CMB: Δχ² = −12.5, 3.1σ; without CMB lensing −9.7, 2.7σ (arXiv:2503.14738) [src: Table VI]. With the compressed prior on the acoustic angle and early densities alone, 2.4σ, "because the (Planck+ACT) CMB lensing likelihood makes a sizable contribution" [src: Sect. VII.C].
- *One parameter is not enough.* Constant w with DESI and CMB gives −1.055 ± 0.036 (arXiv:2503.14738) [src: Table V]. Elbers et al. note that evolution "appears to be necessary" to move the effective mass (arXiv:2407.10965) [src: Sect. III]. Bonici et al. trace this to the acoustic angle, which must stay fixed (arXiv:2612.18978) [src: Sect. 1].
- *Critique.* The gain at high redshift rests on "the extrapolation of linear-in-a approximations of the equation of state to high redshift", where the expansion "is least valid" (arXiv:2603.18131) [src: Sect. III.D]. It is "not strictly guaranteed in any dark energy model that resembles the phenomenological fit at low redshift" [src: Sect. IV.C]. <!-- num: not a value -->

### Part B — an effective negative neutrino mass
<!-- key: part-b-an-effective-negative-neutrino-mass -->

- *Mapping, geometry.* $M_\nu$ is read from the difference between late and early matter densities. A negative value means "a would-be decrement in the late-time matter abundance compared to the fiducial value" or "an incompatibility of standard neutrino physics with ΛCDM (or vice versa)" (arXiv:2410.00090) [src: Sect. III.A.1]. <!-- num: not a value -->
- *Mapping, growth.* A mass suppresses clustering, so a negative one mimics more lensing. Along the CMB degeneracy $\Delta M_{\nu}\approx 5\Delta\tau\approx 2.5\Delta\ln A_{L}$ in eV (Jhaveri et al. 2025, arXiv:2504.21813) [src: Eq. 4].
- *Gain in fit.* Relative to ΛCDM with physical masses (Planck, ACT lensing, DESI DR1), the full signed mass improves BAO by 2.13, high-ℓ TT by 2.09 and low-ℓ EE by 2.55; w0wa with physical masses improves BAO by 4.13, TT by 3.13 and EE by 2.57 (arXiv:2407.10965) [src: Table I]. The authors add that the dark-energy fits do so "with one or two additional parameters" [src: Sect. III].
- *Which channel?* The papers disagree; see "What goes wrong". The one analysis that fits both at once finds geometry −0.07 ± 0.10 eV and growth −0.13 (+0.10, −0.12) eV, equal within 0.4σ, while 0.058 eV in both lies outside the 2σ region (Ge et al. 2026, arXiv:2610.20977) [src: Eqs. 9 and 10; Sect. V.B].
- *Limits of the parameter.* It is a diagnostic. Weiner objects that a signed mass that changes only low-redshift distances, as in Graham et al. (his Ref. 62, arXiv:2508.20999), "does not capture the main effect" and "artificially sharpens the measurement" (arXiv:2603.18131) [src: Sect. II.C.2]. <!-- num: not a value -->

### Part C — a higher optical depth, or more lensing
<!-- key: part-c-a-higher-optical-depth-or-more-lensing -->

- *Mapping.* The small-scale CMB fixes $A_{\rm s}e^{-2\tau}$; a larger τ means a larger $A_{\rm s}$, more lensing, and a lower $\omega_c$ to compensate. At fixed acoustic angle this lowers $\Omega_m$ and raises $H_0$ (arXiv:2612.18978) [src: Sect. 4]. Sailer et al. fit the direction as $\Omega_{\rm m}(\tau)=0.349-0.505\,\tau$ for high-ℓ CMB with lensing (arXiv:2504.16932) [src: caption of Fig. 1, inline].
- *τ and $A_{\rm lens}$ are locally degenerate.* $\delta C_{\ell}^{XY}\simeq\frac{\partial C_{\ell}^{XY}}{\partial A_{\rm lens}}\left(\delta A_{\rm lens}+2.1\,\delta\tau\right).$ (arXiv:2612.18978) [src: Eq. 4.3 (PDF v1)]. It is "a local spectral degeneracy rather than an exact symmetry" [src: Sect. 4]. The physics differs: τ raises the clustering itself, $A_{\rm lens}$ "supplies it without stronger matter clustering" [src: Sect. 5].
- *Effect.* With BAO, high-ℓ CMB and CMB lensing, a prior τ = 0.09 in place of 0.06 lowers the CMB–BAO difference from 2.1σ to 0.9σ, moves the full signed mass from −0.08 (+0.05, −0.06) to 0.01 ± 0.06 eV, and lowers the preference for w0wa from 2.8σ (Δχ² = −10.75) to 1.4σ (−3.82), which the abstract rounds to ≃ 1.5σ (arXiv:2504.16932) [src: main text on the impact of the optical depth; its paragraphs "Neutrino mass" and "Evolving dark energy" (PDF v2)].
- *Cost.* The low-ℓ EE data. Without them CMB and BAO give τ = 0.091 ± 0.011 at a mass of 0.06 eV, in 2.7σ tension with low-ℓ EE (arXiv:2504.21813) [src: Eq. 6; Sect. III.C]. More freedom in reionisation (RELIKE with SRoll2) lowers this to 2.3σ and cannot "allow a full reconciliation" [src: Sect. IV].
- *Limit.* The effect is not monotonic: with DESI DR2 added, priors centred at 0.06 and at 0.12 both fail the test of predictive calibration (POT-C, p < 0.05) and 0.09 passes, for all three high-ℓ likelihoods (arXiv:2612.18978) [src: Table 1; Sect. 4]. The authors call these runs "diagnostic tests of the role of τ" [src: Sect. 4].
- *How far does it go?* Freeing τ eases the distance excess "only by about" 0.6σ with massless neutrinos, and the interval "remains poorly fit" (arXiv:2603.18131) [src: Sect. IV.B]. Dropping low-ℓ polarisation "is far more effective at resolving the CMB lensing excess" [src: same place].
- *Why it works is disputed.* Jhaveri et al. say that lensing forms "a substantial part of the constraint on the sound horizon", which a free τ relaxes (arXiv:2504.21813) [src: Sect. III.B]. Weiner replies that "neither the premise nor the conclusion is the case": leaving out lensing reconstruction and marginalising over the lensing of the two-point spectra, the error on $r_{\rm d}$ grows only from 0.17% to 0.21%, and the useful effect is the fall of $\omega_{cb}$ (arXiv:2603.18131) [src: Sect. III.A.3].
- *External checks of τ.* Patchy kSZ with the end of reionisation gives τ < 0.0686 at 95%, against 0.09 at about 3.1σ, within the AMBER model of reionisation; "some model dependence nonetheless remains" (Thornton et al. 2026, arXiv:2612.07860) [src: abstract]. A transient early phase driven by supermassive Pop III stars can reach about 0.09 and stay consistent with kSZ and Lyman-α data (Bansal et al. 2026, arXiv:2611.16005) [src: abstract].

### Part D — spatial curvature
<!-- key: part-d-spatial-curvature -->

- *Mapping.* Curvature this small changes only the distance to last scattering, not the BAO distances or $r_{\rm d}$. For their choice of data the best-constrained CMB combination becomes $\Omega_{m}h^{3}(1-7\Omega_{k})=0.09603\pm 0.00026.$ (Chen & Zaldarriaga 2025, arXiv:2505.00659) [src: Eq. 2.3 (PDF v2)]. The higher $H_0$ from BAO is thus translated into $\Omega_k$ of about 0.002 [src: Sect. 2]. <!-- eq: notation -->
- *Result.* DESI DR2 with CMB: $10^3\Omega_k$ = 2.3 ± 1.1 (arXiv:2503.14738) [src: Table V]. Weiner converts his full acoustic-scale result (DESI DR2 and the CMB, with a CMB prior on the baryon and CDM densities) to 2.4 ± 1.1, taking a matter density of 0.295; his estimate from the interval alone gives nearly the same ratio of curvature to matter density (arXiv:2603.18131) [src: Sect. III.B.3; Fig. 7].
- *Degeneracy with the mass.* Keeping the acoustic angle fixed requires $1.4\Omega_{k}=0.4f_{\nu}$, a slope $\Delta f_{\nu}/\Delta\Omega_{k}=3.5$. It is "not exact", since BAO also constrain the shape of the expansion and CMB lensing probes growth (arXiv:2505.00659) [src: Sect. 3, inline].
- *Cost.* The preferred value lowers CMB lensing by just over a percent, so it slightly worsens the lensing excess, a penalty that grows for heavier neutrinos (arXiv:2603.18131) [src: Sect. III.B.3]. <!-- num: not a value -->
- *With dark energy.* If w0wa is free and supernovae are added, DESI finds curvature within 1σ of flat, and freeing curvature "does not shift the posterior in w0 and wa towards ΛCDM" (arXiv:2503.14738) [src: Table V; Sect. VII.C].

### Part E — early-time physics
<!-- key: part-e-early-time-physics -->

- *Earlier recombination.* The interval scales as $1/\sqrt{a_{\star}}$; a decrease of $a_\star$ by "about a percent" accommodates the half-percent excess (arXiv:2603.18131) [src: Sect. III.A.1, inline]. A varying electron mass realises it. Raising $h$, $1+f_\nu$, $1/a_\star$, $\omega_b$ and $\omega_c$ in proportion leaves BAO distances and the primary CMB unchanged, so heavier neutrinos and larger $h$ go together, the opposite of ΛCDM (arXiv:2410.00090) [src: Sect. IV.B]. Its power to solve the Hubble tension with massive neutrinos is "ultimately limited" by neutrino free-streaming in the growth allowed by Planck [src: same place]. <!-- eq: notation -->
- *Its gain in fit.* Seven recombination amplitudes (ModRec) improve P-ACT by 12.1 in χ² and DESI BAO by 0.9 only; w0wa improves them by 5.1 and 4.0 with two parameters (Reeves et al. 2026, arXiv:2611.32857) [src: Table 2, with ACT DR6 lensing, galaxy clustering and ISW in the fit].
- *More energy before recombination.* At fixed $x_{\rm eq}$ and $R_\star$ extra radiation changes no acoustic observable; real fits trade these ratios against damping, so small shifts remain. A larger early fine-structure constant "alone resolves" the excess, but for massless neutrinos. For early dark energy "the inference of" $\omega_{cb}r_{\rm d}^2$ "is only marginally altered"; Weiner quotes the SPT-3G analysis, 2.8σ in ΛCDM against 2.5σ (arXiv:2603.18131) [src: Sect. III.A.2]. An improved joint fit "does not uniquely identify a reduction in tension" [src: same place, footnote 14]. <!-- eq: notation -->
- *The other view.* Schöneberg et al. 2026 stay in the plane of $\Omega_m$ and $hr_{\rm d}$. Early solutions fitted with a local $M_B$ prior move along the CMB line to higher $hr_{\rm d}$ and lower $\Omega_m$, a region where BAO with DES Dovekie supernovae prefer w0wa by less than 0.5σ (arXiv:2608.07654) [src: main text, "Constraints from the CMB" and Fig. 1]. The price is supernovae: "roughly speaking, one trades" a fall from about 2.5σ to 1.3σ in the preference for a rise from 1.8σ to 2.3σ in $\Omega_m$ against supernovae [src: main text, "Supernovae strike back"].

### Part F — other physics after decoupling
<!-- key: part-f-other-physics-after-decoupling -->

- *Decaying dark matter.* A fraction of 1.6 ± 0.7 percent of all matter (his definition) decaying near z = 150 would remove the excess (semi-analytic, neutrino mass 60 meV) (arXiv:2603.18131) [src: Sect. III.B.1]. With P-ACT and DESI DR2, and a fixed decaying component, the background signed mass moves from −0.088 ± 0.079 to 0.11 ± 0.07 eV (arXiv:2503.14470) [src: Eqs. 14 and 17]. It suppresses lensing, so the lensing excess is "exacerbated in proportion" (arXiv:2603.18131) [src: Sect. III.B.1].
- *Dark forces.* A long-range force on all dark matter, of strength (0.5 ± 0.23) percent of gravity in the same estimate, makes its mass decay with time. Forces mediated by light scalars "have no impact on the CMB lensing excess", and so avoid that penalty (arXiv:2603.18131) [src: Sect. III.B.2].

### Part G — what separates the readings
<!-- key: part-g-what-separates-the-readings -->

| Pair | Do current data separate them? | What would, or does | Source and place |
|---|---|---|---|
| Evolving dark energy against modified recombination | Partly: "partially degenerate but not interchangeable". With both free, the data move to w0wa and recombination returns to standard | $D_M/D_H$ at z < 1. A mock with w0wa fitted by ModRec leaves Δχ² = 4.58, of which 3.82 from BAO; the reverse mock leaves 9.94, of which 8.88 from the CMB (P-ACT) | arXiv:2611.32857 [src: Sects. 3.1 and 3.4; Table 3] |
| Evolving dark energy against any high-redshift solution | The part added by the CMB is degenerate; the part from DESI alone is not | $D_M/D_H$ at z = 0.51 and 0.706: without them the preference left by the solutions falls to about 0.5σ | arXiv:2603.18131 [src: Sect. III.D.2; Figs. 9 and 11] |
| Evolving dark energy against higher τ | Not by a single effective mass, which "responds to both" | **Forecast** (SPT-3G, Simons Observatory, CMB-S4, each with DESI DR3): unmodelled w0wa at the DESI DR2 best fit biases the geometric mass by 3.1–4.2σ and growth by 1.1–1.3σ; enforcing τ near 0.054 when the truth is near 0.09 biases growth by 2.7–3.6σ and geometry by at most 0.23σ | arXiv:2610.20977 [src: Sect. VI, Figs. 10 and 11] |
| Curvature against evolving dark energy and ΛCDM | w0wa fits the ratio $D_M/D_H$ better, at the price of phantom crossing; no significance is given | **Forecast**: a Stage-V spectroscopic survey (Spec-S5) at z from 2.1 to 4.5; curvature predicts distances shorter by roughly 0.5%, seen at more than 5σ | arXiv:2505.00659 [src: Sects. 2 and 4, Fig. 6] |
| Higher τ against larger $A_{\rm lens}$ | Degenerate in the smoothing of the peaks, to first order | Low-ℓ EE, and the reconstruction of lensing, which limits the larger clustering that a high τ implies | arXiv:2612.18978 [src: Eq. 4.3 (PDF v1); Sects. 4 and 5] |
| Curvature against neutrino mass | Degenerate in the acoustic angle, not exactly | Shape of the expansion history from BAO, and CMB lensing | arXiv:2505.00659 [src: Sect. 3] |
| Decaying dark matter against neutrino mass | Nearly degenerate in the background | CMB lensing: both suppress it, and PR3 and P-ACT prefer more; with PR4 a non-zero decaying part is preferred | arXiv:2503.14470 [src: Sect. IV.B] |
| CMB–BAO solutions against the supernova problem | Separate problem: no early-time change and no neutrino mass reconciles BAO with supernovae | Low-redshift expansion only | arXiv:2410.00090 [src: Sect. IV.A]; arXiv:2608.07654 [src: main text, "Geometrical constraints from BAO and SN"] |

## Numbers
<!-- key: numbers -->

### Neutrino mass once each reading is allowed
<!-- key: neutrino-mass-once-each-reading-is-allowed -->

One paper, one data set: DESI DR2 with Planck, ACT and SPT temperature and polarisation, physical masses (prior M ≥ 0). Upper limits at 95% in eV, read from the labels of Fig. 8 (arXiv:2603.18131) [src: Fig. 8; Sect. III.C]. The middle column says how much of the posterior lies below the normal-ordering floor.

| Model | Limit | Posterior incompatible with normal ordering | Limit without low-ℓ EE | Source and place |
|---|---|---|---|---|
| ΛCDM | 0.065 | 93% | 0.131 | arXiv:2603.18131 [src: Fig. 8] |
| ΛCDM without DESI | 0.193 | 53% | not given | arXiv:2603.18131 [src: Fig. 8] |
| Decaying dark matter | 0.080 | 87% | 0.316 | arXiv:2603.18131 [src: Fig. 8] |
| Curvature | 0.102 | 78% | 0.313 | arXiv:2603.18131 [src: Fig. 8] |
| Dark force | 0.135 | 68% | 0.466 | arXiv:2603.18131 [src: Fig. 8] |
| Varying electron mass | 0.160 | 60% | 0.672 | arXiv:2603.18131 [src: Fig. 8] |

### Preference for w0wa once each reading is allowed
<!-- key: preference-for-w0wa-once-each-reading-is-allowed -->

| Case | Preference | Assumptions | Source and place |
|---|---|---|---|
| DESI DR2 alone | 2.0σ | Posterior distance from (w = −1 at z = 0.5, wa = 0), mass 60 meV, CMB as a compressed prior without lensing reconstruction | arXiv:2603.18131 [src: Fig. 9; Sect. III.D.2] |
| DESI with CMB prior | 2.7σ | Same | arXiv:2603.18131 [src: Fig. 9] |
| DESI with the CMB angle only, or matter densities only | 1.7σ, 1.8σ | Same | arXiv:2603.18131 [src: Fig. 9] |
| with varying electron mass, dark force, or decaying dark matter | 1.6σ each | Same, extension marginalised | arXiv:2603.18131 [src: Fig. 9] |
| with curvature | 1.8σ | Same, extension marginalised | arXiv:2603.18131 [src: Fig. 9] |
| CMB without low-ℓ EE, with BAO | ΛCDM inside the 95% region | PR3 plik TTTEEE, PR4+ACT+SPT lensing, DESI DR2, mass 0.06 eV; with low-ℓ EE it is outside | arXiv:2504.21813 [src: Sect. III.C, Fig. 8] |
| τ prior 0.09, no low-ℓ EE | 1.4σ (Δχ² = −3.82) | High-ℓ CMB, lensing, DESI DR2; no supernovae | arXiv:2504.16932 [src: main text, paragraph on evolving dark energy (PDF v2)] |

### Signed masses by definition
<!-- key: signed-masses-by-definition -->

| Definition | Value (eV, one-sigma errors) | Assumptions | Source and place |
|---|---|---|---|
| Full, ΛCDM | −0.125 (+0.058, −0.070) | Planck low-ℓ and PR4 CamSpec, PR4 and ACT DR6 lensing, DESI DR1 | arXiv:2407.10965 [src: Sect. III] |
| Full, w0wa | 0.06 (+0.15, −0.10) | Same | arXiv:2407.10965 [src: Sect. III] |
| Lensing, ΛCDM | −0.156 (+0.093, −0.085) | Planck 2018, ACT and Planck lensing, DESI DR1 | arXiv:2407.07878 [src: Table 1] |
| Lensing, w0wa | −0.06 (+0.11, −0.10) | Same | arXiv:2407.07878 [src: Table 1] |
| Lensing, w ≥ −1 imposed | −0.210 ± 0.097 | Same; non-phantom w0wa | arXiv:2407.07878 [src: Table 1] |
| Background, ΛCDM | −0.123 ± 0.081 | Planck PR3 compressed, DESI DR2 | arXiv:2503.14470 [src: Eq. 11] |
| Background, $A_{\rm 2pt}$ marginalised | −0.017 ± 0.089 | Same, lensing of the two-point spectra removed | arXiv:2503.14470 [src: Eq. 12] |
| Background, ΛCDM | −0.054 ± 0.074 | Planck PR4 compressed, DESI DR2 | arXiv:2503.14470 [src: Eq. 13] |
| Full, with curvature | −0.011 (+0.052, −0.050) | Planck and ACT DR6, DESI DR2, supernovae (sample not named in the abstract for this value); tension with 0.06 eV falls from 2.59σ to 1.17σ | arXiv:2603.13208 [src: abstract] |

### Cost and gain of the optical-depth and lensing readings
<!-- key: cost-and-gain-of-the-optical-depth-and-lensing -->

Δχ² relative to ΛCDM with a mass of 0.06 eV, for Planck PR3, joint lensing and DESI DR2 (arXiv:2504.21813) [src: Table I; Sect. II].

| Change | Best-fit τ | Δχ² | Of which not from low-ℓ EE | Source and place |
|---|---|---|---|---|
| Mass set to 0 | 0.061 | −4.52 | −2.87 | arXiv:2504.21813 [src: Table I] |
| $A_L$ free (best fit 1.09), mass 0.06 eV | 0.050 | −10.05 | −6.41 | arXiv:2504.21813 [src: Table I] |
| Low-ℓ EE dropped, mass 0.06 eV | 0.092 | −5.87, with fewer data | −5.87 | arXiv:2504.21813 [src: Table I] |
| SRoll2 with RELIKE prior, mass 0.06 eV | 0.070 | −0.45 | −1.68 | arXiv:2504.21813 [src: Table I] |
| Large-scale power suppressed below a cutoff, SRoll2, mass 0.06 eV | 0.070 | −1.96 | −2.96 | arXiv:2504.21813 [src: Table I] |

### Modified recombination against w0wa
<!-- key: modified-recombination-against-w0wa -->

Relative to ΛCDM, with CMB, DESI DR2 and the 5×2pt data of ACT DR6 lensing, DESI Legacy galaxies and Planck ISW; mass fixed at 0.06 eV (arXiv:2611.32857) [src: Table 2; Sect. 2]. ln B > 0 favours the extension; it depends on the prior widths [src: Sect. 3.3, footnote 3].

| CMB data | Model (extra parameters) | Δχ² CMB | Δχ² BAO | Δχ² total | ΔAIC | ln B | Source and place |
|---|---|---|---|---|---|---|---|
| Planck 2018 | ModRec (7) | −9.8 | −0.7 | −12.8 | +1.2 | −11.3 | arXiv:2611.32857 [src: Table 2] |
| Planck 2018 | w0wa (2) | −7.6 | −4.2 | −14.5 | −10.5 | +2.7 | arXiv:2611.32857 [src: Table 2] |
| Planck PR4 | ModRec (7) | −6.3 | −0.4 | −7.1 | +6.9 | −14.8 | arXiv:2611.32857 [src: Table 2] |
| Planck PR4 | w0wa (2) | −4.1 | −3.6 | −7.6 | −3.6 | −1.0 | arXiv:2611.32857 [src: Table 2] |
| P-ACT | ModRec (7) | −12.1 | −0.9 | −13.3 | +0.7 | −14.1 | arXiv:2611.32857 [src: Table 2] |
| P-ACT | w0wa (2) | −5.1 | −4.0 | −9.1 | −5.1 | −0.4 | arXiv:2611.32857 [src: Table 2] |

## What goes wrong
<!-- key: what-goes-wrong -->

- Asking whether "the" negative mass comes from geometry or lensing without saying how it is defined. Green & Meyers rescale lensing only and conclude that expansion data "do not meaningfully constrain" the mass (arXiv:2407.07878) [src: Sect. 2.1]. Loverde & Weiner and Lynch & Knox find the geometric magnification of Step 1 (arXiv:2410.00090) [src: Sect. V]; (arXiv:2503.14470) [src: Sect. II.D]. Ge et al., replacing data by mocks at the CMB-only best fit, call the disagreement of CMB with BAO "the leading cause" and the role of lensing "sub-dominant"; with mocks at the joint best fit, no single data set drives the limit (arXiv:2610.20977) [src: Sect. II.B]. <!-- num: not a value -->
- Saying that w0wa removes the preference for a negative mass. It does for the full mass, at 0.06 eV; for the lensing mass the best fit "remains negative although shifted slightly towards positive values" (arXiv:2407.07878) [src: Sect. 3.2]. Elbers et al. note the "different conclusions" and say that they "warrant further investigation" (arXiv:2407.10965) [src: Sect. III, footnote 4].
- Taking a softer CMB fit for a solution. Dropping low-ℓ EE also widens the predictions, "which could reduce the power of the test rather than resolve the discrepancy" (arXiv:2612.18978) [src: Sect. 4]. That is why the authors repeat it with priors of fixed width. <!-- num: not a value -->
- Reading closeness in the plane of $\Omega_m$ and $H_0$ as consistency. At τ = 0.12 the parameters lie closest to DESI and the test fails again: agreement there "is not by itself sufficient" (arXiv:2612.18978) [src: Sect. 4].
- Expecting τ to solve everything. BAO and supernovae disagree with each other, and the optical-depth solution "cannot simultaneously resolve the tension between CMB, BAO and SN" (arXiv:2504.21813) [src: Sect. V]. <!-- num: not a value -->
- Confusing the sign of curvature. DESI with CMB prefers $\Omega_k>0$, negative curvature (arXiv:2505.00659) [src: Sect. 1]. Lynch & Knox mention the opposite sign, $\Omega_K<0$, as what would help the *lensing* excess (arXiv:2503.14470) [src: Sect. V, "Boosted lensing power"]. One discrepancy asks for one sign, the other for the other `[der]`. <!-- eq: notation -->
- Making a fit "agnostic to recombination" by freeing $r_{\rm d}$ while keeping the ΛCDM prior on the matter density. Such analyses are "not meaningfully agnostic to recombination-era physics" (arXiv:2603.18131) [src: Sect. III.A.2]. <!-- num: not a value -->
- Quoting evidence for evolving dark energy without its early-universe assumption. Schöneberg et al.: it "is not a model-independent statement, and is instead conditioned on whatever early universe physics is assumed" (arXiv:2608.07654) [src: main text, Conclusions]. <!-- num: not a value -->
- Treating the disagreement as established. Efstathiou 2026 finds $\omega_m$ from BAO lower than the Planck–ACT value by about 2σ, "not a serious discrepancy", and lists the optical depth, large-scale curvature power and CMB likelihoods as possible systematics that "can mimic evolving dark energy" (arXiv:2611.37391) [src: abstract].
- Two printed values of the measured interval. Reeves et al. quote 55.42 ± 0.12 from Weiner 2026 (arXiv:2611.32857) [src: Sect. 2.4]; version 2 of that paper prints 55.423 ± 0.075 with ΛCDM throughout and 55.46 ± 0.12 for the high-redshift-agnostic case (arXiv:2603.18131) [src: Fig. 3]. The text of Weiner 2026 gives the residual preference without the two low-redshift ratios as 0.5σ in the caption of Fig. 11 and "as low as" 0.4σ in the body [src: Sect. III.D.2].

## Reading list
<!-- key: reading-list -->

- Data: DESI Collaboration 2025, arXiv:2503.14738, Sects. VI, VII.C and VIII.
- Foundation of the geometric reading: Loverde & Weiner 2024, arXiv:2410.00090, Sects. II.B and IV.
- The clearest separation of the two discrepancies: Lynch & Knox 2025, arXiv:2503.14470, Sects. II.D and V.
- A recent general framing, with analytic sensitivities to recombination, dark-matter dynamics, curvature, neutrino masses and dark energy: Weiner 2026, arXiv:2603.18131.
- Signed masses: Elbers et al. 2024, arXiv:2407.10965; Green & Meyers 2024, arXiv:2407.07878; Ge et al. 2026, arXiv:2610.20977.
- Optical depth: Sailer et al. 2025, arXiv:2504.16932; Jhaveri et al. 2025, arXiv:2504.21813; against it, Thornton et al. 2026, arXiv:2612.07860.
- Curvature: Chen & Zaldarriaga 2025, arXiv:2505.00659.
- Early physics against late: Schöneberg et al. 2026, arXiv:2608.07654; Reeves et al. 2026, arXiv:2611.32857.
- Critiques: Bonici et al. 2026, arXiv:2612.18978, on what counts as consistency; Efstathiou 2026, arXiv:2611.37391.

## Not verified
<!-- key: not-verified -->

- Read in the abstract only: arXiv:2612.07860, arXiv:2611.16005, arXiv:2611.37391 and arXiv:2603.13208. Zaldarriaga 2026 finds that the leading direction of the low-redshift distances measures $\Omega_mh^2$ and carries most of the tension, and that with curvature free the two measurable directions of BAO "independently prefer positive spatial curvature", one of them poorly constrained (arXiv:2606.30527) [src: abstract]; whether this means $\Omega_k>0$ was not checked. <!-- eq: notation -->
- No published reply to Weiner 2026 (arXiv:2603.18131) was found in this search (2026-12-23), and no analysis that frees τ, curvature, recombination and w0wa together. <!-- num: not a value -->
- The values from Figs. 3, 8, 9 and 11 of arXiv:2603.18131 are printed labels, read in the PDF text of version 2, not points taken from a curve. <!-- num: not a value -->
- `[der]` The comparisons of Part G mix definitions of significance: posterior distances, effective chi-square differences and Fisher biases. They say which data matter, not which reading is right. <!-- num: not a value -->
