# Approximations in the thermal history

Scope: the approximations that thermodynamics, freeze-out calculations, BBN and recombination codes rely on, the regime in which a paper validates each, how each fails, convention traps and numerical issues, and the referee checklist.

Snapshot: 2026-12-03

## Ideal-gas effective degrees of freedom
<!-- key: ideal-gas-effective-degrees-of-freedom -->

- **Assumes:** non-interacting species in common thermal equilibrium; Husdal's sums over species "are only valid for a system in thermal equilibrium (i.e., all the particles have the same temperature)" (arXiv:1609.04979) [src: Sect. 4.5, last paragraph], and viscous effects are neglected [src: Sect. 2, last paragraph].
- **Validated:** Saikawa & Shirai quote a $\pm 0.1\,\%$ band on their fitted $g_{*i}(T)$ below 10 MeV (arXiv:1803.01038) [src: Sect. 3.1, text after Fig. 1].
- **Fails:** with interactions the Standard-Model values stay below 106.75 even well above the electroweak crossover, a deficit that "can be straightforwardly understood in terms of perturbative corrections in the pressure" (arXiv:1803.01038) [src: Sect. 3.4, paragraph beginning "Intriguingly"]; at the QCD transition, a step in $g_\star$ at a chosen $T_c$ (Husdal's "simple model", arXiv:1609.04979, Sect. 8) differs from the continuous crossover that Saikawa & Shirai use (arXiv:1803.01038) [src: abstract].
- **Cite:** Saikawa & Shirai (arXiv:1803.01038); Husdal (arXiv:1609.04979) for definitions.

## Entropy conservation and instantaneous decoupling
<!-- key: entropy-conservation-and-instantaneous -->

- **Assumes:** total entropy conserved when, for every species, "either the chemical potential is negligible $\mu_{i}\ll T$ or the number of particles is conserved" (Pitrou et al., arXiv:1801.08023) [src: Sect. II.1.5, text after Eq. 19]; neutrinos taken as "totally decoupled" during nucleosynthesis in a first approximation [src: Sect. II.1.5].
- **Validated:** Pitrou et al. evaluate the electron and positron chemical potentials and "show they are completely negligible" (their App. A.2) [src: Sect. II.1.5].
- **Fails:** Pitrou et al. add QED corrections to the plasma thermodynamics and incomplete neutrino decoupling to the value $(11/4)^{1/3}$ of their Eq. 31 (arXiv:1801.08023) [src: Sects. II.5–II.6]; Saikawa & Shirai use $z_{\rm fin}=1.39779$ in their finite-temperature QED treatment (arXiv:1803.01038) [src: Sect. 3.1, inline]. The neutrino side is in `thcosmo-neutrinos-light-relics`.
- **Cite:** Pitrou et al. (arXiv:1801.08023); Bennett et al. (arXiv:2012.02726) for $N_{\rm eff}$.

## Kinetic equilibrium during freeze-out
<!-- key: kinetic-equilibrium-during-freeze-out -->

- **Assumes:** $f_{\chi}=A(T)f_{\chi,{\rm eq}}=\frac{n_{\chi}}{n_{\chi,{\rm eq}}}f_{\chi,{\rm eq}}\,,$ (Binder et al., arXiv:1706.07433) [src: Sect. II.1, Eq. 11] during chemical freeze-out, with Maxwell–Boltzmann statistics [src: Sect. II.1, text after Eq. 11]; "for many WIMP candidates, this is indeed satisfied to a high accuracy and kinetic decoupling typically only happens much later than the chemical decoupling" [src: Sect. I, second paragraph].
- **Validated:** for "many WIMP candidates", as just quoted; the authors say their numerical solution tests the assumption "for the first time" [src: Sect. I, third paragraph].
- **Fails:** when kinetic decoupling "happens so early that it cannot be neglected during the freeze-out process" (arXiv:1706.07433) [src: Sect. I, third paragraph]: up to an order of magnitude for the Scalar Singlet [src: same place]; for Higgs-portal models in the resonant regime, a factor of 10 in the coupling for fermions with pseudoscalar interactions and up to a factor of 2 for scalar and vector cases (arXiv:2611.28230) [src: abstract].
- **Cite:** Binder et al. (arXiv:1706.07433); the Gondolo & Gelmini treatment that it extends is cited there as their Ref. 9.

## Born approximation and corrections to the weak rates
<!-- key: born-approximation-and-corrections-to-the-weak -->

- **Assumes:** "the limit of infinite nucleon-mass at fixed $\mathcal{Q}$", in which "the kinetic energy of the 'infinitely' heavy neutrons and protons may be neglected" (Burns, Tait & Valli, arXiv:2307.07061) [src: Sect. 2.2, text before Eq. 2.13]; Cyburt et al.'s code computes the weak rates "at tree level", which "corresponds to the assumption that the nucleon remains at rest" (arXiv:1505.01076) [src: Sect. II.2].
- **Validated:** "It is enough to consider the weak rates in the Born approximation to estimate the freeze-out temperature" (arXiv:1801.08023) [src: Sect. III.4, first sentence].
- **Fails:** for precision helium; the total relative correction is $\delta\Gamma_{n\to p}/\bar{\Gamma}_{n\to p}\simeq-0.023$ around $T\simeq 3.3\times 10^{9}$ K (arXiv:1801.08023) [src: Sect. III.10]. Corrections must keep detailed balance, Eq. 86 [src: Sect. III.2].
- **Cite:** Pitrou et al. (arXiv:1801.08023).

## Maxwell–Boltzmann nuclei and thermal reaction rates
<!-- key: maxwell-boltzmann-nuclei-and-thermal-reaction -->

- **Assumes:** "the medium is in local thermodynamical equilibrium so that the distribution of ion velocities/energies follows a Maxwell–Boltzmann distribution" (arXiv:1801.08023) [src: Sect. IV.1, text before Eq. 122].
- **Validated:** the size of the error is not quantified in the papers read here, apart from the non-Maxwellian study below.
- **Fails:** reaction products are born non-Maxwellian; Voronchev finds that they "can selectively affect the element abundances", for example improving the 7Li/H prediction by "~1.5%" while leaving helium-4 unchanged, and that they do not "significantly change the standard picture of BBN" (arXiv:2511.15158) [src: abstract].
- **Cite:** Voronchev (arXiv:2511.15158).

## Rate inputs and their statistics
<!-- key: rate-inputs-and-their-statistics -->

- **Assumes:** NACRE-II rates log-normally distributed with parameters set by the "low" and "high" tabulations (Cyburt et al., arXiv:1505.01076) [src: Sect. II.2, Eqs. 5–6]; in PRIMAT, theory (TALYS) for many reactions "in the absence of sufficient experimental data" (arXiv:1801.08023) [src: Sect. IV.3].
- **Fails:** Pitrou et al. 2021 trace the D/H difference between PRIMAT and PArthENoPE, run with the same D(p,γ) rate, to the fitting choices for D(d,n)3He and D(d,p)3H (arXiv:2104.11148) [src: main text, second paragraph], and add that "it is a priori impossible with the current data to determine which one is the most appropriate" [src: same place].
- **Cite:** Pitrou et al. 2021 (arXiv:2104.11148); Pisanti et al. 2021 (arXiv:2011.11537).

## Saha equilibrium and post-Saha expansion
<!-- key: saha-equilibrium-and-post-saha-expansion -->

- **Assumes:** ionisation equilibrium with the radiation; He III → II "has previously been found to be in Saha equilibrium to high accuracy", HyRec citing its Refs. 31 and 34 (arXiv:1011.3758) [src: Sect. VI.1, first sentence].
- **Validated:** HyRec switches from post-Saha to the ODE at $\Delta x_e=5\times 10^{-4}$ for He II → I, and finds "maximum changes of $\sim 3\times 10^{-4}$ in the free electron fraction" when switching at $10^{-5}$ instead (arXiv:1011.3758) [src: Sect. VI.2, last sentence, inline].
- **Fails:** He II → I "is a highly non-equilibrium process" (arXiv:1011.3758) [src: Sect. VI.2, first sentence]; hydrogen at $z\lesssim 700$, where "the free electron fraction is many orders of magnitude above the value it would have in Saha equilibrium" [src: Sect. II.2].
- **Cite:** Ali-Haïmoud & Hirata (arXiv:1011.3758).

## Effective three-level atom and fudge factors
<!-- key: effective-three-level-atom-and-fudge-factors -->

- **Assumes:** excited states in Boltzmann equilibrium among themselves and $n=2$ in steady state (arXiv:1011.3758) [src: Sect. II.1, text before Eqs. 7 and 8].
- **Validated:** "a good approximation" but "not sufficiently accurate for high-precision cosmology" [src: Sect. II.1, last paragraph]; for varying $\alpha_{\rm EM}$ and $m_e$, Recfast++'s three-level treatment "can be used to accurately represent the full computation of CosmoRec" (arXiv:1705.03925) [src: abstract].
- **Fails:** at late times the Boltzmann equilibrium of excited states "brakes down" (as printed) "because of the decrease in the radiation temperature", and a full multilevel calculation is needed (arXiv:1011.3758) [src: Sect. II.2, paragraph on $z\lesssim 700$]; RECFAST compensates with $F=1.14$ (arXiv:astro-ph/9909275) [src: Sect. 3] and a He I parameter (arXiv:0711.1357) [src: abstract].
- **Cite:** Seager et al. (arXiv:astro-ph/9909275); Wong et al. (arXiv:0711.1357); Ali-Haïmoud & Hirata (arXiv:1011.3758).

## Sobolev escape and on-the-spot treatments
<!-- key: sobolev-escape-and-on-the-spot-treatments -->

- **Assumes:** Lyα escape at the rate of Eq. 5 of HyRec, derived "in the Sobolev approximation, in the limit of large Sobolev optical depth" (arXiv:1011.3758) [src: Sect. II.1, text after Eq. 5]; for helium, feedback between the 584 and 591 Å lines "within the on-the-spot approximation" [src: abstract].
- **Validated:** HyRec adds "a full radiative transfer calculation" of two-photon transitions and Lyα frequency diffusion for hydrogen [src: abstract]; HyRec-2 tabulates a correction to the Lyα escape rate computed with HyRec (arXiv:2007.14114) [src: abstract].
- **Fails:** for the He I] 591 Å line, whose Sobolev optical depth is "of order unity", "the full Sobolev escape probability formula must be used" (arXiv:1011.3758) [src: Sect. VI.3, list]; Krasnov & Nedelko propose a further correction from atom motions (arXiv:2610.21992) [src: abstract].
- **Cite:** Ali-Haïmoud & Hirata (arXiv:1011.3758); Chluba & Thomas (arXiv:1010.3631).

