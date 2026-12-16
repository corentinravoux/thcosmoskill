# Results on the thermal history

Scope: results that hold independently of one departure from the standard model: Standard-Model thermodynamic and BBN predictions with their quoted precision, the size of weak-rate and recombination corrections, the accuracy of recombination codes, results on the freeze-out method; then the history of key results.

Snapshot: 2026-12-03

## Standard-Model thermodynamics
<!-- key: standard-model-thermodynamics -->

| Result | Assumptions as the paper states them | Paper and place |
|---|---|---|
| $g_{*\rho}$ and $g_{*s}$ "do not reach the commonly used value $g_{*\rho}=g_{*s}=106.75$ even at temperature much higher than the critical temperature of the electroweak crossover" | Standard Model, "collecting recent results of perturbative and non-perturbative analysis of thermodynamic quantities" (abstract); the deficit "can be straightforwardly understood in terms of perturbative corrections in the pressure" | Saikawa & Shirai 2018, arXiv:1803.01038 [src: Sect. 3.4, paragraph beginning "Intriguingly", inline] |
| late-time $g_{\rm*s,\mathrm{fin}}\simeq 3.931$ from $z_{\rm in}=1.00003$ and $z_{\rm fin}=1.39779$ [src: Sect. 3.1, inline, text after Eq. 3.17], adopted with a 0.1 % uncertainty [src: text before Eq. 3.18] | "the following naive argument based on the conservation of entropy" (their Eq. 3.6); $z_{\rm in}$ from their Ref. 74 and $z_{\rm fin}$ from the numerical calculation of their Ref. 73; leading-order finite-temperature QED corrections to the electron and photon masses, the momentum-dependent term neglected "as suggested in Ref. [71]"; muons neglected, which they estimate at 0.1 % | Saikawa & Shirai 2018, arXiv:1803.01038 [src: Sect. 3.1; Refs. 73 and 74 named in the text after Eq. 3.4 and before Eq. 3.6] |
| uncertainty of $g_{*i}(T)$ below 10 MeV taken as $\pm 0.1\,\%$, "by simply multiplying the functions (3.26) and (3.27) by a factor 1.001 or 0.999" | $T<10$ MeV, the modified functions of their Eqs. 3.26–3.27 | arXiv:1803.01038 [src: Sect. 3.1, text after Fig. 1] |
| instantaneous-decoupling limit $1/z_{0}^{\rm stand}=(4/11)^{1/3}$ for $T_\nu/T$, "the celebrated result of instantaneous decoupling" | no incomplete neutrino decoupling, no QED plasma effects | Pitrou et al. 2018, arXiv:1801.08023 [src: Sect. II.B, inline, text after Eq. 32] |

- At a temperature equal to its mass, a species with one internal degree of freedom ($g=1$, $\mu=0$) contributes to the energy density "approximately 0.9 for bosons and 0.8 for fermions, compared to that of the photon"; for number density, pressure and entropy "they are a little lower" (Husdal 2016, arXiv:1609.04979) [src: Sect. 4.5, text after Eq. 23].

## Standard BBN predictions and corrections
<!-- key: standard-bbn-predictions-and-corrections -->

