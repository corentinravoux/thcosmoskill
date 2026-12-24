# Approximations in non-linear structure

Scope: the approximations the domain relies on, the regime in which a paper validates each and the error it quotes, how each fails, convention traps, numerical issues, and the referee checklist.

Snapshot: 2026-12-08

## Spherical top-hat collapse
<!-- key: spherical-top-hat-collapse -->

- **Assumes:** "an initially uniform perturbation remains uniform throughout its evolution"; collapse to "an infinite-density singularity" from spherical symmetry; for the virial overdensity, "If one takes the point of halo formation as given by the time the spherical-model would predict a singularity to form" (arXiv:2303.08752) [src: Sect. 6.2, text after Eq. 58; paragraph beginning "Of course, real perturbations"].
- **Validated:** gives $\delta_{\mathrm{c}}\simeq 1.686$ and $\Delta_{\mathrm{v}}\simeq 178$ in Einstein–de Sitter, with "some cosmology dependence" (arXiv:2303.08752) [src: Sect. 6.2]; the cosmology dependence of $\delta_{\mathrm{c}}$ "is often ignored in the conversion between ν and M", although "the general exponential form of the halo mass functions ... can make this weak dependence have a larger impact than one might first assume" [src: Sect. 3.2, last paragraph]; the elision stands for "(e.g., equation 41)".
- **Fails:** "real perturbations are not perfectly spherical, and even if they were, inhomogeneity in the true gravitational field would distort them from this idealised form. No perturbation will collapse to a singularity" (arXiv:2303.08752) [src: Sect. 6.2, paragraph beginning "Of course, real perturbations"]; with dark energy, "care must be taken with dark energy perturbations which can be important if its sound speed is smaller than speed of light (Batista, 2021; Batista et al., 2023)" [src: Sect. 6.2, last paragraph]. In the Hu–Sawicki $f(R)$ model, an extended spherical-collapse model with shear, vorticity and chameleon screening makes $\delta_c$ depend "on mass, redshift and $|f_{R0}|$", "Unlike the standard spherical collapse model" (arXiv:2611.16026) [src: abstract].
- **Cite:** Asgari et al. (arXiv:2303.08752); Mead (arXiv:1606.05345) for the dark-energy fitting functions; Bryan & Norman (arXiv:astro-ph/9710107) as the ΛCDM fit the review names.

## Ellipsoidal collapse and the moving barrier
<!-- key: ellipsoidal-collapse-and-the-moving-barrier -->

- **Assumes:** homogeneous ellipsoids in the Bond & Myers form, evolution set by the initial shear, virialisation when the third axis collapses, a freeze-out radius tuned to the spherical density contrast; the most probable ellipticity at $p=0$ to map $e$ onto mass (arXiv:astro-ph/9907024) [src: Sect. 2.2].
- **Validated:** Eq. 3 is a fit "For the range of e and p that are relevant for the results to follow"; "The results which follow are not very sensitive to the exact value of this freeze out radius"; the ellipsoidal parametrisation "represents a significant improvement on the spherical model on an object-by-object basis" (arXiv:astro-ph/9907024) [src: Sect. 2.2; abstract].
- **Fails:** the barrier that yields the GIF mass function has "the same functional form" as the ellipsoidal one, and "Except for the factor of a, the two barriers are virtually identical"; "To some extent, the value of a is determined by how the haloes were identified in the simulations" (arXiv:astro-ph/9907024) [src: Sect. 4.1, first and second paragraphs after Eq. 7].
- **Cite:** Sheth, Mo & Tormen (arXiv:astro-ph/9907024); Zentner's review (arXiv:astro-ph/0611454).

## Markovian random walks with a sharp-k filter
<!-- key: markovian-random-walks-with-a-sharp-k-filter -->

