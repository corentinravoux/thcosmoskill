# Models of non-linear structure

Scope: model cards for collapse-based mass-function models, density-profile families, halo-model variants and calibrated fits to the non-linear matter power spectrum, the wave dark-matter halo (soliton core and envelope), and parameterisations of baryonic feedback on the matter power spectrum.

Snapshot: 2026-12-08

Snapshot of model statuses: 2026-12-08. Most cards here are models of the non-linear mapping, not of new physics: their "observational status" is their accuracy against N-body or hydrodynamical simulations, as the cited paper states it. Dark-matter candidates and their linear signatures are in `thcosmo-dark-matter-models`; simulation suites and emulators in cosmoskill `cosmo-simulations-mocks`.

## Mass-function models
<!-- key: mass-function-models -->

### Press–Schechter and the constant-barrier excursion set
<!-- key: press-schechter-and-the-constant-barrier -->
- **Defining equations:** first crossing of a constant barrier set by spherical collapse; Bond et al. (1991), as written by Sheth, Mo & Tormen: $\nu\,f(\nu)=2\left({\nu^{2}\over 2\pi}\right)^{1/2}\ \exp\left(-{\nu^{2}\over 2}\right).$ (arXiv:astro-ph/9907024) [src: Sect. 2.1, Eq. 2], with $\nu=\delta_{\rm sc}(z)/\sigma(m)$ [src: text after Eq. 1].
- **Parameters:** none beyond $\delta_{\rm sc}(z)$ and $\sigma(m)$: "the effects of the background cosmology and power spectrum shape can be neatly separated" (arXiv:astro-ph/9907024) [src: Sect. 2.1, text after Eq. 2].
- **Predictions:** a universal multiplicity function in $\nu$, normalised so that all mass is in haloes (arXiv:2303.08752) [src: Table 1, row Press & Schechter].
- **Consistency:** "While the predicted mass function is reasonably accurate at the high mass end, it has more low mass objects than are seen in simulations of hierarchical clustering" (arXiv:astro-ph/9907024) [src: abstract]; Maggiore & Riotto note that in the usual formulation the absorbing-barrier condition "is just postulated" and that top-hat smoothing makes the walk non-Markovian (arXiv:0903.1249) [src: abstract].
- **Observational status:** `[der]` superseded as a fit to simulations: the GIF simulations "have more massive haloes and fewer intermediate and small mass haloes than predicted by equation (2)" (arXiv:astro-ph/9907024) [src: Sect. 4.1, text after Eq. 6].
- **Status date:** 2026-12-08

### Sheth–Tormen and the ellipsoidal-collapse moving barrier
<!-- key: sheth-tormen-and-the-ellipsoidal-collapse -->
- **Defining equations:** $\nu\,f(\nu)=2A\,\left(1+{1\over\nu^{\prime}{{}^{2q}}}\right)\ \left({\nu^{\prime}{{}^{2}}\over 2\pi}\right)^{1/2}\,\exp\left(-{\nu^{\prime}{{}^{2}}\over 2}\right),$ with $\nu^{\prime}=\sqrt{a}\,\nu$ (arXiv:astro-ph/9907024) [src: Sect. 4.1, Eq. 6]; barrier $B_{\rm GIF}(\sigma,z)=\sqrt{a}\,\delta_{\rm sc}(z)\,\left(1+b\left[{\sigma^{2}\over a\,\sigma^{2}_{*}(z)}\right]^{c}\right),$ [src: Eq. 7].
- **Parameters:** $a=0.707$, $q=0.3$, $A\approx 0.322$ from normalisation (arXiv:astro-ph/9907024) [src: Sect. 4.1, text after Eq. 6]; $b=0.5$, $c=0.6$ [src: text after Eq. 7]. HMcode-2020 writes the same mass function as $F(\nu)\mathrm{d}\nu=A\left[1+\frac{1}{(q\nu^{2})^{p}}\right]\mathrm{e}^{-q\nu^{2}/2}\;\mathrm{d}\nu\ ,$ with "Standard values are $p=0.3$, $q=0.707$, which gives $A\simeq 0.216$" (arXiv:2009.01858) [src: Sect. 4.4, Eq. 18 and text after].
  - `[der]` Check which function each paper's $A$ normalises before copying $A$ from one to the other.
