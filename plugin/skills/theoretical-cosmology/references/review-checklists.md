# Review checklists per family of domains

Scope: what a referee checks in a theory results section, per family of
domains, condensed from the "Checks a referee makes" of each domain
`SKILL.md` and the referee checklist that closes its `approximations.md`.
Each list is a pointer, not the check itself: the conditions, the sizes and
the papers are in the domain file named in bold. A list matches on topic; a
finding needs the sentence that fails the check (`review-rubric.md`).
`thcosmo-theory-codes` is not built.

Snapshot: 2026-10-30; lists written 2026-12-17, those of the last three of the eighteen built domains 2026-12-23

## Early universe
<!-- key: early-universe -->

**Inflation** (`thcosmo-inflation/approximations#referee-checklist-for-an-inflation-paper`)
- Planck-mass convention, direction of N, meaning of η and α
- slow-roll order of the predictions; numerical integration where slow roll fails or the background is off the attractor
- $N_*$ from a stated reheating history, not the fixed 50–60 window, when the verdict depends on $n_s$ (arXiv:1807.06211, Sect. 4.2) <!-- num: not a value -->
- bounds with dataset and pivot; DESI, τ and model dependence of the high $n_s$ acknowledged (arXiv:2512.05108; arXiv:2607.28445)
- EFT cutoff and frame of reheating for non-minimal and $R^{2}$ models (arXiv:0902.4465; arXiv:1008.5157)
- field-space curvature, geometrical destabilisation and isocurvature for multi-field models (arXiv:1510.01281)
- enhanced small-scale power: no horizon-crossing formula through ultra-slow roll; tails from stochastic δN (arXiv:1912.05399)

**Primordial correlators** (`thcosmo-primordial-correlators/approximations#referee-checklist-for-a-primordial-correlator`)
- power-spectrum normalisation; variable (ζ, ℛ or Φ) and sign of $f_{\rm NL}$
- slow-roll parameters (Hubble-flow or potential) and order kept
- vacuum stated; departures from Bunch–Davies justified, folded enhancement discussed (arXiv:0710.1302)
- decoupling limit and strong-coupling scale at small $c_s$ (arXiv:0709.0293)
- weak or strong mixing for collider signals; Boltzmann suppression not assumed blindly (arXiv:2607.18369)
- squeezed-limit claims separated from projection effects (arXiv:1305.0824); consistency relations only on an attractor background
- loops: regularisation, counterterms, tadpoles, boundary terms (arXiv:0912.2734; arXiv:2305.19263); replies to the PBH loop claim cited (arXiv:2408.08296; arXiv:2605.04815)
- decoherence with all environments at the order computed (arXiv:2607.22914); template searches with orthogonalisation and look-elsewhere correction

**Baryogenesis and phase transitions** (`thcosmo-baryogenesis-phase-transitions/approximations#what-a-referee-checks`)
- first order shown non-perturbatively or in the 3d EFT; renormalisation-scale and gauge dependence (arXiv:2009.10080; arXiv:2512.05565; arXiv:2508.09989)
- which temperature ($T_n$, $T_p$, $T_f$); percolation checked in supercooled cases; validity of the linearised β (arXiv:2305.02357, Sects. 4.7.2, 5.4)
- how $v_w$ was obtained; $v_w=v_{\rm CJ}$ not set by default (arXiv:2510.27691) <!-- eq: notation -->
- EWBG: lattice washout criterion, semiclassical or VIA source, EDM bounds (arXiv:2506.04939; arXiv:2508.09989)
- leptogenesis: flavour regime, initial $N_1$ abundance, $\Delta L=2$ washout, RIS subtraction, seesaw type (arXiv:2009.07294) <!-- num: not a value --> <!-- eq: notation -->
- Affleck–Dine: baryon isocurvature, thermal masses, gravitino bound on $T_R$, Q-balls (arXiv:2602.08781; arXiv:hep-ph/0008058)
- magnetogenesis: backreaction and strong coupling, helicity, decay law, field-strength definition (arXiv:0907.1030; arXiv:1303.7121; arXiv:2012.01393)