- **Assumes:** "independent, uncorrelated Brownian motion random walks" crossing a barrier (arXiv:astro-ph/9907024) [src: Sect. 2.1, text after Eq. 1].
- **Fails:** smoothing "with filters such as the top-hat filter in coordinate space (which is the only filter associated to a well defined halo mass)" makes the walk non-Markovian, adding "memory" terms (arXiv:0903.1249) [src: abstract]; accretion histories independent of environment are "a simplifying assumption, rather than a prediction of the theory" (arXiv:astro-ph/0611454) [src: abstract], and the formation-time dependence of clustering found by Gao et al. is "incompatible with the standard excursion set theory for structure growth" (arXiv:astro-ph/0506510) [src: abstract].
- **Cite:** Maggiore & Riotto (arXiv:0903.1249); Zentner (arXiv:astro-ph/0611454); Gao et al. (arXiv:astro-ph/0506510). Strongly non-Gaussian initial tails need large-deviation methods, "beyond the reach of perturbative approaches to primordial non-Gaussianity based on moment expansion" (arXiv:2607.16152) [src: abstract].

## Peak-background split
<!-- key: peak-background-split -->

- **Assumes:** "on the large scales discussed above, the peak background split should be a good approximation (e.g. Bardeen et al. 1986; Cole & Kaiser 1989)" (arXiv:astro-ph/9901122) [src: Sect. 2, second-to-last paragraph]; bias from the unconditional mass function, Eq. 42 of arXiv:2303.08752.
- **Validated:** with the GIF simulations, "the peak background split formula and the moving barrier prediction are both in good agreement with the simulations" over the range they span (arXiv:astro-ph/9907024) [src: Sect. 4.2, last paragraph].
- **Fails:** for haloes "significantly more massive than the characteristic mass M*", the peak-background-split $b_1$ "is 3-5% smaller than b_xi, which is 5% smaller than b_x" (arXiv:0906.1314) [src: abstract]; Asgari et al.: "The accuracy of the peak-background split has been disputed (Manera et al., 2010, e.g.,) and calibrated bias relations may therefore be preferred" (arXiv:2303.08752) [src: Sect. 3.3, last paragraph].
- **Cite:** Sheth & Tormen (arXiv:astro-ph/9901122); Manera et al. (arXiv:0906.1314).

## Linear, separable halo bias in the two-halo term
<!-- key: linear-separable-halo-bias-in-the-two-halo-term -->

- **Assumes:** $\beta^{\mathrm{nl}}=0$, so that "the 'standard' two-halo term at large scales for any tracer is always the linear power multiplied by some scaling (bias) factors" (arXiv:2303.08752) [src: Sect. 3.4, inline, first paragraph].
- **Fails:** in the transition region between one- and two-halo terms (arXiv:2303.08752, Sect. 3.4, citing Mead & Verde 2021); the non-linear halo bias "is fundamentally a non-separable function!" [src: Sect. 3.4, text after Eq. 44]. Replacing the linear by the non-linear matter spectrum in the two-halo term "is inconsistent with the halo-model ethos" and "can be extremely wrong at small scales" [src: Sect. 3.4, paragraphs after Eq. 44].
- **Cite:** Mead & Verde (arXiv:2011.08858); Asgari et al. (arXiv:2303.08752, Sect. 3.4).

## Spherical haloes, all mass in haloes, and the one-halo term on large scales
<!-- key: spherical-haloes-all-mass-in-haloes-and-the-one -->

- **Assumes:** everything "contained within haloes" with "a spherically symmetric profile" and properties "defined solely by its mass" (arXiv:2303.08752) [src: Sect. 2.1].
- **Fails:** "It remains an unsolved problem in cosmology to determine whether all mass in the Universe is bound in haloes of ever lower masses, although there are compelling theoretical arguments (Press & Schechter, 1974; Bond et al., 1991, e.g.,), and simulations suggest that this should be so (Angulo et al., 2017; Wang et al., 2020, e.g.,), at least for perfectly cold dark matter particles" (arXiv:2303.08752) [src: Sect. 5.1, first paragraph]; the constant large-scale one-halo term violates the $k^{4}$ limit, which HMcode-2020 imposes through an "ad-hoc modification" (arXiv:2009.01858) [src: Sect. 4.3, Eq. 17]; compensated profiles fix the one-halo limit but remove the linear two-halo limit (arXiv:2303.08752) [src: Sect. 5.5]. Exclusion must be added "by hand if using a simpler prescription for the two-halo term" [src: Sect. 5.6, second paragraph].
- **Cite:** Asgari et al. (arXiv:2303.08752, Sects. 5.1, 5.5–5.7); Smith et al. (arXiv:astro-ph/0207664) for the $k^{4}$ argument as cited in arXiv:2009.01858.

