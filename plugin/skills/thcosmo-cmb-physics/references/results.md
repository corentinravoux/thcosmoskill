# Results in CMB physics

Scope: results that hold independently of one model — computed predictions of the standard model of the CMB, theorems on E/B, accuracy of approximations as computed, bounds on distortion parameters, and the history of key results.

Snapshot: 2026-12-03

## Theorems on polarisation and parity
<!-- key: theorems-on-polarisation-and-parity -->

- Scalar perturbations produce no B modes at linear order: "In linear theory, scalar perturbations can produce only G-type polarization and not C-type polarization", while "tensor or vector metric perturbations will produce a mixture of both types", a statement they credit to their Refs. 19, 20 and 31 (their own Letter, Seljak & Zaldarriaga, and work of theirs in preparation) (Kamionkowski, Kosowsky & Stebbins, arXiv:astro-ph/9611125) [src: Sect. II.3]; in E/B language, "density perturbations do not produce B modes to first order" (Hu & Dodelson, arXiv:astro-ph/0110414) [src: Sect. 2.3, last paragraph]. Lewis & Challinor restate it as "Scalar mode perturbations produce no B-mode polarization at linear order" (arXiv:astro-ph/0601594) [src: Sect. 5.3.1, first sentence of the paragraph before Eq. 5.26].
- Parity: $\langle a_{T,l^{\prime}m^{\prime}}^{*}a_{T,lm}\rangle=C_{Tl}\delta_{l^{\prime}l}\delta_{m^{\prime}m}\langle a_{E,l^{\prime}m^{\prime}}^{*}a_{E,lm}\rangle=C_{El}\delta_{l^{\prime}l}\delta_{m^{\prime}m}\langle a_{B,l^{\prime}m^{\prime}}^{*}a_{B,lm}\rangle=C_{Bl}\delta_{l^{\prime}l}\delta_{m^{\prime}m}\langle a_{T,l^{\prime}m^{\prime}}^{*}a_{E,lm}\rangle=C_{Cl}\delta_{l^{\prime}l}\delta_{m^{\prime}m}\langle a_{B,l^{\prime}m^{\prime}}^{*}a_{E,lm}\rangle=\langle a_{B,l^{\prime}m^{\prime}}^{*}a_{T,lm}\rangle=0.$ (Zaldarriaga & Seljak, arXiv:astro-ph/9609170) [src: Sect. II, Eq. 8, five rows], because "B has the opposite parity of T and E" [src: Sect. II, text after Eq. 6]. `[der]` A non-zero EB or TB therefore signals parity violation or a miscalibrated polarisation angle. Komatsu's Eqs. 21–23 give how a rotation β mixes the spectra (arXiv:2202.13919) [src: section "Measuring β from the EB correlation", Eqs. 21–23].
- Polarisation needs a quadrupole: "Only a quadrupole temperature anisotropy in the radiation generates a net linear polarization from Thomson scattering" (Hu & Dodelson, arXiv:astro-ph/0110414) [src: Sect. 3.7, second paragraph]; Stokes V is "absent in cosmological settings" [src: Sect. 2.3, footnote 1].

## Computed predictions of the standard model of the CMB
<!-- key: computed-predictions-of-the-standard-model-of -->

