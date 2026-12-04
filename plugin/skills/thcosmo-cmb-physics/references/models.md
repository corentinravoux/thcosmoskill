# Models in CMB physics

Scope: the source models whose CMB signatures this domain computes — reionisation histories, energy-release scenarios for spectral distortions, polarisation-rotating (birefringence) fields, and lensing-potential models. Inflationary and dark-sector models are in their own skills; their CMB constraints are in cosmoskill `cosmo-cmb`.

Snapshot: 2026-12-03

## Reionisation histories
<!-- key: reionisation-histories -->

### Late reionisation with the tanh history (the Planck default)
<!-- key: late-reionisation-with-the-tanh-history-the -->
- **Defining equations:** $x_{\mathrm{HI}}(z)=\frac{1}{2}\left[1-\tanh\left(\frac{(1+z_{\mathrm{mid}})^{1.5}-(1+z)^{1.5}}{0.75(1+z_{\mathrm{mid}})^{0.5}}\right)\right],$ (arXiv:2508.21069) [src: Sect. 3, Eq. 2], described as "the most common choice, used by Planck"; the optical depth follows from $\tau=n_{\mathrm{H}}c\sigma_{\mathrm{T}}\int_{0}^{z_{\mathrm{max}}}\mathrm{d}zx_{\mathrm{e}}(z)\frac{(1+z)^{2}}{H(z)},$ (arXiv:2508.21069) [src: Sect. 1, Eq. 1].
- **Parameters:** the midpoint $z_{\mathrm{mid}}$; τ is the derived quantity that enters the CMB fit (Elbers, arXiv:2508.21069, Sect. 1). <!-- num: not a value -->
- **Predictions:** suppression of the acoustic peaks "by the fraction of photons rescattered, approximately the optical depth", and a large-angle E-mode bump "on angular scales corresponding to the horizon at reionization" (Hu & Dodelson, arXiv:astro-ph/0110414) [src: Sects. 4.3.1–4.3.2]. With the endpoint fixed by the Lyα forest, τ "renders ... a sensitive probe of the duration of reionization, as well as its midpoint" (Cain et al., arXiv:2505.15899) [src: abstract].
- **Consistency:** Elbers prefers a non-parametric reconstruction, which has "the distinct advantage of not excluding any reionization histories a priori" (arXiv:2508.21069) [src: Sect. 3, text after Eq. 2]; Montero-Camacho & Mao use instead "a physically motivated Gompertzian reionization framework" (arXiv:2607.26373) [src: abstract]. Reply: none found.
- **Observational status:** within ΛCDM, DESI BAO, high-ℓ CMB and CMB lensing give $τ= 0.090 \pm 0.012$, "in ≃3−5σ tension with Planck low-ℓ polarization data when taken at face value" (Sailer et al., arXiv:2504.16932) [src: abstract]; Lyα constraints on $x_{\rm HI}(z)$ with DESI BAO and BBN give $τ=0.0491^{+0.0014}_{-0.0031}$ "largely insensitive to the assumed cosmological model and independent of CMB data", and small-scale CMB, CMB lensing and BAO give $τ=0.094\pm0.011$, "in 4σ tension" with that Lyα bound (Elbers, arXiv:2508.21069) [src: abstract]; CMB without large-scale polarisation, BAO and reionisation data in the Gompertzian model give $τ_{\rm reio} = 0.067 \pm 0.011$ in the dynamical dark energy scenario (Montero-Camacho & Mao, arXiv:2607.26373) [src: abstract]. Measured values: cosmoskill `cosmo-cmb` and `cosmo-reionization-21cm`.
- **Status date:** 2026-12-03

## Parity-violating polarisation rotation
<!-- key: parity-violating-polarisation-rotation -->