**Cosmological gravitational waves** (`thcosmo-cosmological-gravitational-waves/approximations#referee-checklist`)
- normalisation of $h_c$, $\mathcal{P}_h$ and the polarisation tensors; Planck mass; $\Omega_{\rm GW}$ or $h^2\Omega_{\rm GW}$; $g_*$ and $g_S$ at production
- sub-horizon production; causal $f^3$ tail
- phase transitions: template and its validity, $v_w$ away from the Chapman–Jouguet speed, shock time against the Hubble time, turbulence, which $K$
- strings: loop picture and distribution, harmonic or burst formalism; walls: bias mechanism
- axion inflation: backreaction treatment and $\Delta N_{\rm eff}$; scalar-induced waves: gauge, Gaussianity, constant w and reheating transition, order in a matter era
- radiation bound: integration range, BBN or CMB form, adiabatic or homogeneous initial conditions, prior on $\Omega_{\rm gw}h^2$ (arXiv:0708.2279; arXiv:2507.06930; arXiv:2004.11396)
- preheating: resonance-parameter definition, post-production equation of state, convergence with oscillons (arXiv:1707.04533; arXiv:1803.08047)
- PTA or interferometer bounds with their dataset; forecasts labelled; speed of tensors taken from `thcosmo-modified-gravity`

**Primordial black holes and defects** (`thcosmo-pbh-defects/approximations#referee-checklist-for-a-pbh-or-defect-theory`)
- threshold variable, profile family, $q$ and $w$; averaged-compaction formulae inside their validated range of $w$
- nonlinear δ–ζ relation; non-Gaussianity treated non-perturbatively for broad spectra
- statistical formalism and window function; the Press–Schechter factor 2 justified or dropped
- critical scaling only near threshold; monochromatic or extended mass function; thermal history behind the β–f conversion
- semiclassical or memory-burdened evaporation, with the onset model
- strings: Nambu–Goto or field theory, loop model, $f_{\rm NG}$, intercommutation probability, $\sqrt\kappa$ for metastable strings; walls: area parameter, bias mechanism, $C_{\rm ann}$
- clustering: no small-separation extrapolation of the large-separation correlation; global defects: σ-model or field theory and the extrapolation in $\log(m_r/H)$
- GW spectra taken from `thcosmo-cosmological-gravitational-waves`, not rederived

**Fundamental theory** (`thcosmo-fundamental-theory/approximations#referee-checklist`)
- regime of each string-theory claim: order in α′ and $g_s$, value of $g_sM$ or of the volume, parametric control or not (arXiv:1404.2601, Sect. 3.3.3; arXiv:2612.06295)
- de Sitter construction: every modulus stabilised, two-step procedure justified, uplift backreaction and anti-brane bound addressed (arXiv:1707.08678; arXiv:1908.04788; arXiv:2612.25294)
- swampland argument: which conjecture (original, refined, strong, asymptotic, TCC), which constant, which regime; not cited as a theorem (arXiv:1810.05506; arXiv:2603.25797, Sect. 2.4)
- string inflation: the checklist of arXiv:1404.2601, Sect. 4.6, with the corrections to the inflaton potential from every moduli-stabilising effect
- quantum cosmology: contour, lapse range and normalisation stated (arXiv:1703.02076; arXiv:1705.05340; arXiv:2602.02682)
- LQC: assumptions on the state behind the effective equation; quantisation scheme of the perturbations named (arXiv:2612.10143, Sects. 2.2, 5.3; Appendix A)
- bounce: how the NEC is violated, stability of the violating sector, anisotropy and curvature through contraction (arXiv:1603.05834, Sects. V.D, V.G, VI)
- observational verdicts with dataset and pivot; measured values from cosmoskill, not from theory papers

## Dark sector
<!-- key: dark-sector -->

**Dark energy** (`thcosmo-dark-energy/approximations#referee-checklist`)
- Planck mass, definition of X, sign of Q, meaning of β
- a phantom phase: model property or parameterisation artefact; ghost and cutoff (arXiv:hep-ph/0311312)
- a crossing of w = −1 in a single minimally coupled field: how the no-go is evaded (arXiv:astro-ph/0407107; arXiv:2606.01360); PPF or equivalent through the crossing (arXiv:0808.3125)
- interacting dark energy: perturbations and large-scale stability, not the background alone (arXiv:0804.0232); negative densities in sign-switching solutions (arXiv:2601.03122)
- dark-energy sound speed stated
- model evidence: prior dependence (arXiv:2411.13637) and SN-compilation dependence (arXiv:2512.10585; arXiv:2606.21826)
- early dark energy: priors on $f_{\rm EDE}$, $z_c$ against m, f; radiative stability (arXiv:2302.09032, Sect. VII.B)
- Λ problem: which estimate behind any "orders of magnitude" (arXiv:1205.3365; arXiv:2606.20778)

