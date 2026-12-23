# Open questions on cosmic dawn and the intergalactic medium

Scope: live theoretical debates on Lyα and CMB heating, the EDGES feature, the 21 cm forest, Population III stars, the ionising photon budget and clumping, the end of reionisation, helium reionisation and forest modelling; what would decide each; forecasts; stale claims.

Snapshot: 2026-12-23

## Does the CMB heat the neutral gas through Lyα photons?
<!-- key: does-the-cmb-heat-the-neutral-gas-through -->

- **Claim.** Venumadhav et al. 2018: Lyα photons "mediate energy transfer between the CMB photons and the thermal motions of the hydrogen atoms"; without X-ray heating this is "the major correction" to the adiabatically cooling gas temperature, about 10 % at $z=17$ (arXiv:1804.02406) [src: abstract]. Reis, Fialkov & Barkana 2021 include the term (arXiv:2101.01777) [src: abstract].
- **Objection.** Meiksin 2021: the claimed rate rests on two terms of the CMB energy balance alone, "as the canceling term from the hyperfine structure contribution to the energy transfer of the" Lyα photons "was not accounted for"; in a steady state of the hyperfine levels only atomic recoils heat the gas (arXiv:2105.14516) [src: Sect. 2, text after Eq. 4].
- **Status.** No reply found in this run. Flitter et al. 2026 leave Compton and CMB heating out of their figure of heating rates as "negligible compared to the other rates", citing Meiksin 2021 (arXiv:2601.14360) [src: Fig. 12 caption].
- `[der]` Predictions of the deepest global absorption that contain the CMB term, such as the floor quoted by Reis et al., depend on which side is right.

## How efficient is Lyα recoil heating?
<!-- key: how-efficient-is-lyalpha-recoil-heating -->

- **1997.** Continuum photons from a modest early star formation were thought able to heat the IGM above the background temperature by Lyα scattering (Madau, Meiksin & Rees, arXiv:astro-ph/9608010) [src: abstract].
- **2004.** With the Fokker–Planck line profile the heating is "much lower than found previously, and is basically negligible" (Chen & Miralda-Escudé, arXiv:astro-ph/0303395) [src: abstract].
- **2020–2021.** Mittal & Kulkarni find it "smaller than previously estimated in the literature by two orders of magnitude or more" (arXiv:2009.10746) [src: abstract]; Reis, Fialkov & Barkana find that Lyα and CMB heating raise the gas temperature by up to O(100) degrees in models with weak X-ray heating (arXiv:2101.01777) [src: abstract] and say that the calculation of Chen & Miralda-Escudé underestimates the effect [src: Sect. 4.2, first paragraph].
- **2026.** The full transfer equation gives an efficiency 3.8 times lower than the diffusion approximation for point continuum sources at $z=10$ in gas at 10 K (Meiksin, arXiv:2607.03400, from the solution of Higgins & Meiksin 2012) [src: Sect. 3 (PDF v1)]. No reply found in this run.
- **What decides it.** Exact transfer over a range of temperature, redshift and source spectra; Meiksin calls it "an open question" whether another approximation would be accurate enough for numerical models [src: arXiv:2607.03400, Sect. 3, last sentence (PDF v1)].

## How much does multiple scattering of Lyα photons matter?
<!-- key: how-much-does-multiple-scattering-of-lyalpha -->

- Reis, Fialkov & Barkana 2021 find that it amplifies the power spectrum at cosmic dawn by a factor of about 2–5 (arXiv:2101.01777) [src: abstract]. Flitter et al. 2026, with distance distributions fitted to Monte Carlo runs in 21cmFAST, find a difference of about 50 %, "only at high redshifts before the spin temperature is fully coupled to the kinetic temperature", and that multiple scattering "does not enhance" Lyα heating (arXiv:2601.14360) [src: abstract].
- **Disagreement.** Flitter et al. state that, "contrary to" Reis et al., the combined effect of multiple scattering and Lyα heating on the signal is negligible [src: arXiv:2601.14360, Sect. I]; their result at low redshift is "in tension with" the gas temperature of 100 K at $z=6$ that Reis et al. reach with Lyα heating alone, and "a clear resolution to this discrepancy will become available only after a thorough comparison between the two codes" [src: arXiv:2601.14360, last paragraph before Sect. VI].

