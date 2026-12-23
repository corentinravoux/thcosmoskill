# Approximations in cosmic dawn and IGM theory

Scope: the approximations behind temperature–density relations, forest models, spin-temperature calculations, 21 cm power spectra and reionisation models, with the regime in which a paper tests each, how each fails, convention traps, and a referee checklist.

Snapshot: 2026-12-23

## Power-law temperature–density relation
<!-- key: power-law-temperature-density-relation -->

- **Assumes:** unshocked gas, photoheated long after reionisation; Hui & Gnedin derive it for overdensity ≲ 5 and uniform reionisation (arXiv:astro-ph/9612232) [src: abstract].
- **Validated:** McQuinn & Upton Sanderbeck 2016 state that it should roughly apply Δz ~ 1–2 after a reionisation event (arXiv:1505.07875) [src: abstract]; in the CROC simulations the tight relation appears once the volume-weighted neutral fraction is in the range $10^{-4}$–$10^{-3}$ (arXiv:2310.15226) [src: abstract].
- **Fails:** during reionisation: recently reionised regions "should exhibit a mildly inverted" relation (arXiv:1807.09282) [src: Sect. 5 (PDF v2)], and He II reionisation produces a wide dispersion (arXiv:0807.2799) [src: abstract]. In radiation-hydrodynamic simulations with 2 $h^{-1}$ kpc resolution, the expansion of filaments and minihalos after H I reionisation drives, after Δz = 1, a 1–1.5 dex scatter (3σ) in the temperature at mean density, somewhat less if X-rays have significantly pre-heated the gas, and the complex thermal structure can persist to at least $z=4$ in much of the IGM (Cain et al. 2024, arXiv:2405.02397) [src: Sects. 3 and 4]; given enough time the relation does relax to a power law with the expected slope, as in their run reionised at $z=9$ [src: Sect. 3].
- **Cite:** Hui & Gnedin 1997; McQuinn & Upton Sanderbeck 2016 (arXiv:1505.07875).

## Optically thin photoheating
<!-- key: optically-thin-photoheating -->

- **Assumes:** each photoionisation deposits the mean excess energy of the unfiltered spectrum.
- **Validated:** Gnedin & Madau 2022 state that in photoionisation equilibrium the heating rate depends on the spectral shape and not on the amplitude of the background (arXiv:2208.02260) [src: Sect. 2.2, text after Eq. 10].
- **Fails:** during a reionisation event; temperatures are "too low by a factor of two after He II reionization" (arXiv:astro-ph/9903102) [src: abstract], and the hydrogen post-front temperature follows the front speed more than the spectrum over most of the parameter space (arXiv:1807.09282) [src: abstract].
- **Cite:** Abel & Haehnelt 1999 (arXiv:astro-ph/9903102); D'Aloisio et al. 2019 (arXiv:1807.09282).

## Jeans-scale smoothing
<!-- key: jeans-scale-smoothing -->

- **Assumes:** baryon pressure smooths the gas at the instantaneous Jeans scale; exact only if $T\propto1/a$ at all times and baryons are gravitationally subdominant (arXiv:astro-ph/9706219) [src: Sect. 3, text before Eq. 3].
- **Validated:** the Gaussian filter with the filtering scale fits linear baryon fluctuations until oscillations set in, in the paper's SCDM case at $z=3$ (arXiv:astro-ph/9706219) [src: Sect. 3, text after Eq. 9].
- **Fails:** the filtering scale differs from the instantaneous Jeans scale, because it remembers the thermal history [src: arXiv:astro-ph/9706219, Sect. 3, text after Eq. 9]; the gas power spectrum of simulations at $z<6$ shows no filtering cutoff, "because dense gas in collapsed halos dominates the small-scale power" (arXiv:1504.00366) [src: abstract].
- **Cite:** Gnedin & Hui 1998 (arXiv:astro-ph/9706219); Kulkarni et al. 2015 (arXiv:1504.00366).

## Approximate damping-wing profile
<!-- key: approximate-damping-wing-profile -->

