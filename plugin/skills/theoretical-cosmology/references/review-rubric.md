# Rubric for reviewing theoretical-cosmology prose

Scope: what to look for when reviewing a theory chapter, paper or proposal
section, and how to report it. The red flags and the calibration rule are the
skeleton of the base release; the recurrent slips, each with the paper that
corrects it, were added after W4, W5 and W6 from the "Errors that recur" of the
eighteen domain skills and the convention traps of their `approximations.md`.
Each domain skill supersedes this list for its domain: follow the pointer before
reporting a slip.

Snapshot: 2026-10-30; recurrent slips 2026-12-17, last three domains 2026-12-23

## Red flags
<!-- key: red-flags -->

- An equation with no source and no derivation.
- Conventions mixed between sections, or an equation copied from a source
  with other conventions without saying so.
- A model called "ruled out", "favoured", "natural" or "fine-tuned" without
  the dataset, the confidence level or the criterion.
- An approximation used outside the range in which its source validates it
  (slow roll, quasi-static, sub-horizon, Limber, tree level).
- A theoretical consistency condition (ghost, gradient instability, strong
  coupling, positivity) not checked for a model presented as viable.
- A forecast presented next to a measurement without a label.

## Calibrating a finding
<!-- key: calibrating-a-finding -->

Report each finding with the line it is on, what is wrong, the source that
shows it, and how much it matters for the argument of the section. A
convention stated once and applied consistently is not a finding, even if
another convention is more common.

## Recurrent slips
<!-- key: recurrent-slips -->

Errors the domain skills record as recurring in theory papers, one line
each, with the paper that corrects or settles it. The lists match on topic;
a finding needs a sentence of the manuscript that commits the error, quoted.
A symbol used in another paper's convention, stated and kept, is not a slip.
Printed slips inside sources (a missing square, a wrong sign in a cited
equation) are listed once, in `stale-claims.md#errata-in-sources`; copying
one as if it were correct is the slip. Details and the surrounding
conditions: `thcosmo-<domain>/skill#errors-that-recur` and the convention
traps of `thcosmo-<domain>/approximations`.

### Inflation
<!-- key: inflation -->

Detail: `thcosmo-inflation/skill#errors-that-recur`, `thcosmo-inflation/approximations#convention-traps`.

- A bound on r at 0.002 Mpc⁻¹ (Planck 2018 X, arXiv:1807.06211) [src: abstract] compared with one at 0.05 Mpc⁻¹ (BICEP/Keck, arXiv:2110.00483) [src: abstract] without naming the pivot.
- Baumann's η (arXiv:0907.5424, Eq. 73) taken for the Hubble-flow $\epsilon_2$, or forward and backward e-fold counts mixed (arXiv:0907.5424, Eqs. 70, 82), which flips the sign of $d\varepsilon/dN$.
- The α of α-attractors, the constant-roll α (arXiv:1411.5021, Eq. 7) and the running $\alpha_{\rm S}$ used interchangeably.
- Starobinsky inflation declared excluded by ACT DR6: with P-ACT-LB it lies on the 2σ boundary for 50–60 e-folds (arXiv:2503.14454) [src: Sect. 4.4]; the shift of $n_s$ comes with DESI BAO and a commensurate shift of τ (arXiv:2512.05108) [src: abstract]; Chudaykin et al. find that the tension with the Starobinsky, Higgs and simplest α-attractor models "holds only for ΛCDM" (arXiv:2607.28445) [src: abstract].
- The universal α-attractor predictions quoted at large α, where the predictions "coincide with the predictions of generic chaotic inflation models" (arXiv:1311.0472) [src: abstract].
- Horizon-crossing or slow-roll formulas carried through an ultra-slow-roll phase, where "the horizon-crossing formalism fails" (arXiv:gr-qc/0503017) [src: Sect. VII], or a smooth Hubble-flow parametrisation of it trusted (arXiv:2606.28005) [src: abstract].
- $\phi^{2}$ or natural inflation used as a viable benchmark: ln B = −11.5 and −6.6 relative to $R^{2}$ for Planck 2018 + BK15 (arXiv:1807.06211) [src: Table 5].
- The tails of the curvature distribution taken from $f_{\rm NL}$-type expansions: in stochastic δN they decay exponentially (arXiv:1912.05399) [src: abstract].

### Primordial correlators
<!-- key: primordial-correlators -->

Detail: `thcosmo-primordial-correlators/skill#errors-that-recur`, `thcosmo-primordial-correlators/approximations#convention-traps`.

- A coefficient moved between Chen's power-spectrum normalisation (arXiv:1002.1416, Eq. 4.16 (PDF v3)) and that of Creminelli & Zaldarriaga (arXiv:astro-ph/0407059, Eq. 3); neither paper states the relation.
- An $f_{\rm NL}$ quoted without its variable and sign: Planck templates use $\Phi\equiv(3/5)\zeta$ (arXiv:1905.05697) [src: Sect. 2.1, inline, text after Eq. 2].
- Cheung et al.'s Eq. 41, labelled $n_s$, read as $n_s-1$ (arXiv:0709.0293). <!-- num: not a value -->
- The WMAP-era bound $c_s>0.028$ (arXiv:0709.0293, Eq. 47) cited as current; Planck 2018 gives $c_{\mathrm{s}}^{\rm DBI}\geq 0.086$ at 95 % from T+E (arXiv:1905.05697) [src: Eq. 56 (PDF v1)].
- The single-field squeezed limit called an observable primordial signal: in standard slow-roll single-field inflation, Maldacena's squeezed limits lead to "no deviations from a Gaussian universe, except for projection effects" (arXiv:1305.0824) [src: abstract].
- One-loop corrections said to rule out PBHs from single-field inflation: the version read speaks of "Constraining" (arXiv:2211.03395) [src: title], and the replies find no large-scale one-loop effect (arXiv:2408.08296), or none observable "By assuming separation of scales and adiabaticity of the long mode" (arXiv:2605.04815) [src: abstracts].
- $\mathrm{e}^{-\pi\mu}$ suppression of collider signals assumed at strong mixing (arXiv:2608.23243) [src: abstract] or with oscillating masses, where the signal "can be exponentially enhanced" relative to it (arXiv:2511.00152) [src: abstract].
- Constraints moved between shapes through the equilateral normalisation, which "can be very misleading" (arXiv:astro-ph/0405356) [src: abstract].
- Perturbative results applied to fluctuations $\zeta\gtrsim c_{S}^{2}$, where non-linear corrections become of order one, as for PBH-forming fluctuations (arXiv:0709.0293) [src: Sect. 4.2, inline, footnote 7].

