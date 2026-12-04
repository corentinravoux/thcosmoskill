# Approximations in CMB physics

Scope: the approximations the CMB theory relies on, their range of validity and the errors the papers quote; convention traps; what a referee checks.

Snapshot: 2026-12-03

## Tight coupling and the fluid description of the photon–baryon plasma
<!-- key: tight-coupling-and-the-fluid-description-of-the -->

- **Assumes:** the medium is "optically thick across a wavelength", $\dot{\tau}/k\gg 1$, so photons and baryons "cannot slip past each other"; the heat-conduction term follows from "expanding the Euler equations in $k/\dot{\tau}$" (Hu & Dodelson, arXiv:astro-ph/0110414) [src: Sect. 3.6, paragraphs after Eq. 19 and before Eq. 20].
- **Fails:** through recombination (Hu & Dodelson, arXiv:astro-ph/0110414), where "detailed numerical integration of the equations of motion are required to track the rapid growth of the mean free path and damping length" [src: Sect. 3.6, paragraph after Eq. 20]; the damping-length scaling $(\Omega_{b}h^{2})^{-1/4}$ is stated only "under the Saha approximation" [src: Sect. 3.6, last paragraph].
- **For distortions:** "Tight-coupling and monopole-source approximations accurately reproduce the μ-distortion spectra, while the y-distortion signals remain more sensitive to the detailed source evolution" (Chluba, Ota & Bartolo, arXiv:2608.09457) [src: abstract].
- **Cite:** Hu & Sugiyama 1995 for the baryon-loaded oscillator, as credited by arXiv:astro-ph/0110414 [src: Sect. 3.4]; the switching of tight coupling in Boltzmann codes is in `thcosmo-cosmological-perturbations` (`references/approximations.md`, "Tight coupling, ultra-relativistic fluid and radiation streaming").

## Idealisations of the acoustic oscillator
<!-- key: idealisations-of-the-acoustic-oscillator -->

- Hu & Dodelson's closed-form solutions (Eqs. 10, 15, 17) hold "assuming negligible initial velocity perturbations" (Eq. 10), for constant potentials without baryons (Eq. 15), and "in the limit of constant R, Φ and Ψ" (Eq. 17) (arXiv:astro-ph/0110414) [src: Sects. 3.1, 3.3, 3.4]; the authors "implicitly assume spatial flatness" from Sect. 3.1 on [src: Sect. 3.1, paragraph after Eq. 12].
- `[der]` These solutions map the physics; they do not replace a Boltzmann code.
- The estimate $\ell_1\approx 200$ is made "in a flat matter dominated universe" (arXiv:astro-ph/0110414) [src: Sect. 3.1, paragraph after Eq. 11].

## Instantaneous recombination, single source plane and flatness in lensing
<!-- key: instantaneous-recombination-single-source-plane -->

- Lewis & Challinor "approximate recombination as instantaneous so that the CMB is described by a single source plane", neglect "the very small effect of late-time sources, including reionization", and "assume flatness from now on" (arXiv:astro-ph/0601594) [src: Sect. 3, the two paragraphs after Eq. 3.3].
- On acoustic scales non-linear evolution "is a small correction"; halofit, used for the non-linear potential, "is expected to be accurate at the few percent level for standard ΛCDM models with power-law primordial power spectra" (arXiv:astro-ph/0601594) [src: Sect. 3, paragraph after Eq. 3.3; Sect. 3.3].

## Born approximation and post-Born corrections
<!-- key: born-approximation-and-post-born-corrections -->

- The lensing potential of Bianchini & Maniyar's Eq. 5 is "evaluated along the unperturbed photon path under the Born approximation"; post-Born corrections to the convergence spectrum are "small, at approximately 0.2%", a value the authors credit to Krause & Hirata 2010 and Pratten & Lewis 2016, and beyond Born curl modes appear (arXiv:2501.13913) [src: Sect. 2.1, text after Eq. 5 and after Eq. 6].

## Perturbative expansion of the lensing remapping
<!-- key: perturbative-expansion-of-the-lensing-remapping -->

- The remapping of Eq. 3 is "not an exact remapping" but "sufficiently accurate for most applications" (Bianchini & Maniyar, arXiv:2501.13913) [src: Sect. 2.1, footnote 2]. The Taylor expansion "is not accurate on all scales, especially for lensing at scales comparable to the deflection angles" [src: Sect. 2.1, footnote 4]. Lewis & Challinor: "we cannot expect a second-order truncation to be very accurate on all scales" (arXiv:astro-ph/0601594) [src: Sect. 5.3.1, text after Eq. 5.25]; their Sects. 4.2 and 5.3.2 treat lensed correlation functions instead.
- Their Eqs. 5.31–5.32 hold "to lowest order in $C_{l}^{\psi}$", on the flat sky, with the unlensed B set to zero (arXiv:astro-ph/0601594) [src: Sect. 5.3.1].