## N-body discretisation of Vlasov–Poisson
<!-- key: n-body-discretisation-of-vlasov-poisson -->

- **Assumes:** particles sample the distribution function and softened forces approximate the continuum; "If the goal is to model dark matter in the continuum limit", the divergent Green's function "drives an effective collision term resulting in two-body relaxation" (arXiv:2112.05165) [src: Sect. 8.2, text after Eq. 108].
- **Validated:** "there is strong evidence that the N-body solution is correct as long as the softening is appropriately chosen and is of the order of the local mean inter-particle separation" (arXiv:2112.05165) [src: Sect. 8.6, inline, last paragraph]; Power et al. (2003) "empirically showed that convergence to within $\sim 10\%$ can be achieved on scales larger than a region enclosing a number of particles whose two-body relaxation time was larger than the Hubble time" (arXiv:2112.05165) [src: Sect. 8.2, inline, paragraph beginning "Power et al. (2003)"].
- **Fails:** "modern large-scale simulations typically use much smaller values" of the softening than the inter-particle separation (arXiv:2112.05165) [src: Sect. 8.6, last paragraph]; spurious fragmentation in WDM and errors "in two-fluid simulations, such as baryon and dark matter, where discretisation errors lead to the incorrect evolution, even on extremely large scales due to small-scale coupling"; and "a pronounced starting redshift dependence of the small-scale power spectrum during the mildly non-linear evolution" [src: Sect. 8.6, third paragraph]; Baushev (2015) claims "N-body results might be strongly affected by discreteness noise, and overly strong phase-space diffusion, which could act as an attractor, thus showing convergence to the wrong solution" [src: Sect. 8.6, fourth paragraph].
- **Cite:** Angulo & Hahn (arXiv:2112.05165); Power et al. (arXiv:astro-ph/0201544); Wang & White (arXiv:astro-ph/0702575). Alternatives that avoid particle discretisation: post-collapse Lagrangian perturbation theory, whose authors "validate the PCPT predictions against high-resolution Vlasov-Poisson simulations" and find it "a robust framework for describing the early stages of post-collapse dynamics" (arXiv:2509.18971) [src: abstract]; a physics-informed network "for one-dimensional halo collapse" with "sub-percent errors on the residuals even after seven shell crossings" (arXiv:2512.11795) [src: abstract].

## Newtonian gravity in simulations
<!-- key: newtonian-gravity-in-simulations -->

- **Assumes:** weak-field, non-relativistic limit and sub-horizon scales; the Poisson equation "is however a priori invalid on super-horizon scales", and "If a simulation is initialised with density perturbations in the synchronous gauge and other quantities are interpreted in the Newtonian gauge, then the Poisson equation consistently links the two" (arXiv:2112.05165) [src: Sect. 2.3, text after Eq. 12].
- **Cite:** Angulo & Hahn (arXiv:2112.05165, Sects. 2.2–2.4); relativistic simulations belong to `thcosmo-relativistic-cosmology`.

## Fluid (Madelung) description of wave dark matter
<!-- key: fluid-madelung-description-of-wave-dark-matter -->

- **Assumes:** $\rho\neq 0$ everywhere, since the velocity is the gradient of the phase (arXiv:2101.11735) [src: Sect. 4, Eq. 14].
- **Fails:** "the fluid formulation is ill-defined at places where $\rho=0$", and the expectation that "occurrences of vanishing $\rho$ must be rare and have a negligible impact" "turns out to be false (Li et al., 2019, Hui et al., 2020)" (arXiv:2101.11735) [src: Sect. 4.3, second paragraph]; wave perturbation theory "breaks down sooner" than fluid perturbation theory when $m/k\gg 1$ [src: Sect. 4.1, footnote 14].
- **Cite:** Hui (arXiv:2101.11735).

## Single power-law core–halo relation
<!-- key: single-power-law-core-halo-relation -->