### Baryogenesis and phase transitions
<!-- key: baryogenesis-and-phase-transitions -->

Detail: `thcosmo-baryogenesis-phase-transitions/skill#errors-that-recur`, `thcosmo-baryogenesis-phase-transitions/approximations#convention-traps`.

- The Standard-Model electroweak or QCD transition treated as first order (arXiv:hep-ph/9605288; arXiv:hep-lat/0611014) [src: abstracts].
- $v_c/T_c\gtrsim 1$ used as gauge independent and sufficient; the 3d-EFT lattice condition reads $\gtrsim 1.33$ for the gauge-invariant discontinuity of the Higgs condensate (arXiv:2506.04939) [src: abstract].
- The popular action criterion that Athron et al. quote from earlier work (arXiv:2305.02357, Eq. 4.61) used outside the electroweak scale and the radiation era, where it is "valid only" [src: Sect. 4.7.1, text after Eq. 4.61].
- The $(dT/dz)\,\partial V/\partial T$ friction term dropped: it "sometimes is mistakenly ignored by assuming dT/dz = 0" (arXiv:2305.02357) [src: Sect. 5.5.3, inline, text after Eq. 5.61]; the LTE wall velocity applied to runaway walls, where LTE "is not reasonable when γ ≫ 1" [src: Sect. 5.5.3].
- The leptogenesis neutrino-mass bound applied outside the type-I seesaw (arXiv:2009.07294) [src: Sect. IV.C.1, text after Eq. 111], or the old RIS subtraction used [src: Sect. IV.B, footnote 18].
- Landau gauge read in the wrong $R_\xi$ convention: one early calculation writes it as ξ → ∞, opposite to the standard way (arXiv:2305.02357) [src: Sect. 2.2.2, footnote 7].
- The order of an Affleck–Dine flat direction mixed between Dine, Randall & Thomas (arXiv:hep-ph/9507453, Eq. 1) and Anisimov & Dine (arXiv:hep-ph/0008058, Eq. 16); a minimal Kähler potential used, for which "φ = 0 is stable" (arXiv:hep-ph/9507453) [src: Sect. 3, inline, text after Eq. 13].
- The conversion factor valid above the electroweak transition (arXiv:2009.07294) [src: Sect. II.C, text after Eq. 39] used across the crossover instead of the computed $C_{\rm sph}$ (arXiv:2609.07467) [src: abstract].

### Cosmological gravitational waves
<!-- key: cosmological-gravitational-waves -->

Detail: `thcosmo-cosmological-gravitational-waves/skill#errors-that-recur`, `thcosmo-cosmological-gravitational-waves/approximations#normalisation-traps`.

- $h_c$ of Caprini & Figueroa mixed with a convention that "differs by a factor 2" (arXiv:1801.04268) [src: Sect. 3.2, text after Eq. 81 (PDF v3)]; the redshift prefactors of $\Omega_{\rm GW}$ in arXiv:1801.04268 (Eq. 100 (PDF v3)), arXiv:1910.13125 (Eq. 20) and arXiv:2109.01398 (Eq. 5.2) are different normalisations, not different predictions `[der]`. <!-- num: not a value -->
- The sound-wave formula of the 2019 LISA review, Eq. 29, used when shocks form within a Hubble time; the review calls its Eq. 32 "often the relevant expression" (arXiv:1910.13125) [src: Sect. 3.3, inline, text after Eq. 32]. <!-- num: not a value -->
- The single-bubble $K=\kappa\alpha/(1+\alpha)$ taken for the sound-wave source, against $K\simeq 0.6\,\kappa\,\alpha/(1+\alpha)$ in the 2024 template, the 0.6 accounting "for the efficiency in producing kinetic energy in the bulk fluid motion with respect to the single bubble case" (arXiv:2403.03723) [src: Sect. 2.2.1, inline, text after Eq. 2.11 (PDF v2)]; the envelope approximation used for strong transitions, where the collided part of the walls is "essential" [src: Sect. 2.1, text after Eq. 2.6 (PDF v2)].
- A $G\mu$ bound quoted without its loop model, or a PTA fit quoted as evidence for new physics (arXiv:2306.16219) [src: abstract].
- The radiation bound applied to a very narrow spike, $(\delta f)/f_{0}\ll 1$ (arXiv:0708.2279) [src: Sect. VII, text after Eq. 44], or to super-horizon modes (arXiv:1801.04268) [src: Sect. 4.1, text after Eq. 126 (PDF v3)].
- An $N_{\rm eff}$ posterior translated into a bound on inflationary waves, for which "in linear theory, there should be no primordial perturbation to the CGWB amplitude" (arXiv:astro-ph/0603144) [src: text before Fig. 2]; with those initial conditions "the effect of gravitational waves can not be absorbed into $N_{\rm eff}$" (arXiv:2507.06930) [src: Sect. 2].
- The "dominant, growing high frequency peak" of the oscillon signal in the fiducial hill-top model cited: it "is a numerical artifact" (arXiv:1803.08047) [src: abstract].
- The friction parameters ν, entering as $(2+\nu)\mathcal{H}$ (arXiv:1807.09241, Eq. 55), and δ, entering as $2\mathcal{H}[1-\delta]$ (arXiv:1805.08731, Eq. 12), compared as if equal; neither paper states a relation. <!-- num: not a value -->