## Flat-sky limit
<!-- key: flat-sky-limit -->

- "On small sections of the sky where its curvature can be neglected, the spherical harmonic analysis becomes ordinary Fourier analysis in two dimensions" (Hu & Dodelson, arXiv:astro-ph/0110414) [src: Sect. 2.2, text after Eq. 2]. Zaldarriaga & Seljak note that rotating Q and U into a fixed basis is "well defined" only in the small-scale limit, "which is why this approximation has always been assumed in previous work" (arXiv:astro-ph/9609170) [src: Sect. II, text after Eq. 3]. Sky-curvature corrections to lensing are in Lewis & Challinor's Sect. 9 (arXiv:astro-ph/0601594).

## Kompaneets equation and the non-relativistic SZ effect
<!-- key: kompaneets-equation-and-the-non-relativistic-sz -->

- The Kompaneets equation keeps terms "up to first order in $\theta_{\rm e}$ and $h\nu/m_{\rm e}c^{2}$"; for $k_{\rm B}T_{\rm e}\gtrsim 5\,{\rm keV}$ "one has to go beyond the lowest orders", which matters for the SZ effect "of very hot clusters, causing so-called relativistic temperature corrections" (Chluba, arXiv:2502.05188) [src: Sect. 3.2, footnote 9 and paragraph after Eq. 4].
- Bianchini & Maniyar say the non-relativistic treatment "begins to break down" in massive clusters ($M\gtrsim 4\times 10^{14}M_{\odot}$) "with very high temperatures—such as those exceeding 10 keV", with the "primary impact" at ν > 200 GHz (arXiv:2501.13913) [src: Sect. 3.1.1, "Relativistic tSZ"].
- `[der]` The two reviews phrase the threshold differently; quote the one whose context matches.
- Itoh, Kohyama & Nozawa's expansion to fifth order in $\theta_e$ "can be reliably applied ... for kT < 15keV", established "by comparing with the result of the direct numerical integration" (arXiv:astro-ph/9712289) [src: abstract].
- The y-distortion solution "is thus valid as long as one has $|y|\ll 1$", and also requires $\theta_{\rm e}\ll 1$ (Chluba, arXiv:2502.05188) [src: Sect. 4.1, text after Eq. 17].

## Leading-order energetics of distortions
<!-- key: leading-order-energetics-of-distortions -->

- Chluba's Eq. 28 is "a simplest, zeroth order description" that "captures the main features of the cosmological thermalization problem well" (arXiv:2502.05188) [src: Sect. 4.5]; the visibility of Eq. 24 includes "only DC emission" [src: Sect. 4.4, text before Eq. 24]. Precise shapes need a full thermalisation solver: CosmoTherm (Chluba & Sunyaev, arXiv:1109.6552), or the open-source spectroxide, whose authors state that all its Rust code, Python interface and automated tests "were written by an AI assistant (Claude Code) under human physicist supervision" and validate it "against analytic limits, published spectra, and publicly available precomputed Green's function tables" (Baker et al., arXiv:2604.24838) [src: abstract].

## Small screening and the separation of scales
<!-- key: small-screening-and-the-separation-of-scales -->

- Bianchini & Maniyar's Eq. 25 assumes $\delta\tau(\hat{\mathbf{n}})\ll 1$ and absorbs $\overline{\tau}$ into the intrinsic anisotropies; Eq. 26 rests on small-scale screening modulating large-scale anisotropies (arXiv:2501.13913) [src: Sect. 3.3, text before Eqs. 25 and 26].

## ISW without anisotropic stress and the sub-horizon Poisson equation
<!-- key: isw-without-anisotropic-stress-and-the-sub -->

- Bianchini & Maniyar's Eq. 12 assumes "negligible anisotropic stress, such that $\Phi_{N}=-\Psi_{N}$" (arXiv:2501.13913) [src: Sect. 2.2, footnote 7, inline], and their Eq. 13 holds "under the Newtonian limit for subhorizon scales ($k\gg aH$)" [src: Sect. 2.2, inline, text after Eq. 12]; their convergence–density relation "assumes General Relativity and neglects minor effects from massive neutrinos" [src: Sect. 2.1, footnote 3].

## Limber versus full-sky lensing-potential spectrum
<!-- key: limber-versus-full-sky-lensing-potential -->