- **Assumes:** Miralda-Escudé's Eq. 2, an inverse-wavelength fall-off, for a uniform neutral medium (arXiv:astro-ph/9708253) [src: Sect. 2, Eq. 2].
- **Validated:** near the resonance; in the example of a source at $z=9$ the exact integral differs from it by "about 20%" at $\Delta\lambda/\lambda=0.02$ and "a factor of 2" at 0.06 (arXiv:astro-ph/9708253) [src: Sect. 2, text after Eq. 2].
- **Fails:** in a patchy medium: against simulations the analytic wing agrees well redward of Lyα, but not blueward, where residual neutral hydrogen saturates the absorption (Keating et al. 2023, arXiv:2308.05800) [src: abstract].
- **Cite:** Miralda-Escudé 1998, Appendix Eqs. 4–5 (PDF v1), for the exact form; Kist et al. 2025 for summary statistics of the local neutral gas, which reduce the scatter of the transmission to ≲ 1 % when combined with the quasar lifetime (arXiv:2504.14746) [src: abstract].

## Fluctuating Gunn–Peterson approximation
<!-- key: fluctuating-gunn-peterson-approximation -->

- **Assumes:** photoionisation equilibrium and a power-law temperature–density relation (arXiv:astro-ph/9708018) [src: Sect. 2.1, text around Eqs. 1–2]; the velocity gradient of the Hubble flow, "ignoring peculiar velocities" (arXiv:1512.00086) [src: Sect. 2.1, footnote 1 (PDF v3)].
- **Validated:** "an excellent description of the IGM in lower-density regions" in four hydrodynamical simulations at Cosmic Noon (arXiv:2201.10169) [src: abstract].
- **Fails:** at higher density, by feedback and by hydrodynamical effects of non-linear growth (same place); platypus, which integrates velocities and thermal broadening, reduces the mean-squared error of the flux field 3.3 times at $z=3$ and about 5 times at $z=2$ relative to it, against Nyx simulations (arXiv:2612.16179) [src: abstract].
- **Cite:** Croft et al. 1998 (arXiv:astro-ph/9708018); Kooistra et al. 2022 (arXiv:2201.10169).

## Local-transformation biases of the forest
<!-- key: local-transformation-biases-of-the-forest -->

- **Assumes:** flux as a local function of density, no thermal broadening for the velocity bias (arXiv:1201.0594) [src: Sect. 2.4]; (arXiv:1509.07875) [src: Sect. 2.2, text after Eq. 2.15 (PDF v2)].
- **Validated:** formulas "work surprisingly well in the limit of no thermal broadening and linear redshift-space distortions" (arXiv:1509.07875) [src: abstract].
- **Fails:** thermal broadening "significantly affects" the velocity-gradient bias (arXiv:1509.07875) [src: abstract].
- **Cite:** Seljak 2012 (arXiv:1201.0594); Cieplak & Slosar 2016 (arXiv:1509.07875).

## Uniform ultraviolet background
<!-- key: uniform-ultraviolet-background -->

- **Assumes:** $\Gamma_{\rm HI}$ constant in space.
- **Validated:** consistent with the Lyα transmission distributions up to $z\leq5.2$ within 1σ (arXiv:2108.03699) [src: abstract].
- **Fails:** ruled out at $z\geq5.4$ above 3.5σ (same place); intensity fluctuations make the density bias and the redshift-space parameter of the forest depend on scale (arXiv:1404.7425) [src: abstract].
- **Cite:** Gontcho A Gontcho, Miralda-Escudé & Busca 2014 (arXiv:1404.7425); Pontzen 2014 (arXiv:1402.0506); Meiksin & McQuinn 2019 (arXiv:1809.08645) for time dependence.

## Optically thin 21 cm line
<!-- key: optically-thin-21-cm-line -->

- **Assumes:** a 21 cm optical depth far below unity, so that the brightness is proportional to the neutral column.
- **Validated:** from their simulation, Mao et al. conclude that the approximation can be used "safely" for the IGM during reionisation; at most a fraction of about $10^{-4}$ of the cells approaches unit optical depth when the spin temperature is 0.1 times the CMB temperature (arXiv:1104.2094) [src: Sect. 5.1.6].
- **Fails:** where the velocity gradient nearly cancels the Hubble flow in overdense regions, and more easily at low spin temperature [src: arXiv:1104.2094, Sect. 5.1.6]; capping the gradient by hand "can misestimate the power spectrum on all scales" [src: arXiv:1104.2094, abstract]. The thin form is "only accurate in the limit of high spin temperature" [src: arXiv:1104.2094, abstract].
- **Cite:** Mao et al. 2012 (arXiv:1104.2094).

## Saturated spin temperature
<!-- key: saturated-spin-temperature -->