- **Assumes:** $M_{c}\propto a^{-1/2}M_{h}^{1/3}$, which "all collapsed objects approximately follow" in their structure-formation simulations and which the paper calls "empirical" (arXiv:1407.7762) [src: Eq. 4 and text before it; text before Eq. 6]; its physical meaning is then argued from the scaling symmetry and a virial condition (arXiv:1407.7762) [src: text before Eq. 6].
- **Validated:** "well-tested only over a limited range of halo mass: $\sim 10^{9}-10^{11}{\,\rm M_{\odot}}$" (arXiv:2101.11735) [src: Sect. 4.5, inline, footnote 22].
- **Fails:** dispersion growing with halo mass (arXiv:2110.11882) [src: abstract]; concentration-dependent, non-power-law relations (arXiv:2208.06562) [src: abstract].
- **Cite:** Schive et al. (arXiv:1407.7762); Chan et al. (arXiv:2110.11882); Taruya & Saga (arXiv:2208.06562).

## Baryonic feedback as a halo-model or displacement correction
<!-- key: baryonic-feedback-as-a-halo-model-or -->

- **Assumes:** feedback acts through halo gas fractions, concentrations and stellar cores in spherical haloes (arXiv:2009.01858) [src: Sect. 6.1]; or through displacements of dark-matter-only particles built from component profiles (arXiv:1510.06034) [src: abstract].
- **Validated:** HMcode-2020 baryon response "matched at the $<1$ per cent level for $z<1$ and $k<20\,h\mathrm{Mpc}^{-1}$" against the hydrodynamical simulations used (arXiv:2009.01858) [src: abstract, inline]; the van Daalen et al. 2020 fit to within 1 % "for k<1 h/Mpc" at z=0 (arXiv:1906.00968) [src: abstract, inline].
- **Fails:** the baryon-fraction fit fails "Beyond $k=1\,h\,\mathrm{Mpc}^{-1}$" (arXiv:1906.00968) [src: Sect. 3.9, inline]; Debackere et al. (2020) "suggested that the mass-dependent halo baryon fraction could be measured using external data", and Asgari et al. note that "such arguments rely on the halo model providing a perfect mapping between the properties of haloes and their power spectra" (arXiv:2303.08752) [src: Sect. 3.6, inline, fourth paragraph].
- **Cite:** Chisari et al. review (arXiv:1905.06082); van Daalen et al. (arXiv:1104.1174; arXiv:1906.00968); Schneider & Teyssier (arXiv:1510.06034); Mead et al. (arXiv:2009.01858).

## Convention traps
<!-- key: convention-traps -->

