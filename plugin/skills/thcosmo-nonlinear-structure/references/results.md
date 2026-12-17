# Results on non-linear structure

Scope: results that hold independently of one model: collapse thresholds and virial overdensities, mass-function universality tests, the accuracy of the peak-background split and assembly bias, profile results, the accuracy of halo-model fits, N-body convergence criteria, wave dark-matter scales, and the size of baryonic effects on P(k) in simulations; then the history of key results.

Snapshot: 2026-12-08

Measured values (cluster counts, lensing suppression, dwarf kinematics) are in cosmoskill; this file keeps the theoretical and simulation results with the assumptions each paper states.

## Collapse thresholds and mass-function results
<!-- key: collapse-thresholds-and-mass-function-results -->

| Result | Assumptions as the paper states them | Paper and place |
|---|---|---|
| $\delta_{\mathrm{c}}\simeq 1.686$, "the oft-quoted" value | Einstein–de Sitter; spherical top hat, "an initially uniform perturbation remains uniform throughout its evolution" | Asgari et al. 2023, arXiv:2303.08752 [src: Sect. 6.2, inline, text after Eq. 59; text after Eq. 58] |
| $B=\delta_{\rm sc}(z)=1.68647\,(1+z)$ | "in an Einstein-de Sitter universe"; spherical-collapse barrier of the excursion set | Sheth, Mo & Tormen 2001, arXiv:astro-ph/9907024 [src: Sect. 2.1, inline] |
| $\delta_{\mathrm{c}}\simeq 1.676$, "lower by $\sim 0.5\%$", "(Nakamura & Suto, 1997, e.g.,)" | $\Omega_{\mathrm{m}}=0.3$ ΛCDM | arXiv:2303.08752 [src: Sect. 6.2, inline] |
| the $\delta_{\mathrm{c}}$ shift from 1.686 to 1.676 "results in a $\sim 4$ per cent increase in the abundance of rare ($\nu=4$; $M\simeq{2}\times 10^{15}\,h^{-1}\mathrm{M_{\odot}}$; $z=0$) haloes" | "if the mass function of Sheth & Tormen (1999) applies" | arXiv:2303.08752 [src: Sect. 3.2, inline, last paragraph] |
| $\Delta_{\mathrm{v}}\simeq 178$, "independent of halo mass" | Einstein–de Sitter; virial theorem applied at the time of the spherical-model singularity | arXiv:2303.08752 [src: Sect. 6.2, inline, paragraph beginning "Of course, real perturbations"] |
| $\Delta_{\mathrm{v}}\simeq 330$ or $\simeq 310$ | $\Omega_{\mathrm{m}}=0.3$; "depending on whether the contribution of dark energy is included within the virial theorem or not" | arXiv:2303.08752 [src: Sect. 6.2, inline, paragraph beginning "Of course, real perturbations"] |
| for "a vanilla ΛCDM cosmology at $z=0$", $\nu=0.5$, 1, 2 and 3 correspond to $\simeq 10^{10.4}$, $10^{12.5}$, $10^{14.2}$ and $10^{14.9}\,h^{-1}\mathrm{M_{\odot}}$ | "For reference"; mapping depends on redshift and cosmology | arXiv:2303.08752 [src: Sect. 3.2, inline, paragraph after Fig. 3] |
| mass function "cannot be represented by a universal fitting function at this level of accuracy"; the "universal" amplitude "decreases monotonically by ~20-50%, depending on the mass definition, from z=0 to 2.5" | flat ΛCDM, SO haloes, calibration "to <~ 5%" for $10^{11}$ to $10^{15}$ Msol/h at z=0 | Tinker et al. 2008, arXiv:0803.2706 [src: abstract] |
| "when expressed in term of the rescaled variable nu", the virial-definition mass function is "nearly universal as a function of redshift and cosmology"; not so for 2000ρc, 1000ρc, 500ρc, 200ρc and 200ρb | Le SBARBINE simulations, Planck parameters plus a lower-resolution set with other parameters | Despali et al. 2016, arXiv:1507.05627 [src: abstract] |
| Courtin et al. (2011), Despali et al. (2016, arXiv:1507.05627) and Mead (2017, arXiv:1606.05345) "have all noted that more 'universal' (cosmology independent) behaviour is observed when haloes are identified with an overdensity threshold derived from the spherical-collapse model" | as summarised by the review | arXiv:2303.08752 [src: Sect. 3, fourth paragraph] |
| the low-mass end "is difficult to access through N-body simulations due to finite particle resolution. Commonly-used fitting functions should be interpreted with caution in this regime" | — | arXiv:2303.08752 [src: Sect. 3.2, text after Eq. 40] |