### Cosmic birefringence from a pseudoscalar coupled to photons (Chern–Simons)
<!-- key: cosmic-birefringence-from-a-pseudoscalar -->
- **Defining equations:** $I_{\mathrm{CS}}=\int d^{4}x\sqrt{-g}\left(-\frac{\alpha}{4f}\chi F\tilde{F}\right)\,,$ (arXiv:2202.13919) [src: Eq. 7], giving $\beta(\hat{n})=\frac{\alpha}{2f}\left[\chi(\eta_{0})-\chi(\eta_{\mathrm{LS}},r_{\mathrm{LS}}\hat{n})\right]\,,$ (arXiv:2202.13919) [src: Eq. 13], with β > 0 clockwise on the sky in the CMB convention [src: section "E- and B-mode polarisation and parity"].
- **Parameters:** the coupling $\alpha/f$, "a free parameter related to the physical nature of dark matter or dark energy", and the dynamics of χ (Komatsu, arXiv:2202.13919) [src: section "Rotation of the plane of linear polarisation", text after Eq. 8].
- **Predictions:** a rotation by β gives $C_{\ell}^{EB,{\mathrm{o}}}=\frac{1}{2}\sin(4\beta)(C_{\ell}^{EE}-C_{\ell}^{BB})+C_{\ell}^{EB}\cos(4\beta)\,.$ (arXiv:2202.13919) [src: Eq. 23]. The measured β "suggests that χ has moved by" $\Delta\chi\simeq\frac{10^{-2}}{\alpha}f\,,$ (arXiv:2202.13919) [src: section "Results from the Planck polarisation data", Eq. 29]; "if χ is dark matter, β may change during the course of observations" [src: same section, text before Eq. 29]. A rotation much larger during reionisation than at recombination "suppresses the EE reionization signal, allowing an elevated value of the CMB optical depth τ"; with energy transfer from matter to ALPs at $10 \lesssim z \lesssim 100$, "there exist parameter regions where τ ≃ 0.08−0.10 is compatible with" Planck low-ℓ EE, BB and EB data (Sirletti, Namikawa & Sherwin, arXiv:2610.29764) [src: abstract].
- **Consistency:** D'Amico, Kaloper & Westphal argue that ultralight-scalar mechanisms "are constrained by Weak Gravity Conjecture", that confirming birefringence from ultralight scalars "could spell problems for the Swampland framework", and that thin axionic domain walls are the way out, distinguishable "by a search for, or exclusion of, birefringence anisotropies" (arXiv:2607.27318) [src: abstract]. Reply: none found.
- **Observational status:** Komatsu reports Planck HFI 2018 $\beta=0.35^{\circ}\pm 0.14^{\circ}$, NPIPE $\beta=0.30^{\circ}\pm 0.11^{\circ}$, and Eskilt's all-channel $\beta=0.33^{\circ}\pm 0.10^{\circ}$ assuming no frequency dependence, all at 68 % C.L.; "the statistical significance exceeds 3σ. While intriguing, it is not yet sufficient to claim a convincing detection" (arXiv:2202.13919) [src: section "Results from the Planck polarisation data", inline, first two paragraphs]. For the nπ-ambiguity variant of the reionisation scenario, radio galaxies "exclude |n| ≥ 1 at more than 2σ for $\log_{10}(m_φ/{\rm eV})\lesssim -30.7$" (Namikawa et al., arXiv:2610.39449) [src: abstract]. Current β measurements: cosmoskill `cosmo-inflation-primordial`.
- **Status date:** 2026-12-03

## Energy release and spectral distortions
<!-- key: energy-release-and-spectral-distortions -->