- **Assumes:** a spin temperature far above the CMB temperature, so that the brightness depends only on density, neutral fraction and velocity.
- **Validated:** as a late stage: temperature fluctuations "become unimportant" when the spin and gas temperatures are both far above the CMB temperature (arXiv:1109.6012) [src: Sect. 3.1, bullet on $z_r\lesssim z\lesssim z_T$].
- **Fails:** if heating is late: hard X-ray spectra make it "ineffective" and delayed (Fialkov, Barkana & Visbal 2014, arXiv:1402.0940) [src: abstract].
- **Cite:** Pritchard & Loeb 2012 (arXiv:1109.6012); Fialkov, Barkana & Visbal 2014 (arXiv:1402.0940).

## Diffusion approximation for Lyα scattering
<!-- key: diffusion-approximation-for-lyalpha-scattering -->

- **Assumes:** a spectral feature wide compared with the frequency change in a typical scattering; Chen & Miralda-Escudé call this the Fokker–Planck approximation (arXiv:astro-ph/0303395) [src: Sect. 2, text before Eq. 12]. Meiksin separates the diffusion approximation from the Fokker–Planck one, which conserves both photon number and energy (arXiv:2607.03400) [src: Sect. 2 (PDF v1)].
- **Validated:** the approximate spectrum agrees with more detailed numerical calculations for $T_K<1000$ K, as Reis et al. report from Furlanetto & Pritchard 2006 (arXiv:2101.01777) [src: Sect. 3.2.1, text after Eq. 16]; the suppression factor $S_\alpha\approx\exp(-1.79\alpha)$, α a combination of line parameters and temperature, is accurate at the 5 % level for $T_K\gtrsim1$ K and large Gunn–Peterson depth (arXiv:1109.6012) [src: Sect. 2.3, text after Eq. 14, citing its Ref. 30].
- **Fails:** the diffusion approximation, for the recoil heating by point continuum sources at $z=10$ in 10 K gas, "a factor 3.8 too large" (arXiv:2607.03400) [src: Sect. 3 (PDF v1)].
- `[der]` An accurate coupling factor therefore does not guarantee an accurate heating rate.
- **Cite:** Chen & Miralda-Escudé 2004 (arXiv:astro-ph/0303395); Hirata 2006 (arXiv:astro-ph/0507102); Meiksin 2026 (arXiv:2607.03400).

## Straight-line Lyα photons
<!-- key: straight-line-lyalpha-photons -->

- **Assumes:** photons free-stream until they redshift into a line centre.
- **Validated:** "analytic prescription" found "to match later simulations fairly well", which did not include full Lyα transfer either (arXiv:1109.6012) [src: Sect. 4.3, text after Eq. 47].
- **Fails:** scattering in the damping wing: the power spectrum at cosmic dawn is amplified by about 2–5 (Reis, Fialkov & Barkana 2021, arXiv:2101.01777) [src: abstract].
- **Cite:** Reis, Fialkov & Barkana 2021; Flitter et al. 2026 (arXiv:2601.14360).

## Linear μ-decomposition of the 21 cm power
<!-- key: linear-mu-decomposition-of-the-21-cm-power -->

- **Assumes:** linear density, velocity and radiation fluctuations (arXiv:astro-ph/0409572) [src: Sect. 4, text before Eq. 6].
- **Fails:** when ionisation fluctuations are strong: about 30 % error at k ~ 0.1–1 h/Mpc at the half-ionised epoch (arXiv:1104.2094) [src: abstract].
- **Cite:** Barkana & Loeb 2005 (arXiv:astro-ph/0409572); Mao et al. 2012 (arXiv:1104.2094).

## Light-cone effect and redshift-space distortions applied in sequence
<!-- key: light-cone-effect-and-redshift-space -->

- **Assumes:** the two effects are independent: peculiar velocities are applied to coeval cubes, and the light cone is assembled from their slices afterwards (Feron & Chapman 2025, arXiv:2509.13920) [src: Sect. 2.2, first paragraph].
- **Validated:** no regime of validity was found in this search (2026-12-23); for a 1000-hour SKAO-low observation the largest differences during reionisation lie where the noise sensitivity is greater than the signal, but at cosmic dawn the major ones lie outside that region (arXiv:2509.13920) [src: abstract].
- **Fails:** applying both together, with partial contributions of coeval cells, changes the shape of the power spectrum over all Fourier scales and boosts it at small scales, k > 1.5 (units printed as Mpc); the change remains recoverable after semi-blind foreground removal (arXiv:2509.13920) [src: abstract].
- **Cite:** Feron & Chapman 2025 (arXiv:2509.13920), who first presented the coupled method in Chapman & Santos 2019 [src: Sect. 1].