## The EDGES absorption feature
<!-- key: the-edges-absorption-feature -->

- **For new physics.** The reported amplitude requires "either colder than expected gas, or an excess radio background" if confirmed (Fialkov & Barkana 2019, arXiv:1902.02438) [src: abstract]. Dark-matter cooling is in `thcosmo-dark-matter-models`.
- **Against.** SARAS 3 rejects the best-fitting profile with 95.3 % confidence and suggests that it "is not evidence for new astrophysics or non-standard cosmology" (Singh et al. 2022, arXiv:2112.06778) [src: abstract].
- **2026.** The EDGES analysis pipeline and raw data are now public for scrutiny (Murray et al., arXiv:2605.16643) [src: abstract]. Cosmic-ray heating cannot produce the flattened trough without efficiencies "over two orders of magnitude above the local ones" (Pagano et al., arXiv:2611.15858) [src: abstract].
- **What decides it.** Independent spectra; and, as a **forecast**, the 21 cm optical depth imprinted on CMB anisotropies, which depends on the spin temperature alone: a compact array of 55 × 55 dishes of 6 m observing for 4000 hours would establish an EDGES-like optical depth at 4.2σ (Fronenberg 2026, arXiv:2610.40300) [src: abstract]. The effect itself is proposed by Holder et al. 2026, "a few percent around 100 MHz" (arXiv:2605.22934) [src: abstract].

## What can the 21 cm forest probe?
<!-- key: what-can-the-21-cm-forest-probe -->

- **Which gas absorbs.** Shao et al. 2023 attribute the major contribution to overdense gas around halos that virialisation shocks have not heated, citing Xu, Ferrara & Chen 2011 (arXiv:2307.04130) [src: Results, paragraph on Fig. 1]; in the simulations of Šoltinský et al. 2021, which do not resolve minihalos, the largest optical depths arise from cold gas of 3 to 10 times the mean density (arXiv:2105.02250) [src: Sect. 3, last paragraph; Sect. 5]; Naruse et al. 2026, whose calculation neglects filaments, find that minihalos dominate optical depths above $\mathcal{O}(10^{-2})$ in their fiducial model (arXiv:2611.36870) [src: Sects. 4 and 5].
- **Dark matter or heating.** Counting absorbers does not separate them: warm dark matter and a more heated IGM both reduce the number of detectable absorbers (arXiv:2307.04130) [src: Results, paragraph before that on Fig. 3]; Meiksin 2011 finds heating degenerate with the suppression of small-scale power (arXiv:1102.1362) [src: Sect. 6 (PDF v2)]. Shao et al. 2023 argue that the one-dimensional power spectrum can effectively break the degeneracy: at $z=9$ heating lowers it on all scales, while with the same thermal history a lower dark-matter mass keeps a similar amplitude and steepens the slope [src: arXiv:2307.04130, Results, paragraphs on Fig. 3]. In their combined grid each of the two, amplitude and slope at $k=40$ Mpc⁻¹, has a degeneracy of its own, "weak" for the amplitude, and they are used together [src: arXiv:2307.04130, Results, paragraph on Fig. 5].
- **Objections.** Šoltinský et al. 2021 call heating by the soft X-ray background "by far the largest uncertainty" and expect that, without strong constraints on it at $z\geq6$, distinguishing cosmological models with the forest, whose differences are small compared to the effect of heating, "will likely be restricted to redshifts prior to the build-up" of that background (arXiv:2105.02250) [src: Sect. 5]. Šoltinský et al. 2025 warn that neglected peculiar velocities raise the small-scale power used for dark matter (arXiv:2412.06879) [src: Appendix B]. Streaming velocities are degenerate with a warmer IGM in the abundance of minihalo absorbers (Shimabukuro, Ichiki & Kadota 2023, arXiv:2212.08409) [src: Sect. IV, text on Fig. 8 (PDF v2)].
- **Survival of minihalos.** In the words of Šoltinský et al. 2021, "even a modest amount of feedback", by photoevaporation or star formation, "will substantially reduce" their absorption; they cite Park et al. 2016, Nakatani et al. 2020 and Meiksin 2011 (arXiv:2105.02250) [src: Sect. 5]. In hydrodynamical simulations ram pressure strips gas from subhalos, yet the abundant low-mass ones can raise the 21 cm optical depth by a factor of approximately two (Naruse et al. 2024, arXiv:2404.01034) [src: abstract].
- **Background sources.** The strongest absorption can only occur towards the most distant sources, which are rare; Furlanetto 2006 calls this an inherent difficulty of the method (arXiv:astro-ph/0604223) [src: Sect. 3, paragraph beginning "In any case, Figure 1"]. A chapter of the SKA science book counts more than 30 known radio-loud quasars at $z\geq5.5$ and expects frequency-dependent systematics, rather than raw sensitivity alone, to be the main near-term limitation (Cang et al. 2026, arXiv:2606.24665) [src: Sects. 5.2 and 6].
- **2026.** Šoltinský et al. present, to their knowledge, the first application of a power-spectrum inference framework to data, on one quasar at $z=5.82$: the null detection disfavours, at the 68 % credible level, a mean temperature of the neutral gas ≲ 27 K if the mean neutral fraction is 0.1 at z ≈ 5.6 (arXiv:2607.15341) [src: abstract; Sects. 4 and 6]; minihalos and feedback from the quasar are not modelled [src: Sect. 6]. Zhang et al. use that analysis with hydrodynamical simulations and strongly disfavour temperatures below 46.2 K at the 95 % level for the same neutral fraction, along that line of sight; within their framework shock heating alone is disfavoured (arXiv:2612.03315) [src: abstract]. Measured limits are followed in cosmoskill `cosmo-reionization-21cm`.
- **What decides it.** `[der]` Several sightlines at different redshifts, and models that vary heating, minihalo survival, streaming velocities and the dark-matter model together.