### Primordial black holes and defects
<!-- key: primordial-black-holes-and-defects -->

Detail: `thcosmo-pbh-defects/skill#errors-that-recur`, `thcosmo-pbh-defects/approximations#convention-traps-and-printed-slips`.

- A collapse threshold quoted without its variable, profile and equation of state, or the compaction peak mixed with $\mu_{\rm c}$ of ζ: for a monochromatic spectrum with $w=1/3$ the review gives $\delta_{\mathrm{c}}\approx 0.588$ against $\mu_{\mathrm{c}}\approx 0.628$ for the same perturbation (arXiv:2211.05767) [src: Sect. II.G.2, inline, Example B.1; Sect. II.G, text before Fig. 9].
- A threshold applied directly to $\mathcal{R}_c$ or ζ (arXiv:1405.7023; arXiv:1805.03946) [src: abstracts].
- The critical-scaling law applied away from threshold (arXiv:2211.05767) [src: Sect. III.A, text after Eq. III.6], or the Press–Schechter factor 2 outside its range (arXiv:2509.25871) [src: abstract]. <!-- num: not a value -->
- $M=\gamma M_{\rm H}$ used for matter-era PBHs or for the low-mass PBHs forming through critical collapse, or normalised to the particle horizon after inflation (arXiv:2002.12778) [src: Sect. I.C, text after Eq. 4]; Carr et al.'s two $f(M)$, the dark-matter fraction and the number of emitted species, confused [src: Sect. I.A, fourth paragraph; Eq. 12].
- All PBHs below $M_*$ treated as evaporated without saying that semiclassical evaporation is assumed (arXiv:2211.05767) [src: Sect. V.B].
- Nambu–Goto bounds on $G\mu$ used for Abelian-Higgs strings (arXiv:2103.16248) [src: abstract]; the "originally favoured GUT-scale strings", "firmly excluded" by PTA results, quoted as a PTA explanation (arXiv:2307.04691) [src: Sect. 1, fourth paragraph].
- The large-separation PBH correlation of Ali-Haïmoud (arXiv:1805.05912, Eq. 18) extrapolated to zero separation, which "mislead to the conclusion that PBHs form in clusters" (as printed) [src: Sect. III, fourth paragraph after Eq. 18]; its normalised correlation $w$ read as an equation of state.
- The global-string ξ of Gorghetto et al. (arXiv:1806.04677, Eq. 10) compared with the ζ and mean separation of Hindmarsh et al. (arXiv:1908.03522) [src: abstract] without each paper's definition.

### Dark energy
<!-- key: dark-energy -->

Detail: `thcosmo-dark-energy/skill#errors-that-recur`, `thcosmo-dark-energy/approximations#convention-traps`.

- "122 orders of magnitude" (arXiv:1205.3365) or "120 orders of magnitude" (arXiv:2606.20778) given as the Standard-Model prediction of the vacuum energy: Martin finds the properly renormalised zero-point energy density today "(for a free theory)" "far from being 122 orders of magnitude larger than the critical energy density" (arXiv:1205.3365) [src: abstract]; Kaya & Lahey say the 120 rests on "an estimate that does not account for regularization and renormalization" (arXiv:2606.20778) [src: abstract]. <!-- num: not a value -->
- A CPL crossing of w = −1 read as evidence for a phantom field (arXiv:2504.15190; arXiv:2511.23463) [src: abstracts].
- A crossing built from one minimally coupled field, or run through a single-fluid Boltzmann closure (arXiv:2606.01360, text after Eq. 10; arXiv:0808.3125, abstract).
- Interaction couplings compared across papers with opposite signs of Q (arXiv:2606.21826, Eqs. 3–4; arXiv:1603.08299, Eqs. 12–13).
- Constant-w coupled fluids fitted at the background level only, ignoring the large-scale instability of their perturbations (arXiv:0804.0232) [src: abstract].
- Late dynamical dark energy said to raise $H_0$: per Capozziello et al., ω(z) > −1 "drives H0 towards lower values rather than higher ones", a behaviour they call "generic" (arXiv:2512.10585) [src: Sect. V].
- w = −1 used as the phantom boundary when the dark-energy density changes sign (arXiv:2602.21169) [src: abstract].
- Early-dark-energy priors on $f_{\rm EDE}$ and $z_c$ read as priors on the theory: "running MCMCs on the theory parameters can change the effective priors for the phenomenological parameters" (arXiv:2302.09032) [src: Sect. III.A].

### Modified gravity
<!-- key: modified-gravity -->

Detail: `thcosmo-modified-gravity/skill#errors-that-recur`, `thcosmo-modified-gravity/approximations#convention-traps`.

