# Open questions in CMB physics

Scope: live debates, unresolved calculations, what the next data or calculation will decide, forecasts (labelled), misconceptions and stale claims.

Snapshot: 2026-12-03

## The optical depth to reionisation and the CMB–BAO discrepancy
<!-- key: the-optical-depth-to-reionisation-and-the-cmb -->

- **One side: a larger τ.** Within ΛCDM, DESI BAO, high-ℓ CMB and CMB lensing give $τ= 0.090 \pm 0.012$, "in ≃3−5σ tension with Planck low-ℓ polarization data when taken at face value"; τ ∼ 0.09 would "reduce the preference for evolving dark energy from ≃3σ to ≃1.5σ", and a systematic in large-scale Planck polarisation "would serve as a 'single-point failure' for most modern cosmological analyses that include CMB data", although "there is no evidence for systematics in the large-scale Planck data" (Sailer et al., arXiv:2504.16932) [src: abstract].
- **Other side: reionisation data favour a low τ.** Lyα constraints on $x_{\rm HI}(z)$, including JWST, with DESI BAO and BBN give $τ=0.0491^{+0.0014}_{-0.0031}$; small-scale CMB, CMB lensing and BAO give $τ=0.094\pm0.011$, "in 4σ tension with our Lyα bound"; non-standard histories "can reconcile some but not all constraints", and "concordance is restored in alternative cosmological models, such as models with dynamical dark energy" (Elbers, arXiv:2508.21069) [src: abstract]. τ = 0.09 is "in ≈2σ tension with existing limits on the pkSZ from the South Pole Telescope" once the endpoint is fixed by the Lyα forest (Cain et al., arXiv:2505.15899) [src: abstract]. A Gompertzian model with reionisation data and CMB without large-scale polarisation gives $τ_{\rm reio} = 0.067 \pm 0.011$ in the dynamical dark energy scenario, "suggesting that potential systematics in large-scale polarization alone are unlikely to fully explain the emerging preference for dynamical dark energy" (Montero-Camacho & Mao, arXiv:2607.26373) [src: abstract].
- **A theory route around it.** A birefringence angle much larger during reionisation than at recombination suppresses the reionisation EE signal and lets τ ≃ 0.08–0.10 be compatible with Planck low-ℓ EE, BB and EB data in parameter regions of an energy-injection model (Sirletti, Namikawa & Sherwin, arXiv:2610.29764) [src: abstract]; radio galaxies exclude the nπ variant at more than 2σ for $\log_{10}(m_φ/{\rm eV})\lesssim -30.7$ and are "consistent with no energy injection" for the other (Namikawa et al., arXiv:2610.39449) [src: abstract].
- **What decides it:** an independent large-scale polarisation measurement; Sailer et al. say τ "is far from its cosmic variance limit" (arXiv:2504.16932) [src: abstract]. A joint model of the τ fluctuations, patchy kSZ and screening B modes, calibrated on hydrodynamical simulations, is the preion package; its authors predict that $C_\ell^{ττ}$ and $C_\ell^{BB}$ "could be measured by experiments similar to CMB Stage 4 and CMB-HD, respectively" (Gorce, arXiv:2608.30766) [src: abstract], a **forecast**. The cross-probe picture: `thcosmo-tensions-model-building` (planned) and cosmoskill `cosmo-tensions-anomalies`.

## Isotropic cosmic birefringence: new physics or calibration
<!-- key: isotropic-cosmic-birefringence-new-physics-or -->

- Komatsu: the Planck hint "exceeds 3σ. While intriguing, it is not yet sufficient to claim a convincing detection" (arXiv:2202.13919) [src: section "Results from the Planck polarisation data"]. The measurement rests on the polarisation-angle calibration, and the CMB and IAU conventions give "the opposite sign convention for U and PA" [src: section "E- and B-mode polarisation and parity"].
- D'Amico, Kaloper & Westphal argue that the interpretation is tied to Swampland conjectures and that anisotropic birefringence would distinguish ultralight scalars from thin axionic domain walls (arXiv:2607.27318) [src: abstract].
- Unmodelled anisotropic birefringence biases lensing: for a scale-invariant spectrum $L(L+1)C_L^{αα}/2π=10^{-5}\,{\rm rad}^2$, "the positive fractional bias can reach $(10.1\pm1.1)\%$ of the lensing power at $1375<L<2000$", removed by joint estimation in MUSE (Zhou, Doohan & Reichardt, arXiv:2611.32120) [src: abstract].

## Spectral distortions in ΛCDM and their anisotropies
<!-- key: spectral-distortions-in-lambdacdm-and-their -->

- The ΛCDM μ and y from acoustic dissipation and cooling are computed but not detected; Chluba states that "a non-detection of this signal would be a direct disproof of ΛCDM, and possibly slow-roll inflation, no matter what!" (arXiv:2502.05188) [src: Sect. 6.2]. The reionisation y "should be detectable with a PIXIE-type experiment at more than $10^{2}\,\sigma$", with BISOU capable of "a first 5σ detection" [src: Sect. 6.1], a **forecast**.
- Anisotropic distortions: Hu, Chluba & Zegeye show that the stationary anisotropy "has the spectrum of a frequency-shifted background Bose-Einstein distribution rather than a temperature-shifted blackbody", that fitting channel gains to a Doppler-shifted blackbody "absorbs the stationary distortion response into a single effective temperature map", and they correct CosmoTherm's low-frequency photon-production source (arXiv:2611.38173) [src: abstract]. For enhanced small-scale power, propagation of the distorted mean spectrum "can become comparable to" anisotropic dissipation (Chluba, Ota & Bartolo, arXiv:2608.09457) [src: abstract]. The μT and μE correlations as probes of primordial non-Gaussianity are in `thcosmo-primordial-correlators`.
- Distortions beyond photon injection: energy released in neutrinos still creates distortions "via electroweak interactions", and Li & Chluba "argue that the degeneracy can be relaxed by CMB spectral distortions" between sources of the same $N_{\rm eff}$ (arXiv:2510.04684) [src: abstract].