## Which halos form Population III stars, and does the 21 cm signal show it?
<!-- key: which-halos-form-population-iii-stars-and-does -->

- **Dependence on redshift.** Kulkarni, Visbal & Bryan 2021 find a critical mass that grows towards low redshift, consistent with a fixed virial temperature when there is neither flux nor streaming (arXiv:2010.04169) [src: Sect. 5, item 1]; Schauer et al. 2021 find thresholds "largely independent of redshift" (arXiv:2008.05663) [src: Sect. 4.3].
- **Normalisation.** Without flux or streaming Kulkarni, Visbal & Bryan 2021 find about $2\times10^5\,M_\odot$, while they quote about $1.6\times10^6\,M_\odot$ for the half-of-halos mass of Schauer et al. 2019; the definitions differ but, they argue, cannot be the only cause, and "more work is required to understand these differences" (arXiv:2010.04169) [src: Sect. 4.3].
- **Strength of LW feedback.** From no flux to $J_{21}$ the mass doubles in one set of simulations, against a factor of nearly 10 when the fit of Schauer et al. 2021 is extrapolated beyond its range; the two sets probe different fluxes, "which makes a direct comparison difficult" (arXiv:2010.04169) [src: Sect. 4.3]. For Schauer et al. the main reason why most earlier studies found a stronger suppression "appears to be" their neglect of self-shielding (arXiv:2008.05663) [src: Sect. 5.1].
- **Extrapolation.** Used at high flux and high redshift with a high streaming velocity, outside its calibration, the fit of Kulkarni et al. gives a critical mass that falls with increasing flux, which Ishiyama & Hirano 2025 call "physically strange" and correct by taking the maximum over lower fluxes (arXiv:2501.17540) [src: Sect. 3.2, Eq. 2; Appendix A].
- **Which stars set the signal.** In Mirocha et al. 2018 the remnants of Population III stars "are likely to have a more discernible impact" than the stars themselves (arXiv:1710.02530) [src: abstract]; in Feathers et al. 2026 Population III dominates the power at $z\gtrsim34$ and on larger scales at intermediate redshifts, and Population II at $z\lesssim20$ and on smaller scales at intermediate redshifts (arXiv:2605.29876) [src: abstract]; in Muñoz et al. 2022 halos hosting Population III dominate star formation at $z\gtrsim15$ (arXiv:2110.13919) [src: Sect. 2.3].
- **Transition to Population II.** Recovery times between 10 and 100 Myr have "a strong impact" on its redshift and leave a distinctive imprint in the signal (Magg et al. 2022, arXiv:2110.15948) [src: abstract]; Hegde & Furlanetto 2025 find that "under plausible physical conditions" pristine star formation can persist at a high level down to z ~ 5, but only in the most massive halos (arXiv:2507.19581) [src: abstract].
- **Can the global signal tell.** In a Fisher **forecast** for 1000 h it provides information to constrain the typical stellar mass and the formation efficiency if the foreground can be perfectly removed; with a smooth foreground fitted to the same data the constraints weaken substantially (Ukai et al. 2026, arXiv:2604.02814) [src: abstract].
- **What decides it.** `[der]` Simulations run on one common grid of flux, velocity and redshift with one definition of the threshold mass, and a detection or exclusion of the velocity-induced oscillations.