- **Predictions:** large-scale bias from the moving barrier, Eq. 8 of arXiv:astro-ph/9907024 (see `formalism.md`), which "produces an upturn at the low mass end that is similar to the one seen in Jing's simulations" [src: Sect. 4.2, text after Eq. 8].
- **Consistency:** "To some extent, the value of a is determined by how the haloes were identified in the simulations"; "The value a=0.707 is that associated with a link-length which is 0.2 times the mean interparticle separation" (arXiv:astro-ph/9907024) [src: Sect. 4.1, text after Eq. 7]. Asgari et al. list Sheth & Tormen (1999) as SO, virial, normalised (arXiv:2303.08752) [src: Table 1].
- **Observational status:** against the GIF simulations, "the peak background split formula and the moving barrier prediction are both in good agreement with the simulations" over the range of $\delta_{\rm sc}/\sigma$ they span (arXiv:astro-ph/9907024) [src: Sect. 4.2, last paragraph]; at the 5 % level the mass function is not universal (next card).
- **Status date:** 2026-12-08

### Calibrated, non-universal mass functions (Tinker et al. 2008 and successors)
<!-- key: calibrated-non-universal-mass-functions-tinker -->
- **Defining equations:** fitting functions in $\sigma$ for haloes "identified as isolated density peaks", with "masses ... measured within a series of radii enclosing specific overdensities" (arXiv:0803.2706) [src: abstract]; the elision stands for "are".
- **Parameters:** fitted per overdensity and redshift; for $\Delta_{\mathrm{h}}=200$ the "Principle result is unnormalised and has redshift-dependent (non-universal) parameters" (spelling as printed) (arXiv:2303.08752) [src: Table 1, inline, row Tinker et al. 2008].
- **Predictions:** calibration "at z=0 for virial masses in the range 10^{11} Msol/h < M < 10^{15} Msol/h, to <~ 5%" (arXiv:0803.2706) [src: abstract].
- **Consistency:** "our main finding is that the mass function cannot be represented by a universal fitting function at this level of accuracy. The amplitude of the "universal" function decreases monotonically by ~20-50%, depending on the mass definition, from z=0 to 2.5" (arXiv:0803.2706) [src: abstract]; reply: Despali et al. "notice that, when expressed in term of the rescaled variable nu, the mass functionfor virial haloes is a nearly universal as a function of redshift and cosmology, while this is clearly not the case for the other overdensities we considered" (as printed) (arXiv:1507.05627) [src: abstract].
- **Observational status:** a 2025 recipe, Evolution Mapping III, parametrises "the non-universality of the HMF in terms of the recent history of structure formation and the local shape of the linear matter power spectrum"; for $\Delta=200$ "the calibrated fitting function achieves per cent-level accuracy across a wide range of masses, redshifts, and structure formation histories" (arXiv:2511.16730) [src: abstract].
- **Status date:** 2026-12-08

## Density-profile families
<!-- key: density-profile-families -->

