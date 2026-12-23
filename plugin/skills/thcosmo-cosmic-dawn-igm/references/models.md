# Models of the intergalactic medium, cosmic dawn and reionisation

Scope: models of the ultraviolet background and of helium reionisation, of the Lyα forest, of the cosmic-dawn 21 cm signal (with Population III stars), and of hydrogen reionisation (photon counting, density threshold, excursion set, abundance matching, late end).

Snapshot: 2026-12-23

Statuses quote published verdicts only. Measured spectra, limits and histories are in cosmoskill (`cosmo-lyman-alpha`, `cosmo-reionization-21cm`); exotic heating and cooling by dark matter are in `thcosmo-dark-matter-models`.

## Radiation background and helium
<!-- key: radiation-background-and-helium -->

### Synthesis models of the ultraviolet background
<!-- key: synthesis-models-of-the-ultraviolet-background -->
- **Defining equations:** the background is the solution of the cosmological radiative-transfer equation for given source emissivities and absorber distribution; Haardt & Madau 2012 add, among others, "the sawtooth modulation of the background intensity from resonant line absorption in the Lyman series" and "a piecewise parameterization of the distribution in redshift and column density of intergalactic absorbers" (arXiv:1105.2039) [src: abstract].
- **Parameters:** luminosity functions and spectra of galaxies and active galactic nuclei, the escape fraction and the intergalactic opacity (Faucher-Giguère 2020, arXiv:1903.08657) [src: abstract].
- **Predictions:** in the model of Faucher-Giguère 2020, active nuclei "dominate the HI ionizing background at z" ≲ 3 "and star-forming galaxies dominate it at higher redshifts"; combined with the steeply declining AGN luminosity function beyond z ~ 2, the slow evolution of the H I ionisation rate "requires an escape fraction from star-forming galaxies that increases with redshift" (arXiv:1903.08657) [src: abstract].
- **Consistency:** Haardt & Madau state that their spectra "are sensitive to a number of poorly determined input parameters and suffer from various degeneracies" (arXiv:1105.2039) [src: abstract]. Puchwein et al. 2019 state that previous synthesis models, "when used in simulations, yield reionization and thermal histories that are inconsistent with the assumed ionizing emissivities", and give "equivalent-equilibrium" rates for codes that assume ionisation equilibrium (arXiv:1801.04931) [src: abstract]. Reply: none found.
- **Observational status:** the Haardt & Madau "minimal cosmic reionization model" gives a Thomson optical depth of 0.084, "in agreement with WMAP results" (arXiv:1105.2039) [src: abstract]; the Faucher-Giguère rates are "calibrated to match the Planck 2018 reionization optical depth" (arXiv:1903.08657) [src: abstract]. No confidence level is given in either abstract.
- **Status date:** 2026-12-23