## Photon budget and clumping
<!-- key: photon-budget-and-clumping -->

- **Too many photons?** Muñoz et al. 2024: galaxies observed down to $M_{\rm UV}<-15$, with JWST-inferred efficiencies and the significant escape fractions that low-redshift studies predict for faint galaxies, at face value "would end" reionisation "too early" (arXiv:2404.07250) [src: abstract].
- **More sinks.** Davies et al. 2021 derive $6.1^{+11}_{-2.4}$ photons per baryon from a short mean free path at $z=6$ combined with the dark-pixel fraction (arXiv:2105.10518) [src: abstract]; Davies et al. 2024 find C ≈ 12 (arXiv:2406.18186) [src: abstract]. Austin et al. 2025 need a recombination-weighted $C=6.2^{+4.1}_{-2.1}$ at z ≃ 6, with the luminosity function extrapolated to $M_{\rm UV}=-13.5$, and say that this "resolves the ionizing photon budget crisis" (arXiv:2512.10839) [src: abstract].
- **Against strong clumping.** Radiation-hydrodynamics gives a relaxed value near 3 (arXiv:2002.02467) [src: abstract] and Oku & Cen find C ~ 3 at $z=6$ (arXiv:2511.09364) [src: abstract]. Gaikwad et al. 2026 revise the mean free path upward by modelling patchy reionisation and the quasar proximity effect, which supports early onset "without invoking excessive IGM clumping" (arXiv:2612.02601) [src: abstract].
- `[der]` The factors compared here have different definitions (fixed Case B coefficient, recombination-weighted, density only), so part of the spread is definitional; see `formalism.md`.
- **What decides it.** Mean-free-path measurements that model the same patchy medium, and simulations that resolve unrelaxed gas and report clumping with a stated definition.

## The end of reionisation and the declining emissivity
<!-- key: the-end-of-reionisation-and-the-declining -->

- A late end, z ≈ 5.3, reproduces the opacity scatter if the emissivity peaks near z ~ 6.8 and falls (Kulkarni et al. 2019, arXiv:1809.06374) [src: abstract]. A self-consistent background with a fluctuating mean free path "significantly improves agreement" at z ~ 5.6 as well (Davies & Furlanetto 2016, arXiv:1509.07131) [src: abstract].
- The origin of the decline is unsettled: D'Aloisio et al. 2026 favour evolution of the escape fraction over suppression of star formation by photoheating (arXiv:2611.38158) [src: abstract].
- Codes disagree: CROC and Thesan give different photoionisation-rate power spectra at the same neutral fraction, and small-scale differences "remain partially unexplained" (Gnedin 2025, arXiv:2504.10571) [src: abstract].
- Lyα correlations beyond 200 cMpc at $z=6$ challenge large-volume simulations; Sarkar & Choudhury 2026 find the observed correlation length driven disproportionately by a rare pair of highly transmissive sightlines and reconcile it with models through cosmic variance (arXiv:2606.08368) [src: abstract].