## Halo bias and profiles
<!-- key: halo-bias-and-profiles -->

| Result | Assumptions as the paper states them | Paper and place |
|---|---|---|
| bias from the matter–halo cross spectrum and from the halo autocorrelation "can differ by as much as 5% for halos that are significantly more massive than the characteristic mass M*"; there, "the peak background split estimate of the linear bias factor b1 is 3-5% smaller than b_xi, which is 5% smaller than b_x" | scales "k~0.03h/Mpc and r ~50 Mpc/h"; conclusions independent of FoF link length or SO finder | Manera, Sheth & Scoccimarro 2010, arXiv:0906.1314 [src: abstract] |
| "deterministic nonlinear local bias, with parameters determined by the peak-background split argument, is unable to account for the discrepancies we see" | same | arXiv:0906.1314 [src: abstract] |
| for haloes below "about 1e13Msun/h", large-scale clustering "depends strongly on halo formation time"; at 1e11 Msun/h the oldest 10 % are "more than 5 times more strongly correlated" than the youngest 10 %; "incompatible with the standard excursion set theory for structure growth" | one very large concordance ΛCDM simulation | Gao, Springel & White 2005, arXiv:astro-ph/0506510 [src: abstract] |
| the Mo & White spherical-collapse bias "is reasonably accurate at the high mass end", but "the less massive haloes in the simulations appear to cluster more strongly than this model predicts" | scale-free simulations of Jing (1998) | Sheth, Mo & Tormen 2001, arXiv:astro-ph/9907024 [src: Sect. 4.2, first paragraph] |
| concentration scatter at fixed mass "an approximate log-normal distribution with $\sigma_{\ln c}\simeq 0.3$" | N-body haloes, "(Jing, 2000; Bullock et al., 2001, e.g.,)" | arXiv:2303.08752 [src: Sect. 3.5, inline, text after Table 2] |
| "The most stringent requirement for convergence is typically that imposed on the particle number by the collisional relaxation criterion": accurate circular velocities where the "density contrast may reach $\sim 10^6$" need "of order 3000 particles (or more than a few times $10^6$ within the virial radius)" | "For softenings chosen so that particle discreteness effects are negligible"; PKDGRAV and GADGET | Power et al. 2003, arXiv:astro-ph/0201544 [src: abstract, inline] |
| steepest outer slope "occurs at r ~ R200m, and its absolute value increases with increasing peak height or mass accretion rate, reaching slopes of -4 and steeper"; outermost profiles "remarkably self-similar when radii are rescaled by R200m", inner ones "by R200c" | ΛCDM, 0.1 < r/Rvir < 9 | Diemer & Kravtsov 2014, arXiv:1401.1216 [src: abstract] |

## Halo-model accuracy
<!-- key: halo-model-accuracy -->

| Result | Assumptions as the paper states them | Paper and place |
|---|---|---|
| HMcode-2020 "RMS error of 2.5 per cent", "rarely exceeds 5 per cent and never exceeds 16 per cent" | "a range of cosmologies, scales $k < 10\,h\mathrm{Mpc}^{-1}$, and redshifts $z<2$"; fit to simulated spectra | Mead et al. 2021, arXiv:2009.01858 [src: abstract, inline] |
| halofit "accurate at around the $\sim 5\%$ level for $k<10\,h\mathrm{Mpc}^{-1}$ and $z<2$ for a wide range of cosmologies" | review statement | arXiv:2303.08752 [src: Sect. 3.7.1, inline] |
| revised halofit "5% precision for $k\leq1 h$ Mpc$^{-1}$ at $0 \leq z \leq 10$ and 10% for $1 \leq k\leq 10 h$ Mpc$^{-1} $ at $0 \leq z \leq 3$" | 16 models around WMAP best fits, constant-$w$ dark energy | Takahashi et al. 2012, arXiv:1208.2701 [src: abstract] |
| the beyond-linear-bias correction "can boost power in the two-halo term by a factor of $\sim2$ at scales $k\sim0.7\,h Mpc^{-1}$" | correction measured from N-body simulations; "exact magnitude of the boost determined by the specific pair of fields" | Mead & Verde 2021, arXiv:2011.08858 [src: abstract, inline] |
| "When a halo finder is run on $N$-body simulation output, it commonly allocates $\sim$ half of the simulated mass to haloes" | review statement | arXiv:2303.08752 [src: Sect. 5.1, inline, first paragraph] |
| "If only matter in FoF haloes (sometimes called groups) is used, then essentially all power for $k>3\,h\mathrm{Mpc}^{-1}$ can be accounted for, but if SO haloes are used then this drops to between 80 and 95% of the power, depending on the overdensity threshold" | "$N$-body experiments" of van Daalen & Schaye (2015), as summarised by the review | arXiv:2303.08752 [src: Sect. 5.1, inline, third paragraph] |