- **Full-sky form:** Lewis & Challinor write the lensing-potential spectrum with the primordial curvature spectrum and a potential transfer function, $C_{l}^{\psi}=16\pi\int\frac{{\text{d}}k}{k}\,\mathcal{P}_{\mathcal{R}}(k)\left[\int_{0}^{\chi_{*}}{\text{d}}\chi\,T_{\Psi}(k;\eta_{0}-\chi)j_{l}(k\chi)\left(\frac{\chi_{*}-\chi}{\chi_{*}\chi}\right)\right]^{2},$ (arXiv:astro-ph/0601594) [src: Sect. 3.1, Eq. 3.12], in a flat universe (their assumption from Sect. 3 on).
- **Limber form:** "at high l the power spectrum $\mathcal{P}_{\Psi}(k)$ varies slowly compared to the spherical Bessel functions", which "pick out the scale $k\sim l/\chi$", giving $C_{l}^{\psi}\approx\frac{8\pi^{2}}{l^{3}}\int_{0}^{\chi_{*}}\chi{\text{d}}\chi\,\mathcal{P}_{\Psi}(l/\chi;\eta_{0}-\chi)\left(\frac{\chi_{*}-\chi}{\chi_{*}\chi}\right)^{2}.$ (arXiv:astro-ph/0601594) [src: Sect. 3.2, Eq. 3.14].
- **Validity as stated:** "This approximation is rather good, and is used by the numerical code cmbfast"; on small scales it is "numerically much more efficient" than Eq. 3.12 "due to the reduced dimensionality of the required integral" (arXiv:astro-ph/0601594) [src: Sect. 3.2, text after Eq. 3.14]. The review quotes no error figure for it. `[der]` The premise is high l; at low L the full-sky form is the one to use.
- **Potential from density:** "for a flat universe in matter or dark energy domination", $\mathcal{P}_{\Psi}(k;\eta)=\frac{9\Omega_{m}^{2}(\eta)H^{4}(\eta)}{4}\frac{\mathcal{P}_{\bar{\delta}}(k;\eta)}{k^{4}}=\frac{9\Omega_{m}^{2}(\eta)H^{4}(\eta)}{8\pi^{2}}\frac{P(k;\eta)}{k},$ (arXiv:astro-ph/0601594) [src: Sect. 3.2, Eq. 3.15].
- `[der]` Radiation is therefore neglected in that relation.

- For the ISW spectrum, Nishizawa: "The Limber's approximation is used in the literature but it is accurate only up to ∼10% on scales larger than l<10", crediting Francis & Peacock 2010b with "e.g.", and says the Hankel (Fourier–Bessel) transform "can be helpful instead of the direct integration" of the oscillatory Bessel kernel (arXiv:1404.5102) [src: Sect. 2.3, inline, text after Eq. 20].

## Convention traps
<!-- key: convention-traps -->