- Φ and Ψ swapped, and so the slip η inverted, between Kobayashi (arXiv:1901.07183, Eqs. 83, 97 (PDF v2)) and Planck 2015 XIV (arXiv:1502.01590, Eqs. 1, 6).
- $G_{3}$ coefficients compared across papers that write $-G_{3}\Box\phi$ (arXiv:1901.07183, Eq. 8) and $+G_{3}\Box\phi$ (arXiv:2512.09748, Eq. 34).
- Kobayashi's quasi-static $G_{\rm eff}$ (arXiv:1901.07183, Eq. 96 (PDF v2)) used for f(R) or chameleons: it drops the mass terms [src: Sect. 3.4.2].
- The quasi-static approximation assumed inside the Hubble horizon: at best it breaks down outside the sound horizon of dark energy (arXiv:1503.06831) [src: abstract].
- Quartic or quintic Horndeski, GLPV or the self-accelerating DGP branch presented as viable dark energy (arXiv:1710.05901; arXiv:1809.03484; arXiv:hep-th/0604086) [src: abstracts].
- A chameleon or f(R) model called self-accelerating modified gravity: "Under very general conditions", for "a broad class of chameleon, symmetron and dilaton theories", the conformal factor is essentially constant over the last Hubble time, "which precludes the possibility of self-acceleration" (arXiv:1208.4612) [src: abstract].
- A background fit to DESI read as a test of a modified-gravity class (arXiv:2609.26517) [src: abstract].
- f(Q) or f(T) cosmologies fitted without addressing strong coupling and ghosts (arXiv:2311.04201; arXiv:2405.14184) [src: abstracts].

### Dark-matter models
<!-- key: dark-matter-models -->

Detail: `thcosmo-dark-matter-models/skill#errors-that-recur`, `thcosmo-dark-matter-models/approximations#convention-traps`.

- ⟨σv⟩ ≈ 3 × 10⁻²⁶ cm³ s⁻¹ quoted as mass independent (arXiv:1204.3622) [src: abstract, inline]; 340 TeV quoted as the unitarity bound, a value that "assumes $\Omega_{DM}h^{2}=1$" (arXiv:1904.11503) [src: abstract, inline], the bound differing between self-conjugate and non-self-conjugate dark matter [src: abstract].
- The fuzzy-dark-matter transfer function copied from Eberhardt & Ferreira (arXiv:2507.00705, Eq. 34 of v2, Eq. 78 of v1) instead of Passaglia & Hu (arXiv:2201.10238, Eq. 44) or Hu et al. (arXiv:astro-ph/0003365, Eq. 8).
- Thermal-relic and sterile-neutrino keV masses compared without the map of arXiv:astro-ph/0501562 (Eq. 5); a "keV bound" given without saying which mass.
- Safdi's order-of-magnitude estimates (arXiv:2303.02169, Eqs. 19, 72) used as precise relic abundances.
- Relic-density limits applied outside a standard radiation-dominated history (arXiv:2104.11488, Sect. 8.1).
- Fuzzy dark matter at $10^{-22}$ eV (arXiv:2007.12705) [src: abstract] or the 3.5 keV sterile neutrino (arXiv:1812.06976, with the reply arXiv:2004.06601) [src: abstracts] treated as settled candidates.

### Neutrinos and light relics
<!-- key: neutrinos-and-light-relics -->

Detail: `thcosmo-neutrinos-light-relics/skill#errors-that-recur`, `thcosmo-neutrinos-light-relics/approximations#convention-traps`.

- $N_{\rm eff}^{\rm SM}=3.046$ quoted as current, or 3.043 as settled; the recommended benchmark is $3.0440\pm0.0002$ (arXiv:2012.02726) [src: abstract], and a first-principles calculation finds "QED corrections to the neutrino interaction rates are modest" (arXiv:2402.18481) [src: Conclusions]. A $\Delta N_{\rm eff}$ given without its baseline. <!-- eq: notation -->
- The $-8f_\nu$ suppression (arXiv:astro-ph/0603494, Eq. 142 (PDF v2)) read as a ratio of spectra, as printed, rather than a fractional change, or used beyond $0<f_{\nu}<0.07$ [src: Sect. 4.5.7].
- A hierarchy copied between Lesgourgues & Pastor (arXiv:astro-ph/0603494, Eq. 25) and Ma & Bertschinger (arXiv:astro-ph/9506072, Eq. 5) without swapping φ and ψ.
- The phase shift treated as unbreakable evidence of free streaming: its absence "can be compensated by shifting the value of several cosmological parameters" (arXiv:1902.00534) [src: abstract].
- Dark-radiation BBN fits extrapolated to $\Delta N_{\rm eff}<0$, an extrapolation called "conventional, but unphysical" (arXiv:2507.23354) [src: abstract].
- Pre-2020 invisible-decay limits used (arXiv:1907.05425), built on the $(m/E)^3$ rate that arXiv:2011.01502 corrects [src: abstract].
- A lower neutrino abundance assumed to relax the mass bound: the neutrino temperature and $\sum m_\nu$ are "positively correlated", "which implies that reducing the pre-recombination radiation density will only worsen the emerging tension" (arXiv:2609.15970) [src: abstract].
- Secret interactions cited as a working escape for eV sterile neutrinos: the review of Dasgupta & Kopp judges that the results of its Refs. [338, 359, 360] "clearly rule out the vanilla version" for the short-baseline mass and mixing, "for both heavy and light mediators" (arXiv:2106.05913) [src: Sect. 5.3.2]; flavour asymmetries assumed equalised before BBN, where "flavor 'equilibration' is not true in general" (arXiv:2405.06509) [src: abstract].

### LSS perturbation theory
<!-- key: lss-perturbation-theory -->

Detail: `thcosmo-lss-perturbation-theory/skill#errors-that-recur`, `thcosmo-lss-perturbation-theory/approximations#convention-traps`.