## N-body convergence results
<!-- key: n-body-convergence-results -->

| Result | Assumptions as the paper states them | Paper and place |
|---|---|---|
| "a boxsize of $\gtrsim 1000\,h^{-1}{\rm Mpc}$ is required at $z=0$ to obtain a converged measurement ... of the density power spectrum and covariance matrices at the per cent level" | "(Schneider et al., 2016; Mohammed et al., 2014; Klypin and Prada, 2019)"; the elision stands for "– i.e. independent of further increases of box size –" | Angulo & Hahn 2022, arXiv:2112.05165 [src: Sect. 8.1, second paragraph] |
| "Schneider et al. (2016) argued that a mass resolution of at least $10^{9}\,h^{-1}{\rm M_{\odot}}$ is required to achieve per cent level convergence at $k\sim 1\,h\,{\rm Mpc}^{-1}$ at $z=0$" | ΛCDM | arXiv:2112.05165 [src: Sect. 8.1, inline, fourth paragraph] |
| "the abundance of halos resolved with approximately less than 100 particles is overestimated as halo finders identify statistical upward fluctuations as real objects (Warren et al., 2006)" | rate "depends on the halo finder algorithm" and on force accuracy and softening | arXiv:2112.05165 [src: Sect. 8.1, last paragraph] |
| softening in units of the mean inter-particle separation: Bolshoi 0.016, Multidark 0.0150–0.026, Millennium 0.022, Euclid Flagship 0.02 | values adopted by those simulations | arXiv:2112.05165 [src: Sect. 8.2, paragraph beginning "With softening"] |
| subhalo over-merging: van den Bosch et al. argue "subhalos resolved with less than 1000 particles suffer from instabilities and are artificially disrupted"; "more recent results (Green et al., 2021) indicate that the effect is at most 10–20 per cent on the subhalo mass function" | controlled idealised simulations | arXiv:2112.05165 [src: Sect. 8.2, paragraph beginning "Using controlled idealised simulations"] |
| chaos: differences in halo mass and circular velocity grow exponentially "but that it saturates at a level compatible with Poisson noise; $\sim 1/\sqrt{N}$ for a system resolved with N particles" (Genel et al. 2019) | pairs of simulations with a small initial perturbation | arXiv:2112.05165 [src: Sect. 8.4, inline, paragraph beginning "Using pairs of simulations"] |
| N-body and phase-space tessellation "agree remarkably well, as long as there is more than one particle per force resolution element" (Colombi 2020) | earth-mass microhaloes and three collapsing sine waves; PM code against ColDICE | arXiv:2112.05165 [src: Sect. 8.6, sixth paragraph] |
| tidal adaptive softening "does not substantially reduce spurious haloes in cosmological simulations when paired with such optimised initial conditions" | WDM-like suppressed spectra; initial conditions from third-order LPT with a late start | Mostoghiu Paun et al. 2025, arXiv:2507.16930 [src: abstract] |

## Wave dark-matter results
<!-- key: wave-dark-matter-results -->

