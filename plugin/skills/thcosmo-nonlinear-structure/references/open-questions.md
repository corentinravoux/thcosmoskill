# Open questions in non-linear structure

Scope: live debates, unresolved calculations, what next data or calculations will decide, forecasts (labelled), and misconceptions and stale claims with the paper that corrects each.

Snapshot: 2026-12-08

## How strong is baryonic feedback?
<!-- key: how-strong-is-baryonic-feedback -->

- **Side 1, simulations calibrated on gas fractions:** "The HSC-XXL gas mass fractions, which the fiducial simulations were calibrated to reproduce", "prefer more moderate power suppression than the kSZ and eROSITA data: $5 \pm 4\%$ at $k=1~h~\mathrm{Mpc}^{-1}$" (arXiv:2512.02954) [src: abstract, inline].
- **Side 2, kSZ and eROSITA:** the joint eROSITA and kSZ baryonification model gives "$10 \pm 2\%$ at $k=1~h~\mathrm{Mpc}^{-1}$", with gas profiles "more extended" and suppression "stronger than predicted by the fiducial models of recent hydrodynamical simulation suites, including FLAMINGO and BAHAMAS" (arXiv:2512.02954) [src: abstract, inline]; Kovač et al. find ACT kSZ "consistent with the gas fractions from eROSITA, both suggesting a feedback model that is stronger than what is assumed in most hydrodynamical simulations", and "suspect these discrepancies", with pre-eROSITA gas fractions, "to be due to selection bias in the pre-eROSITA sample, or differences in halo mass estimation between the two data sets" (arXiv:2507.07991) [src: abstract, inline]; Bigwood et al. "constrain a mean feedback scenario that is more extreme than the predictions from most hydrodynamical simulations" from DES Y3 lensing and ACT kSZ (arXiv:2404.06098) [src: abstract, inline].
- **Link to $S_8$:** Amon & Efstathiou "argue that these observations can be reconciled with the Planck ΛCDM cosmology if the matter power spectrum is suppressed more strongly on non-linear scales than assumed in analyses of weak galaxy lensing", the suppression attributable "to new properties of the dark matter that affect non-linear scales, or to a response of the matter fluctuations to baryonic feedback processes that are stronger than expected from recent cosmological simulations" (arXiv:2206.11794) [src: abstract]. The size of the $S_8$ tension is in cosmoskill `cosmo-tensions-anomalies`.
- **What decides it:** Amon & Efstathiou state that their explanation "can be tested using measurements of the amplitude of the matter fluctuation spectrum on linear scales, in particular via high precision redshift space distortion measurements from forthcoming galaxy and quasar redshift surveys" (arXiv:2206.11794) [src: abstract]; Siegel et al. "demonstrate a framework for next-generation surveys: calibrating feedback models with multi-wavelength gas observables" with a simulated LSST Year 1 analysis (**forecast**) (arXiv:2512.02954) [src: abstract].

## Universality of the halo mass function
<!-- key: universality-of-the-halo-mass-function -->

- **Non-universal:** "the mass function cannot be represented by a universal fitting function at this level of accuracy" (arXiv:0803.2706) [src: abstract].
- **Universal for virial haloes:** Despali et al. find that, "when expressed in term of the rescaled variable nu", the virial mass function is "nearly universal as a function of redshift and cosmology" and show "how the departures from universality associated with other halo definitions can be derived by combining the universality of the virial definition with the expected shape of the density profile of halos" (arXiv:1507.05627) [src: abstract].
- **Modelled non-universality:** Evolution Mapping III ties it to "the recent history of structure formation and the local shape of the linear matter power spectrum" (arXiv:2511.16730) [src: abstract]. `[der]` The question is now less whether the mass function is universal than which halo definition and which variables make it closest to universal.

## Does the halo model need to be fixed, or replaced in the transition region?
<!-- key: does-the-halo-model-need-to-be-fixed-or -->

- Mead & Verde find that "the under-prediction of power in the transition region between the two- and one-halo terms, which typically plagues halo-model calculations, is almost completely eliminated when including the full non-linear halo bias", measured "using data from $N$-body simulations" (arXiv:2011.08858) [src: abstract]; CHEFT replaces the linear two-halo term by a hybrid-EFT expansion with simulation-measured, mass-dependent bias (arXiv:2607.09571) [src: abstract]. Both depend on simulations for the halo power spectrum, for which "no fitting function exists in the literature" (arXiv:2303.08752) [src: Sect. 3.4]. Open: an analytical, simulation-free description of non-linear halo bias at the transition scale; none was found in this run.

## Is the N-body solution the Vlasov–Poisson solution?
<!-- key: is-the-n-body-solution-the-vlasov-poisson -->

- "there is no formal proof of the convergence" (arXiv:2112.05165) [src: Sect. 8.6]; Baushev (2015) argues N-body results could converge "to the wrong solution", as cited in the same section; the review concludes that "there is strong evidence that the N-body solution is correct as long as the softening is appropriately chosen and is of the order of the local mean inter-particle separation", while noting that "modern large-scale simulations typically use much smaller values" [src: Sect. 8.6, last paragraph]. An important test "would be to compare the N-body results against those of simulations adopting other discretisation techniques. However, this has not yet been fully achieved in the highly nonlinear regime, since the alternative techniques are much more computationally expensive" [src: Sect. 8.6, fifth paragraph]. Recent steps beyond shell crossing: post-collapse perturbation theory in three dimensions (arXiv:2509.18971) and a phase-space perturbation theory "that does not rely on any truncation of the momentum-cumulant hierarchy" (arXiv:2512.07396) [src: abstract].