- $F_2$, $G_2$ or $P_{13}$ copied from Ivanov's review (arXiv:2212.08488, Eqs. 28, 32) with its printed slips; quote Bernardeau et al. (arXiv:astro-ph/0112551) [src: Eqs. 45–46, 165–166]. <!-- num: not a value -->
- A loop coefficient moved between Bernardeau et al. (arXiv:astro-ph/0112551, Eq. 36) and Ivanov (arXiv:2212.08488, Sect. 3.1, footnote 1) without the factors of 2π of their Fourier conventions. <!-- num: not a value -->
- A tidal bias quoted without its operator: the co-evolution value is $-2/7$ of $b_1-1$ for $b_s$ in velocileptors and $-4/7$ for $b_{s^2}$ in FOLPS (arXiv:2404.07272) [src: Sect. 3.5, Eqs. 3.15–3.16 (PDF v4)]. <!-- num: not a value -->
- The Eulerian bias used where the Lagrangian $b_L=b-1$ enters the PNG term (arXiv:0710.4560) [src: Eqs. 8–9]; $b_\phi=2\delta_c(b_1-1)$, derived for gravity-only haloes with a universal mass function (arXiv:2607.18229, Eq. 6; arXiv:2009.06622, Sect. 1), assumed for any galaxy sample: it "breaks down for realistic galaxy populations due to PNG assembly bias" (arXiv:2607.18229) [src: abstract]. <!-- num: not a value -->
- A phenomenological FoG damping used with percent-level growth claims: Taruya et al. estimate 1–2 % systematic errors on distances and about 5 % on the growth rate (arXiv:1006.0699) [src: abstract] (forecast).
- A $k_{\rm max}$ validated for one tracer or loop order taken to another; NLA or TATT used in the quasi-linear regime, valid only to 0.05 h/Mpc against 0.30 h/Mpc at $z=0$ for the one-loop EFT of IA, for dark-matter halo shapes in N-body simulations (arXiv:2303.15565) [src: abstract].
- EdS kernels treated as exact in interacting dark sectors, where one-loop deviations "can significantly exceed the percent level" (arXiv:2603.12431) [src: abstract].
- The 2022 state-of-the-art table (redshift-space tracers at one loop) cited as current: the two-loop redshift-space galaxy power spectrum was computed in 2026 (arXiv:2610.13867) [src: abstract].

### Non-linear structure
<!-- key: non-linear-structure -->

Detail: `thcosmo-nonlinear-structure/skill#errors-that-recur`, `thcosmo-nonlinear-structure/approximations#convention-traps`.

- Sheth–Tormen's $A$ copied between the $\nu f(\nu)$ form, $A\approx 0.322$ (arXiv:astro-ph/9907024, Sect. 4.1), and the $F(\nu)\,\mathrm{d}\nu$ form, $A\simeq 0.216$ (arXiv:2009.01858, Sect. 4.4), or the letters $p$, $q$, $a$ swapped between papers (arXiv:2303.08752, Eq. 41).
- $\delta_{\rm c}=1.686$ used for every cosmology, or one halo definition mixed with relations calibrated on another (arXiv:2303.08752, Sects. 3.2, 6.2): "the mass function is a strong function of these choices" (arXiv:2303.08752) [src: Table 1 caption].
- The peak-background split applied to massive haloes at percent precision (arXiv:0906.1314).
- The non-linear matter spectrum put in the two-halo term, which "can be extremely wrong at small scales" (arXiv:2303.08752) [src: Sect. 3.4]; HMcode or halofit used for galaxy, gas or cross spectra (arXiv:2303.08752, Sect. 3.7).
- Very small softening taken as always better: artificial fragmentation in WDM and errors in two-fluid runs (arXiv:2112.05165, Sects. 8.2, 8.6; arXiv:astro-ph/0702575).
- An FDM mass inferred from a single power-law core–halo relation without its dispersion (arXiv:2110.11882; arXiv:2603.07175).
- Baryonic cooling said to raise power at weak-lensing scales, "the naive view": cooling is "the dominant effect only for k ≳ 70 h Mpc⁻¹" (arXiv:1104.1174) [src: abstract].
- The Euler equation of Hui et al. 2017 copied (arXiv:1610.08297, Eq. 25): per Hui 2021 it "has a factor of $\rho^{-1}$ missing in front of the divergence of the stress tensor" (arXiv:2101.11735) [src: footnote 11].

### Relativistic cosmology
<!-- key: relativistic-cosmology -->

Detail: `thcosmo-relativistic-cosmology/skill#errors-that-recur`, `thcosmo-relativistic-cosmology/approximations#gauge-artefacts-and-convention-traps`.

- Bonvin & Durrer's propagation direction (arXiv:1105.5280, Sect. II.A) mixed with Challinor & Lewis's line of sight (arXiv:1105.5292, Sect. III); `[der]` check the sign of every Doppler and dipole term before combining them.
- Convergences defined differently combined: other authors include "additional terms that we are including separately" (arXiv:1105.5292) [src: footnote 3].
- A constant bias applied to the Newtonian-gauge density on large scales, where "it is still important to use the correct Newtonian gauge density source" (arXiv:1105.5292) [src: Sect. V.A]; only the $\partial\mathbf{v}/\partial\chi$ term kept for all sources, where the source velocity terms "nearly cancel" [src: Sect. V.A].
- The odd-multipole signal called a pure test of general relativity, while lensing and evolution, "generally considered 'Newtonian'", contribute (arXiv:1309.1321) [src: abstract].
- A multipole copied with or without the $i^{\ell}$ factor (arXiv:1709.09730) [src: footnote 3].
- A large non-Newtonian lensing bias of the mean flux or of constant-redshift areas claimed (arXiv:1503.08506) [src: abstract]; ray tracing finds the source-averaged amplification compatible with unity (arXiv:2012.07802) [src: abstract].
- Global backreaction read off a periodic Newtonian simulation, where it vanishes by construction (arXiv:1112.5335, Sect. 2.5).
- The giant LTB void presented as a live alternative to dark energy: kSZ rules out "the adiabatic void model" (arXiv:1009.3967) and, with free bang time, supernovae, the small-angle CMB, the local Hubble rate and kSZ together rule out "simple LTB models" (arXiv:1108.2222) as explanations of dark energy [src: abstracts].
- Factors of 2 in second-order quantities: "several publications expand $\Phi=\Phi^{(1)}+\frac{1}{2}\Phi^{(2)}$", Di Dio et al. do not (arXiv:1510.04202) [src: Sect. 2.1, text after Eq. 2.4 (PDF v2)]. <!-- num: not a value -->