| Result | Assumptions as the paper states them | Paper and place |
|---|---|---|
| helium-4 mass fraction $0.24709\pm 0.00017$, the authors claiming "a $10^{-4}$ accuracy" | "when including the uncertainty on the neutron lifetime"; radiative, finite-nucleon-mass, finite-temperature radiative, weak-magnetism and QED plasma corrections "for the first time all included and calculated in a self consistent way", plus incomplete neutrino decoupling | Pitrou et al. 2018, arXiv:1801.08023 [src: abstract] |
| total relative weak-rate correction $\delta\Gamma_{n\to p}/\bar{\Gamma}_{n\to p}\simeq-0.023$ around $T\simeq 3.3\times 10^{9}$ K, which by their rule (6) "should lead to $\Delta Y_{\rm P}^{(4)}\simeq 42$, quite in nice agreement with the total correction $\Delta Y_{\rm P}^{(4)}\simeq 44.7$" reported in their Sect. V.C | all corrections of their Eq. 120, $K$ recalibrated on neutron decay | arXiv:1801.08023 [src: Sect. III.J] |
| finite-temperature radiative corrections $\Delta Y_{p}\sim 0.0004$; electron-mass corrections $\Delta Y_{p}\sim -0.0001$; neutrino heating by $e^{+}e^{-}$ annihilation $\Delta Y_{p}\sim 0.0002$; finite nucleon mass added as $\Delta Y_p=+0.0012$ | the first three are quoted from their Ref. 61 and were neglected in their code, "because the overall contribution of all other effects is relatively insignificant" | Cyburt et al. 2015, arXiv:1505.01076 [src: Sect. II.B, inline] |
| $\Delta{Y_{\rm P}}\approx(1.5\times 10^{-3})\frac{\Delta\langle\sigma{v}\rangle}{\langle\sigma{v}\rangle}$ for each of 1H(n,γ)2H, D(d,n)3He, D(d,p)3H, and $\Delta{Y_{\rm P}}\approx 0.18\Delta\tau_{n}/\tau_{n}$ | sensitivities quoted from Coc et al. (2015) and Cyburt (2004) and from their Eq. 6 | arXiv:1801.08023 [src: Sect. IV.C, Eq. 142 and text after] |
| first-principles $^7$Be weak rates give a $^7$Be half-life of "about two days under BBN conditions, nearly one order of magnitude different from phenomenological predictions"; EC, PC and β⁺ decay give "only percent-level corrections to the dominant 7Be(n,p)7Li channel and cannot resolve the cosmological lithium problem" | perturbation theory with explicit hadronic and leptonic currents; thermally averaged nuclear rates over $10 < kT < 100$ keV | Taioli et al. 2026, arXiv:2601.12438 [src: abstract] |
| non-Maxwellian particles "can selectively affect the element abundances, e.g., improve the prediction on 7Li/H by ~1.5%", leaving helium-4 unchanged, and "are unable to significantly change the standard picture of BBN in general" | both fast and slow non-Maxwellian particles in the reaction network | Voronchev 2025, arXiv:2511.15158 [src: abstract] |
| when $\Delta N_{\rm eff}$ is free, "it dominates the theoretical uncertainty of the helium-4 abundance" | PRyMordial, two rate compilations and two weak-rate normalisation schemes, 14 parameters and 63 rates varied; ΔN_eff uncertainty from a CMB+BAO+BBN 2026 combination | Burns 2026, arXiv:2603.22414 [src: abstract] |

- PRIMAT's network has "59 nuclides from neutron to 23Na", 391 reactions and 33 β-decays (arXiv:1801.08023) [src: Sect. IV.C]; Burns's atlas varies 63 thermonuclear rates (arXiv:2603.22414) [src: abstract]. <!-- num: not a value -->

## Freeze-out beyond kinetic equilibrium
<!-- key: freeze-out-beyond-kinetic-equilibrium -->

| Result | Assumptions as the paper states them | Paper and place |
|---|---|---|
| relic density of Scalar Singlet dark matter "that differs by up to an order of magnitude from the standard treatment" | kinetic decoupling early enough to matter during freeze-out; full phase-space and coupled-moment solutions | Binder et al. 2017, arXiv:1706.07433 [src: Sect. I, third paragraph; Sect. V] |
| the standard treatment "significantly underestimates the relic abundance below the resonance"; largest for fermions with pseudoscalar couplings, "factor of 10 in terms of the coupling"; "up to a factor of 2" for scalar and vector | Higgs-portal models "in the resonant regime"; negligible difference for the fermionic case "with a purely scalar portal coupling" | Arcadi et al. 2026, arXiv:2611.28230 [src: abstract] |

## Recombination: size of corrections and accuracy of codes
<!-- key: recombination-size-of-corrections-and-accuracy -->

| Result | Assumptions as the paper states them | Paper and place |
|---|---|---|
| $x_e$ "approximately 10% smaller for redshifts <~800" than earlier calculations; He I recombination "much slower than previously thought" | line-by-line multi-level treatment of H, He I and He II | Seager, Sasselov & Scott 1999, arXiv:astro-ph/9909275 [src: abstract] |
| these changes "can affect the predicted power spectrum of microwave anisotropies at the few percent level"; molecular and ionic species, complete heating and cooling, collisions and secondary distortions "produce negligible change to x_e" | several hundred levels of H, He I and He II | Seager, Sasselov & Scott 1999, arXiv:astro-ph/9912182 [src: abstract] |
| RECFAST fudge factor $F=1.14$ to match the multi-level result | Peebles-type equation of that paper | arXiv:astro-ph/9909275 [src: Sect. 3] |
| parameters must be known "to better than ten per cent for He I and one per cent for H" for negligible effects; the H fudge factor "to speed up low redshift recombination by 14 per cent appears to be sufficient for Planck" | **forecast**: CosmoMC with Planck forecast data, two RECFAST fudge parameters | Wong, Moss & Scott 2007, arXiv:0711.1357 [src: abstract] |
| 2s–1s Raman scattering delays recombination by "DN_e/N_e~0.9% at z~920" | effective 400-shell multi-level atom with Lyman-series radiative transfer; "in agreement with earlier computations" | Chluba & Thomas 2010, arXiv:1010.3631 [src: abstract] |
| HyRec computes a full recombination history in "$\sim 2$ seconds" | effective multilevel atom, radiative transfer as in their Sects. IV–V | Ali-Haïmoud & Hirata 2010, arXiv:1011.3758 [src: abstract, inline] |
| HyRec-2 runs "in under one millisecond on a standard laptop" with "no noticeable bias in any cosmological parameters even in the case of an ideal cosmic-variance limited experiment up to $\ell$ = 5000" | effective 4-level atom with a tabulated Lyα-escape correction, valid "over the full 99.7% confidence region of cosmological parameters currently allowed by Planck" | Lee & Ali-Haïmoud 2020, arXiv:2007.14114 [src: abstract] |
| multilevel codes give the electron fraction "with precision better than 0.1 % ... down to $z\approx 500$" | the authors list RECFAST, RICO, CosmoRec, HyRec and ATLANT with their papers | Galli & Palla 2013, arXiv:1211.3319 [src: Sect. 3.3.1, second paragraph, inline] |