- **Mass-function normalisation $A$:** $A\approx 0.322$ for $\nu f(\nu)$ with $\nu^{\prime}=\sqrt{a}\nu$ (arXiv:astro-ph/9907024, Sect. 4.1) and $A\simeq 0.216$ for $F(\nu)\,\mathrm{d}\nu$ with $p=0.3$, $q=0.707$ (arXiv:2009.01858, Sect. 4.4); the letters $p$, $q$, $a$ are permuted between papers (Asgari et al., Eq. 41, use $p$ and $q$; Sheth, Mo & Tormen use $a$ and $q$). <!-- num: not a value -->
- **Where the redshift goes:** $B=\delta_{\rm sc}(z)=1.68647\,(1+z)$ (arXiv:astro-ph/9907024) [src: Sect. 2.1, inline, text before Eq. 2] against $\delta_{\mathrm{c}}(z)\simeq 1.686/D(z)$ (arXiv:2303.08752) [src: Sect. 3.1, inline, text after Eq. 39]; HMcode writes $\nu=\delta_{\mathrm{c}}(z)/\sigma(M,z)$ (arXiv:2009.01858) [src: Sect. 4.4, inline, text after Eq. 18].
- **Halo definition:** FoF linking length 0.2, SO with $200\bar\rho$, $200\rho_c$, $500\rho_c$ or virial; "the mass function is a strong function of these choices" (arXiv:2303.08752, Table 1 caption), concentration relations "will depend on the halo definition" (Sect. 3.5, text after Table 2), and "It is also important to be consistent, and to use sets of relations that have been calibrated on haloes identified using the same definition" (Sect. 3, fourth paragraph). <!-- num: not a value -->
- **Critical against mean density:** Sheth, Mo & Tormen choose the ellipsoidal freeze-out radius "so that the density contrast at virialization is the same (179 times the critical density) as in the spherical collapse model" (arXiv:astro-ph/9907024) [src: Sect. 2.2, first paragraph], while Asgari et al. quote $\Delta_{\mathrm{v}}\simeq 178$ in Einstein–de Sitter (arXiv:2303.08752) [src: Sect. 6.2, inline, paragraph beginning "Of course, real perturbations"] and define $\Delta_{\mathrm{h}}$ as "the halo overdensity with respect to the background matter density" [src: Sect. 3.5, text after Eq. 46].
- `[der]` In an Einstein–de Sitter background the critical and mean densities coincide; elsewhere check which density a $\Delta$ refers to.
- **"Virial" radius:** "the 'virial' radius is often used interchangeably with 'halo' radius. It need not have anything to do with virialised haloes or the virial theorem" (arXiv:2303.08752) [src: Sect. 3.5, footnote 7].
- **Shot noise:** for discrete tracers, "This shot-noise term is often, but not always, subtracted from measured spectra, although it shows up again in the covariance matrix"; for matter haloes built from "comparatively massive simulation particles", "though the shot noise contribution is a real contribution, it is usually subtracted from simulation measurements because it is an artefact that arises due to the discretisation-techniques necessarily employed by N-body simulations" (arXiv:2303.08752) [src: Sect. 2.2, text after Eq. 24].
- **Units in the wave equations:** Hui states that "In this article, $\hbar$ and $c$ are set to unity" (arXiv:2101.11735) [src: Sect. 1, footnote 2], and that "In principle, the metric should account for the cosmic expansion, which we have ignored to simplify the discussion" [src: Sect. 4, text after Eq. 12, comment (2)]; Schive et al. use comoving, dimensionless variables (arXiv:1407.7762) [src: text after Eq. 2]. <!-- num: not a value -->
- **Hui et al. 2017 Euler equation** (arXiv:1610.08297): per arXiv:2101.11735, footnote 11, it "has a factor of $\rho^{-1}$ missing in front of the divergence of the stress tensor", and its $\sigma_{ij}$ "differs from $\Sigma_{ij}$ here by an overall sign". <!-- num: not a value -->

## Referee checklist
<!-- key: referee-checklist -->

- Halo definition stated and identical across mass function, bias and concentration (arXiv:2303.08752, Sect. 3).
- Cosmology dependence of $\delta_{\mathrm{c}}$ and $\Delta_{\mathrm{v}}$ handled, with the fitting formula named (arXiv:2303.08752, Sects. 3.2 and 6.2; arXiv:1606.05345).
- Mass and bias normalisation, Eqs. 32–33 of arXiv:2303.08752, enforced or the low-mass treatment described.
- Peak-background-split bias not used where percent accuracy for massive haloes is needed (arXiv:0906.1314).
- Two-halo term: linear bias, beyond-linear bias (arXiv:2011.08858) or exclusion stated; non-linear matter spectrum in the two-halo term flagged (arXiv:2303.08752, Sect. 3.4).
- One-halo large-scale behaviour treated (arXiv:2009.01858, Eq. 17; arXiv:2303.08752, Sect. 5.5).
- Fitting-function accuracy quoted with its validated range of $k$, $z$ and cosmology (arXiv:2009.01858; arXiv:1208.2701).
- N-body: box size, particle mass, softening relative to the inter-particle separation, start redshift and initial load stated; convergence shown (arXiv:2112.05165, Sect. 8).
- WDM or FDM simulations: spurious fragmentation addressed (arXiv:astro-ph/0702575); for wave dark matter, de Broglie resolution and the core–halo dispersion (arXiv:2101.11735, Sect. 4.3; arXiv:2110.11882).
- Baryonic model named with its calibration set and validated range; strong-feedback scenarios included in the prior (arXiv:2512.02954; arXiv:2507.07991).

## Not verified
<!-- key: not-verified -->

- The criteria $\epsilon_{v}$, $\epsilon_{\rm acc}$ and $\epsilon_{90}$ of Ludlow et al. (2019) were read only as named in arXiv:2112.05165, Sect. 8.2, not in arXiv:1908.05019.