### Helium II reionisation by quasars
<!-- key: helium-ii-reionisation-by-quasars -->
- **Defining equations:** He III bubbles around quasars plus near-uniform heating by hard photons of long mean free path; heating formulas in `formalism.md` (arXiv:0807.2799; arXiv:1511.05992).
- **Parameters:** quasar luminosity function, spectral index, lifetime, and the abundance of He II Lyman-limit systems (McQuinn et al. 2009, arXiv:0807.2799) [src: Sect. 3.1; abstract, "properties of QSOs and of HeII Lyman-limit systems"].
- **Predictions:** in simulations of 190 and 430 comoving Mpc, regions heated "by as much as 25,000 K above the temperature that is expected otherwise", a volume-averaged rise of about 12,000 K, and γ−1 ≈ 0.3 during the process with a wide dispersion; the observed quasars "cannot produce an inverted relation" (arXiv:0807.2799) [src: abstract].
- **Consistency:** Cain et al. 2026 find that observations supporting an end of helium reionisation no earlier than z ≈ 3 disfavour scenarios in which most of the "Little Blue Dots" at $3\lesssim z\lesssim7$ are highly super-Eddington; they add that the conclusion is "sensitive to the shape of the EUV spectra" of such black holes (arXiv:2608.28745) [src: abstract]. Reply: none found.
- **Observational status:** temperature measurements at $z=1.6$–4.8 are "consistent with scenarios in which the He II was reionized at" $z=3$–4 "by quasars", and "significantly longer duration or higher redshift" scenarios "are ruled out by the measurements"; no confidence level in the abstract (Upton Sanderbeck, D'Aloisio & McQuinn 2016, arXiv:1511.05992) [src: abstract].
- **Status date:** 2026-12-23

## Lyα forest
<!-- key: lyalpha-forest -->

### Fluctuating Gunn–Peterson approximation
<!-- key: fluctuating-gunn-peterson-approximation -->
- **Defining equations:** $\tau\propto\rho_{b}^{2}T^{-0.7}$ with a power-law temperature–density relation (Croft et al. 1998, arXiv:astro-ph/9708018) [src: Sect. 2.1, Eq. 2, first proportionality]; full forms in `formalism.md`.
- **Parameters:** $T_0$, $\gamma$, $\Gamma_{\rm HI}$, and a smoothing scale for pressure support, which Kulkarni et al. 2015 want treated as an independent parameter (arXiv:1504.00366) [src: abstract].
- **Predictions:** a local mapping from density to transmitted flux.
- **Consistency:** Kooistra et al. 2022 find in four hydrodynamical simulations that it is "an excellent description of the IGM in lower-density regions" and breaks down at higher densities through feedback, with "significant deviations" from hydrodynamical effects even without added feedback (arXiv:2201.10169) [src: abstract]; Sinigaglia et al. 2023 find that parameters differ between cosmic-web environments and make the mapping depend on them (arXiv:2305.10428) [src: abstract]. Reply: none found.
- **Observational status:** an approximation, not a testable model; its use for inference is a question of accuracy (see `approximations.md`).
- **Status date:** 2026-12-23

### One-loop effective field theory of the forest
<!-- key: one-loop-effective-field-theory-of-the-forest -->
- **Defining equations:** line-of-sight dependent bias expansion with counterterms and stochastic terms (Ivanov 2023, arXiv:2309.10133) [src: Sect. 3.2, Eq. 3.15].
- **Parameters:** 13 deterministic bias coefficients, "9 new selection bias coefficients in addition to the 4 selection free ones" (arXiv:2309.10133) [src: Sect. 3.2, text after Eq. 3.16], plus counterterms and stochastic amplitudes.
- **Predictions:** fits the Sherwood hydrodynamical simulation "with sub percent accuracy up to k = 3 hMpc" to the power −1 "at z = 2.8 for both 3D and 1D correlations" (arXiv:2309.10133) [src: abstract]; the forest–halo cross-spectrum is fitted at "percent level accuracy at" k_max = 1 h Mpc⁻¹ on the same simulations (Chudaykin & Ivanov 2025, arXiv:2501.04770) [src: abstract].
- **Consistency:** the coefficients are not predicted; relaxing the assumption that the non-linear ones are cosmology-independent functions of the linear bias degrades the $\sigma_8$ limit "by a factor of 3" (Ivanov, Toomey & Karaçaylı 2025, arXiv:2405.13208) [src: abstract]. Reply: none found.
- **Observational status:** applied to the SDSS one-dimensional power with informative priors in a one-parameter analysis: $\sigma_8=0.841\pm0.017$, "consistent with the standard cosmology" (arXiv:2405.13208) [src: abstract].
- **Status date:** 2026-12-23

## Cosmic-dawn 21 cm signal
<!-- key: cosmic-dawn-21-cm-signal -->

### Standard astrophysical signal with stellar Lyα and X-ray heating
<!-- key: standard-astrophysical-signal-with-stellar -->
- **Defining equations:** two-phase evolution and spin-temperature balance of `formalism.md` (Pritchard & Loeb 2012, arXiv:1109.6012) [src: Sect. 3.2, Eqs. 15–17].
- **Parameters:** ionising efficiency, Lyα and X-ray emissivities per baryon in stars, minimum halo mass (arXiv:1109.6012) [src: Sects. 3.3–3.6].
- **Predictions:** an absorption trough whose depth is limited by adiabatic cooling and by Lyα and CMB heating: with the last two included, and the astrophysical parameters varied "over broad ranges", the lowest floor is −165 mK at z ≈ 15–19 (Reis, Fialkov & Barkana 2021, arXiv:2101.01777) [src: abstract]. Hard X-ray spectra delay the heating and add a minimum to the redshift evolution of the large-scale fluctuations (Fialkov, Barkana & Visbal 2014, arXiv:1402.0940) [src: abstract].
- **Consistency:** the Lyα heating term is disputed: Meiksin 2026 finds, for a point source at high redshift, the commonly used diffusion approximation several times too efficient (arXiv:2607.03400) [src: abstract]. Reply: none found.
- **Observational status:** HERA Phase I upper limits, with several modelling methods, require the gas to have been "heated above the adiabatic cooling limit at least as early as z = 10.4", "ruling out a broad set of so-called" cold-reionisation scenarios (HERA Collaboration 2023, arXiv:2210.04912) [src: abstract]; the power-spectrum limits are at 95 % confidence.
- **Status date:** 2026-12-23

### Excess radio background
<!-- key: excess-radio-background -->
- **Defining equations:** a radio background above the CMB replaces $T_\gamma$ in the brightness and spin-temperature equations; Fialkov & Barkana 2019 take a uniform synchrotron-like spectrum "existing throughout cosmic history" (arXiv:1902.02438) [src: abstract]. The earlier proposal is by Feng & Holder 2018 (arXiv:1802.07432) [src: abstract].
- **Parameters:** amplitude of the background, on top of the standard astrophysical ones (arXiv:1902.02438) [src: abstract].
- **Predictions:** "a much stronger absorption feature" in the global signal (arXiv:1802.07432) [src: abstract], and an enhanced power spectrum (arXiv:1902.02438) [src: abstract].
- **Consistency:** Venumadhav et al. 2018 find that the CMB heating mediated by Lyα photons is "more dramatic" in scenarios with an enhanced radio background, where it can reduce the depth of the absorption "by almost a factor of two relative to the case with no sources of heating" (arXiv:1804.02406) [src: abstract]. Reply: none found.
- **Observational status:** if the EDGES feature is real, the background excess must be at least 1.9 times the CMB at 78 MHz in their models (arXiv:1902.02438) [src: abstract]; the SARAS 3 spectrum rejects the best-fitting EDGES profile "with 95.3% confidence" (Singh et al. 2022, arXiv:2112.06778) [src: abstract]. The motivation is therefore contested, not the model's consistency `[der]`.
- **Status date:** 2026-12-23

### Population III stars in molecular-cooling halos
<!-- key: population-iii-stars-in-molecular-cooling-halos -->
- **Defining equations:** two populations, Population III in halos below the atomic-cooling mass $M_{\rm atom}$ and Population II above it; ${\rm SFRD}^{\rm(III)}=\int dM_{h}\dfrac{dn}{dM_{h}}\dot{M}_{*}^{\rm(III)}f_{\rm duty}^{\rm(III)}.$ (Muñoz et al. 2022, arXiv:2110.13919) [src: Sect. 2.2, Eq. 7], $dn/dM_h$ being the halo mass function, $\dot{M}_{*}^{\rm(III)}$ the star-formation rate of a halo and $f_{\rm duty}^{\rm(III)}$ its duty cycle; the lower cutoff is the larger of a photoionisation-feedback mass and the molecular-cooling mass [src: Sect. 2.2, text around Eqs. 9–10], given in `formalism.md`, "Minimum halo mass for Population III stars".
- **Parameters:** stellar fraction and its slope with halo mass; $A_{\rm LW},\beta_{\rm LW},A_{v_{\rm cb}},\beta_{v_{\rm cb}}$; escape fraction and X-ray luminosity of these galaxies; "the PopIII parameters are entirely unknown" (arXiv:2110.13919) [src: Sects. 2.2, 2.3 and 6]. Photon output: 12,900 LW and 17,900 Lyman-series photons per baryon, against 6200 and 9690 for Population II, assumed values that depend on the initial mass function (Cruz et al. 2024, arXiv:2407.18294) [src: Sect. III B 1]. Models with halo histories add the delay between the first supernovae and Population II, 10 to 100 Myr in Magg et al. 2022 (arXiv:2110.15948) [src: abstract].
- **Predictions:** in the fiducial model of Muñoz et al., Population III stars move the minimum of the global signal from z ≈ 12.5 to z ≈ 15 and lower the power, because their hosts are less biased (arXiv:2110.13919) [src: Sects. 3.3.1 and 3.3.2]. X-rays from their remnants preferentially heat the gas at early times and give the trough broad, asymmetric wings, which should arise even if only a few such stars form in each halo before the transition, "provided that the PopIII IMF is sufficiently top-heavy and at least some PopIII stars form in binaries" (Mirocha et al. 2018, arXiv:1710.02530) [src: abstract]. The streaming velocity imprints acoustic oscillations at $k=0.05$–0.5 Mpc⁻¹, largest during X-ray heating (arXiv:2110.13919) [src: Sect. 5.1, "Power Spectrum"].
- **Consistency:** the simulations of Kulkarni et al. 2021 deviate from the redshift-independent product of the two feedback factors, towards less suppression, for $J_{21}\geq10$, a regime reached only at z ≲ 6 in the 21cmFAST runs (arXiv:2110.13919) [src: Sect. 2.2, text after Eq. 11]; Feathers et al. 2026 find that models without halo merger histories cannot properly account for the transition to Population II (arXiv:2605.29876) [src: abstract]. Reply: none found in this search (2026-12-23).
- **Observational status:** no verdict on this model from a dataset was found in this search (2026-12-23); the efficiency of the LW feedback "remains poorly constrained due to the lack of direct observations of Pop III stars" (Du et al. 2026, arXiv:2603.29947) [src: abstract].
- **Status date:** 2026-12-23

### Zeus21 effective model
<!-- key: zeus21-effective-model -->
- **Defining equations:** the star-formation-rate density follows an exponential of the renormalised smoothed overdensity: ${\rm SFRD}(z|\delta_{R})\approx\overline{{\rm SFRD}}(z)e^{\gamma_{R}\tilde{\delta}_{R}}$ (Muñoz 2023, arXiv:2302.08506) [src: Sect. 3.1, Eq. 19], "for" $\delta_{R}\ll\delta_{\rm crit}$.
- **Parameters:** astrophysical parameters of the first galaxies, with cosmology from CLASS (arXiv:2302.08506) [src: abstract].
- **Predictions:** global signal and power spectrum in about 1 s; both agree with 21cmFAST to about 10 % after accounting for "a (previously missed) underestimation of adiabatic fluctuations in 21CMFAST" (arXiv:2302.08506) [src: abstract].
- **Consistency:** none found.
- **Observational status:** a calculation tool; no data verdict in the paper's abstract.
- **Status date:** 2026-12-23

## Hydrogen reionisation
<!-- key: hydrogen-reionisation -->

### Photon-counting equation
<!-- key: photon-counting-equation -->
- **Defining equations:** ${dQ_{\rm HII}\over dt}={\dot{n}_{\rm ion}\over\bar{n}_{\rm H}}-{Q_{\rm HII}\over\bar{t}_{\rm rec}}$ (Madau, Haardt & Rees 1999, arXiv:astro-ph/9809058) [src: Sect. 3.1, Eq. 20].
- **Parameters:** ionising emissivity (escape fraction, photon production efficiency, star-formation rate) and clumping factor (Gnedin & Madau 2022, arXiv:2208.02260) [src: Sect. 5.1, Eqs. 34–36].
- **Predictions:** the mean ionisation history only.
- **Consistency:** in the simulation of So et al. 2014 it "overestimates the redshift of reionization completion" by Δz ≈ 1 (arXiv:1311.2152) [src: abstract]; Chen et al. 2020 find deviations above 20 % for the widely used versions and below 7 % for their mass-weighted models, against their own simulations (arXiv:2004.07854) [src: abstract]. Gnedin & Madau, citing Gnedin 2000 and 2016, judge that the equation provides "an acceptable description of the results of radiative transfer simulations" (arXiv:2208.02260) [src: Sect. 5.1].
- **Observational status:** Muñoz et al. 2024 find that galaxies with $M_{\rm UV}<-15$, with JWST-inferred efficiencies and the escape fractions predicted by low-redshift studies, taken at face value, end reionisation too early, "in tension with" the CMB and the Lyα forest; they list systematics in theory or observations as possible ways out (arXiv:2404.07250) [src: abstract]. Reply: more photons may be needed because of strong sinks, C ≈ 12 (Davies et al. 2024, arXiv:2406.18186) [src: abstract].
- **Status date:** 2026-12-23

### Density-threshold (outside-in) model
<!-- key: density-threshold-outside-in-model -->
- **Defining equations:** gas below an overdensity $\Delta_i$ is ionised, denser gas is self-shielded; density distribution and clumping factor in `formalism.md` (Miralda-Escudé, Haehnelt & Rees 2000, arXiv:astro-ph/9812306) [src: Sect. 2.1, Eq. 6; Sect. 2.2].
- **Parameters:** the four parameters of the density distribution, fitted to a simulation at $z=2$, 3 and 4 and extrapolated above (arXiv:astro-ph/9812306) [src: Sect. 2.1, text after Eq. 6; Table 1].
- **Predictions:** reionisation "starting in voids and gradually penetrating into overdense regions" (arXiv:astro-ph/9812306) [src: abstract].
- **Consistency:** the density fit is "inadequate at describing the results of more modern simulations for" $\log\Delta>1$ (arXiv:2208.02260, citing Pawlik et al. 2009 and Bolton & Becker 2009) [src: Sect. 5.2, text after Eq. 42]; the approach assumes a uniform background and ignores large-scale density fluctuations [src: Sect. 5.3, first paragraph]. Reply: none found.
- **Observational status:** Gnedin & Madau write that such models "have found wide applicability in studies of the post-reionization IGM" seen in the spectra of high-redshift quasars (arXiv:2208.02260) [src: Sect. 5.2, text after Eq. 42]; no verdict quoted.
- **Status date:** 2026-12-23

### Excursion-set bubbles and 21cmFAST
<!-- key: excursion-set-bubbles-and-21cmfast -->
- **Defining equations:** $f_{\rm coll}\geq f_{x}\equiv\zeta^{-1}$ on the largest possible scale (Furlanetto, Zaldarriaga & Hernquist 2004, arXiv:astro-ph/0403697) [src: Sect. 2, Eq. 2]; grid version with a maximum radius (Mesinger, Furlanetto & Cen 2011, arXiv:1003.3878) [src: Sect. 2.2].
- **Parameters:** $\zeta$, the minimum source mass and $R_{\rm max}$; later versions add inhomogeneous recombinations (Sobacchi & Mesinger 2014, arXiv:1402.2298) [src: abstract].
- **Predictions:** ionisation maps and the 21 cm power, which agree with a hydrodynamical simulation "to within 10s of percent" (arXiv:1003.3878) [src: abstract].
- **Consistency:** photon number is not conserved: about 15 % at an ionised fraction of 0.1 and 5 % at 0.5 for one Planck 2013 cosmology with optical depth 0.066 (Paranjape, Choudhury & Padmanabhan 2016, arXiv:1512.01345) [src: abstract]; the H I bias can be non-converged by as much as about 20–25 % in conservative implementations with grid cells of 5–10 $h^{-1}$cMpc (Choudhury & Paranjape 2018, arXiv:1807.00836) [src: abstract]. Reply: Park, Greig & Mesinger 2022 correct approximately for photon conservation in 21cmFAST and find "very modest biases in the inferred galaxy properties" for their fiducial model when the effect is ignored, except about 2.4σ in the power-law scaling of the escape fraction with halo mass (arXiv:2112.05184) [src: abstract].
- **Observational status:** the modelling behind many 21 cm limits; no confidence level attaches to the scheme itself.
- **Status date:** 2026-12-23

### Photon-conserving semi-numerical model (SCRIPT)
<!-- key: photon-conserving-semi-numerical-model-script -->
- **Defining equations:** photons assigned cell by cell around each source, excess photons redistributed in a second round (Choudhury & Paranjape 2018, arXiv:1807.00836) [src: Sect. 4.1].
- **Parameters:** the ionising efficiency $\zeta$, and the minimum halo mass through the collapsed fraction (arXiv:1807.00836) [src: Sect. 4.1, first paragraph; Sect. 2]; an extended version with inhomogeneous recombination, radiative feedback and the thermal evolution has "five free parameters" (Maity & Choudhury 2022, arXiv:2204.05268) [src: abstract].
- **Predictions:** "a resolution-independent value of" the H I bias (arXiv:1807.00836) [src: abstract].
- **Consistency:** the maps depend on the order in which over-ionised cells are treated, on "length scales not much larger than the grid scale" (arXiv:1807.00836) [src: Sect. 4.1]; in the version with sub-grid sinks the volume-averaged ionised fraction and the mean free path depend on the cell size while the universe is partly ionised (Choudhury & Chakraborty 2025, arXiv:2504.03384) [src: Appendix C]. Reply: none found.
- **Observational status:** the default extended models "prefer a late end of reionization" at $z$ ≲ 6 (arXiv:2204.05268) [src: abstract]; the fiducial ensemble gives shorter Lyα opacity correlations than the extended XQR-30 sample at $z=6$, but 17.5 % of the single realisations reproduce the signal (Sarkar & Choudhury 2026, arXiv:2606.08368) [src: abstract].
- **Status date:** 2026-12-23

### Abundance matching of reionisation redshift (AMBER)
<!-- key: abundance-matching-of-reionisation-redshift -->
- **Defining equations:** gas exposed to higher radiation intensity is ionised earlier, with redshifts assigned to match a given mass-weighted ionised fraction (Trac et al. 2022, arXiv:2109.10375) [src: abstract].
- **Parameters:** midpoint, duration and asymmetry of the history, minimum halo mass, photon mean free path (arXiv:2109.10375) [src: abstract].
- **Predictions:** the reionisation-redshift field; the authors find that it "more accurately reproduces the results from radiation-hydrodynamic simulations" than "two other semi-numerical methods", the simulations being their own (arXiv:2109.10375) [src: abstract; Sect. 2 (PDF v2)].
- **Consistency:** the history is an input, so it cannot be predicted from sources `[der]`; none found in the literature.
- **Observational status:** no data verdict in the abstract.
- **Status date:** 2026-12-23

### Late reionisation with neutral islands
<!-- key: late-reionisation-with-neutral-islands -->
- **Defining equations:** radiative transfer of galaxy sources on hydrodynamical simulations, ending at $z=5.3$ with half of the volume ionised at $z=7$ (Kulkarni et al. 2019, arXiv:1809.06374) [src: abstract].
- **Parameters:** the ionising emissivity as a function of redshift, which has to peak at z ~ 6.8 and then decline (arXiv:1809.06374) [src: abstract].
- **Predictions:** large scatter of the photoionisation rate down to $z\lesssim5.5$ and long troughs from residual neutral islands (arXiv:1809.06374) [src: abstract].
- **Consistency:** the decline of the emissivity needs an origin: D'Aloisio et al. 2026 use a semi-analytic model and say that their results support a picture in which it was "driven mostly by" the evolution of the escape fraction (arXiv:2611.38158) [src: abstract]. Reply: none found.
- **Observational status:** with 67 quasar sightlines, Bosman et al. 2022 find homogeneous-background models "ruled out by excess Ly-α transmission scatter at" $z\geq5.4$ (> 3.5σ), mild tension at $z=5.3$ (about 2.5σ) and agreement up to $z\leq5.2$ (< 1σ), "further evidence for a late end to reionisation" (arXiv:2108.03699) [src: abstract].
- **Status date:** 2026-12-23