### Navarro–Frenk–White (NFW)
<!-- key: navarro-frenk-white-nfw -->
- **Defining equations:** the profile of Navarro, Frenk & White (1997; arXiv:astro-ph/9611107), as written by Asgari et al., $\rho(r)=\frac{\rho_{\mathrm{s}}}{r/r_{\mathrm{s}}(1+r/r_{\mathrm{s}})^{2}}\ ,$ (arXiv:2303.08752) [src: Sect. 3.5, Eq. 45 and text before].
- **Parameters:** mass and concentration $c=r_{\mathrm{h}}/r_{\mathrm{s}}$ (arXiv:2303.08752) [src: Sect. 3.5, inline, text after Table 2]; "In any particular cosmology the two scale parameters of the fit, the halo mass and its characteristic density, are strongly correlated" (arXiv:astro-ph/9611107) [src: abstract].
- **Predictions:** one shape "independent of halo mass, of initial density fluctuation spectrum, and of the values of the cosmological parameters", and "The characteristic density of an equilibrium halo is proportional to the density of the universe at the time it was assembled" (arXiv:astro-ph/9611107) [src: abstract].
- **Consistency:** inner slope: "Applying these criteria to a galaxy-sized ΛCDM halo", Power et al. find "that the spherically-averaged density profile becomes progressively shallower from the virial radius inwards, reaching a logarithmic slope shallower than -1.2 at the innermost resolved point, $r \sim 0.005 r_{200}$, with little evidence for convergence to a power-law behaviour in the inner regions" (arXiv:astro-ph/0201544) [src: abstract, inline]. Outer profile: "the median and mean profiles of halo samples of a given peak height exhibit significant deviations from the universal analytic profiles discussed previously in the literature, such as the Navarro-Frenk-White and Einasto profiles, at radii r > 0.5 R200m" (arXiv:1401.1216) [src: abstract, inline]. Origin: Banik & Bhattacharjee develop "a self-consistent quasilinear theory in action-angle space for the collisionless relaxation" and state: "We demonstrate for the first time how the Navarro-Frenk-White (NFW) profile emerges as a quasi-steady state of collisionless relaxation" (arXiv:2506.02104) [src: abstract, inline]; their $\gamma\approx 1$ cusp requires three listed conditions, among them fluctuations "correlated in time (red noise)" [src: abstract, inline].
- **Observational status:** not assessed in this run; in the halo model it is judged through the accuracy of the matter power spectrum (halo-model cards).
- **Status date:** 2026-12-08

### Einasto and outer-profile extensions
<!-- key: einasto-and-outer-profile-extensions -->
- **Defining equations:** as printed by Asgari et al., $\rho(r)=\rho_{\rm s}{\rm exp}\left(-\frac{2}{\alpha}\left[\frac{r}{r_{\rm s}}-1\right]^{\alpha}\right)\ ,$ (arXiv:2303.08752) [src: Sect. 3.5, Eq. 47], a printed slip (see `formalism.md`, Halo density profiles); Ludlow et al. 2016 print it as $\ln\biggr(\frac{\rho_{\rm E}(r)}{\rho_{-2}}\biggl)=-\frac{2}{\alpha}\biggr[\biggr(\frac{r}{r_{-2}}\biggl)^{\alpha}-1\biggl].$ (arXiv:1601.02624) [src: Sect. 1, Eq. 2].
- **Parameters:** $r_{\rm s}$, $\rho_{\rm s}$ and the "'shape' parameter, $\alpha$" [src: text after Eq. 47].
- **Predictions:** Ludlow et al. "find that the mass profiles of CDM and WDM halos are self-similar and well approximated by the Einasto profile" (arXiv:1601.02624) [src: abstract].
- **Consistency:** Diemer & Kravtsov "propose a new fitting formula that describes the median and mean profiles of halo samples selected by their peak height or mass accretion rate with accuracy < 10% at all radii, redshifts and masses we studied"; "The steepest slope of the profiles occurs at r ~ R200m, and its absolute value increases with increasing peak height or mass accretion rate, reaching slopes of -4 and steeper" (arXiv:1401.1216) [src: abstract].
- **Observational status:** Diemer & Kravtsov state that "the steepening of the outer profile should be detectable in future weak-lensing analyses of massive clusters" (arXiv:1401.1216) [src: abstract]; measurements are in cosmoskill `cosmo-clusters`.
- **Status date:** 2026-12-08