## Perturbative 21 cm bias expansion
<!-- key: perturbative-21-cm-bias-expansion -->

- **Assumes:** wavelengths longer than the bubble scale; coefficients fitted, not predicted.
- **Validated:** a few percent for $k\lesssim0.8\,h$/Mpc and neutral fraction ≳ 0.4 against THESAN (arXiv:2205.06270) [src: abstract].
- **Fails:** late in reionisation, "for which the ionized bubbles are largest": at a neutral fraction of 0.18 the error is below 10 % only at $k\lesssim0.1\,h$ Mpc⁻¹ for the ionisation field (arXiv:1806.08372) [src: Sect. 5.1, text on Fig. 4].
- **Cite:** McQuinn & D'Aloisio 2018 (arXiv:1806.08372); Qin et al. 2022 (arXiv:2205.06270).

## Real-space 21 cm forest
<!-- key: real-space-21-cm-forest -->

- **Assumes:** the Hubble flow alone; peculiar velocities neglected. Shao et al. 2023 "expect that its effect on the overall amplitude of the signal and the 1D power spectrum is small" (arXiv:2307.04130) [src: Methods, "The 21-cm forest signal", last paragraph]; Shao et al. 2025 consider the impact on the overall amplitude "relatively weak" (arXiv:2411.17094) [src: Sect. II A, text after Eq. 6 (PDF v2)].
- **Validated:** on large scales: in the fiducial model of Šoltinský et al. 2025, at $z=6$ with an X-ray efficiency of 0.01 and a mean neutral fraction of 0.25, the power is not affected at $k\lesssim20$ MHz⁻¹ (arXiv:2412.06879) [src: Sect. 3.2, paragraph on physical mechanisms].
- **Fails:** at smaller scales in the same model, where peculiar velocities raise the power "as they force the absorption features to cluster more"; neglecting them "might lead to misinterpretation of the observations, especially the dark matter constraints" of Shao et al. 2023 (arXiv:2412.06879) [src: Appendix B]. The significantly affected power is, for the set-ups studied there, "either below the noise limit or even not accessible due to the limited spectral resolution" [src: Sect. 3.2, paragraph on physical mechanisms], although their Appendix B says that neglecting the peculiar velocity "would affect the analyses of observations like we describe in this work too". For line counts, the maximum optical depth is up to a factor of ∼ 10 smaller without them (arXiv:2105.02250) [src: Sect. 5].
- **Cite:** Šoltinský et al. 2021 (arXiv:2105.02250); Šoltinský et al. 2025 (arXiv:2412.06879).

## Static isothermal minihalos above a Jeans mass
<!-- key: static-isothermal-minihalos-above-a-jeans-mass -->

- **Assumes:** gas at the virial temperature in hydrostatic equilibrium, no gas outside the virial radius, and a sharp minimum mass set by the temperature of the IGM (arXiv:1403.1605) [src: Sects. II A–II D (PDF v2)].
- **Validated:** Furlanetto 2006 states that other gas profiles "will modify the absorption statistics, though not dramatically", and that the Sheth–Tormen mass function changes his results by ≲ 25 % (arXiv:astro-ph/0604223) [src: Sect. 6, second paragraph].
- **Fails:** under heating, whose quantitative effects on minihalos "remain controversial": Furlanetto cites Oh & Haiman 2003 for an "entropy floor" that suppresses accretion, and notes that heating injected after the gas has reached relatively high densities "may actually have only a modest effect" (arXiv:astro-ph/0604223) [src: Sect. 6, text after Eq. 13]. The dynamical model of Meiksin 2011 forms no dense central peak when the gas is heated gradually (arXiv:1102.1362) [src: Sect. 6 (PDF v2)].
- **Numerical trap:** papers define the Jeans and filtering masses with the full or half the Jeans length as radius, a factor of 8 in mass; Naruse et al. 2026 take the smaller one (arXiv:2611.36870) [src: Sect. 1, footnote 1]. Using the uniform-gas optical depth for pixels finer than a halo makes the maximum optical depth "several times larger", in their fiducial model at z ≈ 10 with a resolution of about 1 kHz [src: arXiv:2611.36870, Appendix B].
- **Cite:** Furlanetto & Loeb 2002 (arXiv:astro-ph/0206308); Meiksin 2011 (arXiv:1102.1362).