### Cosmological perturbations
<!-- key: cosmological-perturbations -->

Detail: `thcosmo-cosmological-perturbations/skill#errors-that-recur`, `thcosmo-cosmological-perturbations/approximations#convention-traps`, `#gauge-artefacts`.

- ζ or $f_{\rm NL}$ compared between Malik & Wands (arXiv:0809.4944, Eqs. 2.12, 7.61) and Lyth, Malik & Sasaki (arXiv:astro-ph/0411220, Eqs. 5, 37) without the sign of ψ in each metric; Φ = (3/5)ζ from one paper used with Φ = −(3/5)ζ from another (arXiv:0809.4944, Sect. 11, footnote 5, "on large scales in the matter era").
- Ψ = Φ set while an anisotropic stress is present (arXiv:0809.4944, Eq. 8.29), such as the neutrino shear already present in the adiabatic initial conditions (arXiv:astro-ph/9506072, Eq. 96).
- Super-horizon growth of δ in synchronous gauge read as physical: the contrasts are "strongly gauge-dependent" (arXiv:astro-ph/9506072) [src: Sect. 8]; growth of the flat-gauge shear read as an instability (arXiv:0809.4944, Sect. 7.2.1).
- τ read as conformal time in Malik & Wands' synchronous-gauge paragraph, where it is cosmic time (arXiv:0809.4944, Sect. 7.3).
- The Newtonian gauge called "the Poisson gauge" when vectors or tensors are present (arXiv:0809.4944, Sect. 7.1.1; arXiv:2607.06983, Sect. 4.2).
- Angular-diameter distances subtracted between two redshifts, or Hogg's Eq. 19 used for negative $\Omega_k$ (arXiv:astro-ph/9905116) [src: Sect. 6].
- General-relativity initial conditions used in a modified-gravity Boltzmann code: theory-consistent ones give "significant deviations" in the CMB spectra for the models studied (arXiv:2506.17411) [src: abstract].
- Large-scale white noise in the primordial spectrum taken as established: Ireland argues that it does not reach $R_2$ (arXiv:2608.09897) [src: abstract].

### Thermal history
<!-- key: thermal-history -->

Detail: `thcosmo-thermal-history/skill#errors-that-recur`, `thcosmo-thermal-history/approximations#convention-traps`.

- $g_\star=106.75$ used above the electroweak scale (arXiv:1803.01038) [src: abstract].
- $N_{\rm eff}=3.046$ (arXiv:1505.01076, footnote 1) quoted instead of $3.0440\pm0.0002$ (arXiv:2012.02726) [src: abstract].
- $z$ in a BBN paper read as a redshift: it is $a(T)T$ (arXiv:1801.08023, Eq. 27); η read as the baryon-to-photon ratio next to Eq. 125 of the same paper, where it is the Sommerfeld parameter.
- Forward and reverse weak rates corrected by different relative amounts, which breaks detailed balance (arXiv:1801.08023, Eq. 86).
- The step in $g_\star$ of Husdal's "simple model" (arXiv:1609.04979, Sect. 8) taken as the Standard-Model result; Saikawa & Shirai describe "the continuous nature of the QCD crossover" (arXiv:1803.01038) [src: abstract].
- Photoionisation at $T_{\rm M}$ (arXiv:astro-ph/9909275, Sect. 3) and at $T_{\rm r}$ (arXiv:1011.3758, Eq. 2) mixed between codes without saying which.
- The D/H–CMB comparison called settled without the code and the dd rates (arXiv:2104.11148; arXiv:2011.11537).

### CMB physics
<!-- key: cmb-physics -->

Detail: `thcosmo-cmb-physics/skill#errors-that-recur`, `thcosmo-cmb-physics/approximations#convention-traps`.

- A lensed-spectrum formula copied between Lewis & Challinor, whose tilde marks the lensed field (arXiv:astro-ph/0601594) [src: Sect. 3, inline, last paragraph before Sect. 3.1], and Bianchini & Maniyar, whose tilde marks the unlensed one (arXiv:2501.13913) [src: Sect. 2.1, Eq. 3], without swapping the tildes.
- τ read as the optical depth in Zaldarriaga & Seljak (arXiv:astro-ph/9609170) [src: Sect. III, text after Eq. 11], where it is conformal time and the optical depth is κ.
- The sign of U or of the polarisation angle flipped between the IAU and CMB conventions, which give "the opposite sign convention for U and PA" (arXiv:2202.13919) [src: section "E- and B-mode polarisation and parity"]; the sign of the birefringence angle taken without the coupling as written [src: section "Rotation of the plane of linear polarisation"].
- E/B and G/C spectra mixed without $a_{(\ell m)}^{\rm G}=a_{\ell m}^{\rm E}/\sqrt{2}$ (arXiv:1510.06042) [src: Sect. 4.1, inline].
- The cluster y of Bianchini & Maniyar (arXiv:2501.13913, Sect. 3.1.1, Eq. 16), which integrates $T_e$, used where Chluba's cosmological y (arXiv:2502.05188, Sect. 4.1, Eq. 17), which integrates $T_e-T_z$, is meant.
- The non-relativistic tSZ spectrum used for hot clusters: one "has to go beyond the lowest orders" for $k_{\rm B}T_{\rm e}\gtrsim 5\,{\rm keV}$ (arXiv:2502.05188) [src: Sect. 3.2, inline, paragraph after Eq. 4].
- The CMB τ treated as model independent, or the Planck low-ℓ τ as settled (`thcosmo-cmb-physics/open-questions`; arXiv:2504.16932, arXiv:2508.21069, arXiv:2607.26373).