### Concentration–mass relations from physical models
<!-- key: concentration-mass-relations-from-physical -->
- **Defining equations:** Diemer & Joyce "derive an analytical expression for the c-M relation that is valid under the assumption of pseudo-evolution, i.e., assuming that the density profiles of halos are static in physical coordinates while the definition of their boundary evolves" (arXiv:1809.07326) [src: abstract]; HMcode-2020 takes "our halo mass–concentration relation to be that of Bullock et al. (2001)", $c(M,z)=B\left[\frac{1+z_{\mathrm{f}}(M,z)}{1+z}\right]\ ,$ with $\frac{g(z_{\mathrm{f}})}{g(z)}\sigma_{\mathrm{cc}}(\gamma M,z)=\delta_{\mathrm{c}}(z)\ .$ (arXiv:2009.01858) [src: Sect. 4.4, Eqs. 20–21]; "$\gamma=0.01$ is taken, exactly as in Bullock et al. (2001), even though it is strange for the concentration to be determined when such a small fraction of the mass has accumulated" [src: text after Eq. 21].
- **Parameters:** peak height, effective slope $n_{\rm eff}$ and "the effective exponent of linear growth, $α_{\rm eff}$" in Diemer & Joyce (arXiv:1809.07326) [src: abstract]; $B$ and $\gamma$ in the Bullock et al. form used by HMcode (arXiv:2009.01858) [src: Sect. 4.4].
- **Predictions:** the Diemer & Joyce model "matches simulated concentrations in both scale-free models and LambdaCDM to 5% accuracy with very few exceptions" (arXiv:1809.07326) [src: abstract]; for WDM, "the WDM c(M,z) relation is non-monotonic: concentrations peak at a mass scale dictated by the truncation scale" (arXiv:1601.02624) [src: abstract].
- **Consistency:** relations "will depend on the halo definition, as well as the details of precisely how the concentration was inferred from the measured halo sample" (arXiv:2303.08752) [src: Sect. 3.5, text after Table 2].
- **Observational status:** calibrated on simulations only; no observational verdict read in this run.
- **Status date:** 2026-12-08

## Halo-model variants
<!-- key: halo-model-variants -->

### Standard halo model
<!-- key: standard-halo-model -->
- **Defining equations:** one- and two-halo terms, Eqs. 13 and 18 of arXiv:2303.08752 (see `formalism.md`); for matter, Eqs. 34–35 with the consistency conditions Eqs. 32–33.
- **Parameters:** mass function, linear bias, profile, concentration and halo definition; the choice of halo boundary "must be consistent when using collections of simulation-calibrated ingredients within a halo model" (arXiv:2303.08752) [src: Sect. 3, first paragraph].
- **Predictions:** matter, tracer and cross spectra; "Through analytical calculations of spherical collapse in exotic cosmologies, the halo model also provides predictions for non-linear clustering in beyond-ΛCDM models" (arXiv:2303.08752) [src: abstract].
- **Consistency:** "it has long been recognised that the accuracy of the halo model prediction is poor compared to what is required by contemporary lensing data" (arXiv:2303.08752) [src: Sect. 3.7]; Asgari et al., crediting Mead & Verde 2021 (arXiv:2011.08858): "As shown by Mead & Verde (2021), the lack of beyond-linear bias is mainly responsible for the poor performance of the standard halo model in the transition region between the two- and one-halo terms" (arXiv:2303.08752) [src: Sect. 3.4, first paragraph]. HMcode-2020 states, citing Smith et al. (2003), that "as a consequence of mass and momentum conservation, the one-halo term should grow as $P_{1\mathrm{H}}(k)\propto k^{4}$ at large scales, rather than being constant" (arXiv:2009.01858) [src: Sect. 4.3, inline, first paragraph].
- **Observational status:** used to model tracers in many analyses; its standalone accuracy for matter motivates the calibrated variants below.
- **Status date:** 2026-12-08