## Did helium reionise early?
<!-- key: did-helium-reionise-early -->

- JWST finds many faint active nuclei at $z\gtrsim4$. Cain et al. 2026 find a highly super-Eddington majority of "Little Blue Dots" disfavoured, provided that helium reionisation ends no earlier than z ≈ 3 (arXiv:2608.28745) [src: abstract]. Iršič et al. 2026 exclude at 2σ a contribution of faint quasars with $M_{\rm UV}>-21.6$ if their spectra are hard enough to raise the He III regions by $2\times10^4$ K or more (arXiv:2609.16992) [src: abstract].
- **What decides it.** The extreme-ultraviolet spectra and escape fractions of these objects; and, as a **forecast**, kinetic Sunyaev–Zel'dovich cross-correlations, signal-to-noise ratio about 2.5 for VRO with SO and 10 for MegaMapper with CMB-HD in an optimistic model with negligible foreground residuals (Madden & Smith 2026, arXiv:2612.25803) [src: abstract].

## Modelling the forest for cosmology
<!-- key: modelling-the-forest-for-cosmology -->

- **Phenomenological or perturbative.** De Belsunce et al. 2026 find that phenomenological models based on "modulations of the linear-theory power spectrum, fail at the field level even on quasi-linear scales" (arXiv:2606.26234) [src: abstract]. The same shape, with fitted $D(k,\mu)$, describes simulated power spectra (arXiv:1506.04519) [src: Sect. 3.4]. `[der]` The criticism concerns fields, not power-spectrum fits.
- **Priors.** The one-dimensional analysis loses a factor of 3 on $\sigma_8$ when the assumption that the non-linear coefficients are cosmology-independent functions of the linear bias is loosened (arXiv:2405.13208) [src: abstract].
- **Missing fields.** Ivanov builds the theory for "an idealized scenario where the photoionization and temperature fluctuations are absent", which he calls "still realistic at low redshifts" (z ~ 3) and $k\gtrsim0.1\,h{\rm Mpc}^{-1}$; because their scales are longer than the non-linear one, their description in a gradient expansion "may present a theoretical challenge" (arXiv:2309.10133) [src: Sect. 2.2]. Montero-Camacho et al. find 19–36 % effects of patchy reionisation on the 3D flux power at $z=4$ and $k=0.14$ Mpc⁻¹ (arXiv:1902.02892) [src: abstract].
- **Primordial signal.** Anisotropic scale-dependent bias from primordial non-Gaussianity can appear in the forest (Yap et al. 2026, arXiv:2609.35713) [src: abstract].

## Forecasts
<!-- key: forecasts -->