### The ΛCDM distortion signal (acoustic dissipation, adiabatic cooling, structure formation)
<!-- key: the-lambdacdm-distortion-signal-acoustic -->
- **Defining equations:** heating by dissipation of acoustic modes, $\frac{{\,\rm d}(Q/\rho_{\gamma})}{{\,\rm d}z}\approx 4A^{2}\partial_{z}k_{\rm D}^{-2}\int^{\infty}_{k_{\rm min}}\frac{k^{4}{\,\rm d}k}{2\pi^{2}}P_{\zeta}(k)\,{{\rm e}^{-2k^{2}/k_{\rm D}^{2}}},$ (arXiv:2502.05188) [src: Sect. 6.2, Eq. 31], fed into the energetics of Eq. 28 of the same paper (`formalism.md`, "Spectral distortions and thermalisation").
- **Parameters:** $A_{\rm s}$, $n_{\rm S}$, $n_{\rm run}$ of the curvature spectrum at small scales, and the astrophysics of the low-redshift hot gas (Chluba, arXiv:2502.05188) [src: Sects. 6.1–6.2]. <!-- num: not a value -->
- **Predictions:** for $A_{\rm s}=2.207\times 10^{-9}$, $n_{\rm S}=0.9645$, $n_{\rm run}=0$, damping plus adiabatic cooling give $\mu\approx 2.0\times 10^{-8}$ and $y\approx 3.6\times 10^{-9}$ with a residual "at the level of ≃20%−30%", "uncertain to within ≃10% in ΛCDM" (arXiv:2502.05188) [src: Sect. 6.2, inline, last paragraph shown]; reionisation and structure formation give "the largest expected average distortion", with a fiducial $y=2\times 10^{-6}$ following Hill et al. 2015 (arXiv:2502.05188) [src: Sect. 6.1, inline]. Adiabatic cooling alone gives a negative μ-type distortion "of $DI_\nu/I_\nu \sim 10^{-8}$ in the GHz spectral band" (Chluba & Sunyaev, arXiv:1109.6552) [src: abstract].
- **Consistency:** Chluba states that "a non-detection of this signal would be a direct disproof of ΛCDM, and possibly slow-roll inflation, no matter what!" (arXiv:2502.05188) [src: Sect. 6.2, last paragraph shown]. For anisotropic distortions, Hu, Chluba & Zegeye correct CosmoTherm's "effective low-frequency photon-production source", which "removes a spurious intrinsic chemical-potential mode in the long-wavelength limit" (arXiv:2611.38173) [src: abstract]. Reply: none found.
- **Observational status:** not detected; COBE/FIRAS limits $|y|\lesssim 1.5\times 10^{-5}$ and $|\mu|\lesssim 9.0\times 10^{-5}$ (95 % c.l.), from Fixsen et al. 1996 as quoted by Chluba (arXiv:2502.05188) [sec: Sect. 4.5, text after Eq. 28], while Chluba adds that "even in ΛCDM we expect energy release below this long-standing limit from COBE/FIRAS" [src: Sect. 4.5, text after Eq. 28]. Measured limits and mission forecasts: cosmoskill `cosmo-early-universe-exotica`.
- **Status date:** 2026-12-03

### Decaying relic particles and quasi-instantaneous energy release
<!-- key: decaying-relic-particles-and-quasi -->
- **Defining equations:** a single release $\Delta\rho_\gamma/\rho_\gamma|_i$ at $z_i$ leaves $\mu_{0}(z)\approx 1.401\left.\frac{\Delta\rho_{\gamma}}{\rho_{\gamma}}\right|_{i}\,\mathcal{J}(z_{i},z),$ (arXiv:2502.05188) [src: Sect. 4.4, Eq. 23], with the double-Compton visibility of Eq. 24 there.
- **Parameters:** the injected energy fraction and the injection redshift or lifetime (Chluba, arXiv:2502.05188) [src: Sect. 4.4]. <!-- num: not a value -->
- **Predictions:** energy injected at $z\gtrsim z_{\rm dc}\approx 1.98\times 10^{6}$, "about ≃3 months after the Big Bang", leaves a "heavily suppressed" chemical potential today (arXiv:2502.05188) [src: Sect. 4.4, text after Eq. 25]. Chluba & Sunyaev computed the distortion shapes for annihilating dark matter, decaying relics, acoustic dissipation and quasi-instantaneous heating with CosmoTherm (arXiv:1109.6552) [src: abstract].
- **Consistency:** none found in this run.
- **Observational status:** the FIRAS limits restrict energy release at $z\lesssim 2\times 10^{6}$ to $|\Delta\rho_{\gamma}/\rho_{\gamma}|\lesssim 6\times 10^{-5}$ (95 % c.l.), "ruling out cosmologies with extended energy injection" (Chluba, arXiv:2502.05188) [src: Sect. 4.5, text after Eq. 28]. Chluba & Sunyaev found that for decaying relics and quasi-instantaneous heating "Pixie should allow to improve existing limits", while the other processes "seem to remain unobservable" with the proposed sensitivities (arXiv:1109.6552) [src: abstract]; this was a **forecast**.
- **Status date:** 2026-12-03

## Not verified
<!-- key: not-verified -->

- Model cards for patchy-reionisation morphologies, primordial magnetic fields (Faraday rotation), dark-photon conversion distortions and decaying-dark-matter energy injection were not built; papers on them were found by title only and were not read.