### Fundamental theory
<!-- key: fundamental-theory -->

Detail: `thcosmo-fundamental-theory/skill#errors-that-recur`, `thcosmo-fundamental-theory/approximations#convention-traps`.

- The KKLT-type vacua of 2024 and 2026 called established: both papers present candidates "at leading order in the α′ and g_s expansions" (arXiv:2406.13751; arXiv:2612.06295) [src: abstracts].
- The de Sitter conjecture said to exclude KKLT: its asymptotic version "does not constrain KKLT-like constructions [108] since those vacua are not at parametric control" (arXiv:2102.01111) [src: Sect. 9.1]. The TCC said to forbid de Sitter space: it "forbids long-lived meta-stable dS spaces, but allows sufficiently short-lived ones" (arXiv:1909.11063) [src: abstract].
- A swampland conjecture used as a theorem or out of its regime: Ooguri et al. "provide evidence for the refined conjecture only in parametrically controlled regimes of string theory", though they find it "natural to conjecture that it holds more generally" (arXiv:1810.05506) [src: text after Eq. 3]; the constant $c=\sqrt{2}$ of the strong version holds, in 4d, for field-space asymptotics (arXiv:2603.25797) [src: Eq. 2.77 and text before it]. <!-- eq: notation -->
- A no-go theorem quoted without its assumptions: the bound of Hertzberg et al. against inflation is for type IIA Calabi–Yau compactifications "with only standard NS-NS 3-form flux, R-R fluxes, D6-branes and O6-planes at large volume and small string coupling", and extra ingredients such as NS5-branes or geometric or non-geometric NS-NS fluxes evade the assumptions (arXiv:0711.2512) [src: abstract].
- A no-boundary weight quoted without its lapse contour: in minisuperspace with a positive cosmological constant, one Lorentzian integral gives "precisely the inverse of the famous Hartle-Hawking result" (arXiv:1703.02076) [src: abstract], another recovers the standard no-boundary wave function "with its contour defined by Picard-Lefschetz theory" (arXiv:1705.05340) [src: abstract].
- The LQC effective equation treated as an effective field theory: it "tracks the trajectory followed by the peak" of sharply peaked states, and "in LQC one does not integrate out ultraviolet modes beyond a cutoff" (arXiv:2612.10143) [src: Sect. 2.2].
- The red tilt called unique to inflation: it "is naturally obtained in several bouncing models, in particular in string gas cosmology and in the matter bounce" (arXiv:1603.05834) [src: Sect. VI].
- A bounce declared stable from its NEC-violating phase alone: in the examples based on the cubic Galileon action the singular behaviour comes "either shortly before or shortly after the NEC-violating phase" (arXiv:1609.01253) [src: Sect. 1].
- The comoving curvature perturbation of the original, single-field ekpyrotic collapse taken as flat: with the gravitational back-reaction included, Lyth finds its spectrum during collapse "strongly scale-dependent with negligible magnitude" (arXiv:hep-ph/0106153) [src: abstract].
- $\ell_s$ and $M_s$ moved between papers without checking the factors of 2π, or Baumann & McAllister cited with the equation numbers of the arXiv HTML instead of the printed ones (arXiv:1404.2601) [src: Notation and Conventions]. <!-- num: not a value -->

### Cosmic dawn and the intergalactic medium
<!-- key: cosmic-dawn-and-the-intergalactic-medium -->

Detail: `thcosmo-cosmic-dawn-igm/skill#errors-that-recur`, `thcosmo-cosmic-dawn-igm/approximations#convention-traps`.