## On-the-spot energy deposition
<!-- key: on-the-spot-energy-deposition -->

- **Assumes:** annihilation energy deposited where and when injected; Padmanabhan & Finkbeiner "argue that this simple 'on the spot' modification is a good approximation" (arXiv:astro-ph/0503486) [src: abstract].
- **Fails:** deposition is delayed and energy-dependent; Slatyer's $f_\mathrm{eff}$ tables for keV–TeV injections, validated "using principal component analysis", replace a single efficiency (arXiv:1506.03811) [src: abstract].
- **Cite:** Slatyer (arXiv:1506.03811).

## Convention traps
<!-- key: convention-traps -->

- **The symbol $z$:** comoving temperature $a(T)T$ in Pitrou et al. (arXiv:1801.08023, Eq. 27) and Saikawa & Shirai (arXiv:1803.01038, Sect. 3.1), mass over temperature $m_jc^2/k_BT$ inside Husdal's integrals (arXiv:1609.04979, Eqs. 20–22), redshift in every recombination paper. <!-- num: not a value -->
- **The symbol η:** baryon-to-photon ratio and Sommerfeld parameter in the same BBN review (arXiv:1801.08023, Sect. II.1.5 and Eq. 125). <!-- num: not a value -->
- **The name $g_\star$:** Husdal's $g_{\star\epsilon}$, "which in most textbooks is just called $g_\star$" (arXiv:1609.04979) [src: Sect. 2]; Saikawa & Shirai write $g_{*\rho}$ (arXiv:1803.01038, Eq. 1.2); Binder et al. write $g^{s}_{\rm eff}$ for the entropy degrees of freedom (arXiv:1706.07433, Eq. 18). <!-- num: not a value -->
- **The factor E in the Boltzmann equation:** Pitrou et al.'s Eq. 8 (arXiv:1801.08023) has no factor $E$ on its left side, Binder et al.'s Eq. 1 (arXiv:1706.07433) has one; `[der]` a collision term copied from one into the other is off by that factor.
- **Which temperature in photoionisation:** RECFAST's paper uses $T_{\rm M}$ and warns that "incorrectly using $T_{\rm R}$ ... will cause a small but important difference for high baryon models" (arXiv:astro-ph/9909275) [src: Sect. 3]; HyRec writes $\beta_{\rm B}(T_{\rm r})$ (arXiv:1011.3758, Eq. 2). No paper read in this run settles the difference.
- **$x_e$ normalisation:** the free-electron fraction is normalised to the hydrogen density, and HyRec uses $x_{e}=1+f_{\rm He}+q$ during He III → II (arXiv:1011.3758) [src: Sect. VI.1, text after Eq. 95].
- **Which freeze-out temperature:** the same paper gives $T_F\simeq 0.8$ MeV by equality of rates, about 0.77 MeV by its Eq. 95 criterion and about 0.28 MeV by the onset of pure beta decay (arXiv:1801.08023) [src: Sect. I.3; Sect. III.4].

## Referee checklist
<!-- key: referee-checklist -->

- $g_\star(T)$: source named, interacting Standard-Model values (arXiv:1803.01038) rather than 106.75 above the electroweak scale; the $dg_s/dT$ term kept in the freeze-out equation (arXiv:1706.07433, Eqs. 17–18).
- Freeze-out: kinetic equilibrium checked or the full phase-space equation solved (arXiv:1706.07433, arXiv:2611.28230).
- BBN: code and version, rate compilation (especially D(p,γ), D(d,n), D(d,p)), neutron lifetime, weak-rate corrections and normalisation scheme (arXiv:1801.08023; arXiv:2104.11148; arXiv:2603.22414).
- $N_{\rm eff}$ baseline 3.0440 (arXiv:2012.02726) [src: abstract], not the 3.046 written in arXiv:1505.01076 [src: Sect. II.1, footnote 1].
- Recombination: code and version named, with the corrections it includes (arXiv:1011.3758; arXiv:1010.3631; arXiv:0711.1357), and, for a modified recombination model, the same treatment used for the baseline (arXiv:1705.03925).
- Dark ages: gas temperature including Compton coupling (arXiv:1011.3758, Eq. 12) and a stated decoupling redshift with its source.