**Modified gravity** (`thcosmo-modified-gravity/approximations#referee-checklist`)
- signature, potential in $g_{00}$, definition of X, sign of the $G_{3}$ term
- α-basis or μ–Σ fits: time parameterisation, stability prior and its effect on the posterior (arXiv:1404.3713; arXiv:2606.31977)
- $c_{\rm GW}=1$ imposed or the cutoff argument made (arXiv:1901.07183, Sect. 4.2; arXiv:1806.09417); graviton decay for DHOST or GLPV (arXiv:1809.03484) <!-- num: not a value -->
- quasi-static approximation justified against the sound speed, not used for ISW (arXiv:1503.06831)
- screening mechanism and non-linear prescription (unscreened or super-screened); non-spherical sources (arXiv:2512.09748, Sect. 4.1.1; arXiv:2607.09098)
- ghost, gradient, tachyonic and strong-coupling checks on the background used, new branches included (arXiv:1407.0059; arXiv:2311.04201)
- positivity bounds with their UV assumption (arXiv:1904.05874; arXiv:2103.06855)
- f(R): $\lvert f_{R0}\rvert$ against astrophysical bounds (arXiv:2512.09748, Sect. 5.1; arXiv:2009.08743); simulations validated against a code comparison (arXiv:1506.06384; arXiv:2604.15434)

**Dark-matter models** (`thcosmo-dark-matter-models/approximations#what-a-referee-checks-in-a-dark-matter-model`)
- Boltzmann equation solved with $g_{*}(T)$ and $g_{*s}(T)$, not the parametric estimate (arXiv:1204.3622; arXiv:2303.02169, Sect. 4.1)
- coannihilation, resonances, thresholds, Sommerfeld and bound states where the spectrum allows (arXiv:1407.7874)
- self-conjugate or not; expansion history and reheating temperature; UV sensitivity of freeze-in and gravitational production (arXiv:2104.11488, Sect. 8; arXiv:2602.10215)
- gravitational-production background for non-thermal models (arXiv:2306.13061)
- non-thermal momentum distributions propagated to a transfer function, not mapped by mass alone (arXiv:2507.18752; arXiv:2606.20815)
- axions: pre- or post-inflationary breaking, isocurvature or strings and domain-wall number (arXiv:2303.02169, Sect. 6.4)
- status with dataset, confidence level and date; limits from the observational suite

**Neutrinos and light relics** (`thcosmo-neutrinos-light-relics/approximations#what-a-referee-checks-in-a-theory-paper-of-the`)
- the $N_{\rm eff}^{\rm SM}$ baseline of every $\Delta N_{\rm eff}$, benchmark 3.0440 (arXiv:2012.02726) [src: abstract]; instantaneous or full decoupling
- thermal relics: spin, decoupling temperature, $g_\star$ table, reheating assumption (arXiv:2203.07943; arXiv:1604.08614)
- massive neutrinos: ordering or degenerate masses, parameters held fixed, fluid-approximation accuracy at the scales used (arXiv:1104.2935; arXiv:2610.40275); gauge, potential names and hierarchy truncation (arXiv:astro-ph/9506072)
- interactions: contact limit, flavour structure, multimodal posteriors (arXiv:1902.00534; arXiv:2609.13821; arXiv:2610.26654)
- decays: the $(m/E)^5$ anisotropy-loss rate and the daughter mass (arXiv:2011.01502; arXiv:2203.09075) <!-- num: not a value -->
- negative $\Delta N_{\rm eff}$ in BBN with neutrino-driven rates adjusted (arXiv:2507.23354)
- sterile neutrinos: thermalisation degree, kinetic treatment, initial asymmetry, spectrum mapping effective to physical mass (arXiv:2606.21518; arXiv:1905.11290); secret interactions: mediator mass and coupling separately (arXiv:2106.05913, Sect. 5.3.2)
- lepton asymmetries evolved per flavour or assumed equal (arXiv:2405.06509)

## Structure formation
<!-- key: structure-formation -->