## Secondary anisotropies still to be measured
<!-- key: secondary-anisotropies-still-to-be-measured -->

- Rees–Sciama: "currently too small to be detected"; CMB-S4 or CMB-HD with Rubin LSST "may achieve modest detections" with S/N ∼ 6–8, a **forecast** the review credits to Ferraro et al. 2022 (Bianchini & Maniyar, arXiv:2501.13913) [src: Sect. 2.2, last paragraph].
- Rees–Sciama with massive neutrinos: cross-correlating the "nonlinear Integrated Sachs Wolfe effect" with CMB-HD lensing reconstruction is "expected to provide the most promising results, achieving ≳ 5σ detections even under conservative assumptions for detector noise and foregrounds", a **forecast** (Cuozzo et al., arXiv:2602.15688) [src: abstract, inline]; in the same abstract galaxy clustering and cosmic shear "do not provide strong constraining power" on the neutrino mass sum [src: abstract].
- ISW as a gravitational-wave probe: gravitational waves of attohertz frequency produced after recombination can be constrained "through their contribution to the integrated Sachs-Wolfe (ISW) effect", "without assuming a specific GW production mechanism" (Kumar et al., arXiv:2611.40423) [src: abstract]; the waves themselves are in `thcosmo-cosmological-gravitational-waves`.
- Moving lens: Hotinli & Pierpaoli 2024 "suggest that next-generation Stage-4 CMB and LSS surveys could detect the ML effect with a significance of 10–20σ", a **forecast** credited by arXiv:2501.13913 [src: Sect. 2.3, last paragraph].
- Patchy kSZ: trispectrum analyses of SPT/Herschel and ACT "have so far only yielded upper limits", with foreground signals "dominating over the expected kSZ signal" (arXiv:2501.13913) [src: Sect. 3.1.2, last paragraph].
- kSZ theory: in EFT, for "a pure dark matter version" of the bispectrum, the one-loop dipole "agrees with simulation data to 5% up to k_max = 0.23 h/Mpc", while tree level "breaks down beyond k_max = 0.07 h/Mpc (at redshift z = 0.5)", and two counterterms "acquire a transverse direction" (Raikman, Sullivan & Ivanov, arXiv:2609.15750) [src: abstract]. The EFT itself: `thcosmo-lss-perturbation-theory`.
- Curl lensing: string-induced vector and tensor perturbations give a curl deflection that "vanishes for adiabatic density fluctuations at linear order"; ACT DR6 with Planck 2013 gives $Gμ\le 4.3\times 10^{-5}$ (2σ) for $P=1$ in the velocity-dependent one-scale model (Lonappan et al., arXiv:2606.19337) [src: abstract, inline]. String theory: `thcosmo-pbh-defects`.

## Unresolved or not computed here
<!-- key: unresolved-or-not-computed-here -->

- The second-order (scalar-induced) B modes and the full non-linear lensing of polarisation were not read in this run.

## Misconceptions and stale claims
<!-- key: misconceptions-and-stale-claims -->

- "Lensing adds power and so changes the total temperature variance": lensing "conserves the total temperature variance" (Bianchini & Maniyar, arXiv:2501.13913) [src: Sect. 2.1, text after Eq. 9].
- "B modes signal primordial tensors": lensing of scalar E modes gives a "nearly white" B spectrum of about 5 μK-arcmin (Lewis & Challinor, arXiv:astro-ph/0601594) [src: Sect. 5.4]; patchy screening also "generates a B-mode polarization signal" (arXiv:2501.13913) [src: Sect. 3.3], and so do vector perturbations (arXiv:astro-ph/9611125) [src: Sect. II.3].
- "The kSZ effect distorts the spectrum like the tSZ effect": the kSZ effect "preserves the blackbody shape of the CMB spectrum" (arXiv:2501.13913) [src: Sect. 3.1.2, text after Eq. 23].
- "Photon chemical potential has the thermodynamic sign": in the distortion literature it does not (Chluba, arXiv:2502.05188) [src: Sect. 4.2, footnote 12].
- "τ from the CMB is model independent": the small-scale route "is sensitive to the choice of cosmological model", unlike the large-scale polarisation route (Elbers, arXiv:2508.21069) [src: abstract].
- "Polarisation peaks line up with temperature peaks": they are "out of phase" because the dipole source is out of phase with the monopole (Hu & Dodelson, arXiv:astro-ph/0110414) [src: Sect. 3.7, third paragraph].

## Not verified
<!-- key: not-verified -->

- The latest isotropic-birefringence measurements after Komatsu's 2022 review (ACT, SPT, combined analyses) were not read; current values are in cosmoskill `cosmo-inflation-primordial`.
- Post-2025 Planck-independent large-scale polarisation measurements of τ were not read.