- Polarised fraction: calculations show a rise "to a maximum of about ten percent" with increasing ℓ before damping (Hu & Dodelson, arXiv:astro-ph/0110414) [src: Sect. 3.7, third paragraph].
- Damping scale: "of order $k_{\rm d}s_{*}\approx 10$, leading to a substantial suppression of the oscillations beyond the third peak" (arXiv:astro-ph/0110414) [src: Sect. 3.6, paragraph after Eq. 20].
- Cosmic variance: $\Delta C_{\ell}=\sqrt{2\over 2\ell+1}C_{\ell}\,.$ (Hu & Dodelson, arXiv:astro-ph/0110414) [src: Sect. 2.2, Eq. 4]; with a sky fraction $f_{\rm sky}$ the errors "increase by a factor of $f_{\rm sky}^{-1/2}$" [src: Sect. 2.2, text after Eq. 4].
- Lensing: rms deflections "typically on the order of 2 arcminutes and coherent over degree scales" (Bianchini & Maniyar, arXiv:2501.13913) [src: Sect. 2.1, first paragraph]; lensing of purely scalar E modes gives "a nearly white lensed B-mode spectrum $C_{l}^{B}\sim 2\times 10^{-6}\mu\rm{K}^{2}$", about 5 μK-arcmin in a 1-arcmin pixel (Lewis & Challinor, arXiv:astro-ph/0601594) [src: Sect. 5.4, inline, paragraph "The problem is …" after Eq. 5.53], "For standard constant spectral index ΛCDM models allowed by the current data" [src: Sect. 5.3.1, inline, text after Eq. 5.34]. "Within the base ΛCDM model", CMB lensing "constrains a narrow elongated tube" in the $\sigma_8$–$H_0$–$\Omega_{\rm m}$ subspace, "with the strongest constraint on the combination $\sigma_{8}\Omega_{m}^{0.25}$" (arXiv:2501.13913) [src: Sect. 2.1, second paragraph after Eq. 11].
- Lensing conserves the total temperature variance "since it preserves brightness while altering photon directions" (arXiv:2501.13913) [src: Sect. 2.1, text after Eq. 9].
- Post-Born corrections to the convergence power spectrum are "small, at approximately 0.2%", a value credited to Krause & Hirata 2010 and Pratten & Lewis 2016 (Bianchini & Maniyar, arXiv:2501.13913) [src: Sect. 2.1, paragraph after Eq. 6].
- Thermalisation: "after a single energy release event", the chemical potential left today "is heavily suppressed if the energy injection happens at redshifts" $z\gtrsim z_{\rm dc}\approx 1.98\times 10^{6}$; "it essentially takes the whole age of the Universe to form the CMB blackbody spectrum we see today" (Chluba, arXiv:2502.05188) [src: Sect. 4.4, text after Eq. 25].
- ΛCDM distortions: $\mu\approx 2.0\times 10^{-8}$ and $y\approx 3.6\times 10^{-9}$ from damping with adiabatic cooling included, for $A_{\rm s}=2.207\times 10^{-9}$, $n_{\rm S}=0.9645$ and $n_{\rm run}=0$ (taken by Chluba from "Planck Collaboration et al., 2016a"), with "a non-vanishing overall residual at the level of ≃20%−30%" (arXiv:2502.05188) [src: Sect. 6.2, inline, paragraph after the Fig. 10 caption]; the full card is in `models.md`.
- SZ: the non-relativistic tSZ null lies "at approximately 217 GHz" (Bianchini & Maniyar, arXiv:2501.13913) [src: Sect. 3.1.1, text after Eq. 19].

## Bounds that do not depend on one model
<!-- key: bounds-that-do-not-depend-on-one-model -->

- COBE/FIRAS: $|y|\lesssim 1.5\times 10^{-5}$ and $|\mu|\lesssim 9.0\times 10^{-5}$ (95 % c.l.), from Fixsen et al. 1996 as quoted by Chluba (arXiv:2502.05188) [src: Sect. 4.5, text after Eq. 28], implying $|\Delta\rho_{\gamma}/\rho_{\gamma}|\lesssim 6\times 10^{-5}$ (95 % c.l.) for release at $z\lesssim 2\times 10^{6}$ [src: Sect. 4.5, text after Eq. 28, with footnote 15]. Current limits and forecasts: cosmoskill `cosmo-early-universe-exotica`.
- Optical depth: the competing τ determinations are in `models.md` ("Late reionisation with the tanh history") and `open-questions.md`.

## History of key results
<!-- key: history-of-key-results -->