- **Forecast**, EFT analysis of the DESI one-dimensional forest power, amplitude and slope of the linear power at $0.7$ Mpc⁻¹ to 10 % and 2.0 % with separate nuisance parameters in every redshift bin (Karaçaylı et al. 2026, arXiv:2604.09407) [src: abstract].
- **Forecast**, full HERA, non-Gaussianity $f_{\rm NL}$ (local type, Gaussian fiducial) to a 1σ error of 10.2 with moderate and 2.2 with optimistic foreground removal, marginalised over ten parameters with HERA Phase I and Planck 2018 priors (Gutman et al. 2026, arXiv:2612.11917) [src: abstract].
- **Forecast** (Fisher matrix), 21 cm forest power spectrum at $z=9$ from 100 neutral patches of 10 comoving Mpc towards 10 sources of 10 mJy at 150 MHz, 100 hours per source, thermal noise and sample variance included, for a fiducial warm-dark-matter mass of 6 keV: errors of 1.3 keV and 3.7 K with SKA1-LOW, 0.3 keV and 0.6 K with SKA2-LOW, if the IGM is at 60 K; 0.6 keV and 88 K with SKA2-LOW if it is at 600 K (Shao et al. 2023, arXiv:2307.04130) [src: Results, last paragraph]. Peculiar velocities are neglected [src: Methods, "The 21-cm forest signal", last paragraph].
- **Forecast**, counts of minihalo absorbers at $z=20$: with only one absorber of optical depth ∼ 0.01 expected per line of sight, 100 background sources would constrain the parameters of the small-scale power spectrum "to an accuracy of 10%", from Poisson statistics alone and without astrophysical feedback (Shimabukuro et al. 2014, arXiv:1403.1605) [src: Sect. IV (PDF v2)].
- Velocity-induced acoustic oscillations: detectable "at high significance" by HERA "under a broad range of astrophysical assumptions" (**forecast**, Muñoz 2019, arXiv:1904.07881) [src: abstract].
- **Forecast**, LW feedback efficiency from the velocity-induced oscillations: recovered in simulations without noise, but "meaningful constraints require integration times exceeding $10^4$ hours under optimistic foreground assumptions" with SKA-low AA* (Du et al. 2026, arXiv:2603.29947) [src: abstract]; their results suggest that what is primarily constrained is the evolution of the effective cooling mass, rather than the instantaneous value of any single parameter [src: Sect. 4.1].

## Stale claims and misconceptions
<!-- key: stale-claims-and-misconceptions -->

- That Lyα photons easily heat the IGM above the CMB temperature: the line-profile calculation gives a much lower heating rate (arXiv:astro-ph/0303395) [src: abstract]; its size is still debated, see above.
- That the diffusion approximation is accurate enough for Lyα heating: not for the recoil term of the case computed by Meiksin 2026 (arXiv:2607.03400) [src: Sect. 3 (PDF v1)].
- That the slope of the temperature–density relation is set by photoheating against adiabatic cooling, or that it is the adiabatic 2/3: both rejected by McQuinn & Upton Sanderbeck 2016 (arXiv:1505.07875) [src: Sect. 6].
- That the Jeans length at the observed temperature sets the forest smoothing: the filtering scale remembers the past (arXiv:astro-ph/9706219) [src: Sect. 3].
- That a Gunn–Peterson trough proves a neutral medium: Miralda-Escudé, Haehnelt & Rees 2000 expected a trough at z ~ 6 even with ionised voids, if sources of low luminosity reionised the IGM, since the most underdense voids then have "a large enough neutral fraction in ionization equilibrium to be optically thick" (arXiv:astro-ph/9812306) [src: abstract].
- That the 21 cm signal of reionisation is too non-linear for perturbation theory: not over much of the range of planned arrays, early and midway through the process (arXiv:1806.08372) [src: abstract; Sect. 5.1].
- That 21cmFAST conserves photons: only approximately, and with a correction since Park, Greig & Mesinger 2022 (arXiv:2112.05184) [src: abstract].
- That a clumping factor of 3 is measured: it is "the traditional assumption", as Davies et al. 2024 write, who infer about 12 (arXiv:2406.18186) [src: abstract]; Austin et al. 2025 infer about 6 with another definition (arXiv:2512.10839) [src: abstract].

## Not verified
<!-- key: not-verified -->

- The statement that the Lyα heating formulas of different papers agree or differ was taken from their texts; no rate was recomputed.
- The fits of the minimum halo mass for Population III stars and the optical depths of the 21 cm forest were transcribed, not re-evaluated; the simulation outputs behind them were not examined.
- Cited from their abstracts only: Thyagarajan 2020, Naruse et al. 2024 and Zhang et al. 2026 on the 21 cm forest; Mirocha et al. 2018, Gessey-Jones et al. 2022, Magg et al. 2022, Hegde & Furlanetto 2025 and Ukai et al. 2026 on Population III stars. Works named inside a sentence as cited by another paper were not read.