### HMcode (augmented halo model)
<!-- key: hmcode-augmented-halo-model -->
- **Defining equations:** the vanilla halo model with fitted modifications, among them the large-scale one-halo damping $P^{1\mathrm{H}}_{\mathrm{mm}}(k,z)\to P^{1\mathrm{H}}_{\mathrm{mm}}(k,z)\times\frac{(k/k_{*})^{4}}{1+(k/k_{*})^{4}}\ ,$ which the authors call "the ad-hoc modification" (arXiv:2009.01858) [src: Sect. 4.3, Eq. 17 and text before], and the "halo bloating" profile $\rho_{\mathrm{c}}(M,r)\propto\frac{1}{r/(\nu^{\eta}r_{\mathrm{s}})[1+r/(\nu^{\eta}r_{\mathrm{s}})]^{2}}\ ,$ [src: Sect. 4.4, Eq. 19].
- **Parameters:** fitted parameters including $k_{*}$, $\eta$ and $B$ (arXiv:2009.01858) [src: Sects. 4.3–4.4]; $\delta_{\mathrm{c}}(z)$ and $\Delta_{\mathrm{v}}(z)$ from the fitting formulae of Mead (2017) [src: Sect. 4.4], who provides "fitting functions for the linear-collapse threshold ($δ_\mathrm{c}$) and virialized overdensity ($Δ_\mathrm{v}$) that are valid for a wide range of dark energy models" (arXiv:1606.05345) [src: abstract].
- **Predictions:** "an RMS error of 2.5 per cent across a range of cosmologies, scales $k < 10\,h\mathrm{Mpc}^{-1}$, and redshifts $z<2$. The error rarely exceeds 5 per cent and never exceeds 16 per cent. The worst-case errors occur at $z\simeq2$, or for cosmologies with unusual dark-energy equations of state" (arXiv:2009.01858) [src: abstract, inline]; the 2015 version: "For a variety of ΛCDM and wCDM models the halo-model power is accurate to $\simeq 5$ per cent for $k\leq 10h\,\mathrm{Mpc}$ and $z\leq 2$" (unit as printed in the arXiv listing abstract; the paper's own abstract prints $h\,\mathrm{Mpc}^{-1}$) (arXiv:1505.07833) [src: abstract, inline].
- **Consistency:** the tweaks "ensure that the model pertains to a population of 'effective haloes' the physical reality of which should not be taken too seriously", and "hmcode cannot be used to predict any spectra other than that of matter" (arXiv:2303.08752) [src: Sect. 3.7.2].
- **Observational status:** a fit to gravity-only simulations; its baryon extension is in the last section of this file.
- **Status date:** 2026-12-08

### halofit
<!-- key: halofit -->
- **Defining equations:** "a halo-model-inspired fitting function with $\sim 30$ free parameters that was fitted to N-body simulation data", "broken down as the sum of a 'quasi-linear' and 'halo' term", parameterised "in terms of $\sigma(R)$ (and its derivatives)" (arXiv:2303.08752) [src: Sect. 3.7.1, inline]; Smith et al. found that, "when transformed under the self-similarity scaling, the scale-free spectra define a nonlinear locus that is clearly shallower than would be required under stable clustering" (arXiv:astro-ph/0207664) [src: abstract, inline].
- **Parameters:** fitted coefficients; revised by Takahashi et al. with "16 cosmological models around the Wilkinson Microwave Anisotropy Probe (WMAP) best-fit cosmological parameters (1, 3, 5, and 7 year results), including dark energy models with a constant equation of state" (arXiv:1208.2701) [src: abstract].
- **Predictions:** the revised formula gives "5% precision for $k\leq1 h$ Mpc$^{-1}$ at $0 \leq z \leq 10$ and 10% for $1 \leq k\leq 10 h$ Mpc$^{-1} $ at $0 \leq z \leq 3$" (arXiv:1208.2701) [src: abstract].
- **Consistency:** "Note well that halofit cannot be used to predict any spectra other than that of matter" (arXiv:2303.08752) [src: Sect. 3.7.1].
- **Observational status:** a fit to N-body simulations; no observational verdict applies.
- **Status date:** 2026-12-08

### Halo models with beyond-linear halo bias (Mead & Verde; CHEFT)
<!-- key: halo-models-with-beyond-linear-halo-bias-mead -->
- **Defining equations:** "a corrective term that is added to the usual two-halo term", measured "using data from $N$-body simulations" (Mead & Verde, arXiv:2011.08858) [src: abstract], the $\beta^{\mathrm{nl}}$ of Eq. 17 of arXiv:2303.08752; in CHEFT, "the power-spectrum templates of the HEFT operator expansion are measured from simulations where 1-halo contributions are removed by collapsing particles to their halo centres. The halo-halo power spectrum is then expressed as a sum over bias operators, with mass-dependent bias parameters deduced from simulation using the probabilistic bias approach" (arXiv:2607.09571) [src: abstract].
- **Parameters:** CHEFT "provides a predictive model in which there are no free bias parameters" (arXiv:2607.09571) [src: abstract].
- **Predictions:** the correction "can boost power in the two-halo term by a factor of $\sim2$ at scales $k\sim0.7\,h Mpc^{-1}$, with the exact magnitude of the boost determined by the specific pair of fields in the two-point function", and "the under-prediction of power in the transition region between the two- and one-halo terms, which typically plagues halo-model calculations, is almost completely eliminated when including the full non-linear halo bias" (arXiv:2011.08858) [src: abstract, inline]; "For the matter field", CHEFT "recovers the power spectrum to percent-level accuracy across the transition regime", and "For weighted tracers, the baseline model achieves accuracies of $\sim 5-10\%$ in power, which improves to the $\sim 3-5\%$ level when including an effective higher-derivative, Laplacian-like contribution in the bias expansion" (arXiv:2607.09571) [src: abstract, inline].
- **Consistency:** both rest on simulation-measured halo clustering, the halo power spectrum being one "for which no fitting function exists in the literature" (arXiv:2303.08752) [src: Sect. 3.4, text before Eq. 43].
- **Observational status:** method papers; no data verdict.
- **Status date:** 2026-12-08

## Wave dark-matter halo structure
<!-- key: wave-dark-matter-halo-structure -->

### Soliton core with a CDM-like envelope (fuzzy dark matter)
<!-- key: soliton-core-with-a-cdm-like-envelope-fuzzy -->
- **Defining equations:** the Schrödinger–Poisson system (Eqs. 1–2 of arXiv:1407.7762; Eqs. 12–13 of arXiv:2101.11735; see `formalism.md`); "The soliton density profile can be well fit by [39]" $\rho_{c}(x)=\frac{1.9~a^{-1}(m_{\psi}/10^{-23}~\rm eV)^{-2}(x_{c}/\rm kpc)^{-4}}{[1+9.1\times 10^{-2}(x/x_{c})^{2}]^{8}}~M_{\odot}\rm pc^{-3},$ "accurate to 2% in the range $0\leq x\lesssim 3\,x_{c}$", with $x_c$ "the radius at which the density drops to one-half its peak value" (Schive et al. 2014b, arXiv:1407.7762, crediting their Ref. [39], Schive, Chiueh & Broadhurst 2014, arXiv:1406.6586) [src: Eq. 3 and text before and after].
- **Parameters:** the boson mass, "only one free parameter" in the simulations of Schive et al. 2014a (arXiv:1406.6586) [src: abstract]; halo mass $M_h$ and scale factor $a$.
- **Predictions:** $M_{c}\propto a^{-1/2}M_{h}^{1/3}.$ (arXiv:1407.7762) [src: Eq. 4] and $M_{c}=\frac{1}{4}a^{-1/2}\left(\frac{\zeta(z)}{\zeta(0)}\right)^{1/6}\left(\frac{M_{h}}{M_{min,0}}\right)^{1/3}M_{min,0},$ [src: Eq. 6], with $M_{min,0}\sim 4.4\times 10^{7}m_{22}^{-3/2}~M_{\odot}$ where "we have taken $\alpha=1$ and typical values for the cosmological parameters" [src: text after Eq. 6]; core radius $r_{c}=1.6~m_{22}^{-1}a^{1/2}\left(\frac{\zeta(z)}{\zeta(0)}\right)^{-1/6}\left(\frac{M_{h}}{10^{9}~M_{\odot}}\right)^{-1/3}~\rm kpc.$ [src: Eq. 7]. Hui's review states that the relation "is well-tested only over a limited range of halo mass: $\sim 10^{9}-10^{11}{\,\rm M_{\odot}}$, because of the difficulty in simulating large boxes" (arXiv:2101.11735) [src: Sect. 4.5, footnote 22].
- **Consistency:** Chan et al. "find that there exists a sizeable dispersion in the core-halo mass relation that increases with halo mass", and that constraints "using a tight one-to-one core-halo mass relation should suffer from an additional uncertainty on the order of 50 % for halo masses $ \ge 10^9 (8 \times 10^{-23} eV/ (mc^2))^{3/2} M_\odot$"; they "suggest that tidal stripping may be one of the effects contributing to the scatter" (arXiv:2110.11882) [src: abstract, inline]. Taruya & Saga obtain relations "involving the factor dependent crucially on the halo concentration and cosmological parameters", and "the scatter in the C-M relation produces a sizable dispersion in the core-halo relations, and can explain the results obtained from cosmological simulations" (arXiv:2208.06562) [src: abstract, inline]. Hui's review states that "Detailed studies of simulations suggest the core of a fuzzy dark matter halo is not an exact soliton": "Veltmaat, Niemeyer & Schwabe (2018) pointed out that the core object has persistent oscillations, and Schive, Chiueh & Broadhurst (2020) demonstrated that it random walks" (arXiv:2101.11735) [src: Sect. 4.5, inline, paragraph after Fig. 3]. With self-interactions, "the scaling relations between core mass, size, and total energy are not universal but depend sensitively on the strength and sign of the self-interaction, as well as on the evolutionary stage of the halo" (arXiv:2512.07020) [src: abstract, inline].
- **Observational status:** comparing perturbative heating with full Schrödinger–Poisson simulations, May, Dalal & Kravtsov find that bounds from the perturbative method "are indeed conservative", and that "if the recently discovered system Ursa Major III/UNIONS I is a galaxy, the observed properties of this object strengthen the lower bound on the DM mass by over an order of magnitude, to $m > 8 \times 10^{-18}\,\mathrm{eV}$, at 95% confidence" (arXiv:2509.02781) [src: abstract, inline]. Wardana et al., with eight Milky Way dwarf spheroidals, find "two ranges of $m_ψ$ consistent with the observed kinematics", the low-mass window becoming "prominent only when core--halo diversity is taken into account" (arXiv:2603.07175) [src: abstract, inline]. Measured limits are in cosmoskill `cosmo-neutrinos-dark-matter`.
- **Status date:** 2026-12-08

## Baryonic-feedback parameterisations
<!-- key: baryonic-feedback-parameterisations -->

### HMcode-2020 baryonic feedback model
<!-- key: hmcode-2020-baryonic-feedback-model -->
- **Defining equations:** $f_{\mathrm{g}}(M)$ and $\tilde{W}(M,k)$ of Eqs. 24–25 of arXiv:2009.01858 (see `formalism.md`), with a lowered concentration amplitude $B$ and a central stellar term $f_{*}$ [src: Sect. 6.1].
- **Parameters:** "This six-parameter physical model includes gas expulsion by AGN feedback and encapsulates star formation"; "a single-parameter variant of this model, parametrized in terms of feedback strength" (arXiv:2009.01858) [src: abstract, inline], with $\theta=\log_{10}(T_{\mathrm{AGN}}/10^{7.8}\,\mathrm{K})$ fitted to the BAHAMAS simulations [src: Table 5 caption; Sect. 6.3, inline].
- **Predictions:** "By comparing this model to data from hydrodynamical simulations we demonstrate that the power spectrum response to feedback is matched at the $<1$ per cent level for $z<1$ and $k<20\,h\mathrm{Mpc}^{-1}$" (arXiv:2009.01858) [src: abstract, inline]; in the BAHAMAS comparison "baryonic feedback suppresses power, starting at $k\sim 0.1\,h\mathrm{Mpc}^{-1}$ with a maximum suppression effect of tens of per cent at $k\sim 7\,h\mathrm{Mpc}^{-1}$, which is followed by a sharp rise in power" [src: Fig. 5 caption, inline].
- **Consistency:** "It should be noted that this one-parameter model has no limit in which the 'gravity only' result is recovered", and "it is not possible to have a single-parameter model that works for both cosmo-owls and bahamas since we observe the opposite trend in the mass-concentration parameter B with $T_{\mathrm{AGN}}$ in each case" (arXiv:2009.01858) [src: Sect. 6.3].
- **Observational status:** see the baryonification card for data that prefer strong feedback.
- **Status date:** 2026-12-08

### Baryonic correction model (baryonification)
<!-- key: baryonic-correction-model-baryonification -->
- **Defining equations:** haloes made of "1- hot gas in hydrostatical equilibrium, 2- ejected gas from feedback processes, 3- central galaxy stars, and 4- adiabatically relaxed dark matter", whose altered profiles "allow to define a displacement field for particles in $N$-body simulations" (arXiv:1510.06034) [src: abstract]; the component-wise version (BFC), "introduced in Ref. Schneider et al. (2025)", "provides a self-consistent framework to model feedback effects for different observables" (arXiv:2507.07991) [src: abstract].
- **Parameters:** "the most crucial quantities are the mass fraction of ejected gas and its corresponding ejection radius. The former controls how strongly baryons suppress the power spectrum, while the latter provides a measure of the scale where baryonic effects become important" (arXiv:1510.06034) [src: abstract].
- **Predictions:** "A comparison with X-ray and Sunyaev-Zel'dovich cluster observations suggests that baryons suppress wave modes above $k\sim0.5$ h/Mpc with a maximum suppression of 10-25 percent around $k\sim 2$ h/Mpc" (arXiv:1510.06034) [src: abstract, inline].
- **Consistency:** Miller et al. find with IllustrisTNG that "Correctly reproducing the full suppression of the power spectrum requires accounting for matter redistribution (while enforcing mass conservation) beyond the virial radius of each halo" (arXiv:2511.10634) [src: abstract].
- **Observational status:** fitting ACT kSZ and eROSITA gas fractions, Kovač et al. find both data sets "suggesting a feedback model that is stronger than what is assumed in most hydrodynamical simulations", and a suppression "growing to 2-8 percent at $k=1\,h\,\mathrm{Mpc}^{-1}$, and to 20-25 percent at $k=5\,h\,\mathrm{Mpc}^{-1}$, consistent with strong-feedback hydrodynamical simulations" (arXiv:2507.07991) [src: abstract, inline]; Siegel et al. find "$10 \pm 2\%$ at $k=1~h~\mathrm{Mpc}^{-1}$" from the joint eROSITA and kSZ model, while "The HSC-XXL gas mass fractions, which the fiducial simulations were calibrated to reproduce, prefer more moderate power suppression than the kSZ and eROSITA data: $5 \pm 4\%$ at $k=1~h~\mathrm{Mpc}^{-1}$" (arXiv:2512.02954) [src: abstract, inline]. Measured values belong to cosmoskill `cosmo-weak-lensing` and `cosmo-cmb-lss-cross-correlations`.
- **Status date:** 2026-12-08

### Baryon-fraction parameterisations (van Daalen et al. 2020; SP(k))
<!-- key: baryon-fraction-parameterisations-van-daalen-et -->
- **Defining equations:** Eq. 5 of arXiv:1906.00968 (see `formalism.md`), in terms of the renormalised group baryon fraction of their Eq. 4.
- **Parameters:** $a$, $b$ and $c$ "facilitate a fit to the relative power spectra at fixed baryon fraction", with values in their Table 3 (arXiv:1906.00968) [src: Sect. 3.9, text after Eq. 5 and footnote 11].
- **Predictions:** "an empirical model capable of predicting the effect of galaxy formation on the matter power spectrum at z=0 to within 1% for k<1 h/Mpc, given only the mean baryon fraction in galaxy groups" (arXiv:1906.00968) [src: abstract, inline]; SP(k) shows "that the effects of baryons on the matter power spectrum can be understood at approaching the percent level in terms of the mean baryon fraction of haloes, at scales of up to $k \lesssim 10 \, h \, $Mpc$^{-1}$ and redshifts up to $z=3$", with "most of the effects" for forthcoming cosmic shear "driven by galaxy group-mass haloes ($M \sim 10^{13-14}$ M$_\odot$)" (arXiv:2305.09710) [src: abstract, inline].
- **Consistency:** "Beyond $k=1\,h\,\mathrm{Mpc}^{-1}$, however, this approximation fails" (arXiv:1906.00968) [src: Sect. 3.9, text after Eq. 5]; symbolic fits to four CAMELS sub-grid models give separate functions, each of which "can therefore be used to discriminate between these models when applied to real data" (arXiv:2506.08783) [src: abstract].
- **Observational status:** see the baryonification card.
- **Status date:** 2026-12-08