**LSS perturbation theory** (`thcosmo-lss-perturbation-theory/approximations#referee-checklist-for-a-perturbation-theory`)
- Fourier convention, and loop integrals consistent with it
- kernels quoted without the $F_2$ dipole slip; EdS approximation stated and its size estimated at the lowest redshift (arXiv:2005.04805)
- all counterterms and stochastic terms of the order computed, in real and redshift space (arXiv:1409.1225)
- IR resummation for any statistic with BAO, adapted for velocity statistics (arXiv:2508.00066)
- complete bias basis (arXiv:1402.5916); each tidal bias with its operator; co-evolution relations flagged as assumptions
- $k_{\rm max}$ justified on simulations of the tracer, statistic and redshift used
- priors on EFT parameters and projection effects (arXiv:2607.02498; arXiv:2509.09562)
- PNG: treatment of $b_\phi$, universality not assumed (arXiv:2607.18229; arXiv:2009.06622); consistency-relation tests: equivalence principle stated (arXiv:1312.6074); forecasts labelled

**Non-linear structure** (`thcosmo-nonlinear-structure/approximations#referee-checklist`)
- one halo definition across mass function, bias and concentration (arXiv:2303.08752, Sect. 3)
- cosmology dependence of $\delta_{\rm c}$ and $\Delta_{\rm v}$ with the fitting formula named (arXiv:2303.08752, Sects. 3.2, 6.2; arXiv:1606.05345)
- mass and bias normalisation of the halo model enforced (arXiv:2303.08752, Eqs. 32–33); large-scale one-halo term treated (arXiv:2009.01858, Eq. 17)
- two-halo bias stated (linear, beyond-linear, exclusion) (arXiv:2011.08858); no peak-background split at percent precision for massive haloes (arXiv:0906.1314)
- fitting functions with their validated $k$, $z$ and cosmology range (arXiv:2009.01858; arXiv:1208.2701)
- N-body: box, particle mass, softening against the inter-particle separation, start redshift, particle load, convergence (arXiv:2112.05165, Sect. 8)
- WDM or FDM: spurious fragmentation (arXiv:astro-ph/0702575); de Broglie resolution and core–halo dispersion (arXiv:2101.11735, Sect. 4.3; arXiv:2110.11882)
- baryonic model with calibration set and range; strong-feedback scenarios in the prior (arXiv:2512.02954; arXiv:2507.07991)

**Relativistic cosmology** (`thcosmo-relativistic-cosmology/approximations#referee-checklist`)
- number-count expression with gauge, signature, direction-vector sign, bias, evolution and magnification bias, observer terms (arXiv:1105.5280; arXiv:1105.5292)
- all source velocity terms kept for the full distribution (arXiv:1105.5292, Sect. V.A)
- line-of-sight definition and wide-angle terms, window function with them (arXiv:1709.09730; arXiv:1810.05051; arXiv:2607.05513)
- relativistic projection effects modelled before an $f_{\rm NL}$ claim (arXiv:2607.06697; arXiv:1610.03351; arXiv:2011.13660)
- Born and reduced-shear approximations justified for the statistic (arXiv:1612.00852; arXiv:0910.3786); which distance average is meant (arXiv:1503.08506; arXiv:2012.07802)
- backreaction: averaging hypersurface, domain and light-cone map; no global backreaction from periodic Newtonian boxes (arXiv:1112.5335)
- inhomogeneous exact models: observer position, bang time, kSZ and CMB constraints (arXiv:1108.2222; arXiv:1009.3967)
- relativistic simulations: weak-field or fluid approach and its limits, gauge of the outputs, Newtonian comparison (arXiv:1604.06065; arXiv:1711.06681; arXiv:2003.08014); second-order counts: terms kept and expansion convention

**Cosmic dawn and the intergalactic medium** (`thcosmo-cosmic-dawn-igm/approximations#referee-checklist`)
- temperature–density relation applied after, not during, H I or He II reionisation (arXiv:1807.09282; arXiv:0807.2799); smoothing scale varied independently of the instantaneous temperature (arXiv:astro-ph/9706219)
- forest bias of the transmitted flux or of its contrast; sign of the velocity bias consistent with the definition of η (arXiv:1201.0594; arXiv:2309.10133)
- background and temperature fluctuations included when forest scales exceed the mean free path (arXiv:1404.7425)
- Lyα heating: diffusion approximation or full transfer (arXiv:2607.03400); a CMB heating term added that Meiksin 2021 argues cancels (arXiv:2105.14516)
- 21 cm model with Lyα scattering in the wings (arXiv:2101.01777; arXiv:2601.14360)
- escape fraction and clumping factor with the same boundary between IGM and galaxies (arXiv:2208.02260, Sect. 5.1); clumping weighted by the recombination coefficient or not, and at which temperature (arXiv:2606.18382)
- semi-numerical code: photon-conserving, or corrected (arXiv:2112.05184); resolution dependence of the H I bias tested (arXiv:1807.00836)
- 21 cm forest: peculiar velocities included (arXiv:2412.06879), minimum halo mass and its definition stated, heating varied together with the dark-matter model (arXiv:2307.04130)
- filling factor $Q$ compared with a mass-weighted or a volume-weighted ionised fraction (arXiv:2004.07854)