| Result | Assumptions as the paper states them | Paper and place |
|---|---|---|
| "$k_{J}\sim 70$ /Mpc today for $m\sim 10^{-22}$ eV" | linear theory, Eq. 19; proper distance | Hui 2021, arXiv:2101.11735 [src: Sect. 4.1, text after Eq. 19] |
| "on average there is about one vortex ring per de Broglie volume in a virialized halo" | "verified analytically in the random phase halo model, and in numerical wave simulations" | arXiv:2101.11735 [src: Sect. 4.4, paragraph beginning "A number of features"] |
| a soliton "would evaporate in $\lesssim 10$ orbits if its density is $\lesssim 60$ times the host density" | computed in Hui et al. (2017), "verified in wave simulations by Du et al. (2018b)" | arXiv:2101.11735 [src: Sect. 4.5, paragraph beginning "It is well known"] |
| FDM heating is "stronger in fully nonlinear simulations due to the formation of a dense central soliton whose fluctuations enhance gravitational perturbations" | full Schrödinger–Poisson simulations of star particles in FDM haloes, compared with linear-perturbation heating | May, Dalal & Kravtsov 2025, arXiv:2509.02781 [src: abstract] |
| constraints "using a tight one-to-one core-halo mass relation should suffer from an additional uncertainty on the order of 50 %" for halo masses above $10^9 (8 \times 10^{-23} eV/ (mc^2))^{3/2} M_\odot$ | idealised soliton mergers and cosmological simulations of several box sizes | Chan et al. 2022, arXiv:2110.11882 [src: abstract] |

## Baryonic effects on P(k)
<!-- key: baryonic-effects-on-p-k -->

| Result | Assumptions as the paper states them | Paper and place |
|---|---|---|
| decrease in power relative to dark matter only "ranging, at z = 0, from 1% at k ≈ 0.3 h Mpc⁻¹ to 10% at k ≈ 1 h Mpc⁻¹ and to 30% at k ≈ 10 h Mpc⁻¹"; cooling raises power, "the dominant effect only for k ≳ 70 h Mpc⁻¹" | OWLS simulation with AGN feedback, "which we consider to be our most realistic simulation" | van Daalen et al. 2011, arXiv:1104.1174 [src: abstract] |
| "single baryonic processes are capable of changing the power spectrum by up to several tens of per cent" | OWLS suite | arXiv:1104.1174 [src: abstract] |
| at $k=0.5\,h\,\mathrm{Mpc}^{-1}$, $-\exp(-5.990\tilde{f}_{\mathrm{bar,500c}}-0.5107)$ "fits the predictions for the suppression of power of all simulations to within 1%" | cosmo-OWLS, BAHAMAS, EAGLE, Illustris, TNG100, TNG300, Horizon-AGN; baryon fractions within $R_{500c}$ for $M_{500c}$ in $[6\times 10^{13},2\times 10^{14}]$ M☉ | van Daalen et al. 2020, arXiv:1906.00968 [src: Sect. 3.9, inline, Fig. 16 caption] |
| "differences in the initial conditions of hydrodynamic and N-body simulations that can lead to a ~1% discrepancy in the large-scale power" | OWLS, cosmo-OWLS and BAHAMAS library | arXiv:1906.00968 [src: abstract] |
| group-scale haloes with $\log M_{\rm 200m}/h^{-1}M_\odot \in[13, 14]$ "dominate the suppression, contributing a large fraction of the total reduction in power at $k\sim2-30\,h\,{\rm Mpc}^{-1}$" | IllustrisTNG, matter replaced around halo centres in the collisionless run | Miller et al. 2025, arXiv:2511.10634 [src: abstract, inline] |
| the impact "is certainly at least $\mathcal{O}(10\%)$ for reasonable feedback scenarios" | review statement; the preceding clause, that the impact "is still uncertain", cites "(van Daalen et al., 2011; McCarthy et al., 2017; van Daalen et al., 2020, e.g.,)", among them arXiv:1104.1174 and arXiv:1906.00968 | arXiv:2303.08752 [src: Sect. 3.6, second paragraph] |

## History of key results
<!-- key: history-of-key-results -->