## Origin of the universal density profile
<!-- key: origin-of-the-universal-density-profile -->

- Banik & Bhattacharjee state that they "demonstrate for the first time how the Navarro-Frenk-White (NFW) profile emerges as a quasi-steady state of collisionless relaxation"; the inner slope $\gamma\approx 1$ this requires "is possible in the quasilinear framework only if" the pre-assembled halo harbours "an $r^{-γ_{\mathrm{P}}}$ profile with $γ_{\mathrm{P}} \gtrsim 0.5$", time-correlated fluctuations, and an initial $\gamma$ below 1, "implying that the $r^{-1}$ cusp is a neutral equilibrium" (arXiv:2506.02104) [src: abstract, inline]. In idealised collapse, Colombi (2020) showed that N-body and phase-space tessellations "both predict a steep power law density profiles"; the review adds that "After an initial period of collapse, discreteness noise and perturbations of physical origin, such as mergers, drive the system towards an NFW-like profile (Syer and White, 1998; Ishiyama, 2014; Ogiya et al., 2016; Angulo et al., 2017; Ogiya and Hahn, 2018)" (arXiv:2112.05165) [src: Sect. 8.6, seventh paragraph]. No reply to arXiv:2506.02104 was found in this run.

## Wave dark matter: the core–halo relation and the mass bound
<!-- key: wave-dark-matter-the-core-halo-relation-and-the -->

- The single power-law relation of Schive et al. (arXiv:1407.7762) against the dispersion of Chan et al. (arXiv:2110.11882) and the concentration-dependent relations of Taruya & Saga (arXiv:2208.06562); with self-interactions the relations "are not universal" (arXiv:2512.07020) [src: abstract, inline]. For eight Milky Way dwarf spheroidals, Wardana et al. find "a narrower low-mass window $\log_{10}(m_ψ/\mathrm{eV}) = -21.81^{+0.39}_{-0.26}$" that "becomes prominent only when core--halo diversity is taken into account, which highlights the sensitivity of the inferred fuzzy dark matter particle mass constraints to our understanding of the core--halo relation" (arXiv:2603.07175) [src: abstract, inline], while ultra-faint-dwarf heating gives $m > 8 \times 10^{-18}\,\mathrm{eV}$ at 95 % confidence "if the recently discovered system Ursa Major III/UNIONS I is a galaxy" (arXiv:2509.02781) [src: abstract, inline].
- `[der]` The two analyses use different systems and different physics (core structure against heating), so they do not test the same assumption.
- The halo and subhalo abundance in wave dark matter: "The halo/subhalo abundance is suppressed at small masses, but the precise prediction from numerical wave simulations remains to be determined" (arXiv:2101.11735) [src: abstract].

## Stale claims and misconceptions
<!-- key: stale-claims-and-misconceptions -->

- **"Baryons raise the small-scale power through cooling."** Van Daalen et al. 2011 call this "the naive view": cooling "is the dominant effect only for k>70 h/Mpc", while their simulation with AGN feedback "predicts a decrease in power relative to a dark matter only simulation ranging, at z=0, from 1% at k~0.3 h/Mpc to 10% at k~1 h/Mpc and to 30% at k~10 h/Mpc" (arXiv:1104.1174) [src: abstract, inline].
- **"The halo mass function is universal in ν."** Not at the 5 % level for fixed-overdensity definitions (arXiv:0803.2706) [src: abstract]; closer for virial definitions (arXiv:1507.05627) [src: abstract].
- **"The peak-background split gives the bias of any mass function to percent accuracy."** Disputed for massive haloes (arXiv:0906.1314) [src: abstract].
- **"Halo clustering depends on mass only."** Contradicted by the formation-time dependence of Gao et al. (arXiv:astro-ph/0506510) [src: abstract].
- **"Using the non-linear matter spectrum in the two-halo term improves the halo model."** For galaxies it "provides a better approximation at quasi-linear ($k\simeq 0.1\,h\mathrm{Mpc}^{-1}$) scales", but "using the non-linear matter spectrum can be extremely wrong at small scales" (arXiv:2303.08752) [src: Sect. 3.4, paragraph after Eq. 44].
- **"HMcode or halofit predict galaxy or gas spectra."** Both "cannot be used to predict any spectra other than that of matter" (arXiv:2303.08752) [src: Sects. 3.7.1–3.7.2].
- **"Smaller softening is always better."** Angulo & Hahn report "consensus that force softening slightly smaller than what has been traditionally adopted is preferred to improve convergence at a fixed computational cost", but also "a few examples of problems originating from too small softening lengths": "the case of artificial fragmentation in warm dark matter and first halos" and "the simulation of two cold fluids with different initial power spectra" (arXiv:2112.05165) [src: Sect. 8.2, paragraph beginning "In summary"].
- **"The FDM core is a static soliton with a tight core–halo relation."** Hui's review: "Detailed studies of simulations suggest the core of a fuzzy dark matter halo is not an exact soliton. Veltmaat, Niemeyer & Schwabe (2018) pointed out that the core object has persistent oscillations, and Schive, Chiueh & Broadhurst (2020) demonstrated that it random walks" (arXiv:2101.11735) [src: Sect. 4.5, paragraph after Fig. 3]; and the relation has a dispersion growing with mass (arXiv:2110.11882) [src: abstract].

## Not verified
<!-- key: not-verified -->

- No reply to the quasilinear-relaxation derivation of the NFW profile (arXiv:2506.02104) was searched for beyond the date-sorted search of this run.