## Foundations
<!-- key: foundations -->

**Cosmological perturbations** (`thcosmo-cosmological-perturbations/approximations#what-a-referee-checks-in-a-theory-paper-of-the`)
- line element written; names of the potentials, the time variable, the sign of ζ and ℛ against it
- gauge of every variable; gauge-invariant combinations named with their gauge; synchronous-gauge residual freedom fixed
- conservation of ζ and δN only with their conditions (super-Hubble, non-adiabatic pressure and shear negligible, no transition breaking the separate universe)
- initial conditions named (adiabatic or which isocurvature mode); consistent initial conditions beyond general relativity (arXiv:2506.17411) [src: abstract]
- Boltzmann code: truncation, approximation switches, precision settings, agreement with a second code and its range
- second order: generator, expansion convention and gauge of observables; distances: $\Omega_k$ convention and the branch of the sin or sinh form

**Thermal history** (`thcosmo-thermal-history/approximations#referee-checklist`)
- source of $g_\star(T)$ and $g_{\star s}(T)$ (arXiv:1803.01038); the $dg_s/dT$ term kept in freeze-out (arXiv:1706.07433, Eqs. 17–18)
- kinetic equilibrium during freeze-out checked, or the phase-space equation solved (arXiv:1706.07433; arXiv:2611.28230)
- BBN: code and version, rate compilation (dd reactions and D(p,γ)), neutron lifetime, weak-rate corrections and normalisation scheme (arXiv:1801.08023; arXiv:2104.11148; arXiv:2603.22414)
- $N_{\rm eff}$ baseline 3.0440 (arXiv:2012.02726) [src: abstract]
- recombination code and its corrections; a modified-recombination model compared with a baseline computed the same way (arXiv:1011.3758; arXiv:1010.3631; arXiv:1705.03925)
- dark ages: gas temperature with Compton coupling (arXiv:1011.3758, Eq. 12) and the decoupling redshift with its source

**CMB physics** (`thcosmo-cmb-physics/approximations#what-a-referee-checks-in-a-theory-paper-of-the`)
- metric, potential names and time variable written; τ defined (optical depth or conformal time)
- Stokes-U and polarisation-angle convention (IAU or CMB) and E/B normalisation; birefringence sign tied to the written coupling
- lensed against unlensed labelled; lensing approximation stated (lowest order or correlation function, Born or post-Born, flat or curved sky)
- tight-coupling and instantaneous-recombination idealisations kept to explanation; numbers from a Boltzmann code with its precision settings
- relativistic SZ where electron temperatures require it; which y is meant
- distortions: zeroth-order energetics or full thermalisation (arXiv:2502.05188); visibility function; gauge and frame for anisotropic distortions (arXiv:2611.38173)
- reionisation: history parameterisation and the route to τ (arXiv:2508.21069)

## Tensions
<!-- key: tensions -->

**Tensions and model building** (`thcosmo-tensions-model-building/approximations#what-a-referee-checks-in-a-tension-paper`)
- each "N σ" with its dataset, its local value ($H_0$ or $M_B$) and its metric; the fit without the local prior shown, with Δχ², the number of parameters and the penalty used
- late or local model: $M_B$ prior, not $H_0$ prior (arXiv:2101.08641); BAO and uncalibrated supernovae included; which assumption of the late-time limit on $H_0$ is given up (arXiv:2607.21244)
- early-time model: $\Omega_m$, $\omega_m$, $S_8$, $n_s$, the baryon density and the age next to $H_0$ (arXiv:2407.18292; arXiv:2010.04158)
- a profile likelihood or a grid for any parameter that can hide the model; sign convention of ΔAIC and direction of the Bayes factor
- ACT DR6 and SPT-3G D1 included or a reason given; result by CMB likelihood
- preference for evolving dark energy: which supernova sample, which τ, which early-time model
- neutrino mass: allowed below zero or cut at zero, and by which definition; dark-energy perturbations on or off
- perturbations and stability, not only the background; local bounds for screened or varying-constant models
- theoretical cost stated (timing, tuning, new fields, fifth forces); forecasts labelled with the assumed experiment