## Constant clumping factor in the filling-factor equation
<!-- key: constant-clumping-factor-in-the-filling-factor -->

- **Assumes:** one volume-averaged number for all sinks, and regions large compared with the clumps (arXiv:astro-ph/9809058) [src: Sect. 3.1, text after Eq. 19].
- **Validated:** revised versions agree with simulations: "to high accuracy" (So et al. 2014, arXiv:1311.2152) [src: abstract]; below 7 % for the mass-weighted models of Chen et al. against their own simulations (arXiv:2004.07854) [src: abstract].
- **Fails:** the clumping factor evolves after each front passes, from 5–20 to about 3 (arXiv:2002.02467) [src: abstract]; its value depends on the density threshold (arXiv:2004.07854) [src: Sects. 3.1–3.3], on the ionised fraction (same paper) [src: abstract] and on the temperature weighting (arXiv:2606.18382) [src: abstract].
- **Cite:** Madau, Haardt & Rees 1999 (arXiv:astro-ph/9809058); Gnedin & Madau 2022 (arXiv:2208.02260).

## Excursion-set ionisation maps
<!-- key: excursion-set-ionisation-maps -->

- **Assumes:** photon counting in spheres, no explicit transfer; recombinations absorbed in ζ or a maximum radius (arXiv:1003.3878) [src: Sect. 2.2].
- **Validated:** agreement of the 21 cm power with ray tracing at the level of tens of percent in one 100 Mpc/$h$ realisation (arXiv:1003.3455) [src: abstract].
- **Fails:** photon number is not conserved, and the large-scale H I bias depends on resolution (arXiv:1512.01345; arXiv:1807.00836) [src: abstracts].
- **Cite:** Furlanetto, Zaldarriaga & Hernquist 2004 (arXiv:astro-ph/0403697); Choudhury & Paranjape 2018 (arXiv:1807.00836); Park, Greig & Mesinger 2022 (arXiv:2112.05184).

## Convention traps
<!-- key: convention-traps -->

- `[der]` **γ or γ−1; β in five roles; η with either sign:** see the conventions table of `formalism.md`.
- **Bias of $F$ or of $F/\bar F-1$:** the two differ by the mean flux (arXiv:1201.0594) [src: Sect. 2.4, text after Eq. 2.17 (PDF v1)].
- **Case A or Case B:** the choice changes with the paper; the Case B coefficient at 10,000 K is close to the Case A one at 20,000 K (arXiv:2406.18186) [src: Sect. 2, footnote 1 (PDF v2)].
- **Colour temperature:** much of the literature defines it from $J_\nu$ in a way that "does not obey detailed balance" (arXiv:astro-ph/0608032) [src: Sect. 2.3.2, text after Eq. 42].
- **Photon energy or number intensity:** 21 cm papers use the number intensity (arXiv:1109.6012) [src: Sect. 2.3, text after Eq. 12].
- **Inside-out and outside-in:** the second refers to low- and high-density gas inside ionised regions, "with 'out' and 'in' referring to low and high density gas, respectively" (arXiv:2208.02260) [src: Sect. 5.2, text after Eq. 41]; the two pictures describe different scales `[der]`.

## Referee checklist
<!-- key: referee-checklist -->

- `[der]` Is the temperature–density relation applied after, and not during, H I or He II reionisation?
- `[der]` Is the pressure-smoothing scale varied independently of the instantaneous temperature?
- `[der]` Does a forest bias refer to the transmitted flux or to its contrast, and is the sign of the velocity bias consistent with the definition of η?
- `[der]` Are background and temperature fluctuations included when forest scales exceed the mean free path?
- `[der]` Is the Lyα heating rate computed in the diffusion approximation, and is a CMB heating term added that Meiksin 2021 argues cancels?
- `[der]` Does the 21 cm model include Lyα scattering in the wings?
- `[der]` Do escape fraction and clumping factor use the same boundary between IGM and galaxies?
- `[der]` Is the clumping factor weighted by the recombination coefficient, and at which temperature?
- `[der]` Is the semi-numerical code photon-conserving, or corrected, and has the resolution dependence of the H I bias been tested?
- `[der]` Does a 21 cm forest prediction include peculiar velocities, state its minimum halo mass and its definition, and vary the heating together with the dark-matter model?
- `[der]` Is the filling factor $Q$ compared with a mass-weighted or a volume-weighted ionised fraction?