| Year | Result | Where it is credited or read | Status |
|---|---|---|---|
| 1967 | Sachs–Wolfe effect; large-scale temperature Ψ/3 | Hu & Dodelson (arXiv:astro-ph/0110414) [src: Sect. 3.3, text after Eq. 15] | standard |
| 1968 | Diffusion (Silk) damping as a random walk | Hu & Dodelson (arXiv:astro-ph/0110414) [src: Sect. 3.6] | standard; quantified by numerical integration and Hu & White (arXiv:astro-ph/9609079) |
| 1969–1970 | y distortion; μ distortion and its low-frequency solution | Chluba (arXiv:2502.05188) [src: Sects. 4.1, 4.2, 4.4], credited to Zeldovich & Sunyaev 1969 and Sunyaev & Zeldovich 1970b | standard; distortion anisotropies given a gauge-covariant frequency hierarchy in 2026 (arXiv:2611.38173) [src: abstract] |
| 1995 | Baryon-loaded oscillator equation | Hu & Dodelson (arXiv:astro-ph/0110414) [src: Sect. 3.4, Eq. 16], credited to Hu & Sugiyama 1995 | standard |
| 1996–1997 | All-sky E/B (spin-weighted) and G/C (tensor-harmonic) formalisms | Zaldarriaga & Seljak (arXiv:astro-ph/9609170); Kamionkowski, Kosowsky & Stebbins (arXiv:astro-ph/9611125) | standard; the two related by $a_{(\ell m)}^{\rm G}=a_{\ell m}^{\rm E}/\sqrt{2}$ (arXiv:1510.06042) [src: Sect. 4.1, inline] |
| 1998 | Lensing converts E into B | Bianchini & Maniyar (arXiv:2501.13913) [src: Sect. 2.1, first paragraph], credited to Zaldarriaga & Seljak 1998 | standard |
| 2002 | Quadratic estimators of the lensing potential | Bianchini & Maniyar (arXiv:2501.13913) [src: Sect. 2.1, text after Eq. 11], pointing to Hu & Okamoto 2002 | standard; Bayesian methods "proposed to ... approach optimality" [src: same paragraph] |
| 2006 | Review of CMB lensing: lensed spectra, correlation-function method, reconstruction, delensing | Lewis & Challinor (arXiv:astro-ph/0601594) | reference; post-Born corrections to the convergence spectrum, "approximately 0.2%", credited by arXiv:2501.13913 to Krause & Hirata 2010 and Pratten & Lewis 2016 [src: Sect. 2.1, text after Eq. 6] |
| 2011 | CosmoTherm; negative μ from adiabatic cooling | Chluba & Sunyaev (arXiv:1109.6552) [src: abstract] | standard; its "effective low-frequency photon-production source" corrected in 2026, a correction "small in amplitude" (arXiv:2611.38173) [src: abstract] |
| 2012–2015 | Rigorous treatment of distortions from acoustic dissipation | Chluba (arXiv:2502.05188) [src: Sect. 6.2, first paragraph], credited to Chluba et al. 2012b, Khatri et al. 2012b, Pajer & Zaldarriaga 2013 and Inogamov & Sunyaev 2015 | the process "was only recently described rigorously" [src: Sect. 6.2, first paragraph] |
| 2022 (review) | Hint of isotropic birefringence in Planck | reported by Minami & Komatsu 2020, then Diego-Palazuelos et al. and Eskilt, as credited by Komatsu (arXiv:2202.13919), Refs. 31–33 [src: section "Results from the Planck polarisation data"] | "not yet sufficient to claim a convincing detection" |
| 2026 | Gauge-covariant frequency hierarchy for distortion anisotropies | Hu, Chluba & Zegeye (arXiv:2611.38173) [src: abstract] | new |


## Not verified
<!-- key: not-verified -->

- Accuracy figures of Boltzmann codes for the lensed spectra and for polarisation: in `thcosmo-cosmological-perturbations` (`references/results.md`), not repeated here.
- The second-order (scalar-induced) B-mode amplitude and the lensing-induced non-Gaussian covariance: not read in this run.