- **Mass function.** Press & Schechter (1974) and the excursion-set derivation of Bond et al. (1991), both read here only through arXiv:astro-ph/9907024 and arXiv:2303.08752, gave the constant-barrier form; Sheth & Tormen (1999) fitted the GIF mass function (as cited in arXiv:astro-ph/9907024, Sect. 4.1) and Sheth, Mo & Tormen (2001) gave it a dynamical motivation through the ellipsoidal moving barrier (arXiv:astro-ph/9907024, Sect. 4.1); the excursion set was put on a path-integral footing by Maggiore & Riotto (arXiv:0903.1249). Universality at the 5 % level was rejected by Tinker et al. 2008 (arXiv:0803.2706) while Despali et al. 2016 found the virial mass function "nearly universal as a function of redshift and cosmology" in $\nu$ (arXiv:1507.05627) [src: abstract]; a 2025 recipe models the non-universality through the growth history (arXiv:2511.16730). `[der]` The Sheth–Tormen form is not superseded as a reference but is no longer the accuracy standard.
- **Halo bias.** Mo & White (arXiv:astro-ph/9512127) gave the spherical-collapse bias; Sheth & Tormen (arXiv:astro-ph/9901122) the peak-background-split bias of any mass function; Sheth, Mo & Tormen (arXiv:astro-ph/9907024) the ellipsoidal bias. Manera et al. 2010 (arXiv:0906.1314) showed percent-level failures of the peak-background split for massive haloes; Gao et al. 2005 (arXiv:astro-ph/0506510) found formation-time dependence incompatible with standard excursion sets.
- **Profiles.** NFW (arXiv:astro-ph/9508025; arXiv:astro-ph/9611107) proposed a universal profile; outer-profile departures tied to accretion rate (arXiv:1401.1216) and physical concentration models (arXiv:1809.07326) followed; a 2025 quasilinear theory claims to derive the NFW form from collisionless relaxation (arXiv:2506.02104).
- **Halo model.** Seljak (arXiv:astro-ph/0001493), Ma & Fry (arXiv:astro-ph/0003343) and Peacock & Smith (arXiv:astro-ph/0005010) in 2000; review by Cooray & Sheth 2002 (arXiv:astro-ph/0206508); halofit (arXiv:astro-ph/0207664) and its revision (arXiv:1208.2701); HMcode (arXiv:1505.07833) and HMcode-2020 (arXiv:2009.01858); beyond-linear halo bias (arXiv:2011.08858) and the hybrid EFT halo model CHEFT (arXiv:2607.09571); pedagogical review in 2023 (arXiv:2303.08752).
- **Wave dark matter.** Hu, Barkana & Gruzinov proposed ultra-light scalar dark matter whose "wave properties ... stabilize gravitational collapse providing halo cores and sharply suppressing small-scale linear power" (arXiv:astro-ph/0003365) [src: abstract] (the elision stands for "of the dark matter"); in 2014 Schive, Chiueh & Broadhurst "achieve the first cosmological simulations of this quantum state at unprecedentedly high resolution capable of resolving dwarf galaxies", with "gravitationally self-bound solitonic cores inside every galaxy" (arXiv:1406.6586) [src: abstract], and the core–halo relation followed (arXiv:1407.7762); the relation's dispersion was shown in 2021 (arXiv:2110.11882) and in 2022 the concentration scatter was found to produce a dispersion that "can explain the results obtained from cosmological simulations" (arXiv:2208.06562) [src: abstract].
- **Baryons.** From OWLS, van Daalen et al. 2011 concluded that "baryons, and particularly AGN feedback, cannot be ignored in theoretical power spectra for k>0.3 h/Mpc" (arXiv:1104.1174) [src: abstract]; models followed as halo-model parameters (arXiv:1505.07833; arXiv:2009.01858), baryonification (arXiv:1510.06034) and baryon-fraction relations (arXiv:1906.00968; arXiv:2305.09710). Since 2024, analyses with kSZ data report feedback stronger than simulations predict: Bigwood et al. (DES Y3 lensing and ACT kSZ) "a mean feedback scenario that is more extreme than the predictions from most hydrodynamical simulations" (arXiv:2404.06098) [src: abstract]; Kovač et al. (ACT kSZ and eROSITA gas fractions) "a feedback model that is stronger than what is assumed in most hydrodynamical simulations" (arXiv:2507.07991) [src: abstract]; Siegel et al. (eROSITA and kSZ) a suppression "stronger than predicted by the fiducial models of recent hydrodynamical simulation suites, including FLAMINGO and BAHAMAS" (arXiv:2512.02954) [src: abstract].

## Not verified
<!-- key: not-verified -->

- The mass-function and bias formulas of Sheth & Tormen 1999 in their own numbering (arXiv:astro-ph/9901122, Sect. 3) were not read; the forms given here are those of arXiv:astro-ph/9907024 and arXiv:2303.08752.
- Hu et al. (2000)'s half-power scale is reproduced in arXiv:2101.11735, Eq. 20, and belongs to `thcosmo-dark-matter-models`; it was not read in arXiv:astro-ph/0003365 itself.