- Shaw & Chluba 2011 ask "how previously neglected physical processes in the recombination model of Recfast affect the determination of key cosmological parameters", "for the first time performing a model-by-model computation of the recombination problem" (arXiv:1102.3683) [src: abstract]; the abstract gives no number.

## History of key results
<!-- key: history-of-key-results -->

| Year | Result | Status | Paper |
|---|---|---|---|
| 1968 | "simple two-level approximation ($n=1$, $n\geq 2$) plus continuum"; residual ionisation "$2\times 10^{-5}$ – $2\times 10^{-4}$ depending on the present-day value of the mass density" | refined later "without however changing the basic concepts" | Peebles; Zel'dovich et al., as reported by Galli & Palla, arXiv:1211.3319 [src: Sect. 3.3.1, first paragraph, inline] |
| 1999 | multi-level atom, $x_e$ "approximately 10% smaller for redshifts <~800", He I recombination "much slower than previously thought"; RECFAST with $F=1.14$ | RECFAST "updated by Wong, Moss & Scott 2008 and Scott & Moss 2009", as listed by Galli & Palla, arXiv:1211.3319 [src: Sect. 3.3.1, second paragraph] | Seager et al., arXiv:astro-ph/9909275, arXiv:astro-ph/9912182 [src: abstract]; $F=1.14$ in arXiv:astro-ph/9909275 [src: Sect. 3, paragraph on $\alpha_{\rm H}$] |
| 2007 | He I speed-up parameter added to RECFAST; accuracy requirements for Planck (**forecast**) | — | Wong et al., arXiv:0711.1357 [src: abstract] |
| 2010 | two-photon, Raman and radiative-transfer corrections: Chluba & Thomas, "a major step towards" CosmoRec; HyRec | HyRec and CosmoRec called "the state-of-the-art codes" by Lee & Ali-Haïmoud 2020, arXiv:2007.14114 [src: abstract] | Chluba & Thomas, arXiv:1010.3631; Ali-Haïmoud & Hirata, arXiv:1011.3758 [src: abstract] |
| 2015 | standard BBN with NACRE-II rates, tree-level weak rates plus selected corrections; SM $N_{\rm eff}$ written as 3.046 | $N_{\rm eff}$ value superseded by $3.0440 \pm 0.0002$ (Bennett et al. 2020, arXiv:2012.02726) [src: abstract] | Cyburt et al., arXiv:1505.01076 [src: Sect. II.A, footnote 1; Sect. II.B] |
| 2018 | weak-rate corrections all included and calculated self-consistently; $Y_{\rm P}=0.24709\pm 0.00017$; PRIMAT | PRyMordial "implements all of these corrections, following the treatment in PRIMAT" (arXiv:2307.07061) [src: Sect. 2.2, text after the list of refinements] | Pitrou et al., arXiv:1801.08023 [src: abstract] |
| 2018 | $g_\star$ "remain smaller than the commonly used value 106.75 even at temperature much higher than the critical temperature of the electroweak crossover" | no 2025–2026 revision found in this run's search | Saikawa & Shirai, arXiv:1803.01038 [src: abstract] |
| 2020 | HyRec-2, "holding the same accuracy as the state-of-the-art codes HYREC and COSMOREC" and running "in under one millisecond on a standard laptop" | — | Lee & Ali-Haïmoud, arXiv:2007.14114 [src: abstract] |
| 2021 | D/H differs between PRIMAT and PArthENoPE with the same D(p,γ) rate; traced, citing Pisanti et al., to the dd rates | open (`open-questions.md`) | Pitrou et al., arXiv:2104.11148 [src: main text, fifth and seventh paragraphs]; Pisanti et al., arXiv:2011.11537 [src: abstract] |