- **The tilde.** Lewis & Challinor write the *lensed* temperature with a tilde, $\tilde{T}({\hat{\mathbf{n}}})=T({\hat{\mathbf{n}}}^{\prime})=T({\hat{\mathbf{n}}}+{\bm{\alpha}})$ (arXiv:astro-ph/0601594) [src: Sect. 3, inline, last paragraph before Sect. 3.1]; Bianchini & Maniyar write the *unlensed* field with a tilde, $X(\hat{\mathbf{n}})=\tilde{X}[\hat{\mathbf{n}}+\mathbf{d}(\hat{\mathbf{n}})],$ (arXiv:2501.13913) [src: Sect. 2.1, Eq. 3]. `[der]` Copying a lensed-spectrum formula from one to the other without swapping the tildes inverts its meaning.
- **Which potential equals which.** Without anisotropic stress Bianchini & Maniyar write $\Phi_{N}=-\Psi_{N}$ (arXiv:2501.13913) [src: Sect. 2.2, footnote 7, inline], while Nishizawa, whose metric has $-(1+2\Phi)$ and $(1-2\Psi)$, writes $\Phi=\Psi$ (arXiv:1404.5102) [src: Sect. 2.3, first paragraph, inline].
- `[der]` The sign difference is a metric convention; check the line element before combining ISW formulae.
- **Potential names.** Ψ is the Newtonian potential in Hu & Dodelson (arXiv:astro-ph/0110414) [src: Sect. 3.3, text before Eq. 14] and the potential in the lensing integral of Lewis & Challinor (arXiv:astro-ph/0601594) [src: Sect. 3, Eq. 3.3]; Bianchini & Maniyar call theirs $\Psi_\gamma$, "the Weyl potential" (arXiv:2501.13913) [src: Sect. 2.1, text after Eq. 5]. The lensing potential is ψ in Lewis & Challinor and φ in Bianchini & Maniyar. Their relation to the metric is in `thcosmo-cosmological-perturbations` and the hub atlas.
- **τ.** The optical depth ($\dot\tau$ its conformal-time derivative) in Hu & Dodelson (arXiv:astro-ph/0110414) [src: Sect. 3.6, text after Eq. 19]; conformal time in Zaldarriaga & Seljak (arXiv:astro-ph/9609170) [src: Sect. IV].
- **Sign of U and of the polarisation angle.** "the CMB community often uses right-handed coordinates with the z axis taken in the direction of observer's lines of sight. This results in the opposite sign convention for U and PA" relative to the IAU (Komatsu, arXiv:2202.13919) [src: section "E- and B-mode polarisation and parity"].
- **Sign of the birefringence angle.** It depends on whether the Chern–Simons term is written with $-\frac{\alpha}{4f}$ or with $\frac{1}{4}g_{a}$ (arXiv:2202.13919) [src: section "Rotation of the plane of linear polarisation", Eq. 7 and text after Eq. 13].
- **E/B versus G/C.** Zaldarriaga & Seljak's E and B (arXiv:astro-ph/9609170) [src: Sect. II, Eq. 6] and Kamionkowski, Kosowsky & Stebbins's G and C (arXiv:astro-ph/9611125) [src: Sect. II.2] expand the same tensor field; Kamionkowski & Kovetz identify them "through" $a_{(\ell m)}^{\rm G}=a_{\ell m}^{\rm E}/\sqrt{2}$ and $a_{(\ell m)}^{\rm C}=a_{\ell m}^{\rm B}/\sqrt{2}$ (arXiv:1510.06042) [src: Sect. 4.1, inline].
- `[der]` Their spectra therefore differ by that factor squared; do not mix them without it.
- **Fourier normalisation.** $(2\pi)^{3}$ in the measure in Hu & Dodelson (arXiv:astro-ph/0110414) [src: Sect. 3.1, Eq. 6]; $(2\pi)^{3/2}$ in Lewis & Challinor (arXiv:astro-ph/0601594) [src: Sect. 3.1, Eq. 3.4].
- **Chemical-potential sign.** Chluba's μ has a sign "different from the normal convention used in thermodynamics" and is dimensionless (arXiv:2502.05188) [src: Sect. 4.2, footnote 12].
- **Which y.** Bianchini & Maniyar's cluster y integrates $k_{B}T_{e}/m_{e}c^{2}$ (arXiv:2501.13913) [src: Sect. 3.1.1, Eq. 16]; Chluba's integrates $k(T_{\rm e}-T_{z})/m_{\rm e}c^{2}$ (arXiv:2502.05188) [src: Sect. 4.1, Eq. 17]. `[der]` The two agree only when the electron temperature is far above the photon temperature.
- **Which y in the relativistic SZ literature.** In Itoh, Kohyama & Nozawa the symbol y is the Thomson optical depth, $y\equiv\sigma_{T}\int d\ell N_{e}\,,$ (arXiv:astro-ph/9712289) [src: Sect. 2, Eq. 2.31], and the Compton-y role is played by $y\,\theta_e$ in their Eq. 2.25 `[der]`.
- **Which spectral function.** The bracket $f(x)$ multiplies $\Delta T/T$ and $g(x)$ multiplies $yI_0$ in Bianchini & Maniyar (arXiv:2501.13913) [src: Sect. 3.1.1, Eqs. 15–19], while Chluba's $Y(x)$ multiplies y in the occupation number (arXiv:2502.05188) [src: Sect. 4.1, Eqs. 15–16]. `[der]` They differ by frequency-dependent prefactors and are not interchangeable.

## What a referee checks in a theory paper of the domain
<!-- key: what-a-referee-checks-in-a-theory-paper-of-the -->

- The metric, the names and signs of the potentials, and the time variable written out; the symbol τ defined.
- The Stokes-U and polarisation-angle convention (IAU or CMB) and the E/B normalisation stated; for birefringence, the sign convention of the coupling.
- Lensed and unlensed quantities labelled unambiguously; the lensing approximation stated (lowest order or correlation function, Born or post-Born, flat or curved sky).
- Tight-coupling and instantaneous-recombination idealisations confined to explanation; numbers taken from a Boltzmann code with its precision settings.
- For SZ: whether relativistic corrections are included, and at which electron temperatures.
- For distortions: whether the result is the zeroth-order energetics of arXiv:2502.05188 (Eq. 28) or a full thermalisation calculation; the visibility function; for anisotropic distortions, the gauge and frame of the source (arXiv:2611.38173).
- For reionisation: the history parameterisation, and whether τ comes from large-scale polarisation, small-scale damping or astrophysical data (arXiv:2508.21069).

## Not verified
<!-- key: not-verified -->

- The Limber approximation for the lensing potential (Lewis & Challinor, arXiv:astro-ph/0601594, Sect. 3.2) and the size of non-Limber corrections.
- The quantitative error of the instantaneous-recombination approximation for lensing.