- The slope of the temperature–density relation explained by adiabatic processes, or by photoheating balanced against adiabatic cooling, which McQuinn & Upton Sanderbeck say "gives the correct result from an incorrect insight" (arXiv:1505.07875) [src: Sect. 6].
- The approximate damping-wing formula used far from resonance: for a source at $z=9$ the correction to the optical depth is about 20 % at $\Delta\lambda/\lambda=0.02$ and a factor of 2 at 0.06 (arXiv:astro-ph/9708253) [src: Sect. 2, text after Eq. 2].
- A Gunn–Peterson trough taken as proof of a neutral medium: alone it "does not prove that a source is being observed behind neutral IGM" (arXiv:astro-ph/9708253) [src: Sect. 2, text after Eq. 2].
- The −165 mK floor of the global signal quoted without its ingredients: standard astrophysical models with Lyα and CMB heating (arXiv:2101.01777) [src: abstract; Sect. 6], the CMB term being disputed (arXiv:2105.14516) [src: Sect. 2, text after Eq. 4].
- Lyα recoil heating computed in the diffusion approximation without a caveat: for point continuum sources at $z=10$ in gas at 10 K it is "a factor 3.8 too large" (arXiv:2607.03400) [src: Sect. 3 (PDF v1)]. For the exponent of $S_\alpha$ see `stale-claims.md#errata-in-sources`.
- The EDGES profile treated as an established signal: SARAS 3 rejects its best fit with 95.3 % confidence (arXiv:2112.06778) [src: abstract].
- Clumping factors with different definitions compared, or combined with an escape fraction defined at another boundary: the two "are not independent" (arXiv:2208.02260) [src: Sect. 5.1, text after Eq. 36]; in the LUMINA simulation the density-only prescription overpredicts the instantaneous recombination rate by factors of 1.34 at $z\simeq8$ and 2.02 at $z\simeq5$ (arXiv:2606.18382) [src: abstract].
- A small photon error taken to mean a small error on the large-scale 21 cm power: in conservative excursion-set implementations with cells of 5–10 $h^{-1}$cMpc the H I bias can be non-converged by as much as about 20–25 % with a photon non-conservation of only about 3–4 % (arXiv:1807.00836) [src: abstract].
- A forest bias quoted without its field and its sign convention: the bias of $F/\bar{F}-1$ is that of $F$ divided by the mean flux (arXiv:1201.0594) [src: Sect. 2.4, text after Eq. 2.17 (PDF v1)], and the velocity-gradient variable η carries a minus sign in arXiv:1506.04519 (Eq. 2.2) and none in arXiv:2309.10133 (Eq. 3.5). <!-- eq: notation -->
- A fitted minimum halo mass for Population III stars used outside the fluxes and streaming velocities it was calibrated on, where it can fall with increasing Lyman–Werner flux, "physically strange" (arXiv:2501.17540) [src: Sect. 3.2]; peculiar velocities left out of a 21 cm forest power spectrum used for dark matter (arXiv:2412.06879) [src: Appendix B].

### Tensions and model building
<!-- key: tensions-and-model-building -->

Detail: `thcosmo-tensions-model-building/skill#errors-that-recur`, `thcosmo-tensions-model-building/approximations#convention-traps`, `#what-a-referee-checks-in-a-tension-paper`.

- "The tension falls to N σ" without the dataset, the local value and the metric: one model, dark matter decaying near equality with a free constant $w_0$, is ∼ 2.2σ from SH0ES and ∼ 2.9σ from H0DN (arXiv:2605.26050) [src: abstract; Sect. IV (PDF v1)].
- An $H_0$ prior used for a model with a feature at very low redshift: a hockey-stick dark energy fitted that way is 0.5σ from the local $H_0$ and 4.9σ from the local $M_B$ (arXiv:2101.08641) [src: Table 3 (PDF v3)]. The $M_B$ prior must be the one of the supernova sample in the fit [src: Sect. 6].
- A shorter sound horizon presented as the solution: a model "which only reduces $r_\star$ can never fully resolve the Hubble tension while remaining consistent with other cosmological datasets" (arXiv:2010.04158) [src: abstract].
- A model called a solution because its error on $H_0$ grew: three models of Khalife et al. pass "only thanks to a larger error bar on $H_0$ rather than predicting a larger mean value for it" (arXiv:2312.09814) [src: Sect. 2 (PDF v3)].
- The 2020 full-shape limits on axion-like early dark energy quoted without the later correction of the BOSS window-function normalisation, which moves the bound with Planck from $f_{\rm EDE}<0.054$ to < 0.083 (95 % C.L.) (arXiv:2208.05930) [src: abstract].
- A verdict on one early dark energy carried over to another: the model "very strongly rejected" by the evidence in arXiv:2609.05410 is a unified fluid of the Doran–Robbers class, not the axion-like field [src: abstract; Sect. II.1 (PDF v2)].
- A posterior limit on a fraction such as $f_{\rm EDE}$ read as an exclusion by the data, without a profile likelihood: it can be driven "by the large fraction of prior volume where the model is indistinguishable from ΛCDM" (arXiv:2505.08051) [src: discussion of the profile likelihood, before the conclusions (PDF v2)]. An evidence ratio quoted without its prior ranges is the same slip on the other side: the evidence "depends strongly on the choice of prior density" [sec: arXiv:2504.01669, Sect. 3.1.7 (PDF v3)].
- Medals of the $H_0$ Olympics (arXiv:2107.10291) compared with the results of the World Cup (arXiv:2607.13282): the data, the local value, the metrics and the thresholds differ, and the first prints the ΔAIC of the model minus ΛCDM [src: Eq. 5], the second −ΔAIC [src: Table I (PDF v1)].
- A preference for modified recombination in fits with DESI read as evidence about recombination: it "reflects the discrepancy between the CMB and BAO, rather than independent evidence for departures from standard recombination physics" (arXiv:2611.32857) [src: abstract]. Evidence for evolving dark energy quoted without its early-universe assumption: it is "conditioned on whatever early universe physics is assumed" (arXiv:2608.07654) [src: conclusions (PDF v1)].
- A negative neutrino mass quoted without its definition: some rescale the CMB lensing spectrum with no neutrino contribution to $\Omega_m$ (arXiv:2405.00836) [src: Sect. 2.2], others separate geometry from growth (arXiv:2610.20977) [src: abstract].
- An $S_8$ value applied to a model in place of the lensing likelihood: for decaying dark matter without external priors on $A_s$ and $n_s$, the scales KiDS-1000 measures best do "not exactly match the $S_8$ kernel" (arXiv:2505.20193) [src: abstract].
- The ≲ 2 % limit on the gain in $H_0$ from late-time physics called nonparametric: only the part of the integral below $z=2.33$ is, the rest is estimated within ΛCDM, and in the "maximally permissive" case within wCDM the limit is 3.67 % at 95 % (arXiv:2607.21244) [src: Sect. V; Table II (PDF v3)].
